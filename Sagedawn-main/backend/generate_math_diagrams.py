"""Generate 34 textbook-grade, mathematically accurate SVG diagrams for Math 10, 11, 12.

Outputs to: frontend/public/diagrams/math/<item_id>.svg
ViewBox: 0 0 760 400 (Daylight card, cohesive Sagedawn palette, >= 12px typography).
"""

from __future__ import annotations

import html
import math
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Callable, List, Optional, Sequence, Tuple

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "frontend" / "public" / "diagrams" / "math"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# Cohesive Sagedawn Daylight Palette
NAVY = "#0F1E5C"
INDIGO = "#4F46E5"
BLUE = "#2563EB"
EMERALD = "#059669"
AMBER = "#D97706"
ROSE = "#E11D48"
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
    half = size / 2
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
        _marker_def("arr-blue", BLUE, 8),
        _marker_def("arr-indigo", INDIGO, 8),
        _marker_def("arr-emerald", EMERALD, 8),
        _marker_def("arr-amber", AMBER, 8),
        _marker_def("arr-rose", ROSE, 8),
        '<pattern id="hatch-slate" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
        '<line x1="0" y1="0" x2="0" y2="8" stroke="#CBD5E1" stroke-width="1.6"/>'
        "</pattern>",
        '<pattern id="hatch-rose" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)">'
        '<line x1="0" y1="0" x2="0" y2="8" stroke="#FDA4AF" stroke-width="1.5"/>'
        "</pattern>",
        '<linearGradient id="grad-blue" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0%" stop-color="#2563EB" stop-opacity="0.28"/>'
        '<stop offset="100%" stop-color="#2563EB" stop-opacity="0.05"/>'
        "</linearGradient>",
        '<linearGradient id="grad-emerald" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0%" stop-color="#059669" stop-opacity="0.28"/>'
        '<stop offset="100%" stop-color="#059669" stop-opacity="0.06"/>'
        "</linearGradient>",
        '<linearGradient id="grad-indigo" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0%" stop-color="#4F46E5" stop-opacity="0.26"/>'
        '<stop offset="100%" stop-color="#4F46E5" stop-opacity="0.05"/>'
        "</linearGradient>",
        '<radialGradient id="grad-sphere" cx="35%" cy="30%" r="65%">'
        '<stop offset="0%" stop-color="#EFF6FF" stop-opacity="0.95"/>'
        '<stop offset="55%" stop-color="#DBEAFE" stop-opacity="0.55"/>'
        '<stop offset="100%" stop-color="#93C5FD" stop-opacity="0.35"/>'
        "</radialGradient>",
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

    defs_block = COMMON_DEFS + (f"\n    {extra_defs}" if extra_defs else "")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400" width="760" height="400" font-family="'Segoe UI', Arial, sans-serif">
  <defs>
    {defs_block}
  </defs>
  <rect x="1" y="1" width="758" height="398" rx="14" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="2"/>
  <g stroke="{SLATE_100}" stroke-width="1">
    {grid_svg}
  </g>
  <rect x="16" y="10" width="728" height="34" rx="9" fill="#EEF2FF" stroke="#C7D2FE" stroke-width="1"/>
  <rect x="24" y="15" width="76" height="24" rx="6" fill="{NAVY}"/>
  <text x="62" y="31" text-anchor="middle" font-size="12" font-weight="700" fill="#FFFFFF">TOÁN {grade}</text>
  <text x="424" y="32" text-anchor="middle" font-size="14" font-weight="700" fill="{NAVY}">{safe_title}</text>
  {safe_body}
  <rect x="16" y="354" width="728" height="34" rx="9" fill="{SLATE_50}" stroke="{SLATE_300}" stroke-width="1"/>
  <text x="380" y="376" text-anchor="middle" font-size="12.5" font-weight="700" fill="{NAVY}">{safe_footer}</text>
</svg>'''


def dot(x: float, y: float, fill: str = NAVY, r: float = 4.8, stroke: str = "#FFFFFF", sw: float = 1.6) -> str:
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw:.1f}"/>'


def open_dot(x: float, y: float, stroke: str = BLUE, r: float = 5.2, sw: float = 2.4) -> str:
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="#FFFFFF" stroke="{stroke}" stroke-width="{sw:.1f}"/>'


def arrow(
    x1: float,
    y1: float,
    x2: float,
    y2: float,
    color: str = BLUE,
    marker: str = "arr-blue",
    sw: float = 2.4,
    dash: str = "",
) -> str:
    d_attr = f' stroke-dasharray="{dash}"' if dash else ""
    return (
        f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
        f'stroke="{color}" stroke-width="{sw:.1f}"{d_attr} marker-end="url(#{marker})"/>'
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
    o_dx: float = -12,
    o_dy: float = 16,
) -> str:
    parts = [
        f'<line x1="{x1:.1f}" y1="{oy:.1f}" x2="{x2:.1f}" y2="{oy:.1f}" stroke="{SLATE_600}" stroke-width="1.8" marker-end="url(#arr-slate)"/>',
        f'<line x1="{ox:.1f}" y1="{y_bot:.1f}" x2="{ox:.1f}" y2="{y_top:.1f}" stroke="{SLATE_600}" stroke-width="1.8" marker-end="url(#arr-slate)"/>',
        f'<text x="{x2 - 4:.1f}" y="{oy + 17:.1f}" text-anchor="end" font-size="13" font-weight="700" font-style="italic" fill="{SLATE_700}">{esc(xlabel)}</text>',
        f'<text x="{ox + 10:.1f}" y="{y_top + 11:.1f}" font-size="13" font-weight="700" font-style="italic" fill="{SLATE_700}">{esc(ylabel)}</text>',
    ]
    if olabel:
        parts.append(
            f'<text x="{ox + o_dx:.1f}" y="{oy + o_dy:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{SLATE_600}">{esc(olabel)}</text>'
        )
    return "\n  ".join(parts)


def curve_path(
    fn: Callable[[float], float],
    x_min: float,
    x_max: float,
    map_pt: Callable[[float, float], Tuple[float, float]],
    n: int = 120,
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
        px, py = map_pt(x, y)
        cur.append((px, py))
    if len(cur) >= 2:
        segments.append(cur)

    d_parts: List[str] = []
    for seg in segments:
        d_parts.append(f"M {seg[0][0]:.1f} {seg[0][1]:.1f}")
        for px, py in seg[1:]:
            d_parts.append(f"L {px:.1f} {py:.1f}")
    return " ".join(d_parts)


def area_path(
    fn: Callable[[float], float],
    x_min: float,
    x_max: float,
    y_base: float,
    map_pt: Callable[[float, float], Tuple[float, float]],
    n: int = 90,
) -> str:
    pts: List[Tuple[float, float]] = [map_pt(x_min, y_base)]
    for i in range(n + 1):
        x = x_min + (x_max - x_min) * i / n
        pts.append(map_pt(x, fn(x)))
    pts.append(map_pt(x_max, y_base))
    d = [f"M {pts[0][0]:.1f} {pts[0][1]:.1f}"]
    d.extend(f"L {px:.1f} {py:.1f}" for px, py in pts[1:])
    d.append("Z")
    return " ".join(d)


def right_angle_mark(
    vx: float,
    vy: float,
    ax: float,
    ay: float,
    bx: float,
    by: float,
    size: float = 9.0,
    color: str = SLATE_600,
    sw: float = 1.5,
) -> str:
    """Draws a crisp right-angle square/parallelogram corner at V along V->A and V->B."""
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
        f'<rect x="{cx - w / 2:.1f}" y="{cy - h / 2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="6" '
        f'fill="{bg}" stroke="{border}" stroke-width="1.2"/>'
        f'<text x="{cx:.1f}" y="{cy + fs * 0.35:.1f}" text-anchor="middle" font-size="{fs:.1f}" font-weight="700" fill="{fg}">{esc(text)}</text>'
    )


# =============================================================================
# GRADE 10 (13 DIAGRAMS)
# =============================================================================


def diag_math_10_topic_1() -> str:
    """Mệnh đề và Tập hợp: Venn diagram A∩B / A∪B / A\\B + Interval number-line ops."""
    body = f'''
  <!-- Left Panel: Venn Diagram -->
  <rect x="26" y="56" width="336" height="284" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="194" y="77" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">Sơ đồ Ven &amp; Công thức lực lượng</text>
  <rect x="44" y="88" width="300" height="174" rx="10" fill="{SLATE_50}" stroke="{SLATE_300}" stroke-width="1.4" stroke-dasharray="5 3"/>
  <text x="58" y="108" font-size="12.5" font-weight="700" fill="{SLATE_600}">Ω (45 HS)</text>

  <!-- Circles A and B with clean overlap tint -->
  <circle cx="152" cy="178" r="64" fill="{BLUE}" fill-opacity="0.16" stroke="{BLUE}" stroke-width="2.6"/>
  <circle cx="236" cy="178" r="64" fill="{EMERALD}" fill-opacity="0.16" stroke="{EMERALD}" stroke-width="2.6"/>
  <!-- Highlight lens A ∩ B using exact circle intersections: dx=84, r=64 => h=sqrt(64^2-42^2)=48.29 -->
  <path d="M 194 129.7 A 64 64 0 0 1 194 226.3 A 64 64 0 0 1 194 129.7 Z" fill="{INDIGO}" fill-opacity="0.34" stroke="{INDIGO}" stroke-width="2"/>

  <text x="122" y="168" text-anchor="middle" font-size="13" font-weight="700" fill="{BLUE}">A \\ B</text>
  <text x="122" y="188" text-anchor="middle" font-size="12.5" font-weight="700" fill="{SLATE_700}">16</text>

  <text x="194" y="168" text-anchor="middle" font-size="12.5" font-weight="700" fill="{NAVY}">A ∩ B</text>
  <text x="194" y="188" text-anchor="middle" font-size="13.5" font-weight="700" fill="{NAVY}">12</text>

  <text x="266" y="168" text-anchor="middle" font-size="13" font-weight="700" fill="{EMERALD}">B \\ A</text>
  <text x="266" y="188" text-anchor="middle" font-size="12.5" font-weight="700" fill="{SLATE_700}">10</text>

  <text x="306" y="248" text-anchor="middle" font-size="12" font-weight="700" fill="{ROSE}">Ngoài: 7</text>
  <text x="150" y="108" text-anchor="middle" font-size="13" font-weight="700" fill="{BLUE}">A (28)</text>
  <text x="274" y="108" text-anchor="middle" font-size="13" font-weight="700" fill="{EMERALD}">B (22)</text>

  <!-- Legend pills under Venn -->
  {pill(90, 290, "A ∩ B = 12", 104, 24, "#EEF2FF", INDIGO, "#C7D2FE", 12)}
  {pill(196, 290, "A ∪ B = 38", 100, 24, "#ECFDF5", EMERALD, "#A7F3D0", 12)}
  {pill(302, 290, "A ∖ B = 16", 98, 24, "#EFF6FF", BLUE, "#BFDBFE", 12)}
  <text x="194" y="328" text-anchor="middle" font-size="12" font-weight="600" fill="{SLATE_700}">n(A ∪ B) = n(A) + n(B) − n(A ∩ B) = 28 + 22 − 12 = 38</text>

  <!-- Right Panel: Number Line Interval Operations -->
  <rect x="378" y="56" width="356" height="284" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="556" y="77" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">Phép toán trên tập con của ℝ</text>
  <text x="556" y="96" text-anchor="middle" font-size="12" font-weight="600" fill="{SLATE_600}">A = [−2; 5)   và   B = (1; 8]   (● lấy mút, ○ bỏ mút)</text>
'''
    # Map x in [-4, 10] to px in [404, 712] => scale = 22 px/unit
    def mx(val: float) -> float:
        return 404.0 + (val + 4.0) * 22.0

    rows = [
        ("A", 132, -2, True, 5, False, BLUE, "[−2; 5)"),
        ("B", 174, 1, False, 8, True, EMERALD, "(1; 8]"),
        ("A ∩ B", 224, 1, False, 5, False, INDIGO, "(1; 5)"),
        ("A ∪ B", 268, -2, True, 8, True, AMBER, "[−2; 8]"),
        ("A \\ B", 312, -2, True, 1, True, ROSE, "[−2; 1]"),
    ]
    # Vertical guide lines at key values -2, 1, 5, 8
    guides = []
    for v in (-2, 1, 5, 8):
        gx = mx(v)
        guides.append(f'<line x1="{gx:.1f}" y1="112" x2="{gx:.1f}" y2="320" stroke="{SLATE_200}" stroke-width="1.2" stroke-dasharray="4 3"/>')
        guides.append(f'<text x="{gx:.1f}" y="334" text-anchor="middle" font-size="12" font-weight="700" fill="{SLATE_600}">{v}</text>')

    row_svg = ["\n  ".join(guides)]
    # Divider between inputs and results
    row_svg.append(f'<line x1="392" y1="196" x2="722" y2="196" stroke="{SLATE_200}" stroke-width="1.4" stroke-dasharray="6 3"/>')

    for name, ry, a, a_inc, b, b_inc, col, label in rows:
        xa, xb = mx(a), mx(b)
        row_svg.append(f'<line x1="402" y1="{ry}" x2="714" y2="{ry}" stroke="{SLATE_300}" stroke-width="1.6" marker-end="url(#arr-slate)"/>')
        row_svg.append(f'<line x1="{xa:.1f}" y1="{ry}" x2="{xb:.1f}" y2="{ry}" stroke="{col}" stroke-width="5.2" stroke-linecap="round"/>')
        row_svg.append(dot(xa, ry, col, 5.2, "#FFFFFF", 1.5) if a_inc else open_dot(xa, ry, col, 5.2, 2.4))
        row_svg.append(dot(xb, ry, col, 5.2, "#FFFFFF", 1.5) if b_inc else open_dot(xb, ry, col, 5.2, 2.4))
        row_svg.append(f'<text x="392" y="{ry - 10}" font-size="12" font-weight="700" fill="{col}">{esc(name)} = {esc(label)}</text>')

    body += "\n  ".join(row_svg)
    return wrap_svg(
        10,
        "MỆNH ĐỀ & PHÉP TOÁN TẬP HỢP (SƠ ĐỒ VEN — TRỤC SỐ)",
        body,
        "Phủ định ∀x, P(x) là ∃x, P̄(x)  |  n(A ∪ B) = n(A) + n(B) − n(A ∩ B)  |  Trừ đầu mút: đổi ngoặc [ ↔ (",
    )


def diag_math_10_topic_2() -> str:
    """Hệ bất phương trình bậc nhất hai ẩn: Feasible polygon OABC + optimal vertex table."""
    # Map x in [-0.6, 10.6], y in [-0.6, 8.6] to plot box x=[64..456], y=[316..68]
    ox, oy = 86.0, 304.0
    sx, sy = 35.0, 27.5

    def mp(x: float, y: float) -> Tuple[float, float]:
        return (ox + x * sx, oy - y * sy)

    O, A, B, C = mp(0, 0), mp(4, 0), mp(2, 4), mp(0, 5)
    # Line d1: 2x + y = 8 from x=-0.3 (y=8.6) to x=4.4 (y=-0.8)
    d1_p1, d1_p2 = mp(-0.2, 8.4), mp(4.3, -0.6)
    # Line d2: x + 2y = 10 from x=-0.6 (y=5.3) to x=10.2 (y=-0.1)
    d2_p1, d2_p2 = mp(-0.6, 5.3), mp(10.0, 0.0)
    # Iso-profit line 40x + 50y = 280 => 4x + 5y = 28 => through (0, 5.6) and (7, 0)
    iso1, iso2 = mp(0, 5.6), mp(6.8, 0.16)

    # Shaded excluded half-planes (clean translucent rose polygons clipped to plot box)
    p_box_tr = mp(10.2, 8.4)
    p_box_tl = mp(-0.2, 8.4)
    p_box_br = mp(10.2, 0.0)

    poly_oabc = f"{O[0]:.1f},{O[1]:.1f} {A[0]:.1f},{A[1]:.1f} {B[0]:.1f},{B[1]:.1f} {C[0]:.1f},{C[1]:.1f}"
    # Excluded region above d1 (right of d1 inside quadrant I)
    excl1 = f"{mp(0, 8)[0]:.1f},{mp(0, 8)[1]:.1f} {p_box_tr[0]:.1f},{p_box_tr[1]:.1f} {p_box_br[0]:.1f},{p_box_br[1]:.1f} {A[0]:.1f},{A[1]:.1f}"
    # Excluded region above d2
    excl2 = f"{C[0]:.1f},{C[1]:.1f} {p_box_tl[0]:.1f},{p_box_tl[1]:.1f} {p_box_tr[0]:.1f},{p_box_tr[1]:.1f} {d2_p2[0]:.1f},{d2_p2[1]:.1f}"

    ticks = []
    for xv in (2, 4, 6, 8, 10):
        px, _ = mp(xv, 0)
        ticks.append(f'<line x1="{px:.1f}" y1="{oy - 4:.1f}" x2="{px:.1f}" y2="{oy + 4:.1f}" stroke="{SLATE_500}" stroke-width="1.4"/>')
        ticks.append(f'<text x="{px:.1f}" y="{oy + 18:.1f}" text-anchor="middle" font-size="12" font-weight="600" fill="{SLATE_600}">{xv}</text>')
    for yv in (2, 4, 5, 8):
        _, py = mp(0, yv)
        ticks.append(f'<line x1="{ox - 4:.1f}" y1="{py:.1f}" x2="{ox + 4:.1f}" y2="{py:.1f}" stroke="{SLATE_500}" stroke-width="1.4"/>')
        ticks.append(f'<text x="{ox - 10:.1f}" y="{py + 4:.1f}" text-anchor="end" font-size="12" font-weight="600" fill="{SLATE_600}">{yv}</text>')

    body = f'''
  <!-- Excluded regions (light hatched) -->
  <polygon points="{excl1}" fill="url(#hatch-rose)" fill-opacity="0.45"/>
  <polygon points="{excl2}" fill="url(#hatch-slate)" fill-opacity="0.45"/>

  <!-- Feasible polygon OABC -->
  <polygon points="{poly_oabc}" fill="#D1FAE5" fill-opacity="0.88" stroke="{EMERALD}" stroke-width="2.8"/>
  <text x="{mp(1.25, 1.8)[0]:.1f}" y="{mp(1.25, 1.8)[1]:.1f}" text-anchor="middle" font-size="13" font-weight="700" fill="#065F46">Miền nghiệm</text>
  <text x="{mp(1.25, 1.1)[0]:.1f}" y="{mp(1.25, 1.1)[1]:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="#047857">(OABC)</text>

  <!-- Axes & ticks -->
  {axes_2d(ox, oy, 54, 464, 62, 332)}
  {"".join(ticks)}

  <!-- Constraint lines -->
  <line x1="{d1_p1[0]:.1f}" y1="{d1_p1[1]:.1f}" x2="{d1_p2[0]:.1f}" y2="{d1_p2[1]:.1f}" stroke="{BLUE}" stroke-width="2.6"/>
  <line x1="{d2_p1[0]:.1f}" y1="{d2_p1[1]:.1f}" x2="{d2_p2[0]:.1f}" y2="{d2_p2[1]:.1f}" stroke="{INDIGO}" stroke-width="2.6"/>
  <line x1="{iso1[0]:.1f}" y1="{iso1[1]:.1f}" x2="{iso2[0]:.1f}" y2="{iso2[1]:.1f}" stroke="{AMBER}" stroke-width="2.2" stroke-dasharray="6 4"/>

  <!-- Projection lines for B(2; 4) -->
  <line x1="{B[0]:.1f}" y1="{B[1]:.1f}" x2="{B[0]:.1f}" y2="{oy:.1f}" stroke="{SLATE_400}" stroke-width="1.3" stroke-dasharray="4 3"/>
  <line x1="{B[0]:.1f}" y1="{B[1]:.1f}" x2="{ox:.1f}" y2="{B[1]:.1f}" stroke="{SLATE_400}" stroke-width="1.3" stroke-dasharray="4 3"/>

  <!-- Vertices -->
  {dot(O[0], O[1], SLATE_700, 4.5)}
  {dot(A[0], A[1], BLUE, 5.2)}
  {dot(C[0], C[1], INDIGO, 5.2)}
  {dot(B[0], B[1], ROSE, 6.5)}

  <!-- Vertex & Line labels -->
  <text x="{A[0] + 8:.1f}" y="{A[1] - 8:.1f}" font-size="12.5" font-weight="700" fill="{BLUE}">A(4; 0)</text>
  <text x="{C[0] + 8:.1f}" y="{C[1] - 10:.1f}" font-size="12.5" font-weight="700" fill="{INDIGO}">C(0; 5)</text>
  {pill(B[0] + 54, B[1] - 14, "B(2; 4) · MAX", 96, 22, "#FFE4E6", ROSE, "#FDA4AF", 12)}
  <text x="{mp(2.6, 6.8)[0]:.1f}" y="{mp(2.6, 6.8)[1]:.1f}" font-size="12" font-weight="700" fill="{BLUE}">d₁: 2x + y = 8</text>
  <text x="{mp(6.0, 2.7)[0]:.1f}" y="{mp(6.0, 2.7)[1]:.1f}" font-size="12" font-weight="700" fill="{INDIGO}">d₂: x + 2y = 10</text>
  <text x="{mp(5.4, 1.5)[0]:.1f}" y="{mp(5.4, 1.5)[1]:.1f}" font-size="12" font-weight="700" fill="{AMBER}">F = 40x + 50y = 280</text>

  <!-- Right Panel: System & Vertex Table -->
  <rect x="486" y="58" width="248" height="280" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="610" y="80" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">Hệ ràng buộc &amp; Đỉnh tối ưu</text>
  <rect x="500" y="90" width="220" height="72" rx="8" fill="{SLATE_50}" stroke="{SLATE_200}"/>
  <text x="514" y="110" font-size="12.5" font-weight="700" fill="{BLUE}">• 2x + y ≤ 8   (nướng máy)</text>
  <text x="514" y="131" font-size="12.5" font-weight="700" fill="{INDIGO}">• x + 2y ≤ 10 (trang trí)</text>
  <text x="514" y="152" font-size="12.5" font-weight="700" fill="{SLATE_700}">• x ≥ 0 ;  y ≥ 0</text>

  <!-- Table header -->
  <rect x="500" y="174" width="220" height="28" rx="6" fill="{NAVY}"/>
  <text x="540" y="193" text-anchor="middle" font-size="12" font-weight="700" fill="#FFFFFF">Đỉnh</text>
  <text x="646" y="193" text-anchor="middle" font-size="12" font-weight="700" fill="#FFFFFF">F = 40x + 50y</text>

  <rect x="500" y="204" width="220" height="28" fill="#FFFFFF" stroke="{SLATE_200}"/>
  <text x="540" y="223" text-anchor="middle" font-size="12" font-weight="600" fill="{SLATE_700}">O(0; 0)</text>
  <text x="646" y="223" text-anchor="middle" font-size="12" font-weight="600" fill="{SLATE_700}">0</text>

  <rect x="500" y="232" width="220" height="28" fill="{SLATE_50}" stroke="{SLATE_200}"/>
  <text x="540" y="251" text-anchor="middle" font-size="12" font-weight="600" fill="{BLUE}">A(4; 0)</text>
  <text x="646" y="251" text-anchor="middle" font-size="12" font-weight="600" fill="{SLATE_700}">160</text>

  <rect x="500" y="260" width="220" height="28" fill="#FFFFFF" stroke="{SLATE_200}"/>
  <text x="540" y="279" text-anchor="middle" font-size="12" font-weight="600" fill="{INDIGO}">C(0; 5)</text>
  <text x="646" y="279" text-anchor="middle" font-size="12" font-weight="600" fill="{SLATE_700}">250</text>

  <rect x="500" y="288" width="220" height="34" rx="6" fill="#ECFDF5" stroke="{EMERALD}" stroke-width="1.8"/>
  <text x="540" y="310" text-anchor="middle" font-size="12.5" font-weight="700" fill="{ROSE}">B(2; 4)</text>
  <text x="646" y="310" text-anchor="middle" font-size="13" font-weight="700" fill="{EMERALD}">280 (MAX)</text>
'''
    return wrap_svg(
        10,
        "MIỀN NGHIỆM HỆ BẤT PHƯƠNG TRÌNH & TỐI ƯU TUYẾN TÍNH",
        body,
        "Định lí: F(x; y) = ax + by đạt GTLN / GTNN trên miền đa giác lồi tại ít nhất một ĐỈNH của đa giác",
    )


def diag_math_10_topic_3() -> str:
    """Hàm số bậc hai y = ax² + bx + c: Left a > 0 vs Right a < 0."""
    # Left plot: y = x^2 - 4x + 3, x in [-0.7, 4.7], y in [-1.8, 5.5]
    ox1, oy1 = 104.0, 264.0
    sx1, sy1 = 44.0, 31.0

    def mp1(x: float, y: float) -> Tuple[float, float]:
        return (ox1 + x * sx1, oy1 - y * sy1)

    p1_path = curve_path(lambda x: x * x - 4 * x + 3, -0.45, 4.45, mp1, 100, (-1.6, 5.2))
    I1 = mp1(2, -1)
    r1a, r1b = mp1(1, 0), mp1(3, 0)
    yc1 = mp1(0, 3)

    # Right plot: y = -0.25 x^2 + 4 (arch example), x in [-4.8, 4.8], y in [-1.5, 5.2]
    ox2, oy2 = 562.0, 272.0
    sx2, sy2 = 32.0, 36.0

    def mp2(x: float, y: float) -> Tuple[float, float]:
        return (ox2 + x * sx2, oy2 - y * sy2)

    p2_path = curve_path(lambda x: -0.25 * x * x + 4.0, -4.5, 4.5, mp2, 100, (-1.4, 4.8))
    I2 = mp2(0, 4)
    r2a, r2b = mp2(-4, 0), mp2(4, 0)
    cl_l, cl_r = mp2(-2, 3), mp2(2, 3)

    body = f'''
  <!-- Left Card: a > 0 -->
  <rect x="24" y="54" width="348" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(198, 72, "Trường hợp a > 0  (y = x² − 4x + 3)", 260, 24, "#EFF6FF", BLUE, "#BFDBFE", 12.5)}
  {axes_2d(ox1, oy1, 46, 352, 92, 330)}
  <!-- Symmetry axis x = 2 -->
  <line x1="{I1[0]:.1f}" y1="98" x2="{I1[0]:.1f}" y2="328" stroke="{INDIGO}" stroke-width="1.8" stroke-dasharray="6 4"/>
  <text x="{I1[0] + 6:.1f}" y="114" font-size="12" font-weight="700" fill="{INDIGO}">x = −b/(2a) = 2</text>

  <!-- Parabola -->
  <path d="{p1_path}" fill="none" stroke="{BLUE}" stroke-width="3.2" stroke-linecap="round"/>

  <!-- Monotonicity cues -->
  <text x="{mp1(0.4, 3.8)[0]:.1f}" y="{mp1(0.4, 3.8)[1]:.1f}" font-size="12" font-weight="700" fill="{ROSE}">↘ Nghịch biến</text>
  <text x="{mp1(3.2, 3.8)[0]:.1f}" y="{mp1(3.2, 3.8)[1]:.1f}" font-size="12" font-weight="700" fill="{EMERALD}">↗ Đồng biến</text>

  <!-- Key points -->
  <line x1="{ox1:.1f}" y1="{I1[1]:.1f}" x2="{I1[0]:.1f}" y2="{I1[1]:.1f}" stroke="{SLATE_400}" stroke-width="1.3" stroke-dasharray="4 3"/>
  {dot(I1[0], I1[1], ROSE, 5.5)}
  {dot(r1a[0], r1a[1], BLUE, 4.4)}
  {dot(r1b[0], r1b[1], BLUE, 4.4)}
  {dot(yc1[0], yc1[1], SLATE_700, 4.2)}
  <text x="{I1[0] + 8:.1f}" y="{I1[1] + 18:.1f}" font-size="12" font-weight="700" fill="{ROSE}">Đỉnh I(2; −1) · GTNN</text>
  <text x="{r1a[0] - 8:.1f}" y="{oy1 + 17:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{SLATE_700}">1</text>
  <text x="{r1b[0] + 8:.1f}" y="{oy1 + 17:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{SLATE_700}">3</text>
  <text x="{ox1 - 12:.1f}" y="{yc1[1] + 4:.1f}" text-anchor="end" font-size="12" font-weight="700" fill="{SLATE_700}">3</text>
  <text x="{ox1 - 10:.1f}" y="{I1[1] + 4:.1f}" text-anchor="end" font-size="12" font-weight="700" fill="{ROSE}">−1</text>

  <!-- Right Card: a < 0 -->
  <rect x="388" y="54" width="348" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(562, 72, "Trường hợp a < 0  (y = −¼x² + 4)", 256, 24, "#ECFDF5", EMERALD, "#A7F3D0", 12.5)}
  {axes_2d(ox2, oy2, 404, 722, 92, 330)}
  <!-- Arch clearance rectangle x in [-2,2], y in [0,3] -->
  <rect x="{cl_l[0]:.1f}" y="{cl_l[1]:.1f}" width="{cl_r[0] - cl_l[0]:.1f}" height="{oy2 - cl_l[1]:.1f}" fill="#FEF3C7" fill-opacity="0.55" stroke="{AMBER}" stroke-width="1.6" stroke-dasharray="5 3"/>
  <text x="{ox2:.1f}" y="{(cl_l[1] + oy2) / 2 + 6:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{AMBER}">Xe rộng 4m: h &lt; 3m</text>

  <!-- Parabola -->
  <path d="{p2_path}" fill="none" stroke="{EMERALD}" stroke-width="3.2" stroke-linecap="round"/>
  <!-- Monotonicity cues -->
  <text x="412" y="138" font-size="12" font-weight="700" fill="{EMERALD}">↗ Đồng biến</text>
  <text x="632" y="138" font-size="12" font-weight="700" fill="{ROSE}">↘ Nghịch biến</text>

  {dot(I2[0], I2[1], AMBER, 5.5)}
  {dot(r2a[0], r2a[1], EMERALD, 4.4)}
  {dot(r2b[0], r2b[1], EMERALD, 4.4)}
  <text x="{I2[0] + 10:.1f}" y="{I2[1] - 4:.1f}" font-size="12" font-weight="700" fill="{AMBER}">I(0; 4) · GTLN</text>
  <text x="{r2a[0]:.1f}" y="{oy2 + 18:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{SLATE_700}">−4</text>
  <text x="{r2b[0]:.1f}" y="{oy2 + 18:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{SLATE_700}">4</text>
'''
    return wrap_svg(
        10,
        "HÀM SỐ BẬC HAI y = ax² + bx + c  —  ĐỈNH, TRỤC ĐỐI XỨNG & BỀ LÕM",
        body,
        "Đỉnh I(−b/(2a); −Δ/(4a))  |  Trục x = −b/(2a)  |  a > 0: lõm lên (GTNN) · a < 0: lõm xuống (GTLN)",
    )


def diag_math_10_topic_4() -> str:
    """Dấu của tam thức bậc hai: Δ < 0, Δ = 0, Δ > 0 + Bảng xét dấu."""
    # 3 mini parabola plots at top y=[58..198]
    def mini_parabola(cx: float, title: str, badge_bg: str, badge_fg: str, fn: Callable[[float], float], extra: str) -> str:
        x0 = cx - 106
        oy = 166.0

        def mp(x: float, y: float) -> Tuple[float, float]:
            return (cx + x * 32.0, oy - y * 24.0)

        p = curve_path(fn, -2.15, 2.15, mp, 80, (-1.1, 3.0))
        return f'''
  <rect x="{x0:.1f}" y="54" width="212" height="146" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.3"/>
  {pill(cx, 72, title, 186, 23, badge_bg, badge_fg, SLATE_200, 12.5)}
  <line x1="{cx - 90:.1f}" y1="{oy:.1f}" x2="{cx + 90:.1f}" y2="{oy:.1f}" stroke="{SLATE_500}" stroke-width="1.7" marker-end="url(#arr-slate)"/>
  <text x="{cx + 88:.1f}" y="{oy + 15:.1f}" text-anchor="end" font-size="12" font-weight="700" font-style="italic" fill="{SLATE_600}">x</text>
  <path d="{p}" fill="none" stroke="{BLUE}" stroke-width="2.8"/>
  {extra}
