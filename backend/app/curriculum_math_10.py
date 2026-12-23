"""
Toán 10 — Chương trình GDPT 2018 (13 chuyên đề: 10 Chuyên đề chính + 3 Chuyên đề lựa chọn).
Biên soạn chuẩn KaTeX, đầy đủ Mục tiêu, Lý thuyết cốt lõi, Bẫy & Sai lầm, Phân dạng,
Ví dụ minh họa và Bài tập tự luyện Định dạng 2025 (TN, Đúng/Sai, Trả lời ngắn).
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


MATH_10_TOPICS: List[LessonSpec] = [
    # =========================================================================
    # CHUYÊN ĐỀ 1: MỆNH ĐỀ VÀ TẬP HỢP
    # =========================================================================
    {
        "id": "math-10-topic-1",
        "subject_id": "math",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương I: Mệnh đề và Tập hợp",
        "title": "Chuyên đề 1: Mệnh đề và Tập hợp",
        "summary": "Mệnh đề phủ định, kéo theo, tương đương, lượng từ ∀/∃ và các phép toán giao, hợp, hiệu, phần bù trên tập hợp.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 10,
        "theory_markdown": r"""### 1. Mục tiêu (Yêu cầu cần đạt)

> **[Mục tiêu]** Sau chuyên đề này, học sinh nắm vững và vận dụng được:
> - Nhận biết mệnh đề toán học, mệnh đề chứa biến, mệnh đề phủ định ($\overline{P}$), mệnh đề kéo theo ($P \Rightarrow Q$), mệnh đề đảo, mệnh đề tương đương ($P \Leftrightarrow Q$) và mệnh đề chứa lượng từ $\forall, \exists$; xét chính xác tính đúng/sai.
> - Hiểu bản chất tập hợp, hai cách xác định tập hợp (liệt kê và chỉ ra tính chất đặc trưng), quan hệ tập con ($A \subset B$), hai tập bằng nhau ($A = B$) và các tập con thường dùng của $\mathbb{R}$.
> - Thực hiện thành thạo các phép toán giao ($A \cap B$), hợp ($A \cup B$), hiệu ($A \setminus B$), phần bù ($C_E A$) trên trục số thực và giải bài toán tham số.
> - Vận dụng sơ đồ Ven và nguyên lí bù trừ để giải quyết các bài toán khảo sát, phân loại dữ liệu thực tế.

![Sơ đồ Ven các phép toán tập hợp A ∩ B, A ∪ B, A \ B và quan hệ mệnh đề](/diagrams/math/math-10-topic-1.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** **Mệnh đề toán học** là một câu khẳng định có tính đúng hoặc sai xác định (không thể vừa đúng vừa sai). Mệnh đề kéo theo $P \Rightarrow Q$ ("Nếu $P$ thì $Q$") có thể hình dung như một **lời hứa**: lời hứa chỉ bị phá vỡ (tức mệnh đề **sai**) duy nhất khi điều kiện $P$ xảy ra (**đúng**) nhưng kết quả $Q$ không xảy ra (**sai**). Do đó, khi $P$ sai thì $P \Rightarrow Q$ luôn đúng bất kể $Q$ đúng hay sai!

> **[Công thức trọng tâm]** Khi phủ định mệnh đề chứa lượng từ, hãy nghĩ bằng trực giác phản chứng: để bác bỏ câu *"Mọi học sinh trong lớp đều cao trên $1{,}6\text{ m}$"*, ta không cần cả lớp thấp hơn mà chỉ cần chỉ ra **ít nhất một bạn** cao $\le 1{,}6\text{ m}$. Do đó phủ định của $\forall$ luôn là $\exists$ (và ngược lại), đồng thời vị từ đi kèm phải bị đảo ngược hoàn toàn. Với bài toán đếm tập hợp hữu hạn, khi lấy $n(A) + n(B)$ thì các phần tử nằm trong phần giao $A \cap B$ bị đếm **hai lần**, nên ta phải trừ bớt một lần $n(A \cap B)$.

**Quy tắc phủ định mệnh đề chứa lượng từ:**
$$\overline{\forall x \in X,\; P(x)} \equiv \exists x \in X,\; \overline{P(x)} \qquad;\qquad \overline{\exists x \in X,\; P(x)} \equiv \forall x \in X,\; \overline{P(x)}$$

**Công thức lực lượng cho hai tập hợp hữu hạn:**
$$n(A \cup B) = n(A) + n(B) - n(A \cap B)$$

**Công thức mở rộng lực lượng cho ba tập hợp hữu hạn:**
$$n(A \cup B \cup C) = n(A) + n(B) + n(C) - n(A \cap B) - n(B \cap C) - n(C \cap A) + n(A \cap B \cap C)$$

**Định nghĩa phần bù của tập con $A \subset E$:**
$$C_E A = E \setminus A = \{x \in E \mid x \notin A\}$$

| Phép toán / Khái niệm | Kí hiệu & Định nghĩa | Điều kiện đúng / Đặc trưng cốt lõi |
| :--- | :--- | :--- |
| Mệnh đề phủ định | $\overline{P}$ (đảo chân trị của $P$) | $P$ đúng $\Leftrightarrow \overline{P}$ sai |
| Mệnh đề kéo theo | $P \Rightarrow Q$ ("Nếu $P$ thì $Q$") | Chỉ **sai** khi $P$ đúng và $Q$ sai; $P$ là **điều kiện đủ**, $Q$ là **điều kiện cần** |
| Mệnh đề tương đương | $P \Leftrightarrow Q$ ("$P$ khi và chỉ khi $Q$") | Đúng khi $P, Q$ cùng đúng hoặc cùng sai ($P \Rightarrow Q$ và $Q \Rightarrow P$ đều đúng) |
| Giao của hai tập hợp | $A \cap B = \{x \mid x \in A \text{ và } x \in B\}$ | Lấy phần **chung** (từ khóa logic: **VÀ**) |
| Hợp của hai tập hợp | $A \cup B = \{x \mid x \in A \text{ hoặc } x \in B\}$ | Gộp toàn bộ phần tử thuộc ít nhất một tập (từ khóa logic: **HOẶC**) |
| Hiệu của hai tập hợp | $A \setminus B = \{x \mid x \in A \text{ và } x \notin B\}$ | Lấy của $A$ nhưng **loại bỏ** mọi phần tử có mặt trong $B$ |
| Quan hệ tập con | $A \subset B \Leftrightarrow (\forall x,\; x \in A \Rightarrow x \in B)$ | Tập $A$ có $n$ phần tử có đúng $2^n$ tập con (gồm cả $\varnothing$ và $A$) |

| Tập con của $\mathbb{R}$ | Tên gọi & Kí hiệu | Biểu diễn bằng bất đẳng thức |
| :--- | :--- | :--- |
| Đoạn $[a; b]$ | Chứa cả hai đầu mút $a, b$ | $\{x \in \mathbb{R} \mid a \le x \le b\}$ |
| Khoảng $(a; b)$ | Không chứa hai đầu mút $a, b$ | $\{x \in \mathbb{R} \mid a < x < b\}$ |
| Nửa khoảng $[a; b)$ và $(a; b]$ | Chỉ chứa đúng một đầu mút | $a \le x < b$ hoặc $a < x \le b$ |
| Tia vô hạn $(-\infty; a]$, $(a; +\infty)$ | Kéo dài vô hạn về một phía | $x \le a$ hoặc $x > a$ (ở $\pm\infty$ luôn dùng ngoặc tròn) |

### 3. Bẫy thường gặp, Mẹo giải nhanh & Ứng dụng thực tế

> **[Bẫy & Sai lầm thường gặp]**
> - **Bẫy 1 (Phủ định thiếu dấu bằng):** Học sinh hay viết phủ định của "$x > 3$" là "$x < 3$". **Phản chứng:** tại $x = 3$, cả $x > 3$ lẫn $x < 3$ đều sai! Phủ định đúng của $>$ là $\le$, của $<$ là $\ge$, của $=$ là $\ne$, và của "tất cả đều..." là "có ít nhất một... không...".
> - **Bẫy 2 (Đổi nhầm ngoặc đầu mút trong phép hiệu $A \setminus B$):** Khi trừ đi đầu mút ngoặc vuông $[a$ (tức $a \in B$), phần tử $a$ bị loại nên kết quả thành ngoặc tròn $a)$; ngược lại trừ đi $(a$ (tức $a \notin B$), phần tử $a$ vẫn còn nên kết quả thành $a]$. VD: $\mathbb{R} \setminus (2; 5] = (-\infty; 2] \cup (5; +\infty)$.
> - **Bẫy 3 (Nhầm kí hiệu $\in$ và $\subset$):** Kí hiệu $\in$ nối **phần tử** với tập hợp, còn $\subset$ nối **tập hợp** với tập hợp. Viết $2 \subset \{1; 2; 3\}$ là sai; phải viết $2 \in \{1; 2; 3\}$ hoặc $\{2\} \subset \{1; 2; 3\}$.
> - **Bẫy 4 (Bỏ sót trường hợp biên hoặc $A = \varnothing$ khi tìm tham số $m$):** Trong bài toán tìm $m$ để $A \subset B$ hay $A \cap B = \varnothing$, luôn phải kiểm tra riêng tại dấu "$=$" ở đầu mút (so sánh ngoặc tròn/ngoặc vuông) và kiểm tra tập có thể rỗng hay không.

> **[Mẹo giải nhanh]**
> - **Quy tắc nhớ Điều kiện cần / đủ:** Đọc theo chiều mũi tên $P \Rightarrow Q$: **"Đủ trước – Cần sau"** ($P$ đứng trước mũi tên là điều kiện đủ để có $Q$; $Q$ đứng sau mũi tên là điều kiện cần để có $P$).
> - **Kỹ thuật 2 trục số song song:** Khi tìm $A \cap B, A \cup B, A \setminus B$ trên $\mathbb{R}$, vẽ hai trục thẳng hàng theo đúng thứ tự các mốc số, tô đậm miền thuộc tập rồi chiếu thẳng đứng — giảm $90\%$ lỗi nhầm dấu ngoặc.
> - **Mẹo kiểm tra đầu mút trong 5 giây:** Muốn biết mốc $x_0$ có thuộc $A \setminus B$ hay không, tự hỏi hai câu: *"$x_0 \in A$?"* và *"$x_0 \notin B$?"*. Chỉ khi **cả hai đều CÓ** thì $x_0$ mới lấy ngoặc vuông!

> **[Ứng dụng thực tế]** Logic mệnh đề là nền tảng trực tiếp của **cổng logic số** trong vi xử lí máy tính (`AND`, `OR`, `NOT`, `IF-THEN`) và ngôn ngữ truy vấn cơ sở dữ liệu **SQL** (`INTERSECT` chính là $A \cap B$, `UNION` là $A \cup B$, `EXCEPT` là $A \setminus B$). Trong khoa học dữ liệu và y tế cộng đồng, sơ đồ Ven và công thức lực lượng giúp thống kê chính xác tỉ lệ bệnh nhân đồng mắc nhiều triệu chứng hoặc phân khúc khách hàng đa kênh mà không bị đếm trùng.

### 4. Phân dạng toán & Phương pháp giải

#### Dạng 1: Xét tính đúng sai & Lập mệnh đề phủ định, kéo theo, đảo
- **Nhận diện:** Đề yêu cầu xác định chân trị của mệnh đề chứa lượng từ $\forall, \exists$, lập $\overline{P}$, hoặc phát biểu dưới dạng điều kiện cần và đủ.
- **Các bước giải:** **Bước 1:** Xác định rõ tập nguồn $X$ ($\mathbb{N}, \mathbb{Z}, \mathbb{Q}, \mathbb{R}$) và lượng từ $\forall$ hay $\exists$ → **Bước 2:** Để chứng minh "$\forall$" sai, chỉ cần tìm **1 phản ví dụ**; để chứng minh "$\exists$" đúng, chỉ cần chỉ ra **1 giá trị thỏa mãn** → **Bước 3:** Khi lập phủ định, đồng thời đổi $\forall \leftrightarrow \exists$ và phủ định chuẩn xác vị từ ($> \leftrightarrow \le$, $= \leftrightarrow \ne$).
- **Lưu ý quan trọng:** Một mệnh đề kéo theo $P \Rightarrow Q$ đúng **không** đảm bảo mệnh đề đảo $Q \Rightarrow P$ đúng (VD: "Tứ giác là hình vuông $\Rightarrow$ tứ giác là hình chữ nhật" đúng, nhưng chiều đảo sai).

#### Dạng 2: Xác định tập hợp & Thực hiện phép toán trên tập hữu hạn
- **Nhận diện:** Tập hợp cho bởi tính chất đặc trưng dạng $\{x \in \mathbb{Z} \mid f(x) = 0\}$ hoặc yêu cầu đếm tập con.
- **Các bước giải:** **Bước 1:** Giải phương trình/bất phương trình trong điều kiện đặc trưng → **Bước 2:** Lọc chính xác các nghiệm thuộc tập nguồn ($\mathbb{N}, \mathbb{Z}, \mathbb{Q}$) để liệt kê phần tử → **Bước 3:** Thực hiện $A \cap B, A \cup B, A \setminus B$ bằng cách so sánh trực tiếp từng phần tử.
- **Lưu ý quan trọng:** Kiểm tra kỹ tập $\mathbb{N}$ (có số $0$) khác $\mathbb{N}^*$ (bắt đầu từ $1$), và nghiệm vô tỉ như $\pm\sqrt{2}$ bị loại khỏi $\mathbb{Q}$.

#### Dạng 3: Phép toán trên tập con của $\mathbb{R}$ & Bài toán tìm tham số $m$
- **Nhận diện:** Cho khoảng/đoạn/nửa khoảng phụ thuộc tham số $m$, yêu cầu $A \subset B$, $A \cap B = \varnothing$ hoặc $A \cap B \ne \varnothing$.
- **Các bước giải:** **Bước 1:** Đặt điều kiện để các tập khác rỗng (ví dụ $[a; b]$ cần $a \le b$, $(a; b)$ cần $a < b$) → **Bước 2:** Phác họa vị trí tương đối của $A$ và $B$ trên trục số để lập hệ bất phương trình theo $m$ → **Bước 3:** Xét riêng dấu "$=$" ở từng đầu mút bằng cách thay trực tiếp $m$ biên vào hai tập hợp → **Bước 4:** Kết luận tập giá trị $m$ (hoặc đếm $m \in \mathbb{Z}$).
- **Lưu ý quan trọng:** Với điều kiện $A \cap B \ne \varnothing$, thường giải nhanh hơn nhiều bằng cách tìm $m$ để $A \cap B = \varnothing$ trước rồi lấy **phần bù**!

#### Dạng 4: Bài toán thực tế bằng sơ đồ Ven & Công thức lực lượng
- **Nhận diện:** Bài toán thống kê số người/sản phẩm thuộc nhóm A, nhóm B, cả hai nhóm, hoặc không thuộc nhóm nào.
- **Các bước giải:** **Bước 1:** Gọi tên các tập hợp $A, B$ (và $C$ nếu có) kèm số phần tử đề cho → **Bước 2:** Tách riêng nhóm không thuộc tập nào để tính $n(A \cup B) = N_{\text{tổng}} - N_{\text{ngoài}}$ → **Bước 3:** Áp dụng $n(A \cup B) = n(A) + n(B) - n(A \cap B)$ để tìm ẩn số và vẽ sơ đồ Ven kiểm tra tổng các miền rời nhau.
- **Lưu ý quan trọng:** Phân biệt rõ "chỉ thích môn A" là $n(A \setminus B) = n(A) - n(A \cap B)$ với "thích môn A" là $n(A)$.

> **[Ví dụ minh họa]** **Đề bài:** Cho hai tập hợp $A = (m - 1; m + 3]$ và $B = (2; 5]$. Tìm tất cả các giá trị thực của tham số $m$ để $A \cap B = \varnothing$.
> - **Bước 1 (Kiểm tra điều kiện tồn tại):** Vì $m - 1 < m + 3$ luôn đúng với mọi $m \in \mathbb{R}$ nên $A$ luôn khác rỗng.
> - **Bước 2 (Đặt điều kiện rời nhau trên trục số):** Để $A$ và $B$ không có điểm chung, tập $A$ phải nằm hoàn toàn bên trái $B$ hoặc hoàn toàn bên phải $B$, tức là $m + 3 \le 2$ hoặc $m - 1 \ge 5$ (giải ra $m \le -1$ hoặc $m \ge 6$).
> - **Bước 3 (Kiểm tra biên & Kết luận):** Tại $m = -1$, $A = (-2; 2]$ và $B = (2; 5]$ có $2 \notin B$ nên $A \cap B = \varnothing$ (nhận). Tại $m = 6$, $A = (5; 9]$ và $B = (2; 5]$ có $5 \notin A$ nên $A \cap B = \varnothing$ (nhận). Vậy $m \in (-\infty; -1] \cup [6; +\infty)$.""",
        "exercises": [
            {
                "source_label": "Ví dụ 1 · Phép toán trên tập con của ℝ",
                "prompt_markdown": r"Cho hai tập hợp $A = [-2; 5)$ và $B = (1; 8]$. Xác định $A \cap B$, $A \cup B$ và $A \setminus B$.",
                "hint_markdown": r"Đầu mút $x = 1$ là điểm hay sai nhất; luôn tự hỏi 'số $1$ có nằm trong $B$ không?' trước khi quyết định ngoặc vuông hay ngoặc tròn.",
                "solution_markdown": r"""Biểu diễn $A$ và $B$ trên trục số:
- Phần chung của hai tập hợp là khoảng $(1; 5)$, suy ra $A \cap B = (1; 5)$.
- Gộp tất cả phần tử thuộc ít nhất một trong hai tập hợp, ta được $A \cup B = [-2; 8]$.
- Lấy các phần tử thuộc $[-2; 5)$ bỏ đi phần thuộc $(1; 8]$: vì $1 \notin B$ nên $1$ vẫn còn lại trong hiệu, suy ra $A \setminus B = [-2; 1]$.""",
            },
            {
                "source_label": "Ví dụ 2 · Ứng dụng thực tế (Sơ đồ Ven)",
                "prompt_markdown": r"Một câu lạc bộ STEM có $45$ học sinh, trong đó $28$ học sinh đăng kí lập trình, $22$ học sinh đăng kí robotics và $7$ học sinh chưa đăng kí mảng nào trong hai mảng trên. Hỏi có bao nhiêu học sinh đăng kí cả hai mảng?",
                "hint_markdown": r"Luôn trừ nhóm 'không thuộc cả hai' ra khỏi tổng số trước khi áp dụng công thức hợp hai tập hợp.",
                "solution_markdown": r"Gọi $A, B$ lần lượt là tập học sinh đăng kí lập trình và robotics. Số học sinh đăng kí ít nhất một mảng là $n(A \cup B) = 45 - 7 = 38$. Theo công thức lực lượng: $n(A \cap B) = n(A) + n(B) - n(A \cup B) = 28 + 22 - 38 = 12$ học sinh.",
            },
            {
                "source_label": "Ví dụ 3 · Xét chân trị & Lập mệnh đề phủ định",
                "prompt_markdown": r"""Xét tính đúng sai và lập mệnh đề phủ định của hai mệnh đề sau:
- $P$: "$\forall x \in \mathbb{R},\; x^2 - 4x + 5 > 0$".
- $Q$: "$\exists n \in \mathbb{N},\; n^2 + n$ là một số lẻ".""",
                "hint_markdown": r"Với tam thức bậc hai, hãy đưa về dạng bình phương cộng hằng số; với biểu thức số nguyên $n^2 + n$, hãy phân tích thành tích hai số tự nhiên liên tiếp.",
                "solution_markdown": r"""**Bước 1: Xét mệnh đề $P$.**
Ta biến đổi $x^2 - 4x + 5 = (x - 2)^2 + 1$. Vì $(x - 2)^2 \ge 0$ với mọi $x \in \mathbb{R}$ nên $(x - 2)^2 + 1 \ge 1 > 0$ với mọi $x \in \mathbb{R}$.
Do đó $P$ là mệnh đề **đúng**.
Phủ định của $P$ là $\overline{P}$: "$\exists x \in \mathbb{R},\; x^2 - 4x + 5 \le 0$" (mệnh đề **sai**).

**Bước 2: Xét mệnh đề $Q$.**
Ta có $n^2 + n = n(n + 1)$. Vì $n$ và $n + 1$ là hai số tự nhiên liên tiếp nên luôn có một số chẵn, suy ra $n(n + 1)$ luôn chia hết cho $2$ với mọi $n \in \mathbb{N}$.
Vậy không tồn tại $n \in \mathbb{N}$ để $n^2 + n$ lẻ, nên $Q$ là mệnh đề **sai**.
Phủ định của $Q$ là $\overline{Q}$: "$\forall n \in \mathbb{N},\; n^2 + n$ là một số chẵn" (mệnh đề **đúng**).""",
            },
            {
                "source_label": "Ví dụ 4 · Bài toán tham số tập con trên ℝ",
                "prompt_markdown": r"Cho hai tập hợp $A = [m - 2; m + 1]$ và $B = (-1; 5]$. Tìm tất cả các giá trị thực của tham số $m$ để $A \subset B$, từ đó suy ra có bao nhiêu giá trị nguyên của $m$ thỏa mãn.",
                "hint_markdown": r"Chú ý hai đầu mút của $B$ khác loại ngoặc: đầu trái $-1$ là ngoặc tròn (không chứa $-1$) nên không lấy dấu bằng, đầu phải $5$ là ngoặc vuông (chứa $5$) nên được lấy dấu bằng.",
                "solution_markdown": r"""**Bước 1:** Kiểm tra tập khác rỗng. Ta có $(m + 1) - (m - 2) = 3 > 0$, nên $A$ luôn là một đoạn khác rỗng với mọi $m \in \mathbb{R}$.

**Bước 2:** Lập điều kiện để $[m - 2; m + 1] \subset (-1; 5]$.
Mọi phần tử của $A$ đều thuộc $B$ khi và chỉ khi:
$$-1 < m - 2 \quad \text{và} \quad m + 1 \le 5 \;\Leftrightarrow\; 1 < m \le 4.$$

**Bước 3:** Kiểm tra biên.
- Với $m = 1$: $A = [-1; 2] \not\subset (-1; 5]$ vì $-1 \in A$ nhưng $-1 \notin B$ (loại $m = 1$, khớp điều kiện).
- Với $m = 4$: $A = [2; 5] \subset (-1; 5]$ (thỏa mãn, khớp điều kiện).

**Kết luận:** $m \in (1; 4]$. Các giá trị nguyên của $m$ là $m \in \{2; 3; 4\}$, vậy có $3$ giá trị nguyên thỏa mãn.""",
            },
        ],
        "quiz": [
            _mc(
                r"Phủ định của mệnh đề '$\forall x \in \mathbb{R}, x^2 + 1 > 0$' là:",
                [
                    r"$\forall x \in \mathbb{R}, x^2 + 1 \le 0$",
                    r"$\exists x \in \mathbb{R}, x^2 + 1 \le 0$",
                    r"$\exists x \in \mathbb{R}, x^2 + 1 < 0$",
                    r"$\forall x \in \mathbb{R}, x^2 + 1 < 0$",
                ],
                1,
                r"Phủ định của $\forall$ là $\exists$, phủ định của $>$ là $\le$.",
            ),
            _mc(
                r"Cho $X = \{1; 2; 3; 4\}$ và $Y = \{3; 4; 5; 6\}$. Tập hợp $X \setminus Y$ là:",
                [r"$\{1; 2\}$", r"$\{5; 6\}$", r"$\{3; 4\}$", r"$\{1; 2; 5; 6\}$"],
                0,
                r"$X \setminus Y$ gồm các phần tử thuộc $X$ nhưng không thuộc $Y$, tức là $\{1; 2\}$.",
            ),
            _mc(
                r"Với $A = (-\infty; 3]$ và $B = (0; +\infty)$, tập hợp $A \cap B$ là:",
                [r"$[0; 3]$", r"$(0; 3)$", r"$(0; 3]$", r"$(-\infty; +\infty)$"],
                2,
                r"Phần chung của $(-\infty; 3]$ và $(0; +\infty)$ là $(0; 3]$.",
            ),
            _mc(
                r"Tập hợp nào sau đây là tập rỗng?",
                [
                    r"$\{x \in \mathbb{Z} \mid |x| < 1\}$",
                    r"$\{x \in \mathbb{R} \mid x^2 - 2 = 0\}$",
                    r"$\{x \in \mathbb{Q} \mid x^2 - 2 = 0\}$",
                    r"$\{x \in \mathbb{N} \mid x \le 0\}$",
                ],
                2,
                r"$x^2 - 2 = 0 \Leftrightarrow x = \pm\sqrt{2} \notin \mathbb{Q}$, nên tập $\{x \in \mathbb{Q} \mid x^2 - 2 = 0\} = \varnothing$.",
            ),
            _tf(
                r"Cho hai tập hợp $A = [-1; 4)$ và $B = (2; 6]$. Xét tính đúng sai của các khẳng định sau:",
                [
                    r"$4 \in A$ và $2 \notin B$.",
                    r"$A \cap B = (2; 4)$.",
                    r"$A \cup B = [-1; 6]$.",
                    r"Phần bù của $A \cap B$ trong $\mathbb{R}$ là $(-\infty; 2) \cup (4; +\infty)$.",
                ],
                [False, True, True, False],
                r"a) Sai ($4 \notin A$); b) Đúng; c) Đúng; d) Sai (phần bù là $(-\infty; 2] \cup [4; +\infty)$).",
            ),
            _sa(
                r"Trong một công ty công nghệ có $50$ kỹ sư, $32$ người thành thạo Python, $26$ người thành thạo C++ và $6$ người không dùng cả hai ngôn ngữ này. Hỏi có bao nhiêu kỹ sư thành thạo cả Python và C++?",
                ["14"],
                14.0,
                r"Số người dùng ít nhất một ngôn ngữ là $50 - 6 = 44$. Số người thành thạo cả hai là $32 + 26 - 44 = 14$.",
            ),
            _sa(
                r"Cho $A = [m; m + 3]$ và $B = (2; 7)$. Có bao nhiêu giá trị nguyên của tham số $m$ để $A \subset B$?",
                ["1"],
                1.0,
                r"$A \subset B \Leftrightarrow 2 < m$ và $m + 3 < 7 \Leftrightarrow 2 < m < 4$. Vì $m \in \mathbb{Z}$ nên chỉ có $m = 3$ ($1$ giá trị).",
            ),
        ],
    },

    # =========================================================================
    # CHUYÊN ĐỀ 2: BẤT PHƯƠNG TRÌNH VÀ HỆ BẤT PHƯƠNG TRÌNH BẬC NHẤT HAI ẨN
    # =========================================================================
    {
        "id": "math-10-topic-2",
        "subject_id": "math",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương II: Bất phương trình và Hệ bất phương trình bậc nhất hai ẩn",
        "title": "Chuyên đề 2: Bất phương trình và Hệ bất phương trình bậc nhất hai ẩn",
        "summary": "Biểu diễn miền nghiệm của BPT/hệ BPT bậc nhất hai ẩn và bài toán tối ưu tuyến tính trên miền đa giác.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 20,
        "theory_markdown": r"""### 1. Mục tiêu (Yêu cầu cần đạt)

> **[Mục tiêu]** Sau chuyên đề này, học sinh nắm vững và vận dụng được:
> - Nhận biết bất phương trình và hệ bất phương trình bậc nhất hai ẩn; kiểm tra nhanh một cặp số $(x_0; y_0)$ có phải nghiệm của bất phương trình hay hệ hay không.
> - Biểu diễn chính xác miền nghiệm của bất phương trình và hệ bất phương trình bậc nhất hai ẩn trên mặt phẳng tọa độ $Oxy$, xác định đầy đủ các đỉnh của miền đa giác nghiệm.
> - Đọc ngược hệ bất phương trình từ hình vẽ miền nghiệm trên mặt phẳng tọa độ.
> - Xây dựng mô hình quy hoạch tuyến tính hai biến để giải bài toán tối đa hóa lợi nhuận và tối thiểu hóa chi phí trong thực tế.

![Miền nghiệm đa giác lồi OABC và tối ưu tuyến tính trên mặt phẳng Oxy](/diagrams/math/math-10-topic-2.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** **Bất phương trình bậc nhất hai ẩn** $x, y$ có dạng $ax + by \le c$ (hoặc $<, \ge, >$) với $a, b, c \in \mathbb{R}$ và $a, b$ không đồng thời bằng $0$ ($a^2 + b^2 \ne 0$). Về mặt hình học, đường thẳng bờ $d: ax + by = c$ cắt mặt phẳng $Oxy$ thành hai nửa mặt phẳng đối lập: trên một nửa biểu thức $ax + by - c$ luôn dương, nửa còn lại luôn âm. Do tính liên tục, dấu chỉ đổi khi đi xuyên qua $d$, nên chỉ cần thử **đúng một điểm** $M(x_0; y_0) \notin d$ là xác định được ngay toàn bộ miền nghiệm!

> **[Công thức trọng tâm]** Tại sao biểu thức tuyến tính $F(x; y) = ax + by$ luôn đạt giá trị lớn nhất và nhỏ nhất trên miền đa giác lồi đóng, bị chặn $\mathcal{D}$ tại ít nhất một **đỉnh**? Hãy hình dung họ các đường thẳng song song $ax + by = k$ trượt tịnh tiến trên mặt phẳng: khi $k$ tăng dần, đường thẳng trượt về một phía; vị trí chạm đầu tiên (ứng với GTNN) và vị trí rời khỏi miền đa giác cuối cùng (ứng với GTLN) chắc chắn phải đi qua một **đỉnh** (hoặc chứa cả một cạnh nối hai đỉnh cực biên).

**Dạng tổng quát bất phương trình bậc nhất hai ẩn:**
$$ax + by \le c \qquad (\text{với } a^2 + b^2 \ne 0)$$

**Hàm mục tiêu tuyến tính hai biến:**
$$F(x; y) = ax + by$$

**Nguyên lí đạt cực trị tại các đỉnh miền đa giác lồi $\mathcal{D}$:**
$$\max_{(x; y) \in \mathcal{D}} F(x; y) = \max_{V \in \text{đỉnh}(\mathcal{D})} F(V) \qquad;\qquad \min_{(x; y) \in \mathcal{D}} F(x; y) = \min_{V \in \text{đỉnh}(\mathcal{D})} F(V)$$

| Thành phần khi biểu diễn miền nghiệm | Quy tắc chuẩn xác | Ví dụ minh họa |
| :--- | :--- | :--- |
| Dấu $\le$ hoặc $\ge$ | Kẻ bờ $d$ bằng **nét liền** (lấy cả các điểm trên $d$) | $2x + y \le 8$: biên thuộc miền nghiệm |
| Dấu $<$ hoặc $>$ | Kẻ bờ $d$ bằng **nét đứt** (không lấy các điểm trên $d$) | $x - y > 2$: biên không thuộc miền nghiệm |
| Đường thẳng $d$ không qua gốc ($c \ne 0$) | Chọn ngay điểm thử $O(0; 0)$ để thế cực nhanh | $2(0) + 0 \le 8$ đúng $\Rightarrow$ lấy nửa chứa $O$ |
| Đường thẳng $d$ đi qua gốc ($c = 0$) | **Cấm** chọn $O(0; 0)$; chọn $(1; 0)$ hoặc $(0; 1) \notin d$ | $2x - y \ge 0$: thử $(1; 0)$ được $2 \ge 0$ (đúng) |
| Miền nghiệm hệ BPT | Giao các miền nghiệm (phần mặt phẳng **không bị gạch**) | Tập hợp tất cả $(x; y)$ thỏa đồng thời mọi BPT |

| Cụm từ trong bài toán thực tế | Bất phương trình tương ứng | Giải thích mô hình hóa |
| :--- | :--- | :--- |
| "Tối đa / không vượt quá / nhiều nhất $M$" | $ax + by \le M$ | Giới hạn trần về ngân sách, nguyên liệu, thời gian máy |
| "Ít nhất / tối thiểu / không ít hơn $m$" | $ax + by \ge m$ | Yêu cầu sàn về dinh dưỡng, sản lượng tối thiểu |
| "Sản phẩm / diện tích / thời gian không âm" | $x \ge 0,\; y \ge 0$ | Ràng buộc luôn có ở góc phần tư thứ nhất |
| "Chênh lệch hai đại lượng không quá $k$" | $\lvert x - y\rvert \le k \Leftrightarrow -k \le x - y \le k$ | Tách thành $2$ bất phương trình tuyến tính độc lập |

### 3. Bẫy thường gặp, Mẹo giải nhanh & Ứng dụng thực tế

> **[Bẫy & Sai lầm thường gặp]**
> - **Bẫy 1 (Quên điều kiện thực tế $x \ge 0, y \ge 0$):** Nếu thiếu hai ràng buộc này, miền nghiệm sẽ không bị chặn và không có đỉnh ở trục tọa độ, dẫn đến kết luận sai hoàn toàn về lợi nhuận tối đa.
> - **Bẫy 2 (Chọn nhầm $O(0; 0)$ khi $c = 0$):** Với $x - 2y > 0$, thay $(0; 0)$ ra $0 > 0$ không cho biết nửa mặt phẳng nào đúng vì $O$ nằm ngay trên bờ! Phải chọn điểm khác như $(1; 0)$.
> - **Bẫy 3 (Lấy nhầm giao điểm nằm ngoài miền nghiệm):** Khi hệ có $4$ bất phương trình trở lên, số giao điểm từng đôi đường thẳng nhiều hơn số đỉnh thực của đa giác! **Phản chứng:** giao điểm của $d_1, d_2$ có thể vi phạm $d_3$. Mọi đỉnh ứng viên bắt buộc phải thử lại vào **tất cả** các bất phương trình còn lại.
> - **Bẫy 4 (Bỏ qua điều kiện nguyên $x, y \in \mathbb{N}$ khi cần):** Trong bài toán đếm sản phẩm nguyên chiếc, nếu đỉnh tối ưu có tọa độ phân số, ta phải kiểm tra các điểm nguyên gần đỉnh nhất bên trong miền nghiệm.

> **[Mẹo giải nhanh]**
> - **Chiến thuật "Gạch phần SAI":** Đừng tô màu phần đúng cho từng BPT (sẽ chồng màu rất rối), hãy luôn **gạch bỏ phần không thỏa mãn**. Kết thúc, vùng giấy trắng duy nhất còn sót lại chính là miền nghiệm chung!
> - **Bấm máy CASIO tìm đỉnh siêu tốc:** Dùng chế độ giải hệ bậc nhất 2 ẩn (`MENU 9 → 1 → 2` trên fx-580VN X) cho từng cặp bờ giao nhau, rồi dùng `CALC` nhập `aX + bY` để tính giá trị $F$ tại từng đỉnh chỉ trong vài giây.
> - **Mẹo kiểm tra đỉnh thực:** Ngay khi tìm được tọa độ $(x_0; y_0)$ giao điểm của 2 bờ, nhẩm thay vào các BPT còn lại của hệ; chỉ giữ lại nếu thỏa mãn $100\%$.

> **[Ứng dụng thực tế]** Đây chính là trường hợp $2$ biến của **Quy hoạch tuyến tính (Linear Programming)** — công cụ cốt lõi trong vận trù học và kinh tế lượng. Các hãng hàng không dùng quy hoạch tuyến tính để xếp lịch phi hành đoàn tối ưu chi phí; nhà máy sản xuất dùng nó phân bổ dây chuyền và nguyên liệu; ngành y tế và chăn nuôi dùng nó xây dựng khẩu phần dinh dưỡng đủ vi chất với chi phí thấp nhất.

### 4. Phân dạng toán & Phương pháp giải

#### Dạng 1: Kiểm tra nghiệm & Biểu diễn miền nghiệm của bất phương trình / hệ BPT
- **Nhận diện:** Cho sẵn BPT hoặc hệ $2$–$4$ BPT bậc nhất hai ẩn, yêu cầu vẽ miền nghiệm, nhận diện hình dạng hoặc tính diện tích miền nghiệm.
- **Các bước giải:** **Bước 1:** Với mỗi BPT, vẽ đường thẳng bờ $d_i$ bằng cách tìm $2$ giao điểm với $Ox, Oy$ (hoặc $2$ điểm có tọa độ nguyên) → **Bước 2:** Chọn điểm thử không nằm trên $d_i$ rồi gạch bỏ nửa mặt phẳng không thỏa mãn → **Bước 3:** Vùng không bị gạch là miền nghiệm; tìm tọa độ các đỉnh bằng cách giải hệ $2$ phương trình bờ tương ứng.
- **Lưu ý quan trọng:** Diện tích miền tam giác, hình thang vuông có thể tính trực tiếp bằng công thức hình học cơ bản hoặc chia thành các tam giác nhỏ.

#### Dạng 2: Tìm giá trị lớn nhất / nhỏ nhất của $F(x; y) = ax + by$ trên miền đa giác
- **Nhận diện:** Cho hệ BPT tạo miền đóng (hoặc miền không bị chặn hướng dương với $a, b > 0$ tìm GTNN), yêu cầu tìm $\max F$ hoặc $\min F$.
- **Các bước giải:** **Bước 1:** Biểu diễn miền nghiệm và liệt kê chính xác tất cả các đỉnh của miền đa giác → **Bước 2:** Kiểm tra mỗi đỉnh đều thỏa mãn toàn bộ hệ BPT → **Bước 3:** Tính $F(x; y)$ tại từng đỉnh, lập bảng so sánh → **Bước 4:** Kết luận giá trị lớn nhất / nhỏ nhất và tọa độ điểm đạt cực trị.
- **Lưu ý quan trọng:** Nếu $F$ đạt cùng giá trị lớn nhất tại hai đỉnh kề nhau $A, B$ thì $F$ đạt lớn nhất tại **mọi điểm** trên đoạn thẳng $AB$.

#### Dạng 3: Đọc ngược hệ bất phương trình từ hình vẽ miền nghiệm
- **Nhận diện:** Cho sẵn hình vẽ miền tam giác / tứ giác trên $Oxy$ (biết tọa độ các đỉnh), yêu cầu viết hệ BPT xác định miền đó.
- **Các bước giải:** **Bước 1:** Viết phương trình đường thẳng đi qua từng cặp đỉnh kề nhau tạo thành cạnh đa giác → **Bước 2:** Chọn một điểm nằm hẳn bên trong đa giác (hoặc đỉnh đối diện với cạnh đang xét) thay vào vế trái phương trình cạnh → **Bước 3:** Chọn đúng dấu $\le, \ge$ (nét liền) hay $<, >$ (nét đứt) theo dấu thu được.
- **Lưu ý quan trọng:** Nhanh nhất là dùng dạng phương trình đoạn chắn $\dfrac{x}{a} + \dfrac{y}{b} = 1$ khi cạnh cắt $Ox$ tại $(a; 0)$ và $Oy$ tại $(0; b)$.

#### Dạng 4: Bài toán tối ưu hóa thực tế (Sản xuất, Dinh dưỡng, Vận tải)
- **Nhận diện:** Đề văn dài mô tả $2$ loại sản phẩm/dịch vụ với các định mức giới hạn và đơn giá lợi nhuận/chi phí.
- **Các bước giải:** **Bước 1:** Lập bảng tóm tắt dữ liệu theo $2$ biến $x, y$ và ghi rõ điều kiện $x \ge 0, y \ge 0$ → **Bước 2:** Chuyển từng dòng ràng buộc thành hệ BPT và viết hàm mục tiêu $F(x; y)$ → **Bước 3:** Xác định các đỉnh của miền nghiệm và tính $F$ tại mỗi đỉnh → **Bước 4:** Đối chiếu điều kiện thực tế (số nguyên, đơn vị) và trả lời trọn vẹn câu hỏi đề bài.
- **Lưu ý quan trọng:** Cẩn thận đổi thống nhất đơn vị (giờ vs phút, kg vs gam, nghìn đồng vs triệu đồng) trước khi lập hệ.

> **[Ví dụ minh họa]** **Đề bài:** Tìm giá trị nhỏ nhất của $F(x; y) = 4x + 3y$ trên miền nghiệm của hệ: $x \ge 0;\; y \ge 0;\; x + y \ge 4;\; 2x + y \ge 6$.
> - **Bước 1 (Tìm các đỉnh miền nghiệm không bị chặn):** Miền nằm ở góc phần tư thứ nhất và phía trên hai đường $d_1: x + y = 4$, $d_2: 2x + y = 6$. Giao với $Ox$ ($y = 0$) cần $x \ge 4$ và $2x \ge 6 \Rightarrow A(4; 0)$. Giao với $Oy$ ($x = 0$) cần $y \ge 4$ và $y \ge 6 \Rightarrow C(0; 6)$. Giao $d_1 \cap d_2$: trừ hai phương trình được $x = 2, y = 2 \Rightarrow B(2; 2)$.
> - **Bước 2 (Tính $F$ tại các đỉnh biên):** $F(4; 0) = 16$; $F(2; 2) = 4(2) + 3(2) = 14$; $F(0; 6) = 18$.
> - **Bước 3 (Kết luận & Kiểm chứng):** Vì $4 > 0, 3 > 0$ và miền mở ra vô hạn theo hướng tăng $x, y$, $F$ đạt GTNN tại $B(2; 2)$ với $F_{\min} = 14$. Thật vậy: $4x + 3y = 2(x + y) + (2x + y) \ge 2(4) + 6 = 14$!""",
        "exercises": [
            {
                "source_label": "Ví dụ 1 · Bài toán sản xuất thực tế",
                "prompt_markdown": r"Một tiệm bánh thủ công sản xuất hai loại bánh A và B mỗi ngày. Mỗi hộp bánh A cần $2$ giờ nướng máy, $1$ giờ trang trí tay và đem lại lợi nhuận $40$ nghìn đồng; mỗi hộp bánh B cần $1$ giờ nướng máy, $2$ giờ trang trí tay và đem lại lợi nhuận $50$ nghìn đồng. Mỗi ngày lò nướng hoạt động tối đa $8$ giờ và nhân công trang trí tối đa $10$ giờ. Hỏi tiệm cần sản xuất bao nhiêu hộp mỗi loại để đạt lợi nhuận lớn nhất?",
                "hint_markdown": r"Kiểm tra nhanh đỉnh $B(2; 4)$: thỏa mãn cả $2x + y = 8$ và $x + 2y = 10$, đồng thời là số nguyên dương nên hoàn toàn hợp lệ trong thực tế.",
                "solution_markdown": r"""Gọi $x, y$ ($x \ge 0, y \ge 0$) lần lượt là số hộp bánh A và B sản xuất trong ngày.
Hệ ràng buộc: $2x + y \le 8$; $x + 2y \le 10$; $x \ge 0; y \ge 0$. Hàm lợi nhuận: $F(x; y) = 40x + 50y$ (nghìn đồng). Miền nghiệm là tứ giác $OABC$ với các đỉnh:
- $O(0; 0) \Rightarrow F = 0$;
- $A(4; 0)$ (giao $2x + y = 8$ với $Ox$) $\Rightarrow F = 160$;
- $C(0; 5)$ (giao $x + 2y = 10$ với $Oy$) $\Rightarrow F = 250$;
- $B$ là giao của $2x + y = 8$ và $x + 2y = 10 \Rightarrow$ giải hệ được $x = 2, y = 4 \Rightarrow B(2; 4) \Rightarrow F = 40(2) + 50(4) = 280$.
Vậy lợi nhuận lớn nhất là $280$ nghìn đồng khi sản xuất $2$ hộp bánh A và $4$ hộp bánh B.""",
            },
            {
                "source_label": "Ví dụ 2 · Diện tích miền nghiệm của hệ BPT",
                "prompt_markdown": r"Xác định miền nghiệm và tính diện tích miền nghiệm của hệ bất phương trình: $x \ge 0;\; y \ge 0;\; x + y \le 6;\; y \le 4$.",
                "hint_markdown": r"Hai bờ $y = 0$ và $y = 4$ song song với nhau, đồng thời cùng vuông góc với bờ $x = 0$, nên miền nghiệm là một hình thang vuông rất dễ tính diện tích.",
                "solution_markdown": r"""**Bước 1: Xác định các đường biên và miền nghiệm.**
Các đường bờ là $Ox\;(y = 0)$, $Oy\;(x = 0)$, $d_1: x + y = 6$ và $d_2: y = 4$.
Thử $O(0; 0)$ vào $x + y \le 6$ và $y \le 4$ đều thỏa mãn, nên miền nghiệm nằm trong góc phần tư thứ nhất, phía dưới $d_1$ và $d_2$.

**Bước 2: Tìm tọa độ các đỉnh của miền tứ giác $OABC$.**
- $O(0; 0)$: giao của $x = 0$ và $y = 0$.
- $A(6; 0)$: giao của $y = 0$ và $x + y = 6$ (thỏa $y = 0 \le 4$).
- $B(2; 4)$: giao của $y = 4$ và $x + y = 6$.
- $C(0; 4)$: giao của $x = 0$ và $y = 4$ (thỏa $0 + 4 = 4 \le 6$).

**Bước 3: Tính diện tích.**
Tứ giác $OABC$ là hình thang vuông tại $O$ và $C$ với hai đáy $OA = 6$, $CB = 2$ và chiều cao $OC = 4$:
$$S_{OABC} = \dfrac{(OA + CB) \cdot OC}{2} = \dfrac{(6 + 2) \cdot 4}{2} = 16 \text{ (đvdt)}.$$""",
            },
            {
                "source_label": "Ví dụ 3 · Tối thiểu hóa chi phí (Khẩu phần dinh dưỡng)",
                "prompt_markdown": r"Một trang trại cần phối trộn hai loại thức ăn X và Y cho vật nuôi mỗi ngày. Mỗi kg thức ăn X giá $20$ nghìn đồng, chứa $2$ đơn vị đạm và $1$ đơn vị khoáng; mỗi kg thức ăn Y giá $25$ nghìn đồng, chứa $1$ đơn vị đạm và $2$ đơn vị khoáng. Khẩu phần mỗi ngày cần ít nhất $8$ đơn vị đạm và $10$ đơn vị khoáng. Hỏi cần mua bao nhiêu kg mỗi loại để tổng chi phí là nhỏ nhất?",
                "hint_markdown": r"Với bài toán tối thiểu hóa chi phí, miền nghiệm mở ra phía trên bên phải; chỉ cần giữ các đỉnh thỏa mãn ĐỒNG THỜI cả hai bất phương trình $\ge$.",
                "solution_markdown": r"""**Bước 1: Lập mô hình bài toán.**
Gọi $x, y$ ($x \ge 0, y \ge 0$) lần lượt là số kg thức ăn X và Y mua mỗi ngày.
Hệ ràng buộc: $2x + y \ge 8$ (đạm); $x + 2y \ge 10$ (khoáng); $x \ge 0;\; y \ge 0$.
Hàm chi phí cần tối thiểu hóa: $C(x; y) = 20x + 25y$ (nghìn đồng).

**Bước 2: Tìm các đỉnh của miền nghiệm.**
- Giao với $Ox$ ($y = 0$): cần $2x \ge 8$ và $x \ge 10 \Rightarrow x \ge 10 \Rightarrow$ đỉnh $A(10; 0)$.
- Giao với $Oy$ ($x = 0$): cần $y \ge 8$ và $2y \ge 10 \Rightarrow y \ge 8 \Rightarrow$ đỉnh $D(0; 8)$.
- Giao của $2x + y = 8$ và $x + 2y = 10$: nhân phương trình đầu với $2$ được $4x + 2y = 16$, trừ phương trình hai được $3x = 6 \Rightarrow x = 2, y = 4 \Rightarrow$ đỉnh $B(2; 4)$.

**Bước 3: So sánh chi phí tại các đỉnh và kiểm chứng.**
- $C(10; 0) = 200$; $C(2; 4) = 20(2) + 25(4) = 140$; $C(0; 8) = 200$.
Kiểm chứng đại số: $C(x; y) = 5(2x + y) + 10(x + 2y) \ge 5\cdot 8 + 10\cdot 10 = 140$.
Vậy chi phí nhỏ nhất là $140$ nghìn đồng khi mua $2\text{ kg}$ thức ăn X và $4\text{ kg}$ thức ăn Y.""",
            },
            {
                "source_label": "Ví dụ 4 · Đọc ngược hệ BPT từ miền tam giác",
                "prompt_markdown": r"Cho miền tam giác $ABC$ (kể cả biên) có các đỉnh $A(0; 0)$, $B(4; 0)$ và $C(2; 4)$. Hãy viết hệ bất phương trình bậc nhất hai ẩn có miền nghiệm là miền tam giác $ABC$ và tìm giá trị lớn nhất của $F(x; y) = 3x + 2y$ trên miền đó.",
                "hint_markdown": r"Cạnh $AC$ đi qua gốc tọa độ $A(0; 0)$ nên không được dùng $A$ làm điểm thử cho cạnh $AC$; hãy dùng đỉnh đối diện $B(4; 0)$ để xác định chiều bất đẳng thức.",
                "solution_markdown": r"""**Bước 1: Viết phương trình các cạnh và xác định dấu bất phương trình.**
- Cạnh $AB$ nằm trên trục $Ox$: $y = 0$. Điểm $C(2; 4)$ có $y_C = 4 > 0 \Rightarrow y \ge 0$.
- Cạnh $AC$ đi qua $A(0; 0)$ và $C(2; 4)$ có phương trình $y = 2x \Leftrightarrow 2x - y = 0$. Thử đỉnh đối diện $B(4; 0)$: $2(4) - 0 = 8 > 0 \Rightarrow 2x - y \ge 0$.
- Cạnh $BC$ đi qua $B(4; 0)$ và $C(2; 4)$ có hệ số góc $\dfrac{4 - 0}{2 - 4} = -2$, phương trình $y = -2(x - 4) \Leftrightarrow 2x + y = 8$. Thử đỉnh đối diện $A(0; 0)$: $2(0) + 0 = 0 < 8 \Rightarrow 2x + y \le 8$.

Vậy hệ bất phương trình cần tìm là: $y \ge 0;\; 2x - y \ge 0;\; 2x + y \le 8$.

**Bước 2: Tìm giá trị lớn nhất của $F(x; y) = 3x + 2y$.**
Tính $F$ tại ba đỉnh: $F(0; 0) = 0$; $F(4; 0) = 12$; $F(2; 4) = 3(2) + 2(4) = 14$.
Vậy giá trị lớn nhất của $F$ trên miền tam giác $ABC$ là $14$, đạt được tại $C(2; 4)$.""",
            },
        ],
        "quiz": [
            _mc(
                r"Cặp số nào sau đây là một nghiệm của bất phương trình $2x - 3y > 4$?",
                [r"$(1; 0)$", r"$(2; 1)$", r"$(4; 1)$", r"$(0; -1)$"],
                2,
                r"Thay $(4; 1)$ vào vế trái: $2\cdot 4 - 3\cdot 1 = 5 > 4$ (thỏa mãn).",
            ),
            _mc(
                r"Điểm $O(0; 0)$ thuộc miền nghiệm của bất phương trình nào sau đây?",
                [r"$x + 2y \ge 3$", r"$3x - y < -2$", r"$2x + 5y \le 1$", r"$x - y > 4$"],
                2,
                r"Thay $(0; 0)$ vào $2x + 5y \le 1$ được $0 \le 1$ (đúng).",
            ),
            _mc(
                r"Miền nghiệm của hệ $x \ge 0, y \ge 0, x + y \le 4$ là hình gì?",
                [r"Hình vuông", r"Tam giác vuông cân", r"Hình chữ nhật", r"Hình thang"],
                1,
                r"Miền nghiệm giới hạn bởi $Ox, Oy$ và $x + y = 4$ là tam giác vuông cân đỉnh $O(0;0), A(4;0), B(0;4)$.",
            ),
            _mc(
                r"Bất phương trình nào sau đây KHÔNG phải bất phương trình bậc nhất hai ẩn?",
                [r"$x - 5y \le 0$", r"$0x + 2y > 6$", r"$x^2 + y \le 3$", r"$-x + y \ge 7$"],
                2,
                r"$x^2 + y \le 3$ có bậc hai đối với $x$, không phải bậc nhất.",
            ),
            _tf(
                r"Cho hệ bất phương trình: $x \ge 0; y \ge 0; x + y \le 5; x \le 3$. Xét các khẳng định sau:",
                [
                    r"Cặp số $(2; 3)$ là một nghiệm của hệ bất phương trình.",
                    r"Miền nghiệm của hệ là một miền tứ giác.",
                    r"Tọa độ các đỉnh của miền nghiệm gồm $(0; 0), (3; 0), (3; 2)$ và $(0; 5)$.",
                    r"Giá trị lớn nhất của biểu thức $F = 2x + 3y$ trên miền nghiệm là $14$.",
                ],
                [True, True, True, False],
                r"a) Đúng; b) Đúng; c) Đúng; d) Sai vì tại $(0; 5)$ thì $F = 15 > 14$.",
            ),
            _sa(
                r"Tìm giá trị lớn nhất của $F(x; y) = 3x + 2y$ trên miền nghiệm của hệ: $x \ge 0; y \ge 0; x + y \le 6; 2x + y \le 10$.",
                ["16"],
                16.0,
                r"Các đỉnh là $(0;0), (5;0), (4;2), (0;6)$. Tại $(4; 2)$: $F = 3\cdot 4 + 2\cdot 2 = 16$ là lớn nhất.",
            ),
            _sa(
                r"Tìm giá trị lớn nhất của $F(x; y) = 5x + 4y$ trên miền nghiệm của hệ: $x \ge 0; y \ge 0; x + 2y \le 12; 3x + y \le 16$.",
                ["36"],
                36.0,
                r"Giao điểm hai đường $x + 2y = 12$ và $3x + y = 16$ là $(4; 4)$. Tại $(4; 4)$: $F = 5\cdot 4 + 4\cdot 4 = 36$.",
            ),
        ],
    },

    # =========================================================================
    # CHUYÊN ĐỀ 3: HÀM SỐ VÀ ĐỒ THỊ
    # =========================================================================
    {
        "id": "math-10-topic-3",
        "subject_id": "math",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương III: Hàm số và Đồ thị",
        "title": "Chuyên đề 3: Hàm số và Đồ thị (Hàm số bậc hai)",
        "summary": "Tập xác định, sự biến thiên, bảng biến thiên, đồ thị parabol y = ax² + bx + c và bài toán thực tế.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 30,
        "theory_markdown": r"""### 1. Mục tiêu (Yêu cầu cần đạt)

> **[Mục tiêu]** Sau chuyên đề này, học sinh nắm vững và vận dụng được:
> - Xác định chính xác tập xác định, tập giá trị và khoảng đồng biến, nghịch biến của hàm số từ biểu thức giải tích hoặc từ hình dạng đồ thị.
> - Thiết lập bảng biến thiên, vẽ đồ thị hàm số bậc hai $y = ax^2 + bx + c$ ($a \ne 0$) và xác định đầy đủ tọa độ đỉnh, trục đối xứng, giao điểm với các trục tọa độ.
> - Tìm phương trình Parabol từ các dữ kiện hình học và xét giá trị lớn nhất, nhỏ nhất của hàm bậc hai trên một đoạn $[p; q]$.
> - Xây dựng mô hình hàm số bậc hai để giải các bài toán thực tế về quỹ đạo ném, kết cấu vòm cầu, doanh thu và diện tích tối ưu.

![Đồ thị parabol y = ax² + bx + c với đỉnh I, trục đối xứng và so sánh a > 0, a < 0](/diagrams/math/math-10-topic-3.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** **Hàm số** $y = f(x)$ là một quy tắc gán mỗi giá trị đầu vào $x$ trong tập xác định $D$ với **duy nhất một** giá trị đầu ra $y$. Trên đồ thị $Oxy$, hàm số **đồng biến** trên khoảng $K$ khi đồ thị đi lên từ trái sang phải ($x_1 < x_2 \Rightarrow f(x_1) < f(x_2)$) và **nghịch biến** khi đồ thị đi xuống từ trái sang phải ($x_1 < x_2 \Rightarrow f(x_1) > f(x_2)$).

> **[Công thức trọng tâm]** Tại sao đỉnh của parabol $y = ax^2 + bx + c$ ($a \ne 0$) lại có tọa độ $I\left(-\dfrac{b}{2a}; -\dfrac{\Delta}{4a}\right)$? Hãy **hoàn thành bình phương** hàm số thành dạng đỉnh $y = a\left(x + \dfrac{b}{2a}\right)^2 - \dfrac{\Delta}{4a}$. Vì bình phương luôn không âm và triệt tiêu duy nhất tại $x = -\dfrac{b}{2a}$, nên mọi đặc trưng của parabol lập tức hiện rõ: $x_I = -\dfrac{b}{2a}$ là trục đối xứng, $y_I = -\dfrac{\Delta}{4a}$ là giá trị cực trị (nhỏ nhất nếu $a > 0$, lớn nhất nếu $a < 0$), còn $\lvert a\rvert$ càng lớn thì hai nhánh parabol càng dựng đứng ôm sát trục đối xứng!

**Dạng chính tắc (hoàn thành bình phương) của hàm số bậc hai:**
$$y = ax^2 + bx + c = a\left(x + \dfrac{b}{2a}\right)^2 - \dfrac{\Delta}{4a} \qquad (\Delta = b^2 - 4ac,\; a \ne 0)$$

**Tọa độ đỉnh và trục đối xứng của Parabol:**
$$I\left(-\dfrac{b}{2a};\; -\dfrac{\Delta}{4a}\right) \qquad;\qquad \text{Trục đối xứng: } x = -\dfrac{b}{2a}$$

**Điều kiện tìm tập xác định của hàm số sơ cấp:**
$$\dfrac{A(x)}{B(x)} \Rightarrow B(x) \ne 0 \quad;\quad \sqrt{A(x)} \Rightarrow A(x) \ge 0 \quad;\quad \dfrac{1}{\sqrt{A(x)}} \Rightarrow A(x) > 0$$

| Đặc trưng của $y = ax^2 + bx + c$ | Trường hợp $a > 0$ | Trường hợp $a < 0$ |
| :--- | :--- | :--- |
| Bề lõm đồ thị Parabol | Hướng **lên trên** (hình chữ U) | Hướng **xuống dưới** (hình vòm) |
| Khoảng đồng biến | $\left(-\dfrac{b}{2a}; +\infty\right)$ | $\left(-\infty; -\dfrac{b}{2a}\right)$ |
| Khoảng nghịch biến | $\left(-\infty; -\dfrac{b}{2a}\right)$ | $\left(-\dfrac{b}{2a}; +\infty\right)$ |
| Tập giá trị $T$ | $\left[-\dfrac{\Delta}{4a}; +\infty\right)$ | $\left(-\infty; -\dfrac{\Delta}{4a}\right]$ |
| Cực trị trên $\mathbb{R}$ | Đạt **GTNN** bằng $y_I$ tại $x = x_I$ | Đạt **GTLN** bằng $y_I$ tại $x = x_I$ |

| Đọc dấu hệ số từ đồ thị $(P)$ | Dấu hiệu trực quan trên hình vẽ | Kết luận nhanh |
| :--- | :--- | :--- |
| Dấu của $a$ | Nhánh phải đi lên hay đi xuống | Đi lên $\Rightarrow a > 0$; đi xuống $\Rightarrow a < 0$ |
| Dấu của $c$ | Giao điểm của $(P)$ với trục tung $Oy$ là $(0; c)$ | Cắt trên $Ox \Rightarrow c > 0$; cắt dưới $Ox \Rightarrow c < 0$ |
| Dấu của $b$ | Vị trí trục đối xứng $x_I = -\dfrac{b}{2a}$ so với $Oy$ | Nằm bên phải $Oy \Rightarrow a, b$ **trái dấu**; bên trái $\Rightarrow$ **cùng dấu** |
| Dấu của $\Delta$ | Số giao điểm của $(P)$ với trục hoành $Ox$ | $2$ giao điểm $\Rightarrow \Delta > 0$; tiếp xúc $\Rightarrow \Delta = 0$; không cắt $\Rightarrow \Delta < 0$ |

### 3. Bẫy thường gặp, Mẹo giải nhanh & Ứng dụng thực tế

> **[Bẫy & Sai lầm thường gặp]**
> - **Bẫy 1 (Quên kiểm tra đỉnh có thuộc đoạn $[p; q]$ hay không):** Khi tìm GTNN/GTLN của $y = x^2 - 4x + 5$ trên đoạn $[3; 6]$, hoành độ đỉnh $x_I = 2 \notin [3; 6]$! Nếu lấy ngay $y_I = 1$ là **sai hoàn toàn**; trên $[3; 6]$ hàm đồng biến nên GTNN phải là $y(3) = 2$.
> - **Bẫy 2 (Nhầm dấu trục đối xứng hoặc lấy tung độ làm khoảng biến thiên):** Trục đối xứng là $x = -\dfrac{b}{2a}$ (có dấu trừ), không phải $\dfrac{b}{2a}$. Ngoài ra, khoảng đồng biến/nghịch biến luôn là khoảng của **biến $x$**, tuyệt đối không dùng tung độ đỉnh $y_I$!
> - **Bẫy 3 (Thiếu điều kiện $A(x) > 0$ cho căn ở mẫu):** Với $\dfrac{1}{\sqrt{5 - x}}$, nhiều bạn chỉ đặt $5 - x \ge 0$ mà quên mẫu khác $0$, dẫn đến lấy thừa đầu mút $x = 5$.
> - **Bẫy 4 (Đặt hệ trục tọa độ bất tiện trong bài toán vòm parabol):** Nếu không đặt trục $Oy$ trùng trục đối xứng của cổng vòm thì phải giải hệ $3$ ẩn $(a, b, c)$ thay vì dùng $b = 0$ chỉ còn $2$ ẩn rất dễ sai sót.

> **[Mẹo giải nhanh]**
> - **Bấm máy CASIO tìm đỉnh trong 3 giây:** Vào chế độ giải phương trình bậc hai (`MENU 9 → 2 → 2` trên fx-580VN X), nhập $a, b, c$ rồi nhấn `=` tiếp sau các nghiệm — máy sẽ hiển thị trực tiếp **`Min/Max of X = x_I`** và **`Y = y_I`**!
> - **Công thức đỉnh rút gọn cho Parabol:** Khi đề cho biết trước đỉnh $I(x_0; y_0)$, viết ngay phương trình dạng **$y = a(x - x_0)^2 + y_0$** thay vì $ax^2 + bx + c$ — giảm từ $3$ ẩn xuống còn đúng $1$ ẩn $a$!
> - **Kiểm tra ngược giao điểm:** Luôn thay $x = x_I$ để tính $y_I$ thay vì thuộc lòng $-\dfrac{\Delta}{4a}$, và kiểm tra tính đối xứng: $f(x_I - h) = f(x_I + h)$.

> **[Ứng dụng thực tế]** Quỹ đạo chuyển động của quả bóng đá, tia nước đài phun, viên đạn trong trọng trường đều tuân theo phương trình parabol $h(t) = -\dfrac{1}{2}gt^2 + v_0t + h_0$. Trong kiến trúc cầu đường, cáp treo chính của cầu dây võng chịu tải đều và các vòm cổng chịu lực lớn mang hình parabol để phân tán lực nén tối ưu. Trong kinh doanh, mối quan hệ giữa giá bán và sản lượng tạo nên hàm doanh thu bậc hai giúp doanh nghiệp xác định "điểm giá vàng" tối đa hóa lợi nhuận.

### 4. Phân dạng toán & Phương pháp giải

#### Dạng 1: Tìm tập xác định và xét sự biến thiên của hàm số
- **Nhận diện:** Hàm số chứa phân thức, căn bậc hai hoặc cho bằng nhiều công thức trên các miền khác nhau.
- **Các bước giải:** **Bước 1:** Liệt kê toàn bộ điều kiện có nghĩa (mẫu $\ne 0$, biểu thức trong căn chẵn $\ge 0$, trong căn ở mẫu $> 0$) → **Bước 2:** Giải từng điều kiện và lấy **giao** các tập nghiệm trên trục số → **Bước 3:** Viết tập xác định $D$ gọn nhất dưới dạng khoảng, đoạn, hiệu tập hợp.
- **Lưu ý quan trọng:** Với hàm cho theo từng nhánh (hàm mảnh), tập xác định là **hợp** các miền xác định trên từng nhánh.

#### Dạng 2: Khảo sát, vẽ đồ thị và nhận diện dấu hệ số Parabol
- **Nhận diện:** Cho hàm bậc hai cụ thể cần vẽ bảng biến thiên/đồ thị, hoặc cho hình vẽ đồ thị cần xác định dấu $a, b, c$ và số nghiệm phương trình $ax^2 + bx + c = m$.
- **Các bước giải:** **Bước 1:** Tính $x_I = -\dfrac{b}{2a}$ và thay vào hàm tìm $y_I$ → **Bước 2:** Lập bảng biến thiên theo dấu của $a$ → **Bước 3:** Lấy giao điểm với $Oy$ là $(0; c)$, điểm đối xứng $(2x_I; c)$ và thêm $2$ điểm đẹp đối xứng qua trục $x = x_I$ để vẽ parabol trơn mượt.
- **Lưu ý quan trọng:** Đường thẳng ngang $y = m$ cắt $(P)$ tại bao nhiêu điểm thì phương trình $ax^2 + bx + c = m$ có bấy nhiêu nghiệm thực.

#### Dạng 3: Xác định phương trình Parabol $(P): y = ax^2 + bx + c$ ($a \ne 0$)
- **Nhận diện:** Đề cho $3$ dữ kiện độc lập (đi qua $3$ điểm, hoặc có đỉnh $I$, trục đối xứng, giá trị cực trị).
- **Các bước giải:** **Bước 1:** Nếu biết đỉnh $I(x_0; y_0)$, viết ngay $y = a(x - x_0)^2 + y_0$; nếu không, đặt $y = ax^2 + bx + c$ → **Bước 2:** Dịch từng dữ kiện thành phương trình tuyến tính theo $a, b, c$ (trục đối xứng $x = k \Leftrightarrow b = -2ka$) → **Bước 3:** Giải hệ tìm $a, b, c$ và kiểm tra $a \ne 0$.
- **Lưu ý quan trọng:** Dữ kiện "đạt GTNN bằng $y_0$ tại $x = x_0$" cung cấp đồng thời $3$ thông tin: $a > 0$, $x_I = x_0$ và $y_I = y_0$.

#### Dạng 4: Cực trị trên đoạn $[p; q]$ & Mô hình hóa bài toán thực tế
- **Nhận diện:** Tìm GTLN/GTNN trên đoạn $[p; q]$, bài toán cổng vòm parabol, quỹ đạo ném, tối ưu giá vé/diện tích rào vườn.
- **Các bước giải:** **Bước 1:** Với bài toán thực tế, chọn hệ trục $Oxy$ trùng trục đối xứng (hoặc gọi biến $x$ kèm miền xác định thực tế) → **Bước 2:** Lập hàm bậc hai $y = f(x)$ và tính hoành độ đỉnh $x_I = -\dfrac{b}{2a}$ → **Bước 3:** Nếu $x_I \in [p; q]$, so sánh $f(p), f(q), f(x_I)$; nếu $x_I \notin [p; q]$, chỉ so sánh $f(p)$ và $f(q)$ → **Bước 4:** Kết luận đúng đơn vị thực tế.
- **Lưu ý quan trọng:** Trong bài toán định giá, luôn kiểm tra giá bán mới và sản lượng mới đều phải dương.

> **[Ví dụ minh họa]** **Đề bài:** Tìm giá trị lớn nhất và giá trị nhỏ nhất của hàm số $y = x^2 - 6x + 5$ trên đoạn $[1; 5]$.
> - **Bước 1 (Tìm tọa độ đỉnh):** Ta có $a = 1 > 0$ và hoành độ đỉnh $x_I = -\dfrac{-6}{2\cdot 1} = 3$. Vì $3 \in [1; 5]$ nên đỉnh parabol nằm trong đoạn đang xét.
> - **Bước 2 (Tính giá trị tại hai đầu mút và đỉnh):** $y(1) = 1 - 6 + 5 = 0$; $y(3) = 9 - 18 + 5 = -4$; $y(5) = 25 - 30 + 5 = 0$.
> - **Bước 3 (Kết luận & Kiểm chứng đối xứng):** Vì $1$ và $5$ đối xứng nhau qua $x_I = 3$ nên $y(1) = y(5) = 0$ (khớp hoàn hảo). Vậy trên đoạn $[1; 5]$, $\min y = -4$ (tại $x = 3$) và $\max y = 0$ (tại $x = 1$ hoặc $x = 5$).""",
        "exercises": [
            {
                "source_label": "Ví dụ 1 · Bài toán cổng vòm parabol",
                "prompt_markdown": r"Một cổng chào công viên có dạng parabol với chiều rộng chân cổng là $8\text{ m}$ và chiều cao tối đa ở chính giữa là $4\text{ m}$. Một xe tải chở thiết bị rộng $4\text{ m}$ đi chính giữa cổng thì chiều cao tối đa của xe (tính theo mét) phải nhỏ hơn bao nhiêu để không chạm cổng?",
                "hint_markdown": r"Đặt trục $Oy$ trùng trục đối xứng làm hệ số $b = 0$, rút ngắn một nửa khối lượng tính toán.",
                "solution_markdown": r"""Chọn hệ trục $Oxy$ sao cho trục $Ox$ trùng mặt đất, gốc $O$ ở chính giữa chân cổng và trục $Oy$ đi qua đỉnh cổng. Khi đó chân cổng là $A(-4; 0), B(4; 0)$ và đỉnh là $I(0; 4)$.
Parabol có trục đối xứng $Oy$ nên có dạng $y = ax^2 + c$. Vì đi qua $I(0; 4)$ nên $c = 4$. Vì đi qua $B(4; 0)$ nên $16a + 4 = 0 \Rightarrow a = -\dfrac{1}{4}$.
Vậy phương trình parabol là $y = -\dfrac{1}{4}x^2 + 4$.
Xe rộng $4\text{ m}$ đi chính giữa cổng nên hai mép trên của xe ứng với $x = \pm 2$. Thay $x = 2$ vào phương trình: $y = -\dfrac{1}{4}\cdot 4 + 4 = 3\text{ (m)}$. Vậy xe phải có chiều cao nhỏ hơn $3\text{ m}$.""",
            },
            {
                "source_label": "Ví dụ 2 · Tìm tập xác định hàm số chứa căn & mẫu",
                "prompt_markdown": r"Tìm tập xác định của hàm số $y = \dfrac{\sqrt{3x + 6}}{x^2 - 4} + \dfrac{1}{\sqrt{5 - x}}$.",
                "hint_markdown": r"Chú ý phần tử $x = -2$ thỏa mãn $3x + 6 \ge 0$ nhưng lại làm mẫu $x^2 - 4$ bằng $0$, nên đầu mút $-2$ phải đổi thành ngoặc tròn.",
                "solution_markdown": r"""**Bước 1: Đặt đầy đủ các điều kiện xác định.**
Hàm số xác định khi và chỉ khi đồng thời thỏa mãn ba điều kiện:
- Biểu thức trong căn ở tử không âm: $3x + 6 \ge 0 \Leftrightarrow x \ge -2$.
- Mẫu thức thứ nhất khác $0$: $x^2 - 4 \ne 0 \Leftrightarrow x \ne 2$ và $x \ne -2$.
- Biểu thức trong căn ở mẫu dương hẳn: $5 - x > 0 \Leftrightarrow x < 5$.

**Bước 2: Lấy giao các điều kiện trên trục số.**
Kết hợp $x \ge -2$, $x < 5$ và $x \ne -2, x \ne 2$, ta thu được $-2 < x < 5$ và $x \ne 2$.

**Kết luận:** Tập xác định của hàm số là $D = (-2; 5) \setminus \{2\}$.""",
            },
            {
                "source_label": "Ví dụ 3 · Lập phương trình Parabol bằng dạng đỉnh",
                "prompt_markdown": r"Xác định phương trình parabol $(P): y = ax^2 + bx + c$ ($a \ne 0$) biết $(P)$ có đỉnh $I(2; -1)$ và đi qua điểm $A(0; 3)$. Tìm các giao điểm của $(P)$ với trục hoành.",
                "hint_markdown": r"Dùng ngay dạng đỉnh $y = a(x - x_I)^2 + y_I$ thay vì giải hệ $3$ phương trình theo $a, b, c$.",
                "solution_markdown": r"""**Bước 1: Biểu diễn parabol qua tọa độ đỉnh $I(2; -1)$.**
Vì $(P)$ có đỉnh $I(2; -1)$ nên phương trình có dạng: $y = a(x - 2)^2 - 1$ ($a \ne 0$).

**Bước 2: Tìm hệ số $a$.**
Vì $(P)$ đi qua $A(0; 3)$ nên thay $x = 0, y = 3$ ta được:
$$a(0 - 2)^2 - 1 = 3 \Leftrightarrow 4a = 4 \Leftrightarrow a = 1 \quad (\text{thỏa mãn } a \ne 0).$$
Khai triển phương trình: $y = (x - 2)^2 - 1 = x^2 - 4x + 3$.

**Bước 3: Tìm giao điểm với trục hoành $Ox$.**
Giải $x^2 - 4x + 3 = 0 \Leftrightarrow x = 1$ hoặc $x = 3$.
Vậy $(P): y = x^2 - 4x + 3$, cắt $Ox$ tại hai điểm $(1; 0)$ và $(3; 0)$.""",
            },
            {
                "source_label": "Ví dụ 4 · Bài toán tối ưu doanh thu rạp chiếu phim",
                "prompt_markdown": r"Một rạp chiếu phim bán vé với giá $80$ nghìn đồng/vé thì trung bình mỗi suất có $200$ khán giả. Khảo sát cho thấy cứ giảm giá $5$ nghìn đồng/vé thì số khán giả trung bình tăng thêm $20$ người. Hỏi rạp nên bán giá vé bao nhiêu nghìn đồng để doanh thu mỗi suất đạt lớn nhất và doanh thu lớn nhất đó là bao nhiêu?",
                "hint_markdown": r"Gọi $x$ là số lần giảm giá $5$ nghìn đồng để biểu thức giá vé $(80 - 5x)$ và số khán giả $(200 + 20x)$ thật gọn gàng.",
                "solution_markdown": r"""**Bước 1: Lập hàm doanh thu theo biến $x$.**
Gọi $x$ là số lần giảm giá $5$ nghìn đồng (điều kiện giá vé dương: $80 - 5x > 0 \Leftrightarrow x < 16$).
- Giá vé mới: $80 - 5x$ (nghìn đồng/vé).
- Số khán giả tương ứng: $200 + 20x$ (người).
- Hàm doanh thu (nghìn đồng):
$$R(x) = (80 - 5x)(200 + 20x) = -100x^2 + 600x + 16\,000.$$

**Bước 2: Tìm cực đại của hàm số bậc hai.**
Hàm $R(x)$ có $a = -100 < 0$ nên đạt giá trị lớn nhất tại hoành độ đỉnh:
$$x_I = -\dfrac{600}{2(-100)} = 3 \quad (\text{thỏa mãn } x < 16).$$

**Bước 3: Tính giá vé tối ưu và doanh thu cực đại.**
- Giá vé tối ưu: $80 - 5\cdot 3 = 65$ (nghìn đồng/vé), lúc này có $200 + 20\cdot 3 = 260$ khán giả.
- Doanh thu lớn nhất: $R(3) = 65 \cdot 260 = 16\,900$ (nghìn đồng) $= 16{,}9$ triệu đồng.""",
            },
        ],
        "quiz": [
            _mc(
                r"Tập xác định của hàm số $y = \dfrac{\sqrt{2x - 6}}{x - 5}$ là:",
                [r"$[3; +\infty)$", r"$[3; +\infty) \setminus \{5\}$", r"$(3; +\infty) \setminus \{5\}$", r"$\mathbb{R} \setminus \{5\}$"],
                1,
                r"Điều kiện: $2x - 6 \ge 0 \Leftrightarrow x \ge 3$ và $x - 5 \ne 0 \Leftrightarrow x \ne 5$. Vậy $D = [3; +\infty) \setminus \{5\}$.",
            ),
            _mc(
                r"Tọa độ đỉnh của parabol $y = 2x^2 - 8x + 5$ là:",
                [r"$(2; -3)$", r"$(-2; 29)$", r"$(2; 3)$", r"$(4; 5)$"],
                0,
                r"Hoành độ đỉnh $x_I = -\dfrac{-8}{2\cdot 2} = 2$, tung độ $y_I = 2(4) - 8(2) + 5 = -3$.",
            ),
            _mc(
                r"Hàm số $y = -x^2 + 6x - 5$ đồng biến trên khoảng nào sau đây?",
                [r"$(3; +\infty)$", r"$(-\infty; 3)$", r"$(-\infty; 4)$", r"$(4; +\infty)$"],
                1,
                r"Vì $a = -1 < 0$ và $x_I = 3$, hàm số đồng biến trên $(-\infty; 3)$.",
            ),
            _mc(
                r"Parabol $y = ax^2 + bx + 2$ đi qua $A(1; 0)$ và có trục đối xứng $x = 2$ có phương trình là:",
                [
                    r"$y = \dfrac{2}{3}x^2 - \dfrac{8}{3}x + 2$",
                    r"$y = x^2 - 4x + 2$",
                    r"$y = -x^2 + 4x + 2$",
                    r"$y = \dfrac{1}{2}x^2 - 2x + 2$",
                ],
                0,
                r"Ta có $a + b = -2$ và $-\dfrac{b}{2a} = 2 \Rightarrow b = -4a \Rightarrow -3a = -2 \Rightarrow a = \dfrac{2}{3}, b = -\dfrac{8}{3}$.",
            ),
            _tf(
                r"Cho hàm số bậc hai $y = x^2 - 4x + 3$ có đồ thị là parabol $(P)$. Xét tính đúng sai:",
                [
                    r"Trục đối xứng của $(P)$ là đường thẳng $x = 2$.",
                    r"$(P)$ cắt trục hoành tại hai điểm có hoành độ là $1$ và $3$.",
                    r"Hàm số nghịch biến trên khoảng $(2; +\infty)$.",
                    r"Giá trị lớn nhất của hàm số trên đoạn $[0; 5]$ là $8$.",
                ],
                [True, True, False, True],
                r"a) Đúng; b) Đúng; c) Sai (đồng biến trên $(2; +\infty)$); d) Đúng ($y(0)=3, y(2)=-1, y(5)=8$).",
            ),
            _sa(
                r"Một quả bóng được tung thẳng đứng lên cao với độ cao $h(t) = -5t^2 + 20t + 1{,}5$ (mét) sau $t$ giây. Tính độ cao lớn nhất (mét) mà quả bóng đạt được.",
                ["21.5", "21,5"],
                21.5,
                r"Đỉnh tại $t = -\dfrac{20}{2(-5)} = 2 \Rightarrow h(2) = -20 + 40 + 1{,}5 = 21{,}5\text{ (m)}$.",
                unit="m",
            ),
            _sa(
                r"Tìm giá trị của tham số $m$ để giá trị nhỏ nhất của hàm số $y = x^2 - 4x + m$ trên đoạn $[0; 5]$ bằng $3$.",
                ["7"],
                7.0,
                r"Hoành độ đỉnh $x_I = 2 \in [0; 5]$ và $a = 1 > 0 \Rightarrow \min_{[0;5]} y = y(2) = m - 4 = 3 \Rightarrow m = 7$.",
            ),
        ],
    },

    # =========================================================================
    # CHUYÊN ĐỀ 4: DẤU CỦA TAM THỨC BẬC HAI VÀ BẤT PHƯƠNG TRÌNH BẬC HAI MỘT ẨN
    # =========================================================================
    {
        "id": "math-10-topic-4",
        "subject_id": "math",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương IV: Dấu của tam thức bậc hai và Bất phương trình bậc nhất/bậc hai",
        "title": "Chuyên đề 4: Dấu của tam thức bậc hai và Bất phương trình bậc hai một ẩn",
        "summary": "Định lí dấu tam thức bậc hai, giải bất phương trình bậc hai và hai dạng phương trình chứa căn quy về bậc hai.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 40,
        "theory_markdown": r"""### 1. Mục tiêu (Yêu cầu cần đạt)

> **[Mục tiêu]** Sau chuyên đề này, học sinh nắm vững và vận dụng được:
> - Phát biểu, giải thích bằng hình học và vận dụng chính xác định lí về dấu của tam thức bậc hai $f(x) = ax^2 + bx + c$ ($a \ne 0$).
> - Giải thành thạo bất phương trình bậc hai một ẩn, bất phương trình tích/thương và các bài toán đếm nghiệm nguyên.
> - Tìm điều kiện của tham số $m$ để tam thức bậc hai (kể cả khi hệ số $a$ chứa tham số) luôn dương, không âm, luôn âm hoặc không dương với mọi $x \in \mathbb{R}$.
> - Giải thành thạo hai dạng phương trình chứa căn quy về phương trình bậc hai và loại chính xác nghiệm ngoại lai.

![Bảng xét dấu tam thức bậc hai f(x) = ax² + bx + c theo Δ < 0, Δ = 0, Δ > 0](/diagrams/math/math-10-topic-4.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** **Tam thức bậc hai** đối với $x$ là biểu thức dạng $f(x) = ax^2 + bx + c$ với $a, b, c \in \mathbb{R}$ và $a \ne 0$. Bản chất hình học của định lí dấu tam thức nằm ngay trên đồ thị parabol $y = f(x)$: khi $\Delta < 0$, parabol lơ lửng không chạm trục $Ox$ nên luôn giữ một dấu duy nhất là dấu của $a$; khi $\Delta = 0$, parabol chỉ chạm nhẹ $Ox$ tại đỉnh rồi bật ngược lại nên không đổi dấu; còn khi $\Delta > 0$, parabol xuyên qua $Ox$ tại $x_1 < x_2$, tạo ra phần cung giữa $(x_1; x_2)$ nằm trái phía trục hoành so với hai nhánh ngoài — đó chính là câu thần chú **"Trong trái, ngoài cùng"**!

> **[Công thức trọng tâm]** Với hai dạng phương trình chứa căn thức, ta bình phương hai vế để khử dấu căn và quy về phương trình bậc hai. Tuy nhiên cần hiểu rõ bản chất: phép bình phương $A = B \Rightarrow A^2 = B^2$ chỉ là **suy ra một chiều**, vì $A^2 = B^2$ chứa cả nghiệm của $A = -B$ (nghiệm ngoại lai). Do đó, học sinh phải chọn một trong hai hướng chặt chẽ: **hoặc** kèm điều kiện không âm trước khi bình phương, **hoặc** bình phương lấy phương trình hệ quả rồi **bắt buộc thử lại** từng nghiệm vào phương trình ban đầu.

**Điều kiện tam thức bậc hai luôn dương / không âm trên $\mathbb{R}$ ($a \ne 0$):**
$$ax^2 + bx + c > 0\;\forall x \in \mathbb{R} \;\Leftrightarrow\; a > 0 \text{ và } \Delta < 0 \qquad;\qquad ax^2 + bx + c \ge 0\;\forall x \in \mathbb{R} \;\Leftrightarrow\; a > 0 \text{ và } \Delta \le 0$$

**Điều kiện tam thức bậc hai luôn âm / không dương trên $\mathbb{R}$ ($a \ne 0$):**
$$ax^2 + bx + c < 0\;\forall x \in \mathbb{R} \;\Leftrightarrow\; a < 0 \text{ và } \Delta < 0 \qquad;\qquad ax^2 + bx + c \le 0\;\forall x \in \mathbb{R} \;\Leftrightarrow\; a < 0 \text{ và } \Delta \le 0$$

**Phương trình chứa căn quy về bậc hai (Dạng 1 — hai vế đều có căn):**
$$\sqrt{A(x)} = \sqrt{B(x)} \;\Leftrightarrow\; A(x) \ge 0 \;(\text{hoặc } B(x) \ge 0) \text{ và } A(x) = B(x)$$

**Phương trình chứa căn quy về bậc hai (Dạng 2 — một vế có căn):**
$$\sqrt{A(x)} = B(x) \;\Leftrightarrow\; B(x) \ge 0 \text{ và } A(x) = [B(x)]^2$$

| Trường hợp $\Delta = b^2 - 4ac$ | Số nghiệm của $f(x) = 0$ | Quy luật dấu của $f(x) = ax^2 + bx + c$ ($a \ne 0$) | Vị trí đồ thị so với trục $Ox$ |
| :--- | :--- | :--- | :--- |
| $\Delta < 0$ | Vô nghiệm | Luôn **cùng dấu với $a$** với mọi $x \in \mathbb{R}$ | Không cắt $Ox$ (nằm hẳn trên hoặc dưới $Ox$) |
| $\Delta = 0$ | Nghiệm kép $x_0 = -\dfrac{b}{2a}$ | Cùng dấu với $a$ với mọi $x \ne x_0$; $f(x_0) = 0$ | Tiếp xúc với $Ox$ tại điểm $(x_0; 0)$ |
| $\Delta > 0$ | Hai nghiệm phân biệt $x_1 < x_2$ | **Trái dấu $a$** trong $(x_1; x_2)$, **cùng dấu $a$** ngoài $[x_1; x_2]$ | Cắt $Ox$ tại hai điểm phân biệt $(x_1; 0), (x_2; 0)$ |

### 3. Bẫy thường gặp, Mẹo giải nhanh & Ứng dụng thực tế

> **[Bẫy & Sai lầm thường gặp]**
> - **Bẫy 1 (Quên xét $a = 0$ khi hệ số $a$ chứa tham số $m$):** Với $(m - 1)x^2 - 2(m - 1)x + 3 > 0\;\forall x \in \mathbb{R}$, nếu chỉ áp dụng $a > 0, \Delta' < 0$ sẽ thu được $1 < m < 4$ và **mất điểm** vì bỏ sót $m = 1$ (lúc đó BPT thành $3 > 0$, luôn đúng!).
> - **Bẫy 2 (Bình phương phương trình chứa căn nhưng quên thử lại):** Giải $\sqrt{2x^2 - 3x + 1} = x - 1$ ra $x = 0$ và $x = 1$; tại $x = 0$, vế trái bằng $1$ còn vế phải bằng $-1$ nên $x = 0$ là **nghiệm ngoại lai** bắt buộc phải loại!
> - **Bẫy 3 (Quên loại nghiệm kép khi dấu bất đẳng thức là $>$ hoặc $<$ ngặt):** Với $(x - 2)^2 > 0$, tập nghiệm là $\mathbb{R} \setminus \{2\}$ chứ KHÔNG phải $\mathbb{R}$; còn $(x - 2)^2 \le 0$ không vô nghiệm mà có đúng $1$ nghiệm $x = 2$!
> - **Bẫy 4 (Đếm thiếu nghiệm nguyên ở đầu mút đoạn):** Trên đoạn $[2; 4]$ có $4 - 2 + 1 = 3$ số nguyên ($2, 3, 4$), không phải $4 - 2 = 2$.

> **[Mẹo giải nhanh]**
> - **Dùng $\Delta' = b'^2 - ac$ khi $b$ chẵn:** Giúp hệ số nhỏ đi $4$ lần, tính nhẩm nhanh và ít sai dấu hơn hẳn so với $\Delta = b^2 - 4ac$.
> - **Giải BPT bậc hai trực tiếp bằng CASIO fx-580VN X:** Nhấn `MENU → A (Bất phương trình) → 2 (Bậc 2)` rồi chọn đúng chiều dấu (`>`, `<`, `>=`, `<=`) và nhập $a, b, c$ — máy trả thẳng tập nghiệm (kể cả `All Real Numbers` hoặc `No Solution`) để kiểm chứng $100\%$!
> - **Mẹo thử nghiệm nhanh cho phương trình căn:** Với $\sqrt{A(x)} = B(x)$, chỉ cần kiểm tra điều kiện $B(x_0) \ge 0$ sau khi giải $A(x) = [B(x)]^2$ vì khi $A(x_0) = [B(x_0)]^2$ thì $A(x_0) \ge 0$ đã tự động thỏa mãn!

> **[Ứng dụng thực tế]** Bất phương trình bậc hai giúp xác định **khoảng thời gian an toàn** khi vật thể ném lên vượt qua một độ cao ngưỡng (ví dụ pháo hoa, bóng rổ qua vành rổ, tên lửa nước), tìm **miền giá bán có lãi** (doanh thu lớn hơn chi phí cố định cộng biến phí) trong phân tích điểm hòa vốn kinh doanh, và kiểm tra giới hạn tải trọng đàn hồi của dầm kết cấu trong kỹ thuật xây dựng.

### 4. Phân dạng toán & Phương pháp giải

#### Dạng 1: Xét dấu tam thức & Giải bất phương trình bậc hai, tích – thương
- **Nhận diện:** Giải $ax^2 + bx + c \ge 0$ (hoặc $<, \le, >$) hoặc bất phương trình chứa tích/thương của nhị thức bậc nhất và tam thức bậc hai.
- **Các bước giải:** **Bước 1:** Chuyển toàn bộ về một vế (vế phải bằng $0$), quy đồng nếu có mẫu (tuyệt đối không nhân chéo khử mẫu chưa rõ dấu!) → **Bước 2:** Tìm tất cả các nghiệm của từng nhân tử tử và mẫu → **Bước 3:** Lập bảng xét dấu theo quy tắc "phải cùng, trái khác" (bậc nhất) và "trong trái, ngoài cùng" (bậc hai) → **Bước 4:** Đọc tập nghiệm và chú ý gạch $2$ sọc tại nghiệm mẫu để loại.
- **Lưu ý quan trọng:** Nhớ đếm số nghiệm nguyên bằng công thức $b - a + 1$ trên đoạn $[a; b]$ với $a, b \in \mathbb{Z}$.

#### Dạng 2: Tìm tham số $m$ để tam thức không đổi dấu trên $\mathbb{R}$
- **Nhận diện:** Yêu cầu $f(x) > 0$ (hoặc $\ge, <, \le$) nghiệm đúng với mọi $x \in \mathbb{R}$, hoặc bất phương trình vô nghiệm.
- **Các bước giải:** **Bước 1:** Nếu hệ số $a$ chứa tham số $m$, **bắt buộc xét riêng trường hợp $a = 0$** bằng cách thay trực tiếp $m$ vào BPT ban đầu → **Bước 2:** Xét trường hợp $a \ne 0$, áp dụng đúng cặp điều kiện dấu của $a$ và $\Delta$ (hoặc $\Delta'$) → **Bước 3:** Lấy **hợp** kết quả của hai trường hợp để kết luận cuối cùng.
- **Lưu ý quan trọng:** BPT "$f(x) \le 0$ vô nghiệm" hoàn toàn tương đương với "$f(x) > 0$ với mọi $x \in \mathbb{R}$"!

#### Dạng 3: Giải hai dạng phương trình chứa căn thức quy về bậc hai
- **Nhận diện:** $\sqrt{ax^2 + bx + c} = \sqrt{dx^2 + ex + f}$ hoặc $\sqrt{ax^2 + bx + c} = dx + e$.
- **Các bước giải:** **Bước 1:** Bình phương hai vế thu được phương trình hệ quả bậc nhất hoặc bậc hai → **Bước 2:** Giải phương trình hệ quả tìm các giá trị ứng viên $x_1, x_2$ → **Bước 3:** **Thử lại từng nghiệm** trực tiếp vào phương trình gốc (kiểm tra biểu thức trong căn $\ge 0$ và hai vế bằng nhau) → **Bước 4:** Loại nghiệm ngoại lai và kết luận tập nghiệm $S$.
- **Lưu ý quan trọng:** Trình bày theo phương trình hệ quả ($\Rightarrow$) rồi thử lại cực kỳ gọn gàng và tránh sai sót khi điều kiện trong căn là tam thức bậc hai phức tạp.

#### Dạng 4: Bài toán ứng dụng thực tế bất phương trình bậc hai
- **Nhận diện:** Đề yêu cầu tìm khoảng thời gian, khoảng giá bán, phạm vi khoảng cách thỏa mãn một ngưỡng cho trước.
- **Các bước giải:** **Bước 1:** Thiết lập bất đẳng thức theo yêu cầu đề bài (thường dạng $f(t) \ge H$ hoặc $L(x) > 0$) kèm điều kiện thực tế ($t \ge 0, x > 0$) → **Bước 2:** Đưa về bất phương trình bậc hai chuẩn và giải → **Bước 3:** Giao với điều kiện thực tế và trả lời đúng đại lượng đề hỏi (VD: độ dài khoảng thời gian $t_2 - t_1$).
- **Lưu ý quan trọng:** Đọc kỹ câu hỏi: đề hỏi "tại thời điểm nào" hay "kéo dài trong bao lâu".

> **[Ví dụ minh họa]** **Đề bài:** Giải phương trình $\sqrt{3x^2 - 2x + 1} = 2x - 1$.
> - **Bước 1 (Đặt điều kiện vế phải không âm & Bình phương):** Điều kiện $2x - 1 \ge 0 \Leftrightarrow x \ge \dfrac{1}{2}$. Bình phương hai vế ta được $3x^2 - 2x + 1 = (2x - 1)^2 = 4x^2 - 4x + 1 \Leftrightarrow x^2 - 2x = 0 \Leftrightarrow x = 0$ hoặc $x = 2$.
> - **Bước 2 (Đối chiếu điều kiện loại nghiệm ngoại lai):** Giá trị $x = 0$ vi phạm điều kiện $x \ge \dfrac{1}{2}$ nên bị loại; giá trị $x = 2 \ge \dfrac{1}{2}$ thỏa mãn.
> - **Bước 3 (Kiểm tra ngược & Kết luận):** Thử trực tiếp $x = 2$ vào phương trình gốc: vế trái $\sqrt{3(4) - 2(2) + 1} = \sqrt{9} = 3$, vế phải $2(2) - 1 = 3$ (khớp hoàn toàn). Vậy tập nghiệm là $S = \{2\}$.""",
        "exercises": [
            {
                "source_label": "Ví dụ 1 · Phương trình chứa căn",
                "prompt_markdown": r"Giải phương trình $\sqrt{2x^2 - 3x + 1} = x - 1$.",
                "hint_markdown": r"Phương pháp bình phương lấy phương trình hệ quả rồi thử lại giúp tránh rắc rối khi đặt điều kiện cho biểu thức bậc hai trong căn.",
                "solution_markdown": r"""Bình phương hai vế ta được phương trình hệ quả:
$$2x^2 - 3x + 1 = (x - 1)^2 \Leftrightarrow 2x^2 - 3x + 1 = x^2 - 2x + 1 \Leftrightarrow x^2 - x = 0 \Leftrightarrow x = 0 \text{ hoặc } x = 1.$$
Thử lại vào phương trình ban đầu:
- Với $x = 0$: vế trái $\sqrt{1} = 1$, vế phải $-1$ (vô lí, loại).
- Với $x = 1$: vế trái $0$, vế phải $0$ (thỏa mãn).
Vậy tập nghiệm của phương trình là $S = \{1\}$.""",
            },
            {
                "source_label": "Ví dụ 2 · Bất phương trình thương kết hợp tam thức bậc hai",
                "prompt_markdown": r"Giải bất phương trình $\dfrac{x^2 - 5x + 6}{x - 1} \le 0$.",
                "hint_markdown": r"Không được nhân chéo $x - 1$ lên vế phải vì chưa biết dấu của $x - 1$; hãy lập bảng xét dấu chung của tử và mẫu.",
                "solution_markdown": r"""**Bước 1: Tìm nghiệm của tử thức và mẫu thức.**
- Tử thức $x^2 - 5x + 6 = 0 \Leftrightarrow x = 2$ hoặc $x = 3$ (hệ số $a = 1 > 0$).
- Mẫu thức $x - 1 = 0 \Leftrightarrow x = 1$ (điều kiện xác định: $x \ne 1$).

**Bước 2: Xét dấu vế trái $T(x) = \dfrac{x^2 - 5x + 6}{x - 1}$ trên từng khoảng.**
- Trên $(-\infty; 1)$: tử dương ($+$), mẫu âm ($-$) $\Rightarrow T(x) < 0$ (nhận).
- Trên $(1; 2)$: tử dương ($+$), mẫu dương ($+$) $\Rightarrow T(x) > 0$ (loại).
- Trên $[2; 3]$: tử không dương ($\le 0$), mẫu dương ($+$) $\Rightarrow T(x) \le 0$ (nhận).
- Trên $(3; +\infty)$: tử dương ($+$), mẫu dương ($+$) $\Rightarrow T(x) > 0$ (loại).

**Bước 3: Kết luận.**
Tập nghiệm của bất phương trình là $S = (-\infty; 1) \cup [2; 3]$.""",
            },
            {
                "source_label": "Ví dụ 3 · Tham số m ở hệ số a (Bẫy trường hợp a = 0)",
                "prompt_markdown": r"Tìm tất cả các giá trị thực của tham số $m$ để bất phương trình $(m - 1)x^2 - 2(m - 1)x + 3 > 0$ nghiệm đúng với mọi $x \in \mathbb{R}$.",
                "hint_markdown": r"Hệ số của $x^2$ là $a = m - 1$ có chứa tham số, do đó bước đầu tiên luôn là kiểm tra riêng trường hợp $a = 0$.",
                "solution_markdown": r"""**Bước 1: Xét trường hợp $a = 0 \Leftrightarrow m - 1 = 0 \Leftrightarrow m = 1$.**
Thay $m = 1$ vào bất phương trình ta được: $0x^2 - 0x + 3 > 0 \Leftrightarrow 3 > 0$ (luôn đúng với mọi $x \in \mathbb{R}$).
Vậy $m = 1$ **thỏa mãn**.

**Bước 2: Xét trường hợp $a \ne 0 \Leftrightarrow m \ne 1$.**
Tam thức bậc hai luôn dương trên $\mathbb{R}$ khi và chỉ khi:
- $a = m - 1 > 0 \Leftrightarrow m > 1$;
- $\Delta' = [-(m - 1)]^2 - 3(m - 1) = (m - 1)(m - 4) < 0 \Leftrightarrow 1 < m < 4$.
Giao hai điều kiện này cho $1 < m < 4$.

**Bước 3: Kết hợp cả hai trường hợp.**
Hợp nghiệm của Bước 1 và Bước 2, ta có tất cả các giá trị cần tìm là $m \in [1; 4)$.""",
            },
            {
                "source_label": "Ví dụ 4 · Ứng dụng thực tế (Quỹ đạo pháo hoa)",
                "prompt_markdown": r"Một quả pháo hoa nhỏ được bắn thẳng đứng từ mặt đất lên cao với độ cao tính theo thời gian $t$ (giây, $t \ge 0$) là $h(t) = -5t^2 + 30t$ (mét). Hỏi quả pháo ở độ cao từ $40\text{ m}$ trở lên trong khoảng thời gian nào và kéo dài bao nhiêu giây?",
                "hint_markdown": r"Chuyển $h(t) \ge 40$ về bất phương trình bậc hai có hệ số $a > 0$ rồi dùng quy tắc 'trong trái, ngoài cùng'.",
                "solution_markdown": r"""**Bước 1: Lập bất phương trình theo yêu cầu đề bài.**
Quả pháo ở độ cao từ $40\text{ m}$ trở lên khi và chỉ khi:
$$h(t) \ge 40 \Leftrightarrow -5t^2 + 30t \ge 40 \Leftrightarrow 5t^2 - 30t + 40 \le 0 \Leftrightarrow t^2 - 6t + 8 \le 0.$$

**Bước 2: Giải bất phương trình bậc hai.**
Phương trình $t^2 - 6t + 8 = 0$ có hai nghiệm $t_1 = 2$ và $t_2 = 4$.
Vì $a = 1 > 0$, theo quy tắc "trong trái, ngoài cùng", bất phương trình $t^2 - 6t + 8 \le 0$ có nghiệm $2 \le t \le 4$ (thỏa mãn $t \ge 0$).

**Bước 3: Kết luận.**
Quả pháo ở độ cao từ $40\text{ m}$ trở lên trong khoảng thời gian từ giây thứ $2$ đến giây thứ $4$, tức là kéo dài $4 - 2 = 2\text{ giây}$.""",
            },
        ],
        "quiz": [
            _mc(
                r"Tập nghiệm của bất phương trình $x^2 - 5x + 6 \le 0$ là:",
                [r"$[2; 3]$", r"$(2; 3)$", r"$(-\infty; 2] \cup [3; +\infty)$", r"$[-3; -2]$"],
                0,
                r"Tam thức $x^2 - 5x + 6$ có hai nghiệm $2, 3$ và $a = 1 > 0$, nên $\le 0$ trên $[2; 3]$.",
            ),
            _mc(
                r"Tam thức $f(x) = -x^2 + 2x - 5$ nhận giá trị như thế nào với mọi $x \in \mathbb{R}$?",
                [r"Luôn dương", r"Luôn âm", r"Không âm", r"Đổi dấu $2$ lần"],
                1,
                r"Có $a = -1 < 0$ và $\Delta' = 1 - (-1)(-5) = -4 < 0$, nên $f(x) < 0$ với mọi $x \in \mathbb{R}$.",
            ),
            _mc(
                r"Số nghiệm của phương trình $\sqrt{x^2 + 2x + 4} = x + 2$ là:",
                [r"$0$", r"$1$", r"$2$", r"$3$"],
                1,
                r"Bình phương hai vế: $x^2 + 2x + 4 = x^2 + 4x + 4 \Rightarrow x = 0$. Thử lại: $\sqrt{4} = 2$ (thỏa mãn), có $1$ nghiệm.",
            ),
            _mc(
                r"Bất phương trình $x^2 - 4x + 4 > 0$ có tập nghiệm là:",
                [r"$\mathbb{R}$", r"$\varnothing$", r"$\mathbb{R} \setminus \{2\}$", r"$(2; +\infty)$"],
                2,
                r"$x^2 - 4x + 4 = (x - 2)^2 > 0 \Leftrightarrow x \ne 2$.",
            ),
            _tf(
                r"Cho tam thức bậc hai $f(x) = x^2 - 6x + 8$. Xét các khẳng định sau:",
                [
                    r"Phương trình $f(x) = 0$ có hai nghiệm phân biệt là $2$ và $4$.",
                    r"$f(x) < 0$ với mọi $x \in (2; 4)$.",
                    r"Số nghiệm nguyên của bất phương trình $f(x) \le 0$ là $2$.",
                    r"Bất phương trình $f(x) + m > 0$ nghiệm đúng với mọi $x \in \mathbb{R}$ khi và chỉ khi $m > 1$.",
                ],
                [True, True, False, True],
                r"a) Đúng; b) Đúng; c) Sai (gồm $2, 3, 4$ nên có $3$ nghiệm nguyên); d) Đúng ($\Delta' = 9 - (8 + m) < 0 \Leftrightarrow m > 1$).",
            ),
            _sa(
                r"Có bao nhiêu giá trị nguyên của tham số $m$ để bất phương trình $x^2 - 2mx + m + 2 > 0$ nghiệm đúng với mọi $x \in \mathbb{R}$?",
                ["2"],
                2.0,
                r"Điều kiện: $\Delta' = m^2 - m - 2 < 0 \Leftrightarrow -1 < m < 2 \Rightarrow m \in \{0; 1\}$ ($2$ giá trị).",
            ),
            _sa(
                r"Tìm nghiệm của phương trình $\sqrt{x^2 + 3x - 4} = \sqrt{2x - 2}$.",
                ["1"],
                1.0,
                r"$x^2 + 3x - 4 = 2x - 2 \Leftrightarrow x^2 + x - 2 = 0 \Rightarrow x = 1$ hoặc $x = -2$. Thử lại: $x = 1$ nhận, $x = -2$ loại vì $2(-2) - 2 < 0$.",
            ),
        ],
    },

    # =========================================================================
    # CHUYÊN ĐỀ 5: ĐẠI SỐ TỔ HỢP
    # =========================================================================
    {
        "id": "math-10-topic-5",
        "subject_id": "math",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương V: Đại số tổ hợp",
        "title": "Chuyên đề 5: Đại số tổ hợp",
        "summary": "Quy tắc cộng, quy tắc nhân, hoán vị, chỉnh hợp, tổ hợp và khai triển Nhị thức Newton với n = 4, n = 5.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 50,
        "theory_markdown": r"""### 1. Mục tiêu (Yêu cầu cần đạt)

> **[Mục tiêu]** Sau chuyên đề này, học sinh nắm vững và vận dụng được:
> - Phân biệt rõ ràng và áp dụng chính xác quy tắc cộng, quy tắc nhân và sơ đồ hình cây trong các bài toán đếm nhiều bước hoặc nhiều phương án.
> - Hiểu bản chất và tính thành thạo số hoán vị ($P_n$), chỉnh hợp ($A_n^k$), tổ hợp ($C_n^k$); nhận diện chính xác khi nào bài toán có phân biệt thứ tự hay không.
> - Vận dụng linh hoạt phương pháp chia trường hợp rời nhau, phương pháp phần bù và kỹ thuật buộc nhóm trong bài toán lập số, chọn nhóm, sắp xếp vị trí.
> - Khai triển thành thạo Nhị thức Newton $(a + b)^n$ với $n = 4$ và $n = 5$; tìm chính xác hệ số của một số hạng chỉ định.

![Sơ đồ cây quy tắc đếm, phân biệt hoán vị – chỉnh hợp – tổ hợp và Tam giác Pascal](/diagrams/math/math-10-topic-5.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** Để không bao giờ nhầm **Quy tắc cộng** và **Quy tắc nhân**, hãy tự đặt đúng một câu hỏi sau mỗi hành động: *"Công việc ĐÃ HOÀN TẤT chưa?"*. Nếu **ĐÃ XONG** (chọn $1$ trong nhiều phương án thay thế, từ khóa **HOẶC**) thì dùng **Quy tắc cộng**; nếu **CHƯA XONG** (phải làm liên tiếp nhiều công đoạn nối tiếp, từ khóa **VÀ**) thì dùng **Quy tắc nhân**.

> **[Công thức trọng tâm]** Tại sao $C_n^k = \dfrac{A_n^k}{k!}$? Bởi vì mỗi tập con gồm $k$ phần tử (một tổ hợp không phân biệt thứ tự) đều có thể xếp thành hàng theo đúng $k!$ thứ tự khác nhau để sinh ra $k!$ chỉnh hợp! Do đó $A_n^k = k!\cdot C_n^k$. Còn với Nhị thức Newton $(a + b)^n$, khi nhân $n$ thừa số $(a + b)(a + b)\cdots(a + b)$, muốn thu được đơn thức $a^{n-k}b^k$ ta phải chọn đúng $k$ dấu ngoặc lấy $b$ (và $n - k$ ngoặc còn lại lấy $a$) — số cách chọn đúng bằng $C_n^k$!

**Công thức Hoán vị, Chỉnh hợp và Tổ hợp ($0 \le k \le n$):**
$$P_n = n! \qquad;\qquad A_n^k = \dfrac{n!}{(n - k)!} \qquad;\qquad C_n^k = \dfrac{n!}{k!(n - k)!} = \dfrac{A_n^k}{k!}$$

**Hai tính chất đối xứng và hệ thức Pascal của tổ hợp:**
$$C_n^k = C_n^{n - k} \qquad;\qquad C_n^{k - 1} + C_n^k = C_{n + 1}^k \quad (1 \le k \le n)$$

**Khai triển Nhị thức Newton cho $n = 4$ và $n = 5$:**
$$(a + b)^4 = a^4 + 4a^3b + 6a^2b^2 + 4ab^3 + b^4 \qquad;\qquad (a + b)^5 = a^5 + 5a^4b + 10a^3b^2 + 10a^2b^3 + 5ab^4 + b^5$$

| Công cụ đếm | Bản chất & Câu hỏi phân biệt | Công thức & Ví dụ điển hình |
| :--- | :--- | :--- |
| Quy tắc cộng | Chia công việc thành các phương án **độc lập, rời nhau** | $N = m_1 + m_2 + \dots + m_k$ (Chọn $1$ trà **hoặc** $1$ nước ép) |
| Quy tắc nhân | Chia công việc thành các công đoạn **liên tiếp bắt buộc** | $N = m_1 \cdot m_2 \cdots m_k$ (Chọn áo **và** chọn quần **và** chọn giày) |
| Hoán vị $P_n$ | Dùng **tất cả** $n$ phần tử khác nhau và **có thứ tự** | $P_n = n!$ (Xếp $5$ bạn thành $1$ hàng ngang: $5! = 120$) |
| Chỉnh hợp $A_n^k$ | Lấy $k$ phần tử từ $n$ phần tử ($k \le n$) và **CÓ thứ tự** | $A_n^k = \dfrac{n!}{(n - k)!}$ (Chọn lớp trưởng, lớp phó, bí thư) |
| Tổ hợp $C_n^k$ | Lấy $k$ phần tử từ $n$ phần tử ($k \le n$), **KHÔNG thứ tự** | $C_n^k = \dfrac{n!}{k!(n - k)!}$ (Chọn $3$ bạn trực nhật, vẽ đoạn thẳng) |
| Tam giác Pascal | Dòng $4$: $1-4-6-4-1$; Dòng $5$: $1-5-10-10-5-1$ | Số hạng tổng quát: $T_{k+1} = C_n^k a^{n-k} b^k$ ($0 \le k \le n$) |

### 3. Bẫy thường gặp, Mẹo giải nhanh & Ứng dụng thực tế

> **[Bẫy & Sai lầm thường gặp]**
> - **Bẫy 1 (Nhầm giữa Chỉnh hợp $A_n^k$ và Tổ hợp $C_n^k$):** Phép thử vàng: *"Nếu hoán đổi vai trò hai người vừa chọn, kết quả có tạo ra phương án mới không?"* Chọn $2$ người làm Lớp trưởng & Lớp phó $\to$ đổi vai là khác ngay $\to$ $A_n^2$; chọn $2$ người đi trực nhật $\to$ đổi vai vẫn là cùng một cặp $\to$ $C_n^2$.
> - **Bẫy 2 (Bẫy chữ số $0$ trong bài toán lập số chẵn):** Với tập $\{0; 1; 2; 3; 4; 5\}$, nếu gộp chung $c \in \{0; 2; 4\}$ vào $1$ bước chọn sẽ **sai ngay** vì khi $c = 0$ thì $a$ có $5$ cách chọn, còn khi $c \in \{2; 4\}$ thì $a$ chỉ còn $4$ cách (do $a \ne 0$ và $a \ne c$)! Bắt buộc phải tách riêng TH1 ($c = 0$) và TH2 ($c \in \{2; 4\}$).
> - **Bẫy 3 (Đếm trùng lặp khi chọn "ít nhất 1..."):** Chọn $3$ học sinh sao cho có ít nhất $1$ nữ mà viết $C_6^1 \cdot C_{13}^2$ là **sai hoàn toàn** vì nhóm có $2$ nữ $(N_1, N_2, B_1)$ bị đếm trùng $2$ lần (chọn $N_1$ trước rồi $N_2$, và chọn $N_2$ trước rồi $N_1$)! Luôn dùng **chia trường hợp rời nhau** hoặc **phần bù**.
> - **Bẫy 4 (Quên dấu trừ và hệ số kèm biến trong Nhị thức Newton):** Trong $(2x - 3)^5$, thành phần thứ hai là $(-3)$ chứ không phải $3$, và $(2x)^{5-k} = 2^{5-k}\cdot x^{5-k}$ (rất hay quên nâng lũy thừa hệ số $2$).

> **[Mẹo giải nhanh]**
> - **Bấm máy CASIO chuẩn tốc độ:** Giai thừa $n!$: phím `SHIFT x⁻¹`; Chỉnh hợp $A_n^k$: nhập `n` → `SHIFT ×` (`nPr`) → `k`; Tổ hợp $C_n^k$: nhập `n` → `SHIFT ÷` (`nCr`) → `k`.
> - **Quy tắc "Cột mốc khó tính đi trước":** Trong bài toán lập số hoặc xếp hàng, luôn chọn vị trí bị ràng buộc chặt nhất trước (chữ số tận cùng chẵn/lẻ, chữ số đầu $\ne 0$, người bắt buộc đứng đầu hàng).
> - **Mẹo kiểm tra hệ số Nhị thức Newton:** Tổng toàn bộ các hệ số của khai triển $P(x) = (ax + b)^n$ luôn bằng $P(1) = (a + b)^n$. Sau khi khai triển xong, cộng tất cả hệ số lại đối chiếu với $(a + b)^n$ là phát hiện sai sót trong $3$ giây!

> **[Ứng dụng thực tế]** Đại số tổ hợp là trái tim của **an toàn thông tin và mật mã học** (tính tổng không gian mật khẩu $62^8$ hay độ khó bẻ khóa mã PIN, biển số xe, mã vạch), **thiết kế mạng và tin sinh học** (đếm số tổ hợp bộ ba nucleotide mã hóa axit amin trong ADN: $4^3 = 64$ bộ ba), và **tính xác suất** trong bảo hiểm, tài chính cũng như kiểm soát chất lượng công nghiệp.

### 4. Phân dạng toán & Phương pháp giải

#### Dạng 1: Đếm số tự nhiên, mã số, mật khẩu, lộ trình
- **Nhận diện:** Lập số tự nhiên $k$ chữ số (khác nhau hoặc tùy ý), chia hết cho $2, 5$, chẵn/lẻ, lớn hơn/nhỏ hơn một số cho trước.
- **Các bước giải:** **Bước 1:** Đặt dạng số $\overline{a_1 a_2 \dots a_k}$ ($a_1 \ne 0$) → **Bước 2:** Xử lý vị trí có điều kiện khó nhất trước; nếu tập có số $0$ và có điều kiện chẵn/chia hết cho $5$, **tách riêng trường hợp chữ số cuối bằng $0$** → **Bước 3:** Áp dụng quy tắc nhân trong từng trường hợp rồi quy tắc cộng để tổng hợp.
- **Lưu ý quan trọng:** Đọc thật kỹ hai chữ **"đôi một khác nhau"** — nếu đề không ghi thì các chữ số được phép lặp lại!

#### Dạng 2: Bài toán chọn nhóm, đội hình (Trực tiếp & Phần bù)
- **Nhận diện:** Chọn $k$ người/vật từ nhiều nhóm đối tượng khác nhau thỏa mãn điều kiện "đúng...", "ít nhất...", "nhiều nhất...".
- **Các bước giải:** **Bước 1:** Xác định rõ có phân biệt chức vụ/thứ tự hay không ($A_n^k$ hay $C_n^k$) → **Bước 2:** Nếu cụm từ là "ít nhất $1$", ưu tiên dùng **phần bù**: $\text{Số cách} = \text{Tổng cách bất kỳ} - \text{Số cách vi phạm}$ → **Bước 3:** Nếu giải trực tiếp, liệt kê đủ mọi trường hợp rời nhau rồi cộng lại.
- **Lưu ý quan trọng:** Tuyệt đối không chọn "một phần trước rồi chọn tự do phần còn lại từ chung một rổ" gây đếm trùng!

#### Dạng 3: Sắp xếp vị trí có điều kiện (Đứng cạnh nhau / Không đứng cạnh nhau)
- **Nhận diện:** Xếp $n$ người thành hàng ngang sao cho nhóm A luôn đứng kề nhau hoặc không có hai người nào của nhóm A đứng cạnh nhau.
- **Các bước giải:** **Bước 1 (Đứng cạnh nhau — Kỹ thuật buộc nhóm):** Coi $m$ phần tử kề nhau là $1$ khối lớn (hoán vị nội bộ $m!$), rồi xếp khối lớn đó với $(n - m)$ phần tử còn lại thành $(n - m + 1)!$ cách $\Rightarrow$ nhân lại → **Bước 2 (Không đứng cạnh nhau — Kỹ thuật chèn vách ngăn):** Xếp $p$ phần tử tự do trước ($p!$ cách) tạo ra $p + 1$ khe trống, rồi chọn và xếp $m$ phần tử bị cấm kề nhau vào các khe trống ($A_{p+1}^m$ cách).
- **Lưu ý quan trọng:** Kiểm tra xem xếp theo hàng ngang (có đầu – cuối) hay bàn tròn.

#### Dạng 4: Khai triển Nhị thức Newton ($n = 4, 5$) & Tìm hệ số
- **Nhận diện:** Khai triển $(ax + b)^4, (ax + b)^5$ hoặc tìm hệ số của $x^m$, tính tổng tổ hợp.
- **Các bước giải:** **Bước 1:** Xác định đúng hai hạng tử $A$ và $B$ (mang theo cả dấu âm của $B$ nếu có) → **Bước 2:** Viết số hạng tổng quát $T_{k+1} = C_n^k A^{n-k} B^k$ ($k \in \{0; 1; \dots; n\}$) → **Bước 3:** Tách riêng phần hệ số và phần biến $x$, giải phương trình số mũ để tìm $k$ rồi thay vào tính hệ số.
- **Lưu ý quan trọng:** Phân biệt **số hạng chứa $x^m$** (có cả $x^m$) với **hệ số của $x^m$** (chỉ là phần số thực, không kèm $x^m$).

> **[Ví dụ minh họa]** **Đề bài:** Tìm hệ số của $x^3$ trong khai triển biểu thức $(2x - 3)^5$.
> - **Bước 1 (Viết số hạng tổng quát):** Số hạng tổng quát trong khai triển $(2x - 3)^5$ là $T_{k+1} = C_5^k \cdot (2x)^{5-k} \cdot (-3)^k = C_5^k \cdot 2^{5-k} \cdot (-3)^k \cdot x^{5-k}$ (với $0 \le k \le 5$).
> - **Bước 2 (Tìm chỉ số $k$ tương ứng với $x^3$):** Cho số mũ của $x$ bằng $3$: $5 - k = 3 \Leftrightarrow k = 2$.
> - **Bước 3 (Tính hệ số & Kết luận):** Thay $k = 2$, hệ số của $x^3$ là $C_5^2 \cdot 2^3 \cdot (-3)^2 = 10 \cdot 8 \cdot 9 = 720$. (Lưu ý $(-3)^2 = +9 > 0$ nên hệ số mang dấu dương!).""",
        "exercises": [
            {
                "source_label": "Ví dụ 1 · Lập số tự nhiên",
                "prompt_markdown": r"Từ tập chữ số $\{1; 2; 3; 4; 5; 6\}$, lập được bao nhiêu số tự nhiên chẵn gồm $3$ chữ số đôi một khác nhau?",
                "hint_markdown": r"Luôn xử lý điều kiện đặc biệt (chữ số chẵn) trước để số cách chọn ở bước sau không bị phụ thuộc.",
                "solution_markdown": r"""Gọi số cần lập là $\overline{abc}$ ($a, b, c$ đôi một khác nhau).
- Bước 1: Chọn chữ số hàng đơn vị $c \in \{2; 4; 6\}$ để số là số chẵn: có $3$ cách.
- Bước 2: Chọn $2$ chữ số còn lại từ $5$ chữ số chưa dùng và sắp xếp vào vị trí $a, b$: có $A_5^2 = 5 \cdot 4 = 20$ cách.
Theo quy tắc nhân, có tất cả $3 \cdot 20 = 60$ số thỏa mãn.""",
            },
            {
                "source_label": "Ví dụ 2 · Lập số chẵn khi tập có chữ số 0",
                "prompt_markdown": r"Từ tập chữ số $\{0; 1; 2; 3; 4; 5\}$, có thể lập được bao nhiêu số tự nhiên chẵn gồm $3$ chữ số đôi một khác nhau?",
                "hint_markdown": r"Vì $a \ne 0$ nên số cách chọn $a$ phụ thuộc vào việc chữ số tận cùng $c$ có bằng $0$ hay không; hãy tách thành $2$ trường hợp rời nhau $c = 0$ và $c \in \{2; 4\}$.",
                "solution_markdown": r"""Gọi số cần lập là $\overline{abc}$ với $a \ne 0$, $a, b, c$ đôi một khác nhau và $c \in \{0; 2; 4\}$.

**Trường hợp 1: $c = 0$.**
- Chọn $c$: có $1$ cách ($c = 0$).
- Chọn $a \in \{1; 2; 3; 4; 5\}$: có $5$ cách.
- Chọn $b$ từ $4$ chữ số còn lại: có $4$ cách.
Suy ra có $1 \cdot 5 \cdot 4 = 20$ số.

**Trường hợp 2: $c \in \{2; 4\}$.**
- Chọn $c$: có $2$ cách.
- Chọn $a$ khác $0$ và khác $c$: có $4$ cách.
- Chọn $b$ khác $a$ và khác $c$ (được phép chọn $0$): có $4$ cách.
Suy ra có $2 \cdot 4 \cdot 4 = 32$ số.

**Kết luận:** Theo quy tắc cộng, có tất cả $20 + 32 = 52$ số tự nhiên chẵn thỏa mãn yêu cầu.""",
            },
            {
                "source_label": "Ví dụ 3 · Chọn nhóm bằng phương pháp phần bù",
                "prompt_markdown": r"Một lớp học có $6$ học sinh nam và $5$ học sinh nữ. Giáo viên chọn ngẫu nhiên $4$ học sinh đi thi khoa học kỹ thuật. Hỏi có bao nhiêu cách chọn sao cho trong nhóm có ít nhất $1$ học sinh nam và ít nhất $1$ học sinh nữ?",
                "hint_markdown": r"Thay vì cộng $3$ trường hợp (1 nam–3 nữ, 2 nam–2 nữ, 3 nam–1 nữ), hãy lấy tổng số cách chọn trừ đi $2$ trường hợp đơn giới tính (toàn nam và toàn nữ).",
                "solution_markdown": r"""**Bước 1: Đếm tổng số cách chọn $4$ học sinh bất kỳ từ $11$ học sinh.**
Vì không phân biệt thứ tự nên số cách chọn là $C_{11}^4 = \dfrac{11 \cdot 10 \cdot 9 \cdot 8}{4!} = 330$ cách.

**Bước 2: Đếm số cách chọn vi phạm (nhóm chỉ gồm $1$ giới tính).**
- Nhóm gồm toàn học sinh nam: $C_6^4 = 15$ cách.
- Nhóm gồm toàn học sinh nữ: $C_5^4 = 5$ cách.

**Bước 3: Áp dụng phương pháp phần bù.**
Số cách chọn nhóm có đủ cả nam và nữ là:
$$330 - (15 + 5) = 310 \text{ (cách)}.$$
*(Kiểm chứng trực tiếp: $C_6^1 C_5^3 + C_6^2 C_5^2 + C_6^3 C_5^1 = 60 + 150 + 100 = 310$ cách.)*""",
            },
            {
                "source_label": "Ví dụ 4 · Sắp xếp vị trí (Kỹ thuật buộc nhóm)",
                "prompt_markdown": r"Có bao nhiêu cách xếp $3$ bạn nữ và $4$ bạn nam thành một hàng ngang sao cho $3$ bạn nữ luôn đứng cạnh nhau?",
                "hint_markdown": r"Buộc $3$ bạn nữ thành một 'khối' duy nhất để xếp cùng $4$ bạn nam, nhưng đừng quên nhân thêm số cách đổi chỗ nội bộ $3$ bạn nữ trong khối!",
                "solution_markdown": r"""**Bước 1: Tạo khối gồm $3$ bạn nữ đứng cạnh nhau.**
Coi $3$ bạn nữ là một khối $N$. Số cách hoán vị vị trí của $3$ bạn nữ bên trong khối $N$ là:
$$P_3 = 3! = 6 \text{ (cách)}.$$

**Bước 2: Xếp khối $N$ cùng với $4$ bạn nam thành hàng ngang.**
Lúc này ta có tất cả $1 + 4 = 5$ đối tượng phân biệt. Số cách xếp $5$ đối tượng này thành hàng ngang là:
$$P_5 = 5! = 120 \text{ (cách)}.$$

**Bước 3: Áp dụng quy tắc nhân.**
Tổng số cách xếp thỏa mãn là $6 \cdot 120 = 720$ cách.""",
            },
        ],
        "quiz": [
            _mc(
                r"Một quán cà phê có $5$ loại trà và $4$ loại nước ép. Khách hàng có bao nhiêu cách chọn $1$ đồ uống?",
                [r"$9$", r"$20$", r"$1$", r"$16$"],
                0,
                r"Chọn $1$ trong $2$ phương án độc lập theo quy tắc cộng: $5 + 4 = 9$ cách.",
            ),
            _mc(
                r"Số cách xếp $5$ học sinh ngồi thành một hàng ngang là:",
                [r"$25$", r"$120$", r"$60$", r"$10$"],
                1,
                r"Số hoán vị của $5$ phần tử: $5! = 120$.",
            ),
            _mc(
                r"Số cách chọn $3$ học sinh từ $10$ học sinh để làm trực nhật là:",
                [r"$720$", r"$30$", r"$120$", r"$1000$"],
                2,
                r"Không phân biệt thứ tự nên dùng tổ hợp: $C_{10}^3 = 120$.",
            ),
            _mc(
                r"Hệ số của $x^2$ trong khai triển $(2x - 1)^4$ là:",
                [r"$24$", r"$-24$", r"$6$", r"$-32$"],
                0,
                r"Số hạng chứa $x^2$ là $C_4^2 \cdot (2x)^2 \cdot (-1)^2 = 6 \cdot 4x^2 = 24x^2$, hệ số là $24$.",
            ),
            _tf(
                r"Một lớp có $8$ học sinh nam và $6$ học sinh nữ. Giáo viên chọn ngẫu nhiên một nhóm $3$ học sinh đi dự hội thảo. Xét các khẳng định:",
                [
                    r"Tổng số cách chọn nhóm $3$ học sinh bất kỳ là $C_{14}^3 = 364$.",
                    r"Số cách chọn nhóm gồm toàn học sinh nam là $56$.",
                    r"Số cách chọn nhóm có đúng $1$ học sinh nữ là $168$.",
                    r"Số cách chọn nhóm có ít nhất $1$ học sinh nữ là $310$.",
                ],
                [True, True, True, False],
                r"a) Đúng; b) Đúng ($C_8^3 = 56$); c) Đúng ($C_6^1 \cdot C_8^2 = 6 \cdot 28 = 168$); d) Sai ($364 - 56 = 308$).",
            ),
            _sa(
                r"Một đội tình nguyện có $7$ nam và $5$ nữ. Có bao nhiêu cách chọn một nhóm $4$ người gồm đúng $2$ nam và $2$ nữ?",
                ["210"],
                210.0,
                r"$C_7^2 \cdot C_5^2 = 21 \cdot 10 = 210$.",
            ),
            _sa(
                r"Tìm hệ số của $x^3$ trong khai triển $(3x + 2)^5$.",
                ["1080"],
                1080.0,
                r"Số hạng chứa $x^3$ là $C_5^2 \cdot (3x)^3 \cdot 2^2 = 10 \cdot 27x^3 \cdot 4 = 1080x^3$.",
            ),
        ],
    },

    # =========================================================================
    # CHUYÊN ĐỀ 6: HỆ THỨC LƯỢNG TRONG TAM GIÁC
    # =========================================================================
    {
        "id": "math-10-topic-6",
        "subject_id": "math",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương VI: Hệ thức lượng trong tam giác",
        "title": "Chuyên đề 6: Hệ thức lượng trong tam giác",
        "summary": "Giá trị lượng giác góc 0°–180°, Định lí Côsin, Định lí Sin, 5 công thức diện tích tam giác và đo đạc thực tế.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 60,
        "theory_markdown": r"""### 1. Mục tiêu (Yêu cầu cần đạt)

> **[Mục tiêu]** Sau chuyên đề này, học sinh nắm vững và vận dụng được:
> - Xác định chính xác giá trị lượng giác của góc $\alpha \in [0^\circ; 180^\circ]$ trên nửa đường tròn đơn vị; vận dụng hệ thức cơ bản và quan hệ hai góc phụ nhau, bù nhau.
> - Phát biểu, hiểu bản chất hình học và vận dụng linh hoạt Định lí Côsin, Định lí Sin, công thức trung tuyến và $5$ công thức diện tích tam giác để giải mọi tam giác.
> - Tính chính xác chiều cao $h_a$, bán kính đường tròn ngoại tiếp $R$ và bán kính đường tròn nội tiếp $r$ từ độ dài cạnh và góc.
> - Xây dựng mô hình tam giác để giải bài toán đo đạc thực tế (chiều cao tháp, khoảng cách qua sông, định vị tàu biển).

![Tam giác ABC với đường tròn ngoại tiếp R, nội tiếp r, Định lí Côsin và Định lí Sin](/diagrams/math/math-10-topic-6.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** Trên nửa đường tròn đơn vị tâm $O(0; 0)$ bán kính $1$ nằm phía trên trục hoành, với mỗi góc $\alpha \in [0^\circ; 180^\circ]$ có duy nhất điểm $M(x_0; y_0)$ sao cho $\widehat{xOM} = \alpha$. Khi đó $\sin\alpha = y_0 \ge 0$ và $\cos\alpha = x_0$. Vì $M$ ở nửa bên trái trục tung khi góc tù ($90^\circ < \alpha < 180^\circ$) nên **hoành độ $x_0 < 0$ còn tung độ $y_0 > 0$** — đó chính là lý do góc tù có $\cos\alpha, \tan\alpha, \cot\alpha < 0$ nhưng $\sin\alpha > 0$!

> **[Công thức trọng tâm]** **Định lí Côsin** $a^2 = b^2 + c^2 - 2bc\cos A$ chính là sự mở rộng tuyệt đẹp của Định lí Pythagore cho tam giác bất kỳ: khi $\widehat{A} = 90^\circ$, $\cos A = 0$ trả về ngay $a^2 = b^2 + c^2$; khi $A$ nhọn ($\cos A > 0$), cạnh $a$ co lại nhỏ hơn $\sqrt{b^2+c^2}$; khi $A$ tù ($\cos A < 0$), số hạng $-2bc\cos A > 0$ làm $a$ giãn dài hơn. Tương tự, công thức $S = p\cdot r$ có trực giác rất đơn giản: nối tâm nội tiếp $I$ với ba đỉnh $A, B, C$ sẽ chia $\triangle ABC$ thành $3$ tam giác nhỏ có cùng chiều cao $r$ nên $S = \dfrac{1}{2}(a+b+c)r = pr$!

**Định lí Côsin và hệ quả tìm góc tam giác:**
$$a^2 = b^2 + c^2 - 2bc\cos A \qquad;\qquad \cos A = \dfrac{b^2 + c^2 - a^2}{2bc}$$

**Định lí Sin liên hệ cạnh, góc và đường tròn ngoại tiếp $R$:**
$$\dfrac{a}{\sin A} = \dfrac{b}{\sin B} = \dfrac{c}{\sin C} = 2R$$

**Năm công thức tính diện tích $\triangle ABC$ ($p = \dfrac{a + b + c}{2}$):**
$$S = \dfrac{1}{2}a h_a = \dfrac{1}{2}ab\sin C = \dfrac{abc}{4R} = p\cdot r = \sqrt{p(p - a)(p - b)(p - c)}$$

**Hệ thức cơ bản lượng giác và công thức trung tuyến $m_a$:**
$$\sin^2\alpha + \cos^2\alpha = 1 \qquad;\qquad m_a^2 = \dfrac{2(b^2 + c^2) - a^2}{4}$$

| Góc $\alpha$ | $0^\circ$ | $30^\circ$ | $45^\circ$ | $60^\circ$ | $90^\circ$ | $120^\circ$ | $135^\circ$ | $150^\circ$ | $180^\circ$ |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| $\sin\alpha$ | $0$ | $\dfrac{1}{2}$ | $\dfrac{\sqrt{2}}{2}$ | $\dfrac{\sqrt{3}}{2}$ | $1$ | $\dfrac{\sqrt{3}}{2}$ | $\dfrac{\sqrt{2}}{2}$ | $\dfrac{1}{2}$ | $0$ |
| $\cos\alpha$ | $1$ | $\dfrac{\sqrt{3}}{2}$ | $\dfrac{\sqrt{2}}{2}$ | $\dfrac{1}{2}$ | $0$ | $-\dfrac{1}{2}$ | $-\dfrac{\sqrt{2}}{2}$ | $-\dfrac{\sqrt{3}}{2}$ | $-1$ |
| $\tan\alpha$ | $0$ | $\dfrac{\sqrt{3}}{3}$ | $1$ | $\sqrt{3}$ | Kxđ | $-\sqrt{3}$ | $-1$ | $-\dfrac{\sqrt{3}}{3}$ | $0$ |

| Dữ kiện đã biết của $\triangle ABC$ | Công cụ ưu tiên chọn ngay | Đại lượng suy ra nhanh |
| :--- | :--- | :--- |
| Biết $2$ cạnh và góc xen giữa ($b, c, A$) | Định lí Côsin tìm $a$; $S = \dfrac{1}{2}bc\sin A$ | Tìm tiếp góc còn lại bằng Côsin hoặc Sin |
| Biết độ dài $3$ cạnh ($a, b, c$) | Hệ quả Côsin tìm góc; Heron tìm $S$ | $h_a = \dfrac{2S}{a},\; R = \dfrac{abc}{4S},\; r = \dfrac{S}{p}$ |
| Biết $1$ cạnh và $2$ góc | Tính góc thứ $3$ ($180^\circ - \dots$) $\to$ Định lí Sin | Tìm ngay $2$ cạnh còn lại và bán kính $R$ |
| Quan hệ hai góc bù nhau ($\alpha + \beta = 180^\circ$) | $\sin(180^\circ - \alpha) = \sin\alpha$ | $\cos, \tan, \cot$ đều **đổi dấu** |

### 3. Bẫy thường gặp, Mẹo giải nhanh & Ứng dụng thực tế

> **[Bẫy & Sai lầm thường gặp]**
> - **Bẫy 1 (Sai dấu khi tính giá trị lượng giác góc tù):** Biết $\cos\alpha = -\dfrac{3}{5}$ ($90^\circ < \alpha < 180^\circ$), nhiều học sinh lấy $\sin\alpha = -\dfrac{4}{5}$. **Sửa đúng:** mọi góc trong tam giác ($0^\circ < \alpha < 180^\circ$) đều có $\sin\alpha > 0$, chỉ $\cos\alpha, \tan\alpha, \cot\alpha$ mới âm khi $\alpha$ tù!
> - **Bẫy 2 (Mơ hồ hai góc bù nhau khi tìm góc bằng Định lí Sin):** Nếu tìm được $\sin B = \dfrac{1}{2}$ thì $B$ có thể là $30^\circ$ **hoặc** $150^\circ$! Để tránh nhầm góc nhọn thành góc tù, khi biết $3$ cạnh hãy luôn ưu tiên **Định lí Côsin** (vì $\cos B$ xác định duy nhất một góc trong $(0^\circ; 180^\circ)$!).
> - **Bẫy 3 (Máy tính đang ở chế độ Radian `R` thay vì Độ `D`):** Khi bấm $\sin 75^\circ$ mà màn hình máy tính hiện chữ `R`, kết quả sẽ sai hoàn toàn! Luôn kiểm tra biểu tượng **`D`** ở thanh trên cùng màn hình trước khi bấm.
> - **Bẫy 4 (Quên hệ số $2$ ở $2R$ trong Định lí Sin):** Viết $\dfrac{a}{\sin A} = R$ làm sai bán kính ngoại tiếp gấp $2$ lần! Nhớ đường kính ngoại tiếp là $2R$.

> **[Mẹo giải nhanh]**
> - **Nhận diện loại tam giác siêu tốc từ $3$ cạnh ($c$ là cạnh lớn nhất):** So sánh $a^2 + b^2$ với $c^2$: nếu $a^2 + b^2 > c^2 \Rightarrow$ tam giác **nhọn**; bằng $\Rightarrow$ **vuông**; nhỏ hơn $\Rightarrow$ **tù** tại $C$!
> - **Quy tắc "Sin bù – Cos đối dấu":** Thuộc nửa đầu bảng ($0^\circ$ đến $90^\circ$), gặp góc tù như $120^\circ, 135^\circ, 150^\circ$ chỉ cần lấy $180^\circ$ trừ đi ($60^\circ, 45^\circ, 30^\circ$), giữ nguyên $\sin$, thêm dấu trừ cho $\cos, \tan, \cot$.
> - **Kiểm tra chéo bất đẳng thức bán kính:** Trong mọi tam giác, luôn có $R \ge 2r$ (bất đẳng thức Euler; dấu bằng khi tam giác đều) và góc lớn hơn đối diện cạnh lớn hơn — giúp phát hiện ngay lỗi bấm máy!

> **[Ứng dụng thực tế]** Hệ thức lượng tam giác là xương sống của **trắc địa và bản đồ vệ tinh** (phương pháp tam giác hóa đo khoảng cách giữa hai đỉnh núi, chiều rộng eo biển, chiều cao tháp mà không cần kéo thước qua chướng ngại vật), **định vị hàng hải & hàng không** (tính khoảng cách giữa hai tàu xuất phát theo hai góc phương vị khác nhau), và **thiên văn học** (tính khoảng cách từ Trái Đất tới các ngôi sao gần bằng thị sai lượng giác).

### 4. Phân dạng toán & Phương pháp giải

#### Dạng 1: Tính giá trị lượng giác góc từ $0^\circ$ đến $180^\circ$ & Rút gọn biểu thức
- **Nhận diện:** Cho một giá trị lượng giác (kèm khoảng góc nhọn/tù), yêu cầu tính các giá trị còn lại hoặc giá trị biểu thức phân thức bậc nhất/bậc hai theo $\sin\alpha, \cos\alpha$.
- **Các bước giải:** **Bước 1:** Xác định dấu của $\cos\alpha, \tan\alpha$ dựa trên góc nhọn hay góc tù (còn $\sin\alpha > 0$ luôn đúng) → **Bước 2:** Dùng $\sin^2\alpha + \cos^2\alpha = 1$ hoặc $1 + \tan^2\alpha = \dfrac{1}{\cos^2\alpha}$ để tìm giá trị còn lại → **Bước 3:** Với biểu thức đồng bậc dạng $\dfrac{m\sin\alpha + n\cos\alpha}{p\sin\alpha + q\cos\alpha}$, chia cả tử và mẫu cho $\cos\alpha$ (khi $\cos\alpha \ne 0$) để quy gọn về $\tan\alpha$!
- **Lưu ý quan trọng:** Khi rút gọn tổng các $\cos$ hoặc $\sin^2$, ghép cặp các góc bù nhau ($\alpha$ và $180^\circ - \alpha$) hoặc phụ nhau ($\alpha$ và $90^\circ - \alpha$).

#### Dạng 2: Giải tam giác cơ bản (Tìm các cạnh và góc còn lại)
- **Nhận diện:** Cho $3$ yếu tố của $\triangle ABC$ (trong đó có ít nhất $1$ cạnh), yêu cầu tìm tất cả các cạnh và góc còn lại.
- **Các bước giải:** **Bước 1:** Nhận diện dạng dữ kiện: (c–g–c) hay (c–c–c) dùng **Định lí Côsin**; (g–c–g) dùng **Định lí Sin** → **Bước 2:** Tính yếu tố đầu tiên còn thiếu → **Bước 3:** Khi tìm góc thứ hai bằng Định lí Sin, ưu tiên chọn góc đối diện cạnh **nhỏ hơn** (chắc chắn là góc nhọn!) để tránh nhầm hai góc bù nhau → **Bước 4:** Lấy $180^\circ$ trừ hai góc kia để ra góc thứ ba.
- **Lưu ý quan trọng:** Nếu đề yêu cầu làm tròn, chỉ làm tròn ở bước kết luận cuối cùng, giữ nguyên giá trị chính xác ở bước trung gian.

#### Dạng 3: Tính diện tích $S$, bán kính $R, r$, đường cao $h_a$ và trung tuyến $m_a$
- **Nhận diện:** Cho độ dài $3$ cạnh hoặc $2$ cạnh và góc xen giữa, yêu cầu tính $S, R, r, h_a, m_a$.
- **Các bước giải:** **Bước 1:** Tính diện tích $S$ trước (dùng Heron nếu biết $3$ cạnh; dùng $\dfrac{1}{2}bc\sin A$ nếu biết $2$ cạnh và góc xen giữa) → **Bước 2:** Lần lượt suy ra $h_a = \dfrac{2S}{a}$, $r = \dfrac{S}{p}$, $R = \dfrac{abc}{4S}$ (hoặc $R = \dfrac{a}{2\sin A}$) → **Bước 3:** Dùng công thức trung tuyến $m_a = \dfrac{\sqrt{2(b^2+c^2)-a^2}}{2}$ nếu cần.
- **Lưu ý quan trọng:** Với tam giác có $3$ cạnh đều lẻ hoặc phân số, biểu thức Heron vẫn gọn nếu nhóm nhân tử thành bình phương trước khi khai căn.

#### Dạng 4: Bài toán đo đạc & Định vị thực tế
- **Nhận diện:** Đo chiều cao tòa nhà/tháp/cây từ $2$ vị trí giác kế, đo khoảng cách qua sông/hồ, hai tàu chạy theo hai hướng góc lệch $\alpha$.
- **Các bước giải:** **Bước 1:** Vẽ hình mô hình hóa, đặt tên đỉnh rõ ràng và điền toàn bộ độ dài, góc đo được → **Bước 2:** Tính góc còn lại trong tam giác phụ (thường dùng tính chất góc ngoài tam giác: góc ngoài bằng tổng hai góc trong không kề nó) → **Bước 3:** Áp dụng Định lí Sin hoặc Côsin để tính cạnh trung gian, sau đó giải tam giác vuông để ra chiều cao/khoảng cách cần đo.
- **Lưu ý quan trọng:** Đừng quên cộng thêm chiều cao của giác kế (hoặc tầm mắt người đo) nếu đề bài có cho!

> **[Ví dụ minh họa]** **Đề bài:** Cho $\triangle ABC$ có độ dài ba cạnh $a = 13$, $b = 14$, $c = 15$. Tính diện tích $S$, bán kính đường tròn nội tiếp $r$ và bán kính đường tròn ngoại tiếp $R$ của tam giác.
> - **Bước 1 (Tính nửa chu vi và diện tích theo Heron):** Nửa chu vi $p = \dfrac{13 + 14 + 15}{2} = 21$. Diện tích $S = \sqrt{21(21 - 13)(21 - 14)(21 - 15)} = \sqrt{21 \cdot 8 \cdot 7 \cdot 6} = \sqrt{9 \cdot 49 \cdot 16} = 3 \cdot 7 \cdot 4 = 84$.
> - **Bước 2 (Tính $r$ và $R$):** Bán kính nội tiếp $r = \dfrac{S}{p} = \dfrac{84}{21} = 4$. Bán kính ngoại tiếp $R = \dfrac{abc}{4S} = \dfrac{13 \cdot 14 \cdot 15}{4 \cdot 84} = \dfrac{65}{8} = 8{,}125$.
> - **Bước 3 (Kiểm chứng nhanh):** Ta thấy $R = 8{,}125 > 2r = 8$ (thỏa mãn bất đẳng thức Euler $R \ge 2r$), chứng tỏ kết quả hoàn toàn hợp lí.""",
        "exercises": [
            {
                "source_label": "Ví dụ 1 · Giải tam giác",
                "prompt_markdown": r"Cho $\triangle ABC$ có $b = 6, c = 8$ và góc $A = 60^\circ$. Tính độ dài cạnh $a$ và diện tích $S$ của $\triangle ABC$.",
                "hint_markdown": r"Nhận diện ngay dạng (cạnh – góc xen giữa – cạnh) để dùng thẳng định lí côsin và công thức diện tích $\frac{1}{2}bc\sin A$.",
                "solution_markdown": r"""Theo định lí côsin:
$$a^2 = b^2 + c^2 - 2bc\cos A = 6^2 + 8^2 - 2\cdot 6\cdot 8\cdot \cos 60^\circ = 36 + 64 - 48 = 52 \Rightarrow a = 2\sqrt{13}.$$
Diện tích tam giác:
$$S = \frac{1}{2}bc\sin A = \frac{1}{2}\cdot 6\cdot 8\cdot \frac{\sqrt{3}}{2} = 12\sqrt{3}.$$""",
            },
            {
                "source_label": "Ví dụ 2 · Giá trị lượng giác góc tù & Biểu thức đồng bậc",
                "prompt_markdown": r"Cho $\sin\alpha = \dfrac{3}{5}$ với $90^\circ < \alpha < 180^\circ$. Tính $\cos\alpha$, $\tan\alpha$ và giá trị biểu thức $P = \dfrac{2\sin\alpha + 3\cos\alpha}{\sin\alpha - \cos\alpha}$.",
                "hint_markdown": r"Với góc tù ($90^\circ < \alpha < 180^\circ$) thì $\cos\alpha < 0$; sau khi có $\tan\alpha$ có thể chia cả tử và mẫu của $P$ cho $\cos\alpha$ để kiểm tra chéo.",
                "solution_markdown": r"""**Bước 1: Tính $\cos\alpha$ và $\tan\alpha$.**
Vì $\sin^2\alpha + \cos^2\alpha = 1$ nên $\cos^2\alpha = 1 - \left(\dfrac{3}{5}\right)^2 = \dfrac{16}{25}$.
Do $90^\circ < \alpha < 180^\circ$ nên $\cos\alpha < 0$, suy ra $\cos\alpha = -\dfrac{4}{5}$.
Từ đó $\tan\alpha = \dfrac{\sin\alpha}{\cos\alpha} = \dfrac{3/5}{-4/5} = -\dfrac{3}{4}$.

**Bước 2: Tính giá trị biểu thức $P$.**
Thay trực tiếp $\sin\alpha = \dfrac{3}{5}$ và $\cos\alpha = -\dfrac{4}{5}$:
$$P = \dfrac{2\cdot\dfrac{3}{5} + 3\cdot\left(-\dfrac{4}{5}\right)}{\dfrac{3}{5} - \left(-\dfrac{4}{5}\right)} = \dfrac{\dfrac{6 - 12}{5}}{\dfrac{7}{5}} = -\dfrac{6}{7}.$$""",
            },
            {
                "source_label": "Ví dụ 3 · Tính diện tích, chiều cao, bán kính nội tiếp và trung tuyến",
                "prompt_markdown": r"Cho $\triangle ABC$ có độ dài ba cạnh $a = 7$, $b = 8$, $c = 9$. Tính diện tích $S$, chiều cao $h_a$, bán kính đường tròn nội tiếp $r$ và độ dài đường trung tuyến $m_a$.",
                "hint_markdown": r"Tính $S$ trước bằng công thức Heron, sau đó tất cả $h_a$ và $r$ đều suy ra chỉ trong một phép chia.",
                "solution_markdown": r"""**Bước 1: Tính diện tích $S$ theo công thức Heron.**
Nửa chu vi $p = \dfrac{7 + 8 + 9}{2} = 12$.
$$S = \sqrt{12(12 - 7)(12 - 8)(12 - 9)} = \sqrt{12 \cdot 5 \cdot 4 \cdot 3} = \sqrt{720} = 12\sqrt{5}.$$

**Bước 2: Tính chiều cao $h_a$ và bán kính nội tiếp $r$.**
- Chiều cao kẻ từ $A$: $h_a = \dfrac{2S}{a} = \dfrac{24\sqrt{5}}{7}$.
- Bán kính nội tiếp: $r = \dfrac{S}{p} = \dfrac{12\sqrt{5}}{12} = \sqrt{5}$.

**Bước 3: Tính độ dài đường trung tuyến $m_a$.**
$$m_a^2 = \dfrac{2(b^2 + c^2) - a^2}{4} = \dfrac{2(8^2 + 9^2) - 7^2}{4} = \dfrac{290 - 49}{4} = \dfrac{241}{4} \Rightarrow m_a = \dfrac{\sqrt{241}}{2}.$$""",
            },
            {
                "source_label": "Ví dụ 4 · Đo chiều cao tháp từ hai vị trí quan sát",
                "prompt_markdown": r"Để đo chiều cao $CD$ của một tháp truyền hình mà không thể tiếp cận chân tháp $C$, người ta chọn hai điểm $A, B$ trên mặt đất nằm ngang thẳng hàng với $C$ ($B$ nằm giữa $A$ và $C$) sao cho $AB = 50\text{ m}$. Góc nâng từ $A$ và $B$ nhìn lên đỉnh tháp $D$ lần lượt là $\widehat{DAC} = 30^\circ$ và $\widehat{DBC} = 45^\circ$. Tính chiều cao $CD$ của tháp (làm tròn đến hàng phần mười của mét).",
                "hint_markdown": r"Trong $\triangle ABD$, góc ngoài $\widehat{DBC} = 45^\circ$ bằng tổng hai góc trong $\widehat{DAC} + \widehat{ADB}$, từ đó tìm ngay $\widehat{ADB} = 15^\circ$ để dùng Định lí Sin.",
                "solution_markdown": r"""**Bước 1: Xác định góc trong $\triangle ABD$.**
Vì $B$ nằm giữa $A$ và $C$ nên $\widehat{DBC}$ là góc ngoài tại đỉnh $B$ của $\triangle ABD$, suy ra:
$$\widehat{ADB} = \widehat{DBC} - \widehat{DAC} = 45^\circ - 30^\circ = 15^\circ.$$

**Bước 2: Áp dụng Định lí Sin trong $\triangle ABD$ tính $BD$.**
$$\dfrac{BD}{\sin 30^\circ} = \dfrac{AB}{\sin 15^\circ} \Rightarrow BD = \dfrac{50 \cdot \sin 30^\circ}{\sin 15^\circ} = \dfrac{25}{\sin 15^\circ}.$$

**Bước 3: Xét tam giác vuông $BCD$ (vuông tại $C$) tính $CD$.**
$$CD = BD \cdot \sin 45^\circ = \dfrac{25\sin 45^\circ}{\sin 15^\circ} = 25(\sqrt{3} + 1) \approx 68{,}3\text{ (m)}.$$
*(Kiểm chứng bằng $\cot$: $AB = AC - BC = CD(\cot 30^\circ - \cot 45^\circ) = CD(\sqrt{3} - 1) = 50 \Rightarrow CD = \dfrac{50}{\sqrt{3} - 1} = 25(\sqrt{3} + 1) \approx 68{,}3\text{ m}$.)*""",
            },
        ],
        "quiz": [
            _mc(
                r"Giá trị của $\cos 120^\circ$ bằng:",
                [r"$\dfrac{1}{2}$", r"$-\dfrac{1}{2}$", r"$\dfrac{\sqrt{3}}{2}$", r"$-\dfrac{\sqrt{3}}{2}$"],
                1,
                r"$\cos 120^\circ = -\cos 60^\circ = -\dfrac{1}{2}$.",
            ),
            _mc(
                r"Trong $\triangle ABC$, đẳng thức nào sau đây đúng?",
                [r"$a^2 = b^2 + c^2 + 2bc\cos A$", r"$\dfrac{a}{\sin A} = R$", r"$S = \dfrac{1}{2}ac\sin B$", r"$S = 2pr$"],
                2,
                r"Công thức diện tích chuẩn là $S = \dfrac{1}{2}ac\sin B$.",
            ),
            _mc(
                r"Cho $\triangle ABC$ có $a = 3, b = 4, c = 5$. Bán kính đường tròn nội tiếp $r$ bằng:",
                [r"$1$", r"$1{,}5$", r"$2$", r"$2{,}5$"],
                0,
                r"Tam giác vuông có $S = 6, p = 6 \Rightarrow r = \dfrac{S}{p} = 1$.",
            ),
            _mc(
                r"Nếu $\cos\alpha = -\dfrac{3}{5}$ với $90^\circ < \alpha < 180^\circ$ thì $\sin\alpha$ bằng:",
                [r"$-\dfrac{4}{5}$", r"$\dfrac{4}{5}$", r"$\dfrac{3}{4}$", r"$-\dfrac{3}{4}$"],
                1,
                r"Với $90^\circ < \alpha < 180^\circ$ thì $\sin\alpha > 0$, suy ra $\sin\alpha = \sqrt{1 - \cos^2\alpha} = \dfrac{4}{5}$.",
            ),
            _tf(
                r"Cho $\triangle ABC$ có độ dài ba cạnh $a = 5, b = 7, c = 8$. Xét tính đúng sai:",
                [
                    r"Nửa chu vi của tam giác là $p = 10$.",
                    r"Số đo góc $B$ bằng $60^\circ$.",
                    r"Diện tích của $\triangle ABC$ bằng $10\sqrt{3}$.",
                    r"Bán kính đường tròn ngoại tiếp $R$ lớn hơn $5$.",
                ],
                [True, True, True, False],
                r"a) Đúng; b) Đúng ($\cos B = \frac{25+64-49}{80} = \frac{1}{2}$); c) Đúng (Heron: $\sqrt{10\cdot 5\cdot 3\cdot 2} = 10\sqrt{3}$); d) Sai ($R = \frac{7}{2\sin 60^\circ} = \frac{7}{\sqrt{3}} \approx 4{,}04 < 5$).",
            ),
            _sa(
                r"Cho $\triangle ABC$ có cạnh $a = 10$ và góc $A = 30^\circ$. Tính bán kính đường tròn ngoại tiếp $R$ của $\triangle ABC$.",
                ["10"],
                10.0,
                r"$R = \dfrac{a}{2\sin A} = \dfrac{10}{2\cdot 0{,}5} = 10$.",
            ),
            _sa(
                r"Từ hai điểm $A$ và $B$ cách nhau $100\text{ m}$ dọc bờ sông, người ta đo được $\widehat{CAB} = 60^\circ$ và $\widehat{CBA} = 75^\circ$ tới một cột mốc $C$ bên kia sông. Tính khoảng cách $AC$ (làm tròn đến hàng đơn vị của mét).",
                ["137"],
                137.0,
                r"$\widehat{C} = 180^\circ - 60^\circ - 75^\circ = 45^\circ \Rightarrow AC = \dfrac{100\sin 75^\circ}{\sin 45^\circ} \approx 136{,}6 \approx 137\text{ m}$.",
                unit="m",
                tolerance=0.5,
            ),
        ],
    },

    # =========================================================================
    # CHUYÊN ĐỀ 7: VECTƠ TRONG MẶT PHẲNG
    # =========================================================================
    {
        "id": "math-10-topic-7",
        "subject_id": "math",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương VII: Vectơ trong mặt phẳng",
        "title": "Chuyên đề 7: Vectơ trong mặt phẳng",
        "summary": "Tổng, hiệu, tích vectơ với một số, quy tắc trung điểm/trọng tâm, tích vô hướng và ứng dụng vật lí.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 70,
        "theory_markdown": r"""### 1. Mục tiêu (Yêu cầu cần đạt)

> **[Mục tiêu]** Sau chuyên đề này, học sinh nắm vững và vận dụng được:
> - Hiểu rõ khái niệm vectơ, độ dài vectơ, hai vectơ cùng phương, cùng hướng, bằng nhau, đối nhau và vectơ-không ($\vec{0}$).
> - Thực hiện thành thạo phép cộng, phép trừ, phép nhân vectơ với một số thực; vận dụng linh hoạt quy tắc ba điểm, quy tắc hình bình hành, quy tắc trung điểm và quy tắc trọng tâm.
> - Phân tích một vectơ theo hai vectơ không cùng phương và chứng minh ba điểm thẳng hàng bằng điều kiện cùng phương $\overrightarrow{AB} = k\overrightarrow{AC}$.
> - Tính thành thạo tích vô hướng của hai vectơ và vận dụng vào bài toán chứng minh vuông góc, tính góc, tổng hợp lực và tính công cơ học.

![Quy tắc hình bình hành, quy tắc ba điểm, trọng tâm và tích vô hướng hai vectơ](/diagrams/math/math-10-topic-7.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** **Vectơ** là một đoạn thẳng có hướng, đặc trưng đồng thời bởi **độ lớn** và **hướng** — có thể tưởng tượng như một mũi tên dịch chuyển tự do tịnh tiến khắp mặt phẳng mà không thay đổi bản chất. Quy tắc ba điểm $\overrightarrow{AB} + \overrightarrow{BC} = \overrightarrow{AC}$ mang trực giác cực kỳ tự nhiên: *đi từ $A$ đến $B$ rồi đi nối tiếp từ $B$ đến $C$ thì tổng độ dời đúng bằng đi thẳng từ $A$ đến $C$!*

> **[Công thức trọng tâm]** Tích vô hướng $\vec{a}\cdot\vec{b} = \lvert\vec{a}\rvert\cdot\lvert\vec{b}\rvert\cdot\cos(\vec{a}, \vec{b})$ luôn trả về một **số thực** (không phải vectơ!), mang bản chất là độ dài hình chiếu có dấu của $\vec{a}$ lên phương $\vec{b}$ nhân với $\lvert\vec{b}\rvert$. Khi hai vectơ tạo góc nhọn thì tích vô hướng dương (hỗ trợ nhau), khi vuông góc thì bằng $0$ (độc lập nhau), khi tạo góc tù thì âm (chống đối nhau). Đặc biệt, bình phương vô hướng $(\vec{a})^2 = \lvert\vec{a}\rvert^2$ là cây cầu thần kỳ biến bài toán tính độ dài vectơ phức tạp về đại số hằng đẳng thức!

**Quy tắc cộng ba điểm, quy tắc hiệu và quy tắc hình bình hành:**
$$\overrightarrow{AB} + \overrightarrow{BC} = \overrightarrow{AC} \qquad;\qquad \overrightarrow{OB} - \overrightarrow{OA} = \overrightarrow{AB} \qquad;\qquad \overrightarrow{AB} + \overrightarrow{AD} = \overrightarrow{AC} \; (\text{hbh } ABCD)$$

**Quy tắc trung điểm $I$ của $AB$ và trọng tâm $G$ của $\triangle ABC$ ($\forall M$):**
$$\overrightarrow{MA} + \overrightarrow{MB} = 2\overrightarrow{MI} \qquad;\qquad \overrightarrow{MA} + \overrightarrow{MB} + \overrightarrow{MC} = 3\overrightarrow{MG}$$

**Định nghĩa tích vô hướng và điều kiện hai vectơ vuông góc:**
$$\vec{a}\cdot\vec{b} = \lvert\vec{a}\rvert\cdot\lvert\vec{b}\rvert\cdot\cos(\vec{a}, \vec{b}) \qquad;\qquad \vec{a} \perp \vec{b} \;\Leftrightarrow\; \vec{a}\cdot\vec{b} = 0$$

**Hằng đẳng thức bình phương vô hướng để tính độ dài tổng/hiệu:**
$$\lvert\vec{a} \pm \vec{b}\rvert^2 = \lvert\vec{a}\rvert^2 + \lvert\vec{b}\rvert^2 \pm 2\vec{a}\cdot\vec{b}$$

| Phép toán / Hệ thức vectơ | Công thức chuẩn | Ý nghĩa & Ứng dụng then chốt |
| :--- | :--- | :--- |
| Nhân vectơ với số thực $k \ne 0$ | $\lvert k\vec{a}\rvert = \lvert k\rvert\cdot\lvert\vec{a}\rvert$ | $k > 0$: cùng hướng $\vec{a}$; $k < 0$: ngược hướng $\vec{a}$ |
| Điều kiện cùng phương ($\vec{b} \ne \vec{0}$) | $\vec{a} \parallel \vec{b} \Leftrightarrow \exists k \in \mathbb{R}:\; \vec{a} = k\vec{b}$ | $A, B, C$ thẳng hàng $\Leftrightarrow \overrightarrow{AB} = k\overrightarrow{AC}$ |
| Phân tích duy nhất (cơ sở $\vec{u}, \vec{v}$) | $\vec{x} = m\vec{u} + n\vec{v}$ ($\vec{u}, \vec{v}$ không cùng phương) | Biểu diễn mọi vectơ trong mặt phẳng qua $2$ cạnh gốc |
| Đặc trưng trung điểm $I$ của $AB$ | $\overrightarrow{IA} + \overrightarrow{IB} = \vec{0}$ | Đổi điểm tự do: $\overrightarrow{MA} + \overrightarrow{MB} = 2\overrightarrow{MI}$ |
| Đặc trưng trọng tâm $G$ của $\triangle ABC$ | $\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} = \vec{0}$ | $\overrightarrow{AG} = \dfrac{1}{3}(\overrightarrow{AB} + \overrightarrow{AC}) = \dfrac{2}{3}\overrightarrow{AM}$ |
| Công thức góc giữa hai vectơ khác $\vec{0}$ | $\cos(\vec{a}, \vec{b}) = \dfrac{\vec{a}\cdot\vec{b}}{\lvert\vec{a}\rvert\cdot\lvert\vec{b}\rvert}$ | Luôn thỏa $0^\circ \le (\vec{a}, \vec{b}) \le 180^\circ$ |

### 3. Bẫy thường gặp, Mẹo giải nhanh & Ứng dụng thực tế

> **[Bẫy & Sai lầm thường gặp]**
> - **Bẫy 1 (Đọc nhầm góc giữa hai vectơ chưa chung gốc):** Trong tam giác đều $ABC$, góc $(\overrightarrow{AB}, \overrightarrow{BC})$ bằng **$120^\circ$**, KHÔNG phải $60^\circ$! Vì $\overrightarrow{AB}$ kết thúc tại $B$ còn $\overrightarrow{BC}$ xuất phát từ $B$; phải tịnh tiến $\overrightarrow{AB}$ sao cho chung gốc $B$ mới thấy góc ngoài $120^\circ$.
> - **Bẫy 2 (Ngược chiều quy tắc hiệu):** $\overrightarrow{OA} - \overrightarrow{OB} = \overrightarrow{BA}$ chứ không phải $\overrightarrow{AB}$! **Phản chứng nhanh:** kiểm tra ngược $\overrightarrow{OB} + \overrightarrow{BA} = \overrightarrow{OA}$ (đúng!), còn $\overrightarrow{OB} + \overrightarrow{AB}$ không nối đuôi được!
> - **Bẫy 3 (Viết sai kết quả tích vô hướng là vectơ hoặc nhầm $\vec{0}$ với số $0$):** $\vec{a}\cdot\vec{b} = 0$ (số thực $0$), còn $\overrightarrow{IA} + \overrightarrow{IB} = \vec{0}$ (vectơ-không). Ngoài ra, $\vec{a}\cdot\vec{b} = \vec{a}\cdot\vec{c}$ với $\vec{a} \ne \vec{0}$ **KHÔNG** suy ra $\vec{b} = \vec{c}$ (chỉ suy ra $\vec{a} \perp (\vec{b} - \vec{c})$)!
> - **Bẫy 4 (Cộng trực tiếp độ dài thay vì cộng vectơ):** $\lvert\overrightarrow{AB} + \overrightarrow{AC}\rvert \ne AB + AC$ (chỉ bằng nhau khi cùng hướng!). Muốn tính $\lvert\vec{u} + \vec{v}\rvert$, hãy dùng hình bình hành hoặc bình phương vô hướng!

> **[Mẹo giải nhanh]**
> - **Câu thần chú "Cộng nối đuôi – Trừ chung gốc (Sau trừ Trước)":** Chèn điểm $O$ vào $\overrightarrow{AB}$ theo phép cộng là $\overrightarrow{AO} + \overrightarrow{OB}$, theo phép trừ là $\overrightarrow{OB} - \overrightarrow{OA}$ (lấy điểm **sau** trừ điểm **trước**!).
> - **Chiến thuật "Khử góc chưa chung gốc bằng đổi dấu":** Gặp $\overrightarrow{AB}\cdot\overrightarrow{BC}$, đổi ngay $\overrightarrow{AB} = -\overrightarrow{BA}$ để thành $-\overrightarrow{BA}\cdot\overrightarrow{BC}$ — lập tức chung gốc $B$, góc là ngay góc trong $\widehat{B}$ của tam giác, không bao giờ sai $60^\circ$ vs $120^\circ$!
> - **Kiểm chứng cực nhanh bằng tọa độ hóa:** Với bài toán hình vuông, hình chữ nhật, tam giác vuông, đặt hệ trục $Oxy$ thử tọa độ các đỉnh trong $15$ giây để đối chiếu đáp số tích vô hướng và độ dài $100\%$ chắc chắn!

> **[Ứng dụng thực tế]** Vectơ là ngôn ngữ tự nhiên của **Cơ học và Vật lí**: mọi đại lượng có hướng như vận tốc, gia tốc, lực kéo, điện trường đều cộng theo quy tắc hình bình hành (ví dụ tính vận tốc thực của máy bay khi bay ngược/chéo hướng gió, tổng hợp lực căng dây cáp cầu treo). Tích vô hướng cho trực tiếp công cơ học $A = \vec{F}\cdot\vec{d} = F\cdot d\cdot\cos\alpha$; trong **Đồ họa máy tính 3D & Trí tuệ nhân tạo**, tích vô hướng tính góc chiếu sáng bề mặt (Lambert shading) và độ tương đồng ngữ nghĩa (cosine similarity) giữa hai vector văn bản!

### 4. Phân dạng toán & Phương pháp giải

#### Dạng 1: Biến đổi, rút gọn và chứng minh đẳng thức vectơ
- **Nhận diện:** Chứng minh $\overrightarrow{AB} + \overrightarrow{CD} = \overrightarrow{AD} + \overrightarrow{CB}$, hoặc rút gọn tổng/hiệu nhiều vectơ.
- **Các bước giải:** **Bước 1:** Xác định biến đổi từ vế phức tạp sang vế đơn giản (hoặc xét hiệu $\text{VT} - \text{VP} = \vec{0}$) → **Bước 2:** Chèn điểm trung gian thích hợp theo quy tắc ba điểm/hiệu, ưu tiên nhóm các cặp đầu–đuôi nối tiếp hoặc trung điểm/trọng tâm → **Bước 3:** Rút gọn cặp vectơ đối nhau ($\overrightarrow{XY} + \overrightarrow{YX} = \vec{0}$) đến khi khớp vế còn lại.
- **Lưu ý quan trọng:** Với hình bình hành $ABCD$, luôn tận dụng $\overrightarrow{AB} = \overrightarrow{DC}$ và $\overrightarrow{AD} = \overrightarrow{BC}$ để dịch chuyển vectơ về cùng điểm gốc.

#### Dạng 2: Phân tích vectơ theo hai vectơ cơ sở & Chứng minh ba điểm thẳng hàng
- **Nhận diện:** Cho điểm chia đoạn theo tỉ lệ ($AN = \dfrac{2}{3}AC$, trung điểm, đối xứng), yêu cầu biểu diễn vectơ qua $\overrightarrow{AB}, \overrightarrow{AC}$ và chứng minh $M, N, P$ thẳng hàng.
- **Các bước giải:** **Bước 1:** Chọn hai cạnh gốc không cùng phương làm cơ sở (thường là $\overrightarrow{AB}, \overrightarrow{AC}$) → **Bước 2:** Biểu diễn tất cả các điểm liên quan qua gốc $A$: $\overrightarrow{AM}, \overrightarrow{AN}, \overrightarrow{AP}$ theo $\overrightarrow{AB}, \overrightarrow{AC}$ → **Bước 3:** Tính $\overrightarrow{MN} = \overrightarrow{AN} - \overrightarrow{AM}$ và $\overrightarrow{MP} = \overrightarrow{AP} - \overrightarrow{AM}$ → **Bước 4:** So sánh tỉ số hệ số để chỉ ra $\overrightarrow{MP} = k\overrightarrow{MN}$, suy ra $M, N, P$ thẳng hàng.
- **Lưu ý quan trọng:** Hai cặp hệ số $(x_1; y_1)$ và $(x_2; y_2)$ tỉ lệ khi và chỉ khi $x_1 y_2 = x_2 y_1$.

#### Dạng 3: Tính tích vô hướng, độ dài tổ hợp vectơ và chứng minh vuông góc
- **Nhận diện:** Tính $\overrightarrow{AB}\cdot\overrightarrow{AC}$, $\lvert m\vec{a} + n\vec{b}\rvert$, góc giữa hai đường thẳng hoặc chứng minh $AM \perp BD$.
- **Các bước giải:** **Bước 1:** Nếu đã chung gốc và rõ góc $\to$ dùng trực tiếp định nghĩa $\lvert\vec{a}\rvert\lvert\vec{b}\rvert\cos(\vec{a}, \vec{b})$ → **Bước 2:** Nếu hai vectơ chéo nhau hoặc phức tạp $\to$ phân tích cả hai theo cặp vectơ cơ sở đã biết độ dài và tích vô hướng (đặc biệt là cặp vuông góc!) → **Bước 3:** Khai triển phân phối như nhân đa thức; để tính độ dài tổ hợp, tính bình phương vô hướng trước rồi khai căn.
- **Lưu ý quan trọng:** Muốn chứng minh hai đoạn thẳng vuông góc, chỉ cần chỉ ra tích vô hướng hai vectơ chỉ phương của chúng bằng $0$.

#### Dạng 4: Ứng dụng Vật lí (Tổng hợp lực, vận tốc và công cơ học)
- **Nhận diện:** Hai hay nhiều lực đồng quy tác dụng lên vật ở trạng thái cân bằng hoặc chuyển động; tính công sinh bởi lực kéo.
- **Các bước giải:** **Bước 1:** Vẽ sơ đồ các vectơ lực chung điểm đặt và xác định chính xác góc $\alpha$ giữa các vectơ → **Bước 2:** Dùng $\lvert\vec{F}_1 + \vec{F}_2\rvert = \sqrt{F_1^2 + F_2^2 + 2F_1F_2\cos\alpha}$ để tìm độ lớn hợp lực → **Bước 3:** Tính công cơ học bằng $A = \vec{F}\cdot\vec{d} = F\cdot d\cdot\cos\varphi$ (đơn vị Jun: $\text{J} = \text{N}\cdot\text{m}$).
- **Lưu ý quan trọng:** Vật đứng yên cân bằng dưới tác dụng của $3$ lực khi và chỉ khi $\vec{F}_1 + \vec{F}_2 + \vec{F}_3 = \vec{0} \Leftrightarrow \vec{F}_3 = -(\vec{F}_1 + \vec{F}_2)$.

> **[Ví dụ minh họa]** **Đề bài:** Cho hai vectơ $\vec{a}$ và $\vec{b}$ có độ dài $\lvert\vec{a}\rvert = 3$, $\lvert\vec{b}\rvert = 5$ và góc $(\vec{a}, \vec{b}) = 60^\circ$. Tính độ dài của vectơ $\vec{u} = 2\vec{a} - \vec{b}$.
> - **Bước 1 (Tính tích vô hướng $\vec{a}\cdot\vec{b}$):** $\vec{a}\cdot\vec{b} = \lvert\vec{a}\rvert\cdot\lvert\vec{b}\rvert\cdot\cos 60^\circ = 3 \cdot 5 \cdot \dfrac{1}{2} = \dfrac{15}{2}$.
> - **Bước 2 (Tính bình phương vô hướng $\lvert 2\vec{a} - \vec{b}\rvert^2$):** $\lvert 2\vec{a} - \vec{b}\rvert^2 = (2\vec{a} - \vec{b})^2 = 4\lvert\vec{a}\rvert^2 - 4\vec{a}\cdot\vec{b} + \lvert\vec{b}\rvert^2 = 4(9) - 4\cdot\dfrac{15}{2} + 25 = 36 - 30 + 25 = 31$.
> - **Bước 3 (Khai căn & Kết luận):** Suy ra $\lvert 2\vec{a} - \vec{b}\rvert = \sqrt{31}$. (Kiểm tra nhanh bất đẳng thức tam giác: $\lvert 2\cdot 3 - 5\rvert = 1 < \sqrt{31} \approx 5{,}57 < 2\cdot 3 + 5 = 11$, hoàn toàn hợp lí!).""",
        "exercises": [
            {
                "source_label": "Ví dụ 1 · Tích vô hướng",
                "prompt_markdown": r"Cho hình vuông $ABCD$ cạnh $a = 4$. Tính tích vô hướng $\overrightarrow{AB}\cdot\overrightarrow{AC}$.",
                "hint_markdown": r"Có thể kiểm tra nhanh bằng cách phân tích $\overrightarrow{AC} = \overrightarrow{AB} + \overrightarrow{AD}$, suy ra $\overrightarrow{AB}\cdot\overrightarrow{AC} = AB^2 + \overrightarrow{AB}\cdot\overrightarrow{AD} = 16 + 0 = 16$.",
                "solution_markdown": r"""Hai vectơ $\overrightarrow{AB}$ và $\overrightarrow{AC}$ đã chung gốc $A$. Ta có $|\overrightarrow{AB}| = 4$, đường chéo $|\overrightarrow{AC}| = 4\sqrt{2}$ và góc $(\overrightarrow{AB}, \overrightarrow{AC}) = 45^\circ$.
Do đó $\overrightarrow{AB}\cdot\overrightarrow{AC} = 4 \cdot 4\sqrt{2} \cdot \cos 45^\circ = 16\sqrt{2} \cdot \dfrac{\sqrt{2}}{2} = 16$.""",
            },
            {
                "source_label": "Ví dụ 2 · Phân tích vectơ & Chứng minh ba điểm thẳng hàng",
                "prompt_markdown": r"Cho $\triangle ABC$. Gọi $M$ là trung điểm $AB$, $N$ là điểm trên cạnh $AC$ sao cho $AN = \dfrac{2}{3}AC$, và $P$ là điểm đối xứng của $B$ qua $C$. Hãy biểu diễn $\overrightarrow{MN}$ và $\overrightarrow{MP}$ theo hai vectơ $\overrightarrow{AB}, \overrightarrow{AC}$, từ đó chứng minh ba điểm $M, N, P$ thẳng hàng.",
                "hint_markdown": r"Đưa mọi vectơ về chung gốc $A$ bằng quy tắc hiệu: $\overrightarrow{MN} = \overrightarrow{AN} - \overrightarrow{AM}$ và $\overrightarrow{MP} = \overrightarrow{AP} - \overrightarrow{AM}$.",
                "solution_markdown": r"""**Bước 1: Biểu diễn các vectơ gốc $A$ theo $\overrightarrow{AB}, \overrightarrow{AC}$.**
- Vì $M$ là trung điểm $AB$: $\overrightarrow{AM} = \dfrac{1}{2}\overrightarrow{AB}$.
- Vì $N$ thuộc cạnh $AC$ với $AN = \dfrac{2}{3}AC$: $\overrightarrow{AN} = \dfrac{2}{3}\overrightarrow{AC}$.
- Vì $C$ là trung điểm $BP$: $\overrightarrow{AB} + \overrightarrow{AP} = 2\overrightarrow{AC} \Rightarrow \overrightarrow{AP} = -\overrightarrow{AB} + 2\overrightarrow{AC}$.

**Bước 2: Tính $\overrightarrow{MN}$ và $\overrightarrow{MP}$.**
- $\overrightarrow{MN} = \overrightarrow{AN} - \overrightarrow{AM} = -\dfrac{1}{2}\overrightarrow{AB} + \dfrac{2}{3}\overrightarrow{AC}$.
- $\overrightarrow{MP} = \overrightarrow{AP} - \overrightarrow{AM} = \left(-\overrightarrow{AB} + 2\overrightarrow{AC}\right) - \dfrac{1}{2}\overrightarrow{AB} = -\dfrac{3}{2}\overrightarrow{AB} + 2\overrightarrow{AC}$.

**Bước 3: Kết luận ba điểm thẳng hàng.**
Nhận thấy $\overrightarrow{MP} = 3\left(-\dfrac{1}{2}\overrightarrow{AB} + \dfrac{2}{3}\overrightarrow{AC}\right) = 3\overrightarrow{MN}$.
Vì hai vectơ $\overrightarrow{MP}$ và $\overrightarrow{MN}$ cùng phương và có chung điểm đầu $M$, nên ba điểm $M, N, P$ thẳng hàng.""",
            },
            {
                "source_label": "Ví dụ 3 · Phân tích tích vô hướng trên hình chữ nhật",
                "prompt_markdown": r"Cho hình chữ nhật $ABCD$ có $AB = 4$, $AD = 3$. Gọi $M$ là trung điểm cạnh $CD$. Tính tích vô hướng $\overrightarrow{AM}\cdot\overrightarrow{BD}$ và côsin góc giữa hai vectơ $\overrightarrow{AM}$ và $\overrightarrow{BD}$.",
                "hint_markdown": r"Phân tích cả $\overrightarrow{AM}$ và $\overrightarrow{BD}$ theo hai cạnh vuông góc $\overrightarrow{AB}$ và $\overrightarrow{AD}$ để tận dụng $\overrightarrow{AB}\cdot\overrightarrow{AD} = 0$.",
                "solution_markdown": r"""**Bước 1: Phân tích hai vectơ theo cơ sở vuông góc $\overrightarrow{AB}, \overrightarrow{AD}$.**
Vì $ABCD$ là hình chữ nhật nên $\overrightarrow{AB}\cdot\overrightarrow{AD} = 0$, $\lvert\overrightarrow{AB}\rvert = 4$ và $\lvert\overrightarrow{AD}\rvert = 3$.
- $\overrightarrow{AM} = \overrightarrow{AD} + \overrightarrow{DM} = \overrightarrow{AD} + \dfrac{1}{2}\overrightarrow{AB}$.
- $\overrightarrow{BD} = \overrightarrow{AD} - \overrightarrow{AB}$.

**Bước 2: Tính tích vô hướng $\overrightarrow{AM}\cdot\overrightarrow{BD}$.**
$$\overrightarrow{AM}\cdot\overrightarrow{BD} = \left(\dfrac{1}{2}\overrightarrow{AB} + \overrightarrow{AD}\right)\cdot\left(-\overrightarrow{AB} + \overrightarrow{AD}\right) = -\dfrac{1}{2}AB^2 + AD^2 = -\dfrac{1}{2}\cdot 16 + 9 = 1.$$

**Bước 3: Tính côsin góc giữa hai vectơ.**
Ta có $AM = \sqrt{AD^2 + DM^2} = \sqrt{3^2 + 2^2} = \sqrt{13}$ và $BD = \sqrt{AB^2 + AD^2} = 5$.
Suy ra $\cos(\overrightarrow{AM}, \overrightarrow{BD}) = \dfrac{\overrightarrow{AM}\cdot\overrightarrow{BD}}{AM\cdot BD} = \dfrac{1}{5\sqrt{13}} = \dfrac{\sqrt{13}}{65}$.""",
            },
            {
                "source_label": "Ví dụ 4 · Ứng dụng Vật lí (Tổng hợp lực & Công cơ học)",
                "prompt_markdown": r"Một thùng hàng chịu tác dụng đồng thời của hai lực kéo $\vec{F}_1$ và $\vec{F}_2$ đồng quy, có độ lớn lần lượt là $F_1 = 30\text{ N}$, $F_2 = 50\text{ N}$ và hợp với nhau một góc $60^\circ$. Tính độ lớn hợp lực $\vec{F} = \vec{F}_1 + \vec{F}_2$ và công do hợp lực $\vec{F}$ thực hiện khi kéo thùng dịch chuyển một đoạn $d = 10\text{ m}$ theo phương hợp với $\vec{F}$ một góc $60^\circ$.",
                "hint_markdown": r"Dùng bình phương vô hướng $F^2 = \lvert\vec{F}_1 + \vec{F}_2\rvert^2 = F_1^2 + F_2^2 + 2F_1F_2\cos 60^\circ$ rồi áp dụng công thức công cơ học $A = F\cdot d\cdot\cos\varphi$.",
                "solution_markdown": r"""**Bước 1: Tính độ lớn của hợp lực $\vec{F} = \vec{F}_1 + \vec{F}_2$.**
Áp dụng hằng đẳng thức bình phương vô hướng:
$$F^2 = \lvert\vec{F}_1 + \vec{F}_2\rvert^2 = F_1^2 + F_2^2 + 2F_1F_2\cos 60^\circ = 30^2 + 50^2 + 2\cdot 30\cdot 50\cdot\dfrac{1}{2} = 900 + 2500 + 1500 = 4900.$$
Suy ra độ lớn hợp lực là $F = \sqrt{4900} = 70\text{ N}$.

**Bước 2: Tính công do hợp lực thực hiện.**
Công cơ học là tích vô hướng của lực và vectơ độ dời:
$$A = \vec{F}\cdot\vec{d} = F\cdot d\cdot\cos 60^\circ = 70 \cdot 10 \cdot \dfrac{1}{2} = 350\text{ J}.$$""",
            },
        ],
        "quiz": [
            _mc(
                r"Với ba điểm $A, B, C$ bất kỳ, tổng $\overrightarrow{AB} + \overrightarrow{BC}$ bằng:",
                [r"$\overrightarrow{CA}$", r"$\overrightarrow{AC}$", r"$\overrightarrow{BA}$", r"$\vec{0}$"],
                1,
                r"Theo quy tắc ba điểm: $\overrightarrow{AB} + \overrightarrow{BC} = \overrightarrow{AC}$.",
            ),
            _mc(
                r"Nếu $I$ là trung điểm đoạn thẳng $MN$ thì với mọi điểm $O$ ta có:",
                [
                    r"$\overrightarrow{OM} + \overrightarrow{ON} = \overrightarrow{OI}$",
                    r"$\overrightarrow{OM} + \overrightarrow{ON} = 2\overrightarrow{OI}$",
                    r"$\overrightarrow{OM} - \overrightarrow{ON} = 2\overrightarrow{OI}$",
                    r"$\overrightarrow{IM} = \overrightarrow{IN}$",
                ],
                1,
                r"Theo quy tắc trung điểm: $\overrightarrow{OM} + \overrightarrow{ON} = 2\overrightarrow{OI}$.",
            ),
            _mc(
                r"Cho hai vectơ khác vectơ-không thỏa mãn $\vec{u}\cdot\vec{v} = 0$. Khẳng định nào đúng?",
                [r"$\vec{u}$ cùng hướng $\vec{v}$", r"$\vec{u}$ ngược hướng $\vec{v}$", r"$\vec{u} \perp \vec{v}$", r"$|\vec{u}| = |\vec{v}|$"],
                2,
                r"Tích vô hướng bằng $0$ khi và chỉ khi hai vectơ vuông góc.",
            ),
            _mc(
                r"Cho $\triangle ABC$ vuông tại $A$ có $AB = 3, AC = 4$. Độ dài của vectơ $\overrightarrow{AB} + \overrightarrow{AC}$ là:",
                [r"$7$", r"$5$", r"$1$", r"$\sqrt{7}$"],
                1,
                r"$\overrightarrow{AB} + \overrightarrow{AC}$ là đường chéo hình chữ nhật cạnh $3$ và $4$, độ dài $\sqrt{3^2 + 4^2} = 5$.",
            ),
            _tf(
                r"Cho tam giác đều $ABC$ cạnh bằng $6$, gọi $M$ là trung điểm $BC$. Xét các khẳng định:",
                [
                    r"$|\overrightarrow{AB} - \overrightarrow{AC}| = 6$.",
                    r"$\overrightarrow{AM} \perp \overrightarrow{BC}$.",
                    r"Góc giữa hai vectơ $\overrightarrow{AB}$ và $\overrightarrow{BC}$ bằng $60^\circ$.",
                    r"Tích vô hướng $\overrightarrow{AB}\cdot\overrightarrow{AC}$ bằng $18$.",
                ],
                [True, True, False, True],
                r"a) Đúng ($|\overrightarrow{CB}| = 6$); b) Đúng; c) Sai (bằng $120^\circ$); d) Đúng ($6\cdot 6\cos 60^\circ = 18$).",
            ),
            _sa(
                r"Cho tam giác đều $ABC$ cạnh bằng $6$. Tính tích vô hướng $\overrightarrow{AB}\cdot\overrightarrow{BC}$.",
                ["-18"],
                -18.0,
                r"Góc giữa $\overrightarrow{AB}$ và $\overrightarrow{BC}$ là $120^\circ \Rightarrow 6\cdot 6\cdot\cos 120^\circ = -18$.",
            ),
            _sa(
                r"Hai lực đồng quy $\vec{F}_1$ và $\vec{F}_2$ vuông góc với nhau có độ lớn lần lượt là $30\text{ N}$ và $40\text{ N}$. Tính độ lớn hợp lực (theo đơn vị $\text{N}$).",
                ["50"],
                50.0,
                r"$F = \sqrt{30^2 + 40^2} = 50\text{ N}$.",
                unit="N",
            ),
        ],
    },

    # =========================================================================
    # CHUYÊN ĐỀ 8: PHƯƠNG PHÁP TỌA ĐỘ TRONG MẶT PHẲNG
    # =========================================================================
    {
        "id": "math-10-topic-8",
        "subject_id": "math",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương VIII: Phương pháp tọa độ trong mặt phẳng",
        "title": "Chuyên đề 8: Phương pháp tọa độ trong mặt phẳng",
        "summary": "Biểu thức tọa độ vectơ, phương trình đường thẳng, khoảng cách, đường tròn và ba đường conic chính tắc.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 80,
        "theory_markdown": r"""### 1. Mục tiêu (Yêu cầu cần đạt)

> **[Mục tiêu]** Sau chuyên đề này, học sinh nắm vững và vận dụng được:
> - Sử dụng biểu thức tọa độ để tính nhanh tọa độ vectơ, trung điểm, trọng tâm, độ dài, khoảng cách giữa hai điểm, tích vô hướng và góc giữa hai vectơ.
> - Lập thành thạo phương trình tổng quát và phương trình tham số của đường thẳng; chuyển đổi linh hoạt giữa VTPT và VTCP; xét vị trí tương đối, tính góc và khoảng cách từ điểm đến đường thẳng.
> - Nhận dạng phương trình đường tròn, lập phương trình đường tròn và viết phương trình tiếp tuyến của đường tròn tại một điểm hoặc đi qua một điểm cho trước.
> - Nhận biết phương trình chính tắc và xác định tiêu điểm, tiêu cự, đỉnh, độ dài trục của ba đường conic: Elip, Hypebol và Parabol.

![Đường thẳng với VTPT n và VTCP u, khoảng cách d(M, d) và tiếp tuyến đường tròn trên Oxy](/diagrams/math/math-10-topic-8.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** **Phương pháp tọa độ (Descartes)** gán cho mỗi điểm trên mặt phẳng một địa chỉ $(x; y)$ duy nhất, biến toàn bộ hình học phẳng thành phép tính đại số chuẩn xác. Tại sao phương trình tổng quát $ax + by + c = 0$ lại có **vectơ pháp tuyến (VTPT)** là $\vec{n} = (a; b)$? Bởi vì với điểm cố định $M_0(x_0; y_0) \in d$, phương trình $a(x - x_0) + b(y - y_0) = 0$ thực chất chính là điều kiện vuông góc $\vec{n}\cdot\overrightarrow{M_0 M} = 0$: đường thẳng $d$ là tập hợp mọi điểm $M$ sao cho $\overrightarrow{M_0 M}$ vuông góc với $\vec{n}$!

> **[Công thức trọng tâm]** Khi làm việc với ba đường conic chính tắc, hãy nhớ bản chất hình học để không bao giờ nhầm công thức $c^2$: trên **Elip**, tổng khoảng cách tới hai tiêu điểm không đổi ($MF_1 + MF_2 = 2a > 2c$) nên bán trục lớn $a$ lớn hơn tiêu cự nửa $c$, dẫn tới $c^2 = a^2 - b^2$; còn trên **Hypebol**, hiệu khoảng cách không đổi ($\lvert MF_1 - MF_2\rvert = 2a < 2c$) nên $c > a$, dẫn tới $c^2 = a^2 + b^2$!

**Phương trình tổng quát và tham số của đường thẳng qua $M_0(x_0; y_0)$:**
$$a(x - x_0) + b(y - y_0) = 0 \qquad;\qquad d: x = x_0 + u_1 t,\; y = y_0 + u_2 t \quad (t \in \mathbb{R})$$

**Khoảng cách từ điểm $M(x_0; y_0)$ đến đường thẳng $d: ax + by + c = 0$:**
$$d(M, d) = \dfrac{\lvert ax_0 + by_0 + c\rvert}{\sqrt{a^2 + b^2}}$$

**Góc giữa hai đường thẳng $d_1, d_2$ có VTPT $\vec{n}_1 = (a_1; b_1), \vec{n}_2 = (a_2; b_2)$:**
$$\cos(d_1, d_2) = \dfrac{\lvert a_1 a_2 + b_1 b_2\rvert}{\sqrt{a_1^2 + b_1^2}\cdot\sqrt{a_2^2 + b_2^2}} \qquad \left(0^\circ \le (d_1, d_2) \le 90^\circ\right)$$

**Phương trình đường tròn tâm $I(a; b)$, bán kính $R$:**
$$(x - a)^2 + (y - b)^2 = R^2 \qquad\Leftrightarrow\qquad x^2 + y^2 - 2ax - 2by + c = 0 \quad \left(R = \sqrt{a^2 + b^2 - c}\right)$$

| Đối tượng hình học | Công thức tọa độ chuẩn | Lưu ý & Điều kiện áp dụng |
| :--- | :--- | :--- |
| Tọa độ vectơ & điểm | $\overrightarrow{AB} = (x_B - x_A; y_B - y_A)$; $I_{AB} = \left(\dfrac{x_A+x_B}{2}; \dfrac{y_A+y_B}{2}\right)$ | Trọng tâm $G = \left(\dfrac{x_A+x_B+x_C}{3}; \dfrac{y_A+y_B+y_C}{3}\right)$ |
| Tích vô hướng & Độ dài | $\vec{u}\cdot\vec{v} = x_1x_2 + y_1y_2$; $\lvert\vec{u}\rvert = \sqrt{x_1^2 + y_1^2}$ | $\vec{u} \perp \vec{v} \Leftrightarrow x_1x_2 + y_1y_2 = 0$; cùng phương $\Leftrightarrow x_1y_2 = x_2y_1$ |
| Chuyển đổi VTPT $\leftrightarrow$ VTCP | VTPT $\vec{n} = (a; b) \leftrightarrow$ VTCP $\vec{u} = (-b; a)$ hoặc $(b; -a)$ | Luôn kiểm tra $\vec{n}\cdot\vec{u} = 0$ |
| Vị trí tương đối $d_1, d_2$ | Cắt: $a_1b_2 \ne a_2b_1$; Song song: $\dfrac{a_1}{a_2} = \dfrac{b_1}{b_2} \ne \dfrac{c_1}{c_2}$ | Vuông góc $\Leftrightarrow a_1a_2 + b_1b_2 = 0$ |
| Elip $(E)$ chính tắc | $\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} = 1$ ($a > b > 0$) | $c = \sqrt{a^2 - b^2}$; tiêu điểm $F_{1,2}(\pm c; 0)$; trục lớn $2a$, nhỏ $2b$ |
| Hypebol $(H)$ chính tắc | $\dfrac{x^2}{a^2} - \dfrac{y^2}{b^2} = 1$ ($a, b > 0$) | $c = \sqrt{a^2 + b^2}$; tiêu điểm $F_{1,2}(\pm c; 0)$; trục thực $2a$, ảo $2b$ |
| Parabol $(P)$ chính tắc | $y^2 = 2px$ ($p > 0$) | Tiêu điểm $F\left(\dfrac{p}{2}; 0\right)$; đường chuẩn $\Delta: x = -\dfrac{p}{2}$ |

### 3. Bẫy thường gặp, Mẹo giải nhanh & Ứng dụng thực tế

> **[Bẫy & Sai lầm thường gặp]**
> - **Bẫy 1 (Nhầm lẫn VTPT $\vec{n}$ và VTCP $\vec{u}$):** Đường thẳng $d: 2x - 5y + 7 = 0$ có VTPT $\vec{n} = (2; -5)$, còn VTCP là $\vec{u} = (5; 2)$ (đảo vị trí và đổi dấu **đúng một** tọa độ!). Rất nhiều bạn đọc nhầm hệ số $(2; -5)$ thành VTCP.
> - **Bẫy 2 (Đọc sai tâm đường tròn dạng khai triển & quên điều kiện tồn tại):** Với $x^2 + y^2 - 4x + 6y - 12 = 0$, phải chia hệ số $x, y$ cho **$-2$** để ra tâm $I(2; -3)$ (không phải $(-4; 6)$ hay $(-2; 3)$!). Ngoài ra, phương trình chỉ là đường tròn khi $a^2 + b^2 - c > 0$ và hệ số $x^2, y^2$ bằng nhau (không có số hạng $xy$).
> - **Bẫy 3 (Quên trị tuyệt đối khi tính góc giữa hai đường thẳng):** Góc giữa hai **vectơ** có thể tù (không có trị tuyệt đối), nhưng góc giữa hai **đường thẳng** luôn nhọn hoặc vuông ($0^\circ \le \varphi \le 90^\circ$) nên **bắt buộc** có $\lvert a_1 a_2 + b_1 b_2\rvert$ ở tử!
> - **Bẫy 4 (Nhầm $p$ với $2p$ trong Parabol và $c^2$ giữa Elip/Hypebol):** Trong $y^2 = 12x$, ta có $2p = 12 \Rightarrow p = 6 \Rightarrow$ tiêu điểm $F\left(\dfrac{p}{2}; 0\right) = (3; 0)$, rất hay đọc nhầm thành $(6; 0)$ hoặc $(12; 0)$!

> **[Mẹo giải nhanh]**
> - **Quy tắc "Song song giữ nguyên – Vuông góc đảo & đổi 1 dấu":** Đường thẳng song song với $ax + by + c = 0$ có dạng $ax + by + m = 0$; đường thẳng vuông góc với nó có dạng $bx - ay + m = 0$. Chỉ cần thay điểm đi qua để tìm $m$ trong $5$ giây!
> - **Phương trình đoạn chắn siêu tốc:** Đường thẳng cắt $Ox$ tại $A(a; 0)$ và $Oy$ tại $B(0; b)$ ($ab \ne 0$) có phương trình ngay là $\dfrac{x}{a} + \dfrac{y}{b} = 1$.
> - **Công thức phân đôi viết tiếp tuyến đường tròn tại $M_0(x_0; y_0) \in (C)$:** Thay $(x - a)^2 \to (x_0 - a)(x - a)$ và $(y - b)^2 \to (y_0 - b)(y - b)$ — ra thẳng phương trình tiếp tuyến không cần tính trung gian!

> **[Ứng dụng thực tế]** Hệ tọa độ phẳng và phương trình đường thẳng/đường tròn là nền móng của **bản đồ GPS, radar kiểm soát không lưu và cánh tay robot công nghiệp** (tính khoảng cách an toàn $d(M, d)$ tránh va chạm quỹ đạo, tìm vùng phủ sóng hình tròn của trạm thu phát BTS). Ba đường conic xuất hiện khắp nơi trong kỹ thuật: chảo vệ tinh **parabol** hội tụ sóng vào tiêu điểm, gương **elip** trong máy tán sỏi thận ngoài cơ thể, và hệ thống định vị vô tuyến **hypebol** (LORAN).

### 4. Phân dạng toán & Phương pháp giải

#### Dạng 1: Tọa độ vectơ, điểm đặc biệt & Giải toán hình học bằng tọa độ
- **Nhận diện:** Cho tọa độ các đỉnh $A, B, C$ của tam giác/tứ giác, yêu cầu tìm đỉnh thứ $4$ hình bình hành, trực tâm, tâm đường tròn ngoại tiếp, chân đường cao hoặc tính góc.
- **Các bước giải:** **Bước 1:** Gọi tọa độ điểm cần tìm là $M(x; y)$ → **Bước 2:** Chuyển điều kiện hình học sang phương trình tọa độ (hbh $ABCD \Leftrightarrow \overrightarrow{AB} = \overrightarrow{DC}$; trực tâm $H \Leftrightarrow \overrightarrow{AH}\cdot\overrightarrow{BC} = 0$ và $\overrightarrow{BH}\cdot\overrightarrow{AC} = 0$) → **Bước 3:** Giải hệ phương trình bậc nhất $2$ ẩn tìm $(x; y)$.
- **Lưu ý quan trọng:** Diện tích $\triangle ABC$ từ $\overrightarrow{AB} = (x_1; y_1)$ và $\overrightarrow{AC} = (x_2; y_2)$ tính siêu nhanh bằng $S = \dfrac{1}{2}\lvert x_1 y_2 - x_2 y_1\rvert$.

#### Dạng 2: Lập phương trình đường thẳng, vị trí tương đối, góc & khoảng cách
- **Nhận diện:** Viết phương trình tổng quát/tham số đường thẳng qua $2$ điểm, song song/vuông góc đường cho trước, tính $d(M, d)$ và góc $(d_1, d_2)$.
- **Các bước giải:** **Bước 1:** Xác định $1$ điểm đi qua $M_0(x_0; y_0)$ và $1$ VTPT $\vec{n}$ (hoặc VTCP $\vec{u}$ rồi đổi sang $\vec{n}$) → **Bước 2:** Lập phương trình $a(x - x_0) + b(y - y_0) = 0$ và rút gọn tối giản → **Bước 3:** Kiểm tra ngược tọa độ điểm đi qua; dùng trực tiếp công thức $d(M, d)$ và $\cos(d_1, d_2)$.
- **Lưu ý quan trọng:** Khoảng cách giữa hai đường thẳng song song $d_1, d_2$ bằng khoảng cách từ $1$ điểm bất kỳ trên $d_1$ đến $d_2$.

#### Dạng 3: Phương trình đường tròn & Tiếp tuyến của đường tròn
- **Nhận diện:** Lập phương trình đường tròn biết tâm & bán kính, biết đường kính $AB$, tâm tiếp xúc đường thẳng $\Delta$, đi qua $3$ điểm $A, B, C$; viết tiếp tuyến tại $M_0$ hoặc qua điểm ngoài.
- **Các bước giải:** **Bước 1:** Tìm tâm $I(a; b)$ và bán kính $R$ (nếu tiếp xúc $\Delta$ thì $R = d(I, \Delta)$; nếu đường kính $AB$ thì $I$ là trung điểm $AB$, $R = \dfrac{AB}{2}$) → **Bước 2:** Viết $(x - a)^2 + (y - b)^2 = R^2$ → **Bước 3:** Tiếp tuyến tại $M_0 \in (C)$ đi qua $M_0$ và nhận $\overrightarrow{IM_0}$ làm VTPT; tiếp tuyến qua $P$ ngoài $(C)$ lập điều kiện $d(I, d) = R$.
- **Lưu ý quan trọng:** Nếu $P$ nằm ngoài $(C)$ thì luôn có **đúng $2$ tiếp tuyến**; nếu giải phương trình hệ số góc chỉ ra $1$ giá trị $k$ thì tiếp tuyến thứ $2$ là đường thẳng đứng $x = x_P$!

#### Dạng 4: Đọc và lập phương trình chính tắc ba đường Conic
- **Nhận diện:** Cho phương trình Elip, Hypebol, Parabol (có thể chưa chia vế phải về $1$), yêu cầu tìm $a, b, c, p$, tiêu điểm, tiêu cự, đỉnh, độ dài trục.
- **Các bước giải:** **Bước 1:** Chia hai vế để đưa vế phải về $1$ (với Elip, Hypebol) hoặc cô lập $y^2 = 2px$ (với Parabol) → **Bước 2:** Đọc $a^2, b^2$ rồi tính $c = \sqrt{a^2 - b^2}$ (Elip) hoặc $c = \sqrt{a^2 + b^2}$ (Hypebol); với Parabol lấy $p = \dfrac{\text{hệ số } x}{2}$ → **Bước 3:** Liệt kê chính xác tọa độ tiêu điểm và độ dài các trục (nhớ nhân $2$: tiêu cự $2c$, trục lớn $2a$).
- **Lưu ý quan trọng:** Với bài toán lập phương trình Elip đi qua điểm $M(x_0; y_0)$, thay trực tiếp vào $\dfrac{x_0^2}{a^2} + \dfrac{y_0^2}{b^2} = 1$ kết hợp $a^2 - b^2 = c^2$.

> **[Ví dụ minh họa]** **Đề bài:** Viết phương trình đường tròn $(C)$ có tâm $I(1; -2)$ và tiếp xúc với đường thẳng $\Delta: 3x - 4y + 4 = 0$.
> - **Bước 1 (Tìm bán kính từ điều kiện tiếp xúc):** Vì $(C)$ tiếp xúc với $\Delta$ nên bán kính $R$ đúng bằng khoảng cách từ tâm $I(1; -2)$ đến $\Delta$: $R = d(I, \Delta) = \dfrac{\lvert 3(1) - 4(-2) + 4\rvert}{\sqrt{3^2 + (-4)^2}} = \dfrac{\lvert 3 + 8 + 4\rvert}{5} = \dfrac{15}{5} = 3$.
> - **Bước 2 (Viết phương trình đường tròn):** Với tâm $I(1; -2)$ và $R = 3$, phương trình chính tắc là $(x - 1)^2 + (y + 2)^2 = 9$.
> - **Bước 3 (Khai triển & Kiểm tra):** Dạng khai triển tương đương là $x^2 + y^2 - 2x + 4y - 4 = 0$ (kiểm tra nhanh: $\sqrt{a^2 + b^2 - c} = \sqrt{1 + 4 - (-4)} = 3$, hoàn toàn chính xác!).""",
        "exercises": [
            {
                "source_label": "Ví dụ 1 · Đường thẳng và khoảng cách",
                "prompt_markdown": r"Lập phương trình tổng quát đường thẳng $d$ đi qua $A(1; 2)$ và có vectơ pháp tuyến $\vec{n} = (3; -4)$. Tính khoảng cách từ $M(4; 1)$ đến $d$.",
                "hint_markdown": r"Luôn kiểm tra lại điểm $A(1; 2)$ vào phương trình $3(1) - 4(2) + 5 = 0$ trước khi tính khoảng cách.",
                "solution_markdown": r"""Phương trình tổng quát của $d$: $3(x - 1) - 4(y - 2) = 0 \Leftrightarrow 3x - 4y + 5 = 0$.
Khoảng cách từ $M(4; 1)$ đến $d$: $d(M, d) = \dfrac{|3\cdot 4 - 4\cdot 1 + 5|}{\sqrt{3^2 + (-4)^2}} = \dfrac{|13|}{5} = 2{,}6$.""",
            },
            {
                "source_label": "Ví dụ 2 · Giao điểm & Góc giữa hai đường thẳng",
                "prompt_markdown": r"Cho hai đường thẳng $d_1: x - 2y + 3 = 0$ và $d_2: 3x - y - 1 = 0$. Tìm tọa độ giao điểm $M$ và tính số đo góc giữa $d_1$ và $d_2$.",
                "hint_markdown": r"Đọc ngay hai vectơ pháp tuyến $\vec{n}_1 = (1; -2)$ và $\vec{n}_2 = (3; -1)$, nhớ lấy trị tuyệt đối tích vô hướng ở tử công thức $\cos(d_1, d_2)$.",
                "solution_markdown": r"""**Bước 1: Tìm tọa độ giao điểm $M$ của $d_1$ và $d_2$.**
Tọa độ $M(x; y)$ là nghiệm của hệ: $x - 2y = -3$ và $3x - y = 1$.
Từ phương trình đầu rút $x = 2y - 3$, thay vào phương trình hai:
$$3(2y - 3) - y = 1 \Leftrightarrow 5y = 10 \Leftrightarrow y = 2 \Rightarrow x = 2(2) - 3 = 1.$$
Vậy hai đường thẳng cắt nhau tại $M(1; 2)$.

**Bước 2: Tính góc giữa $d_1$ và $d_2$.**
Các vectơ pháp tuyến là $\vec{n}_1 = (1; -2)$ và $\vec{n}_2 = (3; -1)$. Ta có:
$$\cos(d_1, d_2) = \dfrac{\lvert 1\cdot 3 + (-2)\cdot(-1)\rvert}{\sqrt{1^2 + (-2)^2}\cdot\sqrt{3^2 + (-1)^2}} = \dfrac{5}{\sqrt{5}\cdot\sqrt{10}} = \dfrac{5}{5\sqrt{2}} = \dfrac{\sqrt{2}}{2}.$$
Vậy số đo góc giữa $d_1$ và $d_2$ là $45^\circ$.""",
            },
            {
                "source_label": "Ví dụ 3 · Phương trình tiếp tuyến tại một điểm thuộc đường tròn",
                "prompt_markdown": r"Cho đường tròn $(C): (x - 1)^2 + (y + 2)^2 = 25$ và điểm $M(4; 2)$. Chứng minh $M$ thuộc $(C)$ và viết phương trình tiếp tuyến $d$ của $(C)$ tại $M$.",
                "hint_markdown": r"Tiếp tuyến tại tiếp điểm $M \in (C)$ luôn vuông góc với bán kính $IM$, nên nhận ngay vectơ $\overrightarrow{IM}$ làm vectơ pháp tuyến.",
                "solution_markdown": r"""**Bước 1: Kiểm tra $M \in (C)$ và xác định tâm, bán kính.**
Đường tròn $(C)$ có tâm $I(1; -2)$ và bán kính $R = 5$.
Thay tọa độ $M(4; 2)$ vào vế trái của $(C)$:
$$(4 - 1)^2 + (2 + 2)^2 = 3^2 + 4^2 = 9 + 16 = 25.$$
Vậy điểm $M(4; 2)$ nằm trên đường tròn $(C)$.

**Bước 2: Lập phương trình tiếp tuyến $d$ tại $M$.**
Tiếp tuyến $d$ đi qua $M(4; 2)$ và nhận $\overrightarrow{IM} = (4 - 1; 2 - (-2)) = (3; 4)$ làm vectơ pháp tuyến:
$$3(x - 4) + 4(y - 2) = 0 \Leftrightarrow 3x + 4y - 20 = 0.$$
*(Kiểm tra ngược: $d(I, d) = \dfrac{\lvert 3(1) + 4(-2) - 20\rvert}{5} = \dfrac{25}{5} = 5 = R$, chính xác.)*""",
            },
            {
                "source_label": "Ví dụ 4 · Phân biệt yếu tố chính tắc của Hypebol và Elip",
                "prompt_markdown": r"Cho hypebol $(H): \dfrac{x^2}{16} - \dfrac{y^2}{9} = 1$ và elip $(E): 9x^2 + 25y^2 = 225$. Tìm tọa độ các tiêu điểm, tiêu cự và độ dài hai trục của $(H)$ và $(E)$.",
                "hint_markdown": r"Đưa $(E)$ về vế phải bằng $1$ trước, và chú ý sự khác biệt cốt lõi: $c^2 = a^2 + b^2$ đối với Hypebol, còn $c^2 = a^2 - b^2$ đối với Elip.",
                "solution_markdown": r"""**Bước 1: Xác định các yếu tố của hypebol $(H): \dfrac{x^2}{16} - \dfrac{y^2}{9} = 1$.**
- $a^2 = 16 \Rightarrow a = 4 \Rightarrow$ độ dài trục thực $2a = 8$.
- $b^2 = 9 \Rightarrow b = 3 \Rightarrow$ độ dài trục ảo $2b = 6$.
- $c = \sqrt{a^2 + b^2} = \sqrt{16 + 9} = 5 \Rightarrow$ hai tiêu điểm $F_1(-5; 0), F_2(5; 0)$ và tiêu cự $2c = 10$.

**Bước 2: Đưa elip $(E)$ về dạng chính tắc và đọc các yếu tố.**
Chia hai vế của $9x^2 + 25y^2 = 225$ cho $225$ ta được $\dfrac{x^2}{25} + \dfrac{y^2}{9} = 1$.
- $a^2 = 25 \Rightarrow a = 5 \Rightarrow$ độ dài trục lớn $2a = 10$.
- $b^2 = 9 \Rightarrow b = 3 \Rightarrow$ độ dài trục nhỏ $2b = 6$.
- $c = \sqrt{a^2 - b^2} = \sqrt{25 - 9} = 4 \Rightarrow$ hai tiêu điểm $F_1(-4; 0), F_2(4; 0)$ và tiêu cự $2c = 8$.""",
            },
        ],
        "quiz": [
            _mc(
                r"Cho $\vec{u} = (2; -1)$ và $\vec{v} = (3; 6)$. Tích vô hướng $\vec{u}\cdot\vec{v}$ bằng:",
                [r"$0$", r"$12$", r"$-12$", r"$6$"],
                0,
                r"$\vec{u}\cdot\vec{v} = 2\cdot 3 + (-1)\cdot 6 = 0$.",
            ),
            _mc(
                r"Một vectơ pháp tuyến của đường thẳng $d: 2x - 5y + 7 = 0$ là:",
                [r"$(5; 2)$", r"$(2; -5)$", r"$(2; 5)$", r"$(-5; 2)$"],
                1,
                r"Đọc trực tiếp hệ số của $x, y$: $\vec{n} = (2; -5)$.",
            ),
            _mc(
                r"Đường tròn $(x - 2)^2 + (y + 3)^2 = 25$ có tâm $I$ và bán kính $R$ là:",
                [r"$I(2; -3), R = 5$", r"$I(-2; 3), R = 5$", r"$I(2; -3), R = 25$", r"$I(-2; 3), R = 25$"],
                0,
                r"Tâm $I(2; -3)$ và bán kính $R = \sqrt{25} = 5$.",
            ),
            _mc(
                r"Tiêu điểm của parabol $y^2 = 12x$ là:",
                [r"$F(6; 0)$", r"$F(3; 0)$", r"$F(12; 0)$", r"$F(0; 3)$"],
                1,
                r"$2p = 12 \Rightarrow p = 6 \Rightarrow \dfrac{p}{2} = 3$, nên tiêu điểm $F(3; 0)$.",
            ),
            _tf(
                r"Cho đường tròn $(C): x^2 + y^2 - 4x + 6y - 12 = 0$ và điểm $A(5; 1)$. Xét tính đúng sai:",
                [
                    r"Tâm của đường tròn $(C)$ là $I(2; -3)$.",
                    r"Bán kính của đường tròn $(C)$ là $R = 5$.",
                    r"Điểm $A(5; 1)$ nằm trên đường tròn $(C)$.",
                    r"Tiếp tuyến của $(C)$ tại $A$ có phương trình $3x + 4y - 19 = 0$.",
                ],
                [True, True, True, True],
                r"a) Đúng; b) Đúng ($\sqrt{4 + 9 + 12} = 5$); c) Đúng ($IA = \sqrt{9 + 16} = 5$); d) Đúng (VTPT $\overrightarrow{IA} = (3; 4) \Rightarrow 3(x-5)+4(y-1)=0$).",
            ),
            _sa(
                r"Tính khoảng cách từ gốc tọa độ $O(0; 0)$ đến đường thẳng $d: 6x - 8y + 30 = 0$.",
                ["3"],
                3.0,
                r"$d(O, d) = \dfrac{|30|}{\sqrt{36 + 64}} = \dfrac{30}{10} = 3$.",
            ),
            _sa(
                r"Cho elip $(E): \dfrac{x^2}{25} + \dfrac{y^2}{16} = 1$. Tính tiêu cự của elip $(E)$.",
                ["6"],
                6.0,
                r"$c = \sqrt{25 - 16} = 3 \Rightarrow$ tiêu cự $2c = 6$.",
            ),
        ],
    },

    # =========================================================================
    # CHUYÊN ĐỀ 9: THỐNG KÊ VỚI MẪU SỐ LIỆU KHÔNG GHÉP NHÓM
    # =========================================================================
    {
        "id": "math-10-topic-9",
        "subject_id": "math",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương IX: Thống kê (Mẫu số liệu không ghép nhóm)",
        "title": "Chuyên đề 9: Thống kê với mẫu số liệu không ghép nhóm",
        "summary": "Số gần đúng, sai số, số trung bình, trung vị, tứ phân vị, mốt, phương sai, độ lệch chuẩn và phát hiện ngoại lệ.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 90,
        "theory_markdown": r"""### 1. Mục tiêu (Yêu cầu cần đạt)

> **[Mục tiêu]** Sau chuyên đề này, học sinh nắm vững và vận dụng được:
> - Hiểu khái niệm số gần đúng, sai số tuyệt đối, sai số tương đối và quy tròn chính xác số gần đúng theo độ chính xác $d$ cho trước.
> - Tính toán và giải thích ý nghĩa thực tế của các số đặc trưng đo xu thế trung tâm: số trung bình ($\bar{x}$), trung vị ($M_e = Q_2$), tứ phân vị ($Q_1, Q_2, Q_3$) và mốt ($M_o$).
> - Tính và so sánh mức độ phân tán, độ ổn định của các mẫu số liệu thông qua khoảng biến thiên ($R$), khoảng tứ phân vị ($\Delta_Q$), phương sai ($s^2$) và độ lệch chuẩn ($s$).
> - Phát hiện giá trị bất thường (ngoại lệ — outlier) bằng quy tắc khoảng tứ phân vị và lựa chọn số đặc trưng đại diện phù hợp.

![Biểu đồ hộp Boxplot minh họa trung vị Q2, tứ phân vị Q1, Q3 và ngưỡng phát hiện ngoại lệ](/diagrams/math/math-10-topic-9.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** **Các số đặc trưng đo xu thế trung tâm** trả lời câu hỏi *"Dữ liệu tập trung quanh giá trị nào?"*. Tại sao có số trung bình $\bar{x}$ rồi ta vẫn cần **trung vị $M_e$**? Hãy tưởng tượng thu nhập tháng của $5$ người là $8, 9, 10, 11$ và $200$ triệu đồng: số trung bình bị kéo vọt lên $47{,}6$ triệu (lệch hẳn khỏi $4$ người còn lại!), trong khi trung vị vẫn điềm tĩnh giữ ở $10$ triệu! Trung vị chống chịu cực tốt trước các giá trị cực đoan.

> **[Công thức trọng tâm]** **Các số đặc trưng đo mức độ phân tán** trả lời câu hỏi *"Dữ liệu đồng đều hay tản mác?"*. Tại sao phương sai $s^2 = \dfrac{1}{n}\sum (x_i - \bar{x})^2$ phải **bình phương** độ lệch thay vì cộng trực tiếp $\sum (x_i - \bar{x})$? Bởi vì tổng độ lệch có dấu quanh $\bar{x}$ luôn triệt tiêu đúng bằng **$0$**! Bình phương giúp mọi sai lệch đều mang dấu dương và phạt nặng các điểm lệch xa trung bình; sau đó lấy căn bậc hai thành **độ lệch chuẩn $s = \sqrt{s^2}$** để đưa về đúng đơn vị đo ban đầu của dữ liệu (mét, giây, điểm...).

**Sai số tuyệt đối $\Delta_a$ và sai số tương đối $\delta_a$ của số gần đúng $a$:**
$$\Delta_a = \lvert \bar{a} - a\rvert \le d \qquad;\qquad \delta_a = \dfrac{\Delta_a}{\lvert a\rvert} \le \dfrac{d}{\lvert a\rvert}$$

**Số trung bình cộng, Khoảng biến thiên và Khoảng tứ phân vị:**
$$\bar{x} = \dfrac{x_1 + x_2 + \dots + x_n}{n} \qquad;\qquad R = x_{\max} - x_{\min} \qquad;\qquad \Delta_Q = Q_3 - Q_1$$

**Phương sai ($s^2$) và Độ lệch chuẩn ($s$) của mẫu số liệu:**
$$s^2 = \dfrac{1}{n}\sum_{i=1}^{n}(x_i - \bar{x})^2 = \dfrac{1}{n}\sum_{i=1}^{n} x_i^2 - \bar{x}^2 \qquad;\qquad s = \sqrt{s^2}$$

**Tiêu chuẩn phát hiện giá trị bất thường (Ngoại lệ — Outlier):**
$$x < Q_1 - 1{,}5\Delta_Q \qquad \text{hoặc} \qquad x > Q_3 + 1{,}5\Delta_Q$$

| Nhóm đặc trưng | Đại lượng & Cách xác định | Ý nghĩa thực tế & Ưu / Nhược điểm |
| :--- | :--- | :--- |
| Xu thế trung tâm | Số trung bình $\bar{x} = \dfrac{1}{n}\sum n_i x_i$ | Dùng toàn bộ dữ liệu nhưng **nhạy cảm với ngoại lệ** |
| Xu thế trung tâm | Trung vị $M_e = Q_2$ (sắp mẫu không giảm) | $n$ lẻ: số chính giữa; $n$ chẵn: trung bình $2$ số giữa; **ổn định trước ngoại lệ** |
| Xu thế trung tâm | Tứ phân vị $Q_1, Q_2, Q_3$ | Chia mẫu thành $4$ phần đều nhau ($25\%$ mỗi phần) |
| Xu thế trung tâm | Mốt $M_o$ | Giá trị có **tần số lớn nhất** (một mẫu có thể có nhiều mốt hoặc không dùng cho dữ liệu rời nhau) |
| Mức độ phân tán | Khoảng biến thiên $R = x_{\max} - x_{\min}$ | Dễ tính nhưng chỉ phụ thuộc $2$ đầu mút, dễ bị méo bởi ngoại lệ |
| Mức độ phân tán | Khoảng tứ phân vị $\Delta_Q = Q_3 - Q_1$ | Đo độ trải rộng của **$50\%$ dữ liệu lõi** ở giữa; dùng lập hàng rào tìm ngoại lệ |
| Mức độ phân tán | Phương sai $s^2$ & Độ lệch chuẩn $s = \sqrt{s^2}$ | $s$ càng nhỏ thì mẫu càng tập trung, ổn định và đồng đều |

### 3. Bẫy thường gặp, Mẹo giải nhanh & Ứng dụng thực tế

> **[Bẫy & Sai lầm thường gặp]**
> - **Bẫy 1 (Quên sắp xếp mẫu theo thứ tự không giảm trước khi tìm $Q_1, Q_2, Q_3$):** Với mẫu $\{5; 8; 6; 9; 7\}$, nếu lấy ngay số thứ ba là $6$ sẽ **sai hoàn toàn**; phải sắp lại thành $\{5; 6; 7; 8; 9\}$ mới đọc được $Q_2 = 7$!
> - **Bẫy 2 (Lấy nhầm phần tử chính giữa vào hai nửa khi $n$ lẻ):** Với $n = 7$ số $\{3; 5; 7; 8; 10; 12; 15\}$, sau khi lấy $Q_2 = 8$, phải **loại bỏ số $8$** để còn nửa dưới $\{3; 5; 7\}$ ($Q_1 = 5$) và nửa trên $\{10; 12; 15\}$ ($Q_3 = 12$). Chỉ khi $n$ chẵn mới chia đôi nguyên mẫu thành hai nửa bằng nhau!
> - **Bẫy 3 (Quy tròn nhầm hàng theo độ chính xác $d$):** Khi độ chính xác $d = 0{,}05$ (chữ số khác $0$ đầu tiên ở hàng phần trăm), quy tắc chuẩn là làm tròn đến **hàng lớn hơn liền kề** (hàng phần mười): $12{,}468 \to 12{,}5$, KHÔNG phải $12{,}47$!
> - **Bẫy 4 (Nhầm phương sai $s^2$ với độ lệch chuẩn $s$ hoặc nhầm kí hiệu máy tính):** Trên máy tính CASIO, phương sai mẫu SGK Toán 10 là **$\sigma^2 x$** (chia cho $n$), còn độ lệch chuẩn là **$\sigma x$** (không dùng $s^2 x$ chia cho $n - 1$ của thống kê suy diễn!).

> **[Mẹo giải nhanh]**
> - **Bấm máy CASIO fx-580VN X tính trọn bộ trong 10 giây:** Nhấn `MENU → 6 (Thống kê) → 1 (1-Biến)`, nhập bảng giá trị (bật cột Tần số `SHIFT MENU → ↓ → 3 → 1` nếu có bảng tần số), rồi nhấn `OPTN → 2 (Tính 1-Biến)` — màn hình hiển thị đồng loạt $\bar{x}$, $\sigma^2 x$ (phương sai), $\sigma x$ (độ lệch chuẩn), $\min x$, $Q_1$, $\text{Med}$ ($Q_2$), $Q_3$, $\max x$!
> - **Công thức khai triển tính nhẩm phương sai cực gọn:** Khi $\bar{x}$ là số lẻ hoặc phân số, dùng $s^2 = \dfrac{1}{n}\sum x_i^2 - \bar{x}^2$ nhanh và đỡ sai dấu hơn tính từng hiệu $(x_i - \bar{x})^2$.
> - **Kiểm tra nhanh ngoại lệ:** Nếu tất cả các giá trị trong mẫu đã nằm gọn trong $[Q_1 - 1{,}5\Delta_Q;\; Q_3 + 1{,}5\Delta_Q]$ thì chỉ cần kiểm tra đúng $x_{\min}$ và $x_{\max}$ là đủ kết luận không có ngoại lệ!

> **[Ứng dụng thực tế]** Thống kê mô tả là công cụ cốt lõi trong **kiểm soát chất lượng sản xuất** (so sánh độ lệch chuẩn kích thước linh kiện giữa hai dây chuyền — dây chuyền nào có $s$ nhỏ hơn cho sản phẩm đồng đều hơn), **phân tích rủi ro tài chính** (độ lệch chuẩn lợi suất cổ phiếu chính là thước đo độ biến động rủi ro), và **khoa học dữ liệu / y sinh** (phát hiện ngoại lệ giúp lọc bỏ lỗi cảm biến hoặc cảnh báo sớm chỉ số xét nghiệm bất thường).

### 4. Phân dạng toán & Phương pháp giải

#### Dạng 1: Đánh giá sai số & Quy tròn số gần đúng
- **Nhận diện:** Cho số gần đúng $a$ với độ chính xác $d$ (viết $\bar{a} = a \pm d$), yêu cầu tìm số quy tròn hoặc ước lượng sai số tương đối.
- **Các bước giải:** **Bước 1:** Xác định hàng của chữ số khác $0$ đầu tiên tính từ trái sang phải của $d$ → **Bước 2:** Quy tròn $a$ đến **hàng lớn hơn liền kề** (nếu $d$ ở hàng phần trăm thì tròn đến hàng phần mười; nếu $d$ ở hàng chục thì tròn đến hàng trăm) → **Bước 3:** Tính sai số tương đối $\delta_a \le \dfrac{d}{\lvert a\rvert}$ và đổi sang phần trăm nếu đề yêu cầu.
- **Lưu ý quan trọng:** Giữa hai phép đo có độ dài khác nhau, phép đo nào có **sai số tương đối $\delta_a$ nhỏ hơn** thì có chất lượng chính xác hơn!

#### Dạng 2: Tìm các số đặc trưng đo xu thế trung tâm ($\bar{x}, M_e, Q_1, Q_2, Q_3, M_o$)
- **Nhận diện:** Cho dãy số liệu thô hoặc bảng phân bố tần số, yêu cầu tính $\bar{x}, M_e, Q_1, Q_3, M_o$.
- **Các bước giải:** **Bước 1:** Sắp xếp toàn bộ $n$ số liệu theo thứ tự **không giảm** $x_1 \le x_2 \le \dots \le x_n$ → **Bước 2:** Tính $\bar{x} = \dfrac{1}{n}\sum x_i$; tìm mốt $M_o$ (giá trị xuất hiện nhiều nhất) → **Bước 3:** Xác định $Q_2$ (trung vị toàn mẫu), chia đúng hai nửa dưới/trên (nhớ bỏ phần tử giữa nếu $n$ lẻ!) rồi tìm trung vị của từng nửa để ra $Q_1$ và $Q_3$.
- **Lưu ý quan trọng:** Một mẫu số liệu có thể có **nhiều mốt** nếu nhiều giá trị cùng đạt tần số lớn nhất bằng nhau.

#### Dạng 3: Tính phương sai, độ lệch chuẩn & So sánh độ ổn định hai mẫu
- **Nhận diện:** Cho $1$ hoặc $2$ mẫu số liệu (thường có trung bình xấp xỉ hoặc bằng nhau), yêu cầu tính $s^2, s$ và kết luận mẫu nào ổn định hơn.
- **Các bước giải:** **Bước 1:** Tính số trung bình $\bar{x}$ của từng mẫu → **Bước 2:** Tính $s^2 = \dfrac{1}{n}\sum (x_i - \bar{x})^2$ (hoặc $\dfrac{1}{n}\sum n_i (x_i - \bar{x})^2$) và lấy căn bậc hai ra $s = \sqrt{s^2}$ → **Bước 3:** So sánh: mẫu nào có $s$ (tương đương $s^2$) **nhỏ hơn** thì mức độ phân tán ít hơn, dữ liệu ổn định và đồng đều hơn.
- **Lưu ý quan trọng:** Nếu cộng thêm cùng một hằng số $c$ vào mọi giá trị của mẫu thì $\bar{x}$ tăng thêm $c$, còn $R, \Delta_Q, s^2, s$ **không thay đổi**!

#### Dạng 4: Phát hiện giá trị bất thường (ngoại lệ) & Chọn đại diện tối ưu
- **Nhận diện:** Đề hỏi giá trị nào là bất thường trong mẫu, hoặc hỏi nên chọn $\bar{x}$ hay $M_e$ làm đại diện.
- **Các bước giải:** **Bước 1:** Sắp mẫu không giảm và tìm $Q_1, Q_3 \Rightarrow \Delta_Q = Q_3 - Q_1$ → **Bước 2:** Tính hai ngưỡng rào $L = Q_1 - 1{,}5\Delta_Q$ và $U = Q_3 + 1{,}5\Delta_Q$ → **Bước 3:** Mọi giá trị $x < L$ hoặc $x > U$ đều là giá trị bất thường; nếu mẫu có ngoại lệ rõ rệt, ưu tiên dùng **trung vị $M_e$** và **$\Delta_Q$** thay cho $\bar{x}$ và $R$.
- **Lưu ý quan trọng:** Khi $x = U$ hoặc $x = L$ (bằng đúng ngưỡng), giá trị đó **chưa** bị coi là ngoại lệ (điều kiện là dấu $>$ hoặc $<$ ngặt).

> **[Ví dụ minh họa]** **Đề bài:** Cho mẫu số liệu đã sắp xếp gồm $9$ giá trị: $12;\; 14;\; 15;\; 16;\; 17;\; 18;\; 19;\; 20;\; 35$. Tìm các tứ phân vị $Q_1, Q_2, Q_3$ và kiểm tra mẫu có giá trị bất thường hay không.
> - **Bước 1 (Tìm $Q_2, Q_1, Q_3$):** Vì $n = 9$ (lẻ), trung vị là số hạng thứ $5$: $Q_2 = 17$. Bỏ số $17$ ra, nửa dưới $\{12; 14; 15; 16\}$ có $Q_1 = \dfrac{14 + 15}{2} = 14{,}5$; nửa trên $\{18; 19; 20; 35\}$ có $Q_3 = \dfrac{19 + 20}{2} = 19{,}5$.
> - **Bước 2 (Tính khoảng tứ phân vị và ngưỡng ngoại lệ):** Ta có $\Delta_Q = 19{,}5 - 14{,}5 = 5$. Ngưỡng dưới: $Q_1 - 1{,}5\Delta_Q = 14{,}5 - 7{,}5 = 7$; ngưỡng trên: $Q_3 + 1{,}5\Delta_Q = 19{,}5 + 7{,}5 = 27$.
> - **Bước 3 (Kết luận):** Giá trị nhỏ nhất $12 > 7$ (bình thường), còn giá trị lớn nhất $35 > 27$ nên **$35$ là giá trị bất thường duy nhất** của mẫu số liệu.""",
        "exercises": [
            {
                "source_label": "Ví dụ 1 · Phân tích mẫu số liệu",
                "prompt_markdown": r"Thời gian hoàn thành một bài kiểm tra nhanh (đơn vị: phút) của $6$ học sinh là: $4; 6; 7; 7; 8; 10$. Tính số trung bình, tứ phân vị, khoảng tứ phân vị và phương sai của mẫu số liệu.",
                "hint_markdown": r"Với $n = 6$ (chẵn), khi chia hai nửa để tìm $Q_1, Q_3$ ta lấy $3$ số đầu và $3$ số cuối; nếu $n$ lẻ thì bỏ số ở chính giữa ra trước khi chia hai nửa.",
                "solution_markdown": r"""Mẫu đã sắp xếp tăng dần ($n = 6$).
- Số trung bình: $\bar{x} = \dfrac{4 + 6 + 7 + 7 + 8 + 10}{6} = \dfrac{42}{6} = 7$ (phút).
- Trung vị $Q_2 = \dfrac{7 + 7}{2} = 7$. Nửa dưới $\{4; 6; 7\} \Rightarrow Q_1 = 6$. Nửa trên $\{7; 8; 10\} \Rightarrow Q_3 = 8$.
- Khoảng tứ phân vị: $\Delta_Q = Q_3 - Q_1 = 8 - 6 = 2$.
- Phương sai: $s^2 = \dfrac{(4-7)^2 + (6-7)^2 + 0 + 0 + (8-7)^2 + (10-7)^2}{6} = \dfrac{9 + 1 + 1 + 9}{6} = \dfrac{20}{6} = \dfrac{10}{3} \approx 3{,}33$.""",
            },
            {
                "source_label": "Ví dụ 2 · Số gần đúng, quy tròn và sai số tương đối",
                "prompt_markdown": r"""Thực hiện các yêu cầu sau về số gần đúng:
a) Biết chiều dài một cây cầu là $\bar{a} = 1\,248{,}37\text{ m} \pm 0{,}25\text{ m}$. Hãy tìm số quy tròn của $a = 1\,248{,}37$ và đánh giá sai số tương đối (theo phần trăm, làm tròn đến hàng phần nghìn).
b) Biết dân số một thị trấn là $\bar{b} = 32\,476 \pm 50$ (người). Hãy tìm số quy tròn của $b = 32\,476$.""",
                "hint_markdown": r"Xác định hàng của chữ số khác $0$ đầu tiên từ trái sang phải trong độ chính xác $d$, rồi làm tròn số gần đúng đến hàng lớn hơn liền trước một bậc.",
                "solution_markdown": r"""**Câu a:**
- Độ chính xác $d = 0{,}25$ có chữ số khác $0$ đầu tiên là $2$ ở **hàng phần mười**. Do đó ta quy tròn $a = 1\,248{,}37$ đến **hàng đơn vị**, thu được số quy tròn là $1\,248\text{ m}$.
- Sai số tương đối thỏa mãn:
$$\delta_a \le \dfrac{d}{\lvert a\rvert} = \dfrac{0{,}25}{1\,248{,}37} \approx 0{,}0002003 \approx 0{,}020\%.$$

**Câu b:**
- Độ chính xác $d = 50$ có chữ số khác $0$ đầu tiên là $5$ ở **hàng chục**. Do đó ta quy tròn $b = 32\,476$ đến **hàng trăm**, thu được số quy tròn là $32\,500$ người.""",
            },
            {
                "source_label": "Ví dụ 3 · So sánh độ ổn định bằng phương sai & độ lệch chuẩn",
                "prompt_markdown": r"Điểm bắn $5$ phát của hai xạ thủ A và B lần lượt là: Xạ thủ A: $7;\; 8;\; 8;\; 8;\; 9$; Xạ thủ B: $6;\; 7;\; 8;\; 9;\; 10$. Tính điểm trung bình, phương sai và độ lệch chuẩn của mỗi xạ thủ. Xạ thủ nào bắn ổn định hơn?",
                "hint_markdown": r"Khi hai mẫu có cùng số trung bình $\bar{x}$, mẫu nào có độ lệch chuẩn $s$ nhỏ hơn thì thành tích ổn định và đồng đều hơn.",
                "solution_markdown": r"""**Bước 1: Tính số trung bình của hai xạ thủ.**
- $\bar{x}_A = \dfrac{7 + 8 + 8 + 8 + 9}{5} = 8$ (điểm).
- $\bar{x}_B = \dfrac{6 + 7 + 8 + 9 + 10}{5} = 8$ (điểm).

**Bước 2: Tính phương sai và độ lệch chuẩn.**
- Xạ thủ A: $s_A^2 = \dfrac{(7-8)^2 + 3(8-8)^2 + (9-8)^2}{5} = \dfrac{2}{5} = 0{,}4 \Rightarrow s_A = \sqrt{0{,}4} \approx 0{,}63$.
- Xạ thủ B: $s_B^2 = \dfrac{(6-8)^2 + (7-8)^2 + (8-8)^2 + (9-8)^2 + (10-8)^2}{5} = \dfrac{4 + 1 + 0 + 1 + 4}{5} = 2 \Rightarrow s_B = \sqrt{2} \approx 1{,}41$.

**Bước 3: Kết luận.**
Cả hai xạ thủ có điểm trung bình bằng nhau ($8$ điểm), nhưng vì $s_A \approx 0{,}63 < s_B \approx 1{,}41$ nên **xạ thủ A bắn ổn định và đồng đều hơn xạ thủ B**.""",
            },
            {
                "source_label": "Ví dụ 4 · Phát hiện ngoại lệ & Chọn số đặc trưng đại diện",
                "prompt_markdown": r"Chiều cao (đơn vị: cm) của $10$ cây non trong một vườn ươm được đo là: $24;\; 26;\; 27;\; 28;\; 28;\; 29;\; 30;\; 31;\; 32;\; 48$. Tính số trung bình, tứ phân vị và tìm giá trị bất thường của mẫu. Nên dùng số trung bình hay trung vị để đại diện cho chiều cao vườn ươm?",
                "hint_markdown": r"So sánh số trung bình $\bar{x}$ và trung vị $Q_2$ sau khi phát hiện ngoại lệ $48$ để thấy rõ tác động kéo lệch của giá trị cực đoan.",
                "solution_markdown": r"""**Bước 1: Tính số trung bình và các tứ phân vị ($n = 10$, mẫu đã sắp xếp tăng dần).**
- Số trung bình: $\bar{x} = \dfrac{24 + 26 + 27 + 28 + 28 + 29 + 30 + 31 + 32 + 48}{10} = \dfrac{303}{10} = 30{,}3\text{ (cm)}$.
- Trung vị: $Q_2 = \dfrac{28 + 29}{2} = 28{,}5\text{ (cm)}$.
- Nửa dưới $\{24; 26; 27; 28; 28\}$ có $Q_1 = 27$; nửa trên $\{29; 30; 31; 32; 48\}$ có $Q_3 = 31$.
- Khoảng tứ phân vị: $\Delta_Q = 31 - 27 = 4$.

**Bước 2: Tìm giá trị bất thường.**
- Ngưỡng dưới: $Q_1 - 1{,}5\Delta_Q = 27 - 6 = 21$.
- Ngưỡng trên: $Q_3 + 1{,}5\Delta_Q = 31 + 6 = 37$.
Vì $48 > 37$ nên **$48\text{ cm}$ là giá trị bất thường** duy nhất của mẫu.

**Bước 3: Chọn số đặc trưng đại diện.**
Vì mẫu có giá trị ngoại lệ rất lớn ($48\text{ cm}$) kéo số trung bình lên $30{,}3\text{ cm}$ (cao hơn tới $7$ trong $10$ cây!), ta nên dùng **trung vị $Q_2 = 28{,}5\text{ cm}$** làm đại diện chính xác hơn.""",
            },
        ],
        "quiz": [
            _mc(
                r"Quy tròn số $12{,}468$ với độ chính xác $d = 0{,}05$ ta được:",
                [r"$12{,}47$", r"$12{,}5$", r"$12{,}4$", r"$12$"],
                1,
                r"Độ chính xác $d = 0{,}05$ ở hàng phần trăm nên làm tròn đến hàng phần mười: $12{,}5$.",
            ),
            _mc(
                r"Cho mẫu số liệu: $5; 8; 6; 9; 7$. Trung vị của mẫu số liệu là:",
                [r"$6$", r"$7$", r"$8$", r"$7{,}5$"],
                1,
                r"Sắp xếp tăng dần: $5, 6, 7, 8, 9 \Rightarrow$ trung vị là $7$.",
            ),
            _mc(
                r"Khoảng biến thiên của mẫu số liệu $11; 15; 19; 12; 24$ là:",
                [r"$13$", r"$12$", r"$11$", r"$24$"],
                0,
                r"$R = 24 - 11 = 13$.",
            ),
            _mc(
                r"Một mẫu số liệu có phương sai $s^2 = 9$. Độ lệch chuẩn của mẫu là:",
                [r"$81$", r"$4{,}5$", r"$3$", r"$9$"],
                2,
                r"$s = \sqrt{s^2} = \sqrt{9} = 3$.",
            ),
            _tf(
                r"Điểm kiểm tra của một tổ gồm $7$ học sinh là: $6; 7; 7; 8; 8; 9; 11$ (giả sử thang điểm có cộng điểm thưởng). Xét tính đúng sai:",
                [
                    r"Mốt của mẫu số liệu chỉ có một giá trị duy nhất là $7$.",
                    r"Trung vị của mẫu là $Q_2 = 8$.",
                    r"Khoảng tứ phân vị là $\Delta_Q = 2$.",
                    r"Giá trị $11$ là giá trị bất thường của mẫu số liệu.",
                ],
                [False, True, True, False],
                r"a) Sai (có hai mốt là $7$ và $8$); b) Đúng; c) Đúng ($Q_1 = 7, Q_3 = 9 \Rightarrow \Delta_Q = 2$); d) Sai ($Q_3 + 1{,}5\Delta_Q = 9 + 3 = 12 > 11$).",
            ),
            _sa(
                r"Tính phương sai của mẫu số liệu: $12; 15; 18; 20; 25$.",
                ["19.6", "19,6"],
                19.6,
                r"$\bar{x} = 18$; $s^2 = \dfrac{36 + 9 + 0 + 4 + 49}{5} = \dfrac{98}{5} = 19{,}6$.",
            ),
            _sa(
                r"Tìm khoảng tứ phân vị $\Delta_Q$ của mẫu số liệu: $3; 5; 7; 8; 10; 12; 15$.",
                ["7"],
                7.0,
                r"$Q_1 = 5, Q_3 = 12 \Rightarrow \Delta_Q = 7$.",
            ),
        ],
    },

    # =========================================================================
    # CHUYÊN ĐỀ 10: XÁC SUẤT CỔ ĐIỂN
    # =========================================================================
    {
        "id": "math-10-topic-10",
        "subject_id": "math",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương X: Xác suất cổ điển",
        "title": "Chuyên đề 10: Xác suất cổ điển",
        "summary": "Không gian mẫu, biến cố, định nghĩa xác suất cổ điển P(A) = n(A)/n(Ω) và phương pháp biến cố đối.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 100,
        "theory_markdown": r"""### 1. Mục tiêu (Yêu cầu cần đạt)

> **[Mục tiêu]** Sau chuyên đề này, học sinh nắm vững và vận dụng được:
> - Mô tả chính xác phép thử ngẫu nhiên, không gian mẫu $\Omega$, biến cố $A$, biến cố chắc chắn ($\Omega$), biến cố không thể ($\varnothing$) và biến cố đối ($\overline{A}$).
> - Tính thành thạo xác suất theo định nghĩa cổ điển $P(A) = \dfrac{n(A)}{n(\Omega)}$ bằng cách kết hợp linh hoạt quy tắc cộng, quy tắc nhân, hoán vị, chỉnh hợp và tổ hợp.
> - Vận dụng thành thạo công thức biến cố đối $P(A) = 1 - P(\overline{A})$ để giải nhanh các bài toán "có ít nhất...", "không toàn bộ...".
> - Sử dụng sơ đồ hình cây, bảng không gian mẫu và nguyên lí bù trừ để giải quyết các bài toán xác suất gắn với trò chơi và kiểm định chất lượng thực tế.

![Không gian mẫu 6×6 khi gieo hai xúc xắc, sơ đồ biến cố A và biến cố đối Ā](/diagrams/math/math-10-topic-10.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** **Phép thử ngẫu nhiên** là thí nghiệm ta không thể đoán chắc kết quả trước khi thực hiện nhưng biết rõ tập hợp tất cả các kết quả có thể xảy ra — gọi là **không gian mẫu $\Omega$**. Mỗi tập con $A \subset \Omega$ là một **biến cố**. Điều kiện sống còn của xác suất cổ điển là mọi kết quả sơ cấp trong $\Omega$ phải **đồng khả năng**: ví dụ khi tung $2$ đồng xu, không gian mẫu đúng gồm $4$ cặp có thứ tự $\{(N;N), (N;S), (S;N), (S;S)\}$, KHÔNG phải $3$ trạng thái $\{\text{2 ngửa}, \text{2 sấp}, \text{1 ngửa 1 sấp}\}$ (vì trạng thái cuối có khả năng gấp đôi!).

> **[Công thức trọng tâm]** Tại sao quy tắc biến cố đối $P(A) = 1 - P(\overline{A})$ lại là "vũ khí tối thượng" trong xác suất? Bởi vì $A$ và $\overline{A} = \Omega \setminus A$ chia đôi không gian mẫu vừa khít không chồng lấn ($n(A) + n(\overline{A}) = n(\Omega)$). Khi biến cố $A$ là *"trong $4$ sản phẩm chọn ra có ít nhất $1$ phế phẩm"* đòi hỏi phải cộng tới $4$ trường hợp ($1, 2, 3, 4$ phế phẩm), thì biến cố đối $\overline{A}$ chỉ là duy nhất $1$ trường hợp: *"cả $4$ sản phẩm đều tốt"*!

**Định nghĩa cổ điển của xác suất (các kết quả đồng khả năng):**
$$P(A) = \dfrac{n(A)}{n(\Omega)} \qquad \left(0 \le P(A) \le 1\right)$$

**Xác suất của biến cố chắc chắn, không thể và quy tắc biến cố đối:**
$$P(\Omega) = 1 \qquad;\qquad P(\varnothing) = 0 \qquad;\qquad P(A) = 1 - P(\overline{A})$$

**Công thức cộng xác suất (tổng quát và trường hợp hai biến cố xung khắc):**
$$P(A \cup B) = P(A) + P(B) - P(A \cap B) \qquad;\qquad A \cap B = \varnothing \Rightarrow P(A \cup B) = P(A) + P(B)$$

| Mô hình phép thử phổ biến | Cách đếm không gian mẫu $n(\Omega)$ | Lưu ý đồng bộ khi đếm $n(A)$ |
| :--- | :--- | :--- |
| Tung $k$ đồng xu cân đối | $n(\Omega) = 2^k$ (có phân biệt thứ tự lần tung) | Đếm $n(A)$ theo dãy có thứ tự độ dài $k$ |
| Gieo $k$ con xúc xắc cân đối | $n(\Omega) = 6^k$ (ví dụ $2$ con: $n(\Omega) = 36$) | $(2; 6)$ và $(6; 2)$ là $2$ kết quả khác nhau; $(4; 4)$ là $1$ |
| Lấy **đồng thời** $k$ vật từ $n$ vật | $n(\Omega) = C_n^k$ (**không** phân biệt thứ tự) | Đếm $n(A)$ bằng tích các tổ hợp $C_{n_1}^{k_1} \cdot C_{n_2}^{k_2}$ |
| Lấy **lần lượt không hoàn lại** $k$ vật | $n(\Omega) = A_n^k$ (**có** phân biệt thứ tự) | Đếm $n(A)$ có thứ tự tương ứng (hoặc đổi cả hai sang tổ hợp) |
| Xếp ngẫu nhiên $n$ đối tượng thành hàng | $n(\Omega) = n!$ (hoán vị toàn bộ $n$ phần tử) | Dùng kỹ thuật buộc nhóm / chèn khe tính $n(A)$ có thứ tự |

### 3. Bẫy thường gặp, Mẹo giải nhanh & Ứng dụng thực tế

> **[Bẫy & Sai lầm thường gặp]**
> - **Bẫy 1 (Đếm $n(\Omega)$ và $n(A)$ lệch chuẩn thứ tự — lỗi sai phổ biến nhất!):** Khi rút đồng thời $2$ bi từ hộp $4$ đỏ và $6$ xanh, nếu tính $n(\Omega) = C_{10}^2 = 45$ (không thứ tự) nhưng tính $n(\text{khác màu})$ lại nhân thêm $2!$ thành $4 \cdot 6 \cdot 2 = 48 > 45$ sẽ cho ra xác suất lớn hơn $1$ (vô lí!). **Nguyên tắc thép:** đã dùng $C$ ở mẫu thì dùng $C$ ở tử; đã dùng $A$/hoán vị ở mẫu thì giữ nguyên thứ tự ở tử!
> - **Bẫy 2 (Phủ định sai biến cố đối của "ít nhất $2$..."):** Đối của *"có ít nhất $1$ bi đỏ"* là *"$0$ bi đỏ"*, nhưng đối của *"có ít nhất $2$ bi đỏ"* phải gồm cả **"$0$ bi đỏ" VÀ "$1$ bi đỏ"** — rất nhiều học sinh quên trường hợp $1$ bi đỏ!
> - **Bẫy 3 (Quên trừ phần giao trong biến cố "A hoặc B"):** Chọn số từ $1$ đến $20$ chia hết cho $3$ **hoặc** $5$: có $6$ số chia hết cho $3$ và $4$ số chia hết cho $5$, nhưng số $15$ nằm trong cả hai nhóm nên số kết quả thuận lợi là $6 + 4 - 1 = 9$ (không phải $10$)!
> - **Bẫy 4 (Coi các vật giống màu là không phân biệt khi tính xác suất):** Trong hộp có $4$ bi đỏ giống hệt nhau và $6$ bi xanh giống hệt nhau, khi tính xác suất vẫn phải **đánh số ngầm phân biệt $10$ viên bi** để đảm bảo $C_{10}^2 = 45$ cặp rút ra là đồng khả năng!

> **[Mẹo giải nhanh]**
> - **Kiểm tra biên tự động $0 \le P(A) \le 1$:** Nếu tính ra kết quả âm hoặc lớn hơn $1$, chắc chắn $100\%$ bạn đã đếm sai thứ tự hoặc đếm trùng ở $n(A)$!
> - **Chiến thuật "Thấy ÍT NHẤT $1$ $\to$ Lật ngay sang BIẾN CỐ ĐỐI":** Cứ đọc thấy cụm từ *"ít nhất một"*, *"không cùng màu"*, *"không toàn bộ"* là nghĩ ngay đến $1 - P(\overline{A})$ — thường rút gọn từ $3$–$5$ trường hợp xuống còn đúng $1$ phép chia!
> - **Mẹo kiểm chứng bằng tổng xác suất bằng $1$:** Chia không gian mẫu thành các trường hợp đầy đủ (VD: $2$ đỏ, $2$ xanh, $1$ đỏ–$1$ xanh) rồi cộng xác suất của chúng lại — nếu tổng đúng bằng $1$ thì mọi phép đếm đều chính xác!

> **[Ứng dụng thực tế]** Xác suất cổ điển là nền tảng của **kiểm định chất lượng công nghiệp (QC)** (tính xác suất một mẫu kiểm tra ngẫu nhiên phát hiện ra lô hàng lỗi), **di truyền học Mendel** (dự đoán tỉ lệ kiểu gen/kiểu hình $1:2:1$ và $3:1$ ở thế hệ con lai), **bảo hiểm – tài chính** (định phí rủi ro), và **trò chơi công bằng – mật mã học** (thiết kế hệ thống xổ số, chia bài và sinh khóa ngẫu nhiên).

### 4. Phân dạng toán & Phương pháp giải

#### Dạng 1: Phép thử liệt kê trực tiếp (Tung đồng xu, gieo xúc xắc, bảng $6 \times 6$)
- **Nhận diện:** Tung $2$–$3$ đồng xu, gieo $1$–$2$ xúc xắc, rút thẻ số nhỏ; yêu cầu tổng/tích/hiệu số chấm thỏa điều kiện.
- **Các bước giải:** **Bước 1:** Xác định đúng không gian mẫu đồng khả năng ($2^k$ hoặc $6^k$) → **Bước 2:** Liệt kê có hệ thống các cặp/bộ thuận lợi theo thứ tự tăng dần của phần tử thứ nhất để không sót và không trùng → **Bước 3:** Đếm $n(A)$ và tính $P(A) = \dfrac{n(A)}{n(\Omega)}$, rút gọn phân số tối giản.
- **Lưu ý quan trọng:** Với $2$ xúc xắc, các cặp $(i; j)$ có $i \ne j$ luôn đi theo đôi đối xứng $(i; j)$ và $(j; i)$, còn cặp $(i; i)$ chỉ xuất hiện $1$ lần.

#### Dạng 2: Xác suất rút bi / thẻ / chọn người kết hợp Tổ hợp $C_n^k$
- **Nhận diện:** Hộp chứa nhiều loại bi/sản phẩm/học sinh, rút đồng thời $k$ đối tượng.
- **Các bước giải:** **Bước 1:** Tính $n(\Omega) = C_N^k$ → **Bước 2:** Phân tích biến cố $A$ thành các trường hợp rời nhau (chỉ dùng $C_m^r$ cho từng nhóm rồi nhân lại theo quy tắc nhân, cộng giữa các trường hợp) → **Bước 3:** Lập tỉ số $P(A) = \dfrac{n(A)}{n(\Omega)}$.
- **Lưu ý quan trọng:** Khi rút **lần lượt không hoàn lại** mà điều kiện chỉ hỏi thành phần cuối cùng (VD: "có $2$ đỏ và $1$ xanh"), dùng tổ hợp $C$ cho cả tử và mẫu luôn cho đúng cùng kết quả với chỉnh hợp $A$ nhưng ngắn hơn nhiều!

#### Dạng 3: Tính xác suất nhanh bằng Biến cố đối & Nguyên lí bù trừ
- **Nhận diện:** Đề có từ khóa *"ít nhất một"*, *"không toàn bộ"*, *"chia hết cho $a$ hoặc $b$"*.
- **Các bước giải:** **Bước 1:** Tính $n(\Omega)$ → **Bước 2:** Phát biểu thật chuẩn xác biến cố đối $\overline{A}$ (hoặc tách $A \cup B$ và phần giao $A \cap B$) → **Bước 3:** Tính $P(\overline{A})$ rồi lấy $P(A) = 1 - P(\overline{A})$ (hoặc $P(A \cup B) = P(A) + P(B) - P(A \cap B)$).
- **Lưu ý quan trọng:** Luôn kiểm tra lại xem $A$ và $\overline{A}$ đã thực sự bù khít nhau và rời nhau hay chưa!

#### Dạng 4: Xác suất có yếu tố sắp xếp thứ tự (Hoán vị, Chỉnh hợp, Lập số)
- **Nhận diện:** Xếp học sinh vào hàng ngang/bàn, chọn ngẫu nhiên một số tự nhiên từ tập số lập được.
- **Các bước giải:** **Bước 1:** Tính $n(\Omega)$ bằng hoán vị $n!$ hoặc chỉnh hợp/quy tắc nhân → **Bước 2:** Đếm $n(A)$ cùng quy ước có thứ tự (dùng kỹ thuật buộc nhóm, chèn khe, hoặc chọn chữ số ràng buộc trước) → **Bước 3:** Chia $n(A)$ cho $n(\Omega)$ và rút gọn bằng cách giản ước giai thừa trực tiếp!
- **Lưu ý quan trọng:** Khi giản ước $\dfrac{2!\cdot 4!}{5!}$, viết ngay $5! = 5\cdot 4!$ để rút gọn nhanh thành $\dfrac{2}{5}$ mà không cần nhân số lớn.

> **[Ví dụ minh họa]** **Đề bài:** Một hộp có $5$ tấm thẻ đỏ và $4$ tấm thẻ xanh (kích thước giống nhau). Rút ngẫu nhiên đồng thời $3$ tấm thẻ. Tính xác suất để trong $3$ thẻ rút ra có **ít nhất $1$ tấm thẻ đỏ**.
> - **Bước 1 (Tính không gian mẫu):** Số cách rút đồng thời $3$ thẻ từ $9$ thẻ là $n(\Omega) = C_9^3 = 84$.
> - **Bước 2 (Tính biến cố đối $\overline{A}$):** Gọi $A$ là biến cố *"có ít nhất $1$ thẻ đỏ"*. Biến cố đối $\overline{A}$ là *"không có thẻ đỏ nào"* (tức cả $3$ thẻ đều màu xanh), nên $n(\overline{A}) = C_4^3 = 4 \Rightarrow P(\overline{A}) = \dfrac{4}{84} = \dfrac{1}{21}$.
> - **Bước 3 (Kết luận & Kiểm tra ngược):** $P(A) = 1 - P(\overline{A}) = 1 - \dfrac{1}{21} = \dfrac{20}{21}$. Kiểm chứng trực tiếp: $n(A) = C_5^1 C_4^2 + C_5^2 C_4^1 + C_5^3 = 30 + 40 + 10 = 80 \Rightarrow \dfrac{80}{84} = \dfrac{20}{21}$ (khớp tuyệt đối!).""",
        "exercises": [
            {
                "source_label": "Ví dụ 1 · Gieo xúc xắc",
                "prompt_markdown": r"Gieo đồng thời hai con xúc xắc cân đối đồng chất. Tính xác suất để tổng số chấm trên hai mặt xuất hiện bằng $8$.",
                "hint_markdown": r"Vì $n(\Omega) = 36$ tính theo cặp có thứ tự (xúc xắc 1; xúc xắc 2) nên $(2; 6)$ và $(6; 2)$ là hai kết quả khác nhau, còn $(4; 4)$ chỉ tính một lần.",
                "solution_markdown": r"""Không gian mẫu có $n(\Omega) = 6 \times 6 = 36$ kết quả đồng khả năng.
Gọi $A$ là biến cố tổng số chấm bằng $8$. Các cặp thuận lợi là: $(2; 6), (3; 5), (4; 4), (5; 3), (6; 2) \Rightarrow n(A) = 5$.
Vậy $P(A) = \dfrac{5}{36}$.""",
            },
            {
                "source_label": "Ví dụ 2 · Kiểm định chất lượng bằng biến cố đối",
                "prompt_markdown": r"Một lô hàng gồm $12$ sản phẩm, trong đó có $3$ phế phẩm và $9$ chính phẩm. Chọn ngẫu nhiên đồng thời $3$ sản phẩm để kiểm tra. Tính xác suất để trong $3$ sản phẩm chọn ra có ít nhất $1$ phế phẩm.",
                "hint_markdown": r"Biến cố đối của 'có ít nhất $1$ phế phẩm' là 'cả $3$ sản phẩm đều là chính phẩm' — chỉ gồm đúng một trường hợp.",
                "solution_markdown": r"""**Bước 1: Tính số phần tử của không gian mẫu.**
Chọn đồng thời $3$ sản phẩm từ $12$ sản phẩm nên $n(\Omega) = C_{12}^3 = \dfrac{12 \cdot 11 \cdot 10}{6} = 220$.

**Bước 2: Tính xác suất của biến cố đối $\overline{A}$.**
Gọi $A$ là biến cố *"có ít nhất $1$ phế phẩm"*. Khi đó $\overline{A}$ là biến cố *"cả $3$ sản phẩm đều là chính phẩm"*.
Số kết quả thuận lợi cho $\overline{A}$ là $n(\overline{A}) = C_9^3 = 84$.
Suy ra $P(\overline{A}) = \dfrac{84}{220} = \dfrac{21}{55}$.

**Bước 3: Suy ra $P(A)$.**
$$P(A) = 1 - P(\overline{A}) = 1 - \dfrac{21}{55} = \dfrac{34}{55} \approx 0{,}62.$$""",
            },
            {
                "source_label": "Ví dụ 3 · Xác suất sắp xếp hàng ngang (Đồng bộ thứ tự)",
                "prompt_markdown": r"Xếp ngẫu nhiên $5$ học sinh gồm $3$ bạn nam và $2$ bạn nữ thành một hàng ngang. Tính xác suất để $2$ bạn nữ đứng cạnh nhau.",
                "hint_markdown": r"Cả $n(\Omega) = 5!$ và $n(A)$ đều phải đếm có thứ tự; dùng kỹ thuật buộc $2$ bạn nữ thành một khối để tính $n(A)$.",
                "solution_markdown": r"""**Bước 1: Tính không gian mẫu.**
Số cách xếp ngẫu nhiên $5$ học sinh thành hàng ngang là $n(\Omega) = 5! = 120$.

**Bước 2: Đếm số kết quả thuận lợi cho biến cố $A$ ("$2$ bạn nữ đứng cạnh nhau").**
- Coi $2$ bạn nữ là một khối; số cách hoán đổi vị trí $2$ bạn nữ trong khối là $2! = 2$ cách.
- Xếp khối này cùng $3$ bạn nam (tổng $4$ đối tượng) thành hàng ngang có $4! = 24$ cách.
Theo quy tắc nhân: $n(A) = 2! \cdot 4! = 2 \cdot 24 = 48$.

**Bước 3: Tính xác suất.**
$$P(A) = \dfrac{n(A)}{n(\Omega)} = \dfrac{48}{120} = \dfrac{2}{5} = 0{,}4.$$""",
            },
            {
                "source_label": "Ví dụ 4 · Xác suất chọn số tự nhiên & Biến cố xung khắc",
                "prompt_markdown": r"Gọi $S$ là tập hợp tất cả các số tự nhiên có $3$ chữ số đôi một khác nhau được lập từ tập $\{1; 2; 3; 4; 5\}$. Chọn ngẫu nhiên một số từ $S$. Tính xác suất để số được chọn là số chẵn hoặc chia hết cho $5$.",
                "hint_markdown": r"Vì tập chữ số không chứa $0$, một số không thể vừa chẵn vừa chia hết cho $5$, nên hai biến cố này xung khắc nhau.",
                "solution_markdown": r"""**Bước 1: Tính số phần tử của tập $S$ (không gian mẫu).**
Mỗi số gồm $3$ chữ số đôi một khác nhau lấy từ $5$ chữ số $\{1; 2; 3; 4; 5\}$ là một chỉnh hợp chập $3$ của $5$:
$$n(\Omega) = A_5^3 = 5 \cdot 4 \cdot 3 = 60.$$

**Bước 2: Đếm số kết quả thuận lợi.**
Gọi $A$: *"số chọn ra là số chẵn"* và $B$: *"số chọn ra chia hết cho $5$"*.
- Với $A$: chữ số tận cùng $\in \{2; 4\}$ ($2$ cách), $2$ chữ số đầu chọn và xếp từ $4$ chữ số còn lại ($A_4^2 = 12$ cách) $\Rightarrow n(A) = 2 \cdot 12 = 24$.
- Với $B$: chữ số tận cùng bằng $5$ ($1$ cách), $2$ chữ số đầu có $A_4^2 = 12$ cách $\Rightarrow n(B) = 1 \cdot 12 = 12$.
Vì không có chữ số $0$ nên không tồn tại số nào vừa chẵn vừa chia hết cho $5$, tức $A \cap B = \varnothing$.

**Bước 3: Áp dụng công thức cộng cho hai biến cố xung khắc.**
$$P(A \cup B) = P(A) + P(B) = \dfrac{24}{60} + \dfrac{12}{60} = \dfrac{36}{60} = \dfrac{3}{5} = 0{,}6.$$""",
            },
        ],
        "quiz": [
            _mc(
                r"Tung một đồng xu cân đối $3$ lần liên tiếp. Số phần tử của không gian mẫu là:",
                [r"$6$", r"$8$", r"$9$", r"$3$"],
                1,
                r"$n(\Omega) = 2^3 = 8$.",
            ),
            _mc(
                r"Rút ngẫu nhiên $1$ lá bài từ bộ bài tây $52$ lá. Xác suất rút được lá Át là:",
                [r"$\dfrac{1}{13}$", r"$\dfrac{1}{52}$", r"$\dfrac{1}{4}$", r"$\dfrac{4}{13}$"],
                0,
                r"Có $4$ lá Át trong $52$ lá bài: $P = \dfrac{4}{52} = \dfrac{1}{13}$.",
            ),
            _mc(
                r"Nếu $P(A) = 0{,}35$ thì xác suất của biến cố đối $\overline{A}$ bằng:",
                [r"$0{,}35$", r"$0{,}55$", r"$0{,}65$", r"$0{,}75$"],
                2,
                r"$P(\overline{A}) = 1 - 0{,}35 = 0{,}65$.",
            ),
            _mc(
                r"Gieo một con xúc xắc cân đối. Xác suất xuất hiện mặt có số chấm là số nguyên tố là:",
                [r"$\dfrac{1}{6}$", r"$\dfrac{1}{3}$", r"$\dfrac{1}{2}$", r"$\dfrac{2}{3}$"],
                2,
                r"Các số nguyên tố là $\{2; 3; 5\}$ ($3$ kết quả), nên $P = \dfrac{3}{6} = \dfrac{1}{2}$.",
            ),
            _tf(
                r"Một hộp đựng $4$ viên bi đỏ và $6$ viên bi xanh giống hệt nhau. Lấy ngẫu nhiên đồng thời $2$ viên bi. Xét các khẳng định:",
                [
                    r"Số phần tử của không gian mẫu là $C_{10}^2 = 45$.",
                    r"Xác suất lấy được $2$ viên bi đỏ là $\dfrac{2}{15}$.",
                    r"Xác suất lấy được $2$ viên bi khác màu là $\dfrac{8}{15}$.",
                    r"Xác suất lấy được ít nhất $1$ viên bi xanh là $\dfrac{13}{15}$.",
                ],
                [True, True, True, True],
                r"a) Đúng; b) Đúng ($C_4^2 / 45 = 6/45 = 2/15$); c) Đúng ($4\cdot 6 / 45 = 24/45 = 8/15$); d) Đúng ($1 - 2/15 = 13/15$).",
            ),
            _sa(
                r"Trong hộp có $4$ bi đỏ và $6$ bi xanh, rút ngẫu nhiên $2$ bi. Tính xác suất để $2$ bi cùng màu (làm tròn đến hàng phần trăm).",
                ["0.47", "0,47"],
                0.47,
                r"$P = \dfrac{C_4^2 + C_6^2}{C_{10}^2} = \dfrac{6 + 15}{45} = \dfrac{7}{15} \approx 0{,}47$.",
                tolerance=0.01,
            ),
            _sa(
                r"Chọn ngẫu nhiên một số nguyên dương từ $1$ đến $20$. Tính xác suất để số được chọn chia hết cho $3$ hoặc chia hết cho $5$ (viết dưới dạng số thập phân).",
                ["0.45", "0,45"],
                0.45,
                r"Từ $1$ đến $20$ có $6$ số chia hết cho $3$, $4$ số chia hết cho $5$, trừ $1$ số trùng là $15 \Rightarrow 9$ số. $P = \dfrac{9}{20} = 0{,}45$.",
            ),
        ],
    },

    # =========================================================================
    # CHUYÊN ĐỀ LỰA CHỌN 10.1: HỆ PHƯƠNG TRÌNH BẬC NHẤT BA ẨN
    # =========================================================================
    {
        "id": "math-10-lc-1",
        "subject_id": "math",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chuyên đề lựa chọn Toán 10",
        "title": "Chuyên đề 10.1: Hệ phương trình bậc nhất ba ẩn",
        "summary": "Giải hệ phương trình bậc nhất ba ẩn bằng phương pháp khử Gauss và ứng dụng vào bài toán thực tế.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 110,
        "theory_markdown": r"""### 1. Mục tiêu (Yêu cầu cần đạt)

> **[Mục tiêu]** Sau chuyên đề lựa chọn này, học sinh nắm vững và vận dụng được:
> - Nhận biết phương trình bậc nhất ba ẩn và hệ phương trình bậc nhất ba ẩn; kiểm tra một bộ số $(x_0; y_0; z_0)$ có phải là nghiệm của hệ hay không.
> - Giải thành thạo hệ phương trình bậc nhất ba ẩn bằng **phương pháp khử Gauss** (đưa về dạng hệ bậc thang / tam giác rồi thế ngược từ dưới lên).
> - Phân biệt rõ ba trạng thái nghiệm của hệ (nghiệm duy nhất, vô nghiệm, vô số nghiệm) qua dòng cuối cùng sau khi khử Gauss.
> - Thiết lập và giải hệ phương trình bậc nhất ba ẩn để giải quyết bài toán thực tế về kinh tế, dinh dưỡng, cân bằng mạch điện, lập parabol và phân bổ nguồn lực.

![Minh họa hình học 3 mặt phẳng và sơ đồ khử Gauss đưa về hệ bậc thang 3 ẩn](/diagrams/math/math-10-lc-1.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** **Phương trình bậc nhất ba ẩn** $x, y, z$ có dạng $ax + by + cz = d$ (với $a, b, c$ không đồng thời bằng $0$). Về bản chất hình học trong không gian $3$ chiều, mỗi phương trình biểu diễn một **mặt phẳng**! Giải hệ $3$ phương trình bậc nhất ba ẩn chính là tìm tập hợp điểm chung của $3$ mặt phẳng: chúng có thể cắt nhau tại đúng $1$ điểm (**nghiệm duy nhất**), giao nhau dọc một đường thẳng như các trang sách mở (**vô số nghiệm**), hoặc không có điểm chung nào (**vô nghiệm**).

> **[Công thức trọng tâm]** Tại sao **phương pháp khử Gauss** là thuật toán chuẩn mực của đại số tuyến tính và máy tính hiện đại? Thay vì rút thế rườm rà dễ rối phân số, Gauss dùng đúng $3$ **phép biến đổi sơ cấp tương đương** (giữ nguyên $100\%$ tập nghiệm) để triệt tiêu hệ thống: trước tiên khử $x$ khỏi phương trình (2) và (3), sau đó khử $y$ khỏi phương trình (3) mới, tạo thành **hệ tam giác (bậc thang)**. Từ phương trình đáy chỉ còn $1$ ẩn $z$, ta giải trực tiếp rồi thế ngược lên trên tìm $y$ và $x$!

**Dạng tổng quát hệ phương trình bậc nhất ba ẩn:**
$$a_1 x + b_1 y + c_1 z = d_1 \quad;\quad a_2 x + b_2 y + c_2 z = d_2 \quad;\quad a_3 x + b_3 y + c_3 z = d_3$$

**Ba phép biến đổi sơ cấp tương đương trong thuật toán Gauss:**
$$E_i \leftrightarrow E_j \qquad;\qquad kE_i \to E_i \;\;(k \ne 0) \qquad;\qquad E_i + kE_j \to E_i$$

**Hệ dạng bậc thang (tam giác trên) sau khi hoàn tất khử ẩn:**
$$a_1 x + b_1 y + c_1 z = d_1 \quad;\quad b'_2 y + c'_2 z = d'_2 \quad;\quad c''_3 z = d''_3$$

| Kết quả phương trình cuối $c''_3 z = d''_3$ | Kết luận tập nghiệm của hệ | Trực giác hình học $3$ mặt phẳng |
| :--- | :--- | :--- |
| $c''_3 \ne 0$ (tìm được duy nhất $z = \dfrac{d''_3}{c''_3}$) | Hệ có **nghiệm duy nhất** $(x_0; y_0; z_0)$ | Ba mặt phẳng cắt nhau tại đúng $1$ điểm duy nhất |
| $0x + 0y + 0z = d''_3$ với **$d''_3 \ne 0$** (VD: $0 = 5$) | Hệ **vô nghiệm** ($S = \varnothing$) | Có hai mặt phẳng song song tách biệt hoặc giao tuyến song song nhau |
| $0x + 0y + 0z = 0$ (phương trình đồng nhất đúng) | Hệ có **vô số nghiệm** (biểu diễn theo tham số $t \in \mathbb{R}$) | Ba mặt phẳng cùng đi qua một đường thẳng giao tuyến chung |

### 3. Bẫy thường gặp, Mẹo giải nhanh & Ứng dụng thực tế

> **[Bẫy & Sai lầm thường gặp]**
> - **Bẫy 1 (Cộng/trừ sai dấu ở vế phải khi khử ẩn):** Khi tính $E_2 - 2E_1$, học sinh thường nhớ trừ hệ số của $x, y, z$ ở vế trái nhưng lại **quên nhân $2$ và trừ ở hằng số vế phải**! Luôn viết rõ dòng phép toán trung gian cho cả hai vế.
> - **Bẫy 2 (Tự khử lẫn nhau làm mất phương trình độc lập):** Nếu lấy (1) và (2) khử $x$ ra (4), rồi lại lấy (2) và (1) khử $x$ lần nữa thì chỉ thu được cùng một phương trình! Bắt buộc phải dùng đủ **cả $3$ phương trình** (ví dụ (1) với (2), và (1) với (3)).
> - **Bẫy 3 (Kết luận nhầm $0z = 0$ là vô nghiệm hoặc $0z = 5$ là vô số nghiệm):** Ghi nhớ chắc chắn: $0 = 5$ là **vô lí $\Rightarrow$ vô nghiệm**; còn $0 = 0$ là **luôn đúng $\Rightarrow$ dư một bậc tự do $\Rightarrow$ vô số nghiệm**!
> - **Bẫy 4 (Không thử lại bộ nghiệm vào cả $3$ phương trình gốc):** Chỉ cần lệch một dấu ở bước đầu, toàn bộ $(x; y; z)$ đều sai. Thử lại vào đủ $3$ phương trình ban đầu chỉ tốn $15$ giây nhưng đảm bảo chính xác tuyệt đối.

> **[Mẹo giải nhanh]**
> - **Chọn "trụ khử" có hệ số $\pm 1$:** Không nhất thiết lúc nào cũng khử $x$ trước! Nếu ẩn $z$ có các hệ số đều là $\pm 1$, hãy chọn phương trình có hệ số $\pm 1$ làm trụ để khử $z$ trước — tránh hoàn toàn phép tính phân số!
> - **Mẹo cộng vòng hệ đối xứng:** Gặp hệ vòng như $x + y = a;\; y + z = b;\; z + x = c$, hãy cộng vế theo vế cả $3$ phương trình ngay để ra $2(x + y + z) = a + b + c \Rightarrow x + y + z = S$, rồi lấy $S$ trừ từng phương trình để đọc thẳng $z, x, y$ trong $5$ giây!
> - **Bấm máy CASIO kiểm tra nghiệm siêu tốc:** Nhấn `MENU → 9 (Phương trình/Hệ) → 1 (Hệ PT) → 3 (3 ẩn)`, nhập bảng hệ số $a, b, c, d$ của $3$ phương trình — máy trả ngay nghiệm duy nhất, `No Solution` (vô nghiệm) hoặc `Infinite Sol` (vô số nghiệm)!

> **[Ứng dụng thực tế]** Hệ phương trình tuyến tính nhiều ẩn và thuật toán khử Gauss là một trong những công cụ toán học được sử dụng nhiều nhất trong thế kỷ 21: **phân tích mạch điện nhiều nhánh** (áp dụng định luật Kirchhoff tìm cường độ dòng điện $I_1, I_2, I_3$), **cân bằng phương trình phản ứng hóa học**, **nội suy đường cong parabol qua $3$ điểm đo đạc**, **phân bổ dòng tiền – khẩu phần dinh dưỡng** trong kinh tế, và giải các hệ hàng triệu ẩn trong mô phỏng khí động học, trí tuệ nhân tạo.

### 4. Phân dạng toán & Phương pháp giải

#### Dạng 1: Giải hệ phương trình bậc nhất ba ẩn bằng phương pháp khử Gauss
- **Nhận diện:** Hệ $3$ phương trình bậc nhất $3$ ẩn tiêu chuẩn cần trình bày rõ ràng các bước khử ẩn.
- **Các bước giải:** **Bước 1:** Hoán đổi dòng (nếu cần) để phương trình (1) có hệ số ẩn trụ gọn nhất (ưu tiên $\pm 1$) → **Bước 2:** Dùng phương trình (1) khử ẩn thứ nhất khỏi (2) và (3), thu được hệ con $2$ ẩn gồm $(2'), (3')$ → **Bước 3:** Dùng $(2')$ khử ẩn thứ hai khỏi $(3')$ để được phương trình $(3'')$ chỉ còn $1$ ẩn → **Bước 4:** Giải $(3'')$, thế ngược lên $(2')$ và (1), rồi thử lại vào hệ gốc.
- **Lưu ý quan trọng:** Nếu hệ đã có sẵn một phương trình khuyết $1$ ẩn (VD: $x - y = 2$), tận dụng ngay phương trình đó làm cầu nối rút thế cực nhanh.

#### Dạng 2: Nhận diện và biểu diễn nghiệm trường hợp vô nghiệm / vô số nghiệm
- **Nhận diện:** Sau bước khử Gauss, vế trái của phương trình cuối bị triệt tiêu hoàn toàn thành $0x + 0y + 0z$.
- **Các bước giải:** **Bước 1:** Thực hiện khử Gauss bình thường đến phương trình cuối → **Bước 2:** Nếu thu được $0 = d''_3 \ne 0 \Rightarrow$ kết luận ngay **hệ vô nghiệm** → **Bước 3:** Nếu thu được $0 = 0 \Rightarrow$ đặt một ẩn tự do làm tham số (VD: $z = t \in \mathbb{R}$), rồi biểu diễn $y$ và $x$ theo $t$.
- **Lưu ý quan trọng:** Thử chọn $t = 0$ và $t = 1$ để tạo ra $2$ bộ nghiệm cụ thể và thế lại vào hệ gốc nhằm kiểm chứng công thức nghiệm tổng quát!

#### Dạng 3: Hệ đối xứng đặc biệt & Ứng dụng lập phương trình Parabol / Đường tròn
- **Nhận diện:** Hệ có dạng vòng $x + y = a, y + z = b, z + x = c$ hoặc yêu cầu tìm $a, b, c$ để parabol $y = ax^2 + bx + c$ đi qua $3$ điểm cho trước (hoặc đường tròn qua $3$ điểm).
- **Các bước giải:** **Bước 1:** Thay tọa độ từng điểm vào phương trình parabol/đường tròn để lập hệ $3$ phương trình bậc nhất theo $a, b, c$ → **Bước 2:** Vì hệ số của $c$ trong bài toán parabol luôn bằng $1$ ở cả $3$ phương trình, hãy trừ từng đôi để **khử ngay $c$** ngay từ dòng đầu tiên! → **Bước 3:** Giải tìm $a, b$, suy ra $c$ và thử lại cả $3$ điểm.
- **Lưu ý quan trọng:** Kiểm tra điều kiện $a \ne 0$ (với parabol) hoặc $a^2 + b^2 - c > 0$ (với đường tròn).

#### Dạng 4: Giải bài toán thực tế bằng lập hệ phương trình bậc nhất ba ẩn
- **Nhận diện:** Bài toán bán $3$ loại vé/sản phẩm, pha trộn $3$ loại dung dịch/thức ăn, đầu tư vào $3$ danh mục, hoặc dòng điện $3$ nhánh.
- **Các bước giải:** **Bước 1:** Gọi rõ $3$ ẩn $x, y, z$ kèm đơn vị và điều kiện thực tế ($x, y, z \ge 0$ hoặc $\in \mathbb{N}$) → **Bước 2:** Đọc kỹ $3$ dữ kiện độc lập trong đề bài để viết đủ $3$ phương trình → **Bước 3:** Giải hệ (khử Gauss hoặc thế) tìm $(x; y; z)$ → **Bước 4:** Đối chiếu điều kiện và trả lời đúng câu hỏi đề bài.
- **Lưu ý quan trọng:** Rút gọn hệ số lớn trước khi giải (VD: chia cả phương trình $500x + 300y + 200z = 3100$ cho $100$ thành $5x + 3y + 2z = 31$).

> **[Ví dụ minh họa]** **Đề bài:** Giải hệ phương trình bậc nhất ba ẩn sau bằng phương pháp khử Gauss: (1) $x + y + z = 2$; (2) $2x + 3y - z = 8$; (3) $3x - y + 2z = 3$.
> - **Bước 1 (Khử $x$ ở phương trình (2) và (3)):** Lấy $(2') = (2) - 2(1)$ được $y - 3z = 4$. Lấy $(3') = (3) - 3(1)$ được $-4y - z = -3$.
> - **Bước 2 (Khử $y$ ở phương trình $(3')$):** Lấy $(3'') = (3') + 4(2')$ được $(-4 + 4)y + (-1 - 12)z = -3 + 16 \Leftrightarrow -13z = 13 \Leftrightarrow z = -1$.
> - **Bước 3 (Thế ngược & Kiểm tra lại):** Từ $(2')$: $y = 4 + 3(-1) = 1$. Từ (1): $x = 2 - 1 - (-1) = 2$. Thử lại $(2; 1; -1)$ vào (1): $2+1-1=2$; (2): $4+3+1=8$; (3): $6-1-2=3$ (đúng cả $3$!). Vậy hệ có nghiệm duy nhất $(2; 1; -1)$.""",
        "exercises": [
            {
                "source_label": "Ví dụ 1 · Giải hệ phương trình 3 ẩn",
                "prompt_markdown": r"Giải hệ phương trình: (1) $x + y + z = 6$; (2) $2x - y + z = 3$; (3) $x + 2y - z = 2$.",
                "hint_markdown": r"Khi hệ số của $z$ đều là $\pm 1$, khử $z$ trước nhanh hơn khử $x$.",
                "solution_markdown": r"""Khử $z$ bằng cách cộng (1) và (3): $2x + 3y = 8$ (4).
Lấy (2) trừ (1): $x - 2y = -3 \Rightarrow x = 2y - 3$.
Thay vào (4): $2(2y - 3) + 3y = 8 \Leftrightarrow 7y = 14 \Leftrightarrow y = 2$.
Suy ra $x = 1$ và $z = 6 - 1 - 2 = 3$. Vậy hệ có nghiệm duy nhất $(1; 2; 3)$.""",
            },
            {
                "source_label": "Ví dụ 2 · Hệ vô nghiệm & Hệ vô số nghiệm theo Gauss",
                "prompt_markdown": r"""Giải hai hệ phương trình sau bằng phương pháp khử Gauss:
a) (1) $x - y + z = 2$; (2) $2x - 2y + 2z = 5$; (3) $x + 2y - z = 1$.
b) (1) $x + y + z = 4$; (2) $x - y + z = 2$; (3) $2x + 2z = 6$.""",
                "hint_markdown": r"Quan sát kỹ phương trình thu được sau khi khử ẩn: xuất hiện $0 = c \ne 0$ thì vô nghiệm, xuất hiện $0 = 0$ thì đặt $z = t \in \mathbb{R}$ để biểu diễn vô số nghiệm.",
                "solution_markdown": r"""**Câu a:**
Lấy $(2') = (2) - 2(1)$ ta được:
$$(2 - 2)x + (-2 + 2)y + (2 - 2)z = 5 - 4 \Leftrightarrow 0x + 0y + 0z = 1 \quad (\text{vô lí}).$$
Vậy hệ phương trình ở câu a **vô nghiệm**.

**Câu b:**
- Lấy $(2') = (2) - (1)$: $-2y = -2 \Leftrightarrow y = 1$.
- Lấy $(3') = (3) - 2(1)$: $-2y = -2 \Leftrightarrow y = 1$.
- Lấy $(3'') = (3') - (2')$: $0x + 0y + 0z = 0$ (luôn đúng).
Hệ tương đương $y = 1$ và $x + z = 3$. Đặt $z = t \in \mathbb{R}$, suy ra $x = 3 - t$.
Vậy hệ có **vô số nghiệm** dạng $(3 - t;\; 1;\; t)$ với $t \in \mathbb{R}$.""",
            },
            {
                "source_label": "Ví dụ 3 · Ứng dụng lập phương trình Parabol qua 3 điểm",
                "prompt_markdown": r"Tìm phương trình parabol $(P): y = ax^2 + bx + c$ ($a \ne 0$) đi qua ba điểm $A(1; 2)$, $B(-1; 6)$ và $C(2; 3)$.",
                "hint_markdown": r"Hệ số của $c$ trong cả $3$ phương trình đều bằng $1$, nên trừ trực tiếp từng cặp phương trình sẽ khử ngay ẩn $c$ chỉ trong một dòng.",
                "solution_markdown": r"""**Bước 1: Lập hệ phương trình bậc nhất ba ẩn $a, b, c$.**
Thay lần lượt tọa độ $A(1; 2)$, $B(-1; 6)$, $C(2; 3)$ vào $y = ax^2 + bx + c$:
- (1) $a + b + c = 2$
- (2) $a - b + c = 6$
- (3) $4a + 2b + c = 3$

**Bước 2: Khử ẩn và giải hệ.**
- Lấy $(1) - (2)$: $2b = -4 \Rightarrow b = -2$.
- Lấy $(3) - (1)$: $3a + b = 1$. Thay $b = -2$ vào được $3a - 2 = 1 \Leftrightarrow a = 1$ (thỏa $a \ne 0$).
- Thay $a = 1, b = -2$ vào (1): $1 - 2 + c = 2 \Rightarrow c = 3$.

**Bước 3: Kết luận & Kiểm tra.**
Phương trình parabol là $y = x^2 - 2x + 3$. Kiểm tra lại: $y(1) = 2$, $y(-1) = 6$, $y(2) = 3$ (đúng cả $3$ điểm).""",
            },
            {
                "source_label": "Ví dụ 4 · Bài toán kinh tế thực tế ba ẩn",
                "prompt_markdown": r"Một cửa hàng bán ba loại nước ép Cam, Ổi, Dứa với giá lần lượt là $25$, $20$ và $30$ nghìn đồng mỗi cốc. Trong một buổi sáng, cửa hàng bán được tổng cộng $50$ cốc, thu về $1\,200$ nghìn đồng. Biết số cốc nước Cam bán ra nhiều hơn số cốc nước Dứa là $10$ cốc. Tính số cốc mỗi loại cửa hàng đã bán.",
                "hint_markdown": r"Rút gọn phương trình doanh thu bằng cách chia hai vế cho $5$, rồi tận dụng quan hệ $x = z + 10$ để đưa cả hệ về đúng một ẩn $z$.",
                "solution_markdown": r"""**Bước 1: Đặt ẩn và lập hệ phương trình.**
Gọi $x, y, z \in \mathbb{N}$ lần lượt là số cốc nước ép Cam, Ổi, Dứa đã bán. Theo đề bài ta có hệ:
- (1) $x + y + z = 50$
- (2) $25x + 20y + 30z = 1\,200 \Leftrightarrow 5x + 4y + 6z = 240$
- (3) $x - z = 10 \Leftrightarrow x = z + 10$

**Bước 2: Giải hệ bằng phương pháp thế kết hợp khử ẩn.**
Thay $x = z + 10$ vào (1): $(z + 10) + y + z = 50 \Rightarrow y = 40 - 2z$.
Thay $x = z + 10$ và $y = 40 - 2z$ vào phương trình rút gọn của (2):
$$5(z + 10) + 4(40 - 2z) + 6z = 240 \Leftrightarrow 3z + 210 = 240 \Leftrightarrow 3z = 30 \Leftrightarrow z = 10.$$
Suy ra $x = 10 + 10 = 20$ và $y = 40 - 2(10) = 20$ (đều là số tự nhiên thỏa mãn).

**Bước 3: Kết luận & Kiểm chứng.**
Cửa hàng đã bán $20$ cốc Cam, $20$ cốc Ổi và $10$ cốc Dứa. (Kiểm tra: $20\cdot 25 + 20\cdot 20 + 10\cdot 30 = 1\,200$ nghìn đồng, chính xác.)""",
            },
        ],
        "quiz": [
            _mc(
                r"Bộ số $(1; -1; 2)$ là nghiệm của phương trình nào sau đây?",
                [r"$x + y + z = 3$", r"$2x + y - z = -1$", r"$x - y + z = 2$", r"$3x + 2y + z = 0$"],
                1,
                r"Thay $(1; -1; 2)$ vào $2x + y - z$: $2(1) + (-1) - 2 = -1$ (đúng).",
            ),
            _mc(
                r"Hệ phương trình $x + y = 3, y + z = 5, z + x = 4$ có tổng $x + y + z$ bằng:",
                [r"$6$", r"$12$", r"$4$", r"$8$"],
                0,
                r"Cộng $3$ phương trình được $2(x + y + z) = 12 \Rightarrow x + y + z = 6$.",
            ),
            _mc(
                r"Nghiệm của hệ $x = 2; x + y = 5; x + y + z = 9$ là:",
                [r"$(2; 3; 4)$", r"$(2; 3; 5)$", r"$(2; 5; 9)$", r"$(2; 3; 1)$"],
                0,
                r"Thế ngược từ trên xuống: $x = 2 \Rightarrow y = 3 \Rightarrow z = 4$.",
            ),
            _mc(
                r"Khi giải hệ $3$ ẩn mà xuất hiện phương trình $0x + 0y + 0z = 5$, ta kết luận:",
                [r"Hệ có vô số nghiệm", r"Hệ có nghiệm duy nhất", r"Hệ vô nghiệm", r"Chưa kết luận được"],
                2,
                r"$0 = 5$ là phương trình vô lí nên hệ vô nghiệm.",
            ),
            _tf(
                r"Cho hệ phương trình: $x + y + z = 10$; $x - y = 2$; $y - z = 1$. Xét tính đúng sai:",
                [
                    r"Từ phương trình thứ hai ta có $x = y + 2$.",
                    r"Biểu diễn $z$ theo $y$ ta được $z = y - 1$.",
                    r"Nghiệm của hệ là $(5; 3; 2)$.",
                    r"Tích $xyz = 24$.",
                ],
                [True, True, True, False],
                r"a) Đúng; b) Đúng; c) Đúng ($3y + 1 = 10 \Rightarrow y = 3, x = 5, z = 2$); d) Sai ($5\cdot 3\cdot 2 = 30$).",
            ),
            _sa(
                r"Giải hệ: $x + 2y + z = 9$; $2x - y + z = 5$; $x + y - z = 1$. Tính giá trị biểu thức $T = x + 2y + 3z$.",
                ["15"],
                15.0,
                r"Nghiệm là $(2; 2; 3)$, suy ra $T = 2 + 4 + 9 = 15$.",
            ),
            _sa(
                r"Ba loại vé xem hòa nhạc Hạng A, B, C có giá lần lượt $500, 300, 200$ nghìn đồng. Một nhóm mua tổng cộng $10$ vé hết $3\,100$ nghìn đồng, biết số vé hạng B bằng tổng số vé hạng A và C. Hỏi nhóm đã mua bao nhiêu vé hạng A?",
                ["2"],
                2.0,
                r"$a + b + c = 10$, $b = a + c \Rightarrow b = 5, a + c = 5$; $5a + 3(5) + 2c = 31 \Rightarrow 5a + 2c = 16 \Rightarrow 3a = 6 \Rightarrow a = 2$.",
            ),
        ],
    },

    # =========================================================================
    # CHUYÊN ĐỀ LỰA CHỌN 10.2: QUY NẠP TOÁN HỌC VÀ NHỊ THỨC NEWTON MỞ RỘNG
    # =========================================================================
    {
        "id": "math-10-lc-2",
        "subject_id": "math",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chuyên đề lựa chọn Toán 10",
        "title": "Chuyên đề 10.2: Quy nạp toán học và Nhị thức Newton mở rộng",
        "summary": "Chứng minh mệnh đề bằng quy nạp toán học và khai triển Nhị thức Newton tổng quát với mọi n ∈ ℕ*.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 120,
        "theory_markdown": r"""### 1. Mục tiêu (Yêu cầu cần đạt)

> **[Mục tiêu]** Sau chuyên đề lựa chọn này, học sinh nắm vững và vận dụng được:
> - Hiểu bản chất nguyên lí quy nạp toán học và trình bày chặt chẽ cả hai bước (bước cơ sở và bước quy nạp) để chứng minh các mệnh đề chứa biến tự nhiên $n \ge n_0$.
> - Vận dụng quy nạp toán học giải quyết thành thạo $3$ lớp bài toán cốt lõi: chứng minh đẳng thức tổng, chứng minh quan hệ chia hết và chứng minh bất đẳng thức.
> - Nắm vững công thức Nhị thức Newton tổng quát $(a + b)^n$ với mọi $n \in \mathbb{N}^*$, tính chất đối xứng và số hạng tổng quát $T_{k+1}$.
> - Tìm chính xác số hạng chứa $x^m$, số hạng không chứa $x$, tìm bậc $n$ từ điều kiện tổ hợp và tính nhanh các tổng hệ số khai triển.

![Hiệu ứng dây chuyền Domino của Quy nạp toán học và Khai triển Nhị thức Newton tổng quát](/diagrams/math/math-10-lc-2.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** **Nguyên lí quy nạp toán học** có trực giác sống động nhất là **hiệu ứng dây chuyền Domino**: muốn chắc chắn hàng quân domino vô hạn đánh số $n_0, n_0 + 1, n_0 + 2, \dots$ đều đổ rạp, ta chỉ cần kiểm chứng đúng $2$ điều kiện: *(1) Bước cơ sở* — quân đầu tiên $n_0$ bị đẩy đổ ($P(n_0)$ đúng); và *(2) Bước quy nạp* — hễ quân thứ $k$ đổ ($P(k)$ đúng — gọi là **giả thiết quy nạp**) thì nó chắc chắn húc đổ quân kế tiếp $k + 1$ ($P(k + 1)$ đúng)! Thiếu một trong hai bước, dây chuyền lập tức đứt gãy.

> **[Công thức trọng tâm]** Mở rộng Nhị thức Newton lên mọi số mũ tự nhiên $n \in \mathbb{N}^*$, khai triển $(a + b)^n = \sum_{k=0}^{n} C_n^k a^{n-k} b^k$ có đúng **$n + 1$ số hạng**. Tổng số mũ của $a$ và $b$ trong mọi số hạng luôn bằng $n$, các hệ số tổ hợp đối xứng hoàn hảo ($C_n^k = C_n^{n-k}$), và khi thay các giá trị đặc biệt của $a, b$ (như $a = b = 1$ hay $a = 1, b = -1$) ta lập tức sinh ra những đẳng thức tổng tổ hợp cực đẹp như $\sum C_n^k = 2^n$!

**Khai triển Nhị thức Newton tổng quát với mọi $n \in \mathbb{N}^*$:**
$$(a + b)^n = \sum_{k=0}^{n} C_n^k a^{n-k} b^k = C_n^0 a^n + C_n^1 a^{n-1}b + \dots + C_n^n b^n$$

**Số hạng tổng quát (số hạng thứ $k + 1$) trong khai triển $(a + b)^n$:**
$$T_{k+1} = C_n^k a^{n-k} b^k \qquad (0 \le k \le n,\; k \in \mathbb{N})$$

**Tổng hệ số tổ hợp và tổng đan dấu ($n \ge 1$):**
$$C_n^0 + C_n^1 + \dots + C_n^n = 2^n \qquad;\qquad C_n^0 - C_n^1 + C_n^2 - \dots + (-1)^n C_n^n = 0$$

**Các đẳng thức tổng kinh điển thường chứng minh bằng quy nạp:**
$$1 + 2 + \dots + n = \dfrac{n(n + 1)}{2} \qquad;\qquad 1^2 + 2^2 + \dots + n^2 = \dfrac{n(n + 1)(2n + 1)}{6}$$

| Chủ đề trọng tâm | Cấu trúc / Công thức chuẩn | Điểm mấu chốt cần ghi nhớ |
| :--- | :--- | :--- |
| Quy nạp — Bước cơ sở | Kiểm tra trực tiếp $P(n_0)$ đúng (với $n_0$ là mốc nhỏ nhất) | $n_0$ không phải lúc nào cũng bằng $1$ (có thể là $0, 2, 3, 5\dots$) |
| Quy nạp — Bước quy nạp | Giả sử $P(k)$ đúng ($k \ge n_0$) $\Rightarrow$ chứng minh $P(k + 1)$ đúng | **Bắt buộc** biến đổi $P(k + 1)$ để sử dụng trực tiếp giả thiết $P(k)$ |
| Số hạng khai triển $(a + b)^n$ | Tổng cộng $n + 1$ số hạng; $T_{k+1} = C_n^k a^{n-k} b^k$ | Số hạng thứ $m$ ứng với chỉ số **$k = m - 1$** (vì $k$ bắt đầu từ $0$) |
| Tổng hệ số đa thức $P(x) = (px + q)^n$ | Thay $x = 1 \Rightarrow S = (p + q)^n$ | Tổng hệ số bậc chẵn/lẻ: dùng $\dfrac{P(1) \pm P(-1)}{2}$ |
| Tổng tổ hợp chỉ số chẵn / lẻ | $C_n^0 + C_n^2 + \dots = C_n^1 + C_n^3 + \dots = 2^{n-1}$ | Cộng/trừ hai đẳng thức $(1 + 1)^n = 2^n$ và $(1 - 1)^n = 0$ |

### 3. Bẫy thường gặp, Mẹo giải nhanh & Ứng dụng thực tế

> **[Bẫy & Sai lầm thường gặp]**
> - **Bẫy 1 (Bỏ qua bước cơ sở hoặc thử sai mốc $n_0$):** Xét mệnh đề sai $P(n)$: *"$n = n + 1$"*. Dù giả sử $k = k + 1$ suy ra ngay $k + 1 = k + 2$ (bước quy nạp vẫn đúng!), nhưng vì bước cơ sở $1 = 2$ sai nên mệnh đề sai hoàn toàn! Ngoài ra, với bất đẳng thức $2^n > n^2$ cho $n \ge 5$, bước cơ sở bắt buộc kiểm tra tại **$n_0 = 5$** (tại $n = 4$ thì $2^4 = 4^2 = 16$, không lớn hơn!).
> - **Bẫy 2 (Nhầm số hạng thứ $k$ với số hạng thứ $k + 1$):** Số hạng đầu tiên là $T_1$ ứng với $k = 0$. Vậy số hạng thứ $4$ ứng với **$k = 3$**, không phải $k = 4$!
> - **Bẫy 3 (Quên kiểm tra điều kiện nguyên $k \in \mathbb{N}, 0 \le k \le n$):** Nếu giải phương trình số mũ ra $k = 2{,}5$ hoặc $k = -1$ hoặc $k > n$ thì kết luận **không tồn tại số hạng chứa $x^m$** (hệ số bằng $0$)!
> - **Bẫy 4 (Xử lí sai lũy thừa phân thức âm):** Viết $\dfrac{2}{x} = 2x^{-1}$ và $\dfrac{1}{x^2} = x^{-2}$; rất nhiều bạn viết $\left(\dfrac{2}{x}\right)^k = 2x^{-k}$ mà quên lũy thừa $2^k$!

> **[Mẹo giải nhanh]**
> - **Kỹ thuật "Tách giả thiết" cho bài toán chia hết bằng quy nạp:** Để chứng minh $a^n - b^n \;\vdots\; d$, ở bước $n = k + 1$ luôn tách $a^{k+1} - b^{k+1} = a(a^k - b^k) + (a - b)b^k$ — lập tức hiện nguyên hình giả thiết quy nạp $a^k - b^k$!
> - **Tính tổng hệ số khai triển trong 2 giây:** Không bao giờ cần khai triển đa thức $(3x - 1)^7$ để tính tổng hệ số — chỉ cần thay ngay $x = 1$ vào $(3\cdot 1 - 1)^7 = 2^7 = 128$!
> - **Dò chỉ số $k$ siêu nhanh cho $\left(ax^p + bx^q\right)^n$:** Số mũ của $x$ trong $T_{k+1}$ là $p(n - k) + qk = pn + (q - p)k$. Cho bằng $m$ giải ra $k$ ngay trong một phép chia!

> **[Ứng dụng thực tế]** **Quy nạp toán học** chính là linh hồn của **khoa học máy tính và chứng minh tính đúng đắn của thuật toán đệ quy** (recursion & loop invariant: điều kiện dừng chính là bước cơ sở, lời gọi đệ quy chính là bước quy nạp). **Nhị thức Newton mở rộng** là công cụ nền tảng trong **phân phối xác suất Nhị thức $B(n, p)$** (tính xác suất thành công $k$ lần trong $n$ phép thử độc lập), ước lượng lãi suất kép $(1 + r)^n \approx 1 + nr + C_n^2 r^2$ trong tài chính và khai triển gần đúng trong vật lí kỹ thuật.

### 4. Phân dạng toán & Phương pháp giải

#### Dạng 1: Chứng minh đẳng thức tổng bằng Quy nạp toán học
- **Nhận diện:** Chứng minh $S_n = f(n)$ đúng với mọi $n \in \mathbb{N}^*$ (hoặc $n \ge n_0$).
- **Các bước giải:** **Bước 1 (Cơ sở):** Thay $n = n_0$ kiểm tra $\text{VT} = \text{VP}$ → **Bước 2 (Giả thiết quy nạp):** Giả sử đẳng thức đúng với $n = k \ge n_0$, tức $S_k = f(k)$ → **Bước 3 (Chứng minh với $n = k + 1$):** Viết $S_{k+1} = S_k + u_{k+1}$, thay $S_k = f(k)$ rồi biến đổi đại số về đúng $f(k + 1)$ → **Bước 4:** Kết luận theo nguyên lí quy nạp.
- **Lưu ý quan trọng:** Nháp trước biểu thức mục tiêu $f(k + 1)$ để biết chính xác hướng rút gọn sau khi thay giả thiết quy nạp.

#### Dạng 2: Chứng minh quan hệ chia hết & Bất đẳng thức bằng Quy nạp
- **Nhận diện:** Chứng minh $A_n \;\vdots\; m$ hoặc $L(n) > R(n)$ với mọi $n \ge n_0$.
- **Các bước giải:** **Bước 1:** Kiểm tra tại mốc nhỏ nhất $n = n_0$ → **Bước 2:** Giả sử đúng với $n = k \ge n_0$ → **Bước 3:** Với bài chia hết, tách $A_{k+1} = c\cdot A_k + B_k$ sao cho $B_k \;\vdots\; m$; với bất đẳng thức, đánh giá $L(k + 1)$ qua $L(k)$ bằng giả thiết quy nạp rồi chứng minh phần trung gian lớn hơn $R(k + 1)$ → **Bước 4:** Kết luận.
- **Lưu ý quan trọng:** Trong bất đẳng thức quy nạp, bước trung gian thường quy về xét dấu một tam thức bậc hai theo $k$ trên miền $k \ge n_0$.

#### Dạng 3: Tìm số hạng chứa $x^m$ hoặc số hạng không chứa $x$ trong $(A + B)^n$
- **Nhận diện:** Khai triển $\left(ax^p + \dfrac{b}{x^q}\right)^n$ với $n$ cho trước hoặc $n$ tìm từ phương trình tổ hợp.
- **Các bước giải:** **Bước 1:** Nếu chưa biết $n$, giải phương trình tổ hợp (VD: $C_n^0 + \dots + C_n^n = 2^n$ hoặc $C_n^2 = \dots$) tìm $n \in \mathbb{N}^*$ → **Bước 2:** Viết số hạng tổng quát $T_{k+1} = C_n^k A^{n-k} B^k$ rồi gom toàn bộ hệ số ra trước, gom toàn bộ lũy thừa của $x$ thành $x^{g(k)}$ → **Bước 3:** Giải $g(k) = m$ (hoặc $g(k) = 0$ cho số hạng không chứa $x$), kiểm tra $k \in \mathbb{N}$ và $0 \le k \le n$ → **Bước 4:** Thay $k$ tính hệ số/số hạng.
- **Lưu ý quan trọng:** Cẩn thận phân biệt câu hỏi tìm **"hệ số"** (chỉ phần số) và tìm **"số hạng"** (gồm cả phần số và $x^m$).

#### Dạng 4: Tính tổng hệ số khai triển & Chứng minh đẳng thức tổ hợp
- **Nhận diện:** Tính tổng tất cả hệ số của $(ax + b)^n$ hoặc rút gọn tổng $\sum C_n^k p^{n-k} q^k$.
- **Các bước giải:** **Bước 1:** So sánh cấu trúc tổng cần tính với khai triển $(a + b)^n = \sum_{k=0}^{n} C_n^k a^{n-k} b^k$ để nhận diện đúng $a, b$ → **Bước 2:** Với tổng hệ số của $P(x)$, thay trực tiếp $x = 1$ (hoặc kết hợp $x = -1$ để tách riêng bậc chẵn/lẻ) → **Bước 3:** Thu gọn về lũy thừa $a, b$ đẹp nhất.
- **Lưu ý quan trọng:** VD: $C_n^0 + 2C_n^1 + 2^2 C_n^2 + \dots + 2^n C_n^n = (1 + 2)^n = 3^n$!

> **[Ví dụ minh họa]** **Đề bài:** Tìm số hạng không chứa $x$ trong khai triển $\left(2x^2 - \dfrac{1}{x}\right)^9$ với $x \ne 0$.
> - **Bước 1 (Viết số hạng tổng quát và gom lũy thừa $x$):** $T_{k+1} = C_9^k \cdot (2x^2)^{9-k} \cdot \left(-x^{-1}\right)^k = C_9^k \cdot 2^{9-k} \cdot (-1)^k \cdot x^{18 - 3k}$ (với $0 \le k \le 9,\; k \in \mathbb{N}$).
> - **Bước 2 (Tìm chỉ số $k$ ứng với số hạng không chứa $x$):** Số hạng không chứa $x$ tương ứng số mũ của $x$ bằng $0$: $18 - 3k = 0 \Leftrightarrow k = 6$ (thỏa mãn $0 \le 6 \le 9$).
> - **Bước 3 (Tính giá trị & Kết luận):** Thay $k = 6$ vào phần hệ số: $C_9^6 \cdot 2^{9-6} \cdot (-1)^6 = 84 \cdot 8 \cdot 1 = 672$. Vậy số hạng không chứa $x$ là $672$.""",
        "exercises": [
            {
                "source_label": "Ví dụ 1 · Quy nạp toán học",
                "prompt_markdown": r"Chứng minh rằng với mọi $n \in \mathbb{N}^*$, ta có $1 + 3 + 5 + \dots + (2n - 1) = n^2$.",
                "hint_markdown": r"Mấu chốt là thay nguyên tổng $k$ số hạng đầu bằng giả thiết quy nạp $k^2$.",
                "solution_markdown": r"""- Với $n = 1$: $\text{VT} = 1$, $\text{VP} = 1^2 = 1$ (đúng).
- Giả sử đẳng thức đúng với $n = k \ge 1$, tức là $1 + 3 + \dots + (2k - 1) = k^2$.
- Với $n = k + 1$: $1 + 3 + \dots + (2k - 1) + (2k + 1) = k^2 + 2k + 1 = (k + 1)^2$ (đúng).
Theo nguyên lí quy nạp, đẳng thức đúng với mọi $n \in \mathbb{N}^*$.""",
            },
            {
                "source_label": "Ví dụ 2 · Chứng minh chia hết bằng Quy nạp",
                "prompt_markdown": r"Chứng minh rằng với mọi số nguyên dương $n \in \mathbb{N}^*$, biểu thức $A_n = 7^n - 1$ luôn chia hết cho $6$.",
                "hint_markdown": r"Ở bước $n = k + 1$, tách $7^{k+1} - 1 = 7 \cdot 7^k - 1 = 7(7^k - 1) + 6$ để làm xuất hiện đúng giả thiết quy nạp $7^k - 1$.",
                "solution_markdown": r"""**Bước 1 (Bước cơ sở):**
Với $n = 1$: $A_1 = 7^1 - 1 = 6$, hiển nhiên chia hết cho $6$. Vậy mệnh đề đúng với $n = 1$.

**Bước 2 (Bước quy nạp):**
Giả sử mệnh đề đúng với $n = k \ge 1$, nghĩa là $A_k = 7^k - 1$ chia hết cho $6$.
Ta cần chứng minh $A_{k+1} = 7^{k+1} - 1$ cũng chia hết cho $6$. Thật vậy:
$$A_{k+1} = 7^{k+1} - 1 = 7 \cdot 7^k - 1 = 7(7^k - 1) + 6 = 7 A_k + 6.$$
Vì $A_k$ chia hết cho $6$ (theo giả thiết quy nạp) và $6$ chia hết cho $6$, nên $A_{k+1}$ chia hết cho $6$.

**Kết luận:** Theo nguyên lí quy nạp toán học, $7^n - 1$ luôn chia hết cho $6$ với mọi $n \in \mathbb{N}^*$.""",
            },
            {
                "source_label": "Ví dụ 3 · Chứng minh bất đẳng thức bằng Quy nạp (n ≥ 5)",
                "prompt_markdown": r"Chứng minh rằng với mọi số tự nhiên $n \ge 5$, ta luôn có bất đẳng thức $2^n > n^2$.",
                "hint_markdown": r"Kiểm tra bước cơ sở tại $n = 5$ (không phải $n = 1$); ở bước quy nạp dùng $2^{k+1} = 2\cdot 2^k > 2k^2$ rồi chứng minh $2k^2 > (k + 1)^2$ khi $k \ge 5$.",
                "solution_markdown": r"""**Bước 1 (Bước cơ sở tại $n = 5$):**
Với $n = 5$: $\text{VT} = 2^5 = 32$ và $\text{VP} = 5^2 = 25$. Vì $32 > 25$ nên bất đẳng thức đúng với $n = 5$.

**Bước 2 (Bước quy nạp):**
Giả sử bất đẳng thức đúng với $n = k \ge 5$, tức là $2^k > k^2$.
Xét $n = k + 1$, ta có:
$$2^{k+1} = 2 \cdot 2^k > 2k^2.$$
Xét hiệu $2k^2 - (k + 1)^2 = k^2 - 2k - 1 = (k - 1)^2 - 2$.
Vì $k \ge 5$ nên $k - 1 \ge 4 \Rightarrow (k - 1)^2 - 2 \ge 16 - 2 = 14 > 0$, tức là $2k^2 > (k + 1)^2$.
Từ đó suy ra $2^{k+1} > (k + 1)^2$.

**Kết luận:** Theo nguyên lí quy nạp toán học, $2^n > n^2$ đúng với mọi $n \in \mathbb{N}, n \ge 5$.""",
            },
            {
                "source_label": "Ví dụ 4 · Tìm n và hệ số x⁶ trong Nhị thức Newton",
                "prompt_markdown": r"Cho khai triển $\left(x^2 + \dfrac{2}{x}\right)^n$ ($x \ne 0$, $n \in \mathbb{N}^*$), biết tổng các hệ số tổ hợp $C_n^0 + C_n^1 + \dots + C_n^n = 512$. Tìm $n$ và tìm hệ số của $x^6$ trong khai triển đó.",
                "hint_markdown": r"Dùng đồng nhất thức $C_n^0 + C_n^1 + \dots + C_n^n = 2^n$ để tìm ngay $n = 9$, sau đó viết số hạng tổng quát $T_{k+1}$ và giải số mũ bằng $6$.",
                "solution_markdown": r"""**Bước 1: Tìm số nguyên dương $n$.**
Theo tính chất Nhị thức Newton, $C_n^0 + C_n^1 + \dots + C_n^n = 2^n$.
Do đó $2^n = 512 = 2^9 \Rightarrow n = 9$.

**Bước 2: Viết số hạng tổng quát của khai triển $\left(x^2 + \dfrac{2}{x}\right)^9$.**
$$T_{k+1} = C_9^k \cdot (x^2)^{9-k} \cdot \left(2x^{-1}\right)^k = C_9^k \cdot 2^k \cdot x^{18 - 3k} \qquad (0 \le k \le 9,\; k \in \mathbb{N}).$$

**Bước 3: Tìm hệ số của $x^6$.**
Số hạng chứa $x^6$ ứng với $18 - 3k = 6 \Leftrightarrow 3k = 12 \Leftrightarrow k = 4$ (thỏa mãn).
Vậy hệ số của $x^6$ trong khai triển là:
$$C_9^4 \cdot 2^4 = 126 \cdot 16 = 2\,016.$$""",
            },
        ],
        "quiz": [
            _mc(
                r"Số số hạng trong khai triển $(2x + 3)^{10}$ là:",
                [r"$10$", r"$11$", r"$9$", r"$12$"],
                1,
                r"Khai triển bậc $n = 10$ có $n + 1 = 11$ số hạng.",
            ),
            _mc(
                r"Tổng $C_6^0 + C_6^1 + C_6^2 + \dots + C_6^6$ bằng:",
                [r"$32$", r"$64$", r"$128$", r"$36$"],
                1,
                r"Tổng các hệ số tổ hợp bằng $2^6 = 64$.",
            ),
            _mc(
                r"Số hạng tổng quát trong khai triển $(x - 2)^8$ là:",
                [r"$C_8^k x^{8-k} 2^k$", r"$C_8^k x^{8-k} (-2)^k$", r"$C_8^k x^k 2^{8-k}$", r"$C_8^k (-x)^k$"],
                1,
                r"$T_{k+1} = C_8^k x^{8-k} (-2)^k$.",
            ),
            _mc(
                r"Để chứng minh mệnh đề đúng với mọi số tự nhiên $n \ge 3$ bằng quy nạp, bước cơ sở cần kiểm tra tại:",
                [r"$n = 0$", r"$n = 1$", r"$n = 2$", r"$n = 3$"],
                3,
                r"Bước cơ sở kiểm tra tại giá trị nhỏ nhất $n_0 = 3$.",
            ),
            _tf(
                r"Xét khai triển $\left(x + \dfrac{2}{x}\right)^6$ với $x \ne 0$. Xét tính đúng sai:",
                [
                    r"Khai triển có tất cả $7$ số hạng.",
                    r"Số hạng tổng quát là $C_6^k \cdot 2^k \cdot x^{6 - 2k}$.",
                    r"Số hạng không chứa $x$ ứng với $k = 3$.",
                    r"Số hạng không chứa $x$ có giá trị bằng $80$.",
                ],
                [True, True, True, False],
                r"a) Đúng; b) Đúng; c) Đúng ($6 - 2k = 0 \Leftrightarrow k = 3$); d) Sai ($C_6^3 \cdot 2^3 = 20 \cdot 8 = 160$).",
            ),
            _sa(
                r"Tìm số hạng không chứa $x$ trong khai triển $\left(x + \dfrac{2}{x}\right)^6$ ($x \ne 0$).",
                ["160"],
                160.0,
                r"Ứng với $k = 3$: $C_6^3 \cdot 2^3 = 20 \cdot 8 = 160$.",
            ),
            _sa(
                r"Tính tổng tất cả các hệ số trong khai triển $(3x - 1)^7$.",
                ["128"],
                128.0,
                r"Thay $x = 1$ được $(3 - 1)^7 = 2^7 = 128$.",
            ),
        ],
    },

    # =========================================================================
    # CHUYÊN ĐỀ LỰA CHỌN 10.3: BA ĐƯỜNG CONIC VÀ ỨNG DỤNG
    # =========================================================================
    {
        "id": "math-10-lc-3",
        "subject_id": "math",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chuyên đề lựa chọn Toán 10",
        "title": "Chuyên đề 10.3: Ba đường Conic và Ứng dụng",
        "summary": "Định nghĩa thống nhất qua tiêu điểm, đường chuẩn, tâm sai e và ứng dụng quang học – thiên văn của Elip, Hypebol, Parabol.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 130,
        "theory_markdown": r"""### 1. Mục tiêu (Yêu cầu cần đạt)

> **[Mục tiêu]** Sau chuyên đề lựa chọn này, học sinh nắm vững và vận dụng được:
> - Hiểu định nghĩa thống nhất của ba đường conic (Elip, Hypebol, Parabol) thông qua tiêu điểm $F$, đường chuẩn $\Delta$ và tâm sai $e$ ($\dfrac{MF}{d(M, \Delta)} = e$).
> - Xác định chính xác tâm sai $e$, phương trình các đường chuẩn $\Delta$ và công thức bán kính qua tiêu ($MF_1, MF_2, MF$) của từng đường conic từ phương trình chính tắc.
> - Giải được các bài toán tìm điểm trên conic thỏa mãn điều kiện về bán kính qua tiêu và khoảng cách tới đường chuẩn.
> - Vận dụng tính chất quang học (hội tụ tia sáng/sóng) và thiên văn (điểm cận nhật, viễn nhật, quỹ đạo hành tinh, chảo parabol) của ba đường conic vào thực tế.

![Định nghĩa thống nhất ba đường Conic: Elip (e < 1), Parabol (e = 1), Hypebol (e > 1) với tiêu điểm và đường chuẩn](/diagrams/math/math-10-lc-3.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** Cả ba đường Elip, Parabol và Hypebol đều là những mặt cắt phẳng của một mặt nón tròn xoay — và kỳ diệu hơn, chúng tuân theo **đúng một quy luật hình học thống nhất duy nhất**: tập hợp mọi điểm $M$ có tỉ số khoảng cách tới tiêu điểm cố định $F$ chia cho khoảng cách tới đường chuẩn cố định $\Delta$ ($F \notin \Delta$) bằng hằng số dương $e$ gọi là **tâm sai** ($\dfrac{MF}{d(M, \Delta)} = e$)! Khi $0 < e < 1$, lực hút tiêu điểm kéo đường cong khép kín thành **Elip**; khi $e = 1$, hai khoảng cách cân bằng tạo thành **Parabol**; khi $e > 1$, đường cong mở hẳn thành hai nhánh **Hypebol**.

> **[Công thức trọng tâm]** Tại sao công thức **bán kính qua tiêu** ($MF_1 = a + ex$, $MF_2 = a - ex$ với Elip) lại cực kỳ lợi hại? Thay vì phải tính căn bậc hai $\sqrt{(x + c)^2 + y^2}$ rất cồng kềnh, bán kính qua tiêu rút gọn khoảng cách tới tiêu điểm thành **hàm bậc nhất siêu gọn chỉ theo hoành độ $x$**! Đối với Elip, $e = \dfrac{c}{a} \in (0; 1)$ đo độ "dẹt" của quỹ đạo: $e$ càng gần $0$ thì elip càng gần hình tròn (Trái Đất có $e \approx 0{,}017$), còn $e$ càng gần $1$ thì elip càng kéo dài dẹt (sao chổi Halley có $e \approx 0{,}967$).

**Định nghĩa thống nhất ba đường Conic qua tiêu điểm $F$, đường chuẩn $\Delta$ và tâm sai $e$:**
$$\dfrac{MF}{d(M, \Delta)} = e \qquad \text{(Elip: } 0 < e < 1;\; \text{Parabol: } e = 1;\; \text{Hypebol: } e > 1\text{)}$$

**Tâm sai, đường chuẩn và bán kính qua tiêu của Elip ($\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} = 1,\; a > b > 0$):**
$$e = \dfrac{c}{a} < 1 \qquad;\qquad \Delta_{1,2}: x = \pm\dfrac{a}{e} \qquad;\qquad MF_1 = a + ex,\;\; MF_2 = a - ex$$

**Tâm sai, đường chuẩn và bán kính qua tiêu của Hypebol ($\dfrac{x^2}{a^2} - \dfrac{y^2}{b^2} = 1$):**
$$e = \dfrac{c}{a} > 1 \qquad;\qquad \Delta_{1,2}: x = \pm\dfrac{a}{e} \qquad;\qquad MF_1 = \lvert a + ex\rvert,\;\; MF_2 = \lvert a - ex\rvert$$

**Tâm sai, đường chuẩn và bán kính qua tiêu của Parabol ($y^2 = 2px,\; p > 0$):**
$$e = 1 \qquad;\qquad \Delta: x = -\dfrac{p}{2} \qquad;\qquad MF = x + \dfrac{p}{2}$$

| Đường conic chính tắc | Liên hệ $a, b, c, p$ | Tâm sai $e$ | Đường chuẩn $\Delta$ | Bán kính qua tiêu tại $M(x; y)$ |
| :--- | :--- | :--- | :--- | :--- |
| Elip: $\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} = 1$ | $c = \sqrt{a^2 - b^2}$ | $e = \dfrac{c}{a} \in (0; 1)$ | $x = -\dfrac{a}{e}$ (ứng $F_1$), $x = \dfrac{a}{e}$ (ứng $F_2$) | $MF_1 = a + ex;\; MF_2 = a - ex$ |
| Hypebol: $\dfrac{x^2}{a^2} - \dfrac{y^2}{b^2} = 1$ | $c = \sqrt{a^2 + b^2}$ | $e = \dfrac{c}{a} > 1$ | $x = -\dfrac{a}{e}$ (ứng $F_1$), $x = \dfrac{a}{e}$ (ứng $F_2$) | $MF_1 = \lvert a + ex\rvert;\; MF_2 = \lvert a - ex\rvert$ |
| Parabol: $y^2 = 2px$ | Tham số tiêu $p > 0$ | $e = 1$ | $x = -\dfrac{p}{2}$ (ứng $F\left(\dfrac{p}{2}; 0\right)$) | $MF = x + \dfrac{p}{2}$ |

### 3. Bẫy thường gặp, Mẹo giải nhanh & Ứng dụng thực tế

> **[Bẫy & Sai lầm thường gặp]**
> - **Bẫy 1 (Đảo nhầm dấu giữa $MF_1$ và $MF_2$ trên Elip):** Vì $F_1(-c; 0)$ nằm bên trái ($x < 0$) nên khi điểm $M(x; y)$ đi sang phải ($x > 0$), khoảng cách $MF_1$ phải **tăng lên**, tức là $MF_1 = a + ex$, còn $MF_2 = a - ex$! **Phản chứng:** tại đỉnh phải $A_2(a; 0)$, $MF_1 = a + ea = a + c$ và $MF_2 = a - c$ — hoàn toàn trùng khớp hình vẽ!
> - **Bẫy 2 (Bỏ mất trị tuyệt đối ở bán kính qua tiêu của Hypebol):** Trên nhánh phải của Hypebol ($x \ge a$), $ex = \dfrac{c}{a}x \ge c > a$ nên $a - ex < 0$! Nếu quên trị tuyệt đối $\lvert a - ex\rvert$ sẽ cho ra khoảng cách âm (vô lí!). Trên nhánh phải: $MF_1 = ex + a$ và $MF_2 = ex - a$.
> - **Bẫy 3 (Nhầm công thức đường chuẩn $x = \pm\dfrac{a}{e}$ thành $x = \pm ae$):** Hãy kiểm chứng bằng vị trí hình học: đường chuẩn luôn nằm **ngoài** elip ($\dfrac{a}{e} = \dfrac{a^2}{c} > a$ vì $e < 1$), còn $ae = c$ chính là tọa độ tiêu điểm nằm **trong** elip!
> - **Bẫy 4 (Đặt sai hệ trục khi tính chảo Parabol):** Trong công thức chuẩn $y^2 = 2px$, trục đối xứng là trục $Ox$, độ sâu chảo là hoành độ $x$, còn **nửa đường kính miệng chảo** là tung độ $y$ (rất nhiều bạn thay nguyên đường kính miệng chảo vào $y$ dẫn đến sai $p$ gấp $4$ lần!).

> **[Mẹo giải nhanh]**
> - **Kiểm chứng tức thì tổng/hiệu bán kính qua tiêu:** Sau khi tính $MF_1, MF_2$, cộng lại (với Elip) phải ra đúng **$2a$**; lấy trị tuyệt đối hiệu (với Hypebol) phải ra đúng **$2a$**!
> - **Mẹo nhớ khoảng cách cận nhật / viễn nhật trong thiên văn:** Hành tinh bay theo quỹ đạo elip quanh Mặt Trời ở tiêu điểm $F_2$: khoảng cách gần nhất (cận nhật) là **$d_{\min} = a - c = a(1 - e)$**, khoảng cách xa nhất (viễn nhật) là **$d_{\max} = a + c = a(1 + e)$**. Cộng hai giá trị chia đôi ra ngay $a$, trừ nhau chia đôi ra ngay $c$!
> - **Nhớ nhanh 3 tính chất quang học:** *Parabol* biến chùm song song $\leftrightarrow$ hội tụ tại $1$ điểm $F$; *Elip* phát từ $F_1 \to$ hội tụ tại $F_2$; *Hypebol* tia hướng về $F_1 \to$ phản xạ đi qua $F_2$.

> **[Ứng dụng thực tế]** Ba đường conic tạo nên vô số công trình và thiết bị đỉnh cao: **Thiên văn học** (định luật Kepler I khẳng định mọi hành tinh chuyển động trên quỹ đạo elip nhận Mặt Trời là một tiêu điểm; sao chổi không chu kỳ bay theo quỹ đạo parabol/hypebol); **Viễn thông & Năng lượng** (chảo parabol thu sóng vệ tinh, kính thiên văn vô tuyến, gương parabol hội tụ ánh nắng phát điện); **Y học** (máy tán sỏi thận dùng buồng phản xạ elip đặt nguồn sóng xung kích tại $F_1$ và viên sỏi tại $F_2$ để phá vỡ sỏi mà không cần phẫu thuật).

### 4. Phân dạng toán & Phương pháp giải

#### Dạng 1: Xác định tâm sai $e$, đường chuẩn $\Delta$ và bán kính qua tiêu
- **Nhận diện:** Cho phương trình Elip, Hypebol hoặc Parabol (chính tắc hoặc chưa chuẩn hóa), yêu cầu tìm $e, \Delta, MF_1, MF_2$.
- **Các bước giải:** **Bước 1:** Đưa phương trình về dạng chính tắc để đọc $a, b$ (rồi tính $c = \sqrt{a^2 - b^2}$ cho Elip, $c = \sqrt{a^2 + b^2}$ cho Hypebol) hoặc $p$ (cho Parabol) → **Bước 2:** Tính $e = \dfrac{c}{a}$ và phương trình đường chuẩn $x = \pm\dfrac{a}{e} = \pm\dfrac{a^2}{c}$ (hoặc $x = -\dfrac{p}{2}$) → **Bước 3:** Thay hoành độ $x_M$ vào công thức bán kính qua tiêu và kiểm tra lại bằng $MF_1 \pm MF_2 = 2a$.
- **Lưu ý quan trọng:** Khoảng cách giữa hai đường chuẩn của Elip hoặc Hypebol bằng $\dfrac{2a}{e} = \dfrac{2a^2}{c}$.

#### Dạng 2: Tìm điểm $M(x; y)$ trên Conic thỏa điều kiện bán kính qua tiêu
- **Nhận diện:** Cho $(E), (H)$ hoặc $(P)$, tìm tọa độ điểm $M$ thỏa mãn $MF_1 = k\cdot MF_2$, $MF_1 - MF_2 = d$, $\widehat{F_1 M F_2} = 90^\circ$ hoặc $MF = d$.
- **Các bước giải:** **Bước 1:** Tính $a, b, c, e$ (hoặc $p$) và biểu diễn $MF_1, MF_2$ (hoặc $MF$) theo ẩn duy nhất $x_M$ → **Bước 2:** Thay vào điều kiện đề bài để giải phương trình bậc nhất/bậc hai tìm $x_M$ (nhớ kiểm tra miền hoành độ của conic: $\lvert x_M\rvert \le a$ với Elip, $\lvert x_M\rvert \ge a$ với Hypebol, $x_M \ge 0$ với Parabol) → **Bước 3:** Thay $x_M$ vào phương trình conic để tìm $y_M$ (thường có $2$ điểm đối xứng qua $Ox$!).
- **Lưu ý quan trọng:** Với điều kiện $\widehat{F_1 M F_2} = 90^\circ$, kết hợp $MF_1^2 + MF_2^2 = F_1 F_2^2 = 4c^2$ và $MF_1 + MF_2 = 2a$ cực kỳ nhanh!

#### Dạng 3: Lập phương trình Conic từ yếu tố tiêu điểm, đường chuẩn, tâm sai
- **Nhận diện:** Biết tâm sai $e$ cùng $1$ yếu tố khác (tiêu cự $2c$, phương trình đường chuẩn, điểm đi qua), lập phương trình chính tắc.
- **Các bước giải:** **Bước 1:** Nhận diện loại conic từ giá trị tâm sai ($e < 1$: Elip; $e = 1$: Parabol; $e > 1$: Hypebol) → **Bước 2:** Thiết lập hệ $2$ phương trình theo $a, c$ (từ $e = \dfrac{c}{a}$ và đường chuẩn $\dfrac{a}{e} = k$ hoặc điểm đi qua) → **Bước 3:** Tìm $a^2, c^2$, suy ra $b^2$ rồi viết phương trình chính tắc.
- **Lưu ý quan trọng:** Khi biết đường chuẩn $x = \pm d$ và tiêu điểm $(\pm c; 0)$ thì nhân lại có ngay $a^2 = c\cdot d$!

#### Dạng 4: Bài toán ứng dụng thực tế (Chảo Parabol, Quỹ đạo Thiên văn, Kiến trúc)
- **Nhận diện:** Tính vị trí đặt bộ thu sóng chảo parabol, tìm khoảng cách cận nhật/viễn nhật và tâm sai quỹ đạo vệ tinh/hành tinh.
- **Các bước giải:** **Bước 1:** Chọn hệ trục $Oxy$ chuẩn (gốc $O$ tại đỉnh chảo cho Parabol; gốc $O$ tại tâm quỹ đạo cho Elip) → **Bước 2:** Xác định tọa độ điểm mép (nhớ lấy **nửa** bề rộng miệng chảo!) hoặc lập hệ $a - c = d_{\min}, a + c = d_{\max}$ → **Bước 3:** Giải tìm tham số $p$ (bộ thu đặt cách đỉnh $\dfrac{p}{2}$) hoặc $a, b, c, e$ và kiểm tra đơn vị.
- **Lưu ý quan trọng:** Trong thiên văn học, luôn đọc kỹ xem đề cho khoảng cách đến **tâm Trái Đất** hay độ cao tính từ **mặt đất** (nếu từ mặt đất phải cộng thêm bán kính Trái Đất $R_{\text{TĐ}}$!).

> **[Ví dụ minh họa]** **Đề bài:** Cho elip $(E): \dfrac{x^2}{25} + \dfrac{y^2}{9} = 1$ và điểm $M(x_M; y_M) \in (E)$ có hoành độ $x_M = \dfrac{5}{2}$. Tính tâm sai $e$, phương trình hai đường chuẩn và hai bán kính qua tiêu $MF_1, MF_2$.
> - **Bước 1 (Xác định $a, b, c$ và tâm sai $e$):** Ta có $a = 5$, $b = 3 \Rightarrow c = \sqrt{25 - 9} = 4$. Vậy tâm sai $e = \dfrac{c}{a} = \dfrac{4}{5} = 0{,}8$.
> - **Bước 2 (Viết phương trình hai đường chuẩn):** Đường chuẩn ứng với hai tiêu điểm là $x = \pm\dfrac{a}{e} = \pm\dfrac{5}{4/5} = \pm\dfrac{25}{4} = \pm 6{,}25$.
> - **Bước 3 (Tính bán kính qua tiêu & Kiểm chứng):** $MF_1 = a + ex_M = 5 + \dfrac{4}{5}\cdot\dfrac{5}{2} = 7$ và $MF_2 = a - ex_M = 5 - 2 = 3$. Kiểm tra lại: $MF_1 + MF_2 = 7 + 3 = 10 = 2a$ (khớp hoàn toàn!).""",
        "exercises": [
            {
                "source_label": "Ví dụ 1 · Parabol",
                "prompt_markdown": r"Cho parabol $(P): y^2 = 8x$. Tìm tiêu điểm $F$, đường chuẩn $\Delta$ và khoảng cách từ điểm $M(2; 4) \in (P)$ đến tiêu điểm $F$.",
                "hint_markdown": r"Công thức $MF = x_M + \frac{p}{2}$ nhanh và ít sai hơn tính trực tiếp khoảng cách hai điểm $M$ và $F$.",
                "solution_markdown": r"""Ta có $2p = 8 \Rightarrow p = 4 \Rightarrow \dfrac{p}{2} = 2$.
Vậy tiêu điểm $F(2; 0)$, đường chuẩn $\Delta: x = -2$.
Bán kính qua tiêu tại $M(2; 4)$: $MF = x_M + \dfrac{p}{2} = 2 + 2 = 4$.""",
            },
            {
                "source_label": "Ví dụ 2 · Tìm điểm trên Elip qua bán kính qua tiêu",
                "prompt_markdown": r"Cho elip $(E): \dfrac{x^2}{16} + \dfrac{y^2}{12} = 1$ có hai tiêu điểm $F_1(-c; 0)$ và $F_2(c; 0)$. Tìm tọa độ tất cả các điểm $M \in (E)$ thỏa mãn $MF_1 - MF_2 = 2$.",
                "hint_markdown": r"Thay trực tiếp công thức bán kính qua tiêu $MF_1 = a + ex_M$ và $MF_2 = a - ex_M$ để rút gọn hiệu $MF_1 - MF_2 = 2ex_M$ cực nhanh.",
                "solution_markdown": r"""**Bước 1: Xác định các tham số $a, b, c, e$ của elip $(E)$.**
Ta có $a^2 = 16 \Rightarrow a = 4$, $b^2 = 12 \Rightarrow c = \sqrt{16 - 12} = 2$, suy ra tâm sai $e = \dfrac{c}{a} = \dfrac{2}{4} = \dfrac{1}{2}$.

**Bước 2: Tìm hoành độ $x_M$ từ điều kiện bán kính qua tiêu.**
Với $M(x_M; y_M) \in (E)$, ta có $MF_1 = 4 + \dfrac{1}{2}x_M$ và $MF_2 = 4 - \dfrac{1}{2}x_M$.
Theo đề bài:
$$MF_1 - MF_2 = 2 \Leftrightarrow \left(4 + \dfrac{1}{2}x_M\right) - \left(4 - \dfrac{1}{2}x_M\right) = 2 \Leftrightarrow x_M = 2 \quad (\text{thỏa } \lvert x_M\rvert \le 4).$$

**Bước 3: Tìm tung độ $y_M$ và kết luận.**
Thay $x_M = 2$ vào phương trình $(E)$:
$$\dfrac{2^2}{16} + \dfrac{y_M^2}{12} = 1 \Leftrightarrow \dfrac{y_M^2}{12} = \dfrac{3}{4} \Leftrightarrow y_M^2 = 9 \Leftrightarrow y_M = \pm 3.$$
Vậy có hai điểm thỏa mãn yêu cầu là $M_1(2; 3)$ và $M_2(2; -3)$.""",
            },
            {
                "source_label": "Ví dụ 3 · Tâm sai, đường chuẩn & bán kính qua tiêu của Hypebol",
                "prompt_markdown": r"Cho hypebol $(H): \dfrac{x^2}{9} - \dfrac{y^2}{16} = 1$. Tìm tâm sai $e$, phương trình hai đường chuẩn và hai bán kính qua tiêu của điểm $M\left(5; \dfrac{16}{3}\right) \in (H)$.",
                "hint_markdown": r"Luôn giữ dấu trị tuyệt đối trong công thức $MF_1 = \lvert a + ex\rvert$, $MF_2 = \lvert a - ex\rvert$ của Hypebol rồi kiểm tra lại bằng $\lvert MF_1 - MF_2\rvert = 2a$.",
                "solution_markdown": r"""**Bước 1: Tính $a, b, c$, tâm sai và đường chuẩn.**
Từ phương trình $(H)$: $a^2 = 9 \Rightarrow a = 3$; $b^2 = 16 \Rightarrow b = 4$.
Suy ra $c = \sqrt{a^2 + b^2} = \sqrt{9 + 16} = 5$.
- Tâm sai của hypebol: $e = \dfrac{c}{a} = \dfrac{5}{3} > 1$.
- Phương trình hai đường chuẩn: $x = \pm\dfrac{a}{e} = \pm\dfrac{9}{5} = \pm 1{,}8$.

**Bước 2: Tính hai bán kính qua tiêu tại $M\left(5; \dfrac{16}{3}\right)$.**
- $MF_1 = \lvert a + ex_M\rvert = \left\lvert 3 + \dfrac{5}{3}\cdot 5\right\rvert = 3 + \dfrac{25}{3} = \dfrac{34}{3}$.
- $MF_2 = \lvert a - ex_M\rvert = \left\lvert 3 - \dfrac{5}{3}\cdot 5\right\rvert = \left\lvert -\dfrac{16}{3}\right\rvert = \dfrac{16}{3}$.

*(Kiểm tra ngược: $\lvert MF_1 - MF_2\rvert = \dfrac{34}{3} - \dfrac{16}{3} = 6 = 2a$, hoàn toàn chính xác.)*""",
            },
            {
                "source_label": "Ví dụ 4 · Ứng dụng Thiên văn (Quỹ đạo vệ tinh nhân tạo)",
                "prompt_markdown": r"Một vệ tinh nhân tạo bay quanh Trái Đất theo một quỹ đạo elip nhận tâm Trái Đất làm một tiêu điểm. Khoảng cách gần nhất từ vệ tinh tới tâm Trái Đất (điểm cận địa) là $7\,000\text{ km}$ và khoảng cách xa nhất (điểm viễn địa) là $13\,000\text{ km}$. Hãy tính độ dài bán trục lớn $a$, bán trục nhỏ $b$ và tâm sai $e$ của quỹ đạo elip đó.",
                "hint_markdown": r"Khoảng cách gần nhất tới tiêu điểm là $a - c$ và xa nhất là $a + c$; cộng hai phương trình để tìm ngay $a$, trừ nhau để tìm $c$.",
                "solution_markdown": r"""**Bước 1: Thiết lập hệ phương trình cho $a$ và $c$.**
Gọi $a, b, c$ lần lượt là bán trục lớn, bán trục nhỏ và nửa tiêu cự của quỹ đạo elip. Theo đề bài:
- Khoảng cách cận địa: $a - c = 7\,000\text{ (km)}$.
- Khoảng cách viễn địa: $a + c = 13\,000\text{ (km)}$.

**Bước 2: Tính $a, c, b$ và tâm sai $e$.**
- Cộng hai phương trình: $2a = 20\,000 \Rightarrow a = 10\,000\text{ (km)}$.
- Trừ hai phương trình: $2c = 6\,000 \Rightarrow c = 3\,000\text{ (km)}$.
- Tâm sai của quỹ đạo: $e = \dfrac{c}{a} = \dfrac{3\,000}{10\,000} = 0{,}3$.
- Độ dài bán trục nhỏ: $b = \sqrt{a^2 - c^2} = \sqrt{10\,000^2 - 3\,000^2} = 1\,000\sqrt{91} \approx 9\,539{,}4\text{ (km)}$.""",
            },
        ],
        "quiz": [
            _mc(
                r"Đường conic có tâm sai $e = 1$ là:",
                [r"Elip", r"Hypebol", r"Parabol", r"Đường tròn"],
                2,
                r"Tâm sai $e = 1$ đặc trưng cho Parabol.",
            ),
            _mc(
                r"Cho elip $\dfrac{x^2}{25} + \dfrac{y^2}{9} = 1$. Tâm sai của elip bằng:",
                [r"$\dfrac{3}{5}$", r"$\dfrac{4}{5}$", r"$\dfrac{5}{4}$", r"$\dfrac{4}{3}$"],
                1,
                r"$a = 5, b = 3 \Rightarrow c = \sqrt{25 - 9} = 4 \Rightarrow e = \dfrac{c}{a} = \dfrac{4}{5}$.",
            ),
            _mc(
                r"Đường chuẩn của parabol $y^2 = 6x$ là:",
                [r"$x = -\dfrac{3}{2}$", r"$x = \dfrac{3}{2}$", r"$x = -3$", r"$y = -\dfrac{3}{2}$"],
                0,
                r"$2p = 6 \Rightarrow p = 3 \Rightarrow$ đường chuẩn $x = -\dfrac{p}{2} = -\dfrac{3}{2}$.",
            ),
            _mc(
                r"Một hành tinh chuyển động theo quỹ đạo elip có bán trục lớn $a$ và tiêu cự $2c$ quanh Mặt Trời ở một tiêu điểm. Khoảng cách gần nhất từ hành tinh đến Mặt Trời là:",
                [r"$a + c$", r"$a - c$", r"$2a - c$", r"$b$"],
                1,
                r"Điểm cận nhật ứng với khoảng cách $a - c$.",
            ),
            _tf(
                r"Cho elip $(E): \dfrac{x^2}{100} + \dfrac{y^2}{36} = 1$. Xét tính đúng sai:",
                [
                    r"Độ dài bán trục lớn là $a = 10$ và bán trục nhỏ là $b = 6$.",
                    r"Tiêu cự của elip là $16$.",
                    r"Tâm sai của elip là $e = 0{,}8$.",
                    r"Một đường chuẩn của elip là $x = 12$.",
                ],
                [True, True, True, False],
                r"a) Đúng; b) Đúng ($c = 8 \Rightarrow 2c = 16$); c) Đúng ($e = 8/10 = 0{,}8$); d) Sai ($\dfrac{a}{e} = \dfrac{10}{0{,}8} = 12{,}5$).",
            ),
            _sa(
                r"Tính tâm sai $e$ của elip $\dfrac{x^2}{100} + \dfrac{y^2}{36} = 1$ (viết dưới dạng số thập phân).",
                ["0.8", "0,8"],
                0.8,
                r"$a = 10, b = 6 \Rightarrow c = 8 \Rightarrow e = \dfrac{8}{10} = 0{,}8$.",
            ),
            _sa(
                r"Một chảo thu sóng parabol có mặt cắt là parabol $y^2 = 2px$. Biết miệng chảo rộng $120\text{ cm}$ ($y \in [-60; 60]$) và sâu $30\text{ cm}$ ($x = 30$ tại mép). Hỏi bộ thu sóng đặt tại tiêu điểm cách đỉnh chảo bao nhiêu cm?",
                ["30"],
                30.0,
                r"Thay $(30; 60)$ vào $y^2 = 2px \Rightarrow 3600 = 60p \Rightarrow p = 60 \Rightarrow \dfrac{p}{2} = 30\text{ cm}$.",
                unit="cm",
            ),
        ],
    },
]
