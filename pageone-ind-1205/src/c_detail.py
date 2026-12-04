from blocks import *
from engine import PRICE_A
H='/industries/car-detailing/'
CR=[('Home','/'),('Industries','/industries/'),('Car detailing',H)]
AUD='Car detailing, car grooming, coating and mobile car wash businesses in Singapore'
CLEANIC=link('https://cleanicdetailing.com/','cleanicdetailing.com',True)
KLAR=link('https://klardetails.com.sg/','klardetails.com.sg',True)
MORE='More for car detailers: '+' · '.join([link(H,'Car detailing SEO'),link(H+'website/','Car detailing website'),link(H+'mobile-car-grooming/','Mobile car grooming marketing'),link(H+'coating-seo/','Ceramic and graphene coating SEO'),link('/automotive-seo-singapore/','Automotive SEO'),link('/pricing/','Pricing')])
FAQ_COST=('How much does SEO cost for a car detailing business?',PRICE_A)
FAQ_GUAR=('Can you guarantee my business will be #1 on Google?','No. Nobody can honestly guarantee a Google ranking. We show you the work, your positions and your WhatsApp tap count every month, so you can judge the results yourself.')
NOTE='Source: '+GSC+'. Average position is Google\'s own average across all times the site was shown.'
hub=dict(path=H,crumbs=CR,
 title='Car Detailing SEO Singapore: More Bookings From Google',
 desc='Car detailing SEO in Singapore: service, price and area pages that rank on Google Maps and ChatGPT, tested on real detailers. From S$100/month. WhatsApp Edwin.',
 h1='Car detailing SEO in Singapore',
 lead='Get your polishing, coating and interior jobs found on Google and Google Maps, the way drivers search for them. From S$100 a month.',
 wa="Hi Edwin, I run a car detailing business and I'd like more bookings from Google.",
 strip_label='Searches drivers type',strip=['car wash singapore','interior car cleaning','ceramic coating price','car fumigation','mobile car detailing','graphene vs ceramic'],
 img=dict(src='/images/industries/cleanic-home.webp',alt='Phone screenshot of cleanicdetailing.com, the car detailing website Page One built and runs for Cleanic Detailing',badge='Client site: <b>Cleanic Detailing</b>',cap='cleanicdetailing.com on a phone, built and run by Page One. Screenshot 5 Dec 2026.'),
 gauges=[('475','Google clicks, Cleanic, 28 days*',0.8),('36,399','Google impressions*',0.85),('1.8','avg position, "interior car cleaning"*',0.95)],
 og='/images/industries/og-car-detailing.jpg',og_alt='Car detailing SEO in Singapore by Page One, with a client website on a phone',
 service_name='Car Detailing SEO Singapore',service_type='Search engine optimisation for car detailing and grooming businesses',audience=AUD,
 sections=[
 ('Detailing is searched job by job',P('Drivers don\'t search "car detailing" and stop there. They type the job ("interior car cleaning", "car fumigation"), the product ("graphene coating"), the comparison ("graphene vs ceramic coating"), the price ("car grooming price") and the place ("car wash Toh Guan"). Each of those needs its own page with your real prices, your own photos and a WhatsApp button.',
  'We started this in our founder\'s own workshop: Edwin has run Edwin Garage in Ang Mo Kio since 2010. The same system now runs two detailing businesses, with the numbers below.')),
 ('Real car detailing websites we run',table(['Business','Website','What Google shows (28 days to 1 Dec 2026)'],[
   ['Cleanic Detailing (mobile grooming and fumigation)',CLEANIC,'475 clicks, 36,399 impressions. "interior car cleaning" avg position 1.8, "car deep cleaning service" 2.9, "car wash singapore" 4.1, "mobile car detailing singapore" 4.9'],
   ['Klar Details (Toh Guan, coatings)',KLAR,'Live since 1 Nov 2026. 51 clicks, 6,383 impressions. "graphene coating" avg position 8.4, "graphene vs ceramic coating" 7.6']],note=NOTE)+
   P(link('/results/','See all our Google results')+' · '+link('/automotive-seo-singapore/case-studies/','Automotive case studies'))),
 ('Pages that bring detailing bookings',cards([
  ('A detailing website built to rank','One page per job, a price page and before-and-after photos. '+link(H+'website/','What a car detailing website needs')),
  ('Mobile grooming without a shopfront','How a mobile service gets found island-wide on Google and Google Maps. '+link(H+'mobile-car-grooming/','Mobile car grooming marketing')),
  ('Coating searches','Ceramic, graphene and paint protection: the research searches before a big-ticket job. '+link(H+'coating-seo/','Coating SEO')),
  ('Google Maps','Your Business Profile with the right category, service area, photos and a review link after every job.')])),
 ('How it works',steps([
  ('Free check','We search Google Singapore for your main jobs and areas, and show you where you rank today.'),
  ('Your jobs, your prices','You send prices and job photos on WhatsApp. We build one page per job, with a price box.'),
  ('Google Maps','We fix your Business Profile and give you a review link to send after every job.'),
  ('Answers drivers search for','Guides like "how to remove water spots" or "graphene vs ceramic coating", each with your WhatsApp button.'),
  ('Count and improve','We count every WhatsApp tap, recheck rankings and improve pages that aren\'t moving.')])+AUTHOR),
 ],
 faq_h2='Car detailing SEO: your questions',
 faqs=[('How do car detailing businesses get customers from Google?','By having a page for each job drivers search for (interior cleaning, polishing, coating, fumigation), with real prices and photos, plus a Google Business Profile with reviews. Guides that answer questions like "graphene vs ceramic coating" bring in drivers who are still deciding.'),
  ('Does SEO work for a mobile car grooming service?','Yes. Cleanic Detailing has no shopfront and got 475 clicks from Google in the 28 days to 1 Dec 2026. A mobile service sets a service area on Google Maps and uses job and area pages instead of a shop address.'),
  FAQ_COST,('How long does it take?','Your website is usually live within 7 days. Klar Details went live on 1 Nov 2026 and was shown 6,383 times on Google in its first month. Broad terms like "car detailing singapore" take longer than job and product searches.'),FAQ_GUAR],
 more=MORE,cta_h2='Get your detailing jobs found',cta_p='WhatsApp Edwin for a free check of where your business ranks today.')

