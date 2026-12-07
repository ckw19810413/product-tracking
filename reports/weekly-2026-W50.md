# 每週數位商品收入報告

## 2026-W50 (2026-12-07 - 2026-12-13)
**報告日期:** 2026-12-07
**資料來源:** LINE Creator API 每日 sweep（12/07）· Gumroad REST API v2（12/07 10:02 CST）· B2B 管道（手工追蹤）

---

### 12/07 定稿說明

- LINE 重登 12/05 22:52+08（QR）；12/07 09:08+08 earnings probe **LIVE**（exit 0，session_alive，cookie age 34.3h）。
- LINE 銷售數值缺口：v1 `payment_request` ok（PayPal 模式、無 failed request）；v2 `revenue_share_history` / `requested_history` 404、`seller` 端點 transient 500 → LINE 銷售數值仍以最後 live 讀取（11/30 MTD ¥723）為準，12/08 sweep 重試 v2/seller。
- Gumroad 本報表為 12/07 10:02 CST 自動抓取（覆蓋重寫過一版純 Gumroad 報告，本版為全通道 rollup）。
- Kill-criterion pre-check 12/07 = **EARLY RE-EVAL**（未 kill，全檢維持 12/27）。

---

### 財務摘要（全通道）

| 指標 | LINE 貼圖 | Gumroad | B2B | 月目標 |
|------|------|------|------|------|
| 月收入 | MTD ¥723 ≈ NT$149（11/30 最後 live 讀取；12/07 probe live 但 v2 端點 404/500，數值未更新） | $0.00（17 產品 0 銷售，12/07 抓取） | NT$0（0 成案；CNY 提案待回覆） | LINE NT$15k + Gumroad NT$7k + B2B NT$7k ≈ NT$29k |
| 目標達成率 | 0.5%（以 NT$149 計；LINE net ≈ 35% 後 ≈ NT$52） | 0% | 0% | NT$30,000/月目標 |
| LINE 帳冊 | 110 筆 entries；83 組在架（12/07 live）；77 組 ready_for_sale；12/07 晋升 3 組（49808623 / 49741725 / 49732038） | — | 無 `b2b_commissions` 鍵（尚無成案） | — |

---

### LINE 貼圖通道（12/07 sweep）

**Live 狀態（creator API，12/07）：** 83 組共計 / ready_for_sale **77** / in_review **3**（49513803、49653803、49655160）/ rejected **2**（49809008、49372819）/ editing **1**（49336509）

**12/07 帳冊更新（data/revenue.json，forward-only）：**
- 晋升 3 組：`49808623` in_review→on_sale（Wool Felt Tabby Cat Daily 40，felt-tabby watcher TIMEOUT 但集已 live）、`49741725` pending→on_sale（Whale Paopao: Stay-Home Date Love 6）、`49732038` pending→on_sale（Polar Bear Xiuxiu: Sweet Kitchen Love 3）
- rejection 備註 2：`49809008`（Whale Paopao: Xmas Gift Love 7，維持 pending）、`49372819`/`line_cream_otter_cozy`（維持 in_review）；editing 備註 `49336509`
- 陳舊重複鍵向上同步 10 筆至 on_sale（slug/`line_set_*` 鍵與 raw 鍵雙索引，raw 數字鍵為準）
- **帳務解除 2：** 49558286 / 49541865（原 waiting_for_billing）→ 現 ready_for_sale，billing reminder 失效

**Earnings probe（12/07）：** session_alive；v1 payment ok（PayPal，無 failed request）；v2 收入端點 404/500 → 無新出金/收入數據，重試排 12/08 sweep。

**NYE 時程 gate：** 49658001 已 on_sale ✅；49653803 仍 in_review_1 → 12/09 複查，若仍在審 → hold，hard stop 12/15；12/10 NYE launch 之 step 3.5 社群推播以 49653803 通過為前提。

---

### Gumroad 通道（12/07 抓取）

| 指標 | 數值 |
|------|------|
| 歷史總收入 | **$0.00** |
| 累計客戶 | 0 |
| 歷史總銷售 | 0 筆 |
| 已上架產品 | 17 個 |
| 草稿產品 | 0 個 |

