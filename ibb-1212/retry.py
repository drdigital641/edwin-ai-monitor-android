import requests, json, time, os, hashlib, io
from urllib.parse import urlparse
from PIL import Image
S=requests.Session(); S.headers["User-Agent"]="Mozilla/5.0 (compatible; PageOneSiteAudit/1.3; GET-only)"
P="ibb-1212/out/inventory.json"; d=json.load(open(P)); im=d["sggarage"]["images"]
todo=[u for u,v in im.items() if v.get("status")!=200]
print("todo",len(todo),flush=True)
for n,u in enumerate(todo):
    rec=im[u]
    for t in range(3):
        time.sleep(3)
        try:
            r=S.get(u,timeout=(20,120)); ct=r.headers.get("content-type","")
            rec={"status":r.status_code,"ct":ct,"bytes":len(r.content),"retry":t+1}
            if r.status_code==200 and ct.startswith("image/"):
                fp=os.path.join("ibb-1212/img",urlparse(u).path.lstrip("/")); os.makedirs(os.path.dirname(fp),exist_ok=True)
                open(fp,"wb").write(r.content); rec["saved"]=fp; rec["sha256"]=hashlib.sha256(r.content).hexdigest()
                try: rec["wh"]=Image.open(io.BytesIO(r.content)).size
                except Exception: pass
            break
        except Exception as e:
            rec={"status":"error","err":str(e)[:200],"retry":t+1}
            time.sleep(10)
    im[u]=rec; print(n,rec.get("status"),u,flush=True)
    if n%10==0: json.dump(d,open(P,"w"),indent=1)
json.dump(d,open(P,"w"),indent=1)
bad=[u for u,v in im.items() if v.get("status")!=200]
open("ibb-1212/out/summary.md","w").write(f"after retry: unique ibb {len(im)}, failed {len(bad)}\n"+"\n".join(bad)+"\n")
