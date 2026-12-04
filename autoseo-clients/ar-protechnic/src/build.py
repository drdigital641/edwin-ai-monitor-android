#!/usr/bin/env python3
"""AR Protechnic Sdn Bhd (Desa Tun Razak, Kuala Lumpur) AutoSEO preview build, 4 Dec 2026.

Template-first: one head, header, footer, CTA helper and schema helper render every page in every language.
Copy: content_en.py written once in English; content_ms.py / content_zh.py are cheap translations with the same
keys (Rule 6). Facts: facts.json only. Go-live: site.json via autoseo-template/golive (one switch, OFF).
WhatsApp: facts.json "whatsapp" empty = Call is the primary CTA; fill it and every CTA switches to WhatsApp first.
Run: python3 build.py   -> ../site/
"""
import hashlib, html, importlib, json, os, re, shutil, sys, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
TPL = '/mnt/project-files/autoseo-template'
sys.path[:0] = [HERE, TPL, TPL + '/golive', TPL + '/privacy']
import autoseo_i18n as I18N  # noqa: E402
import golive  # noqa: E402
import privacy_page as PV  # noqa: E402
import reviews as RV  # noqa: E402

DIST = os.environ.get('ARP_DIST') or os.path.join(HERE, '..', 'site')
FACTS = json.load(open(os.path.join(HERE, 'facts.json')))
CFG = golive.load(os.path.join(HERE, 'site.json'))
P, BASE = golive.build_base(os.path.join(HERE, 'site.json'))
LANGS = I18N.build_langs(True)   # Malaysian address: EN + BM + 中文 (Rule 6)
BUILD_DATE = '2026-12-04'
E = html.escape
WA = FACTS.get('whatsapp') or ''
UPDATED = {'en': '4 December 2026', 'ms': '4 Disember 2026', 'zh': '2026年12月4日'}

C = {L['code']: importlib.import_module('content_' + L['code']) for L in LANGS}
EN = C['en']
SVC_SLUGS = [s['slug'] for s in EN.SERVICES]
AREA_SLUGS = [a['slug'] for a in EN.AREAS]
ART_SLUGS = [a['slug'] for a in EN.ARTICLES]
IMGS = ['shopfront', 'workshop-floor', 'mercedes-line-up', 'suv-bay', 'inside-check', 'customer-car']

PAGES = ([''] + ['services/'] + ['services/' + s + '/' for s in SVC_SLUGS] + ['reviews/', 'about/', 'faq/', 'contact/']
         + ['areas/'] + ['areas/' + s + '/' for s in AREA_SLUGS] + ['articles/'] + ['articles/' + s + '/' for s in ART_SLUGS]
         + [I18N.PRIVACY_PATH])


def svc(c, slug):
    return next(s for s in C[c].SERVICES if s['slug'] == slug)


def u(p=''):
    return P + '/' + p


def lp(L, p=''):
    return u(I18N.page_path(L, p))


def absu(p=''):
    return CFG.canon(p)


