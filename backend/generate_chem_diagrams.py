"""Generate 23 crisp, textbook-grade, Vietnamese-labeled SVG diagrams for Chemistry 10, 11, 12.

Outputs to: frontend/public/diagrams/chemistry/<lesson_id>.svg
ViewBox: 0 0 760 400 (Daylight card, cohesive Sagedown palette).
"""

from __future__ import annotations

import html
import math
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Callable, Dict, List, Optional, Tuple

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "frontend" / "public" / "diagrams" / "chemistry"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# Cohesive Sagedown Daylight Palette (Chemistry theme)
EMERALD = "#059669"
EMERALD_DARK = "#065F46"
TEAL = "#0D9488"
TEAL_DARK = "#0F766E"
INDIGO = "#4F46E5"
BLUE = "#2563EB"
BLUE_DARK = "#1D4ED8"
AMBER = "#D97706"
AMBER_DARK = "#B45309"
ROSE = "#E11D48"
ROSE_DARK = "#BE123C"
VIOLET = "#7C3AED"
NAVY = "#0F1E5C"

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
        _marker_def("arr-emerald", EMERALD, 8),
        _marker_def("arr-teal", TEAL, 8),
        _marker_def("arr-indigo", INDIGO, 8),
        _marker_def("arr-blue", BLUE, 8),
        _marker_def("arr-amber", AMBER, 8),
        _marker_def("arr-rose", ROSE, 8),
        _marker_def("arr-violet", VIOLET, 8),
        _marker_def("arr-navy", NAVY, 8),
        '<linearGradient id="grad-emerald" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0%" stop-color="#059669" stop-opacity="0.22"/>'
        '<stop offset="100%" stop-color="#059669" stop-opacity="0.03"/>'
        "</linearGradient>",
        '<linearGradient id="grad-blue" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0%" stop-color="#2563EB" stop-opacity="0.22"/>'
        '<stop offset="100%" stop-color="#2563EB" stop-opacity="0.03"/>'
        "</linearGradient>",
        '<linearGradient id="grad-rose" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0%" stop-color="#E11D48" stop-opacity="0.20"/>'
        '<stop offset="100%" stop-color="#E11D48" stop-opacity="0.03"/>'
        "</linearGradient>",
        '<linearGradient id="grad-amber" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0%" stop-color="#D97706" stop-opacity="0.22"/>'
        '<stop offset="100%" stop-color="#D97706" stop-opacity="0.03"/>'
        "</linearGradient>",
        '<linearGradient id="grad-teal" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0%" stop-color="#0D9488" stop-opacity="0.22"/>'
        '<stop offset="100%" stop-color="#0D9488" stop-opacity="0.03"/>'
        "</linearGradient>",
        '<linearGradient id="sol-blue" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0%" stop-color="#93C5FD" stop-opacity="0.45"/>'
        '<stop offset="100%" stop-color="#3B82F6" stop-opacity="0.65"/>'
        "</linearGradient>",
        '<linearGradient id="sol-teal" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0%" stop-color="#99F6E4" stop-opacity="0.45"/>'
        '<stop offset="100%" stop-color="#14B8A6" stop-opacity="0.60"/>'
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

    defs_block = COMMON_DEFS + (f"\n    {extra_defs}" if extra_defs else "")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400" width="760" height="400" font-family="'Segoe UI', Arial, sans-serif">
  <defs>
    {defs_block}
  </defs>
  <rect x="1" y="1" width="758" height="398" rx="14" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="2"/>
  <g stroke="{SLATE_100}" stroke-width="1">
    {grid_svg}
  </g>
  <rect x="16" y="10" width="728" height="34" rx="9" fill="#ECFDF5" stroke="#A7F3D0" stroke-width="1.2"/>
  <rect x="24" y="15" width="76" height="24" rx="6" fill="{EMERALD}"/>
  <text x="62" y="31" text-anchor="middle" font-size="12" font-weight="700" fill="#FFFFFF">HÓA {grade}</text>
  <text x="424" y="32" text-anchor="middle" font-size="13.5" font-weight="700" fill="{EMERALD_DARK}">{safe_title}</text>
  {safe_body}
  <rect x="16" y="354" width="728" height="34" rx="9" fill="{SLATE_50}" stroke="{SLATE_300}" stroke-width="1"/>
  <text x="380" y="375" text-anchor="middle" font-size="11.2" font-weight="700" fill="{SLATE_900}">{safe_footer}</text>
</svg>'''


def pill(
    cx: float,
    cy: float,
    text: str,
    w: float,
    h: float = 22.0,
    bg: str = "#ECFDF5",
    fg: str = EMERALD_DARK,
    border: str = "#A7F3D0",
    fs: float = 11.5,
) -> str:
    return (
        f'<rect x="{cx - w / 2:.1f}" y="{cy - h / 2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="6" '
        f'fill="{bg}" stroke="{border}" stroke-width="1.2"/>'
        f'<text x="{cx:.1f}" y="{cy + fs * 0.35:.1f}" text-anchor="middle" font-size="{fs:.1f}" font-weight="700" fill="{fg}">{esc(text)}</text>'
    )


def arrow(
    x1: float,
    y1: float,
    x2: float,
    y2: float,
    color: str = TEAL,
    marker: str = "arr-teal",
    sw: float = 2.2,
    dash: str = "",
) -> str:
    d_attr = f' stroke-dasharray="{dash}"' if dash else ""
    return (
        f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
        f'stroke="{color}" stroke-width="{sw:.1f}"{d_attr} marker-end="url(#{marker})"/>'
    )


def eq_arrows(x1: float, x2: float, y: float, color: str = TEAL, sw: float = 1.9) -> str:
    """Crisp chemical equilibrium harpoons ⇌ between x1 and x2."""
    return (
        f'<path d="M {x1:.1f} {y - 3:.1f} L {x2:.1f} {y - 3:.1f} L {x2 - 6:.1f} {y - 7:.1f}" '
        f'fill="none" stroke="{color}" stroke-width="{sw:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<path d="M {x2:.1f} {y + 3:.1f} L {x1:.1f} {y + 3:.1f} L {x1 + 6:.1f} {y + 7:.1f}" '
        f'fill="none" stroke="{color}" stroke-width="{sw:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
    )


def atom_ball(
    cx: float,
    cy: float,
    r: float,
    fill: str,
    label: str = "",
    fg: str = "#FFFFFF",
    stroke: str = "#FFFFFF",
    fs: float = 11.0,
) -> str:
    out = [
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="1.4"/>'
    ]
    if label:
        out.append(
            f'<text x="{cx:.1f}" y="{cy + fs * 0.35:.1f}" text-anchor="middle" font-size="{fs:.1f}" font-weight="700" fill="{fg}">{esc(label)}</text>'
        )
    return "".join(out)


def benzene_ring(cx: float, cy: float, r: float = 24.0, stroke: str = INDIGO, sw: float = 2.2) -> str:
    pts = [
        (cx + r * math.cos(math.radians(60 * k - 90)), cy + r * math.sin(math.radians(60 * k - 90)))
        for k in range(6)
    ]
    poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return (
        f'<polygon points="{poly}" fill="#FFFFFF" fill-opacity="0.7" stroke="{stroke}" stroke-width="{sw:.1f}"/>'
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r * 0.58:.1f}" fill="none" stroke="{stroke}" stroke-width="{sw * 0.85:.1f}" stroke-dasharray="4 2"/>'
    )


def curve_path(
    fn: Callable[[float], float],
    x_min: float,
    x_max: float,
    map_pt: Callable[[float, float], Tuple[float, float]],
    n: int = 120,
) -> str:
    pts: List[Tuple[float, float]] = []
    for i in range(n + 1):
        x = x_min + (x_max - x_min) * i / n
        y = fn(x)
        pts.append(map_pt(x, y))
    d = [f"M {pts[0][0]:.1f} {pts[0][1]:.1f}"]
    d.extend(f"L {px:.1f} {py:.1f}" for px, py in pts[1:])
    return " ".join(d)


# =============================================================================
# GRADE 10 (7 DIAGRAMS)
# =============================================================================


def diag_chem_10_ctst_1() -> str:
    """Cấu tạo nguyên tử (p/n + vỏ e), kí hiệu nguyên tử A_Z X & Đồng vị C, Cl."""
    # Carbon-12 Bohr model at (136, 178): 6p, 6n in nucleus; 2e in K shell, 4e in L shell
    cx, cy = 136.0, 178.0
    nuc_particles = [
        (-8, -6, ROSE, "+"), (6, -7, SLATE_400, ""), (-1, 0, ROSE, "+"),
        (9, 2, ROSE, "+"), (-9, 5, SLATE_400, ""), (1, 9, SLATE_400, ""),
        (-4, -12, SLATE_400, ""), (4, 11, ROSE, "+"), (-11, -1, ROSE, "+"),
        (11, -3, SLATE_400, ""), (0, -9, ROSE, "+"), (-3, 8, SLATE_400, ""),
    ]
    nuc_svg = "".join(
        f'<circle cx="{cx + dx:.1f}" cy="{cy + dy:.1f}" r="5.5" fill="{col}" stroke="#FFFFFF" stroke-width="1"/>'
        for dx, dy, col, _ in nuc_particles
    )
    # K shell (r=46): 2 electrons; L shell (r=76): 4 electrons
    k_angles = [0, 180]
    l_angles = [45, 135, 225, 315]
    e_svg = []
    for ang in k_angles:
        ex = cx + 46 * math.cos(math.radians(ang))
        ey = cy + 46 * math.sin(math.radians(ang))
        e_svg.append(atom_ball(ex, ey, 6.5, BLUE, "e⁻", "#FFFFFF", "#FFFFFF", 8.5))
    for ang in l_angles:
        ex = cx + 76 * math.cos(math.radians(ang))
        ey = cy + 76 * math.sin(math.radians(ang))
        e_svg.append(atom_ball(ex, ey, 6.5, BLUE, "e⁻", "#FFFFFF", "#FFFFFF", 8.5))

    body = f'''
  <!-- Panel 1: Cấu tạo nguyên tử Carbon-12 -->
  <rect x="20" y="52" width="234" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(137, 72, "1. CẤU TẠO NGUYÊN TỬ (¹²C)", 206, 24, "#ECFDF5", EMERALD_DARK, "#A7F3D0", 11.5)}
  <circle cx="{cx:.1f}" cy="{cy:.1f}" r="76" fill="none" stroke="{TEAL}" stroke-width="1.8" stroke-dasharray="5 3"/>
  <circle cx="{cx:.1f}" cy="{cy:.1f}" r="46" fill="none" stroke="{BLUE}" stroke-width="1.8"/>
  <circle cx="{cx:.1f}" cy="{cy:.1f}" r="20" fill="#FFF1F2" stroke="{ROSE}" stroke-width="1.6"/>
  {nuc_svg}
  {"".join(e_svg)}
  <text x="184" y="140" font-size="10.5" font-weight="700" fill="{BLUE}">Lớp K (2e)</text>
  <text x="190" y="108" font-size="10.5" font-weight="700" fill="{TEAL}">Lớp L (4e)</text>
  <!-- Legend -->
  <circle cx="42" cy="280" r="6" fill="{ROSE}"/><text x="54" y="284" font-size="11.5" font-weight="700" fill="{SLATE_700}">Proton (p): q = +1, m ≈ 1 amu</text>
  <circle cx="42" cy="302" r="6" fill="{SLATE_400}"/><text x="54" y="306" font-size="11.5" font-weight="700" fill="{SLATE_700}">Neutron (n): q = 0, m ≈ 1 amu</text>
  <circle cx="42" cy="324" r="6" fill="{BLUE}"/><text x="54" y="328" font-size="11.5" font-weight="700" fill="{SLATE_700}">Electron (e): q = −1, m ≪ 1 amu</text>

  <!-- Panel 2: Kí hiệu nguyên tử A_Z X -->
  <rect x="266" y="52" width="222" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(377, 72, "2. KÍ HIỆU NGUYÊN TỬ", 184, 24, "#EEF2FF", INDIGO, "#C7D2FE", 11.5)}
  <rect x="318" y="106" width="118" height="100" rx="12" fill="#F8FAFC" stroke="{INDIGO}" stroke-width="2"/>
  <text x="348" y="138" text-anchor="middle" font-size="24" font-weight="800" fill="{ROSE}">A</text>
  <text x="348" y="192" text-anchor="middle" font-size="24" font-weight="800" fill="{BLUE}">Z</text>
  <text x="394" y="176" text-anchor="middle" font-size="52" font-weight="800" fill="{NAVY}">X</text>

  <!-- Callouts -->
  {arrow(332, 128, 286, 114, ROSE, "arr-rose", 1.8)}
  <text x="278" y="108" font-size="11" font-weight="700" fill="{ROSE}">Số khối A = Z + N</text>
  {arrow(332, 184, 286, 206, BLUE, "arr-blue", 1.8)}
  <text x="276" y="222" font-size="11" font-weight="700" fill="{BLUE}">Số hiệu Z = p = e</text>

  <rect x="280" y="238" width="194" height="94" rx="8" fill="#EEF2FF" stroke="#C7D2FE" stroke-width="1.2"/>
  <text x="377" y="257" text-anchor="middle" font-size="11.5" font-weight="700" fill="{NAVY}">Ví dụ: ²³₁₁Na (Sodium)</text>
  <text x="377" y="276" text-anchor="middle" font-size="11.5" font-weight="600" fill="{SLATE_700}">• Z = 11 ⇒ 11p, 11e</text>
  <text x="377" y="294" text-anchor="middle" font-size="11.5" font-weight="600" fill="{SLATE_700}">• A = 23 ⇒ N = 23 − 11 = 12n</text>
  <text x="377" y="314" text-anchor="middle" font-size="11.5" font-weight="700" fill="{EMERALD_DARK}">Tổng hạt = 2Z + N = 34</text>

  <!-- Panel 3: Đồng vị & Nguyên tử khối trung bình -->
  <rect x="500" y="52" width="240" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(620, 72, "3. ĐỒNG VỊ (CÙNG Z, KHÁC N)", 216, 24, "#FFFBEB", AMBER_DARK, "#FDE68A", 11.5)}

  <!-- Carbon isotopes -->
  <rect x="514" y="96" width="212" height="92" rx="8" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.2"/>
  <text x="620" y="114" text-anchor="middle" font-size="11.5" font-weight="700" fill="{TEAL_DARK}">Đồng vị Carbon (Z = 6)</text>
  <rect x="524" y="122" width="60" height="56" rx="6" fill="#FFFFFF" stroke="{TEAL}" stroke-width="1.2"/>
  <text x="554" y="140" text-anchor="middle" font-size="13" font-weight="800" fill="{TEAL_DARK}">¹²₆C</text>
  <text x="554" y="156" text-anchor="middle" font-size="10.5" font-weight="600" fill="{SLATE_600}">6p, 6n</text>
  <text x="554" y="170" text-anchor="middle" font-size="10" font-weight="700" fill="{EMERALD}">98,89%</text>

  <rect x="590" y="122" width="60" height="56" rx="6" fill="#FFFFFF" stroke="{TEAL}" stroke-width="1.2"/>
  <text x="620" y="140" text-anchor="middle" font-size="13" font-weight="800" fill="{TEAL_DARK}">¹³₆C</text>
  <text x="620" y="156" text-anchor="middle" font-size="10.5" font-weight="600" fill="{SLATE_600}">6p, 7n</text>
  <text x="620" y="170" text-anchor="middle" font-size="10" font-weight="700" fill="{EMERALD}">1,11%</text>

  <rect x="656" y="122" width="60" height="56" rx="6" fill="#FFFFFF" stroke="{AMBER}" stroke-width="1.2"/>
  <text x="686" y="140" text-anchor="middle" font-size="13" font-weight="800" fill="{AMBER_DARK}">¹⁴₆C</text>
  <text x="686" y="156" text-anchor="middle" font-size="10.5" font-weight="600" fill="{SLATE_600}">6p, 8n</text>
  <text x="686" y="170" text-anchor="middle" font-size="10" font-weight="700" fill="{ROSE}">Phóng xạ</text>

  <!-- Chlorine isotopes & average mass -->
  <rect x="514" y="200" width="212" height="132" rx="8" fill="#FFFBEB" stroke="#FDE68A" stroke-width="1.2"/>
  <text x="620" y="218" text-anchor="middle" font-size="11.5" font-weight="700" fill="{AMBER_DARK}">Đồng vị Chlorine (Z = 17)</text>
  <!-- Abundance bars -->
  <text x="524" y="242" font-size="11.5" font-weight="700" fill="{BLUE}">³⁵₁₇Cl (18n)</text>
  <rect x="596" y="230" width="90" height="14" rx="4" fill="{BLUE}"/>
  <text x="692" y="241" font-size="10.5" font-weight="700" fill="{BLUE}">75,77%</text>

  <text x="524" y="266" font-size="11.5" font-weight="700" fill="{INDIGO}">³⁷₁₇Cl (20n)</text>
  <rect x="596" y="254" width="30" height="14" rx="4" fill="{INDIGO}"/>
  <text x="632" y="265" font-size="10.5" font-weight="700" fill="{INDIGO}">24,23%</text>

  <line x1="524" y1="280" x2="716" y2="280" stroke="#FCD34D" stroke-width="1"/>
  <text x="620" y="298" text-anchor="middle" font-size="11" font-weight="700" fill="{SLATE_700}">Ā = (35×75,77 + 37×24,23) / 100</text>
  <text x="620" y="320" text-anchor="middle" font-size="13" font-weight="800" fill="{ROSE}">Ā(Cl) = 35,48 ≈ 35,5</text>
'''
    return wrap_svg(
        10,
        "CẤU TẠO NGUYÊN TỬ, KÍ HIỆU ᴬ_Z X & ĐỒNG VỊ NGUYÊN TỐ",
        body,
        "Nguyên tử trung hòa điện (p = e = Z) · Đồng vị có cùng số proton Z nhưng khác số neutron N (A = Z + N)",
    )


def diag_chem_10_kntt_1() -> str:
    """Thứ tự mức năng lượng AO (1s..4s 3d) & Xu hướng biến đổi tuần hoàn (R, χ, KL/PK)."""
    # Klechkowski grid: shells n=1..4 on rows, s, p, d on cols
    subshells = [
        ("1s", 74, 114, BLUE),
        ("2s", 74, 158, BLUE), ("2p", 142, 158, TEAL),
        ("3s", 74, 202, BLUE), ("3p", 142, 202, TEAL), ("3d", 210, 202, AMBER),
        ("4s", 74, 246, EMERALD), ("4p", 142, 246, TEAL), ("4d", 210, 246, AMBER),
    ]
    nodes_svg = []
    for label, nx, ny, col in subshells:
        bg = "#EFF6FF" if col == BLUE else ("#F0FDFA" if col == TEAL else ("#ECFDF5" if col == EMERALD else "#FFFBEB"))
        nodes_svg.append(
            f'<circle cx="{nx}" cy="{ny}" r="16" fill="{bg}" stroke="{col}" stroke-width="2"/>'
            f'<text x="{nx}" y="{ny + 4.5}" text-anchor="middle" font-size="12" font-weight="800" fill="{col}">{label}</text>'
        )

    # Diagonal filling arrows (n+l rule)
    diags = [
        (92, 98, 56, 130),     # 1s
        (92, 142, 56, 174),    # 2s
        (160, 142, 56, 218),   # 2p -> 3s
        (160, 186, 56, 262),   # 3p -> 4s
        (228, 186, 124, 262),  # 3d -> 4p
    ]
    diag_svg = "".join(
        arrow(x1, y1, x2, y2, ROSE, "arr-rose", 1.7, "4 2") for x1, y1, x2, y2 in diags
    )

    body = f'''
  <!-- Left Panel: Thứ tự mức năng lượng AO -->
  <rect x="20" y="52" width="322" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(181, 72, "1. THỨ TỰ MỨC NĂNG LƯỢNG AO", 242, 24, "#EFF6FF", BLUE_DARK, "#BFDBFE", 11.5)}

  <!-- Shell row labels -->
  <text x="34" y="118" font-size="11" font-weight="700" fill="{SLATE_500}">n=1</text>
  <text x="34" y="162" font-size="11" font-weight="700" fill="{SLATE_500}">n=2</text>
  <text x="34" y="206" font-size="11" font-weight="700" fill="{SLATE_500}">n=3</text>
  <text x="34" y="250" font-size="11" font-weight="700" fill="{SLATE_500}">n=4</text>

  {diag_svg}
  {"".join(nodes_svg)}

  <!-- Max e legend on right of panel 1 -->
  <rect x="242" y="100" width="90" height="158" rx="8" fill="{SLATE_50}" stroke="{SLATE_200}" stroke-width="1.2"/>
  <text x="287" y="118" text-anchor="middle" font-size="11" font-weight="700" fill="{NAVY}">Số AO &amp; e max</text>
  <text x="287" y="140" text-anchor="middle" font-size="11.5" font-weight="700" fill="{BLUE}">s: 1 AO → 2e</text>
  <text x="287" y="164" text-anchor="middle" font-size="11.5" font-weight="700" fill="{TEAL}">p: 3 AO → 6e</text>
  <text x="287" y="188" text-anchor="middle" font-size="11.5" font-weight="700" fill="{AMBER_DARK}">d: 5 AO → 10e</text>
  <text x="287" y="212" text-anchor="middle" font-size="11.5" font-weight="700" fill="{ROSE}">f: 7 AO → 14e</text>
  <text x="287" y="242" text-anchor="middle" font-size="10.5" font-weight="700" fill="{EMERALD_DARK}">4s điền trước 3d!</text>

  <!-- Sequence box -->
  <rect x="32" y="274" width="298" height="60" rx="8" fill="#ECFDF5" stroke="#A7F3D0" stroke-width="1.2"/>
  <text x="181" y="294" text-anchor="middle" font-size="12" font-weight="800" fill="{EMERALD_DARK}">1s &lt; 2s &lt; 2p &lt; 3s &lt; 3p &lt; 4s &lt; 3d &lt; 4p</text>
  <text x="181" y="314" text-anchor="middle" font-size="11" font-weight="600" fill="{SLATE_700}">VD: Fe (Z=26): 1s² 2s² 2p⁶ 3s² 3p⁶ 3d⁶ 4s²</text>
  <text x="181" y="329" text-anchor="middle" font-size="10.5" font-weight="700" fill="{INDIGO}">(Điền 4s² trước 3d⁶, khi viết xếp theo lớp 3d trước 4s)</text>

  <!-- Right Panel: Xu hướng biến đổi tuần hoàn -->
  <rect x="354" y="52" width="386" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(547, 72, "2. XU HƯỚNG BIẾN ĐỔI TUẦN HOÀN", 272, 24, "#ECFDF5", EMERALD_DARK, "#A7F3D0", 11.5)}

  <!-- Top arrow: Across a period -->
  {arrow(440, 108, 706, 108, INDIGO, "arr-indigo", 2.6)}
  <text x="573" y="101" text-anchor="middle" font-size="11.5" font-weight="800" fill="{INDIGO}">Trong 1 Chu kì (Z tăng, cùng số lớp e) →</text>

  <!-- Left vertical arrow: Down a group -->
  {arrow(382, 128, 382, 286, ROSE, "arr-rose", 2.6)}
  <text x="372" y="206" text-anchor="middle" font-size="11" font-weight="800" fill="{ROSE}" transform="rotate(-90 372 206)">Trong 1 Nhóm A (số lớp e tăng) ↓</text>

  <!-- Stylized Periodic Table Grid -->
  <rect x="412" y="124" width="306" height="148" rx="10" fill="{SLATE_50}" stroke="{SLATE_300}" stroke-width="1.4"/>
  <!-- Highlight corners: Cs (bottom-left) & F (top-right) -->
  <rect x="422" y="218" width="84" height="44" rx="8" fill="#FFF1F2" stroke="{ROSE}" stroke-width="2"/>
  <text x="464" y="236" text-anchor="middle" font-size="12" font-weight="800" fill="{ROSE}">Cs (IA)</text>
  <text x="464" y="253" text-anchor="middle" font-size="10.5" font-weight="700" fill="{ROSE_DARK}">KL mạnh nhất</text>

  <rect x="624" y="134" width="84" height="44" rx="8" fill="#ECFDF5" stroke="{EMERALD}" stroke-width="2"/>
  <text x="666" y="152" text-anchor="middle" font-size="12" font-weight="800" fill="{EMERALD_DARK}">F (VIIA)</text>
  <text x="666" y="169" text-anchor="middle" font-size="10.5" font-weight="700" fill="{EMERALD_DARK}">PK mạnh nhất</text>

  <!-- Diagonal trend arrows inside table -->
  {arrow(616, 158, 514, 218, ROSE, "arr-rose", 2.4)}
  <text x="518" y="160" text-anchor="middle" font-size="10.5" font-weight="800" fill="{ROSE}">R tăng · Tính KL tăng</text>
  <text x="518" y="174" text-anchor="middle" font-size="10" font-weight="700" fill="{ROSE_DARK}">Base mạnh tăng</text>

  {arrow(516, 240, 622, 182, EMERALD, "arr-emerald", 2.4)}
  <text x="632" y="232" text-anchor="middle" font-size="10.5" font-weight="800" fill="{EMERALD_DARK}">Độ âm điện χ tăng</text>
  <text x="632" y="247" text-anchor="middle" font-size="10" font-weight="700" fill="{TEAL_DARK}">Tính PK &amp; Acid tăng</text>

  <!-- Summary comparison pills at bottom -->
  <rect x="368" y="284" width="176" height="52" rx="8" fill="#EEF2FF" stroke="#C7D2FE" stroke-width="1.2"/>
  <text x="456" y="302" text-anchor="middle" font-size="11" font-weight="800" fill="{INDIGO}">Theo Chu kì (→)</text>
  <text x="456" y="318" text-anchor="middle" font-size="11" font-weight="600" fill="{SLATE_700}">R ↓ · χ ↑ · KL ↓ · PK ↑</text>
  <text x="456" y="331" text-anchor="middle" font-size="10" font-weight="600" fill="{SLATE_500}">(lực hút hạt nhân tăng)</text>

  <rect x="554" y="284" width="176" height="52" rx="8" fill="#FFF1F2" stroke="#FECDD3" stroke-width="1.2"/>
  <text x="642" y="302" text-anchor="middle" font-size="11" font-weight="800" fill="{ROSE}">Theo Nhóm A (↓)</text>
  <text x="642" y="318" text-anchor="middle" font-size="11" font-weight="600" fill="{SLATE_700}">R ↑ · χ ↓ · KL ↑ · PK ↓</text>
  <text x="642" y="331" text-anchor="middle" font-size="10" font-weight="600" fill="{SLATE_500}">(số lớp electron tăng)</text>
