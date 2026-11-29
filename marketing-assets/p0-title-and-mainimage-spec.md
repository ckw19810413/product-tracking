# P0 商店槓桿：標題關鍵字 + Top-10 主圖重做 + 每日免費包 Spec

- 日期：2026-11-29（sweep 時間 02:00–03:07 +08，`/tmp/sweep_67.json`）
- 現況快照：67 組在架、58 組銷售中（5 組 in_review/waiting、1 組 editing）、0 銷售、0 好友
- areaCodes 檢查：**PASS** — 全部 67 組皆含 TW/JP/TH（含全量約 100 國清單），P0 不需動 areaCodes
- 對應：`sticker-sales-playbook.md` §二 P0；KPI = 7 日內主圖 CTR 提升，主圖 CTR 是 LINE 商店四大槓桿之首

---

## 1. 標題關鍵字改寫（場景詞）

**規則**（LINE 搜尋以標題關鍵詞驅動）：
- 格式：`角色 IP（保留英文原名）＋ 2–4 個高流量場景詞`，空格分隔，總長 ≤ 30 字
- 場景詞優先序（TW 搜尋量邏輯）：上班 / 收到 / 晚安 / 日常 > 情話 / 撒嬌 / 約會 > 摸魚 / 嘴砲 / 催稿 > 摸頭 / 療癒 / 週末
- 系列包一律保留「Vol. 2 / 第二彈」標記（IP 規範：復用主題用第二彈命名）
- 在 Creator Dashboard 的「分地區名稱」欄填入 zh-TW 版本（英文原名保留作預設）

**Top-15 逐組改寫表**（其餘 52 組維持現狀，待 CTR 數據回來再批處理）：

| ID | 現行標題 | 建議 zh-TW 標題 |
|---|---|---|
| 49390325 | Grumpy Little Frog Office Chat | Grumpy Frog 上班摸魚 收到 催稿 日常對話 |
| 48303994 | Office Penguin Bobo: Work Replies | Office Bobo 上班族 打卡 收到 下班摸魚 |
| 48617027 | Mole Rat Zhouzhou: Chat Killer Replies | Mole Zhouzhou 收到 晚安 日常回訊 |
| 48590420 | Derpy Pigeon Gugu: Unhinged Replies | Derpy Pigeon 嘴砲 回擊 摸魚日常 |
| 49495462 | Mochi Shiba Soft Daily Life Vol. 2 | Mochi Shiba Vol.2 日常 摸頭 撒嬌 |
| 49464117 | Calico Dumpling Cat Daily | Calico 三花貓日常 摸頭 療癒 |
| 49451304 | Potato Duck Quirky Daily | Potato Duck 呆萌日常 收到 晚安 |
| 49510772 | Whale Paopao: Love Daily 3 Sweet Dates | Paopao Whale 情話 撒嬌 約會 |
| 49402751 | Peach Lop Bunny Sweet Daily | Peach Lop 撒嬌 情話 日常 |
| 49526726 | Wool Felt Tabby Cat Daily | Wool Felt 三花貓 摸魚 收到 日常 |
| 48384931 | Sloth Lanlan: Lazy Weekend, Animated | Sloth Lanlan 週末 慵懶 摸魚 |
| 48439349 | Pixel Squirrel Cuncun: Payday & Broke | Pixel Squirrel 發薪日 日常 嘴砲 |
| 48436188 | Clay Bunny Kunkun: Good Night | Clay Bunny Kunkun 晚安 日常 |
| 48321093 | Clay Piglet Dudu: Foodie, Animated | Clay Piglet Dudu 美食 日常 撒嬌 |
| 48293949 | Capybara Youyou: Calm & Chill, Animated | Capybara 卡皮巴拉 療癒 摸頭 日常 |

## 2. Top-10 主圖重做 Spec（flux-schnell @ 127.0.0.1:8188）

**主圖公式**：角色大頭特寫（佔畫面 60%+）＋ 1 個擬真對話氣泡（氣泡內容 = 該包核心場景詞，字大 readable）＋ 1 件場景道具 ＋ 高飽和純色背景。320×270、APNG ≤290KB（靜圖或 ≤3s 輕微動效）。

