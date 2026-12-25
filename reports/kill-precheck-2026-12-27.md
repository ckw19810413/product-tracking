# Kill-Criterion Pre-Check — 2026-12-27

**Verdict:** **KILL** — KILL 觸發：4 週銷售 <10 筆 且 clip 觀看 <5k → 重審渠道，轉重 B2B

- Check date: 2026-12-27（launch Day-1 = 2026-11-29，第 29 天）
- Full kill check date (Day-28): 2026-12-27
- Kill criterion: 4 週銷售 <10 筆 **且** clip 觀看 <5,000 → 重審渠道、轉重 B2B
- Pre-check trigger (12/04): 累計 clip 觀看 <5,000 → 提前復評（12/07 已發 EARLY RE-EVAL，見 reports/kill-precheck-2026-12-07.md）
- 本報告 12/25 12:45+08 預製（scripts/kill-precheck.py --date 2026-12-27，exit 1）；12/27 當日如有新數據重跑即可更新

## Data table

| 指標 | 數值 | 來源 |
|---|---|---|
| 累計 clip 觀看 | 0 as of 2026-12-15 | data/clip-views.json |
| Gumroad 銷售 | 0 筆 / $0.00（as of 12/21） | data/gumroad-data.json |
| LINE 銷售 | 無法測量（API 缺口，非 session 問題） | data/line-earnings.json（status: ok） |
| 總銷售 | 0 筆（帳冊可測部分） | 加總 |
| 距 4 週全檢 | 28 / 28 天 | launch 11/29 |

## 數據誠實度備註（解讀前必读）

1. **LINE 銷售是「無法測量」，不等於「0 筆」。** LINE v2 收入 API（revenue_share_history / requested_history）全 404、seller 端點持續 500、v1 payment_request 只回帳號設定 — 這是 LINE 端 API 缺口（W51 週報已記錄），重登也修不好。最后一次 LIVE 讀值是 11/30 13:34（data/line-revenue-snapshot-2026-11-30.json）：trailing30d 723 JPY ≈ NT$149.46，但该窗口主要在 launch（11/29）之前。11/29–12/27 窗口內的 LINE 成交无任何 API 证据；帳冊 103 組的 sales_count 全為 0（新上架組尚无成交纪录）。
2. **Clip 觀看是判决的关键输入。** 用户自 12/15 起未再回報 TikTok/Shorts 累計觀看；目前記 0。**若累計觀看 ≥5,000，依 killing criterion 的 AND 邏輯，本條不觸發**（銷售 <10 但觀看 ≥5k → NOT TRIGGERED）。12/27 前回報實際數字即可改變結論。
3. **「KILL」依 playbook §三 原意是「重審渠道、轉重 B2B」**，不是立即關燈；12/04 預檢 already 觸發過 EARLY RE-EVAL，渠道重審已在進行中。

## 12/04 提前觸發後已完成的事

- [x] B2B CNY 提案：12/12 硬期限過 → 5 prospects（Digital Origin、Sky Digital、DogCat Star、MroBoss、12CM）全數 no_reply_cny_closed；reschedule 至 2027/02 開工包 slot（schedule-3b53955c，2027-02-15 active）
- [x] B2B 修復包完成：2 個 B2B SKU 的 cover/PDF/rich content/tags 全部 pre-generated（marketing-assets/b2b-service-listing-copy.md + covers/）— **剩 Gumroad dashboard 註冊 ~30 min（用戶側）**
- [x] 目錄擴張：68 組（11/30）→ 103 組（12/25 sweep），93 組 on sale
- [x] CNY-2027 包 production 中：statics 已建成、APNG 12/25 升級 H3 品質、12/31 提交（spec §6 窗口）
- [ ] Clip 產線：clip-posting-queue.md 存在但無觀看數據回報 — 這是本判决最大的數據缺口

## Options（12/27 用戶決定）

| 選項 | 內容 | 成本/風險 |
|---|---|---|
| **(a) B2B 轉向執行**（playbook 預設方向） | 用戶完成 2 個 B2B SKU + 3 個 Gumroad SKU 註冊（~1h）；開工包 2027/02 照排程；B2B outreach 以開工包為新鉤子重啟 | 低；但 B2B 首筆成交历史上需數週至數月 |
| **(b) 延長 2 週 + clip 衝刺** | 用户回報實際 TikTok/Shorts 數字；clip 產線集中posting 2 週（queue 已備）；1/10 重檢。若觀看 ≥5k → criterion 不觸發 | 低；給 clip 線最后一次公平機會 |
| **(c) Kill/restart** | 停止 clip-driven LINE growth 投入；103 組目錄被動續收；資源全集中 B2B + Gumroad | 中；認列 LINE clip 漏斗失敗 |

**Agent 建議：(a)+(b) 混合** — B2B SKU 註冊（用戶 1h）先做（這是 no-regret：B2B 線任何情況下都要補完）；同時給 clip 線 2 週延長並請用户回報觀看數字；CNY-2027（12/31 提交）與開工包（2027/02）日曆不動。No destructive action without explicit user decision.

## Next actions

- [ ] 用户：12/27 前回報 TikTok/Shorts 累計觀看（若 ≥5k → 改判 NOT TRIGGERED）；並選 (a)/(b)/(c) 或混合
- [ ] 用户：Gumroad dashboard 註冊 2 個 B2B SKU（fix kit 已全備，~15 min/項）+ 3 個 sticker SKU
- [ ] 12/27 當日重跑 `python3 scripts/kill-precheck.py --date 2026-12-27`（如有新 clip-views 數據先寫入 data/clip-views.json）
- [ ] LINE 收入能見度：唯一可靠路徑是用戶登入 LINE Creator 後台「收入」頁截圖/匯出（v2 API 缺口非 auth 問題，重登无效）

Built by @slashman413 · [Kofi](https://ko-fi.com/ytstories0413)