'''
    return wrap_svg(
        10,
        "THỨ TỰ MỨC NĂNG LƯỢNG AO & QUY LUẬT BIẾN ĐỔI TUẦN HOÀN",
        body,
        "STT ô = Z · Chu kì = số lớp e · Nhóm A = số e lớp ngoài cùng · Độ âm điện lớn nhất: F (3,98)",
    )


def diag_chem_10_kntt_2() -> str:
    """So sánh Liên kết Ion (NaCl), Cộng hóa trị (H2O/CH4), Liên kết Hydrogen giữa các phân tử H2O."""
    body = f'''
  <!-- Panel 1: Liên kết Ion (NaCl) -->
  <rect x="20" y="52" width="228" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(134, 72, "1. LIÊN KẾT ION (NaCl)", 196, 24, "#FFF1F2", ROSE_DARK, "#FECDD3", 11.5)}

  <!-- Na atom & Cl atom transferring e -->
  <circle cx="72" cy="140" r="24" fill="#FEF3C7" stroke="{AMBER}" stroke-width="2"/>
  <text x="72" y="144" text-anchor="middle" font-size="14" font-weight="800" fill="{AMBER_DARK}">Na</text>
  <text x="72" y="177" text-anchor="middle" font-size="10.5" font-weight="600" fill="{SLATE_600}">2, 8, 1</text>

  <circle cx="196" cy="140" r="26" fill="#ECFDF5" stroke="{EMERALD}" stroke-width="2"/>
  <text x="196" y="144" text-anchor="middle" font-size="14" font-weight="800" fill="{EMERALD_DARK}">Cl</text>
  <text x="196" y="179" text-anchor="middle" font-size="10.5" font-weight="600" fill="{SLATE_600}">2, 8, 7</text>

  <!-- Curved transfer arrow -->
  <path d="M 94 122 Q 134 92 172 120" fill="none" stroke="{ROSE}" stroke-width="2.4" marker-end="url(#arr-rose)"/>
  <text x="134" y="102" text-anchor="middle" font-size="11.5" font-weight="800" fill="{ROSE}">nhường 1e⁻</text>

  <!-- Resulting ions attracted -->
  {arrow(134, 184, 134, 206, SLATE_600, "arr-slate", 1.8)}
  <circle cx="96" cy="238" r="20" fill="{AMBER}" stroke="#FFFFFF" stroke-width="1.5"/>
  <text x="96" y="242" text-anchor="middle" font-size="13" font-weight="800" fill="#FFFFFF">Na⁺</text>
  <line x1="118" y1="238" x2="146" y2="238" stroke="{ROSE}" stroke-width="2.4" stroke-dasharray="3 2"/>
  <text x="132" y="229" text-anchor="middle" font-size="10" font-weight="800" fill="{ROSE}">Hút ±</text>
  <circle cx="174" cy="238" r="25" fill="{EMERALD}" stroke="#FFFFFF" stroke-width="1.5"/>
  <text x="174" y="242" text-anchor="middle" font-size="13" font-weight="800" fill="#FFFFFF">Cl⁻</text>

  <rect x="32" y="278" width="204" height="56" rx="8" fill="#FFF1F2" stroke="#FECDD3" stroke-width="1"/>
  <text x="134" y="296" text-anchor="middle" font-size="11" font-weight="700" fill="{ROSE_DARK}">KL điển hình + PK điển hình</text>
  <text x="134" y="312" text-anchor="middle" font-size="11" font-weight="600" fill="{SLATE_700}">Δχ ≥ 1,7 · Lực hút tĩnh điện</text>
  <text x="134" y="327" text-anchor="middle" font-size="10.5" font-weight="600" fill="{SLATE_600}">Tinh thể rắn, t°nc cao, tan tốt</text>

  <!-- Panel 2: Liên kết Cộng hóa trị (H2O & CH4) -->
  <rect x="260" y="52" width="234" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(377, 72, "2. CỘNG HÓA TRỊ (H₂O & CH₄)", 212, 24, "#EFF6FF", BLUE_DARK, "#BFDBFE", 11.5)}

  <!-- Top: H2O (polar) -->
  <rect x="272" y="92" width="210" height="88" rx="8" fill="#F8FAFC" stroke="#BFDBFE" stroke-width="1.2"/>
  <text x="377" y="108" text-anchor="middle" font-size="11" font-weight="700" fill="{BLUE_DARK}">H₂O: CHT phân cực (0,4 ≤ Δχ &lt; 1,7)</text>
  <line x1="377" y1="134" x2="338" y2="158" stroke="{BLUE}" stroke-width="2.6"/>
  <line x1="377" y1="134" x2="416" y2="158" stroke="{BLUE}" stroke-width="2.6"/>
  {atom_ball(377, 134, 15, ROSE, "O", "#FFFFFF", "#FFFFFF", 12)}
  {atom_ball(338, 158, 12, BLUE, "H", "#FFFFFF", "#FFFFFF", 11)}
  {atom_ball(416, 158, 12, BLUE, "H", "#FFFFFF", "#FFFFFF", 11)}
  <text x="399" y="126" font-size="10.5" font-weight="800" fill="{ROSE}">δ⁻</text>
  <text x="316" y="164" font-size="10.5" font-weight="800" fill="{BLUE}">δ⁺</text>
  <text x="434" y="164" font-size="10.5" font-weight="800" fill="{BLUE}">δ⁺</text>
  <text x="377" y="172" text-anchor="middle" font-size="10" font-weight="700" fill="{SLATE_600}">104,5°</text>

  <!-- Bottom: CH4 (non-polar tetrahedral) -->
  <rect x="272" y="188" width="210" height="90" rx="8" fill="#F8FAFC" stroke="#C7D2FE" stroke-width="1.2"/>
  <text x="377" y="204" text-anchor="middle" font-size="11" font-weight="700" fill="{INDIGO}">CH₄: CHT không phân cực (tứ diện)</text>
  <line x1="377" y1="242" x2="377" y2="216" stroke="{INDIGO}" stroke-width="2.2"/>
  <line x1="377" y1="242" x2="334" y2="242" stroke="{INDIGO}" stroke-width="2.2"/>
  <line x1="377" y1="242" x2="420" y2="242" stroke="{INDIGO}" stroke-width="2.2"/>
  <line x1="377" y1="242" x2="377" y2="268" stroke="{INDIGO}" stroke-width="2.2"/>
  {atom_ball(377, 242, 13, SLATE_700, "C", "#FFFFFF", "#FFFFFF", 11)}
  {atom_ball(377, 214, 9.5, INDIGO, "H", "#FFFFFF", "#FFFFFF", 9.5)}
  {atom_ball(330, 242, 9.5, INDIGO, "H", "#FFFFFF", "#FFFFFF", 9.5)}
  {atom_ball(424, 242, 9.5, INDIGO, "H", "#FFFFFF", "#FFFFFF", 9.5)}
  {atom_ball(377, 268, 9.5, INDIGO, "H", "#FFFFFF", "#FFFFFF", 9.5)}
  <text x="444" y="234" font-size="10" font-weight="700" fill="{SLATE_600}">4 cặp e</text>
  <text x="444" y="248" font-size="10" font-weight="700" fill="{SLATE_600}">dùng chung</text>

  <rect x="272" y="286" width="210" height="48" rx="8" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
  <text x="377" y="305" text-anchor="middle" font-size="11" font-weight="700" fill="{BLUE_DARK}">Dùng chung cặp e (đạt Octet)</text>
  <text x="377" y="323" text-anchor="middle" font-size="10.5" font-weight="600" fill="{SLATE_700}">Δχ &lt; 0,4: không cực · 0,4–1,7: phân cực</text>

  <!-- Panel 3: Liên kết Hydrogen giữa các phân tử H2O -->
  <rect x="506" y="52" width="234" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(623, 72, "3. LIÊN KẾT HYDROGEN (H₂O)", 212, 24, "#ECFDF5", EMERALD_DARK, "#A7F3D0", 11.5)}

  <!-- 3 H2O molecules linked by dashed emerald H-bonds -->
  <!-- Mol 1 (top-left) -->
  <line x1="560" y1="132" x2="532" y2="156" stroke="{BLUE}" stroke-width="2.4"/>
  <line x1="560" y1="132" x2="594" y2="132" stroke="{BLUE}" stroke-width="2.4"/>
  <!-- Mol 2 (middle-right) -->
  <line x1="654" y1="132" x2="686" y2="112" stroke="{BLUE}" stroke-width="2.4"/>
  <line x1="654" y1="132" x2="668" y2="168" stroke="{BLUE}" stroke-width="2.4"/>
  <!-- Mol 3 (bottom) -->
  <line x1="628" y1="228" x2="596" y2="246" stroke="{BLUE}" stroke-width="2.4"/>
  <line x1="628" y1="228" x2="664" y2="246" stroke="{BLUE}" stroke-width="2.4"/>

  <!-- Hydrogen bonds (dashed emerald/teal) -->
  <line x1="604" y1="132" x2="639" y2="132" stroke="{EMERALD}" stroke-width="3.2" stroke-dasharray="4 3"/>
  <line x1="664" y1="178" x2="636" y2="215" stroke="{EMERALD}" stroke-width="3.2" stroke-dasharray="4 3"/>

  <!-- Atoms -->
  {atom_ball(560, 132, 14, ROSE, "O", "#FFFFFF", "#FFFFFF", 11.5)}
  {atom_ball(532, 156, 10.5, BLUE, "H", "#FFFFFF", "#FFFFFF", 10)}
  {atom_ball(594, 132, 10.5, BLUE, "H", "#FFFFFF", "#FFFFFF", 10)}

  {atom_ball(654, 132, 14, ROSE, "O", "#FFFFFF", "#FFFFFF", 11.5)}
  {atom_ball(686, 112, 10.5, BLUE, "H", "#FFFFFF", "#FFFFFF", 10)}
  {atom_ball(668, 168, 10.5, BLUE, "H", "#FFFFFF", "#FFFFFF", 10)}

  {atom_ball(628, 228, 14, ROSE, "O", "#FFFFFF", "#FFFFFF", 11.5)}
  {atom_ball(596, 246, 10.5, BLUE, "H", "#FFFFFF", "#FFFFFF", 10)}
  {atom_ball(664, 246, 10.5, BLUE, "H", "#FFFFFF", "#FFFFFF", 10)}

  <!-- Labels -->
  <text x="622" y="116" text-anchor="middle" font-size="10.5" font-weight="800" fill="{EMERALD_DARK}">LK Hydrogen</text>
  <text x="622" y="150" text-anchor="middle" font-size="10" font-weight="700" fill="{EMERALD_DARK}">(δ⁺)···(δ⁻)</text>
  <text x="560" y="198" text-anchor="middle" font-size="10.5" font-weight="700" fill="{TEAL_DARK}">O–H···O</text>
  <text x="560" y="212" text-anchor="middle" font-size="10" font-weight="600" fill="{SLATE_600}">(liên phân tử)</text>

  <rect x="518" y="268" width="210" height="66" rx="8" fill="#ECFDF5" stroke="#A7F3D0" stroke-width="1.2"/>
  <text x="623" y="286" text-anchor="middle" font-size="11" font-weight="700" fill="{EMERALD_DARK}">Điều kiện: H gắn F, O, N</text>
  <text x="623" y="304" text-anchor="middle" font-size="10.5" font-weight="600" fill="{SLATE_700}">Yếu hơn Ion/CHT, mạnh hơn VdW</text>
  <text x="623" y="322" text-anchor="middle" font-size="10.5" font-weight="700" fill="{TEAL_DARK}">⇒ Tăng mạnh t°sôi (H₂O: 100°C)</text>
'''
    return wrap_svg(
        10,
        "SO SÁNH LIÊN KẾT ION, CỘNG HÓA TRỊ & LIÊN KẾT HYDROGEN",
        body,
        "Độ bền liên kết: Liên kết Ion / Cộng hóa trị  ≫  Liên kết Hydrogen (F, O, N)  >  Tương tác Van der Waals",
    )


def diag_chem_10_kntt_3() -> str:
    """Sơ đồ thăng bằng electron & Giản đồ biến thiên Enthalpy (tỏa nhiệt ΔH<0 vs thu nhiệt ΔH>0)."""
    body = f'''
  <!-- Left Panel: Thăng bằng electron -->
  <rect x="20" y="52" width="352" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(196, 72, "1. CÂN BẰNG OXI HÓA – KHỬ (THĂNG BẰNG e)", 318, 24, "#EEF2FF", INDIGO, "#C7D2FE", 11.5)}

  <!-- Balanced Reaction Display -->
  <rect x="32" y="96" width="328" height="58" rx="8" fill="{SLATE_50}" stroke="{SLATE_300}" stroke-width="1.2"/>
  <text x="196" y="136" text-anchor="middle" font-size="14" font-weight="800" fill="{NAVY}">Cu + 4HNO₃ → Cu(NO₃)₂ + 2NO₂↑ + 2H₂O</text>
  <!-- Oxidation numbers above -->
  <text x="65" y="114" text-anchor="middle" font-size="11.5" font-weight="800" fill="{ROSE}">0</text>
  <text x="119" y="114" text-anchor="middle" font-size="11.5" font-weight="800" fill="{BLUE}">+5</text>
  <text x="180" y="114" text-anchor="middle" font-size="11.5" font-weight="800" fill="{ROSE}">+2</text>
  <text x="266" y="114" text-anchor="middle" font-size="11.5" font-weight="800" fill="{BLUE}">+4</text>

  <!-- Half-reactions box -->
  <rect x="32" y="164" width="328" height="106" rx="8" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.2"/>
  <!-- Oxidation row -->
  <rect x="42" y="174" width="36" height="36" rx="6" fill="#FFF1F2" stroke="{ROSE}" stroke-width="1.5"/>
  <text x="60" y="197" text-anchor="middle" font-size="13" font-weight="800" fill="{ROSE}">× 1</text>
  <text x="90" y="190" font-size="12.5" font-weight="800" fill="{ROSE}">Cu⁰  →  Cu⁺² + 2e</text>
  <text x="90" y="207" font-size="10.5" font-weight="700" fill="{SLATE_600}">Cu: Chất khử (nhường e, số oxi hóa tăng)</text>

  <!-- Reduction row -->
  <rect x="42" y="222" width="36" height="36" rx="6" fill="#EFF6FF" stroke="{BLUE}" stroke-width="1.5"/>
  <text x="60" y="245" text-anchor="middle" font-size="13" font-weight="800" fill="{BLUE}">× 2</text>
  <text x="90" y="238" font-size="12.5" font-weight="800" fill="{BLUE}">N⁺⁵ + 1e  →  N⁺⁴</text>
  <text x="90" y="255" font-size="10.5" font-weight="700" fill="{SLATE_600}">HNO₃: Chất oxi hóa (nhận e, số oxi hóa giảm)</text>

  <!-- Mnemonic strip -->
  <rect x="32" y="280" width="328" height="54" rx="8" fill="#ECFDF5" stroke="#A7F3D0" stroke-width="1.2"/>
  <text x="196" y="300" text-anchor="middle" font-size="12" font-weight="800" fill="{EMERALD_DARK}">Quy tắc vàng: "KHỬ CHO – O NHẬN"</text>
  <text x="196" y="320" text-anchor="middle" font-size="11.5" font-weight="700" fill="{TEAL_DARK}">∑e nhường = ∑e nhận  |  Khử tăng – O giảm</text>

  <!-- Right Panel: Giản đồ Enthalpy -->
  <rect x="384" y="52" width="356" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(562, 72, "2. GIẢN ĐỒ BIẾN THIÊN ENTHALPY (ΔᵣH°)", 306, 24, "#FFFBEB", AMBER_DARK, "#FDE68A", 11.5)}

  <!-- Sub-panel A: Exothermic (Tỏa nhiệt, ΔH < 0) -->
  <rect x="396" y="96" width="160" height="238" rx="8" fill="#FFF1F2" fill-opacity="0.45" stroke="#FECDD3" stroke-width="1.2"/>
  <text x="476" y="114" text-anchor="middle" font-size="11.5" font-weight="800" fill="{ROSE}">TỎA NHIỆT (ΔᵣH &lt; 0)</text>
  <!-- Y axis H -->
  {arrow(416, 272, 416, 128, SLATE_600, "arr-slate", 1.8)}
  <text x="406" y="138" font-size="11" font-weight="700" fill="{SLATE_700}">H</text>
  <!-- Reactant level (high) -->
  <line x1="428" y1="158" x2="480" y2="158" stroke="{NAVY}" stroke-width="3"/>
  <text x="454" y="150" text-anchor="middle" font-size="10.5" font-weight="700" fill="{NAVY}">Chất đầu</text>
  <!-- Product level (low) -->
  <line x1="486" y1="244" x2="544" y2="244" stroke="{ROSE}" stroke-width="3"/>
  <text x="515" y="260" text-anchor="middle" font-size="10.5" font-weight="700" fill="{ROSE}">Sản phẩm</text>
  <!-- Dashed connector & Down arrow -->
  <line x1="480" y1="158" x2="516" y2="158" stroke="{SLATE_400}" stroke-width="1.2" stroke-dasharray="3 2"/>
  {arrow(508, 160, 508, 240, ROSE, "arr-rose", 2.6)}
  <text x="515" y="198" font-size="10.5" font-weight="800" fill="{ROSE}">ΔH &lt; 0</text>
  <text x="515" y="212" font-size="9.5" font-weight="700" fill="{ROSE_DARK}">Tỏa nhiệt</text>
  <text x="476" y="294" text-anchor="middle" font-size="10.5" font-weight="700" fill="{SLATE_700}">VD: Đốt cháy C, CH₄,</text>
  <text x="476" y="310" text-anchor="middle" font-size="10.5" font-weight="700" fill="{SLATE_700}">CaO + H₂O (nóng lên)</text>
  <text x="476" y="326" text-anchor="middle" font-size="10" font-weight="700" fill="{ROSE}">H(SP) &lt; H(CĐ)</text>

  <!-- Sub-panel B: Endothermic (Thu nhiệt, ΔH > 0) -->
  <rect x="568" y="96" width="160" height="238" rx="8" fill="#EFF6FF" fill-opacity="0.55" stroke="#BFDBFE" stroke-width="1.2"/>
  <text x="648" y="114" text-anchor="middle" font-size="11.5" font-weight="800" fill="{BLUE}">THU NHIỆT (ΔᵣH &gt; 0)</text>
  <!-- Y axis H -->
  {arrow(588, 272, 588, 128, SLATE_600, "arr-slate", 1.8)}
  <text x="578" y="138" font-size="11" font-weight="700" fill="{SLATE_700}">H</text>
  <!-- Reactant level (low) -->
  <line x1="600" y1="244" x2="652" y2="244" stroke="{NAVY}" stroke-width="3"/>
  <text x="626" y="260" text-anchor="middle" font-size="10.5" font-weight="700" fill="{NAVY}">Chất đầu</text>
  <!-- Product level (high) -->
  <line x1="658" y1="158" x2="716" y2="158" stroke="{BLUE}" stroke-width="3"/>
  <text x="687" y="150" text-anchor="middle" font-size="10.5" font-weight="700" fill="{BLUE}">Sản phẩm</text>
  <!-- Dashed connector & Up arrow -->
  <line x1="652" y1="244" x2="688" y2="244" stroke="{SLATE_400}" stroke-width="1.2" stroke-dasharray="3 2"/>
  {arrow(680, 242, 680, 162, BLUE, "arr-blue", 2.6)}
  <text x="687" y="198" font-size="10.5" font-weight="800" fill="{BLUE}">ΔH &gt; 0</text>
  <text x="687" y="212" font-size="9.5" font-weight="700" fill="{BLUE_DARK}">Thu nhiệt</text>
  <text x="648" y="294" text-anchor="middle" font-size="10.5" font-weight="700" fill="{SLATE_700}">VD: Nung vôi CaCO₃,</text>
  <text x="648" y="310" text-anchor="middle" font-size="10.5" font-weight="700" fill="{SLATE_700}">hòa tan NH₄NO₃ (lạnh)</text>
  <text x="648" y="326" text-anchor="middle" font-size="10" font-weight="700" fill="{BLUE}">H(SP) &gt; H(CĐ)</text>
'''
    return wrap_svg(
        10,
        "SƠ ĐỒ THĂNG BẰNG ELECTRON & GIẢN ĐỒ ENTHALPY (ΔᵣH°)",
        body,
        "Phản ứng tỏa nhiệt (ΔᵣH° < 0) thường tự diễn ra thuận lợi hơn phản ứng thu nhiệt (ΔᵣH° > 0)",
    )


def diag_chem_10_ctst_3() -> str:
    """Hai cách tính ΔrH°298: theo nhiệt tạo thành ΔfH° (SP − CĐ) vs năng lượng liên kết Eb (CĐ − SP)."""
    body = f'''
  <!-- Shared reaction banner -->
  <rect x="20" y="52" width="720" height="34" rx="8" fill="#F8FAFC" stroke="{SLATE_300}" stroke-width="1.2"/>
  <text x="380" y="74" text-anchor="middle" font-size="13" font-weight="800" fill="{NAVY}">Phản ứng chuẩn minh họa:   H₂(g)  +  Cl₂(g)  →  2HCl(g)    (25°C, 1 bar)</text>

  <!-- Left Panel: Cách 1 - Nhiệt tạo thành chuẩn ΔfH° -->
  <rect x="20" y="96" width="350" height="248" rx="10" fill="#FFFFFF" stroke="{EMERALD}" stroke-width="1.6"/>
  {pill(195, 116, "CÁCH 1: THEO NHIỆT TẠO THÀNH Δ_f H°₂₉₈", 316, 24, "#ECFDF5", EMERALD_DARK, "#A7F3D0", 11.5)}

  <rect x="34" y="136" width="322" height="44" rx="8" fill="#ECFDF5" stroke="{EMERALD}" stroke-width="1.4"/>
  <text x="195" y="155" text-anchor="middle" font-size="13" font-weight="800" fill="{EMERALD_DARK}">ΔᵣH°₂₉₈ = ∑ Δ_f H°(Sản phẩm) − ∑ Δ_f H°(Chất đầu)</text>
  <text x="195" y="173" text-anchor="middle" font-size="11" font-weight="700" fill="{TEAL_DARK}">Nhớ nhanh:  SAU trừ TRƯỚC  (SP − CĐ)</text>

  <!-- Energy cycle boxes -->
  <rect x="40" y="192" width="136" height="58" rx="8" fill="{SLATE_50}" stroke="{SLATE_300}" stroke-width="1.2"/>
  <text x="108" y="210" text-anchor="middle" font-size="11" font-weight="700" fill="{SLATE_700}">Chất đầu (CĐ)</text>
  <text x="108" y="226" text-anchor="middle" font-size="10.5" font-weight="600" fill="{SLATE_600}">Δ_f H°(H₂) = 0</text>
  <text x="108" y="242" text-anchor="middle" font-size="10.5" font-weight="600" fill="{SLATE_600}">Δ_f H°(Cl₂) = 0</text>

  {arrow(180, 221, 212, 221, EMERALD, "arr-emerald", 2.2)}

  <rect x="216" y="192" width="140" height="58" rx="8" fill="#ECFDF5" stroke="#A7F3D0" stroke-width="1.2"/>
  <text x="286" y="210" text-anchor="middle" font-size="11" font-weight="700" fill="{EMERALD_DARK}">Sản phẩm (SP)</text>
  <text x="286" y="228" text-anchor="middle" font-size="11" font-weight="700" fill="{EMERALD_DARK}">2 × Δ_f H°(HCl)</text>
  <text x="286" y="244" text-anchor="middle" font-size="10.5" font-weight="600" fill="{SLATE_700}">= 2 × (−92,3) kJ</text>

  <!-- Calculation & Note -->
  <rect x="34" y="260" width="322" height="72" rx="8" fill="{SLATE_50}" stroke="{SLATE_200}" stroke-width="1.2"/>
  <text x="195" y="280" text-anchor="middle" font-size="11.5" font-weight="800" fill="{NAVY}">ΔᵣH°₂₉₈ = 2×(−92,3) − (0 + 0) = −184,6 kJ</text>
  <text x="195" y="300" text-anchor="middle" font-size="10.5" font-weight="700" fill="{ROSE}">★ Lưu ý: Đơn chất bền ở đk chuẩn có Δ_f H° = 0</text>
  <text x="195" y="318" text-anchor="middle" font-size="10.5" font-weight="600" fill="{SLATE_600}">(Áp dụng cho mọi thể rắn, lỏng, khí — cần nhân hệ số tỉ lượng)</text>

  <!-- Right Panel: Cách 2 - Năng lượng liên kết Eb -->
  <rect x="390" y="96" width="350" height="248" rx="10" fill="#FFFFFF" stroke="{INDIGO}" stroke-width="1.6"/>
  {pill(565, 116, "CÁCH 2: THEO NĂNG LƯỢNG LIÊN KẾT E_b", 316, 24, "#EEF2FF", INDIGO, "#C7D2FE", 11.5)}

  <rect x="404" y="136" width="322" height="44" rx="8" fill="#EEF2FF" stroke="{INDIGO}" stroke-width="1.4"/>
  <text x="565" y="155" text-anchor="middle" font-size="13" font-weight="800" fill="{INDIGO}">ΔᵣH°₂₉₈ = ∑ E_b(Chất đầu) − ∑ E_b(Sản phẩm)</text>
  <text x="565" y="173" text-anchor="middle" font-size="11" font-weight="700" fill="{BLUE_DARK}">Nhớ nhanh:  TRƯỚC trừ SAU  (Phá vỡ − Tạo thành)</text>

  <!-- Bond breaking vs forming visual -->
  <rect x="410" y="192" width="142" height="58" rx="8" fill="#FFF1F2" stroke="#FECDD3" stroke-width="1.2"/>
  <text x="481" y="209" text-anchor="middle" font-size="11" font-weight="700" fill="{ROSE}">Phá vỡ LK (+ thu)</text>
  <text x="481" y="226" text-anchor="middle" font-size="11" font-weight="700" fill="{SLATE_700}">H—H (436) + Cl—Cl (243)</text>
  <text x="481" y="242" text-anchor="middle" font-size="11" font-weight="800" fill="{ROSE}">= +679 kJ</text>

  {arrow(556, 221, 582, 221, INDIGO, "arr-indigo", 2.2)}

  <rect x="586" y="192" width="140" height="58" rx="8" fill="#ECFDF5" stroke="#A7F3D0" stroke-width="1.2"/>
  <text x="656" y="209" text-anchor="middle" font-size="11" font-weight="700" fill="{EMERALD_DARK}">Tạo LK mới (− tỏa)</text>
  <text x="656" y="226" text-anchor="middle" font-size="11" font-weight="700" fill="{SLATE_700}">2 × H—Cl (432)</text>
  <text x="656" y="242" text-anchor="middle" font-size="11" font-weight="800" fill="{EMERALD_DARK}">= −864 kJ</text>

  <!-- Calculation & Note -->
  <rect x="404" y="260" width="322" height="72" rx="8" fill="{SLATE_50}" stroke="{SLATE_200}" stroke-width="1.2"/>
  <text x="565" y="280" text-anchor="middle" font-size="11.5" font-weight="800" fill="{NAVY}">ΔᵣH°₂₉₈ = (436 + 243) − 2×432 = −185 kJ</text>
  <text x="565" y="300" text-anchor="middle" font-size="10.5" font-weight="700" fill="{INDIGO}">★ Chỉ áp dụng khi tất cả chất ở thể khí (g) &amp; LK cộng hóa trị</text>
  <text x="565" y="318" text-anchor="middle" font-size="10.5" font-weight="600" fill="{SLATE_600}">(Phải đếm ĐỦ số liên kết đơn, đôi, ba trong mỗi phân tử)</text>
