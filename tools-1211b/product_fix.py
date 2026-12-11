"""Product nodes without offers: catalog/list items -> Thing (no price shown on page) or AggregateOffer from the visible 'Retail from $X' (xado)."""
import json, re, os, sys
R = 'mirror-1211b/mirror'; OUT = 'fix-1211c'
KEEP = ('name', 'image', 'url', 'description')
def thing(p):
    t = {'@type': 'Thing'}
    for k in KEEP:
        if p.get(k): t[k] = p[k]
    if p.get('sku'): t['identifier'] = p['sku']
    return t
def dumps_like(d, src):
    for kw in ({}, {'ensure_ascii': False}, {'separators': (',', ':')}, {'separators': (',', ':'), 'ensure_ascii': False}):
        if json.dumps(json.loads(src), **kw) == src.strip(): return json.dumps(d, **kw).replace('</', '<\\/') if '<\\/' in src else json.dumps(d, **kw)
    return None
XADO = None
res = []
for host in ('ktech.my', 'mrsmartkey.com', 'sgfinestgold.com', 'xado-shop.sg'):
    man = json.load(open(f'{R}/{host}/_manifest.json'))
    for rel, m in man['files'].items():
        if not rel.endswith('.html'): continue
        h = open(f'{R}/{host}/{rel}', encoding='utf-8').read(); new = h; did = []
        for b in reversed(list(re.finditer(r'(<script[^>]+application/ld\+json[^>]*>)(.*?)(</script>)', h, re.S))):
            src = b.group(2)
            if '"Product"' not in src: continue
            try: d = json.loads(src)
            except Exception: continue
            ch = 0
            def visit(o):
                global ch
                if isinstance(o, dict):
                    for k, v in list(o.items()):
                        if isinstance(v, dict) and v.get('@type') == 'Product' and not v.get('offers') and k in ('itemOffered', 'item'):
                            o[k] = thing(v); did.append(v.get('name'))
                        else: visit(v)
                elif isinstance(o, list):
                    for v in o: visit(v)
            if host == 'xado-shop.sg':
                body = re.sub(r'<script.*?</script>', '', h, flags=re.S)
                prices = re.findall(r'class="price">Retail from \$([\d.]+)', body)
                items = [n for n in (d if isinstance(d, list) else [d]) if n.get('@type') == 'ItemList']
                prods = [li['item'] for it in items for li in it['itemListElement'] if li.get('item', {}).get('@type') == 'Product' and not li['item'].get('offers')]
                if len(prods) == len(prices):
                    for p, pr in zip(prods, prices):
                        p['offers'] = {'@type': 'AggregateOffer', 'lowPrice': pr, 'priceCurrency': 'SGD', 'offerCount': 1}; did.append(p['name'] + ' $' + pr)
            else:
                visit(d)
            if did:
                js = dumps_like(d, src)
                if js is None: did.append('SKIP-format'); continue
                new = new[:b.start(2)] + js + new[b.end(2):]
        if did and 'SKIP-format' not in did and new != h:
            p = f'{OUT}/{host}/{rel}'; os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w', encoding='utf-8').write(new)
            res.append({'host': host, 'rel': rel, 'sha256': m['sha256'], 'fixed': did})
        elif did: print('SKIP', host, rel, did[:2])
json.dump(res, open(f'{OUT}/_product.json', 'w'), indent=1, ensure_ascii=False)
import collections
print(collections.Counter(r['host'] for r in res))