web=dict(path=H+'website/',crumbs=CR+[('Car detailing website',None)],
 title='Car Detailing Website Singapore: Built to Get Bookings',
 desc='What a car detailing website in Singapore needs to get bookings: job pages, price box, before-and-after photos, WhatsApp. Built and managed from S$100/month.',
 h1='Car detailing website that gets bookings',
 lead='One page per job, real prices and your own photos, with a WhatsApp button that asks for the car model.',
 wa="Hi Edwin, I run a car detailing business and I'd like a website that brings bookings.",
 strip_label='What drivers look for on a detailer site',strip=['price list','before and after','how long it takes','which coating','location','WhatsApp booking'],
 img=dict(src='/images/industries/klar-graphene.webp',alt='Phone screenshot of a graphene coating offer page on klardetails.com.sg, built by Page One',badge='Client site: <b>Klar Details</b>',cap='klardetails.com.sg on a phone, built and run by Page One. Screenshot 5 Dec 2026.'),
 gauges=[('7 days','usually live within',0.6),('S$100','a month, no contract',0.5),('1 page','per detailing job',0.85)],
 og='/images/industries/og-car-detailing-website.jpg',og_alt='Car detailing website in Singapore, built by Page One',
 service_name='Car Detailing Website Singapore',service_type='Website design and management for car detailing businesses',audience=AUD,
 sections=[
 ('Most detailing sites are an Instagram feed',P('Photos sell detailing, but Google can\'t read a photo grid. A website that brings bookings needs text pages Google can match to searches, with the photos on them. '+KLAR+' has a page for each service, a price page, area pages for Jurong East, Clementi and Bukit Batok, and guides such as "car polishing vs waxing vs ceramic coating". '+CLEANIC+' has a page for each kind of interior problem, from cockroaches to wet carpet smell.')),
 ('What every car detailing website should have',cards([
  ('One page per job','Polishing, coating, interior cleaning, fumigation, engine bay: each with what is included, how long it takes and your price.'),
  ('A clear price page','Prices by car size or package. Pages with prices get far more WhatsApp messages than "call for price".'),
  ('Your own before-and-after photos','Captioned with the car model and the job. No stock photos.'),
  ('WhatsApp that asks the right question','The button pre-fills "car model and job", so you can quote in one reply.'),
  ('Area pages','The estates near you, or the whole island if you are mobile. See '+link(H+'mobile-car-grooming/','mobile car grooming')+'.'),
  ('Guides drivers search for','Water spots, bird droppings, coating comparisons. Each guide ends with your price box.')])),
 ('Built and managed for you',P('You send prices, photos and job details on WhatsApp. We build the pages, keep them fast on phones, add new guides every few days and fix anything our daily check finds. You don\'t log in to anything.')+AUTHOR),
 ],
 faq_h2='Car detailing websites: your questions',
 faqs=[('What should a car detailing website include?','A page for each job, a clear price page, your own before-and-after photos, your location or service area, guides that answer common questions, and a WhatsApp button that asks for the car model.'),
  ('Do I need a website if I have Instagram?','Instagram shows your work to followers. A website gets you found by drivers who search Google for a job right now. Most bookings from search come through a website and Google Maps, not social media.'),
  ('Should I show prices?','Yes, as ranges or packages by car size. It filters out time-wasters and brings more messages from people ready to book.'),
  FAQ_COST,FAQ_GUAR],
 more=MORE,cta_h2='Get a detailing website that books jobs',cta_p='WhatsApp Edwin with your price list and a few job photos.')

