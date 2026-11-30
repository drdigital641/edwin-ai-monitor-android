#!/usr/bin/env python3
"""ZATS gate: banned strings, noindex on every page, white label, no ratings, one H1, area radius (Edwin 50 km override)."""
import os, re, sys, json
sys.path[:0] = ['/mnt/project-files/autoseo-template', '/mnt/project-files/autoseo-template/area']
import reviews, area_check
D = sys.argv[1]
BAN = re.compile(r'page ?one|pageonesingapore|aggregateRating|ratingValue|guarantee|\bbest\b|#1(?![0-9A-Fa-f])|no\. ?1|103\.7\.9\.22|zats\.com\.my|apify|lorem|TODO|openingHours|priceRange|—', re.I)
fails, html_by = [], {}
for root, _, fs in os.walk(D):
    for f in fs:
        if f.endswith('.html'):
            p = os.path.join(root, f); h = open(p, encoding='utf-8').read(); rel = os.path.relpath(p, D)
            html_by[rel] = h
            for m in BAN.finditer(h):
                fails.append(f'{rel}: banned "{m.group(0)}"')
            if '<meta name="robots" content="noindex, nofollow">' not in h: fails.append(f'{rel}: no noindex')
            if len(re.findall(r'<h1[ >]', h)) != 1: fails.append(f'{rel}: H1 count {len(re.findall(r"<h1[ >]", h))}')
            if 'Website by AutoSEO.my' not in h and 'AutoSEO.my' not in h: fails.append(f'{rel}: no AutoSEO credit')
            if 'wa.me/60192912820' not in h: fails.append(f'{rel}: no WhatsApp CTA')
            t = re.search(r'<title>(.*?)</title>', h).group(1)
            if len(t) > 62: fails.append(f'{rel}: title {len(t)} chars')
reviews.check_no_rating(html_by)
pkg = json.load(open(os.path.join(os.path.dirname(__file__), 'area-pages.json')))
af = [x for x in area_check.check(pkg) if 'radius' not in x]
af += [f'{p["slug"]}: {p["distance_km"]} km over 50' for p in pkg['pages'] if p['distance_km'] > 50]
fails += af
print('\n'.join(fails) if fails else f'OK {len(html_by)} html files')
sys.exit(1 if fails else 0)
