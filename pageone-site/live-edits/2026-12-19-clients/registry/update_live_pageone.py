#!/usr/bin/env python3
"""Patch a FRESH copy of the live pageonesingapore.com/clients/index.html with registry.json numbers and any missing
named cards (Rule 0: edit the live file, never rebuild from ref/). 19 Dec 2026, thread "Update Page One clients page".
Usage: python3 update_live_pageone.py live.html out.html [og-image-name]
Adds a ccard (img/clients/<host>.webp, 480x912) at the start of its industry block for every pageone+public+live registry
row whose host is not on the page; updates badges, chips, KPI spans, white-label tiles, meta, JSON-LD ItemList, dates."""
import html, json, os, re, sys, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from stats import stats as compute_stats
from build_pageone import BLOCK_OF, meta_text, og_alt, check, _e
SITE = 'https://pageonesingapore.com'

def main(src_path, out_path, og=None):
    reg = json.load(open(os.path.join(HERE, 'registry.json'))); st = compute_stats(reg)
    out = open(src_path, encoding='utf-8').read()
    named = [r for r in reg['records'] if r['visibility'] == 'public' and r['agency'] == 'pageone' and r['status'] == 'live']
    on_page = lambda h: ('href="https://%s/"' % h) in out or ('href="https://www.%s/"' % h) in out
    added = []
    for r in sorted(named, key=lambda r: r['live_date'] or ''):  # oldest first, each prepended -> newest ends up first
        if on_page(r['host']):
            continue
        b = BLOCK_OF[r['industry_id']]; file = r['card']['screenshot']
        since = datetime.date.fromisoformat(r['live_date']).strftime('Since %b %Y')
        card = (f'<a class="ccard" href="{r["url"]}" rel="noopener" target="_blank"><span class="phone"><img alt="{_e(r["name"])} website homepage" decoding="async" height="912" loading="lazy" src="/clients/img/clients/{file}" width="480"/></span>'
                f'<h3>{_e(r["name"])}</h3><p class="desc">{_e(r["card"]["tagline"])}</p><p class="since">{since}</p><p class="visit">{r["host"]} <span>Visit site ↗</span></p></a>')
        m = re.search(r'(<section aria-labelledby="%s-h"[^>]*>.*?<div aria-label="[^"]*" class="strip"[^>]*>)' % re.escape(b), out, re.S)
        out = out[:m.end()] + card + out[m.end():]; added.append(r)
    # badges + chips from the cards actually in each block
    counts = {}
    for m in re.finditer(r'<section aria-labelledby="([a-z-]+)-h" class="ind[^"]*" id="\1">.*?</section>', out, re.S):
        hosts = re.findall(r'<a class="ccard" href="https://(?:www\.)?([^/"]+)/"', m.group(0))
        counts[m.group(1)] = sum(1 for h in hosts if h != 'sggarage.com')
    for b, n in counts.items():
        out = re.sub(r'(<h2 id="%s-h">[^<]*<span class="count-badge">)[^<]*' % b, lambda m: m.group(1) + f'{n} website{"" if n == 1 else "s"}', out, count=1)
        out = re.sub(r'(<a class="chip" href="#%s">[^<]*<b>)\d+' % b, lambda m: m.group(1) + str(n), out, count=1)
    assert sum(counts.values()) == st['po_live'], (counts, st['po_live'])
    for k in ('po_live', 'po_industries', 'po_build', 'wl_live', 'wl_build'):
        out = re.sub(r'(<span data-reg="%s">)\d+' % k, lambda m: m.group(1) + str(st[k]), out)
    # white-label tiles (keep live markup, change numbers only)
    wl = re.search(r'<!-- wl-stats:start -->.*?<!-- wl-stats:end -->', out, re.S).group(0); w2 = wl
    w2 = re.sub(r'(<div class="value">)\d+(</div><div class="label">Launched in the last 30 days)', lambda m: m.group(1) + str(st['wl_last30']) + m.group(2), w2)
    w2 = re.sub(r'(<div class="value">)\d+(</div><div class="label">Industries covered)', lambda m: m.group(1) + str(len(st['wl_industries'])) + m.group(2), w2)
    w2 = re.sub(r'<ul class="wl-inds">.*?</ul>', '<ul class="wl-inds">' + ''.join(f'<li><span>{_e(l)}</span> <b>{n}</b></li>' for l, n in st['wl_industries']) + '</ul>', w2, flags=re.S)
    w2 = re.sub(r'<time datetime="[^"]*">[^<]*</time>', f'<time datetime="{st["updated_iso"]}">{st["updated"]}</time>', w2)
    out = out.replace(wl, w2)
    mt = meta_text(st)
    for p in (r'<meta name="description" content="', r'<meta property="og:description" content="', r'<meta name="twitter:description" content="'):
        out = re.sub('(' + p + ')[^"]*', lambda m: m.group(1) + _e(mt), out, count=1)
    out = re.sub(r'(<meta (?:property="og:image:alt"|name="twitter:image:alt") content=")[^"]*', lambda m: m.group(1) + _e(og_alt(st)), out)
    out = re.sub(r'("@type": "WebPage".*?"description": ")[^"]*', lambda m: m.group(1) + mt, out, count=1, flags=re.S)
    out = re.sub(r'("dateModified": ")\d{4}-\d{2}-\d{2}', lambda m: m.group(1) + st['updated_iso'], out)
    if og:
        out = re.sub(r'clients/img/og-clients-v\d+\.jpg', 'clients/img/' + og, out)
    # JSON-LD ItemList: append the new sites
    m = re.search(r'(<script type="application/ld\+json">\s*)(\{\s*"@context": "https://schema.org",\s*"@type": "CollectionPage".*?)(\s*</script>)', out, re.S)
    coll = json.loads(m.group(2)); items = coll['mainEntity']['itemListElement']
    have = {i['item']['url'] for i in items}
    for r in sorted(named, key=lambda r: r['live_date'] or ''):
        if r['url'] not in have and 'www.' + r['host'] not in ''.join(have):
            d = r['card']['tagline'] if r.get('card') else r['name']
            items.append({"@type": "ListItem", "position": len(items) + 1, "item": {"@type": "WebSite", "@id": r['url'] + '#website', "name": r['name'], "url": r['url'],
                          "description": d, "creator": {"@id": SITE + "/#business"}, "maintainer": {"@id": SITE + "/#business"}}})
    coll['mainEntity']['numberOfItems'] = len(items)
    out = out[:m.start(2)] + json.dumps(coll, indent=2, ensure_ascii=False) + out[m.end(2):]
    check(out, reg)
    open(out_path, 'w', encoding='utf-8').write(out)
    print('added', [r['host'] for r in added], 'counts', counts, 'items', len(items), 'stats', {k: st[k] for k in ('po_live', 'po_build', 'wl_live', 'wl_build', 'wl_last30')})

if __name__ == '__main__':
    main(*sys.argv[1:])
