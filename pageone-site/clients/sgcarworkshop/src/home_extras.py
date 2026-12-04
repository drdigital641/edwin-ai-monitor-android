"""Homepage additions made on live after 22 Nov 2026, brought into the build (4 Dec 2026) so a rebuild keeps them:
- the AI introduction video in the search panel (home-pip.css / home-pip.js / assets/video/*, files owned on live; Website Manager 25 Nov),
- live search suggestions (search-suggest module 1.2.0: p1-suggest.css / p1-suggest.js, 27 Nov), fed by assets/search-index.json,
  which the build now writes from the registry (search_index()) so new workshops appear in suggestions on every regenerate,
- the shorter one-line search box (27 Nov) and the ask.js token of the Website Manager's 22 Nov ask.js (live-owned file).
The asset files themselves are live-owned: the build only links them, it never publishes them."""
import hashlib
import html as _html
import json
import re

# Files the homepage links that live only on the server (uploaded by the Website Manager / search-suggest module). check.py accepts links to them.
LIVE_OWNED = {'assets/home-pip.css', 'assets/home-pip.js', 'assets/p1-suggest.css', 'assets/p1-suggest.js',
              'assets/video/sgcw-hero-v1.mp4', 'assets/video/sgcw-hero-v1-poster.jpg'}
PIP_CSS_V = '6e61c87a'
PIP_JS_V = '9fd44c19'
PIP_POSTER_V = '8457fcf4'
PIP_MP4_V = '7cd2e95e'
SUGGEST_V = '1.2.0'
ASK_V_LIVE = 'qw20261122'   # assets/ask.js on live is the Website Manager's 22 Nov version (breakdown/towing rule); src/ask.js is older

_PIP_ASIDE = ('<aside class="sg-pip" role="button" tabindex="0" aria-haspopup="dialog" aria-label="SG Car Workshop AI introduction">'
              '<div class="sg-pip-frame" style="--sg-pip-poster:url(\'./assets/video/sgcw-hero-v1-poster.jpg?v={pv}\')">'
              '<video class="sg-pip-video" width="720" height="1280" autoplay muted playsinline loop preload="metadata" poster="./assets/video/sgcw-hero-v1-poster.jpg?v={pv}" title="SG Car Workshop introduction">'
              '<source src="./assets/video/sgcw-hero-v1.mp4?v={mv}" type="video/mp4"></video><span class="sg-pip-ill">AI introduction</span>'
              '<span class="sg-pip-sound" aria-hidden="true"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" '
              'd="M4 9v6h3.2L12 19.8V4.2L7.2 9H4zm11.5 3c0-1.8-1-3.3-2.5-4v8c1.5-.7 2.5-2.2 2.5-4zM14 3.2v2.1a7 7 0 0 1 0 13.4v2.1a9 9 0 0 0 0-17.6z"/></svg></span></div></aside>')
_PIP_LB = ('<div class="sg-pip-lb" hidden><div class="sg-pip-lb-back"></div><div class="sg-pip-lb-stage" role="dialog" aria-modal="true" aria-label="SG Car Workshop introduction">'
           '<button type="button" class="sg-pip-lb-close" aria-label="Close"><span aria-hidden="true">×</span></button><div class="sg-pip-lb-frame">'
           '<video class="sg-pip-lb-video" width="720" height="1280" playsinline preload="none" controls poster="./assets/video/sgcw-hero-v1-poster.jpg?v={pv}" title="SG Car Workshop introduction">'
           '<source src="./assets/video/sgcw-hero-v1.mp4?v={mv}" type="video/mp4"></video></div>'
           '<p class="sg-pip-lb-cap">AI-generated presenter. Phone screens are real recordings of sgcarworkshop.sg.</p></div></div>')
_SUGGEST_STYLE = ('<style>:root{--p1s-accent:#8a6414;--p1s-fg:#111a2c;--p1s-muted:#5a6477;--p1s-line:#e3e0d6;--p1s-hover:#f6eedb}'
                  '@media(max-width:560px){.panel .qrow .q textarea#q{min-height:54px}}'
                  '[data-hg-more][data-of]::after{content:attr(data-of)}</style>')


def _sub1(h, old, new):
    assert h.count(old) >= 1, ('home_extras: anchor not found', old[:80])
    return h.replace(old, new, 1)


