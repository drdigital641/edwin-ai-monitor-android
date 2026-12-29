import sys, re, json, html, urllib.parse
sys.path.insert(0, '/tmp/tnn/gen')
import content_en, content_zh

ROOT = '/home/user/edwin-ai-monitor-android/site-uploads/tnnauto/job-photos-20261230'
LIVE = '/tmp/tnn/live'
DOM = 'https://tnnauto.my'
DATE = '2026-12-30'
UPLOAD = '2026-12-30T00:30:00+08:00'
META = json.load(open('/tmp/tnn/gen/imgmeta.json'))
TPL = {'en': (LIVE + '/articles_why-automatic-gearbox-jerks-when-shifting_.html', 'Gearbox Jerking When Shifting in Johor Bahru: Common Causes'),
       'zh': (LIVE + '/zh_articles_why-automatic-gearbox-jerks-when-shifting_.html', '新山车主：自动波箱换挡顿一下，是什么原因？')}
TSLUG = 'why-automatic-gearbox-jerks-when-shifting'
e = lambda s: html.escape(s, quote=True)


def dims(name):
    for v in META.values():
        for n, w, h in v:
            if n == name:
                return w, h
    raise KeyError(name)


def fig(name, alt, cap, hero=False):
    w, h = dims(name)
    portrait = h > w
    mw = 'max-width:560px;' if portrait else ''
    attrs = 'fetchpriority="high" decoding="async"' if hero else 'loading="lazy" decoding="async"'
    cls = 'article-hero' if hero else 'job-photo'
    capt = f'<figcaption style="font-size:.9rem;opacity:.85;margin-top:.45rem">{cap}</figcaption>' if cap else ''
    return (f'<figure class="{cls}" style="margin:1.25rem auto;{mw}"><img src="/images/articles/{name}" alt="{e(alt)}" '
            f'width="{w}" height="{h}" {attrs} style="width:100%;height:auto;aspect-ratio:auto;border-radius:10px;display:block">{capt}</figure>')


def video_html(v, poster):
    f, _, w, h, dur, name, cap = v
    return (f'<figure class="job-video" style="margin:1.25rem auto;max-width:360px"><video controls playsinline muted preload="none" '
            f'poster="/images/articles/{poster}" width="{w}" height="{h}" style="width:100%;height:auto;border-radius:10px;display:block;background:#000">'
            f'<source src="/media/vid/{f}" type="video/mp4"></video><figcaption style="font-size:.9rem;opacity:.85;margin-top:.45rem">{cap}</figcaption></figure>')


def render_body(slug, a):
    body = a['body']
    v = a.get('video')
    poster = None
    if v:
        poster = v[1]
        if poster == f'{slug}.jpg':  # video article: hero = poster, use 2nd still as video poster, drop duplicate fig
            poster = f'{slug}-1.jpg'
            body = body.replace('[fig 1]\n', '')
    out = [fig(f'{slug}.jpg', a['hero_alt'], a['hero_cap'], hero=True)]
    ul = []
    def flush():
        if ul:
            out.append('<ul>\n' + '\n'.join(f'<li>{x}</li>' for x in ul) + '\n</ul>')
            ul.clear()
    for line in body.split('\n'):
        line = line.strip()
        if not line:
            continue
        if line.startswith('- '):
            ul.append(line[2:]); continue
        flush()
        if line.startswith('## '):
            out.append(f'<h2>{line[3:]}</h2>')
        elif line == '[fig hero]':
            continue
        elif line.startswith('[fig '):
            n = int(line[5:-1])
            out.append(fig(f'{slug}-{n}.jpg', a['figs'][n - 1], a['figs'][n - 1]))
        elif line == '[video]':
            out.append(video_html(v, poster))
        else:
            out.append(f'<p>{line}</p>')
    flush()
    return '\n'.join(out), poster


