# 每週數位商品收入報告

## 2026-W51 (2026-12-14 - 2026-12-20)
**報告日期:** 2026-12-14（12/15 更新）
**資料來源:** Gumroad API (slashmaster6 / Kai Wei Chang) + LINE 创作者 API

---

### 12/15 更新（LINE 創作者 API 重連）

- **12/15 LINE 貼圖 API 已恢復連線**：cookie 於 12/14 10:49 重新登入（cookie file mtime 12/14 10:49），本次 sweep 89 組全部回傳成功（exit 0）。
- **新上架 1 組**：`50130331` *Lamb Miemie: Year of the Goat*（待審，waiting_for_review）— 已入帳。
- **被駁回 1 組**：`49513803` Deadpan Office Capybara Daily Vol. 2（厭世水豚社畜日常 第二彈）→ in_review_1 → **rejected**。建議檢查 24 格是否踩 LINE 審查紅線（商標/肖像/敏感主題），修後重傳。
- **LINE 收入 API 無法取得數字**：本次 probe 確認 `v1 payment_request` 回 200 但只回傳賣家帳號設定（paypal, has_failed_request=false），**沒有收入欄位**；`v2 payment_request / revenue_share_history / requested_history` 全為 404/500。→ **LINE 端 API 無法取得收入數字，`line_sales_total` = NT$149.46 維持帳冊累計值（最後一次已知成交 2025-10-23）**。
- **LINE 在架：82 / 89 組可銷售**；in_review_1：49909105、49655160、49653803、49372819；待審：50130331；editing：49336509。

> ⚠️ 重點：LINE 收入目前只能靠 ledger 累計 NT$149.46（11/24–12/06 期間），API 端沒有即時收入來源。若要真正掌握 LINE 收入，需登入 LINE Creator 後台的「收入」頁面截圖/匯出，或等 LINE 開放 v2 收入 API。

---

### 財務摘要

| 指標 | 數值 |
|------|------|
| 歷史總收入 | **$0.00** |
| 累計客戶 | 0 |
| 歷史總銷售 | 0 筆 |
| 已上架產品 | 20 個 |
| 草稿產品 | 1 個 |

---

### 各產品收入

| 產品 | 價格 | 銷售量 | 收入 | 狀態 |
|------|------|--------|------|------|
| KDP AI Publishing Pipeline | $99 | 0 | $0.00 | ⚠️ 待檢查 |
| Faceless YouTube Automation Kit | $79 | 0 | $0.00 | ⚠️ 待檢查 |
| TapPay 整合範例包 — Next.js / Express / Laravel 完整後端 + 18 種支付前端模組 | $49 | 0 | $0.00 | ⚠️ 待檢查 |
| 台股公開資料掃描報告 — 每日盤後條件篩選結果整理 | NT$399 a month | 0 | $0.00 | ⚠️ 待檢查 |
| Cowork Pro | $19 a month | 0 | $0.00 | ⚠️ 待檢查 |
| B2B AI Implementation — $1,250 Kickoff Deposit (50% of $2,500 Sprint) | $1,250 | 0 | $0.00 | ⚠️ 待檢查 |
| B2B AI Workflow Builder Implementation — $2,500 Fixed-Scope Sprint | $2,500 | 0 | $0.00 | ⚠️ 待檢查 |
| LINE 對話生成器 Pro 授權 · LINE Chat Generator Pro | NT$39 | 0 | $0.00 | ✅ 可購買 |
| The One-Person Studio | $12 | 0 | $0.00 | ✅ 可購買 |
| AI Workflow Builder — Free Sample Workflow | $0+ | 0 | $0.00 | ✅ 可購買 |
| AI Prompt Library — Free Sample (12 Real Prompts) | $0+ | 0 | $0.00 | ✅ 可購買 |
| Slashman Tools Everything Bundle — 12 Products + All Future Releases | $199 | 0 | $0.00 | ✅ 可購買 |
| AI Workflow Builder — Turn Prompts into Validated Multi-Agent Workflows | $99 | 0 | $0.00 | ✅ 可購買 |
| ETF Dashboard — Track Taiwan High-Yield & Global ETFs | $29 | 0 | $0.00 | ✅ 可購買 |
| Ship With AI: The 4-Hour Course to Automate Real Work (No Code) | $39 | 0 | $0.00 | ✅ 可購買 |
| AI Practical Course in Traditional Chinese — 4 Modules, 17 Lessons (Zero to Advanced) | $69 | 0 | $0.00 | ✅ 可購買 |
| AI Prompt Library — 95+ Battle-Tested Prompts, Copy-Paste Ready | $39 | 0 | $0.00 | ✅ 可購買 |
| DGX Spark (GB10) Dual-Model LLM Deployment Kit: Run Two Models on One Box Without OOM | $79 | 0 | $0.00 | ✅ 可購買 |
| SAAS Starter Kit | $99.99 | 0 | $0.00 | ✅ 可購買 |
| Automation - 2 People Chat News | $19 | 0 | $0.00 | ✅ 可購買 |

