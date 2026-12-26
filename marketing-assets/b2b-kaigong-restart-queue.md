# B2B 開工包重啟隊列（send-ready）— 2026-12-26 預製

> 用途：12/13 五家全數 `no_reply_cny_closed` 後的**同 thread 重啟訊**（規則同 [b2b-chase-1206.md](./b2b-chase-1206.md)：
> LINE OA 客服回同一對話窗、Email 回覆同一 thread「Re: 原主旨」，不新開 case）。
> 新鉤子 = **2027/02 開工包檔期**（schedule-3b53955c，2027-02-15 active）+ 固定範圍 sprint 作為第二選項。
> 發送窗口：**2027-01-05 ～ 01-15**。依據：貼圖產能 2–3 週 + LINE 審核 1–3 週 → 1 月上中旬開案才能赶 2/15 開工檔期上架。
> 過早發送（12 月）會讓開工案撞春節案關閉後的冷卻期；過晚（1 月底）趕不上產線＋審核。
>
> **IP 衛生（12/26 sweep 現值，替換舊隊列的 12/22 數值）**：只說
> 「102 組已提交、95 組銷售中（12/26 盤點：目錄 107 條含 5 編輯中）、CNY 2027 包已入 LINE 審查 pipeline（羊年賀歲特輯活動 participating）」；
> 不引用銷量（目前 0 件可測）。修正：[b2b-prospect-list.md](./b2b-prospect-list.md) 的「已在 Love Days 特輯（campaign 824）」
> 為過時敘述 — 824 已關閉且我們未曾加入；正確敘述為上方 CNY 特輯句。
> 公開商店連結：`https://store.line.me/stickershop/author/6564520`（頁標題「Massor LINE stickers & emoji」）。
>
> 發送後 SOP：任何回覆 → [b2b-cny-proposal.md](./b2b-cny-proposal.md) §4（`data/revenue.json` 加 `b2b_commissions`、週報 B2B 段記錄）。
> **B2B 產品隨貨文件（12/26 發現＋prepared）**：兩個 B2B Gumroad 產品目前 `has_file=false`（週報 ⚠️ 待檢查旗標正確）—
> $2,500 sprint 頁面無隨貨交付物。已 prepared 交付文件：`marketing-assets/b2b-sprint-scope-and-delivery-contract.pdf`（1 頁 zh-TW/EN scope/SOW；12/26 round 39 重渲染）。
> _attach_ = 用戶在 Gumroad dashboard 各產品附加檔案（一步/產品）；或 token auth 格式確認後走 API（12/26 Basic-auth  probe 401，未深挖）。
> 同次拜訪一併貼頁面文案升級：`marketing-assets/b2b-gumroad-page-copy.md`（兩產品 description；12/26 round 38 prepared）。
> 附加後週報旗標自動轉 ✅。發送前完成最理想（prospect 點連結時頁面完整）。
> （12/26 註：`weekly-revenue-track.py` 不会自動生成 B2B／LINE 段 — 週報的 B2B 段與 LINE 檔期摘要由 session 於每週一週報產出後手動 appended；`b2b_commissions` scaffold 已存在 `data/revenue.json`。）
> 1 月仍未回覆 → 記 `no_reply_kaigong_closed`，名單轉 prospect-list 的 11 家新落點搜索法。

---

## 共用追加段（每家訊息尾部統一貼）

> 檔期更新：春節案已關窗，我們把 2 月「開工包」檔期留了位置（開工大吉／紅包拿來／歲歲平安 開工情境，2–3 週產能＋LINE 審查）。
> 目前產線實績：102 組已提交、95 組銷售中（12/26 盤點：目錄 107 條含 5 編輯中），CNY 2027 包已入 LINE 審查 pipeline（羊年賀歲特輯活動 participating）。
> 作品：https://store.line.me/stickershop/author/6564520
> 若貴司需要的是內部流程自動化而非貼圖：我們也有固定範圍的 B2B AI 導入 sprint（US$2,500、目標 14 天交付、30 天支援、完整 IP 轉讓）— https://slashmaster6.gumroad.com/l/b2b-ai-implementation
> 約 30 分鐘線上簡報？免費先幫貴角色出一張開工包概念草圖。

