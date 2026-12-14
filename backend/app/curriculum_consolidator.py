"""
Consolidates all lessons across Toán – Lý – Hóa (Grades 10, 11, 12) into unified
GDPT 2018 chapters (1 chapter per knowledge domain per grade, 4–5 chapters/grade),
merging duplicate lessons from legacy book series while preserving all unique
exercises, quiz questions, resources, and interactive 2D/3D labs.
"""

from __future__ import annotations

import copy
import re
from typing import Any, Dict, List, Optional, Tuple

from .curriculum_quiz_gdpt2018 import GDPT2018_LESSON_QUIZZES

LessonSpec = Dict[str, Any]
BlueprintEntry = Tuple[str, List[str], str, Optional[str]]

# (primary_id, merge_ids, unified_chapter, clean_title_override_or_None)
CANONICAL_BLUEPRINT: List[BlueprintEntry] = [
    # =========================================================================
    # A. VẬT LÍ — LỚP 10 (4 chương, 8 bài từ 12 bài gốc)
    # =========================================================================
    (
        "phys-10-kntt-1",
        ["phys-10-ctst-1"],
        "Chương I: Động học",
        "Đồ thị chuyển động, Chuyển động thẳng biến đổi đều & Sự rơi tự do",
    ),
    (
        "phys-10-kntt-2",
        ["phys-10-cd-1", "phys-10-ctst-2"],
        "Chương I: Động học",
        "Tốc độ, Vận tốc & Chuyển động ném ngang – ném xiên (Lab 2D)",
    ),
    (
        "phys-10-kntt-3",
        [],
        "Chương II: Động lực học & Chuyển động tròn",
        "Ba định luật Newton & Các lực cơ học",
    ),
    (
        "phys-10-cd-2",
        [],
        "Chương II: Động lực học & Chuyển động tròn",
        "Tổng hợp, phân tích lực & Quy tắc Moment lực",
    ),
    (
        "phys-10-ctst-4",
        [],
        "Chương II: Động lực học & Chuyển động tròn",
        "Chuyển động tròn đều & Lực hướng tâm",
    ),
    (
        "phys-10-kntt-4",
        ["phys-10-cd-3"],
        "Chương III: Năng lượng, Công và Công suất",
        "Công, Công suất, Hiệu suất & Định luật bảo toàn Cơ năng",
    ),
    (
        "phys-10-cd-4",
        [],
        "Chương IV: Động lượng & Cơ học vật rắn – chất lỏng",
        "Động lượng & Định luật bảo toàn động lượng",
    ),
    (
        "phys-10-ctst-3",
        [],
        "Chương IV: Động lượng & Cơ học vật rắn – chất lỏng",
        "Định luật Hooke về biến dạng vật rắn & Áp suất chất lỏng",
    ),
    # =========================================================================
    # A. VẬT LÍ — LỚP 11 (4 chương, 23 bài từ 34 bài gốc)
    # =========================================================================
    ("phys-11-kntt-bai-01", [], "Chương I: Dao động", None),
    ("phys-11-kntt-bai-02", ["phys-11-cd-1"], "Chương I: Dao động", None),
    ("phys-11-kntt-bai-03", ["phys-11-kntt-bai-04"], "Chương I: Dao động", None),
    ("phys-11-kntt-bai-05", ["phys-11-kntt-bai-07"], "Chương I: Dao động", None),
    ("phys-11-kntt-bai-06", ["phys-11-ctst-1"], "Chương I: Dao động", None),
    ("phys-11-kntt-bai-08", [], "Chương II: Sóng", None),
    ("phys-11-kntt-bai-09", ["phys-11-cd-2"], "Chương II: Sóng", None),
    ("phys-11-kntt-bai-10", [], "Chương II: Sóng", None),
    ("phys-11-kntt-bai-11", [], "Chương II: Sóng", None),
    ("phys-11-kntt-bai-12", ["phys-11-ctst-2"], "Chương II: Sóng", None),
    ("phys-11-kntt-bai-13", ["phys-11-kntt-bai-14"], "Chương II: Sóng", None),
    ("phys-11-kntt-bai-15", [], "Chương II: Sóng", None),
    ("phys-11-kntt-bai-16", [], "Chương III: Điện trường", None),
    ("phys-11-kntt-bai-17", ["phys-11-cd-3"], "Chương III: Điện trường", None),
    ("phys-11-kntt-bai-18", [], "Chương III: Điện trường", None),
    ("phys-11-kntt-bai-19", [], "Chương III: Điện trường", None),
    ("phys-11-kntt-bai-20", [], "Chương III: Điện trường", None),
    ("phys-11-kntt-bai-21", ["phys-11-ctst-3"], "Chương III: Điện trường", None),
    ("phys-11-kntt-bai-22", [], "Chương IV: Dòng điện & Mạch điện", None),
    ("phys-11-kntt-bai-23", ["phys-11-cd-4"], "Chương IV: Dòng điện & Mạch điện", None),
    ("phys-11-kntt-bai-24", [], "Chương IV: Dòng điện & Mạch điện", None),
    ("phys-11-kntt-bai-25", ["phys-11-ctst-4"], "Chương IV: Dòng điện & Mạch điện", None),
    ("phys-11-kntt-bai-26", [], "Chương IV: Dòng điện & Mạch điện", None),
    # =========================================================================
    # A. VẬT LÍ — LỚP 12 (4 chương, 6 bài từ 12 bài gốc)
    # =========================================================================
    (
        "phys-12-kntt-1",
        ["phys-12-cd-1", "phys-12-ctst-1"],
        "Chương I: Vật lí nhiệt",
        "Mô hình động học phân tử, Nội năng & Định luật I Nhiệt động lực học",
    ),
    (
        "phys-12-kntt-2",
        ["phys-12-cd-2"],
        "Chương II: Khí lí tưởng",
        "Các định luật chất khí & Phương trình trạng thái khí lí tưởng",
    ),
    (
        "phys-12-ctst-2",
        [],
        "Chương II: Khí lí tưởng",
        "Áp suất chất khí theo mô hình động học phân tử",
    ),
    (
        "phys-12-kntt-3",
        ["phys-12-cd-3", "phys-12-ctst-3"],
        "Chương III: Từ trường & Cảm ứng điện từ",
        "Từ trường, Lực từ, Cảm ứng điện từ & Dòng điện xoay chiều",
    ),
    (
        "phys-12-kntt-4",
        ["phys-12-cd-4"],
        "Chương IV: Vật lí hạt nhân",
        "Năng lượng liên kết hạt nhân & Phản ứng hạt nhân",
    ),
    (
        "phys-12-ctst-4",
        [],
        "Chương IV: Vật lí hạt nhân",
        "Hiện tượng phóng xạ & An toàn bức xạ hạt nhân",
    ),
    # =========================================================================
    # B. TOÁN HỌC — LỚP 10 (5 chương, 8 bài từ 12 bài gốc)
    # =========================================================================
    (
        "math-10-kntt-1",
        ["math-10-ctst-1", "math-10-cd-1"],
        "Chương I: Mệnh đề và Tập hợp",
        "Mệnh đề toán học và Các phép toán trên tập hợp",
    ),
    (
        "math-10-kntt-2",
        [],
        "Chương II: Bất phương trình & Hàm số bậc hai",
        "Hệ bất phương trình bậc nhất hai ẩn & Bài toán tối ưu",
    ),
    (
        "math-10-kntt-4",
        ["math-10-ctst-2", "math-10-cd-2"],
        "Chương II: Bất phương trình & Hàm số bậc hai",
        "Hàm số bậc hai, Đồ thị & Tam thức – Bất phương trình bậc hai",
    ),
    (
        "math-10-kntt-3",
        [],
        "Chương III: Hệ thức lượng trong tam giác & Vectơ",
        "Định lí Côsin, Định lí Sin & Giải tam giác",
    ),
    (
        "math-10-ctst-3",
        [],
        "Chương III: Hệ thức lượng trong tam giác & Vectơ",
        "Vectơ, các phép toán vectơ & Tích vô hướng",
    ),
    (
        "math-10-ctst-4",
        [],
        "Chương IV: Phương pháp tọa độ trong mặt phẳng (Oxy)",
        "Phương trình đường thẳng và Đường tròn trong mặt phẳng Oxy",
    ),
    (
        "math-10-cd-4",
        [],
        "Chương IV: Phương pháp tọa độ trong mặt phẳng (Oxy)",
        "Ba đường Conic: Elip, Hypebol và Parabol",
    ),
    (
        "math-10-cd-3",
        [],
        "Chương V: Đại số tổ hợp",
        "Quy tắc đếm, Hoán vị, Chỉnh hợp, Tổ hợp & Nhị thức Newton",
    ),
    # =========================================================================
    # B. TOÁN HỌC — LỚP 11 (5 chương, 8 bài từ 13 bài gốc)
    # =========================================================================
    (
        "math-11-ctst-1",
        [],
        "Chương I: Hàm số lượng giác và Phương trình lượng giác",
        "Góc lượng giác & Đồ thị các hàm số lượng giác",
    ),
    (
        "math-11-kntt-1",
        ["math-11-cd-1"],
        "Chương I: Hàm số lượng giác và Phương trình lượng giác",
        "Công thức lượng giác & Phương trình lượng giác cơ bản",
    ),
    (
        "math-11-kntt-2",
        [],
        "Chương II: Dãy số, Cấp số cộng và Cấp số nhân",
        "Dãy số, Cấp số cộng và Cấp số nhân",
    ),
    (
        "math-11-ctst-2",
        [],
        "Chương III: Giới hạn, Hàm số liên tục & Đạo hàm",
        "Giới hạn dãy số, Giới hạn hàm số & Hàm số liên tục",
    ),
    (
        "math-11-cd-3",
        [],
        "Chương III: Giới hạn, Hàm số liên tục & Đạo hàm",
        "Đạo hàm, ý nghĩa hình học & Phương trình tiếp tuyến (Lab 2D)",
    ),
    (
        "math-11-cd-2",
        [],
        "Chương IV: Hàm số mũ và Hàm số lôgarit",
        "Lũy thừa, Lôgarit, Hàm số & Phương trình mũ – lôgarit",
    ),
    (
        "math-11-kntt-3",
        ["math-11-ctst-3"],
        "Chương V: Hình học không gian (Song song & Vuông góc)",
        "Đường thẳng, Mặt phẳng song song & Thiết diện trong không gian (Lab 3D)",
    ),
    (
        "math-11-geometry-3d",
        ["math-11-kntt-4", "math-11-ctst-4", "math-11-cd-4"],
        "Chương V: Hình học không gian (Song song & Vuông góc)",
        "Quan hệ vuông góc, Thiết diện, Góc & Khoảng cách hình chóp (Lab 3D)",
    ),
    # =========================================================================
    # B. TOÁN HỌC — LỚP 12 (4 chương, 7 bài từ 13 bài gốc)
    # =========================================================================
    (
        "math-12-cubic-function",
        ["math-12-kntt-1", "math-12-cd-1"],
        "Chương I: Ứng dụng đạo hàm để khảo sát và vẽ đồ thị hàm số",
        "Tính đơn điệu, Cực trị & Khảo sát hàm số bậc ba (Lab 2D)",
    ),
    (
        "math-12-ctst-1",
        [],
        "Chương I: Ứng dụng đạo hàm để khảo sát và vẽ đồ thị hàm số",
        "Đường tiệm cận & Khảo sát đồ thị hàm phân thức (Lab 2D)",
    ),
    (
        "math-12-kntt-3",
        ["math-12-cd-3", "math-12-ctst-3"],
        "Chương II: Nguyên hàm và Tích phân",
        "Nguyên hàm, Tích phân & Ứng dụng tính Diện tích – Thể tích",
    ),
    (
        "math-12-kntt-2",
        ["math-12-ctst-2"],
        "Chương III: Phương pháp tọa độ trong không gian (Oxyz)",
        "Vectơ và Hệ trục tọa độ trong không gian Oxyz",
    ),
    (
        "math-12-kntt-4",
        ["math-12-cd-4"],
        "Chương III: Phương pháp tọa độ trong không gian (Oxyz)",
        "Phương trình mặt phẳng, đường thẳng và mặt cầu trong Oxyz",
    ),
    (
        "math-12-cd-2",
        [],
        "Chương IV: Thống kê và Xác suất có điều kiện",
        "Các số đặc trưng đo mức độ phân tán của mẫu số liệu ghép nhóm",
    ),
    (
        "math-12-ctst-4",
        [],
        "Chương IV: Thống kê và Xác suất có điều kiện",
        "Xác suất có điều kiện, Công thức xác suất toàn phần & Bayes",
    ),
    # =========================================================================
    # C. HÓA HỌC — LỚP 10 (4 chương, 7 bài từ 12 bài gốc)
    # =========================================================================
    (
        "chem-10-ctst-1",
        [],
        "Chương I: Cấu tạo nguyên tử & Bảng tuần hoàn",
        "Thành phần nguyên tử, Nguyên tố hóa học & Đồng vị",
    ),
    (
        "chem-10-kntt-1",
        ["chem-10-cd-1"],
        "Chương I: Cấu tạo nguyên tử & Bảng tuần hoàn",
        "Cấu hình electron nguyên tử & Quy luật biến đổi tuần hoàn",
    ),
    (
        "chem-10-kntt-2",
        ["chem-10-ctst-2", "chem-10-cd-2"],
        "Chương II: Liên kết hóa học",
        "Quy tắc Octet, Liên kết ion, Cộng hóa trị & Liên kết Hydrogen – Van der Waals",
    ),
    (
        "chem-10-kntt-3",
        ["chem-10-cd-3"],
        "Chương III: Phản ứng oxi hóa – khử & Năng lượng hóa học",
        "Cân bằng phản ứng oxi hóa – khử & Biến thiên Enthalpy chuẩn",
    ),
    (
        "chem-10-ctst-3",
        [],
        "Chương III: Phản ứng oxi hóa – khử & Năng lượng hóa học",
        "Tính biến thiên Enthalpy phản ứng theo Nhiệt tạo thành & Năng lượng liên kết",
    ),
    (
        "chem-10-kntt-4",
        ["chem-10-ctst-4"],
        "Chương IV: Tốc độ phản ứng & Nhóm Halogen",
        "Tốc độ phản ứng hóa học & Các yếu tố ảnh hưởng",
    ),
    (
        "chem-10-cd-4",
        [],
        "Chương IV: Tốc độ phản ứng & Nhóm Halogen",
        "Đơn chất nhóm Halogen, Hydrogen Halide & Nhận biết ion Halide",
    ),
    # =========================================================================
    # C. HÓA HỌC — LỚP 11 (4 chương, 7 bài từ 13 bài gốc)
    # =========================================================================
    (
        "chem-11-kntt-1",
        [],
        "Chương I: Cân bằng hóa học & Chuẩn độ",
        "Khái niệm cân bằng hóa học, Hằng số KC & Nguyên lí Le Chatelier",
    ),
    (
        "chem-11-titration",
        ["chem-11-kntt-2", "chem-11-ctst-1", "chem-11-cd-1"],
        "Chương I: Cân bằng hóa học & Chuẩn độ",
        "Sự điện li, pH dung dịch & Thực hành Chuẩn độ Acid – Base (Lab 2D)",
    ),
    (
        "chem-11-kntt-3",
        ["chem-11-ctst-2"],
        "Chương II: Nitrogen và Sulfur",
        "Đơn chất Nitrogen, Ammonia, Muối Ammonium & Nitric Acid",
    ),
    (
        "chem-11-cd-2",
        [],
        "Chương II: Nitrogen và Sulfur",
        "Sulfur, Sulfur Dioxide, Sulfuric Acid & Muối Sulfate",
    ),
    (
        "chem-11-ctst-3",
        [],
        "Chương III: Đại cương Hóa hữu cơ & Hydrocarbon",
        "Đại cương Hóa hữu cơ, Phổ MS – IR & Công thức phân tử",
    ),
    (
        "chem-11-kntt-4",
        ["chem-11-cd-3"],
        "Chương III: Đại cương Hóa hữu cơ & Hydrocarbon",
        "Alkane, Alkene, Alkyne & Hydrocarbon thơm (Arene)",
    ),
    (
        "chem-11-ctst-4",
        ["chem-11-cd-4"],
        "Chương IV: Dẫn xuất chứa Oxygen",
        "Alcohol, Phenol, Hợp chất Carbonyl & Carboxylic Acid",
    ),
    # =========================================================================
    # C. HÓA HỌC — LỚP 12 (4 chương, 6 bài từ 12 bài gốc)
    # =========================================================================
    (
        "chem-12-kntt-1",
        ["chem-12-ctst-1", "chem-12-cd-1"],
        "Chương I: Ester – Lipid",
        "Ester, Lipid (Chất béo) & Xà phòng – Chất giặt rửa",
    ),
    (
        "chem-12-kntt-2",
        ["chem-12-ctst-2", "chem-12-cd-2"],
        "Chương II: Carbohydrate",
        "Glucose, Fructose, Saccharose, Maltose, Tinh bột & Cellulose",
    ),
    (
        "chem-12-ctst-3",
        [],
        "Chương III: Hợp chất chứa Nitrogen & Polymer",
        "Amine, Amino Acid, Peptide & Protein",
    ),
    (
        "chem-12-kntt-3",
        ["chem-12-cd-3"],
        "Chương III: Hợp chất chứa Nitrogen & Polymer",
        "Đại cương Polymer, Chất dẻo, Tơ & Cao su",
    ),
    (
        "chem-12-kntt-4",
        ["chem-12-ctst-4"],
        "Chương IV: Điện hóa học & Đại cương Kim loại",
        "Thế điện cực chuẩn, Pin điện hóa Galvani & Điện phân",
    ),
    (
        "chem-12-cd-4",
        [],
        "Chương IV: Điện hóa học & Đại cương Kim loại",
        "Đại cương Kim loại, Ăn mòn kim loại & Sơ lược Phức chất",
    ),
]

