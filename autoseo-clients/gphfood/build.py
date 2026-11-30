#!/usr/bin/env python3
"""GPH Food / LNP Pontian Flavor (slug gphfood) AutoSEO site build, 30 Nov 2026.

One facts file (facts.json), one English strings file (strings_en.json, written once) and the cheap-translated
strings_ms.json / strings_zh.json (Rule 6, Malaysian address). Every page is rendered from the shared head, header,
footer, CTA and schema helpers below, using the shared AutoSEO template modules:
  /mnt/project-files/autoseo-template/autoseo_i18n.py   languages, hreflang, switcher, sitemap, twins, privacy link
  /mnt/project-files/autoseo-template/privacy/privacy_page.py   /privacy/ text (PDPA 2010)
  /mnt/project-files/autoseo-template/reviews.py   no-rating gate
Search suggestions: master module modules/search-suggest 1.2.0 (assets/p1-suggest.*). CTA tracking: p1-cta.js v4.
One-switch go-live: set facts.live_domain (e.g. "https://gphfood.my/") and facts.live=true, rebuild; canonical, OG,
hreflang, schema, sitemap, robots and llms.txt all follow BASE. Links inside pages are relative, so the same folder
works on the preview host and on the live domain.
usage: python3 build.py [outdir]   (default ./site)
"""
import hashlib, html, json, os, re, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__))
TPL = '/mnt/project-files/autoseo-template'
sys.path.insert(0, TPL); sys.path.insert(0, TPL + '/privacy')
import autoseo_i18n as I18N  # noqa: E402
import privacy_page as PV  # noqa: E402

E = html.escape
F = json.load(open(os.path.join(HERE, 'facts.json'), encoding='utf-8'))
LANGS = I18N.build_langs(F['malaysian_address'])
S = {L['code']: json.load(open(os.path.join(HERE, f'strings_{L["code"]}.json'), encoding='utf-8')) for L in LANGS}
OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'site'))
SRC = os.path.join(HERE, 'src')
BASE = (F['live_domain'] if F.get('live') and F.get('live_domain') else F['preview_url']).rstrip('/') + '/'
LASTMOD = '2026-12-01'
absu = lambda p='': BASE + p
WA = 'https://wa.me/' + F['wa_number']
TEL = 'tel:' + F['phone_intl']
MAPQ = 'https://www.google.com/maps/search/?api=1&query=' + 'LNP%20Pontian%20Flavor%20' + re.sub(r'\s+', '%20', F['maps_query'].replace(',', '%2C'))
DIR = 'https://www.google.com/maps/dir/?api=1&destination=' + re.sub(r'\s+', '%20', F['maps_query'].replace(',', '%2C'))
EMBED = 'https://www.google.com/maps?q=' + re.sub(r'\s+', '+', F['maps_query'].replace(',', '%2C')) + '&output=embed'

