import json,re,sys,html,urllib.request,concurrent.futures as cf,xml.etree.ElementTree as ET
SINCE=sys.argv[1] if len(sys.argv)>1 else '2026-11-25'
OUT=sys.argv[2] if len(sys.argv)>2 else 'res.json'
doms=json.load(open('/tmp/audrepo/audit-2026-12-11/sites.json'))['live']
UA={'User-Agent':'Mozilla/5.0 (Linux; Android 14) PageCheck'}
def get(u,t=25):
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=t)
        return r.geturl(), r.read().decode('utf-8','replace')
    except Exception as e: return None, ''
ART=re.compile(r'/(articles?|guides?|insights|blog|news|tips|knowledge)/[^/]+/?$')
def urls_for(d):
    out=[];seen=set()
    def walk(sm,depth=0):
        if sm in seen or depth>2: return
        seen.add(sm); _,x=get(sm)
        if not x: return
        for m in re.finditer(r'<sitemap>.*?<loc>(.*?)</loc>',x,re.S): walk(html.unescape(m.group(1).strip()),depth+1)
        for m in re.finditer(r'<url>(.*?)</url>',x,re.S):
            b=m.group(1); loc=re.search(r'<loc>(.*?)</loc>',b); lm=re.search(r'<lastmod>(.*?)</lastmod>',b)
            if not loc: continue
            u=html.unescape(loc.group(1).strip()); l=lm.group(1)[:10] if lm else ''
            path=re.sub(r'^https?://[^/]+','',u)
            if ART.search(path):
                if l>=SINCE or not l: out.append((u,l))
    walk(f'https://{d}/sitemap.xml')
    return out
def norm(s): 
    s=html.unescape(re.sub(r'<[^>]+>','',s or '')).strip().lower()
    return re.sub(r'[\s\W_]+',' ',s).strip()
def nodes(o):
    if isinstance(o,list):
        for i in o: yield from nodes(i)
    elif isinstance(o,dict):
        yield o
        for k in ('@graph','mainEntityOfPage'):
            if k in o: yield from nodes(o[k])
def check(u):
    fu,x=get(u)
    if not x: return {'url':u,'err':'fetch'}
    t=re.search(r'<title>(.*?)</title>',x,re.S); h=re.search(r'<h1[^>]*>(.*?)</h1>',x,re.S)
    title=html.unescape(t.group(1).strip()) if t else ''; h1=html.unescape(re.sub(r'<[^>]+>','',h.group(1)).strip()) if h else ''
    wp=[];hl=[];bc=[]
    for m in re.finditer(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>',x,re.S):
        try: j=json.loads(m.group(1))
        except Exception: continue
        for n in nodes(j):
            ty=n.get('@type'); ty=ty if isinstance(ty,list) else [ty]
            if 'WebPage' in ty and n.get('name'): wp.append(n['name'])
            if any(z in ('Article','BlogPosting','NewsArticle') for z in ty) and n.get('headline'): hl.append(n['headline'])
            if 'BreadcrumbList' in ty:
                it=n.get('itemListElement') or []
                if it: 
                    last=it[-1]; nm=last.get('name') or (last.get('item') or {}).get('name') if isinstance(last.get('item'),dict) else last.get('name')
                    if nm: bc.append(nm)
    ref={norm(title),norm(h1)}
    def ok(v):
        nv=norm(v)
        return any(nv and r and (nv==r or nv in r or r in nv) for r in ref)
    bad=[('WebPage.name',v) for v in wp if not ok(v)]+[('Article.headline',v) for v in hl if not ok(v)]+[('Breadcrumb.last',v) for v in bc if not ok(v)]
    return {'url':u,'title':title,'h1':h1,'webpage':wp,'headline':hl,'crumb':bc,'bad':bad}
if __name__=='__main__':
    allu=[]
    with cf.ThreadPoolExecutor(16) as ex:
        for d,us in zip(doms,ex.map(urls_for,doms)):
            allu+= [(d,u,l) for u,l in us]
    print('urls',len(allu),file=sys.stderr)
    res=[]
    with cf.ThreadPoolExecutor(16) as ex:
        for (d,u,l),r in zip(allu,ex.map(lambda a:check(a[1]),allu)):
            r['site']=d;r['lastmod']=l;res.append(r)
    json.dump(res,open(OUT,'w'),ensure_ascii=False,indent=0)
    bad=[r for r in res if r.get('bad')]
    print('checked',len(res),'bad',len(bad),'fetchfail',sum(1 for r in res if r.get('err')),file=sys.stderr)
