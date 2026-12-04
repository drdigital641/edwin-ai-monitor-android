# AR Protechnic preview: ALL English copy, written once (Rule 6). content_ms.py / content_zh.py are cheap translations
# with identical keys and structure. Facts (phone, address, hours) live in facts.json, never here.
# Verified sources only: Google Business Profile (category, address, hours) + 3 visible Google reviews (4 Dec 2026).

UI = {
    'skip': 'Skip to content',
    'menu': 'Menu',
    'close': 'Close menu',
    'lang': 'Language',
    'call': 'Call us',
    'call_now': 'Call 03-9174 3700',
    'call_aria': 'Call AR Protechnic on 03-9174 3700',
    'wa': 'WhatsApp us',
    'wa_aria': 'Message AR Protechnic on WhatsApp',
    'directions': 'Get directions',
    'waze': 'Open in Waze',
    'maps': 'Open in Google Maps',
    'home': 'Home',
    'services': 'Services',
    'areas': 'Areas',
    'about': 'About',
    'reviews': 'Reviews',
    'faq': 'FAQ',
    'contact': 'Contact',
    'articles': 'Guides',
    'more': 'See this service',
    'read': 'Read the guide',
    'all_services': 'All services',
    'all_areas': 'All areas we serve',
    'all_articles': 'All guides',
    'hours': 'Opening hours',
    'address': 'Address',
    'phone': 'Phone',
    'mon_fri': 'Monday to Friday',
    'sat': 'Saturday',
    'sun': 'Sunday',
    'closed': 'Closed',
    'related': 'Related services',
    'on_this_page': 'On this page',
    'faq_h': 'Questions people ask',
    'illustrative': 'Photo from our Google listing',
    'prev': 'Previous',
    'next': 'Next',
    'slide': 'Show quote',
    'google_reviews': 'Read all our reviews on Google',
    'footer_line': 'Car repair, diagnostics and servicing in Desa Tun Razak, Kuala Lumpur.',
    'footer_services': 'Services',
    'footer_visit': 'Visit us',
    'footer_more': 'More',
    'rights': 'All rights reserved.',
    'crumb': 'Breadcrumb',
    'call_bar': 'Call',
    'dir_bar': 'Directions',
    'from_area': 'Coming from {area}',
    'km': 'About {km} km from the workshop in a straight line',
    'updated': 'Updated',
    'quote_from': 'Google review by',
}

NAV = ['services/', 'areas/', 'reviews/', 'about/', 'contact/']

CALL_LINE = 'Tell us the car, the year and what it is doing. We will tell you if we can help.'

# ---------------------------------------------------------------- home
HOME = {
    'title': 'Car Repair & Diagnostics in Desa Tun Razak | AR Protechnic',
    'desc': 'Car repair, computer diagnostics and servicing in Desa Tun Razak, Kuala Lumpur. Problems other workshops could not fix. Call 03-9174 3700.',
    'h1': 'Car repair and diagnostics in Desa Tun Razak',
    'sub': 'We find the real cause, then fix it properly.',
    'trace_ok': 'Fault found',
    'trace_label': 'Live data trace settling once the fault is found',
    'intro_h': 'A workshop for the fault that keeps coming back',
    'intro': [
        'AR Protechnic Sdn Bhd is a car repair and maintenance workshop on Jalan 6/118c in Desa Tun Razak, Kuala Lumpur. Most people find us when a warning light, a rough engine or an electrical fault has already beaten one or two other workshops.',
        'We plug a laptop into your car, read what its computers are reporting, and test until we know the cause. Then we fix that cause, and we tell you which parts truly need replacing and which can wait.',
    ],
    'sheet_h': 'What we work on',
    'sheet_cols': ['You notice', 'We do'],
    'process_h': 'How a job runs here',
    'process': [
        ('Tell us what it does', 'Call us with the car, the year and the symptom. When it started, and whether it comes and goes, helps a lot.'),
        ('We connect and read', 'A laptop goes on the diagnostic port. We read fault codes and live data from the engine and other modules.'),
        ('We test until we know', 'Codes point the way; tests confirm it. We check wiring, sensors and parts before we name a cause.'),
        ('Fix, then prove it', 'We repair the cause, clear the codes and check the car again, so you leave with the problem gone.'),
    ],
    'proof_h': 'What drivers say about us',
    'proof_note': 'Short excerpts from public Google reviews, quoted word for word. Names shown as initials.',
    'cars_h': 'Cars we see often',
    'cars': 'Owners tell us they bring Mercedes, BMW and Toyota Land Cruiser models here, including older cars they want to keep running for years. If your car is not on that list, call and ask. We will tell you honestly if it is a job for us.',
    'visit_h': 'Find the workshop',
    'visit_p': 'We are at 16, Jalan 6/118c in Desa Tun Razak, a short drive from Cheras, Bandar Tun Razak and Sri Petaling. Call before you come so we can tell you when a bay is free.',
    'guides_h': 'Guides for drivers',
    'faq': [
        ('Do you fix problems other workshops could not?', 'Yes. Hard faults are a big part of our work. We read the car with a laptop, test the wiring and parts, and only repair once the cause is confirmed. Call us with the history of the problem so far.'),
        ('Do you use computer diagnostics?', 'Yes. We connect a laptop to your car to read fault codes and live data from its control modules, then test to confirm what the data shows.'),
        ('Do I need an appointment?', 'Please call 03-9174 3700 before you come. We can tell you when to bring the car in and roughly how long the checks may take.'),
        ('What are your opening hours?', 'Monday to Friday 9am to 6pm, Saturday 9am to 3pm. We are closed on Sunday.'),
    ],
}

