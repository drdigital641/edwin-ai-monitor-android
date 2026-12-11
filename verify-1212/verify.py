import requests, re, json, time
from urllib.parse import urljoin, urlparse
S=requests.Session(); S.headers["User-Agent"]="Mozilla/5.0 (compatible; PageOneSiteAudit/1.2; GET-only)"
out={}
def g(u, **k):
    time.sleep(0.4)
    try:
        r=S.get(u, timeout=40, **k); r.encoding='utf-8'; return r
    except Exception as e: return e
def chain(u):
    try:
        r=S.get(u, timeout=30, allow_redirects=False); hops=[(u,r.status_code,r.headers.get('location'))]
        for _ in range(6):
            if r.status_code not in (301,302,307,308): break
            u=urljoin(u,r.headers['location']); r=S.get(u,timeout=30,allow_redirects=False); hops.append((u,r.status_code,r.headers.get('location')))
        return hops
    except Exception as e: return str(e)
# 1 danny redirect behaviour
d={}
for p in ["/financial-planning-bishan","/financial-planning-bishan/","/insights/how-to-verify-a-financial-consultant-singapore","/insights/how-to-verify-a-financial-consultant-singapore/","/areas","/areas/"]:
    d[p]=chain("https://dannychuafinancial.com"+p)
h=g("https://dannychuafinancial.com/")
if not isinstance(h,Exception): d["home_hrefs_sample"]=sorted(set(re.findall(r'href="(/[^"#?]*)"',h.text)))[:40]
out["danny"]=d
# 2 images
im={}
for u in ["https://i.ibb.co/dZmJxTh/edwin-hero.jpg","https://i.ibb.co/HTFyHRmH/1000592243.jpg","https://gprocarservice.my/media/img/job-altis-960.jpg","https://gprocarservice.my/media/img/job-odyssey-960.jpg"]:
    r=g(u); im[u]=[getattr(r,'status_code',str(r)), getattr(r,'headers',{}).get('content-type') if not isinstance(r,Exception) else None]
r=g("https://sg1-cdn.pgimgs.com/listing/500116422/UPHO.159538324.V550/Sky-Green-Macpherson-Potong-Pasir-Singapore.jpg", headers={"Referer":"https://aliciaongproperty.com/"}); im["pgimgs_with_referer"]=getattr(r,'status_code',str(r))
out["images"]=im
# 3 pages that reference them
refs={}
for site,needle in [("https://www.sggarage.com/sitemap.xml","i.ibb.co"),("https://aliciaongproperty.com/sitemap.xml","pgimgs.com"),("https://gprocarservice.my/sitemap.xml","job-altis-960"),("https://donutgrandhome.com/sitemap.xml","/areas/wongamat")]:
    sm=g(site); locs=re.findall(r"<loc>([^<]+)</loc>",sm.text) if not isinstance(sm,Exception) else []
    hits=[]; 
    for u in locs[:80]:
        r=g(u)
        if not isinstance(r,Exception) and needle in r.text: hits.append(u)
    refs[site]={"checked":min(len(locs),80),"total":len(locs),"hits":len(hits),"examples":hits[:6]}
out["refs"]=refs
# 4 FAQ match utf-8
def ld_q(html):
    qs=[]
    for b in re.findall(r'<script[^>]*ld\+json[^>]*>(.*?)</script>',html,re.S|re.I):
        try: j=json.loads(b)
        except Exception: continue
        def walk(x):
            if isinstance(x,dict):
                if x.get("@type")=="Question": qs.append(x.get("name"))
                for v in x.values(): walk(v)
            elif isinstance(x,list):
                for v in x: walk(v)
        walk(j)
    return qs
def vis(html):
    return [re.sub(r"<[^>]+>|\s+"," ",q).strip() for q in re.findall(r"<(?:h[2-4]|summary|dt|button)\b[^>]*>(.*?)</(?:h[2-4]|summary|dt|button)>",html,re.I|re.S)]
fq={}
for u in ["https://contiexpert.sg/when-does-automatic-gearbox-need-atf-service-singapore/","https://contiexpert.sg/how-to-choose-bmw-workshop-singapore/","https://jayvenang.sg/articles/gls-site-new-launch-how-to-read-a-gls-listing-singapore/","https://www.cleanicdetailing.com/subaru-interior-cleaning-fumigation-singapore/","https://sgcarworkshop.sg/workshops/sim-huat-tyre-battery/","https://mrsmartkey.com/zh/transponder-key/","https://apcar.com.my/zh/brands/mercedes-benz/","https://planwithben.sg/zh/funeral-help/","https://cchautomotive.my/zh/services/engine-gearbox-repair/","https://sgcaraccident.sg/zh/","https://digitallockspecialist.my/zh/warranty-service/","https://zxauto.my/zh/faq/","https://ktech.my/zh/services/","https://urbanecosolutions.com/zh/articles/sg-eco-fund-sprout-schools-indoor-hydroponics-31-dec-2026/"]:
    r=g(u)
    if isinstance(r,Exception): fq[u]=str(r); continue
    q=ld_q(r.text); v=vis(r.text); txt=re.sub(r"<[^>]+>"," ",r.text)
    fq[u]={"ld":q[:6],"ld_in_text":sum(1 for x in q if x and x[:25] in txt),"vis":[x for x in v if x][:12],"charset_hdr":r.headers.get("content-type")}
out["faq"]=fq
# 5 word counts of newest articles on sites flagged for new thin pages
def words(html):
    b=re.sub(r"(?is)<(script|style|noscript|svg|header|nav|footer)\b.*?</\1>"," ",html); t=re.sub(r"<[^>]+>"," ",b)
    cjk=len(re.findall(r"[一-鿿]",t)); return len(re.sub(r"[一-鿿]"," ",t).split())+cjk//2
wc={}
for site in ["digitallockspecialist.my","gprocarservice.my","ktech.my","zats.my","jktransmissionspecialist.com","newlaunches.ls2.com.sg","carhubppf.my","europerformance.my","protoolsgroup.my","quickautorepair.my","gearboxmaster.my","mbddiagnosis.my"]:
    sm=g(f"https://{site}/sitemap.xml")
    if isinstance(sm,Exception): wc[site]=str(sm); continue
    ent=re.findall(r"<url>\s*<loc>([^<]+)</loc>\s*(?:<lastmod>([^<]*)</lastmod>)?",sm.text)
    fresh=sorted([(lm,u) for u,lm in ent if lm[:10]>="2026-12-10" and "/zh/" not in u and "/ms/" not in u],reverse=True)[:15]
    res=[]
    for lm,u in fresh:
        r=g(u)
        if isinstance(r,Exception): continue
        rob=re.search(r'name="robots" content="([^"]+)"',r.text)
        res.append([urlparse(u).path,lm[:10],words(r.text),rob.group(1) if rob else ""])
    wc[site]={"fresh_total":len([1 for u,lm in ent if lm[:10]>="2026-12-10"]),"en_checked":res}
out["words"]=wc
json.dump(out,open("verify-1212/out.json","w"),indent=1,ensure_ascii=False)