'''
    return wrap_svg(
        10,
        "HAI CÁCH TÍNH BIẾN THIÊN ENTHALPY CHUẨN ΔᵣH°₂₉₈",
        body,
        "Cẩn thận ngược dấu:  Δ_f H° lấy (Sản phẩm − Chất đầu)   ≠   Năng lượng liên kết E_b lấy (Chất đầu − Sản phẩm)",
    )


def diag_chem_10_kntt_4() -> str:
    """Giản đồ năng lượng hoạt hóa Ea (có và không xúc tác) & 5 yếu tố tăng tốc độ phản ứng."""
    # Energy profile coordinates inside left panel [24..392, 54..344]
    # Reactants at y=198, Products at y=276; Uncatalyzed peak at y=108; Catalyzed peak at y=156
    body = f'''
  <!-- Left Panel: Giản đồ năng lượng hoạt hóa Ea -->
  <rect x="20" y="52" width="376" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(208, 72, "1. NĂNG LƯỢNG HOẠT HÓA Eₐ & VAI TRÒ XÚC TÁC", 342, 24, "#FFF1F2", ROSE_DARK, "#FECDD3", 11.5)}

  <!-- Axes -->
  {arrow(52, 308, 376, 308, SLATE_600, "arr-slate", 1.8)}
  {arrow(52, 308, 52, 96, SLATE_600, "arr-slate", 1.8)}
  <text x="372" y="326" text-anchor="end" font-size="11" font-weight="700" fill="{SLATE_600}">Tiến trình phản ứng</text>
  <text x="36" y="108" font-size="11" font-weight="700" fill="{SLATE_700}">E</text>

  <!-- Reactant & Product level reference lines -->
  <line x1="56" y1="202" x2="296" y2="202" stroke="{SLATE_400}" stroke-width="1.3" stroke-dasharray="4 3"/>
  <line x1="252" y1="274" x2="366" y2="274" stroke="{SLATE_400}" stroke-width="1.3" stroke-dasharray="4 3"/>

  <!-- Uncatalyzed curve (high peak) -->
  <path d="M 62 202 L 106 202 C 148 202, 166 106, 206 106 C 246 106, 266 274, 306 274 L 358 274"
        fill="none" stroke="{ROSE}" stroke-width="3"/>
  <!-- Catalyzed curve (lower peak, dashed emerald) -->
  <path d="M 106 202 C 148 202, 168 156, 206 156 C 244 156, 266 274, 306 274"
        fill="none" stroke="{EMERALD}" stroke-width="3" stroke-dasharray="7 4"/>

  <!-- Ea arrows -->
  <line x1="180" y1="106" x2="212" y2="106" stroke="{ROSE}" stroke-width="1.2" stroke-dasharray="3 2"/>
  {arrow(182, 202, 182, 108, ROSE, "arr-rose", 2.0)}
  <text x="174" y="148" text-anchor="end" font-size="11.5" font-weight="800" fill="{ROSE}">Eₐ</text>
  <text x="174" y="162" text-anchor="end" font-size="10" font-weight="700" fill="{ROSE_DARK}">(không XT)</text>

  {arrow(214, 202, 214, 158, EMERALD, "arr-emerald", 2.0)}
  <text x="222" y="182" font-size="11.5" font-weight="800" fill="{EMERALD_DARK}">Eₐ' &lt; Eₐ</text>

  <!-- ΔH arrow (unchanged!) -->
  {arrow(284, 204, 284, 272, BLUE, "arr-blue", 2.2)}
  <text x="292" y="236" font-size="11" font-weight="800" fill="{BLUE}">ΔᵣH</text>
  <text x="292" y="250" font-size="9.5" font-weight="700" fill="{BLUE_DARK}">(không đổi)</text>

  <!-- Labels -->
  <text x="86" y="194" text-anchor="middle" font-size="11" font-weight="800" fill="{NAVY}">Chất đầu</text>
  <text x="334" y="266" text-anchor="middle" font-size="11" font-weight="800" fill="{NAVY}">Sản phẩm</text>
  <text x="290" y="114" font-size="10.5" font-weight="700" fill="{ROSE}">Không xúc tác</text>
  <text x="290" y="132" font-size="10.5" font-weight="700" fill="{EMERALD_DARK}">Có xúc tác (hạ Eₐ)</text>

  <!-- Right Panel: 5 yếu tố tăng tốc độ phản ứng -->
  <rect x="408" y="52" width="332" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(574, 72, "2. NĂM YẾU TỐ TĂNG TỐC ĐỘ PHẢN ỨNG", 300, 24, "#ECFDF5", EMERALD_DARK, "#A7F3D0", 11.5)}

  <!-- 5 factor rows -->
  <rect x="422" y="94" width="304" height="42" rx="8" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.2"/>
  <circle cx="442" cy="115" r="12" fill="{BLUE}"/><text x="442" y="119" text-anchor="middle" font-size="12" font-weight="800" fill="#FFFFFF">1</text>
  <text x="462" y="112" font-size="11.5" font-weight="800" fill="{BLUE_DARK}">Nồng độ (C ↑ ⇒ v ↑)</text>
  <text x="462" y="128" font-size="10.5" font-weight="600" fill="{SLATE_700}">Tăng va chạm hiệu quả · v = k·C_Aᵃ·C_Bᵇ</text>

  <rect x="422" y="142" width="304" height="42" rx="8" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.2"/>
  <circle cx="442" cy="163" r="12" fill="{TEAL}"/><text x="442" y="167" text-anchor="middle" font-size="12" font-weight="800" fill="#FFFFFF">2</text>
  <text x="462" y="160" font-size="11.5" font-weight="800" fill="{TEAL_DARK}">Áp suất (P ↑ ⇒ v ↑ với chất khí)</text>
  <text x="462" y="176" font-size="10.5" font-weight="600" fill="{SLATE_700}">Nén khí làm tăng mật độ phân tử khí</text>

  <rect x="422" y="190" width="304" height="42" rx="8" fill="#FFF1F2" stroke="#FECDD3" stroke-width="1.2"/>
  <circle cx="442" cy="211" r="12" fill="{ROSE}"/><text x="442" y="215" text-anchor="middle" font-size="12" font-weight="800" fill="#FFFFFF">3</text>
  <text x="462" y="208" font-size="11.5" font-weight="800" fill="{ROSE_DARK}">Nhiệt độ (T ↑ ⇒ v ↑ mạnh)</text>
  <text x="462" y="224" font-size="10.5" font-weight="600" fill="{SLATE_700}">Van't Hoff: v₂ / v₁ = γ^((T₂ − T₁)/10)  (γ = 2–4)</text>

  <rect x="422" y="238" width="304" height="42" rx="8" fill="#FFFBEB" stroke="#FDE68A" stroke-width="1.2"/>
  <circle cx="442" cy="259" r="12" fill="{AMBER}"/><text x="442" y="263" text-anchor="middle" font-size="12" font-weight="800" fill="#FFFFFF">4</text>
  <text x="462" y="256" font-size="11.5" font-weight="800" fill="{AMBER_DARK}">Diện tích bề mặt (S ↑ ⇒ v ↑ chất rắn)</text>
  <text x="462" y="272" font-size="10.5" font-weight="600" fill="{SLATE_700}">Nghiền nhỏ/chẻ củi tăng vùng tiếp xúc</text>

  <rect x="422" y="286" width="304" height="48" rx="8" fill="#ECFDF5" stroke="#A7F3D0" stroke-width="1.2"/>
  <circle cx="442" cy="310" r="12" fill="{EMERALD}"/><text x="442" y="314" text-anchor="middle" font-size="12" font-weight="800" fill="#FFFFFF">5</text>
  <text x="462" y="305" font-size="11.5" font-weight="800" fill="{EMERALD_DARK}">Chất xúc tác (Giảm Eₐ ⇒ v ↑ mạnh)</text>
  <text x="462" y="323" font-size="10.5" font-weight="600" fill="{SLATE_700}">Không bị tiêu hao sau phản ứng, không đổi ΔᵣH</text>
'''
    return wrap_svg(
        10,
        "NĂNG LƯỢNG HOẠT HÓA Eₐ & 5 YẾU TỐ ẢNH HƯỞNG TỐC ĐỘ PHẢN ỨNG",
        body,
        "Tốc độ trung bình v̄ = −ΔC_chất đầu / Δt = +ΔC_sản phẩm / Δt  ·  Xúc tác mở lối đi có Eₐ thấp hơn",
    )


def diag_chem_10_cd_4() -> str:
    """Quy luật nhóm Halogen (F2→Cl2→Br2→I2: trạng thái, màu, tính oxi hóa, tính acid HX) & bảng kết tủa AgX."""
    # 4 Halogen columns
    halogens = [
        ("F₂", "Khí", "Lục nhạt", "#D9F99D", "#3F6212", "HF (yếu)", "AgF", "Tan (ko ↓)", "#F8FAFC", SLATE_500),
        ("Cl₂", "Khí", "Vàng lục", "#FEF08A", "#854D0E", "HCl (mạnh)", "AgCl", "↓ Trắng", "#FFFFFF", SLATE_700),
        ("Br₂", "Lỏng", "Nâu đỏ", "#FCA5A5", "#991B1B", "HBr (mạnh)", "AgBr", "↓ Vàng nhạt", "#FEF9C3", AMBER_DARK),
        ("I₂", "Rắn", "Đen tím", "#DDD6FE", "#5B21B6", "HI (mạnh nhất)", "AgI", "↓ Vàng đậm", "#FDE047", AMBER_DARK),
    ]
    cols_svg = []
    for i, (sym, state, color_name, swatch, sw_fg, hx, agx, ppt, ppt_bg, ppt_fg) in enumerate(halogens):
        x = 34 + i * 116
        cols_svg.append(f'''
  <rect x="{x}" y="84" width="106" height="94" rx="8" fill="{swatch}" fill-opacity="0.7" stroke="{sw_fg}" stroke-width="1.6"/>
  <text x="{x + 53}" y="110" text-anchor="middle" font-size="18" font-weight="800" fill="{sw_fg}">{sym}</text>
  <text x="{x + 53}" y="130" text-anchor="middle" font-size="11.5" font-weight="700" fill="{SLATE_900}">Thể: {state}</text>
  <text x="{x + 53}" y="148" text-anchor="middle" font-size="11" font-weight="700" fill="{sw_fg}">{color_name}</text>
  <text x="{x + 53}" y="168" text-anchor="middle" font-size="10.5" font-weight="700" fill="{SLATE_700}">{hx}</text>

  <!-- AgX precipitation cell -->
  <rect x="{x}" y="256" width="106" height="72" rx="8" fill="{ppt_bg}" stroke="{SLATE_300}" stroke-width="1.4"/>
  <text x="{x + 53}" y="278" text-anchor="middle" font-size="13" font-weight="800" fill="{NAVY}">{agx}</text>
  <text x="{x + 53}" y="300" text-anchor="middle" font-size="11.5" font-weight="800" fill="{ppt_fg}">{ppt}</text>
  <text x="{x + 53}" y="318" text-anchor="middle" font-size="10" font-weight="600" fill="{SLATE_500}">+ AgNO₃</text>
''')

    body = f'''
  <!-- Left main section: Halogen cards & Trends -->
  <rect x="20" y="52" width="484" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="262" y="72" text-anchor="middle" font-size="12.5" font-weight="800" fill="{NAVY}">QUY LUẬT NHÓM HALOGEN (VIIA — ns²np⁵) &amp; NHẬN BIẾT ION X⁻</text>

  {"".join(cols_svg)}

  <!-- Trend bars between halogen cards and AgX table -->
  <!-- Trend 1: Oxidizing power decreases -->
  <rect x="34" y="186" width="454" height="24" rx="6" fill="#FFF1F2" stroke="#FECDD3" stroke-width="1"/>
  {arrow(46, 198, 476, 198, ROSE, "arr-rose", 2.2)}
  <rect x="122" y="188" width="276" height="20" rx="4" fill="#FFF1F2"/>
  <text x="260" y="202" text-anchor="middle" font-size="11" font-weight="800" fill="{ROSE}">Tính OXI HÓA giảm dần:  F₂ &gt; Cl₂ &gt; Br₂ &gt; I₂</text>

  <!-- Trend 2: Acid strength & boiling point increase -->
  <rect x="34" y="216" width="454" height="24" rx="6" fill="#ECFDF5" stroke="#A7F3D0" stroke-width="1"/>
  {arrow(46, 228, 476, 228, EMERALD, "arr-emerald", 2.2)}
  <rect x="92" y="218" width="336" height="20" rx="4" fill="#ECFDF5"/>
  <text x="260" y="232" text-anchor="middle" font-size="11" font-weight="800" fill="{EMERALD_DARK}">t°sôi, t°nc X₂ tăng  &amp;  Tính ACID tăng: HF &lt; HCl &lt; HBr &lt; HI</text>

  <text x="262" y="250" text-anchor="middle" font-size="10.5" font-weight="700" fill="{SLATE_600}">Thuốc thử nhận biết ion Halide (F⁻, Cl⁻, Br⁻, I⁻): Dung dịch AgNO₃</text>

  <!-- Right Panel: Key Reactions & Exceptions -->
  <rect x="516" y="52" width="224" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(628, 72, "PHẢN ỨNG TRỌNG TÂM", 190, 24, "#EEF2FF", INDIGO, "#C7D2FE", 11.5)}

  <rect x="528" y="94" width="200" height="72" rx="8" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.2"/>
  <text x="628" y="112" text-anchor="middle" font-size="11" font-weight="800" fill="{BLUE_DARK}">1. Đẩy Halogen yếu hơn</text>
  <text x="628" y="130" text-anchor="middle" font-size="11" font-weight="700" fill="{SLATE_700}">Cl₂ + 2NaBr → 2NaCl + Br₂</text>
  <text x="628" y="147" text-anchor="middle" font-size="11" font-weight="700" fill="{SLATE_700}">Br₂ + 2NaI → 2NaBr + I₂</text>
  <text x="628" y="161" text-anchor="middle" font-size="9.5" font-weight="700" fill="{ROSE}">(F₂ bốc cháy với H₂O, không đẩy)</text>

  <rect x="528" y="174" width="200" height="74" rx="8" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.2"/>
  <text x="628" y="192" text-anchor="middle" font-size="11" font-weight="800" fill="{TEAL_DARK}">2. Nước Javel &amp; Tẩy trắng</text>
  <text x="628" y="210" text-anchor="middle" font-size="10.5" font-weight="700" fill="{SLATE_700}">Cl₂ + 2NaOH → NaCl + NaClO</text>
  <text x="628" y="226" text-anchor="middle" font-size="10.5" font-weight="700" fill="{SLATE_700}">+ H₂O (tự oxi hóa – khử)</text>
  <text x="628" y="241" text-anchor="middle" font-size="9.5" font-weight="700" fill="{EMERALD_DARK}">HClO có tính oxi hóa &amp; sát khuẩn</text>

  <rect x="528" y="256" width="200" height="78" rx="8" fill="#FFFBEB" stroke="#FDE68A" stroke-width="1.2"/>
  <text x="628" y="274" text-anchor="middle" font-size="11" font-weight="800" fill="{AMBER_DARK}">3. Tính đặc biệt của HF &amp; I⁻</text>
  <text x="628" y="292" text-anchor="middle" font-size="10.5" font-weight="700" fill="{SLATE_700}">• HF ăn mòn thủy tinh (SiO₂):</text>
  <text x="628" y="308" text-anchor="middle" font-size="10.5" font-weight="700" fill="{NAVY}">SiO₂ + 4HF → SiF₄↑ + 2H₂O</text>
  <text x="628" y="326" text-anchor="middle" font-size="10" font-weight="700" fill="{ROSE}">• Tính khử: F⁻ &lt; Cl⁻ &lt; Br⁻ &lt; I⁻</text>
'''
    return wrap_svg(
        10,
        "QUY LUẬT NHÓM HALOGEN (F₂ → I₂), ACID HX & BẢNG KẾT TỦA AgX",
        body,
        "Từ F₂→I₂: màu đậm dần · t°sôi tăng · oxi hóa giảm · acid HX tăng · AgCl trắng, AgBr vàng nhạt, AgI vàng đậm",
    )


# =============================================================================
# GRADE 11 (8 DIAGRAMS)
# =============================================================================


def diag_chem_11_kntt_1() -> str:
    """Đồ thị tốc độ v_thuận = v_nghịch đạt cân bằng động & Bảng Le Chatelier (T, P, C)."""
    # Left panel graph: x in [56..340] (time t: 0..10), y in [108..276] (rate v: 0..10)
    # t_eq = 5.5, v_eq = 4.5
    def mp(t: float, v: float) -> Tuple[float, float]:
        return (58.0 + t * 28.0, 274.0 - v * 16.0)

    def v_fwd(t: float) -> float:
        return 4.5 + 4.8 * math.exp(-0.75 * t) if t < 5.5 else 4.5 + 4.8 * math.exp(-0.75 * 5.5) * math.exp(-3.0 * (t - 5.5))

    def v_rev(t: float) -> float:
        return 4.5 * (1.0 - math.exp(-0.75 * t)) if t < 5.5 else 4.5 - 4.5 * math.exp(-0.75 * 5.5) * math.exp(-3.0 * (t - 5.5))

    # Even cleaner exact convergence at t_cb = 5.6
    def vf(t: float) -> float:
        return 4.5 + 4.6 * ((1.0 - t / 5.6) ** 2.2) if t <= 5.6 else 4.5

    def vr(t: float) -> float:
        return 4.5 * (1.0 - (1.0 - t / 5.6) ** 2.2) if t <= 5.6 else 4.5

    p_fwd = curve_path(vf, 0.0, 9.8, mp, 90)
    p_rev = curve_path(vr, 0.0, 9.8, mp, 90)
    eq_x, eq_y = mp(5.6, 4.5)

    body = f'''
  <!-- Left Panel: Đồ thị Cân bằng động -->
  <rect x="20" y="52" width="336" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(188, 72, "1. TRẠNG THÁI CÂN BẰNG ĐỘNG (v_t = v_n)", 306, 24, "#EFF6FF", BLUE_DARK, "#BFDBFE", 11.5)}

  <!-- Equilibrium zone tint -->
  <rect x="{eq_x:.1f}" y="106" width="{334 - eq_x:.1f}" height="168" fill="#ECFDF5" fill-opacity="0.55"/>
  <text x="{(eq_x + 334)/2:.1f}" y="124" text-anchor="middle" font-size="11" font-weight="800" fill="{EMERALD_DARK}">Cân bằng động</text>
  <text x="{(eq_x + 334)/2:.1f}" y="139" text-anchor="middle" font-size="10.5" font-weight="700" fill="{TEAL_DARK}">v_t = v_n &gt; 0</text>
  <text x="{(eq_x + 334)/2:.1f}" y="153" text-anchor="middle" font-size="10" font-weight="600" fill="{SLATE_600}">(nồng độ không đổi)</text>

  <!-- Axes -->
  {arrow(58, 274, 344, 274, SLATE_600, "arr-slate", 1.8)}
  {arrow(58, 274, 58, 98, SLATE_600, "arr-slate", 1.8)}
  <text x="342" y="292" text-anchor="end" font-size="11.5" font-weight="700" fill="{SLATE_700}">Thời gian t</text>
  <text x="32" y="110" font-size="11.5" font-weight="700" fill="{SLATE_700}">v</text>

  <!-- Dashed guides at t_cb -->
  <line x1="{eq_x:.1f}" y1="106" x2="{eq_x:.1f}" y2="274" stroke="{EMERALD}" stroke-width="1.6" stroke-dasharray="5 3"/>
  <text x="{eq_x:.1f}" y="291" text-anchor="middle" font-size="11.5" font-weight="800" fill="{EMERALD_DARK}">t_cb</text>
  <text x="48" y="{eq_y + 4:.1f}" text-anchor="end" font-size="10.5" font-weight="700" fill="{EMERALD_DARK}">v_cb</text>

  <!-- Curves -->
  <path d="{p_fwd}" fill="none" stroke="{BLUE}" stroke-width="3"/>
  <path d="{p_rev}" fill="none" stroke="{ROSE}" stroke-width="3"/>
  <circle cx="{eq_x:.1f}" cy="{eq_y:.1f}" r="5.2" fill="{EMERALD}" stroke="#FFFFFF" stroke-width="1.8"/>

  <text x="116" y="138" font-size="11.5" font-weight="800" fill="{BLUE}">v_thuận (giảm)</text>
  <text x="116" y="256" font-size="11.5" font-weight="800" fill="{ROSE}">v_nghịch (tăng)</text>

  <!-- KC Box -->
  <rect x="32" y="302" width="312" height="34" rx="7" fill="{SLATE_50}" stroke="{SLATE_300}" stroke-width="1.1"/>
  <text x="188" y="323" text-anchor="middle" font-size="11.5" font-weight="800" fill="{NAVY}">K_C = [C]ᶜ[D]ᵈ / ([A]ᵃ[B]ᵇ)  (chỉ phụ thuộc T°)</text>

  <!-- Right Panel: Bảng Nguyên lí Le Chatelier -->
  <rect x="368" y="52" width="372" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(554, 72, "2. NGUYÊN LÍ CHUYỂN DỊCH LE CHATELIER", 330, 24, "#ECFDF5", EMERALD_DARK, "#A7F3D0", 11.5)}

  <text x="554" y="102" text-anchor="middle" font-size="11.5" font-weight="700" fill="{SLATE_700}">Xét hệ:  aA(g) + bB(g)  ⇌  cC(g) + dD(g)   (ΔᵣH°)</text>

  <!-- Table header -->
  <rect x="380" y="112" width="348" height="26" rx="6" fill="{NAVY}"/>
  <text x="436" y="129" text-anchor="middle" font-size="11" font-weight="700" fill="#FFFFFF">Yếu tố tác động</text>
  <text x="614" y="129" text-anchor="middle" font-size="11" font-weight="700" fill="#FFFFFF">Chiều chuyển dịch cân bằng (chống lại)</text>

  <!-- Row 1: Nồng độ C -->
  <rect x="380" y="142" width="348" height="44" rx="6" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
  <text x="436" y="160" text-anchor="middle" font-size="11.5" font-weight="800" fill="{BLUE_DARK}">Nồng độ (C)</text>
  <text x="436" y="176" text-anchor="middle" font-size="10" font-weight="600" fill="{SLATE_600}">(chất khí / dd)</text>
  <line x1="494" y1="146" x2="494" y2="182" stroke="#BFDBFE" stroke-width="1"/>
  <text x="504" y="160" font-size="11" font-weight="700" fill="{SLATE_900}">• Tăng [chất đầu] → Chiều THUẬN</text>
  <text x="504" y="177" font-size="11" font-weight="700" fill="{SLATE_900}">• Tăng [sản phẩm] → Chiều NGHỊCH</text>

  <!-- Row 2: Áp suất P -->
  <rect x="380" y="192" width="348" height="44" rx="6" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1"/>
  <text x="436" y="210" text-anchor="middle" font-size="11.5" font-weight="800" fill="{TEAL_DARK}">Áp suất (P)</text>
  <text x="436" y="226" text-anchor="middle" font-size="10" font-weight="600" fill="{SLATE_600}">(chỉ hệ có khí)</text>
  <line x1="494" y1="196" x2="494" y2="232" stroke="#99F6E4" stroke-width="1"/>
  <text x="502" y="210" font-size="10.5" font-weight="700" fill="{SLATE_900}">• Tăng P → Chiều GIẢM tổng mol khí</text>
  <text x="502" y="227" font-size="10" font-weight="700" fill="{SLATE_900}">• Giảm P → TĂNG tổng mol khí (Δn=0: ko đổi)</text>

  <!-- Row 3: Nhiệt độ T -->
  <rect x="380" y="242" width="348" height="44" rx="6" fill="#FFF1F2" stroke="#FECDD3" stroke-width="1"/>
  <text x="436" y="260" text-anchor="middle" font-size="11.5" font-weight="800" fill="{ROSE_DARK}">Nhiệt độ (T°)</text>
  <text x="436" y="276" text-anchor="middle" font-size="10" font-weight="600" fill="{SLATE_600}">(đổi cả K_C)</text>
  <line x1="494" y1="246" x2="494" y2="282" stroke="#FECDD3" stroke-width="1"/>
  <text x="504" y="260" font-size="11" font-weight="700" fill="{ROSE_DARK}">• Tăng T° → Chiều THU NHIỆT (ΔH &gt; 0)</text>
  <text x="504" y="277" font-size="11" font-weight="700" fill="{BLUE_DARK}">• Giảm T° → Chiều TỎA NHIỆT (ΔH &lt; 0)</text>

  <!-- Row 4: Chất xúc tác -->
  <rect x="380" y="292" width="348" height="42" rx="6" fill="#FFFBEB" stroke="#FDE68A" stroke-width="1.2"/>
  <text x="436" y="317" text-anchor="middle" font-size="11.5" font-weight="800" fill="{AMBER_DARK}">Xúc tác</text>
  <line x1="494" y1="296" x2="494" y2="330" stroke="#FDE68A" stroke-width="1"/>
  <text x="504" y="310" font-size="11" font-weight="800" fill="{AMBER_DARK}">KHÔNG làm chuyển dịch cân bằng!</text>
  <text x="502" y="326" font-size="10" font-weight="600" fill="{SLATE_700}">(Tăng đều v_t &amp; v_n ⇒ đạt CB nhanh hơn)</text>