# ---------------------------------------------------------------- services (one full page each)
SERVICES = [
    {
        'slug': 'car-diagnostics-kuala-lumpur',
        'icon': 'scan',
        'img': 'shopfront',
        'name': 'Car diagnostics',
        'notice': 'A warning light, rough running, a fault that comes and goes',
        'we_do': 'Laptop scan, live data, wiring and sensor tests',
        'short': 'We connect a laptop to your car, read its modules and test until the real cause is clear.',
        'title': 'Car Diagnostics in Kuala Lumpur | AR Protechnic',
        'desc': 'Computer car diagnostics in Desa Tun Razak, KL. Fault codes, live data and real tests to find the actual cause before any repair. Call 03-9174 3700.',
        'h1': 'Car diagnostics in Kuala Lumpur',
        'lead': 'A fault code tells you where to look. It does not tell you what to replace. We test until we know.',
        'img_alt': 'AR Protechnic workshop front on Jalan 6/118c, Desa Tun Razak, with cars waiting for repair',
        'sections': [
            ('What a proper diagnosis is', [
                'Modern cars run on several computers: engine, gearbox, ABS, airbags, body electrics and more. When something goes wrong, they store fault codes and keep streaming live readings from their sensors.',
                'A diagnosis is the work of reading that information and then proving which part, wire or connection is actually at fault. Reading the code is the first five minutes. Proving the cause is the job.',
            ]),
            ('What we do when your car comes in', [
                'We listen first: what the car does, when it started, whether it is worse when hot, cold, wet or under load, and what has already been replaced. That history often saves hours.',
                'Then a laptop goes on the diagnostic port. We read stored and pending codes from every module we can reach, look at freeze-frame data (the snapshot saved when the fault happened), and watch live data while the engine runs.',
                'Where the data points to a sensor or circuit, we test it directly: wiring, connectors, power and earth supplies, and the part itself. Only then do we tell you what is wrong and what it will take to fix.',
            ]),
        ],
        'signs_h': 'Bring your car in if you notice',
        'signs': [
            'The check engine light, ABS light or another warning light stays on or keeps returning',
            'The engine shakes at idle, hesitates or loses power when you press the pedal',
            'The car is hard to start, or stalls at junctions and in traffic',
            'Fuel consumption has gone up without a clear reason',
            'Electrical items work some days and not others',
            'A part was replaced elsewhere and the problem is still there',
        ],
        'why_h': 'Why guessing costs more',
        'why': [
            'Replacing parts until a light goes off is the most expensive way to fix a car. One fault can set codes in several modules, and a weak connector can make a good sensor look bad.',
            'Our customers say we spend the time to find the actual problem. One wrote that the boss, Ah Wai, will "diagnose the actual problem", and another that we "use their laptops to connect to my cars for diagnostics". That is the whole approach.',
        ],
        'faqs': [
            ('Can you just read the code and clear the light?', 'We can read and clear codes, but a light that is cleared without fixing the cause usually comes back. We prefer to find out why it came on, so you only pay to fix it once.'),
            ('How long does a diagnosis take?', 'A simple fault can be confirmed quickly. Faults that come and go may need a road test or more time watching live data. We will tell you what to expect when you call.'),
            ('Can you check a car that another workshop already worked on?', 'Yes. Tell us what was done before and bring any old parts or invoices you have. Knowing what has been replaced helps us narrow it down faster.'),
            ('Do you check modules other than the engine?', 'Yes. Where our equipment can reach them, we read the other modules too, such as gearbox, ABS and body electrics, because faults often show up in more than one place.'),
        ],
        'related': ['car-repair-kuala-lumpur', 'continental-car-repair-kuala-lumpur'],
    },
    {
        'slug': 'car-repair-kuala-lumpur',
        'icon': 'wrench',
        'img': 'workshop-floor',
        'name': 'Hard-to-fix car problems',
        'notice': 'A problem that came back after another repair',
        'we_do': 'Trace the root cause, repair it, test it again',
        'short': 'For faults that came back after another repair. We trace the root cause and fix that.',
        'title': 'Car Repair KL: Faults Others Could Not Fix | AR Protechnic',
        'desc': 'Car repair in Desa Tun Razak, Kuala Lumpur for stubborn faults that came back after other repairs. Root cause first, then the fix. Call 03-9174 3700.',
        'h1': 'Car repair for problems others could not fix',
        'lead': 'If your car went to another workshop and came back with the same fault, start here.',
        'img_alt': 'Inside the AR Protechnic workshop: a car stripped down for repair, with the team at work',
        'sections': [
            ('The problem that will not go away', [
                'Some faults are simple: a worn part, a clear symptom, a quick fix. Others hide. The car runs fine in the workshop and plays up on the highway. A warning light returns a week after it was cleared. A new part goes in and nothing changes.',
                'These are the jobs we are known for. One of our customers wrote that we are "recommended if you got tough problem that other workshop unable to fix".',
            ]),
            ('How we work on a stubborn fault', [
                'We start with the full story: every symptom, every part already replaced and every workshop visit so far. Then we read the car with a laptop and look for what the earlier checks may have missed.',
                'Intermittent faults are often wiring, connectors, earth points or a sensor that fails only when hot. We test those directly, and where needed we drive the car to recreate the problem while watching the data.',
                'When we find the cause, we explain it in plain words before we repair. After the repair we test again under the same conditions that made the fault appear.',
            ]),
        ],
        'signs_h': 'Typical jobs that come to us',
        'signs': [
            'A warning light that returns after being cleared',
            'Power loss or jerking that only happens when the engine is hot',
            'Starting trouble that no one has pinned down',
            'Electrical faults: windows, lights, gauges or accessories acting up',
            'A noise or vibration that several visits have not cured',
            'An older car with more than one fault at the same time',
        ],
        'why_h': 'Fixed for good, not for now',
        'why': [
            'We are not always the cheapest workshop, and we say so. One reviewer put it this way: "Maybe not the cheapest workshop but quality is what you should be seeking for."',
            'What you pay for is the time to find the cause, so the money you spend on parts goes on the right parts. We also tell you what can wait, so you can plan the rest.',
        ],
        'faqs': [
            ('My car has been to two workshops already. Is it worth trying again?', 'Yes, if the cause was never confirmed. Bring the history, the invoices and any old parts. We will go through what was done and test what was not.'),
            ('Can you fix a fault that only happens sometimes?', 'Often, yes. We may need the car for longer, or a road test to make the fault appear while we watch live data. We will discuss this with you before we start.'),
            ('Will you tell me before you replace anything?', 'Yes. We explain the cause and the parts needed first, and you decide. We also point out which items are urgent and which can wait.'),
            ('Do you work on electrical problems?', 'Yes. Many hard faults are electrical: wiring, connectors, earth points and sensors. These are tested directly as part of the diagnosis.'),
        ],
        'related': ['car-diagnostics-kuala-lumpur', 'older-car-4x4-repair-kuala-lumpur'],
    },
    {
        'slug': 'car-servicing-kuala-lumpur',
        'icon': 'oil',
        'img': 'inside-check',
        'name': 'Car servicing and maintenance',
        'notice': 'Service due, or the car simply needs looking after',
        'we_do': 'Regular servicing with an honest check of the rest',
        'short': 'Regular servicing with an honest look at the rest of the car, and advice on what can wait.',
        'title': 'Car Servicing & Maintenance in KL | AR Protechnic',
        'desc': 'Car servicing and maintenance in Desa Tun Razak, Kuala Lumpur, with honest advice on what needs doing now and what can wait. Call 03-9174 3700.',
        'h1': 'Car servicing and maintenance in Kuala Lumpur',
        'lead': 'A service is the cheapest time to catch a problem. We look at the whole car, not just the oil.',
        'img_alt': 'A mechanic checking inside a customer car at the AR Protechnic workshop',
        'sections': [
            ('What regular maintenance is for', [
                'Kuala Lumpur driving is hard on a car: long idling in traffic, short trips, heat, heavy rain and plenty of stop and go. Regular servicing replaces the fluids and filters that wear out under those conditions and gives a mechanic the chance to spot trouble early.',
                'Your car maker sets the service intervals and what each service includes. We follow that schedule for your car and its mileage.',
            ]),
            ('What we look at during a service', [
                'Beyond the routine items, we use the visit to check the things that cause breakdowns: leaks, worn belts and hoses, brakes, suspension joints, battery condition and any warning lights or stored fault codes.',
                'If we find something, we show you and explain it. Then we tell you plainly what needs doing now, what should be planned for the next visit, and what is fine.',
            ]),
        ],
        'signs_h': 'Book a service when',
        'signs': [
            'Your service interval or mileage is due, or the service reminder is on',
            'You have just bought a used car and do not know its history',
            'The car is due for a long drive, such as a balik kampung trip',
            'Brakes feel softer, or you hear new noises over bumps',
            'You see drips under the car where you park',
            'A warning light appeared since the last service',
        ],
        'why_h': 'Advice that saves money',
        'why': [
            'A customer who has used us for more than ten years wrote that we are "very good in providing value for money advise on replacing certain parts". That is how we handle every service: what is needed, and why.',
            'No pressure to replace parts that still have life in them. When a part does need replacing, we tell you before we do it.',
        ],
        'faqs': [
            ('How often should I service my car?', 'Follow the interval in your car maker\'s service schedule, by time or mileage, whichever comes first. Heavy city traffic counts as hard use for most cars. Call us with your model and mileage and we can advise.'),
            ('Do you only do the items on the service list?', 'We do the scheduled items and also check for leaks, wear and warning lights. Anything extra is explained to you first, and you decide.'),
            ('Can you service an older car with no service records?', 'Yes. We start with a thorough check so we know where the car stands, then plan the maintenance from there.'),
            ('How long does a service take?', 'It depends on the car and what the service includes. Call 03-9174 3700 and we will give you an idea and a time to bring it in.'),
        ],
        'related': ['car-diagnostics-kuala-lumpur', 'older-car-4x4-repair-kuala-lumpur'],
    },
    {
        'slug': 'continental-car-repair-kuala-lumpur',
        'icon': 'car',
        'img': 'mercedes-line-up',
        'name': 'Mercedes and BMW repair',
        'notice': 'A German car with a fault or a service due',
        'we_do': 'Laptop diagnostics and repair for Mercedes and BMW',
        'short': 'Owners bring their Mercedes and BMW here for diagnostics, repair and servicing.',
        'title': 'Mercedes & BMW Repair in Kuala Lumpur | AR Protechnic',
        'desc': 'Mercedes and BMW repair, diagnostics and servicing in Desa Tun Razak, Kuala Lumpur. Laptop diagnostics and value-for-money advice. Call 03-9174 3700.',
        'h1': 'Mercedes and BMW repair in Kuala Lumpur',
        'lead': 'German cars talk through their computers. We plug in, listen and fix what they report.',
        'img_alt': 'Three black Mercedes-Benz and Porsche cars parked outside the workshop',
        'sections': [
            ('Why continental cars need a diagnostic workshop', [
                'Mercedes and BMW models rely heavily on electronics. Engine, gearbox, brakes, lights and comfort features are run by modules that talk to each other, so one weak part can trigger warnings in several places.',
                'That is why a laptop is the first tool we reach for. We read the modules, look at live data and then test the part or circuit that the data points to.',
            ]),
            ('What owners bring to us', [
                'One customer wrote: "I have fixed my landcruiser, mercedes and bmw here for more than 10 years." Owners come to us for warning lights, rough running, electrical faults and regular servicing, and especially for older German cars they want to keep on the road.',
                'For each job we explain what we found and give value-for-money advice on parts, so you know where your money is going.',
            ]),
        ],
        'signs_h': 'Common reasons German car owners call us',
        'signs': [
            'A warning message on the dashboard you cannot clear',
            'Engine running rough, hesitating or going into reduced power',
            'Gear changes that feel harsher or slower than before',
            'Electrical features that stopped working or work on and off',
            'Service due on an older model that is out of dealer warranty',
            'A second opinion on a large repair quote',
        ],
        'why_h': 'Straight answers on parts',
        'why': [
            'On an older German car, the bill depends a lot on which parts are replaced and when. We tell you what is failing, what is wearing and what is fine, so you can choose.',
            'If you are still under a dealer or extended warranty, check your warranty terms before any outside work. We are happy to talk it through with you.',
        ],
        'faqs': [
            ('Do you repair Mercedes and BMW cars?', 'Yes. Owners regularly bring Mercedes and BMW models to us for diagnostics, repairs and servicing. Call with the model and year and we will tell you if it is a job for us.'),
            ('Can you read the warning messages on my German car?', 'We connect a laptop to read the stored faults from the modules our equipment can reach, then test to confirm the cause before recommending a repair.'),
            ('Do you work on other European makes?', 'Please call and ask about your exact make and model first. We would rather tell you honestly than take a car we are not the right workshop for.'),
            ('Can you give a second opinion on a repair quote?', 'Yes. Bring the quote and the car. We will check the fault ourselves and tell you what we find.'),
        ],
        'related': ['car-diagnostics-kuala-lumpur', 'car-servicing-kuala-lumpur'],
    },
    {
        'slug': 'older-car-4x4-repair-kuala-lumpur',
        'icon': 'suv',
        'img': 'suv-bay',
        'name': 'Older cars and 4x4s',
        'notice': 'An older car or 4x4 you want to keep for years',
        'we_do': 'Repairs and upkeep for older cars, including Land Cruisers',
        'short': 'Keeping older cars and 4x4s like the Land Cruiser running well, with sensible parts advice.',
        'title': 'Older Car & 4x4 Repair in Kuala Lumpur | AR Protechnic',
        'desc': 'Repair and upkeep for older cars and 4x4s such as the Toyota Land Cruiser in Desa Tun Razak, KL. Honest parts advice. Call 03-9174 3700.',
        'h1': 'Older car and 4x4 repair in Kuala Lumpur',
        'lead': 'An older car you know well is often worth keeping. We help you keep it running for years.',
        'img_alt': 'A Range Rover and a Toyota Land Cruiser parked at the AR Protechnic workshop door',
        'sections': [
            ('Older cars need a patient workshop', [
                'As a car ages, faults stack up: rubber parts harden, connectors corrode, sensors drift and old repairs wear out. Several small problems can look like one big one.',
                'We sort them out one by one. A full check first, then a list in order of importance, so you fix what matters now and plan the rest.',
            ]),
            ('Land Cruisers and other 4x4s', [
                'Owners bring us their Toyota Land Cruiser alongside their other cars. One customer wrote that he highly recommends our work "in solving many problems for my old cars".',
                'Big 4x4s carry heavy loads and work hard in city traffic. We check the engine, cooling, brakes, suspension and drivetrain wear, and use diagnostics where the vehicle has electronic control.',
            ]),
        ],
        'signs_h': 'Bring your older car in if',
        'signs': [
            'It has more than one fault and you are not sure where to start',
            'It runs hot in traffic or the temperature gauge moves more than before',
            'There are new knocks, clunks or vibrations over bumps',
            'Leaks are appearing under the car',
            'It is harder to start in the morning than it used to be',
            'You want to know if the car is worth keeping and what it will need',
        ],
        'why_h': 'Worth keeping, with the right advice',
        'why': [
            'We give you a straight picture of what the car needs, so you can decide whether to keep it, and how to spread the work over time.',
            'Where a cheaper part does the job, we say so. Where only a better part will last, we explain why. One customer described it as "value for money advise on replacing certain parts".',
        ],
        'faqs': [
            ('Do you repair older cars?', 'Yes. Owners bring older cars to us so they can keep running them for years. We start with a full check and give you a prioritised list.'),
            ('Do you work on the Toyota Land Cruiser?', 'Yes. Land Cruiser owners have brought their vehicles to us. Call with your model and year and tell us what it is doing.'),
            ('Is my old car worth fixing?', 'Often it is, but it depends on its condition. After a check we will give you an honest view of what it needs, so you can decide.'),
            ('Can you help with a car that has several faults at once?', 'Yes. We separate the problems, find which is causing what, and fix them in a sensible order.'),
        ],
        'related': ['car-repair-kuala-lumpur', 'car-servicing-kuala-lumpur'],
    },
]

