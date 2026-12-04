#!/usr/bin/env python3
"""Prominent Autotech (Kota Damansara, PJ) AutoSEO preview build, 4 Dec 2026.

Template-first: one head, header, footer, CTA helper and schema helper render every page in every language.
Copy: content/en/*.json written once in English; content/ms + content/zh are cheap translations with the same keys (Rule 6).
Facts: facts.json only. Go-live: site.json via autoseo-template/golive (one switch, OFF while preview).
Run: python3 build.py            -> ../dist/
     PA_EN_ONLY=1 python3 build.py   (English only, for design checks before translations exist)
"""
import hashlib, html, json, os, re, shutil, sys, urllib.parse
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
TPL = '/mnt/project-files/autoseo-template'
sys.path[:0] = [TPL, TPL + '/golive', TPL + '/privacy']
import autoseo_i18n as I18N  # noqa: E402
import golive  # noqa: E402
import privacy_page as PV  # noqa: E402

DIST = os.environ.get('PA_DIST') or os.path.join(HERE, '..', 'dist')
FACTS = json.load(open(os.path.join(HERE, 'facts.json')))
CFG = golive.load(os.path.join(HERE, 'site.json'))
P = CFG.base_path
LANGS = I18N.build_langs(True)  # Malaysian address: EN + BM + 中文 (Rule 6)
if os.environ.get('PA_EN_ONLY'):
    LANGS = [I18N.DEFAULT]
TODAY = date.today().isoformat()
E = html.escape


def load(c, name):
    return json.load(open(os.path.join(HERE, 'content', c, name + '.json')))


C = {L['code']: {n: load(L['code'], n) for n in ('ui', 'services', 'brands', 'areas', 'pages')} for L in LANGS}
for c in C:
    C[c]['svc'] = {s['slug']: s for s in C[c]['services']}
    C[c]['brand'] = {s['slug']: s for s in C[c]['brands']}
    C[c]['area'] = {a['slug']: a for a in C[c]['areas']}
SVCS = [s['slug'] for s in C['en']['services']]
BRANDS = [s['slug'] for s in C['en']['brands']]
AREAS = [a['slug'] for a in C['en']['areas']]
ICON = {'mercedes-bmw-servicing': 'wrench', 'car-diagnostics': 'scan', 'engine-repair': 'engine', 'gearbox-repair': 'gear',
        'brakes-suspension': 'disc', 'wheel-alignment-tyres': 'wheel', 'car-aircon-service': 'snow', 'car-electrical-battery': 'battery'}
PAGES = ([''] + ['services/'] + ['services/' + s + '/' for s in SVCS] + [b + '/' for b in BRANDS]
         + ['areas/'] + ['areas/' + a + '/' for a in AREAS] + ['about/', 'faq/', 'contact/', I18N.PRIVACY_PATH])
MAP_EMBED = f'https://maps.google.com/maps?cid={FACTS["maps_cid"]}&output=embed'
MAP_LINK = f'https://maps.google.com/?cid={FACTS["maps_cid"]}'
V = {}


def u(p=''):
    return P + '/' + p


def lp(L, p=''):
    return u(I18N.page_path(L, p))


def absu(p=''):
    return CFG.canon(p)