'''
    return wrap_svg(
        11,
        "CÂN BẰNG HÓA HỌC & NGUYÊN LÍ CHUYỂN DỊCH CÂN BẰNG LE CHATELIER",
        body,
        "Tăng T → chiều Thu · Tăng P → giảm mol khí · Chất rắn không ghi vào K_C · Xúc tác không dịch chuyển CB",
    )


def diag_chem_11_titration() -> str:
    """Đường cong chuẩn độ Acid mạnh–Base mạnh (25 mL HCl 0,1M + NaOH 0,1M, pH=7, Phenolphthalein)."""
    # Exact mathematical pH curve for 25 mL 0.1 M HCl + V mL 0.1 M NaOH (V in [0, 50])
    # Exact charge balance: [H+] - Kw/[H+] = (0.1*(25 - V)) / (25 + V)
    Kw = 1e-14

    def calc_ph(v: float) -> float:
        delta = 0.1 * (25.0 - v) / (25.0 + v)
        h_plus = 0.5 * (delta + math.sqrt(delta * delta + 4.0 * Kw))
        return -math.log10(h_plus)

    # Graph canvas: x in [72..472] (V: 0..50 mL => 8 px/mL), y in [88..304] (pH: 0..14 => 15.4 px/pH)
    def mp(v: float, ph: float) -> Tuple[float, float]:
        return (72.0 + v * 8.0, 304.0 - ph * 15.4)

    # Sample densely near V=25 for crisp vertical jump
    v_samples: List[float] = []
    for i in range(0, 240):
        v_samples.append(i * 0.1)
    for i in range(0, 201):
        v_samples.append(24.0 + i * 0.01)
    for i in range(261, 501):
        v_samples.append(i * 0.1)
    pts = [mp(v, calc_ph(v)) for v in v_samples]
    titration_d = "M " + " L ".join(f"{px:.1f} {py:.1f}" for px, py in pts)

    eq_x, eq_y = mp(25.0, 7.0)
    pp_top = mp(0, 10.0)[1]
    pp_bot = mp(0, 8.2)[1]

    # Grid ticks
    ticks_svg = []
    for ph_val in (0, 2, 4, 7, 10, 12, 14):
        _, ty = mp(0, ph_val)
        ticks_svg.append(
            f'<line x1="67" y1="{ty:.1f}" x2="72" y2="{ty:.1f}" stroke="{SLATE_600}" stroke-width="1.5"/>'
            f'<text x="62" y="{ty + 4:.1f}" text-anchor="end" font-size="11" font-weight="700" fill="{SLATE_700}">{ph_val}</text>'
        )
    for v_val in (0, 10, 20, 25, 30, 40, 50):
        tx, _ = mp(v_val, 0)
        col = ROSE if v_val == 25 else SLATE_700
        ticks_svg.append(
            f'<line x1="{tx:.1f}" y1="304" x2="{tx:.1f}" y2="309" stroke="{col}" stroke-width="1.6"/>'
            f'<text x="{tx:.1f}" y="324" text-anchor="middle" font-size="11" font-weight="800" fill="{col}">{v_val}</text>'
        )

    body = f'''
  <!-- Left Panel: Titration Curve -->
  <rect x="20" y="52" width="474" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(257, 70, "ĐƯỜNG CONG CHUẨN ĐỘ: 25 mL HCl 0,1M BẰNG NaOH 0,1M", 422, 22, "#EFF6FF", BLUE_DARK, "#BFDBFE", 11.5)}

  <!-- Phenolphthalein indicator band (pH 8.2 - 10.0) -->
  <rect x="72" y="{pp_top:.1f}" width="400" height="{pp_bot - pp_top:.1f}" fill="#FDA4AF" fill-opacity="0.35"/>
  <text x="466" y="{(pp_top + pp_bot)/2 + 4:.1f}" text-anchor="end" font-size="10" font-weight="800" fill="{ROSE_DARK}">Phenolphthalein (pH 8,2 – 10,0)</text>

  <!-- Axes -->
  {arrow(72, 304, 480, 304, SLATE_600, "arr-slate", 1.8)}
  {arrow(72, 304, 72, 84, SLATE_600, "arr-slate", 1.8)}
  <text x="480" y="338" text-anchor="end" font-size="11" font-weight="700" fill="{SLATE_700}">V_NaOH thêm vào (mL)</text>
  <text x="40" y="96" font-size="12" font-weight="800" fill="{SLATE_700}">pH</text>
  {"".join(ticks_svg)}

  <!-- Dashed guides for equivalence point -->
  <line x1="72" y1="{eq_y:.1f}" x2="{eq_x:.1f}" y2="{eq_y:.1f}" stroke="{EMERALD}" stroke-width="1.6" stroke-dasharray="5 3"/>
  <line x1="{eq_x:.1f}" y1="{eq_y:.1f}" x2="{eq_x:.1f}" y2="304" stroke="{ROSE}" stroke-width="1.6" stroke-dasharray="5 3"/>

  <!-- Steep jump bracket annotation -->
  <line x1="254" y1="{mp(25, 10.5)[1]:.1f}" x2="254" y2="{mp(25, 3.5)[1]:.1f}" stroke="{INDIGO}" stroke-width="2" stroke-dasharray="3 2"/>
  <text x="246" y="{mp(25, 8.6)[1]:.1f}" text-anchor="end" font-size="10.5" font-weight="800" fill="{INDIGO}">Bước nhảy pH</text>
  <text x="246" y="{mp(25, 7.6)[1]:.1f}" text-anchor="end" font-size="10" font-weight="700" fill="{INDIGO}">(pH 3,5 → 10,5)</text>

  <!-- Exact Titration Curve -->
  <path d="{titration_d}" fill="none" stroke="{BLUE}" stroke-width="3.2"/>

  <!-- Equivalence Point -->
  <circle cx="{eq_x:.1f}" cy="{eq_y:.1f}" r="6" fill="{ROSE}" stroke="#FFFFFF" stroke-width="2"/>
  {arrow(320, eq_y - 2, eq_x + 10, eq_y, ROSE, "arr-rose", 1.8)}
  <rect x="322" y="{eq_y - 20:.1f}" width="154" height="36" rx="7" fill="#FFF1F2" stroke="{ROSE}" stroke-width="1.3"/>
  <text x="399" y="{eq_y - 4:.1f}" text-anchor="middle" font-size="11" font-weight="800" fill="{ROSE_DARK}">Điểm tương đương</text>
  <text x="399" y="{eq_y + 11:.1f}" text-anchor="middle" font-size="10.5" font-weight="700" fill="{SLATE_700}">V = 25 mL · pH = 7,0</text>

  <!-- Region labels -->
  <text x="150" y="276" text-anchor="middle" font-size="10.5" font-weight="700" fill="{BLUE_DARK}">Dư HCl (pH &lt; 7)</text>
  <text x="396" y="122" text-anchor="middle" font-size="10.5" font-weight="700" fill="{EMERALD_DARK}">Dư NaOH (pH &gt; 7)</text>

  <!-- Right Panel: Lab Apparatus & Formula -->
  <rect x="506" y="52" width="234" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(623, 72, "THÍ NGHIỆM & CÔNG THỨC", 204, 24, "#ECFDF5", EMERALD_DARK, "#A7F3D0", 11.5)}

  <!-- Stylized Burette -->
  <rect x="576" y="96" width="16" height="90" rx="3" fill="#EFF6FF" stroke="{BLUE}" stroke-width="1.8"/>
  <rect x="578" y="124" width="12" height="60" fill="#93C5FD" fill-opacity="0.7"/>
  <!-- Stopcock -->
  <line x1="570" y1="188" x2="598" y2="188" stroke="{NAVY}" stroke-width="3.5" stroke-linecap="round"/>
  <polygon points="580,186 588,186 584,202" fill="{BLUE}"/>
  <!-- Dropping liquid -->
  <circle cx="584" cy="211" r="2.6" fill="{BLUE}"/>
  <text x="602" y="122" font-size="11" font-weight="800" fill="{BLUE_DARK}">Burette</text>
  <text x="602" y="138" font-size="10.5" font-weight="600" fill="{SLATE_700}">Dung dịch chuẩn</text>
  <text x="602" y="153" font-size="10.5" font-weight="700" fill="{BLUE}">NaOH (đã biết C_B)</text>

  <!-- Erlenmeyer Flask -->
  <path d="M 574 224 L 594 224 L 594 238 L 614 276 Q 616 282 608 282 L 560 282 Q 552 282 554 276 L 574 238 Z"
        fill="#FFFFFF" stroke="{SLATE_600}" stroke-width="2"/>
  <path d="M 564 260 L 604 260 L 611 276 Q 612 280 606 280 L 562 280 Q 556 280 557 276 Z"
        fill="#FBCFE8" fill-opacity="0.75"/>
  <text x="622" y="242" font-size="11" font-weight="800" fill="{ROSE_DARK}">Bình tam giác</text>
  <text x="622" y="258" font-size="10.5" font-weight="600" fill="{SLATE_700}">HCl + Phenolphthalein</text>
  <text x="622" y="274" font-size="10.5" font-weight="700" fill="{ROSE}">→ Hồng nhạt bền 30s</text>

  <!-- Key formula box -->
  <rect x="518" y="294" width="210" height="42" rx="8" fill="#ECFDF5" stroke="#A7F3D0" stroke-width="1.3"/>
  <text x="623" y="312" text-anchor="middle" font-size="12" font-weight="800" fill="{EMERALD_DARK}">Tại ĐTĐ:  C_A · V_A = C_B · V_B</text>
  <text x="623" y="328" text-anchor="middle" font-size="10.5" font-weight="700" fill="{SLATE_700}">H⁺ + OH⁻ → H₂O  (n_H⁺ = n_OH⁻)</text>
'''
    return wrap_svg(
        11,
        "ĐƯỜNG CONG CHUẨN ĐỘ ACID MẠNH – BASE MẠNH (HCl – NaOH)",
        body,
        "Tại điểm tương đương chuẩn độ acid mạnh – base mạnh: pH = 7 · Dừng khi dung dịch chuyển hồng nhạt bền",
    )


def diag_chem_11_kntt_3() -> str:
    """Chu trình Nitrogen & sơ đồ điều chế công nghiệp NH3 (Haber-Bosch) → NO → NO2 → HNO3 (Ostwald)."""
    body = f'''
  <!-- Left Panel: Chu trình Nitrogen trong tự nhiên -->
  <rect x="20" y="52" width="318" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(179, 72, "1. CHU TRÌNH NITROGEN TỰ NHIÊN", 268, 24, "#F0FDFA", TEAL_DARK, "#99F6E4", 11.5)}

  <!-- Top node: N2 khí quyển -->
  <rect x="108" y="96" width="142" height="38" rx="19" fill="#EFF6FF" stroke="{BLUE}" stroke-width="2"/>
  <text x="179" y="114" text-anchor="middle" font-size="12.5" font-weight="800" fill="{BLUE_DARK}">N₂ khí quyển (~78%)</text>
  <text x="179" y="128" text-anchor="middle" font-size="9.5" font-weight="700" fill="{SLATE_600}">N≡N rất bền (E_b = 945 kJ/mol)</text>

  <!-- Left-mid node: Sấm sét -> NO -> NO3- -->
  <rect x="30" y="178" width="124" height="44" rx="8" fill="#FFFBEB" stroke="{AMBER}" stroke-width="1.6"/>
  <text x="92" y="197" text-anchor="middle" font-size="11.5" font-weight="800" fill="{AMBER_DARK}">⚡ Sấm sét / VSV</text>
  <text x="92" y="213" text-anchor="middle" font-size="10.5" font-weight="700" fill="{SLATE_700}">Cố định đạm → NH₄⁺, NO₃⁻</text>

  <!-- Right-mid node: Sinh vật -->
  <rect x="202" y="178" width="124" height="44" rx="8" fill="#ECFDF5" stroke="{EMERALD}" stroke-width="1.6"/>
  <text x="264" y="197" text-anchor="middle" font-size="11.5" font-weight="800" fill="{EMERALD_DARK}">Thực vật &amp; Động vật</text>
  <text x="264" y="213" text-anchor="middle" font-size="10.5" font-weight="700" fill="{SLATE_700}">Tổng hợp Protein, DNA</text>

  <!-- Bottom node: Đất & Phân hủy -->
  <rect x="96" y="262" width="166" height="42" rx="8" fill="#EEF2FF" stroke="{INDIGO}" stroke-width="1.6"/>
  <text x="179" y="280" text-anchor="middle" font-size="11.5" font-weight="800" fill="{INDIGO}">Đất: Muối NH₄⁺ / NO₃⁻</text>
  <text x="179" y="296" text-anchor="middle" font-size="10" font-weight="700" fill="{SLATE_600}">Vi khuẩn phân hủy &amp; nitrat hóa</text>

  <!-- Cycle arrows -->
  <path d="M 118 134 Q 82 150 86 174" fill="none" stroke="{AMBER}" stroke-width="2.2" marker-end="url(#arr-amber)"/>
  <path d="M 88 224 Q 94 252 118 260" fill="none" stroke="{INDIGO}" stroke-width="2.2" marker-end="url(#arr-indigo)"/>
  <path d="M 244 260 Q 272 248 270 226" fill="none" stroke="{EMERALD}" stroke-width="2.2" marker-end="url(#arr-emerald)"/>
  <path d="M 266 176 Q 268 144 246 130" fill="none" stroke="{ROSE}" stroke-width="2.2" stroke-dasharray="4 2" marker-end="url(#arr-rose)"/>
  <text x="292" y="152" text-anchor="middle" font-size="9.5" font-weight="800" fill="{ROSE}">Phản nitrat</text>
  <text x="292" y="164" text-anchor="middle" font-size="9.5" font-weight="700" fill="{ROSE}">(trả N₂)</text>
  <text x="179" y="330" text-anchor="middle" font-size="10.5" font-weight="700" fill="{ROSE_DARK}">Dư thừa NH₄⁺, NO₃⁻, PO₄³⁻ ⇒ Hiện tượng PHÚ DƯỠNG</text>

  <!-- Right Panel: Công nghiệp Haber-Bosch -> Ostwald -->
  <rect x="350" y="52" width="390" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(545, 72, "2. SẢN XUẤT CÔNG NGHIỆP: HABER-BOSCH → OSTWALD", 358, 24, "#EEF2FF", INDIGO, "#C7D2FE", 11.5)}

  <!-- Stage 1: Haber-Bosch -->
  <rect x="364" y="96" width="362" height="74" rx="8" fill="#ECFDF5" stroke="{EMERALD}" stroke-width="1.6"/>
  <text x="376" y="114" font-size="11.5" font-weight="800" fill="{EMERALD_DARK}">A. Quy trình HABER – BOSCH (Tổng hợp Ammonia NH₃)</text>
  <text x="545" y="140" text-anchor="middle" font-size="13.5" font-weight="800" fill="{NAVY}">N₂(g)  +  3H₂(g)    ⇌    2NH₃(g)    (ΔᵣH° = −91,8 kJ)</text>
  <text x="545" y="160" text-anchor="middle" font-size="10.5" font-weight="700" fill="{TEAL_DARK}">Điều kiện: 400–450°C · 150–200 bar · Xúc tác bột Fe · Hóa lỏng tách NH₃</text>

  <!-- Down connector arrow -->
  {arrow(545, 170, 545, 194, INDIGO, "arr-indigo", 2.4)}

  <!-- Stage 2: Ostwald Process (3 steps) -->
  <rect x="364" y="196" width="362" height="138" rx="8" fill="#EFF6FF" stroke="{BLUE}" stroke-width="1.6"/>
  <text x="376" y="214" font-size="11.5" font-weight="800" fill="{BLUE_DARK}">B. Quy trình OSTWALD (Sản xuất Nitric Acid HNO₃)</text>

  <!-- Flow boxes: NH3 -> NO -> NO2 -> HNO3 -->
  <rect x="374" y="226" width="66" height="44" rx="7" fill="#FFFFFF" stroke="{EMERALD}" stroke-width="1.6"/>
  <text x="407" y="246" text-anchor="middle" font-size="13" font-weight="800" fill="{EMERALD_DARK}">NH₃</text>
  <text x="407" y="262" text-anchor="middle" font-size="9.5" font-weight="700" fill="{SLATE_600}">(N: −3)</text>

  {arrow(440, 248, 468, 248, BLUE, "arr-blue", 2.0)}
  <text x="454" y="238" text-anchor="middle" font-size="9" font-weight="800" fill="{ROSE}">+O₂,Pt</text>

  <rect x="470" y="226" width="62" height="44" rx="7" fill="#FFFFFF" stroke="{BLUE}" stroke-width="1.6"/>
  <text x="501" y="246" text-anchor="middle" font-size="13" font-weight="800" fill="{BLUE_DARK}">NO</text>
  <text x="501" y="262" text-anchor="middle" font-size="9.5" font-weight="700" fill="{SLATE_600}">(N: +2)</text>

  {arrow(532, 248, 560, 248, BLUE, "arr-blue", 2.0)}
  <text x="546" y="238" text-anchor="middle" font-size="9" font-weight="800" fill="{AMBER_DARK}">+O₂</text>

  <rect x="562" y="226" width="64" height="44" rx="7" fill="#FFFFFF" stroke="{AMBER}" stroke-width="1.6"/>
  <text x="594" y="246" text-anchor="middle" font-size="13" font-weight="800" fill="{AMBER_DARK}">NO₂</text>
  <text x="594" y="262" text-anchor="middle" font-size="9.5" font-weight="700" fill="{SLATE_600}">(N: +4)</text>

  {arrow(626, 248, 654, 248, ROSE, "arr-rose", 2.0)}
  <text x="640" y="238" text-anchor="middle" font-size="8.5" font-weight="800" fill="{BLUE}">+O₂,H₂O</text>

  <rect x="656" y="226" width="62" height="44" rx="7" fill="#FFF1F2" stroke="{ROSE}" stroke-width="1.8"/>
  <text x="687" y="246" text-anchor="middle" font-size="13" font-weight="800" fill="{ROSE_DARK}">HNO₃</text>
  <text x="687" y="262" text-anchor="middle" font-size="9.5" font-weight="700" fill="{ROSE}">(N: +5)</text>

  <!-- Ostwald equations summary -->
  <text x="545" y="290" text-anchor="middle" font-size="10.5" font-weight="700" fill="{SLATE_700}">(1) 4NH₃ + 5O₂ → 4NO + 6H₂O (Pt, 850°C)   (2) 2NO + O₂ → 2NO₂</text>
  <text x="545" y="308" text-anchor="middle" font-size="10.5" font-weight="700" fill="{SLATE_700}">(3) 4NO₂ + O₂ + 2H₂O → 4HNO₃   (Cường toan: HNO₃ + 3HCl)</text>
  <text x="545" y="325" text-anchor="middle" font-size="10" font-weight="800" fill="{ROSE_DARK}">HNO₃: Acid mạnh &amp; Chất oxi hóa mạnh (không sinh H₂ với kim loại)</text>
'''
    return wrap_svg(
        11,
        "CHU TRÌNH NITROGEN & QUY TRÌNH HABER-BOSCH — OSTWALD (NH₃ → HNO₃)",
        body,
        "Số oxi hóa Nitrogen tăng dần trong dây chuyền:  NH₃ (−3) → N₂ (0) → NO (+2) → NO₂ (+4) → HNO₃ (+5)",
    )


def diag_chem_11_cd_2() -> str:
    """Quy trình Tiếp xúc sản xuất H2SO4 (S/FeS2 → SO2 → SO3 → Oleum → H2SO4) & tính chất H2SO4 đặc/loãng."""
    body = f'''
  <!-- Top Panel: Quy trình Tiếp xúc (Contact Process) -->
  <rect x="20" y="52" width="720" height="128" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(380, 70, "1. QUY TRÌNH TIẾP XÚC SẢN XUẤT SULFURIC ACID (H₂SO₄)", 430, 22, "#FFFBEB", AMBER_DARK, "#FDE68A", 11.5)}

  <!-- 5 Stage Flow Boxes -->
  <rect x="34" y="92" width="104" height="54" rx="8" fill="#FEF3C7" stroke="{AMBER}" stroke-width="1.8"/>
  <text x="86" y="114" text-anchor="middle" font-size="13" font-weight="800" fill="{AMBER_DARK}">S / FeS₂</text>
  <text x="86" y="132" text-anchor="middle" font-size="10" font-weight="700" fill="{SLATE_700}">Nguyên liệu đầu</text>

  {arrow(138, 119, 174, 119, AMBER, "arr-amber", 2.2)}
  <text x="156" y="108" text-anchor="middle" font-size="9.5" font-weight="800" fill="{AMBER_DARK}">+O₂, t°</text>

  <rect x="176" y="92" width="96" height="54" rx="8" fill="#EFF6FF" stroke="{BLUE}" stroke-width="1.8"/>
  <text x="224" y="114" text-anchor="middle" font-size="13.5" font-weight="800" fill="{BLUE_DARK}">SO₂</text>
  <text x="224" y="132" text-anchor="middle" font-size="10" font-weight="700" fill="{SLATE_700}">(S: +4, khí độc)</text>

  {eq_arrows(276, 336, 119, ROSE, 2.0)}
  <text x="306" y="106" text-anchor="middle" font-size="9.5" font-weight="800" fill="{ROSE}">+O₂, V₂O₅</text>
  <text x="306" y="138" text-anchor="middle" font-size="9" font-weight="700" fill="{ROSE_DARK}">450°C (ΔH&lt;0)</text>

  <rect x="340" y="92" width="96" height="54" rx="8" fill="#EEF2FF" stroke="{INDIGO}" stroke-width="1.8"/>
  <text x="388" y="114" text-anchor="middle" font-size="13.5" font-weight="800" fill="{INDIGO}">SO₃</text>
  <text x="388" y="132" text-anchor="middle" font-size="10" font-weight="700" fill="{SLATE_700}">(S: +6)</text>

  {arrow(436, 119, 486, 119, TEAL, "arr-teal", 2.2)}
  <text x="461" y="106" text-anchor="middle" font-size="9" font-weight="800" fill="{TEAL_DARK}">+H₂SO₄ đặc</text>
  <text x="461" y="135" text-anchor="middle" font-size="8.5" font-weight="700" fill="{SLATE_600}">(hấp thụ)</text>

  <rect x="488" y="92" width="114" height="54" rx="8" fill="#F0FDFA" stroke="{TEAL}" stroke-width="1.8"/>
  <text x="545" y="112" text-anchor="middle" font-size="12" font-weight="800" fill="{TEAL_DARK}">Oleum</text>
  <text x="545" y="130" text-anchor="middle" font-size="10.5" font-weight="700" fill="{SLATE_700}">H₂SO₄·nSO₃</text>

  {arrow(602, 119, 636, 119, EMERALD, "arr-emerald", 2.2)}
  <text x="619" y="108" text-anchor="middle" font-size="9.5" font-weight="800" fill="{EMERALD_DARK}">+H₂O</text>

  <rect x="638" y="92" width="88" height="54" rx="8" fill="#ECFDF5" stroke="{EMERALD}" stroke-width="2"/>
  <text x="682" y="114" text-anchor="middle" font-size="13.5" font-weight="800" fill="{EMERALD_DARK}">H₂SO₄</text>
  <text x="682" y="132" text-anchor="middle" font-size="10" font-weight="700" fill="{EMERALD_DARK}">(đậm đặc)</text>

  <text x="380" y="168" text-anchor="middle" font-size="10.5" font-weight="700" fill="{SLATE_700}">★ Dùng H₂SO₄ 98% hấp thụ SO₃ tạo Oleum để tránh tạo sương mù acid khi cho SO₃ trực tiếp vào nước</text>

  <!-- Bottom Left: H2SO4 Loãng -->
  <rect x="20" y="190" width="350" height="156" rx="10" fill="#FFFFFF" stroke="{BLUE}" stroke-width="1.5"/>
  {pill(195, 210, "2. H₂SO₄ LOÃNG — TÍNH ACID MẠNH (H⁺)", 306, 23, "#EFF6FF", BLUE_DARK, "#BFDBFE", 11.5)}
  <text x="36" y="240" font-size="11.5" font-weight="700" fill="{SLATE_900}">• Làm quỳ tím hóa ĐỎ; trung hòa Base &amp; Oxide base</text>
  <text x="36" y="262" font-size="11.5" font-weight="700" fill="{BLUE_DARK}">• Tác dụng kim loại đứng TRƯỚC H → muối + H₂↑:</text>
  <text x="52" y="280" font-size="11" font-weight="700" fill="{NAVY}">Fe + H₂SO₄(loãng) → FeSO₄ (sắt II) + H₂↑</text>
  <text x="36" y="302" font-size="11.5" font-weight="700" fill="{SLATE_900}">• Không phản ứng với Cu, Ag, Hg, Au</text>
  <text x="36" y="324" font-size="11" font-weight="800" fill="{TEAL_DARK}">• Nhận biết SO₄²⁻: dung dịch BaCl₂ / Ba(OH)₂ → BaSO₄↓ trắng</text>

  <!-- Bottom Right: H2SO4 Đặc -->
  <rect x="384" y="190" width="356" height="156" rx="10" fill="#FFFFFF" stroke="{ROSE}" stroke-width="1.5"/>
  {pill(562, 210, "3. H₂SO₄ ĐẶC — OXI HÓA MẠNH & HÁO NƯỚC", 316, 23, "#FFF1F2", ROSE_DARK, "#FECDD3", 11.5)}
  <text x="398" y="240" font-size="11.5" font-weight="700" fill="{ROSE_DARK}">• Oxi hóa mạnh (S⁺⁶ → SO₂↑, không sinh H₂):</text>
  <text x="412" y="258" font-size="11" font-weight="700" fill="{NAVY}">Cu + 2H₂SO₄(đ, t°) → CuSO₄ + SO₂↑ + 2H₂O</text>
  <text x="412" y="275" font-size="11" font-weight="700" fill="{SLATE_700}">Fe, C, S bị oxi hóa lên mức cao nhất (Fe³⁺, CO₂)</text>
  <text x="398" y="296" font-size="11.5" font-weight="700" fill="{AMBER_DARK}">• Thụ động hóa Al, Fe, Cr trong H₂SO₄ đặc, NGUỘI</text>
  <text x="398" y="315" font-size="11.5" font-weight="700" fill="{SLATE_900}">• Tính háo nước: hóa đen đường C₁₂H₂₂O₁₁ → 12C + 11H₂O</text>
  <text x="398" y="335" font-size="11" font-weight="800" fill="{ROSE}">⚠ An toàn pha loãng: RÓT TỪ TỪ ACID VÀO NƯỚC!</text>
