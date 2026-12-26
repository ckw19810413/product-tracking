# LINE Creators Market — earnings/sales API recon

Reverse-engineered from creator.line.me webpack bundles (static analysis, 2026-11-29).
Auth: cookie-only (session cookies from `~/.priv/line_creators_cookies.json`, 18 cookies),
full Chrome UA + `Referer: https://creator.line.me/`. Every response is JSONP-wrapped:
strip leading `)]}',\n` (6 chars) before JSON-parsing.

## Endpoints (sellerToken = `W92XqLPqBOQfJ2Ro`)

| Method | Path (after /my/{sellerToken}) | Notes |
|---|---|---|
| GET | `/api/v2/payment_request` | Base payment-request state. No query params. **This seller (12/01): 404 `not_available` — v2 payment family unavailable for this account, not an error.** |
| GET | `/api/v2/payment_request/requested_history` | Query: `page` (paged history of requested payouts). **This seller (12/01): 404 `not_available`.** |
| GET | `/api/v2/payment_request/revenue_share_history` | Query: `page` (paged revenue-share history — the real earnings data). Cache key `"revenue-share-history"`. **This seller (12/01): 404 `not_available`.** |
| GET | `/api/v2/payment_request/reapplication` | Query params present (reapply-eligibility). **This seller (12/01): 404 `not_available`.** |
| POST | `/api/v2/payment_request/reapplication` | Body: reapplication payload. **This seller (12/01): 404 `not_available`.** |
| POST | `/api/v2/payment_request/request_payout` | Body: payout request. **This seller (12/01): 404 `not_available`.** |
| GET | `/api/v2/seller` | Seller detail. Cache key `["seller-detail-v2"]`. Flaky 500s observed 12/01 = transient backend flake, **NOT** session death. |
| GET | `/api/payment_request` (v1, **seller-prefixed**: `/my/{sellerToken}/api/payment_request`) | Returns `{seller: {currentAccount, hasFailedRequest}}` — account/billing health. **This is the working endpoint (12/01: 200 JSON).** Bare `/api/payment_request` without the `/my/{sellerToken}/` prefix 404s — the client factory always prefixes it. |

Sticker list (already in sweep): `GET /api/v2/sticker?page=N&limit=100`.

## Where these came from (chunk map)

- `lazy/7116.5b64c738.js`: module 4309 → `GET /my/{sellerToken}/api/v2/payment_request`;
  module 7116-internal → `requested_history` with `query:{page:toValue(e)}`,
  React-Query keys `["payment-request","requested-history",e]`.
- `lazy/5178.72625b0b.js`: `revenue_share_history` (`["payment-request","revenue-share-history",e]`,
  same `page` query, `keepPreviousData`), POST `reapplication` (invalidates
  `["payment-request","requested-history"]` + `["payment-request"]`), `request_payout`,
  and module 45636 → `GET /my/${oJ()}/api/v2/seller` (cache key `["seller-detail-v2"]`).
- `js/chunk-common-03f41204.1c263fcf.js`: module 45636 (v2 seller, via `Ay` client),
  and v1 `Ay("GET","api/payment_request")` feeding Vuex `{currentAccount, hasFailedRequest}`.

Client plumbing: `Vg` (GET) / `$P` (POST) in module 42425 wrap module 13174's `Ay` factory
(base URL `creator.line.me`, relative paths get `/my/{sellerToken}/` prefixed); a response
interceptor strips the `)]}',` JSONP guard and a request interceptor injects CSRF token for
POST/PUT. `sellerToken` resolves via `JU()`/`oJ()`.

## Probe status (2026-11-29 ~22:35 +08)

Cookie file mtime 2026-11-28 23:55; last confirmed live 2026-11-29 ~17:40 +08 (sticker sweep).
After ~5h the session expired:

- v1 paths (`/api/payment_request`, `/api/account/has_personal_account`, `/api/seller/unread_count`)
  → HTTP 200 serving the **LINE login page** HTML (session redirect, not JSON).
- v2 paths (`/api/v2/sticker`, `/api/v2/seller`, `/api/v2/payment_request*`) →
  HTTP 404/500 `{"error":"Internal server error"}` (session-dead variants).

So live verification of the payment_request family is **blocked on a cookie refresh**
(re-login via `http://localhost:6868/line-login.html`). After refresh, probe in this order:
`/api/v2/seller` → `/api/v2/payment_request` → `revenue_share_history?page=1` →
`requested_history?page=1` → v1 `/api/payment_request`. Record shapes in this file;
if 200, wire into daily sweep (schedule-99db8e09) logging to `data/line-earnings.json`.

