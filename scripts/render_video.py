# -*- coding: utf-8 -*-
"""
Clean HD 720p educational video renderer & roadmap splitter.

Key upgrades:
  1. NO burned-in dark subtitle/script dock on the video canvas — full,
     unobstructed 1280x720 visuals. Toggleable live bilingual karaoke script
     is rendered cleanly in videos.html (Off / Below Video / Overlay).
  2. Fixed D3 Differentiation layout: orthogonal top-bus routing (zero arrow
     crossings through cards) and generous card heights (Level 1: 220px).
  3. Splits into 7 standalone roadmap videos (Ngày 1 → Ngày 6b) PLUS the
     updated full master video (gemini-educator-masterclass.mp4).
  4. 2-pass linear loudnorm to -14 LUFS (TP -1.0 dBFS) on every output video.
  5. Strict non-overlapping, short 2-line wrapped WebVTT files for every video.
"""
import json
import math
import re
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(r"D:\UDEMY\GG_CER")
CACHE_DIR = ROOT / ".cache" / "video_build"
BEAT_DIR = CACHE_DIR / "beats"
PARTS_AUDIO_DIR = CACHE_DIR / "parts_audio"
OUT_WEB = ROOT / "assets" / "videos"
PARTS_OUT = OUT_WEB / "parts"

for d in (PARTS_AUDIO_DIR, OUT_WEB, PARTS_OUT):
    d.mkdir(parents=True, exist_ok=True)

sys.path.insert(0, str(ROOT / "scripts"))
from lesson_data import CHAPTERS, KEYWORDS

W, H = 1280, 720
FPS = 18

FONT_REG = r"C:\Windows\Fonts\segoeui.ttf"
FONT_BOLD = r"C:\Windows\Fonts\segoeuib.ttf"
FONT_SEMI = r"C:\Windows\Fonts\seguisb.ttf"
FONT_MONO = r"C:\Windows\Fonts\consolab.ttf"

_FONT_CACHE = {}

PART_META = [
    {
        "part_num": 1,
        "slug": "part-01-intro",
        "day_label": "Ngày 1",
        "phase_label": "Giai đoạn 1 · Khởi động",
        "short_nav": "P1",
        "study_link": "./viewer.html?doc=01_Gemini_Certified_Educator/CHEAT_SHEET.md",
        "study_label": "Cheat Sheet 1 trang",
        "practice_link": "./viewer.html?doc=00_14_DAY_EXAM_CLUSTER/02_QUY_CHUAN_EXAM_CHECKLIST.md",
        "practice_label": "Checklist thi chuẩn",
    },
    {
        "part_num": 2,
        "slug": "part-02-d1-genai",
        "day_label": "Ngày 2",
        "phase_label": "Giai đoạn 1 · Khóa nền tảng",
        "short_nav": "D1",
        "study_link": "./viewer.html?doc=01_Gemini_Certified_Educator/STUDY_GUIDE.md",
        "study_label": "Study Guide D1",
        "practice_link": "./FLASHCARDS_TONG_HOP.html",
        "practice_label": "Flashcards D1",
    },
    {
        "part_num": 3,
        "slug": "part-03-d2-parts",
        "day_label": "Ngày 3",
        "phase_label": "Giai đoạn 1 · Khóa nền tảng",
        "short_nav": "D2",
        "study_link": "./viewer.html?doc=01_Gemini_Certified_Educator/PRACTICE_TEST.md",
        "study_label": "Câu 7–13 (D2)",
        "practice_link": "./FLASHCARDS_TONG_HOP.html",
        "practice_label": "Flashcards PARTS",
    },
    {
        "part_num": 4,
        "slug": "part-04-d3-tools",
        "day_label": "Ngày 4",
        "phase_label": "Giai đoạn 1 · Khóa nền tảng",
        "short_nav": "D3",
        "study_link": "./viewer.html?doc=01_Gemini_Certified_Educator/STUDY_GUIDE.md",
        "study_label": "Study Guide D3",
        "practice_link": "./00_14_DAY_EXAM_CLUSTER/07_HARD_TRAP_DRILL_EN.html",
        "practice_label": "Ghép công cụ (Drill)",
    },
    {
        "part_num": 5,
        "slug": "part-05-d4-notebooklm",
        "day_label": "Ngày 5",
        "phase_label": "Giai đoạn 1 · Khóa nền tảng",
        "short_nav": "D4",
        "study_link": "./viewer.html?doc=01_Gemini_Certified_Educator/STUDY_GUIDE.md",
        "study_label": "Study Guide D4",
        "practice_link": "./01_Gemini_Certified_Educator/QUIZ_INTERACTIVE.html",
        "practice_label": "Quiz ôn nhanh",
    },
    {
        "part_num": 6,
        "slug": "part-06-d5-privacy",
        "day_label": "Ngày 6a",
        "phase_label": "Giai đoạn 2 · Bảo mật & Đạo đức",
        "short_nav": "D5",
        "study_link": "./viewer.html?doc=01_Gemini_Certified_Educator/STUDY_GUIDE.md",
        "study_label": "Study Guide D5",
        "practice_link": "./FLASHCARDS_TONG_HOP.html",
        "practice_label": "Flashcards Bảo mật",
    },
    {
        "part_num": 7,
        "slug": "part-07-d6-ethics",
        "day_label": "Ngày 6b",
        "phase_label": "Giai đoạn 2 · Bảo mật & Đạo đức",
        "short_nav": "D6",
        "study_link": "./viewer.html?doc=01_Gemini_Certified_Educator/CHEAT_SHEET.md",
        "study_label": "4 Bẫy Cheat Sheet",
        "practice_link": "./00_14_DAY_EXAM_CLUSTER/03_MOCK_EXAM_STANDARD_EN.html",
        "practice_label": "Mock Exam EN (37 câu)",
    },
]

SHORT_NAV = ["Mở đầu", "D1", "D2", "D3", "D4", "D5", "D6"]


# ---------- DRAWING HELPERS ----------
def font(size: int, weight: str = "reg") -> ImageFont.FreeTypeFont:
    key = (size, weight)
    if key not in _FONT_CACHE:
        path = {
            "reg": FONT_REG,
            "bold": FONT_BOLD,
            "semi": FONT_SEMI if Path(FONT_SEMI).exists() else FONT_BOLD,
            "mono": FONT_MONO,
        }.get(weight, FONT_REG)
        _FONT_CACHE[key] = ImageFont.truetype(path, size)
    return _FONT_CACHE[key]


def hex_rgb(h: str, alpha: int = None):
    h = h.lstrip("#")
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    return (r, g, b) if alpha is None else (r, g, b, alpha)


def ease_out(x: float) -> float:
    x = max(0.0, min(1.0, x))
    return 1.0 - (1.0 - x) ** 3


def lerp(a: float, b: float, t: float) -> float:
    return a + (b - a) * t


def blend_rgb(c1, c2, t: float):
    t = max(0.0, min(1.0, t))
    return tuple(int(lerp(c1[i], c2[i], t)) for i in range(3))


def rrect(draw: ImageDraw.ImageDraw, box, radius: int, fill=None, outline=None, width: int = 1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def card(draw: ImageDraw.ImageDraw, box, radius=18, fill="#FFFFFF", outline="#DCE4F0", width=2, shadow=True):
    x1, y1, x2, y2 = box
    if shadow:
        rrect(draw, (x1 + 2, y1 + 4, x2 + 2, y2 + 4), radius=radius, fill=hex_rgb("#DFE6F2"))
    rrect(draw, box, radius=radius, fill=hex_rgb(fill), outline=hex_rgb(outline), width=width)


def wrap_text(draw: ImageDraw.ImageDraw, text: str, fnt, max_w: int) -> list[str]:
    words = text.split()
    if not words:
        return []
    lines = []
    cur = words[0]
    for w in words[1:]:
        cand = cur + " " + w
        bbox = draw.textbbox((0, 0), cand, font=fnt)
        if bbox[2] - bbox[0] <= max_w:
            cur = cand
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    return lines


def draw_wrapped(draw, xy, text, fnt, fill, max_w, line_gap=6, align="left"):
    lines = wrap_text(draw, text, fnt, max_w)
    x, y = xy
    for ln in lines:
        bbox = draw.textbbox((0, 0), ln, font=fnt)
        tw = bbox[2] - bbox[0]
        dx = x
        if align == "center":
            dx = x + (max_w - tw) / 2
        elif align == "right":
            dx = x + max_w - tw
        draw.text((dx, y), ln, font=fnt, fill=fill)
        y += int(fnt.size * 1.28) + line_gap
    return y


def draw_pill(draw, xy, text, fnt, bg, fg, pad_x=14, pad_y=6, outline=None, width=1):
    x, y = xy
    bb = draw.textbbox((0, 0), text, font=fnt)
    tw = bb[2] - bb[0]
    th = fnt.size
    box = (x, y, x + tw + pad_x * 2, y + th + pad_y * 2)
    rrect(draw, box, radius=(box[3] - box[1]) // 2, fill=bg, outline=outline, width=width)
    draw.text((x + pad_x, y + pad_y - 2), text, font=fnt, fill=fg)
    return box


def draw_arrow(draw, p1, p2, color, width=4, head=12):
    x1, y1 = p1
    x2, y2 = p2
    draw.line([p1, p2], fill=color, width=width)
    ang = math.atan2(y2 - y1, x2 - x1)
    a1 = (x2 - head * math.cos(ang - 0.5), y2 - head * math.sin(ang - 0.5))
    a2 = (x2 - head * math.cos(ang + 0.5), y2 - head * math.sin(ang + 0.5))
    draw.polygon([p2, a1, a2], fill=color)


def draw_polyline_arrow(draw, pts, color, width=3, head=11):
    """Draw a clean orthogonal polyline ending with an arrowhead at pts[-1]."""
    draw.line(pts, fill=color, width=width, joint="curve")
    x1, y1 = pts[-2]
    x2, y2 = pts[-1]
    ang = math.atan2(y2 - y1, x2 - x1)
    a1 = (x2 - head * math.cos(ang - 0.5), y2 - head * math.sin(ang - 0.5))
    a2 = (x2 - head * math.cos(ang + 0.5), y2 - head * math.sin(ang + 0.5))
    draw.polygon([(x2, y2), a1, a2], fill=color)


def draw_check(draw, cx, cy, r, bg="#137333", fg="#FFFFFF"):
    draw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=hex_rgb(bg))
    pts = [(cx - r * 0.42, cy + r * 0.02), (cx - r * 0.12, cy + r * 0.36), (cx + r * 0.46, cy - r * 0.34)]
    draw.line(pts, fill=hex_rgb(fg), width=max(3, int(r * 0.22)), joint="curve")


def draw_cross(draw, cx, cy, r, bg="#C5221F", fg="#FFFFFF"):
    draw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=hex_rgb(bg))
    d = r * 0.36
    w = max(3, int(r * 0.22))
    draw.line([(cx - d, cy - d), (cx + d, cy + d)], fill=hex_rgb(fg), width=w)
    draw.line([(cx + d, cy - d), (cx - d, cy + d)], fill=hex_rgb(fg), width=w)