# ---------- assets (versioned, rule 30) ----------
def h8(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()[:8]
VER = {}

# image keys -> (base name, widths, w, h of the largest)
IMG = {}
def img_meta():
    from PIL import Image
    for fn in sorted(os.listdir(os.path.join(SRC, 'img'))):
        m = re.match(r'(.+)-(\d+)\.webp$', fn)
        if not m: continue
        k, w = m.group(1), int(m.group(2))
        im = Image.open(os.path.join(SRC, 'img', fn))
        IMG.setdefault(k, []).append((w, im.size[0], im.size[1]))
    for k in IMG: IMG[k].sort()

ICON = {
 'wa': '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.1-1.2l-.5-.3z"/></svg>',
 'call': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>',
 'pin': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>',
 'clock': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
 'off': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3.5" y="5" width="17" height="15" rx="2.5"/><path d="M3.5 10h17M8 3v4M16 3v4M10 13.5l4 4M14 13.5l-4 4"/></svg>',
 'pot': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 11h16v2a8 8 0 0 1-16 0v-2zM2.5 11h19M9 7c0-1.5 1-1.5 1-3M13 7c0-1.5 1-1.5 1-3"/></svg>',
 'home': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 11 12 4l9 7M5.5 9.5V20h13V9.5M9 20v-6h6v6"/></svg>',
 'bag': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 8h14l-1 12H6L5 8zM9 8V6.5a3 3 0 0 1 6 0V8"/></svg>',
 'go': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 'back': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19 12H5M11 6l-6 6 6 6"/></svg>',
 'menu': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h10"/></svg>',
 'x': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>',
 'play': '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M8 5.5v13l11-6.5z"/></svg>',
 'fb': '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M13.5 21v-7.5H16l.4-3h-2.9V8.6c0-.9.3-1.5 1.5-1.5h1.5V4.4c-.3 0-1.2-.1-2.2-.1-2.2 0-3.7 1.3-3.7 3.8v2.4H8.1v3h2.5V21h2.9z"/></svg>',
 'search': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="m20 20-4.2-4.2"/></svg>',
}

# ---------- page model ----------
PRODUCT_PAGES = ['bak-kut-teh-pulai-mutiara/', 'take-home-dishes/', 'bak-kut-teh-herbal-pack/', 'braised-sauce/']
PAGE_IMG = {'menu/': 'hero-claypot', 'bak-kut-teh-pulai-mutiara/': 'claypot-broth', 'take-home-dishes/': 'takehome-poster',
            'bak-kut-teh-herbal-pack/': 'herbal-packs', 'braised-sauce/': 'braised-sauce-jars', 'about/': 'shopfront',
            'contact/': 'shopfront', 'areas/': 'claypot-table', 'articles/': 'claypot-broth', 'privacy/': None}
CONTAIN = {'takehome-poster', 'were-back', 'brand-claypot'}  # designed posters: object-fit contain
EN = S['en']
MENU = json.load(open(os.path.join(HERE, 'menu.json'), encoding='utf-8'))
MCATS = []
for _it in MENU['items']:
    if _it['category'] not in MCATS: MCATS.append(_it['category'])
for _i, _it in enumerate(MENU['items']): _it['id'] = 'm-' + re.sub(r'[^a-z0-9]+', '', _it['code'].lower()) + f'-{_i + 1}'
CAT_ID = {k: 'cat-' + re.sub(r'[^a-z0-9]+', '-', k.lower()).strip('-') for k in MCATS}
CAT_ICON = {'Tea (pot)': 'cup', 'Tea bags': 'cup', 'Coffee': 'cup', 'Beverages': 'cup', 'Lunch sets': 'set'}


def rm(v):
    return f'RM{v:.2f}'


def m_price(c, it):
    if 'price_rm' in it: return rm(it['price_rm'])
    return ' · '.join(f'{c.ui["var"][k]} {rm(v)}' for k, v in it['prices_rm'].items())


def m_names(c, it):
    # big name in the page language, the other name small (zh page: Chinese big, English small)
    if c.code == 'zh': return it['zh'], it['en_display'], 'en'
    return (it['ms'] if c.code == 'ms' else it['en_display']), it['zh'], 'zh-Hans'
AREAS = list(EN['areas'].keys())
ARTS = sorted(EN['articles'].keys(), key=lambda k: EN['articles'][k]['date'], reverse=True)
AREA_IMG = ['claypot-broth', 'claypot-table', 'hero-claypot', 'herbal-packs', 'dining-room', 'braised-sauce-jars', 'mural-wall']
PATHS = [''] + ['menu/'] + PRODUCT_PAGES + ['about/', 'contact/', 'areas/'] + [f'areas/bak-kut-teh-{a}/' for a in AREAS] + \
        ['articles/'] + [f'articles/{a}/' for a in ARTS] + [I18N.PRIVACY_PATH]


class Ctx:
    def __init__(self, L, path):
        self.L, self.path = L, path
        self.code = L['code']
        self.s = S[self.code]; self.ui = self.s['ui']
        self.site_path = I18N.page_path(L, path)
        self.depth = self.site_path.count('/')
    def u(self, p=''):
        """relative href from this page to site path p (no leading slash)"""
        r = '../' * self.depth + p
        return r or './'
    def lu(self, p=''):
        """href to English path p in this page's language"""
        return self.u(I18N.page_path(self.L, p))
    def a(self, f):
        return self.u('assets/' + f) + '?v=' + VER[f]


def wa_href(c, key='wa_default', area=None):
    t = c.ui[key].replace('{area}', area or '')
    return WA + '?text=' + re.sub(r'%20', '%20', __import__('urllib.parse').parse.quote(t))


def btn_wa(c, ref, label=None, key='wa_default', cls='btn wa', area=None):
    return (f'<a class="{cls}" href="{E(wa_href(c, key, area))}" target="_blank" rel="noopener" data-cta="whatsapp" '
            f'data-ref="{ref}">{ICON["wa"]}<span>{E(label or c.ui["wa_btn"])}</span></a>')


def btn_call(c, ref, label=None, cls='btn ghost'):
    return f'<a class="{cls}" href="{TEL}" data-cta="call" data-ref="{ref}">{ICON["call"]}<span>{E(label or c.ui["call_btn"])}</span></a>'


def btn_dir(c, ref, cls='btn ghost'):
    return f'<a class="{cls}" href="{E(DIR)}" target="_blank" rel="noopener" data-cta="directions" data-ref="{ref}">{ICON["pin"]}<span>{E(c.ui["directions"])}</span></a>'


def pic(c, key, alt, sizes='(min-width: 960px) 46vw, 92vw', cls='', eager=False, ratio=None):
    vs = IMG[key]
    src = c.u(f'img/{key}-{vs[0][0]}.webp')
    srcset = ', '.join(f'{c.u(f"img/{key}-{w}.webp")} {w}w' for w, _, _ in vs)
    w, h = vs[-1][1], vs[-1][2]
    load = 'fetchpriority="high" decoding="async"' if eager else 'loading="lazy" decoding="async"'
    fit = ' class="contain"' if key in CONTAIN else ''
    return (f'<img{fit} src="{src}" srcset="{srcset}" sizes="{sizes}" width="{w}" height="{h}" alt="{E(alt)}" {load}>')


# ---------- schema ----------
def org_ld(c, area=None):
    d = {
        '@type': 'Restaurant', '@id': absu() + '#restaurant',
        'name': F['name'], 'alternateName': [F['trading_name'], F['name_zh']], 'legalName': F['legal_name'],
        'url': absu(), 'image': [absu('img/og-gphfood-1200x630.jpg'), absu('img/hero-claypot-1080.webp')],
        'logo': absu('img/logo-480.webp'), 'telephone': F['phone_intl'],
        'address': {'@type': 'PostalAddress', 'streetAddress': F['street'] + ', ' + F['estate'], 'addressLocality': F['estate'],
                    'postalCode': F['postcode'], 'addressRegion': F['state'], 'addressCountry': F['country']},
        'openingHoursSpecification': [{'@type': 'OpeningHoursSpecification', 'dayOfWeek': F['open_days'], 'opens': F['opens'], 'closes': F['closes']}],
        'servesCuisine': F['cuisine'], 'hasMap': MAPQ, 'sameAs': [F['facebook']],
        'hasMenu': absu(I18N.page_path(c.L, 'menu/')),
        'contactPoint': [{'@type': 'ContactPoint', 'telephone': F['phone_intl'], 'contactType': 'customer service', 'availableLanguage': ['en', 'ms', 'zh']}],
    }
    if area: d['areaServed'] = [{'@type': 'Place', 'name': area}]
    return d


def crumbs_ld(c, trail):
    return {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': absu(I18N.page_path(c.L, p))} for i, (n, p) in enumerate(trail)]}


def faq_ld(faq):
    return {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q['q'], 'acceptedAnswer': {'@type': 'Answer', 'text': q['a']}} for q in faq]}


def menu_ld(c):
    # official dine-in menu (menu.json): prices in MYR, two Offers for L/S and Hot/Ice, no ratings or offerCount
    def offers(it):
        if 'price_rm' in it: return {'@type': 'Offer', 'price': it['price_rm'], 'priceCurrency': 'MYR'}
        return [{'@type': 'Offer', 'name': c.ui['var'][k], 'price': v, 'priceCurrency': 'MYR'} for k, v in it['prices_rm'].items()]
    secs = []
    for cat in MCATS:
        its = []
        for it in MENU['items']:
            if it['category'] != cat: continue
            big, small, _ = m_names(c, it)
            its.append({'@type': 'MenuItem', 'name': big, 'alternateName': small, 'identifier': it['code'],
                        'url': absu(I18N.page_path(c.L, 'menu/')) + '#' + it['id'], 'offers': offers(it)})
        secs.append({'@type': 'MenuSection', 'name': c.ui['cats'][cat], 'hasMenuItem': its})
    return {'@type': 'Menu', '@id': absu(I18N.page_path(c.L, 'menu/')) + '#menu', 'name': c.ui['nav_menu'], 'inLanguage': c.L['hreflang'],
            'hasMenuSection': secs}


def takehome_ld(c):
    # take-home packs: no prices published (dine-in prices are not copied onto packs); the full menu is at /menu/
    th = [{'@type': 'MenuItem', 'name': d['en'], 'alternateName': d['zh']} for d in F['takehome']]
    return {'@type': 'Menu', '@id': absu(I18N.page_path(c.L, 'take-home-dishes/')) + '#takehome', 'name': c.s['pages']['take-home-dishes/']['h1'],
            'inLanguage': c.L['hreflang'], 'url': absu(I18N.page_path(c.L, 'take-home-dishes/')),
            'isPartOf': {'@id': absu(I18N.page_path(c.L, 'menu/')) + '#menu'},
            'hasMenuSection': [{'@type': 'MenuSection', 'name': c.s['pages']['take-home-dishes/']['h1'], 'hasMenuItem': th}]}


