import requests, json
out={}
for u in ["https://aliciaongproperty.com/areas/","https://www.sggarage.com/areas/","https://aliciaongproperty.com/sitemap.xml","https://aliciaongproperty.com/areas/?v=1205","https://www.sggarage.com/areas/?v=1205"]:
    r=requests.get(u,timeout=25,headers={"User-Agent":"Mozilla/5.0 (compatible; PageOneSiteAudit/1.0; GET-only)"})
    out[u]={"st":r.status_code,"len":len(r.text),"h":{k:v for k,v in r.headers.items() if k.lower() in ("server","cf-cache-status","age","cache-control","x-litespeed-cache","x-cache","last-modified","x-proxy-cache","x-served-by","etag")},"has_new":"Frequently" in r.text or "FAQPage" in r.text}
json.dump(out,open("thin-check-1205/headers.json","w"),indent=1)
