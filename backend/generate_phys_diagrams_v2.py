"""Generate upgraded Daylight SVG diagrams for Physics 10 & 12 and sync Physics 11 SVGs.

1. Copies all valid existing SVGs from `backend/uploads/phys_diag/*.svg` into
   `frontend/public/diagrams/physics/`.
2. Generates 17 textbook-grade, Vietnamese-labeled Daylight SVG diagrams
   (`viewBox="0 0 760 400"`, Sagedawn Navy/Indigo/Orange/Blue/Emerald palette)
   for Physics 10 (9 lessons) and Physics 12 (8 lessons) in
   `frontend/public/diagrams/physics/<lesson_id>.svg`.
3. Validates every SVG in `frontend/public/diagrams/physics/` using
   `xml.etree.ElementTree.parse`.
"""

from __future__ import annotations

import html
import math
import re
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Callable, Dict, List, Optional, Tuple

BACKEND_DIR = Path(__file__).resolve().parent
ROOT_DIR = BACKEND_DIR.parent
SRC_PHYS_DIR = BACKEND_DIR / "uploads" / "phys_diag"
OUT_DIR = ROOT_DIR / "frontend" / "public" / "diagrams" / "physics"

# Cohesive Sagedawn Daylight Palette (Physics Accent: Orange + Navy/Indigo/Blue/Emerald)
NAVY = "#0F1E5C"
INDIGO = "#4F46E5"
BLUE = "#2563EB"
ORANGE = "#EA580C"
EMERALD = "#059669"
TEAL = "#0D9488"
AMBER = "#D97706"
ROSE = "#E11D48"
VIOLET = "#7C3AED"

SLATE_900 = "#0F172A"
SLATE_700 = "#334155"
SLATE_600 = "#475569"
SLATE_500 = "#64748B"
SLATE_400 = "#94A3B8"
SLATE_300 = "#CBD5E1"
SLATE_200 = "#E2E8F0"
SLATE_100 = "#F1F5F9"
SLATE_50 = "#F8FAFC"


def esc(text: str) -> str:
    return html.escape(text, quote=False)


def _marker_def(mid: str, color: str, size: int = 8) -> str:
    ref = size * 0.78
    half = size / 2.0
    return (
        f'<marker id="{mid}" viewBox="0 0 {size} {size}" refX="{ref:.1f}" refY="{half:.1f}" '
        f'markerWidth="{size}" markerHeight="{size}" orient="auto-start-reverse">'
        f'<path d="M 0.5 1 L {size - 0.5:.1f} {half:.1f} L 0.5 {size - 1:.1f} z" fill="{color}"/>'
        f"</marker>"
    )


COMMON_DEFS = "\n    ".join(
    [
        _marker_def("arr-slate", SLATE_600, 8),
        _marker_def("arr-navy", NAVY, 8),
        _marker_def("arr-indigo", INDIGO, 8),
        _marker_def("arr-blue", BLUE, 8),
        _marker_def("arr-orange", ORANGE, 8),
        _marker_def("arr-emerald", EMERALD, 8),
        _marker_def("arr-teal", TEAL, 8),
        _marker_def("arr-amber", AMBER, 8),
        _marker_def("arr-rose", ROSE, 8),
        _marker_def("arr-violet", VIOLET, 8),
        '<pattern id="hatch-slate" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
        '<line x1="0" y1="0" x2="0" y2="8" stroke="#94A3B8" stroke-width="1.6"/>'
        "</pattern>",
        '<linearGradient id="grad-blue" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0%" stop-color="#2563EB" stop-opacity="0.26"/>'
        '<stop offset="100%" stop-color="#2563EB" stop-opacity="0.05"/>'
        "</linearGradient>",
        '<linearGradient id="grad-water" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0%" stop-color="#BAE6FD" stop-opacity="0.55"/>'
        '<stop offset="100%" stop-color="#0284C7" stop-opacity="0.40"/>'
        "</linearGradient>",
        '<linearGradient id="grad-orange" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0%" stop-color="#EA580C" stop-opacity="0.28"/>'
        '<stop offset="100%" stop-color="#EA580C" stop-opacity="0.04"/>'
        "</linearGradient>",
        '<linearGradient id="grad-emerald" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0%" stop-color="#059669" stop-opacity="0.28"/>'
        '<stop offset="100%" stop-color="#059669" stop-opacity="0.05"/>'
        "</linearGradient>",
        '<linearGradient id="grad-indigo" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0%" stop-color="#4F46E5" stop-opacity="0.24"/>'
        '<stop offset="100%" stop-color="#4F46E5" stop-opacity="0.04"/>'
        "</linearGradient>",
        '<linearGradient id="grad-rose" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0%" stop-color="#E11D48" stop-opacity="0.22"/>'
        '<stop offset="100%" stop-color="#E11D48" stop-opacity="0.04"/>'
        "</linearGradient>",
        '<linearGradient id="grad-flame" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0%" stop-color="#FACC15" stop-opacity="0.95"/>'
        '<stop offset="60%" stop-color="#EA580C" stop-opacity="0.85"/>'
        '<stop offset="100%" stop-color="#E11D48" stop-opacity="0.1"/>'
        "</linearGradient>",
    ]
)


def wrap_svg(grade: int, title: str, body: str, footer: str, extra_defs: str = "") -> str:
    safe_title = esc(title)
    safe_footer = esc(footer)
    safe_body = re.sub(r"&(?!amp;|lt;|gt;|quot;|apos;|#)", "&amp;", body)

    grid_lines: List[str] = []
    for gx in range(60, 740, 40):
        grid_lines.append(f'<line x1="{gx}" y1="52" x2="{gx}" y2="346"/>')
    for gy in range(88, 346, 40):
        grid_lines.append(f'<line x1="20" y1="{gy}" x2="740" y2="{gy}"/>')
    grid_svg = "".join(grid_lines)

    badge_bg = NAVY if grade == 10 else INDIGO
    header_bg = "#EEF2FF"
    header_bd = "#C7D2FE"

    defs_block = COMMON_DEFS + (f"\n    {extra_defs}" if extra_defs else "")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400" width="760" height="400" font-family="'Segoe UI', Arial, sans-serif">
  <defs>
    {defs_block}
  </defs>
  <rect x="1" y="1" width="758" height="398" rx="14" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="2"/>
  <g stroke="{SLATE_100}" stroke-width="1">
    {grid_svg}
  </g>
  <rect x="16" y="10" width="728" height="34" rx="9" fill="{header_bg}" stroke="{header_bd}" stroke-width="1"/>
  <rect x="24" y="15" width="84" height="24" rx="6" fill="{badge_bg}"/>
  <text x="66" y="31" text-anchor="middle" font-size="11.8" font-weight="700" fill="#FFFFFF">VẬT LÍ {grade}</text>
  <text x="428" y="32" text-anchor="middle" font-size="13.5" font-weight="700" fill="{NAVY}">{safe_title}</text>
  {safe_body}
  <rect x="16" y="354" width="728" height="34" rx="9" fill="{SLATE_50}" stroke="{SLATE_300}" stroke-width="1"/>
  <text x="380" y="376" text-anchor="middle" font-size="12.2" font-weight="700" fill="{NAVY}">{safe_footer}</text>
</svg>'''


def dot(x: float, y: float, fill: str = NAVY, r: float = 4.6, stroke: str = "#FFFFFF", sw: float = 1.6) -> str:
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw:.1f}"/>'


def arrow(
    x1: float,
    y1: float,
    x2: float,
    y2: float,
    color: str = BLUE,
    marker: str = "arr-blue",
    sw: float = 2.4,
    dash: str = "",
    both: bool = False,
) -> str:
    d_attr = f' stroke-dasharray="{dash}"' if dash else ""
    ms = f' marker-start="url(#{marker})"' if both else ""
    return (
        f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
        f'stroke="{color}" stroke-width="{sw:.1f}"{d_attr}{ms} marker-end="url(#{marker})"/>'
    )


def pill(
    cx: float,
    cy: float,
    text: str,
    w: float,
    h: float = 22.0,
    bg: str = "#EEF2FF",
    fg: str = NAVY,
    border: str = "#C7D2FE",
    fs: float = 12.0,
) -> str:
    return (
        f'<rect x="{cx - w / 2:.1f}" y="{cy - h / 2:.1f}" width="{w:.1f}" height="{h:.1f}" '
        f'rx="6" fill="{bg}" stroke="{border}" stroke-width="1.1"/>'
        f'<text x="{cx:.1f}" y="{cy + fs * 0.35:.1f}" text-anchor="middle" '
        f'font-size="{fs:.1f}" font-weight="700" fill="{fg}">{esc(text)}</text>'
    )


def right_angle_mark(
    vx: float,
    vy: float,
    ax: float,
    ay: float,
    bx: float,
    by: float,
    size: float = 8.5,
    color: str = SLATE_600,
    sw: float = 1.4,
) -> str:
    da = math.hypot(ax - vx, ay - vy) or 1.0
    db = math.hypot(bx - vx, by - vy) or 1.0
    ux, uy = (ax - vx) / da * size, (ay - vy) / da * size
    wx, wy = (bx - vx) / db * size, (by - vy) / db * size
    p1 = (vx + ux, vy + uy)
    p2 = (vx + ux + wx, vy + uy + wy)
    p3 = (vx + wx, vy + wy)
    return (
        f'<polyline points="{p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f} {p3[0]:.1f},{p3[1]:.1f}" '
        f'fill="none" stroke="{color}" stroke-width="{sw:.1f}"/>'
    )


def axes_2d(
    ox: float,
    oy: float,
    x1: float,
    x2: float,
    y_top: float,
    y_bot: float,
    xlabel: str = "x",
    ylabel: str = "y",
    olabel: str = "O",
    o_dx: float = -11,
    o_dy: float = 15,
) -> str:
    parts = [
        f'<line x1="{x1:.1f}" y1="{oy:.1f}" x2="{x2:.1f}" y2="{oy:.1f}" stroke="{SLATE_600}" stroke-width="1.8" marker-end="url(#arr-slate)"/>',
        f'<line x1="{ox:.1f}" y1="{y_bot:.1f}" x2="{ox:.1f}" y2="{y_top:.1f}" stroke="{SLATE_600}" stroke-width="1.8" marker-end="url(#arr-slate)"/>',
        f'<text x="{x2 - 2:.1f}" y="{oy + 15:.1f}" text-anchor="end" font-size="12" font-weight="700" font-style="italic" fill="{SLATE_700}">{esc(xlabel)}</text>',
        f'<text x="{ox + 8:.1f}" y="{y_top + 10:.1f}" font-size="12" font-weight="700" font-style="italic" fill="{SLATE_700}">{esc(ylabel)}</text>',
    ]
    if olabel:
        parts.append(
            f'<text x="{ox + o_dx:.1f}" y="{oy + o_dy:.1f}" text-anchor="middle" font-size="11.5" font-weight="700" fill="{SLATE_600}">{esc(olabel)}</text>'
        )
    return "\n  ".join(parts)


def curve_path(
    fn: Callable[[float], float],
    x_min: float,
    x_max: float,
    map_pt: Callable[[float, float], Tuple[float, float]],
    n: int = 100,
    y_bounds: Optional[Tuple[float, float]] = None,
) -> str:
    segments: List[List[Tuple[float, float]]] = []
    cur: List[Tuple[float, float]] = []
    for i in range(n + 1):
        x = x_min + (x_max - x_min) * i / n
        try:
            y = fn(x)
            if not math.isfinite(y):
                raise ValueError
        except Exception:
            if len(cur) >= 2:
                segments.append(cur)
            cur = []
            continue
        if y_bounds is not None and not (y_bounds[0] <= y <= y_bounds[1]):
            if len(cur) >= 2:
                segments.append(cur)
            cur = []
            continue
        cur.append(map_pt(x, y))
    if len(cur) >= 2:
        segments.append(cur)

    d_parts: List[str] = []
    for seg in segments:
        d_parts.append(f"M {seg[0][0]:.1f} {seg[0][1]:.1f}")
        for px, py in seg[1:]:
            d_parts.append(f"L {px:.1f} {py:.1f}")
    return " ".join(d_parts)


def spring_path(x: float, y1: float, y2: float, coils: int = 8, amp: float = 11.0, lead: float = 10.0) -> str:
    """Vertical helical spring zigzag path between y1 and y2."""
    span = (y2 - y1) - 2 * lead
    step = span / (coils * 2)
    pts = [f"M {x:.1f} {y1:.1f}", f"L {x:.1f} {y1 + lead:.1f}"]
    y = y1 + lead
    for i in range(coils * 2):
        dx = amp if i % 2 == 0 else -amp
        y += step
        pts.append(f"L {x + dx:.1f} {y:.1f}")
    pts.append(f"L {x:.1f} {y2 - lead:.1f}")
    pts.append(f"L {x:.1f} {y2:.1f}")
    return " ".join(pts)


def starburst_path(cx: float, cy: float, r_out: float, r_in: float, spikes: int = 10) -> str:
    pts: List[str] = []
    for i in range(spikes * 2):
        ang = -math.pi / 2 + i * math.pi / spikes
        r = r_out if i % 2 == 0 else r_in
        px = cx + r * math.cos(ang)
        py = cy + r * math.sin(ang)
        pts.append(f"{'M' if i == 0 else 'L'} {px:.1f} {py:.1f}")
    pts.append("Z")
    return " ".join(pts)


# ============================================================================
# GRADE 10 DIAGRAMS (9 lessons)
# ============================================================================

def svg_phys_10_do_luong() -> str:
    """1. Sai số đo lường, cách đọc thước kẹp & biển báo an toàn PTN."""
    # Main scale ticks (0..30 mm, 1 mm = 8.5 px, origin x=52)
    main_ticks: List[str] = []
    x0 = 54.0
    mm_px = 9.0
    for mm in range(0, 36):
        tx = x0 + mm * mm_px
        if mm % 10 == 0:
            th = 16
            main_ticks.append(f'<line x1="{tx:.1f}" y1="118" x2="{tx:.1f}" y2="{118 - th}" stroke="{NAVY}" stroke-width="1.6"/>')
            main_ticks.append(f'<text x="{tx:.1f}" y="97" text-anchor="middle" font-size="11" font-weight="700" fill="{NAVY}">{mm // 10}</text>')
        elif mm % 5 == 0:
            main_ticks.append(f'<line x1="{tx:.1f}" y1="118" x2="{tx:.1f}" y2="106" stroke="{SLATE_700}" stroke-width="1.3"/>')
        else:
            main_ticks.append(f'<line x1="{tx:.1f}" y1="118" x2="{tx:.1f}" y2="110" stroke="{SLATE_600}" stroke-width="1"/>')

    # Vernier scale: reading = 12.6 mm (0-mark at 12.6 mm; 10 divisions span 9 mm => 0.9 mm/div)
    v0 = x0 + 12.6 * mm_px
    vernier_ticks: List[str] = []
    for k in range(0, 11):
        vx = v0 + k * 0.9 * mm_px
        col = ORANGE if k == 6 else BLUE
        sw = 2.0 if k == 6 else 1.2
        th = 13 if k in (0, 5, 10, 6) else 9
        vernier_ticks.append(f'<line x1="{vx:.1f}" y1="120" x2="{vx:.1f}" y2="{120 + th}" stroke="{col}" stroke-width="{sw}"/>')
        if k in (0, 5, 6, 10):
            vernier_ticks.append(f'<text x="{vx:.1f}" y="144" text-anchor="middle" font-size="10.5" font-weight="700" fill="{col}">{k}</text>')

    align_x = v0 + 6 * 0.9 * mm_px  # coincides with 18.0 mm on main scale

    body = f'''
  <!-- Top-Left: Vernier Caliper Reading -->
  <rect x="20" y="52" width="438" height="142" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(239, 69, "1. CÁCH ĐỌC THƯỚC KẸP (ĐCNN = 0,1 mm)", 320, 22, "#EFF6FF", BLUE, "#BFDBFE", 11.8)}
  <!-- Main bar -->
  <rect x="42" y="84" width="398" height="34" rx="4" fill="{SLATE_50}" stroke="{SLATE_400}" stroke-width="1.4"/>
  <text x="415" y="97" font-size="10.5" font-weight="700" fill="{SLATE_600}">cm</text>
  {"".join(main_ticks)}
  <!-- Vernier slider -->
  <rect x="{v0 - 12:.1f}" y="120" width="112" height="29" rx="4" fill="#EFF6FF" stroke="{BLUE}" stroke-width="1.5"/>
  {"".join(vernier_ticks)}
  <!-- Highlight alignment at 12.6 mm -->
  <line x1="{v0:.1f}" y1="118" x2="{v0:.1f}" y2="165" stroke="{BLUE}" stroke-width="1.4" stroke-dasharray="3 2"/>
  <line x1="{align_x:.1f}" y1="102" x2="{align_x:.1f}" y2="165" stroke="{ORANGE}" stroke-width="1.8" stroke-dasharray="3 2"/>
  <circle cx="{align_x:.1f}" cy="119" r="5.5" fill="none" stroke="{ORANGE}" stroke-width="2"/>
  <text x="42" y="168" font-size="11.2" font-weight="700" fill="{BLUE}">Vạch 0 qua 12 mm</text>
  <text x="202" y="168" font-size="11.2" font-weight="700" fill="{ORANGE}">Vạch 6 trùng khớp (+0,6 mm)</text>
  <rect x="42" y="174" width="398" height="15" rx="4" fill="#FFF7ED"/>
  <text x="241" y="185" text-anchor="middle" font-size="11.5" font-weight="700" fill="{NAVY}">Kết quả đọc: d = 12 + 6 × 0,1 = 12,6 mm  |  Đồng hồ: Δt_dc = ½ ĐCNN</text>

  <!-- Bottom-Left: Error Calculation Rules -->
  <rect x="20" y="202" width="438" height="144" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(239, 219, "2. QUY TẮC TÍNH SAI SỐ PHÉP ĐO", 270, 22, "#EEF2FF", INDIGO, "#C7D2FE", 11.8)}
  <rect x="30" y="236" width="204" height="50" rx="7" fill="#F8FAFC" stroke="{SLATE_200}"/>
  <text x="132" y="253" text-anchor="middle" font-size="11.5" font-weight="700" fill="{NAVY}">Giá trị trung bình &amp; Tuyệt đối</text>
  <text x="132" y="270" text-anchor="middle" font-size="11.5" font-weight="700" fill="{BLUE}">ΔA = ΔĀ + ΔA_dc</text>
  <text x="132" y="282" text-anchor="middle" font-size="10.5" fill="{SLATE_600}">Ghi kết quả: A = Ā ± ΔA</text>

  <rect x="244" y="236" width="204" height="50" rx="7" fill="#ECFDF5" stroke="#A7F3D0"/>
  <text x="346" y="253" text-anchor="middle" font-size="11.5" font-weight="700" fill="{EMERALD}">Sai số tỉ đối (độ chính xác)</text>
  <text x="346" y="271" text-anchor="middle" font-size="12" font-weight="700" fill="{NAVY}">δA = (ΔA / Ā) × 100%</text>
  <text x="346" y="282" text-anchor="middle" font-size="10.5" fill="{SLATE_600}">δA càng nhỏ ⇒ phép đo càng chính xác</text>

  <rect x="30" y="292" width="418" height="46" rx="7" fill="#FFF7ED" stroke="#FED7AA"/>
  <text x="239" y="309" text-anchor="middle" font-size="11.5" font-weight="700" fill="{ORANGE}">Phép đo gián tiếp (F phụ thuộc X, Y):</text>
  <text x="132" y="328" text-anchor="middle" font-size="11.5" font-weight="700" fill="{SLATE_900}">F = X ± Y  ⇒  ΔF = ΔX + ΔY</text>
  <line x1="239" y1="314" x2="239" y2="334" stroke="#FDBA74" stroke-width="1.4"/>
  <text x="346" y="328" text-anchor="middle" font-size="11.5" font-weight="700" fill="{SLATE_900}">F = X·Y / Z  ⇒  δF = δX + δY + δZ</text>

  <!-- Right Panel: Lab Safety Signs -->
  <rect x="468" y="52" width="272" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(604, 69, "3. BIỂN BÁO AN TOÀN PTN", 218, 22, "#FEF2F2", ROSE, "#FECDD3", 11.8)}

  <!-- Sign 1: High Voltage -->
  <rect x="480" y="90" width="118" height="96" rx="8" fill="#FFFBEB" stroke="#FDE68A"/>
  <polygon points="539,98 508,150 570,150" fill="#FACC15" stroke="{SLATE_900}" stroke-width="2.4" stroke-linejoin="round"/>
  <polygon points="542,112 530,130 540,130 534,146 550,126 540,126" fill="{SLATE_900}"/>
  <text x="539" y="166" text-anchor="middle" font-size="11" font-weight="700" fill="{SLATE_900}">Nguy hiểm Điện</text>
  <text x="539" y="180" text-anchor="middle" font-size="10" fill="{SLATE_600}">Ngắt nguồn trước lắp</text>

  <!-- Sign 2: Laser Radiation -->
  <rect x="610" y="90" width="118" height="96" rx="8" fill="#FFFBEB" stroke="#FDE68A"/>
  <polygon points="669,98 638,150 700,150" fill="#FACC15" stroke="{SLATE_900}" stroke-width="2.4" stroke-linejoin="round"/>
  <circle cx="662" cy="134" r="4.5" fill="{SLATE_900}"/>
  <line x1="662" y1="134" x2="688" y2="134" stroke="{ROSE}" stroke-width="2.2"/>
  <g stroke="{SLATE_900}" stroke-width="1.4">
    <line x1="662" y1="123" x2="662" y2="145"/><line x1="652" y1="128" x2="672" y2="140"/>
    <line x1="652" y1="140" x2="672" y2="128"/>
  </g>
  <text x="669" y="166" text-anchor="middle" font-size="11" font-weight="700" fill="{SLATE_900}">Cảnh báo Tia Laser</text>
  <text x="669" y="180" text-anchor="middle" font-size="10" fill="{SLATE_600}">Không chiếu vào mắt</text>

  <!-- Sign 3: High Temp / Flammable -->
  <rect x="480" y="196" width="118" height="96" rx="8" fill="#FFF7ED" stroke="#FED7AA"/>
  <polygon points="539,204 508,256 570,256" fill="#FACC15" stroke="{SLATE_900}" stroke-width="2.4" stroke-linejoin="round"/>
  <path d="M 539 218 C 546 227, 550 236, 546 247 C 543 252, 535 252, 532 247 C 528 238, 534 228, 539 218 Z" fill="{ORANGE}"/>
  <path d="M 539 231 C 542 236, 544 242, 541 247 C 538 249, 536 246, 536 242 C 536 237, 538 234, 539 231 Z" fill="#FEF08A"/>
  <text x="539" y="272" text-anchor="middle" font-size="11" font-weight="700" fill="{SLATE_900}">Nhiệt cao / Dễ cháy</text>
  <text x="539" y="286" text-anchor="middle" font-size="10" fill="{SLATE_600}">Dùng kẹp cách nhiệt</text>

  <!-- Sign 4: Prohibition / Wet Hand -->
  <rect x="610" y="196" width="118" height="96" rx="8" fill="#FEF2F2" stroke="#FECDD3"/>
  <circle cx="669" cy="233" r="24" fill="#FFFFFF" stroke="{ROSE}" stroke-width="4"/>
  <line x1="652" y1="216" x2="686" y2="250" stroke="{ROSE}" stroke-width="3.6"/>
  <path d="M 669 217 C 674 226, 678 232, 678 237 A 9 9 0 1 1 660 237 C 660 232, 664 226, 669 217 Z" fill="{BLUE}" fill-opacity="0.75"/>
  <text x="669" y="272" text-anchor="middle" font-size="11" font-weight="700" fill="{ROSE}">Cấm tiếp xúc nước</text>
  <text x="669" y="286" text-anchor="middle" font-size="10" fill="{SLATE_600}">Tránh chập điện PTN</text>

  <!-- Safety reminder footer inside panel -->
  <rect x="480" y="300" width="248" height="36" rx="7" fill="#EFF6FF" stroke="#BFDBFE"/>
  <text x="604" y="316" text-anchor="middle" font-size="11" font-weight="700" fill="{NAVY}">Quy tắc vàng: Mặc đồ bảo hộ · Kiểm tra mạch</text>
  <text x="604" y="330" text-anchor="middle" font-size="10.5" fill="{SLATE_700}">ΔA làm tròn tối đa 2 chữ số có nghĩa</text>
