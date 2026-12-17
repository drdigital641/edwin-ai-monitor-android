import json, re, sys, requests
from html.parser import HTMLParser
B="https://pageonesingapore.com/"
P=["seo-aeo-geo-singapore/","pricing/","results/","articles/seo-agency-vs-monthly-subscription-singapore/","articles/carousell-seller-need-website-singapore/","articles/what-happens-instagram-business-account-banned-singapore/","articles/how-to-get-new-business-on-google-singapore/"]
UA={"User-Agent":"Mozilla/5.0 (compatible; PageOneCheck/1.0)"}
out={}
css=""
for c in ["styles.css","assets/p1r.css"]:
    try: css+=requests.get(B+c,headers=UA,timeout=30).text
    except Exception as e: pass
out["css_has_article_cta"]=".article-cta" in css
for p in P:
    r=requests.get(B+p+"?v=1217",headers=UA,timeout=30); h=r.text; d={"status":r.status_code}
    blocks=re.findall(r'<script type="application/ld\+json">(.*?)</script>',h,re.S); ok=0; errs=[]; faqs=0
    for b in blocks:
        try:
            j=json.loads(b); ok+=1
            for n in ([j] + j.get("@graph",[]) if isinstance(j,dict) else []):
                if isinstance(n,dict) and n.get("@type")=="FAQPage": faqs+=len(n.get("mainEntity",[]))
        except Exception as e: errs.append(str(e)[:80])
    d["jsonld_ok"]=ok; d["jsonld_err"]=errs; d["faq_schema_q"]=faqs
    d["visible_details"]=h.count("<details><summary>")+h.count("<details>\n<summary>")
    d["wa_1217"]=h.count('data-ref="wa_s1217_faq"')
    body=re.sub(r"<(script|style|header|footer|nav)[\s\S]*?</\1>"," ",h); body=re.sub(r"<[^>]+>"," ",body)
    d["words"]=len(body.split())
    d["inline_style_new"]=len(re.findall(r'style="',h))
    d["h1"]=len(re.findall(r"<h1",h)); d["dateModified_1217"]="2026-12-17" in h
    out[p]=d
r=requests.get(B+"llms.txt",headers=UA,timeout=30); out["llms_quick"]="## Quick answers" in r.text
# 390px render
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    br=pw.chromium.launch(); pg=br.new_page(viewport={"width":390,"height":844})
    for p in P:
        pg.goto(B+p+"?v=1217",wait_until="networkidle")
        sw=pg.evaluate("document.documentElement.scrollWidth")
        el=pg.query_selector('[data-ref="wa_s1217_faq"]'); box=None
        if el:
            el.scroll_into_view_if_needed(); box=el.bounding_box()
            pg.screenshot(path="pageone-seo-1217/shot-"+p.strip("/").replace("/","_")+".png")
        out[p]["sw390"]=sw; out[p]["cta_box"]=box
    br.close()
json.dump(out,open("pageone-seo-1217/out.json","w"),indent=1)
print(json.dumps(out,indent=1))
