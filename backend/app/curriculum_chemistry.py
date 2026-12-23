"""
Giáo án Lý thuyết chuyên sâu, Hình ảnh trực quan SVG, Bài tập vận dụng & Trắc nghiệm 2025
môn HÓA HỌC THPT (Lớp 10, 11, 12) biên soạn theo khung chuẩn Chương trình GDPT 2018.
Gắn Lab cốt lõi chuẩn xác: acid_base_titration (Chuẩn độ Acid-Base Hóa 11).
"""
from typing import Any, Dict, List

from .curriculum_chem_10 import CHEM_10_TOPICS
from .curriculum_chem_11 import CHEM_11_TOPICS
from .curriculum_chem_12 import CHEM_12_TOPICS

LessonSpec = Dict[str, Any]

CHEMISTRY_CURRICULUM: List[LessonSpec] = [
    *CHEM_10_TOPICS,
    *CHEM_11_TOPICS,
    *CHEM_12_TOPICS,
]
