# B2B Prospect Expansion — 2027/01 Send Window (researched 2026-12-26, round 10)

Companion to `b2b-kaigong-restart-queue.md` (that file = 5 dead prospects, restart hook only).
This file = NEW named targets found via LINE Biz-Solutions SMB case studies
(tw.linebiz.com/case-study/?filter-scale=smb-customers, fetched 2026-12-26). These are brands
already investing in LINE OA (warm segment for sticker commissions / regional collabs).

**IP hygiene**: outbound messages cite catalog counts + sweep date only; never sales numbers.
**Verification gate before ANY outreach**: (1) confirm the brand has an active LINE OA;
(2) confirm NO sticker shop under the brand on LINE STORE (search brand name);
(3) confirm contact route (OA message / website form / phone). Unverified names below are
leads, not send-ready — the Jan 5–15 session verifies first, sends second.

## End-client prospects (commission / collab track)

| Name | Industry | Evidence (case study) | Fit | Route |
|---|---|---|---|---|
| 喜鴻旅行社 | 旅遊（旅行社） | 2026-11 LAP 加好友廣告 + OA 分眾；週年慶檔期素材需求明確 | 節慶檔期委託（CNY/週年慶主題包） | OA 訊息 / 官网表单 |
| 夏帕義大利麵 | 餐飲（義式麵） | 2026-10 睿鼎數位（12CM）導入 OA 會員系統 | 品牌角色貼圖（餐飲主題） | ⚠ 經 12CM 生態；12CM no_reply → 僅當 12CM 線復活時經其轉介，否則跳過 |
| 鵬福有限公司（大鵬灣） | 觀光（屏東大鵬灣） | OA Plus 票券助手 + LAP；好友成長案例 | 在地 IP 聯名（大鵬灣地景角色包） | OA 訊息 / 電話 |
| 奇步應用有限公司（彰化旅行+） | 區域觀光平台（彰化） | 布丁地圖連結在地產業、為店家創造營收 | 區域 IP 聯名（彰化/布丁主題，C 通道同型） | OA 訊息 / 官網 |
| Cancell | 銀髮照護 | 科技照護 + LINE 串聯醫護 | 低_fit（照護產業保守）；僅當其会员经营需求明確時跟進 | OA 訊息 |

## Reseller channel (leverage track — separate from direct commissions)

| Name | Note |
|---|---|
| 睿鼎數位（12CM） | LINE 鑽石級業務夥伴五度蟬聯；本身 no_reply（見 restart queue）；其客戶生態見上表 |
| 尬廣數位行銷 GodAds | 鑽石級經銷夥伴、遊戲產業投放；經銷商 = 白標貼圖產能下游的潛在通路口 |
| 一帆數位 EFUN | 鑽石+金雙獎經銷商；同上通路口性質 |

經銷通道 pitch 與 direct commission 不同（白標/轉介分潤），若 Jan 窗口有餘力可另起一封信；
優先序低於 end-client 與 restart 五件。

## Existing pipeline reference (not duplicated here)

- Restart queue（5 件 no_reply）：`b2b-kaigong-restart-queue.md`
- 既有線人：dogcatstar（寵物）、puffermeme 聯名線、MroBoss — 見既有 prospect list
- 附件：`b2b-studio-capability-sheet.pdf`（一頁能力表，所有外發附件）

## Send plan alignment

- 驗證門：2027/01/04 前完成上表 (1)(2)(3) 驗證（session 自主可做：OA 存在性可用 LINE 官方帳號
  搜尋頁/地圖類公開資訊；貼圖店 absence 用 LINE STORE 搜尋）。
- 首發觸達：2027/01/05–15，與 restart 五件同窗但不同收件人；開工主題與 kaigong 檔期呼應。
- 回無進展：單件跟進一次（+7 天），無回則移入 dormant，不重複打擾。
## Endpoint feasibility notes (probed 2026-12-26, round 11)

Gate (2)（LINE STORE 無貼圖店）cannot be automated with server-side fetches — do NOT retry:
- `html.duckduckgo.com/html/?q=site:store.line.me ...` → HTTP 202 bot CAPTCHA challenge.
- `store.line.me/search/sticker?keyword=...` → HTTP 400 "This page doesn't exist"（web store
  has no search route; sticker search is LINE-app-only).
Gate (1)（OA 存在性）and gate (3)（聯絡路由）remain automatable per-brand via the brand's own
website fetch (footer/Contact 頁), but front-loading them without gate (2) adds little — a
brand that already sells stickers kills the commission pitch regardless.

**Jan 4 session plan**: run gate (2) in a browser session or ask the user to spot-check the
5 end-client names in the LINE app store search (5 minutes); gates (1)+(3) via brand-site
fetches in the same session. Do not send to any name failing gate (2).

## First-touch drafts (drafted 2026-12-26 round 14 — SEND ONLY AFTER GATES PASS)

Same rules as restart queue: IP hygiene（catalog counts + sweep date only, never sales numbers）,
store link `https://store.line.me/stickershop/author/6564520`, 30-min briefing + free concept
sketch close. Route per table above.

### 喜鴻旅行社（節慶檔期委託）
你好，看到貴司週年慶以 LAP 加好友廣告＋OA 分眾行銷的檔期操作 — 補一個內容側缺口：LINE 貼圖的
節慶檔期素材（春節／週年慶／暑假情境包）是好友分眾裡低成本低頻寬的高频回訪入口；我們做 24 張
包（含 APNG 動畫），2–3 週產能＋LINE 審查，可接下一檔期。作品：
https://store.line.me/stickershop/author/6564520（102 組已提交、95 組銷售中，12/26 盤點；CNY 2027
包 participating 羊年賀歲特輯）。約 30 分鐘線上簡報？免費先幫貴司品牌角色出一張概念草圖。

### 鵬福有限公司／大鵬灣（區域 IP 聯名）
你好，看到大鵬灣觀光業者以 OA Plus 票券助手＋LAP 的案例 — 從區域 IP 角度：大鵬灣地景／活動角色
貼圖包（在地聯名）可作加好友免費下載入口＋票券情境的回訪內容；我們做 24 張包（含 APNG），
2–3 週產能＋LINE 審查。作品：https://store.line.me/stickershop/author/6564520（102 組已提交、
95 組銷售中，12/26 盤點）。約 30 分鐘線上簡報？免費先幫大鵬灣出一張概念草圖。

### 奇步應用有限公司／彰化旅行+（區域 IP 聯名）
你好，看到彰化旅行+ 布丁地圖連結在地產業的案例 — 區域 IP 聯名角度：彰化／布丁主題的區域角色貼圖包，
 participating 店家可作加好友鉤子與回訪內容；聯名模式（分潤／委託產）可談；我們做 24 張包（含
 APNG 動畫），2–3 週產能＋LINE 審查。作品：https://store.line.me/stickershop/author/6564520
（102 組已提交、95 組銷售中，12/26 盤點）。約 30 分鐘線上簡報？免費先幫彰化出一張概念草圖。

### 未起草（刻意）
- 夏帕義大利麵：僅經 12CM 生態轉介路徑，12CM no_reply → 無起草價值。
- Cancell：low_fit，僅當會員經營需求明確時另起文案。
- 經銷通道（GodAds/EFUN）：白標／轉介分潤文案另稿，優先序低。
