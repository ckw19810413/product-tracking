# 每週數位商品收入報告

## 2026-W50 (2026-12-07 - 2026-12-13)
**報告日期:** 2026-12-07（預設，W50 rollup 定稿）
**資料來源:** LINE Creators API sweep（cookie 檔）／Gumroad API（slashmaster6）／marketing-assets 追蹤表

> 本檔為預建骨架；由 W50 rollup 排程（12/07 09:00+08）定稿，以當週 sweep / earnings probe 實測值更新。
> 前週（W49）基線：68 組在架、62 組銷售中；**LINE 實際銷售並非 0** — 最後一次 live 讀取（11/30 13:34+08，cowork task e69164b1）：MTD **¥723 ≈ NT$149.46**（FX 0.206718），頂組：北極熊秀秀・療癒拍拍抱抱動起來（48780691）¥389、小鯨魚泡泡動態語音 ¥186；特輯 824（12/13 截止）4 組已入、特輯 841（2027/1/8 截止）1 組；sends/usage 全 0（異常待查）。完整數字見 `data/line-revenue-snapshot-2026-11-30.json`。Gumroad 0 訂單；B2B 0 成交。
> LINE 該 session 當晚死亡（probe exit 3、端點 500），11/30 15:50+08 起所有 earnings 讀數不可用，重登前 LINE 收入只能引用上列 snapshot。

> **[12/05 預填註記]** 12/05 04:57 UTC earnings probe 仍 `session_dead`（exit 3）— 重登阻塞於用戶 QR scan（`:6868` login 服務 WAITING_SCAN，cookie watcher 4h deadline ~22:26）。W50 定稿前若仍 dead，LINE 收入段只能引用 11/30 snapshot + `data/line-earnings.json` 最後好讀數。

---

### 春節（CNY）硬期限日曆（本週 + 下週關鍵節點）

| 日期 | 節點 | 狀態 / 備註 |
|------|------|------|
| 12/04 | Kill-criterion 預檢查（總觀看 <5k → 提前復評） | ✅ 已完成：`reports/kill-precheck-2026-12-04.md` — **EARLY RE-EVAL 已觸發**（clip views 0 < 5k 閾值；12/05 條目 total:0 為 agent-recorded、非用戶確認）→ 決策日 12/07，full check 12/27 |
| 12/06 | B2B 未回覆追一輪（`b2b-chase-1206.md`，MroBoss 第一） | `schedule-a0d4b6a5` 已排程 |
| **12/09** | 春節案最後開案日（1/26 上架還來得及的最後開案日） | MroBoss CNY 案若未開案 → 該家春節案關窗、改排 2 月開工包 |
| 12/10 | 跨年包上架（cowork 產線，排程中） | 已提交：49653803（24 貼 NT$72 檔）＋49658001（mini 8 貼 NT$30 付費檔，12/01 rc=0）；runbook `marketing-assets/nye-pack-launch-runbook.md` 12/10–15 已含 pre-built 復原 spec（`--spec` 檔 + zip sha256 校驗）；定稿時確認兩組 on_sale + billing 檔位設定 |
| **12/12** | 春節貼圖包提案開案硬期限（LINE 審核 1–3 週 → 1/26 上架 → 2/1–5 客戶推送） | `b2b-cny-proposal.md` §2 時程表 |
| 12/13 | 硬期限結案執行：無回覆 prospect → `no_reply_cny_closed` + reschedule 2 月開工包 slot | `schedule-a28cc14f` 已排程（12/13 09:00+08） |
| 12/29 | 跨年免費包上架（LINE 目錄長尾槓桿） | cowork 產線 |

---

### 財務摘要（W50 定稿時更新）

| 指標 | 數值 |
|------|------|
| LINE 貼圖月收入 | 最後 live 讀取（11/30 13:34）MTD ¥723 ≈ NT$149；**12/05 probe 仍 session_dead**，定稿時以重登後 probe 補齊 |
| LINE 收入 API 實測 | 11/30 15:50 起 session-dead；12/05 04:57 UTC probe exit 3 再確認 → 定稿前重登；參考 `data/line-revenue-snapshot-2026-11-30.json`＋`data/line-earnings.json` |
| Gumroad 月收入 | $0.00（11/30 API：9 live 產品 0 訂單；SKU 仍待用戶手動登記 3 支：$9.50/$7.50/$16，`marketing-assets/gumroad-sticker-skus.md`） |
| B2B 委案 | 0（春節案管道：MroBoss 主目標、12CM / DogCat Star / Digital Origin / Sky Digital 備援；kit 送件就緒，5 發待用戶執行） |
| 目標 Mix（30k 月收） | LINE ~NT$15k + Gumroad ~NT$7k + B2B ~NT$7k（M3 = 春節檔 12/29 週） |