SERVICES_HUB = {
    'title': 'Car Repair Services in Desa Tun Razak, KL | AR Protechnic',
    'desc': 'Car diagnostics, hard-to-fix repairs, servicing, Mercedes and BMW, older cars and 4x4s. AR Protechnic, Desa Tun Razak, Kuala Lumpur. Call 03-9174 3700.',
    'h1': 'Our car repair services',
    'lead': 'Five kinds of work, one approach: find the real cause, then fix it.',
    'body': 'Every job starts the same way. We listen to what the car is doing, connect a laptop to read its computers, and test until the cause is clear. Pick the service closest to your problem, or call us and describe it.',
}

# ---------------------------------------------------------------- reviews (verbatim excerpts, initials only)
QUOTES = [
    {'who': 'J.K.K.T.', 'text': 'I have fixed my landcruiser, mercedes and bmw here for more than 10 years. I highly recommend their work in solving many problems for my old cars.'},
    {'who': 'I.J.', 'text': 'Ah Wai will spend time to ensure your car is properly fixed and diagnose the actual problem.'},
    {'who': 'J.K.K.T.', 'text': 'The boss ah wai has very high technical knowledge and they use their laptops to connect to my cars for diagnostics.'},
    {'who': 'I.J.', 'text': 'Recommended if you got tough problem that other workshop unable to fix'},
    {'who': 'J.K.K.T.', 'text': 'He is also very good in providing value for money advise on replacing certain parts.'},
]