'''

    # Case 1: Delta < 0 => y = 0.6 x^2 + 0.65
    ex1 = (
        f'<text x="{134}" y="140" text-anchor="middle" font-size="13" font-weight="700" fill="{EMERALD}">+  +  +  +</text>'
        f'<text x="{134}" y="188" text-anchor="middle" font-size="12" font-weight="700" fill="{EMERALD}">Luôn cùng dấu a (∀x ∈ ℝ)</text>'
    )
    # Case 2: Delta = 0 => y = 0.65 x^2
    ex2 = (
        f'{dot(380, 166, AMBER, 5.0)}'
        f'<text x="334" y="150" text-anchor="middle" font-size="13" font-weight="700" fill="{EMERALD}">+</text>'
        f'<text x="426" y="150" text-anchor="middle" font-size="13" font-weight="700" fill="{EMERALD}">+</text>'
        f'<text x="380" y="188" text-anchor="middle" font-size="12" font-weight="700" fill="{AMBER}">Bằng 0 tại x₀ = −b/(2a)</text>'
    )
    # Case 3: Delta > 0 => y = 0.75*(x^2 - 1.44), roots at +/-1.2 => px = 626 +/- 38.4
    r_l, r_r = 626 - 38.4, 626 + 38.4
    neg_area = area_path(lambda x: 0.75 * (x * x - 1.44), -1.2, 1.2, 0.0, lambda x, y: (626 + x * 32.0, 166.0 - y * 24.0), 40)
    ex3 = (
        f'<path d="{neg_area}" fill="{ROSE}" fill-opacity="0.22"/>'
        f'{dot(r_l, 166, ROSE, 4.8)}{dot(r_r, 166, ROSE, 4.8)}'
        f'<text x="{r_l - 8:.1f}" y="184" text-anchor="middle" font-size="12" font-weight="700" fill="{SLATE_700}">x₁</text>'
        f'<text x="{r_r + 8:.1f}" y="184" text-anchor="middle" font-size="12" font-weight="700" fill="{SLATE_700}">x₂</text>'
        f'<text x="564" y="148" text-anchor="middle" font-size="13" font-weight="700" fill="{EMERALD}">+</text>'
        f'<text x="626" y="181" text-anchor="middle" font-size="14" font-weight="700" fill="{ROSE}">−</text>'
        f'<text x="688" y="148" text-anchor="middle" font-size="13" font-weight="700" fill="{EMERALD}">+</text>'
    )

    body = (
        mini_parabola(134, "Δ < 0  (Vô nghiệm)", "#ECFDF5", EMERALD, lambda x: 0.55 * x * x + 0.65, ex1)
        + mini_parabola(380, "Δ = 0  (Nghiệm kép)", "#FEF3C7", AMBER, lambda x: 0.62 * x * x, ex2)
        + mini_parabola(626, "Δ > 0  (Hai nghiệm x₁, x₂)", "#FFE4E6", ROSE, lambda x: 0.75 * (x * x - 1.44), ex3)
    )

    # Bottom Sign Chart Table (y=[212..342])
    body += f'''
  <rect x="28" y="212" width="704" height="132" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="200" y="234" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">BẢNG XÉT DẤU TAM THỨC BẬC HAI (Δ &gt; 0)</text>
  {pill(565, 230, "Quy tắc vàng: TRONG TRÁI — NGOÀI CÙNG", 300, 24, "#EEF2FF", INDIGO, "#C7D2FE", 12)}

  <!-- Table grid -->
  <rect x="44" y="248" width="672" height="62" rx="6" fill="{SLATE_50}" stroke="{SLATE_300}" stroke-width="1.4"/>
  <line x1="136" y1="248" x2="136" y2="310" stroke="{SLATE_300}" stroke-width="1.4"/>
  <line x1="44" y1="278" x2="716" y2="278" stroke="{SLATE_300}" stroke-width="1.4"/>
  <!-- x row -->
  <text x="90" y="268" text-anchor="middle" font-size="13" font-weight="700" font-style="italic" fill="{NAVY}">x</text>
  <text x="164" y="268" text-anchor="middle" font-size="13" font-weight="700" fill="{SLATE_700}">−∞</text>
  <text x="328" y="268" text-anchor="middle" font-size="13" font-weight="700" fill="{ROSE}">x₁</text>
  <text x="524" y="268" text-anchor="middle" font-size="13" font-weight="700" fill="{ROSE}">x₂</text>
  <text x="688" y="268" text-anchor="middle" font-size="13" font-weight="700" fill="{SLATE_700}">+∞</text>
  <!-- f(x) row -->
  <text x="90" y="299" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">f(x)</text>
  <rect x="137" y="279" width="183" height="30" fill="#ECFDF5"/>
  <rect x="336" y="279" width="180" height="30" fill="#FFE4E6"/>
  <rect x="532" y="279" width="183" height="30" fill="#ECFDF5"/>
  <text x="228" y="299" text-anchor="middle" font-size="12.5" font-weight="700" fill="{EMERALD}">Cùng dấu a</text>
  <text x="328" y="299" text-anchor="middle" font-size="13" font-weight="700" fill="{SLATE_900}">0</text>
  <text x="426" y="299" text-anchor="middle" font-size="12.5" font-weight="700" fill="{ROSE}">Trái dấu a</text>
  <text x="524" y="299" text-anchor="middle" font-size="13" font-weight="700" fill="{SLATE_900}">0</text>
  <text x="624" y="299" text-anchor="middle" font-size="12.5" font-weight="700" fill="{EMERALD}">Cùng dấu a</text>

  <text x="380" y="332" text-anchor="middle" font-size="12.5" font-weight="700" fill="{NAVY}">f(x) &gt; 0 ∀x ∈ ℝ ⇔ a &gt; 0 và Δ &lt; 0   |   f(x) ≥ 0 ∀x ∈ ℝ ⇔ a &gt; 0 và Δ ≤ 0</text>
'''
    return wrap_svg(
        10,
        "ĐỊNH LÍ DẤU TAM THỨC BẬC HAI f(x) = ax² + bx + c (a ≠ 0)",
        body,
        "Chú ý khi hệ số a chứa tham số m: luôn xét riêng trường hợp a = 0 trước khi lập điều kiện Δ",
    )


def diag_math_10_topic_5() -> str:
    """Đại số tổ hợp: Decision tree (Rule of Product) + Pascal's Triangle (n=0..5)."""
    # Left panel: Decision Tree (x=24..370)
    # Root (72, 165) -> 2 branches (164, 114) & (164, 216) -> 3 branches each at x=266
    rx, ry = 66, 166
    l1 = [(158, 118, "A₁", BLUE), (158, 214, "A₂", INDIGO)]
    l2_y = [86, 118, 150, 182, 214, 246]
    l2_lbl = ["B₁", "B₂", "B₃", "B₁", "B₂", "B₃"]
    res_lbl = ["(A₁,B₁)", "(A₁,B₂)", "(A₁,B₃)", "(A₂,B₁)", "(A₂,B₂)", "(A₂,B₃)"]

    tree_svg = []
    for idx, (x1, y1, lbl, col) in enumerate(l1):
        tree_svg.append(f'<line x1="{rx}" y1="{ry}" x2="{x1}" y2="{y1}" stroke="{col}" stroke-width="2.2"/>')
        for j in range(3):
            k = idx * 3 + j
            y2 = l2_y[k]
            tree_svg.append(f'<line x1="{x1}" y1="{y1}" x2="256" y2="{y2}" stroke="{EMERALD}" stroke-width="1.8"/>')
            tree_svg.append(f'<circle cx="256" cy="{y2}" r="12" fill="#ECFDF5" stroke="{EMERALD}" stroke-width="1.8"/>')
            tree_svg.append(f'<text x="256" y="{y2 + 4}" text-anchor="middle" font-size="12" font-weight="700" fill="{EMERALD}">{l2_lbl[k]}</text>')
            tree_svg.append(f'<text x="278" y="{y2 + 4}" font-size="12" font-weight="600" fill="{SLATE_700}">→ {res_lbl[k]}</text>')
        tree_svg.append(f'<circle cx="{x1}" cy="{y1}" r="14" fill="#EFF6FF" stroke="{col}" stroke-width="2"/>')
        tree_svg.append(f'<text x="{x1}" y="{y1 + 4}" text-anchor="middle" font-size="12" font-weight="700" fill="{col}">{lbl}</text>')
    tree_svg.append(f'<circle cx="{rx}" cy="{ry}" r="15" fill="{NAVY}"/>')
    tree_svg.append(f'<text x="{rx}" y="{ry + 4}" text-anchor="middle" font-size="12" font-weight="700" fill="#FFFFFF">Gốc</text>')

    # Right panel: Pascal's Triangle n = 0..5 (x=392..736)
    pascal_rows = [
        [1],
        [1, 1],
        [1, 2, 1],
        [1, 3, 3, 1],
        [1, 4, 6, 4, 1],
        [1, 5, 10, 10, 5, 1],
    ]
    pcx = 574.0
    p_svg = []
    # Highlight sum 4 + 6 = 10 from row 4 (indices 1,2) to row 5 (index 2)
    dx_step = 48.0
    dy_step = 38.0
    y_start = 100.0
    # Coordinates helper
    def pnode(r: int, c: int) -> Tuple[float, float]:
        return (pcx + (c - r / 2.0) * dx_step, y_start + r * dy_step)

    # Draw golden addition connectors for 4 + 6 = 10
    p4_1, p4_2, p5_2 = pnode(4, 1), pnode(4, 2), pnode(5, 2)
    p_svg.append(f'<line x1="{p4_1[0]:.1f}" y1="{p4_1[1] + 13:.1f}" x2="{p5_2[0] - 5:.1f}" y2="{p5_2[1] - 14:.1f}" stroke="{AMBER}" stroke-width="2.4" marker-end="url(#arr-amber)"/>')
    p_svg.append(f'<line x1="{p4_2[0]:.1f}" y1="{p4_2[1] + 13:.1f}" x2="{p5_2[0] + 5:.1f}" y2="{p5_2[1] - 14:.1f}" stroke="{AMBER}" stroke-width="2.4" marker-end="url(#arr-amber)"/>')

    for r, row in enumerate(pascal_rows):
        ny = y_start + r * dy_step
        p_svg.append(f'<text x="412" y="{ny + 4:.1f}" font-size="12" font-weight="700" fill="{SLATE_500}">n = {r}</text>')
        for c, val in enumerate(row):
            nx, ny = pnode(r, c)
            is_hl = (r == 4 and c in (1, 2)) or (r == 5 and c == 2)
            bg = "#FEF3C7" if is_hl else ("#EEF2FF" if r >= 4 else "#F8FAFC")
            bd = AMBER if is_hl else (INDIGO if r >= 4 else SLATE_300)
            fg = "#92400E" if is_hl else (NAVY if r >= 4 else SLATE_700)
            p_svg.append(f'<rect x="{nx - 17:.1f}" y="{ny - 13:.1f}" width="34" height="26" rx="7" fill="{bg}" stroke="{bd}" stroke-width="1.6"/>')
            p_svg.append(f'<text x="{nx:.1f}" y="{ny + 4:.1f}" text-anchor="middle" font-size="12.5" font-weight="700" fill="{fg}">{val}</text>')

    body = f'''
  <!-- Left Card: Decision Tree -->
  <rect x="24" y="54" width="346" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="197" y="75" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">Sơ đồ hình cây (Quy tắc nhân: 2 × 3 = 6)</text>
  {"".join(tree_svg)}
  <rect x="36" y="270" width="322" height="62" rx="8" fill="{SLATE_50}" stroke="{SLATE_200}"/>
  <text x="197" y="291" text-anchor="middle" font-size="12.5" font-weight="700" fill="{BLUE}">Có thứ tự: Hoán vị Pₙ = n!  |  Chỉnh hợp Aₙᵏ</text>
  <text x="197" y="315" text-anchor="middle" font-size="12.5" font-weight="700" fill="{EMERALD}">Không thứ tự: Tổ hợp Cₙᵏ = Aₙᵏ / k!</text>

  <!-- Right Card: Pascal's Triangle -->
  <rect x="386" y="54" width="350" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="561" y="75" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">Tam giác Pascal &amp; Hệ số Nhị thức Newton</text>
  {"".join(p_svg)}
  <text x="561" y="328" text-anchor="middle" font-size="12" font-weight="700" fill="{AMBER}">Tính chất Pascal: C₄¹ + C₄² = C₅²  (4 + 6 = 10)</text>
'''
    return wrap_svg(
        10,
        "ĐẠI SỐ TỔ HỢP — SƠ ĐỒ CÂY, Pₙ · Aₙᵏ · Cₙᵏ & TAM GIÁC PASCAL",
        body,
        "Aₙᵏ = n!/(n−k)!  |  Cₙᵏ = n!/[k!(n−k)!]  |  (a+b)⁴: 1-4-6-4-1  |  (a+b)⁵: 1-5-10-10-5-1",
    )


def diag_math_10_topic_6() -> str:
    """Hệ thức lượng trong tam giác: Triangle ABC with exact circumcircle R and incircle r."""
    # Exact geometric construction: circumcenter O=(220, 200), R=118
    Ox, Oy, R = 222.0, 204.0, 114.0
    angA, angB, angC = math.radians(-108), math.radians(152), math.radians(24)
    Ax, Ay = Ox + R * math.cos(angA), Oy + R * math.sin(angA)
    Bx, By = Ox + R * math.cos(angB), Oy + R * math.sin(angB)
    Cx, Cy = Ox + R * math.cos(angC), Oy + R * math.sin(angC)

    # Side lengths
    a = math.hypot(Cx - Bx, Cy - By)
    b = math.hypot(Ax - Cx, Ay - Cy)
    c = math.hypot(Ax - Bx, Ay - By)
    perim = a + b + c
    # Exact Incenter I
    Ix = (a * Ax + b * Bx + c * Cx) / perim
    Iy = (a * Ay + b * By + c * Cy) / perim
    # Exact Inradius r = 2*Area / perim
    area = 0.5 * abs((Bx - Ax) * (Cy - Ay) - (Cx - Ax) * (By - Ay))
    r = 2.0 * area / perim
    # Foot of I onto BC
    bcx, bcy = Cx - Bx, Cy - By
    t_foot = ((Ix - Bx) * bcx + (Iy - By) * bcy) / (bcx * bcx + bcy * bcy)
    Fx, Fy = Bx + t_foot * bcx, By + t_foot * bcy

    # Angle arc at A between AB and AC
    dir_ab = math.atan2(By - Ay, Bx - Ax)
    dir_ac = math.atan2(Cy - Ay, Cx - Ax)
    arc_r = 26.0
    a1x, a1y = Ax + arc_r * math.cos(dir_ac), Ay + arc_r * math.sin(dir_ac)
    a2x, a2y = Ax + arc_r * math.cos(dir_ab), Ay + arc_r * math.sin(dir_ab)

    body = f'''
  <!-- Left Geometry Canvas -->
  <rect x="24" y="54" width="398" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <!-- Circumcircle (O, R) -->
  <circle cx="{Ox:.1f}" cy="{Oy:.1f}" r="{R:.1f}" fill="#EFF6FF" fill-opacity="0.35" stroke="{BLUE}" stroke-width="2" stroke-dasharray="6 4"/>
  <!-- Triangle ABC -->
  <polygon points="{Ax:.1f},{Ay:.1f} {Bx:.1f},{By:.1f} {Cx:.1f},{Cy:.1f}" fill="#FFFFFF" fill-opacity="0.82" stroke="{NAVY}" stroke-width="2.8" stroke-linejoin="round"/>
  <!-- Incircle (I, r) -->
  <circle cx="{Ix:.1f}" cy="{Iy:.1f}" r="{r:.1f}" fill="#ECFDF5" fill-opacity="0.72" stroke="{EMERALD}" stroke-width="2.2"/>

  <!-- Angle A arc -->
  <path d="M {a1x:.1f} {a1y:.1f} A {arc_r:.1f} {arc_r:.1f} 0 0 1 {a2x:.1f} {a2y:.1f}" fill="none" stroke="{AMBER}" stroke-width="2.4"/>
  <text x="{Ax + 12:.1f}" y="{Ay + 40:.1f}" font-size="12.5" font-weight="700" fill="{AMBER}">A</text>

  <!-- Radius R = OC -->
  <line x1="{Ox:.1f}" y1="{Oy:.1f}" x2="{Cx:.1f}" y2="{Cy:.1f}" stroke="{BLUE}" stroke-width="2.2"/>
  <text x="{(Ox + Cx) / 2 + 8:.1f}" y="{(Oy + Cy) / 2 - 4:.1f}" font-size="13" font-weight="700" fill="{BLUE}">R</text>
  <!-- Radius r = IF -->
  <line x1="{Ix:.1f}" y1="{Iy:.1f}" x2="{Fx:.1f}" y2="{Fy:.1f}" stroke="{EMERALD}" stroke-width="2.2"/>
  {right_angle_mark(Fx, Fy, Ix, Iy, Cx, Cy, 8.5, EMERALD, 1.5)}
  <text x="{(Ix + Fx) / 2 + 9:.1f}" y="{(Iy + Fy) / 2 + 4:.1f}" font-size="13" font-weight="700" fill="{EMERALD}">r</text>

  <!-- Centers & Vertices -->
  {dot(Ox, Oy, BLUE, 4.4)}
  {dot(Ix, Iy, EMERALD, 4.4)}
  {dot(Ax, Ay, NAVY, 4.8)}{dot(Bx, By, NAVY, 4.8)}{dot(Cx, Cy, NAVY, 4.8)}

  <text x="{Ox - 16:.1f}" y="{Oy - 6:.1f}" font-size="12.5" font-weight="700" fill="{BLUE}">O</text>
  <text x="{Ix - 14:.1f}" y="{Iy - 4:.1f}" font-size="12.5" font-weight="700" fill="{EMERALD}">I</text>
  <text x="{Ax - 4:.1f}" y="{Ay - 12:.1f}" text-anchor="middle" font-size="14" font-weight="700" fill="{NAVY}">A</text>
  <text x="{Bx - 16:.1f}" y="{By + 8:.1f}" text-anchor="middle" font-size="14" font-weight="700" fill="{NAVY}">B</text>
  <text x="{Cx + 15:.1f}" y="{Cy + 8:.1f}" text-anchor="middle" font-size="14" font-weight="700" fill="{NAVY}">C</text>

  <!-- Side labels a, b, c -->
  <text x="{(Bx + Cx) / 2 - 12:.1f}" y="{(By + Cy) / 2 + 22:.1f}" font-size="13.5" font-weight="700" font-style="italic" fill="{ROSE}">a</text>
  <text x="{(Ax + Cx) / 2 + 12:.1f}" y="{(Ay + Cy) / 2 - 6:.1f}" font-size="13.5" font-weight="700" font-style="italic" fill="{INDIGO}">b</text>
  <text x="{(Ax + Bx) / 2 - 16:.1f}" y="{(Ay + By) / 2 - 2:.1f}" font-size="13.5" font-weight="700" font-style="italic" fill="{INDIGO}">c</text>

  <!-- Right Panel: Core Formula Cards -->
  <rect x="438" y="54" width="298" height="84" rx="10" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.5"/>
  <text x="587" y="76" text-anchor="middle" font-size="13" font-weight="700" fill="{BLUE}">1. ĐỊNH LÍ CÔSIN</text>
  <text x="587" y="102" text-anchor="middle" font-size="13.5" font-weight="700" fill="{SLATE_900}">a² = b² + c² − 2bc·cos A</text>
  <text x="587" y="124" text-anchor="middle" font-size="12" font-weight="600" fill="{SLATE_700}">⇒  cos A = (b² + c² − a²) / (2bc)</text>

  <rect x="438" y="148" width="298" height="72" rx="10" fill="#EEF2FF" stroke="#C7D2FE" stroke-width="1.5"/>
  <text x="587" y="170" text-anchor="middle" font-size="13" font-weight="700" fill="{INDIGO}">2. ĐỊNH LÍ SIN</text>
  <text x="587" y="198" text-anchor="middle" font-size="13.5" font-weight="700" fill="{SLATE_900}">a / sin A = b / sin B = c / sin C = 2R</text>

  <rect x="438" y="230" width="298" height="114" rx="10" fill="#ECFDF5" stroke="#A7F3D0" stroke-width="1.5"/>
  <text x="587" y="252" text-anchor="middle" font-size="13" font-weight="700" fill="{EMERALD}">3. NĂM CÔNG THỨC DIỆN TÍCH S</text>
  <text x="587" y="276" text-anchor="middle" font-size="12.5" font-weight="700" fill="{SLATE_900}">S = ½ a·hₐ = ½ b·c·sin A</text>
  <text x="587" y="300" text-anchor="middle" font-size="12.5" font-weight="700" fill="{SLATE_900}">S = (a·b·c) / (4R) = p · r</text>
  <text x="587" y="324" text-anchor="middle" font-size="12.5" font-weight="700" fill="{NAVY}">S = √[ p(p−a)(p−b)(p−c) ]   (Heron)</text>
'''
    return wrap_svg(
        10,
        "HỆ THỨC LƯỢNG TRONG TAM GIÁC — ĐƯỜNG TRÒN NGOẠI TIẾP (R) & NỘI TIẾP (r)",
        body,
        "Góc bù nhau: sin(180°−α) = sin α ;  cos(180°−α) = −cos α  |  Nửa chu vi p = (a + b + c)/2",
    )


def diag_math_10_topic_7() -> str:
    """Vectơ trong mặt phẳng: Parallelogram rule + Dot product & angle projection."""
    # Left panel: Parallelogram ABCD
    A = (74.0, 268.0)
    B = (244.0, 268.0)
    D = (144.0, 134.0)
    C = (314.0, 134.0)
    I = ((A[0] + C[0]) / 2, (A[1] + C[1]) / 2)

    # Right panel: Dot product u . v with common origin O=(438, 250)
    Ox, Oy = 436.0, 254.0
    # v along horizontal right to (678, 254)
    Vx, Vy = 676.0, 254.0
    # u at angle 48 deg up-right, length 184
    ang = math.radians(-48)
    Ux, Uy = Ox + 184 * math.cos(ang), Oy + 184 * math.sin(ang)
    # Projection H of U onto v
    Hx, Hy = Ux, Oy
    # Angle arc radius 48
    ar = 48.0
    a1x, a1y = Ox + ar, Oy
    a2x, a2y = Ox + ar * math.cos(ang), Oy + ar * math.sin(ang)

    body = f'''
  <!-- Left Panel: Parallelogram Rule -->
  <rect x="24" y="54" width="346" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="197" y="76" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">Quy tắc Hình bình hành &amp; Trung điểm</text>

  <polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]},{C[1]} {D[0]},{D[1]}" fill="#EFF6FF" fill-opacity="0.45" stroke="none"/>
  <line x1="{B[0]}" y1="{B[1]}" x2="{C[0]}" y2="{C[1]}" stroke="{SLATE_400}" stroke-width="1.8" stroke-dasharray="5 4"/>
  <line x1="{D[0]}" y1="{D[1]}" x2="{C[0]}" y2="{C[1]}" stroke="{SLATE_400}" stroke-width="1.8" stroke-dasharray="5 4"/>

  <!-- Difference vector DB = AB - AD -->
  {arrow(D[0], D[1], B[0], B[1], ROSE, "arr-rose", 2.1, "6 4")}
  <!-- Edge vectors AB, AD -->
  {arrow(A[0], A[1], B[0], B[1], BLUE, "arr-blue", 3.0)}
  {arrow(A[0], A[1], D[0], D[1], EMERALD, "arr-emerald", 3.0)}
  <!-- Sum diagonal AC -->
  {arrow(A[0], A[1], C[0], C[1], INDIGO, "arr-indigo", 3.4)}

  {dot(A[0], A[1], NAVY, 4.5)}{dot(I[0], I[1], AMBER, 4.8)}
  <text x="{A[0] - 14}" y="{A[1] + 6}" font-size="13" font-weight="700" fill="{NAVY}">A</text>
  <text x="{B[0] + 10}" y="{B[1] + 6}" font-size="13" font-weight="700" fill="{BLUE}">B</text>
  <text x="{D[0] - 16}" y="{D[1] - 4}" font-size="13" font-weight="700" fill="{EMERALD}">D</text>
  <text x="{C[0] + 10}" y="{C[1] - 4}" font-size="13" font-weight="700" fill="{INDIGO}">C</text>
  <text x="{I[0] - 16}" y="{I[1] - 10}" font-size="12.5" font-weight="700" fill="{AMBER}">I</text>

  <text x="158" y="290" text-anchor="middle" font-size="12.5" font-weight="700" fill="{BLUE}">AB→</text>
  <text x="86" y="196" text-anchor="middle" font-size="12.5" font-weight="700" fill="{EMERALD}">AD→</text>
  <text x="272" y="196" text-anchor="middle" font-size="12.5" font-weight="700" fill="{INDIGO}">AC→ = AB→ + AD→</text>
  <text x="218" y="238" text-anchor="middle" font-size="12" font-weight="700" fill="{ROSE}">DB→ = AB→ − AD→</text>
  {pill(197, 322, "Trung điểm I:  AB→ + AD→ = 2·AI→", 270, 24, "#FEF3C7", "#92400E", "#FDE68A", 12)}

  <!-- Right Panel: Dot Product & Angle -->
  <rect x="386" y="54" width="350" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="561" y="76" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">Góc giữa hai vectơ &amp; Tích vô hướng</text>

  <!-- Projection drop line -->
  <line x1="{Ux:.1f}" y1="{Uy:.1f}" x2="{Hx:.1f}" y2="{Hy:.1f}" stroke="{SLATE_400}" stroke-width="1.8" stroke-dasharray="5 4"/>
  {right_angle_mark(Hx, Hy, Ux, Uy, Ox, Oy, 10, SLATE_600, 1.5)}
  <!-- Highlighted projection segment on v -->
  <line x1="{Ox:.1f}" y1="{Oy + 5:.1f}" x2="{Hx:.1f}" y2="{Hy + 5:.1f}" stroke="{AMBER}" stroke-width="4.2" stroke-linecap="round"/>

  <!-- Angle arc -->
  <path d="M {a1x:.1f} {a1y:.1f} A {ar:.1f} {ar:.1f} 0 0 0 {a2x:.1f} {a2y:.1f}" fill="#FEF3C7" fill-opacity="0.55" stroke="{AMBER}" stroke-width="2.2"/>
  <text x="{Ox + 62:.1f}" y="{Oy - 18:.1f}" font-size="13.5" font-weight="700" fill="{AMBER}">θ</text>

  <!-- Vectors u and v -->
  {arrow(Ox, Oy, Vx, Vy, EMERALD, "arr-emerald", 3.2)}
  {arrow(Ox, Oy, Ux, Uy, BLUE, "arr-blue", 3.2)}
  {dot(Ox, Oy, NAVY, 5.0)}

  <text x="{Ox - 14:.1f}" y="{Oy + 16:.1f}" font-size="13" font-weight="700" fill="{NAVY}">O</text>
  <text x="{Ux - 24:.1f}" y="{Uy - 6:.1f}" font-size="13.5" font-weight="700" fill="{BLUE}">u→</text>
  <text x="{Vx - 12:.1f}" y="{Vy - 10:.1f}" font-size="13.5" font-weight="700" fill="{EMERALD}">v→</text>
  <text x="{(Ox + Hx) / 2:.1f}" y="{Oy + 24:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{AMBER}">|u→|·cos θ</text>

  <rect x="404" y="286" width="314" height="46" rx="8" fill="#EEF2FF" stroke="#C7D2FE"/>
  <text x="561" y="306" text-anchor="middle" font-size="12.5" font-weight="700" fill="{NAVY}">u→ · v→ = |u→| · |v→| · cos(u→, v→)</text>
  <text x="561" y="324" text-anchor="middle" font-size="12" font-weight="700" fill="{ROSE}">u→ ⊥ v→ ⇔ u→ · v→ = 0   (Nhớ đưa về chung gốc O!)</text>
'''
    return wrap_svg(
        10,
        "VECTƠ TRONG MẶT PHẲNG — HÌNH BÌNH HÀNH & TÍCH VÔ HƯỚNG",
        body,
        "Quy tắc 3 điểm: AB→ + BC→ = AC→  |  Trọng tâm G: MA→ + MB→ + MC→ = 3·MG→  |  (u→)² = |u→|²",
    )


def diag_math_10_topic_8() -> str:
    """Phương pháp tọa độ trong mặt phẳng Oxy: Line normal/direction + Circle tangent."""
    # Left panel: Oxy line d: 3x - 4y + 5 = 0, normal n=(3,-4), dir u=(4,3), distance d(M, d)
    ox1, oy1 = 74.0, 294.0
    # Line passing through M0(160, 206) with direction (4, -3) in SVG coords (slope up-right)
    # Unit dir along line: (0.8, -0.6); normal up-left: (-0.6, -0.8)
    m0x, m0y = 178.0, 214.0
    ux, uy = 0.8, -0.6
    nx, ny = -0.6, -0.8
    l1x, l1y = m0x - 108 * ux, m0y - 108 * uy
    l2x, l2y = m0x + 165 * ux, m0y + 165 * uy
    # Normal vector from M0
    nvx, nvy = m0x + 68 * nx, m0y + 68 * ny
    # Direction vector from M0
    uvx, uvy = m0x + 86 * ux, m0y + 86 * uy
    # External point M and foot H on line
    hx, hy = m0x + 92 * ux, m0y + 92 * uy
    mx, my = hx - 74 * nx, hy - 74 * ny  # below-right of line

    # Right panel: Circle (C) centered at I(534, 196), R = 74, tangent at T
    Ix, Iy, R = 534.0, 196.0, 72.0
    angT = math.radians(-35)
    Tx, Ty = Ix + R * math.cos(angT), Iy + R * math.sin(angT)
    # Tangent unit vector perpendicular to radial (cos, sin) is (-sin, cos)
    tx, ty = -math.sin(angT), math.cos(angT)
    t1x, t1y = Tx - 92 * tx, Ty - 92 * ty
    t2x, t2y = Tx + 115 * tx, Ty + 115 * ty

    body = f'''
  <!-- Left Panel: Line in Oxy -->
  <rect x="24" y="54" width="346" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="197" y="75" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">Đường thẳng d: ax + by + c = 0 &amp; Khoảng cách</text>
  {axes_2d(ox1, oy1, 44, 354, 92, 326)}

  <!-- Line d -->
  <line x1="{l1x:.1f}" y1="{l1y:.1f}" x2="{l2x:.1f}" y2="{l2y:.1f}" stroke="{NAVY}" stroke-width="2.6"/>
  <text x="{l2x - 8:.1f}" y="{l2y - 10:.1f}" text-anchor="end" font-size="12.5" font-weight="700" fill="{NAVY}">d</text>

  <!-- Normal & Direction vectors -->
  {arrow(m0x, m0y, nvx, nvy, ROSE, "arr-rose", 2.8)}
  {arrow(m0x, m0y, uvx, uvy, BLUE, "arr-blue", 2.8)}
  {right_angle_mark(m0x, m0y, nvx, nvy, uvx, uvy, 10, ROSE, 1.6)}

  <!-- Distance drop MH -->
  <line x1="{mx:.1f}" y1="{my:.1f}" x2="{hx:.1f}" y2="{hy:.1f}" stroke="{EMERALD}" stroke-width="2.2" stroke-dasharray="5 3"/>
  {right_angle_mark(hx, hy, mx, my, l1x, l1y, 9.5, EMERALD, 1.5)}

  {dot(m0x, m0y, NAVY, 4.6)}{dot(mx, my, EMERALD, 5.0)}{dot(hx, hy, EMERALD, 3.8)}
  <text x="{nvx - 6:.1f}" y="{nvy - 6:.1f}" text-anchor="end" font-size="12.5" font-weight="700" fill="{ROSE}">n→ = (a; b)</text>
  <text x="{uvx + 6:.1f}" y="{uvy - 8:.1f}" font-size="12.5" font-weight="700" fill="{BLUE}">u→ = (−b; a)</text>
  <text x="{m0x - 6:.1f}" y="{m0y + 18:.1f}" text-anchor="end" font-size="12" font-weight="700" fill="{NAVY}">M₀(x₀; y₀)</text>
  <text x="{mx + 8:.1f}" y="{my + 5:.1f}" font-size="12.5" font-weight="700" fill="{EMERALD}">M</text>
  <text x="{(mx + hx) / 2 + 10:.1f}" y="{(my + hy) / 2 + 4:.1f}" font-size="12" font-weight="700" fill="{EMERALD}">d(M, d)</text>
  {pill(205, 324, "d(M, d) = |ax_M + by_M + c| / √(a² + b²)", 276, 24, "#ECFDF5", EMERALD, "#A7F3D0", 12)}

  <!-- Right Panel: Circle & Tangent -->
  <rect x="386" y="54" width="350" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="561" y="75" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">Đường tròn (C) &amp; Tiếp tuyến Δ tại M₀</text>

  <!-- Circle -->
  <circle cx="{Ix:.1f}" cy="{Iy:.1f}" r="{R:.1f}" fill="#EEF2FF" fill-opacity="0.55" stroke="{INDIGO}" stroke-width="2.8"/>
  <!-- Radius vector IM0 -->
  {arrow(Ix, Iy, Tx, Ty, BLUE, "arr-blue", 2.5)}
  <!-- Tangent line Delta -->
  <line x1="{t1x:.1f}" y1="{t1y:.1f}" x2="{t2x:.1f}" y2="{t2y:.1f}" stroke="{AMBER}" stroke-width="2.8"/>
  {right_angle_mark(Tx, Ty, Ix, Iy, t2x, t2y, 10, AMBER, 1.6)}

  {dot(Ix, Iy, INDIGO, 5.0)}{dot(Tx, Ty, ROSE, 5.2)}
  <text x="{Ix - 8:.1f}" y="{Iy + 20:.1f}" text-anchor="middle" font-size="12.5" font-weight="700" fill="{INDIGO}">I(a; b)</text>
  <text x="{(Ix + Tx) / 2 - 12:.1f}" y="{(Iy + Ty) / 2 - 8:.1f}" font-size="12.5" font-weight="700" fill="{BLUE}">R</text>
  <text x="{Tx + 12:.1f}" y="{Ty - 8:.1f}" font-size="12.5" font-weight="700" fill="{ROSE}">M₀(x₀; y₀)</text>
  <text x="{t2x - 10:.1f}" y="{t2y + 12:.1f}" font-size="12.5" font-weight="700" fill="{AMBER}">Tiếp tuyến Δ</text>

  <rect x="404" y="284" width="314" height="48" rx="8" fill="{SLATE_50}" stroke="{SLATE_200}"/>
  <text x="561" y="304" text-anchor="middle" font-size="12.5" font-weight="700" fill="{INDIGO}">(C): (x − a)² + (y − b)² = R²</text>
  <text x="561" y="323" text-anchor="middle" font-size="12" font-weight="700" fill="{AMBER}">Điều kiện tiếp xúc: d(I, Δ) = R  ·  n_Δ→ = IM₀→</text>
