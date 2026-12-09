import re, json, html, sys
D='/tmp/cl/'
NEW=[ # key, name, host, img, block, date, en, ms, zh
('protoolsgroup','Pro Tools Group','protoolsgroup.my','https://protoolsgroup.my/og.jpg','equipment-diagnostic-tools','2026-12-09',
 'Car lifts and workshop equipment, Bukit Mertajam, Penang','Lif kereta dan peralatan bengkel, Bukit Mertajam, Pulau Pinang','槟城大山脚汽车升降机与修车厂设备'),
('carhubppf','Car Hub PPF','carhubppf.my','https://carhubppf.my/og.jpg','car-detailing','2026-12-09',
 'PPF, car wraps and window tint, Kuching, Sarawak','PPF, balutan kereta dan tint tingkap, Kuching, Sarawak','砂拉越古晋 PPF 漆面保护膜、改色膜与隔热膜'),
('europerformance','Euro Performance Automotive','europerformance.my','https://europerformance.my/og.jpg','car-workshops','2026-12-08',
 'German car repair and performance upgrades, Bandar Jaya Putra, Johor Bahru','Pembaikan kereta Jerman dan naik taraf prestasi, Bandar Jaya Putra, Johor Bahru','新山 Bandar Jaya Putra 德国车维修与性能改装'),
('gwmotornparts','GW Motor n Parts','gwmotornparts.my','https://gwmotornparts.my/media/img/og.jpg','tyre-shops','2026-12-06',
 'Tyres, alignment and car repair, Matang and Kuching, Sarawak','Tayar, penjajaran dan pembaikan kereta, Matang dan Kuching, Sarawak','砂拉越古晋与马当轮胎、四轮定位与汽车维修'),
('gprocarservice','G Pro Car Service Center','gprocarservice.my','https://gprocarservice.my/media/img/og.jpg','car-workshops','2026-12-05',
 'Car service and repair by appointment, Bandar Uda Utama, Johor Bahru','Servis dan pembaikan kereta melalui temu janji, Bandar Uda Utama, Johor Bahru','新山 Bandar Uda Utama 预约制汽车保养与维修'),
('mbddiagnosis','MBD Diagnosis Automotive Care','mbddiagnosis.my','https://mbddiagnosis.my/media/img/og.jpg','car-workshops','2026-12-05',
 'Mercedes-Benz specialist workshop, Shah Alam, Selangor','Bengkel pakar Mercedes-Benz, Shah Alam, Selangor','雪兰莪莎阿南奔驰专门修车厂'),
('maysincarauto','May Sin Car Auto Service','maysincarauto.my','https://maysincarauto.my/og.jpg','car-workshops','2026-12-05',
 'Mobile lorry repair and car servicing, Tampoi, Johor Bahru','Pembaikan lori di lokasi dan servis kereta, Tampoi, Johor Bahru','新山淡杯罗里上门维修与汽车保养'),
('mrsmartkey','MR SMART KEY','mrsmartkey.com','https://mrsmartkey.com/og.jpg?v=071d1cb8','car-key-specialists','2026-12-04',
 'Smart key duplication and programming, Skudai, Johor Bahru','Pendua dan pengaturcaraan kunci pintar, Skudai, Johor Bahru','新山士姑来智能钥匙复制与编程'),
('superrichauto','Super Rich Auto','superrichauto.my','https://superrichauto.my/og.jpg','gearbox-specialists','2026-12-03',
 'Auto gearbox repair and gearbox parts, Taman Seri Austin, Johor Bahru','Pembaikan gearbox auto dan alat ganti gearbox, Taman Seri Austin, Johor Bahru','新山 Taman Seri Austin 自动变速箱维修与零件'),
('zxauto','ZX Auto Care','zxauto.my','https://zxauto.my/og.jpg','car-workshops','2026-12-03',
 'Continental and Japanese car workshop, Skudai, Johor Bahru','Bengkel kereta kontinental dan Jepun, Skudai, Johor Bahru','新山士姑来欧洲车与日本车修车厂'),
('tnnauto','T&N Auto Transmission Rebuilt','tnnauto.my','https://tnnauto.my/og.jpg','gearbox-specialists','2026-12-03',
 'Automatic transmission rebuild, Mount Austin, Johor Bahru','Baik pulih transmisi automatik, Mount Austin, Johor Bahru','新山 Mount Austin 自动变速箱翻新'),
('zats','ZENITH Advanced Technical Solutions (ZATS)','zats.my','https://zats.my/images/og.jpg?v=1','car-workshops','2026-11-30',
 'ECU, ABS module and wiring repair, Kuching, Sarawak','Pembaikan ECU, modul ABS dan pendawaian, Kuching, Sarawak','砂拉越古晋 ECU、ABS 模块与线路维修'),
('ltautomart','LT Automart','ltautomart.my','https://ltautomart.my/media/og.jpg','car-accessories','2026-11-30',
 'Car accessories, audio and MPV upgrades, Taman Century, Johor Bahru','Aksesori kereta, audio dan naik taraf MPV, Taman Century, Johor Bahru','新山 Taman Century 汽车配件、音响与 MPV 改装'),
('gphfood','LNP Pontian Flavor','gphfood.my','https://gphfood.my/img/og-gphfood-1200x630.jpg','beyond-automotive','2026-11-30',
 'Pontian-style bak kut teh restaurant, Pulai Mutiara, Johor','Restoran bak kut teh gaya Pontian, Pulai Mutiara, Johor','柔佛 Pulai Mutiara 笨珍风味肉骨茶餐馆'),
('biyhomestore','BIY Home Store','www.biyhomestore.com','https://www.biyhomestore.com/images/og.jpg','beyond-automotive','2026-11-27',
 'Hardware and home improvement store, Kota Tinggi, Johor','Kedai perkakasan dan barangan rumah, Kota Tinggi, Johor','柔佛哥打丁宜五金与家居用品店'),
('khdiesel','KH Diesel Fuel Pump','khdieselfuelpump.my','https://khdieselfuelpump.my/images/og/og-kh-diesel-1200x630.jpg','car-workshops','2026-11-23',
 'Diesel fuel pump, injector and turbo repair, Bintulu, Sarawak','Pembaikan pam bahan api diesel, injektor dan turbo, Bintulu, Sarawak','砂拉越民都鲁柴油泵、喷油嘴与涡轮维修'),
]
ORDER=['car-workshops','gearbox-specialists','car-dealerships','car-aircon-specialists','car-detailing','car-accessories','car-key-specialists',
 'ev-hybrid-specialists','battery-spare-parts','equipment-diagnostic-tools','tyre-shops','beyond-automotive']