### B2B 追發紀錄（12/06 schedule-a0d4b6a5）

| 日期 | prospect | channel | status | 備註 |
|------|----------|---------|--------|------|
| 12/06 | MroBoss 寵物好事（#4，主目標） | LINE OA / 官網表單 | no_reply | 首發尚未由用戶送出（W50「5 發待用戶執行」）；追訊文案 + 12/12 硬期限行已備於 `b2b-chase-1206.md`，同 case 回覆、不新開 |
| 12/06 | 12CM 睿鼎數位（#5） | Email / LINE 表單 | no_reply | 同上；12/09 後春節案即關窗 |
| 12/06 | 汪喵星球 DogCat Star（#3） | LINE OA 客服 / IG DM | no_reply | 春節抽獎活動配會員限定貼圖角度 |
| 12/06 | 美勢科技 Digital Origin（#1） | Email（business@digitalorigin.tw／表單） | no_reply | 代營運加購 pitch |
| 12/06 | Sky Digital（#2，同 #1 文案） | Email 官網表單 | no_reply | 代營運加購 pitch |

> 判定：5 家皆無回覆（`data/revenue.json` 無 `b2b_commissions` 條目；週報／chat 無回覆紀錄）。因首發 5 封截至 W50 仍未由用戶實際發出，12/06 動作＝把「原文 + 一列期限行」併為一次發出（MroBoss 第一）；若某家已先發過，則僅回貼同一 thread 的期限行。12/12 仍無回覆 → 標記 `no_reply_cny_closed`、改排 2 月「開工包」檔期（SOP §4）。
> IP 衛生：本輪文案已將在架數由 68/62 更新為 **83 組在架／74 組銷售中**（12/06 sweep），持續不引用銷量。

---

### 本週產線執行紀錄（W50 期間）

| 日期 | Run / Set | 結果 |
|------|-----------|------|
| 12/01 | 49641309 — sleepy-bear-toast（00:31） | rc=0 submitted_for_review |
| 12/01 | 49653803 — polar-bear-xiuxiu-nye 24 貼（idx-12，11:43） | rc=0；zip 2,067,957 B（26 png）已驗證；復原 spec 預建 |
| 12/01 | 49653975 — office-capybara-reply（11:49） | rc=0 submitted_for_review（表情回應包，9.4M MAU 窗口） |
| 12/01 | 49655160 — felt-hedgehog-cozy（12:32） | rc=0 submitted_for_review |
| 12/01 | 49658001 — polar-bear-xiuxiu-nye-mini 8 貼（idx-14，14:26） | rc=0；CEO 裁決 mini = PAID NT$30（免費層計劃 VOID） |
| 12/01 | 免費包 rc=5 ×2 | TRANSIENT（假陰性已核實：原包已 live）；`-1238` zip 僅作復原來源 |
| 12/04 | 49761959 — mochi-shiba-daily 40 貼（idx-0） | rc=0 submitted_for_review |
| 12/05 | 49778299 — office-capybara-deadpan 40 貼（idx-1，00:19） | rc=0 submitted_for_review |
| 12/05 | felt-tabby idx-2 上傳嘗試 ×2（11:34 felt-tabby-cat-20261205-1120、12:35 -1201） | rc=3 auth_checkpoint_required → 維持 open QR-scan blocker；zip 已建（3,633,929 B, sha256 `6f4182153c3c0f75…`）待 cookie live 後重傳；舊 cookie 失敗無副作用、rotation 不前進 |

Ledger 現況（`data/revenue.json`，12/05 10:10）：40 組追蹤 — 17 on_sale / 5 in_review / 18 pending（11 組 12/05 起 seed 自 runs.jsonl，forward-only 保守掛 pending）。

---

### KPI 對照（plan §8）

