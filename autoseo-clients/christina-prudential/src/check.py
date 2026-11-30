#!/usr/bin/env python3
"""Pre-upload gate for the Christina Ang preview (Edwin brief 30 Nov 2026). Exit 1 on any problem.
Banned: invented phone/WhatsApp links, Prudential logo files, ratings/reviews, "official Prudential site" claims,
guaranteed returns, product (PRU...) names, placeholders, Page One credits. Also: noindex + one H1 + disclaimer +
AutoSEO credit on every page, no preview URL leaks into the autoseo.my root files (not shipped here)."""
import os, re, sys

DIST = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'dist')
BANNED = [
    (r'tel:(?!\+60167780781")', 'click-to-call link to a number that is not Christina\'s'),
    (r'wa\.me/(?!60167780781)|api\.whatsapp\.com', 'WhatsApp link to a number that is not Christina\'s'),
    (r'(?<![\w/.-])(?!\+?60 ?16-?778 ?0781)(?:\+?6?01\d[\s-]?\d{3,4}[\s-]?\d{4})(?![\w])', 'phone-number-like string (not Christina\'s)'),
    (r'(?i)cashback|rebat|回扣|现金回馈', 'poster cashback offer (ended 30 Jun 2026)'),
    (r'(?i)prudential[-_ ]?logo|pru[-_]?logo|prudential\.(png|svg|jpg|webp)', 'Prudential logo asset'),
    (r'(?i)aggregateRating|ratingValue|"Review"|★|⭐', 'rating / review markup'),
    (r'(?i)official prudential (web)?site|prudential official|the official site of prudential', '"official Prudential site" claim'),
    (r'(?i)guarantee|dijamin|jaminan pulangan|保证|保證', 'guarantee wording'),
    (r'\bPRU(?!Wealth Enrich 2\.0|Elite Flex)[A-Za-z]', 'Prudential product name (only PRUWealth Enrich 2.0 / PRUElite Flex allowed, Edwin 11:35pm)'),
    (r'(?i)lorem|ipsum|Reel 0\d|TODO|XXXX', 'placeholder'),
    (r'(?i)page ?one|pageonesingapore', 'Page One credit/asset (white label)'),
    (r'(?i)\bRM ?\d|\d+(\.\d+)? ?%|per annum|p\.a\.', 'price / rate / percentage'),
    (r'—|–', 'em/en dash in copy'),
]
probs = []
n = 0
for root, _, files in os.walk(DIST):
    for f in files:
        p = os.path.join(root, f)
        rel = os.path.relpath(p, DIST)
        if f.endswith(('.png', '.jpg', '.webp', '.woff2', '.ico')):
            if re.search(r'(?i)prudential|pru[-_]logo', f):
                probs.append(f'{rel}: Prudential-named asset')
            continue
        t = open(p, encoding='utf-8').read()
        if f == 'p1-cta.js':
            continue   # shared tracker (regexes for wa.me/tel are its job)
        body = re.sub(r'<script type="application/ld\+json">.*?</script>', '', t, flags=re.S) if f.endswith('.html') else t
        body = re.sub(r'href="https://wa\.me/60167780781\?text=[^"]*"', 'href="WA"', body)   # URL-encoded prefill text is not a rate
        for rx, why in BANNED:
            if f.endswith(('.css', '.js', '.svg')) and (why in ('em/en dash in copy', 'price / rate / percentage') or why.startswith('WhatsApp link')):
                continue
            m = re.search(rx, t if 'aggregate' in rx else body)
            if m:
                probs.append(f'{rel}: {why} -> {m.group(0)!r}')
        if f.endswith('.html'):
            n += 1
            if '<meta name="robots" content="noindex, nofollow">' not in t:
                probs.append(f'{rel}: missing noindex meta')
            if len(re.findall(r'<h1[\s>]', t)) != 1:
                probs.append(f'{rel}: H1 count != 1')
            if 'Christina Ang' not in t or 'Prudential Assurance Malaysia Berhad' not in t:
                probs.append(f'{rel}: agent disclaimer missing')
            if not re.search(r'<a href="https://autoseo\.my/">[^<]*AutoSEO\.my[^<]*</a>', t):
                probs.append(f'{rel}: AutoSEO.my footer credit missing')
            if 'p1-cta.js' not in t:
                probs.append(f'{rel}: tap tracker missing')
            for a in re.findall(r'<a [^>]*href="(?:https://wa\.me/|tel:)[^"]*"[^>]*>', t):
                if 'data-cta=' not in a or 'data-ref=' not in a:
                    probs.append(f'{rel}: WhatsApp/call link without data-cta + data-ref')
            if 'wa.me/60167780781' not in t or 'tel:+60167780781' not in t:
                probs.append(f'{rel}: WhatsApp or call CTA missing')
            if re.search(r'poster|christina-cashback', t, re.I) and 'img' in t and re.search(r'<img[^>]*cashback', t, re.I):
                probs.append(f'{rel}: poster image shown')
            for a in re.findall(r'<a [^>]*href="https://www\.facebook\.com/[^"]*"[^>]*>', t):
                if 'data-cta="facebook_message"' not in a and 'data-cta' not in a:
                    probs.append(f'{rel}: untracked Facebook link')
print(f'checked {n} html pages')
if probs:
    print('\n'.join(probs))
    sys.exit(1)
print('OK: banned-string gate passed')
