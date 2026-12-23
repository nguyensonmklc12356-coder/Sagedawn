"""
Tài liệu học tập Toán 11 — Chương trình GDPT 2018 (12 Chuyên đề: 9 Chuyên đề chính + 3 Chuyên đề lựa chọn).
Chuẩn hóa LaTeX/KaTeX, gồm Lý thuyết cốt lõi, Ví dụ minh họa và Bài tập tự luyện Định dạng 2025.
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


MATH_11_TOPICS: List[LessonSpec] = [
    # =========================================================================
    # CHUYÊN ĐỀ 1: HÀM SỐ LƯỢNG GIÁC VÀ PHƯƠNG TRÌNH LƯỢNG GIÁC
    # =========================================================================
    {
        "id": "math-11-ch1-luong-giac",
        "subject_id": "math",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chuyên đề 1: Hàm số lượng giác và Phương trình lượng giác",
        "title": "Hàm số lượng giác và Phương trình lượng giác",
        "summary": "Độ & radian, công thức lượng giác, tính chất hàm số lượng giác và phương trình lượng giác cơ bản.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 101,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Sau khi học xong chuyên đề này, em sẽ làm chủ toàn bộ nền tảng lượng giác lớp 11:
> - Chuyển đổi thành thạo giữa đơn vị độ và radian; tính độ dài cung tròn $l = R\alpha$ và xác định dấu các giá trị lượng giác trên $4$ góc phần tư của đường tròn lượng giác.
> - Vận dụng linh hoạt hệ thống công thức lượng giác (cung liên kết, công thức cộng, nhân đôi, hạ bậc, tích thành tổng và tổng thành tích) để tính toán và rút gọn biểu thức.
> - Nắm chắc tập xác định, tập giá trị, tính chẵn lẻ, chu kì tuần hoàn và dáng điệu đồ thị của $4$ hàm số lượng giác cơ bản ($y = \sin x$, $y = \cos x$, $y = \tan x$, $y = \cot x$).
> - Giải thành thạo phương trình lượng giác cơ bản, đếm nghiệm trên đoạn $[a; b]$ và vận dụng hàm điều hòa vào các bài toán thực tế.

![Sơ đồ trực quan: Đường tròn lượng giác và đồ thị sóng hàm sin, cos](/diagrams/math/math-11-ch1-luong-giac.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** **Cầu nối Hình học – Giải tích trên đường tròn lượng giác:** Xét đường tròn đơn vị tâm $O(0; 0)$, bán kính $R = 1$. Khi điểm $M$ quay ngược chiều kim đồng hồ tạo góc lượng giác $\alpha$ (tính bằng radian) so với tia $Ox$, tọa độ của nó chính là $M(\cos\alpha; \sin\alpha)$. Khi "trải" góc $\alpha$ theo thời gian trên trục hoành, tung độ của $M$ vạch nên sóng hình sin $y = \sin x$, còn hoành độ của $M$ vạch nên sóng côsin $y = \cos x$. Vì đường tròn có bán kính $1$ nên mọi giá trị $\sin x, \cos x$ luôn bị "nhốt" trong đoạn $[-1; 1]$, và cứ quay trọn $1$ vòng $2\pi$ thì vị trí lặp lại hoàn toàn — đó chính là bản chất của tính **tuần hoàn chu kì $2\pi$**!

#### 2.1. Đơn vị đo góc & Hệ thống công thức lượng giác

Liên hệ độ – radian và độ dài cung tròn bán kính $R$:
$$180^\circ = \pi\text{ rad}, \qquad l = R\cdot\alpha \quad (\alpha \text{ tính bằng rad})$$

Hệ thức lượng giác cơ bản và công thức nhân đôi:
$$\sin^2\alpha + \cos^2\alpha = 1, \qquad \sin 2\alpha = 2\sin\alpha\cos\alpha, \qquad \cos 2\alpha = 2\cos^2\alpha - 1 = 1 - 2\sin^2\alpha$$

Công thức hạ bậc và biến đổi tổng thành tích:
$$\sin^2\alpha = \frac{1 - \cos 2\alpha}{2}, \qquad \cos^2\alpha = \frac{1 + \cos 2\alpha}{2}, \qquad \sin u + \sin v = 2\sin\frac{u+v}{2}\cos\frac{u-v}{2}$$

| Nhóm công thức | Biểu thức chuẩn cần nắm vững | Điều kiện & Ghi chú nhanh |
| :--- | :--- | :--- |
| Hệ thức cơ bản | $\sin^2\alpha + \cos^2\alpha = 1$; $1 + \tan^2\alpha = \dfrac{1}{\cos^2\alpha}$; $1 + \cot^2\alpha = \dfrac{1}{\sin^2\alpha}$ | $\tan\alpha = \dfrac{\sin\alpha}{\cos\alpha}$ ($\cos\alpha \neq 0$); $\tan\alpha\cot\alpha = 1$ |
| Cung liên kết | Đối ($-\alpha$): $\cos(-\alpha) = \cos\alpha$; Bù ($\pi-\alpha$): $\sin(\pi-\alpha) = \sin\alpha$; Phụ ($\frac{\pi}{2}-\alpha$): $\sin(\frac{\pi}{2}-\alpha) = \cos\alpha$ | Khẩu quyết: *"Cos đối – Sin bù – Phụ chéo – Khác $\pi$ tan, cot"* |
| Công thức cộng | $\sin(a \pm b) = \sin a\cos b \pm \cos a\sin b$; $\cos(a \pm b) = \cos a\cos b \mp \sin a\sin b$ | $\tan(a \pm b) = \dfrac{\tan a \pm \tan b}{1 \mp \tan a\tan b}$ |
| Nhân đôi & Hạ bậc | $\sin 2a = 2\sin a\cos a$; $\cos 2a = \cos^2 a - \sin^2 a$; $\tan 2a = \dfrac{2\tan a}{1 - \tan^2 a}$ | Hạ bậc dùng ngay từ $\cos 2a$ để khử bình phương |
| Tích $\leftrightarrow$ Tổng | $\cos a\cos b = \dfrac{1}{2}[\cos(a-b)+\cos(a+b)]$; $\sin a\sin b = \dfrac{1}{2}[\cos(a-b)-\cos(a+b)]$ | $\sin a\cos b = \dfrac{1}{2}[\sin(a-b)+\sin(a+b)]$ |

#### 2.2. Hàm số lượng giác & Phương trình lượng giác cơ bản

| Hàm số | Tập xác định $D$ | Tập giá trị | Chẵn / Lẻ | Chu kì $T$ | Phương trình cơ bản ($k \in \mathbb{Z}$) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| $y = \sin x$ | $\mathbb{R}$ | $[-1; 1]$ | Hàm lẻ | $2\pi$ | $\sin x = \sin\alpha \Leftrightarrow x = \alpha + k2\pi$ hoặc $x = \pi - \alpha + k2\pi$ |
| $y = \cos x$ | $\mathbb{R}$ | $[-1; 1]$ | **Hàm chẵn** | $2\pi$ | $\cos x = \cos\alpha \Leftrightarrow x = \alpha + k2\pi$ hoặc $x = -\alpha + k2\pi$ |
| $y = \tan x$ | $\mathbb{R} \setminus \left\{\dfrac{\pi}{2} + k\pi \mid k \in \mathbb{Z}\right\}$ | $\mathbb{R}$ | Hàm lẻ | $\pi$ | $\tan x = \tan\alpha \Leftrightarrow x = \alpha + k\pi$ |
| $y = \cot x$ | $\mathbb{R} \setminus \{k\pi \mid k \in \mathbb{Z}\}$ | $\mathbb{R}$ | Hàm lẻ | $\pi$ | $\cot x = \cot\alpha \Leftrightarrow x = \alpha + k\pi$ |

> **[Công thức trọng tâm]** **Các trường hợp đặc biệt cho nghiệm gộp cực gọn ($k \in \mathbb{Z}$):**
> - $\sin x = 0 \Leftrightarrow x = k\pi$; $\sin x = 1 \Leftrightarrow x = \dfrac{\pi}{2} + k2\pi$; $\sin x = -1 \Leftrightarrow x = -\dfrac{\pi}{2} + k2\pi$.
> - $\cos x = 0 \Leftrightarrow x = \dfrac{\pi}{2} + k\pi$; $\cos x = 1 \Leftrightarrow x = k2\pi$; $\cos x = -1 \Leftrightarrow x = \pi + k2\pi$.
> - Chu kì hàm hợp tuyến tính: $y = A\sin(\omega x + \varphi)$ và $y = A\cos(\omega x + \varphi)$ có chu kì $T = \dfrac{2\pi}{\lvert \omega \rvert}$; còn $\tan(\omega x + \varphi)$ và $\cot(\omega x + \varphi)$ có chu kì $T = \dfrac{\pi}{\lvert \omega \rvert}$.

### 3. Phân dạng toán & Phương pháp giải chi tiết

#### Dạng 1: Tính giá trị lượng giác của góc & rút gọn biểu thức
- **Nhận diện:** Cho một giá trị lượng giác (ví dụ $\sin\alpha$) cùng miền góc phần tư, yêu cầu tính $\cos\alpha, \tan\alpha, \sin 2\alpha, \cos(\alpha \pm \beta)$.
- **Các bước giải:** Bước 1: Dựa vào miền của $\alpha$ (phần tư I, II, III hay IV) để chốt dấu của $\sin\alpha, \cos\alpha$ $\to$ Bước 2: Dùng $\sin^2\alpha + \cos^2\alpha = 1$ (hoặc $1 + \tan^2\alpha = \frac{1}{\cos^2\alpha}$) để tìm giá trị còn lại $\to$ Bước 3: Thay vào công thức nhân đôi, cộng hoặc hạ bậc.

#### Dạng 2: Tìm tập xác định, tính chẵn lẻ và GTLN – GTNN của hàm lượng giác
- **Nhận diện:** Hàm chứa mẫu số, căn bậc hai, $\tan u$, $\cot u$ hoặc biểu thức dạng $y = a\sin u + b$, $y = a\cos^2 u + b$.
- **Các bước giải:** Bước 1: Đặt đủ điều kiện mẫu $\neq 0$, trong căn $\ge 0$, $\cos u \neq 0$ (với $\tan u$), $\sin u \neq 0$ (với $\cot u$) $\to$ Bước 2: Dùng đánh giá $-1 \le \sin u \le 1$ (hoặc $0 \le \sin^2 u \le 1$) để chặn hai đầu $\to$ Bước 3: Kiểm tra dấu "$=$" xảy ra khi nào rồi kết luận.

#### Dạng 3: Giải phương trình lượng giác cơ bản & phương trình đưa về cơ bản
- **Nhận diện:** Phương trình dạng $\sin(ax+b) = m$, $\cos(ax+b) = m$, $\tan(ax+b) = m$, hoặc phương trình chứa $\sin x, \cos x$ cần dùng cung phụ/hạ bậc/nhân đôi.
- **Các bước giải:** Bước 1: Kiểm tra điều kiện có nghiệm ($\lvert m \rvert \le 1$ với $\sin, \cos$) và ĐKXĐ (với $\tan, \cot$) $\to$ Bước 2: Đưa $m$ về giá trị lượng giác cùng loại $\to$ Bước 3: Viết đủ các họ nghiệm theo $k \in \mathbb{Z}$, khi chia hệ số $a$ nhớ chia luôn cả đuôi $k2\pi$ (hoặc $k\pi$).

#### Dạng 4: Đếm nghiệm trên đoạn $[a; b]$ & Bài toán dao động điều hòa thực tế
- **Nhận diện:** Hỏi số nghiệm trong $[a; b]$ hoặc tìm thời điểm thủy triều, đu quay, con lắc đạt độ cao $h_0$.
- **Các bước giải:** Bước 1: Giải ra từng họ nghiệm $x = x_0 + kT$ $\to$ Bước 2: Giải bất phương trình kép $a \le x_0 + kT \le b$ để tìm các số nguyên $k$ $\to$ Bước 3: Thay từng $k$ để liệt kê nghiệm và kiểm tra xem các họ nghiệm có trùng nhau hay vi phạm ĐKXĐ không.

> **[Ví dụ minh họa]** **Đề bài:** Tìm tất cả các nghiệm của phương trình $\cos\left(2x + \dfrac{\pi}{4}\right) = -\dfrac{\sqrt{2}}{2}$ thuộc đoạn $[0; \pi]$.
> **Phân tích & Lời giải:**
> - **Bước 1:** Vì $-\dfrac{\sqrt{2}}{2} = \cos\dfrac{3\pi}{4}$, phương trình tương đương hai họ nghiệm ($k \in \mathbb{Z}$):
>   - Họ 1: $2x + \dfrac{\pi}{4} = \dfrac{3\pi}{4} + k2\pi \Leftrightarrow 2x = \dfrac{\pi}{2} + k2\pi \Leftrightarrow x = \dfrac{\pi}{4} + k\pi$.
>   - Họ 2: $2x + \dfrac{\pi}{4} = -\dfrac{3\pi}{4} + k2\pi \Leftrightarrow 2x = -\pi + k2\pi \Leftrightarrow x = -\dfrac{\pi}{2} + k\pi$.
> - **Bước 2:** Chặn nghiệm trên $[0; \pi]$:
>   - Với Họ 1: $0 \le \dfrac{\pi}{4} + k\pi \le \pi \Leftrightarrow -\dfrac{1}{4} \le k \le \dfrac{3}{4} \Rightarrow k = 0 \Rightarrow x = \dfrac{\pi}{4}$.
>   - Với Họ 2: $0 \le -\dfrac{\pi}{2} + k\pi \le \pi \Leftrightarrow \dfrac{1}{2} \le k \le \dfrac{3}{2} \Rightarrow k = 1 \Rightarrow x = \dfrac{\pi}{2}$.
> - **Kết luận:** Phương trình có đúng $2$ nghiệm trên $[0; \pi]$ là $x = \dfrac{\pi}{4}$ và $x = \dfrac{\pi}{2}$.

### 4. Sai lầm cần tránh, Mẹo giải nhanh & Ứng dụng

> **[Bẫy & Sai lầm thường gặp]**
> 1. **Trộn lẫn độ và radian trong cùng một công thức:** Viết $x = 30^\circ + k2\pi$ là sai hoàn toàn! Phải đồng nhất $30^\circ + k360^\circ$ hoặc $\dfrac{\pi}{6} + k2\pi$.
> 2. **Chia hệ số của $x$ nhưng quên chia chu kì $k2\pi$:** Từ $2x = \dfrac{\pi}{3} + k2\pi$ suy ra $x = \dfrac{\pi}{6} + k2\pi$ là mất nửa số nghiệm — kết quả đúng phải là $x = \dfrac{\pi}{6} + k\pi$.
> 3. **Bỏ qua điều kiện xác định hoặc dấu góc phần tư:** Khi $\dfrac{\pi}{2} < \alpha < \pi$ thì $\cos\alpha < 0$, nếu lấy dấu dương $\cos\alpha = +\sqrt{1 - \sin^2\alpha}$ sẽ sai cả chuỗi tính phía sau.
> 4. **Nhầm chu kì của $\tan x, \cot x$ với $\sin x, \cos x$:** Phương trình $\tan x = \tan\alpha$ chỉ có chu kì $k\pi$, không phải $k2\pi$.

> **[Mẹo giải nhanh]**
> - **Bốn chữ thần chú xét dấu góc phần tư:** *"Nhất cả – Nhì sin – Tam tan – Tứ cos"* (Phần tư I: tất cả dương; II: chỉ $\sin$ dương; III: chỉ $\tan, \cot$ dương; IV: chỉ $\cos$ dương).
> - **Biểu diễn nghiệm trên đường tròn lượng giác:** Nghiệm $x = x_0 + \dfrac{k2\pi}{n}$ tạo thành $n$ điểm cách đều nhau trên đường tròn đơn vị — giúp kiểm tra cực nhanh xem nghiệm của phương trình có bị trùng với điều kiện loại hay không.
> - **Kiểm tra ngược bằng máy tính CASIO:** Chuyển máy sang chế độ Radian (`SHIFT MODE 4`), dùng phím `CALC` thay $x$ với $k = 0$ và $k = 1$ vào vế trái trừ vế phải; nếu kết quả bằng $0$ ở cả hai giá trị là chắc chắn chia đúng chu kì!

> **[Ứng dụng thực tế]** Hàm số lượng giác là ngôn ngữ toán học của mọi hiện tượng dao động tuần hoàn: sự lên xuống của mực nước thủy triều theo chu kì Mặt Trăng, dòng điện xoay chiều $u(t) = U_0\cos(\omega t + \varphi)$ trong mạng lưới điện dân dụng $50\text{ Hz}$, sóng âm thanh – sóng vô tuyến, và chuyển động tròn của cabin vòng quay Mặt Trời hay cánh quạt tuabin gió.""",
        "exercises": [
            {
                "source_label": "Ví dụ 1 · Chuyên đề 1 (Toán 11)",
                "prompt_markdown": "Giải phương trình $\\sin\\left(2x - \\dfrac{\\pi}{6}\\right) = \\dfrac{1}{2}$.",
                "hint_markdown": "**Bình luận tư duy:** Khi chia cả hai vế cho $2$, phải chia luôn cả đuôi $k2\\pi$ thành $k\\pi$.",
                "solution_markdown": "Vì $\\dfrac{1}{2} = \\sin\\dfrac{\\pi}{6}$, phương trình tương đương:\n- **Trường hợp 1:** $2x - \\dfrac{\\pi}{6} = \\dfrac{\\pi}{6} + k2\\pi \\Leftrightarrow 2x = \\dfrac{\\pi}{3} + k2\\pi \\Leftrightarrow x = \\dfrac{\\pi}{6} + k\\pi$ ($k \\in \\mathbb{Z}$).\n- **Trường hợp 2:** $2x - \\dfrac{\\pi}{6} = \\pi - \\dfrac{\\pi}{6} + k2\\pi \\Leftrightarrow 2x = \\pi + k2\\pi \\Leftrightarrow x = \\dfrac{\\pi}{2} + k\\pi$ ($k \\in \\mathbb{Z}$).",
            },
            {
                "source_label": "Ví dụ 2 · Vận dụng (Tính giá trị lượng giác)",
                "prompt_markdown": r"""Cho $\cos\alpha = -\dfrac{3}{5}$ với $\dfrac{\pi}{2} < \alpha < \pi$. Tính $\sin\alpha$, $\sin 2\alpha$, $\cos 2\alpha$ và $\sin\left(\alpha + \dfrac{\pi}{6}\right)$.""",
                "hint_markdown": r"""**Bình luận tư duy:** Ở góc phần tư thứ II ($\dfrac{\pi}{2} < \alpha < \pi$), ta luôn có $\sin\alpha > 0$ và $\cos\alpha < 0$. Sau khi tính $\sin 2\alpha$ và $\cos 2\alpha$, kiểm tra nhanh bằng đẳng thức $\sin^2 2\alpha + \cos^2 2\alpha = 1$.""",
                "solution_markdown": r"""- **Bước 1 (Tính $\sin\alpha$):** Vì $\dfrac{\pi}{2} < \alpha < \pi$ nên $\sin\alpha > 0$. Ta có:
  $$\sin\alpha = \sqrt{1 - \cos^2\alpha} = \sqrt{1 - \left(-\frac{3}{5}\right)^2} = \sqrt{\frac{16}{25}} = \frac{4}{5}$$
- **Bước 2 (Tính $\sin 2\alpha$ và $\cos 2\alpha$):**
  - $\sin 2\alpha = 2\sin\alpha\cos\alpha = 2\cdot\dfrac{4}{5}\cdot\left(-\dfrac{3}{5}\right) = -\dfrac{24}{25}$.
  - $\cos 2\alpha = 2\cos^2\alpha - 1 = 2\cdot\dfrac{9}{25} - 1 = -\dfrac{7}{25}$.
  *(Kiểm tra ngược: $\left(-\frac{24}{25}\right)^2 + \left(-\frac{7}{25}\right)^2 = \frac{576 + 49}{625} = 1$, chính xác!)*
- **Bước 3 (Công thức cộng):**
  $$\sin\left(\alpha + \frac{\pi}{6}\right) = \sin\alpha\cos\frac{\pi}{6} + \cos\alpha\sin\frac{\pi}{6} = \frac{4}{5}\cdot\frac{\sqrt{3}}{2} + \left(-\frac{3}{5}\right)\cdot\frac{1}{2} = \frac{4\sqrt{3} - 3}{10}$$""",
            },
            {
                "source_label": "Ví dụ 3 · Thực tế (Mô hình vòng quay Mặt Trời)",
                "prompt_markdown": r"""Một cabin trên vòng quay Mặt Trời có bán kính $30\text{ m}$ và tâm quay ở độ cao $35\text{ m}$ so với mặt đất. Độ cao $h(t)$ (tính bằng mét) của cabin tại thời điểm $t$ (phút) được mô hình hóa bởi công thức $h(t) = 35 - 30\cos\left(\dfrac{\pi}{6}t\right)$ với $0 \le t \le 12$. Tìm độ cao lớn nhất, nhỏ nhất của cabin và các thời điểm cabin ở độ cao $50\text{ m}$.""",
                "hint_markdown": r"""**Bình luận tư duy:** Đánh giá $-1 \le \cos\left(\dfrac{\pi}{6}t\right) \le 1$ để tìm cực trị độ cao; chú ý dấu trừ trước $30\cos$ nên $h$ lớn nhất khi $\cos = -1$.""",
                "solution_markdown": r"""- **Tìm độ cao lớn nhất và nhỏ nhất:**
  Vì $-1 \le \cos\left(\dfrac{\pi}{6}t\right) \le 1$ với mọi $t \in [0; 12]$ nên:
  $$35 - 30\cdot 1 \le h(t) \le 35 - 30\cdot(-1) \iff 5 \le h(t) \le 65$$
  Vậy cabin đạt độ cao nhỏ nhất là $5\text{ m}$ (lúc $t = 0$ hoặc $t = 12$ phút) và lớn nhất là $65\text{ m}$ (lúc $t = 6$ phút).
- **Tìm thời điểm cabin ở độ cao $50\text{ m}$:**
  $$h(t) = 50 \iff 35 - 30\cos\left(\frac{\pi}{6}t\right) = 50 \iff \cos\left(\frac{\pi}{6}t\right) = -\frac{1}{2} = \cos\frac{2\pi}{3}$$
  Suy ra $\dfrac{\pi}{6}t = \pm\dfrac{2\pi}{3} + k2\pi \iff t = \pm 4 + 12k$ ($k \in \mathbb{Z}$).
  Do $0 \le t \le 12$:
  - Với $t = 4 + 12k$, chọn $k = 0 \Rightarrow t = 4$ (phút).
  - Với $t = -4 + 12k$, chọn $k = 1 \Rightarrow t = 8$ (phút).
- **Kết luận:** Cabin đạt độ cao $50\text{ m}$ tại hai thời điểm $t = 4$ phút (đang đi lên) và $t = 8$ phút (đang đi xuống).""",
            },
        ],
        "quiz": [
            _mc(
                "Góc $135^\\circ$ đổi sang đơn vị radian bằng:",
                ["$\\dfrac{2\\pi}{3}$", "$\\dfrac{3\\pi}{4}$", "$\\dfrac{5\\pi}{6}$", "$\\dfrac{3\\pi}{2}$"],
                1,
                "Ta có $135^\\circ = 135 \\cdot \\dfrac{\\pi}{180} = \\dfrac{3\\pi}{4}$.",
            ),
            _mc(
                "Hàm số nào sau đây là hàm số chẵn?",
                ["$y = \\sin x$", "$y = \\cos x$", "$y = \\tan x$", "$y = \\cot x$"],
                1,
                "Chỉ có $y = \\cos x$ thỏa $\\cos(-x) = \\cos x$ nên là hàm số chẵn.",
            ),
            _mc(
                "Tập xác định của hàm số $y = \\tan x$ là:",
                [
                    "$\\mathbb{R} \\setminus \\{k\\pi \\mid k \\in \\mathbb{Z}\\}$",
                    "$\\mathbb{R} \\setminus \\left\\{\\dfrac{\\pi}{2} + k\\pi \\mid k \\in \\mathbb{Z}\\right\\}$",
                    "$\\mathbb{R} \\setminus \\left\\{\\dfrac{\\pi}{2} + k2\\pi \\mid k \\in \\mathbb{Z}\\right\\}$",
                    "$\\mathbb{R}$",
                ],
                1,
                "$\\tan x = \\dfrac{\\sin x}{\\cos x}$ xác định khi $\\cos x \\neq 0 \\Leftrightarrow x \\neq \\dfrac{\\pi}{2} + k\\pi$.",
            ),
            _mc(
                "Phương trình $\\cos x = 1$ có họ nghiệm là:",
                ["$x = k\\pi$", "$x = \\dfrac{\\pi}{2} + k\\pi$", "$x = k2\\pi$", "$x = \\pi + k2\\pi$"],
                2,
                "$\\cos x = 1 \\Leftrightarrow x = k2\\pi$ ($k \\in \\mathbb{Z}$).",
            ),
            _tf(
                "Cho hàm số $y = 3\\sin(2x) + 1$. Xét các khẳng định sau:",
                [
                    "Tập xác định của hàm số là $\\mathbb{R}$.",
                    "Hàm số tuần hoàn với chu kì $T = \\pi$.",
                    "Giá trị lớn nhất của hàm số là $4$ và giá trị nhỏ nhất là $-2$.",
                    "Phương trình $y = 1$ có đúng $3$ nghiệm thuộc đoạn $[0; \\pi]$.",
                ],
                [True, True, True, True],
                "a) Đúng. b) Đúng ($T = \\frac{2\\pi}{2} = \\pi$). c) Đúng ($-1 \\le \\sin 2x \\le 1 \\Rightarrow -2 \\le y \\le 4$). d) Đúng ($\\sin 2x = 0 \\Rightarrow x = \\frac{k\\pi}{2} \\Rightarrow x \\in \\left\\{0; \\frac{\\pi}{2}; \\pi\\right\\}$).",
            ),
            _sa(
                "Tìm số nghiệm của phương trình $\\cos 2x = 0$ trên đoạn $[0; 2\\pi]$.",
                ["4"],
                4,
                "$\\cos 2x = 0 \\Leftrightarrow x = \\dfrac{\\pi}{4} + \\dfrac{k\\pi}{2}$, trên $[0; 2\\pi]$ có 4 nghiệm: $x \\in \\left\\{\\dfrac{\\pi}{4}; \\dfrac{3\\pi}{4}; \\dfrac{5\\pi}{4}; \\dfrac{7\\pi}{4}\\right\\}$.",
            ),
            _sa(
                "Cho $\\sin\\alpha = \\dfrac{3}{5}$ với $\\dfrac{\\pi}{2} < \\alpha < \\pi$. Tính giá trị của $\\cos 2\\alpha$ (viết dưới dạng số thập phân).",
                ["0,28", "0.28"],
                0.28,
                "$\\cos 2\\alpha = 1 - 2\\sin^2\\alpha = 1 - \\dfrac{18}{25} = \\dfrac{7}{25} = 0{,}28$.",
            ),
        ],
    },

    # =========================================================================
    # CHUYÊN ĐỀ 2: DÃY SỐ, CẤP SỐ CỘNG VÀ CẤP SỐ NHÂN
    # =========================================================================
    {
        "id": "math-11-ch2-day-so",
        "subject_id": "math",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chuyên đề 2: Dãy số, Cấp số cộng và Cấp số nhân",
        "title": "Dãy số, Cấp số cộng và Cấp số nhân",
        "summary": "Tính đơn điệu, bị chặn của dãy số; công thức số hạng tổng quát và tổng n số hạng đầu của CSC, CSN.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 102,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Sau khi học xong chuyên đề này, em sẽ nắm vững:
> - Cách cho một dãy số (liệt kê, công thức số hạng tổng quát, công thức truy hồi) và kỹ năng xét tính tăng, giảm, bị chặn của dãy số.
> - Bản chất, công thức số hạng tổng quát $u_n$, tính chất ba số hạng liên tiếp và tổng $n$ số hạng đầu $S_n$ của **cấp số cộng (CSC)** và **cấp số nhân (CSN)**.
> - Kỹ năng nhận diện mô hình tăng trưởng tuyến tính (CSC) và tăng trưởng theo tỉ lệ/hàm mũ (CSN) trong các bài toán tài chính, sinh học và kỹ thuật.

![Sơ đồ trực quan: So sánh tăng trưởng tuyến tính của cấp số cộng và đường cong hàm mũ của cấp số nhân](/diagrams/math/math-11-ch2-day-so.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** **Trực giác hình học của Dãy số, CSC và CSN:** Một dãy số vô hạn $(u_n)$ thực chất là một hàm số xác định trên tập $\mathbb{N}^* = \{1, 2, 3, \dots\}$. Khi biểu diễn các điểm $(n; u_n)$ trên mặt phẳng tọa độ:
> - **Cấp số cộng** tăng đều từng bước cộng $+d$ cố định, nên tất cả các điểm $(n; u_n)$ nằm thẳng hàng trên một đường thẳng có hệ số góc $d$ (tăng trưởng tuyến tính).
> - **Cấp số nhân** nhân dồn theo hệ số $q$, nên các điểm $(n; u_n)$ nằm trên đường cong hàm mũ $y = u_1 q^{x-1}$ — ban đầu có thể tăng chậm nhưng về sau bùng nổ cực nhanh (sức mạnh của lãi kép!).

#### 2.1. Tính đơn điệu và tính bị chặn của dãy số

| Tính chất dãy số $(u_n)$ | Định nghĩa chuẩn ($\forall n \in \mathbb{N}^*$) | Phương pháp kiểm tra nhanh |
| :--- | :--- | :--- |
| Dãy số **tăng** | $u_{n+1} > u_n$ | Xét hiệu $u_{n+1} - u_n > 0$ (hoặc tỉ số $\dfrac{u_{n+1}}{u_n} > 1$ khi $u_n > 0$) |
| Dãy số **giảm** | $u_{n+1} < u_n$ | Xét hiệu $u_{n+1} - u_n < 0$ (hoặc tỉ số $\dfrac{u_{n+1}}{u_n} < 1$ khi $u_n > 0$) |
| Bị chặn trên / Bị chặn dưới | $\exists M: u_n \le M$ / $\exists m: u_n \ge m$ | Đánh giá bất đẳng thức hoặc biến đổi phần nguyên |
| Dãy số **bị chặn** | Đồng thời bị chặn trên và bị chặn dưới ($m \le u_n \le M$) | Phải tìm đủ **cả hai** hằng số $m$ và $M$ độc lập với $n$ |

#### 2.2. Đối chiếu toàn diện Cấp số cộng & Cấp số nhân

Số hạng tổng quát và tổng $n$ số hạng đầu của cấp số cộng:
$$u_n = u_1 + (n - 1)d, \qquad S_n = \frac{n(u_1 + u_n)}{2} = \frac{n}{2}[2u_1 + (n - 1)d]$$

Số hạng tổng quát và tổng $n$ số hạng đầu của cấp số nhân ($q \neq 1$):
$$u_n = u_1 \cdot q^{n-1}, \qquad S_n = u_1 \cdot \frac{1 - q^n}{1 - q} = u_1 \cdot \frac{q^n - 1}{q - 1}$$

Tính chất ba số hạng liên tiếp (trung bình cộng và trung bình nhân):
$$u_k = \frac{u_{k-1} + u_{k+1}}{2} \;\text{ (CSC)}, \qquad u_k^2 = u_{k-1} \cdot u_{k+1} \;\text{ (CSN)}$$

| Tiêu chí so sánh | Cấp số cộng (công sai $d$) | Cấp số nhân (công bội $q \neq 0$) |
| :--- | :--- | :--- |
| Hệ thức truy hồi | $u_{n+1} = u_n + d$ | $u_{n+1} = u_n \cdot q$ |
| Liên hệ hai số hạng bất kì | $u_m - u_k = (m - k)d$ | $u_m = u_k \cdot q^{m - k}$ |
| Tổng đối xứng hai đầu | $u_1 + u_n = u_2 + u_{n-1} = \dots$ | $u_1 \cdot u_n = u_2 \cdot u_{n-1} = \dots$ |
| Trường hợp đặc biệt | $d = 0$: dãy hằng ($S_n = n u_1$) | $q = 1$: dãy hằng ($S_n = n u_1$); $q < 0$: dãy đan dấu |
| Mô hình thực tế tiêu biểu | Xếp hàng ghế, bậc thang, trả góp gốc đều | Lãi kép ngân hàng, phân chia tế bào, khấu hao tài sản |

> **[Công thức trọng tâm]** **Tại sao có công thức $S_n$?**
> - Với **CSC**, cậu bé Gauss đã viết $S_n$ xuôi rồi viết ngược lại, cộng dọc từng cặp đều ra đúng $(u_1 + u_n)$ gồm $n$ cặp, nên $2S_n = n(u_1 + u_n)$.
> - Với **CSN**, lấy $S_n - q S_n$: toàn bộ các số hạng trung gian $u_1 q, u_1 q^2, \dots, u_1 q^{n-1}$ tự triệt tiêu sạch sẽ, chỉ còn lại $u_1 - u_1 q^n$, từ đó rút ngay $S_n = u_1\dfrac{1 - q^n}{1 - q}$! Hiểu cách chứng minh này giúp em không bao giờ nhầm số mũ $q^n$ thành $q^{n-1}$.

### 3. Phân dạng toán & Phương pháp giải chi tiết

#### Dạng 1: Xét tính đơn điệu và tính bị chặn của dãy số
- **Nhận diện:** Cho công thức tường minh $u_n = f(n)$ (phân thức, căn thức, lũy thừa hoặc chứa $(-1)^n$).
- **Các bước giải:** Bước 1: Tính $u_{n+1} - u_n$ rồi quy đồng hoặc nhân liên hợp để xét dấu (với dãy dương có lũy thừa/giai thừa thì xét $\dfrac{u_{n+1}}{u_n}$ so với $1$) $\to$ Bước 2: Dùng chia đa thức hoặc đánh giá mẫu số để chặn $m \le u_n \le M$.

#### Dạng 2: Tìm các yếu tố cơ bản của CSC và CSN từ hệ điều kiện
- **Nhận diện:** Cho hai hệ thức giữa các số hạng hoặc tổng $S_k$, yêu cầu tìm $u_1, d$ (hoặc $q$) và tính $u_n, S_n$.
- **Các bước giải:** Bước 1: Đưa mọi số hạng về hai ẩn cốt lõi $(u_1, d)$ hoặc $(u_1, q)$ $\to$ Bước 2: Với CSC, giải hệ tuyến tính bằng phương pháp cộng đại số; với CSN, đặt nhân tử chung rồi **chia vế theo vế** hai phương trình để khử $u_1$ $\to$ Bước 3: Tính đại lượng đề bài yêu cầu.

#### Dạng 3: Tìm điều kiện để $3$ số lập thành CSC, CSN hoặc kết hợp hai cấp số
- **Nhận diện:** Tìm $x$ để $a, b, c$ lập thành CSC/CSN, hoặc bài toán cho $3$ số lập thành CSC và sau khi cộng/trừ một lượng sẽ thành CSN.
- **Các bước giải:** Bước 1: Áp dụng ngay $a + c = 2b$ (CSC) hoặc $ac = b^2$ (CSN) $\to$ Bước 2: Khi gặp $3$ số lập thành CSC có tổng cho trước, đặt khéo $x - d,\; x,\; x + d$ để tìm ngay số ở giữa $x$ $\to$ Bước 3: Kiểm tra lại điều kiện $q \neq 0$ và thứ tự các số hạng.

#### Dạng 4: Bài toán thực tế (Tăng trưởng, Lãi kép, Khấu hao, Sắp xếp)
- **Nhận diện:** Bài toán lời văn có cụm từ *"mỗi hàng/năm tăng thêm cố định $k$ đơn vị"* (CSC) hoặc *"tăng/giảm đều $r\%$ so với kì trước"* (CSN với $q = 1 \pm r$).
- **Các bước giải:** Bước 1: Xác định rõ đại lượng ban đầu ứng với chỉ số $u_0$ hay $u_1$ $\to$ Bước 2: Xác định đúng công sai $d$ hoặc công bội $q$ $\to$ Bước 3: Phân biệt đề hỏi **giá trị tại kì thứ $n$** ($u_n$) hay **tổng tích lũy sau $n$ kì** ($S_n$).

> **[Ví dụ minh họa]** **Đề bài:** Cho cấp số nhân $(u_n)$ gồm các số hạng dương thỏa mãn $u_2 = 6$ và $u_5 = 48$. Tìm số hạng đầu $u_1$, công bội $q$ và tổng $6$ số hạng đầu tiên $S_6$.
> **Phân tích & Lời giải:**
> - **Bước 1 (Tìm $q$):** Áp dụng $u_5 = u_2 \cdot q^{5 - 2} = u_2 \cdot q^3 \Rightarrow q^3 = \dfrac{u_5}{u_2} = \dfrac{48}{6} = 8 \Rightarrow q = 2$.
> - **Bước 2 (Tìm $u_1$):** Từ $u_2 = u_1 \cdot q \Rightarrow u_1 = \dfrac{6}{2} = 3$.
> - **Bước 3 (Tính $S_6$):** $S_6 = u_1 \cdot \dfrac{q^6 - 1}{q - 1} = 3 \cdot \dfrac{2^6 - 1}{2 - 1} = 3 \cdot 63 = 189$.
> - **Kết luận:** $u_1 = 3$, $q = 2$ và $S_6 = 189$ (kiểm tra nhanh bằng phép cộng trực tiếp: $3 + 6 + 12 + 24 + 48 + 96 = 189$).

### 4. Sai lầm cần tránh, Mẹo giải nhanh & Ứng dụng

> **[Bẫy & Sai lầm thường gặp]**
> 1. **Nhầm số mũ $n$ và $n - 1$ trong cấp số nhân:** Trong $u_n = u_1 q^{n-1}$ số mũ là **$n - 1$** (vì có $n-1$ bước nhảy từ $u_1$ tới $u_n$), còn trong tổng $S_n = u_1\dfrac{1 - q^n}{1 - q}$ số mũ là **$n$** (tương ứng $n$ số hạng được cộng).
> 2. **Dùng công thức phân số cho $S_n$ khi $q = 1$:** Khi $q = 1$ mẫu số $1 - q = 0$ vô nghĩa; lúc đó phải tính $S_n = n \cdot u_1$.
> 3. **Kết luận vội dãy số bị chặn khi mới chứng minh được một chiều:** Ví dụ $u_n = n^2$ luôn có $u_n \ge 1$ (bị chặn dưới) nhưng không bị chặn trên nên **không phải** dãy bị chặn!
> 4. **Lệch chỉ số $1$ năm trong bài toán lãi kép / khấu hao:** Giá trị mua ban đầu là mốc $t = 0$ ($V_0$), nên sau $n$ năm giá trị là $V_n = V_0 \cdot q^n$ (mũ $n$, không phải $n - 1$).

> **[Mẹo giải nhanh]**
> - **Nhẩm công sai / công bội không cần lập hệ:** Luôn nhớ $d = \dfrac{u_m - u_k}{m - k}$ và $q^{m-k} = \dfrac{u_m}{u_k}$. Ví dụ biết $u_2 = 7, u_5 = 19 \Rightarrow d = \dfrac{19 - 7}{5 - 2} = 4$ trong 2 giây!
> - **Kiểm tra tổng $S_n$ bằng phím $\Sigma$ trên CASIO:** Nhập trực tiếp $\sum_{x=1}^{n} u(x)$ để đối chiếu ngay kết quả $S_n$, đảm bảo không bao giờ tính sai dấu hoặc số mũ.
> - **Nhận diện nhanh dãy đan dấu:** Mọi dãy chứa $(-1)^n$ hoặc CSN có $q < 0$ đều **không tăng, không giảm**.

> **[Ứng dụng thực tế]** Cấp số cộng xuất hiện trong thiết kế bậc khán đài sân vận động, rạp hát (đảm bảo tầm nhìn đều và tính tổng số ghế), lịch trình luyện tập tăng tải đều. Cấp số nhân là nền tảng của tài chính hiện đại (lãi kép, gửi góp tiết kiệm, trả góp mua nhà), sự nhân đôi của vi khuẩn trong sinh học, khấu hao máy móc và quy tắc nhân tần số nốt nhạc trong thang âm bình quân ($q = \sqrt[12]{2}$).""",
        "exercises": [
            {
                "source_label": "Ví dụ 1 · Chuyên đề 2 (Toán 11)",
                "prompt_markdown": "Cho cấp số cộng $(u_n)$ có $u_1 = 3$ và công sai $d = 4$. Tính số hạng thứ $10$ và tổng $10$ số hạng đầu tiên.",
                "hint_markdown": "**Bình luận tư duy:** Khi đã tính được $u_n$, dùng $S_n = \\dfrac{n(u_1 + u_n)}{2}$ gọn hơn công thức dài.",
                "solution_markdown": "Ta có $u_{10} = u_1 + 9d = 3 + 9\\cdot 4 = 39$.\nTổng $10$ số hạng đầu: $S_{10} = \\dfrac{10\\cdot(u_1 + u_{10})}{2} = 5\\cdot(3 + 39) = 210$.",
            },
            {
                "source_label": "Ví dụ 2 · Vận dụng (Hệ phương trình cấp số nhân)",
                "prompt_markdown": r"""Tìm số hạng đầu $u_1$ và công bội $q$ của một cấp số nhân $(u_n)$ thỏa mãn $\begin{cases} u_1 + u_3 = 10 \\ u_2 + u_4 = 30 \end{cases}$.""",
                "hint_markdown": r"""**Bình luận tư duy:** Với hệ phương trình cấp số nhân, luôn đặt nhân tử chung rồi chia vế theo vế thay vì thế $u_1$ rườm rà.""",
                "solution_markdown": r"""- **Bước 1:** Biểu diễn các số hạng theo $u_1$ và $q$:
  $$\begin{cases} u_1 + u_1 q^2 = 10 \\ u_1 q + u_1 q^3 = 30 \end{cases} \iff \begin{cases} u_1(1 + q^2) = 10 \quad (1) \\ u_1 q(1 + q^2) = 30 \quad (2) \end{cases}$$
- **Bước 2:** Vì $u_1(1 + q^2) = 10 \neq 0$, chia vế theo vế phương trình $(2)$ cho phương trình $(1)$ ta được:
  $$q = \frac{30}{10} = 3$$
- **Bước 3:** Thay $q = 3$ vào phương trình $(1)$: $u_1(1 + 3^2) = 10 \iff 10 u_1 = 10 \iff u_1 = 1$.
- **Kiểm tra ngược:** Các số hạng là $1, 3, 9, 27 \Rightarrow u_1 + u_3 = 10$ và $u_2 + u_4 = 30$ (thỏa mãn). Vậy $u_1 = 1$ và $q = 3$.""",
            },
            {
                "source_label": "Ví dụ 3 · Thực tế (Khấu hao thiết bị theo cấp số nhân)",
                "prompt_markdown": r"""Một máy in công nghiệp mua mới có giá $200$ triệu đồng. Sau mỗi năm sử dụng, giá trị còn lại của máy giảm $15\%$ so với giá trị của năm liền trước đó. Tính giá trị còn lại của máy sau $5$ năm sử dụng (làm tròn kết quả đến hàng phần mười của triệu đồng).""",
                "hint_markdown": r"""**Bình luận tư duy:** Giảm $15\%$ nghĩa là còn lại $1 - 0{,}15 = 0{,}85$ lần năm trước; chú ý mốc mua mới là $V_0$ nên sau $5$ năm số mũ của $0{,}85$ là $5$.""",
                "solution_markdown": r"""- Gọi $V_0 = 200$ (triệu đồng) là giá trị ban đầu của máy, và $V_n$ là giá trị còn lại sau $n$ năm sử dụng.
- Do mỗi năm giá trị giảm $15\%$ nên $V_{n+1} = (1 - 0{,}15)V_n = 0{,}85 V_n$. Dãy $(V_n)$ lập thành cấp số nhân với công bội $q = 0{,}85$.
- Giá trị còn lại của máy sau $5$ năm sử dụng là:
  $$V_5 = V_0 \cdot (0{,}85)^5 = 200 \cdot 0{,}4437053125 \approx 88{,}7\text{ (triệu đồng)}$$
- **Kết luận:** Sau $5$ năm, chiếc máy còn giá trị khoảng $88{,}7$ triệu đồng.""",
            },
        ],
        "quiz": [
            _mc(
                "Cho cấp số cộng có $u_1 = -2$, $d = 5$. Giá trị $u_4$ bằng:",
                ["$13$", "$18$", "$8$", "$15$"],
                0,
                "$u_4 = u_1 + 3d = -2 + 3\\cdot 5 = 13$.",
            ),
            _mc(
                "Cho cấp số nhân có $u_1 = 3$, $u_2 = -6$. Công bội $q$ bằng:",
                ["$2$", "$-2$", "$-9$", "$-\\dfrac{1}{2}$"],
                1,
                "$q = \\dfrac{u_2}{u_1} = \\dfrac{-6}{3} = -2$.",
            ),
            _mc(
                "Dãy số nào sau đây là dãy số giảm?",
                ["$u_n = 2n + 1$", "$u_n = \\dfrac{1}{n}$", "$u_n = (-1)^n$", "$u_n = n^2$"],
                1,
                "Với $u_n = \\dfrac{1}{n}$, ta có $u_{n+1} = \\dfrac{1}{n+1} < \\dfrac{1}{n} = u_n$ với mọi $n \\ge 1$.",
            ),
            _mc(
                "Ba số $2; x; 18$ theo thứ tự lập thành một cấp số nhân với $x > 0$. Giá trị của $x$ là:",
                ["$10$", "$6$", "$9$", "$12$"],
                1,
                "Theo tính chất CSN: $x^2 = 2\\cdot 18 = 36$, vì $x > 0$ nên $x = 6$.",
            ),
            _tf(
                "Cho cấp số cộng $(u_n)$ thỏa mãn $u_2 = 7$ và $u_5 = 19$. Xét các khẳng định sau:",
                [
                    "Công sai của cấp số cộng là $d = 4$.",
                    "Số hạng đầu tiên là $u_1 = 3$.",
                    "Số hạng $u_{20} = 80$.",
                    "Tổng $10$ số hạng đầu tiên bằng $210$.",
                ],
                [True, True, False, True],
                "a) Đúng ($3d = 19 - 7 = 12 \\Rightarrow d = 4$). b) Đúng ($u_1 = 7 - 4 = 3$). c) Sai ($u_{20} = 3 + 19\\cdot 4 = 79$). d) Đúng ($S_{10} = 5\\cdot(6 + 36) = 210$).",
            ),
            _sa(
                "Cho cấp số nhân có $u_1 = 2$ và công bội $q = 3$. Tính tổng $5$ số hạng đầu tiên $S_5$.",
                ["242"],
                242,
                "$S_5 = \\dfrac{2\\cdot(3^5 - 1)}{3 - 1} = 243 - 1 = 242$.",
            ),
            _sa(
                "Một khán phòng có $12$ hàng ghế; hàng đầu tiên có $18$ ghế và mỗi hàng tiếp theo nhiều hơn hàng ngay trước nó $3$ ghế. Hỏi khán phòng có tất cả bao nhiêu ghế?",
                ["414"],
                414,
                "$S_{12} = \\dfrac{12}{2}[2\\cdot 18 + 11\\cdot 3] = 6\\cdot(36 + 33) = 414$.",
            ),
        ],
    },

    # =========================================================================
    # CHUYÊN ĐỀ 3: GIỚI HẠN VÀ HÀM SỐ LIÊN TỤC
    # =========================================================================
    {
        "id": "math-11-ch3-gioi-han",
        "subject_id": "math",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chuyên đề 3: Giới hạn và Hàm số liên tục",
        "title": "Giới hạn dãy số, Giới hạn hàm số và Hàm số liên tục",
        "summary": "Giới hạn dãy số, cấp số nhân lùi vô hạn, khử dạng vô định và xét tính liên tục của hàm số.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 103,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Sau khi hoàn thành chuyên đề này, em sẽ nắm chắc nền tảng quan trọng nhất của Giải tích:
> - Tính chính xác giới hạn dãy số hữu tỉ, dãy chứa căn thức, dãy lũy thừa và tổng của cấp số nhân lùi vô hạn ($\lvert q \rvert < 1$).
> - Tính thành thạo giới hạn hữu hạn, giới hạn một bên và giới hạn vô cực của hàm số; khử dứt điểm các dạng vô định $0/0$, $\infty/\infty$, $\infty - \infty$.
> - Xét tính liên tục của hàm số tại một điểm và trên một khoảng; tìm tham số để hàm liên tục và chứng minh phương trình có nghiệm bằng tính liên tục.

![Sơ đồ trực quan: Minh họa giới hạn, tiệm cận và điểm gián đoạn khử được của hàm số](/diagrams/math/math-11-ch3-gioi-han.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** **Trực giác của Giới hạn và Tính liên tục:** Giới hạn $\lim_{x \to x_0} f(x) = L$ chỉ quan tâm xem đồ thị hàm số đang **hướng về độ cao $L$ nào** khi $x$ tiến sát $x_0$ từ hai phía — hoàn toàn không cần biết tại đúng $x_0$ hàm có bị "thủng một lỗ" hay không! Còn hàm số **liên tục tại $x_0$** khi và chỉ khi "lỗ thủng" đó được lấp kín đúng bằng giá trị $f(x_0)$, tức là em có thể vẽ đồ thị đi qua điểm $(x_0; f(x_0))$ bằng **một nét bút liền không nhấc tay**.

#### 2.1. Giới hạn dãy số & Tổng cấp số nhân lùi vô hạn

- **Các giới hạn dãy số gốc:** $\lim \dfrac{c}{n^k} = 0$ ($k \in \mathbb{N}^*$); $\lim q^n = 0$ nếu $\lvert q \rvert < 1$; $\lim \dfrac{1}{n} = 0$.

Tổng cấp số nhân lùi vô hạn ($\lvert q \rvert < 1$):
$$S = u_1 + u_1 q + u_1 q^2 + \dots = \frac{u_1}{1 - q} \quad (\lvert q \rvert < 1)$$

Điều kiện hàm số liên tục tại điểm $x_0$:
$$f(x) \text{ liên tục tại } x_0 \iff \lim_{x \to x_0^-} f(x) = \lim_{x \to x_0^+} f(x) = f(x_0)$$

Hệ quả chứng minh phương trình có nghiệm trên khoảng $(a; b)$:
$$f(x) \text{ liên tục trên } [a; b] \text{ và } f(a)\cdot f(b) < 0 \implies \exists c \in (a; b): f(c) = 0$$

#### 2.2. Bảng chiến lược khử các dạng vô định kinh điển

| Dạng vô định | Dấu hiệu nhận diện | Chiến lược biến đổi chuẩn | Lưu ý kỹ thuật sống còn |
| :--- | :--- | :--- | :--- |
| Dạng $\dfrac{0}{0}$ (đa thức) | Thay $x = x_0$ thấy tử $= 0$, mẫu $= 0$ | Phân tích nhân tử chung $(x - x_0)$ rồi rút gọn | Bậc $\ge 3$: dùng lược đồ Horner chia cho $(x - x_0)$ |
| Dạng $\dfrac{0}{0}$ (căn thức) | Tử hoặc mẫu có $\sqrt{A} - B$ hoặc $\sqrt[3]{A} - B$ | Nhân cả tử và mẫu với biểu thức liên hợp | $(\sqrt{A} - B)(\sqrt{A} + B) = A - B^2$; $(\sqrt[3]{A} - B)(\sqrt[3]{A^2} + B\sqrt[3]{A} + B^2) = A - B^3$ |
| Dạng $\dfrac{\infty}{\infty}$ | $n \to +\infty$ hoặc $x \to \pm\infty$ | Chia tử và mẫu cho bậc cao nhất (hoặc cơ số lớn nhất) | Khi $x \to -\infty$: $\sqrt{x^2} = \lvert x \rvert = -x$ (**có dấu trừ!**) |
| Dạng $\infty - \infty$ | Hiệu hai căn thức như $\sqrt{ax^2+bx} - cx$ | Nhân liên hợp đưa về $\dfrac{\infty}{\infty}$ (nếu $\sqrt{a} = \lvert c \rvert$) | Nếu $\sqrt{a} \neq \lvert c \rvert$: chỉ cần đặt $x$ ra ngoài, **không** nhân liên hợp |
| Dạng $\dfrac{c}{0}$ ($c \neq 0$) | Tử tiến tới $c \neq 0$, mẫu tiến tới $0$ | Xét dấu của $c$ và dấu của mẫu ($0^+$ hay $0^-$) | Kết quả là $+\infty$ (cùng dấu) hoặc $-\infty$ (trái dấu) |

> **[Công thức trọng tâm]** **Quy tắc ba bước đọc nhanh giới hạn dãy phân thức hữu tỉ** $\lim \dfrac{a_p n^p + \dots + a_0}{b_q n^q + \dots + b_0}$ ($a_p b_q \neq 0$):
> - Nếu bậc tử **nhỏ hơn** bậc mẫu ($p < q$): giới hạn bằng $0$.
> - Nếu bậc tử **bằng** bậc mẫu ($p = q$): giới hạn bằng tỉ số hai hệ số bậc cao nhất $\dfrac{a_p}{b_q}$.
> - Nếu bậc tử **lớn hơn** bậc mẫu ($p > q$): giới hạn là $+\infty$ (nếu $a_p b_q > 0$) hoặc $-\infty$ (nếu $a_p b_q < 0$).

### 3. Phân dạng toán & Phương pháp giải chi tiết

#### Dạng 1: Giới hạn dãy số & Tổng cấp số nhân lùi vô hạn
- **Nhận diện:** Dãy phân thức, dãy chứa $a^n, b^n$ hoặc tổng vô hạn $u_1 + u_2 + \dots$ (kể cả số thập phân vô hạn tuần hoàn).
- **Các bước giải:** Bước 1: Nhận diện thành phần "trội" nhất (bậc cao nhất của $n$ hoặc cơ số lớn nhất) $\to$ Bước 2: Chia cả tử và mẫu cho thành phần trội đó $\to$ Bước 3: Cho các số hạng dạng $\dfrac{c}{n^k}$ và $q^n$ ($\lvert q \rvert < 1$) tiến về $0$.

#### Dạng 2: Khử dạng vô định $\dfrac{0}{0}$ khi $x \to x_0$
- **Nhận diện:** Thay $x_0$ trực tiếp làm tử và mẫu cùng triệt tiêu về $0$.
- **Các bước giải:** Bước 1: Dùng hằng đẳng thức, phân tích tam thức bậc hai $ax^2+bx+c = a(x-x_1)(x-x_2)$ hoặc nhân liên hợp để làm lộ nhân tử $(x - x_0)$ $\to$ Bước 2: Rút gọn $(x - x_0)$ $\to$ Bước 3: Thay lại $x = x_0$ để nhận giá trị hữu hạn.

#### Dạng 3: Giới hạn tại vô cực ($x \to \pm\infty$) & Giới hạn một bên ($x \to x_0^\pm$)
- **Nhận diện:** Biểu thức chứa $\sqrt{ax^2 + bx + c}$ khi $x \to -\infty$ hoặc hàm phân thức khi $x \to x_0^+, x_0^-$.
- **Các bước giải:** Bước 1: Khi $x \to -\infty$, đặt $x^2$ ra khỏi căn bắt buộc đổi dấu thành $-x$ $\to$ Bước 2: Với $x \to x_0^+$, ghi nhớ $x > x_0 \Rightarrow x - x_0 > 0$ (còn $x \to x_0^-$ thì $x - x_0 < 0$) để kết luận chính xác $+\infty$ hay $-\infty$.

#### Dạng 4: Xét tính liên tục, tìm tham số $m$ & Chứng minh có nghiệm
- **Nhận diện:** Hàm cho theo nhiều nhánh quanh $x_0$ (dạng $x \neq x_0$ và $x = x_0$, hoặc $x < x_0$ và $x \ge x_0$).
- **Các bước giải:** Bước 1: Tính $f(x_0)$ $\to$ Bước 2: Tính $\lim_{x \to x_0} f(x)$ (tách giới hạn trái và phải nếu hai bên dùng hai công thức khác nhau) $\to$ Bước 3: Cho các giới hạn bằng đúng $f(x_0)$ để giải tìm tham số.

> **[Ví dụ minh họa]** **Đề bài:** Tính hai giới hạn sau: a) $L = \lim_{x \to 1} \dfrac{\sqrt{x + 3} - 2}{x - 1}$; b) $K = \lim_{x \to -\infty} \dfrac{\sqrt{4x^2 + x} - x}{3x + 2}$.
> **Phân tích & Lời giải:**
> - **a) Dạng $0/0$ chứa căn:** Nhân tử và mẫu với lượng liên hợp $\sqrt{x + 3} + 2$:
>   $L = \lim_{x \to 1} \dfrac{(x + 3) - 4}{(x - 1)(\sqrt{x + 3} + 2)} = \lim_{x \to 1} \dfrac{x - 1}{(x - 1)(\sqrt{x + 3} + 2)} = \lim_{x \to 1} \dfrac{1}{\sqrt{x + 3} + 2} = \dfrac{1}{2 + 2} = \dfrac{1}{4}$.
> - **b) Dạng $\infty/\infty$ khi $x \to -\infty$:** Vì $x \to -\infty$ nên $x < 0$, ta có $\sqrt{4x^2 + x} = \lvert x \rvert\sqrt{4 + \dfrac{1}{x}} = -x\sqrt{4 + \dfrac{1}{x}}$. Chia tử và mẫu cho $x$:
>   $K = \lim_{x \to -\infty} \dfrac{-\sqrt{4 + \frac{1}{x}} - 1}{3 + \frac{2}{x}} = \dfrac{-2 - 1}{3} = -1$.

### 4. Sai lầm cần tránh, Mẹo giải nhanh & Ứng dụng

> **[Bẫy & Sai lầm thường gặp]**
> 1. **Mất dấu trừ khi đưa $x$ ra khỏi căn bậc hai lúc $x \to -\infty$:** Với ví dụ $K$ ở trên, nếu viết nhầm $\sqrt{4x^2 + x} = +x\sqrt{4 + 1/x}$ sẽ ra $\dfrac{2 - 1}{3} = \dfrac{1}{3}$ (sai hoàn toàn so với $-1$!).
> 2. **Áp dụng tổng CSN lùi vô hạn khi $\lvert q \rvert \ge 1$:** Công thức $S = \dfrac{u_1}{1 - q}$ chỉ đúng khi $-1 < q < 1$. Nếu $q = 2$ mà thay vào sẽ ra số âm vô lí!
> 3. **Quên kiểm tra cả ba vế khi xét liên tục:** Nếu $\lim_{x \to x_0^-} f(x) = \lim_{x \to x_0^+} f(x)$ nhưng lại khác $f(x_0)$ (hoặc $f(x_0)$ không xác định), hàm vẫn **gián đoạn** tại $x_0$.
> 4. **Quên chia cả số hạng bậc thấp khi rút gọn dãy lũy thừa:** Với $\lim \dfrac{3^n + 2^{n+1}}{5\cdot 3^n - 4}$, phải viết $2^{n+1} = 2\cdot 2^n$ rồi chia cho $3^n$ để thu được $\dfrac{1 + 2\cdot(2/3)^n}{5 - 4/3^n} \to \dfrac{1}{5}$.

> **[Mẹo giải nhanh]**
> - **Kiểm tra mọi giới hạn trong 5 giây bằng phím `CALC` của CASIO:**
>   - Khi $x \to x_0$: nhấn `CALC` với $x = x_0 + 10^{-6}$ (cho $x_0^+$) và $x = x_0 - 10^{-6}$ (cho $x_0^-$).
>   - Khi $x \to +\infty$: nhấn `CALC` với $x = 10^6$; khi $x \to -\infty$: nhấn `CALC` với $x = -10^6$ — phát hiện ngay lỗi dấu căn bậc hai!
> - **Nhẩm nhanh giới hạn đa thức/hàm sơ cấp liên tục:** Mọi hàm đa thức, phân thức hữu tỉ, căn thức, lượng giác đều liên tục trên từng khoảng xác định của chúng; chỉ cần xét kĩ tại **điểm chuyển nhánh** hoặc **điểm làm mẫu bằng $0$**.

> **[Ứng dụng thực tế]** Giới hạn là chìa khóa giải quyết nghịch lí Zeno (Achilles đuổi rùa nhờ tổng cấp số nhân lùi vô hạn hội tụ), định nghĩa vận tốc tức thời và đạo hàm trong Vật lí, mô tả vận tốc giới hạn (terminal velocity) của người nhảy dù khi lực cản không khí cân bằng trọng lực, và là cơ sở cho các thuật toán tìm nghiệm xấp xỉ (phương pháp chia đôi Bisection) trong khoa học máy tính.""",
        "exercises": [
            {
                "source_label": "Ví dụ 1 · Chuyên đề 3 (Toán 11)",
                "prompt_markdown": "Tính: a) $L_1 = \\lim \\dfrac{3n^2 - n + 2}{2n^2 + 5}$; b) $L_2 = \\lim_{x \\to 2} \\dfrac{x^2 - 4}{x - 2}$.",
                "hint_markdown": "**Bình luận tư duy:** Với giới hạn dãy phân thức cùng bậc, kết quả luôn là tỉ số hai hệ số bậc cao nhất.",
                "solution_markdown": "- a) Chia cả tử và mẫu cho $n^2$: $L_1 = \\lim \\dfrac{3 - \\frac{1}{n} + \\frac{2}{n^2}}{2 + \\frac{5}{n^2}} = \\dfrac{3}{2}$.\n- b) Phân tích tử thức: $L_2 = \\lim_{x \\to 2} \\dfrac{(x - 2)(x + 2)}{x - 2} = \\lim_{x \\to 2} (x + 2) = 4$.",
            },
            {
                "source_label": "Ví dụ 2 · Vận dụng (Tìm tham số để hàm liên tục)",
                "prompt_markdown": r"""Tìm giá trị của tham số $m$ để hàm số sau liên tục tại $x = 1$:
$$f(x) = \begin{cases} \dfrac{\sqrt{x + 8} - 3}{x - 1} & \text{khi } x \neq 1 \\ 2m - \dfrac{1}{2} & \text{khi } x = 1 \end{cases}$$""",
                "hint_markdown": r"""**Bình luận tư duy:** Tử thức có dạng $\sqrt{x+8} - 3$ triệt tiêu tại $x = 1$, nên nhân liên hợp $\sqrt{x+8} + 3$ để làm xuất hiện nhân tử $(x - 1)$.""",
                "solution_markdown": r"""- **Bước 1 (Tính giá trị tại $x = 1$):** $f(1) = 2m - \dfrac{1}{2}$.
- **Bước 2 (Tính giới hạn khi $x \to 1$):**
  $$\lim_{x \to 1} f(x) = \lim_{x \to 1} \frac{(\sqrt{x + 8} - 3)(\sqrt{x + 8} + 3)}{(x - 1)(\sqrt{x + 8} + 3)} = \lim_{x \to 1} \frac{x - 1}{(x - 1)(\sqrt{x + 8} + 3)} = \lim_{x \to 1} \frac{1}{\sqrt{x + 8} + 3} = \frac{1}{3 + 3} = \frac{1}{6}$$
- **Bước 3 (Cho hai kết quả bằng nhau):** Hàm số liên tục tại $x = 1$ khi và chỉ khi:
  $$f(1) = \lim_{x \to 1} f(x) \iff 2m - \frac{1}{2} = \frac{1}{6} \iff 2m = \frac{2}{3} \iff m = \frac{1}{3}$$
- **Kết luận:** $m = \dfrac{1}{3}$.""",
            },
            {
                "source_label": "Ví dụ 3 · Vận dụng cao (CSN lùi vô hạn & Nghiệm phương trình)",
                "prompt_markdown": r"""a) Biểu diễn số thập phân vô hạn tuần hoàn $A = 0{,}(36) = 0{,}363636\dots$ dưới dạng phân số tối giản bằng tổng cấp số nhân lùi vô hạn.
b) Chứng minh rằng phương trình $x^3 - 3x + 1 = 0$ có đúng $3$ nghiệm thực phân biệt thuộc khoảng $(-2; 2)$.""",
                "hint_markdown": r"""**Bình luận tư duy:** Ở câu b, chia khoảng $(-2; 2)$ thành $3$ khoảng nhỏ rời nhau sao cho giá trị hàm đa thức đổi dấu ở hai đầu mỗi khoảng.""",
                "solution_markdown": r"""- **Câu a:** Tách $A$ thành tổng cấp số nhân lùi vô hạn:
  $$A = \frac{36}{100} + \frac{36}{100^2} + \frac{36}{100^3} + \dots$$
  Đây là cấp số nhân lùi vô hạn có $u_1 = \dfrac{36}{100}$ và công bội $q = \dfrac{1}{100}$ ($\lvert q \rvert < 1$). Suy ra:
  $$A = \frac{u_1}{1 - q} = \frac{36/100}{1 - 1/100} = \frac{36}{99} = \frac{4}{11}$$
- **Câu b:** Xét hàm số $f(x) = x^3 - 3x + 1$. Vì $f(x)$ là hàm đa thức nên liên tục trên $\mathbb{R}$, do đó liên tục trên mọi đoạn con của $[-2; 2]$.
  Tính giá trị tại các điểm chọn:
  - $f(-2) = (-2)^3 - 3(-2) + 1 = -1 < 0$;
  - $f(0) = 1 > 0$;
  - $f(1) = 1 - 3 + 1 = -1 < 0$;
  - $f(2) = 8 - 6 + 1 = 3 > 0$.
  Vì $f(-2)\cdot f(0) < 0$, $f(0)\cdot f(1) < 0$ và $f(1)\cdot f(2) < 0$ nên phương trình $f(x) = 0$ có ít nhất $1$ nghiệm trong mỗi khoảng rời nhau $(-2; 0)$, $(0; 1)$ và $(1; 2)$. Mặt khác phương trình bậc $3$ có tối đa $3$ nghiệm thực, suy ra phương trình có **đúng $3$ nghiệm thực phân biệt** trong $(-2; 2)$.""",
            },
        ],
        "quiz": [
            _mc(
                "Giới hạn $\\lim \\dfrac{4n - 1}{2n + 3}$ bằng:",
                ["$4$", "$2$", "$-\\dfrac{1}{3}$", "$0$"],
                1,
                "Tỉ số hệ số bậc cao nhất của tử và mẫu là $\\dfrac{4}{2} = 2$.",
            ),
            _mc(
                "Tổng của cấp số nhân lùi vô hạn $1 + \\dfrac{1}{2} + \\dfrac{1}{4} + \\dfrac{1}{8} + \\dots$ bằng:",
                ["$1$", "$2$", "$\\dfrac{3}{2}$", "$+\\infty$"],
                1,
                "$u_1 = 1$, $q = \\dfrac{1}{2} \\Rightarrow S = \\dfrac{1}{1 - \\frac{1}{2}} = 2$.",
            ),
            _mc(
                "Giới hạn $\\lim_{x \\to 1^+} \\dfrac{2x + 1}{x - 1}$ bằng:",
                ["$2$", "$0$", "$+\\infty$", "$-\\infty$"],
                2,
                "Khi $x \\to 1^+$, tử tiến tới $3 > 0$, mẫu tiến tới $0^+$ nên giới hạn bằng $+\\infty$.",
            ),
            _mc(
                "Hàm số $y = \\dfrac{x + 1}{x - 2}$ gián đoạn tại điểm nào?",
                ["$x = -1$", "$x = 0$", "$x = 2$", "Không gián đoạn"],
                2,
                "Hàm phân thức hữu tỉ không xác định tại $x = 2$ nên gián đoạn tại $x = 2$.",
            ),
            _tf(
                "Cho hàm số $f(x) = \\dfrac{x^2 - 9}{x - 3}$ khi $x \\neq 3$, và $f(3) = 2m - 4$. Xét các khẳng định sau:",
                [
                    "Với mọi $x \\neq 3$, ta có $f(x) = x + 3$.",
                    "$\\lim_{x \\to 3} f(x) = 6$.",
                    "Khi $m = 3$, hàm số liên tục tại $x = 3$.",
                    "Có duy nhất một giá trị của $m$ để hàm số liên tục trên toàn bộ $\\mathbb{R}$.",
                ],
                [True, True, False, True],
                "a) Đúng. b) Đúng. c) Sai (khi $m = 3$ thì $f(3) = 2 \\neq 6$). d) Đúng ($2m - 4 = 6 \\Leftrightarrow m = 5$).",
            ),
            _sa(
                "Tính giới hạn $\\lim_{x \\to 3} \\dfrac{x^2 - 5x + 6}{x - 3}$.",
                ["1"],
                1,
                "$\\lim_{x \\to 3} \\dfrac{(x - 2)(x - 3)}{x - 3} = \\lim_{x \\to 3}(x - 2) = 1$.",
            ),
            _sa(
                "Tìm giá trị của $m$ để hàm số $f(x) = \\dfrac{x^2 - 9}{x - 3}$ khi $x \\neq 3$ và $f(3) = 2m - 4$ liên tục tại $x = 3$.",
                ["5"],
                5,
                "Hàm liên tục tại $x = 3 \\Leftrightarrow f(3) = \\lim_{x \\to 3} f(x) \\Leftrightarrow 2m - 4 = 6 \\Leftrightarrow m = 5$.",
            ),
        ],
    },

    # =========================================================================
    # CHUYÊN ĐỀ 4: HÀM SỐ MŨ VÀ HÀM SỐ LÔGARIT
    # =========================================================================
    {
        "id": "math-11-ch4-mu-logarit",
        "subject_id": "math",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chuyên đề 4: Hàm số mũ và Hàm số lôgarit",
        "title": "Hàm số mũ và Hàm số lôgarit",
        "summary": "Lũy thừa, quy tắc lôgarit, chiều biến thiên, phương trình – bất phương trình mũ & lôgarit và ứng dụng.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 104,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Sau khi học xong chuyên đề này, em sẽ nắm chắc toàn bộ kiến thức mũ và lôgarit:
> - Vận dụng thành thạo phép tính lũy thừa với số mũ nguyên, hữu tỉ, thực và các quy tắc biến đổi lôgarit (tích, thương, lũy thừa, đổi cơ số).
> - Phân tích chính xác tập xác định, tập giá trị, tiệm cận, chiều biến thiên và nhận diện đồ thị của hàm số mũ $y = a^x$ và hàm số lôgarit $y = \log_a x$ ($0 < a \neq 1$).
> - Giải thành thạo phương trình, bất phương trình mũ – lôgarit cơ bản, đặt ẩn phụ và giải các bài toán thực tế về lãi kép, phóng xạ, độ pH, thang Richter.

![Sơ đồ trực quan: Đồ thị hàm số mũ và hàm số lôgarit đối xứng nhau qua đường thẳng y = x](/diagrams/math/math-11-ch4-mu-logarit.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** **Bản chất hàm ngược giữa Mũ và Lôgarit:** Kí hiệu $\log_a b$ (với $0 < a \neq 1,\; b > 0$) trả lời một câu hỏi duy nhất: *"Phải nâng cơ số $a$ lên lũy thừa bao nhiêu để thu được $b$?"*. Vì phép lấy lôgarit là phép **đảo ngược hoàn toàn** của phép nâng lũy thừa, nên về mặt hình học, đồ thị $y = a^x$ và đồ thị $y = \log_a x$ luôn **đối xứng nhau qua đường phân giác $y = x$**: mọi tính chất $(x \leftrightarrow y)$ hoán đổi cho nhau — tập xác định $\mathbb{R}$ của hàm mũ trở thành tập giá trị $\mathbb{R}$ của hàm lôgarit, điểm cố định $(0; 1)$ đổi thành $(1; 0)$, và tiệm cận ngang $Ox$ biến thành tiệm cận đứng $Oy$!

#### 2.1. Hệ thống công thức Lũy thừa và Lôgarit

Định nghĩa và hai hằng đẳng thức khử mũ – lôgarit ($0 < a \neq 1,\; b > 0$):
$$\log_a b = \alpha \iff a^\alpha = b, \qquad a^{\log_a b} = b, \qquad \log_a(a^\alpha) = \alpha$$

Quy tắc lôgarit của tích, thương và lũy thừa ($M, N > 0$):
$$\log_a(MN) = \log_a M + \log_a N, \qquad \log_a\left(\frac{M}{N}\right) = \log_a M - \log_a N, \qquad \log_a(M^\alpha) = \alpha\log_a M$$

Công thức đổi cơ số lôgarit ($0 < a, b, c \neq 1$):
$$\log_a b = \frac{\log_c b}{\log_c a}, \qquad \log_{a^k} b = \frac{1}{k}\log_a b, \qquad \log_a b \cdot \log_b c = \log_a c$$

Mô hình tăng trưởng lãi kép và phân rã phóng xạ (chu kì bán rã $T$):
$$T_n = A(1 + r)^n, \qquad m(t) = m_0 \cdot \left(\frac{1}{2}\right)^{t/T}$$

| Nhóm kiến thức | Công thức chuẩn | Điều kiện tồn tại bắt buộc |
| :--- | :--- | :--- |
| Lũy thừa hữu tỉ & thực | $a^{m/n} = \sqrt[n]{a^m}$; $a^{-\alpha} = \dfrac{1}{a^\alpha}$; $a^\alpha \cdot a^\beta = a^{\alpha+\beta}$; $(a^\alpha)^\beta = a^{\alpha\beta}$ | $a > 0$ (mũ không nguyên bắt buộc cơ số dương!) |
| Lôgarit đặc biệt | $\log_a 1 = 0$; $\log_a a = 1$; $\log x = \log_{10} x$; $\ln x = \log_e x$ ($e \approx 2{,}718$) | $0 < a \neq 1$ và biểu thức trong log dương |
| Đưa mũ ra khỏi log | $\log_{a^k}(b^m) = \dfrac{m}{k}\log_a b$; $\log_a(x^{2n}) = 2n\log_a\lvert x \rvert$ | Chú ý trị tuyệt đối $\lvert x \rvert$ khi hạ mũ chẵn! |

#### 2.2. Đối chiếu Hàm số mũ $y = a^x$ và Hàm số lôgarit $y = \log_a x$ ($0 < a \neq 1$)

| Đặc trưng | Hàm số mũ $y = a^x$ | Hàm số lôgarit $y = \log_a x$ |
| :--- | :--- | :--- |
| Tập xác định & Tập giá trị | $D = \mathbb{R}$; tập giá trị $T = (0; +\infty)$ | $D = (0; +\infty)$; tập giá trị $T = \mathbb{R}$ |
| Điểm cố định & Đường tiệm cận | Luôn đi qua $(0; 1)$; tiệm cận ngang $Ox$ ($y = 0$) | Luôn đi qua $(1; 0)$; tiệm cận đứng $Oy$ ($x = 0$) |
| Khi $a > 1$ (đồng biến) | $a^u > a^v \iff u > v$ (**giữ nguyên chiều**) | $\log_a u > \log_a v \iff u > v > 0$ (**giữ nguyên chiều**) |
| Khi $0 < a < 1$ (nghịch biến) | $a^u > a^v \iff u < v$ (**đổi chiều BPT!**) | $\log_a u > \log_a v \iff 0 < u < v$ (**đổi chiều BPT!**) |

> **[Công thức trọng tâm]** **Phương trình mũ và lôgarit cơ bản ($0 < a \neq 1$):**
> - $a^{f(x)} = b$: nếu $b \le 0$ thì **vô nghiệm** ngay; nếu $b > 0$ thì tương đương $f(x) = \log_a b$.
> - $\log_a f(x) = b \iff f(x) = a^b$ (lưu ý $a^b > 0$ sẵn rồi nên không cần đặt thêm điều kiện $f(x) > 0$ ở phương trình cơ bản, **nhưng bắt buộc đặt $f(x) > 0$ khi giải bất phương trình lôgarit**!).

### 3. Phân dạng toán & Phương pháp giải chi tiết

#### Dạng 1: Biến đổi, rút gọn và tính biểu thức mũ – lôgarit theo tham số
- **Nhận diện:** Rút gọn biểu thức chứa căn lồng nhau $a^{m/n}$ hoặc cho $a = \log_2 3$, tính $\log_{12} 18$.
- **Các bước giải:** Bước 1: Chuyển mọi căn thức về dạng lũy thừa hữu tỉ; phân tích các số trong log ra thừa số nguyên tố $\to$ Bước 2: Dùng công thức đổi cơ số đưa toàn bộ về cùng một cơ số chuẩn (thường là $2, 3$ hoặc $10$) $\to$ Bước 3: Tách tích thành tổng, thương thành hiệu, hạ số mũ.

#### Dạng 2: Tìm tập xác định & Đọc cơ số từ đồ thị
- **Nhận diện:** Tìm ĐKXĐ của $\log_a f(x)$ hoặc so sánh $a, b, c$ khi nhìn đồ thị $y = a^x, y = b^x, y = \log_c x$.
- **Các bước giải:** Bước 1: Đặt biểu thức trong log $> 0$ (nếu có căn hoặc mẫu kết hợp giao điều kiện) $\to$ Bước 2: Để so sánh cơ số hàm mũ $y = a^x$, kẻ đường thẳng đứng **$x = 1$** cắt đồ thị tại tung độ chính bằng $a$ $\to$ Bước 3: Để so sánh cơ số hàm lôgarit $y = \log_a x$, kẻ đường thẳng ngang **$y = 1$** cắt đồ thị tại hoành độ chính bằng $a$!

#### Dạng 3: Giải phương trình và bất phương trình mũ – lôgarit
- **Nhận diện:** Cùng cơ số ($2^{x^2-3x} = 16$), khác cơ số ($2^x = 3^{x-1}$), hoặc dạng bậc hai theo $a^x$, $\log_a x$.
- **Các bước giải:** Bước 1: Đặt ĐKXĐ cho mọi biểu thức trong log $\to$ Bước 2: Đưa về cùng cơ số, lôgarit hóa hai vế, hoặc đặt ẩn phụ $t = a^x > 0$ / $t = \log_a x \in \mathbb{R}$ $\to$ Bước 3: Kiểm tra kỹ **cơ số $a > 1$ hay $0 < a < 1$** khi khử cơ số trong bất phương trình rồi giao với ĐKXĐ.

#### Dạng 4: Bài toán tăng trưởng thực tế
- **Nhận diện:** Gửi tiết kiệm lãi kép, tăng trưởng dân số, chu kì bán rã đồng vị phóng xạ, độ pH dung dịch ($\text{pH} = -\log[\text{H}^+]$), cường độ động đất Richter.
- **Các bước giải:** Bước 1: Nhận diện đại lượng đầu $A$ và tỉ lệ $r$ (hoặc chu kì $T$) $\to$ Bước 2: Lập phương trình/bất phương trình mũ theo thời gian $t$ $\to$ Bước 3: Lấy lôgarit hai vế để rút ra $t$, chú ý yêu cầu làm tròn lên số nguyên năm hay số thập phân.

> **[Ví dụ minh họa]** **Đề bài:** Giải: a) Phương trình $4^x - 5\cdot 2^x + 4 = 0$; b) Bất phương trình $\log_{1/3}(2x - 1) \ge -2$.
> **Phân tích & Lời giải:**
> - **a)** Viết $4^x = (2^x)^2$ và đặt ẩn phụ $t = 2^x$ ($t > 0$). Phương trình trở thành $t^2 - 5t + 4 = 0 \iff t = 1$ hoặc $t = 4$ (đều thỏa mãn $t > 0$).
>   - $t = 1 \Rightarrow 2^x = 1 \iff x = 0$; $t = 4 \Rightarrow 2^x = 4 \iff x = 2$. Vậy tập nghiệm $S = \{0; 2\}$.
> - **b)** Điều kiện xác định: $2x - 1 > 0 \iff x > \dfrac{1}{2}$.
>   Vì cơ số $a = \dfrac{1}{3} \in (0; 1)$ nên khi mũ hóa phải **đổi chiều bất phương trình**: $2x - 1 \le \left(\dfrac{1}{3}\right)^{-2} = 9 \iff 2x \le 10 \iff x \le 5$.
>   Kết hợp điều kiện $x > \dfrac{1}{2}$, tập nghiệm là $S = \left(\dfrac{1}{2}; 5\right]$.

