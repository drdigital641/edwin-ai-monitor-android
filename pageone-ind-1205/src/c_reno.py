from blocks import *
from engine import PRICE_A
H='/industries/renovation-contractor/'
CR=[('Home','/'),('Industries','/industries/'),('Interior design & renovation',H)]
AUD='Interior designers, renovation contractors and ID firms in Singapore'
MAISON=link('https://maisoninteriordesign.sg/','maisoninteriordesign.sg',True)
IEG=link('https://ieg-interior.com.sg/','ieg-interior.com.sg',True)
MORE='More for interior designers and contractors: '+' · '.join([link(H,'Interior design SEO'),link(H+'interior-designer-website/','Interior designer website'),link(H+'bto-project-pages/','BTO project pages'),link(H+'renovation-leads/','Renovation leads without portals'),link('/clients/','Client websites we run'),link('/pricing/','Pricing')])
FAQ_COST=('How much does SEO cost for an interior design firm?',PRICE_A)
FAQ_GUAR=('Can you guarantee my firm will be #1 on Google?','No. Nobody can honestly guarantee a Google ranking. We show you the work, your positions and your WhatsApp tap count every month, so you can judge the results yourself.')
NOTE='Source: '+GSC+'. Average position is Google\'s own average across all times the site was shown.'
BTO_T=table(['Search (Google Singapore)','Impressions','Clicks','Average position'],[
 ['chencharu acres','1,137','24','8.8'],['toa payoh hillside','804','14','9.1'],['plantation dew','746','17','8.0'],['bayshore sails','490','12','7.3'],['sembawang anchor','418','11','9.5'],['brickland weave','381','19','7.7'],['plantation dew floor plan','188','18','<b>4.3</b>']],note='Maison Interior Design, '+GSC+'.')
hub=dict(path=H,crumbs=CR,
 title='Interior Design SEO Singapore: Get Found by Homeowners',
 desc='Interior design and renovation SEO in Singapore: BTO, HDB and condo pages that rank on Google, proven on real ID firms. From S$100/month. WhatsApp Edwin.',
 h1='Interior design and renovation SEO in Singapore',
 lead='Get found by homeowners while they plan, from key collection to the first quote. From S$100 a month.',
 wa="Hi Edwin, I run an interior design / renovation firm and I'd like more homeowners from Google.",
 strip_label='Searches homeowners type',strip=['chencharu acres floor plan','4 room bto interior design','hdb renovation permit','condo renovation cost','bto key collection 2026','interior designer near me'],
 img=dict(src='/images/industries/maison-home.webp',alt='Phone screenshot of maisoninteriordesign.sg, the interior design website Page One built and runs for Maison Interior Design',badge='Client site: <b>Maison Interior Design</b>',cap='maisoninteriordesign.sg on a phone, built and run by Page One. Screenshot 5 Dec 2026.'),
 gauges=[('930','Google clicks, Maison, 28 days*',0.85),('43,192','Google impressions*',0.9),('4.3','avg position, "plantation dew floor plan"*',0.9)],
 og='/images/industries/og-interior-design-seo.jpg',og_alt='Interior design and renovation SEO in Singapore by Page One, with a client website on a phone',
 service_name='Interior Design and Renovation SEO Singapore',service_type='Search engine optimisation for interior design and renovation firms',audience=AUD,
 sections=[
 ('Homeowners search months before they call',P('A renovation starts long before the first quote. New BTO owners search their project name and floor plan the week the launch is announced. Condo buyers search "condo renovation cost". HDB owners search permit rules and layouts. Each of those is a chance to show your work, if you have a page for it.',
  'Lead portals sell the same homeowner to several firms. Your own pages bring homeowners to you alone, and keep doing it after you stop paying for ads.')),
 ('Real interior design websites we run',table(['Firm','Website','What Google shows (28 days to 1 Dec 2026)'],[
   ['Maison Interior Design',MAISON,'930 clicks, 43,192 impressions. New BTO launch pages rank for the project names: "plantation dew floor plan" avg position 4.3, "chencharu acres" 8.8 from 1,137 impressions'],
   ['Interior Empire Group (IEG)',IEG,'New site: BTO, HDB and condo pages plus BTO key collection pages for 2026 to 2028. Too early to report results']],note=NOTE)+
   P(link('/results/','See all our Google results')+' · '+link('/clients/','See every client website'))),
 ('Pages that bring renovation enquiries',cards([
  ('An interior designer website that ranks','Portfolio pages Google can read, a page per home type and real project photos. '+link(H+'interior-designer-website/','What an ID website needs')),
  ('BTO project pages','A page for each new launch, published early, with the official plan and layout ideas. '+link(H+'bto-project-pages/','How BTO pages rank')),
  ('Leads without portals','How your own pages and Google Maps replace paid lead lists. '+link(H+'renovation-leads/','Renovation leads Singapore')),
  ('Licences and facts shown','Your HDB licence number (if you have one) and company details, shown so homeowners can check you.')])),
 ('How it works',steps([
  ('Free check','We search Google Singapore for your services, home types and nearby projects, and show you where you stand.'),
  ('Your projects, your photos','You send project photos and details on WhatsApp. We build portfolio, home type and project pages.'),
  ('New launch pages, early','When HDB announces a launch, we add the project page within days, from the official details.'),
  ('Google Maps','Your Business Profile with the right category, photos and a review link for every handover.'),
  ('Count and improve','We count every WhatsApp tap and recheck rankings every month.')])+AUTHOR),
 ],
 faq_h2='Interior design SEO: your questions',
 faqs=[('How do interior designers in Singapore get clients from Google?','By having pages that match what homeowners search while they plan: their BTO or condo project, their home type ("4 room BTO interior design"), costs, permits and real portfolio projects. A Google Business Profile with reviews from past clients helps you show on Google Maps.'),
  ('Does SEO work better than renovation lead portals?','They do different jobs. Portals sell leads that several firms also get. SEO brings homeowners who found your own pages, so they come to you alone, and the pages keep working without a fee per lead. Many firms use both while their SEO builds.'),
  FAQ_COST,('How long does interior design SEO take?','Your website is usually live within 7 days. New BTO project pages can rank within weeks, because few pages exist for a new project name. Broad terms like "interior designer singapore" take much longer.'),FAQ_GUAR],
 more=MORE,cta_h2='Get homeowners to find your firm',cta_p='WhatsApp Edwin for a free check of where your firm ranks today.')