NEWBLK={'gearbox-specialists':('Gearbox and transmission specialists','Pakar gearbox dan transmisi','变速箱专门店'),
 'car-accessories':('Car accessories','Aksesori kereta','汽车配件'),
 'car-key-specialists':('Car key specialists','Pakar kunci kereta','汽车钥匙专门店'),
 'beyond-automotive':('Beyond automotive','Selain automotif','汽车业以外')}
L={'en':dict(i=0,live='Live',visit='Visit',alt='{n} website ({h})',badge=lambda n:'%d website%s'%(n,'' if n==1 else 's'),
   lead='{t} client websites are live on their own domains, across {i} industries. Sites still in preview are not named here.'),
   'ms':dict(i=1,live='Hidup',visit='Lawati',alt='Laman web {n} ({h})',badge=lambda n:'%d laman web'%n,
   lead='{t} laman web pelanggan sudah hidup di domain sendiri, merentas {i} industri. Laman yang masih dalam pratonton tidak dinamakan di sini.'),
   'zh':dict(i=2,live='已上线',visit='访问',alt='{n} 网站（{h}）',badge=lambda n:'%d 个网站'%n,
   lead='已有 {t} 个客户网站在其自有域名上线，涵盖 {i} 个行业。仍在预览中的网站不会在此具名。')}
def card(c,lg):
    k,n,h,img,b,d,*lines=c; x=L[lg]; e=html.escape
    return ('          <a class="card site-card reveal" href="https://%s/" target="_blank" rel="noopener">\n'
      '            <span class="browser"><span class="browser-bar"><i></i><i></i><i></i><span>%s</span></span><img src="%s" width="1200" height="630" alt="%s" decoding="async" loading="lazy"></span>\n'
      '            <p class="pill live-pill"><span class="live-dot" aria-hidden="true"></span>%s</p>\n'
      '            <h3>%s</h3>\n            <p>%s</p>\n            <span class="card-link">%s %s ↗</span>\n          </a>\n') % (
      h,h,e(img),e(x['alt'].format(n=n,h=h)),x['live'],e(n),e(lines[x['i']]),x['visit'],h)
