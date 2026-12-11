#!/usr/bin/env python3
"""GET-only HTTP SEO audit of live client sites (4 Dec 2026). Writes out/results.json.
Gentle on the shared Bluehost server: few workers, small per-site URL samples."""
import json, re, random, time, sys, concurrent.futures as cf
from urllib.parse import urljoin, urlparse
import xml.etree.ElementTree as ET
import requests

UA = "Mozilla/5.0 (compatible; PageOneSiteAudit/1.2; GET-only)"
S = requests.Session(); S.headers["User-Agent"] = UA
T = 25
random.seed(1212)
cfg = json.load(open("audit-2026-12-12/sites.json"))

def get(url, allow=True, stream=False):
    t0 = time.time()
    try:
        r = S.get(url, timeout=T, allow_redirects=allow, stream=stream)
        r.elapsed_s = round(time.time() - t0, 2)
        return r
    except Exception as e:
        return e

def attr(tag, name):
    m = re.search(r'\b' + name + r'\s*=\s*("([^"]*)"|\'([^\']*)\')', tag, re.I)
    return (m.group(2) if m.group(2) is not None else m.group(3)) if m else None

def page_facts(html, url):
    f = {}
    m = re.search(r"<title[^>]*>(.*?)</title>", html, re.I | re.S)
    f["title"] = re.sub(r"\s+", " ", m.group(1)).strip() if m else None
    metas = re.findall(r"<meta\b[^>]*>", html, re.I)
    links = re.findall(r"<link\b[^>]*>", html, re.I)
    def meta(n):
        for t in metas:
            if (attr(t, "name") or attr(t, "property") or "").lower() == n:
                return attr(t, "content")
    f["desc"] = meta("description")
    f["robots"] = meta("robots")
    f["og_image"] = meta("og:image")
    f["og_url"] = meta("og:url")
    f["viewport"] = bool(meta("viewport"))
    f["canonical"] = None; f["hreflang"] = {}
    for t in links:
        rel = (attr(t, "rel") or "").lower()
        if rel == "canonical": f["canonical"] = attr(t, "href")
        if rel == "alternate" and attr(t, "hreflang"): f["hreflang"][attr(t, "hreflang")] = attr(t, "href")
    bad = 0; types = []
    for blk in re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', html, re.I | re.S):
        try:
            d = json.loads(blk)
            items = d if isinstance(d, list) else d.get("@graph", [d]) if isinstance(d, dict) else []
            for it in items:
                if isinstance(it, dict): types.append(str(it.get("@type")))
        except Exception:
            bad += 1
    f["jsonld_bad"] = bad; f["jsonld_types"] = types[:12]
    f["ld"] = ld_objs(html)
    f["faq_visible"] = bool(re.search(r"<details\b|(>\s*(FAQ|FAQs|Frequently asked|Common questions|Questions)[^<]{0,40}<)", html, re.I))
    imgs = re.findall(r"<img\b[^>]*>", html, re.I)
    f["img_count"] = len(imgs); f["img_no_alt"] = sum(1 for t in imgs if attr(t, "alt") is None)
    body = re.sub(r"(?is)<(script|style|noscript|svg)\b.*?</\1>", " ", html)
    body = re.sub(r"(?is)<(header|nav|footer)\b.*?</\1>", " ", body)
    f["words"] = len(re.sub(r"<[^>]+>", " ", body).split())
    f["tels"] = sorted(set(re.sub(r"\D", "", t)[-8:] for t in re.findall(r'href="tel:([^"]+)"', html, re.I)))
    f["was"] = sorted(set(re.sub(r"\D", "", t)[-8:] for t in re.findall(r'href="https://(?:wa\.me|api\.whatsapp\.com/send\?phone=)/?(\+?\d+)', html, re.I)))
    f["lang"] = (re.search(r"<html[^>]*\blang=\"([^\"]+)", html, re.I) or [None, None])[1]
    f["h1"] = len(re.findall(r"<h1\b", html, re.I))
    f["cta_tracker"] = bool(re.search(r"p1-cta|p1cta|cta-track|ctaTrack", html, re.I))
    f["has_wa_or_tel"] = bool(re.search(r'href="(https://wa\.me|https://api\.whatsapp|tel:)', html, re.I))
    f["privacy_link"] = bool(re.search(r'href="[^"]*privacy', html, re.I))
    f["preview_refs"] = len(re.findall(r'(pageonesingapore\.com|autoseo\.my)/preview/', html))
    f["hrefs"] = re.findall(r'href="([^"#?]+)"', html)
    return f

def ld_objs(html):
    out = []
    def walk(x):
        if isinstance(x, dict):
            if "@type" in x: out.append(x)
            for v in x.values(): walk(v)
        elif isinstance(x, list):
            for v in x: walk(v)
    for blk in re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', html, re.I | re.S):
        try: walk(json.loads(blk))
        except Exception: pass
    return out

def tlist(o):
    t = o.get("@type"); return t if isinstance(t, list) else [t]