def vhash(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()[:8]


V = {}


def pic(name, alt, sizes='(min-width: 960px) 560px, 100vw', eager=False, cls=''):
    load = 'fetchpriority="high" decoding="async"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ''
    return (f'<img{c} src="{u(f"images/p/{name}-960.webp")}" srcset="{u(f"images/p/{name}-480.webp")} 480w, {u(f"images/p/{name}-960.webp")} 960w" '
            f'sizes="{sizes}" width="960" height="640" alt="{E(alt)}" {load}>')


def art_img(slug, alt, eager=False, sizes='(min-width: 960px) 560px, 100vw'):
    load = 'fetchpriority="high" decoding="async"' if eager else 'loading="lazy" decoding="async"'
    return f'<img src="{u(f"images/articles/{slug}.webp")}?v={V["art_" + slug]}" sizes="{sizes}" width="1200" height="800" alt="{E(alt)}" {load}>'


def figure(c, name, alt, eager=False, cls='shot'):
    return f'<figure class="{cls}">{pic(name, alt, eager=eager)}<figcaption>{E(C[c].UI["illustrative"])}</figcaption></figure>'


SPRITE = '''<svg class="sprite" aria-hidden="true" focusable="false"><defs>
<symbol id="i-scan" viewBox="0 0 24 24"><rect x="3" y="5" width="13" height="10" rx="1.6"/><path d="M1.5 18h16M16 10h3.5a2 2 0 0 1 2 2v4"/><path d="M5.5 11.5l2-2.5 2 3 2-4 1.5 3.5"/></symbol>
<symbol id="i-wrench" viewBox="0 0 24 24"><path d="M14.5 5.5a4 4 0 0 0 4.9 4.9l-9.2 9.2a2 2 0 0 1-2.8-2.8l9.2-9.2a4 4 0 0 0-4.9-4.9l2.6 2.6-.6 2.4-2.4.6z"/></symbol>
<symbol id="i-oil" viewBox="0 0 24 24"><path d="M3 10h9l3-2.5h3.5L21 10l-4 6.5H5.5A2.5 2.5 0 0 1 3 14z"/><path d="M7 10V7.5h3M20.5 15.5s1 1.4 1 2.1a1 1 0 0 1-2 0c0-.7 1-2.1 1-2.1"/></symbol>
<symbol id="i-car" viewBox="0 0 24 24"><path d="M3.5 15.5v-3l2-4.5a2 2 0 0 1 1.8-1.2h9.4a2 2 0 0 1 1.8 1.2l2 4.5v3"/><path d="M2.5 15.5h19v2.5h-19z"/><circle cx="7" cy="18" r="1.6"/><circle cx="17" cy="18" r="1.6"/><path d="M5.5 12h13"/></symbol>
<symbol id="i-suv" viewBox="0 0 24 24"><path d="M2.5 16v-4.5l1.5-4.5h12l3 4.5 2.5 1V16z"/><path d="M4 11.5h15M10 7v4.5"/><circle cx="7" cy="16.5" r="1.8"/><circle cx="17" cy="16.5" r="1.8"/></symbol>
<symbol id="i-phone" viewBox="0 0 24 24"><path d="M6.5 3.5h3l1.5 4-2 1.3a11 11 0 0 0 6.2 6.2l1.3-2 4 1.5v3a2 2 0 0 1-2.2 2A17 17 0 0 1 4.5 5.7a2 2 0 0 1 2-2.2z"/></symbol>
<symbol id="i-wa" viewBox="0 0 24 24"><path d="M12 3.2a8.8 8.8 0 0 0-7.6 13.2L3.3 20.7l4.4-1.1A8.8 8.8 0 1 0 12 3.2z"/><path d="M9 8.3c.3-.6.6-.6.9-.6h.5c.2 0 .4 0 .6.5l.7 1.7c.1.2.1.4 0 .6l-.5.7c-.1.2-.2.3 0 .6.4.8 1.6 2 2.6 2.4.3.1.4.1.6-.1l.7-.8c.2-.2.4-.2.6-.1l1.6.8c.3.1.4.2.4.4 0 .5-.3 1.4-1.2 1.8-.7.3-1.6.4-3.6-.6-2.4-1.2-3.9-3.6-4.1-4-.2-.4-.8-1.4-.8-2.4 0-.8.2-1.3.4-1.6z"/></symbol>
<symbol id="i-pin" viewBox="0 0 24 24"><path d="M12 21s-6.5-6.2-6.5-11.2a6.5 6.5 0 0 1 13 0C18.5 14.8 12 21 12 21z"/><circle cx="12" cy="9.8" r="2.3"/></symbol>
<symbol id="i-clock" viewBox="0 0 24 24"><circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/></symbol>
<symbol id="i-chev" viewBox="0 0 24 24"><path d="M9.5 6l6 6-6 6"/></symbol>
<symbol id="i-menu" viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16"/></symbol>
<symbol id="i-x" viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></symbol>
<symbol id="i-check" viewBox="0 0 24 24"><path d="M4.5 12.5l4.5 4.5 10.5-11"/></symbol>
<symbol id="i-dot" viewBox="0 0 24 24"><path d="M12 4l8 8-8 8-8-8z"/></symbol>
</defs></svg>'''


def ico(name, cls='ico'):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{name}"/></svg>'


LOGO = ('<span class="mark" aria-hidden="true"><svg viewBox="0 0 40 40"><rect x="1" y="1" width="38" height="38" rx="9"/>'
        '<path d="M8 27l6-14h2l6 14M10.5 22h9" class="mk"/><path d="M24 27V13h5.5a4 4 0 0 1 0 8H24m4.2 0L33 27" class="mk"/>'
        '<path d="M33.5 6.5l2 2-2 2-2-2z" class="am"/></svg></span>')


# ---------------------------------------------------------------- CTAs (tracked by p1-cta.js; data-ref per placement)
def wa_href(text):
    return f'https://wa.me/{WA}?text=' + urllib.parse.quote(text)


def call(L, ref, cls='btn btn-main', label=None):
    ui = C[L['code']].UI
    return (f'<a class="{cls}" href="tel:{FACTS["phone_e164"]}" data-cta="call" data-ref="{ref}" aria-label="{E(ui["call_aria"])}">'
            f'{ico("phone")}<span>{E(label or ui["call_now"])}</span></a>')


def wa(L, ref, cls='btn btn-main', text=None):
    ui = C[L['code']].UI
    return (f'<a class="{cls}" href="{wa_href(text or C[L["code"]].CALL_LINE)}" target="_blank" rel="noopener" data-cta="whatsapp" '
            f'data-ref="{ref}" aria-label="{E(ui["wa_aria"])}">{ico("wa")}<span>{E(ui["wa"])}</span></a>')


def directions(L, ref, cls='btn btn-line'):
    ui = C[L['code']].UI
    return (f'<a class="{cls}" href="{E(FACTS["maps_url"])}" target="_blank" rel="noopener" data-cta="maps" data-ref="{ref}">'
            f'{ico("pin")}<span>{E(ui["directions"])}</span></a>')


def cta_row(L, ref, hero=False):
    h = ' data-hero-cta' if hero else ''
    if WA:
        return f'<div class="cta-row"{h}>{wa(L, ref)}{call(L, ref + "-call", cls="btn btn-line")}</div>'
    return f'<div class="cta-row"{h}>{call(L, ref)}{directions(L, ref + "-dir")}</div>'


def cta_band(L, ref, title=None):
    c = L['code']
    t = title or C[c].UI['call_now']
    return f'''<section class="band band-petrol"><div class="wrap cta-band"><div><h2>{E(t)}</h2><p>{E(C[c].CALL_LINE)}</p></div>{cta_row(L, ref)}</div></section>'''


# ---------------------------------------------------------------- schema
def hours_spec():
    days = {'Mo-Fr': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'], 'Sa': ['Saturday']}
    return [{'@type': 'OpeningHoursSpecification', 'dayOfWeek': days[d], 'opens': o, 'closes': cl} for d, o, cl in FACTS['hours']]


def business_node(L):
    c = L['code']
    return {'@type': 'AutoRepair', '@id': golive.jsonld_id(CFG), 'name': FACTS['name'], 'alternateName': FACTS['short'],
            'url': absu(I18N.page_path(L, '')), 'telephone': FACTS['phone_e164'], 'image': CFG.og_image(),
            'logo': absu('img/icon-512.png'), 'slogan': C[c].SCHEMA['slogan'],
            'address': {'@type': 'PostalAddress', 'streetAddress': FACTS['street'], 'addressLocality': FACTS['city'],
                        'postalCode': FACTS['postcode'], 'addressRegion': FACTS['state'], 'addressCountry': 'MY'},
            'geo': {'@type': 'GeoCoordinates', 'latitude': FACTS['geo']['lat'], 'longitude': FACTS['geo']['lng']},
            'hasMap': FACTS['maps_url'], 'openingHoursSpecification': hours_spec(),
            'areaServed': [{'@type': 'Place', 'name': a['area']} for a in EN.AREAS], 'inLanguage': L['hreflang']}


def faq_node(items):
    return {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in items]}


def crumbs_node(L, trail):
    return {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': absu(I18N.page_path(L, p))}
                                                           for i, (p, n) in enumerate(trail)]}


def ld(graph):
    return '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False).replace('</', '<\\/') + '</script>'


# ---------------------------------------------------------------- shell
def head(L, path, title, desc, graph, preload=None, art=None):
    tags = golive.head_tags(CFG, path, L['code'])
    if art:  # article pages share their own image (Bridge image gate)
        aimg = absu(f'images/articles/{art}.webp') + f'?v={V["art_" + art]}'
        tags = re.sub(r'((?:og:image|og:image:secure_url|twitter:image)" content=")[^"]+', lambda m: m.group(1) + aimg, tags)
        tags = tags.replace('og:image:height" content="630"', 'og:image:height" content="800"').replace('og:image:type" content="image/jpeg"', 'og:image:type" content="image/webp"')
        preload = None
    if preload == 'hero-bright':
        pre = f'<link rel="preload" as="image" href="{u("images/p/hero-bright-960.webp")}" imagesrcset="{u("images/p/hero-bright-960.webp")} 960w, {u("images/p/hero-bright-1600.webp")} 1600w" imagesizes="(min-width: 960px) 620px, 100vw" fetchpriority="high">\n'
        preload = None
    else:
        pre = ''
    pre = pre or f'<link rel="preload" as="image" href="{u(f"images/p/{preload}-960.webp")}" imagesrcset="{u(f"images/p/{preload}-480.webp")} 480w, {u(f"images/p/{preload}-960.webp")} 960w" imagesizes="(min-width: 960px) 560px, 100vw" fetchpriority="high">\n' if preload else ''
    home_css = f'\n<link rel="stylesheet" href="{u("home.css")}?v={V["home"]}">' if path == '' else ''
    art_pre = f'<link rel="preload" as="image" href="{u(f"images/articles/{art}.webp")}?v={V["art_" + art]}" fetchpriority="high">\n' if art else ''
    return f'''<!doctype html>
<html lang="{L['hreflang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="robots" content="max-image-preview:large">
<meta name="theme-color" content="#0F4C5C">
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
<link rel="preload" href="{u('fonts/saira-700.woff2')}" as="font" type="font/woff2" crossorigin>
{pre}{art_pre}<link rel="stylesheet" href="{u('site.css')}?v={V['css']}">{home_css}
{ld(graph)}
</head>
<body class="lang-{L['code']}">
<a class="skip" href="#main">{E(C[L['code']].UI['skip'])}</a>
{SPRITE}'''


