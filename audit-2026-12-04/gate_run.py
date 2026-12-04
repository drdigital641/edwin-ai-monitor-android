#!/usr/bin/env python3
"""Run the runner-article quality gate (gate.py) on the newest 3 EN articles of every live site (GET-only)."""
import json, re, sys, time, importlib.util
from urllib.parse import urlparse
import xml.etree.ElementTree as ET
import requests
spec = importlib.util.spec_from_file_location("gate", "audit-2026-12-04/gate.py"); gate = importlib.util.module_from_spec(spec); spec.loader.exec_module(gate)
S = requests.Session(); S.headers["User-Agent"] = "Mozilla/5.0 (compatible; PageOneSiteAudit/1.0; GET-only)"
NS = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
cfg = json.load(open("audit-2026-12-04/sites.json"))
skip = {"snapsg.com", "autotexautoparts.com.sg", "nygroup.com.sg", "eunicesimgifts.com"}
def g(u):
    try:
        r = S.get(u, timeout=25); return r.text if r.status_code == 200 else None
    except Exception: return None
out = {}
for host in cfg["live"]:
    if host in skip: continue
    try: root = ET.fromstring(S.get(f"https://{host}/sitemap.xml", timeout=25).content)
    except Exception: out[host] = {"err": "sitemap"}; continue
    rows = [((u.findtext(NS + "lastmod") or ""), (u.findtext(NS + "loc") or "").strip()) for u in root.iter(NS + "url")]
    arts = sorted([r for r in rows if re.match(r"^/(articles|guides|insights)/[^/]+", urlparse(r[1]).path) and not re.match(r"^/(ms|zh)/", urlparse(r[1]).path)], reverse=True)
    if host == "sgcarworkshop.sg": arts = [a for a in arts if "/guides/" in a[1]]
    style = "noslash" if "dannychua" in host else "slash"
    res = []
    for i, (lm, u) in enumerate(arts[:3]):
        new = g(u); prev = g(arts[i + 1][1]) if i + 1 < len(arts) else None
        hubp = "/" + urlparse(u).path.strip("/").split("/")[0] + "/"
        hub = g(f"https://{host}{hubp}") or g(f"https://{host}/articles.html")
        if not new: res.append({"u": u, "lastmod": lm, "err": "fetch"}); continue
        try: fails, warns = gate.check_article(new, prev, hub, host.replace("www.", ""), style)
        except Exception as e: fails, warns = [f"gate crashed {e!r}"], []
        def ogi(h):
            m = re.search(r'property=["\']og:image["\'][^>]*content=["\']([^"\']+)', h or "") or re.search(r'content=["\']([^"\']+)["\'][^>]*property=["\']og:image["\']', h or "")
            return m.group(1) if m else None
        ldimg = re.findall(r'"image"\s*:\s*"([^"]+)"', new)[:3]
        res.append({"u": u, "lastmod": lm, "fails": fails, "warns": warns, "og": ogi(new), "prev_og": ogi(prev), "ld_img": ldimg})
        time.sleep(0.3)
    out[host] = res; print(host, sum(len(r.get("fails", [])) for r in res), flush=True)
import os; os.makedirs("audit-2026-12-04/out", exist_ok=True)
json.dump(out, open("audit-2026-12-04/out/gate.json", "w"), indent=1)