BIZ = re.compile(r"LocalBusiness|AutoRepair|AutoPartsStore|AutomotiveBusiness|Store|Organization|ProfessionalService|HomeAndConstructionBusiness|RealEstateAgent|FinancialService|InsuranceAgency|HealthClub|ExerciseGym|FoodEstablishment|Restaurant|Bakery|LodgingBusiness|AutoDealer|AutoBodyShop|AutoWash|GeneralContractor|Dentist|LegalService|Corporation|EducationalOrganization|SportsActivityLocation", re.I)
ISO_OFF = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(:\d{2}(\.\d+)?)?([+-]\d{2}:\d{2}|Z)$")
AI_BOTS = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "PerplexityBot", "ClaudeBot", "Claude-SearchBot", "Google-Extended", "Bingbot", "Googlebot", "Applebot", "Applebot-Extended", "CCBot"]

def ld_checks(ld, u, I, home=False):
    """schema rules: no ratings, ISO uploadDate with offset, FAQ has answers."""
    for o in ld:
        ts = " ".join(str(t) for t in tlist(o))
        if "aggregateRating" in o or "AggregateRating" in ts: I(f"HIGH schema aggregateRating (Google ratings wording rule): {u}")
        if "review" in o and not home and "Review" not in ts: pass
        for k in ("uploadDate",):
            v = o.get(k)
            if v and not ISO_OFF.match(str(v)): I(f"MED {ts} {k} not ISO datetime with offset ({v}): {u}")
        for k in ("datePublished", "dateModified"):
            v = o.get(k)
            if v and "T" in str(v) and not ISO_OFF.match(str(v)): I(f"LOW {ts} {k} has time but no offset ({v}): {u}")
        if "VideoObject" in ts and not o.get("thumbnailUrl"): I(f"MED VideoObject without thumbnailUrl: {u}")

SEC = ["strict-transport-security", "x-content-type-options", "x-frame-options", "referrer-policy",
       "permissions-policy", "content-security-policy"]

def parse_sitemap(text):
    urls = []
    try:
        root = ET.fromstring(text.encode("utf-8") if isinstance(text, str) else text)
    except Exception as e:
        return None, str(e)[:120]
    ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
    if root.tag.endswith("sitemapindex"):
        return [("INDEX", s.findtext(ns + "loc")) for s in root.iter(ns + "sitemap")], None
    for u in root.iter(ns + "url"):
        urls.append((u.findtext(ns + "lastmod") or "", (u.findtext(ns + "loc") or "").strip()))
    return urls, None

def check_url(u, host):
    r = get(u, allow=False)
    if isinstance(r, Exception): return {"url": u, "err": type(r).__name__}
    o = {"url": u, "st": r.status_code}
    if r.status_code in (301, 302, 307, 308): o["loc"] = r.headers.get("location"); return o
    if r.status_code == 200 and "html" in r.headers.get("content-type", ""):
        f = page_facts(r.text, u)
        o["noindex"] = bool((f["robots"] and "noindex" in f["robots"].lower()) or "noindex" in r.headers.get("x-robots-tag", "").lower())
        o["canon"] = f["canonical"]; o["canon_ok"] = (f["canonical"] or "").rstrip("/") == u.rstrip("/")
        o["canon_exact"] = f["canonical"] == u
        o["title"] = (f["title"] or "")[:90]; o["desc"] = bool(f["desc"]); o["jsonld_bad"] = f["jsonld_bad"]
        o["types"] = f["jsonld_types"][:6]; o["og_image"] = f["og_image"]; o["hreflang"] = f["hreflang"]
        o["cta_gap"] = f["has_wa_or_tel"] and not f["cta_tracker"]; o["preview_refs"] = f["preview_refs"]
        o["h1"] = f["h1"]; o["tlen"] = len(f["title"] or ""); o["dlen"] = len(f["desc"] or "")
        o["words"] = f["words"]; o["faq_visible"] = f["faq_visible"]; o["tels"] = f["tels"]; o["was"] = f["was"]
        o["img_no_alt"] = f["img_no_alt"]; o["lang"] = f["lang"]
        o["ld_types"] = sorted(set(str(t) for x in f["ld"] for t in tlist(x)))
        o["has_faq_ld"] = any("FAQPage" in str(tlist(x)) for x in f["ld"])
        o["has_crumb"] = any("BreadcrumbList" in str(tlist(x)) for x in f["ld"])
        o["ld_issues"] = []; ld_checks(f["ld"], u, o["ld_issues"].append)
        o["internal_links"] = sorted(set(urljoin(u, h).split("#")[0].rstrip("/") for h in f["hrefs"] if urlparse(urljoin(u, h)).netloc.replace("www.", "") == host.replace("www.", "")))
        o["og_image"] = f["og_image"]
        o["faq_q_ld"] = [str(x.get("name",""))[:120] for y in f["ld"] if "FAQPage" in str(tlist(y)) for x in (y.get("mainEntity") or []) if isinstance(x, dict)]
        o["mixed"] = len(re.findall(r'(?:src|href)="http://(?!www\.w3\.org)[^"]+\.(?:js|css|jpg|jpeg|png|webp|gif|svg)"', r.text, re.I))
        o["img_srcs"] = sorted(set(urljoin(u, x) for x in re.findall(r'<img\b[^>]*\bsrc="([^"]+)"', r.text, re.I) if not x.startswith("data:")))[:40]
        o["visible_q"] = [re.sub(r"<[^>]+>|\s+", " ", q).strip()[:120] for q in re.findall(r"<(?:h[2-4]|summary|dt)\b[^>]*>(.*?)</(?:h[2-4]|summary|dt)>", r.text, re.I | re.S) if "?" in q or "？" in q]
    return o