'''
    return wrap_svg(
        11,
        "QUY TRÌNH TIẾP XÚC SẢN XUẤT H₂SO₄ & TÍNH CHẤT H₂SO₄ ĐẶC / LOÃNG",
        body,
        "Vận chuyển H₂SO₄ đặc nguội bằng bồn Fe/Al (thụ động) · Nhận biết SO₄²⁻ tạo BaSO₄↓ trắng không tan trong acid",
    )


def diag_chem_11_ctst_3() -> str:
    """Minh họa Phổ khối lượng MS (Ethanol M+=46) & Phổ hồng ngoại IR (O-H, N-H, C=O)."""
    # Left Panel: MS Spectrum of Ethanol (C2H5OH, M = 46)
    # Peaks: (m/z, rel_intensity %): (15, 10), (27, 24), (29, 28), (31, 100), (45, 38), (46, 18)
    ms_peaks = [
        (15, 10, SLATE_500, ""),
        (27, 24, BLUE, ""),
        (29, 30, BLUE, "29"),
        (31, 100, TEAL, "31 (100%)"),
        (43, 12, SLATE_500, ""),
        (45, 42, INDIGO, "45"),
        (46, 22, ROSE, "M⁺ = 46"),
    ]
    # x maps m/z in [0..55] -> [62..338] (5 px per unit), y maps int [0..100] -> [276..126] (1.5 px per %)
    ms_svg = []
    for mz, inten, col, lbl in ms_peaks:
        px = 62.0 + mz * 5.0
        py = 276.0 - inten * 1.48
        sw = 4.2 if mz in (31, 46) else 2.8
        ms_svg.append(f'<line x1="{px:.1f}" y1="276" x2="{px:.1f}" y2="{py:.1f}" stroke="{col}" stroke-width="{sw:.1f}"/>')
        if lbl:
            dy = -8 if mz != 45 else -6
            dx = -10 if mz == 45 else (6 if mz == 46 else 0)
            ms_svg.append(
                f'<text x="{px + dx:.1f}" y="{py + dy:.1f}" text-anchor="middle" font-size="10.5" font-weight="800" fill="{col}">{lbl}</text>'
            )
    for mz_tick in (10, 20, 30, 40, 50):
        tx = 62.0 + mz_tick * 5.0
        ms_svg.append(
            f'<line x1="{tx:.1f}" y1="276" x2="{tx:.1f}" y2="281" stroke="{SLATE_600}" stroke-width="1.4"/>'
            f'<text x="{tx:.1f}" y="294" text-anchor="middle" font-size="10.5" font-weight="700" fill="{SLATE_600}">{mz_tick}</text>'
        )

    # Right Panel: IR Spectrum (Transmittance T% vs Wavenumber 4000 -> 500 cm^-1)
    # x maps nu in [4000..500] -> [418..726] (decreasing axis!)
    def ir_x(nu: float) -> float:
        return 418.0 + (4000.0 - nu) / 3500.0 * 308.0

    def ir_y(t_pct: float) -> float:
        return 276.0 - t_pct * 1.50

    def ir_curve(nu: float) -> float:
        # Baseline near 92% transmittance with downward Gaussian/Lorentzian absorption peaks
        base = 92.0
        # Broad O-H peak around 3350 cm^-1
        oh = 54.0 * math.exp(-((nu - 3350.0) / 160.0) ** 2)
        # C-H stretch around 2950 cm^-1
        ch = 38.0 * math.exp(-((nu - 2950.0) / 55.0) ** 2)
        # Strong sharp C=O peak around 1715 cm^-1
        co = 74.0 * math.exp(-((nu - 1715.0) / 42.0) ** 2)
        # Fingerprint bands < 1500
        fp1 = 35.0 * math.exp(-((nu - 1380.0) / 45.0) ** 2)
        fp2 = 48.0 * math.exp(-((nu - 1180.0) / 55.0) ** 2)
        fp3 = 30.0 * math.exp(-((nu - 880.0) / 50.0) ** 2)
        return max(10.0, base - oh - ch - co - fp1 - fp2 - fp3)

    ir_pts = [(ir_x(4000.0 - i * 17.5), ir_y(ir_curve(4000.0 - i * 17.5))) for i in range(201)]
    ir_d = "M " + " L ".join(f"{px:.1f} {py:.1f}" for px, py in ir_pts)

    ir_ticks = []
    for nu in (4000, 3500, 3000, 2500, 2000, 1700, 1500, 1000, 500):
        tx = ir_x(nu)
        lbl = str(nu) if nu in (4000, 3000, 2000, 1500, 1000, 500) else ""
        ir_ticks.append(f'<line x1="{tx:.1f}" y1="276" x2="{tx:.1f}" y2="281" stroke="{SLATE_600}" stroke-width="1.3"/>')
        if lbl:
            ir_ticks.append(
                f'<text x="{tx:.1f}" y="294" text-anchor="middle" font-size="10" font-weight="700" fill="{SLATE_600}">{lbl}</text>'
            )

    body = f'''
  <!-- Left Panel: Phổ khối lượng MS -->
  <rect x="20" y="52" width="336" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(188, 72, "1. PHỔ KHỐI LƯỢNG MS (TÌM PHÂN TỬ KHỐI M)", 312, 24, "#EFF6FF", BLUE_DARK, "#BFDBFE", 11.2)}

  <!-- Axes -->
  {arrow(62, 276, 344, 276, SLATE_600, "arr-slate", 1.8)}
  {arrow(62, 276, 62, 100, SLATE_600, "arr-slate", 1.8)}
  <text x="342" y="310" text-anchor="end" font-size="11" font-weight="700" fill="{SLATE_700}">Tỉ số m/z</text>
  <text x="30" y="114" font-size="10.5" font-weight="700" fill="{SLATE_700}">I (%)</text>
  <text x="56" y="132" text-anchor="end" font-size="10" font-weight="700" fill="{SLATE_500}">100</text>
  <line x1="58" y1="128" x2="62" y2="128" stroke="{SLATE_500}" stroke-width="1.2"/>

  <!-- MS peaks -->
  {"".join(ms_svg)}
  <!-- Highlight M+ peak -->
  <circle cx="{62 + 46*5:.1f}" cy="{276 - 22*1.48:.1f}" r="5" fill="{ROSE}" fill-opacity="0.25" stroke="{ROSE}" stroke-width="1.6"/>
  <text x="72" y="114" font-size="10.5" font-weight="800" fill="{NAVY}">Mẫu: Ethanol (C₂H₅OH)</text>

  <rect x="34" y="316" width="310" height="22" rx="6" fill="#FFF1F2" stroke="#FECDD3" stroke-width="1"/>
  <text x="189" y="331" text-anchor="middle" font-size="10.5" font-weight="800" fill="{ROSE_DARK}">Mảnh ion phân tử [M⁺] lớn nhất: m/z = 46 ⇒ M = 46</text>

  <!-- Right Panel: Phổ hồng ngoại IR -->
  <rect x="368" y="52" width="372" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(554, 72, "2. PHỔ HỒNG NGOẠI IR (XÁC ĐỊNH NHÓM CHỨC)", 338, 24, "#ECFDF5", EMERALD_DARK, "#A7F3D0", 11.2)}

  <!-- Fingerprint shading (<1500 cm^-1) -->
  <rect x="{ir_x(1500):.1f}" y="112" width="{ir_x(500) - ir_x(1500):.1f}" height="164" fill="{SLATE_100}" fill-opacity="0.75"/>
  <text x="{(ir_x(1500)+ir_x(500))/2:.1f}" y="128" text-anchor="middle" font-size="9.5" font-weight="700" fill="{SLATE_500}">Vùng dấu vân tay</text>

  <!-- Axes -->
  {arrow(418, 276, 732, 276, SLATE_600, "arr-slate", 1.8)}
  {arrow(418, 276, 418, 102, SLATE_600, "arr-slate", 1.8)}
  <text x="728" y="310" text-anchor="end" font-size="10.5" font-weight="700" fill="{SLATE_700}">Số sóng ν̃ (cm⁻¹) ← chiều giảm</text>
  <text x="380" y="114" font-size="10.5" font-weight="700" fill="{SLATE_700}">T (%)</text>
  <text x="412" y="138" text-anchor="end" font-size="9.5" font-weight="700" fill="{SLATE_500}">100</text>
  {"".join(ir_ticks)}

  <!-- IR curve -->
  <path d="{ir_d}" fill="none" stroke="{TEAL}" stroke-width="2.4"/>

  <!-- Peak callouts -->
  <circle cx="{ir_x(3350):.1f}" cy="{ir_y(38):.1f}" r="4" fill="{BLUE}"/>
  <text x="{ir_x(3350):.1f}" y="{ir_y(24):.1f}" text-anchor="middle" font-size="10.5" font-weight="800" fill="{BLUE_DARK}">O–H (tù rộng)</text>
  <text x="{ir_x(3350):.1f}" y="{ir_y(14):.1f}" text-anchor="middle" font-size="9.5" font-weight="700" fill="{BLUE}">3600–3200</text>
  <text x="{ir_x(3350):.1f}" y="{ir_y(4):.1f}" text-anchor="middle" font-size="9" font-weight="700" fill="{INDIGO}">(N–H: 3500–3300)</text>

  <circle cx="{ir_x(1715):.1f}" cy="{ir_y(18):.1f}" r="4.5" fill="{ROSE}"/>
  <text x="{ir_x(1715) - 6:.1f}" y="{ir_y(6):.1f}" text-anchor="middle" font-size="10.5" font-weight="800" fill="{ROSE}">C=O (nhọn, mạnh)</text>
  <text x="{ir_x(1715) - 6:.1f}" y="274" text-anchor="middle" font-size="9" font-weight="700" fill="{ROSE_DARK}">1750–1670</text>

  <text x="{ir_x(2950) + 18:.1f}" y="{ir_y(48):.1f}" font-size="9.5" font-weight="700" fill="{SLATE_600}">C–H (~2950)</text>

  <rect x="380" y="316" width="348" height="22" rx="6" fill="#ECFDF5" stroke="#A7F3D0" stroke-width="1"/>
  <text x="554" y="331" text-anchor="middle" font-size="10" font-weight="800" fill="{EMERALD_DARK}">O–H acid (3300–2500) · C=O đặc trưng Aldehyde/Ketone/Ester/Acid</text>
'''
    return wrap_svg(
        11,
        "PHỔ KHỐI LƯỢNG (MS) & PHỔ HỒNG NGOẠI (IR) TRONG HÓA HỮU CƠ",
        body,
        "Lập CTPT: Phổ MS tìm phân tử khối M (đỉnh M⁺)  +  Phổ IR nhận diện nhóm chức đặc trưng (O–H, C=O, N–H)",
    )


def diag_chem_11_kntt_4() -> str:
    """Bản đồ cấu trúc & phản ứng đặc trưng của 4 họ Hydrocarbon: Alkane, Alkene, Alkyne, Arene."""
    body = f'''
  <!-- Card 1 (Top-Left): ALKANE -->
  <rect x="20" y="52" width="354" height="142" rx="10" fill="#FFFFFF" stroke="{BLUE}" stroke-width="1.6"/>
  {pill(110, 72, "1. ALKANE  (CₙH₂ₙ₊₂, n≥1)", 164, 22, "#EFF6FF", BLUE_DARK, "#BFDBFE", 11.2)}
  <text x="284" y="76" text-anchor="middle" font-size="10.5" font-weight="700" fill="{SLATE_600}">Chỉ có LK đơn σ (no)</text>
  <!-- Structural graphic: CH3-CH2-CH3 -->
  <rect x="32" y="90" width="134" height="44" rx="7" fill="#F8FAFC" stroke="#BFDBFE" stroke-width="1.1"/>
  <polyline points="48,120 76,102 104,120 132,102 152,115" fill="none" stroke="{BLUE}" stroke-width="2.6"/>
  <text x="99" y="130" text-anchor="middle" font-size="10" font-weight="700" fill="{BLUE_DARK}">Mạch hở no (VD: CH₄, C₃H₈)</text>
  <!-- Reactions -->
  <text x="176" y="103" font-size="11" font-weight="800" fill="{BLUE_DARK}">Phản ứng đặc trưng: THẾ</text>
  <text x="176" y="120" font-size="10.5" font-weight="700" fill="{SLATE_700}">• Thế Cl₂/Br₂ (as): ưu tiên H ở C bậc cao</text>
  <text x="176" y="136" font-size="10.5" font-weight="700" fill="{SLATE_700}">• Cracking (bẻ mạch), Reforming</text>
  <text x="32" y="158" font-size="10.5" font-weight="700" fill="{SLATE_700}">• Cháy hoàn toàn: n_H₂O &gt; n_CO₂  (n_alkane = n_H₂O − n_CO₂)</text>
  <text x="32" y="178" font-size="10.5" font-weight="800" fill="{ROSE}">★ Không làm mất màu dd Br₂ &amp; dd KMnO₄ ở điều kiện thường</text>

  <!-- Card 2 (Top-Right): ALKENE -->
  <rect x="386" y="52" width="354" height="142" rx="10" fill="#FFFFFF" stroke="{EMERALD}" stroke-width="1.6"/>
  {pill(478, 72, "2. ALKENE  (CₙH₂ₙ, n≥2)", 168, 22, "#ECFDF5", EMERALD_DARK, "#A7F3D0", 11.2)}
  <text x="652" y="76" text-anchor="middle" font-size="10.5" font-weight="700" fill="{SLATE_600}">1 nối đôi C=C (1σ + 1π)</text>
  <!-- Structural graphic: C=C -->
  <rect x="398" y="90" width="134" height="44" rx="7" fill="#F8FAFC" stroke="#A7F3D0" stroke-width="1.1"/>
  <line x1="436" y1="108" x2="494" y2="108" stroke="{EMERALD}" stroke-width="2.6"/>
  <line x1="436" y1="115" x2="494" y2="115" stroke="{ROSE}" stroke-width="2.6"/>
  <text x="424" y="116" text-anchor="middle" font-size="12" font-weight="800" fill="{NAVY}">C</text>
  <text x="506" y="116" text-anchor="middle" font-size="12" font-weight="800" fill="{NAVY}">C</text>
  <text x="465" y="130" text-anchor="middle" font-size="9.5" font-weight="700" fill="{ROSE}">Liên kết π dễ đứt</text>
  <!-- Reactions -->
  <text x="542" y="103" font-size="11" font-weight="800" fill="{EMERALD_DARK}">Phản ứng đặc trưng: CỘNG</text>
  <text x="542" y="120" font-size="10.5" font-weight="700" fill="{SLATE_700}">• Cộng Br₂ (mất màu), H₂, H₂O, HX</text>
  <text x="540" y="136" font-size="10" font-weight="700" fill="{SLATE_700}">• Markovnikov (H vào C nhiều H hơn)</text>
  <text x="398" y="158" font-size="10" font-weight="700" fill="{SLATE_700}">• Trùng hợp tạo Polymer (PE, PP) · Đồng phân cis–trans</text>
  <text x="398" y="178" font-size="10.5" font-weight="800" fill="{EMERALD_DARK}">★ Làm mất màu dd KMnO₄ (tạo diol + MnO₂↓ nâu đen)</text>

  <!-- Card 3 (Bottom-Left): ALKYNE -->
  <rect x="20" y="204" width="354" height="142" rx="10" fill="#FFFFFF" stroke="{AMBER}" stroke-width="1.6"/>
  {pill(112, 224, "3. ALKYNE  (CₙH₂ₙ₋₂, n≥2)", 168, 22, "#FFFBEB", AMBER_DARK, "#FDE68A", 11.2)}
  <text x="284" y="228" text-anchor="middle" font-size="10.5" font-weight="700" fill="{SLATE_600}">1 nối ba C≡C (1σ + 2π)</text>
  <!-- Structural graphic: H-C≡C-H -->
  <rect x="32" y="242" width="134" height="44" rx="7" fill="#F8FAFC" stroke="#FDE68A" stroke-width="1.1"/>
  <line x1="68" y1="256" x2="126" y2="256" stroke="{AMBER}" stroke-width="2.2"/>
  <line x1="68" y1="262" x2="126" y2="262" stroke="{NAVY}" stroke-width="2.2"/>
  <line x1="68" y1="268" x2="126" y2="268" stroke="{AMBER}" stroke-width="2.2"/>
  <text x="50" y="266" text-anchor="middle" font-size="11.5" font-weight="800" fill="{NAVY}">H–C</text>
  <text x="144" y="266" text-anchor="middle" font-size="11.5" font-weight="800" fill="{NAVY}">C–H</text>
  <text x="99" y="282" text-anchor="middle" font-size="9.5" font-weight="700" fill="{AMBER_DARK}">Mạch thẳng (180°)</text>
  <!-- Reactions -->
  <text x="176" y="255" font-size="11" font-weight="800" fill="{AMBER_DARK}">CỘNG 2 NẤC &amp; THẾ Ag⁺</text>
  <text x="176" y="272" font-size="10.5" font-weight="700" fill="{SLATE_700}">• +H₂ (Pd/PbCO₃) → Alkene; (Ni) → Alkane</text>
  <text x="176" y="288" font-size="10.5" font-weight="700" fill="{SLATE_700}">• +H₂O (HgSO₄/H⁺): C₂H₂ → CH₃CHO</text>
  <text x="32" y="310" font-size="10.5" font-weight="800" fill="{ROSE}">★ Nhận biết Alk-1-yne (R–C≡CH): + AgNO₃/NH₃ → R–C≡CAg↓ vàng nhạt</text>
  <text x="32" y="330" font-size="10.5" font-weight="700" fill="{SLATE_700}">• Đime hóa C₂H₂ → vinylacetylene; Trime hóa → Benzene</text>

  <!-- Card 4 (Bottom-Right): ARENE -->
  <rect x="386" y="204" width="354" height="142" rx="10" fill="#FFFFFF" stroke="{INDIGO}" stroke-width="1.6"/>
  {pill(486, 224, "4. ARENE  (CₙH₂ₙ₋₆, n≥6)", 184, 22, "#EEF2FF", INDIGO, "#C7D2FE", 11.2)}
  <text x="660" y="228" text-anchor="middle" font-size="10.5" font-weight="700" fill="{SLATE_600}">Vòng Benzene (hệ π bền)</text>
  <!-- Benzene ring drawing -->
  <rect x="398" y="242" width="110" height="58" rx="7" fill="#F8FAFC" stroke="#C7D2FE" stroke-width="1.1"/>
  {benzene_ring(453, 271, 22, INDIGO, 2.2)}
  <!-- Reactions -->
  <text x="518" y="256" font-size="11" font-weight="800" fill="{INDIGO}">DỄ THẾ – KHÓ CỘNG – BỀN OXH</text>
  <text x="518" y="273" font-size="10.5" font-weight="700" fill="{SLATE_700}">• Thế Br₂ khan (FeBr₃), HNO₃/H₂SO₄ đặc</text>
  <text x="518" y="290" font-size="10.5" font-weight="700" fill="{SLATE_700}">• Nhánh alkyl (–CH₃) định hướng o-, p-</text>
  <text x="398" y="316" font-size="10.5" font-weight="700" fill="{SLATE_700}">• Benzene KHÔNG làm mất màu dd Br₂ &amp; dd KMnO₄</text>
  <text x="398" y="334" font-size="10.5" font-weight="800" fill="{INDIGO}">★ Toluene + KMnO₄ (t°) → C₆H₅COOK + MnO₂↓ (nhánh bị oxi hóa)</text>
'''
    return wrap_svg(
        11,
        "BẢN ĐỒ CẤU TRÚC & PHẢN ỨNG ĐẶC TRƯNG 4 HỌ HYDROCARBON",
        body,
        "Nhận biết: Alk-1-yne (AgNO₃/NH₃ ↓ vàng) · Alkene/Alkyne (mất màu Br₂, KMnO₄) · Toluene (KMnO₄, t°)",
    )


def diag_chem_11_halogen_dx() -> str:
    """So sánh phản ứng Thế nhóm -OH (NaOH/H2O) vs Tách HX quy tắc Zaitsev (NaOH/EtOH, t°)."""
    body = f'''
  <!-- Top Shared Substrate Banner: 2-bromobutane -->
  <rect x="20" y="52" width="720" height="62" rx="10" fill="#F8FAFC" stroke="{SLATE_300}" stroke-width="1.4"/>
  <text x="380" y="72" text-anchor="middle" font-size="11.5" font-weight="800" fill="{NAVY}">Chất nền minh họa:  2-bromobutane  (dẫn xuất halogen bậc 2)</text>
  <!-- Highlight C1, C2(Br), C3, C4 -->
  <rect x="190" y="80" width="380" height="28" rx="6" fill="#FFFFFF" stroke="{INDIGO}" stroke-width="1.4"/>
  <text x="380" y="99" text-anchor="middle" font-size="13.5" font-weight="800" fill="{NAVY}">¹CH₃ — ²CH(Br) — ³CH₂ — ⁴CH₃</text>
  <text x="576" y="98" font-size="10" font-weight="700" fill="{ROSE}">C¹(3H) vs C³(2H, ít H hơn)</text>

  <!-- Branch Arrows from Substrate -->
  <path d="M 280 114 L 195 140" fill="none" stroke="{BLUE}" stroke-width="2.6" marker-end="url(#arr-blue)"/>
  <path d="M 480 114 L 565 140" fill="none" stroke="{ROSE}" stroke-width="2.6" marker-end="url(#arr-rose)"/>

  <!-- Left Panel: Phản ứng THẾ nhóm -OH (Thủy phân) -->
  <rect x="20" y="144" width="346" height="202" rx="10" fill="#FFFFFF" stroke="{BLUE}" stroke-width="1.8"/>
  {pill(193, 165, "1. PHẢN ỨNG THẾ (THỦY PHÂN → ALCOHOL)", 312, 24, "#EFF6FF", BLUE_DARK, "#BFDBFE", 11.5)}

  <!-- Condition pill -->
  <rect x="44" y="184" width="298" height="26" rx="6" fill="#DBEAFE" stroke="{BLUE}" stroke-width="1.2"/>
  <text x="193" y="201" text-anchor="middle" font-size="11.5" font-weight="800" fill="{BLUE_DARK}">Điều kiện:  + NaOH / H₂O (dung dịch nước), đun nóng</text>

  <!-- Mechanism visual -->
  <rect x="34" y="218" width="318" height="62" rx="8" fill="{SLATE_50}" stroke="{SLATE_200}" stroke-width="1.2"/>
  <text x="193" y="238" text-anchor="middle" font-size="12" font-weight="800" fill="{NAVY}">CH₃–CH(Br)–CH₂–CH₃  +  OH⁻</text>
  <text x="193" y="256" text-anchor="middle" font-size="11" font-weight="800" fill="{BLUE}">↓  Nhóm –OH thế nguyên tử –Br  ↓</text>
  <text x="193" y="274" text-anchor="middle" font-size="12.5" font-weight="800" fill="{EMERALD_DARK}">CH₃–CH(OH)–CH₂–CH₃  +  Br⁻</text>

  <text x="193" y="300" text-anchor="middle" font-size="11.5" font-weight="800" fill="{EMERALD_DARK}">Sản phẩm: Butan-2-ol (Alcohol)</text>
  <text x="193" y="319" text-anchor="middle" font-size="10.5" font-weight="700" fill="{SLATE_700}">Lưu ý: R–X mạch no dễ thế; C₆H₅–Cl (vòng thơm)</text>
  <text x="193" y="335" text-anchor="middle" font-size="10.5" font-weight="700" fill="{SLATE_600}">khó thủy phân (cần NaOH đặc, T° cao, P cao)</text>

  <!-- Right Panel: Phản ứng TÁCH HX (Quy tắc Zaitsev) -->
  <rect x="380" y="144" width="360" height="202" rx="10" fill="#FFFFFF" stroke="{ROSE}" stroke-width="1.8"/>
  {pill(560, 165, "2. PHẢN ỨNG TÁCH HX — QUY TẮC ZAITSEV", 326, 24, "#FFF1F2", ROSE_DARK, "#FECDD3", 11.5)}

  <!-- Condition pill -->
  <rect x="394" y="184" width="332" height="26" rx="6" fill="#FFE4E6" stroke="{ROSE}" stroke-width="1.2"/>
  <text x="560" y="201" text-anchor="middle" font-size="11.5" font-weight="800" fill="{ROSE_DARK}">Điều kiện:  + NaOH / C₂H₅OH (dung môi alcohol), t°</text>

  <!-- Major product (Zaitsev) -->
  <rect x="394" y="218" width="332" height="44" rx="8" fill="#ECFDF5" stroke="{EMERALD}" stroke-width="1.6"/>
  <text x="406" y="236" font-size="11" font-weight="800" fill="{EMERALD_DARK}">SP CHÍNH (~80% — Zaitsev):</text>
  <text x="576" y="236" font-size="12" font-weight="800" fill="{NAVY}">CH₃–CH=CH–CH₃</text>
  <text x="560" y="254" text-anchor="middle" font-size="10.5" font-weight="700" fill="{TEAL_DARK}">But-2-ene (tách Br ở C² cùng H ở C³ bậc cao / ít H hơn)</text>

  <!-- Minor product -->
  <rect x="394" y="268" width="332" height="34" rx="8" fill="{SLATE_50}" stroke="{SLATE_300}" stroke-width="1.2"/>
  <text x="406" y="289" font-size="10.5" font-weight="700" fill="{SLATE_600}">SP phụ (~20%):</text>
  <text x="506" y="289" font-size="11.5" font-weight="700" fill="{SLATE_700}">CH₂=CH–CH₂–CH₃  (But-1-ene)</text>

  <!-- Zaitsev rule box -->
  <rect x="394" y="308" width="332" height="30" rx="6" fill="#FFFBEB" stroke="#FDE68A" stroke-width="1.1"/>
  <text x="560" y="327" text-anchor="middle" font-size="10.5" font-weight="800" fill="{AMBER_DARK}">Zaitsev: Tách X cùng H ở C bên cạnh CÓ BẬC CAO HƠN (ít H hơn)</text>