'''
    return wrap_svg(
        10,
        "PHƯƠNG PHÁP TỌA ĐỘ TRONG MẶT PHẲNG Oxy (ĐƯỜNG THẲNG & ĐƯỜNG TRÒN)",
        body,
        "Đường thẳng: n→=(a;b) ⊥ u→=(−b;a)  |  Đường tròn: R = √(a²+b²−c)  |  Tiếp xúc ⇔ d(I, Δ) = R",
    )


def diag_math_10_topic_9() -> str:
    """Thống kê mẫu số liệu không ghép nhóm: Ordered dot plot + Boxplot with Q1/Q2/Q3 & Outlier."""
    # Dataset: 4, 6, 7, 7, 8, 10, 17 (n = 7 => Q2 = 7, Q1 = 6, Q3 = 10, IQR = 4, Upper fence = 16, Outlier = 17!)
    # Scale x in [2, 18] mapped to px in [68, 692] => 39 px/unit
    def mx(val: float) -> float:
        return 68.0 + (val - 2.0) * 39.0

    data = [4, 6, 7, 7, 8, 10, 17]
    # Dot plot markers (stack duplicate 7s)
    dots_svg = []
    seen = {}
    for v in data:
        cnt = seen.get(v, 0)
        seen[v] = cnt + 1
        px = mx(v)
        py = 112.0 - cnt * 16.0
        col = ROSE if v == 17 else BLUE
        dots_svg.append(dot(px, py, col, 6.2))
        if cnt == 0:
            dots_svg.append(f'<text x="{px:.1f}" y="132" text-anchor="middle" font-size="12" font-weight="700" fill="{col}">{v}</text>')

    # Number line ticks 2..18
    axis_y = 248.0
    ticks = []
    for t in range(2, 19, 2):
        tx = mx(t)
        ticks.append(f'<line x1="{tx:.1f}" y1="{axis_y - 5}" x2="{tx:.1f}" y2="{axis_y + 5}" stroke="{SLATE_500}" stroke-width="1.5"/>')
        ticks.append(f'<text x="{tx:.1f}" y="{axis_y + 21}" text-anchor="middle" font-size="12" font-weight="600" fill="{SLATE_600}">{t}</text>')

    x_min, x_q1, x_q2, x_q3, x_wmax, x_uf, x_out = mx(4), mx(6), mx(7), mx(10), mx(10), mx(16), mx(17)
    x_mean = mx(59 / 7)  # 8.43
    box_y1, box_y2, box_mid = 164.0, 216.0, 190.0

    body = f'''
  <!-- Main Boxplot + Dotplot Panel -->
  <rect x="24" y="54" width="712" height="226" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="380" y="75" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">Mẫu sắp xếp: 4 ; 6 ; 7 ; 7 ; 8 ; 10 ; 17   —   Biểu đồ hộp &amp; Phát hiện ngoại lệ</text>

  <!-- Dot strip baseline -->
  <line x1="58" y1="112" x2="704" y2="112" stroke="{SLATE_200}" stroke-width="1.6"/>
  {"".join(dots_svg)}

  <!-- Upper fence dashed line at x = 16 -->
  <line x1="{x_uf:.1f}" y1="142" x2="{x_uf:.1f}" y2="{axis_y}" stroke="{ROSE}" stroke-width="2" stroke-dasharray="5 4"/>
  <text x="{x_uf - 6:.1f}" y="156" text-anchor="end" font-size="12" font-weight="700" fill="{ROSE}">Ngưỡng trên: Q₃ + 1,5·ΔQ = 16</text>

  <!-- Whisker left (4 to 6) -->
  <line x1="{x_min:.1f}" y1="{box_mid}" x2="{x_q1:.1f}" y2="{box_mid}" stroke="{NAVY}" stroke-width="2.4"/>
  <line x1="{x_min:.1f}" y1="{box_mid - 14}" x2="{x_min:.1f}" y2="{box_mid + 14}" stroke="{NAVY}" stroke-width="2.4"/>

  <!-- Box Q1 to Q3 -->
  <rect x="{x_q1:.1f}" y="{box_y1}" width="{x_q3 - x_q1:.1f}" height="{box_y2 - box_y1}" rx="4" fill="#EEF2FF" stroke="{INDIGO}" stroke-width="2.6"/>
  <!-- Median line Q2 = 7 -->
  <line x1="{x_q2:.1f}" y1="{box_y1}" x2="{x_q2:.1f}" y2="{box_y2}" stroke="{EMERALD}" stroke-width="3.6"/>
  <!-- Mean diamond marker at x̄ ≈ 8.43 -->
  <polygon points="{x_mean:.1f},{box_mid - 7} {x_mean + 7:.1f},{box_mid} {x_mean:.1f},{box_mid + 7} {x_mean - 7:.1f},{box_mid}" fill="{AMBER}" stroke="#FFFFFF" stroke-width="1.2"/>

  <!-- Outlier point at 17 -->
  <circle cx="{x_out:.1f}" cy="{box_mid}" r="7.5" fill="#FFE4E6" stroke="{ROSE}" stroke-width="2.4"/>
  <circle cx="{x_out:.1f}" cy="{box_mid}" r="3.2" fill="{ROSE}"/>
  <text x="{x_out:.1f}" y="{box_mid - 15}" text-anchor="middle" font-size="12" font-weight="700" fill="{ROSE}">Ngoại lệ</text>

  <!-- IQR bracket above box -->
  <line x1="{x_q1:.1f}" y1="150" x2="{x_q3:.1f}" y2="150" stroke="{INDIGO}" stroke-width="2"/>
  <line x1="{x_q1:.1f}" y1="145" x2="{x_q1:.1f}" y2="155" stroke="{INDIGO}" stroke-width="2"/>
  <line x1="{x_q3:.1f}" y1="145" x2="{x_q3:.1f}" y2="155" stroke="{INDIGO}" stroke-width="2"/>
  <text x="{(x_q1 + x_q3) / 2:.1f}" y="144" text-anchor="middle" font-size="12" font-weight="700" fill="{INDIGO}">ΔQ = Q₃ − Q₁ = 4 (50% dữ liệu)</text>

  <!-- Quartile annotations -->
  <text x="{x_q1:.1f}" y="234" text-anchor="middle" font-size="12" font-weight="700" fill="{INDIGO}">Q₁=6</text>
  <text x="{x_q2 + 12:.1f}" y="234" text-anchor="middle" font-size="12" font-weight="700" fill="{EMERALD}">Mₑ=7</text>
  <text x="{x_q3 + 10:.1f}" y="234" text-anchor="middle" font-size="12" font-weight="700" fill="{INDIGO}">Q₃=10</text>
  <text x="{x_mean + 42:.1f}" y="{box_mid + 4}" font-size="12" font-weight="700" fill="{AMBER}">◆ x̄ ≈ 8,43</text>

  <!-- Graduated Axis -->
  <line x1="54" y1="{axis_y}" x2="712" y2="{axis_y}" stroke="{SLATE_600}" stroke-width="1.8" marker-end="url(#arr-slate)"/>
  {"".join(ticks)}

  <!-- Bottom 3 Summary Cards -->
  <rect x="24" y="290" width="228" height="54" rx="9" fill="#ECFDF5" stroke="#A7F3D0" stroke-width="1.4"/>
  <text x="138" y="311" text-anchor="middle" font-size="12.5" font-weight="700" fill="{EMERALD}">Xu thế trung tâm</text>
  <text x="138" y="331" text-anchor="middle" font-size="12" font-weight="600" fill="{SLATE_700}">x̄ = Σxᵢ/n · Mₑ = Q₂ · Mₒ = 7</text>

  <rect x="266" y="290" width="228" height="54" rx="9" fill="#EEF2FF" stroke="#C7D2FE" stroke-width="1.4"/>
  <text x="380" y="311" text-anchor="middle" font-size="12.5" font-weight="700" fill="{INDIGO}">Mức độ phân tán</text>
  <text x="380" y="331" text-anchor="middle" font-size="12" font-weight="600" fill="{SLATE_700}">R = x_max−x_min · s = √s²</text>

  <rect x="508" y="290" width="228" height="54" rx="9" fill="#FFF1F2" stroke="#FECDD3" stroke-width="1.4"/>
  <text x="622" y="311" text-anchor="middle" font-size="12.5" font-weight="700" fill="{ROSE}">Giá trị bất thường (Ngoại lệ)</text>
  <text x="622" y="331" text-anchor="middle" font-size="12" font-weight="600" fill="{SLATE_700}">x &lt; Q₁−1,5ΔQ  hoặc  x &gt; Q₃+1,5ΔQ</text>
'''
    return wrap_svg(
        10,
        "THỐNG KÊ MẪU KHÔNG GHÉP NHÓM — TRUNG VỊ, TỨ PHÂN VỊ & BIỂU ĐỒ HỘP",
        body,
        "Luôn sắp mẫu tăng dần trước khi tìm Q₁, Q₂, Q₃  |  Trung vị Mₑ ổn định hơn x̄ khi có ngoại lệ",
    )


def diag_math_10_topic_10() -> str:
    """Xác suất cổ điển: 6×6 Dice Sample Space (n(Ω)=36) + Complement Event Ā visual."""
    # Left panel: 6x6 grid (x=66..372, y=94..328) => cell 48 x 38
    gx0, gy0, cw, ch = 72.0, 96.0, 49.0, 38.0
    grid_svg = []
    # Column & row headers
    for c in range(1, 7):
        grid_svg.append(f'<text x="{gx0 + (c - 0.5) * cw:.1f}" y="{gy0 - 8:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{BLUE}">{c}</text>')
    for r in range(1, 7):
        grid_svg.append(f'<text x="{gx0 - 12:.1f}" y="{gy0 + (r - 0.5) * ch + 4:.1f}" text-anchor="end" font-size="12" font-weight="700" fill="{INDIGO}">{r}</text>')

    for r in range(1, 7):
        for c in range(1, 7):
            x = gx0 + (c - 1) * cw
            y = gy0 + (r - 1) * ch
            hit = (r + c) == 8
            bg = "#D1FAE5" if hit else ("#F8FAFC" if (r + c) % 2 == 0 else "#FFFFFF")
            bd = EMERALD if hit else SLATE_200
            sw = 2.0 if hit else 1.0
            fg = "#065F46" if hit else SLATE_600
            fw = "700" if hit else "600"
            grid_svg.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{cw:.1f}" height="{ch:.1f}" fill="{bg}" stroke="{bd}" stroke-width="{sw}"/>')
            grid_svg.append(f'<text x="{x + cw / 2:.1f}" y="{y + ch / 2 + 4:.1f}" text-anchor="middle" font-size="12" font-weight="{fw}" fill="{fg}">({r},{c})</text>')

    body = f'''
  <!-- Left Panel: 6x6 Sample Space -->
  <rect x="24" y="54" width="364" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="206" y="75" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">Không gian mẫu 2 xúc xắc: n(Ω) = 6 × 6 = 36</text>
  {"".join(grid_svg)}
  <text x="219" y="339" text-anchor="middle" font-size="12" font-weight="700" fill="{EMERALD}">Ô màu xanh: Biến cố A "Tổng = 8" ⇒ n(A) = 5</text>

  <!-- Right Panel: Classical Definition & Complement -->
  <rect x="404" y="54" width="332" height="134" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="570" y="76" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">Định nghĩa Xác suất Cổ điển</text>
  {pill(570, 108, "P(A) = n(A) / n(Ω) = 5 / 36 ≈ 13,9%", 278, 30, "#ECFDF5", EMERALD, "#A7F3D0", 13)}

  <!-- Probability scale bar 0 to 1 -->
  <rect x="436" y="142" width="268" height="12" rx="6" fill="{SLATE_100}" stroke="{SLATE_300}"/>
  <rect x="436" y="142" width="38" height="12" rx="6" fill="{EMERALD}"/>
  <text x="436" y="172" font-size="12" font-weight="700" fill="{SLATE_600}">0 (∅)</text>
  <text x="570" y="172" text-anchor="middle" font-size="12" font-weight="700" fill="{NAVY}">0 ≤ P(A) ≤ 1</text>
  <text x="704" y="172" text-anchor="end" font-size="12" font-weight="700" fill="{SLATE_600}">1 (Ω)</text>

  <!-- Complement Event Card -->
  <rect x="404" y="198" width="332" height="146" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="570" y="220" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">Biến cố đối Ā = Ω \\ A</text>
  <!-- Split bar diagram -->
  <rect x="430" y="236" width="280" height="58" rx="10" fill="#FFF1F2" stroke="{ROSE}" stroke-width="2"/>
  <rect x="430" y="236" width="114" height="58" rx="10" fill="#DBEAFE" stroke="{BLUE}" stroke-width="2"/>
  <text x="487" y="261" text-anchor="middle" font-size="13" font-weight="700" fill="{BLUE}">Biến cố A</text>
  <text x="487" y="281" text-anchor="middle" font-size="12" font-weight="700" fill="{NAVY}">P(A)</text>
  <text x="627" y="261" text-anchor="middle" font-size="13" font-weight="700" fill="{ROSE}">Biến cố đối Ā</text>
  <text x="627" y="281" text-anchor="middle" font-size="12" font-weight="700" fill="{ROSE}">P(Ā) = 1 − P(A)</text>
  <text x="570" y="317" text-anchor="middle" font-size="12" font-weight="700" fill="{INDIGO}">Gặp "ít nhất 1..." ⇒ Tính P(A) = 1 − P(Ā)</text>
  <text x="570" y="335" text-anchor="middle" font-size="12" font-weight="600" fill="{SLATE_600}">(Cần đồng bộ cách đếm giữa n(A) và n(Ω))</text>
'''
    return wrap_svg(
        10,
        "XÁC SUẤT CỔ ĐIỂN — KHÔNG GIAN MẪU 6×6 & BIẾN CỐ ĐỐI",
        body,
        "P(A) = n(A) / n(Ω)  |  P(∅) = 0, P(Ω) = 1  |  P(A) + P(Ā) = 1  ⇒  P(A) = 1 − P(Ā)",
    )


def diag_math_10_lc_1() -> str:
    """Hệ phương trình bậc nhất 3 ẩn: 3-plane unique intersection + Gaussian elimination staircase."""
    # Left panel: 3 planes intersecting at unique point M(1; 2; 3) at center (182, 198)
    Mx, My = 182.0, 200.0
    # Horizontal plane P3 (Amber)
    p3 = "66,228 164,174 300,174 202,228"
    # Vertical-left plane P1 (Blue)
    p1 = "116,104 234,142 234,292 116,254"
    # Vertical-right plane P2 (Emerald)
    p2 = "132,140 258,104 258,256 132,292"

    body = f'''
  <!-- Left Panel: 3 Planes Intersecting at Unique Point M -->
  <rect x="24" y="54" width="320" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="184" y="75" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">Ý nghĩa hình học: 3 mặt phẳng cắt tại M</text>

  <!-- Planes P3, P1, P2 -->
  <polygon points="{p3}" fill="#FEF3C7" fill-opacity="0.72" stroke="{AMBER}" stroke-width="2"/>
  <polygon points="{p1}" fill="#DBEAFE" fill-opacity="0.52" stroke="{BLUE}" stroke-width="2"/>
  <polygon points="{p2}" fill="#D1FAE5" fill-opacity="0.52" stroke="{EMERALD}" stroke-width="2"/>

  <!-- Intersection lines meeting at M -->
  <line x1="{Mx}" y1="122" x2="{Mx}" y2="274" stroke="{INDIGO}" stroke-width="2.2" stroke-dasharray="5 3"/>
  <line x1="116" y1="200" x2="254" y2="200" stroke="{AMBER}" stroke-width="1.8" stroke-dasharray="4 3"/>
  <line x1="142" y1="224" x2="226" y2="176" stroke="{EMERALD}" stroke-width="1.8" stroke-dasharray="4 3"/>

  {dot(Mx, My, ROSE, 6.8)}
  <text x="72" y="216" font-size="12.5" font-weight="700" fill="{AMBER}">(P₃)</text>
  <text x="90" y="120" font-size="12.5" font-weight="700" fill="{BLUE}">(P₁)</text>
  <text x="266" y="120" font-size="12.5" font-weight="700" fill="{EMERALD}">(P₂)</text>
  {pill(256, 200, "M(1; 2; 3)", 78, 22, "#FFE4E6", ROSE, "#FDA4AF", 12)}
  <text x="184" y="318" text-anchor="middle" font-size="12" font-weight="700" fill="{SLATE_700}">Giao điểm duy nhất ⇔ Hệ có 1 nghiệm</text>
  <text x="184" y="335" text-anchor="middle" font-size="12" font-weight="600" fill="{SLATE_500}">(0x+0y+0z = c ≠ 0 ⇒ Hệ vô nghiệm)</text>

  <!-- Right Panel: Gaussian Elimination Staircase -->
  <rect x="360" y="54" width="376" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="548" y="75" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">Sơ đồ Khử Gauss (Đưa về dạng bậc thang)</text>

  <!-- Step 1: Original System -->
  <rect x="376" y="88" width="156" height="96" rx="8" fill="#EFF6FF" stroke="{BLUE}" stroke-width="1.6"/>
  <text x="454" y="106" text-anchor="middle" font-size="12" font-weight="700" fill="{BLUE}">1. Hệ ban đầu</text>
  <text x="390" y="128" font-size="12.5" font-weight="700" fill="{SLATE_900}">x +  y + z = 6</text>
  <text x="390" y="149" font-size="12.5" font-weight="700" fill="{SLATE_900}">2x − y + z = 3</text>
  <text x="390" y="170" font-size="12.5" font-weight="700" fill="{SLATE_900}">x + 2y − z = 2</text>

  <!-- Arrow Step 1 -> Step 2 -->
  {arrow(536, 136, 568, 136, INDIGO, "arr-indigo", 2.4)}
  <text x="552" y="124" text-anchor="middle" font-size="12" font-weight="700" fill="{INDIGO}">Khử</text>

  <!-- Step 2: Triangular Echelon System -->
  <rect x="572" y="88" width="150" height="96" rx="8" fill="#EEF2FF" stroke="{INDIGO}" stroke-width="1.8"/>
  <text x="647" y="106" text-anchor="middle" font-size="12" font-weight="700" fill="{INDIGO}">2. Dạng bậc thang</text>
  <!-- Staircase line highlighting upper triangle -->
  <polyline points="582,133 614,133 614,154 652,154 652,176" fill="none" stroke="{ROSE}" stroke-width="2" stroke-dasharray="3 2"/>
  <text x="586" y="128" font-size="12.5" font-weight="700" fill="{SLATE_900}">x + y + z = 6</text>
  <text x="620" y="149" font-size="12.5" font-weight="700" fill="{INDIGO}">−3y − z = −9</text>
  <text x="658" y="170" font-size="12.5" font-weight="700" fill="{ROSE}">−7z = −21</text>

  <!-- Arrow down to Step 3 -->
  {arrow(647, 188, 647, 214, EMERALD, "arr-emerald", 2.4)}

  <!-- Step 3: Back-substitution -->
  <rect x="376" y="218" width="346" height="112" rx="9" fill="#ECFDF5" stroke="{EMERALD}" stroke-width="1.8"/>
  <text x="549" y="240" text-anchor="middle" font-size="13" font-weight="700" fill="{EMERALD}">3. Thế ngược từ dưới lên (z → y → x)</text>
  {pill(436, 272, "z = 3", 80, 26, "#FFFFFF", ROSE, "#FDA4AF", 13)}
  {arrow(480, 272, 504, 272, EMERALD, "arr-emerald", 2.2)}
  {pill(548, 272, "y = 2", 80, 26, "#FFFFFF", INDIGO, "#C7D2FE", 13)}
  {arrow(592, 272, 616, 272, EMERALD, "arr-emerald", 2.2)}
  {pill(660, 272, "x = 1", 80, 26, "#FFFFFF", BLUE, "#BFDBFE", 13)}
  <text x="549" y="316" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">Nghiệm duy nhất:  (x; y; z) = (1; 2; 3)</text>
'''
    return wrap_svg(
        10,
        "HỆ PHƯƠNG TRÌNH BẬC NHẤT BA ẨN — PHƯƠNG PHÁP KHỬ GAUSS",
        body,
        "Phép biến đổi tương đương: Đổi chỗ PT · Nhân số c ≠ 0 · Cộng bội PT này vào PT khác → Dạng tam giác",
    )


def diag_math_10_lc_2() -> str:
    """Quy nạp toán học (Domino chain) & Nhị thức Newton mở rộng."""
    # Top half: Domino chain P(1), P(2), P(3), ..., P(k), P(k+1), ...
    dominoes = [
        (76, 152, 22, "P(1)", EMERALD, "#D1FAE5", "Bước 1"),
        (146, 150, 28, "P(2)", BLUE, "#DBEAFE", ""),
        (218, 150, 32, "P(3)", BLUE, "#DBEAFE", ""),
        (376, 152, 26, "P(k)", INDIGO, "#EEF2FF", "GT quy nạp"),
        (468, 154, 16, "P(k+1)", ROSE, "#FFE4E6", "Chứng minh"),
        (556, 156, 4, "P(k+2)", SLATE_500, "#F1F5F9", ""),
        (632, 156, 0, "P(n)", SLATE_500, "#F1F5F9", ""),
    ]
    dom_svg = []
    for cx, cy, deg, lbl, stroke_c, fill_c, sub in dominoes:
        dom_svg.append(
            f'<g transform="translate({cx},{cy}) rotate({deg})">'
            f'<rect x="-15" y="-44" width="30" height="72" rx="5" fill="{fill_c}" stroke="{stroke_c}" stroke-width="2.2"/>'
            f'<line x1="-11" y1="-8" x2="11" y2="-8" stroke="{stroke_c}" stroke-width="1.4"/>'
            f'<circle cx="0" cy="-26" r="3" fill="{stroke_c}"/>'
            f'<circle cx="0" cy="10" r="3" fill="{stroke_c}"/>'
            f"</g>"
        )
        dom_svg.append(f'<text x="{cx + 6}" y="196" text-anchor="middle" font-size="12" font-weight="700" fill="{stroke_c}">{lbl}</text>')
        if sub:
            dom_svg.append(f'<text x="{cx + 6}" y="94" text-anchor="middle" font-size="12" font-weight="700" fill="{stroke_c}">{sub}</text>')

    body = f'''
  <!-- Top Panel: Mathematical Induction Domino Chain -->
  <rect x="24" y="54" width="712" height="154" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="380" y="75" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">Nguyên lí Quy nạp Toán học — Hiệu ứng Domino vô hạn</text>
  <!-- Ground baseline -->
  <line x1="46" y1="180" x2="714" y2="180" stroke="{SLATE_400}" stroke-width="2"/>
  {"".join(dom_svg)}
  <!-- Ellipsis dots between P(3) and P(k) and after P(n) -->
  <text x="296" y="150" text-anchor="middle" font-size="20" font-weight="700" fill="{SLATE_400}">• • •</text>
  <text x="692" y="150" text-anchor="middle" font-size="20" font-weight="700" fill="{SLATE_400}">• • •</text>
  <!-- Push arrow on P(1) -->
  {arrow(36, 126, 58, 126, EMERALD, "arr-emerald", 2.8)}
  <!-- Implication curved arrow P(k) => P(k+1) -->
  <path d="M 398 106 Q 434 84 466 108" fill="none" stroke="{AMBER}" stroke-width="2.6" marker-end="url(#arr-amber)"/>
  <text x="434" y="90" text-anchor="middle" font-size="12" font-weight="700" fill="{AMBER}">⇒</text>

  <!-- Bottom Panel: Extended Newton Binomial -->
  <rect x="24" y="218" width="712" height="126" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="380" y="239" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">Nhị thức Newton mở rộng (∀n ∈ ℕ*)</text>

  <!-- Main formula boxes -->
  <rect x="44" y="250" width="388" height="44" rx="8" fill="#EEF2FF" stroke="#C7D2FE" stroke-width="1.6"/>
  <text x="238" y="278" text-anchor="middle" font-size="15.5" font-weight="700" fill="{NAVY}">(a + b)ⁿ  =  Σ (k = 0 → n)  Cₙᵏ · aⁿ⁻ᵏ · bᵏ</text>

  <!-- General term card -->
  <rect x="448" y="250" width="272" height="44" rx="8" fill="#ECFDF5" stroke="#A7F3D0" stroke-width="1.6"/>
  <text x="584" y="277" text-anchor="middle" font-size="13.5" font-weight="700" fill="{EMERALD}">Số hạng thứ (k+1): Tₖ₊₁ = Cₙᵏ aⁿ⁻ᵏ bᵏ</text>

  <!-- Bottom key facts -->
  {pill(144, 320, "Số số hạng = n + 1", 190, 24, "#EFF6FF", BLUE, "#BFDBFE", 12)}
  {pill(380, 320, "Mũ a giảm (n→0) · Mũ b tăng (0→n)", 254, 24, "#FEF3C7", "#92400E", "#FDE68A", 12)}
  {pill(624, 320, "Σ Cₙᵏ = 2ⁿ  (cho x = 1)", 202, 24, "#FFE4E6", ROSE, "#FDA4AF", 12)}
'''
    return wrap_svg(
        10,
        "QUY NẠP TOÁN HỌC & KHAI TRIỂN NHỊ THỨC NEWTON MỞ RỘNG",
        body,
        "Quy nạp: (1) Kiểm tra P(n₀) đúng  →  (2) Giả sử P(k) đúng, chứng minh P(k+1) đúng  ⇒  Đúng ∀n ≥ n₀",
    )


def diag_math_10_lc_3() -> str:
    """Ba đường Conic: Elip (e<1), Hypebol (e>1), Parabol (e=1) with foci, directrices, eccentricity."""
    # Panel 1: Ellipse (cx=138, cy=188), a=68, b=44 => c=sqrt(68^2-44^2)=51.85, e=0.76, directrix=a/e=89.2
    ex, ey = 138.0, 188.0
    ea, eb = 66.0, 42.0
    ec = math.sqrt(ea * ea - eb * eb)
    ed = ea * ea / ec  # 85.4
    # Point M on ellipse at angle -40 deg
    emx, emy = ex + ea * math.cos(math.radians(-42)), ey + eb * math.sin(math.radians(-42))

    # Panel 2: Hyperbola (cx=380, cy=188), a=28, b=34 => c=44.0, directrix=a^2/c=17.8
    hx, hy = 380.0, 188.0
    ha, hb = 28.0, 32.0
    hc = math.hypot(ha, hb)
    hd = ha * ha / hc

    def mp_h(x: float, y: float) -> Tuple[float, float]:
        return (hx + x, hy - y)

    # Right & left branches using parametric (a*cosh t, b*sinh t)
    h_r_pts = [(hx + ha * math.cosh(t), hy - hb * math.sinh(t)) for t in [-1.55 + 3.1 * i / 60 for i in range(61)]]
    h_l_pts = [(hx - ha * math.cosh(t), hy - hb * math.sinh(t)) for t in [-1.55 + 3.1 * i / 60 for i in range(61)]]
    h_right = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in h_r_pts)
    h_left = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in h_l_pts)

    # Panel 3: Parabola y^2 = 2px opening right, vertex at (592, 188), p/2 = 34 => F=(626, 188), directrix x=558
    vx, vy, half_p = 596.0, 188.0, 34.0
    # x = y^2 / (4 * half_p)
    p_pts = [(vx + (y * y) / (4 * half_p), vy - y) for y in [-78 + 156 * i / 70 for i in range(71)]]
    p_path = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in p_pts)
    # Point M at y = 52 => x_rel = 52^2 / 136 = 19.9
    pmx, pmy = vx + 52 * 52 / (4 * half_p), vy - 52.0

    body = f'''
  <!-- Panel 1: ELIP -->
  <rect x="24" y="54" width="228" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(138, 74, "1. ELIP  (0 < e < 1)", 172, 24, "#EFF6FF", BLUE, "#BFDBFE", 12.5)}
  {axes_2d(ex, ey, 38, 242, 108, 266, "x", "y", "")}
  <!-- Directrices -->
  <line x1="{ex - ed:.1f}" y1="118" x2="{ex - ed:.1f}" y2="256" stroke="{AMBER}" stroke-width="1.8" stroke-dasharray="5 3"/>
  <line x1="{ex + ed:.1f}" y1="118" x2="{ex + ed:.1f}" y2="256" stroke="{AMBER}" stroke-width="1.8" stroke-dasharray="5 3"/>
  <text x="{ex + ed - 4:.1f}" y="114" text-anchor="end" font-size="12" font-weight="700" fill="{AMBER}">Δ₂</text>
  <!-- Ellipse -->
  <ellipse cx="{ex:.1f}" cy="{ey:.1f}" rx="{ea:.1f}" ry="{eb:.1f}" fill="#DBEAFE" fill-opacity="0.35" stroke="{BLUE}" stroke-width="2.8"/>
  <!-- Focal radii & distance to directrix -->
  <line x1="{ex - ec:.1f}" y1="{ey:.1f}" x2="{emx:.1f}" y2="{emy:.1f}" stroke="{INDIGO}" stroke-width="1.8"/>
  <line x1="{ex + ec:.1f}" y1="{ey:.1f}" x2="{emx:.1f}" y2="{emy:.1f}" stroke="{INDIGO}" stroke-width="1.8"/>
  <line x1="{emx:.1f}" y1="{emy:.1f}" x2="{ex + ed:.1f}" y2="{emy:.1f}" stroke="{AMBER}" stroke-width="1.8" stroke-dasharray="4 2"/>
  {dot(ex - ec, ey, ROSE, 4.4)}{dot(ex + ec, ey, ROSE, 4.4)}{dot(emx, emy, INDIGO, 4.4)}
  <text x="{ex - ec:.1f}" y="{ey + 18:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{ROSE}">F₁</text>
  <text x="{ex + ec:.1f}" y="{ey + 18:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{ROSE}">F₂</text>
  <text x="{emx:.1f}" y="{emy - 8:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{INDIGO}">M</text>
  <text x="138" y="294" text-anchor="middle" font-size="12.5" font-weight="700" fill="{BLUE}">x²/a² + y²/b² = 1</text>
  <text x="138" y="314" text-anchor="middle" font-size="12" font-weight="600" fill="{SLATE_700}">MF₁ + MF₂ = 2a</text>
  <text x="138" y="332" text-anchor="middle" font-size="12" font-weight="700" fill="{ROSE}">c² = a² − b² · e = c/a &lt; 1</text>

  <!-- Panel 2: HYPEBOL -->
  <rect x="266" y="54" width="228" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(380, 74, "2. HYPEBOL  (e > 1)", 172, 24, "#ECFDF5", EMERALD, "#A7F3D0", 12.5)}
  {axes_2d(hx, hy, 280, 484, 108, 266, "x", "y", "")}
  <!-- Asymptotes y = ±(b/a)x -->
  <line x1="{hx - 66:.1f}" y1="{hy + 75:.1f}" x2="{hx + 66:.1f}" y2="{hy - 75:.1f}" stroke="{SLATE_400}" stroke-width="1.5" stroke-dasharray="5 3"/>
  <line x1="{hx - 66:.1f}" y1="{hy - 75:.1f}" x2="{hx + 66:.1f}" y2="{hy + 75:.1f}" stroke="{SLATE_400}" stroke-width="1.5" stroke-dasharray="5 3"/>
  <!-- Directrices -->
  <line x1="{hx - hd:.1f}" y1="122" x2="{hx - hd:.1f}" y2="254" stroke="{AMBER}" stroke-width="1.6" stroke-dasharray="4 3"/>
  <line x1="{hx + hd:.1f}" y1="122" x2="{hx + hd:.1f}" y2="254" stroke="{AMBER}" stroke-width="1.6" stroke-dasharray="4 3"/>
  <!-- Branches -->
  <path d="{h_right}" fill="none" stroke="{EMERALD}" stroke-width="2.8"/>
  <path d="{h_left}" fill="none" stroke="{EMERALD}" stroke-width="2.8"/>
  {dot(hx - hc, hy, ROSE, 4.4)}{dot(hx + hc, hy, ROSE, 4.4)}
  <text x="{hx - hc - 4:.1f}" y="{hy + 18:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{ROSE}">F₁</text>
  <text x="{hx + hc + 4:.1f}" y="{hy + 18:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{ROSE}">F₂</text>
  <text x="380" y="294" text-anchor="middle" font-size="12.5" font-weight="700" fill="{EMERALD}">x²/a² − y²/b² = 1</text>
  <text x="380" y="314" text-anchor="middle" font-size="12" font-weight="600" fill="{SLATE_700}">|MF₁ − MF₂| = 2a</text>
  <text x="380" y="332" text-anchor="middle" font-size="12" font-weight="700" fill="{ROSE}">c² = a² + b² · e = c/a &gt; 1</text>

  <!-- Panel 3: PARABOL -->
  <rect x="508" y="54" width="228" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(622, 74, "3. PARABOL  (e = 1)", 172, 24, "#EEF2FF", INDIGO, "#C7D2FE", 12.5)}
  {axes_2d(vx, vy, 522, 724, 104, 270, "x", "y", "")}
  <!-- Directrix x = -p/2 -->
  <line x1="{vx - half_p:.1f}" y1="112" x2="{vx - half_p:.1f}" y2="262" stroke="{AMBER}" stroke-width="2.2" stroke-dasharray="5 3"/>
  <text x="{vx - half_p - 6:.1f}" y="122" text-anchor="end" font-size="12" font-weight="700" fill="{AMBER}">Δ</text>
  <!-- Parabola curve -->
  <path d="{p_path}" fill="none" stroke="{INDIGO}" stroke-width="2.8"/>
  <!-- Equal segments MF = MH -->
  <line x1="{pmx:.1f}" y1="{pmy:.1f}" x2="{vx + half_p:.1f}" y2="{vy:.1f}" stroke="{EMERALD}" stroke-width="2"/>
  <line x1="{pmx:.1f}" y1="{pmy:.1f}" x2="{vx - half_p:.1f}" y2="{pmy:.1f}" stroke="{EMERALD}" stroke-width="2"/>
  {right_angle_mark(vx - half_p, pmy, pmx, pmy, vx - half_p, vy, 8, AMBER, 1.5)}
  {dot(vx + half_p, vy, ROSE, 4.6)}{dot(pmx, pmy, INDIGO, 4.6)}
  <text x="{vx + half_p + 10:.1f}" y="{vy + 18:.1f}" font-size="12" font-weight="700" fill="{ROSE}">F(p/2; 0)</text>
  <text x="{pmx + 8:.1f}" y="{pmy - 6:.1f}" font-size="12" font-weight="700" fill="{INDIGO}">M</text>
  <text x="622" y="294" text-anchor="middle" font-size="12.5" font-weight="700" fill="{INDIGO}">y² = 2px  (p &gt; 0)</text>
  <text x="622" y="314" text-anchor="middle" font-size="12" font-weight="600" fill="{SLATE_700}">MF = d(M, Δ) = x + p/2</text>
  <text x="622" y="332" text-anchor="middle" font-size="12" font-weight="700" fill="{ROSE}">Δ: x = −p/2  ·  e = 1</text>
