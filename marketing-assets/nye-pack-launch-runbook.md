# NYE Pack Production-Window Runbook (12/10–15)

Both polar-bear NYE sets are **already submitted** (12/01); this window is a
confirm → price → 上架 sequence, not a rebuild. No new image generation needed.

## Sets in flight

| Sticker set | Pack | Tier (CEO ruling 12/01, option b) | Submitted | Status (last known) |
|---|---|---|---|---|
| `49653803` | polar-bear-xiuxiu-nye, 24 stickers (APNG slots 08/09/14/19/23) | **NT$72** | 12/01 11:43 | submitted_for_review |
| `49658001` | polar-bear-xiuxiu-nye-mini, 8 stickers | **NT$30** | 12/01 14:26 | submitted_for_review |

> **Superseded plan note:** the earlier pending item "12/12–15 free-pack
> resubmit (re-upload `-1238` zip + set FREE price tier)" is **void**.
> LINE Creators Market does not allow free creator sets (CEO ruling 12/01);
> the 8-sticker mini is a PAID NT$30 tier (`49658001`, already in review).
> The `-1238` free zip is retained as a rejection-recovery source only.

## Step 0 — Liveness gate (prereq for every LINE API call)

```bash
cd github/ckw19810413/product-tracking
python3 scripts/line-earnings-probe.py      # exit 0 = LIVE, 2 = operational, 3 = session DEAD
```

- Cookie file `~/.priv/line_creators_cookies.json` is the sole auth source
  (do not print values, do not open creator.line.me in a browser session).
- If exit 3: user scans QR at `http://localhost:6868/line-login.html`
  (auto-saves fresh cookies on scan). The 12/05 felt-tabby watcher
  (`auth_retry_felt_tabby.py`) also polls this file — any refresh unblocks both.

## Step 1 — 12/09–12/10 status check

```bash
python3 ~/.cowork/line-sticker/post_upload_finalize.py
```

Runs liveness → sticker sweep → ledger diff (forward-only status updates) →
`data/revenue.json` write + git commit/push. Confirms
`49653803` + `49658001` (and capybara `49761959` + `49778299`) moving
in_review → on_sale. The daily sweep schedule (`99db8e09`, 09:00+08) covers
this too; manual run just forces it earlier.

If still `in_review` on 12/09: hold 上架, re-check 12/10, hard re-check 12/15
(window end). LINE review of new-creator packs has been 2–6 days historically.

## Step 2 — Billing tiers (user-side, LINE dashboard)

Pipeline has **no price flag** — tiers are set post-submission in
creator.line.me billing:

- `49653803` (24-pack) → **NT$72** tier
- `49658001` (8-mini) → **NT$30** tier

Cross-list each set's pack page linking to the other (mini note says so).

## Step 3 — 12/10 上架

- Publish both sets once `on_sale` + tier set.
- APNG slots 08/09/14/19/23: submit `outputs/dynamic/` as a **separate
  animated-sticker product** in the dashboard (per idx-12 rotation note).

## Step 4 — Rejection recovery (only if a set gets rejected)

The 12/01 original spec files were overwritten by the 12/05 felt-tabby build;
rebuild the spec JSON from `configs/theme_rotation.json` (idx 12 / idx 14
entries carry `title_zh/en`, `desc_zh/en`, `count`, categories):

```bash
# spec = {"pack_id", "stickers" (from zip listing), "title_zh", "title_en", "desc_zh", "desc_en"}
python3 /home/wayne/workspace/forgejo/wayne/line-sticker-workflow/scripts/upload_line_creators.py \
  --zip ~/.cowork/artifacts/build/polar-bear-xiuxiu-nye-20261201-1134.zip \
  --spec <rebuilt-spec>.json --prompt-manifest <manifest>.json \
  --mode submit --style-category 1 --character-category 13 \
  --cookies ~/.priv/line_creators_cookies.json
```

- 24-pack zip: `~/.cowork/artifacts/build/polar-bear-xiuxiu-nye-20261201-1134.zip`
  (2,067,957 B, sha256 `797f84a2b8e8ef6a…`, verified OK 12/05 18:12)
- Mini zip: `~/.cowork/artifacts/build/polar-bear-xiuxiu-nye-mini-20261201-1425.zip`
  (689,111 B, sha256 `7b1d9835eeeb60f8…`, verified OK 12/05 18:12)
- **Pre-built recovery specs** (12/05, verified): machine-local
  `~/.cowork/artifacts/recovery-specs/<pack_id>.spec.json` — one per zip,
  fields `{pack_id, stickers[], title_zh/en, desc_zh/en, style_category: "1",
  character_category: "13"}`. Pass as `--spec`; only the audit manifest still
  needs rebuilding if the pack's original was lost.
- **Audit manifest also must exist** (hard check, rc=2 if missing). Only the
  felt-tabby manifest (`~/.cowork/artifacts/build/audit/prompt_manifest.json`)
  survives; rebuild per rejected pack from the schema above:
  `{pack_id, generated_at_utc, ai_generated_disclosure_required: true,
  compliance_violations: [], comfyui_url, items[]}` with one item per sticker
  slot (`id`, `text`, `category`, `raw_path`, `seed`, `model_preset`, `model`,
  `loras`). Pass via `--prompt-manifest`.
- Liveness gate (Step 0) before any re-upload. rc=3 = dead session → QR scan.
- Known-good rc semantics: 0 = submitted, 3 = auth checkpoint, 5 = transient
  upload failure (retry; the 12/01 `rc=5`×2 on the free zip was transient —
  same content succeeded as the mini 20 min later).

## Step 5 — Ledger close-out

After 上架, run `post_upload_finalize.py` once more (forward-only diff keeps
revenue.json consistent) and confirm `data/line-earnings.json` shows live
sales on the two set IDs once LINE payouts land.

## User-side blockers for this window

1. QR scan at `:6868` when a probe returns session DEAD (12/04 cookie is stale).
2. Set NT$72 / NT$30 tiers in the LINE billing dashboard.
3. Confirm 12/10 上架 in the dashboard after `on_sale`.