def audit(host):
    base = f"https://{host}"
    R = {"host": host, "issues": [], "info": {}}
    I = R["issues"].append
    r = get(base + "/")
    if isinstance(r, Exception):
        I(f"HIGH homepage unreachable: {type(r).__name__}"); return R
    R["info"]["home_status"] = r.status_code; R["info"]["home_final"] = r.url; R["info"]["home_time"] = r.elapsed_s
    R["info"]["redirects"] = [h.status_code for h in r.history]
    if r.status_code != 200: I(f"HIGH homepage status {r.status_code}");
    hdr = {k.lower(): v for k, v in r.headers.items()}
    missing = [h for h in SEC if h not in hdr]
    R["info"]["sec_missing"] = missing
    if len(missing) >= 3: I(f"MED security headers missing: {', '.join(missing)}")
    if "noindex" in hdr.get("x-robots-tag", "").lower(): I("HIGH homepage X-Robots-Tag noindex")
    html = r.text if r.status_code == 200 else ""
    f = page_facts(html, base + "/")
    R["home"] = {k: v for k, v in f.items() if k != "hrefs"}
    if f["robots"] and "noindex" in f["robots"].lower(): I("HIGH homepage meta noindex")
    if not f["title"]: I("HIGH homepage no title")
    if not f["desc"]: I("MED homepage no meta description")
    if not f["canonical"]: I("MED homepage no canonical")
    elif urlparse(f["canonical"]).netloc not in (host, urlparse(r.url).netloc): I(f"HIGH homepage canonical other host: {f['canonical']}")
    if f["jsonld_bad"]: I(f"MED homepage {f['jsonld_bad']} JSON-LD block(s) do not parse")
    if not f["viewport"]: I("MED no viewport meta")
    if f["preview_refs"]: I(f"MED homepage has {f['preview_refs']} preview-host references")
    if f["has_wa_or_tel"] and not f["cta_tracker"]: I("MED homepage WhatsApp/tel links but no p1-cta tracker")
    if not f["privacy_link"]: I("LOW homepage has no privacy link")
    # share image
    if not f["og_image"]: I("MED homepage no og:image")
    else:
        oi = get(urljoin(base + "/", f["og_image"]))
        if isinstance(oi, Exception) or oi.status_code != 200 or "image" not in oi.headers.get("content-type", ""):
            I(f"MED og:image not a 200 image: {f['og_image']} -> {getattr(oi,'status_code',type(oi).__name__)} {getattr(oi,'headers',{}).get('content-type','') if not isinstance(oi,Exception) else ''}")
        else:
            R["info"]["og_type"] = oi.headers.get("content-type")
    # http -> https, www
    hp = get(f"http://{host}/", allow=False)
    if not isinstance(hp, Exception):
        R["info"]["http"] = [hp.status_code, hp.headers.get("location")]
        if hp.status_code not in (301, 308): I(f"MED http:// not 301 to https ({hp.status_code})")
    # 404 handling
    nf = get(base + "/zz-audit-missing-page-1204/")
    if not isinstance(nf, Exception):
        R["info"]["404"] = nf.status_code
        if nf.status_code == 200: I("MED missing pages return 200 (soft 404)")
    # privacy
    pv = get(base + "/privacy/")
    R["info"]["privacy"] = getattr(pv, "status_code", None)
    if getattr(pv, "status_code", 0) != 200: I(f"LOW /privacy/ status {getattr(pv,'status_code',None)}")
    # robots
    rb = get(base + "/robots.txt")
    rbt = rb.text if not isinstance(rb, Exception) and rb.status_code == 200 else ""
    R["info"]["robots_status"] = getattr(rb, "status_code", None)
    if not rbt: I("MED robots.txt missing")
    else:
        sm_lines = re.findall(r"(?im)^\s*sitemap:\s*(\S+)", rbt)
        R["info"]["robots_sitemaps"] = sm_lines
        if not sm_lines: I("MED robots.txt has no Sitemap line")
        for s in sm_lines:
            if "preview" in s or "sitemap.txt" in s or urlparse(s).netloc.replace("www.", "") != host.replace("www.", ""):
                I(f"MED robots.txt Sitemap line odd: {s}")
        blk = re.search(r"(?ims)user-agent:\s*\*\s*\n(?:(?!user-agent).)*?^\s*disallow:\s*/\s*$", rbt)
        if blk: I("HIGH robots.txt Disallow: / for all agents")
    # sitemap
    sm = get(base + "/sitemap.xml")
    urls = []
    if isinstance(sm, Exception) or sm.status_code != 200:
        I(f"HIGH sitemap.xml status {getattr(sm,'status_code',type(sm).__name__)}")
    else:
        parsed, err = parse_sitemap(sm.content)
        if parsed is None: I(f"HIGH sitemap.xml not valid XML: {err}")
        else:
            if parsed and parsed[0][0] == "INDEX":
                R["info"]["sitemap_index"] = [p[1] for p in parsed]
                for _, loc in parsed[:6]:
                    sub = get(loc)
                    if not isinstance(sub, Exception) and sub.status_code == 200:
                        p2, e2 = parse_sitemap(sub.content)
                        if p2: urls += [x for x in p2 if x[0] != "INDEX"]
                        else: I(f"HIGH child sitemap bad: {loc}")
                    else: I(f"HIGH child sitemap {loc} -> {getattr(sub,'status_code',None)}")
            else:
                urls = parsed
    R["info"]["sitemap_count"] = len(urls)
    locs = [u for _, u in urls]
    other = [u for u in locs if urlparse(u).netloc.replace("www.", "") != host.replace("www.", "")]
    if other: I(f"HIGH sitemap has {len(other)} URLs on another host e.g. {other[0]}")
    if any("/preview/" in u for u in locs): I("HIGH sitemap has /preview/ URLs")
    dup = len(locs) - len(set(locs))
    if dup: I(f"LOW sitemap has {dup} duplicate URLs")
    if urls:
        lm = sorted([d for d, _ in urls if d], reverse=True)
        R["info"]["sitemap_newest_lastmod"] = lm[0] if lm else None
    # newest articles from sitemap
    art_re = re.compile(r"/(articles|guides|insights|blog|news)/[^/]+")
    arts = sorted([(d, u) for d, u in urls if art_re.search(urlparse(u).path) and not urlparse(u).path.rstrip("/").endswith(("/articles", "/guides", "/insights"))], reverse=True)
    arts_main = [a for a in arts if not re.search(r"/(ms|zh|en)/", urlparse(a[1]).path)]
    R["info"]["articles_in_sitemap"] = len(arts_main)
    R["info"]["newest_articles"] = arts_main[:4]
    # sample check
    sample = [u for _, u in arts_main[:8]]
    fresh = [u for d, u in sorted(urls, reverse=True) if d[:10] >= "2026-12-10" and u not in sample][:10]
    sample += fresh
    rest = [u for u in locs if u not in sample]
    rest = [u for u in rest if u not in sample]
    sample += random.sample(rest, min(len(rest), 22))
    with cf.ThreadPoolExecutor(2) as ex:
        res = list(ex.map(lambda u: check_url(u, host), sample))
    R["sample"] = res
    for o in res:
        u = o["url"]
        if "err" in o: I(f"MED sitemap URL error {o['err']}: {u}"); continue
        if o["st"] in (301, 302, 307, 308): I(f"MED sitemap URL redirects ({o['st']} -> {o.get('loc')}): {u}"); continue
        if o["st"] != 200: I(f"HIGH sitemap URL {o['st']}: {u}"); continue
        if o.get("noindex"): I(f"HIGH sitemap URL is noindex: {u}")
        if o.get("canon") is None: I(f"MED no canonical: {u}")
        elif not o.get("canon_ok"): I(f"MED canonical mismatch: {u} -> {o['canon']}")
        if o.get("jsonld_bad"): I(f"MED JSON-LD parse error: {u}")
        if o.get("cta_gap"): I(f"MED WhatsApp/tel without tracker: {u}")
        if o.get("preview_refs"): I(f"MED preview-host refs: {u}")
        if not o.get("desc"): I(f"LOW no meta description: {u}")
        if o.get("h1") == 0: I(f"LOW no h1: {u}")
    # hreflang reciprocity check on homepage + newest article
    def hreflang_check(u, hl):
        for lang, href in hl.items():
            if lang == "x-default": continue
            if urlparse(href).netloc.replace("www.", "") != host.replace("www.", ""):
                I(f"MED hreflang other host on {u}: {href}"); continue
            t = get(href)
            if isinstance(t, Exception) or t.status_code != 200:
                I(f"HIGH hreflang target {getattr(t,'status_code',None)}: {href} (from {u})"); continue
            back = page_facts(t.text, href)["hreflang"]
            if back and u.rstrip("/") not in [b.rstrip("/") for b in back.values()]:
                I(f"MED hreflang not reciprocal: {href} does not point back to {u}")
        if hl and "x-default" not in hl: I(f"LOW hreflang without x-default: {u}")
    if f["hreflang"]: hreflang_check(r.url, f["hreflang"])
    R["info"]["home_hreflang"] = sorted(f["hreflang"].keys())
    if arts_main:
        na = next((o for o in res if o["url"] == arts_main[0][1]), None)
        if na and na.get("hreflang"): hreflang_check(na["url"], na["hreflang"])
        R["info"]["newest_article_hreflang"] = sorted((na or {}).get("hreflang", {}).keys())
    # ms/zh presence
    for lg in ("ms", "zh"):
        t = get(f"{base}/{lg}/", allow=True)
        R["info"][f"{lg}_home"] = getattr(t, "status_code", None)
    # llms + hub
    ll = get(base + "/llms.txt")
    llt = ll.text if not isinstance(ll, Exception) and ll.status_code == 200 else ""
    R["info"]["llms"] = getattr(ll, "status_code", None)
    if not llt: I("LOW llms.txt missing")
    if arts_main:
        newest = arts_main[0][1]
        path = urlparse(newest).path
        hubpath = "/" + path.strip("/").split("/")[0] + "/"
        if "/workshops/hon-win-motor/" in path: hubpath = "/workshops/hon-win-motor/articles/"
        R["info"]["hub"] = hubpath
        hb = get(base + hubpath)
        hbt = hb.text if not isinstance(hb, Exception) and hb.status_code == 200 else ""
        R["info"]["hub_status"] = getattr(hb, "status_code", None)
        slug = path.rstrip("/").split("/")[-1].replace(".html", "")
        missing_hub = [u for _, u in arts_main[:4] if urlparse(u).path.rstrip("/").split("/")[-1].replace(".html", "") not in hbt]
        missing_llms = [u for _, u in arts_main[:4] if urlparse(u).path.rstrip("/").split("/")[-1].replace(".html", "") not in llt]
        if not hbt: I(f"HIGH article hub {hubpath} status {R['info']['hub_status']}")
        elif missing_hub: I(f"MED newest articles not linked from hub {hubpath}: {[urlparse(u).path for u in missing_hub]}")
        if llt and missing_llms: I(f"LOW newest articles not in llms.txt: {[urlparse(u).path for u in missing_llms]}")
        if re.search(r"coming soon", hbt, re.I): I(f"MED hub {hubpath} still says 'coming soon'")
        R["info"]["newest_article"] = newest

    # ===== 11 Dec additions: entity / AEO / GEO / NAP / crawler access =====
    E = R.setdefault("info", {})
    ld = f.get("ld", [])
    ld_checks(ld, base + "/", I, home=True)
    biz = [o for o in ld if any(BIZ.search(str(t or "")) for t in tlist(o)) and not any(str(t) in ("WebSite", "WebPage") for t in tlist(o))]
    E["entity_types"] = sorted(set(str(t) for o in biz for t in tlist(o)))
    if not biz: I("HIGH homepage has no Organization/LocalBusiness entity in JSON-LD (GEO entity clarity)")
    else:
        b0 = biz[0]
        miss = [k for k in ("name", "url", "telephone", "address", "image", "sameAs") if not b0.get(k)]
        if any(re.search(r"LocalBusiness|AutoRepair|Store|AutoBody|AutoWash|Dealer|Restaurant|Food|Gym|HealthClub|Contractor", str(tlist(b0)), re.I) for _ in [0]):
            miss += [k for k in ("geo", "openingHoursSpecification") if not b0.get(k) and not (k == "openingHoursSpecification" and b0.get("openingHours"))]
        E["entity_missing"] = miss
        sa = b0.get("sameAs") or []
        sa = [sa] if isinstance(sa, str) else sa
        E["sameAs"] = sa[:8]
        if "sameAs" in miss: I("MED business entity has no sameAs (GBP/Facebook/Instagram links) for entity matching")
        if "telephone" in miss or "address" in miss: I(f"MED business entity missing {', '.join(k for k in ('telephone','address') if k in miss)}")
        if not any("google" in str(x) or "g.page" in str(x) or "maps.app" in str(x) for x in sa) and sa: I("LOW sameAs has no Google Business Profile / Maps link")
        E["schema_phone"] = re.sub(r"\D", "", str(b0.get("telephone") or ""))[-8:]
    if not any("WebSite" in str(tlist(o)) for o in ld): I("LOW homepage has no WebSite node")
    E["home_faq_ld"] = any("FAQPage" in str(tlist(o)) for o in ld)
    E["home_faq_visible"] = f.get("faq_visible")
    if E["home_faq_ld"] and not f.get("faq_visible"): I("MED homepage FAQPage schema without visible FAQ block")
    if not f.get("faq_visible"): I("LOW homepage has no visible FAQ / Q&A block (AEO answer-ready)")
    E["home_words"] = f.get("words"); E["home_title_len"] = len(f.get("title") or ""); E["home_desc_len"] = len(f.get("desc") or "")
    if (f.get("words") or 0) < 250: I(f"MED homepage thin: ~{f.get('words')} words of body text")
    if f.get("title") and len(f["title"]) > 70: I(f"LOW homepage title {len(f['title'])} chars (cut in results)")
    if f.get("desc") and not (70 <= len(f["desc"]) <= 170): I(f"LOW homepage meta description {len(f['desc'])} chars")
    if f.get("h1", 0) != 1: I(f"MED homepage has {f.get('h1')} <h1> tags")
    if f.get("img_no_alt"): I(f"LOW homepage {f['img_no_alt']}/{f['img_count']} images without alt")
    E["home_lang"] = f.get("lang")
    if not f.get("lang"): I("LOW <html> has no lang attribute")
    # og:image jpeg + size
    if f.get("og_image") and E.get("og_type"):
        if "jpeg" not in E["og_type"] and "jpg" not in E["og_type"]: I(f"LOW share image is {E['og_type']}, rule wants JPG 1200x630")
        else:
            try:
                bts = S.get(urljoin(base + "/", f["og_image"]), timeout=T).content
                i = 2
                while i < len(bts) - 9:
                    if bts[i] != 0xFF: break
                    mk = bts[i+1]; ln = int.from_bytes(bts[i+2:i+4], "big")
                    if mk in (0xC0, 0xC1, 0xC2):
                        hgt = int.from_bytes(bts[i+5:i+7], "big"); wdt = int.from_bytes(bts[i+7:i+9], "big")
                        E["og_size"] = [wdt, hgt]
                        if wdt < 1200 or hgt < 600: I(f"LOW share image {wdt}x{hgt}, under 1200x630")
                        break
                    i += 2 + ln
            except Exception: pass
    # NAP: phone numbers seen across sample vs schema
    tels = set(f.get("tels") or []); was = set(f.get("was") or [])
    for o in res:
        tels |= set(o.get("tels") or []); was |= set(o.get("was") or [])
    E["tels"] = sorted(tels); E["was"] = sorted(was)
    sp = E.get("schema_phone")
    if sp and (tels | was) and sp not in (tels | was): I(f"MED NAP: schema telephone ...{sp} not among tel:/WhatsApp links {sorted(tels | was)}")
    if len(tels) > 2: I(f"MED NAP: {len(tels)} different tel: numbers across pages {sorted(tels)}")
    # sampled-page AEO/onpage rollups
    ok = [o for o in res if o.get("st") == 200 and "title" in o]
    if ok:
        titles = {}
        for o in ok: titles.setdefault(o["title"], []).append(o["url"])
        d = {t: v for t, v in titles.items() if len(v) > 1 and t}
        if d: I(f"MED duplicate titles on {sum(len(v) for v in d.values())} sampled pages e.g. '{list(d)[0][:60]}'")
        multi_h1 = [o["url"] for o in ok if o.get("h1", 0) > 1]
        if multi_h1: I(f"LOW {len(multi_h1)} sampled pages have >1 <h1> e.g. {multi_h1[0]}")
        longt = [o["url"] for o in ok if o.get("tlen", 0) > 70]
        if len(longt) >= 3: I(f"LOW {len(longt)}/{len(ok)} sampled titles over 70 chars")
        thin = [o["url"] for o in ok if (o.get("words") or 0) < 300 and not re.search(r"/(contact|privacy|terms|thank|404)", o["url"])]
        E["thin_sample"] = thin[:10]
        if len(thin) >= 3: I(f"MED {len(thin)}/{len(ok)} sampled pages under 300 words e.g. {thin[:3]}")
        faq_mis = [o["url"] for o in ok if o.get("has_faq_ld") and not o.get("faq_visible")]
        if faq_mis: I(f"MED {len(faq_mis)} pages with FAQPage schema but no visible FAQ e.g. {faq_mis[0]}")
        no_crumb = [o["url"] for o in ok if not o.get("has_crumb") and urlparse(o["url"]).path.strip("/")]
        E["no_breadcrumb"] = len(no_crumb)
        if len(no_crumb) > len(ok) * 0.5: I(f"LOW {len(no_crumb)}/{len(ok)} inner pages without BreadcrumbList")
        faq_pages = [o for o in ok if o.get("faq_visible") or o.get("has_faq_ld")]
        E["faq_share"] = f"{len(faq_pages)}/{len(ok)}"
        if len(faq_pages) < len(ok) * 0.3: I(f"MED only {len(faq_pages)}/{len(ok)} sampled pages have an FAQ / Q&A block (AEO)")
        ldi = [x for o in ok for x in o.get("ld_issues", [])]
        for x in sorted(set(ldi))[:6]: I(x)
        if len(set(ldi)) > 6: I(f"MED +{len(set(ldi)) - 6} more schema issues on sampled pages")
        noalt = sum(1 for o in ok if (o.get("img_no_alt") or 0) > 0)
        if noalt > len(ok) * 0.3: I(f"LOW {noalt}/{len(ok)} sampled pages have images without alt")
        # orphan check: sampled URL linked from no other sampled page / homepage
        linked = set(h.rstrip("/") for h in [urljoin(base + "/", x).split("#")[0] for x in f.get("hrefs", [])])
        for o in ok: linked |= set(o.get("internal_links", []))
        orph = [o["url"] for o in ok if o["url"].rstrip("/") not in linked and o["url"].rstrip("/") != base]
        E["weakly_linked_sample"] = orph[:10]
        if len(orph) > len(ok) * 0.5: I(f"LOW {len(orph)}/{len(ok)} sampled pages not linked from home or other sampled pages (check internal links)")
    E["home_internal_links"] = len(set(urljoin(base + "/", x) for x in f.get("hrefs", []) if urlparse(urljoin(base + "/", x)).netloc.replace("www.", "") == host.replace("www.", "")))
    # robots: AI + search crawler access
    if rbt:
        groups = re.split(r"(?im)^(?=user-agent:)", rbt)
        blocked = []
        for g in groups:
            uas = re.findall(r"(?im)^user-agent:\s*(\S+)", g)
            if re.search(r"(?im)^\s*disallow:\s*/\s*$", g):
                blocked += [u for u in uas if u != "*"]
        E["robots_blocked_bots"] = blocked
        bad = [b for b in blocked if b.lower() in [x.lower() for x in AI_BOTS]]
        if bad: I(f"HIGH robots.txt blocks {bad} (crawler access rule: allow search + AI crawlers)")
        if re.search(r"(?im)^\s*sitemap:.*sitemap\.txt", rbt): I("MED robots.txt still lists sitemap.txt (rule: sitemap.xml only)")
    st = get(base + "/sitemap.txt", allow=False)
    E["sitemap_txt"] = getattr(st, "status_code", None)
    if getattr(st, "status_code", 0) == 200: I("LOW /sitemap.txt still served (rule: sitemap.xml only)")
    # sitemap lastmod freshness + hygiene
    if urls:
        nl = [d for d, _ in urls if d]
        E["lastmod_share"] = f"{len(nl)}/{len(urls)}"
        if len(nl) < len(urls) * 0.5: I(f"LOW sitemap lastmod on only {len(nl)}/{len(urls)} URLs")
        if nl and max(nl)[:10] < "2026-11-27": I(f"MED sitemap newest lastmod {max(nl)[:10]} (no fresh content in 2 weeks)")
    # llms.txt quality
    if llt:
        E["llms_bytes"] = len(llt); E["llms_links"] = len(re.findall(r"https?://", llt))
        if not llt.lstrip().startswith("#"): I("LOW llms.txt does not start with '# <name>' heading")
        if E["llms_links"] < 5: I(f"LOW llms.txt has only {E['llms_links']} links")
        if biz and biz[0].get("name") and str(biz[0]["name"]).split()[0].lower() not in llt.lower(): I("LOW llms.txt does not name the business")
    # MY sites: Rule 6 hreflang on homepage
    my = host.endswith(".my") or host.endswith(".com.my") or host in ("rasasayangautomotive.com", "mrsmartkey.com", "biyhomestore.com", "www.biyhomestore.com", "eunicesimgifts.com", "donutgrandhome.com", "jbstaycations.com", "mcsautospray.com.my", "jktransmissionspecialist.com")
    E["my_site"] = my
    if my:
        hl = set(f.get("hreflang", {}).keys())
        want = {"ms", "zh"}
        have = {k.split("-")[0] for k in hl}
        if not want <= have: I(f"MED MY site homepage hreflang missing {sorted(want - have)} (Rule 6), has {sorted(hl)}")
        for lg in ("ms", "zh"):
            if E.get(f"{lg}_home") not in (200, None) and lg in have: I(f"HIGH /{lg}/ returns {E.get(f'{lg}_home')}")
    else:
        if f.get("hreflang") and any(k.split("-")[0] in ("ms", "zh") for k in f["hreflang"]): I("LOW non-MY site has ms/zh hreflang (Rule 6: SG sites English only)")
    # newest article checks: Article schema, author, date
    if arts_main:
        na = next((o for o in res if o["url"] == arts_main[0][1]), None)
        if na and na.get("st") == 200:
            at = na.get("ld_types", [])
            E["newest_article_types"] = at
            if not any(t in at for t in ("Article", "BlogPosting", "NewsArticle", "TechArticle")): I(f"MED newest article has no Article/BlogPosting schema: {na['url']}")
            if not na.get("faq_visible"): I(f"LOW newest article has no visible FAQ block: {na['url']}")
    # home speed / size
    E["home_kb"] = round(len(r.content) / 1024)
    if r.elapsed_s and r.elapsed_s > 3: I(f"MED homepage HTML took {r.elapsed_s}s")
    try: extras(R, host, base, res, urls)
    except Exception as e: I(f"LOW extras crashed: {e!r}")
    return R