'''
    return wrap_svg(
        10,
        "BA ĐƯỜNG CONIC — TIÊU ĐIỂM F, ĐƯỜNG CHUẨN Δ & TÂM SAI e",
        body,
        "Định nghĩa thống nhất: MF / d(M, Δ) = e   |   Elip (e < 1) · Parabol (e = 1) · Hypebol (e > 1)",
    )


# =============================================================================
# GRADE 11 (12 DIAGRAMS)
# =============================================================================


def diag_math_11_ch1() -> str:
    """Hàm số lượng giác: Unit circle (left) + exact sin/cos wave on [0, 2π] (right)."""
    # Unit circle center (148, 200), radius R = 82
    cx, cy, R = 148.0, 200.0, 82.0
    alpha = math.radians(50.0)
    mx, my = cx + R * math.cos(alpha), cy - R * math.sin(alpha)
    # Angle arc r=26
    ar = 26.0
    ax2, ay2 = cx + ar * math.cos(alpha), cy - ar * math.sin(alpha)

    # Wave plot: x in [0, 2*pi] mapped to px in [312, 704] => sx = 392 / (2*pi)
    ox, oy = 312.0, 200.0
    sx = 384.0 / (2.0 * math.pi)
    sy = R  # EXACT same vertical amplitude R so unit circle projects horizontally to sin wave!

    def mp(x: float, y: float) -> Tuple[float, float]:
        return (ox + x * sx, oy - y * sy)

    sin_path = curve_path(math.sin, 0.0, 2.0 * math.pi, mp, 140)
    cos_path = curve_path(math.cos, 0.0, 2.0 * math.pi, mp, 140)

    # Projection from unit circle M(pi/3) to wave point (pi/3, sin(pi/3))
    w_m = mp(alpha, math.sin(alpha))
    # Solutions to sin(x) = 0.5 at pi/6 and 5*pi/6
    s1 = mp(math.pi / 6.0, 0.5)
    s2 = mp(5.0 * math.pi / 6.0, 0.5)
    y_half = s1[1]

    ticks = []
    for k, lbl in [(0.5, "π/2"), (1.0, "π"), (1.5, "3π/2"), (2.0, "2π")]:
        px, _ = mp(k * math.pi, 0)
        ticks.append(f'<line x1="{px:.1f}" y1="{oy - 4}" x2="{px:.1f}" y2="{oy + 4}" stroke="{SLATE_500}" stroke-width="1.4"/>')
        ticks.append(f'<text x="{px:.1f}" y="{oy + 20}" text-anchor="middle" font-size="12" font-weight="700" fill="{SLATE_700}">{lbl}</text>')

    body = f'''
  <!-- Left: Unit Circle -->
  <rect x="24" y="54" width="248" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="148" y="75" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">Đường tròn lượng giác (R = 1)</text>
  {axes_2d(cx, cy, 42, 256, 98, 304, "cos", "sin", "O", -12, 16)}
  <circle cx="{cx:.1f}" cy="{cy:.1f}" r="{R:.1f}" fill="#EFF6FF" fill-opacity="0.32" stroke="{NAVY}" stroke-width="2.2"/>

  <!-- Angle alpha & projections -->
  <path d="M {cx + ar:.1f} {cy:.1f} A {ar:.1f} {ar:.1f} 0 0 0 {ax2:.1f} {ay2:.1f}" fill="#FEF3C7" fill-opacity="0.6" stroke="{AMBER}" stroke-width="2"/>
  <text x="{cx + 34:.1f}" y="{cy - 14:.1f}" font-size="12.5" font-weight="700" fill="{AMBER}">α</text>
  <line x1="{cx:.1f}" y1="{cy:.1f}" x2="{mx:.1f}" y2="{my:.1f}" stroke="{INDIGO}" stroke-width="2.4"/>
  <line x1="{cx:.1f}" y1="{cy:.1f}" x2="{mx:.1f}" y2="{cy:.1f}" stroke="{EMERALD}" stroke-width="3.2"/>
  <line x1="{mx:.1f}" y1="{cy:.1f}" x2="{mx:.1f}" y2="{my:.1f}" stroke="{BLUE}" stroke-width="3.2"/>
  {right_angle_mark(mx, cy, mx, my, cx, cy, 8, SLATE_600, 1.4)}
  {dot(mx, my, ROSE, 5.2)}
  <text x="{mx + 34:.1f}" y="{my - 10:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{ROSE}">M(cos α; sin α)</text>
  <text x="{(cx + mx) / 2:.1f}" y="{cy + 16:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{EMERALD}">cos α</text>
  <text x="{mx + 8:.1f}" y="{(cy + my) / 2 + 4:.1f}" font-size="12" font-weight="700" fill="{BLUE}">sin α</text>
  <text x="148" y="330" text-anchor="middle" font-size="12" font-weight="700" fill="{INDIGO}">sin²α + cos²α = 1  ·  180° = π rad</text>

  <!-- Right: sin(x) and cos(x) Waves -->
  <rect x="284" y="54" width="452" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="510" y="75" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">Đồ thị y = sin x (nét liền) &amp; y = cos x (nét đứt) — Chu kì T = 2π</text>
  <!-- Horizontal bounds +1, -1 -->
  <line x1="{ox}" y1="{oy - R}" x2="712" y2="{oy - R}" stroke="{SLATE_200}" stroke-width="1.3" stroke-dasharray="4 3"/>
  <line x1="{ox}" y1="{oy + R}" x2="712" y2="{oy + R}" stroke="{SLATE_200}" stroke-width="1.3" stroke-dasharray="4 3"/>
  <text x="{ox - 8}" y="{oy - R + 4}" text-anchor="end" font-size="12" font-weight="700" fill="{SLATE_600}">1</text>
  <text x="{ox - 8}" y="{oy + R + 4}" text-anchor="end" font-size="12" font-weight="700" fill="{SLATE_600}">−1</text>

  {axes_2d(ox, oy, 298, 722, 92, 306, "x", "y", "0", -12, 16)}
  {"".join(ticks)}

  <!-- Horizontal projection from unit circle M to wave -->
  <line x1="{mx:.1f}" y1="{my:.1f}" x2="{w_m[0]:.1f}" y2="{w_m[1]:.1f}" stroke="{AMBER}" stroke-width="1.6" stroke-dasharray="5 3"/>

  <!-- Line y = 1/2 showing sin x = 1/2 solutions -->
  <line x1="{ox}" y1="{y_half:.1f}" x2="{s2[0] + 42:.1f}" y2="{y_half:.1f}" stroke="{ROSE}" stroke-width="1.5" stroke-dasharray="4 3"/>
  <text x="{s2[0] + 48:.1f}" y="{y_half + 4:.1f}" font-size="12" font-weight="700" fill="{ROSE}">y = ½</text>

  <!-- Curves -->
  <path d="{cos_path}" fill="none" stroke="{EMERALD}" stroke-width="2.5" stroke-dasharray="7 4"/>
  <path d="{sin_path}" fill="none" stroke="{BLUE}" stroke-width="3.2"/>

  {dot(w_m[0], w_m[1], AMBER, 4.8)}
  {dot(s1[0], s1[1], ROSE, 4.6)}{dot(s2[0], s2[1], ROSE, 4.6)}
  <text x="{s1[0] - 4:.1f}" y="{s1[1] - 10:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{ROSE}">π/6</text>
  <text x="{s2[0] + 10:.1f}" y="{s2[1] - 10:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{ROSE}">5π/6</text>

  <!-- Legend pills -->
  {pill(420, 326, "— y = sin x (hàm lẻ)", 168, 22, "#EFF6FF", BLUE, "#BFDBFE", 12)}
  {pill(604, 326, "- - y = cos x (hàm chẵn)", 180, 22, "#ECFDF5", EMERALD, "#A7F3D0", 12)}
'''
    return wrap_svg(
        11,
        "HÀM SỐ LƯỢNG GIÁC & PHƯƠNG TRÌNH LƯỢNG GIÁC CƠ BẢN",
        body,
        "sin x = sin α ⇔ x = α + k2π hoặc x = π − α + k2π  |  cos x = cos α ⇔ x = ±α + k2π  |  tan/cot: chu kì π",
    )


def diag_math_11_ch2() -> str:
    """Dãy số: AP linear steps (+d) vs GP exponential curve (×q)."""
    # Left: AP u_n = 2 + 2(n-1) for n=1..6 => 2, 4, 6, 8, 10, 12
    ox1, oy1 = 68.0, 294.0
    sx1, sy1 = 44.0, 14.5

    def mp1(n: float, u: float) -> Tuple[float, float]:
        return (ox1 + n * sx1, oy1 - u * sy1)

    ap_svg = []
    # Trendline
    p_start, p_end = mp1(1, 2), mp1(6, 12)
    ap_svg.append(f'<line x1="{p_start[0]:.1f}" y1="{p_start[1]:.1f}" x2="{p_end[0]:.1f}" y2="{p_end[1]:.1f}" stroke="{BLUE}" stroke-width="2.2" stroke-dasharray="6 4"/>')
    for n in range(1, 7):
        u = 2 * n
        px, py = mp1(n, u)
        ap_svg.append(f'<line x1="{px:.1f}" y1="{oy1:.1f}" x2="{px:.1f}" y2="{py:.1f}" stroke="#BFDBFE" stroke-width="6" stroke-linecap="round"/>')
        if n < 6:
            nx, ny = mp1(n + 1, 2 * (n + 1))
            # Step staircase +1 right, +d up
            ap_svg.append(f'<polyline points="{px:.1f},{py:.1f} {nx:.1f},{py:.1f} {nx:.1f},{ny:.1f}" fill="none" stroke="{EMERALD}" stroke-width="2"/>')
            if n in (2, 4):
                ap_svg.append(f'<text x="{nx + 5:.1f}" y="{(py + ny) / 2 + 4:.1f}" font-size="12" font-weight="700" fill="{EMERALD}">+d</text>')
        ap_svg.append(dot(px, py, BLUE, 5.2))
        ap_svg.append(f'<text x="{px:.1f}" y="{py - 10:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{NAVY}">{u}</text>')
        ap_svg.append(f'<text x="{px:.1f}" y="{oy1 + 17:.1f}" text-anchor="middle" font-size="12" font-weight="600" fill="{SLATE_600}">{n}</text>')

    # Right: GP v_n = 1 * 2^(n-1) for n=1..5 => 1, 2, 4, 8, 16
    ox2, oy2 = 434.0, 294.0
    sx2, sy2 = 52.0, 11.2

    def mp2(n: float, v: float) -> Tuple[float, float]:
        return (ox2 + n * sx2, oy2 - v * sy2)

    gp_curve = curve_path(lambda n: 2.0 ** (n - 1.0), 1.0, 5.15, mp2, 80)
    gp_svg = [f'<path d="{gp_curve}" fill="none" stroke="{ROSE}" stroke-width="2.4" stroke-dasharray="6 4"/>']
    for n in range(1, 6):
        v = 2 ** (n - 1)
        px, py = mp2(n, v)
        gp_svg.append(f'<line x1="{px:.1f}" y1="{oy2:.1f}" x2="{px:.1f}" y2="{py:.1f}" stroke="#FECDD3" stroke-width="6" stroke-linecap="round"/>')
        if n < 5:
            nx, ny = mp2(n + 1, 2 ** n)
            mx_c, my_c = (px + nx) / 2 - 8, (py + ny) / 2 - 14
            gp_svg.append(f'<path d="M {px + 4:.1f} {py - 4:.1f} Q {mx_c:.1f} {my_c:.1f} {nx - 6:.1f} {ny + 3:.1f}" fill="none" stroke="{AMBER}" stroke-width="1.8" marker-end="url(#arr-amber)"/>')
            if n in (2, 4):
                gp_svg.append(f'<text x="{mx_c - 6:.1f}" y="{my_c - 2:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{AMBER}">×q</text>')
        gp_svg.append(dot(px, py, ROSE, 5.2))
        gp_svg.append(f'<text x="{px:.1f}" y="{py - 10:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{ROSE}">{v}</text>')
        gp_svg.append(f'<text x="{px:.1f}" y="{oy2 + 17:.1f}" text-anchor="middle" font-size="12" font-weight="600" fill="{SLATE_600}">{n}</text>')

    body = f'''
  <!-- Left Card: Arithmetic Progression (CSC) -->
  <rect x="24" y="54" width="348" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(198, 74, "CẤP SỐ CỘNG (CSC): uₙ₊₁ = uₙ + d", 286, 24, "#EFF6FF", BLUE, "#BFDBFE", 12.5)}
  {axes_2d(ox1, oy1, 46, 354, 96, 314, "n", "uₙ", "0", -12, 16)}
  {"".join(ap_svg)}
  <text x="198" y="334" text-anchor="middle" font-size="12.5" font-weight="700" fill="{BLUE}">Tăng đều tuyến tính: uₙ = u₁ + (n−1)d  (u₁=2, d=2)</text>

  <!-- Right Card: Geometric Progression (CSN) -->
  <rect x="388" y="54" width="348" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(562, 74, "CẤP SỐ NHÂN (CSN): uₙ₊₁ = uₙ · q", 286, 24, "#FFF1F2", ROSE, "#FECDD3", 12.5)}
  {axes_2d(ox2, oy2, 412, 720, 96, 314, "n", "uₙ", "0", -12, 16)}
  {"".join(gp_svg)}
  <text x="562" y="334" text-anchor="middle" font-size="12.5" font-weight="700" fill="{ROSE}">Tăng theo hàm mũ: uₙ = u₁ · qⁿ⁻¹  (u₁=1, q=2)</text>
'''
    return wrap_svg(
        11,
        "DÃY SỐ — SO SÁNH CẤP SỐ CỘNG (TUYẾN TÍNH) & CẤP SỐ NHÂN (HÀM MŨ)",
        body,
        "Tổng n số hạng đầu:  CSC: Sₙ = n(u₁ + uₙ)/2   |   CSN (q ≠ 1): Sₙ = u₁(1 − qⁿ)/(1 − q)",
    )


def diag_math_11_ch3() -> str:
    """Giới hạn & Liên tục: Left = Removable hole (0/0), Right = Infinite limit & Asymptotes."""
    # Left plot: f(x) = (x^2 - 4)/(x - 2) = x + 2 for x != 2. Origin at (126, 286), sx=48, sy=32
    ox1, oy1, sx1, sy1 = 126.0, 286.0, 48.0, 32.0

    def mp1(x: float, y: float) -> Tuple[float, float]:
        return (ox1 + x * sx1, oy1 - y * sy1)

    p1a, p1b = mp1(-1.4, 0.6), mp1(3.8, 5.8)
    hole = mp1(2.0, 4.0)

    # Right plot: y = (2x + 1)/(x - 1) = 2 + 3/(x - 1). VA x=1, HA y=2
    # Center plot at x=1 -> px=548, y=0 -> py=236; sx=44, sy=24
    ox2, oy2, sx2, sy2 = 504.0, 236.0, 42.0, 22.0

    def mp2(x: float, y: float) -> Tuple[float, float]:
        return (ox2 + x * sx2, oy2 - y * sy2)

    fn2 = lambda x: (2 * x + 1) / (x - 1)
    branch_l = curve_path(fn2, -2.3, 0.42, mp2, 80, (-3.6, 5.8))
    branch_r = curve_path(fn2, 1.56, 4.8, mp2, 80, (-3.6, 5.8))
    va_x = mp2(1.0, 0)[0]
    ha_y = mp2(0, 2.0)[1]

    body = f'''
  <!-- Left Card: Limit & Continuity Hole (0/0) -->
  <rect x="24" y="54" width="348" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(198, 74, "Dạng 0/0 & Điểm gián đoạn bỏ được", 274, 24, "#EFF6FF", BLUE, "#BFDBFE", 12.5)}
  {axes_2d(ox1, oy1, 46, 352, 96, 324)}

  <!-- Dashed guides for (2; 4) -->
  <line x1="{hole[0]:.1f}" y1="{hole[1]:.1f}" x2="{hole[0]:.1f}" y2="{oy1:.1f}" stroke="{SLATE_400}" stroke-width="1.5" stroke-dasharray="4 3"/>
  <line x1="{ox1:.1f}" y1="{hole[1]:.1f}" x2="{hole[0]:.1f}" y2="{hole[1]:.1f}" stroke="{SLATE_400}" stroke-width="1.5" stroke-dasharray="4 3"/>
  <!-- Line y = x + 2 -->
  <line x1="{p1a[0]:.1f}" y1="{p1a[1]:.1f}" x2="{p1b[0]:.1f}" y2="{p1b[1]:.1f}" stroke="{BLUE}" stroke-width="3"/>
  <!-- Open hole at (2; 4) -->
  {open_dot(hole[0], hole[1], ROSE, 6.2, 2.8)}
  <!-- Approach arrows on Ox -->
  {arrow(hole[0] - 46, oy1 + 12, hole[0] - 10, oy1 + 12, EMERALD, "arr-emerald", 2.0)}
  {arrow(hole[0] + 46, oy1 + 12, hole[0] + 10, oy1 + 12, EMERALD, "arr-emerald", 2.0)}

  <text x="{hole[0]:.1f}" y="{oy1 + 29:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{ROSE}">x → 2⁻    2    2⁺ ← x</text>
  <text x="{ox1 - 10:.1f}" y="{hole[1] + 4:.1f}" text-anchor="end" font-size="12.5" font-weight="700" fill="{ROSE}">4</text>
  <text x="{hole[0] + 14:.1f}" y="{hole[1] + 8:.1f}" font-size="12" font-weight="700" fill="{ROSE}">Lỗ hổng (2; 4)</text>
  <text x="58" y="132" font-size="12.5" font-weight="700" fill="{BLUE}">f(x) = (x² − 4)/(x − 2)</text>
  <text x="198" y="335" text-anchor="middle" font-size="12" font-weight="700" fill="{EMERALD}">lim(x→2) f(x) = 4  |  Liên tục ⇔ lấp lỗ f(2) = 4</text>

  <!-- Right Card: Infinite Limit & Asymptotes -->
  <rect x="388" y="54" width="348" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(562, 74, "Giới hạn vô cực & Tiệm cận y = (2x+1)/(x−1)", 306, 24, "#EEF2FF", INDIGO, "#C7D2FE", 12)}
  {axes_2d(ox2, oy2, 404, 720, 96, 324)}

  <!-- Asymptotes -->
  <line x1="{va_x:.1f}" y1="100" x2="{va_x:.1f}" y2="318" stroke="{ROSE}" stroke-width="2" stroke-dasharray="6 4"/>
  <line x1="406" y1="{ha_y:.1f}" x2="714" y2="{ha_y:.1f}" stroke="{EMERALD}" stroke-width="2" stroke-dasharray="6 4"/>

  <!-- Branches -->
  <path d="{branch_l}" fill="none" stroke="{INDIGO}" stroke-width="3"/>
  <path d="{branch_r}" fill="none" stroke="{INDIGO}" stroke-width="3"/>

  <text x="{va_x + 8:.1f}" y="114" font-size="12" font-weight="700" fill="{ROSE}">x = 1 (x→1⁺: +∞)</text>
  <text x="{va_x - 8:.1f}" y="308" text-anchor="end" font-size="12" font-weight="700" fill="{ROSE}">x→1⁻: −∞</text>
  <text x="650" y="{ha_y - 8:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{EMERALD}">TCN: y = 2</text>
  <text x="562" y="335" text-anchor="middle" font-size="12" font-weight="700" fill="{INDIGO}">Gián đoạn tại x = 1  ·  lim(x→±∞) f(x) = 2</text>
'''
    return wrap_svg(
        11,
        "GIỚI HẠN HÀM SỐ & TÍNH LIÊN TỤC (LỖ HỔNG GIÁN ĐOẠN — TIỆM CẬN)",
        body,
        "Liên tục tại x₀ ⇔ lim(x→x₀⁻) f(x) = lim(x→x₀⁺) f(x) = f(x₀)  |  CSN lùi vô hạn (|q|<1): S = u₁/(1−q)",
    )


def diag_math_11_ch4() -> str:
    """Hàm số mũ y = a^x và Hàm số lôgarit y = log_a(x) đối xứng qua y = x."""
    # Exact 1:1 square coordinate system! Origin at (204, 224), scale s = 40 px/unit
    # x in [-3.4, 5.8], y in [-2.6, 3.8]
    ox, oy, s = 204.0, 224.0, 40.0

    def mp(x: float, y: float) -> Tuple[float, float]:
        return (ox + x * s, oy - y * s)

    exp_inc = curve_path(lambda x: 2.0 ** x, -3.2, 2.0, mp, 100, (-2.6, 3.85))
    log_inc = curve_path(lambda x: math.log2(x), 0.16, 5.6, mp, 100, (-2.6, 3.85))
    exp_dec = curve_path(lambda x: 0.5 ** x, -1.95, 4.2, mp, 90, (-2.6, 3.85))
    log_dec = curve_path(lambda x: -math.log2(x), 0.16, 5.2, mp, 90, (-2.6, 3.85))

    m1, m2 = mp(-2.4, -2.4), mp(3.7, 3.7)
    p01, p10 = mp(0, 1), mp(1, 0)
    p12, p21 = mp(1, 2), mp(2, 1)

    body = f'''
  <!-- Main 1:1 Symmetric Coordinate Canvas -->
  <rect x="24" y="54" width="444" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {axes_2d(ox, oy, 46, 452, 66, 336)}

  <!-- Mirror line y = x -->
  <line x1="{m1[0]:.1f}" y1="{m1[1]:.1f}" x2="{m2[0]:.1f}" y2="{m2[1]:.1f}" stroke="{AMBER}" stroke-width="2" stroke-dasharray="7 4"/>
  <text x="{m2[0] + 6:.1f}" y="{m2[1] + 6:.1f}" font-size="12.5" font-weight="700" fill="{AMBER}">y = x</text>

  <!-- Decreasing pair 0 < a < 1 (faint dashed) -->
  <path d="{exp_dec}" fill="none" stroke="{ROSE}" stroke-width="2" stroke-dasharray="5 4" opacity="0.72"/>
  <path d="{log_dec}" fill="none" stroke="{INDIGO}" stroke-width="2" stroke-dasharray="5 4" opacity="0.72"/>

  <!-- Increasing pair a > 1 (bold solid) -->
  <path d="{exp_inc}" fill="none" stroke="{BLUE}" stroke-width="3.2"/>
  <path d="{log_inc}" fill="none" stroke="{EMERALD}" stroke-width="3.2"/>

  <!-- Perpendicular symmetry connectors -->
  <line x1="{p01[0]:.1f}" y1="{p01[1]:.1f}" x2="{p10[0]:.1f}" y2="{p10[1]:.1f}" stroke="{SLATE_400}" stroke-width="1.5" stroke-dasharray="3 3"/>
  <line x1="{p12[0]:.1f}" y1="{p12[1]:.1f}" x2="{p21[0]:.1f}" y2="{p21[1]:.1f}" stroke="{SLATE_400}" stroke-width="1.5" stroke-dasharray="3 3"/>

  {dot(p01[0], p01[1], BLUE, 5.0)}{dot(p10[0], p10[1], EMERALD, 5.0)}
  {dot(p12[0], p12[1], BLUE, 5.0)}{dot(p21[0], p21[1], EMERALD, 5.0)}

  <!-- Curve & Point labels -->
  <text x="{mp(1.4, 3.2)[0]:.1f}" y="{mp(1.4, 3.2)[1]:.1f}" text-anchor="end" font-size="13" font-weight="700" fill="{BLUE}">y = 2ˣ</text>
  <text x="{mp(4.5, 2.45)[0]:.1f}" y="{mp(4.5, 2.45)[1]:.1f}" text-anchor="middle" font-size="13" font-weight="700" fill="{EMERALD}">y = log₂ x</text>
  <text x="{mp(-1.8, 3.2)[0]:.1f}" y="{mp(-1.8, 3.2)[1]:.1f}" font-size="12" font-weight="700" fill="{ROSE}">y = (½)ˣ</text>
  <text x="{mp(4.2, -1.5)[0]:.1f}" y="{mp(4.2, -1.5)[1]:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{INDIGO}">y = log_(½) x</text>

  <text x="{p01[0] - 8:.1f}" y="{p01[1] - 4:.1f}" text-anchor="end" font-size="12" font-weight="700" fill="{BLUE}">(0; 1)</text>
  <text x="{p10[0] + 2:.1f}" y="{p10[1] + 18:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{EMERALD}">(1; 0)</text>
  <text x="{p12[0] - 8:.1f}" y="{p12[1] - 6:.1f}" text-anchor="end" font-size="12" font-weight="700" fill="{BLUE}">(1; 2)</text>
  <text x="{p21[0] + 10:.1f}" y="{p21[1] + 14:.1f}" font-size="12" font-weight="700" fill="{EMERALD}">(2; 1)</text>

  <!-- Right Panel: Key Properties -->
  <rect x="484" y="54" width="252" height="136" rx="10" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.5"/>
  <text x="610" y="76" text-anchor="middle" font-size="13" font-weight="700" fill="{BLUE}">Hàm mũ y = aˣ  &amp;  y = logₐ x</text>
  <text x="498" y="100" font-size="12" font-weight="700" fill="{NAVY}">• Đồ thị đối xứng qua y = x</text>
  <text x="498" y="122" font-size="12" font-weight="600" fill="{SLATE_700}">• aˣ &gt; 0 ∀x ∈ ℝ  (nhận Ox làm TCN)</text>
  <text x="498" y="144" font-size="12" font-weight="600" fill="{SLATE_700}">• logₐ x: TXĐ (0; +∞) (Oy là TCĐ)</text>
  <text x="498" y="166" font-size="12" font-weight="700" fill="{EMERALD}">• Luôn qua (0; 1) và (1; 0)</text>

  <rect x="484" y="200" width="252" height="144" rx="10" fill="#FFF1F2" stroke="#FECDD3" stroke-width="1.5"/>
  <text x="610" y="222" text-anchor="middle" font-size="13" font-weight="700" fill="{ROSE}">Quy tắc chiều Bất phương trình</text>
  <rect x="498" y="234" width="224" height="44" rx="7" fill="#ECFDF5" stroke="#A7F3D0"/>
  <text x="610" y="253" text-anchor="middle" font-size="12.5" font-weight="700" fill="{EMERALD}">Cơ số a &gt; 1: ĐỒNG BIẾN</text>
  <text x="610" y="271" text-anchor="middle" font-size="12" font-weight="600" fill="{SLATE_700}">Giữ nguyên chiều BPT</text>
  <rect x="498" y="286" width="224" height="46" rx="7" fill="#FFE4E6" stroke="#FDA4AF"/>
  <text x="610" y="306" text-anchor="middle" font-size="12.5" font-weight="700" fill="{ROSE}">Cơ số 0 &lt; a &lt; 1: NGHỊCH BIẾN</text>
  <text x="610" y="324" text-anchor="middle" font-size="12" font-weight="700" fill="{ROSE}">ĐỔI CHIỀU BPT khi khử cơ số!</text>
'''
    return wrap_svg(
        11,
        "HÀM SỐ MŨ y = aˣ & HÀM SỐ LÔGARIT y = logₐ x (ĐỐI XỨNG QUA y = x)",
        body,
        "logₐ(MN) = logₐM + logₐN  |  logₐ(M^α) = α·logₐM  |  Đổi cơ số: logₐb = log_c(b) / log_c(a)",
    )


def diag_math_11_ch5() -> str:
    """Đạo hàm: Secant M0M -> Tangent slope at M0(x0; y0) + Geometric & Physical meaning."""
    # Curve f(x) = 0.24*x^2 + 0.5 on x in [0, 4.6], origin (74, 304), sx=82, sy=40
    ox, oy, sx, sy = 74.0, 304.0, 82.0, 40.0

    def mp(x: float, y: float) -> Tuple[float, float]:
        return (ox + x * sx, oy - y * sy)

    fn = lambda x: 0.24 * x * x + 0.55
    c_path = curve_path(fn, 0.15, 4.45, mp, 100)

    x0, x1 = 1.6, 3.6
    y0, y1 = fn(x0), fn(x1)
    M0, M1 = mp(x0, y0), mp(x1, y1)
    corner = mp(x1, y0)

    # Tangent at x0=1.6: f'(x0) = 0.48 * 1.6 = 0.768
    slope = 0.48 * x0
    t_fn = lambda x: y0 + slope * (x - x0)
    t_p1, t_p2 = mp(0.2, t_fn(0.2)), mp(4.2, t_fn(4.2))
    # Secant line extended slightly
    sec_slope = (y1 - y0) / (x1 - x0)
    s_fn = lambda x: y0 + sec_slope * (x - x0)
    s_p1, s_p2 = mp(0.9, s_fn(0.9)), mp(4.2, s_fn(4.2))

    # Angle arc between horizontal at M0 and tangent
    ang_t = math.atan2(t_p2[1] - M0[1], t_p2[0] - M0[0])  # negative (up-right)
    ar = 42.0
    a1x, a1y = M0[0] + ar, M0[1]
    a2x, a2y = M0[0] + ar * math.cos(ang_t), M0[1] + ar * math.sin(ang_t)

    body = f'''
  <!-- Left Plot: Secant -> Tangent Limit -->
  <rect x="24" y="54" width="448" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="248" y="75" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">Cát tuyến M₀M tiến tới Tiếp tuyến d khi Δx → 0</text>
  {axes_2d(ox, oy, 46, 456, 92, 330)}

  <!-- Drop lines for x0, x0+dx -->
  <line x1="{M0[0]:.1f}" y1="{M0[1]:.1f}" x2="{M0[0]:.1f}" y2="{oy:.1f}" stroke="{SLATE_300}" stroke-width="1.4" stroke-dasharray="4 3"/>
  <line x1="{M1[0]:.1f}" y1="{M1[1]:.1f}" x2="{M1[0]:.1f}" y2="{oy:.1f}" stroke="{SLATE_300}" stroke-width="1.4" stroke-dasharray="4 3"/>
  <line x1="{ox:.1f}" y1="{M0[1]:.1f}" x2="{M0[0]:.1f}" y2="{M0[1]:.1f}" stroke="{SLATE_300}" stroke-width="1.4" stroke-dasharray="4 3"/>

  <!-- Delta x, Delta y right triangle -->
  <line x1="{M0[0]:.1f}" y1="{M0[1]:.1f}" x2="{corner[0]:.1f}" y2="{corner[1]:.1f}" stroke="{AMBER}" stroke-width="1.8" stroke-dasharray="5 3"/>
  <line x1="{corner[0]:.1f}" y1="{corner[1]:.1f}" x2="{M1[0]:.1f}" y2="{M1[1]:.1f}" stroke="{AMBER}" stroke-width="1.8" stroke-dasharray="5 3"/>
  {right_angle_mark(corner[0], corner[1], M0[0], M0[1], M1[0], M1[1], 9, AMBER, 1.4)}

  <!-- Curve y = f(x) -->
  <path d="{c_path}" fill="none" stroke="{BLUE}" stroke-width="3.2"/>
  <!-- Secant M0M -->
  <line x1="{s_p1[0]:.1f}" y1="{s_p1[1]:.1f}" x2="{s_p2[0]:.1f}" y2="{s_p2[1]:.1f}" stroke="{AMBER}" stroke-width="2.2" stroke-dasharray="6 4"/>
  <!-- Tangent d at M0 -->
  <line x1="{t_p1[0]:.1f}" y1="{t_p1[1]:.1f}" x2="{t_p2[0]:.1f}" y2="{t_p2[1]:.1f}" stroke="{EMERALD}" stroke-width="3"/>

  <!-- Angle alpha arc -->
  <path d="M {a1x:.1f} {a1y:.1f} A {ar:.1f} {ar:.1f} 0 0 0 {a2x:.1f} {a2y:.1f}" fill="#ECFDF5" fill-opacity="0.7" stroke="{EMERALD}" stroke-width="2"/>
  <text x="{M0[0] + 50:.1f}" y="{M0[1] - 6:.1f}" font-size="12.5" font-weight="700" fill="{EMERALD}">α</text>

  <!-- Curved motion arrow M -> M0 -->
  <path d="M {M1[0] - 26:.1f} {M1[1] - 12:.1f} Q 270 120 {M0[0] + 14:.1f} {M0[1] - 28:.1f}" fill="none" stroke="{ROSE}" stroke-width="2.2" marker-end="url(#arr-rose)"/>
  <text x="274" y="128" text-anchor="middle" font-size="12" font-weight="700" fill="{ROSE}">M → M₀ (Δx → 0)</text>

  {dot(M0[0], M0[1], ROSE, 5.5)}{dot(M1[0], M1[1], AMBER, 5.2)}
  <text x="{M0[0] - 10:.1f}" y="{M0[1] - 12:.1f}" text-anchor="end" font-size="12.5" font-weight="700" fill="{ROSE}">M₀(x₀; y₀)</text>
  <text x="{M1[0] + 8:.1f}" y="{M1[1] - 8:.1f}" font-size="12.5" font-weight="700" fill="{AMBER}">M</text>
  <text x="{(M0[0] + corner[0]) / 2:.1f}" y="{corner[1] + 17:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{AMBER}">Δx</text>
  <text x="{corner[0] + 8:.1f}" y="{(corner[1] + M1[1]) / 2 + 4:.1f}" font-size="12" font-weight="700" fill="{AMBER}">Δy</text>
  <text x="{M0[0]:.1f}" y="{oy + 17:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{SLATE_700}">x₀</text>
  <text x="{M1[0]:.1f}" y="{oy + 17:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{SLATE_700}">x₀ + Δx</text>
  <text x="{ox - 8:.1f}" y="{M0[1] + 4:.1f}" text-anchor="end" font-size="12" font-weight="700" fill="{SLATE_700}">y₀</text>
  <text x="412" y="186" text-anchor="middle" font-size="12" font-weight="700" fill="{EMERALD}">Tiếp tuyến d</text>

  <!-- Right Panel: Geometry & Physics Meanings -->
  <rect x="486" y="54" width="250" height="142" rx="10" fill="#ECFDF5" stroke="#A7F3D0" stroke-width="1.5"/>
  <text x="611" y="76" text-anchor="middle" font-size="13" font-weight="700" fill="{EMERALD}">1. Ý NGHĨA HÌNH HỌC</text>
  <text x="611" y="102" text-anchor="middle" font-size="12.5" font-weight="700" fill="{NAVY}">Hệ số góc tiếp tuyến:</text>
  <text x="611" y="124" text-anchor="middle" font-size="13" font-weight="700" fill="{EMERALD}">k = f'(x₀) = lim(Δy/Δx) = tan α</text>
  <text x="611" y="150" text-anchor="middle" font-size="12" font-weight="700" fill="{SLATE_700}">Phương trình tiếp tuyến tại M₀:</text>
  <text x="611" y="174" text-anchor="middle" font-size="12.5" font-weight="700" fill="{ROSE}">y = f'(x₀)(x − x₀) + y₀</text>

  <rect x="486" y="206" width="250" height="138" rx="10" fill="#EEF2FF" stroke="#C7D2FE" stroke-width="1.5"/>
  <text x="611" y="228" text-anchor="middle" font-size="13" font-weight="700" fill="{INDIGO}">2. Ý NGHĨA VẬT LÍ &amp; HÀM HỢP</text>
  <text x="611" y="254" text-anchor="middle" font-size="12.5" font-weight="700" fill="{BLUE}">Vận tốc tức thời: v(t) = s'(t)</text>
  <text x="611" y="278" text-anchor="middle" font-size="12.5" font-weight="700" fill="{ROSE}">Gia tốc tức thời: a(t) = s''(t)</text>
  <text x="611" y="308" text-anchor="middle" font-size="12" font-weight="700" fill="{NAVY}">Đạo hàm hàm hợp:</text>
  <text x="611" y="328" text-anchor="middle" font-size="12.5" font-weight="700" fill="{AMBER}">[f(u(x))]' = f'(u) · u'(x)</text>
