import requests, json
S=requests.Session(); S.headers["User-Agent"]="Mozilla/5.0 (compatible; PageOneSiteAudit/1.0; GET-only)"
slugs="coffee-spill-sofa-cleaning couch-deep-cleaning dining-chair-upholstery-stain-removal fb-upholstery-cleaning how-to-clean-fabric-sofa-mould how-to-remove-blood-stains-from-mattress leather-upholstery-cleaning mattress-cleaning-for-dust-mites-and-allergies office-chair-upholstery-cleaning private-jet-mattress-cleaning upholstery-cleaning-dining-chairs".split()
out={}
for s in slugs:
    u=f"https://sofacaresg.com/articles/{s}-singapore.html"
    r=S.get(u,allow_redirects=False,timeout=25)
    out[u]=[r.status_code,r.headers.get("location")]
    if r.headers.get("location"):
        t=S.get(requests.compat.urljoin(u,r.headers["location"]),timeout=25); out[u].append(t.status_code)
json.dump(out,open("audit-2026-12-04/out/redirects.json","w"),indent=1)
