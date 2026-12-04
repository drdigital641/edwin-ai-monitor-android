# Prominent Autotech preview: English copy brief (4 Dec 2026)

You write ENGLISH ONLY (Rule 6: written once in English; BM/中文 come later by cheap translation).
Output = JSON files in `src/content/en/` exactly in the shapes below. Valid JSON, UTF-8, no comments.

## Verified facts (the ONLY facts you may use)
- Business: Prominent Autotech Sdn Bhd ("Prominent Autotech"). Independent "2S" auto service centre (sales + service of parts/repairs; say "independent service centre").
- Address: 8-E, Jalan Teknologi, Pusat Teknologi Sunsuria (Sunsuria Technology Centre), PJU 5, Kota Damansara, 47810 Petaling Jaya, Selangor.
- Hours: Mon-Fri 8:30am-5:30pm, Sat 8:30am-3:00pm, closed Sunday and public holidays.
- Phone 03-6151 8369. WhatsApp is the main way to reach them (the site adds the number; do not type numbers in copy).
- Operating since 2010.
- Specialises in electronic diagnosis, servicing, maintenance and repair for all models of Mercedes-Benz and BMW. Also works on other continental cars and Japanese cars (say this lightly, the specialism is Mercedes-Benz and BMW).
- Workshop: about 20,000 sq ft built-up, 20 parking bays, 10 working bays with hoists. Air-conditioned waiting lounge with sofas, TV (Astro), internet and complimentary hot drinks.
- Policy: follows car manufacturers' recommendations and specifications; uses Original (OE) and Original Equipment Manufacturer (OEM) parts; gives pre-repair advice and consultation with options before work; regularly upgrades equipment, tools and skills.
- Team: specialist technicians trained locally and abroad, previously worked in authorised workshops, combined 30 years of luxury-car repair experience. Qualifications and awards held by the technical team: Mercedes-Benz Certified Diagnostic Technician; Maybach Specialist Qualification Training (Germany); Diplomas in Automotive Engineering; Champion, Mercedes-Benz Malaysia Skill Competition 2008; Champion, TOC Skills Olympics 2009. Experienced technical manager and service advisors.
- Diagnostic tools: Mercedes-Benz Star Diagnosis, BMW dealer-level diagnostic system, Porsche PIWIS 3, Audi and Range Rover diagnostic tools, Autel and Autoland universal scanners.
- Workshop equipment: 2/4-post lifts, air-conditioning service machine, battery charger and tester, engine compression tester, engine hoist, fuel injection pressure tester, injector cleaning machine, radiator pressure tester, wheel alignment computer, wheel balancer, tyre changer, engine overhaul tools.
- Services listed: standard routine servicing; computer diagnostics; engine overhaul; gearbox overhaul; brake repair; suspension repair and parts; wheel alignment and balancing; tyres and rims; air-conditioning service; battery service; electrical and wiring repair; mechanical part repair. Genuine ZF gearbox oil is available here (ZF Aftermarket partner post, 2026).
- Is a panel workshop for Guard My Ride (extended warranty provider for used and recond cars). You may mention "panel workshop for Guard My Ride extended warranty" once on the about page and once in the general FAQ; never describe warranty terms.

## Never
- No prices, no "from RM", no ratings, review counts, customer quotes, guarantees, warranty periods, turnaround times as promises, "best/No.1", invented staff names, invented brands or parts.
- No emissions, tuning, ECU remap, mileage, immobiliser bypass or anything Edwin bans. No body & paint, no car wash, no towing promises.
- No em dashes. No "elevate, unlock, seamless, cutting-edge, trusted partner, look no further, in today's fast-paced world". No exclamation marks.
- Do not write Malay or Chinese.

## Voice
The workshop talking to a Klang Valley Mercedes-Benz or BMW owner. Plain verbs, sentence case, specific. Short paragraphs (2-4 sentences). Answer first: every FAQ answer starts with a direct 1-sentence answer, total 40-70 words. "Signs" are real symptoms owners notice. Process steps describe how a real visit goes (WhatsApp, book, drive in, inspect + consult, approve, work, handover); do not promise times.

## Files and shapes

