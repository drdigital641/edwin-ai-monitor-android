import requests, re, json, time
s=requests.Session(); s.headers["User-Agent"]="Mozilla/5.0 (compatible; PageOneSiteAudit/1.0; GET-only)"
sm=s.get("https://superrichauto.my/sitemap.xml",timeout=25).text
urls=re.findall(r"<loc>\s*([^<\s]+)\s*</loc>",sm)
bad=[]
for u in urls:
    try:
        t=s.get(u,timeout=25).text
        if re.search(r"5-star|5 star|five-star|5 bintang|五星",t,re.I): bad.append(u)
    except Exception as e: bad.append(u+" ERR")
    time.sleep(0.15)
json.dump({"checked":len(urls),"still_rating":bad},open("thin-check-1205/rating.json","w"),indent=1)
