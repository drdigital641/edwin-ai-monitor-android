"""Check a translated strings file against strings_en.py. Usage: python3 check_lang.py ms|zh"""
import importlib, sys
c = sys.argv[1]
en = importlib.import_module('strings_en'); t = importlib.import_module('strings_' + c)
KEEP = {'slug', 'group', 'photos', 'related', 'photo', 'distance_km', 'link', 'hero_photo', 'rail', 'intro_photos'}
bad = []
def walk(a, b, path):
    if type(a) != type(b) and not (isinstance(a, (list, tuple)) and isinstance(b, (list, tuple))):
        bad.append(f'{path}: type {type(a).__name__} vs {type(b).__name__}'); return
    if isinstance(a, dict):
        for k in a:
            if k not in b: bad.append(f'{path}.{k}: missing'); continue
            if k in KEEP and a[k] != b[k]: bad.append(f'{path}.{k}: must stay {a[k]!r}')
            if k not in KEEP: walk(a[k], b[k], f'{path}.{k}')
    elif isinstance(a, (list, tuple)):
        if len(a) != len(b): bad.append(f'{path}: length {len(a)} vs {len(b)}'); return
        for i, (x, y) in enumerate(zip(a, b)): walk(x, y, f'{path}[{i}]')
    elif isinstance(a, str) and a.strip() and a == b and not any(x in a for x in ('BMW', 'Audi', 'MINI', 'Volkswagen', 'SSM', '017', 'AUDI', 'VW', 'MB', 'HYB')) and len(a) > 3:
        bad.append(f'{path}: not translated: {a[:50]!r}')
for n in ['WA', 'UI', 'PHOTOS', 'PROCESS', 'HOME', 'SERVICES', 'SERVICES_HUB', 'WORK', 'AREAS', 'AREAS_HUB', 'ABOUT', 'CONTACT', 'FAQ', 'ARTICLES', 'PRIVACY', 'NOT_FOUND', 'SCHEMA', 'LLMS']:
    walk(getattr(en, n), getattr(t, n, None), n)
for s in t.SERVICES + t.AREAS:
    if c == 'ms' and len(s['title']) > 60: bad.append(f'{s["slug"]}: title {len(s["title"])} chars (max 60)')
    if len(s['desc']) > 160: bad.append(f'{s["slug"]}: desc {len(s["desc"])} chars (max 160)')
for n in ['HOME', 'SERVICES_HUB', 'WORK', 'AREAS_HUB', 'ABOUT', 'CONTACT', 'FAQ', 'ARTICLES', 'PRIVACY', 'NOT_FOUND']:
    d = getattr(t, n)
    if c == 'ms' and len(d['title']) > 60: bad.append(f'{n}: title {len(d["title"])} chars (max 60)')
print('\n'.join(bad) if bad else f'OK {c}')