def header(L, path):
    c = L['code']; ui = C[c].UI
    cur = lambda p: ' aria-current="page"' if (path == p or (p != '' and path.startswith(p))) else ''
    nav = ''.join(f'<a href="{lp(L, p)}"{cur(p)}>{E(ui[{"services/": "services", "areas/": "areas", "reviews/": "reviews", "about/": "about", "contact/": "contact"}[p]])}</a>' for p in EN.NAV)
    nav += f'<a href="{lp(L, "articles/")}"{cur("articles/")}>{E(ui["articles"])}</a><a href="{lp(L, "faq/")}"{cur("faq/")}>{E(ui["faq"])}</a>'
    sw = I18N.switcher(u, path, L, ui['lang'])
    return f'''<header class="top"><div class="wrap top-in">
<a class="brand" href="{lp(L)}">{LOGO}<span class="bn">AR Protechnic</span></a>
<nav class="nav" aria-label="{E(ui['menu'])}">{nav}</nav>
<div class="top-r">{sw}{call(L, 'header', cls='btn btn-sm')}
<button class="burger" type="button" aria-expanded="false" aria-controls="sheet">{ico('menu')}<span class="sr">{E(ui['menu'])}</span></button></div>
</div></header>
<div class="sheet" id="sheet" hidden><div class="sheet-in">
<button class="sheet-x" type="button">{ico('x')}<span class="sr">{E(ui['close'])}</span></button>
<nav aria-label="{E(ui['menu'])}"><a href="{lp(L)}">{E(ui['home'])}</a>{nav}</nav>{sw}
{cta_row(L, 'menu')}
</div></div>'''


def hours_html(c):
    ui = C[c].UI
    return (f'<dl class="hours"><dt>{E(ui["mon_fri"])}</dt><dd>9:00 – 18:00</dd><dt>{E(ui["sat"])}</dt><dd>9:00 – 15:00</dd>'
            f'<dt>{E(ui["sun"])}</dt><dd>{E(ui["closed"])}</dd></dl>').replace('–', '-')


def footer(L):
    c = L['code']; ui = C[c].UI
    svcs = ''.join(f'<li><a href="{lp(L, "services/" + s["slug"] + "/")}">{E(s["name"])}</a></li>' for s in C[c].SERVICES)
    more = ''.join(f'<li><a href="{lp(L, p)}">{E(ui[k])}</a></li>' for p, k in [('about/', 'about'), ('reviews/', 'reviews'), ('areas/', 'areas'), ('articles/', 'articles'), ('faq/', 'faq'), ('contact/', 'contact')])
    more += f'<li>{I18N.privacy_link(u, L)}</li>'
    bar_main = wa(L, 'bar', cls='bb bb-main') if WA else call(L, 'bar', cls='bb bb-main', label=ui['call_bar'])
    bar_2 = call(L, 'bar-call', cls='bb', label=ui['call_bar']) if WA else (f'<a class="bb" href="{E(FACTS["maps_url"])}" target="_blank" rel="noopener" data-cta="maps" data-ref="bar-dir">{ico("pin")}<span>{E(ui["dir_bar"])}</span></a>')
    return f'''<footer class="foot"><div class="wrap foot-grid">
<div class="foot-a"><a class="brand brand-foot" href="{lp(L)}">{LOGO}<span class="bn">AR Protechnic</span></a>
<p>{E(ui['footer_line'])}</p>
<p class="addr">{ico('pin')}<span>{E(FACTS['address_line'])}</span></p>
<p class="addr">{ico('phone')}<a href="tel:{FACTS['phone_e164']}" data-cta="call" data-ref="footer">{E(FACTS['phone_display'])}</a></p>
{RV.reviews_link(FACTS['gbp_url'], L, neutral=True, cls='g-reviews')}</div>
<div><h2>{E(ui['footer_services'])}</h2><ul>{svcs}</ul></div>
<div><h2>{E(ui['hours'])}</h2>{hours_html(c)}</div>
<div><h2>{E(ui['footer_more'])}</h2><ul>{more}</ul></div>
</div><div class="wrap foot-base"><span>© 2026 {E(FACTS['name'])}. {E(ui['rights'])}</span></div></footer>
<nav class="bar" aria-label="{E(ui['call'])}">{bar_main}{bar_2}</nav>
<script src="{u('site.js')}?v={V['js']}" defer></script>
<script src="{u('p1-cta.js')}?v={V['cta']}" defer></script>
</body>
</html>
'''


def crumbs(L, trail):
    ui = C[L['code']].UI
    parts = [f'<a href="{lp(L, p)}">{E(n)}</a>' for p, n in trail[:-1]] + [f'<span aria-current="page">{E(trail[-1][1])}</span>']
    return f'<nav class="crumbs" aria-label="{E(ui["crumb"])}">' + '<span class="cs" aria-hidden="true">/</span>'.join(parts) + '</nav>'


def faq_html(items):
    return '<div class="faq">' + ''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in items) + '</div>'


def phero(L, trail, h1, lead, img=None, alt='', art=None):
    c = L['code']
    if art:
        img = art
        fig = f'<figure class="shot phero-shot">{art_img(art, alt, eager=True)}<figcaption>{E(C[c].UI["illustrative"])}</figcaption></figure>'
    else:
        fig = figure(c, img, alt, eager=True, cls='shot phero-shot') if img else ''
    return f'''<section class="phero{' has-img' if img else ''}"><div class="wrap phero-in"><div class="phero-t">{crumbs(L, trail)}
<h1>{E(h1)}</h1><p class="lead">{E(lead)}</p>{cta_row(L, 'hero', hero=True)}</div>{fig}</div></section>'''


def quotes(L, ref='quotes'):
    c = L['code']; ui = C[c].UI
    slides = ''.join(f'<figure class="q-card" role="group" aria-roledescription="slide" aria-label="{i + 1} / {len(C[c].QUOTES)}"><blockquote lang="en"><p>{E(q["text"])}</p></blockquote>'
                     f'<figcaption>{E(ui["quote_from"])} {E(q["who"])}</figcaption></figure>' for i, q in enumerate(C[c].QUOTES))
    dots = ''.join(f'<button type="button" class="dot" aria-label="{E(ui["slide"])} {i + 1}"></button>' for i in range(len(C[c].QUOTES)))
    return f'''<div class="qs" data-carousel><div class="q-track" tabindex="0">{slides}</div>
<div class="q-ctl"><button type="button" class="q-prev" aria-label="{E(ui['prev'])}">{ico('chev')}</button><div class="dots">{dots}</div>
<button type="button" class="q-next" aria-label="{E(ui['next'])}">{ico('chev')}</button></div></div>
<p class="q-more">{RV.reviews_link(FACTS['gbp_url'], L, neutral=True, cls='g-reviews')}</p>'''


def sheet_rows(L):
    c = L['code']; m = C[c]
    cols = m.HOME['sheet_cols']
    rows = ''.join(f'''<li class="row"><a href="{lp(L, 'services/' + s['slug'] + '/')}"><span class="r-ico">{ico(s['icon'])}</span>
<span class="r-name">{E(s['name'])}</span><span class="r-cell"><b>{E(cols[0])}</b>{E(s['notice'])}</span><span class="r-cell"><b>{E(cols[1])}</b>{E(s['we_do'])}</span>
<span class="r-go">{ico('chev')}<span class="sr">{E(m.UI['more'])}</span></span></a></li>''' for s in m.SERVICES)
    return f'<ol class="sheet-list" role="list"><li class="row row-head" aria-hidden="true"><span></span><span></span><span class="r-cell">{E(cols[0])}</span><span class="r-cell">{E(cols[1])}</span><span></span></li>{rows}</ol>'


