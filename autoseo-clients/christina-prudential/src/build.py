#!/usr/bin/env python3
"""Christina Ang (Prudential agent, Malaysia) AutoSEO preview build, 30 Nov 2026.

Template-first: one head, header, footer, disclaimer, CTA and schema helper render every page in every language.
Content: strings_en.py (written once) + strings_ms.py / strings_zh.py (cheap translation of the English, same keys).
Facts: facts.json only. Go-live: site.json via autoseo-template/golive (one switch).
Run: python3 build.py   -> ../dist/
"""
import hashlib, html, importlib, json, os, re, shutil, sys
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
TPL = '/mnt/project-files/autoseo-template'
sys.path[:0] = [HERE, TPL, TPL + '/golive', TPL + '/privacy']
import autoseo_i18n as I18N  # noqa: E402
import golive  # noqa: E402
import privacy_page as PV  # noqa: E402

DIST = os.path.join(HERE, '..', 'dist')
FACTS = json.load(open(os.path.join(HERE, 'facts.json')))
CFG = golive.load(os.path.join(HERE, 'site.json'))
P, BASE = golive.build_base(os.path.join(HERE, 'site.json'))   # '/preview/christina-prudential', 'https://autoseo.my/preview/christina-prudential'
LANGS = I18N.build_langs(True)   # Malaysian site: EN + BM + 中文 (Rule 6)
TODAY = date.today().isoformat()
FB = FACTS['facebook']
E = html.escape

S = {L['code']: importlib.import_module('strings_' + L['code']) for L in LANGS}


def _wa_copy(o, skip=False):
    """WhatsApp is the primary contact now (Edwin 11:35pm): body copy that said 'Facebook message' now says WhatsApp. FB link labels (fb_*) keep Facebook."""
    if isinstance(o, str):
        return o if skip else o.replace('Facebook', 'WhatsApp')
    if isinstance(o, list):
        return [_wa_copy(x, skip) for x in o]
    if isinstance(o, dict):
        return {k: _wa_copy(v, skip or str(k).startswith('fb_')) for k, v in o.items()}
    return o


for _m in S.values():
    for _n in ('HOME', 'ABOUT', 'CONTACT', 'SERVICES', 'AREAS', 'AREAS_HUB', 'PROCESS', 'GROUPS', 'NOT_FOUND', 'SCHEMA', 'UI'):
        setattr(_m, _n, _wa_copy(getattr(_m, _n)))
SVC = {c: {s['slug']: s for s in m.SERVICES} for c, m in S.items()}
ORDER = FACTS['services']
ICON = {'medical-card': 'med', 'life-insurance': 'life', 'critical-illness': 'ci', 'personal-accident': 'pa',
        'savings-plan': 'save', 'car-insurance': 'car', 'home-insurance': 'home', 'education-fund': 'edu'}

AREA_ORDER = [a['slug'] for a in S['en'].AREAS]
AREA = {c: {a['slug']: a for a in m.AREAS} for c, m in S.items()}
PAGES = [''] + [s + '/' for s in ORDER] + ['areas/'] + ['areas/' + a + '/' for a in AREA_ORDER] + ['about/', 'contact/', I18N.PRIVACY_PATH]


def u(p=''):
    return P + '/' + p


def absu(p=''):
    return CFG.canon(p)


