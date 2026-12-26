# Kill-Criterion Pre-Check — 2026-12-27

**Verdict:** **KILL（觸發）** — 4 週銷售 <10 筆 且 clip 觀看 <5k → 重審渠道，轉重 B2B
_12/26 更新：clip 觀看已改為實測值 245（YouTube API），不再是「未回報記 0」。觸發結論不變，但現在是實數。_

- Check date: 2026-12-27（launch Day-1 = 2026-11-29，第 29 天）
- Full kill check date (Day-28): 2026-12-27
- Kill criterion: 4 週銷售 <10 筆 **且** clip 觀看 <5,000 → 重審渠道、轉重 B2B
- Pre-check trigger (12/04): 累計 clip 觀看 <5,000 → 提前復評（12/07 已發 EARLY RE-EVAL，見 reports/kill-precheck-2026-12-07.md）
- 本報告 12/25 12:45+08 預製（exit 1）；**12/26 09:4x 以 YouTube API 實測數據重跑（exit 1，TRIGGERED）**

> 用戶決策卡（2 分鐘版，選項與建議一致）：`reports/kill-decision-card-2026-12-27.md`

## Data table

| 指標 | 數值 | 來源 |
|---|---|---|
| 累計 clip 觀看 | **245**（實測，as of 2026-12-26） | data/clip-views.json（YouTube Data API，4 個頻道全 scanned） |
| ├ YouTube Shorts | 245（7 支貼圖promo片段 @ AI 007 頻道） | 見下方實測明細 |
| └ TikTok | **無法測量**（host 無 TikTok credentials） | 若用戶曾手動 post D1 queue 至 TikTok，回報數字可改判 |
| Gumroad 銷售 | 0 筆 / $0.00（as of 12/26 live probe：24 unique＝21 上架/3 草稿；ledger 清單為子集） | data/gumroad-data.json |
| LINE 營收分潤 | **JPY 738**（2026-11 檔期，12/26 實測；預扣 150；請款門檻 JPY 1,000 未達→無法請款） | data/line-earnings.json `endpoints.revenue_share_page`（server-rendered page probe，12/26 新增） |
| ├ 交叉驗證 | JPY 738 ≈ NT$152–156，與 11/30 dashboard 手讀累計 NT$149.46 吻合 | 兩獨立來源 |
| └ 12 月檔期 | 約 2027/01/01–10 結算；kill-day 僅能用 11 月實測值 | 同 probe，下月自動刷新 |
| 總銷售 | 0 筆（帳冊可測部分） | 加總 |
| 距 4 週全檢 | 28 / 28 天 | launch 11/29 |

## 12/26 YouTube 實測明細（agent-measured，refreshed analytics tokens）

4 個頻道（slashman413=KWC Life VLog / kwc1933=KWC News / ai_gaowan=AI 007 / gentle_soul=Gentle Soul）
自 11/29 以來的全部 uploads 已扫描。**貼圖相關片段只有 7 支，全部在 AI 007（6 訂閱、AI 內容受眾）：**

| 日期 | 片段 | views |
|---|---|---|
| 12/23 | 北極熊秀秀 拜託拜託 / 摸摸頭抱抱 / 職場禮貌三連發 / 早安晚安 / 抱歉晚回救場（5 支） | 110 |
| 12/10 | 別再回「辛苦了」！無尾熊拍拍秒回 | 124 |
| 12/01 | 朋友說好累？無尾熊拍拍秒療癒 | 11 |
| **合計** | **7 支** | **245** |

**關鍵發現：D1 排程（marketing-assets/clip-posting-queue.md（24 支 mp4 在 forgejo line-animated-sticker-pipeline/build/xiuxiu_newyear/videos/clips/，已驗證存在）的 24 支喜氣拜年 clips，11/29–12/04 雙發 TikTok+Shorts）從未 post 到 YouTube** — 任何頻道都無標題匹配。即：kill criterion 的「clip 產線」實際只跑過 7 支 ad-hoc 片段（3 週、245 views），排程引擎從未啟動。

## 數據誠實度備註（解讀前必讀）

1. **LINE 銷售是「無法測量」，不等於「0 筆」。** LINE v2 收入 API（revenue_share_history / requested_history）全 404、seller 端點持續 500、v1 payment_request 只回帳號設定 — 這是 LINE 端 API 缺口（W51 週報已記錄），重登也修不好。最後一次 LIVE 讀值是 11/30 13:34：trailing30d 723 JPY ≈ NT$149.46，但該窗口主要在 launch（11/29）之前。11/29–12/27 窗口內的 LINE 成交無任何 API 證據；帳冊 line_sticker_sets 的 per-set sales_count 全為 0。唯一可靠路徑是用戶登入 LINE Creator 後台「收入」頁截圖/匯出。
2. **Clip 觀看現在是實數（YouTube 側 245），TikTok 側仍未知。** 即使把 TikTok 全算進來，要規避 AND 邏輯的觸發，用戶需額外回報 ≥4,755 TikTok views。以 AI 007 的受眾規模（~20 views/clip）與 D1 queue 從未在 YouTube 跑過的事實，2 週內達到 5k 的期望值很低（需 ~340 views/day，是當前速率的 ~17 倍）。
3. **「KILL」依 playbook §三 原意是「重審渠道、轉重 B2B」**，不是立即關燈；12/04 預檢 already 觸發過 EARLY RE-EVAL，渠道重審已在進行中。
4. **自動化限制（影響選項 b 的成本）**：所有 YouTube token 只有 youtube.readonly + yt-analytics.readonly（無 upload scope），TikTok 無 credentials — clip posting 無法從 host 自動執行，選項 (b) 的 posting 是用戶手動工（queue 已 copy-paste 就緒）。

