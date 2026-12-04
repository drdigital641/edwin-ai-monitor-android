# TLN Motor World preview, English copy (written once, Rule 6). ms/zh are cheap translations with identical keys.
# Facts live in facts.json. No prices, ratings, warranty, years, staff names or tool brands (not verified).

UI = {
    'skip': 'Skip to content', 'menu': 'Menu', 'close': 'Close', 'lang_aria': 'Language',
    'wa': 'WhatsApp', 'wa_long': 'WhatsApp us', 'wa_quote': 'Ask on WhatsApp', 'wa_book': 'Book on WhatsApp',
    'wa_aria': 'Chat with TLN Motor World on WhatsApp', 'call': 'Call', 'call_aria': 'Call TLN Motor World',
    'nav_services': 'Services', 'nav_cars': 'Cars', 'nav_work': 'Job log', 'nav_areas': 'Areas', 'nav_about': 'About', 'nav_contact': 'Contact',
    'home': 'Home', 'articles': 'Articles', 'brand_sub': 'European car specialist, Skudai',
    'read_more': 'See this service', 'all_jobs': 'See the full job log', 'all_services': 'All services',
    'address_label': 'Workshop', 'phone_label': 'WhatsApp and call', 'hours_label': 'Opening hours', 'map': 'Open in Google Maps', 'waze': 'Open in Waze',
    'footer_services': 'Services', 'footer_site': 'Explore', 'footer_cars': 'Cars we see', 'footer_credit': 'Website by AutoSEO.my',
    'prev': 'Previous', 'next': 'Next', 'carousel_aria': 'Recent jobs from the workshop, swipe to see more',
    'faq_h2': 'Questions owners ask', 'related': 'Related services', 'areas_near': 'Nearby areas', 'on_ig': 'View the post on Instagram',
    'reviews': 'See our 5-star reviews on Google', 'review_write': 'Had your car done here? Leave a Google review',
    'second_line': 'Second line', 'video_thumb': 'Video post', 'km': 'about {km} km by road', 'photo_from': 'Photo from our Instagram',
    'next_step': 'Next step', 'in_this_page': 'On this page',
}

PROCESS = {
    'h2': 'How a visit works',
    'p': 'No forms. One WhatsApp message starts it.',
    'steps': [
        {'t': 'WhatsApp us', 'd': 'Send your car model and what it needs. A photo of a warning light or a tyre sidewall helps.'},
        {'t': 'Pick a time', 'd': 'We are open Monday to Saturday, 10am to 5pm. Agree a slot that suits your day.'},
        {'t': 'Drive in', 'd': 'Come to 9, Jalan Bistari 9 in Taman Industri Jaya, Skudai. Easy to reach from Jalan Skudai.'},
        {'t': 'Back on the road', 'd': 'Ask us anything about the work done before you drive off.'},
    ],
}

HOME = {
    'title': 'European Car Specialist in Skudai, Johor | TLN Motor World',
    'desc': 'TLN Motor World in Taman Industri Jaya, Skudai: European car servicing, oil change, repairs, performance upgrades, brakes, rims and tyres. WhatsApp to book.',
    'h1': 'European car specialist in Skudai',
    'lead': 'Servicing, repairs, brakes, wheels and performance work, done properly.',
    'arc': 'TLN MOTOR WORLD • EUROPEAN CAR SPECIALIST • SKUDAI JOHOR • ',
    'wa': "Hi TLN Motor World, I'd like to book my car in. My car is: ",
    'hero_alt': 'Blue Toyota GR Supra with a white GR Yaris parked behind it',
    'marques_label': 'Cars through our workshop',
    'board_h2': 'What we do',
    'board_p': 'Six jobs, one workshop. Tap any line for the full page.',
    'jobs_h2': 'Fresh from the workshop',
    'jobs_p': 'Real cars, real jobs, straight from our Instagram.',
    'cars_h2': 'Built around European cars',
    'cars_p': 'Mercedes-AMG, BMW, Porsche and Audi are our home ground. Japanese performance cars like the GR Supra, GR Yaris and Civic Type R come in too.',
    'tyre_h2': 'Read your tyre like we do',
    'tyre_p': 'The BMW G20 we fitted with M3-style rims runs staggered Dunlop Sport Maxx LUX tyres. Here is what the sidewall says.',
    'tyre_rows': [
        {'code': '225/40R19', 'label': 'Front: 225 mm wide, sidewall 40% of the width, for a 19-inch rim'},
        {'code': '255/35R19', 'label': 'Rear: 30 mm wider with a lower 35% sidewall, also on 19-inch rims'},
    ],
    'tyre_note': 'Thinking about bigger rims or a staggered set-up? WhatsApp your current tyre size and we will talk you through it.',
    'areas_h2': 'Close to home for south-west JB',
    'areas_p': 'Taman Industri Jaya sits right in Skudai, a short drive from Bukit Indah, Mutiara Rini, Iskandar Puteri and Tampoi.',
    'visit_h2': 'Find the workshop',
    'cta_h2': 'Tell us about your car',
    'cta_p': 'WhatsApp the model and the job. We reply with a time to bring it in.',
    'faqs': [
        {'q': 'Do you only work on European cars?', 'a': 'European cars are our speciality, with Mercedes-Benz, BMW, Porsche and Audi among the cars we see. We also work on Japanese performance cars such as the Toyota GR Supra, GR Yaris and Honda Civic Type R. WhatsApp your model and we will tell you straight away if we can help.'},
        {'q': 'Where exactly is TLN Motor World?', 'a': 'We are at 9, Jalan Bistari 9, Taman Industri Jaya, 81300 Skudai, Johor. Search "TLN Motor World Sdn Bhd" on Google Maps or Waze. Some old listings online still show a previous address, so please use this one.'},
        {'q': 'What are your opening hours?', 'a': 'Monday to Saturday, 10am to 5pm. We are closed on Sunday and on some public holidays, which we post on our Instagram and Facebook.'},
        {'q': 'How do I book?', 'a': 'WhatsApp 019-715 1718 with your car model and what it needs. You can also call 019-715 1718 or 016-756 6319. We will agree a time for you to bring the car in.'},
        {'q': 'Can you give me a price before I come in?', 'a': 'Every car and job is different, so the most useful thing is to WhatsApp the model, year and what you need, with photos if you have them. We will tell you what we need to check and what the next step is.'},
    ],
}

