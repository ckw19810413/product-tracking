# Gumroad 貼圖包數位商品化 — 3 支 SKU 掛牌文案（send-ready）— 2026-11-29

> 用途：W49 下週行動項目「3 支 Gumroad SKU 掛牌（貼圖包數位商品化）」的完整素材。
> 帳號 `slashmaster6`（Kai Wei Chang，usd 幣制）已有 9 個 product；本檔新增 3 支貼圖數位包。
> 定位差異：Gumroad 賣的是**檔案下載**（高清 PNG/APNG + 桌布），買家用途是**手機/電腦桌布、聊天背景、個人素材收藏**；
> 與 LINE 貼圖商店的「加好友下載貼圖」是兩個商品，文案中明確區隔，避免分流 LINE 商店流量。
> 目標：Gumroad 渠道 NT$7k/月 ≈ 30 單/月（含既有 9 個 product 合計）。
> IP 衛生：全原創角色，授權條款只寫「個人使用」。

---

## 通用掛牌步驟（每支 SKU 約 5–10 分鐘）

1. `slashmaster6.gumroad.com/l` → Products → **Create product** → Digital product
2. 上傳 ZIP 檔（規格見下方「ZIP 打包規格」）＋ 封面圖（1200×628，建議角色特寫 + 大字標題）
3. 貼標題／描述／標籤（全可直接複製）
4. 價格設 **USD**（帳號幣制 usd；Gumroad 會自動換算顯示 NT$，下方 NT$ 為預估顯示值）
5. 設「free preview」= ZIP 內的 4 張試看圖（`preview/` 夾）
6. Publish → 複製 `/l/<slug>` 連結 → 寫入 `data/gumroad-urls.txt`（格式同既有 5 支：`<slug>  <url>  <上架日>`）
7. `data/revenue.json` 的 `products` 加條目（key：`gumroad_<slug>`，status: pending，price 用 USD）

---

## SKU #1 — 水蜜桃垂耳兔 甜心日常套組（Peach Lop Bunny Bundle）

- **角色**：Peach Lop Bunny（49575847 Vol.2 銷售中；49510772 Vol.1 銷售中）
- **slug**：`peach-bunny-bundle`
- **價格**：$9.50（≈NT$310）
- **標題**：
  `水蜜桃垂耳兔 甜心日常套組 — 80 張高解析貼圖 PNG + 動態 APNG + 手機桌布（個人使用）`
- **描述**：

```
水蜜桃垂耳兔，最溫柔的軟萌日常。

這是 80 張原創角色貼圖的數位套組（兩彈完整），不是 LINE 商店的加好友下載版 —
這裡給你的是「檔案本身」：高清 PNG、動態 APNG 動畫、手機桌布直出，
可以直接當手機／電腦桌布、聊天背景、個人素材收藏。

🎀 包含內容：
• 80 張貼圖 PNG（512×512 高解析，透明背景）
• 其中 12 張附 APNG 動態版（會動的小表情）
• 4 支手機桌布（1080×1920，角色 + 情境配色）
• 1 組桌布 PNG（1920×1080）
• 授權說明（個人使用，含商用界線說明）

✅ 為什麼值得买：
• 全部原創角色，IP 乾淨，無第三方授權疑慮
• 同一角色 80 張情境完整（日常、節慶、甜心場景）
• 檔案即下即用，不用再等 LINE 審核上架

💡 想要 LINE 聊天直接用？LINE 貼圖商店另有正式上架版（store.line.me/stickershop/author/6564520）。
本套組賣「檔案」，LINE 商店賣「聊天體驗」，兩邊不衝突。
```

- **標籤**：`sticker` `digital-download` `kawaii` `bunny` `wallpaper` `apng` `cute-animals` `原創角色`
- **封面圖文案**：主「水蜜桃垂耳兔 · 80 張套組」副「PNG + APNG + 桌布｜個人使用」風格：粉桃色系、角色大特寫

---

## SKU #2 — 麻糬柴犬 軟萌日常套組（Mochi Shiba Bundle）