def head_status(u):
    time.sleep(0.25)
    try:
        r = S.head(u, timeout=T, allow_redirects=True)
        if r.status_code in (405, 403, 501):
            r = S.get(u, timeout=T, allow_redirects=True, stream=True); r.close()
        return r.status_code
    except Exception as e:
        return type(e).__name__

def _norm(q):
    return re.sub(r"[^\w一-鿿]+", " ", (q or "").lower()).strip()

def extras(R, host, base, res, urls):
    """12 Dec additions: broken internal links, broken images, hreflang targets on sampled pages,
    FAQ schema questions not visible, mixed content, fresh-page thin check, future lastmod."""
    I = R["issues"].append; E = R["info"]
    ok = [o for o in res if o.get("st") == 200 and "title" in o]
    # broken internal links (unique, cap 25, skip assets/mailto)
    links = []
    for o in ok:
        for l in o.get("internal_links", []):
            if l not in links and not re.search(r"\.(jpg|jpeg|png|webp|gif|svg|pdf|css|js|xml|txt|ico|woff2?)$", l, re.I) and "/cdn-cgi/" not in l:
                links.append(l)
    random.shuffle(links)
    bad = []
    for l in links[:25]:
        st = head_status(l)
        if st != 200: bad.append((l, st))
    E["links_checked"] = min(len(links), 25); E["links_bad"] = bad
    b404 = [b for b in bad if b[1] in (404, 410)]
    if b404: I(f"HIGH {len(b404)} broken internal links (of {min(len(links),25)} checked) e.g. {b404[:3]}")
    oth = [b for b in bad if b[1] not in (404, 410)]
    if oth: I(f"LOW internal links not 200 (check): {oth[:3]}")
    # broken images (unique, cap 15)
    imgs = []
    for o in ok:
        for x in o.get("img_srcs", []) + ([urljoin(o["url"], o["og_image"])] if o.get("og_image") else []):
            if x not in imgs: imgs.append(x)
    random.shuffle(imgs)
    bi = [(x, s) for x in imgs[:15] for s in [head_status(x)] if s != 200]
    E["imgs_checked"] = min(len(imgs), 15); E["imgs_bad"] = bi
    if bi: I(f"MED {len(bi)} images/share images not loading (of {min(len(imgs),15)} checked) e.g. {bi[:3]}")
    # hreflang targets on sampled pages (Rule 6: switch never to a missing page)
    hts = []
    for o in ok:
        for lg, href in (o.get("hreflang") or {}).items():
            if lg != "x-default" and href not in hts and href.rstrip("/") != o["url"].rstrip("/"): hts.append(href)
    random.shuffle(hts)
    hb = [(h, s) for h in hts[:12] for s in [head_status(h)] if s != 200]
    E["hreflang_checked"] = min(len(hts), 12); E["hreflang_bad"] = hb
    if hb: I(f"HIGH {len(hb)} hreflang/language-switch targets not 200 (of {min(len(hts),12)}) e.g. {hb[:3]}")
    # FAQ schema questions not visible on page
    mism = []
    for o in ok:
        qs = o.get("faq_q_ld") or []
        if not qs: continue
        vis = " | ".join(_norm(v) for v in o.get("visible_q", []))
        miss = [q for q in qs if _norm(q)[:40] and _norm(q)[:40] not in vis]
        if len(miss) > len(qs) / 2: mism.append((o["url"], len(miss), len(qs)))
    E["faq_q_mismatch"] = mism[:10]
    if mism: I(f"MED {len(mism)} pages where most FAQPage questions are not visible headings on the page e.g. {mism[:2]}")
    # mixed content
    mx = [o["url"] for o in ok if o.get("mixed")]
    if mx: I(f"MED {len(mx)} pages load http:// assets (mixed content) e.g. {mx[:2]}")
    # fresh pages (lastmod >= 10 Dec) thin check, CJK-aware
    fresh = {u for d, u in urls if d[:10] >= "2026-12-10"}
    E["fresh_in_sitemap"] = len(fresh)
    ft = [(o["url"], o.get("words")) for o in ok if o["url"] in fresh and (o.get("words") or 0) < 400 and not re.search(r"/(zh)/", o["url"]) and not re.search(r"/(contact|privacy|terms|thank)", o["url"])]
    if ft: I(f"HIGH {len(ft)} pages changed/added since 10 Dec are under 400 words (Rule no. 1) e.g. {ft[:3]}")
    # future lastmod
    fut = [u for d, u in urls if d[:10] > "2026-12-13"]
    if fut: I(f"LOW {len(fut)} sitemap URLs with lastmod in the future e.g. {fut[:2]}")
    # newest articles: missing hero/og image, Article dates without offset handled in ld_checks
    for o in ok[:8]:
        if re.search(r"/(articles|guides|blog)/[^/]+", o["url"]) and not o.get("og_image"): I(f"MED article without og:image: {o['url']}")

