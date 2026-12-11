import json,re,os
S='/tmp/live911'; slug='porsche-scheduled-service-what-to-ask'; tslug='pdk-servicing-warning-signs'
A=json.load(open('/tmp/content/article_pss.json'))
en=open(f'{S}/articles/{slug}/index.html').read()
lds=re.findall(r'<script type="application/ld\+json">.*?</script>',en,re.S)
art_ld=[x for x in lds if '"Article"' in x or '"FAQPage"' in x]
img='https://autoseo.my/preview/911garage/images/articles/'+slug+'.jpg'
for L in ('ms','zh'):
    a=A[L]; t=open(f'{S}/{L}/articles/{tslug}/index.html').read()
    t=t.replace(f'articles/{tslug}/',f'articles/{slug}/')
    t=re.sub(r'<title>.*?</title>',lambda m:'<title>'+a['title']+'</title>',t)
    for p in ('name="description"','property="og:description"'):
        t=re.sub(r'(<meta '+p+r' content=")[^"]*',lambda m:m.group(1)+a['description'].replace('"','&quot;'),t)
    t=re.sub(r'(<meta property="og:title" content=")[^"]*',lambda m:m.group(1)+a['title'],t)
    t=re.sub(r'(content=")https://autoseo.my/preview/911garage/assets/og.jpg',lambda m:m.group(1)+img,t)
    t=re.sub(r'<meta property="og:image:(width|height)"[^>]*>\n?','',t)
    # replace Article/FAQ ld with translated EN ones
    tl=[x for x in re.findall(r'<script type="application/ld\+json">.*?</script>',t,re.S) if '"Article"' in x or '"FAQPage"' in x]
    for x in tl: t=t.replace(x,'')
    new=[]
    for x in art_ld:
        y=x
        for k,v in sorted(a['jsonld_pairs'].items(),key=lambda kv:-len(kv[0])): y=y.replace(json.dumps(k)[1:-1],json.dumps(v,ensure_ascii=False)[1:-1])
        y=y.replace(f'/911garage/articles/{slug}/',f'/911garage/{L}/articles/{slug}/')
        new.append(y)
    t=t.replace('</head>','\n'.join(new)+'\n</head>')
    t=re.sub(r'<main.*?</main>',lambda m:a['main'],t,flags=re.S)
    os.makedirs(f'{S}/{L}/articles/{slug}',exist_ok=True)
    open(f'{S}/{L}/articles/{slug}/index.html','w').write(t)
    # hub card (text only)
    hp=f'{S}/{L}/articles/index.html'; h=open(hp).read()
    if slug not in h:
        card=f'<a href="/preview/911garage/{L}/articles/{slug}/"><b>{a["title"].replace(" | 911 GARAGE","")}</b><span>{a["description"]}</span></a>'
        h=h.replace('<div class="list-links">','<div class="list-links">'+card,1)
        open(hp+'.new','w').write(h)
print('ok')