def vhash(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()[:8]


V = {}

SPRITE = '''<svg class="sprite" aria-hidden="true" focusable="false"><defs>
<symbol id="i-med" viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="3"/><path d="M12 9v6M9 12h6"/></symbol>
<symbol id="i-life" viewBox="0 0 24 24"><path d="M12 21v-9M12 12c0-4.4 3-7.5 7.5-7.5 0 4.4-3.1 7.5-7.5 7.5zM12 15c0-3.3-2.2-5.5-5.5-5.5 0 3.3 2.2 5.5 5.5 5.5z"/></symbol>
<symbol id="i-ci" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M5.5 12.5h3l1.8-3.5 3 7 1.8-3.5h3.4"/></symbol>
<symbol id="i-pa" viewBox="0 0 24 24"><path d="M8.6 3.4l12 12a3 3 0 0 1-4.2 4.2l-12-12a3 3 0 0 1 4.2-4.2z"/><path d="M10.5 12h.01M12 10.5h.01M12 13.5h.01M13.5 12h.01"/></symbol>
<symbol id="i-save" viewBox="0 0 24 24"><ellipse cx="12" cy="6.5" rx="7" ry="2.8"/><path d="M5 6.5v5c0 1.6 3.1 2.8 7 2.8s7-1.2 7-2.8v-5M5 11.5v5c0 1.6 3.1 2.8 7 2.8s7-1.2 7-2.8v-5"/></symbol>
<symbol id="i-car" viewBox="0 0 24 24"><path d="M4 15.5V13l1.8-4.4a2 2 0 0 1 1.9-1.3h8.6a2 2 0 0 1 1.9 1.3L20 13v2.5M4 13h16M4 15.5h16"/><circle cx="7.5" cy="17" r="1.8"/><circle cx="16.5" cy="17" r="1.8"/></symbol>
<symbol id="i-home" viewBox="0 0 24 24"><path d="M3.5 11L12 4.5l8.5 6.5M6 9.5V19.5h12V9.5M10 19.5v-5h4v5"/></symbol>
<symbol id="i-edu" viewBox="0 0 24 24"><path d="M2.5 9L12 4.5 21.5 9 12 13.5z"/><path d="M6.5 11v4.5c0 1.6 2.5 3 5.5 3s5.5-1.4 5.5-3V11M21.5 9v5"/></symbol>
<symbol id="i-msg" viewBox="0 0 24 24"><path d="M5 4.5h14a1.5 1.5 0 0 1 1.5 1.5v9.5A1.5 1.5 0 0 1 19 17H9.5L4.5 20.5V6A1.5 1.5 0 0 1 5 4.5z"/><path d="M8.5 9.5h7M8.5 12.5h4.5"/></symbol>
<symbol id="i-wa" viewBox="0 0 24 24"><path d="M4.5 19.5l1.2-3.6A8 8 0 1 1 8.6 18.6z"/><path d="M9.2 8.6c.2 2.6 2.3 4.9 5.2 5.4l1-1.2-1.7-.9-.8.8c-.9-.4-1.8-1.3-2.2-2.2l.8-.8-.9-1.7z"/></symbol>
<symbol id="i-call" viewBox="0 0 24 24"><path d="M6.5 3.5h3l1.5 4-2 1.3a10.5 10.5 0 0 0 6.2 6.2l1.3-2 4 1.5v3a2 2 0 0 1-2.2 2A16.5 16.5 0 0 1 4.5 5.7a2 2 0 0 1 2-2.2z"/></symbol>
<symbol id="i-chev" viewBox="0 0 24 24"><path d="M9.5 6l6 6-6 6"/></symbol>
<symbol id="i-plus" viewBox="0 0 24 24"><path d="M12 5v14M5 12h14"/></symbol>
<symbol id="i-info" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 11v5.5M12 7.8h.01"/></symbol>
<symbol id="i-menu" viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16"/></symbol>
</defs></svg>'''


def ico(name, cls='ico'):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{name}"/></svg>'


WA_NUM = FACTS['whatsapp']          # 60167780781 (Edwin 30 Nov 2026 11:35pm, also on her own poster)
TEL = FACTS['phone']                 # +60167780781
CTX = {'msg': ''}                    # per-page WhatsApp prefill, set in main() before each page renders


def wa_href(text):
    from urllib.parse import quote
    return f'https://wa.me/{WA_NUM}?text=' + quote(text)


def wa_btn(L, ref, cls='btn btn-main', short=False, extra=''):
    ui = S[L['code']].UI
    label = ui['wa_cta_short'] if short else ui['wa_cta']
    return (f'<a class="{cls} btn-wa" href="{E(wa_href(CTX["msg"]))}" target="_blank" rel="noopener" data-cta="whatsapp" data-ref="{ref}" '
            f'aria-label="{E(ui["wa_aria"])}"{extra}>{ico("wa")}<span>{E(label)}</span></a>')


def call_btn(L, ref, cls='btn btn-ghost'):
    ui = S[L['code']].UI
    return f'<a class="{cls}" href="tel:{TEL}" data-cta="call" data-ref="{ref}" aria-label="{E(ui["call_aria"])}">{ico("call")}<span>{E(ui["call_cta"])}</span></a>'


def fb_link(L, ref):
    ui = S[L['code']].UI
    return f'<a class="fb-link" href="{FB}" target="_blank" rel="noopener" data-cta="facebook_message" data-ref="{ref}">{E(ui["fb_secondary"])}</a>'


def wa_msg(L, p):
    w = S[L['code']].WA
    if p.startswith('areas/') and p != 'areas/':
        return w['area'].format(area=AREA[L['code']][p.split('/')[1]]['name'])
    slug = p.rstrip('/')
    if slug in ORDER:
        n = SVC[L['code']][slug]['name']
        return w['service'].format(name=n if L['code'] == 'zh' else n[0].lower() + n[1:])
    return w['generic']


def svc_url(L, slug):
    return u(I18N.page_path(L, slug + '/'))


def business_node(L):
    m = S[L['code']]
    node = {
        '@type': 'InsuranceAgency', '@id': golive.jsonld_id(CFG), 'name': FACTS['person'],
        'description': m.SCHEMA['desc'], 'url': absu(I18N.page_path(L, '')), 'sameAs': [FB],
        'areaServed': {'@type': 'City', 'name': 'Johor Bahru'},
        'telephone': TEL,
        'image': absu('img/christina-ang-900w.webp'),
        'alternateName': FACTS['person'] + ' ' + FACTS['chinese_name'],
        'employee': {'@type': 'Person', 'name': FACTS['person'], 'alternateName': FACTS['chinese_name'], 'jobTitle': m.SCHEMA['job'],
                     'image': absu('img/christina-ang-900w.webp'), 'sameAs': [FB], 'telephone': TEL,
                     'worksFor': {'@type': 'Organization', 'name': 'Prudential Assurance Malaysia Berhad'}, 'homeLocation': {'@type': 'City', 'name': 'Johor Bahru'}},
        'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': m.SCHEMA['catalog'],
                            'itemListElement': [{'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': SVC[L['code']][s]['name'],
                                                 'url': absu(I18N.page_path(L, s + '/'))}} for s in ORDER]},
    }
    return node   # no address (no public office, Edwin 11:35pm); email, geo, aggregateRating omitted (unknown / never invented)


