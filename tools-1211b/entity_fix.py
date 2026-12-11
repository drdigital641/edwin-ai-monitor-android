"""Add Google profile + social sameAs (only links visible on the same page) and a single visible phone to the business node."""
import json, re, os, sys, html as H
D = 'home-1211b/out'; OUT = 'fix-1211b'
man = json.load(open(D + '/_manifest.json'))
SKIP = {'ktech.my','overseastyre.my','gwmotornparts.my','xado-shop.sg','cleanicdetailing.com','contiexpert.sg','www.biyhomestore.com','sgcarworkshop.sg','pageonesingapore.com'}
NOPHONE = {'ktech.my','overseastyre.my','gwmotornparts.my','xado-shop.sg'}
BIZ = ('LocalBusiness','AutoRepair','Organization','Store','RealEstateAgent','FinancialService','HomeAndConstructionBusiness','Restaurant','ExerciseGym','ProfessionalService','AutoPartsStore','InsuranceAgency','HealthAndBeautyBusiness','Locksmith','GeneralContractor','AutoDealer','TireShop','JewelryStore','HardwareStore','FoodEstablishment','LodgingBusiness','EntertainmentBusiness','AutoBodyShop','AutomotiveBusiness','Person')
def gbp_rank(u):
    if re.search(r'[?&]cid=\d', u): return 1
    if '/maps/place/' in u: return 2
    if 'query_place_id=' in u and '/maps/search/' in u: return 3
    if re.match(r'https://(share\.google|g\.co/kgs|maps\.app\.goo\.gl)/', u) or (u.startswith('https://g.page/') and '/review' not in u): return 4
    return 0
def social(u):
    m = re.match(r'https?://(?:www\.|m\.)?(facebook\.com|instagram\.com|tiktok\.com|youtube\.com|linkedin\.com|xiaohongshu\.com)/([^?#]*)', u)
    if not m: return None
    p = m.group(2).strip('/')
    if p == 'profile.php':
        q = re.search(r'[?&]id=(\d+)', u)
        return 'https://www.facebook.com/profile.php?id=' + q.group(1) if q else None
    if not p or re.search(r'sharer|share|dialog|intent|/video/|/reel/|/p/|/posts/|/watch|/shorts/|/photo|/story|permalink|plugins|/events/', '/' + p + '/'): return None
    if m.group(1) == 'youtube.com' and not re.match(r'(@[^/]+|channel/[^/]+|c/[^/]+|user/[^/]+)$', p): return None
    if m.group(1) in ('facebook.com','instagram.com') and p.count('/') > 0 and not p.startswith('profile.php'): return None
    if m.group(1) == 'linkedin.com' and not re.match(r'(company|in)/[^/]+$', p): return None
    return 'https://www.' + m.group(1) + '/' + p + ('/' if m.group(1) in ('facebook.com','instagram.com','linkedin.com') else '')
def walk(o):
    if isinstance(o, dict):
        yield o
        for v in o.values(): yield from walk(v)
    elif isinstance(o, list):
        for v in o: yield from walk(v)
def isbiz(n):
    t = n.get('@type'); t = t if isinstance(t, list) else [t]
    return any(str(x) in BIZ for x in t) and n.get('name')
report = []
for u, m in man.items():
    if 'file' not in m or m.get('st') != 200: continue
    host = u.split('/')[2]
    if host in SKIP: continue
    h = open(os.path.join(D, m['file']), encoding='utf-8').read()
    if re.search(r'<meta[^>]+robots[^>]+noindex', h, re.I): continue
    hrefs = [H.unescape(x) for x in re.findall(r'href="([^"]+)"', h)]
    gb = sorted({x for x in hrefs if gbp_rank(x)}, key=gbp_rank)
    socs = sorted({s for s in (social(x) for x in hrefs) if s})
    tels = {re.sub(r'\D', '', t) for t in re.findall(r'href="tel:([^"]+)"', h)}
    blocks = list(re.finditer(r'(<script[^>]+application/ld\+json[^>]*>)(.*?)(</script>)', h, re.S))
    new = h; changes = []
    for b in reversed(blocks):
        try: data = json.loads(b.group(2))
        except Exception: continue
        top = data.get('@graph', [data]) if isinstance(data, dict) else data
        top = [n for n in top if isinstance(n, dict)]
        if any(str(n.get('@type')) == 'Person' and n.get('sameAs') for n in top): continue
        bizs = [n for n in top if isbiz(n) and str(n.get('@type')) != 'Person'] or [n for n in top if isbiz(n)]
        if not bizs: continue
        n = bizs[0]; ch = []
        sa = n.get('sameAs') or []; sa = [sa] if isinstance(sa, str) else list(sa)
        add = []
        top = [x for x in gb if gbp_rank(x) == gbp_rank(gb[0])] if gb else []
        ids = {re.sub(r'.*?(cid=\d+|place_id=[\w-]+|0x[0-9a-f]+:0x[0-9a-f]+|share\.google/\w+|kgs/\w+|goo\.gl/\w+).*', r'\1', x) for x in top}
        if len(ids) > 1: gb = []
        if gb and not any(re.search(r'google|goo\.gl|g\.page|g\.co/', s) for s in sa + [str(n.get('hasMap', ''))]): add.append(gb[0])
        have = {re.sub(r'^https?://(www\.|m\.)?', '', s).rstrip('/').lower() for s in sa}
        for s in socs:
            k = re.sub(r'^https?://(www\.|m\.)?', '', s).rstrip('/').lower()
            if k not in have: add.append(s); have.add(k)
        if add: n['sameAs'] = sa + add; ch.append('sameAs+' + ','.join(add))
        if not n.get('telephone') and host not in NOPHONE and len(tels) == 1:
            t = tels.pop(); tels.add(t); n['telephone'] = '+' + t; ch.append('telephone +' + t)
        if ch:
            compact = '\n' not in b.group(2).strip()
            js = (json.dumps(data, ensure_ascii=False, separators=(',', ':')) if compact else '\n' + json.dumps(data, ensure_ascii=False, indent=2) + '\n').replace('</', '<\\/')
            new = new[:b.start(2)] + js + new[b.end(2):]
            changes += ch
            break
    if changes and new != h:
        p = os.path.join(OUT, m['file']); os.makedirs(OUT, exist_ok=True)
        open(p, 'w', encoding='utf-8').write(new)
        report.append((u, m['sha256'], changes))
json.dump(report, open(OUT + '/_entity.json', 'w'), indent=1, ensure_ascii=False)
for r in report: print(r[0].replace('https://',''), '|', '; '.join(r[2]))
