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
FPS = 24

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


# ---------- PROGRESSIVE REVEAL & MOTION ENGINE ----------
def ease_out_back(x: float) -> float:
    x = max(0.0, min(1.0, x))
    c1 = 1.15  # subtle, tasteful overshoot (~3%)
    c3 = c1 + 1.0
    return 1.0 + c3 * ((x - 1.0) ** 3) + c1 * ((x - 1.0) ** 2)


def ease_in_out(x: float) -> float:
    x = max(0.0, min(1.0, x))
    return 3.0 * x * x - 2.0 * x * x * x


_ANIM_DIRTY = False


def mark_anim():
    global _ANIM_DIRTY
    _ANIM_DIRTY = True


def rev(t: float, t0: float, dur: float = 0.48, overshoot: bool = False) -> float:
    """0..1 eased reveal progress starting at t0."""
    if t <= t0:
        return 0.0
    if t >= t0 + dur:
        return 1.0
    mark_anim()
    u = (t - t0) / max(0.01, dur)
    return ease_out_back(u) if overshoot else ease_out(u)


def ramp(t: float, t0: float, dur: float = 0.40) -> float:
    """Smooth 0..1 linear-eased transition (never overshoots, great for opacity/lift)."""
    if t <= t0:
        return 0.0
    if t >= t0 + dur:
        return 1.0
    mark_anim()
    return ease_in_out((t - t0) / max(0.01, dur))


def seg_find(beat: dict, needle: str, occurrence: int = 0):
    nd = needle.lower()
    seen = 0
    for s in beat.get("segs", []):
        if nd in s["text"].lower():
            if seen == occurrence:
                return s
            seen += 1
    return None


def seg_t(beat: dict, needle: str, default_frac: float = 0.0, edge: str = "start", offset: float = 0.0, occurrence: int = 0) -> float:
    s = seg_find(beat, needle, occurrence=occurrence)
    if s is not None:
        return float(s[edge]) + offset
    return float(beat["start"]) + (float(beat["end"]) - float(beat["start"])) * default_frac + offset


def seg_sub_t(beat: dict, idx: int, frac: float = 0.0) -> float:
    segs = beat.get("segs", [])
    if 0 <= idx < len(segs):
        s = segs[idx]
        return float(s["start"]) + (float(s["end"]) - float(s["start"])) * max(0.0, min(1.0, frac))
    return float(beat["start"]) + (float(beat["end"]) - float(beat["start"])) * max(0.0, min(1.0, frac))


def focus_blend(t: float, start_t: float, end_t: float, revealed_t: float = None, settle: float = 0.72, dur: float = 0.42):
    """Returns (alpha, active_weight 0..1, slide_dy px) for Ghost -> Pop -> Spotlight -> Settle."""
    rt = start_t if revealed_t is None else revealed_t
    rv = ramp(t, rt, dur=dur)
    if rv <= 0.0:
        return 0.0, 0.0, 18.0
    in_w = ramp(t, start_t, dur=0.32)
    out_w = ramp(t, end_t, dur=0.40)
    act = max(0.0, min(1.0, in_w - out_w))
    # While revealed but not yet settled or active, blend smoothly toward settle
    base_alpha = lerp(settle, 1.0, act)
    if t < start_t:
        alpha = rv * settle
    elif t <= end_t:
        alpha = max(rv * settle, rv * base_alpha)
    else:
        alpha = base_alpha
    dy = (1.0 - rv) * 18.0 - act * 7.0
    return alpha, act, dy


def draw_dashed_rrect(draw: ImageDraw.ImageDraw, box, radius: int = 18, color=(203, 213, 225, 160), fill=(248, 250, 253, 90), width: int = 2, dash: int = 10, gap: int = 7):
    """Subtle ghost slot outline so the layout stays balanced before elements pop in."""
    x1, y1, x2, y2 = box
    if fill is not None:
        draw.rounded_rectangle(box, radius=radius, fill=fill)
    # Draw crisp dashed straight edges avoiding corners cleanly
    r = min(radius, (x2 - x1) // 4, (y2 - y1) // 4)
    for (ax, ay, bx, by) in [
        (x1 + r, y1, x2 - r, y1),
        (x1 + r, y2, x2 - r, y2),
        (x1, y1 + r, x1, y2 - r),
        (x2, y1 + r, x2, y2 - r),
    ]:
        dist = math.hypot(bx - ax, by - ay)
        if dist < 1:
            continue
        pos = 0.0
        ux, uy = (bx - ax) / dist, (by - ay) / dist
        while pos < dist:
            seg_end = min(dist, pos + dash)
            draw.line([(ax + ux * pos, ay + uy * pos), (ax + ux * seg_end, ay + uy * seg_end)], fill=color, width=width)
            pos += dash + gap


def draw_partial_arrow(draw: ImageDraw.ImageDraw, p1, p2, progress: float, color, width: int = 4, head: int = 12):
    if progress <= 0.02:
        return
    p = max(0.0, min(1.0, progress))
    x1, y1 = p1
    x2, y2 = p2
    ex = x1 + (x2 - x1) * p
    ey = y1 + (y2 - y1) * p
    draw.line([(x1, y1), (ex, ey)], fill=color, width=width)
    if head > 0 and p >= 0.72:
        hs = head * min(1.0, (p - 0.72) / 0.28)
        ang = math.atan2(y2 - y1, x2 - x1)
        a1 = (ex - hs * math.cos(ang - 0.5), ey - hs * math.sin(ang - 0.5))
        a2 = (ex - hs * math.cos(ang + 0.5), ey - hs * math.sin(ang + 0.5))
        draw.polygon([(ex, ey), a1, a2], fill=color)


def draw_partial_polyline_arrow(draw: ImageDraw.ImageDraw, pts, progress: float, color, width: int = 3, head: int = 11):
    if progress <= 0.01:
        return
    p = max(0.0, min(1.0, progress))
    segs = []
    total = 0.0
    for i in range(len(pts) - 1):
        d = math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1])
        segs.append((pts[i], pts[i + 1], d))
        total += d
    if total <= 0.01:
        return
    target = total * p
    acc = 0.0
    out_pts = [pts[0]]
    for a, b, d in segs:
        if acc + d <= target:
            out_pts.append(b)
            acc += d
        else:
            frac = (target - acc) / max(0.001, d)
            out_pts.append((a[0] + (b[0] - a[0]) * frac, a[1] + (b[1] - a[1]) * frac))
            break
    if len(out_pts) >= 2:
        draw.line(out_pts, fill=color, width=width, joint="curve")
    if p >= 0.88 and len(out_pts) >= 2:
        hs = head * min(1.0, (p - 0.88) / 0.12)
        x1, y1 = out_pts[-2]
        x2, y2 = out_pts[-1]
        ang = math.atan2(y2 - y1, x2 - x1)
        a1 = (x2 - hs * math.cos(ang - 0.5), y2 - hs * math.sin(ang - 0.5))
        a2 = (x2 - hs * math.cos(ang + 0.5), y2 - hs * math.sin(ang + 0.5))
        draw.polygon([(x2, y2), a1, a2], fill=color)


class _OffsetDraw:
    """Lightweight proxy mapping world coordinates into a cropped RGBA layer."""
    __slots__ = ("_d", "_ox", "_oy")

    def __init__(self, draw_obj: ImageDraw.ImageDraw, ox: int, oy: int):
        self._d = draw_obj
        self._ox = ox
        self._oy = oy

    def _box(self, box):
        return (box[0] - self._ox, box[1] - self._oy, box[2] - self._ox, box[3] - self._oy)

    def _pt(self, pt):
        return (pt[0] - self._ox, pt[1] - self._oy)

    def _pts(self, pts):
        return [(p[0] - self._ox, p[1] - self._oy) for p in pts]

    def text(self, xy, text, *args, **kwargs):
        return self._d.text(self._pt(xy), text, *args, **kwargs)

    def textbbox(self, xy, text, *args, **kwargs):
        return self._d.textbbox(xy, text, *args, **kwargs)

    def rounded_rectangle(self, box, *args, **kwargs):
        return self._d.rounded_rectangle(self._box(box), *args, **kwargs)

    def rectangle(self, box, *args, **kwargs):
        return self._d.rectangle(self._box(box), *args, **kwargs)

    def ellipse(self, box, *args, **kwargs):
        return self._d.ellipse(self._box(box), *args, **kwargs)

    def line(self, pts, *args, **kwargs):
        return self._d.line(self._pts(pts), *args, **kwargs)

    def polygon(self, pts, *args, **kwargs):
        return self._d.polygon(self._pts(pts), *args, **kwargs)


_ALPHA_LUTS = {}


def _scale_alpha(img: Image.Image, alpha: float) -> Image.Image:
    q = int(round(max(0.0, min(1.0, alpha)) * 100))
    if q >= 100:
        return img
    if q not in _ALPHA_LUTS:
        _ALPHA_LUTS[q] = [int(i * (q / 100.0)) for i in range(256)]
    a = img.getchannel("A").point(_ALPHA_LUTS[q])
    img.putalpha(a)
    return img


def paint_layer(base_img: Image.Image, draw: ImageDraw.ImageDraw, box, alpha: float, dy: float, fn):
    """Draw fn(d) inside a clipped RGBA region with crisp true alpha & vertical slide dy."""
    if alpha <= 0.01:
        return
    if alpha >= 0.995 and abs(dy) < 0.5:
        fn(draw)
        return
    pad = 22
    x1 = max(0, int(box[0]) - pad)
    y1 = max(0, int(box[1]) - pad - 14)
    x2 = min(W, int(box[2]) + pad)
    y2 = min(H, int(box[3]) + pad + 24)
    if x2 <= x1 or y2 <= y1:
        return
    layer = Image.new("RGBA", (x2 - x1, y2 - y1), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer, "RGBA")
    proxy = _OffsetDraw(ld, x1, y1 - int(round(dy)))
    fn(proxy)
    _scale_alpha(layer, alpha)
    base_img.alpha_composite(layer, dest=(x1, y1))


def tint_box(draw: ImageDraw.ImageDraw, box, color_hex: str, alpha: float = 0.16, radius: int = 18, pad: int = 5):
    """Subtle glowing spotlight halo behind an active card."""
    if alpha <= 0.01:
        return
    rgb = hex_rgb(color_hex)
    rrect(
        draw,
        (box[0] - pad, box[1] - pad, box[2] + pad, box[3] + pad),
        radius=radius + pad,
        fill=(rgb[0], rgb[1], rgb[2], int(255 * alpha)),
    )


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