APPEND_THEORY_MAP: Dict[str, Tuple[str, str]] = {
    "phys-11-kntt-bai-03": (
        "phys-11-kntt-bai-04",
        "\n\n---\n\n### Tổng hợp phương pháp giải bài tập Dao động điều hoà\n\n",
    ),
    "phys-11-kntt-bai-05": (
        "phys-11-kntt-bai-07",
        "\n\n---\n\n### Tổng hợp phương pháp giải bài tập Năng lượng dao động\n\n",
    ),
    "phys-11-kntt-bai-13": (
        "phys-11-kntt-bai-14",
        "\n\n---\n\n### Tổng hợp phương pháp giải bài tập Sóng\n\n",
    ),
}

PREPEND_THEORY_MAP: Dict[str, str] = {
    "math-11-geometry-3d": "math-11-kntt-4",
    "math-12-cubic-function": "math-12-kntt-1",
    "chem-11-titration": "chem-11-kntt-2",
}


def _clean_source_label(label: str) -> str:
    cleaned = re.sub(
        r"\(chương trình\s+Chương trình GDPT 2018[^)]*\)",
        "(Cơ bản)",
        label,
        flags=re.IGNORECASE,
    )
    cleaned = re.sub(
        r"\(Chương trình GDPT 2018[^)]*\)",
        "(Cơ bản)",
        cleaned,
        flags=re.IGNORECASE,
    )
    cleaned = re.sub(
        r"chương trình\s+Chương trình GDPT 2018",
        "Cơ bản",
        cleaned,
        flags=re.IGNORECASE,
    )
    cleaned = re.sub(r"\s*-\s*Tập\s*[12]\b", "", cleaned, flags=re.IGNORECASE)
    return cleaned.strip()


