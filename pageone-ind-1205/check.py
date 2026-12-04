import json, re, requests
B='https://pageonesingapore.com'
P=['/industries/','/industries/property-agent/','/industries/property-agent/website/','/industries/property-agent/new-launch-pages/','/industries/property-agent/cea-advertising-guidelines-website/','/industries/car-detailing/','/industries/car-detailing/website/','/industries/car-detailing/mobile-car-grooming/','/industries/car-detailing/coating-seo/','/industries/renovation-contractor/','/industries/renovation-contractor/interior-designer-website/','/industries/renovation-contractor/bto-project-pages/','/industries/renovation-contractor/renovation-leads/','/industries/financial-adviser/','/industries/financial-adviser/website/','/industries/financial-adviser/mas-digital-advertising-guidelines/','/industries/financial-adviser/insurance-agent-marketing/']
s=requests.Session(); s.headers['User-Agent']='Mozilla/5.0 (compatible; PageOneAudit/1.0)'
out={}
for p in P:
    r=s.get(B+p,timeout=30); t=r.text
    ld=[];bad=0
    for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>',t,re.S):
        try: o=json.loads(x); ld.append(o.get('@type') or 'graph')
        except Exception: bad+=1
    imgs=re.findall(r'(?:src|content)="(https?://pageonesingapore\.com/images/industries/[^"]+|/images/industries/[^"]+)"',t)
    ist={}
    for i in set(imgs):
        u=i if i.startswith('http') else B+i
        ri=s.get(u,timeout=30); ist[i]=[ri.status_code,ri.headers.get('content-type')]
    out[p]={'status':r.status_code,'title':(re.search(r'<title>(.*?)</title>',t) or [None,None])[1],'canon':(re.search(r'rel="canonical" href="([^"]+)"',t) or [None,None])[1],'h1':len(re.findall('<h1',t)),'ld':ld,'ldbad':bad,'cta':len(re.findall('data-cta=',t)),'imgs':ist}
sm=s.get(B+'/sitemap.xml').text; out['sitemap_count']=sm.count('<loc>'); out['sitemap_has']=[p for p in P if B+p in sm]
out['llms_ok']='Industry SEO clusters' in s.get(B+'/llms.txt').text
json.dump(out,open('pageone-ind-1205/check.json','w'),indent=1)
