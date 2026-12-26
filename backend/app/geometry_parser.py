import ast
import json
import logging
import math
import os
import re
import unicodedata
from typing import Dict, List, Literal, Optional, Tuple

import sympy as sp
from pydantic import BaseModel, Field

from .schemas import (
    GeometryEdgeOut,
    GeometryMetricOut,
    GeometryParseOut,
    GeometryRightAngleOut,
    GeometrySectionOut,
    GeometryVertexOut,
)

logger = logging.getLogger("sagedawn.geometry")

try:
    from google import genai
    from google.genai import types
except Exception:  # pragma: no cover
    genai = None
    types = None


# ---------------------------------------------------------------------------
# Structured Extraction Spec (Shared between Gemini Tier-1 and Regex Fallback)
# ---------------------------------------------------------------------------
class DerivedPointSpec(BaseModel):
    label: str
    kind: Literal["midpoint", "ratio", "centroid", "center"]
    refs: List[str]
    ratio: float = 0.5


class SectionPlaneSpec(BaseModel):
    label: str = "(P)"
    points: List[str] = Field(default_factory=list)
    parallel_to: List[str] = Field(default_factory=list)
    through_point: Optional[str] = None
    perp_to_edge: List[str] = Field(default_factory=list)


class TargetQuerySpec(BaseModel):
    kind: Literal["distance_point_plane", "distance_skew", "angle_line_plane", "volume", "section"]
    point: Optional[str] = None
    plane_points: List[str] = Field(default_factory=list)
    line1: List[str] = Field(default_factory=list)
    line2: List[str] = Field(default_factory=list)


class GeometryExtractionSpec(BaseModel):
    solid_kind: Literal["pyramid_quad", "pyramid_tri", "regular_tetrahedron", "prism_tri", "prism_quad", "cube"]
    solid_name: str
    base_shape: Literal["square", "rectangle", "rhombus", "right_trapezoid", "equilateral_triangle", "right_triangle", "isosceles_triangle"]
    base_vertices: List[str]
    top_vertices: List[str]
    right_angle_at: Optional[str] = None
    altitude_foot_type: Literal["vertex", "center", "midpoint_edge", "centroid", "prism_vertical"]
    altitude_foot_ref: List[str] = Field(default_factory=list)
    height_expr: str = "a*sqrt(2)"
    base_a_expr: str = "a"
    base_b_expr: str = "a"
    derived_points: List[DerivedPointSpec] = Field(default_factory=list)
    section_plane: Optional[SectionPlaneSpec] = None
    targets: List[TargetQuerySpec] = Field(default_factory=list)
    summary_notes: List[str] = Field(default_factory=list)


# ---------------------------------------------------------------------------
# Helpers for SymPy Expressions & Normalization
# ---------------------------------------------------------------------------
_A = sp.Symbol("a", positive=True)
_MAX_EXPR_LEN = 64
_MAX_AST_NODES = 40
_MAX_CONST_ABS = 1_000_000.0
_MAX_RESULT_ABS = 1e12
_MAX_POW_BASE_ABS = 1_000.0
_MAX_POW_EXP_ABS = 4.0
_MAX_POW_COUNT = 2
_MAX_SYM_OPS = 16
_FORBIDDEN_SYMPY_ATOMS = (sp.zoo, sp.oo, -sp.oo, sp.nan, sp.I)


def _strip_accents(text: str) -> str:
    nfkd = unicodedata.normalize("NFKD", text)
    return "".join(c for c in nfkd if not unicodedata.combining(c)).replace("đ", "d").replace("Đ", "D")


def _contains_pow(node: ast.AST) -> bool:
    return any(isinstance(sub, ast.BinOp) and isinstance(sub.op, ast.Pow) for sub in ast.walk(node))


def _assert_real_finite_bounded(expr: sp.Expr, *, max_abs: float = _MAX_RESULT_ABS) -> float:
    if expr.has(*_FORBIDDEN_SYMPY_ATOMS):
        raise ValueError("Biểu thức cho kết quả không hợp lệ (vô cực hoặc số phức)")
    sample_val = sp.N(expr.subs(_A, 1))
    if sample_val.has(*_FORBIDDEN_SYMPY_ATOMS):
        raise ValueError("Biểu thức cho kết quả không hợp lệ (vô cực hoặc số phức)")
    re_part, im_part = sample_val.as_real_imag()
    try:
        re_f = float(re_part)
        im_f = float(im_part)
    except (TypeError, ValueError) as exc:
        raise ValueError("Biểu thức không đánh giá được về số thực") from exc
    if not math.isfinite(re_f) or not math.isfinite(im_f) or abs(im_f) > 1e-12:
        raise ValueError("Biểu thức tạo kết quả phức hoặc không hữu hạn")
    if abs(re_f) > max_abs:
        raise ValueError("Giá trị biểu thức vượt quá giới hạn an toàn")
    return re_f


