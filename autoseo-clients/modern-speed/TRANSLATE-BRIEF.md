# Modern Speed translation brief (Rule 6: cheap translation of finished English, 11 Dec 2026)

Translate /home/user/ms/src/strings_en.py into ONE target language, writing strings_<lang>.py next to it.
Keep the module structure identical; translate only string VALUES.
- Keep every dict key, list order and length, 'slug', 'photo', 'related' values exactly. Keep the REVIEWS 'who' values (A.T., J.H., D.A.).
- REVIEWS 'text': translate the meaning faithfully (they are customer quotes; do not add praise).
- Never translate or change: Modern Speed, Modern Speed Auto Garage Sdn Bhd, brand/model names (Mercedes-Benz, Mercedes-AMG, AMG, BMW, Porsche, Lamborghini, Audi, Volkswagen, Range Rover, Jaguar, Bentley, Ferrari, Rolls-Royce, C-Class, S-Class, GLC, Cayenne, Macan, Panamera, 911, Huracan, Urus, Aventador, Gallardo, XJ, 2 Series Gran Coupe, S 63, MB 229, Liqui Moly, DSG), phone 010-665 8331, registration 202001003830 (1360150-D), street address "9, Jalan Mutiara Emas 5, Taman Mount Austin, 81100 Johor Bahru", Facebook, Instagram, Google, WhatsApp, Waze.
- UI 'footer_credit' stays exactly "Website by AutoSEO.my". UI 'reviews' must be exactly: ms "Lihat ulasan 5 bintang kami di Google", zh "看看我们的 5 星 Google 评价".
- Place names: Malay keeps Malay/English names. Chinese: 新山 (Johor Bahru / JB), 柔佛 (Johor), 士姑来 (Skudai), 巴西古当 (Pasir Gudang), 依斯干达公主城 (Iskandar Puteri), 新加坡 (Singapore), 新山市中心 (JB City Centre); keep Latin for Mount Austin, Tebrau, Austin Heights, Setia Indah, Taman Daya, Permas Jaya, Johor Jaya, Bukit Indah (you may write 地不佬 for Tebrau if natural, else keep Latin).
- 'ms' = natural Bahasa Melayu (Malaysia), plain and friendly workshop vocabulary (bengkel kereta, servis kereta, tukar minyak hitam, pad brek, penyerap hentakan, kotak gear, aircond kereta, penjajaran roda / wheel alignment, tayar). 'zh' = Simplified Chinese, Malaysian usage, plain (欧洲车专家, 保养, 换机油, 刹车皮, 避震器, 波箱, 冷气, 四轮定位, 轮胎).
- No new facts. No prices, ratings, "best", "terbaik", "最好", "guaranteed", "jaminan", "保证", "warranty". Keep the meaning, not word-for-word.
- Titles ('title' keys) under 60 characters where possible (Chinese naturally shorter), keep "| Modern Speed" endings. 'desc' under ~160 characters.
- 'wa' values (WhatsApp prefill): natural, no emoji, keep the trailing ": " so the customer can type after it.
- No em dashes (—) anywhere. Valid Python, UTF-8. Use ’ escapes or plain apostrophes as you like.
- Validate: python3 -c "import importlib.util as u;s=u.spec_from_file_location('m','<out>');m=u.module_from_spec(s);s.loader.exec_module(m);print('ok')"
- Do not touch any other file. Do not upload anything. Reply with one line: done + file path.
