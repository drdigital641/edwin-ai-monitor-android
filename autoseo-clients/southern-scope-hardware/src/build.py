#!/usr/bin/env python3
"""Southern Scope Hardware Sdn. Bhd. (Taman Johor Jaya, JB) AutoSEO preview build, 4 Dec 2026.

Concept: a wall of steel parts drawers with a tape-measure strip. Copy: content_en.json written once in English;
content_ms.json / content_zh.json are cheap translations with the same keys (Rule 6). Facts: facts.json only.
No WhatsApp number is verified, so Call is the primary CTA (wa slot appears only once facts.json has one).
Go-live: site.json via autoseo-template/golive (one switch, OFF). Preview noindex comes from the preview-host
.htaccess header, never a per-page tag. Run: python3 build.py  -> ../dist/
"""
import hashlib, html, json, os, re, shutil, sys, urllib.parse
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
TPL = '/mnt/project-files/autoseo-template'
sys.path[:0] = [TPL, TPL + '/golive', TPL + '/privacy']
import autoseo_i18n as I18N  # noqa: E402
import golive  # noqa: E402
import privacy_page as PV  # noqa: E402

DIST = os.environ.get('SSH_DIST') or os.path.join(HERE, '..', 'dist')
FACTS = json.load(open(os.path.join(HERE, 'facts.json')))
CFG = golive.load(os.path.join(HERE, 'site.json'))
P = CFG.base_path
LANGS = I18N.build_langs(True)
TODAY = date.today().isoformat()
E = html.escape
C = {L['code']: json.load(open(os.path.join(HERE, f'content_{L["code"]}.json'), encoding='utf-8')) for L in LANGS}
SVC_SLUGS = [s['slug'] for s in C['en']['services']]
AREA_SLUGS = [a['slug'] for a in C['en']['areas']]
PAGES = [''] + [s + '/' for s in SVC_SLUGS] + ['areas/'] + ['areas/' + a + '/' for a in AREA_SLUGS] + ['about/', 'faq/', 'contact/', I18N.PRIVACY_PATH]
V = {}
DAYS = ['mon', 'tue', 'wed', 'thu', 'fri', 'sat', 'sun']


def u(p=''):
    return P + '/' + p


def lp(L, p=''):
    return u(I18N.page_path(L, p))


def absu(p=''):
    return CFG.canon(p)


def svc(L, slug):
    return next(s for s in C[L['code']]['services'] if s['slug'] == slug)


def area(L, slug):
    return next(a for a in C[L['code']]['areas'] if a['slug'] == slug)


# ---------------------------------------------------------------- icons (one authored set, 1.75 stroke)
ICONS = {
    'phone': '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
    'pin': '<path d="M12 21s-7-6.2-7-12a7 7 0 0 1 14 0c0 5.8-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/>',
    'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    'menu': '<path d="M4 7h16M4 12h16M4 17h16"/>',
    'chev': '<path d="M9 6l6 6-6 6"/>',
    'plus': '<path d="M12 5v14M5 12h14"/>',
    'check': '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    'nav': '<path d="M3 11l18-8-8 18-2-8z"/>',
    'wa': '<path d="M4 20l1.3-4A8 8 0 1 1 8 18.7z"/><path d="M9 9.5c.3 2 2.5 4.2 4.5 4.5l1.2-1.2 1.8.8-.3 1.6c-3.5.5-8-4-7.5-7.5l1.6-.3.8 1.8z"/>',
}
SPRITE = ('<svg width="0" height="0" style="position:absolute" aria-hidden="true">' +
          ''.join(f'<symbol id="i-{k}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">{v}</symbol>' for k, v in ICONS.items()) + '</svg>')


def ico(n):
    return f'<svg class="ic" aria-hidden="true"><use href="#i-{n}"/></svg>'


# ---------------------------------------------------------------- CTAs (tracked by p1-cta.js; data-ref per placement)
def call(L, ref, cls='btn btn-call', label=None):
    ui = C[L['code']]['ui']
    return (f'<a class="{cls}" href="tel:{FACTS["phone_e164"]}" data-cta="call" data-ref="{ref}" aria-label="{E(ui["call_aria"])}">'
            f'{ico("phone")}<span>{E(label or ui["call"])}</span></a>')


def wa(L, ref, text, cls='btn btn-wa'):
    if not FACTS.get('whatsapp'):
        return ''
    href = f'https://wa.me/{FACTS["whatsapp"]}?text=' + urllib.parse.quote(text)
    return f'<a class="{cls}" href="{href}" target="_blank" rel="noopener" data-cta="whatsapp" data-ref="{ref}">{ico("wa")}<span>WhatsApp</span></a>'


def maps_url():
    return 'https://www.google.com/maps/search/?api=1&query=' + urllib.parse.quote(FACTS['maps_query'])


def waze_url():
    return 'https://waze.com/ul?q=' + urllib.parse.quote(FACTS['address_line']) + '&navigate=yes'


