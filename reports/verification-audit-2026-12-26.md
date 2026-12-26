# Verification audit — 2026-12-26（session rounds 60–116）

> 目的：compression-resistant record of what was verified today, by class, with commit refs。
> Resume 時先讀 STATUS.md，再讀本檔了解驗證範圍；重跑前勿假設本檔仍 current（日期錨定 12/26）。

##  Measurements
- LINE sweep live re-verify：exit 0、107 sets、statuses == ledger（round 60）
- LINE earnings probe：exit 0，Nov share JPY 738 / tax 150 / threshold 1,000 unmet（round 60 commit 52a9507）
- Emoji line discovered + inventoried：1065454 ready_for_sale / 1067294 waiting_for_review（rounds 64–65，commits 3de57c9/a99ee6b）
- Theme line discovered + inventoried：6073385 waiting_for_review；product inventory CLOSED（three lines only）（round 66，commit cb11a6d）
- Per-set sales + per-line split proven unmeasurable（API 404s）；docs walled off from speculation（round 67，commit 5175199）
- Gumroad live probe（page_key pagination corrected）：24 unique = 21 published + 3 drafts；sales 0（rounds 73–74，commits 803f586/ded8162）；drafts named round 89（c1645f3）；published/draft flag errors corrected rounds 90（80fb978）
- Public LINE shop cross-check：96 distinct product ids / 3 pages / zero overlap vs API 95 on-sale（round 93，commit 3b09afb）
- Mid-day emoji/theme status re-check：unchanged（round 102）

##  Docs（user-facing adversarial passes）
- Kill card + brief：figure corrections（Gumroad counts rounds 75/88/89/90）、script clean（rounds 80–81）、tables consistent、append-start reconciled with timeline（round 86）
- January timeline：weekly cadence row fixed（Mondays 04/11/18/25，round 83，commit 2782d58）
- Send kit：simplified-glyph slip fixed + scope-PDF page count corrected（round 84，commit a279580）
- Prospect list：figures + gates consistent（round 85）
- Substack draft：friend-add phrasing + link caveat（round 87，commit 373da5b）；caveat corrected round 88（9100a5a）
- Runbook：W53 append start reconciled（round 86，commit 0474ab1）

##  Scripts / guards / schedulers
- kill-precheck + weekly-revenue-track overwrite guards：exit 2 regression-tested（rounds 42–43、82）
- Weekly cron MISSING found + restored（round 98，commit 6d94505）；wrong target（legacy weekly-track.sh wrapper）found via dry-run（round 99）：W52 overwritten→restored from 6d94505，cron repointed to guarded python（commit 14611e0）；interpreter（round 101）+ flock（round 107）verified
- DSH schedules：sweep 12/27 09:00 + kaigong 2027-02-15 active；sweep prompt untouched by design（round 9 doctrine）

##  Links / assets / procedure
- Outbound URLs：Gumroad B2B both 200（round 88）；LINE shop author 6564520 200 + title Massor（round 92）
- CNY zips：unzip -t（round 69）+ sha256 baseline + twin identity（rounds 111–112，commit e42b8a2）；DRAFT_UPLOAD.md content scan clean（round 114）；brief cross-refs（round 113，commit d59bb36）
- Clip assets：24 mp4 / 26 MB on disk（round 110）
- Ledger JSON integrity：all 6 files parse（round 103）

##  Security / exposure
- Credential rotation flag in STATUS（round 40 closure；IG password+TOTP、Bluesky）
- Login helper 0.0.0.0:6868 observation（round 97，commit 7455122）；exposure scope measured LAN+tailnet+docker, no public（round 105，commit e2c42ce）；user decision pending

##  Standing dead ends（do not retry）
DDG html CAPTCHA；LINE STORE web search 400（app-only）；Gumroad Basic-auth 401（token path works）；Ko-fi 403 to bots；X 402；FB no pages_manage_posts；IG no business link；Threads not enabled；Bluesky stale；Mastodon disabled。

Built by @slashman413 · [Kofi](https://ko-fi.com/ytstories0413)