def _eval_ast_to_sympy(node: ast.AST) -> sp.Expr:
    if isinstance(node, ast.Expression):
        return _eval_ast_to_sympy(node.body)

    if isinstance(node, ast.Constant):
        val = node.value
        if isinstance(val, bool) or not isinstance(val, (int, float)):
            raise ValueError("Chỉ chấp nhận hằng số thực")
        fval = float(val)
        if not math.isfinite(fval) or abs(fval) > _MAX_CONST_ABS:
            raise ValueError("Giá trị số vượt quá giới hạn an toàn")
        if isinstance(val, int):
            return sp.Integer(val)
        return sp.Rational(str(val))

    if isinstance(node, ast.Name):
        if node.id == "a":
            return _A
        if node.id == "pi":
            return sp.pi
        raise ValueError(f"Biến không được phép: {node.id}")

    if isinstance(node, ast.UnaryOp):
        if isinstance(node.op, ast.UAdd):
            return _eval_ast_to_sympy(node.operand)
        if isinstance(node.op, ast.USub):
            return -_eval_ast_to_sympy(node.operand)
        raise ValueError("Toán tử một ngôi không được phép")

    if isinstance(node, ast.BinOp):
        if isinstance(node.op, ast.Pow):
            if _contains_pow(node.left) or _contains_pow(node.right):
                raise ValueError("Không cho phép lũy thừa lồng nhau")
            exp_expr = _eval_ast_to_sympy(node.right)
            if exp_expr.free_symbols:
                raise ValueError("Số mũ phải là hằng số")
            exp_num = _assert_real_finite_bounded(exp_expr, max_abs=_MAX_POW_EXP_ABS)
            base_expr = _eval_ast_to_sympy(node.left)
            base_num = _assert_real_finite_bounded(base_expr, max_abs=_MAX_POW_BASE_ABS)
            if base_num == 0.0 and exp_num < 0:
                raise ValueError("Không thể lũy thừa 0 với số mũ âm")
            if base_num < 0 and not float(exp_num).is_integer():
                raise ValueError("Không hỗ trợ lũy thừa số âm với số mũ không nguyên")
            if isinstance(node.left, ast.BinOp) and isinstance(node.left.op, (ast.Add, ast.Sub)) and abs(exp_num) > 2:
                raise ValueError("Lũy thừa tổng vượt quá bậc an toàn")
            result = base_expr ** exp_expr
            _assert_real_finite_bounded(result)
            return result

        left = _eval_ast_to_sympy(node.left)
        right = _eval_ast_to_sympy(node.right)
        if isinstance(node.op, ast.Add):
            return left + right
        if isinstance(node.op, ast.Sub):
            return left - right
        if isinstance(node.op, ast.Mult):
            result = left * right
            _assert_real_finite_bounded(result)
            return result
        if isinstance(node.op, ast.Div):
            if right == 0 or _assert_real_finite_bounded(right) == 0.0:
                raise ValueError("Không thể chia cho 0")
            result = left / right
            _assert_real_finite_bounded(result)
            return result
        raise ValueError("Toán tử không được phép")

    if isinstance(node, ast.Call):
        if not isinstance(node.func, ast.Name) or node.func.id != "sqrt":
            raise ValueError("Chỉ cho phép hàm sqrt")
        if node.keywords or len(node.args) != 1:
            raise ValueError("Hàm sqrt chỉ nhận đúng 1 đối số")
        inner = _eval_ast_to_sympy(node.args[0])
        inner_num = _assert_real_finite_bounded(inner)
        if inner_num < 0:
            raise ValueError("Không hỗ trợ căn bậc hai của số âm")
        result = sp.sqrt(inner)
        _assert_real_finite_bounded(result)
        return result

    raise ValueError("Cấu trúc biểu thức không được phép")


def _parse_math_expr(expr_str: str) -> sp.Expr:
    """Safely parse strings like 'a*sqrt(2)', '2a', 'a√3/2', '3' into a SymPy expression via strict AST allowlist."""
    if not expr_str or not expr_str.strip():
        return _A * sp.sqrt(2)
    raw = expr_str.strip()
    if len(raw) > _MAX_EXPR_LEN or "_" in raw:
        raise ValueError("Biểu thức toán học không hợp lệ")
    s = raw.replace("√", "sqrt")
    s = re.sub(r"sqrt\s*(\d+)", r"sqrt(\1)", s)
    s = re.sub(r"(\d)\s*([a-zA-Z(])", r"\1*\2", s)
    s = re.sub(r"([a-zA-Z])\s*(sqrt)", r"\1*\2", s)
    s = s.replace("^", "**")
    if len(s) > _MAX_EXPR_LEN * 2 or "_" in s:
        raise ValueError("Biểu thức toán học không hợp lệ")

    try:
        tree = ast.parse(s, mode="eval")
    except SyntaxError as exc:
        raise ValueError("Cú pháp biểu thức toán học không hợp lệ") from exc

    node_count = 0
    pow_count = 0
    for sub in ast.walk(tree):
        node_count += 1
        if isinstance(sub, ast.BinOp) and isinstance(sub.op, ast.Pow):
            pow_count += 1
    if node_count > _MAX_AST_NODES or pow_count > _MAX_POW_COUNT:
        raise ValueError("Biểu thức toán học quá phức tạp")

    parsed = _eval_ast_to_sympy(tree)
    _assert_real_finite_bounded(parsed)
    if sp.count_ops(parsed) > _MAX_SYM_OPS:
        raise ValueError("Biểu thức toán học quá phức tạp")
    if parsed.is_polynomial(_A) and sp.Poly(parsed, _A).degree() > 2:
        raise ValueError("Bậc đa thức vượt quá giới hạn an toàn")

    if parsed.free_symbols:
        simplified = sp.simplify(parsed)
    else:
        simplified = sp.simplify(parsed * _A) if parsed != 0 else sp.Integer(1) * _A
    _assert_real_finite_bounded(simplified)
    return simplified


def _to_numeric_coords(pt3: sp.Point3D, unit_scale: float = 3.2) -> List[float]:
    """Convert SymPy Point3D (expressed in unit `a`) into Three.js [x, y, z] where y is vertical height."""
    sx = float(sp.N(pt3.x.subs(_A, unit_scale)))
    sy = float(sp.N(pt3.z.subs(_A, unit_scale)))  # SymPy z -> Three.js y (up)
    sz = float(sp.N(pt3.y.subs(_A, unit_scale)))  # SymPy y -> Three.js z (depth)
    if not (math.isfinite(sx) and math.isfinite(sy) and math.isfinite(sz)):
        raise ValueError("Tọa độ 3D không hữu hạn")
    return [round(sx, 4), round(sy, 4), round(sz, 4)]


def _point_symbolic(pt3: sp.Point3D) -> List[str]:
    return [sp.latex(sp.simplify(pt3.x)), sp.latex(sp.simplify(pt3.y)), sp.latex(sp.simplify(pt3.z))]


def _extract_length_from_text(norm_text: str, symbol_names: List[str], default_expr: str) -> str:
    for sym in symbol_names:
        # e.g., sa = a*sqrt(2), sa = 2a, sa = a√3/2, sa = 3
        pattern = rf"\b{re.escape(sym.lower())}\s*=\s*([0-9a-zA-Z√\*\./\(\)\+\s]+?)(?=[,.;\n]|$|va\b|voi\b|biet\b)"
        m = re.search(pattern, norm_text)
        if m:
            raw = m.group(1).strip()
            raw = raw.replace(" ", "")
            if raw:
                return raw
    return default_expr