REVIEWS = {
    'title': 'Customer Reviews | AR Protechnic, Desa Tun Razak KL',
    'desc': 'What drivers say about AR Protechnic car repair in Desa Tun Razak, Kuala Lumpur: excerpts from public Google reviews, quoted word for word.',
    'h1': 'What our customers say',
    'lead': 'Excerpts from public Google reviews, quoted exactly as written. Names are shown as initials.',
    'themes_h': 'What comes up again and again',
    'themes': [
        ('Diagnosis', 'Reviewers mention laptop diagnostics and the time we take to find the actual problem.'),
        ('Problem solving', 'People come to us with faults other workshops could not fix.'),
        ('Honest advice', 'Customers mention value-for-money advice on which parts to replace.'),
        ('Long-term customers', 'One customer has brought several cars to us for more than ten years.'),
    ],
    'more': 'These are a few of the reviews on our Google profile. Read them all, and leave your own after your visit.',
}

ABOUT = {
    'title': 'About AR Protechnic Sdn Bhd | Car Workshop, Desa Tun Razak',
    'desc': 'AR Protechnic Sdn Bhd is a car repair and maintenance workshop in Desa Tun Razak, Kuala Lumpur, known for diagnostics and hard faults.',
    'h1': 'About AR Protechnic',
    'lead': 'A Kuala Lumpur workshop for drivers who want the fault found, not guessed.',
    'img_alt': 'A customer car outside the AR Protechnic workshop',
    'sections': [
        ('Who we are', 'AR Protechnic Sdn Bhd is a car repair and maintenance workshop at 16, Jalan 6/118c, Desa Tun Razak, 56100 Kuala Lumpur. Customers know the boss as Ah Wai, and many of them come back to us with every car they own.'),
        ('How we work', 'We diagnose before we repair. A laptop connects to the car, we read what its computers report, and we test wiring, sensors and parts until the cause is confirmed. Then we repair it and check it again.'),
        ('What we believe', 'A repair should fix the problem for good. You should know what was wrong, what was done and why. And you should not pay for parts your car does not need yet.'),
        ('Who comes to us', 'Drivers from Desa Tun Razak, Cheras, Bandar Tun Razak and around Kuala Lumpur, with everyday cars, German cars such as Mercedes and BMW, and older vehicles including the Toyota Land Cruiser.'),
    ],
    'facts_h': 'Company details',
    'facts_rows': ['Company', 'Business', 'Address', 'Phone', 'Hours'],
}