# Six service groups. Each is a full page. Photos refer to resources/photos keys (ig-<shortcode>).
SERVICES = [
    {
        'slug': 'european-car-service-skudai', 'name': 'European car servicing', 'short': 'Servicing',
        'board_line': 'Scheduled servicing for Mercedes, BMW, Porsche and Audi.',
        'title': 'European Car Service in Skudai, Johor | TLN Motor World',
        'desc': 'Scheduled servicing for Mercedes-Benz, BMW, Porsche and Audi at TLN Motor World, Taman Industri Jaya, Skudai. Oil, fluids, brakes, battery. WhatsApp to book.',
        'h1': 'European car servicing in Skudai',
        'lead': 'Regular servicing that keeps a European car feeling the way it should.',
        'intro': 'European cars are built to tight tolerances and they tell you when something is due. At TLN Motor World in Taman Industri Jaya we service Mercedes-Benz, BMW, Porsche and Audi models, and the job is the same whether it is a daily driver or a weekend car: the right fluids, a proper look over the car, and a clear word on anything that needs attention.',
        'sections': [
            {'h2': 'What a service covers', 'p': 'A typical service starts with engine oil and the oil filter, then moves through the fluids that keep the car healthy: transmission oil where it is due, brake fluid, coolant and so on. We look at brake pads and discs, tyres, the battery and anything the car is flagging on the dash. When a Mercedes-AMG G63 came in, the job was engine oil, automatic transmission oil, front and rear brake pads and the main battery, done in one visit.'},
            {'h2': 'Why the service interval matters here', 'p': 'Johor heat, short trips and stop-go traffic on Jalan Skudai are hard on oil, batteries and brakes. A car that sits in traffic and then sits in the sun works harder than the brochure assumes. Following the service interval, or servicing a little earlier if most of your driving is short and slow, is the simplest way to keep a European car reliable.'},
            {'h2': 'Service reminders and warning lights', 'p': 'If your dash shows a service reminder, a spanner or an oil symbol, send us a photo on WhatsApp with the mileage. It tells us what the car thinks it needs, and we can plan the visit around it. If a warning light is amber or red rather than a service reminder, say so in the message so we can advise you before you drive in.'},
            {'h2': 'Performance cars need it too', 'p': 'Fast cars get driven hard, and that shows up in oil, brakes and tyres first. Our GR Supra customer brought the car in for a routine service, with an oil change and a check over the whole car. That is the habit we like to see: small, regular visits rather than one big surprise.'},
        ],
        'checklist_h2': 'Usually on the list',
        'checklist': ['Engine oil and oil filter', 'Automatic transmission oil when due', 'Brake pads, discs and brake fluid check', 'Battery test and replacement', 'Coolant and other fluids', 'Tyre condition and pressures', 'Service reminder reset'],
        'photo': 'ig-C1jc7ERysEM', 'photo_alt': 'Black Mercedes-AMG G63 with an ONYX G7X body kit and large multi-spoke wheels',
        'job': 'Mercedes-AMG G63 (ONYX G7X): engine oil, automatic transmission oil, front and rear brake pads and main battery.',
        'related': ['oil-change-skudai', 'brake-upgrade-skudai', 'car-repair-diagnostics-skudai'],
        'faqs': [
            {'q': 'Which European brands do you service?', 'a': 'Mercedes-Benz, BMW, Porsche and Audi are the cars we see most. If you drive another European make, WhatsApp the model and year and we will let you know.'},
            {'q': 'How often should I service my European car?', 'a': 'Follow the interval in your service book or on the dash reminder. If most of your driving is short trips in traffic, servicing a little earlier is sensible. Send us the mileage and the last service date and we can suggest what is due.'},
            {'q': 'Can I bring my own oil or parts?', 'a': 'Ask us on WhatsApp first with the exact product. We would rather talk it through before the car arrives than turn you away on the day.'},
            {'q': 'Do I need to book?', 'a': 'Yes, please WhatsApp first so we can give you a time. We are open Monday to Saturday, 10am to 5pm.'},
            {'q': 'Can you service the gearbox oil as well?', 'a': 'Yes. Automatic transmission oil was part of the G63 job shown on this page. Tell us your model and mileage and we will say whether it is due.'},
        ],
        'wa': "Hi TLN, I'd like to book a service for my car. Model and year: ",
    },
    {
        'slug': 'oil-change-skudai', 'name': 'Oil change', 'short': 'Oil change',
        'board_line': 'Engine oil and filter, with a quick look over the car.',
        'title': 'Oil Change in Skudai for European Cars | TLN Motor World',
        'desc': 'Engine oil and filter change in Taman Industri Jaya, Skudai for European and performance cars. Book on WhatsApp, Monday to Saturday 10am to 5pm.',
        'h1': 'Oil change in Skudai',
        'lead': 'Fresh oil and a new filter, booked on WhatsApp.',
        'intro': 'Oil is the cheapest protection an engine gets, and the job people put off most. We change engine oil and filters on European cars and performance cars at our Taman Industri Jaya workshop, and while the car is with us we look at the things that are easy to miss.',
        'sections': [
            {'h2': 'Matching the oil to the engine', 'p': 'Modern European and turbocharged engines are specific about the oil they use. The grade and the manufacturer approval matter as much as the brand. Tell us your model, engine and year when you book, and if your car has a sticker from the last oil change, send a photo of it. That helps us plan the right oil for your engine.'},
            {'h2': 'Turbo and performance engines', 'p': 'Turbocharged engines like the 1.6 litre three-cylinder in the GR Yaris, or the engines in a GR Supra, run hot and work hard. Performance cars are fun to drive, and they need looking after: regular oil changes, a check over the car, and an engine kept in good condition. That was the whole point of the GR Supra routine service on this page.'},
            {'h2': 'What we check while the oil drains', 'p': 'With the car on the lift we look at what we can see underneath: leaks, brake pads, tyres and anything that has come loose. Up top we look at the other fluids and the battery. If we spot something, we tell you and you decide what happens next.'},
        ],
        'checklist_h2': 'Signs it is time',
        'checklist': ['The service or oil reminder is showing on the dash', 'You have passed the mileage on your last oil sticker', 'It has been a long time since the last change, even with low mileage', 'The oil level warning has come on', 'You are planning a long drive or a track day'],
        'photo': 'ig-DftMsZmEr4p', 'photo_alt': 'Toyota GR Supra on the lift for a routine service and oil change',
        'job': 'Toyota GR Supra: routine service with an oil change and a check over the whole car.',
        'related': ['european-car-service-skudai', 'performance-upgrades-skudai', 'car-repair-diagnostics-skudai'],
        'faqs': [
            {'q': 'How long between oil changes?', 'a': 'Your car manufacturer sets the interval, by distance or time, whichever comes first. Hot weather, short trips and spirited driving all wear oil faster, so many owners change a little earlier. WhatsApp us your mileage and we can advise.'},
            {'q': 'Do you change the oil filter too?', 'a': 'Yes. A fresh filter goes on with fresh oil. There is no point putting new oil through an old filter.'},
            {'q': 'Which oil will you use?', 'a': 'One that suits your engine and meets its specification. Tell us the model, engine and year when you book and we will confirm what goes in.'},
            {'q': 'Can I wait while it is done?', 'a': 'WhatsApp us first so we can book a time. Booking ahead keeps your wait short.'},
            {'q': 'Do you do oil changes on Japanese cars too?', 'a': 'Yes. Alongside European cars we look after Japanese performance cars such as the Toyota GR Supra and GR Yaris.'},
        ],
        'wa': "Hi TLN, I'd like to book an oil change. My car is: ",
    },
    {
        'slug': 'car-repair-diagnostics-skudai', 'name': 'Repairs and diagnostics', 'short': 'Repairs',
        'board_line': 'Mechanical and electrical faults, found and fixed.',
        'title': 'Car Repair and Diagnostics in Skudai | TLN Motor World',
        'desc': 'Mechanical and electrical car repairs in Skudai: warning lights, faults, noises, door and trim issues. European and performance cars. WhatsApp TLN Motor World.',
        'h1': 'Car repair and diagnostics in Skudai',
        'lead': 'Mechanical and electrical faults, found properly and fixed properly.',
        'intro': 'We provide mechanical and electrical repair services, and we handle the faults and problems that come with owning a car. A warning light, a new noise, something that has stopped working: start with a WhatsApp message and a photo, and we take it from there at our workshop in Taman Industri Jaya.',
        'sections': [
            {'h2': 'Warning lights', 'p': 'Engine, brake, battery or tyre pressure lights all mean different things. Send us a clear photo of the dash and tell us when it came on and what the car was doing. If the light is red or flashing, or the car feels wrong, tell us before you drive so we can advise the safest next step.'},
            {'h2': 'Electrical faults', 'p': 'Modern European cars are full of electrics: windows, locks, sensors, lights and comfort features. When one stops working, the cause can be as simple as a fuse or as fiddly as a connector or a switch. We trace the fault before replacing parts, so you are not paying for guesses.'},
            {'h2': 'Mechanical problems', 'p': 'Knocks over bumps, a soft brake pedal, a vibration at speed or a leak under the car. Describe what you notice and when, as specifically as you can. A short video with sound on WhatsApp is often more useful than a long description.'},
            {'h2': 'Small faults on special cars', 'p': 'Not every repair is big. A Lamborghini Urus came to us with a door handle problem, and it got the same care as any major job. Small faults on expensive cars deserve to be fixed properly the first time.'},
        ],
        'checklist_h2': 'Bring it in if you notice',
        'checklist': ['A warning light on the dash', 'A new noise, knock or vibration', 'Windows, locks, handles or lights not working', 'A leak or a smell after driving', 'The car pulling to one side', 'Trouble starting'],
        'photo': 'ig-C0GZj0Ey465', 'photo_alt': 'Dark blue Lamborghini Urus with orange brake calipers',
        'job': 'Lamborghini Urus: door handle fix.',
        'related': ['european-car-service-skudai', 'brake-upgrade-skudai', 'oil-change-skudai'],
        'faqs': [
            {'q': 'My engine light is on. Can I still drive?', 'a': 'It depends on the light and how the car feels. A steady amber light usually means book soon. A red or flashing light, overheating or a big loss of power means stop and call us first. Send a photo of the dash on WhatsApp and we will advise.'},
            {'q': 'Do you fix electrical problems?', 'a': 'Yes. We provide mechanical and electrical repair services, from lights and windows to sensors and other electrical faults.'},
            {'q': 'Can you look at a car another workshop could not fix?', 'a': 'Yes. Tell us what has been done already and share any paperwork. It saves time and helps us avoid repeating work.'},
            {'q': 'Will you tell me what is wrong before you fix it?', 'a': 'Yes. We tell you what we have found and what it needs, and you decide what goes ahead.'},
            {'q': 'Do you repair Japanese cars?', 'a': 'Our speciality is European cars, and we also see Japanese performance cars like the GR Supra, GR Yaris and Civic Type R. WhatsApp your model to check.'},
        ],
        'wa': "Hi TLN, my car has a problem I'd like you to check. Car model: ",
    },
    {
        'slug': 'performance-upgrades-skudai', 'name': 'Performance and customisation', 'short': 'Performance',
        'board_line': 'Upgrades and parts fitted for daily drivers and weekend cars.',
        'title': 'Performance Upgrades and Car Modification Skudai | TLN Motor World',
        'desc': 'Performance upgrades and customisation in Skudai, Johor: parts fitted on European and Japanese performance cars like the Civic Type R. WhatsApp TLN Motor World.',
        'h1': 'Performance upgrades and customisation in Skudai',
        'lead': 'From daily servicing to high-performance builds.',
        'intro': 'Plenty of our customers love driving. Performance upgrades and customisation are a core part of what we do at TLN Motor World, on European cars and on Japanese performance cars that come through our Skudai workshop.',
        'sections': [
            {'h2': 'Parts fitted properly', 'p': 'An upgrade is only as good as its fitting. On a Honda Civic Type R FK8 we fitted an HKS Super SQV4 universal blow-off valve. Jobs like this need the right mounting, the right connections and a test afterwards, so the car drives better rather than just sounding different.'},
            {'h2': 'Plan the build in the right order', 'p': 'More power is fun only when the car can stop and grip. We like to talk about the whole car: tyres, brakes and maintenance first, then the upgrades you are after. Tell us what you want the car to feel like and how you use it, and we will help you plan sensible steps.'},
            {'h2': 'Customisation and looks', 'p': 'Customisation covers more than power. Wheels, tyres and styling parts change how a car looks and sits. Send us photos of the look you want or the parts you have in mind and we will tell you what is involved.'},
            {'h2': 'Japanese performance cars welcome', 'p': 'Alongside European cars we see the Toyota GR Supra, the GR Yaris with its 1.6 litre turbo three-cylinder and GR-Four all-wheel drive, and the Civic Type R. If you drive something similar, we would like to see it.'},
        ],
        'checklist_h2': 'Common requests',
        'checklist': ['Blow-off valves and intake parts', 'Brake upgrades to match more power', 'Rims and tyre packages', 'Styling and customisation parts', 'A health check before or after a build'],
        'photo': 'ig-Df_xwuKknHB', 'photo_alt': 'White Toyota GR Yaris, a turbo hot hatch with GR-Four all-wheel drive',
        'job': 'Honda Civic Type R FK8: HKS Super SQV4 universal blow-off valve fitted.',
        'related': ['brake-upgrade-skudai', 'rims-tyres-skudai', 'european-car-service-skudai'],
        'faqs': [
            {'q': 'Can you fit parts I have bought myself?', 'a': 'Send us the part details and your car model on WhatsApp first. We will tell you if it suits your car and what fitting involves.'},
            {'q': 'Will an upgrade affect my car\'s reliability?', 'a': 'A well-chosen part fitted properly on a healthy car is the right start. That is why we look at maintenance, brakes and tyres before and alongside upgrades.'},
            {'q': 'Do you work on Japanese performance cars?', 'a': 'Yes. We have had the Civic Type R, GR Supra and GR Yaris in the workshop. European cars remain our speciality.'},
            {'q': 'Can you help me plan a build?', 'a': 'Yes. Tell us how you use the car and what you want from it, and we will suggest an order that makes sense.'},
            {'q': 'Do you do styling and customisation?', 'a': 'Yes, customisation is part of our work. Send photos of what you have in mind so we can talk it through.'},
        ],
        'wa': "Hi TLN, I'm interested in a performance upgrade. My car and what I'm after: ",
    },
    {
        'slug': 'brake-upgrade-skudai', 'name': 'Brakes and brake upgrades', 'short': 'Brakes',
        'board_line': 'Pads, discs, fluid and upgraded brake systems.',
        'title': 'Brake Service and Brake Upgrade in Skudai | TLN Motor World',
        'desc': 'Brake pads, discs, brake fluid and brake system upgrades for European and performance cars in Skudai, Johor. WhatsApp TLN Motor World to book a check.',
        'h1': 'Brakes and brake upgrades in Skudai',
        'lead': 'Stopping power that matches the car.',
        'intro': 'Brake systems are one of the things TLN Motor World specialises in. Heavy European cars and fast performance cars ask a lot of their brakes, and Johor traffic adds plenty of stop-start. We replace pads, discs and fluid, and we fit upgraded brake systems when the car needs more.',
        'sections': [
            {'h2': 'Pads and discs', 'p': 'Pads wear with every stop, and discs wear with them. When the Mercedes-AMG G63 on our services page came in, front and rear brake pads were part of the job. We look at pad thickness, disc condition and how evenly things are wearing, then tell you what is due now and what can wait.'},
            {'h2': 'Brake fluid', 'p': 'Brake fluid takes in moisture over time, and that lowers its boiling point. In a hot climate, with hard braking on the highway or down a ramp, that matters. If your service book says the fluid is due, or nobody can remember when it was last changed, have it checked.'},
            {'h2': 'Upgrading a brake system', 'p': 'If the car has more power than it left the factory with, or you drive it hard, an upgraded brake set-up may make sense. Bigger discs, different pads or a full system upgrade each suit a different goal. Tell us how you drive, and we will suggest what fits your car and your wheels.'},
        ],
        'checklist_h2': 'Have your brakes checked if',
        'checklist': ['You hear squealing or grinding when braking', 'The pedal feels soft or goes further down', 'The car pulls to one side under braking', 'You feel a shudder through the pedal or steering', 'The brake warning light is on', 'You have added power or plan track days'],
        'photo': 'ig-CuqR3S2SFxA', 'photo_alt': 'Black Audi RS7 Sportback with red brake calipers',
        'job': 'Mercedes-AMG G63: front and rear brake pads replaced during a full service.',
        'related': ['performance-upgrades-skudai', 'rims-tyres-skudai', 'european-car-service-skudai'],
        'faqs': [
            {'q': 'How do I know my brake pads are worn?', 'a': 'Squealing, grinding, a warning light, or a pedal that feels different are the usual signs. Many European cars have a pad wear sensor that lights up on the dash. Send us a photo and we will advise.'},
            {'q': 'Do I need new discs with new pads?', 'a': 'Not always. It depends on disc thickness and condition. We check and tell you before anything is replaced.'},
            {'q': 'Will bigger brakes fit my wheels?', 'a': 'It depends on the brake kit and your rim size and design. Tell us your current rims and tyre size, and we can check clearance with you.'},
            {'q': 'How often should brake fluid be changed?', 'a': 'Follow your service book. Many manufacturers set a time interval rather than mileage, because fluid ages even when the car is not driven much.'},
            {'q': 'Is it safe to drive with the brake light on?', 'a': 'Do not ignore it. If the pedal feels wrong, stop driving and call us. If the car brakes normally, WhatsApp us a photo and book a check soon.'},
        ],
        'wa': "Hi TLN, I'd like my brakes checked. My car is: ",
    },
    {
        'slug': 'rims-tyres-skudai', 'name': 'Rims and tyres', 'short': 'Rims and tyres',
        'board_line': 'Premium wheels and tyres, sized and fitted right.',
        'title': 'Rims and Tyres in Skudai for European Cars | TLN Motor World',
        'desc': 'Premium rims and tyres for European and performance cars in Skudai, Johor. Sizing, staggered set-ups and fitting at TLN Motor World. WhatsApp your tyre size.',
        'h1': 'Rims and tyres in Skudai',
        'lead': 'Premium wheels and tyres that suit the car.',
        'intro': 'Premium wheels and tyres are one of our specialities. A new set of rims changes how a car looks, and the right tyres change how it drives. We help you choose sizes that fit, and we fit them at our workshop in Taman Industri Jaya.',
        'sections': [
            {'h2': 'A real fitment: BMW G20 3 Series', 'p': 'This G20 3 Series now wears M3-style rims, which suit the car\'s lines and give it a sportier stance. The tyres are Dunlop Sport Maxx LUX in a staggered set-up: 225/40R19 at the front and 255/35R19 at the rear. Wider rear tyres put more rubber on the road where a rear-wheel-drive car needs it.'},
            {'h2': 'Getting the size right', 'p': 'Rim diameter, width and offset all decide whether a wheel sits nicely or rubs. The tyre size then has to keep the overall diameter close to standard, so the speedometer and the car\'s systems stay happy. WhatsApp us your current tyre size, which is printed on the sidewall, and the rims you like.'},
            {'h2': 'When tyres need replacing', 'p': 'Hot roads and hard driving wear tyres faster. Look at tread depth, uneven wear across the tyre, cracks in the sidewall and the date code. If one tyre wears much faster on one edge, tell us. It is worth finding out why before fitting new ones.'},
        ],
        'checklist_h2': 'Send us these on WhatsApp',
        'checklist': ['Your car model and year', 'The tyre size from the sidewall (for example 225/40R19)', 'Photos of the rims you like', 'Whether you want a staggered set-up', 'How you drive: daily, highway, or spirited'],
        'photo': 'ig-Dfmf83Vkofd', 'photo_alt': 'Matte black BMW G20 3 Series with a set of M3-style rims and tyres in the workshop',
        'job': 'BMW G20 3 Series: M3-style rims with Dunlop Sport Maxx LUX tyres, 225/40R19 front and 255/35R19 rear.',
        'related': ['brake-upgrade-skudai', 'performance-upgrades-skudai', 'european-car-service-skudai'],
        'faqs': [
            {'q': 'What does 225/40R19 mean?', 'a': '225 is the tyre width in millimetres, 40 is the sidewall height as a percentage of that width, R means radial construction, and 19 is the rim diameter in inches.'},
            {'q': 'What is a staggered set-up?', 'a': 'Wider tyres, and often wider rims, at the rear than at the front. The BMW G20 on this page runs 225/40R19 front and 255/35R19 rear.'},
            {'q': 'Can you fit rims I bought online?', 'a': 'Send us the rim size, width and offset with your car model first. We will tell you if they suit the car before you bring them in.'},
            {'q': 'Which tyre brands do you fit?', 'a': 'Ask us on WhatsApp with your size and how you drive. The G20 on this page runs Dunlop Sport Maxx LUX.'},
            {'q': 'Will bigger rims make the ride harsher?', 'a': 'Usually a little, because the tyre sidewall gets lower. Choosing the right size and tyre keeps it comfortable for daily driving.'},
        ],
        'wa': "Hi TLN, I'm looking for rims or tyres. My car and current tyre size: ",
    },
]

