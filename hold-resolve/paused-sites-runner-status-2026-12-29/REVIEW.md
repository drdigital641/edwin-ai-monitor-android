# Controller: runner-reported pause + 3 more paused sites (29 Dec 2026)

Edwin 29 Dec sweep: SofaCare, Maison, SG Garage show "Overdue: article due 27 Dec" while the runner has them
recovery-paused (bank 0). Third night running a paused site had to be added by hand.

Change (Controller 6ac7f2548a9c3877449e2772, on top of git 0a0236d):
1. shared/articlePaused.ts: 3 more hand entries (since 27 Dec, until 10 Jan 2027), same as 27/28 Dec.
2. shared/articlePaused.ts runnerPausedReason(row, now): a PortfolioSite row whose runner report says
   last_run_status 'paused' (runner_at within 36 h, not in the future) = articles-only pause, reason
   "Articles paused by the article runner[: held_reason]. ...". Ends on the next report with another status or
   when reports stop for 36 h.
3. portfolio/entry.ts: after byKey, sets s.runnerPaused per site; schedule() uses hand list || runnerPaused.
4. runnerIngest RUN_STATUSES += 'paused' (same validation; held_reason already clipped to 300 chars, control
   chars and <> stripped; React renders it as text).
Runner side (Grok): send last_run_status "paused" + held_reason for every recovery-paused site in the nightly
runnerIngest POST. Until then the hand list covers today's 7 sites.

Tests: 44 passed, 1 failed (pre-existing portfolioWriterNoFalseFail network test, fails before the change too).
New: runnerPausedReason unit test; end-to-end status test (d4 with a fresh 'paused' report -> paused/info/not active).

## SPO review: PASS (conditional item fixed)
- Medium: a report that leaves the status out kept a stored 'paused' alive with a fresh runner_at. Fixed in
  runnerIngest: such a report clears a stored 'paused'.
- Low: a wrongly repeated nightly 'paused' report hides misses while it repeats; outages still show. Accepted (runner is trusted, key-authenticated).
- Low: runnerPaused is set right after byKey, before every schedule() caller (refresh, status, fix). OK.
- Low (privacy): held_reason is shown on the dashboard; the Grok brief says no personal data or keys.
Saved: Controller git 8122573, checkpoint 6b32a99bb40cb0d323e7bd81. Tests 44 passed, 1 pre-existing fail.
