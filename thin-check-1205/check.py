#!/usr/bin/env python3
"""GET-only check of pages built up on 4-5 Dec: status, noindex, canonical, body words, JSON-LD parses, sitemap lastmod."""
import json, re, time
from urllib.parse import urlparse
import requests
UA = "Mozilla/5.0 (compatible; PageOneSiteAudit/1.0; GET-only)"
s = requests.Session(); s.headers["User-Agent"] = UA
urls = [l.strip() for l in open("thin-check-1205/urls.txt") if l.strip() and not l.startswith("#")]
def words(html):
    h = re.sub(r"(?is)<(script|style|noscript|svg|nav|header|footer|template)\b.*?</\1>", " ", html)
    t = re.sub(r"(?s)<[^>]+>", " ", re.sub(r"(?is)<!--.*?-->", " ", h))
    t = re.sub(r"&[a-z#0-9]+;", " ", t)
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’-]*", t)) + len(re.findall(r"[一-鿿]", t)) // 2
smap = {}
def lastmod(u):
    host = urlparse(u).netloc
    if host not in smap:
        try: smap[host] = s.get(f"https://{host}/sitemap.xml", timeout=25).text
        except Exception: smap[host] = ""
    m = re.search(r"<loc>\s*" + re.escape(u) + r"\s*</loc>\s*<lastmod>([^<]+)</lastmod>", smap[host])
    return m.group(1)[:10] if m else None
out = []
for u in urls:
    o = {"u": u}
    try:
        r = s.get(u, timeout=25, allow_redirects=False); o["st"] = r.status_code
        if r.status_code == 200:
            html = r.text
            m = re.search(r'<meta[^>]+name=["\']robots["\'][^>]*content=["\']([^"\']+)', html, re.I)
            o["noindex"] = bool(m and "noindex" in m.group(1).lower())
            c = re.search(r'<link[^>]+rel=["\']canonical["\'][^>]*href=["\']([^"\']+)', html, re.I)
            o["canon_ok"] = bool(c) and c.group(1).replace("&amp;", "&").rstrip("/") == u.rstrip("/")
            o["w"] = words(html)
            bad = 0
            for b in re.findall(r'(?is)<script[^>]+application/ld\+json[^>]*>(.*?)</script>', html):
                try: json.loads(b)
                except Exception: bad += 1
            o["ld_bad"] = bad
            o["lastmod"] = lastmod(u)
    except Exception as e:
        o["err"] = type(e).__name__
    out.append(o); time.sleep(0.2)
json.dump(out, open("thin-check-1205/out.json", "w"), indent=1)
flag = [o for o in out if o.get("st") != 200 or o.get("noindex") or not o.get("canon_ok") or o.get("w", 0) < 450 or o.get("ld_bad")]
open("thin-check-1205/summary.txt", "w").write(f"{len(out)} pages, {len(flag)} flagged\n" + "\n".join(json.dumps(f) for f in flag))