| KPI | W49 基線 | W50 目標 | 實測（定稿填） |
|------|------|------|------|
| 在架貼圖組數 | 68 | 70+（12/01 sweep 實測 71 組：原「2 包待補傳」cream-otter-0001→49544326 / peach-bunny-1203→49590108 經核實**原已上傳成功**（rc=5 為假陰性，佇列 0 包）＋新增 49623558 / 49641309 / 49649598） | 定稿時以 12/07 sweep 更新 |
| 月產能 | ~5 組/月 | 8–10 組/月（跨年包 + 免費包 + 表情回應包） | 12/01–12/05 已提 7 組：49641309 / 49653803 / 49653975 / 49655160 / 49658001 / 49761959 / 49778299（全部 submitted_for_review）＋ felt-tabby idx-2 待 cookie 解鎖 |
| OA 好友 | 0 | 500 目標推進中 | 用戶未回報 |
| 短影片週觀看 | 0（Day-1 11/29 起） | 20k 目標；12/04 預檢 <5k 即觸發復評 | 12/04 預檢：total=0（agent-recorded）→ EARLY RE-EVAL；用戶 12/07 回報 TikTok/Shorts 總觀看後 `apply-clip-views.py` + kill 復評決策 |
| B2B 發出 / 成交 | 0 / 0 | 5 發 + 12/06 追一輪 → 春節案 ≥1 開案（12/12 前） | 12/06 追發 auto-fire；12/09 最後開案日 |
| 月收入 | NT$149（LINE 實測 11/30） | NT$1k–2k（M2 下沿）→ NT$8k–15k（M3 春節檔） | 定稿時以 earnings probe 補齊 |

---

### Kill-criterion 狀態（W50 定稿必填）

- 12/04 pre-check：**EARLY RE-EVAL 已觸發**（`reports/kill-precheck-2026-12-04.md`；clip views <5k 一側滿足，sales <10 一側亦滿足 0 筆）
- 12/07 決策路徑：用戶回報 TikTok/Shorts 總觀看 → `python3 scripts/apply-clip-views.py <total> --tiktok N --shorts N --check-date 2026-12-07`（**必帶 `--check-date`**，否則預設沿用 12/04 在案日）→ verdict 寫回 `reports/kill-precheck-2026-12-07.md`（exit 0=未觸發 / 1=KILL 或 EARLY RE-EVAL / 2=INCONCLUSIVE）
- 若 12/07 前用戶未回報觀看（exit 2 = INCONCLUSIVE）：**不 kill**，決策遞延至 12/27 full check；維持 clips 發布節奏，12/07 定稿時註明「INCONCLUSIVE — no user-reported views by 12/07, decision deferred to 12/27」
- 若維持 EARLY RE-EVAL：full check 12/27；若 views ≥5k 且銷售未動：轉「內容驅動」路線（clips 07–12 + 特輯 824 流量）
- 若 KILL：凍結產線 one-shot、保留目錄 70+ 組長尾、B2B 春節案轉純服務線

---

### 待辦接棒（自 W49 未結項）

- [x] 用戶：重登 LINE Creators（12/01 已於 `:6868` 完成，cookie 檔 live）→ 佇列補傳已取消（12/01 sweep 確認原 2 包已 live、0 包待補傳）＋ earnings ingest 完成（probe exit 0 → `line_earnings` 已入帳 `data/revenue.json`）（runbook：`research/cookie-refresh-runbook.md`）
- [ ] 用戶：QR scan `http://localhost:6868/line-login.html`（12/04–12/05 兩次 rc=3 後 cookie 再 stale；watcher 12/05 18:26 重啟、deadline ~22:26）
- [ ] 用戶：登記 Gumroad 3 SKU（`marketing-assets/gumroad-sticker-skus.md`）
- [ ] 用戶：5 封 B2B 首發（queue #1–5）→ 12/06 未回覆追一輪（`marketing-assets/b2b-chase-1206.md`）
- [ ] 用戶：Day-1/Day-2 clips（01–06）TikTok + Shorts 發布、總觀看 12/07 前回報（`data/clip-views.json` + kill 復評硬截止）
- [ ] 用戶：LINE 後台完成 49558286 / 49541865 家族 billing 設置確認
- [ ] 用戶：5 支手動 APNG（procedural backlog）
- [ ] 產線：跨年包 12/10 上架確認（49653803 / 49658001 on_sale + NT$72/NT$30 billing 檔位；順帶在 Product Details 確認 LINE Stickers Premium opt-in（平費制訂閱、非邀約，收入＝訂閱用戶數 ×¥12×發送率，單次購買收入並行保留）；APNG 名額獨立，見 playbook §五.2）；上架後照 runbook Step 3.5 發 social push（TikTok×2＋OA 貼文＋小紅書草稿已預建）；跨年免費包 12/29（cowork，spec：`production/pack-specs/nye-2026-pack-spec.md`、`production/pack-specs/free-pack-spec.md`）
- [ ] 產線：表情回應短文案包（playbook §4 L2，9.4M MAU 表情回應窗口；spec：`production/pack-specs/reply-pack-spec.md`）
- [ ] 環境：還原 `unet/flux1-dev-fp8.safetensors`（~11 GB，HF 401 gated，host 檔已 rename `.corrupt`）後回退 styles.json schnell flip

---

Built by @slashman413 · [Kofi](https://ko-fi.com/ytstories0413)
