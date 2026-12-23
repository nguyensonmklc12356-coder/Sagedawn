"""
Giáo án Lý thuyết đầy đủ, Bài tập vận dụng & Trắc nghiệm môn TOÁN THPT (Lớp 10, 11, 12)
Biên soạn theo khung chuẩn Chương trình GDPT 2018 (Toán – Lý – Hóa THPT).
"""
from typing import Any, Dict, List

LessonSpec = Dict[str, Any]

MATH_CURRICULUM: List[LessonSpec] = [
    # =========================================================================
    # TOÁN LỚP 10 — KẾT NỐI TRI THỨC (GDPT 2018)
    # =========================================================================
    {
        "id": "math-10-kntt-1",
        "subject_id": "math",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương I: Mệnh đề và Tập hợp",
        "title": "Mệnh đề toán học và Các phép toán trên tập hợp",
        "summary": "Mệnh đề kéo theo, mệnh đề đảo, điều kiện cần & đủ, hợp - giao - hiệu và phần bù của tập hợp.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 10,
        "theory_markdown": """### I. Mục tiêu bài học
- Nhận biết được mệnh đề toán học, mệnh đề chứa biến, mệnh đề phủ định, kéo theo và tương đương.
- Sử dụng thành thạo ký hiệu với mọi ($\\forall$), tồn tại ($\\exists$) và biết cách lập mệnh đề phủ định.
- Thực hiện chính xác các phép toán giao ($\\cap$), hợp ($\\cup$), hiệu ($\\setminus$), phần bù trên các tập hợp số ($\\mathbb{R}$).

### II. Kiến thức trọng tâm & Bảng tổng hợp

#### 1. Các loại mệnh đề cơ bản
| Loại mệnh đề | Ký hiệu | Điều kiện đúng / sai |
| :--- | :--- | :--- |
| Mệnh đề phủ định | $\\overline{P}$ | Đúng khi $P$ sai; sai khi $P$ đúng |
| Mệnh đề kéo theo | $P \\Rightarrow Q$ | Chỉ **sai** khi $P$ đúng và $Q$ sai |
| Mệnh đề đảo | $Q \\Rightarrow P$ | Có thể không cùng tính đúng/sai với $P \\Rightarrow Q$ |
| Mệnh đề tương đương | $P \\Leftrightarrow Q$ | Đúng khi $P$ và $Q$ cùng đúng hoặc cùng sai |

- **Phủ định mệnh đề chứa lượng từ:**
  $$\\overline{\\forall x \\in X, P(x)} \\equiv \\exists x \\in X, \\overline{P(x)} \\qquad ; \\qquad \\overline{\\exists x \\in X, P(x)} \\equiv \\forall x \\in X, \\overline{P(x)}$$

#### 2. Phép toán trên tập hợp
- **Giao:** $A \\cap B = \\{x \\mid x \\in A \\text{ và } x \\in B\\}$
- **Hợp:** $A \\cup B = \\{x \\mid x \\in A \\text{ hoặc } x \\in B\\}$
- **Hiệu:** $A \\setminus B = \\{x \\mid x \\in A \\text{ và } x \\notin B\\}$
- **Phần bù** (khi $B \\subset A$): $C_A B = A \\setminus B$.

### III. Phương pháp giải & Lưu ý sư phạm
1. **Khi giải toán tập hợp số (khoảng, đoạn):** Bắt buộc vẽ trục số, gạch bỏ phần không lấy; chú ý phân biệt ngoặc tròn `(` (không lấy đầu mút) và ngoặc vuông `[` (lấy đầu mút).
2. **Lỗi học sinh hay mắc:** Khi lấy phần bù $C_{\\mathbb{R}}([a; b))$, học sinh thường quên đổi ngoặc vuông thành ngoặc tròn tại $a$ và ngoặc tròn thành ngoặc vuông tại $b$: kết quả đúng phải là $(-\\infty; a) \\cup [b; +\\infty)$.
3. **Biện luận $A \\subset B$:** Với $A = [m; m+2]$, cần kiểm tra điều kiện đầu mút có dấu `=` hay không để tránh sót nghiệm.

### IV. Ví dụ minh họa
**Ví dụ:** Cho hai tập hợp $A = [-2; 4)$ và $B = (1; 6]$. Tìm $A \\cap B$, $A \\cup B$ và $A \\setminus B$.

**Lời giải:**
- Biểu diễn trên trục số, ta có:
  - $A \\cap B = (1; 4)$ (phần chung của cả hai tập).
  - $A \\cup B = [-2; 6]$ (gộp toàn bộ phần tử thuộc $A$ hoặc $B$).
  - $A \\setminus B = [-2; 1]$ (thuộc $A$ nhưng không thuộc $B$; vì $1 \\notin B$ và $1 \\in A$ nên $1 \\in A \\setminus B$).""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Toán 10)",
                "prompt_markdown": "Lập mệnh đề phủ định của mệnh đề: $P$: \"$\\forall x \\in \\mathbb{R},\\; x^2 + 2x + 3 > 0$\" và xét tính đúng sai của mệnh đề phủ định đó.",
                "hint_markdown": "Đổi $\\forall$ thành $\\exists$, đổi dấu $>$ thành $\\le$. Kiểm tra $x^2 + 2x + 3 = (x+1)^2 + 2 \\ge 2$.",
                "solution_markdown": "Mệnh đề phủ định là $\\overline{P}$: \"$\\exists x \\in \\mathbb{R},\\; x^2 + 2x + 3 \\le 0$\".\nVì $x^2 + 2x + 3 = (x+1)^2 + 2 > 0,\\; \\forall x \\in \\mathbb{R}$ nên $P$ đúng, suy ra $\\overline{P}$ **sai**.",
            },
            {
                "source_label": "Cơ bản · Bài 2 (Toán 10)",
                "prompt_markdown": "Cho $A = (-\\infty; 3]$ và $B = (0; 5)$. Tìm $A \\cap B$, $A \\cup B$ và $C_{\\mathbb{R}}A$.",
                "hint_markdown": "Vẽ trục số để xác định các đầu mút $0$ và $3$. Lưu ý $3 \\in A$ nên $3 \\notin C_{\\mathbb{R}}A$.",
                "solution_markdown": "- $A \\cap B = (0; 3]$\n- $A \\cup B = (-\\infty; 5)$\n- $C_{\\mathbb{R}}A = \\mathbb{R} \\setminus (-\\infty; 3] = (3; +\\infty)$.",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Phủ định của mệnh đề \"$\\exists x \\in \\mathbb{R},\\; x^2 = 5$\" là:",
                "options": ["$\\forall x \\in \\mathbb{R},\\; x^2 = 5$", "$\\forall x \\in \\mathbb{R},\\; x^2 \\neq 5$", "$\\exists x \\in \\mathbb{R},\\; x^2 \\neq 5$", "$\\forall x \\in \\mathbb{R},\\; x^2 > 5$"],
                "correct_index": 1,
                "explanation_markdown": "Phủ định của $\\exists$ là $\\forall$, và phủ định của $=$ là $\\neq$.",
            },
            {
                "prompt_markdown": "Cho $A = [-1; 4)$ và $B = [2; 7]$. Tập hợp $A \\setminus B$ bằng:",
                "options": ["$[-1; 2)$", "$[-1; 2]$", "$(4; 7]$", "$[2; 4)$"],
                "correct_index": 0,
                "explanation_markdown": "Vì $2 \\in B$ nên khi loại bỏ $B$ khỏi $A$ ta không lấy điểm $2$, thu được $[-1; 2)$.",
            },
        ],
    },
    {
        "id": "math-10-kntt-2",
        "subject_id": "math",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương II: Bất phương trình và Hệ bất phương trình bậc nhất hai ẩn",
        "title": "Hệ bất phương trình bậc nhất hai ẩn & Bài toán tối ưu",
        "summary": "Biểu diễn miền nghiệm trên mặt phẳng Oxy và tìm giá trị lớn nhất/nhỏ nhất của biểu thức F = ax + by.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 11,
        "theory_markdown": """### I. Mục tiêu bài học
- Biểu diễn chính xác miền nghiệm của bất phương trình và hệ bất phương trình bậc nhất hai ẩn trên mặt phẳng tọa độ $Oxy$.
- Vận dụng miền nghiệm (đa giác lồi) để giải các bài toán tối ưu lợi nhuận, chi phí sản xuất trong thực tế.

### II. Kiến thức trọng tâm
1. **Bất phương trình bậc nhất hai ẩn:** có dạng $ax + by \\le c$ (hoặc $<, >, \\ge$) với $a, b$ không đồng thời bằng $0$.
2. **Quy tắc xác định miền nghiệm (3 bước):**
   - **Bước 1:** Vẽ đường thẳng bờ $d: ax + by = c$ (nét liền nếu có dấu `=`, nét đứt nếu `<` hoặc `>`).
   - **Bước 2:** Lấy một điểm thử $M_0(x_0; y_0) \\notin d$ (thường chọn gốc $O(0; 0)$ nếu $c \\neq 0$).
   - **Bước 3:** Thay $(x_0; y_0)$ vào bất phương trình: nếu thỏa mãn thì nửa mặt phẳng chứa $M_0$ là miền nghiệm; ngược lại gạch bỏ nửa mặt phẳng chứa $M_0$.
3. **Định lí tối ưu trên miền đa giác lồi:**
   Biểu thức tuyến tính $F(x; y) = Ax + By$ luôn đạt giá trị lớn nhất (GTLN) hoặc giá trị nhỏ nhất (GTNN) tại **một trong các đỉnh** của miền đa giác nghiệm.

### III. Lưu ý sư phạm
- Luôn quy ước rõ khi dạy: **gạch bỏ phần không phải miền nghiệm** để phần trắng còn lại nổi bật trực quan nhất.
- Khi giải bài toán thực tế (số sản phẩm $x, y$), không được quên hai điều kiện biên $x \\ge 0$ và $y \\ge 0$.

### IV. Ví dụ minh họa
**Ví dụ:** Tìm giá trị lớn nhất của $F(x; y) = 3x + 2y$ với $(x; y)$ thỏa mãn $\\begin{cases} x \\ge 0, y \\ge 0 \\\\ x + y \\le 4 \\\\ x + 2y \\le 6 \\end{cases}$.

**Lời giải:**
- Miền nghiệm là tứ giác $OABC$ với các đỉnh $O(0; 0)$, $A(4; 0)$, $B(2; 2)$ (giao của $x+y=4$ và $x+2y=6$), $C(0; 3)$.
- Tính giá trị $F$ tại các đỉnh: $F(O) = 0$; $F(A) = 12$; $F(B) = 3(2)+2(2) = 10$; $F(C) = 6$.
- Vậy $F_{\\max} = 12$ tại $(x; y) = (4; 0)$.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Toán 10)",
                "prompt_markdown": "Tìm giá trị lớn nhất của biểu thức $F(x; y) = 2x + 3y$ trên miền nghiệm của hệ: $x \\ge 0,\\; y \\ge 0,\\; x + y \\le 5,\\; 2x + y \\le 8$.",
                "hint_markdown": "Tìm giao điểm của $x+y=5$ và $2x+y=8$, sau đó tính $F$ tại 4 đỉnh của tứ giác miền nghiệm.",
                "solution_markdown": "Các đỉnh miền nghiệm: $O(0;0)$, $A(4;0)$, $B(3;2)$, $C(0;5)$.\nTa có $F(O)=0$, $F(A)=8$, $F(B)=12$, $F(C)=15$. Vậy $F_{\\max} = 15$ tại $(0;5)$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Điểm nào sau đây thuộc miền nghiệm của bất phương trình $2x - 3y > 4$?",
                "options": ["$(0; 0)$", "$(2; 0)$", "$(3; 0)$", "$(1; 1)$"],
                "correct_index": 2,
                "explanation_markdown": "Thay $(3; 0)$: $2(3) - 3(0) = 6 > 4$ (đúng). Điểm $(2; 0)$ cho $4 > 4$ (sai).",
            }
        ],
    },
    {
        "id": "math-10-kntt-3",
        "subject_id": "math",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương III: Hệ thức lượng trong tam giác",
        "title": "Định lí Côsin, Định lí Sin & Giải tam giác",
        "summary": "Tính cạnh, góc, diện tích, đường trung tuyến và bán kính đường tròn ngoại tiếp/nội tiếp tam giác.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 12,
        "theory_markdown": """### I. Mục tiêu bài học
- Ghi nhớ và vận dụng linh hoạt Định lí Côsin, Định lí Sin và 5 công thức tính diện tích tam giác.
- Giải thành thạo bài toán đo đạc gián tiếp (chiều cao tháp, khoảng cách hai bờ sông) trong thực tiễn.

### II. Hệ thống Công thức Trọng tâm
Cho tam giác $ABC$ có các cạnh $BC = a, AC = b, AB = c$, nửa chu vi $p = \\frac{a+b+c}{2}$, bán kính ngoại tiếp $R$, nội tiếp $r$:

| Nội dung | Công thức chuẩn |
| :--- | :--- |
| **Định lí Côsin** | $a^2 = b^2 + c^2 - 2bc\\cos A \\implies \\cos A = \\frac{b^2 + c^2 - a^2}{2bc}$ |
| **Định lí Sin** | $\\frac{a}{\\sin A} = \\frac{b}{\\sin B} = \\frac{c}{\\sin C} = 2R$ |
| **Diện tích $S$ (5 công thức)** | $S = \\frac{1}{2}a h_a = \\frac{1}{2}bc\\sin A = \\frac{abc}{4R} = p \\cdot r = \\sqrt{p(p-a)(p-b)(p-c)}$ (Heron) |
| **Độ dài trung tuyến** | $m_a^2 = \\frac{2(b^2 + c^2) - a^2}{4}$ |

### III. Chiến lược chọn công thức khi giảng dạy
- **Biết 2 cạnh và góc xen giữa** $\\rightarrow$ Dùng Định lí Côsin tính cạnh còn lại.
- **Biết 3 cạnh** $\\rightarrow$ Dùng Heron tính $S$, dùng hệ quả Côsin tính góc, suy ra $R = \\frac{abc}{4S}$ và $r = \\frac{S}{p}$.
- **Biết 1 cạnh và 2 góc** $\\rightarrow$ Tính góc thứ 3 ($A+B+C=180^\\circ$) rồi dùng Định lí Sin.

### IV. Ví dụ minh họa
**Ví dụ:** Cho $\\triangle ABC$ có $a = 7,\\; b = 5,\\; c = 8$. Tính góc $A$, diện tích $S$ và bán kính $R$.

**Lời giải:**
- $\\cos A = \\frac{5^2 + 8^2 - 7^2}{2 \\cdot 5 \\cdot 8} = \\frac{40}{80} = \\frac{1}{2} \\implies A = 60^\\circ$.
- $S = \\frac{1}{2}bc\\sin A = \\frac{1}{2} \\cdot 5 \\cdot 8 \\cdot \\sin 60^\\circ = 10\\sqrt{3}$.
- $R = \\frac{abc}{4S} = \\frac{7 \\cdot 5 \\cdot 8}{4 \\cdot 10\\sqrt{3}} = \\frac{7\\sqrt{3}}{3}$.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Toán 10)",
                "prompt_markdown": "Cho tam giác $ABC$ có $AB = 6, AC = 8, \\widehat{A} = 60^\\circ$. Tính độ dài cạnh $BC$ và bán kính $R$ của đường tròn ngoại tiếp tam giác.",
                "hint_markdown": "Tính $BC$ bằng định lí Côsin, sau đó tính $R = \\frac{BC}{2\\sin A}$.",
                "solution_markdown": "$BC^2 = 6^2 + 8^2 - 2\\cdot 6\\cdot 8\\cos 60^\\circ = 100 - 48 = 52 \\implies BC = 2\\sqrt{13}$.\n$R = \\frac{2\\sqrt{13}}{2\\sin 60^\\circ} = \\frac{2\\sqrt{39}}{3}$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Tam giác $ABC$ có $a = 10$ và $\\widehat{A} = 30^\\circ$. Bán kính đường tròn ngoại tiếp $R$ bằng:",
                "options": ["$5$", "$10$", "$10\\sqrt{3}$", "$20$"],
                "correct_index": 1,
                "explanation_markdown": "Áp dụng Định lí Sin: $2R = \\frac{a}{\\sin A} = \\frac{10}{\\sin 30^\\circ} = 20 \\implies R = 10$.",
            }
        ],
    },
    {
        "id": "math-10-kntt-4",
        "subject_id": "math",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương VI: Hàm số, Đồ thị và Ứng dụng",
        "title": "Hàm số bậc hai và Dấu của tam thức bậc hai",
        "summary": "Đỉnh parabol, trục đối xứng, bảng xét dấu tam thức bậc hai và giải bất phương trình bậc hai.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 13,
        "theory_markdown": """### I. Mục tiêu bài học
- Xác định tọa độ đỉnh, trục đối xứng, bề lõm và khoảng biến thiên của Parabol $y = ax^2 + bx + c$.
- Nắm vững định lí về dấu tam thức bậc hai để giải bất phương trình bậc hai và bài toán chứa tham số $m$.

### II. Kiến thức trọng tâm

#### 1. Đồ thị Hàm số bậc hai $y = ax^2 + bx + c$ ($a \\neq 0$)
- **Tọa độ đỉnh:** $I\\left(-\\frac{b}{2a}; -\\frac{\\Delta}{4a}\\right)$ với $\\Delta = b^2 - 4ac$.
- **Trục đối xứng:** $x = -\\frac{b}{2a}$.
- Nếu $a > 0$: bề lõm quay lên (đạt GTNN tại đỉnh); nếu $a < 0$: bề lõm quay xuống (đạt GTLN tại đỉnh).

#### 2. Định lí về dấu tam thức bậc hai $f(x) = ax^2 + bx + c$
| Trường hợp $\\Delta$ | Nghiệm của $f(x)=0$ | Quy tắc dấu của $f(x)$ |
| :--- | :--- | :--- |
| $\\Delta < 0$ | Vô nghiệm | $f(x)$ **luôn cùng dấu với $a$** với $\\forall x \\in \\mathbb{R}$ |
| $\\Delta = 0$ | Nghiệm kép $x_0 = -\\frac{b}{2a}$ | $f(x)$ cùng dấu $a$ với $\\forall x \\neq x_0$ |
| $\\Delta > 0$ | Hai nghiệm $x_1 < x_2$ | **Trong trái – Ngoài cùng** (trong $(x_1; x_2)$ trái dấu $a$) |

### III. Lưu ý sư phạm (Bài toán $\\forall x \\in \\mathbb{R}$)
- Điều kiện bất phương trình bậc hai luôn đúng trên $\\mathbb{R}$:
  $$ax^2 + bx + c > 0,\\; \\forall x \\in \\mathbb{R} \\iff \\begin{cases} a > 0 \\\\ \\Delta < 0 \\end{cases}$$
  *(Nếu hệ số $a$ chứa tham số $m$, bắt buộc xét riêng trường hợp $a = 0$ trước!)*

### IV. Ví dụ minh họa
**Ví dụ:** Tìm $m$ để $f(x) = x^2 - 2(m+1)x + m + 3 > 0$ với mọi $x \\in \\mathbb{R}$.

**Lời giải:** Vì $a = 1 > 0$, yêu cầu bài toán $\\iff \\Delta' < 0 \\iff (m+1)^2 - (m+3) < 0 \\iff m^2 + m - 2 < 0 \\iff -2 < m < 1$.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Toán 10)",
                "prompt_markdown": "Giải bất phương trình: $-2x^2 + 5x - 2 \\ge 0$.",
                "hint_markdown": "Tìm hai nghiệm của $-2x^2 + 5x - 2 = 0$, sau đó áp dụng quy tắc 'Trong trái, ngoài cùng' với $a = -2 < 0$.",
                "solution_markdown": "Phương trình $-2x^2 + 5x - 2 = 0$ có 2 nghiệm $x_1 = \\frac{1}{2}, x_2 = 2$. Vì $a = -2 < 0$, trong khoảng hai nghiệm mang dấu $+$, suy ra tập nghiệm $S = \\left[\\frac{1}{2}; 2\\right]$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Tọa độ đỉnh của parabol $y = 2x^2 - 4x + 5$ là:",
                "options": ["$I(1; 3)$", "$I(-1; 11)$", "$I(2; 5)$", "$I(1; 5)$"],
                "correct_index": 0,
                "explanation_markdown": "Hoành độ đỉnh $x_I = -\\frac{-4}{2\\cdot 2} = 1$, tung độ $y_I = 2(1)^2 - 4(1) + 5 = 3$.",
            }
        ],
    },

    # =========================================================================
    # TOÁN LỚP 10 — GDPT 2018 & CÁNH DIỀU
    # =========================================================================
    {
        "id": "math-10-ctst-1",
        "subject_id": "math",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương I: Mệnh đề và Tập hợp",
        "title": "Mệnh đề phủ định, kéo theo & Các tập hợp số",
        "summary": "Mệnh đề chứa biến, điều kiện cần/đủ và các phép toán hợp, giao, phần bù trên tập số thực.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 10,
        "theory_markdown": """### I. Mục tiêu bài học
- Phân biệt rõ mệnh đề đúng/sai, mệnh đề đảo và hai mệnh đề tương đương ($P \\Leftrightarrow Q$).
- Thành thạo biểu diễn khoảng, đoạn, nửa khoảng trên trục số thực $\\mathbb{R}$.

### II. Kiến thức trọng tâm
1. **Cách phát biểu $P \\Rightarrow Q$:** "$P$ là điều kiện **đủ** để có $Q$"; "$Q$ là điều kiện **cần** để có $P$".
2. **Các tập con thường dùng của $\\mathbb{R}$:**
   - Khoảng $(a; b) = \\{x \\in \\mathbb{R} \\mid a < x < b\\}$
   - Đoạn $[a; b] = \\{x \\in \\mathbb{R} \\mid a \\le x \\le b\\}$
   - Nửa khoảng $[a; b) = \\{x \\in \\mathbb{R} \\mid a \\le x < b\\}$
3. **Quan hệ số phần tử hai tập hữu hạn:**
   $$n(A \\cup B) = n(A) + n(B) - n(A \\cap B)$$

### III. Ví dụ minh họa
**Ví dụ:** Lớp 10A có 40 học sinh, trong đó 25 bạn thích Toán, 20 bạn thích Lý và 10 bạn thích cả hai môn. Hỏi có bao nhiêu bạn không thích môn nào?

**Lời giải:** Số bạn thích ít nhất một môn là $n(T \\cup L) = 25 + 20 - 10 = 35$ bạn. Số bạn không thích môn nào là $40 - 35 = 5$ bạn.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Toán 10)",
                "prompt_markdown": "Cho $A = (-3; 2]$ và $B = [0; 5)$. Tìm $A \\cap B$ và $B \\setminus A$.",
                "hint_markdown": "Vẽ hai tập hợp trên cùng một trục số thực.",
                "solution_markdown": "$A \\cap B = [0; 2]$; $B \\setminus A = (2; 5)$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Cho $A = \\{1; 2; 3; 4\\}$ và $B = \\{3; 4; 5\\}$. Tập $A \\cup B$ có bao nhiêu phần tử?",
                "options": ["$4$", "$5$", "$6$", "$7$"],
                "correct_index": 1,
                "explanation_markdown": "$A \\cup B = \\{1; 2; 3; 4; 5\\}$ có 5 phần tử.",
            }
        ],
    },
    {
        "id": "math-10-ctst-2",
        "subject_id": "math",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương III: Hàm số bậc hai và Đồ thị",
        "title": "Đồ thị hàm số bậc hai & Ứng dụng thực tế",
        "summary": "Vẽ parabol, xác định khoảng đồng biến/nghịch biến và bài toán cực trị cổng parabol, quỹ đạo.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 11,
        "theory_markdown": """### I. Mục tiêu bài học
- Tìm tập xác định của hàm số chứa căn thức $\\sqrt{A(x)}$ và mẫu thức $\\frac{1}{B(x)}$.
- Vẽ đồ thị parabol $y = ax^2 + bx + c$ và lập bảng biến thiên.

### II. Kiến thức trọng tâm
- **Tập xác định:** $\\frac{P(x)}{Q(x)}$ xác định khi $Q(x) \\neq 0$; $\\sqrt{A(x)}$ xác định khi $A(x) \\ge 0$.
- **Bảng biến thiên $y = ax^2 + bx + c$:**
  - Khi $a > 0$: Nghịch biến trên $(-\\infty; -\\frac{b}{2a})$, đồng biến trên $(-\\frac{b}{2a}; +\\infty)$, GTNN $y_{\\min} = -\\frac{\\Delta}{4a}$.
  - Khi $a < 0$: Đồng biến trên $(-\\infty; -\\frac{b}{2a})$, nghịch biến trên $(-\\frac{b}{2a}; +\\infty)$, GTLN $y_{\\max} = -\\frac{\\Delta}{4a}$.

### III. Ví dụ minh họa
Một quả bóng đá lên theo độ cao $h(t) = -5t^2 + 20t + 1$ (m). Độ cao cực đại bóng đạt được tại $t = -\\frac{20}{2(-5)} = 2$ giây là $h_{\\max} = 21$ m.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Toán 10)",
                "prompt_markdown": "Xác định parabol $(P): y = ax^2 + bx + 2$ biết $(P)$ đi qua $A(1; 0)$ và có trục đối xứng $x = 2$.",
                "hint_markdown": "Trục đối xứng $x = -\\frac{b}{2a} = 2 \\implies b = -4a$. Thay $x=1, y=0$ vào phương trình.",
                "solution_markdown": "Ta có hệ $\\begin{cases} a + b + 2 = 0 \\\\ b = -4a \\end{cases} \\implies -3a = -2 \\implies a = \\frac{2}{3},\\; b = -\\frac{8}{3}$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Hàm số $y = -x^2 + 4x - 1$ đồng biến trên khoảng nào?",
                "options": ["$(2; +\\infty)$", "$(-\\infty; 2)$", "$(-2; +\\infty)$", "$(-\\infty; -2)$"],
                "correct_index": 1,
                "explanation_markdown": "Vì $a = -1 < 0$ và $x_I = 2$ nên hàm số đồng biến trên $(-\\infty; 2)$.",
            }
        ],
    },
    {
        "id": "math-10-ctst-3",
        "subject_id": "math",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương V: Vectơ",
        "title": "Tổng, hiệu vectơ & Tích vô hướng của hai vectơ",
        "summary": "Quy tắc 3 điểm, quy tắc hình bình hành, trung điểm, trọng tâm và tích vô hướng ứng dụng tính góc.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 12,
        "theory_markdown": """### I. Mục tiêu bài học
- Thực hiện phép cộng, trừ, nhân vectơ với một số thực.
- Tính tích vô hướng $\\vec{a} \\cdot \\vec{b}$ theo độ dài và theo tọa độ để chứng minh vuông góc và tính góc.

### II. Bảng công thức Vectơ cốt lõi
| Quy tắc / Khái niệm | Biểu thức toán học |
| :--- | :--- |
| Quy tắc 3 điểm (cộng & trừ) | $\\overrightarrow{AB} + \\overrightarrow{BC} = \\overrightarrow{AC}$ ; $\\overrightarrow{OB} - \\overrightarrow{OA} = \\overrightarrow{AB}$ |
| Trung điểm $I$ của $AB$ | $\\overrightarrow{IA} + \\overrightarrow{IB} = \\vec{0}$ ; $\\overrightarrow{MA} + \\overrightarrow{MB} = 2\\overrightarrow{MI}$ |
| Trọng tâm $G$ của $\\triangle ABC$ | $\\overrightarrow{GA} + \\overrightarrow{GB} + \\overrightarrow{GC} = \\vec{0}$ |
| Tích vô hướng | $\\vec{a} \\cdot \\vec{b} = |\\vec{a}|\\cdot|\\vec{b}|\\cos(\\vec{a}, \\vec{b}) = x_1 x_2 + y_1 y_2$ |
| Điều kiện vuông góc | $\\vec{a} \\perp \\vec{b} \\iff \\vec{a} \\cdot \\vec{b} = 0$ |

### III. Lưu ý sư phạm
- Góc giữa hai vectơ $(\\overrightarrow{AB}, \\overrightarrow{BC})$ không phải là góc $\\widehat{B}$ của tam giác mà là $180^\\circ - \\widehat{B}$ (do chưa chung gốc!). Phải đưa về chung gốc $(\\overrightarrow{BA}, \\overrightarrow{BC})$.

### IV. Ví dụ minh họa
Cho hình vuông $ABCD$ cạnh $a$. Tính $\\overrightarrow{AB} \\cdot \\overrightarrow{AC}$.
**Giải:** $\\overrightarrow{AB} \\cdot \\overrightarrow{AC} = AB \\cdot AC \\cdot \\cos 45^\\circ = a \\cdot a\\sqrt{2} \\cdot \\frac{\\sqrt{2}}{2} = a^2$.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Toán 10)",
                "prompt_markdown": "Trong mặt phẳng $Oxy$, cho $\\vec{u} = (2; -3)$ và $\\vec{v} = (6; 4)$. Chứng minh $\\vec{u} \\perp \\vec{v}$.",
                "hint_markdown": "Tính tích vô hướng $\\vec{u} \\cdot \\vec{v} = x_1 x_2 + y_1 y_2$.",
                "solution_markdown": "$\\vec{u} \\cdot \\vec{v} = 2 \\cdot 6 + (-3) \\cdot 4 = 12 - 12 = 0 \\implies \\vec{u} \\perp \\vec{v}$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Tam giác $ABC$ đều cạnh $a$. Tích vô hướng $\\overrightarrow{AB} \\cdot \\overrightarrow{AC}$ bằng:",
                "options": ["$a^2$", "$\\frac{a^2}{2}$", "$-\\frac{a^2}{2}$", "$\\frac{a^2\\sqrt{3}}{2}$"],
                "correct_index": 1,
                "explanation_markdown": "$\\overrightarrow{AB} \\cdot \\overrightarrow{AC} = a \\cdot a \\cdot \\cos 60^\\circ = \\frac{a^2}{2}$.",
            }
        ],
    },
    {
        "id": "math-10-ctst-4",
        "subject_id": "math",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương IX: Phương pháp tọa độ trong mặt phẳng",
        "title": "Phương trình đường thẳng, đường tròn & Ba đường Conic",
        "summary": "Vectơ pháp tuyến, chỉ phương, khoảng cách từ điểm đến đường thẳng và phương trình tiếp tuyến đường tròn.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 13,
        "theory_markdown": """### I. Mục tiêu bài học
- Viết được phương trình tham số và phương trình tổng quát của đường thẳng trong $Oxy$.
- Xác định tâm, bán kính đường tròn và viết phương trình tiếp tuyến tại một điểm.

### II. Hệ thống Công thức Oxy
1. **Đường thẳng $\\Delta$ đi qua $M_0(x_0; y_0)$:**
   - Có VTCP $\\vec{u} = (u_1; u_2)$: phương trình tham số $\\begin{cases} x = x_0 + u_1 t \\\\ y = y_0 + u_2 t \\end{cases}$.
   - Có VTPT $\\vec{n} = (A; B)$: phương trình tổng quát $A(x - x_0) + B(y - y_0) = 0$.
   - Khoảng cách: $d(M, \\Delta) = \\frac{|Ax_M + By_M + C|}{\\sqrt{A^2 + B^2}}$.
2. **Đường tròn $(C)$ tâm $I(a; b)$, bán kính $R$:**
   $$(x - a)^2 + (y - b)^2 = R^2 \\iff x^2 + y^2 - 2ax - 2by + c = 0 \\quad (R = \\sqrt{a^2 + b^2 - c})$$

### III. Ví dụ minh họa
Đường tròn $x^2 + y^2 - 4x + 6y - 3 = 0$ có tâm $I(2; -3)$ và bán kính $R = \\sqrt{2^2 + (-3)^2 - (-3)} = 4$.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Toán 10)",
                "prompt_markdown": "Tính khoảng cách từ điểm $M(1; -2)$ đến đường thẳng $\\Delta: 3x - 4y - 1 = 0$.",
                "hint_markdown": "Áp dụng $d(M, \\Delta) = \\frac{|3(1) - 4(-2) - 1|}{\\sqrt{3^2 + (-4)^2}}$.",
                "solution_markdown": "$d(M, \\Delta) = \\frac{|3 + 8 - 1|}{5} = \\frac{10}{5} = 2$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Đường thẳng $\\Delta: 2x - 5y + 3 = 0$ có một vectơ pháp tuyến là:",
                "options": ["$(2; 5)$", "$(2; -5)$", "$(5; 2)$", "$(-5; 2)$"],
                "correct_index": 1,
                "explanation_markdown": "Phương trình tổng quát $Ax + By + C = 0$ có VTPT $\\vec{n} = (A; B) = (2; -5)$.",
            }
        ],
    },
    {
        "id": "math-10-cd-1",
        "subject_id": "math",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương I: Mệnh đề toán học. Tập hợp",
        "title": "Mệnh đề chứa biến & Các phép toán tập hợp",
        "summary": "Ký hiệu với mọi, tồn tại, phủ định mệnh đề và sơ đồ Venn giải toán tập hợp.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 10,
        "theory_markdown": """### I. Mục tiêu bài học
- Phân biệt được mệnh đề, mệnh đề chứa biến và hiểu rõ giá trị chân lí của $P \\Rightarrow Q$.
- Sử dụng sơ đồ Venn và trục số để tìm giao, hợp, hiệu của hai tập hợp.

### II. Kiến thức trọng tâm
- Mệnh đề đúng/sai không thể vừa đúng vừa sai.
- Quy tắc đổi lượng từ khi phủ định: $\\forall \\leftrightarrow \\exists$ và phủ định biểu thức điều kiện đi kèm.
- Đối với tập hợp số: $A \\cap B$ lấy phần chung (nhỏ hơn), $A \\cup B$ lấy phần gộp (lớn hơn).

### III. Ví dụ minh họa
Cho $A = \\{x \\in \\mathbb{Z} \\mid |x| \\le 2\\} = \\{-2; -1; 0; 1; 2\\}$ và $B = \\{0; 2; 4\\}$. Khi đó $A \\cap B = \\{0; 2\\}$ và $A \\setminus B = \\{-2; -1; 1\\}$.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Toán 10)",
                "prompt_markdown": "Liệt kê các phần tử của tập $X = \\{x \\in \\mathbb{N} \\mid (x-1)(x^2 - 5x + 6) = 0\\}$.",
                "hint_markdown": "Giải từng thừa số bằng $0$ rồi lọc các nghiệm thuộc $\\mathbb{N}$.",
                "solution_markdown": "$(x-1)(x-2)(x-3) = 0 \\iff x \\in \\{1; 2; 3\\}$. Vậy $X = \\{1; 2; 3\\}$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Tập hợp $A = \\{a, b, c\\}$ có bao nhiêu tập hợp con?",
                "options": ["$6$", "$7$", "$8$", "$9$"],
                "correct_index": 2,
                "explanation_markdown": "Tập có $n$ phần tử có $2^n$ tập con. Với $n=3$ thì $2^3 = 8$ tập con.",
            }
        ],
    },
    {
        "id": "math-10-cd-2",
        "subject_id": "math",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương III: Hàm số và Đồ thị",
        "title": "Bất phương trình bậc hai & Phương trình quy về bậc hai",
        "summary": "Xét dấu tam thức bậc hai và giải phương trình chứa căn thức $\\sqrt{f(x)} = g(x)$.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 11,
        "theory_markdown": """### I. Mục tiêu bài học
- Xét dấu tam thức bậc hai và giải bất phương trình bậc hai một ẩn.
- Giải thành thạo hai dạng phương trình vô tỉ cơ bản bằng phép biến đổi hệ quả/tương đương.

### II. Phương pháp giải Phương trình quy về bậc hai
1. **Dạng 1:** $\\sqrt{ax^2 + bx + c} = \\sqrt{dx^2 + ex + f}$
   - Bình phương hai vế thu được phương trình bậc hai, tìm nghiệm $x$, sau đó **thử lại** vào điều kiện dưới dấu căn $\\ge 0$.
2. **Dạng 2:** $\\sqrt{ax^2 + bx + c} = dx + e$
   $$\\iff \\begin{cases} dx + e \\ge 0 \\\\ ax^2 + bx + c = (dx + e)^2 \\end{cases}$$

### III. Lưu ý lỗi sai thường gặp
- Khi bình phương hai vế dạng $\\sqrt{A} = B$, học sinh rất hay quên điều kiện $B \\ge 0$, dẫn đến nhận nghiệm ngoại lai!""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Toán 10)",
                "prompt_markdown": "Giải phương trình: $\\sqrt{x^2 - 2x + 3} = x + 1$.",
                "hint_markdown": "Đặt điều kiện $x + 1 \\ge 0$ rồi bình phương hai vế.",
                "solution_markdown": "Điều kiện $x \\ge -1$. Bình phương: $x^2 - 2x + 3 = x^2 + 2x + 1 \\iff 4x = 2 \\iff x = \\frac{1}{2}$ (thỏa mãn $x \\ge -1$).",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Nghiệm của phương trình $\\sqrt{2x + 3} = x$ là:",
                "options": ["$x = -1$ và $x = 3$", "$x = 3$", "$x = -1$", "Vô nghiệm"],
                "correct_index": 1,
                "explanation_markdown": "Điều kiện $x \\ge 0$. Bình phương: $x^2 - 2x - 3 = 0 \\iff x = 3$ (nhận) hoặc $x = -1$ (loại).",
            }
        ],
    },
    {
        "id": "math-10-cd-3",
        "subject_id": "math",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương V: Đại số tổ hợp",
        "title": "Quy tắc đếm, Hoán vị, Chỉnh hợp, Tổ hợp & Nhị thức Newton",
        "summary": "Phân biệt quy tắc cộng/nhân, chỉnh hợp A_n^k, tổ hợp C_n^k và khai triển nhị thức Newton (a+b)^n.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 12,
        "theory_markdown": """### I. Mục tiêu bài học
- Phân biệt chính xác khi nào dùng Quy tắc cộng (chia trường hợp) và Quy tắc nhân (chia công đoạn liên tiếp).
- Phân biệt Hoán vị, Chỉnh hợp (có sắp thứ tự) và Tổ hợp (chỉ chọn, không sắp thứ tự).

### II. Bảng phân biệt công thức Đếm
| Khái niệm | Bản chất | Công thức |
| :--- | :--- | :--- |
| **Hoán vị** | Sắp xếp $n$ phần tử khác nhau vào $n$ vị trí | $P_n = n!$ |
| **Chỉnh hợp** | Chọn $k$ từ $n$ phần tử **và sắp thứ tự** | $A_n^k = \\frac{n!}{(n-k)!}$ |
| **Tổ hợp** | Chọn $k$ từ $n$ phần tử (**không** xét thứ tự) | $C_n^k = \\frac{n!}{k!(n-k)!}$ |
| **Nhị thức Newton** | Khai triển $(a+b)^n$ ($n = 4, 5$) | $(a+b)^n = \\sum_{k=0}^n C_n^k a^{n-k} b^k$ |

### III. Ví dụ minh họa
Từ tập $\\{1, 2, 3, 4, 5\\}$ lập được $A_5^3 = 60$ số tự nhiên có 3 chữ số đôi một khác nhau (có thứ tự), nhưng chỉ chọn được $C_5^3 = 10$ tập con gồm 3 phần tử (không thứ tự).""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Toán 10)",
                "prompt_markdown": "Một tổ có 6 học sinh nam và 4 học sinh nữ. Có bao nhiêu cách chọn 3 học sinh sao cho có ít nhất 1 học sinh nữ?",
                "hint_markdown": "Dùng biến cố đối: Tổng số cách chọn 3 HS trừ đi số cách chọn toàn nam.",
                "solution_markdown": "Số cách chọn thỏa mãn là $C_{10}^3 - C_6^3 = 120 - 20 = 100$ cách.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Số cách xếp 5 bạn học sinh thành một hàng ngang là:",
                "options": ["$25$", "$60$", "$120$", "$720$"],
                "correct_index": 2,
                "explanation_markdown": "Số cách xếp là $P_5 = 5! = 120$.",
            }
        ],
    },
    {
        "id": "math-10-cd-4",
        "subject_id": "math",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương VII: Phương pháp tọa độ trong mặt phẳng",
        "title": "Ba đường Conic: Elip, Hypebol, Parabol",
        "summary": "Phương trình chính tắc, tọa độ tiêu điểm, tiêu cự, đỉnh và tính chất quang học của 3 đường Conic.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 13,
        "theory_markdown": """### I. Mục tiêu bài học
- Nhận dạng phương trình chính tắc của Elip, Hypebol, Parabol và đọc đúng các thông số $(a, b, c, p)$.

### II. Bảng tổng hợp Ba đường Conic
| Đường Conic | Phương trình chính tắc | Hệ thức liên hệ | Tiêu điểm |
| :--- | :--- | :--- | :--- |
| **Elip** | $\\frac{x^2}{a^2} + \\frac{y^2}{b^2} = 1 \\; (a > b > 0)$ | $c^2 = a^2 - b^2$ | $F_1(-c; 0), F_2(c; 0)$ |
| **Hypebol** | $\\frac{x^2}{a^2} - \\frac{y^2}{b^2} = 1 \\; (a, b > 0)$ | $c^2 = a^2 + b^2$ | $F_1(-c; 0), F_2(c; 0)$ |
| **Parabol** | $y^2 = 2px \\; (p > 0)$ | Đường chuẩn $x = -\\frac{p}{2}$ | $F\\left(\\frac{p}{2}; 0\\right)$ |

### III. Lưu ý sư phạm
- Học sinh thường nhầm lẫn dấu trong hệ thức $c^2$: ở Elip $a$ lớn nhất nên $c^2 = a^2 - b^2$; ở Hypebol $c$ lớn nhất nên $c^2 = a^2 + b^2$.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Toán 10)",
                "prompt_markdown": "Tìm tiêu cự và độ dài trục lớn của Elip $(E): \\frac{x^2}{25} + \\frac{y^2}{9} = 1$.",
                "hint_markdown": "Ta có $a^2 = 25, b^2 = 9 \\implies c = \\sqrt{a^2 - b^2}$.",
                "solution_markdown": "$a = 5, b = 3 \\implies c = \\sqrt{25 - 9} = 4$. Trục lớn $2a = 10$, tiêu cự $2c = 8$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Parabol $y^2 = 8x$ có tiêu điểm $F$ tọa độ là:",
                "options": ["$F(2; 0)$", "$F(4; 0)$", "$F(0; 2)$", "$F(-2; 0)$"],
                "correct_index": 0,
                "explanation_markdown": "$2p = 8 \\implies p = 4 \\implies F\\left(\\frac{p}{2}; 0\\right) = (2; 0)$.",
            }
        ],
    },

    # =========================================================================
    # TOÁN LỚP 11 (GDPT 2018, GDPT 2018, CD) — ĐẦY ĐỦ CHƯƠNG TRÌNH + LAB 3D/2D CỐT LÕI
    # =========================================================================
    {
        "id": "math-11-kntt-1",
        "subject_id": "math",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương I: Hàm số lượng giác và Phương trình lượng giác",
        "title": "Công thức lượng giác & Phương trình lượng giác cơ bản",
        "summary": "Công thức cộng, nhân đôi, hạ bậc, biến đổi tích thành tổng và giải phương trình lượng giác cơ bản.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 10,
        "theory_markdown": """### I. Mục tiêu bài học
- Thành thạo hệ thống công thức cộng, công thức nhân đôi và công thức biến đổi tích thành tổng / tổng thành tích.
- Giải chính xác 4 phương trình lượng giác cơ bản và tìm nghiệm trong một khoảng cho trước.

### II. Bảng Công thức Lượng giác Trọng tâm
1. **Công thức cộng:**
   $$\\sin(a \\pm b) = \\sin a\\cos b \\pm \\cos a\\sin b \\qquad ; \\qquad \\cos(a \\pm b) = \\cos a\\cos b \\mp \\sin a\\sin b$$
2. **Công thức nhân đôi & Hạ bậc:**
   $$\\sin 2a = 2\\sin a\\cos a \\qquad ; \\qquad \\cos 2a = \\cos^2 a - \\sin^2 a = 2\\cos^2 a - 1 = 1 - 2\\sin^2 a$$
   $$\\cos^2 a = \\frac{1 + \\cos 2a}{2} \\qquad ; \\qquad \\sin^2 a = \\frac{1 - \\cos 2a}{2}$$
3. **Nghiệm phương trình lượng giác cơ bản ($k \\in \\mathbb{Z}$):**
   - $\\sin x = \\sin\\alpha \\iff x = \\alpha + k2\\pi$ hoặc $x = \\pi - \\alpha + k2\\pi$.
   - $\\cos x = \\cos\\alpha \\iff x = \\pm\\alpha + k2\\pi$.
   - $\\tan x = \\tan\\alpha \\iff x = \\alpha + k\\pi$ (điều kiện $\\cos x \\neq 0$).

### III. Ví dụ minh họa
Giải phương trình $\\sin 2x = \\frac{\\sqrt{3}}{2}$ trên $[0; \\pi]$.
**Giải:** $\\sin 2x = \\sin\\frac{\\pi}{3} \\iff 2x = \\frac{\\pi}{3} + k2\\pi$ hoặc $2x = \\frac{2\\pi}{3} + k2\\pi \\iff x = \\frac{\\pi}{6} + k\\pi$ hoặc $x = \\frac{\\pi}{3} + k\\pi$. Với $x \\in [0; \\pi]$ ta có $x \\in \\left\\{\\frac{\\pi}{6}; \\frac{\\pi}{3}\\right\\}$.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Toán 11)",
                "prompt_markdown": "Giải phương trình: $2\\cos\\left(x - \\frac{\\pi}{4}\\right) - \\sqrt{2} = 0$.",
                "hint_markdown": "Đưa về dạng $\\cos\\left(x - \\frac{\\pi}{4}\\right) = \\frac{\\sqrt{2}}{2} = \\cos\\frac{\\pi}{4}$.",
                "solution_markdown": "$x - \\frac{\\pi}{4} = \\pm\\frac{\\pi}{4} + k2\\pi \\iff x = \\frac{\\pi}{2} + k2\\pi$ hoặc $x = k2\\pi$ ($k \\in \\mathbb{Z}$).",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Phương trình $\\cos x = -1$ có họ nghiệm là:",
                "options": ["$x = \\pi + k2\\pi$", "$x = \\frac{\\pi}{2} + k2\\pi$", "$x = k\\pi$", "$x = \\pi + k\\pi$"],
                "correct_index": 0,
                "explanation_markdown": "Trên đường tròn lượng giác, $\\cos x = -1$ tại duy nhất điểm $\\pi$, chu kì $2\\pi$.",
            }
        ],
    },
    {
        "id": "math-11-kntt-2",
        "subject_id": "math",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương II: Dãy số. Cấp số cộng và Cấp số nhân",
        "title": "Cấp số cộng & Cấp số nhân",
        "summary": "Số hạng tổng quát u_n, công sai d, công bội q và công thức tính tổng n số hạng đầu S_n.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 11,
        "theory_markdown": """### I. Mục tiêu bài học
- Nhận biết dãy số là cấp số cộng hay cấp số nhân thông qua định nghĩa hiệu/thương không đổi.
- Vận dụng tính tổng $n$ số hạng đầu vào bài toán lãi kép ngân hàng, tăng trưởng dân số.

### II. Bảng so sánh Cấp số cộng & Cấp số nhân
| Đại lượng | Cấp số cộng (công sai $d$) | Cấp số nhân (công bội $q \\neq 1$) |
| :--- | :--- | :--- |
| Truy hồi | $u_{n+1} = u_n + d$ | $u_{n+1} = u_n \\cdot q$ |
| Số hạng tổng quát | $u_n = u_1 + (n - 1)d$ | $u_n = u_1 \\cdot q^{n-1}$ |
| Tính chất 3 số liên tiếp | $u_k = \\frac{u_{k-1} + u_{k+1}}{2}$ | $u_k^2 = u_{k-1} \\cdot u_{k+1}$ |
| Tổng $n$ số hạng đầu | $S_n = \\frac{n(u_1 + u_n)}{2} = \\frac{n[2u_1 + (n-1)d]}{2}$ | $S_n = u_1 \\frac{1 - q^n}{1 - q}$ |

### III. Ví dụ minh họa
Cho cấp số cộng có $u_1 = 3, d = 4$. Tính $u_{10}$ và $S_{10}$.
**Giải:** $u_{10} = 3 + 9 \\cdot 4 = 39$; $S_{10} = \\frac{10(3 + 39)}{2} = 210$.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Toán 11)",
                "prompt_markdown": "Cho cấp số nhân $(u_n)$ có $u_1 = 2$ và $q = 3$. Tính $u_5$ và tổng 5 số hạng đầu $S_5$.",
                "hint_markdown": "Áp dụng $u_5 = u_1 q^4$ và $S_5 = u_1 \\frac{q^5 - 1}{q - 1}$.",
                "solution_markdown": "$u_5 = 2 \\cdot 3^4 = 162$; $S_5 = 2 \\cdot \\frac{243 - 1}{2} = 242$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Ba số $2, x, 18$ theo thứ tự lập thành một cấp số nhân dương thì $x$ bằng:",
                "options": ["$6$", "$10$", "$9$", "$12$"],
                "correct_index": 0,
                "explanation_markdown": "$x^2 = 2 \\cdot 18 = 36 \\implies x = 6$ (do dương).",
            }
        ],
    },
    {
        "id": "math-11-kntt-3",
        "subject_id": "math",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương IV: Quan hệ song song trong không gian",
        "title": "Đường thẳng, Mặt phẳng song song & Thiết diện (Lab 3D)",
        "summary": "Tìm giao tuyến hai mặt phẳng, giao điểm đường thẳng với mặt phẳng và thiết diện bằng mô hình 3D.",
        "sim_type": "geometry_3d",
        "sim_config": {
            "defaultPrompt": "Cho lăng trụ đứng ABC.A'B'C' có đáy ABC là tam giác đều cạnh a, AA' = 1.5a. Gọi M là trung điểm của BB'. Dựng thiết diện cắt bởi mặt phẳng (AMC')."
        },
        "sort_order": 12,
        "theory_markdown": """### I. Mục tiêu bài học
- Nắm vững 3 tính chất thừa nhận về điểm, đường thẳng, mặt phẳng trong không gian.
- Thành thạo 2 phương pháp tìm giao tuyến: tìm **2 điểm chung** hoặc dùng **phương song song**.
- Dựng được thiết diện của hình chóp, hình lăng trụ cắt bởi mặt phẳng $(\\alpha)$.

### II. Định lí Giao tuyến song song (Cực kỳ quan trọng)
- Nếu hai mặt phẳng phân biệt $(P)$ và $(Q)$ lần lượt chứa hai đường thẳng song song $a \\subset (P)$ và $b \\subset (Q)$ thì giao tuyến $d$ của chúng (nếu có) sẽ **song song với cả $a$ và $b$** (hoặc trùng).
- **Hệ quả dựng thiết diện:** Nếu $(P)$ chứa $AB$ và $AB \\parallel CD$ với $CD \\subset (SCD)$ thì từ một điểm chung $M \\in (P) \\cap (SCD)$, ta kẻ đường thẳng qua $M$ song song $CD$ để tìm ngay giao điểm trên cạnh còn lại!

### III. Lưu ý khi giảng dạy trực quan
- Bấm nút **Nạp số liệu vào Lab** ở tab *Bài tập vận dụng* hoặc gõ đề bài vào Lab 3D bên phải để xoay 360° quan sát nét đứt/nét liền chuẩn mực.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Toán 11)",
                "prompt_markdown": "Cho lăng trụ đứng $ABC.A'B'C'$ có đáy $ABC$ là tam giác đều cạnh $a$, $AA' = 1{,}5a$. Gọi $M$ là trung điểm $BB'$. Dựng thiết diện của lăng trụ cắt bởi mặt phẳng $(AMC')$.",
                "hint_markdown": "Ba điểm $A, M, C'$ lần lượt thuộc các mặt bên $(ABB'A'), (BCC'B'), (ACC'A')$. Nối $AM, MC', C'A$ tạo ngay tam giác thiết diện.",
                "solution_markdown": "Vì $AM \\subset (ABB'A')$, $MC' \\subset (BCC'B')$ và $AC' \\subset (ACC'A')$ nên mặt phẳng $(AMC')$ cắt các mặt của lăng trụ theo thiết diện là tam giác $AMC'$.",
                "lab_params": {
                    "problemText": "Cho lăng trụ đứng ABC.A'B'C' có đáy ABC là tam giác đều cạnh a, AA' = 1.5a. Gọi M là trung điểm của BB'. Dựng thiết diện cắt bởi mặt phẳng (AMC')."
                },
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Trong không gian, cho hai đường thẳng phân biệt $a, b$ cùng song song với đường thẳng $c$. Khi đó:",
                "options": ["$a$ và $b$ chéo nhau", "$a$ và $b$ cắt nhau", "$a \\parallel b$", "$a \\perp b$"],
                "correct_index": 2,
                "explanation_markdown": "Theo tính chất bắc cầu của quan hệ song song trong không gian, $a \\parallel b$.",
            }
        ],
    },
    {
        "id": "math-11-kntt-4",
        "subject_id": "math",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương VII: Quan hệ vuông góc trong không gian",
        "title": "Đường thẳng vuông góc mặt phẳng, Góc & Khoảng cách (Lab 3D)",
        "summary": "Chứng minh vuông góc, xác định góc đường - mặt, góc nhị diện và tính khoảng cách trên mô hình 3D.",
        "sim_type": "geometry_3d",
        "sim_config": {
            "defaultPrompt": "Cho hình chóp S.ABCD có đáy ABCD là hình vuông cạnh a, SA vuông góc với (ABCD) và SA = a*sqrt(2). Gọi M là trung điểm của SC. Dựng thiết diện của hình chóp cắt bởi mặt phẳng (ABM) và tính khoảng cách từ A đến (SBC)."
        },
        "sort_order": 13,
        "theory_markdown": """### I. Mục tiêu bài học
- Chứng minh đường thẳng vuông góc với mặt phẳng và hai đường thẳng vuông góc nhau.
- Xác định góc giữa đường thẳng và mặt phẳng, khoảng cách từ chân đường cao đến mặt bên.

### II. Kiến thức trọng tâm & Công thức
1. **Đường thẳng vuông góc mặt phẳng:**
   $$\\begin{cases} d \\perp a, \\; d \\perp b \\\\ a \\cap b = \\{I\\} \\subset (P) \\end{cases} \\implies d \\perp (P) \\implies d \\perp m,\\; \\forall m \\subset (P)$$
2. **Định lí Ba đường vuông góc:** Cho $a \\subset (P)$ và $b \\not\\subset (P)$ có hình chiếu vuông góc trên $(P)$ là $b'$. Khi đó: $a \\perp b \\iff a \\perp b'$.
3. **Kĩ thuật tính khoảng cách từ chân đường cao $A$ đến mặt bên $(SBC)$:**
   - **Bước 1:** Từ $A$ kẻ $AK \\perp BC$ ($K \\in BC$).
   - **Bước 2:** Trong $(SAK)$, kẻ $AH \\perp SK$ ($H \\in SK$). Khi đó $d(A, (SBC)) = AH$.
   - **Công thức nhanh:** $\\frac{1}{AH^2} = \\frac{1}{SA^2} + \\frac{1}{AK^2}$.

### III. Ví dụ minh họa
Cho $S.ABCD$ đáy hình vuông cạnh $a$, $SA \\perp (ABCD)$, $SA = a\\sqrt{2}$. Tính $d(A, (SBC))$.
**Giải:** Vì $AB \\perp BC$ nên $K \\equiv B$. Suy ra $\\frac{1}{d^2} = \\frac{1}{SA^2} + \\frac{1}{AB^2} = \\frac{1}{2a^2} + \\frac{1}{a^2} = \\frac{3}{2a^2} \\implies d = \\frac{a\\sqrt{6}}{3}$.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Toán 11)",
                "prompt_markdown": "Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình vuông cạnh $a$, $SA \\perp (ABCD)$ và $SA = a\\sqrt{2}$. Gọi $M$ là trung điểm $SC$. Dựng thiết diện cắt bởi $(ABM)$ và tính $d(A, (SBC))$.",
                "hint_markdown": "Bấm **Nạp số liệu vào Lab** để xem máy tự dựng thiết diện $ABMI$ và lời giải SymPy từng bước.",
                "solution_markdown": "Thiết diện là hình thang vuông $ABMI$ ($I$ là trung điểm $SD$). Khoảng cách $d(A, (SBC)) = \\frac{a\\sqrt{6}}{3}$.",
                "lab_params": {
                    "problemText": "Cho hình chóp S.ABCD có đáy ABCD là hình vuông cạnh a, SA vuông góc với (ABCD) và SA = a*sqrt(2). Gọi M là trung điểm của SC. Dựng thiết diện của hình chóp cắt bởi mặt phẳng (ABM) và tính khoảng cách từ A đến (SBC)."
                },
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Cho hình chóp $S.ABC$ có $SA \\perp (ABC)$ và $\\triangle ABC$ vuông tại $B$. Khẳng định nào đúng?",
                "options": ["$BC \\perp (SAB)$", "$AB \\perp (SAC)$", "$AC \\perp (SBC)$", "$SB \\perp AC$"],
                "correct_index": 0,
                "explanation_markdown": "Vì $BC \\perp AB$ và $BC \\perp SA$ nên $BC \\perp (SAB)$.",
            }
        ],
    },
    {
        "id": "math-11-ctst-1",
        "subject_id": "math",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương I: Hàm số lượng giác và Phương trình lượng giác",
        "title": "Góc lượng giác & Đồ thị các hàm số lượng giác",
        "summary": "Đơn vị Radian, tính chẵn-lẻ, tập giá trị [-1; 1] và chu kì tuần hoàn của hàm sin, cos, tan, cot.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 10,
        "theory_markdown": """### I. Mục tiêu bài học
- Đổi thành thạo giữa độ và radian ($180^\\circ = \\pi\\text{ rad}$), tính độ dài cung tròn $l = R\\alpha$.
- Nắm vững tính chất đồ thị của 4 hàm số lượng giác cơ bản.

### II. Bảng Tính chất 4 Hàm số lượng giác
| Hàm số | Tập xác định | Tập giá trị | Tính chẵn/lẻ | Chu kì |
| :--- | :--- | :--- | :--- | :--- |
| $y = \\sin x$ | $\\mathbb{R}$ | $[-1; 1]$ | Hàm lẻ | $T = 2\\pi$ |
| $y = \\cos x$ | $\\mathbb{R}$ | $[-1; 1]$ | Hàm chẵn | $T = 2\\pi$ |
| $y = \\tan x$ | $\\mathbb{R} \\setminus \\{\\frac{\\pi}{2} + k\\pi\\}$ | $\\mathbb{R}$ | Hàm lẻ | $T = \\pi$ |
| $y = \\cot x$ | $\\mathbb{R} \\setminus \\{k\\pi\\}$ | $\\mathbb{R}$ | Hàm lẻ | $T = \\pi$ |""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Toán 11)",
                "prompt_markdown": "Tìm giá trị lớn nhất và nhỏ nhất của hàm số $y = 3\\sin x - 2$.",
                "hint_markdown": "Sử dụng đánh giá $-1 \\le \\sin x \\le 1$.",
                "solution_markdown": "Vì $-1 \\le \\sin x \\le 1 \\implies -5 \\le 3\\sin x - 2 \\le 1$. Vậy $y_{\\max} = 1, y_{\\min} = -5$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Hàm số nào sau đây là hàm số **chẵn**?",
                "options": ["$y = \\sin x$", "$y = \\cos x$", "$y = \\tan x$", "$y = \\cot x$"],
                "correct_index": 1,
                "explanation_markdown": "Ta có $\\cos(-x) = \\cos x$ nên $y = \\cos x$ là hàm chẵn.",
            }
        ],
    },
    {
        "id": "math-11-ctst-2",
        "subject_id": "math",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương III: Giới hạn. Hàm số liên tục",
        "title": "Giới hạn dãy số, Giới hạn hàm số & Hàm số liên tục",
        "summary": "Các định lí về giới hạn, phương pháp khử dạng vô định 0/0, ∞/∞ và xét tính liên tục tại điểm.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 11,
        "theory_markdown": """### I. Mục tiêu bài học
- Tính được giới hạn dãy số dạng phân thức, lũy thừa $q^n$ ($|q| < 1 \\Rightarrow \\lim q^n = 0$).
- Khử các dạng vô định $\\frac{0}{0}$ (phân tích nhân tử / nhân liên hợp) và kiểm tra tính liên tục của hàm số tại $x_0$.

### II. Kiến thức trọng tâm
1. **Giới hạn dãy số cơ bản:** $\\lim \\frac{1}{n^k} = 0$ ($k > 0$); $\\lim q^n = 0$ ($|q| < 1$).
2. **Tổng cấp số nhân lùi vô hạn ($|q| < 1$):** $S = \\frac{u_1}{1 - q}$.
3. **Hàm số liên tục tại $x_0$:** $\\lim_{x \\to x_0} f(x) = f(x_0)$.
4. **Định lí giá trị trung gian:** Nếu $f(x)$ liên tục trên $[a; b]$ và $f(a)\\cdot f(b) < 0$ thì phương trình $f(x) = 0$ có ít nhất 1 nghiệm thuộc $(a; b)$.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Toán 11)",
                "prompt_markdown": "Tính giới hạn: $L = \\lim_{x \\to 2} \\frac{x^2 - 4}{x - 2}$.",
                "hint_markdown": "Phân tích tử thức $x^2 - 4 = (x-2)(x+2)$ để rút gọn dạng vô định $\\frac{0}{0}$.",
                "solution_markdown": "$L = \\lim_{x \\to 2} \\frac{(x-2)(x+2)}{x-2} = \\lim_{x \\to 2} (x + 2) = 4$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Giới hạn $\\lim \\frac{3n + 1}{n + 2}$ bằng:",
                "options": ["$0$", "$\\frac{1}{2}$", "$3$", "$+\\infty$"],
                "correct_index": 2,
                "explanation_markdown": "Chia cả tử và mẫu cho $n$, ta được $\\lim \\frac{3 + 1/n}{1 + 2/n} = 3$.",
            }
        ],
    },
    {
        "id": "math-11-ctst-3",
        "subject_id": "math",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương IV: Đường thẳng và Mặt phẳng. Quan hệ song song",
        "title": "Phép chiếu song song & Hình biểu diễn hình chóp (Lab 3D)",
        "summary": "Quy tắc vẽ hình biểu diễn không gian, trọng tâm tứ diện và thiết diện trên tứ diện (Lab 3D).",
        "sim_type": "geometry_3d",
        "sim_config": {
            "defaultPrompt": "Cho tứ diện đều S.ABC cạnh a. Gọi M, N lần lượt là trung điểm của SB và SC. Dựng thiết diện của tứ diện cắt bởi mặt phẳng (AMN)."
        },
        "sort_order": 12,
        "theory_markdown": """### I. Mục tiêu bài học
- Hiểu tính chất phép chiếu song song (bảo toàn tỉ số đoạn thẳng song song, trung điểm).
- Dựng được thiết diện của tứ diện và hình chóp trên mô hình 3D trực quan.

### II. Quy tắc vẽ hình không gian chuẩn GDPT 2018
- Đường thẳng thấy vẽ **nét liền**, đường thẳng bị che khuất vẽ **nét đứt**.
- Hình bình hành, hình vuông, hình chữ nhật, hình thoi ở đáy đều biểu diễn bằng **hình bình hành**.
- Sử dụng Lab 3D bên phải để xoay tứ diện đều $S.ABC$ và xem thiết diện $\\triangle AMN$.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Toán 11)",
                "prompt_markdown": "Cho tứ diện đều $S.ABC$ cạnh $a$. Gọi $M, N$ lần lượt là trung điểm của $SB, SC$. Dựng thiết diện của tứ diện cắt bởi $(AMN)$.",
                "hint_markdown": "Nối 3 đoạn giao tuyến $AM \\subset (SAB)$, $MN \\subset (SBC)$, $NA \\subset (SAC)$.",
                "solution_markdown": "Thiết diện là tam giác cân $AMN$ với $MN = \\frac{a}{2}$ và $AM = AN = \\frac{a\\sqrt{3}}{2}$.",
                "lab_params": {
                    "problemText": "Cho tứ diện đều S.ABC cạnh a. Gọi M, N lần lượt là trung điểm của SB và SC. Dựng thiết diện của tứ diện cắt bởi mặt phẳng (AMN)."
                },
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Phép chiếu song song biến một hình vuông (nằm trong mặt phẳng không song song phương chiếu) thành hình nào sau đây?",
                "options": ["Luôn là hình vuông", "Hình bình hành", "Hình thang", "Hình tròn"],
                "correct_index": 1,
                "explanation_markdown": "Phép chiếu song song bảo toàn tính song song của các cặp cạnh đối nên biến hình vuông thành hình bình hành.",
            }
        ],
    },
    {
        "id": "math-11-ctst-4",
        "subject_id": "math",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương VIII: Quan hệ vuông góc trong không gian",
        "title": "Chóp đều, Góc nhị diện & Khoảng cách (Lab 3D)",
        "summary": "Tính chất hình chóp tứ giác đều, góc phẳng nhị diện và thể tích khối chóp (Lab 3D).",
        "sim_type": "geometry_3d",
        "sim_config": {
            "defaultPrompt": "Cho hình chóp đều S.ABCD có đáy ABCD là hình vuông cạnh a, tâm O, SO vuông góc với (ABCD) và SO = a*sqrt(2). Gọi M là trung điểm của SC."
        },
        "sort_order": 13,
        "theory_markdown": """### I. Mục tiêu bài học
- Xác định chân đường cao của hình chóp đều ($O$ là tâm đáy) và góc giữa mặt bên với mặt đáy.
- Tính đúng góc nhị diện $[S, BC, A]$ và thể tích khối chóp đều.

### II. Kiến thức trọng tâm
- **Hình chóp đều $S.ABCD$:** Đáy $ABCD$ là hình vuông tâm $O$, các cạnh bên $SA = SB = SC = SD$ và $SO \\perp (ABCD)$.
- **Góc phẳng nhị diện $[S, BC, O]$:** Gọi $M$ là trung điểm $BC$, khi đó $OM \\perp BC$ và $SM \\perp BC$ nên góc nhị diện chính là $\\widehat{SMO}$.
- **Thể tích khối chóp:** $V = \\frac{1}{3} S_{ABCD} \\cdot SO$.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Toán 11)",
                "prompt_markdown": "Cho hình chóp đều $S.ABCD$ có cạnh đáy $a$, tâm $O$ và $SO = a\\sqrt{2}$. Tính thể tích khối chóp $S.ABCD$.",
                "hint_markdown": "Diện tích đáy hình vuông là $a^2$. Bấm nạp vào Lab 3D để quan sát đường cao $SO$.",
                "solution_markdown": "$V = \\frac{1}{3} a^2 \\cdot a\\sqrt{2} = \\frac{a^3\\sqrt{2}}{3}$.",
                "lab_params": {
                    "problemText": "Cho hình chóp đều S.ABCD có đáy ABCD là hình vuông cạnh a, tâm O, SO vuông góc với (ABCD) và SO = a*sqrt(2). Gọi M là trung điểm của SC."
                },
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Chân đường cao của hình chóp tứ giác đều $S.ABCD$ là:",
                "options": ["Đỉnh $A$", "Trung điểm $AB$", "Giao điểm $O$ của $AC$ và $BD$", "Trung điểm $SC$"],
                "correct_index": 2,
                "explanation_markdown": "Vì $SA=SB=SC=SD$ nên hình chiếu của $S$ cách đều 4 đỉnh đáy, tức trùng tâm $O$ của hình vuông.",
            }
        ],
    },
    {
        "id": "math-11-cd-1",
        "subject_id": "math",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương I: Hàm số lượng giác và Phương trình lượng giác",
        "title": "Phương trình lượng giác cơ bản & Nghiệm đặc biệt",
        "summary": "Giải phương trình sin x = m, cos x = m, tan x = m và biểu diễn nghiệm trên đường tròn lượng giác.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 10,
        "theory_markdown": """### I. Mục tiêu bài học
- Nắm vững điều kiện có nghiệm ($|m| \\le 1$ với $\\sin, \\cos$) và viết đúng họ nghiệm theo đơn vị radian hoặc độ.
- Nhớ nhanh các trường hợp đặc biệt ($\\sin x = 0, \\pm 1$; $\\cos x = 0, \\pm 1$).

### II. Bảng các trường hợp đặc biệt hay dùng
| Phương trình | Họ nghiệm rút gọn ($k \\in \\mathbb{Z}$) |
| :--- | :--- |
| $\\sin x = 0$ | $x = k\\pi$ |
| $\\sin x = 1$ | $x = \\frac{\\pi}{2} + k2\\pi$ |
| $\\sin x = -1$ | $x = -\\frac{\\pi}{2} + k2\\pi$ |
| $\\cos x = 0$ | $x = \\frac{\\pi}{2} + k\\pi$ |
| $\\cos x = 1$ | $x = k2\\pi$ |""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Toán 11)",
                "prompt_markdown": "Giải phương trình $\\tan\\left(2x + \\frac{\\pi}{6}\\right) = \\sqrt{3}$.",
                "hint_markdown": "Ta có $\\sqrt{3} = \\tan\\frac{\\pi}{3}$.",
                "solution_markdown": "$2x + \\frac{\\pi}{6} = \\frac{\\pi}{3} + k\\pi \\iff 2x = \\frac{\\pi}{6} + k\\pi \\iff x = \\frac{\\pi}{12} + k\\frac{\\pi}{2}$ ($k \\in \\mathbb{Z}$).",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Phương trình $\\sin x = 2$ có bao nhiêu nghiệm?",
                "options": ["$1$", "$2$", "Vô số", "Vô nghiệm"],
                "correct_index": 3,
                "explanation_markdown": "Vì $-1 \\le \\sin x \\le 1$ nên $\\sin x = 2$ vô nghiệm.",
            }
        ],
    },
    {
        "id": "math-11-cd-2",
        "subject_id": "math",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương VI: Hàm số mũ và Hàm số lôgarit",
        "title": "Lũy thừa, Lôgarit & Phương trình mũ - lôgarit",
        "summary": "Tính chất lũy thừa số mũ thực, công thức đổi cơ số lôgarit và giải bất phương trình mũ/lôgarit.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 11,
        "theory_markdown": """### I. Mục tiêu bài học
- Biến đổi thành thạo biểu thức lũy thừa, lôgarit và nắm chắc điều kiện xác định của $\\log_a b$ ($0 < a \\neq 1, b > 0$).
- Giải phương trình, bất phương trình mũ và lôgarit (lưu ý đổi chiều khi cơ số $0 < a < 1$).

### II. Công thức Lôgarit cần nhớ
- $\\log_a (xy) = \\log_a x + \\log_a y$ ; $\\log_a \\frac{x}{y} = \\log_a x - \\log_a y$ ($x, y > 0$).
- $\\log_a b^\\alpha = \\alpha \\log_a b$ ; $\\log_{a^\\beta} b = \\frac{1}{\\beta}\\log_a b$.
- **Đổi cơ số:** $\\log_a b = \\frac{\\log_c b}{\\log_c a}$ và $a^{\\log_a b} = b$.

### III. Lưu ý bất phương trình
- Nếu $a > 1$: $a^{f(x)} > a^{g(x)} \\iff f(x) > g(x)$ (cùng chiều).
- Nếu $0 < a < 1$: $a^{f(x)} > a^{g(x)} \\iff f(x) < g(x)$ (**đảo chiều**!).""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Toán 11)",
                "prompt_markdown": "Giải bất phương trình $\\log_{0,5}(x - 1) > -2$.",
                "hint_markdown": "Chú ý điều kiện $x - 1 > 0$ và cơ số $0{,}5 < 1$ nên bất phương trình **đảo chiều**.",
                "solution_markdown": "Điều kiện $x > 1$. Vì $0{,}5 < 1$: $x - 1 < (0{,}5)^{-2} = 4 \\iff x < 5$. Kết hợp điều kiện: $1 < x < 5$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Với $a > 0, a \\neq 1$, giá trị của $\\log_a (a^3)$ bằng:",
                "options": ["$3$", "$a^3$", "$\\frac{1}{3}$", "$3a$"],
                "correct_index": 0,
                "explanation_markdown": "Áp dụng $\\log_a(a^\\alpha) = \\alpha$, ta được $\\log_a(a^3) = 3$.",
            }
        ],
    },
    {
        "id": "math-11-cd-3",
        "subject_id": "math",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương VII: Đạo hàm",
        "title": "Ý nghĩa hình học của đạo hàm & Phương trình tiếp tuyến (Lab 2D)",
        "summary": "Quy tắc tính đạo hàm, đạo hàm hàm hợp và tương tác tiếp tuyến trên đồ thị hàm bậc ba.",
        "sim_type": "cubic_func",
        "sim_config": {"a": 1, "b": 0, "c": -3, "d": 1, "x0": 1},
        "sort_order": 12,
        "theory_markdown": """### I. Mục tiêu bài học
- Tính được đạo hàm các hàm sơ cấp cơ bản và đạo hàm hàm hợp $f(u(x))$.
- Viết phương trình tiếp tuyến của đồ thị hàm số $y = f(x)$ tại tiếp điểm $M(x_0; y_0)$.

### II. Bảng Đạo hàm cơ bản & Quy tắc
| Hàm số $y$ | Đạo hàm $y'$ | Hàm hợp $y = f(u)$ |
| :--- | :--- | :--- |
| $x^n$ | $n x^{n-1}$ | $(u^n)' = n u^{n-1} \\cdot u'$ |
| $\\sqrt{x}$ | $\\frac{1}{2\\sqrt{x}}$ | $(\\sqrt{u})' = \\frac{u'}{2\\sqrt{u}}$ |
| $\\sin x$ / $\\cos x$ | $\\cos x$ / $-\\sin x$ | $(\\sin u)' = u'\\cos u$ |
| $e^x$ / $\\ln x$ | $e^x$ / $\\frac{1}{x}$ | $(e^u)' = u' e^u$ ; $(\\ln u)' = \\frac{u'}{u}$ |

- **Phương trình tiếp tuyến tại $M(x_0; y_0)$:** $y = f'(x_0)(x - x_0) + f(x_0)$.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Toán 11)",
                "prompt_markdown": "Viết phương trình tiếp tuyến của đồ thị $y = x^3 - 3x + 1$ tại điểm có hoành độ $x_0 = 2$.",
                "hint_markdown": "Tính $y(2) = 3$, $y'(x) = 3x^2 - 3 \\implies y'(2) = 9$. Nạp vào Lab để kiểm chứng.",
                "solution_markdown": "Phương trình tiếp tuyến là $y = 9(x - 2) + 3 = 9x - 15$.",
                "lab_params": {"a": 1, "b": 0, "c": -3, "d": 1, "x0": 2},
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Đạo hàm của hàm số $y = \\sin(2x)$ là:",
                "options": ["$\\cos(2x)$", "$2\\cos(2x)$", "$-2\\cos(2x)$", "$2\\sin(2x)$"],
                "correct_index": 1,
                "explanation_markdown": "$(\\sin u)' = u'\\cos u = 2\\cos(2x)$.",
            }
        ],
    },
    {
        "id": "math-11-cd-4",
        "subject_id": "math",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương VIII: Quan hệ vuông góc trong không gian",
        "title": "Hai mặt phẳng vuông góc, Khoảng cách & Hình chóp (Lab 3D)",
        "summary": "Điều kiện hai mặt phẳng vuông góc, góc nhị diện và khoảng cách trong không gian 3D.",
        "sim_type": "geometry_3d",
        "sim_config": {
            "defaultPrompt": "Cho hình chóp S.ABCD có đáy ABCD là hình vuông cạnh a, SA vuông góc với (ABCD) và SA = a*sqrt(2). Gọi M là trung điểm của SC. Dựng thiết diện của hình chóp cắt bởi mặt phẳng (ABM) và tính khoảng cách từ A đến (SBC)."
        },
        "sort_order": 13,
        "theory_markdown": """### I. Mục tiêu bài học
- Chứng minh hai mặt phẳng vuông góc và xác định giao tuyến chung vuông góc.
- Tính thể tích khối lăng trụ, khối chóp và khoảng cách trên mô hình 3D.

### II. Kiến thức trọng tâm
- **Hai mặt phẳng vuông góc:** $(P)$ chứa đường thẳng $d$ mà $d \\perp (Q) \\implies (P) \\perp (Q)$.
- **Tính chất quan trọng:** Nếu $(P) \\perp (Q)$ theo giao tuyến $\\Delta$ thì bất kì đường thẳng nào trong $(P)$ vuông góc với $\\Delta$ đều vuông góc với $(Q)$.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Toán 11)",
                "prompt_markdown": "Cho hình chóp $S.ABCD$ đáy hình vuông cạnh $a$, $SA \\perp (ABCD)$, $SA = a\\sqrt{2}$. Chứng minh $(SBC) \\perp (SAB)$ và tính $d(A, (SBC))$.",
                "hint_markdown": "Chứng minh $BC \\perp (SAB)$ suy ra $(SBC) \\perp (SAB)$.",
                "solution_markdown": "Ta có $BC \\perp AB$ và $BC \\perp SA \\implies BC \\perp (SAB) \\implies (SBC) \\perp (SAB)$. Khoảng cách $d(A, (SBC)) = \\frac{a\\sqrt{6}}{3}$.",
                "lab_params": {
                    "problemText": "Cho hình chóp S.ABCD có đáy ABCD là hình vuông cạnh a, SA vuông góc với (ABCD) và SA = a*sqrt(2). Gọi M là trung điểm của SC. Dựng thiết diện của hình chóp cắt bởi mặt phẳng (ABM) và tính khoảng cách từ A đến (SBC)."
                },
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Cho hình chóp $S.ABCD$ đáy hình vuông và $SA \\perp (ABCD)$. Mặt phẳng $(SAC)$ vuông góc với mặt phẳng nào?",
                "options": ["$(SBD)$", "$(SBC)$", "$(SCD)$", "$(SAB)$"],
                "correct_index": 0,
                "explanation_markdown": "Vì $BD \\perp AC$ và $BD \\perp SA \\implies BD \\perp (SAC) \\implies (SBD) \\perp (SAC)$.",
            }
        ],
    },

    # =========================================================================
    # TOÁN LỚP 12 (GDPT 2018, GDPT 2018, CD) — ĐẦY ĐỦ CHƯƠNG TRÌNH
    # =========================================================================
    {
        "id": "math-12-kntt-1",
        "subject_id": "math",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương I: Ứng dụng đạo hàm để khảo sát và vẽ đồ thị hàm số",
        "title": "Tính đơn điệu, Cực trị & Khảo sát hàm bậc ba (Lab 2D)",
        "summary": "Đọc bảng biến thiên, tìm cực trị, GTLN/GTNN trên đoạn [a; b] và tiếp tuyến hàm bậc ba.",
        "sim_type": "cubic_func",
        "sim_config": {"a": 1, "b": 0, "c": -3, "d": 1, "x0": 1.5},
        "sort_order": 10,
        "theory_markdown": """### I. Mục tiêu bài học
- Xét tính đồng biến, nghịch biến và tìm điểm cực đại, cực tiểu của hàm số qua dấu đạo hàm $f'(x)$.
- Khảo sát và vẽ đồ thị hàm số bậc ba $y = ax^3 + bx^2 + cx + d$ ($a \\neq 0$).

### II. Quy trình Khảo sát Hàm bậc ba
1. **Đạo hàm:** $y' = 3ax^2 + 2bx + c$ có $\\Delta' = b^2 - 3ac$.
2. **Điều kiện có 2 cực trị:** $\\Delta' > 0 \\iff b^2 - 3ac > 0$. Khi $\\Delta' \\le 0$, hàm số luôn đơn điệu trên $\\mathbb{R}$.
3. **Tâm đối xứng (Điểm uốn):** $y'' = 6ax + 2b = 0 \\iff x_I = -\\frac{b}{3a}$.
4. **GTLN – GTNN trên đoạn $[\\alpha; \\beta]$:** Tính $f(\\alpha), f(\\beta)$ và $f(x_i)$ tại các điểm tới hạn $x_i \\in (\\alpha; \\beta)$, sau đó so sánh trực tiếp.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Toán 12)",
                "prompt_markdown": "Tìm giá trị cực đại và cực tiểu của hàm số $y = x^3 - 3x + 1$.",
                "hint_markdown": "Giải $y' = 3x^2 - 3 = 0 \\implies x = \\pm 1$. Nạp vào Lab để kiểm tra đồ thị $f(x)$ và $f'(x)$.",
                "solution_markdown": "Hàm số đạt cực đại tại $x = -1$ ($y_{\\text{CĐ}} = 3$) và đạt cực tiểu tại $x = 1$ ($y_{\\text{CT}} = -1$).",
                "lab_params": {"a": 1, "b": 0, "c": -3, "d": 1, "x0": 1.0},
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Hàm số $y = x^3 - 3x^2 + 2$ nghịch biến trên khoảng nào?",
                "options": ["$(0; 2)$", "$(-\\infty; 0)$", "$(2; +\\infty)$", "$(-1; 1)$"],
                "correct_index": 0,
                "explanation_markdown": "$y' = 3x^2 - 6x < 0 \\iff 0 < x < 2$.",
            }
        ],
    },
    {
        "id": "math-12-kntt-2",
        "subject_id": "math",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương II: Vectơ và Hệ trục tọa độ trong không gian",
        "title": "Tọa độ của vectơ & Biểu thức tọa độ trong không gian Oxyz",
        "summary": "Tọa độ điểm, vectơ, tích vô hướng, góc giữa hai vectơ và công thức trọng tâm trong không gian Oxyz.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 11,
        "theory_markdown": """### I. Mục tiêu bài học
- Xác định tọa độ điểm, vectơ trong hệ trục vuông góc $Oxyz$ (3 trục đôi một vuông góc $\\vec{i}, \\vec{j}, \\vec{k}$).
- Tính độ dài vectơ, tích vô hướng, góc giữa hai vectơ và tích có hướng.

### II. Bảng Công thức Tọa độ Oxyz
Cho $\\vec{a} = (a_1; a_2; a_3)$ và $\\vec{b} = (b_1; b_2; b_3)$:
- $\\overrightarrow{AB} = (x_B - x_A; y_B - y_A; z_B - z_A)$ ; $AB = \\sqrt{(x_B-x_A)^2 + (y_B-y_A)^2 + (z_B-z_A)^2}$.
- **Trung điểm $I$ của $AB$:** $I\\left(\\frac{x_A+x_B}{2}; \\frac{y_A+y_B}{2}; \\frac{z_A+z_B}{2}\\right)$.
- **Tích vô hướng:** $\\vec{a}\\cdot\\vec{b} = a_1 b_1 + a_2 b_2 + a_3 b_3$.
- **Tích có hướng:** $[\\vec{a}, \\vec{b}] = (a_2 b_3 - a_3 b_2;\\; a_3 b_1 - a_1 b_3;\\; a_1 b_2 - a_2 b_1)$ (vuông góc với cả $\\vec{a}$ và $\\vec{b}$).

### III. Lưu ý chiếu tọa độ
- Hình chiếu vuông góc của $M(x_0; y_0; z_0)$ lên $(Oxy)$ là $(x_0; y_0; 0)$, lên trục $Ox$ là $(x_0; 0; 0)$ (khuyết thành phần nào thì cho thành phần đó bằng $0$).""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Toán 12)",
                "prompt_markdown": "Trong không gian $Oxyz$, cho $A(1; 2; -1)$, $B(3; -1; 2)$ và $C(2; 2; 5)$. Tìm tọa độ trọng tâm $G$ của $\\triangle ABC$.",
                "hint_markdown": "$G = \\frac{A + B + C}{3}$.",
                "solution_markdown": "$x_G = \\frac{1+3+2}{3} = 2$; $y_G = \\frac{2-1+2}{3} = 1$; $z_G = \\frac{-1+2+5}{3} = 2 \\implies G(2; 1; 2)$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Hình chiếu vuông góc của điểm $M(3; -2; 5)$ lên mặt phẳng $(Oxz)$ là:",
                "options": ["$(3; 0; 5)$", "$(0; -2; 5)$", "$(3; -2; 0)$", "$(3; 2; 5)$"],
                "correct_index": 0,
                "explanation_markdown": "Mặt phẳng $(Oxz)$ có phương trình $y = 0$, giữ nguyên $x$ và $z$, cho $y = 0$.",
            }
        ],
    },
    {
        "id": "math-12-kntt-3",
        "subject_id": "math",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương IV: Nguyên hàm và Tích phân",
        "title": "Nguyên hàm, Tích phân & Ứng dụng tính Diện tích, Thể tích",
        "summary": "Bảng nguyên hàm cơ bản, công thức Newton-Leibniz, diện tích hình phẳng và thể tích khối tròn xoay.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 12,
        "theory_markdown": """### I. Mục tiêu bài học
- Thuộc lòng bảng nguyên hàm cơ bản và tính tích phân bằng công thức Newton – Leibniz.
- Thiết lập đúng tích phân tính diện tích hình phẳng và thể tích khối tròn xoay quanh trục $Ox$.

### II. Bảng Nguyên hàm & Ứng dụng Tích phân
| Hàm số $f(x)$ | Họ nguyên hàm $\\int f(x)\\,dx$ |
| :--- | :--- |
| $x^\\alpha$ ($\\alpha \\neq -1$) | $\\frac{x^{\\alpha+1}}{\\alpha+1} + C$ |
| $\\frac{1}{x}$ | $\\ln|x| + C$ |
| $e^x$ / $a^x$ | $e^x + C$ / $\\frac{a^x}{\\ln a} + C$ |
| $\\sin x$ / $\\cos x$ | $-\\cos x + C$ / $\\sin x + C$ |

- **Diện tích hình phẳng** giới hạn bởi $y=f(x), y=g(x), x=a, x=b$: $S = \\int_a^b |f(x) - g(x)|\\,dx$.
- **Thể tích khối tròn xoay** quay quanh $Ox$: $V = \\pi \\int_a^b [f(x)]^2\\,dx$ (chú ý luôn có hệ số $\\pi$ và bình phương $f(x)$!).""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Toán 12)",
                "prompt_markdown": "Tính thể tích khối tròn xoay khi quay hình phẳng giới hạn bởi $y = x^2$, trục $Ox$, $x = 0, x = 2$ quanh trục $Ox$.",
                "hint_markdown": "Áp dụng $V = \\pi \\int_0^2 (x^2)^2\\,dx$.",
                "solution_markdown": "$V = \\pi \\int_0^2 x^4\\,dx = \\pi \\left.\\frac{x^5}{5}\\right|_0^2 = \\frac{32\\pi}{5}$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Cho $\\int_1^3 f(x)\\,dx = 5$. Giá trị của $\\int_1^3 [2f(x) + 1]\\,dx$ bằng:",
                "options": ["$11$", "$12$", "$10$", "$7$"],
                "correct_index": 1,
                "explanation_markdown": "$2\\int_1^3 f(x)\\,dx + \\int_1^3 1\\,dx = 2(5) + (3 - 1) = 12$.",
            }
        ],
    },
    {
        "id": "math-12-kntt-4",
        "subject_id": "math",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương V: Phương pháp tọa độ trong không gian",
        "title": "Phương trình mặt phẳng, đường thẳng và mặt cầu trong Oxyz",
        "summary": "Vectơ pháp tuyến mặt phẳng, VTCP đường thẳng, khoảng cách và phương trình mặt cầu tâm I bán kính R.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 13,
        "theory_markdown": """### I. Mục tiêu bài học
- Viết phương trình mặt phẳng, phương trình tham số/chính tắc đường thẳng và phương trình mặt cầu trong $Oxyz$.
- Xét vị trí tương đối giữa mặt phẳng và mặt cầu thông qua so sánh $d(I, (P))$ và $R$.

### II. Công thức trọng tâm Oxyz
1. **Mặt phẳng $(P): Ax + By + Cz + D = 0$** có VTPT $\\vec{n} = (A; B; C)$.
   - Khoảng cách: $d(M_0, (P)) = \\frac{|Ax_0 + By_0 + Cz_0 + D|}{\\sqrt{A^2 + B^2 + C^2}}$.
2. **Đường thẳng $d$ đi qua $M_0(x_0; y_0; z_0)$ có VTCP $\\vec{u} = (a; b; c)$:**
   $$\\frac{x - x_0}{a} = \\frac{y - y_0}{b} = \\frac{z - z_0}{c} \\qquad (a,b,c \\neq 0)$$
3. **Mặt cầu $(S)$ tâm $I(a;b;c)$ bán kính $R$:** $(x-a)^2 + (y-b)^2 + (z-c)^2 = R^2$.
   - Nếu $d(I, (P)) < R$: $(P)$ cắt $(S)$ theo đường tròn bán kính $r = \\sqrt{R^2 - d^2}$.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Toán 12)",
                "prompt_markdown": "Viết phương trình mặt cầu tâm $I(1; -2; 3)$ và tiếp xúc với mặt phẳng $(P): 2x - y + 2z + 1 = 0$.",
                "hint_markdown": "Mặt cầu tiếp xúc với $(P)$ nên bán kính $R = d(I, (P))$.",
                "solution_markdown": "$R = \\frac{|2(1) - (-2) + 2(3) + 1|}{\\sqrt{2^2 + (-1)^2 + 2^2}} = \\frac{11}{3}$. Phương trình: $(x-1)^2 + (y+2)^2 + (z-3)^2 = \\frac{121}{9}$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Mặt cầu $(x - 2)^2 + (y + 1)^2 + z^2 = 9$ có tâm và bán kính là:",
                "options": ["$I(2; -1; 0), R = 3$", "$I(-2; 1; 0), R = 3$", "$I(2; -1; 0), R = 9$", "$I(2; 1; 0), R = 3$"],
                "correct_index": 0,
                "explanation_markdown": "Đổi dấu trong ngoặc được tâm $I(2; -1; 0)$ và $R = \\sqrt{9} = 3$.",
            }
        ],
    },
    # GDPT 2018 & CD Toán 12
    {
        "id": "math-12-ctst-1",
        "subject_id": "math",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương I: Ứng dụng đạo hàm để khảo sát hàm số",
        "title": "Đường tiệm cận, Cực trị & Khảo sát đồ thị hàm số (Lab 2D)",
        "summary": "Tìm tiệm cận đứng, tiệm cận ngang, tiệm cận xiên và khảo sát đồ thị hàm bậc ba.",
        "sim_type": "cubic_func",
        "sim_config": {"a": -1, "b": 3, "c": 0, "d": -2, "x0": 1},
        "sort_order": 10,
        "theory_markdown": """### I. Mục tiêu bài học
- Tìm đường tiệm cận đứng, ngang, xiên của đồ thị hàm phân thức.
- Khảo sát và vẽ đồ thị hàm số bậc ba trên Lab 2D.

### II. Định nghĩa Đường tiệm cận
- **Tiệm cận ngang $y = y_0$:** $\\lim_{x \\to +\\infty} f(x) = y_0$ hoặc $\\lim_{x \\to -\\infty} f(x) = y_0$.
- **Tiệm cận đứng $x = x_0$:** Một trong các giới hạn $\\lim_{x \\to x_0^+} f(x)$ hoặc $\\lim_{x \\to x_0^-} f(x)$ bằng $\\pm\\infty$.
- **Tiệm cận xiên $y = ax + b$:** $\\lim_{x \\to \\pm\\infty} [f(x) - (ax + b)] = 0$.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Toán 12)",
                "prompt_markdown": "Tìm cực trị và điểm uốn của đồ thị hàm số $y = -x^3 + 3x^2 - 2$.",
                "hint_markdown": "Nạp hệ số $a=-1, b=3, c=0, d=-2$ vào Lab để xem điểm uốn tại $x_0 = 1$.",
                "solution_markdown": "$y' = -3x^2 + 6x = 0 \\iff x = 0$ (CT, $y=-2$) hoặc $x = 2$ (CĐ, $y=2$). Điểm uốn $I(1; 0)$.",
                "lab_params": {"a": -1, "b": 3, "c": 0, "d": -2, "x0": 1},
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Tiệm cận ngang của đồ thị hàm số $y = \\frac{2x - 1}{x + 3}$ là:",
                "options": ["$x = -3$", "$y = 2$", "$y = -\\frac{1}{3}$", "$y = -3$"],
                "correct_index": 1,
                "explanation_markdown": "$\\lim_{x \\to \\pm\\infty} \\frac{2x-1}{x+3} = 2 \\implies$ TCN $y = 2$.",
            }
        ],
    },
    {
        "id": "math-12-ctst-2",
        "subject_id": "math",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương II: Vectơ và Hệ tọa độ trong không gian",
        "title": "Hệ tọa độ Oxyz & Biểu diễn tọa độ điểm, vectơ",
        "summary": "Quy tắc hình hộp, tọa độ điểm đối xứng, hình chiếu và ứng dụng tọa độ giải bài toán thực tế.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 11,
        "theory_markdown": """### I. Mục tiêu bài học
- Xác định tọa độ các đỉnh hình hộp, tứ diện khi đặt vào hệ trục $Oxyz$.
- Tính góc giữa hai vectơ bằng công thức $\\cos(\\vec{u}, \\vec{v}) = \\frac{\\vec{u} \\cdot \\vec{v}}{|\\vec{u}|\\cdot|\\vec{v}|}$.

### II. Quy tắc Hình hộp & Đối xứng
- Cho hình bình hành $ABCD$: $\\overrightarrow{AB} = \\overrightarrow{DC} \\implies D = A + C - B$.
- Điểm đối xứng của $M(x; y; z)$ qua gốc $O$ là $(-x; -y; -z)$; qua mặt phẳng $(Oxy)$ là $(x; y; -z)$.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Toán 12)",
                "prompt_markdown": "Cho $A(1; 0; 2)$, $B(2; 1; 0)$, $C(0; -1; 3)$. Tìm tọa độ điểm $D$ để $ABCD$ là hình bình hành.",
                "hint_markdown": "Dùng đẳng thức $\\overrightarrow{AB} = \\overrightarrow{DC}$ hay $D = A + C - B$.",
                "solution_markdown": "$D = (1+0-2;\\; 0-1-1;\\; 2+3-0) = (-1; -2; 5)$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Độ dài của vectơ $\\vec{u} = (2; -2; 1)$ là:",
                "options": ["$1$", "$3$", "$5$", "$9$"],
                "correct_index": 1,
                "explanation_markdown": "$|\\vec{u}| = \\sqrt{2^2 + (-2)^2 + 1^2} = \\sqrt{9} = 3$.",
            }
        ],
    },
    {
        "id": "math-12-ctst-3",
        "subject_id": "math",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương IV: Nguyên hàm. Tích phân",
        "title": "Tích phân & Diện tích hình phẳng giới hạn bởi các đường cong",
        "summary": "Tính diện tích hình phẳng giới hạn bởi hai đồ thị và thể tích vật thể có thiết diện S(x).",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 12,
        "theory_markdown": """### I. Mục tiêu bài học
- Tính diện tích hình phẳng và thể tích vật thể bằng tích phân xác định.

### II. Công thức mở rộng
- **Thể tích vật thể có diện tích thiết diện $S(x)$** vuông góc $Ox$ với $x \\in [a; b]$:
  $$V = \\int_a^b S(x)\\,dx$$
- **Chú ý khi tính $S = \\int_a^b |f(x) - g(x)|\\,dx$:** Cần giải $f(x) = g(x)$ tìm các nghiệm $c \\in (a; b)$ để tách dấu giá trị tuyệt đối từng đoạn trước khi bấm máy hoặc tính nguyên hàm.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Toán 12)",
                "prompt_markdown": "Tính diện tích hình phẳng giới hạn bởi $y = x^2$ và $y = x + 2$.",
                "hint_markdown": "Tìm hoành độ giao điểm $x^2 = x + 2 \\iff x = -1, x = 2$.",
                "solution_markdown": "$S = \\int_{-1}^2 |x + 2 - x^2|\\,dx = \\left.\\left(\\frac{x^2}{2} + 2x - \\frac{x^3}{3}\\right)\\right|_{-1}^2 = \\frac{9}{2}$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Diện tích hình phẳng giới hạn bởi $y = e^x$, trục $Ox$, $x = 0$ và $x = 1$ bằng:",
                "options": ["$e$", "$e - 1$", "$e + 1$", "$1$"],
                "correct_index": 1,
                "explanation_markdown": "$S = \\int_0^1 e^x\\,dx = e^1 - e^0 = e - 1$.",
            }
        ],
    },
    {
        "id": "math-12-ctst-4",
        "subject_id": "math",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương VI: Xác suất có điều kiện",
        "title": "Xác suất có điều kiện, Công thức xác suất toàn phần & Bayes",
        "summary": "Tính P(A|B), sử dụng sơ đồ cây xác suất toàn phần và công thức Bayes.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 13,
        "theory_markdown": """### I. Mục tiêu bài học
- Hiểu rõ ý nghĩa của xác suất có điều kiện $P(A|B)$ (tỉ lệ xảy ra $A$ khi đã biết $B$ xảy ra).
- Vận dụng sơ đồ hình cây để lập công thức xác suất toàn phần và công thức Bayes.

### II. Các công thức Xác suất 12
- **Xác suất có điều kiện:** $P(A|B) = \\frac{P(A \\cap B)}{P(B)}$ ($P(B) > 0$).
- **Công thức nhân:** $P(A \\cap B) = P(B) \\cdot P(A|B)$.
- **Xác suất toàn phần:** $P(B) = P(A)P(B|A) + P(\\overline{A})P(B|\\overline{A})$.
- **Công thức Bayes:** $P(A|B) = \\frac{P(A)P(B|A)}{P(B)}$.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Toán 12)",
                "prompt_markdown": "Một nhà máy có 2 phân xưởng I (60% sản lượng, tỉ lệ phế phẩm 2%) và II (40% sản lượng, tỉ lệ phế phẩm 3%). Chọn ngẫu nhiên 1 sản phẩm. Tính xác suất sản phẩm đó là phế phẩm.",
                "hint_markdown": "Dùng công thức xác suất toàn phần $P(B) = P(A_1)P(B|A_1) + P(A_2)P(B|A_2)$.",
                "solution_markdown": "$P(B) = 0{,}6 \\cdot 0{,}02 + 0{,}4 \\cdot 0{,}03 = 0{,}012 + 0{,}012 = 0{,}024 = 2{,}4\\%$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Cho $P(B) = 0{,}5$ và $P(A \\cap B) = 0{,}2$. Giá trị $P(A|B)$ bằng:",
                "options": ["$0{,}1$", "$0{,}4$", "$0{,}7$", "$0{,}25$"],
                "correct_index": 1,
                "explanation_markdown": "$P(A|B) = \\frac{0{,}2}{0{,}5} = 0{,}4$.",
            }
        ],
    },
    {
        "id": "math-12-cd-1",
        "subject_id": "math",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương I: Ứng dụng đạo hàm để khảo sát và vẽ đồ thị hàm số",
        "title": "Khảo sát sự biến thiên, cực trị & đồ thị hàm số (Lab 2D)",
        "summary": "Đọc bảng biến thiên, tương giao đồ thị và phương trình tiếp tuyến hàm bậc ba.",
        "sim_type": "cubic_func",
        "sim_config": {"a": 1, "b": -3, "c": 0, "d": 2, "x0": 2},
        "sort_order": 10,
        "theory_markdown": """### I. Mục tiêu bài học
- Khảo sát đầy đủ hàm số bậc ba và hàm phân thức bậc nhất/bậc nhất, bậc hai/bậc nhất.
- Biện luận số nghiệm phương trình $f(x) = m$ bằng đồ thị tương giao.

### II. Phương pháp Tương giao đồ thị
Số nghiệm của phương trình $f(x) = m$ chính là **số giao điểm** của đồ thị $(C): y = f(x)$ và đường thẳng nằm ngang $y = m$.
- Nếu $y_{\\text{CT}} < m < y_{\\text{CĐ}}$ thì phương trình bậc ba có **3 nghiệm thực phân biệt**.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Toán 12)",
                "prompt_markdown": "Tìm $m$ để phương trình $x^3 - 3x^2 + 2 = m$ có 3 nghiệm phân biệt.",
                "hint_markdown": "Nạp $a=1, b=-3, c=0, d=2$ vào Lab, tìm giá trị cực đại và cực tiểu của đồ thị.",
                "solution_markdown": "Đồ thị có $y_{\\text{CĐ}} = 2$ (tại $x=0$) và $y_{\\text{CT}} = -2$ (tại $x=2$). Phương trình có 3 nghiệm phân biệt $\\iff -2 < m < 2$.",
                "lab_params": {"a": 1, "b": -3, "c": 0, "d": 2, "x0": 2},
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Số giao điểm của đồ thị $y = x^3 - 3x + 1$ với trục hoành là:",
                "options": ["$0$", "$1$", "$2$", "$3$"],
                "correct_index": 3,
                "explanation_markdown": "Vì $y_{\\text{CĐ}} = 3 > 0$ và $y_{\\text{CT}} = -1 < 0$ trái dấu nhau nên cắt trục $Ox$ tại 3 điểm.",
            }
        ],
    },
    {
        "id": "math-12-cd-2",
        "subject_id": "math",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương III: Các số đặc trưng đo mức độ phân tán cho mẫu số liệu ghép nhóm",
        "title": "Khoảng biến thiên, Khoảng tứ phân vị, Phương sai & Độ lệch chuẩn",
        "summary": "Tính tứ phân vị Q1, Q3, khoảng tứ phân vị ΔQ và phương sai s² của mẫu số liệu ghép nhóm.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 11,
        "theory_markdown": """### I. Mục tiêu bài học
- Tính được khoảng biến thiên $R$, khoảng tứ phân vị $\\Delta_Q = Q_3 - Q_1$, phương sai $s^2$ và độ lệch chuẩn $s$.
- So sánh độ đồng đều của hai mẫu số liệu dựa trên độ lệch chuẩn $s$ ($s$ càng nhỏ số liệu càng đồng đều).

### II. Công thức Mẫu số liệu ghép nhóm
- **Khoảng biến thiên:** $R = a_{k+1} - a_1$ (hiệu đầu mút lớn nhất và nhỏ nhất).
- **Tứ phân vị thứ $r$ ($Q_1, Q_2, Q_3$):**
  $$Q_r = u_m + \\frac{\\frac{rn}{4} - C}{n_m}(u_{m+1} - u_m)$$
- **Phương sai & Độ lệch chuẩn:** $s^2 = \\frac{1}{n}\\sum_{i=1}^k n_i(c_i - \\bar{x})^2$, $s = \\sqrt{s^2}$.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Toán 12)",
                "prompt_markdown": "Một mẫu số liệu ghép nhóm có phương sai $s^2 = 6{,}25$. Tính độ lệch chuẩn $s$.",
                "hint_markdown": "Độ lệch chuẩn $s = \\sqrt{s^2}$.",
                "solution_markdown": "$s = \\sqrt{6{,}25} = 2{,}5$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Đại lượng nào dùng để đo mức độ phân tán của nửa giữa mẫu số liệu, ít bị ảnh hưởng bởi giá trị ngoại lệ?",
                "options": ["Khoảng biến thiên $R$", "Khoảng tứ phân vị $\\Delta_Q$", "Số trung bình $\\bar{x}$", "Mốt $M_0$"],
                "correct_index": 1,
                "explanation_markdown": "Khoảng tứ phân vị $\\Delta_Q = Q_3 - Q_1$ chỉ xét 50% dữ liệu ở giữa nên không bị nhiễu bởi giá trị quá lớn/nhỏ.",
            }
        ],
    },
    {
        "id": "math-12-cd-3",
        "subject_id": "math",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương IV: Nguyên hàm. Tích phân",
        "title": "Nguyên hàm các hàm sơ cấp & Tích phân xác định",
        "summary": "Tính nguyên hàm bằng phương pháp phân tích, đổi biến cơ bản và ứng dụng tính quãng đường chuyển động.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 12,
        "theory_markdown": """### I. Mục tiêu bài học
- Tính đúng nguyên hàm có hệ số $ax + b$: $\\int f(ax+b)\\,dx = \\frac{1}{a} F(ax+b) + C$.
- Giải bài toán thực tế liên hệ giữa gia tốc $a(t)$, vận tốc $v(t)$ và quãng đường $S$.

### II. Công thức Chuyển động bằng Tích phân
$$v(t) = \\int a(t)\\,dt \\qquad ; \\qquad S = \\int_{t_1}^{t_2} |v(t)|\\,dt$$
*(Lưu ý kiểm tra xem vật có đổi chiều chuyển động $v(t) = 0$ trong $[t_1; t_2]$ hay không!)*""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Toán 12)",
                "prompt_markdown": "Một ô tô đang chạy với vận tốc $12\\text{ m/s}$ thì hãm phanh, chuyển động chậm dần đều với $v(t) = 12 - 3t\\text{ (m/s)}$. Tính quãng đường ô tô đi được từ lúc hãm phanh đến khi dừng hẳn.",
                "hint_markdown": "Ô tô dừng hẳn khi $v(t) = 0 \\implies t = 4\\text{ s}$. Tính $S = \\int_0^4 (12 - 3t)\\,dt$.",
                "solution_markdown": "$S = \\int_0^4 (12 - 3t)\\,dt = \\left.\\left(12t - \\frac{3}{2}t^2\\right)\\right|_0^4 = 48 - 24 = 24\\text{ m}$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Nguyên hàm của hàm số $f(x) = \\cos(3x)$ là:",
                "options": ["$3\\sin(3x) + C$", "$\\frac{1}{3}\\sin(3x) + C$", "$-\\frac{1}{3}\\sin(3x) + C$", "$\\sin(3x) + C$"],
                "correct_index": 1,
                "explanation_markdown": "$\\int \\cos(ax)\\,dx = \\frac{1}{a}\\sin(ax) + C = \\frac{1}{3}\\sin(3x) + C$.",
            }
        ],
    },
    {
        "id": "math-12-cd-4",
        "subject_id": "math",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương V: Phương trình mặt phẳng, đường thẳng, mặt cầu trong không gian",
        "title": "Phương trình đường thẳng & Góc, Khoảng cách trong không gian Oxyz",
        "summary": "Tính góc giữa 2 đường thẳng, đường thẳng - mặt phẳng, 2 mặt phẳng và khoảng cách trong Oxyz.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 13,
        "theory_markdown": """### I. Mục tiêu bài học
- Tính được 3 loại góc trong không gian $Oxyz$ bằng công thức tích vô hướng.
- Xét vị trí tương đối hai đường thẳng (chéo nhau, cắt nhau, song song, trùng nhau).

### II. Bảng công thức Góc trong Oxyz
| Loại góc | Công thức ($0^\\circ \\le \\varphi \\le 90^\\circ$) |
| :--- | :--- |
| Góc giữa 2 đường thẳng ($\\vec{u}_1, \\vec{u}_2$) | $\\cos\\varphi = \\frac{|\\vec{u}_1 \\cdot \\vec{u}_2|}{|\\vec{u}_1|\\cdot|\\vec{u}_2|}$ |
| Góc giữa 2 mặt phẳng ($\\vec{n}_1, \\vec{n}_2$) | $\\cos\\varphi = \\frac{|\\vec{n}_1 \\cdot \\vec{n}_2|}{|\\vec{n}_1|\\cdot|\\vec{n}_2|}$ |
| Góc giữa đường thẳng ($\\vec{u}$) và mặt phẳng ($\\vec{n}$) | $\\sin\\varphi = \\frac{|\\vec{u} \\cdot \\vec{n}|}{|\\vec{u}|\\cdot|\\vec{n}|}$ (**dùng $\\sin$, không phải $\\cos$!**) |""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Toán 12)",
                "prompt_markdown": "Tính góc giữa đường thẳng $d$ có VTCP $\\vec{u} = (1; 1; 0)$ và mặt phẳng $(Oxy)$.",
                "hint_markdown": "$(Oxy)$ có VTPT $\\vec{k} = (0; 0; 1)$. Áp dụng công thức $\\sin\\varphi$.",
                "solution_markdown": "$\\sin\\varphi = \\frac{|1\\cdot 0 + 1\\cdot 0 + 0\\cdot 1|}{\\sqrt{2}\\cdot 1} = 0 \\implies \\varphi = 0^\\circ$ (đường thẳng song song/nằm trong $(Oxy)$).",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Để tính góc $\\varphi$ giữa đường thẳng có VTCP $\\vec{u}$ và mặt phẳng có VTPT $\\vec{n}$, ta dùng công thức nào?",
                "options": ["$\\cos\\varphi = \\frac{|\\vec{u}\\cdot\\vec{n}|}{|\\vec{u}||\\vec{n}|}$", "$\\sin\\varphi = \\frac{|\\vec{u}\\cdot\\vec{n}|}{|\\vec{u}||\\vec{n}|}$", "$\\tan\\varphi = \\frac{|\\vec{u}\\cdot\\vec{n}|}{|\\vec{u}||\\vec{n}|}$", "$\\sin\\varphi = \\frac{\\vec{u}\\cdot\\vec{n}}{|\\vec{u}||\\vec{n}|}$"],
                "correct_index": 1,
                "explanation_markdown": "Góc giữa đường và mặt phụ với góc giữa $\\vec{u}$ và $\\vec{n}$ nên dùng $\\sin\\varphi$ và luôn lấy trị tuyệt đối ở tử.",
            }
        ],
    },
]

from .curriculum_math_10 import MATH_10_TOPICS
from .curriculum_math_11 import MATH_11_TOPICS
from .curriculum_math_12 import MATH_12_TOPICS

MATH_CURRICULUM.extend(MATH_10_TOPICS + MATH_11_TOPICS + MATH_12_TOPICS)