SERVICES_HUB = {
    'title': 'Car Services in Skudai, Johor | TLN Motor World',
    'desc': 'Servicing, oil change, repairs and diagnostics, performance upgrades, brakes, rims and tyres for European and performance cars in Taman Industri Jaya, Skudai.',
    'h1': 'Our services',
    'lead': 'Everything a European or performance car needs, under one roof in Skudai.',
    'intro': 'TLN Motor World is a European car specialist in Taman Industri Jaya, Skudai. We provide mechanical and electrical repair services, quality car servicing, and the performance, brake and wheel work that keen drivers come to us for. Pick a service below to see what it covers.',
}

CARS_HUB = {
    'title': 'Cars We Work On: European and Performance | TLN Motor World',
    'desc': 'Mercedes-Benz, BMW, Porsche and Audi servicing and repairs in Skudai, plus Japanese performance cars like the GR Supra, GR Yaris and Civic Type R.',
    'h1': 'Cars we work on',
    'lead': 'European cars are our speciality. Fast Japanese cars are welcome too.',
    'intro': 'These are cars that have been through our workshop in Taman Industri Jaya. If your car is not listed, WhatsApp us the model and year.',
    'others_h2': 'Japanese performance cars',
    'others': [
        {'name': 'Toyota GR Supra', 'line': 'Routine service with an oil change and a full check.'},
        {'name': 'Toyota GR Yaris', 'line': '1.6 litre turbo three-cylinder with GR-Four all-wheel drive, in the workshop in November 2026.'},
        {'name': 'Honda Civic Type R FK8', 'line': 'HKS Super SQV4 blow-off valve fitted.'},
        {'name': 'Lamborghini Urus', 'line': 'Door handle fix.'},
    ],
}

