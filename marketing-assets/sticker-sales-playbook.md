# LINE 貼圖銷售 Playbook（消費者端）（2026-11-29 深研）

> 目標：90 天內把 LINE 商店月收入做到 NT$15k（月 3 萬目標的 50% 分項）。本檔回答「消費者怎麼找到並買下貼圖」，與 [`b2b-prospect-list.md`](./b2b-prospect-list.md)（B2B 渠道）互補。
> 研究來源：LINE Creators 官方文件／help2.line.me、note.com 日本 LINE 貼圖作者完整指南（2025-11-04）、kakameme 2026 創作者指南、TikTok #lineスタンプ宣伝です 社群樣式、linemarketing.org LINE OA 優惠券教學。
> 現狀基線：68 組在架、62 組銷售中、特輯參與中；0 銷售、0 LINE OA 好友。

## 一、核心結論（研究彙整）

1. **貼圖靠「目錄寬度」不是「單品爆款」**（kakameme 2026 指南原文明示：ten themed packs of good characters beat one masterpiece）。我們 68 組在架已是資產，現在缺的是「被看到」的管道，不是產能。
2. **LINE 商店內的自然曝光靠 4 個槓桿**：
   - **特輯／活動參與**（campaign）：商店首頁推薦位，免費流量；我們已參與中，持續保持。
   - **每日免費貼圖機制**：LINE 商店有「每日免費」展示位，可把 1 組低門檻（8 張）的入門包設為免費領取，換取用戶進到作者頁 → 看到其他 61 組 → 轉單。這是 0 好友基線下最快的轉化路徑。
   - **主圖 CTR**：商店列表以主圖決定點擊率。現況主圖混用多角色；統一風格主圖（同角色 3 聯 + 大情境文字）比多角色拼貼高點擊。
   - **標題含情境關鍵字**：「上班」「催稿」「晚安」「收到」等使用者會搜尋的情境詞，勝過純角色名。
3. **外部漏斗 = 短影片「使用示範」而非「產品介紹」**。日本 LINE 創作者在 TikTok 的固定打法（#lineスタンプ宣伝です 社群樣式）：
   - 內容 = 貼圖在真實聊天情境中的播放示範（對話畫面錄製），不是角色立繪或製作過程。
   - 商店連結放**留言區**（TikTok 生限連結數少），不是影片內。
   - 固定 hashtag 組：#lineスタンプ #lineクリエイターズスタンプ（日文）→ 我們的 TW 對標：#LINE貼圖 #LINE表情貼圖 #LINE官方帳號 + 角色名 tag。
   - 頻率 = 每週 3–5 支，持續性比單片爆款重要（社群原句：「LINE 貼圖賣得出來之前持續發布」）。
4. **LINE OA 好友 = 唯一可重複觸達的自有管道**。linemarketing.org 教學列出三種領取條件的 OA 優惠券：**無條件領取（加好友即得）／抽獎／好友介紹**。貼圖作者的標準用法：加好友 → 無條件送 1 組免費貼圖 → 每月固定推送新包 + 限量免費 → 用好友名單做新包首發。0 好友 → 500（Week 4 KPI）→ 2000（Month 3）。
5. **免費是獲客貨幣，付費是收入**：免費包／每日免費換「進入商店首頁」，付費包（NT$95–150 區間）負責收入。每 4 組付費配 1 組免費。
6. **跨創作者聯名 = 互相借流量**（河豚迷因模式，見 prospect-list 競品對標）：與同量級創作者交換「對方角色 × 我方角色」聯名包，雙方商店互相推薦。成本 ≈ 0，風險低，適合第 2 個月啟動。

## 二、管道與行動（依優先序）

### P0 — 商店內轉化（本週可做，0 成本）
| # | 行動 | 負責 | 驗收 |
|---|---|---|---|
| 1 | 選 1 組 8 張入門包設為「每日免費／免費領取」，導流作者頁 | 使用者＋cowork | 商店頁出現免費位 |
| 2 | 前 10 組在架包重做主圖：同角色 3 聯 + 情境大字 | cowork（flux-schnell 出圖 + APNG 規格） | 主圖 CTR 主圖 CTR 可比較（商店後台）。**2026-11-29 完成**：A/B 候選入庫 `marketing-assets/main-image-redo/`（1024×864 + 320×270），氣泡文字已自動補上（`add_bubble_text.py`，20/20 變體 `*_txt_320.{png,apng}`，單幀 APNG ≤290KB），剩上傳 LINE 創作者後台 |
| 3 | 標題補情境關鍵字（上班／收到／晚安／催稿） | cowork 批量改 | 搜尋「上班」可見我們 3 組以上 |
| 4 | 確認全數 68 組的銷售區域含 TW＋JP＋TH（三大市場） | API sweep 檢查 areaCodes | 缺區補上 ✅ 2026-11-29 sweep 確認全數通過，無缺區 |

> 執行細節（標題改寫表 15 組、Top-10 主圖 flux-schnell prompt seed、免費包結構、10 分鐘 checklist）：`marketing-assets/p0-title-and-mainimage-spec.md`

### P1 — 短影片漏斗（D1 既有節奏升級）
- 維持 4 clips/天（cowork 產 1080×1920@30fps），內容改為**聊天情境示範**：LINE 對話視窗 + 貼圖飛出效果，每支只示範 1 組。
- 固定格式：前 1.5s 對話開頭 → 貼圖彈出瞬間 → 結尾 0.5s 角色定格 + 包名。
- 發布：TikTok＋YouTube Shorts 雙發（使用者手動），hashtag 組照 §一.3，商店連結固定放首則留言。
- 每週日：把當週 Top 3 影片重發一次（不同標題），吃二次推薦。
- KPI（對應 plan §8）：週觀看 20k → 月 200k。

