"""
Hóa học 11 — Tài liệu học tập chuẩn GDPT 2018 (8 chuyên đề trọng tâm: Chương I – Chương VI).
Chuẩn hóa danh pháp IUPAC, KaTeX, sơ đồ trực quan và Định dạng đề thi Tốt nghiệp THPT từ 2025.
"""
from __future__ import annotations

from typing import Any, Dict, List

LessonSpec = Dict[str, Any]


def _mc(
    prompt: str,
    options: List[str],
    correct_index: int,
    explanation: str,
) -> Dict[str, Any]:
    return {
        "question_type": "multiple_choice",
        "prompt_markdown": prompt,
        "options": options,
        "correct_index": correct_index,
        "explanation_markdown": explanation,
    }


def _tf(
    prompt: str,
    statements: List[str],
    values: List[bool],
    explanation: str,
) -> Dict[str, Any]:
    return {
        "question_type": "true_false",
        "prompt_markdown": prompt,
        "options": statements,
        "correct_index": None,
        "correct_answer_json": {"values": values},
        "explanation_markdown": explanation,
    }


def _sa(
    prompt: str,
    accepted: List[str],
    numeric_value: float,
    explanation: str,
    unit: str = "",
    tolerance: float = 0.01,
) -> Dict[str, Any]:
    placeholder = f"VD: {accepted[0]}" if accepted else "Nhập số"
    return {
        "question_type": "short_answer",
        "prompt_markdown": prompt,
        "options": {"unit": unit, "placeholder": placeholder},
        "correct_index": None,
        "correct_answer_json": {
            "accepted": accepted,
            "numeric_value": float(numeric_value),
            "tolerance": float(tolerance),
        },
        "explanation_markdown": explanation,
    }


CHEM_11_TOPICS: List[LessonSpec] = [
    # =========================================================================
    # BÀI 1: KHÁI NIỆM CÂN BẰNG HÓA HỌC, HẰNG SỐ KC & NGUYÊN LÍ LE CHATELIER
    # =========================================================================
    {
        "id": "chem-11-kntt-1",
        "subject_id": "chemistry",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương I: Cân bằng hóa học",
        "title": "Khái niệm cân bằng hóa học, Hằng số KC & Nguyên lí Le Chatelier",
        "summary": "Phản ứng thuận nghịch, trạng thái cân bằng động, biểu thức hằng số cân bằng KC và vận dụng nguyên lí chuyển dịch cân bằng Le Chatelier (T, P, C).",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1101,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Sau khi học xong chuyên đề này, em sẽ nắm chắc nền tảng động lực học của các phản ứng thuận nghịch:
> - Phân biệt rõ phản ứng một chiều, phản ứng thuận nghịch và bản chất của **trạng thái cân bằng động** ($v_t = v_n \neq 0$).
> - Viết đúng biểu thức và tính thành thạo **hằng số cân bằng $K_C$** (đặc biệt biết loại bỏ chất rắn ra khỏi biểu thức cân bằng dị thể).
> - Vận dụng nhuần nhuyễn **nguyên lí chuyển dịch cân bằng Le Chatelier** ($T, P, C$) để tối ưu hiệu suất các quá trình công nghiệp lớn (Haber–Bosch, sản xuất $\text{H}_2\text{SO}_4$).

![Sơ đồ đồ thị tốc độ phản ứng đạt cân bằng động và nguyên lí chuyển dịch cân bằng Le Chatelier](/diagrams/chemistry/chem-11-kntt-1.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** **Bản chất của Cân bằng động:** Trong một phản ứng thuận nghịch ($a\text{A} + b\text{B} \rightleftharpoons c\text{C} + d\text{D}$) xảy ra trong bình kín, ban đầu tốc độ chiều thuận ($v_t$) lớn nhất còn chiều nghịch ($v_n = 0$). Theo thời gian, chất đầu giảm khiến $v_t$ giảm dần, sản phẩm tăng khiến $v_n$ tăng dần cho tới khi **$v_t = v_n > 0$**. Lúc này phản ứng **không dừng lại** mà hai chiều diễn ra cùng tốc độ, giống như một cửa hàng có số người bước vào mỗi phút bằng đúng số người bước ra nên tổng số khách bên trong không đổi!

#### 2.1. Biểu thức Hằng số cân bằng $K_C$

Với phản ứng thuận nghịch đồng thể $a\text{A}(g) + b\text{B}(g) \rightleftharpoons c\text{C}(g) + d\text{D}(g)$:

Biểu thức hằng số cân bằng $K_C$ theo nồng độ mol:
$$K_C = \frac{[\text{C}]^c \cdot [\text{D}]^d}{[\text{A}]^a \cdot [\text{B}]^b}$$

Trạng thái cân bằng động và quy tắc loại chất rắn:
$$v_{\text{thuận}} = v_{\text{nghịch}} > 0, \qquad \text{CaCO}_3(s) \rightleftharpoons \text{CaO}(s) + \text{CO}_2(g) \implies K_C = [\text{CO}_2]$$

- **Ý nghĩa của $K_C$:** $K_C$ càng lớn thì phản ứng thuận xảy ra càng triệt để (tỉ lệ sản phẩm ở trạng thái cân bằng càng cao).
- **Quy tắc bất biến:** $K_C$ chỉ phụ thuộc vào **bản chất phản ứng và nhiệt độ $T$**; không phụ thuộc nồng độ ban đầu, áp suất hay chất xúc tác!

#### 2.2. Nguyên lí Chuyển dịch cân bằng Le Chatelier

> **[Công thức trọng tâm]** **Phát biểu Le Chatelier:** *"Một phản ứng thuận nghịch đang ở trạng thái cân bằng, khi chịu một tác động từ bên ngoài (biến đổi nồng độ, áp suất hoặc nhiệt độ), cân bằng sẽ chuyển dịch theo chiều **làm giảm** tác động bên ngoài đó."*

| Yếu tố tác động | Chiều chuyển dịch cân bằng | Giải thích ngắn gọn & Ví dụ điển hình |
| :--- | :--- | :--- |
| **Tăng nồng độ** một chất | Chiều **làm giảm** nồng độ chất đó | Thêm $\text{N}_2$ hoặc tách bớt $\text{NH}_3$ hóa lỏng $\to$ chuyển dịch theo chiều thuận |
| **Tăng áp suất $P$** (nén bình) | Chiều **giảm tổng số mol khí** ($\Delta n_{\text{khí}} < 0$) | $\text{N}_2 + 3\text{H}_2 \rightleftharpoons 2\text{NH}_3$ ($4 \to 2$ mol khí): tăng $P$ chạy theo chiều thuận |
| **Giảm áp suất $P$** (giãn bình) | Chiều **tăng tổng số mol khí** ($\Delta n_{\text{khí}} > 0$) | Nếu $\Delta n_{\text{khí}} = 0$ (như $\text{H}_2 + \text{I}_2 \rightleftharpoons 2\text{HI}$): thay đổi $P$ **không** làm chuyển dịch! |
| **Tăng nhiệt độ $T$** | Chiều **thu nhiệt** ($\Delta_r H^\circ > 0$) | Nung nóng $\text{N}_2\text{O}_4 \rightleftharpoons 2\text{NO}_2$ ($\Delta_r H^\circ > 0$) tạo thêm khí nâu đỏ $\text{NO}_2$ |
| **Giảm nhiệt độ $T$** | Chiều **tỏa nhiệt** ($\Delta_r H^\circ < 0$) | Hạ $T$ giúp tăng hiệu suất tổng hợp $\text{NH}_3$, $\text{SO}_3$ (nhưng quá thấp làm tốc độ quá chậm) |
| **Thêm chất xúc tác** | **KHÔNG làm chuyển dịch cân bằng** | Tăng $v_t$ và $v_n$ lên số lần như nhau, chỉ giúp hệ **nhanh đạt trạng thái cân bằng** |

### 3. Phân dạng bài tập & Phương pháp giải

#### Dạng 1: Viết biểu thức $K_C$ và nhận xét tính chất cân bằng
- **Nhận diện:** Cho phương trình thuận nghịch kèm trạng thái $(g), (aq), (s), (l)$.
- **Các bước giải:** Bước 1: Kiểm tra hệ số cân bằng phương trình $\to$ Bước 2: Gạch bỏ mọi **chất rắn $(s)$** (và dung môi nước lỏng dư) $\to$ Bước 3: Lập tỉ số tích nồng độ vế phải trên vế trái, mỗi nồng độ nâng lên lũy thừa bằng đúng hệ số tỉ lượng.

#### Dạng 2: Dự đoán chiều chuyển dịch cân bằng (Le Chatelier)
- **Nhận diện:** Cho dấu $\Delta_r H^\circ$ và các tác động tăng/giảm $T, P, C$ hoặc thêm chất xúc tác.
- **Các bước giải:** Bước 1: Đếm tổng hệ số chất khí vế trái và vế phải ($\Delta n_{\text{khí}} = n_{\text{sau}} - n_{\text{trước}}$) $\to$ Bước 2: Xác định chiều thuận tỏa nhiệt ($\Delta_r H^\circ < 0$) hay thu nhiệt ($\Delta_r H^\circ > 0$) $\to$ Bước 3: Tra từng tác động theo nguyên lí chống lại sự thay đổi.

#### Dạng 3: Tính $K_C$, nồng độ cân bằng và hiệu suất bằng bảng $3$ dòng
- **Nhận diện:** Cho nồng độ (hoặc số mol và thể tích bình $V$) ban đầu và $1$ dữ kiện tại cân bằng (hoặc cho sẵn $K_C$).
- **Các bước giải:** Bước 1: Đổi mọi số mol sang nồng độ mol $C_M = \dfrac{n}{V}$ $\to$ Bước 2: Kẻ **bảng $3$ dòng (Ban đầu – Phản ứng – Cân bằng)** với ẩn $x$ theo đúng tỉ lệ hệ số phương trình $\to$ Bước 3: Thay dòng Cân bằng vào biểu thức $K_C$ để tìm $K_C$ hoặc giải tìm $x$ và tính hiệu suất $H = \dfrac{C_{\text{pứ}}}{C_{\text{ban đầu}}}\cdot 100\%$ (tính theo chất thiếu!).

> **[Ví dụ minh họa]** **Đề bài:** Cho phản ứng thuận nghịch $\text{N}_2\text{O}_4(g,\text{ không màu}) \rightleftharpoons 2\text{NO}_2(g,\text{ nâu đỏ})$ có $\Delta_r H^\circ_{298} = +58\text{ kJ}$. Dự đoán màu sắc hỗn hợp khí trong bình kín thay đổi thế nào khi: a) Ngâm bình vào nước nóng; b) Nén pít-tông làm tăng áp suất.
> **Phân tích & Lời giải:**
> - **a) Ngâm vào nước nóng (tăng $T$):** Vì chiều thuận có $\Delta_r H^\circ > 0$ (thu nhiệt), khi tăng nhiệt độ cân bằng chuyển dịch theo chiều thuận tạo thêm khí $\text{NO}_2$, nên màu nâu đỏ **đậm dần**.
> - **b) Nén pít-tông (tăng $P$):** Vế trái có $1\text{ mol}$ khí, vế phải có $2\text{ mol}$ khí. Tăng áp suất làm cân bằng chuyển dịch theo chiều giảm số mol khí (chiều nghịch) tạo thêm $\text{N}_2\text{O}_4$ không màu, nên sau khi tăng nồng độ tức thời, màu khí **nhạt dần** so với lúc vừa nén.

### 4. Sai lầm cần tránh, Mẹo giải nhanh & Ứng dụng

> **[Bẫy & Sai lầm thường gặp]**
> 1. **Đưa chất rắn vào biểu thức $K_C$ hoặc đếm chất rắn khi xét áp suất:** Nồng độ chất rắn nguyên chất không đổi nên **luôn bị loại bỏ** khỏi $K_C$ và không tính vào $\Delta n_{\text{khí}}$ (VD: $\text{C}(s) + \text{CO}_2(g) \rightleftharpoons 2\text{CO}(g)$ có $1\text{ mol}$ khí trái $\to 2\text{ mol}$ khí phải, $K_C = \dfrac{[\text{CO}]^2}{[\text{CO}_2]}$).
> 2. **Tưởng nhầm xúc tác làm tăng hiệu suất cân bằng:** Xúc tác chỉ làm tăng tốc độ hai chiều như nhau, hoàn toàn **không đổi giá trị $K_C$** và không làm tăng hiệu suất tối đa.
> 3. **Thay số mol $n$ trực tiếp vào $K_C$ khi thể tích bình $V \neq 1\text{ L}$:** Khi $\Delta n_{\text{khí}} \neq 0$, bắt buộc phải chia cho $V$ ra nồng độ mol $C_M$ trước khi tính $K_C$!
> 4. **Nhầm lẫn chiều tỏa/thu nhiệt với dấu $\Delta_r H^\circ$:** Luôn ghi nhớ **$\Delta_r H^\circ < 0$ là chiều thuận TỎA nhiệt**, còn **$\Delta_r H^\circ > 0$ là chiều thuận THU nhiệt**.

> **[Mẹo giải nhanh]**
> - **Khẩu quyết $3$ từ nhớ Le Chatelier:** *"Tăng nhiệt chạy THU ($\Delta H > 0$) – Tăng áp chạy GIẢM mol khí – Xúc tác ĐỨNG YÊN."*
> - **Mẹo đọc nhanh bảng $3$ dòng:** Khi $\Delta n_{\text{khí}} = 0$ (số mol khí hai vế bằng nhau), thể tích bình $V$ tự triệt tiêu sạch trong phân thức $K_C$, nên ta có thể thay thẳng tỉ số số mol vào tính cực nhanh!

> **[Ứng dụng thực tế]** Trong công nghiệp tổng hợp ammonia (**Haber–Bosch**), phản ứng $\text{N}_2 + 3\text{H}_2 \rightleftharpoons 2\text{NH}_3$ tỏa nhiệt và giảm số mol khí nên kĩ sư nén ở áp suất cao ($200\text{ bar}$), liên tục làm lạnh hóa lỏng tách $\text{NH}_3$ ra khỏi hỗn hợp, đồng thời chọn nhiệt độ thỏa hiệp $400\text{–}450^\circ\text{C}$ kết hợp xúc tác bột sắt để vừa đảm bảo tốc độ nhanh vừa đạt hiệu suất kinh tế cao. Cân bằng $\text{CO}_2/\text{HCO}_3^-$ cũng là hệ đệm giữ ổn định $\text{pH} \approx 7{,}4$ trong máu người!""",
        "exercises": [
            {
                "source_label": "Ví dụ 1 · Cơ bản (Chuyển dịch cân bằng Haber–Bosch)",
                "prompt_markdown": r"""Cho cân bằng tổng hợp ammonia trong công nghiệp: $\text{N}_2(g) + 3\text{H}_2(g) \rightleftharpoons 2\text{NH}_3(g)$ với $\Delta_r H^\circ_{298} = -91{,}8\text{ kJ}$. Giải thích chiều chuyển dịch cân bằng khi: a) Tăng áp suất chung của hệ; b) Hạ nhiệt độ vừa phải; c) Làm lạnh hóa lỏng để tách bớt $\text{NH}_3$ ra khỏi hệ; d) Thêm xúc tác bột sắt.""",
                "hint_markdown": r"""**Bình luận tư duy:** Đếm tổng số mol khí hai vế ($1 + 3 = 4$ mol khí so với $2$ mol khí) và chú ý $\Delta_r H^\circ < 0$ nghĩa là chiều thuận tỏa nhiệt.""",
                "solution_markdown": r"""- **a) Tăng áp suất:** Vế trái có $4\text{ mol}$ khí, vế phải có $2\text{ mol}$ khí $\implies$ cân bằng chuyển dịch theo **chiều thuận** (chiều giảm số mol khí), làm tăng hiệu suất tạo $\text{NH}_3$.
- **b) Hạ nhiệt độ:** Do chiều thuận tỏa nhiệt ($\Delta_r H^\circ < 0$) $\implies$ cân bằng chuyển dịch theo **chiều thuận** để bù lại lượng nhiệt mất đi.
- **c) Tách bớt $\text{NH}_3$:** Nồng độ sản phẩm $[\text{NH}_3]$ giảm $\implies$ cân bằng chuyển dịch theo **chiều thuận** để tạo thêm $\text{NH}_3$.
- **d) Thêm xúc tác bột sắt:** Cân bằng **không chuyển dịch**; xúc tác chỉ làm tăng tốc độ hai chiều như nhau giúp hệ nhanh đạt cân bằng.""",
            },
            {
                "source_label": "Ví dụ 2 · Vận dụng (Bảng 3 dòng tính KC và hiệu suất)",
                "prompt_markdown": r"""Cho $0{,}5\text{ mol H}_2$ và $0{,}5\text{ mol I}_2$ vào bình kín dung tích $1\text{ L}$ ở $430^\circ\text{C}$ theo cân bằng: $\text{H}_2(g) + \text{I}_2(g) \rightleftharpoons 2\text{HI}(g)$. Tại trạng thái cân bằng đo được nồng độ $[\text{HI}] = 0{,}8\text{ M}$. Tính hằng số cân bằng $K_C$ và hiệu suất phản ứng.""",
                "hint_markdown": r"""**Bình luận tư duy:** Vì dung tích bình là $1\text{ L}$ nên nồng độ ban đầu bằng đúng số mol. Lập bảng 3 dòng (Ban đầu – Phản ứng – Cân bằng) với ẩn $x$ là nồng độ $\text{H}_2$ đã phản ứng.""",
                "solution_markdown": r"""- **Bước 1 (Lập bảng 3 dòng nồng độ, đơn vị M):**
  - Ban đầu: $[\text{H}_2] = 0{,}5$; $[\text{I}_2] = 0{,}5$; $[\text{HI}] = 0$.
  - Phản ứng: $[\text{H}_2]_{\text{pứ}} = x$; $[\text{I}_2]_{\text{pứ}} = x$; $[\text{HI}]_{\text{tạo}} = 2x$.
  - Cân bằng: $[\text{H}_2] = 0{,}5 - x$; $[\text{I}_2] = 0{,}5 - x$; $[\text{HI}] = 2x$.
- **Bước 2 (Tìm $x$ và nồng độ cân bằng):** Theo đề bài $2x = 0{,}8 \implies x = 0{,}4\text{ M}$.
  Suy ra ở cân bằng: $[\text{H}_2] = [\text{I}_2] = 0{,}5 - 0{,}4 = 0{,}1\text{ M}$ và $[\text{HI}] = 0{,}8\text{ M}$.
- **Bước 3 (Tính $K_C$ và hiệu suất $H$):**
  $$K_C = \frac{[\text{HI}]^2}{[\text{H}_2][\text{I}_2]} = \frac{0{,}8^2}{0{,}1 \cdot 0{,}1} = \frac{0{,}64}{0{,}01} = 64$$
  $$H = \frac{0{,}4}{0{,}5}\cdot 100\% = 80\%$$""",
            },
            {
                "source_label": "Ví dụ 3 · Vận dụng cao (Tìm nồng độ cân bằng từ KC)",
                "prompt_markdown": r"""Ở nhiệt độ $T$, cân bằng $\text{CO}(g) + \text{H}_2\text{O}(g) \rightleftharpoons \text{CO}_2(g) + \text{H}_2(g)$ có hằng số cân bằng $K_C = 4$. Ban đầu nạp vào bình kín hỗn hợp có nồng độ $[\text{CO}]_0 = 0{,}6\text{ M}$ và $[\text{H}_2\text{O}]_0 = 0{,}6\text{ M}$. Tính nồng độ mol của tất cả các chất khi hệ đạt trạng thái cân bằng.""",
                "hint_markdown": r"""**Bình luận tư duy:** Đặt $x$ (M) là nồng độ $\text{CO}$ đã phản ứng ($0 < x < 0{,}6$), thay vào $K_C = 4$ rồi khai căn hai vế sẽ giải cực gọn mà không cần bấm phương trình bậc hai!""",
                "solution_markdown": r"""- Gọi $x\text{ (M)}$ là nồng độ $\text{CO}$ phản ứng ($0 < x < 0{,}6$). Tại trạng thái cân bằng:
  $$[\text{CO}] = [\text{H}_2\text{O}] = 0{,}6 - x\text{ (M)}, \qquad [\text{CO}_2] = [\text{H}_2] = x\text{ (M)}$$
- Thay vào biểu thức hằng số cân bằng $K_C$:
  $$K_C = \frac{[\text{CO}_2][\text{H}_2]}{[\text{CO}][\text{H}_2\text{O}]} = \frac{x^2}{(0{,}6 - x)^2} = 4$$
- Vì $x > 0$ và $0{,}6 - x > 0$, lấy căn bậc hai hai vế:
  $$\frac{x}{0{,}6 - x} = 2 \iff x = 1{,}2 - 2x \iff 3x = 1{,}2 \iff x = 0{,}4\text{ (M)}$$