| 產品 | 價格 | 銷售量 | 收入 | 狀態 |
|------|------|--------|------|------|
| B2B AI Implementation — $1,250 Kickoff Deposit (50% of $2,500 Sprint) | $1,250 | 0 | $0.00 | ⚠️ 待檢查 |
| B2B AI Workflow Builder Implementation — $2,500 Fixed-Scope Sprint | $2,500 | 0 | $0.00 | ⚠️ 待檢查 |
| LINE 對話生成器 Pro 授權 · LINE Chat Generator Pro | NT$39 | 0 | $0.00 | ✅ 可購買 |
| The One-Person Studio | $12 | 0 | $0.00 | ✅ 可購買 |
| AI Workflow Builder — Free Sample Workflow | $0+ | 0 | $0.00 | ✅ 可購買 |
| AI Prompt Library — Free Sample (12 Real Prompts) | $0+ | 0 | $0.00 | ✅ 可購買 |
| Slashman Tools Everything Bundle — 12 Products + All Future Releases | $199 | 0 | $0.00 | ✅ 可購買 |
| AI Workflow Builder — Turn Prompts into Validated Multi-Agent Workflows | $99 | 0 | $0.00 | ✅ 可購買 |
| AI Developer Stack Bundle: Orchestrate, Ship & Host | $79 | 0 | $0.00 | ✅ 可購買 |
| ETF Dashboard — Track Taiwan High-Yield & Global ETFs | $29 | 0 | $0.00 | ✅ 可購買 |
| Cowork Pro | $59 | 0 | $0.00 | ✅ 可購買 |
| Ship With AI: The 4-Hour Course to Automate Real Work (No Code) | $39 | 0 | $0.00 | ✅ 可購買 |
| AI Practical Course in Traditional Chinese — 4 Modules, 17 Lessons (Zero to Advanced) | $69 | 0 | $0.00 | ✅ 可購買 |
| AI Prompt Library — 95+ Battle-Tested Prompts, Copy-Paste Ready | $39 | 0 | $0.00 | ✅ 可購買 |
| DGX Spark (GB10) Dual-Model LLM Deployment Kit: Run Two Models on One Box Without OOM | $79 | 0 | $0.00 | ✅ 可購買 |
| SAAS Starter Kit | $99.99 | 0 | $0.00 | ✅ 可購買 |
| Automation - 2 People Chat News | $19 | 0 | $0.00 | ✅ 可購買 |

**瓶頸：** 17 個已上架產品零銷售；2 個 B2B 商品缺封面圖/內容檔/標籤。3 個 LINE 貼圖 SKU（$9.50/$7.50/$16）尚未註冊上架 — 在用戶待辦。

**Gumroad 產品健康度（API 實測）：** 內容交付 15/17、封面 15/17、標籤 15/17。

---

### B2B 通道

- 成案 0。CNY 提案（`b2b-cny-proposal.md`）12/06 送出，**12/09 為 CNY open-case 最後一日**；12/12 硬期限；12/13 01:00Z closeout（`no_reply_cny_closed` 處理）。
- **IP 衛生：** 重發前須更新在架數字 — 文件現為「83 組在架、74 組銷售中」（12/06 snapshot），live 12/07 = 83 組共計 / **77** ready_for_sale。
- EARLY RE-EVAL → 渠道權重提高 B2B：clip 產線改投 12CM 企業贊助方向（12/12 硬期限不變）。
- 未決（用戶端）：乙未 CNY pack 規格（あけおめ第4弾，¥250+、≥8 春節/年終 motifs、12/22 23:59 JST 前申請）＋日本居住地資格 flag。

---

### KPI 對照（週目標 NT$30,000/月）

| 通道 | 月目標 | 實測 | 達成率 | 備註 |
|------|------|------|------|------|
| LINE 貼圖 | NT$15,000 | NT$149.46（MTD ¥723，11/30；12/07 v2 端點未解鎖） | 0.5% | net 35% 後 ≈ NT$52 |
| Gumroad | NT$7,000 | NT$0 | 0% | 17 產品 0 銷售；3 貼圖 SKU 未註冊 |
| B2B | NT$7,000 | NT$0 | 0% | CNY 提案待回覆（12/12 硬期限） |
| **合計** | **NT$30,000** | **≈ NT$149** | **0.5%** | 主要缺口在 B2B 成案與 LINE 流量 |

---

### Kill-criterion 狀態（12/07 pre-check）

- **判定：EARLY RE-EVAL（不 kill）** — 累計 clip 觀看 0（12/05 止，無用戶回報）< 5,000 門檻 → 提前重審渠道權重；全檢 12/27（Day-28）不變。
- 行動：提高 B2B 權重；clip 產線改投 12CM 企業贊助方向。
- 數據缺口：clip 觀看需用戶回報（Day-1 11/29 起無回報）→ 影響 12/27 判定。

---

### 待辦接棒

- [x] LINE QR 重登 — 12/05 22:52+08 完成；12/07 probe LIVE（cookie age 34.3h）
- [x] 49558286 / 49541865 帳務 — 12/07 sweep 確認 ready_for_sale，billing 解除
- [ ] Clip 觀看回報 — 未回報；EARLY RE-EVAL 已觸發；12/27 全檢前請回報 Day-1/Day-2 clips 01–06 觀看數
- [ ] NYE：49658001 on_sale ✅；49653803 仍 in_review_1 → 12/09 複查，in_review 則 hold，hard stop 12/15；12/10 launch step 3.5 社群推播被 49653803 阻擋
- [ ] 12/08 sweep：重試 v2 `seller`（12/07 transient 500）解鎖 LINE 銷售讀取
- [ ] B2B 重發前更新在架數字 74 → 77（IP 衛生）；12/09 CNY open-case 最後一日
- [ ] Gumroad 3 貼圖 SKU 註冊（$9.50/$7.50/$16）＋ 2 個 B2B 商品補封面/內容/標籤
- [ ] 用戶待辦：5 支程序性 APNG、P0.2 主圖 A/B、HF `unet/flux1-dev-fp8.safetensors`（~11 GB）還原（401-gated）

---

*資料來源: LINE Creator API（12/07 sweep + earnings probe）· Gumroad REST API v2（12/07 10:02 CST 自動抓取）· B2B 管道追蹤*
*生成時間: 2026-12-07 10:15 CST*