- **角色**：Mochi Shiba（49495462 Vol.2 銷售中；49342233 Vol.1 審核中）
- **slug**：`mochi-shiba-bundle`
- **價格**：$7.50（≈NT$240）
- **標題**：
  `麻糬柴犬 軟萌日常套組 — 40 張高解析貼圖 PNG + 動態 APNG + 桌布（個人使用）`
- **描述**：

```
軟軟糯糯的麻糬柴犬，柴犬控必收的軟萌日常。

40 張原創角色貼圖數位套組，高清 PNG + 部分 APNG 動態版 + 手機桌布，
即下即用：手機／電腦桌布、聊天背景、個人素材收藏。

🐶 包含內容：
• 40 張貼圖 PNG（512×512，透明背景）
• 8 張 APNG 動態版
• 4 支手機桌布（1080×1920）
• 1 組桌布 PNG（1920×1080）
• 授權說明（個人使用）

✅ 亮點：柴犬 + 軟萌路線，桌面置放、聊天背景都適配；全部原創，IP 乾淨。

💡 LINE 聊天正式版另有上商店渠道（store.line.me/stickershop/author/6564520）；
本套組是「檔案下載」商品。第二彈（Vol.1）上架 LINE 後會作為更新免費送給已買者。
```

- **標籤**：`sticker` `shiba` `digital-download` `kawaii` `wallpaper` `apng` `dog` `原創角色`
- **封面圖文案**：主「麻糬柴犬 · 40 張套組」副「PNG + APNG + 桌布｜個人使用」風格：奶油色柴犬特寫

---

## SKU #3 — 辦公室厭世動物 情緒貼圖大全（Office Moods Bundle）★旗艦

- **角色**：厭世水豚（49360002 Vol.1 銷售中、49513803 Vol.2 審核中）＋ 微厭世青蛙（49390325、49558286 皆銷售中）
- **slug**：`office-moods-bundle`
- **價格**：$16（≈NT$520）— 160 張 4 包，單張價最低
- **標題**：
  `辦公室厭世動物 情緒貼圖大全 — 水豚＋青蛙 160 張 PNG／APNG 全套（個人使用）`
- **描述**：

```
上班吐槽、摸魚求生、開會裝忙 — 厭世水豚和微厭世青蛙替你全說了。

辦公室情緒系貼圖大全：水豚 40＋水豚 40＋青蛙 40＋青蛙 40 ＝ 160 張，
高清 PNG + APNG 動態版 + 桌布，一次收齊「上班族情緒代餐」。

🐹 包含內容：
• 160 張貼圖 PNG（512×512，透明背景）
• 24 張 APNG 動態版
• 8 支手機桌布（水豚／青蛙各 4）
• 2 組桌布 PNG（1920×1080）
• 授權說明（個人使用）

✅ 為什麼是旗艦包：
• 兩大角色、四彈完整，情境最齊（上班、摸魚、節慶、吐槽）
• 160 張全套，單張成本三套中最低
• 「情緒貼圖」是辦公桌／聊天背景最高頻需求，轉送同事也合適（個人使用範圍內）

💡 LINE 聊天正式版各有上商店渠道；本套組是檔案下載版。
```

- **標籤**：`sticker` `office` `capybara` `frog` `meme` `digital-download` `wallpaper` `apng` `原創角色`
- **封面圖文案**：主「辦公室厭世動物 · 160 張大全」副「水豚＋青蛙｜PNG + APNG + 桌布」風格：灰藍辦公桌色系 + 兩角色並排

---

## ZIP 打包規格（每支 SKU 同一結構，用現產出素材組）

```
<slug>/
├── stickers/            # 40 或 80/160 張 512×512 PNG（透明背景）
├── animated/            # APNG 動態版（各 SKU 張數如上）
├── wallpaper/
│   ├── phone_1080x1920/ # 桌布
│   └── desktop_1920x1080/
├── preview/             # 4 張試看圖（設為 free preview）
└── LICENSE.txt          # 個人使用授權 + 原創聲明
```

- 素材來源：cowork 產出的貼圖包成品（各角色 pack 輸出夾）＋ 桌布可從 1024×864 A/B 主圖裁切/重出 1080×1920 版
- 單檔 ZIP ≤ 50MB（Gumroad 免費方案限制內；APNG 多時用 zip 壓縮）
- LICENSE.txt 模板：「All characters are original. Personal use only. Redistribution / resale prohibited. LINE 商店版另售，本套組不含金流渠道之外之授權。」

