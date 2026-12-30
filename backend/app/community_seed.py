"""Idempotent starter seed data for Sagedawn Community Marketplace."""

from __future__ import annotations

import logging
from datetime import timedelta
from typing import Any, Dict, List

from sqlalchemy import func
from sqlalchemy.orm import Session

from .utils.time import utc_now

logger = logging.getLogger("sagedawn.seed.community")


STARTER_USERS: List[Dict[str, Any]] = [
    {
        "id": "usr-seed-teacher-minh",
        "email": "teacher.minh@sagedawn.local",
        "full_name": "Thầy Trần Nhật Minh",
        "role": "teacher",
        "grade": 12,
        "school": "THPT Chuyên Sagedawn",
        "province": "Hà Nội",
        "auth_provider": "dev",
        "onboarding_completed": True,
    },
    {
        "id": "usr-seed-teacher-huong",
        "email": "teacher.huong@sagedawn.local",
        "full_name": "Cô Lê Thu Hương",
        "role": "teacher",
        "grade": 11,
        "school": "THPT Lê Hồng Phong",
        "province": "TP. Hồ Chí Minh",
        "auth_provider": "dev",
        "onboarding_completed": True,
    },
    {
        "id": "usr-seed-student-lan",
        "email": "student.lan@sagedawn.local",
        "full_name": "Nguyễn Ngọc Lan Anh",
        "role": "student",
        "grade": 12,
        "school": "THPT Chu Văn An",
        "province": "Hà Nội",
        "auth_provider": "dev",
        "onboarding_completed": True,
    },
]


