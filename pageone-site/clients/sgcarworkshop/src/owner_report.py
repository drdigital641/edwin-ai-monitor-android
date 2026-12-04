"""Free monthly owner report (Edwin approved 5 Dec 2026). Owners ask on WhatsApp (from /for-workshops/ or the card's
"Get your free monthly report" link); Claude makes the report, Edwin sends it himself. Never sent to a workshop that did not ask.

Input JSON (one file per workshop per month, built by Claude from OpenSEO get_search_console_performance with a page filter
on https://sgcarworkshop.sg/workshops/<slug>/ and the Controller CtaClick log, site sgcarworkshop, cta_label = slug):
  {"slug": "khy-motors", "month": "November 2026", "impressions": 347, "clicks": 9, "position": 4.6,
   "queries": [["khy motors", 205, 5], ...], "taps": {"whatsapp": 3, "call": 0},
   "estate": [{"slug": "...", "impressions": 120}, ...]}      # optional: other cards in the same estate, same month
  python3 src/owner_report.py report.json   -> plain text, ready to paste into WhatsApp
Rules: numbers only from the input; no promises of enquiries; no prices (ask on WhatsApp); no other workshop's numbers by name."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data import ENTRIES  # noqa: E402

BASE = 'https://sgcarworkshop.sg/'


def report(d):
    e = next((x for x in ENTRIES if x['slug'] == d['slug']), None)
    assert e, ('no listing', d['slug'])
    name, t = e['name'], d.get('taps') or {}
    out = ['SG Car Workshop: your monthly report', '%s, %s' % (name, d['month']), BASE + 'workshops/%s/' % d['slug'], '',
           'Google showed your listing %s times and %s drivers clicked through (average position %.1f).' % (
               format(d['impressions'], ','), d['clicks'], d['position']),
           'Drivers tapped WhatsApp %d times and Call %d times on your listing.' % (t.get('whatsapp', 0), t.get('call', 0))]
    q = [r for r in d.get('queries', []) if r[1] > 0][:5]
    if q:
        out += ['', 'Top searches that showed your listing:'] + ['- "%s" (%d times)' % (r[0], r[1]) for r in q]
    est = d.get('estate') or []
    if est:
        others = sorted([x['impressions'] for x in est if x['slug'] != d['slug']] + [d['impressions']], reverse=True)
        out += ['', 'In your estate, your listing was shown more often than %d of %d other listed workshops.' % (
            sum(1 for v in others if v < d['impressions']), len(others) - 1)]
    out += ['', 'Want more drivers to find you? Featured puts your workshop in its own labelled block at the top of your estate and '
            'service pages. Or we can build you a full website for Google. Ask us here for prices.',
            '', 'Numbers: Google Search Console and our own anonymous tap count. No personal data about drivers.']
    return '\n'.join(out)


if __name__ == '__main__':
    print(report(json.load(open(sys.argv[1]))))