- **Kết luận:** Ở trạng thái cân bằng, $[\text{CO}] = [\text{H}_2\text{O}] = 0{,}2\text{ M}$ và $[\text{CO}_2] = [\text{H}_2] = 0{,}4\text{ M}$.""",
            },
        ],
        "quiz": [
            _mc(
                r"Yếu tố nào sau đây **không** làm chuyển dịch cân bằng hóa học?",
                ["Nhiệt độ", "Áp suất", "Nồng độ", "Chất xúc tác"],
                3,
                r"Chất xúc tác làm tăng tốc độ phản ứng thuận và nghịch như nhau nên không làm chuyển dịch cân bằng.",
            ),
            _mc(
                r"Biểu thức hằng số cân bằng $K_C$ của phản ứng dị thể $\text{CaCO}_3(s) \rightleftharpoons \text{CaO}(s) + \text{CO}_2(g)$ là:",
                [
                    r"$K_C = \dfrac{[\text{CaO}][\text{CO}_2]}{[\text{CaCO}_3]}$",
                    r"$K_C = [\text{CO}_2]$",
                    r"$K_C = \dfrac{1}{[\text{CO}_2]}$",
                    r"$K_C = [\text{CaO}][\text{CO}_2]$",
                ],
                1,
                r"Các chất rắn $\text{CaCO}_3(s)$ và $\text{CaO}(s)$ không xuất hiện trong biểu thức hằng số cân bằng, nên $K_C = [\text{CO}_2]$.",
            ),
            _mc(
                r"Hằng số cân bằng $K_C$ của một phản ứng thuận nghịch xác định chỉ phụ thuộc vào yếu tố nào sau đây?",
                ["Nồng độ ban đầu của chất tham gia", "Áp suất của hệ", "Nhiệt độ của hệ", "Bản chất chất xúc tác"],
                2,
                r"Với một phản ứng xác định, hằng số cân bằng $K_C$ chỉ phụ thuộc vào nhiệt độ.",
            ),
            _mc(
                r"Cho cân bằng $\text{N}_2\text{O}_4(g,\text{ không màu}) \rightleftharpoons 2\text{NO}_2(g,\text{ nâu đỏ})$ có $\Delta_r H^\circ = +58\text{ kJ}$. Khi ngâm bình kín chứa hệ cân bằng vào nước nóng, màu hỗn hợp khí thay đổi như thế nào?",
                ["Nhạt dần đến mất màu", "Đậm dần lên", "Không thay đổi", "Chuyển sang màu xanh lam"],
                1,
                r"Chiều thuận thu nhiệt ($\Delta_r H^\circ > 0$), nên khi tăng nhiệt độ cân bằng chuyển dịch theo chiều thuận sinh thêm khí $\text{NO}_2$ màu nâu đỏ đậm dần.",
            ),
            _tf(
                r"Xét phản ứng thuận nghịch ở trạng thái cân bằng: $2\text{SO}_2(g) + \text{O}_2(g) \rightleftharpoons 2\text{SO}_3(g) \quad \Delta_r H^\circ = -198\text{ kJ}$.",
                [
                    r"Ở trạng thái cân bằng, tốc độ phản ứng thuận bằng tốc độ phản ứng nghịch.",
                    r"Biểu thức hằng số cân bằng là $K_C = \dfrac{[\text{SO}_3]^2}{[\text{SO}_2]^2 [\text{O}_2]}$.",
                    r"Khi tăng áp suất chung của hệ, cân bằng chuyển dịch theo chiều thuận.",
                    r"Khi tăng nhiệt độ của hệ, cân bằng chuyển dịch theo chiều thuận tạo thêm $\text{SO}_3$.",
                ],
                [True, True, True, False],
                r"a) Đúng (định nghĩa cân bằng động). b) Đúng (định luật tác dụng khối lượng). c) Đúng (chiều thuận giảm từ $3$ mol khí xuống $2$ mol khí). d) Sai (chiều thuận tỏa nhiệt $\Delta_r H^\circ < 0$, tăng nhiệt độ làm cân bằng chạy theo chiều nghịch).",
            ),
            _sa(
                r"Cho cân bằng $\text{H}_2(g) + \text{I}_2(g) \rightleftharpoons 2\text{HI}(g)$ ở $430^\circ\text{C}$. Tại trạng thái cân bằng, nồng độ $[\text{H}_2] = 0{,}2\text{ M}$, $[\text{I}_2] = 0{,}2\text{ M}$ và $[\text{HI}] = 1{,}4\text{ M}$. Giá trị hằng số cân bằng $K_C$ bằng bao nhiêu?",
                ["49"],
                49.0,
                r"$K_C = \dfrac{[\text{HI}]^2}{[\text{H}_2][\text{I}_2]} = \dfrac{1{,}4^2}{0{,}2 \cdot 0{,}2} = \dfrac{1{,}96}{0{,}04} = 49$.",
            ),
            _sa(
                r"Trong bình kín thực hiện cân bằng $\text{N}_2(g) + 3\text{H}_2(g) \rightleftharpoons 2\text{NH}_3(g)$ với nồng độ ban đầu $[\text{N}_2] = 1{,}0\text{ M}$ và $[\text{H}_2] = 3{,}0\text{ M}$. Khi đạt cân bằng đo được $[\text{NH}_3] = 0{,}8\text{ M}$. Hiệu suất tổng hợp $\text{NH}_3$ bằng bao nhiêu phần trăm?",
                ["40"],
                40.0,
                r"Tỉ lệ ban đầu $1 : 3$ đúng hệ số phương trình; $n_{\text{N}_2\text{ pứ}} = \dfrac{0{,}8}{2} = 0{,}4\text{ M} \implies H = \dfrac{0{,}4}{1{,}0}\cdot 100\% = 40\%$.",
                unit="%",
            ),
        ],
    },

    # =========================================================================
    # BÀI 2: SỰ ĐIỆN LI, pH DUNG DỊCH & THỰC HÀNH CHUẨN ĐỘ ACID – BASE (LAB 2D)
    # =========================================================================
    {
        "id": "chem-11-titration",
        "subject_id": "chemistry",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương I: Cân bằng hóa học",
        "title": "Sự điện li, pH dung dịch & Thực hành Chuẩn độ Acid – Base (Lab 2D)",
        "summary": "Chất điện li mạnh/yếu, thuyết Brønsted – Lowry, thủy phân muối, thang pH, chất chỉ thị màu và thực hành chuẩn độ acid – base trên Lab 2D.",
        "has_lab": True,
        "sim_type": "acid_base_titration",
        "sim_config": {"acidConc": 0.1, "acidVol": 25, "baseConc": 0.1, "indicator": "phenolphthalein"},
        "sort_order": 1102,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Sau khi học xong chuyên đề thực hành trọng tâm này, em sẽ nắm vững:
> - Phân biệt chính xác **chất điện li mạnh**, **chất điện li yếu** và **chất không điện li**; vận dụng **thuyết Brønsted – Lowry** để nhận diện acid, base, chất lưỡng tính và giải thích sự thủy phân của các ion muối.
> - Tính thành thạo $\text{pH}$ của dung dịch acid mạnh, base mạnh và dung dịch sau phản ứng trung hòa ở $25^\circ\text{C}$.
> - Thực hiện chuẩn xác thao tác **chuẩn độ Acid – Base trên Lab 2D**, đọc đường cong chuẩn độ pH và chọn đúng chất chỉ thị màu.

![Sơ đồ đường cong chuẩn độ acid mạnh bằng base mạnh và khoảng đổi màu chất chỉ thị](/diagrams/chemistry/chem-11-titration.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** **Thuyết Acid – Base của Brønsted – Lowry:** Không chỉ dừng ở $\text{H}^+$ và $\text{OH}^-$ trong nước, thuyết Brønsted – Lowry định nghĩa tổng quát cực kì trực quan: **Acid** là chất **cho proton ($\text{H}^+$)**, còn **Base** là chất **nhận proton ($\text{H}^+$)**! Nhờ đó ta hiểu ngay vì sao dung dịch muối $\text{Na}_2\text{CO}_3$ làm xanh quỳ tím (do $\text{CO}_3^{2-} + \text{H}_2\text{O} \rightleftharpoons \text{HCO}_3^- + \text{OH}^-$ nhận $\text{H}^+$) và $\text{NH}_4\text{Cl}$ làm đỏ quỳ tím (do $\text{NH}_4^+ + \text{H}_2\text{O} \rightleftharpoons \text{NH}_3 + \text{H}_3\text{O}^+$ nhường $\text{H}^+$)!

#### 2.1. Tích số ion của nước, Thang pH & Công thức Chuẩn độ

Tích số ion của nước ở $25^\circ\text{C}$ và liên hệ $\text{pH}$ – $\text{pOH}$:
$$K_w = [\text{H}^+][\text{OH}^-] = 10^{-14} \implies \text{pH} + \text{pOH} = 14$$

Định nghĩa giá trị $\text{pH}$ và cách tìm ngược nồng độ $[\text{H}^+]$:
$$\text{pH} = -\log[\text{H}^+] \iff [\text{H}^+] = 10^{-\text{pH}}$$

Công thức chuẩn độ Acid mạnh – Base mạnh đơn chức tại điểm tương đương:
$$n_{\text{H}^+} = n_{\text{OH}^-} \iff C_a \cdot V_a = C_b \cdot V_b \implies V_{\text{tđ}} = \frac{C_a \cdot V_a}{C_b}$$

#### 2.2. Phân loại Chất điện li, Thủy phân muối & Chất chỉ thị màu

| Phân loại / Muối | Bản chất trong dung dịch nước | Ví dụ điển hình & Môi trường pH |
| :--- | :--- | :--- |
| **Chất điện li mạnh** ($\rightarrow$) | Phân li **hoàn toàn** thành ion | $\text{HCl, HNO}_3, \text{H}_2\text{SO}_4$; $\text{NaOH, KOH, Ba(OH)}_2$; hầu hết muối tan |
| **Chất điện li yếu** ($\rightleftharpoons$) | Phân li **một phần**, tồn tại cân bằng ion | $\text{CH}_3\text{COOH, HF, HClO, H}_2\text{CO}_3$; $\text{NH}_3$ |
| **Chất không điện li** | Không tạo ion, không dẫn điện | Glucose, saccharose, ethanol, glycerol, benzene |
| **Muối tạo từ acid mạnh + base yếu** | Cation bị thủy phân giải phóng $\text{H}^+$ | $\text{NH}_4\text{Cl, AlCl}_3, \text{Fe(NO}_3)_3$ $\to$ môi trường **acid ($\text{pH} < 7$)** |
| **Muối tạo từ acid yếu + base mạnh** | Anion nhận $\text{H}^+$ của nước sinh $\text{OH}^-$ | $\text{Na}_2\text{CO}_3, \text{CH}_3\text{COONa, K}_2\text{S}$ $\to$ môi trường **base ($\text{pH} > 7$)** |

| Chất chỉ thị màu | Màu môi trường Acid | Khoảng pH đổi màu | Màu môi trường Base |
| :--- | :--- | :--- | :--- |
| **Phenolphthalein** | Không màu ($\text{pH} < 8{,}2$) | $8{,}2\text{–}10{,}0$ | Hồng nhạt / Đỏ tím |
| **Quỳ tím (Litmus)** | Đỏ ($\text{pH} < 5{,}0$) | $5{,}0\text{–}8{,}0$ | Tím (trung tính) $\to$ Xanh ($\text{pH} > 8{,}0$) |
| **Methyl da cam** | Đỏ ($\text{pH} < 3{,}1$) | $3{,}1\text{–}4{,}4$ | Vàng ($\text{pH} > 4{,}4$) |

> **[Công thức trọng tâm]** **Tại sao chuẩn độ $\text{HCl}$ bằng $\text{NaOH}$ dùng được Phenolphthalein (đổi màu ở $\text{pH} = 8{,}2$) dù điểm tương đương là $\text{pH} = 7{,}0$?** Vì quanh điểm tương đương tồn tại **bước nhảy $\text{pH}$ cực dốc** từ $\text{pH} \approx 3{,}3$ vọt thẳng lên $\text{pH} \approx 10{,}7$ chỉ sau $1\text{–}2$ giọt $\text{NaOH}$ ($0{,}05\text{–}0{,}1\text{ mL}$)! Khoảng đổi màu của Phenolphthalein ($8{,}2\text{–}10{,}0$) nằm gọn trong bước nhảy nên sai số thể tích nhỏ hơn $0{,}2\%$.

### 3. Phân dạng bài tập & Phương pháp giải

#### Dạng 1: Xác định chất điện li, vai trò Brønsted – Lowry & môi trường muối
- **Nhận diện:** Phân loại điện li mạnh/yếu, tìm chất lưỡng tính ($\text{HCO}_3^-, \text{HSO}_3^-, \text{H}_2\text{O}$), sắp xếp chiều tăng $\text{pH}$ của các dung dịch muối.
- **Các bước giải:** Bước 1: Kiểm tra hướng di chuyển của $\text{H}^+$ trong phản ứng (mất $\text{H}^+$ là acid, thêm $\text{H}^+$ là base) $\to$ Bước 2: Với muối, so sánh "độ mạnh" của gốc acid và gốc base tạo muối — gốc nào mạnh thì môi trường nghiêng về phía đó!

#### Dạng 2: Tính pH dung dịch acid mạnh, base mạnh & dung dịch sau pha trộn
- **Nhận diện:** Tính $\text{pH}$ của $\text{H}_2\text{SO}_4, \text{Ba(OH)}_2$ hoặc trộn thể tích $V_1$ acid với $V_2$ base.
- **Các bước giải:** Bước 1: Tính chính xác $n_{\text{H}^+}$ và $n_{\text{OH}^-}$ (nhớ nhân hệ số $2$ cho $\text{H}_2\text{SO}_4$ và $\text{Ba(OH)}_2$!) $\to$ Bước 2: So sánh $n_{\text{H}^+}$ và $n_{\text{OH}^-}$ để tìm ion dư sau trung hòa $\text{H}^+ + \text{OH}^- \to \text{H}_2\text{O}$ $\to$ Bước 3: Chia số mol dư cho **tổng thể tích $V_{\text{sau}} = V_1 + V_2$** rồi tính $\text{pH}$.

#### Dạng 3: Bài toán & Thực hành chuẩn độ Acid – Base (Lab 2D)
- **Nhận diện:** Xác định nồng độ chưa biết của dung dịch $\text{HCl}$ (hoặc $\text{NaOH}$) từ thể tích dung dịch chuẩn đọc trên buret sau $3$ lần lặp.
- **Các bước giải:** Bước 1: Tính thể tích trung bình $\overline{V}_b = \dfrac{V_1 + V_2 + V_3}{3}$ (lấy các lần sai lệch không quá $0{,}1\text{ mL}$) $\to$ Bước 2: Áp dụng $C_a V_a = C_b \overline{V}_b$ (nếu là $\text{H}_2\text{SO}_4$ thì $2 C_a V_a = C_b \overline{V}_b$).

> **[Ví dụ minh họa]** **Đề bài:** Khi chuẩn độ $25{,}0\text{ mL}$ dung dịch $\text{HCl}$ chưa biết nồng độ bằng dung dịch chuẩn $\text{NaOH}\; 0{,}10\text{ M}$ (dùng chỉ thị Phenolphthalein), thể tích $\text{NaOH}$ tiêu tốn qua $3$ lần đo là $24{,}9\text{ mL}$, $25{,}1\text{ mL}$ và $25{,}0\text{ mL}$. Tính nồng độ mol của dung dịch $\text{HCl}$ và nêu hiện tượng tại điểm kết thúc.
> **Phân tích & Lời giải:**
> - **Bước 1:** Thể tích trung bình dung dịch chuẩn: $\overline{V}_{\text{NaOH}} = \dfrac{24{,}9 + 25{,}1 + 25{,}0}{3} = 25{,}0\text{ mL}$.
> - **Bước 2:** Tại điểm tương đương: $C_{\text{HCl}} = \dfrac{C_{\text{NaOH}}\cdot \overline{V}_{\text{NaOH}}}{V_{\text{HCl}}} = \dfrac{0{,}10 \cdot 25{,}0}{25{,}0} = 0{,}10\text{ M}$.
> - **Hiện tượng:** Dung dịch trong bình tam giác chuyển từ **không màu** sang **hồng nhạt bền** trong ít nhất $30$ giây.

### 4. Sai lầm cần tránh, Mẹo giải nhanh & Ứng dụng

> **[Bẫy & Sai lầm thường gặp]**
> 1. **Quên nhân hệ số $2$ với acid/base hai nấc mạnh ($\text{H}_2\text{SO}_4$, $\text{Ba(OH)}_2$, $\text{Ca(OH)}_2$):** Dung dịch $\text{Ba(OH)}_2\; 0{,}005\text{ M}$ có $[\text{OH}^-] = 2 \cdot 0{,}005 = 10^{-2}\text{ M} \implies \text{pH} = 12$ (không phải $11{,}7$!).
> 2. **Tính ra $\text{pOH}$ rồi kết luận luôn là $\text{pH}$:** Dung dịch $\text{NaOH}\; 0{,}01\text{ M}$ có $\text{pOH} = 2 \implies \text{pH} = 14 - 2 = 12$ (không thể có chuyện base mạnh lại có $\text{pH} = 2$!).
> 3. **Quên cộng tổng thể tích khi pha trộn hai dung dịch:** Trộn $100\text{ mL}$ với $100\text{ mL}$ phải chia cho $0{,}2\text{ L}$, không phải $0{,}1\text{ L}$.
> 4. **Nhầm độ tan với tính điện li mạnh:** $\text{BaSO}_4$ hầu như không tan trong nước, nhưng phần rất nhỏ tan ra lại phân li hoàn toàn thành ion nên vẫn là **chất điện li mạnh**!

> **[Mẹo giải nhanh]**
> - **Quy tắc pha loãng $10$ lần:** Pha loãng dung dịch acid mạnh gấp $10^k$ lần thì $\text{pH}$ **tăng thêm $k$** đơn vị (nhưng luôn $< 7$); pha loãng base mạnh gấp $10^k$ lần thì $\text{pH}$ **giảm đi $k$** đơn vị (nhưng luôn $> 7$).
> - **Thao tác vàng trên Lab 2D:** Mở khóa buret nhanh đến gần thể tích dự đoán, khi thấy đường cong pH bắt đầu uốn cong dốc lên thì chuyển ngay sang chế độ nhỏ từng giọt `+0.1 mL` để bắt chính xác điểm đổi màu!

> **[Ứng dụng thực tế]** Thang $\text{pH}$ kiểm soát mọi hệ sinh học và môi trường: máu người duy trì nghiêm ngặt ở $\text{pH} = 7{,}35\text{–}7{,}45$, dịch vị dạ dày có $\text{pH} = 1{,}5\text{–}3{,}5$ để tiêu hóa protein, nông dân bón vôi ($\text{Ca(OH)}_2$) khử chua đất phèn ($\text{pH} < 5$); còn phép **chuẩn độ acid – base** được dùng hàng ngày trong phòng kiểm nghiệm để đo độ acid của giấm ăn, nước ép trái cây, sữa tươi và kiểm soát chất lượng nước thải!""",
        "exercises": [
            {
                "id": "ex-chem11-1",
                "source_label": "Ví dụ 1 · Thực hành chuẩn độ (Lab 2D)",
                "prompt_markdown": r"""Chuẩn độ $25\text{ mL}$ dung dịch $\text{HCl}$ nồng độ $0{,}10\text{ M}$ bằng dung dịch chuẩn $\text{NaOH}\;0{,}10\text{ M}$ dùng chỉ thị Phenolphthalein. Tính thể tích $\text{NaOH}$ tại điểm tương đương và mô tả diễn biến màu sắc khi nhỏ quá điểm tương đương $0{,}1\text{ mL}$.""",
                "hint_markdown": r"""**Bình luận tư duy:** Bấm **Nạp số liệu vào Lab** và áp dụng $V_{\text{NaOH}} = \dfrac{C_a V_a}{C_b}$. Thử nhỏ từ từ đến $25{,}0\text{ mL}$ rồi nhấn `+0.1 mL` để thấy bước nhảy pH từ $3 \to 11$!""",
                "solution_markdown": r"""- Phương trình phản ứng trung hòa: $\text{HCl} + \text{NaOH} \to \text{NaCl} + \text{H}_2\text{O}$ ($\text{H}^+ + \text{OH}^- \to \text{H}_2\text{O}$).
- Tại điểm tương đương:
  $$V_{\text{tđ}} = \frac{C_a \cdot V_a}{C_b} = \frac{0{,}10 \cdot 25}{0{,}10} = 25{,}0\text{ mL}$$
- Khi nhỏ đến đúng $25{,}0\text{ mL}$, dung dịch trung hòa ($\text{pH} = 7{,}0$). Chỉ cần thêm $0{,}1\text{ mL}$ $\text{NaOH}$ dư, $\text{pH}$ tăng vọt vượt qua mốc $8{,}2$ làm Phenolphthalein chuyển từ **không màu sang hồng nhạt bền**.""",
                "lab_params": {"acidConc": 0.1, "acidVol": 25, "baseConc": 0.1, "indicator": "phenolphthalein"},
            },
            {
                "id": "ex-chem11-2",
                "source_label": "Ví dụ 2 · Thực hành chuẩn độ với Methyl da cam (Lab 2D)",
                "prompt_markdown": r"""Lấy $20\text{ mL}$ dung dịch $\text{HCl}\;0{,}15\text{ M}$ chuẩn độ bằng dung dịch chuẩn $\text{NaOH}\;0{,}10\text{ M}$ với chỉ thị Methyl da cam. Tính thể tích $\text{NaOH}$ tại điểm tương đương và nêu sự chuyển màu quan sát được trên Lab.""",
                "hint_markdown": r"""**Bình luận tư duy:** Methyl da cam đổi màu trong khoảng $\text{pH}\; 3{,}1\text{–}4{,}4$ (nằm trong bước nhảy pH của hệ acid mạnh – base mạnh).""",
                "solution_markdown": r"""- Áp dụng công thức chuẩn độ tại điểm tương đương:
  $$V_{\text{tđ}} = \frac{C_a \cdot V_a}{C_b} = \frac{0{,}15 \cdot 20}{0{,}10} = 30{,}0\text{ mL}$$
- **Hiện tượng trên Lab:** Ban đầu trong dung dịch $\text{HCl}$ ($\text{pH} < 3{,}1$), Methyl da cam có màu **đỏ**. Khi thể tích $\text{NaOH}$ đạt sát $30{,}0\text{ mL}$, $\text{pH}$ nhảy vọt qua mốc $4{,}4$ làm dung dịch chuyển nhanh từ **đỏ $\to$ cam $\to$ vàng**.""",
                "lab_params": {"acidConc": 0.15, "acidVol": 20, "baseConc": 0.1, "indicator": "methyl_orange"},
            },
            {
                "source_label": "Ví dụ 3 · Vận dụng (Tính pH dung dịch sau pha trộn)",
                "prompt_markdown": r"""Trộn $100\text{ mL}$ dung dịch $\text{H}_2\text{SO}_4\; 0{,}02\text{ M}$ với $100\text{ mL}$ dung dịch $\text{NaOH}\; 0{,}02\text{ M}$ ở $25^\circ\text{C}$. Tính giá trị $\text{pH}$ của dung dịch thu được sau phản ứng.""",
                "hint_markdown": r"""**Bình luận tư duy:** Chú ý $\text{H}_2\text{SO}_4$ phân li ra $2\text{ mol H}^+$ trên mỗi mol acid, và sau khi trộn tổng thể tích là $200\text{ mL} = 0{,}2\text{ L}$.""",
                "solution_markdown": r"""- **Bước 1 (Tính số mol ion ban đầu):**
  - $n_{\text{H}^+} = 2 \cdot n_{\text{H}_2\text{SO}_4} = 2 \cdot 0{,}1 \cdot 0{,}02 = 0{,}004\text{ mol}$.
  - $n_{\text{OH}^-} = n_{\text{NaOH}} = 0{,}1 \cdot 0{,}02 = 0{,}002\text{ mol}$.
- **Bước 2 (Phản ứng trung hòa $\text{H}^+ + \text{OH}^- \to \text{H}_2\text{O}$):**
  Vì $n_{\text{H}^+} > n_{\text{OH}^-}$ nên $\text{H}^+$ dư: $n_{\text{H}^+\text{ dư}} = 0{,}004 - 0{,}002 = 0{,}002\text{ mol}$.
- **Bước 3 (Tính nồng độ và pH):** Tổng thể tích $V_{\text{sau}} = 0{,}1 + 0{,}1 = 0{,}2\text{ L}$.
  $$[\text{H}^+] = \frac{0{,}002}{0{,}2} = 0{,}01 = 10^{-2}\text{ M} \implies \text{pH} = -\log(10^{-2}) = 2$$""",
            },
        ],
        "quiz": [
            _mc(
                r"Chất nào sau đây là chất **điện li yếu** trong dung dịch nước?",
                [r"$\text{NaCl}$", r"$\text{HCl}$", r"$\text{CH}_3\text{COOH}$", r"$\text{KOH}$"],
                2,
                r"Acetic acid ($\text{CH}_3\text{COOH}$) chỉ phân li một phần thành ion trong nước nên là chất điện li yếu.",
            ),
            _mc(
                r"Theo thuyết Brønsted – Lowry, trong cân bằng $\text{CO}_3^{2-} + \text{H}_2\text{O} \rightleftharpoons \text{HCO}_3^- + \text{OH}^-$, ion $\text{CO}_3^{2-}$ đóng vai trò là:",
                ["Acid", "Base", "Chất lưỡng tính", "Chất oxi hóa"],
                1,
                r"Ion $\text{CO}_3^{2-}$ nhận một proton $\text{H}^+$ từ $\text{H}_2\text{O}$ để tạo thành $\text{HCO}_3^-$ nên đóng vai trò là base.",
            ),
            _mc(
                r"Dung dịch muối nào sau đây có $\text{pH} < 7$ (làm quỳ tím chuyển sang màu đỏ)?",
                [r"$\text{NaCl}$", r"$\text{Na}_2\text{CO}_3$", r"$\text{NH}_4\text{Cl}$", r"$\text{KNO}_3$"],
                2,
                r"Ion $\text{NH}_4^+$ bị thủy phân theo phương trình $\text{NH}_4^+ + \text{H}_2\text{O} \rightleftharpoons \text{NH}_3 + \text{H}_3\text{O}^+$ tạo môi trường acid ($\text{pH} < 7$).",
            ),
            _mc(
                r"Khi chuẩn độ dung dịch $\text{HCl}$ bằng dung dịch chuẩn $\text{NaOH}$ dùng chỉ thị Phenolphthalein, màu dung dịch tại điểm kết thúc chuyển từ:",
                ["Hồng sang không màu", "Không màu sang hồng nhạt", "Đỏ sang xanh", "Vàng sang đỏ"],
                1,
                r"Ban đầu trong $\text{HCl}$ ($\text{pH} < 8{,}2$) dung dịch không màu; khi $\text{NaOH}$ dư nhẹ đẩy $\text{pH} > 8{,}2$, Phenolphthalein chuyển màu hồng nhạt.",
            ),
            _tf(
                r"Thực hiện chuẩn độ $25{,}0\text{ mL}$ dung dịch $\text{HCl}$ chưa rõ nồng độ bằng dung dịch chuẩn $\text{NaOH}\;0{,}10\text{ M}$ dùng chỉ thị Phenolphthalein:",
                [
                    r"Trước khi nhỏ $\text{NaOH}$, dung dịch trong bình tam giác không màu.",
                    r"Tại điểm tương đương của phép chuẩn độ $\text{HCl}$ bằng $\text{NaOH}$, giá trị $\text{pH} = 7{,}0$.",
                    r"Nếu tiêu tốn $25{,}0\text{ mL}$ $\text{NaOH}$ thì nồng độ dung dịch $\text{HCl}$ là $0{,}10\text{ M}$.",
                    r"Nếu tiếp tục nhỏ dư $\text{NaOH}$ làm $\text{pH} > 10$, dung dịch vẫn giữ nguyên không màu.",
                ],
                [True, True, True, False],
                r"a) Đúng (Phenolphthalein không màu trong acid). b) Đúng (trung hòa hoàn toàn acid mạnh – base mạnh). c) Đúng ($C_a = 0{,}10\cdot 25/25 = 0{,}10\text{ M}$). d) Sai (khi $\text{pH} > 8{,}2$, Phenolphthalein hóa hồng/đỏ tím).",
            ),
            _sa(
                r"Chuẩn độ $20\text{ mL}$ dung dịch $\text{HCl}$ bằng dung dịch $\text{NaOH}\;0{,}1\text{ M}$ hết đúng $30\text{ mL}$ tại điểm tương đương. Nồng độ mol của dung dịch $\text{HCl}$ bằng bao nhiêu $\text{mol/L}$?",
                ["0,15", "0.15"],
                0.15,
                r"$C_{\text{HCl}} = \dfrac{0{,}1 \cdot 30}{20} = 0{,}15\text{ M}$.",
                unit="M",
            ),
            _sa(
                r"Tính giá trị $\text{pH}$ của dung dịch $\text{Ba(OH)}_2$ có nồng độ $0{,}005\text{ M}$ ở $25^\circ\text{C}$.",
                ["12"],
                12.0,
                r"$\text{Ba(OH)}_2 \to \text{Ba}^{2+} + 2\text{OH}^- \implies [\text{OH}^-] = 2 \cdot 0{,}005 = 10^{-2}\text{ M} \implies \text{pOH} = 2 \implies \text{pH} = 14 - 2 = 12$.",
            ),
        ],
        "resources": [
            {
                "id": "res-c11-1",
                "resource_type": "note",
                "title": "Lưu ý thao tác phòng thí nghiệm thực tế",
                "content": "Khi gần tới điểm tương đương (trên đồ thị đường cong chuẩn độ bắt đầu dựng đứng), hãy chuyển sang chế độ nhỏ từng giọt (+0.1 mL) để bắt đúng thời điểm đổi màu chỉ thị.",
            }
        ],
    },

    # =========================================================================
    # BÀI 3: ĐƠN CHẤT NITROGEN, AMMONIA, MUỐI AMMONIUM & NITRIC ACID
    # =========================================================================
    {
        "id": "chem-11-kntt-3",
        "subject_id": "chemistry",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương II: Nitrogen và Sulfur",
        "title": "Đơn chất Nitrogen, Ammonia, Muối Ammonium & Nitric Acid",
        "summary": "Tính trơ của N2, tính base – tính khử của NH3 (Haber–Bosch), nhận biết ion NH4+, tính oxi hóa mạnh của HNO3 (Ostwald), mưa acid và hiện tượng phú dưỡng.",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1103,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Sau khi học xong chuyên đề này, em sẽ hệ thống hóa trọn vẹn mạch hợp chất Nitrogen:
> - Giải thích được tính trơ hóa học ở nhiệt độ thường của đơn chất $\text{N}_2$ dựa trên liên kết ba $\text{N}\equiv\text{N}$ và tính oxi hóa – khử ở nhiệt độ cao.
> - Nắm chắc cấu tạo, tính base yếu, khả năng tạo phức xanh thẫm, tính khử của **ammonia ($\text{NH}_3$)**, cách nhận biết và tính chất của **muối ammonium ($\text{NH}_4^+$)**.
> - Vận dụng thành thạo tính acid mạnh và tính oxi hóa cực mạnh của **nitric acid ($\text{HNO}_3$)** vào bài toán bảo toàn electron, đồng thời hiểu nguyên nhân **mưa acid** và **hiện tượng phú dưỡng**.

![Sơ đồ chu trình Nitrogen và quy trình công nghiệp tổng hợp NH3 (Haber-Bosch) đến HNO3 (Ostwald)](/diagrams/chemistry/chem-11-kntt-3.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** **Từ cấu tạo phân tử đến tính chất hóa học của Nitrogen và Ammonia:**
> - Trong phân tử $\text{N}_2$ ($:\text{N}\equiv\text{N}:$), liên kết ba có năng lượng liên kết cực lớn ($E_b = 945\text{ kJ/mol}$), nên $\text{N}_2$ rất **trơ ở nhiệt độ thường** (chỉ phản ứng ở nhiệt độ cao hoặc có tia lửa điện như sấm sét!).
> - Trong phân tử $\text{NH}_3$ (dạng chóp tam giác), nguyên tử $\text{N}$ còn **một cặp electron chưa liên kết**, nên dễ nhận proton $\text{H}^+$ (gây **tính base yếu**), dễ tạo liên kết cho – nhận với ion kim loại (tạo phức chất $[\text{Cu(NH}_3)_4]^{2+}$ xanh thẫm), đồng thời số oxi hóa thấp nhất $\text{N}^{-3}$ mang lại **tính khử mạnh**!

#### 2.1. Sơ đồ phản ứng công nghiệp & Phương trình trọng tâm

Tổng hợp Ammonia theo phương pháp Haber–Bosch:
$$\text{N}_2(g) + 3\text{H}_2(g) \xrightleftharpoons{450^\circ\text{C},\; 200\text{ bar},\; \text{Fe}} 2\text{NH}_3(g) \qquad \Delta_r H^\circ_{298} = -91{,}8\text{ kJ}$$

Sơ đồ công nghiệp Ostwald điều chế $\text{HNO}_3$ từ $\text{NH}_3$:
$$\text{NH}_3 \xrightarrow{+\text{O}_2,\; \text{Pt},\; 850^\circ\text{C}} \text{NO} \xrightarrow{+\text{O}_2} \text{NO}_2 \xrightarrow{+\text{O}_2 + \text{H}_2\text{O}} \text{HNO}_3$$

Phản ứng đặc trưng nhận biết ion ammonium ($\text{NH}_4^+$):
$$\text{NH}_4^+ + \text{OH}^- \xrightarrow{t^\circ} \text{NH}_3\uparrow\text{ (mùi khai, xanh quỳ ẩm)} + \text{H}_2\text{O}$$

#### 2.2. Bảng hệ thống hóa Đơn chất & Hợp chất Nitrogen

| Chất / Ion | Số oxi hóa của N | Tính chất hóa học đặc trưng | Lưu ý & Hiện tượng quan trọng |
| :--- | :--- | :--- | :--- |
| **Nitrogen ($\text{N}_2$)** | $0$ (trung gian) | Khá trơ ở $t^\circ$ thường; vừa có tính oxi hóa ($+\text{H}_2 \to \text{NH}_3$) vừa có tính khử ($+\text{O}_2 \xrightarrow{3000^\circ\text{C}} 2\text{NO}$) | Khí không màu, nhẹ hơn không khí ($M = 28$), chiếm $\approx 78\%$ thể tích không khí |
| **Ammonia ($\text{NH}_3$)** | $-3$ (thấp nhất) | **Base yếu** (làm xanh quỳ ẩm, kết tủa $\text{Fe(OH)}_3, \text{Al(OH)}_3$); **tạo phức** với $\text{Cu(OH)}_2, \text{AgCl}$; **tính khử mạnh** ($+\text{O}_2, +\text{CuO}$) | Tan cực tốt trong nước nhờ tạo liên kết hydrogen; mùi khai xốc, nhẹ hơn không khí ($M = 17$) |
| **Muối Ammonium ($\text{NH}_4^+$)** | $-3$ | Dễ tan, điện li mạnh; tác dụng kiềm đun nóng giải phóng $\text{NH}_3$; **dễ bị nhiệt phân** | $\text{NH}_4\text{HCO}_3 \xrightarrow{t^\circ} \text{NH}_3 + \text{CO}_2 + \text{H}_2\text{O}$ (dùng làm bột nở thực phẩm) |
| **Nitric acid ($\text{HNO}_3$)** | $+5$ (cao nhất) | **Acid mạnh** + **Tính oxi hóa cực mạnh**: oxi hóa hầu hết kim loại (trừ $\text{Au, Pt}$), phi kim ($\text{C, S, P}$) và hợp chất $\text{Fe}^{2+}$ | **Thụ động hóa** $\text{Al, Fe, Cr}$ trong $\text{HNO}_3$ đặc nguội; không bao giờ giải phóng $\text{H}_2$! |

> **[Công thức trọng tâm]** **Ba sản phẩm khử thường gặp của $\text{HNO}_3$ và hệ số trao đổi electron:**
> - Với $\text{HNO}_3$ **đặc** (thường ra $\text{NO}_2$ màu nâu đỏ): $\text{N}^{+5} + 1\text{e} \to \text{N}^{+4}$ ($\text{NO}_2$).
> - Với $\text{HNO}_3$ **loãng** (thường ra $\text{NO}$ không màu, hóa nâu ngoài không khí): $\text{N}^{+5} + 3\text{e} \to \text{N}^{+2}$ ($\text{NO}$).
> - Khi kim loại mạnh ($\text{Mg, Zn, Al}$) tác dụng $\text{HNO}_3$ loãng còn có thể tạo $\text{N}_2\text{O}$ ($+8\text{e}$), $\text{N}_2$ ($+10\text{e}$) hoặc $\text{NH}_4\text{NO}_3$ ($+8\text{e}$).
> - Công thức nhanh bảo toàn electron: $\sum n\cdot n_{\text{kim loại}} = 1\cdot n_{\text{NO}_2} + 3\cdot n_{\text{NO}} + 8\cdot n_{\text{N}_2\text{O}} + 10\cdot n_{\text{N}_2} + 8\cdot n_{\text{NH}_4\text{NO}_3}$.

### 3. Phân dạng bài tập & Phương pháp giải

#### Dạng 1: Giải thích hiện tượng thí nghiệm & Vấn đề môi trường (Mưa acid, Phú dưỡng)
- **Nhận diện:** Hiện tượng nhỏ $\text{NH}_3$ dư vào $\text{CuSO}_4$, nhận biết $\text{NH}_4^+$, nguyên nhân mưa acid ($\text{pH} < 5{,}6$ do $\text{SO}_2, \text{NO}_x$) và hiện tượng phú dưỡng (dư thừa N, P từ phân bón, nước thải khiến tảo nở hoa gây thiếu oxygen hòa tan).
- **Các bước giải:** Bước 1: Chỉ ra đúng tác nhân hóa học gây hiện tượng $\to$ Bước 2: Viết phương trình ion minh họa rõ màu sắc/khí thoát ra.

#### Dạng 2: Bài toán tính hiệu suất tổng hợp $\text{NH}_3$ và điều chế $\text{HNO}_3$
- **Nhận diện:** Cho khối lượng hoặc thể tích $\text{N}_2, \text{H}_2$ và hiệu suất $H$, tính lượng $\text{NH}_3$ hoặc $\text{HNO}_3$ theo sơ đồ nối tiếp.
- **Các bước giải:** Bước 1: Lập sơ đồ bảo toàn nguyên tố Nitrogen ($\text{N}_2 \to 2\text{NH}_3 \to 2\text{HNO}_3$) $\to$ Bước 2: Nhân hiệu suất khi đi từ **chất đầu $\to$ sản phẩm**; chia hiệu suất khi tính ngược từ **sản phẩm $\to$ chất đầu**.

#### Dạng 3: Kim loại tác dụng với $\text{HNO}_3$ bằng Bảo toàn electron
- **Nhận diện:** Cho kim loại ($\text{Cu, Fe, Al, Mg, Zn}$) tác dụng $\text{HNO}_3$ đặc/loãng sinh khí $\text{NO}_2, \text{NO}, \dots$
- **Các bước giải:** Bước 1: Xác định số oxi hóa cao nhất của kim loại sau phản ứng (nhớ $\text{Fe} \to \text{Fe}^{3+}$ khi $\text{HNO}_3$ dư!) $\to$ Bước 2: Viết phương trình bảo toàn electron $n_{\text{e nhường}} = n_{\text{e nhận}}$ để tìm nhanh số mol khí mà không cần cân bằng phức tạp $\to$ Bước 3: Tính khối lượng muối bằng bảo toàn kim loại hoặc $m_{\text{muối}} = m_{\text{KL}} + 62\cdot n_{\text{e trao đổi}}$ (khi không tạo $\text{NH}_4\text{NO}_3$).

> **[Ví dụ minh họa]** **Đề bài:** Nhỏ từ từ dung dịch $\text{NH}_3$ đến dư vào ống nghiệm chứa dung dịch $\text{CuSO}_4$. Mô tả hiện tượng quan sát được và giải thích bằng phương trình hóa học.
> **Phân tích & Lời giải:**
> - **Giai đoạn 1 (Tính base yếu của $\text{NH}_3$):** Xuất hiện kết tủa **màu xanh lam** $\text{Cu(OH)}_2$: $\text{Cu}^{2+} + 2\text{NH}_3 + 2\text{H}_2\text{O} \to \text{Cu(OH)}_2\downarrow + 2\text{NH}_4^+$.
> - **Giai đoạn 2 (Khả năng tạo phức chất của $\text{NH}_3$):** Khi thêm tiếp $\text{NH}_3$ dư, kết tủa xanh lam **tan dần** tạo thành dung dịch **màu xanh thẫm** trong suốt do tạo phức tan: $\text{Cu(OH)}_2 + 4\text{NH}_3 \to [\text{Cu(NH}_3)_4](\text{OH})_2$.

### 4. Sai lầm cần tránh, Mẹo giải nhanh & Ứng dụng

> **[Bẫy & Sai lầm thường gặp]**
> 1. **Cho rằng $\text{Al, Fe, Cr}$ phản ứng mãnh liệt với $\text{HNO}_3$ đặc nguội:** Ba kim loại này bị **thụ động hóa** (tạo màng oxide bền bảo vệ bề mặt) trong $\text{HNO}_3$ đặc nguội và $\text{H}_2\text{SO}_4$ đặc nguội — chỉ phản ứng khi đun nóng hoặc pha loãng!
> 2. **Viết sản phẩm $\text{Cu} + \text{HNO}_3$ sinh khí $\text{H}_2$:** $\text{HNO}_3$ oxi hóa bằng $\text{N}^{+5}$ nên **không bao giờ** giải phóng khí $\text{H}_2$ khi tác dụng với kim loại!
> 3. **Nhầm phản ứng cháy của $\text{NH}_3$ khi có và không có xúc tác $\text{Pt}$:** Đốt cháy bình thường tạo $\text{N}_2 + \text{H}_2\text{O}$; còn khi có xúc tác $\text{Pt}$ ở $850^\circ\text{C}$ tạo $\text{NO} + \text{H}_2\text{O}$ (giai đoạn đầu quy trình Ostwald).
> 4. **Quên đổi màu khí $\text{NO}$ trong không khí:** Khí $\text{NO}$ bản thân **không màu**, nhưng vừa thoát ra gặp $\text{O}_2$ không khí lập tức hóa **nâu đỏ** ($2\text{NO} + \text{O}_2 \to 2\text{NO}_2$).

> **[Mẹo giải nhanh]**
> - **Công thức tính nhanh khối lượng muối nitrate (khi không tạo $\text{NH}_4\text{NO}_3$):** Vì số mol gốc $\text{NO}_3^-$ tạo muối luôn bằng đúng số mol electron trao đổi, ta có ngay $m_{\text{muối}} = m_{\text{kim loại}} + 62\cdot n_{\text{e nhận}}$ và $n_{\text{HNO}_3\text{ pứ}} = 2 n_{\text{NO}_2} + 4 n_{\text{NO}}$!
> - **Thuốc thử vàng nhận biết $\text{NH}_4^+$:** Luôn chọn dung dịch kiềm ($\text{NaOH}$ hoặc $\text{Ba(OH)}_2$) đun nhẹ + giấy quỳ tím ẩm đặt trên miệng ống nghiệm!

> **[Ứng dụng thực tế]** Quy trình **Haber–Bosch** sản xuất hàng trăm triệu tấn $\text{NH}_3$ mỗi năm làm nguyên liệu sản xuất phân đạm (urea, ammonium nitrate, ammonium sulfate) nuôi sống gần một nửa dân số thế giới; $\text{N}_2$ lỏng ($-196^\circ\text{C}$) dùng bảo quản mẫu sinh học, thực phẩm đông lạnh và tạo môi trường trơ chống cháy nổ; còn $\text{HNO}_3$ dùng sản xuất phân bón, thuốc nổ TNT và hỗn hợp **nước cường toan** ($\text{HNO}_3 + 3\text{HCl}$ đặc) hòa tan được cả vàng ($\text{Au}$)!""",
        "exercises": [
            {
                "source_label": "Ví dụ 1 · Cơ bản (Nhận biết và định lượng ion NH₄⁺)",
                "prompt_markdown": r"""Cho $10{,}7\text{ g}$ ammonium chloride ($\text{NH}_4\text{Cl}$, $M = 53{,}5$) tác dụng hoàn toàn với lượng dư dung dịch $\text{NaOH}$ đun nóng. Viết phương trình ion rút gọn và tính thể tích khí $\text{NH}_3$ thoát ra ở điều kiện chuẩn ($24{,}79\text{ L/mol}$).""",
                "hint_markdown": r"""**Bình luận tư duy:** Đây là phản ứng định tính lẫn định lượng chuẩn để xác định hàm lượng đạm ammonium trong mẫu phân bón.""",
                "solution_markdown": r"""- Phương trình ion rút gọn: $\text{NH}_4^+ + \text{OH}^- \xrightarrow{t^\circ} \text{NH}_3\uparrow + \text{H}_2\text{O}$.
- Số mol $\text{NH}_4\text{Cl}$: $n_{\text{NH}_4\text{Cl}} = \dfrac{10{,}7}{53{,}5} = 0{,}2\text{ mol}$.
- Theo phương trình: $n_{\text{NH}_3} = n_{\text{NH}_4\text{Cl}} = 0{,}2\text{ mol}$.
- Thể tích khí $\text{NH}_3$ (đkc): $V_{\text{NH}_3} = 0{,}2 \cdot 24{,}79 = 4{,}958\text{ L}$.""",
            },
            {
                "source_label": "Ví dụ 2 · Vận dụng (Bảo toàn electron với HNO₃ loãng)",
                "prompt_markdown": r"""Hòa tan hoàn toàn $9{,}6\text{ g}$ copper ($\text{Cu}$, $M = 64$) trong lượng dư dung dịch $\text{HNO}_3$ loãng, thu được khí $\text{NO}$ (sản phẩm khử duy nhất). Tính thể tích khí $\text{NO}$ thu được ở điều kiện chuẩn ($24{,}79\text{ L/mol}$) và khối lượng muối $\text{Cu(NO}_3)_2$ ($M = 188$) tạo thành.""",
                "hint_markdown": r"""**Bình luận tư duy:** Dùng bảo toàn electron $2 n_{\text{Cu}} = 3 n_{\text{NO}}$ để tìm nhanh $n_{\text{NO}}$ rồi kiểm tra lại bằng công thức $m_{\text{muối}} = m_{\text{Cu}} + 62\cdot n_{\text{e}}$.""",
                "solution_markdown": r"""- **Bước 1 (Tính số mol $\text{Cu}$):** $n_{\text{Cu}} = \dfrac{9{,}6}{64} = 0{,}15\text{ mol}$.
- **Bước 2 (Bảo toàn electron):**
  - Quá trình oxi hóa: $\text{Cu}^0 \to \text{Cu}^{+2} + 2\text{e} \implies n_{\text{e nhường}} = 2 \cdot 0{,}15 = 0{,}30\text{ mol}$.
  - Quá trình khử: $\text{N}^{+5} + 3\text{e} \to \text{N}^{+2}\text{ (NO)} \implies 3 n_{\text{NO}} = 0{,}30 \implies n_{\text{NO}} = 0{,}10\text{ mol}$.
- **Bước 3 (Tính $V_{\text{NO}}$ và $m_{\text{muối}}$):**
  - $V_{\text{NO}} = 0{,}10 \cdot 24{,}79 = 2{,}479\text{ L}$.
  - $m_{\text{Cu(NO}_3)_2} = 0{,}15 \cdot 188 = 28{,}2\text{ g}$ *(kiểm tra nhanh: $9{,}6 + 62 \cdot 0{,}30 = 28{,}2\text{ g}$, khớp hoàn toàn!)*. """,
            },
            {
                "source_label": "Ví dụ 3 · Thực tế (Hiệu suất tổng hợp Ammonia Haber–Bosch)",
                "prompt_markdown": r"""Trong nhà máy sản xuất phân đạm, người ta thực hiện tổng hợp ammonia từ $112\text{ kg}$ khí nitrogen ($\text{N}_2$, $M = 28$) với lượng dư khí hydrogen ($\text{H}_2$). Biết hiệu suất của phản ứng đạt $25\%$, hãy tính khối lượng ammonia ($\text{NH}_3$, $M = 17$) thu được.""",
                "hint_markdown": r"""**Bình luận tư duy:** Từ $\text{N}_2 + 3\text{H}_2 \rightleftharpoons 2\text{NH}_3$, mỗi $1\text{ kmol N}_2$ tạo tối đa $2\text{ kmol NH}_3$; nhân thêm hiệu suất $25\%$ để ra lượng thực tế.""",
                "solution_markdown": r"""- Phương trình phản ứng: $\text{N}_2(g) + 3\text{H}_2(g) \xrightleftharpoons{t^\circ,\; p,\; \text{Fe}} 2\text{NH}_3(g)$.
- Số kmol $\text{N}_2$ ban đầu: $n_{\text{N}_2} = \dfrac{112}{28} = 4\text{ kmol}$.
- Số kmol $\text{NH}_3$ tạo thành theo lí thuyết ($H = 100\%$): $n_{\text{NH}_3\text{ (lt)}} = 2 \cdot 4 = 8\text{ kmol}$.
- Do hiệu suất thực tế đạt $25\%$:
  $$n_{\text{NH}_3\text{ (tt)}} = 8 \cdot \frac{25}{100} = 2\text{ kmol} \implies m_{\text{NH}_3} = 2 \cdot 17 = 34\text{ kg}$$
- **Kết luận:** Thu được $34\text{ kg}$ ammonia.""",
            },
        ],
        "quiz": [
            _mc(
                r"Ở nhiệt độ thường, đơn chất nitrogen ($\text{N}_2$) khá trơ về mặt hóa học chủ yếu do nguyên nhân nào sau đây?",
                [
                    r"Nguyên tử N có bán kính nguyên tử rất lớn",
                    r"Phân tử $\text{N}_2$ có liên kết ba bền vững với năng lượng liên kết rất lớn ($945\text{ kJ/mol}$)",
                    r"Độ âm điện của nguyên tử N rất nhỏ",
                    r"Phân tử $\text{N}_2$ có cấu tạo phân cực mạnh",
                ],
                1,
                r"Liên kết ba $\text{N}\equiv\text{N}$ có năng lượng liên kết $945\text{ kJ/mol}$ rất khó bị phá vỡ ở nhiệt độ thường.",
            ),
            _mc(
                r"Kim loại nào sau đây **bị thụ động hóa** trong dung dịch $\text{HNO}_3$ đặc, nguội?",
                [r"$\text{Cu}$", r"$\text{Zn}$", r"$\text{Al}$", r"$\text{Mg}$"],
                2,
                r"Ba kim loại $\text{Al, Fe, Cr}$ bị thụ động hóa trong $\text{HNO}_3$ đặc nguội và $\text{H}_2\text{SO}_4$ đặc nguội.",
            ),
            _mc(
                r"Nhỏ từ từ dung dịch $\text{NH}_3$ đến dư vào ống nghiệm chứa dung dịch $\text{CuSO}_4$. Hiện tượng quan sát được là:",
                [
                    "Chỉ có kết tủa trắng không tan",
                    "Có kết tủa xanh lam, sau đó kết tủa tan tạo dung dịch màu xanh thẫm",
                    "Có khí không màu hóa nâu trong không khí",
                    "Không có hiện tượng gì xảy ra",
                ],
                1,
                r"Ban đầu tạo kết tủa $\text{Cu(OH)}_2$ xanh lam, sau đó $\text{NH}_3$ dư hòa tan kết tủa tạo phức chất $[\text{Cu(NH}_3)_4]^{2+}$ màu xanh thẫm.",
            ),
            _mc(
                r"Hiện tượng phú dưỡng ở ao, hồ chủ yếu do sự tích tụ quá mức hợp chất của hai nguyên tố nào sau đây?",
                ["Carbon và Hydrogen", "Nitrogen và Phosphorus", "Sulfur và Chlorine", "Iron và Copper"],
                1,
                r"Các ion chứa N ($\text{NO}_3^-, \text{NH}_4^+$) và P ($\text{PO}_4^{3-}$) kích thích tảo phát triển bùng phát gây phú dưỡng nguồn nước.",
            ),
            _tf(
                r"Xét các hợp chất của Nitrogen ($\text{N}_2, \text{NH}_3, \text{NH}_4^+, \text{HNO}_3$):",
                [
                    r"Phân tử $\text{NH}_3$ tan rất tốt trong nước và dung dịch có môi trường kiềm yếu.",
                    r"Muối ammonium ($\text{NH}_4\text{Cl}$) tác dụng với dung dịch kiềm đun nóng giải phóng khí $\text{NH}_3$ mùi khai.",
                    r"Acid $\text{HNO}_3$ có tính oxi hóa rất mạnh, oxi hóa được cả đồng ($\text{Cu}$) tạo khí $\text{NO}$ hoặc $\text{NO}_2$.",
                    r"Khí $\text{N}_2$ dễ dàng phản ứng với $\text{O}_2$ ngay ở nhiệt độ phòng.",
                ],
                [True, True, True, False],
                r"a) Đúng (do liên kết hydrogen và cặp e tự do nhận $\text{H}^+$). b) Đúng (phản ứng nhận biết $\text{NH}_4^+$). c) Đúng ($\text{N}^{+5}$ oxi hóa mạnh). d) Sai (cần nhiệt độ $\approx 3000^\circ\text{C}$ hoặc tia lửa điện).",
            ),
            _sa(
                r"Cho $5{,}35\text{ gam}$ $\text{NH}_4\text{Cl}$ ($M = 53{,}5$) tác dụng hoàn toàn với lượng dư dung dịch $\text{NaOH}$ đun nóng. Thể tích khí $\text{NH}_3$ thu được ở điều kiện chuẩn ($24{,}79\text{ L/mol}$) là bao nhiêu lít (làm tròn đến hàng phần trăm)?",
                ["2,48", "2.48"],
                2.48,
                r"$n_{\text{NH}_4\text{Cl}} = 0{,}10\text{ mol} \implies V_{\text{NH}_3} = 0{,}10 \cdot 24{,}79 = 2{,}479 \approx 2{,}48\text{ L}$.",
                unit="L",
                tolerance=0.02,
            ),
            _sa(
                r"Hòa tan hoàn toàn $6{,}4\text{ gam}$ $\text{Cu}$ ($M = 64$) trong dung dịch $\text{HNO}_3$ đặc, nóng dư, thu được khí $\text{NO}_2$ (sản phẩm khử duy nhất). Số mol khí $\text{NO}_2$ sinh ra bằng bao nhiêu?",
                ["0,2", "0.2"],
                0.2,
                r"Bảo toàn electron: $2 n_{\text{Cu}} = 1 \cdot n_{\text{NO}_2} \implies n_{\text{NO}_2} = 2 \cdot \dfrac{6{,}4}{64} = 0{,}2\text{ mol}$.",
                unit="mol",
            ),
        ],
    },

    # =========================================================================
    # BÀI 4: SULFUR, SULFUR DIOXIDE, SULFURIC ACID & MUỐI SULFATE
    # =========================================================================
    {
        "id": "chem-11-cd-2",
        "subject_id": "chemistry",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương II: Nitrogen và Sulfur",
        "title": "Sulfur, Sulfur Dioxide, Sulfuric Acid & Muối Sulfate",
        "summary": "Tính oxi hóa – khử của S và SO2, quy trình Tiếp xúc sản xuất H2SO4, so sánh H2SO4 loãng – đặc, an toàn pha loãng và nhận biết ion sulfate SO4²⁻.",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1104,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Sau khi học xong chuyên đề này, em sẽ làm chủ toàn bộ chuỗi kiến thức Sulfur và Sulfuric acid:
> - Hiểu bản chất tính oxi hóa – khử trung gian của đơn chất **sulfur ($\text{S}$)** và **sulfur dioxide ($\text{SO}_2$)** cùng tác hại của $\text{SO}_2$ đối với môi trường (mưa acid).
> - Nắm vững $3$ giai đoạn của **phương pháp Tiếp xúc** sản xuất $\text{H}_2\text{SO}_4$ trong công nghiệp và vai trò của oleum ($\text{H}_2\text{SO}_4\cdot n\text{SO}_3$).
> - Phân biệt rành mạch $\text{H}_2\text{SO}_4$ **loãng** và $\text{H}_2\text{SO}_4$ **đặc** (oxi hóa mạnh + háo nước), thực hiện đúng quy tắc an toàn pha loãng và nhận biết ion sulfate ($\text{SO}_4^{2-}$).

![Sơ đồ quy trình Tiếp xúc sản xuất H2SO4 và tính chất đặc trưng của H2SO4 đặc, loãng](/diagrams/chemistry/chem-11-cd-2.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** **Trục số oxi hóa của Sulfur ($\text{S}^{-2} \to \text{S}^0 \to \text{S}^{+4} \to \text{S}^{+6}$):** Nhìn vào trục số oxi hóa là giải thích được mọi phản ứng của lưu huỳnh!
> - Đơn chất $\text{S}^0$ và khí $\text{SO}_2$ ($\text{S}^{+4}$) nằm ở bậc **trung gian**, nên vừa nhận electron (tính oxi hóa) vừa nhường electron (tính khử).
> - Trong $\text{H}_2\text{SO}_4$ loãng, tính oxi hóa do ion $\text{H}^+$ quyết định (chỉ phản ứng kim loại đứng trước $\text{H}$); còn trong $\text{H}_2\text{SO}_4$ đặc, nồng độ phân tử acid cao khiến trung tâm $\text{S}^{+6}$ thể hiện **tính oxi hóa cực mạnh** kết hợp **tính háo nước** dữ dội!

#### 2.1. Quy trình Tiếp xúc sản xuất $\text{H}_2\text{SO}_4$ & Nhận biết $\text{SO}_4^{2-}$

Chuỗi $3$ giai đoạn sản xuất $\text{H}_2\text{SO}_4$ (Tiếp xúc):
$$\text{S / FeS}_2 \xrightarrow{+\text{O}_2,\; t^\circ} \text{SO}_2 \xrightleftharpoons[\text{V}_2\text{O}_5,\; 450^\circ\text{C}]{+\text{O}_2} \text{SO}_3 \xrightarrow{+\text{H}_2\text{SO}_4\text{ đặc}} \text{H}_2\text{SO}_4\cdot n\text{SO}_3 \xrightarrow{+\text{H}_2\text{O}} \text{H}_2\text{SO}_4$$

Phản ứng đặc trưng nhận biết ion sulfate ($\text{SO}_4^{2-}$):
$$\text{Ba}^{2+} + \text{SO}_4^{2-} \rightarrow \text{BaSO}_4\downarrow\text{ (trắng, không tan trong acid mạnh)}$$

Phản ứng xử lí thủy ngân ($\text{Hg}$) rơi vãi ngay ở nhiệt độ thường:
$$\text{Hg}(l) + \text{S}(s) \rightarrow \text{HgS}(s)\text{ (rắn, ít độc, dễ thu gom)}$$

#### 2.2. Đối chiếu $\text{H}_2\text{SO}_4$ Loãng vs $\text{H}_2\text{SO}_4$ Đặc & Tính chất $\text{SO}_2$

| Tiêu chí so sánh | $\text{H}_2\text{SO}_4$ **loãng** | $\text{H}_2\text{SO}_4$ **đặc** ($98\%$) |
| :--- | :--- | :--- |
| Tác dụng kim loại | Chỉ tác dụng kim loại đứng **trước $\text{H}$** $\to \text{H}_2\uparrow$; tạo muối hóa trị thấp ($\text{Fe} \to \text{FeSO}_4$) | Oxi hóa hầu hết kim loại (trừ $\text{Au, Pt}$), **kể cả $\text{Cu, Ag}$** $\to \text{SO}_2\uparrow$; đưa $\text{Fe} \to \text{Fe}^{3+}$ |
| Hiện tượng thụ động hóa | Không xảy ra | **$\text{Al, Fe, Cr}$ bị thụ động** trong $\text{H}_2\text{SO}_4$ đặc, nguội (chuyên chở bằng bồn thép/nhôm) |
| Tác dụng phi kim & hợp chất $\text{Fe}^{2+}$ | Không oxi hóa được $\text{C, S, P}$ hay $\text{FeO}$ | Oxi hóa mạnh: $\text{C} \to \text{CO}_2$, $\text{FeO}/\text{Fe}_3\text{O}_4 \to \text{Fe}_2(\text{SO}_4)_3 + \text{SO}_2\uparrow$ |
| **Tính háo nước** | Không có | Cực mạnh: than hóa đường $\text{C}_{12}\text{H}_{22}\text{O}_{11} \to 12\text{C} + 11\text{H}_2\text{O}$, gây bỏng da cực sâu |

> **[Công thức trọng tâm]** **Tính chất kép của Sulfur Dioxide ($\text{SO}_2$) và quy tắc bảo toàn e:**
> - **Tính khử** (chất oxi hóa mạnh $\text{O}_2, \text{Br}_2, \text{KMnO}_4, \text{NO}_2$): $\text{SO}_2 + \text{Br}_2 + 2\text{H}_2\text{O} \to \text{H}_2\text{SO}_4 + 2\text{HBr}$ (làm mất màu nước bromine!).
> - **Tính oxi hóa** (chất khử mạnh $\text{H}_2\text{S}$): $\text{SO}_2 + 2\text{H}_2\text{S} \to 3\text{S}\downarrow\text{ (vàng)} + 2\text{H}_2\text{O}$.
> - **Bảo toàn e khi kim loại $+\; \text{H}_2\text{SO}_4$ đặc nóng sinh $\text{SO}_2$:** $\sum n\cdot n_{\text{kim loại}} = 2\cdot n_{\text{SO}_2}$; và $n_{\text{H}_2\text{SO}_4\text{ pứ}} = 2\cdot n_{\text{SO}_2}$!

### 3. Phân dạng bài tập & Phương pháp giải

#### Dạng 1: Phân biệt hiện tượng & Nhận biết ion $\text{SO}_4^{2-}$, $\text{SO}_3^{2-}$, $\text{S}^{2-}$
- **Nhận diện:** Nhận biết lọ mất nhãn chứa $\text{H}_2\text{SO}_4, \text{HCl}, \text{Na}_2\text{SO}_4, \text{Na}_2\text{SO}_3$; giải thích hiện tượng than hóa đường saccharose.
- **Các bước giải:** Bước 1: Dùng $\text{BaCl}_2$ nhận ra nhóm tạo kết tủa trắng ($\text{SO}_4^{2-}, \text{SO}_3^{2-}, \text{CO}_3^{2-}$) $\to$ Bước 2: Nhỏ thêm $\text{HCl}$ dư: $\text{BaSO}_4$ **không tan**, còn $\text{BaSO}_3$ và $\text{BaCO}_3$ tan và sủi bọt khí!

#### Dạng 2: Kim loại / Oxide sắt tác dụng với $\text{H}_2\text{SO}_4$ loãng và đặc nóng
- **Nhận diện:** So sánh lượng khí thoát ra khi cho cùng lượng hỗn hợp ($\text{Fe, Cu}$ hoặc $\text{Fe, Al}$) vào $\text{H}_2\text{SO}_4$ loãng vs đặc nóng.
- **Các bước giải:** Bước 1: Với $\text{H}_2\text{SO}_4$ loãng, chỉ kim loại trước H phản ứng ($\text{Cu, Ag}$ đứng yên; $\text{Fe} \to \text{Fe}^{2+}$) $\to$ Bước 2: Với $\text{H}_2\text{SO}_4$ đặc nóng, cả hai phản ứng lên hóa trị cao nhất, áp dụng $n_{\text{e nhường}} = 2 n_{\text{SO}_2}$ $\to$ Bước 3: Tính khối lượng muối bằng $m_{\text{muối}} = m_{\text{KL}} + 96\cdot n_{\text{SO}_2}$.

#### Dạng 3: Bài toán sản xuất $\text{H}_2\text{SO}_4$ từ quặng pyrite ($\text{FeS}_2$) & Oleum
- **Nhận diện:** Cho khối lượng quặng chứa $a\%$ $\text{FeS}_2$ và hiệu suất $H$, tính khối lượng dung dịch $\text{H}_2\text{SO}_4$ nồng độ $C\%$.
- **Các bước giải:** Bước 1: Tính $m_{\text{FeS}_2}$ nguyên chất rồi đổi ra số mol $\to$ Bước 2: Dùng bảo toàn nguyên tố S: $1\text{ mol FeS}_2 \to 2\text{ mol H}_2\text{SO}_4$ (nhớ nhân hệ số $2$ và hiệu suất $H$!) $\to$ Bước 3: Tính $m_{\text{dd}} = \dfrac{m_{\text{H}_2\text{SO}_4}\cdot 100}{C\%}$.

> **[Ví dụ minh họa]** **Đề bài:** Khi nhỏ vài giọt $\text{H}_2\text{SO}_4$ đặc vào cốc đựng đường kính trắng ($\text{C}_{12}\text{H}_{22}\text{O}_{11}$), đường chuyển sang màu vàng, nâu rồi hóa đen xốp và dâng trào bọt khí mùi hắc. Giải thích hiện tượng và viết phương trình phản ứng.
> **Phân tích & Lời giải:**
> - **Giai đoạn 1 (Tính háo nước):** $\text{H}_2\text{SO}_4$ đặc chiếm lấy nước trong phân tử đường làm đường hóa thành than carbon màu đen: $\text{C}_{12}\text{H}_{22}\text{O}_{11} \xrightarrow{\text{H}_2\text{SO}_4\text{ đặc}} 12\text{C} + 11\text{H}_2\text{O}$.
> - **Giai đoạn 2 (Tính oxi hóa mạnh):** Phản ứng tỏa nhiệt lớn khiến một phần than $\text{C}$ tiếp tục bị $\text{H}_2\text{SO}_4$ đặc nóng oxi hóa: $\text{C} + 2\text{H}_2\text{SO}_4(\text{đặc}) \xrightarrow{t^\circ} \text{CO}_2\uparrow + 2\text{SO}_2\uparrow + 2\text{H}_2\text{O}$. Hai khí $\text{CO}_2$ và $\text{SO}_2$ (mùi hắc) thoát ra mạnh đẩy khối than đen phồng xốp trào khỏi cốc!

### 4. Sai lầm cần tránh, Mẹo giải nhanh & Ứng dụng

> **[Bẫy & Sai lầm thường gặp]**
> 1. **Rót nước vào $\text{H}_2\text{SO}_4$ đặc khi pha loãng (cực kì nguy hiểm!):** $\text{H}_2\text{SO}_4$ đặc nặng hơn nước ($D = 1{,}84\text{ g/cm}^3$) và hòa tan tỏa nhiệt rất mạnh; rót nước vào acid làm nước sôi bùng trên bề mặt kéo giọt acid bắn vào mặt! Quy tắc bất di bất dịch: **Rót từ từ acid đặc vào nước**, chạy dọc đũa thủy tinh và khuấy nhẹ.
> 2. **Dùng nước trực tiếp để hấp thụ $\text{SO}_3$ trong công nghiệp:** Nếu hấp thụ $\text{SO}_3$ bằng nước sẽ tỏa nhiệt mạnh tạo màn sương mù acid $\text{H}_2\text{SO}_4$ khó ngưng tụ và ăn mòn tháp; thực tế phải dùng $\text{H}_2\text{SO}_4$ đặc $98\%$ hấp thụ tạo **oleum** rồi mới pha loãng có kiểm soát!
> 3. **Quên hệ số $2$ trong $\text{FeS}_2 \to 2\text{H}_2\text{SO}_4$:** Mỗi phân tử $\text{FeS}_2$ chứa **hai** nguyên tử S, nên sản xuất ra gấp đôi số mol $\text{H}_2\text{SO}_4$.
> 4. **Quên loại $\text{BaSO}_3$ khi nhận biết $\text{SO}_4^{2-}$:** Chỉ dùng $\text{BaCl}_2$ đơn lẻ sẽ nhầm với $\text{SO}_3^{2-}$ hoặc $\text{CO}_3^{2-}$; phải dùng $\text{BaCl}_2$ trong môi trường acid ($\text{HCl}$ hoặc $\text{HNO}_3$)!

> **[Mẹo giải nhanh]**
> - **Bốn chữ vàng pha loãng an toàn:** *"Acid vào Nước"* (viết tắt **A $\to$ N**: Acid đổ vào Nước, tuyệt đối không làm ngược lại!).
> - **Công thức tính nhanh muối sulfate khi kim loại $+\; \text{H}_2\text{SO}_4$ đặc nóng (ra $\text{SO}_2$):** $m_{\text{muối}} = m_{\text{kim loại}} + 96\cdot n_{\text{SO}_2}$ (vì $n_{\text{SO}_4^{2-}\text{ tạo muối}} = \dfrac{n_{\text{e}}}{2} = n_{\text{SO}_2}$)!

> **[Ứng dụng thực tế]** Sulfuric acid ($\text{H}_2\text{SO}_4$) được mệnh danh là *"máu của nền công nghiệp hóa chất"* vì sản lượng tiêu thụ phản ánh trực tiếp quy mô công nghiệp một quốc gia: sản xuất phân bón supephotphat, ắc quy chì – acid, tẩy gỉ thép, tinh chế dầu mỏ và chất tẩy rửa; còn muối sulfate hiện diện quanh ta qua **thạch cao ($\text{CaSO}_4\cdot 2\text{H}_2\text{O}$)** bó bột y tế – đúc tượng, **muối Epsom ($\text{MgSO}_4\cdot 7\text{H}_2\text{O}$)** và **$\text{BaSO}_4$** làm chất cản quang chụp X-quang đường tiêu hóa!""",
        "exercises": [
            {
                "source_label": "Ví dụ 1 · Cơ bản (Copper tác dụng H₂SO₄ đặc nóng)",
                "prompt_markdown": r"""Cho $6{,}4\text{ g}$ copper ($\text{Cu}$, $M = 64$) tác dụng hoàn toàn với lượng dư dung dịch $\text{H}_2\text{SO}_4$ đặc, nóng. Viết phương trình hóa học và tính thể tích khí $\text{SO}_2$ thu được ở điều kiện chuẩn ($24{,}79\text{ L/mol}$).""",
                "hint_markdown": r"""**Bình luận tư duy:** $\text{Cu}$ đứng sau $\text{H}$ nên không phản ứng với $\text{H}_2\text{SO}_4$ loãng, nhưng phản ứng mạnh với $\text{H}_2\text{SO}_4$ đặc nóng sinh khí $\text{SO}_2$; bảo toàn electron $2 n_{\text{Cu}} = 2 n_{\text{SO}_2}$.""",
                "solution_markdown": r"""- Phương trình phản ứng: $\text{Cu} + 2\text{H}_2\text{SO}_4(\text{đặc}) \xrightarrow{t^\circ} \text{CuSO}_4 + \text{SO}_2\uparrow + 2\text{H}_2\text{O}$.
- Số mol đồng: $n_{\text{Cu}} = \dfrac{6{,}4}{64} = 0{,}1\text{ mol}$.
- Bảo toàn electron: $2 n_{\text{Cu}} = 2 n_{\text{SO}_2} \implies n_{\text{SO}_2} = 0{,}1\text{ mol}$.
- Thể tích khí $\text{SO}_2$ (đkc): $V_{\text{SO}_2} = 0{,}1 \cdot 24{,}79 = 2{,}479\text{ L}$.""",
            },
            {
                "source_label": "Ví dụ 2 · Vận dụng (So sánh Fe với H₂SO₄ loãng và đặc nóng)",
                "prompt_markdown": r"""Cho $5{,}6\text{ g}$ iron ($\text{Fe}$, $M = 56$) tác dụng hoàn toàn với lượng dư: a) dung dịch $\text{H}_2\text{SO}_4$ loãng; b) dung dịch $\text{H}_2\text{SO}_4$ đặc, nóng. Tính thể tích khí thu được (ở đkc $24{,}79\text{ L/mol}$) và khối lượng muối tạo thành trong mỗi trường hợp.""",
                "hint_markdown": r"""**Bình luận tư duy:** Với $\text{H}_2\text{SO}_4$ loãng, sắt chỉ lên $\text{Fe}^{2+}$ ($\text{FeSO}_4$, $M = 152$) và sinh $\text{H}_2$; với $\text{H}_2\text{SO}_4$ đặc nóng dư, sắt lên $\text{Fe}^{3+}$ ($\text{Fe}_2(\text{SO}_4)_3$, $M = 400$) và sinh $\text{SO}_2$.""",
                "solution_markdown": r"""- Số mol sắt: $n_{\text{Fe}} = \dfrac{5{,}6}{56} = 0{,}1\text{ mol}$.
- **a) Tác dụng với $\text{H}_2\text{SO}_4$ loãng:**
  $\text{Fe} + \text{H}_2\text{SO}_4(\text{loãng}) \to \text{FeSO}_4 + \text{H}_2\uparrow$.
  - $n_{\text{H}_2} = n_{\text{FeSO}_4} = 0{,}1\text{ mol}$.
  - $V_{\text{H}_2} = 0{,}1 \cdot 24{,}79 = 2{,}479\text{ L}$; $m_{\text{FeSO}_4} = 0{,}1 \cdot 152 = 15{,}2\text{ g}$.
- **b) Tác dụng với $\text{H}_2\text{SO}_4$ đặc, nóng dư:**
  $2\text{Fe} + 6\text{H}_2\text{SO}_4(\text{đặc}) \xrightarrow{t^\circ} \text{Fe}_2(\text{SO}_4)_3 + 3\text{SO}_2\uparrow + 6\text{H}_2\text{O}$.
  - Bảo toàn electron: $3 n_{\text{Fe}} = 2 n_{\text{SO}_2} \implies n_{\text{SO}_2} = 0{,}15\text{ mol} \implies V_{\text{SO}_2} = 0{,}15 \cdot 24{,}79 = 3{,}7185\text{ L}$.
  - $n_{\text{Fe}_2(\text{SO}_4)_3} = \dfrac{1}{2} n_{\text{Fe}} = 0{,}05\text{ mol} \implies m_{\text{Fe}_2(\text{SO}_4)_3} = 0{,}05 \cdot 400 = 20{,}0\text{ g}$ *(kiểm tra nhanh: $5{,}6 + 96\cdot 0{,}15 = 20{,}0\text{ g}$, chính xác!)*. """,
            },
            {
                "source_label": "Ví dụ 3 · Thực tế (Sản xuất H₂SO₄ từ quặng pyrite sắt)",
                "prompt_markdown": r"""Từ $120\text{ kg}$ quặng pyrite sắt chứa $80\%$ $\text{FeS}_2$ ($M = 120$, tạp chất không chứa sulfur), người ta sản xuất dung dịch $\text{H}_2\text{SO}_4\; 98\%$ ($M = 98$) theo phương pháp Tiếp xúc với hiệu suất cả quá trình là $85\%$. Tính khối lượng dung dịch $\text{H}_2\text{SO}_4\; 98\%$ thu được (kg).""",
                "hint_markdown": r"""**Bình luận tư duy:** Dùng bảo toàn nguyên tố lưu huỳnh theo sơ đồ $\text{FeS}_2 \to 2\text{SO}_2 \to 2\text{SO}_3 \to 2\text{H}_2\text{SO}_4$, sau đó quy đổi từ khối lượng chất tan sang khối lượng dung dịch $98\%$.""",
                "solution_markdown": r"""- **Bước 1 (Tính số kmol $\text{FeS}_2$ nguyên chất):**
  $$m_{\text{FeS}_2} = 120 \cdot \frac{80}{100} = 96\text{ kg} \implies n_{\text{FeS}_2} = \frac{96}{120} = 0{,}8\text{ kmol}$$
- **Bước 2 (Bảo toàn nguyên tố S với hiệu suất $85\%$):**
  Sơ đồ: $\text{FeS}_2 \xrightarrow{H = 85\%} 2\text{H}_2\text{SO}_4$.
  $$n_{\text{H}_2\text{SO}_4} = 2 \cdot 0{,}8 \cdot \frac{85}{100} = 1{,}36\text{ kmol} \implies m_{\text{H}_2\text{SO}_4} = 1{,}36 \cdot 98 = 133{,}28\text{ kg}$$
- **Bước 3 (Tính khối lượng dung dịch $98\%$):**
  $$m_{\text{dd H}_2\text{SO}_4\; 98\%} = \frac{133{,}28 \cdot 100}{98} = 136\text{ kg}$$""",
            },
        ],
        "quiz": [
            _mc(
                r"Khi làm vỡ nhiệt kế thủy ngân, để xử lí an toàn thủy ngân ($\text{Hg}$) rơi vãi trên sàn, người ta rắc lên đó bột chất nào sau đây?",
                ["Bột đá vôi", "Bột lưu huỳnh (sulfur)", "Bột muối ăn", "Bột đường kính"],
                1,
                r"Sulfur phản ứng với thủy ngân ngay ở nhiệt độ thường ($\text{Hg} + \text{S} \to \text{HgS}$) tạo chất rắn ít độc và dễ thu gom.",
            ),
            _mc(
                r"Thuốc thử đặc trưng để nhận biết ion sulfate ($\text{SO}_4^{2-}$) trong dung dịch là:",
                [r"$\text{AgNO}_3$", r"$\text{BaCl}_2$", r"$\text{NaOH}$", r"$\text{HCl}$"],
                1,
                r"$\text{Ba}^{2+} + \text{SO}_4^{2-} \to \text{BaSO}_4\downarrow$ màu trắng, bền và không tan trong các acid mạnh.",
            ),
            _mc(
                r"Kim loại nào sau đây phản ứng được với dung dịch $\text{H}_2\text{SO}_4$ **đặc, nóng** nhưng **không** phản ứng với $\text{H}_2\text{SO}_4$ loãng?",
                [r"$\text{Zn}$", r"$\text{Fe}$", r"$\text{Cu}$", r"$\text{Mg}$"],
                2,
                r"$\text{Cu}$ đứng sau $\text{H}$ nên không phản ứng với $\text{H}_2\text{SO}_4$ loãng, nhưng bị $\text{H}_2\text{SO}_4$ đặc nóng oxi hóa sinh khí $\text{SO}_2$.",
            ),
            _mc(
                r"Trong quy trình Tiếp xúc sản xuất $\text{H}_2\text{SO}_4$ công nghiệp, khí $\text{SO}_3$ được hấp thụ bằng chất nào để tạo oleum?",
                [r"Nước tinh khiết", r"Dung dịch $\text{NaOH}$", r"Dung dịch $\text{H}_2\text{SO}_4$ đặc ($98\%$)", r"Dung dịch $\text{HCl}$ đặc"],
                2,
                r"Dùng $\text{H}_2\text{SO}_4$ đặc ($98\%$) hấp thụ $\text{SO}_3$ tạo oleum ($\text{H}_2\text{SO}_4\cdot n\text{SO}_3$), tránh hiện tượng sương mù acid khi hấp thụ trực tiếp bằng nước.",
            ),
            _tf(
                r"Xét các hợp chất của Sulfur ($\text{S}, \text{SO}_2, \text{H}_2\text{SO}_4$):",
                [
                    r"Khí $\text{SO}_2$ vừa có tính khử vừa có tính oxi hóa và là tác nhân chính gây mưa acid.",
                    r"Dung dịch $\text{H}_2\text{SO}_4$ đặc có tính háo nước mạnh và tính oxi hóa mạnh.",
                    r"Dùng dung dịch $\text{BaCl}_2$ để nhận biết ion sulfate ($\text{SO}_4^{2-}$) nhờ tạo kết tủa trắng $\text{BaSO}_4$ không tan trong acid.",
                    r"Khi pha loãng $\text{H}_2\text{SO}_4$ đặc, ta phải rót nước vào bình chứa sẵn acid đặc.",
                ],
                [True, True, True, False],
                r"a) Đúng ($\text{S}^{+4}$ là số oxi hóa trung gian). b) Đúng (tính chất đặc trưng của $\text{H}_2\text{SO}_4$ đặc). c) Đúng ($\text{Ba}^{2+} + \text{SO}_4^{2-} \to \text{BaSO}_4\downarrow$). d) Sai (phải rót từ từ acid đặc vào nước và khuấy đều).",
            ),
            _sa(
                r"Hòa tan hoàn toàn $12{,}8\text{ gam}$ $\text{Cu}$ ($M = 64$) trong lượng dư $\text{H}_2\text{SO}_4$ đặc, nóng. Số mol khí $\text{SO}_2$ sinh ra bằng bao nhiêu?",
                ["0,2", "0.2"],
                0.2,
                r"Bảo toàn electron: $2 n_{\text{Cu}} = 2 n_{\text{SO}_2} \implies n_{\text{SO}_2} = n_{\text{Cu}} = \dfrac{12{,}8}{64} = 0{,}2\text{ mol}$.",
                unit="mol",
            ),
            _sa(
                r"Đốt cháy hoàn toàn $3{,}2\text{ gam}$ sulfur ($M = 32$) trong khí oxygen dư thu được khí $\text{SO}_2$. Dẫn toàn bộ khí $\text{SO}_2$ đó vào lượng dư dung dịch $\text{Ca(OH)}_2$ thu được bao nhiêu gam kết tủa $\text{CaSO}_3$ ($M = 120$)?",
                ["12"],
                12.0,
                r"$n_{\text{S}} = \dfrac{3{,}2}{32} = 0{,}1\text{ mol} \implies n_{\text{SO}_2} = n_{\text{CaSO}_3} = 0{,}1\text{ mol} \implies m_{\text{CaSO}_3} = 0{,}1 \cdot 120 = 12\text{ g}$.",
                unit="g",
            ),
        ],
    },

    # =========================================================================
    # BÀI 5: ĐẠI CƯƠNG HÓA HỮU CƠ, PHỔ MS – IR & CÔNG THỨC PHÂN TỬ
    # =========================================================================
    {
        "id": "chem-11-ctst-3",
        "subject_id": "chemistry",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương III: Đại cương về hóa học hữu cơ",
        "title": "Đại cương Hóa hữu cơ, Phổ MS – IR & Công thức phân tử",
        "summary": "Phương pháp tách biệt tinh chế, đọc phổ khối lượng MS xác định M, phổ hồng ngoại IR nhận diện nhóm chức, lập CTPT, độ bất bão hòa k và đồng phân cấu tạo.",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1105,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Sau khi học xong chuyên đề mở đầu Hóa học hữu cơ này, em sẽ nắm vững bộ công cụ hiện đại để "đọc vị" mọi phân tử hữu cơ:
> - Phân biệt và chọn đúng $4$ phương pháp **tách biệt, tinh chế** hợp chất hữu cơ (chưng cất, chiết, kết tinh, sắc kí cột).
> - Đọc thành thạo **phổ khối lượng (MS)** để xác định phân tử khối $M$ và **phổ hồng ngoại (IR)** để nhận diện nhanh nhóm chức đặc trưng ($-\text{OH}, \text{C=O}, -\text{COOH}, -\text{NH}_2$).
> - Lập chính xác công thức đơn giản nhất, **công thức phân tử (CTPT)**, tính **độ bất bão hòa $k$** và viết đủ đồng đẳng, đồng phân cấu tạo theo thuyết Butlerov.

![Sơ đồ phổ khối lượng MS xác định phân tử khối và phổ hồng ngoại IR nhận diện nhóm chức](/diagrams/chemistry/chem-11-ctst-3.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** **Phổ MS và Phổ IR — "Cân điện tử" và "Dấu vân tay" của phân tử hữu cơ:** Trước đây nhà hóa học phải đốt cháy hàng gam mẫu để suy đoán công thức, còn ngày nay chỉ cần vài miligam mẫu qua hai máy phổ là giải mã ngay cấu tạo:
> - **Phổ khối lượng (MS)** bắn phá phân tử thành các mảnh ion rồi cân tỉ số khối lượng trên điện tích ($m/z$): peak ion phân tử $[M^+]$ có **$m/z$ lớn nhất** (bỏ qua peak đồng vị nhỏ liền kề $[M+1]^+$) cho biết trực tiếp **phân tử khối $M$**!
> - **Phổ hồng ngoại (IR)** chiếu bức xạ hồng ngoại làm các liên kết hóa học dao động (kéo giãn, uốn cong); mỗi loại nhóm chức hấp thụ năng lượng ở một vùng **số sóng $\tilde{\nu}\;(\text{cm}^{-1})$** riêng biệt như "dấu vân tay"!

#### 2.1. Công thức lập CTPT & Độ bất bão hòa $k$

Tỉ lệ nguyên tử lập công thức đơn giản nhất $\text{C}_x\text{H}_y\text{O}_z$ từ phần trăm khối lượng:
$$x : y : z = \frac{\%m_{\text{C}}}{12} : \frac{\%m_{\text{H}}}{1} : \frac{\%m_{\text{O}}}{16}$$

Liên hệ giữa CTĐGN và CTPT (từ $M$ trên phổ MS):
$$M_{\text{CTPT}} = n \cdot M_{\text{CTĐGN}} \quad (n \in \mathbb{N}^*)$$

Độ bất bão hòa $k$ của hợp chất hữu cơ:
$$k = \frac{2x + 2 - y + t - u}{2} = \pi + v \ge 0$$

#### 2.2. Bảng $4$ Phương pháp Tinh chế & Bảng số sóng đặc trưng Phổ IR

| Phương pháp tách biệt | Cơ sở vật lí tách chất | Ứng dụng & Ví dụ thực tế quen thuộc |
| :--- | :--- | :--- |
| **Chưng cất** (thường / phân đoạn) | Khác nhau về **nhiệt độ sôi ($t_s$)** của các chất lỏng tan vào nhau | Nấu rượu thủ công (tách ethanol $78{,}3^\circ\text{C}$ khỏi nước $100^\circ\text{C}$); lọc hóa dầu |
| **Chiết** (lỏng–lỏng / lỏng–rắn) | Khác nhau về **độ tan** trong hai dung môi không trộn lẫn | Tách tinh dầu sả khỏi nước bằng phễu chiết; ngâm rượu thuốc, pha trà |
| **Kết tinh** | Khác nhau về **độ tan theo nhiệt độ** của chất rắn | Làm đường phèn, tinh chế muối ăn, kết tinh dược phẩm độ tinh khiết cao |
| **Sắc kí cột** | Khác nhau về **khả năng hấp phụ** trên pha tĩnh và tốc độ di chuyển trong pha động | Tách hỗn hợp sắc tố lá cây (diệp lục, carotene), phân tích dược liệu |

| Nhóm chức / Hợp chất | Liên kết hấp thụ | Vùng số sóng đặc trưng ($\text{cm}^{-1}$) | Hình dạng peak trên phổ IR |
| :--- | :--- | :--- | :--- |
| **Alcohol / Phenol** ($-\text{OH}$) | $\text{O}-\text{H}$ | $3650\text{–}3200$ | Đỉnh **tù, rộng** (do liên kết hydrogen) |
| **Carboxylic acid** ($-\text{COOH}$) | $\text{O}-\text{H}$ và $\text{C=O}$ | $3300\text{–}2500$ (rất rộng) và $1760\text{–}1690$ | **Đủ cả hai** peak $\text{O}-\text{H}$ cực rộng và $\text{C=O}$ nhọn! |
| **Aldehyde** ($-\text{CHO}$) | $\text{C=O}$ và $\text{C}-\text{H}$ | $1740\text{–}1670$ và **$2850\text{–}2700$** (cặp đỉnh đôi) | Peak nhọn $\text{C=O}$ kèm cặp đỉnh đặc trưng của $\text{H}-\text{C=O}$ |
| **Ketone / Ester** | $\text{C=O}$ (không có $\text{O}-\text{H}$) | Ketone: $1725\text{–}1700$; Ester: $1750\text{–}1735$ | Peak **nhọn, mạnh**; **vắng mặt** dải tù $\text{O}-\text{H}$! |
| **Amine** ($-\text{NH}_2,\; -\text{NH}-$) | $\text{N}-\text{H}$ | $3500\text{–}3300$ | Đỉnh trung bình (bậc I có $2$ mũi, bậc II có $1$ mũi) |

> **[Công thức trọng tâm]** **Thuyết cấu tạo hóa học Butlerov & Phân biệt Đồng đẳng – Đồng phân:**
> - Trong phân tử hữu cơ, $\text{C}$ luôn hóa trị **IV**, $\text{H}$ hóa trị **I**, $\text{O}$ hóa trị **II**, $\text{N}$ hóa trị **III**; các nguyên tử liên kết theo một trật tự xác định gọi là cấu tạo hóa học.
> - **Đồng đẳng:** Cấu tạo tương tự nhau (cùng nhóm chức), tính chất hóa học tương tự, thành phần hơn kém nhau một hay nhiều nhóm $-\text{CH}_2-$ (VD: $\text{CH}_3\text{OH},\; \text{C}_2\text{H}_5\text{OH},\; \text{C}_3\text{H}_7\text{OH}$).
> - **Đồng phân:** Có **cùng CTPT** nhưng **khác công thức cấu tạo** (khác mạch carbon, vị trí liên kết bội/nhóm chức hoặc loại nhóm chức), nên có tính chất khác nhau!

### 3. Phân dạng bài tập & Phương pháp giải

#### Dạng 1: Chọn phương pháp tách biệt, tinh chế & Nhận diện nhóm chức qua phổ IR
- **Nhận diện:** Mô tả hỗn hợp cần tách hoặc cho hình ảnh / bảng số sóng phổ IR yêu cầu gọi tên nhóm chức.
- **Các bước giải:** Bước 1: Dựa vào trạng thái (rắn/lỏng) và tính tan để chọn đúng $1$ trong $4$ phương pháp tinh chế $\to$ Bước 2: Đọc phổ IR theo thứ tự ưu tiên: tìm trước peak nhọn $\text{C=O}$ ($\sim 1700\text{ cm}^{-1}$) rồi kiểm tra dải tù $\text{O}-\text{H}$ ($\sim 3300\text{ cm}^{-1}$) để phân loại ngay alcohol, aldehyde, ketone, ester hay carboxylic acid!

#### Dạng 2: Lập CTĐGN & CTPT kết hợp Phổ khối lượng MS
- **Nhận diện:** Cho $\%m_{\text{C}}, \%m_{\text{H}}, \%m_{\text{O}}$ (hoặc kết quả đốt cháy thu $\text{CO}_2, \text{H}_2\text{O}$) kèm giá trị $m/z$ của mảnh ion phân tử $[M^+]$.
- **Các bước giải:** Bước 1: Tính $n_{\text{C}} : n_{\text{H}} : n_{\text{O}}$ (nếu đề không ghi $\%m_{\text{O}}$, lấy $100\% - \%m_{\text{C}} - \%m_{\text{H}}$) để tìm CTĐGN $\to$ Bước 2: Đọc $M$ từ peak $[M^+]$ trên phổ MS, giải $n = \dfrac{M}{M_{\text{CTĐGN}}}$ $\to$ Bước 3: Hoặc tính trực tiếp $x = \dfrac{M\cdot \%m_{\text{C}}}{1200}$, $y = \dfrac{M\cdot \%m_{\text{H}}}{100}$, $z = \dfrac{M\cdot \%m_{\text{O}}}{1600}$!

#### Dạng 3: Tính độ bất bão hòa $k$ & Viết đồng phân cấu tạo không sót, không trùng
- **Nhận diện:** Cho CTPT như $\text{C}_4\text{H}_{10}\text{O}$ hoặc $\text{C}_3\text{H}_6\text{O}_2$, yêu cầu đếm và viết đồng phân.
- **Các bước giải:** Bước 1: Tính $k = \dfrac{2x + 2 - y}{2}$ để biết số liên kết $\pi$ / vòng $\to$ Bước 2: Viết lần lượt từng loại nhóm chức, đi từ **mạch carbon dài nhất (không nhánh) $\to$ rút bớt $1\text{ C}$ làm nhánh** $\to$ Bước 3: Dịch chuyển vị trí nhóm chức / nối đôi theo trục đối xứng của khung carbon để không viết trùng!

> **[Ví dụ minh họa]** **Đề bài:** Phân tích nguyên tố một hợp chất hữu cơ $X$ cho kết quả $\%m_{\text{C}} = 52{,}17\%$, $\%m_{\text{H}} = 13{,}04\%$, còn lại là oxygen. Phổ MS của $X$ cho peak ion phân tử $[M^+] = 46$, và phổ IR có peak hấp thụ tù rộng tại $3350\text{ cm}^{-1}$. Xác định CTPT và công thức cấu tạo của $X$.
> **Phân tích & Lời giải:**
> - **Bước 1 (Tính CTPT trực tiếp từ $M = 46$):** $\%m_{\text{O}} = 100 - 52{,}17 - 13{,}04 = 34{,}79\%$.
>   $x = \dfrac{46\cdot 52{,}17}{1200} \approx 2$; $y = \dfrac{46\cdot 13{,}04}{100} \approx 6$; $z = \dfrac{46\cdot 34{,}79}{1600} \approx 1 \implies$ CTPT của $X$ là $\text{C}_2\text{H}_6\text{O}$ ($k = 0$).
> - **Bước 2 (Kết hợp phổ IR):** $\text{C}_2\text{H}_6\text{O}$ có hai đồng phân là ethanol ($\text{CH}_3\text{CH}_2\text{OH}$) và dimethyl ether ($\text{CH}_3\text{OCH}_3$). Vì phổ IR có đỉnh tù rộng tại $3350\text{ cm}^{-1}$ (đặc trưng nhóm $-\text{OH}$), nên $X$ là **ethanol ($\text{CH}_3\text{CH}_2\text{OH}$)**!

### 4. Sai lầm cần tránh, Mẹo giải nhanh & Ứng dụng

> **[Bẫy & Sai lầm thường gặp]**
> 1. **Nhầm lẫn giữa Đồng đẳng và Đồng phân:** Đồng đẳng **khác** CTPT (hơn kém nhau $-\text{CH}_2-$), còn đồng phân có **cùng** CTPT nhưng khác cấu tạo!
> 2. **Đọc nhầm peak cao nhất (Base peak $100\%$) trên phổ MS là phân tử khối $M$:** Peak ion phân tử $[M^+]$ là peak có **$m/z$ lớn nhất** (nằm ngoài cùng bên phải), không nhất thiết là peak cao nhất!
> 3. **Quên kiểm tra oxygen khi phân tích nguyên tố:** Sau khi tính $m_{\text{C}} + m_{\text{H}}$, phải so sánh với $m_{\text{mẫu}}$; nếu nhỏ hơn thì phần chênh lệch chính là khối lượng oxygen ($m_{\text{O}}$).
> 4. **Đếm trùng đồng phân do xoay mạch $180^\circ$:** Viết $\text{CH}_3-\text{CH}_2-\text{CH}_2\text{OH}$ và $\text{HOCH}_2-\text{CH}_2-\text{CH}_3$ là **cùng một chất** (propan-1-ol)! Luôn gọi tên IUPAC kiểm tra để loại bản trùng.

> **[Mẹo giải nhanh]**
> - **Mẹo đọc nhanh phổ IR loại trừ 3 giây:** Có đỉnh tù $3300\text{ cm}^{-1}$ + KHÔNG có $1710\text{ cm}^{-1}$ $\to$ **Alcohol**; có CẢ hai $\to$ **Carboxylic acid**; CHỈ có đỉnh nhọn $1710\text{–}1740\text{ cm}^{-1}$ $\to$ **Aldehyde / Ketone / Ester**!
> - **Nhớ nhanh số đồng phân gốc alkyl $\text{C}_n\text{H}_{2n+1}-$:** $\text{C}_1$: $1$; $\text{C}_2$: $1$; $\text{C}_3$: $2$; $\text{C}_4$: $4$; $\text{C}_5$: $8$ (đọc thần chú *"1 – 1 – 2 – 4 – 8"* để đếm cực nhanh số đồng phân alcohol no đơn chức hay dẫn xuất monohalogen!).

> **[Ứng dụng thực tế]** Hệ thống kết hợp **Sắc kí khí – Khối phổ (GC–MS)** và **Phổ hồng ngoại (FTIR)** là "mắt thần" của khoa học hiện đại: kiểm định doping trong thể thao, giám định pháp y ma túy – độc chất, kiểm soát dư lượng thuốc bảo vệ thực vật trong nông sản xuất khẩu và xác định độ tinh khiết dược phẩm trước khi xuất xưởng!""",
        "exercises": [
            {
                "source_label": "Ví dụ 1 · Cơ bản (Tìm CTPT từ CTĐGN, phổ MS và phân biệt bằng phổ IR)",
                "prompt_markdown": r"""Hợp chất hữu cơ $X$ có công thức đơn giản nhất là $\text{CH}_2\text{O}$ và trên phổ khối lượng MS có peak ion phân tử $[M^+] = 60$. Tìm công thức phân tử của $X$, viết $2$ công thức cấu tạo đồng phân khác loại nhóm chức và nêu cách phân biệt chúng bằng phổ hồng ngoại IR.""",
                "hint_markdown": r"""**Bình luận tư duy:** Từ $M = 60 = n\cdot M_{\text{CH}_2\text{O}}$ tìm $n$, sau đó tính độ bất bão hòa $k$ để viết hai đồng phân thuộc loại carboxylic acid và ester.""",
                "solution_markdown": r"""- **Bước 1 (Tìm CTPT):** CTPT có dạng $(\text{CH}_2\text{O})_n$. Ta có $M_X = (12 + 2 + 16)n = 30n = 60 \implies n = 2$.
  Vậy CTPT của $X$ là $\text{C}_2\text{H}_4\text{O}_2$ (có độ bất bão hòa $k = \dfrac{2\cdot 2 + 2 - 4}{2} = 1$).
- **Bước 2 (Hai đồng phân khác loại nhóm chức và cách nhận diện bằng IR):**
  - **Acetic acid ($\text{CH}_3\text{COOH}$):** Trên phổ IR xuất hiện **cả hai** tín hiệu đặc trưng: peak nhọn $\text{C=O}$ vùng $1710\text{ cm}^{-1}$ và dải hấp thụ rất rộng $\text{O}-\text{H}$ acid ở vùng $3300\text{–}2500\text{ cm}^{-1}$.
  - **Methyl formate ($\text{HCOOCH}_3$):** Trên phổ IR có peak nhọn $\text{C=O}$ vùng $1740\text{ cm}^{-1}$ nhưng **không** có dải hấp thụ $\text{O}-\text{H}$ vùng $3300\text{–}2500\text{ cm}^{-1}$.""",
            },
            {
                "source_label": "Ví dụ 2 · Vận dụng (Phân tích nguyên tố kết hợp Phổ MS và Phổ IR)",
                "prompt_markdown": r"""Phân tích nguyên tố hợp chất hữu cơ $Y$ (có mùi thơm táo chín) thu được $\%m_{\text{C}} = 54{,}55\%$, $\%m_{\text{H}} = 9{,}09\%$, còn lại là oxygen. Phổ MS của $Y$ cho peak ion phân tử ở $m/z = 88$. Trên phổ IR của $Y$ có peak hấp thụ mạnh, nhọn tại $1740\text{ cm}^{-1}$ và không có tín hiệu trong vùng $3200\text{–}3600\text{ cm}^{-1}$. Xác định CTPT và loại hợp chất của $Y$.""",
                "hint_markdown": r"""**Bình luận tư duy:** Tính $\%m_{\text{O}} = 100\% - \%m_{\text{C}} - \%m_{\text{H}}$, lập tỉ lệ nguyên tử rồi dùng $M = 88$ tìm CTPT; sau đó đọc dữ kiện phổ IR để loại trừ carboxylic acid và kết luận nhóm chức.""",
                "solution_markdown": r"""- **Bước 1 (Tìm CTĐGN):** $\%m_{\text{O}} = 100 - 54{,}55 - 9{,}09 = 36{,}36\%$.
  $$x : y : z = \frac{54{,}55}{12} : \frac{9{,}09}{1} : \frac{36{,}36}{16} = 4{,}546 : 9{,}09 : 2{,}2725 = 2 : 4 : 1$$
  CTĐGN của $Y$ là $\text{C}_2\text{H}_4\text{O}$ ($M_{\text{ĐGN}} = 44$).
- **Bước 2 (Tìm CTPT từ phổ MS):** Với $M_Y = 88 \implies n = \dfrac{88}{44} = 2$. Vậy CTPT của $Y$ là $\text{C}_4\text{H}_8\text{O}_2$ ($k = 1$).
- **Bước 3 (Biện luận bằng phổ IR):** Peak nhọn tại $1740\text{ cm}^{-1}$ chứng tỏ $Y$ có liên kết $\text{C=O}$; không có đỉnh hấp thụ vùng $3200\text{–}3600\text{ cm}^{-1}$ chứng tỏ không có nhóm $-\text{OH}$. Vậy $Y$ thuộc loại **ester** no, đơn chức, mạch hở (ví dụ ethyl acetate $\text{CH}_3\text{COOC}_2\text{H}_5$).""",
            },
            {
                "source_label": "Ví dụ 3 · Vận dụng (Tính độ bất bão hòa k và viết đồng phân cấu tạo)",
                "prompt_markdown": r"""Tính độ bất bão hòa $k$ của hợp chất hữu cơ có CTPT $\text{C}_3\text{H}_8\text{O}$, viết tất cả các công thức cấu tạo đồng phân mạch hở và chỉ rõ các cặp đồng phân vị trí nhóm chức, đồng phân loại nhóm chức.""",
                "hint_markdown": r"""**Bình luận tư duy:** Khi $k = 0$, phân tử chỉ có liên kết đơn và mạch hở; nguyên tử $\text{O}$ có thể tạo nhóm $-\text{OH}$ (alcohol) hoặc cầu nối $-\text{O}-$ (ether).""",
                "solution_markdown": r"""- **Độ bất bão hòa:** $k = \dfrac{2\cdot 3 + 2 - 8}{2} = 0$ $\implies$ phân tử mạch hở, chỉ chứa liên kết đơn.
- **Ba công thức cấu tạo đồng phân của $\text{C}_3\text{H}_8\text{O}$:**
  1. $\text{CH}_3-\text{CH}_2-\text{CH}_2-\text{OH}$ (*propan-1-ol*).
  2. $\text{CH}_3-\text{CH(OH)}-\text{CH}_3$ (*propan-2-ol*).
  3. $\text{CH}_3-\text{O}-\text{CH}_2-\text{CH}_3$ (*ethyl methyl ether*).
- **Phân loại:** Chất (1) và chất (2) là **đồng phân vị trí nhóm chức**; chất (3) là **đồng phân loại nhóm chức** (ether) so với hai alcohol (1) và (2).""",
            },
        ],
        "quiz": [
            _mc(
                r"Để tách lớp tinh dầu sả (không tan trong nước và nhẹ hơn nước) ra khỏi lớp nước sau quá trình chưng cất lôi cuốn hơi nước, phương pháp thích hợp nhất là:",
                ["Kết tinh", "Chiết lỏng – lỏng", "Lọc thường", "Đun bay hơi"],
                1,
                r"Hai chất lỏng không trộn lẫn tách thành hai lớp riêng biệt nên dùng phễu chiết (phương pháp chiết lỏng – lỏng) để tách lấy lớp tinh dầu.",
            ),
            _mc(
                r"Peak hấp thụ mạnh và nhọn ở vùng số sóng khoảng $1710\text{ cm}^{-1}$ trên phổ hồng ngoại (IR) đặc trưng cho liên kết nào sau đây?",
                [r"$\text{O}-\text{H}$ (alcohol)", r"$\text{C=O}$ (carbonyl)", r"$\text{C}-\text{H}$ (alkane)", r"$\text{N}-\text{H}$ (amine)"],
                1,
                r"Liên kết $\text{C=O}$ trong aldehyde, ketone, carboxylic acid và ester có đỉnh hấp thụ nhọn, cường độ mạnh ở vùng $1670\text{–}1760\text{ cm}^{-1}$.",
            ),
            _mc(
                r"Cặp hợp chất nào sau đây thuộc cùng một **dãy đồng đẳng**?",
                [
                    r"$\text{CH}_3\text{OH}$ và $\text{C}_2\text{H}_5\text{OH}$",
                    r"$\text{C}_2\text{H}_5\text{OH}$ và $\text{CH}_3\text{OCH}_3$",
                    r"$\text{C}_2\text{H}_4$ và $\text{C}_2\text{H}_2$",
                    r"$\text{CH}_3\text{COOH}$ và $\text{HCOOCH}_3$",
                ],
                0,
                r"$\text{CH}_3\text{OH}$ và $\text{C}_2\text{H}_5\text{OH}$ đều là alcohol no đơn chức mạch hở và hơn kém nhau đúng một nhóm $-\text{CH}_2-$.",
            ),
            _mc(
                r"Độ bất bão hòa $k$ của hợp chất hữu cơ có công thức phân tử $\text{C}_4\text{H}_6\text{O}_2$ bằng:",
                ["$0$", "$1$", "$2$", "$3$"],
                2,
                r"$k = \dfrac{2\cdot 4 + 2 - 6}{2} = \dfrac{4}{2} = 2$.",
            ),
            _tf(
                r"Xét các phương pháp tách biệt, tinh chế và xác định công thức phân tử hợp chất hữu cơ:",
                [
                    r"Phương pháp chưng cất phân đoạn dùng để tách các chất lỏng tan vào nhau có nhiệt độ sôi khác nhau.",
                    r"Trên phổ khối lượng (MS), mảnh ion phân tử $[M^+]$ có giá trị $m/z$ lớn nhất giúp xác định phân tử khối $M$.",
                    r"Phổ hồng ngoại (IR) dùng để nhận biết sự có mặt của các nhóm chức (như $-\text{OH}$, $\text{C=O}$).",
                    r"Các chất đồng phân luôn có cùng công thức cấu tạo nhưng khác công thức phân tử.",
                ],
                [True, True, True, False],
                r"a) Đúng (nguyên tắc chưng cất). b) Đúng (peak $[M^+]$ cho biết phân tử khối). c) Đúng (dựa vào số sóng hấp thụ đặc trưng). d) Sai (đồng phân có cùng công thức phân tử nhưng khác công thức cấu tạo).",
            ),
            _sa(
                r"Một hợp chất hữu cơ $X$ có công thức đơn giản nhất là $\text{CH}_2\text{O}$. Trên phổ MS thấy peak ion phân tử $[M^+] = 60$. Số nguyên tử Carbon trong một phân tử $X$ bằng bao nhiêu?",
                ["2"],
                2.0,
                r"$M = (12 + 2 + 16)n = 30n = 60 \implies n = 2$ ($\text{C}_2\text{H}_4\text{O}_2$), có $2$ nguyên tử C.",
            ),
            _sa(
                r"Ứng với công thức phân tử $\text{C}_4\text{H}_{10}\text{O}$ có bao nhiêu đồng phân cấu tạo thuộc loại alcohol?",
                ["4"],
                4.0,
                r"Gốc butyl ($\text{C}_4\text{H}_9-$) có $4$ đồng phân: butan-1-ol, butan-2-ol, 2-methylpropan-1-ol và 2-methylpropan-2-ol.",
            ),
        ],
    },

    # =========================================================================
    # BÀI 6: ALKANE, ALKENE, ALKYNE & HYDROCARBON THƠM (ARENE)
    # =========================================================================
    {
        "id": "chem-11-kntt-4",
        "subject_id": "chemistry",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương IV: Hydrocarbon",
        "title": "Alkane, Alkene, Alkyne & Hydrocarbon thơm (Arene)",
        "summary": "Danh pháp IUPAC, đồng phân hình học cis–trans, quy tắc Markovnikov, cracking – reforming alkane, phản ứng đặc trưng của alkyne đầu mạch và vòng benzene (Arene).",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1106,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Sau khi học xong chuyên đề trung tâm của Hóa hữu cơ 11 này, em sẽ làm chủ cả $4$ họ Hydrocarbon:
> - Nắm chắc công thức tổng quát, danh pháp thay thế **IUPAC** và điều kiện xuất hiện **đồng phân hình học *cis–trans*** của alkene.
> - Giải thích được phản ứng đặc trưng của từng họ dựa vào bản chất liên kết ($\sigma$, $\pi$ và hệ vòng thơm): thế halogen & cracking/reforming (**alkane**), cộng **Markovnikov** & trùng hợp (**alkene**), thế ion $\text{Ag}^+$ đầu mạch (**alk-1-yne**), thế vòng & oxi hóa nhánh (**arene**).
> - Vận dụng thành thạo để nhận biết các khí/chất lỏng hydrocarbon và giải các bài toán đốt cháy, cộng bromine, kết tủa vàng nhạt và hiệu suất nitro hóa.

![Bản đồ cấu trúc và phản ứng đặc trưng của 4 họ Hydrocarbon: Alkane, Alkene, Alkyne và Arene](/diagrams/chemistry/chem-11-kntt-4.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** **Mối liên hệ "Cấu trúc liên kết $\rightarrow$ Tính chất hóa học" của $4$ họ Hydrocarbon:**
> - **Alkane** chỉ chứa liên kết đơn $\sigma$ bền vững nên khá trơ ở nhiệt độ thường, phản ứng đặc trưng là **thế** nguyên tử $\text{H}$ (cần ánh sáng/nhiệt độ).
> - **Alkene** ($1$ nối $\pi$) và **Alkyne** ($2$ nối $\pi$) có liên kết $\pi$ kém bền, dễ đứt nên phản ứng đặc trưng là **cộng** ($\text{H}_2, \text{Br}_2, \text{HX}, \text{H}_2\text{O}$) và **trùng hợp**! Riêng **alk-1-yne** có nguyên tử $\text{H}$ gắn vào $\equiv\text{CH}$ linh động nên thế được bằng ion $\text{Ag}^+$!
> - **Arene (Benzene, Toluene)** có hệ $6$ electron $\pi$ liên hợp khép kín rất bền trên vòng $6$ cạnh phẳng nên **"dễ thế, khó cộng, bền với chất oxi hóa thông thường"**!

#### 2.1. Các phản ứng đặc trưng trọng tâm

Phản ứng cộng $\text{HBr}$ vào propene tuân theo quy tắc Markovnikov (sản phẩm chính):
$$\text{CH}_3-\text{CH}=\text{CH}_2 + \text{HBr} \longrightarrow \text{CH}_3-\text{CHBr}-\text{CH}_3\text{ (2-bromopropane)}$$

Phản ứng nhận biết alk-1-yne bằng thuốc thử $\text{AgNO}_3/\text{NH}_3$:
$$\text{R}-\text{C}\equiv\text{CH} + [\text{Ag(NH}_3)_2]\text{OH} \longrightarrow \text{R}-\text{C}\equiv\text{CAg}\downarrow\text{ (vàng nhạt)} + 2\text{NH}_3 + \text{H}_2\text{O}$$

Phản ứng nitro hóa benzene (đặc trưng thế nhân thơm):
$$\text{C}_6\text{H}_6 + \text{HNO}_3(\text{đặc}) \xrightarrow{\text{H}_2\text{SO}_4\text{ đặc},\; t^\circ} \text{C}_6\text{H}_5\text{NO}_2\text{ (nitrobenzene)} + \text{H}_2\text{O}$$

Tương quan đốt cháy Hydrocarbon mạch hở (số nối $\pi$ là $k$):
$$n_{\text{CO}_2} - n_{\text{H}_2\text{O}} = (k - 1)\cdot n_{\text{HC}}$$

#### 2.2. Bảng đối chiếu toàn diện $4$ họ Hydrocarbon

| Họ Hydrocarbon | Công thức chung | Phản ứng đặc trưng nhất | Thuốc thử nhận biết & Hiện tượng |
| :--- | :--- | :--- | :--- |
| **Alkane** | $\text{C}_n\text{H}_{2n+2}$ ($n \ge 1$) | **Thế** $\text{Cl}_2/\text{Br}_2$ (ánh sáng, ưu tiên C bậc cao); **Cracking** (bẻ mạch); **Reforming** (tăng chỉ số octane) | Không làm mất màu nước $\text{Br}_2$, $\text{KMnO}_4$; đốt cháy cho $n_{\text{H}_2\text{O}} > n_{\text{CO}_2}$ |
| **Alkene** | $\text{C}_n\text{H}_{2n}$ ($n \ge 2$) | **Cộng** $\text{H}_2, \text{Br}_2, \text{HX}, \text{H}_2\text{O}$ (Markovnikov); **Trùng hợp** tạo PE, PP | Làm mất màu nước $\text{Br}_2$ và dung dịch $\text{KMnO}_4$ ở $t^\circ$ thường (tạo $\text{MnO}_2\downarrow$ nâu đen) |
| **Alkyne** | $\text{C}_n\text{H}_{2n-2}$ ($n \ge 2$) | Cộng $2$ nấc (xúc tác Lindlar $\text{Pd/PbCO}_3$ dừng ở alkene); cộng $\text{H}_2\text{O}$ ($\text{C}_2\text{H}_2 \to \text{CH}_3\text{CHO}$) | **Alk-1-yne** tạo **kết tủa vàng nhạt** với $\text{AgNO}_3/\text{NH}_3$ ($\text{C}_2\text{H}_2 \to \text{Ag}_2\text{C}_2\downarrow$) |
| **Arene** (đồng đẳng benzene) | $\text{C}_n\text{H}_{2n-6}$ ($n \ge 6$) | **Thế vòng** ($\text{Br}_2/\text{FeBr}_3$, $\text{HNO}_3/\text{H}_2\text{SO}_4$ đặc — nhóm $-\text{CH}_3$ định hướng *o-, p-*); cộng $\text{H}_2$ (Ni, $t^\circ$) | **Benzene:** không mất màu $\text{Br}_2, \text{KMnO}_4$; **Toluene:** mất màu $\text{KMnO}_4$ khi **đun nóng**; **Styrene:** mất màu ngay $t^\circ$ thường! |

> **[Công thức trọng tâm]** **Hai quy tắc vàng không thể quên trong Chương Hydrocarbon:**
> - **Điều kiện đồng phân hình học *cis–trans* của alkene** ($\text{abC=Ccd}$): Phải thỏa mãn **đồng thời** $a \neq b$ **và** $c \neq d$! Do đó alk-1-ene ($\text{CH}_2=\text{CH}-\text{R}$, có $2$ H giống nhau ở $\text{C}_1$) **không bao giờ** có đồng phân hình học; alkene đơn giản nhất có *cis–trans* là **but-2-ene** ($\text{CH}_3-\text{CH}=\text{CH}-\text{CH}_3$).
> - **Quy tắc Markovnikov ("Giàu thêm giàu"):** Khi cộng tác nhân bất đối xứng $\text{HX}$ ($\text{HBr, HCl, H}_2\text{O}$) vào liên kết đôi bất đối xứng, nguyên tử **$\text{H}$** ưu tiên cộng vào nguyên tử $\text{C}$ mang **nhiều $\text{H}$ hơn** (bậc thấp hơn), còn gốc **$\text{X}$** cộng vào $\text{C}$ ít $\text{H}$ hơn!

### 3. Phân dạng bài tập & Phương pháp giải

#### Dạng 1: Gọi tên IUPAC, xét đồng phân hình học & dự đoán sản phẩm chính
- **Nhận diện:** Cho CTCT gọi tên IUPAC, hỏi chất nào có *cis–trans*, tìm sản phẩm chính phản ứng thế alkane hoặc cộng $\text{HBr}$ vào alkene.
- **Các bước giải:** Bước 1: Chọn mạch carbon dài nhất chứa liên kết bội, đánh số từ đầu **gần liên kết bội nhất** (với alkane thì gần nhánh nhất) $\to$ Bước 2: Kiểm tra $a \neq b$ và $c \neq d$ tại hai carbon của $\text{C=C}$ $\to$ Bước 3: Áp dụng quy tắc thế vào C bậc cao (alkane) hoặc cộng Markovnikov (alkene).

#### Dạng 2: Nhận biết Hydrocarbon bằng thuốc thử hóa học
- **Nhận diện:** Phân biệt các bình khí (ethane, ethylene, acetylene) hoặc chất lỏng (hexane, hex-1-ene, benzene, toluene, styrene).
- **Các bước giải:** Bước 1: Dùng $\text{AgNO}_3/\text{NH}_3$ tách riêng **alk-1-yne** (kết tủa vàng nhạt) $\to$ Bước 2: Dùng nước $\text{Br}_2$ (hoặc $\text{KMnO}_4$ ở $t^\circ$ thường) tách nhóm có nối đôi tự do (**alkene, styrene**) $\to$ Bước 3: Dùng dung dịch $\text{KMnO}_4$ **đun nóng** phân biệt **toluene** (mất màu tím) với **benzene / alkane** (không hiện tượng).

#### Dạng 3: Bài toán đốt cháy & Dẫn hỗn hợp khí qua bình $\text{AgNO}_3/\text{NH}_3$, bình nước $\text{Br}_2$
- **Nhận diện:** Tính khối lượng bình $\text{Br}_2$ tăng, tính thành phần hỗn hợp khí, xác định CTPT hydrocarbon.
- **Các bước giải:** Bước 1: Nhớ bản chất **khối lượng bình $\text{Br}_2$ tăng $=$ khối lượng hydrocarbon không no bị hấp thụ**; khí thoát ra khỏi bình $\text{Br}_2$ dư là alkane $\to$ Bước 2: Dùng $n_{\text{alkane}} = n_{\text{H}_2\text{O}} - n_{\text{CO}_2}$, $n_{\text{alkene}} \Rightarrow n_{\text{CO}_2} = n_{\text{H}_2\text{O}}$, và số nguyên tử $\text{C} = \dfrac{n_{\text{CO}_2}}{n_{\text{HC}}}$.

> **[Ví dụ minh họa]** **Đề bài:** Phân biệt $3$ chất lỏng không màu mất nhãn: benzene ($\text{C}_6\text{H}_6$), toluene ($\text{C}_6\text{H}_5\text{CH}_3$) và styrene ($\text{C}_6\text{H}_5\text{CH=CH}_2$) chỉ bằng **một** thuốc thử duy nhất.
> **Phân tích & Lời giải:**
> - Chọn thuốc thử duy nhất là **dung dịch $\text{KMnO}_4$**:
> - **Ở nhiệt độ thường:** Nhỏ $\text{KMnO}_4$ vào $3$ mẫu thử và lắc đều. Mẫu làm **mất màu tím ngay ở nhiệt độ thường** (xuất hiện kết tủa nâu đen $\text{MnO}_2$) là **styrene** (do chứa nhóm vinyl $-\text{CH=CH}_2$).
> - **Đun nóng nhẹ** hai mẫu còn lại: Mẫu làm **mất màu tím $\text{KMnO}_4$ khi đun nóng** là **toluene** (nhánh $-\text{CH}_3$ bị oxi hóa thành $-\text{COOK}$). Mẫu **không hiện tượng** cả khi đun nóng là **benzene**.

### 4. Sai lầm cần tránh, Mẹo giải nhanh & Ứng dụng

> **[Bẫy & Sai lầm thường gặp]**
> 1. **Cho rằng mọi alkyne đều phản ứng với $\text{AgNO}_3/\text{NH}_3$:** Chỉ **alk-1-yne** (nối ba nằm ở **đầu mạch** có $-\text{C}\equiv\text{CH}$) mới tạo kết tủa vàng! But-2-yne ($\text{CH}_3-\text{C}\equiv\text{C}-\text{CH}_3$) **không** phản ứng!
> 2. **Nhầm lẫn phản ứng của benzene với nước bromine:** Benzene **không** làm mất màu nước bromine ở điều kiện thường; nó chỉ tham gia phản ứng thế với **$\text{Br}_2$ khan** khi có xúc tác bột $\text{Fe}/\text{FeBr}_3$ và đun nóng!
> 3. **Nhầm Cracking và Reforming dầu mỏ:** **Cracking** là *bẻ gãy* mạch dài thành mạch ngắn ($\text{alkane} \to \text{alkane ngắn} + \text{alkene}$); **Reforming** là *sắp xếp lại* mạch thẳng thành mạch nhánh hoặc vòng thơm (số C giữ nguyên!) để nâng **chỉ số octane**.
> 4. **Sai tỉ lệ kết tủa của acetylene:** Acetylene ($\text{HC}\equiv\text{CH}$) có **hai** nguyên tử H đầu mạch nên $1\text{ mol C}_2\text{H}_2$ phản ứng với **$2\text{ mol AgNO}_3$** tạo $\text{Ag}_2\text{C}_2\downarrow$ ($M = 240$), còn các alk-1-yne khác chỉ thế $1\text{ Ag}$!

> **[Mẹo giải nhanh]**
> - **Cứ nhìn số mol $\text{CO}_2$ và $\text{H}_2\text{O}$ khi đốt cháy $1$ HC mạch hở:** $n_{\text{H}_2\text{O}} > n_{\text{CO}_2} \implies$ **Alkane** ($n_{\text{alkane}} = n_{\text{H}_2\text{O}} - n_{\text{CO}_2}$); $n_{\text{H}_2\text{O}} = n_{\text{CO}_2} \implies$ **Alkene**; $n_{\text{CO}_2} > n_{\text{H}_2\text{O}} \implies$ **Alkyne / Alkadiene** ($n_{\text{alkyne}} = n_{\text{CO}_2} - n_{\text{H}_2\text{O}}$).
> - **Mẹo kiểm tra độ bền vòng thơm:** Styrene vừa có vòng benzene vừa có nối đôi ngoài vòng $\to$ ưu tiên tính chất của nối đôi (làm mất màu $\text{Br}_2$ và $\text{KMnO}_4$ ngay ở $t^\circ$ thường) và trùng hợp tạo nhựa PS!

> **[Ứng dụng thực tế]** Hydrocarbon từ dầu mỏ và khí thiên nhiên là nguồn năng lượng và nguyên liệu hóa dầu số 1 của nhân loại: khí gas nấu ăn LPG ($\text{C}_3\text{H}_8, \text{C}_4\text{H}_{10}$), xăng RON 92/95 (chỉ số octane cao chống kích nổ động cơ nhờ reforming), **ethylene** kích thích chín trái cây và trùng hợp thành nhựa PE, **acetylene** dùng trong đèn xì hàn cắt kim loại ($> 3000^\circ\text{C}$), còn **benzene – toluene – styrene** là nguyên liệu tổng hợp nhựa PS, cao su, thuốc nhuộm và dược phẩm!""",
        "exercises": [
            {
                "source_label": "Ví dụ 1 · Cơ bản (Nhận biết 3 khí hydrocarbon mạch hở)",
                "prompt_markdown": r"""Trình bày phương pháp hóa học để phân biệt $3$ bình khí riêng biệt mất nhãn: ethane ($\text{C}_2\text{H}_6$), ethylene ($\text{C}_2\text{H}_4$) và acetylene ($\text{C}_2\text{H}_2$). Viết các phương trình hóa học minh họa.""",
                "hint_markdown": r"""**Bình luận tư duy:** Tách riêng acetylene đầu tiên bằng $\text{AgNO}_3/\text{NH}_3$ (kết tủa vàng nhạt), sau đó phân biệt hai khí còn lại bằng nước bromine.""",
                "solution_markdown": r"""- **Bước 1:** Dẫn lần lượt $3$ mẫu khí đi qua dung dịch $\text{AgNO}_3/\text{NH}_3$:
  - Khí tạo **kết tủa vàng nhạt** là acetylene ($\text{C}_2\text{H}_2$):
    $$\text{HC}\equiv\text{CH} + 2[\text{Ag(NH}_3)_2]\text{OH} \longrightarrow \text{AgC}\equiv\text{CAg}\downarrow + 4\text{NH}_3 + 2\text{H}_2\text{O}$$
  - Hai khí không hiện tượng là ethane và ethylene.
- **Bước 2:** Dẫn hai khí còn lại qua dung dịch nước bromine ($\text{Br}_2$ màu nâu đỏ):
  - Khí làm **mất màu nước bromine** là ethylene ($\text{C}_2\text{H}_4$): $\text{CH}_2=\text{CH}_2 + \text{Br}_2 \to \text{CH}_2\text{Br}-\text{CH}_2\text{Br}$.
  - Khí không làm mất màu nước bromine là ethane ($\text{C}_2\text{H}_6$).""",
            },
            {
                "source_label": "Ví dụ 2 · Vận dụng (Hỗn hợp ethylene và acetylene)",
                "prompt_markdown": r"""Dẫn $7{,}437\text{ L}$ (đkc, $24{,}79\text{ L/mol}$) hỗn hợp khí gồm ethylene ($\text{C}_2\text{H}_4$) và acetylene ($\text{C}_2\text{H}_2$) đi qua dung dịch $\text{AgNO}_3/\text{NH}_3$ dư thu được $24{,}0\text{ g}$ kết tủa vàng nhạt $\text{Ag}_2\text{C}_2$ ($M = 240$). Khí thoát ra dẫn tiếp qua bình đựng nước $\text{Br}_2$ dư thấy hấp thụ hoàn toàn. Tính khối lượng bình nước bromine tăng thêm.""",
                "hint_markdown": r"""**Bình luận tư duy:** Chỉ $\text{C}_2\text{H}_2$ bị giữ lại ở bình $\text{AgNO}_3/\text{NH}_3$; khí thoát ra là toàn bộ $\text{C}_2\text{H}_4$ và bị hấp thụ hết ở bình $\text{Br}_2$, nên $\Delta m_{\text{bình Br}_2} = m_{\text{C}_2\text{H}_4}$.""",
                "solution_markdown": r"""- **Bước 1:** Tổng số mol hỗn hợp khí: $n_{\text{hh}} = \dfrac{7{,}437}{24{,}79} = 0{,}30\text{ mol}$.
- **Bước 2 (Tính số mol $\text{C}_2\text{H}_2$ từ kết tủa):**
  $$n_{\text{C}_2\text{H}_2} = n_{\text{Ag}_2\text{C}_2} = \frac{24{,}0}{240} = 0{,}10\text{ mol}$$
- **Bước 3 (Tính khối lượng bình $\text{Br}_2$ tăng):**
  $$n_{\text{C}_2\text{H}_4} = 0{,}30 - 0{,}10 = 0{,}20\text{ mol} \implies \Delta m_{\text{bình Br}_2} = m_{\text{C}_2\text{H}_4} = 0{,}20 \cdot 28 = 5{,}6\text{ g}$$""",
            },
            {
                "source_label": "Ví dụ 3 · Vận dụng (Phản ứng nitro hóa benzene & hiệu suất)",
                "prompt_markdown": r"""Đun nóng $39\text{ g}$ benzene ($\text{C}_6\text{H}_6$, $M = 78$) với hỗn hợp $\text{HNO}_3$ đặc và $\text{H}_2\text{SO}_4$ đặc dư. Biết hiệu suất phản ứng nitro hóa đạt $80\%$, tính khối lượng nitrobenzene ($\text{C}_6\text{H}_5\text{NO}_2$, $M = 123$) thu được.""",
                "hint_markdown": r"""**Bình luận tư duy:** Phản ứng nitro hóa diễn ra theo tỉ lệ mol $1 : 1$; nhân số mol lí thuyết với hiệu suất $80\%$ để thu được số mol sản phẩm thực tế.""",
                "solution_markdown": r"""- Phương trình phản ứng: $\text{C}_6\text{H}_6 + \text{HNO}_3(\text{đặc}) \xrightarrow{\text{H}_2\text{SO}_4\text{ đặc},\; t^\circ} \text{C}_6\text{H}_5\text{NO}_2 + \text{H}_2\text{O}$.
- Số mol benzene ban đầu: $n_{\text{C}_6\text{H}_6} = \dfrac{39}{78} = 0{,}5\text{ mol}$.
- Số mol nitrobenzene thực tế tạo thành ($H = 80\%$):
  $$n_{\text{C}_6\text{H}_5\text{NO}_2} = 0{,}5 \cdot \frac{80}{100} = 0{,}4\text{ mol} \implies m_{\text{C}_6\text{H}_5\text{NO}_2} = 0{,}4 \cdot 123 = 49{,}2\text{ g}$$""",
            },
        ],
        "quiz": [
            _mc(
                r"Sản phẩm **chính** khi cho propene ($\text{CH}_3-\text{CH}=\text{CH}_2$) tác dụng với $\text{HBr}$ theo quy tắc Markovnikov là:",
                [
                    r"$\text{CH}_3-\text{CH}_2-\text{CH}_2\text{Br}$",
                    r"$\text{CH}_3-\text{CHBr}-\text{CH}_3$",
                    r"$\text{CH}_2\text{Br}-\text{CH}=\text{CH}_2$",
                    r"$\text{CH}_3-\text{CBr}=\text{CH}_2$",
                ],
                1,
                r"Theo Markovnikov, nguyên tử H cộng vào carbon bậc thấp ($=\text{CH}_2$) còn Br cộng vào $-\text{CH}=$ tạo 2-bromopropane.",
            ),
            _mc(
                r"Alkene nào sau đây có **đồng phân hình học *cis–trans***?",
                [
                    r"Propene ($\text{CH}_3-\text{CH}=\text{CH}_2$)",
                    r"But-1-ene ($\text{CH}_3-\text{CH}_2-\text{CH}=\text{CH}_2$)",
                    r"But-2-ene ($\text{CH}_3-\text{CH}=\text{CH}-\text{CH}_3$)",
                    r"2-methylpropene ($(\text{CH}_3)_2\text{C}=\text{CH}_2$)",
                ],
                2,
                r"Chỉ but-2-ene thỏa mãn đồng thời $a \neq b$ ($\text{CH}_3 \neq \text{H}$) và $c \neq d$ ($\text{CH}_3 \neq \text{H}$) ở hai nguyên tử carbon mang nối đôi.",
            ),
            _mc(
                r"Trong công nghiệp lọc hóa dầu, quá trình biến đổi alkane mạch thẳng thành alkane mạch nhánh hoặc hydrocarbon thơm nhằm tăng chỉ số octane của xăng được gọi là:",
                ["Cracking", "Reforming", "Trùng hợp", "Hydrate hóa"],
                1,
                r"Quá trình reforming sắp xếp lại khung carbon của alkane mạch thẳng thành mạch nhánh/vòng thơm giúp xăng có chỉ số octane cao, chống kích nổ động cơ.",
            ),
            _mc(
                r"Chất nào sau đây làm mất màu dung dịch $\text{KMnO}_4$ khi **đun nóng**, nhưng **không** làm mất màu dung dịch $\text{KMnO}_4$ ở nhiệt độ thường?",
                [r"Benzene ($\text{C}_6\text{H}_6$)", r"Toluene ($\text{C}_6\text{H}_5\text{CH}_3$)", r"Styrene ($\text{C}_6\text{H}_5\text{CH}=\text{CH}_2$)", r"Ethylene ($\text{CH}_2=\text{CH}_2$)"],
                1,
                r"Toluene có nhóm $-\text{CH}_3$ gắn trực tiếp vào vòng thơm nên chỉ bị oxi hóa bởi $\text{KMnO}_4$ khi đun nóng (còn benzene không phản ứng, styrene và ethylene phản ứng ngay ở $t^\circ$ thường).",
            ),
            _tf(
                r"Xét các hydrocarbon mạch hở và hydrocarbon thơm (Arene):",
                [
                    r"Alkane chỉ chứa liên kết đơn ($\sigma$) nên phản ứng đặc trưng là phản ứng thế halogen.",
                    r"Ethylene ($\text{CH}_2=\text{CH}_2$) làm mất màu dung dịch nước bromine ở điều kiện thường.",
                    r"Acetylene ($\text{CH}\equiv\text{CH}$) phản ứng với $\text{AgNO}_3/\text{NH}_3$ tạo kết tủa màu vàng nhạt.",
                    r"Benzene ($\text{C}_6\text{H}_6$) dễ dàng làm mất màu dung dịch nước $\text{Br}_2$ ở điều kiện thường không cần xúc tác.",
                ],
                [True, True, True, False],
                r"a) Đúng (phản ứng đặc trưng của alkane). b) Đúng (cộng $\text{Br}_2$ vào nối đôi $\text{C=C}$). c) Đúng (tạo $\text{Ag}-\text{C}\equiv\text{C}-\text{Ag}\downarrow$). d) Sai (vòng benzene bền nên không làm mất màu nước bromine ở điều kiện thường).",
            ),
            _sa(
                r"Đốt cháy hoàn toàn $0{,}2\text{ mol}$ một alkene thu được $0{,}6\text{ mol}$ khí $\text{CO}_2$. Phân tử khối của alkene đó bằng bao nhiêu ($\text{C} = 12,\; \text{H} = 1$)?",
                ["42"],
                42.0,
                r"Số nguyên tử C là $n = \dfrac{0{,}6}{0{,}2} = 3 \implies \text{C}_3\text{H}_6$ có $M = 3\cdot 12 + 6 = 42$.",
                unit="g/mol",
            ),
            _sa(
                r"Sục hoàn toàn $0{,}05\text{ mol}$ propyne ($\text{CH}_3-\text{C}\equiv\text{CH}$) vào lượng dư dung dịch $\text{AgNO}_3/\text{NH}_3$. Khối lượng kết tủa vàng nhạt ($\text{CH}_3-\text{C}\equiv\text{CAg}$, $M = 147$) thu được bằng bao nhiêu gam?",
                ["7,35", "7.35"],
                7.35,
                r"$n_{\text{kết tủa}} = n_{\text{propyne}} = 0{,}05\text{ mol} \implies m = 0{,}05 \cdot 147 = 7{,}35\text{ g}$.",
                unit="g",
            ),
        ],
    },

    # =========================================================================
    # BÀI 7: DẪN XUẤT HALOGEN (MỚI — CHUẨN GDPT 2018)
    # =========================================================================
    {
        "id": "chem-11-halogen-dx",
        "subject_id": "chemistry",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương V: Dẫn xuất Halogen – Alcohol – Phenol",
        "title": "Dẫn xuất Halogen (Cấu tạo, Phản ứng thế/tách & Ứng dụng)",
        "summary": "Khái niệm, bậc và danh pháp IUPAC của dẫn xuất halogen; so sánh cơ chế phản ứng thế nhóm -OH (NaOH/H2O) với tách HX theo quy tắc Zaitsev (NaOH/EtOH) và tác động môi trường của CFC.",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1107,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Sau khi học xong chuyên đề cầu nối giữa Hydrocarbon và các dẫn xuất chứa Oxygen này, em sẽ nắm vững:
> - Khái niệm, cách xác định **bậc của dẫn xuất halogen**, gọi tên thay thế IUPAC và tên thông thường của các dẫn xuất halogen quen thuộc.
> - Giải thích được đặc điểm vật lí và bản chất hai phản ứng hóa học trung tâm: **phản ứng thế nguyên tử halogen bằng nhóm $-\text{OH}$** ($\text{NaOH}/\text{H}_2\text{O}$) và **phản ứng tách $\text{HX}$ tạo alkene theo quy tắc Zaitsev** ($\text{NaOH}/\text{C}_2\text{H}_5\text{OH}$).
> - Hiểu rõ vai trò trong tổng hợp hữu cơ – công nghiệp nhựa (PVC, Teflon) và tác hại môi trường của **CFC** đối với tầng ozone cũng như thuốc trừ sâu hữu cơ khó phân hủy.

![Sơ đồ so sánh phản ứng thế nhóm -OH (NaOH/H2O) và phản ứng tách HX theo quy tắc Zaitsev (NaOH/EtOH) của dẫn xuất Halogen](/diagrams/chemistry/chem-11-halogen-dx.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** **Tại sao cùng là $\text{NaOH}$ nhưng đổi dung môi từ Nước sang Ethanol lại đổi hẳn hướng phản ứng?** Trong phân tử dẫn xuất halogen $\text{R}-\text{X}$ ($\text{X} = \text{F, Cl, Br, I}$), do halogen có độ âm điện lớn hơn carbon nên liên kết $\text{C}^{\delta+}-\text{X}^{\delta-}$ bị phân cực mạnh về phía $\text{X}$. Khi đun trong **dung dịch kiềm nước ($\text{NaOH}/\text{H}_2\text{O}$)**, ion $\text{OH}^-$ tấn công trực tiếp vào $\text{C}^{\delta+}$ đẩy $\text{X}^-$ ra để **thế thành nhóm $-\text{OH}$ (alcohol)**; còn khi đun trong **dung dịch kiềm cồn ($\text{NaOH}/\text{C}_2\text{H}_5\text{OH}$)**, môi trường ít phân cực ưu tiên tách một phân tử $\text{HX}$ để tạo **liên kết đôi $\text{C=C}$ (alkene)**!

#### 2.1. Hai phản ứng hóa học đặc trưng của Dẫn xuất Halogen

Phản ứng thế nguyên tử halogen bằng nhóm $-\text{OH}$ (thủy phân trong kiềm nước):
$$\text{R}-\text{X} + \text{NaOH} \xrightarrow{\text{H}_2\text{O},\; t^\circ} \text{R}-\text{OH} + \text{NaX}$$

Phản ứng tách $\text{HX}$ tạo alkene (kiềm trong ethanol):
$$\text{CH}_3-\text{CHBr}-\text{CH}_2-\text{CH}_3 + \text{NaOH} \xrightarrow{\text{C}_2\text{H}_5\text{OH},\; t^\circ} \text{CH}_3-\text{CH}=\text{CH}-\text{CH}_3\text{ (chính)} + \text{NaBr} + \text{H}_2\text{O}$$

Thứ tự tăng dần khả năng thế của liên kết $\text{C}-\text{X}$:
$$\text{R}-\text{F} < \text{R}-\text{Cl} < \text{R}-\text{Br} < \text{R}-\text{I}$$

#### 2.2. Đối chiếu Phản ứng Thế vs Phản ứng Tách & Danh pháp thường gặp

| Tiêu chí so sánh | Phản ứng **Thế** nhóm $-\text{OH}$ (Thủy phân) | Phản ứng **Tách** $\text{HX}$ (Tạo alkene) |
| :--- | :--- | :--- |
| Điều kiện dung môi | Dung dịch $\text{NaOH}$ hoặc $\text{KOH}$ trong **nước ($\text{H}_2\text{O}$)**, đun nóng | Dung dịch $\text{NaOH}$ hoặc $\text{KOH}$ trong **ethanol ($\text{C}_2\text{H}_5\text{OH}$)**, đun nóng |
| Sản phẩm hữu cơ chính | **Alcohol** ($\text{R}-\text{OH}$) giữ nguyên khung liên kết đơn | **Alkene** (tạo thêm liên kết đôi $\text{C=C}$) |
| Quy tắc định hướng | Thay đúng vị trí nguyên tử $\text{X}$ bằng $-\text{OH}$ | **Quy tắc Zaitsev:** Tách $\text{X}$ cùng $\text{H}$ ở $\text{C}$ kế cận **bậc cao hơn (ít $\text{H}$ hơn)**! |
| Trường hợp đặc biệt | Dẫn xuất aryl ($\text{C}_6\text{H}_5\text{Cl}$) và vinyl ($\text{CH}_2=\text{CHCl}$) cực bền, **không** thủy phân ở $t^\circ$ thường | Dẫn xuất như $\text{CH}_3\text{Cl}$ (chỉ có $1\text{ C}$) hoặc $\text{C}_6\text{H}_5\text{CH}_2\text{Cl}$ **không** có $\text{H}$ ở $\text{C}$ kế cận nên không tách được $\text{HX}$ |

| Công thức cấu tạo | Tên thay thế (IUPAC) | Tên thông thường / Ứng dụng nổi bật |
| :--- | :--- | :--- |
| $\text{CH}_2\text{Cl}_2$; $\text{CHCl}_3$ | Dichloromethane; Trichloromethane | Dung môi hữu cơ; **Chloroform** (trước đây làm chất gây mê) |
| $\text{CHI}_3$ | Triiodomethane | **Iodoform** (tinh thể màu vàng, chất sát trùng) |
| $\text{CH}_2=\text{CH}-\text{Cl}$ | Chloroethene | **Vinyl chloride** (monomer sản xuất nhựa **PVC**) |
| $\text{CF}_2=\text{CF}_2$ | Tetrafluoroethene | Monomer tổng hợp **Teflon (PTFE)** phủ chảo chống dính |
| $\text{CF}_2\text{Cl}_2$ (CFC-12) | Dichlorodifluoromethane | Từng làm chất sinh hàn $\to$ **bị cấm** theo Nghị định thư Montreal (thủng tầng ozone) |

> **[Công thức trọng tâm]** **Phân biệt bậc dẫn xuất halogen & Quy tắc Zaitsev ("Nghèo càng nghèo"):**
> - **Bậc của dẫn xuất halogen** bằng bậc của nguyên tử carbon liên kết trực tiếp với nguyên tử halogen (VD: $\text{CH}_3\text{CH}_2\text{Br}$ bậc I; $\text{CH}_3\text{CHBrCH}_3$ bậc II; $(\text{CH}_3)_3\text{C}-\text{Br}$ bậc III).
> - **Quy tắc Zaitsev:** Khi tách $\text{HX}$ khỏi dẫn xuất halogen bất đối xứng, nguyên tử $\text{X}$ ưu tiên tách cùng nguyên tử $\text{H}$ gắn trên nguyên tử $\text{C}$ bên cạnh có **ít $\text{H}$ hơn** (bậc cao hơn) để tạo ra alkene có nhiều nhóm thế hơn (nhiệt động bền hơn) làm sản phẩm chính!

### 3. Phân dạng bài tập & Phương pháp giải

#### Dạng 1: Viết đồng phân, xác định bậc & gọi tên IUPAC dẫn xuất halogen
- **Nhận diện:** Đếm đồng phân $\text{C}_4\text{H}_9\text{Cl}$, xác định bậc I/II/III, gọi tên theo IUPAC.
- **Các bước giải:** Bước 1: Dùng chuỗi số đồng phân gốc alkyl (*"1 – 1 – 2 – 4 – 8"*) để đếm nhanh dẫn xuất monohalogen no $\to$ Bước 2: Đánh số mạch chính ưu tiên gần liên kết bội trước, sau đó đến vị trí nhánh/nguyên tử halogen (gọi tên theo thứ tự chữ cái tiếng Anh: *bromo $\to$ chloro $\to$ fluoro $\to$ iodo*).

#### Dạng 2: Dự đoán sản phẩm chính của phản ứng Thế ($\text{NaOH}/\text{H}_2\text{O}$) và Tách ($\text{NaOH}/\text{EtOH}$)
- **Nhận diện:** Cùng một dẫn xuất halogen nhưng đặt trong hai điều kiện dung môi khác nhau.
- **Các bước giải:** Bước 1: Nhìn ngay **dung môi trên mũi tên** ($\text{H}_2\text{O} \to$ Thế thành alcohol; $\text{C}_2\text{H}_5\text{OH} \to$ Tách thành alkene) $\to$ Bước 2: Nếu là phản ứng tách, kiểm tra các nguyên tử $\text{C}$ liền kề với $\text{C}-\text{X}$ xem bên nào **ít $\text{H}$ hơn** để chốt sản phẩm chính theo Zaitsev!

#### Dạng 3: Thí nghiệm thủy phân nhận biết nguyên tử halogen & Bài toán hiệu suất
- **Nhận diện:** Đun $\text{R}-\text{X}$ với $\text{NaOH}$ loãng $\to$ acid hóa bằng $\text{HNO}_3$ $\to$ nhỏ $\text{AgNO}_3$ tạo kết tủa $\text{AgX}$ ($\text{AgCl}$ trắng, $\text{AgBr}$ vàng nhạt, $\text{AgI}$ vàng đậm).
- **Các bước giải:** Bước 1: Từ $n_{\text{AgX}} = n_{\text{NaX}} = n_{\text{R-X}}$ tính số mol và phân tử khối $M_{\text{R-X}}$ $\to$ Bước 2: Giải thích bước acid hóa bằng $\text{HNO}_3$ nhằm trung hòa $\text{NaOH}$ dư, tránh tạo kết tủa nâu đen $\text{Ag}_2\text{O}$ gây nhiễu màu!

> **[Ví dụ minh họa]** **Đề bài:** Cho 2-bromo-2-methylbutane ($\text{CH}_3-\text{CBr(CH}_3)-\text{CH}_2-\text{CH}_3$). Xác định bậc của dẫn xuất halogen này và viết phương trình phản ứng chính khi đun nóng với dung dịch $\text{KOH}$ trong ethanol.
> **Phân tích & Lời giải:**
> - **Bậc dẫn xuất:** Nguyên tử $\text{C}_2$ gắn trực tiếp với $\text{Br}$ liên kết với $3$ nguyên tử carbon khác nên đây là **dẫn xuất halogen bậc III**.
> - **Áp dụng quy tắc Zaitsev:** Các carbon kế cận $\text{C}_2$ gồm hai nhóm $-\text{CH}_3$ (bậc I, $3\text{ H}$) và một nhóm $-\text{CH}_2-$ (bậc II, chỉ $2\text{ H}$). Nguyên tử $\text{Br}$ ưu tiên tách cùng $\text{H}$ ở nhóm $-\text{CH}_2-$ để tạo sản phẩm chính là **2-methylbut-2-ene**:
>   $\text{CH}_3-\text{CBr(CH}_3)-\text{CH}_2-\text{CH}_3 + \text{KOH} \xrightarrow{\text{C}_2\text{H}_5\text{OH},\; t^\circ} \text{CH}_3-\text{C(CH}_3)=\text{CH}-\text{CH}_3 + \text{KBr} + \text{H}_2\text{O}$.

### 4. Sai lầm cần tránh, Mẹo giải nhanh & Ứng dụng

> **[Bẫy & Sai lầm thường gặp]**
> 1. **Nhầm lẫn điều kiện Thế và Tách:** Thấy $\text{NaOH}, t^\circ$ là vội viết ngay thành alcohol mà không để ý chữ **"$\text{C}_2\text{H}_5\text{OH}$"** hoặc **"cồn"** trên mũi tên (thực ra là phản ứng tách ra alkene!).
> 2. **Nhầm quy tắc Zaitsev (tách) với Markovnikov (cộng):** Nhớ cặp đối lập cực dễ nhớ: **Cộng Markovnikov** = *"Giàu thêm giàu"* (H cộng vào C nhiều H hơn); **Tách Zaitsev** = *"Nghèo càng nghèo"* (H tách ra từ C ít H hơn)!
> 3. **Cho rằng chlorobenzene ($\text{C}_6\text{H}_5\text{Cl}$) thủy phân dễ dàng với $\text{NaOH}$ ở $100^\circ\text{C}$:** Liên kết $\text{C}_{\text{vòng}}-\text{Cl}$ được bền hóa bởi hệ liên hợp vòng benzene nên chỉ thủy phân ở nhiệt độ cao ($\sim 300^\circ\text{C}$) và áp suất cao ($200\text{ atm}$) tạo sodium phenolate!
> 4. **Quên bước trung hòa $\text{HNO}_3$ trước khi thêm $\text{AgNO}_3$:** Nếu nhỏ $\text{AgNO}_3$ trực tiếp vào hỗn hợp còn $\text{NaOH}$ dư sẽ xuất hiện kết tủa nâu đen $\text{Ag}_2\text{O}$ làm hỏng thí nghiệm nhận biết $\text{Cl}^-, \text{Br}^-, \text{I}^-$.

> **[Mẹo giải nhanh]**
> - **Nhớ nhanh dung môi quyết định cơ chế:** *"Nước tạo Rượu ($\text{H}_2\text{O} \to -\text{OH}$); Cồn tạo Nối đôi ($\text{EtOH} \to \text{C=C}$)"*!
> - **Mẹo nhận biết tốc độ thủy phân:** Khi đun $\text{C}_2\text{H}_5\text{Cl}$, $\text{C}_2\text{H}_5\text{Br}$, $\text{C}_2\text{H}_5\text{I}$ với $\text{AgNO}_3/\text{EtOH}$, kết tủa $\text{AgI}$ (vàng đậm) xuất hiện nhanh nhất $\to \text{AgBr}$ (vàng nhạt) $\to \text{AgCl}$ (trắng) chậm nhất!

> **[Ứng dụng thực tế]** Dẫn xuất halogen là mắt xích trung gian không thể thiếu trong tổng hợp hữu cơ (biến hydrocarbon thành alcohol, alkene, thuốc chữa bệnh), sản xuất ống nước **nhựa PVC** (từ vinyl chloride), lớp chống dính **Teflon** chịu nhiệt, thuốc gây mê hiện đại **sevoflurane/halothane**; đồng thời bài học lịch sử về **CFC phá hủy tầng ozone** và **DDT tích lũy sinh học** đã thúc đẩy ngành Hóa học xanh chuyển sang các chất sinh hàn thân thiện môi trường (HFO, hydrocarbon tự nhiên).""",
        "exercises": [
            {
                "source_label": "Ví dụ 1 · Cơ bản (Phân biệt phản ứng Thế và Tách của 2-bromobutane)",
                "prompt_markdown": r"""Cho dẫn xuất halogen 2-bromobutane ($\text{CH}_3-\text{CHBr}-\text{CH}_2-\text{CH}_3$). Xác định bậc của dẫn xuất halogen này và viết phương trình phản ứng hữu cơ chính khi đun nóng nó với: a) dung dịch $\text{NaOH}$ trong nước; b) dung dịch $\text{NaOH}$ trong ethanol ($\text{C}_2\text{H}_5\text{OH}$).""",
                "hint_markdown": r"""**Bình luận tư duy:** Nhìn kĩ dung môi: nước cho phản ứng thế tạo alcohol; ethanol cho phản ứng tách HBr tạo alkene tuân theo quy tắc Zaitsev ("tách H ở C bậc cao, ít H hơn").""",
                "solution_markdown": r"""- **Xác định bậc:** Nguyên tử $\text{C}_2$ gắn với $\text{Br}$ liên kết với $2$ nguyên tử carbon khác nên 2-bromobutane là **dẫn xuất halogen bậc II**.
- **a) Đun nóng với $\text{NaOH}/\text{H}_2\text{O}$ (phản ứng thế tạo butan-2-ol):**
  $$\text{CH}_3-\text{CHBr}-\text{CH}_2-\text{CH}_3 + \text{NaOH} \xrightarrow{\text{H}_2\text{O},\; t^\circ} \text{CH}_3-\text{CH(OH)}-\text{CH}_2-\text{CH}_3 + \text{NaBr}$$
- **b) Đun nóng với $\text{NaOH}/\text{C}_2\text{H}_5\text{OH}$ (phản ứng tách theo Zaitsev):** $\text{Br}$ ưu tiên tách cùng $\text{H}$ ở $-\text{CH}_2-$ (ít H hơn $-\text{CH}_3$) tạo sản phẩm chính là **but-2-ene**:
  $$\text{CH}_3-\text{CHBr}-\text{CH}_2-\text{CH}_3 + \text{NaOH} \xrightarrow{\text{C}_2\text{H}_5\text{OH},\; t^\circ} \text{CH}_3-\text{CH}=\text{CH}-\text{CH}_3 + \text{NaBr} + \text{H}_2\text{O}$$""",
            },
            {
                "source_label": "Ví dụ 2 · Vận dụng (Thủy phân & Định lượng ion Br⁻ bằng AgNO₃)",
                "prompt_markdown": r"""Đun sôi $10{,}9\text{ g}$ bromoethane ($\text{C}_2\text{H}_5\text{Br}$, $M = 109$) với lượng dư dung dịch $\text{NaOH}$ loãng để phản ứng xảy ra hoàn toàn. Sau đó acid hóa hỗn hợp bằng dung dịch $\text{HNO}_3$ dư rồi thêm dung dịch $\text{AgNO}_3$ dư. Tính khối lượng kết tủa vàng nhạt $\text{AgBr}$ ($M = 188$) thu được và giải thích vì sao phải thêm $\text{HNO}_3$ trước khi nhỏ $\text{AgNO}_3$.""",
                "hint_markdown": r"""**Bình luận tư duy:** Bảo toàn nguyên tố bromine: $n_{\text{AgBr}} = n_{\text{NaBr}} = n_{\text{C}_2\text{H}_5\text{Br}}$; chú ý vai trò loại bỏ $\text{OH}^-$ dư của $\text{HNO}_3$.""",
                "solution_markdown": r"""- **Các phương trình phản ứng:**
  - $\text{C}_2\text{H}_5\text{Br} + \text{NaOH} \xrightarrow{\text{H}_2\text{O},\; t^\circ} \text{C}_2\text{H}_5\text{OH} + \text{NaBr}$
  - $\text{NaOH}_{\text{dư}} + \text{HNO}_3 \to \text{NaNO}_3 + \text{H}_2\text{O}$
  - $\text{NaBr} + \text{AgNO}_3 \to \text{AgBr}\downarrow\text{ (vàng nhạt)} + \text{NaNO}_3$
