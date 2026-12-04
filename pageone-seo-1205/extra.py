import requests,re,json
o={}
for u in ['report.html','review.html','landing-page/','new-website/','dmts/','404.html','llms.txt']:
    r=requests.get('https://pageonesingapore.com/'+u,timeout=20,headers={'User-Agent':'Mozilla/5.0 PageOneAudit'})
    h=r.text
    o[u]={'s':r.status_code,'xrt':r.headers.get('x-robots-tag'),'robots':re.findall(r'<meta[^>]+name=["\']robots["\'][^>]*>',h,re.I),'title':re.findall(r'<title>(.*?)</title>',h,re.S)[:1],'canon':re.findall(r'<link[^>]+canonical[^>]*>',h)[:1],'len':len(h)}
json.dump(o,open('pageone-seo-1205/extra.json','w'),indent=1)