# Job log entries: date, photo key, car, what was done (only what the post says), service slug link
JOBS = [
    {'id': 'DgcYo6FkkAC', 'date': '2026-12-02', 'car': 'Toyota GR Supra and GR Yaris', 'what': 'Two Toyota GR cars in one frame: a rear-wheel-drive sports car and a performance hot hatch.', 'svc': 'performance-upgrades-skudai'},
    {'id': 'Df_xwuKknHB', 'date': '2026-11-21', 'car': 'Toyota GR Yaris', 'what': '1.6 litre turbo three-cylinder and GR-Four all-wheel drive. In the workshop today.', 'svc': 'performance-upgrades-skudai'},
    {'id': 'Dfv9c9lSI9V', 'date': '2026-11-14', 'car': 'Honda Civic Type R FK8', 'what': 'HKS Super SQV4 universal blow-off valve fitted.', 'svc': 'performance-upgrades-skudai', 'video': 'https://www.instagram.com/reel/Dfv9c9lSI9V/'},
    {'id': 'DftMsZmEr4p', 'date': '2026-11-13', 'car': 'Toyota GR Supra', 'what': 'Routine service: oil change and a check over the whole car.', 'svc': 'oil-change-skudai'},
    {'id': 'Dfmf83Vkofd', 'date': '2026-11-11', 'car': 'BMW G20 3 Series', 'what': 'M3-style rims with Dunlop Sport Maxx LUX tyres, 225/40R19 front and 255/35R19 rear.', 'svc': 'rims-tyres-skudai'},
    {'id': 'DLtYnxaTBDU', 'date': '2025-07-04', 'car': 'Porsche Panamera 4S x2', 'what': 'A rare sight: two Panamera 4S, same colour, same rims, side by side.', 'svc': 'european-car-service-skudai'},
    {'id': 'C1jc7ERysEM', 'date': '2024-01-01', 'car': 'Mercedes-AMG G63 (ONYX G7X)', 'what': 'Engine oil, automatic transmission oil, front and rear brake pads and main battery.', 'svc': 'european-car-service-skudai'},
    {'id': 'C0GZj0Ey465', 'date': '2023-11-25', 'car': 'Lamborghini Urus', 'what': 'Door handle fix.', 'svc': 'car-repair-diagnostics-skudai'},
    {'id': 'CuqR3S2SFxA', 'date': '2023-07-13', 'car': 'Audi RS7 Sportback', 'what': 'In the workshop at TLN Motor World.', 'svc': 'european-car-service-skudai'},
]