| # | ID / 角色 | prompt seed（flux-schnell） |
|---|---|---|
| 1 | 49390325 Grumpy Frog | `cute grumpy little frog sticker character, big head close-up, wearing tiny office shirt, speech bubble saying "收到", office desk prop, solid warm yellow background, kawaii sticker key visual, soft flat shading, 320x270` |
| 2 | 48303994 Office Penguin Bobo | `chubby office penguin character in business shirt, close-up, clock-in stamp prop, speech bubble "下班", solid blue background, kawaii sticker key visual, flat shading, 320x270` |
| 3 | 48617027 Mole Rat Zhouzhou | `adventurous mole-rat character with big eyes, close-up, phone with chat bubbles floating, speech bubble "收到", solid cream background, kawaii sticker key visual, 320x270` |
| 4 | 48590420 Derpy Pigeon Gugu | `derpy pigeon character with wild hair, close-up, speech bubble "哈", confetti sparkles, solid orange background, kawaii sticker key visual, 320x270` |
| 5 | 49495462 Mochi Shiba Vol.2 | `fluffy mochi-texture shiba inu, squished face, speech bubble "摸摸", heart particles, solid pink background, kawaii sticker key visual, 320x270` |
| 6 | 49464117 Calico Dumpling Cat | `chubby calico dumpling-shaped cat, round cheeks, speech bubble "喵", small fish prop, solid mint green background, kawaii sticker key visual, 320x270` |
| 7 | 49451304 Potato Duck | `quirky potato-shaped duck character, close-up, speech bubble "呆", small star prop, solid purple background, kawaii sticker key visual, 320x270` |
| 8 | 49510772 Whale Paopao | `round paopao-texture whale, blushing, heart speech bubble "喜歡你", ocean-blue solid background, kawaii sticker key visual, 320x270` |
| 9 | 49402751 Peach Lop Bunny | `peach-colored lop bunny, big soft ears, speech bubble "撒嬌", tiny peach prop, solid peach background, kawaii sticker key visual, 320x270` |
| 10 | 49526726 Wool Felt Tabby | `wool felt textured tabby cat, chunky plush look, speech bubble "收到", yarn ball prop, solid lavender background, kawaii sticker key visual, 320x270` |

**製片流程**：ComfyUI flux-schnell 出 320×270（空氣泡）→ `add_bubble_text.py` 事後疊 CJK 氣泡文字（自動偵測 + 必要時手動 bbox）→ 單幀 APNG ≤290KB → 上傳覆蓋主圖。每組 2 候選圖 A/B，7 日後比 CTR 留勝者。

**狀態（2026-11-29）**：Top-10 A/B 候選圖已生成並入庫 `marketing-assets/main-image-redo/{id}/A.png、B.png`（1024×864）+ `*_320.png`（320×270）+ **`*_txt_320.{png,apng}` 氣泡文字已自動補上（20/20 變體，均 320×270、單幀 APNG ≤290KB、近白 sanity 通過）**。剩最後一步：上傳 LINE 創作者後台替換主圖（每組 A/B 各傳一半做 CTR 比對）→ 7 日後比 CTR 留勝者。見該目錄 README。

## 3. 每日免費包 Spec（獲客貨幣，約 1 免費 : 4 付費）

- **結構**：5 包 × 8 貼圖，從既有素材裁切，零新增產製
  1. 上班包：收到 / 好 / 了解 / 摸魚 / 哈 / 嗯嗯 / 下班 / 摸魚中
  2. 情話包：喜歡你 / 撒嬌 / 抱抱 / 想你了 / 约会 / 晚安 / 早安 / 貼貼
  3. 嘴砲包：哈 / 啊？/ 真的？/ 666 / 服了 / 摸魚 / 嘴砲 / 回擊
  4. 療癒包：摸頭 / 抱抱 / 加油 / 辛苦了 / 晚安 / 深呼吸 / 抱抱你 / 睡吧
  5. 週末包：睡到自然醒 / 放電 / 出門 / 下午茶 / 追劇 / 摸魚 / 週末快樂 / 晚安
- **排程**：週一同款「上班包」上架（週四換「摸魚主題」）→ 每日商店首圖輪流；CTA 按鈕文案：「免費領取 → 解鎖 58 組完整貼圖」
- 免費包與 OA 加好友_funnel（playbook P2）共用素材，加好友後自動送「情話包」

## 4. 10 分鐘執行 Checklist（Creator Dashboard）

- [ ] 依 §1 改 15 組 zh-TW 標題（約 5 分）
- [ ] 依 §2 上傳 Top-10 新主圖（約 3 分；A/B 兩版先各傳一半）
- [ ] 依 §3 建 5 個免費包並輪流置首圖（約 2 分；若 5 包一次建不完，先建「上班包 + 情話包」）
- [ ] 截圖 CTR 基線（商店後台 → 每組 CTR / 瀏覽數），記入 `data/revenue.json` meta `baseline_ctr`（約 1 分）

## 5. 驗證與下一步

- 7 日回看：商店後台 CTR / 瀏覽數 vs 基線；主圖 A/B 勝者全量
- CTR 未動 → 換背景色饱和度再 A/B；仍不動 → 該組移出首圖輪播
- 完成後更新 `marketing-assets/sticker-sales-playbook.md` §二 P0 狀態為「done + baseline 時間戳」