# ---------- shared head / header / footer ----------
def head(c, title, desc, ld, og_img=None, og_type='website'):
    og = absu(og_img or 'img/og-gphfood-1200x630.jpg')
    url = absu(c.site_path)
    alt = E(c.s['home']['hero_alt'])
    return f'''<!doctype html>
<html lang="{c.L['hreflang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">
{I18N.hreflang_links(absu, c.path)}
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{E(F['name'])} {F['name_zh']}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og}">
<meta property="og:image:secure_url" content="{og}">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{alt}">
{I18N.og_locale_tags(c.L)}
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{E(title)}">
<meta name="twitter:description" content="{E(desc)}">
<meta name="twitter:image" content="{og}">
<meta name="theme-color" content="#3B2416">
<link rel="icon" type="image/png" sizes="32x32" href="{c.u('img/icon-32.png')}">
<link rel="apple-touch-icon" href="{c.u('img/icon-192.png')}">
<link rel="manifest" href="{c.u('site.webmanifest')}">
<link rel="preload" as="font" type="font/woff2" href="{c.u('assets/fonts/young-serif.woff2')}" crossorigin>
<link rel="stylesheet" href="{c.a('site.css')}">
<script type="application/ld+json">{json.dumps({'@context': 'https://schema.org', '@graph': ld}, ensure_ascii=False)}</script>
</head>
'''


NAV = [('nav_menu', 'menu/'), ('nav_takehome', 'take-home-dishes/'), ('nav_about', 'about/'), ('nav_areas', 'areas/'), ('nav_articles', 'articles/'), ('nav_contact', 'contact/')]


def header(c, over=False):
    cur = lambda p: ' aria-current="page"' if c.path == p or (p != '' and c.path.startswith(p) and p in ('areas/', 'articles/')) else ''
    nav = ''.join(f'<a href="{c.lu(p)}"{cur(p)}>{E(c.ui[k])}</a>' for k, p in NAV)
    sheet = ''.join(f'<a class="sl" href="{c.lu(p)}"{cur(p)}><span>{E(c.ui[k])}</span>{ICON["go"]}</a>' for k, p in [('nav_home', '')] + NAV)
    logo = f'<img src="{c.u("img/logo-240.webp")}" srcset="{c.u("img/logo-240.webp")} 240w, {c.u("img/logo-480.webp")} 480w" sizes="64px" width="1174" height="960" alt="{E(c.ui["logo_alt"])}">'
    return f'''<body class="{'over' if over else 'solid'}">
<a class="skip" href="#main">{E(c.ui['skip'])}</a>
<header class="bar{' over' if over else ''}"><div class="wrap bar-in">
<a class="disc" href="{c.lu('')}">{logo}</a>
<nav class="nav" aria-label="Main">{nav}</nav>
{I18N.switcher(c.u, c.path, c.L, c.ui['lang_aria'], cls='lid')}
<button class="mbtn" id="mopen" type="button" aria-controls="sheet" aria-expanded="false" aria-label="{E(c.ui['menu_open'])}">{ICON['menu']}</button>
</div></header>
<div class="sheet" id="sheet" hidden role="dialog" aria-modal="true" aria-label="{E(c.ui['menu_open'])}">
<div class="sheet-top"><a class="disc" href="{c.lu('')}">{logo}</a><button class="mbtn" id="mclose" type="button" aria-label="{E(c.ui['menu_close'])}">{ICON['x']}</button></div>
<nav class="sheet-nav" aria-label="Menu">{sheet}</nav>
{I18N.switcher(c.u, c.path, c.L, c.ui['lang_aria'], cls='lid big')}
<div class="sheet-cta">{btn_wa(c, 'whatsapp_menu')}{btn_call(c, 'call_menu')}</div>
</div>
'''


def footer(c):
    ar = ''.join(f'<li><a href="{c.lu(f"areas/bak-kut-teh-{a}/")}">{E(c.s["areas"][a]["area"])}</a></li>' for a in AREAS)
    nav = ''.join(f'<li><a href="{c.lu(p)}">{E(c.ui[k])}</a></li>' for k, p in NAV)
    return f'''<footer class="ft"><div class="wrap">
<div class="ft-brand"><span class="disc lg"><img src="{c.u('img/logo-240.webp')}" width="1174" height="960" alt="{E(c.ui['logo_alt'])}" loading="lazy"></span>
<p>{E(c.ui['footer_line'])}</p><p class="zh-brand">{F['trading_name']}</p></div>
<div class="ft-cols">
<div><h2>{E(c.ui['hours_h'])}</h2><p>{E(c.ui['hours_days'])}<br>{E(c.ui['hours_time'])}<br><b>{E(c.ui['hours_closed'])}</b></p>
<h2>{E(c.ui['addr_h'])}</h2><p>{E(F['address_line'])}</p><p><a href="{E(MAPQ)}" target="_blank" rel="noopener" data-cta="map" data-ref="map_footer">{E(c.ui['map_open'])}</a><br><a href="{E(DIR)}" target="_blank" rel="noopener" data-cta="directions" data-ref="directions_footer">{E(c.ui['directions'])}</a></p></div>
<div><h2>{E(c.ui['talk_h'])}</h2><ul>
<li><a href="{E(wa_href(c))}" target="_blank" rel="noopener" data-cta="whatsapp" data-ref="whatsapp_footer">{E(c.ui['wa_line'])}</a></li>
<li><a href="{TEL}" data-cta="call" data-ref="call_footer">{E(c.ui['call_btn'])}</a></li>
<li><a href="{E(F['facebook'])}" target="_blank" rel="noopener" data-cta="facebook" data-ref="facebook_footer">{E(c.ui['fb'])}</a></li></ul>
<h2>{E(c.ui['more_h'])}</h2><ul>{nav}</ul></div>
<div><h2>{E(c.ui['areas_list_h'])}</h2><ul>{ar}</ul></div>
</div>
<div class="ft-bot"><span>{E(F['legal_name'])}</span><span>{I18N.privacy_link(c.u, c.L)} <a href="https://autoseo.my/" target="_blank" rel="noopener">{E(c.ui['credit'])}</a></span></div>
</div></footer>
<div class="dock" id="dock">{btn_wa(c, 'whatsapp_mobile_bar', key='wa_menu' if c.path == 'menu/' else 'wa_default', cls='btn wa')}{btn_call(c, 'call_mobile_bar', label=c.ui['call_short'], cls='btn ghost')}</div>
<dialog class="vdlg" id="vdlg" aria-label="{E(c.ui['play'])}"><button class="mbtn vclose" type="button" aria-label="{E(c.ui['close_video'])}">{ICON['x']}</button><video controls playsinline preload="none"></video></dialog>
<script src="{c.a('site.js')}" defer></script>
<script src="{c.a('p1-cta.js')}" defer></script>
</body>
</html>
'''


