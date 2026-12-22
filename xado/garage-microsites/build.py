#!/usr/bin/env python3
"""XADO garage micro site builder (Edwin 22 Dec 2026, "Xado micro site skill").
One data file per garage (data/<slug>.json) -> out/<slug>/index.html.
Each XADO update adds a job (photo + label facts) and moves ONE service from services_queue
into services_shown, so the page grows a little every time.
Usage: python3 build.py <slug> [--base https://host/path/]   (base = public URL of the folder)
Facts rule: only what the photos show, the can label says, and the garage's own live site states."""
import json, sys, html, hashlib, os, re
from datetime import datetime
from urllib.parse import quote, urlparse

HERE = os.path.dirname(os.path.abspath(__file__))
E = html.escape

def wa(num, text):
    return f"https://wa.me/{num}?text={quote(text)}"

def ver(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()[:8]

def iso(date):  # schema uploadDate with offset (rule 4 Dec 2026)
    return f"{date}T09:00:00+08:00"

def nice(date):
    return datetime.strptime(date, "%Y-%m-%d").strftime("%-d %b %Y")

def build(slug, base):
    d = json.load(open(os.path.join(HERE, 'data', slug + '.json')))
    out = os.path.join(HERE, 'out', slug)
    os.makedirs(out, exist_ok=True)
    css = open(os.path.join(HERE, 'assets', 'garage.css')).read()
    open(os.path.join(out, 'garage.css'), 'w').write(css)
    js = open(os.path.join(HERE, 'assets', 'p1-cta.js')).read()
    open(os.path.join(out, 'p1-cta.js'), 'w').write(js)
    vc, vj = ver(os.path.join(out, 'garage.css')), ver(os.path.join(out, 'p1-cta.js'))
    name, area = d['name'], d['area']
    jobs = sorted(d['jobs'], key=lambda j: j['date'], reverse=True)
    latest = jobs[0]
    addr_full = f"{d['address']}, Singapore {d['postal']}"
    maps = "https://www.google.com/maps/search/?api=1&query=" + quote(f"{d['legal_name']} {addr_full}")
    wa_main = wa(d['whatsapp'], f"Hi {name}, I saw your XADO page. I would like XADO oil at my next service. My car is: ")
    products = []
    for j in jobs:
        if j['product'] not in products:
            products.append(j['product'])
    title = f"XADO oil change in {area} | {name}, XADO authorised workshop"
    desc = (f"{name} in {area} uses XADO engine oils on real customer cars. See the latest XADO jobs, "
            f"what each can says, and book your oil change with XADO.")
    url = base

    # ---- jobs logbook
    jl = []
    for i, j in enumerate(jobs):
        chips = ''.join(f'<li>{E(s)}</li>' for s in j['label_says'])
        load = 'eager" fetchpriority="high' if i == 0 else 'lazy'
        orient = 'tall' if j['h'] > j['w'] else 'wide'
        jl.append(f'''<article class="entry {orient}" id="job-{i+1}">
<figure><img src="{E(j['photo'])}" alt="{E(j['alt'])}" width="{j['w']}" height="{j['h']}" loading="{load}" decoding="async"></figure>
<div class="entry-txt"><time datetime="{j['date']}">{nice(j['date'])}</time>
<h3>{E(j['title'])}</h3>
<p>{E(j['note'])}</p>
<dl><dt>Car</dt><dd>{E(j['car'])}</dd><dt>Oil</dt><dd>{E(j['product'])}</dd></dl>
<p class="lbl">Printed on the can</p><ul class="chips">{chips}</ul></div></article>''')

    # ---- services shown so far (progressive)
    sv = ''.join(f'''<div class="svc"><h3><a href="{E(s['url'])}" rel="noopener">{E(s['name'])}</a></h3><p>{E(s['text'])}</p></div>''' for s in d['services_shown'])
    oils = ''.join(f'<li>{E(p)}</li>' for p in products)

    faqs = [
        (f"Can I ask for XADO oil at {name}?",
         f"Yes. {name} is a {d['dealer_tier']} and uses XADO engine oils on customer cars (see the jobs on this page). WhatsApp your car model and mileage first so the right grade can be ready. {d['walk_in']}"),
        ("Which XADO oil suits my car?",
         "It depends on the engine and the grade in your owner's manual. On this page you can see two examples from our bay: 5W-40 C3 Red Boost on a Mitsubishi MIVEC petrol engine, and LX 0W-20 SP full synthetic on a hybrid. The right grade is the one in your owner's manual."),
        ("Does XADO fix a worn or damaged engine?",
         "No oil fixes broken parts. XADO describes its revitalizant as a treatment that works on metal friction surfaces; results depend on engine condition, oil and maintenance history. If your engine already has a fault, ask for a check before choosing an oil."),
        (f"Where is {name} and when is it open?",
         f"{addr_full}. {d['hours']}. Bookings for servicing are online; WhatsApp is for enquiries."),
    ]
    faq_html = ''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in faqs)

    schema = [
        {"@context": "https://schema.org", "@type": "AutoRepair", "@id": url + "#garage", "name": name,
         "legalName": d['legal_name'], "url": url, "sameAs": [d['website']],
         "image": url + latest['photo'],
         "telephone": "+" + d['whatsapp'],
         "address": {"@type": "PostalAddress", "streetAddress": d['address'], "addressLocality": "Singapore",
                     "postalCode": d['postal'], "addressCountry": "SG"},
         "openingHours": d['hours_schema'], "brand": {"@type": "Brand", "name": "XADO"},
         "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Engine oil change with XADO oil"}}] +
                       [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s['name'], "url": s['url']}} for s in d['services_shown']]},
        {"@context": "https://schema.org", "@type": "WebPage", "name": title, "url": url, "description": desc,
         "about": {"@id": url + "#garage"},
         "primaryImageOfPage": {"@type": "ImageObject", "contentUrl": url + latest['photo'], "uploadDate": iso(latest['date'])},
         "dateModified": iso(latest['date'])},
        {"@context": "https://schema.org", "@type": "FAQPage",
         "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]},
    ] + [{"@context": "https://schema.org", "@type": "ImageObject", "contentUrl": url + j['photo'], "caption": j['alt'],
          "uploadDate": iso(j['date']), "creditText": name} for j in jobs]

    page = f'''<!doctype html><html lang="en-SG"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{url}img/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{url}img/og.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo+Narrow:wght@600;700&family=Source+Sans+3:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="garage.css?v={vc}">
<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>
</head><body>
<a class="skip" href="#main">Skip to content</a>
<header class="bar"><div class="in"><a class="mark" href="#top" aria-label="{E(name)} XADO page"><span class="x">XADO</span><span class="g">at {E(name)}</span></a>
<a class="bar-wa" href="{wa_main}" data-ref="header" target="_blank" rel="noopener">WhatsApp</a></div></header>
<main id="main">
<section class="hero" id="top"><div class="in">
<div class="hero-txt"><h1>XADO oil change in {E(area)} at {E(name)}</h1>
<p class="line">Real XADO jobs, photographed in our own bay.</p>
<div class="acts"><a class="btn" href="{wa_main}" data-ref="hero" target="_blank" rel="noopener">WhatsApp for XADO</a>
<a class="btn ghost" href="{E(d['booking_url'])}" rel="noopener">Book a service</a></div>
<p class="tier">{E(d['dealer_tier'])} in {E(area)}</p></div>
<figure class="hero-pic"><img src="{E(latest['photo'])}" alt="{E(latest['alt'])}" width="{latest['w']}" height="{latest['h']}" fetchpriority="high"><figcaption>Latest XADO job, {nice(latest['date'])}</figcaption></figure>
</div></section>

<section class="log" id="xado-jobs"><div class="in">
<h2>XADO jobs at {E(name)}</h2>
<p class="intro">Every update here is a real car in our workshop with the XADO oil it got. No stock photos. We write down only what you can see in the picture and what is printed on the can, newest job first.</p>
{''.join(jl)}
</div></section>

<section class="oils"><div class="in split">
<div><h2>XADO oils we have used</h2><ul class="oil-list">{oils}</ul></div>
<div class="how"><h2>How to ask for XADO</h2>
<p>Send us your car model, engine and mileage on WhatsApp. Tell us the oil grade in your owner's manual and ask the price of the XADO oil that matches it. Then book your service slot online. {E(d['walk_in'])}</p>
<a class="btn" href="{wa_main}" data-ref="how" target="_blank" rel="noopener">WhatsApp {E(name)}</a></div>
</div></section>

<section class="more"><div class="in">
<h2>More we do at {E(name)}</h2>
<p class="intro">XADO is one part of a full workshop. Since {E(d['since'])} we have serviced and repaired cars at the same Ang Mo Kio unit.</p>
<div class="svcs">{sv}</div>
<p class="all">See every service and starting price on <a href="{E(d['website'])}" rel="noopener">{E(d['website'].replace('https://', '').strip('/'))}</a>.</p>
</div></section>

<section class="faq"><div class="in"><h2>Questions about XADO at {E(name)}</h2>{faq_html}</div></section>

<section class="visit"><div class="in split">
<div><h2>Visit {E(name)}</h2>
<p class="addr">{E(d['legal_name'])}<br>{E(d['address'])}<br>Singapore {E(d['postal'])}</p>
<p>{E(d['hours'])}</p>
<div class="acts"><a class="btn" href="{wa_main}" data-ref="visit" target="_blank" rel="noopener">WhatsApp +65 {d['whatsapp'][2:6]} {d['whatsapp'][6:]}</a>
<a class="btn ghost" href="{maps}" rel="noopener">Directions</a></div></div>
<p class="fine">XADO product effects are manufacturer claims; results depend on engine condition, oil and maintenance history. {E(name)} is listed on the XADO Singapore workshop finder.</p>
</div></section>
</main>
<footer class="foot"><div class="in"><span>© {datetime.now().year} {E(d['legal_name'])}</span><a href="https://xado-shop.sg/find-a-xado-workshop.html" rel="noopener">XADO Singapore workshop finder</a><a href="{E(d['website'])}privacy-policy/" rel="noopener">Privacy</a></div></footer>
<a class="float-wa" href="{wa_main}" data-ref="float" target="_blank" rel="noopener" aria-label="WhatsApp {E(name)}"><svg viewBox="0 0 32 32" aria-hidden="true"><path fill="currentColor" d="M16 3C9.4 3 4 8.4 4 15c0 2.1.6 4.2 1.6 6L4 29l8.1-1.6A12 12 0 0 0 16 28c6.6 0 12-5.4 12-12S22.6 3 16 3zm5.5 16.6c-.3-.2-1.8-.9-2-1-.3-.1-.5-.1-.7.2l-.9 1.2c-.2.2-.4.2-.7.1a8 8 0 0 1-4-3.6c-.3-.5.3-.5.9-1.6.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.2.2 2.1 3.2 5.1 4.5 1.9.8 2.6.9 3.6.7.6-.1 1.8-.7 2-1.4.3-.7.3-1.3.2-1.4-.1-.2-.3-.2-.6-.4z"/></svg></a>
<script src="{urlparse(base).path}p1-cta.js?v={vj}" defer></script>
</body></html>'''
    open(os.path.join(out, 'index.html'), 'w').write(page)
    body = re.sub(r'<(script|style|header|footer)[\s\S]*?</\1>', ' ', page)
    body = re.sub(r'<[^>]+>', ' ', body)
    words = len(body.split())
    print(f"built out/{slug}/index.html  body words ~{words}")
    if words < 400:
        sys.exit("THIN PAGE GATE: under 400 body words, do not publish")

if __name__ == '__main__':
    slug = sys.argv[1]
    base = sys.argv[sys.argv.index('--base') + 1] if '--base' in sys.argv else f"https://pageonesingapore.com/preview/xado-workshops/{slug}/"
    build(slug, base)