'''
    return wrap_svg(
        11,
        "DẪN XUẤT HALOGEN: SO SÁNH PHẢN ỨNG THẾ (–OH) & TÁCH HX (ZAITSEV)",
        body,
        "Mẹo phân biệt dung môi:  NaOH / H₂O (nước) ⇒ THẾ tạo Alcohol   |   NaOH / C₂H₅OH (cồn, t°) ⇒ TÁCH HX tạo Alkene",
    )


def diag_chem_11_ctst_4() -> str:
    """Sơ đồ chuyển hóa Alcohol ↔ Aldehyde/Ketone → Carboxylic Acid & Phenol (ảnh hưởng -OH lên vòng)."""
    body = f'''
  <!-- Left Main Panel: Chuyển hóa liên hoàn Alcohol <-> Aldehyde/Ketone -> Carboxylic Acid -->
  <rect x="20" y="52" width="468" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(254, 72, "1. SƠ ĐỒ CHUYỂN HÓA DẪN XUẤT HYDROCARBON", 364, 24, "#ECFDF5", EMERALD_DARK, "#A7F3D0", 11.5)}

  <!-- Row 1: Primary Alcohol <-> Aldehyde -> Carboxylic Acid -->
  <rect x="32" y="100" width="124" height="72" rx="8" fill="#EFF6FF" stroke="{BLUE}" stroke-width="1.8"/>
  <text x="94" y="119" text-anchor="middle" font-size="11.5" font-weight="800" fill="{BLUE_DARK}">Alcohol bậc 1</text>
  <text x="94" y="137" text-anchor="middle" font-size="12" font-weight="800" fill="{NAVY}">R–CH₂–OH</text>
  <text x="94" y="155" text-anchor="middle" font-size="9.5" font-weight="700" fill="{SLATE_600}">+Na → H₂↑; tách H₂O</text>
  <text x="94" y="167" text-anchor="middle" font-size="9" font-weight="700" fill="{BLUE}">(Polyol + Cu(OH)₂ xanh)</text>

  <!-- Bidirectional arrows Alcohol <-> Aldehyde -->
  {arrow(158, 126, 198, 126, ROSE, "arr-rose", 2.0)}
  <text x="178" y="119" text-anchor="middle" font-size="9" font-weight="800" fill="{ROSE}">+CuO,t°</text>
  {arrow(198, 146, 158, 146, EMERALD, "arr-emerald", 2.0)}
  <text x="178" y="161" text-anchor="middle" font-size="9" font-weight="800" fill="{EMERALD_DARK}">NaBH₄</text>

  <rect x="200" y="100" width="122" height="72" rx="8" fill="#FFFBEB" stroke="{AMBER}" stroke-width="1.8"/>
  <text x="261" y="119" text-anchor="middle" font-size="11.5" font-weight="800" fill="{AMBER_DARK}">Aldehyde</text>
  <text x="261" y="137" text-anchor="middle" font-size="12" font-weight="800" fill="{NAVY}">R–CH=O</text>
  <text x="261" y="154" text-anchor="middle" font-size="9.5" font-weight="700" fill="{ROSE}">★ Tráng bạc (Ag↓)</text>
  <text x="261" y="167" text-anchor="middle" font-size="9" font-weight="700" fill="{AMBER_DARK}">Cu(OH)₂/OH⁻ → Cu₂O↓</text>

  <!-- Oxidation arrow Aldehyde -> Acid -->
  {arrow(324, 136, 358, 136, ROSE, "arr-rose", 2.2)}
  <text x="341" y="126" text-anchor="middle" font-size="9" font-weight="800" fill="{ROSE}">+[O]</text>
  <text x="341" y="151" text-anchor="middle" font-size="8.5" font-weight="700" fill="{SLATE_600}">Br₂/H₂O</text>

  <rect x="360" y="100" width="116" height="72" rx="8" fill="#FFF1F2" stroke="{ROSE}" stroke-width="1.8"/>
  <text x="418" y="119" text-anchor="middle" font-size="11.5" font-weight="800" fill="{ROSE_DARK}">Carboxylic Acid</text>
  <text x="418" y="137" text-anchor="middle" font-size="12" font-weight="800" fill="{NAVY}">R–COOH</text>
  <text x="418" y="154" text-anchor="middle" font-size="9.5" font-weight="700" fill="{SLATE_700}">Quỳ đỏ · +CO₃²⁻ → CO₂</text>
  <text x="418" y="167" text-anchor="middle" font-size="9" font-weight="700" fill="{ROSE}">+Alcohol ⇌ Ester</text>

  <!-- Row 2: Secondary Alcohol <-> Ketone -->
  <rect x="32" y="196" width="142" height="62" rx="8" fill="#F0FDFA" stroke="{TEAL}" stroke-width="1.6"/>
  <text x="103" y="215" text-anchor="middle" font-size="11.5" font-weight="800" fill="{TEAL_DARK}">Alcohol bậc 2</text>
  <text x="103" y="234" text-anchor="middle" font-size="12" font-weight="800" fill="{NAVY}">R–CH(OH)–R'</text>
  <text x="103" y="250" text-anchor="middle" font-size="9.5" font-weight="600" fill="{SLATE_600}">(Alcohol bậc 3 khó bị oxh)</text>

  {arrow(176, 218, 224, 218, ROSE, "arr-rose", 2.0)}
  <text x="200" y="211" text-anchor="middle" font-size="9" font-weight="800" fill="{ROSE}">+CuO, t°</text>
  {arrow(224, 236, 176, 236, EMERALD, "arr-emerald", 2.0)}
  <text x="200" y="251" text-anchor="middle" font-size="9" font-weight="800" fill="{EMERALD_DARK}">NaBH₄</text>

  <rect x="226" y="196" width="250" height="62" rx="8" fill="#EEF2FF" stroke="{INDIGO}" stroke-width="1.6"/>
  <text x="351" y="215" text-anchor="middle" font-size="11.5" font-weight="800" fill="{INDIGO}">Ketone   (R–CO–R')</text>
  <text x="351" y="233" text-anchor="middle" font-size="10.5" font-weight="700" fill="{SLATE_700}">• KHÔNG tráng bạc (không có H gắn nhóm C=O)</text>
  <text x="351" y="249" text-anchor="middle" font-size="10" font-weight="800" fill="{AMBER_DARK}">★ Có CH₃–CO–: Pứ Iodoform (+I₂/OH⁻ → CHI₃↓ vàng)</text>

  <!-- Summary note at bottom of left panel -->
  <rect x="32" y="272" width="444" height="62" rx="8" fill="{SLATE_50}" stroke="{SLATE_300}" stroke-width="1.1"/>
  <text x="254" y="292" text-anchor="middle" font-size="10.5" font-weight="800" fill="{NAVY}">t°sôi (cùng M): Carboxylic Acid &gt; Alcohol &gt; Carbonyl &gt; Alkane</text>
  <text x="254" y="310" text-anchor="middle" font-size="10.5" font-weight="700" fill="{TEAL_DARK}">(Do Acid &amp; Alcohol tạo được liên kết Hydrogen liên phân tử bền vững)</text>
  <text x="254" y="326" text-anchor="middle" font-size="10" font-weight="700" fill="{ROSE}">Độ mạnh Acid:  R–COOH  &gt;  H₂CO₃  &gt;  C₆H₅OH (Phenol)  &gt;  H₂O  &gt;  R–OH</text>

  <!-- Right Panel: PHENOL (Ảnh hưởng qua lại giữa -OH và vòng benzene) -->
  <rect x="500" y="52" width="240" height="294" rx="10" fill="#FFFFFF" stroke="{VIOLET}" stroke-width="1.6"/>
  {pill(620, 72, "2. PHENOL (C₆H₅–OH)", 196, 24, "#F5F3FF", VIOLET, "#DDD6FE", 11.5)}

  <!-- Phenol molecule with ortho/para electron density markers -->
  {benzene_ring(620, 162, 34, VIOLET, 2.4)}
  <!-- Bond to -OH at top -->
  <line x1="620" y1="128" x2="620" y2="108" stroke="{ROSE}" stroke-width="2.6"/>
  <text x="620" y="102" text-anchor="middle" font-size="13" font-weight="800" fill="{ROSE}">–O–H</text>
  <!-- Highlight ortho (2,6) and para (4) positions -->
  <circle cx="590" cy="145" r="9" fill="#ECFDF5" stroke="{EMERALD}" stroke-width="1.5"/>
  <text x="590" y="149" text-anchor="middle" font-size="9.5" font-weight="800" fill="{EMERALD_DARK}">o</text>
  <circle cx="650" cy="145" r="9" fill="#ECFDF5" stroke="{EMERALD}" stroke-width="1.5"/>
  <text x="650" y="149" text-anchor="middle" font-size="9.5" font-weight="800" fill="{EMERALD_DARK}">o</text>
  <circle cx="620" cy="196" r="9" fill="#ECFDF5" stroke="{EMERALD}" stroke-width="1.5"/>
  <text x="620" y="200" text-anchor="middle" font-size="9.5" font-weight="800" fill="{EMERALD_DARK}">p</text>

  <!-- Curved arrow showing +C donation from O to ring -->
  <path d="M 636 105 Q 666 114 658 134" fill="none" stroke="{EMERALD}" stroke-width="2" marker-end="url(#arr-emerald)"/>
  <text x="684" y="122" text-anchor="middle" font-size="9.5" font-weight="800" fill="{EMERALD_DARK}">Đẩy e (+C)</text>
  <text x="684" y="134" text-anchor="middle" font-size="9" font-weight="700" fill="{EMERALD_DARK}">vào o, p</text>

  <!-- Effects list -->
  <rect x="512" y="216" width="216" height="58" rx="7" fill="#FFF1F2" stroke="#FECDD3" stroke-width="1.1"/>
  <text x="620" y="233" text-anchor="middle" font-size="10.5" font-weight="800" fill="{ROSE_DARK}">① Vòng hút e ⇒ H linh động hơn</text>
  <text x="620" y="249" text-anchor="middle" font-size="10" font-weight="700" fill="{SLATE_700}">• Tính acid yếu (ko đổi màu quỳ)</text>
  <text x="620" y="264" text-anchor="middle" font-size="10" font-weight="700" fill="{NAVY}">C₆H₅OH + NaOH → C₆H₅ONa + H₂O</text>

  <rect x="512" y="280" width="216" height="56" rx="7" fill="#ECFDF5" stroke="#A7F3D0" stroke-width="1.1"/>
  <text x="620" y="297" text-anchor="middle" font-size="10.5" font-weight="800" fill="{EMERALD_DARK}">② Nhóm –OH hoạt hóa vòng (2,4,6)</text>
  <text x="620" y="313" text-anchor="middle" font-size="10" font-weight="700" fill="{SLATE_700}">• + Nước Br₂ (ngay ở đk thường):</text>
  <text x="620" y="328" text-anchor="middle" font-size="10" font-weight="800" fill="{EMERALD_DARK}">→ 2,4,6-tribromophenol (↓ trắng)</text>
'''
    return wrap_svg(
        11,
        "CHUYỂN HÓA ALCOHOL – CARBONYL – CARBOXYLIC ACID & PHENOL",
        body,
        "Oxi hóa bằng CuO (t°): Alcohol bậc 1 → Aldehyde · Alcohol bậc 2 → Ketone · Phenol tạo ↓ trắng ngay với nước Br₂",
    )


# =============================================================================
# GRADE 12 (8 DIAGRAMS)
# =============================================================================


def diag_chem_12_kntt_1() -> str:
    """Ester hóa thuận nghịch vs Xà phòng hóa một chiều & Cấu trúc phân tử chất giặt rửa + Micelle."""
    # Micelle around oil droplet at (620, 268), radius 24 for oil droplet
    mcx, mcy = 620.0, 268.0
    micelle_svg = []
    for k in range(12):
        ang = math.radians(k * 30)
        x_in = mcx + 18 * math.cos(ang)
        y_in = mcy + 18 * math.sin(ang)
        x_out = mcx + 42 * math.cos(ang)
        y_out = mcy + 42 * math.sin(ang)
        micelle_svg.append(
            f'<line x1="{x_in:.1f}" y1="{y_in:.1f}" x2="{x_out:.1f}" y2="{y_out:.1f}" stroke="{AMBER}" stroke-width="2.2"/>'
            f'<circle cx="{x_out:.1f}" cy="{y_out:.1f}" r="5.5" fill="{BLUE}" stroke="#FFFFFF" stroke-width="1"/>'
        )

    body = f'''
  <!-- Left Panel: Ester hóa vs Xà phòng hóa -->
  <rect x="20" y="52" width="434" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(237, 72, "1. PHẢN ỨNG ESTER HÓA vs XÀ PHÒNG HÓA", 342, 24, "#EFF6FF", BLUE_DARK, "#BFDBFE", 11.5)}

  <!-- Top Box: Ester hóa (thuận nghịch) -->
  <rect x="34" y="96" width="406" height="114" rx="8" fill="#ECFDF5" stroke="{EMERALD}" stroke-width="1.6"/>
  <text x="48" y="114" font-size="11.5" font-weight="800" fill="{EMERALD_DARK}">A. Phản ứng ESTER HÓA  (Thuận nghịch ⇌)</text>
  <text x="237" y="140" text-anchor="middle" font-size="13" font-weight="800" fill="{NAVY}">R–CO[OH]  +  [H]O–R'    ⇌    R–COO–R'  +  H₂O</text>
  <text x="237" y="158" text-anchor="middle" font-size="10.5" font-weight="700" fill="{ROSE}">Xúc tác: H₂SO₄ đặc (hút nước, tăng H%), đun nóng t°</text>
  <rect x="48" y="168" width="378" height="32" rx="6" fill="#FFFFFF" stroke="#A7F3D0" stroke-width="1"/>
  <text x="237" y="182" text-anchor="middle" font-size="10.5" font-weight="700" fill="{TEAL_DARK}">Cơ chế cắt nối: Acid mất –OH, Alcohol mất –H tạo H₂O</text>
  <text x="237" y="196" text-anchor="middle" font-size="10" font-weight="600" fill="{SLATE_600}">Tăng hiệu suất: lấy dư acid/alcohol hoặc chưng cất tách ester</text>

  <!-- Bottom Box: Xà phòng hóa (một chiều) -->
  <rect x="34" y="220" width="406" height="114" rx="8" fill="#FFFBEB" stroke="{AMBER}" stroke-width="1.6"/>
  <text x="48" y="238" font-size="11.5" font-weight="800" fill="{AMBER_DARK}">B. Phản ứng XÀ PHÒNG HÓA  (Một chiều →)</text>
  <text x="237" y="264" text-anchor="middle" font-size="13" font-weight="800" fill="{NAVY}">R–COO–R'  +  NaOH   →   R–COONa  +  R'–OH</text>
  <text x="237" y="282" text-anchor="middle" font-size="10.5" font-weight="700" fill="{AMBER_DARK}">Chất béo (Triglyceride):  (RCOO)₃C₃H₅ + 3NaOH → 3RCOONa + C₃H₅(OH)₃</text>
  <rect x="48" y="292" width="378" height="32" rx="6" fill="#FFFFFF" stroke="#FDE68A" stroke-width="1"/>
  <text x="237" y="306" text-anchor="middle" font-size="10.5" font-weight="700" fill="{ROSE_DARK}">Phản ứng hoàn toàn (một chiều) tạo muối xà phòng + Glycerol</text>
  <text x="237" y="320" text-anchor="middle" font-size="10" font-weight="600" fill="{SLATE_600}">Ester thủy phân trong acid (H⁺, t°): thuận nghịch ⇌</text>

  <!-- Right Panel: Cấu trúc chất giặt rửa & Cơ chế Micelle -->
  <rect x="466" y="52" width="274" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(603, 72, "2. CẤU TẠO XÀ PHÒNG & MICELLE", 242, 24, "#F0FDFA", TEAL_DARK, "#99F6E4", 11.5)}

  <!-- Single amphiphilic surfactant molecule -->
  <rect x="480" y="96" width="246" height="92" rx="8" fill="{SLATE_50}" stroke="{SLATE_200}" stroke-width="1.2"/>
  <text x="603" y="113" text-anchor="middle" font-size="11" font-weight="800" fill="{NAVY}">Phân tử Xà phòng: C₁₅H₃₁COO⁻ Na⁺</text>
  <!-- Zigzag hydrophobic tail -->
  <polyline points="496,144 510,134 524,144 538,134 552,144 566,134 580,144 594,134 608,144 622,134 636,142"
            fill="none" stroke="{AMBER}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
  <!-- Polar hydrophilic head -->
  <circle cx="662" cy="142" r="22" fill="{BLUE}" stroke="#FFFFFF" stroke-width="2"/>
  <text x="662" y="140" text-anchor="middle" font-size="10" font-weight="800" fill="#FFFFFF">COO⁻</text>
  <text x="662" y="152" text-anchor="middle" font-size="9.5" font-weight="700" fill="#DBEAFE">Na⁺</text>

  <text x="556" y="166" text-anchor="middle" font-size="10.5" font-weight="800" fill="{AMBER_DARK}">Đuôi KỊ NƯỚC</text>
  <text x="556" y="179" text-anchor="middle" font-size="9.5" font-weight="600" fill="{SLATE_600}">(gốc R dài, bám dầu mỡ)</text>
  <text x="676" y="176" text-anchor="middle" font-size="10.5" font-weight="800" fill="{BLUE_DARK}">Đầu ƯA NƯỚC</text>

  <!-- Micelle diagram -->
  <rect x="480" y="198" width="246" height="136" rx="8" fill="#EFF6FF" fill-opacity="0.6" stroke="#BFDBFE" stroke-width="1.2"/>
  <text x="603" y="214" text-anchor="middle" font-size="10.5" font-weight="800" fill="{BLUE_DARK}">Cơ chế tẩy rửa: Tạo hạt MICELLE</text>
  {"".join(micelle_svg)}
  <circle cx="{mcx:.1f}" cy="{mcy:.1f}" r="20" fill="#FEF08A" stroke="{AMBER}" stroke-width="2"/>
  <text x="{mcx:.1f}" y="{mcy + 4:.1f}" text-anchor="middle" font-size="10.5" font-weight="800" fill="{AMBER_DARK}">Dầu mỡ</text>

  <!-- Labels beside micelle -->
  <text x="488" y="250" font-size="9.5" font-weight="700" fill="{BLUE_DARK}">Đầu ưa nước</text>
  <text x="488" y="263" font-size="9.5" font-weight="700" fill="{BLUE_DARK}">hướng ra H₂O</text>
  <text x="488" y="294" font-size="9.5" font-weight="700" fill="{AMBER_DARK}">Đuôi kị nước</text>
  <text x="488" y="307" font-size="9.5" font-weight="700" fill="{AMBER_DARK}">cắm vào dầu</text>
  <text x="603" y="328" text-anchor="middle" font-size="9.5" font-weight="700" fill="{ROSE_DARK}">★ Chất giặt rửa tổng hợp dùng tốt cả nước cứng!</text>
'''
    return wrap_svg(
        12,
        "PHẢN ỨNG ESTER HÓA – XÀ PHÒNG HÓA & CẤU TRÚC CHẤT GIẶT RỬA",
        body,
        "Xà phòng (RCOONa) giảm tác dụng trong nước cứng · Chất giặt rửa tổng hợp không kết tủa với Ca²⁺, Mg²⁺",
    )


def diag_chem_12_kntt_2() -> str:
    """Cấu trúc Glucose–Fructose, liên kết glycoside Saccharose–Maltose & mạch Tinh bột–Cellulose."""
    def pyranose(cx: float, cy: float, r: float, col: str) -> str:
        # 6-membered ring with O at top-right vertex (index 1)
        pts = [
            (cx - r, cy),
            (cx - r * 0.5, cy - r * 0.82),
            (cx + r * 0.5, cy - r * 0.82),
            (cx + r, cy),
            (cx + r * 0.5, cy + r * 0.82),
            (cx - r * 0.5, cy + r * 0.82),
        ]
        poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        ox, oy = pts[2]
        return (
            f'<polygon points="{poly}" fill="#FFFFFF" stroke="{col}" stroke-width="2.2"/>'
            f'<circle cx="{ox:.1f}" cy="{oy:.1f}" r="8" fill="#FFFFFF"/>'
            f'<text x="{ox:.1f}" y="{oy + 3.5:.1f}" text-anchor="middle" font-size="11" font-weight="800" fill="{ROSE}">O</text>'
        )

    def furanose(cx: float, cy: float, r: float, col: str) -> str:
        # 5-membered ring with O at top apex
        pts = [
            (cx, cy - r * 0.85),
            (cx + r * 0.92, cy - r * 0.15),
            (cx + r * 0.58, cy + r * 0.80),
            (cx - r * 0.58, cy + r * 0.80),
            (cx - r * 0.92, cy - r * 0.15),
        ]
        poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        ox, oy = pts[0]
        return (
            f'<polygon points="{poly}" fill="#FFFFFF" stroke="{col}" stroke-width="2.2"/>'
            f'<circle cx="{ox:.1f}" cy="{oy:.1f}" r="8" fill="#FFFFFF"/>'
            f'<text x="{ox:.1f}" y="{oy + 3.5:.1f}" text-anchor="middle" font-size="11" font-weight="800" fill="{ROSE}">O</text>'
        )

    body = f'''
  <!-- Panel 1: MONOSACCHARIDE (Glucose & Fructose) -->
  <rect x="20" y="52" width="232" height="294" rx="10" fill="#FFFFFF" stroke="{BLUE}" stroke-width="1.5"/>
  {pill(136, 72, "1. MONOSACCHARIDE (C₆H₁₂O₆)", 212, 24, "#EFF6FF", BLUE_DARK, "#BFDBFE", 11.2)}

  <!-- Glucose -->
  <rect x="32" y="92" width="208" height="114" rx="8" fill="#F8FAFC" stroke="#BFDBFE" stroke-width="1.2"/>
  <text x="136" y="108" text-anchor="middle" font-size="11.5" font-weight="800" fill="{BLUE_DARK}">Glucose (vòng 6 cạnh ↔ mạch hở)</text>
  {pyranose(84, 152, 24, BLUE)}
  <text x="84" y="156" text-anchor="middle" font-size="9.5" font-weight="800" fill="{BLUE_DARK}">α/β-Glu</text>
  <text x="114" y="156" font-size="10" font-weight="800" fill="{ROSE}">–OH</text>
  <text x="136" y="138" font-size="10" font-weight="700" fill="{SLATE_700}">Hở: CH₂OH–(CHOH)₄</text>
  <text x="136" y="154" font-size="10.5" font-weight="800" fill="{ROSE}">       –CH=O</text>
  <text x="136" y="176" font-size="10" font-weight="700" fill="{EMERALD_DARK}">• 5 –OH kề: Cu(OH)₂ xanh</text>
  <text x="136" y="192" font-size="10" font-weight="800" fill="{BLUE_DARK}">• Tráng bạc &amp; mất màu Br₂</text>

  <!-- Fructose -->
  <rect x="32" y="214" width="208" height="120" rx="8" fill="#FFFBEB" stroke="#FDE68A" stroke-width="1.2"/>
  <text x="136" y="232" text-anchor="middle" font-size="11.5" font-weight="800" fill="{AMBER_DARK}">Fructose (vòng 5 cạnh, nhóm C=O)</text>
  {furanose(84, 276, 24, AMBER)}
  <text x="84" y="284" text-anchor="middle" font-size="9.5" font-weight="800" fill="{AMBER_DARK}">β-Fru</text>
  <text x="122" y="264" font-size="10" font-weight="700" fill="{SLATE_700}">Hở: 5 –OH + 1 C=O</text>
  <text x="122" y="280" font-size="10" font-weight="800" fill="{EMERALD_DARK}">• Có tráng bạc (OH⁻):</text>
  <text x="122" y="294" font-size="9.5" font-weight="700" fill="{SLATE_600}">(chuyển hóa ⇌ Glucose)</text>
  <text x="136" y="320" text-anchor="middle" font-size="10.5" font-weight="800" fill="{ROSE}">★ KHÔNG làm mất màu nước Br₂!</text>

  <!-- Panel 2: DISACCHARIDE (Saccharose & Maltose) -->
  <rect x="264" y="52" width="232" height="294" rx="10" fill="#FFFFFF" stroke="{EMERALD}" stroke-width="1.5"/>
  {pill(380, 72, "2. DISACCHARIDE (C₁₂H₂₂O₁₁)", 212, 24, "#ECFDF5", EMERALD_DARK, "#A7F3D0", 11.2)}

  <!-- Saccharose -->
  <rect x="276" y="92" width="208" height="114" rx="8" fill="#F8FAFC" stroke="#A7F3D0" stroke-width="1.2"/>
  <text x="380" y="109" text-anchor="middle" font-size="11.5" font-weight="800" fill="{EMERALD_DARK}">Saccharose  (α-Glu + β-Fru)</text>
  {pyranose(322, 148, 20, BLUE)}
  <text x="322" y="152" text-anchor="middle" font-size="8.5" font-weight="800" fill="{BLUE_DARK}">α-Glu</text>
  <!-- alpha-1,2 glycoside bridge -->
  <path d="M 342 148 Q 374 166 408 148" fill="none" stroke="{ROSE}" stroke-width="2.4"/>
  <circle cx="375" cy="157" r="8" fill="#FFF1F2" stroke="{ROSE}" stroke-width="1.2"/>
  <text x="375" y="160.5" text-anchor="middle" font-size="9.5" font-weight="800" fill="{ROSE}">O</text>
  {furanose(432, 148, 20, AMBER)}
  <text x="432" y="155" text-anchor="middle" font-size="8.5" font-weight="800" fill="{AMBER_DARK}">β-Fru</text>
  <text x="380" y="182" text-anchor="middle" font-size="10" font-weight="800" fill="{ROSE}">LK α-1,2-glycoside (hết –OH bán acetal)</text>
  <text x="380" y="198" text-anchor="middle" font-size="10" font-weight="700" fill="{SLATE_700}">⇒ KHÔNG mở vòng, KHÔNG tráng bạc</text>

  <!-- Maltose -->
  <rect x="276" y="214" width="208" height="120" rx="8" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.2"/>
  <text x="380" y="232" text-anchor="middle" font-size="11.5" font-weight="800" fill="{TEAL_DARK}">Maltose  (α-Glu + α-Glu)</text>
  {pyranose(324, 272, 20, BLUE)}
  <text x="324" y="276" text-anchor="middle" font-size="8.5" font-weight="800" fill="{BLUE_DARK}">α-Glu</text>
  <path d="M 344 272 Q 374 290 404 272" fill="none" stroke="{TEAL}" stroke-width="2.4"/>
  <circle cx="374" cy="281" r="8" fill="#F0FDFA" stroke="{TEAL}" stroke-width="1.2"/>
  <text x="374" y="284.5" text-anchor="middle" font-size="9.5" font-weight="800" fill="{TEAL_DARK}">O</text>
  {pyranose(424, 272, 20, BLUE)}
  <text x="424" y="276" text-anchor="middle" font-size="8.5" font-weight="800" fill="{BLUE_DARK}">α-Glu</text>
  <text x="454" y="276" font-size="9.5" font-weight="800" fill="{EMERALD_DARK}">–OH</text>
  <text x="380" y="308" text-anchor="middle" font-size="10" font-weight="800" fill="{TEAL_DARK}">LK α-1,4-glycoside (còn –OH ở C1)</text>
  <text x="380" y="324" text-anchor="middle" font-size="10" font-weight="800" fill="{EMERALD_DARK}">⇒ Mở vòng được, CÓ tráng bạc!</text>

  <!-- Panel 3: POLYSACCHARIDE (Tinh bột & Cellulose) -->
  <rect x="508" y="52" width="232" height="294" rx="10" fill="#FFFFFF" stroke="{INDIGO}" stroke-width="1.5"/>
  {pill(624, 72, "3. POLYSACCHARIDE (C₆H₁₀O₅)ₙ", 212, 24, "#EEF2FF", INDIGO, "#C7D2FE", 11.2)}

  <!-- Starch: Amylose + Amylopectin -->
  <rect x="520" y="92" width="208" height="122" rx="8" fill="#F8FAFC" stroke="#C7D2FE" stroke-width="1.2"/>
  <text x="624" y="109" text-anchor="middle" font-size="11.5" font-weight="800" fill="{INDIGO}">Tinh bột  (mắt xích α-glucose)</text>
  <!-- Helical amylose -->
  <path d="M 534 134 C 546 118, 560 118, 572 134 C 584 150, 598 150, 610 134 C 622 118, 636 118, 648 134"
        fill="none" stroke="{INDIGO}" stroke-width="2.6"/>
  <text x="688" y="138" text-anchor="middle" font-size="9.5" font-weight="800" fill="{INDIGO}">Amylose (xoắn)</text>
  <!-- Branched amylopectin -->
  <line x1="534" y1="168" x2="646" y2="168" stroke="{BLUE}" stroke-width="2.6"/>
  <line x1="564" y1="168" x2="584" y2="152" stroke="{BLUE}" stroke-width="2.2"/>
  <line x1="604" y1="168" x2="624" y2="152" stroke="{BLUE}" stroke-width="2.2"/>
  <text x="688" y="168" text-anchor="middle" font-size="9.5" font-weight="800" fill="{BLUE_DARK}">Amylopectin</text>
  <text x="688" y="180" text-anchor="middle" font-size="9" font-weight="700" fill="{SLATE_600}">(phân nhánh)</text>
  <text x="624" y="196" text-anchor="middle" font-size="9.5" font-weight="700" fill="{SLATE_700}">LK α-1,4 &amp; α-1,6-glycoside</text>
  <text x="624" y="209" text-anchor="middle" font-size="10" font-weight="800" fill="{INDIGO}">★ Hồ tinh bột + I₂ → XANH TÍM</text>

  <!-- Cellulose -->
  <rect x="520" y="222" width="208" height="112" rx="8" fill="#ECFDF5" stroke="#A7F3D0" stroke-width="1.2"/>
  <text x="624" y="240" text-anchor="middle" font-size="11.5" font-weight="800" fill="{EMERALD_DARK}">Cellulose  (mắt xích β-glucose)</text>
  <!-- Straight parallel H-bonded chains -->
  <line x1="536" y1="262" x2="712" y2="262" stroke="{EMERALD}" stroke-width="3"/>
  <line x1="536" y1="282" x2="712" y2="282" stroke="{EMERALD}" stroke-width="3"/>
  <g stroke="{ROSE}" stroke-width="1.6" stroke-dasharray="3 2">
    <line x1="562" y1="264" x2="562" y2="280"/>
    <line x1="604" y1="264" x2="604" y2="280"/>
    <line x1="646" y1="264" x2="646" y2="280"/>
    <line x1="688" y1="264" x2="688" y2="280"/>
  </g>
  <text x="624" y="300" text-anchor="middle" font-size="10" font-weight="800" fill="{TEAL_DARK}">LK β-1,4-glycoside · Mạch KHÔNG nhánh</text>
  <text x="624" y="316" text-anchor="middle" font-size="9.5" font-weight="700" fill="{SLATE_700}">[C₆H₇O₂(OH)₃]ₙ · Tan trong nước Schweizer</text>
  <text x="624" y="329" text-anchor="middle" font-size="9.5" font-weight="700" fill="{ROSE_DARK}">+ HNO₃ đặc/H₂SO₄ đặc → Cellulose trinitrate</text>
