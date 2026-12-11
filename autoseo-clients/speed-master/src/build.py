#!/usr/bin/env python3
"""Speed Master M Enterprise (Banting) AutoSEO preview builder. EN written once, ms/zh = cheap translation (Rule 6).
python3 build.py  -> ../site/  (config site.json: live_domain empty while on preview)"""
import json, os, re, sys, hashlib, html, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..', 'site')
sys.path.insert(0, HERE)
sys.path.insert(0, '/mnt/project-files/autoseo-template/privacy/')
import content_en, content_ms, content_zh, privacy_page as PV
CFG = json.load(open(os.path.join(HERE, 'site.json')))
SLUG = CFG['slug']
if CFG.get('live_domain'):
    ORIGIN = 'https://' + CFG['live_domain']; BASE = '/'
else:
    ORIGIN = 'https://autoseo.my'; BASE = f'/preview/{SLUG}/'
SITE = ORIGIN + BASE
# Facts (only verified: FB intro, signboards, Google listing 11 Dec 2026)
F = dict(name='Speed Master M Enterprise', street='54, Jalan Emas 8, Bandar Sungai Emas', postcode='42700', city='Banting',
         region='Selangor', address='54, Jalan Emas 8, Bandar Sungai Emas, 42700 Banting, Selangor',
         lat=2.8238064, lng=101.5355908, wa1='60102222990', tel1='+60102222990', disp1='010-222 2990',
         wa2='60166083557', tel2='+60166083557', disp2='016-608 3557',
         fb='https://www.facebook.com/people/Speed-Master-M-Enterprise/100083211458345/',
         gmaps='https://maps.google.com/?cid=18041937701346873471',
         waze='https://waze.com/ul?ll=2.8238064%2C101.5355908&navigate=yes')
LANGS = [('en', '', content_en, 'en-MY'), ('ms', 'ms/', content_ms, 'ms-MY'), ('zh', 'zh/', content_zh, 'zh-Hans-MY')]
HREFLANG = {'en': 'en', 'ms': 'ms', 'zh': 'zh-Hans'}
E = lambda s: html.escape(str(s), quote=True)
from urllib.parse import quote

