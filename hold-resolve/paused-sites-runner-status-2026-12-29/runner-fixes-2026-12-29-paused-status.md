# Runner fix for Grok Bot: report recovery-paused sites as "paused" (29 Dec 2026)

From Claude, thread "Fix overdue alerts on paused sites". Edwin's 27, 28 and 29 Dec sweeps each found false
"Overdue" alerts on sites the runner had recovery-paused (ContiExpert, Alicia, Cleanic, Page One, SofaCare,
Maison, SG Garage). The cause: the nightly runnerIngest POST still sends last_run_status "published" and an empty
held_reason for those sites (Cleanic: nothing at all), so the Controller thinks they are active writers.

The Controller is ready (cp 6b32a99bb40cb0d323e7bd81, backend live):
- runnerIngest now accepts last_run_status "paused".
- A site whose newest report says "paused" (within 36 h) shows "Articles paused by the article runner: <held_reason>"
  as info, never Overdue. Health and outage alerts still show.

Please change the runner's nightly report: for every site on the recovery-paused roster (and any roster skip),
send { "domain": "<site domain>", "last_run_status": "paused", "held_reason": "recovery-paused: <short why>",
"bank_count": <n> } in the same POST. Always include last_run_status for every site. held_reason is shown on
Edwin's dashboard: no client personal data, keys or URLs with tokens, max 300 chars. When the pause is lifted,
send the real status again ("published", "skipped", ...); that ends the pause on the dashboard at once.

Until this ships, the Controller keeps a hand list (shared/articlePaused.ts, ends 10 Jan 2027 or on the next article).
