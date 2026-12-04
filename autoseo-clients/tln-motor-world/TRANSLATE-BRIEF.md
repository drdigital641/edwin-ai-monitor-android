# TLN Motor World translation brief (Rule 6: cheap translation of the finished English, 4 Dec 2026)

Translate English Python modules in src/ (strings_en.py, areas_en.py, cars_en.py) into ONE target language each,
writing strings_<lang>.py, areas_<lang>.py, cars_<lang>.py next to them. Keep module structure identical except string VALUES.
- Keep every dict key, list order, slug, 'id', 'svc', 'photo' keys (ig-...), dates, URLs, numbers (distance_km), {km} placeholder exactly.
- Never translate or change: brand/model/part names (TLN Motor World, TLN, Mercedes-Benz, Mercedes-AMG, G63, ONYX G7X, BMW, G20, M3, Porsche, Panamera 4S, Cayenne, Macan, 911, Audi, RS7 Sportback, Lamborghini Urus, Toyota GR Supra, GR Yaris, GR-Four, Honda Civic Type R FK8, HKS Super SQV4, Dunlop Sport Maxx LUX), tyre sizes (225/40R19, 255/35R19), phone numbers 019-715 1718 / 016-756 6319, the street address "9, Jalan Bistari 9, Taman Industri Jaya, 81300 Skudai, Johor", registration number, @tlnmotorworld, the 'arc' value in HOME (keep English, it is a logo-like ring), the MONTHS list only for 'ms' (Malay month names) and 'zh' (keep but unused: use 一月..十二月).
- Place names: Malay keeps Malay names. Chinese: use common Malaysian Chinese names where well known: 士姑来 (Skudai), 新山 (Johor Bahru), 柔佛 (Johor), 依斯干达公主城 (Iskandar Puteri), 甘榜加拉 (Tampoi)? NO: Tampoi = 淡杯, 振林山 (Gelang Patah), 士乃 (Senai), 双威? no. If unsure keep the Latin name (Bukit Indah, Mutiara Rini, Taman Universiti, Taman Sutera Utama, Medini, Kempas, Kangkar Pulai, Lima Kedai, Perling). Taman Industri Jaya stays Latin.
- 'ms' = natural Bahasa Melayu (Malaysia), plain and friendly, bengkel kereta vocabulary (servis kereta, tukar minyak hitam, pad brek, sport rim, tayar). 'zh' = Simplified Chinese, Malaysian usage, plain (保养, 换机油, 刹车皮, 轮毂/钢圈, 轮胎, 欧洲车专家).
- No new facts. No prices, ratings, "best", "guaranteed". Keep the meaning, not word-for-word.
- Titles (keys 'title') under 60 characters where possible (Chinese naturally shorter); meta 'desc' under ~160 characters.
- 'wa' values (WhatsApp prefill): natural, no emoji.
- UI 'reviews' must be exactly: ms "Lihat ulasan 5 bintang kami di Google", zh "看看我们的 5 星 Google 评价". UI 'footer_credit' stays "Website by AutoSEO.my" in every language.
- No em dashes. Valid Python, UTF-8. Validate: python3 -c "import importlib.util as u;s=u.spec_from_file_location('m','<out>');m=u.module_from_spec(s);s.loader.exec_module(m)"
- Do not touch any other file. Do not upload anything.