'''
    return wrap_svg(
        11,
        "ĐẠO HÀM — Ý NGHĨA HÌNH HỌC (TIẾP TUYẾN) & Ý NGHĨA VẬT LÍ",
        body,
        "(u·v)' = u'v + uv'  |  (u/v)' = (u'v − uv')/v²  |  (eᵘ)' = u'eᵘ  |  (ln u)' = u'/u  |  (sin u)' = u'cos u",
    )


def diag_math_11_ch6() -> str:
    """Quan hệ song song trong không gian: 3D pyramid S.ABCD with parallel cross-section (MNPQ) || (ABCD)."""
    # Exact verified visibility geometry:
    # A(136, 232) back-left (strictly inside silhouette S-B-C-D), D(316, 232) back-right,
    # B(72, 304) front-left, C(252, 304) front-right, S(196, 86) top!
    S = (196.0, 96.0)
    A = (136.0, 232.0)
    D = (316.0, 232.0)
    B = (72.0, 304.0)
    C = (252.0, 304.0)

    def mid(P: Tuple[float, float], Q: Tuple[float, float], t: float = 0.5) -> Tuple[float, float]:
        return (P[0] + (Q[0] - P[0]) * t, P[1] + (Q[1] - P[1]) * t)

    # Parallel plane at k = 0.52 from S
    M, N, P, Q = mid(S, A, 0.52), mid(S, B, 0.52), mid(S, C, 0.52), mid(S, D, 0.52)

    body = f'''
  <!-- Left 3D Space Geometry Canvas -->
  <rect x="24" y="54" width="386" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="217" y="75" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">Hình chóp S.ABCD &amp; Thiết diện song song (MNPQ)</text>

  <!-- Base ABCD translucent tint -->
  <polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]},{C[1]} {D[0]},{D[1]}" fill="#EFF6FF" fill-opacity="0.5"/>
  <!-- Hidden back edges of pyramid (incident to A) -->
  <line x1="{S[0]}" y1="{S[1]}" x2="{A[0]}" y2="{A[1]}" stroke="{SLATE_400}" stroke-width="1.9" stroke-dasharray="6 4"/>
  <line x1="{A[0]}" y1="{A[1]}" x2="{B[0]}" y2="{B[1]}" stroke="{SLATE_400}" stroke-width="1.9" stroke-dasharray="6 4"/>
  <line x1="{A[0]}" y1="{A[1]}" x2="{D[0]}" y2="{D[1]}" stroke="{SLATE_400}" stroke-width="1.9" stroke-dasharray="6 4"/>

  <!-- Parallel cross-section MNPQ -->
  <polygon points="{M[0]:.1f},{M[1]:.1f} {N[0]:.1f},{N[1]:.1f} {P[0]:.1f},{P[1]:.1f} {Q[0]:.1f},{Q[1]:.1f}" fill="#A7F3D0" fill-opacity="0.58"/>
  <!-- Cross-section back edges MN, MQ (dashed) -->
  <line x1="{M[0]:.1f}" y1="{M[1]:.1f}" x2="{N[0]:.1f}" y2="{N[1]:.1f}" stroke="{EMERALD}" stroke-width="2.2" stroke-dasharray="5 3"/>
  <line x1="{M[0]:.1f}" y1="{M[1]:.1f}" x2="{Q[0]:.1f}" y2="{Q[1]:.1f}" stroke="{EMERALD}" stroke-width="2.2" stroke-dasharray="5 3"/>

  <!-- Visible pyramid edges -->
  <line x1="{S[0]}" y1="{S[1]}" x2="{B[0]}" y2="{B[1]}" stroke="{NAVY}" stroke-width="2.4"/>
  <line x1="{S[0]}" y1="{S[1]}" x2="{C[0]}" y2="{C[1]}" stroke="{NAVY}" stroke-width="2.4"/>
  <line x1="{S[0]}" y1="{S[1]}" x2="{D[0]}" y2="{D[1]}" stroke="{NAVY}" stroke-width="2.4"/>
  <line x1="{B[0]}" y1="{B[1]}" x2="{C[0]}" y2="{C[1]}" stroke="{BLUE}" stroke-width="2.8"/>
  <line x1="{C[0]}" y1="{C[1]}" x2="{D[0]}" y2="{D[1]}" stroke="{INDIGO}" stroke-width="2.6"/>

  <!-- Cross-section front edges NP, PQ (bold solid) -->
  <line x1="{N[0]:.1f}" y1="{N[1]:.1f}" x2="{P[0]:.1f}" y2="{P[1]:.1f}" stroke="{EMERALD}" stroke-width="3.0"/>
  <line x1="{P[0]:.1f}" y1="{P[1]:.1f}" x2="{Q[0]:.1f}" y2="{Q[1]:.1f}" stroke="{EMERALD}" stroke-width="3.0"/>

  <!-- Vertices -->
  {dot(S[0], S[1], NAVY, 4.8)}{dot(A[0], A[1], SLATE_500, 4.0)}{dot(B[0], B[1], NAVY, 4.4)}{dot(C[0], C[1], NAVY, 4.4)}{dot(D[0], D[1], NAVY, 4.4)}
  {dot(M[0], M[1], EMERALD, 4.8)}{dot(N[0], N[1], EMERALD, 4.8)}{dot(P[0], P[1], EMERALD, 4.8)}{dot(Q[0], Q[1], EMERALD, 4.8)}

  <!-- Labels -->
  <text x="{S[0] + 14}" y="{S[1] + 5}" font-size="14" font-weight="700" fill="{NAVY}">S</text>
  <text x="{A[0] - 14}" y="{A[1] + 4}" font-size="13" font-weight="700" fill="{SLATE_600}">A</text>
  <text x="{B[0] - 15}" y="{B[1] + 6}" font-size="13.5" font-weight="700" fill="{NAVY}">B</text>
  <text x="{C[0] + 10}" y="{C[1] + 14}" font-size="13.5" font-weight="700" fill="{NAVY}">C</text>
  <text x="{D[0] + 12}" y="{D[1] + 5}" font-size="13.5" font-weight="700" fill="{NAVY}">D</text>
  <text x="{M[0] + 8:.1f}" y="{M[1] - 7:.1f}" font-size="12.5" font-weight="700" fill="{EMERALD}">M</text>
  <text x="{N[0] - 16:.1f}" y="{N[1] + 4:.1f}" font-size="12.5" font-weight="700" fill="{EMERALD}">N</text>
  <text x="{P[0] + 10:.1f}" y="{P[1] + 14:.1f}" font-size="12.5" font-weight="700" fill="{EMERALD}">P</text>
  <text x="{Q[0] + 10:.1f}" y="{Q[1] - 4:.1f}" font-size="12.5" font-weight="700" fill="{EMERALD}">Q</text>

  {pill(296, 114, "(MNPQ) ∥ (ABCD)", 128, 23, "#ECFDF5", EMERALD, "#A7F3D0", 12)}
  <text x="217" y="334" text-anchor="middle" font-size="12" font-weight="700" fill="{EMERALD}">NP ∥ BC  và  PQ ∥ CD  ⇒  Thiết diện MNPQ đồng dạng ABCD</text>

  <!-- Right Panel: Parallelism Theorems -->
  <rect x="424" y="54" width="312" height="86" rx="10" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.5"/>
  <text x="580" y="76" text-anchor="middle" font-size="13" font-weight="700" fill="{BLUE}">1. ĐƯỜNG THẲNG SONG SONG MẶT PHẲNG</text>
  <text x="580" y="100" text-anchor="middle" font-size="12.5" font-weight="700" fill="{NAVY}">d ⊄ (P),  d ∥ d' ⊂ (P)  ⇒  d ∥ (P)</text>
  <text x="580" y="123" text-anchor="middle" font-size="12" font-weight="600" fill="{SLATE_700}">(VD: NP ∥ BC ⇒ NP ∥ (ABCD))</text>

  <rect x="424" y="150" width="312" height="90" rx="10" fill="#ECFDF5" stroke="#A7F3D0" stroke-width="1.5"/>
  <text x="580" y="172" text-anchor="middle" font-size="13" font-weight="700" fill="{EMERALD}">2. HAI MẶT PHẲNG SONG SONG</text>
  <text x="580" y="196" text-anchor="middle" font-size="12.5" font-weight="700" fill="{NAVY}">a, b CẮT NHAU ⊂ (α) cùng ∥ (β)</text>
  <text x="580" y="218" text-anchor="middle" font-size="12.5" font-weight="700" fill="{EMERALD}">⇒  (α) ∥ (β)  ⇒  Giao tuyến (R) song song</text>

  <rect x="424" y="250" width="312" height="94" rx="10" fill="#FEF3C7" stroke="#FDE68A" stroke-width="1.5"/>
  <text x="580" y="272" text-anchor="middle" font-size="13" font-weight="700" fill="#B45309">3. TỈ SỐ THIẾT DIỆN &amp; CHIẾU SONG SONG</text>
  <text x="580" y="296" text-anchor="middle" font-size="12.5" font-weight="700" fill="{NAVY}">SM/SA = k  ⇒  S_(MNPQ) / S_(ABCD) = k²</text>
  <text x="580" y="320" text-anchor="middle" font-size="12" font-weight="600" fill="{SLATE_700}">Phép chiếu ∥ bảo toàn tỉ số đoạn cùng phương</text>
'''
    return wrap_svg(
        11,
        "QUAN HỆ SONG SONG TRONG KHÔNG GIAN — THIẾT DIỆN HÌNH CHÓP",
        body,
        "Chỉ lấy giao điểm của hai đường thẳng ĐỒNG PHẲNG  |  (α) ∥ (β) cần 2 đường CẮT NHAU cùng song song",
    )


def diag_math_11_ch7() -> str:
    """Quan hệ vuông góc: Pyramid S.ABCD with SA ⊥ (ABCD), dihedral [S, BC, A] = ∠SBA, foot AH ⊥ SB."""
    # Exact verified layout where SA is vertical left edge, front faces SAB & SBC visible!
    A = (92.0, 238.0)
    S = (92.0, 100.0)
    B = (158.0, 306.0)
    C = (324.0, 306.0)
    D = (258.0, 238.0)

    # Foot H on SB such that AH ⊥ SB (geometrically projected on triangle SAB!)
    # True 3D proportions: SA = 1.5, AB = 1.0 => t = SA^2 / (SA^2 + AB^2) = 2.25/3.25 = 0.692 along S->B? Wait:
    # From S to H is SH = SA^2 / SB => t = SA^2 / (SA^2+AB^2) ≈ 0.60 along S->B
    t_h = 0.56
    H = (S[0] + (B[0] - S[0]) * t_h, S[1] + (B[1] - S[1]) * t_h)

    # Angle arc at B between BS and BA (dihedral angle [S, BC, A] = ∠SBA)
    ang_ba = math.atan2(A[1] - B[1], A[0] - B[0])
    ang_bs = math.atan2(S[1] - B[1], S[0] - B[0])
    r_b = 30.0
    b1 = (B[0] + r_b * math.cos(ang_ba), B[1] + r_b * math.sin(ang_ba))
    b2 = (B[0] + r_b * math.cos(ang_bs), B[1] + r_b * math.sin(ang_bs))

    # Angle arc at C between CS and CA (line-plane angle ∠SCA)
    ang_cs = math.atan2(S[1] - C[1], S[0] - C[0])
    ang_ca = math.atan2(A[1] - C[1], A[0] - C[0])
    r_c = 42.0
    c1 = (C[0] + r_c * math.cos(ang_ca), C[1] + r_c * math.sin(ang_ca))
    c2 = (C[0] + r_c * math.cos(ang_cs), C[1] + r_c * math.sin(ang_cs))

    body = f'''
  <!-- Left 3D Pyramid with SA ⊥ (ABCD) -->
  <rect x="24" y="54" width="388" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="218" y="75" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">Hình chóp S.ABCD có SA ⊥ (ABCD), đáy hình vuông</text>

  <!-- Base fill -->
  <polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]},{C[1]} {D[0]},{D[1]}" fill="#EFF6FF" fill-opacity="0.48"/>
  <!-- Highlight front right-triangle SAB -->
  <polygon points="{S[0]},{S[1]} {A[0]},{A[1]} {B[0]},{B[1]}" fill="#ECFDF5" fill-opacity="0.45"/>

  <!-- Hidden/interior lines: AD and diagonal AC -->
  <line x1="{A[0]}" y1="{A[1]}" x2="{D[0]}" y2="{D[1]}" stroke="{SLATE_400}" stroke-width="1.8" stroke-dasharray="6 4"/>
  <line x1="{A[0]}" y1="{A[1]}" x2="{C[0]}" y2="{C[1]}" stroke="{AMBER}" stroke-width="2.0" stroke-dasharray="6 4"/>

  <!-- Visible edges -->
  <line x1="{S[0]}" y1="{S[1]}" x2="{A[0]}" y2="{A[1]}" stroke="{BLUE}" stroke-width="3.4"/>
  <line x1="{S[0]}" y1="{S[1]}" x2="{B[0]}" y2="{B[1]}" stroke="{NAVY}" stroke-width="2.4"/>
  <line x1="{S[0]}" y1="{S[1]}" x2="{C[0]}" y2="{C[1]}" stroke="{AMBER}" stroke-width="2.5"/>
  <line x1="{S[0]}" y1="{S[1]}" x2="{D[0]}" y2="{D[1]}" stroke="{NAVY}" stroke-width="2.2"/>
  <line x1="{A[0]}" y1="{A[1]}" x2="{B[0]}" y2="{B[1]}" stroke="{NAVY}" stroke-width="2.4"/>
  <line x1="{B[0]}" y1="{B[1]}" x2="{C[0]}" y2="{C[1]}" stroke="{EMERALD}" stroke-width="3.0"/>
  <line x1="{C[0]}" y1="{C[1]}" x2="{D[0]}" y2="{D[1]}" stroke="{NAVY}" stroke-width="2.4"/>

  <!-- Perpendicular distance AH ⊥ SB -->
  <line x1="{A[0]}" y1="{A[1]}" x2="{H[0]:.1f}" y2="{H[1]:.1f}" stroke="{ROSE}" stroke-width="2.8"/>

  <!-- 3D Right-angle marks -->
  {right_angle_mark(A[0], A[1], S[0], S[1], B[0], B[1], 11, BLUE, 1.7)}
  {right_angle_mark(A[0], A[1], S[0], S[1], D[0], D[1], 11, BLUE, 1.6)}
  {right_angle_mark(B[0], B[1], A[0], A[1], C[0], C[1], 11, EMERALD, 1.6)}
  {right_angle_mark(H[0], H[1], A[0], A[1], S[0], S[1], 9, ROSE, 1.6)}

  <!-- Dihedral angle arc ∠SBA -->
  <path d="M {b1[0]:.1f} {b1[1]:.1f} A {r_b} {r_b} 0 0 1 {b2[0]:.1f} {b2[1]:.1f}" fill="#D1FAE5" fill-opacity="0.7" stroke="{EMERALD}" stroke-width="2.2"/>
  <!-- Line-plane angle arc ∠SCA -->
  <path d="M {c1[0]:.1f} {c1[1]:.1f} A {r_c} {r_c} 0 0 1 {c2[0]:.1f} {c2[1]:.1f}" fill="#FEF3C7" fill-opacity="0.7" stroke="{AMBER}" stroke-width="2.2"/>

  {dot(S[0], S[1], NAVY, 4.8)}{dot(A[0], A[1], BLUE, 5.0)}{dot(B[0], B[1], EMERALD, 4.8)}{dot(C[0], C[1], AMBER, 4.8)}{dot(D[0], D[1], NAVY, 4.4)}{dot(H[0], H[1], ROSE, 5.2)}

  <!-- Labels -->
  <text x="{S[0] - 16}" y="{S[1] + 5}" font-size="14" font-weight="700" fill="{NAVY}">S</text>
  <text x="{A[0] - 16}" y="{A[1] + 5}" font-size="13.5" font-weight="700" fill="{BLUE}">A</text>
  <text x="{B[0] - 12}" y="{B[1] + 18}" font-size="13.5" font-weight="700" fill="{EMERALD}">B</text>
  <text x="{C[0] + 12}" y="{C[1] + 10}" font-size="13.5" font-weight="700" fill="{AMBER}">C</text>
  <text x="{D[0] + 12}" y="{D[1] + 5}" font-size="13.5" font-weight="700" fill="{NAVY}">D</text>
  <text x="{H[0] + 12:.1f}" y="{H[1] - 2:.1f}" font-size="13" font-weight="700" fill="{ROSE}">H</text>
  <text x="58" y="168" font-size="12.5" font-weight="700" fill="{BLUE}">h = SA</text>
  <text x="150" y="268" font-size="12" font-weight="700" fill="{EMERALD}">α = ∠SBA</text>
  <text x="242" y="286" font-size="12" font-weight="700" fill="{AMBER}">φ = ∠SCA</text>
  <text x="218" y="336" text-anchor="middle" font-size="12" font-weight="700" fill="{ROSE}">AH ⊥ SB  và  BC ⊥ (SAB)  ⇒  d(A, (SBC)) = AH</text>

  <!-- Right Panel: Key Rules -->
  <rect x="426" y="54" width="310" height="72" rx="10" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.5"/>
  <text x="581" y="75" text-anchor="middle" font-size="12.5" font-weight="700" fill="{BLUE}">1. ĐƯỜNG VUÔNG GÓC MẶT</text>
  <text x="581" y="97" text-anchor="middle" font-size="12.5" font-weight="700" fill="{NAVY}">SA ⊥ AB, SA ⊥ AD  ⇒  SA ⊥ (ABCD)</text>
  <text x="581" y="116" text-anchor="middle" font-size="12" font-weight="600" fill="{SLATE_700}">Suy ra BC ⊥ (SAB) ⇒ (SBC) ⊥ (SAB)</text>

  <rect x="426" y="135" width="310" height="70" rx="10" fill="#ECFDF5" stroke="#A7F3D0" stroke-width="1.5"/>
  <text x="581" y="156" text-anchor="middle" font-size="12.5" font-weight="700" fill="{EMERALD}">2. GÓC NHỊ DIỆN &amp; GÓC ĐƯỜNG–MẶT</text>
  <text x="581" y="177" text-anchor="middle" font-size="12" font-weight="700" fill="{EMERALD}">• Nhị diện [S, BC, A] = ∠SBA  (0°–180°)</text>
  <text x="581" y="196" text-anchor="middle" font-size="12" font-weight="700" fill="{AMBER}">• Góc (SC, (ABCD)) = ∠SCA  (0°–90°)</text>

  <rect x="426" y="214" width="310" height="62" rx="10" fill="#FFF1F2" stroke="#FECDD3" stroke-width="1.5"/>
  <text x="581" y="235" text-anchor="middle" font-size="12.5" font-weight="700" fill="{ROSE}">3. KHOẢNG CÁCH CHÂN ĐƯỜNG CAO</text>
  <text x="581" y="260" text-anchor="middle" font-size="12.5" font-weight="700" fill="{NAVY}">1/AH² = 1/SA² + 1/AB²</text>

  <rect x="426" y="284" width="310" height="60" rx="10" fill="#EEF2FF" stroke="#C7D2FE" stroke-width="1.5"/>
  <text x="581" y="306" text-anchor="middle" font-size="12.5" font-weight="700" fill="{INDIGO}">4. THỂ TÍCH KHỐI ĐA DIỆN</text>
  <text x="581" y="329" text-anchor="middle" font-size="12.5" font-weight="700" fill="{NAVY}">V_chóp = ⅓ · B · h   |   V_lăng trụ = B · h</text>
'''
    return wrap_svg(
        11,
        "QUAN HỆ VUÔNG GÓC — GÓC NHỊ DIỆN, KHOẢNG CÁCH AH & THỂ TÍCH",
        body,
        "Định lí 3 đường vuông góc: a ⊥ b ⇔ a ⊥ b'  |  Thể tích chóp cụt đều: V = (h/3)(B + B' + √(BB'))",
    )


def diag_math_11_ch8() -> str:
    """Thống kê mẫu ghép nhóm: Histogram (left, Mo construction) + Cumulative Ogive (right, Q1/Me/Q3)."""
    # Data: [0;10):4, [10;20):8, [20;30):12, [30;40):10, [40;50):6 (n = 40)
    freqs = [4, 8, 12, 10, 6]
    cums = [0, 4, 12, 24, 34, 40]

    # Left: Histogram ox=64, oy=292, width per bin=48 (5 bins -> 240px), max freq 14 -> height=168 (sy=14)
    ox1, oy1, bw, sy1 = 62.0, 292.0, 48.0, 14.0
    hist_svg = []
    for i, f in enumerate(freqs):
        bx = ox1 + i * bw
        bh = f * sy1
        by = oy1 - bh
        is_mode = (i == 2)
        fill = "#C7D2FE" if is_mode else "#DBEAFE"
        stroke = INDIGO if is_mode else BLUE
        hist_svg.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{bh:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')
        hist_svg.append(f'<text x="{bx + bw / 2:.1f}" y="{by - 6:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{stroke}">{f}</text>')
    for i in range(6):
        tx = ox1 + i * bw
        hist_svg.append(f'<text x="{tx:.1f}" y="{oy1 + 17:.1f}" text-anchor="middle" font-size="12" font-weight="600" fill="{SLATE_600}">{i * 10}</text>')

    # Modal interpolation crossing lines inside modal bin i=2 (x=[174..228], top=292-168=124)
    # Prev top = 292-112=180, Next top = 292-140=152
    m_x1, m_x2 = ox1 + 2 * bw, ox1 + 3 * bw
    y_m, y_prev, y_next = oy1 - 12 * sy1, oy1 - 8 * sy1, oy1 - 10 * sy1
    # Exact Mo = 20 + (12-8)/(24-8-10)*10 = 26.67 => px = 66 + 2.667*54 = 210.0
    mo_x = ox1 + (20 + (12 - 8) / (24 - 8 - 10) * 10) / 10.0 * bw
    # Intersection y of (m_x1, y_prev)-(m_x2, y_m) and (m_x1, y_m)-(m_x2, y_next)
    t_mo = (mo_x - m_x1) / bw
    mo_y = y_prev + t_mo * (y_m - y_prev)

    # Right: Ogive ox2=434, oy2=292, width per bin=48 (x=0..50), max cum=40 -> sy2=4.4 (height 176)
    ox2, oy2, sy2 = 434.0, 292.0, 4.4

    def mp2(x: float, c: float) -> Tuple[float, float]:
        return (ox2 + (x / 10.0) * bw, oy2 - c * sy2)

    og_pts = [mp2(i * 10, c) for i, c in enumerate(cums)]
    og_poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in og_pts)
    og_svg = [f'<polyline points="{og_poly}" fill="none" stroke="{EMERALD}" stroke-width="3"/>']
    for i, (px, py) in enumerate(og_pts):
        og_svg.append(dot(px, py, EMERALD, 4.4))
        og_svg.append(f'<text x="{ox2 + i * bw:.1f}" y="{oy2 + 17:.1f}" text-anchor="middle" font-size="12" font-weight="600" fill="{SLATE_600}">{i * 10}</text>')

    # Exact Q1 (c=10 -> x=17.5), Me (c=20 -> x=26.67), Q3 (c=30 -> x=36.0)
    q_specs = [
        (17.5, 10, "Q₁", "10", BLUE),
        (26.67, 20, "Mₑ", "20", ROSE),
        (36.0, 30, "Q₃", "30", INDIGO),
    ]
    q_svg = []
    for qx, qc, qlbl, clbl, col in q_specs:
        px, py = mp2(qx, qc)
        q_svg.append(f'<line x1="{ox2:.1f}" y1="{py:.1f}" x2="{px:.1f}" y2="{py:.1f}" stroke="{col}" stroke-width="1.6" stroke-dasharray="5 3"/>')
        q_svg.append(f'<line x1="{px:.1f}" y1="{py:.1f}" x2="{px:.1f}" y2="{oy2:.1f}" stroke="{col}" stroke-width="1.6" stroke-dasharray="5 3"/>')
        q_svg.append(dot(px, py, col, 4.8))
        q_svg.append(f'<text x="{ox2 - 8:.1f}" y="{py + 4:.1f}" text-anchor="end" font-size="12" font-weight="700" fill="{col}">{clbl}</text>')
        q_svg.append(f'<text x="{px:.1f}" y="{oy2 + 34:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{col}">{qlbl}</text>')

    body = f'''
  <!-- Left Card: Histogram + Mode Construction -->
  <rect x="24" y="54" width="348" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="198" y="75" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">Biểu đồ tần số ghép nhóm &amp; Mốt Mₒ (n = 40)</text>
  {axes_2d(ox1, oy1, 48, 358, 92, 312, "x", "mᵢ", "")}
  {"".join(hist_svg)}
  <!-- Mode diagonal construction -->
  <line x1="{m_x1:.1f}" y1="{y_prev:.1f}" x2="{m_x2:.1f}" y2="{y_m:.1f}" stroke="{ROSE}" stroke-width="1.6" stroke-dasharray="4 2"/>
  <line x1="{m_x1:.1f}" y1="{y_m:.1f}" x2="{m_x2:.1f}" y2="{y_next:.1f}" stroke="{ROSE}" stroke-width="1.6" stroke-dasharray="4 2"/>
  <line x1="{mo_x:.1f}" y1="{mo_y:.1f}" x2="{mo_x:.1f}" y2="{oy1:.1f}" stroke="{ROSE}" stroke-width="2" stroke-dasharray="4 2"/>
  {dot(mo_x, mo_y, ROSE, 4.5)}
  <text x="{mo_x:.1f}" y="{oy1 + 35:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{ROSE}">Mₒ ≈ 26,7</text>

  <!-- Right Card: Cumulative Frequency Ogive -->
  <rect x="388" y="54" width="348" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="562" y="75" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">Đa giác tần số tích lũy — Nội suy Q₁, Mₑ, Q₃</text>
  {axes_2d(ox2, oy2, 418, 722, 92, 312, "x", "C", "")}
  <text x="{ox2 - 8:.1f}" y="{mp2(0, 40)[1] + 4:.1f}" text-anchor="end" font-size="12" font-weight="700" fill="{SLATE_600}">40</text>
  {"".join(og_svg)}
  {"".join(q_svg)}
'''
    return wrap_svg(
        11,
        "SỐ ĐẶC TRƯNG XU THẾ TRUNG TÂM CỦA MẪU SỐ LIỆU GHÉP NHÓM",
        body,
        "x̄ = (Σmᵢcᵢ)/n  |  Mₑ = uₘ + [(n/2 − C)/nₘ]·(uₘ₊₁ − uₘ)  |  Q₁ thay n/4 · Q₃ thay 3n/4",
    )


def diag_math_11_ch9() -> str:
    """Quy tắc tính xác suất: Venn (General vs Mutually Exclusive) + Independent 2-stage tree."""
    # Left panel: Two Venn diagrams stacked cleanly
    # Right panel: Independent tree (P(A)=0.7, P(B)=0.8)
    rx, ry = 434, 194
    n1 = [(526, 134, "A", "0,7", BLUE), (526, 254, "Ā", "0,3", SLATE_500)]
    leaves = [
        (628, 102, "B", "0,8", "AB: 0,56", EMERALD, True),
        (628, 162, "B̄", "0,2", "AB̄: 0,14", BLUE, True),
        (628, 224, "B", "0,8", "ĀB: 0,24", INDIGO, True),
        (628, 286, "B̄", "0,2", "ĀB̄: 0,06", ROSE, False),
    ]
    tree_svg = []
    for i, (x1, y1, lbl1, p1, col1) in enumerate(n1):
        tree_svg.append(f'<line x1="{rx}" y1="{ry}" x2="{x1}" y2="{y1}" stroke="{col1}" stroke-width="2.4"/>')
        tree_svg.append(f'<text x="{(rx + x1) / 2 - 4:.1f}" y="{(ry + y1) / 2 - 8 if i == 0 else (ry + y1) / 2 + 18:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{col1}">{p1}</text>')
        for j in range(2):
            x2, y2, lbl2, p2, res, col2, is_union = leaves[i * 2 + j]
            tree_svg.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col2}" stroke-width="2.2"/>')
            tree_svg.append(f'<text x="{(x1 + x2) / 2:.1f}" y="{(y1 + y2) / 2 - 6 if j == 0 else (y1 + y2) / 2 + 15:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{col2}">{p2}</text>')
            bg = "#ECFDF5" if is_union else "#FFF1F2"
            tree_svg.append(f'<circle cx="{x2}" cy="{y2}" r="13" fill="{bg}" stroke="{col2}" stroke-width="2"/>')
            tree_svg.append(f'<text x="{x2}" y="{y2 + 4}" text-anchor="middle" font-size="12" font-weight="700" fill="{col2}">{lbl2}</text>')
            tree_svg.append(f'<text x="{x2 + 20}" y="{y2 + 4}" font-size="12" font-weight="700" fill="{col2}">{res}</text>')
        tree_svg.append(f'<circle cx="{x1}" cy="{y1}" r="15" fill="#FFFFFF" stroke="{col1}" stroke-width="2.4"/>')
        tree_svg.append(f'<text x="{x1}" y="{y1 + 4}" text-anchor="middle" font-size="12.5" font-weight="700" fill="{col1}">{lbl1}</text>')
    tree_svg.append(dot(rx, ry, NAVY, 6.5))

    body = f'''
  <!-- Left Top: General Addition Rule -->
  <rect x="24" y="54" width="356" height="138" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="202" y="75" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">1. Quy tắc cộng tổng quát (A ∩ B ≠ ∅)</text>
  <circle cx="164" cy="126" r="38" fill="{BLUE}" fill-opacity="0.18" stroke="{BLUE}" stroke-width="2.2"/>
  <circle cx="230" cy="126" r="38" fill="{EMERALD}" fill-opacity="0.18" stroke="{EMERALD}" stroke-width="2.2"/>
  <text x="148" y="130" text-anchor="middle" font-size="13" font-weight="700" fill="{BLUE}">A</text>
  <text x="197" y="130" text-anchor="middle" font-size="12" font-weight="700" fill="{INDIGO}">AB</text>
  <text x="246" y="130" text-anchor="middle" font-size="13" font-weight="700" fill="{EMERALD}">B</text>
  <text x="202" y="182" text-anchor="middle" font-size="12.5" font-weight="700" fill="{INDIGO}">P(A ∪ B) = P(A) + P(B) − P(AB)</text>

  <!-- Left Bottom: Mutually Exclusive Events -->
  <rect x="24" y="202" width="356" height="142" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="202" y="223" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">2. Hai biến cố xung khắc (A ∩ B = ∅)</text>
  <circle cx="136" cy="274" r="36" fill="#EFF6FF" stroke="{BLUE}" stroke-width="2.2"/>
  <circle cx="268" cy="274" r="36" fill="#ECFDF5" stroke="{EMERALD}" stroke-width="2.2"/>
  <text x="136" y="279" text-anchor="middle" font-size="13" font-weight="700" fill="{BLUE}">A</text>
  <text x="202" y="279" text-anchor="middle" font-size="13" font-weight="700" fill="{ROSE}">∩ = ∅</text>
  <text x="268" y="279" text-anchor="middle" font-size="13" font-weight="700" fill="{EMERALD}">B</text>
  <text x="202" y="332" text-anchor="middle" font-size="12.5" font-weight="700" fill="{EMERALD}">P(AB) = 0  ⇒  P(A ∪ B) = P(A) + P(B)</text>

  <!-- Right Panel: Independent Events Tree -->
  <rect x="396" y="54" width="340" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="566" y="75" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">3. Sơ đồ cây 2 biến cố ĐỘC LẬP</text>
  {"".join(tree_svg)}
  {pill(566, 326, "P(A ∪ B) = 1 − P(ĀB̄) = 1 − 0,06 = 0,94", 296, 24, "#ECFDF5", EMERALD, "#A7F3D0", 12)}