def build(lang, slug, a, other):
    tpl_path, tpl_title = TPL[lang]
    s = open(tpl_path).read()
    zh = lang == 'zh'
    url = f'{DOM}/zh/articles/{slug}/' if zh else f'{DOM}/articles/{slug}/'
    en_url = f'{DOM}/articles/{slug}/'
    zh_url = f'{DOM}/zh/articles/{slug}/'
    h1 = a.get('h1', a['title'])
    title = a['title'] if zh else a['title']
    ogimg = f'{DOM}/images/articles/{slug}-og.jpg'
    hero_url = f'{DOM}/images/articles/{slug}.jpg'
    head_common = s[s.find('<meta name="theme-color"'):s.find('<script type="application/ld+json">')]
    ld = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S).group(1))
    base_nodes = [g for g in ld['@graph'] if g.get('@type') in ('Organization', 'WebSite') or isinstance(g.get('@type'), list)]
    inl = 'zh-Hans' if zh else 'en'
    nodes = base_nodes + [
        {"@type": "WebPage", "@id": url + "#webpage", "name": h1, "url": url, "inLanguage": inl, "isPartOf": {"@id": f"{DOM}/#site"},
         "about": {"@id": f"{DOM}/#business"}, "datePublished": DATE, "dateModified": DATE, "image": hero_url, "description": a['desc'],
         "primaryImageOfPage": {"@type": "ImageObject", "url": hero_url, "width": dims(f'{slug}.jpg')[0], "height": dims(f'{slug}.jpg')[1]},
         "speakable": {"@type": "SpeakableSpecification", "cssSelector": ["h1", "main p"]}, "breadcrumb": {"@id": url + "#breadcrumb"}},
        {"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "首页" if zh else "Home", "item": f"{DOM}/zh/" if zh else f"{DOM}/"},
            {"@type": "ListItem", "position": 2, "name": "文章" if zh else "Articles", "item": f"{DOM}/zh/articles/" if zh else f"{DOM}/articles/"},
            {"@type": "ListItem", "position": 3, "name": h1, "item": url}]},
        {"@type": "BlogPosting", "headline": h1, "description": a['desc'], "datePublished": DATE, "dateModified": DATE,
         "mainEntityOfPage": {"@id": url + "#webpage"}, "inLanguage": inl, "author": {"@id": f"{DOM}/#organization"},
         "publisher": {"@id": f"{DOM}/#organization"}, "image": [hero_url, ogimg]},
        {"@type": "FAQPage", "@id": url + "#faq", "isPartOf": {"@id": url + "#webpage"}, "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub('<[^>]+>', '', x)}} for q, x in a['faq']]},
    ]
    if zh:
        nodes[-2]['keywords'] = a['kw']
    v = a.get('video')
    body_html, poster = render_body(slug, a)
    if v:
        nodes.append({"@type": "VideoObject", "name": v[5], "description": v[6], "thumbnailUrl": f"{DOM}/images/articles/{poster}",
                      "contentUrl": f"{DOM}/media/vid/{v[0]}", "uploadDate": UPLOAD, "duration": f"PT{v[4]}S",
                      "publisher": {"@id": f"{DOM}/#organization"}})
    ldjson = json.dumps({"@context": "https://schema.org", "@graph": nodes}, ensure_ascii=False, separators=(',', ':'))
    kw = f'<meta name="keywords" content="{e(a["kw"])}">' if zh else ''
    head = (f'<!doctype html><html lang="{inl}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
            f'<title>{e(title)}</title><meta name="description" content="{e(a["desc"])}">{kw}<meta name="robots" content="index, follow, max-image-preview:large">'
            f'<link rel="canonical" href="{url}"><link rel="alternate" hreflang="en" href="{en_url}"><link rel="alternate" hreflang="zh-Hans" href="{zh_url}">'
            f'<link rel="alternate" hreflang="x-default" href="{en_url}">\n'
            f'<meta property="og:type" content="article"><meta property="og:site_name" content="T&amp;N Auto Transmission Rebuilt"><meta property="og:title" content="{e(h1)}">'
            f'<meta property="og:description" content="{e(a["desc"])}"><meta property="og:url" content="{url}"><meta property="og:image" content="{ogimg}">'
            f'<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{e(a["hero_alt"])}">'
            f'<meta property="og:locale" content="{"zh_CN" if zh else "en_MY"}"><meta property="article:published_time" content="{DATE}">\n'
            f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(h1)}"><meta name="twitter:description" content="{e(a["desc"])}">'
            f'<meta name="twitter:image" content="{ogimg}"><meta name="twitter:image:alt" content="{e(a["hero_alt"])}">\n'
            + head_common + f'<script type="application/ld+json">{ldjson}</script>\n</head>')
    b = s[s.find('<body'):]
    wa = urllib.parse.quote(a['wa'], safe='')
    b = re.sub(r'(wa\.me/60167257848\?text=)[^"]*', lambda m: m.group(1) + wa, b)
    b = b.replace(f'/articles/{TSLUG}/', f'/articles/{slug}/')
    # main pieces
    b = b.replace(e(tpl_title).replace('&#x27;', "'"), e(h1)).replace(tpl_title, e(h1))
    b = re.sub(r'<p class="lead">.*?</p>', lambda m: f'<p class="lead">{a["lead"]}</p>', b, count=1, flags=re.S)
    dlabel = '2026年12月30日' if zh else '30 December 2026'
    b = re.sub(r'(<p class="art-meta"[^>]*>.*?)<time datetime="[^"]+">[^<]+</time>', lambda m: m.group(1) + f'<time datetime="{DATE}">{dlabel}</time>', b, count=1, flags=re.S)
    faq_html = ('<h2>常见问题</h2>' if zh else '<h2>FAQs</h2>') + ''.join(f'\n<h3>{q}</h3>\n<p>{x}</p>' for q, x in a['faq'])
    tail = ('\n<p>想了解更多？看看<a href="/zh/articles/">所有文章</a>。</p>' if zh else '\n<p>More guides and job reports: <a href="/articles/">all articles</a>.</p>')
    b = re.sub(r'<article class="prose">.*?</article>', lambda m: f'<article class="prose">{body_html}\n{faq_html}{tail}</article>', b, count=1, flags=re.S)
    # crumbs: link to articles hub
    if zh:
        b = b.replace('<nav class="crumbs" aria-label="Breadcrumb"><a href="/zh/">首页</a><span>/</span>' + e(h1),
                      '<nav class="crumbs" aria-label="Breadcrumb"><a href="/zh/">首页</a><span>/</span><a href="/zh/articles/">文章</a><span>/</span>' + e(h1), 1)
    else:
        b = b.replace('<a href="/">Home</a><span>/</span>Gearbox guides &amp; articles', '<a href="/">Home</a><span>/</span><a href="/articles/">Gearbox guides &amp; articles</a>', 1)
    page = head + '\n' + b
    assert TSLUG not in page, 'template slug left'
    assert tpl_title not in page, 'template title left'
    return page


import os
for lang, mod in (('en', content_en), ('zh', content_zh)):
    for slug, a in mod.ARTS.items():
        page = build(lang, slug, a, None)
        d = f'{ROOT}/{"zh/" if lang == "zh" else ""}articles/{slug}'
        os.makedirs(d, exist_ok=True)
        open(d + '/index.html', 'w').write(page)
        txt = re.sub(r'<[^>]+>', ' ', page[page.find('<article'):page.find('</article>')])
        n = len(txt.split()) if lang == 'en' else len(re.sub(r'\s', '', txt)) // 2
        print(lang, slug, len(page), 'words~', n)
