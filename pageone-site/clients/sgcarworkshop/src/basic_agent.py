#!/usr/bin/env python3
"""Basic-listing agent v3 (Google Places API New + the workshop's OWN pages).  Static site, no messaging feature (PDPA s48B).

RULES (Edwin, 2 Nov 2026)
  * The only Google value stored is place_id (+ a pass/fail screen result and date). Never rating, reviews, photos, phone, hours, status, name, address, types, website, maps URL, cid.
  * Mobile-only: a workshop is listed only if it has an SG mobile (+65 8/9 + 7 digits).
  * Option B (Edwin 2 Nov 2026): the SG mobile on the Google Business Profile qualifies and is stored once (source google_profile + checked_at); landline-only or no phone = skip. (Older Option A note follows.) Google is ONLY the filter. The stored mobile must come from the workshop's own website / Facebook / WhatsApp Business page and MATCH the Google
    mobile (compared in memory, never saved). Mobile only on Google -> data/pending.json, never live.
  * Private snapshots of the own pages used are kept in snapshots/<slug>/ (gitignored).

COMMANDS  (Google key: ONLY the PLACES_SERVER_KEY environment variable of the project's Default cloud environment (Edwin 5 Nov 2026);
          never copy it into a file, the repo or chat, never print, echo or log it)
  discover  --estates kaki-bukit,ubi          Text Search, field mask places.id ONLY (free). Adds ids to data/queue.json (skips known, removed, pending, existing).
  stage     --place-id ID --slug S --estate E --planning-area "Jurong East" --categories SERV,GEAR --name N --block 48 --street "Toh Guan Road East"
            --unit "#02-140" --building "Enterprise Hub" --postal 608586 --services "a;b;c" --own-url URL [--own-url URL2] [--facebook URL] [--hours "text"]
            Fetches the own page(s), saves the snapshot, checks the name and postal code appear on it, finds the mobile(s) on it, takes the pin later from Google Place Details,
            and writes data/workshops/<slug>.json as status "pending" (google_screen.passed null). NO Google call.
  screen    [--max-places 25]                 For every staged record: ONE Place Details call (nationalPhoneNumber,internationalPhoneNumber,businessStatus,primaryType).
            Pass = OPERATIONAL + car-repair primaryType + SG mobile on Google that equals the stored own-source mobile -> status "active". Otherwise the record
            stays pending with passed false and the reason (no Google data kept) and the place_id goes to data/pending.json.
  resume                                      same as screen: picks up the queue where the daily cap stopped it.
  daily     [--max-places 25] [--max-search 60]  Whole daily run: free IDs-only discovery over every estate x car-repair category, stubs, then the screen (never above 30 Details/day), PROGRESS.md.
  closed    --refresh                         (monthly) re-screen live records; CLOSED_PERMANENTLY -> status "closed" (hidden at next build), flagged in the report.
Daily cap: --max-places (default 25) Details calls per UTC day, tracked in data/usage.json; HTTP 429 stops the run cleanly and the rest stays queued.
After any run: python3 build.py && python3 check.py, commit, sync.
"""
import argparse, datetime as dt, json, os, re, sys, urllib.parse, urllib.request, urllib.error

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ROOT = os.path.abspath(os.path.join(HERE, '..'))
DATA = os.environ.get('SGCW_DATA_DIR') or os.path.join(ROOT, 'data')
SNAP = os.path.join(ROOT, 'snapshots')
API = 'https://places.googleapis.com/v1/'
OK_PRIMARY = {'car_repair', 'car_repair_service', 'auto_repair_shop', 'auto_body_shop', 'auto_electrician', 'mechanic'}
# Google's Places quota day resets daily at 09:00 UTC (17:00 SGT; window_start_time in the 429 error, checked 2 Nov 2026). Key usage by that day, not the UTC date.
TODAY = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=9)).date().isoformat()
MOBILE = re.compile(r'(?<!\d)(?:\+?65[\s-]?)?([89]\d{3}[\s-]?\d{4})(?!\d)')
WAME = re.compile(r'wa\.me/65([89]\d{7})')
UA = {'User-Agent': 'Mozilla/5.0 (compatible; SGCarWorkshopDirectory/3; +https://sgcarworkshop.sg/)'}


def jload(n, default):
    p = os.path.join(DATA, n)
    return json.load(open(p)) if os.path.exists(p) else default


def jsave(n, obj):
    json.dump(obj, open(os.path.join(DATA, n), 'w'), indent=1, ensure_ascii=False)


def usage_today():
    u = jload('usage.json', {})
    return u, u.setdefault(TODAY, {'text_search': 0, 'details': 0})


# ZERO EXTRA SPEND (Edwin, 6 Nov 2026 8:24am SGT): stay inside Google's free monthly caps (about 1000 per billable SKU), target $0 on
# Cloud Billing. Soft ceiling 800 calls per billable SKU per month: Text Search Enterprise (paid searches) and Place Details
# Enterprise + Atmosphere. IDs-only Text Search (Essentials) is free and not counted. Nightly caps: until 10 Dec 2026 fixed (grid sweep
# --max-paid 20, enrich-queue 22 Nov / 25 Dec); from 11 Dec 2026 PACED (below). HARD_CAP 100 Details a day; one Places-heavy sweep per Google day.
# Never raise these caps, never enable paid overage or buy quota without Edwin's own-words OK via Website Manager.
# PACING (Edwin 11 Dec 2026, own words: "I felt the left usage is wasted ... sweep more cards per night while not crossing the limits"):
# the fixed nightly caps (sweep 20, cards 25) are replaced by an even split of what is left this month. Each Google day gets
# (PACE_TARGET - month-to-date before today) // Google days left in the month, so the free calls are spent evenly to month end,
# a quiet night's leftover moves to later nights, and the plan stops 30 under the 800 soft ceiling (gcall still hard-stops at 800).
MONTHLY_SOFT_CAP = 800
PACE_TARGET = 770
PACE_MAX = {'text': 60, 'details': 100}   # per Google day, whatever the pace says
NIGHT_SWEEP_MAX_PAID = 20                 # old fixed cap, kept for reference only
_RUN = {'text': 0, 'details': 0}   # calls made in this process (usage.json is saved at the end of a run)


