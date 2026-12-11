#!/usr/bin/env python3
"""CCF Auto Service Specialist (Simpang Renggam, Johor) AutoSEO preview build, 11 Dec 2026.

Concept "Next exit: help": highway-sign panels, exit tags, lane lines. Own design (not TLN's look).
Copy: strings_en.py + areas_en.py written once in English; *_ms.py / *_zh.py are cheap translations, same keys (Rule 6).
Facts: facts.json only. Go-live: site.json via autoseo-template/golive (one switch, OFF).
Photos: the business's own Google Business Profile uploads only (resources/photos), webp in img/p/.
Run: python3 build.py   -> ../dist/   (CCF_LANGS=en for a quick English pass)
"""
import hashlib, html, importlib, json, os, re, shutil, sys, urllib.parse
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
TPL = '/mnt/project-files/autoseo-template'
sys.path[:0] = [HERE, TPL, TPL + '/golive', TPL + '/privacy']
import autoseo_i18n as I18N  # noqa: E402
import golive  # noqa: E402
import privacy_page as PV  # noqa: E402
from PIL import Image  # noqa: E402

DIST = os.environ.get('CCF_DIST') or os.path.join(HERE, '..', 'dist')
FACTS = json.load(open(os.path.join(HERE, 'facts.json')))
CFG = golive.load(os.path.join(HERE, 'site.json'))
P, BASE = golive.build_base(os.path.join(HERE, 'site.json'))
LANGS = I18N.build_langs(True)   # Malaysian address: EN + BM + 中文 (Rule 6)
if os.environ.get('CCF_LANGS'):
    LANGS = [L for L in LANGS if L['code'] in os.environ['CCF_LANGS'].split(',')]
TODAY = date.today().isoformat()
E = html.escape

S = {L['code']: importlib.import_module('strings_' + L['code']) for L in LANGS}
AREAS = {L['code']: importlib.import_module('areas_' + L['code']).AREAS for L in LANGS}
SVC = {c: {s['slug']: s for s in m.SERVICES} for c, m in S.items()}
SVC_SLUGS = [s['slug'] for s in S['en'].SERVICES]
AREA_SLUGS = [a['slug'] for a in AREAS['en']]
HERO = 'gp-front'
ALT = {
    'gp-front': {'en': 'CCF Auto Service Specialist workshop front with red TotalEnergies Quartz signage in Kawasan Perindustrian IKS, Simpang Renggam',
                 'ms': 'Bahagian depan bengkel CCF Auto Service Specialist dengan papan tanda merah TotalEnergies Quartz di Kawasan Perindustrian IKS, Simpang Renggam',
                 'zh': 'CCF Auto Service Specialist 位于新邦令金 Kawasan Perindustrian IKS 的修车厂门面，挂着红色 TotalEnergies Quartz 招牌'},
    'gp-quartz-9000': {'en': 'TotalEnergies Quartz 9000 5W-40 engine oil, 4 litre pack, from the workshop\'s own Google listing',
                       'ms': 'Minyak enjin TotalEnergies Quartz 9000 5W-40, pek 4 liter, dari senarai Google bengkel',
                       'zh': 'TotalEnergies Quartz 9000 5W-40 机油 4 公升装，来自修车厂自己的 Google 商家资料'},
    'gp-quartz-7000': {'en': 'TotalEnergies Quartz 7000 10W-40 engine oil, 4 litre pack',
                       'ms': 'Minyak enjin TotalEnergies Quartz 7000 10W-40, pek 4 liter',
                       'zh': 'TotalEnergies Quartz 7000 10W-40 机油 4 公升装'},
}
PAGES = ([''] + ['services/'] + [s + '/' for s in SVC_SLUGS] + ['stories/', 'areas/'] + ['areas/' + a + '/' for a in AREA_SLUGS]
         + ['about/', 'contact/', 'articles/', I18N.PRIVACY_PATH])


def u(p=''):
    return P + '/' + p


def lp(L, p=''):
    return u(I18N.page_path(L, p))


def absu(p=''):
    return CFG.canon(p)