web=dict(path=H+'interior-designer-website/',crumbs=CR+[('Interior designer website',None)],
 title='Interior Designer Website Singapore: Portfolios That Rank',
 desc='What an interior designer website in Singapore needs to rank and win enquiries: readable portfolio pages, home type pages, licences, WhatsApp. From S$100/month.',
 h1='Interior designer website that ranks on Google',
 lead='Your portfolio, written so Google can read it, with a page per home type and one-tap WhatsApp.',
 wa="Hi Edwin, I'm an interior designer and I'd like a website that ranks on Google.",
 strip_label='What homeowners look for on an ID site',strip=['portfolio','4 room bto','condo','kitchen','cost','licence'],
 img=dict(src='/images/industries/ieg-home.webp',alt='Phone screenshot of ieg-interior.com.sg, the HDB and BTO renovation website Page One built for Interior Empire Group',badge='Client site: <b>Interior Empire Group</b>',cap='ieg-interior.com.sg on a phone, built and run by Page One. Screenshot 5 Dec 2026.'),
 gauges=[('7 days','usually live within',0.6),('S$100','a month, no contract',0.5),('1 page','per project and home type',0.85)],
 og='/images/industries/og-interior-designer-website.jpg',og_alt='Interior designer website in Singapore, built by Page One',
 service_name='Interior Designer Website Singapore',service_type='Website design and management for interior designers',audience=AUD,
 sections=[
 ('Beautiful photos, invisible to Google',P('Most interior design websites are a gallery: big photos, a few words, a contact form. Homeowners love the photos, but Google ranks words. A portfolio page that says "4-room BTO in Tengah, Japandi, 8-week build, kitchen with quartz top" can rank for those searches. A page that only says "Project 12" cannot.',
  MAISON+' has a page per portfolio project and per new launch, which together brought 930 clicks from Google in 28 days. '+IEG+' is built around home types: 3-room, 4-room and 5-room HDB, executive HDB, BTO and condo, each with its own page.')),
 ('What every interior designer website should have',cards([
  ('Portfolio pages with words','Home type, estate, style, scope and timeline for each project, with your real photos and captions that match them.'),
  ('A page per home type','3-room, 4-room, 5-room, executive, condo, landed, commercial. Homeowners search their own home type.'),
  ('Cost guidance','Typical ranges you are comfortable sharing, and what changes the price. "Call for price" loses visitors to firms that answer.'),
  ('Licences and company details','Your HDB licence number if you hold one, your company name and UEN, shown clearly.'),
  ('Planning guides','Permit rules, timelines, key collection checklists. They bring in homeowners early.'),
  ('WhatsApp with the floor plan','A button that asks for the floor plan and key collection date, so your first reply is useful.')])),
 ('Built and managed for you',P('Send us project photos and a few lines on WhatsApp. We write the portfolio pages, add new launch pages as HDB announces them, keep the site fast on phones and fix anything our daily check finds.')+AUTHOR),
 ],
 faq_h2='Interior designer websites: your questions',
 faqs=[('What should an interior designer website include?','Portfolio pages with real text (home type, estate, style, scope, timeline), a page for each home type you do, cost guidance, your licences and company details, planning guides, and a WhatsApp button that asks for the floor plan.'),
  ('Why doesn\'t my portfolio site show up on Google?','Usually because the pages are mostly photos with little text, so Google can\'t tell what each project is. Adding the home type, estate, style and scope to each project page, and linking them from home type pages, fixes most of it.'),
  ('Can I use 3D renders on my website?','Yes, if they are labelled as concept renders and are your own work. Keep real completed-project photos separate and captioned as real.'),
  FAQ_COST,FAQ_GUAR],
 more=MORE,cta_h2='Get a portfolio site that ranks',cta_p='WhatsApp Edwin with a link to your current site or Instagram.')

