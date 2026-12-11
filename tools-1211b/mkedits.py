import json, difflib, os
man = json.load(open('home-1211b/out/_manifest.json'))
rep = json.load(open('fix-1211b/_entity.json'))
MAP = {l.split('\t')[0]: l.rstrip('\n').split('\t')[1:] for l in open('/mnt/project-files/audit-2026-12-04/bridge-map.tsv') if '\t' in l}
MAP.update({'gprocarservice.my': ['autoseo', 'preview/gprocarservice'], 'maysincarauto.my': ['autoseo', 'preview/maysincarauto'], 'gearboxmaster.my': ['autoseo', 'preview/gearboxmaster'], 'mbddiagnosis.my': ['autoseo', 'preview/mbddiagnosis'], 'quickautorepair.my': ['autoseo', 'preview/quickautorepair'], 'digitallockspecialist.my': ['autoseo', 'preview/hrdigital']})
jobs = []
for u, sha, ch in rep:
    m = man[u]; a = open('home-1211b/out/' + m['file'], encoding='utf-8').read(); b = open('fix-1211b/' + m['file'], encoding='utf-8').read()
    al = a.splitlines(True); bl = b.splitlines(True)
    sm = difflib.SequenceMatcher(None, al, bl, autojunk=False)
    edits = []; off = [0]
    for x in al: off.append(off[-1] + len(x))
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal': continue
        A = ''.join(al[i1:i2]); B = ''.join(bl[j1:j2]); p = 0
        while p < min(len(A), len(B)) and A[p] == B[p]: p += 1
        q = 0
        while q < min(len(A), len(B)) - p and A[-1 - q] == B[-1 - q]: q += 1
        ai1 = off[i1] + p; ai2 = off[i1] + len(A) - q; nb = B[p:len(B) - q]
        c = 30
        while True:
            st, e = max(0, ai1 - c), min(len(a), ai2 + c)
            if a.count(a[st:e]) == 1: break
            c += 30
        edits.append({'old_text': a[st:e], 'new_text': a[st:ai1] + nb + a[ai2:e], '_s': st, '_e': e})
    for k in range(1, len(edits)):
        if edits[k]['_s'] < edits[k - 1]['_e']: edits[k]['overlap'] = True
    chk = a
    for e in edits: chk = chk.replace(e['old_text'], e['new_text'], 1)
    assert chk == b, u
    host = u.split('/')[2].replace('www.', ''); site, base = (MAP.get(host) + [''])[:2] if host in MAP else ('?', '?')
    rel = u.split(host, 1)[1].lstrip('/') + 'index.html'
    path = (base + '/' if base else '') + rel
    jobs.append({'url': u, 'site': site, 'path': path, 'sha256': sha, 'note': '; '.join(ch)[:180], 'edits': [{'old_text': e['old_text'], 'new_text': e['new_text']} for e in edits], 'overlap': any(e.get('overlap') for e in edits)})
json.dump(jobs, open('fix-1211b/jobs.json', 'w'), indent=1, ensure_ascii=False)
for j in jobs: print(j['site'], j['path'], len(j['edits']), sum(len(e['old_text']) + len(e['new_text']) for e in j['edits']), 'OVERLAP' if j['overlap'] else '')
