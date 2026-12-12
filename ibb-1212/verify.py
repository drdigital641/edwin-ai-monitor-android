# run 2 (uploads/ibb). GET-only live check after the ImgBB move: no i.ibb.co left, every self-hosted image 200, screenshots at 390/1280.
import json, re, os, time, requests
from urllib.parse import urljoin
S = requests.Session(); S.headers['User-Agent'] = 'Mozilla/5.0 (PageOne verify)'
sm = S.get('https://www.sggarage.com/sitemap.xml', timeout=40).text
urls = sorted(set(re.findall(r'<loc>([^<]+)</loc>', sm)))
left = {}; imgs = set()
for u in urls:
    try:
        r = S.get(u, timeout=40); r.encoding = 'utf-8'; t = r.text
    except Exception as e:
        left[u] = 'ERR ' + str(e)[:80]; continue
    n = len(re.findall(r'i\.ibb\.co/', t))
    n += len(re.findall(r'/images/ibb/', t))
    if n: left[u] = n
    imgs.update(urljoin(u, x) for x in re.findall(r'(?:https://www\.sggarage\.com)?/uploads/ibb/[^"\'\s)]+', t))
    time.sleep(0.5)
bad = {}
for i in sorted(imgs):
    try:
        r = S.get(i, timeout=40)
        if r.status_code != 200 or not r.headers.get('content-type', '').startswith('image/'):
            bad[i] = [r.status_code, r.headers.get('content-type')]
    except Exception as e:
        bad[i] = str(e)[:80]
os.makedirs('ibb-1212/verify', exist_ok=True)
json.dump({'pages': len(urls), 'pages_with_ibb': left, 'self_hosted_imgs': len(imgs), 'bad_imgs': bad},
          open('ibb-1212/verify/result.json', 'w'), indent=1)
print('pages', len(urls), 'left', len(left), 'imgs', len(imgs), 'bad', len(bad))
from playwright.sync_api import sync_playwright
shots = ['https://www.sggarage.com/', 'https://www.sggarage.com/car-workshop-ang-mo-kio/',
 'https://www.sggarage.com/articles/bmw-3-series-common-problems-singapore.html',
 'https://www.sggarage.com/articles/toyota-camry-transmission-problems-singapore.html',
 'https://www.sggarage.com/articles/mercedes-brake-pad-warning-singapore.html',
 'https://www.sggarage.com/articles/car-radiator-fan-not-working-singapore.html',
 'https://www.sggarage.com/articles/subaru-at-oil-temp-light-singapore.html',
 'https://www.aliciaongproperty.com/',
 'https://gprocarservice.my/']
with sync_playwright() as p:
    b = p.chromium.launch()
    for w, h in [(390, 844), (1280, 800)]:
        pg = b.new_page(viewport={'width': w, 'height': h})
        for u in shots:
            name = re.sub(r'[^a-z0-9]+', '-', u.split('//')[1].lower()).strip('-')[:70]
            try:
                pg.goto(u, wait_until='networkidle', timeout=60000)
                pg.evaluate('window.scrollTo(0, 400)'); pg.wait_for_timeout(800)
                broken = pg.evaluate("Array.from(document.images).filter(i=>i.complete&&i.naturalWidth===0&&i.src).map(i=>i.src)")
                pg.screenshot(path=f'ibb-1212/verify/{w}-{name}.png')
                json.dump(broken, open(f'ibb-1212/verify/{w}-{name}.broken.json', 'w'))
            except Exception as e:
                open(f'ibb-1212/verify/{w}-{name}.err.txt', 'w').write(str(e)[:300])
    b.close()
