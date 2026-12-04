#!/usr/bin/env python3
"""TLN Motor World (Skudai, Johor) AutoSEO preview build, 4 Dec 2026.

Template-first: one head, header, footer, CTA helper and schema helper render every page in every language.
Copy: strings_en.py + areas_en.py + cars_en.py written once in English; *_ms.py / *_zh.py are cheap translations with
the same keys (Rule 6). Facts: facts.json only. Go-live: site.json via autoseo-template/golive (one switch, OFF).
Photos: the client's own Instagram posts (resources/photos), converted to webp in img/p/.
Run: python3 build.py            -> ../dist/   (TLN_LANGS=en for a quick English-only design pass)
"""
import hashlib, html, importlib, json, math, os, re, shutil, sys, urllib.parse
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
TPL = '/mnt/project-files/autoseo-template'
sys.path[:0] = [HERE, TPL, TPL + '/golive', TPL + '/privacy']
import autoseo_i18n as I18N  # noqa: E402
import golive  # noqa: E402
import privacy_page as PV  # noqa: E402
import reviews as RV  # noqa: E402
from PIL import Image  # noqa: E402

DIST = os.environ.get('TLN_DIST') or os.path.join(HERE, '..', 'dist')
FACTS = json.load(open(os.path.join(HERE, 'facts.json')))
CFG = golive.load(os.path.join(HERE, 'site.json'))
P, BASE = golive.build_base(os.path.join(HERE, 'site.json'))
LANGS = I18N.build_langs(True)   # Malaysian address: EN + BM + 中文 (Rule 6)
if os.environ.get('TLN_LANGS'):
    LANGS = [L for L in LANGS if L['code'] in os.environ['TLN_LANGS'].split(',')]
TODAY = date.today().isoformat()
E = html.escape


def mod(name, c):
    return importlib.import_module(f'{name}_{c}')


S = {L['code']: mod('strings', L['code']) for L in LANGS}
AREAS = {L['code']: mod('areas', L['code']).AREAS for L in LANGS}
CARS = {L['code']: mod('cars', L['code']).CARS for L in LANGS}
SVC = {c: {s['slug']: s for s in m.SERVICES} for c, m in S.items()}
SVC_SLUGS = [s['slug'] for s in S['en'].SERVICES]
CAR_SLUGS = [x['slug'] for x in CARS['en']]
AREA_SLUGS = [a['slug'] for a in AREAS['en']]
CAR_PHOTO = {'porsche-service-skudai': 'gp-porsche-calipers', 'mercedes-service-skudai': 'ig-C1jc7ERysEM',
             'bmw-service-skudai': 'ig-Dfmf83Vkofd', 'audi-service-skudai': 'ig-CuqR3S2SFxA'}
HERO = 'gp-front'
# Real photos from the business's own Google Business Profile uploads (Edwin 4 Dec: real photos, no AI or drawn graphics)
GP_ALT = {
    'gp-front': {'en': 'TLN Motor World workshop front on Jalan Bistari 9, Taman Industri Jaya, with Porsche cars parked outside',
                 'ms': 'Bahagian depan bengkel TLN Motor World di Jalan Bistari 9, Taman Industri Jaya, dengan kereta Porsche di luar',
                 'zh': 'TLN Motor World 位于 Taman Industri Jaya 的 Jalan Bistari 9 修车厂门口，外面停着 Porsche'},
    'gp-718': {'en': 'Yellow Porsche 718 Cayman outside the TLN Motor World workshop',
               'ms': 'Porsche 718 Cayman kuning di luar bengkel TLN Motor World',
               'zh': '停在 TLN Motor World 修车厂外的黄色 Porsche 718 Cayman'},
    'gp-castrol-911': {'en': 'Black Porsche 911 outside the TLN Motor World service centre with Castrol Auto Service signage',
                       'ms': 'Porsche 911 hitam di luar pusat servis TLN Motor World dengan papan tanda Castrol Auto Service',
                       'zh': 'TLN Motor World 服务中心外的黑色 Porsche 911，门口挂着 Castrol Auto Service 招牌'},
    'gp-civic-fl5': {'en': 'Black Honda Civic Type R with the bonnet open outside the TLN Motor World workshop',
                     'ms': 'Honda Civic Type R hitam dengan bonet terbuka di luar bengkel TLN Motor World',
                     'zh': 'TLN Motor World 修车厂外打开引擎盖的黑色 Honda Civic Type R'},
    'gp-alphard': {'en': 'Toyota Alphard on the lift with a set of performance coilovers laid out in front',
                   'ms': 'Toyota Alphard di atas lif dengan set coilover prestasi di hadapannya',
                   'zh': '升降机上的 Toyota Alphard，前面摆着一套性能避震'},
    'gp-caliper': {'en': 'Orange Inspeed big brake caliper with a slotted two-piece disc',
                   'ms': 'Kaliper brek besar Inspeed oren dengan cakera dua keping beralur',
                   'zh': '橙色 Inspeed 大卡钳与开槽双片式刹车盘'},
    'gp-porsche-calipers': {'en': 'Red Porsche brake caliper behind a black multi-spoke wheel',
                            'ms': 'Kaliper brek Porsche merah di sebalik rim hitam',
                            'zh': '黑色多辐轮圈后的红色 Porsche 刹车卡钳'},
    'gp-typer-line': {'en': 'Honda Civic Type R, Toyota GR Supra and Civic parked outside the TLN Motor World workshop',
                      'ms': 'Honda Civic Type R, Toyota GR Supra dan Civic diparkir di luar bengkel TLN Motor World',
                      'zh': '停在 TLN Motor World 修车厂外的 Honda Civic Type R、Toyota GR Supra 和 Civic'},
}
SVC_GP = {'european-car-service-skudai': 'gp-718', 'oil-change-skudai': 'gp-castrol-911',
          'car-repair-diagnostics-skudai': 'gp-civic-fl5', 'performance-upgrades-skudai': 'gp-alphard',
          'brake-upgrade-skudai': 'gp-caliper'}
for _c, _m in S.items():
    _m.HOME['hero_alt'] = GP_ALT[HERO][_c]
    for _sv in _m.SERVICES:
        if _sv['slug'] in SVC_GP:
            _sv['photo'] = SVC_GP[_sv['slug']]; _sv['photo_alt'] = GP_ALT[_sv['photo']][_c]

