import json, requests, re, time, html
UA={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36'}
seeds=["property agent website","real estate agent website singapore","seo for property agents","property agent marketing","new launch landing page","cea advertising guidelines","property agent personal branding",
"car detailing seo","car detailing website","car detailing marketing","ceramic coating marketing","mobile car grooming","car grooming business",
"interior design seo","interior designer website","interior design marketing","renovation leads","bto interior design","renovation contractor marketing",
"financial advisor website","financial adviser seo","insurance agent website","insurance agent marketing","financial advisor marketing","mas representative","financial adviser advertising guidelines"]
out={'suggest':{},'serp':{}}
s=requests.Session(); s.headers.update(UA)
for q in seeds:
    try:
        r=s.get('https://suggestqueries.google.com/complete/search',params={'client':'firefox','gl':'sg','hl':'en','q':q},timeout=15); out['suggest'][q]=r.json()[1]
    except Exception as e: out['suggest'][q]=str(e)
    time.sleep(0.5)
serpq=["real estate agent website singapore","seo for property agents singapore","property agent website cea guidelines","car detailing seo singapore","car detailing website singapore","interior design seo singapore","interior designer website singapore","renovation marketing singapore","financial advisor website singapore","financial adviser seo singapore","insurance agent website singapore","mas guidelines financial adviser website"]
for q in serpq:
    try:
        r=s.get('https://html.duckduckgo.com/html/',params={'q':q,'kl':'sg-en'},timeout=20)
        res=re.findall(r'class="result__a" href="([^"]+)"[^>]*>(.*?)</a>',r.text)
        out['serp'][q]=[[html.unescape(re.sub('<[^>]+>','',t)),u] for u,t in res[:10]]
    except Exception as e: out['serp'][q]=str(e)
    time.sleep(2)
json.dump(out,open('pageone-ind-1205/kw.json','w'),indent=1)