bto=dict(path=H+'bto-project-pages/',crumbs=CR+[('BTO project pages',None)],
 title='BTO Project Pages for Interior Designers: Rank on Launch Names',
 desc='How Singapore interior designers rank for new BTO launch names and floor plans: a page per project, published early from official HDB details. Real Maison data.',
 h1='BTO project pages that rank on the launch name',
 lead='New BTO owners search their project name and floor plan. Be the interior designer who has the page.',
 wa="Hi Edwin, I'm an interior designer and I'd like BTO project pages that rank on Google.",
 strip_label='Searches new BTO owners type',strip=['chencharu acres','plantation dew floor plan','toa payoh hillside','bto key collection 2026','4 room bto layout','bto interior design'],
 img=dict(src='/images/industries/maison-chencharu.webp',alt='Phone screenshot of the Chencharu Acres BTO page on maisoninteriordesign.sg, built by Page One',badge='Client site: <b>Maison, Chencharu Acres</b>',cap='Maison Interior Design BTO project page on a phone, built and run by Page One. Screenshot 5 Dec 2026.'),
 gauges=[('1,137','impressions, "chencharu acres"*',0.8),('4.3','avg position, "plantation dew floor plan"*',0.9),('930','clicks to the whole site*',0.85)],
 og='/images/industries/og-bto-project-pages.jpg',og_alt='BTO project pages for Singapore interior designers, by Page One',
 service_name='BTO Project Pages for Interior Designers',service_type='SEO pages for new HDB BTO launches',audience=AUD,
 sections=[
 ('Why BTO names are open searches',P('When HDB announces a launch, thousands of future owners start searching its name, its floor plans and its completion date. For a few weeks, very few pages exist for that name. An interior designer who publishes an accurate project page early can rank next to HDB and the property news sites, and stay there while owners plan their renovation, often years before key collection.')),
 ('What it did for Maison Interior Design',P(MAISON+' has a page for each new launch it targets, with the official plan and layout ideas. In the 28 days to 1 Dec 2026, those project names brought searches like these:')+BTO_T),
 ('What goes on a BTO project page',cards([
  ('Official facts only','Project name, town, flat types and the plans HDB has published, with a link to the source and the date checked.'),
  ('Layout ideas per flat type','How you would plan a 4-room or 5-room in that project: where storage goes, how to open up the kitchen. Labelled as concepts.'),
  ('Key collection timing','When owners can expect keys, if HDB has said, and what to do before renovation starts.'),
  ('A WhatsApp for the floor plan','A button that asks for the unit type and key collection date, so the enquiry is ready to quote.')])+
  P('Key collection pages work the same way. '+IEG+' has pages for BTO key collection in 2026, 2027 and 2028, which owners search as their date gets close.')+AUTHOR),
 ],
 faq_h2='BTO project pages: your questions',
 faqs=[('Can an interior designer rank for a BTO project name?','Yes. Maison Interior Design\'s new launch pages were shown 1,137 times for "chencharu acres" and reached an average position of 4.3 for "plantation dew floor plan" in the 28 days to 1 Dec 2026, according to Google Search Console.'),
  ('When should I publish a BTO project page?','As soon as HDB publishes the launch details. The first accurate pages for a new name tend to rank, and owners start researching right away.'),
  ('Can I show the floor plans on my page?','Show what HDB has published, credit the source, and keep your own layout ideas clearly labelled as concepts. Don\'t present a concept render as a real completed home.'),
  FAQ_COST,FAQ_GUAR],
 more=MORE,cta_h2='Get on the next BTO launch first',cta_p='WhatsApp Edwin with the towns and projects you want to target.')

