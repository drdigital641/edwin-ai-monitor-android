"""Regenerate step (4 Dec 2026): after every card publish, hold or remove (including the nightly sweep), republish every
generated page that shows a workshop list or count, so the counts can never drift again.

Why a separate step: since 24 Nov the Bridge refuses to REPLACE a live file without a fresh read (read_live_file of that
exact sha within 60 min). Nightly runs could only create card pages, so hubs, A-Z and cards*.json froze on 23 Nov.

  python3 src/regen.py stage <job>      copies the regenerate scope from site-live/ into _sync/<job>/part-N/ (<=140 files each)
  python3 src/regen.py check <dry.json> reads the sync_from_github dry-run results (one JSON list of results per part, merged),
                                        lists the files to fresh-read (status updated), and refuses any file whose live sha is
                                        not the sha this step last published (data/published_shas.json): a live edit since then
                                        must be brought into the build first (never overwrite a Website Manager edit)
  python3 src/regen.py record <sync.json> saves the new live shas after the real sync

Card files are content-hashed (assets/cards-<hash>-N.json), so they are always creates. Never in scope: card pages
(workshops/<slug>/, published by the nightly flow), guides/** (Grok), list-your-workshop (WM redesign, shows no counts),
sitemap.xml / llms.txt (Bridge autoSitemap keeps them; llms.txt goes through llms_merge.py), robots.txt, ask.js and the
other live-owned assets (home_extras.LIVE_OWNED, assets/hours.json)."""
import json
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..'))
LIVE = os.path.join(ROOT, 'site-live')
SHAS = os.path.join(ROOT, 'data', 'published_shas.json')
TOP = ('index.html', 'workshops/index.html', 'about/index.html', 'contact/index.html', 'for-ai-agents/index.html', 'for-workshops/index.html',
       'assets/claim-listings.json', 'assets/search-index.json')
DIRS = ('areas', 'services', 'regions', 'brands')
PART = 35   # the guard checks each replaced file against read receipts; ~35 per sync stays under the Bridge rate limit (210 calls/min)


def scope():
    out = [p for p in TOP if os.path.exists(os.path.join(LIVE, p))]
    for d in DIRS:
        for r, _ds, fs in os.walk(os.path.join(LIVE, d)):
            out += sorted(os.path.relpath(os.path.join(r, f), LIVE) for f in fs if f == 'index.html')
    out += sorted('assets/' + f for f in os.listdir(os.path.join(LIVE, 'assets')) if f.startswith('cards-') and f.endswith('.json'))
    return out


def changed_cards():
    """Card pages whose build differs from the last commit (e.g. after a Google cache refresh). Live must still equal the committed
    build before they are replaced (compare the dry-run live sha with `git show HEAD:<path> | sha256sum`)."""
    import subprocess
    out = subprocess.run(['git', 'diff', '--name-only', 'HEAD', '--', LIVE + '/workshops/'], capture_output=True, text=True, cwd=ROOT).stdout.split()
    return [p.split('site-live/', 1)[1] for p in out if p.count('/') and p.endswith('/index.html') and p.split('site-live/', 1)[1].count('/') == 2]


def no_literal_n(files, root):
    """24 Dec 2026 (SgGarage brief): a literal {n} must never reach a live title, description, og:image:alt or other meta.
    build.py fills {n} from page_seo.json; this guard also catches a {n} brought in by a hand merge of a live copy."""
    bad = []
    for p in files:
        fp = os.path.join(root, p)
        if p.endswith(('.html', '.json', '.txt')) and '{n}' in open(fp, encoding='utf-8', errors='replace').read():
            bad.append(p)
    if bad:
        sys.exit('REFUSED: literal {n} in ' + ', '.join(bad[:20]) + ' (fill it with the real count before staging)')


def stage(job, cards=False):
    base = os.path.join(ROOT, '_sync', job)
    shutil.rmtree(base, ignore_errors=True)
    files = scope() + (changed_cards() if cards else [])
    no_literal_n(files, LIVE)
    for i, p in enumerate(files):
        dst = os.path.join(base, 'part-%d' % (i // PART + 1), p)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy(os.path.join(LIVE, p), dst)
    print('staged %d files in %d part(s) under _sync/%s/' % (len(files), (len(files) - 1) // PART + 1, job))


def _results(path):
    """Accepts a saved dry run or sync result ({body: {would_change | results}}) or a plain list; paths lose the site prefix."""
    d = json.load(open(path))
    if isinstance(d, dict):
        d = d.get('body', d)
        d = d.get('would_change') or d.get('results') or []
    for r in d:
        r['path'] = r['path'].replace('preview/sgcarworkshop/', '', 1)
        if r.get('live') == 'update':
            r['status'] = 'update'
    return d


def check(path):
    known = json.load(open(SHAS)) if os.path.exists(SHAS) else {}
    read, edited = [], []
    for r in _results(path):
        if r.get('status') not in ('updated', 'would_update', 'update'):
            continue
        p, live = r['path'], r.get('live_sha256')
        if p in known and known[p] != live:
            edited.append(p)
        read.append(p)
    print(json.dumps({'fresh_read': read, 'edited_on_live_since_last_publish': edited}, indent=1))
    if edited:
        sys.exit('REFUSED: bring these live edits into the build first: ' + ', '.join(edited))


def record(path):
    known = json.load(open(SHAS)) if os.path.exists(SHAS) else {}
    for r in _results(path):
        if r.get('sha256') and r.get('status') in ('created', 'updated', 'unchanged'):
            known[r['path']] = r['sha256']
    json.dump(known, open(SHAS, 'w'), indent=0, sort_keys=True)
    print('recorded %d shas' % len(known))


def guard(folder):
    """python3 src/regen.py guard <folder>: run the {n} check on any staged or merged folder before a sync."""
    files = [os.path.relpath(os.path.join(r, f), folder) for r, _d, fs in os.walk(folder) for f in fs]
    no_literal_n(files, folder)
    print('no literal {n} in %d files' % len(files))


if __name__ == '__main__':
    {'guard': lambda: guard(sys.argv[2]), 'stage': lambda: stage(sys.argv[2], '--with-changed-cards' in sys.argv), 'check': lambda: check(sys.argv[2]), 'record': lambda: record(sys.argv[2])}[sys.argv[1]]()