FAQ_PAGE = {
    'title': 'Car Repair FAQ | AR Protechnic, Desa Tun Razak KL',
    'desc': 'Answers on diagnostics, repairs, servicing, appointments and opening hours at AR Protechnic, Desa Tun Razak, Kuala Lumpur.',
    'h1': 'Questions about our workshop',
    'lead': 'Short answers first. Call 03-9174 3700 if your question is not here.',
    'groups': [
        ('Visiting the workshop', [
            ('Where is AR Protechnic?', 'At 16, Jalan 6/118c, Desa Tun Razak, 56100 Kuala Lumpur. Use the Google Maps or Waze buttons on our contact page for directions.'),
            ('What are your opening hours?', 'Monday to Friday 9am to 6pm, Saturday 9am to 3pm. Closed on Sunday.'),
            ('Should I call before coming?', 'Yes, please. Call 03-9174 3700 so we can tell you when to bring the car and how long it may need to stay.'),
        ]),
        ('Diagnostics and repairs', [
            ('What does computer diagnostics involve?', 'We connect a laptop to the car\'s diagnostic port, read fault codes and live data from its modules, then test the parts and wiring the data points to.'),
            ('Will you tell me the cost before repairing?', 'Yes. After the diagnosis we explain what is wrong and what it needs, and you decide before we start the repair.'),
            ('My car came back from another workshop with the same problem. Can you help?', 'That is common work for us. Bring the history and any invoices. We check what was done and test what was not.'),
            ('Do you fix electrical faults?', 'Yes. Wiring, connectors, earths and sensors are tested directly as part of the diagnosis.'),
        ]),
        ('Cars and servicing', [
            ('Which cars do you work on?', 'Owners bring us everyday cars, Mercedes and BMW models, and older vehicles such as the Toyota Land Cruiser. Call with your make, model and year to check.'),
            ('Do you do regular servicing?', 'Yes. We service to your car maker\'s schedule and check for leaks, wear and warning lights at the same time.'),
            ('Do you work on Volkswagen?', 'Please call and ask about your exact model first, so we can tell you honestly whether we are the right workshop for it.'),
        ]),
    ],
}

CONTACT = {
    'title': 'Contact & Directions | AR Protechnic, Desa Tun Razak KL',
    'desc': 'Call AR Protechnic on 03-9174 3700. 16, Jalan 6/118c, Desa Tun Razak, 56100 Kuala Lumpur. Mon to Fri 9am to 6pm, Sat 9am to 3pm.',
    'h1': 'Contact and directions',
    'lead': 'Call us first, then use the map buttons to find the workshop.',
    'call_h': 'Call the workshop',
    'call_p': 'The quickest way to reach us. Tell us the car, the year and what it is doing.',
    'map_h': 'Map',
    'map_title': 'Map showing AR Protechnic in Desa Tun Razak, Kuala Lumpur',
    'tips_h': 'Before you come',
    'tips': [
        'Call ahead so we can tell you when a bay is free.',
        'Bring any invoices or notes from earlier repairs on the same problem.',
        'If the fault only happens sometimes, note when: hot or cold engine, rain, speed, or after a long drive.',
    ],
}

AREAS_HUB = {
    'title': 'Areas We Serve Around Desa Tun Razak, KL | AR Protechnic',
    'desc': 'Car diagnostics and repair for drivers from Cheras, Bandar Tun Razak, Sri Petaling, Bukit Jalil, Ampang, Kajang and nearby. AR Protechnic, Desa Tun Razak.',
    'h1': 'Areas we serve',
    'lead': 'Our workshop is in Desa Tun Razak. These are the nearby areas our customers drive in from.',
    'body': 'All the work happens at our workshop. Pick your area for directions, or call 03-9174 3700 to check a time before you set off.',
}

