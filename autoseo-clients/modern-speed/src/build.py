#!/usr/bin/env python3
"""Modern Speed Auto Garage (Taman Mount Austin, Johor Bahru) AutoSEO preview build, 11 Dec 2026.

Template-first for invisible parts (head tags, schema, CTA tracking, privacy, sitemap, go-live switch); visible design is
this site's own ("blue-and-red shopfront": slanted photo frames, bay cards, lane process).
Copy: strings_en.py written once in English; strings_ms.py / strings_zh.py are cheap translations with the same keys (Rule 6).
Facts: facts.json only. Photos: the business's own Google listing uploads + own website photos (resources/photos).
Run: python3 build.py            -> ../dist/   (MS_LANGS=en for an English-only pass)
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

DIST = os.environ.get('MS_DIST') or os.path.join(HERE, '..', 'dist')
FACTS = json.load(open(os.path.join(HERE, 'facts.json')))
CFG = golive.load(os.path.join(HERE, 'site.json'))
P, BASE = golive.build_base(os.path.join(HERE, 'site.json'))
LANGS = I18N.build_langs(True)   # Malaysian address: EN + BM + 中文 (Rule 6)
if os.environ.get('MS_LANGS'):
    LANGS = [L for L in LANGS if L['code'] in os.environ['MS_LANGS'].split(',')]
TODAY = date.today().isoformat()
E = html.escape
S = {L['code']: importlib.import_module('strings_' + L['code']) for L in LANGS}
SVC = {c: {s['slug']: s for s in m.SERVICES} for c, m in S.items()}
BR = {c: {b['slug']: b for b in m.BRANDS} for c, m in S.items()}
SVC_SLUGS = [s['slug'] for s in S['en'].SERVICES]
BR_SLUGS = [b['slug'] for b in S['en'].BRANDS]
HERO = 'ms-workshop'
PAGES = ([''] + ['services/'] + [s + '/' for s in SVC_SLUGS] + ['brands/'] + [b + '/' for b in BR_SLUGS]
         + ['about/', 'contact/', I18N.PRIVACY_PATH])
V = {}
PH = {}


def u(p=''):
    return P + '/' + p


def lp(L, p=''):
    return u(I18N.page_path(L, p))


def absu(p=''):
    return CFG.canon(p)


def vhash(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()[:8]


# ---------------------------------------------------------------- photos (business's own)
def prep_photos():
    src = os.path.join(HERE, '..', 'resources', 'photos')
    out = os.path.join(HERE, 'img', 'p')
    os.makedirs(out, exist_ok=True)
    for f in sorted(os.listdir(src)):
        if not f.endswith('.jpg'):
            continue
        key = f[:-4]
        im = Image.open(os.path.join(src, f)).convert('RGB')
        variants = []
        for w in (480, 800, 1200, 1600):
            if w > im.width:
                if not variants or variants[-1][0] < im.width:
                    w = im.width
                else:
                    break
            name = f'{key}-{w}.webp'
            dst = os.path.join(out, name)
            if not os.path.exists(dst):
                im.resize((w, round(im.height * w / im.width)), Image.LANCZOS).save(dst, 'WEBP', quality=80, method=6)
            if not variants or variants[-1][0] != w:
                variants.append((w, name))
            if w == im.width:
                break
        PH[key] = {'w': variants, 'size': (im.width, im.height)}


def pic(key, alt, sizes='(min-width: 900px) 480px, 92vw', eager=False, cls=''):
    vs = PH[key]['w']
    big = vs[-1]
    mid = next((v for v in vs if v[0] >= 800), big)
    ow, oh = PH[key]['size']
    srcset = ', '.join(f'{u("img/p/" + f)} {w}w' for w, f in vs)
    load = 'fetchpriority="high" decoding="async"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ''
    src = big if eager else mid
    aw = min(480, int(big[0] / 1.5))   # width/height attrs = aspect ratio only (layout box), never the file size
    return (f'<img{c} src="{u("img/p/" + src[1])}" srcset="{srcset}" sizes="{sizes}" width="{aw}" height="{round(oh * aw / ow)}" '
            f'alt="{E(alt)}" {load}>')


SPRITE = '''<svg class="sprite" aria-hidden="true" focusable="false"><defs>
<symbol id="i-wa" viewBox="0 0 24 24"><path d="M12 3.2a8.8 8.8 0 0 0-7.6 13.2L3.3 20.7l4.4-1.1A8.8 8.8 0 1 0 12 3.2z"/><path d="M9 8.3c.3-.6.6-.6.9-.6h.5c.2 0 .4 0 .6.5l.7 1.7c.1.2.1.4 0 .6l-.5.7c-.1.2-.2.3 0 .6.4.8 1.6 2 2.6 2.4.3.1.4.1.6-.1l.7-.8c.2-.2.4-.2.6-.1l1.6.8c.3.1.4.2.4.4 0 .5-.3 1.4-1.2 1.8-.7.3-1.6.4-3.6-.6-2.4-1.2-3.9-3.6-4.1-4-.2-.4-.8-1.4-.8-2.4 0-.8.2-1.3.4-1.6z"/></symbol>
<symbol id="i-phone" viewBox="0 0 24 24"><path d="M6.5 3.5h3l1.5 4-2 1.3a11 11 0 0 0 6.2 6.2l1.3-2 4 1.5v3a2 2 0 0 1-2.2 2A17 17 0 0 1 4.5 5.7a2 2 0 0 1 2-2.2z"/></symbol>
<symbol id="i-pin" viewBox="0 0 24 24"><path d="M12 21s-6.5-6.2-6.5-11.2a6.5 6.5 0 0 1 13 0C18.5 14.8 12 21 12 21z"/><circle cx="12" cy="9.8" r="2.3"/></symbol>
<symbol id="i-clock" viewBox="0 0 24 24"><circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/></symbol>
<symbol id="i-go" viewBox="0 0 24 24"><path d="M9 5l7 7-7 7"/></symbol>
<symbol id="i-chev" viewBox="0 0 24 24"><path d="M9.5 6l6 6-6 6"/></symbol>
<symbol id="i-plus" viewBox="0 0 24 24"><path d="M12 5v14M5 12h14"/></symbol>
<symbol id="i-tick" viewBox="0 0 24 24"><path d="M4.5 12.5l4.5 4.5 10.5-11"/></symbol>
<symbol id="i-menu" viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16"/></symbol>
<symbol id="i-star" viewBox="0 0 24 24"><path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z"/></symbol>
<symbol id="i-ig" viewBox="0 0 24 24"><rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r=".9"/></symbol>
<symbol id="i-fb" viewBox="0 0 24 24"><path d="M14 8.5h2.5V5H14a3.5 3.5 0 0 0-3.5 3.5V11H8v3.5h2.5V21H14v-6.5h2.5L17 11h-3V9a.5.5 0 0 1 .5-.5z"/></symbol>
</defs></svg>'''


def ico(name, cls='ico'):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{name}"/></svg>'


def wordmark(cls='mark'):
    return f'<span class="{cls}"><b>MODERN</b><b>SPEED</b></span>'


# ---------------------------------------------------------------- CTAs (tracked by p1-cta.js; data-ref per placement)
def wa(L, text, ref, label=None, cls='btn btn-wa'):
    ui = S[L['code']].UI
    href = f'https://wa.me/{FACTS["whatsapp"]}?text=' + urllib.parse.quote(text)
    return (f'<a class="{cls}" href="{href}" target="_blank" rel="noopener" data-cta="whatsapp" data-ref="{ref}" aria-label="{E(ui["wa_aria"])}">'
            f'{ico("wa")}<span>{E(label or ui["wa"])}</span></a>')


def call(L, ref, cls='btn btn-call', label=None):
    ui = S[L['code']].UI
    return (f'<a class="{cls}" href="tel:{FACTS["phone_e164"]}" data-cta="call" data-ref="{ref}" aria-label="{E(ui["call_aria"])}">'
            f'{ico("phone")}<span>{E(label or ui["call"])}</span></a>')


def ctas(L, text, ref, hero=False, label=None):
    h = ' data-hero-cta' if hero else ''
    return f'<div class="ctas"{h}>{wa(L, text, ref, label)}{call(L, ref + "-call")}</div>'


def g_reviews(L, ref):
    ui = S[L['code']].UI
    return (f'<a class="greview" href="{E(FACTS["google_reviews_url"])}" target="_blank" rel="noopener" data-cta="maps" data-ref="{ref}">'
            f'{ico("star")}<span>{E(ui["reviews"])}</span></a>')


def maps_url():
    return 'https://www.google.com/maps/search/?api=1&query=' + urllib.parse.quote(FACTS['maps_query']) + '&query_place_id=' + FACTS['google_place_id']


# ---------------------------------------------------------------- schema
def business_node(L):
    c = L['code']; m = S[c]
    return {
        '@type': 'AutoRepair', '@id': golive.jsonld_id(CFG), 'name': FACTS['name'], 'alternateName': FACTS['short'],
        'description': m.SCHEMA['desc'], 'url': absu(I18N.page_path(L, '')), 'telephone': FACTS['phone_e164'],
        'image': CFG.og_image(), 'identifier': FACTS['reg'],
        'address': {'@type': 'PostalAddress', 'streetAddress': FACTS['street'], 'postalCode': FACTS['postcode'],
                    'addressLocality': FACTS['city'], 'addressRegion': FACTS['state'], 'addressCountry': FACTS['country']},
        'geo': {'@type': 'GeoCoordinates', 'latitude': FACTS['lat'], 'longitude': FACTS['lng']},
        'hasMap': maps_url(),
        'openingHoursSpecification': [{'@type': 'OpeningHoursSpecification', 'dayOfWeek': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'],
                                       'opens': '09:00', 'closes': '18:30'}],
        'sameAs': [FACTS['google_maps'], FACTS['facebook'], FACTS['instagram']],
        'areaServed': [{'@type': 'Place', 'name': a} for a in S['en'].AREAS],
        'brand': [{'@type': 'Brand', 'name': n} for n in ['Mercedes-Benz', 'BMW', 'Porsche', 'Lamborghini']],
        'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': m.SCHEMA['catalog'], 'itemListElement': [
            {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': SVC[c][s]['name'], 'url': absu(I18N.page_path(L, s + '/'))}} for s in SVC_SLUGS]},
    }   # priceRange, aggregateRating, review: never claimed


def service_node(L, name, path, desc):
    return {'@type': 'Service', 'name': name, 'description': desc, 'url': absu(I18N.page_path(L, path)),
            'provider': {'@id': golive.jsonld_id(CFG)}, 'areaServed': {'@type': 'City', 'name': 'Johor Bahru'}}


def faq_node(items):
    return {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': f['q'], 'acceptedAnswer': {'@type': 'Answer', 'text': f['a']}} for f in items]}


def crumbs_node(L, trail):
    return {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': absu(I18N.page_path(L, p))} for i, (n, p) in enumerate(trail)]}


def webpage_node(L, path, name, typ='WebPage'):
    return {'@type': typ, 'name': name, 'url': absu(I18N.page_path(L, path)), 'inLanguage': L['hreflang'], 'about': {'@id': golive.jsonld_id(CFG)}}


def ld(graph):
    return '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False).replace('</', '<\\/') + '</script>'


# ---------------------------------------------------------------- shared head / header / footer
def head(L, path, title, desc, graph, preload=None, robots='noindex, nofollow', share=True):
    tags = golive.head_tags(CFG, path, L['code']) if share else ''
    pre = ''
    if preload:
        vs = PH[preload]['w']
        pre = f'<link rel="preload" as="image" href="{u("img/p/" + vs[-1][1])}" imagesrcset="{", ".join(u("img/p/" + f) + f" {w}w" for w, f in vs)}" imagesizes="(min-width: 900px) 58vw, 100vw" fetchpriority="high">\n'
    return f'''<!doctype html>
<html lang="{L['hreflang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="robots" content="{robots}">
<meta name="theme-color" content="#1C3FAA">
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
<link rel="preload" href="{u('fonts/titillium-700i.woff2')}" as="font" type="font/woff2" crossorigin>
{pre}<link rel="stylesheet" href="{u('site.css')}?v={V['css']}">
{ld(graph)}
</head>
<body class="l-{L['code']}">
<a class="skip" href="#main">{E(S[L['code']].UI['skip'])}</a>
{SPRITE}'''


def header(L, path):
    c = L['code']; ui = S[c].UI
    sw = I18N.switcher(u, path, L, ui['lang_aria'], cls='langs')
    nav = [('services/', ui['nav_services']), ('brands/', ui['nav_brands']), ('about/', ui['nav_about']), ('contact/', ui['nav_contact'])]
    cur = lambda p: ' aria-current="page"' if p == path else ''  # noqa: E731
    navh = ''.join(f'<a href="{lp(L, p)}"{cur(p)}>{E(t)}</a>' for p, t in nav)
    m_svc = ''.join(f'<a href="{lp(L, s + "/")}">{E(SVC[c][s]["name"])}</a>' for s in SVC_SLUGS)
    m_br = ''.join(f'<a href="{lp(L, b + "/")}">{E(BR[c][b]["name"])}</a>' for b in BR_SLUGS)
    m_main = ''.join(f'<a href="{lp(L, p)}">{E(t)}</a>' for p, t in [('', ui['home'])] + nav)
    return f'''<header class="top" data-ref="header"><div class="wrap top-in">
<a class="home-link" href="{lp(L, '')}" aria-label="{E(FACTS['short'])}">{wordmark()}</a>
<nav class="mainnav" aria-label="{E(ui['menu'])}">{navh}</nav>
{sw}
{wa(L, S[c].HOME['wa'], 'nav', cls='btn btn-wa top-wa')}
<details class="drawer"><summary aria-label="{E(ui['menu'])}">{ico('menu')}</summary><div class="drawer-in">
<div><p class="drawer-h">{E(ui['nav_services'])}</p>{m_svc}</div>
<div><p class="drawer-h">{E(ui['nav_brands'])}</p>{m_br}<p class="drawer-h">{E(ui['menu'])}</p>{m_main}</div>
<div class="drawer-cta">{wa(L, S[c].HOME['wa'], 'menu', ui['wa_long'])}{call(L, 'menu-call')}</div>
</div></details>
</div><div class="stripe" aria-hidden="true"><i></i><i></i></div></header>'''


def footer(L):
    c = L['code']; m = S[c]; ui = m.UI
    svc = ''.join(f'<li><a href="{lp(L, s + "/")}">{E(SVC[c][s]["name"])}</a></li>' for s in SVC_SLUGS)
    brs = ''.join(f'<li><a href="{lp(L, b + "/")}">{E(BR[c][b]["name"])}</a></li>' for b in BR_SLUGS)
    site = ''.join(f'<li><a href="{lp(L, p)}">{E(t)}</a></li>' for p, t in [('', ui['home']), ('services/', ui['all_services']), ('brands/', ui['all_brands']), ('about/', ui['nav_about']), ('contact/', ui['nav_contact'])])
    return f'''<footer class="foot" data-ref="footer">
<div class="stripe" aria-hidden="true"><i></i><i></i></div>
<div class="wrap">
<div class="foot-top"><div>{wordmark('mark mark-lg')}<p>{E(ui['brand_sub'])}</p></div>
<div class="foot-cta">{wa(L, m.HOME['wa'], 'footer')}{call(L, 'footer-call')}</div></div>
<div class="foot-cols">
<div><h2>{E(ui['address_label'])}</h2><p>{E(FACTS['address_line'])}</p><p><a href="{maps_url()}" target="_blank" rel="noopener" data-cta="map" data-ref="footer-map">{E(ui['map'])}</a><br><a href="{FACTS['waze']}" target="_blank" rel="noopener" data-cta="map" data-ref="footer-waze">{E(ui['waze'])}</a></p>
<h2>{E(ui['hours_label'])}</h2><p>{E(m.CONTACT['hours'])}</p>
<h2>{E(ui['phone_label'])}</h2><p><a href="tel:{FACTS['phone_e164']}" data-cta="call" data-ref="footer-tel">{E(FACTS['phone_display'])}</a></p>
<p class="socials"><a href="{FACTS['facebook']}" target="_blank" rel="noopener" aria-label="Facebook">{ico('fb')}</a><a href="{FACTS['instagram']}" target="_blank" rel="noopener" aria-label="Instagram">{ico('ig')}</a></p></div>
<div><h2>{E(ui['footer_services'])}</h2><ul>{svc}</ul></div>
<div><h2>{E(ui['footer_brands'])}</h2><ul>{brs}</ul><h2>{E(ui['footer_site'])}</h2><ul>{site}<li>{I18N.privacy_link(u, L)}</li></ul></div>
</div>
<div class="foot-rev">{g_reviews(L, 'footer-reviews')}<a class="gwrite" href="{E(FACTS['google_write_review'])}" target="_blank" rel="noopener" data-cta="maps" data-ref="footer-write-review">{E(ui['review_write'])}</a></div>
<div class="legal"><span>&copy; {date.today().year} {E(FACTS['name'])} {E(FACTS['reg'])}</span><a href="https://autoseo.my/">{E(ui['footer_credit'])}</a></div>
</div></footer>
<div class="dock" data-ref="sticky-dock">{wa(L, m.HOME['wa'], 'sticky-dock', ui['wa_long'])}{call(L, 'sticky-dock-call')}</div>
<script src="{u('site.js')}?v={V['js']}" defer></script>
<script src="{u('p1-cta.js')}?v={V['cta']}" defer></script>
</body>
</html>
'''


# ---------------------------------------------------------------- blocks
def faq_html(L, items, h2=True):
    ui = S[L['code']].UI
    h = f'<h2>{E(ui["faq_h2"])}</h2>' if h2 else ''
    return h + '<div class="qa">' + ''.join(f'<details><summary><span>{E(f["q"])}</span>{ico("plus")}</summary><p>{E(f["a"])}</p></details>' for f in items) + '</div>'


def ticks(items):
    return '<ul class="okl">' + ''.join(f'<li>{ico("tick")}<span>{E(t)}</span></li>' for t in items) + '</ul>'


def crumbs(L, trail):
    parts = [f'<a href="{lp(L, p)}">{E(n)}</a>' for n, p in trail[:-1]] + [f'<span aria-current="page">{E(trail[-1][0])}</span>']
    return '<nav class="trail" aria-label="Breadcrumb">' + '<span class="ts" aria-hidden="true">/</span>'.join(parts) + '</nav>'


def bay_cards(L, slugs, kind='svc'):
    c = L['code']
    out = ''
    for s in slugs:
        x = SVC[c][s] if kind == 'svc' else BR[c][s]
        line = x['card'] if kind == 'svc' else x['lead']
        out += (f'<li><a class="bayc" href="{lp(L, s + "/")}"><span class="bayc-ph">{pic(x["photo"], x["photo_alt"], "(min-width: 1100px) 360px, (min-width: 700px) 45vw, 92vw")}</span>'
                f'<span class="bayc-tx"><b>{E(x["name"])}</b><span>{E(line)}</span></span>{ico("go", "ico bayc-go")}</a></li>')
    return f'<ul class="bays{" bays-br" if kind != "svc" else ""}">{out}</ul>'


def lane(L):
    pr = S[L['code']].PROCESS
    steps = ''.join(f'<li><span class="lane-n" aria-hidden="true">{i + 1}</span><h3>{E(s["t"])}</h3><p>{E(s["d"])}</p></li>' for i, s in enumerate(pr['steps']))
    return f'<section class="band lane-sec"><div class="wrap"><div class="band-head"><h2>{E(pr["h2"])}</h2><p>{E(pr["p"])}</p></div><ol class="lane">{steps}</ol></div></section>'


def reviews_block(L, ref='reviews'):
    m = S[L['code']]; ui = m.UI
    qs = ''.join(f'<figure class="gq"><blockquote><p>{E(r["text"])}</p></blockquote><figcaption>{E(ui["review_by"])} {E(r["who"])}</figcaption></figure>' for r in m.REVIEWS)
    return f'<section class="band"><div class="wrap"><div class="band-head"><h2>{E(m.HOME["reviews_h2"])}</h2></div><div class="gqs">{qs}</div>{g_reviews(L, ref)}</div></section>'


def cta_strip(L, wa_text, ref='cta-strip'):
    m = S[L['code']]
    return (f'<section class="ctab"><div class="wrap ctab-in"><div><h2>{E(m.HOME["cta_h2"])}</h2><p>{E(m.HOME["cta_p"])}</p></div>'
            f'{ctas(L, wa_text, ref)}</div></section>')


def visit(L, ref='visit'):
    c = L['code']; m = S[c]; ui = m.UI
    return (f'<div class="visit"><div class="visit-tx"><h2>{E(m.HOME["visit_h2"])}</h2>'
            f'<p class="vrow">{ico("pin")}<span>{E(FACTS["address_line"])}</span></p>'
            f'<p class="vrow">{ico("clock")}<span>{E(m.CONTACT["hours"])}</span></p>'
            f'<p class="vrow">{ico("phone")}<span><a href="tel:{FACTS["phone_e164"]}" data-cta="call" data-ref="{ref}-tel">{E(FACTS["phone_display"])}</a></span></p>'
            f'<p class="vlinks"><a class="tl" href="{maps_url()}" target="_blank" rel="noopener" data-cta="map" data-ref="{ref}-map">{E(ui["map"])}{ico("go")}</a>'
            f'<a class="tl" href="{FACTS["waze"]}" target="_blank" rel="noopener" data-cta="map" data-ref="{ref}-waze">{E(ui["waze"])}{ico("go")}</a></p></div>'
            f'<div class="map" data-map="{E(FACTS["map_embed"])}" data-title="{E(FACTS["short"])}"><a class="map-open" href="{maps_url()}" target="_blank" rel="noopener" data-cta="map" data-ref="{ref}-mapcard">{ico("pin")}<span>{E(ui["map"])}</span></a></div></div>')


def aside(L, wa_text, ref, related):
    c = L['code']; m = S[c]; ui = m.UI
    rel = ''.join(f'<li><a href="{lp(L, s + "/")}">{E(SVC[c][s]["name"])}{ico("go")}</a></li>' for s in related)
    return (f'<aside class="side"><div class="side-blue"><h2>{E(m.HOME["cta_h2"])}</h2><p>{E(m.HOME["cta_p"])}</p>{wa(L, wa_text, ref, ui["wa_book"])}{call(L, ref + "-call")}</div>'
            f'<div class="side-box"><h2>{E(ui["related"])}</h2><ul class="rel">{rel}</ul></div></aside>')


def phead(L, trail, h1, lead, photo=None, alt='', wa_text=None, ref='hero'):
    ph = f'<div class="ph-img">{pic(photo, alt, "(min-width: 900px) 50vw, 100vw", eager=True)}</div>' if photo else ''
    cta = ctas(L, wa_text, ref, hero=True) if wa_text else ''
    return (f'<section class="phead{" with-ph" if photo else ""}">{ph}<div class="wrap phead-in"><div class="phead-tx">{crumbs(L, trail)}'
            f'<h1>{E(h1)}</h1><p class="lead">{E(lead)}</p>{cta}</div></div></section>')


def areas_line(L):
    m = S[L['code']]
    return f'<div class="areas"><h2>{E(m.UI["areas_h2"])}</h2><ul class="tags">' + ''.join(f'<li>{E(a)}</li>' for a in m.AREAS) + '</ul></div>'


def reel(L, rid, items):
    ui = S[L['code']].UI
    cards = ''.join(f'<figure class="shot">{pic(g["photo"], g["cap"], "(min-width: 900px) 420px, 80vw")}<figcaption>{E(g["cap"])}</figcaption></figure>' for g in items)
    return (f'<div class="reel-wrap"><div class="reel" id="{rid}" role="region" aria-label="{E(ui["carousel_aria"])}" tabindex="0">{cards}</div>'
            f'<div class="reel-ctl" data-reel-ctl="{rid}"><button type="button" class="prev" aria-label="{E(ui["prev"])}">{ico("chev")}</button>'
            f'<div class="dots" aria-hidden="true"></div><button type="button" class="next" aria-label="{E(ui["next"])}">{ico("chev")}</button></div></div>')


# ---------------------------------------------------------------- pages
def page_home(L):
    c = L['code']; m = S[c]; h = m.HOME; ui = m.UI
    hero = f'''<section class="hero"><div class="hero-ph">{pic(HERO, h['hero_alt'], '(min-width: 900px) 58vw, 100vw', eager=True)}</div>
<div class="hero-panel"><div class="hero-tx"><h1>{E(h['h1'])}</h1><p class="lead">{E(h['lead'])}</p>{ctas(L, h['wa'], 'hero', hero=True)}</div></div></section>'''
    marks = ['Mercedes-Benz', 'BMW', 'Porsche', 'Lamborghini', 'Audi', 'Volkswagen', 'Range Rover', 'Bentley', 'Rolls-Royce']
    strip = f'<section class="badges" aria-label="{E(h["brands_label"])}"><div class="wrap"><ul>' + ''.join(f'<li>{E(x)}</li>' for x in marks) + '</ul></div></section>'
    intro = ''.join(f'<p>{E(p)}</p>' for p in h['intro_p'])
    about = f'''<section class="band"><div class="wrap split"><div><h2>{E(h['intro_h2'])}</h2>{intro}{ticks(h['intro_ticks'])}</div>
<div class="split-ph">{pic('ms-front', S[c].ABOUT['h1'], '(min-width: 900px) 40vw, 92vw')}</div></div></section>'''
    svcs = f'<section class="band alt" id="services"><div class="wrap"><div class="band-head"><h2>{E(h["svc_h2"])}</h2><p>{E(h["svc_p"])}</p></div>{bay_cards(L, SVC_SLUGS)}</div></section>'
    brands = f'<section class="band"><div class="wrap"><div class="band-head"><h2>{E(h["brands_h2"])}</h2><p>{E(h["brands_p"])}</p></div>{bay_cards(L, BR_SLUGS, "br")}</div></section>'
    gal = f'<section class="band dark"><div class="wrap"><div class="band-head"><h2>{E(h["gallery_h2"])}</h2><p>{E(h["gallery_p"])}</p></div>{reel(L, "reel-shop", h["gallery"])}</div></section>'
    sg = f'''<section class="band"><div class="wrap split rev"><div class="split-ph">{pic('ms-cayenne-bay', BR[c]['porsche-workshop-johor-bahru']['photo_alt'], '(min-width: 900px) 40vw, 92vw')}</div>
<div><h2>{E(h['sg_h2'])}</h2><p>{E(h['sg_p'])}</p>{wa(L, BR[c]['porsche-workshop-johor-bahru']['wa'], 'sg', ui['wa_book'])}</div></div></section>'''
    loc = f'<section class="band alt"><div class="wrap">{areas_line(L)}{visit(L)}</div></section>'
    faq = f'<section class="band"><div class="wrap narrow">{faq_html(L, h["faqs"])}</div></section>'
    graph = [business_node(L), {'@type': 'WebSite', 'name': FACTS['short'], 'url': absu(I18N.page_path(L, '')), 'inLanguage': L['hreflang']}, faq_node(h['faqs'])]
    body = f'''{header(L, '')}
<main id="main">{hero}{strip}{about}{svcs}{lane(L)}{brands}{gal}{sg}{reviews_block(L)}{loc}{faq}{cta_strip(L, h['wa'])}</main>
{footer(L)}'''
    return head(L, '', h['title'], h['desc'], graph, preload=HERO) + body


def page_service(L, slug):
    c = L['code']; m = S[c]; ui = m.UI; sv = SVC[c][slug]; path = slug + '/'
    trail = [(ui['home'], ''), (ui['nav_services'], 'services/'), (sv['name'], path)]
    secs = ''.join(f'<h2>{E(x["h2"])}</h2><p>{E(x["p"])}</p>' for x in sv['sections'])
    graph = [business_node(L), service_node(L, sv['name'], path, sv['desc']), crumbs_node(L, trail), faq_node(sv['faqs'])]
    body = f'''{header(L, path)}
<main id="main">{phead(L, trail, sv['h1'], sv['lead'], sv['photo'], sv['photo_alt'], sv['wa'])}
<div class="page"><div class="wrap cols"><article class="prose">
<p class="intro">{E(sv['intro'])}</p><p class="phnote"><b>{E(ui['photo_note'])}:</b> {E(sv['job'])}</p>{secs}
<div class="okbox"><h2>{E(sv['checklist_h2'])}</h2>{ticks(sv['checklist'])}</div>
<div class="midcta"><p>{E(m.HOME['cta_p'])}</p>{ctas(L, sv['wa'], 'mid')}</div>
{faq_html(L, sv['faqs'])}
</article>{aside(L, sv['wa'], 'aside', sv['related'])}</div></div>
{lane(L)}</main>
{footer(L)}'''
    return head(L, path, sv['title'], sv['desc'], graph, preload=sv['photo']) + body


def page_brand(L, slug):
    c = L['code']; m = S[c]; ui = m.UI; b = BR[c][slug]; path = slug + '/'
    trail = [(ui['home'], ''), (ui['nav_brands'], 'brands/'), (b['name'], path)]
    secs = ''.join(f'<h2>{E(x["h2"])}</h2><p>{E(x["p"])}</p>' for x in b['sections'])
    graph = [business_node(L), service_node(L, b['h1'], path, b['desc']), crumbs_node(L, trail), faq_node(b['faqs'])]
    svc_links = ''.join(f'<li><a href="{lp(L, s + "/")}">{E(SVC[c][s]["name"])}{ico("go")}</a></li>' for s in SVC_SLUGS)
    body = f'''{header(L, path)}
<main id="main">{phead(L, trail, b['h1'], b['lead'], b['photo'], b['photo_alt'], b['wa'])}
<div class="page"><div class="wrap cols"><article class="prose">
<p class="intro">{E(b['intro'])}</p><p class="phnote"><b>{E(ui['photo_note'])}:</b> {E(b['job'])}</p>{secs}<p class="models">{E(b['models'])}</p>
<div class="midcta"><p>{E(m.HOME['cta_p'])}</p>{ctas(L, b['wa'], 'mid')}</div>
{faq_html(L, b['faqs'])}
<h2>{E(ui['nav_services'])}</h2><ul class="rel wide">{svc_links}</ul>
</article>{aside(L, b['wa'], 'aside', b['related'])}</div></div>
</main>
{footer(L)}'''
    return head(L, path, b['title'], b['desc'], graph, preload=b['photo']) + body


def page_services_hub(L):
    c = L['code']; m = S[c]; ui = m.UI; hb = m.SERVICES_HUB; path = 'services/'
    trail = [(ui['home'], ''), (ui['nav_services'], path)]
    graph = [business_node(L), crumbs_node(L, trail), {'@type': 'ItemList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'url': absu(I18N.page_path(L, s + '/')), 'name': SVC[c][s]['name']} for i, s in enumerate(SVC_SLUGS)]}]
    intro = ''.join(f'<p>{E(p)}</p>' for p in hb['intro'])
    body = f'''{header(L, path)}
<main id="main">{phead(L, trail, hb['h1'], hb['lead'], 'ms-workshop', m.HOME['hero_alt'], m.HOME['wa'])}
<div class="page"><div class="wrap"><div class="narrow intro-block">{intro}</div>{bay_cards(L, SVC_SLUGS)}
<div class="notsure"><h2>{E(hb['not_sure_h2'])}</h2><p>{E(hb['not_sure_p'])}</p>{wa(L, m.HOME['wa'], 'hub-notsure', ui['wa_long'])}</div></div></div>
{lane(L)}{cta_strip(L, m.HOME['wa'])}</main>
{footer(L)}'''
    return head(L, path, hb['title'], hb['desc'], graph, preload='ms-workshop') + body


def page_brands_hub(L):
    c = L['code']; m = S[c]; ui = m.UI; hb = m.BRANDS_HUB; path = 'brands/'
    trail = [(ui['home'], ''), (ui['nav_brands'], path)]
    graph = [business_node(L), crumbs_node(L, trail), {'@type': 'ItemList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'url': absu(I18N.page_path(L, b + '/')), 'name': BR[c][b]['name']} for i, b in enumerate(BR_SLUGS)]}]
    intro = ''.join(f'<p>{E(p)}</p>' for p in hb['intro'])
    others = ''.join(f'<li>{E(o)}</li>' for o in hb['others'])
    models = ''.join(f'<li><b>{E(BR[c][b]["name"])}</b><p>{E(BR[c][b]["intro"])}</p><span>{E(BR[c][b]["models"])}</span></li>' for b in BR_SLUGS)
    body = f'''{header(L, path)}
<main id="main">{phead(L, trail, hb['h1'], hb['lead'], 'ms-front', m.ABOUT['h1'], m.HOME['wa'])}
<div class="page"><div class="wrap"><div class="narrow intro-block">{intro}</div>{bay_cards(L, BR_SLUGS, 'br')}
<ul class="modl">{models}</ul>
<h2 class="mt">{E(hb['others_h2'])}</h2><ul class="tags big">{others}</ul></div></div>
{cta_strip(L, m.HOME['wa'])}</main>
{footer(L)}'''
    return head(L, path, hb['title'], hb['desc'], graph, preload='ms-front') + body


def page_about(L):
    c = L['code']; m = S[c]; ui = m.UI; a = m.ABOUT; path = 'about/'
    trail = [(ui['home'], ''), (ui['nav_about'], path)]
    paras = ''.join(f'<p>{E(p)}</p>' for p in a['paras'])
    facts = ''.join(f'<dt>{E(k)}</dt><dd>{E(v)}</dd>' for k, v in a['facts'])
    graph = [business_node(L), crumbs_node(L, trail), webpage_node(L, path, a['h1'], 'AboutPage')]
    body = f'''{header(L, path)}
<main id="main">{phead(L, trail, a['h1'], a['lead'], 'ms-front', a['h1'], m.HOME['wa'])}
<div class="page"><div class="wrap cols"><article class="prose">{paras}
<figure class="inph">{pic('ms-reception', m.HOME['gallery'][6]['cap'], '(min-width: 900px) 420px, 92vw')}<figcaption>{E(m.HOME['gallery'][6]['cap'])}</figcaption></figure>
<h2>{E(a['facts_h2'])}</h2><dl class="facts">{facts}</dl>
<h2>{E(a['follow_h2'])}</h2><p>{E(a['follow_p'])}</p><p class="socials big"><a href="{FACTS['facebook']}" target="_blank" rel="noopener">{ico('fb')}<span>Modern Speed Auto Garage</span></a><a href="{FACTS['instagram']}" target="_blank" rel="noopener">{ico('ig')}<span>@modernspeed_auto_garage</span></a></p></article>
{aside(L, m.HOME['wa'], 'aside', SVC_SLUGS[:4])}</div></div>
{reviews_block(L, 'about-reviews')}<section class="band dark"><div class="wrap"><div class="band-head"><h2>{E(m.HOME['gallery_h2'])}</h2></div>{reel(L, 'reel-about', m.HOME['gallery'][:6])}</div></section>
{lane(L)}</main>
{footer(L)}'''
    return head(L, path, a['title'], a['desc'], graph, preload='ms-front') + body


def page_contact(L):
    c = L['code']; m = S[c]; ui = m.UI; ct = m.CONTACT; path = 'contact/'
    trail = [(ui['home'], ''), (ui['nav_contact'], path)]
    graph = [business_node(L), crumbs_node(L, trail), webpage_node(L, path, ct['h1'], 'ContactPage')]
    body = f'''{header(L, path)}
<main id="main">{phead(L, trail, ct['h1'], ct['lead'], wa_text=m.HOME['wa'])}
<div class="page"><div class="wrap cols"><div class="prose">
<div class="callbox"><p class="bignum"><a href="tel:{FACTS['phone_e164']}" data-cta="call" data-ref="contact-num">{E(FACTS['phone_display'])}</a></p>
<p>{E(ct['hours'])}</p>{ctas(L, m.HOME['wa'], 'contact-wa')}</div>
<h2>{E(ct['tips_h2'])}</h2>{ticks(ct['tips'])}
<h2>{E(ct['how_h2'])}</h2><p>{E(ct['how_p'])}</p>
<figure class="inph">{pic('ms-building', m.ABOUT['h1'], '(min-width: 900px) 360px, 92vw')}</figure>
{areas_line(L)}</div>
{aside(L, m.HOME['wa'], 'aside', SVC_SLUGS[:3])}</div>
<div class="wrap">{visit(L, 'contact-visit')}</div></div>
</main>
{footer(L)}'''
    return head(L, path, ct['title'], ct['desc'], graph) + body


UPDATED = {'en': '11 December 2026', 'ms': '11 Disember 2026', 'zh': '2026年12月11日'}


def page_privacy(L):
    c = L['code']; m = S[c]; path = I18N.PRIVACY_PATH
    facts = {'name': FACTS['name'], 'address': FACTS['address_line'], 'wa_display': FACTS['phone_display'], 'wa_link': f'https://wa.me/{FACTS["whatsapp"]}',
             'tel_display': FACTS['phone_display'], 'tel_link': f'tel:{FACTS["phone_e164"]}', 'email': '', 'extras': ['maps'], 'updated': UPDATED[c]}
    body = f'''{header(L, path)}
<main id="main"><div class="page"><div class="wrap narrow"><article class="prose privacy">{PV.render_main(c, 'my', facts)}</article></div></div></main>
{footer(L)}'''
    return head(L, path, m.PRIVACY['title'], m.PRIVACY['desc'], [business_node(L)]) + body


def page_404():
    L = I18N.DEFAULT; m = S['en']; n = m.NOT_FOUND
    body = f'''{header(L, '')}
<main id="main"><section class="phead"><div class="wrap phead-in"><div class="phead-tx"><h1>{E(n['h1'])}</h1><p class="lead">{E(n['p'])}</p>{ctas(L, m.HOME['wa'], 'hero', hero=True)}</div></div></section>
<div class="page"><div class="wrap">{bay_cards(L, SVC_SLUGS)}</div></div></main>
{footer(L)}'''
    return head(L, '', n['title'], n['p'], [business_node(L)], share=False) + body


def page_review():
    """Google Review Helper (always noindex, not in sitemap, no tracker)."""
    r = S['en'].REVIEW
    tips = ''.join(f'<li>{E(t)}</li>' for t in r['tips'])
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(r['title'])}</title><meta name="robots" content="noindex, nofollow"><link rel="stylesheet" href="{u('site.css')}?v={V['css']}"></head>
<body class="rvpage"><main class="rv"><div class="rv-card">{wordmark('mark mark-lg')}<h1>{E(r['h1'])}</h1><p>{E(r['p'])}</p>
<a class="btn btn-wa" href="{E(FACTS['google_write_review'])}" rel="noopener">{E(r['btn'])}</a><h2>{E(r['tips_h2'])}</h2><ul>{tips}</ul><p><a href="{u(I18N.PRIVACY_PATH)}">Privacy</a></p></div></main></body></html>
'''


# ---------------------------------------------------------------- gates
def check_keys():
    bad = []
    en = S['en']
    names = ['UI', 'PROCESS', 'AREAS', 'REVIEWS', 'HOME', 'SERVICES', 'SERVICES_HUB', 'BRANDS', 'BRANDS_HUB', 'ABOUT', 'CONTACT', 'PRIVACY', 'NOT_FOUND', 'SCHEMA', 'LLMS', 'REVIEW']
    for c, m in S.items():
        for n in names:
            if not hasattr(m, n):
                bad.append(f'{c}: missing {n}'); continue
            ev, mv = getattr(en, n), getattr(m, n)
            if isinstance(ev, dict) and set(ev) - set(mv):
                bad.append(f'{c}: {n} missing {sorted(set(ev) - set(mv))}')
            if isinstance(ev, list) and len(ev) != len(mv):
                bad.append(f'{c}: {n} length differs')
        if [s['slug'] for s in m.SERVICES] != SVC_SLUGS:
            bad.append(f'{c}: service slugs differ')
        if [b['slug'] for b in m.BRANDS] != BR_SLUGS:
            bad.append(f'{c}: brand slugs differ')
        for a, b in zip(en.SERVICES + en.BRANDS, m.SERVICES + m.BRANDS):
            if set(a) - set(b):
                bad.append(f'{c}: {a["slug"]} missing {sorted(set(a) - set(b))}')
            if a['photo'] != b['photo'] or a.get('related') != b.get('related'):
                bad.append(f'{c}: {a["slug"]} photo/related changed')
        if [g['photo'] for g in m.HOME['gallery']] != [g['photo'] for g in en.HOME['gallery']]:
            bad.append(f'{c}: gallery photos differ')
    if bad:
        raise SystemExit('KEY CHECK FAILED:\n' + '\n'.join(bad))


def og_image():
    """Share image: crop of the business's own photo of the shopfront (1200x630 JPG)."""
    im = Image.open(os.path.join(HERE, '..', 'resources', 'photos', 'ms-front.jpg')).convert('RGB')
    w, h = im.size
    ch = round(w * 630 / 1200)
    top = round(h * 0.30)
    im.crop((0, top, w, top + ch)).resize((1200, 630), Image.LANCZOS).save(os.path.join(HERE, 'images', 'og.jpg'), 'JPEG', quality=84, optimize=True, progressive=True)


