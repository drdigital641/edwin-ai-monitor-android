# CCF Auto translation brief (Rule 6: cheap translation of the finished English, 11 Dec 2026)

Translate src/strings_en.py and src/areas_en.py into ONE target language each, writing src/strings_<lang>.py and src/areas_<lang>.py.
Keep module structure identical; change only string VALUES that are visible copy.
- Keep exactly: every dict key, list order, 'slug', 'photo', 'related', 'services_focus', 'link', 'date', 'who', boolean values, URLs.
- Never translate or change: CCF Auto, CCF Auto Service Specialist, TotalEnergies, TotalEnergies Quartz, Quartz 7000/8000/9000, Future GF7,
  oil grades (0W-20, 5W-30, 5W-40, 10W-40), API SP, ACEA, Toyota Estima, PLUS, phone 019-723 1235, the street address
  "Jalan Teknologi 2/1, Kawasan Perindustrian IKS, 86200 Simpang Renggam, Johor", Google Maps, Waze, WhatsApp.
- STORIES 'quote' values: keep the English text unchanged, EXCEPT:
  * ms file: the N.B. item quote = "Jumaat lepas kereta saya mengalami kerosakan radiator yang menyebabkan suhu kereta naik 5 bar. Kebetulan exit simpang renggam jumpa bengkel ni dan kereta dah ok." and its 'translated' = False.
  * zh file: the L.K. item quote = "我的车estima所有的问题都能解决 送去其他车房不放心 老板有用系统扫描了才修理问题" and its 'translated' = False.
  (These are the reviewers' own original words from Google.)
- Place names: Malay keeps Malay names. Chinese: 新山 (Johor Bahru), 柔佛 (Johor), 居銮 -> use 居銮 (Kluang), 亚依淡 (Ayer Hitam), 马六甲 (Melaka),
  峇株巴辖 (Batu Pahat), 吉隆坡 (Kuala Lumpur), 新邦令金 (Simpang Renggam), 马江 (Machap), 南北大道 (North-South Expressway). Kawasan Perindustrian IKS stays Latin.
- 'ms' = natural Bahasa Melayu (Malaysia), plain and friendly, bengkel kereta vocabulary (servis kereta, tukar minyak hitam, imbasan diagnostik,
  radiator, enjin panas / overheat, kereta kontinental). 'zh' = Simplified Chinese, Malaysian usage, plain (保养, 换机油, 电脑扫描/诊断, 水箱, 过热, 欧洲车/大陆车).
- No new facts. No prices, ratings, "best", "terbaik", "最好", "guaranteed", "jaminan", "保证". No em dashes. Keep the meaning, not word-for-word.
- 'title' values under 60 characters where possible (Chinese shorter); 'desc' under ~160 characters.
- 'wa' values (WhatsApp prefill): natural, no emoji; keep the open ending (e.g. "Kereta saya ialah" / "我的车是").
- UI 'reviews' must be exactly: ms "Lihat ulasan 5 bintang kami di Google", zh "看看我们的 5 星 Google 评价". UI 'footer_credit' stays "Website by AutoSEO.my".
- MONTHS: ms Malay month names; zh keep a 12-item list 一月..十二月.
- ABOUT 'facts' is a list of [label, value] pairs: translate labels and values (address and phone unchanged).
- Valid Python, UTF-8. Validate each file: python3 -c "import importlib.util as u;s=u.spec_from_file_location('m','<out>');m=u.module_from_spec(s);s.loader.exec_module(m)"
- Do not touch any other file. Do not upload or commit anything.
