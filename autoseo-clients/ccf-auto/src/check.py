#!/usr/bin/env python3
"""CCF gate: banned strings, noindex on every page (review too), white label, no ratings, one H1, WhatsApp CTA, title length."""
import os, re, sys
sys.path[:0] = ['/mnt/project-files/autoseo-template']
import reviews
D = sys.argv[1]
BAN = re.compile(r'page ?one|pageonesingapore|aggregateRating|ratingValue|guarantee|\bbest\b|#1(?![0-9A-Fa-f])|no\. ?1|apify|lorem|TODO|priceRange|from RM|RM ?\d|warrant|—|towing|tow truck|Ah Wong|terbaik|最好|保证|jaminan', re.I)
fails, html_by = [], {}
for root, _, fs in os.walk(D):
    for f in fs:
        if f.endswith('.html'):
            p = os.path.join(root, f); h = open(p, encoding='utf-8').read(); rel = os.path.relpath(p, D)
            html_by[rel] = h
            for m in BAN.finditer(re.sub(r'<script src=[^>]*>|data:[^"]*', '', h)):
                fails.append(f'{rel}: banned "{m.group(0)}"')
            if '<meta name="robots" content="noindex, nofollow">' not in h and not (rel.endswith('articles/index.html') and '<meta name="robots" content="noindex, follow">' in h): fails.append(f'{rel}: no noindex')
            if len(re.findall(r'<h1[ >]', h)) != 1: fails.append(f'{rel}: H1 count {len(re.findall(r"<h1[ >]", h))}')
            if rel.startswith('review'): continue
            if 'Website by AutoSEO.my' not in h: fails.append(f'{rel}: no AutoSEO credit')
            if 'wa.me/60197231235' not in h: fails.append(f'{rel}: no WhatsApp CTA')
            if 'p1-cta.js' not in h: fails.append(f'{rel}: no tracker')
            t = re.search(r'<title>(.*?)</title>', h).group(1)
            if len(t) > 66: fails.append(f'{rel}: title {len(t)} chars')
reviews.check_no_rating(html_by)
print('\n'.join(fails) if fails else f'OK {len(html_by)} html files')
sys.exit(1 if fails else 0)
