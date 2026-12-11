"""Set each FAQPage answer to the visible answer under the same question (text-level, keeps formatting)."""
import sys, re, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from faq_lib import check, visible_qa
def walk(o):
    if isinstance(o, dict):
        yield o
        for v in o.values(): yield from walk(v)
    elif isinstance(o, list):
        for v in o: yield from walk(v)
def enc(s, ascii_): return json.dumps(s, ensure_ascii=ascii_)[1:-1]
def fix(h):
    bad = {q for k, q in check(h) if k == 'answer_not_under_question'}
    if not bad: return h, []
    vis = dict(visible_qa(h)); done = []
    for b in re.finditer(r'(<script[^>]+application/ld\+json[^>]*>)(.*?)(</script>)', h, re.S):
        try: d = json.loads(b.group(2))
        except Exception: continue
        for n in walk(d):
            if n.get('@type') == 'Question' and n.get('name') in bad and n['name'] in vis:
                old = (n.get('acceptedAnswer') or {}).get('text'); new = vis[n['name']].strip()
                new = re.sub(r'\s+([。，、；：？！）])', r'\1', re.sub(r'([（])\s+', r'\1', new))
                if not old or old == new: continue
                import difflib
                if difflib.SequenceMatcher(None, old, new).ratio() < 0.55 or len(new) < 0.6 * len(old) or re.match(r'(?i)(updated|last updated|更新|dikemas kini)', new): continue
                for a in (False, True):
                    o = enc(old, a)
                    if h.count(o) >= 1:
                        h = h.replace('"' + o + '"', '"' + enc(new, a) + '"', 1); done.append(n['name']); break
    return h, done
if __name__ == '__main__':
    R = sys.argv[1]; OUT = sys.argv[2]; res = []
    for host in sorted(os.listdir(R)):
        man = json.load(open(f'{R}/{host}/_manifest.json'))
        for rel, m in man['files'].items():
            if not rel.endswith('.html'): continue
            h = open(f'{R}/{host}/{rel}', encoding='utf-8').read()
            h2, done = fix(h)
            if done:
                left = [q for k, q in check(h2) if k == 'answer_not_under_question']
                p = f'{OUT}/{host}/{rel}'; os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w', encoding='utf-8').write(h2)
                res.append({'host': host, 'rel': rel, 'sha256': m['sha256'], 'fixed': done, 'left': left})
    json.dump(res, open(f'{OUT}/_faq.json', 'w'), indent=1, ensure_ascii=False)
    for r in res: print(r['host'], r['rel'], len(r['fixed']), 'left', r['left'][:2])
