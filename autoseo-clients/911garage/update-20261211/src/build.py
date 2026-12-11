import re, json, os, shutil, glob, hashlib, urllib.parse, html
SRC='/tmp/live911'; OUT='/tmp/out911'; C='/tmp/content'
shutil.rmtree(OUT, ignore_errors=True); shutil.copytree(SRC, OUT)
V_OLD='20261114a'; V_NEW='20261211a'
P='/preview/911garage/'
maps={'en':json.load(open(C+'/en_map.json')),'ms':json.load(open(C+'/ms_map.json')),'zh':json.load(open(C+'/zh_map.json'))}
UI={'en':{'__BTN_WA__':'WhatsApp 019-866 3162','__BTN_CALL__':'Call 019-866 3162','__HOURS_LABEL__':'Hours',
 '__HOURS_HTML__':'Monday to Friday 9:00am to 6:00pm<br>Saturday 9:00am to 3:00pm<br>Sunday closed',
 '__FOOTER_LINE__':'WhatsApp or call 019-866 3162. Mon to Fri 9am to 6pm, Sat 9am to 3pm, Sun closed.',
 '__PHOTO_ALT__':'911 GARAGE shopfront at Jalan Bistari 17, Taman Industri Jaya, Skudai','__PHOTO_CAP__':'Photo from the workshop’s Google listing'}}
fx=json.load(open(C+'/fix_map.json'))
for L in ('ms','zh'): maps[L].update({k:v for k,v in fx.items()})
maps['en']['If you are unsure, describe the symptoms when the WhatsApp number is published.']='If you are unsure, describe the symptoms by WhatsApp to 019-866 3162.'
for L in ('ms','zh'): UI[L]={k:maps[L].pop(k) for k in list(maps[L]) if k.startswith('__')}
WATXT={'en':"Hi 911 GARAGE, I'd like to ask about my Porsche.",'ms':"Hai 911 GARAGE, saya ingin bertanya tentang Porsche saya.",'zh':"您好 911 GARAGE，我想咨询我的保时捷。"}
def wa(L): return 'https://wa.me/60198663162?text='+urllib.parse.quote(WATXT[L])
TEL='tel:+60198663162'
def lang(rel): return 'ms' if rel.startswith('ms/') else 'zh' if rel.startswith('zh/') else 'en'
def frag(rel):
    key=rel.replace('/index.html','').replace('index.html','')
    L=lang(key); key=key[3:] if L!='en' else key
    if key=='': return None
    f=f'{C}/{L}/{key.replace("/","__")}.html'
    return open(f).read() if os.path.exists(f) else None
def ctas(L,ref):
    u=UI[L]; e=lambda s: html.escape(s,quote=True)
    return (f'<a class="btn btn-pri" href="{e(wa(L))}" data-ref="{ref}">{u["__BTN_WA__"]}</a> '
            f'<a class="btn btn-ghost" href="{TEL}" data-ref="{ref}-call">{u["__BTN_CALL__"]}</a>')
def photo(L,cls='photo'):
    u=UI[L]
    return (f'<figure class="{cls}"><picture><source type="image/webp" srcset="{P}assets/shopfront.webp?v={V_NEW}">'
            f'<img src="{P}assets/shopfront.jpg?v={V_NEW}" width="960" height="1280" alt="{u["__PHOTO_ALT__"]}" loading="lazy" decoding="async"></picture>'
            f'<figcaption>{u["__PHOTO_CAP__"]}</figcaption></figure>')
HOURS_SPEC=[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"09:00","closes":"18:00"},
            {"@type":"OpeningHoursSpecification","dayOfWeek":"Saturday","opens":"09:00","closes":"15:00"}]
def fix_jsonld(s):
    def rep(m):
        try: d=json.loads(m.group(1))
        except Exception: return m.group(0)
        def walk(o):
            if isinstance(o,dict):
                t=o.get('@type'); ts=t if isinstance(t,list) else [t]
                if 'AutoRepair' in ts or 'LocalBusiness' in ts:
                    o['telephone']='+60 19-866 3162'; o['openingHoursSpecification']=HOURS_SPEC
                    o['image']=list(dict.fromkeys(([o['image']] if isinstance(o.get('image'),str) else o.get('image',[]))+['https://autoseo.my'+P+'assets/shopfront.jpg']))
                    o['geo']={"@type":"GeoCoordinates","latitude":1.4974897,"longitude":103.644683}
                for v in o.values(): walk(v)
            elif isinstance(o,list):
                for v in o: walk(v)
        walk(d)
        return '<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False)+'</script>'
    return re.sub(r'<script type="application/ld\+json">(.*?)</script>',rep,s,flags=re.S)