AREAS = [
    {'slug': 'cheras', 'area': 'Cheras', 'km': 1.2,
     'title': 'Car Repair & Diagnostics near Cheras, KL | AR Protechnic',
     'desc': 'Car repair, laptop diagnostics and servicing for Cheras drivers, minutes away in Desa Tun Razak. Call AR Protechnic on 03-9174 3700.',
     'h1': 'Car repair near Cheras',
     'intro': 'Cheras is right next door to our workshop in Desa Tun Razak. Cheras drivers come to us when a warning light, a rough engine or an electrical fault needs a proper diagnosis rather than another guess.',
     'directions': 'From Cheras, head for Desa Tun Razak and Jalan 6/118c. The quickest route depends on where in Cheras you start and on traffic, so tap Waze or Google Maps on this page for live directions.',
     'landmarks': ['Taman Connaught', 'Bandar Tun Razak'],
     'local': 'Stop-and-go traffic on the main Cheras roads is hard on clutches, brakes and cooling systems. If your car runs hot or stutters in that traffic, tell us exactly when it happens.',
     'faq': ('How far is the workshop from Cheras?', 'Very close. Desa Tun Razak borders Cheras, and our workshop is at 16, Jalan 6/118c. Call 03-9174 3700 before you come.')},
    {'slug': 'bandar-tun-razak', 'area': 'Bandar Tun Razak', 'km': 1.5,
     'title': 'Car Workshop near Bandar Tun Razak, KL | AR Protechnic',
     'desc': 'A car workshop for Bandar Tun Razak drivers: diagnostics, hard-to-fix faults and servicing in neighbouring Desa Tun Razak. Call 03-9174 3700.',
     'h1': 'Car workshop near Bandar Tun Razak',
     'intro': 'Bandar Tun Razak is our neighbour. Drivers from its housing areas and flats bring their cars to us in Desa Tun Razak for diagnostics, repairs and regular servicing.',
     'directions': 'Our workshop is in Desa Tun Razak, just beside Bandar Tun Razak. Use the Waze or Google Maps button for a route from your street at the time you leave.',
     'landmarks': ['Hospital Canselor Tuanku Muhriz (HCTM)', 'Desa Tun Razak'],
     'local': 'Short trips around the neighbourhood, with the engine rarely fully warm, can lead to battery drain and engine deposits. Regular servicing and a check of the charging system help.',
     'faq': ('Do I need to make an appointment?', 'Please call 03-9174 3700 first. We will tell you when to bring the car so it does not wait long.')},
    {'slug': 'bandar-sri-permaisuri', 'area': 'Bandar Sri Permaisuri', 'km': 2.7,
     'title': 'Car Repair near Bandar Sri Permaisuri | AR Protechnic',
     'desc': 'Diagnostics, repairs and servicing for Bandar Sri Permaisuri drivers at our Desa Tun Razak workshop, a short drive away. Call 03-9174 3700.',
     'h1': 'Car repair near Bandar Sri Permaisuri',
     'intro': 'From Bandar Sri Permaisuri it is a short drive to our Desa Tun Razak workshop. Bring the car when a fault needs finding, or when it is simply time for a service.',
     'directions': 'Drive towards Desa Tun Razak and Jalan 6/118c. Tap Waze or Google Maps on this page for turn-by-turn directions from your starting point.',
     'landmarks': ['Bandar Tun Razak', 'Desa Tun Razak'],
     'local': 'If a warning light came on during your commute, note whether it was steady or flashing and how the car felt. A flashing engine light usually means you should stop driving hard and call us.',
     'faq': ('Can you check a warning light the same day?', 'Call 03-9174 3700 and tell us what the car is doing. We will tell you when we can connect the laptop and read it.')},
    {'slug': 'salak-selatan', 'area': 'Salak Selatan', 'km': 3.6,
     'title': 'Car Workshop near Salak Selatan, KL | AR Protechnic',
     'desc': 'Car diagnostics and repair for Salak Selatan drivers at AR Protechnic, Desa Tun Razak. Root cause first, then the fix. Call 03-9174 3700.',
     'h1': 'Car workshop near Salak Selatan',
     'intro': 'Salak Selatan drivers come to our workshop in Desa Tun Razak for diagnosis of faults that keep coming back, and for repairs done once, properly.',
     'directions': 'From Salak Selatan, head east towards Bandar Tun Razak and Desa Tun Razak. Use the Waze or Google Maps button here for live directions.',
     'landmarks': ['Bandar Tun Razak', 'Desa Tun Razak'],
     'local': 'If another workshop has already replaced parts and the fault is still there, bring the invoices. Knowing what has been done helps us test what has not.',
     'faq': ('Can you help if another workshop could not fix it?', 'Yes. Hard faults are a large part of our work. We read the car with a laptop and test the wiring and parts until the cause is clear.')},
    {'slug': 'sri-petaling', 'area': 'Sri Petaling', 'km': 4.8,
     'title': 'Car Repair & Servicing near Sri Petaling | AR Protechnic',
     'desc': 'Sri Petaling drivers: car diagnostics, repairs and servicing at AR Protechnic in nearby Desa Tun Razak, KL. Call 03-9174 3700.',
     'h1': 'Car repair and servicing near Sri Petaling',
     'intro': 'Sri Petaling is a short drive from our Desa Tun Razak workshop. Drivers from the area bring us their cars for servicing, diagnostics and stubborn faults.',
     'directions': 'From Sri Petaling, drive east towards Desa Tun Razak. The quickest way changes with traffic, so tap Waze or Google Maps here for live directions.',
     'landmarks': ['Sri Petaling LRT station', 'Bandar Tun Razak'],
     'local': 'Expressway driving followed by slow traffic puts a lot of heat into the engine and gearbox. If gear changes feel different when the car is hot, mention it when you call.',
     'faq': ('Do you service cars as well as repair them?', 'Yes. We service to your car maker\'s schedule and check for leaks, wear and warning lights at the same time.')},
    {'slug': 'bukit-jalil', 'area': 'Bukit Jalil', 'km': 4.8,
     'title': 'Car Workshop near Bukit Jalil, KL | AR Protechnic',
     'desc': 'Mercedes, BMW and everyday car repair for Bukit Jalil drivers at AR Protechnic, Desa Tun Razak. Laptop diagnostics. Call 03-9174 3700.',
     'h1': 'Car workshop near Bukit Jalil',
     'intro': 'Bukit Jalil drivers, including owners of Mercedes and BMW models, come to our Desa Tun Razak workshop for laptop diagnostics and repairs with clear advice on parts.',
     'directions': 'From Bukit Jalil, head north-east towards Sri Petaling and on to Desa Tun Razak. Tap Waze or Google Maps on this page for directions that follow live traffic.',
     'landmarks': ['Bukit Jalil National Stadium', 'Sri Petaling'],
     'local': 'If your German car shows a dashboard warning you cannot clear, do not keep resetting it. Note the message and call us, so we can read the stored faults.',
     'faq': ('Do you work on Mercedes and BMW?', 'Yes. Owners regularly bring Mercedes and BMW models to us. Call with the model and year to check.')},
    {'slug': 'balakong', 'area': 'Balakong', 'km': 5.7,
     'title': 'Car Repair near Balakong | AR Protechnic, Desa Tun Razak',
     'desc': 'Car diagnostics, repairs and servicing for Balakong drivers at AR Protechnic, Desa Tun Razak, Kuala Lumpur. Call 03-9174 3700.',
     'h1': 'Car repair near Balakong',
     'intro': 'Balakong is a short drive south of our Desa Tun Razak workshop. Drivers from the area come to us for servicing and for faults that need careful diagnosis.',
     'directions': 'From Balakong, head north towards Cheras and Desa Tun Razak. Tap Waze or Google Maps here for the current fastest route.',
     'landmarks': ['Cheras', 'Desa Tun Razak'],
     'local': 'Work vehicles and family 4x4s carry heavy loads. If yours is running hot or the brakes feel tired, have it checked before the next long trip.',
     'faq': ('Do you work on 4x4s?', 'Yes. Owners bring us 4x4s including the Toyota Land Cruiser. Call with your model and year.')},
    {'slug': 'ampang', 'area': 'Ampang', 'km': 8.6,
     'title': 'Car Diagnostics for Ampang Drivers | AR Protechnic, KL',
     'desc': 'Ampang drivers: laptop car diagnostics and repairs for hard-to-fix faults at AR Protechnic, Desa Tun Razak, KL. Call 03-9174 3700.',
     'h1': 'Car diagnostics for Ampang drivers',
     'intro': 'Ampang drivers make the trip to Desa Tun Razak when a fault has resisted other repairs. We read the car with a laptop and test until we find the cause.',
     'directions': 'From Ampang, head south towards Cheras and Desa Tun Razak. Use the Waze or Google Maps button here for live directions at the time you leave.',
     'landmarks': ['Cheras', 'Bandar Tun Razak'],
     'local': 'Before you drive over, call us and describe the fault and its history. We can tell you on the phone whether it sounds like a job for us.',
     'faq': ('Is it worth driving from Ampang?', 'For a fault that other workshops have not fixed, many drivers think so. Call 03-9174 3700 first and describe the problem.')},
    {'slug': 'kajang', 'area': 'Kajang', 'km': 11.6,
     'title': 'Car Repair for Kajang Drivers | AR Protechnic',
     'desc': 'Kajang drivers: diagnostics and repair for stubborn car faults and older cars at AR Protechnic, Desa Tun Razak, KL. Call 03-9174 3700.',
     'h1': 'Car repair for Kajang drivers',
     'intro': 'From Kajang, drivers bring their older cars and stubborn faults to our Desa Tun Razak workshop, where the diagnosis comes before any parts are ordered.',
     'directions': 'From Kajang, head north-west towards Cheras and Desa Tun Razak. Tap Waze or Google Maps on this page for the current route.',
     'landmarks': ['Cheras', 'Desa Tun Razak'],
     'local': 'If you are coming a longer way, bring the car\'s history and call ahead. We will tell you how long the checks may take, so you can plan your day.',
     'faq': ('Can I wait while you check the car?', 'It depends on the job. Call 03-9174 3700 first and we will tell you whether to wait or leave the car with us.')},
]