### P2 — LINE OA 好友漏斗（Week 2 啟動）
1. 開 LINE OA（免費型即可，好友數上限夠）。
2. 加好友特典：無條件送 1 組免費 8 張包（用 P0.1 的入門包）。
3. 每週一固定推送：新包首發公告 + 1 組限時免費（24h）。
4. 每兩週一次「好友介紹」抽獎券（linemarketing 三種領取條件之二），目標每波 +50 好友。
5. 影片 bio／短說明固定放 OA 好友 QR 圖，讓所有外部流量落進 OA 而非直接落商店（可追蹤、可重複觸達）。

### P3 — 聯名借流量（第 2 個月）
- 找 2 位量級相近（各 5–20 組在架）創作者，交換聯名包（各出 2 組角色，共 1 組 16 張）。
- 雙方商店首頁互相掛推薦位；聯名包兩方同步做 1 支宣傳短片。
- 河豚迷因（puffermeme.com.tw）可當「合作／引介」對象而非競品（見 prospect-list）。

### P4 — 季節排程（接 90 天）
| 時間 | 節點 | 動作 |
|---|---|---|
| 12 月 | 聖誕／跨年 | 「跨年倒数」主題包 12/10 前上架；跨年限定免費包 12/29 |
| 1 月 | 春節（2027/2/5 前後） | 春節主題包 1 月中上架（比節日早 4 週）；B2B 春節貼圖委託檔同步發（6–8 週提前量） |
| 2 月 | 情人節 | 限定包 + 免費包 |

## 三、KPI 與 kill 條件（對齊 plan §8）

| 指標 | 基線（2026-11-29） | Week 4 | Month 3 |
|---|---|---|---|
| 在架包數 | 67（58 銷售中） | 70+ | 80+ |
| LINE OA 好友 | 0 | 500 | 2,000 |
| TikTok/Shorts 週觀看 | 0（未發） | 20k | 200k |
| LINE 商店月收入 | NT$0 | NT$1k–2k | NT$8k–15k |
| 免費包換入商店率 | — | 每週看商店後台「從免費位進作者頁」數 | 穩定 ≥ 免費下載數 5% |

**Kill 條件（plan §8 原文）**：4 週後銷售 <10 筆 且 短影片觀看 <5k → 重審渠道，轉重 B2B。
**每週稽核（W49 起每週一）**：商店後台下載數、OA 好友數、TikTok 週觀看、Top 3 影片；寫入 `reports/weekly-*.md`。

## 四、不做的（研究後明確捨棄）

- 付費廣告（LINE 成效型廣告需企業帳號 + 預算，0 銷售前不投）。
- 多平台分發 WhatsApp/Telegram 貼圖（無收入，純社群價值，低優先）。
- 自製周邊（實體貼紙）無 B2B 委託前先不啟動。

## 五、研究補充（2026-12-05，web_fetch 驗證）

> 本環境 web_search 不可用（無 API key），以下只列**當日可驗證**的官方來源與明確缺口，不混入未驗證資訊。

1. **分成結構（官方確認）**：LINE Creators 官方 How-to 頁（creator.line.me/en/howto/）：「50% of the revenue will be transferred to your registered bank account (after deduction of the 30% fee charged by Apple, Google, etc.)」→ 貼圖售價 × 70% × 50% ≈ **淨 35%**，與 kill-criterion 計算用的「LINE net ≈35%」一致（NT$72 包 ≈ 淨 NT$25/組、NT$30 mini ≈ 淨 NT$10/組）。
2. **LINE Stickers Premium（官方提及、細節未驗證）**：同一頁面註明「If your stickers participate in the LINE Stickers Premium service, sales revenue will be transferred ... based on your LINE Stickers Premium revenue share instead」→ 若貼圖被選入 Premium 活動，收入改按訂閱分成計算（非單次購買）。**缺口**：Premium 收入分成比例／申請途徑本次未取得（LINE 官方 newsroom 頁面 404/DNS 失敗）。影響：若 24-pack 被選入 Premium，單組收入結構會變——上架前（12/10 前後）在 dashboard 查一次是否有 Premium 邀約即可。
3. **缺口清單（下次可研究時補）**：(a) LINE 商店特輯／活動申請的具體入口與時程（目前只有 runbook IP hygiene 提到的「LINE feature participation」一句，無官方流程頁可驗證）；(b) Stickers Premium 分成比例；(c) 官方「每日免費」展示位的操作入口（§二 P0.1 依據的是 11/29 note.com 指南，非官方頁）。下次 session 若 web_search 恢復，先補這三項。
4. **NT$30k 目標的渠道對齊（數字檢核，非新研究）**：LINE NT$15k ÷ 35% 淨分成 ≈ 每月零售額 NT$43k（NT$72 包 ≈ 600 組/月 或 NT$30 mini ≈ 1,430 組/月），加上 Gumroad NT$7k、B2B NT$7k。0 銷售基線下，最現實的加速槓桿仍是 §一 的目錄寬度＋特輯位＋短影片漏斗；殺死判讀以 12/07 precheck（`--check-date 2026-12-07`）為準。