# ---------- blocks ----------
def cta_band(c, h, p, key, ref):
    note = f'<p class="pnote">{E(c.ui["price_note"])}</p>' if key == 'wa_menu' else ''
    return f'''<section class="endcta"><div class="wrap"><h2>{E(h)}</h2><p>{E(p)}</p>{note}
<div class="ctas">{btn_wa(c, ref, c.ui['wa_order'] if key in ('wa_takehome', 'wa_pack', 'wa_sauce', 'wa_menu') else None, key)}{btn_call(c, ref.replace('whatsapp', 'call'))}</div></div></section>'''


def mid_cta(c, key, ref):
    second = btn_call(c, ref.replace('whatsapp', 'call')) if key == 'wa_menu' else btn_dir(c, ref.replace('whatsapp', 'directions'))
    return f'<div class="midcta">{btn_wa(c, ref, c.ui["wa_order"] if key != "wa_default" and key != "wa_visit" else None, key)}{second}</div>'


def faq_block(c, faq):
    if not faq: return ''
    q = ''.join(f'<details><summary>{E(f["q"])}</summary><p>{E(f["a"])}</p></details>' for f in faq)
    return f'<section class="sec"><div class="wrap narrow"><h2>{E(c.ui["faq_h"])}</h2><div class="faq">{q}</div></div></section>'


def crumbs(c, trail):
    items = ''.join(f'<li><a href="{c.lu(p)}">{E(n)}</a></li>' for n, p in trail[:-1]) + f'<li aria-current="page">{E(trail[-1][0])}</li>'
    return f'<nav aria-label="{E(c.ui["crumb_aria"])}"><ol class="crumbs">{items}</ol></nav>'


def hours_card(c, ref='visit'):
    return f'''<div class="hours">
<p class="hrow">{ICON['clock']}<span><b>{E(c.ui['hours_days'])}</b><br>{E(c.ui['hours_time'])}</span></p>
<p class="hrow">{ICON['off']}<span><b>{E(c.ui['hours_closed'])}</b></span></p>
<p class="hrow">{ICON['pin']}<span>{E(F['address_line'])}</span></p>
<div class="ctas">{btn_wa(c, 'whatsapp_' + ref, key='wa_visit')}{btn_dir(c, 'directions_' + ref)}{btn_call(c, 'call_' + ref)}</div></div>'''


def map_frame(c):
    fb = (f'<a class="map-fb" href="{E(MAPQ)}" target="_blank" rel="noopener" data-cta="map" data-ref="map_fallback">'
          f'{pic(c, "shopfront", c.ui["map_title"], sizes="(min-width: 960px) 46vw, 92vw")}<span class="btn wa sm">{ICON["pin"]}<span>{E(c.ui["map_fallback"])}</span></span></a>')
    return f'<div class="map">{fb}<iframe src="{E(EMBED)}" title="{E(c.ui["map_title"])}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" width="600" height="420"></iframe></div>'


RAIL = {'bkt': ('hero-claypot', 'bak-kut-teh-pulai-mutiara/'), 'broth': ('claypot-broth', 'bak-kut-teh-pulai-mutiara/'),
        'poster': ('takehome-poster', 'take-home-dishes/'), 'pack': ('herbal-packs', 'bak-kut-teh-herbal-pack/'),
        'sauce': ('braised-sauce-jars', 'braised-sauce/'), 'table': ('claypot-table', 'menu/')}


def rail(c, items):
    lis = ''
    for it in items:
        key, p = RAIL[it['k']]
        lis += (f'<li><a class="tile" href="{c.lu(p)}"><span class="fr">{pic(c, key, it["t"], sizes="(min-width: 960px) 300px, 64vw")}'
                f'<span class="cap"><small>{E(it["c"])}</small>{E(it["t"])}</span></span></a></li>')
    return f'<div class="rail-wrap"><ul class="glide" data-speed="0.035">{lis}</ul></div>'


# reel-clean-bowls (1562327242301801) is a third-party TikTok repost with unblurred guests and the Li Shizhen reel carries
# medical claims: both stay in the photo bank, unused.
REELS = [('reel-takehome-range-v2', 'poster'), ('reel-braised-sauce-v2', 'sauce')]


def reels(c):
    from PIL import Image
    lis = ''
    labels = {'poster': c.s['home']['rail'][2]['t'], 'sauce': c.s['home']['rail'][4]['t'], 'proof': c.s['home']['proof_h']}
    for name, lab in REELS:
        im = Image.open(os.path.join(SRC, 'media', name + '.jpg'))
        lis += (f'<li><button class="reel" type="button" data-src="{c.u("media/" + name + ".mp4")}" aria-label="{E(c.ui["play"])}: {E(labels[lab])}">'
                f'<img src="{c.u("media/" + name + ".jpg")}" width="{im.size[0]}" height="{im.size[1]}" alt="{E(labels[lab])}" loading="lazy" decoding="async">'
                f'<span class="pl">{ICON["play"]}</span></button><p>{E(labels[lab])}</p></li>')
    return f'<section class="sec reels-sec"><div class="wrap"><h2>{E(c.ui["reels_h"])}</h2><p class="sub">{E(c.ui["reels_p"])}</p><ul class="reels">{lis}</ul></div></section>'


def art_pic(c, k, alt, sizes, eager=False, card=False):
    """An article's own image (img/articles/<slug>.webp, 1200x800); the Bridge image gate wants one per article and no reuse
    on other pages, so cards use the separate 600x400 thumb <slug>-card.webp."""
    load = 'fetchpriority="high" decoding="async"' if eager else 'loading="lazy" decoding="async"'
    f, w, h = (f'{k}-card', 600, 400) if card else (k, 1200, 800)
    return f'<img src="{c.u(f"img/articles/{f}.webp")}" width="{w}" height="{h}" alt="{E(alt)}" {load}>'


def art_cards(c, keys, hub=False):
    lis = ''
    for k in keys:
        a = c.s['articles'][k]
        lis += (f'<li><a class="acard" href="{c.lu(f"articles/{k}/")}"><span class="fr">{art_pic(c, k, a["img_alt"], "", card=True)}</span>'
                f'<span class="ab"><time datetime="{a["date"]}">{a["date"]}</time><b>{E(a["h1"])}</b><span>{E(a["desc"])}</span></span></a></li>')
    return f'<ul class="acards"{" id=\"articles-list\"" if hub else ""}>{lis}</ul>'


