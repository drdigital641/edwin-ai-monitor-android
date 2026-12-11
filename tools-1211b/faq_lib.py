"""FAQPage helpers (11 Dec 2026). Rule: FAQPage = visible Q&A only; each answer is the text UNDER its own question."""
import json, re, html as H
TAG = re.compile(r'<[^>]+>')
def text(s): return re.sub(r'\s+', ' ', H.unescape(TAG.sub(' ', s))).strip()
def norm(s): return re.sub(r'[^a-z0-9一-鿿]+', ' ', text(s).lower()).strip()

def visible_qa(page):
    """Question headings (h2/h3/summary/button/dt/.faq-q ending in ?) with the text that follows each, up to the next heading."""
    body = page.split('<body', 1)[-1]
    body = re.sub(r'<(script|style)\b.*?</\1>', ' ', body, flags=re.S | re.I)
    m = re.search(r'<(article|main)\b.*</\1>', body, re.S | re.I)
    if m: body = m.group(0)
    body = re.sub(r'<(footer|nav|aside)\b.*?</\1>', ' ', body, flags=re.S | re.I)
    heads = list(re.finditer(r'<(h2|h3|summary|dt|button)\b[^>]*>(.*?)</\1>', body, re.S | re.I))
    out = []
    for i, m in enumerate(heads):
        q = text(m.group(2))
        if not q.endswith('?') and not q.endswith('？'): continue
        if re.match(r'(?i)^((got|have|any) (a |more )?questions?|need help|ready to|need (a|an|your|help)\b|perlukan|ada soalan|mahu|需要|准备|有问题)', q): continue
        end = heads[i + 1].start() if i + 1 < len(heads) else len(body)
        seg = body[m.end():end]
        paras = [text(p) for p in re.findall(r'<(?:p|li|dd)\b[^>]*>(.*?)</(?:p|li|dd)>', seg, re.S | re.I)]
        paras = [p for p in paras if p]
        if not paras:
            t = text(seg)
            paras = [t] if t else []
        if not paras: continue
        ans = paras[0]
        if ans.endswith(':') and len(paras) > 1: ans = ans + ' ' + '; '.join(paras[1:6])
        out.append((q, ans[:1200]))
    if len(out) < 2:  # explicit FAQ markup: .faq-q question (with or without '?') followed by its .faq-a answer
        fq = list(re.finditer(r'<(\w+)[^>]*class="[^"]*faq-q[^"]*"[^>]*>(.*?)</\1>', body, re.S | re.I))
        alt = []
        for i, m in enumerate(fq):
            end = fq[i + 1].start() if i + 1 < len(fq) else len(body)
            seg = body[m.end():end]
            am = re.search(r'<(\w+)[^>]*class="[^"]*faq-a[^"]*"[^>]*>(.*?)</\1>', seg, re.S | re.I) or re.search(r'<(p|dd|div)\b[^>]*>(.*?)</\1>', seg, re.S | re.I)
            q = text(m.group(2)); a = text(am.group(2)) if am else ''
            if q and a: alt.append((q if q.endswith('?') else q + '?', a[:1200]))
        if len(alt) >= 2: out = alt
    return out

def ld_blocks(page):
    return list(re.finditer(r'(<script[^>]*type="application/ld\+json"[^>]*>)(.*?)(</script>)', page, re.S | re.I))

def faq_nodes(obj):
    if isinstance(obj, dict):
        if obj.get('@type') == 'FAQPage': yield obj
        for v in obj.values(): yield from faq_nodes(v)
    elif isinstance(obj, list):
        for v in obj: yield from faq_nodes(v)

def check(page):
    """Return list of problems: FAQ question not visible, answer not under its question, count mismatch."""
    vis = visible_qa(page); vq = {norm(q): a for q, a in vis}
    probs = []
    alltext = norm(page.split('<body', 1)[-1])
    for m in ld_blocks(page):
        try: data = json.loads(m.group(2))
        except Exception: continue
        for f in faq_nodes(data):
            ents = f.get('mainEntity') or []
            if isinstance(ents, dict): ents = [ents]
            for e in ents:
                q = norm(e.get('name', '')); a = norm((e.get('acceptedAnswer') or {}).get('text', ''))
                if q not in vq and q.rstrip(' ?') not in alltext: probs.append(('question_not_visible', e.get('name', '')[:80])); continue
                under = norm(vq.get(q, ''))
                if q in vq and a[:60] and a[:60] not in under and under[:60] not in a:
                    probs.append(('answer_not_under_question', e.get('name', '')[:80]))
                elif q not in vq and a[:60] not in alltext:
                    probs.append(('answer_not_visible', e.get('name', '')[:80]))
    return probs

def rebuild(page):
    """Rebuild every FAQPage node from the visible Q&A; drop it when fewer than 2 visible questions. Returns (new_page, changed)."""
    vis = visible_qa(page)
    changed = False
    for m in reversed(ld_blocks(page)):
        raw = m.group(2)
        try: data = json.loads(raw)
        except Exception: continue
        if not list(faq_nodes(data)): continue
        new_main = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in vis]
        def fix(o):
            if isinstance(o, dict):
                if o.get('@type') == 'FAQPage':
                    if len(vis) < 2: return None
                    o = dict(o); o['mainEntity'] = new_main; return o
                return {k: v for k, v in ((k, fix(v)) for k, v in o.items()) if v is not None}
            if isinstance(o, list): return [x for x in (fix(v) for v in o) if x is not None]
            return o
        nd = fix(data)
        if isinstance(nd, dict) and nd.get('@graph') == []: nd = None
        if nd is None or nd == {} : new_block = ''
        else: new_block = m.group(1) + json.dumps(nd, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + m.group(3)
        page = page[:m.start()] + new_block + page[m.end():]; changed = True
    return page, changed