def apply(h, index_v):
    """h = the built homepage (after qwify). index_v = short hash of assets/search-index.json."""
    if 'sg-pip' in h:
        return h
    pv, mv = PIP_POSTER_V, PIP_MP4_V
    h = _sub1(h, '<link rel="stylesheet" href="./assets/qw.css?v=20261122">\n',
              '<link rel="stylesheet" href="./assets/qw.css?v=20261122">\n<link rel="stylesheet" href="./assets/home-pip.css?v=%s">\n' % PIP_CSS_V)
    h = _sub1(h, '</head>', '<link rel="stylesheet" href="./assets/p1-suggest.css?v=%s">\n%s\n</head>' % (SUGGEST_V, _SUGGEST_STYLE))
    h = _sub1(h, '<section class="finder" id="find"><div class="w">', '<section class="finder sg-has-pip" id="find"><div class="w">' + _PIP_ASIDE.format(pv=pv, mv=mv))
    h = re.sub(r'<textarea id="q" rows="2" maxlength="160" placeholder="[^"]*"',
               '<textarea id="q" rows="1" maxlength="160" placeholder="e.g. Vezel aircon not cold, Ubi"', h, count=1)
    h = re.sub(r'<script src="\./assets/ask\.js\?v=[^"]*" defer></script>', '<script src="./assets/ask.js?v=%s" defer></script>' % ASK_V_LIVE, h, count=1)
    tail = ('\n' + _PIP_LB.format(pv=pv, mv=mv) +
            '\n<script src="./assets/p1-suggest.js?v=%s" defer data-index="./assets/search-index.json?v=%s" data-empty="" data-max="6" '
            'data-label-page="Workshops" data-label-category="Services" data-label-brand="Areas" data-all-label="Search"></script>\n'
            '<script src="./assets/home-pip.js?v=%s" defer></script>\n</body>') % (SUGGEST_V, index_v, PIP_JS_V)
    i = h.rindex('</body>')
    return h[:i].rstrip('\n') + '\n' + tail + h[i + len('</body>'):]


def search_index(cards, svc_slugs, area_slugs, cats, area_names):
    """assets/search-index.json for the search-suggest module, from the same card HTML the homepage uses (every listed workshop),
    plus one row per service page and per area page. Same fields and rules as the module's tools/index-sgcarworkshop.py."""
    def tc(s):
        return ' '.join(w.capitalize() for w in s.split('-'))
    def sn(s):
        return cats.get(s) or tc(s)
    items, seen = [], set()
    for h in cards:
        m = re.search(r'<h3><a href="([^"]*)">(.*?)</a>', h)
        u = '/' + m.group(1).lstrip('./').lstrip('/')
        if u in seen:
            continue
        seen.add(u)
        it = {'t': 'page', 'n': _html.unescape(m.group(2)), 'u': u}
        im = re.search(r'<img src="([^"]*)"', h)
        if im:
            it['i'] = '/' + im.group(1).lstrip('./')
        ar = re.search(r'class="meta rg">.*?<span>(.*?)</span>', h)
        if ar:
            it['c'] = _html.unescape(ar.group(1))
        parts = [sn(re.search(r'data-cat="([^"]*)"', h).group(1))]
        sv = re.search(r'svcline">(.*?)</p>', h)
        if sv:
            parts.append(_html.unescape(re.sub('<[^>]+>', '', sv.group(1))))
        mm = re.search(r'data-mention="([^"]*)"', h)
        if mm:
            parts += _html.unescape(mm.group(1)).split('|')
        out, k = [], ''
        for p in parts:
            if p.lower() not in [o.lower() for o in out]:
                out.append(p)
        for p in out:
            if len((k + ' ' + p).strip()) <= 120:
                k = (k + ' ' + p).strip()
        it['k'] = k
        items.append(it)
    for s in svc_slugs:
        items.append({'t': 'category', 'n': sn(s), 'u': '/services/%s/' % s})
    for a in area_slugs:
        items.append({'t': 'brand', 'n': area_names.get(a) or tc(a), 'u': '/areas/%s/' % a})
    body = json.dumps({'v': 1, 'site': 'sgcarworkshop.sg', 'items': items}, ensure_ascii=False, separators=(',', ':'))
    return body, hashlib.sha256(body.encode('utf-8')).hexdigest()[:8]
