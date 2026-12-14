import json, re, os, urllib.request, xml.etree.ElementTree as ET
from playwright.sync_api import sync_playwright
O='verify-1214/out'; os.makedirs(O+'/shots', exist_ok=True)
urls=[u.strip() for u in open('verify-1214/urls.txt') if u.strip()]
UA='Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1'
UAD='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36'
def get(u):
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':UAD,'Accept':'text/html,*/*'}),timeout=30)
        return r.status, r.read().decode('utf-8','replace')
    except urllib.error.HTTPError as e: return e.code, ''
    except Exception as e: return 0, str(e)[:100]
rep={}
# 1. Jacky: names on every sitemap page
st,sm=get('https://jackygearbox.com/sitemap.xml')
locs=re.findall(r'<loc>([^<]+)</loc>',sm)
hits=[]
for u in locs:
    s,h=get(u)
    for n in ['Ulysses','Alvin Lee','Ulysses Wang']:
        if n in h: hits.append((u,n))
rep['jacky_pages_checked']=len(locs); rep['jacky_name_hits']=hits
s,h=get('https://jackygearbox.com/'); rep['jacky_home_google_review_cites']=h.count('<cite>Google review</cite>')
# 2. cleanic readme status
rep['cleanic_readme_status']=get('https://cleanicdetailing.com/readme.html')[0]
# 15 bba iframe gone
for p in ['contact/','ms/contact/','zh/contact/']:
    s,h=get('https://bbaeurocar.my/'+p); rep['bba_'+p]={'status':s,'iframe':'<iframe' in h,'directions':'maps/dir/' in h}
s,h=get('https://commercialfitout.sg/contact/'); rep['fitout_contact']={'tel':'tel:+6591675289' in h,'og_own':'commercialfitout.sg/share/og-rc.jpg' in h,'twitter_img':'twitter:image' in h}
for p in ['','about/','articles/']:
    s,h=get('https://hybridworld.com.my/'+p); rep['hw_'+p]={'status':s,'chat':'p1-chat.js' in h}
JS="""()=>({overflow:document.documentElement.scrollWidth>window.innerWidth+2,sw:document.documentElement.scrollWidth,
 broken:Array.from(document.images).filter(i=>i.complete&&i.naturalWidth===0&&i.currentSrc).map(i=>i.currentSrc.slice(0,120)),
 small_taps:Array.from(document.querySelectorAll('a.btn,button')).filter(e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0&&r.height<40}).length,
 title:document.title})"""
res=[]
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,h_,ua in [(390,844,UA),(1280,800,UAD)]:
        ctx=b.new_context(viewport={'width':w,'height':h_},device_scale_factor=1,user_agent=ua); pg=ctx.new_page()
        for i,u in enumerate(urls):
            r={'url':u,'w':w}
            try:
                resp=pg.goto(u,wait_until='load',timeout=45000); r['status']=resp.status if resp else None
                try: pg.wait_for_load_state('networkidle',timeout=8000)
                except Exception: pass
                r.update(pg.evaluate(JS))
                if 'bbaeurocar' in u or 'commercialfitout.sg/contact' in u:
                    el=pg.query_selector('a[data-ref=contact-directions], a[href^="tel:+6591675289"]')
                    if el: el.scroll_into_view_if_needed(); pg.wait_for_timeout(300)
                pg.screenshot(path=f'{O}/shots/{w}-{i:02d}.jpg',type='jpeg',quality=55)
            except Exception as e: r['error']=str(e)[:150]
            res.append(r); print(r,flush=True)
        ctx.close()
    b.close()
rep['pages']=res
json.dump(rep,open(O+'/results.json','w'),indent=1,ensure_ascii=False)
