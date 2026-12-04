#!/usr/bin/env python3
"""GET-only HTTP SEO audit of live client sites (4 Dec 2026). Writes out/results.json.
Gentle on the shared Bluehost server: few workers, small per-site URL samples."""
import json, re, random, time, sys, concurrent.futures as cf
from urllib.parse import urljoin, urlparse
import xml.etree.ElementTree as ET
import requests

UA = "Mozilla/5.0 (compatible; PageOneSiteAudit/1.0; GET-only)"
S = requests.Session(); S.headers["User-Agent"] = UA
T = 25
random.seed(1204)
cfg = json.load(open("audit-2026-12-04/sites.json"))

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
    f["h1"] = len(re.findall(r"<h1\b", html, re.I))
    f["cta_tracker"] = bool(re.search(r"p1-cta|p1cta|cta-track|ctaTrack", html, re.I))
    f["has_wa_or_tel"] = bool(re.search(r'href="(https://wa\.me|https://api\.whatsapp|tel:)', html, re.I))
    f["privacy_link"] = bool(re.search(r'href="[^"]*privacy', html, re.I))
    f["preview_refs"] = len(re.findall(r'(pageonesingapore\.com|autoseo\.my)/preview/', html))
    f["hrefs"] = re.findall(r'href="([^"#?]+)"', html)
    return f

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
        o["h1"] = f["h1"]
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
    sample = [u for _, u in arts_main[:6]]
    rest = [u for u in locs if u not in sample]
    sample += random.sample(rest, min(len(rest), 24))
    with cf.ThreadPoolExecutor(3) as ex:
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
    return R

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
    with cf.ThreadPoolExecutor(4) as ex:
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
    import os; os.makedirs("audit-2026-12-04/out", exist_ok=True)
    json.dump({"sites": results, "previews": prev, "preview_host_robots": rob}, open("audit-2026-12-04/out/results.json", "w"), indent=1)
    with open("audit-2026-12-04/out/summary.md", "w") as fh:
        for h in sorted(results):
            iss = results[h]["issues"]
            fh.write(f"## {h} ({len(iss)})\n" + "".join(f"- {i}\n" for i in iss) + "\n")

if __name__ == "__main__":
    main()
