#!/usr/bin/env python3
"""ZATS (ZENITH Advanced Technical Solutions, Kuching) AutoSEO preview build, 30 Nov 2026.

Template-first: one head, header, footer, CTA helper and schema helper render every page in every language.
Copy: strings_en.py + cases_en.py + areas_en.py written once in English; *_ms.py / *_zh.py are cheap translations
with the same keys (Rule 6). Facts: facts.json only. Go-live: site.json via autoseo-template/golive (one switch, OFF).
Run: python3 build.py   -> ../dist/
"""
import hashlib, html, importlib, json, os, re, shutil, sys, urllib.parse
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
TPL = '/mnt/project-files/autoseo-template'
sys.path[:0] = [HERE, TPL, TPL + '/golive', TPL + '/privacy', TPL + '/area']
import autoseo_i18n as I18N  # noqa: E402
import golive  # noqa: E402
import privacy_page as PV  # noqa: E402
from PIL import Image  # noqa: E402

DIST = os.environ.get('ZATS_DIST') or os.path.join(HERE, '..', 'dist')
FACTS = json.load(open(os.path.join(HERE, 'facts.json')))
CFG = golive.load(os.path.join(HERE, 'site.json'))
P, BASE = golive.build_base(os.path.join(HERE, 'site.json'))
LANGS = I18N.build_langs(True)   # Malaysian address: EN + BM + 中文 (Rule 6)
TODAY = date.today().isoformat()
E = html.escape


def mod(name, c):
    return importlib.import_module(f'{name}_{c}')


S = {L['code']: mod('strings', L['code']) for L in LANGS}
CASES = {L['code']: mod('cases', L['code']).CASES for L in LANGS}
AREAS = {L['code']: mod('areas', L['code']).AREAS for L in LANGS}
SVC = {c: {s['slug']: s for s in m.SERVICES} for c, m in S.items()}
CASE = {c: {x['slug']: x for x in v} for c, v in CASES.items()}
CORE = FACTS['services']
SUBS = FACTS['sub_services']
ALL_SVC = CORE + SUBS
ICON = {'ecu-repair-kuching': 'ecu', 'car-wiring-repair-kuching': 'wire', 'custom-car-parts-kuching': 'board', 'automotive-tools-kuching': 'tool',
        'abs-module-repair-kuching': 'ecu', 'ecu-board-chip-repair-kuching': 'board', 'autel-tpms-tools-kuching': 'tool'}
AREA_PHOTOS = ['0397', '0433', '0403', '0414', '0444', '0381', '0395', '0457', '0442', '0416', '0413', '0436']
MP4 = {'zenith-station-1': 'zenith-station-1-v2', 'zenith-station-2': 'zenith-station-2', 'axia-abs-c0273': 'axia-abs-c0273-v2'}  # v2 = re-encoded under 1 MB (Bridge limit)
VIDEOS = {'zenith-station-1': (540, 960), 'zenith-station-2': (540, 960), 'axia-abs-c0273': (640, 360)}

PAGES = ([''] + ['services/'] + [s + '/' for s in ALL_SVC] + ['portfolio/'] + ['portfolio/' + x['slug'] + '/' for x in CASES['en']]
         + ['areas/'] + ['areas/' + a['slug'] + '/' for a in AREAS['en']] + ['about/', 'contact/', 'articles/', I18N.PRIVACY_PATH])


def u(p=''):
    return P + '/' + p


def lp(L, p=''):
    return u(I18N.page_path(L, p))


def absu(p=''):
    return CFG.canon(p)


