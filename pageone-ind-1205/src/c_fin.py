from blocks import *
from engine import PRICE_A
H='/industries/financial-adviser/'
CR=[('Home','/'),('Industries','/industries/'),('Financial advisers',H)]
AUD='Financial advisers, financial consultants and insurance agents in Singapore'
DANNY=link('https://dannychuafinancial.com/','dannychuafinancial.com',True)
MAS_GL='https://www.mas.gov.sg/news/media-releases/2025/initiatives-to-promote-responsible-online-financial-content'
MORE='More for financial advisers: '+' · '.join([link(H,'SEO for financial advisers'),link(H+'website/','Financial adviser website'),link(H+'mas-digital-advertising-guidelines/','MAS digital advertising rules online'),link(H+'insurance-agent-marketing/','Insurance agent marketing'),link('/clients/','Client websites we run'),link('/pricing/','Pricing')])
FAQ_COST=('How much does SEO cost for a financial adviser?',PRICE_A)
FAQ_GUAR=('Can you guarantee I will be #1 on Google?','No. Nobody can honestly guarantee a Google ranking. We show you the work, your positions and your WhatsApp tap count every month, so you can judge the results yourself.')
NOTE='Source: '+GSC+'. Average position is Google\'s own average across all times the site was shown.'
QT=table(['Search (Google Singapore)','Impressions','Average position'],[
 ['how to calculate life insurance needs','115','5.9'],['mas representative','62','<b>4.1</b>'],['14 days free look period','62','7.8'],['mas rep number','33','8.2'],['mas rep check','31','7.1']],note='dannychuafinancial.com, '+GSC+'.')
hub=dict(path=H,crumbs=CR,
 title='SEO for Financial Advisers Singapore: Get Found, Stay Compliant',
 desc='SEO and a personal website for Singapore financial advisers and insurance agents: answer clients\' questions on Google, with MAS details shown. From S$100/month.',
 h1='SEO for financial advisers in Singapore',
 lead='A personal website that answers what clients search, shows your representative details and gets you found on Google and ChatGPT.',
 wa="Hi Edwin, I'm a financial adviser and I'd like to get found on Google.",
 strip_label='Searches clients type',strip=['how to calculate life insurance needs','free look period','mas representative check','retirement planning singapore','policy review','what is an ilp'],
 img=dict(src='/images/industries/danny-home.webp',alt='Phone screenshot of dannychuafinancial.com, the financial consultant website Page One built and runs for Danny Chua',badge='Client site: <b>Danny Chua Financial</b>',cap='dannychuafinancial.com on a phone, built and run by Page One. Screenshot 5 Dec 2026.'),
 gauges=[('19,590','Google impressions, Danny Chua*',0.85),('48','clicks from Google*',0.45),('4.1','avg position, "mas representative"*',0.9)],
 og='/images/industries/og-financial-adviser.jpg',og_alt='SEO for financial advisers in Singapore by Page One, with a client website on a phone',
 service_name='SEO for Financial Advisers Singapore',service_type='Search engine optimisation and websites for financial advisers and insurance agents',audience=AUD,
 sections=[
 ('Clients research before they message an adviser',P('People rarely search "financial adviser" and pick the first name. They search their question first: how much life insurance they need, what a free look period is, whether an ILP suits them, how to check an adviser on the MAS register. The adviser whose page answers that question clearly, with their representative details beside it, is the one they remember.',
  'Page One builds that page for you and keeps adding to it, written in plain English, factual, and built to the rules your firm gives us.')),
 ('A real financial adviser website we run',P(DANNY+' is the website we built for financial consultant Danny Chua. It was shown 19,590 times on Google and got 48 clicks in the 28 days to 1 Dec 2026. Earlier, in the 28 days to 28 Oct 2026, it was shown 8,748 times, up from 3,348 the 28 days before. These are the kinds of searches it shows up for:')+QT+P(link('/results/','See all our Google results')+' · '+link('/clients/','See every client website'))),
 ('What a financial adviser site needs',cards([
  ('A proper adviser website','Your services, your representative details and a way to verify you. '+link(H+'website/','What a financial adviser website needs')),
  ('Built for the rules','Factual wording, no promised returns, your firm\'s approvals. '+link(H+'mas-digital-advertising-guidelines/','MAS digital advertising rules online')),
  ('Answers clients search for','Explainers that rank and build trust before the first chat. '+link(H+'insurance-agent-marketing/','Insurance agent marketing')),
  ('Google Business Profile','Your name search shows your profile and website, and how to reach you.')])),
 ('How it works',steps([
  ('Free check','We search Google Singapore for your name and the questions your clients ask, and show you where you stand.'),
  ('Your site, your details','Services, representative details and a WhatsApp button, with the wording your firm approves.'),
  ('Explainers on a schedule','Plain-English answers to common questions, using official sources (MAS, CPF Board, MoneySense) for any figures.'),
  ('Every tap counted','We count WhatsApp taps and recheck rankings every month.')])+AUTHOR),
 ],
 faq_h2='Financial adviser SEO: your questions',
 faqs=[('Can financial advisers in Singapore do SEO?','Yes. A personal website with your services, your representative details and plain-English answers to common questions can rank on Google. Keep it factual and within your firm\'s and MAS\'s rules for advertising.'),
  ('What should a financial adviser\'s website show?','Your name, the firm you represent, your representative details so clients can check them, the services you offer, and clear, factual explainers. Your firm\'s compliance team usually needs to approve the content.'),
  FAQ_COST,('How long does it take to show up on Google?','Your website is usually live within 7 days and your name usually shows first. Danny Chua\'s site, live since Aug 2026, was shown 19,590 times on Google in the 28 days to 1 Dec 2026. Question searches build over weeks to months.'),FAQ_GUAR],
 more=MORE,cta_h2='Get found by clients who are researching',cta_p='WhatsApp Edwin for a free check of where your name ranks today.')