def area_chips(c, skip=None):
    return '<ul class="chips">' + ''.join(f'<li><a href="{c.lu(f"areas/bak-kut-teh-{a}/")}">{ICON["pin"]}{E(c.s["areas"][a]["area"])}</a></li>' for a in AREAS if a != skip) + '</ul>'


def product_tiles(c):
    out = ''
    for p in PRODUCT_PAGES:
        pg = c.s['pages'][p]
        out += (f'<li><a class="tile" href="{c.lu(p)}"><span class="fr">{pic(c, PAGE_IMG[p], pg["img_alt"], sizes="(min-width: 960px) 280px, 46vw")}'
                f'<span class="cap">{E(pg["h1"])}</span></span></a></li>')
    return f'<ul class="tiles">{out}</ul>'


def dish_list(c):
    zh = c.code == 'zh'
    out = ''
    for d in F['takehome']:
        name_en = d['en']
        # names: zh page shows the Chinese name; en/ms show the English (poster) name with the Chinese name beside it
        big, small = (d['zh'], name_en) if zh else (name_en, d['zh'])
        out += f'<li><b>{E(big)}</b><span lang="{"en" if zh else "zh-Hans"}">{E(small)}</span></li>'
    return f'<ul class="dishes" id="dishes">{out}</ul>'


def menu_block(c):
    jump = ''.join(f'<li><a href="#{CAT_ID[k]}">{E(c.ui["cats"][k])}</a></li>' for k in MCATS)
    cats = ''
    for k in MCATS:
        rows = ''
        for it in [x for x in MENU['items'] if x['category'] == k]:
            big, small, sl = m_names(c, it)
            rows += (f'<li id="{it["id"]}"><span class="mc">{E(it["code"])}</span><span class="mn"><b>{E(big)}</b><span lang="{sl}">{E(small)}</span></span>'
                     f'<span class="mp">{E(m_price(c, it))}</span></li>')
        extra = ''
        if k == 'Lunch sets':
            extra = (f'<div class="lrules"><h4>{E(c.ui["lunch_rules_h"])}</h4><ul class="ticks">'
                     + ''.join(f'<li>{E(x)}</li>' for x in c.ui['lunch_rules']) + '</ul></div>')
        fig = f'<figure class="mfig">{pic(c, "claypot-broth", c.s["pages"]["menu/"]["img_alt"], sizes="(min-width: 960px) 360px, 92vw")}</figure>' if k == 'Bak Kut Teh' else ''
        cats += f'<div class="mcat{" lunch" if k == "Lunch sets" else ""}" id="{CAT_ID[k]}"><h3>{E(c.ui["cats"][k])}</h3>{fig}{extra}<ul class="mrows">{rows}</ul></div>'
        if k == 'Fish': cats += mid_cta(c, 'wa_menu', 'whatsapp_menu_mid')
    return f'''<section class="sec mtop"><div class="wrap">
<a class="lstrip" href="#{CAT_ID['Lunch sets']}" data-cta="lunch_sets" data-ref="lunch_strip">{ICON['clock']}<span>{E(c.ui['lunch_strip'])}</span><b>{E(c.ui['lunch_strip_go'])}{ICON['go']}</b></a>
{search_box(c)}
<h2>{E(c.ui['menu_full_h'])}</h2><p class="pnote">{E(c.ui['price_note'])}</p><p class="cnote">{E(c.ui['code_note'])}</p>
<nav aria-label="{E(c.ui['menu_jump'])}"><ul class="chips mjump">{jump}</ul></nav></div></section>
<section class="sec mlist"><div class="wrap">{cats}</div></section>'''


def search_box(c):
    idx = c.u(f'assets/search-{c.code}.json') + '?v=' + VER[f'search-{c.code}.json']
    return f'''<form class="find" role="search" action="./" method="get" data-p1-suggest-wrap>
<label for="q">{E(c.ui['search_label'])}</label>
<div class="frow">{ICON['search']}<input id="q" name="q" type="search" autocomplete="off" enterkeyhint="search" placeholder="{E(c.ui['search_ph'])}" data-p1-suggest>
<button class="btn soft" type="submit">{E(c.ui['search_btn'])}</button></div></form>
<link rel="stylesheet" href="{c.a('p1-suggest.css')}">
<script src="{c.a('p1-suggest.js')}" defer data-index="{idx}" data-anchor=".frow" data-empty="{E(c.ui['search_empty'])}" data-all-label="{E(c.ui['search_all'])}" data-all-template="{E(c.ui['search_all_tpl'])}" data-label-product="{E(c.ui['sg_product'])}" data-label-page="{E(c.ui['sg_page'])}" data-label-article="{E(c.ui['sg_article'])}" data-img-base=""></script>'''


def sections(c, pg, wa_key):
    out = ''
    for i, sct in enumerate(pg['sections']):
        body = ''.join(f'<p>{E(p)}</p>' for p in sct.get('p', []))
        if sct.get('list'): body += '<ul class="ticks">' + ''.join(f'<li>{E(x)}</li>' for x in sct['list']) + '</ul>'
        if sct.get('takehome'): body += dish_list(c)
        if sct.get('link'):
            body += f'<p class="more"><a class="lnk" href="{c.lu(sct["link"])}">{E(sct["link_t"])}{ICON["go"]}</a>'
            if sct.get('link2'): body += f' <a class="lnk" href="{c.lu(sct["link2"])}">{E(sct["link2_t"])}{ICON["go"]}</a>'
            body += '</p>'
        im = f'<figure class="sfig">{pic(c, sct["img"], sct["img_alt"])}</figure>' if sct.get('img') else ''
        out += f'<section class="sec{" alt" if i % 2 else ""}"><div class="wrap {"split" if im else "narrow"}"><div><h2>{E(sct["h2"])}</h2>{body}</div>{im}</div></section>'
        if i == 0 and pg['kind'] in ('service', 'product'):
            out += f'<div class="wrap narrow">{mid_cta(c, wa_key, "whatsapp_mid")}</div>'
    return out


