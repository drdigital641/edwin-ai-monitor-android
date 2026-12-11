"""GET every sggarage article in the live sitemap, rebuild FAQPage where it does not match the visible page, drop a 2nd WhatsApp bubble.
Writes fixed copies to faqfix/out/sggarage/articles/ + manifest.json (sha256 of the bytes each fix was based on)."""
import hashlib, json, os, re, sys, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from faq_lib import check, rebuild
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out', 'sggarage')
UA = 'Mozilla/5.0 (compatible; PageOneAudit/1.0)'
def get(u): return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': UA, 'Cache-Control': 'no-cache'}), timeout=30).read()
sm = get('https://www.sggarage.com/sitemap.xml').decode()
urls = sorted(set(u for u in re.findall(r'<loc>\s*([^<\s]+)', sm) if '/articles/' in u and u.endswith('.html')))
os.makedirs(os.path.join(OUT, 'articles'), exist_ok=True)
man = {}; rep = []
for u in urls:
    name = u.rsplit('/', 1)[1]
    try: b = get(u)
    except Exception as e: rep.append({'url': u, 'error': str(e)[:80]}); continue
    page = b.decode('utf-8')
    probs = check(page)
    new = page
    if probs: new, _ = rebuild(page)
    # duplicate WhatsApp bubble: keep the first (.wa-bubble), drop the inline #wa-bubble added later
    if 'class="wa-bubble"' in new and 'id="wa-bubble"' in new:
        new = re.sub(r'\n?<a [^>]*id="wa-bubble"[^>]*>.*?</a>', '', new, count=1, flags=re.S)
    if new != page:
        open(os.path.join(OUT, 'articles', name), 'w', encoding='utf-8').write(new)
        man['articles/' + name] = hashlib.sha256(b).hexdigest()
        rep.append({'url': u, 'problems': probs, 'after': check(new)})
json.dump(man, open(os.path.join(OUT, 'manifest.json'), 'w'), indent=1)
json.dump({'articles': len(urls), 'changed': len(man), 'report': rep}, open(os.path.join(OUT, 'report.json'), 'w'), indent=1)
print('articles', len(urls), 'changed', len(man))