WORK = {
    'title': 'Job Log: Recent Cars at TLN Motor World, Skudai',
    'desc': 'Recent jobs at TLN Motor World in Skudai: Mercedes-AMG G63 service, BMW G20 rims and tyres, Civic Type R blow-off valve, GR Supra oil change and more.',
    'h1': 'Job log',
    'lead': 'Recent cars and jobs from our Skudai workshop, newest first.',
    'intro': 'Every entry here comes from a post on our Instagram. We only list what the post shows, so some entries are simply cars that came through the workshop.',
}

AREAS_HUB = {
    'title': 'Areas We Serve Around Skudai, Johor | TLN Motor World',
    'desc': 'TLN Motor World in Taman Industri Jaya, Skudai serves drivers from Bukit Indah, Mutiara Rini, Taman Universiti, Iskandar Puteri, Tampoi and Senai.',
    'h1': 'Areas we serve',
    'lead': 'All within about 20 km of our workshop in Taman Industri Jaya.',
    'intro': 'Most of our customers drive in from the south-west of Johor Bahru. Each page below has directions and the services drivers from that area ask about most.',
}

ABOUT = {
    'title': 'About TLN Motor World Sdn Bhd, Skudai | European Car Specialist',
    'desc': 'TLN Motor World Sdn Bhd is a European car specialist workshop in Taman Industri Jaya, Skudai, Johor: servicing, repairs, performance, brakes, wheels and tyres.',
    'h1': 'About TLN Motor World',
    'lead': 'A European car specialist in Taman Industri Jaya, Skudai.',
    'paras': [
        'TLN Motor World Sdn Bhd is a workshop for people who care about their cars. Our speciality is European cars, and our work covers European car servicing, performance upgrades, brake systems, premium wheels and tyres, and customisation.',
        'From daily servicing to high-performance builds, the approach is the same: find out what the car needs, explain it in plain words, and do the job properly. We provide mechanical and electrical repair services, and we handle the faults and problems that come with owning a car.',
        'You will find us at 9, Jalan Bistari 9, Taman Industri Jaya, 81300 Skudai. Some older listings online still show a previous address, so please use this one. We are open Monday to Saturday, 10am to 5pm.',
        'We post the cars and jobs that come through the workshop on Instagram and Facebook, from Mercedes-AMG and Porsche to GR Supras and Civic Type Rs. Have a look, then WhatsApp us about yours.',
    ],
    'facts_h2': 'Company details',
    'facts': [['Company', 'TLN Motor World Sdn Bhd'], ['Registration no.', '201601000206 (1171131-P)'], ['Address', '9, Jalan Bistari 9, Taman Industri Jaya, 81300 Skudai, Johor'], ['Hours', 'Monday to Saturday, 10am to 5pm. Closed Sunday.']],
    'follow_h2': 'Follow the workshop',
}