# ---------- pages ----------
def page_home(c):
    h = c.s['home']
    why_icons = ['home', 'pot', 'bag']
    why = ''.join(f'<li>{ICON[why_icons[i]]}<div><h3>{E(w["h"])}</h3><p>{E(w["p"])}</p></div></li>' for i, w in enumerate(h['why']))
    ways_cta = {'directions': lambda i: btn_dir(c, f'directions_ways', cls='lnk'),
                'takehome': lambda i: f'<a class="lnk" href="{c.lu("take-home-dishes/")}">{E(c.s["pages"]["take-home-dishes/"]["h1"])}{ICON["go"]}</a>',
                'wa': lambda i: btn_wa(c, 'whatsapp_ways', c.ui['wa_order'], 'wa_takehome', cls='btn wa sm')}
    ways = ''.join(f'<li><h3>{E(w["h"])}</h3><p>{E(w["p"])}</p>{ways_cta[w["cta"]](i)}</li>' for i, w in enumerate(h['ways']))
    ld = [org_ld(c), {'@type': 'WebSite', '@id': absu() + '#site', 'url': absu(), 'name': F['name'], 'inLanguage': c.L['hreflang']}]
    return head(c, h['title'], h['desc'], ld) + header(c, over=True) + f'''<main id="main">
<section class="hero">
<div class="hero-ph">{pic(c, 'hero-claypot', h['hero_alt'], sizes='(min-width: 960px) 44vw, 100vw', eager=True)}</div>
<svg class="steam" viewBox="0 0 200 220" aria-hidden="true"><path d="M60 210c-18-30 22-44 4-74s20-46 6-78"/><path d="M104 214c-20-34 24-48 6-82s22-50 6-86"/><path d="M146 210c-16-28 20-42 4-70s18-44 6-74"/></svg>
<div class="hero-tx wrap">
<h1>{E(h['h1'])}</h1>
<p class="line">{E(h['line'])}</p>
<div class="ctas hero-cta">{btn_wa(c, 'whatsapp_hero', key='wa_visit')}{btn_dir(c, 'directions_hero', cls='btn glass')}</div>
<p class="brandline">{F['trading_name']}</p>
</div>
</section>
<section class="strip"><div class="wrap"><ul>
<li>{ICON['clock']}<span>{E(h['strip_open'])}</span></li><li>{ICON['off']}<span>{E(h['strip_closed'])}</span></li><li>{ICON['pin']}<span>{E(h['strip_where'])}</span></li></ul></div></section>
<section class="sec why"><div class="wrap"><h2>{E(h['why_h'])}</h2><ul class="whys">{why}</ul>
{mid_cta(c, 'wa_visit', 'whatsapp_why')}</div></section>
<section class="sec rise menu-sec"><div class="wrap"><h2>{E(h['menu_h'])}</h2><p class="sub">{E(h['menu_p'])}</p></div>
{rail(c, h['rail'])}
<div class="wrap">{mid_cta(c, 'wa_takehome', 'whatsapp_menu_rail')}</div></section>
<section class="sec ways"><div class="wrap"><h2>{E(h['ways_h'])}</h2><ul class="wayl">{ways}</ul></div></section>
<section class="sec proof"><div class="wrap lap"><figure class="lap-ph">{pic(c, 'empty-pots-wide', h['proof_alt'], sizes='(min-width: 960px) 60vw, 92vw')}</figure>
<div class="lap-tx"><h2>{E(h['proof_h'])}</h2><p>{E(h['proof_p'])}</p>{btn_wa(c, 'whatsapp_proof', key='wa_visit')}</div></div></section>
{reels(c)}
<section class="sec alt story"><div class="wrap split"><figure class="sfig">{pic(c, 'mural-wall', h['story_alt'])}</figure>
<div><h2>{E(h['story_h'])}</h2><p>{E(h['story_p'])}</p><p class="more"><a class="lnk" href="{c.lu('about/')}">{E(h['story_link'])}{ICON['go']}</a></p></div></div></section>
<section class="sec visit"><div class="wrap split"><div><h2>{E(h['visit_h'])}</h2><p>{E(h['visit_p'])}</p>{hours_card(c, 'visit')}</div>{map_frame(c)}</div></section>
<section class="sec"><div class="wrap"><h2>{E(h['areas_h'])}</h2><p class="sub">{E(h['areas_p'])}</p>{area_chips(c)}</div></section>
<section class="sec alt"><div class="wrap"><h2>{E(h['articles_h'])}</h2>{art_cards(c, ARTS[:3])}<p class="more"><a class="lnk" href="{c.lu('articles/')}">{E(c.ui['articles_more'])}{ICON['go']}</a></p></div></section>
{cta_band(c, h['end_h'], h['end_p'], 'wa_default', 'whatsapp_end')}
</main>
''' + footer(c)


def page_inner(c):
    pg = c.s['pages'][c.path]
    kind = pg['kind']
    home = c.ui['nav_home']
    trail = [(home, ''), (pg['h1'] or PV.TITLES[c.code], c.path)]
    ld = [org_ld(c), crumbs_ld(c, trail)]
    if pg.get('faq'): ld.append(faq_ld(pg['faq']))
    if c.path == 'menu/': ld.append(menu_ld(c))
    if c.path == 'take-home-dishes/': ld.append(takehome_ld(c))
    wa_key = 'wa_menu' if c.path == 'menu/' else pg.get('wa', 'wa_default')
    if kind == 'privacy':
        facts = {'name': F['name'], 'address': F['address_line'], 'wa_display': F['phone_display'], 'wa_link': WA,
                 'tel_display': F['phone_display'], 'tel_link': TEL, 'trade': 'retail', 'extras': ['maps', 'facebook'],
                 'updated': PV.UPDATED[c.code]}
        main = f'<section class="sec"><div class="wrap narrow prose">{crumbs(c, trail)}{PV.render_main(c.code, "my", facts)}</div></section>'
        return head(c, pg['title'], pg['desc'], ld) + header(c) + f'<main id="main">{main}</main>' + footer(c)
    im = PAGE_IMG.get(c.path)
    top = f'''<section class="ptop"><div class="wrap split">
<div>{crumbs(c, trail)}<h1>{E(pg['h1'])}</h1><p class="lead">{E(pg['lead'])}</p>
<div class="ctas">{btn_wa(c, 'whatsapp_top', c.ui['wa_order'] if wa_key in ('wa_takehome', 'wa_pack', 'wa_sauce', 'wa_menu') else None, wa_key)}{btn_call(c, 'call_top')}</div>{f'<p class="pnote">{E(c.ui["price_note"])}</p>' if c.path == 'menu/' else ''}</div>
{f'<figure class="pfig">{pic(c, im, pg["img_alt"], eager=True)}</figure>' if im else ''}</div></section>'''
    body = ''
    if kind == 'hub':
        body += menu_block(c)
        body += f'<section class="sec alt"><div class="wrap"><h2>{E(c.s["home"]["menu_h"])}</h2>{product_tiles(c)}</div></section>'
    if kind == 'contact':
        body += f'<section class="sec visit"><div class="wrap split"><div>{hours_card(c, "contact")}<p class="fbline"><a class="lnk" href="{E(F["facebook"])}" target="_blank" rel="noopener" data-cta="facebook" data-ref="facebook_contact">{ICON["fb"]}{E(c.ui["fb"])}</a></p></div>{map_frame(c)}</div></section>'
    if kind == 'areas_hub':
        lis = ''
        for i, a in enumerate(AREAS):
            ar = c.s['areas'][a]
            lis += (f'<li><a class="acard" href="{c.lu(f"areas/bak-kut-teh-{a}/")}"><span class="fr">{pic(c, AREA_IMG[i % len(AREA_IMG)], ar["h1"], sizes="(min-width: 960px) 360px, 92vw")}</span>'
                    f'<span class="ab"><b>{E(ar["h1"])}</b><span>{E(ar["intro"])}</span></span></a></li>')
        body += f'<section class="sec"><div class="wrap"><ul class="acards">{lis}</ul></div></section>'
    if kind == 'articles_hub':
        body += f'<section class="sec"><div class="wrap">{art_cards(c, ARTS, hub=True)}</div></section>'
    body += sections(c, pg, wa_key)
    if kind in ('service', 'product', 'hub'):
        others = [p for p in PRODUCT_PAGES if p != c.path]
        rel = ''.join(f'<li><a href="{c.lu(p)}">{E(c.s["pages"][p]["h1"])}</a></li>' for p in others)
        body += f'<section class="sec"><div class="wrap"><h2>{E(c.ui["related_h"])}</h2><ul class="chips plain">{rel}</ul>{area_chips(c)}</div></section>'
    if kind == 'about':
        body += reels(c)
    body += faq_block(c, pg.get('faq'))
    body += cta_band(c, pg['cta_h'], pg['cta_p'], wa_key, 'whatsapp_end')
    return head(c, pg['title'], pg['desc'], ld) + header(c) + f'<main id="main">{top}{body}</main>' + footer(c)