'''
    return wrap_svg(
        12,
        "CẤU TRÚC & TÍNH CHẤT CARBOHYDRATE (MONO – DI – POLYSACCHARIDE)",
        body,
        "Tráng bạc: Glucose, Fructose, Maltose (Saccharose, Tinh bột, Cellulose KHÔNG tráng bạc) · Thủy phân tạo Mono",
    )


def diag_chem_12_ctst_3() -> str:
    """Tính lưỡng tính Amino Acid (ion lưỡng cực theo pH), liên kết Peptide (-CO-NH-) & phản ứng màu Biuret."""
    body = f'''
  <!-- Left Panel: Tính lưỡng tính Amino Acid (Glycine theo pH) -->
  <rect x="20" y="52" width="356" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(198, 72, "1. TÍNH LƯỠNG TÍNH AMINO ACID (THEO pH)", 320, 24, "#EFF6FF", BLUE_DARK, "#BFDBFE", 11.5)}

  <!-- Center Zwitterion (pH ≈ pI ≈ 6) -->
  <rect x="64" y="172" width="268" height="58" rx="9" fill="#ECFDF5" stroke="{EMERALD}" stroke-width="2"/>
  <text x="198" y="191" text-anchor="middle" font-size="11" font-weight="800" fill="{EMERALD_DARK}">DẠNG ION LƯỠNG CỰC (pH ≈ pI ≈ 6)</text>
  <text x="198" y="213" text-anchor="middle" font-size="13.5" font-weight="800" fill="{NAVY}">⁺H₃N — CH₂ — COO⁻</text>
  <text x="198" y="226" text-anchor="middle" font-size="9.5" font-weight="700" fill="{TEAL_DARK}">Tổng điện tích = 0 (không dịch chuyển trong điện trường)</text>

  <!-- Up to Acidic form (pH thấp) -->
  {arrow(198, 172, 198, 148, ROSE, "arr-rose", 2.2)}
  <text x="242" y="164" font-size="10.5" font-weight="800" fill="{ROSE}">+ H⁺ (pH &lt; pI)</text>
  <rect x="52" y="96" width="292" height="50" rx="8" fill="#FFF1F2" stroke="{ROSE}" stroke-width="1.6"/>
  <text x="198" y="114" text-anchor="middle" font-size="11" font-weight="800" fill="{ROSE_DARK}">Môi trường ACID (dạng Cation +1)</text>
  <text x="198" y="134" text-anchor="middle" font-size="13" font-weight="800" fill="{NAVY}">⁺H₃N — CH₂ — COOH   (di chuyển về Cực Âm)</text>

  <!-- Down to Basic form (pH cao) -->
  {arrow(198, 230, 198, 256, BLUE, "arr-blue", 2.2)}
  <text x="242" y="248" font-size="10.5" font-weight="800" fill="{BLUE}">+ OH⁻ (pH &gt; pI)</text>
  <rect x="52" y="258" width="292" height="50" rx="8" fill="#EFF6FF" stroke="{BLUE}" stroke-width="1.6"/>
  <text x="198" y="276" text-anchor="middle" font-size="11" font-weight="800" fill="{BLUE_DARK}">Môi trường BASE (dạng Anion −1)</text>
  <text x="198" y="296" text-anchor="middle" font-size="13" font-weight="800" fill="{NAVY}">H₂N — CH₂ — COO⁻   (di chuyển về Cực Dương)</text>

  <text x="198" y="330" text-anchor="middle" font-size="10.5" font-weight="700" fill="{SLATE_700}">Đổi màu quỳ: Gly/Ala/Val (ko đổi) · Lys (xanh) · Glu (đỏ)</text>

  <!-- Right-Top Panel: Liên kết Peptide (-CO-NH-) -->
  <rect x="388" y="52" width="352" height="156" rx="10" fill="#FFFFFF" stroke="{INDIGO}" stroke-width="1.5"/>
  {pill(564, 72, "2. LIÊN KẾT PEPTIDE (–CO–NH–)", 262, 24, "#EEF2FF", INDIGO, "#C7D2FE", 11.5)}

  <text x="564" y="102" text-anchor="middle" font-size="11" font-weight="700" fill="{SLATE_700}">Ngưng tụ các α-amino acid (loại H₂O giữa –COOH và –NH₂):</text>

  <!-- Peptide chain visual with highlighted -CO-NH- box -->
  <rect x="402" y="114" width="324" height="52" rx="8" fill="{SLATE_50}" stroke="{SLATE_300}" stroke-width="1.2"/>
  <text x="454" y="144" text-anchor="middle" font-size="12.5" font-weight="800" fill="{BLUE_DARK}">H₂N–CH(R₁)–</text>
  <rect x="504" y="122" width="76" height="34" rx="6" fill="#FFE4E6" stroke="{ROSE}" stroke-width="2"/>
  <text x="542" y="144" text-anchor="middle" font-size="13" font-weight="800" fill="{ROSE_DARK}">CO–NH</text>
  <text x="652" y="144" text-anchor="middle" font-size="12.5" font-weight="800" fill="{EMERALD_DARK}">–CH(R₂)–COOH</text>

  <!-- N-term & C-term annotations -->
  <text x="444" y="182" text-anchor="middle" font-size="10.5" font-weight="800" fill="{BLUE_DARK}">← Đầu N (–NH₂)</text>
  <text x="542" y="182" text-anchor="middle" font-size="10.5" font-weight="800" fill="{ROSE}">Liên kết Peptide</text>
  <text x="668" y="182" text-anchor="middle" font-size="10.5" font-weight="800" fill="{EMERALD_DARK}">Đầu C (–COOH) →</text>
  <text x="564" y="199" text-anchor="middle" font-size="10" font-weight="700" fill="{SLATE_600}">Chuỗi k gốc α-amino acid có đúng (k − 1) liên kết peptide</text>

  <!-- Right-Bottom Panel: Phản ứng màu Biuret -->
  <rect x="388" y="218" width="352" height="128" rx="10" fill="#FFFFFF" stroke="{VIOLET}" stroke-width="1.6"/>
  {pill(564, 238, "3. PHẢN ỨNG MÀU BIURET (NHẬN BIẾT PEPTIDE)", 320, 23, "#F5F3FF", VIOLET, "#DDD6FE", 11.2)}

  <!-- Visual test tube / beaker comparison -->
  <rect x="404" y="258" width="136" height="76" rx="8" fill="#F8FAFC" stroke="{SLATE_300}" stroke-width="1.2"/>
  <text x="472" y="276" text-anchor="middle" font-size="11" font-weight="800" fill="{SLATE_700}">Dipeptide (1 LK)</text>
  <text x="472" y="294" text-anchor="middle" font-size="10.5" font-weight="700" fill="{SLATE_600}">VD: Gly–Ala</text>
  <rect x="424" y="303" width="96" height="22" rx="5" fill="#DBEAFE" stroke="{BLUE}" stroke-width="1"/>
  <text x="472" y="318" text-anchor="middle" font-size="10.5" font-weight="800" fill="{BLUE_DARK}">KHÔNG tạo màu tím</text>

  <rect x="552" y="258" width="174" height="76" rx="8" fill="#F5F3FF" stroke="{VIOLET}" stroke-width="1.6"/>
  <text x="639" y="276" text-anchor="middle" font-size="11" font-weight="800" fill="{VIOLET}">Tripeptide trở lên / Protein</text>
  <text x="639" y="293" text-anchor="middle" font-size="10" font-weight="700" fill="{SLATE_700}">(≥ 2 LK peptide) + Cu(OH)₂/OH⁻</text>
  <rect x="572" y="302" width="134" height="24" rx="5" fill="{VIOLET}"/>
  <text x="639" y="318" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">★ PHỨC MÀU TÍM ĐẶC TRƯNG</text>
'''
    return wrap_svg(
        12,
        "TÍNH LƯỠNG TÍNH AMINO ACID, LIÊN KẾT PEPTIDE & PHẢN ỨNG BIURET",
        body,
        "Amino acid tồn tại ion lưỡng cực (rắn, t°nc cao) · Biuret phân biệt Tripeptide/Protein với Dipeptide & Amino acid",
    )


def diag_chem_12_kntt_3() -> str:
    """So sánh Trùng hợp vs Trùng ngưng & 3 cấu trúc mạch Polymer (không nhánh, phân nhánh, mạng không gian)."""
    # Draw bead chains for 3 polymer architectures
    # 1. Linear chain
    lin_beads = "".join(
        f'<circle cx="{52 + i * 24}" cy="272" r="8.5" fill="{BLUE}" stroke="#FFFFFF" stroke-width="1.4"/>'
        for i in range(8)
    )
    lin_line = f'<line x1="52" y1="272" x2="220" y2="272" stroke="{NAVY}" stroke-width="2.6"/>'

    # 2. Branched chain
    br_main = f'<line x1="286" y1="276" x2="454" y2="276" stroke="{NAVY}" stroke-width="2.6"/>'
    br_subs = (
        f'<line x1="334" y1="276" x2="354" y2="246" stroke="{TEAL}" stroke-width="2.2"/>'
        f'<line x1="394" y1="276" x2="414" y2="246" stroke="{TEAL}" stroke-width="2.2"/>'
        f'<line x1="362" y1="276" x2="380" y2="302" stroke="{TEAL}" stroke-width="2.2"/>'
    )
    br_beads = "".join(
        f'<circle cx="{286 + i * 24}" cy="276" r="7.5" fill="{TEAL}" stroke="#FFFFFF" stroke-width="1.2"/>'
        for i in range(8)
    ) + "".join(
        f'<circle cx="{x}" cy="{y}" r="6.5" fill="{EMERALD}" stroke="#FFFFFF" stroke-width="1.2"/>'
        for x, y in [(344, 261), (354, 246), (404, 261), (414, 246), (371, 289), (380, 302)]
    )

    # 3. Cross-linked network
    net_lines = (
        f'<line x1="526" y1="252" x2="704" y2="252" stroke="{NAVY}" stroke-width="2.4"/>'
        f'<line x1="526" y1="296" x2="704" y2="296" stroke="{NAVY}" stroke-width="2.4"/>'
        f'<line x1="556" y1="252" x2="556" y2="296" stroke="{ROSE}" stroke-width="2.8"/>'
        f'<line x1="616" y1="252" x2="616" y2="296" stroke="{ROSE}" stroke-width="2.8"/>'
        f'<line x1="676" y1="252" x2="676" y2="296" stroke="{ROSE}" stroke-width="2.8"/>'
    )
    net_beads = "".join(
        f'<circle cx="{526 + i * 30}" cy="{y}" r="7" fill="{INDIGO}" stroke="#FFFFFF" stroke-width="1.2"/>'
        for y in (252, 296)
        for i in range(7)
    ) + "".join(
        f'<circle cx="{x}" cy="274" r="5.5" fill="{ROSE}" stroke="#FFFFFF" stroke-width="1"/>'
        for x in (556, 616, 676)
    )

    body = f'''
  <!-- Top Left: TRÙNG HỢP -->
  <rect x="20" y="52" width="352" height="148" rx="10" fill="#FFFFFF" stroke="{BLUE}" stroke-width="1.6"/>
  {pill(196, 72, "1. PHẢN ỨNG TRÙNG HỢP (ADDITION)", 280, 23, "#EFF6FF", BLUE_DARK, "#BFDBFE", 11.5)}
  <text x="34" y="102" font-size="11" font-weight="800" fill="{BLUE_DARK}">• Điều kiện Monomer: Có nối đôi C=C hoặc vòng kém bền</text>
  <text x="34" y="121" font-size="11" font-weight="700" fill="{SLATE_700}">• KHÔNG giải phóng phân tử nhỏ (m_polymer = m_monomer)</text>
  <rect x="34" y="132" width="324" height="32" rx="6" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
  <text x="196" y="152" text-anchor="middle" font-size="12" font-weight="800" fill="{NAVY}">n CH₂=CH₂   →   (–CH₂–CH₂–)ₙ   (PE)</text>
  <text x="34" y="182" font-size="10.5" font-weight="700" fill="{TEAL_DARK}">Điển hình: PE, PP, PVC, PS, PMMA (thủy tinh hữu cơ),</text>
  <text x="34" y="195" font-size="10.5" font-weight="700" fill="{TEAL_DARK}">Tơ Nitron (Olron), Cao su Buna, Cao su Isoprene</text>

  <!-- Top Right: TRÙNG NGƯNG -->
  <rect x="388" y="52" width="352" height="148" rx="10" fill="#FFFFFF" stroke="{EMERALD}" stroke-width="1.6"/>
  {pill(564, 72, "2. PHẢN ỨNG TRÙNG NGƯNG (CONDENSATION)", 310, 23, "#ECFDF5", EMERALD_DARK, "#A7F3D0", 11.5)}
  <text x="402" y="102" font-size="11" font-weight="800" fill="{EMERALD_DARK}">• Điều kiện Monomer: Có ≥ 2 nhóm chức có khả năng phản ứng</text>
  <text x="402" y="121" font-size="11" font-weight="700" fill="{ROSE_DARK}">• CÓ tách phân tử nhỏ (thường là H₂O, HCl, NH₃...)</text>
  <rect x="402" y="132" width="324" height="32" rx="6" fill="#ECFDF5" stroke="#A7F3D0" stroke-width="1"/>
  <text x="564" y="152" text-anchor="middle" font-size="11.5" font-weight="800" fill="{NAVY}">H₂N(CH₂)₆NH₂ + HOOC(CH₂)₄COOH → Nylon-6,6 + H₂O</text>
  <text x="402" y="182" font-size="10.5" font-weight="700" fill="{INDIGO}">Điển hình: Tơ Nylon-6,6; Tơ Nylon-6 (capron);</text>
  <text x="402" y="195" font-size="10.5" font-weight="700" fill="{INDIGO}">Tơ Lapsan (PET — polyester); Nhựa PPF (Bakelite)</text>

  <!-- Bottom Section: 3 Cấu trúc mạch Polymer -->
  <rect x="20" y="210" width="720" height="136" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="380" y="229" text-anchor="middle" font-size="12" font-weight="800" fill="{NAVY}">3. BA DẠNG CẤU TRÚC MẠCH POLYMER</text>

  <!-- Sub-card 1: Mạch không nhánh -->
  <rect x="32" y="238" width="220" height="98" rx="8" fill="#F8FAFC" stroke="#BFDBFE" stroke-width="1.2"/>
  {lin_line}{lin_beads}
  <text x="142" y="308" text-anchor="middle" font-size="11.5" font-weight="800" fill="{BLUE_DARK}">Mạch KHÔNG nhánh</text>
  <text x="142" y="325" text-anchor="middle" font-size="10" font-weight="700" fill="{SLATE_600}">PE, PVC, Amylose, Cellulose, Tơ</text>

  <!-- Sub-card 2: Mạch phân nhánh -->
  <rect x="266" y="238" width="224" height="98" rx="8" fill="#F8FAFC" stroke="#99F6E4" stroke-width="1.2"/>
  {br_main}{br_subs}{br_beads}
  <text x="378" y="317" text-anchor="middle" font-size="11.5" font-weight="800" fill="{TEAL_DARK}">Mạch PHÂN nhánh</text>
  <text x="378" y="331" text-anchor="middle" font-size="10" font-weight="700" fill="{SLATE_600}">Amylopectin, Glycogen</text>

  <!-- Sub-card 3: Mạng không gian -->
  <rect x="504" y="238" width="224" height="98" rx="8" fill="#F8FAFC" stroke="#C7D2FE" stroke-width="1.2"/>
  {net_lines}{net_beads}
  <text x="616" y="317" text-anchor="middle" font-size="11.5" font-weight="800" fill="{INDIGO}">Mạng KHÔNG GIAN (cầu –S–S–)</text>
  <text x="616" y="331" text-anchor="middle" font-size="10" font-weight="700" fill="{ROSE_DARK}">Cao su lưu hóa, Nhựa Bakelite (bền nhiệt)</text>
'''
    return wrap_svg(
        12,
        "PHẢN ỨNG TRÙNG HỢP – TRÙNG NGƯNG & CẤU TRÚC MẠCH POLYMER",
        body,
        "Chất dẻo (PE, PVC, PS) · Tơ tổng hợp (Nylon, Nitron) · Tơ bán tổng hợp (Visco, Acetate) · Cao su lưu hóa (mạng KG)",
    )


def diag_chem_12_kntt_4() -> str:
    """Sơ đồ Pin Galvani Zn–Cu (Anode, Cathode, cầu muối, dòng e) & Bình Điện phân dung dịch."""
    body = f'''
  <!-- Left Panel: PIN GALVANI Zn - Cu -->
  <rect x="20" y="52" width="388" height="294" rx="10" fill="#FFFFFF" stroke="{EMERALD}" stroke-width="1.6"/>
  {pill(214, 72, "1. PIN GALVANI Zn – Cu (HÓA NĂNG → ĐIỆN NĂNG)", 344, 24, "#ECFDF5", EMERALD_DARK, "#A7F3D0", 11.2)}

  <!-- External wire & Voltmeter -->
  <polyline points="92,158 92,110 184,110" fill="none" stroke="{SLATE_700}" stroke-width="2.2"/>
  <polyline points="244,110 336,110 336,158" fill="none" stroke="{SLATE_700}" stroke-width="2.2"/>
  <!-- Electron flow arrows along wire -->
  {arrow(102, 102, 162, 102, ROSE, "arr-rose", 2.2)}
  <text x="132" y="96" text-anchor="middle" font-size="10.5" font-weight="800" fill="{ROSE}">dòng e⁻ →</text>
  {arrow(262, 102, 322, 102, ROSE, "arr-rose", 2.2)}
  <text x="292" y="96" text-anchor="middle" font-size="10.5" font-weight="800" fill="{ROSE}">dòng e⁻ →</text>
  <!-- Voltmeter circle -->
  <circle cx="214" cy="110" r="22" fill="#FFFBEB" stroke="{AMBER}" stroke-width="2.2"/>
  <text x="214" y="108" text-anchor="middle" font-size="11" font-weight="800" fill="{AMBER_DARK}">V</text>
  <text x="214" y="121" text-anchor="middle" font-size="9.5" font-weight="800" fill="{NAVY}">+1,10 V</text>

  <!-- Left Beaker (ZnSO4) -->
  <path d="M 44 172 L 44 264 Q 44 270 50 270 L 164 270 Q 170 270 170 264 L 170 172" fill="none" stroke="{SLATE_500}" stroke-width="2"/>
  <rect x="46" y="198" width="122" height="70" rx="4" fill="url(#sol-teal)"/>
  <!-- Zn electrode (Anode -) -->
  <rect x="80" y="156" width="24" height="96" rx="3" fill="{SLATE_400}" stroke="{SLATE_700}" stroke-width="1.6"/>
  <text x="92" y="180" text-anchor="middle" font-size="12" font-weight="800" fill="#FFFFFF">Zn</text>
  <text x="92" y="150" text-anchor="middle" font-size="10.5" font-weight="800" fill="{ROSE}">Anode (−)</text>
  <text x="108" y="262" text-anchor="middle" font-size="10" font-weight="700" fill="{TEAL_DARK}">dd ZnSO₄ 1M</text>

  <!-- Right Beaker (CuSO4) -->
  <path d="M 258 172 L 258 264 Q 258 270 264 270 L 378 270 Q 384 270 384 264 L 384 172" fill="none" stroke="{SLATE_500}" stroke-width="2"/>
  <rect x="260" y="198" width="122" height="70" rx="4" fill="url(#sol-blue)"/>
  <!-- Cu electrode (Cathode +) -->
  <rect x="324" y="156" width="24" height="96" rx="3" fill="#EA580C" stroke="#9A3412" stroke-width="1.6"/>
  <text x="336" y="180" text-anchor="middle" font-size="12" font-weight="800" fill="#FFFFFF">Cu</text>
  <text x="336" y="150" text-anchor="middle" font-size="10.5" font-weight="800" fill="{BLUE_DARK}">Cathode (+)</text>
  <text x="318" y="262" text-anchor="middle" font-size="10" font-weight="700" fill="{BLUE_DARK}">dd CuSO₄ 1M</text>

  <!-- Salt Bridge (U-tube) -->
  <path d="M 144 224 L 144 166 Q 144 148 164 148 L 264 148 Q 284 148 284 166 L 284 224"
        fill="none" stroke="{INDIGO}" stroke-width="14" stroke-linecap="round"/>
  <path d="M 144 224 L 144 166 Q 144 148 164 148 L 264 148 Q 284 148 284 166 L 284 224"
        fill="none" stroke="#EEF2FF" stroke-width="10" stroke-linecap="round"/>
  <text x="214" y="152" text-anchor="middle" font-size="9.5" font-weight="800" fill="{INDIGO}">Cầu muối (KCl)</text>
  <text x="174" y="170" text-anchor="middle" font-size="9" font-weight="800" fill="{ROSE}">← Cl⁻</text>
  <text x="254" y="170" text-anchor="middle" font-size="9" font-weight="800" fill="{BLUE_DARK}">K⁺ →</text>

  <!-- Half-reactions under Galvanic Cell -->
  <rect x="32" y="278" width="174" height="58" rx="7" fill="#FFF1F2" stroke="#FECDD3" stroke-width="1.1"/>
  <text x="119" y="294" text-anchor="middle" font-size="10.5" font-weight="800" fill="{ROSE_DARK}">Anode (−): Sự OXI HÓA</text>
  <text x="119" y="311" text-anchor="middle" font-size="11" font-weight="800" fill="{NAVY}">Zn → Zn²⁺ + 2e</text>
  <text x="119" y="326" text-anchor="middle" font-size="9.5" font-weight="700" fill="{SLATE_600}">(Thanh Zn bị tan dần)</text>

  <rect x="214" y="278" width="182" height="58" rx="7" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
  <text x="305" y="294" text-anchor="middle" font-size="10.5" font-weight="800" fill="{BLUE_DARK}">Cathode (+): Sự KHỬ</text>
  <text x="305" y="311" text-anchor="middle" font-size="11" font-weight="800" fill="{NAVY}">Cu²⁺ + 2e → Cu↓</text>
  <text x="305" y="326" text-anchor="middle" font-size="9.5" font-weight="700" fill="{SLATE_600}">(Cu bám lên thanh Cu)</text>

  <!-- Right Panel: BÌNH ĐIỆN PHÂN DUNG DỊCH CuSO4 -->
  <rect x="420" y="52" width="320" height="294" rx="10" fill="#FFFFFF" stroke="{INDIGO}" stroke-width="1.6"/>
  {pill(580, 72, "2. BÌNH ĐIỆN PHÂN dd CuSO₄ (ĐIỆN → HÓA)", 294, 24, "#EEF2FF", INDIGO, "#C7D2FE", 11.2)}

  <!-- DC Power source -->
  <polyline points="512,158 512,106 558,106" fill="none" stroke="{SLATE_700}" stroke-width="2.2"/>
  <polyline points="602,106 648,106 648,158" fill="none" stroke="{SLATE_700}" stroke-width="2.2"/>
  <rect x="556" y="92" width="48" height="28" rx="6" fill="{NAVY}"/>
  <text x="580" y="110" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">DC ±</text>
  <text x="536" y="100" text-anchor="middle" font-size="12" font-weight="800" fill="{BLUE}">(−)</text>
  <text x="624" y="100" text-anchor="middle" font-size="12" font-weight="800" fill="{ROSE}">(+)</text>

  <!-- Electrolytic cell tank -->
  <path d="M 456 168 L 456 264 Q 456 270 462 270 L 698 270 Q 704 270 704 264 L 704 168" fill="none" stroke="{SLATE_500}" stroke-width="2"/>
  <rect x="458" y="192" width="244" height="76" rx="4" fill="url(#sol-blue)"/>

  <!-- Cathode (-) graphite with Cu plating -->
  <rect x="500" y="156" width="24" height="92" rx="3" fill="{SLATE_700}" stroke="#EA580C" stroke-width="2.4"/>
  <text x="512" y="148" text-anchor="middle" font-size="10.5" font-weight="800" fill="{BLUE_DARK}">Cathode (−)</text>
  <text x="480" y="232" text-anchor="middle" font-size="9.5" font-weight="800" fill="#9A3412">Cu↓</text>

  <!-- Anode (+) graphite with O2 bubbles -->
  <rect x="636" y="156" width="24" height="92" rx="3" fill="{SLATE_700}" stroke="{SLATE_900}" stroke-width="1.6"/>
  <text x="648" y="148" text-anchor="middle" font-size="10.5" font-weight="800" fill="{ROSE}">Anode (+)</text>
  <circle cx="672" cy="212" r="4.5" fill="#FFFFFF" stroke="{ROSE}" stroke-width="1.4"/>
  <circle cx="678" cy="198" r="3.5" fill="#FFFFFF" stroke="{ROSE}" stroke-width="1.4"/>
  <text x="684" y="230" text-anchor="middle" font-size="9.5" font-weight="800" fill="{ROSE_DARK}">O₂↑</text>

  <!-- Ion migration arrows inside solution -->
  {arrow(576, 224, 534, 224, BLUE, "arr-blue", 2.0)}
  <text x="556" y="216" text-anchor="middle" font-size="10" font-weight="800" fill="{NAVY}">Cu²⁺</text>
  {arrow(586, 246, 628, 246, ROSE, "arr-rose", 2.0)}
  <text x="606" y="240" text-anchor="middle" font-size="10" font-weight="800" fill="{ROSE_DARK}">SO₄²⁻</text>

  <!-- Equations under Electrolytic Cell -->
  <rect x="432" y="278" width="296" height="58" rx="7" fill="#EEF2FF" stroke="#C7D2FE" stroke-width="1.1"/>
  <text x="580" y="295" text-anchor="middle" font-size="10.5" font-weight="800" fill="{BLUE_DARK}">Cathode (−) [Khử]:   Cu²⁺ + 2e → Cu↓</text>
  <text x="580" y="312" text-anchor="middle" font-size="10.5" font-weight="800" fill="{ROSE_DARK}">Anode (+) [Oxh]:   2H₂O → O₂↑ + 4H⁺ + 4e</text>
  <text x="580" y="328" text-anchor="middle" font-size="10" font-weight="700" fill="{SLATE_700}">Tổng: 2CuSO₄ + 2H₂O → 2Cu + O₂↑ + 2H₂SO₄</text>
'''
    return wrap_svg(
        12,
        "PIN GALVANI Zn–Cu & BÌNH ĐIỆN PHÂN DUNG DỊCH (ĐIỆN CỰC TRƠ)",
        body,
        "Quy tắc bất biến cho Pin & Điện phân:  ANODE luôn OXI HÓA · CATHODE luôn KHỬ  |  E°_pin = E°_cathode − E°_anode",
    )


def diag_chem_12_cd_4() -> str:
    """Dãy điện hóa kim loại & Cơ chế Ăn mòn điện hóa (pin cục bộ Fe–C) + Bảo vệ Cathode (tấm Zn hy sinh)."""
    # Electrochemical series couples
    couples = [
        ("K⁺", "K"), ("Na⁺", "Na"), ("Mg²⁺", "Mg"), ("Al³⁺", "Al"), ("Zn²⁺", "Zn"),
        ("Fe²⁺", "Fe"), ("2H⁺", "H₂"), ("Cu²⁺", "Cu"), ("Fe³⁺", "Fe²⁺"), ("Ag⁺", "Ag"), ("Au³⁺", "Au"),
    ]
    series_svg = []
    for i, (ox, red) in enumerate(couples):
        x = 58 + i * 62
        hi = ox == "2H⁺"
        bg = "#FFF1F2" if hi else ("#EFF6FF" if i < 6 else "#ECFDF5")
        bc = ROSE if hi else (BLUE if i < 6 else EMERALD)
        series_svg.append(
            f'<rect x="{x - 24}" y="78" width="48" height="44" rx="6" fill="{bg}" stroke="{bc}" stroke-width="1.4"/>'
            f'<text x="{x}" y="95" text-anchor="middle" font-size="10.5" font-weight="800" fill="{bc}">{ox}</text>'
            f'<line x1="{x - 16}" y1="100" x2="{x + 16}" y2="100" stroke="{SLATE_400}" stroke-width="1"/>'
            f'<text x="{x}" y="115" text-anchor="middle" font-size="10.5" font-weight="800" fill="{NAVY}">{red}</text>'
        )

    body = f'''
  <!-- Top Panel: Dãy điện hóa kim loại -->
  <rect x="20" y="52" width="720" height="106" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  <text x="380" y="70" text-anchor="middle" font-size="11.5" font-weight="800" fill="{NAVY}">1. DÃY ĐIỆN HÓA CHUẨN CỦA KIM LOẠI  (E° tăng dần từ trái sang phải →)</text>
  {"".join(series_svg)}
  <!-- Bottom trend arrows under series -->
  {arrow(42, 136, 354, 136, EMERALD, "arr-emerald", 2.0)}
  <text x="198" y="150" text-anchor="middle" font-size="10.5" font-weight="800" fill="{EMERALD_DARK}">Tính OXI HÓA của cation tăng dần →</text>
  {arrow(718, 136, 404, 136, ROSE, "arr-rose", 2.0)}
  <text x="562" y="150" text-anchor="middle" font-size="10.5" font-weight="800" fill="{ROSE}">← Tính KHỬ của kim loại tăng dần (Quy tắc α)</text>

  <!-- Bottom Left: Ăn mòn điện hóa (Pin cục bộ Fe-C) -->
  <rect x="20" y="168" width="380" height="178" rx="10" fill="#FFFFFF" stroke="{ROSE}" stroke-width="1.6"/>
  {pill(210, 188, "2. ĂN MÒN ĐIỆN HÓA (PIN CỤC BỘ Fe–C)", 310, 22, "#FFF1F2", ROSE_DARK, "#FECDD3", 11.2)}

  <!-- Water droplet with O2/CO2 on top of Fe-C alloy bar -->
  <path d="M 68 258 Q 210 194 352 258 Z" fill="#DBEAFE" fill-opacity="0.7" stroke="{BLUE}" stroke-width="1.6"/>
  <text x="210" y="220" text-anchor="middle" font-size="10" font-weight="800" fill="{BLUE_DARK}">Màng nước ẩm (O₂, CO₂ hòa tan)</text>

  <!-- Fe-C metal block -->
  <rect x="44" y="258" width="332" height="36" rx="4" fill="#CBD5E1" stroke="{SLATE_600}" stroke-width="1.6"/>
  <!-- Carbon impurity grain inside Fe -->
  <rect x="248" y="258" width="44" height="22" rx="3" fill="{SLATE_900}"/>
  <text x="270" y="273" text-anchor="middle" font-size="10.5" font-weight="800" fill="#FFFFFF">C (+)</text>
  <text x="128" y="280" text-anchor="middle" font-size="11.5" font-weight="800" fill="{NAVY}">Sắt Fe — Anode (−)</text>

  <!-- Electron flow inside metal from Fe to C -->
  {arrow(188, 276, 244, 276, ROSE, "arr-rose", 2.2)}
  <text x="216" y="290" text-anchor="middle" font-size="9.5" font-weight="800" fill="{ROSE}">2e⁻ →</text>

  <!-- Dissolution at Anode & O2 reduction at Cathode -->
  {arrow(128, 258, 128, 232, ROSE, "arr-rose", 2.0)}
  <text x="108" y="246" text-anchor="end" font-size="10" font-weight="800" fill="{ROSE}">Fe²⁺</text>
  <text x="294" y="244" font-size="9.5" font-weight="800" fill="{BLUE_DARK}">O₂ + 2H₂O + 4e</text>
  <text x="294" y="255" font-size="9.5" font-weight="800" fill="{BLUE_DARK}">→ 4OH⁻</text>

  <!-- Rust formation summary -->
  <rect x="34" y="300" width="352" height="38" rx="6" fill="#FFFBEB" stroke="#FDE68A" stroke-width="1.1"/>
  <text x="210" y="316" text-anchor="middle" font-size="10.5" font-weight="800" fill="{AMBER_DARK}">Fe bị ăn mòn mạnh tạo gỉ sắt nâu đỏ (Fe₂O₃·nH₂O)</text>
  <text x="210" y="331" text-anchor="middle" font-size="10" font-weight="700" fill="{SLATE_700}">3 ĐK: 2 điện cực khác bản chất · Tiếp xúc nhau · Cùng dd điện li</text>

  <!-- Bottom Right: Bảo vệ Cathode (Phương pháp điện hóa) -->
  <rect x="412" y="168" width="328" height="178" rx="10" fill="#FFFFFF" stroke="{EMERALD}" stroke-width="1.6"/>
  {pill(576, 188, "3. CHỐNG ĂN MÒN: BẢO VỆ CATHODE", 276, 22, "#ECFDF5", EMERALD_DARK, "#A7F3D0", 11.2)}

  <!-- Stylized Ship Hull (Steel Fe) in Seawater with sacrificial Zn block -->
  <rect x="426" y="236" width="300" height="58" rx="6" fill="url(#sol-blue)"/>
  <text x="676" y="286" text-anchor="middle" font-size="9.5" font-weight="700" fill="{BLUE_DARK}">Nước biển</text>
  <!-- Steel ship hull -->
  <path d="M 446 212 L 692 212 L 668 262 L 474 262 Z" fill="{SLATE_600}" stroke="{SLATE_900}" stroke-width="1.8"/>
  <text x="572" y="238" text-anchor="middle" font-size="12" font-weight="800" fill="#FFFFFF">Vỏ tàu thép (Fe) — Cathode (+)</text>
  <!-- Sacrificial Zn plate attached to bottom -->
  <rect x="524" y="262" width="96" height="22" rx="4" fill="{EMERALD}" stroke="#FFFFFF" stroke-width="1.6"/>
  <text x="572" y="277" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">Tấm Zn — Anode (−)</text>
  <!-- Electrons moving from Zn into Fe hull -->
  {arrow(512, 272, 512, 248, AMBER, "arr-amber", 2.2)}
  <text x="488" y="276" text-anchor="middle" font-size="10" font-weight="800" fill="#FFFFFF">e⁻ ↑</text>

  <!-- Explanation box -->
  <rect x="426" y="300" width="300" height="38" rx="6" fill="#ECFDF5" stroke="#A7F3D0" stroke-width="1.1"/>
  <text x="576" y="316" text-anchor="middle" font-size="10.5" font-weight="800" fill="{EMERALD_DARK}">Gắn KL mạnh hơn (Zn, Mg) làm Anode hy sinh</text>
  <text x="576" y="331" text-anchor="middle" font-size="10" font-weight="700" fill="{SLATE_700}">⇒ Zn bị ăn mòn thay, vỏ tàu Fe được bảo vệ nguyên vẹn!</text>