CONTACT = {
    'title': 'Contact TLN Motor World, Skudai | WhatsApp 019-715 1718',
    'desc': 'WhatsApp or call TLN Motor World on 019-715 1718 or 016-756 6319. 9, Jalan Bistari 9, Taman Industri Jaya, Skudai. Open Monday to Saturday, 10am to 5pm.',
    'h1': 'Contact TLN Motor World',
    'hours': 'Monday to Saturday, 10am to 5pm. Closed on Sunday.',
    'lead': 'WhatsApp is the fastest way to reach us.',
    'tips_h2': 'What to send us',
    'tips': ['Your car model and year', 'What you need, or what the car is doing', 'A photo of any warning light, or the tyre size from the sidewall', 'The day you would like to come in'],
    'old_address': 'Please note: some older listings show a previous address. We are now at 9, Jalan Bistari 9, Taman Industri Jaya.',
}

ARTICLES = {
    'title': 'Car Care Articles from TLN Motor World, Skudai',
    'desc': 'Car care guides from TLN Motor World, the European car specialist in Skudai, Johor: servicing, brakes, tyres and performance.',
    'h1': 'Articles',
    'lead': 'Car care guides from our Skudai workshop.',
    'empty': 'Our first guides are on the way. Until then, the quickest answer to any question about your car is a WhatsApp message.',
}

