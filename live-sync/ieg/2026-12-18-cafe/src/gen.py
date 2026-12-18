import re, json, html as H
t=open('/tmp/t3.html').read()
URL="https://ieg-interior.com.sg/cafe-interior-design/"
TITLE="Cafe Interior Design Singapore | Design & Build | IEG"
DESC="Cafe interior design and fit-out in Singapore: layout, counter, SFA kitchen checks, URA approved use and IEG's 18A Circular cafe. Free layout consult."
WA="https://wa.me/6597113857?text=Hi%20IEG%2C%20I%20found%20your%20website%20and%20would%20like%20a%20free%20consult%20for%20a%20cafe%20fit-out."
faqs=[
("Does IEG design and build cafes?","Yes. Interior Empire Group completed 18A Circular, an industrial-style cafe, in 2022, and 8 Keong Saik Road, a commercial interior, in 2025. The same in-house team of designers, project managers, contractors and carpenters plans the layout, clears the old fit-out and builds the counter, shelving, ceiling and lighting."),
("What does SFA look for in a cafe kitchen?","SFA's food shop self-checklist asks for at least 10 square metres of kitchen area excluding the servery, a floor trap with the floor graded to it, coved wall-floor junctions, impervious wall finishes to at least 1.5 metres in the preparation and servery area, at least one sink and a hand-wash basin with soap, pest-proof storage, and cooking fumes extracted through an air cleaning system. Check the current checklist on the SFA website before you finalise the plan."),
("Do I need URA approval before I renovate a unit for a cafe?","It depends on the unit's approved use. URA has an e-service to check the approved use of a unit, and advises business owners not to commit to tenancy or renovation works before a change-of-use decision when one is needed. SFA also asks for the URA change-of-use approval, or HDB's approval for HDB shops, as part of the food shop licence application."),
("When should I submit the food shop licence application?","SFA asks for a layout plan with the application, with a metric scale, the kitchen equipment and the refreshment area boundary marked. The URA or HDB approval, tenancy agreement, cleaning programme and pest control contract can follow during renovation, but SFA closes the application if they are not sent within two months. A pre-licensing inspection, done virtually or by photo submission, comes before the licence is issued."),
("Does IEG publish a cafe renovation package price?","No. IEG gives an itemised quotation after a free layout consult, based on the unit, the scope and the finishes you choose."),
]
faq_ld={"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]}
# reuse business node from template
ld=json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>',t,re.S).group(1))
biz=ld["@graph"][0]
graph=[biz,faq_ld,
 {"@type":"Service","name":"Cafe interior design and fit-out in Singapore","serviceType":"Cafe interior design","url":URL,"provider":{"@id":"https://ieg-interior.com.sg/#business"},"areaServed":{"@type":"Country","name":"Singapore"}},
 {"@type":"BreadcrumbList","@id":URL+"#breadcrumb","itemListElement":[
  {"@type":"ListItem","position":1,"name":"Home","item":"https://ieg-interior.com.sg/"},
  {"@type":"ListItem","position":2,"name":"Commercial interior design","item":"https://ieg-interior.com.sg/commercial-interior-design/"},
  {"@type":"ListItem","position":3,"name":"Cafe interior design in Singapore","item":URL}]},
 {"@type":"WebPage","@id":URL+"#webpage","url":URL,"name":TITLE,"description":DESC,"datePublished":"2026-12-18","dateModified":"2026-12-18","primaryImageOfPage":{"@type":"ImageObject","url":"https://ieg-interior.com.sg/assets/projects/18a-circular-04.jpg"},"isPartOf":{"@type":"WebSite","name":"Interior Empire Group","url":"https://ieg-interior.com.sg/"},"about":{"@id":"https://ieg-interior.com.sg/#business"},"breadcrumb":{"@id":URL+"#breadcrumb"}}]
ldtxt=json.dumps({"@context":"https://schema.org","@graph":graph},ensure_ascii=False)

head_old=t[:t.index('<script type="application/ld+json">')]
head=head_old.replace("https://ieg-interior.com.sg/3-room-hdb-renovation/",URL)
head=head.replace("3-Room HDB Renovation Singapore | Layout Ideas | IEG",TITLE)
head=head.replace("Plan a 3-room HDB renovation with layout and storage ideas, HDB permit checks and how IEG works. Free layout consult from an HDB-licensed team.",DESC)
head=head.replace("https://ieg-interior.com.sg/assets/og-share.jpg","https://ieg-interior.com.sg/assets/projects/18a-circular-04.jpg")
head=head.replace('content="1200">\n<meta property="og:image:height" content="630">','content="1600">\n<meta property="og:image:height" content="1000">')
alt="18A Circular, an industrial-style cafe by Interior Empire Group with a timber bar, exposed ceiling and warm lighting."
head=re.sub(r'(og:image:alt" content=")[^"]*',r'\g<1>'+alt,head)
head=re.sub(r'(twitter:image:alt" content=")[^"]*',r'\g<1>'+alt,head)
assert head.count(URL)==2 and TITLE in head and "18a-circular-04" in head

# header + mnav from template, remove aria-current on 3-room and mark Condo&landed group current? keep simple
bstart=t.index('<body>'); hero=t.index('<section class="page-hero')
chrome=t[bstart:hero]
chrome=chrome.replace(' aria-current="page"','')
chrome=chrome.replace('<div class="nd-item is-current">','<div class="nd-item">').replace('<div class="nd-item"><button class="nd-top" type="button" aria-expanded="false" aria-controls="nd-3">','<div class="nd-item is-current"><button class="nd-top" type="button" aria-expanded="false" aria-controls="nd-3">')
chrome=chrome.replace('<details class="m-grp is-current" open><summary>HDB renovation','<details class="m-grp"><summary>HDB renovation').replace('<details class="m-grp"><summary>Condo &amp; landed','<details class="m-grp is-current" open><summary>Condo &amp; landed')
chrome=chrome.replace(t[t.index('https://wa.me/6597113857'):t.index('"',t.index('https://wa.me/6597113857'))],WA)

def btns(ref,label="Free cafe layout consult"):
    return f'<div class="btn-row"><a class="btn btn-wa" href="{WA}" target="_blank" rel="noopener" data-ref="wa_{ref}" data-cta="whatsapp">{label}</a><a class="btn btn-ghost" href="tel:+6597113857" data-ref="call_{ref}" data-cta="call">Call +65 9711 3857</a></div>'
def fig(n,cap):
    return f'<figure><img src="/assets/projects/18a-circular-0{n}.jpg" alt="{H.escape(cap)}" width="1600" height="1000" loading="lazy"><figcaption class="note">{H.escape(cap)}</figcaption></figure>'

main=f'''<section class="page-hero is-split">
 <div class="ph-media">
 <img src="/assets/projects/18a-circular-04.jpg" alt="{H.escape(alt)}" width="1600" height="1000" fetchpriority="high">
 </div>
 <div class="ph-copy">
 <p class="crumbs"><a href="/">Home</a> / <a href="/commercial-interior-design/">Commercial interior design</a> / Cafe interior design</p>
 <h1>Cafe interior design in Singapore</h1>
 <p class="lede">A cafe is planned around the queue, the counter and the kitchen rules before any finish is chosen. IEG designs and builds it with one in-house team.</p>
 {btns("cafe_hero")}
 </div>
 </section><section class="follow-hero"><div class="wrap prose"><p>Interior Empire Group (IEG) designed and built 18A Circular, an industrial-style cafe with raw textures and warm lighting, completed in 2022. For a new cafe, IEG plans the guest flow, counter and back-of-house first, checks the kitchen against SFA's food shop checklist, then builds the counter, shelving, ceiling and lighting with its own crew. Quotes are itemised after a free layout consult; no package price is published.</p></div><div class="wrap"><div class="ed-block ed-follow"><figure class="ed-feature"><img src="/assets/projects/18a-circular-01.jpg" alt="18A Circular, an industrial-style cafe interior by IEG (2022)." width="1600" height="1000" loading="lazy"><figcaption class="note">18A Circular, an industrial-style cafe interior by IEG (2022).</figcaption></figure><div class="ed-pair">{fig(2,"Completed IEG cafe work at 18A Circular.")}{fig(3,"Completed IEG cafe work at 18A Circular.")}</div></div></div><div class="wrap prose"><p class="updated">Updated: 18 December 2026</p>
 {btns("cafe_intro","WhatsApp about your cafe")}</div></section><section><div class="wrap prose">
<h2>What cafe interior design covers</h2>
<p>Cafe interior design is the planning and fit-out of a food and beverage unit so that guests can order, sit and leave easily, and staff can prepare, serve and clean without crossing the guest path. In practice that means the layout, the order counter and bar, the kitchen and wash area, seating and storage, then the ceiling, lighting and finishes that set the mood. IEG handles these as design-and-build: the same team draws the plan, clears the previous tenant's fit-out with its own demolition crew, builds the carpentry and hands the unit over.</p>
<h2>IEG's cafe work: 18A Circular</h2>
<p><a href="/portfolio/18a-circular/">18A Circular</a> is a commercial project IEG completed in 2022. The brief reads as an industrial cafe: honest, raw surfaces softened by warm light so the room still feels welcoming, with a timber bar and an exposed ceiling along a long room. Industrial finishes are a common choice for cafes because textured surfaces hold up to daily use and suit a busy, lived-in space. The warm lighting is what stops the rougher finishes from feeling cold.</p>
<p>IEG's commercial work also includes <a href="/portfolio/keong-saik-road/">8 Keong Saik Road</a> (2025), finished in warm wood, industrial stone and low ambient lighting. The two projects show two directions a cafe owner can take: raw textures with warm light, or warm wood and stone with a quieter, darker mood. These photographs are from completed IEG work, not a template for your unit.</p>
<h2>Plan the flow before the finishes</h2>
<ul>
<li><strong>Entrance to counter.</strong> Leave room for a queue so it does not block the door or the first tables.</li>
<li><strong>Counter and bar.</strong> The counter position fixes where water, drainage and power points go, so it is decided early, not after the ceiling is built.</li>
<li><strong>Back-of-house.</strong> Keep the kitchen, wash area and storage on the staff side, with a clear route for dirty crockery that does not cut through seating.</li>
<li><strong>Seating mix.</strong> Bench seating along a wall, loose tables and a counter ledge each suit different visits; the mix depends on how long guests stay.</li>
<li><strong>Feature wall and lighting.</strong> One strong backdrop and layered warm lighting do more for photos and mood than finishes spread evenly across every wall.</li>
</ul>
<h2>Kitchen rules that shape a cafe layout</h2>
<p>A cafe that prepares food needs a food shop licence from the Singapore Food Agency (SFA), and SFA's own self-checklist for food shops sets several layout points. The kitchen area must be at least 10 square metres, excluding the servery (16 square metres if catering is involved). A floor trap is needed in the food preparation area, with the floor graded to it, and the wall-floor edge is coved. Walls of the preparation and servery area are lined with glazed tiles or other impervious material to at least 1.5 metres. There must be at least one sink and a hand-wash basin with soap for workers, pest-proof storage, and no grease traps, manholes or overhead drainpipes in food areas. Cooking fumes are extracted and treated by an air cleaning system before being exhausted outdoors, with non-combustible ducts that can be cleaned.</p>
<p>These points are why IEG plans the kitchen before the guest area. Read the current checklist on the <a href="https://www.sfa.gov.sg/food-retail/licensing-permits/food-shop-licence" rel="noopener">SFA food shop licence page</a> before you commit, because requirements can change.</p>
<h2>Approvals to check before you sign a lease</h2>
<p>URA advises business owners not to commit to tenancy or renovation works before getting a decision when a change of use is needed, and offers an e-service to check the approved use of a unit. See <a href="https://www.ura.gov.sg/guidelines/property-and-business-owners/business-owners/change-use-of-property-for-business/" rel="noopener">changing the use of your property</a> on the URA site. SFA's food shop licence application needs a layout plan with a metric scale, the kitchen equipment and the refreshment area boundary marked. The URA change-of-use approval (or HDB's approval for an HDB shop), the stamped tenancy agreement, a cleaning programme and a pest control contract can follow during renovation, but SFA closes the application if they are not sent within two months. A pre-licensing inspection, done virtually or by photo submission, comes before the licence. Plan the fit-out programme around that sequence.</p>
<p>Your landlord or mall will usually have its own fit-out rules, working hours and reinstatement terms. Share them with IEG at the first consult so the plan and quotation fit them.</p>
<h2>How IEG runs a cafe fit-out</h2>
<p>IEG works in six steps: space planning, free quotation, concept of design, construction, project turnover and after-sales support. For a cafe, send the unit plan, a few photos and your target opening date on WhatsApp. IEG plans the layout around guest and staff flow, gives an itemised quote covering demolition, carpentry, lighting and finishes, then builds with its own crew under a project manager. If the unit still has the last tenant's fit-out, see <a href="/demolition-services/">demolition and hacking</a>. For shops and offices, see <a href="/commercial-interior-design/">commercial interior design</a>. The showroom is at 60 Kallang Pudding Road, #03-00.</p>
{btns("cafe_mid","Send your unit plan")}
<h2>Related pages</h2>
<ul>
<li><a href="/commercial-interior-design/">Commercial interior design in Singapore</a></li>
<li><a href="/portfolio/18a-circular/">18A Circular cafe project</a> and <a href="/portfolio/keong-saik-road/">8 Keong Saik Road</a></li>
<li><a href="/interior-design-tanjong-pagar/">Interior design in Tanjong Pagar</a> and <a href="/interior-design-chinatown/">Chinatown</a></li>
<li><a href="/contact/">Contact and showroom</a></li>
</ul>
</div></section>
<section><div class="wrap"><div class="sec-head"><h2>Cafe interior design questions</h2></div>
<div class="faq">
'''+"\n".join(f'<details><summary>{H.escape(q)}</summary><p>{H.escape(a)}</p></details>' for q,a in faqs)+'\n</div></div></section>\n'

tail=t[t.index(' <section><div class="wrap" style="max-width:640px"><div data-p1-form>'):]
tail=tail.replace("<h2>Free BTO layout consult</h2>","<h2>Free cafe layout consult</h2>").replace("Tell IEG your flat type, town and key collection window.","Send IEG your unit plan, photos and opening date.")
tail=tail.replace(t[t.index('https://wa.me/6597113857'):t.index('"',t.index('https://wa.me/6597113857'))],WA)
out=head+'<script type="application/ld+json">'+ldtxt+'</script>\n</head>\n'+chrome+main+tail
open('index.html','w').write(out)
body=re.sub(r'<script.*?</script>','',out[out.index('<section class="page-hero'):out.index('<footer')],flags=re.S)
txt=re.sub(r'\s+',' ',H.unescape(re.sub(r'<[^>]+>',' ',body)))
print("words",len(txt.split()), "bytes",len(out), "wa",out.count(WA), "datarefs",len(re.findall('data-ref="',out)))
print(len(DESC),len(TITLE))
