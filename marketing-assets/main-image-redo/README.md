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
  A_txt_320.png / A_txt_320.apng   已補氣泡文字的版本（PNG + 單幀 APNG ≤290KB）
  B_txt_320.png / B_txt_320.apng   同上
```

文字補上流程：`python3 add_bubble_text.py`（全 10 組）或 `python3 add_bubble_text.py 49510772`（指定組）。
flux-schnell 出圖為空氣泡（模型不會寫 CJK），文字由 `add_bubble_text.py` 事後疊上：
自動偵測最大近白氣泡區域 + `OVERRIDES` 手動 bbox（49451304/A、49510772/A 與角色白邊連成一片，
自動偵測 fill gate 擋掉，改用手動 bbox，五點近白 sanity check 通過才寫入）。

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

## 狀態（2026-11-29）

- [x] 10 組 A/B 出圖（1024×864 + 320×270）
- [x] 氣泡文字已自動補上 + 單幀 APNG（`*_txt_320.png` / `*_txt_320.apng`，20/20 變體，均 ≤290KB、320×270、frames=1）
- [ ] **剩最後一步（手動）**：上傳 LINE 創作者後台替換主圖；每組 A/B 各傳一半做 CTR 比對。
- [ ] 7 日後回傳 CTR 勝者，記入 `data/revenue.json` meta `baseline_ctr`。

## 下一步（手動）

1. 上傳各組 `*_txt_320.apng` 到 LINE 創作者後台替換主圖（每組 A/B 各傳一半做 CTR 比對）。
2. 7 日後回傳 CTR 勝者，記入 `data/revenue.json` meta `baseline_ctr`。
