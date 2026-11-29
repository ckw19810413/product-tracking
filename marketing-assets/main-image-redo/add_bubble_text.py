#!/usr/bin/env python3
"""補氣泡文字 + 導出 APNG（main-image-redo 用）。

用法:
  python3 add_bubble_text.py [set_dir ...]     # 預設：本目錄下全部 set 目錄
  python3 add_bubble_text.py 49390325 ...      # 只處理指定的 set 目錄

對每個 set 目錄的 {A,B}_320.png：
  1. 偵測最大的「近白低飽和」連通區域 = 氣泡（排除貼紙角色白邊：fill-ratio/位置評分）
  2. 在氣泡 bbox 內自動排版文字（Noto Sans CJK TC Bold，深灰字）
  3. 輸出 {v}_txt_320.png（320×270 RGBA）與 {v}_txt_320.apng（單格 APNG，≤290KB）

文字內容取自 p0-title-and-mainimage-spec.md §2 表格第 2 欄（該包核心場景詞）。
若偵測不到氣泡 → 該 variant 標記 SKIP（需手動補字），其餘正常輸出。
"""
import os, re, struct, sys, zlib
from PIL import Image, ImageDraw, ImageFont

# spec §2 核心場景詞（set id → 文字）
TEXT_MAP = {
    "49390325": "收到",
    "48303994": "下班",
    "48617027": "收到",
    "48590420": "哈",
    "49495462": "摸摸",
    "49464117": "喵",
    "49451304": "呆",
    "49510772": "喜歡你",
    "49402751": "撒嬌",
    "49526726": "收到",
}
# 氣泡與貼紙白邊連成一塊、自動偵測 fill gate 擋掉時的手動 bbox（minx, miny, maxx, maxy @320×270）
OVERRIDES = {
    ("49451304", "A"): (65, 35, 145, 110),
    ("49510772", "A"): (36, 68, 104, 109),
}
FONT_PATH = "/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc"
MIN_AREA = 900          # 氣泡最小像素面積
MAX_AREA = 26000       # 氣泡最大像素面積（320×270 畫面）
TEXT_COLOR = (40, 36, 32, 255)


def find_tc_index():
    """挑 NotoSansCJK-Black.ttc 裡 TC 的 face index。"""
    for i in range(8):
        try:
            name = ImageFont.truetype(FONT_PATH, 12, index=i).getname()
        except Exception:
            break
        if "TC" in name[0].upper():
            return i
    return 0


TC_INDEX = find_tc_index()


def largest_bubble_mask(img):
    """回傳最大近白低飽和連通區域的 mask（numpy-free BFS）。"""
    px = img.load()
    w, h = img.size
    mask = [[False] * w for _ in range(h)]
    for y in range(h):
        for x in range(w):
            r, g, b = px[x, y][:3]
            if r > 232 and g > 232 and b > 232 and (max(r, g, b) - min(r, g, b)) < 30:
                mask[y][x] = True
    seen = [[False] * w for _ in range(h)]
    best = None
    for y0 in range(h):
        for x0 in range(w):
            if not mask[y0][x0] or seen[y0][x0]:
                continue
            # BFS
            comps = []
            q = [(x0, y0)]
            seen[y0][x0] = True
            minx = maxx = x0
            miny = maxy = y0
            while q:
                cx, cy = q.pop()
                comps.append((cx, cy))
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nx, ny = cx + dx, cy + dy
                    if 0 <= nx < w and 0 <= ny < h and mask[ny][nx] and not seen[ny][nx]:
                        seen[ny][nx] = True
                        q.append((nx, ny))
                        minx = min(minx, nx); maxx = max(maxx, nx)
                        miny = min(miny, ny); maxy = max(maxy, ny)
            area = len(comps)
            if area < MIN_AREA or area > MAX_AREA:
                continue
            bw, bh = maxx - minx + 1, maxy - miny + 1
            fill = area / (bw * bh)
            ar = bw / bh
            cx, cy = (minx + maxx) / 2, (miny + maxy) / 2
            # 評分：fill 高、接近圓（fill≈0.785）、偏上畫面、面積合理
            score = fill * 2.0 + min(fill / 0.785, 1.0)
            score += max(0.0, (h / 2 - cy) / h) * 1.2       # 偏上加分
            if 0.45 <= ar <= 2.2 and fill > 0.45:
                if best is None or score > best[0]:
                    best = (score, minx, miny, maxx, maxy, area, comps)
    if best is None:
        return None
    _, minx, miny, maxx, maxy, _, _ = best
    bm = Image.new("L", (w, h), 0)
    for cx, cy in best[6]:
        bm.putpixel((cx, cy), 255)
    return bm