'''
    return wrap_svg(
        10,
        "SAI SỐ ĐO LƯỜNG, ĐỌC THƯỚC KẸP & AN TOÀN PHÒNG THÍ NGHIỆM",
        body,
        "A = Ā ± ΔA   |   ΔA = ΔĀ + ΔA_dc   |   δA = (ΔA / Ā)·100%   |   Tích/Thương: δF = Σδ thành phần",
    )


def svg_phys_10_kntt_1() -> str:
    """2. Đồ thị d-t, v-t và sự rơi tự do."""
    # Panel 1: d-t graph (ox=46, oy=264)
    p1_ox, p1_oy = 46.0, 264.0
    para_dt = curve_path(lambda t: 0.16 * t * t, 0.0, 10.0, lambda t, d: (p1_ox + t * 17.5, p1_oy - d * 9.5), n=50)

    # Panel 2: v-t graph (ox=294, oy=264)
    p2_ox, p2_oy = 294.0, 264.0

    # Panel 3: Free fall stroboscopic balls
    # t=0 -> y=104; h = 1/2 g t^2, max at t=3s => h=45m maps to 176 px (scale = 3.91 px/m)
    ff_x = 562.0
    ff_y0 = 104.0
    ff_scale = 176.0 / 45.0
    ff_pts = [
        (0, 0, 0),
        (1, 5, 10),
        (2, 20, 20),
        (3, 45, 30),
    ]
    ff_elems: List[str] = []
    for t, h, v in ff_pts:
        cy = ff_y0 + h * ff_scale
        ff_elems.append(f'<line x1="538" y1="{cy:.1f}" x2="{ff_x:.1f}" y2="{cy:.1f}" stroke="{SLATE_300}" stroke-width="1" stroke-dasharray="3 2"/>')
        if v > 0:
            v_len = 14 + v * 0.75
            ff_elems.append(arrow(ff_x, cy + 7, ff_x, cy + 7 + v_len, ROSE, "arr-rose", 2.0))
        ff_elems.append(f'<circle cx="{ff_x:.1f}" cy="{cy:.1f}" r="7.5" fill="{ORANGE}" stroke="#FFFFFF" stroke-width="1.5"/>')
        lbl = f"t={t}s: h={h}m, v={v}m/s" if t > 0 else "t=0: v₀=0, h=0"
        ff_elems.append(f'<text x="582" y="{cy + 4:.1f}" font-size="11" font-weight="700" fill="{NAVY}">{lbl}</text>')

    body = f'''
  <!-- Panel 1: d-t graph -->
  <rect x="20" y="52" width="234" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(137, 70, "1. ĐỒ THỊ ĐỘ DỊCH CHUYỂN d–t", 214, 22, "#EFF6FF", BLUE, "#BFDBFE", 11.4)}
  {axes_2d(p1_ox, p1_oy, 36, 240, 96, 282, "t (s)", "d (m)", "O")}
  <!-- Uniform motion -->
  <line x1="46" y1="264" x2="216" y2="144" stroke="{BLUE}" stroke-width="2.8"/>
  <!-- Slope triangle -->
  <polyline points="114,216 174,216 174,174" fill="none" stroke="{BLUE}" stroke-width="1.5" stroke-dasharray="4 3"/>
  <text x="144" y="230" text-anchor="middle" font-size="10.8" font-weight="700" fill="{BLUE}">Δt</text>
  <text x="186" y="199" font-size="10.8" font-weight="700" fill="{BLUE}">Δd</text>
  <text x="192" y="138" font-size="11" font-weight="700" fill="{BLUE}">Thẳng đều</text>
  <!-- Accelerated parabola -->
  <path d="{para_dt}" fill="none" stroke="{ORANGE}" stroke-width="2.6"/>
  <text x="132" y="114" font-size="11" font-weight="700" fill="{ORANGE}">Nhanh dần đều</text>
  <!-- Rest (horizontal) -->
  <line x1="46" y1="184" x2="112" y2="184" stroke="{SLATE_500}" stroke-width="2.2" stroke-dasharray="5 3"/>
  <text x="79" y="177" text-anchor="middle" font-size="10.5" font-weight="700" fill="{SLATE_600}">Đứng yên</text>
  <!-- Reverse motion -->
  <line x1="158" y1="264" x2="226" y2="292" stroke="{ROSE}" stroke-width="2.2" stroke-dasharray="5 3"/>
  <text x="192" y="295" text-anchor="middle" font-size="10.5" font-weight="700" fill="{ROSE}">Ngược chiều (v&lt;0)</text>
  <rect x="30" y="306" width="214" height="32" rx="6" fill="#EFF6FF"/>
  <text x="137" y="326" text-anchor="middle" font-size="11.5" font-weight="700" fill="{NAVY}">Độ dốc đồ thị d–t = Vận tốc v</text>

  <!-- Panel 2: v-t graph -->
  <rect x="266" y="52" width="238" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(385, 70, "2. ĐỒ THỊ VẬN TỐC v–t", 204, 22, "#EEF2FF", INDIGO, "#C7D2FE", 11.4)}
  {axes_2d(p2_ox, p2_oy, 282, 490, 96, 282, "t (s)", "v (m/s)", "O")}
  <!-- Shaded area under accelerating motion -->
  <polygon points="294,264 294,214 426,128 426,264" fill="url(#grad-indigo)"/>
  <line x1="426" y1="128" x2="426" y2="264" stroke="{INDIGO}" stroke-width="1.4" stroke-dasharray="4 3"/>
  <!-- Accelerated line -->
  <line x1="294" y1="214" x2="462" y2="105" stroke="{INDIGO}" stroke-width="2.8"/>
  <text x="282" y="218" text-anchor="end" font-size="11" font-weight="700" fill="{INDIGO}">v₀</text>
  <text x="385" y="114" font-size="11" font-weight="700" fill="{INDIGO}">Nhanh dần (a &gt; 0)</text>
  <!-- Constant velocity -->
  <line x1="294" y1="176" x2="468" y2="176" stroke="{EMERALD}" stroke-width="2.4" stroke-dasharray="6 3"/>
  <text x="456" y="169" text-anchor="end" font-size="10.8" font-weight="700" fill="{EMERALD}">Đều (a = 0)</text>
  <!-- Decelerating -->
  <line x1="294" y1="142" x2="474" y2="264" stroke="{ROSE}" stroke-width="2.5"/>
  <text x="492" y="232" text-anchor="end" font-size="10.2" font-weight="700" fill="{ROSE}">Chậm dần (a &lt; 0)</text>
  <!-- Area label -->
  <rect x="300" y="218" width="88" height="32" rx="5" fill="#FFFFFF" fill-opacity="0.92" stroke="#C7D2FE"/>
  <text x="344" y="232" text-anchor="middle" font-size="10.2" font-weight="700" fill="{INDIGO}">Diện tích S</text>
  <text x="344" y="245" text-anchor="middle" font-size="10.2" font-weight="700" fill="{NAVY}">= Độ dịch d</text>
  <rect x="276" y="306" width="218" height="32" rx="6" fill="#EEF2FF"/>
  <text x="385" y="326" text-anchor="middle" font-size="11.5" font-weight="700" fill="{NAVY}">Độ dốc = a  |  Diện tích = d</text>

  <!-- Panel 3: Free Fall -->
  <rect x="516" y="52" width="224" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(628, 70, "3. RƠI TỰ DO (g ≈ 10 m/s²)", 204, 22, "#FFF7ED", ORANGE, "#FED7AA", 11.4)}
  <!-- Release ceiling -->
  <rect x="530" y="92" width="66" height="8" fill="url(#hatch-slate)" stroke="{SLATE_600}" stroke-width="1.2"/>
  <line x1="{ff_x:.1f}" y1="100" x2="{ff_x:.1f}" y2="296" stroke="{SLATE_400}" stroke-width="1.5" stroke-dasharray="4 3"/>
  <!-- Gravity indicator -->
  {arrow(536, 134, 536, 178, BLUE, "arr-blue", 2.4)}
  <text x="530" y="160" text-anchor="end" font-size="12" font-weight="700" font-style="italic" fill="{BLUE}">g</text>
  {"".join(ff_elems)}
  <rect x="526" y="306" width="204" height="32" rx="6" fill="#FFF7ED"/>
  <text x="628" y="326" text-anchor="middle" font-size="11.5" font-weight="700" fill="{NAVY}">h = ½gt² · v = gt = √(2gh)</text>
'''
    return wrap_svg(
        10,
        "ĐỒ THỊ CHUYỂN ĐỘNG (d–t, v–t) & SỰ RƠI TỰ DO",
        body,
        "v = v₀ + a·t   |   d = v₀t + ½at²   |   v² − v₀² = 2a·d   |   Rơi tự do: s tỉ lệ 1 : 3 : 5",
    )


def svg_phys_10_kntt_2() -> str:
    """3. Quỹ đạo parabol ném ngang & ném xiên."""
    # Left Panel: Horizontal projectile (launch at (72, 118), ground at y=282)
    hx0, hy0, h_gnd = 72.0, 118.0, 282.0
    h_span_x = 220.0
    h_drop = h_gnd - hy0  # 164 px
    horiz_path = curve_path(
        lambda u: u * u,
        0.0,
        1.0,
        lambda u, y_norm: (hx0 + u * h_span_x, hy0 + y_norm * h_drop),
        n=60,
    )
    # Mid point u=0.55
    hm_x = hx0 + 0.55 * h_span_x
    hm_y = hy0 + (0.55 ** 2) * h_drop

    # Right Panel: Oblique projectile (origin (388, 276), L=296, H=142)
    ox, oy = 388.0, 276.0
    L_px = 296.0
    H_px = 142.0
    ideal_path = curve_path(
        lambda u: 4.0 * u * (1.0 - u),
        0.0,
        1.0,
        lambda u, y_norm: (ox + u * L_px, oy - y_norm * H_px),
        n=80,
    )
    # Air drag asymmetric curve (shorter range 0.78 L, lower apex 0.80 H)
    drag_path = curve_path(
        lambda u: 4.0 * u * (1.0 - u) * (1.0 - 0.28 * u),
        0.0,
        1.0,
        lambda u, y_norm: (ox + u * L_px * 0.78, oy - y_norm * H_px * 0.88),
        n=70,
    )
    # Descending point on ideal curve at u=0.75
    dp_u = 0.75
    dp_x = ox + dp_u * L_px
    dp_y = oy - 4.0 * dp_u * (1.0 - dp_u) * H_px

    body = f'''
  <!-- Left Panel: Horizontal Projectile -->
  <rect x="20" y="52" width="318" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(179, 70, "1. CHUYỂN ĐỘNG NÉM NGANG", 216, 22, "#EFF6FF", BLUE, "#BFDBFE", 11.8)}
  <!-- Cliff & Ground -->
  <rect x="34" y="118" width="38" height="164" fill="url(#hatch-slate)" stroke="{SLATE_600}" stroke-width="1.5"/>
  <line x1="32" y1="{h_gnd:.1f}" x2="324" y2="{h_gnd:.1f}" stroke="{SLATE_700}" stroke-width="2.2"/>
  <!-- Height h dimension -->
  {arrow(52, 122, 52, 278, INDIGO, "arr-indigo", 1.8, both=True)}
  <rect x="41" y="188" width="22" height="18" rx="4" fill="#FFFFFF"/>
  <text x="52" y="201" text-anchor="middle" font-size="12" font-weight="700" font-style="italic" fill="{INDIGO}">h</text>
  <!-- Parabola -->
  <path d="{horiz_path}" fill="none" stroke="{BLUE}" stroke-width="3"/>
  <!-- Launch v0 -->
  {arrow(hx0, hy0, hx0 + 62, hy0, EMERALD, "arr-emerald", 2.8)}
  <text x="{hx0 + 38:.1f}" y="{hy0 - 8:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{EMERALD}">v₀</text>
  {dot(hx0, hy0, ORANGE, 5.5)}
  <!-- Midpoint vector decomposition -->
  <line x1="{hm_x + 48:.1f}" y1="{hm_y:.1f}" x2="{hm_x + 48:.1f}" y2="{hm_y + 42:.1f}" stroke="{SLATE_400}" stroke-width="1.2" stroke-dasharray="3 2"/>
  <line x1="{hm_x:.1f}" y1="{hm_y + 42:.1f}" x2="{hm_x + 48:.1f}" y2="{hm_y + 42:.1f}" stroke="{SLATE_400}" stroke-width="1.2" stroke-dasharray="3 2"/>
  {arrow(hm_x, hm_y, hm_x + 48, hm_y, EMERALD, "arr-emerald", 2.3)}
  {arrow(hm_x, hm_y, hm_x, hm_y + 42, ROSE, "arr-rose", 2.3)}
  {arrow(hm_x, hm_y, hm_x + 48, hm_y + 42, NAVY, "arr-navy", 2.5)}
  {dot(hm_x, hm_y, ORANGE, 5.0)}
  <text x="{hm_x + 54:.1f}" y="{hm_y + 4:.1f}" font-size="11.5" font-weight="700" fill="{EMERALD}">vₓ = v₀</text>
  <text x="{hm_x - 6:.1f}" y="{hm_y + 38:.1f}" text-anchor="end" font-size="11.5" font-weight="700" fill="{ROSE}">vᵧ = gt</text>
  <text x="{hm_x + 54:.1f}" y="{hm_y + 46:.1f}" font-size="11.5" font-weight="700" fill="{NAVY}">v</text>
  <!-- Landing & Range L -->
  {dot(hx0 + h_span_x, h_gnd, BLUE, 4.5)}
  {arrow(hx0 + 2, 296, hx0 + h_span_x - 2, 296, ORANGE, "arr-orange", 1.8, both=True)}
  <text x="{hx0 + h_span_x / 2:.1f}" y="312" text-anchor="middle" font-size="11.8" font-weight="700" fill="{ORANGE}">Tầm xa L = v₀√(2h/g)</text>
  <text x="179" y="335" text-anchor="middle" font-size="11.5" font-weight="700" fill="{SLATE_700}">x = v₀t   ·   y = ½gt²   ·   t = √(2h/g)</text>

  <!-- Right Panel: Oblique Projectile -->
  <rect x="350" y="52" width="390" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(545, 70, "2. CHUYỂN ĐỘNG NÉM XIÊN (GÓC α)", 260, 22, "#FFF7ED", ORANGE, "#FED7AA", 11.8)}
  {axes_2d(ox, oy, 368, 720, 96, 292, "x", "y", "O")}
  <!-- Air drag dashed curve -->
  <path d="{drag_path}" fill="none" stroke="{SLATE_400}" stroke-width="2.2" stroke-dasharray="6 4"/>
  <!-- Ideal parabola -->
  <path d="{ideal_path}" fill="none" stroke="{BLUE}" stroke-width="3.2"/>
  <!-- Launch v0 and components -->
  <line x1="{ox + 52:.1f}" y1="{oy:.1f}" x2="{ox + 52:.1f}" y2="{oy - 54:.1f}" stroke="{SLATE_400}" stroke-width="1.2" stroke-dasharray="3 2"/>
  <line x1="{ox:.1f}" y1="{oy - 54:.1f}" x2="{ox + 52:.1f}" y2="{oy - 54:.1f}" stroke="{SLATE_400}" stroke-width="1.2" stroke-dasharray="3 2"/>
  {arrow(ox, oy, ox + 52, oy, EMERALD, "arr-emerald", 2.2)}
  {arrow(ox, oy, ox, oy - 54, ROSE, "arr-rose", 2.2)}
  {arrow(ox, oy, ox + 52, oy - 54, ORANGE, "arr-orange", 2.8)}
  <path d="M {ox + 26:.1f} {oy:.1f} A 26 26 0 0 0 {ox + 18:.1f} {oy - 19:.1f}" fill="none" stroke="{ORANGE}" stroke-width="1.8"/>
  <text x="{ox + 30:.1f}" y="{oy - 8:.1f}" font-size="11.5" font-weight="700" fill="{ORANGE}">α</text>
  <text x="{ox + 42:.1f}" y="{oy - 58:.1f}" font-size="11.8" font-weight="700" fill="{ORANGE}">v₀</text>
  <text x="{ox + 6:.1f}" y="{oy - 60:.1f}" font-size="10.5" font-weight="700" fill="{ROSE}">v₀sinα</text>
  <!-- Apex H -->
  <line x1="{ox + L_px / 2:.1f}" y1="{oy - H_px:.1f}" x2="{ox + L_px / 2:.1f}" y2="{oy:.1f}" stroke="{INDIGO}" stroke-width="1.7" stroke-dasharray="5 3"/>
  {arrow(ox + L_px / 2, oy - H_px, ox + L_px / 2 + 52, oy - H_px, EMERALD, "arr-emerald", 2.4)}
  {dot(ox + L_px / 2, oy - H_px, ORANGE, 5.2)}
  <text x="{ox + L_px / 2 + 56:.1f}" y="{oy - H_px + 4:.1f}" font-size="11.2" font-weight="700" fill="{EMERALD}">v = v₀cosα (vᵧ = 0)</text>
  <text x="{ox + L_px / 2 + 6:.1f}" y="{oy - H_px / 2 + 4:.1f}" font-size="12" font-weight="700" fill="{INDIGO}">H_max</text>
  <!-- Descending point vectors -->
  {arrow(dp_x, dp_y, dp_x + 42, dp_y, EMERALD, "arr-emerald", 2.1)}
  {arrow(dp_x, dp_y, dp_x, dp_y + 36, ROSE, "arr-rose", 2.1)}
  {arrow(dp_x, dp_y, dp_x + 42, dp_y + 36, NAVY, "arr-navy", 2.3)}
  {dot(dp_x, dp_y, ORANGE, 4.5)}
  <text x="{dp_x + 46:.1f}" y="{dp_y + 4:.1f}" font-size="10.8" font-weight="700" fill="{EMERALD}">vₓ</text>
  <text x="{dp_x + 46:.1f}" y="{dp_y + 40:.1f}" font-size="10.8" font-weight="700" fill="{NAVY}">v</text>
  <!-- Legend -->
  <text x="582" y="106" font-size="10.8" font-weight="700" fill="{BLUE}">── Không cản (Parabol)</text>
  <text x="582" y="121" font-size="10.8" font-weight="700" fill="{SLATE_500}">- - Có lực cản không khí</text>
  <!-- Range L dimension -->
  {dot(ox + L_px, oy, BLUE, 4.5)}
  {arrow(ox + 2, 298, ox + L_px - 2, 298, ORANGE, "arr-orange", 1.8, both=True)}
  <text x="{ox + L_px / 2:.1f}" y="314" text-anchor="middle" font-size="11.8" font-weight="700" fill="{ORANGE}">Tầm xa L = v₀²sin(2α)/g   (L_max khi α = 45°)</text>
  <text x="545" y="335" text-anchor="middle" font-size="11.5" font-weight="700" fill="{INDIGO}">Độ cao cực đại: H = v₀²sin²α / (2g)   ·   t_bay = 2v₀sinα / g</text>
