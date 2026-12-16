import re, json, html, sys
hub = open('/tmp/hub.html', encoding='utf-8').read()
md = open('/tmp/96jw/en.md', encoding='utf-8').read()
SLUG = 'battery-light-on-while-driving-what-to-do'
TITLE = 'Battery Warning Light On While Driving: What To Do Next'
DESC = 'Battery light came on while driving? Learn what it usually means, what to switch off, how far you can go and what to tell the workshop. Kranji, near Woodlands.'
DATE = '2026-12-17'
DT = '2026-12-17T05:30:00+08:00'
URL = f'https://96jwautohaus.com/articles/{SLUG}/'
IMG = f'/images/articles/{SLUG}.jpg'
IMGABS = 'https://96jwautohaus.com' + IMG
ALT = 'Illustrative car dashboard with the red battery warning light on while driving'
CARD = 'What the battery light means, what to switch off, whether to keep driving and what to tell the workshop.'

def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    def lk(m):
        txt, href = m.group(1), m.group(2)
        if href.startswith('https://wa.me/'):
            href = 'https://wa.me/6588871696?text=Hi%2096%20JW%20Autohaus%2C%20I%20read%20your%20battery%20light%20article.%20My%20car%3A%20'
            return f'<a href="{href}" target="_blank" rel="noopener" data-cta="whatsapp" data-ref="article">{txt}</a>'
        return f'<a href="{href}">{txt}</a>'
    return re.sub(r'\[([^\]]+)\]\(([^)]+)\)', lk, t)

body, faqs = [], []
main_md, faq_md = md.split('\n## FAQ\n')
blocks = [b for b in main_md.strip().split('\n\n') if b.strip()]
for b in blocks:
    lines = b.strip().split('\n')
    if lines[0].startswith('## '):
        body.append(f'<h2>{inline(lines[0][3:])}</h2>')
    elif all(l.startswith('- ') for l in lines):
        body.append('<ul>' + ''.join(f'<li>{inline(l[2:])}</li>' for l in lines) + '</ul>')
    elif all(re.match(r'\d+\. ', l) for l in lines):
        body.append('<ol>' + ''.join(f'<li>{inline(re.sub(r"^\d+\. ", "", l))}</li>' for l in lines) + '</ol>')
    else:
        body.append('<p>' + inline(' '.join(lines)) + '</p>')
for q in faq_md.strip().split('### ')[1:]:
    qq, a = q.strip().split('\n', 1)
    faqs.append((qq.strip(), a.strip()))
body.append('<h2>FAQ</h2>')
for q, a in faqs:
    body.append(f'<details><summary>{html.escape(q)}</summary><p>{inline(a)}</p></details>')

words = len(re.sub(r'<[^>]+>', ' ', ' '.join(body)).split())

head_end = hub.index('<script type="application/ld+json">')
head = hub[:head_end]
head = head.replace('<title>Car Care Articles | 96 JW Autohaus Kranji</title>', f'<title>{html.escape(TITLE)} | 96 JW Autohaus</title>')
head = head.replace('content="Car care articles from 96 JW Autohaus, Carros Centre, Kranji."', f'content="{html.escape(DESC)}"')
head = head.replace('<link rel="canonical" href="https://96jwautohaus.com/articles/">', f'<link rel="canonical" href="{URL}">')
head = head.replace('<meta property="og:type" content="website">', '<meta property="og:type" content="article">')
head = head.replace('<meta property="og:title" content="Car Care Articles | 96 JW Autohaus Kranji">', f'<meta property="og:title" content="{html.escape(TITLE)}">')
head = head.replace('<meta property="og:url" content="https://96jwautohaus.com/articles/">', f'<meta property="og:url" content="{URL}">')
head = head.replace('<meta property="og:image" content="https://96jwautohaus.com/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">',
    f'<meta property="og:image" content="{IMGABS}"><meta property="og:image:width" content="1024"><meta property="og:image:height" content="1024"><meta property="og:image:alt" content="{ALT}"><meta property="article:published_time" content="{DT}">')
head = head.replace('<meta name="twitter:card" content="summary_large_image">', f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{html.escape(TITLE)}"><meta name="twitter:description" content="{html.escape(DESC)}"><meta name="twitter:image" content="{IMGABS}">')
assert head.count(URL) == 2 and IMGABS in head, 'head replace failed'

biz = re.search(r'<script type="application/ld\+json">(\{"@context": "https://schema.org", "@type": "AutoRepair".*?)</script>', hub).group(1)
art = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": TITLE, "description": DESC,
       "image": {"@type": "ImageObject", "url": IMGABS, "width": 1024, "height": 1024, "uploadDate": DT},
       "datePublished": DT, "dateModified": DT, "wordCount": words, "inLanguage": "en-SG",
       "author": {"@type": "Organization", "name": "96 JW Autohaus", "@id": "https://96jwautohaus.com/#business"},
       "publisher": {"@id": "https://96jwautohaus.com/#business"},
       "mainEntityOfPage": {"@type": "WebPage", "@id": URL, "name": TITLE, "url": URL}}
faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}
bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://96jwautohaus.com/"},
    {"@type": "ListItem", "position": 2, "name": "Articles", "item": "https://96jwautohaus.com/articles/"},
    {"@type": "ListItem", "position": 3, "name": TITLE, "item": URL}]}
ld = f'<script type="application/ld+json">{biz}</script>' + ''.join(
    f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (art, faq, bc)) + '\n'

rest = hub[hub.index('</head>'):]
m0 = rest.index('<main id="main">')
m1 = rest.index('<section class="ctaband">')
nice_date = '17 December 2026'
main = ('<main id="main"><nav class="crumbs wrap" aria-label="Breadcrumb"><a href="/">Home</a> / <a href="/articles/">Articles</a> / <span>Battery light on while driving</span></nav>'
        f'<article class="wrap prose"><p class="kick">Car care article</p><h1>{html.escape(TITLE)}</h1>'
        f'<p class="small"><time datetime="{DT}">{nice_date}</time> · 96 JW Autohaus, Carros Centre, Kranji</p>'
        f'<figure><img src="{IMG}" alt="{ALT}" width="1024" height="1024" fetchpriority="high" decoding="async"></figure>'
        + '\n'.join(body) + '</article>')
page = head + ld + rest[:m0] + main + rest[m1:]
open('/tmp/96jw/article.html', 'w', encoding='utf-8').write(page)

card = (f'<li class="art-card"><a href="/articles/{SLUG}/"><img src="{IMG}" alt="{ALT}" width="1024" height="1024" loading="lazy" decoding="async">'
        f'<div class="art-body"><time datetime="{DATE}">{nice_date}</time><h2>{html.escape(TITLE)}</h2><p>{html.escape(CARD)}</p></div></a></li>')
newhub = hub.replace('<ul class="arts" id="articles" data-hub="96jwautohaus"></ul><p id="arts-empty" class="small">',
                     f'<ul class="arts" id="articles" data-hub="96jwautohaus">{card}</ul><p id="arts-empty" class="small" hidden>')
assert newhub != hub
open('/tmp/96jw/hub-new.html', 'w', encoding='utf-8').write(newhub)
print('words', words, 'faqs', len(faqs), 'bytes', len(page.encode()))