# ---------------------------------------------------------------------------
# Local Rule-Based + Regex Fallback Parser (Zero API Key Required)
# ---------------------------------------------------------------------------
def regex_extract_spec(problem_text: str) -> GeometryExtractionSpec:
    raw = problem_text.strip()
    norm = _strip_accents(raw.lower())
    norm_clean = raw.replace("√", "sqrt")
    norm_ascii = _strip_accents(norm_clean.lower())

    notes: List[str] = []

    # 1. Detect solid kind
    is_regular_tetra = "tu dien deu" in norm
    is_tetra = "tu dien" in norm or "chop tam giac" in norm
    is_prism = "lang tru" in norm
    is_cube = "lap phuong" in norm
    is_box = "hop chu nhat" in norm

    # Detect vertices like S.ABCD, S.ABC, ABC.A'B'C', ABCD.A'B'C'D'
    apex_label = "S"
    base_vertices = ["A", "B", "C", "D"]
    top_vertices: List[str] = ["S"]

    m_chop = re.search(r"\b([A-Z])\s*\.\s*([A-Z]{3,4})\b", raw)
    m_prism = re.search(r"\b([A-Z]{3,4})\s*\.\s*([A-Z]'[A-Z]'[A-Z]'(?:[A-Z]')?)\b", raw)

    if is_cube or is_box:
        solid_kind = "cube" if is_cube else "prism_quad"
        base_shape = "square" if is_cube else "rectangle"
        base_vertices = ["A", "B", "C", "D"]
        top_vertices = ["A'", "B'", "C'", "D'"]
        solid_name = f"Hình {'lập phương' if is_cube else 'hộp chữ nhật'} ABCD.A'B'C'D'"
        altitude_foot_type = "prism_vertical"
        height_expr = "a" if is_cube else _extract_length_from_text(norm_ascii, ["aa'", "cc'", "h"], "1.5a")
        base_a_expr = _extract_length_from_text(norm_ascii, ["ab", "canh"], "a")
        base_b_expr = base_a_expr if is_cube else _extract_length_from_text(norm_ascii, ["ad", "bc"], "1.4a")
    elif is_prism:
        if m_prism and len(m_prism.group(1)) == 4:
            solid_kind = "prism_quad"
            base_vertices = list(m_prism.group(1))
            top_vertices = [f"{v}'" for v in base_vertices]
            base_shape = "square" if "vuong" in norm else "rectangle"
        else:
            solid_kind = "prism_tri"
            base_vertices = list(m_prism.group(1)) if m_prism else ["A", "B", "C"]
            top_vertices = [f"{v}'" for v in base_vertices]
            if "vuong" in norm:
                base_shape = "right_triangle"
            elif "deu" in norm:
                base_shape = "equilateral_triangle"
            else:
                base_shape = "equilateral_triangle"
        solid_name = f"Lăng trụ đứng {''.join(base_vertices)}.{''.join(top_vertices)}"
        altitude_foot_type = "prism_vertical"
        base_a_expr = _extract_length_from_text(norm_ascii, ["ab", "canh day", "canh"], "a")
        base_b_expr = _extract_length_from_text(norm_ascii, ["ac", "ad"], "a")
        height_expr = _extract_length_from_text(norm_ascii, ["aa'", "bb'", "cc'", "chieu cao"], "1.3a")
    elif is_regular_tetra:
        solid_kind = "regular_tetrahedron"
        if m_chop and len(m_chop.group(2)) == 3:
            apex_label = m_chop.group(1)
            base_vertices = list(m_chop.group(2))
        else:
            apex_label = "A" if "abcd" in norm and "s." not in norm else "S"
            base_vertices = ["B", "C", "D"] if apex_label == "A" else ["A", "B", "C"]
        top_vertices = [apex_label]
        base_shape = "equilateral_triangle"
        altitude_foot_type = "centroid"
        base_a_expr = _extract_length_from_text(norm_ascii, ["canh", "ab", "bc"], "a")
        base_b_expr = base_a_expr
        height_expr = f"({base_a_expr})*sqrt(6)/3"
        solid_name = f"Tứ diện đều {apex_label}.{''.join(base_vertices)}"
    elif is_tetra or (m_chop and len(m_chop.group(2)) == 3):
        solid_kind = "pyramid_tri"
        if m_chop and len(m_chop.group(2)) == 3:
            apex_label = m_chop.group(1)
            base_vertices = list(m_chop.group(2))
        else:
            apex_label = "S"
            base_vertices = ["A", "B", "C"]
        top_vertices = [apex_label]
        if "deu" in norm and "chop" in norm:
            base_shape = "equilateral_triangle"
            altitude_foot_type = "centroid"
        elif "vuong" in norm:
            base_shape = "right_triangle"
            altitude_foot_type = "vertex"
        else:
            base_shape = "equilateral_triangle"
            altitude_foot_type = "vertex"
        base_a_expr = _extract_length_from_text(norm_ascii, ["ab", "canh day", "canh"], "a")
        base_b_expr = _extract_length_from_text(norm_ascii, ["ac", "bc"], base_a_expr)
        height_expr = _extract_length_from_text(norm_ascii, [f"{apex_label.lower()}{base_vertices[0].lower()}", "sh", "chieu cao"], "a*sqrt(2)")
        solid_name = f"Hình chóp {apex_label}.{''.join(base_vertices)}"
    else:
        solid_kind = "pyramid_quad"
        if m_chop and len(m_chop.group(2)) == 4:
            apex_label = m_chop.group(1)
            base_vertices = list(m_chop.group(2))
        else:
            apex_label = "S"
            base_vertices = ["A", "B", "C", "D"]
        top_vertices = [apex_label]

        if "hinh chu nhat" in norm:
            base_shape = "rectangle"
        elif "hinh thoi" in norm:
            base_shape = "rhombus"
        elif "hinh thang vuong" in norm:
            base_shape = "right_trapezoid"
        else:
            base_shape = "square"

        # Detect altitude foot
        if "chop deu" in norm or ("chop tu giac deu" in norm) or re.search(r"so\s*(vuong goc|_|perp)", norm):
            altitude_foot_type = "center"
            height_expr = _extract_length_from_text(norm_ascii, ["so", "chieu cao", "sa"], "a*sqrt(2)")
        elif re.search(r"sh\s*(vuong goc|perp)", norm) and "trung diem" in norm:
            altitude_foot_type = "midpoint_edge"
            height_expr = _extract_length_from_text(norm_ascii, ["sh", "sa"], "a*sqrt(3)/2")
        else:
            altitude_foot_type = "vertex"
            height_expr = _extract_length_from_text(norm_ascii, ["sa", "sb", "chieu cao"], "a*sqrt(2)")

        base_a_expr = _extract_length_from_text(norm_ascii, ["ab", "canh day", "canh"], "a")
        base_b_expr = _extract_length_from_text(norm_ascii, ["ad", "bc"], "1.4a" if base_shape == "rectangle" else base_a_expr)
        solid_name = f"Hình chóp {apex_label}.{''.join(base_vertices)}"

    ascii_raw = _strip_accents(raw)

    # Right angle at triangle vertex
    right_angle_at = None
    if base_shape == "right_triangle":
        m_ra = re.search(r"vuong\s+(?:can\s+)?tai\s+([A-Z])", ascii_raw)
        right_angle_at = m_ra.group(1) if m_ra else base_vertices[1]

    # Altitude foot reference
    altitude_foot_ref: List[str] = []
    if altitude_foot_type == "vertex":
        # Check which vertex has perpendicular edge e.g. SA vuông góc (ABCD), SB vuông góc
        m_perp = re.search(rf"{apex_label}([A-Z])\s*(?:vuong goc|⊥)", ascii_raw, re.IGNORECASE)
        if m_perp and m_perp.group(1).upper() in base_vertices:
            altitude_foot_ref = [m_perp.group(1).upper()]
        else:
            altitude_foot_ref = [base_vertices[0]]
    elif altitude_foot_type == "midpoint_edge":
        m_mid = re.search(r"trung diem\s+(?:canh\s+)?([A-Z]{2})", ascii_raw)
        if m_mid:
            altitude_foot_ref = list(m_mid.group(1))
        else:
            altitude_foot_ref = base_vertices[:2]

    # 2. Detect derived points (midpoints, ratios, centroids, centers)
    derived_points: List[DerivedPointSpec] = []
    seen_labels = set(base_vertices + top_vertices)

    # Pattern: "M là trung điểm của SC" or "M, N lần lượt là trung điểm của SC, SD"
    for m in re.finditer(r"([A-Z])\s+la\s+trung\s+diem\s+(?:cua\s+|canh\s+|doan\s+)?([A-Z]'?[A-Z]'?)", _strip_accents(raw)):
        lbl = m.group(1)
        seg = m.group(2)
        pts_pair = re.findall(r"[A-Z]'?", seg)
        if len(pts_pair) == 2 and lbl not in seen_labels:
            derived_points.append(DerivedPointSpec(label=lbl, kind="midpoint", refs=pts_pair, ratio=0.5))
            seen_labels.add(lbl)

    m_pair_mid = re.search(
        r"([A-Z])\s*,\s*([A-Z])\s+lan\s+luot\s+la\s+trung\s+diem\s+(?:cua\s+)?([A-Z]'?[A-Z]'?)\s*(?:va|,)\s*([A-Z]'?[A-Z]'?)",
        _strip_accents(raw),
    )
    if m_pair_mid:
        for lbl, seg in [(m_pair_mid.group(1), m_pair_mid.group(3)), (m_pair_mid.group(2), m_pair_mid.group(4))]:
            pts_pair = re.findall(r"[A-Z]'?", seg)
            if len(pts_pair) == 2 and lbl not in seen_labels:
                derived_points.append(DerivedPointSpec(label=lbl, kind="midpoint", refs=pts_pair, ratio=0.5))
                seen_labels.add(lbl)

    # Centroid: "G là trọng tâm tam giác ABC"
    for m in re.finditer(r"([A-Z])\s+la\s+trong\s+tam\s+(?:tam\s+giac\s+)?([A-Z]{3})", _strip_accents(raw)):
        lbl = m.group(1)
        tri = list(m.group(2))
        if lbl not in seen_labels:
            derived_points.append(DerivedPointSpec(label=lbl, kind="centroid", refs=tri))
            seen_labels.add(lbl)

    # Center O of base:
    if ("tam o" in norm or "o la tam" in norm or "giao diem o" in norm or altitude_foot_type == "center") and "O" not in seen_labels:
        derived_points.append(DerivedPointSpec(label="O", kind="center", refs=base_vertices))
        seen_labels.add("O")

    # 3. Detect section plane
    section_plane: Optional[SectionPlaneSpec] = None
    # Prefer the plane mentioned right after "cat boi" or "thiet dien", or any plane containing a derived point
    sec_matches = re.findall(r"(?:mat phang|mp)\s*\(([A-Z0-9']{3,5})\)", ascii_raw)
    if not sec_matches:
        sec_matches = re.findall(r"\(([A-Z0-9']{3,5})\)", ascii_raw)

    derived_labels = {d.label for d in derived_points}
    chosen_sec_raw: Optional[str] = None
    for cand_lbl in sec_matches:
        cand_pts = re.findall(r"[A-Z]'?", cand_lbl)
        if any(p in derived_labels for p in cand_pts):
            chosen_sec_raw = cand_lbl
            break
    if chosen_sec_raw is None and "thiet dien" in norm and sec_matches:
        chosen_sec_raw = sec_matches[-1]

    # Support "thiet dien qua A, B, C'" without parentheses
    if chosen_sec_raw is None and "thiet dien" in norm:
        m_qua_pts = re.search(
            r"qua\s+([A-Z]'?)\s*,\s*([A-Z]'?)\s*(?:,|va)\s*([A-Z]'?)",
            ascii_raw,
        )
        if m_qua_pts:
            chosen_sec_raw = f"{m_qua_pts.group(1)}{m_qua_pts.group(2)}{m_qua_pts.group(3)}"

    if "thiet dien" in norm or chosen_sec_raw is not None:
        if chosen_sec_raw is not None:
            pts_in_plane = re.findall(r"[A-Z]'?", chosen_sec_raw)
            section_plane = SectionPlaneSpec(label=f"({chosen_sec_raw})", points=pts_in_plane)

        if section_plane is None and "thiet dien" in norm:
            # Check parallel plane: "qua M và song song với (ABCD)"
            m_par = re.search(r"qua\s+([A-Z]'?)\s+va\s+song\s+song\s+(?:voi\s+)?\(([A-Z']{3,4})\)", ascii_raw)
            if m_par:
                section_plane = SectionPlaneSpec(
                    label="(P)",
                    through_point=m_par.group(1),
                    parallel_to=re.findall(r"[A-Z]'?", m_par.group(2)),
                )
            elif derived_points:
                # Default section using base points + derived points
                cand = base_vertices[:2] + [d.label for d in derived_points[:2]]
                cand = cand[:3]
                section_plane = SectionPlaneSpec(label=f"({''.join(cand)})", points=cand)

    # 4. Detect metric targets (distance, angle, volume)
    targets: List[TargetQuerySpec] = []
    m_dist = re.search(r"khoang\s+cach\s+tu\s+([A-Z]'?)\s+den\s+(?:mat\s+phang\s+|mp\s*)?\(([A-Z']{3,4})\)", _strip_accents(raw))
    if m_dist:
        targets.append(
            TargetQuerySpec(
                kind="distance_point_plane",
                point=m_dist.group(1),
                plane_points=re.findall(r"[A-Z]'?", m_dist.group(2)),
            )
        )
    elif solid_kind in ("pyramid_quad", "pyramid_tri", "regular_tetrahedron"):
        # Provide helpful default metric: height / volume / distance from foot to opposite lateral face
        if len(base_vertices) >= 3:
            targets.append(
                TargetQuerySpec(
                    kind="distance_point_plane",
                    point=altitude_foot_ref[0] if altitude_foot_ref else base_vertices[0],
                    plane_points=[top_vertices[0], base_vertices[1], base_vertices[2]],
                )
            )
        targets.append(TargetQuerySpec(kind="volume"))

    notes.append(f"Khối: {solid_name} (đáy {base_shape})")
    notes.append(f"Chiều cao: {height_expr}, cạnh đáy: {base_a_expr}")
    if derived_points:
        notes.append("Điểm dựng: " + ", ".join(f"{d.label} ({d.kind} {''.join(d.refs)})" for d in derived_points))
    if section_plane:
        notes.append(f"Mặt phẳng thiết diện: {section_plane.label}")

    return GeometryExtractionSpec(
        solid_kind=solid_kind,
        solid_name=solid_name,
        base_shape=base_shape,
        base_vertices=base_vertices,
        top_vertices=top_vertices,
        right_angle_at=right_angle_at,
        altitude_foot_type=altitude_foot_type,
        altitude_foot_ref=altitude_foot_ref,
        height_expr=height_expr,
        base_a_expr=base_a_expr,
        base_b_expr=base_b_expr,
        derived_points=derived_points,
        section_plane=section_plane,
        targets=targets,
        summary_notes=notes,
    )