PRIVACY = {
    'title': 'Privacy Notice | TLN Motor World',
    'desc': 'How TLN Motor World Sdn Bhd handles personal data from this website, WhatsApp and calls, under the Malaysian Personal Data Protection Act 2010.',
}

NOT_FOUND = {
    'title': 'Page not found | TLN Motor World',
    'h1': 'This page has gone for a test drive',
    'p': 'The page you wanted is not here. Try one of our services below, or WhatsApp us.',
}

REVIEW = {
    'title': 'Leave a Google review for TLN Motor World',
    'h1': 'Thanks for choosing TLN Motor World',
    'p': 'If you were happy with the work on your car, a short Google review helps other drivers in Skudai find us.',
    'btn': 'Write a Google review',
    'tips_h2': 'Not sure what to write?',
    'tips': ['Your car model and what we did', 'How the booking on WhatsApp went', 'How the car feels now'],
}

SCHEMA = {
    'desc': 'European car specialist workshop in Taman Industri Jaya, Skudai, Johor: servicing, oil change, mechanical and electrical repairs, performance upgrades, brake systems, rims and tyres.',
    'catalog': 'Workshop services',
}

LLMS = {
    'summary': 'TLN Motor World Sdn Bhd is a European car specialist workshop at 9, Jalan Bistari 9, Taman Industri Jaya, 81300 Skudai, Johor, Malaysia. Services: European car servicing (Mercedes-Benz, BMW, Porsche, Audi), oil change, mechanical and electrical repairs and diagnostics, performance upgrades and customisation, brakes and brake upgrades, premium rims and tyres. Japanese performance cars (GR Supra, GR Yaris, Civic Type R) also seen. WhatsApp/call 019-715 1718, second line 016-756 6319. Open Monday to Saturday 10am to 5pm, closed Sunday.',
}

MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