- **Tính khối lượng kết tủa $\text{AgBr}$:**
  $$n_{\text{C}_2\text{H}_5\text{Br}} = \frac{10{,}9}{109} = 0{,}1\text{ mol} \implies n_{\text{AgBr}} = 0{,}1\text{ mol} \implies m_{\text{AgBr}} = 0{,}1 \cdot 188 = 18{,}8\text{ g}$$
- **Giải thích bước acid hóa:** Bắt buộc phải trung hòa hết $\text{NaOH}$ dư bằng $\text{HNO}_3$ trước khi thêm $\text{AgNO}_3$ để tránh phản ứng $2\text{Ag}^+ + 2\text{OH}^- \to \text{Ag}_2\text{O}\downarrow\text{ (nâu đen)} + \text{H}_2\text{O}$ làm sai lệch khối lượng và che lấp màu vàng nhạt của $\text{AgBr}$.""",
            },
            {
                "source_label": "Ví dụ 3 · Vận dụng (Phản ứng tách HCl & Hiệu suất hỗn hợp alkene)",
                "prompt_markdown": r"""Đun nóng $18{,}5\text{ g}$ 2-chlorobutane ($\text{C}_4\text{H}_9\text{Cl}$, $M = 92{,}5$) với lượng dư dung dịch $\text{KOH}$ trong ethanol, thu được hỗn hợp khí alkene gồm $80\%$ but-2-ene và $20\%$ but-1-ene (theo số mol) với hiệu suất chung $75\%$. Tính tổng thể tích hỗn hợp khí alkene thu được (ở đkc $24{,}79\text{ L/mol}$) và số mol sản phẩm chính but-2-ene.""",
                "hint_markdown": r"""**Bình luận tư duy:** Mỗi $1\text{ mol C}_4\text{H}_9\text{Cl}$ tách $\text{HCl}$ tạo $1\text{ mol}$ hỗn hợp alkene; nhân hiệu suất $75\%$ để tìm tổng số mol alkene, sau đó lấy $80\%$ cho but-2-ene.""",
                "solution_markdown": r"""- Số mol 2-chlorobutane ban đầu: $n_{\text{C}_4\text{H}_9\text{Cl}} = \dfrac{18{,}5}{92{,}5} = 0{,}20\text{ mol}$.