COMMUNITY_EXAMS: List[Dict[str, Any]] = [
    {
        "id": "exam-comm-math-12-01",
        "slug": "cong-dong-toan-12-ham-so-oxyz-01",
        "title": "[Cộng đồng] Đề ôn chuyên đề Hàm số, Tích phân & Oxyz — Toán 12",
        "description": (
            "Đề luyện tập chuẩn GDPT 2018 do giáo viên Sagedawn biên soạn: 4 câu Trắc nghiệm, "
            "4 câu Đúng/Sai và 4 câu Trả lời ngắn tập trung câu hỏi phân hóa vừa."
        ),
        "subject_id": "math",
        "grade": 12,
        "exam_type": "final",
        "book_series": "KNTT",
        "duration_minutes": 45,
        "total_points": 10.0,
        "author_id": "usr-seed-teacher-minh",
        "questions": [
            {
                "id": "cm12-01-q01",
                "sort_order": 1,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương I: Ứng dụng đạo hàm để khảo sát và vẽ đồ thị hàm số",
                "difficulty": "easy",
                "prompt_markdown": "Hàm số $y = x^3 - 3x^2 + 2$ đồng biến trên khoảng nào sau đây?",
                "options_json": ["$(0; 2)$", "$(-\\infty; 0)$", "$(-1; 1)$", "$(0; +\\infty)$"],
                "correct_answer_json": {"index": 1},
                "points": 0.5,
                "explanation_markdown": "$y' = 3x^2 - 6x > 0 \\iff x < 0$ hoặc $x > 2$.",
                "lab_lesson_id": "math-12-cubic-function",
                "lab_sim_type": "cubic_func",
                "lab_preset_json": {"a": 1, "b": -3, "c": 0, "d": 2, "x0": -0.5},
            },
            {
                "id": "cm12-01-q02",
                "sort_order": 2,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương II: Nguyên hàm và Tích phân",
                "difficulty": "easy",
                "prompt_markdown": "Giá trị của tích phân $I = \\int_0^1 (4x^3 + 2x)\\,dx$ bằng:",
                "options_json": ["$1$", "$2$", "$3$", "$4$"],
                "correct_answer_json": {"index": 1},
                "points": 0.5,
                "explanation_markdown": "$I = \\left.(x^4 + x^2)\\right|_0^1 = 1 + 1 = 2$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "cm12-01-q03",
                "sort_order": 3,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương III: Phương pháp tọa độ trong không gian (Oxyz)",
                "difficulty": "medium",
                "prompt_markdown": "Trong không gian $Oxyz$, mặt cầu $(S): (x + 1)^2 + (y - 2)^2 + (z - 3)^2 = 9$ có bán kính $R$ bằng:",
                "options_json": ["$3$", "$9$", "$\\sqrt{3}$", "$6$"],
                "correct_answer_json": {"index": 0},
                "points": 0.5,
                "explanation_markdown": "$R^2 = 9 \\implies R = 3$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "cm12-01-q04",
                "sort_order": 4,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương IV: Thống kê và Xác suất có điều kiện",
                "difficulty": "medium",
                "prompt_markdown": "Cho $P(A) = 0{,}5$, $P(B) = 0{,}4$ và $P(A \\cap B) = 0{,}2$. Xác suất có điều kiện $P(A|B)$ bằng:",
                "options_json": ["$0{,}4$", "$0{,}5$", "$0{,}8$", "$0{,}2$"],
                "correct_answer_json": {"index": 1},
                "points": 0.5,
                "explanation_markdown": "$P(A|B) = \\frac{P(A\\cap B)}{P(B)} = \\frac{0{,}2}{0{,}4} = 0{,}5$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "cm12-01-q05",
                "sort_order": 5,
                "question_type": "true_false",
                "part_number": 2,
                "chapter": "Chương I: Ứng dụng đạo hàm để khảo sát và vẽ đồ thị hàm số",
                "difficulty": "medium",
                "prompt_markdown": "Cho hàm số $y = f(x) = \\frac{2x + 1}{x - 1}$.",
                "options_json": [
                    "Đồ thị hàm số có tiệm cận đứng là $x = 1$.",
                    "Đồ thị hàm số có tiệm cận ngang là $y = 2$.",
                    "Đạo hàm của hàm số luôn âm trên từng khoảng xác định.",
                    "Hàm số đạt cực đại tại $x = 0$.",
                ],
                "correct_answer_json": {"values": [True, True, True, False]},
                "points": 1.0,
                "explanation_markdown": (
                    "- **a) Đúng:** Mẫu triệt tiêu tại $x = 1$.\n"
                    "- **b) Đúng:** $\\lim_{x\\to\\pm\\infty} y = 2$.\n"
                    "- **c) Đúng:** $y' = \\frac{-3}{(x - 1)^2} < 0$.\n"
                    "- **d) Sai:** Hàm phân thức bậc nhất/bậc nhất không có cực trị."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "cm12-01-q06",
                "sort_order": 6,
                "question_type": "true_false",
                "part_number": 2,
                "chapter": "Chương II: Nguyên hàm và Tích phân",
                "difficulty": "medium",
                "prompt_markdown": "Cho hàm số $f(x) = 3x^2 - 1$ liên tục trên $\\mathbb{R}$.",
                "options_json": [
                    "Một nguyên hàm của $f(x)$ là $F(x) = x^3 - x$.",
                    "Tích phân $\\int_0^2 f(x)\\,dx = 6$.",
                    "Tích phân $\\int_0^1 (f(x) + 1)\\,dx = 1$.",
                    "Hàm số $G(x) = x^3 + x$ cũng là một nguyên hàm của $f(x)$.",
                ],
                "correct_answer_json": {"values": [True, True, True, False]},
                "points": 1.0,
                "explanation_markdown": (
                    "- **a) Đúng:** $(x^3 - x)' = 3x^2 - 1$.\n"
                    "- **b) Đúng:** $(8 - 2) - 0 = 6$.\n"
                    "- **c) Đúng:** $\\int_0^1 3x^2\\,dx = 1$.\n"
                    "- **d) Sai:** $G'(x) = 3x^2 + 1 \\neq f(x)$."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "cm12-01-q07",
                "sort_order": 7,
                "question_type": "true_false",
                "part_number": 2,
                "chapter": "Chương III: Phương pháp tọa độ trong không gian (Oxyz)",
                "difficulty": "medium",
                "prompt_markdown": "Trong không gian $Oxyz$, cho $A(2; 0; 0)$, $B(0; 4; 0)$ và $C(0; 0; 4)$.",
                "options_json": [
                    "Phương trình mặt phẳng $(ABC)$ theo đoạn chắn là $\\frac{x}{2} + \\frac{y}{4} + \\frac{z}{4} = 1$.",
                    "Một vectơ pháp tuyến của mặt phẳng $(ABC)$ là $\\vec{n} = (2; 1; 1)$.",
                    "Thể tích khối tứ diện $OABC$ bằng $\\frac{16}{3}$.",
                    "Khoảng cách từ gốc tọa độ $O$ đến mặt phẳng $(ABC)$ bằng $2$.",
                ],
                "correct_answer_json": {"values": [True, True, True, False]},
                "points": 1.0,
                "explanation_markdown": (
                    "- **a) Đúng:** Phương trình đoạn chắn.\n"
                    "- **b) Đúng:** Nhân hai vế với $4$: $2x + y + z - 4 = 0$.\n"
                    "- **c) Đúng:** $V = \\frac{1}{6}\\cdot 2\\cdot 4\\cdot 4 = \\frac{16}{3}$.\n"
                    "- **d) Sai:** $d(O, (ABC)) = \\frac{|-4|}{\\sqrt{2^2 + 1^2 + 1^2}} = \\frac{4}{\\sqrt{6}} \\neq 2$."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "cm12-01-q08",
                "sort_order": 8,
                "question_type": "true_false",
                "part_number": 2,
                "chapter": "Chương IV: Thống kê và Xác suất có điều kiện",
                "difficulty": "medium",
                "prompt_markdown": "Một túi có $7$ bi trắng và $3$ bi đen. Lấy ngẫu nhiên lần lượt không hoàn lại $2$ viên bi.",
                "options_json": [
                    "Xác suất lần đầu lấy được bi trắng là $0{,}7$.",
                    "Biết lần đầu lấy được bi trắng, xác suất lần hai lấy được bi trắng là $\\frac{2}{3}$.",
                    "Xác suất cả hai lần đều lấy được bi đen là $\\frac{1}{15}$.",
                    "Xác suất hai viên bi cùng màu lớn hơn $0{,}6$.",
                ],
                "correct_answer_json": {"values": [True, True, True, False]},
                "points": 1.0,
                "explanation_markdown": (
                    "- **a) Đúng:** $\\frac{7}{10} = 0{,}7$.\n"
                    "- **b) Đúng:** Còn $6$ trắng trong $9$ viên nên $\\frac{6}{9} = \\frac{2}{3}$.\n"
                    "- **c) Đúng:** $\\frac{3}{10}\\cdot\\frac{2}{9} = \\frac{1}{15}$.\n"
                    "- **d) Sai:** $P(\\text{cùng màu}) = \\frac{7}{10}\\cdot\\frac{6}{9} + \\frac{1}{15} = \\frac{48}{90} \\approx 0{,}533 < 0{,}6$."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "cm12-01-q09",
                "sort_order": 9,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương I: Ứng dụng đạo hàm để khảo sát và vẽ đồ thị hàm số",
                "difficulty": "medium",
                "prompt_markdown": "Tìm giá trị lớn nhất của hàm số $y = -x^3 + 3x + 5$ trên đoạn $[0; 2]$.",
                "options_json": {"unit": "", "placeholder": "VD: 7"},
                "correct_answer_json": {"accepted": ["7", "7.0", "7,0"], "numeric_value": 7.0, "tolerance": 0.01},
                "points": 1.0,
                "explanation_markdown": "$y' = -3x^2 + 3 = 0 \\implies x = 1 \\in [0; 2]$. $y(0)=5, y(1)=7, y(2)=3 \\implies \\max = 7$.",
                "lab_lesson_id": "math-12-cubic-function",
                "lab_sim_type": "cubic_func",
                "lab_preset_json": {"a": -1, "b": 0, "c": 3, "d": 5, "x0": 1.0},
            },
            {
                "id": "cm12-01-q10",
                "sort_order": 10,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương II: Nguyên hàm và Tích phân",
                "difficulty": "medium",
                "prompt_markdown": "Tính diện tích hình phẳng giới hạn bởi $y = 3x^2$, trục hoành và hai đường thẳng $x = 0, x = 2$.",
                "options_json": {"unit": "", "placeholder": "VD: 8"},
                "correct_answer_json": {"accepted": ["8", "8.0", "8,0"], "numeric_value": 8.0, "tolerance": 0.01},
                "points": 1.0,
                "explanation_markdown": "$S = \\int_0^2 3x^2\\,dx = \\left.x^3\\right|_0^2 = 8$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "cm12-01-q11",
                "sort_order": 11,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương III: Phương pháp tọa độ trong không gian (Oxyz)",
                "difficulty": "medium",
                "prompt_markdown": "Trong không gian $Oxyz$, khoảng cách từ $A(2; -1; 4)$ đến mặt phẳng $(P): 2x - y + 2z + 1 = 0$ bằng bao nhiêu?",
                "options_json": {"unit": "", "placeholder": "VD: 4,67"},
                "correct_answer_json": {"accepted": ["4,67", "4.67"], "numeric_value": 4.6667, "tolerance": 0.02},
                "points": 1.0,
                "explanation_markdown": "$d = \\frac{|4 + 1 + 8 + 1|}{\\sqrt{4 + 1 + 4}} = \\frac{14}{3} \\approx 4{,}67$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "cm12-01-q12",
                "sort_order": 12,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương IV: Thống kê và Xác suất có điều kiện",
                "difficulty": "medium",
                "prompt_markdown": "Cho $P(A) = 0{,}6$, $P(B|A) = 0{,}75$. Tính xác suất $P(A \\cap B)$.",
                "options_json": {"unit": "", "placeholder": "VD: 0,45"},
                "correct_answer_json": {"accepted": ["0,45", "0.45"], "numeric_value": 0.45, "tolerance": 0.01},
                "points": 1.0,
                "explanation_markdown": "$P(A\\cap B) = P(A)\\cdot P(B|A) = 0{,}6 \\times 0{,}75 = 0{,}45$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
        ],
    },
    {
        "id": "exam-comm-phys-11-01",
        "slug": "cong-dong-vat-li-11-dao-dong-song-lab-01",
        "title": "[Cộng đồng] Đề kiểm tra giữa kì Vật Lí 11 — Dao động, Sóng & Lab 2D/3D",
        "description": (
            "Đề ôn tập gắn kết phòng thí nghiệm mô phỏng Vật Lí 11: Con lắc lò xo, Giao thoa khe Young, "
            "Điện trường và Mạch điện một chiều."
        ),
        "subject_id": "physics",
        "grade": 11,
        "exam_type": "midterm",
        "book_series": "ALL",
        "duration_minutes": 45,
        "total_points": 10.0,
        "author_id": "usr-seed-teacher-huong",
        "questions": [
            {
                "id": "cp11-01-q01",
                "sort_order": 1,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương I: Dao động",
                "difficulty": "easy",
                "prompt_markdown": "Con lắc lò xo có $k = 50\\text{ N/m}$ và $m = 0{,}5\\text{ kg}$ dao động điều hòa. Tần số góc $\\omega$ bằng:",
                "options_json": ["$5\\text{ rad/s}$", "$10\\text{ rad/s}$", "$20\\text{ rad/s}$", "$100\\text{ rad/s}$"],
                "correct_answer_json": {"index": 1},
                "points": 0.5,
                "explanation_markdown": "$\\omega = \\sqrt{\\frac{k}{m}} = \\sqrt{\\frac{50}{0{,}5}} = 10\\text{ rad/s}$.",
                "lab_lesson_id": "phys-11-kntt-bai-01",
                "lab_sim_type": "spring_pendulum",
                "lab_preset_json": {"apparatus": "horizontal", "k": 50, "m": 0.5, "amplitude": 0.1},
            },
            {
                "id": "cp11-01-q02",
                "sort_order": 2,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương II: Sóng",
                "difficulty": "easy",
                "prompt_markdown": "Sóng cơ truyền tốc độ $v = 18\\text{ m/s}$, chu kì $T = 0{,}2\\text{ s}$ có bước sóng là:",
                "options_json": ["$3{,}6\\text{ m}$", "$90\\text{ m}$", "$1{,}8\\text{ m}$", "$7{,}2\\text{ m}$"],
                "correct_answer_json": {"index": 0},
                "points": 0.5,
                "explanation_markdown": "$\\lambda = v T = 18 \\times 0{,}2 = 3{,}6\\text{ m}$.",
                "lab_lesson_id": "phys-11-kntt-bai-08",
                "lab_sim_type": "wave_interference",
                "lab_preset_json": {"mode": "prop", "freq": 5.0, "speed": 18.0},
            },
            {
                "id": "cp11-01-q03",
                "sort_order": 3,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương III: Điện trường",
                "difficulty": "easy",
                "prompt_markdown": "Cường độ điện trường đều giữa hai bản phẳng cách nhau $4\\text{ cm}$ có hiệu điện thế $80\\text{ V}$ là:",
                "options_json": ["$20\\text{ V/m}$", "$320\\text{ V/m}$", "$2000\\text{ V/m}$", "$800\\text{ V/m}$"],
                "correct_answer_json": {"index": 2},
                "points": 0.5,
                "explanation_markdown": "$E = \\frac{U}{d} = \\frac{80}{0{,}04} = 2000\\text{ V/m}$.",
                "lab_lesson_id": "phys-11-kntt-bai-18",
                "lab_sim_type": "electric_field",
                "lab_preset_json": {"mode": "uniform", "U": 80, "dCm": 4},
            },
            {
                "id": "cp11-01-q04",
                "sort_order": 4,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương IV: Dòng điện & Mạch điện",
                "difficulty": "medium",
                "prompt_markdown": "Nguồn có $\\mathscr{E} = 6\\text{ V}, r = 1\\;\\Omega$ mắc với $R = 2\\;\\Omega$. Cường độ dòng điện mạch kín bằng:",
                "options_json": ["$1\\text{ A}$", "$2\\text{ A}$", "$3\\text{ A}$", "$6\\text{ A}$"],
                "correct_answer_json": {"index": 1},
                "points": 0.5,
                "explanation_markdown": "$I = \\frac{6}{2 + 1} = 2\\text{ A}$.",
                "lab_lesson_id": "phys-11-kntt-bai-24",
                "lab_sim_type": "dc_circuit",
                "lab_preset_json": {"mode": "source", "emf": 6.0, "rInt": 1.0, "rExt": 2.0},
            },
            {
                "id": "cp11-01-q05",
                "sort_order": 5,
                "question_type": "true_false",
                "part_number": 2,
                "chapter": "Chương I: Dao động",
                "difficulty": "medium",
                "prompt_markdown": "Một vật dao động điều hòa với phương trình $x = 10\\cos(2\\pi t)\\;(\\text{cm})$.",
                "options_json": [
                    "Biên độ dao động bằng $10\\text{ cm}$.",
                    "Chu kì dao động bằng $1\\text{ s}$.",
                    "Tốc độ cực đại bằng $20\\pi\\text{ cm/s}$.",
                    "Tại $t = 0$, vật đang đi qua vị trí cân bằng.",
                ],
                "correct_answer_json": {"values": [True, True, True, False]},
                "points": 1.0,
                "explanation_markdown": (
                    "- **a) Đúng:** $A = 10\\text{ cm}$.\n"
                    "- **b) Đúng:** $T = \\frac{2\\pi}{2\\pi} = 1\\text{ s}$.\n"
                    "- **c) Đúng:** $v_{\\max} = \\omega A = 20\\pi\\text{ cm/s}$.\n"
                    "- **d) Sai:** Tại $t=0$, $x = 10\\text{ cm}$ (biên dương)."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "cp11-01-q06",
                "sort_order": 6,
                "question_type": "true_false",
                "part_number": 2,
                "chapter": "Chương II: Sóng",
                "difficulty": "medium",
                "prompt_markdown": "Thí nghiệm khe Y-âng có $a = 1\\text{ mm}, D = 2\\text{ m}, \\lambda = 500\\text{ nm}$.",
                "options_json": [
                    "Khoảng vân trên màn là $i = 1\\text{ mm}$.",
                    "Vân sáng bậc $2$ cách vân trung tâm $2\\text{ mm}$.",
                    "Tại vị trí $x = 1{,}5\\text{ mm}$ là vân tối thứ $2$.",
                    "Nếu tăng $D$ lên gấp đôi thì khoảng vân $i$ giảm đi một nửa.",
                ],
                "correct_answer_json": {"values": [True, True, True, False]},
                "points": 1.0,
                "explanation_markdown": (
                    "- **a) Đúng:** $i = \\frac{0{,}5 \\cdot 2}{1} = 1\\text{ mm}$.\n"
                    "- **b) Đúng:** $x_{s2} = 2i = 2\\text{ mm}$.\n"
                    "- **c) Đúng:** $1{,}5i = (2 - 0{,}5)i$ là vân tối thứ 2.\n"
                    "- **d) Sai:** $i$ tỉ lệ thuận với $D$, nên $D$ tăng $2$ lần thì $i$ tăng $2$ lần."
                ),
                "lab_lesson_id": "phys-11-kntt-bai-12",
                "lab_sim_type": "wave_interference",
                "lab_preset_json": {"mode": "young", "slitAMm": 1.0, "screenDM": 2.0, "lightNm": 500},
            },
            {
                "id": "cp11-01-q07",
                "sort_order": 7,
                "question_type": "true_false",
                "part_number": 2,
                "chapter": "Chương III: Điện trường",
                "difficulty": "medium",
                "prompt_markdown": "Một tụ điện có điện dung $C = 5\\;\\mu\\text{F}$ được mắc vào hiệu điện thế $U = 200\\text{ V}$.",
                "options_json": [
                    "Điện tích tích trên tụ là $1\\text{ mC}$.",
                    "Năng lượng điện trường trong tụ là $0{,}1\\text{ J}$.",
                    "Đơn vị điện dung trong hệ SI là Farad ($\\text{F}$).",
                    "Khi ngắt tụ khỏi nguồn và giảm $U$ một nửa thì điện dung $C$ giảm một nửa.",
                ],
                "correct_answer_json": {"values": [True, True, True, False]},
                "points": 1.0,
                "explanation_markdown": (
                    "- **a) Đúng:** $Q = 5\\times 10^{-6} \\times 200 = 10^{-3}\\text{ C} = 1\\text{ mC}$.\n"
                    "- **b) Đúng:** $W = 0{,}5 \\times 5\\times 10^{-6} \\times 4\\times 10^4 = 0{,}1\\text{ J}$.\n"
                    "- **c) Đúng:** Farad ($\\text{F}$).\n"
                    "- **d) Sai:** Điện dung $C$ không phụ thuộc vào hiệu điện thế."
                ),
                "lab_lesson_id": "phys-11-kntt-bai-21",
                "lab_sim_type": "electric_field",
                "lab_preset_json": {"mode": "capacitor", "c1": 5, "capU": 200},
            },
            {
                "id": "cp11-01-q08",
                "sort_order": 8,
                "question_type": "true_false",
                "part_number": 2,
                "chapter": "Chương IV: Dòng điện & Mạch điện",
                "difficulty": "medium",
                "prompt_markdown": "Một bếp điện $(220\\text{ V} - 880\\text{ W})$ hoạt động ở điện áp $220\\text{ V}$.",
                "options_json": [
                    "Cường độ dòng điện định mức qua bếp là $4\\text{ A}$.",
                    "Điện trở của bếp điện bằng $55\\;\\Omega$.",
                    "Trong $10\\text{ giây}$, bếp tỏa nhiệt lượng $8{,}8\\text{ kJ}$.",
                    "Công suất tỏa nhiệt của bếp tỉ lệ thuận với điện áp $U$ đặt vào.",
                ],
                "correct_answer_json": {"values": [True, True, True, False]},
                "points": 1.0,
                "explanation_markdown": (
                    "- **a) Đúng:** $I = \\frac{880}{220} = 4\\text{ A}$.\n"
                    "- **b) Đúng:** $R = \\frac{220}{4} = 55\\;\\Omega$.\n"
                    "- **c) Đúng:** $Q = 880 \\times 10 = 8800\\text{ J} = 8{,}8\\text{ kJ}$.\n"
                    "- **d) Sai:** $P = \\frac{U^2}{R}$ tỉ lệ thuận với bình phương $U$."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "cp11-01-q09",
                "sort_order": 9,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương I: Dao động",
                "difficulty": "medium",
                "prompt_markdown": "Con lắc lò xo có $k = 80\\text{ N/m}$ dao động với biên độ $A = 5\\text{ cm}$. Cơ năng dao động bằng bao nhiêu Joule?",
                "options_json": {"unit": "J", "placeholder": "VD: 0,1"},
                "correct_answer_json": {"accepted": ["0,1", "0.1"], "numeric_value": 0.1, "tolerance": 0.01},
                "points": 1.0,
                "explanation_markdown": "$W = \\frac{1}{2} k A^2 = 0{,}5 \\times 80 \\times 0{,}05^2 = 0{,}1\\text{ J}$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "cp11-01-q10",
                "sort_order": 10,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương II: Sóng",
                "difficulty": "medium",
                "prompt_markdown": "Sóng dừng trên dây dài $1{,}2\\text{ m}$ hai đầu cố định với $4$ bụng sóng. Bước sóng bằng bao nhiêu mét?",
                "options_json": {"unit": "m", "placeholder": "VD: 0,6"},
                "correct_answer_json": {"accepted": ["0,6", "0.6"], "numeric_value": 0.6, "tolerance": 0.01},
                "points": 1.0,
                "explanation_markdown": "$L = 4\\frac{\\lambda}{2} = 2\\lambda = 1{,}2 \\implies \\lambda = 0{,}6\\text{ m}$.",
                "lab_lesson_id": "phys-11-kntt-bai-13",
                "lab_sim_type": "wave_interference",
                "lab_preset_json": {"mode": "standing", "stringLenM": 1.2, "fixedEnds": 2, "standSpeed": 24, "standFreq": 40},
            },
            {
                "id": "cp11-01-q11",
                "sort_order": 11,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương III: Điện trường",
                "difficulty": "medium",
                "prompt_markdown": "Di chuyển điện tích $q = 4\\;\\mu\\text{C}$ giữa hai điểm có hiệu điện thế $U = 250\\text{ V}$. Công của lực điện bằng bao nhiêu $\\text{mJ}$?",
                "options_json": {"unit": "mJ", "placeholder": "VD: 1"},
                "correct_answer_json": {"accepted": ["1", "1.0", "1,0"], "numeric_value": 1.0, "tolerance": 0.01},
                "points": 1.0,
                "explanation_markdown": "$A = qU = 4\\times 10^{-6} \\times 250 = 10^{-3}\\text{ J} = 1\\text{ mJ}$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "cp11-01-q12",
                "sort_order": 12,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương IV: Dòng điện & Mạch điện",
                "difficulty": "medium",
                "prompt_markdown": "Nguồn điện $\\mathscr{E} = 12\\text{ V}, r = 1{,}5\\;\\Omega$. Công suất mạch ngoài cực đại bằng bao nhiêu Watt?",
                "options_json": {"unit": "W", "placeholder": "VD: 24"},
                "correct_answer_json": {"accepted": ["24", "24.0", "24,0"], "numeric_value": 24.0, "tolerance": 0.05},
                "points": 1.0,
                "explanation_markdown": "$P_{\\max} = \\frac{\\mathscr{E}^2}{4r} = \\frac{144}{6} = 24\\text{ W}$.",
                "lab_lesson_id": "phys-11-kntt-bai-26",
                "lab_sim_type": "dc_circuit",
                "lab_preset_json": {"mode": "source", "emf": 12.0, "rInt": 1.5, "rExt": 1.5},
            },
        ],
    },
    {
        "id": "exam-comm-chem-12-qset-01",
        "slug": "cong-dong-hoa-12-ester-carbohydrate-01",
        "title": "[Bộ câu hỏi] Ester – Lipid, Carbohydrate & Điện hóa — Hóa 12",
        "description": (
            "Bộ câu hỏi tổng hợp 3 phần giúp học sinh luyện nhanh phản xạ Ester, Carbohydrate, "
            "Amino acid và Pin điện hóa."
        ),
        "subject_id": "chemistry",
        "grade": 12,
        "exam_type": "final",
        "book_series": "CTST",
        "duration_minutes": 30,
        "total_points": 10.0,
        "author_id": "usr-seed-teacher-minh",
        "questions": [
            {
                "id": "cc12-01-q01",
                "sort_order": 1,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương I: Ester – Lipid",
                "difficulty": "easy",
                "prompt_markdown": "Ester có công thức $\\text{HCOOC}_2\\text{H}_5$ có tên gọi là:",
                "options_json": ["Methyl formate", "Ethyl formate", "Methyl acetate", "Ethyl acetate"],
                "correct_answer_json": {"index": 1},
                "points": 0.5,
                "explanation_markdown": "Gốc ethyl ($-\\text{C}_2\\text{H}_5$) kết hợp gốc formate ($\\text{HCOO}-$) là ethyl formate.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "cc12-01-q02",
                "sort_order": 2,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương II: Carbohydrate",
                "difficulty": "easy",
                "prompt_markdown": "Chất nào sau đây thuộc loại **polysaccharide**?",
                "options_json": ["Glucose", "Saccharose", "Fructose", "Tinh bột"],
                "correct_answer_json": {"index": 3},
                "points": 0.5,
                "explanation_markdown": "Tinh bột và cellulose là các polysaccharide.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "cc12-01-q03",
                "sort_order": 3,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương III: Hợp chất chứa Nitrogen & Polymer",
                "difficulty": "easy",
                "prompt_markdown": "Số liên kết peptide có trong phân tử đipeptide $\\text{Gly}-\\text{Ala}$ là:",
                "options_json": ["$1$", "$2$", "$3$", "$0$"],
                "correct_answer_json": {"index": 0},
                "points": 0.5,
                "explanation_markdown": "Đipeptide gồm 2 gốc amino acid nối với nhau bởi $1$ liên kết peptide.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "cc12-01-q04",
                "sort_order": 4,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương IV: Điện hóa học & Đại cương Kim loại",
                "difficulty": "medium",
                "prompt_markdown": "Khi điện phân dung dịch $\\text{CuSO}_4$ với điện cực trơ, tại cathode xảy ra quá trình:",
                "options_json": [
                    "Khử ion $\\text{Cu}^{2+}$ thành $\\text{Cu}$.",
                    "Oxi hóa kim loại $\\text{Cu}$.",
                    "Oxi hóa phân tử $\\text{H}_2\\text{O}$.",
                    "Khử ion $\\text{SO}_4^{2-}$.",
                ],
                "correct_answer_json": {"index": 0},
                "points": 0.5,
                "explanation_markdown": "Tại cathode ($-$), cation $\\text{Cu}^{2+}$ nhận electron tạo kim loại $\\text{Cu}$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "cc12-01-q05",
                "sort_order": 5,
                "question_type": "true_false",
                "part_number": 2,
                "chapter": "Chương I: Ester – Lipid",
                "difficulty": "medium",
                "prompt_markdown": "Xét chất béo triolein $(\\text{C}_{17}\\text{H}_{33}\\text{COO})_3\\text{C}_3\\text{H}_5$:",
                "options_json": [
                    "Triolein ở trạng thái lỏng ở nhiệt độ thường.",
                    "Triolein làm mất màu dung dịch nước bromine.",
                    "Thủy phân hoàn toàn $1\\text{ mol}$ triolein cần $3\\text{ mol}$ $\\text{NaOH}$.",
                    "Triolein là một ester đơn chức.",
                ],
                "correct_answer_json": {"values": [True, True, True, False]},
                "points": 1.0,
                "explanation_markdown": (
                    "- **a) Đúng:** Gốc oleic không no.\n"
                    "- **b) Đúng:** Có $3$ liên kết $\\text{C}=\\text{C}$ ở gốc acid béo.\n"
                    "- **c) Đúng:** Triester của glycerol cần $3\\text{ mol}$ $\\text{NaOH}$.\n"
                    "- **d) Sai:** Triolein là triester ($3$ chức ester)."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "cc12-01-q06",
                "sort_order": 6,
                "question_type": "true_false",
                "part_number": 2,
                "chapter": "Chương II: Carbohydrate",
                "difficulty": "medium",
                "prompt_markdown": "Xét dung dịch glucose nồng độ $5\\%$ trong phòng thí nghiệm:",
                "options_json": [
                    "Glucose có công thức phân tử $\\text{C}_6\\text{H}_{12}\\text{O}_6$.",
                    "Glucose làm mất màu nước bromine do chứa nhóm $-\\text{CHO}$.",
                    "Glucose phản ứng với $\\text{Cu(OH)}_2$ ở nhiệt độ thường tạo dung dịch xanh lam.",
                    "Glucose là thành phần chính tạo nên vị ngọt của đường mía.",
                ],
                "correct_answer_json": {"values": [True, True, True, False]},
                "points": 1.0,
                "explanation_markdown": (
                    "- **a) Đúng:** Công thức phân tử của glucose.\n"
                    "- **b) Đúng:** Phản ứng oxi hóa nhóm aldehyde bởi $\\text{Br}_2$.\n"
                    "- **c) Đúng:** Phản ứng của polyalcohol.\n"
                    "- **d) Sai:** Đường mía chứa chủ yếu là **saccharose**."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "cc12-01-q07",
                "sort_order": 7,
                "question_type": "true_false",
                "part_number": 2,
                "chapter": "Chương III: Hợp chất chứa Nitrogen & Polymer",
                "difficulty": "medium",
                "prompt_markdown": "Xét hai dung dịch riêng biệt: Lysine và Glycine.",
                "options_json": [
                    "Cả hai chất đều là $\\alpha$-amino acid thiên nhiên.",
                    "Dung dịch Lysine làm quỳ tím chuyển sang màu xanh.",
                    "Cả hai chất đều tạo muối khi tác dụng với dung dịch $\\text{HCl}$.",
                    "Dung dịch Glycine làm quỳ tím chuyển sang màu hồng.",
                ],
                "correct_answer_json": {"values": [True, True, True, False]},
                "points": 1.0,
                "explanation_markdown": (
                    "- **a) Đúng:** Đều có nhóm $-\\text{NH}_2$ ở vị trí $\\alpha$.\n"
                    "- **b) Đúng:** Lysine có $2$ nhóm $-\\text{NH}_2$ và $1$ nhóm $-\\text{COOH}$ nên có môi trường kiềm.\n"
                    "- **c) Đúng:** Nhóm $-\\text{NH}_2$ phản ứng với $\\text{HCl}$.\n"
                    "- **d) Sai:** Glycine có $1$ $-\\text{NH}_2$ và $1$ $-\\text{COOH}$ nên trung tính, không đổi màu quỳ."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "cc12-01-q08",
                "sort_order": 8,
                "question_type": "true_false",
                "part_number": 2,
                "chapter": "Chương IV: Điện hóa học & Đại cương Kim loại",
                "difficulty": "medium",
                "prompt_markdown": "Nhúng thanh $\\text{Zn}$ và thanh $\\text{Cu}$ nối dây dẫn qua bóng đèn vào dung dịch $\\text{H}_2\\text{SO}_4$ loãng.",
                "options_json": [
                    "Bóng đèn sáng do có dòng điện chạy qua mạch ngoài.",
                    "Thanh $\\text{Zn}$ bị ăn mòn điện hóa và đóng vai trò anode.",
                    "Bọt khí $\\text{H}_2$ thoát ra chủ yếu trên bề mặt thanh $\\text{Cu}$.",
                    "Tại thanh $\\text{Cu}$ xảy ra quá trình oxi hóa $\\text{Cu}$ thành $\\text{Cu}^{2+}$.",
                ],
                "correct_answer_json": {"values": [True, True, True, False]},
                "points": 1.0,
                "explanation_markdown": (
                    "- **a) Đúng:** Pin điện hóa tạo dòng điện.\n"
                    "- **b) Đúng:** $\\text{Zn}$ hoạt động mạnh hơn bị oxi hóa.\n"
                    "- **c) Đúng:** Electron chạy sang $\\text{Cu}$ để khử $2\\text{H}^+ + 2e \\to \\text{H}_2$.\n"
                    "- **d) Sai:** $\\text{Cu}$ không bị oxi hóa."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "cc12-01-q09",
                "sort_order": 9,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương I: Ester – Lipid",
                "difficulty": "medium",
                "prompt_markdown": "Đun nóng $6{,}0\\text{ gam}$ $\\text{CH}_3\\text{COOH}$ ($M = 60$) với $\\text{C}_2\\text{H}_5\\text{OH}$ dư, hiệu suất $80\\%$. Khối lượng ethyl acetate ($M = 88$) thu được là bao nhiêu gam?",
                "options_json": {"unit": "g", "placeholder": "VD: 7,04"},
                "correct_answer_json": {"accepted": ["7,04", "7.04"], "numeric_value": 7.04, "tolerance": 0.02},
                "points": 1.0,
                "explanation_markdown": "$n_{\\text{acid}} = 0{,}1\\text{ mol} \\implies m_{\\text{ester}} = 0{,}1 \\times 0{,}8 \\times 88 = 7{,}04\\text{ g}$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "cc12-01-q10",
                "sort_order": 10,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương II: Carbohydrate",
                "difficulty": "medium",
                "prompt_markdown": "Thủy phân $16{,}2\\text{ gam}$ tinh bột ($M_{\\text{mắt xích}} = 162$) hiệu suất $75\\%$ thu được bao nhiêu gam glucose ($M = 180$)?",
                "options_json": {"unit": "g", "placeholder": "VD: 13,5"},
                "correct_answer_json": {"accepted": ["13,5", "13.5"], "numeric_value": 13.5, "tolerance": 0.05},
                "points": 1.0,
                "explanation_markdown": "$n_{\\text{mắt xích}} = 0{,}1\\text{ mol} \\implies m_{\\text{glucose}} = 0{,}1 \\times 0{,}75 \\times 180 = 13{,}5\\text{ g}$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "cc12-01-q11",
                "sort_order": 11,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương III: Hợp chất chứa Nitrogen & Polymer",
                "difficulty": "medium",
                "prompt_markdown": "Cho $7{,}5\\text{ gam}$ glycine ($M = 75$) phản ứng vừa đủ với dung dịch $\\text{NaOH}$. Khối lượng muối $\\text{H}_2\\text{NCH}_2\\text{COONa}$ ($M = 97$) thu được bằng bao nhiêu gam?",
                "options_json": {"unit": "g", "placeholder": "VD: 9,7"},
                "correct_answer_json": {"accepted": ["9,7", "9.7"], "numeric_value": 9.7, "tolerance": 0.02},
                "points": 1.0,
                "explanation_markdown": "$n_{\\text{Gly}} = 0{,}1\\text{ mol} \\implies m_{\\text{muối}} = 0{,}1 \\times 97 = 9{,}7\\text{ g}$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "cc12-01-q12",
                "sort_order": 12,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương IV: Điện hóa học & Đại cương Kim loại",
                "difficulty": "medium",
                "prompt_markdown": "Cho $E^\\circ_{\\text{Fe}^{2+}/\\text{Fe}} = -0{,}44\\text{ V}$ và $E^\\circ_{\\text{Cu}^{2+}/\\text{Cu}} = +0{,}34\\text{ V}$. Suất điện động chuẩn của pin $\\text{Fe} - \\text{Cu}$ bằng bao nhiêu Volt?",
                "options_json": {"unit": "V", "placeholder": "VD: 0,78"},
                "correct_answer_json": {"accepted": ["0,78", "0.78"], "numeric_value": 0.78, "tolerance": 0.01},
                "points": 1.0,
                "explanation_markdown": "$E^\\circ_{\\text{pin}} = 0{,}34 - (-0{,}44) = 0{,}78\\text{ V}$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
        ],
    },
]


STARTER_RESOURCES: List[Dict[str, Any]] = [
    {
        "id": "comm-res-math-12-exam-01",
        "slug": "de-on-chuyen-de-ham-so-tich-phan-oxyz-toan-12",
        "title": "Đề ôn chuyên đề Hàm số, Tích phân & Oxyz — Toán 12",
        "description": (
            "Đề luyện tập 3 phần chuẩn GDPT 2018 giúp rèn kỹ năng đạo hàm, tích phân và tọa độ Oxyz, "
            "kèm link Lab 2D khảo sát hàm bậc ba."
        ),
        "resource_kind": "exam",
        "subject_id": "math",
        "grade": 12,
        "book_series": "KNTT",
        "chapter": "Chương I: Ứng dụng đạo hàm để khảo sát và vẽ đồ thị hàm số",
        "difficulty": "medium",
        "tags_json": ["Toán 12", "GDPT 2018", "Hàm số", "Oxyz"],
        "author_id": "usr-seed-teacher-minh",
        "author_name": "Thầy Trần Nhật Minh",
        "author_role": "teacher",
        "linked_exam_id": "exam-comm-math-12-01",
        "linked_simulation_id": None,
        "content_markdown": (
            "### Hướng dẫn ôn tập\n"
            "- Hoàn thành 12 câu theo đúng 3 định dạng mới (TN 4 lựa chọn, Đúng/Sai a-b-c-d, Trả lời ngắn 4 ô OMR).\n"
            "- Sử dụng chế độ **Luyện tập tức thì** để kiểm tra từng câu và mở Lab 2D kiểm chứng tiếp tuyến, cực trị."
        ),
        "saves_count": 18,
        "remix_count": 4,
    },
    {
        "id": "comm-res-phys-11-exam-01",
        "slug": "de-kiem-tra-vat-li-11-dao-dong-song-lab",
        "title": "Đề kiểm tra giữa kì Vật Lí 11 — Dao động, Sóng & Lab 2D/3D",
        "description": (
            "Bộ đề thi thử Vật Lí 11 chuẩn GDPT 2018 tích hợp trực tiếp các phòng Lab Con lắc, "
            "Khe Young, Tụ điện và Nguồn điện."
        ),
        "resource_kind": "exam",
        "subject_id": "physics",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương I: Dao động",
        "difficulty": "medium",
        "tags_json": ["Vật Lí 11", "Lab 2D/3D", "Dao động", "Sóng"],
        "author_id": "usr-seed-teacher-huong",
        "author_name": "Cô Lê Thu Hương",
        "author_role": "teacher",
        "linked_exam_id": "exam-comm-phys-11-01",
        "linked_simulation_id": None,
        "content_markdown": (
            "### Điểm nổi bật\n"
            "- Tích hợp trực tiếp nút **Mở Lab kiểm chứng** tại các câu hỏi trọng tâm.\n"
            "- Phù hợp cho cả bộ sách KNTT, CTST và Cánh Diều."
        ),
        "saves_count": 24,
        "remix_count": 6,
    },
    {
        "id": "comm-res-chem-12-qset-01",
        "slug": "bo-cau-hoi-ester-carbohydrate-dien-hoa-12",
        "title": "Bộ câu hỏi Ester – Lipid, Carbohydrate & Điện hóa — Hóa 12",
        "description": (
            "Tuyển tập 12 câu hỏi trắc nghiệm 3 phần trọng tâm Hóa học 12 có lời giải chi tiết và đáp án OMR 4 ô."
        ),
        "resource_kind": "question_set",
        "subject_id": "chemistry",
        "grade": 12,
        "book_series": "CTST",
        "chapter": "Chương I: Ester – Lipid",
        "difficulty": "medium",
        "tags_json": ["Hóa 12", "Ester", "Carbohydrate", "Pin điện hóa"],
        "author_id": "usr-seed-teacher-minh",
        "author_name": "Thầy Trần Nhật Minh",
        "author_role": "teacher",
        "linked_exam_id": "exam-comm-chem-12-qset-01",
        "linked_simulation_id": None,
        "content_markdown": (
            "### Nội dung bộ câu hỏi\n"
            "- Ôn luyện phản ứng xà phòng hóa chất béo, tính khử của glucose, lưỡng tính amino acid và pin Galvani."
        ),
        "saves_count": 15,
        "remix_count": 3,
    },
    {
        "id": "comm-res-phys-12-doc-01",
        "slug": "so-tay-cong-thuc-vat-li-12-gdpt-2018",
        "title": "Sổ tay Công thức Trọng tâm Vật Lí 12 & Bẫy Trắc nghiệm Đúng/Sai",
        "description": (
            "Tóm tắt công thức Vật lí nhiệt, Khí lí tưởng, Cảm ứng điện từ và Hạt nhân kèm lưu ý đổi đơn vị chuẩn."
        ),
        "resource_kind": "document",
        "subject_id": "physics",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương I: Vật lí nhiệt",
        "difficulty": "easy",
        "tags_json": ["Vật Lí 12", "Công thức", "THPTQG 2026"],
        "author_id": "usr-seed-student-lan",
        "author_name": "Nguyễn Ngọc Lan Anh",
        "author_role": "student",
        "linked_exam_id": None,
        "linked_simulation_id": None,
        "content_markdown": (
            "### 1. Vật lí nhiệt & Định luật I NĐLH\n"
            "- Hệ thức: $\\Delta U = A + Q$ (nhận nhiệt $Q > 0$, nhận công $A > 0$, thực hiện công $A < 0$).\n"
            "- Nhiệt lượng chuyển pha: $Q = \\lambda m$ (nóng chảy) và $Q = L m$ (hóa hơi).\n\n"
            "### 2. Khí lí tưởng\n"
            "- Phương trình Clapeyron: $pV = nRT$ với $R = 8{,}31\\text{ J/(mol}\\cdot\\text{K)}$, $T(\\text{K}) = t(^\\circ\\text{C}) + 273$.\n"
            "- Động năng trung bình: $\\overline{E_{\\text{đ}}} = \\frac{3}{2} k_B T$.\n\n"
            "### 3. Từ trường & Hạt nhân\n"
            "- Lực từ: $F = BIl\\sin\\alpha$; Suất điện động cảm ứng: $|e_c| = \\left|\\frac{\\Delta\\Phi}{\\Delta t}\\right|$.\n"
            "- Phóng xạ: $N(t) = N_0 2^{-t/T}$, $H(t) = H_0 2^{-t/T}$."
        ),
        "saves_count": 31,
        "remix_count": 2,
    },
    {
        "id": "comm-res-phys-11-lab-01",
        "slug": "kich-ban-lab-giao-thoa-khe-young-anh-sang-do",
        "title": "Kịch bản Lab 2D: Đo bước sóng ánh sáng đỏ qua khe Young",
        "description": "Đo khoảng vân để suy ra bước sóng của ánh sáng đỏ.",
        "resource_kind": "lab_preset",
        "subject_id": "physics",
        "grade": 11,
        "book_series": "KNTT",
        "chapter": "Chương II: Sóng",
        "difficulty": "easy",
        "tags_json": ["Lab 2D", "Khe Young", "Giao thoa", "Vật Lí 11"],
        "author_id": "usr-seed-teacher-huong",
        "author_name": "Cô Lê Thu Hương",
        "author_role": "teacher",
        "linked_exam_id": None,
        "linked_simulation_id": "sim-preset-bai12-young",
        "content_markdown": (
            "Khe cách nhau $a = 1{,}0\\text{ mm}$, màn cách hai khe $D = 2{,}0\\text{ m}$. Dùng nguồn sáng đỏ có bước sóng chuẩn $\\lambda = 650\\text{ nm}$ để đối chiếu kết quả.\n\n"
            "### Hướng dẫn thực hành trên Sagedawn Lab\n"
            "- Khoảng vân lí thuyết: $i = \\frac{\\lambda D}{a} = \\frac{0{,}65 \\times 2{,}0}{1{,}0} = 1{,}30\\text{ mm}$.\n"
            "- Thử thay đổi $D$ từ $2{,}0\\text{ m}$ lên $3{,}0\\text{ m}$ để kiểm chứng độ rộng hệ vân tăng tỉ lệ thuận."
        ),
        "saves_count": 14,
        "remix_count": 5,
    },
]


STARTER_RATINGS: List[Dict[str, Any]] = [
    {
        "id": "crat-seed-01",
        "resource_id": "comm-res-math-12-exam-01",
        "user_id": "usr-seed-student-lan",
        "stars": 5,
        "review_text": "Đề bám sát ma trận 3 phần GDPT 2018, phần OMR 4 ô rất sát thực tế phòng thi.",
    },
    {
        "id": "crat-seed-02",
        "resource_id": "comm-res-math-12-exam-01",
        "user_id": "usr-seed-teacher-huong",
        "stars": 5,
        "review_text": "Câu hỏi phân loại hợp lý, lời giải chi tiết rõ ràng.",
    },
    {
        "id": "crat-seed-03",
        "resource_id": "comm-res-phys-11-exam-01",
        "user_id": "usr-seed-student-lan",
        "stars": 5,
        "review_text": "Nút mở Lab kiểm chứng ngay trong chế độ Luyện tập tức thì cực kỳ trực quan!",
    },
    {
        "id": "crat-seed-04",
        "resource_id": "comm-res-chem-12-qset-01",
        "user_id": "usr-seed-student-lan",
        "stars": 4,
        "review_text": "Bộ câu hỏi ngắn gọn, đúng trọng tâm chương trình mới.",
    },
    {
        "id": "crat-seed-05",
        "resource_id": "comm-res-phys-12-doc-01",
        "user_id": "usr-seed-teacher-minh",
        "stars": 5,
        "review_text": "Tóm tắt rất cô đọng, đặc biệt phần quy ước dấu Định luật I NĐLH.",
    },
    {
        "id": "crat-seed-06",
        "resource_id": "comm-res-phys-11-lab-01",
        "user_id": "usr-seed-student-lan",
        "stars": 5,
        "review_text": "Dễ thao tác khi học bài Giao thoa sóng ánh sáng.",
    },
]


STARTER_COMMENTS: List[Dict[str, Any]] = [
    {
        "id": "ccom-seed-01",
        "resource_id": "comm-res-math-12-exam-01",
        "user_id": "usr-seed-student-lan",
        "author_name": "Nguyễn Ngọc Lan Anh",
        "author_role": "student",
        "kind": "comment",
        "question_ref": None,
        "body_markdown": "Cảm ơn thầy đã chia sẻ đề thi! Câu 9 mở Lab 2D nhìn tiếp điểm cực trị rất dễ hiểu.",
        "status": "open",
    },
    {
        "id": "ccom-seed-02",
        "resource_id": "comm-res-phys-11-exam-01",
        "user_id": "usr-seed-student-lan",
        "author_name": "Nguyễn Ngọc Lan Anh",
        "author_role": "student",
        "kind": "issue_report",
        "question_ref": "Câu 10",
        "body_markdown": "Gợi ý bổ sung thêm đơn vị m ngay cạnh ô nhập OMR để học sinh không nhầm sang cm.",
        "status": "resolved",
    },
]


def seed_community(db: Session, force: bool = False, commit: bool = True) -> None:
    """Idempotently seed starter Community Marketplace resources, exams, ratings, and comments."""
    from .models import (
        CommunityCollection,
        CommunityComment,
        CommunityRating,
        CommunityResource,
        Exam,
        ExamAttempt,
        ExamQuestion,
        SavedSimulation,
        User,
    )
    from .security import get_app_env_value, is_env_truthy, is_prod_like_env

    is_prod = is_prod_like_env()

    if force:
        if is_prod:
            raise RuntimeError(
                f"Refusing destructive seed_community(force=True) in production-like environment (APP_ENV={get_app_env_value()})."
            )
        db.query(CommunityCollection).delete()
        db.query(CommunityComment).delete()
        db.query(CommunityRating).delete()
        db.query(CommunityResource).delete()
        community_exam_ids = [
            e[0] for e in db.query(Exam.id).filter(Exam.source_type == "community").all()
        ]
        if community_exam_ids:
            db.query(ExamAttempt).filter(ExamAttempt.exam_id.in_(community_exam_ids)).delete(synchronize_session=False)
            db.query(ExamQuestion).filter(ExamQuestion.exam_id.in_(community_exam_ids)).delete(synchronize_session=False)
            db.query(Exam).filter(Exam.id.in_(community_exam_ids)).delete(synchronize_session=False)
        db.flush()

    # 1. Starter Users (never seed dev auth accounts in production-like environments)
    valid_user_ids: set[str] = set()
    if not is_prod:
        for u_data in STARTER_USERS:
            existing_u = db.query(User).filter(User.id == u_data["id"]).first()
            if existing_u is None:
                norm_email = u_data["email"].strip().lower()
                existing_by_email = db.query(User).filter(func.lower(User.email) == norm_email).first()
                if existing_by_email is None:
                    db.add(User(**u_data))
                    valid_user_ids.add(u_data["id"])
                else:
                    valid_user_ids.add(existing_by_email.id)
            else:
                if not existing_u.onboarding_completed:
                    existing_u.onboarding_completed = True
                valid_user_ids.add(existing_u.id)
        db.flush()
    else:
        existing_starter_ids = [u_data["id"] for u_data in STARTER_USERS]
        valid_user_ids = {
            row[0]
            for row in db.query(User.id).filter(User.id.in_(existing_starter_ids)).all()
        }

    if not is_env_truthy("SEED_COMMUNITY_SHOWCASE", default=True):
        if commit:
            db.commit()
        else:
            db.flush()
        return

    # 2. Starter Community Exams (insert only if id and slug absent)
    for ex_data in COMMUNITY_EXAMS:
        ex_id = ex_data["id"]
        existing_ex = db.query(Exam).filter(Exam.id == ex_id).first()
        if existing_ex is not None:
            continue
        slug_owner = db.query(Exam.id).filter(Exam.slug == ex_data["slug"]).first()
        if slug_owner is not None:
            logger.warning(
                "Skipping starter community exam '%s': slug '%s' is already used by exam '%s'.",
                ex_id,
                ex_data["slug"],
                slug_owner[0],
            )
            continue
        ex_author = ex_data["author_id"] if ex_data["author_id"] in valid_user_ids else None
        db.add(
            Exam(
                id=ex_id,
                slug=ex_data["slug"],
                title=ex_data["title"],
                description=ex_data["description"],
                subject_id=ex_data["subject_id"],
                grade=ex_data["grade"],
                exam_type=ex_data["exam_type"],
                duration_minutes=ex_data["duration_minutes"],
                total_points=ex_data["total_points"],
                is_published=True,
                author_id=ex_author,
                source_type="community",
                book_series=ex_data["book_series"],
            )
        )
        db.flush()

        for q_data in ex_data["questions"]:
            db.add(
                ExamQuestion(
                    id=q_data["id"],
                    exam_id=ex_id,
                    sort_order=q_data["sort_order"],
                    question_type=q_data["question_type"],
                    part_number=q_data["part_number"],
                    chapter=q_data["chapter"],
                    difficulty=q_data["difficulty"],
                    prompt_markdown=q_data["prompt_markdown"],
                    options_json=q_data["options_json"],
                    correct_answer_json=q_data["correct_answer_json"],
                    points=q_data["points"],
                    explanation_markdown=q_data["explanation_markdown"],
                    lab_lesson_id=q_data.get("lab_lesson_id"),
                    lab_sim_type=q_data.get("lab_sim_type"),
                    lab_preset_json=q_data.get("lab_preset_json"),
                )
            )
    db.flush()

    # 3. Starter Community Resources (insert only if id and slug absent)
    now = utc_now()
    sim_ids = {s[0] for s in db.query(SavedSimulation.id).all()}
    exam_ids = {e[0] for e in db.query(Exam.id).all()}
    newly_created_resource_ids: set[str] = set()

    for idx, res_data in enumerate(STARTER_RESOURCES):
        res_id = res_data["id"]
        existing_res = db.query(CommunityResource).filter(CommunityResource.id == res_id).first()
        if existing_res is not None:
            continue
        slug_owner = db.query(CommunityResource.id).filter(CommunityResource.slug == res_data["slug"]).first()
        if slug_owner is not None:
            logger.warning(
                "Skipping starter community resource '%s': slug '%s' is already used by resource '%s'.",
                res_id,
                res_data["slug"],
                slug_owner[0],
            )
            continue

        linked_sim = res_data.get("linked_simulation_id")
        if linked_sim and linked_sim not in sim_ids:
            linked_sim = None

        linked_exam = res_data.get("linked_exam_id")
        if linked_exam and linked_exam not in exam_ids:
            linked_exam = None

        res_author = res_data["author_id"] if res_data["author_id"] in valid_user_ids else None
        ts = now - timedelta(hours=(len(STARTER_RESOURCES) - idx) * 6)
        db.add(
            CommunityResource(
                id=res_id,
                slug=res_data["slug"],
                title=res_data["title"],
                description=res_data["description"],
                resource_kind=res_data["resource_kind"],
                subject_id=res_data["subject_id"],
                grade=res_data["grade"],
                book_series=res_data["book_series"],
                chapter=res_data["chapter"],
                difficulty=res_data["difficulty"],
                tags_json=res_data["tags_json"],
                author_id=res_author,
                author_name=res_data["author_name"],
                author_role=res_data["author_role"],
                linked_exam_id=linked_exam,
                linked_simulation_id=linked_sim,
                content_markdown=res_data["content_markdown"],
                avg_rating=0.0,
                rating_count=0,
                saves_count=res_data["saves_count"],
                remix_count=res_data["remix_count"],
                is_published=True,
                created_at=ts,
                updated_at=ts,
            )
        )
        newly_created_resource_ids.add(res_id)
    db.flush()

    # 4. Starter Ratings (only for newly created starter resources and valid starter users)
    for rat in STARTER_RATINGS:
        if rat["user_id"] not in valid_user_ids:
            continue
        if rat["resource_id"] not in newly_created_resource_ids:
            continue
        if db.query(CommunityRating).filter(CommunityRating.id == rat["id"]).first() is None:
            existing_pair = (
                db.query(CommunityRating)
                .filter(
                    CommunityRating.resource_id == rat["resource_id"],
                    CommunityRating.user_id == rat["user_id"],
                )
                .first()
            )
            if existing_pair is None:
                db.add(CommunityRating(**rat))
    db.flush()

    # Sync rating_count and avg_rating strictly from persisted CommunityRating rows
    for res_id in newly_created_resource_ids:
        count_val, avg_val = (
            db.query(func.count(CommunityRating.id), func.avg(CommunityRating.stars))
            .filter(CommunityRating.resource_id == res_id)
            .one()
        )
        res_row = db.query(CommunityResource).filter(CommunityResource.id == res_id).first()
        if res_row is not None:
            res_row.rating_count = int(count_val or 0)
            res_row.avg_rating = round(float(avg_val), 2) if count_val else 0.0

    # 5. Starter Comments (only for newly created starter resources to avoid resurrecting deleted comments)
    for com in STARTER_COMMENTS:
        if com["resource_id"] not in newly_created_resource_ids:
            continue
        if db.query(CommunityComment).filter(CommunityComment.id == com["id"]).first() is None:
            com_data = dict(com)
            if com_data.get("user_id") and com_data["user_id"] not in valid_user_ids:
                com_data["user_id"] = None
            db.add(CommunityComment(**com_data))

    if commit:
        db.commit()
    else:
        db.flush()
