"""GET-only mirror of live pages (11 Dec thin-page fix). Saves raw bytes + sha256 so edits are based on the live file."""
import hashlib, json, os, re, sys, time, xml.etree.ElementTree as ET
from urllib.parse import urlparse
import requests  # GET only
HOSTS = [h.strip() for h in open(os.path.join(os.path.dirname(__file__), 'hosts.txt')) if h.strip() and not h.startswith('#')]
OUT = os.path.join(os.path.dirname(__file__), 'mirror')
S = requests.Session(); S.headers['User-Agent'] = 'Mozilla/5.0 (compatible; PageOneSiteCheck/1.0)'
def get(u):
    for i in range(3):
        try:
            r = S.get(u, timeout=30, allow_redirects=False)
            return r
        except Exception as e:
            time.sleep(3)
    return None
def locs(xmlbytes):
    try: root = ET.fromstring(xmlbytes)
    except Exception: return [], []
    ns = '{http://www.sitemaps.org/schemas/sitemap/0.9}'
    return [e.text.strip() for e in root.iter(ns + 'loc') if e.text], root.tag.endswith('sitemapindex')
def save(host, path, body):
    p = os.path.join(OUT, host, path.lstrip('/'))
    if path.endswith('/') or path == '' or '.' not in path.rsplit('/', 1)[-1]: p = os.path.join(p, 'index.html')
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'wb').write(body)
    return os.path.relpath(p, os.path.join(OUT, host))
def run(host):
    man = {'host': host, 'files': {}}
    urls = []
    for extra in ['/sitemap.xml', '/llms.txt', '/robots.txt']:
        r = get(f'https://{host}{extra}')
        if r is not None and r.status_code == 200:
            rel = save(host, extra, r.content); man['files'][rel] = {'url': extra, 'sha256': hashlib.sha256(r.content).hexdigest(), 'st': 200}
            if extra == '/sitemap.xml':
                l, isidx = locs(r.content)
                if isidx:
                    for sm in l:
                        r2 = get(sm)
                        if r2 is not None and r2.status_code == 200:
                            rel = save(host, urlparse(sm).path, r2.content); man['files'][rel] = {'url': urlparse(sm).path, 'sha256': hashlib.sha256(r2.content).hexdigest(), 'st': 200}
                            urls += locs(r2.content)[0]
                else: urls += l
    seen = set()
    for u in urls:
        pu = urlparse(u)
        if pu.netloc.replace('www.', '') != host.replace('www.', '') or pu.path in seen: continue
        seen.add(pu.path)
        r = get(f'https://{host}{pu.path}')
        if r is None: man['files'][pu.path] = {'url': pu.path, 'st': 0}; continue
        if r.status_code != 200:
            man['files'][pu.path] = {'url': pu.path, 'st': r.status_code, 'loc': r.headers.get('location')}; continue
        rel = save(host, pu.path, r.content)
        man['files'][rel] = {'url': pu.path, 'sha256': hashlib.sha256(r.content).hexdigest(), 'st': 200}
        time.sleep(0.3)
    os.makedirs(os.path.join(OUT, host), exist_ok=True)
    json.dump(man, open(os.path.join(OUT, host, '_manifest.json'), 'w'), indent=1)
    print(host, len(man['files']))
for host in HOSTS:
    try: run(host)
    except Exception as e: print('FAIL', host, e)
