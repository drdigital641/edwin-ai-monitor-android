"""Rule no. 1 (11 Dec 2026): drop programmatic area pages (no real local job) from sitemap.xml and llms.txt. Keeps the /areas/ hub."""
import re, os, json, hashlib
KEEP = {'quickautorepair.my': re.compile(r'/areas/batu-kawa/')}
AREA = re.compile(r'https://[^/<)\s]+/(?:ms/|zh/)?areas/[^/<)\s]+/[^<)\s]*')
out = {}
for host in ['carhubppf.my', 'digitallockspecialist.my', 'europerformance.my', 'gearboxmaster.my', 'protoolsgroup.my', 'quickautorepair.my']:
    keep = KEEP.get(host)
    drop = lambda u: AREA.match(u) and not (keep and keep.search(u))
    os.makedirs(f'out/{host}', exist_ok=True)
    sm = open(f'mirror/{host}/sitemap.xml', encoding='utf-8').read()
    n0 = sm.count('<url>')
    sm2 = re.sub(r'<url><loc>([^<]+)</loc>.*?</url>\n?', lambda m: '' if drop(m.group(1)) else m.group(0), sm, flags=re.S)
    llm = open(f'mirror/{host}/llms.txt', encoding='utf-8').read()
    lines = llm.split('\n')
    l2 = [l for l in lines if not any(drop(u) for u in re.findall(r'https://[^)\s]+', l))]
    open(f'out/{host}/sitemap.xml', 'w', encoding='utf-8').write(sm2)
    open(f'out/{host}/llms.txt', 'w', encoding='utf-8').write('\n'.join(l2))
    man = json.load(open(f'mirror/{host}/_manifest.json'))['files']
    out[host] = {'sitemap': [n0, sm2.count('<url>'), man['sitemap.xml']['sha256']], 'llms': [len(lines), len(l2), man['llms.txt']['sha256']]}
    print(host, out[host]['sitemap'][:2], out[host]['llms'][:2])
json.dump(out, open('out/maps.json', 'w'), indent=1)