## 12/04 提前觸發後已完成的事

- [x] B2B CNY 提案：12/12 硬期限過 → 5 prospects（Digital Origin、Sky Digital、DogCat Star、MroBoss、12CM）全數 no_reply_cny_closed；reschedule 至 2027/02 開工包 slot（schedule-3b53955c，2027-02-15 active）
- [x] B2B 修復包完成：2 個 B2B SKU 的 cover/PDF/rich content/tags 全部 pre-generated（marketing-assets/b2b-service-listing-copy.md + covers/）— **B2B 兩產品已上架（live 12/26 probe：published、URL 200）；剩 dashboard PDF attach＋rich content 貼上 ~5 min（用戶側）**
- [x] 目錄擴張：68 組（11/30）→ 107 組（12/26 sweep，含 5 編輯中），95 組 on sale
- [x] CNY-2027 包 production 中：statics 已建成、procedural APNG zip 已驗證（26 entries / 6 APNG / CRC OK）、12/31 提交（spec §6 窗口；Stage 2 QC 窗口 12/28–30）
- [x] Clip 觀看數據缺口：12/26 已用 YouTube API 實測（245）；D1 queue 從未執行是根因，不是「用戶未回報」
- [ ] Clip 產線：queue 存在但從未跑 → 見選項 (b) 的重新計價

## Options（12/27 用戶決定）

| 選項 | 內容 | 成本/風險 |
|---|---|---|
| **(a) B2B 轉向執行**（playbook 預設方向） | 用戶完成 3 個 Gumroad 草稿 publishing＋B2B 頁面上鏈（PDF attach＋rich content，~20 min；B2B 兩產品已上架）；開工包 2027/02 照排程；B2B outreach 以開工包為新鉤子重啟 | 低；但 B2B 首筆成交歷史上需數週至數月 |
| **(b) 延長 2 週 + clip 衝刺** | 用戶手動 post 24-clip queue（copy-paste 就緒，無法自動化 — 無 upload scope/TikTok creds）；1/10 重檢 | 中；用戶每日時間成本；**誠實期望值低**：需 +4,755 views/14 天（當前速率 ~17x），除非病毒式傳播或加付費推廣，否則 5k 門檻大概率仍不達 |
| **(c) Kill/restart** | 停止 clip-driven LINE growth 投入；目錄（107 組、95 組銷售中）被動續收；資源全集中 B2B + Gumroad | 中；認列 LINE clip 漏斗失敗 — **12/26 實測讓此選項的事實基礎更堅實**（產線從未真正跑過） |

**Agent 建議（12/26 實測後更新）：(a) 為主 + (b) 降規為「低期望實驗」。**
- (a) 是 no-regret：B2B 線任何情況下都要補完，且實測數據顯示 clip 漏斗在當前資源下不會自己好轉。
- (b) 若用戶仍想給 clip 線機會：只 post queue 中與 CNY-2027 上架窗口重合的部分（12/28–31），把 YouTube 側當免費實驗，**不設 5k 門檻作為繼續条件**；或考虑小額付費推广（預算用戶定）。
- CNY-2027（12/31 提交）與開工包（2027/02）日曆不動。No destructive action without explicit user decision.

## Next actions

- [ ] 用戶：12/27 選 (a)/(b)/(c) 或混合；若曾手動 post D1 clips 至 TikTok，回報累計觀看（≥4,755 → 改判 NOT TRIGGERED）
- [ ] 用戶：Gumroad dashboard 貼 B2B rich content＋附 scope PDF（`b2b-gumroad-page-copy.md`；兩產品已上架 live 12/26 驗證 URL 200）+ 3 個草稿 publishing（live 12/26  named：Custom LINE Sticker Set $79／Cowork Pro $59／AI Developer Stack Bundle $79；Custom LINE Sticker Set 為草稿非已上架 — round 88 誤記更正）
- [ ] 用戶：LINE Creator 後台「收入」頁截圖/匯出（LINE 收入能見度的唯一可靠路徑；v2 API 缺口非 auth 問題，重登無效）
- [ ] 12/27 當日如有新數據重跑 `python3 scripts/kill-precheck.py --date 2026-12-27`（clip-views 已於 12/26 更新為實測 245）
- [ ] CNY-2027 Stage 2 QC（12/28–30 窗口；procedural zip 已驗證）→ Stage 3 提交 12/31 HARD（cookie 需先重登，file 已 ~3 天）；提交程序見 `~/.cowork/artifacts/build-cny-2027/DRAFT_UPLOAD.md`（12/26 驗證存在 16,471 B）；資產基線 hash 見 ledger `cny_2027_submission_assets`

Built by @slashman413 · [Kofi](https://ko-fi.com/ytstories0413)