def page_area(c, a):
    ar = c.s['areas'][a]; en_ar = EN['areas'][a]
    i = AREAS.index(a)
    trail = [(c.ui['nav_home'], ''), (c.s['pages']['areas/']['h1'], 'areas/'), (ar['h1'], c.path)]
    ld = [org_ld(c, area=en_ar['area']), crumbs_ld(c, trail), faq_ld(ar['faq'])]
    why = ''.join(f'<li>{E(w)}</li>' for w in ar['why'])
    main = f'''<section class="ptop"><div class="wrap split">
<div>{crumbs(c, trail)}<h1>{E(ar['h1'])}</h1><p class="lead">{E(ar['intro'])}</p>
<div class="ctas">{btn_wa(c, 'whatsapp_area_top', key='wa_area', area=ar['area'])}{btn_dir(c, 'directions_area_top')}</div></div>
<figure class="pfig">{pic(c, AREA_IMG[i % len(AREA_IMG)], c.s['home']['hero_alt'], eager=True)}</figure></div></section>
<section class="sec"><div class="wrap narrow"><h2>{E(c.ui['area_why_h'])}</h2><ul class="ticks">{why}</ul><p>{E(ar['body'])}</p><p>{E(ar['local'])}</p>
{mid_cta(c, 'wa_visit', 'whatsapp_area_mid')}</div></section>
<section class="sec alt"><div class="wrap">{product_tiles(c)}</div></section>
<section class="sec visit"><div class="wrap split"><div><h2>{E(c.ui['area_way_h'])}</h2><p>{E(ar['way'])}</p>{hours_card(c, 'area')}</div>{map_frame(c)}</div></section>
{faq_block(c, ar['faq'])}
<section class="sec"><div class="wrap"><h2>{E(c.ui['areas_list_h'])}</h2>{area_chips(c, skip=a)}</div></section>
{cta_band(c, c.s['home']['end_h'], c.s['home']['end_p'], 'wa_default', 'whatsapp_end')}'''
    return head(c, ar['title'], ar['desc'], ld) + header(c) + f'<main id="main">{main}</main>' + footer(c)


def page_article(c, k):
    a = c.s['articles'][k]
    trail = [(c.ui['nav_home'], ''), (c.s['pages']['articles/']['h1'], 'articles/'), (a['h1'], c.path)]
    ld = [org_ld(c), crumbs_ld(c, trail), {'@type': 'BlogPosting', 'headline': a['h1'], 'description': a['desc'], 'inLanguage': c.L['hreflang'],
          'datePublished': a['date'], 'dateModified': a['date'], 'image': [absu(f'img/articles/{k}.jpg'), absu(f'img/articles/{k}.webp')],
          'mainEntityOfPage': absu(c.site_path), 'author': {'@type': 'Organization', 'name': F['name'], '@id': absu() + '#restaurant'},
          'publisher': {'@id': absu() + '#restaurant'}}]
    body = ''
    for i, s in enumerate(a['body']):
        body += f'<h2>{E(s["h2"])}</h2>' + ''.join(f'<p>{E(p)}</p>' for p in s.get('p', []))
        if s.get('list'): body += '<ul class="ticks">' + ''.join(f'<li>{E(x)}</li>' for x in s['list']) + '</ul>'
        if i == 1: body += mid_cta(c, 'wa_default', 'whatsapp_article_mid')
    more = [x for x in ARTS if x != k][:3]
    main = f'''<article class="art"><div class="wrap narrow">{crumbs(c, trail)}
<h1>{E(a['h1'])}</h1><p class="meta"><time datetime="{a['date']}">{c.ui['published']} {a['date']}</time> · {E(F['name'])}</p>
<figure class="afig">{art_pic(c, k, a['img_alt'], '(min-width: 960px) 720px, 92vw', eager=True)}</figure>
<p class="lead">{E(a['lead'])}</p>
<div class="prose">{body}</div>
</div></article>
<section class="sec alt"><div class="wrap"><h2>{E(c.ui['related_h'])}</h2>{art_cards(c, more)}</div></section>
{cta_band(c, c.s['home']['end_h'], c.s['home']['end_p'], 'wa_default', 'whatsapp_end')}'''
    return head(c, a['title'], a['desc'], ld, og_img=f'img/articles/{k}.jpg', og_type='article') + header(c) + f'<main id="main">{main}</main>' + footer(c)


