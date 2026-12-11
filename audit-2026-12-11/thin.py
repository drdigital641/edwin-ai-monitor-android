#!/usr/bin/env python3
"""Pass 2 (GET-only): every English sitemap URL per site (cap 220): status, noindex, canonical, body word count
(nav/header/footer/script stripped) to find thin pages; plus Rule 6 twin coverage for articles on /ms/ /zh/ sites."""
import json, re, sys, time, concurrent.futures as cf
from urllib.parse import urlparse
import xml.etree.ElementTree as ET
import requests
UA = "Mozilla/5.0 (compatible; PageOneSiteAudit/1.1; GET-only)"
cfg = json.load(open("audit-2026-12-11/sites.json"))
NS = "{http://www.sitemaps.org/schemas/sitemap/0.9}"

def sess():
    s = requests.Session(); s.headers["User-Agent"] = UA; return s

def sitemap_urls(s, host):
    out = []
    try:
        r = s.get(f"https://{host}/sitemap.xml", timeout=25)
        root = ET.fromstring(r.content)
    except Exception:
        return out
    if root.tag.endswith("sitemapindex"):
        for sm in root.iter(NS + "sitemap"):
            try:
                rr = s.get(sm.findtext(NS + "loc").strip(), timeout=25)
                out += [(u.findtext(NS + "loc") or "").strip() for u in ET.fromstring(rr.content).iter(NS + "url")]
            except Exception:
                pass
    else:
        out = [(u.findtext(NS + "loc") or "").strip() for u in root.iter(NS + "url")]
    return out

def words(html):
    h = re.sub(r"(?is)<(script|style|noscript|svg|nav|header|footer|template)\b.*?</\1>", " ", html)
    h = re.sub(r"(?is)<!--.*?-->", " ", h)
    t = re.sub(r"(?s)<[^>]+>", " ", h)
    t = re.sub(r"&[a-z#0-9]+;", " ", t)
    cjk = len(re.findall(r"[一-鿿]", t))
    w = len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’-]*", t))
    return w + cjk // 2

def lang_of(path):
    m = re.match(r"^/(ms|zh|en)(/|$)", path)
    return m.group(1) if m else "en"

def audit(host):
    s = sess()
    urls = list(dict.fromkeys(sitemap_urls(s, host)))
    en = [u for u in urls if lang_of(urlparse(u).path) == "en"]
    res = {"host": host, "total": len(urls), "en": len(en), "pages": [], "twins": None}
    paths = set(urlparse(u).path for u in urls)
    langs = {lang_of(p) for p in paths}
    if "ms" in langs or "zh" in langs:
        arts = [p for p in paths if lang_of(p) == "en" and re.match(r"^/(articles|guides|insights)/[^/]+", p)]
        miss = []
        for p in arts:
            need = [l for l in ("ms", "zh") if l in langs]
            lack = [l for l in need if f"/{l}{p}" not in paths]
            if lack: miss.append((p, lack))
        res["twins"] = {"en_articles": len(arts), "missing": sorted(miss)}
    for u in en[:300]:
        try:
            r = s.get(u, timeout=25, allow_redirects=False)
        except Exception as e:
            res["pages"].append({"u": u, "err": type(e).__name__}); continue
        o = {"u": u, "st": r.status_code}
        if r.status_code == 200 and "html" in r.headers.get("content-type", ""):
            html = r.text
            m = re.search(r'<meta[^>]+name=["\']robots["\'][^>]*content=["\']([^"\']+)', html, re.I)
            o["noindex"] = bool(m and "noindex" in m.group(1).lower()) or "noindex" in r.headers.get("x-robots-tag", "").lower()
            c = re.search(r'<link[^>]+rel=["\']canonical["\'][^>]*href=["\']([^"\']+)', html, re.I)
            o["canon_ok"] = bool(c) and c.group(1).replace("&amp;", "&").rstrip("/") == u.rstrip("/")
            o["w"] = words(html)
            t = re.search(r"<title[^>]*>(.*?)</title>", html, re.I | re.S)
            o["t"] = re.sub(r"\s+", " ", t.group(1)).strip()[:80] if t else ""
            if o["w"] < 400:
                strip = lambda x: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", x)).strip()[:90]
                o["h1"] = [strip(x) for x in re.findall(r"(?is)<h1\b[^>]*>(.*?)</h1>", html)][:2]
                o["h2"] = [strip(x) for x in re.findall(r"(?is)<h2\b[^>]*>(.*?)</h2>", html)][:8]
                o["faq"] = bool(re.search(r"FAQPage|<details\b", html))
        res["pages"].append(o)
        time.sleep(0.15)
    return res

def main():
    hosts = sys.argv[1:] or [h for h in cfg["live"] if h not in ("pageone.sg",) and h not in ("snapsg.com", "autotexautoparts.com.sg", "nygroup.com.sg")]
    out = {}
    with cf.ThreadPoolExecutor(5) as ex:
        for r in ex.map(audit, hosts):
            out[r["host"]] = r; print(r["host"], r["total"], flush=True)
    json.dump(out, open("audit-2026-12-11/out/thin.json", "w"), indent=0)

main()
