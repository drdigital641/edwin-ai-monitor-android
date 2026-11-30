# SITE-NOTES: christina-prudential (Christina Ang, Prudential agent, Malaysia)

## Part 1. Site rules

- Slug: christina-prudential. Brand: AutoSEO (white label: no Page One anywhere). Controller Client 6b0d8d71361e23754c8f777b (Preview, billing pending, golive_domain christinaprudential.my, golive off).
- Preview: https://autoseo.my/preview/christina-prudential/ (EN), /ms/, /zh/. Bridge site key autoseo, folder preview/christina-prudential/. No own .htaccess; preview/.htaccess noindex header + per-page robots meta. Not in autoseo.my sitemap.xml or llms.txt.
- Future live domain: christinaprudential.my (registered 30 Nov 2026 via Exabytes, NS Bluehost). DNS, addon and SSL untouched. Go live = golive one switch (site.json go_live_domain).
- Languages (Rule 6): English written once (src/strings_en.py); BM and 中文 are cheap translations (strings_ms.py, strings_zh.py). Change the English, then re-translate. Switcher EN / BM / 中文 underline tabs; hreflang en, ms, zh-Hans + x-default.
- Source: build repo folder autoseo-clients/christina-prudential/ (project files copy /mnt/project-files/autoseo-clients/christina-prudential/). Rule 0: later edits = read_live -> edit -> write with expected_sha256; never rebuild over live edits without Edwin's OK.
- YMYL insurance hard rules: she is an agent, not Prudential. No Prudential logos, wordmark, official brand chrome or official Prudential red. Agent disclaimer on every page (footer + near product text). No premiums, rates, returns, guarantees, claim amounts, waiting periods, limits, product (PRU...) names, ratings, reviews or reviewer names. Never invent phone, WhatsApp, email, address, agency code, agency name, licence number, Chinese name or office. Takaful vs conventional NOT confirmed: do not state either. Car/home: generic "Prudential's general insurance partners or a licensed general insurer", never a named general insurer.
- Contact: Facebook profile https://www.facebook.com/christina.ang.205554 only (data-cta="facebook_message", tracked by p1-cta.js). When Edwin sends a WhatsApp number: put it in facts.json, switch hero/float/footer CTAs to tracked wa.me, then ?p1test=1 test tap.
- No area pages until a real town/address is in facts.json (20 km MY rule). No /articles/ yet; article writer OFF until go-live (then 1 every 2 days).
- Gates before every upload: src/check.py (banned strings), tracking/cta_check.py, privacy/privacy_check.py, build key check + check_twins.

## Design log (30 Nov 2026, so the next site avoids them)
1. Theme base: light misty white #F4F7F5 with white and juniper-night #1D3430 bands alternating; honey-soft #FBEFD9 CTA band.
2. Type pair: Source Serif 4 600 headings + Nunito Sans body (self-hosted woff2); 中文 uses system CJK fonts.
3. Hero: typographic split hero (H1 + one line + Facebook CTA left, 8-cover chip panel right / below on phone), slow honey orbit ring SVG, no photo, no video.
4. Services pattern: 8 covers as icon chips in hero + "find your cover by life moment" grouped list rows (Health / Family / Saving / What you own).
5. Process pattern: 4-step consultation timeline (say hello, talk through needs, read the insurer's illustration, aftercare), vertical on phone, horizontal on desktop.
6. Proof pattern: no reviews; quiet "About this website" disclaimer card + honey note boxes near product text.
7. Header/footer: sticky misty header, brand wordmark + "Prudential agent, Malaysia", EN/BM/中文 underline tabs (honey underline), details menu on phone; rounded-top juniper footer with disclaimer + "Website by AutoSEO.my".
8. Shape language: soft 16-24px cards, 32px rounded band tops overlapping, pill buttons, authored 1.7px line icons.
Palette: ink #1F2B2A, juniper #2E4D45 (brand/CTA), honey #E9A94B (accent), line #D5E1DC.

## Part 2. Change log
(Bridge appends numbered lines on every write.)