'''
    return wrap_svg(
        10,
        "CHUYỂN ĐỘNG NÉM NGANG & NÉM XIÊN — QUỸ ĐẠO PARABOL",
        body,
        "Độc lập 2 phương: Ox thẳng đều (vₓ = v₀cosα)   |   Oy biến đổi đều (aᵧ = −g)   |   Quỹ đạo: Parabol",
    )


def svg_phys_10_kntt_3() -> str:
    """4. Phân tích lực trên mặt phẳng nghiêng & 3 Định luật Newton."""
    # Exact inclined plane geometry: wedge base (54, 296) to (412, 296), height at left x=54
    alpha = math.radians(27.0)
    ca, sa = math.cos(alpha), math.sin(alpha)
    base_y = 296.0
    x_right = 408.0
    x_left = 58.0
    w_len = x_right - x_left  # 350
    top_y = base_y - w_len * math.tan(alpha)  # ~117.7

    # Block center at s_frac along slope from top-left
    s_total = w_len / ca
    s_mid = s_total * 0.44
    # Point on slope surface
    sx = x_left + s_mid * ca
    sy = top_y + s_mid * sa
    # Unit vector down-slope: (ca, sa); outward normal: (sa, -ca)
    bw, bh = 54.0, 34.0
    cx = sx + (bh / 2.0) * sa
    cy = sy - (bh / 2.0) * ca

    # Block corners
    def blk_pt(u: float, v: float) -> Tuple[float, float]:
        return (cx + u * ca + v * sa, cy + u * sa - v * ca)

    corners = [
        blk_pt(-bw / 2, -bh / 2),
        blk_pt(bw / 2, -bh / 2),
        blk_pt(bw / 2, bh / 2),
        blk_pt(-bw / 2, bh / 2),
    ]
    blk_poly = " ".join(f"{px:.1f},{py:.1f}" for px, py in corners)

    # Forces from center (cx, cy)
    P_len = 104.0
    Px_len = P_len * sa  # ~47.2
    Py_len = P_len * ca  # ~92.7
    N_len = Py_len
    Fms_len = 46.0

    # Endpoints
    p_end = (cx, cy + P_len)
    px_end = (cx + Px_len * ca, cy + Px_len * sa)
    py_end = (cx - Py_len * sa, cy + Py_len * ca)
    n_end = (cx + N_len * sa, cy - N_len * ca)
    fms_end = (cx - Fms_len * ca, cy - Fms_len * sa)

    # Angle arc at wedge right corner (x_right, base_y)
    arc_r = 46.0
    arc_x1 = x_right - arc_r
    arc_y1 = base_y
    arc_x2 = x_right - arc_r * ca
    arc_y2 = base_y - arc_r * sa

    # Angle arc between P and Py
    pa_r = 28.0
    pa_x1 = cx
    pa_y1 = cy + pa_r
    pa_x2 = cx - pa_r * sa
    pa_y2 = cy + pa_r * ca

    body = f'''
  <!-- Left Panel: Inclined Plane Free-Body Diagram -->
  <rect x="20" y="52" width="424" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(232, 70, "1. PHÂN TÍCH LỰC TRÊN MẶT PHẲNG NGHIÊNG", 326, 22, "#EFF6FF", BLUE, "#BFDBFE", 11.6)}
  <!-- Wedge -->
  <polygon points="{x_left:.1f},{top_y:.1f} {x_left:.1f},{base_y:.1f} {x_right:.1f},{base_y:.1f}" fill="{SLATE_100}" stroke="{SLATE_600}" stroke-width="2"/>
  <line x1="36" y1="{base_y:.1f}" x2="428" y2="{base_y:.1f}" stroke="{SLATE_700}" stroke-width="2.2"/>
  <!-- Angle alpha at base -->
  <path d="M {arc_x1:.1f} {arc_y1:.1f} A {arc_r:.1f} {arc_r:.1f} 0 0 1 {arc_x2:.1f} {arc_y2:.1f}" fill="none" stroke="{INDIGO}" stroke-width="2"/>
  <text x="{x_right - 60:.1f}" y="{base_y - 10:.1f}" font-size="13" font-weight="700" fill="{INDIGO}">α</text>

  <!-- Local axes Ox (down slope) & Oy (outward normal) -->
  <line x1="{cx - 95 * ca:.1f}" y1="{cy - 95 * sa:.1f}" x2="{cx + 128 * ca:.1f}" y2="{cy + 128 * sa:.1f}" stroke="{SLATE_400}" stroke-width="1.3" stroke-dasharray="5 3" marker-end="url(#arr-slate)"/>
  <text x="{cx + 132 * ca:.1f}" y="{cy + 132 * sa + 4:.1f}" font-size="11.5" font-weight="700" font-style="italic" fill="{SLATE_600}">Ox</text>
  <line x1="{cx - 102 * sa:.1f}" y1="{cy + 102 * ca:.1f}" x2="{cx + 88 * sa:.1f}" y2="{cy - 88 * ca:.1f}" stroke="{SLATE_400}" stroke-width="1.3" stroke-dasharray="5 3" marker-end="url(#arr-slate)"/>
  <text x="{cx + 84 * sa - 10:.1f}" y="{cy - 84 * ca + 2:.1f}" text-anchor="end" font-size="11.5" font-weight="700" font-style="italic" fill="{SLATE_600}">Oy</text>

  <!-- Block m -->
  <polygon points="{blk_poly}" fill="#DBEAFE" stroke="{BLUE}" stroke-width="2.2"/>
  <text x="{cx + 12:.1f}" y="{cy - 2:.1f}" font-size="12" font-weight="700" fill="{NAVY}">m</text>

  <!-- Dashed rectangle decomposing P into Px and Py -->
  <line x1="{p_end[0]:.1f}" y1="{p_end[1]:.1f}" x2="{px_end[0]:.1f}" y2="{px_end[1]:.1f}" stroke="{SLATE_400}" stroke-width="1.3" stroke-dasharray="4 3"/>
  <line x1="{p_end[0]:.1f}" y1="{p_end[1]:.1f}" x2="{py_end[0]:.1f}" y2="{py_end[1]:.1f}" stroke="{SLATE_400}" stroke-width="1.3" stroke-dasharray="4 3"/>
  {right_angle_mark(py_end[0], py_end[1], cx, cy, p_end[0], p_end[1], 7.5, SLATE_500, 1.2)}
  {right_angle_mark(sx, sy, sx + 25 * ca, sy + 25 * sa, n_end[0], n_end[1], 7.5, EMERALD, 1.3)}

  <!-- Angle alpha between P and Py -->
  <path d="M {pa_x1:.1f} {pa_y1:.1f} A {pa_r:.1f} {pa_r:.1f} 0 0 1 {pa_x2:.1f} {pa_y2:.1f}" fill="none" stroke="{INDIGO}" stroke-width="1.8"/>
  <text x="{cx - 10:.1f}" y="{cy + 40:.1f}" text-anchor="middle" font-size="11.5" font-weight="700" fill="{INDIGO}">α</text>

  <!-- Force Vectors -->
  {arrow(cx, cy, n_end[0], n_end[1], EMERALD, "arr-emerald", 2.8)}
  {arrow(cx, cy, p_end[0], p_end[1], VIOLET, "arr-violet", 3.0)}
  {arrow(cx, cy, px_end[0], px_end[1], ORANGE, "arr-orange", 2.6)}
  {arrow(cx, cy, py_end[0], py_end[1], BLUE, "arr-blue", 2.6)}
  {arrow(cx, cy, fms_end[0], fms_end[1], ROSE, "arr-rose", 2.6)}
  {dot(cx, cy, NAVY, 4.0)}

  <!-- Acceleration indicator above slope -->
  {arrow(318, 186, 368, 211, ORANGE, "arr-orange", 2.2)}
  <text x="352" y="191" font-size="12" font-weight="700" font-style="italic" fill="{ORANGE}">a (trượt xuống)</text>

  <!-- Labels for forces -->
  <text x="{n_end[0] + 10:.1f}" y="{n_end[1] + 14:.1f}" font-size="12.5" font-weight="700" fill="{EMERALD}">N = P cosα</text>
  <text x="{fms_end[0] - 8:.1f}" y="{fms_end[1] - 6:.1f}" text-anchor="end" font-size="12" font-weight="700" fill="{ROSE}">F_ms = μN</text>
  <text x="{px_end[0] + 10:.1f}" y="{px_end[1] + 12:.1f}" font-size="12" font-weight="700" fill="{ORANGE}">Pₓ = P sinα</text>
  <text x="{py_end[0] - 10:.1f}" y="{py_end[1] + 4:.1f}" text-anchor="end" font-size="12" font-weight="700" fill="{BLUE}">Pᵧ = P cosα</text>
  <text x="{p_end[0] + 8:.1f}" y="{p_end[1] + 4:.1f}" font-size="12.5" font-weight="700" fill="{VIOLET}">P = mg</text>

  <!-- Bottom formula bar inside left panel -->
  <rect x="30" y="308" width="404" height="30" rx="6" fill="#EEF2FF"/>
  <text x="232" y="328" text-anchor="middle" font-size="11.8" font-weight="700" fill="{NAVY}">Chiếu Ox: P sinα − F_ms = m·a   ⇒   a = g(sinα − μ cosα)</text>

  <!-- Right Panel: 3 Newton's Laws -->
  <rect x="456" y="52" width="284" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(598, 70, "2. BA ĐỊNH LUẬT NEWTON", 216, 22, "#FFF7ED", ORANGE, "#FED7AA", 11.8)}

  <!-- Law 1 -->
  <rect x="468" y="92" width="260" height="72" rx="8" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.4"/>
  <text x="480" y="112" font-size="12" font-weight="700" fill="{BLUE}">Định luật I (Quán tính)</text>
  <text x="598" y="134" text-anchor="middle" font-size="13.5" font-weight="700" fill="{NAVY}">ΣF = 0  ⇔  v = const</text>
  <text x="598" y="154" text-anchor="middle" font-size="11" fill="{SLATE_700}">Đứng yên hoặc chuyển động thẳng đều</text>

  <!-- Law 2 -->
  <rect x="468" y="174" width="260" height="76" rx="8" fill="#FFF7ED" stroke="#FED7AA" stroke-width="1.4"/>
  <text x="480" y="194" font-size="12" font-weight="700" fill="{ORANGE}">Định luật II (Động lực học)</text>
  <text x="598" y="218" text-anchor="middle" font-size="14.5" font-weight="700" fill="{NAVY}">a = F_hl / m   (F_hl = m·a)</text>
  <text x="598" y="239" text-anchor="middle" font-size="11" fill="{SLATE_700}">a cùng hướng F_hl · m đặc trưng quán tính</text>

  <!-- Law 3 -->
  <rect x="468" y="260" width="260" height="76" rx="8" fill="#ECFDF5" stroke="#A7F3D0" stroke-width="1.4"/>
  <text x="480" y="279" font-size="12" font-weight="700" fill="{EMERALD}">Định luật III (Tương tác)</text>
  <!-- Mini action-reaction graphic -->
  <circle cx="536" cy="304" r="11" fill="{BLUE}"/><text x="536" y="308" text-anchor="middle" font-size="11" font-weight="700" fill="#FFFFFF">A</text>
  <circle cx="660" cy="304" r="11" fill="{ROSE}"/><text x="660" y="308" text-anchor="middle" font-size="11" font-weight="700" fill="#FFFFFF">B</text>
  {arrow(525, 304, 488, 304, ROSE, "arr-rose", 2.2)}
  {arrow(671, 304, 708, 304, BLUE, "arr-blue", 2.2)}
  <text x="598" y="308" text-anchor="middle" font-size="12.5" font-weight="700" fill="{NAVY}">F_AB = −F_BA</text>
  <text x="598" y="328" text-anchor="middle" font-size="10.8" fill="{SLATE_700}">Đặt vào 2 vật khác nhau → KHÔNG triệt tiêu</text>
'''
    return wrap_svg(
        10,
        "PHÂN TÍCH LỰC MẶT PHẲNG NGHIÊNG & BA ĐỊNH LUẬT NEWTON",
        body,
        "ΣF = m·a   |   Ma sát trượt: F_ms = μ·N   |   Trên dốc nghiêng góc α: N = mg cosα, Pₓ = mg sinα",
    )


def svg_phys_10_cd_2() -> str:
    """5. Quy tắc hình bình hành tổng hợp lực, cân bằng vật rắn & Moment lực M = F·d."""
    # Left Panel: Parallelogram of forces from O = (128, 224)
    ox, oy = 128.0, 224.0
    # F1 horizontal-ish (140, -16), F2 upward-right (56, -104)
    f1x, f1y = 136.0, -16.0
    f2x, f2y = 58.0, -104.0
    fx, fy = f1x + f2x, f1y + f2y  # (194, -120)
    # Equilibrant F3 = -0.46 * F (scaled slightly to fit left margin nicely)
    f3x, f3y = -76.0, 47.0

    # Angle arc between F1 and F2
    a1 = math.atan2(f1y, f1x)
    a2 = math.atan2(f2y, f2x)
    r_arc = 36.0
    ax1, ay1 = ox + r_arc * math.cos(a1), oy + r_arc * math.sin(a1)
    ax2, ay2 = ox + r_arc * math.cos(a2), oy + r_arc * math.sin(a2)

    # Right Panel: Rigid lever pivoted at O = (534, 184)
    # Bar horizontal from x=418 to x=678
    piv_x, piv_y = 534.0, 184.0
    # Right force F1 applied at A=(666, 184) at angle 55 deg downward-right
    ax, ay = 666.0, 184.0
    theta = math.radians(56.0)
    # Direction unit vector of F1: (cos(theta), sin(theta)) -> (0.559, 0.829)
    ux, uy = math.cos(theta), math.sin(theta)
    f1_len = 86.0
    a_end_x, a_end_y = ax + f1_len * ux, ay + f1_len * uy
    # Line of action goes backward through A: P(t) = A + t*u
    # Foot of perpendicular H from O to line of action: t = dot(O - A, u)
    t_h = (piv_x - ax) * ux + (piv_y - ay) * uy
    hx = ax + t_h * ux
    hy = ay + t_h * uy
    # Extend line of action backward past H
    lo_x1 = ax + (t_h - 32.0) * ux
    lo_y1 = ay + (t_h - 32.0) * uy

    # Left counterbalancing vertical force F2 at B=(438, 184) downward
    bx, by = 438.0, 184.0

    body = f'''
  <!-- Left Panel: Parallelogram Rule -->
  <rect x="20" y="52" width="348" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(194, 70, "1. QUY TẮC HÌNH BÌNH HÀNH & CÂN BẰNG", 306, 22, "#EFF6FF", BLUE, "#BFDBFE", 11.5)}
  <!-- Shaded parallelogram -->
  <polygon points="{ox:.1f},{oy:.1f} {ox + f1x:.1f},{oy + f1y:.1f} {ox + fx:.1f},{oy + fy:.1f} {ox + f2x:.1f},{oy + f2y:.1f}" fill="#EFF6FF" fill-opacity="0.65" stroke="none"/>
  <!-- Dashed parallel construction lines -->
  <line x1="{ox + f1x:.1f}" y1="{oy + f1y:.1f}" x2="{ox + fx:.1f}" y2="{oy + fy:.1f}" stroke="{EMERALD}" stroke-width="1.6" stroke-dasharray="5 3"/>
  <line x1="{ox + f2x:.1f}" y1="{oy + f2y:.1f}" x2="{ox + fx:.1f}" y2="{oy + fy:.1f}" stroke="{BLUE}" stroke-width="1.6" stroke-dasharray="5 3"/>
  <!-- Angle alpha -->
  <path d="M {ax1:.1f} {ay1:.1f} A {r_arc:.1f} {r_arc:.1f} 0 0 0 {ax2:.1f} {ay2:.1f}" fill="none" stroke="{INDIGO}" stroke-width="2"/>
  <text x="{ox + 44:.1f}" y="{oy - 26:.1f}" font-size="12.5" font-weight="700" fill="{INDIGO}">α</text>
  <!-- Force Vectors -->
  {arrow(ox, oy, ox + f1x, oy + f1y, BLUE, "arr-blue", 3.0)}
  {arrow(ox, oy, ox + f2x, oy + f2y, EMERALD, "arr-emerald", 3.0)}
  {arrow(ox, oy, ox + fx, oy + fy, ORANGE, "arr-orange", 3.4)}
  {arrow(ox, oy, ox + f3x, oy + f3y, ROSE, "arr-rose", 2.4, dash="6 3")}
  {dot(ox, oy, NAVY, 5.2)}
  <text x="{ox - 12:.1f}" y="{oy - 10:.1f}" font-size="12" font-weight="700" fill="{NAVY}">O</text>
  <text x="{ox + f1x + 8:.1f}" y="{oy + f1y + 4:.1f}" font-size="12.5" font-weight="700" fill="{BLUE}">F₁</text>
  <text x="{ox + f2x - 6:.1f}" y="{oy + f2y - 8:.1f}" text-anchor="end" font-size="12.5" font-weight="700" fill="{EMERALD}">F₂</text>
  <text x="{ox + fx - 4:.1f}" y="{oy + fy - 10:.1f}" text-anchor="middle" font-size="12.5" font-weight="700" fill="{ORANGE}">F = F₁ + F₂</text>
  <text x="{ox + f3x + 6:.1f}" y="{oy + f3y + 16:.1f}" font-size="11.5" font-weight="700" fill="{ROSE}">F₃ = −F (Cân bằng)</text>
  <!-- Formulas -->
  <rect x="30" y="286" width="328" height="50" rx="7" fill="#F8FAFC" stroke="{SLATE_200}"/>
  <text x="194" y="305" text-anchor="middle" font-size="12" font-weight="700" fill="{NAVY}">F² = F₁² + F₂² + 2F₁F₂ cosα</text>
  <text x="194" y="325" text-anchor="middle" font-size="11.5" font-weight="700" fill="{BLUE}">|F₁ − F₂| ≤ F ≤ F₁ + F₂   |   Cân bằng: ΣF = 0</text>

  <!-- Right Panel: Torque / Moment Arm -->
  <rect x="380" y="52" width="360" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(560, 70, "2. MOMENT LỰC (M = F·d) & CÁNH TAY ĐÒN", 316, 22, "#FFF7ED", ORANGE, "#FED7AA", 11.5)}

  <!-- Rigid Lever Bar -->
  <rect x="414" y="178" width="268" height="12" rx="6" fill="#E2E8F0" stroke="{NAVY}" stroke-width="2"/>
  <!-- Fulcrum triangle -->
  <polygon points="{piv_x:.1f},191 {piv_x - 16:.1f},220 {piv_x + 16:.1f},220" fill="{SLATE_600}"/>
  <line x1="{piv_x - 24:.1f}" y1="220" x2="{piv_x + 24:.1f}" y2="220" stroke="{SLATE_700}" stroke-width="2.5"/>
  {dot(piv_x, piv_y, ORANGE, 5.5, NAVY, 2.0)}
  <text x="{piv_x - 4:.1f}" y="168" text-anchor="middle" font-size="12" font-weight="700" fill="{NAVY}">Trục quay O</text>

  <!-- Line of action of F1 (dashed) -->
  <line x1="{lo_x1:.1f}" y1="{lo_y1:.1f}" x2="{a_end_x + 10 * ux:.1f}" y2="{a_end_y + 10 * uy:.1f}" stroke="{ORANGE}" stroke-width="1.5" stroke-dasharray="5 3"/>
  <text x="{lo_x1 + 8:.1f}" y="{lo_y1 + 6:.1f}" font-size="10.8" font-weight="700" fill="{ORANGE}">Giá của lực F₁</text>

  <!-- Perpendicular Moment Arm d1 from O to H -->
  <line x1="{piv_x:.1f}" y1="{piv_y:.1f}" x2="{hx:.1f}" y2="{hy:.1f}" stroke="{EMERALD}" stroke-width="2.6"/>
  {right_angle_mark(hx, hy, piv_x, piv_y, ax, ay, 8.5, EMERALD, 1.8)}
  {dot(hx, hy, EMERALD, 4.0)}
  <text x="{(piv_x + hx) / 2 - 14:.1f}" y="{(piv_y + hy) / 2 - 8:.1f}" font-size="12.5" font-weight="700" fill="{EMERALD}">d₁</text>

  <!-- Force F1 (oblique) at right end -->
  {arrow(ax, ay, a_end_x, a_end_y, ORANGE, "arr-orange", 3.2)}
  {dot(ax, ay, NAVY, 4.2)}
  <text x="{a_end_x - 4:.1f}" y="{a_end_y + 16:.1f}" text-anchor="middle" font-size="12.5" font-weight="700" fill="{ORANGE}">F₁</text>
  <!-- Clockwise rotation hint -->
  <path d="M 652 146 A 26 26 0 0 1 674 168" fill="none" stroke="{ORANGE}" stroke-width="2" marker-end="url(#arr-orange)"/>
  <text x="688" y="156" font-size="10.8" font-weight="700" fill="{ORANGE}">M₁ ↻</text>

  <!-- Force F2 (vertical) on left -->
  {arrow(bx, by, bx, by + 72, BLUE, "arr-blue", 3.2)}
  {dot(bx, by, NAVY, 4.2)}
  <text x="{bx - 16:.1f}" y="{by + 48:.1f}" font-size="12.5" font-weight="700" fill="{BLUE}">F₂</text>
  <!-- Moment arm d2 -->
  {arrow(bx + 2, 206, piv_x - 16, 206, BLUE, "arr-blue", 1.7, both=True)}
  <text x="{(bx + piv_x - 14) / 2:.1f}" y="222" text-anchor="middle" font-size="12" font-weight="700" fill="{BLUE}">d₂</text>
  <!-- Counter-clockwise hint -->
  <path d="M 432 146 A 26 26 0 0 0 412 168" fill="none" stroke="{BLUE}" stroke-width="2" marker-end="url(#arr-blue)"/>
  <text x="412" y="138" font-size="10.8" font-weight="700" fill="{BLUE}">M₂ ↺</text>

  <!-- Summary Card -->
  <rect x="392" y="286" width="336" height="50" rx="7" fill="#FFF7ED" stroke="#FED7AA"/>
  <text x="560" y="305" text-anchor="middle" font-size="12" font-weight="700" fill="{NAVY}">Cánh tay đòn d = khoảng cách từ O ⊥ giá của lực F</text>
  <text x="560" y="325" text-anchor="middle" font-size="12" font-weight="700" fill="{ORANGE}">Quy tắc Moment cân bằng: M₁ = M₂  ⇔  F₁·d₁ = F₂·d₂</text>
'''
    return wrap_svg(
        10,
        "TỔNG HỢP LỰC (HÌNH BÌNH HÀNH), CÂN BẰNG & MOMENT LỰC",
        body,
        "Tổng hợp lực: F = F₁ + F₂   |   Moment lực: M = F·d (N·m)   |   Ngẫu lực: M = F·d (d: khoảng cách 2 giá lực)",
    )


def svg_phys_10_ctst_4() -> str:
    """6. Chuyển động tròn đều: v tiếp tuyến, a_ht, F_ht."""
    cx, cy, R = 216.0, 204.0, 102.0
    # Two angles (standard math angles, y upward => screen y = cy - R*sin(a))
    a1 = math.radians(32.0)
    a2 = math.radians(122.0)
    m1x, m1y = cx + R * math.cos(a1), cy - R * math.sin(a1)
    m2x, m2y = cx + R * math.cos(a2), cy - R * math.sin(a2)

    # Tangent unit vector for CCW motion: (-sin(a), -cos(a)) in screen coords
    v_len = 74.0
    v1x, v1y = m1x - v_len * math.sin(a1), m1y - v_len * math.cos(a1)
    v2x, v2y = m2x - v_len * math.sin(a2), m2y - v_len * math.cos(a2)

    # Inward radial vectors at M1: a_ht and F_ht
    a_len = 52.0
    f_len = 80.0
    ax1, ay1 = m1x - a_len * math.cos(a1), m1y + a_len * math.sin(a1)
    fx1, fy1 = m1x - f_len * math.cos(a1), m1y + f_len * math.sin(a1)

    # Sector arc for Delta theta
    sr = 36.0
    sx1, sy1 = cx + sr * math.cos(a1), cy - sr * math.sin(a1)
    sx2, sy2 = cx + sr * math.cos(a2), cy - sr * math.sin(a2)

    # Vector subtraction mini-diagram in right-top panel: origin (510, 146)
    vx0, vy0 = 512.0, 146.0
    sc = 0.72
    dv1x, dv1y = -v_len * sc * math.sin(a1), -v_len * sc * math.cos(a1)
    dv2x, dv2y = -v_len * sc * math.sin(a2), -v_len * sc * math.cos(a2)

    body = f'''
  <!-- Left Panel: Uniform Circular Motion -->
  <rect x="20" y="52" width="394" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(217, 70, "1. VECTƠ VẬN TỐC, GIA TỐC & LỰC HƯỚNG TÂM", 344, 22, "#EFF6FF", BLUE, "#BFDBFE", 11.5)}

  <!-- Shaded angular sector -->
  <path d="M {cx:.1f} {cy:.1f} L {m1x:.1f} {m1y:.1f} A {R:.1f} {R:.1f} 0 0 0 {m2x:.1f} {m2y:.1f} Z" fill="#EEF2FF" fill-opacity="0.7"/>
  <!-- Orbit circle -->
  <circle cx="{cx:.1f}" cy="{cy:.1f}" r="{R:.1f}" fill="none" stroke="{BLUE}" stroke-width="2.6"/>
  <!-- Rotation direction arc omega -->
  <path d="M {cx + 72:.1f} {cy + 72:.1f} A 102 102 0 0 0 {cx + 98:.1f} {cy + 26:.1f}" fill="none" stroke="{INDIGO}" stroke-width="2.2" marker-end="url(#arr-indigo)"/>
  <text x="{cx + 104:.1f}" y="{cy + 62:.1f}" font-size="12.5" font-weight="700" font-style="italic" fill="{INDIGO}">ω (rad/s)</text>

  <!-- Radii to M1 and M2 -->
  <line x1="{cx:.1f}" y1="{cy:.1f}" x2="{m1x:.1f}" y2="{m1y:.1f}" stroke="{SLATE_400}" stroke-width="1.6" stroke-dasharray="4 3"/>
  <line x1="{cx:.1f}" y1="{cy:.1f}" x2="{m2x:.1f}" y2="{m2y:.1f}" stroke="{SLATE_400}" stroke-width="1.6" stroke-dasharray="4 3"/>
  <text x="{(cx + m2x) / 2 - 14:.1f}" y="{(cy + m2y) / 2 + 4:.1f}" font-size="12" font-weight="700" fill="{SLATE_700}">R</text>

  <!-- Angle Delta theta -->
  <path d="M {sx1:.1f} {sy1:.1f} A {sr:.1f} {sr:.1f} 0 0 0 {sx2:.1f} {sy2:.1f}" fill="none" stroke="{INDIGO}" stroke-width="2"/>
  <text x="{cx + 10:.1f}" y="{cy - 42:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{INDIGO}">Δθ</text>
  <text x="{cx + 22:.1f}" y="{cy - R - 8:.1f}" text-anchor="middle" font-size="11.2" font-weight="700" fill="{BLUE}">Δs = R·Δθ</text>

  <!-- Right-angle marks at M1 and M2 -->
  {right_angle_mark(m1x, m1y, cx, cy, v1x, v1y, 9.0, EMERALD, 1.5)}
  {right_angle_mark(m2x, m2y, cx, cy, v2x, v2y, 9.0, EMERALD, 1.5)}

  <!-- Vectors at M1: F_ht (orange, longer), a_ht (rose, slightly offset or shorter), v1 (emerald) -->
  {arrow(m1x, m1y, fx1, fy1, ORANGE, "arr-orange", 3.4)}
  {arrow(m1x, m1y, ax1, ay1, ROSE, "arr-rose", 2.6)}
  {arrow(m1x, m1y, v1x, v1y, EMERALD, "arr-emerald", 3.0)}
  <!-- Vector at M2: v2 (emerald) -->
  {arrow(m2x, m2y, v2x, v2y, EMERALD, "arr-emerald", 2.8)}
  <!-- Center O and mass dots -->
  {dot(cx, cy, NAVY, 5.2)}
  <text x="{cx - 12:.1f}" y="{cy + 16:.1f}" font-size="12.5" font-weight="700" fill="{NAVY}">O</text>
  {dot(m1x, m1y, ORANGE, 6.5)}
  {dot(m2x, m2y, BLUE, 5.5)}

  <!-- Labels -->
  <text x="{m1x + 12:.1f}" y="{m1y + 4:.1f}" font-size="11.5" font-weight="700" fill="{NAVY}">M₁ (m)</text>
  <text x="{v1x + 10:.1f}" y="{v1y + 8:.1f}" font-size="12.5" font-weight="700" fill="{EMERALD}">v₁ (tiếp tuyến)</text>
  <text x="{v2x - 6:.1f}" y="{v2y + 4:.1f}" text-anchor="end" font-size="12.5" font-weight="700" fill="{EMERALD}">v₂</text>
  <text x="{ax1 + 14:.1f}" y="{ay1 + 14:.1f}" font-size="12" font-weight="700" fill="{ROSE}">a_ht</text>
  <text x="{fx1 + 8:.1f}" y="{fy1 + 18:.1f}" font-size="12" font-weight="700" fill="{ORANGE}">F_ht</text>

  <text x="217" y="334" text-anchor="middle" font-size="11.5" font-weight="700" fill="{SLATE_700}">Tốc độ |v| = const nhưng HƯỚNG v thay đổi liên tục ⇒ có a_ht ⊥ v</text>

  <!-- Right Panel: Vector Delta v & Formulas -->
  <rect x="426" y="52" width="314" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(583, 70, "2. HỆ CÔNG THỨC TRÒN ĐỀU", 232, 22, "#FFF7ED", ORANGE, "#FED7AA", 11.6)}

  <!-- Vector delta v box -->
  <rect x="438" y="88" width="290" height="84" rx="8" fill="#F8FAFC" stroke="{SLATE_200}"/>
  {arrow(vx0, vy0, vx0 + dv1x, vy0 + dv1y, EMERALD, "arr-emerald", 2.3)}
  {arrow(vx0, vy0, vx0 + dv2x, vy0 + dv2y, EMERALD, "arr-emerald", 2.3)}
  {arrow(vx0 + dv1x, vy0 + dv1y, vx0 + dv2x, vy0 + dv2y, ROSE, "arr-rose", 2.4)}
  <text x="{vx0 + dv1x + 12:.1f}" y="{vy0 + dv1y + 8:.1f}" font-size="11" font-weight="700" fill="{EMERALD}">v₁</text>
  <text x="{vx0 + dv2x - 14:.1f}" y="{vy0 + dv2y + 4:.1f}" font-size="11" font-weight="700" fill="{EMERALD}">v₂</text>
  <text x="{vx0 + (dv1x + dv2x) / 2 - 2:.1f}" y="{vy0 + (dv1y + dv2y) / 2 - 8:.1f}" text-anchor="middle" font-size="11" font-weight="700" fill="{ROSE}">Δv hướng tâm</text>
  <text x="646" y="114" text-anchor="middle" font-size="11.5" font-weight="700" fill="{NAVY}">a_ht = Δv / Δt</text>
  <text x="646" y="135" text-anchor="middle" font-size="11.2" font-weight="700" fill="{ROSE}">Luôn hướng vào tâm O</text>
  <text x="646" y="155" text-anchor="middle" font-size="10.8" fill="{SLATE_600}">(làm đổi hướng v)</text>

  <!-- Formula cards -->
  <rect x="438" y="180" width="290" height="46" rx="7" fill="#EFF6FF" stroke="#BFDBFE"/>
  <text x="583" y="199" text-anchor="middle" font-size="12" font-weight="700" fill="{BLUE}">Tốc độ góc, Chu kì T, Tần số f</text>
  <text x="583" y="218" text-anchor="middle" font-size="12.5" font-weight="700" fill="{NAVY}">ω = 2π/T = 2πf   ·   v = ω·R</text>

  <rect x="438" y="234" width="290" height="46" rx="7" fill="#FEF2F2" stroke="#FECDD3"/>
  <text x="583" y="253" text-anchor="middle" font-size="12" font-weight="700" fill="{ROSE}">Gia tốc hướng tâm</text>
  <text x="583" y="272" text-anchor="middle" font-size="12.5" font-weight="700" fill="{NAVY}">a_ht = v² / R = ω²·R  (m/s²)</text>

  <rect x="438" y="288" width="290" height="48" rx="7" fill="#FFF7ED" stroke="#FED7AA"/>
  <text x="583" y="307" text-anchor="middle" font-size="12" font-weight="700" fill="{ORANGE}">Lực hướng tâm (Hợp lực hướng tâm)</text>
  <text x="583" y="326" text-anchor="middle" font-size="12.5" font-weight="700" fill="{NAVY}">F_ht = m·v²/R = mω²R</text>