def h8(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()[:8]
def wa(text, num=None): return f"https://wa.me/{num or F['wa1']}?text={quote(text)}"
def url(L, path=''): return BASE + L[1] + path
def abs_(L, path=''): return ORIGIN + url(L, path)

PAGES = ['', 'auto-gearbox-repair/', 'cvt-gearbox-repair/', 'gearbox-for-sale/', 'gearbox-parts-supply/', 'ecu-repair/', 'ecu-remap/',
         'areas/', 'about/', 'faq/', 'contact/', 'privacy/']

ICON = {
 'wa': '<svg viewBox="0 0 24 24" aria-hidden="true" width="20" height="20"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.8 11.9 11.9 0 0 0 4.6 4c1.7.7 2.4.8 3.2.7.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3Z"/></svg>',
 'tel': '<svg viewBox="0 0 24 24" aria-hidden="true" width="20" height="20"><path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" d="M5 3.5h3.2l1.6 4.2-2 1.4a11 11 0 0 0 5.1 5.1l1.4-2 4.2 1.6V17a2.5 2.5 0 0 1-2.7 2.5A15.6 15.6 0 0 1 2.5 6.2 2.5 2.5 0 0 1 5 3.5Z"/></svg>',
 'pin': '<svg viewBox="0 0 24 24" aria-hidden="true" width="18" height="18"><path fill="none" stroke="currentColor" stroke-width="1.8" d="M12 21s-7-6.1-7-11.5a7 7 0 0 1 14 0C19 14.9 12 21 12 21Z"/><circle cx="12" cy="9.5" r="2.4" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>',
 'clock': '<svg viewBox="0 0 24 24" aria-hidden="true" width="18" height="18"><circle cx="12" cy="12" r="8.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M12 7.5V12l3 2" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>',
 'user': '<svg viewBox="0 0 24 24" aria-hidden="true" width="18" height="18"><circle cx="12" cy="8" r="3.6" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M4.5 20a7.5 7.5 0 0 1 15 0" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>',
 'arrow': '<svg viewBox="0 0 24 24" aria-hidden="true" width="18" height="18"><path d="M5 12h13m-5-5 5 5-5 5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
}
# The gear gate: P R N D with the lever travelling to D (one orchestrated moment on load).
GATE = ('<svg class="gate" viewBox="0 0 120 220" aria-hidden="true"><rect x="2" y="2" width="116" height="216" rx="22" class="gate-bg"/>'
        '<path d="M60 34V186" class="gate-slot"/>'
        + ''.join(f'<text x="92" y="{y}" class="gate-l{" on" if c=="D" else ""}">{c}</text>' for c, y in (('P', 46), ('R', 90), ('N', 134), ('D', 178)))
        + '<g class="lever"><circle cx="60" cy="40" r="17" class="knob"/><circle cx="60" cy="40" r="6" class="knob-dot"/></g></svg>')

def shared(L):
    return L[2].UI

def head(L, path, title, desc, ld, og_alt):
    code, pre, C, lc = L
    alts = ''.join(f'<link rel="alternate" hreflang="{HREFLANG[x[0]]}" href="{abs_(x, path)}">' for x in LANGS)
    alts += f'<link rel="alternate" hreflang="x-default" href="{abs_(LANGS[0], path)}">'
    og = SITE + 'media/og.jpg'
    return f'''<!doctype html><html lang="{lc}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(title)}</title><meta name="description" content="{E(desc)}">
<link rel="canonical" href="{abs_(L, path)}">{alts}
<meta property="og:type" content="website"><meta property="og:site_name" content="{F['name']}"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{abs_(L, path)}">
<meta property="og:image" content="{og}"><meta property="og:image:secure_url" content="{og}"><meta property="og:image:type" content="image/jpeg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{E(og_alt)}"><meta property="og:locale" content="{lc.replace('-', '_')}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(title)}"><meta name="twitter:description" content="{E(desc)}"><meta name="twitter:image" content="{og}">
<meta name="theme-color" content="#0F1C3F"><link rel="icon" href="{BASE}media/favicon.png" type="image/png"><link rel="apple-touch-icon" href="{BASE}media/apple-touch-icon.png">
<link rel="preload" href="{BASE}fonts/saira-condensed-800.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{BASE}site.css?v={CSSV}">
<script>document.documentElement.classList.add('js')</script>
{''.join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False, separators=(',', ':')) + '</script>' for x in ld)}
</head>'''

def header(L, path):
    U = shared(L)
    nav = [('', U['nav_home']), ('#services', U['nav_services']), ('areas/', U['nav_areas']), ('about/', U['nav_about']), ('faq/', U['nav_faq']), ('contact/', U['nav_contact'])]
    def href(p):
        return url(L, '') + p if p.startswith('#') else url(L, p)
    links = ''.join(f'<a href="{href(p)}"{" aria-current=\"page\"" if p == path else ""}>{E(t)}</a>' for p, t in nav)
    langs = ''.join(f'<a href="{url(x, path)}" hreflang="{HREFLANG[x[0]]}" lang="{x[3]}"{" aria-current=\"true\"" if x[0] == L[0] else ""}>{E(x[2].UI["lang_name"])}</a>' for x in LANGS)
    return f'''<body><a class="skip" href="#main">{E(U['skip'])}</a>
<header class="top"><div class="wrap top-in"><a class="brand" href="{url(L)}"><span class="b1">SPEED MASTER</span><span class="b2">M Enterprise · Banting</span></a>
<nav class="lang" aria-label="{E(U['lang_switch'])}">{langs}</nav>
<a class="top-wa" href="{wa(U['wa_text_default'])}" target="_blank" rel="noopener nofollow" data-cta="whatsapp_{pid(path)}_nav" data-ref="nav">{ICON['wa']}<span>{E(U['wa_short'])}</span></a>
<button class="burger" aria-expanded="false" aria-controls="menu"><span></span><span></span><span class="sr">{E(U['menu'])}</span></button></div>
<nav id="menu" class="menu" aria-label="Menu"><div class="wrap">{links}<div class="menu-lang">{langs}</div></div></nav></header>'''

def pid(path): return (path.strip('/').replace('/', '_') or 'home')

def footer(L, path):
    U = shared(L); C = L[2]
    svc = ''.join(f'<li><a href="{url(L, s["slug"] + "/")}">{E(s["name"])}</a></li>' for s in C.SERVICES)
    p = pid(path)
    return f'''<footer class="foot"><div class="wrap foot-in">
<div><p class="f-brand">SPEED MASTER <span>M Enterprise</span></p><p>{E(C.BIZ_DESC)}</p>
<p><a class="rev" href="{F['gmaps']}" target="_blank" rel="noopener">{E(U['reviews'])}</a></p></div>
<div><h2>{E(U['nav_services'])}</h2><ul>{svc}</ul></div>
<div><h2>{E(U['nav_contact'])}</h2><p>{ICON['pin']} {E(F['address'])}</p><p>{ICON['clock']} {E(U['hours'])}</p>
<p>{ICON['user']} Poh <a href="tel:{F['tel1']}" data-cta="call_{p}_footer" data-ref="footer">{F['disp1']}</a><br>{ICON['user']} Ck Tey <a href="tel:{F['tel2']}" data-cta="call_{p}_footer_tey" data-ref="footer">{F['disp2']}</a></p>
<p><a href="{F['waze']}" target="_blank" rel="noopener" data-cta="map_{p}_footer_waze" data-ref="footer">{E(U['waze'])}</a> · <a href="{F['gmaps']}" target="_blank" rel="noopener" data-cta="map_{p}_footer_gmaps" data-ref="footer">{E(U['gmaps'])}</a> · <a href="{F['fb']}" target="_blank" rel="noopener">Facebook</a></p></div>
</div><div class="wrap foot-base"><span>© 2026 {F['name']}. {E(U['rights'])}</span><a href="{url(L, 'privacy/')}">{E(U['privacy'])}</a> <a href="{url(L, 'areas/')}">{E(U['nav_areas'])}</a> <a href="{url(L, 'faq/')}">{E(U['nav_faq'])}</a></div></footer>
<nav class="dock" aria-label="Contact"><a class="d-wa" href="{wa(U['wa_text_default'])}" target="_blank" rel="noopener nofollow" data-cta="whatsapp_{p}_sticky" data-ref="sticky-dock">{ICON['wa']}{E(U['wa_poh'])}</a><a class="d-tel" href="tel:{F['tel1']}" data-cta="call_{p}_sticky" data-ref="sticky-dock">{ICON['tel']}{E(U['call'])}</a></nav>
<script src="{BASE}site.js?v={JSV}" defer></script><script src="{BASE}p1-cta.js?v={CTAV}" defer></script></body></html>'''

def btns(L, text, place, path, second=True):
    U = shared(L); p = pid(path)
    s = f'<div class="btns"><a class="btn wa" href="{wa(text)}" target="_blank" rel="noopener nofollow" data-cta="whatsapp_{p}_{place}" data-ref="{place}">{ICON["wa"]}{E(U["wa_poh"])}</a>'
    if second:
        s += f'<a class="btn ghost" href="tel:{F["tel1"]}" data-cta="call_{p}_{place}" data-ref="{place}-call">{ICON["tel"]}{E(U["call"])} {F["disp1"]}</a>'
    return s + '</div>'

def img(name, alt, sizes, w, h, cls='', lazy=True, extra=''):
    return (f'<img src="{BASE}media/{name}.jpg" alt="{E(alt)}" width="{w}" height="{h}" sizes="{sizes}"'
            f'{" loading=\"lazy\" decoding=\"async\"" if lazy else " fetchpriority=\"high\""}{f" class=\"{cls}\"" if cls else ""}{extra}>')

DIMS = {'shopfront-signboard': (1021, 574), 'shopfront-cvt-gearbox-signboard': (958, 1280), 'gearbox-on-bench': (720, 1280),
        'gearbox-removal-on-lift': (960, 1280), 'car-arriving-on-tow-truck': (1280, 720), 'mpv-arriving-for-gearbox-check': (720, 1280)}

def business(L, path=''):
    C = L[2]
    return {'@type': 'AutoRepair', '@id': SITE + '#business', 'name': F['name'], 'url': abs_(L), 'telephone': F['tel1'],
            'image': [SITE + 'media/shopfront-signboard.jpg', SITE + 'media/shopfront-cvt-gearbox-signboard.jpg'],
            'description': C.BIZ_DESC,
            'address': {'@type': 'PostalAddress', 'streetAddress': F['street'], 'postalCode': F['postcode'], 'addressLocality': F['city'], 'addressRegion': F['region'], 'addressCountry': 'MY'},
            'geo': {'@type': 'GeoCoordinates', 'latitude': F['lat'], 'longitude': F['lng']}, 'hasMap': F['gmaps'],
            'openingHoursSpecification': [{'@type': 'OpeningHoursSpecification', 'dayOfWeek': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'], 'opens': '08:00', 'closes': '18:00'}],
            'areaServed': [{'@type': 'Place', 'name': n} for n in ['Banting', 'Kuala Langat', 'Jenjarom', 'Telok Panglima Garang', 'Klang', 'Sepang']],
            'sameAs': [F['gmaps'], F['fb']],
            'contactPoint': [{'@type': 'ContactPoint', 'telephone': F['tel1'], 'contactType': 'customer service', 'name': 'Poh'},
                             {'@type': 'ContactPoint', 'telephone': F['tel2'], 'contactType': 'customer service', 'name': 'Ck Tey'}],
            'inLanguage': L[3]}

def crumbs(L, items):
    return {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': abs_(L, p)} for i, (n, p) in enumerate(items)]}

def faq_ld(qas):
    if len(qas) < 2: return None
    return {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in qas]}

def graph(*nodes): return [{'@context': 'https://schema.org', '@graph': [n for n in nodes if n]}]

def faq_html(qas, cls='faq'):
    return f'<div class="{cls}">' + ''.join(f'<div class="qa"><h3>{E(q)}</h3><p>{E(a)}</p></div>' for q, a in qas) + '</div>'

def crumb_html(L, items):
    U = shared(L)
    return '<nav class="crumb" aria-label="Breadcrumb"><a href="' + url(L) + '">' + E(U['crumb_home']) + '</a>' + ''.join(f' / <span>{E(n)}</span>' for n, p in items) + '</nav>'

def proof(L):
    U = shared(L)
    return (f'<ul class="proof"><li>{ICON["clock"]}{E(U["hours_short"])}</li><li>{ICON["pin"]}Bandar Sungai Emas, Banting</li>'
            f'<li>{ICON["user"]}Poh {F["disp1"]} · Ck Tey <a href="tel:{F["tel2"]}" data-cta="call_PID_proof_tey" data-ref="hero-call">{F["disp2"]}</a></li></ul>')

def end_band(L, path, text):
    U = shared(L)
    return f'<section class="end"><div class="wrap"><h2>{E(U["end_title"])}</h2><p>{E(U["end_line"])}</p>{btns(L, text, "bottom", path)}</div></section>'

def other_services(L, cur):
    U = shared(L); C = L[2]
    items = ''.join(f'<li><a href="{url(L, s["slug"] + "/")}"><b>{E(s["name"])}</b><span>{E(s["card"])}</span>{ICON["arrow"]}</a></li>' for s in C.SERVICES if s['slug'] != cur)
    return f'<section class="more"><div class="wrap"><h2>{E(U["other_services"])}</h2><ul class="svc-list">{items}</ul><p><a class="txt" href="{url(L, "areas/")}">{E(U["areas_link"])}</a></p></div></section>'

def page(L, path, title, desc, ld, main, og_alt=None):
    s = head(L, path, title, desc, ld, og_alt or F['name']) + header(L, path) + f'<main id="main">{main}</main>' + footer(L, path)
    return s.replace('PID', pid(path))

# ---------------- pages ----------------
def home(L):
    C = L[2]; U = C.UI; H = C.HOME; path = ''
    svc = ''.join(f'''<li class="tile"><a href="{url(L, s['slug'] + '/')}">{img(s['photo'], s['photo_alt'], '(max-width:700px) 46vw, 300px', *DIMS[s['photo']])}<span class="t-n">{E(s['name'])}</span><span class="t-l">{E(s['card'])}</span></a>
<a class="t-wa" href="{wa(s['wa_text'])}" target="_blank" rel="noopener nofollow" data-cta="whatsapp_home_svc_{s['slug']}" data-ref="service-{s['slug']}" aria-label="{E(U['wa_short'])}: {E(s['name'])}">{ICON['wa']}</a></li>''' for s in C.SERVICES)
    cap = {s['photo']: s['photo_cap'] for s in C.SERVICES}
    reel_items = ['gearbox-removal-on-lift', 'gearbox-on-bench', 'car-arriving-on-tow-truck', 'shopfront-cvt-gearbox-signboard', 'mpv-arriving-for-gearbox-check']
    alts = {s['photo']: s['photo_alt'] for s in C.SERVICES}
    reel = ''.join(f'<figure>{img(n, alts[n], "(max-width:700px) 78vw, 340px", *DIMS[n])}<figcaption>{E(cap[n])}</figcaption></figure>' for n in reel_items)
    steps = ''.join(f'<li><h3>{E(t)}</h3><p>{E(d)}</p></li>' for t, d in H['how'])
    about = ''.join(f'<p>{E(x)}</p>' for x in H['about_p'])
    ld = graph(business(L), {'@type': 'WebSite', '@id': SITE + '#website', 'url': abs_(L), 'name': F['name'], 'inLanguage': L[3]}, faq_ld(H['faq']))
    main = f'''<section class="hero"><div class="hero-media">{img('shopfront-signboard', 'Speed Master M Enterprise shopfront in Bandar Sungai Emas, Banting, with the automatic transmission maintenance signboard', '(max-width:700px) 100vw, 640px', 1021, 574, 'hero-img', lazy=False)}</div>
<div class="wrap hero-in"><div class="hero-txt"><h1>{E(H['h1'])}</h1><p class="lede">{E(H['lead'])}</p>{btns(L, H['wa_text'], 'hero', path)}{proof(L)}</div>{GATE}</div></section>
<section class="svc" id="services"><div class="wrap"><h2>{E(H['svc_title'])}</h2><p class="sub">{E(H['svc_lead'])}</p><ul class="tiles">{svc}</ul></div></section>
<section class="jobs"><div class="wrap"><h2>{E(H['jobs_title'])}</h2><p class="sub">{E(H['jobs_lead'])}</p></div>
<div class="reel-wrap"><div class="reel" tabindex="0" aria-label="{E(H['jobs_title'])}">{reel}</div><div class="wrap reel-ctl"><button class="rv prev" aria-label="Previous">‹</button><button class="rv next" aria-label="Next">›</button></div></div></section>
<section class="how"><div class="wrap"><h2>{E(H['how_title'])}</h2><ol class="steps">{steps}</ol>{btns(L, H['wa_text'], 'band', path)}</div></section>
<section class="about-s"><div class="wrap two"><div><h2>{E(H['about_title'])}</h2>{about}</div>
<figure class="tall">{img('shopfront-cvt-gearbox-signboard', 'Speed Master M Enterprise shopfront with the CVT gearbox auto parts supply signboard', '(max-width:700px) 100vw, 420px', 958, 1280)}<figcaption>{E(U['photo_note'])}</figcaption></figure></div></section>
<section class="visit"><div class="wrap"><h2>{E(U['address_label'])}</h2><div class="visit-grid"><p>{ICON['pin']}<span>{E(F['address'])}</span></p><p>{ICON['clock']}<span>{E(U['hours'])}</span></p>
<p>{ICON['user']}<span>Poh <a href="tel:{F['tel1']}" data-cta="call_home_visit" data-ref="visit">{F['disp1']}</a> · Ck Tey <a href="tel:{F['tel2']}" data-cta="call_home_visit_tey" data-ref="visit">{F['disp2']}</a></span></p></div>
<div class="btns"><a class="btn ghost" href="{F['waze']}" target="_blank" rel="noopener" data-cta="map_home_visit_waze" data-ref="visit">{E(U['waze'])}</a><a class="btn ghost" href="{F['gmaps']}" target="_blank" rel="noopener" data-cta="map_home_visit_gmaps" data-ref="visit">{E(U['gmaps'])}</a></div></div></section>
<section class="faq-s"><div class="wrap"><h2>{E(U['faq_title'])}</h2>{faq_html(H['faq'])}{btns(L, H['wa_text'], 'faq', path, False)}</div></section>
{end_band(L, path, H['wa_text'])}'''
    return page(L, path, H['title'], H['desc'], ld, main)

def service(L, s):
    C = L[2]; U = C.UI; path = s['slug'] + '/'
    body = ''
    for i, (h, paras, items) in enumerate(s['sections']):
        body += f'<section class="blk"><h2>{E(h)}</h2>' + ''.join(f'<p>{E(p)}</p>' for p in (paras or []))
        if items: body += '<ul class="ticks">' + ''.join(f'<li>{E(x)}</li>' for x in items) + '</ul>'
        body += '</section>'
        if i == 0:
            body += f'<figure class="svc-fig">{img(s["photo"], s["photo_alt"], "(max-width:700px) 92vw, 460px", *DIMS[s["photo"]])}<figcaption>{E(s["photo_cap"])}</figcaption></figure>'
            body += btns(L, s['wa_text'], 'band', path)
    send = '<ul class="send">' + ''.join(f'<li>{E(x)}</li>' for x in s['send']) + '</ul>'
    ld = graph(business(L) | {'@id': SITE + '#business'},
               {'@type': 'Service', 'name': s['name'], 'serviceType': s['name'], 'description': s['lead'], 'provider': {'@id': SITE + '#business'},
                'areaServed': {'@type': 'Place', 'name': 'Banting, Kuala Langat, Selangor'}, 'url': abs_(L, path)},
               crumbs(L, [(U['crumb_home'], ''), (s['name'], path)]), faq_ld(s['faq']))
    main = f'''<section class="phead"><div class="wrap">{crumb_html(L, [(s['name'], path)])}<h1>{E(s['h1'])}</h1><p class="lede-l">{E(s['lead'])}</p>{btns(L, s['wa_text'], 'top', path)}{proof(L)}</div></section>
<div class="wrap prose">{body}<section class="blk sendbox"><h2>{E(U['send_title'])}</h2>{send}{btns(L, s['wa_text'], 'send', path, False)}</section>
<section class="blk"><h2>{E(U['faq_title'])}</h2>{faq_html(s['faq'])}{btns(L, s['wa_text'], 'faq', path, False)}</section></div>
{other_services(L, s['slug'])}{end_band(L, path, s['wa_text'])}'''
    return page(L, path, s['title'], s['desc'], ld, main, s['photo_alt'])

def areas(L):
    C = L[2]; U = C.UI; A = C.AREAS; path = 'areas/'
    rows = ''.join(f'<tr><th scope="row">{E(n)}</th><td>{E(k)}</td></tr>' for n, k in C.DIST)
    ld = graph(business(L), crumbs(L, [(U['crumb_home'], ''), (U['nav_areas'], path)]))
    svc = ''.join(f'<li><a href="{url(L, s["slug"] + "/")}">{E(s["name"])}</a></li>' for s in C.SERVICES)
    main = f'''<section class="phead"><div class="wrap">{crumb_html(L, [(U['nav_areas'], path)])}<h1>{E(A['h1'])}</h1><p class="lede-l">{E(A['lead'])}</p>{btns(L, U['wa_text_default'], 'top', path)}</div></section>
<div class="wrap prose">{''.join(f'<p>{E(p)}</p>' for p in A['intro'])}
<section class="blk"><h2>{E(A['table_title'])}</h2><table class="dist"><thead><tr><th scope="col">{E(A['table_head'][0])}</th><th scope="col">{E(A['table_head'][1])}</th></tr></thead><tbody>{rows}</tbody></table></section>
<section class="blk"><h2>{E(A['near_title'])}</h2><p>{E(A['near_p'])}</p></section>
<section class="blk"><h2>{E(A['far_title'])}</h2><p>{E(A['far_p'])}</p>{btns(L, U['wa_text_default'], 'band', path)}</section>
<section class="blk"><h2>{E(A['how_title'])}</h2><p>{E(A['how_p'])}</p><div class="btns"><a class="btn ghost" href="{F['waze']}" target="_blank" rel="noopener" data-cta="map_areas_waze" data-ref="areas">{E(U['waze'])}</a><a class="btn ghost" href="{F['gmaps']}" target="_blank" rel="noopener" data-cta="map_areas_gmaps" data-ref="areas">{E(U['gmaps'])}</a></div></section>
<section class="blk"><h2>{E(U['nav_services'])}</h2><ul class="ticks">{svc}</ul></section></div>{end_band(L, path, U['wa_text_default'])}'''
    return page(L, path, A['title'], A['desc'], ld, main)

def about(L):
    C = L[2]; U = C.UI; A = C.ABOUT; path = 'about/'
    ppl = ''.join(f'<li><b>{E(n)}</b><a href="tel:+6{t.replace("-", "").replace(" ", "")}" data-cta="call_about_{n.split()[0].lower()}" data-ref="about">{E(t)}</a><span>{E(d)}</span><a class="mini-wa" href="{wa(U["wa_text_default"], "6" + t.replace("-", "").replace(" ", ""))}" target="_blank" rel="noopener nofollow" data-cta="whatsapp_about_{n.split()[0].lower()}" data-ref="about">{ICON["wa"]}{E(U["wa_short"])}</a></li>' for n, t, d in A['people'])
    ld = graph(business(L), crumbs(L, [(U['crumb_home'], ''), (U['nav_about'], path)]))
    main = f'''<section class="phead"><div class="wrap">{crumb_html(L, [(U['nav_about'], path)])}<h1>{E(A['h1'])}</h1><p class="lede-l">{E(A['lead'])}</p>{btns(L, U['wa_text_default'], 'top', path)}</div></section>
<div class="wrap prose">{''.join(f'<p>{E(p)}</p>' for p in A['p'])}
<figure class="svc-fig">{img('gearbox-on-bench', 'Gearbox unit on a stand at Speed Master M Enterprise', '(max-width:700px) 92vw, 460px', 720, 1280)}<figcaption>{E(U['photo_note'])}</figcaption></figure>
<section class="blk"><h2>{E(A['photos_title'])}</h2>{''.join(f'<p>{E(p)}</p>' for p in A['photos_p'])}</section>
<section class="blk"><h2>{E(A['people_title'])}</h2><ul class="people">{ppl}</ul></section>
<section class="blk"><h2>{E(A['visit_title'])}</h2><p>{E(A['visit_p'])}</p><p>{ICON['pin']} {E(F['address'])}</p><p>{ICON['clock']} {E(U['hours'])}</p></section>
<section class="blk"><h2>{E(A['how_title'])}</h2><p>{E(A['how_p'])}</p>{btns(L, U['wa_text_default'], 'band', path)}</section></div>{end_band(L, path, U['wa_text_default'])}'''
    return page(L, path, A['title'], A['desc'], ld, main)

def faqp(L):
    C = L[2]; U = C.UI; A = C.FAQ; path = 'faq/'
    allq = [qa for g in A['groups'] for qa in g[1]]
    groups = ''.join(f'<section class="blk"><h2>{E(g)}</h2>{faq_html(q)}</section>' for g, q in A['groups'])
    ld = graph(business(L), crumbs(L, [(U['crumb_home'], ''), (U['nav_faq'], path)]), faq_ld(allq))
    main = f'''<section class="phead"><div class="wrap">{crumb_html(L, [(U['nav_faq'], path)])}<h1>{E(A['h1'])}</h1><p class="lede-l">{E(A['lead'])}</p>{btns(L, U['wa_text_default'], 'top', path)}</div></section>
<div class="wrap prose">{groups}<section class="blk sendbox"><h2>{E(U['send_title'])}</h2><ul class="send">{''.join(f'<li>{E(x)}</li>' for x in C.SERVICES[0]['send'])}</ul>{btns(L, U['wa_text_default'], 'send', path, False)}</section></div>{end_band(L, path, U['wa_text_default'])}'''
    return page(L, path, A['title'], A['desc'], ld, main)

def contact(L):
    C = L[2]; U = C.UI; A = C.CONTACT; path = 'contact/'
    ld = graph(business(L), crumbs(L, [(U['crumb_home'], ''), (U['nav_contact'], path)]))
    main = f'''<section class="phead"><div class="wrap">{crumb_html(L, [(U['nav_contact'], path)])}<h1>{E(A['h1'])}</h1><p class="lede-l">{E(A['lead'])}</p></div></section>
<div class="wrap prose"><div class="cards">
<div class="ccard"><h2>Poh</h2><p><a href="tel:{F['tel1']}" data-cta="call_contact_poh" data-ref="contact">{F['disp1']}</a></p><div class="btns"><a class="btn wa" href="{wa(U['wa_text_default'])}" target="_blank" rel="noopener nofollow" data-cta="whatsapp_contact_poh" data-ref="contact">{ICON['wa']}{E(U['wa_poh'])}</a><a class="btn ghost" href="tel:{F['tel1']}" data-cta="call_contact_poh_btn" data-ref="contact-call">{ICON['tel']}{E(U['call_poh'])}</a></div></div>
<div class="ccard"><h2>Ck Tey</h2><p><a href="tel:{F['tel2']}" data-cta="call_contact_tey" data-ref="contact">{F['disp2']}</a></p><div class="btns"><a class="btn wa" href="{wa(U['wa_text_default'], F['wa2'])}" target="_blank" rel="noopener nofollow" data-cta="whatsapp_contact_tey" data-ref="contact">{ICON['wa']}{E(U['wa_tey'])}</a><a class="btn ghost" href="tel:{F['tel2']}" data-cta="call_contact_tey_btn" data-ref="contact-call">{ICON['tel']}{E(U['call_tey'])}</a></div></div></div>
<section class="blk"><h2>{E(A['map_title'])}</h2><p>{ICON['pin']} {E(F['address'])}</p><p>{ICON['clock']} {E(U['hours'])}</p><p>{E(A['map_p'])}</p>
<div class="btns"><a class="btn ghost" href="{F['waze']}" target="_blank" rel="noopener" data-cta="map_contact_waze" data-ref="contact">{E(U['waze'])}</a><a class="btn ghost" href="{F['gmaps']}" target="_blank" rel="noopener" data-cta="map_contact_gmaps" data-ref="contact">{E(U['gmaps'])}</a></div>
<figure class="svc-fig">{img('shopfront-cvt-gearbox-signboard', 'Speed Master M Enterprise shopfront in Bandar Sungai Emas, Banting', '(max-width:700px) 92vw, 460px', 958, 1280)}<figcaption>{E(U['photo_note'])}</figcaption></figure></section></div>'''
    return page(L, path, A['title'], A['desc'], ld, main)

def privacy(L):
    C = L[2]; path = 'privacy/'
    facts = dict(name=F['name'], address=F['address'], wa_link=wa(C.UI['wa_text_default']), wa_display=F['disp1'] + ' (Poh)',
                 tel_link='tel:' + F['tel1'], tel_display=F['disp1'], updated='11 Dec 2026', maps=True, facebook=True)
    try: body = PV.render_main(L[0], 'my', facts)
    except Exception: body = PV.render_main(L[0], 'my', {k: v for k, v in facts.items() if k not in ('maps', 'facebook')})
    ld = graph(crumbs(L, [(C.UI['crumb_home'], ''), (C.UI['privacy'], path)]))
    main = f'<div class="wrap prose pv">{body}</div>'
    return page(L, path, C.PRIVACY['title'], C.PRIVACY['desc'], ld, main)

def nf():
    L = LANGS[0]; U = L[2].UI
    s = page(L, '404/', U['nf_title'] + ' | ' + F['name'], U['nf_text'], [], f'<section class="phead"><div class="wrap"><h1>{E(U["nf_title"])}</h1><p class="lede-l">{E(U["nf_text"])}</p>{btns(L, U["wa_text_default"], "top", "404/")}<p><a class="txt" href="{url(L)}">{E(U["nav_home"])}</a></p></div></section>')
    return s.replace('<link rel="canonical"', '<meta name="robots" content="noindex"><link rel="canonical"')

def write(rel, s):
    p = os.path.join(OUT, rel); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w', encoding='utf-8').write(s)

def main():
    global CSSV, JSV, CTAV
    shutil.copy(os.path.join(HERE, 'site.css'), os.path.join(OUT, 'site.css'))
    shutil.copy(os.path.join(HERE, 'site.js'), os.path.join(OUT, 'site.js'))
    cta = open('/mnt/project-files/templates/new-site-starter/p1-cta.js').read().replace("var SITE='SLUG'", f"var SITE='{SLUG}'")
    open(os.path.join(OUT, 'p1-cta.js'), 'w').write(cta)
    CSSV, JSV, CTAV = h8(os.path.join(OUT, 'site.css')), h8(os.path.join(OUT, 'site.js')), h8(os.path.join(OUT, 'p1-cta.js'))
    for L in LANGS:
        pre = L[1]
        write(pre + 'index.html', home(L))
        for s in L[2].SERVICES: write(pre + s['slug'] + '/index.html', service(L, s))
        write(pre + 'areas/index.html', areas(L)); write(pre + 'about/index.html', about(L)); write(pre + 'faq/index.html', faqp(L))
        write(pre + 'contact/index.html', contact(L)); write(pre + 'privacy/index.html', privacy(L))
    write('404.html', nf())
    # sitemap.xml with hreflang alternates
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for path in PAGES:
        for L in LANGS:
            sm.append(f'<url><loc>{abs_(L, path)}</loc><lastmod>2026-12-11</lastmod>' + ''.join(f'<xhtml:link rel="alternate" hreflang="{HREFLANG[x[0]]}" href="{abs_(x, path)}"/>' for x in LANGS) + f'<xhtml:link rel="alternate" hreflang="x-default" href="{abs_(LANGS[0], path)}"/></url>')
    sm.append('</urlset>'); write('sitemap.xml', '\n'.join(sm) + '\n')
    C = content_en
    llms = [f'# {F["name"]}', '', f'> {C.BIZ_DESC}', '', f'- Address: {F["address"]}, Malaysia', f'- Phone and WhatsApp: Poh {F["disp1"]}, Ck Tey {F["disp2"]}',
            f'- Hours: {C.UI["hours"]}', f'- Google Maps: {F["gmaps"]}', f'- Facebook: {F["fb"]}', '', '## Pages',
            f'- [Home]({abs_(LANGS[0])})'] + [f'- [{s["name"]}]({abs_(LANGS[0], s["slug"] + "/")}): {s["card"]}' for s in C.SERVICES] + [
            f'- [Areas we serve]({abs_(LANGS[0], "areas/")})', f'- [About]({abs_(LANGS[0], "about/")})', f'- [FAQ]({abs_(LANGS[0], "faq/")})',
            f'- [Contact]({abs_(LANGS[0], "contact/")})', f'- [Privacy]({abs_(LANGS[0], "privacy/")})', '',
            f'Bahasa Malaysia: {abs_(LANGS[1])} | 中文: {abs_(LANGS[2])}', '']
    write('llms.txt', '\n'.join(llms))
    print('built', sum(len(fs) for _, _, fs in os.walk(OUT)), 'files')

if __name__ == '__main__': main()
