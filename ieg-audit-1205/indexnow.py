import json, requests
urls = [l.strip() for l in open("ieg-audit-1205/indexnow-urls.txt") if l.strip()]
key = "8f4396619483e31b12ca35120a788ea2"
k = requests.get(f"https://ieg-interior.com.sg/{key}.txt", timeout=25, headers={"User-Agent": "Mozilla/5.0"})
body = {"host": "ieg-interior.com.sg", "key": key, "keyLocation": f"https://ieg-interior.com.sg/{key}.txt", "urlList": urls}
out = {"keyfile": [k.status_code, k.text.strip()[:40]]}
for ep in ["https://api.indexnow.org/indexnow", "https://www.bing.com/indexnow", "https://yandex.com/indexnow"]:
    try:
        r = requests.post(ep, json=body, timeout=30); out[ep] = [r.status_code, r.text[:200]]
    except Exception as e: out[ep] = [str(e)]
json.dump(out, open("ieg-audit-1205/indexnow.json", "w"), indent=1)