---

## #4 MroBoss 寵物好事（主目標 — 既有企業貼圖活動，續集角度）

> 你好，聖誕節後追一個檔期更新：春節案我們已關窗，但 2 月「開工包」檔期留了位置 —
> 貴司 2023 年那批企業貼圖活動的下一批／年度更新，開工情境（開工大吉／紅包拿來／客戶拜年）正好接在年後採購週上。
> 2–3 週產能＋LINE 審查上架，開案最晚 1 月中旬。約 30 分鐘聊聊？免費先幫貴角色出一張開工包概念圖。
+ 共用追加段

## #3 汪喵星球 DogCat Star（寵物品牌 — 會員互動角度）

> 你好，年後追一個檔期：春節案已關窗，2 月「開工包」檔期留了位置 —
> 汪喵星球的會員在年後回購週（2 月開工＝毛孩 Spend 回流）最需要互動內容；一組「會員開工日常＋抽獎/節慶」情境貼圖
> 可以直接掛在 OA 選單當回購鉤子。2–3 週產能＋LINE 審查，開案最晚 1 月中旬。
> 約 30 分鐘聊聊？免費先幫角色出一張概念圖。
+ 共用追加段

## #1 美勢科技 Digital Origin（代營運渠道 — 內容訂閱加購角度）

> 你好，年後追一個檔期更新：春節案已關窗，2 月「開工包」檔期留了位置 —
> 對代營運方，開工包是貴司 OA 客戶案年後（2–3 月）最自然的「內容訂閱」加購：年後開工情境貼圖＝客戶的客戶的每日曝光。
> 我們做素材代產或整包委託（NT$18k 起／包）都可行；開案最晚 1 月中旬（產能 2–3 週＋審查 1–3 週）。
> 約 30 分鐘線上簡報？免費幫一個貴司客戶的角色出一張開工包概念草圖。
+ 共用追加段

## #2 Sky Digital（中小企業 LINE 行銷 — 同 #1 文案）

第一句改為「看到貴司提供中小企業 LINE 行銷整合，年後追一個檔期更新：」其餘同 #1。
+ 共用追加段

## #5 12CM 睿鼎數位（LINE Biz-Solutions 經銷渠道 — 素材供應商角度）

> 你好，年後追一個檔期更新：春節案已關窗，2 月「開工包」檔期留了位置 —
> 從經銷端角度：貴司贊助貼圖案子（企業端付費、品牌加好友免費下載）最缺「持續產出新內容」的素材供應；
> 我們可代產開工/節慶情境素材補強圖案庫（102 組已提交、95 組銷售中、CNY 2027 包已入 LINE 審查 pipeline）。
> 開案最晚 1 月中旬。約 30 分鐘聊聊？
+ 共用追加段

---

## Cross-ref

新名字 prospect 清單（不同收件人、同 send window）：`b2b-prospect-list-2027-01.md`（12/26 研究，含驗證門：OA 存在性＋LINE STORE 無貼圖店＋聯絡路由，先驗證後發送）。

## 發送檢查表（用戶執行時逐項勾）

- [ ] 確認發送日在 2027-01-05～01-15 窗口內（產線＋審核 Lead time）
- [ ] 同 thread 規則（OA 回同一對話窗／Email Re: 原主旨）
- [ ] 附件：`b2b-studio-capability-sheet.pdf`（2026-12-26 版一頁能力表：目錄盤點＋特輯記錄＋QA contact sheet＋價格表；IP 衛生合規）
- [ ] Ko-fi 商店公開可見（12/26 probe：403 to non-browser clients — 用戶瀏覽器確認；若 dead/private 先修或移除 fleet footer 該行）
- [ ] 數值為發送當日最新 sweep 值（重跑 `python3 scripts/line-sweep-api.py` 或看週報；勿直接用本文件的 12/26 值超過兩週）
- [ ] 不引用銷量（IP 衛生）
- [ ] 回覆 → proposal §4 SOP；1 月未回覆 → `no_reply_kaigong_closed` + 轉新落點搜索

Built by @slashman413 · [Kofi](https://ko-fi.com/ytstories0413)