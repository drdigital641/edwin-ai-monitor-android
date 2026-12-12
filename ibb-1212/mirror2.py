# GET-only mirror of SG Garage pages that referenced ImgBB, for local repoint transform.
import json, os, hashlib, time, re, requests
from urllib.parse import urlparse
pages = json.load(open('ibb-1212/mirror_pages.json'))
S = requests.Session(); S.headers['User-Agent'] = 'Mozilla/5.0 (PageOne audit mirror)'
out = {}
for t in ['https://www.sggarage.com/uploads/ibb/qM3ZKCDy-edwin-garage-og-image.jpg','https://www.sggarage.com/uploads/ibb/zVpcwLPw-subaru-coolant-hero.jpg','https://www.sggarage.com/images/ibb/zVpcwLPw-subaru-coolant-hero.jpg']:
    r=S.get(t,timeout=40); out['TEST '+t]={'status':r.status_code,'ct':r.headers.get('content-type')}; print('TEST',t,r.status_code,r.headers.get('content-type'),flush=True)
for i, u in enumerate(pages):
    p = urlparse(u).path.lstrip('/')
    if p == '' or p.endswith('/'): p += 'index.html'
    try:
        r = S.get(u + ('&' if '?' in u else '?') + 'nc=%d' % time.time(), timeout=40)
        b = r.content
        dst = os.path.join('ibb-1212/mirror2', p); os.makedirs(os.path.dirname(dst), exist_ok=True)
        open(dst, 'wb').write(b)
        t = b.decode('utf-8', 'replace')
        out[p] = {'url': u, 'status': r.status_code, 'sha256': hashlib.sha256(b).hexdigest(),
                  'ibb': len(re.findall(r'i\.ibb\.co/', t)), 'cta': 'p1-cta.js' in t}
    except Exception as e:
        out[p] = {'url': u, 'error': str(e)[:200]}
    print(i, p, out[p].get('status'), out[p].get('ibb'), flush=True)
    time.sleep(1.5)
os.makedirs('ibb-1212/out', exist_ok=True)
json.dump(out, open('ibb-1212/out/mirror2.json', 'w'), indent=1)
