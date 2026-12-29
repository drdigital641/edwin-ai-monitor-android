# CLAUDE.md

Rules for every Claude session working on Page One Singapore / AutoSEO.my sites. The full rulebook is
MASTER-RULES.md in the Bluehost Bridge master folder (read it with master_read; check master_version first).
This repository is PUBLIC: never put secrets, keys, tokens or Bridge source code here.

## Rule 0 (Edwin, 23 Nov 2026)
Before every edit on any site: check master_version, read the site's site_notes, read the live file with
read_live_file, edit only that file, write it back with expected_sha256. Never regenerate a site from an old copy.

## Rule 0b: stale-write guard (Edwin, 30 Dec 2026, 00:39 SGT, every site, every writer, no exemption)
- Every replacement of an existing file (single or bulk write, edit, sync, drop publish, hourly publisher, retries,
  go-live, auto-sitemap, restore, any internal job) carries expected_sha256 = the hash of the live Bluehost file its
  content was ORIGINALLY read from and edited, saved with that draft or source.
- Never attach a newly read current hash to old content. The Bridge refuses with 409 if live differs or the hash is
  missing; a create is refused if the file now exists.
- On 409: re-read live and re-apply only your intended incremental edit. Never regenerate the page.
- Scheduled publishers publish only pending changes built from the current live files; if live changed they refuse,
  keep live, mark the change conflicted and alert.
- Every successful, refused and failed write is logged in the per-site change log (time, actor/job, run ID, path,
  operation, base hash, live hash, new hash, backup ID; no secrets).
Why: on 25-26 Dec 2026 the hourly Page One publisher overwrote 71 live files with old dark copies.
