"""GET-only: compare live sha256 with the fixed file (new) and the pre-fix file (old)."""
import json, hashlib, os, urllib.request, collections
D = os.path.dirname(os.path.abspath(__file__)); out = []
for it in json.load(open(os.path.join(D, 'items.json'))):
    try:
        b = urllib.request.urlopen(urllib.request.Request(it['url'], headers={'User-Agent': 'Mozilla/5.0 (compatible; PageOneSiteCheck/1.0)', 'Cache-Control': 'no-cache'}), timeout=30).read()
        s = hashlib.sha256(b).hexdigest(); st = 'NEW' if s == it['new'] else 'OLD' if s == it['old'] else 'OTHER'
    except Exception as e: st = 'ERR ' + str(e)[:40]
    out.append([it['url'], st])
json.dump(out, open(os.path.join(D, 'result.json'), 'w'), indent=0)
print(collections.Counter(x[1] for x in out))
