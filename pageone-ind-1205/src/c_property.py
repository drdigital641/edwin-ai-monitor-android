from blocks import *
from engine import PRICE_A, AUTHOR
H='/industries/property-agent/'
CR=[('Home','/'),('Industries','/industries/'),('Property agents',H)]
AUD='Property agents and real estate salespersons in Singapore'
ALICIA=link('https://aliciaongproperty.com/','aliciaongproperty.com',True)
LILIAN=link('https://lilianproperties.com/','lilianproperties.com',True)
JAYVEN=link('https://jayvenang.sg/','jayvenang.sg',True)
CEA_PDF='https://www.cea.gov.sg/docs/default-source/consumers/advertising-guidelines.pdf'
MORE='More for property agents: '+' · '.join([link(H,'SEO for property agents'),link(H+'website/','Property agent website'),link(H+'new-launch-pages/','New launch pages'),link(H+'cea-advertising-guidelines-website/','CEA advertising rules online'),link('/clients/','Client websites we run'),link('/pricing/','Pricing'),link('/industries/','All industries')])
FAQ_COST=('How much does SEO and a website cost for a property agent?',PRICE_A)
FAQ_GUAR=('Can you guarantee my page will be #1 on Google?','No. Nobody can honestly guarantee a Google ranking. We show you the work, your positions and your WhatsApp tap count every month, so you can judge the results yourself.')
hub=dict(path=H,crumbs=CR,
 title='SEO for Property Agents Singapore: Get Found Beyond Portals',
 desc='SEO and a personal website for Singapore property agents: area, project and CEA-ready pages that rank on Google and ChatGPT. From S$100/month. WhatsApp Edwin.',
 h1='SEO for property agents in Singapore',
 lead='Your own website, ranking for your estates, projects and services, so sellers and buyers find you and not only the portal. From S$100 a month.',
 wa="Hi Edwin, I'm a property agent and I'd like to get found on Google.",
 strip_label='Searches buyers and sellers type',strip=['sell hdb punggol','d15 condo agent','new launch 2026','cea public register','landlord rental agent','one chuan grove brochure'],
 img=dict(src='/images/industries/alicia-home.webp',alt='Phone screenshot of aliciaongproperty.com, the website Page One built and runs for property agent Alicia Ong',badge='Client site: <b>Alicia Ong Property</b>',cap='aliciaongproperty.com on a phone, built and run by Page One. Screenshot 5 Dec 2026.'),
 gauges=[('7,693','Google impressions, Alicia Ong*',0.75),('50','clicks from Google*',0.45),('7.9','avg position, "cea public register"*',0.8)],
 og='/images/industries/og-property-agent.jpg',og_alt='SEO for property agents in Singapore by Page One, with a client website on a phone',
 service_name='SEO for Property Agents Singapore',service_type='Search engine optimisation and websites for property agents',audience=AUD,
 sections=[
 ('Portals list your listings. Google finds you.',P('Buyers and sellers search for things the portals don\'t answer well: an agent who knows their estate, a new launch\'s floor plans, how to check an agent on the CEA register, what selling an HDB flat involves. Each of those searches can land on your own website, with your name, your CEA number and a WhatsApp button.',
   'Page One builds that website and keeps adding to it: one page per area and district you farm, one page per project you market, and guides that answer what your clients ask you every week. We run it on the same system for every agent below, so you can check it before you pay anything.')+AUTHOR),
 ('Real property agent websites we run',P('These are live websites Page One built and manages. Numbers are from each site\'s own Google Search Console.')+
   table(['Agent','Website','What Google shows (28 days to 1 Dec 2026)'],[
    ['Alicia Ong (ERA)',ALICIA,'7,693 impressions, 50 clicks. "cea public register": average position 7.9 from 1,064 impressions'],
    ['Ng Li Lian (PropNex), East Coast',LILIAN,'1,110 impressions, 12 clicks in its first weeks. Project searches like "one chuan grove brochure" around position 10'],
    ['Jayven Ang (PropNex), new launches',JAYVEN,'Live since Nov 2026: new launches by month and district. Too early to report results']],
    note='Source: '+GSC+'. Average position is Google\'s own average across all times the site was shown. Results vary by agent and market.')+
   P(link('/results/','See all our Google results')+' · '+link('/clients/','See every client website'))),
 ('Three things a property agent site needs to rank',cards([
   ('A proper agent website',f'Your areas, property types and services, with your CEA details shown the way the rules ask. {link(H+"website/","What a property agent website needs")}'),
   ('Pages for every new launch',f'Buyers search the project name, the floor plan and the brochure. A page per project catches those searches. {link(H+"new-launch-pages/","How new launch pages rank")}'),
   ('CEA-ready from day one',f'Name, registration number, agency and licence number on every page, and factual wording. {link(H+"cea-advertising-guidelines-website/","CEA advertising rules online")}'),
   ('Guides clients search for','Selling steps, stamp duty, landlord questions, area guides. Each one is a new way into your site, written in plain English.')])),
 ('What we set up, step by step',steps([
   ('Free check','We search Google Singapore for your name, your areas and your projects, and show you where you appear today.'),
   ('Your site, built for your farm','Area, district and project pages, your CEA details, your photos and a WhatsApp button on every page.'),
   ('Google Business Profile','Set up or fixed, so your name search shows your profile, reviews and website.'),
   ('New pages every week','Guides and project pages added on a schedule, each linked into the right area page.'),
   ('Every tap counted','We count WhatsApp and call taps, and recheck rankings, so you see which pages bring enquiries.')])),
 ],
 faq_h2='Property agent SEO: your questions',
 faqs=[('Do property agents in Singapore need SEO if they use PropertyGuru or 99.co?','Portals bring buyers to listings. SEO brings people to you: sellers looking for an agent who knows their estate, buyers researching a new launch, and anyone who searches your name. Both work together.'),
  ('What does SEO for a property agent cover?','Your own website with one page per area, district and project you work on, your CEA details shown clearly, a Google Business Profile, guides that answer client questions, and monthly checks of where you rank and how many people WhatsApp you.'),
  FAQ_COST,('How long before my site shows up on Google?','Your website is usually live within 7 days. Your name usually shows first. Project and area searches build over weeks to months, depending on competition. Alicia Ong\'s site, live since Aug 2026, was shown 7,693 times on Google in the 28 days to 1 Dec 2026.'),
  FAQ_GUAR],
 more=MORE,cta_h2='Get found by buyers and sellers',cta_p='WhatsApp Edwin for a free check of where your name and your areas rank today.')