def fit_text(draw, text, minx, miny, maxx, maxy, maxsize, minsize=12):
    """在 bbox 內自動排版，回傳最終 size。"""
    pad_x, pad_y = 0.10 * (maxx - minx), 0.14 * (maxy - miny)
    box_w = (maxx - minx) - 2 * pad_x
    box_h = (maxy - miny) - 2 * pad_y
    for size in range(int(maxsize), minsize - 1, -2):
        f = ImageFont.truetype(FONT_PATH, size, index=TC_INDEX)
        tw, th = draw.textbbox((0, 0), text, font=f)[2:]
        if tw <= box_w and th <= box_h:
            cx, cy = (minx + maxx) / 2, (miny + maxy) / 2
            draw.text((cx, cy), text, font=f, fill=TEXT_COLOR, anchor="mm")
            return size
    return None


def single_frame_apng(img):
    """把 320×270 RGBA 圖封成單格 APNG（PNG + acTL）。"""
    w, h = img.size
    rawdata = img.tobytes("raw", "RGBA")  # unfiltered: each row = w*4 bytes
    rowsize = w * 4
    raw = b"".join(b"\x00" + rawdata[i * rowsize:(i + 1) * rowsize] for i in range(h))
    ihdr = struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0)
    actl = struct.pack(">II", 1, 0)

    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)

    fctl = struct.pack(">IIIIIHHBB", 0, w, h, 0, 0, 0, 0, 0, 0)  # seq,w,h,x,y, delay 0/0, disposal, blend
    out = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"acTL", actl) + chunk(b"fcTL", fctl)
    out += chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b"")
    return out


def process_set(d):
    sid = os.path.basename(os.path.abspath(d))
    text = TEXT_MAP.get(sid)
    if text is None:
        print(f"SKIP {sid}: no text in TEXT_MAP")
        return
    ok = []
    for v in ("A", "B"):
        src = os.path.join(d, f"{v}_320.png")
        if not os.path.exists(src):
            print(f"WARN {sid}/{v}: {src} missing")
            continue
        img = Image.open(src).convert("RGBA")
        if img.size != (320, 270):
            img = img.resize((320, 270), Image.LANCZOS)
        out_png = os.path.join(d, f"{v}_txt_320.png")
        out_apng = os.path.join(d, f"{v}_txt_320.apng")
        box = OVERRIDES.get((sid, v))
        m = None
        if box:
            px = img.load()
            minx, miny, maxx, maxy = box
            # sanity: corners (inset 4px) + center must be near-white
            pts = [(minx + 4, miny + 4), (maxx - 4, miny + 4), (minx + 4, maxy - 4),
                   (maxx - 4, maxy - 4), ((minx + maxx) // 2, (miny + maxy) // 2)]
            if all(px[x, y][:3] and all(c > 232 for c in px[x, y][:3]) for x, y in pts):
                m = box
                print(f"NOTE {sid}/{v}: override box {box} (near-white sanity OK)")
            else:
                print(f"NOTE {sid}/{v}: override box {box} FAILED near-white sanity, falling back")
        if m is None:
            bm = largest_bubble_mask(img)
            if bm is None:
                print(f"SKIP {sid}/{v}: no bubble detected (manual text needed)")
                continue
            m = bm.getbbox()
        # 用 bbox 外縮放一點，避免文字壓到氣泡描邊
        minx, miny, maxx, maxy = m
        draw = ImageDraw.Draw(img)
        maxsize = int(0.62 * (maxy - miny))
        size = fit_text(draw, text, minx + 2, miny + 2, maxx - 2, maxy - 2, maxsize)
        if size is None:
            print(f"SKIP {sid}/{v}: text '{text}' does not fit")
            continue
        img.save(out_png)
        with open(out_apng, "wb") as f:
            f.write(single_frame_apng(img))
        sz = os.path.getsize(out_apng)
        assert sz <= 290_000, f"{sid}/{v}: APNG {sz}B > 290KB"
        print(f"OK   {sid}/{v}: text '{text}' size={size} bbox={m} apng={sz}B")
        ok.append(v)
    if not ok:
        print(f"FAIL {sid}: no variant succeeded")
        sys.exit(1)


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    args = sys.argv[1:]
    if args:
        dirs = [os.path.join(here, a) for a in args]
    else:
        dirs = [os.path.join(here, p) for p in sorted(os.listdir(here))
                if os.path.isdir(os.path.join(here, p)) and re.fullmatch(r"\d+", p)]
    for d in dirs:
        if not os.path.isdir(d):
            print(f"WARN {d}: not a dir")
            continue
        process_set(d)
