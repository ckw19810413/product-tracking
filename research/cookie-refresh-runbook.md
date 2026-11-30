# LINE Cookie 刷新 Runbook（11/30）

唯一使用者動作：於 `http://localhost:6868/line-login.html` 重新登入，
會自動覆寫 `~/.priv/line_creators_cookies.json`（18 cookies；本檔是 LINE 創作者自動化的唯一來源，cookie-only，不用 playwright）。

## 確認 cookie 已更新（以服務狀態為準，勿只看 mtime）
```bash
curl -s http://localhost:6868/line-login/status.json | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['status'])"
# LOGGED_IN = 掃描完成、cookie 已寫回檔案 → 進入代理端序列
# WAITING_SCAN / PIN_REQUIRED = 尚未完成 → 等使用者掃描
```
注意：服務重啟或 QR 刷新時也可能重寫 cookie 檔（例：11/30 13:31 重啟，
檔從 18 收縮為 16 個 cookie，但 probe 仍 exit 3）——mtime 變化 ≠ 登入成功。
真正的完成訊號是 status=LOGGED_IN 且 `line-earnings-probe.py` exit 0。

## 代理端序列（cookie 刷新後照此執行）
1. `python3 scripts/line-earnings-probe.py`（exit 0 = live；3 = 仍舊失效，回上面重登）
2. `python3 scripts/line-earnings-ingest.py`（把 live payload 併入 `data/revenue.json` 的 `line_earnings`）
3. 檢查首次 live payload 結構，若摘要欄位映射不足，補 `research/line-earnings-api.md` 的端點表
4. 補傳 W49 記錄的 4 個待上傳 pack（`reports/weekly-2026-W49.md`「產線上傳佇列」；peach-bunny 取 1203 版本）— 由 cowork 產線重跑
5. sweep 新組數 + 審查狀態 → 更新 `data/revenue.json` 的 `line_sticker_sets` / `_meta`，定稿 W50 報告

## 觸發 3 個 one-shot pack（cookie 刷新後、審查窗口 01/10 前依序執行）
```bash
WF=/home/wayne/workspace/forgejo/wayne/line-sticker-workflow
# 12: 北極熊休休 NYE 24 張（NT$72 階梯，含 5 個 APNG 位置）
python3 "$WF/scripts/run_scheduled_pack.py" --work-dir ~/.cowork/artifacts/ --outputs-dir ~/.cowork/outputs/ --theme-index 12 --upload-mode submit
# 13: 厭世水豚回覆包 16 張（NT$60 L2 例外階梯）
python3 "$WF/scripts/run_scheduled_pack.py" --work-dir ~/.cowork/artifacts/ --outputs-dir ~/.cowork/outputs/ --theme-index 13 --upload-mode submit
# 14: 北極熊休休 免費 8 張（漏斗入口，交叉導流付費 24 張版）
python3 "$WF/scripts/run_scheduled_pack.py" --work-dir ~/.cowork/artifacts/ --outputs-dir ~/.cowork/outputs/ --theme-index 14 --upload-mode submit
```
- `--count` 可省略：catalog 內每主題的 `count` key（24/16/8）會覆蓋 `--count` 旗標（Cowork task JSON 硬編碼 `--count 40`，故須在 runner 端強制）。
- one-shot 語義：該 slug 在 `~/.cowork/line-sticker-runs.jsonl` 出現首筆 `upload_rc==0` 記錄後，12h cron 會自動跳過該主題（印 skip、`skipped_one_shot:true`、exit 0），不會重產重複標題包；retire 只需可選刪除 catalog 索引 12–14 的 entries。

## 3 個 one-shot pack 的注意事項（APNG / 階梯）
- **APNG**：24 張 NYE 包產出後，對 build 跑 `python3 $WF/scripts/generate_dynamic.py --ids 8,9,14,19,23`（minimax_h3 後端 :8189，Pillow procedural fallback）；產 `dynamic/apng/*.png` + `dynamic_manifest.json`（查 `backend_used`/`fallback_reason`）。LINE 動態貼圖是獨立商品類型，須於 LINE dashboard 另行送審，static ZIP 上傳不含 APNG。
- **價格階梯**：NT$72 / NT$60 / 免費只能在 LINE dashboard billing setup 指派（管線無 price flag）；上傳後 3 包都先歸 49541865 家族 billing。
- 3 包皆走 `configs/theme_rotation.json` 索引 12–14（`one_shot: true`），產出排程：NYE 12/03–05、reply 12/05–07、free 12/12–15（spec 檔 `production/pack-specs/`）。

## 解鎖的下游
- 真實 LINE 收益數據（目前 0 銷售、0 營收，帳本無法驗證首筆成交）
- cowork LINE 上傳管線（11/28 起 rc 5/3 阻塞 3 日）
- CNY B2B 案 12/12 hard deadline 前可再推 2 組新包入審查
