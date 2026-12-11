import requests, re, json, time, html
S=requests.Session(); S.headers["User-Agent"]="Mozilla/5.0 (compatible; PageOneSiteAudit/1.3; GET-only)"
U=["https://www.sggarage.com/articles/car-aircon-servicing-cost-singapore.html",
"https://www.sggarage.com/articles/battery-service-walk-in-ang-mo-kio.html",
"https://www.sggarage.com/articles/car-aircon-compressor-failure-warning-signs-repair-costs.html",
"https://cleanicdetailing.com/","https://cleanicdetailing.com/spider-in-my-car-singapore/",
"https://dannychuafinancial.com/insights/how-to-verify-a-financial-consultant-singapore",
"https://theecuclinicsg.com/articles/honda-yaw-rate-sensor-malfunction/",
"https://theecuclinicsg.com/articles/honda-vsa-solenoid-valve-malfunction/",
"https://jackygearbox.com/articles/can-a-weak-car-battery-cause-gearbox-problems/",
"https://maisoninteriordesign.sg/new-launches/keat-hong-grange/",
"https://mykar.my/articles/what-is-a-3s-car-centre/",
"https://sgcarworkshop.sg/workshops/wei-s-alignment-specialist/",
"https://xado-shop.sg/articles/gas-treatment.html"]
import os; os.makedirs("ibb-1212/out",exist_ok=True)
out={}
for u in U:
    time.sleep(1)
    try:
        r=S.get(u,timeout=40); r.encoding='utf-8'; t=r.text
        ti=re.search(r"<title[^>]*>(.*?)</title>",t,re.S); de=re.search(r'<meta\s+name="description"\s+content="([^"]*)"',t)
        h1=re.search(r"<h1[^>]*>(.*?)</h1>",t,re.S)
        out[u]={"status":r.status_code,"title":html.unescape(ti.group(1).strip()) if ti else None,"desc":html.unescape(de.group(1)) if de else None,"h1":re.sub("<[^>]+>","",h1.group(1)).strip() if h1 else None,"text":re.sub(r"\s+"," ",re.sub(r"<[^>]+>"," ",re.sub(r"(?s)<(script|style|header|footer|nav)[^>]*>.*?</\1>"," ",t)))[:1500]}
    except Exception as e: out[u]={"err":str(e)}
json.dump(out,open("ibb-1212/out/titles.json","w"),indent=1,ensure_ascii=False)