mob=dict(path=H+'mobile-car-grooming/',crumbs=CR+[('Mobile car grooming marketing',None)],
 title='Mobile Car Grooming Marketing Singapore: Get Found Island-Wide',
 desc='How a mobile car grooming or car wash service in Singapore gets found on Google and Google Maps without a shopfront: service area, job and area pages.',
 h1='Mobile car grooming marketing in Singapore',
 lead='No shopfront, no problem. How a mobile service gets found island-wide on Google and Google Maps.',
 wa="Hi Edwin, I run a mobile car grooming service and I'd like more customers from Google.",
 strip_label='Searches for mobile services',strip=['mobile car wash','mobile car detailing singapore','car grooming at home','car fumigation','car cleaning services','24 hours car cleaning'],
 img=dict(src='/images/industries/cleanic-fumigation.webp',alt='Phone screenshot of a car cockroach fumigation guide on cleanicdetailing.com, built by Page One',badge='Client site: <b>Cleanic Detailing</b>',cap='A Cleanic Detailing job page on a phone, built and run by Page One. Screenshot 5 Dec 2026.'),
 gauges=[('393','clicks from phones, Cleanic*',0.75),('7.3','avg position on phones*',0.85),('2.9','avg position, "car deep cleaning service"*',0.9)],
 og='/images/industries/og-mobile-car-grooming.jpg',og_alt='Mobile car grooming marketing in Singapore, by Page One',
 service_name='Mobile Car Grooming Marketing Singapore',service_type='SEO and Google Maps marketing for mobile car grooming services',audience=AUD,
 sections=[
 ('How a mobile service shows up on Google Maps',P('Google lets a business with no customer-facing address set a service area instead. Your Business Profile then shows for searches in those areas without showing your home address. Get the main category right (for example car detailing service), add every service, upload real job photos and ask every customer for a review.',
  'The map is only half of it. The other half is your website: a page per job and pages for the areas you cover, so Google has something to rank when someone types "mobile car wash Tampines" or "car fumigation".')),
 ('What it did for Cleanic Detailing',P(CLEANIC+' is a mobile grooming and fumigation service with no shopfront. Its site has a page for each problem drivers search for: cockroaches, vomit, pet hair, wet carpet smell, sand, steam cleaning.')+
  table(['Search (Google Singapore)','Average position'],[['interior car cleaning','<b>1.8</b>'],['car cleaning services','2.2'],['car deep cleaning service','2.9'],['fumigation car singapore','3.7'],['car wash singapore','4.1'],['best car grooming singapore','4.3'],['mobile car wash','4.5'],['mobile car detailing singapore','4.9']],note=NOTE+' Of Cleanic\'s 475 clicks in that period, 393 came from phones.')),
 ('The mobile service checklist',steps([
  ('Service area, not address','Set a service area on Google and hide the address. Use the same phone number everywhere.'),
  ('One page per problem','Drivers search the problem ("cockroach in car", "vomit cleaning"). Answer it, show the price, offer the WhatsApp.'),
  ('Say how fast you come','If you do same-day or late-night jobs, say so on every page. That is what urgent searchers want.'),
  ('Reviews after every job','Send the review link on WhatsApp right after the job, while the car still smells new.'),
  ('Count every tap','We count every WhatsApp and call tap so you can see which pages bring jobs.')])+AUTHOR),
 ],
 faq_h2='Mobile car grooming: your questions',
 faqs=[('Can a mobile car wash show on Google Maps without a shop address?','Yes. Google lets service-area businesses hide their address and set the areas they serve instead. You still need a real Business Profile, the right category and genuine reviews.'),
  ('How does a mobile car grooming service get customers online?','A Google Business Profile with a service area, plus a website with a page for each job and problem drivers search for, real prices and a WhatsApp button. Cleanic Detailing got 475 clicks from Google this way in the 28 days to 1 Dec 2026.'),
  ('Should I make pages for each area?','Only for areas you really serve, and only if each page says something useful for that area (for example car park access or how fast you get there). Thin copies of the same page don\'t help.'),
  FAQ_COST,FAQ_GUAR],
 more=MORE,cta_h2='Get your mobile service found island-wide',cta_p='WhatsApp Edwin with the jobs you do and the areas you cover.')