def _norm_prompt(text: str) -> str:
    return re.sub(r"\s+", " ", (text or "").strip().lower())


def _strip_bai_prefix(title: str) -> str:
    return re.sub(r"^Bài\s+\d+\s*:\s*", "", title).strip()


def consolidate_all_lessons(
    core_lessons: List[LessonSpec],
    curriculum_lessons: List[LessonSpec],
) -> List[LessonSpec]:
    by_id: Dict[str, LessonSpec] = {}
    for item in list(core_lessons) + list(curriculum_lessons):
        lid = item["id"]
        by_id[lid] = copy.deepcopy(item)

    referenced_ids: set[str] = set()
    for primary_id, merge_ids, _chapter, _title in CANONICAL_BLUEPRINT:
        assert primary_id in by_id, f"Missing primary lesson id in source data: {primary_id}"
        assert primary_id not in referenced_ids, f"Duplicate primary lesson id in blueprint: {primary_id}"
        referenced_ids.add(primary_id)
        for mid in merge_ids:
            assert mid in by_id, f"Missing merged lesson id in source data: {mid}"
            assert mid not in referenced_ids, f"Duplicate merged lesson id in blueprint: {mid}"
            referenced_ids.add(mid)

    orphans = set(by_id.keys()) - referenced_ids
    assert not orphans, f"Unmapped lesson IDs not in CANONICAL_BLUEPRINT: {sorted(orphans)}"

    result: List[LessonSpec] = []
    sort_counters: Dict[Tuple[str, int], int] = {}

    for primary_id, merge_ids, unified_chapter, title_override in CANONICAL_BLUEPRINT:
        primary = copy.deepcopy(by_id[primary_id])
        merged_sources = [by_id[mid] for mid in merge_ids]

        # Unified metadata
        primary["book_series"] = "ALL"
        primary["chapter"] = unified_chapter
        primary["title"] = title_override if title_override is not None else _strip_bai_prefix(primary["title"])

        key = (primary["subject_id"], int(primary["grade"]))
        sort_counters[key] = sort_counters.get(key, 0) + 1
        primary["sort_order"] = sort_counters[key]

        # Inherit Lab if primary doesn't have one but a merged lesson does
        sim_type = primary.get("sim_type", "none")
        if sim_type == "none":
            for src in merged_sources:
                src_sim = src.get("sim_type", "none")
                if src_sim != "none":
                    primary["sim_type"] = src_sim
                    primary["sim_config"] = copy.deepcopy(src.get("sim_config", {}))
                    break
        primary["has_lab"] = primary.get("sim_type", "none") != "none"

        # Theory merging for special cases
        if primary_id in PREPEND_THEORY_MAP:
            rich_src = by_id[PREPEND_THEORY_MAP[primary_id]]
            primary["theory_markdown"] = (
                rich_src["theory_markdown"].rstrip()
                + "\n\n---\n\n"
                + primary["theory_markdown"].lstrip()
            )
        if primary_id in APPEND_THEORY_MAP:
            append_id, heading = APPEND_THEORY_MAP[primary_id]
            append_src = by_id[append_id]
            primary["theory_markdown"] = (
                primary["theory_markdown"].rstrip()
                + heading
                + append_src["theory_markdown"].lstrip()
            )

        # Merge exercises (deduplicated by normalized prompt_markdown)
        merged_exercises: List[Dict[str, Any]] = []
        seen_ex: set[str] = set()
        for src in [primary] + merged_sources:
            for ex in src.get("exercises", []):
                norm = _norm_prompt(ex.get("prompt_markdown", ""))
                if norm and norm not in seen_ex:
                    seen_ex.add(norm)
                    ex_copy = copy.deepcopy(ex)
                    ex_copy["source_label"] = _clean_source_label(ex_copy.get("source_label", "Cơ bản"))
                    merged_exercises.append(ex_copy)
        primary["exercises"] = merged_exercises

        # Merge quiz questions (deduplicated by normalized prompt_markdown)
        merged_quiz: List[Dict[str, Any]] = []
        seen_q: set[str] = set()
        for src in [primary] + merged_sources:
            for q in src.get("quiz", []):
                norm = _norm_prompt(q.get("prompt_markdown", ""))
                if norm and norm not in seen_q:
                    seen_q.add(norm)
                    q_copy = copy.deepcopy(q)
                    q_type = q_copy.setdefault("question_type", "multiple_choice")
                    if q_type == "multiple_choice" and q_copy.get("correct_answer_json") is None:
                        c_idx = q_copy.get("correct_index")
                        if c_idx is not None:
                            q_copy["correct_answer_json"] = {"index": int(c_idx)}
                    merged_quiz.append(q_copy)

        for extra_q in GDPT2018_LESSON_QUIZZES.get(primary_id, []):
            norm = _norm_prompt(extra_q.get("prompt_markdown", ""))
            if norm and norm not in seen_q:
                seen_q.add(norm)
                merged_quiz.append(copy.deepcopy(extra_q))

        primary["quiz"] = merged_quiz

        # Merge resources
        merged_resources: List[Dict[str, Any]] = []
        seen_res: set[str] = set()
        for src in [primary] + merged_sources:
            for res in src.get("resources", []):
                rkey = _norm_prompt(res.get("title", "") + "|" + res.get("content", ""))
                if rkey not in seen_res:
                    seen_res.add(rkey)
                    merged_resources.append(copy.deepcopy(res))
        primary["resources"] = merged_resources

        result.append(primary)

    return result