web=dict(path=H+'website/',crumbs=CR+[('Property agent website',None)],
 title='Property Agent Website Singapore: What It Needs to Rank',
 desc='What a property agent website in Singapore needs: CEA details, area and project pages, fast mobile pages and WhatsApp. Built and managed from S$100/month.',
 h1='Property agent website in Singapore: what it needs',
 lead='A personal website that Google can rank and clients can trust, with your CEA details, your areas and one-tap WhatsApp.',
 wa="Hi Edwin, I'm a property agent and I'd like a website that ranks on Google.",
 strip_label='What clients look for on an agent site',strip=['your CEA number','areas you cover','past transactions','new launches','how to sell my HDB','WhatsApp me'],
 img=dict(src='/images/industries/lilian-home.webp',alt='Phone screenshot of lilianproperties.com, the East Coast property agent website Page One built for Ng Li Lian',badge='Client site: <b>Ng Li Lian, East Coast</b>',cap='lilianproperties.com on a phone, built and run by Page One. Screenshot 5 Dec 2026.'),
 gauges=[('7 days','usually live within',0.6),('S$100','a month, no contract',0.5),('1 page','per area and project',0.85)],
 og='/images/industries/og-property-agent-website.jpg',og_alt='Property agent website in Singapore, built by Page One',
 service_name='Property Agent Website Singapore',service_type='Website design and management for property agents',audience=AUD,
 sections=[
 ('A template site is not enough',P('Most agent websites are one page: a photo, a list of listings and a contact form. Google has nothing to rank on a page like that except your name. A website that brings in new clients needs pages that match what people actually type: the estate, the district, the project, the question.',
  'We build each agent site around their own patch. '+LILIAN+' is built around District 14, 15 and 16 in the East Coast, with an area guide for each. '+JAYVEN+' is built around new launches, sorted by launch month and district. '+ALICIA+' is built around services (buying, selling, rental management) plus commercial and industrial property.')),
 ('What every property agent website should have',cards([
  ('Your CEA details, clearly','Your name, CEA registration number, agency name and agency licence number, on every page, as CEA\'s advertising guidelines ask.'),
  ('Area and district pages','One page per estate or district you farm, with what you know about it: schools, MRT, recent launches, what sells.'),
  ('Project pages','A page per new launch or condo you market, with the facts buyers search for. See '+link(H+'new-launch-pages/','new launch pages')+'.'),
  ('Guides that answer questions','Selling steps, timelines, landlord duties. Each guide is a new search you can be found for.'),
  ('Fast on a phone','Most visitors are on phones. Pages load fast, with no pop-ups and a WhatsApp button that is always in reach.'),
  ('Your own domain','yourname.sg or yourname.com, so the site stays yours if you change agency.')])),
 ('Your own site vs a portal profile',table(['','Portal profile','Your own website'],[
   ['Who the visitor compares you with','Every other agent on the same page','Only you'],
   ['Ranks for your area and project searches','Rarely, as you','Yes, one page each'],
   ['Shows up when someone searches your name','Sometimes','Yes'],
   ['Stays with you if you change agency','No','Yes, it is your domain'],
   ['Counts who messages you','No','Yes, every WhatsApp tap']])+AUTHOR),
 ],
 faq_h2='Property agent websites: your questions',
 faqs=[('What should a property agent website include in Singapore?','Your name, CEA registration number, agency and licence number, the areas and property types you cover, a page for each project you market, guides that answer client questions, and a WhatsApp button. Keep claims factual and current.'),
  ('Can I build it on a free template?','You can, but a one-page template rarely ranks for anything except your name. Google needs a separate page for each area, project and question. We build and add those pages for you every month.'),
  ('Can I keep the website if I change agency?','Yes. The domain is registered in your name. We update the agency details on every page when you move.'),
  FAQ_COST,FAQ_GUAR],
 more=MORE,cta_h2='Get a property agent website that ranks',cta_p='WhatsApp Edwin. Tell him your areas and he will show you what people search there.')

