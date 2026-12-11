"""Daily IndexNow sender (Edwin 11 Dec 2026, "Fix all root cause").
ROOT CAUSE it replaces: the Bluehost Bridge sent IndexNow from Base44's cloud functions, whose shared egress IP is
rate-limited by api.indexnow.org (296/300 sends = 429 since 4 Dec). The same POST from GitHub Actions returns 200.
RULES (MASTER-RULES "IndexNow"): ONE batched POST per host per day (urlList up to 10,000), hosts spaced GAP seconds apart,
no retry inside a run (a 429 waits for the next day), live sitemap.xml lastmod is the source of changed URLs.
GUARDRAIL: exits 1 (GitHub marks the run failed and e-mails the repo owner) when more than 20% of sends fail or a host has
had no 200/202 for 3 days in a row; out/status.json is read by the weekly checker.
Usage: python send.py [--since YYYY-MM-DD] [--days N] [--dry] [host ...]"""
import json, os, re, sys, time, datetime, urllib.request, urllib.error
HERE = os.path.dirname(os.path.abspath(__file__))
UA_GET = 'Mozilla/5.0 (compatible; PageOneIndexNow/1.0; +https://pageonesingapore.com)'
UA_POST = 'PageOneIndexNow/1.0 (+https://pageonesingapore.com)'
ENDPOINT = 'https://api.indexnow.org/indexnow'
GAP = 20
SKIP = {'nygroup.com.sg', 'snapsg.com', 'autotexautoparts.com.sg', 'pageone.sg'}  # dormant / mirror domains

def get(u, t=25):
    r = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': UA_GET}), timeout=t)
    return r.read().decode('utf-8', 'replace')

def locs(x):
    return re.findall(r'<loc>\s*([^<\s]+)\s*</loc>(?:\s*<lastmod>\s*([^<\s]+)\s*</lastmod>)?', x)

DD = 'dd3367dc2b806a38b2ddffdbd6605225'  # AutoSEO standard key (most .my preview-folder sites)
def find_key(host, keys, hint):
    first = [k for k in (hint, DD) if k]
    for i, k in enumerate(first + [k for k in keys if k not in first]):
        try:
            if get(f'https://{host}/{k}.txt', 6).strip() == k: return k
        except Exception: pass
        if i >= 1 and i % 10 == 0 and not first: pass
    return None

def main():
    a = sys.argv[1:]
    sgt = datetime.datetime.utcnow() + datetime.timedelta(hours=8)
    days = 2; since = None; dry = '--dry' in a
    if dry: a.remove('--dry')
    if '--days' in a: i = a.index('--days'); days = int(a[i + 1]); del a[i:i + 2]
    if '--since' in a: i = a.index('--since'); since = a[i + 1]; del a[i:i + 2]
    since = since or (sgt - datetime.timedelta(days=days)).strftime('%Y-%m-%d')
    sites = json.load(open(os.path.join(HERE, '..', 'audit-2026-12-11', 'sites.json')))['live']
    hosts = [h for h in (a or sites) if h not in SKIP]
    keys = re.findall(r'\b[0-9a-f]{32}\b', open(os.path.join(HERE, 'keys.txt')).read())
    os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
    stp = os.path.join(HERE, 'out', 'status.json')
    status = json.load(open(stp)) if os.path.exists(stp) else {}
    hints = json.load(open(os.path.join(HERE, 'hosts.json')))
    today = sgt.strftime('%Y-%m-%d'); run = []
    for n, host in enumerate(hosts):
        st = status.setdefault(host, {})
        rec = {'host': host}
        try:
            home = f'https://{host}/'
            sm = get(home + 'sitemap.xml')
            es = locs(sm)
            if '<sitemapindex' in sm:
                es = [e for c, _ in es for e in locs(get(c))]
            bare = host.replace('www.', '')
            urls = [u for u, lm in es if lm and lm[:10] >= since and bare in u]
            urls = list(dict.fromkeys([home, home + 'sitemap.xml'] + urls))[:10000]
            key = find_key(host, keys, st.get('key') or hints.get(host) or hints.get(host.replace('www.', '')))
            if not key: rec.update(result='no_key'); run.append(rec); st['last_result'] = 'no_key'; continue
            st['key'] = key; rec['urls'] = len(urls)
            if dry: rec['result'] = 'dry'; run.append(rec); continue
            if n: time.sleep(GAP)
            body = json.dumps({'host': host, 'key': key, 'keyLocation': f'https://{host}/{key}.txt', 'urlList': urls}).encode()
            try:
                code = urllib.request.urlopen(urllib.request.Request(ENDPOINT, data=body, headers={'Content-Type': 'application/json; charset=utf-8', 'User-Agent': UA_POST}), timeout=30).status
            except urllib.error.HTTPError as e: code = e.code
            rec['http'] = code; rec['result'] = 'ok' if code in (200, 202) else 'fail'
        except Exception as e:
            rec['result'] = 'error'; rec['error'] = str(e)[:120]
        st['last_result'] = rec['result']; st['last_run'] = today
        if rec['result'] == 'ok': st['last_ok'] = today; st['fail_days'] = 0
        elif rec['result'] in ('fail', 'error'): st['fail_days'] = st.get('fail_days', 0) + 1
        run.append(rec); print(json.dumps(rec), flush=True)
        json.dump(status, open(stp, 'w'), indent=1, sort_keys=True)
    json.dump(status, open(stp, 'w'), indent=1, sort_keys=True)
    json.dump({'date': today, 'since': since, 'hosts': run}, open(os.path.join(HERE, 'out', f'run-{today}.json'), 'w'), indent=1)
    sent = [r for r in run if r.get('result') in ('ok', 'fail')]
    bad = [r for r in sent if r['result'] == 'fail']
    stuck = [h for h, s in status.items() if s.get('fail_days', 0) >= 3]
    nokey = [r['host'] for r in run if r.get('result') == 'no_key']
    print(f'SUMMARY sent={len(sent)} fail={len(bad)} errors={sum(r.get("result")=="error" for r in run)} no_key={nokey} stuck3d={stuck}')
    if not dry and ((sent and len(bad) / len(sent) > 0.2) or stuck or nokey):
        print('GUARDRAIL: IndexNow failing (over 20% of sends, a host 3 days without 200/202, or a missing key)'); sys.exit(1)

if __name__ == '__main__': main()