### 4. Sai lầm cần tránh, Mẹo giải nhanh & Ứng dụng

> **[Bẫy & Sai lầm thường gặp]**
> 1. **Quên đổi chiều bất phương trình khi cơ số nằm trong $(0; 1)$:** Với $\left(\frac{1}{2}\right)^u > \left(\frac{1}{2}\right)^v$ hay $\log_{0{,}5} u \le \log_{0{,}5} v$, bắt buộc phải **đảo ngược dấu** ngay khi bỏ cơ số!
> 2. **Quên chặn đầu dưới $f(x) > 0$ trong bất phương trình lôgarit:** Ví dụ $\log_2(x - 1) \le 3$ nếu chỉ giải $x - 1 \le 8 \Rightarrow x \le 9$ mà quên $x > 1$ sẽ nhận nhầm vô số nghiệm âm!
> 3. **Nhầm lẫn "lôgarit của tổng" thành "tổng các lôgarit":** $\log_a(M + N) \neq \log_a M + \log_a N$; công thức đúng là **tích** bên trong thành **tổng** bên ngoài!
> 4. **Mất nghiệm khi hạ số mũ chẵn trong lôgarit:** $\log_2(x^2) = 2\log_2\lvert x \rvert$ (tập xác định $x \neq 0$), không được viết cẩu thả thành $2\log_2 x$ (làm mất toàn bộ nghiệm $x < 0$).