'''
    return wrap_svg(
        11,
        "CÁC QUY TẮC TÍNH XÁC SUẤT — CỘNG, XUNG KHẮC & NHÂN ĐỘC LẬP",
        body,
        "Độc lập: P(AB) = P(A)·P(B)  |  Phân biệt: Xung khắc (P(AB)=0) KHÁC Độc lập (P(AB)=P(A)·P(B))",
    )


def diag_math_11_lc1() -> str:
    """Phép biến hình: Translation T_v | Rotation Q_(O, 90°) | Homothety V_(O, k)."""
    # Panel 1: Translation x=[24..252], triangle ABC -> A'B'C' along v=(54, -40)
    tA, tB, tC = (54, 248), (124, 260), (88, 192)
    dvx, dvy = 78, -50
    tAp, tBp, tCp = (tA[0] + dvx, tA[1] + dvy), (tB[0] + dvx, tB[1] + dvy), (tC[0] + dvx, tC[1] + dvy)

    # Panel 2: Rotation +90° CCW around O=(382, 224): M(56, -24) -> M'(-24, -56) in screen coords!
    # In math coords: M=(3, 1.4) -> M'=(-1.4, 3). Scale s = 22 px/unit
    o2x, o2y, s2 = 384.0, 226.0, 22.0
    m2 = (o2x + 3.0 * s2, o2y - 1.4 * s2)
    m2p = (o2x - 1.4 * s2, o2y - 3.0 * s2)
    # Circle of radius hypot(3, 1.4)*22 = 72.8
    r2 = math.hypot(m2[0] - o2x, m2[1] - o2y)

    # Panel 3: Homothety center O=(532, 268), k=2 on triangle ABC
    o3x, o3y = 530.0, 268.0
    hA, hB, hC = (584, 242), (608, 258), (588, 204)
    hAp = (o3x + 2 * (hA[0] - o3x), o3y + 2 * (hA[1] - o3y))
    hBp = (o3x + 2 * (hB[0] - o3x), o3y + 2 * (hB[1] - o3y))
    hCp = (o3x + 2 * (hC[0] - o3x), o3y + 2 * (hC[1] - o3y))

    body = f'''
  <!-- Panel 1: Translation -->
  <rect x="24" y="54" width="228" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(138, 74, "1. PHÉP TỊNH TIẾN T_v", 184, 24, "#EFF6FF", BLUE, "#BFDBFE", 12)}
  <polygon points="{tA[0]},{tA[1]} {tB[0]},{tB[1]} {tC[0]},{tC[1]}" fill="#DBEAFE" fill-opacity="0.7" stroke="{BLUE}" stroke-width="2.2"/>
  <polygon points="{tAp[0]},{tAp[1]} {tBp[0]},{tBp[1]} {tCp[0]},{tCp[1]}" fill="#D1FAE5" fill-opacity="0.7" stroke="{EMERALD}" stroke-width="2.2"/>
  {arrow(tA[0], tA[1], tAp[0], tAp[1], AMBER, "arr-amber", 1.8, "4 3")}
  {arrow(tB[0], tB[1], tBp[0], tBp[1], AMBER, "arr-amber", 1.8, "4 3")}
  {arrow(tC[0], tC[1], tCp[0], tCp[1], AMBER, "arr-amber", 2.4)}
  <text x="{(tC[0] + tCp[0]) / 2 - 6:.1f}" y="{(tC[1] + tCp[1]) / 2 - 10:.1f}" text-anchor="middle" font-size="12.5" font-weight="700" fill="{AMBER}">v→ = (a; b)</text>
  <text x="{tA[0] - 8}" y="{tA[1] + 15}" font-size="12" font-weight="700" fill="{BLUE}">A</text>
  <text x="{tAp[0] + 4}" y="{tAp[1] + 16}" font-size="12" font-weight="700" fill="{EMERALD}">A'</text>
  <text x="138" y="302" text-anchor="middle" font-size="12" font-weight="700" fill="{NAVY}">x' = x + a ;  y' = y + b</text>
  <text x="138" y="324" text-anchor="middle" font-size="12" font-weight="600" fill="{EMERALD}">Phép dời hình (bảo toàn độ dài)</text>

  <!-- Panel 2: Rotation 90° -->
  <rect x="266" y="54" width="228" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(380, 74, "2. PHÉP QUAY Q(O, +90°)", 192, 24, "#EEF2FF", INDIGO, "#C7D2FE", 12)}
  {axes_2d(o2x, o2y, 284, 480, 108, 272, "x", "y", "O", -12, 16)}
  <!-- Dashed rotation arc 90° CCW -->
  <path d="M {m2[0]:.1f} {m2[1]:.1f} A {r2:.1f} {r2:.1f} 0 0 0 {m2p[0]:.1f} {m2p[1]:.1f}" fill="none" stroke="{AMBER}" stroke-width="2.2" stroke-dasharray="5 3" marker-end="url(#arr-amber)"/>
  <line x1="{o2x:.1f}" y1="{o2y:.1f}" x2="{m2[0]:.1f}" y2="{m2[1]:.1f}" stroke="{BLUE}" stroke-width="2.4"/>
  <line x1="{o2x:.1f}" y1="{o2y:.1f}" x2="{m2p[0]:.1f}" y2="{m2p[1]:.1f}" stroke="{EMERALD}" stroke-width="2.4"/>
  {right_angle_mark(o2x, o2y, m2[0], m2[1], m2p[0], m2p[1], 11, ROSE, 1.8)}
  {dot(m2[0], m2[1], BLUE, 5.0)}{dot(m2p[0], m2p[1], EMERALD, 5.0)}
  <text x="{m2[0] - 2:.1f}" y="{m2[1] + 18:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{BLUE}">M(x; y)</text>
  <text x="{m2p[0] - 6:.1f}" y="{m2p[1] - 10:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{EMERALD}">M'(−y; x)</text>
  <text x="{o2x + 36:.1f}" y="{o2y - 54:.1f}" font-size="12" font-weight="700" fill="{AMBER}">+90°</text>
  <text x="380" y="302" text-anchor="middle" font-size="12" font-weight="700" fill="{INDIGO}">Q(O, 90°): (x; y) → (−y; x)</text>
  <text x="380" y="324" text-anchor="middle" font-size="12" font-weight="600" fill="{SLATE_600}">Q(O, −90°): (x; y) → (y; −x)</text>

  <!-- Panel 3: Homothety V_(O, k=2) -->
  <rect x="508" y="54" width="228" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(622, 74, "3. PHÉP VỊ TỰ V(O, k = 2)", 192, 24, "#ECFDF5", EMERALD, "#A7F3D0", 12)}
  <!-- Rays from O -->
  <line x1="{o3x}" y1="{o3y}" x2="{hAp[0]}" y2="{hAp[1]}" stroke="{SLATE_400}" stroke-width="1.5" stroke-dasharray="4 3"/>
  <line x1="{o3x}" y1="{o3y}" x2="{hBp[0]}" y2="{hBp[1]}" stroke="{SLATE_400}" stroke-width="1.5" stroke-dasharray="4 3"/>
  <line x1="{o3x}" y1="{o3y}" x2="{hCp[0]}" y2="{hCp[1]}" stroke="{SLATE_400}" stroke-width="1.5" stroke-dasharray="4 3"/>
  <polygon points="{hA[0]},{hA[1]} {hB[0]},{hB[1]} {hC[0]},{hC[1]}" fill="#DBEAFE" fill-opacity="0.78" stroke="{BLUE}" stroke-width="2.2"/>
  <polygon points="{hAp[0]},{hAp[1]} {hBp[0]},{hBp[1]} {hCp[0]},{hCp[1]}" fill="#D1FAE5" fill-opacity="0.62" stroke="{EMERALD}" stroke-width="2.4"/>
  {dot(o3x, o3y, ROSE, 5.2)}
  <text x="{o3x - 4}" y="{o3y + 18}" text-anchor="middle" font-size="12.5" font-weight="700" fill="{ROSE}">O</text>
  <text x="{hC[0] - 10}" y="{hC[1] - 6}" font-size="12" font-weight="700" fill="{BLUE}">H</text>
  <text x="{hCp[0] + 6}" y="{hCp[1] - 4}" font-size="12" font-weight="700" fill="{EMERALD}">H' (k=2)</text>
  <text x="622" y="302" text-anchor="middle" font-size="12" font-weight="700" fill="{EMERALD}">OM'→ = k·OM→  ·  R' = |k|·R</text>
  <text x="622" y="324" text-anchor="middle" font-size="12" font-weight="700" fill="{ROSE}">Tỉ số diện tích: S' = k² · S</text>
'''
    return wrap_svg(
        11,
        "PHÉP BIẾN HÌNH TRONG MẶT PHẲNG — DỜI HÌNH & ĐỒNG DẠNG",
        body,
        "Phép dời hình (Tịnh tiến, Đối xứng, Quay): bảo toàn độ dài  |  Vị tự k: cạnh ×|k|, diện tích ×k²",
    )


def diag_math_11_lc2() -> str:
    """Lí thuyết đồ thị: Left = Euler Path graph (deg 2,2,2,3,3) | Right = Dijkstra shortest path."""
    # Left: 5-node house/envelope graph (nodes 1..5):
    # Top roof V1(194, 114) deg 2; Mid-left V2(114, 180) deg 3; Mid-right V3(274, 180) deg 3;
    # Bot-left V4(114, 268) deg 2; Bot-right V5(274, 268) deg 2!
    # Edges (6): V1-V2, V1-V3, V2-V3, V2-V4, V3-V5, V4-V5 -> EXACT degrees: 2, 3, 3, 2, 2!
    e_nodes = [
        (194, 112, "v₁", 2, BLUE),
        (114, 180, "v₂", 3, ROSE),
        (274, 180, "v₃", 3, ROSE),
        (114, 264, "v₄", 2, BLUE),
        (274, 264, "v₅", 2, BLUE),
    ]
    e_edges = [(0, 1), (0, 2), (1, 2), (1, 3), (2, 4), (3, 4)]
    euler_svg = []
    for u, v in e_edges:
        x1, y1 = e_nodes[u][0], e_nodes[u][1]
        x2, y2 = e_nodes[v][0], e_nodes[v][1]
        euler_svg.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{SLATE_500}" stroke-width="2.6"/>')
    for x, y, nm, dg, col in e_nodes:
        bg = "#FFE4E6" if dg % 2 == 1 else "#EFF6FF"
        euler_svg.append(f'<circle cx="{x}" cy="{y}" r="18" fill="{bg}" stroke="{col}" stroke-width="2.4"/>')
        euler_svg.append(f'<text x="{x}" y="{y + 5}" text-anchor="middle" font-size="13" font-weight="700" fill="{col}">{nm}</text>')
        dx_l = 0 if nm == "v₁" else (-42 if x < 180 else 42)
        dy_l = -24 if nm == "v₁" else 5
        euler_svg.append(f'<text x="{x + dx_l}" y="{y + dy_l}" text-anchor="middle" font-size="12" font-weight="700" fill="{col}">deg={dg}</text>')

    # Right: Dijkstra weighted graph (EXACT curriculum quiz 4-node graph: AB=4, AC=2, CB=1, BD=3, CD=5)
    # Shortest path A -> C -> B -> D = 2 + 1 + 3 = 6 km
    d_nodes = {
        "A": (440, 194, "0"),
        "C": (542, 264, "2"),
        "B": (542, 124, "3"),
        "D": (682, 194, "6"),
    }
    d_edges = [
        ("A", "B", "4", False, -10, -10),
        ("A", "C", "2", True, -12, 16),
        ("C", "B", "1", True, 16, 4),
        ("B", "D", "3", True, 10, -10),
        ("C", "D", "5", False, 10, 16),
    ]
    dijk_svg = []
    for u, v, w, on_sp, ox_w, oy_w in d_edges:
        x1, y1, _ = d_nodes[u]
        x2, y2, _ = d_nodes[v]
        col = EMERALD if on_sp else SLATE_400
        sw = 4.0 if on_sp else 2.2
        dash = "" if on_sp else ' stroke-dasharray="5 3"'
        dijk_svg.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{sw}"{dash}/>')
        mx, my = (x1 + x2) / 2 + ox_w, (y1 + y2) / 2 + oy_w
        dijk_svg.append(f'<rect x="{mx - 12:.1f}" y="{my - 11:.1f}" width="24" height="20" rx="5" fill="#FFFFFF" stroke="{col}" stroke-width="1.3"/>')
        dijk_svg.append(f'<text x="{mx:.1f}" y="{my + 3:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{col}">{w}</text>')
    for nm, (x, y, dist) in d_nodes.items():
        bg = "#ECFDF5" if nm in ("A", "D") else "#EEF2FF"
        col = EMERALD if nm in ("A", "D") else INDIGO
        dijk_svg.append(f'<circle cx="{x}" cy="{y}" r="18" fill="{bg}" stroke="{col}" stroke-width="2.5"/>')
        dijk_svg.append(f'<text x="{x}" y="{y + 5}" text-anchor="middle" font-size="13.5" font-weight="700" fill="{col}">{nm}</text>')
        tag_y = y - 28 if nm == "B" else (y + 34 if nm == "C" else y - 28)
        dijk_svg.append(pill(x, tag_y, f"d={dist}", 46, 20, "#FEF3C7", "#92400E", "#FDE68A", 12))

    body = f'''
  <!-- Left Panel: Euler Path Graph -->
  <rect x="24" y="54" width="346" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="197" y="75" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">Đồ thị Euler &amp; Định lí Bắt tay</text>
  {"".join(euler_svg)}
  <text x="197" y="308" text-anchor="middle" font-size="12.5" font-weight="700" fill="{NAVY}">Σ deg(v) = 12 = 2|E|  (|E| = 6 cạnh)</text>
  <text x="197" y="330" text-anchor="middle" font-size="12" font-weight="700" fill="{ROSE}">Đúng 2 đỉnh bậc lẻ (v₂, v₃) ⇒ Có đường đi Euler</text>

  <!-- Right Panel: Dijkstra Shortest Path -->
  <rect x="386" y="54" width="350" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="561" y="75" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">Thuật toán Dijkstra — Đường đi ngắn nhất A → D</text>
  {"".join(dijk_svg)}
  {pill(561, 324, "Lộ trình tối ưu: A → C → B → D = 2 + 1 + 3 = 6", 316, 24, "#ECFDF5", EMERALD, "#A7F3D0", 12)}
'''
    return wrap_svg(
        11,
        "LÍ THUYẾT ĐỒ THỊ — CHU TRÌNH / ĐƯỜNG ĐI EULER & DIJKSTRA",
        body,
        "Chu trình Euler: mọi đỉnh bậc chẵn  |  Đường đi Euler: đúng 2 đỉnh bậc lẻ  |  Kₙ có n(n−1)/2 cạnh",
    )


def diag_math_11_lc3() -> str:
    """Vẽ kĩ thuật: Left = 3 Orthographic Views (First-Angle) | Right = Isometric vs Cabinet axes."""
    # Left panel: First-angle projection axes centered at cross (226, 198)
    cx, cy = 226, 198
    # L-block: Front view (top-left): width 96, height 76, step at x+46, y+38
    # Top view (bottom-left): width 96, depth 66, vertical step edge at x+46
    # Side view (top-right): depth 66, height 76, horizontal step edge at y+38
    fx, fy = 92, 102
    tx, ty = 92, 224
    sx, sy = 252, 102

    # Right top: Isometric axes (120/120/120), center (508, 148)
    ix, iy = 508.0, 148.0
    iso_len = 52.0
    # Z up (0, -1), X down-left (-cos30, sin30), Y down-right (cos30, sin30)
    ix_x, ix_y = ix - iso_len * math.cos(math.radians(30)), iy + iso_len * math.sin(math.radians(30))
    iy_x, iy_y = ix + iso_len * math.cos(math.radians(30)), iy + iso_len * math.sin(math.radians(30))
    iz_x, iz_y = ix, iy - iso_len

    # Mini Isometric cube centered around (652, 144), side 34
    icx, icy, cs = 652.0, 146.0, 32.0
    dx30, dy30 = cs * math.cos(math.radians(30)), cs * math.sin(math.radians(30))
    iso_top = f"{icx:.1f},{icy - cs:.1f} {icx + dx30:.1f},{icy - cs + dy30:.1f} {icx:.1f},{icy:.1f} {icx - dx30:.1f},{icy - cs + dy30:.1f}"
    iso_left = f"{icx - dx30:.1f},{icy - cs + dy30:.1f} {icx:.1f},{icy:.1f} {icx:.1f},{icy + cs:.1f} {icx - dx30:.1f},{icy + dy30:.1f}"
    iso_right = f"{icx:.1f},{icy:.1f} {icx + dx30:.1f},{icy - cs + dy30:.1f} {icx + dx30:.1f},{icy + dy30:.1f} {icx:.1f},{icy + cs:.1f}"

    # Right bottom: Cabinet axes (90/135/135), center (508, 286)
    bx, by = 508.0, 286.0
    # Z up, X right (horizontal), Y down-left at 135 deg from Z (-cos45, sin45)
    bx_x, bx_y = bx + 54, by
    bz_x, bz_y = bx, by - 50
    by_x, by_y = bx - 38 * math.cos(math.radians(45)), by + 38 * math.sin(math.radians(45))

    # Mini Cabinet cube (front square 40x40, depth 20 at 45° up-right)
    cx0, cy0, cw_c, cd_c = 626.0, 266.0, 42.0, 16.0
    cab_front = f"{cx0},{cy0} {cx0 + cw_c},{cy0} {cx0 + cw_c},{cy0 + cw_c} {cx0},{cy0 + cw_c}"
    cab_top = f"{cx0},{cy0} {cx0 + cd_c},{cy0 - cd_c} {cx0 + cw_c + cd_c},{cy0 - cd_c} {cx0 + cw_c},{cy0}"
    cab_side = f"{cx0 + cw_c},{cy0} {cx0 + cw_c + cd_c},{cy0 - cd_c} {cx0 + cw_c + cd_c},{cy0 + cw_c - cd_c} {cx0 + cw_c},{cy0 + cw_c}"

    body = f'''
  <!-- Left Panel: 3 Orthographic Views (First-Angle Projection) -->
  <rect x="24" y="54" width="356" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="202" y="75" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">3 Hình chiếu vuông góc (Chiếu góc thứ nhất)</text>

  <!-- Projection crosshairs & 45° miter line -->
  <line x1="56" y1="{cy}" x2="348" y2="{cy}" stroke="{SLATE_400}" stroke-width="1.4"/>
  <line x1="{cx}" y1="88" x2="{cx}" y2="316" stroke="{SLATE_400}" stroke-width="1.4"/>
  <line x1="{cx}" y1="{cy}" x2="338" y2="310" stroke="{AMBER}" stroke-width="1.6" stroke-dasharray="6 3"/>
  <text x="332" y="294" font-size="12" font-weight="700" fill="{AMBER}">45°</text>

  <!-- Alignment projection thin lines -->
  <line x1="{fx}" y1="{fy + 76}" x2="{tx}" y2="{ty}" stroke="{SLATE_300}" stroke-width="1.2" stroke-dasharray="3 2"/>
  <line x1="{fx + 96}" y1="{fy + 76}" x2="{tx + 96}" y2="{ty}" stroke="{SLATE_300}" stroke-width="1.2" stroke-dasharray="3 2"/>
  <line x1="{fx + 46}" y1="{fy + 38}" x2="{tx + 46}" y2="{ty}" stroke="{SLATE_300}" stroke-width="1.2" stroke-dasharray="3 2"/>
  <line x1="{fx + 96}" y1="{fy}" x2="{sx}" y2="{sy}" stroke="{SLATE_300}" stroke-width="1.2" stroke-dasharray="3 2"/>
  <line x1="{fx + 96}" y1="{fy + 76}" x2="{sx}" y2="{sy + 76}" stroke="{SLATE_300}" stroke-width="1.2" stroke-dasharray="3 2"/>
  <line x1="{fx + 46}" y1="{fy + 38}" x2="{sx}" y2="{sy + 38}" stroke="{SLATE_300}" stroke-width="1.2" stroke-dasharray="3 2"/>

  <!-- 1. Front View (Hình chiếu đứng): L-shape -->
  <polygon points="{fx},{fy} {fx + 46},{fy} {fx + 46},{fy + 38} {fx + 96},{fy + 38} {fx + 96},{fy + 76} {fx},{fy + 76}" fill="#DBEAFE" stroke="{BLUE}" stroke-width="2.6"/>
  <text x="{fx + 48}" y="96" text-anchor="middle" font-size="12" font-weight="700" fill="{BLUE}">HC Đứng</text>

  <!-- 2. Top View (Hình chiếu bằng — BELOW Front) -->
  <rect x="{tx}" y="{ty}" width="96" height="62" fill="#ECFDF5" stroke="{EMERALD}" stroke-width="2.6"/>
  <line x1="{tx + 46}" y1="{ty}" x2="{tx + 46}" y2="{ty + 62}" stroke="{EMERALD}" stroke-width="2.2"/>
  <text x="{tx + 48}" y="{ty + 80}" text-anchor="middle" font-size="12" font-weight="700" fill="{EMERALD}">HC Bằng (ở dưới)</text>

  <!-- 3. Side View (Hình chiếu cạnh — RIGHT of Front) -->
  <rect x="{sx}" y="{sy}" width="62" height="76" fill="#EEF2FF" stroke="{INDIGO}" stroke-width="2.6"/>
  <line x1="{sx}" y1="{sy + 38}" x2="{sx + 62}" y2="{sy + 38}" stroke="{INDIGO}" stroke-width="2.2"/>
  <text x="{sx + 31}" y="96" text-anchor="middle" font-size="12" font-weight="700" fill="{INDIGO}">HC Cạnh</text>

  <!-- Line convention note -->
  <line x1="42" y1="328" x2="82" y2="328" stroke="{NAVY}" stroke-width="2.8"/>
  <text x="88" y="332" font-size="12" font-weight="600" fill="{SLATE_700}">Cạnh thấy</text>
  <line x1="176" y1="328" x2="216" y2="328" stroke="{ROSE}" stroke-width="2" stroke-dasharray="5 3"/>
  <text x="222" y="332" font-size="12" font-weight="600" fill="{ROSE}">Cạnh khuất</text>

  <!-- Right Top Panel: Isometric Projection -->
  <rect x="396" y="54" width="340" height="140" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="566" y="75" text-anchor="middle" font-size="13" font-weight="700" fill="{BLUE}">1. Trục đo Vuông góc đều (Isometric)</text>
  {arrow(ix, iy, iz_x, iz_y, BLUE, "arr-blue", 2.2)}
  {arrow(ix, iy, ix_x, ix_y, BLUE, "arr-blue", 2.2)}
  {arrow(ix, iy, iy_x, iy_y, BLUE, "arr-blue", 2.2)}
  <text x="{iz_x + 10:.1f}" y="{iz_y + 10:.1f}" font-size="12" font-weight="700" fill="{BLUE}">Z'</text>
  <text x="{ix_x - 14:.1f}" y="{ix_y + 4:.1f}" font-size="12" font-weight="700" fill="{BLUE}">X'</text>
  <text x="{iy_x + 8:.1f}" y="{iy_y + 4:.1f}" font-size="12" font-weight="700" fill="{BLUE}">Y'</text>
  <text x="{ix - 30:.1f}" y="{iy - 10:.1f}" font-size="12" font-weight="700" fill="{AMBER}">120°</text>
  <text x="{ix + 10:.1f}" y="{iy - 10:.1f}" font-size="12" font-weight="700" fill="{AMBER}">120°</text>
  <text x="{ix:.1f}" y="{iy + 36:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{INDIGO}">p = q = r = 1</text>
  <!-- Mini Isometric Cube -->
  <polygon points="{iso_top}" fill="#DBEAFE" stroke="{BLUE}" stroke-width="1.8"/>
  <polygon points="{iso_left}" fill="#BFDBFE" stroke="{BLUE}" stroke-width="1.8"/>
  <polygon points="{iso_right}" fill="#EFF6FF" stroke="{BLUE}" stroke-width="1.8"/>

  <!-- Right Bottom Panel: Cabinet Projection -->
  <rect x="396" y="204" width="340" height="140" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="566" y="225" text-anchor="middle" font-size="13" font-weight="700" fill="{EMERALD}">2. Trục đo Xiên góc cân (Cabinet)</text>
  {arrow(bx, by, bz_x, bz_y, EMERALD, "arr-emerald", 2.2)}
  {arrow(bx, by, bx_x, bx_y, EMERALD, "arr-emerald", 2.2)}
  {arrow(bx, by, by_x, by_y, ROSE, "arr-rose", 2.2)}
  {right_angle_mark(bx, by, bz_x, bz_y, bx_x, bx_y, 9, EMERALD, 1.5)}
  <text x="{bz_x + 10:.1f}" y="{bz_y + 8:.1f}" font-size="12" font-weight="700" fill="{EMERALD}">Z'</text>
  <text x="{bx_x + 6:.1f}" y="{bx_y + 4:.1f}" font-size="12" font-weight="700" fill="{EMERALD}">X'</text>
  <text x="{by_x - 16:.1f}" y="{by_y - 2:.1f}" font-size="12" font-weight="700" fill="{ROSE}">Y'</text>
  <text x="{bx - 36:.1f}" y="{by - 10:.1f}" font-size="12" font-weight="700" fill="{AMBER}">135°</text>
  <text x="580" y="332" text-anchor="middle" font-size="12" font-weight="700" fill="{ROSE}">p = r = 1 ;  q = 0,5</text>
  <!-- Mini Cabinet Cube -->
  <polygon points="{cab_top}" fill="#D1FAE5" stroke="{EMERALD}" stroke-width="1.8"/>
  <polygon points="{cab_side}" fill="#A7F3D0" stroke="{EMERALD}" stroke-width="1.8"/>
  <polygon points="{cab_front}" fill="#ECFDF5" stroke="{EMERALD}" stroke-width="1.8"/>
'''
    return wrap_svg(
        11,
        "VẼ KĨ THUẬT — 3 HÌNH CHIẾU VUÔNG GÓC & HÌNH CHIẾU TRỤC ĐO",
        body,
        "Chiếu góc 1: Bằng dưới Đứng · Cạnh phải Đứng  |  Xiên góc cân: giảm một nửa trục O'Y' (q = 0,5)",
    )


# =============================================================================
# GRADE 12 (9 DIAGRAMS)
# =============================================================================


def diag_math_12_topic_1() -> str:
    """Khảo sát đồ thị: Left = Cubic y = x³ − 3x² + 2 | Right = Rational + Oblique Asymptote y = x + 1 + 2/(x+1)."""
    # Left plot: y = x^3 - 3x^2 + 2 on x in [-1.15, 3.15], y in [-3.2, 3.6]
    # Center origin at (146, 206), sx = 54, sy = 31
    ox1, oy1, sx1, sy1 = 152.0, 208.0, 52.0, 30.0

    def mp1(x: float, y: float) -> Tuple[float, float]:
        return (ox1 + x * sx1, oy1 - y * sy1)

    fn1 = lambda x: x ** 3 - 3 * x ** 2 + 2
    c1 = curve_path(fn1, -0.95, 3.12, mp1, 120, (-3.3, 3.4))
    p_cd = mp1(0.0, 2.0)
    p_ct = mp1(2.0, -2.0)
    p_uon = mp1(1.0, 0.0)

    # Right plot: y = (x^2 + 2x + 3)/(x + 1) = x + 1 + 2/(x + 1)
    # VA: x = -1, OA: y = x + 1, Extrema at x = -1 ± sqrt(2):
    # Max at (-2.414, -2.828), Min at (0.414, 2.828)
    ox2, oy2, sx2, sy2 = 576.0, 212.0, 32.0, 17.5

    def mp2(x: float, y: float) -> Tuple[float, float]:
        return (ox2 + x * sx2, oy2 - y * sy2)

    fn2 = lambda x: x + 1.0 + 2.0 / (x + 1.0)
    b2_l = curve_path(fn2, -5.0, -1.24, mp2, 90, (-6.2, 6.2))
    b2_r = curve_path(fn2, -0.76, 3.8, mp2, 90, (-6.2, 6.2))
    va_x = mp2(-1.0, 0)[0]
    oa1, oa2 = mp2(-5.2, -4.2), mp2(4.2, 5.2)
    sym2 = mp2(-1.0, 0.0)
    ex_min = mp2(-1.0 + math.sqrt(2), 2.0 * math.sqrt(2))
    ex_max = mp2(-1.0 - math.sqrt(2), -2.0 * math.sqrt(2))

    body = f'''
  <!-- Left Card: Cubic Function -->
  <rect x="24" y="54" width="348" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(198, 74, "Hàm bậc ba: y = x³ − 3x² + 2", 242, 24, "#EFF6FF", BLUE, "#BFDBFE", 12.5)}
  {axes_2d(ox1, oy1, 46, 352, 96, 322)}

  <!-- Horizontal tangents at extrema -->
  <line x1="{p_cd[0] - 28:.1f}" y1="{p_cd[1]:.1f}" x2="{p_cd[0] + 28:.1f}" y2="{p_cd[1]:.1f}" stroke="{ROSE}" stroke-width="1.8" stroke-dasharray="4 2"/>
  <line x1="{p_ct[0] - 28:.1f}" y1="{p_ct[1]:.1f}" x2="{p_ct[0] + 28:.1f}" y2="{p_ct[1]:.1f}" stroke="{EMERALD}" stroke-width="1.8" stroke-dasharray="4 2"/>
  <line x1="{p_ct[0]:.1f}" y1="{oy1:.1f}" x2="{p_ct[0]:.1f}" y2="{p_ct[1]:.1f}" stroke="{SLATE_300}" stroke-width="1.3" stroke-dasharray="3 3"/>
  <line x1="{ox1:.1f}" y1="{p_ct[1]:.1f}" x2="{p_ct[0]:.1f}" y2="{p_ct[1]:.1f}" stroke="{SLATE_300}" stroke-width="1.3" stroke-dasharray="3 3"/>

  <path d="{c1}" fill="none" stroke="{BLUE}" stroke-width="3.2"/>
  {dot(p_cd[0], p_cd[1], ROSE, 5.5)}{dot(p_ct[0], p_ct[1], EMERALD, 5.5)}{dot(p_uon[0], p_uon[1], AMBER, 5.0)}

  <text x="{p_cd[0] + 10:.1f}" y="{p_cd[1] - 10:.1f}" font-size="12" font-weight="700" fill="{ROSE}">CĐ(0; 2)</text>
  <text x="{p_ct[0] + 10:.1f}" y="{p_ct[1] + 16:.1f}" font-size="12" font-weight="700" fill="{EMERALD}">CT(2; −2)</text>
  <text x="{p_uon[0] + 8:.1f}" y="{p_uon[1] - 8:.1f}" font-size="12" font-weight="700" fill="{AMBER}">I(1; 0)</text>
  <text x="86" y="160" font-size="12" font-weight="700" fill="{EMERALD}">↗</text>
  <text x="192" y="182" font-size="12" font-weight="700" fill="{ROSE}">↘</text>
  <text x="294" y="160" font-size="12" font-weight="700" fill="{EMERALD}">↗</text>
  <text x="198" y="335" text-anchor="middle" font-size="12" font-weight="700" fill="{NAVY}">y' = 3x(x − 2) = 0  ·  Tâm đối xứng I(1; 0)</text>

  <!-- Right Card: Rational with Oblique Asymptote -->
  <rect x="388" y="54" width="348" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(562, 74, "Tiệm cận xiên: y = x + 1 + 2/(x + 1)", 268, 24, "#EEF2FF", INDIGO, "#C7D2FE", 12)}
  {axes_2d(ox2, oy2, 404, 720, 96, 322)}

  <!-- Vertical Asymptote x = -1 & Oblique Asymptote y = x + 1 -->
  <line x1="{va_x:.1f}" y1="100" x2="{va_x:.1f}" y2="316" stroke="{ROSE}" stroke-width="2" stroke-dasharray="6 4"/>
  <line x1="{oa1[0]:.1f}" y1="{oa1[1]:.1f}" x2="{oa2[0]:.1f}" y2="{oa2[1]:.1f}" stroke="{AMBER}" stroke-width="2.2" stroke-dasharray="6 4"/>

  <path d="{b2_l}" fill="none" stroke="{INDIGO}" stroke-width="3"/>
  <path d="{b2_r}" fill="none" stroke="{INDIGO}" stroke-width="3"/>
  {dot(ex_min[0], ex_min[1], EMERALD, 4.8)}{dot(ex_max[0], ex_max[1], ROSE, 4.8)}{dot(sym2[0], sym2[1], AMBER, 4.4)}

  <text x="{va_x - 8:.1f}" y="116" text-anchor="end" font-size="12" font-weight="700" fill="{ROSE}">TCĐ: x = −1</text>
  <text x="678" y="184" text-anchor="middle" font-size="12" font-weight="700" fill="{AMBER}">TCX: y = x + 1</text>
  <text x="{ex_min[0] + 10:.1f}" y="{ex_min[1] + 16:.1f}" font-size="12" font-weight="700" fill="{EMERALD}">CT</text>
  <text x="{ex_max[0] - 24:.1f}" y="{ex_max[1] - 8:.1f}" font-size="12" font-weight="700" fill="{ROSE}">CĐ</text>
  <text x="562" y="335" text-anchor="middle" font-size="12" font-weight="700" fill="{INDIGO}">TCX y = ax + b: lim(x→±∞)[f(x) − (ax + b)] = 0</text>