---

### 草稿/未完成產品


| 產品 | 價格 | 狀態 |
|------|------|------|
| AI Developer Stack Bundle: Orchestrate, Ship & Host | $79 | ❌ 草稿 |


---

### 瓶頸分析

**🟠 瓶頸 1: 20 個已上架產品零銷售**
- 涉及產品: KDP AI Publishing Pipeline, Faceless YouTube Automation Kit, TapPay 整合範例包 — Next.js / Express / Laravel 完整後端 + 18 種支付前端模組, 台股公開資料掃描報告 — 每日盤後條件篩選結果整理, Cowork Pro, B2B AI Implementation — $1,250 Kickoff Deposit (50% of $2,500 Sprint), B2B AI Workflow Builder Implementation — $2,500 Fixed-Scope Sprint, LINE 對話生成器 Pro 授權 · LINE Chat Generator Pro, The One-Person Studio, AI Workflow Builder — Free Sample Workflow, AI Prompt Library — Free Sample (12 Real Prompts), Slashman Tools Everything Bundle — 12 Products + All Future Releases, AI Workflow Builder — Turn Prompts into Validated Multi-Agent Workflows, ETF Dashboard — Track Taiwan High-Yield & Global ETFs, Ship With AI: The 4-Hour Course to Automate Real Work (No Code), AI Practical Course in Traditional Chinese — 4 Modules, 17 Lessons (Zero to Advanced), AI Prompt Library — 95+ Battle-Tested Prompts, Copy-Paste Ready, DGX Spark (GB10) Dual-Model LLM Deployment Kit: Run Two Models on One Box Without OOM, SAAS Starter Kit, Automation - 2 People Chat News
- 建議: 優化現有商品頁導購連結與轉換漏斗追蹤

**🟡 瓶頸 2: 7 個已上架產品缺少封面圖**
- 涉及產品: KDP AI Publishing Pipeline, Faceless YouTube Automation Kit, TapPay 整合範例包 — Next.js / Express / Laravel 完整後端 + 18 種支付前端模組, 台股公開資料掃描報告 — 每日盤後條件篩選結果整理, Cowork Pro, B2B AI Implementation — $1,250 Kickoff Deposit (50% of $2,500 Sprint), B2B AI Workflow Builder Implementation — $2,500 Fixed-Scope Sprint
- 建議: 補齊產品封面圖

**🔴 瓶頸 3: 2 個已上架產品缺少實際內容檔或 Rich Content**
- 涉及產品: B2B AI Implementation — $1,250 Kickoff Deposit (50% of $2,500 Sprint), B2B AI Workflow Builder Implementation — $2,500 Fixed-Scope Sprint
- 建議: 上傳產品內容檔案或設定 Rich Content，否則無法交付

**🟡 瓶頸 4: 2 個已上架產品缺少標籤 (tags)**
- 涉及產品: B2B AI Implementation — $1,250 Kickoff Deposit (50% of $2,500 Sprint), B2B AI Workflow Builder Implementation — $2,500 Fixed-Scope Sprint
- 建議: 為缺少標籤的產品補上相關標籤

**🟡 瓶頸 5: 1 個產品仍為草稿狀態**
- 涉及產品: AI Developer Stack Bundle: Orchestrate, Ship & Host
- 建議: 評估是否完成草稿產品上架或清理

### 關鍵洞察

⚠️ 歷史總收入為 $0 — 產品已上架且具備交付內容，需聚焦導購轉換

### Gumroad 產品健康度（API 實測）
- 內容交付 (files / rich_content)：18/20 個已上架產品具備檔案或 Rich Content 交付
- 產品封面 (covers)：13/20 個已上架產品已設定封面圖
- 產品標籤 (tags)：18/20 個已上架產品已設定標籤

---

### 下週行動項目

- [ ] 優化現有商品頁導購連結與轉換漏斗追蹤（20 個已上架產品零銷售）
- [ ] 補齊產品封面圖（7 個已上架產品缺少封面圖）
- [ ] 上傳產品內容檔案或設定 Rich Content，否則無法交付（2 個已上架產品缺少實際內容檔或 Rich Content）
- [ ] 為缺少標籤的產品補上相關標籤（2 個已上架產品缺少標籤 (tags)）
- [ ] 評估是否完成草稿產品上架或清理（1 個產品仍為草稿狀態）

---

*資料來源: Gumroad REST API v2 (自動抓取)*
*生成時間: 2026-12-14 10:00 CST*
