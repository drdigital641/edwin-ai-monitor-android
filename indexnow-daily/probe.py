# One-off probe (11 Dec 2026): does api.indexnow.org accept a POST from GitHub Actions egress?
import json,urllib.request,urllib.error
T=[('www.sggarage.com','adba3d204db0f9cd2fb386bf0cc497ce'),('aliciaongproperty.com','fd109038030b62a78adde288147a4516'),('jackygearbox.com','bae8ecc2b65d5772f8be703cd544d1bc')]
for ep in ['https://api.indexnow.org/indexnow','https://www.bing.com/indexnow']:
  for h,k in T[:2] if 'api' in ep else T[2:]:
    b=json.dumps({'host':h,'key':k,'keyLocation':f'https://{h}/{k}.txt','urlList':[f'https://{h}/',f'https://{h}/sitemap.xml']}).encode()
    try: st=urllib.request.urlopen(urllib.request.Request(ep,data=b,headers={'Content-Type':'application/json; charset=utf-8','User-Agent':'PageOneIndexNow/1.0'}),timeout=30).status
    except urllib.error.HTTPError as e: st=f'{e.code} {e.read()[:200]}'
    print(ep,h,st)