AREA_UI = {
    'way_h': 'Getting to the workshop',
    'local_h': 'A note for {area} drivers',
    'svc_h': 'What we do for {area} drivers',
    'faq_h': 'Question from {area} drivers',
    'cta_h': 'Call before you drive over',
}

# ---------------------------------------------------------------- starter guides (part of the full-site build)
ARTICLES = [
    {
        'slug': 'check-engine-light-on-what-to-do',
        'img': 'inside-check',
        'title': 'Check Engine Light On? What to Do Next | AR Protechnic KL',
        'desc': 'Your check engine light came on in Kuala Lumpur traffic. What steady and flashing lights mean, what to check, and when to call a workshop.',
        'h1': 'Check engine light on: what to do next',
        'lead': 'A steady light means "get it checked soon". A flashing light means "ease off now".',
        'service': 'car-diagnostics-kuala-lumpur',
        'date': '2026-12-04',
        'sections': [
            ('Steady or flashing: the first thing to note', [
                'A steady check engine light means one of the car\'s computers has seen a reading outside its normal range and stored a fault code. The car is usually safe to drive gently to a workshop, but the fault should be read soon.',
                'A flashing check engine light usually points to a serious misfire, where unburnt fuel can overheat and damage the catalytic converter. Reduce speed, avoid hard acceleration and get the car checked as soon as you can.',
            ]),
            ('Simple checks you can do yourself', [
                'Check the fuel cap is tight and clicked shut. On many cars a loose cap can set a fault.',
                'Look at the other gauges. If the temperature gauge is high or the oil warning light is on, stop safely and switch off the engine.',
                'Note how the car feels: shaking, loss of power, new smells or noises. These details help the mechanic narrow down the cause.',
            ]),
            ('What a workshop does with the light', [
                'The mechanic connects a scan tool or laptop to the diagnostic port, usually under the dashboard near the driver\'s knees. That reads the stored fault codes and the freeze-frame data: a snapshot of engine speed, temperature and load at the moment the fault was set.',
                'The code names a system or a circuit, not necessarily a failed part. A good diagnosis follows the code with tests of the sensor, its wiring and its supply before anything is replaced.',
            ]),
            ('Why clearing the light is not a fix', [
                'Clearing the code turns the light off, but if the cause is still there it will come back, sometimes days later. Worse, clearing also wipes the freeze-frame data that would have helped find the fault.',
                'If your light keeps returning after being cleared, that is a sign the cause was never confirmed. This is the kind of fault we deal with every week at our Desa Tun Razak workshop.',
            ]),
        ],
        'faqs': [
            ('Can I keep driving with the check engine light on?', 'If it is steady and the car drives normally, you can usually drive gently to a workshop soon. If it is flashing, or the car is shaking or losing power, slow down and get it checked as soon as possible.'),
            ('Will the light go off by itself?', 'Sometimes, if the fault stops happening. The fault code usually stays stored, so it is still worth having the car read.'),
        ],
    },
    {
        'slug': 'why-a-car-fault-keeps-coming-back',
        'img': 'workshop-floor',
        'title': 'Why a Car Fault Keeps Coming Back After Repair | AR Protechnic',
        'desc': 'Paid for a repair and the same problem came back? The common reasons a car fault returns, and how to make sure the next fix is the last one.',
        'h1': 'Why a car fault keeps coming back after repair',
        'lead': 'When the same fault returns, the cause was usually never confirmed. Here is why that happens.',
        'service': 'car-repair-kuala-lumpur',
        'date': '2026-12-04',
        'sections': [
            ('The part was replaced, not the cause', [
                'Fault codes point at a circuit or a system. If the code mentions a sensor, it is tempting to replace the sensor. But the real cause may be the wiring to it, a corroded connector, a poor earth, or another fault that makes the sensor read wrongly.',
                'In those cases the new part works for a while, or not at all, and the light comes back.',
            ]),
            ('Intermittent faults hide in the workshop', [
                'Many faults only appear when the engine is hot, when it rains, over bumps or at a certain speed. Parked in a workshop bay, the car behaves perfectly.',
                'Finding these takes time: a road test under the right conditions, watching live data, and wiggle tests on wiring while the engine runs.',
            ]),
            ('One fault, several symptoms', [
                'Modern cars share information between modules. A single weak sensor or a low supply voltage can set warnings in the engine, gearbox and ABS at the same time. Treating each warning separately can mean paying for three repairs when one would do.',
            ]),
            ('How to break the cycle', [
                'Keep a note of when the fault happens and what was replaced before. Bring the invoices and, if you can, the old parts.',
                'Ask the workshop how they confirmed the cause before replacing anything. A clear answer, such as "we tested the sensor signal and found the wire broken near the connector", is what you want to hear.',
                'At AR Protechnic we work this way on every stubborn fault: full history, laptop diagnostics, direct tests, then the repair and a re-test.',
            ]),
        ],
        'faqs': [
            ('Is it normal for a repair not to fix the problem?', 'It happens when parts are replaced on a code alone. A confirmed diagnosis before the repair makes it much less likely.'),
            ('What should I bring to a new workshop?', 'The history of the fault, the invoices from earlier repairs, and the old parts if you still have them.'),
        ],
    },
    {
        'slug': 'keeping-an-older-car-running-in-kl',
        'img': 'suv-bay',
        'title': 'Keeping an Older Car Running Well in KL | AR Protechnic',
        'desc': 'How to keep an older car or 4x4 reliable in Kuala Lumpur heat and traffic: what to check, what wears first, and how to plan repairs sensibly.',
        'h1': 'Keeping an older car running well in KL',
        'lead': 'A well-kept older car can serve you for years. The trick is catching small things before they become big ones.',
        'service': 'older-car-4x4-repair-kuala-lumpur',
        'date': '2026-12-04',
        'sections': [
            ('Heat and traffic are the main enemies', [
                'Kuala Lumpur driving means high temperatures, long idling and slow traffic. That is hard on the cooling system, rubber hoses, belts, engine mounts and the battery.',
                'On an older car, watch the temperature gauge. If it starts to sit higher than it used to, or climbs in traffic, have the cooling system checked before it leaves you stranded.',
            ]),
            ('What wears first on an older car', [
                'Rubber and plastic parts harden with age: hoses, bushes, seals and connectors. Leaks, clunks over bumps and electrical faults that come and go are often signs of this.',
                'Electrical connectors can corrode, especially after years of heavy rain. Many hard-to-find faults on older cars turn out to be a poor connection rather than a failed part.',
            ]),
            ('Plan repairs instead of reacting', [
                'Ask your workshop for a list in order of importance: what is unsafe now, what will fail soon, and what can wait. Spreading the work out is easier on your budget than a breakdown.',
                'Keep the paperwork. A record of what has been done makes every future diagnosis faster and helps you decide whether the car is worth keeping.',
            ]),
            ('When to have it checked', [
                'Before a long trip, after any new warning light, when you notice a new noise or smell, and at every service interval. A full check on an older car often saves money by catching problems early.',
            ]),
        ],
        'faqs': [
            ('Is it worth repairing an older car?', 'Often yes, if the body and engine are sound. A full check gives you the information to decide.'),
            ('How often should an older car be checked?', 'At every service interval, and whenever something changes: a light, a noise, a leak or a feel you have not noticed before.'),
        ],
    },
]