for lg in ['en','ms','zh']:
    s=open(D+lg+'.html',encoding='utf-8').read(); x=L[lg]
    a=s.index('      <div class="industry-block'); z=s.index('      </div>\n    </section>',a)
    body=s[a:z]
    blocks={}; heads={}
    for m in re.finditer(r'      <div class="industry-block[^"]*" id="([^"]+)">\n        <div class="industry-head reveal">\n          <h2>(.*?)</h2>.*?<div class="cards two site-cards">\n(.*?)        </div>\n      </div>\n',body,re.S):
        bid,h2,cards=m.groups()
        cs=[c.strip('\n')+'\n' for c in re.split(r'\n(?=          <a class="card site-card)',cards) if c.strip()]
        if bid=='hair-salons': bid='beyond-automotive'; h2=NEWBLK[bid][x['i']]
        blocks[bid]=cs; heads[bid]=h2
    assert sum(len(v) for v in blocks.values())==18, sum(len(v) for v in blocks.values())
    for bid,t in NEWBLK.items():
        if bid not in blocks: blocks[bid]=[]; heads[bid]=t[x['i']]
    for c in reversed(NEW):
        if c[0]=='khdiesel':
            ws=blocks['car-workshops']; ws.insert(1,card(c,lg))
        else: blocks[c[4]].insert(0,card(c,lg))
    # beyond: put studio87 first? keep new first is fine
    out=''; total=0
    for j,bid in enumerate(ORDER):
        cs=blocks[bid]; total+=len(cs)
        out+=('      <div class="industry-block%s" id="%s">\n        <div class="industry-head reveal">\n          <h2>%s</h2>\n          <span class="count-badge">%s</span>\n        </div>\n        <div class="cards two site-cards">\n%s        </div>\n      </div>\n')%(
          ' alt' if j%2 else '',bid,heads[bid],x['badge'](len(cs)),''.join(cs))
    assert set(blocks)==set(ORDER) and total==34, total
    s=s[:a]+out+s[z:]
    nav=''.join('          <a href="#%s">%s<span class="chip-count">%d</span></a>\n'%(b,heads[b],len(blocks[b])) for b in ORDER)
    s=re.sub(r'(<nav class="industry-nav"[^>]*>\n).*?(        </nav>)',lambda m:m.group(1)+nav+m.group(2),s,count=1,flags=re.S)
    s=re.sub(r'(<p class="section-lead reveal">).*?(</p>)',lambda m:m.group(1)+x['lead'].format(t=total,i=len(ORDER))+m.group(2),s,count=1)
    s=re.sub(r'(<div class="kpi"><div class="label">[^<]*</div><div class="value">)18(</div>)',r'\g<1>%d\2'%total,s,count=1)
    s=re.sub(r'(<div class="kpi"><div class="label">[^<]*</div><div class="value">)9(</div>)',r'\g<1>%d\2'%len(ORDER),s,count=1)
    # ItemList JSON-LD
    m=re.search(r'(<script type="application/ld\+json">\n)(\{\n  "@context": "https://schema.org",\n  "@type": "CollectionPage".*?)(\n</script>)',s,re.S)
    j=json.loads(m.group(2)); items=[]
    for bid in ORDER:
        for c in blocks[bid]:
            u=re.search(r'href="(https://[^"]+)"',c).group(1); nm=html.unescape(re.search(r'<h3>(.*?)</h3>',c).group(1))
            items.append({"@type":"ListItem","position":len(items)+1,"url":u,"name":nm})
    j['mainEntity']['numberOfItems']=len(items); j['mainEntity']['itemListElement']=items
    s=s[:m.start(2)]+json.dumps(j,indent=2,ensure_ascii=False)+s[m.end(2):]
    open('/tmp/clbuild/'+lg+'.html','w',encoding='utf-8').write(s)
    print(lg,total,len(items))
# launches
lj=json.load(open(D+'launches.json',encoding='utf-8'))
TR={'car-workshops':('car workshop','bengkel kereta','修车厂'),'gearbox-specialists':('gearbox specialist','pakar gearbox','变速箱专门店'),
 'car-detailing':('PPF and detailing shop','kedai PPF dan detailing','汽车美容与贴膜店'),'car-accessories':('car accessories shop','kedai aksesori kereta','汽车配件店'),
 'car-key-specialists':('car key specialist','pakar kunci kereta','汽车钥匙专门店'),'equipment-diagnostic-tools':('workshop equipment supplier','pembekal peralatan bengkel','修车厂设备供应商'),
 'tyre-shops':('tyre shop','kedai tayar','轮胎店'),'beyond-automotive':('local business','perniagaan tempatan','本地商家')}
have={e['host'] for e in lj['launches']}
new=[]
for c in NEW:
    k,n,h,img,b,d,en,ms,zh=c
    if h in have: continue
    new.append({"id":"%s-%s"%(k,d),"name":n,"url":"https://%s/"%h,"host":h,"image":img,"launched":d,
      "trade":dict(zip(['en','ms','zh'],TR[b])),"line":{"en":en,"ms":ms,"zh":zh}})
new.sort(key=lambda e:e['launched'],reverse=True)
lj['launches']=new+lj['launches']
open('/tmp/clbuild/launches.json','w',encoding='utf-8').write(json.dumps(lj,indent=2,ensure_ascii=False)+'\n')
print('launches',len(lj['launches']))
