import json, requests, time
out = {}
for strat in ["mobile", "desktop"]:
    for u in ["https://ieg-interior.com.sg/", "https://ieg-interior.com.sg/bto-renovation/"]:
        try:
            r = requests.get("https://www.googleapis.com/pagespeedonline/v5/runPagespeed", params={"url": u, "strategy": strat, "category": "performance"}, timeout=120).json()
            lh = r.get("lighthouseResult", {}); a = lh.get("audits", {})
            out[f"{strat} {u}"] = {"score": lh.get("categories", {}).get("performance", {}).get("score"),
              **{k: a.get(k, {}).get("displayValue") for k in ["largest-contentful-paint", "cumulative-layout-shift", "total-blocking-time", "first-contentful-paint", "speed-index", "total-byte-weight"]},
              "lcp_el": json.dumps(a.get("largest-contentful-paint-element", {}).get("details", {}))[:600],
              "opps": [(k, v.get("displayValue")) for k, v in a.items() if v.get("details", {}).get("type") == "opportunity" and (v.get("score") or 1) < 0.9],
              "err": r.get("error", {}).get("message")}
        except Exception as e: out[f"{strat} {u}"] = {"err": str(e)}
        time.sleep(3)
json.dump(out, open("ieg-audit-1205/psi.json", "w"), indent=1)
