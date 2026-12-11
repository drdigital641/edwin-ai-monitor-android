"""GET-only mirror of live homepages (+ /ms/ /zh/) with sha256, for the 11 Dec safe-fix pass."""
import hashlib, json, os, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))
SKIP = {'nygroup.com.sg', 'snapsg.com', 'autotexautoparts.com.sg', 'pageone.sg'}
hosts = [h for h in json.load(open(os.path.join(HERE, '..', 'audit-2026-12-11', 'sites.json')))['live'] if h not in SKIP]
extra = [l.strip() for l in open(os.path.join(HERE, 'extra.txt')) if l.strip()] if os.path.exists(os.path.join(HERE, 'extra.txt')) else []
man = {}
def get(u):
    r = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0 (compatible; PageOneSiteCheck/1.0)'}), timeout=30)
    return r.status, r.read()
urls = [f'https://{h}/' for h in hosts] + [f'https://{h}/{l}/' for h in hosts for l in ('ms', 'zh')] + extra
for u in urls:
    try: st, b = get(u)
    except Exception as e: man[u] = {'st': str(e)[:60]}; continue
    rel = u.split('://', 1)[1].rstrip('/').replace('/', '__') + '.html'
    os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
    open(os.path.join(HERE, 'out', rel), 'wb').write(b)
    man[u] = {'st': st, 'file': rel, 'sha256': hashlib.sha256(b).hexdigest()}
json.dump(man, open(os.path.join(HERE, 'out', '_manifest.json'), 'w'), indent=1)
print(sum(1 for v in man.values() if 'file' in v), 'saved')