# ---------- SCENE RENDERERS (Vertically balanced in y: 164..648, audio-synced reveals!) ----------
def render_intro(img, draw, step, p, t, beat):
    OY = 32
    t0 = beat["start"]
    t_end = beat["end"]

    # Left profile card
    left_box = (44, 162 + OY, 500, 562 + OY)
    left_alpha = 1.0 if step > 0 else lerp(0.0, 1.0, rev(t, t0 - 0.1, 0.45))
    left_dy = 0.0 if step > 0 else (1.0 - rev(t, t0 - 0.1, 0.45)) * 18.0
    left_dim = 0.80 if step >= 1 else 1.0
    if step == 0:
        t_gce = seg_t(beat, "Gemini Certified Educator", 0.25)
        t_rows = seg_sub_t(beat, 2, 0.08)
        row_times = [t_rows, seg_sub_t(beat, 2, 0.28), seg_sub_t(beat, 2, 0.50), seg_sub_t(beat, 2, 0.72)]
        pulse_gce = 1.0 if (t_gce <= t <= t_gce + 2.0) else 0.0
    else:
        row_times = [-999] * 4
        pulse_gce = 0.0

    def _draw_left(d):
        card(d, left_box, radius=20, outline="#1A73E8" if step == 0 else "#DCE4F0", width=3 if step == 0 else 2)
        draw_pill(d, (68, 188 + OY), "HỒ SƠ ĐỀ THI CHUẨN", font(13, "bold"), hex_rgb("#E8F0FE"), hex_rgb("#1A73E8"), pad_x=12, pad_y=4)
        d.text((68, 228 + OY), "Gemini Certified", font=font(30, "bold"), fill=hex_rgb("#16202E"))
        gce_col = "#1557B0" if pulse_gce > 0.5 else "#1A73E8"
        d.text((68, 266 + OY), "Educator (en-US)", font=font(30, "bold"), fill=hex_rgb(gce_col))
        rows = [
            ("37 câu hỏi", "29 Single · 5 True/False · 3 Select TWO"),
            ("Miễn phí", "Tính năng Gemini & NotebookLM cơ bản"),
            ("14 ngày hạn", "Làm trọn 1 phiên liên tục (Single sitting)"),
            ("Học song ngữ", "Giải thích VI + phát âm chuẩn EN-US"),
        ]
        ry = 328 + OY
        for i, (k, v) in enumerate(rows):
            rp = 1.0 if step > 0 else rev(t, row_times[i] - 0.15, 0.42)
            if rp > 0.02:
                col_bg = blend_rgb(hex_rgb("#F4F7FC"), hex_rgb("#E8F0FE"), rp)
                slide = int((1.0 - rp) * 10)
                rrect(d, (68, ry + slide, 476, ry + 46 + slide), radius=10, fill=col_bg, outline=hex_rgb("#93C5FD") if (step == 0 and t >= row_times[i] and t < row_times[i] + 1.8) else None, width=2)
                d.text((82, ry + 12 + slide), k, font=font(15, "bold"), fill=hex_rgb("#1557B0"))
                d.text((196, ry + 13 + slide), v, font=font(14, "reg"), fill=hex_rgb("#334155"))
            else:
                rrect(d, (68, ry, 476, ry + 46), radius=10, fill=hex_rgb("#F4F7FC"))
            ry += 54

    paint_layer(img, draw, left_box, left_alpha * left_dim, left_dy, _draw_left)

    # Right: Animated 6-Domain Bar Chart
    right_box = (526, 162 + OY, 1236, 562 + OY)
    if step == 0:
        draw_dashed_rrect(draw, right_box, radius=20, color=(203, 213, 225, 160), fill=(248, 250, 253, 95))
        draw.text((740, 345 + OY), "Cấu trúc 6 Domain · 37 câu hỏi", font=font(18, "semi"), fill=hex_rgb("#94A3B8"))
        return

    t_dom = seg_t(beat, "domains", 0.30) if step == 1 else t0
    t_gem = seg_t(beat, "Gemini", 0.65) if step == 1 else t0
    t_nb = seg_t(beat, "NotebookLM", 0.78) if step == 1 else t0
    card_rv = 1.0 if step >= 2 else rev(t, t0 - 0.1, 0.45)

    def _draw_right(d):
        card(d, right_box, radius=20, outline="#1A73E8" if step == 1 else "#137333", width=3)
        d.text((554, 188 + OY), "Cấu trúc 6 Domain (Tổng 37 câu)", font=font(21, "bold"), fill=hex_rgb("#16202E"))
        d.text((554, 218 + OY), "D3 (chọn công cụ) chiếm tỷ trọng lớn nhất — 8 câu", font=font(14, "reg"), fill=hex_rgb("#64748B"))

        domains = [
            ("D1", "GenAI & Giới hạn", 6, "#1A73E8"),
            ("D2", "PARTS Prompt", 7, "#7C3AED"),
            ("D3", "Công cụ Google AI", 8, "#0891B2"),
            ("D4", "NotebookLM", 6, "#137333"),
            ("D5", "Bảo mật & PII", 5, "#B06000"),
            ("D6", "Đạo đức AI", 5, "#C5221F"),
        ]
        base_y = 432 + OY
        max_h = 152
        bx = 562
        for i, (code, lbl, val, clr) in enumerate(domains):
            if step == 1:
                bp = rev(t, t_dom - 0.2 + i * 0.24, 0.55, overshoot=True)
            else:
                bp = 1.0
            bh = max(4, int((val / 8.5) * max_h * max(0.0, bp)))
            # Highlight D3 & D4 when Gemini / NotebookLM are spoken
            hl = (step == 1 and ((i == 2 and t_gem <= t <= t_gem + 1.6) or (i == 3 and t_nb <= t <= t_nb + 1.8)))
            if hl:
                tint_box(d, (bx - 4, base_y - bh - 4, bx + 84, base_y + 2), clr, alpha=0.20, radius=12, pad=3)
            if bp > 0.02:
                rrect(d, (bx, base_y - bh, bx + 80, base_y), radius=10, fill=hex_rgb(clr))
                if bp > 0.4:
                    d.text((bx + 18, base_y - bh - 26), f"{val} câu", font=font(15, "bold"), fill=hex_rgb(clr))
            d.text((bx + 27, base_y + 8), code, font=font(16, "bold"), fill=hex_rgb("#16202E"))
            draw_wrapped(d, (bx - 12, base_y + 32), lbl, font(12, "reg"), hex_rgb("#64748B"), 104, line_gap=2, align="center")
            bx += 110

        if step >= 2:
            # Threshold line + 2 score badges synced to narration
            t_80 = seg_sub_t(beat, 0, 0.14)
            t_89 = seg_sub_t(beat, 0, 0.52)
            t_single = seg_t(beat, "Single sitting", 0.78)
            lp = rev(t, t_80, 0.55)
            if lp > 0.02:
                # 30/37 ~ 80% line across chart (max_h corresponds to 8.5, 8-bar is ~143px)
                y_line = base_y - int(max_h * 0.75)
                x_end = int(lerp(554, 1212, lp))
                for sx in range(554, x_end, 16):
                    d.line([(sx, y_line), (min(sx + 9, x_end), y_line)], fill=hex_rgb("#F59E0B"), width=2)
            ap1 = rev(t, t_80 + 0.15, 0.45, overshoot=True)
            if ap1 > 0.02:
                dy1 = int(12 * (1 - min(1.0, ap1)))
                rrect(d, (554, 504 + OY + dy1, 874, 546 + OY + dy1), radius=10, fill=hex_rgb("#FEF7E0"), outline=hex_rgb("#F59E0B"), width=2)
                d.text((572, 514 + OY + dy1), "Ngưỡng đạt: 30 / 37 (80%)", font=font(16, "bold"), fill=hex_rgb("#92400E"))
            ap2 = rev(t, t_89, 0.45, overshoot=True)
            if ap2 > 0.02:
                dy2 = int(12 * (1 - min(1.0, ap2)))
                glow = t >= t_single
                if glow:
                    tint_box(d, (894, 504 + OY + dy2, 1212, 546 + OY + dy2), "#137333", alpha=0.18, radius=12, pad=3)
                rrect(d, (894, 504 + OY + dy2, 1212, 546 + OY + dy2), radius=10, fill=hex_rgb("#E6F4EA"), outline=hex_rgb("#137333"), width=3 if glow else 2)
                d.text((912, 514 + OY + dy2), "Mục tiêu an toàn: ≥ 33 / 37 (89%)", font=font(16, "bold"), fill=hex_rgb("#137333"))

    paint_layer(img, draw, right_box, card_rv, (1.0 - card_rv) * 18.0, _draw_right)


def render_d1_foundations(img, draw, step, p, t, beat):
    OY = 32
    t0 = beat["start"]
    c1_box = (44, 162 + OY, 622, 348 + OY)
    c2_box = (44, 368 + OY, 622, 566 + OY)
    c3_box = (648, 162 + OY, 1236, 566 + OY)

    # Card 1: Rule-based vs Generative AI
    def _draw_c1(d):
        hi0 = step == 0
        card(d, c1_box, radius=18, outline="#1A73E8" if hi0 else "#DCE4F0", width=3 if hi0 else 2)
        draw_pill(d, (68, 180 + OY), "SO SÁNH CỐT LÕI", font(12, "bold"), hex_rgb("#E8F0FE"), hex_rgb("#1A73E8"), pad_x=11, pad_y=4)
        t_gen = seg_t(beat, "Generative AI", 0.25) if hi0 else -999
        t_rule = seg_t(beat, "rule-based", 0.45) if hi0 else -999
        rp_rule = 1.0 if not hi0 else rev(t, t_rule - 0.15, 0.45)
        rp_gen = 1.0 if not hi0 else rev(t, t_gen - 0.15, 0.45)
        if rp_rule > 0.02:
            rrect(d, (68, 224 + OY, 314, 330 + OY), radius=12, fill=hex_rgb("#F1F5F9"), outline=hex_rgb("#CBD5E1"), width=2 if (hi0 and t_rule <= t <= t_rule + 2.5) else 1)
            d.text((84, 236 + OY), "Rule-based", font=font(18, "bold"), fill=hex_rgb("#475569"))
            d.text((84, 266 + OY), "IF → THEN cố định", font=font(14, "mono"), fill=hex_rgb("#64748B"))
            d.text((84, 294 + OY), "VD: Bảng tính, sắp xếp số", font=font(13, "reg"), fill=hex_rgb("#64748B"))
        else:
            draw_dashed_rrect(d, (68, 224 + OY, 314, 330 + OY), radius=12)
        if rp_rule > 0.35 and rp_gen > 0.1:
            draw_partial_arrow(d, (320, 277 + OY), (350, 277 + OY), min(1.0, (rp_rule - 0.35) / 0.65) if hi0 else 1.0, hex_rgb("#1A73E8"), width=4, head=11)
        if rp_gen > 0.02:
            dy_g = int((1.0 - min(1.0, rp_gen)) * 10)
            rrect(d, (356, 224 + OY + dy_g, 602, 330 + OY + dy_g), radius=12, fill=hex_rgb("#E8F0FE"), outline=hex_rgb("#1A73E8"), width=3 if (hi0 and t >= t_gen) else 2)
            d.text((372, 236 + OY + dy_g), "Generative AI", font=font(18, "bold"), fill=hex_rgb("#1557B0"))
            d.text((372, 266 + OY + dy_g), "Học mẫu dữ liệu lớn", font=font(14, "semi"), fill=hex_rgb("#16202E"))
            d.text((372, 294 + OY + dy_g), "Tạo chữ, ảnh, giáo án, code", font=font(13, "reg"), fill=hex_rgb("#334155"))
        else:
            draw_dashed_rrect(d, (356, 224 + OY, 602, 330 + OY), radius=12)

    c1_alpha = 1.0 if step == 0 else 0.72
    if step == 0:
        c1_alpha = rev(t, t0 - 0.1, 0.40)
    paint_layer(img, draw, c1_box, c1_alpha, (1.0 - c1_alpha) * 14.0 if step == 0 else 0.0, _draw_c1)

    # Card 2: LLM Token Prediction
    if step == 0:
        draw_dashed_rrect(draw, c2_box, radius=18)
        draw.text((195, 456 + OY), "Cơ chế Token prediction (LLM)", font=font(16, "semi"), fill=hex_rgb("#94A3B8"))
    else:
        hi1 = step == 1
        t_llm = seg_t(beat, "LLM", 0.15) if hi1 else -999
        t_no = seg_sub_t(beat, 2, 0.28) if hi1 else -999
        t_tok = seg_t(beat, "token prediction", 0.62) if hi1 else -999
        c2_a = rev(t, t0 - 0.1, 0.42) if hi1 else 0.72

        def _draw_c2(d):
            card(d, c2_box, radius=18, outline="#4F46E5" if hi1 else "#DCE4F0", width=3 if hi1 else 2)
            draw_pill(d, (68, 386 + OY), "CƠ CHẾ LLM", font(12, "bold"), hex_rgb("#EEF2FF"), hex_rgb("#4F46E5"), pad_x=11, pad_y=4)
            d.text((196, 387 + OY), "Token prediction (dự đoán từ tiếp theo)", font=font(16, "bold"), fill=hex_rgb("#16202E"))
            rrect(d, (68, 426 + OY, 266, 544 + OY), radius=12, fill=hex_rgb("#F8FAFD"), outline=hex_rgb("#CBD5E1"), width=1)
            d.text((84, 442 + OY), "Ngữ cảnh đầu vào:", font=font(13, "semi"), fill=hex_rgb("#64748B"))
            d.text((84, 470 + OY), "“Thầy cô dạy...”", font=font(20, "bold"), fill=hex_rgb("#16202E"))
            if not hi1 or t >= t_no:
                draw_cross(d, 92, 515 + OY, 9, bg="#C5221F")
                d.text((108, 506 + OY), "Không chép nguyên văn", font=font(12, "semi"), fill=hex_rgb("#C5221F"))

            bars = [("học sinh", 62, "#1A73E8"), ("bài giảng", 21, "#0891B2"), ("kiến thức", 11, "#7C3AED"), ("thực hành", 6, "#94A3B8")]
            by = 428 + OY
            for i, (tok, pct, clr) in enumerate(bars):
                bp = rev(t, t_tok - 0.15 + i * 0.22, 0.55) if hi1 else 1.0
                d.text((284, by + 2), tok, font=font(14, "semi"), fill=hex_rgb("#1E293B"))
                rrect(d, (372, by + 4, 558, by + 22), radius=9, fill=hex_rgb("#E2E8F0"))
                if bp > 0.02:
                    fw = max(10, int((pct / 70.0) * 186 * bp))
                    rrect(d, (372, by + 4, 372 + fw, by + 22), radius=9, fill=hex_rgb(clr))
                    d.text((566, by + 2), f"{int(round(pct * bp))}%", font=font(14, "bold"), fill=hex_rgb(clr))
                else:
                    d.text((566, by + 2), "…", font=font(14, "bold"), fill=hex_rgb("#94A3B8"))
                by += 30

        paint_layer(img, draw, c2_box, c2_a, (1.0 - c2_a) * 14.0 if hi1 else 0.0, _draw_c2)

    # Card 3: Multimodal AI
    if step < 2:
        draw_dashed_rrect(draw, c3_box, radius=20)
        draw.text((815, 345 + OY), "Multimodal AI (đa phương thức)", font=font(18, "semi"), fill=hex_rgb("#94A3B8"))
    else:
        t_mm = seg_t(beat, "Multimodal AI", 0.72)
        c3_a = rev(t, t0 - 0.1, 0.42)
        mark_anim()  # gentle core glow pulse

        def _draw_c3(d):
            card(d, c3_box, radius=20, outline="#0891B2", width=3)
            draw_pill(d, (674, 184 + OY), "MULTIMODAL AI", font(13, "bold"), hex_rgb("#ECFEFF"), hex_rgb("#0891B2"), pad_x=12, pad_y=4)
            d.text((674, 224 + OY), "Xử lý đồng thời nhiều dạng dữ liệu", font=font(21, "bold"), fill=hex_rgb("#16202E"))

            inputs = [
                ("Văn bản (Text)", "#1A73E8", seg_sub_t(beat, 0, 0.56)),
                ("Hình ảnh (Image)", "#7C3AED", seg_sub_t(beat, 0, 0.18)),
                ("Tệp PDF / Docs", "#137333", seg_sub_t(beat, 0, 0.36)),
                ("Âm thanh (Audio)", "#0891B2", seg_sub_t(beat, 0, 0.68)),
                ("Video", "#C5221F", seg_sub_t(beat, 0, 0.74)),
                ("Mã lệnh (Code)", "#B06000", seg_sub_t(beat, 0, 0.80)),
            ]
            cx, cy = 1006, 400 + OY
            iy = 270 + OY
            for lbl, clr, trig in inputs:
                ip = rev(t, trig - 0.25, 0.42)
                if ip > 0.02:
                    dx = int((1.0 - ip) * -14)
                    rrect(d, (674 + dx, iy, 856 + dx, iy + 36), radius=10, fill=hex_rgb("#F8FAFD"), outline=hex_rgb(clr), width=2)
                    d.text((688 + dx, iy + 8), lbl, font=font(14, "semi"), fill=hex_rgb("#16202E"))
                    draw_partial_arrow(d, (860, iy + 18), (944, cy), rev(t, trig, 0.45), hex_rgb(clr), width=3, head=9)
                else:
                    draw_dashed_rrect(d, (674, iy, 856, iy + 36), radius=10)
                iy += 47

            r_glow = 60 + int(6 * math.sin(t * 3.5))
            if t >= t_mm:
                r_glow += 5
            d.ellipse((cx - r_glow, cy - r_glow, cx + r_glow, cy + r_glow), fill=hex_rgb("#DBEAFE" if t >= t_mm else "#E8F0FE"))
            d.ellipse((cx - 50, cy - 50, cx + 50, cy + 50), fill=hex_rgb("#1A73E8"))
            d.text((cx - 32, cy - 18), "Gemini", font=font(19, "bold"), fill=hex_rgb("#FFFFFF"))
            d.text((cx - 26, cy + 8), "Core", font=font(15, "reg"), fill=hex_rgb("#DBEAFE"))

            op_all = rev(t, t_mm - 0.15, 0.45)
            draw_partial_arrow(d, (1062, cy), (1094, cy), op_all, hex_rgb("#137333"), width=4, head=10)
            outs = ["Phân tích sơ đồ", "Tạo bài học", "Gợi ý sửa lỗi"]
            oy = 332 + OY
            for i, o in enumerate(outs):
                op = rev(t, t_mm + i * 0.22, 0.42)
                if op > 0.02:
                    dx = int((1.0 - op) * 14)
                    rrect(d, (1098 + dx, oy, 1218 + dx, oy + 40), radius=10, fill=hex_rgb("#E6F4EA"), outline=hex_rgb("#137333"), width=2)
                    d.text((1110 + dx, oy + 10), o, font=font(13, "bold"), fill=hex_rgb("#137333"))
                oy += 52

        paint_layer(img, draw, c3_box, c3_a, (1.0 - c3_a) * 16.0, _draw_c3)