def vhash(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()[:8]


SPRITE = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>
<symbol id="i-mark" viewBox="0 0 40 40"><rect x="1.5" y="1.5" width="37" height="37" rx="9" fill="#10263D"/><path d="M8 9v6M8 9h6M32 9v6M32 9h-6M8 31v-6M8 31h6M32 31v-6M32 31h-6" stroke="#F2B300" stroke-width="2.6" fill="none" stroke-linecap="round"/><rect x="14" y="12.5" width="12" height="15" rx="4.5" fill="none" stroke="#fff" stroke-width="2.2"/><path d="M15.5 17.5h9" stroke="#fff" stroke-width="2"/></symbol>
<symbol id="i-wa" viewBox="0 0 24 24"><path d="M12.04 2.5a9.43 9.43 0 0 0-8.1 14.26L2.5 21.5l4.87-1.4A9.43 9.43 0 1 0 12.04 2.5zm0 17.2a7.77 7.77 0 0 1-3.96-1.08l-.28-.17-2.9.83.85-2.82-.19-.3a7.78 7.78 0 1 1 6.48 3.54zm4.27-5.82c-.23-.12-1.38-.68-1.6-.76-.21-.08-.37-.12-.53.12-.15.23-.6.76-.74.92-.14.15-.27.17-.5.06-.24-.12-1-.37-1.9-1.17-.7-.62-1.17-1.4-1.31-1.63-.14-.24-.01-.36.1-.48.1-.1.24-.27.35-.41.12-.14.16-.24.24-.39.08-.16.04-.3-.02-.41-.06-.12-.53-1.28-.73-1.75-.19-.46-.39-.4-.53-.4h-.45a.87.87 0 0 0-.63.29c-.22.24-.83.81-.83 1.97s.85 2.29.97 2.45c.12.15 1.67 2.55 4.05 3.58.57.24 1.01.39 1.35.5.57.18 1.09.15 1.5.09.46-.07 1.38-.56 1.58-1.1.2-.55.2-1.01.14-1.11-.06-.1-.21-.16-.45-.27z"/></symbol>
<symbol id="i-phone" viewBox="0 0 24 24"><path d="M6.5 3.5h3l1.5 4-2 1.3a11 11 0 0 0 6.2 6.2l1.3-2 4 1.5v3a2 2 0 0 1-2.2 2A17 17 0 0 1 4.5 5.7a2 2 0 0 1 2-2.2z"/></symbol>
<symbol id="i-pin" viewBox="0 0 24 24"><path d="M12 21s-6.5-6.2-6.5-11.2a6.5 6.5 0 0 1 13 0C18.5 14.8 12 21 12 21z"/><circle cx="12" cy="9.8" r="2.3"/></symbol>
<symbol id="i-clock" viewBox="0 0 24 24"><circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/></symbol>
<symbol id="i-cal" viewBox="0 0 24 24"><rect x="3.5" y="5" width="17" height="15" rx="2.5"/><path d="M3.5 10h17M8 3v4M16 3v4"/></symbol>
<symbol id="i-arrow" viewBox="0 0 24 24"><path d="M4 12h15M13 6l6 6-6 6"/></symbol>
<symbol id="i-check" viewBox="0 0 24 24"><path d="M4.5 12.5l4.5 4.5 10.5-11"/></symbol>
<symbol id="i-alert" viewBox="0 0 24 24"><path d="M12 3.5l9.5 16.5h-19z"/><path d="M12 10v4.5M12 17.3h.01"/></symbol>
<symbol id="i-award" viewBox="0 0 24 24"><circle cx="12" cy="9" r="5.5"/><path d="M8.6 13.4L7 21l5-2.6 5 2.6-1.6-7.6"/></symbol>
<symbol id="i-menu" viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16"/></symbol>
<symbol id="i-wrench" viewBox="0 0 24 24"><path d="M14.7 6.3a4 4 0 0 0 5 5L12 19a2.1 2.1 0 0 1-3-3l7.7-7.7a4 4 0 0 0-2-2z"/><path d="M14.7 6.3L17 4l3 3-2.3 2.3"/></symbol>
<symbol id="i-scan" viewBox="0 0 24 24"><rect x="4" y="3" width="16" height="18" rx="2.5"/><path d="M7.5 12h2l1.5-3.5 2 6 1.5-2.5h2"/><path d="M9 18h6"/></symbol>
<symbol id="i-engine" viewBox="0 0 24 24"><path d="M4 10h3l2-2.5h6l1.5 2.5H19v3h1.5v-2M19 13v3.5h-2.5L15 18.5H8L6 16H4z"/><path d="M4 10v6M10 5h4M12 5v2.5"/></symbol>
<symbol id="i-gear" viewBox="0 0 24 24"><circle cx="12" cy="12" r="3"/><path d="M12 2.8v3M12 18.2v3M2.8 12h3M18.2 12h3M5.5 5.5l2.1 2.1M16.4 16.4l2.1 2.1M5.5 18.5l2.1-2.1M16.4 7.6l2.1-2.1"/><circle cx="12" cy="12" r="6.3"/></symbol>
<symbol id="i-disc" viewBox="0 0 24 24"><circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="2.6"/><path d="M17.5 5.6c1.6 1.2 2.7 3 3 5"/><circle cx="12" cy="6.8" r=".6"/><circle cx="7.2" cy="13.6" r=".6"/><circle cx="16.8" cy="13.6" r=".6"/></symbol>
<symbol id="i-wheel" viewBox="0 0 24 24"><circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="4.5"/><path d="M12 3.5v4M12 16.5v4M3.5 12h4M16.5 12h4"/></symbol>
<symbol id="i-snow" viewBox="0 0 24 24"><path d="M12 3v18M4.2 7.5l15.6 9M4.2 16.5l15.6-9M9.5 4.5L12 7l2.5-2.5M9.5 19.5L12 17l2.5 2.5"/></symbol>
<symbol id="i-battery" viewBox="0 0 24 24"><rect x="3" y="7" width="18" height="12" rx="2"/><path d="M7 7V5h3v2M14 7V5h3v2M6.5 13h3M14.5 13h3M16 11.5v3"/></symbol>
<symbol id="i-lounge" viewBox="0 0 24 24"><path d="M5 11V8a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v3"/><path d="M3 12a2 2 0 0 1 4 0v2h10v-2a2 2 0 0 1 4 0v5H3z"/><path d="M5 17v2M19 17v2"/></symbol>
<symbol id="i-parts" viewBox="0 0 24 24"><path d="M12 3l8 4.5v9L12 21l-8-4.5v-9z"/><path d="M12 12l8-4.5M12 12v9M12 12L4 7.5"/></symbol>
</defs></svg>'''


def ico(name, cls='ico'):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{name}"/></svg>'


def mark():
    return '<svg viewBox="0 0 40 40" aria-hidden="true"><use href="#i-mark"/></svg>'


def plan_svg(label, uid='p'):
    """The concept graphic: a top-down service bay with a car on a two-post hoist. Authored SVG, not a photo."""
    ln = '#C9D6E2'; y = '#F2B300'
    return f'''<svg viewBox="0 0 600 420" role="img" aria-label="{E(label)}">
<g fill="none" stroke="{y}" stroke-width="5" stroke-linecap="round">
<path class="draw" pathLength="1" d="M40 30h70M40 30v70M560 30h-70M560 30v70M40 390h70M40 390v-70M560 390h-70M560 390v-70"/></g>
<g stroke="{y}" stroke-width="3" stroke-dasharray="14 12" opacity=".55"><path d="M40 210h40M520 210h40"/></g>
<g fill="none" stroke="{ln}" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round">
<rect class="draw d2" pathLength="1" x="262" y="56" width="76" height="30" rx="5"/><rect class="draw d2" pathLength="1" x="262" y="334" width="76" height="30" rx="5"/>
<path class="draw d3" pathLength="1" d="M276 86L196 146M324 86L404 146M276 334L196 274M324 334L404 274"/>
<rect class="draw d2" pathLength="1" x="110" y="135" width="380" height="150" rx="60"/>
<rect class="draw d3" pathLength="1" x="226" y="153" width="122" height="114" rx="20"/>
<path class="draw d3" pathLength="1" d="M352 150q26 60 0 120M222 150q-20 60 0 120M382 152l92 16M382 268l92-16M140 170l40-12M140 250l40 12"/>
<path class="draw d4" pathLength="1" d="M338 135v-12h16v12M338 285v12h16v-12"/></g>
<g fill="#0F2236" stroke="{ln}" stroke-width="2.5"><rect x="146" y="120" width="60" height="20" rx="6"/><rect x="392" y="120" width="60" height="20" rx="6"/><rect x="146" y="280" width="60" height="20" rx="6"/><rect x="392" y="280" width="60" height="20" rx="6"/></g>
<g fill="{y}" class="fadein"><circle cx="196" cy="146" r="7"/><circle cx="404" cy="146" r="7"/><circle cx="196" cy="274" r="7"/><circle cx="404" cy="274" r="7"/></g>
<g class="fadein" fill="#A9BBCB" font-family="IBM Plex Sans,sans-serif" font-size="15" font-weight="600" letter-spacing="1"><text x="300" y="404" text-anchor="middle">1 / 10</text></g>
</svg>'''


def floor_svg(label):
    """Hero graphic: top-down workshop floor, 10 bays (2 rows of 5) with hoist posts; cars in 7 bays. Authored illustration."""
    y = '#F2B300'; ln = '#2E4B69'; car = '#C9D6E2'
    full = {0, 1, 3, 4, 5, 7, 8}
    out = [f'<svg viewBox="0 0 640 380" role="img" aria-label="{E(label)}">',
           f'<path d="M14 190H626" stroke="{y}" stroke-width="3" stroke-dasharray="18 14" opacity=".7"/>']
    for i in range(10):
        row, col = divmod(i, 5)
        x = 16 + col * 122; top = 18 if row == 0 else 206; h = 156
        out.append(f'<g class="bay" style="--i:{i}"><rect x="{x}" y="{top}" width="110" height="{h}" rx="6" fill="#132B44" stroke="{ln}" stroke-width="2"/>')
        py = top + h / 2 - 9
        out.append(f'<rect x="{x + 6}" y="{py}" width="8" height="18" rx="2" fill="{y}"/><rect x="{x + 96}" y="{py}" width="8" height="18" rx="2" fill="{y}"/>')
        ny = top + 22 if row == 0 else top + h - 10
        out.append(f'<text x="{x + 55}" y="{ny}" text-anchor="middle" fill="#6F879E" font-family="Archivo,sans-serif" font-size="14" font-weight="800" letter-spacing="1">{i + 1:02d}</text>')
        if i in full:
            cy = top + 30 if row == 0 else top + 22
            out.append(f'<g class="car" style="--i:{i}" fill="none" stroke="{car}" stroke-width="2.2" stroke-linejoin="round">'
                       f'<rect x="{x + 22}" y="{cy}" width="66" height="104" rx="22" fill="#0F2236"/>'
                       f'<rect x="{x + 32}" y="{cy + 30}" width="46" height="44" rx="9"/>'
                       f'<path d="M{x + 30} {cy + 26}q25 -10 50 0M{x + 30} {cy + 80}q25 8 50 0"/></g>')
        out.append('</g>')
    out.append('</svg>')
    return ''.join(out)


# ---------------------------------------------------------------- CTAs (tracked by p1-cta.js; data-ref per placement)
def wa(L, text, ref, label=None, cls='btn btn-wa'):
    ui = C[L['code']]['ui']
    href = f'https://wa.me/{FACTS["whatsapp"]}?text=' + urllib.parse.quote(text)
    return (f'<a class="{cls}" href="{href}" target="_blank" rel="noopener" data-cta="whatsapp" data-ref="{ref}">'
            f'{ico("wa")}<span>{E(label or ui["wa_btn"])}</span></a>')


def call(L, ref, label=None, cls='btn btn-call'):
    ui = C[L['code']]['ui']
    return (f'<a class="{cls}" href="tel:{FACTS["phone_e164"]}" data-cta="call" data-ref="{ref}">'
            f'{ico("phone")}<span>{E(label or ui["call_long"])}</span></a>')


def ctas(L, text, ref):
    return f'<div class="ctas">{wa(L, text, ref)}{call(L, ref + "-call")}</div>'


# ---------------------------------------------------------------- schema
def business_node(L):
    c = L['code']
    return {
        '@type': 'AutoRepair', '@id': golive.jsonld_id(CFG), 'name': FACTS['name'], 'alternateName': FACTS['short'],
        'description': C[c]['pages']['home']['desc'], 'url': absu(I18N.page_path(L, '')), 'telephone': FACTS['phone_e164'],
        'image': CFG.og_image(), 'logo': absu('img/mark.svg'), 'foundingDate': FACTS['since'],
        'address': {'@type': 'PostalAddress', 'streetAddress': FACTS['street'], 'postalCode': FACTS['postcode'],
                    'addressLocality': FACTS['city'], 'addressRegion': FACTS['state'], 'addressCountry': FACTS['country']},
        'geo': {'@type': 'GeoCoordinates', 'latitude': FACTS['geo']['lat'], 'longitude': FACTS['geo']['lng']},
        'hasMap': MAP_LINK,
        'openingHoursSpecification': [
            {'@type': 'OpeningHoursSpecification', 'dayOfWeek': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'], 'opens': '08:30', 'closes': '17:30'},
            {'@type': 'OpeningHoursSpecification', 'dayOfWeek': 'Saturday', 'opens': '08:30', 'closes': '15:00'}],
        'sameAs': [FACTS['instagram']],
        'areaServed': [{'@type': 'Place', 'name': C['en']['area'][a]['area']} for a in AREAS],
        'knowsAbout': ['Mercedes-Benz', 'BMW'],
        'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': C[c]['ui']['nav_services'], 'itemListElement': [
            {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': C[c]['svc'][s]['name'], 'url': absu(I18N.page_path(L, 'services/' + s + '/'))}} for s in SVCS]},
    }   # aggregateRating/review/priceRange omitted on purpose (never published, no-rating gate)


def faq_node(items):
    return {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': f['q'], 'acceptedAnswer': {'@type': 'Answer', 'text': f['a']}} for f in items]}


def crumbs_node(L, trail):
    return {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': absu(I18N.page_path(L, p))} for i, (n, p) in enumerate(trail)]}


def ld(graph):
    return '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False).replace('</', '<\\/') + '</script>'


# ---------------------------------------------------------------- shared head / header / footer
def head(L, path, title, desc, graph, tags=True):
    t = golive.head_tags(CFG, path, L['code']) if tags else ''
    return f'''<!doctype html>
<html lang="{L['hreflang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="robots" content="max-image-preview:large">
<meta name="theme-color" content="#0F2236">
{t}
<meta property="og:type" content="website">
<meta property="og:site_name" content="{E(FACTS['short'])}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
{I18N.og_locale_tags(L)}
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{E(title)}">
<meta name="twitter:description" content="{E(desc)}">
<link rel="icon" href="{u('img/mark.svg')}?v={V['mark']}" type="image/svg+xml">
<link rel="apple-touch-icon" href="{u('img/apple-touch-icon.png')}?v={V['touch']}">
<link rel="manifest" href="{u('site.webmanifest')}?v={V['man']}">
<link rel="preload" href="{u('fonts/archivo-x.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{u('site.css')}?v={V['css']}">
{ld(graph)}
</head>
<body>
<a class="skip" href="#main">{E(C[L['code']]['ui']['skip'])}</a>
{SPRITE}'''


def nav_items(L):
    ui = C[L['code']]['ui']
    return [('services/', ui['nav_services']), ('mercedes-benz-specialist/', ui['nav_mercedes']), ('bmw-specialist/', ui['nav_bmw']),
            ('areas/', ui['nav_areas']), ('about/', ui['nav_about']), ('faq/', ui['nav_faq']), ('contact/', ui['nav_contact'])]


def header(L, path):
    c = L['code']; ui = C[c]['ui']
    cur = lambda p: ' aria-current="page"' if p == path else ''  # noqa: E731
    navh = ''.join(f'<a href="{lp(L, p)}"{cur(p)}>{E(t)}</a>' for p, t in nav_items(L))
    subs = ''.join(f'<a class="sub" href="{lp(L, "services/" + s + "/")}">{E(C[c]["svc"][s]["name"])}</a>' for s in SVCS)
    drop = ''.join(f'<a href="{lp(L, p)}">{E(t)}</a>' + (subs if p == 'services/' else '') for p, t in nav_items(L))
    return f'''<header class="hd"><div class="wrap">
<a class="brand" href="{lp(L, '')}">{mark()}<span><b>PROMINENT AUTOTECH</b><small>{E(ui['brand_sub'])}</small></span></a>
<nav class="nav" aria-label="{E(ui['menu'])}">{navh}</nav>
{I18N.switcher(u, path, L, ui['lang_aria'])}
{wa(L, ui['wa_default'], 'header')}
<details class="menu"><summary aria-label="{E(ui['menu'])}">{ico('menu')}</summary><nav class="drop" aria-label="{E(ui['menu'])}">{drop}</nav></details>
</div></header>'''


def footer(L):
    c = L['code']; ui = C[c]['ui']
    svc = ''.join(f'<li><a href="{lp(L, "services/" + s + "/")}">{E(C[c]["svc"][s]["name"])}</a></li>' for s in SVCS)
    site = ''.join(f'<li><a href="{lp(L, p)}">{E(t)}</a></li>' for p, t in [('', ui['home'])] + nav_items(L)[1:])
    return f'''<footer class="ft"><div class="wrap">
<div class="cols">
<div><div class="lb">{mark()}<b>PROMINENT AUTOTECH</b></div><dl>
<dt>{E(ui['address_label'])}</dt><dd>{E(FACTS['address_line'])}<br><a href="{MAP_LINK}" target="_blank" rel="noopener" data-cta="map" data-ref="footer-map">{E(ui['directions'])}</a></dd>
<dt>{E(ui['phone_label'])}</dt><dd><a href="tel:{FACTS['phone_e164']}" data-cta="call" data-ref="footer-call">{E(FACTS['phone_display'])}</a> · <a href="https://wa.me/{FACTS['whatsapp']}?text={urllib.parse.quote(ui['wa_default'])}" target="_blank" rel="noopener" data-cta="whatsapp" data-ref="footer-wa">WhatsApp {E(FACTS['whatsapp_display'])}</a></dd>
<dt>{E(ui['hours_label'])}</dt><dd>{'<br>'.join(E(d + ': ' + h) for d, h in ui['days'])}</dd>
<dt>Instagram</dt><dd><a href="{FACTS['instagram']}" target="_blank" rel="noopener">@prominentautotech</a></dd>
</dl></div>
<div><h2>{E(ui['footer_services'])}</h2><ul>{svc}</ul></div>
<div><h2>{E(ui['footer_site'])}</h2><ul>{site}<li>{I18N.privacy_link(u, L)}</li></ul></div>
</div>
<div class="legal"><p>© {date.today().year} {E(FACTS['name'])}. {E(ui['footer_note'])}</p></div>
</div></footer>
<div class="dock">{wa(L, ui['wa_default'], 'sticky-dock', ui['wa_long'])}{call(L, 'sticky-dock-call', ui['call_btn'])}</div>
<script src="{u('site.js')}?v={V['js']}" defer></script>
<script src="{u('p1-cta.js')}?v={V['cta']}" defer></script>
</body>
</html>
'''


# ---------------------------------------------------------------- blocks
def faq_html(items):
    return '<div class="faq">' + ''.join(f'<details><summary>{E(f["q"])}</summary><div><p>{E(f["a"])}</p></div></details>' for f in items) + '</div>'


def crumbs(L, trail):
    parts = []
    for i, (n, p) in enumerate(trail):
        parts.append(f'<span>{E(n)}</span>' if i == len(trail) - 1 else f'<a href="{lp(L, p)}">{E(n)}</a><span aria-hidden="true">/</span>')
    return f'<nav class="crumbs" aria-label="Breadcrumb">{"".join(parts)}</nav>'


def phero(L, trail, h1, lede, wa_text, ref):
    return f'''<section class="phero"><div class="wrap">{crumbs(L, trail)}<h1>{E(h1)}</h1><p class="lede">{E(lede)}</p>{ctas(L, wa_text, ref)}</div></section>'''


def board(L, slugs):
    c = L['code']
    rows = ''.join(f'<li><a href="{lp(L, "services/" + s + "/")}"><span class="bi">{ico(ICON[s])}</span><span><b class="bt">{E(C[c]["svc"][s]["name"])}</b><span class="bd">{E(C[c]["svc"][s]["short"])}</span></span>{ico("arrow", "ico arr")}</a></li>' for s in slugs)
    return f'<ul class="board">{rows}</ul>'


def prose(sections):
    out = []
    for s in sections:
        out.append(f'<h2>{E(s["h2"])}</h2>' + ''.join(f'<p>{E(p)}</p>' for p in s.get('p', [])))
        if s.get('list'):
            out.append('<ul>' + ''.join(f'<li>{E(x)}</li>' for x in s['list']) + '</ul>')
    return ''.join(out)


def steps(items, row=False):
    return f'<ol class="steps{" row" if row else ""}">' + ''.join(f'<li>{E(x)}</li>' for x in items) + '</ol>'


def hours_table(L):
    return '<table class="hours"><tbody>' + ''.join(f'<tr><td>{E(d)}</td><td>{E(h)}</td></tr>' for d, h in C[L['code']]['ui']['days']) + '</tbody></table>'


def mapbox(L):
    ui = C[L['code']]['ui']
    return (f'<div class="mapbox" data-map="{E(MAP_EMBED)}" data-title="{E(ui["map_title"])}"><div class="facade">'
            f'<div>{plan_mini()}<p style="margin:0 0 12px">{E(FACTS["address_line"])}</p><button type="button">{E(ui["map_btn"])}</button>'
            f'<p style="margin:12px 0 0"><a href="{MAP_LINK}" target="_blank" rel="noopener" data-cta="map" data-ref="map-link">{E(ui["directions"])}</a></p></div></div></div>')


def plan_mini():
    return ('<svg class="plan-mini" viewBox="0 0 200 90" aria-hidden="true"><path d="M8 8h22M8 8v22M192 8h-22M192 8v22M8 82h22M8 82v-22M192 82h-22M192 82v-22" stroke="#F2B300" stroke-width="3" fill="none"/>'
            '<rect x="45" y="22" width="110" height="46" rx="18" fill="none" stroke="#C9D6E2" stroke-width="2"/><circle cx="100" cy="45" r="6" fill="#F2B300"/></svg>')


def visit_block(L, ref):
    ui = C[L['code']]['ui']
    return f'''<div class="visit">
<div class="card"><h3>{E(ui['address_label'])}</h3><p>{E(FACTS['address_line'])}</p>{call(L, ref + '-call')}</div>
<div class="card"><h3>{E(ui['hours_label'])}</h3>{hours_table(L)}</div>
{mapbox(L)}</div>'''


def side(L, wa_text, ref, related):
    ui = C[L['code']]['ui']
    rel = ''.join(f'<li><a href="{lp(L, p)}">{E(n)}</a></li>' for p, n in related)
    return f'''<aside class="side"><div class="card"><h3>{E(ui['side_h3'])}</h3><p>{E(ui['side_p'])}</p>{wa(L, wa_text, ref + '-side')}{call(L, ref + '-side-call')}</div>
<div class="card"><h3>{E(ui['related'])}</h3><ul>{rel}</ul></div>
<div class="card"><h3>{E(ui['hours_label'])}</h3>{hours_table(L)}</div></aside>'''


def cta_band(L, wa_text, ref='cta-band'):
    ui = C[L['code']]['ui']
    return f'<section class="cta-band"><div class="wrap"><div><h2>{E(ui["cta_h2"])}</h2><p>{E(ui["cta_p"])}</p></div>{ctas(L, wa_text, ref)}</div></section>'


def areas_strip(L):
    c = L['code']; ui = C[c]['ui']
    return '<div class="areas">' + ''.join(
        f'<a href="{lp(L, "areas/" + a + "/")}">{ico("pin")}{E(C[c]["area"][a]["area"])}</a>' for a in AREAS) + '</div>'


def km(L, a):
    ui = C[L['code']]['ui']
    n = C['en']['area'][a]['distance_km']
    return ui['km_here'] if not n else ui['km_away'].replace('{n}', str(n))


# ---------------------------------------------------------------- pages
PHOTOS = {'floor': ('ws-workshop-floor', 1400, 646), 'engine': ('ws-engine-gearbox', 1400, 1050),
          'gearbox': ('ws-gearbox-parts', 1400, 788), 'brake': ('ws-brake-disc', 1400, 1866)}
SVC_PHOTO = {'engine-repair': 'engine', 'gearbox-repair': 'gearbox', 'brakes-suspension': 'brake', 'mercedes-bmw-servicing': 'floor'}


def photo(L, key, cls='ph', lazy=True, sizes='(min-width:900px) 50vw, 100vw'):
    ui = C[L['code']]['ui']; f, w, h = PHOTOS[key]; cap = ui['cap_' + key]
    return (f'<figure class="{cls}"><img src="{u("images/" + f + "-720.jpg")}" srcset="{u("images/" + f + "-720.jpg")} 720w, {u("images/" + f + "-1400.jpg")} 1400w" '
            f'sizes="{sizes}" width="{w}" height="{h}" alt="{E(cap)}"{" loading=\"lazy\"" if lazy else ""} decoding="async"><figcaption>{E(cap)}</figcaption></figure>')


def hl(t):
    """Escape a headline and mark the two marque names in yellow."""
    t = E(t)
    for m in ('Mercedes-Benz', 'BMW'):
        t = t.replace(m, f'<em>{m}</em>', 1)
    return t


def page_home(L):
    c = L['code']; ui = C[c]['ui']; h = C[c]['pages']['home']
    why_icons = ['scan', 'parts', 'award', 'lounge']
    why = ''.join(f'<div>{ico(why_icons[i % 4])}<h3>{E(w["h"])}</h3><p>{E(w["p"])}</p></div>' for i, w in enumerate(h['why']))
    creds = ''.join(f'<li>{ico("award")}<span><b>{E(a)}</b><small>{E(b)}</small></span></li>' for a, b in ui['creds'])
    marques = ''
    for b in BRANDS:
        x = C[c]['brand'][b]
        chips = ''.join(f'<span class="chip">{E(m)}</span>' for m in x.get('models', [])[:6])
        marques += f'<a class="marque" href="{lp(L, b + "/")}"><h3>{E(x["name"])}</h3><p>{E(x["short"])}</p><div class="chips">{chips}</div><span class="go">{E(ui["brand_go"])}{ico("arrow")}</span></a>'
    body = f'''{header(L, '')}
<main id="main">
<section class="hero hero-x"><div class="wrap">
<div class="hx-copy"><p class="kick"><span class="dot"></span>{E(ui['since'])} · {E(ui['where'])}</p><h1>{hl(h['h1'])}</h1><p class="lede">{E(h['lede'])}</p>{ctas(L, h['wa'], 'hero')}
<div class="meta"><span>{ico('clock')}{E(ui['open_days'])}</span></div></div>
{photo(L, 'floor', 'ph hero-ph', lazy=False, sizes='(min-width:900px) 52vw, 100vw').replace('<img ', '<img fetchpriority="high" ', 1)}
<ul class="stats"><li><b>{E(ui['proof_big'])}</b><span>{E(ui['proof_big_label'])}</span></li><li><b>{E(ui['stat_sqft_n'])}</b><span>{E(ui['stat_sqft'])}</span></li><li><b>{E(ui['stat_park_n'])}</b><span>{E(ui['stat_park'])}</span></li><li><b>{E(ui['stat_since_n'])}</b><span>{E(ui['stat_since'])}</span></li></ul>
</div></section>
<section class="sec white shots"><div class="wrap"><div class="sec-head"><h2>{E(ui['photos_h2'])}</h2><p>{E(ui['photos_p'])}</p></div>
<div class="mosaic three">{photo(L, 'engine', sizes='(min-width:900px) 33vw, 100vw')}{photo(L, 'gearbox', sizes='(min-width:900px) 33vw, 100vw')}{photo(L, 'brake', sizes='(min-width:900px) 33vw, 100vw')}</div></div></section>
<section class="sec"><div class="wrap"><div class="sec-head"><h2>{E(ui['brands_h2'])}</h2><p>{E(h['intro'])}</p></div><div class="duo">{marques}</div><p style="margin-top:16px;color:var(--ink-2)">{E(ui['brands_p'])}</p></div></section>
<section class="sec white"><div class="wrap"><div class="sec-head"><h2>{E(ui['services_h2'])}</h2><p>{E(ui['services_p'])}</p></div>{board(L, SVCS)}</div></section>
<section class="band on-navy"><div class="wrap grid">
<div><h2>{E(ui['proof_h2'])}</h2><div class="bigfact"><strong>{E(ui['proof_big'])}</strong><span>{E(ui['proof_big_label'])}</span></div><p style="margin-top:18px">{E(ui['proof_p'])}</p></div>
<ul class="creds">{creds}</ul></div></section>
<section class="sec white"><div class="wrap"><div class="sec-head"><h2>{E(ui['why_h2'])}</h2></div><div class="why">{why}</div></div></section>
<section class="sec"><div class="wrap"><div class="sec-head"><h2>{E(ui['steps_h2'])}</h2></div>{steps(C[c]['svc'][SVCS[0]]['process'], row=len(C[c]['svc'][SVCS[0]]['process']) == 5)}</div></section>
<section class="sec alt"><div class="wrap"><div class="sec-head"><h2>{E(ui['areas_h2'])}</h2></div>{areas_strip(L)}
<h2 style="margin-top:36px">{E(ui['visit_h2'])}</h2>{visit_block(L, 'home-visit')}</div></section>
<section class="sec white"><div class="wrap"><div class="sec-head"><h2>{E(ui['faq_h2'])}</h2></div>{faq_html(h['faqs'])}<p style="margin-top:18px"><a href="{lp(L, 'faq/')}">{E(ui['faq_all'])}</a></p></div></section>
{cta_band(L, h['wa'])}
</main>
{footer(L)}'''
    graph = [business_node(L), {'@type': 'WebSite', '@id': absu('') + '#site', 'name': FACTS['short'], 'url': absu(I18N.page_path(L, '')), 'inLanguage': L['hreflang']},
             faq_node(h['faqs'])]
    return head(L, '', h['title'], h['desc'], graph) + body


def page_service(L, kind, slug):
    c = L['code']; ui = C[c]['ui']
    x = C[c]['svc'][slug] if kind == 'svc' else C[c]['brand'][slug]
    path = ('services/' + slug + '/') if kind == 'svc' else (slug + '/')
    trail = [(ui['home'], ''), (ui['nav_services'], 'services/'), (x['name'], path)] if kind == 'svc' else [(ui['home'], ''), (x['name'], path)]
    signs = ''.join(f'<li>{ico("alert")}<span>{E(s)}</span></li>' for s in x['signs'])
    models = ''
    if x.get('models'):
        models = f'<p><b>{E(ui["models_label"])}</b></p><div class="models">' + ''.join(f'<span class="chip">{E(m)}</span>' for m in x['models']) + '</div>'
    if kind == 'svc':
        rel = [('services/' + s + '/', C[c]['svc'][s]['name']) for s in SVCS if s != slug][:5] + [(b + '/', C[c]['brand'][b]['name']) for b in BRANDS]
    else:
        rel = [('services/' + s + '/', C[c]['svc'][s]['name']) for s in SVCS[:6]] + [(b + '/', C[c]['brand'][b]['name']) for b in BRANDS if b != slug]
    body = f'''{header(L, path)}
<main id="main">{phero(L, trail, x['h1'], x['lede'], x['wa'], 'hero')}
<div class="page"><div class="wrap layout"><article>
<div class="answer"><b>{E(ui['answer_label'])}</b><p>{E(x['answer'])}</p></div>{photo(L, SVC_PHOTO[slug], 'ph inline') if slug in SVC_PHOTO else ''}
{models}
<div class="signs"><h2>{E(ui['signs_h2'])}</h2><ul>{signs}</ul></div>
<div class="prose">{prose(x['sections'])}</div>
<h2 style="margin:36px 0 16px">{E(ui['process_h2'])}</h2>{steps(x['process'])}
<h2 style="margin:28px 0 16px">{E(ui['faqs_h2'])}</h2>{faq_html(x['faqs'])}
<h2 style="margin:36px 0 14px">{E(ui['areas_h2'])}</h2>{areas_strip(L)}
</article>{side(L, x['wa'], 'svc', rel)}</div></div>
{cta_band(L, x['wa'])}</main>
{footer(L)}'''
    svc_node = {'@type': 'Service', 'name': x['name'], 'serviceType': x['name'], 'description': x['desc'], 'url': absu(I18N.page_path(L, path)),
                'provider': {'@id': golive.jsonld_id(CFG)}, 'areaServed': [{'@type': 'Place', 'name': C['en']['area'][a]['area']} for a in AREAS]}
    if kind == 'brand':
        svc_node['brand'] = {'@type': 'Brand', 'name': 'Mercedes-Benz' if slug.startswith('mercedes') else 'BMW'}
    graph = [business_node(L), svc_node, faq_node(x['faqs']), crumbs_node(L, trail)]
    return head(L, path, x['title'], x['desc'], graph) + body


def page_services_hub(L):
    c = L['code']; ui = C[c]['ui']; h = C[c]['pages']['services_hub']; path = 'services/'
    trail = [(ui['home'], ''), (ui['nav_services'], path)]
    tiles = ''.join(f'<a class="tile" href="{lp(L, b + "/")}"><h3>{E(C[c]["brand"][b]["name"])}</h3><p>{E(C[c]["brand"][b]["short"])}</p></a>' for b in BRANDS)
    body = f'''{header(L, path)}
<main id="main">{phero(L, trail, h['h1'], h['lede'], ui['wa_default'], 'hero')}
<div class="page"><div class="wrap"><div class="sec-head"><p>{E(h['intro'])}</p></div>{board(L, SVCS)}
<h2 style="margin:40px 0 16px">{E(ui['brands_h2'])}</h2><div class="cards">{tiles}</div></div></div>
{cta_band(L, ui['wa_default'])}</main>
{footer(L)}'''
    graph = [business_node(L), crumbs_node(L, trail), {'@type': 'ItemList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'url': absu(I18N.page_path(L, 'services/' + s + '/')), 'name': C[c]['svc'][s]['name']} for i, s in enumerate(SVCS)]}]
    return head(L, path, h['title'], h['desc'], graph) + body


def page_areas_hub(L):
    c = L['code']; ui = C[c]['ui']; h = C[c]['pages']['areas_hub']; path = 'areas/'
    trail = [(ui['home'], ''), (ui['nav_areas'], path)]
    tiles = ''.join(f'<a class="tile" href="{lp(L, "areas/" + a + "/")}">{ico("pin")}<h3>{E(C[c]["area"][a]["area"])}</h3><p>{E(C[c]["area"][a]["desc"])}</p><span class="km">{E(km(L, a))}</span></a>' for a in AREAS)
    body = f'''{header(L, path)}
<main id="main">{phero(L, trail, h['h1'], h['lede'], ui['wa_default'], 'hero')}
<div class="page"><div class="wrap"><div class="sec-head"><p>{E(h['intro'])}</p></div><div class="cards three">{tiles}</div>
<h2 style="margin:40px 0 16px">{E(ui['visit_h2'])}</h2>{visit_block(L, 'areas-visit')}</div></div>
{cta_band(L, ui['wa_default'])}</main>
{footer(L)}'''
    return head(L, path, h['title'], h['desc'], [business_node(L), crumbs_node(L, trail)]) + body


def page_area(L, slug):
    c = L['code']; ui = C[c]['ui']; a = C[c]['area'][slug]; path = 'areas/' + slug + '/'
    trail = [(ui['home'], ''), (ui['nav_areas'], 'areas/'), (a['area'], path)]
    lm = ''
    if a.get('landmarks'):
        lm = f'<p style="margin:0"><b>{E(ui["landmarks_label"])}</b></p><div class="lmk">' + ''.join(f'<span class="chip">{E(x)}</span>' for x in a['landmarks']) + '</div>'
    others = [('areas/' + o + '/', C[c]['area'][o]['area']) for o in AREAS if o != slug][:4] + [(b + '/', C[c]['brand'][b]['name']) for b in BRANDS]
    body = f'''{header(L, path)}
<main id="main">{phero(L, trail, a['h1'], a['intro'], a['wa'], 'hero')}
<div class="page"><div class="wrap layout"><article>
<div class="answer"><b>{E(ui['directions_h2'])}</b><p>{E(a['directions'])}</p></div>
{lm}
<div class="prose">{''.join(f'<p>{E(p)}</p>' for p in a['body'])}</div>
<h2 style="margin:32px 0 16px">{E(ui['nearby_h2'])}</h2>{board(L, SVCS)}
<h2 style="margin:36px 0 16px">{E(ui['area_faqs_h2'])}</h2>{faq_html(a['faqs'])}
<h2 style="margin:36px 0 16px">{E(ui['visit_h2'])}</h2>{mapbox(L)}
</article>{side(L, a['wa'], 'area', others)}</div></div>
{cta_band(L, a['wa'])}</main>
{footer(L)}'''
    biz = business_node(L)
    graph = [biz, {'@type': 'Service', 'name': a['h1'], 'url': absu(I18N.page_path(L, path)), 'provider': {'@id': golive.jsonld_id(CFG)},
                   'areaServed': {'@type': 'Place', 'name': C['en']['area'][slug]['area']}}, faq_node(a['faqs']), crumbs_node(L, trail)]
    return head(L, path, a['title'], a['desc'], graph) + body


def page_about(L):
    c = L['code']; ui = C[c]['ui']; h = C[c]['pages']['about']; path = 'about/'
    trail = [(ui['home'], ''), (ui['nav_about'], path)]
    creds = '<ul class="plates">' + ''.join(f'<li>{ico("award")}{E(a)} <span style="font-weight:400;color:var(--ink-2)">({E(b)})</span></li>' for a, b in ui['creds']) + '</ul>'
    body = f'''{header(L, path)}
<main id="main">{phero(L, trail, h['h1'], h['lede'], ui['wa_default'], 'hero')}
<div class="page"><div class="wrap layout"><article><div class="prose">{prose(h['sections'])}</div>{creds}
<div style="margin-top:28px">{photo(L, 'floor', 'ph inline')}</div></article>
{side(L, ui['wa_default'], 'about', [('services/', ui['nav_services']), ('faq/', ui['nav_faq']), ('contact/', ui['nav_contact'])])}</div></div>
{cta_band(L, ui['wa_default'])}</main>
{footer(L)}'''
    graph = [business_node(L), {'@type': 'AboutPage', 'url': absu(I18N.page_path(L, path)), 'about': {'@id': golive.jsonld_id(CFG)}}, crumbs_node(L, trail)]
    return head(L, path, h['title'], h['desc'], graph) + body


def page_faq(L):
    c = L['code']; ui = C[c]['ui']; h = C[c]['pages']['faq']; path = 'faq/'
    trail = [(ui['home'], ''), (ui['nav_faq'], path)]
    groups = ''.join(f'<h2 style="margin:32px 0 14px">{E(g["h2"])}</h2>{faq_html(g["items"])}' for g in h['groups'])
    allq = [q for g in h['groups'] for q in g['items']]
    body = f'''{header(L, path)}
<main id="main">{phero(L, trail, h['h1'], h['lede'], ui['wa_default'], 'hero')}
<div class="page"><div class="wrap layout"><article>{groups}</article>
{side(L, ui['wa_default'], 'faq', [('services/', ui['nav_services']), ('about/', ui['nav_about']), ('contact/', ui['nav_contact'])])}</div></div>
{cta_band(L, ui['wa_default'])}</main>
{footer(L)}'''
    return head(L, path, h['title'], h['desc'], [business_node(L), faq_node(allq), crumbs_node(L, trail)]) + body


def page_contact(L):
    c = L['code']; ui = C[c]['ui']; h = C[c]['pages']['contact']; path = 'contact/'
    trail = [(ui['home'], ''), (ui['nav_contact'], path)]
    before = '<ul>' + ''.join(f'<li>{E(x)}</li>' for x in h['before']) + '</ul>'
    body = f'''{header(L, path)}
<main id="main">{phero(L, trail, h['h1'], h['lede'], ui['wa_default'], 'hero')}
<div class="page"><div class="wrap">{visit_block(L, 'contact')}
<div class="layout" style="margin-top:32px"><article class="prose"><h2>{E(ui['directions_h2'])}</h2><p>{E(h['visit'])}</p><h2>{E(ui['before_h2'])}</h2>{before}</article>
<aside class="side"><div class="card"><h3>{E(ui['side_h3'])}</h3><p>{E(ui['side_p'])}</p>{wa(L, ui['wa_default'], 'contact-side')}{call(L, 'contact-side-call')}</div></aside></div></div></div>
</main>
{footer(L)}'''
    graph = [business_node(L), {'@type': 'ContactPage', 'url': absu(I18N.page_path(L, path)), 'about': {'@id': golive.jsonld_id(CFG)}}, crumbs_node(L, trail)]
    return head(L, path, h['title'], h['desc'], graph) + body


PRIV = {'en': ('Privacy policy | Prominent Autotech', 'How Prominent Autotech handles the details you send by WhatsApp, phone or this website, under the Personal Data Protection Act 2010.'),
        'ms': ('Dasar privasi | Prominent Autotech', 'Cara Prominent Autotech mengendalikan maklumat yang anda hantar melalui WhatsApp, telefon atau laman web ini, di bawah Akta Perlindungan Data Peribadi 2010.'),
        'zh': ('隐私政策 | Prominent Autotech', 'Prominent Autotech 如何依据《2010年个人资料保护法令》处理您通过 WhatsApp、电话或本网站提供的资料。')}


def page_privacy(L):
    c = L['code']; ui = C[c]['ui']; path = I18N.PRIVACY_PATH
    facts = {'name': FACTS['name'], 'address': FACTS['address_line'], 'wa_display': FACTS['whatsapp_display'], 'wa_link': f'https://wa.me/{FACTS["whatsapp"]}',
             'tel_display': FACTS['phone_display'], 'tel_link': f'tel:{FACTS["phone_e164"]}', 'email': '', 'extras': ['maps'], 'updated': TODAY}
    t, d = PRIV[c]
    body = f'''{header(L, path)}
<main id="main"><div class="page"><div class="wrap" style="max-width:820px"><article class="prose">{PV.render_main(c, 'my', facts)}</article></div></div></main>
{footer(L)}'''
    return head(L, path, t, d, [business_node(L)]) + body


def page_404():
    L = I18N.DEFAULT; ui = C['en']['ui']; n = C['en']['pages']['not_found']
    body = f'''{header(L, '')}
<main id="main"><section class="phero"><div class="wrap"><h1>{E(n['h1'])}</h1><p class="lede">{E(n['p'])}</p>{ctas(L, ui['wa_default'], 'hero')}</div></section>
<div class="page"><div class="wrap">{board(L, SVCS)}</div></div></main>
{footer(L)}'''
    return head(L, '', n['title'], n['p'], [business_node(L)], tags=False) + body


# ---------------------------------------------------------------- gates
def check_keys():
    bad = []
    en = C['en']
    for c in C:
        if c == 'en':
            continue
        for n in ('ui', 'pages'):
            miss = set(en[n]) - set(C[c][n])
            if miss:
                bad.append(f'{c}: {n} missing {sorted(miss)}')
        for n in ('services', 'brands', 'areas'):
            if [x['slug'] for x in C[c][n]] != [x['slug'] for x in en[n]]:
                bad.append(f'{c}: {n} slugs differ')
            for x, y in zip(C[c][n], en[n]):
                miss = set(y) - set(x)
                if miss:
                    bad.append(f'{c}: {n}/{y["slug"]} missing {sorted(miss)}')
                for k in ('faqs', 'signs', 'process', 'sections'):
                    if k in y and len(x.get(k, [])) != len(y[k]):
                        bad.append(f'{c}: {n}/{y["slug"]} {k} count differs')
    for c in C:
        for txt in [json.dumps(C[c][n], ensure_ascii=False) for n in ('ui', 'services', 'brands', 'areas', 'pages')]:
            if '—' in txt:
                bad.append(f'{c}: em dash in copy')
                break
    if bad:
        raise SystemExit('KEY CHECK FAILED:\n' + '\n'.join(bad))


def main():
    check_keys()
    if os.path.isdir(DIST):
        shutil.rmtree(DIST)
    os.makedirs(DIST)
    for d in ('fonts', 'img', 'images'):
        if os.path.isdir(os.path.join(HERE, d)):
            shutil.copytree(os.path.join(HERE, d), os.path.join(DIST, d))
    for f in ('site.css', 'site.js', 'site.webmanifest'):
        shutil.copy(os.path.join(HERE, f), DIST)
    cta = open('/mnt/project-files/templates/new-site-starter/p1-cta.js').read().replace("var SITE='SLUG'", "var SITE='prominent-autotech'")
    cta = re.sub(r'^/\*.*?\*/\s*', '/* tap counter */\n', cta, count=1, flags=re.S)  # white label: drop template header comment
    assert "var SITE='prominent-autotech'" in cta
    open(os.path.join(DIST, 'p1-cta.js'), 'w').write(cta)
    V.update(css=vhash(os.path.join(DIST, 'site.css')), js=vhash(os.path.join(DIST, 'site.js')), cta=vhash(os.path.join(DIST, 'p1-cta.js')),
             mark=vhash(os.path.join(DIST, 'img/mark.svg')), touch=vhash(os.path.join(DIST, 'img/apple-touch-icon.png')),
             man=vhash(os.path.join(DIST, 'site.webmanifest')))
    built = {}
    for L in LANGS:
        for p in PAGES:
            if p == '':
                h = page_home(L)
            elif p == 'services/':
                h = page_services_hub(L)
            elif p.startswith('services/'):
                h = page_service(L, 'svc', p.split('/')[1])
            elif p.rstrip('/') in BRANDS:
                h = page_service(L, 'brand', p.rstrip('/'))
            elif p == 'areas/':
                h = page_areas_hub(L)
            elif p.startswith('areas/'):
                h = page_area(L, p.split('/')[1])
            elif p == 'about/':
                h = page_about(L)
            elif p == 'faq/':
                h = page_faq(L)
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
    CFG.languages = [L['code'] for L in LANGS]
    open(os.path.join(DIST, 'sitemap.xml'), 'w').write(golive.sitemap_xml(CFG, PAGES, TODAY))
    open(os.path.join(DIST, 'robots.txt'), 'w').write(golive.robots_txt(CFG))
    llms = golive.llms_header(CFG, FACTS['name'] + ', Kota Damansara, Petaling Jaya', C['en']['pages']['llms_summary'])
    llms += f"\nAddress: {FACTS['address_line']}\nPhone: {FACTS['phone_display']}\nHours: {FACTS['hours_text']}\n"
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
    for sp, h in built.items():
        if h.count('<h1') != 1:
            probs.append(f'{sp}: h1 count {h.count("<h1")}')
        if '—' in h:
            probs.append(f'{sp}: em dash')
    if probs:
        raise SystemExit('GATE FAILED:\n' + '\n'.join(probs))
    # area gate (template autoseo-template/area/area_check.py)
    sys.path.insert(0, TPL + '/area')
    import area_check
    pkg = {'client_id': FACTS['slug'], 'country': 'MY', 'domain': 'autoseo.my', 'translations_required': len(LANGS) == 3,
           'business': {'name': FACTS['name'], 'address': FACTS['street'], 'town': 'Kota Damansara', 'state': FACTS['state'], 'schema_type': 'AutoRepair'},
           'pages': [{'slug': a['slug'], 'url_path': 'areas/' + a['slug'] + '/', 'service': 'Mercedes-Benz and BMW service', 'area': a['area'],
                      'distance_km': a['distance_km'], 'title': a['title'], 'meta_description': a['desc'], 'h1': a['h1'], 'intro': a['intro'],
                      'directions': a['directions'], 'services_offered': [C['en']['svc'][s]['name'] for s in SVCS], 'whatsapp_text': a['wa'],
                      'translations': {L['code']: {'h1': C[L['code']]['area'][a['slug']]['h1']} for L in LANGS[1:]}} for a in C['en']['areas']]}
    json.dump(pkg, open(os.path.join(HERE, 'area-pages.json'), 'w'), ensure_ascii=False, indent=1)
    res = area_check.check(pkg)
    print('area_check:', res if res else 'PASS')
    print(f'built {len(built)} pages + 404 into {os.path.abspath(DIST)}')


if __name__ == '__main__':
    main()
