"""Part 3 root-cause fixes (11 Dec 2026), GET-only. For each host: read live sitemap pages, apply the fix, save ONLY changed files
+ manifest {path: live sha256}. Fixes: (1) sggarage duplicate #wa-bubble, (2) VideoObject bare uploadDate -> ISO +08:00,
(3) FAQPage whose questions are not visible -> render the visible Q&A block from the page's own JSON-LD (same language)."""
import hashlib, json, os, re, sys, time, html as H, urllib.request
from urllib.parse import urlparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from faq_lib import check, ld_blocks, faq_nodes, visible_qa, rebuild
import shutil
D = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(D, 'out')
UA = 'Mozilla/5.0 (compatible; PageOneSiteCheck/1.0)'
def get(u):
    for i in range(3):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': UA, 'Cache-Control': 'no-cache'}), timeout=30).read()
        except Exception as e: err = e; time.sleep(2)
    raise err
JOBS = json.load(open(os.path.join(D, 'jobs.json')))
FAQ_HEAD = {'ms': 'Soalan lazim', 'zh': '常见问题', 'en': 'Frequently asked questions'}
def lang_of(path, page):
    if path.startswith('/ms/'): return 'ms'
    if path.startswith('/zh/'): return 'zh'
    m = re.search(r'<html[^>]*lang="(ms|zh)', page)
    return m.group(1) if m else 'en'
def faq_block(page, path):
    qa = []
    for m in ld_blocks(page):
        try: data = json.loads(m.group(2))
        except Exception: continue
        for f in faq_nodes(data):
            ents = f.get('mainEntity') or []
            if isinstance(ents, dict): ents = [ents]
            for e in ents:
                q = (e.get('name') or '').strip(); a = ((e.get('acceptedAnswer') or {}).get('text') or '').strip()
                if q and a: qa.append((q, a))
    if not qa: return None
    lg = lang_of(path, page)
    items = ''.join(f'<h3>{H.escape(q)}</h3>\n<p>{H.escape(re.sub(r"<[^>]+>", "", a))}</p>\n' for q, a in qa)
    return f'<section class="faq faq-visible" id="faq" aria-label="{FAQ_HEAD[lg]}">\n<h2>{FAQ_HEAD[lg]}</h2>\n{items}</section>\n'
def insert(page, block):
    # put it at the end of the main content: before </article> if there is one inside main, else before </main>, else before <footer
    for pat in [r'</article>', r'</main>', r'<footer\b']:
        idx = [m.start() for m in re.finditer(pat, page, re.I)]
        if idx:
            i = idx[-1] if pat != r'<footer\b' else idx[0]
            return page[:i] + block + page[i:]
    return None
UPL = re.compile(r'("uploadDate"\s*:\s*")(\d{4}-\d{2}-\d{2})(")')
def run(job):
    host = job['host']; fixes = set(job['fixes']); only = job.get('only')
    sm = get(f'https://{host}/sitemap.xml').decode('utf-8', 'replace')
    urls = sorted(set(re.findall(r'<loc>\s*([^<\s]+)', sm)))
    if only: urls = [u for u in urls if re.search(only, urlparse(u).path)]
    shutil.rmtree(os.path.join(OUT, host), ignore_errors=True)
    man = {}; rep = []
    for u in urls:
        p = urlparse(u).path
        if urlparse(u).netloc.replace('www.', '') != host.replace('www.', ''): continue
        try: b = get(f'https://{host}{p}')
        except Exception as e: rep.append({'path': p, 'error': str(e)[:80]}); continue
        try: page = b.decode('utf-8')
        except Exception: continue
        new = page; did = []
        if 'bubble' in fixes and 'class="wa-bubble"' in new and 'id="wa-bubble"' in new:
            new = re.sub(r'\n?<a [^>]*id="wa-bubble"[^>]*>.*?</a>', '', new, count=1, flags=re.S); did.append('bubble')
        if 'upload' in fixes and UPL.search(new):
            new = UPL.sub(lambda m: m.group(1) + m.group(2) + 'T09:00:00+08:00' + m.group(3), new); did.append('uploadDate')
        if 'faq' in fixes:
            probs = check(new)
            if any(x[0] in ('question_not_visible', 'answer_not_visible') for x in probs):
                vis = visible_qa(new); lg = lang_of(p, new)
                if len(vis) >= 2:
                    n2, _ = rebuild(new); new = n2; did.append(f'faq-schema-from-visible{len(vis)}')
                else:
                    blk = faq_block(new, p)
                    same_lang = blk and (lg == 'en' or (lg == 'zh' and re.search(r'[\u4e00-\u9fff]', blk)) or
                                         (lg == 'ms' and re.search(r'(?i)\b(anda|saya|adakah|bagaimana|berapa|boleh|kereta|apa)\b', blk)))
                    n2 = insert(new, blk) if same_lang else None
                    if n2 and not [x for x in check(n2) if x[0] == 'question_not_visible']: new = n2; did.append('faq-visible-added')
                    else:
                        n2, _ = rebuild(new); new = n2; did.append('faq-schema-dropped')
                left = [x for x in check(new) if x[0] in ('question_not_visible', 'answer_not_visible')]
                if left: rep.append({'path': p, 'faq_left': left[:3]})
        if 'hreflang' in fixes and re.match(r'^/articles/[^/]+/$', p) and 'hreflang="ms"' not in new:
            try: twin = get(f'https://{host}/ms{p}').decode('utf-8', 'replace'); get(f'https://{host}/zh{p}'); ok = True
            except Exception: ok = False
            if ok:
                links = re.findall(r'<link[^>]*rel="alternate"[^>]*hreflang="[^"]+"[^>]*>', twin)
                codes = ' '.join(links)
                if all(f'/{lg}{p}' in codes for lg in ('ms', 'zh')) and f'{p}"' in codes:
                    new = re.sub(r'<link[^>]*rel="alternate"[^>]*hreflang="[^"]+"[^>]*>\s*', '', new)
                    m = re.search(r'<link rel="canonical"[^>]*>\n?', new)
                    if m: new = new[:m.end()] + '\n'.join(links) + '\n' + new[m.end():]; did.append('hreflang')
                else: rep.append({'path': p, 'hreflang_twin_block_incomplete': codes[:200]})
        if new != page:
            rel = p.lstrip('/')
            if rel == '' or rel.endswith('/'): rel += 'index.html'
            fp = os.path.join(OUT, host, 'files', rel); os.makedirs(os.path.dirname(fp), exist_ok=True)
            open(fp, 'w', encoding='utf-8').write(new)
            man[rel] = hashlib.sha256(b).hexdigest(); rep.append({'path': p, 'did': did, 'bytes': len(b)})
        time.sleep(0.2)
    os.makedirs(os.path.join(OUT, host), exist_ok=True)
    json.dump(man, open(os.path.join(OUT, host, 'manifest.json'), 'w'), indent=1)
    json.dump({'urls': len(urls), 'changed': len(man), 'report': rep}, open(os.path.join(OUT, host, 'report.json'), 'w'), indent=1, ensure_ascii=False)
    print(host, 'urls', len(urls), 'changed', len(man))
for j in JOBS:
    try: run(j)
    except Exception as e: print('FAIL', j['host'], e)