def vhash(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()[:8]


V, PH = {}, {}


def prep_photos():
    src = os.path.join(HERE, '..', 'resources', 'photos')
    out = os.path.join(HERE, 'img', 'p')
    os.makedirs(out, exist_ok=True)
    for f in sorted(os.listdir(src)):
        if not f.startswith('gp-') or not f.endswith('.jpg'):
            continue
        key = f[:-4]
        im = Image.open(os.path.join(src, f)).convert('RGB')
        variants = []
        for w in (720, 1200):
            ww = min(w, im.width)
            if variants and ww <= variants[-1][0]:
                continue
            name = f'{key}-{w}.webp'
            dst = os.path.join(out, name)
            if not os.path.exists(dst):
                im.resize((ww, round(im.height * ww / im.width)), Image.LANCZOS).save(dst, 'WEBP', quality=80, method=6)
            variants.append((ww, name))
        PH[key] = {'w': variants, 'size': (im.width, im.height)}


def pic(key, alt, sizes, eager=False, cls=''):
    if not key or key not in PH:
        return ''
    vs = PH[key]['w']
    w0, f0 = vs[-1]
    h0 = round(PH[key]['size'][1] * w0 / PH[key]['size'][0])
    srcset = ', '.join(f'{u("img/p/" + f)} {w}w' for w, f in vs)
    load = 'fetchpriority="high" decoding="async"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ''
    return f'<img{c} src="{u("img/p/" + f0)}" srcset="{srcset}" sizes="{sizes}" width="{w0}" height="{h0}" alt="{E(alt)}" {load}>'


SPRITE = '''<svg class="sprite" aria-hidden="true" focusable="false"><defs>
<symbol id="i-wa" viewBox="0 0 24 24"><path d="M12 3.2a8.8 8.8 0 0 0-7.6 13.2L3.3 20.7l4.4-1.1A8.8 8.8 0 1 0 12 3.2z"/><path d="M9 8.3c.3-.6.6-.6.9-.6h.5c.2 0 .4 0 .6.5l.7 1.7c.1.2.1.4 0 .6l-.5.7c-.1.2-.2.3 0 .6.4.8 1.6 2 2.6 2.4.3.1.4.1.6-.1l.7-.8c.2-.2.4-.2.6-.1l1.6.8c.3.1.4.2.4.4 0 .5-.3 1.4-1.2 1.8-.7.3-1.6.4-3.6-.6-2.4-1.2-3.9-3.6-4.1-4-.2-.4-.8-1.4-.8-2.4 0-.8.2-1.3.4-1.6z"/></symbol>
<symbol id="i-phone" viewBox="0 0 24 24"><path d="M6.5 3.5h3l1.5 4-2 1.3a11 11 0 0 0 6.2 6.2l1.3-2 4 1.5v3a2 2 0 0 1-2.2 2A17 17 0 0 1 4.5 5.7a2 2 0 0 1 2-2.2z"/></symbol>
<symbol id="i-pin" viewBox="0 0 24 24"><path d="M12 21s-6.5-6.2-6.5-11.2a6.5 6.5 0 0 1 13 0C18.5 14.8 12 21 12 21z"/><circle cx="12" cy="9.8" r="2.3"/></symbol>
<symbol id="i-clock" viewBox="0 0 24 24"><circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/></symbol>
<symbol id="i-arrow" viewBox="0 0 24 24"><path d="M5 12h13M13 6.5l5.5 5.5-5.5 5.5"/></symbol>
<symbol id="i-up" viewBox="0 0 24 24"><path d="M12 20V5M6 11l6-6 6 6"/></symbol>
<symbol id="i-plus" viewBox="0 0 24 24"><path d="M12 5v14M5 12h14"/></symbol>
<symbol id="i-check" viewBox="0 0 24 24"><path d="M4.5 12.5l4.5 4.5 10.5-11"/></symbol>
<symbol id="i-menu" viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16"/></symbol>
<symbol id="i-quote" viewBox="0 0 24 24"><path d="M5 17c0-4 1.5-7 5-9M13 17c0-4 1.5-7 5-9"/></symbol>
<symbol id="i-fb" viewBox="0 0 24 24"><path d="M14 8.5h2.5V5H14a3.5 3.5 0 0 0-3.5 3.5V11H8v3.5h2.5V21H14v-6.5h2.5L17 11h-3V9a.5.5 0 0 1 .5-.5z"/></symbol>
</defs></svg>'''


def ico(name, cls='ic'):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{name}"/></svg>'


def wordmark(cls='wmk'):
    return f'<span class="{cls}"><b>CCF</b><span>AUTO</span></span>'


def maps_url():
    return 'https://www.google.com/maps/search/?api=1&query=' + urllib.parse.quote(FACTS['maps_query']) + '&query_place_id=' + FACTS['google_place_id']


# ---------------------------------------------------------------- CTAs (tracked by p1-cta.js; data-ref per placement)
def wa(L, text, ref, label=None, cls='k k-wa'):
    ui = S[L['code']].UI
    href = f'https://wa.me/{FACTS["whatsapp"]}?text=' + urllib.parse.quote(text)
    return (f'<a class="{cls}" href="{href}" target="_blank" rel="noopener" data-cta="whatsapp" data-ref="{ref}" aria-label="{E(ui["wa_aria"])}">'
            f'{ico("wa")}<span>{E(label or ui["wa"])}</span></a>')


def call(L, ref, cls='k k-call', label=None):
    ui = S[L['code']].UI
    return (f'<a class="{cls}" href="tel:{FACTS["phone_e164"]}" data-cta="call" data-ref="{ref}" aria-label="{E(ui["call_aria"])}">'
            f'{ico("phone")}<span>{E(label or ui["call"])}</span></a>')


def ctas(L, text, ref, hero=False, label=None):
    h = ' data-hero-cta' if hero else ''
    return f'<div class="ks"{h}>{wa(L, text, ref, label)}{call(L, ref + "-call")}</div>'


def reviews_btn(L, ref):
    ui = S[L['code']].UI
    return (f'<a class="gr" href="{E(FACTS["google_reviews_url"])}" target="_blank" rel="noopener" data-cta="maps" data-ref="{ref}">'
            f'<span class="gr-g" aria-hidden="true">G</span><span>{E(ui["reviews"])}</span></a>')


# ---------------------------------------------------------------- schema
def business_node(L):
    c = L['code']; m = S[c]
    return {
        '@type': 'AutoRepair', '@id': golive.jsonld_id(CFG), 'name': FACTS['name'], 'alternateName': [FACTS['short'], 'TotalEnergies Quartz Auto Services - CCF Auto Service Specialist'],
        'description': m.SCHEMA['desc'], 'url': absu(I18N.page_path(L, '')), 'telephone': FACTS['phone_e164'],
        'image': CFG.og_image(),
        'address': {'@type': 'PostalAddress', 'streetAddress': FACTS['street'], 'postalCode': FACTS['postcode'],
                    'addressLocality': FACTS['city'], 'addressRegion': FACTS['state'], 'addressCountry': FACTS['country']},
        'geo': {'@type': 'GeoCoordinates', 'latitude': FACTS['geo'][0], 'longitude': FACTS['geo'][1]},
        'openingHoursSpecification': [{'@type': 'OpeningHoursSpecification', 'dayOfWeek': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'],
                                       'opens': FACTS['hours'][1], 'closes': FACTS['hours'][2]}],
        'hasMap': FACTS['google_maps_cid'],
        'sameAs': [FACTS['google_maps_cid'], FACTS['facebook']],
        'areaServed': [{'@type': 'Place', 'name': a['area']} for a in AREAS['en'] if a['slug'] != 'simpang-renggam-highway-exit'] + [{'@type': 'City', 'name': 'Simpang Renggam'}],
        'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': m.SCHEMA['catalog'], 'itemListElement': [
            {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': SVC[c][s]['name'], 'url': absu(I18N.page_path(L, s + '/'))}} for s in SVC_SLUGS]},
    }   # priceRange, aggregateRating, review: omitted (never claimed)


def service_node(L, name, path, desc):
    return {'@type': 'Service', 'name': name, 'description': desc, 'url': absu(I18N.page_path(L, path)),
            'provider': {'@id': golive.jsonld_id(CFG)}, 'areaServed': {'@type': 'City', 'name': 'Simpang Renggam'}}


def faq_node(items):
    return {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': f['q'], 'acceptedAnswer': {'@type': 'Answer', 'text': f['a']}} for f in items]}


def crumbs_node(L, trail):
    return {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': absu(I18N.page_path(L, p))} for i, (n, p) in enumerate(trail)]}


def ld(graph):
    return '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False).replace('</', '<\\/') + '</script>'


# ---------------------------------------------------------------- head / header / footer
def head(L, path, title, desc, graph, preload=None, share=True, robots='noindex, nofollow'):
    tags = golive.head_tags(CFG, path, L['code']) if share else ''
    pre = ''
    if preload and preload in PH:
        vs = PH[preload]['w']
        pre = f'<link rel="preload" as="image" href="{u("img/p/" + vs[-1][1])}" imagesrcset="{", ".join(u("img/p/" + f) + f" {w}w" for w, f in vs)}" imagesizes="(min-width: 900px) 44vw, 100vw" fetchpriority="high">\n'
    return f'''<!doctype html>
<html lang="{L['hreflang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="robots" content="{robots}">
<meta name="theme-color" content="#0E5A3A">
{tags}
<meta property="og:type" content="website">
<meta property="og:site_name" content="{E(FACTS['short'])}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
{I18N.og_locale_tags(L)}
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{E(title)}">
<meta name="twitter:description" content="{E(desc)}">
<link rel="icon" href="{u('img/favicon.svg')}?v={V['fav']}" type="image/svg+xml">
<link rel="apple-touch-icon" href="{u('img/apple-touch-icon.png')}?v={V['touch']}">
<link rel="preload" href="{u('fonts/barlowc-700.woff2')}" as="font" type="font/woff2" crossorigin>
{pre}<link rel="stylesheet" href="{u('site.css')}?v={V['css']}">
{ld(graph)}
</head>
<body class="lg-{L['code']}">
<a class="skip" href="#main">{E(S[L['code']].UI['skip'])}</a>
{SPRITE}'''


def nav_items(ui):
    return [('services/', ui['nav_services']), ('stories/', ui['nav_stories']), ('areas/', ui['nav_areas']), ('about/', ui['nav_about']), ('contact/', ui['nav_contact'])]


def header(L, path):
    c = L['code']; ui = S[c].UI
    sw = I18N.switcher(u, path, L, ui['lang_aria'])
    nav = nav_items(ui)
    navh = ''.join(f'<a href="{lp(L, p)}"{" aria-current=\"page\"" if p == path else ""}>{E(t)}</a>' for p, t in nav)
    drawer_svc = ''.join(f'<a href="{lp(L, s + "/")}">{E(SVC[c][s]["name"])}</a>' for s in SVC_SLUGS)
    drawer_main = ''.join(f'<a href="{lp(L, p)}">{E(t)}</a>' for p, t in nav[1:] + [('articles/', ui['articles'])])
    return f'''<header class="top" data-ref="header"><div class="w top-in">
<a class="brand" href="{lp(L, '')}" aria-label="{E(FACTS['short'])}">{wordmark()}<span class="brand-sub">{E(ui['brand_sub'])}</span></a>
<nav class="tnav" aria-label="{E(ui['menu'])}">{navh}</nav>
{sw}
{wa(L, S[c].HOME['wa'], 'nav', cls='k k-wa k-sm top-wa')}
<details class="drawer"><summary aria-label="{E(ui['menu'])}">{ico('menu')}</summary><div class="drawer-pan">
<div><p class="drawer-h">{E(ui['nav_services'])}</p>{drawer_svc}</div>
<div>{drawer_main}</div>
<div class="ks">{wa(L, S[c].HOME['wa'], 'menu', ui['wa_long'])}{call(L, 'menu-call')}</div>
</div></details>
</div></header>'''


def footer(L):
    c = L['code']; m = S[c]; ui = m.UI
    svc = ''.join(f'<li><a href="{lp(L, s + "/")}">{E(SVC[c][s]["name"])}</a></li>' for s in SVC_SLUGS)
    areas = ''.join(f'<li><a href="{lp(L, "areas/" + a["slug"] + "/")}">{E(a["area"])}</a></li>' for a in AREAS[c])
    site = ''.join(f'<li><a href="{lp(L, p)}">{E(t)}</a></li>' for p, t in [('', ui['home'])] + nav_items(ui) + [('articles/', ui['articles'])])
    return f'''<footer class="foot" data-ref="footer">
<div class="lane" aria-hidden="true"></div>
<div class="w">
<div class="foot-sign"><div>{wordmark('wmk wmk-lg')}<p>{E(FACTS['name'])}<br>{E(FACTS['network'])}</p></div>
<div class="ks">{wa(L, m.HOME['wa'], 'footer')}{call(L, 'footer-call')}</div></div>
<div class="foot-rev">{reviews_btn(L, 'footer-reviews')}<a class="gw" href="{E(FACTS['google_write_review'])}" target="_blank" rel="noopener" data-cta="maps" data-ref="footer-write-review">{E(ui['review_write'])}</a></div>
<div class="foot-cols">
<div><h2>{E(ui['address_label'])}</h2><p>{E(FACTS['address_line'])}</p><p><a href="{maps_url()}" target="_blank" rel="noopener" data-cta="map" data-ref="footer-map">{E(ui['map'])}</a><br><a href="{FACTS['waze']}" target="_blank" rel="noopener" data-cta="map" data-ref="footer-waze">{E(ui['waze'])}</a></p>
<h2>{E(ui['hours_label'])}</h2><p>{E(m.CONTACT['hours'])}</p>
<h2>{E(ui['phone_label'])}</h2><p><a href="tel:{FACTS['phone_e164']}" data-cta="call" data-ref="footer-tel">{E(FACTS['phone_display'])}</a></p>
<p class="soc"><a href="{FACTS['facebook']}" target="_blank" rel="noopener" aria-label="Facebook">{ico('fb')}</a></p></div>
<div><h2>{E(ui['footer_services'])}</h2><ul>{svc}</ul><h2>{E(ui['footer_areas'])}</h2><ul>{areas}</ul></div>
<div><h2>{E(ui['footer_site'])}</h2><ul>{site}<li>{I18N.privacy_link(u, L)}</li></ul></div>
</div>
<div class="credit"><span>&copy; {date.today().year} {E(FACTS['name'])}</span><a href="https://autoseo.my/">{E(ui['footer_credit'])}</a></div>
</div></footer>
<div class="dock" data-ref="sticky-dock">{wa(L, m.HOME['wa'], 'sticky-dock', ui['wa_long'])}{call(L, 'sticky-dock-call')}</div>
<script src="{u('site.js')}?v={V['js']}" defer></script>
<script src="{u('p1-cta.js')}?v={V['cta']}" defer></script>
</body>
</html>
'''


# ---------------------------------------------------------------- blocks
def faq_html(L, items):
    ui = S[L['code']].UI
    return f'<h2>{E(ui["faq_h2"])}</h2><div class="qa">' + ''.join(f'<details><summary><span>{E(f["q"])}</span>{ico("plus")}</summary><p>{E(f["a"])}</p></details>' for f in items) + '</div>'


def ticks(items):
    return '<ul class="tk">' + ''.join(f'<li>{ico("check")}<span>{E(t)}</span></li>' for t in items) + '</ul>'


def crumbs(L, trail):
    parts = [f'<a href="{lp(L, p)}">{E(n)}</a>' for n, p in trail[:-1]] + [f'<span aria-current="page">{E(trail[-1][0])}</span>']
    return '<nav class="bc" aria-label="Breadcrumb">' + '<span aria-hidden="true">›</span>'.join(parts) + '</nav>'


def sign_stack(L, slugs):
    """Services as stacked highway-sign rows."""
    c = L['code']
    rows = ''.join(f'<li><a class="sg-row" href="{lp(L, s + "/")}"><span class="sg-n">{i + 1}</span><span class="sg-t"><b>{E(SVC[c][s]["name"])}</b>'
                   f'<span>{E(SVC[c][s]["board_line"])}</span></span>{ico("arrow", "ic sg-go")}</a></li>' for i, s in enumerate(slugs))
    return f'<ol class="sg-stack">{rows}</ol>'


def lane_steps(L):
    pr = S[L['code']].PROCESS
    steps = ''.join(f'<li><span class="ln-n">{i + 1}</span><h3>{E(s["t"])}</h3><p>{E(s["d"])}</p></li>' for i, s in enumerate(pr['steps']))
    return (f'<section class="band band-asph"><div class="w"><div class="hd2"><h2>{E(pr["h2"])}</h2><p>{E(pr["p"])}</p></div>'
            f'<ol class="ln">{steps}</ol></div></section>')


def quote_card(L, it, full=False):
    c = L['code']; ui = S[c].UI
    y = it['date'][:4]
    note = f'<small>{E(ui["translated"])}</small>' if it['translated'] else ''
    extra = (f'<h3>{E(it["h3"])}</h3><p>{E(it["what"])}</p><a class="tl" href="{lp(L, it["link"])}">{E(ui["story_link"])}{ico("arrow")}</a>') if full else ''
    return (f'<article class="qt"><blockquote>{ico("quote", "ic qt-ic")}<p>{E(it["quote"])}</p>{note}</blockquote>'
            f'<p class="qt-by"><b>{E(it["who"])}</b> · {E(ui["from_google"])} · {y}</p>{extra}</article>')


def cta_band(L, wa_text, ref='cta-band'):
    m = S[L['code']]
    return (f'<section class="band band-sign cta-b"><div class="w"><div><span class="ex-tag">{E(m.UI["exit_tag"])}</span><h2>{E(m.HOME["cta_h2"])}</h2><p>{E(m.HOME["cta_p"])}</p></div>'
            f'{ctas(L, wa_text, ref)}</div></section>')


def visit_block(L, ref='visit'):
    c = L['code']; m = S[c]; ui = m.UI
    return (f'<div class="vis"><div class="vis-tx"><h2>{E(m.HOME["visit_h2"])}</h2>'
            f'<p class="vi">{ico("pin")}<span>{E(FACTS["address_line"])}</span></p>'
            f'<p class="vi">{ico("clock")}<span>{E(m.CONTACT["hours"])}</span></p>'
            f'<p class="vi">{ico("phone")}<span><a href="tel:{FACTS["phone_e164"]}" data-cta="call" data-ref="{ref}-tel">{E(FACTS["phone_display"])}</a></span></p>'
            f'<p class="vl"><a class="tl" href="{maps_url()}" target="_blank" rel="noopener" data-cta="map" data-ref="{ref}-map">{E(ui["map"])}{ico("arrow")}</a>'
            f'<a class="tl" href="{FACTS["waze"]}" target="_blank" rel="noopener" data-cta="map" data-ref="{ref}-waze">{E(ui["waze"])}{ico("arrow")}</a></p>'
            f'{reviews_btn(L, ref + "-reviews")}</div>'
            f'<div class="mapf" data-map="{E(FACTS["map_embed"])}" data-title="{E(FACTS["short"])}"><a class="map-o" href="{maps_url()}" target="_blank" rel="noopener" data-cta="map" data-ref="{ref}-mapcard">{ico("pin")}<span>{E(ui["map"])}</span></a></div></div>')


def aside(L, wa_text, ref, related):
    c = L['code']; m = S[c]; ui = m.UI
    rel = ''.join(f'<li><a href="{lp(L, s + "/")}">{E(SVC[c][s]["name"])}{ico("arrow")}</a></li>' for s in related)
    return (f'<aside class="as"><div class="as-box as-sign"><span class="ex-tag">{E(ui["exit_tag"])}</span><h2>{E(m.HOME["cta_h2"])}</h2><p>{E(m.HOME["cta_p"])}</p>'
            f'{wa(L, wa_text, ref, ui["wa_book"])}{call(L, ref + "-call")}</div>'
            f'<div class="as-box"><h2>{E(ui["related"])}</h2><ul class="rl">{rel}</ul></div></aside>')


def phero(L, trail, h1, lead, wa_text=None, photo=None, alt='', tag=None, ref='hero'):
    c = L['code']; ui = S[c].UI
    ph = f'<figure class="ph-fig">{pic(photo, alt, "(min-width: 900px) 40vw, 100vw", eager=True)}</figure>' if photo and photo in PH else ''
    cta = ctas(L, wa_text, ref, hero=True) if wa_text else ''
    t = f'<span class="ex-tag">{E(tag or ui["exit_tag"])}</span>'
    return (f'<section class="phero{" has-fig" if ph else ""}"><div class="w ph-in"><div class="ph-sign">{crumbs(L, trail)}{t}<h1>{E(h1)}</h1>'
            f'<p class="lead">{E(lead)}</p>{cta}</div>{ph}</div></section>')


# ---------------------------------------------------------------- pages
def page_home(L):
    c = L['code']; m = S[c]; h = m.HOME; ui = m.UI
    hero = f'''<section class="hero"><div class="w hero-in">
<div class="hero-sign"><p class="hero-dest"><span class="ex-tag">{E(ui['exit_tag'])}</span><span>{E(h['sign_top'])}</span>{ico('up', 'ic hero-up')}</p>
<h1>{E(h['h1'])}</h1><p class="lead">{E(h['lead'])}</p>{ctas(L, h['wa'], 'hero', hero=True)}
<p class="hero-meta">{ico('clock')}<span>{E(m.CONTACT['hours'])}</span></p></div>
<figure class="hero-fig">{pic(HERO, ALT[HERO][c], '(min-width: 900px) 44vw, 100vw', eager=True)}<figcaption>{E(h['sign_sub'])} · TotalEnergies Quartz Auto Services</figcaption></figure>
</div></section>'''
    intro = f'''<section class="band"><div class="w split"><h2 class="big-h">{E(h['intro_h2'])}</h2><p class="intro">{E(h['intro_p'])}</p></div></section>'''
    board = f'''<section class="band band-paper" id="services"><div class="w"><div class="hd2"><h2>{E(h['board_h2'])}</h2><p>{E(h['board_p'])}</p></div>
{sign_stack(L, SVC_SLUGS)}</div></section>'''
    items = S[c].STORIES['items'][:4]
    stories = f'''<section class="band"><div class="w"><div class="hd2"><h2>{E(h['stories_h2'])}</h2><p>{E(h['stories_p'])}</p></div>
<div class="qts">{''.join(quote_card(L, it) for it in items)}</div>
<p class="more"><a class="tl" href="{lp(L, 'stories/')}">{E(ui['all_stories'])}{ico('arrow')}</a>{reviews_btn(L, 'home-reviews')}</p></div></section>'''
    chips = ''.join(f'<li><a href="{lp(L, "areas/" + a["slug"] + "/")}"><small>{E(a["tag"])}</small>{E(a["area"])}</a></li>' for a in AREAS[c])
    areas = f'''<section class="band band-paper"><div class="w"><div class="hd2"><h2>{E(h['areas_h2'])}</h2><p>{E(h['areas_p'])}</p></div><ul class="dest">{chips}</ul>
{visit_block(L)}</div></section>'''
    faq = f'<section class="band"><div class="w nar">{faq_html(L, h["faqs"])}</div></section>'
    graph = [business_node(L), {'@type': 'WebSite', 'name': FACTS['short'], 'url': absu(I18N.page_path(L, ''))}, faq_node(h['faqs'])]
    body = f'''{header(L, '')}
<main id="main">{hero}{intro}{board}{lane_steps(L)}{stories}{areas}{faq}{cta_band(L, h['wa'])}</main>
{footer(L)}'''
    return head(L, '', h['title'], h['desc'], graph, preload=HERO) + body


def page_service(L, slug):
    c = L['code']; m = S[c]; ui = m.UI; sv = SVC[c][slug]; path = slug + '/'
    trail = [(ui['home'], ''), (ui['nav_services'], 'services/'), (sv['name'], path)]
    secs = ''.join(f'<h2>{E(x["h2"])}</h2><p>{E(x["p"])}</p>' for x in sv['sections'])
    story = next((it for it in m.STORIES['items'] if it['link'] == path), None)
    sbox = quote_card(L, story) if story else ''
    areas = ''.join(f'<li><a href="{lp(L, "areas/" + a["slug"] + "/")}"><small>{E(a["tag"])}</small>{E(a["area"])}</a></li>' for a in AREAS[c])
    extra = ''
    if slug == 'engine-oil-change-simpang-renggam' and 'gp-quartz-7000' in PH:
        extra = f'<figure class="in-fig">{pic("gp-quartz-7000", ALT["gp-quartz-7000"][c], "(min-width: 900px) 320px, 70vw")}</figure>'
    graph = [business_node(L), service_node(L, sv['name'], path, sv['desc']), crumbs_node(L, trail), faq_node(sv['faqs'])]
    photo = sv['photo'] or None
    body = f'''{header(L, path)}
<main id="main">{phero(L, trail, sv['h1'], sv['lead'], sv['wa'], photo, ALT.get(photo, {}).get(c, ''))}
<div class="pg"><div class="w c2"><article class="prose">
<p class="intro">{E(sv['intro'])}</p>{sbox}{secs}{extra}
<div class="chk"><h2>{E(sv['checklist_h2'])}</h2>{ticks(sv['checklist'])}</div>
<div class="mid"><p>{E(m.HOME['cta_p'])}</p>{ctas(L, sv['wa'], 'mid')}</div>
{faq_html(L, sv['faqs'])}
<h2>{E(ui['areas_near'])}</h2><ul class="dest sm">{areas}</ul>
</article>{aside(L, sv['wa'], 'aside', sv['related'])}</div></div>
{lane_steps(L)}</main>
{footer(L)}'''
    return head(L, path, sv['title'], sv['desc'], graph, preload=photo) + body


def page_services_hub(L):
    c = L['code']; m = S[c]; ui = m.UI; hb = m.SERVICES_HUB; path = 'services/'
    trail = [(ui['home'], ''), (ui['nav_services'], path)]
    graph = [business_node(L), crumbs_node(L, trail), {'@type': 'ItemList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'url': absu(I18N.page_path(L, s + '/')), 'name': SVC[c][s]['name']} for i, s in enumerate(SVC_SLUGS)]}]
    paras = ''.join(f'<p>{E(p)}</p>' for p in hb['paras'])
    body = f'''{header(L, path)}
<main id="main">{phero(L, trail, hb['h1'], hb['lead'], m.HOME['wa'])}
<div class="pg"><div class="w"><p class="intro nar">{E(hb['intro'])}</p>{sign_stack(L, SVC_SLUGS)}<div class="prose nar mt">{paras}</div></div></div>
{lane_steps(L)}{cta_band(L, m.HOME['wa'])}</main>
{footer(L)}'''
    return head(L, path, hb['title'], hb['desc'], graph) + body


def page_stories(L):
    c = L['code']; m = S[c]; ui = m.UI; st = m.STORIES; path = 'stories/'
    trail = [(ui['home'], ''), (ui['nav_stories'], path)]
    cards = ''.join(quote_card(L, it, full=True) for it in st['items'])
    graph = [business_node(L), crumbs_node(L, trail)]
    body = f'''{header(L, path)}
<main id="main">{phero(L, trail, st['h1'], st['lead'], m.HOME['wa'])}
<div class="pg"><div class="w"><p class="intro nar">{E(st['intro'])}</p><div class="qts qts-full">{cards}</div>
<div class="mid nar"><p>{E(st['more_p'])}</p><p class="more">{reviews_btn(L, 'stories-reviews')}<a class="gw" href="{E(FACTS['google_write_review'])}" target="_blank" rel="noopener" data-cta="maps" data-ref="stories-write-review">{E(ui['review_write'])}</a></p></div></div></div>
{cta_band(L, m.HOME['wa'])}</main>
{footer(L)}'''
    return head(L, path, st['title'], st['desc'], graph) + body


def page_areas_hub(L):
    c = L['code']; m = S[c]; ui = m.UI; hb = m.AREAS_HUB; path = 'areas/'
    trail = [(ui['home'], ''), (ui['nav_areas'], path)]
    rows = ''.join(f'<li><a href="{lp(L, "areas/" + a["slug"] + "/")}"><span class="ex-tag">{E(a["tag"])}</span><b>{E(a["area"])}</b><span>{E(a["intro"])}</span>'
                   f'<span class="al-more">{E(a["body"][0])}</span>{ico("arrow")}</a></li>' for a in AREAS[c])
    graph = [business_node(L), crumbs_node(L, trail)]
    body = f'''{header(L, path)}
<main id="main">{phero(L, trail, hb['h1'], hb['lead'], m.HOME['wa'])}
<div class="pg"><div class="w"><p class="intro nar">{E(hb['intro'])}</p><ul class="al">{rows}</ul><p class="intro nar">{E(hb['more'])}</p>{visit_block(L, 'areas-visit')}</div></div>
</main>
{footer(L)}'''
    return head(L, path, hb['title'], hb['desc'], graph) + body


def page_area(L, slug):
    c = L['code']; m = S[c]; ui = m.UI; a = next(y for y in AREAS[c] if y['slug'] == slug); path = 'areas/' + slug + '/'
    trail = [(ui['home'], ''), (ui['nav_areas'], 'areas/'), (a['area'], path)]
    body_p = ''.join(f'<p>{E(p)}</p>' for p in a['body'])
    others = ''.join(f'<li><a href="{lp(L, "areas/" + o["slug"] + "/")}"><small>{E(o["tag"])}</small>{E(o["area"])}</a></li>' for o in AREAS[c] if o['slug'] != slug)
    graph = [business_node(L), crumbs_node(L, trail), faq_node(a['faqs'])]
    body = f'''{header(L, path)}
<main id="main">{phero(L, trail, a['h1'], a['intro'], a['wa'], tag=a['tag'])}
<div class="pg"><div class="w c2"><article class="prose">
<div class="route">{ico('pin')}<p>{E(a['directions'])}</p></div>{body_p}
<h2>{E(ui['nav_services'])}</h2>{sign_stack(L, a['services_focus'])}
<div class="mid"><p>{E(m.HOME['cta_p'])}</p>{ctas(L, a['wa'], 'mid')}</div>
{faq_html(L, a['faqs'])}<h2>{E(ui['areas_near'])}</h2><ul class="dest sm">{others}</ul></article>{aside(L, a['wa'], 'aside', a['services_focus'])}</div>
<div class="w">{visit_block(L, 'area-visit')}</div></div>
</main>
{footer(L)}'''
    return head(L, path, a['title'], a['desc'], graph) + body


def page_about(L):
    c = L['code']; m = S[c]; ui = m.UI; a = m.ABOUT; path = 'about/'
    trail = [(ui['home'], ''), (ui['nav_about'], path)]
    paras = ''.join(f'<p>{E(p)}</p>' for p in a['paras'])
    facts = ''.join(f'<dt>{E(k)}</dt><dd>{E(v)}</dd>' for k, v in a['facts'])
    graph = [business_node(L), crumbs_node(L, trail), {'@type': 'AboutPage', 'name': a['h1'], 'url': absu(I18N.page_path(L, path))}]
    body = f'''{header(L, path)}
<main id="main">{phero(L, trail, a['h1'], a['lead'], m.HOME['wa'], HERO, ALT[HERO][c])}
<div class="pg"><div class="w c2"><article class="prose">{paras}<h2>{E(a['facts_h2'])}</h2><dl class="fx">{facts}</dl>
<h2>{E(a['follow_h2'])}</h2><p class="soc big"><a href="{FACTS['facebook']}" target="_blank" rel="noopener">{ico('fb')}<span>CCF AUTO Service Specialist</span></a></p></article>
{aside(L, m.HOME['wa'], 'aside', SVC_SLUGS[:3])}</div></div>
{lane_steps(L)}</main>
{footer(L)}'''
    return head(L, path, a['title'], a['desc'], graph, preload=HERO) + body


def page_contact(L):
    c = L['code']; m = S[c]; ui = m.UI; ct = m.CONTACT; path = 'contact/'
    trail = [(ui['home'], ''), (ui['nav_contact'], path)]
    graph = [business_node(L), crumbs_node(L, trail), {'@type': 'ContactPage', 'name': ct['h1'], 'url': absu(I18N.page_path(L, path))}]
    body = f'''{header(L, path)}
<main id="main">{phero(L, trail, ct['h1'], ct['lead'], m.HOME['wa'])}
<div class="pg"><div class="w c2"><div class="prose">
<div class="cbox"><p class="num"><a href="tel:{FACTS['phone_e164']}" data-cta="call" data-ref="contact-num">{E(FACTS['phone_display'])}</a></p>
<p class="small">{E(ui['phone_label'])} · {E(ct['hours'])}</p>{ctas(L, m.HOME['wa'], 'contact-wa', ui['wa_long'])}</div>
<h2>{E(ct['tips_h2'])}</h2>{ticks(ct['tips'])}</div>
{aside(L, m.HOME['wa'], 'aside', SVC_SLUGS[:3])}</div>
<div class="w">{visit_block(L, 'contact-visit')}</div></div>
</main>
{footer(L)}'''
    return head(L, path, ct['title'], ct['desc'], graph) + body


def page_articles(L):
    c = L['code']; m = S[c]; ui = m.UI; a = m.ARTICLES; path = 'articles/'
    trail = [(ui['home'], ''), (ui['articles'], path)]
    graph = [business_node(L), crumbs_node(L, trail), {'@type': 'CollectionPage', 'name': a['h1'], 'url': absu(I18N.page_path(L, path))}]
    body = f'''{header(L, path)}
<main id="main">{phero(L, trail, a['h1'], a['lead'])}
<div class="pg"><div class="w nar"><div class="empty" data-articles-hub><p>{E(a['empty'])}</p>{ctas(L, m.HOME['wa'], 'articles', hero=True)}</div>
<h2 class="mt">{E(ui['nav_services'])}</h2>{sign_stack(L, SVC_SLUGS)}</div></div></main>
{footer(L)}'''
    # articles hub is noindex until it has articles (Rule no. 1: no thin pages)
    return head(L, path, a['title'], a['desc'], graph, robots='noindex, follow') + body


UPDATED = {'en': '11 December 2026', 'ms': '11 Disember 2026', 'zh': '2026年12月11日'}


def page_privacy(L):
    c = L['code']; m = S[c]; path = I18N.PRIVACY_PATH
    facts = {'name': FACTS['name'], 'address': FACTS['address_line'], 'wa_display': FACTS['phone_display'], 'wa_link': f'https://wa.me/{FACTS["whatsapp"]}',
             'tel_display': FACTS['phone_display'], 'tel_link': f'tel:{FACTS["phone_e164"]}', 'email': '', 'extras': ['maps'], 'updated': UPDATED[c]}
    body = f'''{header(L, path)}
<main id="main"><div class="pg"><div class="w nar"><article class="prose privacy">{PV.render_main(c, 'my', facts)}</article></div></div></main>
{footer(L)}'''
    return head(L, path, m.PRIVACY['title'], m.PRIVACY['desc'], [business_node(L)]) + body


def page_404():
    L = I18N.DEFAULT; m = S['en']; n = m.NOT_FOUND
    body = f'''{header(L, '')}
<main id="main"><section class="phero"><div class="w ph-in"><div class="ph-sign"><span class="ex-tag">404</span><h1>{E(n['h1'])}</h1><p class="lead">{E(n['p'])}</p>{ctas(L, m.HOME['wa'], 'hero', hero=True)}</div></div></section>
<div class="pg"><div class="w">{sign_stack(L, SVC_SLUGS)}</div></div></main>
{footer(L)}'''
    return head(L, '', n['title'], n['p'], [business_node(L)], share=False) + body


def page_review():
    """Google Review Helper (always noindex, not in sitemap, no tracker)."""
    m = S['en']; r = m.REVIEW
    tips = ''.join(f'<li>{E(t)}</li>' for t in r['tips'])
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(r['title'])}</title><meta name="robots" content="noindex, nofollow"><link rel="stylesheet" href="{u('site.css')}?v={V['css']}"></head>
<body class="rv-page"><main class="rv"><div class="rv-card">{wordmark('wmk wmk-lg')}<h1>{E(r['h1'])}</h1><p>{E(r['p'])}</p>
<a class="k k-wa" href="{E(FACTS['google_write_review'])}" rel="noopener">{E(r['btn'])}</a><h2>{E(r['tips_h2'])}</h2><ul>{tips}</ul><p><a href="{u(I18N.PRIVACY_PATH)}">Privacy</a></p></div></main></body></html>
'''


# ---------------------------------------------------------------- gates
def check_keys():
    bad = []
    en = S['en']
    names = ['UI', 'PROCESS', 'HOME', 'SERVICES', 'SERVICES_HUB', 'STORIES', 'AREAS_HUB', 'ABOUT', 'CONTACT', 'ARTICLES', 'PRIVACY', 'NOT_FOUND', 'SCHEMA', 'LLMS', 'MONTHS', 'REVIEW']
    for c, m in S.items():
        for n in names:
            if not hasattr(m, n):
                bad.append(f'{c}: missing {n}')
                continue
            ev, mv = getattr(en, n), getattr(m, n)
            if isinstance(ev, dict) and set(ev) - set(mv):
                bad.append(f'{c}: {n} missing {sorted(set(ev) - set(mv))}')
        if [s['slug'] for s in m.SERVICES] != SVC_SLUGS:
            bad.append(f'{c}: service slugs differ')
        if [x['slug'] for x in AREAS[c]] != AREA_SLUGS:
            bad.append(f'{c}: area slugs differ')
        if [x['link'] for x in m.STORIES['items']] != [x['link'] for x in en.STORIES['items']]:
            bad.append(f'{c}: story links differ')
    if bad:
        raise SystemExit('KEY CHECK FAILED:\n' + '\n'.join(bad))


INDEX_PAGES = [p for p in PAGES if p != 'articles/']   # empty articles hub stays out of sitemap/llms until it has articles


def main():
    prep_photos()
    check_keys()
    if os.path.isdir(DIST):
        shutil.rmtree(DIST)
    os.makedirs(DIST)
    for d in ('fonts', 'img', 'images'):
        src = os.path.join(HERE, d)
        if os.path.isdir(src):
            shutil.copytree(src, os.path.join(DIST, d))
    shutil.copy(os.path.join(HERE, 'site.css'), DIST)
    shutil.copy(os.path.join(HERE, 'site.js'), DIST)
    cta = open('/mnt/project-files/templates/new-site-starter/p1-cta.js').read().replace("var SITE='SLUG'", "var SITE='ccf-auto'")
    cta = re.sub(r'^/\*.*?\*/\s*', '/* tap counter */\n', cta, count=1, flags=re.S)  # white label
    assert "var SITE='ccf-auto'" in cta
    open(os.path.join(DIST, 'p1-cta.js'), 'w').write(cta)
    V.update(css=vhash(os.path.join(DIST, 'site.css')), js=vhash(os.path.join(DIST, 'site.js')), cta=vhash(os.path.join(DIST, 'p1-cta.js')),
             fav=vhash(os.path.join(DIST, 'img/favicon.svg')), touch=vhash(os.path.join(DIST, 'img/apple-touch-icon.png')))
    built = {}
    for L in LANGS:
        for p in PAGES:
            if p == '':
                h = page_home(L)
            elif p == 'services/':
                h = page_services_hub(L)
            elif p.rstrip('/') in SVC_SLUGS:
                h = page_service(L, p.rstrip('/'))
            elif p == 'stories/':
                h = page_stories(L)
            elif p == 'areas/':
                h = page_areas_hub(L)
            elif p.startswith('areas/'):
                h = page_area(L, p.split('/')[1])
            elif p == 'about/':
                h = page_about(L)
            elif p == 'contact/':
                h = page_contact(L)
            elif p == 'articles/':
                h = page_articles(L)
            elif p == I18N.PRIVACY_PATH:
                h = page_privacy(L)
            sp = I18N.page_path(L, p)
            out = os.path.join(DIST, sp, 'index.html')
            os.makedirs(os.path.dirname(out), exist_ok=True)
            open(out, 'w').write(h)
            built[sp] = h
    open(os.path.join(DIST, '404.html'), 'w').write(page_404())
    os.makedirs(os.path.join(DIST, 'review'), exist_ok=True)
    open(os.path.join(DIST, 'review', 'index.html'), 'w').write(page_review())
    open(os.path.join(DIST, 'sitemap.xml'), 'w').write(golive.sitemap_xml(CFG, INDEX_PAGES, TODAY))
    open(os.path.join(DIST, 'robots.txt'), 'w').write(golive.robots_txt(CFG))
    llms = golive.llms_header(CFG, FACTS['name'] + ', Simpang Renggam, Johor', S['en'].LLMS['summary'])
    for L in LANGS:
        llms += f"\n## {L['name']}\n"
        for p in INDEX_PAGES:
            sp = I18N.page_path(L, p)
            t = re.search(r'<title>(.*?)</title>', built[sp]).group(1)
            llms += f'- [{html.unescape(t)}]({absu(sp)})\n'
    open(os.path.join(DIST, 'llms.txt'), 'w').write(llms)
    probs = []
    if len(LANGS) == 3:
        probs += I18N.check_privacy(set(built), built) + I18N.check_twins(set(built))
    if probs:
        raise SystemExit('GATE FAILED:\n' + '\n'.join(probs))
    print(f'built {len(built)} pages + 404 + review into {os.path.abspath(DIST)}; photos {len(PH)}')


if __name__ == '__main__':
    main()
