# NYE Polar-Bear Pack — Re-Recovery Artifacts

Prebuilt, offline-ready recovery package for `polar-bear-xiuxiu-nye-20261201-1134`
(北極熊休休 跨年 24-pack, NT$72 tier, submitted 12/05, currently in review).

## Trigger (do NOT activate earlier)

Activate this pipeline **only** on:

- `49653803` (or any NYE set) reaching **2 consecutive LIVE sweeps at `in_review_1`** — the 12/16 sweep is
  the 3rd consecutive live sweep (12/13 + 12/15 already recorded), OR
- explicit **rejection** of the NYE set by LINE.

Until then, keep the set in review; do not re-submit.

## Contents

| File | What it is |
|---|---|
| `polar-bear-xiuxiu-nye-20261201-1134.manifest.json` | Reconstructed 24-item audit manifest (`reconstructed: true`; original audit manifest lost 12/05 — only the felt-tabby manifest survived under `build/audit/`). Texts from the authoritative 文案表 in `production/pack-specs/nye-2026-pack-spec.md`; model preset `flux-schnell` + storybook/watercolor LoRAs; seeds are deterministic reconstructions (420001 + idx−1), not the originals. |
| `dynamic/polar-bear-xiuxiu-nye-20261201-1134-dynamic.spec.json` | 24-sticker spec (dict items incl. per-sticker text + 5 motion_prompts) with `dynamic: {backend: procedural, ids: [08,09,14,19,23]}` + character description from theme idx 12. Also a valid upload `--spec` (carries pack_id, titles, desc_zh/en). |
| `dynamic/apng/08,09,14,19,23.png` | 5 prebuilt procedural APNGs (squash-and-stretch bounce; no GPU/ComfyUI needed). Verified 12 frames, 2 loops, 3840 ms total, 186–295 KB each — all pass `check_line_apng` (≤320×270, 5–20 frames, ≤4 s, ≤300 KB). |
| `dynamic/dynamic_manifest.json` | Generator manifest: backend=procedural, seeds 730008/730009/730014/730019/730023, per-item apng_check ok. |

### Notes

- The pack spec header says “含 6 張 APNG” — **typo**; the authoritative `dynamic.ids` has 5 slots
  (08 跨年成功 / 09 新年快樂 / 14 收紅包 / 19 好緊張 / 23 煙花綻放).
- The 12/05 submission shipped **static** fallbacks at all slots, including these 5 APNG slots
  (verified: 08.png/24.png in the zip contain zero `fcTL` APNG frames). The animated sub-product
  has never been submitted.
- APNG source frames: `~/.cowork/artifacts/build/polar-bear-xiuxiu-nye-20261201-1134.zip` (26 files).
  `~/.cowork/artifacts/build/raw/` holds felt-tabby survivors — **not** polar-bear; never use it.
- Procedural APNGs are generic squash-and-stretch (Pillow + system ffmpeg, offline). For higher-quality
  motion, re-run with `--backend minimax_h3` when ComfyUI `:8189` + RAM gate allow; the spec already
  carries per-slot `motion_prompt` for that path.

## Runbook

### 1. Re-submit the 24-pack (after trigger fires)

```bash
python3 /home/wayne/workspace/forgejo/wayne/line-sticker-workflow/scripts/upload_line_creators.py \
  --zip ~/.cowork/artifacts/build/polar-bear-xiuxiu-nye-20261201-1134.zip \
  --spec /home/wayne/workspace/github/ckw19810413/product-tracking/production/nye-recovery/dynamic/polar-bear-xiuxiu-nye-20261201-1134-dynamic.spec.json \
  --prompt-manifest /home/wayne/workspace/github/ckw19810413/product-tracking/production/nye-recovery/polar-bear-xiuxiu-nye-20261201-1134.manifest.json \
  --mode submit --style-category 1 --character-category 13 \
  --cookies ~/.priv/line_creators_cookies.json
```

Exit-code semantics: `0` = submitted; `3` = auth checkpoint — cookies expired, user must re-login at
`http://localhost:6868/line-login.html` (never open creator.line.me in a browser, never print cookie
values); `5` = transient upload failure — safe to retry.

Pre-check before running: `python3 /home/wayne/workspace/forgejo/wayne/line-sticker-workflow/scripts/line-earnings-probe.py`
must exit 0 (`session live`); exit 3 = dead session → same re-login step.

### 2. Submit the 5 APNG slots (manual dashboard)

LINE has no public API for replacing stickers in an existing pack:

1. Dashboard → set in question → replace slots 08/09/14/19/23 with `dynamic/apng/{08,09,14,19,23}.png`.
2. Re-submit for review.
3. After live, add to `data/revenue.json` notes only — the uploader does not touch APNG slots.

### 3. Post-live bookkeeping

- Sweep diff (`{id: (confirmationStatus, title)}` full dump vs `data/revenue.json`), update ledger.
- `line_sales_total` (NT$149.46 cumulative as of 12/15) remains the authoritative LINE earnings figure
  (API yields no revenue stream; last known revenue ¥723 on 11/30).
- Kill-criterion check stays scheduled 12/27 (<10 sales/4wk AND <5k cumulative clip views → reconsider;
  clip views still 0 as of 12/15).