web=dict(path=H+'website/',crumbs=CR+[('Financial adviser website',None)],
 title='Financial Adviser Website Singapore: What It Needs to Rank',
 desc='What a financial adviser or insurance agent website in Singapore needs: representative details, service pages, explainers, WhatsApp. Built from S$100/month.',
 h1='Financial adviser website in Singapore',
 lead='Your own website, with your representative details, your services and answers to what clients ask.',
 wa="Hi Edwin, I'm a financial adviser and I'd like my own website that ranks on Google.",
 strip_label='What clients look for on an adviser site',strip=['who you represent','rep number','services','policy review','how to reach you','your background'],
 img=dict(src='/images/industries/danny-insights.webp',alt='Phone screenshot of the insights page on dannychuafinancial.com, built by Page One',badge='Client site: <b>Danny Chua Financial</b>',cap='Danny Chua\'s insights page on a phone, built and run by Page One. Screenshot 5 Dec 2026.'),
 gauges=[('7 days','usually live within',0.6),('S$100','a month, no contract',0.5),('1 page','per service and question',0.85)],
 og='/images/industries/og-financial-adviser-website.jpg',og_alt='Financial adviser website in Singapore, built by Page One',
 service_name='Financial Adviser Website Singapore',service_type='Website design and management for financial advisers and insurance agents',audience=AUD,
 sections=[
 ('Your own site, not only your firm\'s page',P('Your firm\'s website lists you among many representatives. Your own website is about you: who you help, how you work, and what clients ask you most. It is also the page that shows when someone searches your name after meeting you.',
  DANNY+' is built that way: one page each for financial planning, insurance planning, retirement planning, family protection, wealth accumulation and policy review, plus an insights section that answers questions in plain English.')),
 ('What every financial adviser website should have',cards([
  ('Who you represent','Your firm\'s name and your representative details, shown clearly so clients can check them on the MAS register.'),
  ('A page per service','Insurance planning, retirement, policy review: each with who it is for and how a first chat works.'),
  ('Plain-English explainers','Answers to common questions. Figures come from official sources (MAS, CPF Board, MoneySense), with links.'),
  ('A disclaimer page','The wording your firm requires, linked from every page.'),
  ('WhatsApp, not a long form','One tap to start a chat, with no obligation.'),
  ('Your own domain','yourname.com, so your site and its rankings stay yours.')])),
 ('Built with your compliance team',P('We send your compliance team the pages before they go live and change anything they ask. If your firm has its own website rules, send them and we build to them. See '+link(H+'mas-digital-advertising-guidelines/','MAS digital advertising rules online')+'.')+AUTHOR),
 ],
 faq_h2='Financial adviser websites: your questions',
 faqs=[('Can a financial adviser have a personal website in Singapore?','Many do, within their firm\'s rules. Check with your compliance team first: most firms ask to approve the content and require certain details and disclaimers.'),
  ('What should a financial adviser website include?','Who you represent, your representative details, a page for each service, plain-English explainers with official sources for any figures, a disclaimer page and an easy way to contact you.'),
  ('Do you write the content for me?','Yes. We write it in plain English, use official sources for any figures, and send it to you and your compliance team to approve.'),
  FAQ_COST,FAQ_GUAR],
 more=MORE,cta_h2='Get your own adviser website',cta_p='WhatsApp Edwin. Send your firm\'s website rules and we will build to them.')