> **[Mẹo giải nhanh]**
> - **Mẹo nhìn đồ thị đọc cơ số trong 2 giây:** Với họ hàm mũ $y = a^x$, kẻ đường $x = 1$ (đồ thị nào nằm **cao hơn** có cơ số lớn hơn). Với họ hàm lôgarit $y = \log_a x$, kẻ đường $y = 1$ (đồ thị nào cắt **xa trục $Oy$ hơn** có cơ số lớn hơn).
> - **Mẹo kiểm tra biểu thức log bằng CASIO:** Gán $a = 2{,}3;\; b = 3{,}7$ rồi bấm biểu thức gốc trừ kết quả rút gọn; nếu ra $0$ thì biến đổi hoàn toàn chính xác.
> - **Đưa cơ số phân số về cơ số lớn hơn $1$ trước:** Luôn viết $\log_{1/a} u = -\log_a u$ và $(1/a)^u = a^{-u}$ để tránh quên đổi chiều bất phương trình!

> **[Ứng dụng thực tế]** Thang lôgarit giúp con người đo những đại lượng biến thiên hàng tỉ lần một cách gọn gàng: thang độ lớn động đất **Richter** (mỗi cấp tăng $1$ độ tương ứng biên độ rung tăng gấp $10$ lần), độ ồn âm thanh **decibel (dB)**, độ axit-bazơ **pH** trong Hóa học, định tuổi cổ vật khảo cổ bằng đồng vị **Carbon-14** ($T \approx 5\,730$ năm), và tính toán **lãi kép** trong tài chính – ngân hàng.""",
        "exercises": [
            {
                "source_label": "Ví dụ 1 · Chuyên đề 4 (Toán 11)",
                "prompt_markdown": "Giải: a) Phương trình $2^{x^2 - 3x} = 16$; b) Bất phương trình $\\log_2(x - 1) \\le 3$.",
                "hint_markdown": "**Bình luận tư duy:** Nếu cơ số là $1/2$ thay vì $2$ thì dấu \"$\\le$\" sẽ đảo thành \"$\\ge$\" ngay khi khử log.",
                "solution_markdown": "- a) Vì $16 = 2^4$, phương trình tương đương $x^2 - 3x = 4 \\Leftrightarrow x^2 - 3x - 4 = 0 \\Leftrightarrow x = -1$ hoặc $x = 4$.\n- b) Điều kiện xác định: $x - 1 > 0 \\Leftrightarrow x > 1$. Vì cơ số $2 > 1$ nên $\\log_2(x - 1) \\le 3 \\Leftrightarrow x - 1 \\le 2^3 = 8 \\Leftrightarrow x \\le 9$. Kết hợp điều kiện, tập nghiệm là $S = (1; 9]$.",
            },
            {
                "source_label": "Ví dụ 2 · Vận dụng (Đổi cơ số và biểu diễn lôgarit)",
                "prompt_markdown": r"""Đặt $a = \log_2 3$ và $b = \log_2 5$. Hãy biểu diễn $\log_6 45$ theo $a$ và $b$.""",
                "hint_markdown": r"""**Bình luận tư duy:** Cả $a$ và $b$ đều đang có chung cơ số $2$, nên bước đầu tiên chắc chắn là đổi $\log_6 45$ về cơ số $2$ rồi phân tích $45$ và $6$ ra thừa số nguyên tố.""",
                "solution_markdown": r"""- **Bước 1 (Đổi về cơ số $2$):**
  $$\log_6 45 = \frac{\log_2 45}{\log_2 6}$$
- **Bước 2 (Phân tích thừa số nguyên tố và tách log tích):**
  - Tử số: $\log_2 45 = \log_2(3^2 \cdot 5) = 2\log_2 3 + \log_2 5 = 2a + b$.
  - Mẫu số: $\log_2 6 = \log_2(2 \cdot 3) = \log_2 2 + \log_2 3 = 1 + a$.
- **Kết luận:** $\log_6 45 = \dfrac{2a + b}{1 + a}$.""",
            },
            {
                "source_label": "Ví dụ 3 · Thực tế (Bài toán lãi kép ngân hàng)",
                "prompt_markdown": r"""Anh Minh gửi tiết kiệm $100$ triệu đồng vào ngân hàng theo thể thức lãi kép, kì hạn $1$ năm, với lãi suất không đổi $6\%$/năm. Hỏi sau ít nhất bao nhiêu năm nguyên, tổng số tiền cả gốc lẫn lãi anh Minh nhận được sẽ vượt quá $150$ triệu đồng?""",
                "hint_markdown": r"""**Bình luận tư duy:** Dùng công thức lãi kép $T_n = A(1 + r)^n$, lập bất phương trình $T_n > 150$ rồi lấy lôgarit để tìm số năm $n$.""",
                "solution_markdown": r"""- Tổng số tiền nhận được sau $n$ năm gửi lãi kép là:
  $$T_n = 100 \cdot (1 + 0{,}06)^n = 100 \cdot (1{,}06)^n \text{ (triệu đồng)}$$
- Theo yêu cầu bài toán:
  $$100 \cdot (1{,}06)^n > 150 \iff (1{,}06)^n > 1{,}5$$
- Vì cơ số $1{,}06 > 1$, lấy lôgarit cơ số $1{,}06$ cả hai vế (giữ nguyên chiều):
  $$n > \log_{1{,}06}(1{,}5) = \frac{\ln 1{,}5}{\ln 1{,}06} \approx 6{,}96$$
