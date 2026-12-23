"""GDPT 2018 Toán học mock exams (Grades 10, 11, 12)."""

MATH_EXAMS = [
    # =========================================================================
    # 1. TOÁN 12 — ĐỀ THI THỬ TỐT NGHIỆP THPT 2026 (CHUẨN GDPT 2018)
    # =========================================================================
    {
        "id": "exam-math-12-thptqg-2026-01",
        "slug": "thptqg-toan-2026-de-01",
        "title": "Đề thi thử Tốt nghiệp THPT 2026 — Môn Toán (Đề số 01)",
        "description": (
            "Đề thi thử chuẩn cấu trúc GDPT 2018 gồm đủ 3 phần: Trắc nghiệm 4 lựa chọn (12 câu), "
            "Đúng/Sai 4 ý a-b-c-d (4 câu) và Trả lời ngắn (6 câu), bao phủ Khảo sát hàm số, "
            "Nguyên hàm – Tích phân, Oxyz và Thống kê – Xác suất có điều kiện."
        ),
        "subject_id": "math",
        "grade": 12,
        "exam_type": "thptqg",
        "duration_minutes": 90,
        "total_points": 10.0,
        "is_published": True,
        "questions": [
            # --- PHẦN I: TRẮC NGHIỆM 4 LỰA CHỌN (12 câu x 0.25 = 3.0đ) ---
            {
                "id": "m12-01-q01",
                "sort_order": 1,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương I: Ứng dụng đạo hàm để khảo sát và vẽ đồ thị hàm số",
                "difficulty": "easy",
                "prompt_markdown": "Cho hàm số $y = x^3 - 3x + 2$. Hàm số đã cho nghịch biến trên khoảng nào dưới đây?",
                "options_json": [
                    "$(-\\infty; -1)$",
                    "$(-1; 1)$",
                    "$(1; +\\infty)$",
                    "$(-\\infty; +\\infty)$",
                ],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": (
                    "Ta có $y' = 3x^2 - 3$. Giải $y' < 0 \\iff 3(x^2 - 1) < 0 \\iff -1 < x < 1$. "
                    "Vậy hàm số nghịch biến trên khoảng $(-1; 1)$."
                ),
                "lab_lesson_id": "math-12-cubic-function",
                "lab_sim_type": "cubic_func",
                "lab_preset_json": {"a": 1, "b": 0, "c": -3, "d": 2, "x0": 0.0},
            },
            {
                "id": "m12-01-q02",
                "sort_order": 2,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương I: Ứng dụng đạo hàm để khảo sát và vẽ đồ thị hàm số",
                "difficulty": "easy",
                "prompt_markdown": "Giá trị cực tiểu của hàm số $y = x^3 - 3x^2 + 5$ bằng bao nhiêu?",
                "options_json": ["$1$", "$5$", "$0$", "$2$"],
                "correct_answer_json": {"index": 0},
                "points": 0.25,
                "explanation_markdown": (
                    "Đạo hàm $y' = 3x^2 - 6x = 0 \\iff x = 0$ hoặc $x = 2$. "
                    "Vì $a = 1 > 0$, hàm số đạt cực đại tại $x = 0$ ($y_{\\text{CĐ}} = 5$) và đạt cực tiểu tại $x = 2$ "
                    "với $y_{\\text{CT}} = 2^3 - 3\\cdot 2^2 + 5 = 1$."
                ),
                "lab_lesson_id": "math-12-cubic-function",
                "lab_sim_type": "cubic_func",
                "lab_preset_json": {"a": 1, "b": -3, "c": 0, "d": 5, "x0": 2.0},
            },
            {
                "id": "m12-01-q03",
                "sort_order": 3,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương I: Ứng dụng đạo hàm để khảo sát và vẽ đồ thị hàm số",
                "difficulty": "easy",
                "prompt_markdown": "Tâm đối xứng của đồ thị hàm số $y = \\frac{2x - 1}{x + 1}$ có tọa độ là:",
                "options_json": ["$(1; 2)$", "$(-1; -2)$", "$(-1; 2)$", "$(2; -1)$"],
                "correct_answer_json": {"index": 2},
                "points": 0.25,
                "explanation_markdown": (
                    "Đồ thị hàm phân thức $y = \\frac{2x - 1}{x + 1}$ có tiệm cận đứng $x = -1$ và tiệm cận ngang $y = 2$. "
                    "Tâm đối xứng là giao điểm $I(-1; 2)$ của hai đường tiệm cận."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "m12-01-q04",
                "sort_order": 4,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương I: Ứng dụng đạo hàm để khảo sát và vẽ đồ thị hàm số",
                "difficulty": "medium",
                "prompt_markdown": "Giá trị lớn nhất của hàm số $f(x) = x^3 - 3x^2 - 9x + 1$ trên đoạn $[-2; 4]$ là:",
                "options_json": ["$-1$", "$-26$", "$1$", "$6$"],
                "correct_answer_json": {"index": 3},
                "points": 0.25,
                "explanation_markdown": (
                    "$f'(x) = 3x^2 - 6x - 9 = 0 \\iff x = -1 \\in [-2; 4]$ hoặc $x = 3 \\in [-2; 4]$. "
                    "Tính $f(-2) = -1$, $f(-1) = 6$, $f(3) = -26$, $f(4) = -19$. "
                    "Do đó $\\max_{[-2; 4]} f(x) = 6$."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "m12-01-q05",
                "sort_order": 5,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương II: Nguyên hàm và Tích phân",
                "difficulty": "easy",
                "prompt_markdown": "Họ tất cả các nguyên hàm của hàm số $f(x) = 3x^2 + e^x$ trên $\\mathbb{R}$ là:",
                "options_json": [
                    "$x^3 + e^x + C$",
                    "$6x + e^x + C$",
                    "$\\frac{x^3}{3} + e^x + C$",
                    "$3x^3 + e^x + C$",
                ],
                "correct_answer_json": {"index": 0},
                "points": 0.25,
                "explanation_markdown": "Áp dụng công thức nguyên hàm cơ bản: $\\int (3x^2 + e^x)\\,dx = x^3 + e^x + C$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "m12-01-q06",
                "sort_order": 6,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương II: Nguyên hàm và Tích phân",
                "difficulty": "easy",
                "prompt_markdown": "Giá trị của tích phân $I = \\int_0^2 (2x + 1)\\,dx$ bằng:",
                "options_json": ["$4$", "$5$", "$6$", "$8$"],
                "correct_answer_json": {"index": 2},
                "points": 0.25,
                "explanation_markdown": "$I = \\left.(x^2 + x)\\right|_0^2 = (4 + 2) - 0 = 6$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "m12-01-q07",
                "sort_order": 7,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương II: Nguyên hàm và Tích phân",
                "difficulty": "medium",
                "prompt_markdown": "Diện tích hình phẳng giới hạn bởi đồ thị hàm số $y = x^2$, trục hoành và hai đường thẳng $x = 0, x = 3$ là:",
                "options_json": ["$3$", "$9$", "$\\frac{9}{2}$", "$27$"],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "Vì $x^2 \\ge 0$ trên $[0; 3]$ nên $S = \\int_0^3 x^2\\,dx = \\left.\\frac{x^3}{3}\\right|_0^3 = 9$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "m12-01-q08",
                "sort_order": 8,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương III: Phương pháp tọa độ trong không gian (Oxyz)",
                "difficulty": "easy",
                "prompt_markdown": "Trong không gian $Oxyz$, cho $\\vec{u} = (1; -2; 3)$ và $\\vec{v} = (2; 1; -1)$. Tích vô hướng $\\vec{u} \\cdot \\vec{v}$ bằng:",
                "options_json": ["$-3$", "$3$", "$1$", "$-1$"],
                "correct_answer_json": {"index": 0},
                "points": 0.25,
                "explanation_markdown": "$\\vec{u} \\cdot \\vec{v} = 1\\cdot 2 + (-2)\\cdot 1 + 3\\cdot (-1) = 2 - 2 - 3 = -3$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "m12-01-q09",
                "sort_order": 9,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương III: Phương pháp tọa độ trong không gian (Oxyz)",
                "difficulty": "easy",
                "prompt_markdown": "Trong không gian $Oxyz$, mặt phẳng $(P): 2x - y + 3z - 5 = 0$ có một vectơ pháp tuyến là:",
                "options_json": [
                    "$\\vec{n}_1 = (2; 1; 3)$",
                    "$\\vec{n}_2 = (2; -1; -5)$",
                    "$\\vec{n}_3 = (-1; 3; -5)$",
                    "$\\vec{n}_4 = (2; -1; 3)$",
                ],
                "correct_answer_json": {"index": 3},
                "points": 0.25,
                "explanation_markdown": "Mặt phẳng $Ax + By + Cz + D = 0$ nhận $\\vec{n} = (A; B; C) = (2; -1; 3)$ làm vectơ pháp tuyến.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "m12-01-q10",
                "sort_order": 10,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương III: Phương pháp tọa độ trong không gian (Oxyz)",
                "difficulty": "easy",
                "prompt_markdown": "Trong không gian $Oxyz$, mặt cầu $(S): (x - 1)^2 + (y + 2)^2 + (z - 3)^2 = 16$ có tâm $I$ và bán kính $R$ là:",
                "options_json": [
                    "$I(-1; 2; -3),\\; R = 4$",
                    "$I(1; -2; 3),\\; R = 4$",
                    "$I(1; -2; 3),\\; R = 16$",
                    "$I(-1; 2; -3),\\; R = 16$",
                ],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "Từ phương trình chính tắc $(x - a)^2 + (y - b)^2 + (z - c)^2 = R^2$, suy ra tâm $I(1; -2; 3)$ và bán kính $R = \\sqrt{16} = 4$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "m12-01-q11",
                "sort_order": 11,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương IV: Thống kê và Xác suất có điều kiện",
                "difficulty": "easy",
                "prompt_markdown": "Một mẫu số liệu ghép nhóm có đầu mút trái của nhóm đầu tiên là $10$ và đầu mút phải của nhóm cuối cùng là $50$ (cả hai nhóm đều có tần số khác $0$). Khoảng biến thiên của mẫu số liệu ghép nhóm đó bằng:",
                "options_json": ["$30$", "$60$", "$40$", "$20$"],
                "correct_answer_json": {"index": 2},
                "points": 0.25,
                "explanation_markdown": "Khoảng biến thiên $R = u_{k+1} - u_1 = 50 - 10 = 40$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "m12-01-q12",
                "sort_order": 12,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương IV: Thống kê và Xác suất có điều kiện",
                "difficulty": "medium",
                "prompt_markdown": "Cho hai biến cố $A$ và $B$ có $P(A) = 0{,}6$ và $P(B|A) = 0{,}5$. Xác suất của biến cố giao $P(A \\cap B)$ là:",
                "options_json": ["$0{,}1$", "$0{,}3$", "$0{,}8$", "$0{,}55$"],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "Theo công thức nhân xác suất: $P(A \\cap B) = P(A)\\cdot P(B|A) = 0{,}6 \\times 0{,}5 = 0{,}3$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            # --- PHẦN II: ĐÚNG / SAI 4 Ý (4 câu x 1.0 = 4.0đ) ---
            {
                "id": "m12-01-q13",
                "sort_order": 13,
                "question_type": "true_false",
                "part_number": 2,
                "chapter": "Chương I: Ứng dụng đạo hàm để khảo sát và vẽ đồ thị hàm số",
                "difficulty": "medium",
                "prompt_markdown": "Cho hàm số $y = f(x) = x^3 - 3x^2 + 2$ có đồ thị $(C)$. Xét tính đúng/sai của các khẳng định sau:",
                "options_json": [
                    "Đạo hàm của hàm số là $f'(x) = 3x^2 - 6x$.",
                    "Hàm số đồng biến trên khoảng $(0; 2)$.",
                    "Đồ thị $(C)$ nhận điểm $I(1; 0)$ làm tâm đối xứng.",
                    "Phương trình tiếp tuyến của $(C)$ tại điểm có hoành độ $x_0 = 1$ là $y = -3x + 3$.",
                ],
                "correct_answer_json": {"values": [True, False, True, True]},
                "points": 1.0,
                "explanation_markdown": (
                    "- **a) Đúng:** $f'(x) = 3x^2 - 6x$.\n"
                    "- **b) Sai:** Trên $(0; 2)$, $f'(x) = 3x(x - 2) < 0$ nên hàm số **nghịch biến** trên $(0; 2)$.\n"
                    "- **c) Đúng:** $f''(x) = 6x - 6 = 0 \\iff x = 1$, $f(1) = 0 \\implies I(1; 0)$ là tâm đối xứng.\n"
                    "- **d) Đúng:** $f'(1) = -3, f(1) = 0 \\implies y = -3(x - 1) + 0 = -3x + 3$."
                ),
                "lab_lesson_id": "math-12-cubic-function",
                "lab_sim_type": "cubic_func",
                "lab_preset_json": {"a": 1, "b": -3, "c": 0, "d": 2, "x0": 1.0},
            },
            {
                "id": "m12-01-q14",
                "sort_order": 14,
                "question_type": "true_false",
                "part_number": 2,
                "chapter": "Chương II: Nguyên hàm và Tích phân",
                "difficulty": "medium",
                "prompt_markdown": "Cho hai hàm số $f(x) = 4x^3 - 2x$ và $g(x) = x^2$ xác định trên $\\mathbb{R}$. Xét tính đúng/sai của các mệnh đề sau:",
                "options_json": [
                    "Mọi nguyên hàm của $f(x)$ đều có dạng $F(x) = x^4 - x^2 + C$ ($C \\in \\mathbb{R}$).",
                    "Giá trị tích phân $\\int_0^1 f(x)\\,dx = 0$.",
                    "Quay hình phẳng giới hạn bởi $y = g(x)$, $y = 0$, $x = 0$, $x = 1$ quanh trục $Ox$ thu được khối tròn xoay có thể tích $V = \\frac{\\pi}{5}$.",
                    "Giá trị trung bình của hàm số $g(x)$ trên đoạn $[0; 3]$ bằng $4$.",
                ],
                "correct_answer_json": {"values": [True, True, True, False]},
                "points": 1.0,
                "explanation_markdown": (
                    "- **a) Đúng:** $(x^4 - x^2 + C)' = 4x^3 - 2x$.\n"
                    "- **b) Đúng:** $\\int_0^1 (4x^3 - 2x)\\,dx = \\left.(x^4 - x^2)\\right|_0^1 = (1 - 1) - 0 = 0$.\n"
                    "- **c) Đúng:** $V = \\pi \\int_0^1 (x^2)^2\\,dx = \\pi \\left.\\frac{x^5}{5}\\right|_0^1 = \\frac{\\pi}{5}$.\n"
                    "- **d) Sai:** Giá trị trung bình là $\\frac{1}{3 - 0}\\int_0^3 x^2\\,dx = \\frac{1}{3}\\cdot 9 = 3 \\neq 4$."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "m12-01-q15",
                "sort_order": 15,
                "question_type": "true_false",
                "part_number": 2,
                "chapter": "Chương III: Phương pháp tọa độ trong không gian (Oxyz)",
                "difficulty": "hard",
                "prompt_markdown": "Trong không gian $Oxyz$, cho hai điểm $A(1; 0; 2)$, $B(3; 2; 0)$ và mặt phẳng $(P): x + 2y - 2z + 3 = 0$.",
                "options_json": [
                    "Trung điểm của đoạn thẳng $AB$ là $M(2; 1; 1)$.",
                    "Độ dài đoạn thẳng $AB$ bằng $2\\sqrt{3}$.",
                    "Khoảng cách từ điểm $A$ đến mặt phẳng $(P)$ bằng $1$.",
                    "Đường thẳng $AB$ nhận $\\vec{u} = (1; 1; -1)$ làm một vectơ chỉ phương.",
                ],
                "correct_answer_json": {"values": [True, True, False, True]},
                "points": 1.0,
                "explanation_markdown": (
                    "- **a) Đúng:** $M\\left(\\frac{1+3}{2}; \\frac{0+2}{2}; \\frac{2+0}{2}\\right) = (2; 1; 1)$.\n"
                    "- **b) Đúng:** $\\overrightarrow{AB} = (2; 2; -2) \\implies AB = \\sqrt{4 + 4 + 4} = 2\\sqrt{3}$.\n"
                    "- **c) Sai:** $d(A, (P)) = \\frac{|1 + 2(0) - 2(2) + 3|}{\\sqrt{1^2 + 2^2 + (-2)^2}} = \\frac{0}{3} = 0$ (điểm $A$ nằm trên $(P)$).\n"
                    "- **d) Đúng:** $\\overrightarrow{AB} = (2; 2; -2) = 2(1; 1; -1)$, nên $\\vec{u} = (1; 1; -1)$ là một VTCP."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "m12-01-q16",
                "sort_order": 16,
                "question_type": "true_false",
                "part_number": 2,
                "chapter": "Chương IV: Thống kê và Xác suất có điều kiện",
                "difficulty": "medium",
                "prompt_markdown": "Một hộp kín chứa $6$ viên bi xanh và $4$ viên bi đỏ có cùng kích thước và khối lượng. Lấy ngẫu nhiên lần lượt từng viên bi (không hoàn lại) $2$ lần.",
                "options_json": [
                    "Xác suất để viên bi lấy ra lần thứ nhất có màu xanh bằng $0{,}6$.",
                    "Biết lần thứ nhất lấy được bi xanh, xác suất lần thứ hai lấy được bi đỏ bằng $\\frac{4}{9}$.",
                    "Xác suất để cả hai viên bi lấy ra đều có màu đỏ bằng $\\frac{2}{15}$.",
                    "Xác suất để hai viên bi lấy ra khác màu nhau bằng $\\frac{7}{15}$.",
                ],
                "correct_answer_json": {"values": [True, True, True, False]},
                "points": 1.0,
                "explanation_markdown": (
                    "- **a) Đúng:** $P(X_1) = \\frac{6}{10} = 0{,}6$.\n"
                    "- **b) Đúng:** Còn lại $9$ viên gồm $5$ xanh, $4$ đỏ nên $P(Đ_2 | X_1) = \\frac{4}{9}$.\n"
                    "- **c) Đúng:** $P(Đ_1 \\cap Đ_2) = \\frac{4}{10} \\cdot \\frac{3}{9} = \\frac{12}{90} = \\frac{2}{15}$.\n"
                    "- **d) Sai:** $P(\\text{khác màu}) = \\frac{6}{10}\\cdot\\frac{4}{9} + \\frac{4}{10}\\cdot\\frac{6}{9} = \\frac{48}{90} = \\frac{8}{15}$."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            # --- PHẦN III: TRẢ LỜI NGẮN (6 câu x 0.50 = 3.0đ) ---
            {
                "id": "m12-01-q17",
                "sort_order": 17,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương I: Ứng dụng đạo hàm để khảo sát và vẽ đồ thị hàm số",
                "difficulty": "medium",
                "prompt_markdown": "Cho hàm số $y = x^3 - 3x^2 - 9x + 5$. Tính hiệu giữa giá trị cực đại và giá trị cực tiểu của hàm số đã cho ($y_{\\text{CĐ}} - y_{\\text{CT}}$).",
                "options_json": {"unit": "", "placeholder": "Nhập số nguyên (VD: 32)"},
                "correct_answer_json": {
                    "accepted": ["32", "32.0", "32,0"],
                    "numeric_value": 32.0,
                    "tolerance": 0.01,
                },
                "points": 0.5,
                "explanation_markdown": (
                    "Ta có $y' = 3x^2 - 6x - 9 = 0 \\iff x = -1$ hoặc $x = 3$. "
                    "Tại $x = -1$: $y_{\\text{CĐ}} = (-1)^3 - 3(-1)^2 - 9(-1) + 5 = 10$. "
                    "Tại $x = 3$: $y_{\\text{CT}} = 3^3 - 3\\cdot 3^2 - 9\\cdot 3 + 5 = -22$. "
                    "Suy ra $y_{\\text{CĐ}} - y_{\\text{CT}} = 10 - (-22) = 32$."
                ),
                "lab_lesson_id": "math-12-cubic-function",
                "lab_sim_type": "cubic_func",
                "lab_preset_json": {"a": 1, "b": -3, "c": -9, "d": 5, "x0": 3.0},
            },
            {
                "id": "m12-01-q18",
                "sort_order": 18,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương II: Nguyên hàm và Tích phân",
                "difficulty": "medium",
                "prompt_markdown": "Tính giá trị của tích phân $I = \\int_1^3 (3x^2 - 4x + 5)\\,dx$.",
                "options_json": {"unit": "", "placeholder": "Nhập kết quả (VD: 20)"},
                "correct_answer_json": {
                    "accepted": ["20", "20.0", "20,0"],
                    "numeric_value": 20.0,
                    "tolerance": 0.01,
                },
                "points": 0.5,
                "explanation_markdown": (
                    "$I = \\left.(x^3 - 2x^2 + 5x)\\right|_1^3 = (27 - 18 + 15) - (1 - 2 + 5) = 24 - 4 = 20$."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "m12-01-q19",
                "sort_order": 19,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương III: Phương pháp tọa độ trong không gian (Oxyz)",
                "difficulty": "medium",
                "prompt_markdown": "Trong không gian $Oxyz$, tính khoảng cách từ điểm $M(4; 2; 1)$ đến mặt phẳng $(P): 3x + 4y - 2 = 0$.",
                "options_json": {"unit": "", "placeholder": "Nhập số thập phân (VD: 3,6)"},
                "correct_answer_json": {
                    "accepted": ["3,6", "3.6"],
                    "numeric_value": 3.6,
                    "tolerance": 0.01,
                },
                "points": 0.5,
                "explanation_markdown": (
                    "$d(M, (P)) = \\frac{|3\\cdot 4 + 4\\cdot 2 + 0\\cdot 1 - 2|}{\\sqrt{3^2 + 4^2 + 0^2}} = \\frac{|12 + 8 - 2|}{5} = \\frac{18}{5} = 3{,}6$."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "m12-01-q20",
                "sort_order": 20,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương IV: Thống kê và Xác suất có điều kiện",
                "difficulty": "hard",
                "prompt_markdown": (
                    "Một nhà máy có hai dây chuyền $A$ và $B$. Dây chuyền $A$ sản xuất $60\\%$ sản lượng với tỉ lệ phế phẩm $2\\%$; "
                    "dây chuyền $B$ sản xuất $40\\%$ sản lượng với tỉ lệ phế phẩm $3\\%$. Lấy ngẫu nhiên một sản phẩm từ kho thì thấy nó là phế phẩm. "
                    "Tính xác suất sản phẩm đó do dây chuyền $A$ sản xuất."
                ),
                "options_json": {"unit": "", "placeholder": "Nhập xác suất (VD: 0,5)"},
                "correct_answer_json": {
                    "accepted": ["0,5", "0.5", "0.50", "0,50"],
                    "numeric_value": 0.5,
                    "tolerance": 0.01,
                },
                "points": 0.5,
                "explanation_markdown": (
                    "Gọi $D$ là biến cố lấy được phế phẩm. Theo công thức xác suất toàn phần:\n"
                    "$P(D) = P(A)P(D|A) + P(B)P(D|B) = 0{,}6 \\cdot 0{,}02 + 0{,}4 \\cdot 0{,}03 = 0{,}024$.\n"
                    "Theo công thức Bayes: $P(A|D) = \\frac{0{,}6 \\cdot 0{,}02}{0{,}024} = \\frac{0{,}012}{0{,}024} = 0{,}5$."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "m12-01-q21",
                "sort_order": 21,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương II: Nguyên hàm và Tích phân",
                "difficulty": "medium",
                "prompt_markdown": (
                    "Cho hình phẳng $(H)$ giới hạn bởi đồ thị hàm số $y = \\sqrt{x}$, trục hoành và hai đường thẳng $x = 0, x = 4$. "
                    "Khi quay $(H)$ quanh trục $Ox$ thu được khối tròn xoay có thể tích $V = k\\pi$. Tìm giá trị của $k$."
                ),
                "options_json": {"unit": "π", "placeholder": "VD: 8"},
                "correct_answer_json": {
                    "accepted": ["8", "8.0", "8,0"],
                    "numeric_value": 8.0,
                    "tolerance": 0.01,
                },
                "points": 0.5,
                "explanation_markdown": (
                    "$V = \\pi \\int_0^4 (\\sqrt{x})^2\\,dx = \\pi \\int_0^4 x\\,dx = \\pi \\left.\\frac{x^2}{2}\\right|_0^4 = 8\\pi \\implies k = 8$."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "m12-01-q22",
                "sort_order": 22,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương III: Phương pháp tọa độ trong không gian (Oxyz)",
                "difficulty": "medium",
                "prompt_markdown": (
                    "Trong không gian $Oxyz$, cho mặt cầu $(S): x^2 + y^2 + z^2 - 2x + 4y - 6z - 11 = 0$. "
                    "Tính bán kính $R$ của mặt cầu $(S)$."
                ),
                "options_json": {"unit": "", "placeholder": "VD: 5"},
                "correct_answer_json": {
                    "accepted": ["5", "5.0", "5,0"],
                    "numeric_value": 5.0,
                    "tolerance": 0.01,
                },
                "points": 0.5,
                "explanation_markdown": (
                    "Mặt cầu có tâm $I(1; -2; 3)$ và $d = -11$. "
                    "Bán kính $R = \\sqrt{1^2 + (-2)^2 + 3^2 - (-11)} = \\sqrt{1 + 4 + 9 + 11} = \\sqrt{25} = 5$."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
        ],
    },
    # =========================================================================
    # 2. TOÁN 11 — ĐỀ ÔN TẬP TỔNG HỢP CUỐI NĂM (CHUẨN GDPT 2018)
    # =========================================================================
    {
        "id": "exam-math-11-final-2026-01",
        "slug": "toan-11-thi-thu-tong-hop-01",
        "title": "Đề thi tổng hợp Toán 11 — Lượng giác, Mũ-Logarit & Hình học 3D",
        "description": (
            "Đề kiểm tra tổng hợp kiến thức Toán 11 GDPT 2018: Phương trình lượng giác, "
            "Cấp số cộng/nhân, Giới hạn – Đạo hàm, Mũ – Lôgarit và Quan hệ vuông góc trong không gian (có Lab 3D)."
        ),
        "subject_id": "math",
        "grade": 11,
        "exam_type": "final",
        "duration_minutes": 60,
        "total_points": 10.0,
        "is_published": True,
        "questions": [
            # --- PHẦN I: TRẮC NGHIỆM (12 câu x 0.25 = 3.0đ) ---
            {
                "id": "m11-01-q01",
                "sort_order": 1,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương I: Hàm số lượng giác và Phương trình lượng giác",
                "difficulty": "easy",
                "prompt_markdown": "Chu kì tuần hoàn của hàm số $y = \\sin(2x)$ là:",
                "options_json": ["$2\\pi$", "$\\pi$", "$\\frac{\\pi}{2}$", "$4\\pi$"],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "Hàm số $y = \\sin(ax + b)$ có chu kì $T = \\frac{2\\pi}{|a|} = \\frac{2\\pi}{2} = \\pi$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "m11-01-q02",
                "sort_order": 2,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương I: Hàm số lượng giác và Phương trình lượng giác",
                "difficulty": "easy",
                "prompt_markdown": "Tất cả các nghiệm của phương trình $\\cos x = 0$ là:",
                "options_json": [
                    "$x = k\\pi \\; (k \\in \\mathbb{Z})$",
                    "$x = k2\\pi \\; (k \\in \\mathbb{Z})$",
                    "$x = \\frac{\\pi}{2} + k\\pi \\; (k \\in \\mathbb{Z})$",
                    "$x = \\frac{\\pi}{2} + k2\\pi \\; (k \\in \\mathbb{Z})$",
                ],
                "correct_answer_json": {"index": 2},
                "points": 0.25,
                "explanation_markdown": "$\\cos x = 0 \\iff x = \\frac{\\pi}{2} + k\\pi$ với $k \\in \\mathbb{Z}$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "m11-01-q03",
                "sort_order": 3,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương II: Dãy số, Cấp số cộng và Cấp số nhân",
                "difficulty": "easy",
                "prompt_markdown": "Cho cấp số cộng $(u_n)$ có $u_1 = 3$ và công sai $d = 4$. Số hạng $u_5$ bằng:",
                "options_json": ["$15$", "$19$", "$23$", "$12$"],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "$u_5 = u_1 + 4d = 3 + 4\\cdot 4 = 19$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "m11-01-q04",
                "sort_order": 4,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương II: Dãy số, Cấp số cộng và Cấp số nhân",
                "difficulty": "easy",
                "prompt_markdown": "Cho cấp số nhân $(v_n)$ có $v_1 = 2$ và công bội $q = 3$. Tổng $4$ số hạng đầu $S_4$ bằng:",
                "options_json": ["$80$", "$54$", "$78$", "$26$"],
                "correct_answer_json": {"index": 0},
                "points": 0.25,
                "explanation_markdown": "$S_4 = v_1 \\cdot \\frac{q^4 - 1}{q - 1} = 2 \\cdot \\frac{81 - 1}{3 - 1} = 80$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "m11-01-q05",
                "sort_order": 5,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương III: Giới hạn, Hàm số liên tục & Đạo hàm",
                "difficulty": "easy",
                "prompt_markdown": "Giới hạn $\\lim_{n \\to +\\infty} \\frac{3n + 1}{n + 2}$ bằng:",
                "options_json": ["$\\frac{1}{2}$", "$1$", "$3$", "$0$"],
                "correct_answer_json": {"index": 2},
                "points": 0.25,
                "explanation_markdown": "Chia tử và mẫu cho $n$: $\\lim_{n\\to+\\infty}\\frac{3 + 1/n}{1 + 2/n} = 3$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "m11-01-q06",
                "sort_order": 6,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương III: Giới hạn, Hàm số liên tục & Đạo hàm",
                "difficulty": "medium",
                "prompt_markdown": "Hệ số góc tiếp tuyến của đồ thị hàm số $y = x^3 - 2x + 1$ tại điểm có hoành độ $x_0 = 2$ là:",
                "options_json": ["$10$", "$5$", "$12$", "$4$"],
                "correct_answer_json": {"index": 0},
                "points": 0.25,
                "explanation_markdown": "Ta có $y' = 3x^2 - 2$. Hệ số góc tại $x_0 = 2$ là $y'(2) = 3(2)^2 - 2 = 10$.",
                "lab_lesson_id": "math-11-cd-3",
                "lab_sim_type": "cubic_func",
                "lab_preset_json": {"a": 1, "b": 0, "c": -2, "d": 1, "x0": 2.0},
            },
            {
                "id": "m11-01-q07",
                "sort_order": 7,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương IV: Hàm số mũ và Hàm số lôgarit",
                "difficulty": "easy",
                "prompt_markdown": "Với $a > 0, a \\neq 1$, giá trị của $\\log_a(a^3 \\sqrt{a})$ bằng:",
                "options_json": ["$\\frac{3}{2}$", "$\\frac{5}{2}$", "$\\frac{7}{2}$", "$4$"],
                "correct_answer_json": {"index": 2},
                "points": 0.25,
                "explanation_markdown": "$a^3\\sqrt{a} = a^{3 + 1/2} = a^{7/2} \\implies \\log_a(a^{7/2}) = \\frac{7}{2}$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "m11-01-q08",
                "sort_order": 8,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương IV: Hàm số mũ và Hàm số lôgarit",
                "difficulty": "medium",
                "prompt_markdown": "Nghiệm của phương trình $2^{3x - 1} = 32$ là:",
                "options_json": ["$x = 1$", "$x = 2$", "$x = 3$", "$x = \\frac{5}{3}$"],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "$2^{3x-1} = 2^5 \\iff 3x - 1 = 5 \\iff x = 2$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "m11-01-q09",
                "sort_order": 9,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương IV: Hàm số mũ và Hàm số lôgarit",
                "difficulty": "medium",
                "prompt_markdown": "Tập nghiệm của bất phương trình $\\log_2(x - 1) < 3$ là:",
                "options_json": ["$(-\\infty; 9)$", "$(1; 9)$", "$(1; 7)$", "$(0; 9)$"],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "Điều kiện $x > 1$. Bất phương trình $\\iff x - 1 < 2^3 = 8 \\iff x < 9$. Vậy $x \\in (1; 9)$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "m11-01-q10",
                "sort_order": 10,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương V: Hình học không gian (Song song & Vuông góc)",
                "difficulty": "easy",
                "prompt_markdown": "Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình vuông và $SA \\perp (ABCD)$. Khẳng định nào sau đây **đúng**?",
                "options_json": [
                    "$BD \\perp (SAC)$",
                    "$AC \\perp (SAB)$",
                    "$BC \\perp (SAC)$",
                    "$CD \\perp (SAB)$",
                ],
                "correct_answer_json": {"index": 0},
                "points": 0.25,
                "explanation_markdown": (
                    "Trong hình vuông $ABCD$, $BD \\perp AC$. Mặt khác $SA \\perp (ABCD) \\implies SA \\perp BD$. "
                    "Do đó $BD \\perp (SAC)$."
                ),
                "lab_lesson_id": "math-11-geometry-3d",
                "lab_sim_type": "geometry_3d",
                "lab_preset_json": {
                    "problemText": "Cho hình chóp S.ABCD có đáy ABCD là hình vuông cạnh a, SA vuông góc với (ABCD) và SA = a*sqrt(2)."
                },
            },
            {
                "id": "m11-01-q11",
                "sort_order": 11,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương V: Hình học không gian (Song song & Vuông góc)",
                "difficulty": "medium",
                "prompt_markdown": "Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình vuông cạnh $a$, $SA \\perp (ABCD)$ và $SA = a$. Góc giữa đường thẳng $SC$ và mặt phẳng $(ABCD)$ bằng:",
                "options_json": [
                    "$30^\\circ$",
                    "$45^\\circ$",
                    "$60^\\circ$",
                    "$\\arctan\\left(\\frac{1}{\\sqrt{2}}\\right)$",
                ],
                "correct_answer_json": {"index": 3},
                "points": 0.25,
                "explanation_markdown": (
                    "Hình chiếu của $SC$ lên $(ABCD)$ là $AC = a\\sqrt{2}$. "
                    "Trong tam giác vuông $SAC$, $\\tan(\\widehat{SCA}) = \\frac{SA}{AC} = \\frac{a}{a\\sqrt{2}} = \\frac{1}{\\sqrt{2}}$."
                ),
                "lab_lesson_id": "math-11-geometry-3d",
                "lab_sim_type": "geometry_3d",
                "lab_preset_json": {
                    "problemText": "Cho hình chóp S.ABCD có đáy ABCD là hình vuông cạnh a, SA vuông góc với (ABCD) và SA = a."
                },
            },
            {
                "id": "m11-01-q12",
                "sort_order": 12,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương V: Hình học không gian (Song song & Vuông góc)",
                "difficulty": "medium",
                "prompt_markdown": "Thể tích của khối chóp có diện tích đáy $B = 12\\text{ cm}^2$ và chiều cao $h = 5\\text{ cm}$ bằng:",
                "options_json": ["$60\\text{ cm}^3$", "$30\\text{ cm}^3$", "$20\\text{ cm}^3$", "$15\\text{ cm}^3$"],
                "correct_answer_json": {"index": 2},
                "points": 0.25,
                "explanation_markdown": "$V = \\frac{1}{3} B h = \\frac{1}{3} \\cdot 12 \\cdot 5 = 20\\text{ cm}^3$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            # --- PHẦN II: ĐÚNG / SAI (4 câu x 1.0 = 4.0đ) ---
            {
                "id": "m11-01-q13",
                "sort_order": 13,
                "question_type": "true_false",
                "part_number": 2,
                "chapter": "Chương V: Hình học không gian (Song song & Vuông góc)",
                "difficulty": "hard",
                "prompt_markdown": (
                    "Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình vuông cạnh $a = 3$, $SA \\perp (ABCD)$ và $SA = 3\\sqrt{2}$. "
                    "Gọi $M$ là trung điểm của $SC$."
                ),
                "options_json": [
                    "Đường thẳng $BC$ vuông góc với mặt phẳng $(SAB)$.",
                    "Thiết diện của hình chóp cắt bởi mặt phẳng $(ABM)$ là một hình thang vuông.",
                    "Khoảng cách từ $A$ đến mặt phẳng $(SBC)$ bằng $\\sqrt{6}$.",
                    "Thể tích khối chóp $S.ABCD$ bằng $9\\sqrt{2}$.",
                ],
                "correct_answer_json": {"values": [True, True, True, True]},
                "points": 1.0,
                "explanation_markdown": (
                    "- **a) Đúng:** $BC \\perp AB$ và $BC \\perp SA \\implies BC \\perp (SAB)$.\n"
                    "- **b) Đúng:** Vì $AB \\parallel CD$ nên $(ABM) \\cap (SCD) = MN \\parallel CD$ ($N$ là trung điểm $SD$). Tứ giác $ABMN$ có $MN \\parallel AB$ và $AB \\perp (SAD) \\implies AB \\perp AN$, nên là hình thang vuông.\n"
                    "- **c) Đúng:** $\\frac{1}{d^2} = \\frac{1}{SA^2} + \\frac{1}{AB^2} = \\frac{1}{18} + \\frac{1}{9} = \\frac{1}{6} \\implies d = \\sqrt{6}$.\n"
                    "- **d) Đúng:** $V = \\frac{1}{3} a^2 \\cdot SA = \\frac{1}{3} \\cdot 9 \\cdot 3\\sqrt{2} = 9\\sqrt{2}$."
                ),
                "lab_lesson_id": "math-11-geometry-3d",
                "lab_sim_type": "geometry_3d",
                "lab_preset_json": {
                    "problemText": "Cho hình chóp S.ABCD có đáy ABCD là hình vuông cạnh a, SA vuông góc với (ABCD) và SA = a*sqrt(2). Gọi M là trung điểm của SC. Dựng thiết diện của hình chóp cắt bởi mặt phẳng (ABM) và tính khoảng cách từ A đến (SBC)."
                },
            },
            {
                "id": "m11-01-q14",
                "sort_order": 14,
                "question_type": "true_false",
                "part_number": 2,
                "chapter": "Chương II: Dãy số, Cấp số cộng và Cấp số nhân",
                "difficulty": "medium",
                "prompt_markdown": "Cho cấp số cộng $(u_n)$ biết $u_2 = 5$ và $u_6 = 17$.",
                "options_json": [
                    "Công sai của cấp số cộng là $d = 3$.",
                    "Số hạng đầu $u_1 = 2$.",
                    "Số hạng tổng quát $u_n = 3n - 1$.",
                    "Tổng $10$ số hạng đầu tiên $S_{10} = 150$.",
                ],
                "correct_answer_json": {"values": [True, True, True, False]},
                "points": 1.0,
                "explanation_markdown": (
                    "- **a) Đúng:** $u_6 - u_2 = 4d = 12 \\implies d = 3$.\n"
                    "- **b) Đúng:** $u_1 = u_2 - d = 5 - 3 = 2$.\n"
                    "- **c) Đúng:** $u_n = 2 + (n - 1)\\cdot 3 = 3n - 1$.\n"
                    "- **d) Sai:** $S_{10} = \\frac{10(u_1 + u_{10})}{2} = 5(2 + 29) = 155 \\neq 150$."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "m11-01-q15",
                "sort_order": 15,
                "question_type": "true_false",
                "part_number": 2,
                "chapter": "Chương IV: Hàm số mũ và Hàm số lôgarit",
                "difficulty": "medium",
                "prompt_markdown": "Xét hàm số $y = \\log_3(x^2 - 2x + 4)$.",
                "options_json": [
                    "Tập xác định của hàm số là $\\mathbb{R}$.",
                    "Đạo hàm của hàm số là $y' = \\frac{2x - 2}{(x^2 - 2x + 4)\\ln 3}$.",
                    "Giá trị nhỏ nhất của hàm số đạt tại $x = 1$ và bằng $1$.",
                    "Phương trình $y = 2$ có tổng các nghiệm bằng $1$.",
                ],
                "correct_answer_json": {"values": [True, True, True, False]},
                "points": 1.0,
                "explanation_markdown": (
                    "- **a) Đúng:** $x^2 - 2x + 4 = (x - 1)^2 + 3 \\ge 3 > 0\\; \\forall x \\in \\mathbb{R}$.\n"
                    "- **b) Đúng:** $(\\log_3 u)' = \\frac{u'}{u \\ln 3}$.\n"
                    "- **c) Đúng:** $x^2 - 2x + 4 \\ge 3$ tại $x=1$, nên $y \\ge \\log_3 3 = 1$.\n"
                    "- **d) Sai:** $y = 2 \\iff x^2 - 2x + 4 = 9 \\iff x^2 - 2x - 5 = 0$, tổng hai nghiệm theo Vi-ét là $x_1 + x_2 = 2 \\neq 1$."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "m11-01-q16",
                "sort_order": 16,
                "question_type": "true_false",
                "part_number": 2,
                "chapter": "Chương III: Giới hạn, Hàm số liên tục & Đạo hàm",
                "difficulty": "medium",
                "prompt_markdown": "Cho hàm số $y = f(x) = x^3 - 3x + 1$.",
                "options_json": [
                    "Giới hạn $\\lim_{x \\to 1} f(x) = -1$.",
                    "Hàm số liên tục tại mọi điểm thuộc $\\mathbb{R}$.",
                    "Tiếp tuyến của đồ thị tại điểm $M(0; 1)$ có phương trình $y = -3x + 1$.",
                    "Phương trình $f'(x) = 0$ vô nghiệm trên $\\mathbb{R}$.",
                ],
                "correct_answer_json": {"values": [True, True, True, False]},
                "points": 1.0,
                "explanation_markdown": (
                    "- **a) Đúng:** $f(1) = 1 - 3 + 1 = -1$.\n"
                    "- **b) Đúng:** Hàm đa thức liên tục trên $\\mathbb{R}$.\n"
                    "- **c) Đúng:** $f'(x) = 3x^2 - 3 \\implies f'(0) = -3$, nên tiếp tuyến tại $(0; 1)$ là $y = -3x + 1$.\n"
                    "- **d) Sai:** $f'(x) = 0 \\iff x = \\pm 1$ (có 2 nghiệm)."
                ),
                "lab_lesson_id": "math-11-cd-3",
                "lab_sim_type": "cubic_func",
                "lab_preset_json": {"a": 1, "b": 0, "c": -3, "d": 1, "x0": 0.0},
            },
            # --- PHẦN III: TRẢ LỜI NGẮN (4 câu x 0.75 = 3.0đ) ---
            {
                "id": "m11-01-q17",
                "sort_order": 17,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương I: Hàm số lượng giác và Phương trình lượng giác",
                "difficulty": "medium",
                "prompt_markdown": "Số nghiệm của phương trình $\\sin(2x) = \\frac{1}{2}$ trên đoạn $[0; 2\\pi]$ là bao nhiêu?",
                "options_json": {"unit": "nghiệm", "placeholder": "Nhập số nguyên (VD: 4)"},
                "correct_answer_json": {
                    "accepted": ["4", "4.0", "4,0"],
                    "numeric_value": 4.0,
                    "tolerance": 0.01,
                },
                "points": 0.75,
                "explanation_markdown": (
                    "Đặt $t = 2x \\in [0; 4\\pi]$. Trên mỗi chu kì dài $2\\pi$, phương trình $\\sin t = \\frac{1}{2}$ có $2$ nghiệm. "
                    "Trên $[0; 4\\pi]$ có $2$ chu kì nên có tất cả $4$ nghiệm."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "m11-01-q18",
                "sort_order": 18,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương III: Giới hạn, Hàm số liên tục & Đạo hàm",
                "difficulty": "medium",
                "prompt_markdown": "Tính giới hạn $L = \\lim_{x \\to 2} \\frac{x^2 - 4}{x - 2}$.",
                "options_json": {"unit": "", "placeholder": "Nhập số (VD: 4)"},
                "correct_answer_json": {
                    "accepted": ["4", "4.0", "4,0"],
                    "numeric_value": 4.0,
                    "tolerance": 0.01,
                },
                "points": 0.75,
                "explanation_markdown": "$\\lim_{x \\to 2} \\frac{(x - 2)(x + 2)}{x - 2} = \\lim_{x \\to 2} (x + 2) = 4$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "m11-01-q19",
                "sort_order": 19,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương IV: Hàm số mũ và Hàm số lôgarit",
                "difficulty": "medium",
                "prompt_markdown": (
                    "Một người gửi $100$ triệu đồng vào ngân hàng với lãi suất kép $6\\%/\\text{năm}$. "
                    "Sau $5$ năm, số tiền cả gốc lẫn lãi người đó nhận được là bao nhiêu triệu đồng (làm tròn đến hàng đơn vị)?"
                ),
                "options_json": {"unit": "triệu đồng", "placeholder": "VD: 134"},
                "correct_answer_json": {
                    "accepted": ["134", "134.0", "134,0"],
                    "numeric_value": 134.0,
                    "tolerance": 0.5,
                },
                "points": 0.75,
                "explanation_markdown": (
                    "$T = 100(1 + 0{,}06)^5 = 100 \\times 1{,}338225... \\approx 134$ triệu đồng."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "m11-01-q20",
                "sort_order": 20,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương V: Hình học không gian (Song song & Vuông góc)",
                "difficulty": "hard",
                "prompt_markdown": (
                    "Cho hình chóp tứ giác đều $S.ABCD$ có cạnh đáy $AB = 6\\text{ cm}$, chiều cao $SO = 4\\text{ cm}$. "
                    "Tính khoảng cách từ tâm $O$ của đáy đến mặt bên $(SBC)$ (đơn vị cm, kết quả viết dạng số thập phân)."
                ),
                "options_json": {"unit": "cm", "placeholder": "VD: 2.4"},
                "correct_answer_json": {
                    "accepted": ["2.4", "2,4"],
                    "numeric_value": 2.4,
                    "tolerance": 0.01,
                },
                "points": 0.75,
                "explanation_markdown": (
                    "Gọi $M$ là trung điểm $BC$. Ta có $OM = \\frac{AB}{2} = 3\\text{ cm}$, $SO = 4\\text{ cm}$, $SO \\perp OM$. "
                    "Trong $\\triangle SOM$ vuông tại $O$, đường cao $OH$ chính là $d(O, (SBC))$:\n"
                    "$\\frac{1}{OH^2} = \\frac{1}{SO^2} + \\frac{1}{OM^2} = \\frac{1}{16} + \\frac{1}{9} = \\frac{25}{144} \\implies OH = \\frac{12}{5} = 2{,}4\\text{ cm}$."
                ),
                "lab_lesson_id": "math-11-geometry-3d",
                "lab_sim_type": "geometry_3d",
                "lab_preset_json": {
                    "problemText": "Cho hình chóp đều S.ABCD có đáy hình vuông cạnh a, SO vuông góc với (ABCD), SO = a*sqrt(2)."
                },
            },
        ],
    },
    # =========================================================================
    # 3. TOÁN 10 — ĐỀ KIỂM TRA GIỮA KÌ II TỔNG HỢP (CHUẨN GDPT 2018)
    # =========================================================================
    {
        "id": "exam-math-10-midterm-2026-01",
        "slug": "toan-10-on-tap-tong-hop-01",
        "title": "Đề ôn tập tổng hợp Toán 10 — Hàm số bậc hai, Oxy & Tổ hợp",
        "description": (
            "Đề kiểm tra tổng hợp Toán 10 GDPT 2018: Mệnh đề – Tập hợp, Hàm số bậc hai, "
            "Hệ thức lượng tam giác & Vectơ, Tọa độ Oxy và Đại số tổ hợp."
        ),
        "subject_id": "math",
        "grade": 10,
        "exam_type": "midterm",
        "duration_minutes": 45,
        "total_points": 10.0,
        "is_published": True,
        "questions": [
            # --- PHẦN I: TRẮC NGHIỆM (12 câu x 0.25 = 3.0đ) ---
            {
                "id": "m10-01-q01",
                "sort_order": 1,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương I: Mệnh đề và Tập hợp",
                "difficulty": "easy",
                "prompt_markdown": "Cho hai tập hợp $A = \\{1; 2; 3; 5\\}$ và $B = \\{2; 4; 5; 6\\}$. Tập hợp $A \\cap B$ là:",
                "options_json": ["$\\{1; 3\\}$", "$\\{2; 5\\}$", "$\\{1; 2; 3; 4; 5; 6\\}$", "$\\{4; 6\\}$"],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "Giao của hai tập hợp gồm các phần tử chung thuộc cả $A$ và $B$, nên $A \\cap B = \\{2; 5\\}$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "m10-01-q02",
                "sort_order": 2,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương I: Mệnh đề và Tập hợp",
                "difficulty": "easy",
                "prompt_markdown": "Phủ định của mệnh đề \"$\\forall x \\in \\mathbb{R},\\; x^2 + 1 > 0$\" là:",
                "options_json": [
                    "$\\exists x \\in \\mathbb{R},\\; x^2 + 1 \\le 0$",
                    "$\\exists x \\in \\mathbb{R},\\; x^2 + 1 < 0$",
                    "$\\forall x \\in \\mathbb{R},\\; x^2 + 1 \\le 0$",
                    "$\\exists x \\in \\mathbb{R},\\; x^2 + 1 > 0$",
                ],
                "correct_answer_json": {"index": 0},
                "points": 0.25,
                "explanation_markdown": "Phủ định của $\\forall x, P(x)$ là $\\exists x, \\overline{P(x)}$, và phủ định của $> 0$ là $\\le 0$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "m10-01-q03",
                "sort_order": 3,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương II: Bất phương trình & Hàm số bậc hai",
                "difficulty": "easy",
                "prompt_markdown": "Đỉnh của parabol $(P): y = x^2 - 4x + 3$ có tọa độ là:",
                "options_json": ["$I(2; -1)$", "$I(-2; 15)$", "$I(4; 3)$", "$I(2; 1)$"],
                "correct_answer_json": {"index": 0},
                "points": 0.25,
                "explanation_markdown": "Hoành độ đỉnh $x_I = -\\frac{b}{2a} = 2$, tung độ $y_I = 2^2 - 4\\cdot 2 + 3 = -1$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "m10-01-q04",
                "sort_order": 4,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương II: Bất phương trình & Hàm số bậc hai",
                "difficulty": "medium",
                "prompt_markdown": "Tập nghiệm của bất phương trình $x^2 - 5x + 6 \\le 0$ là:",
                "options_json": ["$(-\\infty; 2] \\cup [3; +\\infty)$", "$(2; 3)$", "$[2; 3]$", "$[-3; -2]$"],
                "correct_answer_json": {"index": 2},
                "points": 0.25,
                "explanation_markdown": "Tam thức $x^2 - 5x + 6$ có hai nghiệm $x=2, x=3$ và hệ số $a=1>0$ nên âm trong khoảng $(2;3)$, suy ra $x \\in [2; 3]$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "m10-01-q05",
                "sort_order": 5,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương III: Hệ thức lượng trong tam giác & Vectơ",
                "difficulty": "easy",
                "prompt_markdown": "Cho tam giác $ABC$ có $AB = 4, AC = 5$ và $\\widehat{A} = 60^\\circ$. Độ dài cạnh $BC$ bằng:",
                "options_json": ["$\\sqrt{21}$", "$\\sqrt{61}$", "$3$", "$\\sqrt{41}$"],
                "correct_answer_json": {"index": 0},
                "points": 0.25,
                "explanation_markdown": "Áp dụng định lí Côsin: $BC^2 = 4^2 + 5^2 - 2\\cdot 4\\cdot 5\\cdot\\cos 60^\\circ = 16 + 25 - 20 = 21 \\implies BC = \\sqrt{21}$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "m10-01-q06",
                "sort_order": 6,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương III: Hệ thức lượng trong tam giác & Vectơ",
                "difficulty": "easy",
                "prompt_markdown": "Trong mặt phẳng $Oxy$, cho $\\vec{a} = (3; -4)$ và $\\vec{b} = (2; 1)$. Tọa độ vectơ $2\\vec{a} - \\vec{b}$ là:",
                "options_json": ["$(4; -9)$", "$(8; -7)$", "$(4; -7)$", "$(1; -5)$"],
                "correct_answer_json": {"index": 0},
                "points": 0.25,
                "explanation_markdown": "$2\\vec{a} - \\vec{b} = (6 - 2; -8 - 1) = (4; -9)$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "m10-01-q07",
                "sort_order": 7,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương IV: Phương pháp tọa độ trong mặt phẳng (Oxy)",
                "difficulty": "easy",
                "prompt_markdown": "Trong mặt phẳng $Oxy$, đường thẳng $\\Delta: 3x - 4y + 7 = 0$ có một vectơ pháp tuyến là:",
                "options_json": ["$(4; 3)$", "$(3; 4)$", "$(3; -4)$", "$(-4; 3)$"],
                "correct_answer_json": {"index": 2},
                "points": 0.25,
                "explanation_markdown": "Đường thẳng $ax + by + c = 0$ có vectơ pháp tuyến $\\vec{n} = (a; b) = (3; -4)$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "m10-01-q08",
                "sort_order": 8,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương IV: Phương pháp tọa độ trong mặt phẳng (Oxy)",
                "difficulty": "easy",
                "prompt_markdown": "Đường tròn $(C): (x + 2)^2 + (y - 5)^2 = 9$ có tâm và bán kính là:",
                "options_json": [
                    "$I(2; -5),\\; R = 3$",
                    "$I(-2; 5),\\; R = 3$",
                    "$I(-2; 5),\\; R = 9$",
                    "$I(2; -5),\\; R = 9$",
                ],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "Tâm $I(-2; 5)$ và bán kính $R = \\sqrt{9} = 3$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "m10-01-q09",
                "sort_order": 9,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương IV: Phương pháp tọa độ trong mặt phẳng (Oxy)",
                "difficulty": "medium",
                "prompt_markdown": "Elip $(E): \\frac{x^2}{25} + \\frac{y^2}{9} = 1$ có tiêu cự bằng:",
                "options_json": ["$4$", "$8$", "$10$", "$6$"],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "$a^2 = 25, b^2 = 9 \\implies c = \\sqrt{a^2 - b^2} = \\sqrt{16} = 4$. Tiêu cự là $2c = 8$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "m10-01-q10",
                "sort_order": 10,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương V: Đại số tổ hợp",
                "difficulty": "easy",
                "prompt_markdown": "Số cách chọn $3$ học sinh từ một nhóm gồm $10$ học sinh để làm ban cán sự (không phân biệt chức vụ) là:",
                "options_json": ["$A_{10}^3 = 720$", "$C_{10}^3 = 120$", "$10^3 = 1000$", "$3! = 6$"],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "Chọn không phân biệt thứ tự là tổ hợp: $C_{10}^3 = \\frac{10 \\cdot 9 \\cdot 8}{6} = 120$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "m10-01-q11",
                "sort_order": 11,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương V: Đại số tổ hợp",
                "difficulty": "medium",
                "prompt_markdown": "Có bao nhiêu số tự nhiên gồm $4$ chữ số đôi một khác nhau lập từ tập $\\{1; 2; 3; 4; 5\\}$?",
                "options_json": ["$625$", "$120$", "$24$", "$5$"],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "Số các chỉnh hợp chập $4$ của $5$ phần tử là $A_5^4 = 5 \\cdot 4 \\cdot 3 \\cdot 2 = 120$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "m10-01-q12",
                "sort_order": 12,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương V: Đại số tổ hợp",
                "difficulty": "medium",
                "prompt_markdown": "Hệ số của $x^3$ trong khai triển nhị thức $(x + 2)^4$ là:",
                "options_json": ["$4$", "$8$", "$16$", "$24$"],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "$(x + 2)^4 = C_4^0 x^4 + C_4^1 x^3\\cdot 2 + \\dots$, nên hệ số của $x^3$ là $C_4^1 \\cdot 2 = 8$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            # --- PHẦN II: ĐÚNG / SAI (3 câu x 1.0 = 3.0đ) ---
            {
                "id": "m10-01-q13",
                "sort_order": 13,
                "question_type": "true_false",
                "part_number": 2,
                "chapter": "Chương II: Bất phương trình & Hàm số bậc hai",
                "difficulty": "medium",
                "prompt_markdown": "Cho hàm số bậc hai $y = f(x) = -x^2 + 4x - 3$.",
                "options_json": [
                    "Đồ thị hàm số là parabol có bề lõm quay xuống dưới.",
                    "Trục đối xứng của đồ thị là đường thẳng $x = 2$.",
                    "Giá trị lớn nhất của hàm số trên $\\mathbb{R}$ bằng $1$.",
                    "Tập nghiệm của bất phương trình $f(x) > 0$ là $(1; 3)$.",
                ],
                "correct_answer_json": {"values": [True, True, True, True]},
                "points": 1.0,
                "explanation_markdown": (
                    "- **a) Đúng:** Hệ số $a = -1 < 0$ nên bề lõm quay xuống.\n"
                    "- **b) Đúng:** $x = -\\frac{b}{2a} = -\\frac{4}{2(-1)} = 2$.\n"
                    "- **c) Đúng:** $y_{\\max} = f(2) = -4 + 8 - 3 = 1$.\n"
                    "- **d) Đúng:** $f(x) = 0$ có nghiệm $x = 1, x = 3$ và $a < 0$, nên $f(x) > 0 \\iff x \\in (1; 3)$."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "m10-01-q14",
                "sort_order": 14,
                "question_type": "true_false",
                "part_number": 2,
                "chapter": "Chương IV: Phương pháp tọa độ trong mặt phẳng (Oxy)",
                "difficulty": "medium",
                "prompt_markdown": "Trong mặt phẳng $Oxy$, cho hai điểm $A(1; 2)$, $B(5; 5)$ và đường thẳng $d: 3x - 4y + 5 = 0$.",
                "options_json": [
                    "Độ dài đoạn thẳng $AB$ bằng $5$.",
                    "Đường thẳng $AB$ có vectơ chỉ phương là $\\overrightarrow{AB} = (4; 3)$.",
                    "Đường thẳng $d$ đi qua điểm $A(1; 2)$.",
                    "Khoảng cách từ điểm $B$ đến đường thẳng $d$ bằng $2$.",
                ],
                "correct_answer_json": {"values": [True, True, True, False]},
                "points": 1.0,
                "explanation_markdown": (
                    "- **a) Đúng:** $AB = \\sqrt{(5-1)^2 + (5-2)^2} = \\sqrt{16 + 9} = 5$.\n"
                    "- **b) Đúng:** $\\overrightarrow{AB} = (4; 3)$.\n"
                    "- **c) Đúng:** Thay $A(1; 2)$ vào $d$: $3(1) - 4(2) + 5 = 0$.\n"
                    "- **d) Sai:** $d(B, d) = \\frac{|3\\cdot 5 - 4\\cdot 5 + 5|}{\\sqrt{3^2 + (-4)^2}} = \\frac{0}{5} = 0$ (điểm $B$ cũng nằm trên $d$)."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "m10-01-q15",
                "sort_order": 15,
                "question_type": "true_false",
                "part_number": 2,
                "chapter": "Chương V: Đại số tổ hợp",
                "difficulty": "medium",
                "prompt_markdown": "Một lớp học có $15$ học sinh nam và $10$ học sinh nữ. Giáo viên chọn ngẫu nhiên $3$ học sinh tham gia trực nhật.",
                "options_json": [
                    "Tổng số cách chọn $3$ học sinh bất kì là $C_{25}^3 = 2300$.",
                    "Số cách chọn $3$ học sinh toàn nam là $C_{15}^3 = 455$.",
                    "Số cách chọn $2$ học sinh nam và $1$ học sinh nữ là $1050$.",
                    "Xác suất chọn được cả $3$ học sinh nữ lớn hơn $0{,}1$.",
                ],
                "correct_answer_json": {"values": [True, True, True, False]},
                "points": 1.0,
                "explanation_markdown": (
                    "- **a) Đúng:** $C_{25}^3 = \\frac{25\\cdot 24\\cdot 23}{6} = 2300$.\n"
                    "- **b) Đúng:** $C_{15}^3 = \\frac{15\\cdot 14\\cdot 13}{6} = 455$.\n"
                    "- **c) Đúng:** $C_{15}^2 \\cdot C_{10}^1 = 105 \\cdot 10 = 1050$.\n"
                    "- **d) Sai:** $P(\\text{3 nữ}) = \\frac{C_{10}^3}{2300} = \\frac{120}{2300} \\approx 0{,}052 < 0{,}1$."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            # --- PHẦN III: TRẢ LỜI NGẮN (4 câu x 1.0 = 4.0đ) ---
            {
                "id": "m10-01-q16",
                "sort_order": 16,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương II: Bất phương trình & Hàm số bậc hai",
                "difficulty": "medium",
                "prompt_markdown": (
                    "Một quả bóng được ném lên cao theo quỹ đạo $h(t) = -5t^2 + 20t + 1{,}5$ ($h$ tính bằng mét, $t$ tính bằng giây). "
                    "Độ cao cực đại của quả bóng đạt được là bao nhiêu mét?"
                ),
                "options_json": {"unit": "m", "placeholder": "Nhập độ cao (VD: 21.5)"},
                "correct_answer_json": {
                    "accepted": ["21.5", "21,5"],
                    "numeric_value": 21.5,
                    "tolerance": 0.01,
                },
                "points": 1.0,
                "explanation_markdown": (
                    "Đỉnh parabol ứng với $t = -\\frac{20}{2(-5)} = 2\\text{ s}$. "
                    "Khi đó $h_{\\max} = -5(2)^2 + 20(2) + 1{,}5 = -20 + 40 + 1{,}5 = 21{,}5\\text{ m}$."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "m10-01-q17",
                "sort_order": 17,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương III: Hệ thức lượng trong tam giác & Vectơ",
                "difficulty": "medium",
                "prompt_markdown": "Cho tam giác $ABC$ có $AB = 6, AC = 8$ và $\\widehat{A} = 30^\\circ$. Tính diện tích tam giác $ABC$.",
                "options_json": {"unit": "đvdt", "placeholder": "Nhập diện tích (VD: 12)"},
                "correct_answer_json": {
                    "accepted": ["12", "12.0", "12,0"],
                    "numeric_value": 12.0,
                    "tolerance": 0.01,
                },
                "points": 1.0,
                "explanation_markdown": "$S_{ABC} = \\frac{1}{2} AB \\cdot AC \\cdot \\sin A = \\frac{1}{2} \\cdot 6 \\cdot 8 \\cdot \\frac{1}{2} = 12$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "m10-01-q18",
                "sort_order": 18,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương IV: Phương pháp tọa độ trong mặt phẳng (Oxy)",
                "difficulty": "medium",
                "prompt_markdown": "Tính khoảng cách từ gốc tọa độ $O(0; 0)$ đến đường thẳng $\\Delta: 6x + 8y - 25 = 0$.",
                "options_json": {"unit": "", "placeholder": "Nhập số thập phân (VD: 2.5)"},
                "correct_answer_json": {
                    "accepted": ["2.5", "2,5"],
                    "numeric_value": 2.5,
                    "tolerance": 0.01,
                },
                "points": 1.0,
                "explanation_markdown": "$d(O, \\Delta) = \\frac{|-25|}{\\sqrt{6^2 + 8^2}} = \\frac{25}{10} = 2{,}5$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "m10-01-q19",
                "sort_order": 19,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương V: Đại số tổ hợp",
                "difficulty": "hard",
                "prompt_markdown": "Tìm hệ số của số hạng chứa $x^2$ trong khai triển $(2x - 1)^5$.",
                "options_json": {"unit": "", "placeholder": "Nhập số nguyên (VD: -40)"},
                "correct_answer_json": {
                    "accepted": ["-40", "-40.0", "-40,0"],
                    "numeric_value": -40.0,
                    "tolerance": 0.01,
                },
                "points": 1.0,
                "explanation_markdown": (
                    "Số hạng tổng quát là $C_5^k (2x)^{5-k}(-1)^k$. Để có $x^2$, ta cần $5 - k = 2 \\implies k = 3$. "
                    "Hệ số là $C_5^3 \\cdot 2^2 \\cdot (-1)^3 = 10 \\cdot 4 \\cdot (-1) = -40$."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
        ],
    },
]
