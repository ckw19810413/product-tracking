# LINE Cookie 刷新 Runbook（11/30）

唯一使用者動作：於 `http://localhost:6868/line-login.html` 重新登入，
會自動覆寫 `~/.priv/line_creators_cookies.json`（18 cookies；本檔是 LINE 創作者自動化的唯一來源，cookie-only，不用 playwright）。

## 確認 cookie 已更新
```bash
stat -c '%y' ~/.priv/line_creators_cookies.json   # mtime 應為剛登入時間
```

## 代理端序列（cookie 刷新後照此執行）
1. `python3 scripts/line-earnings-probe.py`（exit 0 = live；3 = 仍舊失效，回上面重登）
2. `python3 scripts/line-earnings-ingest.py`（把 live payload 併入 `data/revenue.json` 的 `line_earnings`）
3. 檢查首次 live payload 結構，若摘要欄位映射不足，補 `research/line-earnings-api.md` 的端點表
4. 補傳 W49 記錄的 4 個待上傳 pack（`reports/weekly-2026-W49.md`「產線上傳佇列」；peach-bunny 取 1203 版本）— 由 cowork 產線重跑
5. sweep 新組數 + 審查狀態 → 更新 `data/revenue.json` 的 `line_sticker_sets` / `_meta`，定稿 W50 報告

## 解鎖的下游
- 真實 LINE 收益數據（目前 0 銷售、0 營收，帳本無法驗證首筆成交）
- cowork LINE 上傳管線（11/28 起 rc 5/3 阻塞 3 日）
- CNY B2B 案 12/12 hard deadline 前可再推 2 組新包入審查
