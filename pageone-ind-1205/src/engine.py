import json, re, html, urllib.parse, os
RAW=os.path.join(os.path.dirname(__file__),'..','raw')
LIVE=open(os.path.join(RAW,'https_pageonesingapore_com_automotive_seo_singapore.html'),encoding='utf-8').read()
B='https://pageonesingapore.com'
DATE='2026-12-05'
HEADER=LIVE[LIVE.index('<body class="p1r inner">'):LIVE.index('<main ')]
FOOTER=LIVE[LIVE.index('<footer class="p1r-f">'):]
GRAPH=re.findall(r'<script type="application/ld\+json">\s*(\{\s*"@context": "https://schema.org",\s*"@graph".*?)\s*</script>',LIVE,re.S)[0]
FONTS=LIVE[LIVE.index('  <link rel="preconnect" href="https://fonts.googleapis.com">'):LIVE.index('  <script>document.documentElement')]
CSS='''  <link rel="stylesheet" href="/styles.css?v=16">
  <link rel="stylesheet" href="/automotive.css?v=1">
  <link rel="stylesheet" href="/assets/p1r.css?v=g1">
'''
WA='https://wa.me/6597856612?text='
def wa(msg,path,ref):
    return WA+urllib.parse.quote(f"{msg}\n\n(From pageonesingapore.com{path}, {ref})",safe='')
def e(s): return html.escape(s,quote=True)
SRC_OLD='%28From%20pageonesingapore.com%2Fautomotive-seo-singapore%2F%2C%20'
# new hub links into footer Services (after automotive case studies line)
FOOT_ADD='''          <a href="/industries/property-agent/">SEO for property agents</a>
          <a href="/industries/car-detailing/">Car detailing SEO</a>
          <a href="/industries/renovation-contractor/">Interior design &amp; renovation SEO</a>
          <a href="/industries/financial-adviser/">SEO for financial advisers</a>
'''
def chrome(path):
    enc=urllib.parse.quote(path,safe='')
    h=HEADER.replace(SRC_OLD,'%28From%20pageonesingapore.com'+enc+'%2C%20')
    f=FOOTER.replace(SRC_OLD,'%28From%20pageonesingapore.com'+enc+'%2C%20')
    anchor='          <a href="/automotive-seo-singapore/case-studies/">Automotive SEO case studies</a>\n'
    assert anchor in f
    f=f.replace(anchor,anchor+FOOT_ADD)
    assert 'automotive-seo-singapore%2F%2C' not in h+f
    return h,f
def ld(o): return '  <script type="application/ld+json">\n'+json.dumps(o,ensure_ascii=False,indent=2)+'\n  </script>\n'
def gauge(val,label,frac):
    return f'<div class="gauge"><svg aria-hidden="true" viewbox="0 0 120 70"><path class="arc" d="M10 62 A50 50 0 0 1 110 62"></path><path class="val" d="M10 62 A50 50 0 0 1 110 62" style="--v:{round(157*frac,1)}"></path></svg><b>{val}</b><small>{label}</small></div>'
