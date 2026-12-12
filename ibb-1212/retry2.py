import requests, json, time, os, hashlib, io, re
from urllib.parse import urlparse
from PIL import Image
S=requests.Session(); S.headers["User-Agent"]="Mozilla/5.0 (compatible; PageOneSiteAudit/1.3; GET-only)"
P="ibb-1212/out/inventory.json"; d=json.load(open(P)); sg=d["sggarage"]; im=sg["images"]
# (a) rescan pages: any i.ibb.co path, with or without scheme (e.g. wsrv.nl proxy)
RX=re.compile(r"i\.ibb\.co/([A-Za-z0-9]+/[^\"'\s)<>,&?]+)")
for n,u in enumerate(list(sg["pagemap"])):
    time.sleep(0.6)
    try:
        r=S.get(u,timeout=30); r.encoding="utf-8"
        paths=sorted(set(m.rstrip('.;') for m in RX.findall(r.text)))
        sg["pagemap"][u]["ibb_all"]=["https://i.ibb.co/"+p for p in paths]
        sg["pagemap"][u]["wsrv"]=len(re.findall(r"wsrv\.nl/\?url=i\.ibb\.co",r.text))
    except Exception as e: sg["pagemap"][u]["rescan_err"]=str(e)[:120]
    if n%20==0: print("rescan",n,flush=True)
for v in list(sg["pagemap"].values()):
    for x in v.get("ibb_all",[]):
        im.setdefault(x,{"status":"new"})
json.dump(d,open(P,"w"),indent=1)
# (b) fetch missing: direct first, then wsrv.nl cache
todo=[u for u,v in im.items() if v.get("status")!=200]
print("todo",len(todo),flush=True)
for n,u in enumerate(todo):
    path=urlparse(u).path.lstrip("/"); rec={"status":"error"}
    for src in [u,"https://wsrv.nl/?url=i.ibb.co/"+path]:
        time.sleep(4)
        try:
            r=S.get(src,timeout=(20,120)); ct=r.headers.get("content-type","")
            rec={"status":r.status_code,"ct":ct,"bytes":len(r.content),"via":"direct" if src==u else "wsrv"}
            if r.status_code==200 and ct.startswith("image/"):
                fp=os.path.join("ibb-1212/img",path); os.makedirs(os.path.dirname(fp),exist_ok=True)
                open(fp,"wb").write(r.content); rec["saved"]=fp; rec["sha256"]=hashlib.sha256(r.content).hexdigest()
                try: rec["wh"]=Image.open(io.BytesIO(r.content)).size
                except Exception: pass
                break
        except Exception as e: rec={"status":"error","err":str(e)[:150]}
    im[u]=rec; print(n,rec.get("status"),rec.get("via"),u,flush=True)
    if n%10==0: json.dump(d,open(P,"w"),indent=1)
json.dump(d,open(P,"w"),indent=1)
bad=[u for u,v in im.items() if v.get("status")!=200]
open("ibb-1212/out/summary.md","w").write(f"after retry2: unique ibb {len(im)}, failed {len(bad)}, pages with wsrv proxy {sum(1 for v in sg['pagemap'].values() if v.get('wsrv'))}\n"+"\n".join(bad)+"\n")