def vhash(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()[:8]


V = {}
DIMS = {}


def dims(pid, w):
    k = (pid, w)
    if k not in DIMS:
        DIMS[k] = Image.open(os.path.join(HERE, 'img/p', f'{pid}-{w}.webp')).size
    return DIMS[k]


def pic(pid, alt, sizes='(min-width: 900px) 480px, 90vw', eager=False, cls=''):
    w1, h1 = dims(pid, 480)
    w2, _ = dims(pid, 960)
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ''
    return (f'<img{c} src="{u(f"img/p/{pid}-480.webp")}" srcset="{u(f"img/p/{pid}-480.webp")} {w1}w, {u(f"img/p/{pid}-960.webp")} {w2}w" '
            f'sizes="{sizes}" width="{w1}" height="{h1}" alt="{E(alt)}" {load}>')


LOGO_PATHS = re.sub(r'^.*?<title>ZATS</title>\s*|</svg>\s*$', '', re.sub(r'\s*<metadata>.*?</metadata>', '', open(os.path.join(HERE, 'img/mono.svg')).read(), flags=re.S), flags=re.S)  # drop any embedded metadata block
LOGO_VB = '20 30 880 440'

SPRITE = '''<svg class="sprite" aria-hidden="true" focusable="false"><defs>
<symbol id="i-logo" viewBox="''' + LOGO_VB + '''" fill="#1AA6B3">''' + LOGO_PATHS + '''</symbol>
<symbol id="i-ecu" viewBox="0 0 24 24"><rect x="6" y="6" width="12" height="12" rx="2"/><rect x="9.5" y="9.5" width="5" height="5" rx=".8"/><path d="M9 2.5V6M12 2.5V6M15 2.5V6M9 18v3.5M12 18v3.5M15 18v3.5M2.5 9H6M2.5 12H6M2.5 15H6M18 9h3.5M18 12h3.5M18 15h3.5"/></symbol>
<symbol id="i-wire" viewBox="0 0 24 24"><path d="M3 6c5 0 5 6 9 6s4-6 9-6M3 12c5 0 5 6 9 6s4-6 9-6"/><circle cx="3" cy="6" r="1.2"/><circle cx="21" cy="12" r="1.2"/></symbol>
<symbol id="i-board" viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="16" rx="2.5"/><path d="M7 8h4v4H7zM15 8v8M11 16h4M7 16h1"/><circle cx="15" cy="8" r="1"/></symbol>
<symbol id="i-tool" viewBox="0 0 24 24"><rect x="6" y="3" width="12" height="18" rx="2.5"/><rect x="8.5" y="5.5" width="7" height="6" rx="1"/><path d="M10 15h4M12 13.5v3"/></symbol>
<symbol id="i-wa" viewBox="0 0 24 24"><path d="M12 3.2a8.8 8.8 0 0 0-7.6 13.2L3.3 20.7l4.4-1.1A8.8 8.8 0 1 0 12 3.2z"/><path d="M9 8.3c.3-.6.6-.6.9-.6h.5c.2 0 .4 0 .6.5l.7 1.7c.1.2.1.4 0 .6l-.5.7c-.1.2-.2.3 0 .6.4.8 1.6 2 2.6 2.4.3.1.4.1.6-.1l.7-.8c.2-.2.4-.2.6-.1l1.6.8c.3.1.4.2.4.4 0 .5-.3 1.4-1.2 1.8-.7.3-1.6.4-3.6-.6-2.4-1.2-3.9-3.6-4.1-4-.2-.4-.8-1.4-.8-2.4 0-.8.2-1.3.4-1.6z"/></symbol>
<symbol id="i-phone" viewBox="0 0 24 24"><path d="M6.5 3.5h3l1.5 4-2 1.3a11 11 0 0 0 6.2 6.2l1.3-2 4 1.5v3a2 2 0 0 1-2.2 2A17 17 0 0 1 4.5 5.7a2 2 0 0 1 2-2.2z"/></symbol>
<symbol id="i-mail" viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3.5 6.5l8.5 6.5 8.5-6.5"/></symbol>
<symbol id="i-pin" viewBox="0 0 24 24"><path d="M12 21s-6.5-6.2-6.5-11.2a6.5 6.5 0 0 1 13 0C18.5 14.8 12 21 12 21z"/><circle cx="12" cy="9.8" r="2.3"/></symbol>
<symbol id="i-chev" viewBox="0 0 24 24"><path d="M9.5 6l6 6-6 6"/></symbol>
<symbol id="i-plus" viewBox="0 0 24 24"><path d="M12 5v14M5 12h14"/></symbol>
<symbol id="i-info" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 11v5.5M12 7.8h.01"/></symbol>
<symbol id="i-check" viewBox="0 0 24 24"><path d="M4.5 12.5l4.5 4.5 10.5-11"/></symbol>
<symbol id="i-menu" viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16"/></symbol>
<symbol id="i-play" viewBox="0 0 24 24"><path d="M7 4.5v15l12.5-7.5z"/></symbol>
</defs></svg>'''


def ico(name, cls='ico'):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{name}"/></svg>'


def logo(cls=''):
    return f'<svg class="{cls}" viewBox="{LOGO_VB}" role="img" aria-label="ZATS"><use href="#i-logo"/></svg>'


# ---------------------------------------------------------------- CTAs (tracked by p1-cta.js; data-ref per placement)
def wa(L, text, ref, label=None, cls='btn btn-wa', extra=''):
    ui = S[L['code']].UI
    href = f'https://wa.me/{FACTS["whatsapp"]}?text=' + urllib.parse.quote(text)
    return (f'<a class="{cls}" href="{href}" target="_blank" rel="noopener" data-cta="whatsapp" data-ref="{ref}" aria-label="{E(ui["wa_aria"])}"{extra}>'
            f'{ico("wa")}<span>{E(label or ui["wa"])}</span></a>')


def call(L, ref, cls='btn btn-call', label=None):
    ui = S[L['code']].UI
    return (f'<a class="{cls}" href="tel:{FACTS["phone_e164"]}" data-cta="call" data-ref="{ref}" aria-label="{E(ui["call_aria"])}">'
            f'{ico("phone")}<span>{E(label or ui["call"])}</span></a>')


def cta_row(L, text, ref, hero=False, label=None):
    h = ' data-hero-cta' if hero else ''
    return f'<div class="cta-row"{h}>{wa(L, text, ref, label)}{call(L, ref + "-call")}</div>'


def mid_cta(L, line, text, ref):
    return f'<div class="mid-cta"><p>{E(line)}</p>{cta_row(L, text, ref)}</div>'


# ---------------------------------------------------------------- schema
def business_node(L, area_names=None):
    c = L['code']; m = S[c]
    return {
        '@type': ['AutoRepair', 'Store'], '@id': golive.jsonld_id(CFG), 'name': FACTS['name'], 'alternateName': FACTS['short'],
        'description': m.SCHEMA['desc'], 'url': absu(I18N.page_path(L, '')), 'telephone': FACTS['phone_e164'], 'email': FACTS['email'],
        'image': CFG.og_image(), 'logo': absu('img/mono.svg'),
        'address': {'@type': 'PostalAddress', 'streetAddress': FACTS['street'], 'postalCode': FACTS['postcode'],
                    'addressLocality': FACTS['city'], 'addressRegion': FACTS['state'], 'addressCountry': FACTS['country']},
        'areaServed': [{'@type': 'Place', 'name': n} for n in (area_names or [a['area'] for a in AREAS['en']])],
        'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': m.SCHEMA['catalog'], 'itemListElement': [
            {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': SVC[c][s]['name'], 'url': absu(I18N.page_path(L, s + '/'))}} for s in ALL_SVC]},
    }   # geo, openingHours, priceRange, aggregateRating, review: omitted (not verified / never invented)


def faq_node(items):
    return {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': f['q'], 'acceptedAnswer': {'@type': 'Answer', 'text': f['a']}} for f in items]}


def crumbs_node(L, trail):
    return {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': absu(I18N.page_path(L, p))} for i, (n, p) in enumerate(trail)]}


def ld(graph):
    return '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False).replace('</', '<\\/') + '</script>'


# ---------------------------------------------------------------- shared head / header / footer
def head(L, path, title, desc, graph, preload_poster=None):
    tags = golive.head_tags(CFG, path, L['code'])
    pre = f'<link rel="preload" href="{u(preload_poster)}" as="image">\n' if preload_poster else ''
    return f'''<!doctype html>
<html lang="{L['hreflang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#18232B">
{tags}
<meta property="og:type" content="website">
<meta property="og:site_name" content="{E(FACTS['name'])} (ZATS)">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
{I18N.og_locale_tags(L)}
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{E(title)}">
<meta name="twitter:description" content="{E(desc)}">
<link rel="icon" href="{u('img/favicon.svg')}?v={V['fav']}" type="image/svg+xml">
<link rel="apple-touch-icon" href="{u('img/apple-touch-icon.png')}?v={V['touch']}">
<link rel="preload" href="{u('fonts/redhat-display.woff2')}" as="font" type="font/woff2" crossorigin>
{pre}<link rel="stylesheet" href="{u('site.css')}?v={V['css']}">
{ld(graph)}
</head>
<body>
<a class="skip" href="#main">{E(S[L['code']].UI['skip'])}</a>
{SPRITE}'''


def header(L, path):
    c = L['code']; ui = S[c].UI
    sw = I18N.switcher(u, path, L, ui['lang_aria'])
    nav = [('services/', ui['nav_services']), ('portfolio/', ui['nav_work']), ('areas/', ui['nav_areas']), ('about/', ui['nav_about']), ('contact/', ui['nav_contact'])]
    navh = ''.join(f'<a href="{lp(L, p)}">{E(t)}</a>' for p, t in nav)
    drop = ''.join(f'<a href="{lp(L, s + "/")}">{E(SVC[c][s]["name"])}</a>' for s in CORE) + '<span class="sep"></span>' + ''.join(f'<a href="{lp(L, p)}">{E(t)}</a>' for p, t in nav[1:])
    return f'''<header class="hd" data-ref="header"><div class="wrap">
<a class="brand" href="{lp(L, '')}">{logo()}<span class="bt"><b>ZENITH</b><small>{E(ui['brand_sub'])}</small></span></a>
<nav class="nav" aria-label="{E(ui['menu'])}">{navh}</nav>
{sw}
{wa(L, S[c].HOME['wa'], 'nav')}
<details class="menu"><summary aria-label="{E(ui['menu'])}">{ico('menu')}</summary><div class="drop">{drop}</div></details>
</div></header>'''


def footer(L):
    c = L['code']; m = S[c]; ui = m.UI
    svc = ''.join(f'<li><a href="{lp(L, s + "/")}">{E(SVC[c][s]["name"])}</a></li>' for s in ALL_SVC)
    site = ''.join(f'<li><a href="{lp(L, p)}">{E(t)}</a></li>' for p, t in [('', ui['home']), ('portfolio/', ui['nav_work']), ('areas/', ui['nav_areas']), ('about/', ui['nav_about']), ('contact/', ui['nav_contact']), ('articles/', ui['articles'])])
    maps = 'https://www.google.com/maps/search/?api=1&query=' + urllib.parse.quote(FACTS['maps_query'])
    return f'''<footer class="ft" data-ref="footer"><div class="wrap">
<div class="cols">
<div class="label"><div class="lb">{logo()}<b>ZENITH</b></div><dl>
<dt>{E(ui['address_label'])}</dt><dd>{E(FACTS['address_line'])}<br><a href="{maps}" target="_blank" rel="noopener" data-cta="map" data-ref="footer">{E(ui['map'])}</a></dd>
<dt>{E(ui['phone_label'])}</dt><dd><a href="tel:{FACTS['phone_e164']}" data-cta="call" data-ref="footer-call">{E(FACTS['phone_display'])}</a> · <a href="https://wa.me/{FACTS['whatsapp']}?text={urllib.parse.quote(m.HOME['wa'])}" target="_blank" rel="noopener" data-cta="whatsapp" data-ref="footer">WhatsApp</a></dd>
<dt>{E(ui['email_label'])}</dt><dd><a href="mailto:{FACTS['email']}" data-cta="email" data-ref="footer-email">{E(FACTS['email'])}</a></dd>
</dl></div>
<div><h2>{E(ui['footer_services'])}</h2><ul>{svc}</ul></div>
<div><h2>{E(ui['footer_site'])}</h2><ul>{site}<li>{I18N.privacy_link(u, L)}</li></ul></div>
</div>
<div class="credit"><span>© {date.today().year} {E(FACTS['name'])}</span><a href="https://autoseo.my/">{E(ui['footer_credit'])}</a></div>
</div></footer>
<div class="dock" data-ref="sticky-dock">{wa(L, m.HOME['wa'], 'sticky-dock', ui['wa_long'])}{call(L, 'sticky-dock-call')}</div>
<script src="{u('site.js')}?v={V['js']}" defer></script>
<script src="{u('p1-cta.js')}?v={V['cta']}" defer></script>
</body>
</html>
'''


# ---------------------------------------------------------------- blocks
def faq_html(items):
    return '<div class="faq">' + ''.join(f'<details><summary>{E(f["q"])}{ico("plus")}</summary><p>{E(f["a"])}</p></details>' for f in items) + '</div>'


def case_card(L, x, cls='card'):
    c = L['code']
    if x.get('photos'):
        img = pic(x['photos'][0]['id'], x['photos'][0]['alt'], '(min-width: 900px) 300px, 72vw')
    else:
        img = f'<img src="{u("media/" + x["video"] + "-poster.webp")}" width="{VIDEOS[x["video"]][0]}" height="{VIDEOS[x["video"]][1]}" alt="{E(x["name"])}" loading="lazy" decoding="async" class="vp">'
    vb = f'<span class="vbadge">{ico("play")}</span>' if x.get('video') else ''
    tag = E(', '.join(x.get('tags', [])[:2]))
    return f'<a class="{cls}" href="{lp(L, "portfolio/" + x["slug"] + "/")}">{img}{vb}<span class="cap"><b>{E(x["name"])}</b><span>{tag}</span></span></a>'


def photo_card(L, pid, cls='card pcard'):
    ph = S[L['code']].PHOTOS[pid]
    return f'<figure class="{cls}" style="margin:0">{pic(pid, ph["alt"], "(min-width: 900px) 260px, 66vw")}<figcaption class="cap"><span>{E(ph["cap"])}</span></figcaption></figure>'


def rail(L, rid, items_html, dark=False, speed='0.035'):
    ui = S[L['code']].UI
    return (f'<div class="rail-wrap"><div class="glide" id="{rid}" data-speed="{speed}" role="region" aria-label="{E(ui["carousel_aria"])}" tabindex="0">{items_html}</div>'
            f'<div class="rail-ctl" data-rail-ctl="{rid}"><button type="button" class="prev" aria-label="{E(ui["prev"])}">{ico("chev")}</button>'
            f'<button type="button" class="next" aria-label="{E(ui["next"])}">{ico("chev")}</button></div></div>')


def video_tile(L, name, cap, wide=False):
    ui = S[L['code']].UI
    w, h = VIDEOS[name]
    poster = u(f'media/{name}-poster.webp')
    return (f'<figure class="vtile{" wide" if wide else ""}" style="margin:0"><div class="vbox"><img src="{poster}" width="{w}" height="{h}" alt="{E(cap)}" loading="lazy" decoding="async">'
            f'<button type="button" class="vplay" data-video="{u("media/" + MP4[name] + ".mp4")}" data-poster="{poster}" aria-label="{E(ui["video_play"])}: {E(cap)}"><span>{ico("play")}</span></button>'
            f'<span class="vlabel">{logo()}ZATS</span></div><figcaption>{E(cap)}</figcaption></figure>')


def ticks(items, cls='ticks'):
    return f'<ul class="{cls}">' + ''.join(f'<li>{ico("check")}<span>{E(t)}</span></li>' for t in items) + '</ul>'


def links_list(L, pairs):
    return '<ul class="links">' + ''.join(f'<li><a href="{lp(L, p)}"><span>{E(t)}</span>{ico("chev")}</a></li>' for p, t in pairs) + '</ul>'


def side(L, wa_text, ref, related_pairs, title):
    m = S[L['code']]
    return (f'<aside class="side"><div class="side-box"><h2>{E(m.HOME["cta_h2"])}</h2><p>{E(m.HOME["cta_p"])}</p>{wa(L, wa_text, ref)}<div style="height:8px"></div>{call(L, ref + "-call")}</div>'
            f'<div class="side-box"><h2>{E(title)}</h2>{links_list(L, related_pairs)}</div></aside>')


def crumbs(L, trail):
    parts = [f'<a href="{lp(L, p)}">{E(n)}</a>' for n, p in trail[:-1]] + [f'<span>{E(trail[-1][0])}</span>']
    return '<nav class="crumbs" aria-label="Breadcrumb">' + ' / '.join(parts) + '</nav>'


def cta_band(L, wa_text, ref='cta-band'):
    m = S[L['code']]
    return f'<section class="cta-band"><div class="wrap"><h2>{E(m.HOME["cta_h2"])}</h2><p>{E(m.HOME["cta_p"])}</p>{cta_row(L, wa_text, ref)}</div></section>'


CIRCUIT = '''<svg class="circuit" viewBox="0 0 400 800" preserveAspectRatio="none" aria-hidden="true">
<path d="M-10 120H120l40 40v120l30 30H410"/><path d="M-10 520H80l30-30V380l40-40h260"/><path d="M260 -10v90l-30 30v160"/><path d="M330 810V640l-40-40H170"/>
<circle cx="120" cy="120" r="4"/><circle cx="190" cy="310" r="4"/><circle cx="150" cy="340" r="4"/><circle cx="230" cy="270" r="4"/><circle cx="170" cy="600" r="4"/>
<path class="pulse" d="M-10 120H120l40 40v120l30 30H410"/><path class="pulse" style="animation-delay:-2.2s" d="M-10 520H80l30-30V380l40-40h260"/></svg>'''


# ---------------------------------------------------------------- pages
def page_home(L):
    c = L['code']; m = S[c]; h = m.HOME; ui = m.UI
    leads = f'<li class="lt">{E(h["leads_label"])}</li>' + ''.join(f'<li><b>{E(x["code"])}</b><span>{E(x["label"])}</span></li>' for x in h['leads'])
    poster = 'media/zenith-station-1-poster.webp'
    hero = f'''<section class="hero">{CIRCUIT}<div class="wrap hero-grid">
<div><h1>{E(h['h1'])}</h1><p class="lead">{E(h['lead'])}</p>{cta_row(L, h['wa'], 'hero', hero=True)}</div>
<div class="stage"><div class="vcard"><video data-loop muted loop playsinline preload="none" poster="{u(poster)}" aria-label="{E(h['hero_vid_alt'])}" width="540" height="960"><source src="{u('media/' + MP4['zenith-station-1'] + '.mp4')}" type="video/mp4"></video><span class="vlabel">{logo()}ZATS</span></div>
<ul class="leads" aria-label="{E(h['leads_label'])}">{leads}</ul></div>
</div></section>'''
    pads, panels = '', ''
    for i, s in enumerate(CORE):
        pd = h['pads'][s]
        pads += f'<li><button type="button" class="pad" role="tab" id="pad-{i}" aria-controls="bp-{i}" aria-selected="false">{ico(ICON[s])}{E(pd["label"])}</button></li>'
        panels += (f'<div class="bpanel" role="tabpanel" id="bp-{i}" aria-labelledby="pad-{i}"><div class="ph">{pic(pd["photo"], m.PHOTOS[pd["photo"]]["alt"], "(min-width: 900px) 320px, 90vw")}</div>'
                   f'<div><h3>{E(SVC[c][s]["name"])}</h3><p>{E(pd["line"])}</p>{ticks(pd["bullets"])}<a class="textlink" href="{lp(L, s + "/")}">{E(ui["read_more"])}{ico("chev")}</a></div></div>')
    board = f'''<section class="board dark" id="services"><div class="wrap">
<div class="sec-head"><h2>{E(h['board_h2'])}</h2><p>{E(h['board_p'])}</p></div>
<div class="board-grid" data-board><div><div class="pcb"><ul class="pads" role="tablist">{pads}</ul></div><p class="board-hint">{E(ui['board_hint'])}</p></div><div class="panels">{panels}</div></div>
<div class="after-board"><p>{E(h['after_board'])}</p>{wa(L, h['wa'], 'after-services', ui['wa_quote'])}</div>
</div></section>'''
    cards = ''.join(case_card(L, x) for x in CASES[c][1:10] + CASES[c][:1])
    proof = f'''<section class="band band-sheet" id="work"><div class="wrap"><div class="sec-head"><h2>{E(h['proof_h2'])}</h2><p>{E(h['proof_p'])}</p></div>
{rail(L, 'rail-work', cards)}<p class="center-cta"><a class="textlink" href="{lp(L, 'portfolio/')}">{E(ui['all_cases'])}{ico('chev')}</a></p></div></section>'''
    steps = ''.join(f'<li><span class="node">{i + 1}</span><div><h3>{E(x["h"])}</h3><p>{E(x["p"])}</p><div class="tp">{pic(x["photo"], m.PHOTOS[x["photo"]]["alt"], "(min-width: 900px) 260px, 80vw")}</div></div></li>' for i, x in enumerate(m.PROCESS))
    process = f'''<section class="band band-paper trace-top" id="how"><div class="wrap"><div class="sec-head"><h2>{E(ui['process_title'])}</h2><p>{E(h['process_p'])}</p></div><ol class="trace">{steps}</ol>
<div class="center-cta" style="max-width:520px">{cta_row(L, h['wa'], 'after-process')}</div></div></section>'''
    reel = ''.join(video_tile(L, n, h['reel_caps'][n], wide=(n == 'axia-abs-c0273')) for n in ('zenith-station-1', 'zenith-station-2', 'axia-abs-c0273'))
    reel_s = f'''<section class="band dark" id="videos"><div class="wrap"><div class="sec-head"><h2>{E(h['reel_h2'])}</h2><p>{E(h['reel_p'])}</p></div><div class="reel" role="region" aria-label="{E(ui['reel_aria'])}" tabindex="0">{reel}</div></div></section>'''
    why = ''.join(f'<div><h3>{E(x["h"])}</h3><p>{E(x["p"])}</p></div>' for x in h['why'])
    why_s = f'''<section class="band band-sheet"><div class="wrap"><div class="sec-head"><h2>{E(h['why_h2'])}</h2></div><div class="spec">{why}</div></div></section>'''
    alist = ''.join(f'<li><a href="{lp(L, "areas/" + a["slug"] + "/")}">{E(a["area"])}<span>≈ {a["distance_km"]} km</span></a></li>' for a in AREAS[c])
    areas = f'''<section class="band band-paper trace-top" id="areas"><div class="wrap"><div class="sec-head"><h2>{E(h['areas_h2'])}</h2><p>{E(h['areas_p'])}</p></div><ul class="area-list">{alist}</ul></div></section>'''
    faq = f'''<section class="band band-sheet" id="faq"><div class="wrap"><div class="sec-head"><h2>{E(ui['faq_title'])}</h2></div>{faq_html(h['faq'])}</div></section>'''
    graph = [business_node(L), {'@type': 'WebSite', '@id': absu('') + '#site', 'name': FACTS['name'], 'url': absu(I18N.page_path(L, '')), 'inLanguage': L['hreflang']},
             {'@type': 'VideoObject', 'name': h['reel_caps']['zenith-station-1'], 'description': h['hero_vid_alt'], 'thumbnailUrl': absu('media/zenith-station-1-poster.webp'),
              'contentUrl': absu('media/' + MP4['zenith-station-1'] + '.mp4'), 'uploadDate': '2026-11-30T09:00:00+08:00', 'duration': 'PT10S'}, faq_node(h['faq'])]
    body = f'''{header(L, '')}
<main id="main">{hero}{board}{proof}{process}{reel_s}{why_s}{areas}{faq}{cta_band(L, h['wa'])}</main>
{footer(L)}'''
    return head(L, '', h['title'], h['desc'], graph, preload_poster=poster) + body


def page_service(L, slug):
    c = L['code']; m = S[c]; s = SVC[c][slug]; ui = m.UI; path = slug + '/'
    secs = ''
    for i, sec in enumerate(s['sections']):
        secs += f'<h2>{E(sec["h2"])}</h2>' + ''.join(f'<p>{E(p)}</p>' for p in sec['paras'])
        if sec.get('bullets'):
            secs += '<ul>' + ''.join(f'<li>{E(b)}</li>' for b in sec['bullets']) + '</ul>'
        if i == 0:
            secs += mid_cta(L, m.HOME['after_board'], s['wa'], 'service-mid')
    gallery = rail(L, 'rail-' + slug, ''.join(photo_card(L, pid) for pid in s['gallery']))
    subs = ''
    if s.get('subs'):
        subs = f'<h2>{E(ui["sub_label"])}</h2>' + links_list(L, [(x + '/', SVC[c][x]['name']) for x in s['subs']])
    if s.get('parent'):
        subs = f'<h2>{E(ui["related"])}</h2>' + links_list(L, [(s['parent'] + '/', SVC[c][s['parent']]['name'])])
    cases = ''
    if s.get('cases'):
        cases = f'<h2 class="gallery-h">{E(ui["related_cases"])}</h2>' + rail(L, 'rail-c-' + slug, ''.join(case_card(L, CASE[c][x]) for x in s['cases']))
    related = [(x + '/', SVC[c][x]['name']) for x in CORE if x != slug] + [('portfolio/', ui['nav_work']), ('areas/', ui['nav_areas'])]
    trail = [(ui['home'], ''), (ui['nav_services'], 'services/'), (s['name'], path)]
    graph = [business_node(L),
             {'@type': 'Service', '@id': absu(I18N.page_path(L, path)) + '#service', 'name': s['name'], 'serviceType': s['name'], 'description': s['desc'],
              'url': absu(I18N.page_path(L, path)), 'provider': {'@id': golive.jsonld_id(CFG)}, 'areaServed': [{'@type': 'Place', 'name': a['area']} for a in AREAS['en']]},
             crumbs_node(L, trail), faq_node(s['faq'])]
    body = f'''{header(L, path)}
<main id="main">
<section class="phero"><div class="wrap phero-grid"><div>{crumbs(L, trail)}<h1>{E(s['h1'])}</h1><p class="lead">{E(s['lead'])}</p>{cta_row(L, s['wa'], 'hero', hero=True, label=ui['wa_quote'])}</div>
<div class="media">{pic(s['photo'], m.PHOTOS[s['photo']]['alt'], '(min-width: 900px) 480px, 92vw', eager=True)}</div></div></section>
<section class="getstrip"><div class="wrap"><h2>{E(ui['what_get'])}</h2>{ticks(s['what'], '')}</div></section>
<div class="page"><div class="wrap page-grid"><article class="prose">{secs}
<h2 class="gallery-h">{E(m.PORTFOLIO['h1'])}</h2>{gallery}
{cases}{subs}
<h2>{E(ui['faq_title'])}</h2>{faq_html(s['faq'])}
{mid_cta(L, m.HOME['cta_h2'], s['wa'], 'service-end')}
</article>{side(L, s['wa'], 'service-aside', related, ui['related'])}</div></div>
</main>
{footer(L)}'''
    return head(L, path, s['title'], s['desc'], graph) + body


def page_services_hub(L):
    c = L['code']; m = S[c]; ui = m.UI; h = m.SERVICES_HUB; path = 'services/'
    rows = ''
    for s in CORE:
        sv = SVC[c][s]
        rows += f'<a class="svc-row" href="{lp(L, s + "/")}"><span class="ph">{pic(sv["photo"], m.PHOTOS[sv["photo"]]["alt"], "180px")}</span><span><b>{E(sv["name"])}</b><span>{E(sv["short"])}</span></span></a>'
        for x in sv.get('subs', []):
            sx = SVC[c][x]
            rows += f'<a class="svc-row sub" href="{lp(L, x + "/")}"><span class="ph">{pic(sx["photo"], m.PHOTOS[sx["photo"]]["alt"], "110px")}</span><span><b>{E(sx["name"])}</b><span>{E(sx["short"])}</span></span></a>'
    trail = [(ui['home'], ''), (ui['nav_services'], path)]
    graph = [business_node(L), crumbs_node(L, trail)]
    body = f'''{header(L, path)}
<main id="main"><section class="phero"><div class="wrap">{crumbs(L, trail)}<h1>{E(h['h1'])}</h1><p class="lead">{E(h['lead'])}</p>{cta_row(L, m.HOME['wa'], 'hero', hero=True)}</div></section>
<div class="page"><div class="wrap"><div class="svc-list">{rows}</div></div></div>{cta_band(L, m.HOME['wa'])}</main>
{footer(L)}'''
    return head(L, path, h['title'], h['desc'], graph) + body


def page_portfolio(L):
    c = L['code']; m = S[c]; ui = m.UI; h = m.PORTFOLIO; path = 'portfolio/'
    grid = ''.join(case_card(L, x) for x in CASES[c])
    tools = ''.join(photo_card(L, pid) for pid in SVC[c]['automotive-tools-kuching']['gallery'] + ['0372'])
    trail = [(ui['home'], ''), (ui['nav_work'], path)]
    graph = [business_node(L), crumbs_node(L, trail), {'@type': 'CollectionPage', 'name': h['h1'], 'url': absu(I18N.page_path(L, path)),
             'hasPart': [{'@type': 'CreativeWork', 'name': x['name'], 'url': absu(I18N.page_path(L, 'portfolio/' + x['slug'] + '/'))} for x in CASES[c]]}]
    body = f'''{header(L, path)}
<main id="main"><section class="phero"><div class="wrap">{crumbs(L, trail)}<h1>{E(h['h1'])}</h1><p class="lead">{E(h['lead'])}</p>{cta_row(L, m.HOME['wa'], 'hero', hero=True)}</div></section>
<div class="page"><div class="wrap"><div class="cgrid">{grid}</div>
<div class="sec-head" style="margin-top:54px"><h2>{E(h['tools_h2'])}</h2><p>{E(h['tools_p'])}</p></div>{rail(L, 'rail-tools', tools)}</div></div>
{cta_band(L, m.HOME['wa'])}</main>
{footer(L)}'''
    return head(L, path, h['title'], h['desc'], graph) + body


def page_case(L, slug):
    c = L['code']; m = S[c]; ui = m.UI; x = CASE[c][slug]; path = 'portfolio/' + slug + '/'
    if x.get('video'):
        media = video_tile(L, x['video'], x['name'], wide=VIDEOS[x['video']][0] > VIDEOS[x['video']][1])
        media = media.replace('class="vtile', 'class="vtile hero-v')
        mcls = 'media vid'
    else:
        p0 = x['photos'][0]
        media = pic(p0['id'], p0['alt'], '(min-width: 900px) 480px, 92vw', eager=True)
        mcls = 'media'
    extra_vid = ''
    if slug == 'zenith-rework-station-board-work':
        extra_vid = '<div class="reel" style="margin-top:6px">' + video_tile(L, 'zenith-station-2', m.HOME['reel_caps']['zenith-station-2']) + '</div>'
    photos = x.get('photos', [])
    gal = ''
    if len(photos) > (0 if x.get('video') else 1):
        gal_items = ''.join(f'<figure class="card pcard" style="margin:0">{pic(p["id"], p["alt"], "(min-width: 900px) 260px, 66vw")}<figcaption class="cap"><span>{E(p["caption"])}</span></figcaption></figure>' for p in (photos if x.get('video') else photos[1:]))
        gal = rail(L, 'rail-case', gal_items)
    svc = SVC[c][x['service'].strip('/')]
    others = [y for y in CASES[c] if y['slug'] != slug and y['service'] == x['service']][:3] or [y for y in CASES[c] if y['slug'] != slug][:3]
    trail = [(ui['home'], ''), (ui['nav_work'], 'portfolio/'), (x['name'], path)]
    img_urls = [absu(f'img/p/{p["id"]}-960.webp') for p in photos]
    graph = [business_node(L), crumbs_node(L, trail), faq_node(x['faq']),
             {'@type': 'CreativeWork', 'name': x['h1'], 'description': x['desc'], 'url': absu(I18N.page_path(L, path)), 'image': img_urls or [absu(f'media/{x["video"]}-poster.webp')],
              'about': {'@type': 'Service', 'name': svc['name'], 'url': absu(I18N.page_path(L, x['service']))}, 'creator': {'@id': golive.jsonld_id(CFG)}}]
    if x.get('video'):
        w, hh = VIDEOS[x['video']]
        graph.append({'@type': 'VideoObject', 'name': x['name'], 'description': x['lead'], 'thumbnailUrl': absu(f'media/{x["video"]}-poster.webp'),
                      'contentUrl': absu('media/' + MP4[x['video']] + '.mp4'), 'uploadDate': '2026-11-30T09:00:00+08:00'})
    tags = ''.join(f'<span>{E(t)}</span>' for t in x.get('tags', []))
    body = f'''{header(L, path)}
<main id="main">
<section class="phero"><div class="wrap phero-grid"><div>{crumbs(L, trail)}<h1>{E(x['h1'])}</h1><p class="lead">{E(x['lead'])}</p><div class="tags">{tags}</div><div style="height:18px"></div>{cta_row(L, x['wa'], 'hero', hero=True)}</div>
<div class="{mcls}">{media}</div></div></section>
<div class="page"><div class="wrap page-grid"><article class="prose">
<h2>{E(ui['seen_title'])}</h2><ul class="seen">{''.join(f'<li>{E(t)}</li>' for t in x['seen'])}</ul>
<div class="note">{ico('info')}<span>{E(ui['case_note'])}</span></div>
{''.join(f'<p>{E(p)}</p>' for p in x['body'])}
{extra_vid}{gal}
{mid_cta(L, m.HOME['cta_h2'], x['wa'], 'case-mid')}
<h2>{E(ui['faq_title'])}</h2>{faq_html(x['faq'])}
<h2 class="gallery-h">{E(ui['related_cases'])}</h2>{rail(L, 'rail-more', ''.join(case_card(L, y) for y in others))}
</article>{side(L, x['wa'], 'case-aside', [(x['service'], svc['name']), ('portfolio/', ui['all_cases'])], ui['related'])}</div></div>
</main>
{footer(L)}'''
    return head(L, path, x['title'], x['desc'], graph) + body


def page_areas_hub(L):
    c = L['code']; m = S[c]; ui = m.UI; h = m.AREAS_HUB; path = 'areas/'
    alist = ''.join(f'<li><a href="{lp(L, "areas/" + a["slug"] + "/")}">{E(a["area"])}<span>≈ {a["distance_km"]} km</span></a></li>' for a in AREAS[c])
    trail = [(ui['home'], ''), (ui['nav_areas'], path)]
    graph = [business_node(L), crumbs_node(L, trail)]
    body = f'''{header(L, path)}
<main id="main"><section class="phero"><div class="wrap">{crumbs(L, trail)}<h1>{E(h['h1'])}</h1><p class="lead">{E(h['lead'])}</p>{cta_row(L, m.HOME['wa'], 'hero', hero=True)}</div></section>
<div class="page"><div class="wrap"><ul class="area-list">{alist}</ul><div class="note" style="margin-top:20px">{ico('info')}<span>{E(h['note'])}</span></div>
<div class="plate" style="max-width:560px;margin-top:10px"><dl><dt>{E(ui['address_label'])}</dt><dd>{E(FACTS['address_line'])}</dd></dl></div></div></div>
{cta_band(L, m.HOME['wa'])}</main>
{footer(L)}'''
    return head(L, path, h['title'], h['desc'], graph) + body


def page_area(L, a_en, a):
    c = L['code']; m = S[c]; ui = m.UI; h = m.AREAS_HUB; path = 'areas/' + a['slug'] + '/'
    km = ui['distance'].format(km=a['distance_km'])
    AP = AREA_PHOTOS[[x['slug'] for x in AREAS['en']].index(a['slug']) % len(AREA_PHOTOS)]
    secs = ''.join(f'<h2>{E(s["h2"])}</h2><p>{E(s["body"])}</p>' for s in a['sections'])
    why = ''.join(f'<div><h3>{E(w)}</h3></div>' for w in a['why'])
    svc_links = links_list(L, [(s + '/', SVC[c][s]['name']) for s in CORE + ['abs-module-repair-kuching']])
    near = [x for x in CASES[c]][:6]
    others = [(('areas/' + o['slug'] + '/'), o['area']) for o in AREAS[c] if o['slug'] != a['slug']][:6]
    trail = [(ui['home'], ''), (ui['nav_areas'], 'areas/'), (a['area'], path)]
    graph = [business_node(L, [a_en['area']]), crumbs_node(L, trail), faq_node(a['faqs']),
             {'@type': 'Service', 'name': a['h1'], 'serviceType': SVC[c]['ecu-repair-kuching']['name'], 'url': absu(I18N.page_path(L, path)),
              'provider': {'@id': golive.jsonld_id(CFG)}, 'areaServed': {'@type': 'Place', 'name': a_en['area']}}]
    body = f'''{header(L, path)}
<main id="main">
<section class="phero"><div class="wrap phero-grid"><div>{crumbs(L, trail)}<span class="km">{ico('pin')}{E(km)}</span><h1>{E(a['h1'])}</h1><p class="lead">{E(a['intro'])}</p>{cta_row(L, a['wa'], 'hero', hero=True)}</div>
<div class="media">{pic(AP, m.PHOTOS[AP]['alt'], '(min-width: 900px) 480px, 92vw', eager=True)}</div></div></section>
<div class="page"><div class="wrap page-grid"><article class="prose">
<h2>{E(h['way_h2'])}</h2><p>{E(a['directions'])}</p>
<div class="plate"><dl><dt>{E(ui['address_label'])}</dt><dd>{E(FACTS['address_line'])}</dd></dl></div>
<h2>{E(h['why_h2'])}</h2><div class="spec">{why}</div>
{secs}
{mid_cta(L, m.HOME['cta_h2'], a['wa'], 'area-mid')}
<h2>{E(h['area_sections_svc'])}</h2>{svc_links}
<h2 class="gallery-h">{E(ui['related_cases'])}</h2>{rail(L, 'rail-area', ''.join(case_card(L, y) for y in near))}
<h2>{E(ui['faq_title'])}</h2>{faq_html(a['faqs'])}
{mid_cta(L, ui['from_area'].format(area=a['area']), a['wa'], 'area-end')}
</article>{side(L, a['wa'], 'area-aside', others, ui['areas_title'])}</div></div>
</main>
{footer(L)}'''
    return head(L, path, a['title'], a['desc'], graph) + body


def page_about(L):
    c = L['code']; m = S[c]; ui = m.UI; a = m.ABOUT; path = 'about/'
    trail = [(ui['home'], ''), (ui['nav_about'], path)]
    do = links_list(L, [(s + '/', SVC[c][s]['name']) for s in CORE])
    graph = [business_node(L), crumbs_node(L, trail), {'@type': 'AboutPage', 'url': absu(I18N.page_path(L, path)), 'name': a['title'], 'about': {'@id': golive.jsonld_id(CFG)}}]
    body = f'''{header(L, path)}
<main id="main"><section class="phero"><div class="wrap phero-grid"><div>{crumbs(L, trail)}<h1>{E(a['h1'])}</h1><p class="lead">{E(a['lead'])}</p>{cta_row(L, m.HOME['wa'], 'hero', hero=True)}</div>
<div class="media">{pic('0433', m.PHOTOS['0433']['alt'], '(min-width: 900px) 480px, 92vw', eager=True)}</div></div></section>
<div class="page"><div class="wrap page-grid"><article class="prose">{''.join(f'<p>{E(p)}</p>' for p in a['paras'])}
<h2>{E(a['do_h2'])}</h2>{do}
<h2>{E(a['not_h2'])}</h2><p>{E(a['not_p'])}</p>
<h2 class="gallery-h">{E(m.HOME['reel_h2'])}</h2><div class="reel">{video_tile(L, 'zenith-station-1', m.HOME['reel_caps']['zenith-station-1'])}{video_tile(L, 'zenith-station-2', m.HOME['reel_caps']['zenith-station-2'])}</div>
<div class="mt">{photo_card(L, '0439', 'card pcard')}</div>
{mid_cta(L, m.HOME['cta_h2'], m.HOME['wa'], 'about-end')}
</article>{side(L, m.HOME['wa'], 'about-aside', [('portfolio/', ui['nav_work']), ('contact/', ui['nav_contact']), ('areas/', ui['nav_areas'])], ui['related'])}</div></div></main>
{footer(L)}'''
    return head(L, path, a['title'], a['desc'], graph) + body


def page_contact(L):
    c = L['code']; m = S[c]; ui = m.UI; k = m.CONTACT; path = 'contact/'
    trail = [(ui['home'], ''), (ui['nav_contact'], path)]
    maps = 'https://www.google.com/maps/search/?api=1&query=' + urllib.parse.quote(FACTS['maps_query'])
    plate = f'''<div class="plate"><dl>
<dt>{E(ui['phone_label'])}</dt><dd><a href="tel:{FACTS['phone_e164']}" data-cta="call" data-ref="contact-call">{E(FACTS['phone_display'])}</a></dd>
<dt>{E(ui['email_label'])}</dt><dd><a href="mailto:{FACTS['email']}" data-cta="email" data-ref="contact-email">{E(FACTS['email'])}</a></dd>
<dt>{E(ui['address_label'])}</dt><dd>{E(FACTS['address_line'])}<br><a class="textlink" href="{maps}" target="_blank" rel="noopener" data-cta="map" data-ref="contact-map">{ico('pin')}{E(ui['map'])}</a></dd>
<dt>{E(FACTS['person'])}</dt><dd>{E(ui['contact_person'])}</dd></dl></div>'''
    graph = [business_node(L), crumbs_node(L, trail), {'@type': 'ContactPage', 'url': absu(I18N.page_path(L, path)), 'name': k['title']}]
    body = f'''{header(L, path)}
<main id="main"><section class="phero"><div class="wrap">{crumbs(L, trail)}<h1>{E(k['h1'])}</h1><p class="lead">{E(k['lead'])}</p>{cta_row(L, m.HOME['wa'], 'hero', hero=True, label=ui['wa_long'])}</div></section>
<div class="page"><div class="wrap page-grid"><article class="prose">{plate}
<h2>{E(k['send_h2'])}</h2>{ticks(k['send'], '')}
<h2>{E(k['visit_h2'])}</h2><p>{E(k['visit_p'])}</p>
<div class="note">{ico('info')}<span>{E(k['privacy_p'])} <a href="{lp(L, I18N.PRIVACY_PATH)}">{E(ui['privacy'])}</a></span></div>
{mid_cta(L, m.HOME['cta_h2'], m.HOME['wa'], 'contact-end')}
</article>{side(L, m.HOME['wa'], 'contact-aside', [(s + '/', SVC[c][s]['name']) for s in CORE], ui['nav_services'])}</div></div></main>
{footer(L)}'''
    return head(L, path, k['title'], k['desc'], graph) + body


def page_articles(L):
    c = L['code']; m = S[c]; ui = m.UI; a = m.ARTICLES; path = 'articles/'
    trail = [(ui['home'], ''), (ui['articles'], path)]
    graph = [business_node(L), crumbs_node(L, trail), {'@type': 'CollectionPage', 'name': a['h1'], 'url': absu(I18N.page_path(L, path))}]
    body = f'''{header(L, path)}
<main id="main"><section class="phero"><div class="wrap">{crumbs(L, trail)}<h1>{E(a['h1'])}</h1><p class="lead">{E(a['lead'])}</p></div></section>
<div class="page"><div class="wrap"><div class="empty"><p>{E(a['empty'])}</p><div class="mt" style="max-width:520px">{cta_row(L, m.HOME['wa'], 'articles', hero=True)}</div><p class="mt"><a class="textlink" href="{lp(L, 'portfolio/')}">{E(ui['all_cases'])}{ico('chev')}</a></p></div></div></div></main>
{footer(L)}'''
    return head(L, path, a['title'], a['desc'], graph) + body


UPDATED = {'en': '30 November 2026', 'ms': '30 November 2026', 'zh': '2026年11月30日'}


def page_privacy(L):
    c = L['code']; m = S[c]; path = I18N.PRIVACY_PATH
    facts = {'name': FACTS['name'], 'address': FACTS['address_line'], 'wa_display': FACTS['phone_display'], 'wa_link': f'https://wa.me/{FACTS["whatsapp"]}',
             'tel_display': FACTS['phone_display'], 'tel_link': f'tel:{FACTS["phone_e164"]}', 'email': FACTS['email'], 'extras': ['maps'], 'updated': UPDATED[c]}
    body = f'''{header(L, path)}
<main id="main"><div class="page"><div class="wrap"><article class="prose">{PV.render_main(c, 'my', facts)}</article></div></div></main>
{footer(L)}'''
    return head(L, path, m.PRIVACY['title'], m.PRIVACY['desc'], [business_node(L)]) + body


def page_404():
    L = I18N.DEFAULT; m = S['en']; n = m.NOT_FOUND
    links = links_list(L, [(s + '/', SVC['en'][s]['name']) for s in CORE])
    body = f'''{header(L, '')}
<main id="main"><section class="phero"><div class="wrap"><h1>{E(n['h1'])}</h1><p class="lead">{E(n['p'])}</p>{cta_row(L, m.HOME['wa'], 'hero', hero=True)}</div></section>
<div class="page"><div class="wrap" style="max-width:640px">{links}</div></div></main>
{footer(L)}'''
    return head(L, '', n['title'], n['p'], [business_node(L)]).replace(golive.head_tags(CFG, '', 'en'), '') + body


# ---------------------------------------------------------------- gates
def check_keys():
    bad = []
    en = S['en']
    names = ['UI', 'PHOTOS', 'PROCESS', 'HOME', 'SERVICES', 'SERVICES_HUB', 'PORTFOLIO', 'AREAS_HUB', 'ABOUT', 'CONTACT', 'ARTICLES', 'PRIVACY', 'NOT_FOUND', 'SCHEMA', 'LLMS']
    for c, m in S.items():
        for n in names:
            if not hasattr(m, n):
                bad.append(f'{c}: missing {n}')
                continue
            ev, mv = getattr(en, n), getattr(m, n)
            if isinstance(ev, dict):
                miss = set(ev) - set(mv)
                if miss:
                    bad.append(f'{c}: {n} missing {sorted(miss)}')
        if [s['slug'] for s in m.SERVICES] != [s['slug'] for s in en.SERVICES]:
            bad.append(f'{c}: service slugs differ')
        if set(m.HOME.get('pads', {})) != set(en.HOME['pads']):
            bad.append(f'{c}: pads differ')
        if [x['slug'] for x in CASES[c]] != [x['slug'] for x in CASES['en']]:
            bad.append(f'{c}: case slugs differ')
        if [x['slug'] for x in AREAS[c]] != [x['slug'] for x in AREAS['en']]:
            bad.append(f'{c}: area slugs differ')
        for x in CASES[c]:
            if len(x['photos']) != len(CASE['en'][x['slug']]['photos']):
                bad.append(f'{c}: case {x["slug"]} photo count differs')
    if bad:
        raise SystemExit('KEY CHECK FAILED:\n' + '\n'.join(bad))


def main():
    check_keys()
    if os.path.isdir(DIST):
        shutil.rmtree(DIST)
    os.makedirs(DIST)
    for d in ('fonts', 'img', 'images', 'media'):
        src = os.path.join(HERE, d)
        if os.path.isdir(src):
            shutil.copytree(src, os.path.join(DIST, d), ignore=shutil.ignore_patterns('master-*', 'logo-on-*', 'mono.png'))
    for f in ('mono.svg', 'favicon.svg'):  # keep the served SVGs plain (no embedded metadata block)
        p = os.path.join(DIST, 'img', f)
        if os.path.isfile(p):
            t = re.sub(r'\s*<metadata>.*?</metadata>', '', open(p).read(), flags=re.S)
            open(p, 'w').write(t)
    shutil.copy(os.path.join(HERE, 'site.css'), DIST)
    shutil.copy(os.path.join(HERE, 'site.js'), DIST)
    cta = open('/mnt/project-files/templates/new-site-starter/p1-cta.js').read().replace("var SITE='SLUG'", "var SITE='zats'")
    cta = re.sub(r'^/\*.*?\*/\s*', '/* tap counter */\n', cta, count=1, flags=re.S)  # white label: drop template header comment
    assert "var SITE='zats'" in cta
    open(os.path.join(DIST, 'p1-cta.js'), 'w').write(cta)
    V.update(css=vhash(os.path.join(DIST, 'site.css')), js=vhash(os.path.join(DIST, 'site.js')), cta=vhash(os.path.join(DIST, 'p1-cta.js')),
             fav=vhash(os.path.join(DIST, 'img/favicon.svg')), touch=vhash(os.path.join(DIST, 'img/apple-touch-icon.png')))
    built = {}
    area_en = {a['slug']: a for a in AREAS['en']}
    for L in LANGS:
        c = L['code']
        for p in PAGES:
            if p == '':
                h = page_home(L)
            elif p == 'services/':
                h = page_services_hub(L)
            elif p.rstrip('/') in ALL_SVC:
                h = page_service(L, p.rstrip('/'))
            elif p == 'portfolio/':
                h = page_portfolio(L)
            elif p.startswith('portfolio/'):
                h = page_case(L, p.split('/')[1])
            elif p == 'areas/':
                h = page_areas_hub(L)
            elif p.startswith('areas/'):
                sl = p.split('/')[1]
                h = page_area(L, area_en[sl], next(a for a in AREAS[c] if a['slug'] == sl))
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
    open(os.path.join(DIST, 'sitemap.xml'), 'w').write(golive.sitemap_xml(CFG, PAGES, TODAY))
    open(os.path.join(DIST, 'robots.txt'), 'w').write(golive.robots_txt(CFG))
    llms = golive.llms_header(CFG, FACTS['name'] + ' (ZATS), Kuching', S['en'].LLMS['summary'])
    for L in LANGS:
        llms += f"\n## {L['name']}\n"
        for p in PAGES:
            sp = I18N.page_path(L, p)
            t = re.search(r'<title>(.*?)</title>', built[sp]).group(1)
            llms += f'- [{html.unescape(t)}]({absu(sp)})\n'
    open(os.path.join(DIST, 'llms.txt'), 'w').write(llms)
    # area gate data (template format) for area_check.py; Edwin's 50 km override for this site
    area_pkg = {'client_id': 'zats', 'country': 'MY', 'domain': FACTS['future_live_domain'], 'translations_required': True, 'radius_km_override': 50,
                'business': {'name': FACTS['name'], 'address': FACTS['street'], 'town': FACTS['city'], 'state': FACTS['state'], 'schema_type': 'AutoRepair'},
                'pages': [{'slug': a['slug'], 'url_path': 'areas/' + a['slug'] + '/', 'service': 'ECU repair', 'area': a['area'], 'distance_km': a['distance_km'],
                           'title': a['title'], 'meta_description': a['desc'], 'h1': a['h1'], 'intro': a['intro'], 'directions': a['directions'],
                           'services_offered': [SVC['en'][s]['name'] for s in CORE], 'whatsapp_text': a['wa'],
                           'translations': {L['code']: {'h1': next(x for x in AREAS[L['code']] if x['slug'] == a['slug'])['h1']} for L in LANGS[1:]}} for a in AREAS['en']]}
    json.dump(area_pkg, open(os.path.join(HERE, 'area-pages.json'), 'w'), ensure_ascii=False, indent=1)
    probs = I18N.check_twins(set(built)) + I18N.check_privacy(set(built), built)
    if probs:
        raise SystemExit('GATE FAILED:\n' + '\n'.join(probs))
    print(f'built {len(built)} pages + 404 into {os.path.abspath(DIST)}')


if __name__ == '__main__':
    main()