ARTICLES_HUB = {
    'title': 'Car Care Guides for KL Drivers | AR Protechnic',
    'desc': 'Plain guides for Kuala Lumpur drivers on warning lights, faults that keep coming back, and keeping an older car reliable. From AR Protechnic, Desa Tun Razak.',
    'h1': 'Guides for drivers',
    'lead': 'Plain answers to the questions drivers ask us at the workshop.',
}

PRIVACY = {
    'title': 'Privacy Policy | AR Protechnic Sdn Bhd',
    'desc': 'How AR Protechnic Sdn Bhd handles personal data under the Personal Data Protection Act 2010 (Malaysia).',
}

NOT_FOUND = {
    'title': 'Page not found | AR Protechnic',
    'h1': 'This page is not here',
    'p': 'The link may be old. Try one of our services below, or call us on 03-9174 3700.',
}

SCHEMA = {
    'slogan': 'Car repair and diagnostics in Desa Tun Razak, Kuala Lumpur',
}

LLMS = {
    'summary': 'AR Protechnic Sdn Bhd is a car repair and maintenance workshop at 16, Jalan 6/118c, Desa Tun Razak, 56100 Kuala Lumpur, Malaysia. Phone 03-9174 3700. Open Monday to Friday 9am to 6pm, Saturday 9am to 3pm, closed Sunday. Known for laptop-based car diagnostics and fixing faults other workshops could not; customers bring Mercedes, BMW, Toyota Land Cruiser and older cars.',
}
