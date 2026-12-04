# SG Car Workshop screening progress

Updated 2026-11-02. Live Basic listings: 18. Passed but hidden (need estate/geo): 11. Waiting to screen: 96.

| Date | Place Details calls | Text searches (free) | Live total | Hidden by reason |
|---|---|---|---|---|
| 2026-11-02 | 25 | 1 | 18 | primaryType is not car repair: 5; Google profile has no SG mobile (landline only or no phone): 19 |

## 23 Nov 2026 SGT: 15 thin pages made indexable (Edwin 7:17am)
- settings.json index_exceptions: services/car-parts/, areas/mobile/ and 13 estate pages (below the 5-listing minimum, minimum stays 5). build.py now honours index_exceptions on service and region pages too (estates already did); check.py region check honours it.
- Kept noindex: areas/bukit-timah-road-newton/ (no workshops in its own list, only one paid Featured card).
- Live: robots line changed in place on the 15 pages through the Bridge (live edit, WM header/hub edits untouched), live sitemap.xml +15 URLs lastmod 2026-11-23. No full rebuild/publish.

## 4 Dec 2026: counts fixed at the root (SgGarage brief)
- Live: homepage "See all 572", Show all 13 + 2 shown + 557, A-Z 572, cards files 572 (no dupes), search index 572, /areas/ 572,
  llms.txt 572 + Last updated 2026-12-04. Published 485 (sitemap 485), held 87. new-age-polish on Yishun; 3 Dec four on A-Z/cards/search.
- 190 regenerate files + llms.txt via Bridge (site log #0062-#0070), backups ~/backups-private/pageone-sync-before-preview-sgcarworkshop-20261204-*.tgz.
- data/published_shas.json = what the regenerate last published (regen.py check refuses live files edited since).
- Nightly flow now: card creates -> build -> check -> regen.py stage -> fresh reads -> sync parts -> llms_merge -> IndexNow
  (runbook /mnt/project-files/sgcarworkshop/CARD-RULES-V2-RUNBOOK.md, "REGENERATE AFTER EVERY CARD PUBLISH").
- Open: check.py still lists 115 "PILOT google cache older than 30 days" (date rule; refresh needs Places calls).