leads=dict(path=H+'renovation-leads/',crumbs=CR+[('Renovation leads without portals',None)],
 title='Renovation Leads Singapore: Your Own Leads, Not Shared Ones',
 desc='How Singapore renovation contractors and interior designers get their own leads from Google instead of shared portal leads: project pages, Google Maps, WhatsApp.',
 h1='Renovation leads in Singapore, without sharing them',
 lead='Leads from your own pages go to you alone. Here is how contractors and ID firms build that pipeline.',
 wa="Hi Edwin, I run a renovation business and I'd like my own leads from Google.",
 strip_label='Searches that turn into renovation leads',strip=['renovation leads singapore','hdb renovation contractor','kitchen renovation cost','toilet renovation hdb','bto renovation package','condo renovation'],
 img=dict(src='/images/industries/ieg-bto.webp',alt='Phone screenshot of the BTO interior design page on ieg-interior.com.sg, built by Page One',badge='Client site: <b>Interior Empire Group</b>',cap='IEG BTO interior design page on a phone, built and run by Page One. Screenshot 5 Dec 2026.'),
 gauges=[('1','firm per lead, yours',0.9),('S$100','a month, no fee per lead',0.5),('930','clicks, Maison, 28 days*',0.85)],
 og='/images/industries/og-renovation-leads.jpg',og_alt='Renovation leads in Singapore from your own website, by Page One',
 service_name='Renovation Lead Generation Singapore',service_type='SEO and Google Maps lead generation for renovation firms',audience=AUD,
 sections=[
 ('Shared leads vs your own leads',table(['','Lead portal or lead list','Your own pages on Google'],[
   ['Who else gets the same homeowner','Often several other firms','Nobody'],
   ['What you pay','Usually per lead or per month','S$100 a month with Page One, no fee per lead'],
   ['What the homeowner saw first','The portal','Your projects and your prices'],
   ['When you stop paying','The leads stop','Pages keep ranking'],
   ['What you learn','Little','Which pages bring WhatsApp taps']])+
  P('Portals are useful while you build your own pipeline. The aim is to need them less each month.')),
 ('Where your own renovation leads come from',cards([
  ('Project and home type pages','Pages for the homes you renovate ("5 room HDB renovation", "condo kitchen") with real projects on them.'),
  ('New launch pages','BTO and condo project pages published early. See '+link(H+'bto-project-pages/','BTO project pages')+'.'),
  ('Google Maps','A complete Business Profile with project photos and reviews after every handover.'),
  ('Cost and permit guides','Homeowners compare costs and check permit rules before they call. Answer them and they call you.'),
  ('WhatsApp on every page','One tap, pre-filled with the home type and key date, so leads arrive ready to quote.'),
  ('Every tap counted','We count WhatsApp and call taps per page, so you know which pages make money.')])),
 ('What it looks like in numbers',P(MAISON+' got 930 clicks from Google in the 28 days to 1 Dec 2026 ('+GSC+'), with no fee per lead. Clicks are not the same as signed jobs, so we count WhatsApp taps too and you tell us which ones became projects.')+AUTHOR),
 ],
 faq_h2='Renovation leads: your questions',
 faqs=[('How do renovation contractors get leads in Singapore?','Mostly from referrals, lead portals, ads and Google. Leads from your own website and Google Maps profile are not shared with other firms, and the pages keep working without a fee per lead.'),
  ('Are renovation lead portals worth it?','They can fill your calendar while your own pages build, but the same homeowner is often sent to several firms. Most firms do best using portals less as their own Google leads grow.'),
  ('How many leads will I get from SEO?','It depends on your area, your home types and your competition, so nobody can honestly promise a number. We show you the clicks and WhatsApp taps every month so you can judge.'),
  FAQ_COST,FAQ_GUAR],
 more=MORE,cta_h2='Get leads that are yours alone',cta_p='WhatsApp Edwin for a free check of where your firm ranks today.')
PAGES=[hub,web,bto,leads]