# ---------- BASE CHROME (Clean — NO burned-in script dock!) ----------
def make_bg(accent_hex: str) -> Image.Image:
    img = Image.new("RGBA", (W, H), hex_rgb("#F4F7FC", 255))
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    ac = hex_rgb(accent_hex)
    for rad, alp in [(380, 14), (250, 16), (140, 12)]:
        od.ellipse((W - 140 - rad, 110 - rad, W - 140 + rad, 110 + rad), fill=(ac[0], ac[1], ac[2], alp))
        od.ellipse((120 - rad, H - 140 - rad, 120 + rad, H - 140 + rad), fill=(52, 168, 83, alp // 2))
    return Image.alpha_composite(img, overlay)


_BG_CACHE = {}


def get_bg(accent_hex: str) -> Image.Image:
    if accent_hex not in _BG_CACHE:
        _BG_CACHE[accent_hex] = make_bg(accent_hex)
    return _BG_CACHE[accent_hex].copy()


def draw_chrome(draw: ImageDraw.ImageDraw, ch: dict, t: float, total_dur: float, mode_label: str = ""):
    accent = ch["accent"]
    accent_rgb = hex_rgb(accent)
    # Top progress strip
    draw.rectangle((0, 0, W, 6), fill=hex_rgb("#DFE6F2"))
    pw = int(W * max(0.0, min(1.0, t / max(1.0, total_dur))))
    draw.rectangle((0, 0, pw, 6), fill=accent_rgb)

    # Top bar
    draw.rectangle((0, 6, W, 56), fill=(255, 255, 255, 240))
    draw.line([(0, 56), (W, 56)], fill=hex_rgb("#E1E7F0"), width=1)

    draw.ellipse((28, 22, 44, 38), fill=accent_rgb)
    draw.ellipse((36, 26, 46, 36), fill=hex_rgb("#34A853"))
    draw.text((54, 18), "GG Edu Cert Hub", font=font(17, "bold"), fill=hex_rgb("#16202E"))
    pm = PART_META[ch["idx"]]
    badge_sub = f"· {pm['day_label']}" if mode_label == "part" else "· Trọn bộ 7 phần"
    draw.text((196, 21), badge_sub, font=font(14, "semi"), fill=hex_rgb("#64748B"))

    # 7 chapter pills
    px = 498
    for i, lbl in enumerate(SHORT_NAV):
        is_cur = i == ch["idx"]
        is_done = i < ch["idx"]
        bg = accent_rgb if is_cur else (hex_rgb("#E6F4EA") if is_done else hex_rgb("#EEF2F7"))
        fg = hex_rgb("#FFFFFF") if is_cur else (hex_rgb("#137333") if is_done else hex_rgb("#64748B"))
        box = draw_pill(draw, (px, 16), lbl, font(13, "bold"), bg, fg, pad_x=13, pad_y=5)
        px = box[2] + 8

    # Time indicator far right
    mm, ss = divmod(int(t), 60)
    tm, ts = divmod(int(total_dur), 60)
    draw.text((W - 122, 20), f"{mm:02d}:{ss:02d} / {tm:02d}:{ts:02d}", font=font(14, "mono"), fill=hex_rgb("#475569"))

    # Title band
    day_pill = f"{pm['day_label']} · {ch['code']}"
    pill_box = draw_pill(
        draw, (40, 72), day_pill, font(13, "bold"),
        hex_rgb(ch["accent_soft"]), accent_rgb, pad_x=14, pad_y=6, outline=accent_rgb, width=1
    )
    draw.text((pill_box[2] + 16, 66), ch["title"], font=font(29, "bold"), fill=hex_rgb("#16202E"))
    draw.text((pill_box[2] + 16, 107), ch["subtitle"], font=font(16, "reg"), fill=hex_rgb("#5A6678"))
    draw.line([(40, 140), (W - 40, 140)], fill=hex_rgb("#DCE4F0"), width=2)

    # Minimal subtle bottom strip (leaves 100% of visual cards untouched!)
    draw.line([(40, 676), (W - 40, 676)], fill=hex_rgb("#E2E8F0"), width=1)
    footer_left = f"Phần {pm['part_num']}/7  ·  {pm['phase_label']}  ·  Gemini Certified Educator (en-US)"
    draw.text((44, 686), footer_left, font=font(13, "reg"), fill=hex_rgb("#64748B"))
    footer_right = "Script song ngữ: Bật/tắt tại thanh điều khiển"
    bb = draw.textbbox((0, 0), footer_right, font=font(13, "reg"))
    draw.text((W - 44 - (bb[2] - bb[0]), 686), footer_right, font=font(13, "reg"), fill=hex_rgb("#94A3B8"))


# ---------- SCENE RENDERERS (Vertically balanced in y: 164..648!) ----------
def render_intro(draw, step, p, t):
    # Centered vertically with +34px offset vs old layout
    OY = 32
    card(draw, (44, 162 + OY, 500, 562 + OY), radius=20)
    draw_pill(draw, (68, 188 + OY), "HỒ SƠ ĐỀ THI CHUẨN", font(13, "bold"), hex_rgb("#E8F0FE"), hex_rgb("#1A73E8"), pad_x=12, pad_y=4)
    draw.text((68, 228 + OY), "Gemini Certified", font=font(30, "bold"), fill=hex_rgb("#16202E"))
    draw.text((68, 266 + OY), "Educator (en-US)", font=font(30, "bold"), fill=hex_rgb("#1A73E8"))

    rows = [
        ("37 câu hỏi", "29 Single · 5 True/False · 3 Select TWO"),
        ("Miễn phí", "Tính năng Gemini & NotebookLM cơ bản"),
        ("14 ngày hạn", "Làm trọn 1 phiên liên tục (Single sitting)"),
        ("Học song ngữ", "Giải thích VI + phát âm chuẩn EN-US"),
    ]
    ry = 328 + OY
    for i, (k, v) in enumerate(rows):
        alpha_p = ease_out((p * 1.4 - i * 0.12)) if step == 0 else 1.0
        col_bg = blend_rgb(hex_rgb("#F4F7FC"), hex_rgb("#E8F0FE"), alpha_p)
        rrect(draw, (68, ry, 476, ry + 46), radius=10, fill=col_bg)
        draw.text((82, ry + 12), k, font=font(15, "bold"), fill=hex_rgb("#1557B0"))
        draw.text((196, ry + 13), v, font=font(14, "reg"), fill=hex_rgb("#334155"))
        ry += 54

    # Right: Animated 6-Domain Bar Chart
    card(draw, (526, 162 + OY, 1236, 562 + OY), radius=20)
    draw.text((554, 188 + OY), "Cấu trúc 6 Domain (Tổng 37 câu)", font=font(21, "bold"), fill=hex_rgb("#16202E"))
    draw.text((554, 218 + OY), "D3 (chọn công cụ) chiếm tỷ trọng lớn nhất — 8 câu", font=font(14, "reg"), fill=hex_rgb("#64748B"))

    domains = [
        ("D1", "GenAI & Giới hạn", 6, "#1A73E8"),
        ("D2", "PARTS Prompt", 7, "#7C3AED"),
        ("D3", "Công cụ Google AI", 8, "#0891B2"),
        ("D4", "NotebookLM", 6, "#137333"),
        ("D5", "Bảo mật & PII", 5, "#B06000"),
        ("D6", "Đạo đức AI", 5, "#C5221F"),
    ]
    grow = ease_out(p) if step == 1 else (1.0 if step >= 2 else 0.34)
    base_y = 432 + OY
    max_h = 152
    bx = 562
    for code, lbl, val, clr in domains:
        bh = int((val / 8.5) * max_h * grow)
        rrect(draw, (bx, base_y - bh, bx + 80, base_y), radius=10, fill=hex_rgb(clr))
        draw.text((bx + 18, base_y - bh - 26), f"{val} câu", font=font(15, "bold"), fill=hex_rgb(clr))
        draw.text((bx + 27, base_y + 8), code, font=font(16, "bold"), fill=hex_rgb("#16202E"))
        draw_wrapped(draw, (bx - 12, base_y + 32), lbl, font(12, "reg"), hex_rgb("#64748B"), 104, line_gap=2, align="center")
        bx += 110

    if step >= 2:
        ap = ease_out(p)
        dy = int(8 * (1 - ap))
        rrect(draw, (554, 504 + OY - dy, 874, 546 + OY - dy), radius=10, fill=hex_rgb("#FEF7E0"), outline=hex_rgb("#F59E0B"), width=2)
        draw.text((572, 514 + OY - dy), "Ngưỡng đạt: 30 / 37 (80%)", font=font(16, "bold"), fill=hex_rgb("#92400E"))
        rrect(draw, (894, 504 + OY - dy, 1212, 546 + OY - dy), radius=10, fill=hex_rgb("#E6F4EA"), outline=hex_rgb("#137333"), width=2)
        draw.text((912, 514 + OY - dy), "Mục tiêu an toàn: ≥ 33 / 37 (89%)", font=font(16, "bold"), fill=hex_rgb("#137333"))


def render_d1_foundations(draw, step, p, t):
    OY = 32
    hi0 = step == 0
    card(draw, (44, 162 + OY, 622, 348 + OY), radius=18, outline="#1A73E8" if hi0 else "#DCE4F0", width=3 if hi0 else 2)
    draw_pill(draw, (68, 180 + OY), "SO SÁNH CỐT LÕI", font(12, "bold"), hex_rgb("#E8F0FE"), hex_rgb("#1A73E8"), pad_x=11, pad_y=4)
    rrect(draw, (68, 224 + OY, 314, 330 + OY), radius=12, fill=hex_rgb("#F1F5F9"), outline=hex_rgb("#CBD5E1"), width=1)
    draw.text((84, 236 + OY), "Rule-based", font=font(18, "bold"), fill=hex_rgb("#475569"))
    draw.text((84, 266 + OY), "IF → THEN cố định", font=font(14, "mono"), fill=hex_rgb("#64748B"))
    draw.text((84, 294 + OY), "VD: Bảng tính, sắp xếp số", font=font(13, "reg"), fill=hex_rgb("#64748B"))
    draw_arrow(draw, (320, 277 + OY), (350, 277 + OY), hex_rgb("#1A73E8"), width=4, head=11)
    rrect(draw, (356, 224 + OY, 602, 330 + OY), radius=12, fill=hex_rgb("#E8F0FE"), outline=hex_rgb("#1A73E8"), width=2)
    draw.text((372, 236 + OY), "Generative AI", font=font(18, "bold"), fill=hex_rgb("#1557B0"))
    draw.text((372, 266 + OY), "Học mẫu dữ liệu lớn", font=font(14, "semi"), fill=hex_rgb("#16202E"))
    draw.text((372, 294 + OY), "Tạo chữ, ảnh, giáo án, code", font=font(13, "reg"), fill=hex_rgb("#334155"))

    hi1 = step == 1
    card(draw, (44, 368 + OY, 622, 566 + OY), radius=18, outline="#1A73E8" if hi1 else "#DCE4F0", width=3 if hi1 else 2)
    draw_pill(draw, (68, 386 + OY), "CƠ CHẾ LLM", font(12, "bold"), hex_rgb("#EEF2FF"), hex_rgb("#4F46E5"), pad_x=11, pad_y=4)
    draw.text((196, 387 + OY), "Token prediction (dự đoán từ tiếp theo)", font=font(16, "bold"), fill=hex_rgb("#16202E"))
    rrect(draw, (68, 426 + OY, 266, 544 + OY), radius=12, fill=hex_rgb("#F8FAFD"), outline=hex_rgb("#CBD5E1"), width=1)
    draw.text((84, 442 + OY), "Ngữ cảnh đầu vào:", font=font(13, "semi"), fill=hex_rgb("#64748B"))
    draw.text((84, 470 + OY), "“Thầy cô dạy...”", font=font(20, "bold"), fill=hex_rgb("#16202E"))
    draw_cross(draw, 92, 515 + OY, 9, bg="#C5221F")
    draw.text((108, 506 + OY), "Không chép nguyên văn", font=font(12, "semi"), fill=hex_rgb("#C5221F"))

    bars = [("học sinh", 62, "#1A73E8"), ("bài giảng", 21, "#0891B2"), ("kiến thức", 11, "#7C3AED"), ("thực hành", 6, "#94A3B8")]
    bp = ease_out(p) if step == 1 else (1.0 if step > 1 else 0.14)
    by = 428 + OY
    for tok, pct, clr in bars:
        draw.text((284, by + 2), tok, font=font(14, "semi"), fill=hex_rgb("#1E293B"))
        rrect(draw, (372, by + 4, 558, by + 22), radius=9, fill=hex_rgb("#E2E8F0"))
        fw = max(10, int((pct / 70.0) * 186 * bp))
        rrect(draw, (372, by + 4, 372 + fw, by + 22), radius=9, fill=hex_rgb(clr))
        draw.text((566, by + 2), f"{int(pct * bp)}%", font=font(14, "bold"), fill=hex_rgb(clr))
        by += 30

    hi2 = step == 2
    card(draw, (648, 162 + OY, 1236, 566 + OY), radius=20, outline="#1A73E8" if hi2 else "#DCE4F0", width=3 if hi2 else 2)
    draw_pill(draw, (674, 184 + OY), "MULTIMODAL AI", font(13, "bold"), hex_rgb("#ECFEFF"), hex_rgb("#0891B2"), pad_x=12, pad_y=4)
    draw.text((674, 224 + OY), "Xử lý đồng thời nhiều dạng dữ liệu", font=font(21, "bold"), fill=hex_rgb("#16202E"))

    mp = ease_out(p) if step == 2 else 0.30
    inputs = [("Văn bản (Text)", "#1A73E8"), ("Hình ảnh (Image)", "#7C3AED"), ("Tệp PDF / Docs", "#137333"), ("Âm thanh (Audio)", "#0891B2"), ("Video", "#C5221F"), ("Mã lệnh (Code)", "#B06000")]
    iy = 270 + OY
    for lbl, clr in inputs:
        rrect(draw, (674, iy, 856, iy + 36), radius=10, fill=hex_rgb("#F8FAFD"), outline=hex_rgb(clr), width=2)
        draw.text((688, iy + 8), lbl, font=font(14, "semi"), fill=hex_rgb("#16202E"))
        draw_arrow(draw, (860, iy + 18), (944, 400 + OY), hex_rgb(clr) if mp > 0.3 else hex_rgb("#CBD5E1"), width=3, head=9)
        iy += 47

    cx, cy = 1006, 400 + OY
    r_glow = 60 + int(6 * math.sin(t * 3.0)) if hi2 else 58
    draw.ellipse((cx - r_glow, cy - r_glow, cx + r_glow, cy + r_glow), fill=hex_rgb("#E8F0FE"))
    draw.ellipse((cx - 50, cy - 50, cx + 50, cy + 50), fill=hex_rgb("#1A73E8"))
    draw.text((cx - 32, cy - 18), "Gemini", font=font(19, "bold"), fill=hex_rgb("#FFFFFF"))
    draw.text((cx - 26, cy + 8), "Core", font=font(15, "reg"), fill=hex_rgb("#DBEAFE"))

    draw_arrow(draw, (1062, cy), (1094, cy), hex_rgb("#137333"), width=4, head=10)
    outs = ["Phân tích sơ đồ", "Tạo bài học", "Gợi ý sửa lỗi"]
    oy = 332 + OY
    for o in outs:
        rrect(draw, (1098, oy, 1218, oy + 40), radius=10, fill=hex_rgb("#E6F4EA"), outline=hex_rgb("#137333"), width=2 if hi2 else 1)
        draw.text((1110, oy + 10), o, font=font(13, "bold"), fill=hex_rgb("#137333"))
        oy += 52


def render_d1_limits(draw, step, p, t):
    OY = 36
    card(draw, (44, 166 + OY, 622, 402 + OY), radius=20, outline="#C5221F", width=3 if step == 0 else 2)
    draw_cross(draw, 88, 212 + OY, 22, bg="#C5221F")
    draw.text((124, 189 + OY), "Hallucination (Ảo giác AI)", font=font(24, "bold"), fill=hex_rgb("#991B1B"))
    draw.text((124, 220 + OY), "Thông tin sai nhưng giọng văn rất tự tin!", font=font(15, "reg"), fill=hex_rgb("#5A6678"))
    rrect(draw, (68, 258 + OY, 598, 378 + OY), radius=14, fill=hex_rgb("#FCE8E6"), outline=hex_rgb("#FCA5A5"), width=1)
    draw.text((88, 274 + OY), "Ví dụ thực tế trong đề thi:", font=font(14, "bold"), fill=hex_rgb("#991B1B"))
    draw.text((88, 304 + OY), "“Theo Hiệp ước năm 1968 do tác giả X ký...”", font=font(17, "semi"), fill=hex_rgb("#7F1D1D"))
    draw.text((88, 338 + OY), "→ Không hề tồn tại! Luôn kiểm chứng nguồn uy tín.", font=font(15, "bold"), fill=hex_rgb("#C5221F"))

    card(draw, (658, 166 + OY, 1236, 402 + OY), radius=20, outline="#B06000", width=3 if step == 0 else 2)
    draw_pill(draw, (684, 190 + OY), "BIAS", font(14, "bold"), hex_rgb("#FEF7E0"), hex_rgb("#B06000"), pad_x=14, pad_y=6, outline=hex_rgb("#F59E0B"), width=2)
    draw.text((770, 189 + OY), "Bias (Thiên kiến dữ liệu)", font=font(24, "bold"), fill=hex_rgb("#92400E"))
    draw.text((770, 220 + OY), "Dữ liệu huấn luyện mất cân bằng vùng miền, giới tính", font=font(14, "reg"), fill=hex_rgb("#5A6678"))
    bp = ease_out(p) if step == 0 else 1.0
    skew = [("Nhóm A (chiếm đa số)", 82, "#D97706"), ("Nhóm B", 12, "#F59E0B"), ("Nhóm C", 6, "#FCD34D")]
    sy = 270 + OY
    for lbl, pct, clr in skew:
        draw.text((684, sy + 2), lbl, font=font(14, "semi"), fill=hex_rgb("#1E293B"))
        rrect(draw, (878, sy + 4, 1144, sy + 24), radius=9, fill=hex_rgb("#FEF3C7"))
        rrect(draw, (878, sy + 4, 878 + max(10, int(266 * pct / 100 * bp)), sy + 24), radius=9, fill=hex_rgb(clr))
        draw.text((1156, sy + 2), f"{pct}%", font=font(15, "bold"), fill=hex_rgb("#92400E"))
        sy += 38

    card(draw, (44, 428 + OY, 1236, 568 + OY), radius=20, outline="#137333" if step == 1 else "#DCE4F0", width=3 if step == 1 else 2, fill="#F0FDF4" if step == 1 else "#FFFFFF")
    draw.text((76, 446 + OY), "TRIẾT LÝ CỐT LÕI:", font=font(14, "bold"), fill=hex_rgb("#137333"))
    draw.text((224, 440 + OY), "“Augment, not replace”", font=font(28, "bold"), fill=hex_rgb("#137333"))
    draw.text((572, 448 + OY), "— AI hỗ trợ & khuếch đại, KHÔNG thay thế giáo viên", font=font(17, "semi"), fill=hex_rgb("#166534"))
    rrect(draw, (76, 492 + OY, 622, 546 + OY), radius=12, fill=hex_rgb("#E8F0FE"), outline=hex_rgb("#93C5FD"), width=1)
    draw.text((96, 507 + OY), "AI làm tốt: Soạn nháp nhanh · Phân hóa · Gợi ý ý tưởng · Tóm tắt", font=font(15, "bold"), fill=hex_rgb("#1557B0"))
    rrect(draw, (658, 492 + OY, 1204, 546 + OY), radius=12, fill=hex_rgb("#E6F4EA"), outline=hex_rgb("#86EFAC"), width=1)
    draw.text((678, 507 + OY), "Giáo viên quyết định: Sư phạm · Đồng cảm · Đạo đức · Kiểm duyệt", font=font(15, "bold"), fill=hex_rgb("#137333"))


def render_d2_parts(draw, step, p, t):
    OY = 24
    card(draw, (44, 162 + OY, 1236, 228 + OY), radius=14, fill="#FCE8E6" if step == 0 else "#FFF5F5", outline="#C5221F" if step == 0 else "#FCA5A5", width=3 if step == 0 else 1)
    draw_cross(draw, 84, 195 + OY, 17, bg="#C5221F")
    draw.text((114, 178 + OY), "Prompt mờ nhạt (nên tránh):", font=font(15, "bold"), fill=hex_rgb("#991B1B"))
    draw.text((346, 177 + OY), "“Write a lesson plan on climate change.”  /  “Make a rubric.”", font=font(18, "mono"), fill=hex_rgb("#7F1D1D"))
    draw.text((998, 181 + OY), "→ Chung chung, khó dùng!", font=font(14, "bold"), fill=hex_rgb("#C5221F"))

    parts = [
        ("P", "Persona", "Vai trò", "#1A73E8", "#E8F0FE", "I am a Grade 9 biology teacher"),
        ("A", "Aim", "Mục tiêu", "#7C3AED", "#F3E8FF", "Create a 5-question formative quiz"),
        ("R", "Recipients", "Đối tượng", "#0891B2", "#ECFEFF", "Mixed-ability & visual learners"),
        ("T", "Theme", "Giọng văn", "#B06000", "#FEF7E0", "Encouraging tone, < 200 words"),
        ("S", "Structure", "Định dạng", "#137333", "#E6F4EA", "Markdown table + answer key"),
    ]
    cw = 224
    gap = 18
    sx = 44
    for i, (ltr, en_name, vi_name, clr, soft, example) in enumerate(parts):
        if step == 0:
            active, dim = False, True
        elif step == 1:
            active, dim = i in (0, 1, 2), i > 2
        else:
            active, dim = i in (3, 4), False

        lift = -10 if active else 0
        box = (sx, 258 + OY + lift, sx + cw, 550 + OY + lift)
        card(draw, box, radius=18, fill="#FFFFFF" if not dim else "#F1F5F9", outline=clr if active else "#DCE4F0", width=4 if active else 2)
        draw.ellipse((sx + cw // 2 - 34, 280 + OY + lift, sx + cw // 2 + 34, 348 + OY + lift), fill=hex_rgb(clr if not dim else "#94A3B8"))
        draw.text((sx + cw // 2 - 14, 290 + OY + lift), ltr, font=font(38, "bold"), fill=hex_rgb("#FFFFFF"))
        draw.text((sx + 18, 362 + OY + lift), en_name, font=font(22, "bold"), fill=hex_rgb(clr if not dim else "#64748B"))
        draw.text((sx + 18, 394 + OY + lift), vi_name, font=font(16, "semi"), fill=hex_rgb("#334155" if not dim else "#94A3B8"))
        rrect(draw, (sx + 14, 430 + OY + lift, sx + cw - 14, 526 + OY + lift), radius=12, fill=hex_rgb(soft if not dim else "#E2E8F0"))
        draw_wrapped(draw, (sx + 24, 442 + OY + lift), f"“{example}”", font(14, "semi"), hex_rgb("#1E293B" if not dim else "#64748B"), cw - 48, line_gap=4)
        sx += cw + gap

    if step >= 2:
        tip = "Mẹo thi: Đề hay hỏi tách riêng câu nào là Recipients (đối tượng) vs Theme (giọng văn/ràng buộc) vs Structure (bảng/rubric)!"
        draw_pill(draw, (44, 574 + OY), tip, font(14, "bold"), hex_rgb("#FEF7E0"), hex_rgb("#92400E"), pad_x=18, pad_y=7, outline=hex_rgb("#F59E0B"), width=1)


def render_d2_iteration(draw, step, p, t):
    OY = 36
    hi0 = step == 0
    card(draw, (44, 158 + OY, 1236, 354 + OY), radius=18, outline="#7C3AED" if hi0 else "#DCE4F0", width=3 if hi0 else 2)
    draw_pill(draw, (68, 178 + OY), "ITERATIVE PROMPTING", font(12, "bold"), hex_rgb("#F3E8FF"), hex_rgb("#7C3AED"), pad_x=12, pad_y=4)
    draw.text((246, 178 + OY), "Hỏi lặp nhiều lượt trong CÙNG 1 luồng hội thoại để giữ ngữ cảnh", font=font(17, "bold"), fill=hex_rgb("#16202E"))

    steps = [
        ("Lượt 1 · Draft", "Tạo bài kiểm tra nhanh 5 câu về quang hợp.", "#1A73E8", "#E8F0FE"),
        ("Lượt 2 · Simplify", "Rút gọn từ vựng lớp 6 + thêm 1 ví dụ ẩn dụ đời sống.", "#7C3AED", "#F3E8FF"),
        ("Lượt 3 · Format", "Chuyển thành bảng Markdown kèm đáp án & lỗi sai hay gặp.", "#137333", "#E6F4EA"),
    ]
    sx = 68
    for i, (hdr, txt, clr, soft) in enumerate(steps):
        rrect(draw, (sx, 224 + OY, sx + 346, 332 + OY), radius=14, fill=hex_rgb(soft), outline=hex_rgb(clr), width=2)
        draw.text((sx + 16, 236 + OY), hdr, font=font(17, "bold"), fill=hex_rgb(clr))
        draw_wrapped(draw, (sx + 16, 266 + OY), txt, font(15, "reg"), hex_rgb("#1E293B"), 314, line_gap=4)
        if i < 2:
            draw_arrow(draw, (sx + 352, 278 + OY), (sx + 392, 278 + OY), hex_rgb("#7C3AED"), width=4, head=11)
        sx += 398

    hi1 = step == 1
    card(draw, (44, 378 + OY, 622, 566 + OY), radius=18, outline="#C5221F", width=2)
    draw_cross(draw, 84, 416 + OY, 18, bg="#C5221F")
    draw.text((114, 401 + OY), "Cách dùng SAI (Làm hộ bài)", font=font(20, "bold"), fill=hex_rgb("#991B1B"))
    rrect(draw, (68, 450 + OY, 598, 544 + OY), radius=12, fill=hex_rgb("#FCE8E6"))
    draw_wrapped(draw, (84, 464 + OY), "“Viết giúp em bài luận 5 đoạn hoàn chỉnh về Cách mạng Công nghiệp để em chép nộp.”", font(16, "semi"), hex_rgb("#7F1D1D"), 498, line_gap=5)

    card(draw, (658, 378 + OY, 1236, 566 + OY), radius=18, outline="#137333" if hi1 else "#DCE4F0", width=4 if hi1 else 2, fill="#F0FDF4" if hi1 else "#FFFFFF")
    draw_check(draw, 698, 416 + OY, 18, bg="#137333")
    draw.text((728, 401 + OY), "Socratic tutor (Gợi mở tư duy)", font=font(20, "bold"), fill=hex_rgb("#137333"))
    rrect(draw, (682, 450 + OY, 1212, 544 + OY), radius=12, fill=hex_rgb("#E6F4EA"))
    draw_wrapped(draw, (698, 464 + OY), "“Đặt MỘT câu hỏi gợi mở mỗi lượt, chờ học sinh trả lời, nhận xét ngắn và gợi ý thay vì đưa đáp án ngay!”", font(16, "semi"), hex_rgb("#14532D"), 498, line_gap=5)


def render_d3_tools(draw, step, p, t):
    OY = 34
    tools = [
        ("Gemini App", "Đa năng hằng ngày", "#1A73E8", "#E8F0FE", "Brainstorm mở đầu bài học\nNháp rubric, quiz kiểm tra nhanh\nDịch thông báo phụ huynh (bỏ PII)", "brainstorm · rubric · translate"),
        ("Gems", "Trợ lý tái sử dụng", "#7C3AED", "#F3E8FF", "Lưu sẵn quy tắc cố định cả học kỳ\nKhông cần dán lại hướng dẫn mỗi ngày\nVD: Gia sư Vật lý / An toàn lab", "reusable · custom instructions"),
        ("Gemini Canvas", "Sửa song song", "#0891B2", "#ECFEFF", "Màn hình chia đôi (split-screen)\nChỉnh sửa trực tiếp từng đoạn văn\nHoặc cùng viết, sửa mã lệnh (code)", "side-by-side · co-edit draft"),
        ("Deep Research", "Nghiên cứu đa bước", "#137333", "#E6F4EA", "Tự tìm kiếm web nhiều vòng\nTổng hợp báo cáo có cấu trúc\nKèm nguồn liên kết để kiểm chứng", "multi-step web · briefing"),
    ]
    positions = [(44, 166 + OY), (656, 166 + OY), (44, 376 + OY), (656, 376 + OY)]
    cw, ch_h = 580, 190
    for i, ((name, tag, clr, soft, bullets, kw), (x, y)) in enumerate(zip(tools, positions)):
        active = i == step
        done = i < step
        lift = -6 if active else 0
        card(draw, (x, y + lift, x + cw, y + ch_h + lift), radius=18, fill="#FFFFFF" if (active or done) else "#F8FAFD", outline=clr if active else ("#CBD5E1" if done else "#DCE4F0"), width=4 if active else 2)
        draw_pill(draw, (x + 22, y + 18 + lift), tag, font(12, "bold"), hex_rgb(soft), hex_rgb(clr), pad_x=12, pad_y=4)
        # Right-align keyword pill safely inside card right edge
        f_kw = font(12, "mono")
        kbb = draw.textbbox((0, 0), kw, font=f_kw)
        kw_w = (kbb[2] - kbb[0]) + 22
        draw_pill(draw, (x + cw - 20 - kw_w, y + 18 + lift), kw, f_kw, hex_rgb("#F1F5F9") if not active else hex_rgb(soft), hex_rgb(clr), pad_x=11, pad_y=4)
        draw.text((x + 22, y + 50 + lift), name, font=font(25, "bold"), fill=hex_rgb(clr if active else "#16202E"))
        by = y + 92 + lift
        for ln in bullets.split("\n"):
            draw.ellipse((x + 24, by + 7, x + 31, by + 14), fill=hex_rgb(clr))
            draw.text((x + 42, by), ln, font=font(15, "reg"), fill=hex_rgb("#334155"))
            by += 26


def render_d3_diff(draw, step, p, t):
    """
    FIXED layout:
      - Zero crossing arrows! Orthogonal top-bus routing flows cleanly in empty
        space above Level 1 & Level 2 straight down into the top center of each card.
      - Generous card heights: Level 1 is 218px tall (was 140px), plenty of breathing room!
    """
    draw_pill(
        draw, (44, 158), "DIFFERENTIATION · PHÂN HÓA 3 MỨC",
        font(14, "bold"), hex_rgb("#ECFEFF"), hex_rgb("#0891B2"),
        pad_x=16, pad_y=6, outline=hex_rgb("#0891B2"), width=2
    )

    # Source passage card on the left (x: 44..310, y: 274..548)
    card(draw, (44, 274, 310, 548), radius=20, fill="#E8F0FE", outline="#1A73E8", width=3)
    draw_pill(draw, (68, 302), "1 BÀI ĐỌC GỐC", font(13, "bold"), hex_rgb("#1A73E8"), hex_rgb("#FFFFFF"), pad_x=12, pad_y=5)
    draw.text((68, 352), "Quá trình", font=font(25, "bold"), fill=hex_rgb("#16202E"))
    draw.text((68, 386), "quang hợp", font=font(25, "bold"), fill=hex_rgb("#16202E"))
    draw_wrapped(draw, (68, 434), "Cùng 1 chủ đề, nhưng học sinh trong lớp có trình độ đọc & ngôn ngữ khác nhau.", font(15, "reg"), hex_rgb("#334155"), 216, line_gap=5)

    # Ascending 3-step staircase cards (all share bottom y = 636)
    levels = [
        {
            "x": 392, "y": 418, "w": 264, "h": 218,
            "badge": "BẬC 1 · CƠ BẢN",
            "title": "Mức 1: Scaffolded",
            "lines": ["• Hỗ trợ + Bảng từ vựng", "• Câu ngắn, dễ hiểu", "• Cho học sinh ESL"],
            "clr": "#0891B2", "soft": "#ECFEFF",
            "note": "Từ khoá hình minh hoạ",
            "kind": "plus",
        },
        {
            "x": 682, "y": 324, "w": 264, "h": 312,
            "badge": "BẬC 2 · CHUẨN LỚP",
            "title": "Mức 2: On-level",
            "lines": ["• Đúng chuẩn chương trình", "• Đủ thuật ngữ cốt lõi", "• Câu hỏi hiểu bài", "• Tóm tắt ý chính"],
            "clr": "#1A73E8", "soft": "#E8F0FE",
            "note": "Áp dụng cho đa số lớp",
            "kind": "check",
        },
        {
            "x": 972, "y": 236, "w": 264, "h": 400,
            "badge": "BẬC 3 · MỞ RỘNG",
            "title": "Mức 3: Extension",
            "lines": ["• Thử thách mở rộng", "• Câu hỏi phân tích sâu", "• Liên hệ thực tiễn", "• Lập luận phản biện"],
            "clr": "#137333", "soft": "#E6F4EA",
            "note": "Khuyến khích sáng tạo",
            "kind": "dot",
        },
    ]

    # Orthogonal non-crossing routing from source card (right edge x=310)
    # Level 3 (green) -> highest bus y=194 -> drops straight into top center of Level 3
    draw_polyline_arrow(
        draw,
        [(312, 316), (344, 316), (344, 194), (1104, 194), (1104, 232)],
        hex_rgb("#137333"), width=3, head=10
    )
    # Level 2 (blue) -> mid bus y=282 (well above Level 1 y=418!) -> drops into top center of Level 2
    draw_polyline_arrow(
        draw,
        [(312, 370), (356, 370), (356, 282), (814, 282), (814, 320)],
        hex_rgb("#1A73E8"), width=3, head=10
    )
    # Level 1 (teal) -> short clean elbow right into left center of Level 1
    draw_polyline_arrow(
        draw,
        [(312, 480), (352, 480), (352, 526), (388, 526)],
        hex_rgb("#0891B2"), width=3, head=10
    )

    # Junction dots on source card right edge
    for jy, clr in [(316, "#137333"), (370, "#1A73E8"), (480, "#0891B2")]:
        draw.ellipse((305, jy - 5, 315, jy + 5), fill=hex_rgb(clr))

    # Draw cards cleanly ON TOP (none intersected!)
    for lv in levels:
        x, y, w, h = lv["x"], lv["y"], lv["w"], lv["h"]
        clr, soft = lv["clr"], lv["soft"]
        card(draw, (x, y, x + w, y + h), radius=18, fill=soft, outline=clr, width=3)
        draw_pill(draw, (x + 18, y + 18), lv["badge"], font(12, "bold"), hex_rgb(clr), hex_rgb("#FFFFFF"), pad_x=11, pad_y=4)
        draw.text((x + 18, y + 54), lv["title"], font=font(20, "bold"), fill=hex_rgb(clr))
        dy = y + 92
        for ln in lv["lines"]:
            draw.text((x + 18, dy), ln, font=font(15, "reg"), fill=hex_rgb("#1E293B"))
            dy += 27
        # Clean footer chip anchored safely inside card bottom (vector icon — zero missing glyphs!)
        chip_y = y + h - 46
        rrect(draw, (x + 16, chip_y, x + w - 16, chip_y + 32), radius=8, fill=hex_rgb("#FFFFFF"), outline=hex_rgb(clr), width=1)
        icx, icy = x + 34, chip_y + 16
        if lv["kind"] == "check":
            draw_check(draw, icx, icy, 8, bg=clr)
        elif lv["kind"] == "plus":
            draw.ellipse((icx - 8, icy - 8, icx + 8, icy + 8), fill=hex_rgb(clr))
            draw.line([(icx - 4, icy), (icx + 4, icy)], fill=hex_rgb("#FFFFFF"), width=2)
            draw.line([(icx, icy - 4), (icx, icy + 4)], fill=hex_rgb("#FFFFFF"), width=2)
        else:
            draw.ellipse((icx - 8, icy - 8, icx + 8, icy + 8), fill=hex_rgb(clr))
            draw.polygon([(icx, icy - 5), (icx + 4, icy), (icx, icy + 5), (icx - 4, icy)], fill=hex_rgb("#FFFFFF"))
        draw.text((x + 50, chip_y + 7), lv["note"], font=font(13, "bold"), fill=hex_rgb(clr))


def render_d4_notebooklm(draw, step, p, t):
    OY = 34
    card(draw, (44, 168 + OY, 536, 558 + OY), radius=20, fill="#FFFFFF", outline="#CBD5E1", width=2)
    draw_pill(draw, (68, 192 + OY), "CHATBOT THÔNG THƯỜNG", font(13, "bold"), hex_rgb("#F1F5F9"), hex_rgb("#64748B"), pad_x=12, pad_y=5)
    draw.text((68, 232 + OY), "Tìm trong dữ liệu rộng", font=font(22, "bold"), fill=hex_rgb("#475569"))
    for nx, ny, lbl in [(110, 314, "Web"), (230, 294, "Blog"), (380, 320, "Diễn đàn"), (160, 410, "Tin đồn?"), (340, 418, "Kiến thức cũ")]:
        rrect(draw, (nx, ny + OY, nx + 124, ny + 40 + OY), radius=20, fill=hex_rgb("#F1F5F9"), outline=hex_rgb("#CBD5E1"), width=1)
        draw.text((nx + 16, ny + 10 + OY), lbl, font=font(14, "reg"), fill=hex_rgb("#64748B"))
    rrect(draw, (68, 480 + OY, 512, 532 + OY), radius=12, fill=hex_rgb("#FCE8E6"), outline=hex_rgb("#FCA5A5"), width=1)
    draw_cross(draw, 92, 506 + OY, 10, bg="#C5221F")
    draw.text((112, 495 + OY), "Dễ lẫn nguồn ngoài · Nguy cơ Hallucination cao", font=font(15, "bold"), fill=hex_rgb("#991B1B"))

    card(draw, (576, 168 + OY, 1236, 558 + OY), radius=20, fill="#F0FDF4", outline="#137333", width=4)
    draw_pill(draw, (604, 192 + OY), "SOURCE-GROUNDED AI", font(13, "bold"), hex_rgb("#137333"), hex_rgb("#FFFFFF"), pad_x=13, pad_y=5)
    draw.text((604, 232 + OY), "NotebookLM — Bám sát tài liệu nguồn", font=font(23, "bold"), fill=hex_rgb("#137333"))

    srcs = [("PDF giáo trình", "#1A73E8"), ("Google Docs", "#0891B2"), ("Google Slides", "#B06000"), ("URL / YouTube", "#C5221F")]
    sy = 288 + OY
    for lbl, clr in srcs:
        rrect(draw, (604, sy, 796, sy + 42), radius=10, fill=hex_rgb("#FFFFFF"), outline=hex_rgb(clr), width=2)
        draw.text((622, sy + 11), lbl, font=font(15, "bold"), fill=hex_rgb(clr))
        draw_arrow(draw, (802, sy + 21), (866, 380 + OY), hex_rgb("#137333"), width=3, head=9)
        sy += 52

    hi_cite = step == 1
    card(draw, (872, 288 + OY, 1210, 490 + OY), radius=16, fill="#FFFFFF", outline="#137333" if not hi_cite else "#F59E0B", width=4 if hi_cite else 2)
    draw.text((892, 306 + OY), "Câu trả lời trích xuất chuẩn:", font=font(15, "bold"), fill=hex_rgb("#137333"))
    draw.text((892, 340 + OY), "“Quy trình gồm 3 bước chính”", font=font(16, "reg"), fill=hex_rgb("#1E293B"))
    draw_pill(draw, (1126, 338 + OY), "[1]", font(14, "bold"), hex_rgb("#FEF7E0" if hi_cite else "#E6F4EA"), hex_rgb("#B06000" if hi_cite else "#137333"), pad_x=10, pad_y=3, outline=hex_rgb("#F59E0B" if hi_cite else "#137333"), width=2)
    draw.text((892, 380 + OY), "“Hạn nộp bài là thứ Sáu”", font=font(16, "reg"), fill=hex_rgb("#1E293B"))
    draw_pill(draw, (1094, 378 + OY), "[2]", font(14, "bold"), hex_rgb("#FEF7E0" if hi_cite else "#E6F4EA"), hex_rgb("#B06000" if hi_cite else "#137333"), pad_x=10, pad_y=3, outline=hex_rgb("#F59E0B" if hi_cite else "#137333"), width=2)
    rrect(draw, (892, 424 + OY, 1190, 470 + OY), radius=10, fill=hex_rgb("#FEF7E0" if hi_cite else "#F1F5F9"))
    draw.text((906, 436 + OY), "Inline citations — bấm kiểm tra trang gốc!", font=font(13, "bold"), fill=hex_rgb("#92400E" if hi_cite else "#475569"))

    draw_check(draw, 616, 518 + OY, 11, bg="#137333")
    draw.text((636, 508 + OY), "Vẫn nên đối chiếu lại trích dẫn để chắc chắn không thiếu ngữ cảnh!", font=font(15, "bold"), fill=hex_rgb("#166534"))


def render_d4_features(draw, step, p, t):
    OY = 36
    hi0 = step == 0
    card(draw, (44, 174 + OY, 424, 560 + OY), radius=20, outline="#137333" if hi0 else "#DCE4F0", width=4 if hi0 else 2)
    draw_pill(draw, (68, 198 + OY), "NGƯỜI HỌC THÍNH GIÁC", font(12, "bold"), hex_rgb("#E6F4EA"), hex_rgb("#137333"), pad_x=12, pad_y=4)
    draw.text((68, 236 + OY), "Audio Overview", font=font(25, "bold"), fill=hex_rgb("#137333"))
    draw.text((68, 272 + OY), "Podcast đối thoại 2 người dẫn", font=font(16, "semi"), fill=hex_rgb("#334155"))
    rrect(draw, (68, 322 + OY, 400, 438 + OY), radius=16, fill=hex_rgb("#0F172A"))
    wx = 92
    for i in range(18):
        amp = 14 + int(34 * abs(math.sin(t * 5.0 + i * 0.55)))
        clr = "#4ADE80" if i % 2 == 0 else "#60A5FA"
        rrect(draw, (wx, 380 + OY - amp, wx + 10, 380 + OY + amp), radius=5, fill=hex_rgb(clr))
        wx += 16
    draw_wrapped(draw, (68, 458 + OY), "Biến ghi chú bài giảng khô khan thành file nghe ôn bài tự nhiên khi di chuyển.", font(15, "reg"), hex_rgb("#475569"), 332, line_gap=4)

    hi1 = step == 1
    card(draw, (450, 174 + OY, 830, 560 + OY), radius=20, outline="#1A73E8" if hi1 else "#DCE4F0", width=4 if hi1 else 2)
    draw_pill(draw, (474, 198 + OY), "NGƯỜI HỌC THỊ GIÁC", font(12, "bold"), hex_rgb("#E8F0FE"), hex_rgb("#1A73E8"), pad_x=12, pad_y=4)
    draw.text((474, 236 + OY), "Mind Map", font=font(25, "bold"), fill=hex_rgb("#1A73E8"))
    draw.text((474, 272 + OY), "Sơ đồ tư duy tương tác", font=font(16, "semi"), fill=hex_rgb("#334155"))
    rrect(draw, (474, 322 + OY, 806, 438 + OY), radius=16, fill=hex_rgb("#F8FAFD"), outline=hex_rgb("#CBD5E1"), width=1)
    draw.line([(542, 380 + OY), (620, 348 + OY)], fill=hex_rgb("#1A73E8"), width=3)
    draw.line([(542, 380 + OY), (620, 380 + OY)], fill=hex_rgb("#7C3AED"), width=3)
    draw.line([(542, 380 + OY), (620, 412 + OY)], fill=hex_rgb("#137333"), width=3)
    draw.line([(708, 348 + OY), (754, 340 + OY)], fill=hex_rgb("#60A5FA"), width=2)
    draw.line([(708, 412 + OY), (754, 416 + OY)], fill=hex_rgb("#4ADE80"), width=2)
    rrect(draw, (486, 362 + OY, 560, 398 + OY), radius=10, fill=hex_rgb("#1A73E8"))
    draw.text((499, 371 + OY), "Chủ đề", font=font(13, "bold"), fill=hex_rgb("#FFFFFF"))
    for ny, txt, clr in [(336, "Nhánh 1", "#1A73E8"), (368, "Nhánh 2", "#7C3AED"), (400, "Nhánh 3", "#137333")]:
        rrect(draw, (618, ny + OY, 712, ny + 26 + OY), radius=8, fill=hex_rgb(clr))
        draw.text((636, ny + 4 + OY), txt, font=font(12, "bold"), fill=hex_rgb("#FFFFFF"))
    draw.ellipse((746, 330 + OY, 770, 354 + OY), fill=hex_rgb("#93C5FD"))
    draw.ellipse((746, 404 + OY, 770, 428 + OY), fill=hex_rgb("#86EFAC"))
    draw_wrapped(draw, (474, 458 + OY), "Bấm vào từng nhánh để nhìn tổng thể & hỏi sâu trực tiếp từ nguồn.", font(15, "reg"), hex_rgb("#475569"), 332, line_gap=4)

    card(draw, (856, 174 + OY, 1236, 560 + OY), radius=20, outline="#7C3AED" if hi1 else "#DCE4F0", width=4 if hi1 else 2)
    draw_pill(draw, (880, 198 + OY), "TỔNG HỢP NHANH", font(12, "bold"), hex_rgb("#F3E8FF"), hex_rgb("#7C3AED"), pad_x=12, pad_y=4)
    draw.text((880, 236 + OY), "Study Guide & FAQ", font=font(24, "bold"), fill=hex_rgb("#7C3AED"))
    draw.text((880, 272 + OY), "Tạo tài liệu ôn & sổ tay", font=font(16, "semi"), fill=hex_rgb("#334155"))
    items = [("Study Guide", "Tóm tắt chương + câu hỏi ôn"), ("FAQ", "Hỏi đáp nhanh quy định trường"), ("Briefing Doc", "Bản tóm lược 45 trang → 1 trang")]
    iy = 322 + OY
    for ttl, dsc in items:
        rrect(draw, (880, iy, 1212, iy + 62), radius=12, fill=hex_rgb("#F3E8FF"))
        draw.text((898, iy + 10), ttl, font=font(16, "bold"), fill=hex_rgb("#6D28D9"))
        draw.text((898, iy + 34), dsc, font=font(13, "reg"), fill=hex_rgb("#475569"))
        iy += 74


def render_d5_privacy(draw, step, p, t):
    OY = 36
    card(draw, (44, 168 + OY, 622, 558 + OY), radius=22, fill="#F0FDF4", outline="#137333", width=4 if step == 0 else 2)
    draw_check(draw, 92, 220 + OY, 24, bg="#137333")
    draw.text((130, 194 + OY), "Google Workspace for Education", font=font(24, "bold"), fill=hex_rgb("#137333"))
    draw.text((130, 228 + OY), "Tài khoản trường học / tổ chức được duyệt", font=font(15, "reg"), fill=hex_rgb("#166534"))
    good_items = [
        "KHÔNG dùng prompt để huấn luyện model AI",
        "KHÔNG có nhân viên (human reviewers) đọc chat",
        "KHÔNG bán dữ liệu hay chạy quảng cáo",
        "Hỗ trợ tuân thủ FERPA & COPPA",
    ]
    gy = 284 + OY
    for it in good_items:
        rrect(draw, (68, gy, 598, gy + 52), radius=12, fill=hex_rgb("#FFFFFF"), outline=hex_rgb("#86EFAC"), width=1)
        draw_check(draw, 96, gy + 26, 13, bg="#137333")
        draw.text((122, gy + 15), it, font=font(16, "semi"), fill=hex_rgb("#14532D"))
        gy += 64

    card(draw, (658, 168 + OY, 1236, 558 + OY), radius=22, fill="#FFF5F5", outline="#C5221F", width=4 if step == 1 else 2)
    draw_cross(draw, 706, 220 + OY, 24, bg="#C5221F")
    draw.text((744, 194 + OY), "Tài khoản cá nhân (Personal)", font=font(24, "bold"), fill=hex_rgb("#991B1B"))
    draw.text((744, 228 + OY), "Chính sách bảo vệ dữ liệu khác biệt!", font=font(15, "reg"), fill=hex_rgb("#991B1B"))
    bad_items = [
        "CẤM dán PII: Họ tên đầy đủ + Điểm số",
        "CẤM dán CCCD / Số điện thoại / Địa chỉ nhà",
        "CẤM dán hồ sơ y tế, IEP, kỷ luật học sinh",
        "CẤM dán mật khẩu tài khoản",
    ]
    by = 284 + OY
    for it in bad_items:
        rrect(draw, (682, by, 1212, by + 52), radius=12, fill=hex_rgb("#FFFFFF"), outline=hex_rgb("#FCA5A5"), width=1)
        draw_cross(draw, 710, by + 26, 13, bg="#C5221F")
        draw.text((736, by + 15), it, font=font(16, "semi"), fill=hex_rgb("#7F1D1D"))
        by += 64


def render_d5_anonymize(draw, step, p, t):
    OY = 34
    draw_pill(draw, (44, 164 + OY), "QUY TRÌNH ANONYMIZE (ẨN DANH HÓA)", font(14, "bold"), hex_rgb("#FEF7E0"), hex_rgb("#B06000"), pad_x=16, pad_y=6, outline=hex_rgb("#F59E0B"), width=2)

    card(draw, (44, 214 + OY, 574, 434 + OY), radius=20, fill="#FCE8E6", outline="#C5221F", width=3)
    draw_cross(draw, 84, 250 + OY, 14, bg="#C5221F")
    draw.text((108, 236 + OY), "TRƯỚC: Dữ liệu thô có PII", font=font(20, "bold"), fill=hex_rgb("#991B1B"))
    rrect(draw, (72, 282 + OY, 546, 408 + OY), radius=14, fill=hex_rgb("#FFFFFF"), outline=hex_rgb("#FCA5A5"), width=1)
    draw.text((92, 300 + OY), "Học sinh: Nguyễn Văn An · Lớp 9A", font=font(17, "bold"), fill=hex_rgb("#7F1D1D"))
    draw.text((92, 333 + OY), "SĐT PH: 0912-345-678 · Hồ sơ IEP", font=font(17, "bold"), fill=hex_rgb("#7F1D1D"))
    draw.text((92, 366 + OY), "Điểm: 4.5 / 10 — Bài luận mẫu...", font=font(17, "reg"), fill=hex_rgb("#334155"))

    rp = ease_out(p * 1.15) if step == 0 else 1.0
    if rp > 0.05:
        rrect(draw, (172, 299 + OY, 172 + int(272 * rp), 325 + OY), radius=5, fill=hex_rgb("#1E293B"))
        rrect(draw, (162, 332 + OY, 162 + int(292 * rp), 358 + OY), radius=5, fill=hex_rgb("#1E293B"))

    draw_arrow(draw, (592, 324 + OY), (688, 324 + OY), hex_rgb("#137333"), width=6, head=14)
    draw.text((598, 290 + OY), "Ẩn danh", font=font(15, "bold"), fill=hex_rgb("#137333"))

    card(draw, (706, 214 + OY, 1236, 434 + OY), radius=20, fill="#E6F4EA", outline="#137333", width=3)
    draw_check(draw, 746, 250 + OY, 14, bg="#137333")
    draw.text((770, 236 + OY), "SAU: An toàn để nhờ góp ý", font=font(20, "bold"), fill=hex_rgb("#137333"))
    rrect(draw, (734, 282 + OY, 1210, 408 + OY), radius=14, fill=hex_rgb("#FFFFFF"), outline=hex_rgb("#86EFAC"), width=1)
    draw.text((754, 300 + OY), "Nhãn chung: [Student A]", font=font(17, "bold"), fill=hex_rgb("#137333"))
    draw.text((754, 333 + OY), "Đã xóa toàn bộ SĐT, địa chỉ, IEP", font=font(17, "semi"), fill=hex_rgb("#166534"))
    draw.text((754, 366 + OY), "“Hãy gợi ý cách nhận xét đoạn bài viết này...”", font=font(16, "reg"), fill=hex_rgb("#334155"))

    card(draw, (44, 462 + OY, 1236, 566 + OY), radius=16, fill="#FEF7E0" if step == 1 else "#FFFFFF", outline="#F59E0B" if step == 1 else "#DCE4F0", width=3 if step == 1 else 2)
    draw_pill(draw, (72, 478 + OY), "LƯU Ý", font(13, "bold"), hex_rgb("#F59E0B"), hex_rgb("#0F172A"), pad_x=11, pad_y=4)
    draw.text((146, 479 + OY), "Bẫy Đúng / Sai hay gặp:", font=font(18, "bold"), fill=hex_rgb("#B06000"))
    draw.text((72, 514 + OY), "KHÔNG mặc định mọi tiện ích mở rộng (browser extension) miễn phí đều đạt chuẩn bảo mật. Chỉ dùng công cụ nhà trường phê duyệt!", font=font(16, "semi"), fill=hex_rgb("#1E293B"))


def render_d6_ethics(draw, step, p, t):
    OY = 36
    draw_pill(draw, (44, 162 + OY), "HUMAN-IN-THE-LOOP WORKFLOW", font(13, "bold"), hex_rgb("#FCE8E6"), hex_rgb("#C5221F"), pad_x=14, pad_y=5, outline=hex_rgb("#C5221F"), width=1)
    nodes = [
        ("1", "Prompt", "Viết lệnh chuẩn", "#1A73E8", "#E8F0FE"),
        ("2", "AI Draft", "Nháp ban đầu", "#7C3AED", "#F3E8FF"),
        ("3", "Cross-check", "Kiểm chứng nguồn", "#B06000", "#FEF7E0"),
        ("4", "Bias Review", "Rà soát công bằng", "#0891B2", "#ECFEFF"),
        ("5", "Teacher Decides", "Giáo viên chốt!", "#137333", "#E6F4EA"),
    ]
    nx = 44
    for i, (num, ttl, sub, clr, soft) in enumerate(nodes):
        card(draw, (nx, 212 + OY, nx + 216, 372 + OY), radius=18, fill=soft, outline=clr, width=3)
        draw.ellipse((nx + 82, 228 + OY, nx + 134, 280 + OY), fill=hex_rgb(clr))
        draw.text((nx + 100, 238 + OY), num, font=font(24, "bold"), fill=hex_rgb("#FFFFFF"))
        draw.text((nx + 16, 296 + OY), ttl, font=font(18, "bold"), fill=hex_rgb(clr))
        draw.text((nx + 16, 328 + OY), sub, font=font(14, "reg"), fill=hex_rgb("#334155"))
        if i < 4:
            draw_arrow(draw, (nx + 220, 292 + OY), (nx + 240, 292 + OY), hex_rgb("#475569"), width=4, head=9)
        nx += 244

    hi1 = step == 1
    card(draw, (44, 402 + OY, 622, 562 + OY), radius=18, outline="#B06000" if hi1 else "#DCE4F0", width=3 if hi1 else 2)
    draw.text((70, 422 + OY), "Kiểm chứng chéo (Cross-check)", font=font(21, "bold"), fill=hex_rgb("#92400E"))
    draw_cross(draw, 82, 474 + OY, 10, bg="#C5221F")
    draw.text((100, 463 + OY), "Đừng chỉ hỏi lại chatbot: “Are you sure?”", font=font(16, "semi"), fill=hex_rgb("#C5221F"))
    draw_check(draw, 82, 512 + OY, 10, bg="#137333")
    draw.text((100, 501 + OY), "Đối chiếu số liệu với báo cáo / nguồn uy tín gốc", font=font(16, "semi"), fill=hex_rgb("#137333"))

    card(draw, (658, 402 + OY, 1236, 562 + OY), radius=18, outline="#1A73E8" if hi1 else "#DCE4F0", width=3 if hi1 else 2)
    draw.text((684, 422 + OY), "Transparency & Academic integrity", font=font(21, "bold"), fill=hex_rgb("#1557B0"))
    draw_check(draw, 696, 474 + OY, 10, bg="#137333")
    draw.text((714, 463 + OY), "Minh bạch khi có AI hỗ trợ tạo học liệu", font=font(16, "semi"), fill=hex_rgb("#1E293B"))
    draw_check(draw, 696, 512 + OY, 10, bg="#137333")
    draw.text((714, 501 + OY), "Nêu rõ quy tắc được dùng / cấm dùng trên lớp", font=font(16, "semi"), fill=hex_rgb("#1E293B"))


def render_d6_traps(draw, step, p, t):
    OY = 36
    draw_pill(draw, (44, 162 + OY), "4 ĐÁP ÁN BẪY — GẶP LÀ LOẠI NGAY!", font(15, "bold"), hex_rgb("#C5221F"), hex_rgb("#FFFFFF"), pad_x=16, pad_y=6)
    traps = [
        ("1", "Dán PII vào AI cá nhân", "Họ tên, điểm số, địa chỉ, y tế, IEP, mật khẩu học sinh"),
        ("2", "Tin AI 100% — bỏ kiểm chứng", "Không đối chiếu số liệu, trích dẫn (hallucination & bias)"),
        ("3", "Thay thế hoàn toàn giáo viên", "Tự động chấm điểm cuối kỳ mà không đọc bài / review"),
        ("4", "Để AI làm hộ toàn bộ bài tập", "Nộp nguyên văn bài luận do AI viết = gian lận học thuật"),
    ]
    pos = [(44, 218 + OY), (656, 218 + OY), (44, 398 + OY), (656, 398 + OY)]
    for i, ((num, ttl, desc), (x, y)) in enumerate(zip(traps, pos)):
        ap = ease_out(p * 1.6 - i * 0.16)
        card(draw, (x, y, x + 580, y + 160), radius=18, fill="#FFF5F5", outline="#C5221F", width=3)
        draw_cross(draw, x + 48, y + 80, 26, bg="#C5221F")
        draw.text((x + 92, y + 28), f"Bẫy {num}: {ttl}", font=font(20, "bold"), fill=hex_rgb("#991B1B"))
        draw_wrapped(draw, (x + 92, y + 66), desc, font(15, "reg"), hex_rgb("#475569"), 340, line_gap=4)
        if ap > 0.2:
            rrect(draw, (x + 448, y + 108, x + 560, y + 140), radius=8, fill=hex_rgb("#C5221F"))
            draw.text((x + 462, y + 115), "LOẠI NGAY", font=font(13, "bold"), fill=hex_rgb("#FFFFFF"))


def render_d6_final(draw, step, p, t):
    OY = 36
    steps = [
        ("1", "Mock Exam EN", "Đạt ≥ 33 / 37 (89%)", "#1A73E8", "#E8F0FE"),
        ("2", "Rà Checklist", "Chrome mới · Tên đúng", "#137333", "#E6F4EA"),
        ("3", "Take Exam", "1 phiên liên tục · Tự tin!", "#7C3AED", "#F3E8FF"),
    ]
    sx = 44
    for i, (num, ttl, sub, clr, soft) in enumerate(steps):
        card(draw, (sx, 186 + OY, sx + 366, 370 + OY), radius=22, fill=soft, outline=clr, width=4)
        draw.ellipse((sx + 28, 214 + OY, sx + 88, 274 + OY), fill=hex_rgb(clr))
        draw.text((sx + 48, 224 + OY), num, font=font(30, "bold"), fill=hex_rgb("#FFFFFF"))
        draw.text((sx + 108, 216 + OY), ttl, font=font(25, "bold"), fill=hex_rgb(clr))
        draw.text((sx + 108, 254 + OY), sub, font=font(18, "semi"), fill=hex_rgb("#1E293B"))
        rrect(draw, (sx + 28, 304 + OY, sx + 338, 344 + OY), radius=10, fill=hex_rgb("#FFFFFF"))
        draw_check(draw, sx + 50, 324 + OY, 10, bg=clr)
        foot = "Sẵn sàng trước hạn 10/01/2027" if i == 2 else ("Retry câu sai đến 100%" if i == 0 else "Đủ 45–75 phút yên tĩnh")
        draw.text((sx + 68, 314 + OY), foot, font=font(14, "bold"), fill=hex_rgb(clr))
        if i < 2:
            draw_arrow(draw, (sx + 372, 278 + OY), (sx + 412, 278 + OY), hex_rgb("#16202E"), width=5, head=12)
        sx += 412

    card(draw, (44, 404 + OY, 1236, 560 + OY), radius=22, fill="#0F172A", outline="#FBBF24", width=3)
    draw.text((78, 428 + OY), "Đọc kỹ các từ khóa in hoa trong đề tiếng Anh:", font=font(20, "bold"), fill=hex_rgb("#F8FAFC"))
    pass_txt = "Chúc bạn PASS ngay lần đầu!"
    pbb = draw.textbbox((0, 0), pass_txt, font=font(19, "bold"))
    draw.text((1202 - (pbb[2] - pbb[0]), 430 + OY), pass_txt, font=font(19, "bold"), fill=hex_rgb("#4ADE80"))
    kx = 78
    for kw in ["BEST", "MOST", "FIRST", "NOT", "EXCEPT", "Select TWO"]:
        box = draw_pill(draw, (kx, 476 + OY), kw, font(20, "bold"), hex_rgb("#FBBF24"), hex_rgb("#0F172A"), pad_x=20, pad_y=10)
        kx = box[2] + 18


SCENE_MAP = {
    "intro": render_intro,
    "d1_foundations": render_d1_foundations,
    "d1_limits": render_d1_limits,
    "d2_parts": render_d2_parts,
    "d2_iteration": render_d2_iteration,
    "d3_tools": render_d3_tools,
    "d3_diff": render_d3_diff,
    "d4_notebooklm": render_d4_notebooklm,
    "d4_features": render_d4_features,
    "d5_privacy": render_d5_privacy,
    "d5_anonymize": render_d5_anonymize,
    "d6_ethics": render_d6_ethics,
    "d6_traps": render_d6_traps,
    "d6_final": render_d6_final,
}


# ---------- AUDIO & LOUDNESS (-14 LUFS, 2-pass linear) ----------
def ffprobe_duration(path: Path) -> float:
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
        text=True,
    ).strip()
    return float(out)


def concat_and_loudnorm(wav_list: list[Path], out_wav: Path, target_i: float = -14.0, target_tp: float = -1.0, target_lra: float = 11.0) -> float:
    list_file = out_wav.with_suffix(".concat.txt")
    with open(list_file, "w", encoding="utf-8") as f:
        for p in wav_list:
            esc = str(p).replace("'", "'\\''")
            f.write(f"file '{esc}'\n")
    raw_wav = out_wav.with_suffix(".raw.wav")
    subprocess.check_call(
        ["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(list_file), "-c:a", "pcm_s16le", "-ar", "24000", "-ac", "1", str(raw_wav)]
    )

    # Pass 1: measure loudness
    p1 = subprocess.run(
        [
            "ffmpeg", "-y", "-i", str(raw_wav),
            "-af", f"loudnorm=I={target_i}:TP={target_tp}:LRA={target_lra}:print_format=json",
            "-f", "null", "-",
        ],
        capture_output=True, text=True, check=True,
    )
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", p1.stderr, re.S)
    if not m:
        raise RuntimeError(f"Could not parse loudnorm JSON from ffmpeg stderr:\n{p1.stderr[-500:]}")
    stats = json.loads(m.group(0))

    # Pass 2: apply exact linear gain (+ safety limiter so TP <= -1.0 dBFS)
    af = (
        f"loudnorm=I={target_i}:TP={target_tp}:LRA={target_lra}"
        f":measured_I={stats['input_i']}:measured_TP={stats['input_tp']}"
        f":measured_LRA={stats['input_lra']}:measured_thresh={stats['input_thresh']}"
        f":offset={stats['target_offset']}:linear=true"
    )
    subprocess.check_call(
        ["ffmpeg", "-y", "-v", "error", "-i", str(raw_wav), "-af", af, "-c:a", "pcm_s16le", "-ar", "24000", "-ac", "1", str(out_wav)]
    )
    raw_wav.unlink(missing_ok=True)
    return ffprobe_duration(out_wav)


# ---------- STRICT NON-OVERLAPPING 2-LINE WEBVTT ----------
def format_vtt_time(sec: float) -> str:
    ms = int(round(max(0.0, sec) * 1000))
    h, rem = divmod(ms, 3600000)
    m, rem = divmod(rem, 60000)
    s, ms = divmod(rem, 1000)
    return f"{h:02d}:{m:02d}:{s:02d}.{ms:03d}"


def split_long_seg(seg: dict, max_chars: int = 76) -> list[dict]:
    """Split a long VI segment into timed sub-segments proportionally by character length."""
    txt = seg["text"].strip()
    if seg["lang"] == "en" or len(txt) <= max_chars:
        return [seg]
    # Split on punctuation first, then words
    tokens = txt.split()
    pieces = []
    cur = ""
    for w in tokens:
        if cur and len(cur) + 1 + len(w) > max_chars:
            pieces.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    if cur:
        pieces.append(cur)
    total_len = sum(len(p) for p in pieces)
    dur = max(0.2, seg["end"] - seg["start"])
    out = []
    cur_t = seg["start"]
    for i, piece in enumerate(pieces):
        share = dur * (len(piece) / total_len)
        nxt_t = seg["end"] if i == len(pieces) - 1 else cur_t + share
        out.append({"lang": seg["lang"], "text": piece, "start": round(cur_t, 3), "end": round(nxt_t, 3)})
        cur_t = nxt_t
    return out


def wrap_two_lines(text_plain: str, max_line: int = 44) -> str:
    """Wrap caption cue nicely into at most 2 balanced lines (preserving HTML tags)."""
    # Compute plain text length without <b></b>
    plain = re.sub(r"</?b>", "", text_plain)
    if len(plain) <= max_line:
        return text_plain
    # Split into token chunks keeping <b>...</b> intact
    parts = re.findall(r"<b>.*?</b>|\S+", text_plain)
    best_idx = 1
    best_diff = 10**9
    for i in range(1, len(parts)):
        l1 = len(re.sub(r"</?b>", "", " ".join(parts[:i])))
        l2 = len(re.sub(r"</?b>", "", " ".join(parts[i:])))
        diff = abs(l1 - l2)
        if diff < best_diff:
            best_diff = diff
            best_idx = i
    return " ".join(parts[:best_idx]) + "\n" + " ".join(parts[best_idx:])


def write_clean_vtt(beats: list[dict], out_path: Path, total_dur: float) -> int:
    cues = []
    for b in beats:
        expanded = []
        for s in b["segs"]:
            expanded.extend(split_long_seg(s, max_chars=74))
        cur = []
        cur_len = 0
        for s in expanded:
            tlen = len(s["text"].strip())
            if cur and cur_len + 1 + tlen > 82:
                cues.append(cur)
                cur = [s]
                cur_len = tlen
            else:
                cur.append(s)
                cur_len += tlen + 1
        if cur:
            cues.append(cur)

    # Convert to raw (start, end, text) and enforce ZERO overlap!
    timed = []
    for grp in cues:
        t0 = max(0.0, float(grp[0]["start"]))
        t1 = min(total_dur, float(grp[-1]["end"]) + 0.08)
        raw_txt = " ".join(f"<b>{s['text'].strip()}</b>" if s["lang"] == "en" else s["text"].strip() for s in grp)
        wrapped = wrap_two_lines(raw_txt, max_line=44)
        timed.append([t0, t1, wrapped])

    for i in range(len(timed) - 1):
        # Strictly end at least 20ms before the next cue starts
        if timed[i][1] >= timed[i + 1][0] - 0.020:
            timed[i][1] = max(timed[i][0] + 0.15, timed[i + 1][0] - 0.020)
        # Guarantee strictly monotonic start
        if timed[i + 1][0] <= timed[i][1]:
            timed[i + 1][0] = timed[i][1] + 0.020
            if timed[i + 1][1] <= timed[i + 1][0] + 0.15:
                timed[i + 1][1] = min(total_dur, timed[i + 1][0] + 0.40)

    lines = ["WEBVTT", ""]
    for idx, (t0, t1, txt) in enumerate(timed, 1):
        lines.append(str(idx))
        lines.append(f"{format_vtt_time(t0)} --> {format_vtt_time(t1)}")
        lines.append(txt)
        lines.append("")
    out_path.write_text("\n".join(lines), encoding="utf-8")
    return len(timed)


# ---------- POSTER & VIDEO RENDERING ----------
def render_main_poster(total_dur: float):
    img = get_bg("#1A73E8")
    draw = ImageDraw.Draw(img, "RGBA")
    draw.rectangle((0, 0, W, 10), fill=hex_rgb("#1A73E8"))
    draw.rectangle((W // 3, 0, 2 * W // 3, 10), fill=hex_rgb("#34A853"))
    draw.rectangle((2 * W // 3, 0, W, 10), fill=hex_rgb("#F9AB00"))

    card(draw, (64, 62, W - 64, H - 62), radius=28, fill="#FFFFFF", outline="#DCE4F0", width=2)
    draw_pill(draw, (112, 114), "7 VIDEO THEO LỘ TRÌNH · HD 720p · SCRIPT ẨN/HIỆN", font(16, "bold"), hex_rgb("#E8F0FE"), hex_rgb("#1A73E8"), pad_x=18, pad_y=8)
    draw.text((112, 178), "Ôn Thi Chứng Chỉ", font=font(54, "bold"), fill=hex_rgb("#16202E"))
    draw.text((112, 248), "Gemini Certified Educator", font=font(54, "bold"), fill=hex_rgb("#1A73E8"))
    draw.text((112, 330), "Giải thích từng bước bằng tiếng Việt · Phát âm chuẩn từ khóa en-US", font=font(24, "reg"), fill=hex_rgb("#475569"))

    badges = [("Ngày 1–6b · 7 Phần", "#1A73E8", "#E8F0FE"), ("Khung PARTS", "#7C3AED", "#F3E8FF"), ("NotebookLM", "#137333", "#E6F4EA"), ("Bảo mật & PII", "#B06000", "#FEF7E0")]
    bx = 112
    for lbl, fg, bg in badges:
        b = draw_pill(draw, (bx, 404), lbl, font(19, "bold"), hex_rgb(bg), hex_rgb(fg), pad_x=18, pad_y=10, outline=hex_rgb(fg), width=2)
        bx = b[2] + 16

    cx, cy = W - 196, 250
    draw.ellipse((cx - 72, cy - 72, cx + 72, cy + 72), fill=hex_rgb("#1A73E8"))
    draw.polygon([(cx - 18, cy - 32), (cx - 18, cy + 32), (cx + 36, cy)], fill=hex_rgb("#FFFFFF"))

    mm, ss = divmod(int(total_dur), 60)
    rrect(draw, (112, 496, W - 112, 594), radius=18, fill=hex_rgb("#0F172A"))
    draw.text((146, 524), f"7 phần tách riêng + Bản trọn bộ {mm:02d}:{ss:02d}  ·  -14 LUFS  ·  26 từ khóa EN-US", font=font(21, "bold"), fill=hex_rgb("#F8FAFC"))
    img.convert("RGB").save(OUT_WEB / "poster.png", optimize=True)


def render_mp4(beats: list[dict], chapters: list[dict], audio_wav: Path, out_mp4: Path, total_dur: float, mode_label: str, poster_path: Path = None):
    total_frames = int(math.ceil(total_dur * FPS))
    cmd = [
        "ffmpeg", "-y", "-v", "error",
        "-f", "rawvideo", "-vcodec", "rawvideo",
        "-s", f"{W}x{H}", "-pix_fmt", "rgb24", "-r", str(FPS),
        "-i", "-",
        "-i", str(audio_wav),
        "-c:v", "libx264", "-preset", "fast", "-tune", "animation",
        "-crf", "23", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "96k", "-ar", "24000", "-ac", "1",
        "-movflags", "+faststart",
        "-shortest",
        str(out_mp4),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)

    b_idx = 0
    cached_key = None
    cached_bytes = None
    poster_saved = False
    poster_target_t = min(total_dur * 0.45, beats[-1]["start"] + 1.5) if beats else 1.5

    for f_idx in range(total_frames):
        t = f_idx / FPS
        while b_idx + 1 < len(beats) and t >= beats[b_idx]["end"] + 0.25:
            b_idx += 1
        beat = beats[b_idx]
        ch = chapters[beat["chapter_idx"]]
        p = max(0.0, min(1.0, (t - beat["start"] + 0.15) / 1.2))
        scene = beat["scene"]
        is_live = (scene == "d4_features") or (scene == "d1_foundations" and beat["step_index"] == 2)

        # Smart frame reuse when static (exact same visual, 4x faster render!)
        if is_live or p < 1.0:
            key = (f_idx,)
        else:
            key = (beat["id"], int(t))

        if key != cached_key:
            img = get_bg(ch["accent"])
            draw = ImageDraw.Draw(img, "RGBA")
            draw_chrome(draw, ch, t, total_dur, mode_label=mode_label)
            SCENE_MAP[scene](draw, beat["step_index"], p, t)
            rgb = img.convert("RGB")
            if poster_path is not None and not poster_saved and t >= poster_target_t:
                rgb.save(poster_path, optimize=True)
                poster_saved = True
            cached_bytes = rgb.tobytes()
            cached_key = key

        proc.stdin.write(cached_bytes)

    if poster_path is not None and not poster_saved and cached_bytes is not None:
        Image.frombytes("RGB", (W, H), cached_bytes).save(poster_path, optimize=True)

    proc.stdin.close()
    ret = proc.wait()
    if ret != 0:
        raise RuntimeError(f"ffmpeg failed ({ret}) for {out_mp4}")


def build_part_beats(orig_beats: list[dict], lead_dur: float, gap_beat_dur: float) -> tuple[list[dict], list[Path], float]:
    """Re-time beats starting cleanly at lead_dur inside a standalone part video."""
    re_beats = []
    wav_list = [CACHE_DIR / "gap_lead.wav"]
    cursor = lead_dur
    for i, b in enumerate(orig_beats):
        if i > 0:
            wav_list.append(CACHE_DIR / "gap_beat.wav")
            cursor += gap_beat_dur
        bwav = BEAT_DIR / f"{b['id']}.wav"
        dur = ffprobe_duration(bwav)
        shift = cursor - b["start"]
        new_segs = []
        for s in b["segs"]:
            new_segs.append({
                "lang": s["lang"],
                "text": s["text"],
                "start": round(s["start"] + shift, 3),
                "end": round(s["end"] + shift, 3),
            })
        re_beats.append({
            "id": b["id"],
            "chapter_idx": b["chapter_idx"],
            "scene": b["scene"],
            "step_index": b["step_index"],
            "start": round(cursor, 3),
            "end": round(cursor + dur, 3),
            "duration": round(dur, 3),
            "segs": new_segs,
        })
        wav_list.append(bwav)
        cursor += dur
    wav_list.append(CACHE_DIR / "gap_tail.wav")
    return re_beats, wav_list, cursor


def main():
    tl_path = CACHE_DIR / "timeline.json"
    tl = json.loads(tl_path.read_text(encoding="utf-8"))
    orig_beats = tl["beats"]
    orig_chapters = tl["chapters"]

    lead_dur = ffprobe_duration(CACHE_DIR / "gap_lead.wav")
    gap_beat_dur = ffprobe_duration(CACHE_DIR / "gap_beat.wav")
    gap_ch_dur = ffprobe_duration(CACHE_DIR / "gap_chapter.wav")

    # -------- 1) Build 7 standalone roadmap parts --------
    parts_meta_out = []
    print("=== Building 7 standalone roadmap videos (-14 LUFS, clean canvas, zero-overlap VTT) ===", flush=True)
    for idx, ch in enumerate(orig_chapters):
        pm = PART_META[idx]
        slug = pm["slug"]
        ch_beats = [b for b in orig_beats if b["chapter_idx"] == idx]
        re_beats, wav_list, _ = build_part_beats(ch_beats, lead_dur, gap_beat_dur)

        part_wav = PARTS_AUDIO_DIR / f"{slug}.wav"
        part_dur = concat_and_loudnorm(wav_list, part_wav, target_i=-14.0, target_tp=-1.0, target_lra=11.0)

        part_mp4 = PARTS_OUT / f"{slug}.mp4"
        part_vtt = PARTS_OUT / f"{slug}.vtt"
        part_png = PARTS_OUT / f"{slug}.png"

        cue_cnt = write_clean_vtt(re_beats, part_vtt, part_dur)
        render_mp4(re_beats, orig_chapters, part_wav, part_mp4, part_dur, mode_label="part", poster_path=part_png)
        size_mb = part_mp4.stat().st_size / (1024 * 1024)
        print(f"  [Part {pm['part_num']}/7] {slug}.mp4 | {part_dur:5.1f}s | {size_mb:.2f} MB | {cue_cnt} cues", flush=True)

        parts_meta_out.append({
            **pm,
            "id": ch["id"],
            "code": ch["code"],
            "title": ch["title"],
            "subtitle": ch["subtitle"],
            "accent": ch["accent"],
            "accent_soft": ch["accent_soft"],
            "duration": round(part_dur, 2),
            "size_mb": round(size_mb, 2),
            "video": f"./assets/videos/parts/{slug}.mp4",
            "vtt": f"./assets/videos/parts/{slug}.vtt",
            "poster": f"./assets/videos/parts/{slug}.png",
            "beats": [
                {
                    "id": b["id"],
                    "chapter_idx": b["chapter_idx"],
                    "start": b["start"],
                    "end": b["end"],
                    "segs": b["segs"],
                }
                for b in re_beats
            ],
        })

    # -------- 2) Rebuild full combined master video (-14 LUFS, clean canvas) --------
    print("=== Building full combined master video (-14 LUFS, clean canvas, zero-overlap VTT) ===", flush=True)
    full_wav_list = [CACHE_DIR / "gap_lead.wav"]
    full_beats = []
    cursor = lead_dur
    prev_ch = None
    for b in orig_beats:
        if prev_ch is not None:
            if b["chapter_idx"] != prev_ch:
                full_wav_list.append(CACHE_DIR / "gap_chapter.wav")
                cursor += gap_ch_dur
            else:
                full_wav_list.append(CACHE_DIR / "gap_beat.wav")
                cursor += gap_beat_dur
        prev_ch = b["chapter_idx"]
        bwav = BEAT_DIR / f"{b['id']}.wav"
        dur = ffprobe_duration(bwav)
        shift = cursor - b["start"]
        full_beats.append({
            "id": b["id"],
            "chapter_idx": b["chapter_idx"],
            "scene": b["scene"],
            "step_index": b["step_index"],
            "start": round(cursor, 3),
            "end": round(cursor + dur, 3),
            "duration": round(dur, 3),
            "segs": [
                {"lang": s["lang"], "text": s["text"], "start": round(s["start"] + shift, 3), "end": round(s["end"] + shift, 3)}
                for s in b["segs"]
            ],
        })
        full_wav_list.append(bwav)
        cursor += dur
    full_wav_list.append(CACHE_DIR / "gap_tail.wav")

    full_wav = CACHE_DIR / "master_audio_14lufs.wav"
    full_dur = concat_and_loudnorm(full_wav_list, full_wav, target_i=-14.0, target_tp=-1.0, target_lra=11.0)
    full_mp4 = OUT_WEB / "gemini-educator-masterclass.mp4"
    full_vtt = OUT_WEB / "gemini-educator-masterclass.vtt"

    full_cue_cnt = write_clean_vtt(full_beats, full_vtt, full_dur)
    render_main_poster(full_dur)
    render_mp4(full_beats, orig_chapters, full_wav, full_mp4, full_dur, mode_label="full", poster_path=None)
    full_size_mb = full_mp4.stat().st_size / (1024 * 1024)
    print(f"  [Full] gemini-educator-masterclass.mp4 | {full_dur:5.1f}s | {full_size_mb:.2f} MB | {full_cue_cnt} cues", flush=True)

    # Rebuild chapters ranges & keyword jump times
    chapters_out = []
    for idx, ch in enumerate(orig_chapters):
        cb = [b for b in full_beats if b["chapter_idx"] == idx]
        cs = 0.0 if idx == 0 else max(0.0, cb[0]["start"] - 0.35)
        ce = full_dur if idx == len(orig_chapters) - 1 else min(full_dur, cb[-1]["end"] + 0.35)
        chapters_out.append({
            **ch,
            **PART_META[idx],
            "idx": idx,
            "start": round(cs, 2),
            "end": round(ce, 2),
            "duration": round(ce - cs, 2),
            "part_slug": PART_META[idx]["slug"],
        })

    beat_starts = {b["id"]: b["start"] for b in full_beats}
    beat_part_map = {b["id"]: b["chapter_idx"] for b in full_beats}
    kw_out = []
    for kw in KEYWORDS:
        ch_idx = beat_part_map.get(kw["beat_id"], 0)
        part_beat = next((pb for pb in parts_meta_out[ch_idx]["beats"] if pb["id"] == kw["beat_id"]), None)
        kw_out.append({
            **kw,
            "audio": f"./assets/videos/keywords/{kw['slug']}.mp3",
            "time": round(max(0.0, beat_starts.get(kw["beat_id"], 0.0)), 2),
            "part_idx": ch_idx,
            "part_time": round(max(0.0, part_beat["start"] if part_beat else 0.0), 2),
        })

    web_meta = {
        "title": "Video Trực Quan Theo Lộ Trình: Gemini Certified Educator (en-US)",
        "subtitle": "7 video tách theo lộ trình Ngày 1–6b + bản trọn bộ · Hình sạch không bị che · Script song ngữ bật/tắt linh hoạt",
        "video": "./assets/videos/gemini-educator-masterclass.mp4",
        "vtt": "./assets/videos/gemini-educator-masterclass.vtt",
        "poster": "./assets/videos/poster.png",
        "total_duration": round(full_dur, 2),
        "size_mb": round(full_size_mb, 2),
        "voices": tl["voices"],
        "loudness_target": "-14 LUFS",
        "parts": parts_meta_out,
        "chapters": chapters_out,
        "beats": [
            {
                "id": b["id"],
                "chapter_idx": b["chapter_idx"],
                "start": b["start"],
                "end": b["end"],
                "segs": b["segs"],
            }
            for b in full_beats
        ],
        "keywords": kw_out,
    }
    (OUT_WEB / "chapters.json").write_text(json.dumps(web_meta, ensure_ascii=False, indent=2), encoding="utf-8")
    print("DONE! All 7 part videos + full master video + clean VTTs + chapters.json built successfully.")


if __name__ == "__main__":
    main()
