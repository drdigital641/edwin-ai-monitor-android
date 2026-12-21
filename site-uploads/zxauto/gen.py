import json, re, html, urllib.parse, sys
sys.path.insert(0, '/tmp/zx')
from content import ARTS
T = open('/tmp/zx/live/articles_steering-rack-leak-symptoms_.html').read()
META = json.load(open('/tmp/zx/meta.json'))
OLD = 'steering-rack-leak-symptoms'
OLDT = 'Steering Rack Leak Symptoms and What the Site Lists'
OLDD = "Steering rack leak symptoms: fluid near the front wheels on hydraulic racks, plus other listed signs of a worn rack. ZX Auto Care, Skudai, Johor Bahru."
OLDWA = "Hi%20ZX%20Auto%20Care%2C%20my%20steering%20may%20be%20leaking.%20Make%2Fmodel%3A%20"
DATE = '2026-12-21'
UPL = '2026-12-21T17:00:00+08:00'
B = 'https://zxauto.my'
STYLE = '<style data-job-photos>.prose figure.jp{aspect-ratio:auto;margin:1.3em 0;border-radius:12px;overflow:hidden;background:#f3f1ec}.prose figure.jp img{width:100%;height:auto;display:block}.prose figure.jp figcaption{font-size:.9rem;padding:.55em .8em;color:#4a4f57}figure.jp.lead-photo{margin-top:0}</style>'

def esc(s): return html.escape(s, quote=True)

def build(a):
    slug = a['slug']; t = a['title']; d = a['desc']
    files = [m[0] for m in META[slug]]
    sizes = [m[1] for m in META[slug]]
    if slug.startswith('toyota'):
        files[4] = 'toyota-camry-hybrid-aircon-old-cooling-coil.webp'
    url = f'{B}/articles/{slug}/'
    og = f'{B}/images/articles/{slug}-og.jpg'
    hero = f'/images/articles/{files[0]}'
    wa = urllib.parse.quote(a['wa'], safe='')
    h = T
    # head text
    h = h.replace(f'<title>{OLDT}</title>', f'<title>{esc(t)}</title>')
    h = h.replace(OLDD, esc(d))
    h = h.replace(OLDT, esc(t))
    h = h.replace(f'/articles/{OLD}/', f'/articles/{slug}/')
    h = h.replace(OLDWA, wa)
    h = h.replace('content="https://zxauto.my/og.jpg"', f'content="{og}"')
    h = h.replace('<meta name="article-image-policy" content="no-hero">\n', '')
    h = h.replace('</head>', STYLE + '</head>', 1)
    # JSON-LD
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', h, re.S)
    j = json.loads(m.group(1))
    imgobjs = [{"@type": "ImageObject", "url": B + f'/images/articles/{f}', "width": s[0], "height": s[1],
                "caption": a['imgs'][i][1], "uploadDate": UPL, "contentLocation": "Skudai, Johor, Malaysia"}
               for i, (f, s) in enumerate(zip(files, sizes))]
    for n in j['@graph']:
        ty = n['@type']
        if ty == 'WebPage':
            n['name'] = t; n['url'] = url; n['dateModified'] = DATE; n['image'] = og
            n['primaryImageOfPage'] = imgobjs[0]
        if ty == 'BreadcrumbList':
            n['itemListElement'][2]['name'] = t; n['itemListElement'][2]['item'] = url
        if ty == 'BlogPosting':
            n.update(headline=t, description=d, datePublished=DATE, dateModified=DATE, mainEntityOfPage=url,
                     image=[og] + [o for o in imgobjs])
    faq = {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": an}} for q, an in a['faqs']]}
    j['@graph'].append(faq)
    h = h[:m.start(1)] + json.dumps(j, ensure_ascii=False) + h[m.end(1):]
    # main content
    m1 = h.index('<p class="lead">'); m2 = h.index('</p>', m1) + 4
    h = h[:m1] + f'<p class="lead">{esc(a["lead"])}</p>' + h[m2:]
    h = h.replace('<time datetime="2026-12-20">20 December 2026</time>', f'<time datetime="{DATE}">21 December 2026</time>')
    # hero figure after ctas div in phero
    def fig(i, hero=False):
        w, hh = sizes[i]; alt, cap = a['imgs'][i]
        extra = 'fetchpriority="high" decoding="async"' if hero else 'loading="lazy" decoding="async"'
        cls = 'jp lead-photo' if hero else 'jp'
        return f'<figure class="{cls}"><img src="/images/articles/{files[i]}" width="{w}" height="{hh}" alt="{esc(alt)}" {extra}><figcaption>{esc(cap)}</figcaption></figure>'
    # body
    s1 = h.index('<article class="prose">') + len('<article class="prose">'); s2 = h.index('</article>')
    blocks = re.split(r'(?=<h2>)', a['body'].strip())
    blocks = [b for b in blocks if b.strip()]
    rest = list(range(1, len(files)))
    out = fig(0, True) + f'\n<h2>What the photos show</h2>\n<p>{esc(a["card"])} All photos were taken at ZX Auto Care in Taman Industri Jaya, Skudai.</p>\n'
    # interleave remaining figures after blocks
    per = max(1, -(-len(rest) // len(blocks)))
    # put first two figures after intro
    out += ''.join(fig(i) for i in rest[:2]) + '\n'
    rest = rest[2:]
    for bi, b in enumerate(blocks):
        out += b + '\n'
        if rest and bi < len(blocks) - 1:
            out += fig(rest.pop(0)) + '\n'
    out += ''.join(fig(i) for i in rest)
    out += '''<h2>What to send us</h2>
<p>Our <a href="/contact/">Contact</a> page lists what to send on WhatsApp:</p>
<ul>
<li>Make, model and year (the model code too, if you know it)</li>
<li>What the car is doing, and since when</li>
<li>A photo of any warning on the dash</li>
<li>A short video if there is a noise, smell or leak</li>
</ul>
<p>The workshop is at 10 &amp; 12, Jalan Bistari 13, Taman Industri Jaya, 81300 Skudai, Johor. Opening hours are Monday to Saturday 9:30am to 6:30pm, and Sunday 9:00am to 5:00pm. The contact person is Zex Chng (Ah Xiang). See <a href="/work/">more of our work</a>, our <a href="/about/">About</a> page and the <a href="/areas/continental-car-workshop-skudai/">car workshop in Skudai</a> page.</p>
<h2>FAQs</h2>
'''
    for q, an in a['faqs']:
        out += f'<h3>{esc(q)}</h3>\n<p>{esc(an)}</p>\n'
    out += f'<p>Want us to look at your car? <a href="https://wa.me/60167693341?text={wa}" rel="noopener" data-cta="whatsapp" data-ref="article_end">Message ZX Auto Care on WhatsApp</a>.</p>'
    h = h[:s1] + out + h[s2:]
    assert OLD not in h and 'Steering' not in h.replace('Steering rack replacement', ''), slug
    words = len(re.sub(r'<[^>]+>', ' ', out).split())
    return h, words, files[0], sizes[0]

if __name__ == '__main__':
    import os
    os.makedirs('/tmp/zx/out', exist_ok=True)
    info = {}
    for a in ARTS:
        h, w, hf, hs = build(a)
        open(f'/tmp/zx/out/{a["slug"]}.html', 'w').write(h)
        info[a['slug']] = dict(title=a['title'], desc=a['desc'], card=a['card'], hero=hf, size=hs, alt=a['imgs'][0][0])
        print(a['slug'], w, 'words', len(h), 'bytes')
    json.dump(info, open('/tmp/zx/out/info.json', 'w'), indent=1)
