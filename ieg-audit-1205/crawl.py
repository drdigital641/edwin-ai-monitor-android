#!/usr/bin/env python3
"""GET-only crawl of ieg-interior.com.sg: sitemap + internal links. Per page: status, title, meta desc, h1, canonical, robots, words, JSON-LD types, internal out-links."""
import json, re, time, collections
from urllib.parse import urljoin, urlparse
import requests
HOST = "ieg-interior.com.sg"; BASE = f"https://{HOST}/"
s = requests.Session(); s.headers["User-Agent"] = "Mozilla/5.0 (compatible; PageOneSiteAudit/1.0; GET-only)"
def words(html):
    h = re.sub(r"(?is)<(script|style|noscript|svg|nav|header|footer|template)\b.*?</\1>", " ", html)
    t = re.sub(r"(?s)<[^>]+>", " ", re.sub(r"(?is)<!--.*?-->", " ", h))
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’-]*", re.sub(r"&[a-z#0-9]+;", " ", t)))
def g(p, html, f=re.I|re.S):
    m = re.search(p, html, f); return re.sub(r"\s+", " ", m.group(1)).strip() if m else None
res = {"robots": None, "sitemap_urls": [], "pages": {}, "headers": {}, "extra": {}}
r = s.get(BASE + "robots.txt", timeout=25); res["robots"] = [r.status_code, r.text[:600]]
sm = s.get(BASE + "sitemap.xml", timeout=25).text
res["sitemap_urls"] = re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", sm)
for p in ["http://ieg-interior.com.sg/", "https://www.ieg-interior.com.sg/", "http://www.ieg-interior.com.sg/", "https://ieg-interior.com.sg/index.html", "https://ieg-interior.com.sg/about", "https://ieg-interior.com.sg/nope-404-test/", "https://pageonesingapore.com/preview/interior-empire/"]:
    try:
        x = s.get(p, timeout=25, allow_redirects=False); res["extra"][p] = [x.status_code, x.headers.get("location"), x.headers.get("x-robots-tag")]
    except Exception as e: res["extra"][p] = [type(e).__name__]
queue = collections.deque(u for u in res["sitemap_urls"]); seen = set(queue)
inlinks = collections.Counter()
while queue and len(res["pages"]) < 400:
    u = queue.popleft(); o = {}
    try:
        x = s.get(u, timeout=25, allow_redirects=False); o["st"] = x.status_code
        if u.rstrip("/") == BASE.rstrip("/"):
            res["headers"] = dict(x.headers); o["bytes"] = len(x.content); o["ms"] = int(x.elapsed.total_seconds()*1000)
        if x.status_code in (301, 302): o["loc"] = x.headers.get("location")
        if x.status_code == 200 and "html" in x.headers.get("content-type", ""):
            h = x.text
            o["title"] = g(r"<title[^>]*>(.*?)</title>", h)
            o["desc"] = g(r'<meta[^>]+name=["\']description["\'][^>]*content=["\']([^"\']*)', h)
            o["h1"] = g(r"<h1[^>]*>(.*?)</h1>", h); o["h1"] = re.sub(r"<[^>]+>", "", o["h1"] or "") or None
            o["h1n"] = len(re.findall(r"<h1\b", h, re.I))
            o["canon"] = g(r'<link[^>]+rel=["\']canonical["\'][^>]*href=["\']([^"\']+)', h)
            o["robots"] = g(r'<meta[^>]+name=["\']robots["\'][^>]*content=["\']([^"\']+)', h)
            o["xrobots"] = x.headers.get("x-robots-tag")
            o["w"] = words(h); o["bytes"] = len(x.content)
            types = []; bad = 0
            for b in re.findall(r'(?is)<script[^>]+application/ld\+json[^>]*>(.*?)</script>', h):
                try:
                    d = json.loads(b)
                    def walk(n):
                        if isinstance(n, dict):
                            t = n.get("@type");
                            if t: types.append(t if isinstance(t, str) else "/".join(t))
                            for v in n.values(): walk(v)
                        elif isinstance(n, list):
                            for v in n: walk(v)
                    walk(d)
                except Exception: bad += 1
            o["ld"] = sorted(set(types)); o["ld_bad"] = bad
            o["preview_refs"] = len(re.findall(r"pageonesingapore\.com/preview", h))
            o["imgs_no_alt"] = len([i for i in re.findall(r"<img\b[^>]*>", h, re.I) if not re.search(r'\balt=["\'][^"\']', i)])
            o["imgs_no_dim"] = len([i for i in re.findall(r"<img\b[^>]*>", h, re.I) if "width=" not in i])
            outs = set()
            for a in re.findall(r'<a\b[^>]*href=["\']([^"\'#]+)', h, re.I):
                v = urljoin(u, a.strip())
                pu = urlparse(v)
                if pu.netloc == HOST and not re.search(r"\.(jpg|png|webp|pdf|js|css|txt|xml)$", pu.path):
                    v = f"https://{HOST}{pu.path}"; outs.add(v)
            o["out"] = len(outs)
            for v in outs:
                inlinks[v] += 1
                if v not in seen: seen.add(v); queue.append(v)
    except Exception as e: o["err"] = type(e).__name__
    res["pages"][u] = o; time.sleep(0.15)
for u, o in res["pages"].items(): o["in"] = inlinks.get(u, 0)
res["not_in_sitemap"] = [u for u, o in res["pages"].items() if o.get("st") == 200 and u not in res["sitemap_urls"]]
json.dump(res, open("ieg-audit-1205/crawl.json", "w"), indent=1)
