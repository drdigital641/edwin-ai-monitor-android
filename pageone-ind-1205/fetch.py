import os, requests, json, re
UA={'User-Agent':'Mozilla/5.0 (compatible; PageOneAudit/1.0)'}
B='https://pageonesingapore.com'
paths=['/automotive-seo-singapore/','/automotive-seo-singapore/case-studies/','/automotive-seo-singapore/accident-repair-spray-painting/','/industries/','/industries/property-agent/','/industries/car-detailing/','/industries/renovation-contractor/','/results/','/clients/','/pricing/','/sitemap.xml','/llms.txt']
ext=['https://aliciaongproperty.com/','https://jayvenang.sg/','https://lilianproperties.com/','https://newlaunches.ls2.com.sg/','https://cleanicdetailing.com/','https://klardetails.com.sg/','https://maisoninteriordesign.sg/','https://ieg-interior.com.sg/','https://dannychuafinancial.com/','https://planwithben.sg/']
os.makedirs('pageone-ind-1205/raw',exist_ok=True)
idx={}
s=requests.Session(); s.headers.update(UA)
def save(u):
    try:
        r=s.get(u,timeout=30)
        fn=re.sub(r'[^a-z0-9]+','_',u.lower()).strip('_')[:90]+('.txt' if u.endswith(('.xml','.txt')) else '.html')
        open('pageone-ind-1205/raw/'+fn,'w').write(r.text); idx[u]=[r.status_code,r.url,fn]
        return r.text
    except Exception as e: idx[u]=[str(e)]; return ''
for p in paths:
    t=save(B+p)
    if p=='/automotive-seo-singapore/':
        for c in re.findall(r'href="([^"]+\.(?:css|js)[^"]*)"|src="([^"]+\.js[^"]*)"',t):
            c=c[0] or c[1]
            if c.startswith('/'): save(B+c.split('?')[0])
for u in ext: save(u)
json.dump(idx,open('pageone-ind-1205/raw/index.json','w'),indent=1)
