#!/usr/bin/env python3
"""Page gate v1.0.0 (11 Dec 2026, Edwin "Fix all root cause and do not repeat same mistake again" + RULE NO. 1 "do not build thin pages").
Run on EVERY page before it is published (Grok builds, runner articles, Claude edits, go-live gate) and weekly on live sites.
    python3 page_gate.py page.html [--url https://host/path/] [--home] [--my]
    from page_gate import check_page; fails, warns = check_page(html, url, is_home=False, my_site=False)
Exit 1 on any FAIL. A FAIL page is NOT published (or is published noindex + kept out of sitemap.xml until fixed).
Checks:
  1 THIN (Rule no. 1): indexable page with < 400 body words (header/nav/footer/scripts removed; CJK chars/2). Never pad: add real
    site facts, merge into the hub, or noindex. Contact/privacy/terms/booking/review-helper pages are exempt.
  2 FAQ: FAQPage questions must be visible and each answer must be the text UNDER its own question (faq_lib.check).
  3 SCHEMA: no aggregateRating/Review ratings; uploadDate = full ISO datetime with offset; Product needs offers (price shown on the
    page) else use ItemList; @type must be a real schema.org type (AutomotiveRepair -> AutoRepair); JSON-LD must parse.
  4 ENTITY (homepage, --home): business node has name, url, telephone, address or areaServed, sameAs with a Google Maps/GBP link;
    a WebSite node exists.
  5 MY TWINS (--my, articles): hreflang to ms + zh twins and x-default.
Stdlib only."""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from faq_lib import check as faq_check, ld_blocks

MIN_WORDS = 400
EXEMPT = re.compile(r'/(contact|privacy|privacy-policy|terms|booking|book|review|thank-you|404|search)(/|\.html|$)', re.I)
BAD_TYPES = {'AutomotiveRepair': 'AutoRepair', 'CarRepair': 'AutoRepair', 'Workshop': 'AutoRepair'}
BUSINESS = re.compile(r'(LocalBusiness|AutoRepair|AutoPartsStore|Store|ProfessionalService|HomeAndConstructionBusiness|FinancialService|InsuranceAgency|RealEstateAgent|HealthClub|HairSalon|Locksmith|Restaurant|FoodEstablishment|Organization|AutomotiveBusiness|AutoBodyShop|AutoDealer|TireShop|HomeGoodsStore|HardwareStore|LodgingBusiness)$')

def body_words(html):
    h = re.sub(r'(?is)<(script|style|noscript|svg|nav|header|footer|template)\b.*?</\1>', ' ', html)
    h = re.sub(r'(?is)<!--.*?-->', ' ', h)
    t = re.sub(r'(?s)<[^>]+>', ' ', h); t = re.sub(r'&[a-z#0-9]+;', ' ', t)
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’-]*", t)) + len(re.findall(r'[一-鿿]', t)) // 2

def noindex(html):
    m = re.search(r'<meta[^>]+name=["\']robots["\'][^>]*>', html, re.I)
    return bool(m and 'noindex' in m.group(0).lower())

def nodes(o):
    if isinstance(o, dict):
        yield o
        for v in o.values(): yield from nodes(v)
    elif isinstance(o, list):
        for v in o: yield from nodes(v)

def types(n):
    t = n.get('@type'); return t if isinstance(t, list) else [t] if t else []

def check_page(html, url='', is_home=False, my_site=False):
    f, w = [], []
    idx = not noindex(html)
    path = re.sub(r'^https?://[^/]+', '', url or '')
    # 1 thin
    wc = body_words(html)
    if idx and not is_home and not EXEMPT.search(path) and wc < MIN_WORDS:
        f.append(f'THIN: {wc} body words (< {MIN_WORDS}); add real site facts, merge into the hub, or noindex + drop from sitemap (Rule no. 1)')
    # 2 FAQ
    for kind, q in faq_check(html): f.append(f'FAQ {kind}: {q}')
    # 3 schema
    data = []
    for m in ld_blocks(html):
        try: data.append(json.loads(m.group(2)))
        except Exception as e: f.append(f'JSON-LD does not parse: {str(e)[:60]}')
    allnodes = [n for d in data for n in nodes(d)]
    for n in allnodes:
        ts = types(n)
        for t in ts:
            if t in BAD_TYPES: f.append(f'@type {t} is not schema.org: use {BAD_TYPES[t]}')
        if 'aggregateRating' in n or 'AggregateRating' in ts: f.append('aggregateRating present (ratings not allowed)')
        ud = n.get('uploadDate')
        if isinstance(ud, str) and not re.match(r'^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(:\d{2})?([+-]\d{2}:\d{2}|Z)$', ud):
            f.append(f'uploadDate {ud!r} must be a full ISO datetime with offset, e.g. 2026-12-04T09:00:00+08:00')
        if 'Product' in ts and not n.get('offers'): f.append(f"Product {str(n.get('name',''))[:40]!r} has no offers: add the price shown on the page, or use ItemList")
    # 4 entity
    if is_home:
        biz = [n for n in allnodes if any(isinstance(t, str) and BUSINESS.search(t) for t in types(n)) and n.get('name')]
        if not biz: f.append('homepage has no business node')
        else:
            b = max(biz, key=lambda n: len(n))
            for k in ('url', 'telephone'):
                if not b.get(k): w.append(f'business node missing {k}')
            if not (b.get('address') or b.get('areaServed')): w.append('business node missing address/areaServed')
            sa = b.get('sameAs') or []; sa = [sa] if isinstance(sa, str) else sa
            if not sa: w.append('business node has no sameAs (GBP/Maps, Facebook, Instagram from the site footer)')
            elif not any(re.search(r'google\.[a-z.]+/maps|maps\.app\.goo\.gl|g\.page|share\.google|goo\.gl/maps|maps\.google', s) for s in sa if isinstance(s, str)):
                w.append('sameAs has no Google Maps / Business Profile link')
        if not any('WebSite' in types(n) for n in allnodes): w.append('homepage has no WebSite node')
    # 5 MY twins
    if my_site and idx and re.search(r'/articles?/[^/]+', path) and not re.match(r'^/(ms|zh)/', path):
        hl = set(re.findall(r'<link[^>]+hreflang=["\']([a-zA-Z-]+)["\']', html))
        miss = [x for x in ('ms', 'zh') if not any(h.lower().startswith(x) for h in hl)]
        if miss: f.append(f'MY article without hreflang twins {miss} (Rule 6: translate within 24 h)')
    return f, w

if __name__ == '__main__':
    a = sys.argv[1:]; url = ''; home = '--home' in a; my = '--my' in a
    a = [x for x in a if x not in ('--home', '--my')]
    if '--url' in a: i = a.index('--url'); url = a[i + 1]; del a[i:i + 2]
    fails, warns = check_page(open(a[0], encoding='utf-8', errors='replace').read(), url, home, my)
    for x in fails: print('FAIL', x)
    for x in warns: print('WARN', x)
    sys.exit(1 if fails else 0)
