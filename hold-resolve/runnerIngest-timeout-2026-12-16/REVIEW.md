# runnerIngest TimeoutError (Controller status card POST), 16 Dec 2026

Base44 app: Page One Controller 6ac7f2548a9c3877449e2772, base git 1240335. NOT SAVED (review before save rule).
Patched copy: Controller sandbox /tmp/ri (base copy /tmp/ri/base44.orig). Tests: portfolioArticleSchedule.test.ts 16 passed / 0 failed.

## Cause (evidence)
- The runner sends one report with ~81 sites. runnerIngest updated PortfolioSite rows ONE AT A TIME (await in a loop).
- 15 Dec night: every PortfolioSite row has runner_at = 2026-12-15T16:40:01.115Z (taken at the start of the call), and
  AppConfig 'main' (runner credit, written last) updated_date = 16:40:48.79Z. So the call took ~48 s.
- Every write landed (81 rows + credit), so the Controller data is correct; only the HTTP answer came back after the
  runner's client timeout, which the runner reports as TimeoutError. Same pattern 14 Dec (more sites each week).
- Function logs: none (function logs nothing by design).

## Fix
- Updates run 8 at a time (mapLimit). Same rows, same 5 runner_ fields, same counts; auth, size limits, L1-L5 unchanged.
- Expected ~6 s for 80 sites. No new secret, no new entity field, no output change.

## Security notes for SPO
- No new input read, nothing echoed or logged; concurrency bounded at 8 (no burst over Base44 limits).
- A failed update still counts as rejected (same as before).

## Runner side (Grok Bot), optional but recommended
- Raise the runnerIngest POST timeout to 90 s and on TimeoutError do NOT treat it as a failed run: the writes usually
  landed. A retry is safe (same values, idempotent).