'''
    return wrap_svg(
        12,
        "DÃY ĐIỆN HÓA KIM LOẠI, ĂN MÒN ĐIỆN HÓA & BẢO VỆ CATHODE",
        body,
        "Trong ăn mòn điện hóa, kim loại có tính khử MẠNH HƠN luôn làm Anode (−) và bị oxi hóa (ăn mòn trước)",
    )


def diag_chem_12_ia_iia() -> str:
    """Quy luật nhóm IA (Li→Cs) & IIA (Be→Ba), quy trình Solvay & sơ đồ làm mềm Nước cứng."""
    body = f'''
  <!-- Top Left: Quy luật nhóm IA & IIA -->
  <rect x="20" y="52" width="354" height="148" rx="10" fill="#FFFFFF" stroke="{BLUE}" stroke-width="1.5"/>
  {pill(197, 71, "1. QUY LUẬT NHÓM IA (KIỀM) & IIA (KIỀM THỔ)", 324, 22, "#EFF6FF", BLUE_DARK, "#BFDBFE", 11.2)}

  <!-- IA strip -->
  <rect x="32" y="90" width="330" height="46" rx="7" fill="#FFF1F2" stroke="#FECDD3" stroke-width="1.2"/>
  <text x="44" y="108" font-size="11.5" font-weight="800" fill="{ROSE_DARK}">Nhóm IA (ns¹):  Li → Na → K → Rb → Cs</text>
  <text x="44" y="126" font-size="10.5" font-weight="700" fill="{SLATE_700}">R ↑ · t°nc ↓ · Tính khử ↑ mạnh · Đều pứ mãnh liệt với H₂O</text>

  <!-- IIA strip -->
  <rect x="32" y="144" width="330" height="48" rx="7" fill="#ECFDF5" stroke="#A7F3D0" stroke-width="1.2"/>
  <text x="44" y="162" font-size="11.5" font-weight="800" fill="{EMERALD_DARK}">Nhóm IIA (ns²):  Be → Mg → Ca → Sr → Ba</text>
  <text x="44" y="180" font-size="10.5" font-weight="700" fill="{SLATE_700}">Tính khử ↑ · Độ tan M(OH)₂ ↑ · Độ tan MSO₄ ↓ (BaSO₄ ↓)</text>

  <!-- Top Right: Quy trình SOLVAY -->
  <rect x="386" y="52" width="354" height="148" rx="10" fill="#FFFFFF" stroke="{TEAL}" stroke-width="1.5"/>
  {pill(563, 71, "2. QUY TRÌNH SOLVAY (SẢN XUẤT Na₂CO₃)", 304, 22, "#F0FDFA", TEAL_DARK, "#99F6E4", 11.2)}

  <!-- Solvay Flow -->
  <rect x="398" y="92" width="114" height="46" rx="7" fill="#EFF6FF" stroke="{BLUE}" stroke-width="1.4"/>
  <text x="455" y="111" text-anchor="middle" font-size="11" font-weight="800" fill="{BLUE_DARK}">NaCl + H₂O</text>
  <text x="455" y="128" text-anchor="middle" font-size="10" font-weight="700" fill="{SLATE_700}">+ NH₃ + CO₂</text>

  {arrow(512, 115, 538, 115, TEAL, "arr-teal", 2.0)}

  <rect x="540" y="92" width="90" height="46" rx="7" fill="#FFFBEB" stroke="{AMBER}" stroke-width="1.5"/>
  <text x="585" y="111" text-anchor="middle" font-size="11.5" font-weight="800" fill="{AMBER_DARK}">NaHCO₃↓</text>
  <text x="585" y="128" text-anchor="middle" font-size="9.5" font-weight="700" fill="{SLATE_600}">(ít tan, lọc)</text>

  {arrow(630, 115, 654, 115, ROSE, "arr-rose", 2.0)}
  <text x="642" y="106" text-anchor="middle" font-size="9.5" font-weight="800" fill="{ROSE}">t°</text>

  <rect x="656" y="92" width="72" height="46" rx="7" fill="#ECFDF5" stroke="{EMERALD}" stroke-width="1.6"/>
  <text x="692" y="112" text-anchor="middle" font-size="11.5" font-weight="800" fill="{EMERALD_DARK}">Na₂CO₃</text>
  <text x="692" y="128" text-anchor="middle" font-size="9.5" font-weight="700" fill="{TEAL_DARK}">(Soda)</text>

  <!-- Recycling note -->
  <rect x="398" y="146" width="330" height="44" rx="7" fill="{SLATE_50}" stroke="{SLATE_200}" stroke-width="1.1"/>
  <text x="563" y="164" text-anchor="middle" font-size="10.5" font-weight="800" fill="{NAVY}">2NaHCO₃ —(t°)→ Na₂CO₃ + CO₂↑ + H₂O</text>
  <text x="563" y="180" text-anchor="middle" font-size="10" font-weight="700" fill="{TEAL_DARK}">Tái sử dụng tuần hoàn CO₂ &amp; NH₃ (từ NH₄Cl + Ca(OH)₂)</text>

  <!-- Bottom Full-Width Panel: Phân loại & Làm mềm Nước cứng -->
  <rect x="20" y="210" width="720" height="136" rx="10" fill="#FFFFFF" stroke="{INDIGO}" stroke-width="1.6"/>
  {pill(380, 229, "3. PHÂN LOẠI & NGUYÊN TẮC LÀM MỀM NƯỚC CỨNG (GIẢM NỒNG ĐỘ Ca²⁺, Mg²⁺)", 560, 22, "#EEF2FF", INDIGO, "#C7D2FE", 11.2)}

  <!-- Card A: Nước cứng tạm thời -->
  <rect x="32" y="248" width="224" height="88" rx="8" fill="#EFF6FF" stroke="{BLUE}" stroke-width="1.3"/>
  <text x="144" y="266" text-anchor="middle" font-size="11.5" font-weight="800" fill="{BLUE_DARK}">Nước cứng TẠM THỜI</text>
  <text x="144" y="283" text-anchor="middle" font-size="11" font-weight="800" fill="{NAVY}">Ca²⁺, Mg²⁺  +  HCO₃⁻</text>
  <text x="144" y="301" text-anchor="middle" font-size="10" font-weight="700" fill="{EMERALD_DARK}">✔ Đun sôi (tạo ↓ CaCO₃, MgCO₃)</text>
  <text x="144" y="317" text-anchor="middle" font-size="10" font-weight="700" fill="{SLATE_700}">✔ Dùng Ca(OH)₂ vừa đủ / NaOH</text>
  <text x="144" y="330" text-anchor="middle" font-size="9.5" font-weight="700" fill="{BLUE}">✔ Na₂CO₃, Na₃PO₄, trao đổi ion</text>

  <!-- Card B: Nước cứng vĩnh cửu -->
  <rect x="268" y="248" width="224" height="88" rx="8" fill="#FFF1F2" stroke="{ROSE}" stroke-width="1.3"/>
  <text x="380" y="266" text-anchor="middle" font-size="11.5" font-weight="800" fill="{ROSE_DARK}">Nước cứng VĨNH CỬU</text>
  <text x="380" y="283" text-anchor="middle" font-size="11" font-weight="800" fill="{NAVY}">Ca²⁺, Mg²⁺  +  Cl⁻, SO₄²⁻</text>
  <text x="380" y="301" text-anchor="middle" font-size="10" font-weight="800" fill="{ROSE}">✘ KHÔNG mềm được khi đun sôi</text>
  <text x="380" y="317" text-anchor="middle" font-size="10" font-weight="700" fill="{EMERALD_DARK}">✔ Dùng Na₂CO₃ hoặc Na₃PO₄</text>
  <text x="380" y="330" text-anchor="middle" font-size="9.5" font-weight="700" fill="{BLUE}">✔ Nhựa trao đổi ion (Zeolite)</text>

  <!-- Card C: Nước cứng toàn phần & Phương pháp chung -->
  <rect x="504" y="248" width="224" height="88" rx="8" fill="#ECFDF5" stroke="{EMERALD}" stroke-width="1.4"/>
  <text x="616" y="266" text-anchor="middle" font-size="11.5" font-weight="800" fill="{EMERALD_DARK}">Nước cứng TOÀN PHẦN</text>
  <text x="616" y="283" text-anchor="middle" font-size="10.5" font-weight="800" fill="{NAVY}">Gồm cả HCO₃⁻ và Cl⁻ / SO₄²⁻</text>
  <text x="616" y="301" text-anchor="middle" font-size="10.5" font-weight="800" fill="{INDIGO}">★ Làm mềm MỌI loại nước cứng:</text>
  <text x="616" y="318" text-anchor="middle" font-size="10.5" font-weight="800" fill="{EMERALD_DARK}">Na₂CO₃ · Na₃PO₄ · Trao đổi ion</text>
  <text x="616" y="331" text-anchor="middle" font-size="9.5" font-weight="600" fill="{SLATE_600}">(Tạo kết tủa hoặc giữ Ca²⁺, Mg²⁺)</text>
'''
    return wrap_svg(
        12,
        "KIM LOẠI NHÓM IA – IIA, QUY TRÌNH SOLVAY & LÀM MỀM NƯỚC CỨNG",
        body,
        "Ngọn lửa: Li⁺(đỏ tía) · Na⁺(vàng) · K⁺(tím) · Ca²⁺(đỏ cam) · Ba²⁺(lục vàng)  |  Đun sôi chỉ khử cứng tạm thời",
    )


def diag_chem_12_chuyen_tiep() -> str:
    """Cấu hình 3d kim loại chuyển tiếp (Cr, Fe, Cu), màu sắc ion & Hình học Phức chất (bát diện, tứ diện, vuông phẳng)."""
    # Ion color swatches
    ion_swatches = [
        ("Cu²⁺", "Xanh lam", "#3B82F6", "#FFFFFF"),
        ("Fe²⁺", "Lục nhạt", "#86EFAC", "#065F46"),
        ("Fe³⁺", "Vàng nâu", "#D97706", "#FFFFFF"),
        ("Cr³⁺", "Xanh lục", "#059669", "#FFFFFF"),
        ("CrO₄²⁻", "Vàng tươi", "#FACC15", "#713F12"),
        ("Cr₂O₇²⁻", "Da cam", "#EA580C", "#FFFFFF"),
        ("MnO₄⁻", "Tím đậm", "#7C3AED", "#FFFFFF"),
    ]
    sw_svg = []
    for i, (ion, cname, bg, fg) in enumerate(ion_swatches):
        row, col = divmod(i, 4)
        bx = 34 + col * 84
        by = 234 + row * 48
        w = 78 if i < 6 else 162
        sw_svg.append(
            f'<rect x="{bx}" y="{by}" width="{w}" height="40" rx="7" fill="{bg}" stroke="{SLATE_300}" stroke-width="1"/>'
            f'<text x="{bx + w / 2:.1f}" y="{by + 18}" text-anchor="middle" font-size="11" font-weight="800" fill="{fg}">{ion}</text>'
            f'<text x="{bx + w / 2:.1f}" y="{by + 33}" text-anchor="middle" font-size="9.5" font-weight="700" fill="{fg}">{cname}</text>'
        )

    # Complex Geometry 1: Octahedral (Bát diện) at (474, 152)
    ocx, ocy = 474.0, 152.0
    oct_ligs = [
        (ocx, ocy - 44),       # top
        (ocx, ocy + 44),       # bottom
        (ocx - 42, ocy + 14),  # front-left
        (ocx + 28, ocy + 18),  # front-right
        (ocx + 42, ocy - 14),  # back-right
        (ocx - 28, ocy - 18),  # back-left
    ]
    oct_plane = f"{ocx-42:.1f},{ocy+14:.1f} {ocx+28:.1f},{ocy+18:.1f} {ocx+42:.1f},{ocy-14:.1f} {ocx-28:.1f},{ocy-18:.1f}"
    oct_bonds = "".join(
        f'<line x1="{ocx:.1f}" y1="{ocy:.1f}" x2="{lx:.1f}" y2="{ly:.1f}" stroke="{BLUE}" stroke-width="2.2"/>'
        for lx, ly in oct_ligs
    )
    oct_balls = "".join(atom_ball(lx, ly, 8.5, TEAL, "L", "#FFFFFF", "#FFFFFF", 9) for lx, ly in oct_ligs)

    # Complex Geometry 2: Tetrahedral (Tứ diện) at (646, 152)
    tcx, tcy = 646.0, 156.0
    tet_ligs = [
        (tcx, tcy - 42),       # top
        (tcx - 38, tcy + 22),  # bottom-left
        (tcx + 38, tcy + 22),  # bottom-right
        (tcx + 16, tcy - 6),   # back
    ]
    tet_edges = (
        f'<polygon points="{tcx:.1f},{tcy-42:.1f} {tcx-38:.1f},{tcy+22:.1f} {tcx+38:.1f},{tcy+22:.1f}" '
        f'fill="#ECFDF5" fill-opacity="0.35" stroke="{SLATE_300}" stroke-width="1.2" stroke-dasharray="3 2"/>'
    )
    tet_bonds = "".join(
        f'<line x1="{tcx:.1f}" y1="{tcy:.1f}" x2="{lx:.1f}" y2="{ly:.1f}" stroke="{EMERALD}" stroke-width="2.2"/>'
        for lx, ly in tet_ligs
    )
    tet_balls = "".join(atom_ball(lx, ly, 8.5, AMBER, "L", "#FFFFFF", "#FFFFFF", 9) for lx, ly in tet_ligs)

    # Complex Geometry 3: Square Planar (Vuông phẳng) at (560, 286)
    scx, scy = 486.0, 286.0
    sq_ligs = [
        (scx - 36, scy - 16),
        (scx + 36, scy - 16),
        (scx + 36, scy + 16),
        (scx - 36, scy + 16),
    ]
    sq_poly = " ".join(f"{lx:.1f},{ly:.1f}" for lx, ly in sq_ligs)
    sq_bonds = "".join(
        f'<line x1="{scx:.1f}" y1="{scy:.1f}" x2="{lx:.1f}" y2="{ly:.1f}" stroke="{INDIGO}" stroke-width="2.2"/>'
        for lx, ly in sq_ligs
    )
    sq_balls = "".join(atom_ball(lx, ly, 8.5, VIOLET, "L", "#FFFFFF", "#FFFFFF", 9) for lx, ly in sq_ligs)

    body = f'''
  <!-- Left Panel: Cấu hình 3d & Màu sắc ion chuyển tiếp -->
  <rect x="20" y="52" width="356" height="294" rx="10" fill="#FFFFFF" stroke="{SLATE_200}" stroke-width="1.4"/>
  {pill(198, 72, "1. CẤU HÌNH 3d & MÀU SẮC ION CHUYỂN TIẾP", 322, 24, "#EFF6FF", BLUE_DARK, "#BFDBFE", 11.2)}

  <!-- 3d Configurations table -->
  <rect x="34" y="92" width="328" height="114" rx="8" fill="{SLATE_50}" stroke="{SLATE_200}" stroke-width="1.2"/>
  <text x="46" y="112" font-size="11.5" font-weight="800" fill="{EMERALD_DARK}">Cr (Z = 24):  [Ar] 3d⁵ 4s¹</text>
  <text x="218" y="112" font-size="10.5" font-weight="700" fill="{ROSE}">← bán bão hòa bền!</text>

  <text x="46" y="138" font-size="11.5" font-weight="800" fill="{BLUE_DARK}">Fe (Z = 26):  [Ar] 3d⁶ 4s²</text>
  <text x="218" y="138" font-size="10.5" font-weight="700" fill="{SLATE_700}">Fe²⁺(3d⁶) · Fe³⁺(3d⁵)</text>

  <text x="46" y="164" font-size="11.5" font-weight="800" fill="{AMBER_DARK}">Cu (Z = 29):  [Ar] 3d¹⁰ 4s¹</text>
  <text x="218" y="164" font-size="10.5" font-weight="700" fill="{ROSE}">← bão hòa bền!</text>

  <line x1="44" y1="178" x2="352" y2="178" stroke="{SLATE_200}" stroke-width="1"/>
  <text x="198" y="196" text-anchor="middle" font-size="10.5" font-weight="700" fill="{NAVY}">Đặc trưng: Nhiều số oxi hóa · Tạo phức màu · Xúc tác tốt</text>

  <text x="198" y="224" text-anchor="middle" font-size="11" font-weight="800" fill="{SLATE_700}">Màu sắc dung dịch một số ion / phức phổ biến:</text>
  {"".join(sw_svg)}

  <!-- Right Panel: Hình học Phức chất -->
  <rect x="388" y="52" width="352" height="294" rx="10" fill="#FFFFFF" stroke="{INDIGO}" stroke-width="1.5"/>
  {pill(564, 72, "2. HÌNH HỌC PHỨC CHẤT [M(L)ₙ]  (CHO – NHẬN)", 324, 24, "#EEF2FF", INDIGO, "#C7D2FE", 11.2)}

  <!-- Octahedral card -->
  <rect x="400" y="92" width="156" height="142" rx="8" fill="#F8FAFC" stroke="#BFDBFE" stroke-width="1.2"/>
  <text x="478" y="108" text-anchor="middle" font-size="11" font-weight="800" fill="{BLUE_DARK}">BÁT DIỆN (phối trí 6)</text>
  <polygon points="{oct_plane}" fill="#DBEAFE" fill-opacity="0.45" stroke="{BLUE}" stroke-width="1.2" stroke-dasharray="3 2"/>
  {oct_bonds}{oct_balls}{atom_ball(ocx, ocy, 12, BLUE, "M", "#FFFFFF", "#FFFFFF", 11)}
  <text x="478" y="214" text-anchor="middle" font-size="10" font-weight="800" fill="{NAVY}">[Cu(H₂O)₆]²⁺ · [Fe(H₂O)₆]³⁺</text>
  <text x="478" y="228" text-anchor="middle" font-size="9.5" font-weight="700" fill="{BLUE}">(6 phối tử cho cặp e)</text>

  <!-- Tetrahedral card -->
  <rect x="568" y="92" width="160" height="142" rx="8" fill="#F8FAFC" stroke="#A7F3D0" stroke-width="1.2"/>
  <text x="648" y="108" text-anchor="middle" font-size="11" font-weight="800" fill="{EMERALD_DARK}">TỨ DIỆN (phối trí 4)</text>
  {tet_edges}{tet_bonds}{tet_balls}{atom_ball(tcx, tcy, 12, EMERALD, "M", "#FFFFFF", "#FFFFFF", 11)}
  <text x="648" y="214" text-anchor="middle" font-size="10" font-weight="800" fill="{NAVY}">[Zn(OH)₄]²⁻ · [CoCl₄]²⁻</text>
  <text x="648" y="228" text-anchor="middle" font-size="9.5" font-weight="700" fill="{EMERALD_DARK}">(góc liên kết 109,5°)</text>

  <!-- Square Planar card -->
  <rect x="400" y="242" width="328" height="94" rx="8" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1.3"/>
  <polygon points="{sq_poly}" fill="#EDE9FE" fill-opacity="0.6" stroke="{VIOLET}" stroke-width="1.2" stroke-dasharray="3 2"/>
  {sq_bonds}{sq_balls}{atom_ball(scx, scy, 11.5, INDIGO, "M", "#FFFFFF", "#FFFFFF", 10.5)}
  <text x="634" y="264" text-anchor="middle" font-size="11.5" font-weight="800" fill="{VIOLET}">VUÔNG PHẲNG (phối trí 4)</text>
  <text x="634" y="284" text-anchor="middle" font-size="11" font-weight="800" fill="{NAVY}">[Pt(NH₃)₂Cl₂]  ·  [Ni(CN)₄]²⁻</text>
  <text x="634" y="302" text-anchor="middle" font-size="10" font-weight="700" fill="{SLATE_700}">cis-[Pt(NH₃)₂Cl₂] (Cisplatin: thuốc trị K)</text>
  <text x="634" y="320" text-anchor="middle" font-size="9.5" font-weight="800" fill="{INDIGO}">Liên kết M ← :L là liên kết cho – nhận</text>
'''
    return wrap_svg(
        12,
        "KIM LOẠI CHUYỂN TIẾP DÃY 1 (3d) & HÌNH HỌC PHỨC CHẤT",
        body,
        "Phức chất = Nguyên tử trung tâm M (AO trống) + Phối tử L (H₂O, NH₃, Cl⁻, OH⁻, CN⁻ cho cặp e tạo LK cho – nhận)",
    )


# =============================================================================
# REGISTRY & GENERATION / VALIDATION RUNNER
# =============================================================================

DIAGRAMS: Dict[str, Callable[[], str]] = {
    # Grade 10 (7)
    "chem-10-ctst-1": diag_chem_10_ctst_1,
    "chem-10-kntt-1": diag_chem_10_kntt_1,
    "chem-10-kntt-2": diag_chem_10_kntt_2,
    "chem-10-kntt-3": diag_chem_10_kntt_3,
    "chem-10-ctst-3": diag_chem_10_ctst_3,
    "chem-10-kntt-4": diag_chem_10_kntt_4,
    "chem-10-cd-4": diag_chem_10_cd_4,
    # Grade 11 (8)
    "chem-11-kntt-1": diag_chem_11_kntt_1,
    "chem-11-titration": diag_chem_11_titration,
    "chem-11-kntt-3": diag_chem_11_kntt_3,
    "chem-11-cd-2": diag_chem_11_cd_2,
    "chem-11-ctst-3": diag_chem_11_ctst_3,
    "chem-11-kntt-4": diag_chem_11_kntt_4,
    "chem-11-halogen-dx": diag_chem_11_halogen_dx,
    "chem-11-ctst-4": diag_chem_11_ctst_4,
    # Grade 12 (8)
    "chem-12-kntt-1": diag_chem_12_kntt_1,
    "chem-12-kntt-2": diag_chem_12_kntt_2,
    "chem-12-ctst-3": diag_chem_12_ctst_3,
    "chem-12-kntt-3": diag_chem_12_kntt_3,
    "chem-12-kntt-4": diag_chem_12_kntt_4,
    "chem-12-cd-4": diag_chem_12_cd_4,
    "chem-12-ia-iia": diag_chem_12_ia_iia,
    "chem-12-chuyen-tiep": diag_chem_12_chuyen_tiep,
}


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    errors: List[str] = []
    sizes: List[Tuple[str, int]] = []

    for lesson_id, builder in DIAGRAMS.items():
        svg_text = builder()
        out_path = OUT_DIR / f"{lesson_id}.svg"
        out_path.write_text(svg_text, encoding="utf-8")
        size = out_path.stat().st_size
        sizes.append((lesson_id, size))

        if size <= 1500:
            errors.append(f"{lesson_id}.svg too small: {size} bytes")

        try:
            tree = ET.parse(out_path)
            root = tree.getroot()
            if not root.tag.endswith("svg"):
                errors.append(f"{lesson_id}.svg root tag is {root.tag}")
            if root.attrib.get("viewBox") != "0 0 760 400":
                errors.append(f"{lesson_id}.svg viewBox mismatch: {root.attrib.get('viewBox')}")
        except ET.ParseError as exc:
            errors.append(f"{lesson_id}.svg XML ParseError: {exc}")

    print(f"Generated {len(sizes)} Chemistry SVG diagrams in: {OUT_DIR}")
    for lesson_id, size in sizes:
        print(f"  OK  {lesson_id}.svg  ({size:,} bytes)")

    min_sz = min(s for _, s in sizes)
    max_sz = max(s for _, s in sizes)
    print(f"\nSummary: {len(sizes)}/23 files | min={min_sz:,} B | max={max_sz:,} B | errors={len(errors)}")
    if errors:
        for err in errors:
            print(f"  ERROR: {err}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
