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

## Step 3.5 — Launch-day social push (12/10, only after both sets on_sale)

Gate: fire the copies below only after Step 1 confirms `49653803` + `49658001`
are `on_sale`. Format follows `sticker-sales-playbook.md` §二 P1 (聊天情境示範,
連結放首則留言, 每週 3–5 支節奏中插這 2 支)。

### TikTok / Shorts 01 — 24-pack（NT$72）

- **格式**：前 1.5s 跨年倒數對話開頭（LINE 對話視窗錄製）→ 極光小 polar bear
  貼圖連發瞬間（APNG 動態版，slots 08/09/14 挑 2 張）→ 結尾 0.5s 角色定格 +
  包名「跨年極光熊 24 張套組」。
- **標題**：`跨年倒數還沒想好回什麼？這隻熊幫你說完了 🐻‍❄️ #LINE貼圖 #跨年 #極光熊`
- **首則留言**：`完整版 24 張（含動態）LINE 貼圖商店：store.line.me/stickershop/author/6564520`
- **hashtag 組**：`#LINE貼圖 #LINE表情貼圖 #跨年貼圖 #跨年倒數 #極光熊 #原創角色`

### TikTok / Shorts 02 — 8-mini（NT$30）

- **格式**：同一支素材拆短版（15s）：1 則「跨年快樂」對話 → 8 張 mini 一次
  全彈出 → 定格 +「mini 8 張 NT$30」。
- **標題**：`NT$30 跨年限定 mini 🎉 8 張夠用又不貴 #LINE貼圖 #跨年限定`
- **首則留言**：同上商店連結。
- **重發規則**：12/12 前對 Top 1 影片改標題重發一次（playbook §P1 二次推薦）。

### LINE OA 貼文（P2 開號後第一篇；0 好友期先存草稿）

```
【跨年限時上線】極光小跨年套組 🐻‍❄️
・24 張完整套組 NT$72（含 5 張動態貼圖）
・8 張 mini 套組 NT$30
12/10 起 LINE 貼圖商店可取得，加好友送 8 張入門包（P2 特典）。
商店連結：store.line.me/stickershop/author/6564520
```

### 小紅書（RED）貼文草稿

- 圖：極光熊主圖（1024×864 重做版）+ 3 聯情境圖 + 動態 GIF 截 3 幀。
- 文：`跨年聊天不知道回什麼🫣 自己做了一組極光小跨年貼圖，LINE 商店上架了。
  24 張 NT$72、mini 8 張 NT$30，裡面有 5 張是會動的動態貼圖。
  搜尋「LINE 貼圖商店」→ 作者 6564520 就能找到。#LINE貼圖 #跨年 #原創貼圖`

### 店鋪內文案（LINE 創作者後台 desc，若需補）

- 24-pack：`跨年夜的極光小熊 🐻‍❄️ 倒數、祝福、撒花、撒冷，24 張情境貼圖把
  跨年聊天一次包辦；其中 5 張動態版會在對話裡自己動起來。`
- mini：`不想花太多、只要夠用？8 張跨年限定 mini，NT$30 拿滿新年必備表情。`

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