def main():
    prep_photos()
    check_keys()
    og_image()
    if os.path.isdir(DIST):
        shutil.rmtree(DIST)
    os.makedirs(DIST)
    for d in ('fonts', 'img', 'images'):
        shutil.copytree(os.path.join(HERE, d), os.path.join(DIST, d))
    shutil.copy(os.path.join(HERE, 'site.css'), DIST)
    shutil.copy(os.path.join(HERE, 'site.js'), DIST)
    cta = open('/mnt/project-files/templates/new-site-starter/p1-cta.js').read().replace("var SITE='SLUG'", "var SITE='modern-speed'")
    cta = re.sub(r'^/\*.*?\*/\s*', '/* tap counter */\n', cta, count=1, flags=re.S)  # white label
    assert "var SITE='modern-speed'" in cta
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
            elif p == 'brands/':
                h = page_brands_hub(L)
            elif p.rstrip('/') in SVC_SLUGS:
                h = page_service(L, p.rstrip('/'))
            elif p.rstrip('/') in BR_SLUGS:
                h = page_brand(L, p.rstrip('/'))
            elif p == 'about/':
                h = page_about(L)
            elif p == 'contact/':
                h = page_contact(L)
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
    open(os.path.join(DIST, 'sitemap.xml'), 'w').write(golive.sitemap_xml(CFG, PAGES, TODAY))
    open(os.path.join(DIST, 'robots.txt'), 'w').write(golive.robots_txt(CFG))
    llms = golive.llms_header(CFG, FACTS['name'] + ', Johor Bahru, Johor', S['en'].LLMS['summary'])
    for L in LANGS:
        llms += f"\n## {L['name']}\n"
        for p in PAGES:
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