'''
    return wrap_svg(
        10,
        "CHUYỂN ĐỘNG TRÒN ĐỀU: VẬN TỐC, GIA TỐC & LỰC HƯỚNG TÂM",
        body,
        "v = ω·R   |   ω = 2π/T = 2πf   |   a_ht = v²/R = ω²R   |   F_ht = m·a_ht (xe vào cua, vệ tinh quanh Trái Đất)",
    )


def svg_phys_10_kntt_4() -> str:
    """7. Công cơ học A = Fs cosα, đồ thị Động năng–Thế năng & Bảo toàn Cơ năng."""
    # Right panel energy graph: ox=426, oy=262, h_max at x=646, y_top=104 (W at y=116)
    gox, goy = 426.0, 262.0
    gx_max = 646.0
    gy_W = 116.0
    gx_mid = (gox + gx_max) / 2.0
    gy_mid = (goy + gy_W) / 2.0

    # Curved track for PE <-> KE in bottom-left
    # y_track(x) from x=46..346
    track_path = "M 48 228 C 110 232, 128 318, 198 318 C 268 318, 286 244, 344 240"

    body = f'''
  <!-- Top-Left: Mechanical Work A = F s cos(alpha) -->
  <rect x="20" y="52" width="352" height="142" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(196, 69, "1. CÔNG CƠ HỌC: A = F·s·cosα", 252, 22, "#EFF6FF", BLUE, "#BFDBFE", 11.6)}
  <!-- Floor -->
  <line x1="36" y1="152" x2="356" y2="152" stroke="{SLATE_700}" stroke-width="2"/>
  <!-- Initial block -->
  <rect x="56" y="114" width="52" height="38" rx="5" fill="#DBEAFE" stroke="{BLUE}" stroke-width="2"/>
  <text x="82" y="138" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">m</text>
  <!-- Final ghost block -->
  <rect x="242" y="114" width="52" height="38" rx="5" fill="#EFF6FF" stroke="{BLUE}" stroke-width="1.6" stroke-dasharray="5 3"/>
  <!-- Displacement s -->
  {arrow(110, 140, 238, 140, INDIGO, "arr-indigo", 2.2)}
  <text x="174" y="134" text-anchor="middle" font-size="12" font-weight="700" font-style="italic" fill="{INDIGO}">s</text>
  <!-- Tilted force F -->
  <line x1="108" y1="122" x2="188" y2="122" stroke="{SLATE_400}" stroke-width="1.4" stroke-dasharray="4 3"/>
  {arrow(108, 122, 182, 86, ORANGE, "arr-orange", 3.0)}
  <path d="M 142 122 A 34 34 0 0 0 138 107" fill="none" stroke="{ORANGE}" stroke-width="1.8"/>
  <text x="150" y="116" font-size="11.5" font-weight="700" fill="{ORANGE}">α</text>
  <text x="188" y="92" font-size="12.5" font-weight="700" fill="{ORANGE}">F</text>
  <!-- 3 sign pills -->
  {pill(86, 174, "α < 90°: A > 0", 104, 21, "#ECFDF5", EMERALD, "#A7F3D0", 10.6)}
  {pill(196, 174, "α = 90°: A = 0", 100, 21, "#F8FAFC", SLATE_700, SLATE_300, 10.6)}
  {pill(306, 174, "α > 90°: A < 0", 104, 21, "#FEF2F2", ROSE, "#FECDD3", 10.6)}

  <!-- Bottom-Left: Track Conservation of Mechanical Energy -->
  <rect x="20" y="202" width="352" height="144" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(196, 219, "2. CHUYỂN HÓA W_đ ↔ W_t (KHÔNG MA SÁT)", 306, 22, "#ECFDF5", EMERALD, "#A7F3D0", 11.4)}
  <!-- Reference ground h=0 -->
  <line x1="36" y1="318" x2="356" y2="318" stroke="{SLATE_400}" stroke-width="1.4" stroke-dasharray="4 3"/>
  <text x="348" y="333" text-anchor="end" font-size="10.8" font-weight="700" fill="{SLATE_600}">Mốc thế năng (h = 0)</text>
  <!-- Smooth track -->
  <path d="{track_path}" fill="none" stroke="{TEAL}" stroke-width="3.4"/>
  <!-- Position A: Top left -->
  {dot(66, 232, BLUE, 7.0)}
  <text x="66" y="256" text-anchor="middle" font-size="10.8" font-weight="700" fill="{BLUE}">h_max</text>
  <text x="66" y="269" text-anchor="middle" font-size="10.5" font-weight="700" fill="{NAVY}">W_t max, v=0</text>
  <!-- Position B: Bottom -->
  {dot(198, 310, EMERALD, 7.0)}
  {arrow(206, 310, 246, 310, EMERALD, "arr-emerald", 2.2)}
  <text x="198" y="295" text-anchor="middle" font-size="11" font-weight="700" fill="{EMERALD}">W_đ max = ½mv²</text>
  <!-- Position C: Rising right -->
  {dot(316, 250, ORANGE, 7.0)}
  <text x="310" y="274" text-anchor="middle" font-size="10.8" font-weight="700" fill="{ORANGE}">W_t + W_đ = W</text>

  <!-- Right Panel: Energy vs Height Graph -->
  <rect x="384" y="52" width="356" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(562, 70, "3. ĐỒ THỊ BẢO TOÀN CƠ NĂNG THEO ĐỘ CAO h", 322, 22, "#FFF7ED", ORANGE, "#FED7AA", 11.4)}
  {axes_2d(gox, goy, 408, 718, 94, 280, "h (m)", "W (J)", "0")}
  <!-- Total Mechanical Energy W = const -->
  <line x1="{gox:.1f}" y1="{gy_W:.1f}" x2="{gx_max + 26:.1f}" y2="{gy_W:.1f}" stroke="{ORANGE}" stroke-width="3" stroke-dasharray="8 4"/>
  <text x="{gox - 8:.1f}" y="{gy_W + 4:.1f}" text-anchor="end" font-size="12" font-weight="700" fill="{ORANGE}">W</text>
  <text x="582" y="108" text-anchor="middle" font-size="11.8" font-weight="700" fill="{ORANGE}">Cơ năng W = W_đ + W_t = const</text>

  <!-- Potential Energy Wt = mgh (Blue) -->
  <line x1="{gox:.1f}" y1="{goy:.1f}" x2="{gx_max:.1f}" y2="{gy_W:.1f}" stroke="{BLUE}" stroke-width="3"/>
  <text x="634" y="160" font-size="12" font-weight="700" fill="{BLUE}">W_t = mgh</text>

  <!-- Kinetic Energy Wd = W - mgh (Emerald) -->
  <line x1="{gox:.1f}" y1="{gy_W:.1f}" x2="{gx_max:.1f}" y2="{goy:.1f}" stroke="{EMERALD}" stroke-width="3"/>
  <text x="454" y="160" font-size="12.5" font-weight="700" fill="{EMERALD}">W_đ = ½mv²</text>

  <!-- Intersection point Wd = Wt = W/2 -->
  <line x1="{gx_mid:.1f}" y1="{gy_mid:.1f}" x2="{gx_mid:.1f}" y2="{goy:.1f}" stroke="{SLATE_400}" stroke-width="1.4" stroke-dasharray="4 3"/>
  <line x1="{gox:.1f}" y1="{gy_mid:.1f}" x2="{gx_mid:.1f}" y2="{gy_mid:.1f}" stroke="{SLATE_400}" stroke-width="1.4" stroke-dasharray="4 3"/>
  <line x1="{gx_max:.1f}" y1="{gy_W:.1f}" x2="{gx_max:.1f}" y2="{goy:.1f}" stroke="{SLATE_300}" stroke-width="1.3" stroke-dasharray="4 3"/>
  {dot(gx_mid, gy_mid, NAVY, 5.5)}
  <text x="{gox - 6:.1f}" y="{gy_mid + 4:.1f}" text-anchor="end" font-size="11" font-weight="700" fill="{NAVY}">W/2</text>
  <text x="{gx_mid:.1f}" y="{goy + 16:.1f}" text-anchor="middle" font-size="11.2" font-weight="700" fill="{NAVY}">h_max / 2</text>
  <text x="{gx_max:.1f}" y="{goy + 16:.1f}" text-anchor="middle" font-size="11.2" font-weight="700" fill="{BLUE}">h_max</text>
  <rect x="{gx_mid - 64:.1f}" y="{gy_mid + 14:.1f}" width="128" height="22" rx="5" fill="#EEF2FF" stroke="#C7D2FE"/>
  <text x="{gx_mid:.1f}" y="{gy_mid + 29:.1f}" text-anchor="middle" font-size="11" font-weight="700" fill="{NAVY}">W_đ = W_t = W/2</text>

  <!-- Bottom formula card -->
  <rect x="396" y="294" width="332" height="42" rx="7" fill="#F8FAFC" stroke="{SLATE_200}"/>
  <text x="562" y="312" text-anchor="middle" font-size="11.8" font-weight="700" fill="{NAVY}">Công suất P = A/t = F·v   ·   Hiệu suất H = A_ích / A_tp</text>
  <text x="562" y="329" text-anchor="middle" font-size="11.2" font-weight="600" fill="{ROSE}">Có lực ma sát: ΔW = W₂ − W₁ = A_ms &lt; 0</text>
'''
    return wrap_svg(
        10,
        "CÔNG CƠ HỌC, ĐỘNG NĂNG – THẾ NĂNG & BẢO TOÀN CƠ NĂNG",
        body,
        "A = F·s·cosα (J)   |   W_đ = ½mv²   |   W_t = mgh   |   Định lí động năng: ΔW_đ = A_ngoại lực",
    )


def svg_phys_10_cd_4() -> str:
    """8. Va chạm đàn hồi vs Va chạm mềm, xung lượng lực & phản lực tên lửa."""
    # Impulse curves F(t) in bottom-left panel: ox=54, oy=326, span x=54..310
    iox, ioy = 54.0, 326.0
    # Sharp peak (hard crash: short dt, huge F) centered at u=0.25
    hard_curve = curve_path(
        lambda u: math.exp(-((u - 0.24) / 0.065) ** 2),
        0.05,
        0.46,
        lambda u, y: (iox + u * 270.0, ioy - y * 82.0),
        n=60,
    )
    # Soft wide curve (airbag: long dt, smaller F, same area!) centered at u=0.68
    soft_curve = curve_path(
        lambda u: 0.36 * math.exp(-((u - 0.68) / 0.18) ** 2),
        0.24,
        0.98,
        lambda u, y: (iox + u * 270.0, ioy - y * 82.0),
        n=60,
    )

    body = f'''
  <!-- Top-Left: Elastic vs Inelastic Collisions -->
  <rect x="20" y="52" width="424" height="148" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(232, 69, "1. VA CHẠM ĐÀN HỒI vs VA CHẠM MỀM (Σp = const)", 362, 22, "#EFF6FF", BLUE, "#BFDBFE", 11.4)}

  <!-- Row 1: Elastic -->
  <rect x="30" y="86" width="404" height="50" rx="7" fill="#EFF6FF" stroke="#BFDBFE"/>
  <text x="40" y="102" font-size="11.2" font-weight="700" fill="{BLUE}">ĐÀN HỒI</text>
  <text x="40" y="128" font-size="10.2" font-weight="700" fill="{EMERALD}">Bảo toàn p &amp; W_đ</text>
  <!-- Before -->
  <circle cx="152" cy="111" r="11" fill="{ORANGE}"/><text x="152" y="115" text-anchor="middle" font-size="10.5" font-weight="700" fill="#FFFFFF">m₁</text>
  {arrow(164, 111, 198, 111, ORANGE, "arr-orange", 2.2)}
  <circle cx="218" cy="111" r="11" fill="{BLUE}"/><text x="218" y="115" text-anchor="middle" font-size="10.5" font-weight="700" fill="#FFFFFF">m₂</text>
  <text x="250" y="116" text-anchor="middle" font-size="14" font-weight="700" fill="{SLATE_600}">⇒</text>
  <!-- After (separated) -->
  <circle cx="288" cy="111" r="11" fill="{ORANGE}"/><text x="288" y="115" text-anchor="middle" font-size="10.5" font-weight="700" fill="#FFFFFF">m₁</text>
  {arrow(299, 111, 318, 111, ORANGE, "arr-orange", 2.0)}
  <circle cx="344" cy="111" r="11" fill="{BLUE}"/><text x="344" y="115" text-anchor="middle" font-size="10.5" font-weight="700" fill="#FFFFFF">m₂</text>
  {arrow(356, 111, 398, 111, BLUE, "arr-blue", 2.4)}
  <text x="412" y="115" font-size="10.5" font-weight="700" fill="{BLUE}">v₂'</text>

  <!-- Row 2: Inelastic -->
  <rect x="30" y="142" width="404" height="50" rx="7" fill="#FFF7ED" stroke="#FED7AA"/>
  <text x="40" y="158" font-size="11.2" font-weight="700" fill="{ORANGE}">MỀM (DÍNH)</text>
  <text x="40" y="184" font-size="10.2" font-weight="700" fill="{ROSE}">Bảo toàn p · Tỏa Q</text>
  <!-- Before -->
  <circle cx="152" cy="167" r="11" fill="{ORANGE}"/><text x="152" y="171" text-anchor="middle" font-size="10.5" font-weight="700" fill="#FFFFFF">m₁</text>
  {arrow(164, 167, 198, 167, ORANGE, "arr-orange", 2.2)}
  <circle cx="218" cy="167" r="11" fill="{TEAL}"/><text x="218" y="171" text-anchor="middle" font-size="10.5" font-weight="700" fill="#FFFFFF">m₂</text>
  <text x="250" y="172" text-anchor="middle" font-size="14" font-weight="700" fill="{SLATE_600}">⇒</text>
  <!-- After (stuck together) -->
  <rect x="274" y="153" width="60" height="28" rx="14" fill="#FEF3C7" stroke="{ORANGE}" stroke-width="2"/>
  <text x="304" y="171" text-anchor="middle" font-size="10.8" font-weight="700" fill="{NAVY}">m₁+m₂</text>
  {arrow(336, 167, 378, 167, NAVY, "arr-navy", 2.6)}
  <text x="402" y="171" text-anchor="middle" font-size="11.5" font-weight="700" fill="{NAVY}">V chung</text>

  <!-- Bottom-Left: Impulse F*dt = Delta p -->
  <rect x="20" y="208" width="424" height="138" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(232, 224, "2. XUNG LƯỢNG CỦA LỰC: F·Δt = Δp", 274, 21, "#FEF2F2", ROSE, "#FECDD3", 11.4)}
  {axes_2d(iox, ioy, 44, 344, 240, 336, "t", "F", "0")}
  <!-- Shaded curves -->
  <path d="{hard_curve} L {iox + 0.46 * 270:.1f} {ioy:.1f} L {iox + 0.05 * 270:.1f} {ioy:.1f} Z" fill="url(#grad-rose)"/>
  <path d="{hard_curve}" fill="none" stroke="{ROSE}" stroke-width="2.6"/>
  <path d="{soft_curve} L {iox + 0.98 * 270:.1f} {ioy:.1f} L {iox + 0.24 * 270:.1f} {ioy:.1f} Z" fill="url(#grad-emerald)"/>
  <path d="{soft_curve}" fill="none" stroke="{EMERALD}" stroke-width="2.6"/>
  <text x="148" y="254" font-size="10.8" font-weight="700" fill="{ROSE}">Va chạm cứng (Δt nhỏ ⇒ F rất lớn)</text>
  <text x="236" y="290" text-anchor="middle" font-size="10.8" font-weight="700" fill="{EMERALD}">Túi khí (Δt lớn ⇒ F giảm mạnh)</text>
  <rect x="348" y="246" width="88" height="86" rx="7" fill="#F8FAFC" stroke="{SLATE_200}"/>
  <text x="392" y="266" text-anchor="middle" font-size="11" font-weight="700" fill="{NAVY}">Cùng diện tích</text>
  <text x="392" y="286" text-anchor="middle" font-size="12" font-weight="700" fill="{INDIGO}">I = F·Δt</text>
  <text x="392" y="304" text-anchor="middle" font-size="12" font-weight="700" fill="{ROSE}">= Δp</text>
  <text x="392" y="322" text-anchor="middle" font-size="10.2" fill="{SLATE_600}">(N·s = kg·m/s)</text>

  <!-- Right Panel: Rocket Propulsion -->
  <rect x="456" y="52" width="284" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(598, 70, "3. CHUYỂN ĐỘNG PHẢN LỰC (TÊN LỬA)", 256, 22, "#EEF2FF", INDIGO, "#C7D2FE", 11.4)}

  <!-- Rocket Graphic centered at x=578 -->
  <!-- Exhaust Flame -->
  <path d="M 564 218 Q 578 272 592 218 Q 584 242 578 258 Q 572 242 564 218 Z" fill="url(#grad-flame)"/>
  <ellipse cx="578" cy="236" rx="10" ry="18" fill="#F97316" fill-opacity="0.55"/>
  <!-- Left & Right Fins -->
  <polygon points="558,186 540,214 558,210" fill="{ROSE}"/>
  <polygon points="598,186 616,214 598,210" fill="{ROSE}"/>
  <!-- Rocket Body -->
  <path d="M 578 106 C 594 128, 598 156, 598 208 L 558 208 C 558 156, 562 128, 578 106 Z" fill="#EFF6FF" stroke="{NAVY}" stroke-width="2.4"/>
  <!-- Nose cone -->
  <path d="M 578 106 C 588 120, 593 132, 595 142 L 561 142 C 563 132, 568 120, 578 106 Z" fill="{INDIGO}"/>
  <!-- Window -->
  <circle cx="578" cy="166" r="10" fill="#BAE6FD" stroke="{BLUE}" stroke-width="2"/>
  <text x="578" y="196" text-anchor="middle" font-size="11.5" font-weight="700" fill="{NAVY}">M</text>
  <!-- Nozzle -->
  <polygon points="566,208 590,208 594,218 562,218" fill="{SLATE_700}"/>

  <!-- Momentum vectors: Rocket upward, Exhaust gas downward -->
  {arrow(648, 184, 648, 108, BLUE, "arr-blue", 3.2)}
  <text x="658" y="136" font-size="12" font-weight="700" fill="{BLUE}">p_tên lửa</text>
  <text x="658" y="152" font-size="11.5" font-weight="700" fill="{NAVY}">= M·V</text>

  {arrow(648, 212, 648, 274, ORANGE, "arr-orange", 3.2)}
  <text x="658" y="242" font-size="12" font-weight="700" fill="{ORANGE}">p_khí thải</text>
  <text x="658" y="258" font-size="11.5" font-weight="700" fill="{NAVY}">= m·v</text>

  <!-- Momentum conservation formula box -->
  <rect x="468" y="284" width="260" height="52" rx="7" fill="#EEF2FF" stroke="#C7D2FE"/>
  <text x="598" y="304" text-anchor="middle" font-size="12.5" font-weight="700" fill="{NAVY}">M·V + m·v = 0  ⇒  V = −(m/M)·v</text>
  <text x="598" y="324" text-anchor="middle" font-size="11" font-weight="600" fill="{INDIGO}">Tên lửa bay được cả trong chân không!</text>
