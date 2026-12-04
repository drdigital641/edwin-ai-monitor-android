#!/usr/bin/env python3
"""BBA EuroCar MotorSport (Bentong, Pahang) AutoSEO preview build, 4 Dec 2026.

Template-first: one head, header, footer, CTA helper and schema helper render every page in every language.
Copy: strings_en.py written once in English; strings_ms.py / strings_zh.py are cheap translations with the same keys (Rule 6).
Facts: facts.json only. Photos: img/p/<id>-480|960.webp made by media.py from the Facebook pull.
Go-live: site.json via autoseo-template/golive (one switch, OFF).  Run: python3 build.py  -> ../dist/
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

DIST = os.environ.get('BBA_DIST') or os.path.join(HERE, '..', 'dist')
FACTS = json.load(open(os.path.join(HERE, 'facts.json')))
CFG = golive.load(os.path.join(HERE, 'site.json'))
P, BASE = golive.build_base(os.path.join(HERE, 'site.json'))
LANGS = I18N.build_langs(True)   # Malaysian address: EN + BM + 中文 (Rule 6)
TODAY = date.today().isoformat()
E = html.escape


def mod(name, c):
    return importlib.import_module(f'{name}_{c}')


S = {L['code']: mod('strings', L['code']) for L in LANGS}
SVC = {c: {s['slug']: s for s in m.SERVICES} for c, m in S.items()}
AREA = {c: {a['slug']: a for a in m.AREAS} for c, m in S.items()}
SLUGS = [s['slug'] for s in S['en'].SERVICES]
MAKES = [s['slug'] for s in S['en'].SERVICES if s['group'] == 'make']
JOBS = [s['slug'] for s in S['en'].SERVICES if s['group'] == 'job']
AREAS = [a['slug'] for a in S['en'].AREAS]

PAGES = ([''] + ['services/'] + [s + '/' for s in SLUGS] + ['our-work/', 'areas/'] + ['areas/' + a + '/' for a in AREAS]
         + ['about/', 'contact/', 'faq/', 'articles/', I18N.PRIVACY_PATH])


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


def cap(L, pid):
    return S[L['code']].PHOTOS.get(pid) or S['en'].PHOTOS[pid]


def pic(L, pid, sizes='(min-width: 900px) 480px, 90vw', eager=False, alt=None):
    w1, h1 = dims(pid, 480)
    w2, _ = dims(pid, 960)
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return (f'<img src="{u(f"img/p/{pid}-480.webp")}" srcset="{u(f"img/p/{pid}-480.webp")} {w1}w, {u(f"img/p/{pid}-960.webp")} {w2}w" '
            f'sizes="{sizes}" width="{w1}" height="{h1}" alt="{E(alt if alt is not None else cap(L, pid))}" {load}>')


def shot(L, pid, cls='shot', caption=True):
    fc = f'<figcaption>{E(cap(L, pid))}</figcaption>' if caption else ''
    return f'<figure class="{cls}">{pic(L, pid)}{fc}</figure>'


SPRITE = '''<svg class="sprite" aria-hidden="true" focusable="false"><defs>
<symbol id="i-wa" viewBox="0 0 24 24"><path d="M12 3.2a8.8 8.8 0 0 0-7.6 13.2L3.3 20.7l4.4-1.1A8.8 8.8 0 1 0 12 3.2z"/><path d="M9 8.3c.3-.6.6-.6.9-.6h.5c.2 0 .4 0 .6.5l.7 1.7c.1.2.1.4 0 .6l-.5.7c-.1.2-.2.3 0 .6.4.8 1.6 2 2.6 2.4.3.1.4.1.6-.1l.7-.8c.2-.2.4-.2.6-.1l1.6.8c.3.1.4.2.4.4 0 .5-.3 1.4-1.2 1.8-.7.3-1.6.4-3.6-.6-2.4-1.2-3.9-3.6-4.1-4-.2-.4-.8-1.4-.8-2.4 0-.8.2-1.3.4-1.6z"/></symbol>
<symbol id="i-phone" viewBox="0 0 24 24"><path d="M6.5 3.5h3l1.5 4-2 1.3a11 11 0 0 0 6.2 6.2l1.3-2 4 1.5v3a2 2 0 0 1-2.2 2A17 17 0 0 1 4.5 5.7a2 2 0 0 1 2-2.2z"/></symbol>
<symbol id="i-pin" viewBox="0 0 24 24"><path d="M12 21s-6.5-6.2-6.5-11.2a6.5 6.5 0 0 1 13 0C18.5 14.8 12 21 12 21z"/><circle cx="12" cy="9.8" r="2.3"/></symbol>
<symbol id="i-chev" viewBox="0 0 24 24"><path d="M9.5 6l6 6-6 6"/></symbol>
<symbol id="i-plus" viewBox="0 0 24 24"><path d="M12 5v14M5 12h14"/></symbol>
<symbol id="i-check" viewBox="0 0 24 24"><path d="M4.5 12.5l4.5 4.5 10.5-11"/></symbol>
<symbol id="i-menu" viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16"/></symbol>
<symbol id="i-fb" viewBox="0 0 24 24"><path d="M14 8h3V4.5h-3A4 4 0 0 0 10 8.5V11H7.5v3.5H10V21h3.5v-6.5H16l.6-3.5h-3.1V9a1 1 0 0 1 1-1z"/></symbol>
</defs></svg>'''


def ico(name, cls='ico'):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{name}"/></svg>'


def mark(cls='mark'):
    return f'<img class="{cls}" src="{u("img/logo-96.webp")}?v={V["logo"]}" width="48" height="48" alt="">'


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


def cta_row(L, text, ref, label=None):
    return f'<div class="cta-row">{wa(L, text, ref, label)}{call(L, ref + "-call")}</div>'


# ---------------------------------------------------------------- schema
def business_node(L):
    c = L['code']; m = S[c]
    n = {
        '@type': 'AutoRepair', '@id': golive.jsonld_id(CFG), 'name': FACTS['name'], 'description': m.SCHEMA['desc'],
        'url': absu(I18N.page_path(L, '')), 'telephone': FACTS['phone_e164'], 'image': CFG.og_image(), 'logo': absu('img/logo-512.png'),
        'address': {'@type': 'PostalAddress', 'streetAddress': FACTS['street'], 'postalCode': FACTS['postcode'],
                    'addressLocality': FACTS['city'], 'addressRegion': FACTS['state'], 'addressCountry': 'MY'},
        'areaServed': [{'@type': 'Place', 'name': a['area']} for a in S['en'].AREAS],
        'knowsAbout': [SVC['en'][s]['name'] for s in SLUGS],
        'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': m.SCHEMA['catalog'], 'itemListElement': [
            {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': SVC[c][s]['name'], 'url': absu(I18N.page_path(L, s + '/'))}} for s in SLUGS]},
    }
    if FACTS.get('facebook'):
        n['sameAs'] = [FACTS['facebook']]
    if FACTS.get('legal_name'):
        n['legalName'] = FACTS['legal_name']
    if FACTS.get('opening_hours_schema'):
        n['openingHours'] = FACTS['opening_hours_schema']
    return n   # geo, priceRange, aggregateRating, review: omitted (not verified / never invented)


def faq_node(items):
    return {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': f['q'], 'acceptedAnswer': {'@type': 'Answer', 'text': f['a']}} for f in items]}


def crumbs_node(L, trail):
    return {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': absu(I18N.page_path(L, p))} for i, (n, p) in enumerate(trail)]}


def service_node(L, s):
    return {'@type': 'Service', 'name': s['name'], 'serviceType': s['name'], 'description': s['desc'], 'url': absu(I18N.page_path(L, s['slug'] + '/')),
            'provider': {'@id': golive.jsonld_id(CFG)}, 'areaServed': [{'@type': 'Place', 'name': a['area']} for a in S['en'].AREAS]}


def ld(graph):
    return '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False).replace('</', '<\\/') + '</script>'


# ---------------------------------------------------------------- shared head / header / footer
def head(L, path, title, desc, graph, preload=None):
    tags = golive.head_tags(CFG, path, L['code'])
    pre = ''
    if preload:
        pre = f'<link rel="preload" as="image" href="{u(f"img/p/{preload}-480.webp")}" imagesrcset="{u(f"img/p/{preload}-480.webp")} 480w, {u(f"img/p/{preload}-960.webp")} 960w" imagesizes="(min-width: 900px) 58vw, 100vw" fetchpriority="high">\n'
    return f'''<!doctype html>
<html lang="{L['hreflang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="theme-color" content="#24272C">
{tags}
<meta property="og:type" content="website">
<meta property="og:site_name" content="{E(FACTS['name'])}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
{I18N.og_locale_tags(L)}
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{E(title)}">
<meta name="twitter:description" content="{E(desc)}">
<link rel="icon" href="{u('img/favicon-32.png')}?v={V['fav']}" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="{u('img/apple-touch-icon.png')}?v={V['touch']}">
<link rel="preload" href="{u('fonts/bigshoulders.woff2')}" as="font" type="font/woff2" crossorigin>
{pre}<link rel="stylesheet" href="{u('site.css')}?v={V['css']}">
{ld(graph)}
</head>
<body>
<a class="skip" href="#main">{E(S[L['code']].UI['skip'])}</a>
{SPRITE}'''


def nav_items(L):
    ui = S[L['code']].UI
    return [('services/', ui['nav_services']), ('our-work/', ui['nav_work']), ('areas/', ui['nav_areas']), ('about/', ui['nav_about']), ('faq/', ui['nav_faq']), ('contact/', ui['nav_contact'])]


def header(L, path):
    c = L['code']; ui = S[c].UI
    sw = I18N.switcher(u, path, L, ui['lang_aria'], cls='lang').replace('<span class="sl" aria-hidden="true">/</span>', '')
    navh = ''.join(f'<a href="{lp(L, p)}"{" aria-current=\"page\"" if path.startswith(p) else ""}>{E(t)}</a>' for p, t in nav_items(L))
    drop = (''.join(f'<a href="{lp(L, s + "/")}">{E(SVC[c][s]["short_name"])}</a>' for s in SLUGS) + '<span class="sep"></span>'
            + ''.join(f'<a href="{lp(L, p)}">{E(t)}</a>' for p, t in nav_items(L)))
    return f'''<header class="hd" data-ref="header"><div class="wrap">
<a class="brand" href="{lp(L, '')}">{mark()}<span class="bt"><b>BBA EuroCar</b><small>{E(ui['brand_sub'])}</small></span></a>
<nav class="nav" aria-label="{E(ui['menu'])}">{navh}</nav>
{sw}
{wa(L, S[c].HOME['wa'], 'nav')}
<details class="menu"><summary aria-label="{E(ui['menu'])}">{ico('menu')}</summary><div class="drop">{drop}</div></details>
</div></header>'''


def footer(L):
    c = L['code']; m = S[c]; ui = m.UI
    svc = ''.join(f'<li><a href="{lp(L, s + "/")}">{E(SVC[c][s]["short_name"])}</a></li>' for s in SLUGS)
    site = ''.join(f'<li><a href="{lp(L, p)}">{E(t)}</a></li>' for p, t in [('', ui['home'])] + nav_items(L) + [('articles/', ui['articles'])])
    maps = 'https://www.google.com/maps/search/?api=1&query=' + urllib.parse.quote(FACTS['maps_query'])
    fb = f'<dt>Facebook</dt><dd><a href="{FACTS["facebook"]}" target="_blank" rel="noopener" data-cta="facebook" data-ref="footer-fb">{E(ui["fb"])}</a></dd>' if FACTS.get('facebook') else ''
    hrs = f'<dt>{E(ui["hours_label"])}</dt><dd>{E(m.CONTACT["hours"])}</dd>'
    ssm = f'<br><small>SSM {E(FACTS["ssm"])}</small>' if FACTS.get('ssm') else ''
    return f'''<footer class="ft" data-ref="footer"><div class="wrap">
<div class="cols">
<div><div class="lb">{mark('')}<span>BBA EuroCar</span></div><p>{E(m.SCHEMA['footer_line'])}</p><dl>
<dt>{E(ui['address_label'])}</dt><dd>{E(FACTS['address_line'])}<br><a href="{maps}" target="_blank" rel="noopener" data-cta="map" data-ref="footer-map">{E(ui['map'])}</a></dd>
<dt>{E(ui['phone_label'])}</dt><dd><a href="tel:{FACTS['phone_e164']}" data-cta="call" data-ref="footer-call">{E(FACTS['phone_display'])}</a> · <a href="https://wa.me/{FACTS['whatsapp']}?text={urllib.parse.quote(m.HOME['wa'])}" target="_blank" rel="noopener" data-cta="whatsapp" data-ref="footer">WhatsApp</a></dd>
{hrs}{fb}
</dl></div>
<div><h2>{E(ui['footer_services'])}</h2><ul>{svc}</ul></div>
<div><h2>{E(ui['footer_site'])}</h2><ul>{site}<li>{I18N.privacy_link(u, L)}</li></ul></div>
</div>
<div class="credit"><span>© {date.today().year} {E(FACTS['name'])}{ssm}</span><a href="https://autoseo.my/">{E(ui['footer_credit'])}</a></div>
</div></footer>
<div class="dock" data-ref="sticky-dock">{wa(L, m.HOME['wa'], 'sticky-dock', ui['wa_long'])}{call(L, 'sticky-dock-call')}</div>
<script src="{u('site.js')}?v={V['js']}" defer></script>
<script src="{u('p1-cta.js')}?v={V['cta']}" defer></script>
</body>
</html>
'''


# ---------------------------------------------------------------- blocks
def crumbs(L, trail):
    parts = []
    for i, (n, p) in enumerate(trail):
        parts.append(f'<a href="{lp(L, p)}">{E(n)}</a>' if i < len(trail) - 1 else f'<b>{E(n)}</b>')
    return f'<nav class="crumbs" aria-label="Breadcrumb">{"<span>/</span>".join(parts)}</nav>'


def faq_html(items):
    return '<div class="faq">' + ''.join(f'<details><summary>{E(f["q"])}{ico("plus")}</summary><p>{E(f["a"])}</p></details>' for f in items) + '</div>'


def ticks(items):
    return '<ul class="ticks">' + ''.join(f'<li>{ico("check")}{E(t)}</li>' for t in items) + '</ul>'


def rail(L, items_html, label):
    ui = S[L['code']].UI
    return (f'<div class="rail" data-rail data-slide-label="{E(ui["slide"])}" aria-label="{E(label)}" role="region"><div class="rail-track">{items_html}</div>'
            f'<div class="rail-ctl"><button class="prev" type="button" aria-label="{E(ui["prev"])}">{ico("chev")}</button>'
            f'<button class="next" type="button" aria-label="{E(ui["next"])}">{ico("chev")}</button><div class="dots"></div></div></div>')


ABBR = {'bmw-specialist-bentong': 'BMW', 'mercedes-benz-specialist-bentong': 'MB', 'audi-specialist-bentong': 'AUDI', 'volkswagen-specialist-bentong': 'VW', 'hybrid-car-service-bentong': 'HYB'}


def sheet(L, slugs, cls='sheet'):
    c = L['code']
    def thumb(s):
        if s in ABBR:
            return f'<span class="badge" aria-hidden="true">{ABBR[s]}</span>'
        return pic(L, SVC["en"][s]["photos"][0], sizes="150px", alt="")
    rows = ''.join(f'<li><a href="{lp(L, s + "/")}">{thumb(s)}<div><b>{E(SVC[c][s]["name"])}</b><span>{E(SVC[c][s]["card"])}</span></div>{ico("chev")}</a></li>' for s in slugs)
    return f'<ul class="{cls}">{rows}</ul>'


def process(L):
    m = S[L['code']]
    steps = ''.join(f'<li><h3>{E(s["h"])}</h3><p>{E(s["p"])}</p></li>' for s in m.PROCESS['steps'])
    return f'<section class="sec blue"><div class="wrap"><div class="sec-head"><h2>{E(m.PROCESS["h2"])}</h2><p>{E(m.PROCESS["p"])}</p></div><ol class="pit">{steps}</ol></div></section>'


def services_block(L, h2, p):
    return f'<section class="sec paper"><div class="wrap"><div class="sec-head"><h2>{E(h2)}</h2><p>{E(p)}</p></div>{sheet(L, SLUGS, "sheet two")}</div></section>'


def band(L, h2, p, wa_text, ref):
    return f'''<section class="band on-blue"><div class="wrap"><h2>{E(h2)}</h2><p>{E(p)}</p>{cta_row(L, wa_text, ref)}</div></section>'''


def side(L, title, wa_text, ref, links):
    ui = S[L['code']].UI
    lis = ''.join(f'<li><a href="{lp(L, p)}">{E(t)}{ico("chev")}</a></li>' for p, t in links)
    return f'<aside class="side"><h2>{E(title)}</h2><p class="muted">{E(ui["side_p"])}</p>{wa(L, wa_text, ref)}{call(L, ref + "-call")}<ul>{lis}</ul></aside>'


def phero(L, trail, h1, lead, wa_text=None, ref='page-hero'):
    cta = f'<div class="on-blue">{cta_row(L, wa_text, ref)}</div>' if wa_text else ''
    return f'<section class="phero"><div class="wrap">{crumbs(L, trail)}<h1>{E(h1)}</h1><p class="lead">{E(lead)}</p>{cta}</div></section>'


def body_blocks(blocks):
    """blocks: list of ('h2', text) | ('p', text) | ('ul', [..]) | ('ol', [..]) | ('table', [[k, v], ..]) | ('answer', text) | ('note', text)"""
    out = []
    for kind, val in blocks:
        if kind in ('h2', 'h3'):
            out.append(f'<{kind}>{E(val)}</{kind}>')
        elif kind == 'p':
            out.append(f'<p>{E(val)}</p>')
        elif kind == 'answer':
            out.append(f'<p class="answer">{E(val)}</p>')
        elif kind == 'note':
            out.append(f'<p class="note">{E(val)}</p>')
        elif kind == 'ul':
            out.append(ticks(val))
        elif kind == 'ol':
            out.append('<ol>' + ''.join(f'<li>{E(x)}</li>' for x in val) + '</ol>')
        elif kind == 'table':
            out.append('<table class="spec"><tbody>' + ''.join(f'<tr><th scope="row">{E(k)}</th><td>{E(v)}</td></tr>' for k, v in val) + '</tbody></table>')
    return '\n'.join(out)


RACELINE = '<svg class="raceline" viewBox="0 0 1200 700" preserveAspectRatio="none" aria-hidden="true"><path d="M-20 690 C 240 680, 380 610, 600 625 S 950 690, 1240 575"/></svg>'


# ---------------------------------------------------------------- pages
def page_home(L):
    c = L['code']; m = S[c]; h = m.HOME; ui = m.UI
    hero_pid = h['hero_photo']
    work = ''.join(shot(L, p) for p in m.WORK['rail'])
    graph = [business_node(L), faq_node(h['faq']), {'@type': 'WebSite', 'name': FACTS['name'], 'url': absu(I18N.page_path(L, '')), 'inLanguage': L['hreflang']}]
    makes = ''.join(f'<li>{E(x)}</li>' for x in h['makes'])
    body = f'''{header(L, '')}
<main id="main">
<section class="hero">
<div class="hero-photo">{pic(L, hero_pid, sizes="(min-width: 900px) 58vw, 100vw", eager=True)}</div>
{RACELINE}
<div class="wrap"><div class="hero-body on-blue">
<h1>{E(h['h1'])}<span>{E(h['h1_sub'])}</span></h1>
<p class="lead">{E(h['lead'])}</p>
{cta_row(L, h['wa'], 'hero')}
</div></div>
</section>
<div class="makes" aria-label="{E(ui['makes_aria'])}"><div class="wrap"><ul>{makes}</ul></div></div>

<section class="sec paper"><div class="wrap split">
<div><div class="sec-head"><h2>{E(h['intro_h2'])}</h2></div>{''.join(f'<p>{E(x)}</p>' for x in h['intro'])}
<a class="textlink" href="{lp(L, 'about/')}">{E(ui['more_about'])}{ico('chev')}</a></div>
<div class="photo-pair">{''.join(shot(L, p, caption=False) for p in h['intro_photos'])}</div>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><h2>{E(h['makes_h2'])}</h2><p>{E(h['makes_p'])}</p></div>
{sheet(L, MAKES, 'sheet two')}
</div></section>

<section class="sec paper angled"><div class="wrap">
<div class="sec-head"><h2>{E(h['jobs_h2'])}</h2><p>{E(h['jobs_p'])}</p></div>
{sheet(L, JOBS, 'sheet two')}
<p class="mt"><a class="textlink" href="{lp(L, 'services/')}">{E(ui['all_services'])}{ico('chev')}</a></p>
</div></section>

{process(L)}

<section class="sec"><div class="wrap">
<div class="sec-head"><h2>{E(h['work_h2'])}</h2><p>{E(h['work_p'])}</p></div>
{rail(L, work, h['work_h2'])}
<p class="mt"><a class="textlink" href="{lp(L, 'our-work/')}">{E(ui['all_work'])}{ico('chev')}</a></p>
</div></section>

<section class="sec paper"><div class="wrap split rev">
<div><div class="sec-head"><h2>{E(h['area_h2'])}</h2><p>{E(h['area_p'])}</p></div>
<div class="tiles">{''.join(f'<a class="tile" href="{lp(L, "areas/" + a + "/")}"><b>{E(AREA[c][a]["area"])}</b><span>{E(AREA[c][a]["card"])}</span></a>' for a in AREAS[:6])}</div>
<p class="mt"><a class="textlink" href="{lp(L, 'areas/')}">{E(ui['all_areas'])}{ico('chev')}</a></p></div>
<div class="card"><dl><dt>{E(ui['address_label'])}</dt><dd>{E(FACTS['address_line'])}</dd><dt>{E(ui['phone_label'])}</dt><dd><a href="tel:{FACTS['phone_e164']}" data-cta="call" data-ref="home-card-call">{E(FACTS['phone_display'])}</a></dd><dt>{E(ui['hours_label'])}</dt><dd>{E(m.CONTACT['hours'])}</dd></dl>
<p class="mt"><a class="textlink" href="{lp(L, 'contact/')}">{E(ui['directions'])}{ico('chev')}</a></p></div>
</div></section>

<section class="sec"><div class="wrap" style="max-width:860px">
<div class="sec-head"><h2>{E(h['faq_h2'])}</h2></div>
{faq_html(h['faq'])}
<p class="mt"><a class="textlink" href="{lp(L, 'faq/')}">{E(ui['all_faq'])}{ico('chev')}</a></p>
</div></section>
{band(L, h['band_h2'], h['band_p'], h['wa'], 'band')}
</main>
{footer(L)}'''
    return head(L, '', h['title'], h['desc'], graph, preload=hero_pid) + body


def page_services_hub(L):
    c = L['code']; m = S[c]; ui = m.UI; hb = m.SERVICES_HUB; path = 'services/'
    trail = [(ui['home'], ''), (ui['nav_services'], path)]
    graph = [business_node(L), crumbs_node(L, trail), {'@type': 'ItemList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': SVC[c][s]['name'], 'url': absu(I18N.page_path(L, s + '/'))} for i, s in enumerate(SLUGS)]}]
    body = f'''{header(L, path)}
<main id="main">{phero(L, trail, hb['h1'], hb['lead'], m.HOME['wa'], 'services-hero')}
<div class="page"><div class="wrap">
<div class="sec-head"><h2>{E(hb['makes_h2'])}</h2><p>{E(hb['makes_p'])}</p></div>{sheet(L, MAKES, 'sheet two')}
<div class="sec-head mt" style="margin-top:48px"><h2>{E(hb['jobs_h2'])}</h2><p>{E(hb['jobs_p'])}</p></div>{sheet(L, JOBS, 'sheet two')}
<div class="prose mt" style="margin-top:48px">{body_blocks(hb['body'])}</div>
</div></div>
{band(L, hb['band_h2'], hb['band_p'], m.HOME['wa'], 'band')}</main>
{footer(L)}'''
    return head(L, path, hb['title'], hb['desc'], graph) + body


def page_service(L, slug):
    c = L['code']; m = S[c]; ui = m.UI; s = SVC[c][slug]; en = SVC['en'][slug]; path = slug + '/'
    trail = [(ui['home'], ''), (ui['nav_services'], 'services/'), (s['short_name'], path)]
    graph = [business_node(L), service_node(L, s), crumbs_node(L, trail), faq_node(s['faq'])]
    photos = en['photos']
    gallery = ''.join(shot(L, p) for p in photos[1:])
    related = [(x + '/', SVC[c][x]['short_name']) for x in s['related']] + [('our-work/', ui['nav_work']), ('contact/', ui['nav_contact'])]
    body = f'''{header(L, path)}
<main id="main">{phero(L, trail, s['h1'], s['lead'], s['wa'], 'service-hero')}
<div class="page"><div class="wrap with-side">
<div>
<figure class="shot" style="margin-bottom:24px">{pic(L, photos[0], sizes="(min-width: 1000px) 760px, 100vw")}<figcaption>{E(cap(L, photos[0]))}</figcaption></figure>
<article class="prose">
<p class="answer">{E(s['answer'])}</p>
{body_blocks(s['body'])}
<h2>{E(ui['faq_h2'])}</h2>
{faq_html(s['faq'])}
</article>
{f'<h2 class="mt" style="margin-top:40px">{E(ui["photos_h2"])}</h2><div class="rail-wrap mt">{rail(L, gallery, ui["photos_h2"])}</div>' if gallery else ''}
</div>
{side(L, ui['side_h2'], s['wa'], 'service-side', related)}
</div></div>
{band(L, s['band_h2'], m.SERVICES_HUB['band_p'], s['wa'], 'band')}</main>
{footer(L)}'''
    return head(L, path, s['title'], s['desc'], graph) + body


def page_work(L):
    c = L['code']; m = S[c]; ui = m.UI; w = m.WORK; path = 'our-work/'
    trail = [(ui['home'], ''), (ui['nav_work'], path)]
    graph = [business_node(L), crumbs_node(L, trail), {'@type': 'ImageGallery', 'name': w['h1'], 'url': absu(I18N.page_path(L, path))}]
    groups = ''
    for g in w['groups']:
        figs = ''.join(f'<figure>{pic(L, p, sizes="(min-width: 900px) 25vw, 50vw")}<figcaption>{E(cap(L, p))}</figcaption></figure>' for p in g['photos'])
        more = f'<p><a class="textlink" href="{lp(L, g["link"])}">{E(g["link_text"])}{ico("chev")}</a></p>' if g.get('link') else ''
        groups += f'<section class="mt split" style="margin-top:44px"><div><h2>{E(g["h2"])}</h2><p>{E(g["p"])}</p>{more}</div><div class="wall">{figs}</div></section>'
    body = f'''{header(L, path)}
<main id="main">{phero(L, trail, w['h1'], w['lead'], m.HOME['wa'], 'work-hero')}
<div class="page"><div class="wrap"><div class="prose">{body_blocks(w['body'])}</div>{groups}</div></div>
{band(L, w['band_h2'], w['band_p'], m.HOME['wa'], 'band')}</main>
{footer(L)}'''
    return head(L, path, w['title'], w['desc'], graph) + body


def page_areas_hub(L):
    c = L['code']; m = S[c]; ui = m.UI; a = m.AREAS_HUB; path = 'areas/'
    trail = [(ui['home'], ''), (ui['nav_areas'], path)]
    graph = [business_node(L), crumbs_node(L, trail)]
    tiles = ''.join(f'<a class="tile" href="{lp(L, "areas/" + s + "/")}"><b>{E(AREA[c][s]["area"])}</b><span>{E(AREA[c][s]["card"])}</span><span class="meta num">{E(AREA[c][s]["dist_label"])}</span></a>' for s in AREAS)
    body = f'''{header(L, path)}
<main id="main">{phero(L, trail, a['h1'], a['lead'], m.HOME['wa'], 'areas-hero')}
<div class="page"><div class="wrap"><div class="tiles">{tiles}</div><div class="prose mt" style="margin-top:44px">{body_blocks(a['body'])}</div></div></div>
{services_block(L, ui['about_svc_h2'], ui['about_svc_p'])}
{process(L)}
{band(L, a['band_h2'], a['band_p'], m.HOME['wa'], 'band')}</main>
{footer(L)}'''
    return head(L, path, a['title'], a['desc'], graph) + body


def page_area(L, slug):
    c = L['code']; m = S[c]; ui = m.UI; a = AREA[c][slug]; path = f'areas/{slug}/'
    trail = [(ui['home'], ''), (ui['nav_areas'], 'areas/'), (a['area'], path)]
    bn = business_node(L)
    graph = [bn, crumbs_node(L, trail), faq_node(a['faq']),
             {'@type': 'Service', 'name': a['h1'], 'provider': {'@id': golive.jsonld_id(CFG)}, 'areaServed': {'@type': 'Place', 'name': a['area']}, 'url': absu(I18N.page_path(L, path))}]
    links = [(s + '/', SVC[c][s]['short_name']) for s in MAKES] + [('areas/', ui['all_areas'])]
    body = f'''{header(L, path)}
<main id="main">{phero(L, trail, a['h1'], a['lead'], a['wa'], 'area-hero')}
<div class="page"><div class="wrap with-side">
<div>
<figure class="shot" style="margin-bottom:24px">{pic(L, a['photo'], sizes="(min-width: 1000px) 760px, 100vw")}<figcaption>{E(cap(L, a['photo']))}</figcaption></figure>
<article class="prose">
<p class="answer">{E(a['intro'])}</p>
<h2>{E(a['dir_h2'])}</h2><p>{E(a['directions'])}</p>
{body_blocks(a['body'])}
<h2>{E(ui['faq_h2'])}</h2>{faq_html(a['faq'])}
</article></div>
{side(L, ui['side_h2'], a['wa'], 'area-side', links)}
</div></div>
{services_block(L, ui['area_svc_h2'].format(area=a['area']), ui['area_svc_p'])}
{process(L)}
{band(L, a['band_h2'], m.AREAS_HUB['band_p'], a['wa'], 'band')}</main>
{footer(L)}'''
    return head(L, path, a['title'], a['desc'], graph) + body


def page_about(L):
    c = L['code']; m = S[c]; ui = m.UI; a = m.ABOUT; path = 'about/'
    trail = [(ui['home'], ''), (ui['nav_about'], path)]
    graph = [business_node(L), crumbs_node(L, trail), {'@type': 'AboutPage', 'name': a['h1'], 'url': absu(I18N.page_path(L, path))}]
    facts_rows = [[k, v] for k, v in a['facts']]
    body = f'''{header(L, path)}
<main id="main">{phero(L, trail, a['h1'], a['lead'], m.HOME['wa'], 'about-hero')}
<div class="page"><div class="wrap split">
<article class="prose">{body_blocks(a['body'])}<h2>{E(a['facts_h2'])}</h2>{body_blocks([('table', facts_rows)])}</article>
<div class="photo-pair">{''.join(shot(L, p) for p in a['photos'])}</div>
</div></div>
{services_block(L, ui['about_svc_h2'], ui['about_svc_p'])}
{process(L)}
{band(L, a['band_h2'], a['band_p'], m.HOME['wa'], 'band')}</main>
{footer(L)}'''
    return head(L, path, a['title'], a['desc'], graph) + body


def page_contact(L):
    c = L['code']; m = S[c]; ui = m.UI; k = m.CONTACT; path = 'contact/'
    trail = [(ui['home'], ''), (ui['nav_contact'], path)]
    graph = [business_node(L), crumbs_node(L, trail), faq_node(k['faq']), {'@type': 'ContactPage', 'name': k['h1'], 'url': absu(I18N.page_path(L, path))}]
    maps = 'https://www.google.com/maps/search/?api=1&query=' + urllib.parse.quote(FACTS['maps_query'])
    embed = 'https://maps.google.com/maps?q=' + urllib.parse.quote(FACTS['maps_query']) + '&output=embed'
    body = f'''{header(L, path)}
<main id="main">{phero(L, trail, k['h1'], k['lead'], m.HOME['wa'], 'contact-hero')}
<div class="page"><div class="wrap contact-grid">
<div class="card"><dl>
<dt>{E(ui['address_label'])}</dt><dd>{E(FACTS['address_line'])}</dd>
<dt>{E(ui['phone_label'])}</dt><dd><a href="tel:{FACTS['phone_e164']}" data-cta="call" data-ref="contact-card-call">{E(FACTS['phone_display'])}</a></dd>
<dt>WhatsApp</dt><dd><a href="https://wa.me/{FACTS['whatsapp']}?text={urllib.parse.quote(m.HOME['wa'])}" target="_blank" rel="noopener" data-cta="whatsapp" data-ref="contact-card">{E(FACTS['whatsapp_display'])}</a></dd>
<dt>{E(ui['hours_label'])}</dt><dd>{E(k['hours'])}</dd>
</dl><div class="mt">{cta_row(L, m.HOME['wa'], 'contact-card-btn')}</div>
<p class="mt"><a class="textlink" href="{maps}" target="_blank" rel="noopener" data-cta="map" data-ref="contact-map">{E(ui['map'])}{ico('chev')}</a></p></div>
<iframe class="map" src="{embed}" title="{E(ui['map'])}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
<article class="prose">{body_blocks(k['body'])}</article>
<div><h2>{E(ui['faq_h2'])}</h2>{faq_html(k['faq'])}</div>
</div></div>
{process(L)}
{services_block(L, ui['about_svc_h2'], ui['about_svc_p'])}</main>
{footer(L)}'''
    return head(L, path, k['title'], k['desc'], graph) + body


def page_faq(L):
    c = L['code']; m = S[c]; ui = m.UI; f = m.FAQ; path = 'faq/'
    trail = [(ui['home'], ''), (ui['nav_faq'], path)]
    allq = [q for g in f['groups'] for q in g['items']]
    graph = [business_node(L), crumbs_node(L, trail), faq_node(allq)]
    groups = ''.join(f'<section class="mt" style="margin-top:36px"><h2>{E(g["h2"])}</h2>{faq_html(g["items"])}</section>' for g in f['groups'])
    body = f'''{header(L, path)}
<main id="main">{phero(L, trail, f['h1'], f['lead'], m.HOME['wa'], 'faq-hero')}
<div class="page"><div class="wrap" style="max-width:860px">{groups}</div></div>
{band(L, m.HOME['band_h2'], m.HOME['band_p'], m.HOME['wa'], 'band')}</main>
{footer(L)}'''
    return head(L, path, f['title'], f['desc'], graph) + body


def page_articles(L):
    c = L['code']; m = S[c]; ui = m.UI; a = m.ARTICLES; path = 'articles/'
    trail = [(ui['home'], ''), (ui['articles'], path)]
    graph = [business_node(L), crumbs_node(L, trail), {'@type': 'CollectionPage', 'name': a['h1'], 'url': absu(I18N.page_path(L, path))}]
    body = f'''{header(L, path)}
<main id="main">{phero(L, trail, a['h1'], a['lead'])}
<div class="page"><div class="wrap"><div class="empty"><p>{E(a['empty'])}</p><div class="mt">{cta_row(L, m.HOME['wa'], 'articles')}</div>
<p class="mt"><a class="textlink" href="{lp(L, 'services/')}">{E(ui['all_services'])}{ico('chev')}</a></p></div></div></div></main>
{footer(L)}'''
    return head(L, path, a['title'], a['desc'], graph) + body


UPDATED = {'en': '4 December 2026', 'ms': '4 Disember 2026', 'zh': '2026年12月4日'}


def page_privacy(L):
    c = L['code']; m = S[c]; path = I18N.PRIVACY_PATH
    facts = {'name': FACTS['name'], 'address': FACTS['address_line'], 'wa_display': FACTS['whatsapp_display'], 'wa_link': f'https://wa.me/{FACTS["whatsapp"]}',
             'tel_display': FACTS['phone_display'], 'tel_link': f'tel:{FACTS["phone_e164"]}', 'email': FACTS.get('email', ''), 'extras': ['maps'], 'updated': UPDATED[c]}
    body = f'''{header(L, path)}
<main id="main"><div class="page"><div class="wrap"><article class="prose">{PV.render_main(c, 'my', facts)}</article></div></div></main>
{footer(L)}'''
    return head(L, path, m.PRIVACY['title'], m.PRIVACY['desc'], [business_node(L)]) + body


def page_404():
    L = I18N.DEFAULT; m = S['en']; n = m.NOT_FOUND
    body = f'''{header(L, '')}
<main id="main"><section class="phero"><div class="wrap"><h1>{E(n['h1'])}</h1><p class="lead">{E(n['p'])}</p><div class="on-blue">{cta_row(L, m.HOME['wa'], 'hero')}</div></div></section>
<div class="page"><div class="wrap">{sheet(L, MAKES)}</div></div></main>
{footer(L)}'''
    return head(L, '', n['title'], n['p'], [business_node(L)]).replace(golive.head_tags(CFG, '', 'en'), '') + body


# ---------------------------------------------------------------- gates
def check_keys():
    bad = []
    en = S['en']
    names = ['UI', 'PHOTOS', 'PROCESS', 'HOME', 'SERVICES', 'SERVICES_HUB', 'WORK', 'AREAS', 'AREAS_HUB', 'ABOUT', 'CONTACT', 'FAQ', 'ARTICLES', 'PRIVACY', 'NOT_FOUND', 'SCHEMA', 'LLMS']
    for c, m in S.items():
        for n in names:
            if not hasattr(m, n):
                bad.append(f'{c}: missing {n}'); continue
            ev, mv = getattr(en, n), getattr(m, n)
            if isinstance(ev, dict) and set(ev) - set(mv):
                bad.append(f'{c}: {n} missing {sorted(set(ev) - set(mv))}')
        if [s['slug'] for s in m.SERVICES] != SLUGS:
            bad.append(f'{c}: service slugs differ')
        if [a['slug'] for a in m.AREAS] != AREAS:
            bad.append(f'{c}: area slugs differ')
        for s in m.SERVICES:
            if set(SVC['en'][s['slug']]) - set(s):
                bad.append(f'{c}: service {s["slug"]} missing {sorted(set(SVC["en"][s["slug"]]) - set(s))}')
    for s in en.SERVICES:
        for p in s['photos']:
            if p not in en.PHOTOS:
                bad.append(f'photo {p} has no caption')
    if bad:
        raise SystemExit('KEY CHECK FAILED:\n' + '\n'.join(bad))


def words(h):
    t = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', h, flags=re.S)
    t = re.sub(r'<header.*?</header>|<footer.*?</footer>|<div class="dock".*?</div>', ' ', t, flags=re.S)
    return len(re.sub(r'<[^>]+>', ' ', t).split())


def main():
    check_keys()
    if os.path.isdir(DIST):
        shutil.rmtree(DIST)
    os.makedirs(DIST)
    for d in ('fonts', 'img'):
        shutil.copytree(os.path.join(HERE, d), os.path.join(DIST, d), ignore=shutil.ignore_patterns('*-src*', '*.json'))
    shutil.copy(os.path.join(HERE, 'site.css'), DIST)
    shutil.copy(os.path.join(HERE, 'site.js'), DIST)
    cta = open('/mnt/project-files/templates/new-site-starter/p1-cta.js').read().replace("var SITE='SLUG'", f"var SITE='{CFG.slug}'")
    cta = re.sub(r'^/\*.*?\*/\s*', '/* tap counter */\n', cta, count=1, flags=re.S)  # white label: drop template header comment
    assert f"var SITE='{CFG.slug}'" in cta
    open(os.path.join(DIST, 'p1-cta.js'), 'w').write(cta)
    V.update(css=vhash(os.path.join(DIST, 'site.css')), js=vhash(os.path.join(DIST, 'site.js')), cta=vhash(os.path.join(DIST, 'p1-cta.js')),
             fav=vhash(os.path.join(DIST, 'img/favicon-32.png')), touch=vhash(os.path.join(DIST, 'img/apple-touch-icon.png')),
             logo=vhash(os.path.join(DIST, 'img/logo-96.webp')))
    built = {}
    for L in LANGS:
        for p in PAGES:
            if p == '':
                h = page_home(L)
            elif p == 'services/':
                h = page_services_hub(L)
            elif p.rstrip('/') in SLUGS:
                h = page_service(L, p.rstrip('/'))
            elif p == 'our-work/':
                h = page_work(L)
            elif p == 'areas/':
                h = page_areas_hub(L)
            elif p.startswith('areas/'):
                h = page_area(L, p.split('/')[1])
            elif p == 'about/':
                h = page_about(L)
            elif p == 'contact/':
                h = page_contact(L)
            elif p == 'faq/':
                h = page_faq(L)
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
    llms = golive.llms_header(CFG, FACTS['name'] + ', Bentong, Pahang', S['en'].LLMS['summary'])
    for L in LANGS:
        llms += f"\n## {L['name']}\n"
        for p in PAGES:
            sp = I18N.page_path(L, p)
            t = re.search(r'<title>(.*?)</title>', built[sp]).group(1)
            llms += f'- [{html.unescape(t)}]({absu(sp)})\n'
    open(os.path.join(DIST, 'llms.txt'), 'w').write(llms)
    area_pkg = {'client_id': CFG.slug, 'country': 'MY', 'domain': FACTS.get('future_live_domain', ''), 'translations_required': True,
                'business': {'name': FACTS['name'], 'address': FACTS['street'], 'town': FACTS['city'], 'state': FACTS['state'], 'schema_type': 'AutoRepair'},
                'pages': [{'slug': a['slug'], 'url_path': 'areas/' + a['slug'] + '/', 'service': 'Continental car servicing and repair', 'area': a['area'], 'distance_km': a['distance_km'],
                           'title': a['title'], 'meta_description': a['desc'], 'h1': a['h1'], 'intro': a['intro'], 'directions': a['directions'],
                           'services_offered': [SVC['en'][s]['name'] for s in MAKES], 'whatsapp_text': a['wa'],
                           'translations': {L['code']: {'h1': AREA[L['code']][a['slug']]['h1']} for L in LANGS[1:]}} for a in S['en'].AREAS]}
    json.dump(area_pkg, open(os.path.join(HERE, 'area-pages.json'), 'w'), ensure_ascii=False, indent=1)
    probs = I18N.check_twins(set(built)) + I18N.check_privacy(set(built), built)
    for sp, h in built.items():
        if h.count('<h1') != 1:
            probs.append(f'/{sp}: {h.count("<h1")} h1')
        t = re.search(r'<title>(.*?)</title>', h).group(1)
        if len(html.unescape(t)) > 60 and not sp.startswith('zh/'):
            probs.append(f'/{sp}: title {len(html.unescape(t))} chars')
    if probs:
        raise SystemExit('GATE FAILED:\n' + '\n'.join(probs))
    thin = sorted((words(h), sp) for sp, h in built.items() if not sp.startswith(('ms/', 'zh/')))
    print(f'built {len(built)} pages + 404 into {os.path.abspath(DIST)}')
    print('EN word counts (lowest first):', ', '.join(f'/{sp} {n}' for n, sp in thin[:8]))


if __name__ == '__main__':
    main()