nl=dict(path=H+'new-launch-pages/',crumbs=CR+[('New launch pages',None)],
 title='New Launch Pages for Property Agents: Rank for Project Names',
 desc='How Singapore property agents rank for new launch searches: a page per project with floor plans, brochure and prices from the developer. From S$100/month.',
 h1='New launch pages that rank for the project name',
 lead='Buyers search the project name, the floor plan and the brochure. One page per project puts you in those searches.',
 wa="Hi Edwin, I'm a property agent and I market new launches. I'd like project pages that rank on Google.",
 strip_label='Searches buyers type for a new launch',strip=['one chuan grove brochure','new launch district 15','floor plan','showflat booking','new launches 2027','ec launch'],
 img=dict(src='/images/industries/jayven-new-launches.webp',alt='Phone screenshot of the new launches page on jayvenang.sg, built by Page One for PropNex agent Jayven Ang',badge='Client site: <b>Jayven Ang, new launches</b>',cap='jayvenang.sg new launches page on a phone, built and run by Page One. Screenshot 5 Dec 2026.'),
 gauges=[('1','page per project',0.9),('3','ways in: name, district, month',0.7),('~10','position for "one chuan grove brochure"*',0.65)],
 og='/images/industries/og-new-launch-pages.jpg',og_alt='New launch project pages for Singapore property agents, by Page One',
 service_name='New Launch Project Pages for Property Agents',service_type='SEO pages for new launch condominium marketing',audience=AUD,
 sections=[
 ('Why project names are the easiest searches to win',P('A new launch name is a search with almost no history: when a project is announced, nobody has a page for it yet. The developer\'s site and the portals take some of the results, but agent pages with real facts (location, site plan, unit mix, launch timing, brochure) can rank too, if they are published early and kept up to date.',
  'We have seen this on our own client sites. '+LILIAN+' was shown for project searches like "one chuan grove brochure" around position 10 within its first weeks ('+GSC+'). On an interior design site we run, project-name pages for new HDB BTO launches brought 930 clicks in the same 28 days. See '+link('/industries/renovation-contractor/bto-project-pages/','BTO project pages')+'.')),
 ('How we structure new launch pages',cards([
  ('One page per project','Name, address, developer, tenure, unit types, nearby MRT and schools, launch timing. Facts from the developer\'s official materials only.'),
  ('By district and region','Each project links into its district page ("new launches District 15") and region page, which rank for the wider searches.'),
  ('By launch month','A "launching this month" page for buyers who are ready now. '+JAYVEN+' sorts launches by month and by district.'),
  ('Brochure and floor plan requests','A WhatsApp button that asks for the brochure or the floor plan you want, so the enquiry reaches you, not a form inbox.')])),
 ('Keeping it accurate',P('Project pages only help if they are right. We write from the developer\'s published details, show the date each page was last checked, and never invent prices or availability. If the developer has not published a figure, the page says so and asks the buyer to WhatsApp you. Your CEA details sit on every page. See '+link(H+'cea-advertising-guidelines-website/','CEA advertising rules online')+'.')+AUTHOR),
 ],
 faq_h2='New launch pages: your questions',
 faqs=[('Can a property agent rank for a new launch project name?','Yes, especially early. When a launch is announced, few pages exist for its name. An agent page with accurate project facts, published early and linked from district pages, can rank alongside the developer and the portals.'),
  ('What should a new launch page include?','The official project name, location, developer, tenure, unit types, nearby MRT and schools, launch timing, and a way to ask for the brochure or floor plans. Use only facts the developer has published, and show when the page was last checked.'),
  ('How many project pages should I have?','One for each project you actively market, plus district and region pages that list them. Old projects can stay up as resale guides.'),
  FAQ_COST,FAQ_GUAR],
 more=MORE,cta_h2='Get your launches found first',cta_p='WhatsApp Edwin with the projects you are marketing this quarter.')