def faq_node(items):
    return {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': f['q'], 'acceptedAnswer': {'@type': 'Answer', 'text': f['a']}} for f in items]}


def crumbs_node(L, trail):
    return {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': absu(p)} for i, (n, p) in enumerate(trail)]}


def ld(graph):
    return '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False).replace('</', '<\\/') + '</script>'


def head(L, path, title, desc, graph):
    tags = golive.head_tags(CFG, path, L['code'])
    return f'''<!doctype html>
<html lang="{L['hreflang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#F5EFE8">
{tags}
<meta property="og:type" content="website">
<meta property="og:site_name" content="{E(FACTS['person'])}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
{I18N.og_locale_tags(L)}
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{E(title)}">
<meta name="twitter:description" content="{E(desc)}">
<link rel="icon" href="{u('img/favicon.svg')}?v={V['fav']}" type="image/svg+xml">
<link rel="apple-touch-icon" href="{u('img/apple-touch-icon.png')}?v={V['touch']}">
<link rel="preload" href="{u('fonts/source-serif-600.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{u('site.css')}?v={V['css']}">
{ld(graph)}
</head>
<body>
<a class="skip" href="#main">{E(S[L['code']].UI['skip'])}</a>
{SPRITE}'''


def header(L, path):
    ui = S[L['code']].UI
    sw = I18N.switcher(u, path, L, ui['lang_aria'])
    covers = u(I18N.page_path(L, '')) + '#covers'
    drop = ''.join(f'<a href="{svc_url(L, s)}">{ico(ICON[s])}{E(SVC[L["code"]][s]["name"])}</a>' for s in ORDER)
    return f'''<header class="hd" data-ref="header"><div class="wrap">
<a class="brand" href="{u(I18N.page_path(L, ''))}"><b>{E(FACTS['person'])}</b><span>{E(ui['brand_sub'])}</span></a>
<nav class="nav" aria-label="{E(ui['menu'])}"><a href="{covers}">{E(ui['nav_covers'])}</a><a href="{u(I18N.page_path(L, 'areas/'))}">{E(ui['nav_areas'])}</a><a href="{u(I18N.page_path(L, 'about/'))}">{E(ui['nav_about'])}</a><a href="{u(I18N.page_path(L, 'contact/'))}">{E(ui['nav_contact'])}</a></nav>
{sw}
<details class="menu"><summary aria-label="{E(ui['menu'])}">{ico('menu')}</summary><div class="drop">{drop}<span class="sep"></span><a href="{u(I18N.page_path(L, 'areas/'))}">{E(ui['nav_areas'])}</a><a href="{u(I18N.page_path(L, 'about/'))}">{E(ui['nav_about'])}</a><a href="{u(I18N.page_path(L, 'contact/'))}">{E(ui['nav_contact'])}</a></div></details>
</div></header>'''


def footer(L, float_cta=True):
    m = S[L['code']]
    ui = m.UI
    covers = ''.join(f'<li><a href="{svc_url(L, s)}">{E(SVC[L["code"]][s]["name"])}</a></li>' for s in ORDER)
    fl = (f'<div class="mbar" data-ref="sticky">{wa_btn(L, "sticky-bar", "btn btn-main", short=True)}{call_btn(L, "sticky-bar", "btn btn-call")}</div>') if float_cta else ''
    return f'''<footer class="ft" data-ref="footer"><div class="wrap">
<div class="cols">
<div class="fbrand"><b>{E(FACTS['person'])}</b><p>{E(ui['brand_sub'])}</p>{wa_btn(L, 'footer', 'btn btn-honey', short=True)}<p class="fcontact"><a href="tel:{TEL}" data-cta="call" data-ref="footer">{E(ui['call_cta'])} +60 16-778 0781</a></p><p>{fb_link(L, 'footer')}</p></div>
<div><h2>{E(ui['footer_covers'])}</h2><ul>{covers}</ul></div>
<div><h2>{E(ui['footer_site'])}</h2><ul><li><a href="{u(I18N.page_path(L, ''))}">{E(ui['home'])}</a></li><li><a href="{u(I18N.page_path(L, 'areas/'))}">{E(ui['nav_areas'])}</a></li><li><a href="{u(I18N.page_path(L, 'about/'))}">{E(ui['nav_about'])}</a></li><li><a href="{u(I18N.page_path(L, 'contact/'))}">{E(ui['nav_contact'])}</a></li><li>{I18N.privacy_link(u, L)}</li></ul></div>
</div>
<div class="legal"><p>{E(m.DISCLAIMER)}</p><p>{E(m.DISCLAIMER_EXTRA)}</p><p class="credit"><a href="https://autoseo.my/">{E(ui['footer_credit'])}</a></p></div>
</div></footer>
{fl}
<script src="{u('site.js')}?v={V['js']}" defer></script>
<script src="{u('p1-cta.js')}?v={V['cta']}" defer></script>
</body>
</html>
'''


def chips(L):
    lis = ''.join(f'<li><a href="{svc_url(L, s)}"><span class="dot">{ico(ICON[s])}</span>{E(SVC[L["code"]][s]["name"])}</a></li>' for s in ORDER)
    return f'<ul class="chips" aria-label="{E(S[L["code"]].UI["chips_aria"])}">{lis}</ul>'


def steps(L):
    return '<ol class="steps">' + ''.join(f'<li><h3>{E(x["h"])}</h3><p>{E(x["p"])}</p></li>' for x in S[L['code']].PROCESS) + '</ol>'


def faq_html(items):
    return '<div class="faq">' + ''.join(f'<details><summary>{E(f["q"])}{ico("plus")}</summary><p>{E(f["a"])}</p></details>' for f in items) + '</div>'


def note(texts):
    return f'<div class="note" role="note">{ico("info")}<div>' + ''.join(f'<p>{E(t)}</p>' for t in texts) + '</div></div>'


def portrait(L, cls, size='118px', eager=True):
    alt = S[L['code']].HOME['portrait_alt']
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<figure class="{cls}"><img src="{u("img/christina-ang-900w.webp")}" srcset="{u("img/christina-ang-480w.webp")} 480w, {u("img/christina-ang-900w.webp")} 783w" '
            f'sizes="{size}" width="783" height="1080" alt="{E(alt)}" {load} decoding="async"></figure>')


def armchair(L, cls='chair-photo'):
    """Armchair photo (Edwin 11:35pm): About + contact. Square, shown whole at every width; object-position on her face."""
    alt = S[L['code']].HOME['portrait_alt']
    return (f'<figure class="{cls}"><img src="{u("img/christina-armchair-900w.webp")}" srcset="{u("img/christina-armchair-480w.webp")} 480w, {u("img/christina-armchair-900w.webp")} 900w" '
            f'sizes="(min-width: 760px) 340px, 86vw" width="900" height="900" alt="{E(alt)}" loading="lazy" decoding="async"></figure>')


def quote_form(L, ref, preset=None):
    """Lead form (Edwin 11:35pm): name, phone, need, preferred language -> opens WhatsApp with the message. Nothing stored here."""
    c = L['code']; q = S[c].QUOTE
    opts = ''.join(f'<option value="{E(SVC[c][s]["name"])}"{" selected" if s == preset else ""}>{E(SVC[c][s]["name"])}</option>' for s in ORDER)
    langs = ''.join(f'<option{" selected" if i == [x["code"] for x in LANGS].index(c) else ""}>{E(x)}</option>' for i, x in enumerate(q['langs']))
    msg = json.dumps({k: q[k] for k in ('msg_hi', 'msg_name', 'msg_phone', 'msg_need', 'msg_lang', 'done', 'need_name')}, ensure_ascii=False)
    return f'''<form class="quote" data-quote data-cta="form_submit" data-ref="{ref}" data-wa="{WA_NUM}" data-msg='{E(msg)}' novalidate>
<h3>{E(q['h2'])}</h3><p>{E(q['p'])}</p>
<div class="row"><label>{E(q['l_name'])}<input name="name" autocomplete="name" required></label><label>{E(q['l_phone'])}<input name="phone" type="tel" inputmode="tel" autocomplete="tel"></label></div>
<div class="row"><label>{E(q['l_need'])}<select name="need">{opts}</select></label><label>{E(q['l_lang'])}<select name="lang">{langs}</select></label></div>
<p class="safety">{E(q['safety'])}</p>
<button class="btn btn-main btn-wa" type="submit">{ico('wa')}<span>{E(q['btn'])}</span></button>
<p class="status" role="status" aria-live="polite"></p>
</form>'''


def chips_strip(L):
    return '<nav class="chips-strip" aria-label="' + E(S[L['code']].UI['chips_aria']) + '">' + ''.join(
        f'<a href="{svc_url(L, s)}">{ico(ICON[s])}{E(SVC[L["code"]][s]["name"])}</a>' for s in ORDER) + '</nav>'


def area_links(L):
    return '<ul class="related">' + ''.join(f'<li><a href="{u(I18N.page_path(L, "areas/" + a + "/"))}">{ico("home")}{E(AREA[L["code"]][a]["name"])}</a></li>' for a in AREA_ORDER) + '</ul>'


ORBIT = '''<svg class="orbit" viewBox="0 0 360 360" aria-hidden="true"><circle class="o3" cx="180" cy="180" r="120"/><g><circle class="o1" cx="180" cy="180" r="160"/><circle cx="340" cy="180" r="6" fill="#E9A94B"/></g><circle class="o2" cx="180" cy="180" r="140"/></svg>'''


def page_home(L):
    c = L['code']; m = S[c]; h = m.HOME
    rows = lambda items: '<ul class="rows">' + ''.join(
        f'<li><a href="{svc_url(L, s)}"><span class="dot">{ico(ICON[s])}</span><span class="t"><b>{E(SVC[c][s]["name"])}</b><span>{E(SVC[c][s]["short"])}</span></span>{ico("chev", "ico chev")}</a></li>' for s in items) + '</ul>'
    groups = ''.join(f'<div class="group"><h3>{E(g["h"])}</h3><p>{E(g["p"])}</p>{rows(g["items"])}</div>' for g in m.GROUPS)
    graph = [business_node(L), {'@type': 'WebSite', '@id': absu('') + '#site', 'name': FACTS['person'], 'url': absu(I18N.page_path(L, '')), 'inLanguage': L['hreflang']}, faq_node(h['faq'])]
    body = f'''{header(L, '')}
<main id="main">
<section class="hero"><div class="wrap">{ORBIT}<div class="hero-grid">
<div><div class="profile">{portrait(L, 'portrait')}<div><b>{E(h['profile_name'])}</b><span>{E(h['profile_role'])}</span></div></div>
<h1>{E(h['h1'])}</h1><p class="lead">{E(h['lead'])}</p><div class="ctas">{wa_btn(L, 'hero', extra=' data-hero-cta')}<a class="btn btn-ghost" href="#quote" data-ref="hero-quote">{E(m.UI['quote_cta'])}</a></div><p class="alt-contact">{call_btn(L, 'hero', 'call-link')} · {fb_link(L, 'hero')}</p>{chips_strip(L)}</div>
<figure class="hero-photo"><img src="{u('img/christina-ang-1920w.webp')}" width="783" height="1080" alt="{E(h['portrait_alt'])}" loading="lazy" decoding="async"></figure>
</div></div></section>
<section class="band band-white" id="covers"><div class="wrap"><div class="sec-head"><h2>{E(h['groups_h2'])}</h2><p>{E(h['groups_p'])}</p></div><div class="groups">{groups}</div>
<div class="why"><h3>{E(h['why_h2'])}</h3><ul>{''.join(f'<li>{ico("chev")}<span>{E(x)}</span></li>' for x in h['why'])}</ul><p>{E(h['groups_cta'])}</p>{wa_btn(L, 'after-covers', short=True)}</div><div id="quote" style="margin-top:18px">{quote_form(L, 'home-quote')}</div></div></section>
<section class="band band-dark" id="how"><div class="wrap"><div class="sec-head"><h2>{E(m.UI['process_title'])}</h2><p>{E(h['process_p'])}</p></div>{steps(L)}</div></section>
<section class="band band-white" id="faq"><div class="wrap"><div class="sec-head"><h2>{E(m.UI['faq_title'])}</h2></div>{faq_html(h['faq'])}<p class="after-faq">{wa_btn(L, 'after-faq')}</p>
<div class="trust" style="margin-top:34px"><h2>{E(h['about_h2'])}</h2><div><p>{E(m.DISCLAIMER)}</p><p style="margin-top:.7em">{E(m.DISCLAIMER_EXTRA)}</p></div></div></div></section>
<section class="band band-white" id="areas" style="padding-top:0"><div class="wrap"><div class="sec-head"><h2>{E(h['areas_h2'])}</h2><p>{E(h['areas_p'])}</p></div>{area_links(L)}</div></section>
<section class="band cta-band"><div class="wrap"><div class="inner"><h2>{E(h['cta_h2'])}</h2><p>{E(h['cta_p'])}</p><div>{wa_btn(L, 'cta-band')}</div></div></div></section>
</main>
{footer(L)}'''
    return head(L, '', h['title'], h['desc'], graph) + body


def page_service(L, slug):
    c = L['code']; m = S[c]; s = SVC[c][slug]; ui = m.UI
    path = slug + '/'
    secs = ''
    for i, sec in enumerate(s['sections']):
        secs += f'<h2>{E(sec["h2"])}</h2>' + ''.join(f'<p>{E(p)}</p>' for p in sec['paras'])
        if sec.get('bullets'):
            secs += '<ul>' + ''.join(f'<li>{E(b)}</li>' for b in sec['bullets']) + '</ul>'
        if i == 0:
            secs += note([s['note'], m.PRODUCT_NOTE])
        if i == 2:
            secs += f'<div class="side-cta"><p>{E(m.HOME["cta_h2"])}</p>{wa_btn(L, "service-mid")}</div>'
        elif i != 0:
            secs += f'<p class="after-sec">{wa_btn(L, f"after-section-{i + 1}", "btn btn-ghost", short=True)}</p>'
    related = '<ul class="related">' + ''.join(f'<li><a href="{svc_url(L, o)}">{ico(ICON[o])}{E(SVC[c][o]["name"])}</a></li>' for o in ORDER if o != slug) + '</ul>'
    trail = [(ui['home'], I18N.page_path(L, '')), (s['name'], I18N.page_path(L, path))]
    graph = [business_node(L),
             {'@type': 'Service', '@id': absu(I18N.page_path(L, path)) + '#service', 'name': s['name'], 'serviceType': s['name'],
              'description': s['desc'], 'url': absu(I18N.page_path(L, path)), 'provider': {'@id': golive.jsonld_id(CFG)},
              'areaServed': {'@type': 'City', 'name': 'Johor Bahru'}},
             crumbs_node(L, trail), faq_node(s['faq'])]
    body = f'''{header(L, path)}
<main id="main">
<section class="page-hero"><div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="{u(I18N.page_path(L, ''))}">{E(ui['home'])}</a> / <span>{E(s['name'])}</span></nav>
<span class="tag">{ico(ICON[slug])}</span>
<h1>{E(s['h1'])}</h1><p class="lead">{E(s['lead'])}</p><div class="ctas" style="display:flex;flex-wrap:wrap;gap:10px">{wa_btn(L, 'hero', extra=' data-hero-cta')}<a class="btn btn-ghost" href="#quote" data-ref="hero-quote">{E(ui['quote_cta'])}</a></div><p class="alt-contact">{call_btn(L, 'hero', 'call-link')} · {fb_link(L, 'hero')}</p>
</div></section>
<div class="page"><div class="wrap page-grid">
<article class="prose">{secs}
<h2>{E(ui['faq_title'])}</h2>{faq_html(s['faq'])}<p class="after-faq">{wa_btn(L, 'after-faq')}</p>
<h2>{E(ui['process_title'])}</h2>{steps(L)}
<div id="quote" class="end-cta">{quote_form(L, 'service-quote', slug)}</div><div class="side-cta end-cta"><p>{E(m.HOME['end_h2'])}</p>{wa_btn(L, 'service-end')}</div>
</article>
<aside><div class="side-cta"><p>{E(m.HOME['cta_p'])}</p>{wa_btn(L, 'service-aside')}</div><h2 style="font-size:1.15rem">{E(ui['related'])}</h2>{related}</aside>
</div></div>
</main>
{footer(L)}'''
    return head(L, path, s['title'], s['desc'], graph) + body


def page_about(L):
    c = L['code']; m = S[c]; a = m.ABOUT; ui = m.UI
    path = 'about/'
    rows = '<ul class="rows">' + ''.join(
        f'<li><a href="{svc_url(L, s)}"><span class="dot">{ico(ICON[s])}</span><span class="t"><b>{E(SVC[c][s]["name"])}</b><span>{E(SVC[c][s]["short"])}</span></span>{ico("chev", "ico chev")}</a></li>' for s in ORDER) + '</ul>'
    graph = [business_node(L), {'@type': 'AboutPage', 'url': absu(I18N.page_path(L, path)), 'name': a['title'],
             'about': {'@type': 'Person', 'name': FACTS['person'], 'description': m.SCHEMA['desc'], 'sameAs': [FB]}},
             crumbs_node(L, [(ui['home'], I18N.page_path(L, '')), (ui['nav_about'], I18N.page_path(L, path))])]
    body = f'''{header(L, path)}
<main id="main">
<section class="page-hero"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="{u(I18N.page_path(L, ''))}">{E(ui['home'])}</a> / <span>{E(ui['nav_about'])}</span></nav>
<h1>{E(a['h1'])}</h1><p class="lead">{E(a['lead'])}</p>{wa_btn(L, 'hero', extra=' data-hero-cta')}</div></section>
<div class="page"><div class="wrap page-grid"><article class="prose">
{armchair(L)}
{''.join(f'<p>{E(p)}</p>' for p in a['paras'])}
<h2>{E(a['role_h2'])}</h2><ul>{''.join(f'<li>{E(x)}</li>' for x in a['role'])}</ul>
{note([m.DISCLAIMER])}
<h2>{E(ui['process_title'])}</h2>{steps(L)}
<div class="side-cta end-cta"><p>{E(m.HOME['cta_h2'])}</p>{wa_btn(L, 'about-end')}</div>
</article><aside><h2 style="font-size:1.15rem">{E(a['covers_h2'])}</h2>{rows}</aside></div></div>
</main>
{footer(L)}'''
    return head(L, path, a['title'], a['desc'], graph) + body


def page_contact(L):
    c = L['code']; m = S[c]; k = m.CONTACT; ui = m.UI
    path = 'contact/'
    graph = [business_node(L), {'@type': 'ContactPage', 'url': absu(I18N.page_path(L, path)), 'name': k['title']},
             crumbs_node(L, [(ui['home'], I18N.page_path(L, '')), (ui['nav_contact'], I18N.page_path(L, path))])]
    body = f'''{header(L, path)}
<main id="main">
<section class="page-hero"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="{u(I18N.page_path(L, ''))}">{E(ui['home'])}</a> / <span>{E(ui['nav_contact'])}</span></nav>
<h1>{E(k['h1'])}</h1><p class="lead">{E(k['lead'])}</p><div class="ctas">{wa_btn(L, 'hero', extra=' data-hero-cta')}{call_btn(L, 'hero')}</div><p class="alt-contact">{fb_link(L, 'hero')}</p></div></section>
<div class="page"><div class="wrap page-grid"><article class="prose">
{armchair(L)}
<div id="quote">{quote_form(L, 'contact-quote')}</div>
<h2>{E(k['include_h2'])}</h2><ul>{''.join(f'<li>{E(x)}</li>' for x in k['include'])}</ul>
{note([k['privacy_p']])}
<h2>{E(k['next_h2'])}</h2>{steps(L)}
{note([m.DISCLAIMER])}
<div class="side-cta end-cta"><p>{E(m.HOME['cta_p'])}</p>{wa_btn(L, 'contact-end')}</div>
</article><aside><div class="side-cta"><p>{E(m.HOME['cta_h2'])}</p>{wa_btn(L, 'contact-aside')}</div></aside></div></div>
</main>
{footer(L)}'''
    return head(L, path, k['title'], k['desc'], graph) + body


def page_areas_hub(L):
    c = L['code']; m = S[c]; a = m.AREAS_HUB; ui = m.UI
    path = 'areas/'
    rows = '<ul class="rows">' + ''.join(
        f'<li><a href="{u(I18N.page_path(L, "areas/" + x + "/"))}"><span class="dot">{ico("home")}</span><span class="t"><b>{E(AREA[c][x]["name"])}</b><span>{E(AREA[c][x]["h1"])}</span></span>{ico("chev", "ico chev")}</a></li>' for x in AREA_ORDER) + '</ul>'
    graph = [business_node(L), crumbs_node(L, [(ui['home'], I18N.page_path(L, '')), (ui['nav_areas'], I18N.page_path(L, path))])]
    body = f'''{header(L, path)}
<main id="main">
<section class="page-hero"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="{u(I18N.page_path(L, ''))}">{E(ui['home'])}</a> / <span>{E(ui['nav_areas'])}</span></nav>
<h1>{E(a['h1'])}</h1><p class="lead">{E(a['lead'])}</p><div class="ctas" style="display:flex;flex-wrap:wrap;gap:10px">{wa_btn(L, 'hero', extra=' data-hero-cta')}<a class="btn btn-ghost" href="#quote" data-ref="hero-quote">{E(ui['quote_cta'])}</a></div><p class="alt-contact">{call_btn(L, 'hero', 'call-link')} · {fb_link(L, 'hero')}</p></div></section>
<div class="page"><div class="wrap page-grid"><article class="prose">{rows}<div id="quote" class="end-cta">{quote_form(L, 'areas-quote')}</div></article>
<aside><div class="side-cta"><p>{E(m.HOME['cta_h2'])}</p>{wa_btn(L, 'areas-aside')}</div></aside></div></div>
</main>
{footer(L)}'''
    return head(L, path, a['title'], a['desc'], graph) + body


def page_area(L, slug):
    c = L['code']; m = S[c]; a = AREA[c][slug]; ui = m.UI
    path = 'areas/' + slug + '/'
    covers = '<ul class="rows">' + ''.join(
        f'<li><a href="{svc_url(L, s)}"><span class="dot">{ico(ICON[s])}</span><span class="t"><b>{E(SVC[c][s]["name"])}</b><span>{E(SVC[c][s]["short"])}</span></span>{ico("chev", "ico chev")}</a></li>' for s in ORDER) + '</ul>'
    others = '<ul class="related">' + ''.join(f'<li><a href="{u(I18N.page_path(L, "areas/" + x + "/"))}">{ico("home")}{E(AREA[c][x]["name"])}</a></li>' for x in AREA_ORDER if x != slug) + '</ul>'
    graph = [business_node(L),
             {'@type': 'Service', 'name': a['h1'], 'serviceType': 'Insurance advice', 'url': absu(I18N.page_path(L, path)),
              'provider': {'@id': golive.jsonld_id(CFG)}, 'areaServed': {'@type': 'Place', 'name': a['name'] + ', Johor Bahru'}},
             crumbs_node(L, [(ui['home'], I18N.page_path(L, '')), (ui['nav_areas'], I18N.page_path(L, 'areas/')), (a['name'], I18N.page_path(L, path))]),
             faq_node(a['faq'])]
    body = f'''{header(L, path)}
<main id="main">
<section class="page-hero"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="{u(I18N.page_path(L, ''))}">{E(ui['home'])}</a> / <a href="{u(I18N.page_path(L, 'areas/'))}">{E(ui['nav_areas'])}</a> / <span>{E(a['name'])}</span></nav>
<div class="profile">{portrait(L, 'portrait')}<div><b>{E(m.HOME['profile_name'])}</b><span>{E(m.HOME['profile_role'])}</span></div></div>
<h1>{E(a['h1'])}</h1><p class="lead">{E(a['intro'])}</p><div class="ctas" style="display:flex;flex-wrap:wrap;gap:10px">{wa_btn(L, 'hero', extra=' data-hero-cta')}<a class="btn btn-ghost" href="#quote" data-ref="hero-quote">{E(ui['quote_cta'])}</a></div><p class="alt-contact">{call_btn(L, 'hero', 'call-link')} · {fb_link(L, 'hero')}</p></div></section>
<div class="page"><div class="wrap page-grid"><article class="prose">
<ul>{''.join(f'<li>{E(x)}</li>' for x in a['why'])}</ul>
<h2>{E(m.ABOUT['covers_h2'])}</h2>{covers}<p class="after-sec">{wa_btn(L, 'area-after-covers')}</p>
{note([m.DISCLAIMER])}
<h2>{E(ui['faq_title'])}</h2>{faq_html(a['faq'])}<p class="after-faq">{wa_btn(L, 'after-faq')}</p>
<div id="quote" class="end-cta">{quote_form(L, 'area-quote')}</div>
</article><aside><div class="side-cta"><p>{E(m.HOME['cta_p'])}</p>{wa_btn(L, 'area-aside')}</div><h2 style="font-size:1.15rem">{E(ui['nav_areas'])}</h2>{others}</aside></div></div>
</main>
{footer(L)}'''
    return head(L, path, a['title'], a['desc'], graph) + body


UPDATED = {'en': '30 November 2026', 'ms': '30 November 2026', 'zh': '2026年11月30日'}


def page_privacy(L):
    c = L['code']; m = S[c]
    path = I18N.PRIVACY_PATH
    facts = {'name': FACTS['person'], 'extras': ['facebook'], 'updated': UPDATED[c], 'trade': 'insurance',
             'wa_link': 'https://wa.me/' + WA_NUM, 'wa_display': '+60 16-778 0781', 'tel_link': 'tel:' + TEL, 'tel_display': '+60 16-778 0781'}
    graph = [business_node(L)]
    body = f'''{header(L, path)}
<main id="main"><div class="page" style="margin-top:20px"><div class="wrap"><article class="prose">{PV.render_main(c, 'my', facts)}</article></div></div></main>
{footer(L)}'''
    return head(L, path, m.PRIVACY['title'], m.PRIVACY['desc'], graph) + body


def page_404():
    L = I18N.DEFAULT; m = S['en']; n = m.NOT_FOUND
    CTX['msg'] = wa_msg(L, '')
    body = f'''{header(L, '')}
<main id="main"><section class="hero"><div class="wrap"><h1>{E(n['h1'])}</h1><p class="lead">{E(n['p'])}</p>{chips(L)}<p style="margin-top:18px">{wa_btn(L, 'hero', extra=' data-hero-cta')}</p></div></section></main>
{footer(L)}'''
    return head(L, '', n['title'], n['p'], [business_node(L)]).replace(golive.head_tags(CFG, '', 'en'), '') + body


def check_keys():
    """Build fails if a language misses a key or a service field (switcher must never lead to a missing page)."""
    bad = []
    names = ['UI', 'DISCLAIMER', 'DISCLAIMER_EXTRA', 'PRODUCT_NOTE', 'PROCESS', 'GROUPS', 'HOME', 'ABOUT', 'CONTACT', 'PRIVACY', 'NOT_FOUND', 'SCHEMA', 'LLMS', 'SERVICES', 'QUOTE', 'AREAS', 'AREAS_HUB', 'WA']
    en = S['en']
    for c, mod in S.items():
        for n in names:
            if not hasattr(mod, n):
                bad.append(f'{c}: missing {n}')
        for n in ('UI', 'HOME', 'ABOUT', 'CONTACT', 'QUOTE', 'AREAS_HUB', 'WA'):
            miss = set(getattr(en, n)) - set(getattr(mod, n, {}))
            if miss:
                bad.append(f'{c}: {n} missing {sorted(miss)}')
        if [s['slug'] for s in mod.SERVICES] != ORDER:
            bad.append(f'{c}: service slugs/order differ')
        for s in mod.SERVICES:
            for k in ('name', 'short', 'title', 'desc', 'h1', 'lead', 'sections', 'faq', 'note'):
                if not s.get(k):
                    bad.append(f'{c}: {s["slug"]} missing {k}')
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
    shutil.copy(os.path.join(HERE, 'site.css'), DIST)
    shutil.copy(os.path.join(HERE, 'site.js'), DIST)
    cta = open('/mnt/project-files/templates/new-site-starter/p1-cta.js').read().replace("var SITE='SLUG'", "var SITE='christina-prudential'")
    assert "var SITE='christina-prudential'" in cta
    open(os.path.join(DIST, 'p1-cta.js'), 'w').write(cta)
    V.update(css=vhash(os.path.join(DIST, 'site.css')), js=vhash(os.path.join(DIST, 'site.js')), cta=vhash(os.path.join(DIST, 'p1-cta.js')),
             fav=vhash(os.path.join(DIST, 'img/favicon.svg')), touch=vhash(os.path.join(DIST, 'img/apple-touch-icon.png')))
    built = {}
    for L in LANGS:
        for p in PAGES:
            CTX['msg'] = wa_msg(L, p)
            if p == '':
                h = page_home(L)
            elif p == 'about/':
                h = page_about(L)
            elif p == 'contact/':
                h = page_contact(L)
            elif p == I18N.PRIVACY_PATH:
                h = page_privacy(L)
            elif p == 'areas/':
                h = page_areas_hub(L)
            elif p.startswith('areas/'):
                h = page_area(L, p.split('/')[1])
            else:
                h = page_service(L, p.rstrip('/'))
            sp = I18N.page_path(L, p)
            out = os.path.join(DIST, sp, 'index.html')
            os.makedirs(os.path.dirname(out), exist_ok=True)
            open(out, 'w').write(h)
            built[sp] = h
    open(os.path.join(DIST, '404.html'), 'w').write(page_404())
    open(os.path.join(DIST, 'sitemap.xml'), 'w').write(golive.sitemap_xml(CFG, PAGES, TODAY))
    open(os.path.join(DIST, 'robots.txt'), 'w').write(golive.robots_txt(CFG))
    llms = golive.llms_header(CFG, FACTS['person'] + ', Prudential agent in Malaysia', S['en'].LLMS['summary'])
    for L in LANGS:
        llms += f"\n## {L['name']}\n"
        for p in PAGES:
            sp = I18N.page_path(L, p)
            t = re.search(r'<title>(.*?)</title>', built[sp]).group(1)
            llms += f'- [{html.unescape(t)}]({absu(sp)})\n'
    open(os.path.join(DIST, 'llms.txt'), 'w').write(llms)
    probs = I18N.check_twins(set(built)) + I18N.check_privacy(set(built), built)
    if probs:
        raise SystemExit('GATE FAILED:\n' + '\n'.join(probs))
    print(f'built {len(built)} pages + 404 into {os.path.abspath(DIST)}')


if __name__ == '__main__':
    main()
