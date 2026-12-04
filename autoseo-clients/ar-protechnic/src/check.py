#!/usr/bin/env python3
"""AR Protechnic gate: banned strings, one H1, titles, no ratings, tracked CTAs, no per-page noindex, white label, area radius."""
import os, re, sys, json
sys.path[:0] = ['/mnt/project-files/autoseo-template', '/mnt/project-files/autoseo-template/area']
import reviews, area_check
D = sys.argv[1]
BAN = re.compile(r'page ?one|pageonesingapore|aggregateRating|ratingValue|guarante|\bbest\b|terbaik|最好|#1(?![0-9A-Fa-f])|no\. ?1|apify|lorem|TODO|—|volkswagen specialist|\b4\.0\b|37 reviews|warranty provided', re.I)
fails, html_by = [], {}
for root, _, fs in os.walk(D):
    for f in fs:
        if not f.endswith('.html'): continue
        p = os.path.join(root, f); h = open(p, encoding='utf-8').read(); rel = os.path.relpath(p, D)
        html_by[rel] = h
        vis = re.sub(r'<script.*?</script>|<style.*?</style>', '', h, flags=re.S)
        for m in BAN.finditer(vis): fails.append(f'{rel}: banned "{m.group(0)}"')
        if 'noindex' in h: fails.append(f'{rel}: per-page noindex (must come from the preview switch)')
        if len(re.findall(r'<h1[ >]', h)) != 1: fails.append(f'{rel}: H1 count {len(re.findall(r"<h1[ >]", h))}')
        if 'tel:+60391743700' not in h: fails.append(f'{rel}: no call CTA')
        if 'p1-cta.js' not in h: fails.append(f'{rel}: no tracker')
        for a in re.findall(r'<a [^>]*href="(?:tel:|https://wa\.me)[^>]*>', h):
            if 'data-cta=' not in a: fails.append(f'{rel}: untracked CTA {a[:60]}')
        t = __import__("html").unescape(re.search(r"<title>(.*?)</title>", h).group(1))
        if len(t) > 62 and not rel.startswith('zh'): fails.append(f'{rel}: title {len(t)} chars')
        if '?v=' not in h: fails.append(f'{rel}: no cache-bust')
reviews.check_no_rating(html_by)
pkg = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'area-pages.json')))
fails += area_check.check(pkg)
print('\n'.join(fails) if fails else f'OK {len(html_by)} html files')
sys.exit(1 if fails else 0)
