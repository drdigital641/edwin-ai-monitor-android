# Translate brief (Rule 6 cheap translation), Prominent Autotech preview

Source: `src/content/en/*.json` (ui, services, brands, areas, pages). Target: `src/content/<lang>/` with the SAME file names,
the SAME JSON structure, the SAME keys, the SAME list lengths and order, the SAME "slug" values.

- Translate every human-readable string value. Do NOT translate: keys, "slug" values, numbers, "distance_km".
- Keep unchanged: brand and model names (Mercedes-Benz, BMW, C-Class, 3 Series, Maybach, ZF, Autel, PIWIS, Star Diagnosis, Guard My Ride, Prominent Autotech, Sdn Bhd),
  place and road names (Kota Damansara, Pusat Teknologi Sunsuria, NKVE, LDP, Sprint, DASH, Guthrie Corridor Expressway, 1 Utama, The Curve, IKEA ...), phone numbers, "{n}" placeholders, "@prominentautotech".
- In ui.json "creds" is a list of [title, note] pairs: translate both parts, keep the pairs.
- Malay (ms): natural Bahasa Malaysia as a Klang Valley workshop would write it. Use "servis", "bengkel", "kereta", "WhatsApp".
- Chinese (zh): Simplified Chinese (马来西亚华人常用说法), e.g. 保养, 车厂/维修中心, 诊断, 变速箱, 冷气. Use full-width punctuation inside Chinese text.
- Keep meaning exactly. Add nothing, remove nothing, no prices, no claims, no em dashes (—). Titles stay short (zh titles under 30 characters, ms titles under 65).
- Output valid JSON (UTF-8, ensure_ascii false). Validate each file with python3 json.load.