# ---------- search index (rule 31), one per language, URLs relative to <lang>/menu/ ----------
def search_index(L):
    c = Ctx(L, 'menu/')
    s = S[L['code']]
    thumb = lambda k: c.u(f'img/{k}-{IMG[k][0][0]}.webp')
    rel = lambda p: '../' + p  # from <lang>/menu/ to <lang>/<p>
    items = []
    for p in PRODUCT_PAGES:
        items.append({'t': 'product', 'n': s['pages'][p]['h1'], 'u': rel(p), 'i': thumb(PAGE_IMG[p]), 'c': s['ui']['nav_menu'],
                      'k': 'bak kut teh 肉骨茶 claypot herbal sauce pack'})
    for d in F['takehome']:
        items.append({'t': 'product', 'n': d['zh'] + ' ' + d['en'], 'u': rel('take-home-dishes/') + '#dishes',
                      'i': thumb(d['img'] or 'takehome-poster'), 'c': s['pages']['take-home-dishes/']['h1']})
    for it in MENU['items']:
        big, small, _ = m_names(c, it)
        k = ' '.join([it['code'], it['code'].replace(' ', ''), it['zh'], it['en'], it['en_display'], it['ms']])
        if 'Bak Kut Teh' in it['en']: k += ' bkt bak kut teh 肉骨茶'
        if '猪脚' in it['zh'] or '猪手' in it['zh']: k += ' pork leg trotter kaki babi'
        if '扣肉' in it['zh']: k += ' khau yuk kau yoke'
        items.append({'t': 'product', 'n': big + ' · ' + small, 'u': rel('menu/') + '#' + it['id'], 'p': m_price(c, it),
                      'i': c.u('img/ic/' + CAT_ICON.get(it['category'], 'bowl') + '.svg'), 'c': it['code'] + ' · ' + s['ui']['cats'][it['category']], 'k': k})
    for p in ('about/', 'contact/', 'areas/', 'articles/'):
        items.append({'t': 'page', 'n': s['pages'][p]['h1'], 'u': rel(p), 'i': c.u('img/ic/page.svg')})
    for a in AREAS:
        items.append({'t': 'page', 'n': s['areas'][a]['h1'], 'u': rel(f'areas/bak-kut-teh-{a}/'), 'c': s['ui']['nav_areas'], 'i': c.u('img/ic/pin.svg')})
    for a in ARTS:
        items.append({'t': 'article', 'n': s['articles'][a]['h1'], 'u': rel(f'articles/{a}/'), 'i': c.u(f'img/articles/{a}-card.webp')})
    return json.dumps({'v': 1, 'items': items}, ensure_ascii=False, separators=(',', ':'))


def llms(c_en):
    lines = [f'# {F["name"]} ({F["trading_name"]})', '',
             f'> Pontian-style claypot bak kut teh restaurant at {F["address_line"]}. Dine in Tuesday to Sunday 11:00 AM to 10:00 PM, closed every Monday. '
             f'Take-home dishes, braised sauce and bak kut teh herbal packs by WhatsApp {F["phone_display"]} ({WA}). Dine-in menu with prices (MYR) at /menu/; prices may change, confirm on WhatsApp. Take-home pack prices: ask on WhatsApp.', '',
             '## Pages (English; Malay at /ms/, Simplified Chinese at /zh/)']
    for p in PATHS:
        if p == '': t = EN['home']['title']
        elif p.startswith('areas/bak-kut-teh-'): t = EN['areas'][p.split('bak-kut-teh-')[1].strip('/')]['title']
        elif p.startswith('articles/') and p != 'articles/': t = EN['articles'][p.split('/')[1]]['title']
        else: t = EN['pages'][p]['title']
        lines.append(f'- [{t}]({absu(p)})')
    lines += ['', '## Facts', f'- Phone and WhatsApp: {F["phone_display"]} (the only shop number)', f'- Facebook: {F["facebook"]}',
              f'- Company: {F["legal_name"]}', '- Founders: young people from Pontian, carrying on their fathers\' cooking.', '']
    return '\n'.join(lines)


def main():
    if os.path.isdir(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT)
    img_meta()
    shutil.copytree(os.path.join(SRC, 'img'), os.path.join(OUT, 'img'))
    shutil.copytree(os.path.join(SRC, 'media'), os.path.join(OUT, 'media'))
    os.makedirs(os.path.join(OUT, 'assets'))
    shutil.copytree(os.path.join(SRC, 'fonts'), os.path.join(OUT, 'assets', 'fonts'))
    for f in ('site.css', 'site.js', 'p1-cta.js', 'p1-suggest.js', 'p1-suggest.css'):
        shutil.copy(os.path.join(SRC, 'assets', f), os.path.join(OUT, 'assets', f)); VER[f] = h8(os.path.join(OUT, 'assets', f))
    for L in LANGS:
        fn = f'search-{L["code"]}.json'
        open(os.path.join(OUT, 'assets', fn), 'w', encoding='utf-8').write(search_index(L)); VER[fn] = h8(os.path.join(OUT, 'assets', fn))
    built = {}
    for L in LANGS:
        for p in PATHS:
            c = Ctx(L, p)
            if p == '': html_ = page_home(c)
            elif p.startswith('areas/bak-kut-teh-'): html_ = page_area(c, p.split('bak-kut-teh-')[1].strip('/'))
            elif p.startswith('articles/') and p != 'articles/': html_ = page_article(c, p.split('/')[1])
            else: html_ = page_inner(c)
            sp = c.site_path
            os.makedirs(os.path.join(OUT, sp), exist_ok=True)
            open(os.path.join(OUT, sp, 'index.html'), 'w', encoding='utf-8').write(html_)
            built[sp] = html_
    open(os.path.join(OUT, 'sitemap.xml'), 'w').write(I18N.sitemap_xml(absu, PATHS, LASTMOD))
    open(os.path.join(OUT, 'llms.txt'), 'w', encoding='utf-8').write(llms(None))
    open(os.path.join(OUT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {absu("sitemap.xml")}\n')
    open(os.path.join(OUT, 'site.webmanifest'), 'w', encoding='utf-8').write(json.dumps({
        'name': F['name'] + ' ' + F['name_zh'], 'short_name': F['name_zh'], 'start_url': './', 'display': 'browser',
        'background_color': '#FFFBF4', 'theme_color': '#3B2416',
        'icons': [{'src': 'img/icon-192.png', 'sizes': '192x192', 'type': 'image/png'}, {'src': 'img/icon-512.png', 'sizes': '512x512', 'type': 'image/png'}]}, ensure_ascii=False))
    # gates
    probs = I18N.check_twins(set(built)) + I18N.check_privacy(set(built), built)
    try:
        sys.path.insert(0, TPL); import reviews
        reviews.check_no_rating(built)  # raises SystemExit on any rating claim
    except SystemExit as ex:
        probs.append(str(ex))
    for sp, h in built.items():
        if h.count('<h1') != 1: probs.append(f'{sp}: {h.count("<h1")} h1')
    print(f'{len(built)} pages -> {OUT}')
    if probs:
        print('GATE FAIL:\n' + '\n'.join(probs)); sys.exit(1)
    print('gates ok (twins, privacy, no-rating, one h1)')


if __name__ == '__main__':
    main()