### RESOLVED 2026-12-01 (cookie re-login done; session confirmed live)
- Liveness rule (binding): judge the session **only** on the **v1 seller-prefixed**
  `/my/{sellerToken}/api/payment_request` — 200 JSON = LIVE; 200 serving the LINE login
  HTML = DEAD; 404 / 500 = INCONCLUSIVE (record state, never gate the run on it).
- 12/01 probe: v1 seller-prefixed `/api/payment_request` → 200 JSON ⇒ **LIVE**.
  The bare `/api/payment_request` (no `/my/{sellerToken}/` prefix) → 404 (URL error, not a
  missing endpoint). The v2 `/api/v2/seller` 500s and the v2 payment-family 404s are
  transient / account-level `not_available`, **not** session death.
- Consequence: `probe_history()` is 404/500-tolerant (returns `{"state":"not_available"}`),
  `is_session_dead` matches HTML login pages only, `liveness_check` uses v1. The probe exits 0
  on a live session even when the v2 family flakes (v2 states recorded, not gating).

## Sweep job wiring

`sched-schedule-99db8e09` (daily LINE sweep) step 7 added: earnings sweep —
GET `revenue_share_history` + `requested_history` (follow `page` until empty),
base `/payment_request` for account health; strip JSONP guard; append new rows to
`data/line-earnings.json`; report delta vs previous day to user.

Executable probe: `scripts/line-earnings-probe.py` (2026-11-30 pre-staged).
One command after a cookie refresh: `python3 scripts/line-earnings-probe.py`
(exits 0 live / 2 operational error / 3 session-dead; writes `data/line-earnings.json`,
preserves last-known-good payloads on failure; `--max-pages N` controls history paging).
Verified session-dead path on 2026-11-29 (cookie mtime 11-28 → HTTP 500 signature, exit 3).

Post-capture ingest: `scripts/line-earnings-ingest.py` (2026-11-30).
Reads `data/line-earnings.json`; if the latest probe record is live it merges a
`line_earnings` entry into `data/revenue.json` (raw payloads captured verbatim +
pattern-matched summary: total_revenue / available_amount / currency / threshold /
status / units / period), atomic write, all existing ledger keys preserved.
Exit 0 ingested / 2 bad input / 3 probe record not live (re-login + re-probe first).
`--dry-run` prints the would-be summary without touching the ledger.

## Standing constraints

- Ledger `data/revenue.json` keys = `str(id)`, enum `on_sale | in_review | pending`.
- Copy claims only "71 組在架、64 組銷售中、LINE 特輯參與"（12/01 sweep 71 sets / 64 ready_for_sale）.
  實測 sales 並非全 0：最後 live 讀取（11/30 13:34+08）MTD ¥723 ≈ NT$149（見 `data/line-revenue-snapshot-2026-11-30.json`），可引用。
- JPY payout threshold > ¥1,000, ~90-day settlement lag, TW net ≈ 35% pre-tax.

## Server-rendered revenue page (discovered 2026-12-26, round 6)

The v2 payout-history family (`/api/v2/payment_request*`) 404s on this seller until a payout
request exists — that is a *payout* gap, not a *sales* gap. The dashboard page
`https://creator.line.me/my/<SELLER>/payment_request/` server-renders the current sale
period's figures in plain HTML (no JS needed; plain urllib + cookie header suffices):

- `Sale Period  2026.11.01-2026.11.30`
- `Revenue Share  JPY 738`
- `Withholding Tax (20.42%)  JPY 150`
- payout-request threshold: "revenue share exceeds JPY 1,000"; transfers within 90 days
- each sale period closes ~10th of the following month ("total sales calculated between
  the first and tenth of each month, Japan time")

Integration (line-earnings-probe.py, 2026-12-26): `probe_revenue_share_page()` strips HTML
tags (`re.sub(r'<[^>]+>', ' ', body)`) so label/value pairs become whitespace-adjacent —
raw markup puts them in separate table cells (`Revenue Share</td><td>JPY&nbsp;738`), and
entities arrive as `&nbsp`/`&nbsp;` variants (regex allows both). Recorded as additive
endpoint entry `endpoints.revenue_share_page` (state measured/not_present/session_dead/
error); top-level `status` and liveness contract unchanged, kill-precheck sales-count
input untouched. Session-dead detection on this page uses login-form markers
(`_looks_like_login_page`), NOT `is_session_dead()` — the page is legitimately HTML on a
live session.

Measured 2026-12-26: Nov 2026 period share JPY 738 / tax 150 / threshold 1,000 (not met).
Cross-check: JPY 738 ≈ NT$152–156 vs the one-off 11/30 dashboard read of cumulative
NT$149.46 — consistent. December 2026 period computes ~2027/01/01–10; re-probe then.
