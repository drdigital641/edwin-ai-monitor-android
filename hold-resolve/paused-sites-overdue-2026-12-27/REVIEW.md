# Controller: articles-only pause for recovery-paused sites (27 Dec 2026)

Edwin's 27 Dec copy fix sweep: ContiExpert (contiexpert.sg), Alicia Ong (aliciaongproperty.com) and Cleanic
(cleanicdetailing.com) show "Overdue: article due 25 Dec (one every 3 days) ... Tonight's run should publish it".
The external article runner has all three on its recovery-paused roster (bank 0), so no article is coming and none
may be published onto them.

## Root cause
The Controller dashboard (Base44 app 6ac7f2548a9c3877449e2772, function `portfolio`) only knows two pause lists:
`shared/pausedSites.ts` (pauses every check, used for a dead domain) and `ROSTER_SKIP` (Client-record sites only).
The runner's recovery-paused roster never reaches the Controller: its nightly runnerIngest report for these sites
says `last_run_status: "published"`, `held_reason: ""` (ContiExpert, Alicia) or nothing (Cleanic). So the schedule
treats them as active writers and flags them Overdue / Need attention.

## Change (backend + one small UI label)
- New `base44/shared/articlePaused.ts`: `ARTICLE_PAUSED` (domain -> since + reason) and `articlePausedReason(domain,
  today, ...newestDays)`. Articles only: health checks, monitors and outage alerts keep running.
  Self-clearing: the pause stops counting once the site shows an article dated on/after `since` (25 Dec), and it
  never applies before `since`.
- `portfolio/entry.ts`:
  - `schedule()` returns `run_status: 'paused'` (no due night, no missed count, on_track null, needs_check false)
    for a paused site. This covers every caller (status, refresh re-read trigger, fix queue).
  - `nextAction()` returns info "Articles paused: ..." AFTER the health branches, so a site that is down still
    shows red.
  - Firewall "unknown" override skips paused rows.
  - Summary: paused_reason includes the article pause; `article_active` false while paused. The stagger slot is
    kept (no AppConfig rewrite), so the site resumes on its old slot.
- `PortfolioOverview.jsx`: RUN label "Paused" (grey), tooltip = reason, "next" countdown hidden when there is no next run.

Nothing publishes, writes to a site, or calls the runner. No new inputs, secrets or network calls. Static constants only.

## Tests (Controller sandbox copy /tmp/pp)
`deno test base44/tests/portfolio*.test.ts`: 36 passed, 1 failed. The failure
(portfolioWriterNoFalseFail "refresh: network errors keep the Pass...") fails the same way on the unpatched code
(34 passed, 1 failed before), so it is pre-existing and unrelated. New tests: portfolioArticlePaused.test.ts and
one end-to-end status test in portfolioArticleSchedule.test.ts (alicia + cleanic at 27 Dec 2:30am SGT ->
run_status paused, info "Articles paused:", not active, not due; d4 unchanged). JSX parses (esbuild).

## Undo
Delete the three lines in ARTICLE_PAUSED (or the file + import) to restore the old behaviour.

The full diff is in `paused.diff` next to this file.

## SPO review (27 Dec 2026, 2:30am SGT): PASS, findings addressed before save
- Medium (a forgotten line could hide a real miss): added `until: '2027-01-10'`; after that day the pause lapses
  and the normal Overdue alert comes back. Test added.
- Low (early info return skipped later warnings): the paused line now sits after the "Fix: <issue>" health-score
  warning, so site-down, checker-blocked and Fix warnings all still show.
- Low (article_paused consumers): only src/lib/articleSummary.js reads it (Paused count/list). Nothing else.
Tests after the fixes: 36 passed, 1 failed (same pre-existing failure).

## Saved
Controller git a109930, checkpoint 6b3007f56c6ab40171cbdb1f. Backend (status/refresh) is live on save; the grey
"Paused" label in the Articles cell needs Edwin's Publish (until then the cell shows "Checking..." with the reason).