'''
    return wrap_svg(
        10,
        "ĐỘNG LƯỢNG, VA CHẠM ĐÀN HỒI/MỀM & CHUYỂN ĐỘNG PHẢN LỰC",
        body,
        "p = m·v   |   Hệ cô lập: m₁v₁ + m₂v₂ = m₁v₁' + m₂v₂'   |   Va chạm mềm: V = (m₁v₁ + m₂v₂)/(m₁ + m₂)",
    )


def svg_phys_10_ctst_3() -> str:
    """9. Định luật Hooke F_đh = k|Δl| & Áp suất chất lỏng p = p₀ + ρgh."""
    # Left Panel: 3 Springs (natural l0, stretched, compressed) + Hooke F-dl graph
    sp_ceil = 96.0
    sp1_x, sp2_x, sp3_x = 56.0, 114.0, 172.0
    l0_y = 176.0
    l_str_y = 224.0
    l_cmp_y = 144.0

    # Hooke graph axes: ox=224, oy=234, x_max=372, y_top=104
    hox, hoy = 224.0, 234.0

    # Right Panel: Hydrostatic tank (x=414..544, y=104..266), water level y=126
    tx1, tx2 = 414.0, 536.0
    tw_top, tw_bot = 126.0, 266.0
    # 3 holes on right wall at depths h1, h2, h3
    holes = [
        (158.0, 42.0, "h₁"),
        (196.0, 74.0, "h₂"),
        (234.0, 96.0, "h₃"),
    ]
    jets: List[str] = []
    for hy, reach, lbl in holes:
        drop = tw_bot - hy
        jpath = curve_path(
            lambda u: u * u,
            0.0,
            1.0,
            lambda u, yn, hy=hy, reach=reach, drop=drop: (tx2 + u * reach, hy + yn * drop),
            n=30,
        )
        jets.append(f'<path d="{jpath}" fill="none" stroke="{BLUE}" stroke-width="2.4"/>')
        jets.append(f'<circle cx="{tx2:.1f}" cy="{hy:.1f}" r="3.2" fill="#FFFFFF" stroke="{NAVY}" stroke-width="1.4"/>')
        jets.append(f'<line x1="{tx1 + 10:.1f}" y1="{hy:.1f}" x2="{tx2 - 6:.1f}" y2="{hy:.1f}" stroke="{BLUE}" stroke-width="1" stroke-dasharray="3 2" stroke-opacity="0.6"/>')
        jets.append(f'<text x="{tx1 + 16:.1f}" y="{hy - 4:.1f}" font-size="10.8" font-weight="700" fill="{NAVY}">{lbl}</text>')

    # Pressure-depth graph p(h) on far right: ox=634, oy=242
    pox, poy = 634.0, 242.0

    body = f'''
  <!-- Left Panel: Hooke's Law -->
  <rect x="20" y="52" width="366" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(203, 70, "1. ĐỊNH LUẬT HOOKE: F_đh = k·|Δl|", 268, 22, "#EFF6FF", BLUE, "#BFDBFE", 11.6)}

  <!-- Ceiling bar -->
  <rect x="34" y="{sp_ceil - 8:.1f}" width="160" height="8" fill="url(#hatch-slate)" stroke="{SLATE_600}" stroke-width="1.2"/>
  <!-- Natural length guide -->
  <line x1="36" y1="{l0_y:.1f}" x2="196" y2="{l0_y:.1f}" stroke="{SLATE_400}" stroke-width="1.3" stroke-dasharray="4 3"/>
  <!-- Spring 1: Natural -->
  <path d="{spring_path(sp1_x, sp_ceil, l0_y, 7, 9)}" fill="none" stroke="{SLATE_700}" stroke-width="2"/>
  <text x="{sp1_x:.1f}" y="{l0_y + 18:.1f}" text-anchor="middle" font-size="11" font-weight="700" fill="{SLATE_700}">Tự nhiên</text>
  <text x="{sp1_x:.1f}" y="{l0_y + 32:.1f}" text-anchor="middle" font-size="11" font-weight="700" fill="{NAVY}">l₀</text>

  <!-- Spring 2: Stretched with mass -->
  <path d="{spring_path(sp2_x, sp_ceil, l_str_y, 7, 9)}" fill="none" stroke="{BLUE}" stroke-width="2.2"/>
  <rect x="{sp2_x - 14:.1f}" y="{l_str_y:.1f}" width="28" height="24" rx="4" fill="#DBEAFE" stroke="{BLUE}" stroke-width="1.8"/>
  <text x="{sp2_x:.1f}" y="{l_str_y + 16:.1f}" text-anchor="middle" font-size="11" font-weight="700" fill="{NAVY}">m</text>
  {arrow(sp2_x, l_str_y, sp2_x, l_str_y - 38, EMERALD, "arr-emerald", 2.4)}
  {arrow(sp2_x, l_str_y + 24, sp2_x, l_str_y + 56, ROSE, "arr-rose", 2.4)}
  <text x="{sp2_x - 14:.1f}" y="{l_str_y - 10:.1f}" text-anchor="end" font-size="10.5" font-weight="700" fill="{EMERALD}">F_đh</text>
  <text x="{sp2_x + 14:.1f}" y="{l_str_y + 52:.1f}" font-size="10.8" font-weight="700" fill="{ROSE}">P</text>
  <text x="{sp2_x + 14:.1f}" y="{l0_y + 15:.1f}" font-size="10.5" font-weight="700" fill="{ORANGE}">Δl</text>

  <!-- Spring 3: Compressed -->
  <path d="{spring_path(sp3_x, sp_ceil, l_cmp_y, 7, 10)}" fill="none" stroke="{ORANGE}" stroke-width="2.2"/>
  <rect x="{sp3_x - 14:.1f}" y="{l_cmp_y:.1f}" width="28" height="8" rx="2" fill="{ORANGE}"/>
  {arrow(sp3_x, l_cmp_y + 34, sp3_x, l_cmp_y + 10, NAVY, "arr-navy", 2.0)}
  <text x="{sp3_x:.1f}" y="{l_cmp_y + 50:.1f}" text-anchor="middle" font-size="10.8" font-weight="700" fill="{ORANGE}">Bị nén</text>
  <text x="{sp3_x:.1f}" y="{l_cmp_y + 63:.1f}" text-anchor="middle" font-size="10.5" fill="{SLATE_600}">(l &lt; l₀)</text>

  <!-- Hooke Graph F vs Delta l -->
  {axes_2d(hox, hoy, 212, 372, 100, 248, "|Δl|", "F_đh", "O")}
  <!-- Linear region -->
  <line x1="{hox:.1f}" y1="{hoy:.1f}" x2="322" y2="128" stroke="{BLUE}" stroke-width="3"/>
  <!-- Plastic limit dashed -->
  <path d="M 322 128 Q 344 114 364 118" fill="none" stroke="{ROSE}" stroke-width="2.4" stroke-dasharray="4 3"/>
  {dot(322, 128, ROSE, 4.5)}
  <line x1="322" y1="128" x2="322" y2="{hoy:.1f}" stroke="{ROSE}" stroke-width="1.3" stroke-dasharray="3 3"/>
  <text x="322" y="{hoy + 14:.1f}" text-anchor="middle" font-size="10" font-weight="700" fill="{ROSE}">GHĐH</text>
  <text x="292" y="182" font-size="11" font-weight="700" fill="{BLUE}">Độ dốc = k</text>
  <text x="342" y="108" text-anchor="middle" font-size="9.8" font-weight="700" fill="{ROSE}">Biến dạng dẻo</text>

  <rect x="30" y="292" width="346" height="44" rx="7" fill="#EFF6FF"/>
  <text x="203" y="311" text-anchor="middle" font-size="11.8" font-weight="700" fill="{NAVY}">Trong giới hạn đàn hồi: F_đh = k·|l − l₀|</text>
  <text x="203" y="328" text-anchor="middle" font-size="11" fill="{SLATE_700}">k: độ cứng (N/m)  ·  F_đh ngược chiều biến dạng</text>

  <!-- Right Panel: Fluid Pressure with Depth -->
  <rect x="398" y="52" width="342" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(569, 70, "2. ÁP SUẤT CHẤT LỎNG: p = p₀ + ρ·g·h", 290, 22, "#ECFDF5", EMERALD, "#A7F3D0", 11.6)}

  <!-- Water tank -->
  <rect x="{tx1:.1f}" y="{tw_top:.1f}" width="{tx2 - tx1:.1f}" height="{tw_bot - tw_top:.1f}" fill="url(#grad-water)"/>
  <polyline points="{tx1:.1f},104 {tx1:.1f},{tw_bot:.1f} {tx2:.1f},{tw_bot:.1f} {tx2:.1f},104" fill="none" stroke="{NAVY}" stroke-width="2.6"/>
  <line x1="{tx1:.1f}" y1="{tw_top:.1f}" x2="{tx2:.1f}" y2="{tw_top:.1f}" stroke="{BLUE}" stroke-width="2"/>
  <!-- Atmospheric pressure p0 arrows -->
  {arrow(444, 96, 444, 122, ORANGE, "arr-orange", 2.0)}
  {arrow(475, 96, 475, 122, ORANGE, "arr-orange", 2.0)}
  {arrow(506, 96, 506, 122, ORANGE, "arr-orange", 2.0)}
  <text x="475" y="92" text-anchor="middle" font-size="11.5" font-weight="700" fill="{ORANGE}">p₀ (khí quyển)</text>

  <!-- Water jets -->
  {"".join(jets)}
  <line x1="406" y1="{tw_bot:.1f}" x2="640" y2="{tw_bot:.1f}" stroke="{SLATE_600}" stroke-width="1.8"/>
  <text x="582" y="150" font-size="10.5" font-weight="700" fill="{BLUE}">Càng sâu</text>
  <text x="582" y="164" font-size="10.5" font-weight="700" fill="{BLUE}">phun càng xa!</text>

  <!-- Linear p(h) graph inset -->
  {axes_2d(pox, poy, 624, 728, 108, 254, "h", "p", "0")}
  <line x1="{pox:.1f}" y1="206" x2="720" y2="128" stroke="{EMERALD}" stroke-width="2.8"/>
  {dot(pox, 206, ORANGE, 4.2)}
  <text x="{pox - 6:.1f}" y="209" text-anchor="end" font-size="11" font-weight="700" fill="{ORANGE}">p₀</text>
  <text x="688" y="164" text-anchor="middle" font-size="10.5" font-weight="700" fill="{EMERALD}">dốc = ρg</text>

  <!-- Bottom formula card -->
  <rect x="410" y="284" width="318" height="52" rx="7" fill="#ECFDF5" stroke="#A7F3D0"/>
  <text x="569" y="304" text-anchor="middle" font-size="12" font-weight="700" fill="{NAVY}">p = p₀ + ρ·g·h   |   Δp = ρ·g·Δh</text>
  <text x="569" y="324" text-anchor="middle" font-size="11.2" font-weight="600" fill="{EMERALD}">1 atm ≈ 1,013·10⁵ Pa · Khối lượng riêng ρ = m/V</text>
'''
    return wrap_svg(
        10,
        "ĐỊNH LUẬT HOOKE (LÒ XO) & ÁP SUẤT CHẤT LỎNG THEO ĐỘ SÂU",
        body,
        "Lò xo: F_đh = k|Δl|   |   Áp suất: p = F/S (Pa)   |   Áp suất thủy tĩnh: p = p₀ + ρgh (tăng tuyến tính theo h)",
    )


# ============================================================================
# GRADE 12 DIAGRAMS (8 lessons)
# ============================================================================

def svg_phys_12_kntt_1() -> str:
    """10. Mô hình động học phân tử 3 thể & Định luật I NĐLH ΔU = A + Q."""
    # Solid lattice 3x3 centered in [36..226, 94..176]
    solid_nodes: List[str] = []
    sx_vals = [82, 118, 154]
    sy_vals = [104, 130, 156]
    for y in sy_vals:
        solid_nodes.append(f'<line x1="82" y1="{y}" x2="154" y2="{y}" stroke="#93C5FD" stroke-width="2"/>')
    for x in sx_vals:
        solid_nodes.append(f'<line x1="{x}" y1="104" x2="{x}" y2="156" stroke="#93C5FD" stroke-width="2"/>')
    for x in sx_vals:
        for y in sy_vals:
            solid_nodes.append(f'<circle cx="{x}" cy="{y}" r="7.5" fill="{BLUE}" stroke="#FFFFFF" stroke-width="1.4"/>')

    # Liquid disordered close-packed molecules in [296..440, 102..160]
    liq_pts = [(316, 148), (336, 152), (356, 146), (376, 152), (396, 147), (416, 152),
               (326, 130), (348, 132), (368, 128), (388, 133), (408, 130),
               (338, 114), (360, 112), (382, 116)]
    liq_nodes = "".join(f'<circle cx="{x}" cy="{y}" r="7.2" fill="{TEAL}" stroke="#FFFFFF" stroke-width="1.3"/>' for x, y in liq_pts)

    # Gas sparse molecules with velocity arrows in [548..710, 96..162]
    gas_pts = [
        (566, 112, 24, 14),
        (618, 146, 22, -20),
        (666, 108, -20, 18),
        (694, 148, -24, -14),
        (586, 152, 18, -22),
    ]
    gas_nodes: List[str] = []
    for x, y, dx, dy in gas_pts:
        gas_nodes.append(arrow(x, y, x + dx, y + dy, ORANGE, "arr-orange", 1.8))
        gas_nodes.append(f'<circle cx="{x}" cy="{y}" r="6.5" fill="{ORANGE}" stroke="#FFFFFF" stroke-width="1.3"/>')

    body = f'''
  <!-- Top Section: 3 States of Matter -->
  <rect x="20" y="52" width="720" height="138" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(380, 68, "1. MÔ HÌNH ĐỘNG HỌC PHÂN TỬ CẤU TẠO 3 THỂ (RẮN – LỎNG – KHÍ)", 480, 21, "#EFF6FF", BLUE, "#BFDBFE", 11.4)}

  <!-- Solid -->
  <rect x="34" y="84" width="194" height="98" rx="8" fill="#EFF6FF" stroke="#BFDBFE"/>
  {"".join(solid_nodes)}
  <text x="196" y="114" text-anchor="middle" font-size="11.5" font-weight="700" fill="{BLUE}">THỂ RẮN</text>
  <text x="196" y="131" text-anchor="middle" font-size="10" fill="{SLATE_700}">Trật tự chặt</text>
  <text x="196" y="145" text-anchor="middle" font-size="10" fill="{SLATE_700}">Dao động</text>
  <text x="196" y="159" text-anchor="middle" font-size="10" fill="{SLATE_700}">quanh VTCB</text>
  <text x="131" y="176" text-anchor="middle" font-size="10.2" font-weight="700" fill="{NAVY}">V, hình dạng xác định</text>

  <!-- Arrow Solid <-> Liquid -->
  {arrow(232, 122, 276, 122, ORANGE, "arr-orange", 2.0)}
  <text x="254" y="115" text-anchor="middle" font-size="9.6" font-weight="700" fill="{ORANGE}">Nóng chảy</text>
  {arrow(276, 144, 232, 144, BLUE, "arr-blue", 2.0)}
  <text x="254" y="158" text-anchor="middle" font-size="9.6" font-weight="700" fill="{BLUE}">Đông đặc</text>

  <!-- Liquid -->
  <rect x="280" y="84" width="196" height="98" rx="8" fill="#F0FDFA" stroke="#99F6E4"/>
  {liq_nodes}
  <text x="378" y="99" text-anchor="middle" font-size="11.5" font-weight="700" fill="{TEAL}">THỂ LỎNG (Trượt lên nhau)</text>
  <text x="378" y="176" text-anchor="middle" font-size="10.2" font-weight="700" fill="{NAVY}">V xác định · Hình dạng theo bình</text>

  <!-- Arrow Liquid <-> Gas -->
  {arrow(480, 122, 524, 122, ORANGE, "arr-orange", 2.0)}
  <text x="502" y="115" text-anchor="middle" font-size="9.6" font-weight="700" fill="{ORANGE}">Hóa hơi</text>
  {arrow(524, 144, 480, 144, BLUE, "arr-blue", 2.0)}
  <text x="502" y="158" text-anchor="middle" font-size="9.6" font-weight="700" fill="{BLUE}">Ngưng tụ</text>

  <!-- Gas -->
  <rect x="528" y="84" width="198" height="98" rx="8" fill="#FFF7ED" stroke="#FED7AA"/>
  {"".join(gas_nodes)}
  <text x="627" y="99" text-anchor="middle" font-size="11.5" font-weight="700" fill="{ORANGE}">THỂ KHÍ (Hỗn loạn nhanh)</text>
  <text x="627" y="176" text-anchor="middle" font-size="10.2" font-weight="700" fill="{NAVY}">Chiếm toàn bộ thể tích bình chứa</text>

  <!-- Bottom Section: First Law of Thermodynamics -->
  <rect x="20" y="198" width="720" height="148" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(380, 215, "2. ĐỊNH LUẬT I NHIỆT ĐỘNG LỰC HỌC (ΔU = A + Q) & QUY ƯỚC DẤU", 468, 21, "#FFF7ED", ORANGE, "#FED7AA", 11.4)}

  <!-- Central System Diagram (Left-Bottom) -->
  <rect x="136" y="246" width="164" height="72" rx="12" fill="#EEF2FF" stroke="{INDIGO}" stroke-width="2.4"/>
  <text x="218" y="274" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">HỆ NHIỆT ĐỘNG</text>
  <text x="218" y="294" text-anchor="middle" font-size="12" font-weight="700" fill="{INDIGO}">Nội năng U = W_đ + W_t</text>
  <text x="218" y="310" text-anchor="middle" font-size="10.5" fill="{SLATE_600}">ΔU &gt; 0: Nội năng tăng</text>

  <!-- Q > 0 in (top-left) -->
  {arrow(52, 260, 132, 260, EMERALD, "arr-emerald", 3.0)}
  <text x="90" y="253" text-anchor="middle" font-size="11.5" font-weight="700" fill="{EMERALD}">Q &gt; 0</text>
  <text x="90" y="274" text-anchor="middle" font-size="10.2" fill="{SLATE_700}">Nhận nhiệt</text>

  <!-- Q < 0 out (bottom-left) -->
  {arrow(132, 304, 52, 304, ROSE, "arr-rose", 3.0)}
  <text x="90" y="297" text-anchor="middle" font-size="11.5" font-weight="700" fill="{ROSE}">Q &lt; 0</text>
  <text x="90" y="318" text-anchor="middle" font-size="10.2" fill="{SLATE_700}">Truyền nhiệt</text>

  <!-- A > 0 in (top-right) -->
  {arrow(384, 260, 304, 260, BLUE, "arr-blue", 3.0)}
  <text x="346" y="253" text-anchor="middle" font-size="11.5" font-weight="700" fill="{BLUE}">A &gt; 0</text>
  <text x="346" y="274" text-anchor="middle" font-size="10.2" fill="{SLATE_700}">Nhận công (nén)</text>

  <!-- A < 0 out (bottom-right) -->
  {arrow(304, 304, 384, 304, ORANGE, "arr-orange", 3.0)}
  <text x="346" y="297" text-anchor="middle" font-size="11.5" font-weight="700" fill="{ORANGE}">A &lt; 0</text>
  <text x="346" y="318" text-anchor="middle" font-size="10.2" fill="{SLATE_700}">Sinh công (dãn)</text>

  <!-- Divider -->
  <line x1="410" y1="234" x2="410" y2="336" stroke="{SLATE_200}" stroke-width="1.6"/>

  <!-- Sign Convention & Formula Table (Right-Bottom) -->
  <rect x="424" y="236" width="302" height="100" rx="8" fill="#F8FAFC" stroke="{SLATE_200}"/>
  <text x="575" y="256" text-anchor="middle" font-size="13.5" font-weight="700" fill="{NAVY}">ΔU = A + Q</text>
  <line x1="436" y1="264" x2="714" y2="264" stroke="{SLATE_200}" stroke-width="1"/>
  <text x="434" y="282" font-size="10.4" font-weight="700" fill="{EMERALD}">• Vào hệ (+): Nhận nhiệt (Q&gt;0), Nhận công (A&gt;0)</text>
  <text x="434" y="301" font-size="10.4" font-weight="700" fill="{ROSE}">• Ra hệ (−): Tỏa nhiệt (Q&lt;0), Sinh công (A&lt;0)</text>
  <text x="434" y="321" font-size="10.4" font-weight="600" fill="{INDIGO}">• 2 cách đổi U: Thực hiện công &amp; Truyền nhiệt</text>