def dir_btns(L, ref):
    ui = C[L['code']]['ui']
    return (f'<div class="dirs"><a class="btn btn-line" href="{maps_url()}" target="_blank" rel="noopener" data-cta="map" data-ref="{ref}">{ico("pin")}<span>{E(ui["map"])}</span></a>'
            f'<a class="btn btn-line" href="{waze_url()}" target="_blank" rel="noopener" data-cta="map" data-ref="{ref}-waze">{ico("nav")}<span>{E(ui["waze"])}</span></a></div>')


def cta_band(L, ref):
    ui = C[L['code']]['ui']
    return (f'<section class="band-call"><div class="wrap"><div class="tag-card"><h2>{E(ui["cta_h2"])}</h2><p>{E(ui["cta_p"])}</p>'
            f'<div class="ctas">{call(L, ref)}{wa(L, ref + "-wa", ui["cta_h2"])}</div></div></div></section>')


# ---------------------------------------------------------------- schema
def biz(L):
    c = L['code']
    spec = []
    for d in DAYS:
        h = FACTS['hours'][d]
        if h:
            spec.append({'@type': 'OpeningHoursSpecification', 'dayOfWeek': 'https://schema.org/' + C['en']['ui']['days'][d], 'opens': h[0], 'closes': h[1]})
    return {
        '@type': 'HardwareStore', '@id': golive.jsonld_id(CFG), 'name': FACTS['name'], 'alternateName': FACTS['short'],
        'description': C[c]['home']['desc'], 'url': absu(I18N.page_path(L, '')), 'telephone': FACTS['phone_e164'],
        'image': [CFG.og_image(), absu('photos/shopfront-1024.webp'), absu('photos/shophouse-1200.webp')],
        'address': {'@type': 'PostalAddress', 'streetAddress': FACTS['street'], 'postalCode': FACTS['postcode'],
                    'addressLocality': FACTS['city'], 'addressRegion': FACTS['state'], 'addressCountry': FACTS['country']},
        'openingHoursSpecification': spec, 'hasMap': maps_url(),
        'areaServed': [{'@type': 'Place', 'name': a['area']} for a in C['en']['areas']],
    }   # geo, priceRange, aggregateRating, review, logo: omitted (not verified / never invented)


