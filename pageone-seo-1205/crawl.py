import json, re, time, requests, xml.etree.ElementTree as ET
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse
B='https://pageonesingapore.com'
UA={'User-Agent':'Mozilla/5.0 (compatible; PageOneAudit/1.0)'}
out={'pages':{},'redirects':{},'robots':'','psi':{}}
s=requests.Session(); s.headers.update(UA)
for u in ['http://pageonesingapore.com/','https://www.pageonesingapore.com/','http://www.pageonesingapore.com/pricing','https://pageonesingapore.com/pricing','https://pageonesingapore.com/index.html','https://pageonesingapore.com/articles/affordable-seo-services-singapore/','https://pageonesingapore.com/report.html','https://pageonesingapore.com/review.html','https://pageonesingapore.com/landing-page/','https://pageonesingapore.com/new-website/','https://pageonesingapore.com/dmts/','https://pageonesingapore.com/nope-404-test/']:
    try:
        r=s.get(u,allow_redirects=False,timeout=20); out['redirects'][u]=[r.status_code,r.headers.get('location'),r.headers.get('x-robots-tag')]
    except Exception as e: out['redirects'][u]=[str(e)]
out['robots']=s.get(B+'/robots.txt',timeout=20).text
sm=s.get(B+'/sitemap.xml',timeout=20).text; out['sitemap']=sm
locs=re.findall(r'<loc>(.*?)</loc>',sm)
class P(HTMLParser):
    def __init__(s2):
        super().__init__(); s2.t='';s2.intitle=False;s2.meta={};s2.links=[];s2.h1=[];s2.inh1=False;s2.h=[];s2.ld=[];s2.inld=False;s2.cur='';s2.canon=None;s2.text=[];s2.skip=0;s2.imgs=[];s2.hreflang=[]
    def handle_starttag(s2,tag,a):
        a=dict(a)
        if tag=='title': s2.intitle=True
        if tag=='meta':
            k=a.get('name') or a.get('property')
            if k: s2.meta[k.lower()]=a.get('content')
        if tag=='link' and a.get('rel')=='canonical': s2.canon=a.get('href')
        if tag=='link' and a.get('rel')=='alternate' and a.get('hreflang'): s2.hreflang.append(a.get('hreflang'))
        if tag=='a' and a.get('href'): s2.links.append(a['href'])
        if tag=='h1': s2.inh1=True; s2.cur=''
        if tag=='script' and a.get('type')=='application/ld+json': s2.inld=True; s2.cur=''
        if tag in('script','style','noscript'): s2.skip+=1
        if tag=='img': s2.imgs.append([a.get('src'),a.get('alt'),a.get('loading'),a.get('width')])
    def handle_endtag(s2,tag):
        if tag=='title': s2.intitle=False
        if tag=='h1': s2.inh1=False; s2.h1.append(s2.cur.strip())
        if tag=='script' and s2.inld: s2.inld=False; s2.ld.append(s2.cur)
        if tag in('script','style','noscript'): s2.skip-=1
    def handle_data(s2,d):
        if s2.intitle: s2.t+=d
        if s2.inh1 or s2.inld: s2.cur+=d
        if not s2.skip: s2.text.append(d)
def types(o,acc):
    if isinstance(o,dict):
        t=o.get('@type');
        if t: acc.append(t if isinstance(t,str) else ','.join(t))
        for v in o.values(): types(v,acc)
    elif isinstance(o,list):
        for v in o: types(v,acc)
urls=set(locs)
for extra in ['/','/pricing/','/about/','/contact/','/signup/','/results/','/clients/','/articles/','/industries/','/automotive-seo-singapore/']: urls.add(B+extra)
for u in sorted(urls):
    if '/preview/' in u: continue
    try:
        t0=time.time(); r=s.get(u,timeout=30); dt=time.time()-t0
        p=P(); p.feed(r.text)
        ld=[];bad=0
        for x in p.ld:
            try: types(json.loads(x),ld)
            except Exception: bad+=1
        words=len(re.findall(r'\w+',' '.join(p.text)))
        inl=sorted(set(urljoin(u,l).split('#')[0] for l in p.links if urlparse(urljoin(u,l)).netloc in('pageonesingapore.com','')))
        out['pages'][u]={'status':r.status_code,'final':r.url,'ms':int(dt*1000),'bytes':len(r.content),'title':p.t.strip(),'desc':p.meta.get('description'),'robots':p.meta.get('robots'),'xrt':r.headers.get('x-robots-tag'),'canon':p.canon,'h1':p.h1,'ld':ld,'ldbad':bad,'words':words,'links':inl,'og':p.meta.get('og:image'),'imgs':p.imgs[:40],'cache':r.headers.get('cache-control'),'enc':r.headers.get('content-encoding')}
    except Exception as e: out['pages'][u]={'err':str(e)}
for strat in ['mobile']:
  for u in [B+'/',B+'/affordable-seo-services-singapore/']:
    try:
        r=requests.get('https://www.googleapis.com/pagespeedonline/v5/runPagespeed',params={'url':u,'strategy':strat,'category':'performance'},timeout=120).json()
        lh=r.get('lighthouseResult',{}); a=lh.get('audits',{})
        out['psi'][u]={'score':lh.get('categories',{}).get('performance',{}).get('score'),**{k:a.get(k,{}).get('displayValue') for k in ['largest-contentful-paint','cumulative-layout-shift','total-blocking-time','first-contentful-paint','speed-index','server-response-time','render-blocking-resources','unused-css-rules','unused-javascript','uses-text-compression','modern-image-formats','uses-long-cache-ttl']},'err':r.get('error',{}).get('message')}
    except Exception as e: out['psi'][u]={'err':str(e)}
json.dump(out,open('pageone-seo-1205/out.json','w'),indent=1)
print(len(out['pages']))