# One-night raises, only on Edwin's own words, keyed by Google day. 6 Nov 2026: "OK 40 cards tonight" (Text Search up to 36 that day, only as needed).
NIGHT_OVERRIDES = {'2026-11-06': {'cards': 40, 'sweep_paid': 36}}


def google_days_left(day=None):
    """Google days (09:00 UTC windows) from day to the end of its month, day included. The 1am SGT run of 1 Jan is Google day 31 Dec."""
    d = dt.date.fromisoformat(day or TODAY); nxt = (d.replace(day=28) + dt.timedelta(days=4)).replace(day=1)
    return (nxt - d).days


def mtd_before_today(sku):
    """Billable calls this month on Google days before today (data/usage.json), so tonight's own calls never shrink tonight's pace."""
    t = 0
    for k, v in jload('usage.json', {}).items():
        if k.startswith(TODAY[:7]) and k < TODAY:
            t += (v.get('text_search', 0) + v.get('sweep_calls', 0)) if sku == 'text' else v.get('details', 0)
    return t


def paced_allowance(sku):
    """Calls allowed this Google day for sku ('text' or 'details'): even split of PACE_TARGET - MTD over the days left (Edwin 11 Dec 2026)."""
    return max(0, min(PACE_MAX[sku], (PACE_TARGET - mtd_before_today(sku)) // google_days_left()))


def night_card_limit():
    o = NIGHT_OVERRIDES.get(TODAY)
    if o: return o['cards']
    return paced_allowance('details')


def night_sweep_paid():
    o = NIGHT_OVERRIDES.get(TODAY)
    return o['sweep_paid'] if o else paced_allowance('text')


def sweep_squares_left():
    """Grid squares x queries never swept yet (whole-Singapore first pass). 0 = the sweep has covered all Singapore for every query."""
    import grid_sweep as G
    g, _ = G.load(); qs = [G.QUERY] + G.EXTRA_QUERIES
    return sum(1 for c in g.values() if not c.get('split') for q in qs if not G.qstate(c, q).get('swept'))


def month_totals(month=None):
    """Month-to-date billable calls from data/usage.json (keys are Google days, 09:00 UTC windows), plus this run's calls."""
    month = month or TODAY[:7]; u = jload('usage.json', {})
    t = {'text': 0, 'details': 0, 'free_ids': 0}
    for k, v in u.items():
        if k.startswith(month):
            t['text'] += v.get('text_search', 0) + v.get('sweep_calls', 0); t['details'] += v.get('details', 0); t['free_ids'] += v.get('free_id_calls', 0)
    t['text'] += _RUN['text']; t['details'] += _RUN['details']
    return t


def _sku(url, mask, body):
    if url.endswith('places:searchText'):
        return None if set(mask.split(',')) <= {'places.id', 'nextPageToken'} else 'text'
    return 'details'


def gcall(url, key, mask, body=None):
    sku = _sku(url, mask, body)
    if sku:
        mtd = month_totals()[sku]
        if mtd >= MONTHLY_SOFT_CAP:
            sys.exit('STOP (zero-spend rule, Edwin 6 Nov 2026): %s month-to-date is %d, at the %d soft ceiling. All Places calls paused; report to Edwin.' % (
                {'text': 'Text Search Enterprise', 'details': 'Place Details Enterprise + Atmosphere'}[sku], mtd, MONTHLY_SOFT_CAP))
        _RUN[sku] += 1
    req = urllib.request.Request(url, data=json.dumps(body).encode() if body else None, method='POST' if body else 'GET',
                                 headers={'X-Goog-Api-Key': key, 'X-Goog-FieldMask': mask, 'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def known_ids():
    ids = set(jload('queue.json', {})) | {r['place_id'] for r in jload('pending.json', [])}
    ids |= {r['place_id'] if isinstance(r, dict) else r for r in jload('removed.json', [])}
    wd = os.path.join(DATA, 'workshops')
    for f in os.listdir(wd) if os.path.isdir(wd) else []:
        ids.add(json.load(open(os.path.join(wd, f)))['place_id'])
    return ids


def discover(a, key):
    import areas
    q = jload('queue.json', {}); u, ut = usage_today(); skip = known_ids(); new = 0
    for sl in a.estates.split(','):
        est = areas.ESTATES[sl]
        body = {'textQuery': 'car workshop ' + est['name'], 'regionCode': 'SG', 'pageSize': 20,
                'locationBias': {'circle': {'center': {'latitude': est['lat'], 'longitude': est['lon']}, 'radius': 2500.0}}}
        ut['text_search'] += 1
        for p in gcall(API + 'places:searchText', key, 'places.id', body).get('places', []):
            if p['id'] not in skip:
                q[p['id']] = {'estate': sl, 'state': 'discovered', 'date': TODAY}; skip.add(p['id']); new += 1
    jsave('queue.json', q); jsave('usage.json', u)
    print(json.dumps({'new_ids': new, 'text_search_calls_today': ut['text_search']}))


def fetch(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30).read().decode('utf-8', 'replace')


# Pins (Edwin 26 Nov 2026): from the Google Places API only (Place Details "location", geo_source google_places), filled when the
# record is promoted (finish_batch.py apply). OneMap is not called.


def stage(a):
    import areas
    os.makedirs(os.path.join(SNAP, a.slug), exist_ok=True)
    texts, mobiles = [], {}
    for n, u in enumerate(a.own_url):
        if a.snapshot_file:   # page text saved by the operator when this host cannot fetch the site directly
            h = open(a.snapshot_file[min(n, len(a.snapshot_file) - 1)], encoding='utf-8').read()
        else:
            h = fetch(u)
        open(os.path.join(SNAP, a.slug, 'page%d.html' % n), 'w', encoding='utf-8').write(h)
        t = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h)); texts.append(t)
        for m in WAME.findall(h) + [re.sub(r'\D', '', x) for x in MOBILE.findall(h)]:
            mobiles.setdefault('+65' + m[-8:], u)
    if a.mobile:
        mobiles = {}   # explicit --mobile means: only the number(s) named for THIS unit, not every number on a multi-branch page
    for m in a.mobile:   # explicit mobile read from the own page (must still appear in the snapshot text)
        if re.sub(r'\D', '', m)[-8:] not in re.sub(r'\D', ' ', ' '.join(texts)).replace(' ', '') and re.sub(r'\D', '', m)[-8:] not in re.sub(r'\D', '', ' '.join(texts)):
            sys.exit('stage refused: mobile %s is not in the saved page text' % m)
        mobiles.setdefault(m, a.own_url[0])
    blob = ' '.join(texts).lower()
    problems = []
    if a.name.lower() not in blob: problems.append('name not found on the own page')
    if a.postal not in blob.replace(' ', '') and a.postal not in blob: problems.append('postal code not found on the own page')
    if not mobiles: problems.append('no SG mobile on the own page')
    if problems: sys.exit('stage refused: ' + '; '.join(problems))
    lat, lng = a.lat, a.lng   # None until the Places pin is filled on promotion
    est = areas.ESTATES[a.estate]
    ph = [{'e164': k, 'kind': 'mobile', 'whatsapp': True, 'evidence': a.evidence or "Own page lists this mobile (snapshot %s)" % a.slug, 'source_url': u, 'checked_at': TODAY} for k, u in mobiles.items()]
    rec = {'schema_version': 1, 'slug': a.slug, 'place_id': a.place_id, 'place_id_checked_at': TODAY, 'name': a.name, 'name_source_url': a.own_url[0],
           'address': {'block': a.block, 'street': a.street, 'unit': a.unit, 'building': a.building}, 'postal_code': a.postal, 'address_source_url': a.own_url[0],
           'lat': lat, 'lng': lng, 'geo_source': 'google_places' if lat is not None else None, 'planning_area': a.planning_area, 'region': est['region'], 'estate': a.estate,
           'categories': a.categories.split(','), 'services': [s.strip() for s in a.services.split(';') if s.strip()], 'services_source_url': a.own_url[0],
           'phones': ph, 'website_url': a.own_url[0], 'google_screen': {'passed': None, 'reason': 'staged, waiting for the Google screen', 'checked_at': None},
           'status': 'pending', 'tier': 'basic', 'first_seen_at': TODAY, 'last_verified_at': TODAY, 'collector_version': 'agent-v3'}
    if a.facebook: rec['facebook_url'] = a.facebook
    if a.hours: rec['hours'] = {'text': a.hours}; rec['hours_source_url'] = a.own_url[0]
    jsave('workshops/%s.json' % a.slug, rec)
    q = jload('queue.json', {}); q[a.place_id] = {'estate': a.estate, 'state': 'staged', 'slug': a.slug, 'date': TODAY}; jsave('queue.json', q)
    print('staged', a.slug, 'mobiles', list(mobiles))


def screen(a, key):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    global DATA_MOD
    import data as DATA_MOD
    u, ut = usage_today(); wd = os.path.join(DATA, 'workshops'); out = []; start = ut['details']
    pend = jload('pending.json', [])
    for f in sorted(os.listdir(wd)):
        r = json.load(open(os.path.join(wd, f)))
        gs = r['google_screen'] or {}
        need_id = gs.get('passed') is True and not r.get('name')   # passed earlier, identity still missing
        if r['status'] != 'pending' or (gs.get('passed') is not None and not need_id):
            continue
        if r['place_id'] in REMOVED_IDS():
            out.append((r['slug'], 'in removed.json: never live')); continue
        if ut['details'] - start >= a.max_places or ut['details'] >= HARD_CAP:
            out.append((r['slug'], 'daily cap reached, stays queued')); continue
        ut['details'] += 1
        try:
            g = gcall(API + 'places/' + r['place_id'], key, 'nationalPhoneNumber,internationalPhoneNumber,businessStatus,primaryType' + (',displayName,formattedAddress' if not r.get('name') else ''))
        except urllib.error.HTTPError as e:
            if e.code == 429:
                out.append((r['slug'], 'Google quota exhausted (429): stays queued')); ut['details'] -= 1; break
            raise
        gm = re.sub(r'\D', '', g.get('internationalPhoneNumber', ''))
        gm = '+' + gm if gm else ''
        why = None; state = None
        if g.get('businessStatus') != 'OPERATIONAL': why = 'not OPERATIONAL'
        elif g.get('primaryType') not in OK_PRIMARY: why = 'primaryType is not car repair'
        elif not re.match(r'^\+65[89]\d{7}$', gm): why = 'Google profile has no SG mobile (landline only or no phone)'
        # Option B (Edwin, 2 Nov 2026): the SG mobile on the Google Business Profile qualifies; stored ONCE, source google_profile.
        r['google_screen'] = {'passed': why is None, 'reason': why or 'OPERATIONAL, car repair, SG mobile on Google profile', 'checked_at': TODAY}
        r['place_id_checked_at'] = TODAY
        if why is None and not r.get('name') and g.get('displayName'):
            # Edwin 2 Nov 2026: name and address MAY come from the Google profile for workshops that pass the mobile screen (source google_profile + date).
            fa = re.sub(r',?\s*Singapore\s*\d{6}\s*$', '', g.get('formattedAddress', ''))
            pc = re.search(r'(\d{6})\s*$', g.get('formattedAddress', ''))
            r['name'] = g['displayName'].get('text', ''); r['name_source_url'] = 'google_profile'; r['name_checked_at'] = TODAY
            r['address'] = {'block': '', 'street': fa, 'unit': '', 'building': ''}; r['postal_code'] = pc.group(1) if pc else ''
            r['address_source_url'] = 'google_profile'; r['address_checked_at'] = TODAY
            r.setdefault('categories', ['SERV']); r.setdefault('services', ['General servicing and repair']); r.setdefault('services_source_url', 'google_profile')
            r.setdefault('first_seen_at', TODAY); r.setdefault('last_verified_at', TODAY); r.setdefault('collector_version', 'agent-v4')
            auto_place(r)
        if why is None:
            r['phones'] = [p for p in r.get('phones', []) if p['e164'] != gm] + [{'e164': gm, 'kind': 'mobile', 'whatsapp': True, 'source': 'google_profile', 'checked_at': TODAY}]
            r['status'] = 'active'
            need = DATA_MOD.record_problems(r)
            if need:   # passed the screen but the own-source name/address/services are not filled yet: stays hidden
                r['status'] = 'pending'; state = 'passed, hidden, needs: ' + '; '.join(need[:4])
            else:
                state = 'active'
        else:
            pend.append({'place_id': r['place_id'], 'slug': r['slug'], 'reason': why, 'date': TODAY})
        if why is None and r['slug'].startswith('tmp-') and r.get('name'):
            new = unique_slug(r['name']); os.remove(os.path.join(wd, f)); r['slug'] = new; f = new + '.json'
        jsave('workshops/%s' % f, r); out.append((r['slug'], state if why is None else 'pending: ' + why))
    q = jload('queue.json', {})
    for s, _ in out:
        pass
    jsave('pending.json', pend); jsave('usage.json', u)
    print(json.dumps({'results': out, 'details_calls_today': ut['details']}, indent=1))


HARD_CAP = min(int(os.environ.get('SGCW_HARD_CAP', '100')), 100)   # never above 100 (Edwin 6 Nov 2026); Place Details quota per day; Edwin raised 30 to 100 on 3 Nov 2026
PA_BY_ESTATE = {'kaki-bukit': 'Bedok', 'ubi': 'Geylang', 'eunos': 'Geylang', 'bedok-north': 'Bedok', 'woodlands': 'Woodlands', 'kranji': 'Sungei Kadut',
                'yishun': 'Yishun', 'ang-mo-kio': 'Ang Mo Kio', 'serangoon-north': 'Serangoon', 'defu-hougang': 'Hougang', 'sengkang': 'Sengkang',
                'sin-ming-bishan': 'Bishan', 'toa-payoh': 'Toa Payoh', 'macpherson': 'Geylang', 'alexandra-bukit-merah': 'Bukit Merah',
                'toh-guan-jurong-east': 'Jurong East', 'jurong-west': 'Jurong West', 'pandan-loop': 'Clementi', 'bukit-batok': 'Bukit Batok', 'tuas': 'Tuas'}
# URA Master Plan 2019 (checked 2 Nov 2026). Estates that span two planning areas (changi-loyang, sembawang-admiralty, jalan-besar-kallang-bahru) are left for a manual fix.
QUERIES = [('car workshop', 'SERV'), ('car servicing and repair', 'SERV'), ('car aircon repair', 'SERV'), ('car spray painting and bodywork', 'BODY'),
           ('gearbox repair', 'GEAR'), ('car ECU repair', 'ECU'), ('car battery replacement', 'BATT'), ('car detailing', 'DETL'), ('car wrap and PPF', 'WRAP')]
DEFAULT_SERVICES = {'SERV': 'General servicing and repair', 'BODY': 'Spray painting and bodywork', 'GEAR': 'Gearbox repair', 'ECU': 'ECU and module repair',
                    'BATT': 'Car battery replacement', 'DETL': 'Car detailing', 'WRAP': 'Car wrap and PPF', 'PART': 'Car parts'}


def REMOVED_IDS():
    return {r['place_id'] if isinstance(r, dict) else r for r in jload('removed.json', [])}


def unique_slug(name):
    base = re.sub(r'-+', '-', re.sub(r'[^a-z0-9]+', '-', name.lower())).strip('-')[:60] or 'workshop'
    wd = os.path.join(DATA, 'workshops'); s, n = base, 2
    while os.path.exists(os.path.join(wd, s + '.json')):
        s = '%s-%d' % (base, n); n += 1
    return s


def auto_place(r):
    """Fill estate, planning area and region when they are unambiguous; coordinates come from Place Details on promotion."""
    import areas
    est = areas.estate_for(r['address']['street'], r.get('postal_code'))
    if est and est in PA_BY_ESTATE:
        r['estate'] = est; r['planning_area'] = PA_BY_ESTATE[est]; r['region'] = areas.ESTATES[est]['region']


def make_stubs(limit):
    """Turn discovered ids (data/queue.json) into screen-only stubs. Only the place_id, the search category and the area are kept."""
    q = jload('queue.json', {}); wd = os.path.join(DATA, 'workshops'); n = 0
    have = {json.load(open(os.path.join(wd, f)))['place_id'] for f in os.listdir(wd)}
    for pid, v in list(q.items()):
        if n >= limit: break
        if v.get('state') != 'discovered' or pid in have or pid in REMOVED_IDS(): continue
        cat = v.get('cat', 'SERV')
        r = {'schema_version': 1, 'slug': 'tmp-' + re.sub(r'\W', '', pid)[-10:].lower(), 'place_id': pid, 'name': None, 'phones': [], 'status': 'pending', 'tier': 'basic',
             'categories': [cat], 'services': [DEFAULT_SERVICES[cat]], 'services_source_url': 'google_profile',
             'google_screen': {'passed': None, 'reason': 'discovered %s (%s), waiting for the Google screen' % (TODAY, v.get('estate')), 'checked_at': None}}
        jsave('workshops/%s.json' % r['slug'], r); v['state'] = 'staged'; n += 1
    jsave('queue.json', q); return n


def daily(a, key):
    """Daily run (Edwin 2 Nov 2026): IDs-only discovery (free), stubs, then up to 25 Place Details (never above the 30/day project quota)."""
    import areas
    u, ut = usage_today(); prog = jload('progress.json', {'cursor': 0, 'days': {}})
    combos = [(sl, qq, cc) for qq, cc in QUERIES for sl in areas.ESTATES]
    q = jload('queue.json', {}); skip = known_ids(); new = 0; searches = 0
    pending_stubs = sum(1 for v in q.values() if v.get('state') == 'discovered')
    while searches < a.max_search and pending_stubs + new < a.max_places * 3 and prog['cursor'] < len(combos) * 100:
        sl, qq, cc = combos[prog['cursor'] % len(combos)]; prog['cursor'] += 1; est = areas.ESTATES[sl]; searches += 1; ut['text_search'] += 1
        body = {'textQuery': '%s %s' % (qq, est['name']), 'regionCode': 'SG', 'pageSize': 20,
                'locationBias': {'circle': {'center': {'latitude': est['lat'], 'longitude': est['lon']}, 'radius': 2500.0}}}
        try:
            res = gcall(API + 'places:searchText', key, 'places.id', body).get('places', [])
        except urllib.error.HTTPError as e:
            print('text search stopped: HTTP', e.code); break
        for p in res:
            if p['id'] not in skip and p['id'] not in REMOVED_IDS():
                q[p['id']] = {'estate': sl, 'cat': cc, 'state': 'discovered', 'date': TODAY}; skip.add(p['id']); new += 1
    jsave('queue.json', q)
    staged = make_stubs(a.max_places)
    jsave('usage.json', u); jsave('progress.json', prog)
    a.max_places = min(a.max_places, HARD_CAP)
    before = dict(ut)
    screen(a, key)
    summarize(prog)


def summarize(prog):
    wd = os.path.join(DATA, 'workshops'); live = held = 0; hidden = {}
    for f in os.listdir(wd):
        r = json.load(open(os.path.join(wd, f))); gs = r.get('google_screen') or {}
        if r['status'] == 'active': live += 1
        elif gs.get('passed') is True: held += 1
        elif gs.get('passed') is False:
            k = gs.get('reason') or 'other'; hidden[k] = hidden.get(k, 0) + 1
    u = jload('usage.json', {}); q = jload('queue.json', {})
    waiting = sum(1 for f in os.listdir(wd) if (json.load(open(os.path.join(wd, f))).get('google_screen') or {}).get('passed') is None)
    prog['days'][TODAY] = {'details_calls': u.get(TODAY, {}).get('details', 0), 'text_searches': u.get(TODAY, {}).get('text_search', 0), 'live_total': live,
                           'passed_waiting_for_estate_or_geo': held, 'waiting_to_screen': waiting, 'hidden_by_reason': hidden, 'discovered_ids_total': len(q), 'search_cursor': prog['cursor']}
    jsave('progress.json', prog)
    lines = ['# SG Car Workshop screening progress', '', 'Updated %s. Live Basic listings: %d. Passed but hidden (need estate/geo): %d. Waiting to screen: %d.' % (TODAY, live, held, waiting), '',
             '| Date | Place Details calls | Text searches (free) | Live total | Hidden by reason |', '|---|---|---|---|---|']
    for d, v in sorted(prog['days'].items()):
        lines.append('| %s | %s | %s | %s | %s |' % (d, v['details_calls'], v['text_searches'], v['live_total'], '; '.join('%s: %d' % kv for kv in v['hidden_by_reason'].items()) or '-'))
    open(os.path.join(ROOT, 'PROGRESS.md'), 'w').write('\n'.join(lines) + '\n')


def refresh_closed(a, key):
    """Monthly: live records whose Google businessStatus is CLOSED_PERMANENTLY become status closed (hidden at the next build)."""
    u, ut = usage_today(); wd = os.path.join(DATA, 'workshops'); flagged = []
    for f in sorted(os.listdir(wd)):
        r = json.load(open(os.path.join(wd, f)))
        if r['status'] != 'active' or ut['details'] >= a.max_places: continue
        ut['details'] += 1
        if gcall(API + 'places/' + r['place_id'], key, 'businessStatus').get('businessStatus') == 'CLOSED_PERMANENTLY':
            r['status'] = 'closed'; r['last_verified_at'] = TODAY; jsave('workshops/%s' % f, r); flagged.append(r['slug'])
    jsave('usage.json', u); print(json.dumps({'closed': flagged, 'details_calls_today': ut['details']}))


ENRICH_MASK = ('displayName,formattedAddress,businessStatus,primaryType,types,nationalPhoneNumber,internationalPhoneNumber,rating,userRatingCount,'
               'regularOpeningHours,websiteUri,editorialSummary,paymentOptions,parkingOptions,reviews,location')


def enrich(a, key):
    """Volume mode (Edwin 3 Nov 2026): ONE Place Details call per slug with the full field mask. Raw reviews go to --raw-dir (scratch, never the repo);
    data/google_cache/<slug>.json keeps only the non-review fields plus fetched_at (refresh within 30 days). place_id is the only permanent Google value."""
    u, ut = usage_today(); wd = os.path.join(DATA, 'workshops'); cd = os.path.join(DATA, 'google_cache'); os.makedirs(cd, exist_ok=True); os.makedirs(a.raw_dir, exist_ok=True); out = []
    for slug in a.slugs.split(','):
        r = json.load(open(os.path.join(wd, slug + '.json')))
        if ut['details'] >= HARD_CAP: out.append((slug, 'daily cap reached')); continue
        ut['details'] += 1
        try:
            g = gcall(API + 'places/' + r['place_id'], key, ENRICH_MASK)
        except urllib.error.HTTPError as e:
            if e.code == 429: ut['details'] -= 1; out.append((slug, '429 quota exhausted')); break
            raise
        json.dump(g, open(os.path.join(a.raw_dir, slug + '.json'), 'w'), indent=1, ensure_ascii=False)
        gm = re.sub(r'\D', '', g.get('internationalPhoneNumber', '')); gm = '+' + gm if gm else ''
        why = None
        if g.get('businessStatus') != 'OPERATIONAL': why = 'closed or not OPERATIONAL on Google'
        elif not re.match(r'^\+65[89]\d{7}$', gm): why = 'Google listing has no SG mobile (landline only or no phone)'
        if why:   # Edwin 3 Nov 2026: skip and log; landline-only never appear in the directory
            r['status'] = 'pending'; r['google_screen'] = {'passed': False, 'reason': why, 'checked_at': TODAY}; jsave('workshops/%s.json' % slug, r)
            out.append((slug, 'SKIPPED: ' + why)); continue
        keep = {k: g.get(k) for k in ('businessStatus', 'primaryType', 'types', 'rating', 'userRatingCount', 'websiteUri', 'paymentOptions', 'parkingOptions')}
        keep['editorialSummary'] = (g.get('editorialSummary') or {}).get('text')
        keep['weekdayDescriptions'] = (g.get('regularOpeningHours') or {}).get('weekdayDescriptions')
        keep['review_count_seen'] = len(g.get('reviews') or []); keep['review_themes'] = None   # filled by the writer in own words, never quotes
        keep['fetched_at'] = TODAY; keep['place_id'] = r['place_id']; keep['source'] = 'google_places'
        jsave('google_cache/%s.json' % slug, keep); out.append((slug, 'ok'))
    jsave('usage.json', u); print(json.dumps({'results': out, 'details_calls_today': ut['details']}))


def sync_rating(r, c):
    """The card's hero rating comes from the record's google_rating (Google Places numbers + checked date); keep it equal to the
    refreshed cache. Founder/owner listings with their own count_text are left alone."""
    gr = r.get('google_rating')
    if gr and not gr.get('count_text') and c.get('rating') and c.get('userRatingCount'):
        gr.update(rating=c['rating'], count=c['userRatingCount'], checked=c['fetched_at'], source_date=c['fetched_at'])
        jsave('workshops/%s.json' % r['slug'], r)


REFRESH_MASK = ('businessStatus,primaryType,types,rating,userRatingCount,regularOpeningHours,websiteUri,editorialSummary,'
                'paymentOptions,parkingOptions,internationalPhoneNumber')


def refresh_cache(a, key):
    """Cache refresh (Edwin 4 Dec 2026): ONE Place Details call per slug (no reviews), oldest google_cache first. Updates only the cached
    Google fields + fetched_at; review_count_seen / review_themes, the record, status, mobile and pin are never touched, and no listing
    is dropped or hidden. A closed or changed-mobile result is only reported. Stops at the daily HARD_CAP and (in gcall) the monthly soft cap."""
    left = sweep_squares_left()
    if left and not a.edwin_ok:
        sys.exit('SKIP refresh-cache (Edwin 11 Dec 2026: no refresh of old Google caches until the sweep covers all Singapore): %d square x query sweeps still to do. '
                 'Details budget goes to new cards. Pass --edwin-ok only on Edwin\'s own words.' % left)
    u, ut = usage_today(); cd = os.path.join(DATA, 'google_cache'); out = []
    slugs = [x for x in a.slugs.split(',') if x][:a.limit]
    for slug in slugs:
        c = json.load(open(os.path.join(cd, slug + '.json')))
        if ut['details'] >= HARD_CAP: out.append((slug, 'daily cap reached')); continue
        ut['details'] += 1
        try:
            g = gcall(API + 'places/' + c['place_id'], key, REFRESH_MASK)
        except urllib.error.HTTPError as e:
            ut['details'] -= 1
            out.append((slug, 'HTTP %d, stopped' % e.code)); break
        if c.get('websiteUri') and g.get('websiteUri') != c.get('websiteUri') and not c.get('websiteUri_card_source'):
            c['websiteUri_card_source'] = c['websiteUri']   # the site Google listed when the card was written (its source log points there)
        for k in ('businessStatus', 'primaryType', 'types', 'rating', 'userRatingCount', 'websiteUri', 'paymentOptions', 'parkingOptions'):
            c[k] = g.get(k)
        c['editorialSummary'] = (g.get('editorialSummary') or {}).get('text')
        c['weekdayDescriptions'] = (g.get('regularOpeningHours') or {}).get('weekdayDescriptions')
        c['fetched_at'] = TODAY; c['source'] = 'google_places'
        jsave('google_cache/%s.json' % slug, c)
        rp = os.path.join(DATA, 'workshops', slug + '.json')
        if not os.path.exists(rp): rp = os.path.join(DATA, 'listings', slug + '.json')   # Featured listings (hon-win-motor etc.) live in data/listings
        r = json.load(open(rp)) if os.path.exists(rp) else {}
        if r.get('slug') and os.path.dirname(rp).endswith('workshops'): sync_rating(r, c)
        gm = re.sub(r'\D', '', g.get('internationalPhoneNumber', '')); gm = '+' + gm if gm else ''
        note = []
        if g.get('businessStatus') != 'OPERATIONAL': note.append('Google status %s (listing kept, report only)' % g.get('businessStatus'))
        if gm and r.get('phone') and gm != r.get('phone'): note.append('Google phone differs from card mobile (card unchanged)')
        out.append((slug, 'ok' + ('; ' + '; '.join(note) if note else '')))
    jsave('usage.json', u)
    print(json.dumps({'results': out, 'details_calls_today': ut['details'], 'details_mtd': month_totals()['details']}, indent=0))


def queue_add(a, key):
    """Add pre-screened candidates to data/candidate_queue.json. Each is checked against the registry first (place_id, mobile, name+postal); the place_id comes from a FREE ID-only Text Search."""
    import registry as R
    reg = R.load(); q = jload('candidate_queue.json', []); have = {c['place_id'] for c in q}; hm = {c['mobile_hint'] for c in q}; out = []
    for c in json.loads(a.json):
        m = re.sub(r'\D', '', c['mobile']); m = '+' + (m if m.startswith('65') else '65' + m)
        e, why = R.match(reg, None, m, c['name'], c['postal'])
        if e: out.append((c['name'], 'SKIPPED duplicate (%s) of %s' % (why, e['slug']))); continue
        res = gcall(API + 'places:searchText', key, 'places.id', {'textQuery': '%s %s Singapore %s' % (c['name'], c['address'].split(',')[0], c['postal']), 'regionCode': 'SG', 'pageSize': 1}).get('places', [])
        if not res: out.append((c['name'], 'SKIPPED no Google match')); continue
        pid = res[0]['id']; e, why = R.match(reg, pid)
        if e or pid in have: out.append((c['name'], 'SKIPPED duplicate (place_id) of %s' % (e and e['slug']))); continue
        q.append(dict(place_id=pid, name_hint=c['name'], address_hint=c['address'], postal_code=str(c['postal']), mobile_hint=m, source='edwin_queue', added=TODAY)); have.add(pid); hm.add(m); out.append((c['name'], 'queued'))
    jsave('candidate_queue.json', q); print(json.dumps({'results': out, 'queue_size': len(q)}, indent=1))


def enrich_queue(a, key):
    """Build-time confirmation: for up to --limit queued candidates, ONE Place Details call. Registry check first (no call if it matches). Pass = OPERATIONAL + SG mobile on Google;
    the record is then written to data/workshops (Google mobile, source google_profile) and the cache; fail = registry entry (rejected-no-mobile / closed) and dropped from the queue."""
    import registry as R
    global DATA_MOD
    import data as DATA_MOD
    reg = R.load(); q = jload('candidate_queue.json', []); u, ut = usage_today(); keep = []; out = []; done = 0
    if a.limit > night_card_limit(): print('limit capped at %d (zero-spend rule, Edwin 6 Nov 2026)' % night_card_limit()); a.limit = night_card_limit()
    if ut['details'] >= night_card_limit(): sys.exit('STOP: %d Details calls already this Google day; nightly card cap is %d (zero-spend rule).' % (ut['details'], night_card_limit()))
    a.limit = min(a.limit, night_card_limit() - ut['details'])
    os.makedirs(a.raw_dir, exist_ok=True); cd = os.path.join(DATA, 'google_cache'); os.makedirs(cd, exist_ok=True)
    for c in q:
        if done >= a.limit or ut['details'] >= HARD_CAP: keep.append(c); continue
        e, why = R.match(reg, c['place_id'], None, c['name_hint'], c['postal_code'])
        if e: out.append((c['name_hint'], 'SKIPPED duplicate of %s (%s), no Places call' % (e['slug'], why))); continue
        ut['details'] += 1; done += 1
        try: g = gcall(API + 'places/' + c['place_id'], key, ENRICH_MASK)
        except urllib.error.HTTPError as ex:
            if ex.code == 429: ut['details'] -= 1; done -= 1; keep.append(c); out.append((c['name_hint'], '429 quota exhausted, stays queued')); continue
            raise
        json.dump(g, open(os.path.join(a.raw_dir, c['place_id'] + '.json'), 'w'), indent=1, ensure_ascii=False)
        gm = re.sub(r'\D', '', g.get('internationalPhoneNumber', '')); gm = '+' + gm if gm else ''
        name = (g.get('displayName') or {}).get('text') or c['name_hint']; fa = g.get('formattedAddress', ''); pc = re.search(r'(\d{6})\s*$', fa); pc = pc.group(1) if pc else c['postal_code']
        why = None; st = None
        if g.get('businessStatus') != 'OPERATIONAL': why, st = 'closed or not OPERATIONAL on Google', 'closed'
        elif not re.match(r'^\+65[89]\d{7}$', gm): why, st = 'Google listing has no SG mobile (landline only or no phone)', 'rejected-no-mobile'
        elif g.get('primaryType') not in OK_PRIMARY: why, st = 'primaryType %s is not car repair' % g.get('primaryType'), 'rejected-not-car-repair'
        else:
            e, w = R.match(reg, c['place_id'], None, name, pc)
            if e: why, st = 'Google data duplicates %s (%s)' % (e['slug'], w), None
        if why:
            if st: R.add(reg, c['place_id'], None, name, pc, None, st, dt.date.today().isoformat())
            out.append((name, 'DROPPED: ' + why)); continue
        slug = unique_slug(name); street = re.sub(r',?\s*Singapore\s*\d{6}\s*$', '', fa)
        r = {'schema_version': 1, 'slug': slug, 'place_id': c['place_id'], 'place_id_checked_at': TODAY, 'name': name, 'name_source_url': 'google_profile', 'name_checked_at': TODAY,
             'address': {'block': '', 'street': street, 'unit': '', 'building': ''}, 'postal_code': pc, 'address_source_url': 'google_profile', 'address_checked_at': TODAY,
             'categories': ['SERV'], 'services': ['General servicing and repair'], 'services_source_url': 'google_profile',
             'phones': [{'e164': gm, 'kind': 'mobile', 'whatsapp': True, 'source': 'google_profile', 'checked_at': TODAY}],
             'google_screen': {'passed': True, 'reason': 'OPERATIONAL, car repair, SG mobile on Google profile', 'checked_at': TODAY},
             'status': 'pending', 'tier': 'basic', 'first_seen_at': TODAY, 'last_verified_at': TODAY, 'collector_version': 'agent-v5'}
        auto_place(r)
        jsave('workshops/%s.json' % slug, r)
        kp = {k: g.get(k) for k in ('businessStatus', 'primaryType', 'types', 'rating', 'userRatingCount', 'websiteUri', 'paymentOptions', 'parkingOptions')}
        kp['editorialSummary'] = (g.get('editorialSummary') or {}).get('text'); kp['weekdayDescriptions'] = (g.get('regularOpeningHours') or {}).get('weekdayDescriptions')
        kp['review_count_seen'] = len(g.get('reviews') or []); kp['review_themes'] = None; kp['fetched_at'] = TODAY; kp['place_id'] = c['place_id']; kp['source'] = 'google_places'
        jsave('google_cache/%s.json' % slug, kp)
        R.add(reg, c['place_id'], slug, name, pc, gm, 'built', dt.date.today().isoformat()); out.append((slug, 'ok (Google mobile %s; Grok hint %s%s)' % (gm, c['mobile_hint'], '' if gm == c['mobile_hint'] else ' DIFFERS, Google wins')))
    R.save(reg); jsave('candidate_queue.json', keep); jsave('usage.json', u)
    print(json.dumps({'results': out, 'queue_left': len(keep), 'details_calls_today': ut['details']}, indent=1))


def sweep(a, key):
    """Edwin 4 Nov 2026 ("use option 1 google, paid call"): fill the queue from Google itself. One Text Search call returns up to 20
    car_repair listings WITH their Google phone, so landline-only shops are skipped without any Details call. Queues only
    OPERATIONAL listings with a +65 8/9 mobile and at least one rating that are not already in the registry or queue."""
    import areas, registry as R
    reg = R.load(); q = jload('candidate_queue.json', []); have = {c['place_id'] for c in q}; u, ut = usage_today(); ut.setdefault('sweep_calls', 0)
    if ut['sweep_calls'] or ut.get('text_search'): sys.exit('STOP: a Places sweep already ran this Google day (one per day, zero-spend rule).')
    a.max_calls = min(a.max_calls, night_sweep_paid())
    mask = 'places.id,places.displayName,places.internationalPhoneNumber,places.primaryType,places.rating,places.userRatingCount,places.formattedAddress,places.businessStatus,nextPageToken'
    stats = {'calls': 0, 'seen': 0, 'queued': [], 'landline_or_none': 0, 'known': 0, 'other': 0}
    for town in a.towns.split(','):
        t = areas.TOWNS[town]; tok = None
        for _ in range(a.pages):
            if stats['calls'] >= a.max_calls: break
            body = {'textQuery': 'car workshop in ' + t['name'], 'regionCode': 'SG', 'pageSize': 20, 'includedType': 'car_repair', 'strictTypeFiltering': True,
                    'locationBias': {'circle': {'center': {'latitude': t['lat'], 'longitude': t['lon']}, 'radius': float(a.radius)}}}
            if tok: body['pageToken'] = tok
            stats['calls'] += 1; ut['sweep_calls'] += 1
            res = gcall(API + 'places:searchText', key, mask, body)
            for p in res.get('places', []):
                stats['seen'] += 1
                gm = re.sub(r'\D', '', p.get('internationalPhoneNumber', '')); gm = '+' + gm if gm else ''
                name = (p.get('displayName') or {}).get('text', ''); fa = p.get('formattedAddress', ''); pc = re.search(r'(\d{6})\s*$', fa); pc = pc.group(1) if pc else ''
                if not re.match(r'^\+65[89]\d{7}$', gm): stats['landline_or_none'] += 1; continue
                if p.get('businessStatus') != 'OPERATIONAL' or p.get('primaryType') not in OK_PRIMARY or not p.get('userRatingCount'): stats['other'] += 1; continue
                e, why = R.match(reg, p['id'], None, name, pc)
                if e or p['id'] in have: stats['known'] += 1; continue
                q.append(dict(place_id=p['id'], name_hint=name, address_hint=re.sub(r',?\s*Singapore\s*\d{6}\s*$', '', fa), postal_code=pc, mobile_hint=gm,
                              source='google_text_search_%s (Google phone, Edwin asked)' % TODAY, added=TODAY))
                have.add(p['id']); stats['queued'].append('%s (%s, %s/%s)' % (name, town, p.get('rating'), p.get('userRatingCount')))
            tok = res.get('nextPageToken')
            if not tok: break
    jsave('candidate_queue.json', q); jsave('usage.json', u)
    stats['queue_size'] = len(q); stats['sweep_calls_today'] = ut['sweep_calls']
    print(json.dumps(stats, indent=1, ensure_ascii=False))


def main():
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest='cmd', required=True)
    d = sub.add_parser('discover'); d.add_argument('--estates', required=True)
    s = sub.add_parser('stage')
    for k in ('place-id', 'slug', 'estate', 'planning-area', 'categories', 'name', 'street', 'postal', 'services'): s.add_argument('--' + k, required=True)
    for k in ('block', 'unit', 'building', 'facebook', 'hours', 'evidence'): s.add_argument('--' + k, default='')
    s.add_argument('--own-url', action='append', required=True); s.add_argument('--snapshot-file', action='append', default=[]); s.add_argument('--mobile', action='append', default=[]); s.add_argument('--lat', type=float); s.add_argument('--lng', type=float)
    dd = sub.add_parser('daily'); dd.add_argument('--max-places', type=int, default=25); dd.add_argument('--max-search', type=int, default=60)
    for c in ('screen', 'resume', 'closed'):
        x = sub.add_parser(c); x.add_argument('--max-places', type=int, default=25); x.add_argument('--refresh', action='store_true')
    qa = sub.add_parser('queue-add'); qa.add_argument('--json', required=True, help='JSON list of {name,address,postal,mobile}')
    sw = sub.add_parser('sweep'); sw.add_argument('--towns', required=True); sw.add_argument('--pages', type=int, default=3); sw.add_argument('--max-calls', type=int, default=6); sw.add_argument('--radius', type=int, default=2500)
    sub.add_parser('usage');
    rc = sub.add_parser('refresh-cache'); rc.add_argument('--slugs', required=True); rc.add_argument('--limit', type=int, default=20); rc.add_argument('--edwin-ok', action='store_true')
    eq = sub.add_parser('enrich-queue'); eq.add_argument('--limit', type=int, default=100); eq.add_argument('--raw-dir', required=True)
    en = sub.add_parser('enrich'); en.add_argument('--slugs', required=True); en.add_argument('--raw-dir', required=True)
    a = ap.parse_args()
    a.__dict__['place_id'] = a.__dict__.get('place_id'); a.__dict__['planning_area'] = a.__dict__.get('planning_area')
    if a.cmd == 'usage': t = month_totals(); print(json.dumps({'month': TODAY[:7], 'text_search_enterprise': t['text'], 'place_details_enterprise_atmosphere': t['details'], 'ids_only_free': t['free_ids'], 'soft_cap_per_sku': MONTHLY_SOFT_CAP, 'pace_target': PACE_TARGET, 'google_days_left': google_days_left(), 'night_card_limit': night_card_limit(), 'night_sweep_paid': night_sweep_paid(), 'sweep_squares_left': sweep_squares_left()}, indent=1)); return
    if a.cmd in ('discover', 'stage', 'screen', 'resume', 'daily'): sys.exit('Retired 3 Nov 2026 (rigid database rules): the workshop data holds only confirmed-mobile records. Candidates go in data/candidate_queue.json (queue-add) and are confirmed by enrich-queue at build time.')
    key = os.environ.get('PLACES_SERVER_KEY')
    if a.cmd in ('discover', 'screen', 'resume', 'closed', 'daily', 'enrich', 'queue-add', 'enrich-queue', 'sweep', 'refresh-cache') and not key: sys.exit('Set PLACES_SERVER_KEY in the environment (server key, Places API New only).')
    {'discover': lambda: discover(a, key), 'stage': lambda: stage(a), 'screen': lambda: screen(a, key), 'resume': lambda: screen(a, key), 'closed': lambda: refresh_closed(a, key), 'daily': lambda: daily(a, key), 'enrich': lambda: enrich(a, key), 'queue-add': lambda: queue_add(a, key), 'enrich-queue': lambda: enrich_queue(a, key), 'sweep': lambda: sweep(a, key), 'refresh-cache': lambda: refresh_cache(a, key)}[a.cmd]()


if __name__ == '__main__':
    main()
