# LS2 "No dated articles found" (6 Dec 2026) – Controller fix for review

## Root cause (proved)
- The deployed Controller checker (Base44 cloud) POST siteCheck {url: https://newlaunches.ls2.com.sg/} answers host www.ls2.com.sg, score 84:
  the client's Wix site. ls2.com.sg uses Wix nameservers (ns2/ns3.wixdns.net); Base44 is Wix-owned, so its cloud routes this Wix-zone host to Wix.
- Google DoH + Cloudflare DoH: newlaunches.ls2.com.sg A 173.254.31.20 (our Bluehost), no AAAA, no wildcard. Outside fetch of /sitemap.xml = 200, our file (2 articles, lastmod 2026-12-05).
- So: PortfolioSite ls2 is scored from the Wix page (84), the live read finds 0 articles, and the 4 Dec weekly writer-URL check records wr_check_reason off_site -> recordDead -> the 3 Dec writer-record fallback is switched off -> run 5 Dec = fail, "No dated articles found".
- Not a site problem: sitemap, hub and both articles are live and correct. Same class as Rasa Sayang / BIY (STALE_VIEW).

## Change (controller-portfolio.diff)
1. Add ls2 to STALE_VIEW: not scored from the wrong page; card says why.
2. recordDead: on a STALE_VIEW site, an off_site writer-URL result is the known wrong view, not a dead article. All other sites unchanged; 404/410/5xx still kill the fallback on stale-view sites. Writer record keeps all its guards (own host + folder, YYYY-MM-DD, not future, plain-text title).

## Tests
- New base44/tests/portfolioStaleViewLs2.test.ts (real 5 Dec row shape, clock 6 Dec 1am SGT): before the change ls2 = fail "No dated articles found" (reproduces the alert); after = pass from writer record. A non-stale site with off_site still fails.
- Full suite: 92 passed, 0 failed.
