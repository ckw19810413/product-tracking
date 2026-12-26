# STATUS — digital-products revenue program（resume doc）

> 最後更新：2026-12-26 10:20+08（round 40）。本檔為單一 resume 入口；細節指針見各節。
> 目標：所有數位商品收入 → US$10k/mo。實測現況見下；差距約 2000×，可信路徑＝B2B sprint 量＋LINE 特輯檔期，both armed。

## ⚠ 安全旗標（用戶動作，勿遺忘）

- **IG 密碼＋TOTP、Bluesky 密碼曾於 session log 明文出現（12 月初 prior session）→ 用戶必須輪換。**
  本旗標此前僅存於 session context（repo 內無記錄）；12/26 round 40 補記於此。輪換後在本行後標記完成日期。
- LINE cookie 為唯一 auth 來源：`~/.priv/line_creators_cookies.json`；**永不**在 playwright 開 creator.line.me 登入頁；
  401/403/空/登入 HTML → 報 cookie 過期＋請用戶於 `http://localhost:6868/line-login.html` 重登。cookie 值永不打印。
- **Observation（12/26 round 97＋105 暴露範圍實測，用戶決定）**：login helper（node pid 3483984） listens on **0.0.0.0:6868**（all interfaces），非僅 127.0.0.1。
  實測暴露範圍：LAN（enP7s7 192.168.31.93/24）＋ tailnet（tailscale0）＋ docker bridges；無公開 Internet 暴露（NAT behind 路由器）。
  建議：rebind 至 127.0.0.1 或加 firewall 規則限 loopback/特定來源；helper 為用戶自有服務，agent 未擅動。

## 實測現況（12/26）

| 線 | 實測 | 來源 |
|---|---|---|
| LINE 貼圖 | 2026-11 檔期分潤 JPY 738（稅 150；請款門檻 JPY 1,000 未達）；12 月檔期 ~01/01–10 結算 | `data/line-earnings.json`（revenue_share_page probe） |
| LINE 目錄 | 107 條（95 銷售中／5 編輯中／4 in_review_1／2 waiting／1 rejected） | `scripts/line-sweep-api.py` 每日 09:00 |
| Gumroad | **live 12/26（page_key 修正探測）：24 unique（21 上架／3 草稿）、sales $0 確認**；ledger 22 names 為子集（缺 2 草稿名：Custom Sticker Set／AI Dev Stack Bundle；上架集合 21 一致；12/28 週報自動調和）；「3 草稿 publishing」確認仍為 3 | `data/gumroad-data.json` live_probe_2026-12-26 |
| B2B | 0 closes（5 家 no_reply 待 1 月重啟訊；7 新 leads 待驗證） | `marketing-assets/b2b-*` |
| Clips | 245 views（kill 門檻 5,000；D1 queue 從未 post） | `reports/kill-precheck-2026-12-27.md` |
| Fleet AdSense | 143 工具頁已接 AdSense；流量未測（dashboard＝用戶） | `research/fleet-traffic-inventory.md` |
| LINE emoji | 2 套：1 上架（CNY 羊年 1065454）＋1 審查中（1067294）；per-set 銷售 API 無法量測；share 總額拆分未知 | `data/revenue.json` line_emoji_sets |
| LINE theme | 1 套審查中（6073385 Cozy Scarf Days，未上架）；產品線盤點已封閉（material/item 404、sticker/theme 400） | `data/revenue.json` line_theme_sets |

## 檢查點（日期＋-owner）

| 日期 | 事項 | owner |
|---|---|---|
| 12/27 09:00 | 每日 sweep 自動跑（schedule `schedule-99db8e09-e94f-44ef-8ea9-1f502327e233`）；**kill-day 決定 a/b/c**（卡＝`reports/kill-decision-card-2026-12-27.md`） | sweep 自動／決定＝用戶 |
| 12/28 10:00 | 週報 W53 自動產出（B2B／LINE 段手動 append，見 queue SOP） | 自動＋session |
| 12/31 | CNY submit runbook（`~/.cowork/artifacts/build-cny-2027/DRAFT_UPLOAD.md`；**cookie 先 re-login**；zip 已驗證 12/26） | session |
| 01/01–10 | 12 月檔期 revenue-share probe 自動入帳（probe additive entry） | 自動 |
| 01/04 | B2B prospect 驗證 gates（OA active＋無 LINE STORE 貼圖店＋contact route） | session＋用戶 |
| 01/05–15 | B2B send window（kit＝`marketing-assets/b2b-kaigong-restart-queue.md`） | 用戶發送 |
| 01/08 | campaign 841 申請截止；01/26 上架窗開、02/10 閉 | 用戶申請／自動 |
| ~ anytime | Gumroad dashboard 拜訪一次：附 scope PDF＋貼 page copy（`marketing-assets/b2b-gumroad-page-copy.md`）；Ko-fi 公開性瀏覽器確認；Gumroad 3 草稿 publishing | 用戶 |
| 02/06 | CNY 貼圖 live 檢查；02/15 kaigong 檔期（schedule `schedule-3b53955c-148c-4049-867d-118a5a983a6f`） | session |