cea=dict(path=H+'cea-advertising-guidelines-website/',crumbs=CR+[('CEA advertising rules online',None)],
 title='CEA Advertising Guidelines for Your Website and Google Profile',
 desc='How Singapore property agents can follow CEA advertising guidelines on their own website and Google profile: details to show, claims to avoid, and checks.',
 h1='CEA advertising guidelines for your website',
 lead='The details CEA expects on your ads, and how we put them on every page of your website and Google profile.',
 wa="Hi Edwin, I'm a property agent and I'd like a website that follows the CEA advertising guidelines.",
 strip_label='Searches about CEA and agents',strip=['cea advertising guidelines','cea public register','cea register','agent cea check','cea marketing guidelines'],
 img=dict(src='/images/industries/alicia-home.webp',alt='Phone screenshot of aliciaongproperty.com, a property agent website built by Page One with CEA details shown',badge='Client site: <b>Alicia Ong Property</b>',cap='aliciaongproperty.com on a phone, built and run by Page One. Screenshot 5 Dec 2026.'),
 gauges=[('1,064','impressions, "cea public register"*',0.7),('7.9','average position*',0.8),('Every page','shows your CEA details',0.95)],
 og='/images/industries/og-cea-advertising.jpg',og_alt='CEA advertising guidelines for property agent websites, by Page One',
 service_name='CEA-ready Property Agent Websites',service_type='Websites and SEO for property agents, following CEA advertising guidelines',audience=AUD,
 sections=[
 ('Your website is advertising',P('The Council for Estate Agencies (CEA) publishes '+link(CEA_PDF,'advertising guidelines for estate agents and salespersons',True)+'. A personal website, a Google Business Profile and social posts are all ways you advertise yourself, so it is sensible to build them to the same standard as a flyer or a portal listing.',
  'This page explains how we build for that. It is not legal advice: your agency\'s compliance team and the current CEA guidelines have the final word, and we change any wording they ask us to.')),
 ('What we show on every page',cards([
  ('Your name and CEA registration number','In the header or footer of every page, and on your contact page, so nobody has to hunt for it.'),
  ('Your agency\'s name and licence number','Next to your own details, and updated on every page if you move agency.'),
  ('Your contact number','The same number on the site, your Google profile and your name card.'),
  ('A link to the CEA Public Register','So visitors can check you themselves. That builds trust, and people search for it: Alicia Ong\'s site was shown 1,064 times for "cea public register" in 28 days.')])),
 ('Wording we keep factual',P('We avoid claims that cannot be checked, such as "No.1 agent" or "guaranteed sale", and we do not put transaction figures, testimonials or awards on a page unless you give us the source and they are yours to use. Listings show the details the seller or landlord has agreed to. When a figure is not available, the page says "WhatsApp me for details" instead of guessing.')+
  P('Check the current rules yourself at '+link('https://www.cea.gov.sg/','cea.gov.sg',True)+'. If CEA updates its guidelines, tell us and we will update every page in one go.')+AUTHOR),
 ],
 faq_h2='CEA rules online: your questions',
 faqs=[('Do CEA advertising guidelines apply to my own website?','Your website advertises you and your services, so build it to the same standard as your other ads. Show your name, CEA registration number, agency name and licence number, and keep claims factual. Check the current CEA guidelines and your agency\'s compliance rules for the final word.'),
  ('Where should my CEA registration number appear?','On every page, usually in the header or footer, and on your contact page and Google Business Profile. We add it to the site template so it is never missed.'),
  ('Can I show my past transactions and reviews?','Only if they are yours to use and you can back them up. We show them with the date and source, and leave them out if not.'),
  ('Is this page legal advice?','No. It explains how Page One builds agent websites. Your agency\'s compliance team and the current CEA guidelines decide what is allowed.'),
  FAQ_COST],
 more=MORE,cta_h2='Get a website your compliance team will approve',cta_p='WhatsApp Edwin. Send your agency\'s guidelines and we will build to them.')
PAGES=[hub,web,nl,cea]
