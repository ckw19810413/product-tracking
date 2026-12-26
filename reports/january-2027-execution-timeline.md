# January 2027 execution timeline（整合；12/26 預製）

> 單一時間軸整併所有 1 月 gate；細節指針見各列「依賴」。owner：session＝本 goal session；用戶＝需要真人動作。
> 前提：12/27 kill-day 決定為 (a) 或 (a+b)；若 (c) kill 貼圖線，則 LINE 生產列（CNY 上架檢查、kaigong）作廢，B2B 列不變。

| 日期 | 動作 | owner | 依賴／指針 |
|---|---|---|---|
| 01/01–10 | 12 月檔期 LINE revenue-share 自動入帳（probe additive entry；期間結算窗） | 自動 | `scripts/line-earnings-probe.py`；`data/line-earnings.json` |
| 01/04 前 | B2B prospect 驗證 gates：OA active＋無 LINE STORE 貼圖店＋contact route（7 家新名單） | session＋用戶 | `marketing-assets/b2b-prospect-list-2027-01.md` §驗證 gates |
| 01/05–15 | B2B send window：first-touch 3 家 drafted＋shared 追加段；發送後 SOP 待命 | 用戶發送 | `marketing-assets/b2b-kaigong-restart-queue.md` |
| 01/08 | campaign 841（羊年賀歲）申請截止；CNY 包 participation 確認 | 用戶申請 | campaign 841；CNY 草稿 50660790/50660818 |
| 01/08 前後 | Gumroad dashboard 拜訪（anytime 亦可）：附 scope PDF×2＋貼 page copy×2；Ko-fi 公開性瀏覽器確認 | 用戶 | `marketing-assets/b2b-gumroad-page-copy.md`；`marketing-assets/b2b-sprint-scope-and-delivery-contract.pdf` |
| 01/10–15 | kaigong 包產出（12h rotation；若 B2B 開案則企業版） | session | `production/pack-specs/kaigong-pack-spec.md` |
| 01/16 | kaigong 提交 LINE（審查 1–3 週）；草稿建立時明示 `--campaign <id>` 或明示 opt-out（853 適配評估見 spec §6） | session | spec §1/§6；rc-5 標題規則見 `~/.cowork/artifacts/build-cny-2027/DRAFT_UPLOAD.md` |
| 01/26 | CNY 上架窗開（campaign 841 listing 01/26–02/10）；live 檢查＋store 連結驗證 | session | campaign 841；sweep |
| 每週一 10:00 | 週報自動產出（2027/01 Mondays＝04/11/18/25）；B2B／LINE 段自首 send 後的第一份週報起手動 append（預期 ≥01/11） | 自動＋session | `scripts/weekly-revenue-track.py`（guard 已加）；queue SOP |
| 02/06 | CNY 乙未；開工季開始 | — | — |
| 02/08–15 | kaigong 上架窗 | session | spec §1 |
| 02/15 09:00 | kaigong slot reminder：查 b2b_commissions 開案與否；有案走企業版、無案自有目錄上架 | 自動觸發＋session | `schedule-3b53955c-…`；spec §5 |

## 用戶 pending（與日期無關，anytime）

- Kill-day 決定（12/27）；credential 輪換（IG 密碼＋TOTP、Bluesky；STATUS.md 安全旗標）
- Gumroad 3 草稿 publishing；TikTok credentials（若選 (b)）；AdSense／GA4／Pages dashboard 數值回報（可選）