## 權威文件指針

- 發送 kit＋IP 衛生（102/95）＋post-send SOP：`marketing-assets/b2b-kaigong-restart-queue.md`
- 1 月新名單＋驗證 gates＋first-touch drafts：`marketing-assets/b2b-prospect-list-2027-01.md`
- B2B checkout hook：`marketing-assets/b2b-sprint-scope-and-delivery-contract.{md,pdf}`＋`b2b-gumroad-page-copy.md`
- 能力表（附件）：`marketing-assets/b2b-studio-capability-sheet.{html,pdf}`
- Kill-day：`reports/kill-precheck-2026-12-27.md`（agent）＋`kill-decision-card-2026-12-27.md`（用戶）
- 12/27 處理手冊：`reports/kill-day-1227-runbook.md`（sweep 到達時照此執行；護欄整併）
- 1 月時間軸整併：`reports/january-2027-execution-timeline.md`（所有 Jan gates 單一 chronological view）
- 12/26 驗證審計（rounds 60–116，含 commit refs）：`reports/verification-audit-2026-12-26.md`
- measurement：`scripts/line-sweep-api.py`、`scripts/line-earnings-probe.py`、`scripts/weekly-revenue-track.py`（週一 10:00）
- ledger：`data/revenue.json`（含 `b2b_commissions` scaffold＋`products_meta` split-brain guard）

## Invariants（任何 session 遵守）

- basalt（local LLM）永不 kill；H3 RAM gate（min 56 GiB）fails 時不繞過（勿用 `LINE_STICKER_SKIP_PREFLIGHT=1`）。
- B2B outbound 只引用目錄計數＋盤點日；永不引用銷量數字。
- sweep 計數契約：kill-precheck 讀 `status=="live"`；probe entry 保持 additive。
- 歷史文件（b2b-prospect-list.md、b2b-outreach-queue.md、b2b-chase-1206.md）帶 superseded banner；勿從中複製數值。
- `scripts/kill-precheck.py` 預設**拒絕覆寫**既有報告（--force 才可；12/26 實測 exit 2、brief hash 不變）— 12-27 brief 含手併內容，重產前須先 re-merge。
- `scripts/weekly-revenue-track.py` 同護欄（guard 在 fetch/write/push 之前；12/26 實測 exit 2、W52 與 gumroad-data hash 不變）— 週一手動 append 的 B2B／LINE 段不會被重跑吃掉；--force 才覆寫。
- 週收追蹤 cron：12/26 round 98 發現系統 crontab 無此項目（W52 為 12/21 10:00 最後一次自動產出；其後被某次清理移除）— 已重新安裝；**cron 目標＝`scripts/weekly-revenue-track.py`（有 guard）**，非 `weekly-track.sh`（legacy shell 版，繞過 guard）：`0 10 * * 1 flock -n /tmp/weekly-revenue-track.lock /usr/bin/python3 …/scripts/weekly-revenue-track.py >> /tmp/weekly-revenue-track.log 2>&1`；若再消失，重裝同一行（12/28 週一 10:00 為下次自動跑）。
- **Legacy wrapper 教訓（12/26 round 99）**：round 98 誤把 cron 指向 `weekly-track.sh`，dry-run 時它繞過 guard 覆寫了手併 W52 報告（92 行→39 行）並 push（1f5005a）— 已自 6d94505 還原報告；其 `research/bottlenecks/weekly-2026-W52.md` 屬 additive legacy 產出（與 W29 同類）保留。**勿將 weekly-track.sh 放入任何 scheduler。**
- 脚本寫入語義盤點（12/26 round 44）：`line-earnings-ingest.py`＝merge（保留所有既有 ledger keys）、`apply-clip-views.py`＝append（保歷史）、`line-sweep-api.py`＝只寫 /tmp argv 輸出 — 無其他覆寫危害；僅 kill-precheck／weekly-tracker 需 guard（已加）。