'''
    return wrap_svg(
        12,
        "KHẢO SÁT HÀM SỐ — CỰC TRỊ HÀM BẬC BA & TIỆM CẬN XIÊN",
        body,
        "Đổi dấu y': (+)→(−) là Cực đại; (−)→(+) là Cực tiểu  |  Kết luận đơn điệu dùng chữ 'và' (KHÔNG dùng ∪)",
    )


def diag_math_12_topic_2() -> str:
    """Tích phân & Ứng dụng: Left = Area under curve S = ∫ f(x)dx | Right = Solid of revolution around Ox."""
    # Left plot: y = 1.6 + 0.55*sin(1.2*x) + 0.18*x on [0.6, 3.8]
    ox1, oy1, sx1, sy1 = 68.0, 294.0, 66.0, 56.0

    def mp1(x: float, y: float) -> Tuple[float, float]:
        return (ox1 + x * sx1, oy1 - y * sy1)

    fn1 = lambda x: 1.7 + 0.52 * math.sin(1.35 * x - 0.5) + 0.16 * x
    c1 = curve_path(fn1, 0.25, 4.15, mp1, 100)
    a1 = area_path(fn1, 0.8, 3.6, 0.0, mp1, 80)
    # Highlighted thin Riemann strip around x = 2.15, dx = 0.28
    rx0, rx1 = 2.05, 2.33
    strip_tl = mp1(rx0, fn1(2.19))
    strip_br = mp1(rx1, 0.0)
    pa_x, pb_x = mp1(0.8, 0)[0], mp1(3.6, 0)[0]

    # Right plot: Solid of revolution around Ox! Axis oy2=200, x in [0.6, 3.6] mapped to [452, 682]
    ox2, oy2, sx2, sy2 = 414.0, 200.0, 74.0, 54.0

    def mp2(x: float, y: float) -> Tuple[float, float]:
        return (ox2 + x * sx2, oy2 - y * sy2)

    fn2 = lambda x: 0.72 + 0.24 * x + 0.22 * math.sin(1.6 * x)
    top_c = curve_path(fn2, 0.7, 3.6, mp2, 90)
    bot_c = curve_path(lambda x: -fn2(x), 0.7, 3.6, mp2, 90)
    # Filled solid silhouette
    top_pts = [mp2(0.7 + 2.9 * i / 60, fn2(0.7 + 2.9 * i / 60)) for i in range(61)]
    bot_pts = [mp2(3.6 - 2.9 * i / 60, -fn2(3.6 - 2.9 * i / 60)) for i in range(61)]
    solid_poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in top_pts + bot_pts)

    # Elliptical cross-sections at a=0.7, mid=2.15, b=3.6
    xa, ra = mp2(0.7, 0)[0], fn2(0.7) * sy2
    xm, rm = mp2(2.15, 0)[0], fn2(2.15) * sy2
    xb, rb = mp2(3.6, 0)[0], fn2(3.6) * sy2

    body = f'''
  <!-- Left Card: Definite Integral Area Under Curve -->
  <rect x="24" y="54" width="348" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="198" y="75" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">Diện tích hình phẳng S = ∫ₐᵇ |f(x)| dx</text>
  {axes_2d(ox1, oy1, 44, 354, 96, 318)}

  <!-- Shaded area S -->
  <path d="{a1}" fill="url(#grad-blue)" stroke="none"/>
  <!-- Bounds x=a, x=b -->
  <line x1="{pa_x:.1f}" y1="{mp1(0.8, fn1(0.8))[1]:.1f}" x2="{pa_x:.1f}" y2="{oy1:.1f}" stroke="{BLUE}" stroke-width="2" stroke-dasharray="5 3"/>
  <line x1="{pb_x:.1f}" y1="{mp1(3.6, fn1(3.6))[1]:.1f}" x2="{pb_x:.1f}" y2="{oy1:.1f}" stroke="{BLUE}" stroke-width="2" stroke-dasharray="5 3"/>

  <!-- Representative Riemann slice dx -->
  <rect x="{strip_tl[0]:.1f}" y="{strip_tl[1]:.1f}" width="{strip_br[0] - strip_tl[0]:.1f}" height="{oy1 - strip_tl[1]:.1f}" fill="#FEF3C7" fill-opacity="0.88" stroke="{AMBER}" stroke-width="2"/>
  <text x="{(strip_tl[0] + strip_br[0]) / 2:.1f}" y="{oy1 + 17:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{AMBER}">dx</text>
  <text x="{strip_br[0] + 6:.1f}" y="{(strip_tl[1] + oy1) / 2:.1f}" font-size="12" font-weight="700" fill="{AMBER}">f(x)</text>

  <!-- Curve -->
  <path d="{c1}" fill="none" stroke="{BLUE}" stroke-width="3.2"/>
  <text x="{pa_x:.1f}" y="{oy1 + 17:.1f}" text-anchor="middle" font-size="12.5" font-weight="700" fill="{BLUE}">a</text>
  <text x="{pb_x:.1f}" y="{oy1 + 17:.1f}" text-anchor="middle" font-size="12.5" font-weight="700" fill="{BLUE}">b</text>
  <text x="150" y="236" text-anchor="middle" font-size="14" font-weight="700" fill="{NAVY}">S</text>
  <text x="290" y="128" font-size="12.5" font-weight="700" fill="{BLUE}">y = f(x)</text>
  <text x="198" y="335" text-anchor="middle" font-size="12" font-weight="700" fill="{INDIGO}">Newton–Leibniz: ∫ₐᵇ f(x)dx = F(b) − F(a)</text>

  <!-- Right Card: Solid of Revolution Around Ox -->
  <rect x="388" y="54" width="348" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="562" y="75" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">Khối tròn xoay quanh Ox: V = π ∫ₐᵇ [f(x)]² dx</text>

  <!-- Solid body silhouette -->
  <polygon points="{solid_poly}" fill="url(#grad-indigo)" stroke="none"/>
  <!-- Left end ellipse (back cap) -->
  <ellipse cx="{xa:.1f}" cy="{oy2:.1f}" rx="12" ry="{ra:.1f}" fill="#EEF2FF" fill-opacity="0.7" stroke="{INDIGO}" stroke-width="2"/>
  <!-- Central cross-section disk S(x) = pi f(x)^2 -->
  <ellipse cx="{xm:.1f}" cy="{oy2:.1f}" rx="16" ry="{rm:.1f}" fill="#A7F3D0" fill-opacity="0.75" stroke="{EMERALD}" stroke-width="2.4"/>
  <!-- Right end ellipse (front cap) -->
  <ellipse cx="{xb:.1f}" cy="{oy2:.1f}" rx="18" ry="{rb:.1f}" fill="#DBEAFE" fill-opacity="0.65" stroke="{BLUE}" stroke-width="2.2"/>

  <!-- Axis Ox through solid -->
  <line x1="408" y1="{oy2:.1f}" x2="722" y2="{oy2:.1f}" stroke="{SLATE_600}" stroke-width="1.8" marker-end="url(#arr-slate)"/>
  <text x="720" y="{oy2 + 18:.1f}" text-anchor="end" font-size="12.5" font-weight="700" font-style="italic" fill="{SLATE_700}">x</text>

  <!-- Upper & Lower profile curves -->
  <path d="{top_c}" fill="none" stroke="{INDIGO}" stroke-width="2.8"/>
  <path d="{bot_c}" fill="none" stroke="{INDIGO}" stroke-width="2.2" stroke-dasharray="5 3"/>

  <!-- Disk radius R = f(x) -->
  <line x1="{xm:.1f}" y1="{oy2:.1f}" x2="{xm:.1f}" y2="{oy2 - rm:.1f}" stroke="{ROSE}" stroke-width="2.6"/>
  {dot(xm, oy2, ROSE, 4.0)}{dot(xm, oy2 - rm, ROSE, 4.2)}
  <text x="{xm + 8:.1f}" y="{oy2 - rm / 2 + 4:.1f}" font-size="12" font-weight="700" fill="{ROSE}">R=f(x)</text>

  <!-- Rotation arrow around Ox -->
  <path d="M 426 176 A 14 26 0 1 0 426 224" fill="none" stroke="{AMBER}" stroke-width="2.2" marker-end="url(#arr-amber)"/>
  <text x="424" y="162" text-anchor="middle" font-size="12" font-weight="700" fill="{AMBER}">Quay Ox</text>

  <text x="{xa:.1f}" y="{oy2 + ra + 18:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{SLATE_700}">a</text>
  <text x="{xb:.1f}" y="{oy2 + rb + 18:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{SLATE_700}">b</text>
  <text x="562" y="335" text-anchor="middle" font-size="12" font-weight="700" fill="{EMERALD}">Thiết diện tròn: S(x) = π·[f(x)]²  (Nhớ nhân π!)</text>
'''
    return wrap_svg(
        12,
        "NGUYÊN HÀM, TÍCH PHÂN — DIỆN TÍCH HÌNH PHẲNG & KHỐI TRÒN XOAY",
        body,
        "S = ∫ₐᵇ |f(x) − g(x)| dx  |  V_tròn xoay = π ∫ₐᵇ [f(x)]² dx  |  Quãng đường: s = ∫ v(t) dt",
    )


def diag_math_12_topic_3() -> str:
    """Không gian Oxyz: Left = Coordinate frame Oxyz + M(x;y;z) | Right = Parallelepiped rule AC' = AB + AD + AA'."""
    # Exact cabinet 3D projection: p(x, y, z) = (ox - 0.56*x + y, oy + 0.44*x - z)
    def proj(x: float, y: float, z: float, ox: float, oy: float, sc: float = 1.0) -> Tuple[float, float]:
        return (ox + (-0.58 * x + y) * sc, oy + (0.42 * x - z) * sc)

    # Left: Oxyz origin at (166, 224), scale 28
    o1x, o1y, s1 = 166.0, 224.0, 28.0
    O1 = proj(0, 0, 0, o1x, o1y, s1)
    X_end = proj(4.2, 0, 0, o1x, o1y, s1)
    Y_end = proj(0, 6.2, 0, o1x, o1y, s1)
    Z_end = proj(0, 0, 4.6, o1x, o1y, s1)
    # Basis vectors i, j, k (length 1.45)
    vi = proj(1.55, 0, 0, o1x, o1y, s1)
    vj = proj(0, 1.65, 0, o1x, o1y, s1)
    vk = proj(0, 0, 1.55, o1x, o1y, s1)
    # Point M(2.6, 4.0, 3.0)
    mx, my, mz = 2.6, 4.0, 3.0
    Mx_pt = proj(mx, 0, 0, o1x, o1y, s1)
    My_pt = proj(0, my, 0, o1x, o1y, s1)
    Mz_pt = proj(0, 0, mz, o1x, o1y, s1)
    H_pt = proj(mx, my, 0, o1x, o1y, s1)
    M_pt = proj(mx, my, mz, o1x, o1y, s1)

    # Right: Parallelepiped ABCD.A'B'C'D' with origin A at (472, 266), edge vectors u=(0,126), v=(-52,44), w=(26,-116)
    # Actually let's use clean tilted prism so ALL 3 edges & diagonal AC' pop vividly!
    A = (474.0, 250.0)
    # AB -> front-left-down, AD -> right, AA' -> up-right slightly slanted
    vAB = (-48.0, 46.0)
    vAD = (146.0, 0.0)
    vAA = (34.0, -116.0)

    def add2(p: Tuple[float, float], q: Tuple[float, float]) -> Tuple[float, float]:
        return (p[0] + q[0], p[1] + q[1])

    B = add2(A, vAB)
    D = add2(A, vAD)
    C = add2(B, vAD)
    Ap = add2(A, vAA)
    Bp = add2(B, vAA)
    Dp = add2(D, vAA)
    Cp = add2(C, vAA)

    body = f'''
  <!-- Left Panel: Oxyz System & Point M(x; y; z) -->
  <rect x="24" y="54" width="348" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="198" y="75" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">Hệ trục tọa độ Oxyz &amp; Hình chiếu điểm M</text>

  <!-- Projection box dashed lines -->
  <line x1="{Mx_pt[0]:.1f}" y1="{Mx_pt[1]:.1f}" x2="{H_pt[0]:.1f}" y2="{H_pt[1]:.1f}" stroke="{SLATE_400}" stroke-width="1.5" stroke-dasharray="4 3"/>
  <line x1="{My_pt[0]:.1f}" y1="{My_pt[1]:.1f}" x2="{H_pt[0]:.1f}" y2="{H_pt[1]:.1f}" stroke="{SLATE_400}" stroke-width="1.5" stroke-dasharray="4 3"/>
  <line x1="{H_pt[0]:.1f}" y1="{H_pt[1]:.1f}" x2="{M_pt[0]:.1f}" y2="{M_pt[1]:.1f}" stroke="{INDIGO}" stroke-width="1.7" stroke-dasharray="4 3"/>
  <line x1="{Mz_pt[0]:.1f}" y1="{Mz_pt[1]:.1f}" x2="{M_pt[0]:.1f}" y2="{M_pt[1]:.1f}" stroke="{SLATE_400}" stroke-width="1.5" stroke-dasharray="4 3"/>

  <!-- Axes Ox, Oy, Oz -->
  {arrow(O1[0], O1[1], X_end[0], X_end[1], SLATE_600, "arr-slate", 1.8)}
  {arrow(O1[0], O1[1], Y_end[0], Y_end[1], SLATE_600, "arr-slate", 1.8)}
  {arrow(O1[0], O1[1], Z_end[0], Z_end[1], SLATE_600, "arr-slate", 1.8)}

  <!-- Unit basis vectors i, j, k -->
  {arrow(O1[0], O1[1], vi[0], vi[1], ROSE, "arr-rose", 3.0)}
  {arrow(O1[0], O1[1], vj[0], vj[1], EMERALD, "arr-emerald", 3.0)}
  {arrow(O1[0], O1[1], vk[0], vk[1], BLUE, "arr-blue", 3.0)}

  <!-- Position vector OM -->
  {arrow(O1[0], O1[1], M_pt[0], M_pt[1], INDIGO, "arr-indigo", 2.6)}
  {dot(M_pt[0], M_pt[1], INDIGO, 5.4)}{dot(H_pt[0], H_pt[1], SLATE_600, 4.0)}

  <!-- Labels -->
  <text x="{X_end[0] - 10:.1f}" y="{X_end[1] + 12:.1f}" font-size="13" font-weight="700" font-style="italic" fill="{SLATE_700}">x</text>
  <text x="{Y_end[0] + 6:.1f}" y="{Y_end[1] + 5:.1f}" font-size="13" font-weight="700" font-style="italic" fill="{SLATE_700}">y</text>
  <text x="{Z_end[0] + 10:.1f}" y="{Z_end[1] + 8:.1f}" font-size="13" font-weight="700" font-style="italic" fill="{SLATE_700}">z</text>
  <text x="{O1[0] - 15:.1f}" y="{O1[1] - 4:.1f}" font-size="12.5" font-weight="700" fill="{NAVY}">O</text>
  <text x="{vi[0] - 14:.1f}" y="{vi[1] - 2:.1f}" font-size="12.5" font-weight="700" fill="{ROSE}">i→</text>
  <text x="{vj[0] - 4:.1f}" y="{vj[1] - 8:.1f}" font-size="12.5" font-weight="700" fill="{EMERALD}">j→</text>
  <text x="{vk[0] - 18:.1f}" y="{vk[1] + 4:.1f}" font-size="12.5" font-weight="700" fill="{BLUE}">k→</text>
  <text x="{M_pt[0] + 8:.1f}" y="{M_pt[1] - 6:.1f}" font-size="12.5" font-weight="700" fill="{INDIGO}">M(x; y; z)</text>
  <text x="{H_pt[0] + 8:.1f}" y="{H_pt[1] + 14:.1f}" font-size="12" font-weight="700" fill="{SLATE_600}">H(x; y; 0)</text>
  <text x="198" y="334" text-anchor="middle" font-size="12" font-weight="700" fill="{INDIGO}">OM→ = xi→ + yj→ + zk→  ·  (Oxy): z = 0</text>

  <!-- Right Panel: Parallelepiped Rule -->
  <rect x="388" y="54" width="348" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="562" y="75" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">Quy tắc Hình hộp: AB→ + AD→ + AA'→ = AC'→</text>

  <!-- Translucent front/top faces -->
  <polygon points="{Ap[0]},{Ap[1]} {Bp[0]},{Bp[1]} {Cp[0]},{Cp[1]} {Dp[0]},{Dp[1]}" fill="#EFF6FF" fill-opacity="0.55"/>
  <polygon points="{B[0]},{B[1]} {C[0]},{C[1]} {Cp[0]},{Cp[1]} {Bp[0]},{Bp[1]}" fill="#DBEAFE" fill-opacity="0.32"/>

  <!-- Back/hidden edges from A (drawn as colored vectors!) -->
  {arrow(A[0], A[1], B[0], B[1], BLUE, "arr-blue", 3.0)}
  {arrow(A[0], A[1], D[0], D[1], EMERALD, "arr-emerald", 3.0)}
  {arrow(A[0], A[1], Ap[0], Ap[1], AMBER, "arr-amber", 3.0)}

  <!-- Outer visible edges -->
  <line x1="{B[0]}" y1="{B[1]}" x2="{C[0]}" y2="{C[1]}" stroke="{NAVY}" stroke-width="2.2"/>
  <line x1="{D[0]}" y1="{D[1]}" x2="{C[0]}" y2="{C[1]}" stroke="{NAVY}" stroke-width="2.2"/>
  <line x1="{B[0]}" y1="{B[1]}" x2="{Bp[0]}" y2="{Bp[1]}" stroke="{NAVY}" stroke-width="2.2"/>
  <line x1="{C[0]}" y1="{C[1]}" x2="{Cp[0]}" y2="{Cp[1]}" stroke="{NAVY}" stroke-width="2.2"/>
  <line x1="{D[0]}" y1="{D[1]}" x2="{Dp[0]}" y2="{Dp[1]}" stroke="{NAVY}" stroke-width="2.2"/>
  <line x1="{Ap[0]}" y1="{Ap[1]}" x2="{Bp[0]}" y2="{Bp[1]}" stroke="{NAVY}" stroke-width="2.2"/>
  <line x1="{Bp[0]}" y1="{Bp[1]}" x2="{Cp[0]}" y2="{Cp[1]}" stroke="{NAVY}" stroke-width="2.2"/>
  <line x1="{Cp[0]}" y1="{Cp[1]}" x2="{Dp[0]}" y2="{Dp[1]}" stroke="{NAVY}" stroke-width="2.2"/>
  <line x1="{Dp[0]}" y1="{Dp[1]}" x2="{Ap[0]}" y2="{Ap[1]}" stroke="{NAVY}" stroke-width="2.2"/>

  <!-- Body diagonal vector AC' -->
  {arrow(A[0], A[1], Cp[0], Cp[1], ROSE, "arr-rose", 3.5)}

  {dot(A[0], A[1], NAVY, 4.8)}{dot(Cp[0], Cp[1], ROSE, 5.2)}
  <text x="{A[0] - 16}" y="{A[1] - 4}" font-size="13" font-weight="700" fill="{NAVY}">A</text>
  <text x="{B[0] - 14}" y="{B[1] + 10}" font-size="13" font-weight="700" fill="{BLUE}">B</text>
  <text x="{C[0] + 10}" y="{C[1] + 10}" font-size="13" font-weight="700" fill="{NAVY}">C</text>
  <text x="{D[0] + 10}" y="{D[1] + 5}" font-size="13" font-weight="700" fill="{EMERALD}">D</text>
  <text x="{Ap[0] - 8}" y="{Ap[1] - 10}" font-size="13" font-weight="700" fill="{AMBER}">A'</text>
  <text x="{Bp[0] - 16}" y="{Bp[1] - 4}" font-size="13" font-weight="700" fill="{NAVY}">B'</text>
  <text x="{Cp[0] + 10}" y="{Cp[1] - 2}" font-size="13" font-weight="700" fill="{ROSE}">C'</text>
  <text x="{Dp[0] + 10}" y="{Dp[1] - 4}" font-size="13" font-weight="700" fill="{NAVY}">D'</text>

  <text x="536" y="210" font-size="12.5" font-weight="700" fill="{ROSE}">AC'→</text>
  <text x="562" y="334" text-anchor="middle" font-size="12" font-weight="700" fill="{NAVY}">[u→, v→] ⊥ u→, v→  ·  S_△ = ½|[AB→, AC→]|</text>
'''
    return wrap_svg(
        12,
        "VECTƠ, QUY TẮC HÌNH HỘP & HỆ TRỤC TỌA ĐỘ KHÔNG GIAN Oxyz",
        body,
        "AB→ = (x_B−x_A; y_B−y_A; z_B−z_A)  |  u→·v→ = u₁v₁+u₂v₂+u₃v₃  |  Trọng tâm G = (A + B + C)/3",
    )


def diag_math_12_topic_4() -> str:
    """Phương pháp tọa độ Oxyz: Left = Plane normal n & distance d(M,(P)) | Right = Sphere-Plane intersection R²=d²+r²."""
    # Left panel: Plane (P) parallelogram
    P_poly = "44,244 134,192 346,192 256,244"
    # Normal vector n from (142, 222) straight up to (142, 134)
    nx0, ny0, nx1, ny1 = 136.0, 224.0, 136.0, 132.0
    # External point M(246, 114) dropping perpendicular to H(246, 224) on (P)
    mx, my, hx, hy = 246.0, 118.0, 246.0, 224.0

    # Right panel: Sphere (S) center I(564, 186), R=94
    Ix, Iy, R = 564.0, 186.0, 92.0
    # Horizontal cutting plane at d = 48 below center => H=(564, 234), chord half-width r = sqrt(92^2 - 48^2) = 78.48
    d_h = 48.0
    Hy = Iy + d_h
    r_c = math.sqrt(R * R - d_h * d_h)
    # Plane sheet around intersection circle
    pl_poly = f"422,{Hy + 22:.1f} 466,{Hy - 22:.1f} 704,{Hy - 22:.1f} 660,{Hy + 22:.1f}"
    # Right rim point M on intersection circle: (Ix + r_c, Hy)
    Mx_s, My_s = Ix + r_c, Hy

    body = f'''
  <!-- Left Panel: Plane Normal & Point-Plane Distance -->
  <rect x="24" y="54" width="348" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="198" y="75" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">Mặt phẳng (P), VTPT n→ &amp; Khoảng cách d(M, (P))</text>

  <!-- Plane (P) -->
  <polygon points="{P_poly}" fill="#DBEAFE" fill-opacity="0.72" stroke="{BLUE}" stroke-width="2.4"/>
  <text x="72" y="236" font-size="13" font-weight="700" fill="{BLUE}">(P)</text>

  <!-- Normal vector n -->
  {arrow(nx0, ny0, nx1, ny1, INDIGO, "arr-indigo", 3.2)}
  {right_angle_mark(nx0, ny0, nx1, ny1, nx0 + 40, ny0, 10, INDIGO, 1.6)}
  <text x="{nx1 - 8:.1f}" y="{ny1 + 16:.1f}" text-anchor="end" font-size="12.5" font-weight="700" fill="{INDIGO}">n→ = (A; B; C)</text>

  <!-- Distance MH -->
  <line x1="{mx:.1f}" y1="{my:.1f}" x2="{hx:.1f}" y2="{hy:.1f}" stroke="{ROSE}" stroke-width="2.6" stroke-dasharray="6 3"/>
  {right_angle_mark(hx, hy, mx, my, hx - 40, hy, 10, ROSE, 1.6)}
  {dot(mx, my, ROSE, 5.4)}{dot(hx, hy, ROSE, 4.2)}{dot(nx0, ny0, INDIGO, 4.2)}
  <text x="{mx + 10:.1f}" y="{my + 4:.1f}" font-size="12.5" font-weight="700" fill="{ROSE}">M(x₀; y₀; z₀)</text>
  <text x="{hx + 10:.1f}" y="{hy + 6:.1f}" font-size="12.5" font-weight="700" fill="{ROSE}">H</text>
  <text x="{mx + 10:.1f}" y="{(my + hy) / 2 + 4:.1f}" font-size="12.5" font-weight="700" fill="{ROSE}">d(M, (P))</text>

  <rect x="40" y="264" width="316" height="68" rx="8" fill="{SLATE_50}" stroke="{SLATE_200}"/>
  <text x="198" y="286" text-anchor="middle" font-size="12.5" font-weight="700" fill="{BLUE}">(P): Ax + By + Cz + D = 0</text>
  <text x="198" y="314" text-anchor="middle" font-size="12.5" font-weight="700" fill="{ROSE}">d(M, (P)) = |Ax₀ + By₀ + Cz₀ + D| / √(A²+B²+C²)</text>

  <!-- Right Panel: Sphere-Plane Intersection -->
  <rect x="388" y="54" width="348" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="562" y="75" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">Giao tuyến Mặt cầu (S) &amp; Mặt phẳng (P)</text>

  <!-- Cutting plane sheet -->
  <polygon points="{pl_poly}" fill="#ECFDF5" fill-opacity="0.7" stroke="{EMERALD}" stroke-width="1.8"/>
  <!-- Sphere body -->
  <circle cx="{Ix:.1f}" cy="{Iy:.1f}" r="{R:.1f}" fill="url(#grad-sphere)" stroke="{BLUE}" stroke-width="2.6"/>
  <!-- Equator hint (dashed ellipse) -->
  <ellipse cx="{Ix:.1f}" cy="{Iy:.1f}" rx="{R:.1f}" ry="20" fill="none" stroke="{BLUE}" stroke-width="1.3" stroke-dasharray="5 4" opacity="0.55"/>

  <!-- Intersection circle (C) -->
  <ellipse cx="{Ix:.1f}" cy="{Hy:.1f}" rx="{r_c:.1f}" ry="18" fill="#A7F3D0" fill-opacity="0.58" stroke="{EMERALD}" stroke-width="2.6"/>

  <!-- Right triangle IHM -->
  <line x1="{Ix:.1f}" y1="{Iy:.1f}" x2="{Ix:.1f}" y2="{Hy:.1f}" stroke="{ROSE}" stroke-width="2.6"/>
  <line x1="{Ix:.1f}" y1="{Hy:.1f}" x2="{Mx_s:.1f}" y2="{My_s:.1f}" stroke="{EMERALD}" stroke-width="2.8"/>
  <line x1="{Ix:.1f}" y1="{Iy:.1f}" x2="{Mx_s:.1f}" y2="{My_s:.1f}" stroke="{BLUE}" stroke-width="2.8"/>
  {right_angle_mark(Ix, Hy, Ix, Iy, Mx_s, My_s, 10, ROSE, 1.6)}

  {dot(Ix, Iy, NAVY, 5.0)}{dot(Ix, Hy, EMERALD, 4.4)}{dot(Mx_s, My_s, BLUE, 4.6)}
  <text x="{Ix - 14:.1f}" y="{Iy - 4:.1f}" text-anchor="end" font-size="12.5" font-weight="700" fill="{NAVY}">I(a; b; c)</text>
  <text x="{Ix - 10:.1f}" y="{(Iy + Hy) / 2 + 4:.1f}" text-anchor="end" font-size="12.5" font-weight="700" fill="{ROSE}">d</text>
  <text x="{Ix - 12:.1f}" y="{Hy + 16:.1f}" text-anchor="end" font-size="12" font-weight="700" fill="{EMERALD}">H</text>
  <text x="{(Ix + Mx_s) / 2:.1f}" y="{Hy + 15:.1f}" text-anchor="middle" font-size="12.5" font-weight="700" fill="{EMERALD}">r</text>
  <text x="{(Ix + Mx_s) / 2 + 12:.1f}" y="{(Iy + My_s) / 2 - 6:.1f}" font-size="12.5" font-weight="700" fill="{BLUE}">R</text>
  <text x="676" y="{Hy + 18:.1f}" font-size="12.5" font-weight="700" fill="{EMERALD}">(P)</text>

  {pill(562, 324, "d < R ⇒ Cắt theo đường tròn: r = √(R² − d²)", 306, 26, "#ECFDF5", EMERALD, "#A7F3D0", 12.5)}
'''
    return wrap_svg(
        12,
        "MẶT PHẲNG, ĐƯỜNG THẲNG & MẶT CẦU TRONG KHÔNG GIAN Oxyz",
        body,
        "Góc (d,(P)): sin φ = |u→·n→|/(|u→||n→|)  |  (S): (x−a)²+(y−b)²+(z−c)² = R²  |  Tiếp xúc ⇔ d = R",
    )


def diag_math_12_topic_5() -> str:
    """Mức độ phân tán: Narrow vs Wide distribution curves sharing exact same mean x̄ = 25."""
    # Plot x in [0, 50] mapped to px in [62, 472] => sx = 8.2 px/unit; base oy = 290
    ox, oy, sx = 62.0, 290.0, 8.2

    def mp(x: float, y: float) -> Tuple[float, float]:
        return (ox + x * sx, oy - y)

    mu = 25.0
    s_narrow, s_wide = 4.2, 10.0
    fn_n = lambda x: 180.0 * math.exp(-0.5 * ((x - mu) / s_narrow) ** 2)
    fn_w = lambda x: 76.0 * math.exp(-0.5 * ((x - mu) / s_wide) ** 2)

    p_n = curve_path(fn_n, 4.0, 46.0, mp, 130)
    a_n = area_path(fn_n, mu - s_narrow, mu + s_narrow, 0.0, mp, 60)
    p_w = curve_path(fn_w, 0.5, 49.5, mp, 130)
    a_w = area_path(fn_w, 0.5, 49.5, 0.0, mp, 90)

    xm = mp(mu, 0)[0]
    xn1, xn2 = mp(mu - s_narrow, 0)[0], mp(mu + s_narrow, 0)[0]
    xw1, xw2 = mp(mu - s_wide, 0)[0], mp(mu + s_wide, 0)[0]

    ticks = []
    for xv in (5, 15, 25, 35, 45):
        px = mp(xv, 0)[0]
        ticks.append(f'<line x1="{px:.1f}" y1="{oy - 4}" x2="{px:.1f}" y2="{oy + 4}" stroke="{SLATE_500}" stroke-width="1.4"/>')
        ticks.append(f'<text x="{px:.1f}" y="{oy + 18}" text-anchor="middle" font-size="12" font-weight="700" fill="{SLATE_700}">{xv}</text>')

    body = f'''
  <!-- Main Comparison Plot -->
  <rect x="24" y="54" width="468" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="258" y="75" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">So sánh 2 mẫu cùng trung bình x̄ = 25 nhưng khác độ lệch chuẩn s</text>

  <!-- Wide distribution fill & curve -->
  <path d="{a_w}" fill="{ROSE}" fill-opacity="0.12"/>
  <path d="{p_w}" fill="none" stroke="{ROSE}" stroke-width="3" stroke-dasharray="7 4"/>

  <!-- Narrow distribution ±s band & curve -->
  <path d="{a_n}" fill="url(#grad-emerald)"/>
  <path d="{p_n}" fill="none" stroke="{EMERALD}" stroke-width="3.4"/>

  <!-- Mean vertical line -->
  <line x1="{xm:.1f}" y1="92" x2="{xm:.1f}" y2="{oy:.1f}" stroke="{NAVY}" stroke-width="2" stroke-dasharray="5 3"/>
  <text x="{xm + 8:.1f}" y="106" font-size="12.5" font-weight="700" fill="{NAVY}">x̄ = 25</text>

  <!-- Spread arrows for narrow s1 and wide s2 -->
  <line x1="{xn1:.1f}" y1="184" x2="{xn2:.1f}" y2="184" stroke="{EMERALD}" stroke-width="2.2"/>
  <text x="{xn2 + 8:.1f}" y="188" font-size="12" font-weight="700" fill="{EMERALD}">±s₁ (nhỏ · ổn định)</text>

  <line x1="{xw1:.1f}" y1="242" x2="{xw2:.1f}" y2="242" stroke="{ROSE}" stroke-width="2.2"/>
  <text x="{xw2 + 8:.1f}" y="246" font-size="12" font-weight="700" fill="{ROSE}">±s₂ (lớn · phân tán)</text>

  <!-- Axis -->
  {axes_2d(ox, oy, 44, 480, 92, 306, "x", "Tần số", "")}
  {"".join(ticks)}

  <!-- Legend badges -->
  {pill(152, 326, "— Mẫu A: s₁ nhỏ (đồng đều)", 202, 22, "#ECFDF5", EMERALD, "#A7F3D0", 12)}
  {pill(372, 326, "- - Mẫu B: s₂ lớn (biến động)", 206, 22, "#FFF1F2", ROSE, "#FECDD3", 12)}

  <!-- Right Panel: 4 Dispersion Metrics -->
  <rect x="506" y="54" width="230" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="621" y="76" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">4 Số đặc trưng Phân tán</text>

  <rect x="520" y="90" width="202" height="52" rx="8" fill="#EFF6FF" stroke="#BFDBFE"/>
  <text x="621" y="110" text-anchor="middle" font-size="12" font-weight="700" fill="{BLUE}">1. Khoảng biến thiên R</text>
  <text x="621" y="131" text-anchor="middle" font-size="12.5" font-weight="700" fill="{NAVY}">R = u_(k+1) − u₁</text>

  <rect x="520" y="150" width="202" height="52" rx="8" fill="#EEF2FF" stroke="#C7D2FE"/>
  <text x="621" y="170" text-anchor="middle" font-size="12" font-weight="700" fill="{INDIGO}">2. Khoảng tứ phân vị ΔQ</text>
  <text x="621" y="191" text-anchor="middle" font-size="12.5" font-weight="700" fill="{NAVY}">ΔQ = Q₃ − Q₁  (ít nhiễu)</text>

  <rect x="520" y="210" width="202" height="58" rx="8" fill="#ECFDF5" stroke="#A7F3D0"/>
  <text x="621" y="230" text-anchor="middle" font-size="12" font-weight="700" fill="{EMERALD}">3. Phương sai s²</text>
  <text x="621" y="253" text-anchor="middle" font-size="12" font-weight="700" fill="{NAVY}">s² = (1/n)Σ mᵢcᵢ² − x̄²</text>

  <rect x="520" y="276" width="202" height="56" rx="8" fill="#FFF1F2" stroke="#FECDD3"/>
  <text x="621" y="296" text-anchor="middle" font-size="12" font-weight="700" fill="{ROSE}">4. Độ lệch chuẩn s</text>
  <text x="621" y="319" text-anchor="middle" font-size="12.5" font-weight="700" fill="{NAVY}">s = √s²  (cùng đơn vị)</text>