def faq_node(items):
    return {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': f['q'], 'acceptedAnswer': {'@type': 'Answer', 'text': f['a']}} for f in items]}


def crumbs_node(L, trail):
    return {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': absu(I18N.page_path(L, p))} for i, (n, p) in enumerate(trail)]}


def webpage(L, path, name):
    return {'@type': 'WebPage', '@id': absu(I18N.page_path(L, path)) + '#page', 'url': absu(I18N.page_path(L, path)), 'name': name,
            'inLanguage': L['hreflang'], 'about': {'@id': golive.jsonld_id(CFG)}, 'dateModified': TODAY}


def ld(graph):
    return '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False).replace('</', '<\\/') + '</script>'


# ---------------------------------------------------------------- shared layout
def head(L, path, title, desc, graph):
    tags = golive.head_tags(CFG, path, L['code'])
    zh = f'<style>html[lang="zh-Hans"] body{{font-family:"Public Sans","PingFang SC","Noto Sans SC","Microsoft YaHei",sans-serif}}</style>\n' if L['code'] == 'zh' else ''
    return f'''<!doctype html>
<html lang="{L['hreflang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="theme-color" content="#E6D8BC">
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
<link rel="preload" href="{u('fonts/ssec-800.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{u('site.css')}?v={V['css']}">
{zh}{ld(graph)}
</head>
<body>
<a class="skip" href="#main">{E(C[L['code']]['ui']['skip'])}</a>
{SPRITE}
<div class="tape" aria-hidden="true"></div>'''


def header(L, path):
    ui = C[L['code']]['ui']
    sw = I18N.switcher(u, path, L, ui['lang_aria'])
    nav = [('tools/', ui['nav_tools']), ('machinery/', ui['nav_machinery']), ('hardware/', ui['nav_hardware']), ('areas/', ui['nav_areas']), ('about/', ui['nav_about']), ('faq/', ui['nav_faq']), ('contact/', ui['nav_contact'])]
    cur = lambda p: ' aria-current="page"' if p == path else ''
    navh = ''.join(f'<a href="{lp(L, p)}"{cur(p)}>{E(t)}</a>' for p, t in nav)
    return f'''<header class="hd" data-ref="header"><div class="wrap hd-in">
<a class="brand" href="{lp(L, '')}"><b>Southern Scope</b><small>Hardware Sdn. Bhd.</small></a>
<nav class="nav" aria-label="{E(ui['menu'])}">{navh}</nav>
{sw}
{call(L, 'nav', 'btn btn-call btn-sm', ui['call_short'])}
<details class="menu"><summary aria-label="{E(ui['menu'])}">{ico('menu')}</summary><div class="sheet"><nav aria-label="{E(ui['menu'])}">{navh}</nav>{sw}</div></details>
</div></header>
<main id="main">'''


def hours_rows(L):
    ui = C[L['code']]['ui']
    out = []
    for d in DAYS:
        h = FACTS['hours'][d]
        t = f'{h[0]} – {h[1]}' if h else ui['closed']
        out.append(f'<tr data-day="{d}"><th scope="row">{E(ui["days"][d])}</th><td class="tnum">{E(t)}</td></tr>')
    return '<table class="hours">' + ''.join(out) + '</table>'


def status_tag(L):
    ui = C[L['code']]['ui']
    data = E(json.dumps({'h': FACTS['hours'], 'open': ui['open_now'], 'closed': ui['closed_now'], 'closes': ui['closes'], 'opens': ui['opens'],
                         'today': ui['today'], 'tomorrow': ui['tomorrow'], 'days': ui['days']}, ensure_ascii=False))
    return f'<p class="status" data-status="{data}">{ico("clock")}<span>{E(ui["days"]["mon"])}–{E(ui["days"]["fri"])} 09:00–17:00</span></p>'


def footer(L):
    c = L['code']; ui = C[c]['ui']
    shop = ''.join(f'<li><a href="{lp(L, s["slug"] + "/")}">{E(s["name"])}</a></li>' for s in C[c]['services'])
    site = ''.join(f'<li><a href="{lp(L, p)}">{E(t)}</a></li>' for p, t in [('', ui['home']), ('areas/', ui['nav_areas']), ('about/', ui['nav_about']), ('faq/', ui['nav_faq']), ('contact/', ui['nav_contact'])])
    return f'''</main>
<footer class="ft" data-ref="footer"><div class="wrap">
<div class="ft-grid">
<div class="ft-id"><p class="ft-name">Southern Scope Hardware Sdn. Bhd.</p><p>{E(ui['footer_line'])}</p>
<dl><dt>{E(ui['address_label'])}</dt><dd>{E(FACTS['address_line'])}<br><a href="{maps_url()}" target="_blank" rel="noopener" data-cta="map" data-ref="footer">{E(ui['map'])}</a></dd>
<dt>{E(ui['phone_label'])}</dt><dd><a href="tel:{FACTS['phone_e164']}" data-cta="call" data-ref="footer-call">{E(FACTS['phone_display'])}</a></dd></dl></div>
<div><h2>{E(ui['footer_shop'])}</h2><ul>{shop}</ul></div>
<div><h2>{E(ui['footer_site'])}</h2><ul>{site}<li>{I18N.privacy_link(u, L)}</li></ul></div>
<div><h2>{E(ui['hours_h'])}</h2>{hours_rows(L)}</div>
</div>
<p class="ft-copy">© {date.today().year} Southern Scope Hardware Sdn. Bhd.</p>
</div></footer>
<div class="dock" data-ref="sticky-dock">{call(L, 'sticky-dock', 'btn btn-call')}{wa(L, 'sticky-dock-wa', C[c]['home']['h1'])}<a class="btn btn-line dock-map" href="{maps_url()}" target="_blank" rel="noopener" data-cta="map" data-ref="sticky-dock-map" aria-label="{E(ui['map'])}">{ico('pin')}</a></div>
<script src="{u('site.js')}?v={V['js']}" defer></script>
<script src="{u('p1-cta.js')}?v={V['cta']}" defer></script>
</body>
</html>
'''


def crumbs(L, trail):
    parts = [f'<a href="{lp(L, p)}">{E(n)}</a>' for n, p in trail[:-1]] + [f'<span aria-current="page">{E(trail[-1][0])}</span>']
    return f'<nav class="crumbs" aria-label="{E(C[L["code"]]["ui"]["breadcrumb"])}">' + '<span class="sl">/</span>'.join(parts) + '</nav>'


def faq_html(items):
    return '<div class="faq">' + ''.join(f'<details><summary><span>{E(f["q"])}</span>{ico("plus")}</summary><p>{E(f["a"])}</p></details>' for f in items) + '</div>'


def ticks(items):
    return '<ul class="ticks">' + ''.join(f'<li>{ico("check")}<span>{E(t)}</span></li>' for t in items) + '</ul>'


# ---------------------------------------------------------------- drawer graphics (authored SVG, no photos passed off as the shop)
GLYPH = {
    'tools': '<path d="M14 52l22-22m4-4a9 9 0 0 1 12-12l-6 6 2 4 4 2 6-6a9 9 0 0 1-12 12z" /><path d="M50 50l-8-8m-4 4l8 8a3 3 0 0 0 4-4"/>',
    'machinery': '<circle cx="32" cy="34" r="12"/><circle cx="32" cy="34" r="4"/><path d="M32 16v6M32 46v6M14 34h6M44 34h6M19 21l4 4M41 43l4 4M45 21l-4 4M23 43l-4 4"/>',
    'hardware': '<path d="M22 14h20M26 14v8h12v-8M30 22v28l2 4 2-4V22"/><path d="M30 28h4M30 34h4M30 40h4"/>',
}


def glyph(slug, size=64):
    return f'<svg class="gl" viewBox="0 0 64 64" width="{size}" height="{size}" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">{GLYPH[slug]}</svg>'


def cabinet(L):
    labels = {s['slug']: s['drawer'] for s in C[L['code']]['services']}
    rows = [('tools', 'machinery'), ('hardware', None), (None, 'tools2')]
    cells = []
    y = 18
    lab = [labels['tools'], labels['machinery'], labels['hardware'], '', '', '']
    i = 0
    for r in range(3):
        x = 18
        for col in range(2):
            t = lab[i]; i += 1
            cls = 'dr' + (' dr-lab' if t else '')
            txt = f'<rect x="{x+44}" y="{y+16}" width="80" height="26" rx="2" class="card"/><text x="{x+84}" y="{y+35}" text-anchor="middle" class="lt">{E(t.upper() if L["code"] != "zh" else t)}</text>' if t else f'<rect x="{x+54}" y="{y+20}" width="60" height="18" rx="2" class="card blank"/>'
            cells.append(f'<g class="{cls}" style="--d:{i}"><rect x="{x}" y="{y}" width="168" height="84" rx="6" class="face"/>{txt}<rect x="{x+59}" y="{y+56}" width="50" height="10" rx="5" class="pull"/></g>')
            x += 180
        y += 96
    return (f'<svg class="cab" viewBox="0 0 372 312" role="img" aria-label="Drawn parts-drawer cabinet"><rect x="4" y="4" width="364" height="304" rx="12" class="body"/>'
            + ''.join(cells) + '</svg>')


PHOTOS = {'shopfront': ((480, 234), (800, 391), (1024, 500)), 'shophouse': ((480, 240), (800, 400), (1200, 600))}


def pic(L, name, eager=False, cls='photo'):
    ui = C[L['code']]['ui']
    sz = PHOTOS[name]
    srcset = ', '.join(f"{u('photos/' + name + '-' + str(w) + '.webp')} {w}w" for w, h in sz)
    w, h = sz[-1]
    alt = ui['alt_front'] if name == 'shopfront' else ui['alt_house']
    cap = ui['cap_front'] if name == 'shopfront' else ui['cap_house']
    load = 'fetchpriority="high" loading="eager"' if eager else 'loading="lazy"'
    return (f'<figure class="{cls}"><img src="{u("photos/" + name + "-" + str(sz[1][0]) + ".webp")}" srcset="{srcset}" sizes="(min-width: 900px) 520px, 100vw" '
            f'width="{w}" height="{h}" alt="{E(alt)}" {load} decoding="async"><figcaption>{E(cap)}</figcaption></figure>')


# ---------------------------------------------------------------- pages
def page_home(L):
    c = L['code']; m = C[c]['home']; ui = C[c]['ui']
    graph = [biz(L), webpage(L, '', m['title']), {'@type': 'WebSite', '@id': absu('') + '#site', 'name': FACTS['short'], 'url': absu(I18N.page_path(L, '')), 'inLanguage': L['hreflang']}, faq_node(m['faq'])]
    drawers = ''.join(
        f'<a class="drawer" href="{lp(L, s["slug"] + "/")}"><span class="dl">{glyph(s["slug"], 44)}<b>{E(s["drawer"])}</b></span>'
        f'<span class="dt"><span class="dn">{E(s["name"])}</span><span class="ds">{E(s["short"])}</span></span><span class="handle" aria-hidden="true"></span></a>'
        for s in C[c]['services'])
    board = ''.join(f'<li><span class="n tnum">{i + 1}</span><span>{E(t)}</span></li>' for i, t in enumerate(m['board_items']))
    areas = ''.join(f'<a href="{lp(L, "areas/" + a["slug"] + "/")}">{E(a["area"])}</a>' for a in C[c]['areas'])
    body = f'''
<section class="hero"><div class="wrap hero-in">
<div class="hero-txt">
<h1>{E(m['h1'])}</h1>
<p class="line">{E(m['line'])}</p>
{status_tag(L)}
<div class="ctas" data-hero-cta>{call(L, 'hero')}{wa(L, 'hero-wa', m['h1'])}<a class="btn btn-line" href="{maps_url()}" target="_blank" rel="noopener" data-cta="map" data-ref="hero-map">{ico('pin')}<span>{E(ui['map'])}</span></a></div>
<p class="addr">{ico('pin')}<span>{E(FACTS['address_line'])}</span></p>
</div>
<div class="hero-art">{pic(L, "shopfront", eager=True)}</div>
</div></section>
<section class="sec drawers-sec"><div class="wrap">
<h2>{E(m['drawers_h2'])}</h2><p class="lede">{E(m['drawers_p'])}</p>
<div class="drawers">{drawers}</div>
</div></section>
<section class="sec board-sec"><div class="wrap split">
<div><h2>{E(m['board_h2'])}</h2><ol class="board">{board}</ol></div>
<div class="hours-card" id="hours"><h2>{E(ui['hours_h'])}</h2>{status_tag(L)}{hours_rows(L)}<p class="small">{E(ui['hours_note'])}</p></div>
</div></section>
<section class="sec why-sec"><div class="wrap narrow"><h2>{E(m['why_h2'])}</h2>{''.join(f'<p>{E(p)}</p>' for p in m['why_paras'])}</div></section>
<section class="sec visit-sec"><div class="wrap split">
<div><h2>{E(m['visit_h2'])}</h2>{pic(L, 'shophouse')}<p class="big-addr">{E(m['visit_p'])}</p>{dir_btns(L, 'home-visit')}</div>
<div><h2>{E(m['areas_h2'])}</h2><p>{E(m['areas_p'])}</p><div class="chips">{areas}</div></div>
</div></section>
<section class="sec"><div class="wrap narrow"><h2>{E(ui['faq_h'])}</h2>{faq_html(m['faq'])}</div></section>
{cta_band(L, 'home-band')}'''
    return head(L, '', m['title'], m['desc'], graph) + header(L, '') + body + footer(L)


def page_service(L, slug):
    c = L['code']; s = svc(L, slug); ui = C[c]['ui']
    trail = [(ui['home'], ''), (s['name'], slug + '/')]
    graph = [biz(L), webpage(L, slug + '/', s['title']), crumbs_node(L, trail), faq_node(s['faq']),
             {'@type': 'Service', 'name': s['name'], 'serviceType': s['name'], 'provider': {'@id': golive.jsonld_id(CFG)}, 'areaServed': {'@type': 'City', 'name': 'Johor Bahru'}, 'url': absu(I18N.page_path(L, slug + '/'))}]
    secs = ''
    for i, sec in enumerate(s['sections']):
        secs += f'<section class="txt-block"><h2>{E(sec["h2"])}</h2>' + ''.join(f'<p>{E(p)}</p>' for p in sec['paras']) + (ticks(sec['list']) if sec.get('list') else '') + '</section>'
        if i == 0:
            secs += f'<div class="inline-call"><p>{E(ui["cta_p"])}</p>{call(L, slug + "-inline")}</div>'
    if slug == 'tools':
        secs = f'<section class="txt-block"><h2>{E(ui["toptul_h"])}</h2>{pic(L, "shopfront")}<p>{E(ui["toptul_p"])}</p></section>' + secs
    others = ''.join(f'<li><a href="{lp(L, o["slug"] + "/")}">{glyph(o["slug"], 28)}<span>{E(o["name"])}</span>{ico("chev")}</a></li>' for o in C[c]['services'] if o['slug'] != slug)
    body = f'''
<section class="phead"><div class="wrap">{crumbs(L, trail)}
<div class="phead-in"><div class="plabel">{glyph(slug, 56)}<b>{E(s['drawer'])}</b></div>
<div><h1>{E(s['h1'])}</h1><p class="lede">{E(s['lead'])}</p>{status_tag(L)}<div class="ctas">{call(L, slug + '-top')}{wa(L, slug + '-top-wa', s['h1'])}</div></div></div>
</div></section>
<div class="wrap cols">
<article class="main-col">{secs}
<section class="txt-block"><h2>{E(ui['faq_h'])}</h2>{faq_html(s['faq'])}</section>
</article>
<aside class="side">
<div class="tag-card bring"><h2>{E(s['bring_h2'])}</h2>{ticks(s['bring'])}{call(L, slug + '-side')}</div>
<div class="side-box"><h2>{E(ui['related'])}</h2><ul class="links">{others}<li><a href="{lp(L, 'contact/')}">{ico('clock')}<span>{E(ui['hours_h'])}</span>{ico('chev')}</a></li></ul></div>
</aside>
</div>
{cta_band(L, slug + '-band')}'''
    return head(L, slug + '/', s['title'], s['desc'], graph) + header(L, slug + '/') + body + footer(L)


def page_areas_hub(L):
    c = L['code']; m = C[c]['areas_hub']; ui = C[c]['ui']
    trail = [(ui['home'], ''), (ui['nav_areas'], 'areas/')]
    rows = ''.join(f'<li><a href="{lp(L, "areas/" + a["slug"] + "/")}"><b>{E(a["area"])}</b><span>{E(a["intro"])}</span>{ico("chev")}</a></li>' for a in C[c]['areas'])
    graph = [biz(L), webpage(L, 'areas/', m['title']), crumbs_node(L, trail)]
    body = f'''<section class="phead"><div class="wrap">{crumbs(L, trail)}<h1>{E(m['h1'])}</h1><p class="lede">{E(m['lead'])}</p>
<p class="addr">{ico('pin')}<span>{E(FACTS['address_line'])}</span></p></div></section>
<section class="sec"><div class="wrap"><ul class="area-list">{rows}</ul>{dir_btns(L, 'areas-hub')}</div></section>{cta_band(L, 'areas-band')}'''
    return head(L, 'areas/', m['title'], m['desc'], graph) + header(L, 'areas/') + body + footer(L)


def page_area(L, slug):
    c = L['code']; a = area(L, slug); ui = C[c]['ui']
    trail = [(ui['home'], ''), (ui['nav_areas'], 'areas/'), (a['area'], f'areas/{slug}/')]
    graph = [biz(L), webpage(L, f'areas/{slug}/', a['title']), crumbs_node(L, trail)]
    svcs = ''.join(f'<li><a href="{lp(L, s["slug"] + "/")}">{glyph(s["slug"], 28)}<span><b>{E(s["name"])}</b><small>{E(s["short"])}</small></span>{ico("chev")}</a></li>' for s in C[c]['services'])
    near = ''.join(f'<a href="{lp(L, "areas/" + o["slug"] + "/")}">{E(o["area"])}</a>' for o in C[c]['areas'] if o['slug'] != slug)
    body = f'''<section class="phead"><div class="wrap">{crumbs(L, trail)}<h1>{E(a['h1'])}</h1><p class="lede">{E(a['intro'])}</p>{status_tag(L)}
<div class="ctas">{call(L, 'area-' + slug)}{wa(L, 'area-' + slug + '-wa', a['h1'])}</div></div></section>
<div class="wrap cols"><article class="main-col">
<section class="txt-block"><h2>{E(ui['area_services_h'])}</h2><ul class="links svc-links">{svcs}</ul></section>
<section class="txt-block"><h2>{E(ui['area_route_h'])}</h2>{pic(L, 'shopfront')}<p>{E(a['route'])}</p><p class="big-addr">{E(FACTS['address_line'])}</p>{dir_btns(L, 'area-' + slug)}</section>
<section class="txt-block"><h2>{E(ui['area_tips_h'])}</h2><p>{E(a['tip'])}</p></section>
</article><aside class="side"><div class="hours-card"><h2>{E(ui['hours_h'])}</h2>{hours_rows(L)}<p class="small">{E(ui['hours_note'])}</p></div>
<div class="side-box"><h2>{E(ui['nav_areas'])}</h2><div class="chips">{near}</div></div></aside></div>{cta_band(L, 'area-' + slug + '-band')}'''
    return head(L, f'areas/{slug}/', a['title'], a['desc'], graph) + header(L, f'areas/{slug}/') + body + footer(L)


def page_about(L):
    c = L['code']; m = C[c]['about']; ui = C[c]['ui']
    trail = [(ui['home'], ''), (ui['nav_about'], 'about/')]
    facts = ''.join(f'<tr><th scope="row">{E(k)}</th><td>{E(v)}</td></tr>' for k, v in m['facts'])
    graph = [biz(L), {**webpage(L, 'about/', m['title']), '@type': 'AboutPage'}, crumbs_node(L, trail)]
    body = f'''<section class="phead"><div class="wrap">{crumbs(L, trail)}<h1>{E(m['h1'])}</h1></div></section>
<div class="wrap cols"><article class="main-col">{pic(L, 'shopfront')}<section class="txt-block">{''.join(f'<p>{E(p)}</p>' for p in m['paras'])}</section>{pic(L, 'shophouse')}</article>
<aside class="side"><div class="tag-card"><h2>{E(m['facts_h2'])}</h2><table class="facts">{facts}</table><p class="small">{E(ui['updated'])}: {TODAY}</p></div></aside></div>{cta_band(L, 'about-band')}'''
    return head(L, 'about/', m['title'], m['desc'], graph) + header(L, 'about/') + body + footer(L)


def page_contact(L):
    c = L['code']; m = C[c]['contact']; ui = C[c]['ui']
    trail = [(ui['home'], ''), (ui['nav_contact'], 'contact/')]
    graph = [biz(L), {**webpage(L, 'contact/', m['title']), '@type': 'ContactPage'}, crumbs_node(L, trail)]
    body = f'''<section class="phead"><div class="wrap">{crumbs(L, trail)}<h1>{E(m['h1'])}</h1><p class="lede">{E(m['lead'])}</p></div></section>
<section class="sec"><div class="wrap split">
<div class="hours-card"><h2>{E(ui['hours_h'])}</h2>{status_tag(L)}{hours_rows(L)}<p class="small">{E(ui['hours_note'])}</p></div>
<div><h2>{E(ui['find_h'])}</h2>{pic(L, 'shopfront')}<h2>{E(ui['address_label'])}</h2><p class="big-addr">{E(FACTS['address_line'])}</p>{dir_btns(L, 'contact')}
<h2>{E(ui['phone_label'])}</h2><p class="big-tel"><a href="tel:{FACTS['phone_e164']}" data-cta="call" data-ref="contact-number" class="tnum">{E(FACTS['phone_display'])}</a></p>
<h2>{E(m['tips_h2'])}</h2>{ticks(m['tips'])}</div>
</div></section>'''
    return head(L, 'contact/', m['title'], m['desc'], graph) + header(L, 'contact/') + body + footer(L)


def page_faq(L):
    c = L['code']; m = C[c]['faq_page']; ui = C[c]['ui']
    trail = [(ui['home'], ''), (ui['nav_faq'], 'faq/')]
    allq = [q for g in m['groups'] for q in g['items']]
    graph = [biz(L), webpage(L, 'faq/', m['title']), crumbs_node(L, trail), faq_node(allq)]
    groups = ''.join(f'<section class="txt-block"><h2>{E(g["h2"])}</h2>{faq_html(g["items"])}</section>' for g in m['groups'])
    body = f'''<section class="phead"><div class="wrap">{crumbs(L, trail)}<h1>{E(m['h1'])}</h1></div></section>
<div class="wrap narrow">{groups}</div>{cta_band(L, 'faq-band')}'''
    return head(L, 'faq/', m['title'], m['desc'], graph) + header(L, 'faq/') + body + footer(L)


def page_privacy(L):
    c = L['code']; m = C[c]['privacy']
    pf = {'name': FACTS['name'], 'address': FACTS['address_line'], 'tel_link': 'tel:' + FACTS['phone_e164'], 'tel_display': FACTS['phone_display'],
          'trade': 'retail', 'updated': TODAY}
    if FACTS.get('whatsapp'):
        pf.update(wa_link='https://wa.me/' + FACTS['whatsapp'], wa_display=FACTS['whatsapp'])
    graph = [biz(L), webpage(L, I18N.PRIVACY_PATH, m['title'])]
    body = f'<section class="sec"><div class="wrap narrow prose">{PV.render_main(c, "my", pf)}</div></section>'
    return head(L, I18N.PRIVACY_PATH, m['title'], m['desc'], graph) + header(L, I18N.PRIVACY_PATH) + body + footer(L)


def page_404():
    L = I18N.lang('en'); m = C['en']['e404']; ui = C['en']['ui']
    links = ''.join(f'<li><a href="{lp(L, p)}">{E(t)}</a></li>' for p, t in [('', ui['home']), ('tools/', ui['nav_tools']), ('machinery/', ui['nav_machinery']), ('hardware/', ui['nav_hardware']), ('contact/', ui['nav_contact'])])
    h = head(L, '', m['title'], m['p'], [biz(L)]).replace('<link rel="canonical"', '<meta name="robots" content="noindex">\n<link rel="canonical"', 1)
    return h + header(L, '404') + f'<section class="sec"><div class="wrap narrow"><h1>{E(m["h1"])}</h1><p>{E(m["p"])}</p><ul class="ticks-plain">{links}</ul>{call(L, "404")}</div></section>' + footer(L)


# ---------------------------------------------------------------- assets
def vhash(p):
    return hashlib.sha1(open(p, 'rb').read()).hexdigest()[:10]


def make_images():
    from PIL import Image, ImageDraw, ImageFont
    img_dir = os.path.join(DIST, 'img'); os.makedirs(img_dir, exist_ok=True)
    os.makedirs(os.path.join(DIST, 'images'), exist_ok=True)
    fav = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#2A4553"/>'
           '<rect x="10" y="12" width="44" height="18" rx="3" fill="#E6D8BC"/><rect x="10" y="34" width="44" height="18" rx="3" fill="#E9A30F"/>'
           '<rect x="24" y="19" width="16" height="4" rx="2" fill="#1C2A31"/><rect x="24" y="41" width="16" height="4" rx="2" fill="#1C2A31"/></svg>')
    open(os.path.join(img_dir, 'favicon.svg'), 'w').write(fav)
    ttf = '/tmp/claude-0/ttf/'
    # apple touch icon (drawn, same drawer mark)
    t = Image.new('RGB', (180, 180), '#2A4553'); d = ImageDraw.Draw(t)
    d.rounded_rectangle((28, 34, 152, 84), 8, fill='#E6D8BC'); d.rounded_rectangle((28, 96, 152, 146), 8, fill='#E9A30F')
    d.rounded_rectangle((68, 54, 112, 64), 5, fill='#1C2A31'); d.rounded_rectangle((68, 116, 112, 126), 5, fill='#1C2A31')
    t.save(os.path.join(img_dir, 'apple-touch-icon.png'))
    # share image 1200x630 JPG (no photo: drawn cabinet + real facts)
    W, H = 1200, 630
    o = Image.new('RGB', (W, H), '#E6D8BC'); d = ImageDraw.Draw(o)
    for x in range(0, W, 12):   # tape strip
        d.line((x, 0, x, 14 if x % 60 else 30), fill='#1C2A31', width=2)
    d.rectangle((0, 0, W, 4), fill='#E9A30F')
    big = ImageFont.truetype(ttf + 'ssec-800.ttf', 118); mid = ImageFont.truetype(ttf + 'ps-650.ttf', 34); sm = ImageFont.truetype(ttf + 'ps-400.ttf', 30)
    d.text((64, 96), 'SOUTHERN SCOPE', font=big, fill='#1C2A31'); d.text((64, 214), 'HARDWARE', font=big, fill='#2A4553')
    d.text((66, 360), 'Hardware, tools & hardware machinery', font=mid, fill='#1C2A31')
    d.text((66, 412), '40 Jalan Bakawali 37, Taman Johor Jaya, JB', font=sm, fill='#3B4A50')
    d.rounded_rectangle((64, 480, 420, 556), 38, fill='#E9A30F'); d.text((100, 496), 'Call 07-353 1658', font=mid, fill='#1C2A31')
    x0, y0 = 760, 90
    d.rounded_rectangle((x0, y0, x0 + 380, y0 + 470), 18, fill='#2A4553')
    labels = ['TOOLS', 'MACHINERY', 'HARDWARE', '', '', '']
    lf = ImageFont.truetype(ttf + 'ssec-800.ttf', 30)
    k = 0
    for r in range(4 if False else 3):
        for cc in range(2):
            bx, by = x0 + 18 + cc * 178, y0 + 22 + r * 148
            fill = '#E9A30F' if (r == 1 and cc == 1) else '#D9CBAE'
            d.rounded_rectangle((bx, by, bx + 166, by + 130), 8, fill=fill)
            if labels[k]:
                d.rounded_rectangle((bx + 18, by + 22, bx + 148, by + 62), 3, fill='#F7F0E0')
                tw = d.textlength(labels[k], font=lf); d.text((bx + 83 - tw / 2, by + 24), labels[k], font=lf, fill='#1C2A31')
            d.rounded_rectangle((bx + 53, by + 88, bx + 113, by + 102), 7, fill='#1C2A31')
            k += 1
    shutil.copy(os.path.join(HERE, 'photos', 'og-photo.jpg'), os.path.join(DIST, 'images', 'og.jpg'))  # real shopfront (Google Maps), 1200x630


def build():
    if os.path.isdir(DIST):
        shutil.rmtree(DIST)
    os.makedirs(DIST)
    shutil.copytree(os.path.join(HERE, 'fonts'), os.path.join(DIST, 'fonts'), ignore=shutil.ignore_patterns('*.ttf'))
    shutil.copy(os.path.join(HERE, 'site.css'), DIST); shutil.copy(os.path.join(HERE, 'site.js'), DIST)
    cta = open('/mnt/project-files/templates/new-site-starter/p1-cta.js').read().replace("var SITE='SLUG'", f"var SITE='{FACTS['slug']}'")
    assert f"var SITE='{FACTS['slug']}'" in cta
    open(os.path.join(DIST, 'p1-cta.js'), 'w').write(cta)
    shutil.copytree(os.path.join(HERE, 'photos'), os.path.join(DIST, 'photos'), ignore=shutil.ignore_patterns('og-photo.jpg'))
    make_images()
    V.update(css=vhash(os.path.join(DIST, 'site.css')), js=vhash(os.path.join(DIST, 'site.js')), cta=vhash(os.path.join(DIST, 'p1-cta.js')),
             fav=vhash(os.path.join(DIST, 'img/favicon.svg')), touch=vhash(os.path.join(DIST, 'img/apple-touch-icon.png')))
    files = {}
    for L in LANGS:
        for p in PAGES:
            if p == '':
                h = page_home(L)
            elif p.rstrip('/') in SVC_SLUGS:
                h = page_service(L, p.rstrip('/'))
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
            else:
                h = page_privacy(L)
            path = I18N.page_path(L, p)
            out = os.path.join(DIST, path, 'index.html'); os.makedirs(os.path.dirname(out), exist_ok=True)
            open(out, 'w', encoding='utf-8').write(h); files[path] = h
    open(os.path.join(DIST, '404.html'), 'w', encoding='utf-8').write(page_404())
    open(os.path.join(DIST, 'sitemap.xml'), 'w').write(I18N.sitemap_xml(absu, PAGES, TODAY))
    open(os.path.join(DIST, 'robots.txt'), 'w').write(golive.robots_txt(CFG))
    llms = [golive.llms_header(CFG, FACTS['name'], C['en']['home']['desc']).rstrip(), '',
            f'- Address: {FACTS["address_line"]}', f'- Phone: {FACTS["phone_intl"]}',
            '- Hours: Mon-Fri 09:00-17:00, Sat 09:00-12:45, Sun closed', '', '## Pages']
    for L in LANGS:
        for p in PAGES:
            llms.append(f'- {absu(I18N.page_path(L, p))}')
    open(os.path.join(DIST, 'llms.txt'), 'w').write('\n'.join(llms) + '\n')
    probs = I18N.check_twins(set(files)) + I18N.check_privacy(set(files), files)
    # area gate package
    ap = {'client_id': FACTS['slug'], 'country': 'MY', 'translations_required': True, 'pages': []}
    for a in C['en']['areas']:
        ap['pages'].append({'slug': a['slug'], 'url_path': f'areas/{a["slug"]}/', 'service': 'Hardware shop', 'area': a['area'], 'distance_km': a['distance_km'],
                            'title': a['title'], 'meta_description': a['desc'], 'h1': a['h1'], 'intro': a['intro'], 'directions': a['route'],
                            'services_offered': SVC_SLUGS, 'whatsapp_text': a['h1'],
                            'translations': {c: area(I18N.lang(c), a['slug']) for c in ('ms', 'zh')}})
    json.dump(ap, open(os.path.join(HERE, 'area-pages.json'), 'w'), ensure_ascii=False, indent=1)
    print(f'built {len(files)} pages + 404 into {os.path.abspath(DIST)}')
    if probs:
        print('PROBLEMS:', *probs, sep='\n  '); sys.exit(1)


if __name__ == '__main__':
    build()