- Tổng số mol hỗn hợp alkene thu được với hiệu suất $75\%$:
  $$n_{\text{alkene}} = 0{,}20 \cdot \frac{75}{100} = 0{,}15\text{ mol}$$
- Tổng thể tích hỗn hợp khí alkene (đkc): $V_{\text{alkene}} = 0{,}15 \cdot 24{,}79 = 3{,}7185\text{ L}$.
- Số mol sản phẩm chính but-2-ene ($80\%$): $n_{\text{but-2-ene}} = 0{,}15 \cdot 0{,}80 = 0{,}12\text{ mol}$.""",
            },
        ],
        "quiz": [
            _mc(
                r"Tên thay thế (IUPAC) của dẫn xuất halogen có công thức cấu tạo $\text{CH}_3-\text{CHCl}-\text{CH}_3$ là:",
                ["1-chloropropane", "2-chloropropane", "Propyl chloride", "2-chloroethane"],
                1,
                r"Mạch chính có $3$ carbon (propane) và nguyên tử chlorine gắn ở vị trí số $2$, nên tên thay thế là 2-chloropropane.",
            ),
            _mc(
                r"Khi đun nóng 2-bromobutane ($\text{CH}_3-\text{CHBr}-\text{CH}_2-\text{CH}_3$) với dung dịch $\text{NaOH}$ trong **ethanol**, sản phẩm hữu cơ **chính** theo quy tắc Zaitsev là:",
                ["Butan-2-ol", "But-1-ene", "But-2-ene", "Buta-1,3-diene"],
                2,
                r"Trong môi trường ethanol xảy ra phản ứng tách HBr; theo quy tắc Zaitsev, Br tách cùng H ở $-\text{CH}_2-$ (ít H hơn) tạo sản phẩm chính but-2-ene.",
            ),
            _mc(
                r"Để chuyển hóa bromoethane ($\text{C}_2\text{H}_5\text{Br}$) thành ethanol ($\text{C}_2\text{H}_5\text{OH}$) theo phản ứng thế nhóm $-\text{OH}$, cần đun nóng bromoethane với:",
                [r"Dung dịch $\text{NaOH}$ trong nước", r"Dung dịch $\text{NaOH}$ trong ethanol", r"Dung dịch $\text{HCl}$ đặc", r"Dung dịch $\text{Br}_2$ trong $\text{CCl}_4$"],
                0,
                r"Đun nóng $\text{C}_2\text{H}_5\text{Br}$ với dung dịch $\text{NaOH}$ trong nước xảy ra phản ứng thế tạo $\text{C}_2\text{H}_5\text{OH}$ và $\text{NaBr}$.",
            ),
            _mc(
                r"Nhóm hợp chất dẫn xuất halogen nào trước đây được dùng làm chất sinh hàn trong tủ lạnh, máy điều hòa nhưng đã bị cấm sử dụng rộng rãi do gây **suy giảm tầng ozone**?",
                ["PVC (Poly(vinyl chloride))", "CFC (Chlorofluorocarbon)", "Teflon (PTFE)", "Iodoform"],
                1,
                r"Các hợp chất CFC khuếch tán lên tầng bình lưu bị tia UV phân hủy sinh gốc tự do Cl phá hủy mạnh các phân tử ozone ($\text{O}_3$).",
            ),
            _tf(
                r"Xét dẫn xuất halogen 2-chlorobutane ($\text{CH}_3-\text{CHCl}-\text{CH}_2-\text{CH}_3$):",
                [
                    r"2-chlorobutane là dẫn xuất halogen bậc II.",
                    r"Trong phân tử 2-chlorobutane, liên kết $\text{C}-\text{Cl}$ phân cực về phía nguyên tử chlorine.",
                    r"Đun nóng 2-chlorobutane với dung dịch $\text{NaOH}$ trong nước thu được sản phẩm hữu cơ chính là butan-2-ol.",
                    r"Đun nóng 2-chlorobutane với dung dịch $\text{KOH}$ trong ethanol thu được sản phẩm tách chính là but-1-ene.",
                ],
                [True, True, True, False],
                r"a) Đúng ($\text{C}_2$ gắn Cl liên kết với $2$ carbon khác). b) Đúng (độ âm điện Cl lớn hơn C). c) Đúng (thế Cl bằng nhóm $-\text{OH}$). d) Sai (theo quy tắc Zaitsev, sản phẩm tách chính là but-2-ene).",
            ),
            _sa(
                r"Ứng với công thức phân tử $\text{C}_4\text{H}_9\text{Cl}$ có bao nhiêu đồng phân cấu tạo dẫn xuất monochloro?",
                ["4"],
                4.0,
                r"Có $4$ đồng phân: 1-chlorobutane, 2-chlorobutane, 1-chloro-2-methylpropane và 2-chloro-2-methylpropane.",
            ),
            _sa(
                r"Thủy phân hoàn toàn $6{,}45\text{ gam}$ chloroethane ($\text{C}_2\text{H}_5\text{Cl}$, $M = 64{,}5$) trong lượng dư dung dịch $\text{NaOH}$ đun nóng, thu được bao nhiêu gam ethanol ($\text{C}_2\text{H}_5\text{OH}$, $M = 46$)?",
                ["4,6", "4.6"],
                4.6,
                r"$n_{\text{C}_2\text{H}_5\text{Cl}} = \dfrac{6{,}45}{64{,}5} = 0{,}1\text{ mol} \implies n_{\text{C}_2\text{H}_5\text{OH}} = 0{,}1\text{ mol} \implies m = 0{,}1 \cdot 46 = 4{,}6\text{ g}$.",
                unit="g",
            ),
        ],
    },

    # =========================================================================
    # BÀI 8: ALCOHOL, PHENOL, HỢP CHẤT CARBONYL & CARBOXYLIC ACID
    # =========================================================================
    {
        "id": "chem-11-ctst-4",
        "subject_id": "chemistry",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương V & VI: Hợp chất hữu cơ chứa Oxygen",
        "title": "Alcohol, Phenol, Hợp chất Carbonyl (Aldehyde, Ketone) & Carboxylic Acid",
        "summary": "Tính chất đặc trưng và sơ đồ chuyển hóa liên hoàn giữa Alcohol, Phenol, Aldehyde, Ketone và Carboxylic Acid; phản ứng tráng bạc Tollens, iodoform và phản ứng ester hóa.",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1108,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Sau khi học xong chuyên đề tổng hợp quan trọng bậc nhất của Hóa học 11 này, em sẽ làm chủ toàn bộ mạch chuyển hóa hợp chất hữu cơ chứa Oxygen:
> - Nắm chắc cấu tạo, bậc, liên kết hydrogen và phản ứng đặc trưng của **Alcohol** (thế $\text{Na}$, hòa tan $\text{Cu(OH)}_2$ với polyalcohol, tách nước, oxi hóa $\text{CuO}$) và **Phenol** (tính acid rất yếu, thế vòng dễ dàng với nước $\text{Br}_2$).
> - Phân biệt **Aldehyde** và **Ketone** qua thuốc thử **Tollens** ($\text{AgNO}_3/\text{NH}_3$), $\text{Cu(OH)}_2/\text{OH}^-$ đun nóng và phản ứng **tạo kết tủa vàng iodoform ($\text{CHI}_3$)**.
> - Làm chủ tính acid và phản ứng **ester hóa** của **Carboxylic acid**, đồng thời phân biệt chính xác cả $4$ họ hợp chất bằng thuốc thử hóa học.

![Sơ đồ chuyển hóa liên hoàn giữa Alcohol, Phenol, Aldehyde, Ketone và Carboxylic Acid](/diagrams/chemistry/chem-11-ctst-4.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** **Chuỗi oxi hóa bậc thang & Sức mạnh của nhóm chức Oxygen:** Các hợp chất chứa Oxygen liên kết thành một bậc thang oxi hóa liền mạch: **Alcohol bậc I** ($\text{RCH}_2\text{OH}$) $\xrightarrow{+\text{CuO},\; t^\circ}$ **Aldehyde** ($\text{RCHO}$) $\xrightarrow{+\text{O}_2,\; \text{xt}}$ **Carboxylic acid** ($\text{RCOOH}$); còn **Alcohol bậc II** oxi hóa tạo **Ketone** ($\text{RCOR'}$). So sánh độ linh động của nguyên tử $\text{H}$ trong nhóm $-\text{OH}$ cũng tuân theo quy luật hiệu ứng hút electron cực kì rõ rệt: **Alcohol** (không tác dụng $\text{NaOH}$) $<$ **Phenol** (tác dụng $\text{NaOH}$, yếu hơn $\text{H}_2\text{CO}_3$) $<$ **Carboxylic acid** (mạnh hơn $\text{H}_2\text{CO}_3$, đẩy được $\text{CO}_2$ khỏi $\text{NaHCO}_3$)!

#### 2.1. Hệ thống Phản ứng trọng tâm của $4$ nhóm chức Oxygen

Phản ứng tráng bạc đặc trưng của Aldehyde (thuốc thử Tollens):
$$\text{R}-\text{CHO} + 2[\text{Ag(NH}_3)_2]\text{OH} \xrightarrow{t^\circ} \text{R}-\text{COONH}_4 + 2\text{Ag}\downarrow + 3\text{NH}_3 + \text{H}_2\text{O}$$

Phản ứng thế nhân thơm cực dễ của Phenol với nước bromine:
$$\text{C}_6\text{H}_5\text{OH} + 3\text{Br}_2(\text{nước}) \longrightarrow \text{C}_6\text{H}_2\text{Br}_3\text{OH}\downarrow\text{ (trắng)} + 3\text{HBr}$$

Phản ứng tạo kết tủa vàng iodoform ($\text{CHI}_3$):
$$\text{CH}_3-\text{CO}-\text{R} + 3\text{I}_2 + 4\text{NaOH} \longrightarrow \text{CHI}_3\downarrow\text{ (vàng nhạt)} + \text{R}-\text{COONa} + 3\text{NaI} + 3\text{H}_2\text{O}$$

Phản ứng ester hóa thuận nghịch giữa Carboxylic acid và Alcohol:
$$\text{R}-\text{COOH} + \text{R'}-\text{OH} \xrightleftharpoons{\text{H}_2\text{SO}_4\text{ đặc},\; t^\circ} \text{R}-\text{COOR'} + \text{H}_2\text{O}$$

#### 2.2. Bảng Nhận biết $5$ Hợp chất chứa Oxygen kinh điển

| Thuốc thử | Alcohol ($\text{ROH}$) | Polyalcohol liền kề (Glycerol) | Phenol ($\text{C}_6\text{H}_5\text{OH}$) | Aldehyde ($\text{RCHO}$) | Carboxylic acid ($\text{RCOOH}$) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Quỳ tím** | Không đổi màu | Không đổi màu | **Không đổi màu** | Không đổi màu | Hóa **đỏ** |
| **Kim loại $\text{Na}$** | Sủi bọt $\text{H}_2\uparrow$ | Sủi bọt $\text{H}_2\uparrow$ | Sủi bọt $\text{H}_2\uparrow$ | Không | Sủi bọt $\text{H}_2\uparrow$ |
| **Dung dịch $\text{NaOH}$** | Không | Không | Tan tạo $\text{C}_6\text{H}_5\text{ONa}$ | Không | Trung hòa tạo muối |
| **$\text{NaHCO}_3$ / $\text{Na}_2\text{CO}_3$** | Không | Không | **Không** | Không | Sủi bọt **$\text{CO}_2\uparrow$** |
| **$\text{Cu(OH)}_2$** ($t^\circ$ thường / đun) | Không | **Xanh lam** ($t^\circ$ thường) | Không | Đun nóng: **$\text{Cu}_2\text{O}\downarrow$ đỏ gạch** | Tan tạo dung dịch xanh lam |
| **$\text{AgNO}_3/\text{NH}_3$** (đun nhẹ) | Không | Không | Không | **Kết tủa $\text{Ag}$ sáng bóng** | Không *(trừ $\text{HCOOH}$!)* |
| **Nước $\text{Br}_2$** | Không | Không | **Kết tủa trắng** ngay | Mất màu (bị oxi hóa) | Không (acid no) |

> **[Công thức trọng tâm]** **Ba điểm nhấn cốt lõi của Chương trình GDPT 2018:**
> - **Tách nước alcohol ($\text{H}_2\text{SO}_4$ đặc):** Ở $140^\circ\text{C}$ tách nước liên phân tử tạo **ether** ($2\text{ROH} \to \text{ROR} + \text{H}_2\text{O}$); ở $170^\circ\text{C}$ tách nước nội phân tử tạo **alkene** theo quy tắc Zaitsev ($\text{C}_2\text{H}_5\text{OH} \to \text{C}_2\text{H}_4 + \text{H}_2\text{O}$).
> - **Phản ứng iodoform ($\text{I}_2/\text{NaOH} \to \text{CHI}_3\downarrow$ vàng nhạt):** Xảy ra với các hợp chất carbonyl chứa nhóm **$\text{CH}_3-\text{CO}-$** (ethanal $\text{CH}_3\text{CHO}$, acetone $\text{CH}_3\text{COCH}_3$, butanone) và các alcohol chứa nhóm **$\text{CH}_3-\text{CH(OH)}-$** (ethanol, propan-2-ol)!
> - **Độ cồn ($Đ$):** $Đ = \dfrac{V_{\text{C}_2\text{H}_5\text{OH nguyên chất}}}{V_{\text{dung dịch rượu}}} \cdot 100$ (số mL ethanol nguyên chất trong $100\text{ mL}$ dung dịch ở $20^\circ\text{C}$).

### 3. Phân dạng bài tập & Phương pháp giải

#### Dạng 1: Phân biệt các chất lỏng chứa Oxygen & Xác định bậc alcohol
- **Nhận diện:** Nhận biết ethanol, glycerol, phenol, ethanal, acetone và acetic acid.
- **Các bước giải:** Bước 1: Dùng **quỳ tím** (hoặc $\text{NaHCO}_3$) tách riêng **carboxylic acid** $\to$ Bước 2: Dùng **nước $\text{Br}_2$** tách **phenol** (kết tủa trắng) $\to$ Bước 3: Dùng **$\text{Cu(OH)}_2/\text{OH}^-$** tách **glycerol** (xanh lam ở $t^\circ$ thường) và **aldehyde** ($\text{Cu}_2\text{O}$ đỏ gạch khi đun nóng) $\to$ Bước 4: Dùng $\text{I}_2/\text{NaOH}$ phân biệt **acetone** ($\text{CHI}_3\downarrow$ vàng) với ketone khác, hoặc dùng $\text{Na}$ tách **ethanol**.

#### Dạng 2: Bài toán Tráng bạc (Tollens) & Tác dụng với $\text{Na}, \text{NaOH}, \text{NaHCO}_3$
- **Nhận diện:** Tính lượng $\text{Ag}$ sinh ra từ aldehyde, tính hỗn hợp alcohol + phenol hoặc acid.
- **Các bước giải:** Bước 1: Ghi nhớ tỉ lệ tráng bạc: aldehyde đơn chức $\text{RCHO} \to 2\text{Ag}$, riêng **methanal ($\text{HCHO}$) $\to 4\text{Ag}$**! $\to$ Bước 2: Với hỗn hợp tác dụng $\text{Na}$, luôn có $n_{-\text{OH}} = 2 n_{\text{H}_2}$ (kể cả $-\text{OH}$ alcohol, phenol hay acid); còn với $\text{NaOH}$ thì alcohol đứng yên, với $\text{NaHCO}_3$ thì cả alcohol và phenol đều đứng yên!

#### Dạng 3: Phản ứng Ester hóa & Hiệu suất
- **Nhận diện:** Đun nóng $m_1\text{ g}$ carboxylic acid với $m_2\text{ g}$ alcohol có $\text{H}_2\text{SO}_4$ đặc xúc tác, tính khối lượng ester hoặc hiệu suất $H$.
- **Các bước giải:** Bước 1: Tính $n_{\text{acid}}$ và $n_{\text{alcohol}}$, so sánh để chọn **chất ít hơn (thiếu)** làm chuẩn tính hiệu suất! $\to$ Bước 2: Dùng $H = \dfrac{n_{\text{ester thực tế}}}{n_{\text{chất thiếu}}}\cdot 100\%$.

> **[Ví dụ minh họa]** **Đề bài:** So sánh nhiệt độ sôi của $3$ hợp chất có phân tử khối gần bằng nhau: propan-1-ol ($\text{C}_3\text{H}_7\text{OH},\; M = 60$), propanal ($\text{C}_2\text{H}_5\text{CHO},\; M = 58$) và acetic acid ($\text{CH}_3\text{COOH},\; M = 60$). Giải thích ngắn gọn.
> **Phân tích & Lời giải:**
> - **Thứ tự tăng dần nhiệt độ sôi:** $\text{C}_2\text{H}_5\text{CHO}\;(49^\circ\text{C}) < \text{C}_3\text{H}_7\text{OH}\;(97^\circ\text{C}) < \text{CH}_3\text{COOH}\;(118^\circ\text{C})$.
> - **Giải thích:** Propanal không có liên kết hydrogen giữa các phân tử nên nhiệt độ sôi thấp nhất. Propan-1-ol và acetic acid đều tạo được liên kết hydrogen liên phân tử, nhưng nhóm $-\text{COOH}$ phân cực mạnh hơn và tạo được **liên kết hydrogen kép (dạng dimer)** rất bền, nên acetic acid có nhiệt độ sôi cao nhất!

### 4. Sai lầm cần tránh, Mẹo giải nhanh & Ứng dụng

> **[Bẫy & Sai lầm thường gặp]**
> 1. **Cho rằng phenol làm đỏ quỳ tím hoặc sủi bọt với $\text{NaHCO}_3$:** Phenol là acid **rất yếu** (yếu hơn cả nấc $1$ của $\text{H}_2\text{CO}_3$), nên **không** làm đổi màu quỳ tím và **không** tác dụng với $\text{NaHCO}_3$! Ngược lại, sục $\text{CO}_2$ vào $\text{C}_6\text{H}_5\text{ONa}$ làm dung dịch vẩn đục tách lại phenol!
> 2. **Quên trường hợp đặc biệt $\text{HCHO} \to 4\text{Ag}$ và $\text{HCOOH} \to 2\text{Ag}$:** Methanal có hai đầu aldehyde nên sinh tới **$4\text{ mol Ag}$**; còn formic acid ($\text{H}-\text{COOH}$) chứa ẩn nhóm $-\text{CHO}$ nên **vẫn tham gia phản ứng tráng bạc**!
> 3. **Tính hiệu suất ester hóa theo chất dư:** Luôn phải so sánh $n_{\text{acid}}$ và $n_{\text{alcohol}}$ trước khi chia — nếu tính theo chất dư sẽ ra hiệu suất sai (thấp hơn thực tế)!
> 4. **Nghĩ rằng mọi polyalcohol đều hòa tan được $\text{Cu(OH)}_2$:** Chỉ những polyalcohol có **ít nhất $2$ nhóm $-\text{OH}$ đính vào hai carbon liền kề** (như ethylene glycol, glycerol) mới hòa tan $\text{Cu(OH)}_2$ tạo phức xanh lam; propane-1,3-diol **không** hòa tan được!

> **[Mẹo giải nhanh]**
> - **Sơ đồ 3 thuốc thử phân tầng độ mạnh acid trong $3$ giây:**
>   $\text{Na}$ (tác dụng cả Alcohol, Phenol, Acid) $\longrightarrow$ $\text{NaOH}$ (chỉ Phenol, Acid) $\longrightarrow$ $\text{NaHCO}_3$ (chỉ duy nhất Carboxylic acid sủi bọt $\text{CO}_2$!).
> - **Phân biệt nhanh $3$ bậc alcohol bằng $\text{CuO}, t^\circ$:** Bậc I $\to$ Aldehyde (tráng bạc); Bậc II $\to$ Ketone (không tráng bạc); Bậc III $\to$ Không phản ứng!

> **[Ứng dụng thực tế]** Họ hợp chất chứa Oxygen gắn liền với đời sống hàng ngày: **ethanol** là cồn sát khuẩn $70^\circ$ và nhiên liệu sinh học xăng E5 ($5\%$ ethanol); **glycerol** là chất giữ ẩm cao cấp trong mĩ phẩm; **formalin** (dung dịch $37\text{–}40\%$ $\text{HCHO}$) bảo quản mẫu sinh học; **acetone** làm dung môi tẩy sơn móng tay; **acetic acid** ($2\text{–}5\%$) là giấm ăn quen thuộc, còn **phenol** là nguyên liệu tổng hợp nhựa phenol-formaldehyde và dược phẩm aspirin!""",
        "exercises": [
            {
                "source_label": "Ví dụ 1 · Cơ bản (Phản ứng tráng bạc của ethanal)",
                "prompt_markdown": r"""Cho $4{,}4\text{ g}$ ethanal ($\text{CH}_3\text{CHO}$, $M = 44$) tác dụng hoàn toàn với lượng dư dung dịch $\text{AgNO}_3/\text{NH}_3$ (thuốc thử Tollens) đun nhẹ. Viết phương trình hóa học và tính khối lượng bạc ($\text{Ag} = 108$) bám lên thành ống nghiệm.""",
                "hint_markdown": r"""**Bình luận tư duy:** Mỗi $1\text{ mol}$ aldehyde đơn chức (khác $\text{HCHO}$) luôn tạo ra đúng $2\text{ mol Ag}$.""",
                "solution_markdown": r"""- Phương trình hóa học:
  $$\text{CH}_3\text{CHO} + 2[\text{Ag(NH}_3)_2]\text{OH} \xrightarrow{t^\circ} \text{CH}_3\text{COONH}_4 + 2\text{Ag}\downarrow + 3\text{NH}_3 + \text{H}_2\text{O}$$
- Số mol ethanal: $n_{\text{CH}_3\text{CHO}} = \dfrac{4{,}4}{44} = 0{,}1\text{ mol}$.
- Số mol và khối lượng bạc thu được:
  $$n_{\text{Ag}} = 2 \cdot n_{\text{CH}_3\text{CHO}} = 0{,}2\text{ mol} \implies m_{\text{Ag}} = 0{,}2 \cdot 108 = 21{,}6\text{ g}$$""",
            },
            {
                "source_label": "Ví dụ 2 · Vận dụng (Hỗn hợp ethanol và phenol tác dụng Na, NaOH)",
                "prompt_markdown": r"""Cho $14{,}0\text{ g}$ hỗn hợp gồm ethanol ($\text{C}_2\text{H}_5\text{OH}$, $M = 46$) và phenol ($\text{C}_6\text{H}_5\text{OH}$, $M = 94$) tác dụng hết với kim loại $\text{Na}$ dư thu được $2{,}479\text{ L}$ khí $\text{H}_2$ (ở đkc $24{,}79\text{ L/mol}$). Mặt khác, cũng lượng hỗn hợp trên tác dụng vừa đủ với $100\text{ mL}$ dung dịch $\text{NaOH}\; 1{,}0\text{ M}$. Tính khối lượng mỗi chất trong hỗn hợp ban đầu.""",
                "hint_markdown": r"""**Bình luận tư duy:** Chỉ có phenol phản ứng với $\text{NaOH}$ (tỉ lệ $1 : 1$), còn cả hai chất đều phản ứng với $\text{Na}$ theo quy tắc $n_{\text{ethanol}} + n_{\text{phenol}} = 2 n_{\text{H}_2}$.""",
                "solution_markdown": r"""- **Bước 1 (Tìm số mol phenol từ thí nghiệm với $\text{NaOH}$):**
  Chỉ phenol phản ứng: $\text{C}_6\text{H}_5\text{OH} + \text{NaOH} \to \text{C}_6\text{H}_5\text{ONa} + \text{H}_2\text{O}$.
  $$n_{\text{C}_6\text{H}_5\text{OH}} = n_{\text{NaOH}} = 0{,}1 \cdot 1{,}0 = 0{,}1\text{ mol} \implies m_{\text{phenol}} = 0{,}1 \cdot 94 = 9{,}4\text{ g}$$
- **Bước 2 (Tìm số mol ethanol từ thí nghiệm với $\text{Na}$):**
  $n_{\text{H}_2} = \dfrac{2{,}479}{24{,}79} = 0{,}1\text{ mol} \implies n_{\text{C}_2\text{H}_5\text{OH}} + n_{\text{C}_6\text{H}_5\text{OH}} = 2 n_{\text{H}_2} = 0{,}2\text{ mol}$.
  Suy ra $n_{\text{C}_2\text{H}_5\text{OH}} = 0{,}2 - 0{,}1 = 0{,}1\text{ mol} \implies m_{\text{ethanol}} = 0{,}1 \cdot 46 = 4{,}6\text{ g}$.
- **Kiểm tra tổng khối lượng:** $9{,}4 + 4{,}6 = 14{,}0\text{ g}$ (trùng khớp $100\%$ dữ kiện đề bài!).""",
            },
            {
                "source_label": "Ví dụ 3 · Vận dụng (Tính hiệu suất phản ứng ester hóa)",
                "prompt_markdown": r"""Đun nóng $12{,}0\text{ g}$ acetic acid ($\text{CH}_3\text{COOH}$, $M = 60$) với $13{,}8\text{ g}$ ethanol ($\text{C}_2\text{H}_5\text{OH}$, $M = 46$) có $\text{H}_2\text{SO}_4$ đặc làm xúc tác, thu được $11{,}0\text{ g}$ ethyl acetate ($\text{CH}_3\text{COOC}_2\text{H}_5$, $M = 88$). Tính hiệu suất của phản ứng ester hóa.""",
                "hint_markdown": r"""**Bình luận tư duy:** Phải so sánh $n_{\text{acid}}$ và $n_{\text{alcohol}}$ trước để xác định chất thiếu (tính hiệu suất theo chất có số mol nhỏ hơn!).""",
                "solution_markdown": r"""- Phương trình phản ứng: $\text{CH}_3\text{COOH} + \text{C}_2\text{H}_5\text{OH} \xrightleftharpoons{\text{H}_2\text{SO}_4\text{ đặc},\; t^\circ} \text{CH}_3\text{COOC}_2\text{H}_5 + \text{H}_2\text{O}$.
- **Bước 1 (So sánh chất ban đầu):**
  - $n_{\text{CH}_3\text{COOH}} = \dfrac{12{,}0}{60} = 0{,}20\text{ mol}$.
  - $n_{\text{C}_2\text{H}_5\text{OH}} = \dfrac{13{,}8}{46} = 0{,}30\text{ mol}$.
  Do tỉ lệ phản ứng $1 : 1$ và $0{,}20 < 0{,}30$, nên tính hiệu suất theo **acetic acid** ($n_{\text{ester lí thuyết}} = 0{,}20\text{ mol}$).
- **Bước 2 (Tính hiệu suất):**
  $$n_{\text{ester thực tế}} = \frac{11{,}0}{88} = 0{,}125\text{ mol} \implies H = \frac{0{,}125}{0{,}20}\cdot 100\% = 62{,}5\%$$""",
            },
        ],
        "quiz": [
            _mc(
                r"Dung dịch chất nào sau đây làm quỳ tím chuyển sang màu **đỏ**?",
                [
                    r"Ethanol ($\text{C}_2\text{H}_5\text{OH}$)",
                    r"Phenol ($\text{C}_6\text{H}_5\text{OH}$)",
                    r"Acetic acid ($\text{CH}_3\text{COOH}$)",
                    r"Ethanal ($\text{CH}_3\text{CHO}$)",
                ],
                2,
                r"Phenol có tính acid quá yếu không làm đổi màu quỳ tím; chỉ có carboxylic acid ($\text{CH}_3\text{COOH}$) làm quỳ tím hóa đỏ.",
            ),
            _mc(
                r"Chất nào sau đây hòa tan được $\text{Cu(OH)}_2$ ở nhiệt độ thường tạo dung dịch màu **xanh lam** đặc trưng?",
                [r"Ethanol ($\text{C}_2\text{H}_5\text{OH}$)", r"Glycerol ($\text{C}_3\text{H}_5(\text{OH})_3$)", r"Phenol ($\text{C}_6\text{H}_5\text{OH}$)", r"Acetone ($\text{CH}_3\text{COCH}_3$)"],
                1,
                r"Glycerol là polyalcohol có các nhóm $-\text{OH}$ liền kề nên hòa tan $\text{Cu(OH)}_2$ ở nhiệt độ thường tạo phức đồng màu xanh lam.",
            ),
            _mc(
                r"Chất nào sau đây cho phản ứng tạo kết tủa màu vàng nhạt **iodoform ($\text{CHI}_3$)** khi tác dụng với dung dịch $\text{I}_2$ trong $\text{NaOH}$?",
                [r"Methanol ($\text{CH}_3\text{OH}$)", r"Acetone ($\text{CH}_3\text{COCH}_3$)", r"Propan-1-ol", r"Formic acid ($\text{HCOOH}$)"],
                1,
                r"Acetone chứa nhóm chức $\text{CH}_3-\text{CO}-$ nên tham gia phản ứng tạo kết tủa vàng nhạt $\text{CHI}_3$ với $\text{I}_2/\text{NaOH}$.",
            ),
            _mc(
                r"Oxi hóa không hoàn toàn propan-2-ol ($\text{CH}_3-\text{CH(OH)}-\text{CH}_3$) bằng $\text{CuO}$ đun nóng thu được sản phẩm hữu cơ là:",
                [r"Propanal ($\text{CH}_3\text{CH}_2\text{CHO}$)", r"Acetone ($\text{CH}_3\text{COCH}_3$)", r"Propanoic acid ($\text{C}_2\text{H}_5\text{COOH}$)", r"Propene ($\text{C}_3\text{H}_6$)"],
                1,
                r"Propan-2-ol là alcohol bậc II nên khi bị oxi hóa bởi $\text{CuO}$ đun nóng tạo thành ketone tương ứng là acetone ($\text{CH}_3\text{COCH}_3$).",
            ),
            _tf(
                r"Xét tính chất hóa học của Alcohol, Phenol, Aldehyde và Carboxylic acid:",
                [
                    r"Ethanol ($\text{C}_2\text{H}_5\text{OH}$) tác dụng với kim loại $\text{Na}$ giải phóng khí $\text{H}_2$.",
                    r"Phenol ($\text{C}_6\text{H}_5\text{OH}$) tạo kết tủa trắng với nước bromine ngay ở điều kiện thường.",
                    r"Ethanal ($\text{CH}_3\text{CHO}$) tham gia phản ứng tráng bạc với thuốc thử Tollens.",
                    r"Acetic acid ($\text{CH}_3\text{COOH}$) có tính acid yếu hơn phenol.",
                ],
                [True, True, True, False],
                r"a) Đúng ($2\text{C}_2\text{H}_5\text{OH} + 2\text{Na} \to 2\text{C}_2\text{H}_5\text{ONa} + \text{H}_2$). b) Đúng (tạo 2,4,6-tribromophenol kết tủa trắng). c) Đúng (nhóm $-\text{CHO}$ bị oxi hóa bởi $[\text{Ag(NH}_3)_2]^+$). d) Sai (acetic acid đẩy được $\text{CO}_2$ từ muối carbonate, mạnh hơn phenol rất nhiều).",
            ),
            _sa(
                r"Cho $4{,}4\text{ gam}$ ethanal ($\text{CH}_3\text{CHO}$, $M = 44$) tác dụng hoàn toàn với lượng dư dung dịch $\text{AgNO}_3/\text{NH}_3$. Khối lượng bạc ($\text{Ag}$, $M = 108$) thu được bằng bao nhiêu gam?",
                ["21,6", "21.6"],
                21.6,
                r"$n_{\text{CH}_3\text{CHO}} = \dfrac{4{,}4}{44} = 0{,}1\text{ mol} \implies n_{\text{Ag}} = 0{,}2\text{ mol} \implies m_{\text{Ag}} = 0{,}2 \cdot 108 = 21{,}6\text{ g}$.",
                unit="g",
            ),
            _sa(
                r"Cho $6{,}0\text{ gam}$ acetic acid ($\text{CH}_3\text{COOH}$, $M = 60$) tác dụng hoàn toàn với lượng dư dung dịch $\text{NaHCO}_3$. Thể tích khí $\text{CO}_2$ thu được ở điều kiện chuẩn ($24{,}79\text{ L/mol}$) bằng bao nhiêu lít (làm tròn đến hàng phần trăm)?",
                ["2,48", "2.48"],
                2.48,
                r"$n_{\text{CH}_3\text{COOH}} = \dfrac{6{,}0}{60} = 0{,}1\text{ mol} = n_{\text{CO}_2} \implies V_{\text{CO}_2} = 0{,}1 \cdot 24{,}79 = 2{,}479 \approx 2{,}48\text{ L}$.",
                unit="L",
                tolerance=0.02,
            ),
        ],
    },
]