TRACE = '''<svg class="trace" viewBox="0 0 600 160" preserveAspectRatio="none" aria-hidden="true">
<g class="grid"><path d="M0 40H600M0 80H600M0 120H600"/><path d="M100 0V160M200 0V160M300 0V160M400 0V160M500 0V160"/></g>
<path class="wave" pathLength="1" d="M0 80 L30 80 L42 30 L54 132 L66 46 L78 118 L90 60 L104 104 L118 70 L134 96 L150 74 L168 90 L186 78 L210 86 L240 80 L600 80"/>
<path class="flat" pathLength="1" d="M240 80 L600 80"/></svg>'''


# ---------------------------------------------------------------- pages
GAL = {'en': ('Real photos', 'Inside the workshop'), 'ms': ('Foto sebenar', 'Di dalam bengkel kami'), 'zh': ('真实照片', '走进我们的修车厂')}


def page_home(L):
    c = L['code']; m = C[c]; h = m.HOME; ui = m.UI
    process = ''.join(f'<li><span class="pn">{i + 1}</span><h3>{E(t)}</h3><p>{E(d)}</p></li>' for i, (t, d) in enumerate(h['process']))
    guides = ''.join(f'''<li><a class="g-card" href="{lp(L, 'articles/' + a['slug'] + '/')}">{pic(a['img'], '', sizes='(min-width: 960px) 360px, 90vw')}
<span class="g-t">{E(a['h1'])}</span><span class="g-l">{E(ui['read'])}</span></a></li>''' for a in m.ARTICLES)
    graph = [business_node(L), {'@type': 'WebSite', 'name': FACTS['short'], 'url': absu(I18N.page_path(L, '')), 'inLanguage': L['hreflang']}, faq_node(h['faq'])]
    body = f'''{header(L, '')}
<main id="main">
<section class="xhero"><div class="wrap xhero-in"><div class="xhero-t"><p class="kicker">Desa Tun Razak · Kuala Lumpur</p>
<h1>{E(h['h1'])}</h1><p class="sub">{E(h['sub'])}</p>{cta_row(L, 'hero', hero=True)}
<p class="xhero-meta">{ico('clock')}<span>{E(ui['mon_fri'])} 9-6 · {E(ui['sat'])} 9-3</span></p>
<ul class="xhero-chips" role="list">{''.join(f'<li><a href="{lp(L, 'services/' + x['slug'] + '/')}">{E(x['name'])}</a></li>' for x in m.SERVICES)}</ul></div>
<figure class="xhero-img"><img src="{u('images/p/hero-bright-960.webp')}" srcset="{u('images/p/hero-bright-960.webp')} 960w, {u('images/p/hero-bright-1600.webp')} 1600w" sizes="(min-width: 960px) 620px, 100vw" width="1000" height="750" alt="{E(m.SERVICES[0]['img_alt'])}" fetchpriority="high" decoding="async"><figcaption>{E(ui['illustrative'])}</figcaption></figure>
</div></section>
<section class="band band-paper"><div class="wrap split">
<div><h2>{E(h['intro_h'])}</h2>{''.join(f'<p>{E(p)}</p>' for p in h['intro'])}</div>
{figure(c, 'workshop-floor', m.SERVICES[1]['img_alt'], cls='shot tilt')}
</div></section>
<section class="band band-ink"><div class="wrap"><p class="kicker">{E(GAL[c][0])}</p><h2>{E(GAL[c][1])}</h2>
<div class="gal">
<figure class="g1">{pic('mercedes-line-up', m.SERVICES[3]['img_alt'], sizes='(min-width: 960px) 520px, 100vw')}</figure>
<figure class="g2">{pic('inside-check', m.SERVICES[2]['img_alt'], sizes='(min-width: 960px) 360px, 50vw')}</figure>
<figure class="g3">{pic('suv-bay', m.SERVICES[4]['img_alt'], sizes='(min-width: 960px) 360px, 50vw')}</figure>
<figure class="g4">{pic('customer-car', m.ABOUT['img_alt'], sizes='(min-width: 960px) 720px, 100vw')}</figure>
</div><p class="gal-note">{E(ui['illustrative'])}</p></div></section>
<section class="band band-light" id="services"><div class="wrap"><h2>{E(h['sheet_h'])}</h2>{sheet_rows(L)}</div></section>
<section class="band band-petrol"><div class="wrap"><h2>{E(h['process_h'])}</h2><ol class="steps">{process}</ol></div></section>
<section class="band band-paper"><div class="wrap"><h2>{E(h['proof_h'])}</h2><p class="note">{E(h['proof_note'])}</p>{quotes(L)}</div></section>
<section class="band band-light"><div class="wrap split split-rev">
{figure(c, 'mercedes-line-up', svc(c, 'continental-car-repair-kuala-lumpur')['img_alt'], cls='shot')}
<div><h2>{E(h['cars_h'])}</h2><p>{E(h['cars'])}</p>
<p><a class="tlink" href="{lp(L, 'services/continental-car-repair-kuala-lumpur/')}">{E(svc(c, 'continental-car-repair-kuala-lumpur')['name'])}</a>
<a class="tlink" href="{lp(L, 'services/older-car-4x4-repair-kuala-lumpur/')}">{E(svc(c, 'older-car-4x4-repair-kuala-lumpur')['name'])}</a></p></div>
</div></section>
<section class="band band-paper"><div class="wrap"><h2>{E(h['guides_h'])}</h2><ul class="guides" role="list">{guides}</ul></div></section>
<section class="band band-light"><div class="wrap"><h2>{E(ui['faq_h'])}</h2>{faq_html(h['faq'])}</div></section>
{visit_block(L)}
</main>
{footer(L)}'''
    return head(L, '', h['title'], h['desc'], graph, preload='hero-bright') + body


def visit_block(L):
    c = L['code']; m = C[c]; h = m.HOME; ui = m.UI
    return f'''<section class="band band-petrol"><div class="wrap visit">
<div><h2>{E(h['visit_h'])}</h2><p>{E(h['visit_p'])}</p>
<p class="addr">{ico('pin')}<span>{E(FACTS['address_line'])}</span></p>{hours_html(c)}{cta_row(L, 'visit')}
<p class="nav-apps"><a href="{E(FACTS['waze_url'])}" target="_blank" rel="noopener" data-cta="maps" data-ref="visit-waze">{E(ui['waze'])}</a>
<a href="{E(FACTS['maps_url'])}" target="_blank" rel="noopener" data-cta="maps" data-ref="visit-gmaps">{E(ui['maps'])}</a></p></div>
<div class="map"><iframe title="{E(m.CONTACT['map_title'])}" src="{E(FACTS['map_embed'])}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
</div></section>'''