# ---------------------------------------------------------------------------
# Gemini API Extractor (Tier-1 Optional when GEMINI_API_KEY is present)
# ---------------------------------------------------------------------------
def gemini_extract_spec(problem_text: str) -> Optional[GeometryExtractionSpec]:
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    if not api_key or genai is None or types is None:
        return None
    model_name = os.getenv("GEMINI_MODEL", "gemini-2.5-flash").strip() or "gemini-2.5-flash"
    try:
        http_options = types.HttpOptions(timeout=15000) if hasattr(types, "HttpOptions") else None
        client = genai.Client(api_key=api_key, http_options=http_options) if http_options is not None else genai.Client(api_key=api_key)
        prompt = (
            "Phân tích đề bài hình học không gian THPT Việt Nam sau thành JSON đúng schema.\n"
            "Quy ước: giữ biểu thức tham số theo biến `a` (ví dụ `a*sqrt(2)`, `a/2`).\n"
            f"Đề bài: {problem_text}"
        )
        response = client.models.generate_content(
            model=model_name,
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_json_schema=GeometryExtractionSpec.model_json_schema(),
                temperature=0.1,
            ),
        )
        data = json.loads(response.text)
        return GeometryExtractionSpec.model_validate(data)
    except Exception:
        logger.warning("Gemini geometry extraction failed; falling back to regex parser", exc_info=True)
        return None


