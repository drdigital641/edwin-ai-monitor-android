import json, os, re
from playwright.sync_api import sync_playwright
r = json.load(open('verify-1213/out/results.json'))
bad = sorted({(x['url']) for x in r if x['fails']})
low = sorted({x['url'] for x in r if x['words'] < 110})
rep = ['https://sgcaraccident.sg/insurers/income/', 'https://mykar.my/contact/', 'https://aivs.sg/machines/topi-express/', 'https://ktech.my/zh/areas/']
os.makedirs('verify-1213/keep', exist_ok=True)
out = {}
JS = """(qs) => { const norm = s => (s||'').replace(/\\s+/g,' ').trim().toLowerCase();
 const vis = norm(document.body.innerText), tc = norm(document.body.textContent);
 return qs.map(q => { const n = norm(q); return {q, in_visible: vis.includes(n), in_textContent: tc.includes(n),
   in_visible_nopunct: vis.replace(/[^\\p{L}\\p{N}]+/gu,'').includes(n.replace(/[^\\p{L}\\p{N}]+/gu,'')),
   in_details_closed: Array.from(document.querySelectorAll('details:not([open]) summary')).some(s => norm(s.textContent).includes(n))}; }); }"""
with sync_playwright() as p:
    b = p.chromium.launch()
    for w, h in [(390, 844), (1280, 800)]:
        pg = b.new_context(viewport={'width': w, 'height': h}).new_page()
        for u in bad + low + rep:
            try:
                pg.goto(u, wait_until='load', timeout=45000)
                try: pg.wait_for_load_state('networkidle', timeout=10000)
                except Exception: pass
                qs = next((x['faq_missing'] for x in r if x['url'] == u and x['width'] == w and x['faq_missing']), [])
                full = []
                for x in r:
                    pass
                d = {'faq': pg.evaluate(JS, qs) if qs else [], 'textlen': pg.evaluate("document.body.innerText.length"),
                     'cjk': pg.evaluate("(document.body.innerText.match(/[\\u4e00-\\u9fff]/g)||[]).length")}
                out[f'{w} {u}'] = d
                name = re.sub(r'[^a-z0-9]+', '-', u.split('//')[1].lower()).strip('-')
                pg.screenshot(path=f'verify-1213/keep/{w}-{name}.png')
            except Exception as e:
                out[f'{w} {u}'] = {'error': str(e)[:150]}
    b.close()
json.dump(out, open('verify-1213/keep/diag.json', 'w'), indent=1, ensure_ascii=False)