mas=dict(path=H+'mas-digital-advertising-guidelines/',crumbs=CR+[('MAS digital advertising rules online',None)],
 title='MAS Digital Advertising Guidelines: Your Adviser Website',
 desc='How Singapore financial advisers can build a website in line with MAS digital advertising guidelines and their firm\'s rules: what to show and what to avoid.',
 h1='MAS digital advertising guidelines and your website',
 lead='Your website is a digital ad. How we build adviser sites that your firm can approve.',
 wa="Hi Edwin, I'm a financial adviser and I'd like a website that follows the MAS and firm rules.",
 strip_label='Searches about MAS and representatives',strip=['mas representative','mas rep check','mas rep number','mas representative register','mas digital advertising guidelines'],
 img=dict(src='/images/industries/danny-home.webp',alt='Phone screenshot of dannychuafinancial.com, a financial consultant website built by Page One',badge='Client site: <b>Danny Chua Financial</b>',cap='dannychuafinancial.com on a phone, built and run by Page One. Screenshot 5 Dec 2026.'),
 gauges=[('4.1','avg position, "mas representative"*',0.9),('62','impressions for that search*',0.5),('Every page','links your disclaimer',0.95)],
 og='/images/industries/og-mas-digital-advertising.jpg',og_alt='MAS digital advertising guidelines and financial adviser websites, by Page One',
 service_name='Compliance-ready Financial Adviser Websites',service_type='Websites and SEO for financial advisers built to firm and MAS advertising rules',audience=AUD,
 sections=[
 ('Why this matters for your website',P('In 2025 the Monetary Authority of Singapore (MAS) '+link(MAS_GL,'announced initiatives to promote responsible online financial content',True)+', including guidelines on standards of conduct for digital advertising by financial institutions. Your firm is responsible for ads by its representatives, so expect your firm to have rules for your website, social posts and Google profile.',
  'This page explains how Page One builds adviser websites. It is not legal or compliance advice: MAS\'s current guidelines and your firm\'s compliance team have the final word, and we change any wording they ask us to.')),
 ('What we show on every adviser site',cards([
  ('Who you represent','Your firm\'s name next to yours, on every page.'),
  ('How to verify you','Your representative details and a link to the MAS Register of Representatives. People search for it: Danny Chua\'s site averaged position 4.1 for "mas representative" in the 28 days to 1 Dec 2026.'),
  ('Your firm\'s disclaimer','On its own page, linked from every page footer.'),
  ('Dated, sourced figures','Any number (CPF rates, payouts, limits) comes from an official source, with a link and the date checked.')])),
 ('Wording we avoid',P('We don\'t publish promised or "guaranteed" returns, "best plan" claims, product comparisons your firm hasn\'t approved, client testimonials your firm doesn\'t allow, or anything that reads like personal advice to everyone. Explainers say what a term means and when to talk to an adviser, then offer a no-obligation chat.')+
  P('Before anything goes live, you and your compliance team get the page to approve. If the rules change, tell us and we update every page in one go.')+AUTHOR),
 ],
 faq_h2='MAS rules online: your questions',
 faqs=[('Do MAS advertising rules apply to a financial adviser\'s personal website?','Your website advertises you and the services you provide as a representative, so expect your firm\'s advertising rules to apply. MAS has issued guidelines on digital advertising by financial institutions. Check with your compliance team before publishing.'),
  ('Should I show my MAS representative details on my website?','Showing who you represent and how clients can check you on the MAS Register of Representatives builds trust. Follow your firm\'s rules on exactly what to show.'),
  ('Can I write about insurance and investment products?','You can explain what terms mean in plain English, using official sources. Product promotion, comparisons and testimonials usually need your firm\'s approval.'),
  ('Is this page legal advice?','No. It explains how Page One builds adviser websites. MAS\'s current guidelines and your firm\'s compliance team decide what is allowed.'),
  FAQ_COST],
 more=MORE,cta_h2='Get a website your firm can approve',cta_p='WhatsApp Edwin and send your firm\'s website rules.')