# ---------------------------------------------------------------------------
# SymPy Deterministic 3D Solver & Section Builder (Tier-2)
# ---------------------------------------------------------------------------
def _build_base_points(spec: GeometryExtractionSpec) -> Dict[str, sp.Point3D]:
    a_val = _parse_math_expr(spec.base_a_expr)
    b_val = _parse_math_expr(spec.base_b_expr)
    bv = spec.base_vertices
    pts: Dict[str, sp.Point3D] = {}

    if len(bv) == 4:
        if spec.base_shape == "square":
            pts[bv[0]] = sp.Point3D(0, 0, 0)
            pts[bv[1]] = sp.Point3D(a_val, 0, 0)
            pts[bv[2]] = sp.Point3D(a_val, a_val, 0)
            pts[bv[3]] = sp.Point3D(0, a_val, 0)
        elif spec.base_shape == "rectangle":
            pts[bv[0]] = sp.Point3D(0, 0, 0)
            pts[bv[1]] = sp.Point3D(a_val, 0, 0)
            pts[bv[2]] = sp.Point3D(a_val, b_val, 0)
            pts[bv[3]] = sp.Point3D(0, b_val, 0)
        elif spec.base_shape == "rhombus":
            # Angle BAD = 60 degrees
            pts[bv[0]] = sp.Point3D(0, 0, 0)
            pts[bv[1]] = sp.Point3D(a_val, 0, 0)
            pts[bv[3]] = sp.Point3D(a_val / 2, a_val * sp.sqrt(3) / 2, 0)
            pts[bv[2]] = pts[bv[1]] + (pts[bv[3]] - pts[bv[0]])
        else:  # right_trapezoid at A, D: AB = 2a, AD = a, CD = a
            pts[bv[0]] = sp.Point3D(0, 0, 0)
            pts[bv[1]] = sp.Point3D(2 * a_val, 0, 0)
            pts[bv[3]] = sp.Point3D(0, a_val, 0)
            pts[bv[2]] = sp.Point3D(a_val, a_val, 0)
    else:
        # Triangle base (3 vertices)
        if spec.base_shape == "right_triangle":
            ra = spec.right_angle_at or bv[1]
            if ra == bv[0]:
                pts[bv[0]] = sp.Point3D(0, 0, 0)
                pts[bv[1]] = sp.Point3D(a_val, 0, 0)
                pts[bv[2]] = sp.Point3D(0, b_val, 0)
            elif ra == bv[1]:
                pts[bv[1]] = sp.Point3D(0, 0, 0)
                pts[bv[0]] = sp.Point3D(a_val, 0, 0)
                pts[bv[2]] = sp.Point3D(0, b_val, 0)
            else:
                pts[bv[2]] = sp.Point3D(0, 0, 0)
                pts[bv[0]] = sp.Point3D(a_val, 0, 0)
                pts[bv[1]] = sp.Point3D(0, b_val, 0)
        else:
            # Equilateral or isosceles triangle
            pts[bv[0]] = sp.Point3D(0, 0, 0)
            pts[bv[1]] = sp.Point3D(a_val, 0, 0)
            pts[bv[2]] = sp.Point3D(a_val / 2, a_val * sp.sqrt(3) / 2, 0)

    return pts