GRAD='<svg aria-hidden="true" focusable="false" height="0" style="position:absolute" width="0"><defs><lineargradient id="autoGrad" x1="0" x2="1"><stop offset="0" stop-color="#ff3d57"></stop><stop offset=".5" stop-color="#ff8a3d"></stop><stop offset="1" stop-color="#ffb020"></stop></lineargradient></defs></svg>'
AUTHOR='<div class="author-box reveal"><span aria-hidden="true" class="av">E</span><div><b>Written by Edwin, founder of Page One Singapore</b><p>Edwin has run Edwin Garage, a car workshop in Ang Mo Kio, since 2010, and holds an Upper Honours in Computer Science (NUS). He builds and runs the client websites named on this page. Updated 5 Dec 2026. <a class="link" href="/about/">About Edwin</a></p></div></div>'
PRICE_A="With Page One it is S$100 a month for anyone who registers by 31 Dec 2026, with no setup fee and no contract. From 2027 the price may rise, depending on demand, and we will tell you before it changes. Your domain (usually S$15–30 a year) is the only extra. That covers the website (or SEO fixes on the one you have), hosting, Google Business Profile, Search Console and Bing setup, a new article every 2 days and a daily technical check."
def page(p):
    path=p['path']; url=B+path; title=p['title']; desc=p['desc']
    og=B+p['og']
    crumbs=p['crumbs']  # list of (name,path or None)
    head_ld=[]
    head_ld.append({"@context":"https://schema.org","@type":"Service","@id":url+"#service","name":p['service_name'],"serviceType":p['service_type'],"url":url,"description":desc,"provider":{"@id":B+"/#business"},"areaServed":{"@type":"Country","name":"Singapore"},"audience":{"@type":"BusinessAudience","audienceType":p['audience']},"image":og,
      "offers":{"@type":"Offer","price":"100","priceCurrency":"SGD","url":B+"/pricing/","priceSpecification":{"@type":"UnitPriceSpecification","price":"100","priceCurrency":"SGD","unitCode":"MON"}}})
    head_ld.append({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":re.sub('<[^>]+>','',a)}} for q,a in p['faqs']]})
    items=[]
    for i,(n,pp) in enumerate(crumbs):
        items.append({"@type":"ListItem","position":i+1,"name":n,"item":B+(pp or path)})
    head_ld.append({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":items})
    head_ld.append({"@context":"https://schema.org","@type":"WebPage","@id":url+"#webpage","url":url,"name":title,"description":desc,"inLanguage":"en-SG","isPartOf":{"@id":B+"/#website"},"about":{"@id":url+"#service"},"publisher":{"@id":B+"/#business"},
      "author":{"@type":"Person","@id":B+"/about/#edwin","name":"Edwin","jobTitle":"Founder, Page One Singapore","url":B+"/about/"},
      "primaryImageOfPage":{"@type":"ImageObject","url":og,"width":1200,"height":630},"datePublished":DATE,"dateModified":DATE})
    h,f=chrome(path)
    out=['<!doctype html>\n<html lang="en-SG">\n<head>\n  <meta charset="utf-8">\n',
     '  <script>if(/(^|\\.)pageonesingapore\\.com$/.test(location.hostname)&&(location.protocol==="http:"||location.hostname!=="pageonesingapore.com"))location.replace("https://pageonesingapore.com"+location.pathname+location.search+location.hash);</script>\n',
     '  <meta name="viewport" content="width=device-width, initial-scale=1">\n',
     f'  <title>{e(title)}</title>\n  <meta name="description" content="{e(desc)}">\n  <meta name="robots" content="index, follow, max-image-preview:large">\n  <link rel="canonical" href="{url}">\n',
     '''  <link rel="icon" href="/favicon.ico" sizes="48x48">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="icon" href="/favicon-48x48.png" type="image/png" sizes="48x48">
  <link rel="icon" href="/icon-192.png" type="image/png" sizes="192x192">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <link rel="manifest" href="/site.webmanifest">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Page One Singapore">
''',
     f'''  <meta property="og:title" content="{e(title)}">
  <meta property="og:description" content="{e(desc)}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{og}">
  <meta property="og:image:secure_url" content="{og}">
  <meta property="og:image:type" content="image/jpeg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{e(p['og_alt'])}">
  <meta property="og:locale" content="en_SG">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{e(title)}">
  <meta name="twitter:description" content="{e(desc)}">
  <meta name="twitter:image" content="{og}">
  <meta name="twitter:image:alt" content="{e(p['og_alt'])}">
  <meta name="theme-color" content="#060b18">
''',FONTS,'  <script>document.documentElement.classList.add("js");</script>\n',''.join(ld(x) for x in head_ld),
     '  <script type="application/ld+json">\n'+GRAPH+'\n  </script>\n\n',CSS,'</head>\n',h]
    # hero
    cr=' / '.join((f'<a href="{pp}">{e(n)}</a>' if pp else e(n)) for n,pp in crumbs)
    im=p['img']
    hero=f'''<main class="auto-page" id="main">
<section class="auto-hero">
<span aria-hidden="true" class="glow glow-1"></span>
<div class="wrap auto-hero-grid">
<div>
<p class="crumbs">{cr}</p>
<h1>{e(p['h1'])}</h1>
<p class="lead">{p['lead']}</p>
<div class="auto-ctas">
<a class="btn btn-wa" data-cta="whatsapp_hero" data-ref="hero" href="{wa(p['wa'],path,'hero')}" rel="noopener" target="_blank">WhatsApp Edwin</a>
<a class="btn btn-ghost" href="/free-website-check/">Check my website free</a>
</div>
<div aria-label="{e(p['strip_label'])}" class="dash-strip">{''.join(f'<span>{e(s)}</span>' for s in p['strip'])}</div>
</div>
<div>
<figure class="auto-photo">
<img alt="{e(im['alt'])}" decoding="async" fetchpriority="high" height="960" src="{im['src']}" width="720"/>
<span class="badge">{im['badge']}</span>
<figcaption>{im['cap']}</figcaption>
</figure>
<div class="gauge-row">{GRAD}{''.join(gauge(*g) for g in p['gauges'])}</div>
</div>
</div>
</section>
'''
    out.append(hero)
    alt=False
    star=p.get('star')
    if any('*' in g[1] for g in p['gauges']): assert star, p['path']
    for si,s in enumerate(p['sections']):
        body=s[1]
        if si==0 and star: body=f'<p class="auto-note reveal">* {star}, Google Search Console, 28 days 4 Nov to 1 Dec 2026. Average position is Google\'s own average across all times the site was shown.</p>\n'+body
        cls='section alt' if alt else 'section'; alt=not alt
        out.append(f'<section class="{cls}">\n<div class="wrap narrow">\n<h2 class="reveal">{e(s[0])}</h2>\n{body}\n</div>\n</section>\n')
    faq=''.join(f'<details><summary>{e(q)}</summary><p>{a}</p></details>\n' for q,a in p['faqs'])
    cls='section alt' if alt else 'section'
    out.append(f'<section class="{cls}">\n<div class="wrap narrow">\n<h2 class="reveal">{e(p["faq_h2"])}</h2>\n<div style="margin-top:24px">\n{faq}</div>\n</div>\n</section>\n')
    other=''
    if p['path'].count('/')==3:
        inds=[('car-workshop','Car workshops'),('car-detailing','Car detailing &amp; grooming'),('property-agent','Property agents'),('renovation-contractor','Interior design &amp; renovation'),('financial-adviser','Financial advisers &amp; insurance agents'),('cleaning-services','Cleaning services'),('aircon-servicing','Aircon servicing'),('tuition-centre','Tuition centres'),('plumber','Plumbers'),('pest-control','Pest control'),('beauty-salon','Beauty salons &amp; spas'),('home-bakery','Home bakeries'),('cafe','Cafes'),('nail-lash-studio','Nail &amp; lash studios'),('fitness-studio','Fitness studios &amp; personal trainers')]
        other='</p><p class="note reveal">Other industries: '+' · '.join(f'<a class="link" href="/industries/{s}/">{n}</a>' for s,n in inds if '/industries/'+s+'/'!=p['path'])
    out.append(f'<section class="section"><div class="wrap narrow"><p class="note reveal">{p["more"]}{other}</p></div></section>\n')
    out.append(f'''<section class="cta-band">
<div class="wrap">
<h2>{e(p['cta_h2'])}</h2>
<p>{e(p['cta_p'])}</p>
<div class="cta-row center">
<a class="btn btn-wa" data-cta="whatsapp_final" data-ref="final" href="{wa(p['wa'],path,'final')}" rel="noopener" target="_blank">WhatsApp Edwin</a>
<a class="btn btn-ghost" data-ref="final" href="tel:+6597856612">Call +65 9785 6612</a>
<a class="btn btn-ghost" href="/signup/">Sign up from S$100/month</a>
</div>
</div>
</section>
</main>
''')
    out.append(f)
    return ''.join(out)
