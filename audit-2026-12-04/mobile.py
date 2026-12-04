#!/usr/bin/env python3
"""390px check: homepage + newest article per site; records horizontal overflow and takes a JPG."""
import json, os, re
from playwright.sync_api import sync_playwright
d = json.load(open("audit-2026-12-04/out/results.json"))
os.makedirs("audit-2026-12-04/out/shots", exist_ok=True)
out = {}
with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=1,
                        user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) PageOneSiteAudit/1.0")
    for h, r in sorted(d["sites"].items()):
        if h.startswith("http") or h in ("autotexautoparts.com.sg","snapsg.com"): continue
        urls = [("home", f"https://{h}/")]
        na = r.get("info", {}).get("newest_article")
        if na: urls.append(("art", na))
        for tag, u in urls:
            key = re.sub(r"[^a-z0-9]+", "-", h) + "-" + tag
            pg = ctx.new_page()
            try:
                pg.goto(u, wait_until="load", timeout=45000)
                pg.wait_for_timeout(1200)
                sw = pg.evaluate("Math.max(document.documentElement.scrollWidth, document.body ? document.body.scrollWidth : 0)")
                errs = pg.evaluate("Array.from(document.images).filter(i=>i.complete && i.naturalWidth===0 && i.getBoundingClientRect().top < 3000).map(i=>i.currentSrc||i.src).slice(0,5)")
                pg.screenshot(path=f"audit-2026-12-04/out/shots/{key}.jpg", type="jpeg", quality=55)
                out[key] = {"url": u, "scrollWidth": sw, "overflow": sw > 392, "broken_imgs": errs}
            except Exception as e:
                out[key] = {"url": u, "err": str(e)[:150]}
            try: pg.close()
            except Exception: pass
            print(key, out[key].get("scrollWidth"), flush=True)
    b.close()
json.dump(out, open("audit-2026-12-04/out/mobile.json", "w"), indent=1)
