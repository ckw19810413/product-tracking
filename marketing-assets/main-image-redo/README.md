# 主圖重做候選（Top-10 A/B）

產生日期：2026-11-29（ComfyUI flux1-schnell, 1024×864 → LANCZOS 縮放 320×270）
依據：`p0-title-and-mainimage-spec.md` §2 主圖公式（大頭特寫 + 1 個氣泡 + 1 個道具 + 高飽和純色背景）。

## 目錄結構

```
{line_set_id}/
  A.png        候選 A（1024×864, seed 20261129）
  B.png        候選 B（1024×864, seed 30261129）
  A_320.png    320×270 縮圖（LINE 主圖尺寸）
  B_320.png    同上
```

## 10 組候選

| LINE Set ID | 角色 | 主題 |
|---|---|---|
| 49390325 | Grumpy Frog（臭臉蛙） | 上班摸魚 |
| 48303994 | Office Penguin Bobo（上班族企鵝） | 打卡摸魚 |
| 48617027 | Mole Rat Zhouzhou（鼴鼠周周） | 打工人 |
| 48590420 | Derpy Pigeon Gugu（呆鴿咕咕） | 摸魚日常 |
| 49495462 | Mochi Shiba Vol.2（麻糬柴犬第二彈） | 療癒 |
| 49464117 | Calico Dumpling Cat（三花湯包貓） | 可愛療癒 |
| 49451304 | Potato Duck（馬鈴薯鴨） | 療癒 |
| 49510772 | Whale Paopao（鯨魚泡泡） | 療癒 |
| 49402751 | Peach Lop Bunny（桃子垂耳兔） | 療癒 |
| 49526726 | Wool Felt Tabby（毛毡虎斑貓） | 手作風 |

## 下一步（手動）

1. 每組挑 1 張 A/B，手動補上氣泡文字（場景關鍵詞，如「收到」「摸魚中」）。
2. 轉 APNG（320×270，≤290KB）。
3. 上傳 LINE 創作者後台替換主圖；每組 A/B 各傳一半做 CTR 比對。
4. 7 日後回傳 CTR 勝者，記入 `data/revenue.json` meta `baseline_ctr`。