- Vì $n$ là số nguyên dương nhỏ nhất lớn hơn $6{,}96$ nên chọn $n = 7$ (kiểm tra: sau $6$ năm được $\approx 141{,}85$ triệu; sau $7$ năm được $\approx 150{,}36$ triệu $> 150$ triệu).
- **Kết luận:** Sau ít nhất $7$ năm.""",
            },
        ],
        "quiz": [
            _mc(
                "Với $a > 0$, biểu thức $a^{1/3}\\cdot\\sqrt{a}$ bằng:",
                ["$a^{5/6}$", "$a^{1/6}$", "$a^{2/3}$", "$a^{2/5}$"],
                0,
                "$\\dfrac{1}{3} + \\dfrac{1}{2} = \\dfrac{5}{6}$ nên $a^{1/3}\\cdot a^{1/2} = a^{5/6}$.",
            ),
            _mc(
                "Tập xác định của hàm số $y = \\log_3(x - 4)$ là:",
                ["$[4; +\\infty)$", "$(4; +\\infty)$", "$\\mathbb{R} \\setminus \\{4\\}$", "$(0; +\\infty)$"],
                1,
                "Điều kiện: $x - 4 > 0 \\Leftrightarrow x > 4$, suy ra $D = (4; +\\infty)$.",
            ),
            _mc(
                "Hàm số nào sau đây nghịch biến trên $\\mathbb{R}$?",
                ["$y = 2^x$", "$y = \\left(\\dfrac{3}{2}\\right)^x$", "$y = \\left(\\dfrac{1}{3}\\right)^x$", "$y = e^x$"],
                2,
                "Cơ số $a = \\dfrac{1}{3} \\in (0; 1)$ nên hàm số $y = \\left(\\dfrac{1}{3}\\right)^x$ nghịch biến trên $\\mathbb{R}$.",
            ),
            _mc(
                "Nghiệm của phương trình $3^{2x - 1} = 27$ là:",
                ["$x = 1$", "$x = 2$", "$x = 3$", "$x = 4$"],
                1,
                "$3^{2x - 1} = 3^3 \\Leftrightarrow 2x - 1 = 3 \\Leftrightarrow x = 2$.",
            ),
            _tf(
                "Cho bất phương trình $\\left(\\dfrac{1}{2}\\right)^{x - 3} > 4$. Xét các khẳng định sau:",
                [
                    "Số $4$ có thể viết dưới dạng lũy thừa cơ số $1/2$ là $(1/2)^{-2}$.",
                    "Do cơ số $1/2 < 1$ nên bất phương trình tương đương $x - 3 > -2$.",
                    "Tập nghiệm của bất phương trình là $(-\\infty; 1)$.",
                    "Bất phương trình có đúng $1$ nghiệm nguyên dương.",
                ],
                [True, False, True, False],
                "a) Đúng. b) Sai (vì $1/2 < 1$ phải đổi chiều thành $x - 3 < -2$). c) Đúng ($x < 1$). d) Sai (không có nghiệm nguyên dương nào nhỏ hơn $1$).",
            ),
            _sa(
                "Tính giá trị biểu thức $P = \\log_2 8 + \\log_3 81 - \\log_5 25$.",
                ["5"],
                5,
                "$P = 3 + 4 - 2 = 5$.",
            ),
            _sa(
                "Có bao nhiêu số nguyên $x$ thỏa mãn bất phương trình $\\log_3(x - 2) < 2$?",
                ["8"],
                8,
                "Điều kiện $x > 2$ và $x - 2 < 3^2 = 9 \\Rightarrow 2 < x < 11 \\Rightarrow x \\in \\{3; 4; 5; 6; 7; 8; 9; 10\\}$, gồm $8$ số nguyên.",
            ),
        ],
    },

    # =========================================================================
    # CHUYÊN ĐỀ 5: ĐẠO HÀM
    # =========================================================================
    {
        "id": "math-11-ch5-dao-ham",
        "subject_id": "math",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chuyên đề 5: Đạo hàm",
        "title": "Đạo hàm và Ý nghĩa hình học, vật lí",
        "summary": "Bảng đạo hàm cơ bản và hàm hợp, quy tắc tính, phương trình tiếp tuyến và ý nghĩa vật lí v(t), a(t).",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 105,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Sau khi học xong chuyên đề này, em sẽ làm chủ công cụ trung tâm của Giải tích 11 và tiền đề trực tiếp cho Toán 12:
> - Hiểu sâu sắc định nghĩa đạo hàm tại một điểm, ý nghĩa hình học (hệ số góc tiếp tuyến) và ý nghĩa vật lí (vận tốc tức thời $v(t) = s'(t)$, gia tốc tức thời $a(t) = s''(t)$).
> - Thuộc lòng và vận dụng thành thạo bảng đạo hàm các hàm sơ cấp, quy tắc đạo hàm tổng/hiệu/tích/thương và quy tắc **đạo hàm hàm hợp**.
> - Lập chính xác phương trình tiếp tuyến của đồ thị hàm số trong mọi tình huống và tính thành thạo đạo hàm cấp hai $y''$.

![Sơ đồ trực quan: Ý nghĩa hình học của đạo hàm - cát tuyến tiến dần về tiếp tuyến tại M(x₀; y₀)](/diagrams/math/math-11-ch5-dao-ham.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** **Bản chất trực giác của Đạo hàm (Cầu nối Hình học – Vật lí – Giải tích):** Nếu tỉ số $\dfrac{f(x) - f(x_0)}{x - x_0}$ là **tốc độ thay đổi trung bình** trên đoạn $[x_0; x]$ (tức là hệ số góc của cát tuyến $MN$), thì khi ta thu hẹp khoảng cách $x \to x_0$, cát tuyến $MN$ quay dần về đúng **tiếp tuyến** tại $M(x_0; y_0)$. Vì thế đạo hàm $f'(x_0)$ vừa là **tốc độ biến thiên tức thời** (vận tốc tức thời $v(t_0)$ trong Vật lí), vừa là **độ dốc (hệ số góc $k$)** của đường cong ngay tại điểm $M$!

#### 2.1. Định nghĩa, Quy tắc tính và Ý nghĩa của Đạo hàm

Định nghĩa đạo hàm của hàm số $y = f(x)$ tại điểm $x_0$:
$$f'(x_0) = \lim_{x \to x_0} \frac{f(x) - f(x_0)}{x - x_0} = \lim_{\Delta x \to 0} \frac{f(x_0 + \Delta x) - f(x_0)}{\Delta x}$$

Quy tắc đạo hàm tích, thương và phân thức bậc nhất trên bậc nhất:
$$(u\cdot v)' = u'v + uv', \qquad \left(\frac{u}{v}\right)' = \frac{u'v - uv'}{v^2}, \qquad \left(\frac{ax + b}{cx + d}\right)' = \frac{ad - bc}{(cx + d)^2}$$

Phương trình tiếp tuyến tại tiếp điểm $M(x_0; y_0)$:
$$y = f'(x_0)(x - x_0) + y_0$$

Ý nghĩa vật lí của đạo hàm cấp một và đạo hàm cấp hai:
$$v(t) = s'(t), \qquad a(t) = v'(t) = s''(t)$$

#### 2.2. Bảng đạo hàm hàm sơ cấp & hàm hợp $u = u(x)$

| Hàm sơ cấp $f(x)$ | Đạo hàm $f'(x)$ | Hàm hợp $f(u)$ ($u = u(x)$) | Lưu ý điều kiện & Dấu |
| :--- | :--- | :--- | :--- |
| $C$ (hằng số); $x$ | $0$; $1$ | $(k\cdot u)' = k\cdot u'$ | Hằng số nhân ngoài được giữ nguyên |
| $x^n$ ($n \in \mathbb{N}^*$); $x^\alpha$ | $n x^{n-1}$; $\alpha x^{\alpha - 1}$ | $(u^n)' = n u^{n-1}\cdot u'$ | Hạ mũ, giảm mũ đi $1$, nhân $u'$ |
| $\dfrac{1}{x}$; $\sqrt{x}$ | $-\dfrac{1}{x^2}$; $\dfrac{1}{2\sqrt{x}}$ | $\left(\dfrac{1}{u}\right)' = -\dfrac{u'}{u^2}$; $(\sqrt{u})' = \dfrac{u'}{2\sqrt{u}}$ | Với $\sqrt{u}$ cần $u > 0$ |
| $\sin x$; $\cos x$ | $\cos x$; $-\sin x$ | $(\sin u)' = u'\cos u$; $(\cos u)' = -u'\sin u$ | Đạo hàm chữ **"c"** ($\cos, \cot$) luôn có dấu **trừ**! |
| $\tan x$; $\cot x$ | $\dfrac{1}{\cos^2 x}$; $-\dfrac{1}{\sin^2 x}$ | $(\tan u)' = \dfrac{u'}{\cos^2 u}$; $(\cot u)' = -\dfrac{u'}{\sin^2 u}$ | Chú ý $\dfrac{1}{\cos^2 x} = 1 + \tan^2 x$ |
| $e^x$; $a^x$ ($0 < a \neq 1$) | $e^x$; $a^x \ln a$ | $(e^u)' = u' e^u$; $(a^u)' = u' a^u \ln a$ | $e^x$ là hàm đặc biệt có đạo hàm bằng chính nó |
| $\ln x$; $\log_a x$ | $\dfrac{1}{x}$; $\dfrac{1}{x\ln a}$ | $(\ln u)' = \dfrac{u'}{u}$; $(\log_a u)' = \dfrac{u'}{u\ln a}$ | Điều kiện $u > 0$; $\ln a$ nằm ở **mẫu**! |

> **[Công thức trọng tâm]** **Phân loại $3$ bài toán viết phương trình tiếp tuyến $(d)$ của đồ thị $(C): y = f(x)$:**
> - **Loại 1 (Biết hoành độ tiếp điểm $x_0$):** Tính $y_0 = f(x_0)$ và $k = f'(x_0)$, thay trực tiếp vào $y = k(x - x_0) + y_0$.
> - **Loại 2 (Biết tung độ tiếp điểm $y_0$):** Giải phương trình $f(x_0) = y_0$ để tìm $x_0$, sau đó tính $k = f'(x_0)$ cho từng tiếp điểm.
> - **Loại 3 (Biết hệ số góc $k$):** Giải $f'(x_0) = k$ để tìm $x_0$. Nếu đề cho $(d) \parallel \Delta: y = ax + b$ thì $k = a$ (nhớ **loại** nghiệm nếu tiếp tuyến trùng $\Delta$); nếu $(d) \perp \Delta$ thì $k = -\dfrac{1}{a}$.

### 3. Phân dạng toán & Phương pháp giải chi tiết

#### Dạng 1: Tính đạo hàm cấp một bằng quy tắc và đạo hàm hàm hợp
- **Nhận diện:** Biểu thức chứa lũy thừa bậc cao $(ax+b)^n$, căn thức, lượng giác góc phức $\sin(2x+1)$, hàm mũ $e^{u}$, logarit $\ln(u)$ hoặc tích/thương của chúng.
- **Các bước giải:** Bước 1: Quan sát phép toán **ngoài cùng** (tổng, tích, thương hay hàm hợp) $\to$ Bước 2: Áp dụng quy tắc "bóc vỏ hành" từ lớp ngoài vào lớp trong, mỗi lần bóc một lớp hợp phải nhân thêm $u'$ $\to$ Bước 3: Rút gọn biểu thức cuối cùng.

#### Dạng 2: Tính đạo hàm cấp hai $y''$ & Chứng minh hệ thức đạo hàm
- **Nhận diện:** Yêu cầu tính $f''(x)$, $f''(x_0)$ hoặc chứng minh $y'' + 4y = 0$, $x y'' + y' = 0$.
- **Các bước giải:** Bước 1: Tính và rút gọn thật gọn đạo hàm cấp một $y'$ $\to$ Bước 2: Lấy đạo hàm thêm một lần nữa để được $y'' = (y')'$ $\to$ Bước 3: Thay $y, y', y''$ vào vế trái hệ thức cần chứng minh để rút gọn ra vế phải.

#### Dạng 3: Viết phương trình tiếp tuyến của đồ thị hàm số
- **Nhận diện:** Tiếp tuyến tại điểm $M(x_0; y_0)$, tiếp tuyến tại giao điểm với trục $Ox, Oy$, hoặc tiếp tuyến song song / vuông góc với đường thẳng $\Delta$.
- **Các bước giải:** Bước 1: Tính $f'(x)$ $\to$ Bước 2: Tìm đủ bộ ba $(x_0; y_0; k = f'(x_0))$ theo đúng loại đề cho $\to$ Bước 3: Viết $y = k(x - x_0) + y_0$, thu gọn về $y = kx + b$ và đối chiếu điều kiện (đặc biệt điều kiện **không trùng** $\Delta$ khi song song!).

#### Dạng 4: Bài toán ý nghĩa vật lí (Vận tốc, Gia tốc, Cực trị tức thời)
- **Nhận diện:** Cho phương trình chuyển động $s(t)$ hoặc điện lượng $q(t)$, hỏi vận tốc tức thời, gia tốc tức thời, thời điểm xe dừng hẳn hoặc thời điểm vận tốc lớn nhất.
- **Các bước giải:** Bước 1: Lấy $v(t) = s'(t)$ và $a(t) = v'(t) = s''(t)$ $\to$ Bước 2: Chuyển yêu cầu vật lí thành phương trình Toán (xe dừng hẳn $\Leftrightarrow v(t) = 0$; vận tốc cực đại trên tam thức bậc hai $\Leftrightarrow t = -\frac{b}{2a}$ hoặc $a(t) = 0$) $\to$ Bước 3: Kiểm tra đơn vị ($\text{m/s}$, $\text{m/s}^2$).

> **[Ví dụ minh họa]** **Đề bài:** Viết phương trình tiếp tuyến của đồ thị $(C): y = \dfrac{2x - 1}{x - 1}$ biết tiếp tuyến song song với đường thẳng $\Delta: y = -x + 5$.
> **Phân tích & Lời giải:**
> - **Bước 1 (Tính đạo hàm):** Tập xác định $x \neq 1$. Áp dụng công thức nhanh phân thức bậc nhất: $y' = \dfrac{2\cdot(-1) - (-1)\cdot 1}{(x - 1)^2} = \dfrac{-1}{(x - 1)^2}$.
> - **Bước 2 (Tìm hoành độ tiếp điểm):** Vì tiếp tuyến song song với $\Delta: y = -x + 5$ nên hệ số góc của tiếp tuyến là $k = -1$. Ta giải:
>   $y'(x_0) = -1 \iff \dfrac{-1}{(x_0 - 1)^2} = -1 \iff (x_0 - 1)^2 = 1 \iff x_0 = 2$ hoặc $x_0 = 0$.
> - **Bước 3 (Viết phương trình & đối chiếu điều kiện song song):**
>   - Với $x_0 = 2 \Rightarrow y_0 = \dfrac{2\cdot 2 - 1}{2 - 1} = 3 \Rightarrow y = -1(x - 2) + 3 \iff y = -x + 5$: **trùng với $\Delta$ nên LOẠI!**
>   - Với $x_0 = 0 \Rightarrow y_0 = \dfrac{-1}{-1} = 1 \Rightarrow y = -1(x - 0) + 1 \iff y = -x + 1$: song song với $\Delta$ (**NHẬN**).
> - **Kết luận:** Có duy nhất một tiếp tuyến thỏa mãn là $y = -x + 1$.

### 4. Sai lầm cần tránh, Mẹo giải nhanh & Ứng dụng

> **[Bẫy & Sai lầm thường gặp]**
> 1. **Quên nhân $u'$ trong đạo hàm hàm hợp (lỗi phổ biến số 1!):** Đạo hàm của $\sin(3x)$ là $3\cos(3x)$ (không phải $\cos(3x)$); đạo hàm của $e^{x^2}$ là $2x\cdot e^{x^2}$ (không phải $e^{x^2}$).
> 2. **Quên loại tiếp tuyến bị trùng đường thẳng $\Delta$:** Như ở Ví dụ minh họa trên, nếu không thu gọn $y = -x + 5$ để đối chiếu với $\Delta$ sẽ kết luận nhầm là có $2$ tiếp tuyến!
> 3. **Nhầm đạo hàm $a^x$ với hàm lũy thừa $x^n$:** $(2^x)' = 2^x \ln 2$, tuyệt đối **không** viết thành $x\cdot 2^{x-1}$!
> 4. **Đổi sai dấu tử số trong quy tắc thương và đạo hàm $\cos x, \cot x$:** $\left(\dfrac{u}{v}\right)' = \dfrac{u'v - uv'}{v^2}$ (phải lấy $u'v$ **trừ** $uv'$); và nhớ $(\cos x)' = -\sin x$, $(1/x)' = -1/x^2$.

> **[Mẹo giải nhanh]**
> - **Quy tắc chữ "C" mang dấu trừ:** Trong 4 hàm lượng giác ($\sin, \cos, \tan, \cot$), đúng hai hàm bắt đầu bằng chữ **c** ($\cos, \cot$) có dấu **trừ** ở đạo hàm!
> - **Kiểm tra đạo hàm cực chuẩn bằng phím $\left.\dfrac{d}{dx}\right|_{x=a}$ trên CASIO:** Chọn một giá trị bất kì $x = 1{,}37$ (thuộc TXĐ), bấm $\left.\dfrac{d}{dx}(\text{hàm gốc})\right|_{x=1{,}37}$ rồi trừ đi giá trị biểu thức đạo hàm em vừa tính tại $x = 1{,}37$; nếu kết quả bằng $0$ (cỡ $10^{-9}$) thì đạo hàm đúng $100\%$!
> - **Kiểm tra nhanh tiếp tuyến:** Thay $x = x_0$ vào phương trình tiếp tuyến vừa lập phải trả ra đúng $y_0 = f(x_0)$.

> **[Ứng dụng thực tế]** Đạo hàm là động cơ toán học của thế giới hiện đại: cảm biến tốc độ và hệ thống phanh ABS tính vận tốc – gia tốc tức thời để chống bó cứng bánh xe; trong Kinh tế học, đạo hàm hàm chi phí $C'(x)$ là **chi phí cận biên** giúp doanh nghiệp tối ưu lợi nhuận; trong Trí tuệ nhân tạo (Machine Learning), thuật toán **Gradient Descent** dùng đạo hàm để tìm đường dốc nhất giúp mạng nơ-ron học nhanh và chính xác.""",
        "exercises": [
            {
                "source_label": "Ví dụ 1 · Chuyên đề 5 (Toán 11)",
                "prompt_markdown": "Viết phương trình tiếp tuyến của đồ thị hàm số $y = x^3 - 3x^2 + 2x + 1$ tại điểm có hoành độ $x_0 = 2$.",
                "hint_markdown": "**Bình luận tư duy:** Kiểm tra nhanh: thay $x = 2$ vào $y = 2x - 3$ được $y = 1$, khớp đúng tung độ tiếp điểm.",
                "solution_markdown": "Ta có $y' = 3x^2 - 6x + 2$. Tại $x_0 = 2$: $y_0 = 2^3 - 3\\cdot 2^2 + 2\\cdot 2 + 1 = 1$; hệ số góc $k = y'(2) = 3\\cdot 4 - 6\\cdot 2 + 2 = 2$.\nPhương trình tiếp tuyến: $y = 2(x - 2) + 1 \\Leftrightarrow y = 2x - 3$.",
            },
            {
                "source_label": "Ví dụ 2 · Vận dụng (Đạo hàm hàm hợp & Đạo hàm cấp hai)",
                "prompt_markdown": r"""Tính: a) Đạo hàm cấp một của hàm số $f(x) = \sqrt{x^2 + 3x}$; b) Đạo hàm cấp hai của hàm số $g(x) = \sin(2x) + e^{-x}$.""",
                "hint_markdown": r"""**Bình luận tư duy:** Ở câu a dùng $(\sqrt{u})' = \dfrac{u'}{2\sqrt{u}}$; ở câu b chú ý dấu trừ khi lấy đạo hàm liên tiếp của $\cos(2x)$ và $e^{-x}$.""",
                "solution_markdown": r"""- **Câu a:** Điều kiện để tồn tại đạo hàm là $x^2 + 3x > 0$ ($x < -3$ hoặc $x > 0$). Áp dụng quy tắc đạo hàm hàm hợp $(\sqrt{u})' = \dfrac{u'}{2\sqrt{u}}$ với $u = x^2 + 3x$:
  $$f'(x) = \frac{(x^2 + 3x)'}{2\sqrt{x^2 + 3x}} = \frac{2x + 3}{2\sqrt{x^2 + 3x}}$$
- **Câu b:**
  - Đạo hàm cấp một: $g'(x) = (2x)'\cos(2x) + (-x)'e^{-x} = 2\cos(2x) - e^{-x}$.
  - Đạo hàm cấp hai: $g''(x) = 2\cdot\big(-2\sin(2x)\big) - (-1)e^{-x} = -4\sin(2x) + e^{-x}$.""",
            },
            {
                "source_label": "Ví dụ 3 · Thực tế (Vận tốc, gia tốc & Quãng đường phanh ô tô)",
                "prompt_markdown": r"""Một ô tô đang chạy đều với vận tốc $20\text{ m/s}$ thì người lái đạp phanh. Kể từ lúc đạp phanh ($t = 0$), quãng đường ô tô đi được sau $t$ giây tuân theo công thức $s(t) = 20t - 2{,}5t^2$ (mét). Hãy tính gia tốc tức thời của xe, thời gian để xe dừng hẳn và quãng đường xe trượt thêm được kể từ lúc đạp phanh đến khi dừng.""",
                "hint_markdown": r"""**Bình luận tư duy:** Xe dừng hẳn tương ứng với điều kiện vận tốc tức thời $v(t) = s'(t) = 0$; sau khi tìm được $t_{\text{dừng}}$, thay ngược vào $s(t)$.""",
                "solution_markdown": r"""- **Bước 1 (Tìm vận tốc và gia tốc tức thời):**
  - Vận tốc tức thời: $v(t) = s'(t) = 20 - 5t\text{ (m/s)}$.
  - Gia tốc tức thời: $a(t) = v'(t) = s''(t) = -5\text{ (m/s}^2\text{)}$ (dấu âm thể hiện chuyển động chậm dần đều).
- **Bước 2 (Thời điểm xe dừng hẳn):** Xe dừng hẳn khi $v(t) = 0 \iff 20 - 5t = 0 \iff t = 4\text{ (giây)}$.
- **Bước 3 (Quãng đường phanh):** Thay $t = 4$ vào $s(t)$:
  $$s(4) = 20\cdot 4 - 2{,}5\cdot 4^2 = 80 - 40 = 40\text{ (m)}$$
- **Kết luận:** Gia tốc là $-5\text{ m/s}^2$; sau $4$ giây xe dừng hẳn và đi thêm được $40\text{ m}$.""",
            },
        ],
        "quiz": [
            _mc(
                "Đạo hàm của hàm số $y = x^4 - 2x^2 + 5$ là:",
                ["$4x^3 - 4x$", "$4x^3 - 2x$", "$4x^3 - 4x + 5$", "$x^3 - 4x$"],
                0,
                "$y' = 4x^3 - 4x$.",
            ),
            _mc(
                "Đạo hàm của hàm số $y = e^{3x}$ là:",
                ["$e^{3x}$", "$3e^{3x}$", "$3x\\cdot e^{3x-1}$", "$\\dfrac{e^{3x}}{3}$"],
                1,
                "$(e^u)' = u'e^u \\Rightarrow (e^{3x})' = 3e^{3x}$.",
            ),
            _mc(
                "Đạo hàm của hàm số $y = \\cos(2x)$ là:",
                ["$2\\sin(2x)$", "$-2\\sin(2x)$", "$-\\sin(2x)$", "$2\\cos(2x)$"],
                1,
                "$(\\cos u)' = -u'\\sin u \\Rightarrow (\\cos 2x)' = -2\\sin(2x)$.",
            ),
            _mc(
                "Đạo hàm cấp hai của hàm số $y = x^3 - 5x$ là:",
                ["$3x^2 - 5$", "$6x$", "$6x - 5$", "$3x$"],
                1,
                "$y' = 3x^2 - 5 \\Rightarrow y'' = 6x$.",
            ),
            _tf(
                "Cho hàm số $f(x) = \\ln(x^2 + 1)$. Xét các khẳng định sau:",
                [
                    "Tập xác định của hàm số là $\\mathbb{R}$.",
                    "Đạo hàm của hàm số là $f'(x) = \\dfrac{2x}{x^2 + 1}$.",
                    "Hệ số góc tiếp tuyến của đồ thị tại điểm có hoành độ $x = 1$ là $2$.",
                    "Phương trình $f'(x) = 0$ có nghiệm duy nhất $x = 0$.",
                ],
                [True, True, False, True],
                "a) Đúng ($x^2 + 1 > 0, \\forall x$). b) Đúng. c) Sai ($f'(1) = \\dfrac{2}{2} = 1$). d) Đúng.",
            ),
            _sa(
                "Một chất điểm chuyển động theo phương trình $s(t) = t^3 - 3t^2 + 9t$ (mét, $t$ tính bằng giây). Tính vận tốc tức thời của chất điểm tại thời điểm $t = 2$ giây (đơn vị: $\\text{m/s}$).",
                ["9"],
                9,
                "$v(t) = s'(t) = 3t^2 - 6t + 9 \\Rightarrow v(2) = 12 - 12 + 9 = 9\\text{ m/s}$.",
                unit="m/s",
            ),
            _sa(
                "Cho hàm số $f(x) = \\dfrac{2x + 1}{x - 1}$. Tính $f'(2)$.",
                ["-3"],
                -3,
                "$f'(x) = \\dfrac{2\\cdot(-1) - 1\\cdot 1}{(x - 1)^2} = \\dfrac{-3}{(x - 1)^2} \\Rightarrow f'(2) = -3$.",
            ),
        ],
    },

    # =========================================================================
    # CHUYÊN ĐỀ 6: ĐƯỜNG THẲNG VÀ MẶT PHẲNG TRONG KHÔNG GIAN. QUAN HỆ SONG SONG
    # =========================================================================
    {
        "id": "math-11-ch6-song-song",
        "subject_id": "math",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chuyên đề 6: Đường thẳng và Mặt phẳng trong không gian. Quan hệ song song",
        "title": "Đường thẳng, Mặt phẳng trong không gian & Quan hệ song song",
        "summary": "Giao tuyến hai mặt phẳng, đường thẳng song song mặt phẳng, hai mặt phẳng song song và phép chiếu song song.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 106,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Sau khi học xong chuyên đề này, em sẽ xây dựng được tư duy hình học không gian 3D vững chắc:
> - Nắm chắc $4$ cách xác định mặt phẳng, tìm thành thạo giao tuyến hai mặt phẳng, giao điểm của đường thẳng với mặt phẳng và chứng minh ba điểm thẳng hàng / ba đường đồng quy.
> - Chứng minh thành thạo hai đường thẳng song song, đường thẳng song song mặt phẳng, hai mặt phẳng song song và áp dụng định lí Thales trong không gian.
> - Dựng chính xác thiết diện song song của hình chóp, hình lăng trụ; hiểu bản chất và các bất biến của **phép chiếu song song**.

![Sơ đồ trực quan: Quan hệ song song và thiết diện cắt hình chóp bởi mặt phẳng song song trong không gian 3D](/diagrams/math/math-11-ch6-song-song.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** **Bước nhảy tư duy từ phẳng 2D lên không gian 3D:** Trong mặt phẳng 2D, hai đường thẳng không có điểm chung bắt buộc phải song song; nhưng trong không gian 3D, chúng còn có thể **chéo nhau** (nằm ở hai tầng không gian khác nhau, giống như cầu vượt và đường bên dưới). Do đó, nguyên tắc vàng của hình học không gian là: **chỉ được phép lấy giao điểm của hai đường thẳng khi chứng minh được chúng cùng nằm trong một mặt phẳng!**

#### 2.1. Vị trí tương đối & Các định lí cốt lõi về Quan hệ song song

Dấu hiệu chứng minh đường thẳng song song với mặt phẳng:
$$d \not\subset (P), \quad d' \subset (P), \quad d \parallel d' \implies d \parallel (P)$$

Định lí giao tuyến khi đường thẳng song song với mặt phẳng:
$$d \parallel (P), \quad d \subset (Q), \quad (P) \cap (Q) = \Delta \implies \Delta \parallel d$$

Dấu hiệu chứng minh hai mặt phẳng song song:
$$a, b \subset (P), \quad a \cap b = \{I\}, \quad a \parallel (Q), \quad b \parallel (Q) \implies (P) \parallel (Q)$$

Tỉ số diện tích thiết diện song song đáy ($k = \dfrac{SA'}{SA}$):
$$\frac{S_{\text{thiết diện}}}{S_{\text{đáy}}} = k^2$$

| Cặp đối tượng | Các vị trí tương đối có thể xảy ra | Đặc điểm nhận biết chính |
| :--- | :--- | :--- |
| Hai đường thẳng $a, b$ | Trùng nhau; Cắt nhau; Song song (cùng **đồng phẳng**); **Chéo nhau** (không đồng phẳng) | Song song: đồng phẳng và không có điểm chung |
| Đường thẳng $d$ và mặt phẳng $(P)$ | $d \subset (P)$ (vô số điểm chung); $d$ cắt $(P)$ ($1$ điểm chung); $d \parallel (P)$ ($0$ điểm chung) | Chứng minh $d \parallel (P)$: tìm $1$ đường đại diện $d' \subset (P)$ song song $d$ |
| Hai mặt phẳng $(P)$ và $(Q)$ | Trùng nhau; Cắt nhau theo giao tuyến $\Delta$; Song song ($0$ điểm chung) | Nếu $(P) \parallel (Q)$ và $(R)$ cắt cả hai thì $2$ giao tuyến song song |

#### 2.2. Hình lăng trụ, Hình hộp & Phép chiếu song song

| Khái niệm | Tính chất trọng tâm cần nhớ | Điều KHÔNG bảo toàn / Dễ nhầm |
| :--- | :--- | :--- |
| Định lí về giao tuyến $3$ mặt phẳng | Ba mặt phẳng đôi một cắt nhau theo $3$ giao tuyến thì chúng hoặc **đồng quy** hoặc **đôi một song song** | Nếu đã có $d_1 \subset (P),\; d_2 \subset (Q),\; d_1 \parallel d_2$ thì giao tuyến $(P) \cap (Q)$ song song $d_1, d_2$ |
| Định lí Thales trong không gian | Ba mặt phẳng đôi một song song chắn trên hai cát tuyến bất kì các đoạn thẳng tương ứng tỉ lệ | Hai cát tuyến **không cần đồng phẳng** (có thể chéo nhau vẫn đúng!) |
| Hình lăng trụ & Hình hộp | Hai đáy là đa giác bằng nhau nằm trên $2$ mặt phẳng song song; các cạnh bên song song và bằng nhau; các mặt bên là **hình bình hành** | Trong hình hộp, $4$ đường chéo đồng quy tại trung điểm mỗi đường |
| Phép chiếu song song | Bảo toàn: **tính thẳng hàng**, **thứ tự điểm**, **tính song song** và **tỉ số độ dài** hai đoạn thẳng song song/trùng nhau | **KHÔNG** bảo toàn độ dài đoạn thẳng và số đo góc (hình vuông có thể chiếu thành hình bình hành, đường tròn thành elip) |

> **[Công thức trọng tâm]** **Bốn cách duy nhất xác định một mặt phẳng:** (1) Qua $3$ điểm không thẳng hàng; (2) Qua $1$ đường thẳng và $1$ điểm ngoài đường thẳng đó; (3) Qua $2$ đường thẳng cắt nhau; (4) Qua $2$ đường thẳng song song. Hai đường thẳng chéo nhau **không** xác định một mặt phẳng.

### 3. Phân dạng toán & Phương pháp giải chi tiết

#### Dạng 1: Tìm giao tuyến hai mặt phẳng $(P)$ và $(Q)$
- **Nhận diện:** Yêu cầu xác định $(P) \cap (Q)$ trong hình chóp hoặc hình lăng trụ.
- **Các bước giải:** Bước 1: Tìm điểm chung có sẵn (thường là đỉnh $S$ hoặc giao điểm có tên chung) $\to$ Bước 2: Nếu thấy $2$ đường $d_1 \subset (P)$ và $d_2 \subset (Q)$ **đồng phẳng không song song**, lấy giao điểm $I = d_1 \cap d_2$ để có điểm chung thứ $2$ $\to$ Bước 3: Nếu $d_1 \parallel d_2$, dùng ngay định lí giao tuyến song song (đi qua điểm chung $S$ và song song $d_1, d_2$).

#### Dạng 2: Tìm giao điểm đường thẳng $d$ với mặt phẳng $(P)$ (Phương pháp Mặt phẳng phụ)
- **Nhận diện:** Đường thẳng $d$ chưa cắt trực tiếp đường nào có sẵn trong $(P)$.
- **Các bước giải:** Bước 1: Chọn một mặt phẳng phụ $(Q)$ chứa $d$ sao cho dễ tìm giao tuyến với $(P)$ $\to$ Bước 2: Tìm giao tuyến $\Delta = (P) \cap (Q)$ $\to$ Bước 3: Trong $(Q)$, lấy giao điểm $I = d \cap \Delta$; khi đó $I$ chính là $d \cap (P)$.

#### Dạng 3: Chứng minh $d \parallel (P)$ và $(P) \parallel (Q)$
- **Nhận diện:** Cho trung điểm, trọng tâm tam giác, hình bình hành, hình thang và yêu cầu chứng minh song song.
- **Các bước giải:** Bước 1: Với $d \parallel (P)$, quét trong $(P)$ tìm đường $d'$ song song $d$ nhờ đường trung bình, tính chất trọng tâm ($\frac{2}{3}$), hoặc định lí Thales đảo $\to$ Bước 2: Với $(P) \parallel (Q)$, chỉ ra **hai đường thẳng cắt nhau** trong $(P)$ lần lượt song song với $(Q)$ (hoặc cùng song song với hai đường trong $(Q)$).

#### Dạng 4: Dựng thiết diện song song & Tính tỉ số diện tích
- **Nhận diện:** Mặt phẳng $(\alpha)$ đi qua điểm $M$ và song song với đường thẳng $d$ (hoặc song song với một mặt phẳng $(Q)$).
- **Các bước giải:** Bước 1: Chọn mặt của hình chóp chứa $M$ và có quan hệ song song trực tiếp với phương cho trước $\to$ Bước 2: Kẻ các đoạn giao tuyến song song lan chuyền sang từng mặt kề nhau cho đến khi khép kín thành một đa giác lồi $\to$ Bước 3: Dùng định lí Thales tính độ dài các cạnh thiết diện.

> **[Ví dụ minh họa]** **Đề bài:** Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình thang ($AB \parallel CD$, $AB = 2CD$). Gọi $M$ là trung điểm của $SA$. Tìm giao tuyến của $(SAB)$ và $(SCD)$, đồng thời chứng minh $DM \parallel (SBC)$.
> **Phân tích & Lời giải:**
> - **Tìm $(SAB) \cap (SCD)$:** Hai mặt phẳng có điểm chung là $S$, lại lần lượt chứa hai đường thẳng song song $AB \subset (SAB)$ và $CD \subset (SCD)$. Do đó giao tuyến là đường thẳng $Sx$ đi qua $S$ và song song với $AB, CD$.
> - **Chứng minh $DM \parallel (SBC)$:** Gọi $N$ là trung điểm của $SB$. Trong $\triangle SAB$, $MN$ là đường trung bình nên $MN \parallel AB$ và $MN = \dfrac{1}{2}AB$.
> - Mặt khác $CD \parallel AB$ và $CD = \dfrac{1}{2}AB$ nên $MN \parallel CD$ và $MN = CD$, suy ra tứ giác $MNCD$ là hình bình hành $\Rightarrow DM \parallel CN$.
> - Vì $CN \subset (SBC)$ và $DM \not\subset (SBC)$ nên $DM \parallel (SBC)$ (điều phải chứng minh).

### 4. Sai lầm cần tránh, Mẹo giải nhanh & Ứng dụng

> **[Bẫy & Sai lầm thường gặp]**
> 1. **Nối cắt nhầm hai đường thẳng chéo nhau trên hình vẽ 2D:** Trên giấy hai nét vẽ có thể cắt nhau, nhưng trong không gian chúng không hề đồng phẳng! Trước khi ghi "$I = a \cap b$", bắt buộc tự hỏi: *"$a$ và $b$ cùng nằm trong mặt phẳng nào?"*
> 2. **Chứng minh $(P) \parallel (Q)$ bằng hai đường thẳng song song nhau:** Nếu $a \parallel b$ trong $(P)$ cùng song song $(Q)$ thì $(P)$ vẫn có thể **cắt** $(Q)$ (như hai trang sách mở ra cùng song song với gáy sách)! Bắt buộc $a$ và $b$ phải **cắt nhau**.
> 3. **Thiếu điều kiện $d \not\subset (P)$ khi chứng minh $d \parallel (P)$:** Trong bài tự luận, quên dòng "$d \not\subset (P)$" luôn bị trừ điểm vì một đường nằm trong $(P)$ cũng song song với vô số đường khác trong $(P)$.
> 4. **Nghĩ sai rằng hình chiếu song song giữ nguyên góc vuông:** Hình biểu diễn hình vuông hay hình chữ nhật trong đáy hình chóp luôn được vẽ bằng **hình bình hành** (chỉ giữ tính song song và trung điểm, không giữ góc $90^\circ$).

> **[Mẹo giải nhanh]**
> - **Quy tắc vẽ hình không gian dễ nhìn nhất:** Vẽ đáy trước bằng hình bình hành/tam giác tù, cạnh khuất vẽ bằng **nét đứt**, chọn đỉnh $S$ lệch nhẹ sang một bên để tránh các cạnh bên trùng đè lên nhau.
> - **Mẹo nhớ 3 công cụ tìm song song:** Thấy **2 trung điểm** $\to$ Đường trung bình; thấy **trọng tâm** $\to$ Tỉ số $\dfrac{2}{3}$ và Thales đảo; thấy **hình thang $AB = 2CD$** $\to$ Lấy thêm trung điểm cạnh lớn hoặc cạnh bên để tạo hình bình hành!

> **[Ứng dụng thực tế]** Quan hệ song song và phép chiếu song song là xương sống của **kiến trúc – xây dựng** (hệ khung dầm, cầu vượt không gian, sàn tầng song song đảm bảo cân bằng tải trọng), **đồ họa máy tính 3D (Orthographic Projection)** trong game và phần mềm thiết kế CAD, cũng như **mĩ thuật chiếu bóng** dưới ánh sáng Mặt Trời (các tia nắng đến Trái Đất gần như song song nhau).""",
        "exercises": [
            {
                "source_label": "Ví dụ 1 · Chuyên đề 6 (Toán 11)",
                "prompt_markdown": "Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành. Gọi $M, N$ lần lượt là trung điểm của $SA$ và $SB$. Chứng minh $MN \\parallel (SCD)$.",
                "hint_markdown": "**Bình luận tư duy:** Đưa bài toán \"đường song song mặt\" về tìm một đường thẳng đại diện ($CD$) nằm trong mặt phẳng đích.",
                "solution_markdown": "Trong $\\triangle SAB$, $M$ và $N$ là trung điểm của $SA, SB$ nên $MN$ là đường trung bình $\\Rightarrow MN \\parallel AB$.\nMặt khác $ABCD$ là hình bình hành nên $AB \\parallel CD$. Suy ra $MN \\parallel CD$.\nTa có $CD \\subset (SCD)$ và $MN \\not\\subset (SCD)$, vậy $MN \\parallel (SCD)$.",
            },
            {
                "source_label": "Ví dụ 2 · Vận dụng (Chứng minh hai mặt phẳng song song)",
                "prompt_markdown": r"""Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành. Gọi $M, N, P$ lần lượt là trung điểm của $SA, SD$ và $AB$. Chứng minh rằng $(MNP) \parallel (SBC)$.""",
                "hint_markdown": r"""**Bình luận tư duy:** Để chứng minh $(MNP) \parallel (SBC)$, tìm hai đường cắt nhau xuất phát từ cùng điểm $M$ trong $(MNP)$ lần lượt song song với hai đường nằm trong $(SBC)$.""",
                "solution_markdown": r"""- **Bước 1 (Chứng minh $MN \parallel (SBC)$):** Trong $\triangle SAD$, $M$ và $N$ là trung điểm của $SA, SD$ nên $MN$ là đường trung bình $\Rightarrow MN \parallel AD$. Vì $ABCD$ là hình bình hành nên $AD \parallel BC$, suy ra $MN \parallel BC$. Do $BC \subset (SBC)$ và $MN \not\subset (SBC)$ nên $MN \parallel (SBC)$.
- **Bước 2 (Chứng minh $MP \parallel (SBC)$):** Trong $\triangle SAB$, $M$ và $P$ là trung điểm của $SA, AB$ nên $MP \parallel SB$. Do $SB \subset (SBC)$ và $MP \not\subset (SBC)$ nên $MP \parallel (SBC)$.
- **Bước 3 (Kết luận):** Trong mặt phẳng $(MNP)$ có hai đường thẳng cắt nhau $MN$ và $MP$ (cắt nhau tại $M$) cùng song song với $(SBC)$, suy ra $(MNP) \parallel (SBC)$.""",
            },
            {
                "source_label": "Ví dụ 3 · Vận dụng (Thiết diện song song & Tính diện tích)",
                "prompt_markdown": r"""Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình vuông cạnh $6\text{ cm}$. Lấy điểm $M$ trên cạnh $SA$ sao cho $SM = \dfrac{2}{3}SA$. Mặt phẳng $(\alpha)$ đi qua $M$ và song song với mặt phẳng đáy $(ABCD)$ cắt hình chóp theo một thiết diện. Xác định hình dạng và tính diện tích thiết diện đó.""",
                "hint_markdown": r"""**Bình luận tư duy:** Giao tuyến của $(\alpha)$ với $4$ mặt bên lần lượt song song với $4$ cạnh đáy $AB, BC, CD, DA$, tạo thành đa giác đồng dạng với đáy theo tỉ số $k = \dfrac{SM}{SA}$.""",
                "solution_markdown": r"""- **Bước 1 (Dựng thiết diện):** Vì $(\alpha) \parallel (ABCD)$ nên $(\alpha)$ cắt các mặt bên $(SAB), (SBC), (SCD), (SDA)$ theo các giao tuyến lần lượt song song với $AB, BC, CD, DA$. Gọi giao điểm của $(\alpha)$ với $SB, SC, SD$ lần lượt là $N, P, Q$ ($MN \parallel AB$, $NP \parallel BC$, $PQ \parallel CD$, $QM \parallel DA$). Thiết diện thu được là tứ giác $MNPQ$.
- **Bước 2 (Xác định hình dạng và kích thước):** Theo định lí Thales trong các mặt bên:
  $$\frac{MN}{AB} = \frac{NP}{BC} = \frac{PQ}{CD} = \frac{QM}{DA} = \frac{SM}{SA} = \frac{2}{3}$$
  Vì $ABCD$ là hình vuông cạnh $6\text{ cm}$ và các cạnh tương ứng của $MNPQ$ song song với các cạnh của $ABCD$ nên $MNPQ$ là hình vuông có cạnh bằng $\dfrac{2}{3}\cdot 6 = 4\text{ cm}$.
- **Bước 3 (Tính diện tích):** Diện tích thiết diện là $S_{MNPQ} = 4^2 = 16\text{ cm}^2$ (kiểm tra nhanh bằng công thức tỉ số diện tích: $k^2 S_{ABCD} = \left(\dfrac{2}{3}\right)^2 \cdot 36 = 16\text{ cm}^2$).""",
            },
        ],
        "quiz": [
            _mc(
                "Có bao nhiêu mặt phẳng đi qua ba điểm không thẳng hàng?",
                ["$0$", "$1$", "$2$", "Vô số"],
                1,
                "Qua ba điểm không thẳng hàng xác định duy nhất $1$ mặt phẳng.",
            ),
            _mc(
                "Trong không gian, hai đường thẳng không có điểm chung thì:",
                ["Luôn song song", "Luôn chéo nhau", "Song song hoặc chéo nhau", "Vuông góc"],
                2,
                "Hai đường thẳng không có điểm chung có thể đồng phẳng (song song) hoặc không đồng phẳng (chéo nhau).",
            ),
            _mc(
                "Nếu đường thẳng $a \\parallel (P)$ và mặt phẳng $(Q)$ chứa $a$ cắt $(P)$ theo giao tuyến $b$ thì:",
                ["$a \\parallel b$", "$a$ cắt $b$", "$a$ chéo $b$", "$a \\perp b$"],
                0,
                "Theo định lí về đường thẳng song song mặt phẳng, giao tuyến $b$ song song với $a$.",
            ),
            _mc(
                "Phép chiếu song song KHÔNG bảo toàn yếu tố nào sau đây?",
                ["Tính thẳng hàng", "Tính song song", "Tỉ số đoạn thẳng cùng phương", "Số đo góc"],
                3,
                "Phép chiếu song song nói chung không bảo toàn số đo góc và độ dài đoạn thẳng.",
            ),
            _tf(
                "Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành tâm $O$. Gọi $M, N$ lần lượt là trung điểm của $SA$ và $SC$. Xét các khẳng định sau:",
                [
                    "Đường thẳng $MN$ song song với $AC$.",
                    "Đường thẳng $MN$ song song với mặt phẳng $(ABCD)$.",
                    "Giao tuyến của hai mặt phẳng $(SAB)$ và $(SCD)$ là đường thẳng qua $S$ song song với $AD$.",
                    "Mặt phẳng $(MNO)$ cắt mặt phẳng $(SBD)$ theo giao tuyến song song với $SO$.",
                ],
                [True, True, False, False],
                "a) Đúng ($MN$ là đường trung bình $\\triangle SAC$). b) Đúng. c) Sai (song song với $AB$ và $CD$). d) Sai ($SO$ nằm trong cả hai mặt phẳng nên giao tuyến chính là $SO$).",
            ),
            _sa(
                "Cho tứ diện $ABCD$ có cạnh $CD = 12$. Gọi $G_1, G_2$ lần lượt là trọng tâm của $\\triangle ABC$ và $\\triangle ABD$. Tính độ dài đoạn thẳng $G_1G_2$.",
                ["4"],
                4,
                "Gọi $M$ là trung điểm $AB$, theo Thales trong $\\triangle MCD$: $G_1G_2 = \\dfrac{1}{3}CD = \\dfrac{12}{3} = 4$.",
            ),
            _sa(
                "Cho hình chóp $S.ABCD$ có đáy là hình vuông cạnh $6$. Mặt phẳng $(\\alpha)$ đi qua trung điểm $M$ của $SA$ và song song với $(ABCD)$ cắt hình chóp theo một thiết diện. Tính diện tích thiết diện đó.",
                ["9"],
                9,
                "Thiết diện là hình vuông có cạnh bằng $\\dfrac{6}{2} = 3 \\Rightarrow S = 3^2 = 9$.",
            ),
        ],
    },

    # =========================================================================
    # CHUYÊN ĐỀ 7: QUAN HỆ VUÔNG GÓC TRONG KHÔNG GIAN
    # =========================================================================
    {
        "id": "math-11-ch7-vuong-goc",
        "subject_id": "math",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chuyên đề 7: Quan hệ vuông góc trong không gian",
        "title": "Quan hệ vuông góc, Góc, Khoảng cách & Thể tích khối đa diện",
        "summary": "Đường vuông góc mặt, định lí ba đường vuông góc, góc nhị diện, khoảng cách và thể tích khối chóp/lăng trụ.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 107,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Sau khi học xong chuyên đề trọng điểm nhất của Hình học không gian 11 này, em sẽ làm chủ:
> - Chứng minh đường thẳng vuông góc với mặt phẳng, hai đường thẳng vuông góc (kể cả định lí ba đường vuông góc) và hai mặt phẳng vuông góc.
> - Xác định và tính chính xác $4$ loại góc: góc giữa hai đường thẳng, góc giữa đường thẳng và mặt phẳng, **góc phẳng nhị diện** và góc giữa hai mặt phẳng.
> - Xác định và tính khoảng cách từ điểm đến mặt phẳng, khoảng cách giữa hai đường thẳng chéo nhau; tính thể tích khối chóp, khối lăng trụ và khối chóp cụt đều.

![Sơ đồ trực quan: Hình chóp SA vuông góc đáy, góc nhị diện và chân đường cao khoảng cách AH](/diagrams/math/math-11-ch7-vuong-goc.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** **Bản chất quy giản 3D về tam giác vuông 2D:** Một đường thẳng $d$ vuông góc với mặt phẳng $(P)$ giống như chiếc cột cờ dựng thẳng đứng trên sân phẳng — nó lập tức vuông góc với **mọi** tia vẽ trên mặt sân qua chân cột! Nhờ vậy, khi em xác định đúng **chân đường cao $H$** của hình chóp xuống đáy, mọi bài toán góc, khoảng cách và thể tích đều sụp đổ thành những **tam giác vuông 2D** giải chỉ bằng Pytago và hệ thức lượng $\dfrac{1}{h^2} = \dfrac{1}{a^2} + \dfrac{1}{b^2}$.

#### 2.1. Các định lí vuông góc & Công thức cốt lõi

Dấu hiệu nhận biết đường thẳng vuông góc với mặt phẳng:
$$d \perp a, \quad d \perp b, \quad a \cap b = \{I\}, \quad a, b \subset (P) \implies d \perp (P)$$

Khoảng cách từ chân đường cao $A$ ($AK \perp d$, $AH \perp SK$):
$$\frac{1}{AH^2} = \frac{1}{SA^2} + \frac{1}{AK^2} \iff AH = \frac{SA \cdot AK}{\sqrt{SA^2 + AK^2}}$$

Công thức chuyển điểm tính khoảng cách đến mặt phẳng $(P)$:
$$MN \cap (P) = \{I\} \implies \frac{d(M, (P))}{d(N, (P))} = \frac{MI}{NI}$$

Thể tích khối lăng trụ, khối chóp và khối chóp cụt đều:
$$V_{\text{lăng trụ}} = B \cdot h, \qquad V_{\text{chóp}} = \frac{1}{3}B \cdot h, \qquad V_{\text{chóp cụt đều}} = \frac{h}{3}\left(B + B' + \sqrt{BB'}\right)$$

#### 2.2. Đối chiếu $4$ loại Góc trong không gian

| Loại góc | Miền giá trị | Cách xác định hình học chuẩn | Lưu ý phân biệt quan trọng |
| :--- | :--- | :--- | :--- |
| Góc giữa $2$ đường thẳng $(a, b)$ | $[0^\circ; 90^\circ]$ | Từ điểm $O$, dựng $a' \parallel a$ và $b' \parallel b$ $\Rightarrow$ lấy góc nhọn/vuông tạo bởi $a', b'$ | Nếu $\cos\widehat{BAC} < 0$ (góc tù) thì góc giữa $2$ đường thẳng là $180^\circ - \widehat{BAC}$ |
| Góc giữa đường $d$ và mặt $(P)$ | $[0^\circ; 90^\circ]$ | Tìm giao $I = d \cap (P)$, hạ hình chiếu $H$ của $S \in d$ xuống $(P)$ $\Rightarrow$ góc là $\widehat{SIH}$ | Luôn xét $\triangle SIH$ vuông tại $H$: $\sin\varphi = \dfrac{SH}{SI}$, $\tan\varphi = \dfrac{SH}{IH}$ |
| **Góc phẳng nhị diện** $[P, d, Q]$ | **$[0^\circ; 180^\circ]$** | Chọn $O \in d$, dựng hai **tia** $Ox \subset (P) \perp d$ và $Oy \subset (Q) \perp d$ $\Rightarrow \widehat{xOy}$ | **Có thể là góc tù** (đây là điểm mới quan trọng nhất của CT GDPT 2018!) |
| Góc giữa $2$ mặt phẳng $(P), (Q)$ | $[0^\circ; 90^\circ]$ | Là góc giữa hai đường thẳng lần lượt vuông góc với $(P)$ và $(Q)$, hoặc góc nhọn tạo bởi hai đường cùng vuông góc giao tuyến | Không bao giờ vượt quá $90^\circ$ |

> **[Công thức trọng tâm]** **Định lí ba đường vuông góc & Hai mặt phẳng vuông góc:**
> - **Định lí 3 đường vuông góc:** Cho $a \subset (P)$ và đường xiên $b$ có hình chiếu vuông góc trên $(P)$ là $b'$. Khi đó $a \perp b \iff a \perp b'$.
> - **Hai mặt phẳng vuông góc:** Nếu $(P)$ chứa một đường thẳng vuông góc với $(Q)$ thì $(P) \perp (Q)$. Ngược lại, nếu $(P) \perp (Q)$ theo giao tuyến $\Delta$ thì mọi đường trong $(P)$ vuông góc $\Delta$ đều vuông góc với $(Q)$ — đây là bí quyết tìm **đường cao hình chóp** khi đề cho mặt bên vuông góc đáy!

### 3. Phân dạng toán & Phương pháp giải chi tiết

#### Dạng 1: Chứng minh $a \perp (P)$, $a \perp b$ và $(P) \perp (Q)$
- **Nhận diện:** Các bài toán hình chóp có $SA \perp (ABCD)$, hình chóp đều, lăng trụ đứng, hình lập phương.
- **Các bước giải:** Bước 1: Muốn chứng minh $a \perp (P)$, chỉ ra $a$ vuông góc với **hai đường cắt nhau** trong $(P)$ $\to$ Bước 2: Muốn chứng minh $a \perp b$, chuyển sang chứng minh $a$ vuông góc với một mặt phẳng $(Q)$ chứa $b$ (hoặc dùng Định lí 3 đường vuông góc) $\to$ Bước 3: Muốn chứng minh $(P) \perp (Q)$, chỉ ra một đường trong $(P)$ vuông góc $(Q)$.

#### Dạng 2: Xác định & Tính góc giữa đường – mặt và góc phẳng nhị diện
- **Nhận diện:** Tính $(SC, (ABCD))$ hoặc góc nhị diện $[S, BC, A]$ (mặt bên và đáy).
- **Các bước giải:** Bước 1: Xác định chân đường cao $H$ từ đỉnh $S$ xuống đáy $\to$ Bước 2: Với góc đường – mặt $(SC, (ABCD))$, nối $H$ với giao điểm $C$ để được góc $\widehat{SCH}$ $\to$ Bước 3: Với nhị diện $[S, BC, A]$, từ chân $H$ kẻ $HK \perp BC$ rồi nối $SK$ $\Rightarrow$ góc phẳng nhị diện là $\widehat{SKH}$ (nếu $H$ nằm cùng phía đáy).

#### Dạng 3: Tính khoảng cách từ điểm đến mặt phẳng & Khoảng cách $2$ đường chéo nhau
- **Nhận diện:** Tính $d(A, (SBC))$ (từ chân đường cao) hoặc $d(M, (SBC))$ (từ điểm bất kì) hoặc $d(a, b)$.
- **Các bước giải:** Bước 1 (**Mô hình "2 nét kẻ"** từ chân đường cao $A$ đến mặt bên $(SBC)$): Nét 1 kẻ $AK \perp BC$ tại $K$; Nét 2 kẻ $AH \perp SK$ tại $H$ $\Rightarrow d(A, (SBC)) = AH = \dfrac{SA\cdot AK}{\sqrt{SA^2 + AK^2}}$ $\to$ Bước 2: Nếu điểm cần tính là $M \neq A$, dùng công thức tỉ lệ $\dfrac{d(M, (P))}{d(A, (P))} = \dfrac{MI}{AI}$ (hoặc nếu $MA \parallel (P)$ thì $d(M, (P)) = d(A, (P))$) $\to$ Bước 3: Với hai đường chéo nhau $a, b$, dựng mặt phẳng $(P)$ chứa $b$ và song song $a$, khi đó $d(a, b) = d(a, (P)) = d(M, (P))$ ($M \in a$).

#### Dạng 4: Tính thể tích khối chóp, khối lăng trụ & khối chóp cụt đều
- **Nhận diện:** Tính $V_{S.ABCD}$, $V_{ABC.A'B'C'}$ khi biết cạnh bên vuông góc đáy, mặt bên vuông góc đáy hoặc hình chóp đều.
- **Các bước giải:** Bước 1: Tính diện tích đáy $B$ (nhớ diện tích tam giác đều cạnh $a$ là $\dfrac{a^2\sqrt{3}}{4}$) $\to$ Bước 2: Xác định đúng chân đường cao $H$ và tính $h = SH$ từ dữ kiện góc hoặc cạnh bên $\to$ Bước 3: Thay vào $V = \dfrac{1}{3}Bh$ (chóp) hoặc $V = Bh$ (lăng trụ).

> **[Ví dụ minh họa]** **Đề bài:** Cho hình chóp $S.ABCD$ có đáy là hình vuông cạnh $a$, $SA \perp (ABCD)$ và $SA = a$. Tính khoảng cách từ $A$ đến $(SBD)$ và từ trung điểm $M$ của $SC$ đến $(SBD)$.
> **Phân tích & Lời giải:**
> - **Bước 1 (Áp dụng "2 nét kẻ" từ chân đường cao $A$):** Gọi $O = AC \cap BD$. Do $ABCD$ là hình vuông nên $AO \perp BD$ tại $O$ (Nét 1) với $AO = \dfrac{AC}{2} = \dfrac{a\sqrt{2}}{2}$. Trong $\triangle SAO$ vuông tại $A$, kẻ $AH \perp SO$ tại $H$ (Nét 2).
> - **Bước 2 (Chứng minh & Tính $AH$):** Vì $BD \perp AO$ và $BD \perp SA$ nên $BD \perp (SAO) \Rightarrow BD \perp AH$; kết hợp $AH \perp SO$ suy ra $AH \perp (SBD)$. Do đó:
>   $\dfrac{1}{AH^2} = \dfrac{1}{SA^2} + \dfrac{1}{AO^2} = \dfrac{1}{a^2} + \dfrac{2}{a^2} = \dfrac{3}{a^2} \Rightarrow d(A, (SBD)) = AH = \dfrac{a\sqrt{3}}{3}$.
> - **Bước 3 (Chuyển điểm sang $M$):** Ta có $AC \cap (SBD) = \{O\}$ và $OA = OC \Rightarrow d(C, (SBD)) = d(A, (SBD)) = \dfrac{a\sqrt{3}}{3}$. Vì $M$ là trung điểm $SC$ và $S \in (SBD)$ nên $d(M, (SBD)) = \dfrac{1}{2}d(C, (SBD)) = \dfrac{a\sqrt{3}}{6}$.

### 4. Sai lầm cần tránh, Mẹo giải nhanh & Ứng dụng

> **[Bẫy & Sai lầm thường gặp]**
> 1. **Đánh đồng góc nhị diện với góc giữa hai mặt phẳng:** Góc nhị diện $[P, d, Q]$ có thể **tù** (từ $0^\circ$ đến $180^\circ$) vì tạo bởi hai *nửa mặt phẳng*; còn góc giữa hai mặt phẳng luôn nằm trong $[0^\circ; 90^\circ]$.
> 2. **Kẻ nhầm đường cao $AH \perp SB$ mà kết luận $AH \perp (SBC)$:** Chỉ khi $BC \perp (SAB)$ (như đáy vuông tại $B$) thì $AH \perp SB$ mới vuông góc với $(SBC)$! Trường hợp tổng quát bắt buộc kẻ **đủ 2 nét**: $AK \perp BC$ rồi mới kẻ $AH \perp SK$.
> 3. **Quên hệ số $\dfrac{1}{3}$ khi tính thể tích khối chóp** hoặc dùng nhầm diện tích một mặt bên thay cho diện tích đáy ứng với đường cao tương ứng.
> 4. **Tìm sai đường cao của hình chóp đều:** Chân đường cao hình chóp tam giác đều là trọng tâm/tâm đường tròn ngoại tiếp đáy; chân đường cao hình chóp tứ giác đều là tâm hình vuông đáy.

> **[Mẹo giải nhanh]**
> - **Thần chú "2 nét kẻ" từ chân đường cao $H$ đến mặt bên $(SBC)$:** *"Từ chân $H$ kẻ vuông góc xuống cạnh đáy $BC$ được $K$, nối lên đỉnh $S$, rồi từ $H$ kẻ vuông góc lên $SK$ được $I$."* Đoạn $HI$ luôn là khoảng cách chuẩn!
> - **Công thức tính nhanh tứ diện vuông $O.ABC$ ($OA, OB, OC$ đôi một vuông góc):** $V = \dfrac{1}{6}OA\cdot OB\cdot OC$ và khoảng cách từ $O$ đến $(ABC)$ thỏa $\dfrac{1}{d^2} = \dfrac{1}{OA^2} + \dfrac{1}{OB^2} + \dfrac{1}{OC^2}$.
> - **Chiêu kiểm tra khoảng cách bằng thể tích:** $d(A, (P)) = \dfrac{3 V_{A.BCD}}{S_{BCD}}$ — cực kì hữu ích để kiểm tra chéo bài toán khoảng cách khó!

> **[Ứng dụng thực tế]** Quan hệ vuông góc và tính thể tích khối đa diện hiện diện khắp nơi trong đời sống: kỹ sư xây dựng dùng dây dọi và máy thủy bình laser để dựng tường, cột vuông góc tuyệt đối với mặt sàn; tính độ dốc mái nhà chính là bài toán **góc nhị diện**; và công thức thể tích khối chóp cụt đều được dùng để tính dung tích phễu công nghiệp, bồn cây, hố móng công trình và đo sản lượng bê tông.""",
        "exercises": [
            {
                "source_label": "Ví dụ 1 · Chuyên đề 7 (Toán 11)",
                "prompt_markdown": "Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình vuông cạnh $a$, $SA \\perp (ABCD)$ và $SA = a\\sqrt{3}$. Tính thể tích khối chóp $S.ABCD$ và $\\tan$ của góc giữa đường thẳng $SC$ với mặt phẳng $(ABCD)$.",
                "hint_markdown": "**Bình luận tư duy:** Luôn tìm hình chiếu của đỉnh $S$ xuống đáy (là $A$) trước khi nối với giao điểm $C$ để tạo ra tam giác vuông $SAC$.",
                "solution_markdown": "- Diện tích đáy $B = a^2$; đường cao $h = SA = a\\sqrt{3} \\Rightarrow V = \\dfrac{1}{3}B\\cdot h = \\dfrac{a^3\\sqrt{3}}{3}$.\n- Vì $SA \\perp (ABCD)$ nên $AC$ là hình chiếu vuông góc của $SC$ lên $(ABCD)$, suy ra góc giữa $SC$ và $(ABCD)$ là $\\widehat{SCA}$.\n- Trong $\\triangle SAC$ vuông tại $A$ có $AC = a\\sqrt{2}$, $SA = a\\sqrt{3} \\Rightarrow \\tan(\\widehat{SCA}) = \\dfrac{SA}{AC} = \\dfrac{\\sqrt{3}}{\\sqrt{2}} = \\dfrac{\\sqrt{6}}{2}$.",
            },
            {
                "source_label": "Ví dụ 2 · Vận dụng (Góc nhị diện & Khoảng cách hình chóp đều)",
                "prompt_markdown": r"""Cho hình chóp tứ giác đều $S.ABCD$ có cạnh đáy $AB = 2a$ và chiều cao $SO = a\sqrt{3}$ (với $O$ là tâm hình vuông $ABCD$). Tính số đo góc phẳng nhị diện $[S, BC, A]$ và khoảng cách từ $O$ đến mặt phẳng $(SBC)$.""",
                "hint_markdown": r"""**Bình luận tư duy:** Trong hình chóp đều, chân đường cao $O$ cách đều $4$ cạnh đáy một đoạn bằng nửa cạnh hình vuông ($OI = a$). Gọi $I$ là trung điểm $BC$ sẽ giải quyết gọn cả góc nhị diện lẫn khoảng cách!""",
                "solution_markdown": r"""- **Bước 1 (Xác định & tính góc phẳng nhị diện $[S, BC, A]$):** Gọi $I$ là trung điểm của cạnh $BC$.
  - Vì $ABCD$ là hình vuông tâm $O$ nên $OI \perp BC$ và $OI = \dfrac{AB}{2} = a$.
  - Vì $\triangle SBC$ cân tại $S$ nên $SI \perp BC$.
  - Hai tia $IS \subset (SBC)$ và $IO \subset (ABCD)$ cùng vuông góc với cạnh nhị diện $BC$ tại $I$, nên góc phẳng nhị diện $[S, BC, A]$ là $\widehat{SIO}$.
  - Xét $\triangle SOI$ vuông tại $O$:
    $$\tan\widehat{SIO} = \frac{SO}{OI} = \frac{a\sqrt{3}}{a} = \sqrt{3} \implies \widehat{SIO} = 60^\circ$$
- **Bước 2 (Tính khoảng cách từ $O$ đến $(SBC)$):** Trong $\triangle SOI$, kẻ $OH \perp SI$ tại $H$. Vì $BC \perp OI$ và $BC \perp SO$ nên $BC \perp (SOI) \Rightarrow BC \perp OH$. Kết hợp $OH \perp SI$ suy ra $OH \perp (SBC)$.
  - Do đó $d(O, (SBC)) = OH = OI\cdot\sin 60^\circ = a\cdot\dfrac{\sqrt{3}}{2} = \dfrac{a\sqrt{3}}{2}$.""",
            },
            {
                "source_label": "Ví dụ 3 · Thực tế (Thể tích bồn cây dạng chóp cụt đều)",
                "prompt_markdown": r"""Một bồn trồng cây bằng bê tông có lòng trong dạng khối chóp cụt tứ giác đều với đáy dưới là hình vuông cạnh $40\text{ cm}$, đáy trên là hình vuông cạnh $60\text{ cm}$ và chiều cao $h = 30\text{ cm}$. Tính thể tích đất tối đa (theo đơn vị lít, biết $1\text{ lít} = 1\,000\text{ cm}^3$) mà bồn chứa được.""",
                "hint_markdown": r"""**Bình luận tư duy:** Tính diện tích hai đáy $B, B'$ theo $\text{cm}^2$, áp dụng công thức thể tích khối chóp cụt đều rồi chia cho $1\,000$ để đổi sang lít.""",
                "solution_markdown": r"""- Diện tích đáy trên: $B = 60^2 = 3\,600\text{ (cm}^2\text{)}$.
- Diện tích đáy dưới: $B' = 40^2 = 1\,600\text{ (cm}^2\text{)}$.
- Trung bình nhân hai diện tích đáy: $\sqrt{BB'} = 60 \cdot 40 = 2\,400\text{ (cm}^2\text{)}$.
- Áp dụng công thức thể tích khối chóp cụt đều:
  $$V = \frac{h}{3}\left(B + B' + \sqrt{BB'}\right) = \frac{30}{3}(3\,600 + 1\,600 + 2\,400) = 10 \cdot 7\,600 = 76\,000\text{ (cm}^3\text{)}$$
- Đổi đơn vị: $76\,000\text{ cm}^3 = 76\text{ lít}$.
- **Kết luận:** Bồn chứa được tối đa $76$ lít đất.""",
            },
        ],
        "quiz": [
            _mc(
                "Cho hình chóp $S.ABCD$ có $SA \\perp (ABCD)$. Đường thẳng $SA$ vuông góc với đường thẳng nào sau đây?",
                [
                    "Chỉ $AB$ và $AD$",
                    "Chỉ $AC$",
                    "Mọi đường thẳng nằm trong $(ABCD)$",
                    "$SB$",
                ],
                2,
                "Đường thẳng vuông góc với một mặt phẳng thì vuông góc với mọi đường thẳng nằm trong mặt phẳng đó.",
            ),
            _mc(
                "Hình lăng trụ đứng có diện tích đáy $B = 15$ và chiều cao $h = 4$ có thể tích là:",
                ["$20$", "$60$", "$30$", "$19$"],
                1,
                "$V = B\\cdot h = 15\\cdot 4 = 60$.",
            ),
            _mc(
                "Góc giữa đường thẳng vuông góc với mặt phẳng $(P)$ và mặt phẳng $(P)$ bằng:",
                ["$0^\\circ$", "$45^\\circ$", "$90^\\circ$", "$180^\\circ$"],
                2,
                "Theo định nghĩa, góc giữa đường thẳng vuông góc với $(P)$ và $(P)$ bằng $90^\\circ$.",
            ),
            _mc(
                "Cho hình lập phương $ABCD.A'B'C'D'$. Góc giữa hai đường thẳng $AB$ và $A'D'$ bằng:",
                ["$30^\\circ$", "$45^\\circ$", "$60^\\circ$", "$90^\\circ$"],
                3,
                "Vì $A'D' \\parallel AD$ và $AB \\perp AD$ nên $(AB, A'D') = 90^\\circ$.",
            ),
            _tf(
                "Cho hình chóp $S.ABC$ có $SA \\perp (ABC)$, $SA = 6$ và $\\triangle ABC$ vuông tại $B$ với $AB = 3$, $BC = 4$. Xét các khẳng định sau:",
                [
                    "Đường thẳng $BC$ vuông góc với mặt phẳng $(SAB)$.",
                    "Mặt phẳng $(SBC)$ vuông góc với mặt phẳng $(SAB)$.",
                    "Góc phẳng nhị diện $[S, BC, A]$ bằng góc $\\widehat{SBA}$.",
                    "Khoảng cách từ $A$ đến mặt phẳng $(SBC)$ bằng $3$.",
                ],
                [True, True, True, False],
                "a) Đúng ($BC \\perp AB$ và $BC \\perp SA$). b) Đúng. c) Đúng. d) Sai ($AH = \\dfrac{SA\\cdot AB}{\\sqrt{SA^2 + AB^2}} = \\dfrac{18}{\\sqrt{45}} = \\dfrac{6}{\\sqrt{5}} \\approx 2{,}68$).",
            ),
            _sa(
                "Cho hình chóp $S.ABC$ có $SA \\perp (ABC)$, $SA = 6$, $\\triangle ABC$ vuông tại $B$ với $AB = 3$, $BC = 4$. Tính thể tích khối chóp $S.ABC$.",
                ["12"],
                12,
                "$V = \\dfrac{1}{3}\\cdot 6 \\cdot \\left(\\dfrac{1}{2}\\cdot 3\\cdot 4\\right) = 12$.",
            ),
            _sa(
                "Cho hình lập phương $ABCD.A'B'C'D'$ có cạnh bằng $4$. Tính khoảng cách từ điểm $A$ đến mặt phẳng $(BDD'B')$ (làm tròn đến hàng phần trăm).",
                ["2,83", "2.83"],
                2.83,
                "Khoảng cách bằng $AO = \\dfrac{AC}{2} = \\dfrac{4\\sqrt{2}}{2} = 2\\sqrt{2} \\approx 2{,}83$.",
            ),
        ],
    },

    # =========================================================================
    # CHUYÊN ĐỀ 8: CÁC SỐ ĐẶC TRƯNG ĐO XU THẾ TRUNG TÂM CỦA MẪU SỐ LIỆU GHÉP NHÓM
    # =========================================================================
    {
        "id": "math-11-ch8-thong-ke",
        "subject_id": "math",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chuyên đề 8: Các số đặc trưng đo xu thế trung tâm của mẫu số liệu ghép nhóm",
        "title": "Số đặc trưng đo xu thế trung tâm của mẫu số liệu ghép nhóm",
        "summary": "Số trung bình, trung vị, tứ phân vị Q1, Q2, Q3 và mốt của mẫu số liệu ghép nhóm.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 108,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Sau khi học xong chuyên đề Thống kê 11 này, em sẽ làm chủ kỹ năng phân tích bảng số liệu lớn:
> - Đọc hiểu, lập bảng tần số ghép nhóm (biết cách hiệu chỉnh khoảng rời rạc thành nửa khoảng liên tiếp $[a_i; a_{i+1})$), tính giá trị đại diện $c_i$ và bảng tần số tích lũy.
> - Tính chính xác $4$ số đặc trưng đo xu thế trung tâm của mẫu ghép nhóm: **số trung bình** $\bar{x}$, **trung vị** $M_e$, **các tứ phân vị** ($Q_1, Q_2, Q_3$) và **mốt** $M_o$.
> - Giải thích ý nghĩa thống kê và lựa chọn đúng số đặc trưng đại diện phù hợp cho từng bối cảnh dữ liệu thực tế.

![Sơ đồ trực quan: Biểu đồ tần số ghép nhóm và đường tần số tích lũy xác định trung vị và tứ phân vị](/diagrams/math/math-11-ch8-thong-ke.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** **Tại sao phải có công thức nội suy cho mẫu ghép nhóm?** Khi thu thập hàng trăm hay hàng nghìn số đo (chiều cao, điểm số, thời gian chờ), dữ liệu được gom vào các nửa khoảng $[a_i; a_{i+1})$. Ta không còn biết vị trí chính xác của từng số liệu lẻ bên trong nhóm, nên thống kê dùng hai nguyên lí trực quan:
> 1. Với **số trung bình**, giả sử mọi giá trị trong nhóm đều tập trung tại trung điểm $c_i = \dfrac{a_i + a_{i+1}}{2}$.
> 2. Với **trung vị & tứ phân vị**, giả sử các số liệu rải **đều** trên đoạn $[u_m; u_{m+1})$ — khi đó công thức $u_m + \dfrac{\frac{n}{2} - C}{n_m}(u_{m+1} - u_m)$ chính là phép **nội suy tuyến tính (tỉ lệ tam giác đồng dạng)** trên đường gấp khúc tần số tích lũy!

#### 2.1. Hệ thống $4$ công thức đặc trưng xu thế trung tâm

Cho mẫu ghép nhóm cỡ $n = m_1 + m_2 + \dots + m_k$ gồm $k$ nửa khoảng $[a_i; a_{i+1})$ với tần số $m_i$ và giá trị đại diện $c_i = \dfrac{a_i + a_{i+1}}{2}$:

Số trung bình cộng của mẫu số liệu ghép nhóm:
$$\bar{x} = \frac{m_1 c_1 + m_2 c_2 + \dots + m_k c_k}{n}$$

Trung vị $M_e = Q_2$ (với nhóm $[u_m; u_{m+1})$ chứa phần tử thứ $\dfrac{n}{2}$, tổng tần số các nhóm trước đó là $C$, tần số nhóm đó là $n_m$):
$$M_e = u_m + \frac{\frac{n}{2} - C}{n_m} \cdot (u_{m+1} - u_m)$$

Tứ phân vị thứ nhất $Q_1$ và tứ phân vị thứ ba $Q_3$ (thay vị trí $\dfrac{n}{2}$ bằng $\dfrac{n}{4}$ và $\dfrac{3n}{4}$):
$$Q_1 = u_p + \frac{\frac{n}{4} - C_1}{n_p}(u_{p+1} - u_p), \qquad Q_3 = u_q + \frac{\frac{3n}{4} - C_3}{n_q}(u_{q+1} - u_q)$$

Mốt $M_o$ của mẫu số liệu ghép nhóm (nhóm $[u_m; u_{m+1})$ tần số $n_m$):
$$M_o = u_m + \frac{n_m - n_{m-1}}{(n_m - n_{m-1}) + (n_m - n_{m+1})} \cdot (u_{m+1} - u_m)$$

#### 2.2. So sánh bản chất & Xử lí các tình huống biên

| Số đặc trưng | Ý nghĩa thống kê trực quan | Bị ảnh hưởng bởi giá trị ngoại lệ? | Khi nào nên ưu tiên sử dụng? |
| :--- | :--- | :--- | :--- |
| Số trung bình $\bar{x}$ | "Trọng tâm" cân bằng của toàn bộ phân phối dữ liệu | **Có** (rất nhạy nếu có vài số quá lớn/nhỏ) | Khi mẫu phân bố khá đối xứng, không có giá trị bất thường |
| Trung vị $M_e = Q_2$ | Mốc chia đôi mẫu: $50\%$ số liệu $\le M_e$ và $50\%$ số liệu $\ge M_e$ | **Không** (bền vững với ngoại lệ) | Phân tích thu nhập, giá nhà đất, dữ liệu bị lệch mạnh |
| Tứ phân vị $Q_1, Q_3$ | Chia mẫu thành $4$ phần đều $25\%$ ($Q_1$ mốc $25\%$, $Q_3$ mốc $75\%$) | **Không** | Đánh giá phân bố theo nhóm đầu/giữa/cuối và làm nền cho Toán 12 ($\Delta_Q$) |
| Mốt $M_o$ | Giá trị phổ biến nhất (đỉnh cao nhất của biểu đồ tần số) | **Không** | Chọn cỡ áo/giày nhập kho, khung giờ cao điểm nhiều khách nhất |

> **[Công thức trọng tâm]** **Ba quy ước biên bắt buộc nhớ:**
> - **Hiệu chỉnh bảng số liệu nguyên rời rạc:** Nếu đề cho các nhóm dạng $10\text{–}19,\; 20\text{–}29,\; 30\text{–}39$ (có khe hở $1$ đơn vị giữa $19$ và $20$), phải mở rộng mỗi đầu $0{,}5$ thành $[9{,}5; 19{,}5),\; [19{,}5; 29{,}5),\; [29{,}5; 39{,}5)$ trước khi tính $M_e, Q_1, Q_3, M_o$!
> - **Biên của Mốt $M_o$:** Nếu nhóm có tần số lớn nhất là nhóm **đầu tiên** ($m = 1$) thì quy ước $n_0 = 0$; nếu là nhóm **cuối cùng** ($m = k$) thì quy ước $n_{k+1} = 0$.
> - **Mốc $n/4,\; n/2,\; 3n/4$ rơi đúng ranh giới nhóm:** Nếu tần số tích lũy hết nhóm $i$ bằng đúng $\dfrac{n}{2}$ thì trung vị chính là đầu mút ranh giới $u_{i+1}$.

### 3. Phân dạng toán & Phương pháp giải chi tiết

#### Dạng 1: Lập bảng ghép nhóm & Tính số trung bình $\bar{x}$
- **Nhận diện:** Cho bảng tần số ghép nhóm hoặc bảng tần số tương đối ($f_i = \dfrac{m_i}{n}$).
- **Các bước giải:** Bước 1: Tính giá trị đại diện $c_i = \dfrac{a_i + a_{i+1}}{2}$ của từng nhóm $\to$ Bước 2: Tính tổng cỡ mẫu $n = \sum m_i$ và tổng tích $\sum m_i c_i$ $\to$ Bước 3: Chia lấy $\bar{x} = \dfrac{\sum m_i c_i}{n}$ (nếu cho tần số tương đối $f_i$ thì tính thẳng $\bar{x} = \sum f_i c_i$).

#### Dạng 2: Tìm trung vị $M_e$ và các tứ phân vị $Q_1, Q_2, Q_3$
- **Nhận diện:** Yêu cầu tìm $M_e$, $Q_1$, $Q_3$ hoặc xác định ngưỡng trên/dưới cho $25\%, 50\%, 75\%$ số đối tượng khảo sát.
- **Các bước giải:** Bước 1: Kiểm tra xem các khoảng đã liên tiếp chưa (nếu chưa thì hiệu chỉnh $\pm 0{,}5$) $\to$ Bước 2: Viết thêm một hàng **tần số tích lũy** $cf_i = m_1 + \dots + m_i$ $\to$ Bước 3: Tìm nhóm đầu tiên có $cf_m \ge \dfrac{n}{4}$ (cho $Q_1$), $\ge \dfrac{n}{2}$ (cho $Q_2$), $\ge \dfrac{3n}{4}$ (cho $Q_3$) rồi thay chính xác $u_m$, $C = cf_{m-1}$, $n_m$ và độ dài nhóm $h = u_{m+1} - u_m$.

#### Dạng 3: Tìm mốt $M_o$ của mẫu số liệu ghép nhóm
- **Nhận diện:** Hỏi giá trị phổ biến nhất, đại diện điển hình nhất (cỡ sản phẩm bán chạy, khung điểm tập trung nhất).
- **Các bước giải:** Bước 1: Tìm nhóm có tần số $n_m$ lớn nhất (khi độ dài các nhóm bằng nhau) $\to$ Bước 2: Ghi rõ ba số $n_{m-1}, n_m, n_{m+1}$ (nhớ quy ước $0$ ở hai đầu mút) $\to$ Bước 3: Thay vào công thức $M_o$.

#### Dạng 4: So sánh hai mẫu số liệu & Đưa ra quyết định thực tế
- **Nhận diện:** So sánh hai lớp học, hai dây chuyền sản xuất hoặc hai tuyến xe buýt dựa trên bảng ghép nhóm.
- **Các bước giải:** Bước 1: Tính cùng bộ số đặc trưng ($\bar{x}, M_e, Q_1, Q_3$) cho cả hai mẫu $\to$ Bước 2: So sánh xu thế trung tâm để đưa ra nhận xét có căn cứ định lượng.

> **[Ví dụ minh họa]** **Đề bài:** Điểm kiểm tra Toán của $40$ học sinh được ghép nhóm như sau: $[4; 6)$: $6$ HS; $[6; 8)$: $18$ HS; $[8; 10)$: $16$ HS. Tính số trung bình $\bar{x}$, trung vị $M_e$ và mốt $M_o$.
> **Phân tích & Lời giải:**
> - **Bước 1 (Chuẩn bị bảng):** Cỡ mẫu $n = 6 + 18 + 16 = 40$; giá trị đại diện lần lượt là $c_1 = 5,\; c_2 = 7,\; c_3 = 9$; tần số tích lũy lần lượt là $6,\; 24,\; 40$; độ dài mỗi nhóm là $2$.
> - **Bước 2 (Tính $\bar{x}$):** $\bar{x} = \dfrac{6\cdot 5 + 18\cdot 7 + 16\cdot 9}{40} = \dfrac{30 + 126 + 144}{40} = \dfrac{300}{40} = 7{,}5$.
> - **Bước 3 (Tính $M_e$):** Có $\dfrac{n}{2} = 20$; vì $6 < 20 \le 24$ nên nhóm chứa trung vị là $[6; 8)$ với $u_m = 6,\; C = 6,\; n_m = 18$. Suy ra $M_e = 6 + \dfrac{20 - 6}{18}\cdot 2 = 6 + \dfrac{14}{9} = \dfrac{68}{9} \approx 7{,}56$.
> - **Bước 4 (Tính $M_o$):** Nhóm có tần số lớn nhất là $[6; 8)$ ($n_2 = 18,\; n_1 = 6,\; n_3 = 16$). Suy ra $M_o = 6 + \dfrac{18 - 6}{(18 - 6) + (18 - 16)}\cdot 2 = 6 + \dfrac{12}{14}\cdot 2 = \dfrac{54}{7} \approx 7{,}71$.

### 4. Sai lầm cần tránh, Mẹo giải nhanh & Ứng dụng

> **[Bẫy & Sai lầm thường gặp]**
> 1. **Thay nhầm $C$ bằng tần số tích lũy của chính nhóm chứa trung vị:** Trong công thức $M_e$, $C$ là tổng tần số của các nhóm **đứng trước** nhóm chứa trung vị ($C < \dfrac{n}{2}$), nên hiệu $\dfrac{n}{2} - C$ luôn **không âm**! Nếu ra số âm là em lấy nhầm $C$.
> 2. **Quên hiệu chỉnh khoảng rời rạc ($10\text{–}19,\; 20\text{–}29$):** Nếu để nguyên độ dài nhóm là $19 - 10 = 9$ thay vì $19{,}5 - 9{,}5 = 10$ và lấy sai đầu mút $u_m = 20$ thay vì $19{,}5$ sẽ lệch kết quả ngay lập tức!
> 3. **Quên nhân với độ dài nhóm $(u_{m+1} - u_m)$:** Nhiều bạn chỉ tính $u_m + \dfrac{\frac{n}{2} - C}{n_m}$ mà quên nhân độ dài nhóm $h$ ở cuối.
> 4. **Tính sai mẫu số công thức Mốt $M_o$:** Mẫu là $(n_m - n_{m-1}) + (n_m - n_{m+1}) = 2n_m - n_{m-1} - n_{m+1}$; nhớ đặt $n_0 = 0$ hoặc $n_{k+1} = 0$ ở nhóm biên.

> **[Mẹo giải nhanh]**
> - **Kiểm tra tự kiểm định trong 2 giây:** Kết quả $M_e, Q_1, Q_3, M_o$ tính ra **bắt buộc phải nằm gọn bên trong nửa khoảng $[u_m; u_{m+1})$** của nhóm chứa nó, và luôn thỏa mãn $Q_1 \le Q_2 \le Q_3$! Nếu vượt ra ngoài khoảng là chắc chắn tính nhầm.
> - **Bấm số trung bình siêu tốc trên CASIO (chế độ Statistics `1-Var`):** Bật cột tần số (`FREQ: ON`), nhập cột `X` là giá trị đại diện $c_i$ và cột `FREQ` là tần số $m_i$, bấm `OPTN -> 1-Variable Calc` đọc thẳng $\bar{x}$ (và chuẩn bị sẵn cho phương sai/độ lệch chuẩn lớp 12!).
> - **Nhìn bảng đối xứng đọc ngay $\bar{x} = M_e = M_o$:** Nếu các tần số đối xứng hai bên nhóm chính giữa (như $5 - 10 - 5$), cả ba số trung bình, trung vị và mốt đều bằng đúng tâm nhóm giữa!

> **[Ứng dụng thực tế]** Thống kê mẫu ghép nhóm là công cụ hằng ngày của kinh tế – xã hội và khoa học dữ liệu: Tổng cục Thống kê công bố **thu nhập trung vị** thay vì chỉ trung bình để phản ánh đúng đời sống người dân (không bị kéo lệch bởi vài tỉ phú); doanh nghiệp bán lẻ dùng **Mốt $M_o$** để quyết định tỉ lệ nhập hàng theo cỡ; bệnh viện dùng **tứ phân vị** để theo dõi thời gian cấp cứu chuẩn (ví dụ đảm bảo $75\%$ ca bệnh được xử lí dưới mốc $Q_3$).""",
        "exercises": [
            {
                "source_label": "Ví dụ 1 · Chuyên đề 8 (Toán 11)",
                "prompt_markdown": "Thời gian chờ phục vụ (phút) của $20$ khách hàng tại một quầy giao dịch được thống kê: nhóm $[0; 10)$ có $4$ khách; $[10; 20)$ có $6$ khách; $[20; 30)$ có $10$ khách. Tính thời gian chờ trung bình.",
                "hint_markdown": "**Bình luận tư duy:** Kiểm tra nhanh: kết quả $18$ phải nằm trong khoảng $[0; 30)$ và nghiêng về phía nhóm $[20; 30)$ có tần số lớn nhất.",
                "solution_markdown": "Giá trị đại diện lần lượt là $c_1 = 5$, $c_2 = 15$, $c_3 = 25$.\nSố trung bình: $\\bar{x} = \\dfrac{4\\cdot 5 + 6\\cdot 15 + 10\\cdot 25}{20} = \\dfrac{20 + 90 + 250}{20} = \\dfrac{360}{20} = 18$ (phút).",
            },
            {
                "source_label": "Ví dụ 2 · Vận dụng (Tứ phân vị Q₁, Q₂, Q₃ và Mốt M₀)",
                "prompt_markdown": r"""Thời gian (phút) hoàn thành một bài tập lập trình của $40$ học sinh được thống kê: $[10; 15)$: $4$ HS; $[15; 20)$: $10$ HS; $[20; 25)$: $16$ HS; $[25; 30)$: $10$ HS. Tìm các tứ phân vị $Q_1, Q_2, Q_3$ và mốt $M_o$ của mẫu số liệu ghép nhóm trên.""",
                "hint_markdown": r"""**Bình luận tư duy:** Lập dãy tần số tích lũy ($4,\; 14,\; 30,\; 40$) rồi so chiếu với $3$ mốc vị trí $\dfrac{n}{4} = 10$, $\dfrac{n}{2} = 20$ và $\dfrac{3n}{4} = 30$.""",
                "solution_markdown": r"""- Cỡ mẫu $n = 4 + 10 + 16 + 10 = 40$; độ dài mỗi nhóm là $h = 5$; tần số tích lũy lần lượt là $4,\; 14,\; 30,\; 40$.
- **Tứ phân vị thứ nhất $Q_1$:** $\dfrac{n}{4} = 10$ thuộc nhóm $[15; 20)$ ($4 < 10 \le 14$) với $C_1 = 4,\; n_2 = 10$:
  $$Q_1 = 15 + \frac{10 - 4}{10}\cdot 5 = 15 + 3 = 18\text{ (phút)}$$
- **Tứ phân vị thứ hai $Q_2 = M_e$:** $\dfrac{n}{2} = 20$ thuộc nhóm $[20; 25)$ ($14 < 20 \le 30$) với $C_2 = 14,\; n_3 = 16$:
  $$Q_2 = 20 + \frac{20 - 14}{16}\cdot 5 = 20 + 1{,}875 = 21{,}875\text{ (phút)}$$
- **Tứ phân vị thứ ba $Q_3$:** $\dfrac{3n}{4} = 30$ rơi đúng vào ranh giới cuối của nhóm $[20; 25)$ nên:
  $$Q_3 = 20 + \frac{30 - 14}{16}\cdot 5 = 25\text{ (phút)}$$
- **Mốt $M_o$:** Nhóm có tần số lớn nhất là $[20; 25)$ ($n_3 = 16$, hai nhóm liền kề đều có $n_2 = n_4 = 10$):
  $$M_o = 20 + \frac{16 - 10}{(16 - 10) + (16 - 10)}\cdot 5 = 20 + 2{,}5 = 22{,}5\text{ (phút)}$$""",
            },
            {
                "source_label": "Ví dụ 3 · Vận dụng (Hiệu chỉnh bảng số liệu rời rạc)",
                "prompt_markdown": r"""Chiều cao (làm tròn đến $\text{cm}$) của $20$ cây giống sau $3$ tháng được ghi nhận: $20\text{–}29$: $3$ cây; $30\text{–}39$: $8$ cây; $40\text{–}49$: $6$ cây; $50\text{–}59$: $3$ cây. Hiệu chỉnh về bảng ghép nhóm liên tục và tính trung vị $M_e$ của mẫu số liệu.""",
                "hint_markdown": r"""**Bình luận tư duy:** Vì có khoảng hở $1\text{ cm}$ giữa $29$ và $30$, phải lùi đầu dưới đi $0{,}5$ và tăng đầu trên thêm $0{,}5$ để tạo các nửa khoảng liên tiếp có độ dài chuẩn $10\text{ cm}$.""",
                "solution_markdown": r"""- **Bước 1 (Hiệu chỉnh bảng ghép nhóm liên tục):**
  - $[19{,}5; 29{,}5)$: $3$ cây (tích lũy: $3$).
  - $[29{,}5; 39{,}5)$: $8$ cây (tích lũy: $11$).
  - $[39{,}5; 49{,}5)$: $6$ cây (tích lũy: $17$).
  - $[49{,}5; 59{,}5)$: $3$ cây (tích lũy: $20$).
- **Bước 2 (Tính trung vị $M_e$):** Cỡ mẫu $n = 20 \Rightarrow \dfrac{n}{2} = 10$. Vì $3 < 10 \le 11$ nên nhóm chứa trung vị là $[29{,}5; 39{,}5)$ với $u_m = 29{,}5$, $C = 3$, $n_m = 8$ và độ dài nhóm $h = 39{,}5 - 29{,}5 = 10$:
  $$M_e = 29{,}5 + \frac{10 - 3}{8}\cdot 10 = 29{,}5 + 8{,}75 = 38{,}25\text{ (cm)}$$
- **Kết luận:** Chiều cao trung vị của vườn cây giống là $38{,}25\text{ cm}$.""",
            },
        ],
        "quiz": [
            _mc(
                "Giá trị đại diện của nhóm $[15; 25)$ là:",
                ["$10$", "$15$", "$20$", "$25$"],
                2,
                "$c = \\dfrac{15 + 25}{2} = 20$.",
            ),
            _mc(
                "Trong công thức tính $Q_1$ của mẫu ghép nhóm cỡ $n$, vị trí cần xác định thuộc nhóm nào ứng với:",
                ["$\\dfrac{n}{2}$", "$\\dfrac{n}{4}$", "$\\dfrac{3n}{4}$", "$n$"],
                1,
                "Tứ phân vị thứ nhất $Q_1$ ứng với vị trí $\\dfrac{n}{4}$.",
            ),
            _mc(
                "Nhóm chứa mốt của mẫu số liệu ghép nhóm có độ dài nhóm bằng nhau là:",
                ["Nhóm đầu tiên", "Nhóm ở chính giữa", "Nhóm có tần số lớn nhất", "Nhóm cuối cùng"],
                2,
                "Nhóm chứa mốt là nhóm có tần số lớn nhất.",
            ),
            _mc(
                "Mẫu số liệu có bảng: $[10; 20): 5$; $[20; 30): 10$; $[30; 40): 5$. Số trung bình của mẫu là:",
                ["$20$", "$25$", "$30$", "$22{,}5$"],
                1,
                "Do bảng đối xứng quanh nhóm giữa $[20; 30)$ nên $\\bar{x} = 25$.",
            ),
            _tf(
                "Khảo sát quãng đường chạy bộ (km) trong tuần của $20$ người: $[0; 10): 4$ người; $[10; 20): 8$ người; $[20; 30): 8$ người. Xét các khẳng định sau:",
                [
                    "Cỡ mẫu là $n = 20$.",
                    "Nhóm chứa trung vị là $[10; 20)$.",
                    "Trung vị của mẫu là $M_e = 17{,}5$.",
                    "Tứ phân vị thứ nhất $Q_1$ thuộc nhóm $[0; 10)$.",
                ],
                [True, True, True, False],
                "a) Đúng. b) Đúng ($n/2 = 10$; tích lũy nhóm 1 là $4$, nhóm 2 là $12$). c) Đúng ($10 + \\frac{10 - 4}{8}\\cdot 10 = 17{,}5$). d) Sai ($n/4 = 5 > 4$ nên $Q_1$ thuộc $[10; 20)$).",
            ),
            _sa(
                "Tính số trung bình của mẫu số liệu ghép nhóm: $[10; 20): 5$; $[20; 30): 10$; $[30; 40): 5$.",
                ["25"],
                25,
                "$\\bar{x} = \\dfrac{5\\cdot 15 + 10\\cdot 25 + 5\\cdot 35}{20} = 25$.",
            ),
            _sa(
                "Tính trung vị $M_e$ của mẫu số liệu ghép nhóm: $[0; 10): 4$; $[10; 20): 8$; $[20; 30): 8$.",
                ["17,5", "17.5"],
                17.5,
                "$M_e = 10 + \\dfrac{10 - 4}{8}\\cdot 10 = 17{,}5$.",
            ),
        ],
    },

    # =========================================================================
    # CHUYÊN ĐỀ 9: CÁC QUY TẮC TÍNH XÁC SUẤT
    # =========================================================================
    {
        "id": "math-11-ch9-xac-suat",
        "subject_id": "math",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chuyên đề 9: Các quy tắc tính xác suất",
        "title": "Các quy tắc tính xác suất (Quy tắc cộng & Quy tắc nhân)",
        "summary": "Biến cố hợp, biến cố giao, biến cố xung khắc, biến cố độc lập và công thức cộng/nhân xác suất.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 109,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Sau khi học xong chuyên đề này, em sẽ làm chủ hai quy tắc xương sống của Lí thuyết Xác suất:
> - Phân biệt chính xác biến cố hợp ($A \cup B$), biến cố giao ($AB$), **hai biến cố xung khắc** và **hai biến cố độc lập**.
> - Vận dụng thành thạo **công thức cộng xác suất** (tổng quát và trường hợp xung khắc) cùng **công thức nhân xác suất** cho các biến cố độc lập.
> - Kết hợp nhuần nhuyễn sơ đồ Ven, sơ đồ hình cây và biến cố đối để giải quyết mọi bài toán xác suất nhiều giai đoạn và hệ thống kĩ thuật thực tế.

![Sơ đồ trực quan: Sơ đồ Ven quy tắc cộng và sơ đồ hình cây quy tắc nhân xác suất](/diagrams/math/math-11-ch9-xac-suat.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** **Trực giác Sơ đồ Ven & Sơ đồ Hình cây:** Hãy hình dung toàn bộ không gian mẫu $\Omega$ là một hình chữ nhật có diện tích bằng $1$, còn xác suất $P(A)$ là diện tích miền $A$.
> - Khi tính diện tích phần hợp $A \cup B$, nếu chỉ cộng $P(A) + P(B)$ thì phần chồng lấp $AB$ bị **đếm thừa hai lần** — do đó phải trừ đi đúng một lần $P(AB)$!
> - Khi hai hành động xảy ra **độc lập** (ví dụ xạ thủ 1 bắn không ảnh hưởng đến tâm lí xạ thủ 2), tỉ lệ diện tích trúng của người thứ hai trong miền $A$ vẫn giữ nguyên bằng $P(B)$, nên xác suất đồng thời cả hai xảy ra chính là tích $P(A)\cdot P(B)$.

#### 2.1. Hệ thống Công thức Cộng và Nhân Xác suất

Công thức cộng xác suất tổng quát (đúng cho mọi hai biến cố $A, B$ bất kì):
$$P(A \cup B) = P(A) + P(B) - P(AB)$$

Công thức cộng cho hai biến cố xung khắc ($A \cap B = \varnothing$):
$$A \cap B = \varnothing \implies P(A \cup B) = P(A) + P(B)$$

Công thức nhân xác suất cho hai biến cố độc lập:
$$A, B \text{ độc lập} \iff P(AB) = P(A)\cdot P(B)$$

Quy tắc biến cố đối cho bài toán "ít nhất một" ($A_1, A_2, \dots, A_k$ độc lập):
$$P(A_1 \cup A_2 \cup \dots \cup A_k) = 1 - P(\bar{A}_1)\cdot P(\bar{A}_2)\cdots P(\bar{A}_k)$$

#### 2.2. Phân biệt cốt lõi: Xung khắc vs Độc lập & Từ điển biến cố

| Tiêu chí so sánh | Hai biến cố **Xung khắc** | Hai biến cố **Độc lập** |
| :--- | :--- | :--- |
| Bản chất trực quan | Không bao giờ xảy ra đồng thời ($A \cap B = \varnothing$) | Việc $A$ xảy ra hay không **không làm thay đổi** xác suất của $B$ |
| Giá trị xác suất giao $P(AB)$ | $P(AB) = 0$ | $P(AB) = P(A)\cdot P(B)$ |
| Công thức hợp $P(A \cup B)$ | $P(A) + P(B)$ | $P(A) + P(B) - P(A)\cdot P(B)$ |
| Hệ quả kéo theo | Không thể đồng thời độc lập nếu $P(A) > 0,\; P(B) > 0$ | Các cặp $(\bar{A}, B)$, $(A, \bar{B})$, $(\bar{A}, \bar{B})$ cũng **độc lập** |
| Ví dụ kinh điển | Tung $1$ xúc xắc: $A =$ "ra mặt chẵn", $B =$ "ra mặt $5$" | Tung $2$ đồng xu riêng: $A =$ "xu 1 sấp", $B =$ "xu 2 ngửa" |

| Diễn đạt tiếng Việt trong đề bài | Kí hiệu biến cố | Công thức tính nhanh (khi $A, B$ độc lập) |
| :--- | :--- | :--- |
| Cả $A$ và $B$ cùng xảy ra | $AB$ | $P(A)\cdot P(B)$ |
| Có ít nhất một trong hai biến cố xảy ra | $A \cup B$ | $1 - P(\bar{A})\cdot P(\bar{B}) = P(A) + P(B) - P(A)P(B)$ |
| Không có biến cố nào xảy ra | $\bar{A}\bar{B}$ | $P(\bar{A})\cdot P(\bar{B}) = [1 - P(A)][1 - P(B)]$ |
| Chỉ có đúng một biến cố xảy ra | $A\bar{B} \cup \bar{A}B$ | $P(A)P(\bar{B}) + P(\bar{A})P(B)$ |
| Chỉ có $A$ xảy ra (và $B$ không xảy ra) | $A\bar{B}$ | $P(A)P(\bar{B})$ (tổng quát mọi $A, B$: $P(A) - P(AB)$) |

> **[Công thức trọng tâm]** **Định lí phân tách biến cố theo hệ đầy đủ:** Mọi biến cố $A$ đều có thể tách thành hợp của hai biến cố xung khắc $A = AB \cup A\bar{B}$, từ đó luôn có $P(A) = P(AB) + P(A\bar{B})$, suy ra $P(A\bar{B}) = P(A) - P(AB)$ ngay cả khi $A$ và $B$ **không độc lập**!

### 3. Phân dạng toán & Phương pháp giải chi tiết

#### Dạng 1: Vận dụng công thức cộng tổng quát & Sơ đồ Ven
- **Nhận diện:** Bài toán khảo sát hai nhóm có phần chung (học sinh thích Toán/Anh, số chia hết cho $2$ hoặc $3$, bài toán cho $P(A), P(B), P(AB)$).
- **Các bước giải:** Bước 1: Gọi tên rõ các biến cố $A, B$ và nhận diện miền giao $AB$ $\to$ Bước 2: Tính $P(A), P(B), P(AB)$ rồi lắp vào $P(A \cup B) = P(A) + P(B) - P(AB)$ $\to$ Bước 3: Dùng phần bù $1 - P(A \cup B)$ nếu đề hỏi "không thuộc nhóm nào".

#### Dạng 2: Vận dụng công thức nhân cho các biến cố độc lập
- **Nhận diện:** Hai xạ thủ bắn độc lập, chọn ngẫu nhiên sản phẩm từ hai lô riêng biệt, tung nhiều đồng xu/xúc xắc khác nhau.
- **Các bước giải:** Bước 1: Đặt biến cố thành phần $A_1, A_2, \dots$ và xác nhận tính độc lập $\to$ Bước 2: Phân tích biến cố cần tính thành tích các biến cố thành phần hoặc hợp của các trường hợp **xung khắc** (vẽ sơ đồ hình cây nếu có từ $2$ nhánh trở lên) $\to$ Bước 3: Nhân xác suất dọc theo từng nhánh rồi cộng các nhánh thỏa mãn.

#### Dạng 3: Bài toán "Ít nhất một" bằng biến cố đối
- **Nhận diện:** Đề có từ khóa *"ít nhất một người trúng"*, *"hệ thống vẫn hoạt động"*, *"có ít nhất một lần xuất hiện mặt sấp"*.
- **Các bước giải:** Bước 1: Xác định biến cố đối $\bar{E} =$ *"không có ai trúng / tất cả đều hỏng"* $\to$ Bước 2: Tính $P(\bar{E})$ cực gọn bằng một phép nhân duy nhất $P(\bar{A}_1)P(\bar{A}_2)\cdots P(\bar{A}_k)$ $\to$ Bước 3: Lấy $P(E) = 1 - P(\bar{E})$.

#### Dạng 4: Kiểm tra tính độc lập và phân tích độ tin cậy hệ thống kĩ thuật
- **Nhận diện:** Kiểm tra hai biến cố có độc lập không; tính xác suất hoạt động của mạch điện mắc nối tiếp (cần tất cả tốt) hoặc song song (chỉ cần ít nhất một nhánh tốt).
- **Các bước giải:** Bước 1: Tính riêng $P(A), P(B)$ và $P(AB)$ từ không gian mẫu $\to$ Bước 2: So sánh $P(AB)$ với tích $P(A)\cdot P(B)$: bằng nhau $\Rightarrow$ độc lập; khác nhau $\Rightarrow$ không độc lập.

> **[Ví dụ minh họa]** **Đề bài:** Một lớp có $40$ học sinh, trong đó $25$ bạn thích môn Toán, $20$ bạn thích môn Tiếng Anh và $10$ bạn thích cả hai môn. Chọn ngẫu nhiên $1$ học sinh. Tính xác suất để bạn đó: a) Thích ít nhất một trong hai môn; b) Chỉ thích đúng một trong hai môn; c) Không thích môn nào trong hai môn trên.
> **Phân tích & Lời giải:**
> - Gọi $A$ là biến cố chọn được bạn thích Toán, $B$ là biến cố chọn được bạn thích Tiếng Anh. Ta có $P(A) = \dfrac{25}{40} = 0{,}625$; $P(B) = \dfrac{20}{40} = 0{,}5$; $P(AB) = \dfrac{10}{40} = 0{,}25$.
> - **a)** Thích ít nhất một môn là biến cố hợp $A \cup B$: $P(A \cup B) = P(A) + P(B) - P(AB) = 0{,}625 + 0{,}5 - 0{,}25 = 0{,}875$ (hay $\dfrac{7}{8}$).
> - **b)** Chỉ thích đúng một môn là $(A \cup B) \setminus AB$, có xác suất $P = P(A \cup B) - P(AB) = 0{,}875 - 0{,}25 = 0{,}625$ (hay $\dfrac{5}{8}$).
> - **c)** Không thích môn nào là biến cố đối $\overline{A \cup B}$, có xác suất $P(\overline{A \cup B}) = 1 - 0{,}875 = 0{,}125$ (hay $\dfrac{1}{8}$).

### 4. Sai lầm cần tránh, Mẹo giải nhanh & Ứng dụng

> **[Bẫy & Sai lầm thường gặp]**
> 1. **Đánh đồng "xung khắc" với "độc lập" (bẫy kinh điển số 1!):** Trái ngược hoàn toàn! Hai biến cố có xác suất dương mà xung khắc thì **chắc chắn KHÔNG độc lập** (vì $P(AB) = 0 \neq P(A)P(B) > 0$). Biết $A$ đã xảy ra lập tức ép xác suất của $B$ tụt về $0$, chứng tỏ chúng phụ thuộc chặt chẽ vào nhau!
> 2. **Cộng $P(A) + P(B)$ mà quên trừ $P(AB)$ khi hai biến cố KHÔNG xung khắc:** Ví dụ $P(A) = 0{,}7,\; P(B) = 0{,}8$ mà cộng thẳng sẽ ra $1{,}5 > 1$ (vô lí ngay!).
> 3. **Dùng quy tắc nhân $P(AB) = P(A)P(B)$ cho bài toán lấy KHÔNG hoàn lại trong cùng $1$ hộp:** Khi lấy $2$ bi liên tiếp không hoàn lại từ $1$ hộp, kết quả lần $2$ phụ thuộc lần $1$ nên **không độc lập** (phải dùng xác suất có điều kiện ở lớp 12 hoặc đếm tổ hợp!).
> 4. **Quên mất $1$ trường hợp khi tính "đúng một biến cố xảy ra":** Phải cộng đủ hai nhánh xung khắc là $A\bar{B}$ ("$A$ trúng, $B$ trượt") **và** $\bar{A}B$ ("$A$ trượt, $B$ trúng").

> **[Mẹo giải nhanh]**
> - **Kiểm tra tổng xác suất trên mọi sơ đồ hình cây:** Tổng xác suất tất cả các nhánh cùng xuất phát từ một nút luôn phải bằng đúng **$1$**, và tổng xác suất tất cả các lá cuối cùng cũng phải bằng đúng **$1$**!
> - **Thấy "ít nhất 1" $\to$ Lập tức nghĩ đến $1 - P(\text{tất cả đều trượt})$:** Đặc biệt khi có $3, 4$ xạ thủ/linh kiện, cách trực tiếp phải tách $7$–$15$ trường hợp trong khi biến cố đối chỉ tốn **1 phép nhân**!

> **[Ứng dụng thực tế]** Quy tắc cộng và nhân xác suất là nền tảng của **kĩ thuật độ tin cậy (Reliability Engineering)** trong hàng không và trung tâm dữ liệu (thiết kế nguồn điện dự phòng song song để đạt độ sẵn sàng $99{,}99\%$), **định phí bảo hiểm**, **di truyền học Mendel** (lai các cặp tính trạng phân li độc lập), và đánh giá rủi ro trong tài chính – y học.""",
        "exercises": [
            {
                "source_label": "Ví dụ 1 · Chuyên đề 9 (Toán 11)",
                "prompt_markdown": "Hai xạ thủ bắn độc lập vào cùng một mục tiêu. Xác suất bắn trúng của xạ thủ thứ nhất là $0{,}7$ và của xạ thủ thứ hai là $0{,}8$. Tính xác suất để: a) Cả hai đều bắn trúng; b) Mục tiêu bị bắn trúng (ít nhất một người trúng).",
                "hint_markdown": "**Bình luận tư duy:** Cách dùng biến cố đối $1 - P(\\bar{A})\\cdot P(\\bar{B})$ đặc biệt hiệu quả khi có từ $3$ xạ thủ/linh kiện trở lên.",
                "solution_markdown": "Gọi $A, B$ là biến cố xạ thủ 1, 2 bắn trúng. Vì $A, B$ độc lập:\n- a) $P(AB) = P(A)\\cdot P(B) = 0{,}7 \\cdot 0{,}8 = 0{,}56$.\n- b) $P(A \\cup B) = P(A) + P(B) - P(AB) = 0{,}7 + 0{,}8 - 0{,}56 = 0{,}94$ (hoặc $1 - 0{,}3 \\cdot 0{,}2 = 0{,}94$).",
            },
            {
                "source_label": "Ví dụ 2 · Vận dụng (Kết hợp quy tắc cộng và nhân)",
                "prompt_markdown": r"""Hộp thứ nhất chứa $4$ viên bi đỏ và $6$ viên bi xanh; hộp thứ hai chứa $7$ viên bi đỏ và $3$ viên bi xanh. Lấy ngẫu nhiên từ mỗi hộp $1$ viên bi. Tính xác suất để $2$ viên bi lấy ra: a) Có cùng màu; b) Khác màu nhau.""",
                "hint_markdown": r"""**Bình luận tư duy:** Hai lần lấy từ hai hộp riêng biệt là độc lập. Biến cố "cùng màu" tách thành hợp của hai biến cố xung khắc: "cùng đỏ" hoặc "cùng xanh".""",
                "solution_markdown": r"""- Gọi $D_1, X_1$ lần lượt là biến cố lấy được bi đỏ, bi xanh ở hộp $1$; $D_2, X_2$ tương ứng ở hộp $2$.
- Ta có: $P(D_1) = \dfrac{4}{10} = 0{,}4$, $P(X_1) = 0{,}6$; $P(D_2) = \dfrac{7}{10} = 0{,}7$, $P(X_2) = 0{,}3$.
- **Câu a (Hai bi cùng màu):** Biến cố $E = D_1 D_2 \cup X_1 X_2$. Vì $D_1 D_2$ và $X_1 X_2$ xung khắc, còn các cặp $(D_1, D_2)$ và $(X_1, X_2)$ độc lập nên:
  $$P(E) = P(D_1)\cdot P(D_2) + P(X_1)\cdot P(X_2) = 0{,}4\cdot 0{,}7 + 0{,}6\cdot 0{,}3 = 0{,}28 + 0{,}18 = 0{,}46$$
- **Câu b (Hai bi khác màu):** Là biến cố đối $\bar{E}$ của $E$:
  $$P(\bar{E}) = 1 - P(E) = 1 - 0{,}46 = 0{,}54$$
  *(Kiểm tra trực tiếp: $0{,}4\cdot 0{,}3 + 0{,}6\cdot 0{,}7 = 0{,}12 + 0{,}42 = 0{,}54$, hoàn toàn trùng khớp!)*""",
            },
            {
                "source_label": "Ví dụ 3 · Thực tế (Độ tin cậy mạch điện nối tiếp & song song)",
                "prompt_markdown": r"""Một hệ thống điện tử gồm $3$ linh kiện $L_1, L_2, L_3$ hoạt động độc lập, với xác suất hoạt động tốt tương ứng là $0{,}9;\; 0{,}8$ và $0{,}7$. Tính xác suất để hệ thống hoạt động tốt trong hai phương án thiết kế:
a) Ba linh kiện mắc **nối tiếp** (hệ thống chỉ chạy khi cả $3$ linh kiện cùng tốt).
b) Ba linh kiện mắc **song song** (hệ thống chạy khi có ít nhất $1$ linh kiện tốt).""",
                "hint_markdown": r"""**Bình luận tư duy:** Ở câu a dùng quy tắc nhân trực tiếp; ở câu b dùng biến cố đối ("cả $3$ linh kiện cùng hỏng") sẽ chỉ cần $1$ dòng tính!""",
                "solution_markdown": r"""- Gọi $A_1, A_2, A_3$ lần lượt là biến cố linh kiện $L_1, L_2, L_3$ hoạt động tốt. Ta có $P(A_1) = 0{,}9,\; P(A_2) = 0{,}8,\; P(A_3) = 0{,}7$ và chúng đôi một độc lập.
- **Câu a (Mắc nối tiếp):** Hệ thống chạy tốt ứng với biến cố giao $A_1 A_2 A_3$:
  $$P_{\text{nối tiếp}} = P(A_1)\cdot P(A_2)\cdot P(A_3) = 0{,}9 \cdot 0{,}8 \cdot 0{,}7 = 0{,}504$$
- **Câu b (Mắc song song):** Biến cố đối là cả $3$ linh kiện cùng hỏng ($\bar{A}_1 \bar{A}_2 \bar{A}_3$):
  $$P(\bar{A}_1 \bar{A}_2 \bar{A}_3) = (1 - 0{,}9)(1 - 0{,}8)(1 - 0{,}7) = 0{,}1 \cdot 0{,}2 \cdot 0{,}3 = 0{,}006$$
  Suy ra xác suất hệ thống chạy tốt là:
  $$P_{\text{song song}} = 1 - 0{,}006 = 0{,}994$$
- **Nhận xét kĩ thuật:** Cùng $3$ linh kiện như nhau nhưng thiết kế dự phòng song song nâng độ tin cậy hệ thống từ $50{,}4\%$ lên đến $99{,}4\%$!""",
            },
        ],
        "quiz": [
            _mc(
                "Nếu $A$ và $B$ là hai biến cố xung khắc thì $P(A \\cup B)$ bằng:",
                ["$P(A)\\cdot P(B)$", "$P(A) + P(B)$", "$P(A) - P(B)$", "$1 - P(A)P(B)$"],
                1,
                "Hai biến cố xung khắc có $P(AB) = 0$ nên $P(A \\cup B) = P(A) + P(B)$.",
            ),
            _mc(
                "Nếu $A$ và $B$ độc lập với $P(A) = 0{,}5$; $P(B) = 0{,}6$ thì $P(AB)$ bằng:",
                ["$1{,}1$", "$0{,}1$", "$0{,}3$", "$0{,}8$"],
                2,
                "$P(AB) = P(A)\\cdot P(B) = 0{,}5\\cdot 0{,}6 = 0{,}3$.",
            ),
            _mc(
                "Cho $P(A) = 0{,}6$; $P(B) = 0{,}5$; $P(AB) = 0{,}2$. Giá trị $P(A \\cup B)$ bằng:",
                ["$0{,}9$", "$1{,}1$", "$0{,}8$", "$0{,}3$"],
                0,
                "$P(A \\cup B) = 0{,}6 + 0{,}5 - 0{,}2 = 0{,}9$.",
            ),
            _mc(
                "Hai biến cố $A$ và $B$ có $P(A) > 0,\\; P(B) > 0$ và xung khắc với nhau thì:",
                ["Luôn độc lập", "Không độc lập", "$P(A) + P(B) = 1$", "$P(AB) = 1$"],
                1,
                "Vì $P(AB) = 0 \\neq P(A)P(B) > 0$ nên $A$ và $B$ không độc lập.",
            ),
            _tf(
                "Một hệ thống máy chủ có hai bộ nguồn hoạt động độc lập. Xác suất bộ nguồn 1 và bộ nguồn 2 hoạt động ổn định trong một ngày lần lượt là $0{,}9$ và $0{,}8$. Xét các khẳng định sau:",
                [
                    "Xác suất cả hai bộ nguồn đều hoạt động ổn định là $0{,}72$.",
                    "Xác suất cả hai bộ nguồn đều gặp sự cố là $0{,}02$.",
                    "Xác suất hệ thống vẫn chạy được (ít nhất một bộ nguồn ổn định) là $0{,}98$.",
                    "Xác suất chỉ có đúng một bộ nguồn hoạt động ổn định là $0{,}28$.",
                ],
                [True, True, True, False],
                "a) Đúng ($0{,}9\\cdot 0{,}8 = 0{,}72$). b) Đúng ($0{,}1\\cdot 0{,}2 = 0{,}02$). c) Đúng ($1 - 0{,}02 = 0{,}98$). d) Sai ($0{,}9\\cdot 0{,}2 + 0{,}1\\cdot 0{,}8 = 0{,}26$).",
            ),
            _sa(
                "Cho hai biến cố độc lập $A, B$ có $P(A) = 0{,}4$ và $P(B) = 0{,}5$. Tính $P(A \\cup B)$.",
                ["0,7", "0.7"],
                0.7,
                "$P(A \\cup B) = 0{,}4 + 0{,}5 - 0{,}4\\cdot 0{,}5 = 0{,}7$.",
            ),
            _sa(
                "Hai động cơ hoạt động độc lập có xác suất hỏng lần lượt là $0{,}1$ và $0{,}2$. Tính xác suất để có ít nhất một động cơ hoạt động tốt.",
                ["0,98", "0.98"],
                0.98,
                "$P = 1 - 0{,}1\\cdot 0{,}2 = 0{,}98$.",
            ),
        ],
    },

    # =========================================================================
    # CHUYÊN ĐỀ LỰA CHỌN 11.1: PHÉP BIẾN HÌNH TRONG MẶT PHẲNG
    # =========================================================================
    {
        "id": "math-11-lc1-phep-bien-hinh",
        "subject_id": "math",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chuyên đề lựa chọn 11.1: Phép biến hình trong mặt phẳng",
        "title": "Phép biến hình trong mặt phẳng (Dời hình & Đồng dạng)",
        "summary": "Biểu thức tọa độ phép tịnh tiến, đối xứng trục/tâm, phép quay, phép vị tự và phép đồng dạng.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 110,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Sau khi học xong chuyên đề lựa chọn này, em sẽ nắm vững ngôn ngữ hình học tọa độ hiện đại của các phép biến hình:
> - Nắm chắc định nghĩa, tính chất và biểu thức tọa độ của $5$ phép biến hình cốt lõi: **tịnh tiến**, **đối xứng trục**, **đối xứng tâm**, **phép quay** và **phép vị tự**.
> - Phân biệt rõ bản chất của **phép dời hình** (bảo toàn khoảng cách) và **phép đồng dạng** tỉ số $k$ (phóng đại/thu nhỏ độ dài $\lvert k \rvert$ lần và diện tích $k^2$ lần).
> - Tìm thành thạo tọa độ ảnh của điểm, phương trình ảnh của đường thẳng, đường tròn và xử lí phép hợp thành nhiều phép biến hình.

![Sơ đồ trực quan: Phép tịnh tiến, phép quay 90 độ và phép vị tự tỉ số k trên mặt phẳng tọa độ](/diagrams/math/math-11-lc1-phep-bien-hinh.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** **Trực giác của Phép dời hình và Phép đồng dạng:** Hãy tưởng tượng một hình vẽ trên tấm phim trong suốt:
> - **Phép dời hình** (tịnh tiến, lật đối xứng trục, xoay $180^\circ$ quanh tâm, xoay góc $\varphi$) chỉ di chuyển hoặc lật tấm phim mà **không hề kéo giãn**, nên mọi khoảng cách $M'N' = MN$ được bảo toàn tuyệt đối — ảnh mới **bằng** hình cũ!
> - **Phép vị tự tâm $I$ tỉ số $k$** ($\overrightarrow{IM'} = k\overrightarrow{IM}$) giống như thao tác **Zoom ảnh** từ tâm $I$: nếu $\lvert k \rvert > 1$ hình phóng to, $0 < \lvert k \rvert < 1$ hình thu nhỏ, còn $k < 0$ hình vừa phóng/thu vừa **lật ngược sang phía đối diện** qua tâm $I$!

#### 2.1. Công thức tọa độ cốt lõi của các phép biến hình

Biểu thức tọa độ phép tịnh tiến $T_{\vec{v}}$ theo vectơ $\vec{v} = (a; b)$:
$$x' = x + a, \qquad y' = y + b$$

Biểu thức tọa độ phép đối xứng tâm $Đ_I$ với tâm $I(a; b)$:
$$x' = 2a - x, \qquad y' = 2b - y$$

Biểu thức tọa độ phép vị tự $V_{(I, k)}$ tâm $I(a; b)$ tỉ số $k \neq 0$:
$$x' - a = k(x - a), \qquad y' - b = k(y - b)$$

Biến đổi độ dài, bán kính và diện tích qua phép đồng dạng tỉ số $k > 0$ (hoặc phép vị tự tỉ số $k \neq 0$):
$$M'N' = \lvert k \rvert \cdot MN, \qquad R' = \lvert k \rvert \cdot R, \qquad S' = k^2 \cdot S$$

#### 2.2. Bảng tổng hợp Biểu thức tọa độ & Đối chiếu Dời hình – Đồng dạng

| Phép biến hình | Kí hiệu | Biểu thức tọa độ $M(x; y) \mapsto M'(x'; y')$ | Đặc trưng ảnh đường thẳng $d$ |
| :--- | :--- | :--- | :--- |
| Tịnh tiến theo $\vec{v} = (a; b)$ | $T_{\vec{v}}$ | $x' = x + a;\; y' = y + b$ | $d' \parallel d$ hoặc $d' \equiv d$ |
| Đối xứng trục $Ox$ / $Oy$ | $Đ_{Ox},\; Đ_{Oy}$ | Qua $Ox$: $(x; -y)$; Qua $Oy$: $(-x; y)$ | Đổi dấu tọa độ vuông góc với trục |
| Đối xứng đường thẳng $y = x$ | $Đ_{y=x}$ | $x' = y;\; y' = x$ | Hoán đổi vai trò $x \leftrightarrow y$ |
| Đối xứng tâm $O(0; 0)$ | $Đ_O$ | $x' = -x;\; y' = -y$ | $d' \parallel d$ hoặc $d' \equiv d$ (là $Q_{(O, 180^\circ)}$ và $V_{(O, -1)}$) |
| Quay tâm $O$ góc $+90^\circ$ / $-90^\circ$ | $Q_{(O, \pm 90^\circ)}$ | $+90^\circ$: $(-y; x)$; $-90^\circ$: $(y; -x)$ | $d' \perp d$ (vuông góc đường thẳng cũ!) |
| Quay tâm $O$ góc $\varphi$ tổng quát | $Q_{(O, \varphi)}$ | $x' = x\cos\varphi - y\sin\varphi;\; y' = x\sin\varphi + y\cos\varphi$ | Góc giữa $d$ và $d'$ xác định bởi $\varphi$ |
| Vị tự tâm $O$ tỉ số $k$ | $V_{(O, k)}$ | $x' = kx;\; y' = ky$ | $d' \parallel d$ hoặc $d' \equiv d$; $R' = \lvert k \rvert R$ |

| Yếu tố so sánh | Phép dời hình ($T_{\vec{v}}, Đ_d, Đ_I, Q_{(O,\varphi)}$) | Phép đồng dạng tỉ số $k > 0$ (gồm $V_{(I, \pm k)}$) |
| :--- | :--- | :--- |
| Khoảng cách $M'N'$ | Bảo toàn tuyệt đối ($M'N' = MN$) | Nhân lên $k$ lần ($M'N' = k\cdot MN$) |
| Số đo góc & Tính thẳng hàng | Bảo toàn tuyệt đối | Bảo toàn tuyệt đối |
| Đường tròn tâm $I$, bán kính $R$ | Thành đường tròn tâm $I'$, bán kính $R' = R$ | Thành đường tròn tâm $I'$, bán kính $R' = k R$ |
| Diện tích đa giác / hình tròn | Giữ nguyên ($S' = S$) | Nhân lên **$k^2$ lần** ($S' = k^2 S$) |

> **[Công thức trọng tâm]** **Mối liên hệ cấu trúc giữa các phép biến hình:**
> - Phép dời hình là trường hợp đặc biệt của phép đồng dạng với tỉ số $k = 1$.
> - Mọi phép đồng dạng tỉ số $k$ đều là **hợp thành** của một phép vị tự tỉ số $k$ (hoặc $-k$) và một phép dời hình.
> - Đặc biệt: $Đ_O \equiv Q_{(O, 180^\circ)} \equiv V_{(O, -1)}$.

### 3. Phân dạng toán & Phương pháp giải chi tiết

#### Dạng 1: Tìm tọa độ ảnh $M'$ hoặc tìm điểm gốc $M$ từ ảnh $M'$
- **Nhận diện:** Cho $M(x; y)$ và phép biến hình, hỏi $M'$; hoặc cho $M'$ hỏi $M$.
- **Các bước giải:** Bước 1: Chọn đúng biểu thức tọa độ $(x', y')$ theo $(x, y)$ $\to$ Bước 2: Nếu tìm ảnh $M'$, thay trực tiếp $(x; y)$; nếu tìm điểm gốc $M$, rút ngược $(x; y)$ theo $(x'; y')$ (ví dụ $T_{\vec{v}}^{-1} = T_{-\vec{v}}$, $Q_{(O, 90^\circ)}^{-1} = Q_{(O, -90^\circ)}$, $V_{(O, k)}^{-1} = V_{(O, 1/k)}$).

#### Dạng 2: Tìm phương trình ảnh $d'$ của đường thẳng $d: Ax + By + C = 0$
- **Nhận diện:** Viết phương trình đường thẳng ảnh sau phép tịnh tiến, đối xứng, quay hoặc vị tự.
- **Các bước giải:**
  - *Cách tổng quát (áp dụng cho mọi phép):* Bước 1: Từ biểu thức tọa độ, rút $x, y$ theo $x', y'$ $\to$ Bước 2: Thế vào phương trình $Ax + By + C = 0$ rồi bỏ dấu phẩy để thu được $d'$.
  - *Cách nhanh cho $T_{\vec{v}}, Đ_I, V_{(I,k)}$:* Do $d' \parallel d$ (hoặc trùng) nên viết ngay $d': Ax + By + C' = 0$, lấy $1$ điểm $A \in d$, tìm ảnh $A'$ rồi thay vào $d'$ để tìm $C'$!

#### Dạng 3: Tìm phương trình ảnh $(C')$ của đường tròn $(C)$
- **Nhận diện:** Cho $(C): (x - a)^2 + (y - b)^2 = R^2$ hoặc dạng khai triển $x^2 + y^2 - 2ax - 2by + c = 0$.
- **Các bước giải:** Bước 1: Đọc chính xác tâm $J(a; b)$ và bán kính $R = \sqrt{a^2 + b^2 - c}$ $\to$ Bước 2: Tìm tọa độ tâm ảnh $J'$ bằng công thức điểm và tính bán kính ảnh $R' = \lvert k \rvert R$ ($R' = R$ nếu là phép dời hình) $\to$ Bước 3: Lập ngay $(C'): (x - x_{J'})^2 + (y - y_{J'})^2 = (R')^2$.

#### Dạng 4: Hợp thành nhiều phép biến hình & Bài toán diện tích
- **Nhận diện:** Thực hiện liên tiếp phép $F_1$ rồi đến phép $F_2$; tính tỉ số diện tích hoặc chu vi hình ảnh.
- **Các bước giải:** Bước 1: Áp dụng đúng thứ tự $M \xrightarrow{F_1} M_1 \xrightarrow{F_2} M_2$ (lưu ý phép hợp thành nói chung **không giao hoán**!) $\to$ Bước 2: Tỉ số đồng dạng tổng bằng tích các tỉ số $\lvert k_1 \cdot k_2 \rvert$, và diện tích nhân lên $(k_1 k_2)^2$ lần.

> **[Ví dụ minh họa]** **Đề bài:** Trong mặt phẳng $Oxy$, cho đường thẳng $d: 2x - y + 3 = 0$ và đường tròn $(C): (x - 2)^2 + (y + 1)^2 = 4$. Tìm ảnh của $d$ qua phép tịnh tiến theo $\vec{v} = (1; -3)$ và ảnh của $(C)$ qua phép quay tâm $O$ góc $90^\circ$.
> **Phân tích & Lời giải:**
> - **Ảnh của $d$ qua $T_{\vec{v}}$:** Từ $x' = x + 1,\; y' = y - 3$, rút ngược $x = x' - 1,\; y = y' + 3$. Thế vào $d$: $2(x' - 1) - (y' + 3) + 3 = 0 \iff 2x' - y' - 2 = 0$. Vậy $d': 2x - y - 2 = 0$.
> - **Ảnh của $(C)$ qua $Q_{(O, 90^\circ)}$:** Đường tròn $(C)$ có tâm $I(2; -1)$ và bán kính $R = 2$. Qua $Q_{(O, 90^\circ)}$, tâm $I(2; -1)$ biến thành $I'(-y_I; x_I) = (1; 2)$, còn bán kính không đổi $R' = R = 2$. Vậy $(C'): (x - 1)^2 + (y - 2)^2 = 4$.

### 4. Sai lầm cần tránh, Mẹo giải nhanh & Ứng dụng

> **[Bẫy & Sai lầm thường gặp]**
> 1. **Nhầm dấu giữa quay $+90^\circ$ và quay $-90^\circ$:** Chiều dương lượng giác là **ngược chiều kim đồng hồ**: điểm $(1; 0)$ quay $+90^\circ$ phải lên $(0; 1)$ $\Rightarrow (-y; x)$; quay $-90^\circ$ xuống $(0; -1)$ $\Rightarrow (y; -x)$. Quên công thức chỉ cần thử ngay điểm $(1; 0)$!
> 2. **Quên dấu trị tuyệt đối $\lvert k \rvert$ khi tính bán kính qua phép vị tự $k < 0$:** Phép vị tự tỉ số $k = -3$ biến đường tròn bán kính $2$ thành đường tròn bán kính $\lvert -3 \rvert \cdot 2 = 6$, tuyệt đối không viết $-6$!
> 3. **Thay nhầm dấu khi thế vào phương trình đường thẳng:** Với $T_{\vec{v}}$ ($\vec{v} = (a; b)$), ảnh của điểm cộng $(+a, +b)$, nhưng khi thế vào phương trình đường thẳng phải thay $x = x' - a,\; y = y' - b$ (**dấu trừ!**).
> 4. **Nhầm tỉ số diện tích là $k$ thay vì $k^2$:** Nếu phóng to cạnh tam giác gấp $3$ lần thì diện tích tăng gấp **$9$ lần** ($3^2 = 9$).

> **[Mẹo giải nhanh]**
> - **Mẹo chống quên công thức phép quay bằng điểm thử $A(1; 0)$:** Luôn tự hình dung điểm $A(1; 0)$ trên trục $Ox$: quay $+90^\circ$ lên $(0; 1)$ nên $x' = -y,\; y' = x$; quay $-90^\circ$ xuống $(0; -1)$ nên $x' = y,\; y' = -x$. Không bao giờ nhầm dấu!
> - **Mẹo tìm ảnh đường tròn siêu nhanh:** Tuyệt đối **không** khai triển và thế $(x, y)$ theo $(x', y')$ vào $(C)$ — chỉ cần biến đổi duy nhất $1$ điểm là **tâm $I$** rồi tính $R' = \lvert k \rvert R$, nhanh hơn gấp $5$ lần và không bao giờ nhầm dấu!

> **[Ứng dụng thực tế]** Toàn bộ **đồ họa game 2D/3D, hoạt hình Pixar và thiết kế giao diện CSS/SVG** (`translate`, `rotate`, `scale`, `matrix`) đều vận hành trực tiếp bằng biểu thức tọa độ các phép biến hình; trong kiến trúc – mĩ thuật, phép đối xứng và tịnh tiến tạo nên họa tiết lát gạch đối xứng (tessellation); còn trong quang học, thấu kính hội tụ tạo ảnh thật đảo ngược chính là một **phép vị tự tỉ số âm**!""",
        "exercises": [
            {
                "source_label": "Ví dụ 1 · Chuyên đề 11.1 (Toán 11)",
                "prompt_markdown": "Tìm ảnh của điểm $A(1; 4)$ qua phép tịnh tiến theo $\\vec{v} = (2; -3)$ và ảnh của $M(3; -1)$ qua phép vị tự tâm $O$ tỉ số $k = -2$.",
                "hint_markdown": "**Bình luận tư duy:** Phép vị tự tâm $O$ tỉ số $k = -2$ vừa đảo chiều qua gốc $O$ vừa phóng đại khoảng cách gấp $2$ lần.",
                "solution_markdown": "- $A' = (1 + 2;\\; 4 - 3) = (3; 1)$.\n- $M' = (-2\\cdot 3;\\; -2\\cdot(-1)) = (-6; 2)$.",
            },
            {
                "source_label": "Ví dụ 2 · Vận dụng (Ảnh đường tròn qua phép vị tự tâm bất kì)",
                "prompt_markdown": r"""Trong mặt phẳng tọa độ $Oxy$, cho điểm $I(1; -2)$ và đường tròn $(C): (x - 3)^2 + (y - 1)^2 = 9$. Viết phương trình đường tròn $(C')$ là ảnh của $(C)$ qua phép vị tự tâm $I$ tỉ số $k = -2$.""",
                "hint_markdown": r"""**Bình luận tư duy:** Chỉ cần tìm ảnh $J'$ của tâm $J(3; 1)$ bằng công thức $x' - a = k(x - a),\; y' - b = k(y - b)$ và tính bán kính mới $R' = \lvert k \rvert R$.""",
                "solution_markdown": r"""- **Bước 1:** Đường tròn $(C)$ có tâm $J(3; 1)$ và bán kính $R = \sqrt{9} = 3$.
- **Bước 2 (Tìm tọa độ tâm ảnh $J'(x'; y')$):** Áp dụng biểu thức tọa độ phép vị tự tâm $I(1; -2)$, tỉ số $k = -2$:
  $$\begin{cases} x' - 1 = -2(3 - 1) = -4 \\ y' - (-2) = -2\big(1 - (-2)\big) = -6 \end{cases} \iff \begin{cases} x' = -3 \\ y' = -8 \end{cases}$$
  Suy ra $J'(-3; -8)$.
- **Bước 3 (Tính bán kính & lập phương trình):** Bán kính của $(C')$ là $R' = \lvert -2 \rvert \cdot 3 = 6$.
  Vậy phương trình đường tròn ảnh là:
  $$(C'): (x + 3)^2 + (y + 8)^2 = 36$$""",
            },
            {
                "source_label": "Ví dụ 3 · Vận dụng (Hợp thành phép quay và phép vị tự)",
                "prompt_markdown": r"""Trong mặt phẳng $Oxy$, cho điểm $A(2; 1)$ và tam giác $ABC$ có diện tích bằng $6$. Thực hiện liên tiếp phép quay tâm $O$ góc $-90^\circ$ rồi tiếp tục phép vị tự tâm $O$ tỉ số $k = 3$ biến điểm $A$ thành $A''$ và tam giác $ABC$ thành tam giác $A''B''C''$. Tìm tọa độ $A''$ và diện tích tam giác $A''B''C''$.""",
                "hint_markdown": r"""**Bình luận tư duy:** Chú ý thực hiện đúng thứ tự từng phép: quay $-90^\circ$ trước ($(x; y) \mapsto (y; -x)$), rồi mới nhân tọa độ với $3$. Diện tích tăng theo bình phương tỉ số đồng dạng.""",
                "solution_markdown": r"""- **Bước 1 (Qua phép quay $Q_{(O, -90^\circ)}$):** Áp dụng công thức $(x; y) \mapsto (y; -x)$, điểm $A(2; 1)$ biến thành $A'(1; -2)$.
- **Bước 2 (Qua phép vị tự $V_{(O, 3)}$):** Điểm $A'(1; -2)$ biến thành:
  $$A'' = (3\cdot 1;\; 3\cdot(-2)) = (3; -6)$$
- **Bước 3 (Tính diện tích $\triangle A''B''C''$):** Hợp thành của phép quay (phép dời hình, tỉ số $1$) và phép vị tự tỉ số $k = 3$ là một phép đồng dạng tỉ số $k = 3$. Do đó:
  $$S_{A''B''C''} = 3^2 \cdot S_{ABC} = 9 \cdot 6 = 54$$""",
            },
        ],
        "quiz": [
            _mc(
                "Phép tịnh tiến theo $\\vec{v} = (-1; 3)$ biến $M(2; 5)$ thành điểm nào?",
                ["$(1; 8)$", "$(3; 2)$", "$(1; 2)$", "$(-2; 15)$"],
                0,
                "$M' = (2 - 1;\\; 5 + 3) = (1; 8)$.",
            ),
            _mc(
                "Ảnh của điểm $P(4; -2)$ qua phép đối xứng trục $Ox$ là:",
                ["$(-4; -2)$", "$(4; 2)$", "$(-4; 2)$", "$(-2; 4)$"],
                1,
                "Đối xứng qua $Ox$ giữ nguyên hoành độ và đổi dấu tung độ: $(4; 2)$.",
            ),
            _mc(
                "Phép vị tự tỉ số $k = -3$ biến đường tròn bán kính $R = 2$ thành đường tròn bán kính:",
                ["$-6$", "$6$", "$18$", "$\\dfrac{2}{3}$"],
                1,
                "$R' = |k|R = |-3|\\cdot 2 = 6$.",
            ),
            _mc(
                "Phép biến hình nào sau đây KHÔNG phải là phép dời hình?",
                ["Phép quay", "Phép tịnh tiến", "Phép vị tự tỉ số $k = 2$", "Phép đối xứng tâm"],
                2,
                "Phép vị tự tỉ số $k = 2$ làm thay đổi khoảng cách gấp $2$ lần nên không phải phép dời hình.",
            ),
            _tf(
                "Cho đường tròn $(C): (x - 1)^2 + (y + 2)^2 = 9$ và phép vị tự tâm $O$ tỉ số $k = 2$ biến $(C)$ thành $(C')$. Xét các khẳng định sau:",
                [
                    "Tâm của $(C)$ là $I(1; -2)$ và bán kính $R = 3$.",
                    "Tâm của $(C')$ là $I'(2; -4)$.",
                    "Bán kính của $(C')$ là $R' = 18$.",
                    "Diện tích hình tròn $(C')$ gấp $4$ lần diện tích hình tròn $(C)$.",
                ],
                [True, True, False, True],
                "a) Đúng. b) Đúng. c) Sai ($R' = 2\\cdot 3 = 6$). d) Đúng ($k^2 = 4$).",
            ),
            _sa(
                "Phép quay tâm $O$ góc $90^\\circ$ biến điểm $M(2; 5)$ thành $M'(x'; y')$. Tính $x' + y'$.",
                ["-3"],
                -3,
                "$M'(-5; 2) \\Rightarrow x' + y' = -5 + 2 = -3$.",
            ),
            _sa(
                "Phép đồng dạng tỉ số $k = 3$ biến một tam giác có diện tích $8$ thành tam giác mới có diện tích bằng bao nhiêu?",
                ["72"],
                72,
                "$S' = k^2\\cdot S = 3^2\\cdot 8 = 72$.",
            ),
        ],
    },

    # =========================================================================
    # CHUYÊN ĐỀ LỰA CHỌN 11.2: LÀM QUEN VỚI LÍ THUYẾT ĐỒ THỊ
    # =========================================================================
    {
        "id": "math-11-lc2-do-thi",
        "subject_id": "math",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chuyên đề lựa chọn 11.2: Làm quen với Lí thuyết đồ thị",
        "title": "Làm quen với Lí thuyết đồ thị (Euler & Thuật toán Dijkstra)",
        "summary": "Định lí bắt tay, đồ thị đầy đủ Kn, điều kiện chu trình/đường đi Euler và tìm đường đi ngắn nhất Dijkstra.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 111,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Sau khi học xong chuyên đề lựa chọn này, em sẽ tiếp cận nền tảng Toán rời rạc hiện đại của Tin học và tối ưu mạng lưới:
> - Hiểu rõ các khái niệm cốt lõi của đồ thị $G = (V, E)$: đỉnh, cạnh, bậc của đỉnh, đơn đồ thị, đồ thị đầy đủ $K_n$, tính liên thông và vận dụng thành thạo **Định lí bắt tay**.
> - Nhận biết chính xác điều kiện tồn tại **chu trình Euler**, **đường đi Euler** và phân biệt rõ với **chu trình/đường đi Hamilton**.
> - Vận dụng thành thạo **thuật toán Dijkstra** để tìm đường đi ngắn nhất trên đồ thị có trọng số dương.

![Sơ đồ trực quan: Chu trình, đường đi Euler và thuật toán Dijkstra tìm đường đi ngắn nhất trên đồ thị có trọng số](/diagrams/math/math-11-lc2-do-thi.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** **Câu chuyện $7$ cây cầu thành phố Königsberg (Euler, 1736):** Khi người dân tự hỏi liệu có thể đi dạo qua cả $7$ cây cầu mỗi cầu đúng $1$ lần không, Leonhard Euler đã xóa sạch bản đồ địa lí, chỉ giữ lại $4$ **đỉnh** (vùng đất) và $7$ **cạnh** (cây cầu). Ông phát hiện một chân lí trực quan tuyệt đẹp: ở mỗi vùng đất trung gian, cứ đi **vào** bằng $1$ cây cầu thì phải đi **ra** bằng $1$ cây cầu khác, nên tổng số cầu nối vào nó bắt buộc phải là **số chẵn**! Chỉ hai đỉnh đầu – cuối của hành trình mở mới được phép có bậc lẻ. Vì cả $4$ vùng đất ở Königsberg đều có bậc lẻ nên bài toán vô nghiệm — và ngành Lí thuyết đồ thị ra đời từ đó!

#### 2.1. Định lí bắt tay, Đồ thị đầy đủ & Thuật toán Dijkstra

Định lí bắt tay (tổng bậc tất cả các đỉnh luôn gấp đôi số cạnh):
$$\sum_{v \in V} \deg(v) = 2\lvert E \rvert$$

Số cạnh của đồ thị đầy đủ $K_n$ ($n$ đỉnh, mọi cặp đỉnh đều nối đúng $1$ cạnh):
$$\lvert E(K_n) \rvert = C_n^2 = \frac{n(n - 1)}{2}$$

Quy tắc cập nhật nhãn khoảng cách trong thuật toán Dijkstra (trọng số $w(u, v) > 0$):
$$d[v] = \min\big(d[v],\; d[u] + w(u, v)\big)$$

#### 2.2. Hệ thống phân loại Đồ thị & Đối chiếu Euler vs Hamilton

| Khái niệm đồ thị | Ý nghĩa & Tính chất đặc trưng | Lưu ý kĩ thuật |
| :--- | :--- | :--- |
| Đơn đồ thị | Không có khuyên (cạnh nối đỉnh với chính nó) và không có cạnh song song | Với $n$ đỉnh: $0 \le \deg(v) \le n - 1$ |
| Bậc đỉnh $\deg(v)$ | Số cạnh liên thuộc với $v$ (mỗi khuyên tính **hai** lần vào bậc) | Số đỉnh bậc lẻ trong mọi đồ thị luôn là **số chẵn** |
| Đồ thị liên thông | Giữa hai đỉnh bất kì luôn có ít nhất một đường đi nối chúng | Điều kiện **tiên quyết** để xét Euler/Hamilton |
| Đồ thị đầy đủ $K_n$ | Đơn đồ thị $n$ đỉnh mà hai đỉnh bất kì đều kề nhau | Mọi đỉnh có bậc $n - 1$; $K_n$ có chu trình Euler $\iff n$ lẻ ($n \ge 3$) |

| Tiêu chí đối chiếu | **Euler** (quan tâm **CẠNH**) | **Hamilton** (quan tâm **ĐỈNH**) |
| :--- | :--- | :--- |
| Yêu cầu cốt lõi | Đi qua mỗi **cạnh** đúng $1$ lần (được thăm lại đỉnh nhiều lần) | Đi qua mỗi **đỉnh** đúng $1$ lần (trừ đỉnh đầu $=$ đỉnh cuối với chu trình) |
| Chu trình (khép kín) | Đồ thị liên thông và **mọi đỉnh đều bậc chẵn** ($0$ đỉnh bậc lẻ) | Chưa có điều kiện cần & đủ đơn giản (ví dụ điều kiện đủ Dirac: $\deg(v) \ge \dfrac{n}{2}$) |
| Đường đi (mở) | Đồ thị liên thông và có **đúng $2$ đỉnh bậc lẻ** (đi từ đỉnh lẻ này sang đỉnh lẻ kia) | Có thể tồn tại kể cả khi đồ thị có nhiều đỉnh bậc lẻ |
| Ứng dụng tiêu biểu | Xe quét rác/bưu tá đi hết mọi tuyến phố không lặp lại | Người giao hàng (TSP) ghé thăm mọi địa điểm đúng $1$ lần |

> **[Công thức trọng tâm]** **Quy trình $4$ bước chạy thuật toán Dijkstra tìm đường ngắn nhất từ gốc $S$ đến đích $T$:**
> - **Bước 1:** Gán nhãn $d[S] = 0$ và $d[v] = +\infty$ cho mọi đỉnh $v \neq S$; tất cả các đỉnh ở trạng thái *chưa cố định*.
> - **Bước 2:** Trong các đỉnh *chưa cố định*, chọn đỉnh $u$ có nhãn $d[u]$ **nhỏ nhất** rồi đánh dấu cố định $u$.
> - **Bước 3:** Với mỗi đỉnh $v$ kề với $u$ và chưa cố định, nếu $d[u] + w(u, v) < d[v]$ thì cập nhật $d[v] = d[u] + w(u, v)$ và ghi nhớ đỉnh đi trước $\text{prev}[v] = u$.
> - **Bước 4:** Lặp lại Bước 2–3 cho đến khi cố định được đỉnh đích $T$, rồi truy vết ngược theo $\text{prev}$ để đọc lộ trình tối ưu.

### 3. Phân dạng toán & Phương pháp giải chi tiết

#### Dạng 1: Đếm cạnh, tính bậc đỉnh & Kiểm tra tính tồn tại đồ thị
- **Nhận diện:** Cho dãy bậc các đỉnh hoặc số đỉnh/số cạnh của giải đấu vòng tròn, mạng bắt tay.
- **Các bước giải:** Bước 1: Tính tổng bậc $\sum \deg(v)$ $\to$ Bước 2: Nếu tổng lẻ thì lập tức kết luận **không tồn tại** đồ thị; nếu tổng chẵn thì số cạnh $\lvert E \rvert = \dfrac{1}{2}\sum \deg(v)$ $\to$ Bước 3: Với đơn đồ thị $n$ đỉnh, kiểm tra thêm không có đỉnh nào có bậc $\ge n$.

#### Dạng 2: Nhận diện & Xây dựng Chu trình Euler / Đường đi Euler
- **Nhận diện:** Bài toán vẽ hình bằng một nét liền không nhấc bút, lộ trình xe tuần tra qua mọi con đường đúng $1$ lần.
- **Các bước giải:** Bước 1: Kiểm tra đồ thị có liên thông không $\to$ Bước 2: Liệt kê bậc tất cả các đỉnh và đếm số đỉnh bậc lẻ $m$ $\to$ Bước 3: Chốt kết luận: $m = 0 \Rightarrow$ có chu trình Euler; $m = 2 \Rightarrow$ chỉ có đường đi Euler (bắt đầu và kết thúc tại đúng $2$ đỉnh lẻ); $m \ge 4 \Rightarrow$ không có đường đi Euler.

#### Dạng 3: Tìm đường đi ngắn nhất bằng thuật toán Dijkstra
- **Nhận diện:** Đồ thị có trọng số dương (khoảng cách, thời gian, chi phí), tìm tổng trọng số nhỏ nhất từ $A$ đến $Z$.
- **Các bước giải:** Bước 1: Kẻ bảng gồm các cột tương ứng các đỉnh của đồ thị $\to$ Bước 2: Mỗi dòng chọn cố định $1$ đỉnh có nhãn nhỏ nhất, khoanh tròn giá trị cố định và cập nhật các đỉnh kề $\to$ Bước 3: Dừng ngay khi đích $Z$ được cố định và kiểm tra tổng trọng số trên lộ trình truy vết.

#### Dạng 4: Chu trình Hamilton & Bài toán người giao hàng (TSP) quy mô nhỏ
- **Nhận diện:** Đi thăm tất cả $4$–$5$ thành phố đúng $1$ lần rồi quay về xuất phát với tổng chi phí nhỏ nhất.
- **Các bước giải:** Bước 1: Liệt kê có hệ thống các chu trình Hamilton xuất phát từ đỉnh cố định $A$ (bỏ bớt chiều đi ngược đối xứng) $\to$ Bước 2: Tính tổng trọng số từng chu trình rồi chọn giá trị nhỏ nhất.

> **[Ví dụ minh họa]** **Đề bài:** Cho mạng đường hai chiều gồm $5$ nút $A, B, C, D, E$ với các khoảng cách (km): $AB = 3,\; AC = 1,\; BC = 1,\; BD = 4,\; CD = 7,\; BE = 6,\; DE = 1$. Dùng thuật toán Dijkstra tìm đường đi ngắn nhất từ $A$ đến $E$.
> **Phân tích & Lời giải:**
> - **Khởi tạo:** $d(A) = 0$; $d(B) = d(C) = d(D) = d(E) = +\infty$.
> - **Bước 1 (Cố định $A = 0$):** Cập nhật kề $A$: $d(B) = 3\text{ (từ } A\text{)}$; $d(C) = 1\text{ (từ } A\text{)}$.
> - **Bước 2 (Cố định $C = 1$):** Từ $C$, kiểm tra $B$: $1 + 1 = 2 < 3 \Rightarrow$ cập nhật $d(B) = 2\text{ (từ } C\text{)}$; kiểm tra $D$: $1 + 7 = 8 \Rightarrow d(D) = 8\text{ (từ } C\text{)}$.
> - **Bước 3 (Cố định $B = 2$):** Từ $B$, kiểm tra $D$: $2 + 4 = 6 < 8 \Rightarrow$ cập nhật $d(D) = 6\text{ (từ } B\text{)}$; kiểm tra $E$: $2 + 6 = 8 \Rightarrow d(E) = 8\text{ (từ } B\text{)}$.
> - **Bước 4 (Cố định $D = 6$):** Từ $D$, kiểm tra $E$: $6 + 1 = 7 < 8 \Rightarrow$ cập nhật $d(E) = 7\text{ (từ } D\text{)}$.
> - **Bước 5 (Cố định $E = 7$):** Truy vết ngược thu được lộ trình ngắn nhất duy nhất là $A \to C \to B \to D \to E$ với tổng độ dài $1 + 1 + 4 + 1 = 7\text{ km}$.

### 4. Sai lầm cần tránh, Mẹo giải nhanh & Ứng dụng

> **[Bẫy & Sai lầm thường gặp]**
> 1. **Nhầm lẫn Euler với Hamilton:** Nhớ mẹo chữ cái: **E**uler $\leftrightarrow$ **E**dge (Cạnh); **H**amilton $\leftrightarrow$ đi hết các đỉnh!
> 2. **Dừng Dijkstra ngay khi vừa nhìn thấy nhãn đầu tiên của đích $T$:** Ở ví dụ trên, ngay Bước 3 ta đã thấy $d(E) = 8$, nhưng nếu dừng vội sẽ bỏ lỡ đường $A \to C \to B \to D \to E$ dài chỉ $7$! Chỉ được dừng khi $E$ trở thành đỉnh có nhãn **nhỏ nhất chưa cố định**!
> 3. **Quên điều kiện liên thông khi kết luận chu trình Euler:** Hai hình tam giác rời nhau đều có mọi đỉnh bậc $2$ (chẵn) nhưng đồ thị không liên thông nên **không** có chu trình Euler!
> 4. **Quên tính khuyên bằng $2$ bậc trong đa đồ thị:** Một cạnh khuyên có cả hai đầu mút cắm vào cùng đỉnh $v$ nên đóng góp $+2$ vào $\deg(v)$ (để Định lí bắt tay $\sum \deg = 2\lvert E \rvert$ luôn đúng).

> **[Mẹo giải nhanh]**
> - **Phân loại đồ thị Euler trong $3$ giây:** Đếm nhanh số đỉnh bậc lẻ: **$0$ đỉnh lẻ** $\to$ Chu trình Euler; **$2$ đỉnh lẻ** $\to$ Đường đi Euler; **khác $0$ và $2$** $\to$ Không có!
> - **Kiểm tra bài toán vẽ $1$ nét không nhấc bút:** Chính là kiểm tra sự tồn tại của đường đi/chu trình Euler — chỉ vẽ được khi hình liên thông và có không quá $2$ giao điểm bậc lẻ!

> **[Ứng dụng thực tế]** Lí thuyết đồ thị là trái tim của kỷ nguyên số: **Google Maps & Grab** chạy biến thể của thuật toán **Dijkstra / A\*** để dẫn đường tối ưu từng giây; **mạng xã hội** mô hình người dùng là đỉnh và quan hệ kết bạn là cạnh; **mạng Internet (giao thức OSPF)** định tuyến gói tin theo đường đi ngắn nhất; còn **chu trình Euler** ứng dụng trực tiếp trong tối ưu tuyến xe thu gom rác, thiết kế mạch in PCB và lắp ráp trình tự gen DNA!""",
        "exercises": [
            {
                "source_label": "Ví dụ 1 · Chuyên đề 11.2 (Toán 11)",
                "prompt_markdown": "Một đồ thị đơn liên thông gồm $5$ đỉnh có bậc lần lượt là $2, 2, 2, 3, 3$. Hỏi đồ thị có bao nhiêu cạnh và có tồn tại đường đi Euler hay chu trình Euler không?",
                "hint_markdown": "**Bình luận tư duy:** Đếm số đỉnh bậc lẻ là cách nhanh nhất để phân loại đồ thị Euler trong chưa đầy $5$ giây.",
                "solution_markdown": "Tổng bậc các đỉnh là $2 + 2 + 2 + 3 + 3 = 12 \\Rightarrow$ Số cạnh $|E| = \\dfrac{12}{2} = 6$.\nVì đồ thị liên thông và có đúng $2$ đỉnh bậc lẻ nên đồ thị **có đường đi Euler**, nhưng **không có chu trình Euler**.",
            },
            {
                "source_label": "Ví dụ 2 · Vận dụng (Định lí bắt tay & Đồ thị đầy đủ)",
                "prompt_markdown": r"""a) Một giải cờ vua thi đấu vòng tròn một lượt gồm $8$ kì thủ (mỗi cặp kì thủ đấu với nhau đúng $1$ ván). Mô hình hóa giải đấu bằng đồ thị và tính tổng số ván đấu.
b) Có tồn tại hay không một buổi gặp mặt gồm $9$ người mà mỗi người bắt tay với đúng $3$ người khác? Giải thích.""",
                "hint_markdown": r"""**Bình luận tư duy:** Ở câu a dùng công thức số cạnh của đồ thị đầy đủ $K_n$; ở câu b kiểm tra tính chẵn lẻ của tổng bậc các đỉnh theo Định lí bắt tay.""",
                "solution_markdown": r"""- **Câu a:** Coi mỗi kì thủ là $1$ đỉnh và mỗi ván đấu là $1$ cạnh nối $2$ đỉnh. Vì hai kì thủ bất kì đều đấu với nhau đúng $1$ ván, ta thu được đồ thị đầy đủ $K_8$.
  Tổng số ván đấu chính là số cạnh của $K_8$:
  $$\lvert E(K_8) \rvert = \frac{8\cdot(8 - 1)}{2} = 28\text{ (ván)}$$
- **Câu b:** Giả sử tồn tại buổi gặp mặt thỏa mãn. Mô hình hóa mỗi người là $1$ đỉnh và mỗi cái bắt tay là $1$ cạnh, ta có một đồ thị gồm $9$ đỉnh và mọi đỉnh đều có bậc bằng $3$.
  Khi đó tổng bậc tất cả các đỉnh là $9 \cdot 3 = 27$ (là một **số lẻ**), mâu thuẫn với Định lí bắt tay ($\sum \deg(v) = 2\lvert E \rvert$ luôn là số chẵn).
  Vậy **không tồn tại** buổi gặp mặt nào như vậy.""",
            },
            {
                "source_label": "Ví dụ 3 · Vận dụng (Đường đi Euler & Đường đi ngắn nhất)",
                "prompt_markdown": r"""Một khu phố gồm $5$ ngã tư $A, B, C, D, E$ được nối bởi $7$ tuyến đường hai chiều có độ dài (km): $AB = 2,\; BC = 3,\; CD = 2,\; DA = 4,\; AC = 3,\; BE = 5,\; CE = 2$.
a) Một nhân viên giao hàng có thể đi qua tất cả $7$ tuyến đường, mỗi tuyến đúng $1$ lần không? Nếu có, chỉ ra một lộ trình cụ thể.
b) Tìm độ dài đường đi ngắn nhất từ ngã tư $A$ đến ngã tư $E$.""",
                "hint_markdown": r"""**Bình luận tư duy:** Liệt kê bậc từng đỉnh để kiểm tra điều kiện Euler (chú ý tổng bậc phải bằng $2 \cdot 7 = 14$); ở câu b chạy Dijkstra từ đỉnh $A$.""",
                "solution_markdown": r"""- **Câu a (Kiểm tra Euler):** Bậc các đỉnh lần lượt là: $\deg(A) = 3$ ($B, C, D$); $\deg(B) = 3$ ($A, C, E$); $\deg(C) = 4$ ($A, B, D, E$); $\deg(D) = 2$ ($A, C$); $\deg(E) = 2$ ($B, C$).
  *(Kiểm tra Định lí bắt tay: $3 + 3 + 4 + 2 + 2 = 14 = 2 \cdot 7$, chính xác!)*
  Vì đồ thị liên thông và có **đúng $2$ đỉnh bậc lẻ** ($A$ và $B$) nên **không có chu trình Euler**, nhưng **có đường đi Euler** xuất phát tại $A$ và kết thúc tại $B$ (hoặc ngược lại). Một lộ trình đi qua đúng $7$ tuyến đường:
  $$A \to D \to C \to E \to B \to C \to A \to B$$
- **Câu b (Dijkstra từ $A$ đến $E$):**
  - Cố định $A(0)$: $d(B) = 2\text{ (từ } A\text{)}$, $d(C) = 3\text{ (từ } A\text{)}$, $d(D) = 4\text{ (từ } A\text{)}$.
  - Cố định $B(2)$: $d(C) = \min(3,\; 2+3) = 3$; $d(E) = 2 + 5 = 7\text{ (từ } B\text{)}$.
  - Cố định $C(3)$: $d(E) = \min(7,\; 3 + 2) = 5\text{ (từ } C\text{)}$; $d(D) = \min(4,\; 3+2) = 4$.
  - Cố định $D(4)$: không cải thiện được $d(E) = 5$.
  - Cố định $E(5)$: lộ trình ngắn nhất là $A \to C \to E$ có độ dài $3 + 2 = 5\text{ km}$.""",
            },
        ],
        "quiz": [
            _mc(
                "Một đồ thị vô hướng có $7$ cạnh thì tổng bậc tất cả các đỉnh bằng:",
                ["$7$", "$14$", "$21$", "$28$"],
                1,
                "Theo định lí bắt tay: $\\sum \\deg(v) = 2|E| = 2\\cdot 7 = 14$.",
            ),
            _mc(
                "Đồ thị liên thông có bậc các đỉnh là $2, 4, 2, 4, 2$ thì:",
                ["Có chu trình Euler", "Chỉ có đường đi Euler", "Không có đường đi Euler", "Vô hướng không liên thông"],
                0,
                "Mọi đỉnh đều có bậc chẵn nên đồ thị có chu trình Euler.",
            ),
            _mc(
                "Dãy bậc nào sau đây KHÔNG thể là bậc các đỉnh của một đồ thị?",
                ["$2, 2, 2, 2$", "$1, 2, 2, 3$", "$1, 1, 2, 3$", "$3, 3, 3, 3$"],
                2,
                "Tổng bậc $1 + 1 + 2 + 3 = 7$ là số lẻ, vô lí vì tổng bậc luôn chẵn.",
            ),
            _mc(
                "Số cạnh của đồ thị đầy đủ $K_5$ là:",
                ["$5$", "$10$", "$20$", "$25$"],
                1,
                "Số cạnh của $K_5$ là $\\dfrac{5\\cdot 4}{2} = 10$.",
            ),
            _tf(
                "Cho đồ thị đầy đủ $K_6$ gồm $6$ đỉnh. Xét các khẳng định sau:",
                [
                    "Mỗi đỉnh của $K_6$ có bậc bằng $5$.",
                    "Tổng bậc của tất cả các đỉnh bằng $30$.",
                    "Số cạnh của $K_6$ bằng $15$.",
                    "Đồ thị $K_6$ có chu trình Euler.",
                ],
                [True, True, True, False],
                "a) Đúng ($n - 1 = 5$). b) Đúng ($6\\cdot 5 = 30$). c) Đúng ($\\frac{6\\cdot 5}{2} = 15$). d) Sai (mọi đỉnh bậc $5$ lẻ).",
            ),
            _sa(
                "Tính số cạnh của đồ thị đầy đủ $K_6$.",
                ["15"],
                15,
                "$|E| = \\dfrac{6\\cdot(6 - 1)}{2} = 15$.",
            ),
            _sa(
                "Một mạng giao thông có $4$ nút $A, B, C, D$ với các tuyến hai chiều: $AB = 4$, $AC = 2$, $CB = 1$, $BD = 3$, $CD = 5$ (km). Tính độ dài đường đi ngắn nhất từ $A$ đến $D$ (km).",
                ["6"],
                6,
                "Lộ trình ngắn nhất $A \\to C \\to B \\to D$ có tổng $2 + 1 + 3 = 6$ km.",
                unit="km",
            ),
        ],
    },

    # =========================================================================
    # CHUYÊN ĐỀ LỰA CHỌN 11.3: MỘT SỐ YẾU TỐ VẼ KĨ THUẬT
    # =========================================================================
    {
        "id": "math-11-lc3-ve-ki-thuat",
        "subject_id": "math",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chuyên đề lựa chọn 11.3: Một số yếu tố vẽ kĩ thuật",
        "title": "Một số yếu tố vẽ kĩ thuật (Hình chiếu vuông góc & Trục đo)",
        "summary": "Phương pháp chiếu góc thứ nhất, quy ước nét vẽ và hình chiếu trục đo vuông góc đều, xiên góc cân.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 112,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Sau khi học xong chuyên đề lựa chọn này, em sẽ nắm vững ngôn ngữ bản vẽ chuẩn quốc tế dùng trong cơ khí, kiến trúc và thiết kế 3D:
> - Đọc hiểu, phân tích và dựng chính xác **ba hình chiếu vuông góc** (hình chiếu đứng, hình chiếu bằng, hình chiếu cạnh) theo phương pháp chiếu góc thứ nhất và đúng quy chuẩn nét vẽ TCVN/ISO.
> - Phân biệt rõ góc trục đo, hệ số biến dạng và cách vẽ **hình chiếu trục đo vuông góc đều** với **hình chiếu trục đo xiên góc cân**.
> - Kết hợp bản vẽ kĩ thuật với kiến thức hình học không gian để tái dựng hình khối 3D và tính chính xác diện tích, thể tích vật thể thực.

![Sơ đồ trực quan: Ba hình chiếu vuông góc theo phương pháp chiếu góc thứ nhất và hệ trục hình chiếu trục đo](/diagrams/math/math-11-lc3-ve-ki-thuat.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** **Tại sao kĩ thuật cần song song cả Hình chiếu vuông góc lẫn Hình chiếu trục đo?**
> - **Ba hình chiếu vuông góc (Đứng – Bằng – Cạnh)** là kết quả của phép chiếu vuông góc lên $3$ mặt phẳng đôi một vuông góc rồi mở phẳng ra cùng một trang giấy: nó **bảo toàn kích thước thật** để kĩ sư chế tạo chính xác đến từng milimét, nhưng đòi hỏi người đọc biết ghép $3$ góc nhìn lại trong đầu.
> - **Hình chiếu trục đo** chiếu song song vật thể cùng hệ trục $Oxyz$ lên một mặt phẳng duy nhất — tạo ra **hình khối 3D trực quan** chỉ trong một góc nhìn, giúp người xem hiểu ngay hình dáng tổng thể của chi tiết!

#### 2.1. Quy tắc gióng kích thước & Thông số hình chiếu trục đo

Quy tắc liên hệ ba kích thước bao (Dài $L$, Rộng $W$, Cao $H$) giữa ba hình chiếu vuông góc:
$$L_{\text{đứng}} = L_{\text{bằng}}, \qquad H_{\text{đứng}} = H_{\text{cạnh}}, \qquad W_{\text{bằng}} = W_{\text{cạnh}}$$

Thông số chuẩn của hình chiếu trục đo vuông góc đều:
$$\widehat{X'O'Y'} = \widehat{Y'O'Z'} = \widehat{Z'O'X'} = 120^\circ, \qquad p = q = r = 1$$

Thông số chuẩn của hình chiếu trục đo xiên góc cân:
$$\widehat{X'O'Z'} = 90^\circ, \quad \widehat{X'O'Y'} = \widehat{Y'O'Z'} = 135^\circ, \qquad p = r = 1, \quad q = 0{,}5$$

#### 2.2. Bảng chuẩn $3$ Hình chiếu vuông góc, Quy ước nét vẽ & So sánh Trục đo

| Loại hình chiếu (Góc thứ nhất) | Hướng chiếu | Vị trí trên bản vẽ trải phẳng | Hai kích thước thể hiện |
| :--- | :--- | :--- | :--- |
| **Hình chiếu đứng** | Từ **trước** ra sau | Ở góc trên bên trái (làm chuẩn trung tâm) | Chiều **dài** ($L$) và chiều **cao** ($H$) |
| **Hình chiếu bằng** | Từ **trên** xuống dưới | Nằm ngay **bên dưới** hình chiếu đứng (cùng cột thẳng đứng) | Chiều **dài** ($L$) và chiều **rộng** ($W$) |
| **Hình chiếu cạnh** | Từ **trái** sang phải | Nằm ngay **bên phải** hình chiếu đứng (cùng hàng ngang) | Chiều **rộng** ($W$) và chiều **cao** ($H$) |

| Tiêu chí so sánh | Hình chiếu trục đo **vuông góc đều** | Hình chiếu trục đo **xiên góc cân** |
| :--- | :--- | :--- |
| Góc giữa các trục $O'X', O'Y', O'Z'$ | Ba góc bằng nhau đều bằng **$120^\circ$** | $\widehat{X'O'Z'} = 90^\circ$; hai góc còn lại đều bằng **$135^\circ$** |
| Hệ số biến dạng quy ước ($p, q, r$) | $p = q = r = 1$ (giữ nguyên tỉ lệ cả $3$ chiều; thực tế lí thuyết là $0{,}82$) | $p = r = 1$ (mặt $x'O'z'$ nguyên vẹn); **$q = 0{,}5$** (giảm một nửa theo $O'Y'$) |
| Hình chiếu của đường tròn trên mặt tọa độ | Mọi đường tròn trên $3$ mặt tọa độ đều thành **hình elip** | Đường tròn song song mặt phẳng $xOz$ giữ nguyên là **đường tròn thật**! |
| Ưu điểm & Trường hợp ưu tiên | Cân đối cả $3$ mặt, đẹp mắt cho khối lập phương, hình hộp, lăng trụ | Cực kì tiện lợi cho chi tiết có **mặt trụ, bánh răng, lỗ tròn** ở mặt chính diện |

> **[Công thức trọng tâm]** **Bốn loại nét vẽ kĩ thuật chuẩn (TCVN / ISO) tuyệt đối không được nhầm:**
> - **Nét liền đậm:** Đường bao thấy, cạnh thấy của vật thể.
> - **Nét đứt mảnh:** Đường bao khuất, cạnh khuất (rãnh, lỗ khoan bị che phía sau).
> - **Nét gạch chấm mảnh:** Đường tâm đường tròn, trục đối xứng của hình trụ/nón/cầu.
> - **Nét liền mảnh:** Đường gióng kích thước, đường kích thước và đường gạch mặt cắt.

### 3. Phân dạng toán & Phương pháp giải chi tiết

#### Dạng 1: Đọc bản vẽ $3$ hình chiếu vuông góc để nhận diện khối hình học 3D
- **Nhận diện:** Cho sẵn $2$ hoặc $3$ hình chiếu (chữ nhật, tam giác, hình tròn kèm nét đứt/đường tâm), xác định hình khối tương ứng.
- **Các bước giải:** Bước 1: So khớp các khối cơ bản quen thuộc (Hình cầu: $3$ hình tròn bằng nhau; Hình trụ thẳng đứng: Đứng & Cạnh là hình chữ nhật, Bằng là hình tròn; Hình nón thẳng đứng: Đứng & Cạnh là tam giác cân, Bằng là hình tròn có tâm) $\to$ Bước 2: Đọc các đường nét liền bên trong (bậc lồi/rãnh thấy) và nét đứt mảnh (lỗ khoét/rãnh khuất) để hình dung chính xác phần bị cắt gọt.

#### Dạng 2: Vẽ ba hình chiếu vuông góc theo phương pháp chiếu góc thứ nhất
- **Nhận diện:** Cho hình trục đo 3D có ghi kích thước, yêu cầu vẽ $3$ hình chiếu vuông góc.
- **Các bước giải:** Bước 1: Chọn hướng chiếu đứng sao cho thể hiện rõ nhất hình dáng đặc trưng và ít nét khuất nhất $\to$ Bước 2: Dựng khung chữ nhật bao $L \times H$ (Đứng), gióng thẳng xuống $L \times W$ (Bằng) và gióng ngang sang phải $W \times H$ (Cạnh) $\to$ Bước 3: Điền các chi tiết rãnh/lỗ, tô đậm nét thấy, chấm nét đứt khuất và vẽ nét gạch chấm trục đối xứng.

#### Dạng 3: Dựng hình chiếu trục đo vuông góc đều & xiên góc cân
- **Nhận diện:** Cho kích thước $(L, W, H)$ hoặc $3$ hình chiếu, dựng hình chiếu trục đo.
- **Các bước giải:** Bước 1: Chọn hệ trục $O'X'Y'Z'$ đúng góc ($120^\circ$ hay $90^\circ\text{–}135^\circ$) $\to$ Bước 2: Quy đổi kích thước vẽ theo $p, q, r$ (đặc biệt nhớ **chia đôi** kích thước theo $O'Y'$ trong xiên góc cân!) $\to$ Bước 3: Dựng mặt cơ sở trước rồi kéo song song các cạnh theo trục thứ ba, sau đó xóa nét phụ và khoét các rãnh/lỗ.

#### Dạng 4: Tính diện tích hình chiếu & Thể tích vật thể từ bản vẽ kĩ thuật
- **Nhận diện:** Đọc kích thước từ bản vẽ $3$ hình chiếu để tính diện tích một hình chiếu hoặc thể tích khối vật liệu (có khoan lỗ/cắt rãnh).
- **Các bước giải:** Bước 1: Rút đúng bộ $3$ kích thước $(L, W, H)$ và bán kính/chiều sâu phần rãnh, lỗ từ các hình chiếu $\to$ Bước 2: Áp dụng chiến lược **cộng – trừ khối cơ bản** ($V = V_{\text{bao}} - V_{\text{rãnh/lỗ}}$) và chú ý đổi đơn vị ($\text{mm}^3 \leftrightarrow \text{cm}^3$).

> **[Ví dụ minh họa]** **Đề bài:** Một chi tiết khối hộp có hình chiếu đứng là hình chữ nhật $80\text{ mm} \times 50\text{ mm}$ bị khoét chính giữa mặt trên một rãnh chữ nhật rộng $30\text{ mm}$, sâu $20\text{ mm}$ chạy xuyên suốt chiều dày vật thể; hình chiếu bằng là hình chữ nhật $80\text{ mm} \times 40\text{ mm}$ có hai nét liền chạy dọc tại $x = 25\text{ mm}$ và $x = 55\text{ mm}$. Mô tả hình chiếu cạnh và tính thể tích chi tiết.
> **Phân tích & Lời giải:**
> - **Bước 1 (Đọc kích thước bao):** Từ hình chiếu đứng và bằng suy ra chi tiết có chiều dài $L = 80\text{ mm}$, chiều rộng $W = 40\text{ mm}$, chiều cao $H = 50\text{ mm}$; rãnh khoét có kích thước $30 \times 40 \times 20\text{ mm}$.
> - **Bước 2 (Mô tả hình chiếu cạnh):** Nhìn từ trái sang, khung ngoài là hình chữ nhật rộng $40\text{ mm}$, cao $50\text{ mm}$ (nét liền đậm). Đáy rãnh nằm cách mép trên $20\text{ mm}$ bị thành bên che khuất, nên được biểu diễn bằng $1$ **nét đứt mảnh nằm ngang** chạy suốt chiều rộng $40\text{ mm}$ ở độ cao $30\text{ mm}$.
> - **Bước 3 (Tính thể tích):** $V = V_{\text{hộp}} - V_{\text{rãnh}} = 80\cdot 40\cdot 50 - 30\cdot 40\cdot 20 = 160\,000 - 24\,000 = 136\,000\text{ mm}^3 = 136\text{ cm}^3$.

### 4. Sai lầm cần tránh, Mẹo giải nhanh & Ứng dụng

> **[Bẫy & Sai lầm thường gặp]**
> 1. **Đặt sai vị trí $3$ hình chiếu theo phương pháp chiếu góc thứ nhất:** Hình chiếu bằng luôn ở **dưới** hình chiếu đứng, và hình chiếu cạnh luôn ở **bên phải** hình chiếu đứng (nhầm sang chiếu góc thứ ba của chuẩn Mỹ sẽ bị đảo ngược vị trí!).
> 2. **Quên chia đôi kích thước dọc trục $O'Y'$ trong hình chiếu trục đo xiên góc cân:** Hệ số biến dạng $q = 0{,}5$, nên chiều rộng $40\text{ mm}$ chỉ được vẽ dài **$20\text{ mm}$** trên trục $O'Y'$!
> 3. **Vẽ cạnh khuất bằng nét liền hoặc bỏ sót nét đứt:** Rãnh chìm hoặc lỗ khoan xuyên qua khối bị mặt ngoài che khuất bắt buộc phải thể hiện bằng **nét đứt mảnh** trên các hình chiếu liên quan.
> 4. **Cho rằng hình chiếu trục đo vuông góc đều biến đường tròn thành đường tròn:** Đường tròn nằm trên các mặt phẳng tọa độ khi chiếu trục đo vuông góc đều luôn biến thành **hình elip** (chỉ hình chiếu của mặt cầu mới là đường tròn!).

> **[Mẹo giải nhanh]**
> - **Câu thần chú định vị $3$ hình chiếu góc thứ nhất:** *"Đứng trên trái – Bằng thẳng dưới – Cạnh sang phải; Đứng với Bằng chung Dài, Đứng với Cạnh chung Cao, Bằng với Cạnh chung Rộng!"*
> - **Nhẩm nhanh hai loại trục đo:** *"Vuông góc đều: đều $120^\circ$, đều bằng $1$ ($p=q=r=1$)"*; *"Xiên góc cân: mặt trước vuông $90^\circ$ giữ nguyên $1$, chiều sâu nghiêng $135^\circ$ giảm nửa ($q = 0{,}5$)"*.

> **[Ứng dụng thực tế]** Vẽ kĩ thuật là ngôn ngữ giao tiếp chung toàn cầu của các kĩ sư: bản vẽ $3$ hình chiếu và trục đo là đầu ra tiêu chuẩn của các phần mềm thiết kế **AutoCAD, SolidWorks, Fusion 360** dùng để gia công chi tiết máy CNC, in 3D, thiết kế hồ sơ kiến trúc nhà ở – cầu đường và chế tạo linh kiện hàng không vũ trụ.""",
        "exercises": [
            {
                "source_label": "Ví dụ 1 · Chuyên đề 11.3 (Toán 11)",
                "prompt_markdown": "Một hình trụ đứng bán kính đáy $R = 3\\text{ cm}$, chiều cao $h = 8\\text{ cm}$ có trục thẳng đứng song song với mặt phẳng hình chiếu đứng. Mô tả ba hình chiếu vuông góc của nó.",
                "hint_markdown": "**Bình luận tư duy:** Hình trụ có tính đối xứng xoay quanh trục thẳng đứng nên hình chiếu đứng và hình chiếu cạnh hoàn toàn giống nhau.",
                "solution_markdown": "- Hình chiếu đứng và hình chiếu cạnh đều là hình chữ nhật kích thước $6\\text{ cm} \\times 8\\text{ cm}$.\n- Hình chiếu bằng là hình tròn đường kính $6\\text{ cm}$.",
            },
            {
                "source_label": "Ví dụ 2 · Vận dụng (So sánh kích thước vẽ trên hai loại trục đo)",
                "prompt_markdown": r"""Một khối hộp chữ nhật có kích thước thực: dài $a = 60\text{ mm}$ (dọc trục $Ox$), rộng $b = 40\text{ mm}$ (dọc trục $Oy$), cao $c = 30\text{ mm}$ (dọc trục $Oz$). Xác định góc giữa các trục và độ dài các cạnh vẽ tương ứng $a', b', c'$ khi biểu diễn khối hộp bằng: a) Hình chiếu trục đo vuông góc đều; b) Hình chiếu trục đo xiên góc cân.""",
                "hint_markdown": r"""**Bình luận tư duy:** Nhân đúng từng kích thước thực $a, b, c$ với ba hệ số biến dạng tương ứng $p, q, r$ của mỗi loại hình chiếu trục đo.""",
                "solution_markdown": r"""- **a) Hình chiếu trục đo vuông góc đều:**
  - Góc trục đo: $\widehat{X'O'Y'} = \widehat{Y'O'Z'} = \widehat{Z'O'X'} = 120^\circ$.
  - Hệ số biến dạng quy ước: $p = q = r = 1$.
  - Kích thước vẽ trên bản vẽ: $a' = p\cdot a = 60\text{ mm}$; $b' = q\cdot b = 40\text{ mm}$; $c' = r\cdot c = 30\text{ mm}$.
- **b) Hình chiếu trục đo xiên góc cân:**
  - Góc trục đo: $\widehat{X'O'Z'} = 90^\circ$; $\widehat{X'O'Y'} = \widehat{Y'O'Z'} = 135^\circ$.
  - Hệ số biến dạng: $p = r = 1$ và $q = 0{,}5$.
  - Kích thước vẽ trên bản vẽ: $a' = 1\cdot 60 = 60\text{ mm}$; $b' = 0{,}5\cdot 40 = 20\text{ mm}$; $c' = 1\cdot 30 = 30\text{ mm}$.""",
            },
            {
                "source_label": "Ví dụ 3 · Thực tế (Đọc bản vẽ & Thể tích chi tiết khoan lỗ trụ)",
                "prompt_markdown": r"""Một khối thép hình hộp chữ nhật kích thước dài $10\text{ cm}$, rộng $6\text{ cm}$, cao $4\text{ cm}$ được khoan một lỗ trụ tròn xuyên thẳng đứng qua chính giữa từ mặt trên xuống mặt dưới, đường kính lỗ là $d = 4\text{ cm}$.
a) Mô tả ba hình chiếu vuông góc của chi tiết (chỉ rõ các loại nét vẽ).
b) Tính thể tích phần thép còn lại (làm tròn đến hàng phần mười của $\text{cm}^3$, lấy $\pi \approx 3{,}14$).""",
                "hint_markdown": r"""**Bình luận tư duy:** Khi nhìn từ trên xuống (hình chiếu bằng), lỗ tròn nhìn thấy rõ bằng nét liền đậm; khi nhìn từ trước và từ trái (đứng & cạnh), thành lỗ trụ nằm bên trong khối thép nên phải biểu diễn bằng nét đứt mảnh.""",
                "solution_markdown": r"""- **Câu a (Mô tả ba hình chiếu vuông góc):**
  - *Hình chiếu bằng:* Hình chữ nhật $10\text{ cm} \times 6\text{ cm}$ (nét liền đậm), chính giữa có đường tròn đường kính $4\text{ cm}$ (nét liền đậm) kèm hai đường tâm vuông góc nhau (nét gạch chấm mảnh).
  - *Hình chiếu đứng:* Hình chữ nhật $10\text{ cm} \times 4\text{ cm}$ (nét liền đậm), chính giữa có trục đối xứng thẳng đứng (nét gạch chấm mảnh) và hai đường thẳng đứng song song cách trục $2\text{ cm}$ về hai phía biểu diễn bằng **nét đứt mảnh** (đường sinh khuất của lỗ trụ).
  - *Hình chiếu cạnh:* Hình chữ nhật $6\text{ cm} \times 4\text{ cm}$ (nét liền đậm), chính giữa có trục đối xứng (nét gạch chấm mảnh) và hai đường **nét đứt mảnh** thẳng đứng cách nhau $4\text{ cm}$.
- **Câu b (Tính thể tích phần thép còn lại):**
  - Thể tích khối hộp nguyên vẹn: $V_{\text{hộp}} = 10 \cdot 6 \cdot 4 = 240\text{ (cm}^3\text{)}$.
  - Bán kính lỗ trụ: $R = \dfrac{4}{2} = 2\text{ cm}$; chiều cao $h = 4\text{ cm} \Rightarrow V_{\text{lỗ}} = \pi R^2 h \approx 3{,}14 \cdot 2^2 \cdot 4 = 50{,}24\text{ (cm}^3\text{)}$.
  - Thể tích thép còn lại: $V_{\text{thép}} = 240 - 50{,}24 = 189{,}76 \approx 189{,}8\text{ (cm}^3\text{)}$.
- **Kết luận:** Thể tích phần thép còn lại khoảng $189{,}8\text{ cm}^3$.""",
            },
        ],
        "quiz": [
            _mc(
                "Trong phương pháp chiếu góc thứ nhất, hình chiếu cạnh đặt ở đâu so với hình chiếu đứng?",
                ["Bên trái", "Bên phải", "Phía trên", "Phía dưới"],
                1,
                "Hình chiếu cạnh đặt bên phải hình chiếu đứng (hình chiếu bằng đặt bên dưới).",
            ),
            _mc(
                "Cạnh khuất của vật thể trên bản vẽ kĩ thuật được biểu diễn bằng:",
                ["Nét liền đậm", "Nét liền mảnh", "Nét đứt mảnh", "Nét gạch chấm"],
                2,
                "Cạnh khuất biểu diễn bằng nét đứt mảnh.",
            ),
            _mc(
                "Hệ số biến dạng theo trục $O'Y'$ trong hình chiếu trục đo xiên góc cân là:",
                ["$1$", "$0{,}5$", "$0{,}82$", "$2$"],
                1,
                "Trong hình chiếu trục đo xiên góc cân: $p = r = 1$ và $q = 0{,}5$.",
            ),
            _mc(
                "Vật thể nào có cả ba hình chiếu đứng, bằng, cạnh đều là hình tròn bằng nhau?",
                ["Hình trụ", "Hình nón", "Hình cầu", "Hình lập phương"],
                2,
                "Hình cầu có mọi hình chiếu vuông góc đều là hình tròn bằng nhau.",
            ),
            _tf(
                "Xét hình chiếu trục đo vuông góc đều của một hình lập phương cạnh $40\\text{ mm}$. Xét các khẳng định sau:",
                [
                    "Góc giữa các trục tọa độ hình chiếu đều bằng $120^\\circ$.",
                    "Ba hệ số biến dạng quy ước thỏa mãn $p = q = r = 1$.",
                    "Độ dài mỗi cạnh hình lập phương vẽ trên hình chiếu trục đo bằng $40\\text{ mm}$.",
                    "Hình chiếu của một đường tròn nằm trên mặt phẳng tọa độ là một đường tròn.",
                ],
                [True, True, True, False],
                "a) Đúng. b) Đúng. c) Đúng. d) Sai (hình chiếu trục đo của đường tròn nằm trên mặt phẳng tọa độ là hình elip).",
            ),
            _sa(
                "Một hình hộp chữ nhật có kích thước dài $60\\text{ mm}$, rộng $40\\text{ mm}$ (dọc trục $OY$), cao $30\\text{ mm}$. Khi vẽ hình chiếu trục đo xiên góc cân, chiều rộng dọc trục $O'Y'$ được vẽ bằng bao nhiêu mm?",
                ["20"],
                20,
                "$40 \\times 0{,}5 = 20\\text{ mm}$.",
                unit="mm",
            ),
            _sa(
                "Hình chiếu đứng và hình chiếu cạnh của một khối nón đều có trục thẳng đứng là tam giác cân đáy $10\\text{ cm}$, cao $12\\text{ cm}$. Tính diện tích hình chiếu bằng của khối nón đó (làm tròn đến hàng phần mười của $\\text{cm}^2$, lấy $\\pi \\approx 3{,}14$).",
                ["78,5", "78.5"],
                78.5,
                "Hình chiếu bằng là hình tròn bán kính $R = 5\\text{ cm} \\Rightarrow S = \\pi R^2 \\approx 3{,}14 \\cdot 25 = 78{,}5\\text{ cm}^2$.",
                unit="cm²",
            ),
        ],
    },
]
