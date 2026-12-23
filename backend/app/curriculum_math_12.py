"""
Toán 12 — Tài liệu học tập chuẩn GDPT 2018 (9 chuyên đề: 6 chuyên đề chính + 3 chuyên đề lựa chọn 12.1–12.3).
Chuẩn hóa LaTeX/KaTeX và Định dạng đề thi Tốt nghiệp THPT từ 2025.
"""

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


MATH_12_TOPICS: List[LessonSpec] = [
    # =========================================================================
    # CHUYÊN ĐỀ 1: ỨNG DỤNG ĐẠO HÀM ĐỂ KHẢO SÁT VÀ VẼ ĐỒ THỊ HÀM SỐ
    # =========================================================================
    {
        "id": "math-12-topic-1",
        "subject_id": "math",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương I: Ứng dụng đạo hàm để khảo sát và vẽ đồ thị hàm số",
        "title": "Tính đơn điệu, Cực trị, GTLN–GTNN, Tiệm cận & Khảo sát đồ thị hàm số",
        "summary": "Xét tính đơn điệu, cực trị, GTLN–GTNN trên đoạn, đường tiệm cận (đứng, ngang, xiên) và khảo sát vẽ đồ thị các hàm số thường gặp.",
        "has_lab": True,
        "sim_type": "cubic_func",
        "sim_config": {"a": 1, "b": -3, "c": 0, "d": 2},
        "sort_order": 1201,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Làm chủ toàn bộ công cụ đạo hàm bậc nhất và bậc hai để xét tính đơn điệu, tìm cực trị, xác định GTLN–GTNN trên đoạn hoặc khoảng mở, tìm đầy đủ tiệm cận đứng – ngang – **tiệm cận xiên** (điểm mới trọng tâm GDPT 2018), khảo sát chính xác $3$ họ đồ thị chuẩn THPTQG và mô hình hóa bài toán tối ưu thực tế.

![Sơ đồ khảo sát hàm số bậc ba, cực trị và đường tiệm cận xiên](/diagrams/math/math-12-topic-1.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** Về mặt hình học, đạo hàm $f'(x_0)$ chính là hệ số góc của tiếp tuyến đồ thị tại điểm có hoành độ $x_0$. Khi $f'(x) > 0$, tiếp tuyến dốc lên nên đồ thị đi lên (đồng biến); khi $f'(x) < 0$, tiếp tuyến dốc xuống nên đồ thị đi xuống (nghịch biến). Điểm cực trị là "đỉnh đồi" hoặc "đáy thung lũng" nơi đạo hàm đổi dấu, còn đường tiệm cận là "đường dẫn hướng" mà đồ thị tiến sát vô hạn khi $x \to \pm\infty$ hoặc $x \to x_0^{\pm}$.

#### 2.1. Tính đơn điệu, Cực trị và GTLN – GTNN

**Điều kiện đủ để hàm số đồng biến trên khoảng $K$:**
$$f'(x) \ge 0,\; \forall x \in K \text{ (chỉ bằng } 0 \text{ tại hữu hạn điểm)} \Rightarrow f \text{ đồng biến trên } K$$

**Quy tắc tìm GTLN – GTNN của hàm liên tục trên đoạn $[a; b]$:**
$$M = \max\{f(a),\, f(b),\, f(x_i)\},\qquad m = \min\{f(a),\, f(b),\, f(x_i)\}$$

| Khái niệm | Dấu hiệu đại số & Quy tắc xét | Ý nghĩa trên đồ thị |
| :--- | :--- | :--- |
| Tính đơn điệu trên $K$ | $f'(x) \ge 0$ (bằng $0$ tại hữu hạn điểm) $\Rightarrow$ đồng biến; $f'(x) \le 0 \Rightarrow$ nghịch biến | Đồ thị đi lên từ trái sang phải (đồng biến) hoặc đi xuống (nghịch biến) |
| Cực đại tại $x_0$ | $f'(x)$ đổi dấu từ $+$ sang $-$ qua $x_0$; hoặc $f'(x_0) = 0$ và $f''(x_0) < 0$ | Đỉnh lồi cục bộ; giá trị cực đại là $y_{\text{CĐ}} = f(x_0)$ |
| Cực tiểu tại $x_0$ | $f'(x)$ đổi dấu từ $-$ sang $+$ qua $x_0$; hoặc $f'(x_0) = 0$ và $f''(x_0) > 0$ | Đáy lõm cục bộ; giá trị cực tiểu là $y_{\text{CT}} = f(x_0)$ |
| GTLN, GTNN trên $[a; b]$ | Tìm các $x_i \in (a; b)$ làm $f'(x_i) = 0$ hoặc không xác định, so sánh $f(a), f(b), f(x_i)$ | Điểm cao nhất và điểm thấp nhất của đồ thị trên $[a; b]$ |

#### 2.2. Hệ thống đường tiệm cận (Đứng, Ngang & Xiên)

**Tiệm cận đứng $x = x_0$ và tiệm cận ngang $y = y_0$:**
$$\lim_{x \to x_0^{\pm}} f(x) = \pm\infty \Rightarrow \text{TCĐ: } x = x_0,\qquad \lim_{x \to \pm\infty} f(x) = y_0 \Rightarrow \text{TCN: } y = y_0$$

**Hệ số góc và tung độ gốc của tiệm cận xiên $y = ax + b$:**
$$a = \lim_{x \to \pm\infty} \frac{f(x)}{x} \quad (a \neq 0),\qquad b = \lim_{x \to \pm\infty} [f(x) - ax]$$

**Phân tích nhanh hàm phân thức bậc hai trên bậc nhất:**
$$y = \frac{ax^2 + bx + c}{mx + n} = px + q + \frac{r}{mx + n} \quad (r \neq 0) \Rightarrow \text{TCĐ: } x = -\frac{n}{m},\; \text{TCX: } y = px + q$$

#### 2.3. Bảng nhận diện nhanh 3 họ đồ thị chuẩn GDPT 2018

| Họ hàm số | Đạo hàm & Cực trị | Tiệm cận & Tâm đối xứng $I$ | Nhận diện dấu hệ số |
| :--- | :--- | :--- | :--- |
| Bậc ba $y = ax^3 + bx^2 + cx + d$ ($a \neq 0$) | $y' = 3ax^2 + 2bx + c$; có $2$ cực trị $\Leftrightarrow b^2 - 3ac > 0$ | Không có tiệm cận; tâm đối xứng $I\left(-\frac{b}{3a}; y_I\right)$ (nghiệm $y'' = 0$) | Nhánh phải lên $\Rightarrow a > 0$; giao $Oy$ cho $d$; $x_1 + x_2 = -\frac{2b}{3a}$, $x_1 x_2 = \frac{c}{3a}$ |
| Nhất biến $y = \frac{ax + b}{cx + d}$ ($c \neq 0, ad \neq bc$) | $y' = \frac{ad - bc}{(cx + d)^2}$ luôn giữ một dấu; không có cực trị | TCĐ $x = -\frac{d}{c}$, TCN $y = \frac{a}{c}$; tâm đối xứng $I\left(-\frac{d}{c}; \frac{a}{c}\right)$ | Đồ thị đi lên từng nhánh $\Leftrightarrow ad - bc > 0$; giao $Ox, Oy$ xác định $b, d$ |
| Bậc $2$/Bậc $1$: $y = \frac{ax^2 + bx + c}{mx + n}$ | Tử số $y'$ là tam thức bậc $2$: có $0$ hoặc $2$ cực trị đối xứng qua $I$ | TCĐ $x = -\frac{n}{m}$, TCX $y = px + q$; tâm đối xứng $I = \text{TCĐ} \cap \text{TCX}$ | Nhánh phải đi lên về $+\infty$ theo $px + q \Rightarrow p = \frac{a}{m} > 0$ |

> **[Công thức trọng tâm]** Các điều kiện giải nhanh THPTQG cần thuộc lòng:
> • Hàm bậc ba $y = ax^3 + bx^2 + cx + d$ ($a \neq 0$) đồng biến trên $\mathbb{R} \Leftrightarrow a > 0$ và $b^2 - 3ac \le 0$; nghịch biến trên $\mathbb{R} \Leftrightarrow a < 0$ và $b^2 - 3ac \le 0$.
> • Hàm nhất biến $y = \frac{ax+b}{cx+d}$ đồng biến trên từng khoảng xác định $\Leftrightarrow ad - bc > 0$ (không có dấu bằng!).
> • Đường thẳng đi qua $2$ điểm cực trị của đồ thị bậc ba là phần dư $r(x)$ khi chia đa thức $y$ cho $y'$.
> • Với hàm phân thức $y = \frac{u(x)}{v(x)}$, tại điểm cực trị $x_0$ ta luôn có giá trị cực trị nhanh $y(x_0) = \frac{u'(x_0)}{v'(x_0)}$.

### 3. Phân dạng toán & Quy trình giải chi tiết

1. **Dạng 1: Xét đơn điệu và tìm cực trị (từ biểu thức, BBT hoặc đồ thị $f'(x)$).**
   - *Bước 1:* Tìm tập xác định $D$ và tính đạo hàm $f'(x)$.
   - *Bước 2:* Giải $f'(x) = 0$ và tìm điểm mà $f'(x)$ không xác định; loại bỏ nghiệm bội chẵn (không đổi dấu) khi đếm cực trị.
   - *Bước 3:* Lập bảng biến thiên (hoặc xét dấu $f'(x)$ từ đồ thị cắt trục $Ox$) rồi đọc khoảng đơn điệu và điểm cực trị.
2. **Dạng 2: Tìm GTLN – GTNN và biện luận tham số $m$.**
   - *Bước 1:* Trên đoạn $[a; b]$, tính trực tiếp $f(a), f(b)$ và $f(x_i)$ tại các điểm tới hạn $x_i \in (a; b)$; trên khoảng mở $(a; b)$, bắt buộc lập BBT và tính giới hạn ở hai đầu mút.
   - *Bước 2:* Với bài toán tham số (tìm $m$ để hàm đơn điệu trên $K$), ưu tiên **cô lập $m$**: đưa $f'(x) \ge 0$ về dạng $m \ge g(x)$ (tương đương $m \ge \max_K g$) hoặc $m \le g(x)$ (tương đương $m \le \min_K g$).
3. **Dạng 3: Tìm tiệm cận đứng, ngang, xiên và nhận diện đồ thị.**
   - *Bước 1:* Tìm nghiệm mẫu $x_0$, rút gọn nhân tử chung (nếu có) trước khi kết luận TCĐ.
   - *Bước 2:* Tính $\lim_{x \to +\infty} f(x)$ và $\lim_{x \to -\infty} f(x)$ riêng biệt (nhất là khi có căn $\sqrt{x^2} = \lvert x\rvert$) để tìm tối đa $2$ TCN.
   - *Bước 3:* Nếu $\lim_{x \to \pm\infty} f(x) = \pm\infty$, chia đa thức hoặc tính $a = \lim \frac{f(x)}{x}$ và $b = \lim [f(x) - ax]$ để kết luận TCX.
4. **Dạng 4: Bài toán tối ưu hóa thực tế (kinh tế, hình học, vật lí).**
   - *Bước 1:* Chọn ẩn $x$ và đặt miền điều kiện thực tế (ví dụ $0 < x < L$).
   - *Bước 2:* Biểu diễn đại lượng cần tối ưu thành hàm một biến $f(x)$, tính $f'(x) = 0$ và lập BBT trên miền điều kiện để kết luận GTLN/GTNN.

> **[Ví dụ minh họa]** Khảo sát nhanh cực trị, tiệm cận và tâm đối xứng của đồ thị hàm số $y = \frac{x^2 - 2x + 2}{x - 1}$.
> • **Phân tích:** Tập xác định $D = \mathbb{R} \setminus \{1\}$. Chia đa thức ta được $y = x - 1 + \frac{1}{x - 1}$.
> • **Tiệm cận & Tâm đối xứng:** TCĐ $x = 1$ (vì phần dư $1 \neq 0$); TCX $y = x - 1$ (vì $\lim_{x \to \pm\infty} \frac{1}{x - 1} = 0$). Tâm đối xứng là giao của TCĐ và TCX: $I(1; 0)$.
> • **Cực trị:** Tính $y' = 1 - \frac{1}{(x - 1)^2} = 0 \Leftrightarrow (x - 1)^2 = 1 \Leftrightarrow x = 0$ hoặc $x = 2$. Xét dấu: $y' > 0$ trên $(-\infty; 0)$ và $(2; +\infty)$; $y' < 0$ trên $(0; 1)$ và $(1; 2)$. Vậy hàm đạt cực đại tại $x = 0$ ($y_{\text{CĐ}} = -2$) và cực tiểu tại $x = 2$ ($y_{\text{CT}} = 2$).

### 4. Mẹo giải nhanh, Bẫy đề thi & Ứng dụng thực tế

> **[Mẹo giải nhanh]**
> • **Kiểm tra tiệm cận bằng máy tính cầm tay (CASIO fx-580VN X):** Nhập $f(x)$, bấm `CALC` tại $x = 10^6$ và $x = -10^6$ để đọc ngay TCN; với TCX, bấm `CALC` cho $f(x)/x$ tại $x = 10^6$ ra hệ số $a$, rồi `CALC` cho $f(x) - ax$ tại $x = 10^6$ ra hệ số $b$.
> • **Quét nhanh GTLN–GTNN:** Dùng chế độ `TABLE` (`MENU 8`) với bước nhảy $\text{Step} = \frac{b - a}{20}$ để khoanh vùng cực trị và kiểm chứng lại kết quả giải tay.
> • **Đọc dấu hệ số bậc ba trong $5$ giây:** Nhánh phải lên $\Rightarrow a > 0$; cắt $Oy$ trên $Ox \Rightarrow d > 0$; tâm uốn nằm bên phải $Oy \Rightarrow -\frac{b}{3a} > 0 \Rightarrow a, b$ trái dấu; hai cực trị nằm hai phía $Oy \Rightarrow x_1 x_2 = \frac{c}{3a} < 0 \Rightarrow a, c$ trái dấu.

> **[Bẫy & Sai lầm thường gặp]**
> • **Bẫy 1 — Dùng ký hiệu hợp $\cup$ khi kết luận đơn điệu:** Viết "đồng biến trên $(-\infty; 0) \cup (2; +\infty)$" là **SAI**. Phải dùng chữ **"và"**; ví dụ hàm $y = -\frac{1}{x}$ có $y' = \frac{1}{x^2} > 0$ nhưng $f(-1) = 1 > f(1) = -1$ nên không đồng biến trên hợp hai khoảng.
> • **Bẫy 2 — Nhầm ba khái niệm cực trị:** *Điểm cực đại của hàm số* là hoành độ $x_0$; *giá trị cực đại* là tung độ $y_0 = f(x_0)$; còn *điểm cực đại của đồ thị* là cặp tọa độ $M(x_0; y_0)$.
> • **Bẫy 3 — Đếm nhầm nghiệm kép là cực trị và nghiệm mẫu triệt tiêu tử là TCĐ:** Đạo hàm $f'(x) = (x - 1)^2(x - 3)$ chỉ có **$1$ điểm cực trị** ($x = 3$) vì qua $x = 1$ đạo hàm không đổi dấu. Tương tự, $y = \frac{x^2 - 1}{x - 1}$ không có TCĐ $x = 1$ vì $\lim_{x \to 1} y = 2$.
> • **Bẫy 4 — Quên xét $a = 0$ trong bài toán tham số bậc ba:** Với $y = mx^3 + 3mx^2 + (m + 1)x - 2$, bắt buộc thử riêng trường hợp $m = 0$ (trở thành hàm bậc nhất $y = x - 2$ đồng biến trên $\mathbb{R}$) trước khi xét $\Delta_{y'} \le 0$.

> **[Ứng dụng thực tế]** Khảo sát hàm số và tiệm cận xuất hiện trực tiếp trong kinh tế học (hàm chi phí trung bình $\overline{C}(x) = \frac{C(x)}{x}$ thường có tiệm cận xiên hoặc tiệm cận ngang thể hiện ngưỡng chi phí dài hạn), dược động học (xác định thời điểm nồng độ thuốc trong máu đạt cực đại $C_{\max}$ và suy giảm tiệm cận trục thời gian $y = 0$), và thiết kế bao bì – kết cấu xây dựng tiết kiệm tối đa vật liệu.""",
        "exercises": [
            {
                "source_label": "Ví dụ minh họa · Cơ bản · Chuyên đề 1 (Toán 12)",
                "prompt_markdown": r"Tìm các đường tiệm cận của đồ thị hàm số $y = \frac{x^2 + 2x + 3}{x + 1}$.",
                "hint_markdown": r"Phép chia đa thức tìm tiệm cận xiên vừa nhanh vừa cho thấy ngay phần dư $\frac{2}{x + 1} \neq 0$ nên chắc chắn $x = -1$ là tiệm cận đứng.",
                "solution_markdown": r"""Tập xác định $D = \mathbb{R} \setminus \{-1\}$. Thực hiện phép chia đa thức:
$$y = \frac{x^2 + 2x + 3}{x + 1} = x + 1 + \frac{2}{x + 1}$$
- Vì $\lim_{x \to -1^+} y = +\infty$ nên đồ thị có **tiệm cận đứng** $x = -1$.
- Vì $\lim_{x \to \pm\infty} [y - (x + 1)] = \lim_{x \to \pm\infty} \frac{2}{x + 1} = 0$ nên đồ thị có **tiệm cận xiên** $y = x + 1$.""",
            },
            {
                "source_label": "Vận dụng · Chuyên đề 1 (Toán 12)",
                "prompt_markdown": r"Cho hàm số $y = \frac{1}{3}x^3 - mx^2 + (m^2 - m + 1)x + 2$ ($m$ là tham số thực). a) Tìm tất cả các giá trị của $m$ để hàm số đồng biến trên $\mathbb{R}$. b) Tìm $m$ để hàm số đạt cực tiểu tại $x = 3$.",
                "hint_markdown": r"Câu a) dùng điều kiện $y' \ge 0,\; \forall x \in \mathbb{R} \Leftrightarrow a > 0$ và $\Delta'_{y'} \le 0$. Câu b) giải $y'(3) = 0$ tìm các giá trị $m$, sau đó bắt buộc thử lại điều kiện đủ $y''(3) > 0$ để loại nghiệm cực đại.",
                "solution_markdown": r"""Tập xác định $D = \mathbb{R}$. Tính đạo hàm cấp một và cấp hai:
$$y' = x^2 - 2mx + m^2 - m + 1,\qquad y'' = 2x - 2m.$$
- **a) Để hàm số đồng biến trên $\mathbb{R}$:**
  Vì hệ số $a = 1 > 0$, yêu cầu tương đương $y' \ge 0,\; \forall x \in \mathbb{R} \Leftrightarrow \Delta' \le 0$:
  $$\Delta' = (-m)^2 - 1\cdot(m^2 - m + 1) = m - 1 \le 0 \Leftrightarrow m \le 1.$$
- **b) Để hàm số đạt cực tiểu tại $x = 3$:**
  Điều kiện cần: $y'(3) = 0 \Leftrightarrow 9 - 6m + m^2 - m + 1 = 0 \Leftrightarrow m^2 - 7m + 10 = 0 \Leftrightarrow m = 2$ hoặc $m = 5$.
  Thử lại bằng điều kiện đủ $y''(3) = 6 - 2m$:
  - Với $m = 2$: $y''(3) = 6 - 4 = 2 > 0 \Rightarrow x = 3$ là điểm cực tiểu (thỏa mãn).
  - Với $m = 5$: $y''(3) = 6 - 10 = -4 < 0 \Rightarrow x = 3$ là điểm cực đại (loại).
  Vậy $m = 2$ là giá trị duy nhất cần tìm.""",
            },
            {
                "source_label": "Vận dụng cao · Chuyên đề 1 (Toán 12)",
                "prompt_markdown": r"Một nhà máy cần thiết kế một lon nước giải khát hình trụ khép kín (có đủ nắp trên và đáy dưới) có thể tích đúng bằng $54\pi\text{ cm}^3$. Tìm bán kính đáy $r$ và chiều cao $h$ của lon để lượng nhôm dùng làm vỏ (diện tích toàn phần) là nhỏ nhất, đồng thời tính diện tích toàn phần nhỏ nhất đó.",
                "hint_markdown": r"Rút $h = \frac{54}{r^2}$ từ công thức thể tích $V = \pi r^2 h = 54\pi$, thay vào diện tích toàn phần $S_{\text{tp}} = 2\pi r^2 + 2\pi rh$ rồi khảo sát đạo hàm theo biến $r > 0$.",
                "solution_markdown": r"""Gọi $r > 0$ và $h > 0$ (cm) lần lượt là bán kính đáy và chiều cao của lon hình trụ.
- **Bước 1 — Biểu diễn $h$ theo $r$:** Từ giả thiết thể tích $V = \pi r^2 h = 54\pi \Rightarrow h = \frac{54}{r^2}$.
- **Bước 2 — Thiết lập hàm diện tích toàn phần:**
  $$S(r) = 2\pi r^2 + 2\pi rh = 2\pi r^2 + 2\pi r \cdot \frac{54}{r^2} = 2\pi\left(r^2 + \frac{54}{r}\right),\quad r > 0.$$
- **Bước 3 — Tìm cực trị bằng đạo hàm:**
  $$S'(r) = 2\pi\left(2r - \frac{54}{r^2}\right) = 0 \Leftrightarrow 2r^3 = 54 \Leftrightarrow r^3 = 27 \Leftrightarrow r = 3\text{ (cm)}.$$
  Xét dấu trên $(0; +\infty)$: với $r \in (0; 3)$ thì $S'(r) < 0$; với $r \in (3; +\infty)$ thì $S'(r) > 0$.
- **Bước 4 — Kết luận:** $S(r)$ đạt GTNN tại $r = 3\text{ cm}$, khi đó chiều cao $h = \frac{54}{3^2} = 6\text{ cm}$ (đúng bằng đường kính đáy $2r$) và diện tích toàn phần nhỏ nhất là:
  $$S_{\min} = S(3) = 2\pi\left(3^2 + \frac{54}{3}\right) = 54\pi \approx 169{,}65\text{ cm}^2.$$""",
            },
        ],
        "quiz": [
            _mc(
                r"Hàm số $y = x^3 - 3x^2 + 2$ nghịch biến trên khoảng nào sau đây?",
                [r"$(-\infty; 0)$", r"$(0; 2)$", r"$(2; +\infty)$", r"$(0; +\infty)$"],
                1,
                r"Ta có $y' = 3x^2 - 6x = 3x(x - 2) < 0 \Leftrightarrow x \in (0; 2)$.",
            ),
            _mc(
                r"Tiệm cận ngang của đồ thị hàm số $y = \frac{2x - 1}{x + 3}$ là đường thẳng:",
                [r"$y = 2$", r"$x = -3$", r"$y = -\frac{1}{3}$", r"$x = 2$"],
                0,
                r"$\lim_{x \to \pm\infty} \frac{2x - 1}{x + 3} = 2 \Rightarrow$ tiệm cận ngang là $y = 2$.",
            ),
            _mc(
                r"Đường tiệm cận xiên của đồ thị hàm số $y = 2x - 3 + \frac{5}{x - 1}$ là:",
                [r"$y = 2x + 3$", r"$y = 2x - 3$", r"$x = 1$", r"$y = 5$"],
                1,
                r"Vì $\lim_{x \to \pm\infty} [y - (2x - 3)] = \lim_{x \to \pm\infty} \frac{5}{x - 1} = 0$ nên tiệm cận xiên là $y = 2x - 3$.",
            ),
            _mc(
                r"Hàm số $y = x^4 - 2x^2 + 3$ có bao nhiêu điểm cực trị?",
                [r"$1$", r"$2$", r"$3$", r"$0$"],
                2,
                r"$y' = 4x^3 - 4x = 4x(x^2 - 1) = 0$ có 3 nghiệm phân biệt $x \in \{-1; 0; 1\}$ nên có 3 điểm cực trị.",
            ),
            _tf(
                r"Cho hàm số $y = x^3 - 3x^2 + 2$. Xét tính đúng/sai của các khẳng định sau:",
                [
                    r"Đạo hàm của hàm số là $y' = 3x^2 - 6x$.",
                    r"Hàm số đạt cực đại tại $x = 0$ và giá trị cực đại là $y_{\text{CĐ}} = 2$.",
                    r"Hàm số đạt cực tiểu tại $x = 2$ và giá trị cực tiểu là $y_{\text{CT}} = -2$.",
                    r"Đồ thị hàm số có tâm đối xứng là điểm $I(1; 1)$.",
                ],
                [True, True, True, False],
                r"a) Đúng | b) Đúng | c) Đúng | d) Sai (điểm uốn $y'' = 6x - 6 = 0 \Rightarrow x = 1$, $y(1) = 0 \Rightarrow I(1; 0)$).",
            ),
            _sa(
                r"Tìm giá trị lớn nhất của hàm số $f(x) = x^3 - 3x + 4$ trên đoạn $[0; 2]$.",
                ["6"],
                6,
                r"$f'(x) = 3x^2 - 3 = 0 \Rightarrow x = 1 \in [0; 2]$. Ta có $f(0) = 4$, $f(1) = 2$, $f(2) = 6 \Rightarrow \max_{[0;2]} f(x) = 6$.",
            ),
            _sa(
                r"Từ một tấm tôn hình vuông cạnh $12\text{ cm}$, người ta cắt bỏ ở bốn góc bốn hình vuông bằng nhau cạnh $x\text{ (cm)}$ rồi gấp lại thành một chiếc hộp không nắp. Tính thể tích lớn nhất ($\text{cm}^3$) của chiếc hộp tạo thành.",
                ["128"],
                128,
                r"$V(x) = x(12 - 2x)^2$ với $0 < x < 6$. $V'(x) = (12 - 2x)(12 - 6x) = 0 \Rightarrow x = 2 \Rightarrow V(2) = 2 \cdot 8^2 = 128\text{ cm}^3$.",
                unit="cm³",
            ),
        ],
    },

    # =========================================================================
    # CHUYÊN ĐỀ 2: NGUYÊN HÀM, TÍCH PHÂN VÀ ỨNG DỤNG
    # =========================================================================
    {
        "id": "math-12-topic-2",
        "subject_id": "math",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương IV: Nguyên hàm và Tích phân",
        "title": "Nguyên hàm, Tích phân và Ứng dụng hình học – vật lí",
        "summary": "Bảng nguyên hàm cơ bản, tính tích phân bằng định nghĩa Newton–Leibniz và ứng dụng tính diện tích hình phẳng, thể tích vật thể tròn xoay, quãng đường.",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1202,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Nắm vững định nghĩa, tính chất và bảng nguyên hàm các hàm số sơ cấp; tính thành thạo tích phân xác định qua công thức Newton – Leibniz và quy tắc tách cận; vận dụng tích phân giải quyết chuẩn xác các bài toán diện tích hình phẳng, thể tích vật thể theo thiết diện $S(x)$, thể tích khối tròn xoay và bài toán chuyển động vật lí.

![Sơ đồ diện tích hình phẳng và thể tích khối tròn xoay bằng tích phân](/diagrams/math/math-12-topic-2.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** Nếu đạo hàm cho biết *tốc độ thay đổi tức thời* (như vận tốc $v(t)$ từ quãng đường $s(t)$), thì **nguyên hàm** $F(x)$ là phép toán ngược khôi phục lại hàm gốc ($F'(x) = f(x)$) sai khác một hằng số $C$. **Tích phân xác định** $\int_a^b f(x)\,dx$ mang bản chất hình học là tổng tích lũy vô hạn các dải chữ nhật siêu mỏng $f(x_i)\Delta x$ (phần nằm trên $Ox$ mang dấu dương, phần dưới $Ox$ mang dấu âm); định lí Newton – Leibniz nối kết trực tiếp tổng vô hạn này với hiệu $F(b) - F(a)$ tại hai đầu mút.

#### 2.1. Bảng nguyên hàm chuẩn & Nguyên hàm mở rộng bậc nhất ($a \neq 0$)

| Hàm số cơ bản $f(x)$ | Họ nguyên hàm $\int f(x)\,dx$ | Hàm hợp bậc nhất $f(ax + b)$ | Họ nguyên hàm mở rộng |
| :--- | :--- | :--- | :--- |
| $k$ (hằng số) | $kx + C$ | $(ax + b)^\alpha$ ($\alpha \neq -1$) | $\frac{1}{a}\cdot\frac{(ax + b)^{\alpha + 1}}{\alpha + 1} + C$ |
| $x^\alpha$ ($\alpha \neq -1$) | $\frac{x^{\alpha + 1}}{\alpha + 1} + C$ | $\frac{1}{ax + b}$ | $\frac{1}{a}\ln\lvert ax + b\rvert + C$ |
| $\frac{1}{x}$ ($x \neq 0$) | $\ln\lvert x\rvert + C$ | $e^{ax + b}$ | $\frac{1}{a}e^{ax + b} + C$ |
| $e^x$; $a^x$ ($a > 0, a \neq 1$) | $e^x + C$; $\frac{a^x}{\ln a} + C$ | $\sin(ax + b)$ | $-\frac{1}{a}\cos(ax + b) + C$ |
| $\sin x$; $\cos x$ | $-\cos x + C$; $\sin x + C$ | $\cos(ax + b)$ | $\frac{1}{a}\sin(ax + b) + C$ |
| $\frac{1}{\cos^2 x}$; $\frac{1}{\sin^2 x}$ | $\tan x + C$; $-\cot x + C$ | $\frac{1}{\cos^2(ax + b)}$ | $\frac{1}{a}\tan(ax + b) + C$ |

#### 2.2. Công thức Newton – Leibniz và Tính chất tích phân

**Công thức Newton – Leibniz (với $F'(x) = f(x)$ liên tục trên $[a; b]$):**
$$\int_a^b f(x)\,dx = F(b) - F(a) = \left.F(x)\right|_a^b$$

**Tính chất đổi cận và chèn cận (tách đoạn tích phân):**
$$\int_a^b f(x)\,dx = -\int_b^a f(x)\,dx,\qquad \int_a^b f(x)\,dx = \int_a^c f(x)\,dx + \int_c^b f(x)\,dx$$

#### 2.3. Ứng dụng hình học và vật lí của tích phân

**Diện tích hình phẳng giữa $y = f(x)$ và $y = g(x)$ trên $[a; b]$:**
$$S = \int_a^b \lvert f(x) - g(x)\rvert\,dx$$

**Thể tích vật thể có diện tích thiết diện $S(x)$ vuông góc trục $Ox$:**
$$V = \int_a^b S(x)\,dx$$

**Thể tích khối tròn xoay khi quay hình phẳng quanh trục $Ox$:**
$$V = \pi \int_a^b [f(x)]^2\,dx$$

**Quãng đường và độ biến thiên vận tốc trong chuyển động thẳng:**
$$s = \int_{t_1}^{t_2} v(t)\,dt \quad (v(t) \ge 0),\qquad v(t_2) - v(t_1) = \int_{t_1}^{t_2} a(t)\,dt$$

> **[Công thức trọng tâm]** Các công thức tính nhanh thường xuất hiện trong đề THPTQG:
> • **Thể tích khối tròn xoay giữa hai đồ thị cùng phía trục $Ox$:** $V = \pi \int_a^b \lvert [f(x)]^2 - [g(x)]^2\rvert\,dx$ (chú ý hiệu hai bình phương, **không** phải bình phương của hiệu!).
> • **Công thức nhanh diện tích parabol:** Diện tích miền phẳng giới hạn bởi parabol $y = ax^2 + bx + c$ ($a \neq 0$) và đường thẳng cắt tại hai điểm có hoành độ $x_1 < x_2$ là $S = \frac{\lvert a\rvert}{6}(x_2 - x_1)^3$; nếu biết đáy $b$ và chiều cao $h$ của vòm parabol thì $S = \frac{2}{3}bh$.
> • **Tích phân trên đoạn đối xứng $[-a; a]$:** Nếu $f$ là hàm lẻ thì $\int_{-a}^a f(x)\,dx = 0$; nếu $f$ là hàm chẵn thì $\int_{-a}^a f(x)\,dx = 2\int_0^a f(x)\,dx$.

### 3. Phân dạng toán & Quy trình giải chi tiết

1. **Dạng 1: Tìm họ nguyên hàm và nguyên hàm thỏa điều kiện ban đầu $F(x_0) = y_0$.**
   - *Bước 1:* Biến đổi biểu thức về tổng các hàm cơ bản (khai triển đa thức, chia đa thức, hạ bậc lượng giác $\sin^2 x = \frac{1 - \cos 2x}{2}$, $\cos^2 x = \frac{1 + \cos 2x}{2}$).
   - *Bước 2:* Lấy nguyên hàm từng số hạng, ghi đủ hằng số $+C$; thay $F(x_0) = y_0$ để xác định chính xác $C$.
2. **Dạng 2: Tính tích phân dùng tính chất tuyến tính và chèn cận.**
   - *Bước 1:* Với hàm chứa dấu giá trị tuyệt đối hoặc hàm cho bởi hai biểu thức rẽ nhánh tại $x = c \in (a; b)$, tách $\int_a^b = \int_a^c + \int_c^b$.
   - *Bước 2:* Khử trị tuyệt đối theo đúng dấu trên từng đoạn rồi áp dụng Newton – Leibniz.
3. **Dạng 3: Diện tích hình phẳng và Thể tích vật thể / khối tròn xoay.**
   - *Bước 1:* Nếu đề chưa cho đủ cận $x = a, x = b$, giải phương trình hoành độ giao điểm $f(x) = g(x)$ lấy nghiệm nhỏ nhất làm $a$ và nghiệm lớn nhất làm $b$.
   - *Bước 2:* Phá dấu $\lvert f(x) - g(x)\rvert$ theo từng khoảng giữa các giao điểm (hoặc nhìn đồ thị lấy *đường trên trừ đường dưới*). Với thể tích thiết diện, xác định đúng hàm $S(x)$ theo hình dạng mặt cắt (vuông, tam giác đều, nửa hình tròn...).
4. **Dạng 4: Bài toán chuyển động và tốc độ biến thiên thực tế.**
   - *Bước 1:* Từ gia tốc $a(t)$ lấy nguyên hàm tìm $v(t) = \int a(t)\,dt$ kết hợp điều kiện $v(0) = v_0$.
   - *Bước 2:* Xác định thời điểm dừng hẳn $v(t) = 0$ (nếu có hãm phanh) rồi tính quãng đường $s = \int_{t_1}^{t_2} v(t)\,dt$.

> **[Ví dụ minh họa]** Tính diện tích hình phẳng giới hạn bởi đồ thị hai hàm số $y = x^2 - 2x$ và $y = x$.
> • **Bước 1 (Tìm cận):** Giải phương trình hoành độ giao điểm $x^2 - 2x = x \Leftrightarrow x^2 - 3x = 0 \Leftrightarrow x = 0$ hoặc $x = 3$.
> • **Bước 2 (Xét dấu & tính tích phân):** Trên đoạn $[0; 3]$, ta có $x \ge x^2 - 2x$ nên $S = \int_0^3 \lvert x - (x^2 - 2x)\rvert\,dx = \int_0^3 (3x - x^2)\,dx = \left[\frac{3x^2}{2} - \frac{x^3}{3}\right]_0^3 = \frac{27}{2} - 9 = \frac{9}{2} = 4{,}5$.
> • **Kiểm tra nhanh:** Theo công thức parabol $S = \frac{\lvert 1\rvert}{6}(3 - 0)^3 = \frac{27}{6} = 4{,}5$ (khớp hoàn toàn!).

### 4. Mẹo giải nhanh, Bẫy đề thi & Ứng dụng thực tế

> **[Mẹo giải nhanh]**
> • **Đạo hàm ngược kiểm tra nguyên hàm:** Để kiểm tra phương án $F(x)$ có phải nguyên hàm của $f(x)$ không, bấm $\left.\frac{d}{dx}F(x)\right|_{x = 1{,}23} - f(1{,}23)$ trên máy tính cầm tay; nếu kết quả xấp xỉ $0$ (cỡ $10^{-9}$) thì $F(x)$ đúng!
> • **Kiểm tra tích phân bằng CASIO:** Bấm trực tiếp phím tích phân $\int_a^b$ để đối chiếu đáp án số hoặc kiểm tra bài toán dạng $I = a + b\ln 2$ bằng cách giải hệ / rút $a = I - b\ln 2$.
> • **Nhớ cặp dấu lượng giác bằng "vòng tròn ngược chiều":** Đạo hàm đi theo chiều $\sin \to \cos \to -\sin \to -\cos$; lấy nguyên hàm chỉ cần đi ngược lại!

> **[Bẫy & Sai lầm thường gặp]**
> • **Bẫy 1 — Quên hệ số $\frac{1}{a}$ và hằng số $+C$:** Rất nhiều học sinh viết $\int e^{2x}\,dx = e^{2x} + C$ hoặc $2e^{2x} + C$ (đúng phải là $\frac{1}{2}e^{2x} + C$), và quên dấu trị tuyệt đối trong $\ln\lvert x\rvert$ dẫn tới sai khi cận âm (ví dụ $\int_{-2}^{-1} \frac{1}{x}\,dx = \ln\lvert -1\rvert - \ln\lvert -2\rvert = -\ln 2$).
> • **Bẫy 2 — Bỏ dấu giá trị tuyệt đối khi tính diện tích:** Tích phân $\int_0^{2\pi} \sin x\,dx = 0$ vì hai miền âm dương triệt tiêu nhau, nhưng diện tích hình phẳng thực tế là $\int_0^{2\pi} \lvert\sin x\rvert\,dx = 4$.
> • **Bẫy 3 — Sai công thức thể tích tròn xoay:** Quên hệ số $\pi$, quên bình phương $[f(x)]^2$, hoặc viết nhầm $\pi\int_a^b [f(x) - g(x)]^2\,dx$ thay vì $\pi\int_a^b \lvert [f(x)]^2 - [g(x)]^2\rvert\,dx$.
> • **Bẫy 4 — Nhầm giữa tích phân thiết diện $S(x)$ và tròn xoay:** Khi đề đã cho sẵn công thức diện tích thiết diện $S(x)$ (tam giác, hình vuông, hình tròn), thể tích là $V = \int_a^b S(x)\,dx$, **KHÔNG** nhân thêm $\pi$ hay bình phương $S(x)$ nữa!

> **[Ứng dụng thực tế]** Tích phân là nền tảng để kiến trúc sư tính diện tích kính cho mái vòm parabol, kỹ sư tính thể tích bồn chứa chất lỏng hình trống hay bình gốm tròn xoay, hệ thống phanh ABS của ô tô dự đoán quãng đường dừng khẩn cấp từ cảm biến gia tốc, và ngành điện lực tính tổng điện năng tiêu thụ $E = \int_{t_1}^{t_2} P(t)\,dt$ theo đồ thị công suất.""",
        "exercises": [
            {
                "source_label": "Ví dụ minh họa · Cơ bản · Chuyên đề 2 (Toán 12)",
                "prompt_markdown": r"Tính tích phân $I = \int_0^2 (3x^2 - 2x + 1)\,dx$ và tính diện tích hình phẳng giới hạn bởi đồ thị $y = x^2$, trục $Ox$ và hai đường thẳng $x = 0$, $x = 2$.",
                "hint_markdown": r"Nếu quay hình phẳng này quanh trục $Ox$, thể tích tạo thành sẽ là $V = \pi \int_0^2 (x^2)^2\,dx = \pi \left[\frac{x^5}{5}\right]_0^2 = \frac{32\pi}{5}$.",
                "solution_markdown": r"""- $I = \left[x^3 - x^2 + x\right]_0^2 = (8 - 4 + 2) - 0 = 6$.
- Vì $x^2 \ge 0$ trên $[0; 2]$, diện tích là:
$$S = \int_0^2 x^2\,dx = \left[\frac{x^3}{3}\right]_0^2 = \frac{8}{3}.$$""",
            },
            {
                "source_label": "Vận dụng · Chuyên đề 2 (Toán 12)",
                "prompt_markdown": r"Cho hình phẳng $(H)$ giới hạn bởi đồ thị hàm số $y = \sqrt{x}$, trục hoành $Ox$ và hai đường thẳng $x = 1$, $x = 4$. a) Tính diện tích $S$ của hình phẳng $(H)$. b) Tính thể tích $V$ của khối tròn xoay tạo thành khi quay $(H)$ quanh trục $Ox$.",
                "hint_markdown": r"Viết $\sqrt{x} = x^{1/2}$ để áp dụng công thức nguyên hàm lũy thừa $\int x^\alpha\,dx = \frac{x^{\alpha+1}}{\alpha+1} + C$. Khi tính thể tích khối tròn xoay nhớ nhân $\pi$ và bình phương $(\sqrt{x})^2 = x$.",
                "solution_markdown": r"""- **a) Tính diện tích $S$:**
  Trên đoạn $[1; 4]$, ta có $\sqrt{x} > 0$ nên:
  $$S = \int_1^4 \sqrt{x}\,dx = \int_1^4 x^{\frac{1}{2}}\,dx = \left[\frac{2}{3}x^{\frac{3}{2}}\right]_1^4 = \frac{2}{3}\left(4\sqrt{4} - 1\sqrt{1}\right) = \frac{2}{3}(8 - 1) = \frac{14}{3}.$$
- **b) Tính thể tích khối tròn xoay $V$:**
  $$V = \pi \int_1^4 (\sqrt{x})^2\,dx = \pi \int_1^4 x\,dx = \pi \left[\frac{x^2}{2}\right]_1^4 = \pi\left(\frac{16}{2} - \frac{1}{2}\right) = \frac{15\pi}{2}.$$""",
            },
            {
                "source_label": "Vận dụng cao · Chuyên đề 2 (Toán 12)",
                "prompt_markdown": r"Một ô tô đang chuyển động thẳng đều với vận tốc $20\text{ m/s}$ thì người lái phát hiện chướng ngại vật cách đầu xe $45\text{ m}$ và lập tức đạp phanh. Kể từ thời điểm đạp phanh ($t = 0$), ô tô chuyển động chậm dần đều với vận tốc $v(t) = 20 - 5t\text{ (m/s)}$. Tính quãng đường ô tô đi được từ lúc đạp phanh đến khi dừng hẳn và kết luận xe có va vào chướng ngại vật hay không.",
                "hint_markdown": r"Bước 1: Tìm thời điểm xe dừng hẳn bằng cách giải $v(t) = 0$. Bước 2: Tính quãng đường hãm phanh $s = \int_0^{t_0} v(t)\,dt$ rồi so sánh với khoảng cách $45\text{ m}$.",
                "solution_markdown": r"""- **Bước 1 — Tìm thời gian hãm phanh đến khi dừng hẳn:**
  Ô tô dừng hẳn khi vận tốc bằng $0$:
  $$v(t) = 0 \Leftrightarrow 20 - 5t = 0 \Leftrightarrow t = 4\text{ (giây)}.$$
- **Bước 2 — Tính quãng đường ô tô đi được trong $4$ giây hãm phanh:**
  Trên đoạn $[0; 4]$, ta có $v(t) \ge 0$, do đó quãng đường đi được là:
  $$s = \int_0^4 (20 - 5t)\,dt = \left[20t - \frac{5}{2}t^2\right]_0^4 = \left(20\cdot 4 - \frac{5}{2}\cdot 16\right) - 0 = 80 - 40 = 40\text{ (m)}.$$
- **Bước 3 — Kết luận:** Vì $40\text{ m} < 45\text{ m}$ nên ô tô dừng lại an toàn cách chướng ngại vật $5\text{ m}$ và **không xảy ra va chạm**.""",
            },
        ],
        "quiz": [
            _mc(
                r"Họ nguyên hàm của hàm số $f(x) = 4x^3 + 2x$ là:",
                [r"$x^4 + x^2 + C$", r"$12x^2 + 2 + C$", r"$x^4 + 2x^2 + C$", r"$4x^4 + x^2 + C$"],
                0,
                r"$\int (4x^3 + 2x)\,dx = x^4 + x^2 + C$.",
            ),
            _mc(
                r"Nguyên hàm của hàm số $f(x) = e^{2x}$ là:",
                [r"$2e^{2x} + C$", r"$\frac{1}{2}e^{2x} + C$", r"$e^{2x} + C$", r"$e^x + C$"],
                1,
                r"$\int e^{2x}\,dx = \frac{1}{2}e^{2x} + C$.",
            ),
            _mc(
                r"Biết $\int_0^2 f(x)\,dx = 5$ và $\int_2^5 f(x)\,dx = -2$. Giá trị $\int_0^5 f(x)\,dx$ bằng:",
                [r"$7$", r"$3$", r"$-7$", r"$-10$"],
                1,
                r"$\int_0^5 f(x)\,dx = \int_0^2 f(x)\,dx + \int_2^5 f(x)\,dx = 5 + (-2) = 3$.",
            ),
            _mc(
                r"Công thức thể tích khối tròn xoay tạo thành khi quay hình phẳng giới hạn bởi $y = f(x)$, $y = 0$, $x = a$, $x = b$ quanh trục $Ox$ là:",
                [
                    r"$\int_a^b f(x)\,dx$",
                    r"$\pi \int_a^b f(x)\,dx$",
                    r"$\int_a^b [f(x)]^2\,dx$",
                    r"$\pi \int_a^b [f(x)]^2\,dx$",
                ],
                3,
                r"Thể tích khối tròn xoay quay quanh $Ox$ là $V = \pi \int_a^b [f(x)]^2\,dx$.",
            ),
            _tf(
                r"Một ô tô đang chạy với vận tốc $10\text{ m/s}$ thì tăng tốc với vận tốc $v(t) = 10 + 2t\text{ (m/s)}$ trong $5$ giây. Xét các khẳng định sau:",
                [
                    r"Quãng đường ô tô đi được trong $5$ giây tăng tốc là $\int_0^5 (10 + 2t)\,dt$.",
                    r"Một nguyên hàm của $v(t)$ là $F(t) = 10t + t^2$.",
                    r"Quãng đường ô tô đi được trong $5$ giây đó bằng $75\text{ m}$.",
                    r"Vận tốc của ô tô ở thời điểm $t = 5$ giây là $25\text{ m/s}$.",
                ],
                [True, True, True, False],
                r"a) Đúng | b) Đúng | c) Đúng ($\left[10t + t^2\right]_0^5 = 75$) | d) Sai ($v(5) = 10 + 10 = 20\text{ m/s}$).",
            ),
            _sa(
                r"Tính tích phân $I = \int_1^3 (2x + 4)\,dx$.",
                ["16"],
                16,
                r"$I = \left[x^2 + 4x\right]_1^3 = (9 + 12) - (1 + 4) = 21 - 5 = 16$.",
            ),
            _sa(
                r"Tính diện tích hình phẳng giới hạn bởi đồ thị hàm số $y = 4 - x^2$ và trục hoành (làm tròn đến hàng phần mười).",
                ["10.7", "10,7"],
                10.7,
                r"$4 - x^2 = 0 \Leftrightarrow x = \pm 2$. $S = \int_{-2}^2 (4 - x^2)\,dx = \frac{32}{3} \approx 10{,}7$.",
                tolerance=0.05,
            ),
        ],
    },

    # =========================================================================
    # CHUYÊN ĐỀ 3: VECTƠ VÀ HỆ TRỤC TỌA ĐỘ TRONG KHÔNG GIAN Oxyz
    # =========================================================================
    {
        "id": "math-12-topic-3",
        "subject_id": "math",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương II: Vectơ và Hệ trục tọa độ trong không gian Oxyz",
        "title": "Vectơ, Quy tắc hình hộp & Biểu thức tọa độ trong không gian Oxyz",
        "summary": "Các phép toán vectơ trong không gian, tọa độ điểm, tọa độ trung điểm/trọng tâm, tích vô hướng và tích có hướng trong Oxyz.",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1203,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Thực hiện thành thạo các phép toán vectơ trong không gian (quy tắc hình hộp, tổng – hiệu, tích vô hướng, tích có hướng); xác định chính xác tọa độ điểm, vectơ, trung điểm, trọng tâm, hình chiếu và điểm đối xứng trong hệ trục $Oxyz$; ứng dụng phương pháp tọa độ hóa mô hình hóa các bài toán định vị và cân bằng lực thực tế.

![Sơ đồ hệ trục tọa độ không gian Oxyz và quy tắc hình hộp](/diagrams/math/math-12-topic-3.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** Hệ trục tọa độ Descartes vuông góc $Oxyz$ mở rộng mặt phẳng $Oxy$ thêm trục cao độ $Oz$ đôi một vuông góc với nhau, gắn với ba vectơ đơn vị $\vec{i} = (1; 0; 0)$, $\vec{j} = (0; 1; 0)$, $\vec{k} = (0; 0; 1)$. Mọi điểm $M$ trong không gian đều tương ứng duy nhất với bộ ba tọa độ $(x; y; z)$ thỏa $\overrightarrow{OM} = x\vec{i} + y\vec{j} + z\vec{k}$, giúp biến các bài toán hình học không gian phức tạp thành phép tính đại số chính xác tuyệt đối.

#### 2.1. Các quy tắc vectơ hình học trong không gian

**Quy tắc hình hộp (với hình hộp $ABCD.A'B'C'D'$):**
$$\overrightarrow{AB} + \overrightarrow{AD} + \overrightarrow{AA'} = \overrightarrow{AC'}$$

- **Tính chất trung điểm $I$ của $AB$:** Với mọi điểm $M$ bất kì, $\overrightarrow{MA} + \overrightarrow{MB} = 2\overrightarrow{MI}$.
- **Tính chất trọng tâm $G$ của tứ diện $ABCD$:** $\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} + \overrightarrow{GD} = \vec{0}$ và $\overrightarrow{MA} + \overrightarrow{MB} + \overrightarrow{MC} + \overrightarrow{MD} = 4\overrightarrow{MG}$.

#### 2.2. Biểu thức tọa độ các phép toán trong $Oxyz$

Cho $A(x_A; y_A; z_A)$, $B(x_B; y_B; z_B)$, $C(x_C; y_C; z_C)$ và $\vec{u} = (u_1; u_2; u_3)$, $\vec{v} = (v_1; v_2; v_3)$:

**Độ dài đoạn thẳng $AB$ trong không gian $Oxyz$:**
$$AB = \sqrt{(x_B - x_A)^2 + (y_B - y_A)^2 + (z_B - z_A)^2}$$

**Tích vô hướng và góc giữa hai vectơ khác $\vec{0}$:**
$$\cos(\vec{u}, \vec{v}) = \frac{u_1 v_1 + u_2 v_2 + u_3 v_3}{\sqrt{u_1^2 + u_2^2 + u_3^2}\cdot\sqrt{v_1^2 + v_2^2 + v_3^2}}$$

**Biểu thức tọa độ của tích có hướng $[\vec{u}, \vec{v}]$:**
$$[\vec{u}, \vec{v}] = \left(u_2 v_3 - u_3 v_2;\; u_3 v_1 - u_1 v_3;\; u_1 v_2 - u_2 v_1\right)$$

**Diện tích tam giác và thể tích tứ diện qua tích có hướng:**
$$S_{\triangle ABC} = \frac{1}{2}\lvert[\overrightarrow{AB}, \overrightarrow{AC}]\rvert,\qquad V_{ABCD} = \frac{1}{6}\lvert[\overrightarrow{AB}, \overrightarrow{AC}]\cdot\overrightarrow{AD}\rvert$$

| Phép toán / Đối tượng | Công thức tọa độ chuẩn | Lưu ý nhận dạng nhanh |
| :--- | :--- | :--- |
| Vectơ $\overrightarrow{AB}$ | $(x_B - x_A;\; y_B - y_A;\; z_B - z_A)$ | Luôn lấy tọa độ **điểm cuối trừ điểm đầu** |
| Trung điểm $M$ của $AB$ | $\left(\frac{x_A + x_B}{2};\; \frac{y_A + y_B}{2};\; \frac{z_A + z_B}{2}\right)$ | Trọng tâm $\triangle ABC$: trung bình cộng $3$ đỉnh |
| Tích vô hướng $\vec{u}\cdot\vec{v}$ | $u_1 v_1 + u_2 v_2 + u_3 v_3$ | $\vec{u} \perp \vec{v} \Leftrightarrow u_1 v_1 + u_2 v_2 + u_3 v_3 = 0$ |
| Cùng phương $\vec{u} = k\vec{v}$ | $\frac{u_1}{v_1} = \frac{u_2}{v_2} = \frac{u_3}{v_3} = k$ (khi $v_i \neq 0$) | Hoặc kiểm tra nhanh $[\vec{u}, \vec{v}] = \vec{0}$ |
| Hình chiếu của $M(a; b; c)$ | Lên $(Oxy)$: $(a; b; 0)$; lên $Ox$: $(a; 0; 0)$ | **Thiếu chữ nào thì tọa độ đó bằng $0$** |
| Đối xứng của $M(a; b; c)$ | Qua $(Oxy)$: $(a; b; -c)$; qua $Ox$: $(a; -b; -c)$ | **Thiếu chữ nào thì đổi dấu tọa độ đó** |

> **[Công thức trọng tâm]**
> • **Tính chất vàng của tích có hướng:** Vectơ $\vec{w} = [\vec{u}, \vec{v}]$ luôn vuông góc đồng thời với cả $\vec{u}$ và $\vec{v}$ ($\vec{w}\cdot\vec{u} = \vec{w}\cdot\vec{v} = 0$), đồng thời có độ dài $\lvert[\vec{u}, \vec{v}]\rvert = \lvert\vec{u}\rvert\cdot\lvert\vec{v}\rvert\sin(\vec{u}, \vec{v})$ bằng đúng diện tích hình bình hành dựng trên hai cạnh $\vec{u}, \vec{v}$.
> • **Điều kiện đồng phẳng:** Ba vectơ $\vec{u}, \vec{v}, \vec{w}$ đồng phẳng $\Leftrightarrow [\vec{u}, \vec{v}]\cdot\vec{w} = 0$.
> • **Đỉnh thứ tư của hình bình hành $ABCD$:** $ABCD$ là hình bình hành $\Leftrightarrow \overrightarrow{AB} = \overrightarrow{DC} \Leftrightarrow D = A + C - B$.

### 3. Phân dạng toán & Quy trình giải chi tiết

1. **Dạng 1: Tọa độ điểm, hình chiếu, đối xứng và đẳng thức vectơ.**
   - *Bước 1:* Áp dụng trực tiếp quy tắc thiếu thành phần nào cho bằng $0$ (hình chiếu) hoặc đổi dấu (đối xứng).
   - *Bước 2:* Với bài toán tìm điểm $M$ thỏa $a\overrightarrow{MA} + b\overrightarrow{MB} + c\overrightarrow{MC} = \vec{0}$ ($a + b + c \neq 0$), dùng công thức tâm tỉ cự $x_M = \frac{ax_A + bx_B + cx_C}{a + b + c}$ (tương tự cho $y_M, z_M$).
2. **Dạng 2: Tích vô hướng, vuông góc và góc trong tam giác.**
   - *Bước 1:* Tính hai vectơ xuất phát từ cùng một đỉnh (ví dụ góc $\widehat{A}$ dùng $\overrightarrow{AB}$ và $\overrightarrow{AC}$).
   - *Bước 2:* Thay vào $\cos\widehat{A} = \frac{\overrightarrow{AB}\cdot\overrightarrow{AC}}{AB\cdot AC}$; nếu cần tìm $M \in Ox$ thì tham số hóa $M(x; 0; 0)$ rồi lập phương trình theo $x$.
3. **Dạng 3: Ứng dụng tích có hướng (thẳng hàng, đồng phẳng, diện tích, thể tích).**
   - *Bước 1:* Tính $\overrightarrow{AB}, \overrightarrow{AC}$ và tích có hướng $[\overrightarrow{AB}, \overrightarrow{AC}]$.
   - *Bước 2:* Kiểm tra thẳng hàng ($[\overrightarrow{AB}, \overrightarrow{AC}] = \vec{0}$), tính diện tích $S_{\triangle ABC} = \frac{1}{2}\lvert[\overrightarrow{AB}, \overrightarrow{AC}]\rvert$, hoặc nhân vô hướng thêm $\overrightarrow{AD}$ để xét đồng phẳng và tính $V_{ABCD}$.
4. **Dạng 4: Mô hình hóa bài toán vị trí và hợp lực không gian $Oxyz$.**
   - *Bước 1:* Gắn hệ trục $Oxyz$ vào góc phòng, mặt đất $(Oxy)$ hoặc trạm radar tại $O(0; 0; 0)$.
   - *Bước 2:* Chuyển dữ kiện thực tế (độ cao, hướng bay, lực căng dây cáp cân bằng $\vec{F}_1 + \vec{F}_2 + \vec{F}_3 + \vec{P} = \vec{0}$) thành phương trình tọa độ rồi giải.

> **[Ví dụ minh họa]** Trong không gian $Oxyz$, cho ba điểm $A(1; 0; 2)$, $B(3; 1; 2)$ và $C(1; 2; 4)$. Tính tích có hướng $[\overrightarrow{AB}, \overrightarrow{AC}]$ và diện tích $\triangle ABC$.
> • **Bước 1:** Ta có $\overrightarrow{AB} = (2; 1; 0)$ và $\overrightarrow{AC} = (0; 2; 2)$.
> • **Bước 2:** Tính từng thành phần: $[\overrightarrow{AB}, \overrightarrow{AC}] = (1\cdot 2 - 0\cdot 2;\; 0\cdot 0 - 2\cdot 2;\; 2\cdot 2 - 1\cdot 0) = (2; -4; 4)$. Kiểm tra nhanh: $(2; -4; 4)\cdot(2; 1; 0) = 0$ và $(2; -4; 4)\cdot(0; 2; 2) = 0$ (chính xác!).
> • **Bước 3:** Diện tích $S_{\triangle ABC} = \frac{1}{2}\sqrt{2^2 + (-4)^2 + 4^2} = \frac{1}{2}\sqrt{36} = 3$.

### 4. Mẹo giải nhanh, Bẫy đề thi & Ứng dụng thực tế

> **[Mẹo giải nhanh]**
> • **Bấm máy tính kiểm tra tích có hướng trong $10$ giây:** Trên CASIO fx-580VN X, vào `MENU 5` (Vector), tạo `VctA` và `VctB` kích thước $3$, sau đó bấm `OPTN 3 × OPTN 4` cho ngay tọa độ $[\vec{u}, \vec{v}]$ và `Abs(...)` cho độ dài, tránh tuyệt đối sai dấu ở thành phần thứ hai!
> • **Kiểm tra chéo bằng tích vô hướng:** Khi tính tay $[\vec{u}, \vec{v}]$, luôn nhẩm nhanh xem kết quả có vuông góc với $\vec{u}$ và $\vec{v}$ hay không; chỉ mất $3$ giây để phát hiện ngay lỗi dấu.
> • **Ghi nhớ bộ số Pytago không gian đẹp:** $(1; 2; 2) \to 3$, $(2; 3; 6) \to 7$, $(1; 4; 8) \to 9$, $(2; 6; 9) \to 11$ giúp tính nhanh độ dài vectơ không cần bấm máy.

> **[Bẫy & Sai lầm thường gặp]**
> • **Bẫy 1 — Ngược thứ tự khi tính $\overrightarrow{AB}$:** Lấy tọa độ $A$ trừ tọa độ $B$ thay vì **cuối trừ đầu** ($B - A$) làm đảo dấu toàn bộ vectơ.
> • **Bẫy 2 — Quên đổi dấu tọa độ giữa của tích có hướng:** Thành phần tung độ của $[\vec{u}, \vec{v}]$ là $u_3 v_1 - u_1 v_3$ (ngược chiều với $u_1 v_3 - u_3 v_1$); quên đổi dấu là lỗi phổ biến nhất chương $Oxyz$.
> • **Bẫy 3 — Đọc nhầm thứ tự đỉnh hình bình hành:** Hình bình hành $ABCD$ có hai đường chéo là $AC$ và $BD$ nên $A + C = B + D \Rightarrow D = A + C - B$, khác hoàn toàn với hình bình hành $ABDC$ ($D = B + C - A$).
> • **Bẫy 4 — Thêm trị tuyệt đối khi tính góc giữa hai vectơ:** Công thức $\cos(\vec{u}, \vec{v}) = \frac{\vec{u}\cdot\vec{v}}{\lvert\vec{u}\rvert\lvert\vec{v}\rvert}$ **không có** trị tuyệt đối ở tử số vì góc giữa hai vectơ có thể là góc tù ($0^\circ \le (\vec{u}, \vec{v}) \le 180^\circ$).

> **[Ứng dụng thực tế]** Hệ tọa độ $Oxyz$ và phép toán vectơ là trái tim của hệ thống điều hướng không lưu và flycam (biểu diễn vị trí, quỹ đạo bay, góc nâng), tính toán lực căng ba dây cáp treo kết cấu cầu hoặc cần cẩu tháp trong kỹ thuật xây dựng, cũng như tính pháp tuyến bề mặt và đổ bóng ánh sáng trong đồ họa máy tính 3D.""",
        "exercises": [
            {
                "source_label": "Ví dụ minh họa · Cơ bản · Chuyên đề 3 (Toán 12)",
                "prompt_markdown": r"Trong không gian $Oxyz$, cho $A(1; 2; -1)$ và $B(3; 0; 2)$. Tìm tọa độ $\overrightarrow{AB}$, độ dài đoạn thẳng $AB$ và tọa độ trung điểm $M$ của $AB$.",
                "hint_markdown": r"Kiểm tra lại bằng cách lấy $2M - A = (4 - 1;\; 2 - 2;\; 1 - (-1)) = (3; 0; 2) = B$.",
                "solution_markdown": r"""- $\overrightarrow{AB} = (3 - 1;\; 0 - 2;\; 2 - (-1)) = (2; -2; 3)$.
- Độ dài $AB = \sqrt{2^2 + (-2)^2 + 3^2} = \sqrt{17}$.
- Trung điểm $M\left(\frac{1 + 3}{2};\; \frac{2 + 0}{2};\; \frac{-1 + 2}{2}\right) = (2;\; 1;\; 0{,}5)$.""",
            },
            {
                "source_label": "Vận dụng · Chuyên đề 3 (Toán 12)",
                "prompt_markdown": r"Trong không gian $Oxyz$, cho ba điểm $A(1; -1; 2)$, $B(3; 1; 0)$ và $C(2; 0; 3)$. a) Tìm tọa độ điểm $D$ sao cho tứ giác $ABCD$ là hình bình hành. b) Tính diện tích tam giác $ABC$.",
                "hint_markdown": r"Với hình bình hành $ABCD$, dùng đẳng thức $\overrightarrow{AB} = \overrightarrow{DC}$ (hay $D = A + C - B$). Với diện tích tam giác, tính tích có hướng $[\overrightarrow{AB}, \overrightarrow{AC}]$ rồi lấy một nửa độ dài của nó.",
                "solution_markdown": r"""- **a) Tìm tọa độ đỉnh $D$:**
  Ta có $\overrightarrow{AB} = (2; 2; -2)$. Gọi $D(x_D; y_D; z_D)$, khi đó $\overrightarrow{DC} = (2 - x_D;\; -y_D;\; 3 - z_D)$.
  Vì $ABCD$ là hình bình hành nên $\overrightarrow{AB} = \overrightarrow{DC}$:
  $$2 - x_D = 2 \Rightarrow x_D = 0;\quad -y_D = 2 \Rightarrow y_D = -2;\quad 3 - z_D = -2 \Rightarrow z_D = 5.$$
  Vậy $D(0; -2; 5)$. (Kiểm tra nhanh: $A + C = (3; -1; 5) = B + D$.)
- **b) Tính diện tích $\triangle ABC$:**
  Ta có $\overrightarrow{AB} = (2; 2; -2)$ và $\overrightarrow{AC} = (1; 1; 1)$.
  $$[\overrightarrow{AB}, \overrightarrow{AC}] = \left(2\cdot 1 - (-2)\cdot 1;\; (-2)\cdot 1 - 2\cdot 1;\; 2\cdot 1 - 2\cdot 1\right) = (4; -4; 0).$$
  Suy ra $S_{\triangle ABC} = \frac{1}{2}\lvert[\overrightarrow{AB}, \overrightarrow{AC}]\rvert = \frac{1}{2}\sqrt{4^2 + (-4)^2 + 0^2} = \frac{1}{2}\cdot 4\sqrt{2} = 2\sqrt{2}$.""",
            },
            {
                "source_label": "Vận dụng cao · Chuyên đề 3 (Toán 12)",
                "prompt_markdown": r"Một trạm điều khiển đặt tại gốc tọa độ $O(0; 0; 0)$ (đơn vị: km), mặt đất là mặt phẳng $(Oxy)$. Một chiếc flycam xuất phát từ điểm $A(1; 2; 0)$ bay thẳng đều với vectơ vận tốc $\vec{v} = (2; -1; 2)$ (km/phút). a) Xác định tọa độ của flycam sau $3$ phút bay và khoảng cách từ nó đến trạm $O$ lúc đó. b) Tính góc nâng $\alpha$ tạo bởi hướng bay $\vec{v}$ và mặt đất $(Oxy)$ (làm tròn đến hàng đơn vị của độ).",
                "hint_markdown": r"Sau $t$ phút, tọa độ vị trí thỏa $\overrightarrow{OM(t)} = \overrightarrow{OA} + t\vec{v}$. Góc nâng giữa vectơ $\vec{v}$ và mặt phẳng $(Oxy)$ thỏa $\sin\alpha = \frac{\lvert\vec{v}\cdot\vec{k}\rvert}{\lvert\vec{v}\rvert\cdot\lvert\vec{k}\rvert}$ với $\vec{k} = (0; 0; 1)$.",
                "solution_markdown": r"""- **a) Tọa độ và khoảng cách sau $3$ phút:**
  Tại thời điểm $t = 3$ phút, vị trí $M$ của flycam thỏa mãn:
  $$\overrightarrow{OM} = \overrightarrow{OA} + 3\vec{v} = (1; 2; 0) + 3(2; -1; 2) = (7; -1; 6).$$
  Vậy tọa độ của flycam là $M(7; -1; 6)$. Khoảng cách từ flycam đến trạm $O$ là:
  $$OM = \sqrt{7^2 + (-1)^2 + 6^2} = \sqrt{49 + 1 + 36} = \sqrt{86} \approx 9{,}27\text{ (km)}.$$
- **b) Góc nâng $\alpha$ so với mặt đất $(Oxy)$:**
  Mặt đất $(Oxy)$ có vectơ pháp tuyến đơn vị $\vec{k} = (0; 0; 1)$. Độ dài $\lvert\vec{v}\rvert = \sqrt{2^2 + (-1)^2 + 2^2} = 3$.
  Ta có:
  $$\sin\alpha = \frac{\lvert\vec{v}\cdot\vec{k}\rvert}{\lvert\vec{v}\rvert\cdot\lvert\vec{k}\rvert} = \frac{\lvert 2\cdot 0 + (-1)\cdot 0 + 2\cdot 1\rvert}{3\cdot 1} = \frac{2}{3} \Rightarrow \alpha \approx 41{,}81^\circ \approx 42^\circ.$$""",
            },
        ],
        "quiz": [
            _mc(
                r"Hình chiếu vuông góc của điểm $M(3; -2; 5)$ lên mặt phẳng $(Oxy)$ là:",
                [r"$(3; -2; 0)$", r"$(0; 0; 5)$", r"$(3; 0; 5)$", r"$(0; -2; 5)$"],
                0,
                r"Chiếu lên $(Oxy)$ giữ nguyên $x, y$ và cho $z = 0 \Rightarrow (3; -2; 0)$.",
            ),
            _mc(
                r"Cho $\vec{a} = (1; 2; -3)$ và $\vec{b} = (-2; 0; 4)$. Tọa độ của $\vec{a} + \vec{b}$ là:",
                [r"$(-1; 2; 1)$", r"$(3; 2; -7)$", r"$(-1; 2; -7)$", r"$(-2; 0; -12)$"],
                0,
                r"$\vec{a} + \vec{b} = (1 - 2;\; 2 + 0;\; -3 + 4) = (-1; 2; 1)$.",
            ),
            _mc(
                r"Độ dài của vectơ $\vec{u} = (2; -3; 6)$ bằng:",
                [r"$5$", r"$7$", r"$11$", r"$\sqrt{11}$"],
                1,
                r"$|\vec{u}| = \sqrt{2^2 + (-3)^2 + 6^2} = \sqrt{4 + 9 + 36} = \sqrt{49} = 7$.",
            ),
            _mc(
                r"Hai vectơ $\vec{u} = (1; m; 2)$ và $\vec{v} = (4; -2; 1)$ vuông góc với nhau khi $m$ bằng:",
                [r"$2$", r"$3$", r"$-3$", r"$1$"],
                1,
                r"$\vec{u} \cdot \vec{v} = 4 - 2m + 2 = 0 \Rightarrow m = 3$.",
            ),
            _tf(
                r"Trong không gian $Oxyz$, cho ba điểm $A(1; 0; 2)$, $B(3; 2; 0)$ và $C(-1; 4; 4)$. Xét các khẳng định sau:",
                [
                    r"Tọa độ $\overrightarrow{AB} = (2; 2; -2)$.",
                    r"Tọa độ trung điểm của $AB$ là $I(2; 1; 1)$.",
                    r"Ba điểm $A, B, C$ thẳng hàng.",
                    r"Độ dài đoạn thẳng $AB$ bằng $2\sqrt{3}$.",
                ],
                [True, True, False, True],
                r"a) Đúng | b) Đúng | c) Sai ($\overrightarrow{AC} = (-2; 4; 2)$ không cùng phương $\overrightarrow{AB}$) | d) Đúng ($\sqrt{12} = 2\sqrt{3}$).",
            ),
            _sa(
                r"Cho $\vec{u} = (2; -1; 3)$ và $\vec{v} = (1; 4; -2)$. Tính tích vô hướng $\vec{u} \cdot \vec{v}$.",
                ["-8"],
                -8,
                r"$\vec{u} \cdot \vec{v} = 2 \cdot 1 + (-1) \cdot 4 + 3 \cdot (-2) = 2 - 4 - 6 = -8$.",
            ),
            _sa(
                r"Cho $\triangle ABC$ có $A(1; 2; 3)$, $B(2; 5; 0)$, $C(3; -1; 6)$. Gọi $G(x_G; y_G; z_G)$ là trọng tâm $\triangle ABC$. Tính $x_G + y_G + z_G$.",
                ["7"],
                7,
                r"$G\left(\frac{1+2+3}{3};\; \frac{2+5-1}{3};\; \frac{3+0+6}{3}\right) = (2; 2; 3) \Rightarrow x_G + y_G + z_G = 2 + 2 + 3 = 7$.",
            ),
        ],
    },

    # =========================================================================
    # CHUYÊN ĐỀ 4: PHƯƠNG PHÁP TỌA ĐỘ TRONG KHÔNG GIAN
    # =========================================================================
    {
        "id": "math-12-topic-4",
        "subject_id": "math",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương V: Phương pháp tọa độ trong không gian",
        "title": "Phương trình Mặt phẳng, Đường thẳng & Mặt cầu trong Oxyz",
        "summary": "Lập phương trình tổng quát mặt phẳng, phương trình tham số & chính tắc đường thẳng, phương trình mặt cầu, góc và khoảng cách trong Oxyz.",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1204,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Lập thành thạo phương trình tổng quát và đoạn chắn của mặt phẳng, phương trình tham số và chính tắc của đường thẳng, phương trình mặt cầu trong không gian $Oxyz$; xét chuẩn xác vị trí tương đối, tìm hình chiếu vuông góc – điểm đối xứng, tính góc và khoảng cách để giải quyết trọn vẹn nhóm câu hỏi $Oxyz$ trong đề thi Tốt nghiệp THPT.

![Sơ đồ mặt phẳng với vectơ pháp tuyến, khoảng cách và giao tuyến mặt cầu trong Oxyz](/diagrams/math/math-12-topic-4.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** Cả ba đối tượng cốt lõi của hình học tọa độ không gian $Oxyz$ đều xuất phát từ một điều kiện vectơ sơ cấp: **mặt phẳng** $(P)$ là tập hợp các điểm $M$ sao cho $\overrightarrow{M_0 M} \perp \vec{n}$ (cho phương trình bậc nhất $Ax + By + Cz + D = 0$); **đường thẳng** $d$ là quỹ tích điểm $M$ có $\overrightarrow{M_0 M} = t\vec{u}$ (trượt theo hướng chỉ phương $\vec{u}$); **mặt cầu** $(S)$ là tập hợp điểm $M$ cách đều tâm $I$ đúng một khoảng $R$ ($IM^2 = R^2$).

#### 2.1. Phương trình Mặt phẳng, Đường thẳng và Mặt cầu

**Phương trình tổng quát mặt phẳng $(P)$ qua $M_0$, VTPT $\vec{n}$:**
$$A(x - x_0) + B(y - y_0) + C(z - z_0) = 0 \Leftrightarrow Ax + By + Cz + D = 0$$

**Phương trình mặt phẳng theo đoạn chắn cắt ba trục $Ox, Oy, Oz$:**
$$\frac{x}{a} + \frac{y}{b} + \frac{z}{c} = 1 \qquad (abc \neq 0)$$

**Phương trình chính tắc đường thẳng $d$ qua $M_0$, VTCP $\vec{u}$:**
$$\frac{x - x_0}{a} = \frac{y - y_0}{b} = \frac{z - z_0}{c} \qquad (abc \neq 0)$$

**Phương trình mặt cầu $(S)$ tâm $I(a; b; c)$, bán kính $R$:**
$$(x - a)^2 + (y - b)^2 + (z - c)^2 = R^2$$

**Khoảng cách từ điểm $M(x_0; y_0; z_0)$ đến mặt phẳng $(P)$:**
$$d\big(M, (P)\big) = \frac{\lvert Ax_0 + By_0 + Cz_0 + D\rvert}{\sqrt{A^2 + B^2 + C^2}}$$

**Góc ($0^\circ \le \varphi \le 90^\circ$) giữa đường thẳng và mặt phẳng:**
$$\cos\varphi_{d_1, d_2} = \frac{\lvert\vec{u}_1\cdot\vec{u}_2\rvert}{\lvert\vec{u}_1\rvert\lvert\vec{u}_2\rvert},\quad \cos\varphi_{P, Q} = \frac{\lvert\vec{n}_1\cdot\vec{n}_2\rvert}{\lvert\vec{n}_1\rvert\lvert\vec{n}_2\rvert},\quad \sin\varphi_{d, P} = \frac{\lvert\vec{u}\cdot\vec{n}\rvert}{\lvert\vec{u}\rvert\lvert\vec{n}\rvert}$$

#### 2.2. Bảng tổng hợp vị trí tương đối, khoảng cách & giao tuyến

| Đối tượng / Quan hệ | Công thức & Điều kiện chuẩn trong $Oxyz$ | Ghi chú quan trọng |
| :--- | :--- | :--- |
| Đường thẳng tham số $d$ | $x = x_0 + at;\; y = y_0 + bt;\; z = z_0 + ct$ ($t \in \mathbb{R}$) | Luôn dùng dạng tham số khi tìm giao điểm hoặc hình chiếu |
| Mặt cầu dạng khai triển | $x^2 + y^2 + z^2 - 2ax - 2by - 2cz + d = 0$ | Điều kiện: $a^2 + b^2 + c^2 - d > 0$; $R = \sqrt{a^2 + b^2 + c^2 - d}$ |
| Mặt phẳng $(P)$ và mặt cầu $(S)$ | $d = d\big(I, (P)\big)$: $d > R$ (không cắt), $d = R$ (tiếp xúc), $d < R$ (cắt) | Đường tròn giao tuyến có bán kính $r = \sqrt{R^2 - d^2}$ |
| Đường thẳng $d$ và mặt cầu $(S)$ | $d = d(I, d)$: cắt tại $A, B$ khi $d < R$ | Độ dài dây cung cắt $AB = 2\sqrt{R^2 - d^2}$ |
| Khoảng cách điểm đến đường thẳng | $d(M, d) = \frac{\lvert[\overrightarrow{M_0 M}, \vec{u}]\rvert}{\lvert\vec{u}\rvert}$ | Hai đt chéo nhau: $d(d_1, d_2) = \frac{\lvert[\vec{u}_1, \vec{u}_2]\cdot\overrightarrow{M_1 M_2}\rvert}{\lvert[\vec{u}_1, \vec{u}_2]\rvert}$ |
| Hai mặt phẳng song song $(P) \parallel (Q)$ | Cùng $(A; B; C)$, $D_1 \neq D_2 \Rightarrow d\big((P), (Q)\big) = \frac{\lvert D_1 - D_2\rvert}{\sqrt{A^2 + B^2 + C^2}}$ | Phải chuẩn hóa cùng bộ hệ số $(A; B; C)$ trước khi trừ $D$ |

> **[Công thức trọng tâm]** Bộ quy tắc dựng nhanh vectơ pháp tuyến (VTPT) và vectơ chỉ phương (VTCP):
> • Mặt phẳng $(P)$ chứa hoặc song song với hai đường thẳng không cùng phương có VTCP $\vec{u}_1, \vec{u}_2 \Rightarrow$ chọn VTPT $\vec{n}_P = [\vec{u}_1, \vec{u}_2]$.
> • Đường thẳng $d$ là giao tuyến của hai mặt phẳng $(P), (Q)$ hoặc đồng thời song song với $(P), (Q) \Rightarrow$ chọn VTCP $\vec{u}_d = [\vec{n}_P, \vec{n}_Q]$.
> • Mặt phẳng $(P)$ đi qua $A, B$ và vuông góc với $(Q) \Rightarrow$ chọn VTPT $\vec{n}_P = [\overrightarrow{AB}, \vec{n}_Q]$.
> • Đường thẳng $d$ đi qua $A$ và vuông góc với hai đường thẳng chéo nhau $d_1, d_2 \Rightarrow$ chọn VTCP $\vec{u}_d = [\vec{u}_1, \vec{u}_2]$.

### 3. Phân dạng toán & Quy trình giải chi tiết

1. **Dạng 1: Lập phương trình mặt phẳng, đường thẳng và mặt cầu.**
   - *Bước 1:* Xác định $1$ điểm đi qua và $1$ vectơ đặc trưng (VTPT cho mặt phẳng, VTCP cho đường thẳng); nếu thiếu vectơ trực tiếp, dùng tích có hướng của hai vectơ chỉ phương/pháp tuyến liên quan.
   - *Bước 2:* Với mặt cầu: xác định tâm $I(a; b; c)$ và bán kính $R$ (ví dụ đường kính $AB \Rightarrow I$ là trung điểm $AB$, $R = \frac{AB}{2}$; tiếp xúc $(P) \Rightarrow R = d\big(I, (P)\big)$).
2. **Dạng 2: Tìm giao điểm, hình chiếu vuông góc và điểm đối xứng.**
   - *Bước 1:* Viết phương trình tham số của đường thẳng cần tìm giao điểm (ví dụ đường thẳng qua $M$ vuông góc $(P)$ nhận $\vec{n}_P$ làm VTCP).
   - *Bước 2:* Tham số hóa tọa độ điểm $H(x_0 + at;\; y_0 + bt;\; z_0 + ct)$, thay vào phương trình mặt phẳng $(P)$ (hoặc điều kiện vuông góc $\overrightarrow{MH}\cdot\vec{u}_d = 0$) để giải ra $t$.
   - *Bước 3:* Suy ra tọa độ hình chiếu $H$, và nếu cần điểm đối xứng $M'$ thì lấy $M' = 2H - M$.
3. **Dạng 3: Xét vị trí tương đối của mặt cầu với mặt phẳng / đường thẳng.**
   - *Bước 1:* Đọc tâm $I$ và bán kính $R$ của $(S)$, tính khoảng cách $d$ từ $I$ đến $(P)$ hoặc đến $d$.
   - *Bước 2:* Áp dụng hệ thức Pytago $R^2 = d^2 + r^2$ (với đường tròn giao tuyến bán kính $r$) hoặc $R^2 = d^2 + \left(\frac{AB}{2}\right)^2$ (với dây cung $AB$).
4. **Dạng 4: Tính góc, khoảng cách và mô hình hóa bài toán thực tế $Oxyz$.**
   - *Bước 1:* Chuyển mô tả thực tế (trạm radar vùng phủ sóng hình cầu, đường bay thẳng, mặt phẳng mái nhà/sườn dốc) sang phương trình chuẩn trong $Oxyz$.
   - *Bước 2:* Áp dụng đúng công thức góc ($\cos$ hay $\sin$) và khoảng cách, đối chiếu đơn vị đo (mét/km).

> **[Ví dụ minh họa]** Tìm tọa độ hình chiếu vuông góc $H$ của điểm $M(2; -1; 3)$ lên mặt phẳng $(P): x - 2y + 2z - 1 = 0$.
> • **Bước 1:** Đường thẳng $d$ qua $M(2; -1; 3)$ và vuông góc với $(P)$ nhận $\vec{n}_P = (1; -2; 2)$ làm VTCP nên có dạng tham số $x = 2 + t,\; y = -1 - 2t,\; z = 3 + 2t$.
> • **Bước 2:** Điểm $H = d \cap (P)$ có dạng $H(2 + t;\; -1 - 2t;\; 3 + 2t)$. Thay vào $(P)$: $(2 + t) - 2(-1 - 2t) + 2(3 + 2t) - 1 = 0 \Leftrightarrow 9t + 9 = 0 \Leftrightarrow t = -1$.
> • **Bước 3:** Vậy $H(1; 1; 1)$. (Kiểm tra nhanh: $MH = \sqrt{(-1)^2 + 2^2 + (-2)^2} = 3$, khớp đúng công thức $d\big(M, (P)\big) = \frac{\lvert 2 + 2 + 6 - 1\rvert}{3} = 3$!)

### 4. Mẹo giải nhanh, Bẫy đề thi & Ứng dụng thực tế

> **[Mẹo giải nhanh]**
> • **Công thức 1 dòng tìm hình chiếu & điểm đối xứng qua mặt phẳng:** Với $M(x_0; y_0; z_0)$ và $(P): Ax + By + Cz + D = 0$, tính ngay $t = -\frac{Ax_0 + By_0 + Cz_0 + D}{A^2 + B^2 + C^2}$, suy ra hình chiếu $H = (x_0 + At;\; y_0 + Bt;\; z_0 + Ct)$ và đối xứng $M' = (x_0 + 2At;\; y_0 + 2Bt;\; z_0 + 2Ct)$.
> • **Đọc tâm mặt cầu khai triển siêu nhanh:** Chia hệ số của $x, y, z$ cho $-2$ (ví dụ $x^2 + y^2 + z^2 - 4x + 2y - 6z + 5 = 0 \Rightarrow I(2; -1; 3)$, $R = \sqrt{4 + 1 + 9 - 5} = 3$).
> • **Loại nhanh phương án trắc nghiệm:** Thay trực tiếp tọa độ $1$ điểm đã biết vào $4$ phương trình ở đáp án và đối chiếu tỉ lệ tọa độ VTPT/VTCP giúp khoanh đúng trong dưới $15$ giây.

> **[Bẫy & Sai lầm thường gặp]**
> • **Bẫy 1 — Dùng nhầm $\cos\varphi$ cho góc giữa đường thẳng và mặt phẳng:** Vì $\vec{n}_P$ *vuông góc* với $(P)$, góc giữa $\vec{u}_d$ và $\vec{n}_P$ phụ với góc $\varphi$ cần tìm, nên bắt buộc phải dùng **$\sin\varphi = \frac{\lvert\vec{u}\cdot\vec{n}\rvert}{\lvert\vec{u}\rvert\lvert\vec{n}\rvert}$**.
> • **Bẫy 2 — Thiếu dấu trị tuyệt đối ở công thức góc:** Góc giữa hai đường thẳng hay hai mặt phẳng luôn thuộc $[0^\circ; 90^\circ]$, thiếu dấu $\lvert\cdot\rvert$ ở tử số sẽ ra góc tù sai bản chất.
> • **Bẫy 3 — Đọc nhầm dấu tâm hoặc quên khai căn bán kính mặt cầu:** Từ $(x - 2)^2 + (y + 1)^2 + z^2 = 9$, tâm là $I(2; -1; 0)$ (đổi dấu trong ngoặc!) và bán kính là $R = \sqrt{9} = 3$ (không phải $9$).
> • **Bẫy 4 — Quên đồng bộ $(A; B; C)$ khi tính khoảng cách hai mặt phẳng song song:** Với $x + 2y - 2z + 1 = 0$ và $2x + 4y - 4z + 5 = 0$, phải viết lại mặt phẳng thứ hai thành $x + 2y - 2z + 2{,}5 = 0$ rồi mới áp dụng $\frac{\lvert 1 - 2{,}5\rvert}{\sqrt{1 + 4 + 4}} = 0{,}5$.

> **[Ứng dụng thực tế]** Phương pháp tọa độ $Oxyz$ được dùng trực tiếp trong hệ thống radar phòng không và trạm phát sóng 5G (tính giao tuyến và quãng đường máy bay đi qua vùng phủ sóng hình cầu), thiết kế góc nghiêng tối ưu cho giàn pin năng lượng mặt trời so với phương tia nắng, và phát hiện va chạm (ray–sphere / ray–plane intersection) trong robot tự hành và đồ họa 3D.""",
        "exercises": [
            {
                "source_label": "Ví dụ minh họa · Cơ bản · Chuyên đề 4 (Toán 12)",
                "prompt_markdown": r"Lập phương trình mặt phẳng $(P)$ đi qua $M(1; -1; 2)$ và có vectơ pháp tuyến $\vec{n} = (2; 1; -2)$. Tính khoảng cách từ $A(3; 2; 1)$ đến $(P)$.",
                "hint_markdown": r"Bộ ba $(2; 1; -2)$ có độ dài $\sqrt{4 + 1 + 4} = 3$ là bộ số Pytago trong không gian rất hay gặp.",
                "solution_markdown": r"""- Phương trình $(P)$: $2(x - 1) + 1(y + 1) - 2(z - 2) = 0 \Leftrightarrow 2x + y - 2z + 3 = 0$.
- Khoảng cách từ $A(3; 2; 1)$ đến $(P)$:
$$d(A, (P)) = \frac{|2 \cdot 3 + 2 - 2 \cdot 1 + 3|}{\sqrt{2^2 + 1^2 + (-2)^2}} = \frac{9}{3} = 3.$$""",
            },
            {
                "source_label": "Vận dụng · Chuyên đề 4 (Toán 12)",
                "prompt_markdown": r"Trong không gian $Oxyz$, cho điểm $A(4; 0; 4)$ và đường thẳng $d: \frac{x - 1}{2} = \frac{y + 1}{-1} = \frac{z - 2}{2}$. a) Viết phương trình mặt phẳng $(P)$ đi qua $A$ và vuông góc với $d$. b) Tìm tọa độ hình chiếu vuông góc $H$ của $A$ lên đường thẳng $d$ và tính khoảng cách $d(A, d)$.",
                "hint_markdown": r"Mặt phẳng $(P) \perp d$ nhận ngay VTCP $\vec{u}_d = (2; -1; 2)$ làm VTPT. Hình chiếu $H$ chính là giao điểm của $d$ và $(P)$ — chuyển $d$ về dạng tham số rồi thay vào phương trình $(P)$.",
                "solution_markdown": r"""- **a) Phương trình mặt phẳng $(P)$:**
  Đường thẳng $d$ có VTCP $\vec{u}_d = (2; -1; 2)$. Vì $(P) \perp d$ nên $(P)$ nhận $\vec{n}_P = (2; -1; 2)$ làm VTPT và đi qua $A(4; 0; 4)$:
  $$2(x - 4) - 1(y - 0) + 2(z - 4) = 0 \Leftrightarrow 2x - y + 2z - 16 = 0.$$
- **b) Tìm hình chiếu $H$ và khoảng cách $d(A, d)$:**
  Chuyển $d$ về dạng tham số: $x = 1 + 2t,\; y = -1 - t,\; z = 2 + 2t$ ($t \in \mathbb{R}$).
  Vì $H = d \cap (P)$, thay tọa độ $H(1 + 2t;\; -1 - t;\; 2 + 2t)$ vào $(P)$:
  $$2(1 + 2t) - (-1 - t) + 2(2 + 2t) - 16 = 0 \Leftrightarrow 9t - 9 = 0 \Leftrightarrow t = 1.$$
  Suy ra $H(3; -2; 4)$ và khoảng cách:
  $$d(A, d) = AH = \sqrt{(3 - 4)^2 + (-2 - 0)^2 + (4 - 4)^2} = \sqrt{1 + 4 + 0} = \sqrt{5}.$$""",
            },
            {
                "source_label": "Vận dụng cao · Chuyên đề 4 (Toán 12)",
                "prompt_markdown": r"Trong không gian $Oxyz$ (đơn vị: km), một trạm radar đặt tại điểm $I(1; 2; 0)$ có phạm vi theo dõi là khối cầu bán kính $R = 5\text{ km}$. Một máy bay bay theo quỹ đạo đường thẳng $d$ đi qua điểm $M_0(-2; 8; 0)$ với vectơ chỉ phương $\vec{u} = (2; -2; 1)$. a) Chứng tỏ máy bay có đi vào vùng phủ sóng của trạm radar. b) Tính độ dài quãng đường máy bay nằm bên trong vùng phủ sóng của trạm radar.",
                "hint_markdown": r"Tính khoảng cách $d(I, d) = \frac{\lvert[\overrightarrow{M_0 I}, \vec{u}]\rvert}{\lvert\vec{u}\rvert}$ để so sánh với $R = 5$, rồi dùng định lí Pytago cho dây cung cắt mặt cầu: $AB = 2\sqrt{R^2 - d^2}$.",
                "solution_markdown": r"""- **a) Kiểm tra vị trí tương đối giữa đường bay $d$ và mặt cầu $(S)$:**
  Ta có $\overrightarrow{M_0 I} = (1 - (-2);\; 2 - 8;\; 0 - 0) = (3; -6; 0)$ và $\vec{u} = (2; -2; 1)$ với $\lvert\vec{u}\rvert = \sqrt{4 + 4 + 1} = 3$.
  Tính tích có hướng:
  $$[\overrightarrow{M_0 I}, \vec{u}] = \big((-6)\cdot 1 - 0\cdot(-2);\; 0\cdot 2 - 3\cdot 1;\; 3\cdot(-2) - (-6)\cdot 2\big) = (-6; -3; 6).$$
  Khoảng cách từ tâm radar $I$ đến đường bay $d$ là:
  $$d(I, d) = \frac{\lvert[\overrightarrow{M_0 I}, \vec{u}]\rvert}{\lvert\vec{u}\rvert} = \frac{\sqrt{(-6)^2 + (-3)^2 + 6^2}}{3} = \frac{\sqrt{81}}{3} = 3\text{ (km)}.$$
  Vì $d(I, d) = 3\text{ km} < R = 5\text{ km}$ nên đường bay $d$ cắt mặt cầu $(S)$ tại hai điểm phân biệt $A, B$ — tức máy bay **có đi vào vùng phủ sóng** của radar.
- **b) Độ dài quãng đường nằm trong vùng phủ sóng:**
  Theo định lí Pytago trong tam giác vuông tạo bởi tâm $I$, trung điểm $H$ của dây cung $AB$ và điểm $A$:
  $$AB = 2\sqrt{R^2 - d(I, d)^2} = 2\sqrt{5^2 - 3^2} = 2\sqrt{16} = 8\text{ (km)}.$$""",
            },
        ],
        "quiz": [
            _mc(
                r"Một vectơ pháp tuyến của mặt phẳng $(P): 3x - 2y + z - 5 = 0$ là:",
                [r"$(3; 2; 1)$", r"$(3; -2; 1)$", r"$(3; -2; -5)$", r"$(-2; 1; -5)$"],
                1,
                r"Hệ số của $x, y, z$ là $(3; -2; 1)$.",
            ),
            _mc(
                r"Đường thẳng $d: \frac{x - 1}{2} = \frac{y + 3}{-1} = \frac{z}{4}$ có một vectơ chỉ phương là:",
                [r"$(1; -3; 0)$", r"$(2; -1; 4)$", r"$(2; 1; 4)$", r"$(-1; 3; 0)$"],
                1,
                r"Các mẫu số chính là tọa độ VTCP $\vec{u} = (2; -1; 4)$.",
            ),
            _mc(
                r"Mặt cầu $(x - 2)^2 + (y + 1)^2 + z^2 = 9$ có tâm $I$ và bán kính $R$ là:",
                [r"$I(2; -1; 0),\; R = 3$", r"$I(-2; 1; 0),\; R = 3$", r"$I(2; -1; 0),\; R = 9$", r"$I(2; 1; 0),\; R = 3$"],
                0,
                r"Tâm $I(2; -1; 0)$ và $R = \sqrt{9} = 3$.",
            ),
            _mc(
                r"Phương trình mặt phẳng đi qua 3 điểm $A(2; 0; 0)$, $B(0; 3; 0)$, $C(0; 0; 4)$ là:",
                [
                    r"$\frac{x}{2} + \frac{y}{3} + \frac{z}{4} = 0$",
                    r"$\frac{x}{2} + \frac{y}{3} + \frac{z}{4} = 1$",
                    r"$2x + 3y + 4z = 1$",
                    r"$x + y + z = 9$",
                ],
                1,
                r"Áp dụng phương trình đoạn chắn: $\frac{x}{2} + \frac{y}{3} + \frac{z}{4} = 1$.",
            ),
            _tf(
                r"Cho mặt cầu $(S): (x - 1)^2 + (y + 2)^2 + (z - 3)^2 = 16$ và mặt phẳng $(P): 2x - 2y + z = 0$. Xét các khẳng định sau:",
                [
                    r"Tâm của mặt cầu $(S)$ là $I(1; -2; 3)$ và bán kính $R = 4$.",
                    r"Khoảng cách từ tâm $I$ đến mặt phẳng $(P)$ bằng $3$.",
                    r"Mặt phẳng $(P)$ cắt mặt cầu $(S)$ theo một đường tròn giao tuyến.",
                    r"Bán kính đường tròn giao tuyến bằng $\sqrt{7}$.",
                ],
                [True, True, True, True],
                r"a) Đúng | b) Đúng ($\frac{|2 + 4 + 3|}{3} = 3$) | c) Đúng ($d = 3 < R = 4$) | d) Đúng ($r = \sqrt{R^2 - d^2} = \sqrt{16 - 9} = \sqrt{7}$).",
            ),
            _sa(
                r"Tính khoảng cách từ tâm $I$ của mặt cầu $(x - 1)^2 + (y + 2)^2 + (z - 3)^2 = 16$ đến mặt phẳng $(P): 2x - 2y + z = 0$.",
                ["3"],
                3,
                r"Tâm $I(1; -2; 3) \Rightarrow d(I, (P)) = \frac{|2(1) - 2(-2) + 3|}{\sqrt{2^2 + (-2)^2 + 1^2}} = \frac{9}{3} = 3$.",
            ),
            _sa(
                r"Tính số đo góc (theo độ) giữa hai mặt phẳng $(P): x + y - 2 = 0$ và $(Q): y + z - 5 = 0$.",
                ["60"],
                60,
                r"$\vec{n}_P = (1; 1; 0)$, $\vec{n}_Q = (0; 1; 1) \Rightarrow \cos\varphi = \frac{|1|}{\sqrt{2}\cdot\sqrt{2}} = \frac{1}{2} \Rightarrow \varphi = 60^\circ$.",
                unit="°",
            ),
        ],
    },

    # =========================================================================
    # CHUYÊN ĐỀ 5: CÁC SỐ ĐẶC TRƯNG ĐO MỨC ĐỘ PHÂN TÁN CỦA MẪU SỐ LIỆU GHÉP NHÓM
    # =========================================================================
    {
        "id": "math-12-topic-5",
        "subject_id": "math",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương III: Các số đặc trưng đo mức độ phân tán của mẫu số liệu ghép nhóm",
        "title": "Khoảng biến thiên, Khoảng tứ phân vị, Phương sai & Độ lệch chuẩn",
        "summary": "Tính và giải thích ý nghĩa khoảng biến thiên R, khoảng tứ phân vị ΔQ, phương sai s² và độ lệch chuẩn s của mẫu số liệu ghép nhóm.",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1205,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Tính chính xác $4$ số đặc trưng đo mức độ phân tán của mẫu số liệu ghép nhóm — **khoảng biến thiên ($R$)**, **khoảng tứ phân vị ($\Delta_Q$)**, **phương sai ($s^2$)** và **độ lệch chuẩn ($s$)**; giải thích được ý nghĩa thống kê của từng đại lượng, phát hiện giá trị ngoại lệ và vận dụng so sánh tính ổn định, độ đồng đều và mức độ rủi ro giữa hai tập dữ liệu thực tế.

![Sơ đồ so sánh độ phân tán và độ lệch chuẩn của hai phân bố ghép nhóm](/diagrams/math/math-12-topic-5.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** Số trung bình cộng $\bar{x}$ chỉ cho biết *vị trí trung tâm*, chứ chưa phản ánh dữ liệu tập trung hay trải rộng. Hai lớp học có thể cùng đạt điểm trung bình $\bar{x} = 7{,}5$, nhưng một lớp đa số đạt $7$–$8$ điểm (đồng đều, ít biến động), còn lớp kia một nửa đạt $5$ và một nửa đạt $10$ (phân tán mạnh). Các **số đặc trưng đo mức độ phân tán** ra đời để đo lường chính xác biên độ dao động đó quanh giá trị trung tâm.

#### 2.1. Khoảng biến thiên ($R$) và Khoảng tứ phân vị ($\Delta_Q$)

Xét mẫu số liệu ghép nhóm gồm $k$ nhóm $[u_1; u_2), [u_2; u_3), \dots, [u_k; u_{k+1})$ với tần số $m_1, m_2, \dots, m_k$ ($m_1 > 0, m_k > 0$), cỡ mẫu $n = \sum_{i=1}^k m_i$ và giá trị đại diện $c_i = \frac{u_i + u_{i+1}}{2}$:

**Khoảng biến thiên của mẫu số liệu ghép nhóm:**
$$R = u_{k+1} - u_1$$

**Khoảng tứ phân vị của mẫu số liệu ghép nhóm:**
$$\Delta_Q = Q_3 - Q_1$$

**Công thức nội suy tứ phân vị $Q_r$ ($r \in \{1; 2; 3\}$):**
$$Q_r = u_m + \frac{\frac{rn}{4} - C_{m-1}}{m_m}\cdot (u_{m+1} - u_m)$$

*(Trong đó $[u_m; u_{m+1})$ là nhóm đầu tiên có tần số tích lũy $C_m \ge \frac{rn}{4}$, và $C_{m-1} = m_1 + \dots + m_{m-1}$, quy ước $C_0 = 0$.)*

**Ngưỡng phát hiện giá trị ngoại lệ (bất thường) theo $\Delta_Q$:**
$$x < Q_1 - 1{,}5\Delta_Q \qquad \text{hoặc} \qquad x > Q_3 + 1{,}5\Delta_Q$$

#### 2.2. Phương sai ($s^2$) và Độ lệch chuẩn ($s$)

**Phương sai của mẫu số liệu ghép nhóm (định nghĩa & dạng rút gọn):**
$$s^2 = \frac{1}{n}\sum_{i=1}^{k} m_i (c_i - \bar{x})^2 = \frac{1}{n}\sum_{i=1}^{k} m_i c_i^2 - \bar{x}^2$$

**Độ lệch chuẩn của mẫu số liệu ghép nhóm:**
$$s = \sqrt{s^2}$$

| Đại lượng | Ý nghĩa đo lường | Đơn vị đo | Độ nhạy với giá trị ngoại lệ | Khi nào ưu tiên sử dụng |
| :--- | :--- | :--- | :--- | :--- |
| Khoảng biến thiên $R$ | Toàn bộ bề rộng trải dài của mẫu | Cùng đơn vị dữ liệu | **Rất nhạy** (chỉ phụ thuộc $2$ đầu mút) | Ước lượng nhanh biên độ cực đại – cực tiểu |
| Khoảng tứ phân vị $\Delta_Q$ | Độ trải rộng của $50\%$ dữ liệu ở giữa | Cùng đơn vị dữ liệu | **Không bị ảnh hưởng** bởi ngoại lệ | Khi mẫu có dữ liệu lệch hoặc nhiều ngoại lệ |
| Phương sai $s^2$ | Trung bình bình phương độ lệch quanh $\bar{x}$ | Bình phương đơn vị gốc | Nhạy với ngoại lệ (do bình phương) | Tính toán lý thuyết, bước trung gian tìm $s$ |
| Độ lệch chuẩn $s$ | Độ lệch điển hình quanh số trung bình $\bar{x}$ | Cùng đơn vị dữ liệu | Nhạy với ngoại lệ | Chuẩn vàng so sánh độ đồng đều và rủi ro |

> **[Công thức trọng tâm]** Tính chất biến đổi tuyến tính của độ phân tán (rất hay hỏi ở phần Đúng/Sai THPTQG):
> • Nếu **cộng thêm** cùng một hằng số $b$ vào toàn bộ dữ liệu (tịnh tiến mọi khoảng nhóm thêm $b$): số trung bình tăng thêm $b$, nhưng **$R$, $\Delta_Q$, $s^2$ và $s$ hoàn toàn KHÔNG ĐỔI**.
> • Nếu **nhân** toàn bộ dữ liệu với hằng số $a > 0$: các đại lượng cùng đơn vị ($R$, $\Delta_Q$, $s$) tăng lên **$a$ lần**, còn phương sai $s^2$ tăng lên **$a^2$ lần**.

### 3. Phân dạng toán & Quy trình giải chi tiết

1. **Dạng 1: Tìm khoảng biến thiên $R$ và hiệu chỉnh đầu mút nhóm.**
   - *Bước 1:* Kiểm tra hai nhóm ngoài cùng có tần số khác $0$ chưa (nếu nhóm đầu hoặc cuối có tần số bằng $0$ thì bỏ qua).
   - *Bước 2:* Nếu đề cho các nhóm rời rạc dạng $[1; 5], [6; 10]$ thì hiệu chỉnh đầu mút liên tục về $[0{,}5; 5{,}5), [5{,}5; 10{,}5)$ rồi tính $R = u_{k+1} - u_1$.
2. **Dạng 2: Tìm khoảng tứ phân vị $\Delta_Q$ và kiểm tra giá trị ngoại lệ.**
   - *Bước 1:* Lập hàng tần số tích lũy $C_i = m_1 + \dots + m_i$ và tính hai vị trí $\frac{n}{4}$, $\frac{3n}{4}$.
   - *Bước 2:* Xác định đúng nhóm chứa $Q_1$, $Q_3$, áp dụng công thức nội suy rồi tính $\Delta_Q = Q_3 - Q_1$.
   - *Bước 3:* Nếu đề hỏi ngoại lệ, tính hai ngưỡng $Q_1 - 1{,}5\Delta_Q$ và $Q_3 + 1{,}5\Delta_Q$ rồi đối chiếu.
3. **Dạng 3: Tính phương sai $s^2$ và độ lệch chuẩn $s$.**
   - *Bước 1:* Tính giá trị đại diện $c_i = \frac{u_i + u_{i+1}}{2}$ của từng nhóm.
   - *Bước 2:* Lập bảng $(c_i;\; m_i c_i;\; m_i c_i^2)$ (hoặc dùng chế độ thống kê máy tính cầm tay) để tính $\bar{x} = \frac{1}{n}\sum m_i c_i$, sau đó $s^2 = \frac{1}{n}\sum m_i c_i^2 - \bar{x}^2$ và $s = \sqrt{s^2}$.
4. **Dạng 4: So sánh tính ổn định / rủi ro giữa hai mẫu số liệu thực tế.**
   - *Bước 1:* Tính các số đặc trưng tương ứng ($\bar{x}, R, \Delta_Q, s$) cho cả hai mẫu dữ liệu.
   - *Bước 2:* Kết luận: mẫu nào có $s$ (hoặc $\Delta_Q$) **nhỏ hơn** thì phân bố tập trung hơn, ổn định hơn, đồng đều hơn và ít rủi ro hơn.

> **[Ví dụ minh họa]** Thời gian hoàn thành bài thi thử (phút) của $40$ học sinh được ghép nhóm: $[40; 50): 6$; $[50; 60): 14$; $[60; 70): 12$; $[70; 80): 8$. Tính $R$, $\Delta_Q$, $\bar{x}$, $s^2$ và $s$.
> • **Khoảng biến thiên:** $R = 80 - 40 = 40$ (phút).
> • **Khoảng tứ phân vị:** Tần số tích lũy lần lượt là $6;\; 20;\; 32;\; 40$. Với $\frac{n}{4} = 10 \Rightarrow Q_1 = 50 + \frac{10 - 6}{14}\cdot 10 = \frac{370}{7} \approx 52{,}86$; với $\frac{3n}{4} = 30 \Rightarrow Q_3 = 60 + \frac{30 - 20}{12}\cdot 10 = \frac{205}{3} \approx 68{,}33$. Suy ra $\Delta_Q = \frac{205}{3} - \frac{370}{7} = \frac{325}{21} \approx 15{,}48$ (phút).
> • **Trung bình, phương sai & độ lệch chuẩn:** Với $c_i \in \{45; 55; 65; 75\}$, ta có $\bar{x} = \frac{6\cdot 45 + 14\cdot 55 + 12\cdot 65 + 8\cdot 75}{40} = \frac{2420}{40} = 60{,}5$; $\frac{1}{40}\sum m_i c_i^2 = \frac{150200}{40} = 3755 \Rightarrow s^2 = 3755 - 60{,}5^2 = 94{,}75 \Rightarrow s = \sqrt{94{,}75} \approx 9{,}73$ (phút).

### 4. Mẹo giải nhanh, Bẫy đề thi & Ứng dụng thực tế

> **[Mẹo giải nhanh]**
> • **Bấm máy tính CASIO fx-580VN X ra ngay $\bar{x}, s^2, s$ trong $15$ giây:** Bật cột tần số (`SHIFT MENU ↓ 3 1`), vào `MENU 6 1` (`1-Variable`), nhập cột `x` là giá trị đại diện $c_i$ và cột `Freq` là tần số $m_i$, bấm `OPTN 2` để đọc ngay **$\bar{x}$**, **$\sigma^2 x$** (chính là phương sai $s^2$ chuẩn SGK!) và **$\sigma x$** (chính là độ lệch chuẩn $s$!).
> • **Ước lượng nhanh để kiểm chứng sai số:** Độ lệch chuẩn $s$ của một mẫu phân bố cân đối thường nằm vào khoảng từ $\frac{R}{6}$ đến $\frac{R}{3}$, và phương sai luôn thỏa $s^2 \ge 0$ (nếu tính ra số âm thì chắc chắn bấm sai $\bar{x}^2$ hoặc nhầm cột!).

> **[Bẫy & Sai lầm thường gặp]**
> • **Bẫy 1 — Lấy hiệu hai giá trị đại diện làm khoảng biến thiên:** Sai lầm cực hay gặp là viết $R = c_k - c_1$; định nghĩa chuẩn GDPT 2018 bắt buộc lấy hiệu hai đầu mút $R = u_{k+1} - u_1$.
> • **Bẫy 2 — Đọc nhầm ký hiệu $s^2 x$ thay vì $\sigma^2 x$ trên máy tính cầm tay:** Máy tính CASIO ký hiệu $s^2 x$ là phương sai hiệu chỉnh (chia cho $n - 1$), còn SGK Toán 12 Việt Nam định nghĩa phương sai mẫu ghép nhóm chia cho $n$ — tức tương ứng với dòng **$\sigma^2 x$** và **$\sigma x$** trên màn hình máy tính!
> • **Bẫy 3 — Nhầm giữa phương sai $s^2$ và độ lệch chuẩn $s$:** Đề hỏi độ lệch chuẩn nhưng quên bấm căn bậc hai $\sqrt{s^2}$, hoặc làm tròn trung gian $\bar{x}$ quá sớm dẫn đến lệch chữ số thập phân ở câu trả lời ngắn OMR.
> • **Bẫy 4 — Quên kiểm tra tần số bằng $0$ ở nhóm đầu/cuối:** Nếu bảng thống kê liệt kê nhóm $[0; 10)$ có tần số $m_1 = 0$ thì không được lấy $u_1 = 0$ khi tính $R$.

> **[Ứng dụng thực tế]** Độ lệch chuẩn và phương sai là thước đo cốt lõi của **rủi ro tài chính** (so sánh độ biến động lợi nhuận giữa hai cổ phiếu hay quỹ đầu tư), tiêu chuẩn kiểm soát chất lượng sản xuất công nghiệp (Six Sigma đảm bảo sai số kích thước linh kiện ở mức siêu nhỏ), và phân tích dữ liệu giáo dục – y tế (dùng $\Delta_Q$ đánh giá độ phân hóa điểm thi THPTQG hoặc biên độ huyết áp ổn định).""",
        "exercises": [
            {
                "source_label": "Ví dụ minh họa · Cơ bản · Chuyên đề 5 (Toán 12)",
                "prompt_markdown": r"Cho mẫu số liệu ghép nhóm: $[0; 10): 4$; $[10; 20): 8$; $[20; 30): 8$ ($n = 20$). Tính khoảng biến thiên $R$ và khoảng tứ phân vị $\Delta_Q$.",
                "hint_markdown": r"$\Delta_Q$ không bị ảnh hưởng bởi các nhóm cực đoan ở hai đầu nên đánh giá độ phân tán của $50\%$ dữ liệu trung tâm rất chính xác.",
                "solution_markdown": r"""- Khoảng biến thiên: $R = 30 - 0 = 30$.
- Vị trí $Q_1$ là $\frac{n}{4} = 5$ thuộc nhóm $[10; 20) \Rightarrow Q_1 = 10 + \frac{5 - 4}{8}\cdot 10 = 11{,}25$.
- Vị trí $Q_3$ là $\frac{3n}{4} = 15$ thuộc nhóm $[20; 30) \Rightarrow Q_3 = 20 + \frac{15 - 12}{8}\cdot 10 = 23{,}75$.
- Khoảng tứ phân vị: $\Delta_Q = 23{,}75 - 11{,}25 = 12{,}5$.""",
            },
            {
                "source_label": "Vận dụng · Chuyên đề 5 (Toán 12)",
                "prompt_markdown": r"Chiều cao (đơn vị: cm) của $50$ cây giống tại một vườn ươm được thống kê thành mẫu số liệu ghép nhóm: $[10; 20): 5$; $[20; 30): 15$; $[30; 40): 20$; $[40; 50): 10$. Tính chiều cao trung bình $\bar{x}$, phương sai $s^2$ và độ lệch chuẩn $s$ của mẫu số liệu đó.",
                "hint_markdown": r"Tính giá trị đại diện từng nhóm là $15; 25; 35; 45$, tìm $\bar{x}$ rồi dùng công thức $s^2 = \frac{1}{n}\sum m_i(c_i - \bar{x})^2$ hoặc $s^2 = \frac{1}{n}\sum m_i c_i^2 - \bar{x}^2$.",
                "solution_markdown": r"""Cỡ mẫu $n = 5 + 15 + 20 + 10 = 50$. Giá trị đại diện của $4$ nhóm lần lượt là $c_1 = 15$, $c_2 = 25$, $c_3 = 35$, $c_4 = 45$.
- **Số trung bình cộng:**
  $$\bar{x} = \frac{5\cdot 15 + 15\cdot 25 + 20\cdot 35 + 10\cdot 45}{50} = \frac{75 + 375 + 700 + 450}{50} = \frac{1600}{50} = 32\text{ (cm)}.$$
- **Phương sai:**
  $$s^2 = \frac{5(15 - 32)^2 + 15(25 - 32)^2 + 20(35 - 32)^2 + 10(45 - 32)^2}{50} = \frac{1445 + 735 + 180 + 1690}{50} = \frac{4050}{50} = 81.$$
- **Độ lệch chuẩn:**
  $$s = \sqrt{s^2} = \sqrt{81} = 9\text{ (cm)}.$$""",
            },
            {
                "source_label": "Vận dụng cao · Chuyên đề 5 (Toán 12)",
                "prompt_markdown": r"Kiểm tra chiều dài (mm) của $20$ bu-lông do Máy A và $20$ bu-lông do Máy B sản xuất, thu được hai mẫu số liệu ghép nhóm: Máy A có $[15; 20): 2$; $[20; 25): 8$; $[25; 30): 8$; $[30; 35): 2$. Máy B có $[15; 20): 5$; $[20; 25): 5$; $[25; 30): 5$; $[30; 35): 5$. So sánh khoảng biến thiên $R$, khoảng tứ phân vị $\Delta_Q$ và độ lệch chuẩn $s$ của hai máy, từ đó kết luận máy nào hoạt động đồng đều hơn.",
                "hint_markdown": r"Cả hai mẫu đều đối xứng quanh $25\text{ mm}$ nên có cùng $\bar{x} = 25$ và cùng $R = 20$. Hãy tính $\Delta_Q$ và $s$ của từng máy để thấy rõ sự khác biệt về độ ổn định.",
                "solution_markdown": r"""Các nhóm có giá trị đại diện $c_1 = 17{,}5;\; c_2 = 22{,}5;\; c_3 = 27{,}5;\; c_4 = 32{,}5$. Do tính đối xứng của cả hai bảng, ta có $\bar{x}_A = \bar{x}_B = 25\text{ mm}$ và cùng khoảng biến thiên $R_A = R_B = 35 - 15 = 20\text{ mm}$.
- **Đối với Máy A ($n = 20$, tần số tích lũy $2;\; 10;\; 18;\; 20$):**
  - $Q_{1,A} = 20 + \frac{5 - 2}{8}\cdot 5 = 21{,}875$; $Q_{3,A} = 25 + \frac{15 - 10}{8}\cdot 5 = 28{,}125 \Rightarrow \Delta_{Q,A} = 6{,}25\text{ mm}$.
  - $s_A^2 = \frac{2(7{,}5)^2 + 8(2{,}5)^2 + 8(2{,}5)^2 + 2(7{,}5)^2}{20} = \frac{325}{20} = 16{,}25 \Rightarrow s_A \approx 4{,}03\text{ mm}$.
- **Đối với Máy B ($n = 20$, tần số tích lũy $5;\; 10;\; 15;\; 20$):**
  - $Q_{1,B} = 15 + \frac{5 - 0}{5}\cdot 5 = 20$; $Q_{3,B} = 25 + \frac{15 - 10}{5}\cdot 5 = 30 \Rightarrow \Delta_{Q,B} = 10\text{ mm}$.
  - $s_B^2 = \frac{5(7{,}5)^2 + 5(2{,}5)^2 + 5(2{,}5)^2 + 5(7{,}5)^2}{20} = \frac{625}{20} = 31{,}25 \Rightarrow s_B \approx 5{,}59\text{ mm}$.
- **Kết luận:** Tuy hai máy có cùng trung bình và cùng khoảng biến thiên $R = 20\text{ mm}$, nhưng $\Delta_{Q,A} = 6{,}25 < \Delta_{Q,B} = 10$ và $s_A \approx 4{,}03 < s_B \approx 5{,}59$. Do đó **Máy A sản xuất đồng đều và ổn định hơn hẳn Máy B**.""",
            },
        ],
        "quiz": [
            _mc(
                r"Khoảng biến thiên của mẫu số liệu ghép nhóm $[2; 6): 3$; $[6; 10): 7$; $[10; 14): 5$ là:",
                [r"$4$", r"$8$", r"$12$", r"$14$"],
                2,
                r"$R = 14 - 2 = 12$.",
            ),
            _mc(
                r"Đại lượng nào sau đây KHÔNG bị ảnh hưởng bởi các giá trị quá lớn hoặc quá nhỏ ở hai đầu mẫu?",
                [r"Khoảng biến thiên", r"Khoảng tứ phân vị", r"Phương sai", r"Độ lệch chuẩn"],
                1,
                r"Khoảng tứ phân vị $\Delta_Q = Q_3 - Q_1$ chỉ phụ thuộc $50\%$ dữ liệu ở giữa.",
            ),
            _mc(
                r"Nếu phương sai của một mẫu số liệu là $16$ thì độ lệch chuẩn của mẫu đó là:",
                [r"$256$", r"$8$", r"$4$", r"$2$"],
                2,
                r"$s = \sqrt{16} = 4$.",
            ),
            _mc(
                r"Khi so sánh hai dây chuyền đóng gói cùng khối lượng trung bình $500\text{ g}$, dây chuyền nào đồng đều hơn?",
                [
                    r"Dây chuyền có độ lệch chuẩn lớn hơn",
                    r"Dây chuyền có độ lệch chuẩn nhỏ hơn",
                    r"Dây chuyền có khoảng biến thiên lớn hơn",
                    r"Như nhau",
                ],
                1,
                r"Độ lệch chuẩn càng nhỏ thì mức độ phân tán quanh giá trị trung bình càng thấp (đồng đều hơn).",
            ),
            _tf(
                r"Cho mẫu số liệu ghép nhóm về năng suất (tạ/ha) của $20$ thửa ruộng: $[10; 20): 5$; $[20; 30): 10$; $[30; 40): 5$. Xét các khẳng định sau:",
                [
                    r"Khoảng biến thiên của mẫu số liệu là $30$.",
                    r"Số trung bình cộng của mẫu là $\bar{x} = 25$.",
                    r"Phương sai của mẫu số liệu bằng $50$.",
                    r"Độ lệch chuẩn của mẫu nhỏ hơn $7$.",
                ],
                [True, True, True, False],
                r"a) Đúng ($40 - 10 = 30$) | b) Đúng | c) Đúng ($s^2 = \frac{5\cdot 100 + 10\cdot 0 + 5\cdot 100}{20} = 50$) | d) Sai ($s = \sqrt{50} \approx 7{,}07 > 7$).",
            ),
            _sa(
                r"Tính phương sai $s^2$ của mẫu số liệu ghép nhóm: $[10; 20): 5$; $[20; 30): 10$; $[30; 40): 5$.",
                ["50"],
                50,
                r"$c_1 = 15, c_2 = 25, c_3 = 35 \Rightarrow \bar{x} = 25$; $s^2 = \frac{5(15-25)^2 + 10(25-25)^2 + 5(35-25)^2}{20} = 50$.",
            ),
            _sa(
                r"Tính khoảng biến thiên $R$ của mẫu số liệu ghép nhóm: $[2; 6): 3$; $[6; 10): 7$; $[10; 14): 5$.",
                ["12"],
                12,
                r"$R = 14 - 2 = 12$.",
            ),
        ],
    },

    # =========================================================================
    # CHUYÊN ĐỀ 6: XÁC SUẤT CÓ ĐIỀU KIỆN
    # =========================================================================
    {
        "id": "math-12-topic-6",
        "subject_id": "math",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương VI: Xác suất có điều kiện",
        "title": "Xác suất có điều kiện, Công thức xác suất toàn phần & Công thức Bayes",
        "summary": "Tính xác suất có điều kiện P(A|B), thiết lập sơ đồ hình cây, vận dụng công thức xác suất toàn phần và công thức Bayes trong bài toán thực tế.",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1206,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Hiểu sâu bản chất của **xác suất có điều kiện $P(A \mid B)$** và công thức nhân xác suất tổng quát; dựng thành thạo sơ đồ hình cây $2$ tầng; vận dụng chuẩn xác **Công thức xác suất toàn phần** và **Công thức Bayes** (trọng tâm mới nổi bật của đề thi THPTQG từ 2025) vào các bài toán thực tế về y khoa, kiểm định sản phẩm và khoa học dữ liệu.

![Sơ đồ hình cây xác suất có điều kiện và công thức Bayes](/diagrams/math/math-12-topic-6.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** Xác suất có điều kiện $P(A \mid B)$ trả lời câu hỏi: *"Khi đã biết chắc chắn biến cố $B$ xảy ra, không gian mẫu thu hẹp lại chỉ còn tập $B$; khi đó tỉ lệ để $A$ xảy ra bên trong $B$ là bao nhiêu?"* Chính nhờ cơ chế cập nhật thông tin này, **Công thức xác suất toàn phần** cộng gộp xác suất một kết quả $B$ từ mọi nguyên nhân khả dĩ, còn **Công thức Bayes** cho phép *suy luận ngược từ kết quả quan sát được về xác suất của nguyên nhân ban đầu*.

#### 2.1. Xác suất có điều kiện & Công thức nhân xác suất

**Định nghĩa xác suất có điều kiện (với $P(B) > 0$):**
$$P(A \mid B) = \frac{P(AB)}{P(B)} = \frac{n(AB)}{n(B)}$$

**Công thức nhân xác suất tổng quát (cho mọi cặp biến cố):**
$$P(AB) = P(B)\cdot P(A \mid B) = P(A)\cdot P(B \mid A)$$

- **Biến cố đối có điều kiện:** $P(\overline{A} \mid B) = 1 - P(A \mid B)$.
- **Liên hệ với tính độc lập:** Hai biến cố $A, B$ (với $P(A) > 0, P(B) > 0$) độc lập khi và chỉ khi $P(A \mid B) = P(A)$ (hay $P(B \mid A) = P(B)$), tức việc biết $B$ xảy ra không làm thay đổi khả năng xảy ra của $A$.

#### 2.2. Công thức xác suất toàn phần & Công thức Bayes

Cho biến cố $A$ thỏa $0 < P(A) < 1$ (tạo phân hoạch $A$ và $\overline{A}$) và biến cố $B$ bất kì ($P(B) > 0$):

**Công thức xác suất toàn phần (hai nhánh $A$ và $\overline{A}$):**
$$P(B) = P(A)\cdot P(B \mid A) + P(\overline{A})\cdot P(B \mid \overline{A})$$

**Công thức Bayes (suy luận xác suất hậu nghiệm $P(A \mid B)$):**
$$P(A \mid B) = \frac{P(A)\cdot P(B \mid A)}{P(B)} = \frac{P(A)\cdot P(B \mid A)}{P(A)\cdot P(B \mid A) + P(\overline{A})\cdot P(B \mid \overline{A})}$$

**Xác suất toàn phần và Bayes mở rộng cho $n$ biến cố:**
$$P(B) = \sum_{i=1}^{n} P(A_i)P(B \mid A_i),\qquad P(A_k \mid B) = \frac{P(A_k)P(B \mid A_k)}{\sum_{i=1}^{n} P(A_i)P(B \mid A_i)}$$

| Công thức / Mô hình | Dấu hiệu nhận diện trong đề bài | Ý nghĩa trên sơ đồ hình cây |
| :--- | :--- | :--- |
| $P(A \mid B) = \frac{n(AB)}{n(B)}$ | "Biết rằng $B$ xảy ra...", bảng thống kê chéo $2\times 2$ | Thu hẹp không gian mẫu vào đúng hàng/cột $B$ |
| $P(AB) = P(A)P(B \mid A)$ | Thực hiện liên tiếp $2$ bước (rút không hoàn lại) | **Nhân dọc** xác suất từ gốc tới lá tương ứng |
| Xác suất toàn phần $P(B)$ | Chọn nguồn $A/\overline{A}$ rồi hỏi xác suất kết quả $B$ | **Cộng ngang** tất cả các nhánh đi đến lá $B$ |
| Công thức Bayes $P(A \mid B)$ | "Biết kết quả là $B$, hỏi xác suất đến từ nguồn $A$?" | Lấy **nhánh thuận lợi $AB$ chia cho tổng các nhánh $B$** |

> **[Công thức trọng tâm]** Quy tắc đọc sơ đồ hình cây $2$ tầng chuẩn xác $100\%$:
> • **Tầng $1$ (tiền nghiệm):** Tách phân hoạch $A$ và $\overline{A}$ với $P(A) + P(\overline{A}) = 1$.
> • **Tầng $2$ (điều kiện):** Từ mỗi nhánh tầng $1$, vẽ hai nhánh $B$ và $\overline{B}$ sao cho $P(B \mid A) + P(\overline{B} \mid A) = 1$ và $P(B \mid \overline{A}) + P(\overline{B} \mid \overline{A}) = 1$.
> • **Nguyên tắc vàng:** *Nhân dọc* ra xác suất đồng thời $P(AB)$; *cộng các nhánh cùng chữ $B$* ra xác suất toàn phần $P(B)$; chia nhánh cần tìm cho $P(B)$ ra ngay xác suất Bayes $P(A \mid B)$.

### 3. Phân dạng toán & Quy trình giải chi tiết

1. **Dạng 1: Tính $P(A \mid B)$ trực tiếp từ định nghĩa hoặc bảng thống kê $2\times 2$.**
   - *Bước 1:* Xác định đúng biến cố *đã biết* (đặt sau dấu $\mid$) và biến cố *cần tính* (đặt trước dấu $\mid$).
   - *Bước 2:* Nếu có bảng số liệu, lấy thẳng ô giao $n(AB)$ chia cho tổng hàng/cột $n(B)$ để tránh sai số quy tròn.
2. **Dạng 2: Công thức nhân xác suất (rút bi/bài không hoàn lại, phép thử nối tiếp).**
   - *Bước 1:* Gọi $A_1, A_2$ là kết quả từng bước; chú ý sau bước $1$, tổng số phần tử còn lại giảm đi $1$.
   - *Bước 2:* Tính $P(A_1 A_2) = P(A_1)\cdot P(A_2 \mid A_1)$.
3. **Dạng 3: Bài toán Xác suất toàn phần (tính $P(B)$ từ nhiều dây chuyền/hộp/nhóm).**
   - *Bước 1:* Chọn phân hoạch đầy đủ $A_1, \dots, A_n$ ở tầng $1$ (sao cho $\sum P(A_i) = 1$).
   - *Bước 2:* Đọc chính xác các xác suất điều kiện $P(B \mid A_i)$ rồi nhân từng cặp và cộng lại.
4. **Dạng 4: Bài toán Công thức Bayes (chẩn đoán y khoa, truy xuất nguồn gốc, chuyển bi giữa $2$ hộp).**
   - *Bước 1:* Thực hiện trọn vẹn Dạng 3 để tính mẫu số $P(B)$ (xác suất toàn phần của hiện tượng đã quan sát).
   - *Bước 2:* Xác định nhánh tử số $P(A_k)P(B \mid A_k)$ tương ứng với giả thuyết cần hỏi rồi chia cho $P(B)$.

> **[Ví dụ minh họa]** Có hai hộp bi: Hộp I đựng $4$ bi đỏ, $6$ bi xanh; Hộp II đựng $7$ bi đỏ, $3$ bi xanh. Chọn ngẫu nhiên một hộp rồi rút ra $1$ bi. a) Tính xác suất lấy được bi đỏ. b) Biết bi lấy ra màu đỏ, tính xác suất bi đó thuộc Hộp II.
> • **Thiết lập:** Gọi $H_1, H_2$ là biến cố chọn Hộp I, Hộp II ($P(H_1) = P(H_2) = 0{,}5$) và $D$ là biến cố rút được bi đỏ ($P(D \mid H_1) = 0{,}4$, $P(D \mid H_2) = 0{,}7$).
> • **a) Xác suất toàn phần:** $P(D) = 0{,}5\cdot 0{,}4 + 0{,}5\cdot 0{,}7 = 0{,}20 + 0{,}35 = 0{,}55$.
> • **b) Công thức Bayes:** $P(H_2 \mid D) = \frac{0{,}5\cdot 0{,}7}{0{,}55} = \frac{0{,}35}{0{,}55} = \frac{7}{11} \approx 0{,}636$.

### 4. Mẹo giải nhanh, Bẫy đề thi & Ứng dụng thực tế

> **[Mẹo giải nhanh]**
> • **Mẹo giả định quần thể $10\,000$ người (chống nhầm Bayes $100\%$):** Với bài toán xét nghiệm y khoa (VD: $1\%$ mắc bệnh, dương tính thật $95\%$, dương tính giả $5\%$), tưởng tượng $10\,000$ người gồm $100$ bệnh ($95$ dương, $5$ âm) và $9\,900$ lành ($495$ dương, $9\,405$ âm). Tổng người dương tính $= 95 + 495 = 590 \Rightarrow P(\text{Bệnh} \mid \text{Dương}) = \frac{95}{590} \approx 16{,}1\%$. Dễ hiểu, không thể nhầm công thức!
> • **Phân biệt nhanh chiều điều kiện bằng từ khóa:** Cụm *"biết rằng..."*, *"giả sử..."*, *"trong số những người..."* luôn đứng **sau dấu $\mid$** (là mẫu số $B$); phần câu hỏi *"tính xác suất để..."* đứng **trước dấu $\mid$** (là biến cố $A$).

> **[Bẫy & Sai lầm thường gặp]**
> • **Bẫy 1 — Đánh tráo $P(A \mid B)$ với $P(B \mid A)$ (Ngụy biện đảo điều kiện):** Tỉ lệ xét nghiệm dương tính khi mắc bệnh ($95\%$) khác hoàn toàn xác suất thực sự mắc bệnh khi xét nghiệm dương tính (có thể chỉ $16\%$ nếu bệnh hiếm!).
> • **Bẫy 2 — Bỏ quên nhánh $\overline{A}$ ở mẫu số công thức Bayes:** Một lỗi cực phổ biến là chỉ tính nhánh bệnh dương tính mà quên cộng thêm nhánh người lành dương tính giả vào mẫu số $P(B)$.
> • **Bẫy 3 — Nhân hai xác suất khi biến cố KHÔNG độc lập:** Khi rút lần lượt $2$ bi không hoàn lại, xác suất lần $2$ phụ thuộc vào kết quả lần $1$, nên $P(AB) = P(A)P(B \mid A) \neq P(A)P(B)$.
> • **Bẫy 4 — Nhầm giữa $P(AB)$ và $P(A \mid B)$:** Câu hỏi *"chọn ngẫu nhiên $1$ sản phẩm, tính xác suất nó vừa thuộc dây chuyền $2$ vừa bị lỗi"* là $P(D_2 L)$, còn *"biết sản phẩm đó bị lỗi, tính xác suất nó thuộc dây chuyền $2$"* mới là $P(D_2 \mid L)$.

> **[Ứng dụng thực tế]** Công thức Bayes là nền móng của **chẩn đoán y khoa dựa trên bằng chứng** (giải thích vì sao xét nghiệm sàng lọc bệnh hiếm luôn cần xét nghiệm khẳng định lần $2$), bộ lọc thư rác email (**Naive Bayes** tính xác suất thư rác khi xuất hiện từ khóa nghi ngờ), chấm điểm tín dụng ngân hàng và thuật toán định vị cảm biến của xe tự lái.""",
        "exercises": [
            {
                "source_label": "Ví dụ minh họa · Cơ bản · Chuyên đề 6 (Toán 12)",
                "prompt_markdown": r"Một nhà máy có hai dây chuyền sản xuất: dây chuyền $1$ sản xuất $60\%$ tổng sản phẩm với tỉ lệ lỗi $2\%$; dây chuyền $2$ sản xuất $40\%$ tổng sản phẩm với tỉ lệ lỗi $5\%$. Chọn ngẫu nhiên $1$ sản phẩm. a) Tính xác suất để sản phẩm đó bị lỗi. b) Giả sử sản phẩm lấy ra bị lỗi, tính xác suất để nó do dây chuyền $2$ sản xuất.",
                "hint_markdown": r"Dù dây chuyền $2$ chỉ làm $40\%$ sản lượng nhưng do tỉ lệ lỗi cao gấp $2{,}5$ lần nên nó chiếm tới $62{,}5\%$ tổng số sản phẩm lỗi.",
                "solution_markdown": r"""Gọi $D_1, D_2$ là biến cố sản phẩm thuộc dây chuyền $1, 2$; $L$ là biến cố sản phẩm bị lỗi.
Ta có $P(D_1) = 0{,}6;\; P(D_2) = 0{,}4;\; P(L|D_1) = 0{,}02;\; P(L|D_2) = 0{,}05$.
- a) Theo công thức xác suất toàn phần:
  $$P(L) = P(D_1)P(L|D_1) + P(D_2)P(L|D_2) = 0{,}6\cdot 0{,}02 + 0{,}4\cdot 0{,}05 = 0{,}012 + 0{,}020 = 0{,}032.$$
- b) Theo công thức Bayes:
  $$P(D_2|L) = \frac{P(D_2)P(L|D_2)}{P(L)} = \frac{0{,}020}{0{,}032} = \frac{5}{8} = 0{,}625.$$""",
            },
            {
                "source_label": "Vận dụng · Chuyên đề 6 (Toán 12)",
                "prompt_markdown": r"Khảo sát $200$ học sinh khối 12 về việc đăng ký bài thi tổ hợp Khoa học Tự nhiên (KHTN), ta có kết quả: trong $110$ học sinh nam có $66$ bạn chọn KHTN; trong $90$ học sinh nữ có $36$ bạn chọn KHTN. Chọn ngẫu nhiên $1$ học sinh. Gọi $A$ là biến cố chọn được học sinh nam và $B$ là biến cố chọn được học sinh chọn KHTN. Tính $P(B \mid A)$, $P(A \mid B)$ và xét xem hai biến cố $A, B$ có độc lập không.",
                "hint_markdown": r"Dùng công thức không gian mẫu thu hẹp $P(B \mid A) = \frac{n(AB)}{n(A)}$ và $P(A \mid B) = \frac{n(AB)}{n(B)}$. Sau đó so sánh $P(B \mid A)$ với $P(B)$ để kiểm tra tính độc lập.",
                "solution_markdown": r"""Từ dữ kiện khảo sát, ta có $n(\Omega) = 200$, $n(A) = 110$, $n(AB) = 66$ và tổng số học sinh chọn KHTN là $n(B) = 66 + 36 = 102$.
- **Xác suất chọn KHTN biết là học sinh nam:**
  $$P(B \mid A) = \frac{n(AB)}{n(A)} = \frac{66}{110} = \frac{3}{5} = 0{,}6.$$
- **Xác suất là học sinh nam biết đã chọn KHTN:**
  $$P(A \mid B) = \frac{n(AB)}{n(B)} = \frac{66}{102} = \frac{11}{17} \approx 0{,}647.$$
- **Kiểm tra tính độc lập:** Ta có $P(B) = \frac{102}{200} = 0{,}51 \neq P(B \mid A) = 0{,}6$. Do đó hai biến cố $A$ và $B$ **không độc lập** (tỉ lệ chọn KHTN phụ thuộc vào giới tính).""",
            },
            {
                "source_label": "Vận dụng cao · Chuyên đề 6 (Toán 12)",
                "prompt_markdown": r"Có hai hộp bi: Hộp I đựng $3$ bi trắng và $5$ bi đen; Hộp II đựng $4$ bi trắng và $2$ bi đen. Lấy ngẫu nhiên $1$ bi từ Hộp I bỏ sang Hộp II (không xem màu), sau đó lấy ngẫu nhiên $1$ bi từ Hộp II. a) Tính xác suất để bi lấy ra sau cùng từ Hộp II là bi trắng. b) Biết rằng bi lấy ra từ Hộp II là bi trắng, tính xác suất để viên bi đã chuyển từ Hộp I sang Hộp II ban đầu cũng là bi trắng.",
                "hint_markdown": r"Gọi $A$ là biến cố viên bi chuyển từ Hộp I sang Hộp II là bi trắng. Sau khi chuyển, Hộp II luôn có $7$ bi (gồm $5$ trắng nếu $A$ xảy ra, hoặc $4$ trắng nếu $\overline{A}$ xảy ra). Áp dụng công thức xác suất toàn phần rồi công thức Bayes.",
                "solution_markdown": r"""Gọi $A$ là biến cố viên bi chuyển từ Hộp I sang Hộp II là bi trắng, $B$ là biến cố viên bi lấy ra từ Hộp II là bi trắng.
Ta có $P(A) = \frac{3}{8}$ và $P(\overline{A}) = \frac{5}{8}$. Sau khi thêm $1$ bi, Hộp II có tổng cộng $7$ bi:
- Nếu $A$ xảy ra (chuyển bi trắng): Hộp II có $5$ trắng, $2$ đen $\Rightarrow P(B \mid A) = \frac{5}{7}$.
- Nếu $\overline{A}$ xảy ra (chuyển bi đen): Hộp II có $4$ trắng, $3$ đen $\Rightarrow P(B \mid \overline{A}) = \frac{4}{7}$.
- **a) Theo công thức xác suất toàn phần:**
  $$P(B) = P(A)P(B \mid A) + P(\overline{A})P(B \mid \overline{A}) = \frac{3}{8}\cdot\frac{5}{7} + \frac{5}{8}\cdot\frac{4}{7} = \frac{15 + 20}{56} = \frac{35}{56} = \frac{5}{8} = 0{,}625.$$
- **b) Theo công thức Bayes:**
  $$P(A \mid B) = \frac{P(A)P(B \mid A)}{P(B)} = \frac{\frac{15}{56}}{\frac{35}{56}} = \frac{15}{35} = \frac{3}{7} \approx 0{,}429.$$""",
            },
        ],
        "quiz": [
            _mc(
                r"Cho $P(B) = 0{,}5$ và $P(AB) = 0{,}2$. Giá trị $P(A|B)$ bằng:",
                [r"$0{,}1$", r"$0{,}4$", r"$0{,}7$", r"$2{,}5$"],
                1,
                r"$P(A|B) = \frac{P(AB)}{P(B)} = \frac{0{,}2}{0{,}5} = 0{,}4$.",
            ),
            _mc(
                r"Nếu $A$ và $B$ là hai biến cố độc lập với $P(B) > 0$ thì $P(A|B)$ bằng:",
                [r"$P(B)$", r"$P(A)$", r"$0$", r"$1$"],
                1,
                r"Khi $A, B$ độc lập thì việc $B$ xảy ra không ảnh hưởng đến xác suất của $A$, nên $P(A|B) = P(A)$.",
            ),
            _mc(
                r"Trong công thức Bayes, $P(A|B)$ được tính bằng:",
                [
                    r"$\frac{P(A)\cdot P(B|A)}{P(B)}$",
                    r"$\frac{P(B)\cdot P(B|A)}{P(A)}$",
                    r"$P(A)\cdot P(B)$",
                    r"$P(A) + P(B)$",
                ],
                0,
                r"Công thức Bayes: $P(A|B) = \frac{P(A)\cdot P(B|A)}{P(B)}$.",
            ),
            _mc(
                r"Một hộp có $3$ bi đỏ và $7$ bi xanh. Lấy lần lượt $2$ bi không hoàn lại. Biết bi thứ nhất màu đỏ, xác suất bi thứ hai cũng màu đỏ là:",
                [r"$\frac{3}{10}$", r"$\frac{2}{9}$", r"$\frac{2}{10}$", r"$\frac{1}{3}$"],
                1,
                r"Sau khi lấy $1$ bi đỏ, trong hộp còn $2$ bi đỏ trong tổng số $9$ bi, nên xác suất là $\frac{2}{9}$.",
            ),
            _tf(
                r"Tại một vùng dân cư, tỉ lệ người mắc một loại virus là $1\%$. Một bộ xét nghiệm nhanh cho kết quả dương tính với $95\%$ người thực sự mắc bệnh, nhưng cũng cho dương tính giả với $5\%$ người không mắc bệnh. Chọn ngẫu nhiên một người đi xét nghiệm:",
                [
                    r"Xác suất chọn được người không mắc bệnh là $0{,}99$.",
                    r"Xác suất người đó có kết quả dương tính là $0{,}059$.",
                    r"Nếu người đó có kết quả dương tính, xác suất người đó thực sự mắc bệnh lớn hơn $50\%$.",
                    r"Xác suất chọn được người mắc bệnh và cho kết quả âm tính giả là $0{,}0005$.",
                ],
                [True, True, False, True],
                r"a) Đúng | b) Đúng ($0{,}01\cdot 0{,}95 + 0{,}99\cdot 0{,}05 = 0{,}059$) | c) Sai ($\frac{0{,}0095}{0{,}059} \approx 16{,}1\%$) | d) Đúng ($0{,}01\cdot 0{,}05 = 0{,}0005$).",
            ),
            _sa(
                r"Cho $P(A) = 0{,}5$; $P(B) = 0{,}4$ và $P(AB) = 0{,}2$. Tính $P(A|B)$.",
                ["0.5", "0,5"],
                0.5,
                r"$P(A|B) = \frac{P(AB)}{P(B)} = \frac{0{,}2}{0{,}4} = 0{,}5$.",
            ),
            _sa(
                r"Với dữ kiện bài xét nghiệm ở Phần II (tỉ lệ bệnh $1\%$, dương tính thật $95\%$, dương tính giả $5\%$), nếu một người nhận kết quả dương tính thì xác suất người đó thực sự mắc bệnh là bao nhiêu (làm tròn đến hàng phần trăm)?",
                ["0.16", "0,16"],
                0.16,
                r"$P(\text{Bệnh}|\text{Dương}) = \frac{0{,}0095}{0{,}059} \approx 0{,}161 \approx 0{,}16$.",
            ),
        ],
    },

    # =========================================================================
    # CHUYÊN ĐỀ LỰA CHỌN 12.1: BIẾN NGẪU NHIÊN RỜI RẠC VÀ CÁC SỐ ĐẶC TRƯNG
    # =========================================================================
    {
        "id": "math-12-elective-1",
        "subject_id": "math",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chuyên đề lựa chọn 12.1: Biến ngẫu nhiên rời rạc và các số đặc trưng",
        "title": "Bảng phân bố xác suất, Kì vọng E(X), Phương sai V(X) & Phân bố nhị thức B(n; p)",
        "summary": "Lập bảng phân bố xác suất của biến ngẫu nhiên rời rạc X, tính kì vọng E(X), phương sai V(X), độ lệch chuẩn và áp dụng phân bố Bernoulli/nhị thức B(n; p).",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1207,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Lập thành thạo bảng phân bố xác suất của biến ngẫu nhiên rời rạc $X$; tính chính xác kì vọng $E(X)$, phương sai $V(X)$ và độ lệch chuẩn $\sigma(X)$; nhận diện chuẩn mô hình **phép thử Bernoulli** và **phân bố nhị thức $B(n; p)$** để giải quyết các bài toán thực tế về kiểm định chất lượng, bảo hiểm và ra quyết định đầu tư.

![Sơ đồ biểu đồ cột phân bố nhị thức B(n; p), kì vọng và độ lệch chuẩn](/diagrams/math/math-12-elective-1.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** **Biến ngẫu nhiên rời rạc $X$** là một quy tắc gán mỗi kết quả của phép thử ngẫu nhiên với một con số xác định thuộc tập hữu hạn $\{x_1, x_2, \dots, x_k\}$ (như số mặt ngửa khi tung $4$ đồng xu hay lợi nhuận của một hợp đồng bảo hiểm). **Kì vọng $E(X)$** chính là *giá trị trung bình dài hạn* mà $X$ hội tụ về khi lặp lại phép thử rất nhiều lần, còn **phương sai $V(X)$** và **độ lệch chuẩn $\sigma(X)$** đo mức độ biến động (rủi ro) của $X$ xoay quanh kì vọng đó.

#### 2.1. Bảng phân bố xác suất & Các số đặc trưng của $X$

Cho biến ngẫu nhiên rời rạc $X$ nhận các giá trị $x_1, x_2, \dots, x_k$ với các xác suất tương ứng $p_1, p_2, \dots, p_k$ (trong đó $p_i = P(X = x_i)$):

**Điều kiện chuẩn hóa bắt buộc của bảng phân bố xác suất:**
$$p_i \ge 0 \quad (\forall i = 1, \dots, k) \qquad \text{và} \qquad \sum_{i=1}^{k} p_i = p_1 + p_2 + \dots + p_k = 1$$

**Kì vọng (giá trị trung bình lý thuyết) của $X$:**
$$E(X) = \sum_{i=1}^{k} x_i p_i = x_1 p_1 + x_2 p_2 + \dots + x_k p_k$$

**Phương sai và Độ lệch chuẩn của $X$:**
$$V(X) = \sum_{i=1}^{k} \big(x_i - E(X)\big)^2 p_i = \sum_{i=1}^{k} x_i^2 p_i - [E(X)]^2,\qquad \sigma(X) = \sqrt{V(X)}$$

#### 2.2. Phép thử Bernoulli & Phân bố nhị thức $X \sim B(n; p)$

Nếu thực hiện $n$ phép thử Bernoulli **độc lập**, mỗi lần chỉ có $2$ kết quả (thành công với xác suất không đổi $p \in (0; 1)$ hoặc thất bại với xác suất $q = 1 - p$), thì số lần thành công $X$ tuân theo **phân bố nhị thức $B(n; p)$**:

**Công thức xác suất của phân bố nhị thức $X \sim B(n; p)$:**
$$P(X = k) = C_n^k \cdot p^k \cdot (1 - p)^{n - k} \qquad (k = 0, 1, \dots, n)$$

**Kì vọng, Phương sai và Độ lệch chuẩn của $X \sim B(n; p)$:**
$$E(X) = n\cdot p,\qquad V(X) = n\cdot p\cdot(1 - p),\qquad \sigma(X) = \sqrt{np(1 - p)}$$

| Mô hình phân bố | Tập giá trị của $X$ | Công thức $P(X = k)$ | Kì vọng $E(X)$ | Phương sai $V(X)$ |
| :--- | :--- | :--- | :--- | :--- |
| Rời rạc tổng quát | $\{x_1, x_2, \dots, x_m\}$ | Lập từ tổ hợp / đề cho ($\sum p_i = 1$) | $\sum x_i p_i$ | $\sum x_i^2 p_i - [E(X)]^2$ |
| Phân bố Bernoulli $B(1; p)$ | $\{0;\; 1\}$ | $P(X=1) = p$, $P(X=0) = 1 - p$ | $p$ | $p(1 - p)$ |
| Phân bố nhị thức $B(n; p)$ | $\{0;\; 1;\; \dots;\; n\}$ | $C_n^k p^k (1 - p)^{n - k}$ | $np$ | $np(1 - p)$ |

> **[Công thức trọng tâm]** Tính chất tuyến tính rất mạnh của $E(X)$ và $V(X)$ khi đổi đơn vị hoặc lập hàm lợi nhuận $Y = aX + b$:
> • **Kì vọng tuyến tính:** $E(aX + b) = a\cdot E(X) + b$ (với mọi hằng số thực $a, b$).
> • **Phương sai & Độ lệch chuẩn:** $V(aX + b) = a^2\cdot V(X)$ và $\sigma(aX + b) = \lvert a\rvert\cdot \sigma(X)$ (cộng hằng số $b$ không làm đổi rủi ro; nhân $a$ làm phương sai tăng $a^2$ lần!).
> • **Số lần thành công có xác suất lớn nhất (Mốt $k_0$) của $B(n; p)$:** Thỏa bất đẳng thức $(n + 1)p - 1 \le k_0 \le (n + 1)p$.

### 3. Phân dạng toán & Quy trình giải chi tiết

1. **Dạng 1: Lập bảng phân bố xác suất và tìm tham số ẩn.**
   - *Bước 1:* Liệt kê đầy đủ mọi giá trị $x_1 < x_2 < \dots < x_k$ mà $X$ có thể nhận.
   - *Bước 2:* Tính từng xác suất $p_i = P(X = x_i)$ (hoặc giải phương trình $\sum p_i = 1$ để tìm tham số ẩn, nhớ kiểm tra $p_i \ge 0$).
   - *Bước 3:* Tính $E(X) = \sum x_i p_i$, $E(X^2) = \sum x_i^2 p_i$, rồi suy ra $V(X) = E(X^2) - [E(X)]^2$ và $\sigma(X) = \sqrt{V(X)}$.
2. **Dạng 2: Biến ngẫu nhiên từ phép lấy mẫu không hoàn lại (phân bố siêu bội).**
   - *Bước 1:* Với hộp gồm $M$ vật tốt và $N - M$ vật xấu, lấy đồng thời $n$ vật: xác định miền giá trị của $X$ (số vật tốt lấy ra) và tính $P(X = k) = \frac{C_M^k \cdot C_{N - M}^{n - k}}{C_N^n}$.
   - *Bước 2:* Kiểm tra tổng các xác suất đúng bằng $1$ trước khi tính $E(X)$ và $V(X)$.
3. **Dạng 3: Nhận diện và giải bài toán phân bố nhị thức $B(n; p)$.**
   - *Bước 1:* Kiểm tra $4$ điều kiện: số phép thử $n$ cố định, các lần độc lập, chỉ có $2$ kết quả thành công/thất bại, xác suất thành công $p$ không đổi.
   - *Bước 2:* Dùng ngay $P(X = k) = C_n^k p^k (1 - p)^{n-k}$, $E(X) = np$, $V(X) = np(1 - p)$; với bài toán "ít nhất $1$ lần thành công", dùng biến cố đối $P(X \ge 1) = 1 - P(X = 0) = 1 - (1 - p)^n$.
4. **Dạng 4: Đánh giá rủi ro đầu tư, trò chơi công bằng và định giá bảo hiểm.**
   - *Bước 1:* Lập biến ngẫu nhiên lợi nhuận $Y$ (chú ý trừ chi phí ban đầu như tiền mua vé hay phí bảo hiểm).
   - *Bước 2:* Tính $E(Y)$ để đánh giá hiệu quả dài hạn ($E(Y) = 0$: trò chơi công bằng; $E(Y) > 0$: có lãi dài hạn) và so sánh $\sigma(Y)$ để chọn phương án ít rủi ro hơn.

> **[Ví dụ minh họa]** Một xạ thủ bắn độc lập $5$ phát đạn vào bia, xác suất bắn trúng đích ở mỗi phát đều là $0{,}8$. Gọi $X$ là số phát trúng đích. Tính $E(X)$, $V(X)$, xác suất bắn trúng đúng $4$ phát và xác suất bắn trúng ít nhất $1$ phát.
> • **Nhận diện mô hình:** $X$ là số lần thành công trong $5$ phép thử Bernoulli độc lập với $p = 0{,}8 \Rightarrow X \sim B(5; 0{,}8)$.
> • **Kì vọng & Phương sai:** $E(X) = 5\cdot 0{,}8 = 4$ (phát); $V(X) = 5\cdot 0{,}8\cdot 0{,}2 = 0{,}8 \Rightarrow \sigma(X) = \sqrt{0{,}8} \approx 0{,}894$.
> • **Xác suất:** $P(X = 4) = C_5^4 (0{,}8)^4 (0{,}2)^1 = 5\cdot 0{,}4096\cdot 0{,}2 = 0{,}4096$; $P(X \ge 1) = 1 - P(X = 0) = 1 - (0{,}2)^5 = 0{,}99968$.

### 4. Mẹo giải nhanh, Bẫy đề thi & Ứng dụng thực tế

> **[Mẹo giải nhanh]**
> • **Dùng tính năng phân bố trên CASIO fx-580VN X (`MENU 7`):** Chọn `4: Binomial PD` để tính tức thì $P(X = k)$, hoặc `↓ 1: Binomial CD` để tính nhanh xác suất tích lũy $P(X \le k)$ (rồi dùng $P(X \ge k) = 1 - P(X \le k - 1)$) mà không cần cộng tay nhiều tổ hợp!
> • **Tính nhanh $E(X), V(X)$ từ bảng phân bố bằng `MENU 6 1`:** Bật tần số, nhập giá trị $x_i$ vào cột `x` và xác suất $p_i$ vào cột `Freq` (vì $\sum p_i = 1$), bấm `OPTN 2` đọc ngay $\bar{x} = E(X)$, $\sigma^2 x = V(X)$ và $\sigma x = \sigma(X)$!

> **[Bẫy & Sai lầm thường gặp]**
> • **Bẫy 1 — Quên kiểm tra tổng $\sum p_i = 1$:** Khi lập bảng phân bố mà tổng xác suất khác $1$ nghĩa là chắc chắn bỏ sót trường hợp (ví dụ quên giá trị $X = 0$) hoặc tính nhầm tổ hợp.
> • **Bẫy 2 — Quên trừ $[E(X)]^2$ khi tính phương sai:** Công thức rút gọn là $V(X) = E(X^2) - [E(X)]^2$; nhiều học sinh dừng lại ngay ở $E(X^2) = \sum x_i^2 p_i$ nên ra kết quả quá lớn.
> • **Bẫy 3 — Áp dụng nhầm $B(n; p)$ cho phép rút không hoàn lại:** Khi lấy đồng thời $2$ sản phẩm từ hộp chỉ có $10$ sản phẩm, các lần lấy **không độc lập**, do đó phải dùng tổ hợp chứ không được dùng công thức nhị thức $B(n; p)$!
> • **Bẫy 4 — Hiểu nhầm $E(X)$ phải là một giá trị cụ thể của $X$:** Kì vọng là trung bình dài hạn nên hoàn toàn có thể là số thập phân không xuất hiện trong tập giá trị của $X$ (ví dụ tung xúc xắc có $E(X) = 3{,}5$).

> **[Ứng dụng thực tế]** Biến ngẫu nhiên rời rạc và phân bố nhị thức là nền tảng của **ngành bảo hiểm & định phí (Actuarial Science)** giúp tính mức phí hợp đồng có lợi nhuận kì vọng dương bền vững, kiểm soát chất lượng lô hàng bằng lấy mẫu thống kê, đánh giá hiệu quả thử nghiệm lâm sàng thuốc mới và cân bằng lợi nhuận – rủi ro trong đầu tư chứng khoán.""",
        "exercises": [
            {
                "source_label": "Ví dụ minh họa · Cơ bản · Chuyên đề 12.1 (Toán 12)",
                "prompt_markdown": r"Tung một đồng xu cân đối $4$ lần độc lập. Gọi $X$ là số lần xuất hiện mặt ngửa. Tính kì vọng $E(X)$, phương sai $V(X)$ và xác suất $P(X = 2)$.",
                "hint_markdown": r"Nhận diện được mô hình $B(n; p)$ giúp tính $E(X)$ và $V(X)$ chỉ trong một dòng thay vì lập cả bảng phân bố.",
                "solution_markdown": r"""$X$ tuân theo phân bố nhị thức $B(4; 0{,}5)$.
- $E(X) = 4 \cdot 0{,}5 = 2$; $V(X) = 4 \cdot 0{,}5 \cdot 0{,}5 = 1$.
- $P(X = 2) = C_4^2 \cdot (0{,}5)^2 \cdot (0{,}5)^2 = \frac{6}{16} = 0{,}375$.""",
            },
            {
                "source_label": "Vận dụng · Chuyên đề 12.1 (Toán 12)",
                "prompt_markdown": r"Một hộp đựng $6$ sản phẩm tốt và $4$ sản phẩm lỗi. Lấy ngẫu nhiên đồng thời $2$ sản phẩm từ hộp. Gọi $X$ là số sản phẩm lỗi trong $2$ sản phẩm lấy ra. Lập bảng phân bố xác suất của $X$, sau đó tính kì vọng $E(X)$ và phương sai $V(X)$.",
                "hint_markdown": r"Vì lấy đồng thời (không hoàn lại) nên không dùng phân bố nhị thức; hãy tính từng xác suất $P(X = k) = \frac{C_4^k C_6^{2 - k}}{C_{10}^2}$ với $k \in \{0; 1; 2\}$ và kiểm tra tổng bằng $1$.",
                "solution_markdown": r"""Không gian mẫu có số phần tử $n(\Omega) = C_{10}^2 = 45$. Biến ngẫu nhiên $X$ nhận các giá trị $0; 1; 2$:
- $P(X = 0) = \frac{C_6^2}{45} = \frac{15}{45} = \frac{1}{3}$.
- $P(X = 1) = \frac{C_6^1 \cdot C_4^1}{45} = \frac{24}{45} = \frac{8}{15}$.
- $P(X = 2) = \frac{C_4^2}{45} = \frac{6}{45} = \frac{2}{15}$.
*(Kiểm tra: $\frac{1}{3} + \frac{8}{15} + \frac{2}{15} = \frac{5 + 8 + 2}{15} = 1$, bảng phân bố hợp lệ.)*
- **Kì vọng:**
  $$E(X) = 0\cdot\frac{1}{3} + 1\cdot\frac{8}{15} + 2\cdot\frac{2}{15} = \frac{12}{15} = \frac{4}{5} = 0{,}8.$$
- **Phương sai:** Ta có $E(X^2) = 0^2\cdot\frac{1}{3} + 1^2\cdot\frac{8}{15} + 2^2\cdot\frac{2}{15} = \frac{16}{15}$, do đó:
  $$V(X) = E(X^2) - [E(X)]^2 = \frac{16}{15} - \left(\frac{4}{5}\right)^2 = \frac{16}{15} - \frac{16}{25} = \frac{32}{75} \approx 0{,}427.$$""",
            },
            {
                "source_label": "Vận dụng cao · Chuyên đề 12.1 (Toán 12)",
                "prompt_markdown": r"Một công ty bảo hiểm bán gói bảo hiểm tai nạn thời hạn $1$ năm với mức phí $2$ triệu đồng/năm. Nếu người tham gia gặp tai nạn (xác suất $0{,}015$), công ty phải chi trả bồi thường $100$ triệu đồng; nếu không gặp tai nạn, công ty không phải chi trả. Gọi $Y$ (triệu đồng) là lợi nhuận công ty thu được từ một hợp đồng. Lập bảng phân bố xác suất của $Y$, tính lợi nhuận kì vọng $E(Y)$ và độ lệch chuẩn $\sigma(Y)$ (làm tròn đến hàng phần trăm).",
                "hint_markdown": r"Nếu gặp tai nạn, công ty đã thu phí $2$ triệu và chi trả $100$ triệu nên lợi nhuận ròng là $2 - 100 = -98$ triệu đồng. Có thể dùng trực tiếp bảng phân bố hoặc viết $Y = 2 - 100X$ với $X \sim B(1; 0{,}015)$ để tính cực nhanh!",
                "solution_markdown": r"""Xác suất khách hàng không gặp tai nạn là $1 - 0{,}015 = 0{,}985$. Biến ngẫu nhiên lợi nhuận $Y$ (triệu đồng) có bảng phân bố xác suất:
- $Y = 2$ với xác suất $p_1 = 0{,}985$ (không xảy ra tai nạn).
- $Y = 2 - 100 = -98$ với xác suất $p_2 = 0{,}015$ (xảy ra tai nạn).
- **Lợi nhuận kì vọng:**
  $$E(Y) = 2\cdot 0{,}985 + (-98)\cdot 0{,}015 = 1{,}97 - 1{,}47 = 0{,}5\text{ (triệu đồng)}.$$
- **Phương sai và Độ lệch chuẩn:**
  $$V(Y) = (2 - 0{,}5)^2\cdot 0{,}985 + (-98 - 0{,}5)^2\cdot 0{,}015 = 2{,}21625 + 145{,}53375 = 147{,}75.$$
  $$\sigma(Y) = \sqrt{147{,}75} \approx 12{,}16\text{ (triệu đồng)}.$$
  *(Nhận xét: Vì $E(Y) = 0{,}5 > 0$, khi bán số lượng lớn hợp đồng, trung bình mỗi hợp đồng mang lại cho công ty lợi nhuận kì vọng $500\,000$ đồng.)*""",
            },
        ],
        "quiz": [
            _mc(
                r"Tổng tất cả các xác suất trong bảng phân bố xác suất của một biến ngẫu nhiên rời rạc luôn bằng:",
                [r"$0$", r"$0{,}5$", r"$1$", r"$n$"],
                2,
                r"Theo tính chất bảng phân bố xác suất, $\sum p_i = 1$.",
            ),
            _mc(
                r"Biến ngẫu nhiên $X$ tuân theo phân bố nhị thức $B(20; 0{,}4)$ có kì vọng $E(X)$ bằng:",
                [r"$8$", r"$4{,}8$", r"$12$", r"$20$"],
                0,
                r"$E(X) = np = 20 \cdot 0{,}4 = 8$.",
            ),
            _mc(
                r"Với $X \sim B(10; 0{,}5)$, phương sai $V(X)$ bằng:",
                [r"$5$", r"$2{,}5$", r"$10$", r"$1{,}25$"],
                1,
                r"$V(X) = np(1 - p) = 10 \cdot 0{,}5 \cdot 0{,}5 = 2{,}5$.",
            ),
            _mc(
                r"Một biến ngẫu nhiên $X$ nhận giá trị $1$ với xác suất $0{,}3$ và giá trị $0$ với xác suất $0{,}7$. Kì vọng $E(X)$ là:",
                [r"$0{,}7$", r"$0{,}3$", r"$0{,}5$", r"$1$"],
                1,
                r"$E(X) = 1\cdot 0{,}3 + 0\cdot 0{,}7 = 0{,}3$.",
            ),
            _tf(
                r"Biến ngẫu nhiên rời rạc $X$ có bảng phân bố: $X = 0\;(p = 0{,}2)$; $X = 1\;(p = 0{,}5)$; $X = 2\;(p = 0{,}3)$. Xét các khẳng định sau:",
                [
                    r"Tổng các xác suất bằng $1$ nên bảng phân bố hợp lệ.",
                    r"Kì vọng của $X$ là $E(X) = 1{,}1$.",
                    r"Giá trị $E(X^2) = 1{,}7$.",
                    r"Phương sai của $X$ là $V(X) = 0{,}6$.",
                ],
                [True, True, True, False],
                r"a) Đúng | b) Đúng | c) Đúng ($0 + 0{,}5 + 4\cdot 0{,}3 = 1{,}7$) | d) Sai ($V(X) = 1{,}7 - 1{,}1^2 = 0{,}49$).",
            ),
            _sa(
                r"Cho biến ngẫu nhiên rời rạc $X$ nhận các giá trị $0; 1; 2$ với xác suất tương ứng $0{,}2; 0{,}5; 0{,}3$. Tính kì vọng $E(X)$.",
                ["1.1", "1,1"],
                1.1,
                r"$E(X) = 0\cdot 0{,}2 + 1\cdot 0{,}5 + 2\cdot 0{,}3 = 1{,}1$.",
            ),
            _sa(
                r"Cho $X$ tuân theo phân bố nhị thức $B(10; 0{,}3)$. Tính phương sai $V(X)$.",
                ["2.1", "2,1"],
                2.1,
                r"$V(X) = 10 \cdot 0{,}3 \cdot 0{,}7 = 2{,}1$.",
            ),
        ],
    },

    # =========================================================================
    # CHUYÊN ĐỀ LỰA CHỌN 12.2: ỨNG DỤNG TOÁN HỌC TRONG TÀI CHÍNH
    # =========================================================================
    {
        "id": "math-12-elective-2",
        "subject_id": "math",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chuyên đề lựa chọn 12.2: Ứng dụng toán học trong tài chính",
        "title": "Lãi đơn, Lãi kép, Lãi suất thực (EAR) & Bài toán trả góp",
        "summary": "Phân biệt và tính toán lãi đơn, lãi kép, lãi suất thực hàng năm (EAR), trả góp đều hàng kì và lạm phát trong tài chính cá nhân.",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1208,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Phân biệt rõ bản chất và tính toán chính xác **lãi đơn**, **lãi kép**, **lãi suất danh nghĩa** và **lãi suất thực hàng năm (EAR)**; thành thạo mô hình gửi tiết kiệm định kì, bài toán vay trả góp đều theo dư nợ giảm dần và phân tích tác động của lạm phát để lập kế hoạch tài chính cá nhân thông minh.

![Sơ đồ so sánh đường cong tăng trưởng lãi đơn và lãi kép theo thời gian](/diagrams/math/math-12-elective-2.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** **Giá trị thời gian của tiền** (Time Value of Money) xuất phát từ quy luật $1$ đồng ngày hôm nay có giá trị lớn hơn $1$ đồng trong tương lai vì nó có khả năng sinh lời ngay lập tức. Với **lãi đơn**, tiền lãi mỗi kì luôn cố định chỉ tính trên vốn gốc ban đầu (tăng trưởng đường thẳng theo cấp số cộng); còn với **lãi kép**, tiền lãi mỗi kì được nhập vào gốc để sinh thêm lãi ở các kì tiếp theo — hiệu ứng *"lãi mẹ đẻ lãi con"* tạo nên đường cong hàm mũ tăng tốc vượt bậc trong dài hạn.

#### 2.1. Hệ thống công thức tài chính cốt lõi

Ký hiệu $P$ là vốn gốc ban đầu, $r$ là lãi suất **mỗi kì hạn** (dạng thập phân, ví dụ $6\% = 0{,}06$), $n$ là tổng số kì hạn:

**Tổng tiền nhận được theo hình thức Lãi đơn:**
$$T = P(1 + n\cdot r)$$

**Tổng tiền nhận được theo hình thức Lãi kép định kì:**
$$T = P(1 + r)^n$$

**Lãi suất thực hàng năm (EAR — ghép lãi $m$ lần/năm):**
$$r_{\text{thực}} = \left(1 + \frac{r}{m}\right)^m - 1$$

**Gửi tiết kiệm đều đặn số tiền $A$ vào đầu mỗi kì (sau $n$ kì):**
$$T_n = \frac{A(1 + r)\left[(1 + r)^n - 1\right]}{r}$$

**Vay vốn $P$, trả góp đều số tiền $A$ vào cuối mỗi kì trong $n$ kì:**
$$A = \frac{P \cdot r \cdot (1 + r)^n}{(1 + r)^n - 1}$$

**Phương trình Fisher (Lãi suất thực sau lạm phát $i$):**
$$1 + r_{\text{sức mua}} = \frac{1 + r_{\text{danh nghĩa}}}{1 + i} \approx 1 + (r_{\text{danh nghĩa}} - i)$$

#### 2.2. Bảng đối chiếu các mô hình tài chính thường gặp

| Mô hình tài chính | Công thức chủ lực | Bản chất toán học & Lưu ý áp dụng |
| :--- | :--- | :--- |
| Lãi đơn | $T = P(1 + nr)$ | Tăng tuyến tính (cấp số cộng); tiền lãi $L = Pnr$ |
| Lãi kép định kì | $T = P(1 + r)^n$ | Tăng theo hàm mũ (cấp số nhân); $r$ và $n$ phải **cùng đơn vị kì** |
| Lãi kép liên tục ($m \to +\infty$) | $T = P\cdot e^{rt}$ | Giới hạn trên của lãi kép với lãi suất danh nghĩa $r$/năm trong $t$ năm |
| Gửi góp cuối mỗi kì | $T_n = \frac{A\left[(1 + r)^n - 1\right]}{r}$ | Gửi **đầu kì** nhân thêm $(1 + r)$ vì mỗi khoản gửi sớm hơn $1$ kì |
| Dư nợ còn lại sau $k$ kì trả góp | $D_k = P(1 + r)^k - A\cdot\frac{(1 + r)^k - 1}{r}$ | Đặt $D_n = 0$ suy ra ngay công thức số tiền trả góp đều $A$ |
| Lạm phát & Sức mua | $P_{\text{thực}} = \frac{T}{(1 + i)^n}$ | Sức mua tăng khi $r_{\text{thực}} > i$; giảm (lãi suất thực âm) khi $r_{\text{thực}} < i$ |

> **[Công thức trọng tâm]** Các bài toán ngược và quy tắc ước lượng nhanh trong tài chính:
> • **Tìm số kì $n$ để vốn $P$ đạt mục tiêu $T$ theo lãi kép:** $n = \log_{1 + r}\left(\frac{T}{P}\right) = \frac{\ln(T/P)}{\ln(1 + r)}$ (nếu hỏi số kì nguyên tối thiểu thì **làm tròn lên** $\lceil n \rceil$).
> • **Tìm lãi suất mỗi kì $r$ khi biết $P, T, n$:** $r = \sqrt[n]{\frac{T}{P}} - 1$.
> • **Quy tắc $72$ (nhân đôi tài sản):** Với lãi kép $R\%$/năm, thời gian để số tiền tăng gấp đôi xấp xỉ $n \approx \frac{72}{R}$ năm (ví dụ gửi lãi suất $8\%$/năm thì sau khoảng $\frac{72}{8} = 9$ năm tiền tăng gấp đôi!).

### 3. Phân dạng toán & Quy trình giải chi tiết

1. **Dạng 1: Tính giá trị tương lai $T$, vốn gốc $P$, lãi suất $r$ hoặc thời gian $n$ (lãi đơn & lãi kép).**
   - *Bước 1:* Đồng bộ đơn vị giữa kì ghép lãi và lãi suất $r$ (theo tháng chia $12$, theo quý chia $4$, theo nửa năm chia $2$).
   - *Bước 2:* Chọn đúng công thức $T = P(1 + nr)$ hay $T = P(1 + r)^n$; dùng lôgarit tìm $n$ hoặc khai căn bậc $n$ tìm $r$.
2. **Dạng 2: Tính lãi suất thực hàng năm (EAR) và so sánh gói gửi/vay.**
   - *Bước 1:* Xác định số lần ghép lãi trong $1$ năm ($m = 1, 2, 4, 12, 365$) và lãi suất mỗi kì $\frac{r}{m}$.
   - *Bước 2:* Tính $r_{\text{thực}} = \left(1 + \frac{r}{m}\right)^m - 1$; khi so sánh hai ngân hàng có kì hạn khác nhau, chọn gói có EAR cao hơn (nếu gửi tiết kiệm) hoặc EAR thấp hơn (nếu đi vay).
3. **Dạng 3: Gửi tiết kiệm đều định kì hàng tháng / hàng quý.**
   - *Bước 1:* Đọc kĩ đề xem gửi tiền vào **đầu mỗi kì** (công thức có nhân $(1 + r)$) hay **cuối mỗi kì** (không nhân $(1 + r)$).
   - *Bước 2:* Thay đúng $A, r, n$ để tìm tổng số tiền $T_n$, hoặc giải phương trình tìm $A$ cần gửi mỗi tháng để đạt mục tiêu tài chính $T_n$.
4. **Dạng 4: Bài toán vay trả góp đều và đánh giá tác động lạm phát.**
   - *Bước 1:* Tính số tiền phải trả cố định mỗi kì $A = \frac{P r (1 + r)^n}{(1 + r)^n - 1}$.
   - *Bước 2:* Tính tổng số tiền phải trả $nA$, tổng tiền lãi $nA - P$, hoặc dư nợ còn lại sau $k$ kì nếu muốn tất toán sớm.

> **[Ví dụ minh họa]** Một sinh viên gửi tiết kiệm đều đặn $2$ triệu đồng vào **đầu mỗi tháng** trong suốt $12$ tháng với lãi suất $0{,}5\%$/tháng (tính theo lãi kép). Tính tổng số tiền sinh viên nhận được ngay sau khi kết thúc $12$ tháng (làm tròn đến hàng phần trăm của triệu đồng).
> • **Thiết lập:** $A = 2$ (triệu đồng), $r = 0{,}005$, $n = 12$ tháng (gửi đầu kì).
> • **Tính toán:** $T_{12} = \frac{2(1 + 0{,}005)\left[(1 + 0{,}005)^{12} - 1\right]}{0{,}005} = \frac{2{,}01\cdot(1{,}0616778 - 1)}{0{,}005} \approx 24{,}79$ (triệu đồng).
> • **Nhận xét:** Tổng tiền gốc tự góp là $24$ triệu đồng, tiền lãi tích lũy được khoảng $0{,}79$ triệu đồng.

### 4. Mẹo giải nhanh, Bẫy đề thi & Ứng dụng thực tế

> **[Mẹo giải nhanh]**
> • **Tránh sai số làm tròn bằng phím nhớ máy tính (`STO A`):** Luôn tính $K = (1 + r)^n$ lưu nguyên $10$ chữ số vào biến nhớ `A` rồi mới bấm $\frac{P \cdot r \cdot A}{A - 1}$ hoặc dùng trực tiếp `SHIFT SOLVE` để tìm ẩn $n, r, P, A$ chính xác tới từng nghìn đồng!
> • **Tự kiểm tra kết quả trả góp:** Số tiền trả hàng tháng $A$ luôn phải **lớn hơn** $\frac{P}{n}$ (tiền gốc chia đều) nhưng **nhỏ hơn** $\frac{P}{n} + P\cdot r$ (gốc chia đều cộng lãi tháng đầu tiên). Nếu kết quả nằm ngoài khoảng này thì chắc chắn bấm nhầm công thức!

> **[Bẫy & Sai lầm thường gặp]**
> • **Bẫy 1 — Quên chia lãi suất danh nghĩa cho số kì ghép lãi $m$:** Đề cho lãi suất $12\%$/năm ghép lãi theo quý nhưng học sinh lại thay $r = 0{,}12$ cho mỗi quý (đúng phải là $r = \frac{12\%}{4} = 3\% = 0{,}03$ mỗi quý!).
> • **Bẫy 2 — Nhầm giữa "gửi đầu kì" và "gửi cuối kì":** Gửi vào đầu mỗi tháng luôn lớn hơn gửi vào cuối mỗi tháng đúng hệ số $(1 + r)$; đọc thiếu chữ *"đầu"* hoặc *"cuối"* là mất trọn điểm câu trả lời ngắn.
> • **Bẫy 3 — Làm tròn trung gian $(1 + r)^n$ quá sớm:** Chỉ lấy $(1{,}01)^{12} \approx 1{,}13$ thay vì $1{,}126825$ sẽ làm sai lệch số tiền trả góp hàng trăm nghìn đồng.
> • **Bẫy 4 — Nhầm lẫn EAR với lãi suất thực sau lạm phát:** Ghép lãi nhiều lần trong năm làm EAR *cao hơn* lãi suất danh nghĩa, trong khi lạm phát dương làm sức mua thực tế *thấp hơn* lãi suất danh nghĩa.

> **[Ứng dụng thực tế]** Toán tài chính giúp mỗi cá nhân lập kế hoạch quỹ hưu trí và tích lũy mua nhà tận dụng sức mạnh lãi kép càng sớm càng tốt, đọc hiểu minh bạch bảng lịch trả nợ khi vay tiêu dùng / vay mua nhà (phân biệt rõ dư nợ gốc ban đầu với dư nợ giảm dần), và đánh giá hiệu quả thực của các kênh đầu tư trước lạm phát.""",
        "exercises": [
            {
                "source_label": "Ví dụ minh họa · Cơ bản · Chuyên đề 12.2 (Toán 12)",
                "prompt_markdown": r"Một người gửi tiết kiệm $100$ triệu đồng vào ngân hàng theo hình thức lãi kép với lãi suất $6\%$/năm, kì hạn $1$ năm. Hỏi sau $3$ năm người đó nhận được tổng cộng bao nhiêu triệu đồng (làm tròn đến hàng phần trăm)?",
                "hint_markdown": r"""Nếu gửi lãi đơn cùng mức $6\%$/năm thì sau $3$ năm chỉ nhận $118$ triệu đồng; phần chênh lệch $1{,}10$ triệu chính là "lãi mẹ đẻ lãi con".""",
                "solution_markdown": r"Áp dụng công thức lãi kép với $P = 100$, $r = 0{,}06$, $n = 3$: $$T = 100 \cdot (1 + 0{,}06)^3 = 100 \cdot 1{,}191016 \approx 119{,}10\text{ (triệu đồng)}.$$",
            },
            {
                "source_label": "Vận dụng · Chuyên đề 12.2 (Toán 12)",
                "prompt_markdown": r"Một người gửi $200$ triệu đồng vào ngân hàng với lãi suất danh nghĩa $8\%$/năm, hình thức lãi kép, ghép lãi theo quý ($4$ quý/năm). a) Tính lãi suất thực hàng năm (EAR, đơn vị $\%$, làm tròn đến hàng phần trăm). b) Hỏi sau ít nhất bao nhiêu quý trọn vẹn thì tổng số tiền nhận được vượt quá $300$ triệu đồng?",
                "hint_markdown": r"Trước tiên quy đổi lãi suất mỗi quý $r_q = \frac{8\%}{4} = 2\% = 0{,}02$. Câu b) thiết lập bất phương trình $200(1{,}02)^n > 300$ rồi lấy lôgarit hai vế và làm tròn lên số nguyên.",
                "solution_markdown": r"""Lãi suất mỗi quý là $r_q = \frac{8\%}{4} = 2\% = 0{,}02$.
- **a) Lãi suất thực hàng năm (EAR):**
  $$r_{\text{thực}} = (1 + 0{,}02)^4 - 1 = 1{,}08243216 - 1 \approx 0{,}0824 = 8{,}24\%.$$
- **b) Số quý trọn vẹn tối thiểu để tổng tiền vượt quá $300$ triệu đồng:**
  Gọi $n \in \mathbb{N}^*$ là số quý gửi tiền. Ta cần:
  $$200\cdot(1{,}02)^n > 300 \Leftrightarrow (1{,}02)^n > 1{,}5 \Leftrightarrow n > \log_{1{,}02}(1{,}5) = \frac{\ln 1{,}5}{\ln 1{,}02} \approx 20{,}48.$$
  Vậy sau ít nhất **$21$ quý** trọn vẹn (tương đương $5$ năm $3$ tháng), tổng số tiền nhận được sẽ vượt quá $300$ triệu đồng.""",
            },
            {
                "source_label": "Vận dụng cao · Chuyên đề 12.2 (Toán 12)",
                "prompt_markdown": r"Một gia đình vay ngân hàng $120$ triệu đồng để đầu tư thiết bị theo hình thức trả góp đều số tiền $A$ vào cuối mỗi tháng trong đúng $12$ tháng, lãi suất $1\%$/tháng tính trên dư nợ giảm dần. a) Tính số tiền cố định $A$ phải trả cuối mỗi tháng (làm tròn đến hàng nghìn đồng). b) Tính tổng số tiền lãi mà gia đình đã trả sau $12$ tháng (làm tròn đến hàng nghìn đồng).",
                "hint_markdown": r"Áp dụng công thức vay trả góp $A = \frac{P \cdot r \cdot (1 + r)^n}{(1 + r)^n - 1}$ với $P = 120$ triệu, $r = 0{,}01$, $n = 12$. Giữ nguyên giá trị chính xác của $A$ trên máy tính khi nhân với $12$ để tìm tổng tiền lãi $12A - P$.",
                "solution_markdown": r"""Ta có $P = 120$ triệu đồng, lãi suất tháng $r = 1\% = 0{,}01$ và số kì hạn $n = 12$ tháng.
- **a) Số tiền trả góp đều $A$ vào cuối mỗi tháng:**
  $$A = \frac{120 \cdot 0{,}01 \cdot (1{,}01)^{12}}{(1{,}01)^{12} - 1} \approx \frac{1{,}2 \cdot 1{,}12682503}{0{,}12682503} \approx 10{,}661855\text{ (triệu đồng)}.$$
  Làm tròn đến hàng nghìn đồng, mỗi tháng gia đình phải trả khoảng **$10\,662\,000$ đồng**.
- **b) Tổng số tiền lãi phải trả sau $12$ tháng:**
  Tổng số tiền gia đình thanh toán trong $12$ tháng là $12A \approx 127{,}942256$ triệu đồng. Do đó tổng tiền lãi là:
  $$L = 12A - P \approx 127{,}942256 - 120 = 7{,}942256\text{ (triệu đồng)} \approx 7\,942\,000\text{ đồng}.$$""",
            },
        ],
        "quiz": [
            _mc(
                r"Gửi $20$ triệu đồng theo lãi đơn $5\%$/năm trong $4$ năm, số tiền lãi nhận được là:",
                [r"$4$ triệu đồng", r"$24$ triệu đồng", r"$1$ triệu đồng", r"$4{,}31$ triệu đồng"],
                0,
                r"Tiền lãi đơn: $20 \cdot 4 \cdot 5\% = 4$ triệu đồng.",
            ),
            _mc(
                r"Công thức tính tổng số tiền nhận được sau $n$ kì gửi vốn $P$, lãi suất $r$/kì theo lãi kép là:",
                [r"$P(1 + nr)$", r"$P(1 + r)^n$", r"$P\cdot r^n$", r"$P(1 - r)^n$"],
                1,
                r"Công thức lãi kép chuẩn là $T = P(1 + r)^n$.",
            ),
            _mc(
                r"Lãi suất danh nghĩa $12\%$/năm, ghép lãi theo tháng thì lãi suất mỗi tháng là:",
                [r"$12\%$", r"$6\%$", r"$1\%$", r"$3\%$"],
                2,
                r"Một năm có $12$ tháng nên lãi suất mỗi tháng là $12\% / 12 = 1\%$.",
            ),
            _mc(
                r"Nếu tỉ lệ lạm phát là $4\%$/năm và lãi suất tiết kiệm là $6\%$/năm thì sức mua thực tế của khoản tiết kiệm:",
                [r"Tăng lên", r"Giảm đi", r"Không đổi", r"Bằng $0$"],
                0,
                r"Vì lãi suất danh nghĩa ($6\%$) lớn hơn tỉ lệ lạm phát ($4\%$) nên sức mua thực tế tăng lên.",
            ),
            _tf(
                r"Một ngân hàng niêm yết lãi suất danh nghĩa $12\%$/năm, ghép lãi theo quý ($4$ quý/năm). Xét các khẳng định sau:",
                [
                    r"Lãi suất mỗi quý là $3\%$.",
                    r"Trong $1$ năm có $4$ kì ghép lãi.",
                    r"Lãi suất thực hàng năm lớn hơn $12\%$.",
                    r"Gửi $100$ triệu đồng sau đúng $1$ năm sẽ nhận về ít hơn $112$ triệu đồng.",
                ],
                [True, True, True, False],
                r"a) Đúng | b) Đúng | c) Đúng | d) Sai (nhận $100(1{,}03)^4 \approx 112{,}55$ triệu đồng).",
            ),
            _sa(
                r"Gửi $50$ triệu đồng theo hình thức lãi đơn với lãi suất $8\%$/năm. Hỏi sau $2$ năm nhận được cả gốc lẫn lãi là bao nhiêu triệu đồng?",
                ["58"],
                58,
                r"$T = 50 \cdot (1 + 2 \cdot 0{,}08) = 58$ triệu đồng.",
                unit="triệu đồng",
            ),
            _sa(
                r"Với lãi suất danh nghĩa $12\%$/năm ghép lãi theo quý, tính lãi suất thực hàng năm (đơn vị $\%$, làm tròn đến hàng phần mười).",
                ["12.6", "12,6"],
                12.6,
                r"$r_{\text{thực}} = (1 + 0{,}03)^4 - 1 \approx 0{,}1255 \approx 12{,}6\%$.",
                unit="%",
                tolerance=0.05,
            ),
        ],
    },

    # =========================================================================
    # CHUYÊN ĐỀ LỰA CHỌN 12.3: ỨNG DỤNG TOÁN HỌC GIẢI BÀI TOÁN TỐI ƯU
    # =========================================================================
    {
        "id": "math-12-elective-3",
        "subject_id": "math",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chuyên đề lựa chọn 12.3: Ứng dụng toán học giải bài toán tối ưu",
        "title": "Quy hoạch tuyến tính & Tối ưu hóa bằng Đạo hàm / Bất đẳng thức",
        "summary": "Thiết lập và giải bài toán quy hoạch tuyến tính, bài toán tối ưu chi phí, diện tích, thể tích, lợi nhuận trong kỹ thuật và kinh tế.",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1209,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Mô hình hóa và giải thành thạo các **bài toán quy hoạch tuyến tính** (tối ưu sản xuất, bài toán vận tải, phân bổ tài nguyên) bằng phương pháp hình học miền đa giác lồi; kết hợp linh hoạt **đạo hàm** và **bất đẳng thức Cô-si (AM–GM)** để giải các bài toán tối ưu chi phí, diện tích, thể tích, thời gian và lợi nhuận trong kinh tế – kỹ thuật.

![Sơ đồ miền chấp nhận được của quy hoạch tuyến tính và cực trị hàm mục tiêu](/diagrams/math/math-12-elective-3.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** Mọi bài toán tối ưu thực tế đều gồm $3$ thành phần: **biến quyết định** (đại lượng ta có thể điều chỉnh), **hệ ràng buộc** (nguồn lực hữu hạn tạo nên *miền chấp nhận được* $\Omega$) và **hàm mục tiêu** $F$ cần tối đa hóa (lợi nhuận, thể tích, diện tích) hoặc tối thiểu hóa (chi phí, nguyên vật liệu, thời gian). Khi $F$ và các ràng buộc đều bậc nhất (tuyến tính), các đường đồng mức $ax + by = m$ là đường thẳng song song nên cực trị luôn nằm tại **đỉnh của đa giác**; khi $F$ phi tuyến, cực trị nằm tại **điểm dừng** ($f'(x) = 0$) hoặc tại **biên** của miền xác định.

#### 2.1. Quy hoạch tuyến tính & Công cụ tối ưu giải tích

**Định lí cơ bản Quy hoạch tuyến tính trên miền đa giác lồi:**
$$F(x; y) = ax + by \quad \text{đạt GTLN / GTNN tại ít nhất một đỉnh của miền nghiệm}$$

**Điều kiện cực trị lợi nhuận (Doanh thu biên = Chi phí biên):**
$$L(x) = R(x) - C(x) \Rightarrow L'(x) = 0 \Leftrightarrow R'(x) = C'(x)$$

**Bất đẳng thức Cô-si (AM–GM) cho hai số dương $a, b > 0$:**
$$a + b \ge 2\sqrt{ab} \qquad (\text{dấu "=" xảy ra} \Leftrightarrow a = b)$$

**Bất đẳng thức Cô-si (AM–GM) cho ba số dương $a, b, c > 0$:**
$$a + b + c \ge 3\sqrt[3]{abc} \qquad (\text{dấu "=" xảy ra} \Leftrightarrow a = b = c)$$

#### 2.2. Bảng lựa chọn phương pháp giải cho từng lớp bài toán tối ưu

| Lớp bài toán tối ưu | Dấu hiệu nhận diện | Công cụ giải chủ lực | Điều kiện bắt buộc kiểm tra |
| :--- | :--- | :--- | :--- |
| Quy hoạch tuyến tính $2$ ẩn | $F = ax + by$ và hệ BPT bậc nhất ($x \ge 0, y \ge 0$) | Vẽ miền đa giác lồi, tính $F$ tại **mọi đỉnh** | Không bỏ sót đỉnh giao nào và kiểm tra điều kiện nguyên nếu cần |
| Bài toán vận tải ($2$ kho $\to 2$–$3$ điểm) | Cố định nguồn cung $a_i$ và nhu cầu $b_j$, tối thiểu cước phí | Đặt biến $x, y$ từ kho $1$, rút lượng hàng kho $2$ để quy về QHTT | Mọi lượng vận chuyển trên các tuyến đều $\ge 0$ |
| Tối ưu phi tuyến $1$ biến (hình học, kỹ thuật) | Ràng buộc diện tích/thể tích cố định, $F(x)$ có phân thức/căn | Rút về $1$ biến $x$, giải $F'(x) = 0$ và lập BBT trên miền $D$ | Xác định đúng miền $D$ (đoạn $[a; b]$ hay khoảng $(0; +\infty)$) |
| Tối ưu bằng BĐT Cô-si | $F(x)$ có dạng $ax + \frac{b}{x}$ hoặc $x^2 + \frac{k}{x}$ với $x > 0$ | Tách cân bằng điểm rơi sao cho tích các hạng tử là hằng số | **Bắt buộc kiểm tra** nghiệm dấu "=" có thuộc miền $D$ không |

> **[Công thức trọng tâm]** Quy trình mô hình hóa tối ưu $4$ bước chuẩn THPTQG:
> • **Bước 1 (Đặt ẩn & điều kiện):** Chọn biến số trực quan ($x$, hoặc $x, y$) kèm miền xác định chính xác ($x > 0$, $0 \le x \le L$, hoặc $x \in \mathbb{N}$).
> • **Bước 2 (Thiết lập ràng buộc & hàm mục tiêu):** Biểu diễn các điều kiện thực tế thành hệ phương trình/bất phương trình, rút hàm mục tiêu $F$ về dạng gọn nhất.
> • **Bước 3 (Tìm tối ưu):** Tính giá trị tại tất cả các đỉnh (nếu là QHTT) hoặc tính đạo hàm lập bảng biến thiên / chọn điểm rơi Cô-si (nếu là phi tuyến).
> • **Bước 4 (Kiểm chứng thực tế & kết luận):** Đối chiếu điều kiện nguyên, kiểm tra hai biên và trả lời đúng đại lượng đề bài yêu cầu kèm đơn vị đo.

### 3. Phân dạng toán & Quy trình giải chi tiết

1. **Dạng 1: Quy hoạch tuyến tính tối ưu sản xuất – pha chế – dinh dưỡng.**
   - *Bước 1:* Gọi $x, y \ge 0$ là số lượng hai loại sản phẩm/nguyên liệu; lập hệ bất phương trình giới hạn giờ công, vật tư, ngân sách.
   - *Bước 2:* Biểu diễn miền nghiệm đa giác lồi trên $Oxy$, giải hệ phương trình từng cặp đường biên cắt nhau để tìm đầy đủ tọa độ các đỉnh.
   - *Bước 3:* Tính $F(x; y)$ tại từng đỉnh và kết luận phương án tối ưu.
2. **Dạng 2: Bài toán vận tải tiết kiệm cước phí.**
   - *Bước 1:* Kẻ bảng phân phối nguồn cung (hàng) và nhu cầu tiêu thụ (cột), gọi $x, y$ là số tấn vận chuyển từ kho $1$.
   - *Bước 2:* Biểu diễn các ô còn lại theo $x, y$, đặt điều kiện mọi ô $\ge 0$ rồi tối thiểu hóa hàm cước phí tuyến tính trên miền đa giác thu được.
3. **Dạng 3: Tối ưu hình học – kỹ thuật qua đạo hàm hoặc BĐT Cô-si.**
   - *Bước 1:* Dùng giả thiết cố định (chu vi, diện tích, thể tích) để biểu diễn biến phụ theo biến chính $x$.
   - *Bước 2:* Đưa hàm chi phí/vật liệu/thời gian về hàm $1$ biến $f(x)$ rồi giải $f'(x) = 0$ và lập BBT (hoặc ghép Cô-si cân bằng điểm rơi).
4. **Dạng 4: Tối ưu doanh thu, chi phí trung bình và lợi nhuận kinh tế.**
   - *Bước 1:* Thiết lập hàm cầu $q(p)$ (hoặc giá bán $p(x)$), suy ra doanh thu $R = p\cdot q$ và lợi nhuận $L = R - C$.
   - *Bước 2:* Giải $L'(x) = 0$ (nếu nghiệm không nguyên thì so sánh hai số nguyên lân cận $\lfloor x_0 \rfloor$ và $\lceil x_0 \rceil$).

> **[Ví dụ minh họa]** Một khu căn hộ có $50$ phòng cho thuê. Nếu giá thuê là $4$ triệu đồng/tháng thì cả $50$ phòng đều kín khách; cứ tăng giá thuê thêm $0{,}2$ triệu đồng/tháng thì có thêm $1$ phòng bị bỏ trống. Tìm mức giá thuê để tổng doanh thu tháng đạt lớn nhất.
> • **Thiết lập:** Gọi $x \in \mathbb{N}$ ($0 \le x \le 50$) là số lần tăng giá $0{,}2$ triệu đồng (cũng là số phòng trống). Giá thuê mỗi phòng là $4 + 0{,}2x$ (triệu đồng) và số phòng có khách là $50 - x$.
> • **Hàm doanh thu:** $R(x) = (4 + 0{,}2x)(50 - x) = -0{,}2x^2 + 6x + 200$.
> • **Tìm cực đại:** $R'(x) = -0{,}4x + 6 = 0 \Leftrightarrow x = 15$ (thỏa mãn nguyên thuộc $[0; 50]$). Vậy mức giá thuê tối ưu là $4 + 0{,}2\cdot 15 = 7$ triệu đồng/tháng (cho thuê $35$ phòng), đạt doanh thu lớn nhất $7\cdot 35 = 245$ triệu đồng/tháng.

### 4. Mẹo giải nhanh, Bẫy đề thi & Ứng dụng thực tế

> **[Mẹo giải nhanh]**
> • **Chọn điểm rơi Cô-si siêu tốc:** Với $f(x) = ax + \frac{b}{x}$ ($a, b > 0$), GTNN là $2\sqrt{ab}$ đạt tại $x = \sqrt{\frac{b}{a}}$. Với $g(x) = x^2 + \frac{k}{x}$, tách đều thành $x^2 + \frac{k}{2x} + \frac{k}{2x} \ge 3\sqrt[3]{\frac{k^2}{4}}$, đạt khi $x^2 = \frac{k}{2x} \Leftrightarrow x = \sqrt[3]{\frac{k}{2}}$!
> • **Xử lí nhanh nghiệm không nguyên:** Khi hàm lợi nhuận bậc hai hoặc hàm lõm đạt cực đại lý thuyết tại $x_0 = 12{,}4$ nhưng số sản phẩm phải là số nguyên, chỉ cần tính và so sánh đúng $2$ giá trị tại $x = 12$ và $x = 13$!
> • **Tránh bỏ sót đỉnh trong QHTT:** Khi vẽ miền nghiệm, luôn kiểm tra bằng cách thay tọa độ từng đỉnh dự kiến vào **tất cả** các bất phương trình của hệ — đỉnh nào vi phạm dù chỉ $1$ ràng buộc thì lập tức loại bỏ.

> **[Bẫy & Sai lầm thường gặp]**
> • **Bẫy 1 — Dùng Cô-si mà quên kiểm tra dấu "=" có thuộc miền $D$ không:** Tìm GTNN của $f(x) = x + \frac{1}{x}$ trên $[2; 5]$ mà viết $f(x) \ge 2$ là **SAI** vì dấu bằng xảy ra tại $x = 1 \notin [2; 5]$ (trên $[2; 5]$, $f'(x) > 0$ nên $f_{\min} = f(2) = 2{,}5$!).
> • **Bẫy 2 — Thiếu điều kiện biên $x \ge 0, y \ge 0$ trong quy hoạch tuyến tính:** Quên hai trục tọa độ làm miền nghiệm không bị chặn hoặc thiếu các đỉnh nằm trên $Ox, Oy$.
> • **Bẫy 3 — Nhầm giữa Doanh thu và Lợi nhuận:** Hàm doanh thu $R(x) = p\cdot x$, còn hàm lợi nhuận phải trừ tổng chi phí $L(x) = R(x) - C(x)$; nhầm $R$ với $L$ sẽ cho sai điểm sản lượng tối ưu.
> • **Bẫy 4 — Điền sai đại lượng đề bài hỏi vào phiếu OMR:** Ví dụ đề hỏi *giá bán tối ưu* ($7$ triệu) nhưng học sinh lại điền *số lần tăng giá* ($x = 15$) hoặc *doanh thu tối đa* ($245$).

> **[Ứng dụng thực tế]** Quy hoạch tuyến tính và tối ưu hóa phi tuyến là trụ cột của **logistics & chuỗi cung ứng** (tối ưu lộ trình đội xe và phân bổ kho hàng tiết kiệm hàng tỉ đồng mỗi năm), lập lịch bay hàng không, tối ưu khẩu phần dinh dưỡng cân bằng giá rẻ trong y tế – chăn nuôi, thiết kế đường ống dẫn dầu/cáp quang xuyên địa hình có đơn giá khác nhau và định giá sản phẩm trong thương mại điện tử.""",
        "exercises": [
            {
                "source_label": "Ví dụ minh họa · Cơ bản · Chuyên đề 12.3 (Toán 12)",
                "prompt_markdown": r"Một nông trại cần rào một khu vườn hình chữ nhật có diện tích $100\text{ m}^2$, tận dụng một bức tường gạch sẵn có làm một cạnh nên chỉ cần làm hàng rào cho $3$ cạnh còn lại. Tính chiều dài hàng rào ngắn nhất cần dùng (làm tròn đến hàng phần trăm của mét).",
                "hint_markdown": r"""Có thể dùng ngay BĐT Cauchy: $2x + \frac{100}{x} \ge 2\sqrt{200} = 20\sqrt{2}$, dấu "$=$" xảy ra khi $2x = \frac{100}{x} \Leftrightarrow x = 5\sqrt{2}$.""",
                "solution_markdown": r"""Gọi $x > 0$ là độ dài cạnh vuông góc với bức tường, $y > 0$ là độ dài cạnh song song với bức tường.
Vì diện tích $xy = 100 \Rightarrow y = \frac{100}{x}$. Tổng chiều dài hàng rào cần làm là:
$$L(x) = 2x + y = 2x + \frac{100}{x}\quad (x > 0).$$
Tính đạo hàm: $L'(x) = 2 - \frac{100}{x^2} = 0 \Leftrightarrow x^2 = 50 \Leftrightarrow x = 5\sqrt{2}$ (vì $x > 0$).
Lập bảng biến thiên thấy $L(x)$ đạt GTNN tại $x = 5\sqrt{2}$:
$$L_{\min} = 2(5\sqrt{2}) + \frac{100}{5\sqrt{2}} = 20\sqrt{2} \approx 28{,}28\text{ (m)}.$$""",
            },
            {
                "source_label": "Vận dụng · Chuyên đề 12.3 (Toán 12)",
                "prompt_markdown": r"Một xưởng thủ công sản xuất hai loại sản phẩm A và B. Để làm $1$ sản phẩm A cần $2$ giờ công và $1\text{ kg}$ nguyên liệu; để làm $1$ sản phẩm B cần $1$ giờ công và $2\text{ kg}$ nguyên liệu. Mỗi tuần xưởng có tối đa $80$ giờ công và $70\text{ kg}$ nguyên liệu. Lợi nhuận thu được từ mỗi sản phẩm A là $400$ nghìn đồng, mỗi sản phẩm B là $300$ nghìn đồng. Hỏi xưởng cần sản xuất bao nhiêu sản phẩm mỗi loại để tổng lợi nhuận lớn nhất, và lợi nhuận lớn nhất đó là bao nhiêu?",
                "hint_markdown": r"Đặt $x, y \ge 0$ là số sản phẩm A, B. Lập hệ bất phương trình $2x + y \le 80$ và $x + 2y \le 70$, tìm tọa độ $4$ đỉnh của tứ giác miền nghiệm $OABC$ rồi tính $F(x; y) = 400x + 300y$ tại từng đỉnh.",
                "solution_markdown": r"""Gọi $x, y \in \mathbb{N}$ lần lượt là số sản phẩm loại A và loại B xưởng sản xuất mỗi tuần.
- **Hệ bất phương trình ràng buộc:**
  $$x \ge 0,\quad y \ge 0,\quad 2x + y \le 80,\quad x + 2y \le 70.$$
- **Hàm mục tiêu lợi nhuận (nghìn đồng):** $F(x; y) = 400x + 300y$.
- **Xác định các đỉnh của miền đa giác nghiệm $OABC$:**
  - $O(0; 0) \Rightarrow F(O) = 0$.
  - $A(40; 0)$ (giao của $2x + y = 80$ với $Ox$, thỏa $40 \le 70$) $\Rightarrow F(A) = 400\cdot 40 = 16\,000$ (nghìn đồng).
  - $C(0; 35)$ (giao của $x + 2y = 70$ với $Oy$, thỏa $35 \le 80$) $\Rightarrow F(C) = 300\cdot 35 = 10\,500$ (nghìn đồng).
  - $B$ là giao của $2x + y = 80$ và $x + 2y = 70$: giải hệ ta được $x = 30,\; y = 20 \Rightarrow B(30; 20)$, cho $F(B) = 400\cdot 30 + 300\cdot 20 = 18\,000$ (nghìn đồng).
- **Kết luận:** Xưởng nên sản xuất **$30$ sản phẩm A và $20$ sản phẩm B** để đạt lợi nhuận lớn nhất là **$18$ triệu đồng/tuần**.""",
            },
            {
                "source_label": "Vận dụng cao · Chuyên đề 12.3 (Toán 12)",
                "prompt_markdown": r"Một trạm phát điện $A$ nằm trên bờ sông thẳng, một nhà máy $B$ nằm bên bờ đối diện cách bờ sông $3\text{ km}$. Hình chiếu vuông góc $H$ của $B$ lên bờ sông bên phía $A$ cách $A$ đúng $8\text{ km}$. Chi phí lắp cáp điện chạy dọc trên bờ (từ $A$ đến điểm $M$ nằm giữa $A$ và $H$) là $30$ triệu đồng/km, còn chi phí lắp cáp ngầm vượt sông (từ $M$ thẳng sang $B$) là $50$ triệu đồng/km. Tìm khoảng cách $MH$ để tổng chi phí lắp đặt nhỏ nhất và tính tổng chi phí nhỏ nhất đó.",
                "hint_markdown": r"Đặt $MH = x$ ($0 \le x \le 8$), khi đó $AM = 8 - x$ và $MB = \sqrt{x^2 + 9}$ theo định lí Pytago. Lập hàm chi phí $C(x) = 30(8 - x) + 50\sqrt{x^2 + 9}$ rồi giải $C'(x) = 0$.",
                "solution_markdown": r"""Đặt $MH = x\text{ (km)}$ với điều kiện $0 \le x \le 8$. Khi đó $AM = 8 - x$ và theo định lí Pytago trong $\triangle MHB$ vuông tại $H$: $MB = \sqrt{x^2 + 3^2} = \sqrt{x^2 + 9}$.
- **Hàm tổng chi phí (triệu đồng):**
  $$C(x) = 30(8 - x) + 50\sqrt{x^2 + 9} = 240 - 30x + 50\sqrt{x^2 + 9},\quad x \in [0; 8].$$
- **Tính đạo hàm và tìm điểm tới hạn:**
  $$C'(x) = -30 + \frac{50x}{\sqrt{x^2 + 9}} = 0 \Leftrightarrow 5x = 3\sqrt{x^2 + 9} \Leftrightarrow 25x^2 = 9(x^2 + 9) \Leftrightarrow 16x^2 = 81.$$
  Do $x \in [0; 8]$ nên ta nhận duy nhất $x = \frac{9}{4} = 2{,}25\text{ (km)}$ (khi đó $MB = \sqrt{2{,}25^2 + 9} = 3{,}75\text{ km}$).
- **So sánh giá trị trên đoạn $[0; 8]$:**
  - $C(0) = 240 + 50\cdot 3 = 390$ (triệu đồng).
  - $C(2{,}25) = 240 - 30(2{,}25) + 50(3{,}75) = 240 - 67{,}5 + 187{,}5 = 360$ (triệu đồng).
  - $C(8) = 50\sqrt{73} \approx 427{,}2$ (triệu đồng).
- **Kết luận:** Đặt điểm $M$ cách $H$ đúng **$2{,}25\text{ km}$** (tức kéo dọc bờ $5{,}75\text{ km}$ rồi rẽ vượt sông) cho tổng chi phí lắp đặt nhỏ nhất là **$360$ triệu đồng**.""",
            },
        ],
        "quiz": [
            _mc(
                r"Với $x > 0$, giá trị nhỏ nhất của biểu thức $A = x + \frac{9}{x}$ là:",
                [r"$3$", r"$6$", r"$9$", r"$12$"],
                1,
                r"Áp dụng BĐT Cauchy: $x + \frac{9}{x} \ge 2\sqrt{x \cdot \frac{9}{x}} = 6$, đạt được khi $x = 3$.",
            ),
            _mc(
                r"Hàm lợi nhuận $L(x) = -2x^2 + 80x - 500$ (triệu đồng) đạt cực đại tại mức sản lượng $x$ bằng:",
                [r"$10$", r"$20$", r"$40$", r"$25$"],
                1,
                r"$L'(x) = -4x + 80 = 0 \Leftrightarrow x = 20$.",
            ),
            _mc(
                r"Trong bài toán quy hoạch tuyến tính trên miền đa giác lồi bị chặn, hàm mục tiêu $F = ax + by$ đạt tối ưu tại:",
                [r"Tâm đa giác", r"Một điểm bất kỳ bên trong", r"Ít nhất một đỉnh của đa giác", r"Giao điểm hai đường chéo"],
                2,
                r"Định lí quy hoạch tuyến tính khẳng định GTLN/GTNN đạt tại ít nhất một đỉnh của miền đa giác nghiệm.",
            ),
            _mc(
                r"Một hình chữ nhật có chu vi không đổi bằng $20\text{ m}$. Diện tích lớn nhất của hình chữ nhật đó là:",
                [r"$20\text{ m}^2$", r"$25\text{ m}^2$", r"$100\text{ m}^2$", r"$24\text{ m}^2$"],
                1,
                r"Nửa chu vi $x + y = 10 \Rightarrow S = xy \le \left(\frac{x+y}{2}\right)^2 = 25\text{ m}^2$ (khi là hình vuông cạnh $5\text{ m}$).",
            ),
            _tf(
                r"Một xưởng sản xuất $x$ sản phẩm mỗi ngày ($x > 0$) với hàm chi phí trung bình trên một sản phẩm là $C(x) = x + \frac{16}{x} + 10$ (nghìn đồng). Xét các khẳng định sau:",
                [
                    r"Đạo hàm của hàm chi phí trung bình là $C'(x) = 1 - \frac{16}{x^2}$.",
                    r"Phương trình $C'(x) = 0$ có nghiệm dương duy nhất là $x = 4$.",
                    r"Chi phí trung bình nhỏ nhất đạt được khi sản xuất $4$ sản phẩm mỗi ngày.",
                    r"Chi phí trung bình nhỏ nhất bằng $20$ nghìn đồng/sản phẩm.",
                ],
                [True, True, True, False],
                r"a) Đúng | b) Đúng | c) Đúng | d) Sai ($C(4) = 4 + 4 + 10 = 18$ nghìn đồng).",
            ),
            _sa(
                r"Tìm giá trị nhỏ nhất của hàm chi phí $C(x) = x + \frac{16}{x} + 10$ với $x > 0$.",
                ["18"],
                18,
                r"$C(x) \ge 2\sqrt{16} + 10 = 18$, đạt tại $x = 4$.",
            ),
            _sa(
                r"Một doanh nghiệp có hàm doanh thu $R(x) = 100x - x^2$ và hàm chi phí $K(x) = 20x + 300$ (triệu đồng), với $x$ là số tấn hàng bán ra. Tính lợi nhuận lớn nhất (triệu đồng) mà doanh nghiệp có thể đạt được.",
                ["1300"],
                1300,
                r"$L(x) = R(x) - K(x) = -x^2 + 80x - 300$. $L'(x) = -2x + 80 = 0 \Rightarrow x = 40 \Rightarrow L(40) = 1300$.",
                unit="triệu đồng",
            ),
        ],
    },
]