def render_d1_limits(img, draw, step, p, t, beat):
    OY = 36
    t0 = beat["start"]
    h_box = (44, 166 + OY, 622, 402 + OY)
    b_box = (658, 166 + OY, 1236, 402 + OY)
    a_box = (44, 428 + OY, 1236, 568 + OY)

    t_hal = seg_t(beat, "Hallucination", 0.30) if step == 0 else -999
    t_bias = seg_t(beat, "Bias", 0.72) if step == 0 else -999

    if step == 0:
        ha, hact, hdy = focus_blend(t, t_hal - 0.15, t_bias - 0.1, revealed_t=t0, settle=0.78, dur=0.45)
        ba, bact, bdy = focus_blend(t, t_bias - 0.15, beat["end"] + 1, revealed_t=t_bias - 0.25, settle=0.78, dur=0.45)
    else:
        ha, hact, hdy = 0.76, 0.0, 0.0
        ba, bact, bdy = 0.76, 0.0, 0.0

    # Hallucination card
    def _draw_hal(d):
        if hact > 0.2:
            tint_box(d, h_box, "#C5221F", alpha=0.14 * hact, radius=20, pad=5)
        card(d, h_box, radius=20, outline="#C5221F", width=4 if hact > 0.3 else 2)
        draw_cross(d, 88, 212 + OY, 22, bg="#C5221F")
        d.text((124, 189 + OY), "Hallucination (Ảo giác AI)", font=font(24, "bold"), fill=hex_rgb("#991B1B"))
        d.text((124, 220 + OY), "Thông tin sai nhưng giọng văn rất tự tin!", font=font(15, "reg"), fill=hex_rgb("#5A6678"))
        ex_p = 1.0 if step > 0 else rev(t, t_hal + 0.1, 0.45)
        if ex_p > 0.02:
            dy = int((1.0 - ex_p) * 10)
            rrect(d, (68, 258 + OY + dy, 598, 378 + OY + dy), radius=14, fill=hex_rgb("#FCE8E6"), outline=hex_rgb("#FCA5A5"), width=1)
            d.text((88, 274 + OY + dy), "Ví dụ thực tế trong đề thi:", font=font(14, "bold"), fill=hex_rgb("#991B1B"))
            d.text((88, 304 + OY + dy), "“Theo Hiệp ước năm 1968 do tác giả X ký...”", font=font(17, "semi"), fill=hex_rgb("#7F1D1D"))
            d.text((88, 338 + OY + dy), "→ Không hề tồn tại! Luôn kiểm chứng nguồn uy tín.", font=font(15, "bold"), fill=hex_rgb("#C5221F"))

    paint_layer(img, draw, h_box, ha, hdy, _draw_hal)

    # Bias card
    if ba <= 0.01:
        draw_dashed_rrect(draw, b_box, radius=20)
        draw.text((835, 272 + OY), "Bias (Thiên kiến dữ liệu)", font=font(18, "semi"), fill=hex_rgb("#94A3B8"))
    else:
        def _draw_bias(d):
            if bact > 0.2:
                tint_box(d, b_box, "#B06000", alpha=0.14 * bact, radius=20, pad=5)
            card(d, b_box, radius=20, outline="#B06000", width=4 if bact > 0.3 else 2)
            draw_pill(d, (684, 190 + OY), "BIAS", font(14, "bold"), hex_rgb("#FEF7E0"), hex_rgb("#B06000"), pad_x=14, pad_y=6, outline=hex_rgb("#F59E0B"), width=2)
            d.text((770, 189 + OY), "Bias (Thiên kiến dữ liệu)", font=font(24, "bold"), fill=hex_rgb("#92400E"))
            d.text((770, 220 + OY), "Dữ liệu huấn luyện mất cân bằng vùng miền, giới tính", font=font(14, "reg"), fill=hex_rgb("#5A6678"))
            skew = [("Nhóm A (chiếm đa số)", 82, "#D97706"), ("Nhóm B", 12, "#F59E0B"), ("Nhóm C", 6, "#FCD34D")]
            sy = 270 + OY
            for i, (lbl, pct, clr) in enumerate(skew):
                bp = rev(t, t_bias + i * 0.20, 0.55) if step == 0 else 1.0
                d.text((684, sy + 2), lbl, font=font(14, "semi"), fill=hex_rgb("#1E293B"))
                rrect(d, (878, sy + 4, 1144, sy + 24), radius=9, fill=hex_rgb("#FEF3C7"))
                if bp > 0.02:
                    rrect(d, (878, sy + 4, 878 + max(10, int(266 * pct / 100 * bp)), sy + 24), radius=9, fill=hex_rgb(clr))
                d.text((1156, sy + 2), f"{int(round(pct * bp))}%", font=font(15, "bold"), fill=hex_rgb("#92400E"))
                sy += 38

        paint_layer(img, draw, b_box, ba, bdy, _draw_bias)

    # Bottom Augment, not replace banner
    if step == 0:
        draw_dashed_rrect(draw, a_box, radius=20)
        draw.text((488, 486 + OY), "Triết lý cốt lõi: Augment, not replace", font=font(18, "semi"), fill=hex_rgb("#94A3B8"))
    else:
        t_aug = seg_t(beat, "Augment, not replace", 0.25)
        t_ai = seg_sub_t(beat, 2, 0.16)
        t_gv = seg_sub_t(beat, 2, 0.48)
        ap = rev(t, t0 - 0.05, 0.45)

        def _draw_aug(d):
            if t >= t_aug:
                tint_box(d, a_box, "#137333", alpha=0.14, radius=20, pad=5)
            card(d, a_box, radius=20, outline="#137333", width=4 if t >= t_aug else 2, fill="#F0FDF4")
            d.text((76, 446 + OY), "TRIẾT LÝ CỐT LÕI:", font=font(14, "bold"), fill=hex_rgb("#137333"))
            d.text((224, 440 + OY), "“Augment, not replace”", font=font(28, "bold"), fill=hex_rgb("#137333"))
            d.text((572, 448 + OY), "— AI hỗ trợ & khuếch đại, KHÔNG thay thế giáo viên", font=font(17, "semi"), fill=hex_rgb("#166534"))
            p_ai = rev(t, t_ai - 0.2, 0.42)
            if p_ai > 0.02:
                dy1 = int((1 - p_ai) * 10)
                rrect(d, (76, 492 + OY + dy1, 622, 546 + OY + dy1), radius=12, fill=hex_rgb("#E8F0FE"), outline=hex_rgb("#93C5FD"), width=2)
                d.text((96, 507 + OY + dy1), "AI làm tốt: Soạn nháp nhanh · Phân hóa · Gợi ý ý tưởng · Tóm tắt", font=font(15, "bold"), fill=hex_rgb("#1557B0"))
            p_gv = rev(t, t_gv - 0.2, 0.42)
            if p_gv > 0.02:
                dy2 = int((1 - p_gv) * 10)
                rrect(d, (658, 492 + OY + dy2, 1204, 546 + OY + dy2), radius=12, fill=hex_rgb("#E6F4EA"), outline=hex_rgb("#86EFAC"), width=2)
                d.text((678, 507 + OY + dy2), "Giáo viên quyết định: Sư phạm · Đồng cảm · Đạo đức · Kiểm duyệt", font=font(15, "bold"), fill=hex_rgb("#137333"))

        paint_layer(img, draw, a_box, ap, (1 - ap) * 16.0, _draw_aug)


