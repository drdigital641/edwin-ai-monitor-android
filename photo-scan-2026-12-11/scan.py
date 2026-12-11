"""Live photo-size scan (report only, GET-only), 11 Dec 2026, fixed rule FULL-SIZE PHOTOS.
Per live site: homepage + up to 6 non-article pages from sitemap.xml (services/gallery/about first) + 1 article.
Uses photo_gate.check_photos(fetch=True). Writes out/photos.json + out/photos.md."""
import json, re, os, sys, urllib.request, concurrent.futures as cf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import photo_gate
D = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(D, 'out'); os.makedirs(OUT, exist_ok=True)
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'
photo_gate.UA = UA

def get(u, n=3_000_000):
    r = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': UA}), timeout=25)
    return r.geturl(), r.read(n).decode('utf-8', 'replace')

def pages(host):
    base = f'https://{host}/'
    out = [base]
    try:
        _, sm = get(base + 'sitemap.xml')
        locs = re.findall(r'<loc>\s*([^<\s]+)\s*</loc>', sm)
        if any(l.endswith('.xml') for l in locs[:3]):
            try: _, sm2 = get(locs[0]); locs = re.findall(r'<loc>\s*([^<\s]+)\s*</loc>', sm2)
            except Exception: pass
        locs = [l for l in locs if not re.search(r'/(ms|zh)/', l)]
        pri = [l for l in locs if re.search(r'service|gallery|galeri|about|work|project|product|job|portfolio', l, re.I) and not re.search(r'/articles?/', l)]
        oth = [l for l in locs if l not in pri and not re.search(r'/articles?/', l) and l.rstrip('/') != base.rstrip('/')]
        art = [l for l in locs if re.search(r'/articles?/[^/]+', l)]
        out += (pri + oth)[:6] + art[:1]
    except Exception: pass
    return list(dict.fromkeys(out))

def scan(host):
    res = {'host': host, 'pages': 0, 'small': [], 'warn': 0, 'err': ''}
    for u in pages(host):
        try: final, html = get(u)
        except Exception as e:
            if u.endswith(host + '/'): res['err'] = str(e)[:80]
            continue
        res['pages'] += 1
        f, w = photo_gate.check_photos(html, final, '', True)
        res['warn'] += len(w)
        for x in f:
            m = re.match(r'SMALL PHOTO: (.*) is (\d+)px', x)
            if m: res['small'].append({'page': final, 'img': m.group(1), 'long': int(m.group(2))})
    seen = set(); res['small'] = [s for s in res['small'] if not (s['img'] in seen or seen.add(s['img']))]
    return res

hosts = json.load(open(os.path.join(D, 'sites.json')))['live']
with cf.ThreadPoolExecutor(8) as ex: results = list(ex.map(scan, hosts))
json.dump(results, open(os.path.join(OUT, 'photos.json'), 'w'), indent=1)
bad = sorted([r for r in results if r['small']], key=lambda r: -len(r['small']))
L = ['# Live sites with photos under 1200 px (11 Dec 2026, report only)', '',
     f'Scanned {len(results)} live sites (homepage + up to 7 inner pages each). {len(bad)} sites show at least one hero/content photo whose largest file is under 1200 px on its long side. Logos/icons/header/footer/og images excluded.', '',
     '| Site | Small photos | Smallest | Example |', '|---|---|---|---|']
for r in bad:
    s = min(r['small'], key=lambda x: x['long'])
    L.append(f"| {r['host']} | {len(r['small'])} | {s['long']}px | {s['img'][:70]} |")
L += ['', 'Clean: ' + ', '.join(r['host'] for r in results if not r['small'] and not r['err'] and r['pages'])]
L += ['', 'Not reachable: ' + ', '.join(f"{r['host']} ({r['err']})" for r in results if r['err'] or not r['pages'])]
L += ['', '## Detail']
for r in bad:
    L.append(f"### {r['host']}")
    for s in sorted(r['small'], key=lambda x: x['long'])[:15]: L.append(f"- {s['long']}px {s['img']} (on {s['page']})")
open(os.path.join(OUT, 'photos.md'), 'w').write('\n'.join(L) + '\n')
print('\n'.join(L[:12 + len(bad)]))
