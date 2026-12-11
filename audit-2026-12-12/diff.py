import json,re,sys
a=json.load(open(sys.argv[1]))['sites']; b=json.load(open(sys.argv[2]))['sites']
def key(i): return re.sub(r"https?://\S+|\d+","#",i)[:90]
out=[]
for h in sorted(b):
    old={key(i) for i in a.get(h,{}).get('issues',[])}
    new=[i for i in b[h].get('issues',[]) if key(i) not in old]
    gone=[i for i in a.get(h,{}).get('issues',[]) if key(i) not in {key(x) for x in b[h].get('issues',[])}]
    out.append(f"## {h}\n"+"".join(f"- NEW {i}\n" for i in new)+"".join(f"- GONE {i}\n" for i in gone))
open(sys.argv[3],'w').write("\n".join(out))
