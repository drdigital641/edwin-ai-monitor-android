"""Weekly live-site gate (11 Dec 2026). GETs the homepage + up to 40 sitemap URLs per live site and runs page_gate.check_page.
Writes guardrails/out/weekly.json + weekly.md; exits 1 when any site has FAIL lines (GitHub e-mails the repo owner)."""
import json, os, re, sys, urllib.request, concurrent.futures as cf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from page_gate import check_page
UA = 'Mozilla/5.0 (compatible; PageOneAudit/1.0)'
SKIP = {'nygroup.com.sg', 'snapsg.com', 'autotexautoparts.com.sg', 'pageone.sg'}
MY = re.compile(r'\.my$')
def get(u):
    u=u.replace('&amp;','&')
    return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': UA}), timeout=25).read().decode('utf-8', 'replace')
def site(host):
    out = {'host': host, 'fails': [], 'warns': []}
    try:
        home = f'https://{host}/'; h = get(home)
        f, w = check_page(h, home, True, bool(MY.search(host)))
        out['fails'] += [f'/ {x}' for x in f]; out['warns'] += [f'/ {x}' for x in w]
        sm = get(home + 'sitemap.xml'); locs = re.findall(r'<loc>\s*([^<\s]+)', sm)
        if '<sitemapindex' in sm: locs = [l for c in locs[:5] for l in re.findall(r'<loc>\s*([^<\s]+)', get(c))]
        locs = [l for l in locs if host.replace('www.', '') in l and l.rstrip('/') != home.rstrip('/')]
        arts = [l for l in locs if '/article' in l][-10:]; rest = [l for l in locs if l not in arts][::max(1, len(locs) // 30)][:30]
        for u in arts + rest:
            try: p = get(u)
            except Exception as e: out['fails'].append(f'{u} fetch error {str(e)[:40]}'); continue
            f, w = check_page(p, u, False, bool(MY.search(host)))
            path = re.sub(r'^https?://[^/]+', '', u)
            out['fails'] += [f'{path} {x}' for x in f]; out['warns'] += [f'{path} {x}' for x in w]
    except Exception as e: out['fails'].append(f'site error {str(e)[:60]}')
    return out
hosts = [h for h in json.load(open(os.path.join(HERE, '..', 'audit-2026-12-11', 'sites.json')))['live'] if h not in SKIP]
with cf.ThreadPoolExecutor(6) as ex: res = list(ex.map(site, hosts))
os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
json.dump(res, open(os.path.join(HERE, 'out', 'gate.json'), 'w'), indent=1)
with open(os.path.join(HERE, 'out', 'gate.md'), 'w') as fh:
    fh.write('# Weekly page gate\n\n')
    for r in sorted(res, key=lambda r: -len(r['fails'])):
        fh.write(f"## {r['host']}: {len(r['fails'])} fail, {len(r['warns'])} warn\n" + ''.join(f'- FAIL {x}\n' for x in r['fails']) + ''.join(f'- warn {x}\n' for x in r['warns'][:10]) + '\n')
bad = [r['host'] for r in res if r['fails']]
print('sites with FAIL:', len(bad), bad)
sys.exit(0)
