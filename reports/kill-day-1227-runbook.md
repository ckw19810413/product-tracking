# 12/27 kill-day 處理手冊（sweep delivery 到達時照此執行）

> 觸發：09:00+08 sweep 排程訊息到達本 session（`schedule-99db8e09-…`）。本手冊整併散落的護欄；與 schedule prompt 衝突時以 prompt 的 sweep 步驟為準、本手冊的護欄為準。

## 1. Sweep 執行（照 schedule prompt 步驟 1–9）

- cookie：`~/.priv/line_creators_cookies.json`；401/403/空/登入 HTML → 報過期＋請用戶 `http://localhost:6868/line-login.html` 重登。**永不**在 playwright 開 creator.line.me 登入頁。
- API：`/my/W92XqLPqBOQfJ2Ro/api/v2/sticker?page=N`，剝 `)]}',\n` JSONP 前綴；輸出 override 走 argv（勿寫 repo）。頁大小：script 慣例 limit=20（多輪 sweep 實證穩定）；schedule prompt 寫 limit=100 — 兩者皆有效（pagination 以翻到 empty items 為準），以 script 為準。
- status 變動 → flip `data/revenue.json` 對應 entry ＋ commit/push；rejected → log。
- probe：`scripts/line-earnings-probe.py` exit 0 → diff vs 前日、commit+push `data/line-earnings.json`；exit 2 → 報 operational error；exit 3 → 報 cookie 過期請重登。
- emoji（12/26 round 64 新發現收入面）：順手 GET `api/v2/emoji?page=1&limit=20`（同 cookie 慣例）檢查 2 套 status（1065454 CNY 羊年＝上架中、1067294 everyday＝waiting_for_review）；變動 → 記 `data/revenue.json` line_emoji_sets ＋ commit/push。sweep prompt 未含此步（不貿然改 prompt），故列於本手冊。
- theme（12/26 round 66 盤點）：同次 GET `api/v2/theme?page=1&limit=20` 檢查 6073385 status（waiting_for_review）；變動 → 記 `data/revenue.json` line_theme_sets ＋ commit/push。

## 2. Kill-day 護欄

- **勿重跑 NYE recovery upload**（49653803 D5 window 已過期 12/24）：只 append sweep 註記到 ledger notes；ready_for_sale → 提醒用戶手動換 APNG slots 08/09/14/19/23＋重審＋README §3 bookkeeping。
- **勿無 re-merge 重產 12-27 brief**：`scripts/kill-precheck.py` 已有覆寫 guard（exit 2）；要重產先 re-merge 手併段或明確 `--force` 後自行補回。
- 決定卡＝`reports/kill-decision-card-2026-12-27.md`（用戶讀）；brief＝`reports/kill-precheck-2026-12-27.md`（agent 數據）。兩者已對齊（round 23/48）。

## 3. 向用戶呈現 verdict 材料（本 session 回訊格式）

1. sweep 結果一行摘要（目錄計數＋status 變動＋probe exit）。
2. 三選項重述＋各自動後件（a＝主線繼續；b＝低預期 add-on，+4,755 views/14d ≈17× 誠實預期、1/10 re-check；c＝kill 貼圖線轉 B2B）。
3. 用戶 pending 提醒：credential 輪換（STATUS 安全旗標）、Gumroad dashboard 拜訪、Ko-fi 可見性、Gumroad 3 草稿 publishing。
4. 請用戶給決定（a/b/c）；決定前**不**動 clip 產線或 B2B send window。

## 4. 決定後接續

- (a)/(a+b)：12/28 週報 W53 自動產出；B2B／LINE 段手動 append 起手點照 timeline（首 send 後的第一份週報，預期 ≥01/11；W53 可選記 pre-send baseline）；1 月照 `reports/january-2027-execution-timeline.md`。
- (b)：需用戶給 TikTok credentials 才能 post queue（24 clips 在 disk）；未給 credentials 前只記錄不執行。
- (c)：LINE 生產列作廢（CNY 上架檢查、kaigong 提交停）；B2B 列照 timeline 不變；更新 STATUS.md＋timeline 標記作廢範圍。