'''
    return wrap_svg(
        12,
        "MỨC ĐỘ PHÂN TÁN MẪU SỐ LIỆU GHÉP NHÓM — SO SÁNH ĐỘ LỆCH CHUẨN",
        body,
        "Khoảng biến thiên R = u_(k+1) − u₁ (hiệu 2 đầu mút)  |  Độ lệch chuẩn s nhỏ ⇒ mẫu ổn định hơn",
    )


def diag_math_12_topic_6() -> str:
    """Xác suất có điều kiện & Công thức Bayes: Exact 2-layer factory tree."""
    # Exact curriculum example: D1=0.6 (L|D1=0.02, Lbar|D1=0.98), D2=0.4 (L|D2=0.05, Lbar|D2=0.95)
    rx, ry = 60, 198
    l1 = [
        (170, 134, "D₁", "P(D₁)=0,6", BLUE, False),
        (170, 262, "D₂", "P(D₂)=0,4", ROSE, True),
    ]
    l2 = [
        (312, 98, "L", "0,02", "0,6×0,02 = 0,012", AMBER, False),
        (312, 166, "L̄", "0,98", "0,6×0,98 = 0,588", SLATE_500, False),
        (312, 230, "L", "0,05", "0,4×0,05 = 0,020", ROSE, True),
        (312, 298, "L̄", "0,95", "0,4×0,95 = 0,380", SLATE_500, False),
    ]
    tree_svg = []
    for i, (x1, y1, nm1, p1, col1, is_hi1) in enumerate(l1):
        sw1 = 3.2 if is_hi1 else 2.2
        tree_svg.append(f'<line x1="{rx}" y1="{ry}" x2="{x1}" y2="{y1}" stroke="{col1}" stroke-width="{sw1}"/>')
        ly1 = (ry + y1) / 2 - 10 if i == 0 else (ry + y1) / 2 + 20
        tree_svg.append(f'<text x="{(rx + x1) / 2 - 4:.1f}" y="{ly1:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{col1}">{p1}</text>')
        for j in range(2):
            x2, y2, nm2, p2, prod, col2, is_hi2 = l2[i * 2 + j]
            sw2 = 3.2 if is_hi2 else 2.0
            tree_svg.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col2}" stroke-width="{sw2}"/>')
            ly2 = (y1 + y2) / 2 - 6 if j == 0 else (y1 + y2) / 2 + 16
            tree_svg.append(f'<text x="{(x1 + x2) / 2 + 2:.1f}" y="{ly2:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{col2}">{p2}</text>')
            bg2 = "#FFE4E6" if is_hi2 else ("#FEF3C7" if nm2 == "L" else "#F8FAFC")
            tree_svg.append(f'<circle cx="{x2}" cy="{y2}" r="14" fill="{bg2}" stroke="{col2}" stroke-width="2.2"/>')
            tree_svg.append(f'<text x="{x2}" y="{y2 + 4}" text-anchor="middle" font-size="12.5" font-weight="700" fill="{col2}">{nm2}</text>')
            tree_svg.append(f'<text x="{x2 + 22}" y="{y2 + 4}" font-size="12" font-weight="700" fill="{col2}">{prod}</text>')
        bg1 = "#FFE4E6" if is_hi1 else "#EFF6FF"
        tree_svg.append(f'<circle cx="{x1}" cy="{y1}" r="17" fill="{bg1}" stroke="{col1}" stroke-width="2.5"/>')
        tree_svg.append(f'<text x="{x1}" y="{y1 + 5}" text-anchor="middle" font-size="13" font-weight="700" fill="{col1}">{nm1}</text>')
    tree_svg.append(dot(rx, ry, NAVY, 6.5))

    body = f'''
  <!-- Left Panel: 2-Layer Bayes Tree -->
  <rect x="24" y="54" width="444" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="246" y="75" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">Sơ đồ hình cây 2 tầng (Dây chuyền D₁, D₂ → Lỗi L)</text>
  {"".join(tree_svg)}
  <text x="246" y="334" text-anchor="middle" font-size="12" font-weight="700" fill="{SLATE_600}">Nhân dọc mỗi nhánh · Cộng 2 nhánh dẫn đến L (Lỗi)</text>

  <!-- Right Panel: Total Probability & Bayes Calculation -->
  <rect x="484" y="54" width="252" height="134" rx="10" fill="#FEF3C7" stroke="#FDE68A" stroke-width="1.5"/>
  <text x="610" y="76" text-anchor="middle" font-size="13" font-weight="700" fill="#B45309">1. XÁC SUẤT TOÀN PHẦN</text>
  <text x="610" y="102" text-anchor="middle" font-size="12" font-weight="700" fill="{NAVY}">P(L) = P(D₁)P(L|D₁) + P(D₂)P(L|D₂)</text>
  <text x="610" y="128" text-anchor="middle" font-size="12.5" font-weight="700" fill="{SLATE_700}">= 0,012 + 0,020</text>
  {pill(610, 162, "P(L) = 0,032  (3,2%)", 190, 26, "#FFFFFF", "#B45309", "#FCD34D", 13)}

  <rect x="484" y="198" width="252" height="146" rx="10" fill="#FFF1F2" stroke="#FECDD3" stroke-width="1.5"/>
  <text x="610" y="220" text-anchor="middle" font-size="13" font-weight="700" fill="{ROSE}">2. CÔNG THỨC BAYES</text>
  <text x="610" y="246" text-anchor="middle" font-size="12" font-weight="700" fill="{NAVY}">P(D₂ | L) = [P(D₂)·P(L|D₂)] / P(L)</text>
  <text x="610" y="272" text-anchor="middle" font-size="12.5" font-weight="700" fill="{SLATE_700}">= 0,020 / 0,032 = 5/8</text>
  {pill(610, 304, "P(D₂ | L) = 0,625  (62,5%)", 212, 26, "#FFFFFF", ROSE, "#FDA4AF", 13)}
  <text x="610" y="335" text-anchor="middle" font-size="12" font-weight="700" fill="{INDIGO}">Lưu ý: P(A|B) ≠ P(B|A)</text>
'''
    return wrap_svg(
        12,
        "XÁC SUẤT CÓ ĐIỀU KIỆN — XÁC SUẤT TOÀN PHẦN & CÔNG THỨC BAYES",
        body,
        "P(A|B) = P(AB)/P(B)  |  P(B) = P(A)P(B|A) + P(Ā)P(B|Ā)  |  Bayes: P(A|B) = P(A)P(B|A) / P(B)",
    )


def diag_math_12_elective_1() -> str:
    """Biến ngẫu nhiên rời rạc & Phân bố nhị thức B(n=8; p=0,5) PMF Bar Chart."""
    n, p = 8, 0.5
    probs = [math.comb(n, k) * (p ** k) * ((1 - p) ** (n - k)) for k in range(n + 1)]
    # Bar chart ox=64, oy=290, 9 bars across 405px -> step=45px, bar width=30px, max p=0.2734 -> height 172px (sy=630)
    ox, oy, step, bw, sy = 76.0, 290.0, 44.0, 30.0, 620.0
    bars_svg = []
    for k, pk in enumerate(probs):
        cx = ox + k * step + 14
        bh = pk * sy
        by = oy - bh
        is_peak = (k == 4)
        fill = INDIGO if is_peak else ("#60A5FA" if k in (3, 5) else "#BFDBFE")
        stroke = NAVY if is_peak else BLUE
        bars_svg.append(f'<rect x="{cx - bw / 2:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="4" fill="{fill}" stroke="{stroke}" stroke-width="1.6"/>')
        lbl = f"{pk * 100:.1f}%" if pk >= 0.01 else "0,4%"
        lbl = lbl.replace(".", ",")
        bars_svg.append(f'<text x="{cx:.1f}" y="{by - 6:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{stroke}">{lbl}</text>')
        bars_svg.append(f'<text x="{cx:.1f}" y="{oy + 18:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{SLATE_700}">{k}</text>')

    # E(X) = 4 vertical line at cx of k=4
    x_mean = ox + 4 * step + 14
    x_s1 = x_mean - math.sqrt(2) * step
    x_s2 = x_mean + math.sqrt(2) * step

    body = f'''
  <!-- Main Binomial PMF Bar Chart -->
  <rect x="24" y="54" width="468" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="258" y="75" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">Biểu đồ phân bố Nhị thức X ~ B(n = 8 ; p = 0,5)</text>

  {axes_2d(58, oy, 46, 480, 94, 306, "k", "P(X=k)", "")}
  {"".join(bars_svg)}

  <!-- E(X) = 4 dashed line -->
  <line x1="{x_mean:.1f}" y1="92" x2="{x_mean:.1f}" y2="{oy:.1f}" stroke="{ROSE}" stroke-width="2" stroke-dasharray="5 3"/>
  {pill(x_mean, 96, "E(X) = np = 4", 112, 22, "#FFE4E6", ROSE, "#FDA4AF", 12)}

  <!-- Spread ±σ bracket -->
  <line x1="{x_s1:.1f}" y1="324" x2="{x_s2:.1f}" y2="324" stroke="{EMERALD}" stroke-width="2.4"/>
  <line x1="{x_s1:.1f}" y1="318" x2="{x_s1:.1f}" y2="330" stroke="{EMERALD}" stroke-width="2.4"/>
  <line x1="{x_s2:.1f}" y1="318" x2="{x_s2:.1f}" y2="330" stroke="{EMERALD}" stroke-width="2.4"/>
  <text x="{x_mean:.1f}" y="338" text-anchor="middle" font-size="12" font-weight="700" fill="{EMERALD}">E(X) ± σ   (σ = √2 ≈ 1,41)</text>

  <!-- Right Panel: Formula Cards -->
  <rect x="506" y="54" width="230" height="140" rx="10" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.5"/>
  <text x="621" y="76" text-anchor="middle" font-size="13" font-weight="700" fill="{BLUE}">Biến ngẫu nhiên rời rạc X</text>
  <text x="621" y="102" text-anchor="middle" font-size="12.5" font-weight="700" fill="{NAVY}">• Tổng xác suất: Σ pᵢ = 1</text>
  <text x="621" y="128" text-anchor="middle" font-size="12.5" font-weight="700" fill="{ROSE}">• Kì vọng: E(X) = Σ xᵢ·pᵢ</text>
  <text x="621" y="154" text-anchor="middle" font-size="12" font-weight="700" fill="{INDIGO}">• Phương sai:</text>
  <text x="621" y="176" text-anchor="middle" font-size="12" font-weight="700" fill="{NAVY}">V(X) = Σ xᵢ²pᵢ − [E(X)]²</text>

  <rect x="506" y="204" width="230" height="140" rx="10" fill="#ECFDF5" stroke="#A7F3D0" stroke-width="1.5"/>
  <text x="621" y="226" text-anchor="middle" font-size="13" font-weight="700" fill="{EMERALD}">Phân bố Nhị thức B(n; p)</text>
  <text x="621" y="254" text-anchor="middle" font-size="12.5" font-weight="700" fill="{NAVY}">P(X = k) = Cₙᵏ · pᵏ · (1−p)ⁿ⁻ᵏ</text>
  <text x="621" y="284" text-anchor="middle" font-size="12.5" font-weight="700" fill="{ROSE}">E(X) = n · p  (= 4)</text>
  <text x="621" y="310" text-anchor="middle" font-size="12.5" font-weight="700" fill="{INDIGO}">V(X) = n·p·(1 − p)  (= 2)</text>
  <text x="621" y="334" text-anchor="middle" font-size="12" font-weight="700" fill="{EMERALD}">σ(X) = √V(X) ≈ 1,41</text>
'''
    return wrap_svg(
        12,
        "BIẾN NGẪU NHIÊN RỜI RẠC & PHÂN BỐ NHỊ THỨC B(n ; p)",
        body,
        "Phân bố nhị thức B(n; p): E(X) = np  |  V(X) = np(1 − p)  |  Tổng xác suất luôn bằng Σ pᵢ = 1",
    )


def diag_math_12_elective_2() -> str:
    """Toán tài chính: Simple Interest linear vs Compound Interest exponential growth (P=100tr, r=8%)."""
    # Plot n in [0, 15] -> px in [76, 466] (sx=26 px/year); Money in [0, 340] -> py in [296, 102] (sy=0.57 px/tr)
    ox, oy, sx, sy = 76.0, 296.0, 25.5, 0.58

    def mp(n: float, val: float) -> Tuple[float, float]:
        return (ox + n * sx, oy - val * sy)

    P, r = 100.0, 0.08
    fn_simple = lambda n: P * (1.0 + n * r)
    fn_comp = lambda n: P * ((1.0 + r) ** n)

    c_comp = curve_path(fn_comp, 0.0, 15.0, mp, 100)
    p_s0, p_s15 = mp(0, fn_simple(0)), mp(15, fn_simple(15))
    p_c15 = mp(15, fn_comp(15))

    # Shaded wedge between compound and simple
    top_pts = [mp(15.0 * i / 60, fn_comp(15.0 * i / 60)) for i in range(61)]
    bot_pts = [mp(15.0 - 15.0 * i / 60, fn_simple(15.0 - 15.0 * i / 60)) for i in range(61)]
    wedge = " ".join(f"{x:.1f},{y:.1f}" for x, y in top_pts + bot_pts)

    ticks = []
    for nv in (0, 5, 10, 15):
        px = mp(nv, 0)[0]
        ticks.append(f'<line x1="{px:.1f}" y1="{oy - 4}" x2="{px:.1f}" y2="{oy + 4}" stroke="{SLATE_500}" stroke-width="1.4"/>')
        ticks.append(f'<text x="{px:.1f}" y="{oy + 18}" text-anchor="middle" font-size="12" font-weight="700" fill="{SLATE_700}">{nv}</text>')
    for mv in (100, 200, 300):
        py = mp(0, mv)[1]
        ticks.append(f'<line x1="{ox - 4}" y1="{py:.1f}" x2="{ox + 4}" y2="{py:.1f}" stroke="{SLATE_500}" stroke-width="1.4"/>')
        ticks.append(f'<text x="{ox - 8}" y="{py + 4:.1f}" text-anchor="end" font-size="12" font-weight="700" fill="{SLATE_600}">{mv}</text>')

    p_c10, p_s10 = mp(10, fn_comp(10)), mp(10, fn_simple(10))

    body = f'''
  <!-- Main Growth Curve Panel -->
  <rect x="24" y="54" width="468" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="258" y="75" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">Tăng trưởng vốn P = 100 triệu (r = 8%/năm): Lãi đơn vs Lãi kép</text>

  <!-- Principal baseline P = 100 -->
  <line x1="{ox}" y1="{p_s0[1]:.1f}" x2="{p_s15[0]:.1f}" y2="{p_s0[1]:.1f}" stroke="{SLATE_300}" stroke-width="1.5" stroke-dasharray="4 3"/>
  <text x="346" y="{p_s0[1] + 16:.1f}" font-size="12" font-weight="600" fill="{SLATE_500}">Vốn gốc P = 100 tr</text>

  <!-- Compound advantage shaded wedge -->
  <polygon points="{wedge}" fill="url(#grad-emerald)" stroke="none"/>

  {axes_2d(ox, oy, 52, 482, 92, 314, "n", "Triệu đ", "")}
  {"".join(ticks)}

  <!-- Simple Interest Line & Compound Interest Curve -->
  <line x1="{p_s0[0]:.1f}" y1="{p_s0[1]:.1f}" x2="{p_s15[0]:.1f}" y2="{p_s15[1]:.1f}" stroke="{BLUE}" stroke-width="2.8" stroke-dasharray="7 4"/>
  <path d="{c_comp}" fill="none" stroke="{EMERALD}" stroke-width="3.4"/>

  <!-- Difference vertical bracket at n=15 -->
  <line x1="{p_c15[0]:.1f}" y1="{p_c15[1]:.1f}" x2="{p_s15[0]:.1f}" y2="{p_s15[1]:.1f}" stroke="{AMBER}" stroke-width="2.6"/>
  {dot(p_s0[0], p_s0[1], NAVY, 4.4)}{dot(p_c10[0], p_c10[1], EMERALD, 4.4)}{dot(p_s10[0], p_s10[1], BLUE, 4.4)}
  {dot(p_c15[0], p_c15[1], EMERALD, 5.4)}{dot(p_s15[0], p_s15[1], BLUE, 5.0)}

  <!-- Value Labels -->
  <text x="{p_c15[0] - 8:.1f}" y="{p_c15[1] - 10:.1f}" text-anchor="end" font-size="12.5" font-weight="700" fill="{EMERALD}">Lãi kép: 317,2 tr</text>
  <text x="{p_s15[0] - 10:.1f}" y="{p_s15[1] + 22:.1f}" text-anchor="end" font-size="12.5" font-weight="700" fill="{BLUE}">Lãi đơn: 220 tr</text>
  {pill(310, 152, "Lãi mẹ đẻ lãi con: +97,2 tr", 184, 23, "#FEF3C7", "#92400E", "#FDE68A", 12)}

  <!-- Right Panel: 4 Financial Models -->
  <rect x="506" y="54" width="230" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="621" y="76" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">4 Công thức Tài chính cốt lõi</text>

  <rect x="520" y="88" width="202" height="52" rx="8" fill="#EFF6FF" stroke="#BFDBFE"/>
  <text x="621" y="108" text-anchor="middle" font-size="12" font-weight="700" fill="{BLUE}">1. Lãi đơn (tuyến tính)</text>
  <text x="621" y="129" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">T = P · (1 + n · r)</text>

  <rect x="520" y="148" width="202" height="52" rx="8" fill="#ECFDF5" stroke="#A7F3D0"/>
  <text x="621" y="168" text-anchor="middle" font-size="12" font-weight="700" fill="{EMERALD}">2. Lãi kép (hàm mũ)</text>
  <text x="621" y="189" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">T = P · (1 + r)ⁿ</text>

  <rect x="520" y="208" width="202" height="58" rx="8" fill="#EEF2FF" stroke="#C7D2FE"/>
  <text x="621" y="228" text-anchor="middle" font-size="12" font-weight="700" fill="{INDIGO}">3. Lãi suất thực EAR (m kì/năm)</text>
  <text x="621" y="252" text-anchor="middle" font-size="12.5" font-weight="700" fill="{NAVY}">r_thực = (1 + r/m)ᵐ − 1</text>

  <rect x="520" y="274" width="202" height="58" rx="8" fill="#FFF1F2" stroke="#FECDD3"/>
  <text x="621" y="294" text-anchor="middle" font-size="12" font-weight="700" fill="{ROSE}">4. Trả góp đều hàng kì A</text>
  <text x="621" y="317" text-anchor="middle" font-size="12" font-weight="700" fill="{NAVY}">A = P·r·(1+r)ⁿ / [(1+r)ⁿ − 1]</text>
'''
    return wrap_svg(
        12,
        "TOÁN HỌC TRONG TÀI CHÍNH — LÃI ĐƠN, LÃI KÉP & LÃI SUẤT THỰC (EAR)",
        body,
        "Luôn đồng bộ đơn vị thời gian giữa lãi suất r và số kì n  |  Ghép quý 12%/năm ⇒ r = 3%/quý, EAR ≈ 12,6%",
    )


def diag_math_12_elective_3() -> str:
    """Tối ưu hóa: Left = Derivative extremum curve L(x) = 2x + 100/x | Right = Feasible region + ∇F level-lines."""
    # Left plot: L(x) = 2x + 100/x for x in [2, 19], y in [0, 62]; Min at (5*sqrt(2)=7.07, 20*sqrt(2)=28.28)
    ox1, oy1, sx1, sy1 = 62.0, 294.0, 15.6, 3.0

    def mp1(x: float, y: float) -> Tuple[float, float]:
        return (ox1 + x * sx1, oy1 - y * sy1)

    fn_l = lambda x: 2.0 * x + 100.0 / x
    c_l = curve_path(fn_l, 1.9, 18.2, mp1, 110, (0.0, 60.0))
    # Oblique asymptote y = 2x
    as1, as2 = mp1(0, 0), mp1(18.5, 37.0)
    x_opt, y_opt = 5.0 * math.sqrt(2), 20.0 * math.sqrt(2)
    M_opt = mp1(x_opt, y_opt)

    # Right plot: Linear Programming Feasible Polygon + Parallel Objective Level-Lines + Gradient ∇F
    ox2, oy2, sx2, sy2 = 428.0, 294.0, 34.0, 32.0

    def mp2(x: float, y: float) -> Tuple[float, float]:
        return (ox2 + x * sx2, oy2 - y * sy2)

    # Convex feasible polygon: O(0,0), A(6,0), B(5,3), C(2,5), D(0,4.5)
    pts_fp = [mp2(0, 0), mp2(6, 0), mp2(5, 3), mp2(2, 5), mp2(0, 4.5)]
    poly_fp = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts_fp)
    P_star = mp2(5, 3)  # Optimal for F = 2x + 1.5y -> max at (5, 3): 14.5
    # Level lines 2x + 1.5y = c => y = (c - 2x)/1.5
    def lvl_line(c: float, x1: float, x2: float) -> Tuple[Tuple[float, float], Tuple[float, float]]:
        return (mp2(x1, (c - 2 * x1) / 1.5), mp2(x2, (c - 2 * x2) / 1.5))

    l_c1a, l_c1b = lvl_line(6.0, 0.2, 3.0)
    l_c2a, l_c2b = lvl_line(10.5, 0.8, 5.2)
    l_c3a, l_c3b = lvl_line(14.5, 3.0, 7.1)
    # Gradient arrow ∇F = (2, 1.5) perpendicular to level lines
    g_start = mp2(2.4, 2.0)
    g_end = mp2(4.2, 3.35)

    body = f'''
  <!-- Left Card: Nonlinear Optimization via Derivative / Cauchy -->
  <rect x="24" y="54" width="348" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(198, 74, "1. Tối ưu bằng Đạo hàm / Cauchy", 244, 24, "#EEF2FF", INDIGO, "#C7D2FE", 12.5)}
  {axes_2d(ox1, oy1, 46, 356, 94, 314, "x", "L(x)", "0", -12, 16)}

  <!-- Asymptote y = 2x -->
  <line x1="{as1[0]:.1f}" y1="{as1[1]:.1f}" x2="{as2[0]:.1f}" y2="{as2[1]:.1f}" stroke="{SLATE_400}" stroke-width="1.6" stroke-dasharray="5 4"/>
  <text x="{as2[0] - 8:.1f}" y="{as2[1] + 18:.1f}" text-anchor="end" font-size="12" font-weight="600" fill="{SLATE_500}">y = 2x</text>

  <!-- Curve L(x) = 2x + 100/x -->
  <path d="{c_l}" fill="none" stroke="{INDIGO}" stroke-width="3.2"/>

  <!-- Horizontal tangent at minimum + drop lines -->
  <line x1="{M_opt[0] - 48:.1f}" y1="{M_opt[1]:.1f}" x2="{M_opt[0] + 48:.1f}" y2="{M_opt[1]:.1f}" stroke="{EMERALD}" stroke-width="2.2" stroke-dasharray="5 3"/>
  <line x1="{M_opt[0]:.1f}" y1="{M_opt[1]:.1f}" x2="{M_opt[0]:.1f}" y2="{oy1:.1f}" stroke="{EMERALD}" stroke-width="1.6" stroke-dasharray="4 3"/>
  <line x1="{ox1:.1f}" y1="{M_opt[1]:.1f}" x2="{M_opt[0]:.1f}" y2="{M_opt[1]:.1f}" stroke="{EMERALD}" stroke-width="1.6" stroke-dasharray="4 3"/>
  {dot(M_opt[0], M_opt[1], EMERALD, 6.0)}

  <text x="{M_opt[0]:.1f}" y="{oy1 + 17:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{EMERALD}">x* = 5√2</text>
  <text x="{ox1 - 6:.1f}" y="{M_opt[1] + 4:.1f}" text-anchor="end" font-size="12" font-weight="700" fill="{EMERALD}">28,3</text>
  <text x="128" y="156" font-size="12" font-weight="700" fill="{ROSE}">↘ L'(x) &lt; 0</text>
  <text x="236" y="160" font-size="12" font-weight="700" fill="{EMERALD}">↗ L'(x) &gt; 0</text>
  {pill(240, 224, "L_min = 20√2 ≈ 28,28 m", 162, 23, "#ECFDF5", EMERALD, "#A7F3D0", 12)}
  <text x="198" y="335" text-anchor="middle" font-size="12" font-weight="700" fill="{INDIGO}">L(x) = 2x + 100/x  ·  L'(x) = 0 ⇔ 2x = 100/x</text>

  <!-- Right Card: Linear Programming Feasible Polygon & Level-Lines -->
  <rect x="388" y="54" width="348" height="290" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(562, 74, "2. Quy hoạch tuyến tính &amp; Đường mức F", 276, 24, "#ECFDF5", EMERALD, "#A7F3D0", 12.5)}

  <!-- Feasible polygon -->
  <polygon points="{poly_fp}" fill="#D1FAE5" fill-opacity="0.78" stroke="{EMERALD}" stroke-width="2.6"/>
  {axes_2d(ox2, oy2, 408, 720, 94, 314, "x", "y", "O", -12, 16)}

  <!-- Objective parallel level lines -->
  <line x1="{l_c1a[0]:.1f}" y1="{l_c1a[1]:.1f}" x2="{l_c1b[0]:.1f}" y2="{l_c1b[1]:.1f}" stroke="{SLATE_400}" stroke-width="1.6" stroke-dasharray="5 3"/>
  <line x1="{l_c2a[0]:.1f}" y1="{l_c2a[1]:.1f}" x2="{l_c2b[0]:.1f}" y2="{l_c2b[1]:.1f}" stroke="{BLUE}" stroke-width="1.9" stroke-dasharray="5 3"/>
  <line x1="{l_c3a[0]:.1f}" y1="{l_c3a[1]:.1f}" x2="{l_c3b[0]:.1f}" y2="{l_c3b[1]:.1f}" stroke="{ROSE}" stroke-width="2.6" stroke-dasharray="6 3"/>

  <!-- Gradient direction arrow -->
  {arrow(g_start[0], g_start[1], g_end[0], g_end[1], AMBER, "arr-amber", 3.0)}
  <text x="{g_start[0] - 4:.1f}" y="{g_start[1] - 12:.1f}" font-size="12" font-weight="700" fill="{AMBER}">Tịnh tiến tăng F</text>

  <!-- Corner vertices & Optimal P* -->
  {dot(pts_fp[1][0], pts_fp[1][1], EMERALD, 4.4)}
  {dot(pts_fp[3][0], pts_fp[3][1], EMERALD, 4.4)}
  {dot(pts_fp[4][0], pts_fp[4][1], EMERALD, 4.4)}
  {dot(P_star[0], P_star[1], ROSE, 6.5)}

  {pill(P_star[0] + 46, P_star[1] - 18, "Đỉnh tối ưu P*", 106, 22, "#FFE4E6", ROSE, "#FDA4AF", 12)}
  <text x="{l_c3b[0] - 4:.1f}" y="{l_c3b[1] + 15:.1f}" text-anchor="end" font-size="12" font-weight="700" fill="{ROSE}">F_max</text>
  <text x="562" y="335" text-anchor="middle" font-size="12" font-weight="700" fill="{EMERALD}">Miền lồi bị chặn ⇒ F = ax + by tối ưu tại ĐỈNH</text>
'''
    return wrap_svg(
        12,
        "ỨNG DỤNG TOÁN HỌC GIẢI BÀI TOÁN TỐI ƯU (ĐẠO HÀM & QUY HOẠCH)",
        body,
        "Tối ưu 4 bước: Chọn ẩn + ĐK → Lập hàm mục tiêu → Giải f'(x)=0 / Đỉnh đa giác → Đối chiếu thực tế",
    )


# =============================================================================
# REGISTRY OF ALL 34 EXACT CURRICULUM ITEM IDS
# =============================================================================

DIAGRAMS: dict[str, Callable[[], str]] = {
    # Grade 10 (13)
    "math-10-topic-1": diag_math_10_topic_1,
    "math-10-topic-2": diag_math_10_topic_2,
    "math-10-topic-3": diag_math_10_topic_3,
    "math-10-topic-4": diag_math_10_topic_4,
    "math-10-topic-5": diag_math_10_topic_5,
    "math-10-topic-6": diag_math_10_topic_6,
    "math-10-topic-7": diag_math_10_topic_7,
    "math-10-topic-8": diag_math_10_topic_8,
    "math-10-topic-9": diag_math_10_topic_9,
    "math-10-topic-10": diag_math_10_topic_10,
    "math-10-lc-1": diag_math_10_lc_1,
    "math-10-lc-2": diag_math_10_lc_2,
    "math-10-lc-3": diag_math_10_lc_3,
    # Grade 11 (12)
    "math-11-ch1-luong-giac": diag_math_11_ch1,
    "math-11-ch2-day-so": diag_math_11_ch2,
    "math-11-ch3-gioi-han": diag_math_11_ch3,
    "math-11-ch4-mu-logarit": diag_math_11_ch4,
    "math-11-ch5-dao-ham": diag_math_11_ch5,
    "math-11-ch6-song-song": diag_math_11_ch6,
    "math-11-ch7-vuong-goc": diag_math_11_ch7,
    "math-11-ch8-thong-ke": diag_math_11_ch8,
    "math-11-ch9-xac-suat": diag_math_11_ch9,
    "math-11-lc1-phep-bien-hinh": diag_math_11_lc1,
    "math-11-lc2-do-thi": diag_math_11_lc2,
    "math-11-lc3-ve-ki-thuat": diag_math_11_lc3,
    # Grade 12 (9)
    "math-12-topic-1": diag_math_12_topic_1,
    "math-12-topic-2": diag_math_12_topic_2,
    "math-12-topic-3": diag_math_12_topic_3,
    "math-12-topic-4": diag_math_12_topic_4,
    "math-12-topic-5": diag_math_12_topic_5,
    "math-12-topic-6": diag_math_12_topic_6,
    "math-12-elective-1": diag_math_12_elective_1,
    "math-12-elective-2": diag_math_12_elective_2,
    "math-12-elective-3": diag_math_12_elective_3,
}


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for item_id, builder in DIAGRAMS.items():
        svg_text = builder()
        # Verify XML well-formedness before writing
        ET.fromstring(svg_text.encode("utf-8"))
        out_path = OUT_DIR / f"{item_id}.svg"
        out_path.write_text(svg_text, encoding="utf-8")
    print(f"Generated {len(DIAGRAMS)} Math 10-12 SVG diagrams in {OUT_DIR}")


if __name__ == "__main__":
    main()