def _order_section_polygon(intersections: List[Tuple[str, sp.Point3D]], plane_normal: sp.Matrix) -> List[Tuple[str, sp.Point3D]]:
    if len(intersections) < 3:
        return intersections
    n_vec = plane_normal / plane_normal.norm()
    center = sp.Point3D(
        sum(p.x for _, p in intersections) / len(intersections),
        sum(p.y for _, p in intersections) / len(intersections),
        sum(p.z for _, p in intersections) / len(intersections),
    )
    p0_vec = sp.Matrix([
        float(sp.N((intersections[0][1].x - center.x).subs(_A, 1))),
        float(sp.N((intersections[0][1].y - center.y).subs(_A, 1))),
        float(sp.N((intersections[0][1].z - center.z).subs(_A, 1))),
    ])
    u = p0_vec / p0_vec.norm()
    n_num = sp.Matrix([float(sp.N(c.subs(_A, 1))) for c in n_vec])
    v = n_num.cross(u)

    def angle_key(item: Tuple[str, sp.Point3D]) -> float:
        pt = item[1]
        vec = sp.Matrix([
            float(sp.N((pt.x - center.x).subs(_A, 1))),
            float(sp.N((pt.y - center.y).subs(_A, 1))),
            float(sp.N((pt.z - center.z).subs(_A, 1))),
        ])
        return math.atan2(float(vec.dot(v)), float(vec.dot(u)))

    return sorted(intersections, key=angle_key)