report=[]
for f in sorted(glob.glob(OUT+'/**/index.html',recursive=True)):
    rel=os.path.relpath(f,OUT); L=lang(rel); s=open(f,encoding='utf-8').read(); s0=s
    if os.path.exists(f+'.new'): s=open(f+'.new').read(); os.remove(f+'.new')
    if rel=='articles/porsche-scheduled-service-what-to-ask/index.html':
        u='https://autoseo.my/preview/911garage/'; sl='articles/porsche-scheduled-service-what-to-ask/'
        s=s.replace(f'<link rel="alternate" hreflang="en" href="{u}{sl}">', f'<link rel="alternate" hreflang="en" href="{u}{sl}"><link rel="alternate" hreflang="ms" href="{u}ms/{sl}"><link rel="alternate" hreflang="zh-Hans" href="{u}zh/{sl}">')
        s=s.replace('href="/preview/911garage/ms/articles/" hreflang="ms"','href="/preview/911garage/ms/'+sl+'" hreflang="ms"').replace('href="/preview/911garage/zh/articles/" hreflang="zh-Hans"','href="/preview/911garage/zh/'+sl+'" hreflang="zh-Hans"')
    s=s.replace(V_OLD,V_NEW)
    # thin page bodies
    fr=frag(rel); key=rel[:-len('index.html')]; base=key[3:] if L!='en' else key
    if fr:
        cta='<p class="cta-row">'+ctas(L,'page-cta')+'</p>'
        if base.startswith('services/') and base!='services/' or base=='about/':
            s,n=re.subn(r'<div class="prose">.*?</div>\s*(?=<figure)', lambda m: '<div>'+fr+cta+'</div>\n    ', s, count=1, flags=re.S)
            if base=='about/':
                s=re.sub(r'<figure class="ill sq">.*?</figure>', lambda m: photo(L), s, count=1, flags=re.S)
        elif base=='porsche-service-skudai/':
            s,n=re.subn(r'<div class="prose">.*?</div>\s*(?=<div class="facts">)', lambda m: fr+cta+'\n  ', s, count=1, flags=re.S)
        elif base=='contact/':
            s,n=re.subn(r'(?=<div class="map-wrap">)', lambda m: '<div class="split">'+'<div>'+fr+cta+'</div>'+photo(L)+'</div>\n  ', s, count=1)
        elif base in ('services/','articles/'):
            s,n=re.subn(r'(?=<p class="note" id="whatsapp">)', lambda m: fr+'\n  ', s, count=1)
        else: n=0
        report.append((rel,'frag',n))
    # footer
    s=re.sub(r'(<div class="k">WhatsApp</div>\s*<p>)[^<]*(</p>)', lambda m: m.group(1)+f'<a href="{html.escape(wa(L))}" data-ref="footer">WhatsApp 019-866 3162</a> · <a href="{TEL}" data-ref="footer-call">{UI[L]["__BTN_CALL__"]}</a><br>'+UI[L]['__HOURS_HTML__']+m.group(2), s)
    # extra visit notes
    xf=f'{C}/extra/{L}/{base.strip("/").replace("/","__")}.html'
    if base and os.path.exists(xf):
        s,nx=re.subn(r'(\n  </div>\n</div></section></main>)', lambda m: '\n  </div>\n'+open(xf).read()+'\n</div></section></main>', s, count=1); report.append((rel,'extra',nx))
    # string maps
    for old,new in maps[L].items():
        if old.startswith('META:'):
            o=old[5:]; s=s.replace('content="'+o+'"','content="'+new+'"')
        else: s=s.replace(old,new)
    # pending buttons
    s=re.sub(r'(<div class="drawer".*?)<a class="btn btn-pri btn-pending "[^>]*>[^<]*</a>', lambda m: m.group(1)+ctas(L,'nav'), s, count=1, flags=re.S)
    s=re.sub(r'<a class="btn btn-pri btn-pending "[^>]*>[^<]*</a>', lambda m: ctas(L,'page-cta'), s)
    s=s.replace('<div class="hero-cta">'+ctas(L,'page-cta'), '<div class="hero-cta">'+ctas(L,'hero'))
    # facts whatsapp + hours rows
    s=re.sub(r'(<div id="whatsapp"><span class="l">WhatsApp</span><span class="v">).*?(</span></div>)', lambda m: m.group(1)+f'<a href="{html.escape(wa(L))}" data-ref="contact-facts">019-866 3162</a> · <a href="{TEL}" data-ref="contact-facts-call">{UI[L]["__BTN_CALL__"]}</a>'+m.group(2), s, flags=re.S)
    s=re.sub(r'(<div><span class="l">WhatsApp</span><span class="v">)[^<]*(<a href="[^"]*contact/#whatsapp">[^<]*</a>[^<]*)?(</span></div>)', lambda m: m.group(1)+f'<a href="{html.escape(wa(L))}" data-ref="facts">019-866 3162</a> · <a href="{TEL}" data-ref="facts-call">{UI[L]["__BTN_CALL__"]}</a>'+m.group(3), s)
    # home: real photo instead of the workshop illustration
    if base=='':
        s=re.sub(r'<section class="sec light" id="workshop">.*?</section>', lambda m: '<section class="sec light" id="workshop"><div class="wrap">'+photo(L,'photo wide-photo')+'</div></section>', s, count=1, flags=re.S)
    s=fix_jsonld(s)
    # tracker
    if 'p1-cta.js' not in s: s=s.replace('</body>','<script src="'+P+'p1-cta.js?v=__CTAV__" defer></script>\n</body>')
    if s!=s0: open(f,'w',encoding='utf-8').write(s)
for r in report: print(r)
