# 每週數位商品收入報告

## 2026-W50 (2026-12-07 - 2026-12-13)
**報告日期:** 2026-12-07（預設，W50 rollup 定稿）
**資料來源:** LINE Creators API sweep（cookie 檔）／Gumroad API（slashmaster6）／marketing-assets 追蹤表

> 本檔為預建骨架；由 W50 rollup 排程（12/07 09:00+08）定稿，以當週 sweep / earnings probe 實測值更新。
> 前週（W49）基線：68 組在架、62 組銷售中；**LINE 實際銷售並非 0** — 最後一次 live 讀取（11/30 13:34+08，cowork task e69164b1）：MTD **¥723 ≈ NT$149.46**（FX 0.206718），頂組：北極熊秀秀・療癒拍拍抱抱動起來（48780691）¥389、小鯨魚泡泡動態語音 ¥186；特輯 824（12/13 截止）4 組已入、特輯 841（2027/1/8 截止）1 組；sends/usage 全 0（異常待查）。完整數字見 `data/line-revenue-snapshot-2026-11-30.json`。Gumroad 0 訂單；B2B 0 成交。
> LINE 該 session 當晚死亡（probe exit 3、端點 500），11/30 15:50+08 起所有 earnings 讀數不可用，重登前 LINE 收入只能引用上列 snapshot。

---

### 春節（CNY）硬期限日曆（本週 + 下週關鍵節點）

| 日期 | 節點 | 狀態 / 備註 |
|------|------|------|
| 12/04 | Kill-criterion 預檢查（總觀看 <5k → 提前復評） | `schedule-7bb349b0` 已排程；執行 `python3 scripts/kill-precheck.py`（exit 0=未觸發 / 1=KILL 或 EARLY RE-EVAL / 2=INCONCLUSIVE）→ 產出 `reports/kill-precheck-2026-12-04.md` |
| 12/06 | B2B 未回覆追一輪（`b2b-chase-1206.md`，MroBoss 第一） | `schedule-a0d4b6a5` 已排程 |
| **12/09** | 春節案最後開案日（1/26 上架還來得及的最後開案日） | MroBoss CNY 案若未開案 → 該家春節案關窗、改排 2 月開工包 |
| 12/10 | 跨年包上架（cowork 產線，排程中） | W49 行動項 |
| **12/12** | 春節貼圖包提案開案硬期限（LINE 審核 1–3 週 → 1/26 上架 → 2/1–5 客戶推送） | `b2b-cny-proposal.md` §2 時程表 |
| 12/13 | 硬期限結案執行：無回覆 prospect → `no_reply_cny_closed` + reschedule 2 月開工包 slot | `schedule-a28cc14f` 已排程（12/13 09:00+08） |
| 12/29 | 跨年免費包上架（LINE 目錄長尾槓桿） | cowork 產線 |

---

### 財務摘要（W50 定稿時更新）

| 指標 | 數值 |
|------|------|
| LINE 貼圖月收入 | 最後 live 讀取（11/30 13:34）MTD ¥723 ≈ NT$149；session 死亡中，定稿時以重登後 probe 補齊 |
| LINE 收入 API 實測 | 11/30 15:50 起 session-dead（全端點 500）→ 定稿前重登；參考 `data/line-revenue-snapshot-2026-11-30.json`＋`data/line-earnings.json` |
| Gumroad 月收入 | $0.00（SKU 仍待用戶手動登記 3 支：$9.50/$7.50/$16） |
| B2B 委案 | 0（春節案管道：MroBoss 主目標、12CM / DogCat Star / Digital Origin / Sky Digital 備援） |
| 目標 Mix（30k 月收） | LINE ~NT$15k + Gumroad ~NT$7k + B2B ~NT$7k（M3 = 春節檔 12/29 週） |

---

### KPI 對照（plan §8）

| KPI | W49 基線 | W50 目標 | 實測（定稿填） |
|------|------|------|------|
| 在架貼圖組數 | 68 | 70+（12/01 sweep 實測 71 組：原「2 包待補傳」cream-otter-0001→49544326 / peach-bunny-1203→49590108 經核實**原已上傳成功**（rc=5 為假陰性，佇列 0 包）＋新增 49623558 / 49641309 / 49649598） | |
| 月產能 | ~5 組/月 | 8–10 組/月（跨年包 + 免費包 + 表情回應包） | |
| OA 好友 | 0 | 500 目標推進中 | |
| 短影片週觀看 | 0（Day-1 11/29 起） | 20k 目標；12/04 預檢 <5k 即觸發復評 | |
| B2B 發出 / 成交 | 0 / 0 | 5 發 + 12/06 追一輪 → 春節案 ≥1 開案（12/12 前） | |
| 月收入 | NT$149（LINE 實測 11/30） | NT$1k–2k（M2 下沿）→ NT$8k–15k（M3 春節檔） | |

---

### 待辦接棒（自 W49 未結項）

- [x] 用戶：重登 LINE Creators（12/01 已於 `:6868` 完成，cookie 檔 live）→ 佇列補傳已取消（12/01 sweep 確認原 2 包已 live、0 包待補傳）＋ earnings ingest 完成（probe exit 0 → `line_earnings` 已入帳 `data/revenue.json`）（runbook：`research/cookie-refresh-runbook.md`）
- [ ] 用戶：登記 Gumroad 3 SKU（`marketing-assets/gumroad-sticker-skus.md`）
- [ ] 用戶：5 封 B2B 首發（queue #1–5）→ 12/06 未回覆追一輪（`marketing-assets/b2b-chase-1206.md`）
- [ ] 用戶：Day-1/Day-2 clips（01–06）TikTok + Shorts 發布、總觀看寫入 `data/clip-views.json`
- [ ] 用戶：LINE 後台完成 49558286 / 49541865 家族 billing 設置確認
- [ ] 產線：跨年包 12/10、跨年免費包 12/29（cowork，spec：`production/pack-specs/nye-2026-pack-spec.md`、`production/pack-specs/free-pack-spec.md`）
- [ ] 產線：表情回應短文案包（playbook §4 L2，9.4M MAU 表情回應窗口；spec：`production/pack-specs/reply-pack-spec.md`）

---

Built by @slashman413 · [Kofi](https://ko-fi.com/ytstories0413)