def page_service(L, slug):
    c = L['code']; m = C[c]; s = svc(c, slug); ui = m.UI
    path = 'services/' + slug + '/'
    trail = [('', ui['home']), ('services/', ui['services']), (path, s['name'])]
    secs = ''.join(f'<h2>{E(t)}</h2>' + ''.join(f'<p>{E(p)}</p>' for p in ps) for t, ps in s['sections'])
    signs = '<ul class="ticks">' + ''.join(f'<li>{ico("dot")}<span>{E(x)}</span></li>' for x in s['signs']) + '</ul>'
    why = ''.join(f'<p>{E(p)}</p>' for p in s['why'])
    rel = ''.join(f'<li><a class="rel" href="{lp(L, "services/" + r + "/")}">{ico(svc(c, r)["icon"])}<span>{E(svc(c, r)["name"])}</span>{ico("chev")}</a></li>' for r in s['related'])
    arts = [a for a in m.ARTICLES if a['service'] == slug]
    art = ''.join(f'<li><a class="rel" href="{lp(L, "articles/" + a["slug"] + "/")}">{ico("dot")}<span>{E(a["h1"])}</span>{ico("chev")}</a></li>' for a in arts)
    graph = [business_node(L), {'@type': 'Service', 'name': s['name'], 'serviceType': s['name'], 'description': s['desc'], 'provider': {'@id': golive.jsonld_id(CFG)},
                                'areaServed': {'@type': 'City', 'name': 'Kuala Lumpur'}, 'url': absu(I18N.page_path(L, path))},
             crumbs_node(L, trail), faq_node(s['faqs'])]
    body = f'''{header(L, path)}
<main id="main">{phero(L, trail, s['h1'], s['lead'], s['img'], s['img_alt'])}
<section class="band band-light"><div class="wrap doc">
<article class="prose">{secs}
<div class="callout"><h2>{E(s['signs_h'])}</h2>{signs}</div>
<h2>{E(s['why_h'])}</h2>{why}
<h2>{E(ui['faq_h'])}</h2>{faq_html(s['faqs'])}</article>
<aside class="side"><div class="side-box"><h2>{E(ui['call_now'])}</h2><p>{E(m.CALL_LINE)}</p>{cta_row(L, 'side')}{hours_html(c)}</div>
<div class="side-box"><h2>{E(ui['related'])}</h2><ul class="rels" role="list">{rel}{art}</ul></div></aside>
</div></section>
{cta_band(L, 'cta-band')}
</main>
{footer(L)}'''
    return head(L, path, s['title'], s['desc'], graph, preload=s['img']) + body


