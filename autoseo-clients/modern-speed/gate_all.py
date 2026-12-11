import os,sys,re
sys.path.insert(0,'/mnt/project-files/guardrails')
import page_gate as G
D='dist'; tot=0
for root,_,fs in os.walk(D):
    for f in fs:
        if not f.endswith('.html') or 'review' in root: continue
        p=os.path.join(root,f); rel='/'+os.path.relpath(p,D).replace('index.html','')
        h=open(p).read().replace('noindex, nofollow','index, follow')
        h2=h.replace('/preview/modern-speed/','/')
        fl,w=G.check_page(h2,'https://x'+rel,is_home=rel in('/','/ms/','/zh/'),my_site=True,root=D)
        wc=G.body_words(h)
        if fl or wc<450: print(rel,wc,fl,[x for x in w if 'photo size' not in x])
        tot+=1
print('checked',tot)