def solve_geometry_problem(problem_text: str) -> GeometryParseOut:
    gemini_spec = gemini_extract_spec(problem_text)
    if gemini_spec is not None:
        spec = gemini_spec
        parser_source: Literal["gemini", "regex_sympy"] = "gemini"
    else:
        spec = regex_extract_spec(problem_text)
        parser_source = "regex_sympy"

    pts = _build_base_points(spec)
    bv = spec.base_vertices
    h_val = _parse_math_expr(spec.height_expr)

    # Center coordinates for centering the model in Three.js around origin
    base_cx = sum(pts[v].x for v in bv) / len(bv)
    base_cy = sum(pts[v].y for v in bv) / len(bv)

    # Place apex / top vertices
    edges: List[Tuple[str, str, str]] = []  # (u, v, style_hint)
    faces: List[List[str]] = [bv[:]]
    right_angles: List[GeometryRightAngleOut] = []
    vertex_kinds: Dict[str, str] = {v: "base" for v in bv}

    # Base edges
    for i in range(len(bv)):
        edges.append((bv[i], bv[(i + 1) % len(bv)], "solid"))

    if spec.solid_kind in ("prism_tri", "prism_quad", "cube"):
        for idx, b_lbl in enumerate(bv):
            t_lbl = spec.top_vertices[idx]
            pts[t_lbl] = sp.Point3D(pts[b_lbl].x, pts[b_lbl].y, h_val)
            vertex_kinds[t_lbl] = "top"
            edges.append((b_lbl, t_lbl, "solid"))
        for i in range(len(spec.top_vertices)):
            edges.append((spec.top_vertices[i], spec.top_vertices[(i + 1) % len(spec.top_vertices)], "solid"))
        faces.append(spec.top_vertices[:])
        for i in range(len(bv)):
            nxt = (i + 1) % len(bv)
            faces.append([bv[i], bv[nxt], spec.top_vertices[nxt], spec.top_vertices[i]])
        right_angles.append(GeometryRightAngleOut(vertex=bv[0], leg1=spec.top_vertices[0], leg2=bv[1]))
    else:
        # Pyramid / Tetrahedron
        apex = spec.top_vertices[0]
        if spec.altitude_foot_type == "center":
            foot_pt = sp.Point3D(base_cx, base_cy, 0)
            foot_lbl = "O"
            if foot_lbl not in pts:
                pts[foot_lbl] = foot_pt
                vertex_kinds[foot_lbl] = "derived"
            edges.append((bv[0], bv[2], "aux"))
            edges.append((bv[1], bv[3], "aux"))
            edges.append((apex, foot_lbl, "altitude"))
            right_angles.append(GeometryRightAngleOut(vertex=foot_lbl, leg1=apex, leg2=bv[0]))
        elif spec.altitude_foot_type == "centroid":
            foot_pt = sp.Point3D(base_cx, base_cy, 0)
            foot_lbl = "G"
            pts[foot_lbl] = foot_pt
            vertex_kinds[foot_lbl] = "derived"
            edges.append((apex, foot_lbl, "altitude"))
            right_angles.append(GeometryRightAngleOut(vertex=foot_lbl, leg1=apex, leg2=bv[0]))
        elif spec.altitude_foot_type == "midpoint_edge" and len(spec.altitude_foot_ref) == 2:
            p1, p2 = spec.altitude_foot_ref
            foot_pt = (pts[p1] + pts[p2]) / 2
            foot_lbl = "H"
            pts[foot_lbl] = foot_pt
            vertex_kinds[foot_lbl] = "derived"
            edges.append((apex, foot_lbl, "altitude"))
            right_angles.append(GeometryRightAngleOut(vertex=foot_lbl, leg1=apex, leg2=p1))
        else:
            foot_lbl = spec.altitude_foot_ref[0] if spec.altitude_foot_ref and spec.altitude_foot_ref[0] in pts else bv[0]
            foot_pt = pts[foot_lbl]
            # Add perpendicular right angles at foot_lbl
            idx_f = bv.index(foot_lbl)
            right_angles.append(GeometryRightAngleOut(vertex=foot_lbl, leg1=apex, leg2=bv[(idx_f + 1) % len(bv)]))
            right_angles.append(GeometryRightAngleOut(vertex=foot_lbl, leg1=apex, leg2=bv[(idx_f - 1) % len(bv)]))

        pts[apex] = sp.Point3D(foot_pt.x, foot_pt.y, h_val)
        vertex_kinds[apex] = "apex"

        for i in range(len(bv)):
            edges.append((apex, bv[i], "solid"))
            faces.append([apex, bv[i], bv[(i + 1) % len(bv)]])

    if spec.base_shape in ("square", "rectangle"):
        right_angles.append(GeometryRightAngleOut(vertex=bv[0], leg1=bv[1], leg2=bv[3]))
    elif spec.base_shape == "right_triangle" and spec.right_angle_at in bv:
        others = [v for v in bv if v != spec.right_angle_at]
        right_angles.append(GeometryRightAngleOut(vertex=spec.right_angle_at, leg1=others[0], leg2=others[1]))

    # Resolve derived points
    for dp in spec.derived_points:
        if dp.label in pts:
            continue
        if dp.kind == "midpoint" and len(dp.refs) == 2 and all(r in pts for r in dp.refs):
            pts[dp.label] = (pts[dp.refs[0]] + pts[dp.refs[1]]) / 2
            vertex_kinds[dp.label] = "derived"
        elif dp.kind == "ratio" and len(dp.refs) == 2 and all(r in pts for r in dp.refs):
            p1, p2 = pts[dp.refs[0]], pts[dp.refs[1]]
            pts[dp.label] = p1 + sp.Rational(dp.ratio).limit_denominator(20) * (p2 - p1)
            vertex_kinds[dp.label] = "derived"
        elif dp.kind == "centroid" and len(dp.refs) >= 3 and all(r in pts for r in dp.refs):
            cx = sum(pts[r].x for r in dp.refs) / len(dp.refs)
            cy = sum(pts[r].y for r in dp.refs) / len(dp.refs)
            cz = sum(pts[r].z for r in dp.refs) / len(dp.refs)
            pts[dp.label] = sp.Point3D(cx, cy, cz)
            vertex_kinds[dp.label] = "derived"
        elif dp.kind == "center":
            cx = sum(pts[v].x for v in bv) / len(bv)
            cy = sum(pts[v].y for v in bv) / len(bv)
            pts[dp.label] = sp.Point3D(cx, cy, 0)
            vertex_kinds[dp.label] = "derived"

    # Center the solid horizontally in Three.js while keeping base on y=0
    shift_x = base_cx
    shift_y = base_cy

    def centered(pt: sp.Point3D) -> sp.Point3D:
        return sp.Point3D(pt.x - shift_x, pt.y - shift_y, pt.z)

    # Section Computation via SymPy Plane
    section_out: Optional[GeometrySectionOut] = None
    steps_latex: List[str] = [
        f"Đặt hệ trục tọa độ $Oxyz$ với mặt đáy nằm trên mặt phẳng $z = 0$ ({spec.solid_name})."
    ]

    solid_edges = [(u, v) for (u, v, hint) in edges if hint == "solid"]

    if spec.section_plane is not None:
        sp_plane: Optional[sp.Plane] = None
        if len(spec.section_plane.points) >= 3 and all(p in pts for p in spec.section_plane.points[:3]):
            p1, p2, p3 = [pts[p] for p in spec.section_plane.points[:3]]
            if not sp.Point3D.are_collinear(p1, p2, p3):
                sp_plane = sp.Plane(p1, p2, p3)
        elif spec.section_plane.through_point in pts and len(spec.section_plane.parallel_to) >= 3:
            if all(p in pts for p in spec.section_plane.parallel_to[:3]):
                ref_plane = sp.Plane(*(pts[p] for p in spec.section_plane.parallel_to[:3]))
                sp_plane = sp.Plane(pts[spec.section_plane.through_point], normal_vector=ref_plane.normal_vector)

        if sp_plane is not None:
            intersections: List[Tuple[str, sp.Point3D]] = []
            next_labels = [c for c in ["I", "J", "K", "E", "F", "P", "Q", "R"] if c not in pts]

            def add_unique_point(pt_cand: sp.Point3D, prefer_existing: bool = True) -> None:
                # Check against all existing points in `pts`
                for lbl, ex_pt in pts.items():
                    if float(sp.N(pt_cand.distance(ex_pt).subs(_A, 1))) < 1e-5:
                        if not any(l == lbl for l, _ in intersections):
                            intersections.append((lbl, ex_pt))
                        return
                for _lbl, ex_pt in intersections:
                    if float(sp.N(pt_cand.distance(ex_pt).subs(_A, 1))) < 1e-5:
                        return
                new_lbl = next_labels.pop(0) if next_labels else f"X{len(intersections)+1}"
                pts[new_lbl] = pt_cand
                vertex_kinds[new_lbl] = "section"
                intersections.append((new_lbl, pt_cand))

            p_ref = sp_plane.p1
            n_vec_plane = sp.Matrix(sp_plane.normal_vector)
            for u, v in solid_edges:
                pu, pv = pts[u], pts[v]
                du = float(sp.N(n_vec_plane.dot(sp.Matrix([pu.x - p_ref.x, pu.y - p_ref.y, pu.z - p_ref.z])).subs(_A, 1)))
                dv = float(sp.N(n_vec_plane.dot(sp.Matrix([pv.x - p_ref.x, pv.y - p_ref.y, pv.z - p_ref.z])).subs(_A, 1)))
                if abs(du) < 1e-6 and abs(dv) < 1e-6:
                    add_unique_point(pu)
                    add_unique_point(pv)
                elif abs(du) < 1e-6:
                    add_unique_point(pu)
                elif abs(dv) < 1e-6:
                    add_unique_point(pv)
                elif du * dv < 0:
                    t = sp.Rational(abs(du) / (abs(du) + abs(dv))).limit_denominator(1000)
                    # Exact symbolic parameter t from SymPy line-plane intersection
                    line_uv = sp.Line3D(pu, pv)
                    inter = sp_plane.intersection(line_uv)
                    if inter and isinstance(inter[0], sp.Point3D):
                        add_unique_point(inter[0])
                    else:
                        add_unique_point(pu + t * (pv - pu))

            if len(intersections) >= 3:
                ordered = _order_section_polygon(intersections, sp.Matrix(sp_plane.normal_vector))
                poly_labels = [lbl for lbl, _ in ordered]
                shape_names = {3: "Tam giác", 4: "Tứ giác", 5: "Ngũ giác", 6: "Lục giác"}
                shape_name = shape_names.get(len(poly_labels), f"Đa giác {len(poly_labels)} cạnh")
                section_out = GeometrySectionOut(
                    label=spec.section_plane.label,
                    vertices=poly_labels,
                    shape_name=shape_name,
                )
                for i in range(len(poly_labels)):
                    edges.append((poly_labels[i], poly_labels[(i + 1) % len(poly_labels)], "section"))
                steps_latex.append(
                    f"Mặt phẳng thiết diện ${spec.section_plane.label}$ cắt các cạnh của khối tạo thành **{shape_name}** ${''.join(poly_labels)}$."
                )

    # Metric calculations via SymPy
    metrics_out: List[GeometryMetricOut] = []
    for target in spec.targets:
        if target.kind == "distance_point_plane" and target.point in pts and len(target.plane_points) >= 3:
            if all(p in pts for p in target.plane_points[:3]):
                p0 = pts[target.point]
                pl_pts = [pts[p] for p in target.plane_points[:3]]
                if not sp.Point3D.are_collinear(*pl_pts):
                    plane = sp.Plane(*pl_pts)
                    dist_sym = sp.simplify(plane.distance(p0))
                    dist_num = _assert_real_finite_bounded(dist_sym)
                    pl_lbl = f"({''.join(target.plane_points)})"
                    metrics_out.append(
                        GeometryMetricOut(
                            label=f"d({target.point}, {pl_lbl})",
                            symbolic=sp.latex(dist_sym),
                            numeric=round(dist_num, 4),
                        )
                    )
                    steps_latex.append(
                        f"Khoảng cách từ ${target.point}$ đến ${pl_lbl}$: "
                        f"$d({target.point}, {pl_lbl}) = {sp.latex(dist_sym)}$ ($\\approx {dist_num:.3f}a$)."
                    )

    # Volume calculation for pyramids/prisms
    if spec.solid_kind in ("pyramid_quad", "pyramid_tri", "regular_tetrahedron"):
        area_sym = sp.Integer(0)
        if len(bv) == 3:
            area_sym = sp.Triangle(pts[bv[0]], pts[bv[1]], pts[bv[2]]).area
        elif len(bv) == 4:
            area_sym = sp.Triangle(pts[bv[0]], pts[bv[1]], pts[bv[2]]).area + sp.Triangle(pts[bv[0]], pts[bv[2]], pts[bv[3]]).area
        vol_sym = sp.simplify(sp.Rational(1, 3) * area_sym * h_val)
        vol_num = _assert_real_finite_bounded(vol_sym)
        metrics_out.append(GeometryMetricOut(label="Thể tích V", symbolic=sp.latex(vol_sym), numeric=round(vol_num, 4)))
        steps_latex.append(f"Thể tích khối chóp: $V = \\frac{{1}}{{3}} S_{{\\text{{đáy}}}} \\cdot h = {sp.latex(vol_sym)}$.")
    else:
        area_sym = (
            sp.Triangle(pts[bv[0]], pts[bv[1]], pts[bv[2]]).area
            if len(bv) == 3
            else sp.Triangle(pts[bv[0]], pts[bv[1]], pts[bv[2]]).area + sp.Triangle(pts[bv[0]], pts[bv[2]], pts[bv[3]]).area
        )
        vol_sym = sp.simplify(area_sym * h_val)
        vol_num = _assert_real_finite_bounded(vol_sym)
        metrics_out.append(GeometryMetricOut(label="Thể tích V", symbolic=sp.latex(vol_sym), numeric=round(vol_num, 4)))
        steps_latex.append(f"Thể tích khối lăng trụ: $V = S_{{\\text{{đáy}}}} \\cdot h = {sp.latex(vol_sym)}$.")

    # Assemble vertices & deduplicate edges
    vertices_out = [
        GeometryVertexOut(
            label=lbl,
            coords=_to_numeric_coords(centered(pt)),
            symbolic=_point_symbolic(pt),
            kind=vertex_kinds.get(lbl, "derived"),
        )
        for lbl, pt in pts.items()
    ]

    edge_map: Dict[Tuple[str, str], str] = {}
    priority = {"section": 3, "altitude": 2, "aux": 1, "solid": 0}
    for u, v, hint in edges:
        if u == v:
            continue
        key = tuple(sorted((u, v)))
        if key not in edge_map or priority.get(hint, 0) > priority.get(edge_map[key], 0):
            edge_map[key] = hint

    edges_out = [GeometryEdgeOut(from_label=u, to_label=v, style_hint=hint) for (u, v), hint in edge_map.items()]

    return GeometryParseOut(
        parser_source=parser_source,
        solid_title=spec.solid_name,
        analysis_summary=" • ".join(spec.summary_notes),
        vertices=vertices_out,
        edges=edges_out,
        faces=faces,
        section=section_out,
        right_angles=right_angles,
        metrics=metrics_out,
        steps_latex=steps_latex,
    )