---

## 掛牌後追蹤（與既有 5 支同流程）

1. `data/gumroad-urls.txt` 加 3 行；`data/revenue.json` `products` 加 3 條目（status: pending → on_sale）
2. 每週一 Gumroad 報告（W49 排程中）會帶入這 3 支的點擊／銷售
3. KPI：3 支合計目標 ≥25 單/月 → 約 NT$5.5k＋既有 product ≈ NT$7k/月渠道目標

---
Built by @slashman413 · [Kofi](https://ko-fi.com/ytstories0413)

---

## 2026-12-26 資產盤點 — 文件範圍 vs 實際存量（掛牌前必讀）

> 結論：**三支 SKU 依本文原範圍皆無法誠實掛牌**。素材存量與文案承諾差距過大，且文件中的角色 set-id 有誤。
> 建議：先推高產出槓桿（Custom LINE Sticker Set 服務上架、B2B 外聯、LINE 目錄複利），bundle 列為第二優先。

### 逐支差距

| SKU | 文件承諾 | 實際存量（12/26 盤點） | 差距 |
|---|---|---|---|
| #1 Peach Lop Bunny $9.50 | 80 PNG（vol1+vol2）+ 12 APNG + 桌布 | **本地素材為零**（無 pack 目錄）；文件 set-id 有誤：49510772 實為 Whale Paopao Love Daily 3，非 Peach vol1。實際 Peach 為 49402751 / 49575847 / 49590108 / 50171823 | 全缺；需重建素材 |
| #2 Mochi Shiba $7.50 | 40 PNG + 8 APNG + 桌布 | vol2 zip 存在（40 PNG，實際解析度 202–228×320 透明底，**0 APNG**）；vol1 素材缺失（NOTE.md：artifact 已不在磁碟） | APNG  nonexistent；vol1 缺 |
| #3 Office Moods $16 | 160 PNG（4 包）+ 24 APNG + 桌布 | 僅 2/4 包有 zip：capy vol2（49513803，LINE  rejects 但檔案屬我們）+ frog vol1（49390325）；capy vol1、frog vol2 缺 | 80/160；APNG 0 |

### 文案不實之處（掛牌前必改）
1. **「512×512 高解析」不實**：LINE 上傳規格檔案實際為 變寬×320px 透明 PNG（實測 202–280×320）。
2. **APNG 張數不實**：靜態 pack zip 內 0 支 APNG；現有動態檔僅 main-image-redo/ 的 A/B 主圖 APNG（每組 2 支）。
   （procedural APNG 可對任意 pack 生成——CNY-2027  precedent——不需 H3。）
3. **桌布不存在**：需從 A/B 主圖生成 1080×1920 版。
4. **#1 的 set-id 引用錯誤**（见上表）。

### 重建 missing artifacts 的路徑（若要做）
- mochi vol1 / capy vol1：prompt_manifest 已失（NOTE.md），重产 = 新圖（非同款貼圖）→ 與 LINE 架上版本不一致，不建議。
- 替代： scrape LINE 商店頁圖（解析度不確定、工時不明）。
- frog vol2 / Peach 全部：本地無 zip；需重跑產線或 scrape。

### 建議優先序（對 $10K/月 目標的槓桿排序）
1. **Custom LINE Sticker Set 服務**（$79–189/單）：產品已完整（文案/變體/預覽齊），仅差 dashboard 一鍵 publish（API 不支援 published 欄位，12/26 實測）。
2. **B2B sprint $2,500**：cover ✓（public-files CDN 已验证）、rich content ✓（現行 intentional 文案）、price ✓、tags ✓；仅差 onboarding PDF  attachment（dashboard 拖檔，`marketing-assets/b2b-sprint-onboarding-kit.pdf`）。
3. **LINE 目錄複利**：95 組銷售中（12/26 盤點：目錄 107 條），每日 sweep 追蹤。
4. Bundle SKU：低產出槓桿（$7.5–16 × 少量），待素材重建再議，或改「40 PNG 誠實包」低價重定位。