coat=dict(path=H+'coating-seo/',crumbs=CR+[('Coating SEO',None)],
 title='Ceramic & Graphene Coating SEO: Win the Research Searches',
 desc='How coating and paint protection shops in Singapore rank for ceramic and graphene coating searches: comparison guides, price pages and proof photos.',
 h1='Ceramic and graphene coating SEO',
 lead='Coating is a big-ticket job that drivers research first. Be the page that answers their questions.',
 wa="Hi Edwin, I sell car coatings and I'd like more coating customers from Google.",
 strip_label='Searches before a coating job',strip=['graphene coating','graphene vs ceramic coating','ceramic coating price','how long does coating last','polishing vs waxing','coating for new car'],
 img=dict(src='/images/industries/klar-graphene.webp',alt='Phone screenshot of the graphene bonnet trial page on klardetails.com.sg, built by Page One',badge='Client site: <b>Klar Details</b>',cap='Klar Details graphene trial page on a phone, built and run by Page One. Screenshot 5 Dec 2026.'),
 gauges=[('110','impressions, "graphene coating"*',0.55),('8.4','avg position*',0.75),('5.1','avg position, "graphene coating vs ceramic coating"*',0.85)],
 og='/images/industries/og-coating-seo.jpg',og_alt='Ceramic and graphene coating SEO for Singapore detailers, by Page One',
 service_name='Car Coating SEO Singapore',service_type='SEO for ceramic, graphene and paint protection coating businesses',audience=AUD,
 sections=[
 ('Coating buyers search before they buy',P('Nobody books a coating on impulse. Drivers compare coating types, ask how long each lasts, check prices and look for real results first. Those research searches are where a coating shop can win: the big brands and marketplaces chase the broad terms, but comparison and "how long" questions are often answered by forums.',
  KLAR+' went live on 1 Nov 2026. In its first month it was shown 110 times for "graphene coating" at an average position of 8.4, and around positions 5 to 8 for "graphene vs ceramic coating" searches ('+GSC+').')),
 ('Coating pages we build',cards([
  ('Comparison guides','Graphene vs ceramic, polishing vs waxing vs coating: honest answers in plain English, with your recommendation and price box.'),
  ('A price page per coating','By car size and package, with what is included and how long the job takes.'),
  ('A trial or entry offer page','A small first job (for example one panel) lets drivers see the result before the full coating. Klar runs one.'),
  ('Proof photos','Your own water-beading and before-and-after photos, captioned with the car model and the date.'),
  ('Care guides','Water spots, bird droppings, washing a coated car. They bring searches all year and remind owners to come back.'),
  ('Brand and warranty facts','Only what the coating brand actually publishes. No made-up hardness ratings or lifetimes.')])),
 ('Keep the claims honest',P('Coating marketing is full of numbers nobody can check. We only publish durability, hardness or warranty figures that the product maker has published, with a link, and we describe your own results with your own photos. That keeps your pages trustworthy, which matters for Google as much as for buyers.')+AUTHOR),
 ],
 faq_h2='Coating SEO: your questions',
 faqs=[('How do I get more ceramic or graphene coating customers from Google?','Publish pages that answer what drivers research before they buy: comparisons, prices, how long it lasts, how to care for it. Add your own proof photos and a WhatsApp button on each page, and keep your Google Business Profile updated with coating jobs.'),
  ('Should I write about graphene vs ceramic coating?','Yes. It is a common research search. An honest comparison with your own recommendation and price box can rank and bring in drivers who are ready to decide.'),
  ('Can I publish the coating brand\'s durability claims?','Only what the brand actually publishes, with a link, and say it is the maker\'s figure. Describe your own results with your own photos.'),
  FAQ_COST,FAQ_GUAR],
 more=MORE,cta_h2='Get coating buyers to find you first',cta_p='WhatsApp Edwin with the coatings you sell and your price list.')
PAGES=[hub,web,mob,coat]