'''
    return wrap_svg(
        12,
        "MÔ HÌNH ĐỘNG HỌC PHÂN TỬ 3 THỂ & ĐỊNH LUẬT I NHIỆT ĐỘNG LỰC HỌC",
        body,
        "Nội năng U phụ thuộc T, V   |   Định luật I: ΔU = A + Q   |   Khí lí tưởng: U chỉ phụ thuộc T",
    )


def svg_phys_12_nhiet_chuyen_the() -> str:
    """11. Đồ thị quá trình đun nóng nước đá -> nước -> hơi + thang Celsius vs Kelvin."""
    # Heating graph in Left Panel: ox=72, oy=290 (t=-20°C at y=282, 0°C at y=250, 100°C at y=132, 120°C at y=108)
    ox, oy = 72.0, 294.0
    y_m20, y_0, y_100, y_120 = 278.0, 246.0, 132.0, 108.0
    pts = [
        (78.0, y_m20),   # A: -20°C
        (114.0, y_0),    # B: 0°C ice
        (178.0, y_0),    # C: 0°C water (fusion plateau)
        (258.0, y_100),  # D: 100°C water
        (434.0, y_100),  # E: 100°C steam (vaporization plateau — much longer since L >> lambda)
        (476.0, y_120),  # F: 120°C steam
    ]

    body = f'''
  <!-- Left Panel: Heating Curve of Water -->
  <rect x="20" y="52" width="484" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(262, 70, "1. ĐỒ THỊ ĐUN NÓNG NƯỚC ĐÁ → NƯỚC → HƠI NƯỚC", 386, 22, "#EFF6FF", BLUE, "#BFDBFE", 11.5)}

  {axes_2d(ox, oy, 54, 492, 92, 306, "Q (hoặc τ)", "t (°C)", "")}
  <!-- Horizontal reference lines at 0°C and 100°C -->
  <line x1="{ox:.1f}" y1="{y_0:.1f}" x2="486" y2="{y_0:.1f}" stroke="{SLATE_300}" stroke-width="1.2" stroke-dasharray="4 3"/>
  <line x1="{ox:.1f}" y1="{y_100:.1f}" x2="486" y2="{y_100:.1f}" stroke="{SLATE_300}" stroke-width="1.2" stroke-dasharray="4 3"/>
  <text x="{ox - 8:.1f}" y="{y_m20 + 4:.1f}" text-anchor="end" font-size="11" font-weight="700" fill="{SLATE_600}">−20</text>
  <text x="{ox - 8:.1f}" y="{y_0 + 4:.1f}" text-anchor="end" font-size="11.5" font-weight="700" fill="{ORANGE}">0°C</text>
  <text x="{ox - 8:.1f}" y="{y_100 + 4:.1f}" text-anchor="end" font-size="11.5" font-weight="700" fill="{ROSE}">100°C</text>

  <!-- Vertical drops for plateaus -->
  <line x1="114" y1="{y_0:.1f}" x2="114" y2="{oy:.1f}" stroke="{ORANGE}" stroke-width="1.2" stroke-dasharray="3 3"/>
  <line x1="178" y1="{y_0:.1f}" x2="178" y2="{oy:.1f}" stroke="{ORANGE}" stroke-width="1.2" stroke-dasharray="3 3"/>
  <line x1="258" y1="{y_100:.1f}" x2="258" y2="{oy:.1f}" stroke="{ROSE}" stroke-width="1.2" stroke-dasharray="3 3"/>
  <line x1="434" y1="{y_100:.1f}" x2="434" y2="{oy:.1f}" stroke="{ROSE}" stroke-width="1.2" stroke-dasharray="3 3"/>

  <!-- Colored Heating Segments -->
  <line x1="{pts[0][0]:.1f}" y1="{pts[0][1]:.1f}" x2="{pts[1][0]:.1f}" y2="{pts[1][1]:.1f}" stroke="{INDIGO}" stroke-width="3.6"/>
  <line x1="{pts[1][0]:.1f}" y1="{pts[1][1]:.1f}" x2="{pts[2][0]:.1f}" y2="{pts[2][1]:.1f}" stroke="{ORANGE}" stroke-width="4.2"/>
  <line x1="{pts[2][0]:.1f}" y1="{pts[2][1]:.1f}" x2="{pts[3][0]:.1f}" y2="{pts[3][1]:.1f}" stroke="{BLUE}" stroke-width="3.6"/>
  <line x1="{pts[3][0]:.1f}" y1="{pts[3][1]:.1f}" x2="{pts[4][0]:.1f}" y2="{pts[4][1]:.1f}" stroke="{ROSE}" stroke-width="4.2"/>
  <line x1="{pts[4][0]:.1f}" y1="{pts[4][1]:.1f}" x2="{pts[5][0]:.1f}" y2="{pts[5][1]:.1f}" stroke="{EMERALD}" stroke-width="3.6"/>

  <!-- Vertices A..F -->
  {dot(pts[0][0], pts[0][1], INDIGO, 4.2)}{dot(pts[1][0], pts[1][1], ORANGE, 4.6)}
  {dot(pts[2][0], pts[2][1], ORANGE, 4.6)}{dot(pts[3][0], pts[3][1], ROSE, 4.6)}
  {dot(pts[4][0], pts[4][1], ROSE, 4.6)}{dot(pts[5][0], pts[5][1], EMERALD, 4.2)}

  <!-- Segment annotations -->
  <text x="108" y="236" text-anchor="end" font-size="10.8" font-weight="700" fill="{INDIGO}">Đá nóng</text>
  <rect x="116" y="206" width="106" height="32" rx="6" fill="#FFF7ED" stroke="#FED7AA"/>
  <text x="169" y="220" text-anchor="middle" font-size="10.8" font-weight="700" fill="{ORANGE}">Nóng chảy (R+L)</text>
  <text x="169" y="233" text-anchor="middle" font-size="11" font-weight="700" fill="{NAVY}">Q = λ·m</text>

  <text x="202" y="176" text-anchor="end" font-size="11" font-weight="700" fill="{BLUE}">Nước lỏng</text>
  <text x="202" y="191" text-anchor="end" font-size="10.8" font-weight="700" fill="{BLUE}">Q = m·c·ΔT</text>

  <rect x="282" y="96" width="144" height="30" rx="6" fill="#FEF2F2" stroke="#FECDD3"/>
  <text x="354" y="110" text-anchor="middle" font-size="11" font-weight="700" fill="{ROSE}">Hóa hơi / Sôi (L+H)</text>
  <text x="354" y="123" text-anchor="middle" font-size="11.2" font-weight="700" fill="{NAVY}">Q = L·m  (t = 100°C)</text>

  <text x="466" y="102" text-anchor="middle" font-size="10.8" font-weight="700" fill="{EMERALD}">Hơi</text>

  <!-- Plateau width arrows -->
  {arrow(116, 282, 176, 282, ORANGE, "arr-orange", 1.6, both=True)}
  <text x="146" y="276" text-anchor="middle" font-size="10.5" font-weight="700" fill="{ORANGE}">λ·m</text>
  {arrow(260, 282, 432, 282, ROSE, "arr-rose", 1.6, both=True)}
  <text x="346" y="276" text-anchor="middle" font-size="11" font-weight="700" fill="{ROSE}">L·m (L ≈ 6,8·λ nên đoạn sôi dài hơn nhiều)</text>

  <rect x="34" y="314" width="456" height="24" rx="6" fill="#F8FAFC" stroke="{SLATE_200}"/>
  <text x="262" y="330" text-anchor="middle" font-size="11" font-weight="700" fill="{NAVY}">Trong khi nóng chảy hoặc sôi: Nhiệt độ KHÔNG ĐỔI (nhiệt lượng dùng phá liên kết)</text>

  <!-- Right Panel: Celsius vs Kelvin Thermometers -->
  <rect x="516" y="52" width="224" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(628, 70, "2. THANG CELSIUS & KELVIN", 204, 22, "#FFF7ED", ORANGE, "#FED7AA", 11.4)}

  <!-- Twin thermometer tubes -->
  <text x="582" y="102" text-anchor="middle" font-size="12.5" font-weight="700" fill="{BLUE}">t (°C)</text>
  <text x="674" y="102" text-anchor="middle" font-size="12.5" font-weight="700" fill="{ORANGE}">T (K)</text>

  <!-- Left tube (°C) -->
  <rect x="574" y="110" width="16" height="148" rx="8" fill="#F1F5F9" stroke="{SLATE_500}" stroke-width="1.6"/>
  <rect x="577" y="128" width="10" height="130" rx="5" fill="{BLUE}"/>
  <circle cx="582" cy="264" r="13" fill="{BLUE}" stroke="{NAVY}" stroke-width="1.8"/>

  <!-- Right tube (K) -->
  <rect x="666" y="110" width="16" height="148" rx="8" fill="#F1F5F9" stroke="{SLATE_500}" stroke-width="1.6"/>
  <rect x="669" y="128" width="10" height="130" rx="5" fill="{ORANGE}"/>
  <circle cx="674" cy="264" r="13" fill="{ORANGE}" stroke="{NAVY}" stroke-width="1.8"/>

  <!-- Aligned Reference Marks -->
  <!-- 100°C / 373.15 K at y=128 -->
  <line x1="566" y1="128" x2="690" y2="128" stroke="{ROSE}" stroke-width="1.4" stroke-dasharray="4 2"/>
  <text x="562" y="132" text-anchor="end" font-size="11" font-weight="700" fill="{ROSE}">100</text>
  <text x="694" y="132" font-size="10.8" font-weight="700" fill="{ROSE}">373,15</text>
  <text x="628" y="123" text-anchor="middle" font-size="9.8" font-weight="700" fill="{ROSE}">Nước sôi</text>

  <!-- 0°C / 273.15 K at y=184 -->
  <line x1="566" y1="184" x2="690" y2="184" stroke="{BLUE}" stroke-width="1.4" stroke-dasharray="4 2"/>
  <text x="562" y="188" text-anchor="end" font-size="11" font-weight="700" fill="{BLUE}">0</text>
  <text x="694" y="188" font-size="10.8" font-weight="700" fill="{BLUE}">273,15</text>
  <text x="628" y="179" text-anchor="middle" font-size="9.8" font-weight="700" fill="{BLUE}">Đóng băng</text>

  <!-- -273.15°C / 0 K at y=242 -->
  <line x1="566" y1="242" x2="690" y2="242" stroke="{NAVY}" stroke-width="1.4" stroke-dasharray="4 2"/>
  <text x="562" y="246" text-anchor="end" font-size="10.5" font-weight="700" fill="{NAVY}">−273</text>
  <text x="694" y="246" font-size="11" font-weight="700" fill="{NAVY}">0 K</text>
  <text x="628" y="237" text-anchor="middle" font-size="9.5" font-weight="700" fill="{NAVY}">0 tuyệt đối</text>

  <!-- Conversion formula box -->
  <rect x="526" y="286" width="204" height="50" rx="7" fill="#EEF2FF" stroke="#C7D2FE"/>
  <text x="628" y="305" text-anchor="middle" font-size="12" font-weight="700" fill="{NAVY}">T (K) = t (°C) + 273,15</text>
  <text x="628" y="325" text-anchor="middle" font-size="11.2" font-weight="700" fill="{INDIGO}">Độ biến thiên: ΔT (K) = Δt (°C)</text>
'''
    return wrap_svg(
        12,
        "NHIỆT DUNG RIÊNG, NHIỆT CHUYỂN THỂ & THANG NHIỆT ĐỘ KELVIN",
        body,
        "Thu/tỏa nhiệt: Q = m·c·ΔT   |   Nóng chảy: Q = λ·m   |   Hóa hơi: Q = L·m   |   Nước: c = 4200 J/(kg·K)",
    )


def svg_phys_12_kntt_2() -> str:
    """12. Hệ 3 đồ thị đẳng quá trình khí lí tưởng trên (p,V), (V,T), (p,T)."""
    # Panel 1: (p, V) ox=56, oy=246
    ox1, oy1 = 56.0, 246.0
    iso_t1 = curve_path(lambda v: 26.0 / v, 0.22, 1.85, lambda v, p: (ox1 + v * 92.0, oy1 - p * 1.15), n=70, y_bounds=(0, 125))
    iso_t2 = curve_path(lambda v: 50.0 / v, 0.42, 1.92, lambda v, p: (ox1 + v * 92.0, oy1 - p * 1.15), n=70, y_bounds=(0, 125))

    # Panel 2: (V, T) ox=300, oy=246
    ox2, oy2 = 300.0, 246.0

    # Panel 3: (p, T) ox=544, oy=246
    ox3, oy3 = 544.0, 246.0

    body = f'''
  <!-- Panel 1: (p, V) Plane -->
  <rect x="20" y="52" width="232" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(136, 70, "1. ĐẲNG NHIỆT — HỆ (p, V)", 210, 22, "#EFF6FF", BLUE, "#BFDBFE", 11.4)}
  {axes_2d(ox1, oy1, 44, 240, 96, 260, "V", "p", "O")}
  <!-- Hyperbolas T1, T2 -->
  <path d="{iso_t1}" fill="none" stroke="{BLUE}" stroke-width="2.8"/>
  <path d="{iso_t2}" fill="none" stroke="{INDIGO}" stroke-width="2.8"/>
  <text x="172" y="210" font-size="11.5" font-weight="700" fill="{BLUE}">T₁</text>
  <text x="196" y="176" font-size="11.5" font-weight="700" fill="{INDIGO}">T₂ &gt; T₁</text>
  <!-- Mini isobaric & isochoric reference arrows -->
  {arrow(94, 146, 152, 146, ORANGE, "arr-orange", 2.0, dash="5 3")}
  <text x="155" y="143" font-size="10" font-weight="700" fill="{ORANGE}">p=const</text>
  {arrow(124, 228, 124, 176, EMERALD, "arr-emerald", 2.0, dash="5 3")}
  <text x="128" y="224" font-size="10" font-weight="700" fill="{EMERALD}">V=const</text>

  <rect x="30" y="270" width="212" height="66" rx="7" fill="#EFF6FF"/>
  <text x="136" y="289" text-anchor="middle" font-size="12" font-weight="700" fill="{BLUE}">Định luật Boyle (T = const)</text>
  <text x="136" y="309" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">p₁·V₁ = p₂·V₂</text>
  <text x="136" y="327" text-anchor="middle" font-size="10.5" fill="{SLATE_600}">Đường đẳng nhiệt là Hypebol</text>

  <!-- Panel 2: (V, T) Plane -->
  <rect x="264" y="52" width="232" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(380, 70, "2. ĐẲNG ÁP — HỆ (V, T)", 210, 22, "#FFF7ED", ORANGE, "#FED7AA", 11.4)}
  {axes_2d(ox2, oy2, 288, 484, 96, 260, "T (K)", "V", "0")}
  <!-- Isobars through origin: dashed near 0 K, solid for real gas -->
  <!-- p1 (smaller p -> steeper slope) -->
  <line x1="{ox2:.1f}" y1="{oy2:.1f}" x2="342" y2="196" stroke="{ORANGE}" stroke-width="2" stroke-dasharray="4 3"/>
  <line x1="342" y1="196" x2="418" y2="106" stroke="{ORANGE}" stroke-width="3"/>
  <text x="418" y="102" font-size="11.5" font-weight="700" fill="{ORANGE}">p₁</text>
  <!-- p2 > p1 (larger p -> flatter slope) -->
  <line x1="{ox2:.1f}" y1="{oy2:.1f}" x2="354" y2="216" stroke="{AMBER}" stroke-width="2" stroke-dasharray="4 3"/>
  <line x1="354" y1="216" x2="464" y2="154" stroke="{AMBER}" stroke-width="3"/>
  <text x="466" y="150" text-anchor="end" font-size="11.5" font-weight="700" fill="{AMBER}">p₂ &gt; p₁</text>
  <!-- Vertical T=const dashed line -->
  <line x1="404" y1="123" x2="404" y2="246" stroke="{BLUE}" stroke-width="1.5" stroke-dasharray="4 3"/>
  <text x="408" y="236" font-size="10" font-weight="700" fill="{BLUE}">T=const</text>

  <rect x="274" y="270" width="212" height="66" rx="7" fill="#FFF7ED"/>
  <text x="380" y="289" text-anchor="middle" font-size="12" font-weight="700" fill="{ORANGE}">Định luật Charles (p = const)</text>
  <text x="380" y="309" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">V₁ / T₁ = V₂ / T₂</text>
  <text x="380" y="327" text-anchor="middle" font-size="10.5" fill="{SLATE_600}">V = (nR/p)·T  (p lớn ⇒ dốc nhỏ)</text>

  <!-- Panel 3: (p, T) Plane -->
  <rect x="508" y="52" width="232" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(624, 70, "3. ĐẲNG TÍCH — HỆ (p, T)", 210, 22, "#ECFDF5", EMERALD, "#A7F3D0", 11.4)}
  {axes_2d(ox3, oy3, 532, 728, 96, 260, "T (K)", "p", "0")}
  <!-- Isochores through origin -->
  <!-- V1 (smaller V -> steeper slope) -->
  <line x1="{ox3:.1f}" y1="{oy3:.1f}" x2="586" y2="196" stroke="{EMERALD}" stroke-width="2" stroke-dasharray="4 3"/>
  <line x1="586" y1="196" x2="662" y2="106" stroke="{EMERALD}" stroke-width="3"/>
  <text x="662" y="102" font-size="11.5" font-weight="700" fill="{EMERALD}">V₁</text>
  <!-- V2 > V1 (larger V -> flatter slope) -->
  <line x1="{ox3:.1f}" y1="{oy3:.1f}" x2="598" y2="216" stroke="{TEAL}" stroke-width="2" stroke-dasharray="4 3"/>
  <line x1="598" y1="216" x2="708" y2="154" stroke="{TEAL}" stroke-width="3"/>
  <text x="712" y="150" text-anchor="end" font-size="11.5" font-weight="700" fill="{TEAL}">V₂ &gt; V₁</text>
  <!-- Horizontal p=const dashed -->
  <line x1="544" y1="186" x2="652" y2="186" stroke="{ORANGE}" stroke-width="1.5" stroke-dasharray="4 3"/>
  <text x="688" y="190" text-anchor="middle" font-size="10" font-weight="700" fill="{ORANGE}">p=const</text>

  <rect x="518" y="270" width="212" height="66" rx="7" fill="#ECFDF5"/>
  <text x="624" y="289" text-anchor="middle" font-size="12" font-weight="700" fill="{EMERALD}">Đẳng tích (V = const)</text>
  <text x="624" y="309" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">p₁ / T₁ = p₂ / T₂</text>
  <text x="624" y="327" text-anchor="middle" font-size="10.5" fill="{SLATE_600}">p = (nR/V)·T  (V lớn ⇒ dốc nhỏ)</text>
'''
    return wrap_svg(
        12,
        "BA ĐẲNG QUÁ TRÌNH KHÍ LÍ TƯỞNG TRÊN HỆ TỌA ĐỘ (p,V), (V,T), (p,T)",
        body,
        "Phương trình trạng thái: p₁V₁/T₁ = p₂V₂/T₂   |   Clapeyron: p·V = n·R·T (R = 8,31 J/mol·K, T theo Kelvin)",
    )


def svg_phys_12_ctst_2() -> str:
    """13. Va chạm đàn hồi phân tử khí lên thành bình, p = 1/3 μ m v̄² & E_đ = 3/2 kT."""
    # 3D cube in Left Panel
    # Front face: x in [58..224], y in [142..292]; depth offset dx=+64, dy=-42
    fx1, fx2, fy1, fy2 = 58.0, 224.0, 142.0, 292.0
    dx, dy = 64.0, -42.0
    bx1, bx2, by1, by2 = fx1 + dx, fx2 + dx, fy1 + dy, fy2 + dy

    # Mini Maxwell speed distribution curves in Right-Bottom
    mox, moy = 446.0, 324.0
    # T1 (cooler: narrower, taller peak at v=1.0)
    mx_t1 = curve_path(
        lambda v: (v * v) * math.exp(-v * v) * 2.718,
        0.0,
        2.8,
        lambda v, f: (mox + v * 88.0, moy - f * 52.0),
        n=60,
    )
    # T2 > T1 (hotter: wider, peak shifted right)
    mx_t2 = curve_path(
        lambda v: 0.62 * (v * v / 1.8) * math.exp(-v * v / 1.8) * 2.718,
        0.0,
        3.0,
        lambda v, f: (mox + v * 88.0, moy - f * 52.0),
        n=60,
    )

    body = f'''
  <!-- Left Panel: 3D Gas Box & Elastic Wall Collision -->
  <rect x="20" y="52" width="376" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(208, 70, "1. MÔ HÌNH VA CHẠM ĐÀN HỒI LÊN THÀNH BÌNH", 322, 22, "#EFF6FF", BLUE, "#BFDBFE", 11.5)}

  <!-- Back hidden edges -->
  <line x1="{bx1:.1f}" y1="{by1:.1f}" x2="{bx1:.1f}" y2="{by2:.1f}" stroke="{SLATE_300}" stroke-width="1.4" stroke-dasharray="5 3"/>
  <line x1="{bx1:.1f}" y1="{by2:.1f}" x2="{bx2:.1f}" y2="{by2:.1f}" stroke="{SLATE_300}" stroke-width="1.4" stroke-dasharray="5 3"/>
  <line x1="{fx1:.1f}" y1="{fy2:.1f}" x2="{bx1:.1f}" y2="{by2:.1f}" stroke="{SLATE_300}" stroke-width="1.4" stroke-dasharray="5 3"/>

  <!-- Highlighted Right Wall S = l^2 -->
  <polygon points="{fx2:.1f},{fy1:.1f} {bx2:.1f},{by1:.1f} {bx2:.1f},{by2:.1f} {fx2:.1f},{fy2:.1f}" fill="#FFEDD5" fill-opacity="0.72" stroke="{ORANGE}" stroke-width="2.2"/>
  <text x="{fx2 + 34:.1f}" y="{by1 + 26:.1f}" text-anchor="middle" font-size="11.5" font-weight="700" fill="{ORANGE}">Thành S</text>

  <!-- Visible Cube Edges -->
  <rect x="{fx1:.1f}" y="{fy1:.1f}" width="{fx2 - fx1:.1f}" height="{fy2 - fy1:.1f}" fill="#EFF6FF" fill-opacity="0.22" stroke="{NAVY}" stroke-width="2"/>
  <line x1="{fx1:.1f}" y1="{fy1:.1f}" x2="{bx1:.1f}" y2="{by1:.1f}" stroke="{NAVY}" stroke-width="2"/>
  <line x1="{bx1:.1f}" y1="{by1:.1f}" x2="{bx2:.1f}" y2="{by1:.1f}" stroke="{NAVY}" stroke-width="2"/>
  <text x="{(fx1 + fx2) / 2:.1f}" y="{fy2 + 16:.1f}" text-anchor="middle" font-size="12" font-weight="700" font-style="italic" fill="{NAVY}">l</text>
  <text x="{fx1 - 12:.1f}" y="{(fy1 + fy2) / 2:.1f}" text-anchor="middle" font-size="12" font-weight="700" font-style="italic" fill="{NAVY}">l</text>

  <!-- Ambient gas molecules -->
  {arrow(92, 186, 122, 166, BLUE, "arr-blue", 1.8)}{dot(92, 186, BLUE, 5.5)}
  {arrow(112, 256, 86, 232, TEAL, "arr-teal", 1.8)}{dot(112, 256, TEAL, 5.5)}
  {arrow(156, 266, 188, 250, INDIGO, "arr-indigo", 1.8)}{dot(156, 266, INDIGO, 5.5)}
  {arrow(146, 166, 174, 184, TEAL, "arr-teal", 1.8)}{dot(146, 166, TEAL, 5.5)}

  <!-- Featured Elastic Collision Molecule hitting right wall at (256, 198) -->
  {arrow(168, 192, 246, 192, BLUE, "arr-blue", 2.8)}
  <text x="206" y="184" text-anchor="middle" font-size="11.5" font-weight="700" fill="{BLUE}">+vₓ (tới)</text>
  {arrow(246, 210, 168, 210, ROSE, "arr-rose", 2.8)}
  <text x="206" y="226" text-anchor="middle" font-size="11.5" font-weight="700" fill="{ROSE}">−vₓ (bật lại)</text>
  <!-- Collision spark & molecule -->
  <circle cx="256" cy="201" r="8.5" fill="{ORANGE}" stroke="#FFFFFF" stroke-width="1.8"/>
  <text x="256" y="205" text-anchor="middle" font-size="10.5" font-weight="700" fill="#FFFFFF">m</text>
  <!-- Pressure force F on wall -->
  {arrow(268, 201, 344, 201, ORANGE, "arr-orange", 3.4)}
  <text x="348" y="193" font-size="12" font-weight="700" fill="{ORANGE}">F_tác dụng</text>
  <text x="348" y="214" font-size="11" font-weight="700" fill="{NAVY}">p = F / S</text>

  <rect x="30" y="312" width="356" height="26" rx="6" fill="#FFF7ED"/>
  <text x="208" y="329" text-anchor="middle" font-size="11.2" font-weight="700" fill="{NAVY}">Mỗi va chạm đàn hồi: |Δpₓ| = 2m|vₓ| · Mật độ μ = N/V</text>

  <!-- Right Panel: Core Kinetic Theory Equations & Speed Distribution -->
  <rect x="408" y="52" width="332" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(574, 70, "2. ÁP SUẤT ĐỘNG HỌC & ĐỘNG NĂNG TRUNG BÌNH", 306, 22, "#EEF2FF", INDIGO, "#C7D2FE", 11.2)}

  <!-- Card 1: Pressure -->
  <rect x="420" y="90" width="308" height="58" rx="8" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.4"/>
  <text x="574" y="109" text-anchor="middle" font-size="11.5" font-weight="700" fill="{BLUE}">Công thức cơ bản áp suất chất khí</text>
  <text x="574" y="135" text-anchor="middle" font-size="15.5" font-weight="700" fill="{NAVY}">p = ⅓ · μ · m · v̄²  =  ⅔ · μ · E_đ</text>

  <!-- Card 2: Average Kinetic Energy -->
  <rect x="420" y="156" width="308" height="66" rx="8" fill="#FFF7ED" stroke="#FED7AA" stroke-width="1.4"/>
  <text x="574" y="175" text-anchor="middle" font-size="11.5" font-weight="700" fill="{ORANGE}">Động năng tịnh tiến trung bình (chỉ phụ thuộc T)</text>
  <text x="574" y="198" text-anchor="middle" font-size="15" font-weight="700" fill="{NAVY}">E_đ = ½ m v̄² = (3/2) · k · T</text>
  <text x="574" y="215" text-anchor="middle" font-size="10.6" font-weight="600" fill="{SLATE_700}">Hằng số Boltzmann: k = R/N_A ≈ 1,38·10⁻²³ J/K</text>

  <!-- Card 3: Maxwell Speed Distribution inset -->
  <rect x="420" y="230" width="308" height="106" rx="8" fill="#F8FAFC" stroke="{SLATE_200}"/>
  <text x="574" y="247" text-anchor="middle" font-size="11" font-weight="700" fill="{EMERALD}">Phân bố tốc độ phân tử khi tăng nhiệt độ (T₂ &gt; T₁)</text>
  {axes_2d(mox, moy, 436, 716, 256, 332, "v", "f(v)", "0")}
  <path d="{mx_t1}" fill="none" stroke="{BLUE}" stroke-width="2.5"/>
  <path d="{mx_t2}" fill="none" stroke="{ORANGE}" stroke-width="2.5"/>
  <text x="536" y="268" font-size="10.6" font-weight="700" fill="{BLUE}">T₁ (thấp)</text>
  <text x="720" y="286" text-anchor="end" font-size="10.6" font-weight="700" fill="{ORANGE}">T₂ &gt; T₁ (nhanh hơn)</text>