def render_d2_parts(img, draw, step, p, t, beat):
    """SHOWCASE: Ghost -> P -> A -> R -> T -> S -> Highlight R vs S -> All 5 shine!"""
    OY = 24
    t0 = beat["start"]
    t_end = beat["end"]

    # Top bad-prompt banner
    ban_box = (44, 162 + OY, 1236, 228 + OY)
    ban_p = 1.0 if step > 0 else rev(t, t0 - 0.05, 0.42)

    def _draw_ban(d):
        card(d, ban_box, radius=14, fill="#FCE8E6" if step == 0 else "#FFF5F5", outline="#C5221F" if step == 0 else "#FCA5A5", width=3 if step == 0 else 1)
        draw_cross(d, 84, 195 + OY, 17, bg="#C5221F")
        d.text((114, 178 + OY), "Prompt mờ nhạt (nên tránh):", font=font(15, "bold"), fill=hex_rgb("#991B1B"))
        d.text((346, 177 + OY), "“Write a lesson plan on climate change.”  /  “Make a rubric.”", font=font(18, "mono"), fill=hex_rgb("#7F1D1D"))
        if step > 0 or t >= seg_sub_t(beat, 0, 0.62):
            d.text((998, 181 + OY), "→ Chung chung, khó dùng!", font=font(14, "bold"), fill=hex_rgb("#C5221F"))

    paint_layer(img, draw, ban_box, ban_p * (1.0 if step == 0 else 0.78), (1 - ban_p) * -10.0 if step == 0 else 0.0, _draw_ban)

    parts = [
        ("P", "Persona", "Vai trò", "#1A73E8", "#E8F0FE", "I am a Grade 9 biology teacher"),
        ("A", "Aim", "Mục tiêu", "#7C3AED", "#F3E8FF", "Create a 5-question formative quiz"),
        ("R", "Recipients", "Đối tượng", "#0891B2", "#ECFEFF", "Mixed-ability & visual learners"),
        ("T", "Theme", "Giọng văn", "#B06000", "#FEF7E0", "Encouraging tone, < 200 words"),
        ("S", "Structure", "Định dạng", "#137333", "#E6F4EA", "Markdown table + answer key"),
    ]
    cw = 224
    gap = 18

    # Compute exact timing per letter across step 0 / 1 / 2
    if step == 1:
        t_P = seg_t(beat, "Persona", 0.22)
        t_A = seg_t(beat, "Aim", 0.44)
        t_R = seg_t(beat, "Recipients", 0.66)
        states = [
            focus_blend(t, t_P - 0.12, t_A - 0.12, revealed_t=t_P - 0.18, settle=0.72, dur=0.42),
            focus_blend(t, t_A - 0.12, t_R - 0.12, revealed_t=t_A - 0.18, settle=0.72, dur=0.42),
            focus_blend(t, t_R - 0.12, t_end + 1.0, revealed_t=t_R - 0.18, settle=0.72, dur=0.42),
            (0.0, 0.0, 18.0),
            (0.0, 0.0, 18.0),
        ]
    elif step == 2:
        t_T = seg_t(beat, "Theme", 0.05)
        t_S = seg_t(beat, "Structure", 0.34, occurrence=0)
        t_cmp_R = seg_t(beat, "Recipients", 0.74)
        t_cmp_S = seg_t(beat, "Structure", 0.84, occurrence=1)
        t_all = t_end - 1.7
        all_w = ramp(t, t_all, 0.45)

        def _boost(base_state, trig_start, trig_end):
            a, act, dy = base_state
            bw = max(0.0, min(1.0, ramp(t, trig_start, 0.32) - ramp(t, trig_end, 0.35)))
            a = max(a, lerp(0.68, 1.0, max(bw, all_w)))
            act = max(act, bw, all_w * 0.4)
            dy = lerp(dy, -7.0 if bw > 0.2 else 0.0, max(bw, all_w))
            return a, act, dy

        states = [
            _boost((0.68, 0.0, 0.0), 99999, 99999),
            _boost((0.68, 0.0, 0.0), 99999, 99999),
            _boost((0.68, 0.0, 0.0), t_cmp_R - 0.12, t_all - 0.05),
            _boost(focus_blend(t, t_T - 0.12, t_S - 0.12, revealed_t=t_T - 0.18, settle=0.68, dur=0.42), 99999, 99999),
            _boost(focus_blend(t, t_S - 0.12, t_cmp_R - 0.12, revealed_t=t_S - 0.18, settle=0.68, dur=0.42), t_cmp_S - 0.12, t_all - 0.05),
        ]
    else:
        states = [(0.0, 0.0, 0.0)] * 5

    sx = 44
    for i, (ltr, en_name, vi_name, clr, soft, example) in enumerate(parts):
        base_box = (sx, 258 + OY, sx + cw, 550 + OY)
        alpha, act, dy = states[i]
        if alpha <= 0.01:
            # Clean dashed ghost slot showing exact letter silhouette softly
            draw_dashed_rrect(draw, base_box, radius=18, color=(203, 213, 225, 165), fill=(248, 250, 253, 85))
            draw.ellipse((sx + cw // 2 - 30, 284 + OY, sx + cw // 2 + 30, 344 + OY), fill=hex_rgb("#E2E8F0"))
            draw.text((sx + cw // 2 - 12, 294 + OY), ltr, font=font(32, "bold"), fill=hex_rgb("#CBD5E1"))
        else:
            def _draw_part(d, _sx=sx, _ltr=ltr, _en=en_name, _vi=vi_name, _clr=clr, _soft=soft, _ex=example, _act=act):
                box = (_sx, 258 + OY, _sx + cw, 550 + OY)
                if _act > 0.15:
                    tint_box(d, box, _clr, alpha=0.18 * _act, radius=20, pad=6)
                card(d, box, radius=18, fill="#FFFFFF", outline=_clr if _act > 0.2 else "#CBD5E1", width=4 if _act > 0.2 else 2)
                d.ellipse((_sx + cw // 2 - 34, 280 + OY, _sx + cw // 2 + 34, 348 + OY), fill=hex_rgb(_clr))
                d.text((_sx + cw // 2 - 14, 290 + OY), _ltr, font=font(38, "bold"), fill=hex_rgb("#FFFFFF"))
                d.text((_sx + 18, 362 + OY), _en, font=font(22, "bold"), fill=hex_rgb(_clr))
                d.text((_sx + 18, 394 + OY), _vi, font=font(16, "semi"), fill=hex_rgb("#334155"))
                rrect(d, (_sx + 14, 430 + OY, _sx + cw - 14, 526 + OY), radius=12, fill=hex_rgb(_soft))
                draw_wrapped(d, (_sx + 24, 442 + OY), f"“{_ex}”", font(14, "semi"), hex_rgb("#1E293B"), cw - 48, line_gap=4)

            paint_layer(img, draw, base_box, alpha, dy, _draw_part)
        sx += cw + gap

    if step >= 2:
        t_tip = seg_t(beat, "Recipients", 0.72)
        tp = rev(t, t_tip - 0.15, 0.45)
        if tp > 0.02:
            tip = "Mẹo thi: Đề hay hỏi tách riêng câu nào là Recipients (đối tượng) vs Theme (giọng văn/ràng buộc) vs Structure (bảng/rubric)!"
            tip_box = (44, 574 + OY, 1236, 616 + OY)
            paint_layer(img, draw, tip_box, tp, (1 - tp) * 14.0, lambda d: draw_pill(d, (44, 574 + OY), tip, font(14, "bold"), hex_rgb("#FEF7E0"), hex_rgb("#92400E"), pad_x=18, pad_y=7, outline=hex_rgb("#F59E0B"), width=2))


def render_d2_iteration(img, draw, step, p, t, beat):
    OY = 36
    t0 = beat["start"]
    top_box = (44, 158 + OY, 1236, 354 + OY)
    hi0 = step == 0
    if hi0:
        t_it = seg_t(beat, "Iterative prompting", 0.22)
        ts = [seg_sub_t(beat, 2, 0.28), seg_sub_t(beat, 2, 0.50), seg_sub_t(beat, 2, 0.74)]
        top_a = rev(t, t0 - 0.05, 0.42)
    else:
        ts = [-999, -999, -999]
        top_a = 0.72

    def _draw_top(d):
        card(d, top_box, radius=18, outline="#7C3AED" if hi0 else "#DCE4F0", width=3 if hi0 else 2)
        draw_pill(d, (68, 178 + OY), "ITERATIVE PROMPTING", font(12, "bold"), hex_rgb("#F3E8FF"), hex_rgb("#7C3AED"), pad_x=12, pad_y=4)
        d.text((246, 178 + OY), "Hỏi lặp nhiều lượt trong CÙNG 1 luồng hội thoại để giữ ngữ cảnh", font=font(17, "bold"), fill=hex_rgb("#16202E"))

        steps = [
            ("Lượt 1 · Draft", "Tạo bài kiểm tra nhanh 5 câu về quang hợp.", "#1A73E8", "#E8F0FE"),
            ("Lượt 2 · Simplify", "Rút gọn từ vựng lớp 6 + thêm 1 ví dụ ẩn dụ đời sống.", "#7C3AED", "#F3E8FF"),
            ("Lượt 3 · Format", "Chuyển thành bảng Markdown kèm đáp án & lỗi sai hay gặp.", "#137333", "#E6F4EA"),
        ]
        sx = 68
        for i, (hdr, txt, clr, soft) in enumerate(steps):
            sp = 1.0 if not hi0 else rev(t, ts[i] - 0.15, 0.45, overshoot=True)
            if sp > 0.02:
                dy = int((1 - min(1.0, sp)) * 12)
                active_i = hi0 and (t >= ts[i] - 0.1 and (i == 2 or t < ts[i + 1] - 0.1))
                rrect(d, (sx, 224 + OY + dy, sx + 346, 332 + OY + dy), radius=14, fill=hex_rgb(soft), outline=hex_rgb(clr), width=3 if active_i else 2)
                d.text((sx + 16, 236 + OY + dy), hdr, font=font(17, "bold"), fill=hex_rgb(clr))
                draw_wrapped(d, (sx + 16, 266 + OY + dy), txt, font(15, "reg"), hex_rgb("#1E293B"), 314, line_gap=4)
            else:
                draw_dashed_rrect(d, (sx, 224 + OY, sx + 346, 332 + OY), radius=14)
            if i < 2:
                ap = 1.0 if not hi0 else rev(t, ts[i + 1] - 0.35, 0.35)
                draw_partial_arrow(d, (sx + 352, 278 + OY), (sx + 392, 278 + OY), ap, hex_rgb("#7C3AED"), width=4, head=11)
            sx += 398

    paint_layer(img, draw, top_box, top_a, (1 - top_a) * 14.0 if hi0 else 0.0, _draw_top)

    bad_box = (44, 378 + OY, 622, 566 + OY)
    good_box = (658, 378 + OY, 1236, 566 + OY)
    if step == 0:
        draw_dashed_rrect(draw, bad_box, radius=18)
        draw_dashed_rrect(draw, good_box, radius=18)
        draw.text((845, 462 + OY), "Socratic tutor (gợi mở tư duy)", font=font(17, "semi"), fill=hex_rgb("#94A3B8"))
    else:
        t_soc = seg_t(beat, "Socratic tutor", 0.20)
        t_bad = seg_sub_t(beat, 2, 0.05)
        gp = rev(t, t_soc - 0.15, 0.45, overshoot=True)
        bp = rev(t, t_bad - 0.15, 0.45)

        if bp > 0.02:
            def _draw_bad(d):
                card(d, bad_box, radius=18, outline="#C5221F", width=2)
                draw_cross(d, 84, 416 + OY, 18, bg="#C5221F")
                d.text((114, 401 + OY), "Cách dùng SAI (Làm hộ bài)", font=font(20, "bold"), fill=hex_rgb("#991B1B"))
                rrect(d, (68, 450 + OY, 598, 544 + OY), radius=12, fill=hex_rgb("#FCE8E6"))
                draw_wrapped(d, (84, 464 + OY), "“Viết giúp em bài luận 5 đoạn hoàn chỉnh về Cách mạng Công nghiệp để em chép nộp.”", font(16, "semi"), hex_rgb("#7F1D1D"), 498, line_gap=5)
            paint_layer(img, draw, bad_box, bp * 0.90, (1 - bp) * 14.0, _draw_bad)
        else:
            draw_dashed_rrect(draw, bad_box, radius=18)

        if gp > 0.02:
            def _draw_good(d):
                tint_box(d, good_box, "#137333", alpha=0.16, radius=20, pad=5)
                card(d, good_box, radius=18, outline="#137333", width=4, fill="#F0FDF4")
                draw_check(d, 698, 416 + OY, 18, bg="#137333")
                d.text((728, 401 + OY), "Socratic tutor (Gợi mở tư duy)", font=font(20, "bold"), fill=hex_rgb("#137333"))
                rrect(d, (682, 450 + OY, 1212, 544 + OY), radius=12, fill=hex_rgb("#E6F4EA"))
                draw_wrapped(d, (698, 464 + OY), "“Đặt MỘT câu hỏi gợi mở mỗi lượt, chờ học sinh trả lời, nhận xét ngắn và gợi ý thay vì đưa đáp án ngay!”", font(16, "semi"), hex_rgb("#14532D"), 498, line_gap=5)
            paint_layer(img, draw, good_box, min(1.0, gp), (1 - min(1.0, gp)) * 16.0 - 4.0, _draw_good)
        else:
            draw_dashed_rrect(draw, good_box, radius=18)


def render_d3_tools(img, draw, step, p, t, beat):
    OY = 34
    t0 = beat["start"]
    tools = [
        ("Gemini App", "Đa năng hằng ngày", "#1A73E8", "#E8F0FE", ["Brainstorm mở đầu bài học", "Nháp rubric, quiz kiểm tra nhanh", "Dịch thông báo phụ huynh (bỏ PII)"], "brainstorm · rubric · translate"),
        ("Gems", "Trợ lý tái sử dụng", "#7C3AED", "#F3E8FF", ["Lưu sẵn quy tắc cố định cả học kỳ", "Không cần dán lại hướng dẫn mỗi ngày", "VD: Gia sư Vật lý / An toàn lab"], "reusable · custom instructions"),
        ("Gemini Canvas", "Sửa song song", "#0891B2", "#ECFEFF", ["Màn hình chia đôi (split-screen)", "Chỉnh sửa trực tiếp từng đoạn văn", "Hoặc cùng viết, sửa mã lệnh (code)"], "side-by-side · co-edit draft"),
        ("Deep Research", "Nghiên cứu đa bước", "#137333", "#E6F4EA", ["Tự tìm kiếm web nhiều vòng", "Tổng hợp báo cáo có cấu trúc", "Kèm nguồn liên kết để kiểm chứng"], "multi-step web · briefing"),
    ]
    positions = [(44, 166 + OY), (656, 166 + OY), (44, 376 + OY), (656, 376 + OY)]
    cw, ch_h = 580, 190
    t_en = seg_t(beat, tools[step][0], 0.85)
    t_bullets = [seg_sub_t(beat, 0, f) for f in (0.36, 0.54, 0.72)]
    all_done_w = ramp(t, beat["end"] - 1.2, 0.45) if step == 3 else 0.0

    for i, ((name, tag, clr, soft, bullets, kw), (x, y)) in enumerate(zip(tools, positions)):
        box = (x, y, x + cw, y + ch_h)
        if i > step:
            draw_dashed_rrect(draw, box, radius=18)
            draw.text((x + 28, y + 76), name, font=font(22, "bold"), fill=hex_rgb("#CBD5E1"))
            continue

        is_cur = i == step
        ap = rev(t, t0 - 0.05, 0.44) if is_cur else 1.0
        alpha = ap if is_cur else lerp(0.76, 1.0, all_done_w)
        lift = (-6.0 if (is_cur and t >= t0 + 0.1) else 0.0) + ((1 - ap) * 16.0 if is_cur else 0.0)
        en_glow = is_cur and t >= t_en - 0.08

        def _draw_tool(d, _x=x, _y=y, _name=name, _tag=tag, _clr=clr, _soft=soft, _bullets=bullets, _kw=kw, _cur=is_cur, _eg=en_glow):
            b = (_x, _y, _x + cw, _y + ch_h)
            if _cur:
                tint_box(d, b, _clr, alpha=0.22 if _eg else 0.12, radius=20, pad=5)
            card(d, b, radius=18, fill="#FFFFFF", outline=_clr if (_cur or all_done_w > 0.3) else "#CBD5E1", width=4 if _cur else 2)
            draw_pill(d, (_x + 22, _y + 18), _tag, font(12, "bold"), hex_rgb(_soft), hex_rgb(_clr), pad_x=12, pad_y=4)
            f_kw = font(12, "mono")
            kbb = d.textbbox((0, 0), _kw, font=f_kw)
            kw_w = (kbb[2] - kbb[0]) + 22
            draw_pill(d, (_x + cw - 20 - kw_w, _y + 18), _kw, f_kw, hex_rgb(_clr if _eg else (_soft if _cur else "#F1F5F9")), hex_rgb("#FFFFFF" if _eg else _clr), pad_x=11, pad_y=4)
            d.text((_x + 22, _y + 50), _name, font=font(25, "bold"), fill=hex_rgb(_clr if _cur else "#16202E"))
            by = _y + 92
            for j, ln in enumerate(_bullets):
                bp = rev(t, t_bullets[j] - 0.25, 0.38) if _cur else 1.0
                if bp > 0.02:
                    dx = int((1 - bp) * -10)
                    d.ellipse((_x + 24 + dx, by + 7, _x + 31 + dx, by + 14), fill=hex_rgb(_clr))
                    d.text((_x + 42 + dx, by), ln, font=font(15, "reg"), fill=hex_rgb("#334155"))
                by += 26

        paint_layer(img, draw, box, alpha, lift, _draw_tool)


def render_d3_diff(img, draw, step, p, t, beat):
    """
    SHOWCASE #2: Preserves our FIXED orthogonal top-bus routing & 218px Level 1 card,
    now animating each arrow + staircase level strictly on its spoken keyword!
    """
    t0 = beat["start"]
    t_end = beat["end"]
    t_diff = seg_t(beat, "Differentiation", 0.16)
    t_l1 = seg_t(beat, "scaffolded", 0.44)
    t_l2 = seg_t(beat, "on-level", 0.56)
    t_l3 = seg_t(beat, "extension", 0.68)
    t_esl = seg_t(beat, "ESL", 0.85)
    t_all = t_end - 1.3

    dp = rev(t, t_diff - 0.25, 0.42)
    if dp > 0.02:
        paint_layer(img, draw, (44, 152, 420, 198), dp, (1 - dp) * -8, lambda d: draw_pill(
            d, (44, 158), "DIFFERENTIATION · PHÂN HÓA 3 MỨC",
            font(14, "bold"), hex_rgb("#ECFEFF"), hex_rgb("#0891B2"),
            pad_x=16, pad_y=6, outline=hex_rgb("#0891B2"), width=2
        ))

    # Source card slides in at t0
    src_box = (44, 274, 310, 548)
    sp = rev(t, t0 - 0.05, 0.45)

    def _draw_src(d):
        card(d, src_box, radius=20, fill="#E8F0FE", outline="#1A73E8", width=3)
        draw_pill(d, (68, 302), "1 BÀI ĐỌC GỐC", font(13, "bold"), hex_rgb("#1A73E8"), hex_rgb("#FFFFFF"), pad_x=12, pad_y=5)
        d.text((68, 352), "Quá trình", font=font(25, "bold"), fill=hex_rgb("#16202E"))
        d.text((68, 386), "quang hợp", font=font(25, "bold"), fill=hex_rgb("#16202E"))
        draw_wrapped(d, (68, 434), "Cùng 1 chủ đề, nhưng học sinh trong lớp có trình độ đọc & ngôn ngữ khác nhau.", font(15, "reg"), hex_rgb("#334155"), 216, line_gap=5)

    paint_layer(img, draw, src_box, sp, (1 - sp) * 16.0, _draw_src)

    levels = [
        {
            "x": 392, "y": 418, "w": 264, "h": 218,
            "badge": "BẬC 1 · CƠ BẢN",
            "title": "Mức 1: Scaffolded",
            "lines": ["• Hỗ trợ + Bảng từ vựng", "• Câu ngắn, dễ hiểu", "• Cho học sinh ESL"],
            "clr": "#0891B2", "soft": "#ECFEFF",
            "note": "Từ khoá hình minh hoạ",
            "kind": "plus",
            "trig": t_l1,
            "end_act": t_l2,
            "pts": [(312, 480), (352, 480), (352, 526), (388, 526)],
            "jy": 480,
        },
        {
            "x": 682, "y": 324, "w": 264, "h": 312,
            "badge": "BẬC 2 · CHUẨN LỚP",
            "title": "Mức 2: On-level",
            "lines": ["• Đúng chuẩn chương trình", "• Đủ thuật ngữ cốt lõi", "• Câu hỏi hiểu bài", "• Tóm tắt ý chính"],
            "clr": "#1A73E8", "soft": "#E8F0FE",
            "note": "Áp dụng cho đa số lớp",
            "kind": "check",
            "trig": t_l2,
            "end_act": t_l3,
            "pts": [(312, 370), (356, 370), (356, 282), (814, 282), (814, 320)],
            "jy": 370,
        },
        {
            "x": 972, "y": 236, "w": 264, "h": 400,
            "badge": "BẬC 3 · MỞ RỘNG",
            "title": "Mức 3: Extension",
            "lines": ["• Thử thách mở rộng", "• Câu hỏi phân tích sâu", "• Liên hệ thực tiễn", "• Lập luận phản biện"],
            "clr": "#137333", "soft": "#E6F4EA",
            "note": "Khuyến khích sáng tạo",
            "kind": "dot",
            "trig": t_l3,
            "end_act": t_esl,
            "pts": [(312, 316), (344, 316), (344, 194), (1104, 194), (1104, 232)],
            "jy": 316,
        },
    ]

    all_w = ramp(t, t_all, 0.40)

    # Orthogonal non-crossing routing arrows draw progressively right before each card pops!
    for lv in levels:
        ap_arr = rev(t, lv["trig"] - 0.50, 0.48)
        if ap_arr > 0.02:
            draw.ellipse((305, lv["jy"] - 5, 315, lv["jy"] + 5), fill=hex_rgb(lv["clr"]))
            draw_partial_polyline_arrow(draw, lv["pts"], ap_arr, hex_rgb(lv["clr"]), width=3, head=10)

    # Draw cards cleanly ON TOP
    for idx, lv in enumerate(levels):
        x, y, w, h = lv["x"], lv["y"], lv["w"], lv["h"]
        box = (x, y, x + w, y + h)
        alpha, act, dy = focus_blend(t, lv["trig"] - 0.15, lv["end_act"] - 0.10, revealed_t=lv["trig"] - 0.22, settle=0.76, dur=0.44)
        # Re-highlight Level 1 cleanly when ESL is spoken!
        if idx == 0:
            esl_w = max(0.0, min(1.0, ramp(t, t_esl - 0.15, 0.30) - ramp(t, t_all, 0.30)))
            alpha = max(alpha, lerp(0.76, 1.0, max(esl_w, all_w))) if t >= lv["trig"] - 0.22 else alpha
            act = max(act, esl_w)
            dy = lerp(dy, -6.0, esl_w) if esl_w > 0.1 else dy
        else:
            alpha = max(alpha, all_w) if t >= lv["trig"] - 0.22 else alpha

        if alpha <= 0.01:
            draw_dashed_rrect(draw, box, radius=18)
            draw.text((x + 24, y + 54), lv["title"], font=font(18, "bold"), fill=hex_rgb("#CBD5E1"))
        else:
            def _draw_lv(d, _lv=lv, _idx=idx, _act=act):
                lx, ly, lw, lh = _lv["x"], _lv["y"], _lv["w"], _lv["h"]
                clr, soft = _lv["clr"], _lv["soft"]
                if _act > 0.2:
                    tint_box(d, (lx, ly, lx + lw, ly + lh), clr, alpha=0.18 * _act, radius=20, pad=5)
                card(d, (lx, ly, lx + lw, ly + lh), radius=18, fill=soft, outline=clr, width=4 if _act > 0.2 else 2)
                draw_pill(d, (lx + 18, ly + 18), _lv["badge"], font(12, "bold"), hex_rgb(clr), hex_rgb("#FFFFFF"), pad_x=11, pad_y=4)
                d.text((lx + 18, ly + 54), _lv["title"], font=font(20, "bold"), fill=hex_rgb(clr))
                dy_ln = ly + 92
                for j, ln in enumerate(_lv["lines"]):
                    if _idx == 0 and j == 2 and t_esl - 0.1 <= t <= t_all:
                        rrect(d, (lx + 12, dy_ln - 3, lx + lw - 12, dy_ln + 23), radius=6, fill=hex_rgb("#CFFAFE"))
                    d.text((lx + 18, dy_ln), ln, font=font(15, "bold" if (_idx == 0 and j == 2 and t >= t_esl - 0.1) else "reg"), fill=hex_rgb("#0E7490" if (_idx == 0 and j == 2 and t >= t_esl - 0.1) else "#1E293B"))
                    dy_ln += 27
                chip_y = ly + lh - 46
                rrect(d, (lx + 16, chip_y, lx + lw - 16, chip_y + 32), radius=8, fill=hex_rgb("#FFFFFF"), outline=hex_rgb(clr), width=1)
                icx, icy = lx + 34, chip_y + 16
                if _lv["kind"] == "check":
                    draw_check(d, icx, icy, 8, bg=clr)
                elif _lv["kind"] == "plus":
                    d.ellipse((icx - 8, icy - 8, icx + 8, icy + 8), fill=hex_rgb(clr))
                    d.line([(icx - 4, icy), (icx + 4, icy)], fill=hex_rgb("#FFFFFF"), width=2)
                    d.line([(icx, icy - 4), (icx, icy + 4)], fill=hex_rgb("#FFFFFF"), width=2)
                else:
                    d.ellipse((icx - 8, icy - 8, icx + 8, icy + 8), fill=hex_rgb(clr))
                    d.polygon([(icx, icy - 5), (icx + 4, icy), (icx, icy + 5), (icx - 4, icy)], fill=hex_rgb("#FFFFFF"))
                d.text((lx + 50, chip_y + 7), _lv["note"], font=font(13, "bold"), fill=hex_rgb(clr))

            paint_layer(img, draw, box, alpha, dy, _draw_lv)


def render_d4_notebooklm(img, draw, step, p, t, beat):
    OY = 34
    t0 = beat["start"]
    left_box = (44, 168 + OY, 536, 558 + OY)
    right_box = (576, 168 + OY, 1236, 558 + OY)

    if step == 0:
        t_nb = seg_t(beat, "NotebookLM", 0.28)
        t_web = seg_sub_t(beat, 2, 0.05)
        t_sg = seg_t(beat, "source-grounded", 0.56)
        la, lact, ldy = focus_blend(t, t_web - 0.1, t_sg - 0.1, revealed_t=t_web - 0.18, settle=0.76, dur=0.45)
        ra = rev(t, t_nb - 0.25, 0.45)
        ract = 1.0 if t >= t_sg - 0.15 else 0.6
        rdy = (1 - ra) * 16.0
    else:
        la, lact, ldy = 0.62, 0.0, 0.0
        ra, ract, rdy = 1.0, 1.0, 0.0
        t_sg = -999

    # Left: regular chatbot
    if la <= 0.01:
        draw_dashed_rrect(draw, left_box, radius=20)
        draw.text((160, 350 + OY), "Chatbot thông thường (web mở)", font=font(17, "semi"), fill=hex_rgb("#94A3B8"))
    else:
        def _draw_left(d):
            card(d, left_box, radius=20, fill="#FFFFFF", outline="#CBD5E1", width=2)
            draw_pill(d, (68, 192 + OY), "CHATBOT THÔNG THƯỜNG", font(13, "bold"), hex_rgb("#F1F5F9"), hex_rgb("#64748B"), pad_x=12, pad_y=5)
            d.text((68, 232 + OY), "Tìm trong dữ liệu rộng", font=font(22, "bold"), fill=hex_rgb("#475569"))
            for i, (nx, ny, lbl) in enumerate([(110, 314, "Web"), (230, 294, "Blog"), (380, 320, "Diễn đàn"), (160, 410, "Tin đồn?"), (340, 418, "Kiến thức cũ")]):
                cp = 1.0 if step > 0 else rev(t, seg_sub_t(beat, 2, 0.06) + i * 0.10, 0.35)
                if cp > 0.02:
                    rrect(d, (nx, ny + OY, nx + 124, ny + 40 + OY), radius=20, fill=hex_rgb("#F1F5F9"), outline=hex_rgb("#CBD5E1"), width=1)
                    d.text((nx + 16, ny + 10 + OY), lbl, font=font(14, "reg"), fill=hex_rgb("#64748B"))
            rrect(d, (68, 480 + OY, 512, 532 + OY), radius=12, fill=hex_rgb("#FCE8E6"), outline=hex_rgb("#FCA5A5"), width=1)
            draw_cross(d, 92, 506 + OY, 10, bg="#C5221F")
            d.text((112, 495 + OY), "Dễ lẫn nguồn ngoài · Nguy cơ Hallucination cao", font=font(15, "bold"), fill=hex_rgb("#991B1B"))
        paint_layer(img, draw, left_box, la, ldy, _draw_left)

    # Right: NotebookLM source-grounded
    if ra <= 0.01:
        draw_dashed_rrect(draw, right_box, radius=20)
        draw.text((800, 350 + OY), "NotebookLM · Source-grounded", font=font(18, "semi"), fill=hex_rgb("#94A3B8"))
    else:
        hi_cite = step == 1
        t_cite = seg_t(beat, "inline citations", 0.16) if hi_cite else -999
        t_tip = seg_sub_t(beat, 2, 0.42) if hi_cite else -999

        def _draw_right(d):
            if ract > 0.4:
                tint_box(d, right_box, "#137333", alpha=0.14 * ract, radius=20, pad=5)
            card(d, right_box, radius=20, fill="#F0FDF4", outline="#137333", width=4)
            draw_pill(d, (604, 192 + OY), "SOURCE-GROUNDED AI", font(13, "bold"), hex_rgb("#137333"), hex_rgb("#FFFFFF"), pad_x=13, pad_y=5)
            d.text((604, 232 + OY), "NotebookLM — Bám sát tài liệu nguồn", font=font(23, "bold"), fill=hex_rgb("#137333"))

            srcs = [("PDF giáo trình", "#1A73E8"), ("Google Docs", "#0891B2"), ("Google Slides", "#B06000"), ("URL / YouTube", "#C5221F")]
            sy = 288 + OY
            for i, (lbl, clr) in enumerate(srcs):
                sp = 1.0 if step > 0 else rev(t, t_sg + i * 0.28, 0.40)
                if sp > 0.02:
                    dx = int((1 - sp) * -12)
                    rrect(d, (604 + dx, sy, 796 + dx, sy + 42), radius=10, fill=hex_rgb("#FFFFFF"), outline=hex_rgb(clr), width=2)
                    d.text((622 + dx, sy + 11), lbl, font=font(15, "bold"), fill=hex_rgb(clr))
                    draw_partial_arrow(d, (802, sy + 21), (866, 380 + OY), 1.0 if step > 0 else rev(t, t_sg + 0.15 + i * 0.28, 0.36), hex_rgb("#137333"), width=3, head=9)
                else:
                    draw_dashed_rrect(d, (604, sy, 796, sy + 42), radius=10)
                sy += 52

            ans_p = 1.0 if step > 0 else rev(t, t_sg + 0.9, 0.45)
            if ans_p > 0.02:
                cite_glow = hi_cite and t >= t_cite - 0.1
                card(d, (872, 288 + OY, 1210, 490 + OY), radius=16, fill="#FFFFFF", outline="#F59E0B" if cite_glow else "#137333", width=4 if cite_glow else 2)
                d.text((892, 306 + OY), "Câu trả lời trích xuất chuẩn:", font=font(15, "bold"), fill=hex_rgb("#137333"))
                d.text((892, 340 + OY), "“Quy trình gồm 3 bước chính”", font=font(16, "reg"), fill=hex_rgb("#1E293B"))
                c1p = 1.0 if not hi_cite else rev(t, t_cite - 0.05, 0.35, overshoot=True)
                if c1p > 0.02:
                    draw_pill(d, (1126, 338 + OY), "[1]", font(14, "bold"), hex_rgb("#FEF7E0" if cite_glow else "#E6F4EA"), hex_rgb("#B06000" if cite_glow else "#137333"), pad_x=10, pad_y=3, outline=hex_rgb("#F59E0B" if cite_glow else "#137333"), width=2)
                d.text((892, 380 + OY), "“Hạn nộp bài là thứ Sáu”", font=font(16, "reg"), fill=hex_rgb("#1E293B"))
                c2p = 1.0 if not hi_cite else rev(t, t_cite + 0.25, 0.35, overshoot=True)
                if c2p > 0.02:
                    draw_pill(d, (1094, 378 + OY), "[2]", font(14, "bold"), hex_rgb("#FEF7E0" if cite_glow else "#E6F4EA"), hex_rgb("#B06000" if cite_glow else "#137333"), pad_x=10, pad_y=3, outline=hex_rgb("#F59E0B" if cite_glow else "#137333"), width=2)
                rrect(d, (892, 424 + OY, 1190, 470 + OY), radius=10, fill=hex_rgb("#FEF7E0" if cite_glow else "#F1F5F9"))
                d.text((906, 436 + OY), "Inline citations — bấm kiểm tra trang gốc!", font=font(13, "bold"), fill=hex_rgb("#92400E" if cite_glow else "#475569"))

            if not hi_cite or t >= t_tip - 0.1:
                draw_check(d, 616, 518 + OY, 11, bg="#137333")
                d.text((636, 508 + OY), "Vẫn nên đối chiếu lại trích dẫn để chắc chắn không thiếu ngữ cảnh!", font=font(15, "bold"), fill=hex_rgb("#166534"))

        paint_layer(img, draw, right_box, ra, rdy, _draw_right)


def render_d4_features(img, draw, step, p, t, beat):
    OY = 36
    b1 = (44, 174 + OY, 424, 560 + OY)
    b2 = (450, 174 + OY, 830, 560 + OY)
    b3 = (856, 174 + OY, 1236, 560 + OY)
    mark_anim()  # live waveform!

    hi0 = step == 0
    a1 = rev(t, seg_t(beat, "Audio Overview", 0.36) - 0.25, 0.45) if hi0 else 0.78

    def _draw_f1(d):
        if hi0:
            tint_box(d, b1, "#137333", alpha=0.14, radius=20, pad=5)
        card(d, b1, radius=20, outline="#137333" if hi0 else "#CBD5E1", width=4 if hi0 else 2)
        draw_pill(d, (68, 198 + OY), "NGƯỜI HỌC THÍNH GIÁC", font(12, "bold"), hex_rgb("#E6F4EA"), hex_rgb("#137333"), pad_x=12, pad_y=4)
        d.text((68, 236 + OY), "Audio Overview", font=font(25, "bold"), fill=hex_rgb("#137333"))
        d.text((68, 272 + OY), "Podcast đối thoại 2 người dẫn", font=font(16, "semi"), fill=hex_rgb("#334155"))
        rrect(d, (68, 322 + OY, 400, 438 + OY), radius=16, fill=hex_rgb("#0F172A"))
        wx = 92
        amp_scale = 1.0 if hi0 else 0.45
        for i in range(18):
            amp = 10 + int(34 * amp_scale * abs(math.sin(t * 5.5 + i * 0.55)))
            clr = "#4ADE80" if i % 2 == 0 else "#60A5FA"
            rrect(d, (wx, 380 + OY - amp, wx + 10, 380 + OY + amp), radius=5, fill=hex_rgb(clr))
            wx += 16
        draw_wrapped(d, (68, 458 + OY), "Biến ghi chú bài giảng khô khan thành file nghe ôn bài tự nhiên khi di chuyển.", font(15, "reg"), hex_rgb("#475569"), 332, line_gap=4)

    if a1 <= 0.01:
        draw_dashed_rrect(draw, b1, radius=20)
        draw.text((148, 355 + OY), "1. Audio Overview", font=font(18, "bold"), fill=hex_rgb("#CBD5E1"))
    else:
        paint_layer(img, draw, b1, a1, (1 - a1) * 16.0 if hi0 else 0.0, _draw_f1)

    if step == 0:
        draw_dashed_rrect(draw, b2, radius=20)
        draw.text((572, 355 + OY), "2. Mind Map", font=font(18, "bold"), fill=hex_rgb("#CBD5E1"))
        draw_dashed_rrect(draw, b3, radius=20)
        draw.text((954, 355 + OY), "3. Study Guide & FAQ", font=font(18, "bold"), fill=hex_rgb("#CBD5E1"))
    else:
        t_mm = seg_t(beat, "Mind Map", 0.05)
        t_sg = seg_t(beat, "Study Guide", 0.48)
        t_faq = seg_t(beat, "FAQ", 0.64)
        t_br = seg_sub_t(beat, 6, 0.05)
        t_all = beat["end"] - 1.2
        all_w = ramp(t, t_all, 0.4)

        a2, act2, dy2 = focus_blend(t, t_mm - 0.1, t_sg - 0.1, revealed_t=t_mm - 0.15, settle=0.78, dur=0.42)
        a2 = max(a2, all_w) if t >= t_mm - 0.15 else a2

        def _draw_f2(d):
            if act2 > 0.2:
                tint_box(d, b2, "#1A73E8", alpha=0.16 * act2, radius=20, pad=5)
            card(d, b2, radius=20, outline="#1A73E8", width=4 if act2 > 0.2 else 2)
            draw_pill(d, (474, 198 + OY), "NGƯỜI HỌC THỊ GIÁC", font(12, "bold"), hex_rgb("#E8F0FE"), hex_rgb("#1A73E8"), pad_x=12, pad_y=4)
            d.text((474, 236 + OY), "Mind Map", font=font(25, "bold"), fill=hex_rgb("#1A73E8"))
            d.text((474, 272 + OY), "Sơ đồ tư duy tương tác", font=font(16, "semi"), fill=hex_rgb("#334155"))
            rrect(d, (474, 322 + OY, 806, 438 + OY), radius=16, fill=hex_rgb("#F8FAFD"), outline=hex_rgb("#CBD5E1"), width=1)
            lp = rev(t, t_mm + 0.1, 0.50)
            draw_partial_arrow(d, (542, 380 + OY), (620, 348 + OY), lp, hex_rgb("#1A73E8"), width=3, head=0)
            draw_partial_arrow(d, (542, 380 + OY), (620, 380 + OY), rev(t, t_mm + 0.2, 0.50), hex_rgb("#7C3AED"), width=3, head=0)
            draw_partial_arrow(d, (542, 380 + OY), (620, 412 + OY), rev(t, t_mm + 0.3, 0.50), hex_rgb("#137333"), width=3, head=0)
            if lp > 0.7:
                d.line([(708, 348 + OY), (754, 340 + OY)], fill=hex_rgb("#60A5FA"), width=2)
                d.line([(708, 412 + OY), (754, 416 + OY)], fill=hex_rgb("#4ADE80"), width=2)
            rrect(d, (486, 362 + OY, 560, 398 + OY), radius=10, fill=hex_rgb("#1A73E8"))
            d.text((499, 371 + OY), "Chủ đề", font=font(13, "bold"), fill=hex_rgb("#FFFFFF"))
            for i, (ny, txt, clr) in enumerate([(336, "Nhánh 1", "#1A73E8"), (368, "Nhánh 2", "#7C3AED"), (400, "Nhánh 3", "#137333")]):
                if rev(t, t_mm + 0.18 + i * 0.14, 0.32) > 0.05:
                    rrect(d, (618, ny + OY, 712, ny + 26 + OY), radius=8, fill=hex_rgb(clr))
                    d.text((636, ny + 4 + OY), txt, font=font(12, "bold"), fill=hex_rgb("#FFFFFF"))
            if lp > 0.7:
                d.ellipse((746, 330 + OY, 770, 354 + OY), fill=hex_rgb("#93C5FD"))
                d.ellipse((746, 404 + OY, 770, 428 + OY), fill=hex_rgb("#86EFAC"))
            draw_wrapped(d, (474, 458 + OY), "Bấm vào từng nhánh để nhìn tổng thể & hỏi sâu trực tiếp từ nguồn.", font(15, "reg"), hex_rgb("#475569"), 332, line_gap=4)

        paint_layer(img, draw, b2, a2, dy2, _draw_f2)

        a3, act3, dy3 = focus_blend(t, t_sg - 0.1, beat["end"] + 1, revealed_t=t_sg - 0.18, settle=0.80, dur=0.42)
        if a3 <= 0.01:
            draw_dashed_rrect(draw, b3, radius=20)
            draw.text((954, 355 + OY), "3. Study Guide & FAQ", font=font(18, "bold"), fill=hex_rgb("#CBD5E1"))
        else:
            def _draw_f3(d):
                if act3 > 0.2:
                    tint_box(d, b3, "#7C3AED", alpha=0.16 * act3, radius=20, pad=5)
                card(d, b3, radius=20, outline="#7C3AED", width=4 if act3 > 0.2 else 2)
                draw_pill(d, (880, 198 + OY), "TỔNG HỢP NHANH", font(12, "bold"), hex_rgb("#F3E8FF"), hex_rgb("#7C3AED"), pad_x=12, pad_y=4)
                d.text((880, 236 + OY), "Study Guide & FAQ", font=font(24, "bold"), fill=hex_rgb("#7C3AED"))
                d.text((880, 272 + OY), "Tạo tài liệu ôn & sổ tay", font=font(16, "semi"), fill=hex_rgb("#334155"))
                items = [
                    ("Study Guide", "Tóm tắt chương + câu hỏi ôn", t_sg),
                    ("FAQ", "Hỏi đáp nhanh quy định trường", t_faq),
                    ("Briefing Doc", "Bản tóm lược 45 trang → 1 trang", t_br),
                ]
                iy = 322 + OY
                for ttl, dsc, trig in items:
                    ip = rev(t, trig - 0.15, 0.38)
                    if ip > 0.02:
                        dx = int((1 - ip) * 12)
                        rrect(d, (880 + dx, iy, 1212 + dx, iy + 62), radius=12, fill=hex_rgb("#F3E8FF"), outline=hex_rgb("#7C3AED") if (trig <= t < trig + 1.5) else None, width=2)
                        d.text((898 + dx, iy + 10), ttl, font=font(16, "bold"), fill=hex_rgb("#6D28D9"))
                        d.text((898 + dx, iy + 34), dsc, font=font(13, "reg"), fill=hex_rgb("#475569"))
                    iy += 74
            paint_layer(img, draw, b3, a3, dy3, _draw_f3)


def render_d5_privacy(img, draw, step, p, t, beat):
    OY = 36
    t0 = beat["start"]
    g_box = (44, 168 + OY, 622, 558 + OY)
    r_box = (658, 168 + OY, 1236, 558 + OY)

    hi0 = step == 0
    ga = rev(t, t0 - 0.05, 0.42) if hi0 else 0.72
    t_g = [seg_sub_t(beat, 2, 0.04), seg_sub_t(beat, 2, 0.30), seg_sub_t(beat, 2, 0.56), seg_t(beat, "FERPA", 0.85)] if hi0 else [-999] * 4

    def _draw_good(d):
        if hi0:
            tint_box(d, g_box, "#137333", alpha=0.14, radius=22, pad=5)
        card(d, g_box, radius=22, fill="#F0FDF4", outline="#137333", width=4 if hi0 else 2)
        draw_check(d, 92, 220 + OY, 24, bg="#137333")
        d.text((130, 194 + OY), "Google Workspace for Education", font=font(24, "bold"), fill=hex_rgb("#137333"))
        d.text((130, 228 + OY), "Tài khoản trường học / tổ chức được duyệt", font=font(15, "reg"), fill=hex_rgb("#166534"))
        good_items = [
            "KHÔNG dùng prompt để huấn luyện model AI",
            "KHÔNG có nhân viên (human reviewers) đọc chat",
            "KHÔNG bán dữ liệu hay chạy quảng cáo",
            "Hỗ trợ tuân thủ FERPA & COPPA",
        ]
        gy = 284 + OY
        for i, it in enumerate(good_items):
            ip = 1.0 if not hi0 else rev(t, t_g[i] - 0.15, 0.40)
            if ip > 0.02:
                dx = int((1 - ip) * -10)
                rrect(d, (68 + dx, gy, 598 + dx, gy + 52), radius=12, fill=hex_rgb("#FFFFFF"), outline=hex_rgb("#137333" if (hi0 and i == 3 and t >= t_g[3] - 0.1) else "#86EFAC"), width=3 if (hi0 and i == 3 and t >= t_g[3] - 0.1) else 1)
                draw_check(d, 96 + dx, gy + 26, 13, bg="#137333")
                d.text((122 + dx, gy + 15), it, font=font(16, "semi"), fill=hex_rgb("#14532D"))
            gy += 64

    paint_layer(img, draw, g_box, ga, (1 - ga) * 14.0 if hi0 else 0.0, _draw_good)

    if step == 0:
        draw_dashed_rrect(draw, r_box, radius=22)
        draw.text((805, 355 + OY), "Tài khoản cá nhân (cấm dán PII)", font=font(17, "semi"), fill=hex_rgb("#94A3B8"))
    else:
        t_pii = seg_t(beat, "PII", 0.42)
        t_iep = seg_t(beat, "IEP", 0.78)
        t_b = [t_pii - 0.08, seg_sub_t(beat, 2, 0.45), t_iep - 0.15, seg_sub_t(beat, 4, 0.10)]
        ra = rev(t, t0 - 0.05, 0.42)

        def _draw_bad(d):
            tint_box(d, r_box, "#C5221F", alpha=0.14, radius=22, pad=5)
            card(d, r_box, radius=22, fill="#FFF5F5", outline="#C5221F", width=4)
            draw_cross(d, 706, 220 + OY, 24, bg="#C5221F")
            d.text((744, 194 + OY), "Tài khoản cá nhân (Personal)", font=font(24, "bold"), fill=hex_rgb("#991B1B"))
            d.text((744, 228 + OY), "Chính sách bảo vệ dữ liệu khác biệt!", font=font(15, "reg"), fill=hex_rgb("#991B1B"))
            bad_items = [
                "CẤM dán PII: Họ tên đầy đủ + Điểm số",
                "CẤM dán CCCD / Số điện thoại / Địa chỉ nhà",
                "CẤM dán hồ sơ y tế, IEP, kỷ luật học sinh",
                "CẤM dán mật khẩu tài khoản",
            ]
            by = 284 + OY
            for i, it in enumerate(bad_items):
                ip = rev(t, t_b[i] - 0.15, 0.40)
                if ip > 0.02:
                    dx = int((1 - ip) * 10)
                    rrect(d, (682 + dx, by, 1212 + dx, by + 52), radius=12, fill=hex_rgb("#FFFFFF"), outline=hex_rgb("#C5221F" if (t_b[i] <= t < t_b[i] + 2.0) else "#FCA5A5"), width=2 if (t_b[i] <= t < t_b[i] + 2.0) else 1)
                    draw_cross(d, 710 + dx, by + 26, 13, bg="#C5221F")
                    d.text((736 + dx, by + 15), it, font=font(16, "semi"), fill=hex_rgb("#7F1D1D"))
                by += 64

        paint_layer(img, draw, r_box, ra, (1 - ra) * 14.0, _draw_bad)


def render_d5_anonymize(img, draw, step, p, t, beat):
    OY = 34
    t0 = beat["start"]
    hi0 = step == 0
    t_an = seg_t(beat, "Anonymize", 0.36) if hi0 else -999
    t_wipe1 = seg_sub_t(beat, 2, 0.30) if hi0 else -999
    t_wipe2 = seg_sub_t(beat, 2, 0.45) if hi0 else -999
    t_after = seg_sub_t(beat, 2, 0.62) if hi0 else -999

    draw_pill(draw, (44, 164 + OY), "QUY TRÌNH ANONYMIZE (ẨN DANH HÓA)", font(14, "bold"), hex_rgb("#FEF7E0"), hex_rgb("#B06000"), pad_x=16, pad_y=6, outline=hex_rgb("#F59E0B"), width=2)

    b_box = (44, 214 + OY, 574, 434 + OY)
    a_box = (706, 214 + OY, 1236, 434 + OY)
    w_box = (44, 462 + OY, 1236, 566 + OY)

    ba = rev(t, t0 - 0.05, 0.42) if hi0 else 0.78

    def _draw_before(d):
        card(d, b_box, radius=20, fill="#FCE8E6", outline="#C5221F", width=3)
        draw_cross(d, 84, 250 + OY, 14, bg="#C5221F")
        d.text((108, 236 + OY), "TRƯỚC: Dữ liệu thô có PII", font=font(20, "bold"), fill=hex_rgb("#991B1B"))
        rrect(d, (72, 282 + OY, 546, 408 + OY), radius=14, fill=hex_rgb("#FFFFFF"), outline=hex_rgb("#FCA5A5"), width=1)
        d.text((92, 300 + OY), "Học sinh: Nguyễn Văn An · Lớp 9A", font=font(17, "bold"), fill=hex_rgb("#7F1D1D"))
        d.text((92, 333 + OY), "SĐT PH: 0912-345-678 · Hồ sơ IEP", font=font(17, "bold"), fill=hex_rgb("#7F1D1D"))
        d.text((92, 366 + OY), "Điểm: 4.5 / 10 — Bài luận mẫu...", font=font(17, "reg"), fill=hex_rgb("#334155"))
        rp1 = 1.0 if not hi0 else rev(t, t_an - 0.05, 0.55)
        rp2 = 1.0 if not hi0 else rev(t, t_wipe1 - 0.05, 0.55)
        if rp1 > 0.04:
            rrect(d, (172, 299 + OY, 172 + int(272 * rp1), 325 + OY), radius=5, fill=hex_rgb("#1E293B"))
        if rp2 > 0.04:
            rrect(d, (162, 332 + OY, 162 + int(292 * rp2), 358 + OY), radius=5, fill=hex_rgb("#1E293B"))

    paint_layer(img, draw, b_box, ba, (1 - ba) * 14.0 if hi0 else 0.0, _draw_before)

    arr_p = 1.0 if not hi0 else rev(t, t_wipe2 - 0.15, 0.50)
    if arr_p > 0.02:
        draw_partial_arrow(draw, (592, 324 + OY), (688, 324 + OY), arr_p, hex_rgb("#137333"), width=6, head=14)
        draw.text((598, 290 + OY), "Ẩn danh", font=font(15, "bold"), fill=hex_rgb("#137333"))

    aa = 0.78 if not hi0 else rev(t, t_after - 0.25, 0.45)
    if aa <= 0.01:
        draw_dashed_rrect(draw, a_box, radius=20)
        draw.text((865, 315 + OY), "SAU: An toàn gửi AI", font=font(18, "semi"), fill=hex_rgb("#94A3B8"))
    else:
        def _draw_after(d):
            if hi0:
                tint_box(d, a_box, "#137333", alpha=0.14, radius=20, pad=5)
            card(d, a_box, radius=20, fill="#E6F4EA", outline="#137333", width=3)
            draw_check(d, 746, 250 + OY, 14, bg="#137333")
            d.text((770, 236 + OY), "SAU: An toàn để nhờ góp ý", font=font(20, "bold"), fill=hex_rgb("#137333"))
            rrect(d, (734, 282 + OY, 1210, 408 + OY), radius=14, fill=hex_rgb("#FFFFFF"), outline=hex_rgb("#86EFAC"), width=1)
            d.text((754, 300 + OY), "Nhãn chung: [Student A]", font=font(17, "bold"), fill=hex_rgb("#137333"))
            d.text((754, 333 + OY), "Đã xóa toàn bộ SĐT, địa chỉ, IEP", font=font(17, "semi"), fill=hex_rgb("#166534"))
            d.text((754, 366 + OY), "“Hãy gợi ý cách nhận xét đoạn bài viết này...”", font=font(16, "reg"), fill=hex_rgb("#334155"))
        paint_layer(img, draw, a_box, aa, (1 - aa) * 14.0 if hi0 else 0.0, _draw_after)

    if step == 0:
        draw_dashed_rrect(draw, w_box, radius=16)
        draw.text((490, 504 + OY), "Lưu ý: Browser extension miễn phí", font=font(16, "semi"), fill=hex_rgb("#94A3B8"))
    else:
        wp = rev(t, t0 - 0.05, 0.45, overshoot=True)
        def _draw_warn(d):
            tint_box(d, w_box, "#F59E0B", alpha=0.16, radius=18, pad=5)
            card(d, w_box, radius=16, fill="#FEF7E0", outline="#F59E0B", width=3)
            draw_pill(d, (72, 478 + OY), "LƯU Ý", font(13, "bold"), hex_rgb("#F59E0B"), hex_rgb("#0F172A"), pad_x=11, pad_y=4)
            d.text((146, 479 + OY), "Bẫy Đúng / Sai hay gặp:", font=font(18, "bold"), fill=hex_rgb("#B06000"))
            d.text((72, 514 + OY), "KHÔNG mặc định mọi tiện ích mở rộng (browser extension) miễn phí đều đạt chuẩn bảo mật. Chỉ dùng công cụ nhà trường phê duyệt!", font=font(16, "semi"), fill=hex_rgb("#1E293B"))
        paint_layer(img, draw, w_box, min(1.0, wp), (1 - min(1.0, wp)) * 14.0, _draw_warn)


def render_d6_ethics(img, draw, step, p, t, beat):
    OY = 36
    t0 = beat["start"]
    hi0 = step == 0
    draw_pill(draw, (44, 162 + OY), "HUMAN-IN-THE-LOOP WORKFLOW", font(13, "bold"), hex_rgb("#FCE8E6"), hex_rgb("#C5221F"), pad_x=14, pad_y=5, outline=hex_rgb("#C5221F"), width=1)
    nodes = [
        ("1", "Prompt", "Viết lệnh chuẩn", "#1A73E8", "#E8F0FE"),
        ("2", "AI Draft", "Nháp ban đầu", "#7C3AED", "#F3E8FF"),
        ("3", "Cross-check", "Kiểm chứng nguồn", "#B06000", "#FEF7E0"),
        ("4", "Bias Review", "Rà soát công bằng", "#0891B2", "#ECFEFF"),
        ("5", "Teacher Decides", "Giáo viên chốt!", "#137333", "#E6F4EA"),
    ]
    if hi0:
        t_hl = seg_t(beat, "Human-in-the-loop", 0.42)
        node_t = [t_hl - 0.10, seg_sub_t(beat, 2, 0.08), seg_sub_t(beat, 2, 0.34), seg_sub_t(beat, 2, 0.56), seg_sub_t(beat, 2, 0.78)]
    else:
        node_t = [-999] * 5

    nx = 44
    for i, (num, ttl, sub, clr, soft) in enumerate(nodes):
        nbox = (nx, 212 + OY, nx + 216, 372 + OY)
        np = 1.0 if not hi0 else rev(t, node_t[i] - 0.15, 0.42, overshoot=True)
        if np <= 0.01:
            draw_dashed_rrect(draw, nbox, radius=18)
            draw.text((nx + 94, 276 + OY), num, font=font(24, "bold"), fill=hex_rgb("#CBD5E1"))
        else:
            def _draw_node(d, _nx=nx, _num=num, _ttl=ttl, _sub=sub, _clr=clr, _soft=soft, _i=i):
                active = hi0 and (t >= node_t[_i] - 0.1 and (_i == 4 or t < node_t[_i + 1] - 0.1))
                if active:
                    tint_box(d, (_nx, 212 + OY, _nx + 216, 372 + OY), _clr, alpha=0.18, radius=20, pad=4)
                card(d, (_nx, 212 + OY, _nx + 216, 372 + OY), radius=18, fill=_soft, outline=_clr, width=4 if active else 2)
                d.ellipse((_nx + 82, 228 + OY, _nx + 134, 280 + OY), fill=hex_rgb(_clr))
                d.text((_nx + 100, 238 + OY), _num, font=font(24, "bold"), fill=hex_rgb("#FFFFFF"))
                d.text((_nx + 16, 296 + OY), _ttl, font=font(18, "bold"), fill=hex_rgb(_clr))
                d.text((_nx + 16, 328 + OY), _sub, font=font(14, "reg"), fill=hex_rgb("#334155"))
            paint_layer(img, draw, nbox, min(1.0, np) * (1.0 if hi0 else 0.78), (1 - min(1.0, np)) * 14.0 if hi0 else 0.0, _draw_node)
        if i < 4:
            ap = 1.0 if not hi0 else rev(t, node_t[i + 1] - 0.32, 0.30)
            draw_partial_arrow(draw, (nx + 220, 292 + OY), (nx + 240, 292 + OY), ap, hex_rgb("#475569"), width=4, head=9)
        nx += 244

    left_b = (44, 402 + OY, 622, 562 + OY)
    right_b = (658, 402 + OY, 1236, 562 + OY)
    if step == 0:
        draw_dashed_rrect(draw, left_b, radius=18)
        draw_dashed_rrect(draw, right_b, radius=18)
    else:
        t_cc = seg_t(beat, "cross-check", 0.36)
        t_tr = seg_t(beat, "Transparency", 0.58)
        t_ai = seg_t(beat, "Academic integrity", 0.74)

        la = rev(t, t0 - 0.05, 0.42)
        def _draw_cc(d):
            if t < t_tr:
                tint_box(d, left_b, "#B06000", alpha=0.14, radius=20, pad=5)
            card(d, left_b, radius=18, outline="#B06000" if t < t_tr else "#DCE4F0", width=4 if t < t_tr else 2)
            d.text((70, 422 + OY), "Kiểm chứng chéo (Cross-check)", font=font(21, "bold"), fill=hex_rgb("#92400E"))
            draw_cross(d, 82, 474 + OY, 10, bg="#C5221F")
            d.text((100, 463 + OY), "Đừng chỉ hỏi lại chatbot: “Are you sure?”", font=font(16, "semi"), fill=hex_rgb("#C5221F"))
            if t >= t_cc - 0.15:
                draw_check(d, 82, 512 + OY, 10, bg="#137333")
                d.text((100, 501 + OY), "Đối chiếu số liệu với báo cáo / nguồn uy tín gốc", font=font(16, "semi"), fill=hex_rgb("#137333"))
        paint_layer(img, draw, left_b, la * (1.0 if t < t_tr else 0.78), (1 - la) * 14.0, _draw_cc)

        ra = rev(t, t_tr - 0.18, 0.42)
        if ra <= 0.01:
            draw_dashed_rrect(draw, right_b, radius=18)
            draw.text((785, 470 + OY), "Transparency & Academic integrity", font=font(17, "semi"), fill=hex_rgb("#94A3B8"))
        else:
            def _draw_tr(d):
                tint_box(d, right_b, "#1A73E8", alpha=0.14, radius=20, pad=5)
                card(d, right_b, radius=18, outline="#1A73E8", width=4)
                d.text((684, 422 + OY), "Transparency & Academic integrity", font=font(21, "bold"), fill=hex_rgb("#1557B0"))
                draw_check(d, 696, 474 + OY, 10, bg="#137333")
                d.text((714, 463 + OY), "Minh bạch khi có AI hỗ trợ tạo học liệu", font=font(16, "semi"), fill=hex_rgb("#1E293B"))
                if t >= t_ai - 0.15:
                    draw_check(d, 696, 512 + OY, 10, bg="#137333")
                    d.text((714, 501 + OY), "Nêu rõ quy tắc được dùng / cấm dùng trên lớp", font=font(16, "semi"), fill=hex_rgb("#1E293B"))
            paint_layer(img, draw, right_b, ra, (1 - ra) * 14.0, _draw_tr)


def render_d6_traps(img, draw, step, p, t, beat):
    OY = 36
    draw_pill(draw, (44, 162 + OY), "4 ĐÁP ÁN BẪY — GẶP LÀ LOẠI NGAY!", font(15, "bold"), hex_rgb("#C5221F"), hex_rgb("#FFFFFF"), pad_x=16, pad_y=6)
    traps = [
        ("1", "Dán PII vào AI cá nhân", "Họ tên, điểm số, địa chỉ, y tế, IEP, mật khẩu học sinh"),
        ("2", "Tin AI 100% — bỏ kiểm chứng", "Không đối chiếu số liệu, trích dẫn (hallucination & bias)"),
        ("3", "Thay thế hoàn toàn giáo viên", "Tự động chấm điểm cuối kỳ mà không đọc bài / review"),
        ("4", "Để AI làm hộ toàn bộ bài tập", "Nộp nguyên văn bài luận do AI viết = gian lận học thuật"),
    ]
    pos = [(44, 218 + OY), (656, 218 + OY), (44, 398 + OY), (656, 398 + OY)]
    ts = [seg_sub_t(beat, 0, f) for f in (0.20, 0.40, 0.60, 0.80)]
    t_all = beat["end"] - 1.2
    all_w = ramp(t, t_all, 0.40)

    for i, ((num, ttl, desc), (x, y)) in enumerate(zip(traps, pos)):
        box = (x, y, x + 580, y + 160)
        end_i = ts[i + 1] - 0.1 if i < 3 else t_all
        alpha, act, dy = focus_blend(t, ts[i] - 0.12, end_i, revealed_t=ts[i] - 0.18, settle=0.80, dur=0.42)
        if t >= ts[i] - 0.18:
            alpha = max(alpha, all_w)
        if alpha <= 0.01:
            draw_dashed_rrect(draw, box, radius=18)
            draw.text((x + 246, y + 66), f"Bẫy {num}", font=font(20, "bold"), fill=hex_rgb("#CBD5E1"))
        else:
            stamp_p = rev(t, ts[i] + 0.25, 0.30, overshoot=True)
            def _draw_trap(d, _x=x, _y=y, _num=num, _ttl=ttl, _desc=desc, _act=act, _sp=stamp_p):
                b = (_x, _y, _x + 580, _y + 160)
                if _act > 0.2:
                    tint_box(d, b, "#C5221F", alpha=0.14 * _act, radius=20, pad=4)
                card(d, b, radius=18, fill="#FFF5F5", outline="#C5221F", width=4 if _act > 0.2 else 2)
                draw_cross(d, _x + 48, _y + 80, 26, bg="#C5221F")
                d.text((_x + 92, _y + 28), f"Bẫy {_num}: {_ttl}", font=font(20, "bold"), fill=hex_rgb("#991B1B"))
                draw_wrapped(d, (_x + 92, _y + 66), _desc, font(15, "reg"), hex_rgb("#475569"), 340, line_gap=4)
                if _sp > 0.02:
                    s_off = int((1 - min(1.0, _sp)) * -6)
                    rrect(d, (_x + 448, _y + 108 + s_off, _x + 560, _y + 140 + s_off), radius=8, fill=hex_rgb("#C5221F"))
                    d.text((_x + 462, _y + 115 + s_off), "LOẠI NGAY", font=font(13, "bold"), fill=hex_rgb("#FFFFFF"))
            paint_layer(img, draw, box, alpha, dy, _draw_trap)


def render_d6_final(img, draw, step, p, t, beat):
    OY = 36
    t0 = beat["start"]
    t_best = seg_t(beat, "BEST", 0.42)
    t_two = seg_t(beat, "Select TWO", 0.62)
    t_gce = seg_t(beat, "Gemini Certified Educator", 0.84)
    st_t = [t0 + 0.1, t0 + 2.2, t_gce - 0.5]

    steps = [
        ("1", "Mock Exam EN", "Đạt ≥ 33 / 37 (89%)", "#1A73E8", "#E8F0FE"),
        ("2", "Rà Checklist", "Chrome mới · Tên đúng", "#137333", "#E6F4EA"),
        ("3", "Take Exam", "1 phiên liên tục · Tự tin!", "#7C3AED", "#F3E8FF"),
    ]
    sx = 44
    for i, (num, ttl, sub, clr, soft) in enumerate(steps):
        box = (sx, 186 + OY, sx + 366, 370 + OY)
        sp = rev(t, st_t[i] - 0.1, 0.46, overshoot=True)
        if sp <= 0.01:
            draw_dashed_rrect(draw, box, radius=22)
        else:
            def _draw_step(d, _sx=sx, _num=num, _ttl=ttl, _sub=sub, _clr=clr, _soft=soft, _i=i):
                if _i == 2 and t >= t_gce - 0.15:
                    tint_box(d, (_sx, 186 + OY, _sx + 366, 370 + OY), _clr, alpha=0.22, radius=24, pad=5)
                card(d, (_sx, 186 + OY, _sx + 366, 370 + OY), radius=22, fill=_soft, outline=_clr, width=4)
                d.ellipse((_sx + 28, 214 + OY, _sx + 88, 274 + OY), fill=hex_rgb(_clr))
                d.text((_sx + 48, 224 + OY), _num, font=font(30, "bold"), fill=hex_rgb("#FFFFFF"))
                d.text((_sx + 108, 216 + OY), _ttl, font=font(25, "bold"), fill=hex_rgb(_clr))
                d.text((_sx + 108, 254 + OY), _sub, font=font(18, "semi"), fill=hex_rgb("#1E293B"))
                rrect(d, (_sx + 28, 304 + OY, _sx + 338, 344 + OY), radius=10, fill=hex_rgb("#FFFFFF"))
                draw_check(d, _sx + 50, 324 + OY, 10, bg=_clr)
                foot = "Sẵn sàng trước hạn 10/01/2027" if _i == 2 else ("Retry câu sai đến 100%" if _i == 0 else "Đủ 45–75 phút yên tĩnh")
                d.text((_sx + 68, 314 + OY), foot, font=font(14, "bold"), fill=hex_rgb(_clr))
            paint_layer(img, draw, box, min(1.0, sp), (1 - min(1.0, sp)) * 16.0, _draw_step)
        if i < 2:
            draw_partial_arrow(draw, (sx + 372, 278 + OY), (sx + 412, 278 + OY), rev(t, st_t[i + 1] - 0.35, 0.30), hex_rgb("#16202E"), width=5, head=12)
        sx += 412

    dark_box = (44, 404 + OY, 1236, 560 + OY)
    dp = rev(t, t_best - 1.2, 0.45)
    if dp <= 0.01:
        draw_dashed_rrect(draw, dark_box, radius=22)
    else:
        def _draw_dark(d):
            card(d, dark_box, radius=22, fill="#0F172A", outline="#FBBF24", width=3)
            d.text((78, 428 + OY), "Đọc kỹ các từ khóa in hoa trong đề tiếng Anh:", font=font(20, "bold"), fill=hex_rgb("#F8FAFC"))
            if t >= t_gce - 0.2:
                pass_txt = "Chúc bạn PASS ngay lần đầu!"
                pbb = d.textbbox((0, 0), pass_txt, font=font(19, "bold"))
                d.text((1202 - (pbb[2] - pbb[0]), 430 + OY), pass_txt, font=font(19, "bold"), fill=hex_rgb("#4ADE80"))
            kx = 78
            kw_list = [
                ("BEST", t_best),
                ("MOST", t_best + 0.35),
                ("FIRST", t_best + 0.70),
                ("NOT", t_best + 1.05),
                ("EXCEPT", t_best + 1.35),
                ("Select TWO", t_two),
            ]
            for kw, trig in kw_list:
                kp = rev(t, trig - 0.08, 0.32, overshoot=True)
                f_kw = font(20, "bold")
                kbb = d.textbbox((0, 0), kw, font=f_kw)
                kw_w = (kbb[2] - kbb[0]) + 40
                if kp > 0.02:
                    ky = 476 + OY + int((1 - min(1.0, kp)) * 12)
                    draw_pill(d, (kx, ky), kw, f_kw, hex_rgb("#FBBF24"), hex_rgb("#0F172A"), pad_x=20, pad_y=10)
                kx += kw_w + 18

        paint_layer(img, draw, dark_box, dp, (1 - dp) * 14.0, _draw_dark)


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

    # Render poster at a rich late moment so thumbnails show full revealed diagrams!
    poster_target_t = max(1.0, total_dur - 2.2)

    b_idx = 0
    prev_static_key = None
    cached_bytes = None
    poster_saved = False
    global _ANIM_DIRTY

    for f_idx in range(total_frames):
        t = f_idx / FPS
        while b_idx + 1 < len(beats) and t >= beats[b_idx]["end"] + 0.25:
            b_idx += 1
        beat = beats[b_idx]
        ch = chapters[beat["chapter_idx"]]
        p = max(0.0, min(1.0, (t - beat["start"] + 0.15) / 1.2))
        scene = beat["scene"]

        # Re-render every frame cleanly when animating; reuse cached bytes only when
        # the previous frame had zero in-flight animations and chrome text/bar didn't move.
        pw = int(W * max(0.0, min(1.0, t / max(1.0, total_dur))))
        sec_i = int(t)
        cur_static_key = (beat["id"], pw, sec_i)
        if prev_static_key is not None and cur_static_key == prev_static_key and not _ANIM_DIRTY:
            proc.stdin.write(cached_bytes)
            continue

        _ANIM_DIRTY = False
        img = get_bg(ch["accent"])
        draw = ImageDraw.Draw(img, "RGBA")
        draw_chrome(draw, ch, t, total_dur, mode_label=mode_label)
        SCENE_MAP[scene](img, draw, beat["step_index"], p, t, beat)
        rgb = img.convert("RGB")
        if poster_path is not None and not poster_saved and t >= poster_target_t:
            rgb.save(poster_path, optimize=True)
            poster_saved = True
        cached_bytes = rgb.tobytes()
        prev_static_key = None if _ANIM_DIRTY else cur_static_key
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