def page_services_hub(L):
    c = L['code']; m = C[c]; ui = m.UI; h = m.SERVICES_HUB
    trail = [('', ui['home']), ('services/', ui['services'])]
    cards = ''.join(f'''<li><a class="s-card" href="{lp(L, 'services/' + s['slug'] + '/')}">{pic(s['img'], s['img_alt'], sizes='(min-width: 960px) 380px, 90vw')}
<span class="s-body"><span class="s-ico">{ico(s['icon'])}</span><span class="s-t">{E(s['name'])}</span><span class="s-p">{E(s['short'])}</span><span class="g-l">{E(ui['more'])}</span></span></a></li>''' for s in m.SERVICES)
    graph = [business_node(L), crumbs_node(L, trail), {'@type': 'ItemList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'url': absu(I18N.page_path(L, 'services/' + s['slug'] + '/')), 'name': s['name']} for i, s in enumerate(m.SERVICES)]}]
    body = f'''{header(L, 'services/')}
<main id="main">{phero(L, trail, h['h1'], h['lead'])}
<section class="band band-light"><div class="wrap"><p class="wide">{E(h['body'])}</p><ul class="s-grid" role="list">{cards}</ul></div></section>
<section class="band band-paper"><div class="wrap"><h2>{E(m.HOME['sheet_h'])}</h2>{sheet_rows(L)}</div></section>
{cta_band(L, 'cta-band')}
</main>
{footer(L)}'''
    return head(L, 'services/', h['title'], h['desc'], graph) + body


def page_reviews(L):
    c = L['code']; m = C[c]; ui = m.UI; r = m.REVIEWS
    trail = [('', ui['home']), ('reviews/', ui['reviews'])]
    themes = ''.join(f'<li><h3>{E(t)}</h3><p>{E(d)}</p></li>' for t, d in r['themes'])
    allq = ''.join(f'<figure class="q-card q-static"><blockquote lang="en"><p>{E(q["text"])}</p></blockquote><figcaption>{E(ui["quote_from"])} {E(q["who"])}</figcaption></figure>' for q in m.QUOTES)
    body = f'''{header(L, 'reviews/')}
<main id="main">{phero(L, trail, r['h1'], r['lead'])}
<section class="band band-light"><div class="wrap"><h2>{E(r['themes_h'])}</h2><ul class="themes" role="list">{themes}</ul></div></section>
<section class="band band-paper"><div class="wrap"><div class="q-wall">{allq}</div><p class="note">{E(r['more'])}</p>
<p>{RV.reviews_link(FACTS['gbp_url'], L, neutral=True, cls='btn btn-line g-reviews')}</p></div></section>
{cta_band(L, 'cta-band')}
</main>
{footer(L)}'''
    return head(L, 'reviews/', r['title'], r['desc'], [business_node(L), crumbs_node(L, trail)]) + body


def page_about(L):
    c = L['code']; m = C[c]; ui = m.UI; a = m.ABOUT
    trail = [('', ui['home']), ('about/', ui['about'])]
    secs = ''.join(f'<h2>{E(t)}</h2><p>{E(p)}</p>' for t, p in a['sections'])
    rows = a['facts_rows']
    vals = [FACTS['name'], FACTS['category'] if c == 'en' else m.SERVICES_HUB['h1'], FACTS['address_line'], FACTS['phone_display'], None]
    facts = ''.join(f'<dt>{E(k)}</dt><dd>{E(v) if v else hours_html(c)}</dd>' for k, v in zip(rows, vals))
    body = f'''{header(L, 'about/')}
<main id="main">{phero(L, trail, a['h1'], a['lead'], 'customer-car', a['img_alt'])}
<section class="band band-light"><div class="wrap doc"><article class="prose">{secs}</article>
<aside class="side"><div class="side-box"><h2>{E(a['facts_h'])}</h2><dl class="facts">{facts}</dl></div></aside></div></section>
<section class="band band-paper"><div class="wrap"><h2>{E(m.HOME['proof_h'])}</h2>{quotes(L)}</div></section>
{cta_band(L, 'cta-band')}
</main>
{footer(L)}'''
    graph = [business_node(L), crumbs_node(L, trail), {'@type': 'AboutPage', 'url': absu(I18N.page_path(L, 'about/')), 'about': {'@id': golive.jsonld_id(CFG)}}]
    return head(L, 'about/', a['title'], a['desc'], graph, preload='customer-car') + body


def page_faq(L):
    c = L['code']; m = C[c]; ui = m.UI; f = m.FAQ_PAGE
    trail = [('', ui['home']), ('faq/', ui['faq'])]
    groups = ''.join(f'<h2>{E(g)}</h2>{faq_html(items)}' for g, items in f['groups'])
    allq = [x for _, items in f['groups'] for x in items]
    body = f'''{header(L, 'faq/')}
<main id="main">{phero(L, trail, f['h1'], f['lead'])}
<section class="band band-light"><div class="wrap narrow">{groups}</div></section>
{cta_band(L, 'cta-band')}
</main>
{footer(L)}'''
    return head(L, 'faq/', f['title'], f['desc'], [business_node(L), crumbs_node(L, trail), faq_node(allq)]) + body


def page_contact(L):
    c = L['code']; m = C[c]; ui = m.UI; k = m.CONTACT
    trail = [('', ui['home']), ('contact/', ui['contact'])]
    tips = '<ul class="ticks">' + ''.join(f'<li>{ico("dot")}<span>{E(x)}</span></li>' for x in k['tips']) + '</ul>'
    body = f'''{header(L, 'contact/')}
<main id="main">{phero(L, trail, k['h1'], k['lead'])}
<section class="band band-light"><div class="wrap contact">
<div class="c-card"><h2>{E(k['call_h'])}</h2><p>{E(k['call_p'])}</p>
<p class="big-tel"><a href="tel:{FACTS['phone_e164']}" data-cta="call" data-ref="contact-big">{E(FACTS['phone_display'])}</a></p>{cta_row(L, 'contact')}</div>
<div class="c-card"><h2>{E(ui['address'])}</h2><p class="addr">{ico('pin')}<span>{E(FACTS['address_line'])}</span></p>
<p class="nav-apps"><a class="btn btn-line" href="{E(FACTS['waze_url'])}" target="_blank" rel="noopener" data-cta="maps" data-ref="contact-waze">{E(ui['waze'])}</a>
<a class="btn btn-line" href="{E(FACTS['maps_url'])}" target="_blank" rel="noopener" data-cta="maps" data-ref="contact-gmaps">{E(ui['maps'])}</a></p>
<h2>{E(ui['hours'])}</h2>{hours_html(c)}</div>
<div class="c-card"><h2>{E(k['tips_h'])}</h2>{tips}</div>
</div></section>
<section class="band band-paper"><div class="wrap"><h2>{E(k['map_h'])}</h2><div class="map map-wide"><iframe title="{E(k['map_title'])}" src="{E(FACTS['map_embed'])}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div></div></section>
</main>
{footer(L)}'''
    graph = [business_node(L), crumbs_node(L, trail), {'@type': 'ContactPage', 'url': absu(I18N.page_path(L, 'contact/')), 'about': {'@id': golive.jsonld_id(CFG)}}]
    return head(L, 'contact/', k['title'], k['desc'], graph) + body


def page_areas_hub(L):
    c = L['code']; m = C[c]; ui = m.UI; h = m.AREAS_HUB
    trail = [('', ui['home']), ('areas/', ui['areas'])]
    items = ''.join(f'<li><a class="a-row" href="{lp(L, "areas/" + a["slug"] + "/")}"><span class="a-n">{E(a["area"])}</span><span class="a-k">{E(ui["km"].format(km=a["km"]))}</span>{ico("chev")}</a></li>' for a in m.AREAS)
    body = f'''{header(L, 'areas/')}
<main id="main">{phero(L, trail, h['h1'], h['lead'])}
<section class="band band-light"><div class="wrap split"><div><p>{E(h['body'])}</p><ul class="a-list" role="list">{items}</ul></div>
<div class="map"><iframe title="{E(m.CONTACT['map_title'])}" src="{E(FACTS['map_embed'])}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div></div></section>
{cta_band(L, 'cta-band')}
</main>
{footer(L)}'''
    return head(L, 'areas/', h['title'], h['desc'], [business_node(L), crumbs_node(L, trail)]) + body


def page_area(L, slug):
    c = L['code']; m = C[c]; ui = m.UI; a = next(x for x in m.AREAS if x['slug'] == slug); au = m.AREA_UI
    path = 'areas/' + slug + '/'
    trail = [('', ui['home']), ('areas/', ui['areas']), (path, a['area'])]
    lms = ''.join(f'<li>{ico("pin")}<span>{E(x)}</span></li>' for x in a['landmarks'])
    svcs = ''.join(f'<li><a class="rel" href="{lp(L, "services/" + s["slug"] + "/")}">{ico(s["icon"])}<span>{E(s["name"])}</span>{ico("chev")}</a></li>' for s in m.SERVICES)
    graph = [business_node(L), crumbs_node(L, trail), faq_node([a['faq']]),
             {'@type': 'Service', 'name': a['h1'], 'serviceType': 'Car repair', 'provider': {'@id': golive.jsonld_id(CFG)}, 'areaServed': {'@type': 'Place', 'name': EN.AREAS[AREA_SLUGS.index(slug)]['area']}}]
    body = f'''{header(L, path)}
<main id="main">{phero(L, trail, a['h1'], a['intro'])}
<section class="band band-light"><div class="wrap doc"><article class="prose">
<h2>{E(au['way_h'])}</h2><p>{E(a['directions'])}</p><p class="km">{E(ui['km'].format(km=a['km']))}</p>
<ul class="ticks lm" role="list">{lms}</ul>
<p class="nav-apps"><a class="btn btn-line" href="{E(FACTS['waze_url'])}" target="_blank" rel="noopener" data-cta="maps" data-ref="area-waze">{E(ui['waze'])}</a>
<a class="btn btn-line" href="{E(FACTS['maps_url'])}" target="_blank" rel="noopener" data-cta="maps" data-ref="area-gmaps">{E(ui['maps'])}</a></p>
<h2>{E(au['local_h'].format(area=a['area']))}</h2><p>{E(a['local'])}</p>
<h2>{E(au['svc_h'].format(area=a['area']))}</h2><ul class="rels" role="list">{svcs}</ul>
<h2>{E(au['faq_h'].format(area=a['area']))}</h2>{faq_html([a['faq']])}</article>
<aside class="side"><div class="side-box"><h2>{E(au['cta_h'])}</h2><p>{E(m.CALL_LINE)}</p>{cta_row(L, 'side')}{hours_html(c)}</div>
<div class="side-box"><h2>{E(ui['areas'])}</h2><p><a class="tlink" href="{lp(L, 'areas/')}">{E(ui['all_areas'])}</a></p></div></aside>
</div></section>
{cta_band(L, 'cta-band')}
</main>
{footer(L)}'''
    return head(L, path, a['title'], a['desc'], graph) + body


def page_articles(L):
    c = L['code']; m = C[c]; ui = m.UI; h = m.ARTICLES_HUB
    trail = [('', ui['home']), ('articles/', ui['articles'])]
    cards = ''.join(f'''<li><a class="g-card" href="{lp(L, 'articles/' + a['slug'] + '/')}">{art_img(a['slug'], '', sizes='(min-width: 960px) 360px, 90vw') if not os.environ.get('HUB_INTERIM') else pic(a['img'], '', sizes='(min-width: 960px) 360px, 90vw')}
<span class="g-t">{E(a['h1'])}</span><span class="g-p">{E(a['lead'])}</span><span class="g-l">{E(ui['read'])}</span></a></li>''' for a in m.ARTICLES)
    graph = [business_node(L), crumbs_node(L, trail), {'@type': 'CollectionPage', 'name': h['h1'], 'url': absu(I18N.page_path(L, 'articles/'))}]
    body = f'''{header(L, 'articles/')}
<main id="main">{phero(L, trail, h['h1'], h['lead'])}
<section class="band band-light"><div class="wrap"><ul class="guides" role="list">{cards}</ul></div></section>
{cta_band(L, 'cta-band')}
</main>
{footer(L)}'''
    return head(L, 'articles/', h['title'], h['desc'], graph) + body


def page_article(L, slug):
    c = L['code']; m = C[c]; ui = m.UI; a = next(x for x in m.ARTICLES if x['slug'] == slug)
    path = 'articles/' + slug + '/'
    trail = [('', ui['home']), ('articles/', ui['articles']), (path, a['h1'])]
    s = svc(c, a['service'])
    secs = ''.join(f'<h2>{E(t)}</h2>' + ''.join(f'<p>{E(p)}</p>' for p in ps) for t, ps in a['sections'])
    graph = [business_node(L), crumbs_node(L, trail), faq_node(a['faqs']),
             {'@type': 'Article', 'headline': a['h1'], 'description': a['desc'], 'datePublished': a['date'], 'dateModified': a['date'],
              'image': absu(f'images/articles/{slug}.webp'), 'inLanguage': L['hreflang'], 'mainEntityOfPage': absu(I18N.page_path(L, path)),
              'author': {'@id': golive.jsonld_id(CFG)}, 'publisher': {'@id': golive.jsonld_id(CFG)}}]
    body = f'''{header(L, path)}
<main id="main">{phero(L, trail, a['h1'], a['lead'], alt=a['img_alt'] if a.get('img_alt') else s['img_alt'], art=slug)}
<section class="band band-light"><div class="wrap doc"><article class="prose"><p class="upd">{E(ui['updated'])}: <time datetime="{a['date']}">{E(UPDATED[c])}</time></p>{secs}
<h2>{E(ui['faq_h'])}</h2>{faq_html(a['faqs'])}</article>
<aside class="side"><div class="side-box"><h2>{E(s['name'])}</h2><p>{E(s['short'])}</p><p><a class="tlink" href="{lp(L, 'services/' + s['slug'] + '/')}">{E(ui['more'])}</a></p>{cta_row(L, 'side')}</div>
<div class="side-box"><h2>{E(ui['all_articles'])}</h2><p><a class="tlink" href="{lp(L, 'articles/')}">{E(ui['all_articles'])}</a></p></div></aside>
</div></section>
{cta_band(L, 'cta-band')}
</main>
{footer(L)}'''
    return head(L, path, a['title'], a['desc'], graph, art=slug) + body


def page_privacy(L):
    c = L['code']; m = C[c]; path = I18N.PRIVACY_PATH
    facts = {'name': FACTS['name'], 'address': FACTS['address_line'], 'tel_display': FACTS['phone_display'], 'tel_link': f'tel:{FACTS["phone_e164"]}',
             'extras': ['maps'], 'updated': UPDATED[c]}
    if WA:
        facts.update(wa_display=FACTS['phone_display'], wa_link=f'https://wa.me/{WA}')
    body = f'''{header(L, path)}
<main id="main"><section class="band band-light pv"><div class="wrap narrow"><article class="prose">{PV.render_main(c, 'my', facts)}</article></div></section></main>
{footer(L)}'''
    return head(L, path, m.PRIVACY['title'], m.PRIVACY['desc'], [business_node(L)]) + body


def page_404():
    L = I18N.DEFAULT; m = EN; n = m.NOT_FOUND
    links = ''.join(f'<li><a class="rel" href="{lp(L, "services/" + s["slug"] + "/")}">{ico(s["icon"])}<span>{E(s["name"])}</span>{ico("chev")}</a></li>' for s in m.SERVICES)
    body = f'''{header(L, '')}
<main id="main"><section class="phero"><div class="wrap phero-in"><div class="phero-t"><h1>{E(n['h1'])}</h1><p class="lead">{E(n['p'])}</p>{cta_row(L, 'hero', hero=True)}</div></div></section>
<section class="band band-light"><div class="wrap narrow"><ul class="rels" role="list">{links}</ul></div></section></main>
{footer(L)}'''
    return head(L, '', n['title'], n['p'], [business_node(L)]).replace(golive.head_tags(CFG, '', 'en'), '') + body


# ---------------------------------------------------------------- assets
def crop32(im):
    w, h = im.size
    if w * 2 > h * 3:  # wider than 3:2: trim the sides
        cw = int(h * 3 / 2); x = (w - cw) // 2
        return im.crop((x, 0, x + cw, h))
    ch = int(w * 2 / 3); top = (h - ch) // 2
    return im.crop((0, top, w, top + ch))


ART_PHOTO = {'check-engine-light-on-what-to-do': 'inside-check', 'why-a-car-fault-keeps-coming-back': 'workshop-floor', 'keeping-an-older-car-running-in-kl': 'suv-bay'}


def make_images():
    from PIL import Image, ImageDraw, ImageFont
    src = os.path.join(HERE, 'img-src')
    out = os.path.join(DIST, 'images', 'p'); os.makedirs(out, exist_ok=True)
    for n in IMGS:
        im = Image.open(os.path.join(src, n + '.jpg')).convert('RGB')
        crop = crop32(im)
        for tw in (480, 960):
            crop.resize((tw, int(tw * 2 / 3)), Image.LANCZOS).save(os.path.join(out, f'{n}-{tw}.webp'), 'WEBP', quality=74, method=6)
    hc = Image.open(os.path.join(src, 'shopfront.jpg')).convert('RGB')
    from PIL import ImageEnhance
    hc = ImageEnhance.Color(ImageEnhance.Contrast(ImageEnhance.Brightness(hc).enhance(1.06)).enhance(1.06)).enhance(1.18)
    for tw in (960, 1600):
        hc.resize((tw, int(hc.size[1] * tw / hc.size[0])), Image.LANCZOS).save(os.path.join(out, f'hero-bright-{tw}.webp'), 'WEBP', quality=76, method=6)
    # article images: own file per slug (Bridge image gate), a real Google listing photo saved as <slug>.webp
    ao = os.path.join(DIST, 'images', 'articles'); os.makedirs(ao, exist_ok=True)
    for sl in ART_SLUGS:
        im = Image.open(os.path.join(src, ART_PHOTO[sl] + '.jpg')).convert('RGB')
        crop32(im).resize((1200, 800), Image.LANCZOS).save(os.path.join(ao, sl + '.webp'), 'WEBP', quality=78, method=6)
    # share image: JPG 1200x630, photo right, petrol panel left with the name (rule: JPG resolving on the preview host)
    og = Image.new('RGB', (1200, 630), (15, 76, 92))
    ph = Image.open(os.path.join(src, 'shopfront.jpg')).convert('RGB')
    w, h = ph.size; x = (w - h) // 2 + int(w * 0.08)
    ph = ph.crop((x, 0, x + h, h)).resize((630, 630), Image.LANCZOS)
    og.paste(ph, (570, 0))
    d = ImageDraw.Draw(og)
    d.rectangle([548, 0, 570, 630], fill=(242, 169, 0))
    fb = ImageFont.truetype(os.path.join(HERE, 'fonts-ttf', 'Saira-Bold.ttf'), 76)
    fs = ImageFont.truetype(os.path.join(HERE, 'fonts-ttf', 'Saira-Bold.ttf'), 34)
    d.text((60, 150), 'AR Protechnic', font=fb, fill=(255, 255, 255))
    d.text((60, 260), 'Car repair & diagnostics', font=fs, fill=(244, 240, 232))
    d.text((60, 306), 'Desa Tun Razak, Kuala Lumpur', font=fs, fill=(244, 240, 232))
    d.text((60, 430), FACTS['phone_display'], font=fb, fill=(242, 169, 0))
    os.makedirs(os.path.join(DIST, 'images'), exist_ok=True)
    og.save(os.path.join(DIST, 'images', 'og-shop.jpg'), 'JPEG', quality=84, optimize=True, progressive=True)
    # icons
    img = os.path.join(DIST, 'img'); os.makedirs(img, exist_ok=True)
    for size, name in ((180, 'apple-touch-icon.png'), (512, 'icon-512.png'), (192, 'icon-192.png')):
        ic = Image.new('RGB', (size, size), (15, 76, 92)); dd = ImageDraw.Draw(ic)
        f = ImageFont.truetype(os.path.join(HERE, 'fonts-ttf', 'Saira-Bold.ttf'), int(size * 0.5))
        bb = dd.textbbox((0, 0), 'AR', font=f)
        dd.text(((size - (bb[2] - bb[0])) / 2 - bb[0], (size - (bb[3] - bb[1])) / 2 - bb[1]), 'AR', font=f, fill=(255, 255, 255))
        r = size * 0.07; cx, cy = size * 0.84, size * 0.16
        dd.polygon([(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)], fill=(242, 169, 0))
        ic.save(os.path.join(img, name), optimize=True)
    open(os.path.join(img, 'favicon.svg'), 'w').write(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40"><rect x="1" y="1" width="38" height="38" rx="9" fill="#0F4C5C"/>'
        '<path d="M8 27l6-14h2l6 14M10.5 22h9M24 27V13h5.5a4 4 0 0 1 0 8H24m4.2 0L33 27" fill="none" stroke="#fff" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/>'
        '<path d="M33.5 6.5l2 2-2 2-2-2z" fill="#F2A900"/></svg>')
    open(os.path.join(DIST, 'site.webmanifest'), 'w').write(json.dumps({'name': FACTS['name'], 'short_name': FACTS['short'], 'start_url': u(''), 'display': 'browser',
                                                                        'background_color': '#F4F0E8', 'theme_color': '#0F4C5C',
                                                                        'icons': [{'src': u('img/icon-192.png'), 'sizes': '192x192', 'type': 'image/png'},
                                                                                  {'src': u('img/icon-512.png'), 'sizes': '512x512', 'type': 'image/png'}]}))


def check_keys():
    bad = []
    for c, m in C.items():
        for n in ('UI', 'HOME', 'SERVICES', 'SERVICES_HUB', 'QUOTES', 'REVIEWS', 'ABOUT', 'FAQ_PAGE', 'CONTACT', 'AREAS_HUB', 'AREAS', 'AREA_UI', 'ARTICLES', 'ARTICLES_HUB', 'PRIVACY', 'NOT_FOUND', 'SCHEMA', 'CALL_LINE'):
            if not hasattr(m, n):
                bad.append(f'{c}: missing {n}'); continue
            ev, mv = getattr(EN, n), getattr(m, n)
            if isinstance(ev, dict) and set(ev) - set(mv):
                bad.append(f'{c}: {n} missing {sorted(set(ev) - set(mv))}')
        if [s['slug'] for s in m.SERVICES] != SVC_SLUGS: bad.append(f'{c}: service slugs differ')
        if [s['slug'] for s in m.AREAS] != AREA_SLUGS: bad.append(f'{c}: area slugs differ')
        if [s['slug'] for s in m.ARTICLES] != ART_SLUGS: bad.append(f'{c}: article slugs differ')
        if [q['text'] for q in m.QUOTES] != [q['text'] for q in EN.QUOTES]: bad.append(f'{c}: review quotes must stay verbatim English')
    if bad:
        raise SystemExit('KEY CHECK FAILED:\n' + '\n'.join(bad))


def main():
    check_keys()
    if os.path.isdir(DIST):
        shutil.rmtree(DIST)
    os.makedirs(DIST)
    shutil.copytree(os.path.join(HERE, 'fonts'), os.path.join(DIST, 'fonts'))
    shutil.copy(os.path.join(HERE, 'site.css'), DIST)
    shutil.copy(os.path.join(HERE, 'site.js'), DIST)
    shutil.copy(os.path.join(HERE, 'home.css'), DIST)
    make_images()
    cta = open('/mnt/project-files/templates/new-site-starter/p1-cta.js').read().replace("var SITE='SLUG'", "var SITE='ar-protechnic'")
    cta = re.sub(r'^/\*.*?\*/\s*', '/* tap counter */\n', cta, count=1, flags=re.S)  # white label: drop template header comment
    assert "var SITE='ar-protechnic'" in cta
    open(os.path.join(DIST, 'p1-cta.js'), 'w').write(cta)
    V.update(home=vhash(os.path.join(DIST, 'home.css')), css=vhash(os.path.join(DIST, 'site.css')), js=vhash(os.path.join(DIST, 'site.js')), cta=vhash(os.path.join(DIST, 'p1-cta.js')),
             fav=vhash(os.path.join(DIST, 'img/favicon.svg')), touch=vhash(os.path.join(DIST, 'img/apple-touch-icon.png')))
    V.update({'art_' + sl: vhash(os.path.join(DIST, 'images', 'articles', sl + '.webp')) for sl in ART_SLUGS})
    built = {}
    for L in LANGS:
        for p in PAGES:
            if p == '': h = page_home(L)
            elif p == 'services/': h = page_services_hub(L)
            elif p.startswith('services/'): h = page_service(L, p.split('/')[1])
            elif p == 'reviews/': h = page_reviews(L)
            elif p == 'about/': h = page_about(L)
            elif p == 'faq/': h = page_faq(L)
            elif p == 'contact/': h = page_contact(L)
            elif p == 'areas/': h = page_areas_hub(L)
            elif p.startswith('areas/'): h = page_area(L, p.split('/')[1])
            elif p == 'articles/': h = page_articles(L)
            elif p.startswith('articles/'): h = page_article(L, p.split('/')[1])
            elif p == I18N.PRIVACY_PATH: h = page_privacy(L)
            sp = I18N.page_path(L, p)
            out = os.path.join(DIST, sp, 'index.html')
            os.makedirs(os.path.dirname(out), exist_ok=True)
            open(out, 'w').write(h)
            built[sp] = h
    open(os.path.join(DIST, '404.html'), 'w').write(page_404())
    open(os.path.join(DIST, 'sitemap.xml'), 'w').write(golive.sitemap_xml(CFG, PAGES, BUILD_DATE))
    open(os.path.join(DIST, 'robots.txt'), 'w').write(golive.robots_txt(CFG))
    llms = golive.llms_header(CFG, FACTS['name'] + ', Desa Tun Razak, Kuala Lumpur', EN.LLMS['summary'])
    for L in LANGS:
        llms += f"\n## {L['name']}\n"
        for p in PAGES:
            sp = I18N.page_path(L, p)
            t = re.search(r'<title>(.*?)</title>', built[sp]).group(1)
            llms += f'- [{html.unescape(t)}]({absu(sp)})\n'
    open(os.path.join(DIST, 'llms.txt'), 'w').write(llms)
    area_pkg = {'client_id': 'ar-protechnic', 'country': 'MY', 'domain': FACTS['future_live_domain'], 'translations_required': True,
                'business': {'name': FACTS['name'], 'address': FACTS['street'], 'town': FACTS['city'], 'state': FACTS['state'], 'schema_type': 'AutoRepair'},
                'pages': [{'slug': a['slug'], 'url_path': 'areas/' + a['slug'] + '/', 'service': 'Car repair', 'area': a['area'], 'distance_km': a['km'],
                           'title': a['title'], 'meta_description': a['desc'], 'h1': a['h1'], 'intro': a['intro'], 'directions': a['directions'],
                           'services_offered': [s['name'] for s in EN.SERVICES], 'whatsapp_text': EN.CALL_LINE,
                           'translations': {c: {'h1': next(x for x in C[c].AREAS if x['slug'] == a['slug'])['h1']} for c in C if c != 'en'}} for a in EN.AREAS]}
    json.dump(area_pkg, open(os.path.join(HERE, 'area-pages.json'), 'w'), ensure_ascii=False, indent=1)
    probs = I18N.check_twins(set(built)) + I18N.check_privacy(set(built), built)
    if probs:
        raise SystemExit('GATE FAILED:\n' + '\n'.join(probs))
    print(f'built {len(built)} pages + 404 into {os.path.abspath(DIST)}')


if __name__ == '__main__':
    main()