'''
    return wrap_svg(
        12,
        "MÔ HÌNH ĐỘNG HỌC CHẤT KHÍ — ÁP SUẤT & ĐỘNG NĂNG PHÂN TỬ",
        body,
        "p = ⅓ μ m v̄²   |   E_đ = (3/2)kT   |   p = μ k T   |   Tốc độ căn quân phương: v_rms = √(3kT/m) = √(3RT/M)",
    )


def svg_phys_12_kntt_3() -> str:
    """14. Đường sức từ, Quy tắc bàn tay trái xác định Lực từ F = BIl sinα & Cân bằng khung dây."""
    # Panel 2: Left-Hand Rule + 3D vector triad (F, B, I)
    # Triad origin at (358, 224)
    ox, oy = 358.0, 224.0

    # Panel 3: Balanced rectangular frame in uniform B into page (⊗)
    bx_marks: List[str] = []
    for mx in (566, 608, 650, 692):
        for my in (200, 232, 264):
            bx_marks.append(
                f'<circle cx="{mx}" cy="{my}" r="6.5" fill="none" stroke="{TEAL}" stroke-width="1.3"/>'
                f'<line x1="{mx - 4}" y1="{my - 4}" x2="{mx + 4}" y2="{my + 4}" stroke="{TEAL}" stroke-width="1.3"/>'
                f'<line x1="{mx + 4}" y1="{my - 4}" x2="{mx - 4}" y2="{my + 4}" stroke="{TEAL}" stroke-width="1.3"/>'
            )

    body = f'''
  <!-- Panel 1: Magnetic Field Lines (Bar Magnet + Straight Current) -->
  <rect x="20" y="52" width="228" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(134, 70, "1. ĐƯỜNG SỨC TỪ (B)", 188, 22, "#EFF6FF", BLUE, "#BFDBFE", 11.4)}

  <!-- Bar Magnet N-S -->
  <rect x="64" y="130" width="70" height="32" rx="4" fill="{ROSE}"/><text x="99" y="151" text-anchor="middle" font-size="14" font-weight="700" fill="#FFFFFF">N</text>
  <rect x="134" y="130" width="70" height="32" rx="4" fill="{BLUE}"/><text x="169" y="151" text-anchor="middle" font-size="14" font-weight="700" fill="#FFFFFF">S</text>
  <!-- Field loops emerging from N to S -->
  <path d="M 86 130 C 86 84, 182 84, 182 130" fill="none" stroke="{TEAL}" stroke-width="2" marker-end="url(#arr-teal)"/>
  <path d="M 72 130 C 60 66, 208 66, 196 130" fill="none" stroke="{TEAL}" stroke-width="1.6" stroke-dasharray="4 2"/>
  <path d="M 86 162 C 86 208, 182 208, 182 162" fill="none" stroke="{TEAL}" stroke-width="2" marker-end="url(#arr-teal)"/>
  <text x="134" y="212" text-anchor="middle" font-size="10.8" font-weight="700" fill="{TEAL}">Ngoài nam châm: Ra Bắc (N) → Vào Nam (S)</text>

  <line x1="34" y1="224" x2="234" y2="224" stroke="{SLATE_200}" stroke-width="1.4"/>

  <!-- Straight wire current out of page (⊙) & circular B lines -->
  <circle cx="134" cy="274" r="36" fill="none" stroke="{BLUE}" stroke-width="1.8" stroke-dasharray="5 3"/>
  <circle cx="134" cy="274" r="22" fill="none" stroke="{BLUE}" stroke-width="2"/>
  <path d="M 156 274 A 22 22 0 0 0 134 252" fill="none" stroke="{BLUE}" stroke-width="2.2" marker-end="url(#arr-blue)"/>
  <circle cx="134" cy="274" r="8" fill="#FFF7ED" stroke="{ORANGE}" stroke-width="2"/>
  <circle cx="134" cy="274" r="3" fill="{ORANGE}"/>
  <text x="180" y="258" font-size="11" font-weight="700" fill="{ORANGE}">I (⊙ ra)</text>
  <text x="176" y="278" font-size="11" font-weight="700" fill="{BLUE}">B (↺)</text>
  <text x="134" y="330" text-anchor="middle" font-size="10.8" font-weight="700" fill="{NAVY}">Quy tắc nắm tay phải (dòng thẳng)</text>

  <!-- Panel 2: Left-Hand Rule & Magnetic Force F = BIl sin(alpha) -->
  <rect x="260" y="52" width="244" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(382, 70, "2. QUY TẮC BÀN TAY TRÁI & LỰC TỪ", 224, 22, "#FFF7ED", ORANGE, "#FED7AA", 11.2)}

  <!-- Plane containing I and B (isometric parallelogram) -->
  <polygon points="292,256 418,256 474,196 348,196" fill="#F0FDFA" stroke="{TEAL}" stroke-width="1.4" stroke-dasharray="4 3"/>
  <text x="454" y="208" text-anchor="end" font-size="10" font-weight="700" fill="{TEAL}">mp(I, B)</text>

  <!-- B vector (along perspective depth) -->
  {arrow(ox, oy, ox + 74, oy - 36, TEAL, "arr-teal", 3.0)}
  <text x="{ox + 80:.1f}" y="{oy - 36:.1f}" font-size="13" font-weight="700" fill="{TEAL}">B</text>

  <!-- Current segment I·l (horizontal right) -->
  {arrow(ox - 54, oy + 12, ox + 86, oy + 12, ORANGE, "arr-orange", 3.4)}
  <text x="{ox + 92:.1f}" y="{oy + 16:.1f}" font-size="12.5" font-weight="700" fill="{ORANGE}">I·l</text>

  <!-- Angle alpha between I and B -->
  <path d="M {ox + 34:.1f} {oy + 12:.1f} A 34 34 0 0 0 {ox + 28:.1f} {oy - 14:.1f}" fill="none" stroke="{INDIGO}" stroke-width="2"/>
  <text x="{ox + 42:.1f}" y="{oy + 4:.1f}" font-size="12" font-weight="700" fill="{INDIGO}">α</text>

  <!-- Magnetic Force F perpendicular upward -->
  {arrow(ox, oy, ox, oy - 110, ROSE, "arr-rose", 3.6)}
  {right_angle_mark(ox, oy, ox, oy - 24, ox + 28, oy, 9.0, ROSE, 1.5)}
  <text x="{ox + 10:.1f}" y="{oy - 100:.1f}" font-size="13.5" font-weight="700" fill="{ROSE}">F_từ ⊥ mp(I, B)</text>
  {dot(ox, oy, NAVY, 4.8)}

  <!-- Left-Hand Rule concise mnemonic -->
  <rect x="272" y="268" width="220" height="68" rx="7" fill="#FFF7ED" stroke="#FED7AA"/>
  <text x="382" y="286" text-anchor="middle" font-size="12.5" font-weight="700" fill="{NAVY}">F = B · I · l · sinα</text>
  <text x="382" y="304" text-anchor="middle" font-size="10.5" font-weight="700" fill="{TEAL}">• B đâm vào lòng bàn tay trái</text>
  <text x="382" y="319" text-anchor="middle" font-size="10.5" font-weight="700" fill="{ORANGE}">• Cổ tay → ngón tay: chiều I</text>
  <text x="382" y="332" text-anchor="middle" font-size="10.5" font-weight="700" fill="{ROSE}">• Ngón cái choãi 90°: chiều F_từ</text>

  <!-- Panel 3: Wire Frame Balance Setup -->
  <rect x="516" y="52" width="224" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(628, 70, "3. CÂN BẰNG KHUNG DÂY ĐO B", 206, 22, "#ECFDF5", EMERALD, "#A7F3D0", 11.2)}

  <!-- Force Sensor / Scale at top -->
  <rect x="588" y="92" width="80" height="28" rx="6" fill="#EFF6FF" stroke="{NAVY}" stroke-width="2"/>
  <text x="628" y="110" text-anchor="middle" font-size="11" font-weight="700" fill="{NAVY}">Lực kế (T)</text>
  <line x1="628" y1="120" x2="628" y2="146" stroke="{NAVY}" stroke-width="2.2"/>

  <!-- Uniform B region -->
  <rect x="546" y="182" width="164" height="100" rx="8" fill="#F0FDFA" stroke="{TEAL}" stroke-width="1.6" stroke-dasharray="5 3"/>
  {"".join(bx_marks)}
  <text x="704" y="176" text-anchor="end" font-size="11" font-weight="700" fill="{TEAL}">Từ trường đều B (⊗)</text>

  <!-- Rectangular wire frame -->
  <rect x="580" y="146" width="96" height="92" fill="none" stroke="{ORANGE}" stroke-width="3"/>
  <!-- Current arrow on bottom horizontal wire l (going left -> right => F upward; going right -> left => F downward!) -->
  <!-- Let current go RIGHT->LEFT on bottom edge so with B into page (⊗), Left-Hand Rule gives F DOWNWARD!
       Check: B into page (palm faces viewer), fingers point LEFT (I from right to left), thumb points DOWN!
       YES! 100% physically verified! -->
  {arrow(654, 238, 602, 238, ORANGE, "arr-orange", 2.8)}
  <text x="628" y="254" text-anchor="middle" font-size="11" font-weight="700" fill="{ORANGE}">I (l, N vòng)</text>

  <!-- Force arrows on frame -->
  {arrow(628, 146, 628, 124, EMERALD, "arr-emerald", 2.4)}
  <text x="638" y="138" font-size="11" font-weight="700" fill="{EMERALD}">T</text>
  {arrow(628, 240, 628, 276, ROSE, "arr-rose", 2.8)}
  <text x="638" y="274" font-size="11" font-weight="700" fill="{ROSE}">F_từ</text>

  <!-- Formula box -->
  <rect x="526" y="290" width="204" height="46" rx="7" fill="#ECFDF5" stroke="#A7F3D0"/>
  <text x="628" y="309" text-anchor="middle" font-size="11.5" font-weight="700" fill="{NAVY}">Cân bằng: T = P + N·B·I·l</text>
  <text x="628" y="327" text-anchor="middle" font-size="11.5" font-weight="700" fill="{EMERALD}">⇒  B = ΔF / (N·I·l)  (Tesla)</text>
'''
    return wrap_svg(
        12,
        "TỪ TRƯỜNG, QUY TẮC BÀN TAY TRÁI & LỰC TỪ TÁC DỤNG LÊN DÂY DẪN",
        body,
        "Lực từ: F = B·I·l·sinα   |   Cảm ứng từ B đơn vị Tesla (T = N/(A·m))   |   Nếu I ∥ B (α=0°,180°) ⇒ F = 0",
    )


def svg_phys_12_cam_ung_ac() -> str:
    """15. Faraday-Lenz, dòng điện xoay chiều hình sin i(t), máy biến áp & sóng điện từ."""
    # Q2 Top-Right: AC Sine wave i(t) = I0 cos(2*pi*t/T) over 1.25 T
    ac_ox, ac_oy = 424.0, 128.0
    ac_amp = 40.0
    ac_T = 180.0
    ac_curve = curve_path(
        lambda u: math.sin(2.0 * math.pi * u),
        0.0,
        1.45,
        lambda u, y: (ac_ox + u * ac_T, ac_oy - y * ac_amp),
        n=90,
    )
    rms_y = ac_oy - ac_amp / math.sqrt(2.0)

    # Q4 Bottom-Right: Electromagnetic wave (E vertical orange, B slanted blue)
    em_x0, em_y0 = 422.0, 278.0
    em_len = 264.0
    em_e_curve = curve_path(
        lambda u: math.sin(2.0 * math.pi * 1.5 * u),
        0.0,
        1.0,
        lambda u, y: (em_x0 + u * em_len, em_y0 - y * 36.0),
        n=90,
    )
    em_b_curve = curve_path(
        lambda u: math.sin(2.0 * math.pi * 1.5 * u),
        0.0,
        1.0,
        lambda u, y: (em_x0 + u * em_len - y * 18.0, em_y0 + y * 16.0),
        n=90,
    )
    em_vecs: List[str] = []
    for k in range(1, 15):
        u = k / 15.0
        s = math.sin(2.0 * math.pi * 1.5 * u)
        if abs(s) < 0.25:
            continue
        px = em_x0 + u * em_len
        em_vecs.append(f'<line x1="{px:.1f}" y1="{em_y0:.1f}" x2="{px:.1f}" y2="{em_y0 - s * 35.0:.1f}" stroke="{ORANGE}" stroke-width="1.4" stroke-opacity="0.7"/>')
        em_vecs.append(f'<line x1="{px:.1f}" y1="{em_y0:.1f}" x2="{px - s * 17.5:.1f}" y2="{em_y0 + s * 15.5:.1f}" stroke="{BLUE}" stroke-width="1.4" stroke-opacity="0.7"/>')

    # Solenoid coils in Q1 (x=196..304, y=102..152)
    sol_loops: List[str] = []
    for k in range(6):
        lx = 204 + k * 17
        sol_loops.append(f'<ellipse cx="{lx}" cy="126" rx="7" ry="24" fill="none" stroke="{ORANGE}" stroke-width="2.4"/>')

    body = f'''
  <!-- Q1 Top-Left: Faraday-Lenz Induction -->
  <rect x="20" y="52" width="354" height="142" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(197, 68, "1. ĐỊNH LUẬT FARADAY – LENZ (CẢM ỨNG ĐT)", 312, 21, "#EFF6FF", BLUE, "#BFDBFE", 11.2)}

  <!-- Bar Magnet moving right toward solenoid -->
  <rect x="38" y="112" width="44" height="28" rx="3" fill="{BLUE}"/><text x="60" y="131" text-anchor="middle" font-size="13" font-weight="700" fill="#FFFFFF">S</text>
  <rect x="82" y="112" width="44" height="28" rx="3" fill="{ROSE}"/><text x="104" y="131" text-anchor="middle" font-size="13" font-weight="700" fill="#FFFFFF">N</text>
  {arrow(128, 126, 174, 126, NAVY, "arr-navy", 2.6)}
  <text x="154" y="103" text-anchor="middle" font-size="11" font-weight="700" fill="{NAVY}">v (lại gần)</text>

  <!-- Solenoid -->
  <rect x="196" y="106" width="102" height="40" rx="6" fill="#F8FAFC" stroke="{SLATE_300}"/>
  {"".join(sol_loops)}
  <!-- Opposing induced field B_c pointing LEFT -->
  {arrow(276, 94, 212, 94, ROSE, "arr-rose", 2.2)}
  <text x="244" y="90" text-anchor="middle" font-size="10.5" font-weight="700" fill="{ROSE}">B_c chống lại ΔΦ</text>
  <!-- Galvanometer G -->
  <polyline points="204,150 204,166 318,166 318,144" fill="none" stroke="{SLATE_700}" stroke-width="1.8"/>
  <polyline points="289,150 289,158 334,158 334,144" fill="none" stroke="{SLATE_700}" stroke-width="1.8"/>
  <circle cx="334" cy="126" r="18" fill="#ECFDF5" stroke="{EMERALD}" stroke-width="2.2"/>
  <text x="334" y="131" text-anchor="middle" font-size="13" font-weight="700" fill="{EMERALD}">G</text>
  <text x="197" y="185" text-anchor="middle" font-size="11" font-weight="700" fill="{NAVY}">Φ = N·B·S·cosα   |   e_c = −ΔΦ/Δt</text>

  <!-- Q2 Top-Right: AC Sine Wave i(t) -->
  <rect x="386" y="52" width="354" height="142" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(563, 68, "2. DÒNG ĐIỆN XOAY CHIỀU HÌNH SIN i(t)", 296, 21, "#FFF7ED", ORANGE, "#FED7AA", 11.2)}
  {axes_2d(ac_ox, ac_oy, 412, 718, 84, 178, "t", "i", "O")}
  <!-- RMS horizontal dashed line -->
  <line x1="{ac_ox:.1f}" y1="{rms_y:.1f}" x2="700" y2="{rms_y:.1f}" stroke="{EMERALD}" stroke-width="1.6" stroke-dasharray="5 3"/>
  <text x="698" y="{rms_y - 4:.1f}" text-anchor="end" font-size="10.8" font-weight="700" fill="{EMERALD}">I = I₀/√2 (Hiệu dụng)</text>
  <!-- Sine curve -->
  <path d="{ac_curve}" fill="none" stroke="{BLUE}" stroke-width="3"/>
  <!-- Ticks I0, -I0, T/2, T -->
  <text x="{ac_ox - 6:.1f}" y="{ac_oy - ac_amp + 4:.1f}" text-anchor="end" font-size="10.5" font-weight="700" fill="{BLUE}">+I₀</text>
  <text x="{ac_ox - 6:.1f}" y="{ac_oy + ac_amp + 4:.1f}" text-anchor="end" font-size="10.5" font-weight="700" fill="{BLUE}">−I₀</text>
  {dot(ac_ox + ac_T * 0.5, ac_oy, ORANGE, 3.8)}
  {dot(ac_ox + ac_T, ac_oy, ORANGE, 3.8)}
  <text x="{ac_ox + ac_T * 0.5:.1f}" y="{ac_oy + 15:.1f}" text-anchor="middle" font-size="10.5" font-weight="700" fill="{ORANGE}">T/2</text>
  <text x="{ac_ox + ac_T:.1f}" y="{ac_oy + 15:.1f}" text-anchor="middle" font-size="10.5" font-weight="700" fill="{ORANGE}">T</text>
  <text x="563" y="186" text-anchor="middle" font-size="10.6" font-weight="700" fill="{NAVY}">i = I₀cos(ωt+φ) · U = U₀/√2 · f = 50 Hz (T=0,02s)</text>

  <!-- Q3 Bottom-Left: Ideal Transformer -->
  <rect x="20" y="202" width="354" height="144" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(197, 218, "3. MÁY BIẾN ÁP LÍ TƯỞNG (KHÔNG ĐỔI f)", 298, 21, "#ECFDF5", EMERALD, "#A7F3D0", 11.2)}
  <!-- Iron Core -->
  <rect x="116" y="242" width="162" height="72" rx="6" fill="{SLATE_200}" stroke="{SLATE_600}" stroke-width="2"/>
  <rect x="142" y="258" width="110" height="40" rx="3" fill="#FFFFFF" stroke="{SLATE_500}" stroke-width="1.5"/>
  <!-- Flux loop inside core -->
  <rect x="129" y="250" width="136" height="56" rx="4" fill="none" stroke="{TEAL}" stroke-width="1.6" stroke-dasharray="5 3"/>
  <text x="197" y="282" text-anchor="middle" font-size="11.5" font-weight="700" fill="{TEAL}">Từ thông Φ chung</text>
  <!-- Primary Coil N1 (left, 4 turns) -->
  <g stroke="{BLUE}" stroke-width="2.8" fill="none">
    <path d="M 106 254 H 146 M 106 266 H 146 M 106 278 H 146 M 106 290 H 146 M 106 302 H 146"/>
  </g>
  <line x1="68" y1="254" x2="106" y2="254" stroke="{BLUE}" stroke-width="2"/>
  <line x1="68" y1="302" x2="106" y2="302" stroke="{BLUE}" stroke-width="2"/>
  <text x="66" y="282" text-anchor="end" font-size="11.5" font-weight="700" fill="{BLUE}">u₁, N₁</text>
  <!-- Secondary Coil N2 (right, 6 turns) -->
  <g stroke="{ORANGE}" stroke-width="2.6" fill="none">
    <path d="M 248 250 H 288 M 248 260 H 288 M 248 270 H 288 M 248 280 H 288 M 248 290 H 288 M 248 300 H 288"/>
  </g>
  <line x1="288" y1="250" x2="320" y2="250" stroke="{ORANGE}" stroke-width="2"/>
  <line x1="288" y1="300" x2="320" y2="300" stroke="{ORANGE}" stroke-width="2"/>
  <text x="324" y="280" font-size="11.5" font-weight="700" fill="{ORANGE}">u₂, N₂</text>
  <text x="197" y="335" text-anchor="middle" font-size="12" font-weight="700" fill="{NAVY}">U₁ / U₂ = N₁ / N₂ = I₂ / I₁   (Tăng áp: N₂ &gt; N₁)</text>

  <!-- Q4 Bottom-Right: Electromagnetic Wave (E, B, v) -->
  <rect x="386" y="202" width="354" height="144" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(563, 218, "4. SÓNG ĐIỆN TỪ (E ⊥ B ⊥ v, CÙNG PHA)", 306, 21, "#EEF2FF", INDIGO, "#C7D2FE", 11.2)}
  <!-- Propagation axis v -->
  {arrow(412, em_y0, 718, em_y0, NAVY, "arr-navy", 2.2)}
  <text x="722" y="{em_y0 + 4:.1f}" font-size="12" font-weight="700" font-style="italic" fill="{NAVY}">v</text>
  <!-- E and B axes at origin -->
  {arrow(em_x0, em_y0, em_x0, em_y0 - 44, ORANGE, "arr-orange", 2.0)}
  {arrow(em_x0, em_y0, em_x0 - 24, em_y0 + 22, BLUE, "arr-blue", 2.0)}
  <text x="{em_x0 - 12:.1f}" y="{em_y0 - 38:.1f}" font-size="11.5" font-weight="700" fill="{ORANGE}">E</text>
  <text x="{em_x0 - 26:.1f}" y="{em_y0 + 34:.1f}" font-size="11.5" font-weight="700" fill="{BLUE}">B</text>
  <!-- Wave vectors and envelopes -->
  {"".join(em_vecs)}
  <path d="{em_e_curve}" fill="none" stroke="{ORANGE}" stroke-width="2.6"/>
  <path d="{em_b_curve}" fill="none" stroke="{BLUE}" stroke-width="2.4" stroke-dasharray="5 2"/>
  <text x="563" y="335" text-anchor="middle" font-size="10.8" font-weight="700" fill="{NAVY}">Sóng ngang · Chân không: c = 3·10⁸ m/s, λ = c/f</text>
