import json,collections,re,sys
from scan import norm
r=json.load(open(sys.argv[1]))
bysite=collections.defaultdict(list)
for x in r:
    if not x.get('err'): bysite[x['site']].append(x)
out={}
for s,xs in bysite.items():
    own={}
    for x in xs:
        for v in (x['title'],x['h1']):
            if norm(v): own.setdefault(norm(v),set()).add(x['url'])
    cnt=collections.Counter()
    for x in xs:
        for k,v in x.get('bad',[]): cnt[(k,norm(v))]+=1
    for x in xs:
        for k,v in x.get('bad',[]):
            nv=norm(v); why=None
            others=[u for u in own.get(nv,()) if u!=x['url']]
            if others: why='other page: '+others[0]
            elif cnt[(k,nv)]>=2: why='shared by %d'%cnt[(k,nv)]
            elif re.search(r'\b(articles?|artikel|panduan)\b|\bguides\b|article title|文章',nv+v.lower()) and not re.search(r'\b(articles?|guides)\b',norm(x['h1'])): why='hub title'
            if why: out.setdefault(x['url'],{'site':s,'url':x['url'],'h1':x['h1'],'title':x['title'],'headline':x['headline'],'issues':[]})['issues'].append([k,v,why])
json.dump(list(out.values()),open('wrong_all.json','w'),ensure_ascii=False,indent=0)
c=collections.Counter(o['site'] for o in out.values()); print(len(out)); print(c.most_common())
print(collections.Counter(i[0] for o in out.values() for i in o['issues']))
for o in out.values():
    for i in o['issues']:
        if i[0]!='WebPage.name': print(o['url'],i[:2],'|H1',o['h1'][:50])
