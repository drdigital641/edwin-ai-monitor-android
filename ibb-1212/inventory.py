# GET-only inventory for 12 Dec audit fixes. Gentle pace.
import requests, re, json, time, os, hashlib
from urllib.parse import urljoin, urlparse
S=requests.Session(); S.headers["User-Agent"]="Mozilla/5.0 (compatible; PageOneSiteAudit/1.3; GET-only)"
OUT="ibb-1212/out"; IMG="ibb-1212/img"; os.makedirs(OUT,exist_ok=True); os.makedirs(IMG,exist_ok=True)
def g(u, tries=1, **k):
    for i in range(tries):
        time.sleep(0.5)
        try:
            r=S.get(u, timeout=45, **k); return r
        except Exception as e: err=e
        time.sleep(3*(i+1))
    return err
def locs(sm):
    r=g(sm,2); 
    if isinstance(r,Exception): return []
    L=re.findall(r"<loc>\s*([^<\s]+)\s*</loc>",r.text)
    out=[]
    for u in L:
        if u.endswith('.xml'): out+=locs(u)
        else: out.append(u)
    return out
IBB=re.compile(r"https?://i\.ibb\.co/[A-Za-z0-9]+/[^\"'\s)<>,]+")
res={"sggarage":{}}
# sggarage pages
pages=locs("https://www.sggarage.com/sitemap.xml")
extra=["https://www.sggarage.com/","https://www.sggarage.com/404.html"]
pages=list(dict.fromkeys(pages+extra))
pagemap={}; css=set()
for u in pages:
    r=g(u,2)
    if isinstance(r,Exception): pagemap[u]={"err":str(r)}; continue
    r.encoding='utf-8'; t=r.text
    for c in re.findall(r'<link[^>]+href="([^"]+\.css[^"]*)"',t):
        css.add(urljoin(u,c))
    pagemap[u]={"status":r.status_code,"ibb":sorted(set(m.rstrip('.;') for m in IBB.findall(t)))}
cssmap={}
for c in sorted(css):
    if 'sggarage.com' not in urlparse(c).netloc: continue
    r=g(c)
    if not isinstance(r,Exception): cssmap[c]=sorted(set(IBB.findall(r.text)))
allibb=sorted(set(x for v in pagemap.values() for x in v.get("ibb",[]))|set(x for v in cssmap.values() for x in v))
imgs={}
try:
    from PIL import Image; import io
except Exception: Image=None
for u in allibb:
    p=urlparse(u).path.lstrip('/')  # <id>/<name>
    r=g(u,4)
    rec={}
    if isinstance(r,Exception): rec={"status":"error","err":str(r)[:200]}
    else:
        ct=r.headers.get('content-type','')
        rec={"status":r.status_code,"ct":ct,"bytes":len(r.content)}
        if r.status_code==200 and ct.startswith('image/'):
            fp=os.path.join(IMG,p); os.makedirs(os.path.dirname(fp),exist_ok=True)
            open(fp,'wb').write(r.content); rec["saved"]=fp; rec["sha256"]=hashlib.sha256(r.content).hexdigest()
            if Image:
                try: im=Image.open(io.BytesIO(r.content)); rec["wh"]=im.size
                except Exception: pass
    imgs[u]=rec
res["sggarage"]={"pages":len(pages),"pages_with_ibb":sum(1 for v in pagemap.values() if v.get("ibb")),"pagemap":pagemap,"css":cssmap,"images":imgs}
# other sites: pages that reference the broken items
other={}
for key,sm,needle in [("alicia","https://aliciaongproperty.com/sitemap.xml","pgimgs.com"),
                      ("gpro","https://gprocarservice.my/sitemap.xml","job-(?:altis|odyssey)"),
                      ("donut","https://donutgrandhome.com/sitemap.xml","/areas/wongamat")]:
    hits={}
    for u in locs(sm):
        r=g(u)
        if isinstance(r,Exception): continue
        r.encoding='utf-8'
        m=sorted(set(re.findall(r'[^"\'\s<>]*'+needle+r'[^"\'\s<>]*',r.text)))
        if m: hits[u]=m
    other[key]=hits
for u in ["https://gprocarservice.my/media/img/job-altis-960.jpg","https://gprocarservice.my/media/img/job-odyssey-960.jpg","https://gprocarservice.my/media/img/job-altis.jpg","https://gprocarservice.my/media/img/job-odyssey.jpg"]:
    r=g(u); other.setdefault("gpro_img",{})[u]=getattr(r,'status_code',str(r))
res["other"]=other
json.dump(res,open(OUT+"/inventory.json","w"),indent=1)
bad=[u for u,v in imgs.items() if v.get("status")!=200]
open(OUT+"/summary.md","w").write(f"sggarage pages {len(pages)}, with ibb {res['sggarage']['pages_with_ibb']}, unique ibb {len(allibb)}, failed {len(bad)}\n"+"\n".join(bad)+"\n")