'''
    return wrap_svg(
        12,
        "CẢM ỨNG ĐIỆN TỪ, DÒNG XOAY CHIỀU, MÁY BIẾN ÁP & SÓNG ĐIỆN TỪ",
        body,
        "e_c = −ΔΦ/Δt   |   E₀ = ωNBS   |   U = U₀/√2, I = I₀/√2   |   U₁/U₂ = N₁/N₂   |   Sóng ĐT: E ⊥ B ⊥ v",
    )


def svg_phys_12_kntt_4() -> str:
    """16. Đường cong năng lượng liên kết riêng E_lkr(A), Phân hạch U-235 & Nhiệt hạch D+T."""
    # Semi-empirical realistic nuclear binding energy per nucleon (A, MeV)
    # Axes in Left Panel: ox=58, oy=292, A in [0..250] -> x in [58..384], E in [0..10 MeV] -> y in [292..106]
    ox, oy = 58.0, 292.0

    def map_be(A: float, E: float) -> Tuple[float, float]:
        return (ox + (A / 250.0) * 324.0, oy - (E / 10.0) * 184.0)

    be_points = [
        (2, 1.11), (3, 2.83), (4, 7.07), (6, 5.33), (7, 5.61), (12, 7.68),
        (16, 7.98), (24, 8.26), (40, 8.55), (56, 8.79), (84, 8.72),
        (120, 8.51), (160, 8.20), (200, 7.90), (235, 7.59), (238, 7.57),
    ]
    be_d_parts = [f"M {map_be(*be_points[0])[0]:.1f} {map_be(*be_points[0])[1]:.1f}"]
    for A, E in be_points[1:]:
        px, py = map_be(A, E)
        be_d_parts.append(f"L {px:.1f} {py:.1f}")
    be_path = " ".join(be_d_parts)

    fe_x, fe_y = map_be(56, 8.79)
    he_x, he_y = map_be(4, 7.07)
    u_x, u_y = map_be(235, 7.59)
    h2_x, h2_y = map_be(2, 1.11)
    band_x1, _ = map_be(50, 0)
    band_x2, _ = map_be(80, 0)

    body = f'''
  <!-- Left Panel: Binding Energy per Nucleon Curve E_lkr(A) -->
  <rect x="20" y="52" width="388" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(214, 70, "1. ĐƯỜNG CONG NĂNG LƯỢNG LIÊN KẾT RIÊNG", 336, 22, "#EFF6FF", BLUE, "#BFDBFE", 11.4)}

  <!-- Stable peak band 50 <= A <= 80 -->
  <rect x="{band_x1:.1f}" y="102" width="{band_x2 - band_x1:.1f}" height="{oy - 102:.1f}" fill="#ECFDF5" stroke="#A7F3D0" stroke-width="1"/>
  <text x="{(band_x1 + band_x2) / 2:.1f}" y="284" text-anchor="middle" font-size="9.5" font-weight="700" fill="{EMERALD}">Bền nhất</text>

  {axes_2d(ox, oy, 46, 396, 94, 304, "A", "E_lkr (MeV)", "0")}
  <!-- Y ticks -->
  <line x1="{ox - 4:.1f}" y1="{map_be(0, 8.8)[1]:.1f}" x2="{fe_x:.1f}" y2="{fe_y:.1f}" stroke="{EMERALD}" stroke-width="1.2" stroke-dasharray="4 3"/>
  <text x="{ox - 7:.1f}" y="{map_be(0, 8.8)[1] + 4:.1f}" text-anchor="end" font-size="10.5" font-weight="700" fill="{EMERALD}">8,8</text>
  <text x="{ox - 7:.1f}" y="{map_be(0, 7.6)[1] + 4:.1f}" text-anchor="end" font-size="10.2" font-weight="700" fill="{SLATE_600}">7,6</text>
  <text x="{ox - 7:.1f}" y="{map_be(0, 4.0)[1] + 4:.1f}" text-anchor="end" font-size="10.2" font-weight="700" fill="{SLATE_600}">4</text>
  <!-- X ticks -->
  <text x="{fe_x:.1f}" y="{oy + 14:.1f}" text-anchor="middle" font-size="10.5" font-weight="700" fill="{EMERALD}">56</text>
  <text x="{map_be(120, 0)[0]:.1f}" y="{oy + 14:.1f}" text-anchor="middle" font-size="10.2" fill="{SLATE_600}">120</text>
  <text x="{u_x:.1f}" y="{oy + 14:.1f}" text-anchor="middle" font-size="10.5" font-weight="700" fill="{ORANGE}">235</text>

  <!-- Main Curve -->
  <path d="{be_path}" fill="none" stroke="{BLUE}" stroke-width="3"/>

  <!-- Key Isotope Markers -->
  {dot(h2_x, h2_y, INDIGO, 4.0)}
  <text x="{h2_x + 12:.1f}" y="{h2_y + 4:.1f}" font-size="10.5" font-weight="700" fill="{INDIGO}">²H</text>
  {dot(he_x, he_y, EMERALD, 4.4)}
  <text x="{he_x + 8:.1f}" y="{he_y - 6:.1f}" font-size="10.5" font-weight="700" fill="{EMERALD}">⁴He (7,1)</text>
  {dot(fe_x, fe_y, ORANGE, 5.8)}
  <text x="{fe_x + 4:.1f}" y="{fe_y - 11:.1f}" font-size="10.8" font-weight="700" fill="{ORANGE}">Đỉnh ⁵⁶Fe (8,8 MeV)</text>
  {dot(u_x, u_y, ROSE, 5.0)}
  <text x="{u_x - 6:.1f}" y="{u_y + 18:.1f}" text-anchor="middle" font-size="10.8" font-weight="700" fill="{ROSE}">²³⁵U (7,6)</text>

  <!-- Fusion & Fission direction callouts along curve -->
  {arrow(74, 244, 102, 166, EMERALD, "arr-emerald", 2.4)}
  <text x="114" y="216" font-size="10.8" font-weight="700" fill="{EMERALD}">Nhiệt hạch</text>
  <text x="114" y="230" font-size="10" fill="{SLATE_600}">(Tỏa ΔE)</text>

  {arrow(352, 144, 224, 134, ORANGE, "arr-orange", 2.4)}
  <text x="328" y="124" text-anchor="middle" font-size="10.4" font-weight="700" fill="{ORANGE}">Phân hạch (Tỏa ΔE)</text>

  <rect x="30" y="314" width="368" height="24" rx="6" fill="#EEF2FF"/>
  <text x="214" y="330" text-anchor="middle" font-size="10.5" font-weight="700" fill="{NAVY}">E_lkr = (Δm·c²)/A — E_lkr càng lớn, hạt nhân càng bền</text>

  <!-- Right-Top: U-235 Chain Fission -->
  <rect x="420" y="52" width="320" height="142" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(580, 68, "2. PHẢN ỨNG PHÂN HẠCH DÂY CHUYỀN ²³⁵U", 296, 21, "#FFF7ED", ORANGE, "#FED7AA", 11.2)}

  <!-- Incoming thermal neutron -->
  <circle cx="444" cy="126" r="7" fill="{SLATE_700}"/><text x="444" y="130" text-anchor="middle" font-size="9.5" font-weight="700" fill="#FFFFFF">n</text>
  {arrow(453, 126, 488, 126, SLATE_700, "arr-slate", 2.2)}
  <!-- U-235 nucleus -->
  <circle cx="514" cy="126" r="22" fill="#FFEDD5" stroke="{ORANGE}" stroke-width="2.4"/>
  <text x="514" y="130" text-anchor="middle" font-size="12" font-weight="700" fill="{NAVY}">²³⁵U</text>
  <!-- Split arrows -->
  {arrow(536, 118, 594, 98, BLUE, "arr-blue", 2.2)}
  {arrow(536, 134, 594, 152, INDIGO, "arr-indigo", 2.2)}
  {arrow(538, 126, 592, 126, SLATE_600, "arr-slate", 1.8)}
  <!-- Daughter nuclei Ba-141, Kr-92 -->
  <circle cx="614" cy="96" r="15" fill="#DBEAFE" stroke="{BLUE}" stroke-width="2"/>
  <text x="614" y="100" text-anchor="middle" font-size="10.2" font-weight="700" fill="{NAVY}">¹⁴¹Ba</text>
  <circle cx="614" cy="154" r="14" fill="#EEF2FF" stroke="{INDIGO}" stroke-width="2"/>
  <text x="614" y="158" text-anchor="middle" font-size="10.2" font-weight="700" fill="{NAVY}">⁹²Kr</text>
  <!-- 3 emitted neutrons (chain reaction k >= 1) -->
  <circle cx="606" cy="126" r="5.5" fill="{SLATE_700}"/><text x="606" y="129" text-anchor="middle" font-size="8.5" font-weight="700" fill="#FFFFFF">n</text>
  <circle cx="624" cy="118" r="5.5" fill="{SLATE_700}"/><text x="624" y="121" text-anchor="middle" font-size="8.5" font-weight="700" fill="#FFFFFF">n</text>
  <circle cx="624" cy="134" r="5.5" fill="{SLATE_700}"/><text x="624" y="137" text-anchor="middle" font-size="8.5" font-weight="700" fill="#FFFFFF">n</text>
  <!-- Energy Starburst ~200 MeV -->
  <path d="{starburst_path(694, 124, 34, 22, 10)}" fill="#FEF08A" stroke="{ORANGE}" stroke-width="1.8"/>
  <text x="694" y="121" text-anchor="middle" font-size="10.5" font-weight="700" fill="{ROSE}">~200</text>
  <text x="694" y="134" text-anchor="middle" font-size="10" font-weight="700" fill="{NAVY}">MeV</text>
  <text x="580" y="184" text-anchor="middle" font-size="11" font-weight="700" fill="{ORANGE}">Phản ứng dây chuyền duy trì khi hệ số nhân nơtron k ≥ 1</text>

  <!-- Right-Bottom: D + T Fusion -->
  <rect x="420" y="202" width="320" height="144" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(580, 218, "3. PHẢN ỨNG NHIỆT HẠCH (TỔNG HỢP D + T)", 296, 21, "#ECFDF5", EMERALD, "#A7F3D0", 11.2)}

  <!-- Deuterium & Tritium -->
  <circle cx="458" cy="256" r="15" fill="#DBEAFE" stroke="{BLUE}" stroke-width="2"/>
  <text x="458" y="260" text-anchor="middle" font-size="10.8" font-weight="700" fill="{NAVY}">²₁H (D)</text>
  <circle cx="458" cy="300" r="15" fill="#EEF2FF" stroke="{INDIGO}" stroke-width="2"/>
  <text x="458" y="304" text-anchor="middle" font-size="10.8" font-weight="700" fill="{NAVY}">³₁H (T)</text>

  {arrow(476, 260, 526, 274, BLUE, "arr-blue", 2.2)}
  {arrow(476, 296, 526, 282, INDIGO, "arr-indigo", 2.2)}
  <rect x="526" y="264" width="52" height="28" rx="6" fill="#FEF3C7" stroke="{AMBER}" stroke-width="1.6"/>
  <text x="552" y="276" text-anchor="middle" font-size="9.5" font-weight="700" fill="{ORANGE}">T~10⁸ K</text>
  <text x="552" y="288" text-anchor="middle" font-size="9.2" font-weight="700" fill="{NAVY}">Tổng hợp</text>

  {arrow(580, 272, 616, 258, EMERALD, "arr-emerald", 2.2)}
  {arrow(580, 284, 616, 298, SLATE_700, "arr-slate", 2.0)}

  <!-- Products: He-4 + n + 17.6 MeV -->
  <circle cx="634" cy="254" r="15" fill="#D1FAE5" stroke="{EMERALD}" stroke-width="2.2"/>
  <text x="634" y="258" text-anchor="middle" font-size="10.8" font-weight="700" fill="{NAVY}">⁴₂He</text>
  <circle cx="634" cy="300" r="10" fill="{SLATE_700}"/>
  <text x="634" y="304" text-anchor="middle" font-size="10" font-weight="700" fill="#FFFFFF">¹₀n</text>

  <path d="{starburst_path(698, 276, 32, 21, 10)}" fill="#D1FAE5" stroke="{EMERALD}" stroke-width="1.8"/>
  <text x="698" y="273" text-anchor="middle" font-size="10.5" font-weight="700" fill="{EMERALD}">+17,6</text>
  <text x="698" y="286" text-anchor="middle" font-size="10" font-weight="700" fill="{NAVY}">MeV</text>

  <text x="580" y="335" text-anchor="middle" font-size="10.6" font-weight="700" fill="{EMERALD}">Nguồn năng lượng Mặt Trời · Sạch, ít rác phóng xạ</text>
'''
    return wrap_svg(
        12,
        "NĂNG LƯỢNG LIÊN KẾT RIÊNG, PHẢN ỨNG PHÂN HẠCH & NHIỆT HẠCH",
        body,
        "Δm = Zm_p + (A−Z)m_n − m_X   |   E_lk = Δm·c² (1 uc² = 931,5 MeV)   |   Bảo toàn: A, Z, p, E_toàn phần",
    )


def svg_phys_12_ctst_4() -> str:
    """17. Đồ thị phân rã phóng xạ hàm mũ N(t) = N₀·2^(-t/T) & khả năng đâm xuyên tia α, β, γ."""
    # Left Panel: Exponential Decay Curve (ox=64, oy=266, 4 half-lives across x=64..364 => 75px per T)
    ox, oy = 64.0, 266.0
    h_span = 156.0  # N0 at y = 266 - 156 = 110
    t_step = 74.0

    decay_curve = curve_path(
        lambda t: 2.0 ** (-t),
        0.0,
        4.15,
        lambda t, yn: (ox + t * t_step, oy - yn * h_span),
        n=90,
    )
    decayed_curve = curve_path(
        lambda t: 1.0 - 2.0 ** (-t),
        0.0,
        4.15,
        lambda t, yn: (ox + t * t_step, oy - yn * h_span),
        n=90,
    )

    hl_marks: List[str] = []
    for k, frac_lbl in [(1, "N₀/2"), (2, "N₀/4"), (3, "N₀/8")]:
        px = ox + k * t_step
        py = oy - (2.0 ** (-k)) * h_span
        hl_marks.append(f'<line x1="{px:.1f}" y1="{py:.1f}" x2="{px:.1f}" y2="{oy:.1f}" stroke="{SLATE_400}" stroke-width="1.2" stroke-dasharray="3 3"/>')
        hl_marks.append(f'<line x1="{ox:.1f}" y1="{py:.1f}" x2="{px:.1f}" y2="{py:.1f}" stroke="{SLATE_400}" stroke-width="1.2" stroke-dasharray="3 3"/>')
        hl_marks.append(dot(px, py, ROSE, 4.6))
        hl_marks.append(f'<text x="{px:.1f}" y="{oy + 15:.1f}" text-anchor="middle" font-size="11" font-weight="700" fill="{NAVY}">{"" if k == 1 else k}T</text>')
        hl_marks.append(f'<text x="{ox - 6:.1f}" y="{py + 4:.1f}" text-anchor="end" font-size="10.2" font-weight="700" fill="{ROSE}">{frac_lbl}</text>')

    # Right Panel: Gamma wavy ray path from x=468 to x=678 at y=224
    gamma_wave = curve_path(
        lambda x: math.sin(x * 0.55) * 6.0,
        0.0,
        214.0,
        lambda x, dy: (468.0 + x, 224.0 + dy),
        n=110,
    )

    body = f'''
  <!-- Left Panel: Radioactive Decay Law -->
  <rect x="20" y="52" width="372" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(206, 70, "1. ĐỒ THỊ PHÂN RÃ PHÓNG XẠ THEO CHU KÌ T", 322, 22, "#FEF2F2", ROSE, "#FECDD3", 11.4)}

  {axes_2d(ox, oy, 50, 380, 92, 280, "t", "N", "0")}
  <!-- N0 level -->
  <line x1="{ox:.1f}" y1="{oy - h_span:.1f}" x2="372" y2="{oy - h_span:.1f}" stroke="{SLATE_300}" stroke-width="1.2" stroke-dasharray="4 3"/>
  <text x="{ox - 6:.1f}" y="{oy - h_span + 4:.1f}" text-anchor="end" font-size="11" font-weight="700" fill="{NAVY}">N₀</text>
  {dot(ox, oy - h_span, ROSE, 4.8)}

  <!-- Complementary Decayed curve Delta N(t) -->
  <path d="{decayed_curve}" fill="none" stroke="{BLUE}" stroke-width="2.4" stroke-dasharray="6 4"/>
  <!-- Remaining nuclei curve N(t) -->
  <path d="{decay_curve}" fill="none" stroke="{ROSE}" stroke-width="3.2"/>
  {"".join(hl_marks)}
  <text x="{ox + 4 * t_step:.1f}" y="{oy + 15:.1f}" text-anchor="middle" font-size="11" font-weight="700" fill="{NAVY}">4T</text>

  <!-- Curve labels -->
  <text x="272" y="132" font-size="11" font-weight="700" fill="{BLUE}">ΔN = N₀(1 − 2⁻ᵗ/ᵀ)</text>
  <text x="266" y="218" font-size="11.2" font-weight="700" fill="{ROSE}">N(t) = N₀·2⁻ᵗ/ᵀ</text>
  <text x="266" y="232" font-size="10.5" font-weight="700" fill="{ROSE}">= N₀·e⁻λᵗ</text>

  <!-- Formula box -->
  <rect x="30" y="290" width="352" height="46" rx="7" fill="#FEF2F2" stroke="#FECDD3"/>
  <text x="206" y="309" text-anchor="middle" font-size="11.8" font-weight="700" fill="{NAVY}">Độ phóng xạ: H(t) = λ·N(t) = H₀·2⁻ᵗ/ᵀ  (Bq)</text>
  <text x="206" y="327" text-anchor="middle" font-size="11.2" font-weight="700" fill="{ROSE}">Hằng số phóng xạ: λ = ln(2) / T ≈ 0,693 / T</text>

  <!-- Right Panel: Penetrating Power of Alpha, Beta, Gamma -->
  <rect x="404" y="52" width="336" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(572, 70, "2. KHẢ NĂNG ĐÂM XUYÊN TIA α, β, γ", 276, 22, "#EEF2FF", INDIGO, "#C7D2FE", 11.4)}

  <!-- Radioactive Source Block -->
  <rect x="418" y="114" width="46" height="136" rx="6" fill="#334155" stroke="{NAVY}" stroke-width="2"/>
  <circle cx="441" cy="182" r="14" fill="#FACC15" stroke="{SLATE_900}" stroke-width="1.5"/>
  <circle cx="441" cy="182" r="4" fill="{SLATE_900}"/>
  <text x="441" y="106" text-anchor="middle" font-size="10.8" font-weight="700" fill="{NAVY}">Nguồn</text>

  <!-- Barrier 1: Paper Sheet -->
  <rect x="530" y="104" width="10" height="148" rx="2" fill="#FEF3C7" stroke="{AMBER}" stroke-width="1.6"/>
  <text x="535" y="98" text-anchor="middle" font-size="10.5" font-weight="700" fill="{AMBER}">Giấy</text>

  <!-- Barrier 2: Aluminum Sheet (few mm) -->
  <rect x="598" y="104" width="18" height="148" rx="3" fill="#E2E8F0" stroke="{SLATE_600}" stroke-width="1.8"/>
  <text x="607" y="98" text-anchor="middle" font-size="10.5" font-weight="700" fill="{SLATE_700}">Nhôm (Al)</text>

  <!-- Barrier 3: Thick Lead Block (Pb) -->
  <rect x="668" y="104" width="48" height="148" rx="4" fill="#64748B" stroke="{NAVY}" stroke-width="2"/>
  <text x="692" y="98" text-anchor="middle" font-size="10.5" font-weight="700" fill="{NAVY}">Chì dày (Pb)</text>

  <!-- Ray 1: Alpha (stops at paper) -->
  {arrow(466, 134, 526, 134, ROSE, "arr-rose", 4.0)}
  <text x="496" y="126" text-anchor="middle" font-size="11.5" font-weight="700" fill="{ROSE}">Tia α (⁴₂He)</text>
  <text x="546" y="138" font-size="10" font-weight="700" fill="{ROSE}">✕ Chặn</text>

  <!-- Ray 2: Beta (passes paper, stops at Al) -->
  {arrow(466, 178, 595, 178, EMERALD, "arr-emerald", 2.8)}
  <text x="498" y="170" text-anchor="middle" font-size="11.5" font-weight="700" fill="{EMERALD}">Tia β (e⁻/e⁺)</text>
  <text x="622" y="182" font-size="10" font-weight="700" fill="{EMERALD}">✕ Chặn</text>

  <!-- Ray 3: Gamma (passes paper & Al, attenuated inside Pb) -->
  <path d="{gamma_wave}" fill="none" stroke="{INDIGO}" stroke-width="2.4"/>
  {arrow(680, 224, 704, 224, INDIGO, "arr-indigo", 2.0, dash="3 2")}
  <text x="498" y="213" text-anchor="middle" font-size="11.5" font-weight="700" fill="{INDIGO}">Tia γ (Sóng ĐT)</text>

  <!-- Comparison Table Box -->
  <rect x="416" y="264" width="312" height="72" rx="7" fill="#F8FAFC" stroke="{SLATE_200}"/>
  <text x="424" y="282" font-size="10.2" font-weight="700" fill="{ROSE}">• α (+2e): Ion hóa mạnh · Đâm xuyên yếu · Lệch (−)</text>
  <text x="424" y="301" font-size="10.2" font-weight="700" fill="{EMERALD}">• β⁻ (−e): Tốc độ ~c · Lệch mạnh về (+) trong E, B</text>
  <text x="424" y="320" font-size="10.2" font-weight="700" fill="{INDIGO}">• γ (0): Sóng điện từ · KHÔNG lệch trong E, B</text>
'''
    return wrap_svg(
        12,
        "ĐỊNH LUẬT PHÂN RÃ PHÓNG XẠ & KHẢ NĂNG ĐÂM XUYÊN TIA α, β, γ",
        body,
        "Phóng xạ có tính tự phát & ngẫu nhiên   |   N(t) = N₀·2⁻ᵗ/ᵀ   |   Khả năng đâm xuyên tăng dần: α < β < γ",
    )


# ============================================================================
# REGISTRY, COPY & VALIDATION PIPELINE
# ============================================================================

NEW_DIAGRAMS: Dict[str, Callable[[], str]] = {
    # Grade 10 (9 lessons)
    "phys-10-do-luong.svg": svg_phys_10_do_luong,
    "phys-10-kntt-1.svg": svg_phys_10_kntt_1,
    "phys-10-kntt-2.svg": svg_phys_10_kntt_2,
    "phys-10-kntt-3.svg": svg_phys_10_kntt_3,
    "phys-10-cd-2.svg": svg_phys_10_cd_2,
    "phys-10-ctst-4.svg": svg_phys_10_ctst_4,
    "phys-10-kntt-4.svg": svg_phys_10_kntt_4,
    "phys-10-cd-4.svg": svg_phys_10_cd_4,
    "phys-10-ctst-3.svg": svg_phys_10_ctst_3,
    # Grade 12 (8 lessons)
    "phys-12-kntt-1.svg": svg_phys_12_kntt_1,
    "phys-12-nhiet-chuyen-the.svg": svg_phys_12_nhiet_chuyen_the,
    "phys-12-kntt-2.svg": svg_phys_12_kntt_2,
    "phys-12-ctst-2.svg": svg_phys_12_ctst_2,
    "phys-12-kntt-3.svg": svg_phys_12_kntt_3,
    "phys-12-cam-ung-ac.svg": svg_phys_12_cam_ung_ac,
    "phys-12-kntt-4.svg": svg_phys_12_kntt_4,
    "phys-12-ctst-4.svg": svg_phys_12_ctst_4,
}


def copy_existing_phys_svgs() -> Tuple[int, List[str]]:
    """Copy all valid existing SVGs from backend/uploads/phys_diag/*.svg to frontend/public/diagrams/physics/."""
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    copied = 0
    skipped: List[str] = []
    if not SRC_PHYS_DIR.exists():
        return 0, [f"Source directory not found: {SRC_PHYS_DIR}"]

    for src in sorted(SRC_PHYS_DIR.glob("*.svg")):
        try:
            ET.parse(src)
        except ET.ParseError as exc:
            skipped.append(f"{src.name}: {exc}")
            continue
        dst = OUT_DIR / src.name
        shutil.copy2(src, dst)
        copied += 1
    return copied, skipped


def generate_upgraded_svgs() -> int:
    """Generate the 17 upgraded Grade 10 & Grade 12 SVG diagrams."""
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for filename, builder in NEW_DIAGRAMS.items():
        svg_text = builder()
        (OUT_DIR / filename).write_text(svg_text, encoding="utf-8")
    return len(NEW_DIAGRAMS)


def validate_all_outputs() -> Tuple[int, List[str], List[str]]:
    """Validate every SVG in OUT_DIR parses cleanly via xml.etree.ElementTree.parse and check sizes."""
    xml_errors: List[str] = []
    size_warnings: List[str] = []
    all_svgs = sorted(OUT_DIR.glob("*.svg"))
    for path in all_svgs:
        try:
            ET.parse(path)
        except ET.ParseError as exc:
            xml_errors.append(f"{path.name}: {exc}")
        if path.name in NEW_DIAGRAMS and path.stat().st_size <= 1536:
            size_warnings.append(f"{path.name}: only {path.stat().st_size} bytes (<= 1.5 KB)")
    return len(all_svgs), xml_errors, size_warnings


def main() -> None:
    copied, skipped = copy_existing_phys_svgs()
    generated = generate_upgraded_svgs()
    total, xml_errors, size_warnings = validate_all_outputs()

    print(f"Copied existing Physics SVGs : {copied} (skipped: {len(skipped)})")
    for s in skipped:
        print(f"  [SKIP] {s}")
    print(f"Generated upgraded v2 SVGs   : {generated} (9 Grade 10 + 8 Grade 12)")
    print(f"Total SVGs in output folder  : {total} -> {OUT_DIR}")

    for name in NEW_DIAGRAMS:
        sz = (OUT_DIR / name).stat().st_size
        print(f"  [OK] {name:<32} {sz:>6} bytes")

    if xml_errors:
        print("\nXML VALIDATION ERRORS:")
        for err in xml_errors:
            print(f"  [ERR] {err}")
        raise SystemExit(1)

    if size_warnings:
        print("\nSIZE WARNINGS:")
        for w in size_warnings:
            print(f"  [WARN] {w}")
        raise SystemExit(1)

    print(f"\nValidation PASSED: {total}/{total} SVGs parsed cleanly with 0 XML errors.")


if __name__ == "__main__":
    main()