def audit_preview(slug):
    out = {"slug": slug, "hosts": {}}
    for h in ("pageonesingapore.com", "autoseo.my"):
        u = f"https://{h}/preview/{slug}/"
        r = get(u)
        if isinstance(r, Exception): out["hosts"][h] = type(r).__name__; continue
        if r.status_code != 200: out["hosts"][h] = r.status_code; continue
        f = page_facts(r.text, u)
        out["hosts"][h] = {"st": 200, "x_robots": r.headers.get("x-robots-tag"), "meta_robots": f["robots"],
                           "title": f["title"], "canonical": f["canonical"]}
    return out

def main():
    only = sys.argv[1:]
    hosts = only or cfg["live"]
    results = {}
    with cf.ThreadPoolExecutor(3) as ex:
        futs = {ex.submit(audit, h): h for h in hosts}
        for fu in cf.as_completed(futs):
            h = futs[fu]
            try: results[h] = fu.result()
            except Exception as e: results[h] = {"host": h, "issues": [f"HIGH audit crashed: {e!r}"]}
            print(h, len(results[h]["issues"]), flush=True)
    # Hon Win sub-site
    for sub in cfg["subsites"]:
        r = get(sub)
        results[sub] = {"host": sub, "issues": [], "info": {"status": getattr(r, "status_code", None)}}
        if not isinstance(r, Exception) and r.status_code == 200:
            f = page_facts(r.text, sub); results[sub]["home"] = {k: v for k, v in f.items() if k != "hrefs"}
            if f["robots"] and "noindex" in f["robots"]: results[sub]["issues"].append("HIGH noindex")
    prev = [audit_preview(s) for s in cfg["previews"]]
    rob = {}
    for h in ("pageonesingapore.com", "autoseo.my"):
        t = get(f"https://{h}/robots.txt"); rob[h] = t.text[:3000] if not isinstance(t, Exception) else None
    import os; os.makedirs("audit-2026-12-12/out", exist_ok=True)
    json.dump({"sites": results, "previews": prev, "preview_host_robots": rob}, open("audit-2026-12-12/out/results.json", "w"), indent=1)
    with open("audit-2026-12-12/out/summary.md", "w") as fh:
        for h in sorted(results):
            iss = results[h]["issues"]
            fh.write(f"## {h} ({len(iss)})\n" + "".join(f"- {i}\n" for i in iss) + "\n")

if __name__ == "__main__":
    main()