PAGES = ([''] + ['services/'] + [s + '/' for s in SVC_SLUGS] + ['cars/'] + ['cars/' + s + '/' for s in CAR_SLUGS]
         + ['work/', 'areas/'] + ['areas/' + a + '/' for a in AREA_SLUGS] + ['about/', 'contact/', 'articles/', I18N.PRIVACY_PATH])


def u(p=''):
    return P + '/' + p


def lp(L, p=''):
    return u(I18N.page_path(L, p))


def absu(p=''):
    return CFG.canon(p)


def vhash(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()[:8]


V = {}
PH = {}   # photo key -> {'w': [(width, file)], 'size': (w, h)}


# ---------------------------------------------------------------- photos (client's own Instagram posts)
def prep_photos():
    src = os.path.join(HERE, '..', 'resources', 'photos')
    out = os.path.join(HERE, 'img', 'p')
    os.makedirs(out, exist_ok=True)
    for f in sorted(os.listdir(src)) if os.path.isdir(src) else []:
        if not f.startswith(('ig-', 'gp-')) or not f.endswith('.jpg'):
            continue
        key = f[:-4]
        im = Image.open(os.path.join(src, f)).convert('RGB')
        variants = []
        for w in (480, 800):
            if w > im.width and variants:
                continue
            ww = min(w, im.width)
            name = f'{key}-{w}.webp'
            dst = os.path.join(out, name)
            if not os.path.exists(dst):
                im.resize((ww, round(im.height * ww / im.width)), Image.LANCZOS).save(dst, 'WEBP', quality=80, method=6)
            variants.append((ww, name))
        PH[key] = {'w': variants, 'size': (im.width, im.height)}


def pic(key, alt, sizes='(min-width: 900px) 480px, 92vw', eager=False, cls=''):
    if key not in PH:
        return f'<span class="nophoto{" " + cls if cls else ""}" role="img" aria-label="{E(alt)}"></span>'
    vs = PH[key]['w']
    w0, f0 = vs[0]
    h0 = round(PH[key]['size'][1] * w0 / PH[key]['size'][0])
    srcset = ', '.join(f'{u("img/p/" + f)} {w}w' for w, f in vs)
    load = 'fetchpriority="high" decoding="async"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ''
    return f'<img{c} src="{u("img/p/" + vs[-1][1] if eager else "img/p/" + f0)}" srcset="{srcset}" sizes="{sizes}" width="{w0}" height="{h0}" alt="{E(alt)}" {load}>'


SPRITE = '''<svg class="sprite" aria-hidden="true" focusable="false"><defs>
<symbol id="i-wa" viewBox="0 0 24 24"><path d="M12 3.2a8.8 8.8 0 0 0-7.6 13.2L3.3 20.7l4.4-1.1A8.8 8.8 0 1 0 12 3.2z"/><path d="M9 8.3c.3-.6.6-.6.9-.6h.5c.2 0 .4 0 .6.5l.7 1.7c.1.2.1.4 0 .6l-.5.7c-.1.2-.2.3 0 .6.4.8 1.6 2 2.6 2.4.3.1.4.1.6-.1l.7-.8c.2-.2.4-.2.6-.1l1.6.8c.3.1.4.2.4.4 0 .5-.3 1.4-1.2 1.8-.7.3-1.6.4-3.6-.6-2.4-1.2-3.9-3.6-4.1-4-.2-.4-.8-1.4-.8-2.4 0-.8.2-1.3.4-1.6z"/></symbol>
<symbol id="i-phone" viewBox="0 0 24 24"><path d="M6.5 3.5h3l1.5 4-2 1.3a11 11 0 0 0 6.2 6.2l1.3-2 4 1.5v3a2 2 0 0 1-2.2 2A17 17 0 0 1 4.5 5.7a2 2 0 0 1 2-2.2z"/></symbol>
<symbol id="i-pin" viewBox="0 0 24 24"><path d="M12 21s-6.5-6.2-6.5-11.2a6.5 6.5 0 0 1 13 0C18.5 14.8 12 21 12 21z"/><circle cx="12" cy="9.8" r="2.3"/></symbol>
<symbol id="i-clock" viewBox="0 0 24 24"><circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/></symbol>
<symbol id="i-arrow" viewBox="0 0 24 24"><path d="M5 12h13M13 6.5l5.5 5.5-5.5 5.5"/></symbol>
<symbol id="i-chev" viewBox="0 0 24 24"><path d="M9.5 6l6 6-6 6"/></symbol>
<symbol id="i-plus" viewBox="0 0 24 24"><path d="M12 5v14M5 12h14"/></symbol>
<symbol id="i-check" viewBox="0 0 24 24"><path d="M4.5 12.5l4.5 4.5 10.5-11"/></symbol>
<symbol id="i-menu" viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16"/></symbol>
<symbol id="i-play" viewBox="0 0 24 24"><path d="M7 4.5v15l12.5-7.5z"/></symbol>
<symbol id="i-star" viewBox="0 0 24 24"><path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z"/></symbol>
<symbol id="i-ig" viewBox="0 0 24 24"><rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r=".9"/></symbol>
<symbol id="i-fb" viewBox="0 0 24 24"><path d="M14 8.5h2.5V5H14a3.5 3.5 0 0 0-3.5 3.5V11H8v3.5h2.5V21H14v-6.5h2.5L17 11h-3V9a.5.5 0 0 1 .5-.5z"/></symbol>
</defs></svg>'''


def ico(name, cls='ico'):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{name}"/></svg>'


def wordmark(cls='wm'):
    return f'<span class="{cls}"><b>TLN</b><span>Motor World</span></span>'


# ---------------------------------------------------------------- CTAs (tracked by p1-cta.js; data-ref per placement)
def wa(L, text, ref, label=None, cls='btn btn-wa'):
    ui = S[L['code']].UI
    href = f'https://wa.me/{FACTS["whatsapp"]}?text=' + urllib.parse.quote(text)
    return (f'<a class="{cls}" href="{href}" target="_blank" rel="noopener" data-cta="whatsapp" data-ref="{ref}" aria-label="{E(ui["wa_aria"])}">'
            f'{ico("wa")}<span>{E(label or ui["wa"])}</span></a>')


def call(L, ref, cls='btn btn-call', label=None, e164=None):
    ui = S[L['code']].UI
    return (f'<a class="{cls}" href="tel:{e164 or FACTS["phone_e164"]}" data-cta="call" data-ref="{ref}" aria-label="{E(ui["call_aria"])}">'
            f'{ico("phone")}<span>{E(label or ui["call"])}</span></a>')


def cta_row(L, text, ref, hero=False, label=None):
    h = ' data-hero-cta' if hero else ''
    return f'<div class="cta-row"{h}>{wa(L, text, ref, label)}{call(L, ref + "-call")}</div>'


def reviews_btn(L, ref):
    ui = S[L['code']].UI
    return (f'<a class="g-reviews" href="{E(FACTS["google_reviews_url"])}" target="_blank" rel="noopener" data-cta="maps" data-ref="{ref}">'
            f'{ico("star")}<span>{E(ui["reviews"])}</span></a>')


# ---------------------------------------------------------------- schema
def business_node(L):
    c = L['code']; m = S[c]
    return {
        '@type': 'AutoRepair', '@id': golive.jsonld_id(CFG), 'name': FACTS['name'], 'alternateName': FACTS['short'],
        'description': m.SCHEMA['desc'], 'url': absu(I18N.page_path(L, '')), 'telephone': FACTS['phone_e164'],
        'image': CFG.og_image(),
        'address': {'@type': 'PostalAddress', 'streetAddress': FACTS['street'], 'postalCode': FACTS['postcode'],
                    'addressLocality': FACTS['city'], 'addressRegion': FACTS['state'], 'addressCountry': FACTS['country']},
        'openingHoursSpecification': [{'@type': 'OpeningHoursSpecification', 'dayOfWeek': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'],
                                       'opens': '10:00', 'closes': '17:00'}],
        'sameAs': [FACTS['facebook'], FACTS['instagram']],
        'areaServed': [{'@type': 'Place', 'name': a['area']} for a in AREAS['en']],
        'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': m.SCHEMA['catalog'], 'itemListElement': [
            {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': SVC[c][s]['name'], 'url': absu(I18N.page_path(L, s + '/'))}} for s in SVC_SLUGS]},
    }   # geo, priceRange, aggregateRating, review: omitted (not verified / never claimed)


def service_node(L, name, path, desc):
    return {'@type': 'Service', 'name': name, 'description': desc, 'url': absu(I18N.page_path(L, path)),
            'provider': {'@id': golive.jsonld_id(CFG)}, 'areaServed': {'@type': 'City', 'name': 'Skudai'}}


def faq_node(items):
    return {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': f['q'], 'acceptedAnswer': {'@type': 'Answer', 'text': f['a']}} for f in items]}


def crumbs_node(L, trail):
    return {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': absu(I18N.page_path(L, p))} for i, (n, p) in enumerate(trail)]}


def ld(graph):
    return '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False).replace('</', '<\\/') + '</script>'


# ---------------------------------------------------------------- shared head / header / footer
def head(L, path, title, desc, graph, preload=None, robots='noindex, nofollow', share=True):
    tags = golive.head_tags(CFG, path, L['code']) if share else ''
    pre = ''
    if preload and preload in PH:
        vs = PH[preload]['w']
        pre = f'<link rel="preload" as="image" href="{u("img/p/" + vs[-1][1])}" imagesrcset="{", ".join(u("img/p/" + f) + f" {w}w" for w, f in vs)}" imagesizes="100vw" fetchpriority="high">\n'
    return f'''<!doctype html>
<html lang="{L['hreflang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="robots" content="{robots}">
<meta name="theme-color" content="#1A1C1F">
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
<link rel="preload" href="{u('fonts/unbounded-700.woff2')}" as="font" type="font/woff2" crossorigin>
{pre}<link rel="stylesheet" href="{u('site.css')}?v={V['css']}">
{ld(graph)}
</head>
<body class="l-{L['code']}">
<a class="skip" href="#main">{E(S[L['code']].UI['skip'])}</a>
{SPRITE}'''


def header(L, path, over=False):
    c = L['code']; ui = S[c].UI
    sw = I18N.switcher(u, path, L, ui['lang_aria'])
    nav = [('services/', ui['nav_services']), ('cars/', ui['nav_cars']), ('work/', ui['nav_work']), ('areas/', ui['nav_areas']), ('about/', ui['nav_about']), ('contact/', ui['nav_contact'])]
    navh = ''.join(f'<a href="{lp(L, p)}"{" aria-current=\"page\"" if p == path else ""}>{E(t)}</a>' for p, t in nav)
    sheet_svc = ''.join(f'<a href="{lp(L, s + "/")}">{E(SVC[c][s]["name"])}</a>' for s in SVC_SLUGS)
    sheet_main = ''.join(f'<a href="{lp(L, p)}">{E(t)}</a>' for p, t in nav[1:] + [('articles/', ui['articles'])])
    return f'''<header class="hd{' over' if over else ''}" data-ref="header"><div class="wrap">
<a class="brand" href="{lp(L, '')}" aria-label="{E(FACTS['short'])}">{wordmark()}</a>
<nav class="nav" aria-label="{E(ui['menu'])}">{navh}</nav>
{sw}
{wa(L, S[c].HOME['wa'], 'nav', cls='btn btn-wa hd-wa')}
<details class="menu"><summary aria-label="{E(ui['menu'])}">{ico('menu')}</summary><div class="sheet">
<div class="sheet-col"><p class="sheet-h">{E(ui['nav_services'])}</p>{sheet_svc}</div>
<div class="sheet-col">{sheet_main}</div>
<div class="sheet-cta">{wa(L, S[c].HOME['wa'], 'menu', ui['wa_long'])}{call(L, 'menu-call')}</div>
</div></details>
</div></header>'''


ARC_R = 150


def arc_svg(text, cls='arc', r=ARC_R):
    return ''  # Edwin 4 Dec: no drawn graphics over real photos

def _arc_svg_unused(text, cls='arc', r=ARC_R):
    """Tyre-sidewall lettering on a circle (decorative, aria-hidden; the H1 carries the words)."""
    size = r * 2 + 40
    c = size / 2
    return (f'<svg class="{cls}" viewBox="0 0 {size} {size}" aria-hidden="true" focusable="false">'
            f'<defs><path id="arcp-{cls}" d="M {c - r},{c} a {r},{r} 0 1,1 {2 * r},0 a {r},{r} 0 1,1 -{2 * r},0"/></defs>'
            f'<circle cx="{c}" cy="{c}" r="{r + 16}" class="arc-ring"/><circle cx="{c}" cy="{c}" r="{r - 16}" class="arc-ring"/>'
            f'<g class="arc-spin"><text><textPath href="#arcp-{cls}" textLength="{round(2 * math.pi * r - 4)}" lengthAdjust="spacing">{E(text)}</textPath></text></g></svg>')


def footer(L):
    c = L['code']; m = S[c]; ui = m.UI
    svc = ''.join(f'<li><a href="{lp(L, s + "/")}">{E(SVC[c][s]["name"])}</a></li>' for s in SVC_SLUGS)
    cars = ''.join(f'<li><a href="{lp(L, "cars/" + x["slug"] + "/")}">{E(x["name"])}</a></li>' for x in CARS[c])
    site = ''.join(f'<li><a href="{lp(L, p)}">{E(t)}</a></li>' for p, t in [('', ui['home']), ('work/', ui['nav_work']), ('areas/', ui['nav_areas']), ('about/', ui['nav_about']), ('contact/', ui['nav_contact']), ('articles/', ui['articles'])])
    maps = 'https://www.google.com/maps/search/?api=1&query=' + urllib.parse.quote(FACTS['maps_query']) + '&query_place_id=' + FACTS['google_place_id']
    return f'''<footer class="ft" data-ref="footer">
<div class="kerb" aria-hidden="true"></div>
<div class="wrap">
<div class="ft-top">{arc_svg(S[c].HOME['arc'], 'arc ft-arc', 110)}<div class="ft-id">{wordmark('wm wm-lg')}<p>{E(ui['brand_sub'])}</p>
<div class="ft-cta">{wa(L, m.HOME['wa'], 'footer')}{call(L, 'footer-call')}</div>
<div class="ft-rev">{reviews_btn(L, 'footer-reviews')}<a class="g-write" href="{E(FACTS['google_write_review'])}" target="_blank" rel="noopener" data-cta="maps" data-ref="footer-write-review">{E(ui['review_write'])}</a></div></div></div>
<div class="cols">
<div><h2>{E(ui['address_label'])}</h2><p>{E(FACTS['address_line'])}</p><p><a href="{maps}" target="_blank" rel="noopener" data-cta="map" data-ref="footer-map">{E(ui['map'])}</a><br><a href="{FACTS['waze']}" target="_blank" rel="noopener" data-cta="map" data-ref="footer-waze">{E(ui['waze'])}</a></p>
<h2>{E(ui['hours_label'])}</h2><p>{E(m.CONTACT['hours'])}</p>
<h2>{E(ui['phone_label'])}</h2><p><a href="tel:{FACTS['phone_e164']}" data-cta="call" data-ref="footer-tel">{E(FACTS['phone_display'])}</a><br><a href="tel:{FACTS['phone2_e164']}" data-cta="call" data-ref="footer-tel2">{E(FACTS['phone2_display'])}</a></p>
<p class="social"><a href="{FACTS['instagram']}" target="_blank" rel="noopener" aria-label="Instagram">{ico('ig')}</a><a href="{FACTS['facebook']}" target="_blank" rel="noopener" aria-label="Facebook">{ico('fb')}</a></p></div>
<div><h2>{E(ui['footer_services'])}</h2><ul>{svc}</ul><h2>{E(ui['footer_cars'])}</h2><ul>{cars}</ul></div>
<div><h2>{E(ui['footer_site'])}</h2><ul>{site}<li>{I18N.privacy_link(u, L)}</li></ul></div>
</div>
<div class="credit"><span>&copy; {date.today().year} {E(FACTS['name'])} {E(FACTS['reg'])}</span><a href="https://autoseo.my/">{E(ui['footer_credit'])}</a></div>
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
    return h + '<div class="faq">' + ''.join(f'<details><summary><span>{E(f["q"])}</span>{ico("plus")}</summary><p>{E(f["a"])}</p></details>' for f in items) + '</div>'


def ticks(items):
    return '<ul class="ticks">' + ''.join(f'<li>{ico("check")}<span>{E(t)}</span></li>' for t in items) + '</ul>'


def crumbs(L, trail):
    parts = [f'<a href="{lp(L, p)}">{E(n)}</a>' for n, p in trail[:-1]] + [f'<span aria-current="page">{E(trail[-1][0])}</span>']
    return '<nav class="crumbs" aria-label="Breadcrumb">' + '<span class="cs" aria-hidden="true">/</span>'.join(parts) + '</nav>'


def fmt_date(L, iso):
    y, mth, d = iso.split('-')
    if L['code'] == 'zh':
        return f'{y}年{int(mth)}月{int(d)}日'
    names = S[L['code']].MONTHS
    return f'{int(d)} {names[int(mth) - 1]} {y}'


def job_card(L, j, cls='job'):
    c = L['code']; ui = S[c].UI
    vid = f'<span class="vbadge">{ico("play")}<span>{E(ui["video_thumb"])}</span></span>' if j.get('video') else ''
    link = j.get('video') or f'https://www.instagram.com/p/{j["id"]}/'
    return (f'<article class="{cls}"><a class="job-ph" href="{link}" target="_blank" rel="noopener" aria-label="{E(ui["on_ig"])}: {E(j["car"])}">{pic("ig-" + j["id"], j["car"], "(min-width: 900px) 320px, 76vw")}{vid}</a>'
            f'<div class="job-tx"><time datetime="{j["date"]}">{E(fmt_date(L, j["date"]))}</time><h3>{E(j["car"])}</h3><p>{E(j["what"])}</p>'
            f'<a class="tlink" href="{lp(L, j["svc"] + "/")}">{E(SVC[c][j["svc"]]["name"])}{ico("arrow")}</a></div></article>')


def rail(L, rid, items_html):
    ui = S[L['code']].UI
    return (f'<div class="rail-wrap"><div class="glide" id="{rid}" role="region" aria-label="{E(ui["carousel_aria"])}" tabindex="0">{items_html}</div>'
            f'<div class="rail-ctl" data-rail-ctl="{rid}"><button type="button" class="prev" aria-label="{E(ui["prev"])}">{ico("chev")}</button>'
            f'<div class="dots" aria-hidden="true"></div><button type="button" class="next" aria-label="{E(ui["next"])}">{ico("chev")}</button></div></div>')


def pit_board(L, slugs, ref='board'):
    c = L['code']; m = S[c]
    rows = ''
    for i, s in enumerate(slugs):
        sv = SVC[c][s]
        rows += (f'<li><a class="pit" href="{lp(L, s + "/")}"><span class="pit-n">{i + 1:02d}</span><span class="pit-t"><b>{E(sv["name"])}</b><span>{E(sv["board_line"])}</span></span>'
                 f'<span class="pit-ph">{pic(sv["photo"], sv["photo_alt"], "160px")}</span>{ico("arrow", "ico pit-go")}</a></li>')
    return f'<ol class="pits">{rows}</ol>'


def racing_line(L):
    pr = S[L['code']].PROCESS
    steps = ''.join(f'<li><span class="rl-dot" aria-hidden="true"></span><h3>{E(s["t"])}</h3><p>{E(s["d"])}</p></li>' for s in pr['steps'])
    return (f'<section class="sec process"><div class="wrap"><div class="sec-head"><h2>{E(pr["h2"])}</h2><p>{E(pr["p"])}</p></div>'
            f'<div class="rl"><svg class="rl-line" viewBox="0 0 1000 120" preserveAspectRatio="none" aria-hidden="true"><path d="M0 90 C 180 90, 220 20, 400 30 S 640 110, 780 70 S 920 20, 1000 30"/></svg>'
            f'<ol class="rl-steps">{steps}</ol></div></div></section>')


def cta_band(L, wa_text, ref='cta-band'):
    m = S[L['code']]
    return (f'<section class="cta-band"><div class="wrap"><div><h2>{E(m.HOME["cta_h2"])}</h2><p>{E(m.HOME["cta_p"])}</p></div>'
            f'{cta_row(L, wa_text, ref)}</div></section>')


def visit_block(L, ref='visit'):
    c = L['code']; m = S[c]; ui = m.UI
    maps = 'https://www.google.com/maps/search/?api=1&query=' + urllib.parse.quote(FACTS['maps_query']) + '&query_place_id=' + FACTS['google_place_id']
    return (f'<div class="visit"><div class="visit-tx"><h2>{E(m.HOME["visit_h2"])}</h2>'
            f'<p class="vi">{ico("pin")}<span>{E(FACTS["address_line"])}</span></p>'
            f'<p class="vi">{ico("clock")}<span>{E(m.CONTACT["hours"])}</span></p>'
            f'<p class="vi">{ico("phone")}<span><a href="tel:{FACTS["phone_e164"]}" data-cta="call" data-ref="{ref}-tel">{E(FACTS["phone_display"])}</a> / <a href="tel:{FACTS["phone2_e164"]}" data-cta="call" data-ref="{ref}-tel2">{E(FACTS["phone2_display"])}</a></span></p>'
            f'<p class="vlinks"><a class="tlink" href="{maps}" target="_blank" rel="noopener" data-cta="map" data-ref="{ref}-map">{E(ui["map"])}{ico("arrow")}</a>'
            f'<a class="tlink" href="{FACTS["waze"]}" target="_blank" rel="noopener" data-cta="map" data-ref="{ref}-waze">{E(ui["waze"])}{ico("arrow")}</a></p>'
            f'{reviews_btn(L, ref + "-reviews")}</div>'
            f'<div class="map" data-map="{E(FACTS["map_embed"])}" data-title="{E(FACTS["short"])}"><a class="map-open" href="{maps}" target="_blank" rel="noopener" data-cta="map" data-ref="{ref}-mapcard">{ico("pin")}<span>{E(ui["map"])}</span></a></div></div>')


def side(L, wa_text, ref, related):
    c = L['code']; m = S[c]; ui = m.UI
    rel = ''.join(f'<li><a href="{lp(L, s + "/")}">{E(SVC[c][s]["name"])}{ico("arrow")}</a></li>' for s in related)
    return (f'<aside class="side"><div class="side-box dark"><h2>{E(m.HOME["cta_h2"])}</h2><p>{E(m.HOME["cta_p"])}</p>{wa(L, wa_text, ref, ui["wa_book"])}{call(L, ref + "-call")}</div>'
            f'<div class="side-box"><h2>{E(ui["related"])}</h2><ul class="rel">{rel}</ul></div></aside>')


def phero(L, trail, h1, lead, photo=None, alt='', wa_text=None, ref='hero'):
    ph = f'<div class="ph-img">{pic(photo, alt, "(min-width: 900px) 46vw, 100vw", eager=True)}</div>' if photo else ''
    cta = cta_row(L, wa_text, ref, hero=True) if wa_text else ''
    return (f'<section class="phero{" has-ph" if photo else ""}"><div class="wrap"><div class="ph-tx">{crumbs(L, trail)}<h1>{E(h1)}</h1><p class="lead">{E(lead)}</p>{cta}</div>{ph}</div></section>')


# ---------------------------------------------------------------- pages
def page_home(L):
    c = L['code']; m = S[c]; h = m.HOME; ui = m.UI
    hero = f'''<section class="hero"><div class="hero-ph">{pic(HERO, h['hero_alt'], '100vw', eager=True)}</div><div class="hero-shade"></div>
<div class="wrap hero-in">{arc_svg(h['arc'])}<div class="hero-tx"><h1>{E(h['h1'])}</h1><p class="lead">{E(h['lead'])}</p>{cta_row(L, h['wa'], 'hero', hero=True)}</div></div></section>'''
    marques = ['Mercedes-AMG', 'BMW', 'Porsche', 'Audi', 'Lamborghini', 'Toyota GR', 'Honda Type R']
    strip = f'<section class="marques" aria-label="{E(h["marques_label"])}"><div class="mq-track">' + ''.join(f'<span>{E(x)}</span>' for x in marques * 2) + '</div></section>'
    board = f'''<section class="sec" id="services"><div class="wrap"><div class="sec-head"><h2>{E(h['board_h2'])}</h2><p>{E(h['board_p'])}</p></div>
{pit_board(L, SVC_SLUGS)}</div></section>'''
    jobs = ''.join(job_card(L, j) for j in m.JOBS if 'ig-' + j['id'] in PH)
    joblog = f'''<section class="sec dark" id="jobs"><div class="wrap"><div class="sec-head"><h2>{E(h['jobs_h2'])}</h2><p>{E(h['jobs_p'])}</p></div>
{rail(L, 'rail-jobs', jobs)}<p class="more"><a class="tlink" href="{lp(L, 'work/')}">{E(ui['all_jobs'])}{ico('arrow')}</a></p></div></section>'''
    cars = ''.join(f'<li><a href="{lp(L, "cars/" + x["slug"] + "/")}"><span class="car-n">{E(x["name"])}</span><span class="car-l">{E(x["lead"])}</span>{ico("arrow")}</a></li>' for x in CARS[c])
    carsec = f'''<section class="sec"><div class="wrap split"><div class="sec-head"><h2>{E(h['cars_h2'])}</h2><p>{E(h['cars_p'])}</p></div><ul class="carlist">{cars}</ul></div></section>'''
    rows = ''.join(f'<li><code>{E(r["code"])}</code><span>{E(r["label"])}</span></li>' for r in h['tyre_rows'])
    tyre = f'''<section class="sec tyre"><div class="wrap split"><div class="tyre-ph">{pic('ig-Dfmf83Vkofd', SVC[c]['rims-tyres-skudai']['photo_alt'], '(min-width: 900px) 40vw, 92vw')}</div>
<div><h2>{E(h['tyre_h2'])}</h2><p>{E(h['tyre_p'])}</p><ul class="sizes">{rows}</ul><p class="note">{E(h['tyre_note'])}</p>{wa(L, SVC[c]['rims-tyres-skudai']['wa'], 'tyre', ui['wa_quote'])}</div></div></section>'''
    chips = ''.join(f'<li><a href="{lp(L, "areas/" + a["slug"] + "/")}">{E(a["area"])}<small>{E(ui["km"].format(km=a["distance_km"]))}</small></a></li>' for a in AREAS[c])
    areas = f'''<section class="sec alt"><div class="wrap"><div class="sec-head"><h2>{E(h['areas_h2'])}</h2><p>{E(h['areas_p'])}</p></div><ul class="chips">{chips}</ul>
{visit_block(L)}</div></section>'''
    faq = f'<section class="sec"><div class="wrap narrow">{faq_html(L, h["faqs"])}</div></section>'
    graph = [business_node(L), {'@type': 'WebSite', 'name': FACTS['short'], 'url': absu(I18N.page_path(L, ''))}, faq_node(h['faqs'])]
    body = f'''{header(L, '', over=True)}
<main id="main">{hero}{strip}{board}{joblog}{carsec}{tyre}{racing_line(L)}{areas}{faq}{cta_band(L, h['wa'])}</main>
{footer(L)}'''
    return head(L, '', h['title'], h['desc'], graph, preload=HERO) + body


def page_service(L, slug):
    c = L['code']; m = S[c]; ui = m.UI; sv = SVC[c][slug]; path = slug + '/'
    trail = [(ui['home'], ''), (ui['nav_services'], 'services/'), (sv['name'], path)]
    secs = ''.join(f'<h2>{E(x["h2"])}</h2><p>{E(x["p"])}</p>' for x in sv['sections'])
    job = next((j for j in m.JOBS if 'ig-' + j['id'] == sv['photo']), None)
    jobbox = (f'<div class="jobnote"><span>{E(ui["photo_from"])}</span><p>{E(sv["job"])}</p></div>')
    areas = ''.join(f'<li><a href="{lp(L, "areas/" + a["slug"] + "/")}">{E(a["area"])}</a></li>' for a in AREAS[c])
    graph = [business_node(L), service_node(L, sv['name'], path, sv['desc']), crumbs_node(L, trail), faq_node(sv['faqs'])]
    body = f'''{header(L, path)}
<main id="main">{phero(L, trail, sv['h1'], sv['lead'], sv['photo'], sv['photo_alt'], sv['wa'])}
<div class="page"><div class="wrap cols2"><article class="prose">
<p class="intro">{E(sv['intro'])}</p>{jobbox}{secs}
<div class="checkbox"><h2>{E(sv['checklist_h2'])}</h2>{ticks(sv['checklist'])}</div>
<div class="mid-cta"><p>{E(m.HOME['cta_p'])}</p>{cta_row(L, sv['wa'], 'mid')}</div>
{faq_html(L, sv['faqs'])}
<h2>{E(ui['areas_near'])}</h2><ul class="chips sm">{areas}</ul>
</article>{side(L, sv['wa'], 'aside', sv['related'])}</div></div>
{racing_line(L)}</main>
{footer(L)}'''
    return head(L, path, sv['title'], sv['desc'], graph, preload=sv['photo']) + body


def page_services_hub(L):
    c = L['code']; m = S[c]; ui = m.UI; hb = m.SERVICES_HUB; path = 'services/'
    trail = [(ui['home'], ''), (ui['nav_services'], path)]
    graph = [business_node(L), crumbs_node(L, trail), {'@type': 'ItemList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'url': absu(I18N.page_path(L, s + '/')), 'name': SVC[c][s]['name']} for i, s in enumerate(SVC_SLUGS)]}]
    body = f'''{header(L, path)}
<main id="main">{phero(L, trail, hb['h1'], hb['lead'], wa_text=m.HOME['wa'])}
<div class="page"><div class="wrap"><p class="intro narrow">{E(hb['intro'])}</p>{pit_board(L, SVC_SLUGS)}</div></div>
{racing_line(L)}{cta_band(L, m.HOME['wa'])}</main>
{footer(L)}'''
    return head(L, path, hb['title'], hb['desc'], graph) + body


def page_cars_hub(L):
    c = L['code']; m = S[c]; ui = m.UI; hb = m.CARS_HUB; path = 'cars/'
    trail = [(ui['home'], ''), (ui['nav_cars'], path)]
    cards = ''.join(f'<li><a class="carcard" href="{lp(L, "cars/" + x["slug"] + "/")}">{pic(CAR_PHOTO[x["slug"]], x["h1"], "(min-width: 900px) 300px, 92vw")}'
                    f'<span class="cc-tx"><b>{E(x["name"])}</b><span>{E(x["lead"])}</span></span></a></li>' for x in CARS[c])
    others = ''.join(f'<li><b>{E(o["name"])}</b><span>{E(o["line"])}</span></li>' for o in hb['others'])
    graph = [business_node(L), crumbs_node(L, trail)]
    body = f'''{header(L, path)}
<main id="main">{phero(L, trail, hb['h1'], hb['lead'], wa_text=m.HOME['wa'])}
<div class="page"><div class="wrap"><p class="intro narrow">{E(hb['intro'])}</p><ul class="cargrid">{cards}</ul>
<h2 class="mt">{E(hb['others_h2'])}</h2><ul class="others">{others}</ul></div></div>
{cta_band(L, m.HOME['wa'])}</main>
{footer(L)}'''
    return head(L, path, hb['title'], hb['desc'], graph) + body


def page_car(L, slug):
    c = L['code']; m = S[c]; ui = m.UI; x = next(y for y in CARS[c] if y['slug'] == slug); path = 'cars/' + slug + '/'
    trail = [(ui['home'], ''), (ui['nav_cars'], 'cars/'), (x['name'], path)]
    secs = ''.join(f'<h2>{E(s["h2"])}</h2><p>{E(s["p"])}</p>' for s in x['sections'])
    graph = [business_node(L), service_node(L, x['h1'], path, x['desc']), crumbs_node(L, trail), faq_node(x['faqs'])]
    body = f'''{header(L, path)}
<main id="main">{phero(L, trail, x['h1'], x['lead'], CAR_PHOTO[slug], GP_ALT[CAR_PHOTO[slug]][c] if CAR_PHOTO[slug] in GP_ALT else x['h1'], x['wa'])}
<div class="page"><div class="wrap cols2"><article class="prose">
<p class="intro">{E(x['intro'])}</p><div class="jobnote"><span>{E(ui['photo_from'])}</span><p>{E(x['job'])}</p></div>{secs}<p class="models">{E(x['models_line'])}</p>
<div class="mid-cta"><p>{E(m.HOME['cta_p'])}</p>{cta_row(L, x['wa'], 'mid')}</div>
{faq_html(L, x['faqs'])}</article>{side(L, x['wa'], 'aside', ['european-car-service-skudai', 'brake-upgrade-skudai', 'rims-tyres-skudai'])}</div></div>
</main>
{footer(L)}'''
    return head(L, path, x['title'], x['desc'], graph, preload=CAR_PHOTO[slug]) + body


def page_work(L):
    c = L['code']; m = S[c]; ui = m.UI; w = m.WORK; path = 'work/'
    trail = [(ui['home'], ''), (ui['nav_work'], path)]
    log = ''.join(job_card(L, j, 'job row') for j in m.JOBS)
    graph = [business_node(L), crumbs_node(L, trail)]
    body = f'''{header(L, path)}
<main id="main">{phero(L, trail, w['h1'], w['lead'], wa_text=m.HOME['wa'])}
<div class="page"><div class="wrap"><p class="intro narrow">{E(w['intro'])}</p><div class="log">{log}</div></div></div>
{cta_band(L, m.HOME['wa'])}</main>
{footer(L)}'''
    return head(L, path, w['title'], w['desc'], graph) + body


def page_areas_hub(L):
    c = L['code']; m = S[c]; ui = m.UI; hb = m.AREAS_HUB; path = 'areas/'
    trail = [(ui['home'], ''), (ui['nav_areas'], path)]
    rows = ''.join(f'<li><a href="{lp(L, "areas/" + a["slug"] + "/")}"><b>{E(a["area"])}</b><small>{E(ui["km"].format(km=a["distance_km"]))}</small><span>{E(a["intro"])}</span>{ico("arrow")}</a></li>' for a in AREAS[c])
    graph = [business_node(L), crumbs_node(L, trail)]
    body = f'''{header(L, path)}
<main id="main">{phero(L, trail, hb['h1'], hb['lead'], wa_text=m.HOME['wa'])}
<div class="page"><div class="wrap"><p class="intro narrow">{E(hb['intro'])}</p><ul class="arealist">{rows}</ul>{visit_block(L, 'areas-visit')}</div></div>
</main>
{footer(L)}'''
    return head(L, path, hb['title'], hb['desc'], graph) + body


def page_area(L, slug):
    c = L['code']; m = S[c]; ui = m.UI; a = next(y for y in AREAS[c] if y['slug'] == slug); path = 'areas/' + slug + '/'
    trail = [(ui['home'], ''), (ui['nav_areas'], 'areas/'), (a['area'], path)]
    body_p = ''.join(f'<p>{E(p)}</p>' for p in a['body'])
    focus = pit_board(L, a['services_focus'])
    others = ''.join(f'<li><a href="{lp(L, "areas/" + o["slug"] + "/")}">{E(o["area"])}</a></li>' for o in AREAS[c] if o['slug'] != slug)
    graph = [business_node(L), crumbs_node(L, trail), faq_node(a['faqs'])]
    body = f'''{header(L, path)}
<main id="main">{phero(L, trail, a['h1'], a['intro'], wa_text=a['wa'])}
<div class="page"><div class="wrap cols2"><article class="prose">
<div class="dist"><b>{E(ui['km'].format(km=a['distance_km']))}</b><p>{E(a['directions'])}</p></div>{body_p}
<h2>{E(ui['nav_services'])}</h2>{focus}
<div class="mid-cta"><p>{E(m.HOME['cta_p'])}</p>{cta_row(L, a['wa'], 'mid')}</div>
{faq_html(L, a['faqs'])}<h2>{E(ui['areas_near'])}</h2><ul class="chips sm">{others}</ul></article>{side(L, a['wa'], 'aside', a['services_focus'])}</div>
<div class="wrap">{visit_block(L, 'area-visit')}</div></div>
</main>
{footer(L)}'''
    return head(L, path, a['title'], a['desc'], graph) + body


def page_about(L):
    c = L['code']; m = S[c]; ui = m.UI; a = m.ABOUT; path = 'about/'
    trail = [(ui['home'], ''), (ui['nav_about'], path)]
    paras = ''.join(f'<p>{E(p)}</p>' for p in a['paras'])
    facts = ''.join(f'<dt>{E(k)}</dt><dd>{E(v)}</dd>' for k, v in a['facts'])
    tiles = ''.join(f'<li>{pic("ig-" + j["id"], j["car"], "(min-width: 900px) 220px, 45vw")}</li>' for j in m.JOBS[:6])
    graph = [business_node(L), crumbs_node(L, trail), {'@type': 'AboutPage', 'name': a['h1'], 'url': absu(I18N.page_path(L, path))}]
    body = f'''{header(L, path)}
<main id="main">{phero(L, trail, a['h1'], a['lead'], 'gp-typer-line', GP_ALT['gp-typer-line'][c], m.HOME['wa'])}
<div class="page"><div class="wrap cols2"><article class="prose">{paras}<h2>{E(a['facts_h2'])}</h2><dl class="facts">{facts}</dl>
<h2>{E(a['follow_h2'])}</h2><p class="social big"><a href="{FACTS['instagram']}" target="_blank" rel="noopener">{ico('ig')}<span>@tlnmotorworld</span></a><a href="{FACTS['facebook']}" target="_blank" rel="noopener">{ico('fb')}<span>TLN Motor World Sdn Bhd</span></a></p></article>
{side(L, m.HOME['wa'], 'aside', SVC_SLUGS[:4])}</div>
<div class="wrap"><ul class="mosaic">{tiles}</ul></div></div>
{racing_line(L)}</main>
{footer(L)}'''
    return head(L, path, a['title'], a['desc'], graph, preload='gp-typer-line') + body


def page_contact(L):
    c = L['code']; m = S[c]; ui = m.UI; ct = m.CONTACT; path = 'contact/'
    trail = [(ui['home'], ''), (ui['nav_contact'], path)]
    graph = [business_node(L), crumbs_node(L, trail), {'@type': 'ContactPage', 'name': ct['h1'], 'url': absu(I18N.page_path(L, path))}]
    w2 = (f'<a class="btn btn-ghost" href="https://wa.me/{FACTS["whatsapp2"]}?text={urllib.parse.quote(m.HOME["wa"])}" target="_blank" rel="noopener" data-cta="whatsapp" data-ref="contact-wa2">'
          f'{ico("wa")}<span>{E(FACTS["phone2_display"])}</span></a>')
    body = f'''{header(L, path)}
<main id="main">{phero(L, trail, ct['h1'], ct['lead'], wa_text=m.HOME['wa'])}
<div class="page"><div class="wrap cols2"><div class="prose">
<div class="contact-box"><p class="big-num"><a href="tel:{FACTS['phone_e164']}" data-cta="call" data-ref="contact-num">{E(FACTS['phone_display'])}</a></p>
<p class="small">{E(ui['second_line'])}: {E(FACTS['phone2_display'])}</p><div class="cta-row">{wa(L, m.HOME['wa'], 'contact-wa', ui['wa_long'])}{w2}</div></div>
<h2>{E(ct['tips_h2'])}</h2>{ticks(ct['tips'])}
<p class="notice">{E(ct['old_address'])}</p></div>
{side(L, m.HOME['wa'], 'aside', SVC_SLUGS[:3])}</div>
<div class="wrap">{visit_block(L, 'contact-visit')}</div></div>
</main>
{footer(L)}'''
    return head(L, path, ct['title'], ct['desc'], graph) + body


def page_articles(L):
    c = L['code']; m = S[c]; ui = m.UI; a = m.ARTICLES; path = 'articles/'
    trail = [(ui['home'], ''), (ui['articles'], path)]
    graph = [business_node(L), crumbs_node(L, trail), {'@type': 'CollectionPage', 'name': a['h1'], 'url': absu(I18N.page_path(L, path))}]
    body = f'''{header(L, path)}
<main id="main">{phero(L, trail, a['h1'], a['lead'])}
<div class="page"><div class="wrap narrow"><div class="empty" data-articles-hub><p>{E(a['empty'])}</p>{cta_row(L, m.HOME['wa'], 'articles', hero=True)}</div>
<h2 class="mt">{E(ui['nav_services'])}</h2>{pit_board(L, SVC_SLUGS)}</div></div></main>
{footer(L)}'''
    return head(L, path, a['title'], a['desc'], graph) + body


UPDATED = {'en': '4 December 2026', 'ms': '4 Disember 2026', 'zh': '2026年12月4日'}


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
<main id="main"><section class="phero"><div class="wrap"><div class="ph-tx"><h1>{E(n['h1'])}</h1><p class="lead">{E(n['p'])}</p>{cta_row(L, m.HOME['wa'], 'hero', hero=True)}</div></div></section>
<div class="page"><div class="wrap">{pit_board(L, SVC_SLUGS)}</div></div></main>
{footer(L)}'''
    return head(L, '', n['title'], n['p'], [business_node(L)], share=False) + body


def page_review():
    """Google Review Helper (always noindex, not in sitemap, no tracker)."""
    m = S['en']; r = m.REVIEW
    tips = ''.join(f'<li>{E(t)}</li>' for t in r['tips'])
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(r['title'])}</title><meta name="robots" content="noindex, nofollow"><link rel="stylesheet" href="{u('site.css')}?v={V['css']}"></head>
<body class="review-page"><main class="rv"><div class="rv-card">{wordmark('wm wm-lg')}<h1>{E(r['h1'])}</h1><p>{E(r['p'])}</p>
<a class="btn btn-wa" href="{E(FACTS['google_write_review'])}" rel="noopener">{E(r['btn'])}</a><h2>{E(r['tips_h2'])}</h2><ul>{tips}</ul><p><a href="{u(I18N.PRIVACY_PATH)}">Privacy</a></p></div></main></body></html>
'''


# ---------------------------------------------------------------- gates
def check_keys():
    bad = []
    en = S['en']
    names = ['UI', 'PROCESS', 'HOME', 'SERVICES', 'SERVICES_HUB', 'CARS_HUB', 'JOBS', 'WORK', 'AREAS_HUB', 'ABOUT', 'CONTACT', 'ARTICLES', 'PRIVACY', 'NOT_FOUND', 'SCHEMA', 'LLMS', 'MONTHS']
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
        if [x['slug'] for x in CARS[c]] != CAR_SLUGS:
            bad.append(f'{c}: car slugs differ')
        if [j['id'] for j in m.JOBS] != [j['id'] for j in en.JOBS]:
            bad.append(f'{c}: job ids differ')
    if bad:
        raise SystemExit('KEY CHECK FAILED:\n' + '\n'.join(bad))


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
    cta = open('/mnt/project-files/templates/new-site-starter/p1-cta.js').read().replace("var SITE='SLUG'", "var SITE='tln-motor-world'")
    cta = re.sub(r'^/\*.*?\*/\s*', '/* tap counter */\n', cta, count=1, flags=re.S)  # white label: drop template header comment
    assert "var SITE='tln-motor-world'" in cta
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
            elif p == 'cars/':
                h = page_cars_hub(L)
            elif p.startswith('cars/'):
                h = page_car(L, p.split('/')[1])
            elif p == 'work/':
                h = page_work(L)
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
    open(os.path.join(DIST, 'sitemap.xml'), 'w').write(golive.sitemap_xml(CFG, PAGES, TODAY))
    open(os.path.join(DIST, 'robots.txt'), 'w').write(golive.robots_txt(CFG))
    llms = golive.llms_header(CFG, FACTS['name'] + ', Skudai, Johor', S['en'].LLMS['summary'])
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
