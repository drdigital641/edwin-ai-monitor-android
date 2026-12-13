import json, re, os, sys
from playwright.sync_api import sync_playwright
os.makedirs('verify-sga/out/shots', exist_ok=True)
urls = [u.strip() for u in open('verify-sga/urls.txt') if u.strip()]
JS = """() => {
  const norm = s => (s||'').replace(/\\s+/g,' ').trim().toLowerCase();
  const out = {};
  out.overflow = document.documentElement.scrollWidth > window.innerWidth + 2;
  out.scrollWidth = document.documentElement.scrollWidth; out.innerWidth = window.innerWidth;
  out.jsonld_bad = []; out.faq_missing = []; out.faq_total = 0; out.jsonld_n = 0;
  const vis = norm(document.body.innerText);
  const walk = (o, f) => { if (Array.isArray(o)) o.forEach(x => walk(x, f)); else if (o && typeof o === 'object') { f(o); Object.values(o).forEach(x => walk(x, f)); } };
  document.querySelectorAll('script[type="application/ld+json"]').forEach((s, i) => {
    out.jsonld_n++;
    let j; try { j = JSON.parse(s.textContent); } catch (e) { out.jsonld_bad.push(i + ': ' + String(e).slice(0, 80)); return; }
    walk(j, o => { const t = o['@type']; const ts = Array.isArray(t) ? t : [t];
      if (ts.includes('Question') && typeof o.name === 'string') { out.faq_total++;
        const n = norm(o.name.replace(/<[^>]+>/g, ' ')); if (!vis.includes(n)) out.faq_missing.push(o.name.slice(0, 100)); } });
  });
  out.broken_imgs = Array.from(document.images).filter(i => i.complete && i.naturalWidth === 0 && i.currentSrc).map(i => i.currentSrc.slice(0, 160));
  const root = document.querySelector('main') || document.body;
  const c = root.cloneNode(true);
  c.querySelectorAll('header,nav,footer,script,style,noscript').forEach(e => e.remove());
  out.words = (c.innerText || c.textContent || '').split(/\\s+/).filter(Boolean).length;
  out.title = document.title; const mr=document.querySelector('meta[name=robots]'); out.robots = mr?mr.content:''; out.canonical=(document.querySelector('link[rel=canonical]')||{}).href||'';
  return out;
}"""
res = []
with sync_playwright() as p:
    b = p.chromium.launch()
    for w, h in [(390, 844), (1280, 800)]:
        ctx = b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=1,
                            user_agent='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/124 Safari/537.36')
        pg = ctx.new_page()
        for i, u in enumerate(urls):
            r = {'url': u, 'width': w}
            try:
                resp = pg.goto(u, wait_until='load', timeout=45000)
                r['status'] = resp.status if resp else None
                r['xrobots'] = (resp.headers.get('x-robots-tag','') if resp else '')
                try: pg.wait_for_load_state('networkidle', timeout=10000)
                except Exception: pass
                pg.evaluate("window.scrollTo(0,document.body.scrollHeight)"); pg.wait_for_timeout(500)
                pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(500)
                r.update(pg.evaluate(JS))
                shot = f'verify-sga/out/shots/{w}-{i:03d}.png'
                pg.screenshot(path=shot.replace('.png','-full.png'), full_page=True)
                pg.screenshot(path=shot); r['shot'] = shot
            except Exception as e:
                r['error'] = str(e)[:200]
            r['fails'] = [k for k, bad in [
                ('status', r.get('status') != 200), ('overflow', r.get('overflow')),
                ('jsonld', bool(r.get('jsonld_bad'))), ('faq', bool(r.get('faq_missing'))),
                ('images', bool(r.get('broken_imgs'))), ('error', 'error' in r), ('noindex', 'noindex' in (r.get('robots','')+r.get('xrobots','')).lower())] if bad]
            res.append(r); print(w, i, u, r['fails'], r.get('words'), flush=True)
        ctx.close()
    b.close()
json.dump(res, open('verify-sga/out/results.json', 'w'), indent=1)
L = [f'# verify-sga: {len(urls)} URLs x 2 widths = {len(res)} checks', '']
for k in ['status', 'overflow', 'jsonld', 'faq', 'images', 'error', 'noindex']:
    L.append(f'- {k}: {sum(1 for r in res if k in r["fails"])} fail')
L += ['', '| url | w | fails | detail | words |', '|---|---|---|---|---|']
for r in res:
    if r['fails']:
        d = '; '.join(filter(None, [f'status {r.get("status")}' if 'status' in r['fails'] else '',
            f'scrollW {r.get("scrollWidth")}' if 'overflow' in r['fails'] else '',
            str(r.get('jsonld_bad')) if 'jsonld' in r['fails'] else '',
            str(r.get('faq_missing'))[:150] if 'faq' in r['fails'] else '',
            str(r.get('broken_imgs'))[:150] if 'images' in r['fails'] else r.get('error','')]))
        L.append(f'| {r["url"]} | {r["width"]} | {",".join(r["fails"])} | {d} | {r.get("words")} |')
open('verify-sga/out/summary.md', 'w').write('\n'.join(L) + '\n')

L2=['| url | w | status | words | title | canonical |','|---|---|---|---|---|---|']
for r in res: L2.append(f"| {r['url']} | {r['width']} | {r.get('status')} | {r.get('words')} | {r.get('title')} | {r.get('canonical')} |")
open('verify-sga/out/all.md','w').write('\n'.join(L2)+'\n')
