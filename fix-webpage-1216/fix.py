import json,re,sys,html,hashlib,urllib.request,os
sys.path.insert(0,'/tmp/scan'); from scan import norm,nodes,get
MAP={'dannychuafinancial.com':('danny',''),'sofacaresg.com':('sofacare',''),'hybridworld.com.my':('hybridworld',''),'ecumats.my':('ecumats',''),
'aivs.sg':('pageone','preview/aivs/'),'batteryrescue.sg':('pageone','preview/battery-rescue/'),'planwithben.sg':('pageone','preview/benjamin-poon/'),
'cskatrading.com':('pageone','preview/cska-auto/'),'ieg-interior.com.sg':('pageone','preview/interior-empire/'),'jbstaycations.com':('pageone','preview/jb-staycation/'),
'klardetails.com.sg':('pageone','preview/klar-details/'),'newlaunches.ls2.com.sg':('pageone','preview/ls2/'),'mykar.my':('pageone','preview/dongfeng-jb/'),
'newzenwerkz.com.sg':('pageone','preview/new-zen-werkz/'),'rockyfitnessgym.com':('pageone','preview/rocky-ng/'),'starperformancemotor.com':('pageone','preview/star-performance/'),
'wrapstarautostyle.com':('pageone','preview/wrapstar/'),'89motorwerkz.com':('pageone','preview/89motorwerkz/'),
'carhubppf.my':('autoseo','preview/carhubppf/'),'gearboxmaster.my':('autoseo','preview/gearboxmaster/'),'khdieselfuelpump.my':('autoseo','preview/kh-diesel/'),
'mrsmartkey.com':('autoseo','preview/mrsmartkey/'),'protoolsgroup.my':('autoseo','preview/protoolsgroup/'),'quickautorepair.my':('autoseo','preview/quickautorepair/'),
'superrichauto.my':('autoseo','preview/superrichauto/'),'tnnauto.my':('autoseo','preview/tnnauto/'),'zxauto.my':('autoseo','preview/zxauto/'),
'gprocarservice.my':('autoseo','preview/gprocarservice/'),'mbddiagnosis.my':('autoseo','preview/mbddiagnosis/'),'europerformance.my':('autoseo','preview/europerformance/'),
'gwmotornparts.my':('autoseo','preview/gwmotornparts/'),'maysincarauto.my':('autoseo','preview/maysincarauto/'),'digitallockspecialist.my':('autoseo','preview/hrdigital/'),
'quickautorepair.my':('autoseo','preview/quickautorepair/')}
TYPES={'WebPage.name':('WebPage','name'),'Article.headline':('Article','headline'),'Breadcrumb.last':('ListItem','name')}
def enc_variants(v): return list(dict.fromkeys([json.dumps(v,ensure_ascii=False),json.dumps(v),json.dumps(v,ensure_ascii=False).replace('/','\\/'),json.dumps(v).replace('/','\\/')]))
def obj_spans(raw):
    # yield (start,end) of every {...} object, string-aware
    st=[];i=0;n=len(raw);out=[]
    while i<n:
        c=raw[i]
        if c=='"':
            j=i+1
            while raw[j]!='"':
                j+=2 if raw[j]=='\\' else 1
            i=j+1;continue
        if c=='{': st.append(i)
        elif c=='}': out.append((st.pop(),i+1))
        i+=1
    return out
def depth1(raw,a,b,pos):
    # True if pos is at nesting depth 1 inside object raw[a:b]
    d=0;i=a
    while i<pos:
        c=raw[i]
        if c=='"':
            j=i+1
            while raw[j]!='"':
                j+=2 if raw[j]=='\\' else 1
            i=j+1;continue
        if c in '{[': d+=1
        elif c in '}]': d-=1
        i+=1
    return d==1
def fix_block(raw,field,wrong,new):
    ty,key=TYPES[field]
    spans=obj_spans(raw)
    for e in enc_variants(wrong):
        for m in re.finditer(r'("%s"\s*:\s*)'%key+re.escape(e),raw):
            # innermost object containing m that has key at depth1
            cands=[(a,b) for a,b in spans if a<m.start()<b and depth1(raw,a,b,m.start())]
            if not cands: continue
            a,b=min(cands,key=lambda z:z[1]-z[0])
            body=raw[a:b]
            okty=False
            for t in re.finditer(r'"@type"\s*:\s*("([^"]+)"|\[[^\]]*\])',body):
                if depth1(raw,a,b,a+t.start()):
                    v=t.group(1)
                    okty = (ty in v) or (ty=='Article' and ('BlogPosting' in v or 'NewsArticle' in v))
            if not okty: continue
            ascii_mode = e==json.dumps(wrong) and e!=json.dumps(wrong,ensure_ascii=False)
            ne=json.dumps(new,ensure_ascii=ascii_mode)
            if '\\/' in e: ne=ne.replace('/','\\/')
            return raw[:m.start()]+m.group(1)+ne+raw[m.end():], 1
    return raw,0
def run(o,outroot):
    u=o['url']; d=re.match(r'https?://([^/]+)',u).group(1).replace('www.','')
    if d not in MAP: return {'url':u,'status':'skip-not-on-bridge'}
    site,prefix=MAP[d]
    req=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 (Linux; Android 14) PageCheck'})
    b=urllib.request.urlopen(req,timeout=30).read(); x=b.decode('utf-8')
    sha=hashlib.sha256(b).hexdigest()
    t=re.search(r'<title>(.*?)</title>',x,re.S); title=html.unescape(t.group(1).strip())
    h=re.search(r'<h1[^>]*>(.*?)</h1>',x,re.S); h1=html.unescape(re.sub(r'<[^>]+>','',h.group(1))).strip()
    h1=re.sub(r'\s+',' ',h1)
    changes=[]
    def repl(m):
        raw=m.group(2)
        for field,wrong,why in o['issues']:
            new= title if field=='WebPage.name' else h1
            raw2,n=fix_block(raw,field,wrong,new)
            if n: changes.append((field,wrong,new)); raw=raw2
        return m.group(1)+raw+m.group(3)
    y=re.sub(r'(<script[^>]*application/ld\+json[^>]*>)(.*?)(</script>)',repl,x,flags=re.S)
    if len(changes)!=len(o['issues']): return {'url':u,'status':'partial','changes':changes,'issues':o['issues']}
    for m in re.finditer(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>',y,re.S): json.loads(m.group(1))
    path=re.sub(r'^https?://[^/]+/','',u)
    if path=='' or path.endswith('/'): path+='index.html'
    elif not path.endswith('.html'): path+='/index.html' if not os.path.splitext(path)[1] else ''
    fp=os.path.join(outroot,site,prefix+path); os.makedirs(os.path.dirname(fp),exist_ok=True)
    open(fp,'wb').write(y.encode('utf-8'))
    return {'url':u,'status':'ok','site':site,'path':prefix+path,'live_sha':sha,'new_sha':hashlib.sha256(y.encode()).hexdigest(),'changes':changes,'difflen':len(y)-len(x)}
if __name__=='__main__':
    W=json.load(open('/tmp/scan/wrong_all.json')); res=[]
    for o in W:
        try: res.append(run(o,sys.argv[1]))
        except Exception as e: res.append({'url':o['url'],'status':'error '+str(e)[:80]})
    json.dump(res,open('/tmp/fix/plan.json','w'),ensure_ascii=False,indent=0)
    import collections; print(collections.Counter(r['status'] for r in res))
    for r in res:
        if r['status']!='ok': print(r['status'],r['url'])