### services.json (8 items, this order and these slugs)
slugs: mercedes-bmw-servicing, car-diagnostics, engine-repair, gearbox-repair, brakes-suspension, wheel-alignment-tyres, car-aircon-service, car-electrical-battery
```
[{"slug":"...","name":"short service name (2-4 words)","short":"card line, max 18 words",
  "title":"<=58 chars, main keyword first, ends ' | Prominent Autotech' only if it fits, keyword includes 'Kota Damansara' or 'Petaling Jaya'",
  "desc":"<=155 chars","h1":"keyword H1, max 8 words","lede":"one line, max 22 words",
  "answer":"40-60 word direct answer to 'what does this service cover at Prominent Autotech'",
  "signs":["5 symptoms, max 10 words each"],
  "sections":[{"h2":"...","p":["para","para"],"list":["optional bullets"]}],   // 4 sections, 350-550 words total across sections, real depth: what we check, how, Mercedes/BMW specifics, what you decide
  "process":["4-5 steps, max 14 words each"],
  "faqs":[{"q":"real search-style question","a":"40-70 words"}],               // 5 FAQs
  "wa":"WhatsApp prefill, first person, max 16 words"}]
```

### brands.json (2 items): slugs mercedes-benz-specialist, bmw-specialist. Same shape as services, plus "models":["model families commonly seen, e.g. C-Class, E-Class ... (real model names only)"]. Focus: independent alternative to dealer for out-of-warranty cars, dealer-level diagnostics, OE/OEM parts, team background (MB-certified diagnostic technician, MB skill champion for Mercedes page). Keyword: "Mercedes-Benz service centre Kota Damansara", "BMW service centre Petaling Jaya".

### areas.json (8 items, this order)
slugs and areas: kota-damansara (Kota Damansara, 0 km), mutiara-damansara (Mutiara Damansara, ~6 km), bandar-utama (Bandar Utama, ~7 km), damansara-perdana (Damansara Perdana, ~5 km), sungai-buloh (Sungai Buloh, ~8 km), desa-parkcity-kepong (Desa ParkCity and Kepong, ~11 km), ttdi (Taman Tun Dr Ismail, ~10 km), shah-alam (Shah Alam, ~16 km).
```
[{"slug":"...","area":"...","distance_km":n,"title":"<=58 chars e.g. 'Mercedes & BMW Workshop near Bandar Utama'","desc":"<=155","h1":"...",
  "intro":"60-90 words unique to the area","directions":"40-70 words, real roads only: NKVE, LDP (Lebuhraya Damansara-Puchong), Sprint, Guthrie Corridor Expressway, DASH, Persiaran Surian; say 'about N km' and never promise drive times",
  "landmarks":["2-3 well-known real landmarks of that area, e.g. 1 Utama, The Curve, IKEA Damansara, Sunway Giza, Desa ParkCity, MRT Kota Damansara station"],
  "body":["2 paragraphs, 50-80 words each, why owners there use us (service list angle), unique per area"],
  "faqs":[{"q":"...","a":"..."}],   // 2 per area, unique
  "wa":"prefill mentioning the area"}]
```
If unsure a landmark or road is in that area, leave it out.

### pages.json
```
{"home":{"title":"<=58","desc":"<=155","h1":"max 7 words, contains 'Mercedes-Benz & BMW' and 'Kota Damansara'","lede":"max 12 words","wa":"prefill",
  "intro":"60-80 words: who we are","why":[{"h":"3-5 words","p":"max 28 words"}],   // 4 items from facts: dealer-level diagnostics, OE/OEM parts, certified + award-winning team, 10 hoisted bays + lounge
  "faqs":[4 {"q","a"}]},
 "services_hub":{"title","desc","h1","lede","intro":"60-90 words"},
 "areas_hub":{"title","desc","h1","lede","intro":"60-90 words"},
 "about":{"title","desc","h1","lede","sections":[{"h2","p":[...],"list":[...]}]},   // 4-5 sections, 450-650 words: story since 2010, the team and credentials (list), how we work (consult first, OE/OEM, manufacturer specs), the workshop and lounge, Guard My Ride panel
 "faq":{"title","desc","h1","lede","groups":[{"h2":"group","items":[{"q","a"}]}]},  // 4 groups x 4 = 16 FAQs, booking/visit, servicing, diagnostics+repairs, parts+payment (payments: card, debit card and NFC mobile payments accepted)
 "contact":{"title","desc","h1","lede","visit":"40-60 words getting here inside Pusat Teknologi Sunsuria, Kota Damansara","before":["4 tips before you come, e.g. send car model, year and symptom on WhatsApp"]},
 "not_found":{"title":"Page not found","h1":"...","p":"..."},
 "llms_summary":"2 sentences for llms.txt"}
```
Check yourself: count words, no em dashes, no banned words, no numbers or prices beyond the facts above.