mkt=dict(path=H+'insurance-agent-marketing/',crumbs=CR+[('Insurance agent marketing',None)],
 title='Insurance Agent Marketing Singapore: Be the Answer on Google',
 desc='Insurance agent marketing in Singapore that lasts: plain-English answers to what clients search, on your own website, with WhatsApp. Real client data inside.',
 h1='Insurance agent marketing in Singapore that keeps working',
 lead='Answer the questions clients type into Google, on your own site, and let them message you when they are ready.',
 wa="Hi Edwin, I'm an insurance agent and I'd like clients to find me on Google.",
 strip_label='Questions clients search',strip=['how to calculate life insurance needs','free look period','premium holiday','ilp single pay vs regular','policy review','term vs whole life'],
 img=dict(src='/images/industries/danny-insights.webp',alt='Phone screenshot of Danny Chua\'s financial insights page, built by Page One',badge='Client site: <b>Danny Chua, insights</b>',cap='dannychuafinancial.com insights on a phone, built and run by Page One. Screenshot 5 Dec 2026.'),
 gauges=[('115','impressions, "how to calculate life insurance needs"*',0.6),('5.9','avg position*',0.82),('1.7','avg position, an ILP question*',0.95)],
 og='/images/industries/og-insurance-agent-marketing.jpg',og_alt='Insurance agent marketing in Singapore, by Page One',
 service_name='Insurance Agent Marketing Singapore',service_type='Content marketing and SEO for insurance agents',audience=AUD,
 sections=[
 ('Cold calls end. Pages keep working.',P('Roadshows, cold calls and paid ads stop the day you stop. An explainer page that answers "how to calculate life insurance needs" keeps getting found every week, by people who are already thinking about it. When they finish reading, the WhatsApp button is right there, with no pressure.')),
 ('What it looks like on a real site',P(DANNY+' answers client questions in plain English. In the 28 days to 1 Dec 2026, Google showed it for questions like these:')+
  table(['Question (Google Singapore)','Impressions','Average position'],[
   ['how to calculate life insurance needs','115','5.9'],['free look or cooling-off period (long question)','100','6.1'],['14 days free look period','62','7.8'],['is a single-pay ILP better value than regular-pay','40','<b>1.7</b>'],['what is premium holiday in insurance','41','11.5']],note=NOTE)),
 ('How we plan your explainers',steps([
  ('Start from real questions','The questions your clients ask you, plus what Google Singapore shows people searching.'),
  ('One question, one page','A clear answer first, then the detail, then when it makes sense to talk to an adviser.'),
  ('Official sources for figures','MAS, CPF Board and MoneySense, linked and dated. No made-up numbers.'),
  ('Your firm approves','You and your compliance team see each page before it goes live.'),
  ('Linked to your services','Each explainer links to the right service page and ends with a WhatsApp button.')])+AUTHOR),
 ],
 faq_h2='Insurance agent marketing: your questions',
 faqs=[('How do insurance agents get clients online in Singapore?','A personal website that answers common questions in plain English, a Google Business Profile, and an easy WhatsApp button. Each explainer page can be found by people already researching the topic, within your firm\'s advertising rules.'),
  ('What should an insurance agent write about?','The questions clients ask you every week: how much cover they need, free look periods, premium holidays, ILP basics, policy reviews. Use official sources for any figures and keep it factual.'),
  ('Is content marketing better than cold calling?','It works differently. Content keeps bringing people who are already interested, without you chasing them, and it builds trust before the first chat. Many agents use both while their pages build.'),
  FAQ_COST,FAQ_GUAR],
 more=MORE,cta_h2='Become the answer clients find',cta_p='WhatsApp Edwin with the questions your clients ask most.')
PAGES=[hub,web,mas,mkt]
