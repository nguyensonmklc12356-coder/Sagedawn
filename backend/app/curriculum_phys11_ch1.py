# -*- coding: utf-8 -*-
"""Vật lí 11 — Chương I: Dao động (chuẩn GDPT 2018, biên soạn gốc Sagedawn)."""

PHYS_11_CH1 = [
    # ------------------------------------------------------------------
    # BÀI 1: DAO ĐỘNG ĐIỀU HOÀ
    # ------------------------------------------------------------------
    {
        "id": "phys-11-kntt-bai-01",
        "subject_id": "physics",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương I: Dao động",
        "title": "Dao động điều hoà",
        "summary": "Khái niệm dao động cơ và dao động tuần hoàn, phương trình và đồ thị hình sin của dao động điều hoà, mối liên hệ giữa dao động điều hoà và chuyển động tròn đều.",
        "sim_type": "spring_pendulum",
        "sim_config": {
            "focusTopic": "intro_shm",
            "apparatus": "horizontal",
            "viewFocus": "model2d",
            "k": 40,
            "m": 0.4,
            "amplitude": 0.1,
            "phi0Deg": 90,
            "damping": False,
            "speed": 1,
        },
        "sort_order": 1,
        "theory_markdown": r"""### I. Mục tiêu bài học (Chuẩn GDPT 2018)

- Phân biệt được dao động cơ, dao động tuần hoàn và dao động điều hoà qua quan sát chuyển động thực tế và đồ thị li độ – thời gian.
- Phát biểu được định nghĩa và viết được phương trình dao động điều hoà $x = A\cos(\omega t + \varphi)$, giải thích ý nghĩa vật lí của các đại lượng $x, A, \omega, \varphi$.
- Vận dụng được mối liên hệ giữa dao động điều hoà và chuyển động tròn đều (phương pháp đường tròn pha) để xác định trạng thái dao động của vật.
- Thực hiện mô phỏng trên Lab 2D/3D để khảo sát ảnh hưởng của biên độ, độ cứng lò xo và pha ban đầu tới dạng đồ thị hình sin.

---

### 1. Dao động cơ và dao động tuần hoàn

Trong tự nhiên và kĩ thuật, rất nhiều vật chuyển động qua lại lặp đi lặp lại quanh một vị trí xác định (gọi là **vị trí cân bằng** $O$): pít-tông trong xi-lanh động cơ, con lắc đồng hồ, đầu kim máy khâu hay phao đo sóng trên mặt nước.

- **Dao động cơ** là chuyển động qua lại có giới hạn trong không gian quanh một vị trí cân bằng xác định.
- **Dao động tuần hoàn** là dao động cơ mà sau những khoảng thời gian bằng nhau (gọi là **chu kì** $T$), vật trở lại vị trí cũ theo hướng cũ (trạng thái dao động lặp lại như cũ).

![Sơ đồ dao động điều hoà và con lắc](/uploads/phys_diag/bai1_dao_dong.svg)

---

### 2. Dao động điều hoà và phương trình li độ

Dao động tuần hoàn đơn giản nhất là **dao động điều hoà**, trong đó đồ thị biểu diễn li độ $x$ theo thời gian $t$ là một đường hình sin (hoặc côsin).

**Phương trình li độ của dao động điều hoà**

$$x = A\cos(\omega t + \varphi)$$

Trong đó:

| Kí hiệu | Tên gọi | Đơn vị chuẩn (SI) | Ý nghĩa vật lí |
| :---: | :--- | :---: | :--- |
| $x$ | Li độ | $\text{m}$ (hoặc $\text{cm}$) | Độ lệch của vật so với vị trí cân bằng $O$ tại thời điểm $t$ |
| $A$ | Biên độ | $\text{m}$ (hoặc $\text{cm}$) | Độ lớn li độ cực đại ($A > 0$); quỹ đạo dài $L = 2A$ |
| $\omega$ | Tần số góc | $\text{rad/s}$ | Tốc độ biến thiên góc pha ($\omega > 0$) |
| $\omega t + \varphi$ | Pha dao động | $\text{rad}$ | Xác định hoàn toàn trạng thái (vị trí và chiều chuyển động) lúc $t$ |
| $\varphi$ | Pha ban đầu | $\text{rad}$ | Xác định trạng thái của vật tại gốc thời gian $t = 0$ ($-\pi \le \varphi \le \pi$) |

> 💡 **Lưu ý giải toán:** Biên độ $A$ và tần số góc $\omega$ luôn dương. Nếu đề cho dạng $x = -A\cos(\omega t + \alpha)$ hoặc $x = A\sin(\omega t + \alpha)$, cần đổi về dạng chuẩn: $-\cos\alpha = \cos(\alpha \pm \pi)$ và $\sin\alpha = \cos(\alpha - \pi/2)$.

---

### 3. Mối liên hệ với chuyển động tròn đều

Xét một chất điểm $M$ chuyển động tròn đều ngược chiều kim đồng hồ trên đường tròn tâm $O$, bán kính $R = A$, tốc độ góc $\omega$. Tại $t = 0$, bán kính $OM$ hợp với chiều dương trục $Ox$ một góc $\varphi$. Tại thời điểm $t$, góc này là $\Phi = \omega t + \varphi$, và hình chiếu $P$ của $M$ trên trục $Ox$ có toạ độ:

**Toạ độ hình chiếu của chuyển động tròn đều**

$$x_P = R\cos(\omega t + \varphi) = A\cos(\omega t + \varphi)$$

Như vậy, **dao động điều hoà là hình chiếu của một chuyển động tròn đều lên một trục nằm trong mặt phẳng quỹ đạo**.

- Khi $M$ ở **nửa trên** đường tròn ($0 < \Phi < \pi$), hình chiếu $P$ chuyển động theo **chiều âm** ($v < 0$).
- Khi $M$ ở **nửa dưới** đường tròn ($-\pi < \Phi < 0$), hình chiếu $P$ chuyển động theo **chiều dương** ($v > 0$).

> 🔬 **Thực tế & Thực hành Lab Sagedawn:** Mở tab mô phỏng Con lắc lò xo (chế độ *Mô hình 2D* hoặc *Đường tròn pha*), đổi `phi0Deg` từ $0^\circ$ sang $90^\circ$ và $-90^\circ$ để thấy đồ thị $x(t)$ dịch pha ngang đồng bộ với điểm quay trên đường tròn.

> ✅ **Ghi nhớ cốt lõi:** Quỹ đạo dao động điều hoà là đoạn thẳng dài $L = 2A$; trong mỗi chu kì $T$, vật đi được quãng đường đúng bằng $4A$.
""",
        "exercises": [
            {
                "source_label": "Cơ bản · Đọc thông số phương trình dao động",
                "prompt_markdown": "Đầu kim của một máy khâu công nghiệp dao động điều hoà theo phương thẳng đứng với phương trình $x = 6\\cos\\left(5\\pi t - \\frac{\\pi}{3}\\right)\\text{ (cm)}$ (với $t$ tính bằng giây). Hãy xác định:\n1. Biên độ $A$, chiều dài quỹ đạo $L$, tần số góc $\\omega$ và pha ban đầu $\\varphi$.\n2. Li độ của đầu kim tại thời điểm $t = 0$.",
                "hint_markdown": "So sánh trực tiếp với dạng chuẩn $x = A\\cos(\\omega t + \\varphi)$ và thay $t = 0$ để tìm $x_0$.",
                "solution_markdown": "1. So sánh với phương trình chuẩn $x = A\\cos(\\omega t + \\varphi)$, ta đọc được:\n- Biên độ: $A = 6\\text{ cm}$.\n- Chiều dài quỹ đạo: $L = 2A = 12\\text{ cm}$.\n- Tần số góc: $\\omega = 5\\pi\\text{ rad/s}$.\n- Pha ban đầu: $\\varphi = -\\frac{\\pi}{3}\\text{ rad}$.\n\n2. Tại thời điểm $t = 0$:\n$$x_0 = 6\\cos\\left(-\\frac{\\pi}{3}\\right) = 6 \\cdot \\frac{1}{2} = +3\\text{ cm}.$$",
                "lab_params": {
                    "apparatus": "horizontal",
                    "viewFocus": "model2d",
                    "k": 49.35,
                    "m": 0.2,
                    "amplitude": 0.06,
                    "phi0Deg": -60,
                    "damping": False,
                    "speed": 1,
                },
            },
            {
                "source_label": "Cơ bản · Hình chiếu chuyển động tròn đều",
                "prompt_markdown": "Một chất điểm $M$ chuyển động tròn đều ngược chiều kim đồng hồ trên đường tròn bán kính $R = 8\\text{ cm}$ với tốc độ góc $\\omega = 4\\pi\\text{ rad/s}$. Lúc $t = 0$, bán kính $OM$ hợp với chiều dương trục $Ox$ một góc $+60^\\circ$.\n1. Viết phương trình dao động điều hoà của hình chiếu $P$ lên trục $Ox$.\n2. Tính li độ của $P$ tại thời điểm $t = 0{,}25\\text{ s}$.",
                "hint_markdown": "Đổi $60^\\circ = \\frac{\\pi}{3}\\text{ rad}$, biên độ $A = R$, rồi thay $t = 0{,}25\\text{ s}$ vào phương trình.",
                "solution_markdown": "1. Hình chiếu $P$ dao động điều hoà với $A = R = 8\\text{ cm}$, $\\omega = 4\\pi\\text{ rad/s}$ và $\\varphi = +60^\\circ = +\\frac{\\pi}{3}\\text{ rad}$:\n$$x = 8\\cos\\left(4\\pi t + \\frac{\\pi}{3}\\right)\\text{ (cm)}.$$\n\n2. Tại $t = 0{,}25\\text{ s}$, pha dao động là:\n$$\\Phi = 4\\pi \\cdot 0{,}25 + \\frac{\\pi}{3} = \\pi + \\frac{\\pi}{3} = \\frac{4\\pi}{3}\\text{ rad}.$$\nLi độ của $P$ lúc đó:\n$$x = 8\\cos\\left(\\frac{4\\pi}{3}\\right) = 8 \\cdot \\left(-\\frac{1}{2}\\right) = -4\\text{ cm}.$$",
                "lab_params": {
                    "apparatus": "horizontal",
                    "viewFocus": "phase",
                    "k": 39.48,
                    "m": 0.25,
                    "amplitude": 0.08,
                    "phi0Deg": 60,
                    "damping": False,
                    "speed": 1,
                },
            },
            {
                "source_label": "Cơ bản · Khai thác đồ thị li độ – thời gian",
                "prompt_markdown": "Một bệ rung kiểm định vi mạch dao động điều hoà có đồ thị $(x - t)$ là đường hình sin với các điểm đặc trưng sau: tại $t = 0$, li độ đạt cực đại $x = +5\\text{ mm}$; đến $t = 0{,}1\\text{ s}$, bệ đi qua vị trí cân bằng $x = 0$ lần đầu theo chiều âm; đến $t = 0{,}2\\text{ s}$, bệ đạt biên âm $x = -5\\text{ mm}$. Hãy xác định biên độ $A$, chu kì $T$, tần số góc $\\omega$ và pha ban đầu $\\varphi$.",
                "hint_markdown": "Khoảng thời gian đi từ biên dương đến biên âm liên tiếp bằng nửa chu kì $T/2$.",
                "solution_markdown": "- Từ vị trí biên dương đến biên âm: $A = 5\\text{ mm}$.\n- Thời gian đi từ biên dương ($t = 0$) sang biên âm ($t = 0{,}2\\text{ s}$) là nửa chu kì:\n$$\\frac{T}{2} = 0{,}2\\text{ s} \\Rightarrow T = 0{,}4\\text{ s}.$$\n- Tần số góc:\n$$\\omega = \\frac{2\\pi}{T} = \\frac{2\\pi}{0{,}4} = 5\\pi\\text{ rad/s}.$$\n- Lúc $t = 0$, vật ở biên dương ($x = +A$) nên $\\cos\\varphi = 1 \\Rightarrow \\varphi = 0\\text{ rad}$.",
            },
            {
                "source_label": "Thông hiểu · Quãng đường trong nhiều chu kì",
                "prompt_markdown": "Pít-tông trong xi-lanh một máy nén khí công nghiệp dao động điều hoà giữa hai điểm chết cách nhau $18\\text{ cm}$. Trong $15\\text{ s}$, pít-tông thực hiện được đúng $30$ dao động toàn phần. Tính biên độ, chu kì, tần số và tổng quãng đường pít-tông đi được trong $2{,}5\\text{ s}$.",
                "hint_markdown": "Khoảng cách giữa hai điểm chết là chiều dài quỹ đạo $L = 2A$. Mỗi chu kì vật đi được quãng đường $4A$.",
                "solution_markdown": "- Biên độ dao động: $A = \\frac{L}{2} = \\frac{18}{2} = 9\\text{ cm}$.\n- Chu kì và tần số:\n$$T = \\frac{\\Delta t}{N} = \\frac{15}{30} = 0{,}5\\text{ s}, \\qquad f = \\frac{1}{T} = 2\\text{ Hz}.$$\n- Số chu kì thực hiện trong $2{,}5\\text{ s}$: $n = \\frac{2{,}5}{0{,}5} = 5$ chu kì.\n- Quãng đường đi được:\n$$S = 5 \\times 4A = 20 \\times 9 = 180\\text{ cm} = 1{,}8\\text{ m}.$$",
                "lab_params": {
                    "apparatus": "horizontal",
                    "viewFocus": "model2d",
                    "k": 39.48,
                    "m": 0.25,
                    "amplitude": 0.09,
                    "phi0Deg": 0,
                    "damping": False,
                    "speed": 1,
                },
            },
            {
                "source_label": "Thông hiểu · Xác định pha và chiều chuyển động",
                "prompt_markdown": "Một con lắc lò xo dao động điều hoà với phương trình $x = 10\\cos\\left(2\\pi t + \\frac{\\pi}{6}\\right)\\text{ (cm)}$. Tính pha dao động và li độ của vật tại thời điểm $t = 0{,}5\\text{ s}$; cho biết tại thời điểm đó vật đang chuyển động theo chiều nào?",
                "hint_markdown": "Tính góc pha $\\Phi = 2\\pi t + \\frac{\\pi}{6}$, kiểm tra góc pha nằm ở nửa trên hay nửa dưới đường tròn pha.",
                "solution_markdown": "- Pha dao động tại $t = 0{,}5\\text{ s}$:\n$$\\Phi = 2\\pi \\cdot 0{,}5 + \\frac{\\pi}{6} = \\frac{7\\pi}{6}\\text{ rad} \\equiv -\\frac{5\\pi}{6}\\text{ rad}.$$\n- Li độ tại $t = 0{,}5\\text{ s}$:\n$$x = 10\\cos\\left(\\frac{7\\pi}{6}\\right) = -5\\sqrt{3}\\text{ cm} \\approx -8{,}66\\text{ cm}.$$\n- Vì $\\Phi \\equiv -\\frac{5\\pi}{6}\\text{ rad}$ nằm ở **nửa dưới** đường tròn pha (hoặc $\\sin\\Phi = -\\frac{1}{2} < 0$), vật đang chuyển động theo **chiều dương** (từ biên âm hướng về vị trí cân bằng).",
                "lab_params": {
                    "apparatus": "horizontal",
                    "viewFocus": "phase",
                    "k": 39.48,
                    "m": 1.0,
                    "amplitude": 0.1,
                    "phi0Deg": 30,
                    "damping": False,
                    "speed": 1,
                },
            },
            {
                "source_label": "Vận dụng · Lập phương trình dao động của phao đo sóng",
                "prompt_markdown": "Một phao đo sóng trên mặt hồ nhấp nhô điều hoà theo phương thẳng đứng. Quan sát trong $1\\text{ phút}$, phao đạt vị trí cao nhất $25$ lần (tính cả lần đầu và lần cuối trùng hai mốc thời gian đo). Khoảng cách thẳng đứng giữa điểm cao nhất và thấp nhất của phao là $28\\text{ cm}$. Chọn trục $Ox$ hướng thẳng đứng lên trên, gốc $O$ tại vị trí cân bằng, gốc thời gian $t = 0$ lúc phao đi qua vị trí cân bằng theo chiều đi lên. Viết phương trình dao động của phao.",
                "hint_markdown": "$25$ lần đạt đỉnh liên tiếp ứng với $24$ chu kì. Qua VTCB theo chiều dương ứng với $\\varphi = -\\frac{\\pi}{2}$.",
                "solution_markdown": "- Số chu kì thực hiện trong $60\\text{ s}$ là $N = 25 - 1 = 24$ chu kì.\n- Chu kì và tần số góc:\n$$T = \\frac{60}{24} = 2{,}5\\text{ s} \\Rightarrow \\omega = \\frac{2\\pi}{2{,}5} = 0{,}8\\pi\\text{ rad/s}.$$\n- Biên độ dao động: $A = \\frac{28}{2} = 14\\text{ cm}$.\n- Lúc $t = 0$, phao qua VTCB ($x = 0$) theo chiều dương ($v > 0$) nên $\\varphi = -\\frac{\\pi}{2}\\text{ rad}$.\n- Phương trình dao động của phao:\n$$x = 14\\cos\\left(0{,}8\\pi t - \\frac{\\pi}{2}\\right)\\text{ (cm)}.$$",
            },
            {
                "source_label": "Vận dụng cao · Thời điểm qua li độ cho trước lần thứ n",
                "prompt_markdown": "Một chất điểm dao động điều hoà với phương trình $x = 12\\cos\\left(2\\pi t - \\frac{\\pi}{3}\\right)\\text{ (cm)}$. Tìm thời điểm đầu tiên và thời điểm thứ $2026$ chất điểm đi qua vị trí có li độ $x = +6\\text{ cm}$ theo chiều âm.",
                "hint_markdown": "Biểu diễn vị trí ban đầu ($\\varphi = -\\pi/3$) và vị trí đích ($x = +A/2$, chiều âm $\\Rightarrow \\Phi = +\\pi/3$) trên đường tròn pha. Trong mỗi chu kì $T$, vật qua vị trí này theo chiều âm đúng $1$ lần.",
                "solution_markdown": "- Chu kì dao động: $T = \\frac{2\\pi}{\\omega} = \\frac{2\\pi}{2\\pi} = 1\\text{ s}$.\n- Vị trí $x = +6\\text{ cm} = +\\frac{A}{2}$ theo chiều âm ứng với điểm ở nửa trên đường tròn pha có góc pha $\\Phi_1 = +\\frac{\\pi}{3}\\text{ rad}$.\n- Tại $t = 0$, vật có pha $\\varphi = -\\frac{\\pi}{3}\\text{ rad}$. Góc quét đến lần đầu tiên qua $+\\frac{\\pi}{3}$ là:\n$$\\Delta\\Phi = \\frac{\\pi}{3} - \\left(-\\frac{\\pi}{3}\\right) = \\frac{2\\pi}{3}\\text{ rad} \\Rightarrow t_1 = \\frac{\\Delta\\Phi}{\\omega} = \\frac{2\\pi/3}{2\\pi} = \\frac{1}{3}\\text{ s}.$$\n- Sau mỗi chu kì $T = 1\\text{ s}$, vật lặp lại trạng thái này đúng $1$ lần. Do đó thời điểm thứ $2026$ là:\n$$t_{2026} = t_1 + (2026 - 1)T = \\frac{1}{3} + 2025 = \\frac{6076}{3}\\text{ s} \\approx 2025{,}33\\text{ s}.$$",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Trong phương trình dao động điều hoà $x = A\\cos(\\omega t + \\varphi)$, đại lượng $(\\omega t + \\varphi)$ được gọi là gì?",
                "options": [
                    "Biên độ dao động",
                    "Tần số góc của dao động",
                    "Pha dao động tại thời điểm $t$",
                    "Pha ban đầu của dao động",
                ],
                "correct_index": 2,
                "explanation_markdown": "Toàn bộ biểu thức $(\\omega t + \\varphi)$ là pha dao động tại thời điểm $t$, cho biết trạng thái dao động của vật lúc $t$.",
            },
            {
                "prompt_markdown": "Một vật dao động điều hoà có phương trình $x = 7\\cos(4\\pi t - \\pi/4)\\text{ (cm)}$. Chiều dài quỹ đạo chuyển động của vật là bao nhiêu?",
                "options": ["$3{,}5\\text{ cm}$", "$7\\text{ cm}$", "$14\\text{ cm}$", "$28\\text{ cm}$"],
                "correct_index": 2,
                "explanation_markdown": "Biên độ $A = 7\\text{ cm}$ nên chiều dài quỹ đạo là $L = 2A = 14\\text{ cm}$.",
            },
            {
                "prompt_markdown": "Đồ thị biểu diễn sự phụ thuộc của li độ $x$ theo thời gian $t$ của một vật dao động điều hoà có dạng là đường gì?",
                "options": ["Đường thẳng đi qua gốc toạ độ", "Đường parabol", "Đường hình sin", "Đường tròn"],
                "correct_index": 2,
                "explanation_markdown": "Hàm $x(t) = A\\cos(\\omega t + \\varphi)$ có đồ thị là đường hình sin (đường côsin).",
            },
            {
                "prompt_markdown": "Một vật dao động điều hoà với biên độ $A = 5\\text{ cm}$. Trong một chu kì $T$, tổng quãng đường vật đi được là bao nhiêu?",
                "options": ["$5\\text{ cm}$", "$10\\text{ cm}$", "$15\\text{ cm}$", "$20\\text{ cm}$"],
                "correct_index": 3,
                "explanation_markdown": "Trong một chu kì, vật đi hết 4 lần biên độ: $S = 4A = 4 \\times 5 = 20\\text{ cm}$.",
            },
            {
                "prompt_markdown": "Chất điểm dao động điều hoà theo phương trình $x = 8\\cos(2\\pi t + \\pi/3)\\text{ (cm)}$. Tại thời điểm $t = 0$, li độ của chất điểm là bao nhiêu?",
                "options": ["$+4\\text{ cm}$", "$-4\\text{ cm}$", "$+4\\sqrt{3}\\text{ cm}$", "$+8\\text{ cm}$"],
                "correct_index": 0,
                "explanation_markdown": "Thay $t = 0$: $x_0 = 8\\cos(\\pi/3) = 8 \\times 0{,}5 = +4\\text{ cm}$.",
            },
            {
                "prompt_markdown": "Viết lại phương trình $x = 6\\sin(10\\pi t)\\text{ (cm)}$ về dạng hàm côsin chuẩn $x = A\\cos(\\omega t + \\varphi)$.",
                "options": [
                    "$x = 6\\cos(10\\pi t + \\pi/2)\\text{ (cm)}$",
                    "$x = 6\\cos(10\\pi t - \\pi/2)\\text{ (cm)}$",
                    "$x = 6\\cos(10\\pi t + \\pi)\\text{ (cm)}$",
                    "$x = 6\\cos(10\\pi t)\\text{ (cm)}$",
                ],
                "correct_index": 1,
                "explanation_markdown": "Áp dụng công thức lượng giác $\\sin\\alpha = \\cos(\\alpha - \\pi/2)$, suy ra $x = 6\\cos(10\\pi t - \\pi/2)\\text{ (cm)}$.",
            },
            {
                "prompt_markdown": "Trên đường tròn pha biểu diễn dao động điều hoà, khi điểm biểu diễn $M$ chuyển động ở nửa dưới đường tròn ($-\\pi < \\Phi < 0$), hình chiếu của nó trên trục $Ox$ đang chuyển động như thế nào?",
                "options": [
                    "Theo chiều dương của trục $Ox$",
                    "Theo chiều âm của trục $Ox$",
                    "Đứng yên tại vị trí biên",
                    "Chuyển động thẳng đều",
                ],
                "correct_index": 0,
                "explanation_markdown": "Khi $M$ quay ngược chiều kim đồng hồ ở nửa dưới đường tròn, hình chiếu $P$ đi từ biên âm sang biên dương (theo chiều dương trục $Ox$).",
            },
            {
                "prompt_markdown": "Một vật dao động điều hoà với biên độ $A$. Khi vật ở vị trí biên âm ($x = -A$) tại thời điểm $t = 0$, pha ban đầu $\\varphi$ bằng bao nhiêu?",
                "options": ["$0\\text{ rad}$", "$\\frac{\\pi}{2}\\text{ rad}$", "$-\\frac{\\pi}{2}\\text{ rad}$", "$\\pi\\text{ rad}$"],
                "correct_index": 3,
                "explanation_markdown": "$x_0 = A\\cos\\varphi = -A \\Rightarrow \\cos\\varphi = -1 \\Rightarrow \\varphi = \\pi\\text{ rad}$.",
            },
            {
                "prompt_markdown": "Một chất điểm chuyển động tròn đều trên đường tròn đường kính $20\\text{ cm}$ với tốc độ góc $5\\text{ rad/s}$. Hình chiếu của nó lên một đường kính dao động điều hoà với biên độ và tần số góc lần lượt là:",
                "options": [
                    "$20\\text{ cm}$ và $5\\text{ rad/s}$",
                    "$10\\text{ cm}$ và $5\\text{ rad/s}$",
                    "$10\\text{ cm}$ và $10\\text{ rad/s}$",
                    "$20\\text{ cm}$ và $2{,}5\\text{ rad/s}$",
                ],
                "correct_index": 1,
                "explanation_markdown": "Biên độ bằng bán kính đường tròn $A = R = d/2 = 10\\text{ cm}$; tần số góc bằng tốc độ góc $\\omega = 5\\text{ rad/s}$.",
            },
            {
                "prompt_markdown": "Phát biểu nào sau đây là **đúng** khi so sánh dao động tuần hoàn và dao động điều hoà?",
                "options": [
                    "Mọi dao động tuần hoàn đều là dao động điều hoà.",
                    "Mọi dao động điều hoà đều là dao động tuần hoàn.",
                    "Dao động điều hoà không có chu kì xác định.",
                    "Dao động tuần hoàn luôn có đồ thị li độ – thời gian là đường hình sin.",
                ],
                "correct_index": 1,
                "explanation_markdown": "Dao động điều hoà là trường hợp đặc biệt (đơn giản nhất) của dao động tuần hoàn nên mọi dao động điều hoà đều tuần hoàn, nhưng ngược lại thì không đúng.",
            },
        ],
    },
    # ------------------------------------------------------------------
    # BÀI 2: MÔ TẢ DAO ĐỘNG ĐIỀU HOÀ
    # ------------------------------------------------------------------
    {
        "id": "phys-11-kntt-bai-02",
        "subject_id": "physics",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương I: Dao động",
        "title": "Mô tả dao động điều hoà",
        "summary": "Các đại lượng đặc trưng của dao động điều hoà (biên độ, chu kì, tần số, tần số góc), ý nghĩa pha ban đầu và độ lệch pha giữa hai dao động cùng tần số.",
        "sim_type": "spring_pendulum",
        "sim_config": {
            "apparatus": "horizontal",
            "viewFocus": "phase",
            "k": 39.48,
            "m": 1.0,
            "amplitude": 0.1,
            "phi0Deg": 0,
            "damping": False,
            "speed": 1,
        },
        "sort_order": 2,
        "theory_markdown": r"""### I. Mục tiêu bài học (Chuẩn GDPT 2018)

- Nêu được định nghĩa và vận dụng công thức liên hệ giữa chu kì $T$, tần số $f$ và tần số góc $\omega$ của dao động điều hoà.
- Xác định được biên độ, chu kì, tần số góc và pha ban đầu $\varphi$ từ đồ thị $(x - t)$ hoặc từ điều kiện trạng thái ban đầu.
- Định nghĩa và tính được độ lệch pha $\Delta\varphi$ giữa hai dao động điều hoà cùng chu kì; phân biệt cùng pha, ngược pha và vuông pha.
- Ứng dụng đường tròn pha để giải các bài toán khoảng cách và thời gian trễ pha giữa hai dao động.

---

### 1. Chu kì, tần số và tần số góc

- **Chu kì $T$** (đơn vị: $\text{s}$) là khoảng thời gian để vật thực hiện được một dao động toàn phần. Nếu trong khoảng thời gian $\Delta t$ vật thực hiện $N$ dao động toàn phần thì $T = \frac{\Delta t}{N}$.
- **Tần số $f$** (đơn vị: $\text{Hz}$) là số dao động toàn phần vật thực hiện được trong $1\text{ giây}$: $f = \frac{1}{T} = \frac{N}{\Delta t}$.
- **Tần số góc $\omega$** (đơn vị: $\text{rad/s}$) cho biết góc pha quét được trong một đơn vị thời gian.

**Công thức liên hệ giữa tần số góc, chu kì và tần số**

$$\omega = \frac{2\pi}{T} = 2\pi f$$

---

### 2. Pha ban đầu và bảng giá trị đặc biệt

Pha ban đầu $\varphi \in [-\pi; \pi]$ xác định vị trí và chiều chuyển động của vật tại $t = 0$:

| Trạng thái tại $t = 0$ | $\cos\varphi = x_0/A$ | Chiều chuyển động ($v_0$) | Pha ban đầu $\varphi$ |
| :--- | :---: | :---: | :---: |
| Biên dương ($x_0 = +A$) | $+1$ | Đứng yên tức thời | $0$ |
| Biên âm ($x_0 = -A$) | $-1$ | Đứng yên tức thời | $\pi$ (hoặc $-\pi$) |
| Vị trí cân bằng, đi theo chiều dương | $0$ | $v_0 > 0$ | $-\frac{\pi}{2}$ |
| Vị trí cân bằng, đi theo chiều âm | $0$ | $v_0 < 0$ | $+\frac{\pi}{2}$ |
| $x_0 = +\frac{A}{2}$, đi theo chiều âm / dương | $+\frac{1}{2}$ | $v_0 < 0$ / $v_0 > 0$ | $+\frac{\pi}{3}$ / $-\frac{\pi}{3}$ |
| $x_0 = -\frac{A}{2}$, đi theo chiều âm / dương | $-\frac{1}{2}$ | $v_0 < 0$ / $v_0 > 0$ | $+\frac{2\pi}{3}$ / $-\frac{2\pi}{3}$ |

> 💡 **Lưu ý giải toán:** Khi vật đi theo chiều dương ($v_0 > 0$) thì chọn $\varphi < 0$; khi vật đi theo chiều âm ($v_0 < 0$) thì chọn $\varphi > 0$.

---

### 3. Độ lệch pha giữa hai dao động cùng tần số

Xét hai dao động điều hoà cùng chu kì $T$: $x_1 = A_1\cos(\omega t + \varphi_1)$ và $x_2 = A_2\cos(\omega t + \varphi_2)$. Độ lệch pha của dao động (1) so với dao động (2) là:

**Độ lệch pha theo pha ban đầu và thời gian trễ**

$$\Delta\varphi = \varphi_1 - \varphi_2 = \omega\Delta t = \frac{2\pi\Delta t}{T}$$

![Đồ thị hai dao động lệch pha và đường tròn pha](/uploads/phys_diag/bai2_lech_pha.svg)

- Nếu $\Delta\varphi > 0$: dao động (1) **sớm pha** hơn dao động (2) một góc $\Delta\varphi$.
- Nếu $\Delta\varphi < 0$: dao động (1) **trễ pha** hơn dao động (2) một góc $|\Delta\varphi|$.
- Các trường hợp đặc biệt:
  - **Cùng pha:** $\Delta\varphi = k2\pi$ ($k \in \mathbb{Z}$) $\Rightarrow \frac{x_1}{A_1} = \frac{x_2}{A_2}$.
  - **Ngược pha:** $\Delta\varphi = (2k + 1)\pi$ $\Rightarrow \frac{x_1}{A_1} = -\frac{x_2}{A_2}$.
  - **Vuông pha:** $\Delta\varphi = \left(k + \frac{1}{2}\right)\pi$ $\Rightarrow \left(\frac{x_1}{A_1}\right)^2 + \left(\frac{x_2}{A_2}\right)^2 = 1$.

> 🔬 **Thực tế & Thực hành Lab Sagedawn:** Trong mô phỏng *Đường tròn pha*, quan sát góc quay giữa hai mốc thời điểm liên tiếp cách nhau $\Delta t$ để thấy độ lệch pha $\Delta\varphi = 2\pi\Delta t/T$ không đổi theo thời gian.

> ✅ **Ghi nhớ cốt lõi:** Độ lệch pha giữa hai dao động cùng tần số là một hằng số theo thời gian; trên đồ thị $(x - t)$, dao động nào đạt đỉnh sớm hơn thì sớm pha hơn.
""",
        "exercises": [
            {
                "source_label": "Cơ bản · Tính chu kì, tần số góc và số dao động",
                "prompt_markdown": "Một đầu rung siêu âm trong thiết bị làm sạch linh kiện dao động điều hoà với tần số $f = 25\\text{ Hz}$ và biên độ $A = 0{,}8\\text{ mm}$. Tính chu kì $T$, tần số góc $\\omega$ và số dao động toàn phần thực hiện trong $10\\text{ s}$.",
                "hint_markdown": "Sử dụng $T = 1/f$, $\\omega = 2\\pi f$ và $N = f \\cdot \\Delta t$.",
                "solution_markdown": "- Chu kì dao động:\n$$T = \\frac{1}{f} = \\frac{1}{25} = 0{,}04\\text{ s}.$$\n- Tần số góc:\n$$\\omega = 2\\pi f = 2\\pi \\cdot 25 = 50\\pi\\text{ rad/s} \\approx 157{,}1\\text{ rad/s}.$$\n- Số dao động toàn phần trong $10\\text{ s}$:\n$$N = f \\cdot \\Delta t = 25 \\times 10 = 250\\text{ dao động}.$$",
            },
            {
                "source_label": "Cơ bản · Xác định độ lệch pha hai dao động",
                "prompt_markdown": "Hai cảm biến gắn trên hai cánh tay rô-bốt dao động điều hoà cùng chu kì theo các phương trình $x_1 = 5\\cos\\left(4\\pi t + \\frac{\\pi}{6}\\right)\\text{ (cm)}$ và $x_2 = 5\\cos\\left(4\\pi t - \\frac{\\pi}{3}\\right)\\text{ (cm)}$. Tính độ lệch pha $\\Delta\\varphi = \\varphi_1 - \\varphi_2$ và kết luận về quan hệ pha giữa hai dao động.",
                "hint_markdown": "Tính hiệu pha ban đầu $\\Delta\\varphi = \\varphi_1 - \\varphi_2$.",
                "solution_markdown": "- Độ lệch pha của dao động (1) so với dao động (2):\n$$\\Delta\\varphi = \\varphi_1 - \\varphi_2 = \\frac{\\pi}{6} - \\left(-\\frac{\\pi}{3}\\right) = \\frac{\\pi}{2}\\text{ rad}.$$\n- Kết luận: Hai dao động **vuông pha** với nhau; dao động (1) **sớm pha** hơn dao động (2) một góc $\\frac{\\pi}{2}\\text{ rad}$.",
                "lab_params": {
                    "apparatus": "horizontal",
                    "viewFocus": "phase",
                    "k": 39.48,
                    "m": 0.25,
                    "amplitude": 0.05,
                    "phi0Deg": 30,
                    "damping": False,
                    "speed": 1,
                },
            },
            {
                "source_label": "Thông hiểu · Lập phương trình từ đồ thị (x–t)",
                "prompt_markdown": "Đồ thị li độ – thời gian $(x - t)$ của một con lắc lò xo có dạng hình sin với biên độ $A = 8\\text{ cm}$. Tại $t = 0$, vật ở vị trí $x = -4\\text{ cm}$ và đang chuyển động về phía biên âm; vật tới biên âm $x = -8\\text{ cm}$ lần đầu tiên lúc $t = 0{,}1\\text{ s}$. Viết phương trình dao động $x(t)$ của con lắc.",
                "hint_markdown": "Tại $t = 0$, $x = -A/2$ theo chiều âm $\\Rightarrow \\varphi = +\\frac{2\\pi}{3}$. Từ góc $+\\frac{2\\pi}{3}$ đến biên âm ($\\pi$) quét góc $\\frac{\\pi}{3}$.",
                "solution_markdown": "- Tại $t = 0$: $\\cos\\varphi = \\frac{-4}{8} = -\\frac{1}{2}$, vật đang đi về biên âm ($v_0 < 0$) nên $\\varphi = +\\frac{2\\pi}{3}\\text{ rad}$.\n- Từ pha $+\\frac{2\\pi}{3}$ đến biên âm (pha $\\pi$), bán kính pha quét góc $\\Delta\\Phi = \\pi - \\frac{2\\pi}{3} = \\frac{\\pi}{3}\\text{ rad}$ trong $\\Delta t = 0{,}1\\text{ s}$:\n$$\\omega = \\frac{\\Delta\\Phi}{\\Delta t} = \\frac{\\pi/3}{0{,}1} = \\frac{10\\pi}{3}\\text{ rad/s}.$$\n- Phương trình dao động của con lắc:\n$$x = 8\\cos\\left(\\frac{10\\pi}{3}t + \\frac{2\\pi}{3}\\right)\\text{ (cm)}.$$",
                "lab_params": {
                    "apparatus": "horizontal",
                    "viewFocus": "graph",
                    "k": 39.48,
                    "m": 0.36,
                    "amplitude": 0.08,
                    "phi0Deg": 120,
                    "damping": False,
                    "speed": 1,
                },
            },
            {
                "source_label": "Thông hiểu · Độ lệch pha theo thời gian trễ",
                "prompt_markdown": "Hai con lắc lò xo giống nhau dao động điều hoà cùng chu kì $T = 0{,}8\\text{ s}$ song song nhau. Con lắc thứ hai đạt vị trí biên dương muộn hơn con lắc thứ nhất một khoảng thời gian $\\Delta t = 0{,}2\\text{ s}$. Tính độ lệch pha giữa hai dao động; khi con lắc thứ nhất đang ở biên dương thì con lắc thứ hai ở vị trí nào và đi theo chiều nào?",
                "hint_markdown": "Dùng $\\Delta\\varphi = \\frac{2\\pi\\Delta t}{T}$. Con lắc thứ hai đạt đỉnh muộn hơn nên trễ pha hơn.",
                "solution_markdown": "- Độ lớn độ lệch pha:\n$$|\\Delta\\varphi| = \\frac{2\\pi\\Delta t}{T} = \\frac{2\\pi \\cdot 0{,}2}{0{,}8} = \\frac{\\pi}{2}\\text{ rad}.$$\n- Do con lắc thứ hai đạt biên dương muộn hơn nên nó **trễ pha** hơn con lắc thứ nhất góc $\\frac{\\pi}{2}$.\n- Khi con lắc thứ nhất ở biên dương ($\\Phi_1 = 0$), pha của con lắc thứ hai là $\\Phi_2 = 0 - \\frac{\\pi}{2} = -\\frac{\\pi}{2}\\text{ rad}$. Lúc này $x_2 = 0$ (vị trí cân bằng) và đang chuyển động theo **chiều dương**.",
                "lab_params": {
                    "apparatus": "horizontal",
                    "viewFocus": "phase",
                    "k": 39.48,
                    "m": 0.64,
                    "amplitude": 0.1,
                    "phi0Deg": -90,
                    "damping": False,
                    "speed": 1,
                },
            },
            {
                "source_label": "Vận dụng · Viết phương trình từ thời gian đi giữa hai biên",
                "prompt_markdown": "Một vật dao động điều hoà đi từ biên dương $x = +10\\text{ cm}$ đến biên âm $x = -10\\text{ cm}$ mất thời gian ngắn nhất là $0{,}25\\text{ s}$. Chọn gốc thời gian $t = 0$ lúc vật đi qua vị trí có li độ $x = +5\\sqrt{2}\\text{ cm}$ theo chiều dương. Viết phương trình dao động của vật.",
                "hint_markdown": "Thời gian ngắn nhất giữa hai biên là $T/2$. Xác định $\\varphi$ từ $\\cos\\varphi = \\frac{\\sqrt{2}}{2}$ và điều kiện $v_0 > 0$.",
                "solution_markdown": "- Biên độ: $A = 10\\text{ cm}$.\n- Thời gian ngắn nhất từ biên dương sang biên âm là nửa chu kì:\n$$\\frac{T}{2} = 0{,}25\\text{ s} \\Rightarrow T = 0{,}5\\text{ s} \\Rightarrow \\omega = \\frac{2\\pi}{0{,}5} = 4\\pi\\text{ rad/s}.$$\n- Tại $t = 0$: $\\cos\\varphi = \\frac{5\\sqrt{2}}{10} = \\frac{\\sqrt{2}}{2}$. Vì vật đi theo chiều dương ($v_0 > 0$) nên $\\varphi = -\\frac{\\pi}{4}\\text{ rad}$.\n- Phương trình dao động:\n$$x = 10\\cos\\left(4\\pi t - \\frac{\\pi}{4}\\right)\\text{ (cm)}.$$",
                "lab_params": {
                    "apparatus": "horizontal",
                    "viewFocus": "phase",
                    "k": 39.48,
                    "m": 0.25,
                    "amplitude": 0.1,
                    "phi0Deg": -45,
                    "damping": False,
                    "speed": 1,
                },
            },
            {
                "source_label": "Vận dụng · Hai dao động ngược pha",
                "prompt_markdown": "Hai chất điểm (1) và (2) dao động điều hoà cùng chu kì $T = 1{,}2\\text{ s}$ dọc theo hai đường thẳng song song sát nhau có chung gốc toạ độ $O$. Tại $t = 0$, chất điểm (1) ở biên dương $x_1 = +6\\text{ cm}$, còn chất điểm (2) ở biên âm $x_2 = -9\\text{ cm}$. Viết phương trình hai dao động và tìm khoảng cách lớn nhất giữa hai chất điểm theo phương dao động.",
                "hint_markdown": "Hai dao động ngược pha có $\\Delta\\varphi = \\pi$, nên $x_1 - x_2 = (A_1 + A_2)\\cos(\\omega t)$.",
                "solution_markdown": "- Tần số góc chung: $\\omega = \\frac{2\\pi}{T} = \\frac{2\\pi}{1{,}2} = \\frac{5\\pi}{3}\\text{ rad/s}$.\n- Phương trình hai dao động:\n$$x_1 = 6\\cos\\left(\\frac{5\\pi}{3}t\\right)\\text{ (cm)}, \\qquad x_2 = 9\\cos\\left(\\frac{5\\pi}{3}t + \\pi\\right) = -9\\cos\\left(\\frac{5\\pi}{3}t\\right)\\text{ (cm)}.$$\n- Khoảng cách giữa hai chất điểm theo phương dao động:\n$$d = |x_1 - x_2| = 15\\left|\\cos\\left(\\frac{5\\pi}{3}t\\right)\\right| \\Rightarrow d_{\\max} = 15\\text{ cm}.$$",
            },
            {
                "source_label": "Vận dụng cao · Khoảng cách và thời điểm gặp nhau của hai vật vuông pha",
                "prompt_markdown": "Hai vật nhỏ dao động điều hoà cùng tần số $f = 2\\text{ Hz}$ trên hai đường thẳng song song sát nhau quanh cùng vị trí cân bằng $O$. Vật (1) có phương trình $x_1 = 6\\cos(4\\pi t)\\text{ (cm)}$, vật (2) có biên độ $A_2 = 8\\text{ cm}$ và trễ pha hơn vật (1) một góc $\\frac{\\pi}{2}$.\n1. Tìm khoảng cách lớn nhất giữa hai vật theo phương dao động.\n2. Tìm thời điểm đầu tiên ($t > 0$) hai vật có cùng li độ.",
                "hint_markdown": "Viết $x_2 = 8\\sin(4\\pi t)$. Dùng bất đẳng thức $|a\\cos\\alpha - b\\sin\\alpha| \\le \\sqrt{a^2 + b^2}$ và giải $x_1 = x_2$.",
                "solution_markdown": "1. Phương trình vật (2): $x_2 = 8\\cos\\left(4\\pi t - \\frac{\\pi}{2}\\right) = 8\\sin(4\\pi t)\\text{ (cm)}$.\nKhoảng cách giữa hai vật:\n$$d = |x_1 - x_2| = |6\\cos(4\\pi t) - 8\\sin(4\\pi t)| \\le \\sqrt{6^2 + 8^2} = 10\\text{ cm}.$$\nVậy khoảng cách lớn nhất giữa hai vật là $d_{\\max} = 10\\text{ cm}$.\n\n2. Hai vật có cùng li độ khi $x_1 = x_2$:\n$$6\\cos(4\\pi t) = 8\\sin(4\\pi t) \\Rightarrow \\tan(4\\pi t) = \\frac{3}{4}.$$\nNghiệm dương nhỏ nhất: $4\\pi t_1 = \\arctan(0{,}75) \\approx 0{,}6435\\text{ rad} \\Rightarrow t_1 \\approx \\frac{0{,}6435}{4\\pi} \\approx 0{,}0512\\text{ s}$.",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Một vật dao động điều hoà với chu kì $T = 0{,}2\\text{ s}$. Tần số dao động $f$ của vật bằng bao nhiêu?",
                "options": ["$0{,}2\\text{ Hz}$", "$2\\text{ Hz}$", "$5\\text{ Hz}$", "$10\\text{ Hz}$"],
                "correct_index": 2,
                "explanation_markdown": "Tần số $f = \\frac{1}{T} = \\frac{1}{0{,}2} = 5\\text{ Hz}$.",
            },
            {
                "prompt_markdown": "Mối liên hệ đúng giữa tần số góc $\\omega$, chu kì $T$ và tần số $f$ là:",
                "options": [
                    "$\\omega = 2\\pi T = \\frac{2\\pi}{f}$",
                    "$\\omega = \\frac{2\\pi}{T} = 2\\pi f$",
                    "$\\omega = \\frac{\\pi}{T} = \\pi f$",
                    "$\\omega = \\frac{T}{2\\pi} = \\frac{1}{2\\pi f}$",
                ],
                "correct_index": 1,
                "explanation_markdown": "Theo định nghĩa, $\\omega = \\frac{2\\pi}{T} = 2\\pi f$.",
            },
            {
                "prompt_markdown": "Một con lắc thực hiện được $60$ dao động toàn phần trong $30\\text{ s}$. Tần số góc của con lắc là:",
                "options": ["$2\\pi\\text{ rad/s}$", "$4\\pi\\text{ rad/s}$", "$\\pi\\text{ rad/s}$", "$0{,}5\\pi\\text{ rad/s}$"],
                "correct_index": 1,
                "explanation_markdown": "$f = \\frac{60}{30} = 2\\text{ Hz} \\Rightarrow \\omega = 2\\pi f = 4\\pi\\text{ rad/s}$.",
            },
            {
                "prompt_markdown": "Hai dao động điều hoà cùng tần số $x_1 = 4\\cos(5\\pi t + \\pi/4)\\text{ (cm)}$ và $x_2 = 6\\cos(5\\pi t - 3\\pi/4)\\text{ (cm)}$ có mối quan hệ pha như thế nào?",
                "options": ["Cùng pha", "Ngược pha", "Vuông pha", "Lệch pha $\\pi/3$"],
                "correct_index": 1,
                "explanation_markdown": "$\\Delta\\varphi = \\frac{\\pi}{4} - \\left(-\\frac{3\\pi}{4}\\right) = \\pi\\text{ rad}$, nên hai dao động ngược pha.",
            },
            {
                "prompt_markdown": "Một vật dao động điều hoà đi qua vị trí cân bằng theo chiều dương tại thời điểm $t = 0$. Pha ban đầu $\\varphi$ của vật là:",
                "options": ["$0$", "$\\pi$", "$+\\frac{\\pi}{2}$", "$-\\frac{\\pi}{2}$"],
                "correct_index": 3,
                "explanation_markdown": "Qua vị trí cân bằng ($\\cos\\varphi = 0$) theo chiều dương ($v_0 > 0$) ứng với điểm thấp nhất trên đường tròn pha: $\\varphi = -\\frac{\\pi}{2}$.",
            },
            {
                "prompt_markdown": "Hai dao động điều hoà cùng chu kì $T = 0{,}6\\text{ s}$. Dao động thứ nhất đạt cực đại sớm hơn dao động thứ hai $0{,}1\\text{ s}$. Độ lệch pha giữa chúng là:",
                "options": ["$\\frac{\\pi}{6}\\text{ rad}$", "$\\frac{\\pi}{3}\\text{ rad}$", "$\\frac{\\pi}{2}\\text{ rad}$", "$\\frac{2\\pi}{3}\\text{ rad}$"],
                "correct_index": 1,
                "explanation_markdown": "$\\Delta\\varphi = \\frac{2\\pi\\Delta t}{T} = \\frac{2\\pi \\cdot 0{,}1}{0{,}6} = \\frac{\\pi}{3}\\text{ rad}$.",
            },
            {
                "prompt_markdown": "Hai dao động điều hoà cùng tần số và **cùng pha** với biên độ lần lượt là $A_1 = 4\\text{ cm}$ và $A_2 = 6\\text{ cm}$. Khi vật (1) có li độ $x_1 = +2\\text{ cm}$ thì vật (2) có li độ là:",
                "options": ["$+3\\text{ cm}$", "$-3\\text{ cm}$", "$+4\\text{ cm}$", "$-2\\text{ cm}$"],
                "correct_index": 0,
                "explanation_markdown": "Hai dao động cùng pha thoả mãn $\\frac{x_1}{A_1} = \\frac{x_2}{A_2} \\Rightarrow x_2 = 6 \\cdot \\frac{2}{4} = +3\\text{ cm}$.",
            },
            {
                "prompt_markdown": "Thời gian ngắn nhất để một vật dao động điều hoà đi từ vị trí cân bằng đến vị trí biên là $0{,}15\\text{ s}$. Chu kì dao động của vật bằng bao nhiêu?",
                "options": ["$0{,}3\\text{ s}$", "$0{,}45\\text{ s}$", "$0{,}6\\text{ s}$", "$0{,}9\\text{ s}$"],
                "correct_index": 2,
                "explanation_markdown": "Từ VTCB đến biên hết $\\frac{T}{4} = 0{,}15\\text{ s} \\Rightarrow T = 0{,}6\\text{ s}$.",
            },
            {
                "prompt_markdown": "Hai dao động vuông pha có biên độ $A_1 = 5\\text{ cm}$ và $A_2 = 10\\text{ cm}$. Tại thời điểm vật (1) ở vị trí biên âm ($x_1 = -5\\text{ cm}$), vật (2) có li độ bằng bao nhiêu?",
                "options": ["$+10\\text{ cm}$", "$-10\\text{ cm}$", "$0\\text{ cm}$", "$+5\\text{ cm}$"],
                "correct_index": 2,
                "explanation_markdown": "Với hai dao động vuông pha: $\\left(\\frac{x_1}{A_1}\\right)^2 + \\left(\\frac{x_2}{A_2}\\right)^2 = 1$. Khi $|x_1| = A_1$ thì $x_2 = 0$.",
            },
            {
                "prompt_markdown": "Đơn vị đo của tần số góc $\\omega$ trong hệ SI là:",
                "options": ["$\\text{Hz}$", "$\\text{s}$", "$\\text{rad}$", "$\\text{rad/s}$"],
                "correct_index": 3,
                "explanation_markdown": "Tần số góc $\\omega = \\Delta\\Phi/\\Delta t$ có đơn vị chuẩn SI là $\\text{rad/s}$.",
            },
        ],
    },
    # ------------------------------------------------------------------
    # BÀI 3: VẬN TỐC, GIA TỐC TRONG DAO ĐỘNG ĐIỀU HOÀ
    # ------------------------------------------------------------------
    {
        "id": "phys-11-kntt-bai-03",
        "subject_id": "physics",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương I: Dao động",
        "title": "Vận tốc, gia tốc trong dao động điều hoà",
        "summary": "Phương trình vận tốc và gia tốc, mối quan hệ pha giữa x, v, a, hệ thức độc lập theo thời gian và đặc điểm đồ thị (v–t), (a–t).",
        "sim_type": "spring_pendulum",
        "sim_config": {
            "apparatus": "horizontal",
            "viewFocus": "graph",
            "k": 10,
            "m": 1.0,
            "amplitude": 0.08,
            "phi0Deg": 30,
            "damping": False,
            "speed": 1,
        },
        "sort_order": 3,
        "theory_markdown": r"""### I. Mục tiêu bài học (Chuẩn GDPT 2018)

- Thiết lập và viết được phương trình vận tốc $v(t)$ và gia tốc $a(t)$ từ phương trình li độ $x(t)$ của dao động điều hoà.
- Vận dụng được mối quan hệ về pha giữa $x, v, a$ và các công thức $v_{\max} = \omega A$, $a_{\max} = \omega^2 A$, $a = -\omega^2 x$.
- Sử dụng thành thạo các hệ thức độc lập theo thời gian giữa $(x, v)$ và $(v, a)$ để giải bài tập động học.
- Phân tích được đồ thị $(x - t)$, $(v - t)$, $(a - t)$ và đối chiếu trực quan với mô phỏng đồ thị thời gian thực trên Lab Sagedawn.

---

### 1. Phương trình vận tốc và gia tốc

Lấy đạo hàm bậc nhất của li độ $x = A\cos(\omega t + \varphi)$ theo thời gian ta được vận tốc; lấy đạo hàm bậc nhất của vận tốc ta được gia tốc:

**Phương trình vận tốc trong dao động điều hoà**

$$v = x' = -\omega A\sin(\omega t + \varphi) = \omega A\cos\left(\omega t + \varphi + \frac{\pi}{2}\right)$$

**Phương trình gia tốc trong dao động điều hoà**

$$a = v' = -\omega^2 A\cos(\omega t + \varphi) = \omega^2 A\cos(\omega t + \varphi + \pi) = -\omega^2 x$$

![Đồ thị quan hệ li độ, vận tốc và gia tốc](/uploads/phys_diag/bai3_x_v_a.svg)

---

### 2. Quan hệ pha và bảng so sánh các vị trí đặc biệt

- Vận tốc $v$ **sớm pha $\frac{\pi}{2}$** so với li độ $x$.
- Gia tốc $a$ **sớm pha $\frac{\pi}{2}$** so với vận tốc $v$ và **ngược pha ($\pi$)** với li độ $x$.
- Vectơ gia tốc $\vec{a}$ luôn hướng về **vị trí cân bằng** và có độ lớn tỉ lệ thuận với độ lớn li độ $|x|$.

| Đại lượng | Tại vị trí cân bằng ($x = 0$) | Tại hai vị trí biên ($x = \pm A$) |
| :--- | :---: | :---: |
| Li độ $x$ | $0$ | $\pm A$ |
| Tốc độ $|v|$ | Cực đại: $v_{\max} = \omega A$ | $0$ (đổi chiều chuyển động) |
| Độ lớn gia tốc $|a|$ | $0$ (đổi chiều vectơ $\vec{a}$) | Cực đại: $a_{\max} = \omega^2 A$ |
| Tính chất chuyển động | Đi về VTCB: **nhanh dần** ($v \cdot a > 0$) | Đi ra biên: **chậm dần** ($v \cdot a < 0$) |

> 💡 **Lưu ý giải toán:** Chuyển động dao động điều hoà **không phải** là chuyển động biến đổi đều vì gia tốc $a = -\omega^2 x$ thay đổi liên tục theo li độ.

---

### 3. Hệ thức độc lập theo thời gian

Vì $(x, v)$ vuông pha và $(v, a)$ vuông pha nên tại mọi thời điểm $t$, ta luôn có các hệ thức không phụ thuộc thời gian:

**Hệ thức độc lập giữa li độ và vận tốc**

$$\frac{x^2}{A^2} + \frac{v^2}{\omega^2 A^2} = 1 \Longleftrightarrow A^2 = x^2 + \frac{v^2}{\omega^2} \Longleftrightarrow v = \pm\omega\sqrt{A^2 - x^2}$$

**Hệ thức độc lập giữa vận tốc và gia tốc**

$$\frac{v^2}{v_{\max}^2} + \frac{a^2}{a_{\max}^2} = 1 \Longleftrightarrow \frac{v^2}{\omega^2} + \frac{a^2}{\omega^4} = A^2$$

> 🔬 **Thực tế & Thực hành Lab Sagedawn:** Chuyển Lab sang chế độ *Đồ thị $(x, v, a)$* để quan sát cùng lúc ba đường hình sin: khi đường $x(t)$ đạt đỉnh dương thì $v(t)$ cắt trục $0$ và $a(t)$ chạm đáy âm.

> ✅ **Ghi nhớ cốt lõi:** Đồ thị biểu diễn mối liên hệ $(x, v)$ và $(v, a)$ là đường **elip**, còn đồ thị biểu diễn mối liên hệ $(x, a)$ là **đoạn thẳng** đi qua gốc toạ độ có hệ số góc âm ($-\omega^2$).
""",
        "exercises": [
            {
                "source_label": "Cơ bản · Tính tốc độ cực đại và gia tốc cực đại",
                "prompt_markdown": "Một cảm biến gia tốc gắn trên vỏ động cơ điện dao động điều hoà với biên độ $A = 4\\text{ cm}$ và tần số góc $\\omega = 10\\text{ rad/s}$. Tính tốc độ cực đại $v_{\\max}$ và độ lớn gia tốc cực đại $a_{\\max}$ của cảm biến.",
                "hint_markdown": "Áp dụng trực tiếp $v_{\\max} = \\omega A$ và $a_{\\max} = \\omega^2 A$.",
                "solution_markdown": "- Tốc độ cực đại:\n$$v_{\\max} = \\omega A = 10 \\times 4 = 40\\text{ cm/s} = 0{,}4\\text{ m/s}.$$\n- Độ lớn gia tốc cực đại:\n$$a_{\\max} = \\omega^2 A = 10^2 \\times 4 = 400\\text{ cm/s}^2 = 4\\text{ m/s}^2.$$",
                "lab_params": {
                    "apparatus": "horizontal",
                    "viewFocus": "graph",
                    "k": 40,
                    "m": 0.4,
                    "amplitude": 0.04,
                    "phi0Deg": 0,
                    "damping": False,
                    "speed": 1,
                },
            },
            {
                "source_label": "Cơ bản · Viết phương trình vận tốc và gia tốc",
                "prompt_markdown": "Một con lắc lò xo dao động điều hoà theo phương trình $x = 5\\cos\\left(4\\pi t + \\frac{\\pi}{6}\\right)\\text{ (cm)}$. Viết phương trình vận tốc $v(t)$, gia tốc $a(t)$ và tính giá trị của $v, a$ tại thời điểm $t = 0$.",
                "hint_markdown": "Dùng $v = -\\omega A\\sin(\\omega t + \\varphi)$ và $a = -\\omega^2 A\\cos(\\omega t + \\varphi)$.",
                "solution_markdown": "- Phương trình vận tốc:\n$$v = -20\\pi\\sin\\left(4\\pi t + \\frac{\\pi}{6}\\right) = 20\\pi\\cos\\left(4\\pi t + \\frac{2\\pi}{3}\\right)\\text{ (cm/s)}.$$\n- Phương trình gia tốc:\n$$a = -80\\pi^2\\cos\\left(4\\pi t + \\frac{\\pi}{6}\\right)\\text{ (cm/s}^2\\text{)}.$$\n- Tại $t = 0$:\n$$v_0 = -20\\pi\\sin\\left(\\frac{\\pi}{6}\\right) = -10\\pi \\approx -31{,}4\\text{ cm/s},$$\n$$a_0 = -80\\pi^2\\cos\\left(\\frac{\\pi}{6}\\right) = -40\\pi^2\\sqrt{3} \\approx -683{,}8\\text{ cm/s}^2 \\approx -6{,}84\\text{ m/s}^2.$$",
                "lab_params": {
                    "apparatus": "horizontal",
                    "viewFocus": "graph",
                    "k": 39.48,
                    "m": 0.25,
                    "amplitude": 0.05,
                    "phi0Deg": 30,
                    "damping": False,
                    "speed": 1,
                },
            },
            {
                "source_label": "Thông hiểu · Hệ thức độc lập tìm vận tốc và gia tốc",
                "prompt_markdown": "Một vật dao động điều hoà với biên độ $A = 10\\text{ cm}$ và chu kì $T = 0{,}4\\text{ s}$ (lấy $\\pi^2 \\approx 10$). Khi vật đi qua vị trí có li độ $x = -6\\text{ cm}$, hãy tính tốc độ và gia tốc của vật.",
                "hint_markdown": "Tính $\\omega = 2\\pi/T$, sau đó áp dụng $|v| = \\omega\\sqrt{A^2 - x^2}$ và $a = -\\omega^2 x$.",
                "solution_markdown": "- Tần số góc: $\\omega = \\frac{2\\pi}{T} = \\frac{2\\pi}{0{,}4} = 5\\pi\\text{ rad/s}$.\n- Tốc độ của vật tại $x = -6\\text{ cm}$:\n$$|v| = \\omega\\sqrt{A^2 - x^2} = 5\\pi\\sqrt{10^2 - (-6)^2} = 5\\pi \\cdot 8 = 40\\pi \\approx 125{,}7\\text{ cm/s}.$$\n- Gia tốc của vật:\n$$a = -\\omega^2 x = -(25\\pi^2)(-6) = 150\\pi^2 \\approx 1500\\text{ cm/s}^2 = +15\\text{ m/s}^2.$$",
                "lab_params": {
                    "apparatus": "horizontal",
                    "viewFocus": "graph",
                    "k": 49.35,
                    "m": 0.2,
                    "amplitude": 0.1,
                    "phi0Deg": 0,
                    "damping": False,
                    "speed": 1,
                },
            },
            {
                "source_label": "Thông hiểu · Xác định biên độ và chu kì từ vmax, amax",
                "prompt_markdown": "Một thanh rung chuẩn tần số dao động điều hoà có tốc độ cực đại $v_{\\max} = 60\\text{ cm/s}$ và gia tốc cực đại $a_{\\max} = 12\\text{ m/s}^2$. Tính tần số góc $\\omega$, chu kì $T$ và biên độ $A$ của thanh rung.",
                "hint_markdown": "Đổi $a_{\\max}$ về cùng đơn vị $\\text{cm/s}^2$, rồi lập tỉ số $\\omega = a_{\\max}/v_{\\max}$.",
                "solution_markdown": "- Đổi đơn vị: $a_{\\max} = 12\\text{ m/s}^2 = 1200\\text{ cm/s}^2$.\n- Tần số góc:\n$$\\omega = \\frac{a_{\\max}}{v_{\\max}} = \\frac{1200}{60} = 20\\text{ rad/s}.$$\n- Chu kì:\n$$T = \\frac{2\\pi}{\\omega} = \\frac{2\\pi}{20} = \\frac{\\pi}{10} \\approx 0{,}314\\text{ s}.$$\n- Biên độ:\n$$A = \\frac{v_{\\max}}{\\omega} = \\frac{60}{20} = 3\\text{ cm}.$$",
            },
            {
                "source_label": "Vận dụng · Xác định dấu vận tốc và tính chất nhanh/chậm dần",
                "prompt_markdown": "Một chất điểm dao động điều hoà với biên độ $A = 8\\text{ cm}$, tần số góc $\\omega = 5\\text{ rad/s}$. Tại thời điểm $t$, chất điểm có li độ $x = +4\\sqrt{3}\\text{ cm}$ và đang chuyển động chậm dần. Xác định giá trị (kèm dấu) của vận tốc $v$ và gia tốc $a$ lúc đó.",
                "hint_markdown": "Vật chuyển động chậm dần khi đi từ VTCB ra biên. Với $x > 0$, vật đang đi về biên dương nên $v > 0$.",
                "solution_markdown": "- Gia tốc tại $x = +4\\sqrt{3}\\text{ cm}$:\n$$a = -\\omega^2 x = -25 \\cdot 4\\sqrt{3} = -100\\sqrt{3} \\approx -173{,}2\\text{ cm/s}^2.$$\n- Vì chất điểm đang chuyển động **chậm dần** nên $v$ và $a$ trái dấu (vật đang đi từ VTCB ra biên dương), suy ra $v > 0$.\n- Giá trị vận tốc:\n$$v = +\\omega\\sqrt{A^2 - x^2} = +5\\sqrt{8^2 - (4\\sqrt{3})^2} = 5\\sqrt{64 - 48} = +20\\text{ cm/s}.$$",
                "lab_params": {
                    "apparatus": "horizontal",
                    "viewFocus": "graph",
                    "k": 10,
                    "m": 0.4,
                    "amplitude": 0.08,
                    "phi0Deg": -30,
                    "damping": False,
                    "speed": 1,
                },
            },
            {
                "source_label": "Vận dụng · Lập phương trình li độ từ đồ thị vận tốc",
                "prompt_markdown": "Đồ thị vận tốc $(v - t)$ của một con lắc lò xo là đường hình sin có giá trị cực đại $v_{\\max} = 40\\pi\\text{ cm/s}$. Tại $t = 0$, vận tốc là $v = +20\\pi\\text{ cm/s}$ và đang tăng; đến $t = 0{,}05\\text{ s}$, vận tốc đạt cực đại lần đầu tiên. Viết phương trình li độ $x(t)$ của con lắc.",
                "hint_markdown": "Tìm pha ban đầu $\\varphi_v$ và $\\omega$ từ đồ thị $v(t)$, sau đó suy ra $\\varphi_x = \\varphi_v - \\frac{\\pi}{2}$ và $A = v_{\\max}/\\omega$.",
                "solution_markdown": "- Tại $t = 0$: $v_0 = +\\frac{v_{\\max}}{2}$ và đang tăng nên pha ban đầu của vận tốc là $\\varphi_v = -\\frac{\\pi}{3}\\text{ rad}$.\n- Để tăng tới cực đại ($\\Phi_v = 0$) lần đầu tiên, pha vận tốc quét góc $\\Delta\\Phi = \\frac{\\pi}{3}\\text{ rad}$ trong $0{,}05\\text{ s}$:\n$$\\omega = \\frac{\\pi/3}{0{,}05} = \\frac{20\\pi}{3}\\text{ rad/s}.$$\n- Biên độ dao động:\n$$A = \\frac{v_{\\max}}{\\omega} = \\frac{40\\pi}{20\\pi/3} = 6\\text{ cm}.$$\n- Vì li độ $x$ trễ pha $\\frac{\\pi}{2}$ so với vận tốc $v$:\n$$\\varphi_x = \\varphi_v - \\frac{\\pi}{2} = -\\frac{\\pi}{3} - \\frac{\\pi}{2} = -\\frac{5\\pi}{6}\\text{ rad}.$$\n- Phương trình li độ:\n$$x = 6\\cos\\left(\\frac{20\\pi}{3}t - \\frac{5\\pi}{6}\\right)\\text{ (cm)}.$$",
            },
            {
                "source_label": "Vận dụng cao · Hệ thức độc lập (v, a) tại hai thời điểm",
                "prompt_markdown": "Một vật dao động điều hoà: tại thời điểm $t_1$, vật có vận tốc $v_1 = 30\\text{ cm/s}$ và gia tốc $a_1 = 4\\text{ m/s}^2$; tại thời điểm $t_2$, vật có vận tốc $v_2 = 40\\text{ cm/s}$ và gia tốc $a_2 = 3\\text{ m/s}^2$. Tính tần số góc $\\omega$ và biên độ $A$ của dao động.",
                "hint_markdown": "Từ $\\omega^2 v^2 + a^2 = \\omega^4 A^2$, viết phương trình cho hai thời điểm rồi trừ vế theo vế để khử $A$.",
                "solution_markdown": "- Đổi đơn vị: $a_1 = 400\\text{ cm/s}^2$, $a_2 = 300\\text{ cm/s}^2$.\n- Từ hệ thức độc lập $\\frac{v^2}{\\omega^2} + \\frac{a^2}{\\omega^4} = A^2 \\Leftrightarrow \\omega^2 v^2 + a^2 = \\omega^4 A^2$, viết cho hai thời điểm rồi trừ vế theo vế:\n$$\\omega^2(v_2^2 - v_1^2) = a_1^2 - a_2^2 \\Rightarrow \\omega^2(40^2 - 30^2) = 400^2 - 300^2$$\n$$700\\omega^2 = 70000 \\Rightarrow \\omega^2 = 100 \\Rightarrow \\omega = 10\\text{ rad/s}.$$\n- Thay vào hệ thức độc lập để tìm $A$:\n$$A = \\sqrt{\\frac{v_1^2}{\\omega^2} + \\frac{a_1^2}{\\omega^4}} = \\sqrt{\\frac{900}{100} + \\frac{160000}{10000}} = \\sqrt{9 + 16} = 5\\text{ cm}.$$",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Trong dao động điều hoà, vận tốc biến thiên điều hoà như thế nào so với li độ?",
                "options": [
                    "Cùng pha với li độ",
                    "Ngược pha với li độ",
                    "Sớm pha $\\frac{\\pi}{2}$ so với li độ",
                    "Trễ pha $\\frac{\\pi}{2}$ so với li độ",
                ],
                "correct_index": 2,
                "explanation_markdown": "$v = \\omega A\\cos(\\omega t + \\varphi + \\pi/2)$, nên vận tốc sớm pha $\\frac{\\pi}{2}$ so với li độ.",
            },
            {
                "prompt_markdown": "Trong dao động điều hoà, gia tốc biến thiên điều hoà như thế nào so với li độ?",
                "options": [
                    "Cùng pha với li độ",
                    "Ngược pha với li độ",
                    "Sớm pha $\\frac{\\pi}{2}$ so với li độ",
                    "Trễ pha $\\frac{\\pi}{2}$ so với li độ",
                ],
                "correct_index": 1,
                "explanation_markdown": "$a = -\\omega^2 x = \\omega^2 A\\cos(\\omega t + \\varphi + \\pi)$, nên gia tốc ngược pha với li độ.",
            },
            {
                "prompt_markdown": "Một vật dao động điều hoà với biên độ $A = 5\\text{ cm}$ và tần số góc $\\omega = 8\\text{ rad/s}$. Tốc độ cực đại của vật là:",
                "options": ["$40\\text{ cm/s}$", "$320\\text{ cm/s}$", "$13\\text{ cm/s}$", "$1{,}6\\text{ cm/s}$"],
                "correct_index": 0,
                "explanation_markdown": "$v_{\\max} = \\omega A = 8 \\times 5 = 40\\text{ cm/s}$.",
            },
            {
                "prompt_markdown": "Tại vị trí biên của dao động điều hoà, phát biểu nào sau đây là **đúng**?",
                "options": [
                    "Vận tốc có độ lớn cực đại, gia tốc bằng $0$.",
                    "Vận tốc bằng $0$, gia tốc có độ lớn cực đại.",
                    "Cả vận tốc và gia tốc đều bằng $0$.",
                    "Cả vận tốc và gia tốc đều có độ lớn cực đại.",
                ],
                "correct_index": 1,
                "explanation_markdown": "Ở hai biên ($|x| = A$), vật đổi chiều chuyển động nên $v = 0$, còn $|a| = \\omega^2 A$ đạt cực đại.",
            },
            {
                "prompt_markdown": "Một vật dao động điều hoà với $\\omega = 10\\text{ rad/s}$. Khi vật ở li độ $x = +3\\text{ cm}$, gia tốc của vật bằng bao nhiêu?",
                "options": ["$+3\\text{ m/s}^2$", "$-3\\text{ m/s}^2$", "$+30\\text{ m/s}^2$", "$-30\\text{ m/s}^2$"],
                "correct_index": 1,
                "explanation_markdown": "$a = -\\omega^2 x = -100 \\times 0{,}03 = -3\\text{ m/s}^2$.",
            },
            {
                "prompt_markdown": "Khi vật dao động điều hoà chuyển động từ vị trí biên về vị trí cân bằng, chuyển động của vật có tính chất gì?",
                "options": [
                    "Nhanh dần đều",
                    "Chậm dần đều",
                    "Nhanh dần (không đều)",
                    "Chậm dần (không đều)",
                ],
                "correct_index": 2,
                "explanation_markdown": "Đi từ biên về VTCB, vận tốc và gia tốc cùng chiều nên chuyển động nhanh dần, nhưng gia tốc thay đổi theo $x$ nên không đều.",
            },
            {
                "prompt_markdown": "Đồ thị biểu diễn mối liên hệ giữa gia tốc $a$ và li độ $x$ trong dao động điều hoà là hình gì?",
                "options": ["Đường tròn", "Đường elip", "Đường parabol", "Đoạn thẳng đi qua gốc toạ độ"],
                "correct_index": 3,
                "explanation_markdown": "Vì $a = -\\omega^2 x$ với $x \\in [-A; A]$ nên đồ thị $(a - x)$ là một đoạn thẳng đi qua gốc toạ độ.",
            },
            {
                "prompt_markdown": "Một vật dao động điều hoà có $v_{\\max} = 50\\text{ cm/s}$ và $a_{\\max} = 5\\text{ m/s}^2$. Biên độ dao động $A$ bằng:",
                "options": ["$2{,}5\\text{ cm}$", "$5\\text{ cm}$", "$10\\text{ cm}$", "$25\\text{ cm}$"],
                "correct_index": 1,
                "explanation_markdown": "$A = \\frac{v_{\\max}^2}{a_{\\max}} = \\frac{0{,}5^2}{5} = 0{,}05\\text{ m} = 5\\text{ cm}$.",
            },
            {
                "prompt_markdown": "Một vật dao động điều hoà với biên độ $A = 5\\text{ cm}$, tần số góc $\\omega = 4\\text{ rad/s}$. Khi vật ở li độ $x = 3\\text{ cm}$, tốc độ của vật là:",
                "options": ["$12\\text{ cm/s}$", "$16\\text{ cm/s}$", "$20\\text{ cm/s}$", "$8\\text{ cm/s}$"],
                "correct_index": 1,
                "explanation_markdown": "$|v| = \\omega\\sqrt{A^2 - x^2} = 4\\sqrt{5^2 - 3^2} = 4 \\times 4 = 16\\text{ cm/s}$.",
            },
            {
                "prompt_markdown": "Trong dao động điều hoà, vectơ gia tốc luôn có đặc điểm nào sau đây?",
                "options": [
                    "Luôn cùng chiều với vectơ vận tốc",
                    "Luôn hướng về vị trí cân bằng",
                    "Luôn hướng ra vị trí biên gần nhất",
                    "Có độ lớn không đổi theo thời gian",
                ],
                "correct_index": 1,
                "explanation_markdown": "Vì $a = -\\omega^2 x$ luôn trái dấu với li độ $x$, vectơ gia tốc luôn hướng về vị trí cân bằng.",
            },
        ],
    },
    # ------------------------------------------------------------------
    # BÀI 4: BÀI TẬP VỀ DAO ĐỘNG ĐIỀU HOÀ (BÀI GHÉP VÀO BÀI 3)
    # ------------------------------------------------------------------
    {
        "id": "phys-11-kntt-bai-04",
        "subject_id": "physics",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương I: Dao động",
        "title": "Bài tập về dao động điều hoà",
        "summary": "Hệ thống phương pháp giải nhanh bài tập động học dao động điều hoà: đường tròn pha, khai thác đồ thị (x–t), (v–t), (a–t), tính thời gian và quãng đường.",
        "sim_type": "spring_pendulum",
        "sim_config": {
            "focusTopic": "osc_practice",
            "apparatus": "horizontal",
            "viewFocus": "graph",
            "k": 63.16,
            "m": 0.4,
            "amplitude": 0.1,
            "phi0Deg": -60,
            "damping": False,
            "speed": 1,
        },
        "sort_order": 4,
        "theory_markdown": r"""#### Dạng 1: Xác định đại lượng đặc trưng và viết phương trình từ đồ thị $(x-t)$, $(v-t)$, $(a-t)$

1. **Bước 1 — Tìm chu kì $T$ và tần số góc $\omega$:** Đo khoảng thời gian giữa hai đỉnh liên tiếp ($T$), giữa hai lần liên tiếp qua $0$ ($T/2$), hoặc từ đỉnh đến vị trí $0$ liền kề ($T/4$), sau đó tính $\omega = \frac{2\pi}{T}$.
2. **Bước 2 — Tìm biên độ $A$:**
   - Từ đồ thị $(x - t)$: đọc trực tiếp $A = x_{\max}$.
   - Từ đồ thị $(v - t)$: đọc $v_{\max} \Rightarrow A = \frac{v_{\max}}{\omega}$.
   - Từ đồ thị $(a - t)$: đọc $a_{\max} \Rightarrow A = \frac{a_{\max}}{\omega^2}$.
3. **Bước 3 — Tìm pha ban đầu $\varphi$ của $x(t)$:**
   - Xác định pha ban đầu của đại lượng cho trên đồ thị ($\varphi_x, \varphi_v$ hoặc $\varphi_a$), sau đó quy đổi về $\varphi_x$:

**Quy đổi pha giữa li độ, vận tốc và gia tốc**

$$\varphi_x = \varphi_v - \frac{\pi}{2} = \varphi_a - \pi$$

![Đồ thị quan hệ li độ, vận tốc và gia tốc](/uploads/phys_diag/bai3_x_v_a.svg)

---

#### Dạng 2: Đường tròn pha tính thời gian và quãng đường

| Chuyển động giữa hai vị trí | Góc quét $\Delta\Phi$ | Thời gian ngắn nhất $\Delta t$ |
| :--- | :---: | :---: |
| Từ $x = 0$ đến $x = \pm\frac{A}{2}$ | $\frac{\pi}{6}$ | $\frac{T}{12}$ |
| Từ $x = 0$ đến $x = \pm\frac{A\sqrt{2}}{2}$ | $\frac{\pi}{4}$ | $\frac{T}{8}$ |
| Từ $x = 0$ đến $x = \pm\frac{A\sqrt{3}}{2}$ | $\frac{\pi}{3}$ | $\frac{T}{6}$ |
| Từ $x = \pm\frac{A}{2}$ đến biên $\pm A$ | $\frac{\pi}{3}$ | $\frac{T}{6}$ |

**Quãng đường cực đại và cực tiểu trong $\Delta t < T/2$**

$$S_{\max} = 2A\sin\left(\frac{\omega\Delta t}{2}\right), \qquad S_{\min} = 2A\left[1 - \cos\left(\frac{\omega\Delta t}{2}\right)\right]$$

> 💡 **Lưu ý giải toán:** Trong mọi khoảng thời gian đúng bằng nửa chu kì ($\Delta t = T/2$), quãng đường vật đi được **luôn bằng $2A$** bất kể vị trí xuất phát.

> 🔬 **Thực tế & Thực hành Lab Sagedawn:** Dùng chế độ *Đường tròn pha* trên Lab, dừng mô phỏng tại các li độ đặc biệt $\pm A/2, \pm A\sqrt{2}/2, \pm A\sqrt{3}/2$ để kiểm chứng góc quét $\Delta\Phi$ tương ứng.

> ✅ **Ghi nhớ cốt lõi:** Quãng đường lớn nhất đạt được khi cung quét đối xứng qua vị trí cân bằng (nơi tốc độ lớn nhất); quãng đường nhỏ nhất đạt được khi cung quét đối xứng qua vị trí biên.
""",
        "exercises": [
            {
                "source_label": "Cơ bản · Tính li độ, vận tốc và gia tốc tại thời điểm t",
                "prompt_markdown": "Một vật dao động điều hoà với phương trình $x = 8\\cos\\left(5\\pi t - \\frac{\\pi}{2}\\right)\\text{ (cm)}$ (lấy $\\pi^2 \\approx 10$). Tính li độ $x$, vận tốc $v$ và gia tốc $a$ của vật tại thời điểm $t = 0{,}1\\text{ s}$.",
                "hint_markdown": "Tính pha dao động $\\Phi = 5\\pi t - \\frac{\\pi}{2}$ tại $t = 0{,}1\\text{ s}$ rồi suy ra $x, v, a$.",
                "solution_markdown": "- Pha dao động tại $t = 0{,}1\\text{ s}$:\n$$\\Phi = 5\\pi \\cdot 0{,}1 - \\frac{\\pi}{2} = \\frac{\\pi}{2} - \\frac{\\pi}{2} = 0\\text{ rad}.$$\n- Li độ: $x = 8\\cos 0 = +8\\text{ cm}$ (vật đang ở biên dương).\n- Vận tốc: $v = -40\\pi\\sin 0 = 0\\text{ cm/s}$.\n- Gia tốc:\n$$a = -\\omega^2 x = -(25\\pi^2)(8) \\approx -25 \\cdot 10 \\cdot 8 = -2000\\text{ cm/s}^2 = -20\\text{ m/s}^2.$$",
                "lab_params": {
                    "apparatus": "horizontal",
                    "viewFocus": "graph",
                    "k": 49.35,
                    "m": 0.2,
                    "amplitude": 0.08,
                    "phi0Deg": -90,
                    "damping": False,
                    "speed": 1,
                },
            },
            {
                "source_label": "Cơ bản · Viết phương trình từ điều kiện ban đầu",
                "prompt_markdown": "Một đầu dò quang học dao động điều hoà với chu kì $T = 0{,}5\\text{ s}$ trên quỹ đạo thẳng dài $16\\text{ cm}$. Chọn gốc thời gian $t = 0$ lúc đầu dò đi qua vị trí có li độ $x = -4\\text{ cm}$ theo chiều dương. Viết phương trình dao động $x(t)$.",
                "hint_markdown": "$A = L/2 = 8\\text{ cm}$, $\\omega = 2\\pi/T$. Với $x_0 = -A/2$ và $v_0 > 0$, chọn $\\varphi < 0$.",
                "solution_markdown": "- Biên độ: $A = \\frac{16}{2} = 8\\text{ cm}$.\n- Tần số góc: $\\omega = \\frac{2\\pi}{T} = \\frac{2\\pi}{0{,}5} = 4\\pi\\text{ rad/s}$.\n- Tại $t = 0$: $\\cos\\varphi = \\frac{-4}{8} = -\\frac{1}{2}$, vật đi theo chiều dương ($v_0 > 0$) nên $\\varphi = -\\frac{2\\pi}{3}\\text{ rad}$.\n- Phương trình dao động:\n$$x = 8\\cos\\left(4\\pi t - \\frac{2\\pi}{3}\\right)\\text{ (cm)}.$$",
                "lab_params": {
                    "apparatus": "horizontal",
                    "viewFocus": "phase",
                    "k": 39.48,
                    "m": 0.25,
                    "amplitude": 0.08,
                    "phi0Deg": -120,
                    "damping": False,
                    "speed": 1,
                },
            },
            {
                "source_label": "Thông hiểu · Lập phương trình từ đồ thị gia tốc (a–t)",
                "prompt_markdown": "Đồ thị gia tốc theo thời gian $(a - t)$ của một con lắc lò xo là đường hình sin có biên độ gia tốc $a_{\\max} = 8\\text{ m/s}^2$. Tại $t = 0$, gia tốc đạt cực tiểu $a = -8\\text{ m/s}^2$; đến $t = 0{,}25\\text{ s}$, gia tốc đạt cực đại $a = +8\\text{ m/s}^2$ lần đầu tiên. Lấy $\\pi^2 \\approx 10$. Xác định tần số góc $\\omega$, biên độ $A$ và viết phương trình li độ $x(t)$.",
                "hint_markdown": "Từ cực tiểu đến cực đại mất $T/2$. Khi $a = -a_{\\max}$ thì li độ ở biên dương $x = +A$.",
                "solution_markdown": "- Thời gian từ cực tiểu đến cực đại của gia tốc là nửa chu kì:\n$$\\frac{T}{2} = 0{,}25\\text{ s} \\Rightarrow T = 0{,}5\\text{ s} \\Rightarrow \\omega = \\frac{2\\pi}{0{,}5} = 4\\pi\\text{ rad/s}.$$\n- Biên độ dao động:\n$$A = \\frac{a_{\\max}}{\\omega^2} = \\frac{8}{16\\pi^2} \\approx \\frac{8}{160} = 0{,}05\\text{ m} = 5\\text{ cm}.$$\n- Tại $t = 0$, $a = -a_{\\max}$ và vì $a = -\\omega^2 x$ nên $x_0 = +A$, suy ra $\\varphi = 0$.\n- Phương trình li độ:\n$$x = 5\\cos(4\\pi t)\\text{ (cm)}.$$",
            },
            {
                "source_label": "Vận dụng · Thời gian ngắn nhất đi giữa hai li độ",
                "prompt_markdown": "Một chất điểm dao động điều hoà với chu kì $T = 1{,}2\\text{ s}$ và biên độ $A = 10\\text{ cm}$. Tính khoảng thời gian ngắn nhất để chất điểm đi từ vị trí có li độ $x_1 = -5\\text{ cm}$ đến vị trí có li độ $x_2 = +5\\sqrt{3}\\text{ cm}$.",
                "hint_markdown": "Tách thành hai đoạn qua vị trí cân bằng $O$: từ $-A/2 \\to 0$ (mất $T/12$) và từ $0 \\to +A\\sqrt{3}/2$ (mất $T/6$).",
                "solution_markdown": "- Trên đường tròn pha, hành trình ngắn nhất đi qua vị trí cân bằng theo chiều dương (nửa dưới đường tròn):\n  - $x_1 = -5\\text{ cm} = -\\frac{A}{2}$ ứng với góc pha $\\Phi_1 = -\\frac{2\\pi}{3}$.\n  - $x_2 = +5\\sqrt{3}\\text{ cm} = +\\frac{A\\sqrt{3}}{2}$ ứng với góc pha $\\Phi_2 = -\\frac{\\pi}{6}$.\n- Góc quét ngắn nhất: $\\Delta\\Phi = \\Phi_2 - \\Phi_1 = -\\frac{\\pi}{6} - \\left(-\\frac{2\\pi}{3}\\right) = \\frac{\\pi}{2}\\text{ rad}$.\n- Thời gian ngắn nhất:\n$$\\Delta t = \\frac{\\Delta\\Phi}{2\\pi}T = \\frac{T}{4} = \\frac{1{,}2}{4} = 0{,}3\\text{ s}.$$",
                "lab_params": {
                    "apparatus": "horizontal",
                    "viewFocus": "phase",
                    "k": 9.87,
                    "m": 0.36,
                    "amplitude": 0.1,
                    "phi0Deg": -120,
                    "damping": False,
                    "speed": 1,
                },
            },
            {
                "source_label": "Vận dụng · Quãng đường và tốc độ trung bình trong nửa chu kì",
                "prompt_markdown": "Một vật dao động điều hoà theo phương trình $x = 6\\cos\\left(2\\pi t - \\frac{\\pi}{3}\\right)\\text{ (cm)}$. Tính quãng đường đi được và tốc độ trung bình của vật trong khoảng thời gian từ $t_1 = 0$ đến $t_2 = 0{,}5\\text{ s}$.",
                "hint_markdown": "So sánh khoảng thời gian $\\Delta t = t_2 - t_1$ với chu kì $T$.",
                "solution_markdown": "- Chu kì dao động: $T = \\frac{2\\pi}{2\\pi} = 1\\text{ s}$.\n- Khoảng thời gian khảo sát: $\\Delta t = 0{,}5 - 0 = 0{,}5\\text{ s} = \\frac{T}{2}$.\n- Trong đúng nửa chu kì, vật luôn đi được quãng đường:\n$$S = 2A = 2 \\times 6 = 12\\text{ cm}.$$\n- Tốc độ trung bình:\n$$v_{\\text{tb}} = \\frac{S}{\\Delta t} = \\frac{12}{0{,}5} = 24\\text{ cm/s}.$$",
            },
            {
                "source_label": "Vận dụng cao · Quãng đường và tốc độ trung bình cực đại",
                "prompt_markdown": "Một vật dao động điều hoà với biên độ $A = 12\\text{ cm}$ và chu kì $T = 0{,}6\\text{ s}$. Tính quãng đường lớn nhất $S_{\\max}$ và tốc độ trung bình lớn nhất mà vật có thể đạt được trong khoảng thời gian $\\Delta t = 0{,}2\\text{ s}$.",
                "hint_markdown": "Tính góc quét $\\Delta\\Phi = \\frac{2\\pi\\Delta t}{T}$ và áp dụng $S_{\\max} = 2A\\sin(\\Delta\\Phi/2)$.",
                "solution_markdown": "- Góc quét trong thời gian $\\Delta t = 0{,}2\\text{ s}$:\n$$\\Delta\\Phi = \\frac{2\\pi\\Delta t}{T} = \\frac{2\\pi \\cdot 0{,}2}{0{,}6} = \\frac{2\\pi}{3}\\text{ rad}.$$\n- Quãng đường lớn nhất (đối xứng qua vị trí cân bằng):\n$$S_{\\max} = 2A\\sin\\left(\\frac{\\Delta\\Phi}{2}\\right) = 2 \\cdot 12 \\cdot \\sin\\left(\\frac{\\pi}{3}\\right) = 12\\sqrt{3}\\text{ cm} \\approx 20{,}78\\text{ cm}.$$\n- Tốc độ trung bình lớn nhất:\n$$v_{\\text{tb max}} = \\frac{S_{\\max}}{\\Delta t} = \\frac{12\\sqrt{3}}{0{,}2} = 60\\sqrt{3} \\approx 103{,}9\\text{ cm/s}.$$",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Khoảng thời gian ngắn nhất để một vật dao động điều hoà đi từ vị trí cân bằng đến vị trí có li độ $x = +\\frac{A}{2}$ là:",
                "options": ["$\\frac{T}{12}$", "$\\frac{T}{8}$", "$\\frac{T}{6}$", "$\\frac{T}{4}$"],
                "correct_index": 0,
                "explanation_markdown": "Góc quét trên đường tròn pha từ $x = 0$ đến $x = A/2$ là $\\frac{\\pi}{6}$, tương ứng $\\Delta t = \\frac{\\pi/6}{2\\pi}T = \\frac{T}{12}$.",
            },
            {
                "prompt_markdown": "Khoảng thời gian ngắn nhất để một vật dao động điều hoà đi từ vị trí $x = +\\frac{A}{2}$ đến vị trí biên dương $x = +A$ là:",
                "options": ["$\\frac{T}{12}$", "$\\frac{T}{8}$", "$\\frac{T}{6}$", "$\\frac{T}{3}$"],
                "correct_index": 2,
                "explanation_markdown": "Góc quét từ $\\frac{\\pi}{3}$ về $0$ là $\\frac{\\pi}{3}$, tương ứng $\\Delta t = \\frac{T}{6}$.",
            },
            {
                "prompt_markdown": "Một vật dao động điều hoà có chu kì $T$ và biên độ $A$. Tốc độ trung bình của vật trong một chu kì là:",
                "options": ["$\\frac{2A}{T}$", "$\\frac{4A}{T}$", "$\\frac{\\pi A}{T}$", "$0$"],
                "correct_index": 1,
                "explanation_markdown": "Trong một chu kì, quãng đường $S = 4A$ nên tốc độ trung bình $v_{\\text{tb}} = \\frac{4A}{T}$.",
            },
            {
                "prompt_markdown": "Trong khoảng thời gian $\\Delta t = \\frac{T}{6}$, quãng đường lớn nhất mà vật dao động điều hoà biên độ $A$ có thể đi được là:",
                "options": ["$\\frac{A}{2}$", "$A$", "$A\\sqrt{2}$", "$A\\sqrt{3}$"],
                "correct_index": 1,
                "explanation_markdown": "$\\Delta\\Phi = \\frac{\\pi}{3} \\Rightarrow S_{\\max} = 2A\\sin\\left(\\frac{\\pi}{6}\\right) = A$.",
            },
            {
                "prompt_markdown": "Đồ thị vận tốc $(v - t)$ của một vật dao động điều hoà cắt trục thời gian tại $t_1 = 0{,}1\\text{ s}$ và lần tiếp theo tại $t_2 = 0{,}4\\text{ s}$. Chu kì dao động của vật là:",
                "options": ["$0{,}3\\text{ s}$", "$0{,}6\\text{ s}$", "$0{,}8\\text{ s}$", "$1{,}2\\text{ s}$"],
                "correct_index": 1,
                "explanation_markdown": "Hai lần liên tiếp vận tốc bằng $0$ cách nhau nửa chu kì: $\\frac{T}{2} = 0{,}4 - 0{,}1 = 0{,}3\\text{ s} \\Rightarrow T = 0{,}6\\text{ s}$.",
            },
            {
                "prompt_markdown": "Một vật dao động điều hoà với $x = 10\\cos(2\\pi t)\\text{ (cm)}$. Trong khoảng thời gian $\\Delta t = 0{,}5\\text{ s}$ kể từ bất kì thời điểm nào, vật luôn đi được quãng đường là:",
                "options": ["$10\\text{ cm}$", "$20\\text{ cm}$", "$40\\text{ cm}$", "Phụ thuộc vào thời điểm ban đầu"],
                "correct_index": 1,
                "explanation_markdown": "Chu kì $T = 1\\text{ s}$, nên $\\Delta t = 0{,}5\\text{ s} = T/2$. Trong nửa chu kì, vật luôn đi được $S = 2A = 20\\text{ cm}$.",
            },
            {
                "prompt_markdown": "Khi một vật dao động điều hoà có li độ $x = +\\frac{A\\sqrt{2}}{2}$ thì tốc độ của vật bằng bao nhiêu lần $v_{\\max}$?",
                "options": ["$\\frac{1}{2}$", "$\\frac{\\sqrt{2}}{2}$", "$\\frac{\\sqrt{3}}{2}$", "$1$"],
                "correct_index": 1,
                "explanation_markdown": "$|v| = v_{\\max}\\sqrt{1 - (x/A)^2} = v_{\\max}\\sqrt{1 - 1/2} = \\frac{\\sqrt{2}}{2}v_{\\max}$.",
            },
            {
                "prompt_markdown": "Trong một chu kì dao động điều hoà, số lần vật đi qua vị trí có li độ $x = +\\frac{A}{2}$ (không phân biệt chiều chuyển động) là:",
                "options": ["$1$ lần", "$2$ lần", "$3$ lần", "$4$ lần"],
                "correct_index": 1,
                "explanation_markdown": "Trong mỗi chu kì, vật đi qua mọi vị trí trong khoảng $(-A; A)$ đúng $2$ lần ($1$ lần theo chiều dương và $1$ lần theo chiều âm).",
            },
        ],
    },
    # ------------------------------------------------------------------
    # BÀI 5: ĐỘNG NĂNG, THẾ NĂNG VÀ SỰ CHUYỂN HOÁ NĂNG LƯỢNG
    # ------------------------------------------------------------------
    {
        "id": "phys-11-kntt-bai-05",
        "subject_id": "physics",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương I: Dao động",
        "title": "Động năng, thế năng và sự chuyển hoá năng lượng trong dao động điều hoà",
        "summary": "Biểu thức động năng, thế năng, định luật bảo toàn cơ năng trong dao động điều hoà, đồ thị năng lượng và ứng dụng cho con lắc lò xo, con lắc đơn.",
        "sim_type": "spring_pendulum",
        "sim_config": {
            "apparatus": "horizontal",
            "viewFocus": "energy",
            "k": 40,
            "m": 0.25,
            "amplitude": 0.1,
            "phi0Deg": 0,
            "damping": False,
            "speed": 1,
        },
        "sort_order": 5,
        "theory_markdown": r"""### I. Mục tiêu bài học (Chuẩn GDPT 2018)

- Viết được biểu thức động năng $W_{\text{đ}}$, thế năng $W_t$ và cơ năng $W$ của vật dao động điều hoà; nêu được đơn vị đo chuẩn (Jun, $\text{J}$).
- Phân tích được sự chuyển hoá qua lại giữa động năng và thế năng, sự bảo toàn cơ năng khi bỏ qua ma sát.
- Đọc và giải thích được đồ thị $(W_{\text{đ}}, W_t)$ theo li độ $x$ và theo thời gian $t$; nhận biết tần số biến thiên của năng lượng là $2f$.
- Áp dụng được công thức chu kì và cơ năng cho hai hệ dao động điển hình: con lắc lò xo và con lắc đơn (góc nhỏ).

---

### 1. Động năng, thế năng và cơ năng trong dao động điều hoà

Xét một vật khối lượng $m$ dao động điều hoà với tần số góc $\omega$ và biên độ $A$:

**Biểu thức động năng của vật dao động điều hoà**

$$W_{\text{đ}} = \frac{1}{2}mv^2 = \frac{1}{2}m\omega^2(A^2 - x^2) = \frac{1}{2}m\omega^2 A^2\sin^2(\omega t + \varphi)$$

**Biểu thức thế năng của vật dao động điều hoà**

$$W_t = \frac{1}{2}m\omega^2 x^2 = \frac{1}{2}m\omega^2 A^2\cos^2(\omega t + \varphi)$$

**Định luật bảo toàn cơ năng trong dao động điều hoà**

$$W = W_{\text{đ}} + W_t = \frac{1}{2}m\omega^2 A^2 = \frac{1}{2}mv_{\max}^2 = \text{hằng số}$$

![Đồ thị chuyển hóa động năng và thế năng](/uploads/phys_diag/bai5_conang.svg)

---

### 2. Sự chuyển hoá năng lượng và quy luật biến thiên

- Khi vật đi từ **biên về vị trí cân bằng**: thế năng giảm dần, động năng tăng dần (thế năng chuyển hoá thành động năng). Tại VTCB ($x = 0$), $W_t = 0$ và $W_{\text{đ}} = W$.
- Khi vật đi từ **vị trí cân bằng ra biên**: động năng giảm dần, thế năng tăng dần. Tại hai biên ($x = \pm A$), $W_{\text{đ}} = 0$ và $W_t = W$.
- Vì $\cos^2\alpha = \frac{1 + \cos 2\alpha}{2}$ và $\sin^2\alpha = \frac{1 - \cos 2\alpha}{2}$, nên **động năng và thế năng biến thiên tuần hoàn với tần số góc $\omega' = 2\omega$, tần số $f' = 2f$ và chu kì $T' = \frac{T}{2}$**.
- Trong một chu kì $T$, có $4$ thời điểm động năng bằng thế năng ($W_{\text{đ}} = W_t = \frac{W}{2}$ tại $x = \pm\frac{A\sqrt{2}}{2}$), cách đều nhau $\Delta t = \frac{T}{4}$.

> 💡 **Lưu ý giải toán:** Khi tính cơ năng $W$ theo đơn vị Jun ($\text{J}$), bắt buộc đổi khối lượng $m$ về $\text{kg}$, li độ $x$ và biên độ $A$ về $\text{m}$, vận tốc $v$ về $\text{m/s}$.

---

### 3. Con lắc lò xo và con lắc đơn

| Hệ dao động | Tần số góc $\omega$ | Chu kì $T$ | Cơ năng $W$ |
| :--- | :---: | :---: | :---: |
| Con lắc lò xo ($k, m$) | $\omega = \sqrt{\frac{k}{m}}$ | $T = 2\pi\sqrt{\frac{m}{k}}$ | $W = \frac{1}{2}kA^2$ |
| Con lắc đơn góc nhỏ ($\ell, g, \alpha_0$) | $\omega = \sqrt{\frac{g}{\ell}}$ | $T = 2\pi\sqrt{\frac{\ell}{g}}$ | $W = \frac{1}{2}mg\ell\alpha_0^2 = \frac{1}{2}m\omega^2 s_0^2$ |

> 🔬 **Thực tế & Thực hành Lab Sagedawn:** Mở chế độ *Năng lượng* trên Lab Sagedawn để quan sát đồng thời cột động năng, cột thế năng và đường nằm ngang biểu diễn cơ năng $W$ không đổi; thử tăng biên độ $A$ lên $2$ lần để thấy cơ năng tăng lên $4$ lần.

> ✅ **Ghi nhớ cốt lõi:** Cơ năng dao động điều hoà tỉ lệ thuận với **bình phương biên độ** ($W \propto A^2$) và không thay đổi theo thời gian khi bỏ qua ma sát.
""",
        "exercises": [
            {
                "source_label": "Cơ bản · Tính tần số góc và cơ năng con lắc lò xo",
                "prompt_markdown": "Một con lắc lò xo gồm vật nặng khối lượng $m = 200\\text{ g}$ gắn vào lò xo có độ cứng $k = 80\\text{ N/m}$, dao động điều hoà với biên độ $A = 5\\text{ cm}$. Tính tần số góc $\\omega$ và cơ năng $W$ của con lắc.",
                "hint_markdown": "Đổi $m = 0{,}2\\text{ kg}$, $A = 0{,}05\\text{ m}$ rồi áp dụng $\\omega = \\sqrt{k/m}$ và $W = \\frac{1}{2}kA^2$.",
                "solution_markdown": "- Đổi đơn vị: $m = 0{,}2\\text{ kg}$; $A = 0{,}05\\text{ m}$.\n- Tần số góc:\n$$\\omega = \\sqrt{\\frac{k}{m}} = \\sqrt{\\frac{80}{0{,}2}} = \\sqrt{400} = 20\\text{ rad/s}.$$\n- Cơ năng của con lắc:\n$$W = \\frac{1}{2}kA^2 = \\frac{1}{2} \\cdot 80 \\cdot (0{,}05)^2 = 0{,}1\\text{ J}.$$",
                "lab_params": {
                    "apparatus": "horizontal",
                    "viewFocus": "energy",
                    "k": 80,
                    "m": 0.2,
                    "amplitude": 0.05,
                    "phi0Deg": 0,
                    "damping": False,
                    "speed": 1,
                },
            },
            {
                "source_label": "Cơ bản · Tính động năng và thế năng tại li độ x",
                "prompt_markdown": "Một con lắc lò xo có độ cứng $k = 50\\text{ N/m}$ dao động điều hoà với biên độ $A = 10\\text{ cm}$. Tính cơ năng $W$, thế năng $W_t$ và động năng $W_{\\text{đ}}$ khi vật đi qua vị trí có li độ $x = -6\\text{ cm}$.",
                "hint_markdown": "Tính $W = \\frac{1}{2}kA^2$, $W_t = \\frac{1}{2}kx^2$ rồi suy ra $W_{\\text{đ}} = W - W_t$.",
                "solution_markdown": "- Cơ năng của con lắc:\n$$W = \\frac{1}{2}kA^2 = 0{,}5 \\cdot 50 \\cdot (0{,}1)^2 = 0{,}25\\text{ J}.$$\n- Thế năng tại $x = -0{,}06\\text{ m}$:\n$$W_t = \\frac{1}{2}kx^2 = 0{,}5 \\cdot 50 \\cdot (-0{,}06)^2 = 0{,}09\\text{ J}.$$\n- Động năng tại vị trí đó:\n$$W_{\\text{đ}} = W - W_t = 0{,}25 - 0{,}09 = 0{,}16\\text{ J}.$$",
                "lab_params": {
                    "apparatus": "horizontal",
                    "viewFocus": "energy",
                    "k": 50,
                    "m": 0.5,
                    "amplitude": 0.1,
                    "phi0Deg": 0,
                    "damping": False,
                    "speed": 1,
                },
            },
            {
                "source_label": "Thông hiểu · Xác định li độ theo tỉ số thế năng và động năng",
                "prompt_markdown": "Một vật dao động điều hoà với biên độ $A = 8\\text{ cm}$. Xác định các vị trí li độ $x$ mà tại đó thế năng bằng $3$ lần động năng ($W_t = 3W_{\\text{đ}}$).",
                "hint_markdown": "Thay $W_{\\text{đ}} = W - W_t$ để tìm tỉ số $W_t/W = x^2/A^2$.",
                "solution_markdown": "- Ta có $W = W_t + W_{\\text{đ}}$ và $W_t = 3W_{\\text{đ}} \\Rightarrow W_{\\text{đ}} = \\frac{W_t}{3}$.\n- Suy ra $W = W_t + \\frac{W_t}{3} = \\frac{4}{3}W_t \\Rightarrow \\frac{W_t}{W} = \\frac{3}{4}$.\n- Vì $\\frac{W_t}{W} = \\frac{x^2}{A^2}$ nên:\n$$x = \\pm\\frac{A\\sqrt{3}}{2} = \\pm 4\\sqrt{3}\\text{ cm} \\approx \\pm 6{,}93\\text{ cm}.$$",
            },
            {
                "source_label": "Thông hiểu · Khoảng thời gian giữa hai lần Wđ = Wt",
                "prompt_markdown": "Một con lắc lò xo có vật nặng khối lượng $m = 0{,}4\\text{ kg}$ dao động điều hoà với cơ năng $W = 0{,}32\\text{ J}$. Biết khoảng thời gian ngắn nhất giữa hai lần liên tiếp động năng bằng thế năng là $\\Delta t = 0{,}1\\text{ s}$. Tính chu kì $T$, tần số góc $\\omega$ và biên độ $A$ (lấy $\\pi^2 \\approx 10$).",
                "hint_markdown": "Hai lần liên tiếp $W_{\\text{đ}} = W_t$ cách nhau $\\frac{T}{4}$. Sau đó dùng $W = \\frac{1}{2}m\\omega^2 A^2$.",
                "solution_markdown": "- Chu kì dao động: $\\frac{T}{4} = 0{,}1\\text{ s} \\Rightarrow T = 0{,}4\\text{ s}$.\n- Tần số góc: $\\omega = \\frac{2\\pi}{0{,}4} = 5\\pi\\text{ rad/s}$.\n- Từ biểu thức cơ năng $W = \\frac{1}{2}m\\omega^2 A^2$:\n$$0{,}32 = 0{,}5 \\cdot 0{,}4 \\cdot 25\\pi^2 \\cdot A^2 \\approx 0{,}2 \\cdot 250 \\cdot A^2 = 50A^2$$\n$$\\Rightarrow A^2 = 0{,}0064 \\Rightarrow A = 0{,}08\\text{ m} = 8\\text{ cm}.$$",
                "lab_params": {
                    "apparatus": "horizontal",
                    "viewFocus": "energy",
                    "k": 98.7,
                    "m": 0.4,
                    "amplitude": 0.08,
                    "phi0Deg": 0,
                    "damping": False,
                    "speed": 1,
                },
            },
            {
                "source_label": "Vận dụng · Chu kì và cơ năng con lắc đơn",
                "prompt_markdown": "Một con lắc đơn có dây treo dài $\\ell = 1{,}0\\text{ m}$ và quả cầu nhỏ khối lượng $m = 100\\text{ g}$ dao động điều hoà tại nơi có $g = 9{,}8\\text{ m/s}^2$ với biên độ góc $\\alpha_0 = 0{,}1\\text{ rad}$. Tính chu kì $T$, cơ năng $W$ và tốc độ cực đại $v_{\\max}$ của quả cầu khi qua vị trí cân bằng.",
                "hint_markdown": "Áp dụng $T = 2\\pi\\sqrt{\\ell/g}$, $W = \\frac{1}{2}mg\\ell\\alpha_0^2$ và $v_{\\max} = \\sqrt{2W/m}$.",
                "solution_markdown": "- Chu kì dao động:\n$$T = 2\\pi\\sqrt{\\frac{\\ell}{g}} = 2\\pi\\sqrt{\\frac{1{,}0}{9{,}8}} \\approx 2{,}01\\text{ s}.$$\n- Cơ năng dao động (đổi $m = 0{,}1\\text{ kg}$):\n$$W = \\frac{1}{2}mg\\ell\\alpha_0^2 = 0{,}5 \\cdot 0{,}1 \\cdot 9{,}8 \\cdot 1{,}0 \\cdot (0{,}1)^2 = 4{,}9 \\times 10^{-3}\\text{ J} = 4{,}9\\text{ mJ}.$$\n- Tốc độ cực đại tại vị trí cân bằng:\n$$v_{\\max} = \\sqrt{\\frac{2W}{m}} = \\alpha_0\\sqrt{g\\ell} = 0{,}1\\sqrt{9{,}8} \\approx 0{,}313\\text{ m/s}.$$",
                "lab_params": {
                    "apparatus": "pendulum",
                    "viewFocus": "energy",
                    "pendulumLen": 1.0,
                    "pendulumAngleDeg": 6,
                    "gravityG": 9.8,
                    "speed": 1,
                },
            },
            {
                "source_label": "Vận dụng · Khai thác đồ thị thế năng theo li độ (Wt–x)",
                "prompt_markdown": "Đồ thị biểu diễn thế năng $W_t$ theo li độ $x$ của một con lắc lò xo là đường parabol đi qua gốc toạ độ $(0; 0)$ và có hai điểm cực đại ở hai biên là $(-6\\text{ cm}; 0{,}18\\text{ J})$ và $(+6\\text{ cm}; 0{,}18\\text{ J})$. Biết khối lượng vật nặng là $m = 0{,}25\\text{ kg}$. Tính độ cứng $k$, tần số góc $\\omega$ và tốc độ của vật khi thế năng bằng $0{,}055\\text{ J}$.",
                "hint_markdown": "Đọc $A = 6\\text{ cm}$ và $W = 0{,}18\\text{ J}$ từ hai điểm biên của parabol.",
                "solution_markdown": "- Từ hai điểm biên của đồ thị: $A = 0{,}06\\text{ m}$ và $W = 0{,}18\\text{ J}$.\n- Độ cứng lò xo:\n$$k = \\frac{2W}{A^2} = \\frac{2 \\cdot 0{,}18}{0{,}06^2} = 100\\text{ N/m}.$$\n- Tần số góc:\n$$\\omega = \\sqrt{\\frac{k}{m}} = \\sqrt{\\frac{100}{0{,}25}} = 20\\text{ rad/s}.$$\n- Khi $W_t = 0{,}055\\text{ J}$ thì $W_{\\text{đ}} = W - W_t = 0{,}18 - 0{,}055 = 0{,}125\\text{ J}$. Tốc độ của vật:\n$$|v| = \\sqrt{\\frac{2W_{\\text{đ}}}{m}} = \\sqrt{\\frac{2 \\cdot 0{,}125}{0{,}25}} = 1{,}0\\text{ m/s}.$$",
            },
            {
                "source_label": "Vận dụng cao · Cơ năng và lực đàn hồi con lắc lò xo thẳng đứng",
                "prompt_markdown": "Một con lắc lò xo treo thẳng đứng gồm lò xo nhẹ độ cứng $k = 100\\text{ N/m}$ và vật nặng khối lượng $m = 0{,}4\\text{ kg}$ (lấy $g = 10\\text{ m/s}^2$). Kéo vật xuống dưới vị trí cân bằng một đoạn $6\\text{ cm}$ rồi thả nhẹ cho dao động điều hoà.\n1. Tính độ giãn của lò xo tại vị trí cân bằng $\\Delta\\ell_0$ và cơ năng dao động $W$.\n2. Tính lực đàn hồi cực đại và cực tiểu của lò xo trong quá trình dao động.",
                "hint_markdown": "Độ giãn tại VTCB: $\\Delta\\ell_0 = mg/k$. Nếu $A > \\Delta\\ell_0$ thì lò xo có lúc không biến dạng ($F_{\\text{đh min}} = 0$).",
                "solution_markdown": "1. Độ giãn của lò xo tại vị trí cân bằng:\n$$\\Delta\\ell_0 = \\frac{mg}{k} = \\frac{0{,}4 \\cdot 10}{100} = 0{,}04\\text{ m} = 4\\text{ cm}.$$\nKéo xuống $6\\text{ cm}$ rồi thả nhẹ nên biên độ $A = 6\\text{ cm} = 0{,}06\\text{ m}$. Cơ năng dao động:\n$$W = \\frac{1}{2}kA^2 = 0{,}5 \\cdot 100 \\cdot (0{,}06)^2 = 0{,}18\\text{ J}.$$\n\n2. Lực đàn hồi cực đại (ở vị trí thấp nhất):\n$$F_{\\text{đh max}} = k(\\Delta\\ell_0 + A) = 100(0{,}04 + 0{,}06) = 10\\text{ N}.$$\nVì $A = 6\\text{ cm} > \\Delta\\ell_0 = 4\\text{ cm}$, trong quá trình dao động lò xo đi qua vị trí có chiều dài tự nhiên (không biến dạng), nên $F_{\\text{đh min}} = 0\\text{ N}$.",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Khi tăng biên độ của một vật dao động điều hoà lên $3$ lần (giữ nguyên khối lượng và tần số góc) thì cơ năng của vật thay đổi như thế nào?",
                "options": ["Tăng $3$ lần", "Tăng $6$ lần", "Tăng $9$ lần", "Không đổi"],
                "correct_index": 2,
                "explanation_markdown": "Vì $W = \\frac{1}{2}m\\omega^2 A^2 \\propto A^2$, tăng $A$ lên $3$ lần làm cơ năng tăng $3^2 = 9$ lần.",
            },
            {
                "prompt_markdown": "Một vật dao động điều hoà với tần số $f = 5\\text{ Hz}$. Động năng và thế năng của vật biến thiên tuần hoàn với tần số bằng bao nhiêu?",
                "options": ["$2{,}5\\text{ Hz}$", "$5\\text{ Hz}$", "$10\\text{ Hz}$", "$20\\text{ Hz}$"],
                "correct_index": 2,
                "explanation_markdown": "Động năng và thế năng biến thiên tuần hoàn với tần số $f' = 2f = 10\\text{ Hz}$.",
            },
            {
                "prompt_markdown": "Trong dao động điều hoà không ma sát, đại lượng nào sau đây **không đổi** theo thời gian?",
                "options": ["Động năng", "Thế năng", "Cơ năng", "Vận tốc"],
                "correct_index": 2,
                "explanation_markdown": "Khi bỏ qua ma sát, cơ năng $W = W_{\\text{đ}} + W_t$ được bảo toàn theo thời gian.",
            },
            {
                "prompt_markdown": "Tại vị trí cân bằng của dao động điều hoà, phát biểu nào sau đây là **đúng**?",
                "options": [
                    "Động năng cực đại, thế năng bằng $0$.",
                    "Thế năng cực đại, động năng bằng $0$.",
                    "Động năng bằng thế năng.",
                    "Cả động năng và thế năng đều bằng $0$.",
                ],
                "correct_index": 0,
                "explanation_markdown": "Tại $x = 0$, thế năng $W_t = 0$ còn tốc độ đạt $v_{\\max}$ nên động năng cực đại ($W_{\\text{đ}} = W$).",
            },
            {
                "prompt_markdown": "Một con lắc lò xo có độ cứng $k = 100\\text{ N/m}$ dao động điều hoà với biên độ $A = 4\\text{ cm}$. Cơ năng của con lắc là:",
                "options": ["$0{,}04\\text{ J}$", "$0{,}08\\text{ J}$", "$0{,}16\\text{ J}$", "$8\\text{ J}$"],
                "correct_index": 1,
                "explanation_markdown": "$W = \\frac{1}{2}kA^2 = 0{,}5 \\cdot 100 \\cdot (0{,}04)^2 = 0{,}08\\text{ J}$.",
            },
            {
                "prompt_markdown": "Trong dao động điều hoà biên độ $A$, động năng bằng thế năng khi vật ở li độ nào?",
                "options": ["$x = \\pm\\frac{A}{2}$", "$x = \\pm\\frac{A\\sqrt{2}}{2}$", "$x = \\pm\\frac{A\\sqrt{3}}{2}$", "$x = \\pm A$"],
                "correct_index": 1,
                "explanation_markdown": "$W_{\\text{đ}} = W_t \\Rightarrow W_t = \\frac{W}{2} \\Rightarrow x^2 = \\frac{A^2}{2} \\Rightarrow x = \\pm\\frac{A\\sqrt{2}}{2}$.",
            },
            {
                "prompt_markdown": "Khoảng thời gian ngắn nhất giữa hai lần liên tiếp động năng bằng thế năng của một vật dao động điều hoà chu kì $T$ là:",
                "options": ["$\\frac{T}{8}$", "$\\frac{T}{4}$", "$\\frac{T}{2}$", "$T$"],
                "correct_index": 1,
                "explanation_markdown": "Trong một chu kì $T$, có $4$ vị trí cách đều nhau trên đường tròn pha mà $W_{\\text{đ}} = W_t$, nên khoảng cách giữa hai lần liên tiếp là $\\frac{T}{4}$.",
            },
            {
                "prompt_markdown": "Chu kì dao động điều hoà của con lắc đơn chiều dài $\\ell$ tại nơi có gia tốc rơi tự do $g$ là:",
                "options": [
                    "$T = 2\\pi\\sqrt{\\frac{g}{\\ell}}$",
                    "$T = 2\\pi\\sqrt{\\frac{\\ell}{g}}$",
                    "$T = \\frac{1}{2\\pi}\\sqrt{\\frac{\\ell}{g}}$",
                    "$T = \\frac{1}{2\\pi}\\sqrt{\\frac{g}{\\ell}}$",
                ],
                "correct_index": 1,
                "explanation_markdown": "Chu kì con lắc đơn dao động nhỏ là $T = 2\\pi\\sqrt{\\frac{\\ell}{g}}$.",
            },
            {
                "prompt_markdown": "Đồ thị biểu diễn sự phụ thuộc của thế năng $W_t$ vào li độ $x$ trong dao động điều hoà có dạng là:",
                "options": ["Đường thẳng", "Đường hình sin", "Đường parabol có bề lõm hướng lên", "Đường elip"],
                "correct_index": 2,
                "explanation_markdown": "Vì $W_t = \\frac{1}{2}m\\omega^2 x^2$ với hệ số dương, đồ thị $(W_t - x)$ là đường parabol đi qua $(0; 0)$ có bề lõm hướng lên.",
            },
            {
                "prompt_markdown": "Một con lắc lò xo có khối lượng $m = 0{,}1\\text{ kg}$ và độ cứng $k = 40\\text{ N/m}$. Chu kì dao động riêng của con lắc (lấy $\\pi \\approx 3{,}14$) gần nhất với giá trị nào?",
                "options": ["$0{,}16\\text{ s}$", "$0{,}31\\text{ s}$", "$0{,}63\\text{ s}$", "$1{,}26\\text{ s}$"],
                "correct_index": 1,
                "explanation_markdown": "$T = 2\\pi\\sqrt{\\frac{m}{k}} = 2\\pi\\sqrt{\\frac{0{,}1}{40}} = 2\\pi \\cdot 0{,}05 = 0{,}1\\pi \\approx 0{,}314\\text{ s}$.",
            },
        ],
    },
    # ------------------------------------------------------------------
    # BÀI 6: DAO ĐỘNG TẮT DẦN, DAO ĐỘNG CƯỠNG BỨC VÀ CỘNG HƯỞNG
    # ------------------------------------------------------------------
    {
        "id": "phys-11-kntt-bai-06",
        "subject_id": "physics",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương I: Dao động",
        "title": "Dao động tắt dần, dao động cưỡng bức và hiện tượng cộng hưởng",
        "summary": "Nguyên nhân và đặc điểm của dao động tắt dần, dao động duy trì, dao động cưỡng bức và điều kiện xảy ra hiện tượng cộng hưởng cơ trong kĩ thuật và đời sống.",
        "sim_type": "spring_pendulum",
        "sim_config": {
            "apparatus": "resonance",
            "resSubMode": "damped",
            "viewFocus": "model2d",
            "k": 40,
            "m": 0.4,
            "amplitude": 0.1,
            "damping": True,
            "driveFreq": 1.59,
            "speed": 1,
        },
        "sort_order": 6,
        "theory_markdown": r"""### I. Mục tiêu bài học (Chuẩn GDPT 2018)

- Trình bày được khái niệm, nguyên nhân và đặc điểm của dao động tắt dần; nêu được ứng dụng trong bộ giảm xóc ô tô, xe máy và cửa đóng tự động.
- Phân biệt được dao động tự do, dao động duy trì và dao động cưỡng bức dựa trên nguồn cung cấp năng lượng và tần số dao động.
- Phát biểu được điều kiện xảy ra hiện tượng cộng hưởng cơ ($f = f_0$) và giải thích được ảnh hưởng của lực cản môi trường tới độ sắc nét của đỉnh cộng hưởng.
- Đánh giá được các tình huống cộng hưởng có lợi và có hại trong kĩ thuật, xây dựng và đời sống.

---

### 1. Dao động tắt dần và dao động duy trì

- **Dao động tắt dần** là dao động có biên độ và cơ năng **giảm dần theo thời gian**.
  - *Nguyên nhân:* Do lực ma sát và lực cản của môi trường thực hiện công âm, chuyển hoá dần cơ năng thành nhiệt năng.
  - *Quy luật:* Lực cản của môi trường càng lớn thì dao động tắt dần càng nhanh.
  - *Ứng dụng có lợi:* Bộ giảm xóc thuỷ lực trên ô tô, xe máy; bản lề đóng cửa tự động giúp dập tắt dao động nhanh, tránh rung lắc kéo dài.
- **Dao động duy trì** là dao động tắt dần được cung cấp thêm năng lượng đúng bằng phần năng lượng tiêu hao sau mỗi chu kì (nhờ cơ cấu điều khiển bên trong hệ như đồng hồ quả lắc), giữ nguyên **biên độ không đổi** và **tần số đúng bằng tần số riêng $f_0$**.

![Đồ thị dao động tắt dần và đường cong cộng hưởng](/uploads/phys_diag/bai6_conghuong.svg)

---

### 2. Dao động cưỡng bức

**Dao động cưỡng bức** là dao động xảy ra dưới tác dụng của một **ngoại lực biến thiên tuần hoàn** $F = F_0\cos(2\pi f t + \varphi_F)$.

Khi đã ổn định, dao động cưỡng bức có các đặc điểm:
1. Là dao động điều hoà có tần số **đúng bằng tần số $f$ của ngoại lực cưỡng bức** (không phụ thuộc tần số riêng $f_0$).
2. Biên độ dao động cưỡng bức $A$ phụ thuộc vào:
   - Biên độ ngoại lực $F_0$ ($F_0$ càng lớn thì $A$ càng lớn).
   - Lực cản môi trường (lực cản càng nhỏ thì $A$ càng lớn).
   - Độ chênh lệch $|f - f_0|$ giữa tần số ngoại lực và tần số riêng của hệ ($|f - f_0|$ càng nhỏ thì $A$ càng lớn).

---

### 3. Hiện tượng cộng hưởng cơ

Khi tần số của ngoại lực cưỡng bức tiến tới bằng tần số riêng của hệ, biên độ dao động cưỡng bức tăng vọt lên đạt giá trị cực đại — đó là **hiện tượng cộng hưởng**.

**Điều kiện xảy ra hiện tượng cộng hưởng cơ**

$$f = f_0 \Longleftrightarrow T = T_0 \Longleftrightarrow \omega = \omega_0$$

| So sánh ứng dụng cộng hưởng | Ví dụ thực tế | Nguyên tắc xử lí kĩ thuật |
| :--- | :--- | :--- |
| **Cộng hưởng có lợi** | Hộp cộng hưởng đàn ghi-ta, đàn vi-ô-lông; cảm biến cộng hưởng MEMS | Thiết kế tần số riêng khớp với dải tần cần khuếch đại |
| **Cộng hưởng có hại** | Cầu treo rung mạnh khi gió thổi/đoàn người đi đều bước; khung máy giặt rung mạnh khi vắt | Tăng giảm chấn, thay đổi tần số riêng hoặc tránh tốc độ tới hạn |

> 💡 **Lưu ý giải toán:** Khi ma sát môi trường càng nhỏ thì đỉnh đường cong cộng hưởng càng **cao và nhọn**; ngược lại, ma sát lớn làm đỉnh cộng hưởng thấp và bè rộng ra.

> 🔬 **Thực tế & Thực hành Lab Sagedawn:** Trong mô phỏng *Cộng hưởng* trên Lab Sagedawn, chuyển `resSubMode` sang *Cưỡng bức* và điều chỉnh `driveFreq` tiến sát về $f_0 = \frac{1}{2\pi}\sqrt{k/m}$ để quan sát biên độ tăng vọt lên cực đại.

> ✅ **Ghi nhớ cốt lõi:** Dao động duy trì có tần số bằng tần số riêng $f_0$; dao động cưỡng bức có tần số bằng tần số ngoại lực $f$; cộng hưởng xảy ra khi $f = f_0$.
""",
        "exercises": [
            {
                "source_label": "Cơ bản · Phân loại các dạng dao động thực tế",
                "prompt_markdown": "Hãy phân loại các dao động sau thuộc loại **dao động tắt dần**, **dao động duy trì** hay **dao động cưỡng bức** và giải thích ngắn gọn:\n1. Cánh cửa kính có tay co thuỷ lực đóng từ từ về vị trí đóng kín.\n2. Quả lắc đồng hồ treo tường chạy ổn định nhờ dây cót.\n3. Vỏ máy giặt rung lên theo nhịp quay của lồng giặt trong chu trình vắt.",
                "hint_markdown": "Xét xem hệ có chịu ngoại lực tuần hoàn từ bên ngoài hay có cơ cấu bù năng lượng nội tại hay không.",
                "solution_markdown": "1. **Dao động tắt dần:** Tay co thuỷ lực tạo lực cản nhớt lớn để chuyển hoá nhanh cơ năng thành nhiệt, giúp cửa dừng êm mà không đập qua lại.\n2. **Dao động duy trì:** Dây cót thông qua bộ hồi cung cấp năng lượng đúng bằng phần tiêu hao sau mỗi chu kì, giữ biên độ và chu kì riêng không đổi.\n3. **Dao động cưỡng bức:** Lồng giặt quay tạo ngoại lực tuần hoàn tác dụng lên vỏ máy giặt, làm vỏ máy rung với tần số bằng tần số quay của lồng.",
            },
            {
                "source_label": "Cơ bản · Tính tần số riêng và điều kiện cộng hưởng",
                "prompt_markdown": "Một hệ con lắc lò xo gồm vật nặng $m = 0{,}5\\text{ kg}$ và lò xo độ cứng $k = 200\\text{ N/m}$ chịu tác dụng của ngoại lực tuần hoàn $F = F_0\\cos(2\\pi f t)$. Tính tần số riêng $f_0$ của hệ; khi tần số ngoại lực $f$ bằng bao nhiêu thì xảy ra hiện tượng cộng hưởng?",
                "hint_markdown": "Tính $f_0 = \\frac{1}{2\\pi}\\sqrt{\\frac{k}{m}}$ rồi dùng điều kiện cộng hưởng $f = f_0$.",
                "solution_markdown": "- Tần số góc riêng của hệ:\n$$\\omega_0 = \\sqrt{\\frac{k}{m}} = \\sqrt{\\frac{200}{0{,}5}} = 20\\text{ rad/s}.$$\n- Tần số riêng:\n$$f_0 = \\frac{\\omega_0}{2\\pi} = \\frac{20}{2\\pi} = \\frac{10}{\\pi} \\approx 3{,}18\\text{ Hz}.$$\n- Hiện tượng cộng hưởng xảy ra khi $f = f_0 \\approx 3{,}18\\text{ Hz}$.",
                "lab_params": {
                    "apparatus": "resonance",
                    "resSubMode": "forced",
                    "viewFocus": "model2d",
                    "k": 200,
                    "m": 0.5,
                    "amplitude": 0.08,
                    "damping": True,
                    "driveFreq": 3.18,
                    "speed": 1,
                },
            },
            {
                "source_label": "Cơ bản · So sánh biên độ trên đường cong cộng hưởng",
                "prompt_markdown": "Một con lắc lò xo có tần số riêng $f_0 = 4\\text{ Hz}$ lần lượt chịu tác dụng của hai ngoại lực tuần hoàn cùng biên độ $F_0$ nhưng có tần số là $f_1 = 3{,}5\\text{ Hz}$ và $f_2 = 5{,}0\\text{ Hz}$ (trong cùng môi trường). Hãy so sánh biên độ dao động cưỡng bức ổn định $A_1$ và $A_2$ trong hai trường hợp và giải thích.",
                "hint_markdown": "So sánh độ chênh lệch $|f - f_0|$ của hai tần số ngoại lực với tần số riêng $f_0$.",
                "solution_markdown": "- Độ chênh lệch so với tần số riêng $f_0 = 4\\text{ Hz}$:\n$$|f_1 - f_0| = |3{,}5 - 4| = 0{,}5\\text{ Hz}, \\qquad |f_2 - f_0| = |5{,}0 - 4| = 1{,}0\\text{ Hz}.$$\n- Vì $|f_1 - f_0| < |f_2 - f_0|$ (tần số $f_1$ gần tần số riêng $f_0$ hơn), nên theo dạng đường cong cộng hưởng, biên độ dao động ổn định trong trường hợp đầu lớn hơn: **$A_1 > A_2$**.",
            },
            {
                "source_label": "Thông hiểu · Vận tốc tới hạn gây cộng hưởng trên đường bê tông",
                "prompt_markdown": "Hệ treo giảm chấn của một chiếc xe tải nhẹ có chu kì dao động riêng $T_0 = 1{,}2\\text{ s}$. Xe chạy trên một tuyến đường bê tông có các khe giãn nở bố trí cách đều nhau $L = 15\\text{ m}$. Tính vận tốc (theo $\\text{m/s}$ và $\\text{km/h}$) mà tại đó xe bị xóc mạnh nhất.",
                "hint_markdown": "Xe xóc mạnh nhất khi cộng hưởng xảy ra: thời gian xe đi hết một nhịp $L$ đúng bằng $T_0$.",
                "solution_markdown": "- Chu kì tác dụng của các xung lực khi bánh xe đi qua các khe giãn nở là $T = \\frac{L}{v}$.\n- Xe bị xóc mạnh nhất khi xảy ra cộng hưởng ($T = T_0$):\n$$\\frac{L}{v} = T_0 \\Rightarrow v = \\frac{L}{T_0} = \\frac{15}{1{,}2} = 12{,}5\\text{ m/s}.$$\n- Đổi sang $\\text{km/h}$:\n$$v = 12{,}5 \\times 3{,}6 = 45\\text{ km/h}.$$",
                "lab_params": {
                    "apparatus": "resonance",
                    "resSubMode": "forced",
                    "viewFocus": "model2d",
                    "k": 27.4,
                    "m": 1.0,
                    "amplitude": 0.09,
                    "damping": True,
                    "driveFreq": 0.83,
                    "speed": 1,
                },
            },
            {
                "source_label": "Thông hiểu · Phần trăm cơ năng hao hụt trong dao động tắt dần",
                "prompt_markdown": "Một con lắc lò xo có độ cứng $k = 100\\text{ N/m}$ dao động tắt dần chậm trong không khí. Ban đầu kéo vật lệch $A_0 = 10\\text{ cm}$ rồi thả nhẹ. Sau chu kì đầu tiên, biên độ giảm xuống còn $A_1 = 9\\text{ cm}$. Tính phần cơ năng đã chuyển hoá thành nhiệt năng và phần trăm cơ năng hao hụt sau chu kì đầu tiên.",
                "hint_markdown": "Tính $W_0 = \\frac{1}{2}kA_0^2$, $W_1 = \\frac{1}{2}kA_1^2$, rồi tìm $\\Delta W = W_0 - W_1$ và tỉ số $\\Delta W / W_0$.",
                "solution_markdown": "- Cơ năng ban đầu: $W_0 = \\frac{1}{2}kA_0^2 = 0{,}5 \\cdot 100 \\cdot (0{,}1)^2 = 0{,}5\\text{ J}$.\n- Cơ năng sau chu kì đầu tiên: $W_1 = \\frac{1}{2}kA_1^2 = 0{,}5 \\cdot 100 \\cdot (0{,}09)^2 = 0{,}405\\text{ J}$.\n- Phần cơ năng chuyển hoá thành nhiệt:\n$$\\Delta W = W_0 - W_1 = 0{,}5 - 0{,}405 = 0{,}095\\text{ J}.$$\n- Phần trăm cơ năng hao hụt:\n$$H = \\frac{\\Delta W}{W_0} \\times 100\\% = \\frac{0{,}095}{0{,}5} \\times 100\\% = 19\\%.$$",
                "lab_params": {
                    "apparatus": "resonance",
                    "resSubMode": "damped",
                    "viewFocus": "model2d",
                    "k": 100,
                    "m": 0.4,
                    "amplitude": 0.1,
                    "damping": True,
                    "driveFreq": 2.5,
                    "speed": 1,
                },
            },
            {
                "source_label": "Vận dụng · Cộng hưởng khi xách xô nước đi bộ",
                "prompt_markdown": "Một người đi bộ xách một xô nước mà mặt nước trong xô có chu kì dao động tự do là $T_0 = 0{,}75\\text{ s}$. Mỗi bước chân của người đó dài $s = 0{,}6\\text{ m}$. Người đó đi với tốc độ bao nhiêu thì nước trong xô sóng sánh mạnh nhất? Để tránh nước tràn ra ngoài, người đó cần điều chỉnh tốc độ như thế nào?",
                "hint_markdown": "Mỗi bước chân tạo một xung lực kích thích; cộng hưởng xảy ra khi $s/v = T_0$.",
                "solution_markdown": "- Nước sóng sánh mạnh nhất khi chu kì bước chân trùng với chu kì dao động riêng của nước:\n$$\\frac{s}{v} = T_0 \\Rightarrow v = \\frac{s}{T_0} = \\frac{0{,}6}{0{,}75} = 0{,}8\\text{ m/s} = 2{,}88\\text{ km/h}.$$\n- Để tránh cộng hưởng làm nước tràn, người đó chỉ cần đi **nhanh hơn** hoặc **chậm hơn hẳn** tốc độ $0{,}8\\text{ m/s}$ (làm lệch tần số bước chân khỏi $f_0$).",
                "lab_params": {
                    "apparatus": "pendulum",
                    "viewFocus": "model2d",
                    "pendulumLen": 0.14,
                    "pendulumAngleDeg": 10,
                    "gravityG": 9.8,
                    "speed": 1,
                },
            },
            {
                "source_label": "Vận dụng cao · Số lần dao động trước khi dừng hẳn do ma sát khô",
                "prompt_markdown": "Một con lắc lò xo nằm ngang gồm lò xo $k = 50\\text{ N/m}$ và vật nặng $m = 0{,}2\\text{ kg}$ đặt trên mặt phẳng ngang có hệ số ma sát trượt $\\mu = 0{,}05$ (lấy $g = 10\\text{ m/s}^2$). Kéo vật lệch khỏi vị trí lò xo không biến dạng một đoạn $A_0 = 10\\text{ cm}$ rồi thả nhẹ. Tính độ giảm biên độ sau mỗi nửa chu kì và số nửa chu kì vật thực hiện cho đến khi dừng hẳn.",
                "hint_markdown": "Áp dụng bảo toàn năng lượng cho nửa chu kì: $\\frac{1}{2}k(A_0^2 - A_1^2) = \\mu mg(A_0 + A_1) \\Rightarrow \\Delta A_{1/2} = \\frac{2\\mu mg}{k}$.",
                "solution_markdown": "- Xét nửa chu kì đầu tiên từ $A_0$ sang biên đối diện $A_1$, độ giảm cơ năng bằng công của lực ma sát:\n$$\\frac{1}{2}k(A_0^2 - A_1^2) = \\mu mg(A_0 + A_1) \\Rightarrow \\Delta A_{1/2} = A_0 - A_1 = \\frac{2\\mu mg}{k}.$$\n- Thay số:\n$$\\Delta A_{1/2} = \\frac{2 \\cdot 0{,}05 \\cdot 0{,}2 \\cdot 10}{50} = 0{,}004\\text{ m} = 0{,}4\\text{ cm}.$$\n- Số nửa chu kì vật thực hiện cho đến khi dừng hẳn:\n$$N = \\frac{A_0}{\\Delta A_{1/2}} = \\frac{10}{0{,}4} = 25\\text{ nửa chu kì (tức } 12{,}5\\text{ chu kì)}.$$",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Nguyên nhân chủ yếu làm cho dao động cơ trong thực tế bị tắt dần là do:",
                "options": [
                    "Trọng lực tác dụng lên vật",
                    "Lực đàn hồi của lò xo giảm dần",
                    "Lực ma sát và lực cản của môi trường",
                    "Khối lượng vật thay đổi theo thời gian",
                ],
                "correct_index": 2,
                "explanation_markdown": "Lực ma sát và lực cản môi trường sinh công âm làm cơ năng chuyển hoá dần thành nhiệt năng, khiến biên độ giảm dần.",
            },
            {
                "prompt_markdown": "Trong dao động tắt dần, đại lượng nào sau đây giảm liên tục theo thời gian?",
                "options": ["Biên độ và cơ năng", "Khối lượng và độ cứng", "Vận tốc và li độ", "Gia tốc rơi tự do"],
                "correct_index": 0,
                "explanation_markdown": "Dao động tắt dần có biên độ và cơ năng giảm dần theo thời gian (còn li độ, vận tốc đổi dấu liên tục).",
            },
            {
                "prompt_markdown": "Tần số của một dao động cưỡng bức khi đã ổn định bằng:",
                "options": [
                    "Tần số riêng của hệ dao động",
                    "Tần số của ngoại lực cưỡng bức",
                    "Trung bình cộng tần số riêng và tần số ngoại lực",
                    "Hai lần tần số riêng của hệ",
                ],
                "correct_index": 1,
                "explanation_markdown": "Ở giai đoạn ổn định, dao động cưỡng bức luôn có tần số đúng bằng tần số của ngoại lực cưỡng bức.",
            },
            {
                "prompt_markdown": "Hiện tượng cộng hưởng cơ xảy ra khi nào?",
                "options": [
                    "Biên độ ngoại lực bằng biên độ dao động riêng",
                    "Tần số ngoại lực cưỡng bức bằng tần số riêng của hệ",
                    "Lực cản môi trường rất lớn",
                    "Ngoại lực không đổi theo thời gian",
                ],
                "correct_index": 1,
                "explanation_markdown": "Điều kiện cộng hưởng cơ là tần số của ngoại lực cưỡng bức bằng tần số riêng của hệ ($f = f_0$).",
            },
            {
                "prompt_markdown": "Bộ phận giảm xóc trên ô tô và xe máy là ứng dụng thực tế của hiện tượng nào?",
                "options": ["Dao động duy trì", "Hiện tượng cộng hưởng", "Dao động tắt dần", "Dao động tự do không ma sát"],
                "correct_index": 2,
                "explanation_markdown": "Bộ giảm xóc dùng lực cản thuỷ lực để dập tắt nhanh dao động (dao động tắt dần có lợi).",
            },
            {
                "prompt_markdown": "Khi giảm lực cản của môi trường tác dụng lên một hệ dao động cưỡng bức thì đỉnh của đường cong cộng hưởng sẽ thay đổi như thế nào?",
                "options": [
                    "Cao hơn và nhọn hơn",
                    "Thấp hơn và bè rộng hơn",
                    "Dịch chuyển mạnh về tần số $0$",
                    "Không thay đổi",
                ],
                "correct_index": 0,
                "explanation_markdown": "Lực cản càng nhỏ thì biên độ cộng hưởng càng lớn, làm đỉnh đường cong cộng hưởng cao và nhọn hơn.",
            },
            {
                "prompt_markdown": "Một con lắc đơn chiều dài $\\ell = 1\\text{ m}$ (lấy $g = \\pi^2\\text{ m/s}^2$) chịu tác dụng của ngoại lực tuần hoàn $F = F_0\\cos(\\omega t)$. Cộng hưởng xảy ra khi $\\omega$ bằng:",
                "options": ["$0{,}5\\pi\\text{ rad/s}$", "$\\pi\\text{ rad/s}$", "$2\\pi\\text{ rad/s}$", "$4\\pi\\text{ rad/s}$"],
                "correct_index": 1,
                "explanation_markdown": "$\\omega_0 = \\sqrt{\\frac{g}{\\ell}} = \\sqrt{\\frac{\\pi^2}{1}} = \\pi\\text{ rad/s}$. Cộng hưởng khi $\\omega = \\omega_0 = \\pi\\text{ rad/s}$.",
            },
            {
                "prompt_markdown": "Trường hợp nào sau đây là ví dụ về hiện tượng cộng hưởng **có lợi**?",
                "options": [
                    "Cầu treo rung lắc dữ dội khi có gió bão",
                    "Khung xe buýt rung mạnh khi động cơ chạy không tải",
                    "Hộp đàn ghi-ta khuếch đại âm thanh của dây đàn",
                    "Toà nhà cao tầng dao động mạnh khi xảy ra động đất",
                ],
                "correct_index": 2,
                "explanation_markdown": "Hộp cộng hưởng của các nhạc cụ dây (ghi-ta, vi-ô-lông) tận dụng cộng hưởng để khuếch đại âm thanh.",
            },
            {
                "prompt_markdown": "So với dao động tự do không ma sát của cùng một hệ, dao động duy trì có đặc điểm nào sau đây?",
                "options": [
                    "Tần số lớn gấp đôi tần số riêng",
                    "Biên độ giảm dần về $0$",
                    "Tần số bằng tần số riêng và biên độ không đổi",
                    "Không cần nguồn cung cấp năng lượng",
                ],
                "correct_index": 2,
                "explanation_markdown": "Dao động duy trì bù đúng phần năng lượng mất đi mỗi chu kì nên giữ nguyên biên độ và tần số riêng $f_0$.",
            },
            {
                "prompt_markdown": "Một con lắc lò xo có $k = 40\\text{ N/m}$, $m = 0{,}1\\text{ kg}$ chịu ngoại lực tuần hoàn tần số góc $\\omega$. Cộng hưởng xảy ra khi $\\omega$ bằng:",
                "options": ["$10\\text{ rad/s}$", "$20\\text{ rad/s}$", "$40\\text{ rad/s}$", "$400\\text{ rad/s}$"],
                "correct_index": 1,
                "explanation_markdown": "$\\omega = \\omega_0 = \\sqrt{\\frac{k}{m}} = \\sqrt{\\frac{40}{0{,}1}} = 20\\text{ rad/s}$.",
            },
        ],
    },
    # ------------------------------------------------------------------
    # BÀI 7: BÀI TẬP VỀ NĂNG LƯỢNG TRONG DAO ĐỘNG ĐIỀU HOÀ (GHÉP BÀI 5)
    # ------------------------------------------------------------------
    {
        "id": "phys-11-kntt-bai-07",
        "subject_id": "physics",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương I: Dao động",
        "title": "Bài tập về năng lượng trong dao động điều hoà",
        "summary": "Phương pháp giải nhanh bài toán tỉ số động năng – thế năng, bảo toàn cơ năng cho con lắc lò xo, con lắc đơn và phân tích đồ thị năng lượng, đồ thị gia tốc – li độ.",
        "sim_type": "spring_pendulum",
        "sim_config": {
            "focusTopic": "energy_practice",
            "apparatus": "pendulum",
            "viewFocus": "energy",
            "pendulumLen": 1.0,
            "pendulumAngleDeg": 10,
            "gravityG": 9.8,
            "speed": 1,
        },
        "sort_order": 7,
        "theory_markdown": r"""#### Dạng 1: Công thức giải nhanh bài toán tỉ số $W_t = n W_{\text{đ}}$ và $W_{\text{đ}} = n W_t$

Từ định luật bảo toàn cơ năng $W = W_{\text{đ}} + W_t = \frac{1}{2}m\omega^2 A^2$, ta suy ra bảng công thức giải nhanh tỉ số năng lượng:

| Điều kiện đề bài | Tỉ số thế năng $\frac{W_t}{W}$ | Tỉ số động năng $\frac{W_{\text{đ}}}{W}$ | Độ lớn li độ $|x|$ | Tốc độ $|v|$ |
| :--- | :---: | :---: | :---: | :---: |
| $W_t = n W_{\text{đ}}$ | $\frac{n}{n + 1}$ | $\frac{1}{n + 1}$ | $A\sqrt{\frac{n}{n + 1}}$ | $v_{\max}\sqrt{\frac{1}{n + 1}}$ |
| $W_{\text{đ}} = n W_t$ | $\frac{1}{n + 1}$ | $\frac{n}{n + 1}$ | $\frac{A}{\sqrt{n + 1}}$ | $v_{\max}\sqrt{\frac{n}{n + 1}}$ |
| $W_{\text{đ}} = W_t$ ($n = 1$) | $\frac{1}{2}$ | $\frac{1}{2}$ | $\frac{A\sqrt{2}}{2}$ | $\frac{v_{\max}\sqrt{2}}{2}$ |
| $W_{\text{đ}} = 3W_t$ ($n = 3$) | $\frac{1}{4}$ | $\frac{3}{4}$ | $\frac{A}{2}$ | $\frac{v_{\max}\sqrt{3}}{2}$ |
| $W_t = 3W_{\text{đ}}$ ($n = 3$) | $\frac{3}{4}$ | $\frac{1}{4}$ | $\frac{A\sqrt{3}}{2}$ | $\frac{v_{\max}}{2}$ |

![Đồ thị chuyển hóa động năng và thế năng](/uploads/phys_diag/bai5_conang.svg)

---

#### Dạng 2: Khai thác đồ thị năng lượng và đồ thị $(a - x)$

1. **Từ đồ thị $(W_{\text{đ}} - t)$ hoặc $(W_t - t)$:**
   - Giá trị cực đại của đồ thị chính là cơ năng $W$.
   - Khoảng thời gian giữa hai đỉnh cực đại liên tiếp là chu kì biến thiên của năng lượng $T' = \frac{T}{2} \Rightarrow T = 2T'$.
2. **Từ đồ thị đoạn thẳng $(a - x)$:**
   - Hoành độ hai đầu mút là $\pm A$, tung độ hai đầu mút là $\mp a_{\max}$.
   - Suy ra tần số góc và cơ năng:

**Tính tần số góc và cơ năng từ đồ thị gia tốc – li độ**

$$\omega = \sqrt{\frac{a_{\max}}{A}}, \qquad W = \frac{1}{2}m\omega^2 A^2 = \frac{1}{2}m a_{\max} A$$

> 💡 **Lưu ý giải toán:** Với bài toán yêu cầu tìm khoảng thời gian trong một chu kì mà $W_t \ge nW_{\text{đ}}$, hãy quy về điều kiện $|x| \ge x_0$, rồi tính tổng góc quét tương ứng trên đường tròn pha.

> 🔬 **Thực tế & Thực hành Lab Sagedawn:** Trong mô phỏng *Con lắc đơn — Năng lượng*, kéo góc lệch ban đầu $\alpha_0 \le 10^\circ$ và kiểm chứng tại $\alpha = \alpha_0/2$ thì động năng chiếm đúng $75\%$ cơ năng.

> ✅ **Ghi nhớ cốt lõi:** Luôn kiểm tra đơn vị chuẩn SI ($\text{kg, m, m/s, J}$) trước khi thay vào các công thức năng lượng để tránh sai lệch bậc $10^2$ hoặc $10^4$.
""",
        "exercises": [
            {
                "source_label": "Cơ bản · Tính động năng và thế năng bằng tỉ số",
                "prompt_markdown": "Một vật khối lượng $m = 0{,}5\\text{ kg}$ dao động điều hoà với biên độ $A = 8\\text{ cm}$ và tần số góc $\\omega = 10\\text{ rad/s}$. Tính cơ năng $W$ của vật; khi vật ở vị trí có li độ $x = +4\\text{ cm}$, hãy tính thế năng và động năng của vật.",
                "hint_markdown": "Nhận xét $x = A/2$ để tính nhanh $W_t = W/4$ và $W_{\\text{đ}} = 3W/4$.",
                "solution_markdown": "- Cơ năng dao động (đổi $A = 0{,}08\\text{ m}$):\n$$W = \\frac{1}{2}m\\omega^2 A^2 = 0{,}5 \\cdot 0{,}5 \\cdot 10^2 \\cdot (0{,}08)^2 = 0{,}16\\text{ J}.$$\n- Tại $x = 4\\text{ cm} = \\frac{A}{2}$:\n$$W_t = \\left(\\frac{x}{A}\\right)^2 W = \\frac{1}{4} \\cdot 0{,}16 = 0{,}04\\text{ J},$$\n$$W_{\\text{đ}} = W - W_t = 0{,}16 - 0{,}04 = 0{,}12\\text{ J}.$$",
                "lab_params": {
                    "apparatus": "horizontal",
                    "viewFocus": "energy",
                    "k": 50,
                    "m": 0.5,
                    "amplitude": 0.08,
                    "phi0Deg": 0,
                    "damping": False,
                    "speed": 1,
                },
            },
            {
                "source_label": "Cơ bản · Tìm li độ và tốc độ theo tỉ số Wđ = nWt",
                "prompt_markdown": "Một chất điểm dao động điều hoà với biên độ $A = 12\\text{ cm}$ và tốc độ cực đại $v_{\\max} = 60\\text{ cm/s}$. Tại vị trí có động năng bằng $2$ lần thế năng ($W_{\\text{đ}} = 2W_t$), tính độ lớn li độ $|x|$ và tốc độ $|v|$ của chất điểm.",
                "hint_markdown": "Áp dụng công thức giải nhanh với $n = 2$: $|x| = \\frac{A}{\\sqrt{n + 1}}$ và $|v| = v_{\\max}\\sqrt{\\frac{n}{n + 1}}$.",
                "solution_markdown": "- Với $W_{\\text{đ}} = 2W_t$ ($n = 2$), ta có $W_t = \\frac{1}{3}W$ và $W_{\\text{đ}} = \\frac{2}{3}W$.\n- Độ lớn li độ:\n$$|x| = \\frac{A}{\\sqrt{3}} = \\frac{12}{\\sqrt{3}} = 4\\sqrt{3}\\text{ cm} \\approx 6{,}93\\text{ cm}.$$\n- Tốc độ của chất điểm:\n$$|v| = v_{\\max}\\sqrt{\\frac{2}{3}} = 60\\sqrt{\\frac{2}{3}} = 20\\sqrt{6} \\approx 48{,}99\\text{ cm/s}.$$",
            },
            {
                "source_label": "Thông hiểu · Bảo toàn cơ năng cho con lắc đơn",
                "prompt_markdown": "Một con lắc đơn có chiều dài $\\ell = 1{,}6\\text{ m}$ và quả nặng khối lượng $m = 200\\text{ g}$ dao động điều hoà tại nơi có $g = 10\\text{ m/s}^2$ với biên độ góc $\\alpha_0 = 0{,}08\\text{ rad}$. Tính cơ năng $W$ và tốc độ của quả nặng khi dây treo hợp với phương thẳng đứng góc $\\alpha = 0{,}04\\text{ rad}$.",
                "hint_markdown": "Tại $\\alpha = \\alpha_0/2$, thế năng bằng $W/4$ nên động năng bằng $3W/4$.",
                "solution_markdown": "- Cơ năng của con lắc đơn (đổi $m = 0{,}2\\text{ kg}$):\n$$W = \\frac{1}{2}mg\\ell\\alpha_0^2 = 0{,}5 \\cdot 0{,}2 \\cdot 10 \\cdot 1{,}6 \\cdot (0{,}08)^2 = 0{,}01024\\text{ J} = 10{,}24\\text{ mJ}.$$\n- Khi $\\alpha = 0{,}04\\text{ rad} = \\frac{\\alpha_0}{2}$:\n$$W_t = \\frac{1}{4}W \\Rightarrow W_{\\text{đ}} = \\frac{3}{4}W = 0{,}00768\\text{ J}.$$\n- Tốc độ của quả nặng:\n$$v = \\sqrt{\\frac{2W_{\\text{đ}}}{m}} = \\sqrt{\\frac{2 \\cdot 0{,}00768}{0{,}2}} = \\sqrt{0{,}0768} \\approx 0{,}277\\text{ m/s} = 27{,}7\\text{ cm/s}.$$",
                "lab_params": {
                    "apparatus": "pendulum",
                    "viewFocus": "energy",
                    "pendulumLen": 1.6,
                    "pendulumAngleDeg": 5,
                    "gravityG": 10,
                    "speed": 1,
                },
            },
            {
                "source_label": "Vận dụng · Phân tích đồ thị động năng theo thời gian (Wđ–t)",
                "prompt_markdown": "Đồ thị động năng theo thời gian $(W_{\\text{đ}} - t)$ của một con lắc lò xo có vật nặng khối lượng $m = 0{,}2\\text{ kg}$ là đường hình sin nằm trên trục hoành, biến thiên từ $0$ đến cực đại $W_{\\text{đ max}} = 0{,}09\\text{ J}$. Khoảng thời gian giữa hai đỉnh cực đại liên tiếp của đồ thị động năng là $0{,}2\\text{ s}$. Tính tần số góc $\\omega$, độ cứng lò xo $k$ và biên độ dao động $A$ (lấy $\\pi^2 \\approx 10$).",
                "hint_markdown": "Khoảng cách giữa hai đỉnh liên tiếp của đồ thị động năng bằng $\\frac{T}{2}$.",
                "solution_markdown": "- Chu kì biến thiên của động năng là $T' = \\frac{T}{2} = 0{,}2\\text{ s} \\Rightarrow T = 0{,}4\\text{ s}$.\n- Tần số góc:\n$$\\omega = \\frac{2\\pi}{0{,}4} = 5\\pi\\text{ rad/s}.$$\n- Độ cứng lò xo:\n$$k = m\\omega^2 = 0{,}2 \\cdot 25\\pi^2 \\approx 0{,}2 \\cdot 250 = 50\\text{ N/m}.$$\n- Từ $W = W_{\\text{đ max}} = \\frac{1}{2}kA^2 = 0{,}09\\text{ J}$:\n$$A = \\sqrt{\\frac{2W}{k}} = \\sqrt{\\frac{0{,}18}{50}} = \\sqrt{0{,}0036} = 0{,}06\\text{ m} = 6\\text{ cm}.$$",
                "lab_params": {
                    "apparatus": "horizontal",
                    "viewFocus": "energy",
                    "k": 50,
                    "m": 0.2,
                    "amplitude": 0.06,
                    "phi0Deg": 0,
                    "damping": False,
                    "speed": 1,
                },
            },
            {
                "source_label": "Vận dụng · Tính cơ năng từ đồ thị gia tốc – li độ (a–x)",
                "prompt_markdown": "Đồ thị biểu diễn mối liên hệ giữa gia tốc $a$ và li độ $x$ của một vật khối lượng $m = 0{,}4\\text{ kg}$ là một đoạn thẳng đi qua gốc toạ độ, có hai đầu mút là $(-5\\text{ cm}; +20\\text{ m/s}^2)$ và $(+5\\text{ cm}; -20\\text{ m/s}^2)$. Tính tần số góc $\\omega$, cơ năng $W$ và động năng của vật khi qua li độ $x = +3\\text{ cm}$.",
                "hint_markdown": "Đọc $A = 0{,}05\\text{ m}$ và $a_{\\max} = 20\\text{ m/s}^2$ từ hai đầu mút đoạn thẳng.",
                "solution_markdown": "- Từ hai đầu mút của đoạn thẳng: $A = 0{,}05\\text{ m}$ và $a_{\\max} = 20\\text{ m/s}^2$.\n- Tần số góc:\n$$\\omega = \\sqrt{\\frac{a_{\\max}}{A}} = \\sqrt{\\frac{20}{0{,}05}} = \\sqrt{400} = 20\\text{ rad/s}.$$\n- Cơ năng của vật:\n$$W = \\frac{1}{2}m\\omega^2 A^2 = 0{,}5 \\cdot 0{,}4 \\cdot 400 \\cdot (0{,}05)^2 = 0{,}2\\text{ J}.$$\n- Động năng tại $x = +3\\text{ cm}$:\n$$W_{\\text{đ}} = W\\left(1 - \\frac{x^2}{A^2}\\right) = 0{,}2\\left(1 - \\frac{3^2}{5^2}\\right) = 0{,}2 \\cdot 0{,}64 = 0{,}128\\text{ J}.$$",
            },
            {
                "source_label": "Vận dụng cao · Cảm biến địa chấn và khoảng thời gian Wt ≥ 3Wđ",
                "prompt_markdown": "Một cảm biến địa chấn được mô hình hoá bằng con lắc lò xo có vật nặng $m = 0{,}5\\text{ kg}$ và độ cứng $k = 125\\text{ N/m}$. Khi có rung chấn, hệ dao động điều hoà; tại một thời điểm, vật có li độ $x_1 = 2\\text{ cm}$ và động năng $W_{\\text{đ}1} = 0{,}075\\text{ J}$.\n1. Tính biên độ dao động $A$ và tốc độ cực đại $v_{\\max}$.\n2. Tính khoảng thời gian trong một chu kì mà thế năng lớn hơn hoặc bằng $3$ lần động năng ($W_t \\ge 3W_{\\text{đ}}$).",
                "hint_markdown": "Tính $W = W_{t1} + W_{\\text{đ}1}$ để suy ra $A$. Điều kiện $W_t \\ge 3W_{\\text{đ}}$ tương đương $|x| \\ge \\frac{A\\sqrt{3}}{2}$.",
                "solution_markdown": "1. Thế năng tại $x_1 = 0{,}02\\text{ m}$: $W_{t1} = \\frac{1}{2}kx_1^2 = 0{,}5 \\cdot 125 \\cdot (0{,}02)^2 = 0{,}025\\text{ J}$.\n- Cơ năng của hệ: $W = W_{t1} + W_{\\text{đ}1} = 0{,}025 + 0{,}075 = 0{,}1\\text{ J}$.\n- Biên độ dao động:\n$$A = \\sqrt{\\frac{2W}{k}} = \\sqrt{\\frac{0{,}2}{125}} = \\sqrt{0{,}0016} = 0{,}04\\text{ m} = 4\\text{ cm}.$$\n- Tần số góc $\\omega = \\sqrt{\\frac{125}{0{,}5}} = 5\\sqrt{10} \\approx 15{,}81\\text{ rad/s}$. Tốc độ cực đại:\n$$v_{\\max} = \\omega A = 0{,}04 \\cdot 5\\sqrt{10} = 0{,}2\\sqrt{10} \\approx 0{,}632\\text{ m/s}.$$\n\n2. Điều kiện $W_t \\ge 3W_{\\text{đ}} \\Leftrightarrow W_t \\ge \\frac{3}{4}W \\Leftrightarrow |x| \\ge \\frac{A\\sqrt{3}}{2}$.\n- Trên đường tròn pha, hai miền đối xứng quanh hai biên có tổng góc quét là $4 \\times \\frac{\\pi}{6} = \\frac{2\\pi}{3}\\text{ rad}$.\n- Khoảng thời gian tương ứng trong một chu kì:\n$$\\Delta t = \\frac{2\\pi/3}{\\omega} = \\frac{T}{3} = \\frac{2\\pi}{15\\sqrt{10}} \\approx 0{,}132\\text{ s}.$$",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Một vật dao động điều hoà với biên độ $A$. Khi vật ở vị trí có li độ $x = \\pm\\frac{A}{2}$ thì tỉ số giữa động năng và thế năng ($W_{\\text{đ}}/W_t$) bằng:",
                "options": ["$1$", "$2$", "$3$", "$4$"],
                "correct_index": 2,
                "explanation_markdown": "Tại $|x| = A/2$: $W_t = W/4$ và $W_{\\text{đ}} = 3W/4$, suy ra $W_{\\text{đ}}/W_t = 3$.",
            },
            {
                "prompt_markdown": "Một vật dao động điều hoà với tốc độ cực đại $v_{\\max} = 40\\text{ cm/s}$. Khi vật ở vị trí có thế năng bằng $3$ lần động năng, tốc độ của vật là:",
                "options": ["$10\\text{ cm/s}$", "$20\\text{ cm/s}$", "$20\\sqrt{2}\\text{ cm/s}$", "$20\\sqrt{3}\\text{ cm/s}$"],
                "correct_index": 1,
                "explanation_markdown": "$W_t = 3W_{\\text{đ}} \\Rightarrow W_{\\text{đ}} = W/4 \\Rightarrow |v| = \\frac{v_{\\max}}{2} = 20\\text{ cm/s}$.",
            },
            {
                "prompt_markdown": "Trong một chu kì dao động điều hoà, khoảng thời gian mà thế năng không nhỏ hơn động năng ($W_t \\ge W_{\\text{đ}}$) bằng:",
                "options": ["$\\frac{T}{4}$", "$\\frac{T}{3}$", "$\\frac{T}{2}$", "$\\frac{2T}{3}$"],
                "correct_index": 2,
                "explanation_markdown": "$W_t \\ge W_{\\text{đ}} \\Leftrightarrow |x| \\ge \\frac{A\\sqrt{2}}{2}$, tổng góc quét trên đường tròn pha là $4 \\times \\frac{\\pi}{4} = \\pi\\text{ rad} \\Rightarrow \\Delta t = \\frac{T}{2}$.",
            },
            {
                "prompt_markdown": "Một vật khối lượng $m = 0{,}2\\text{ kg}$ dao động điều hoà có đồ thị $(a - x)$ là đoạn thẳng với hai đầu mút $(\\pm 4\\text{ cm}; \\mp 10\\text{ m/s}^2)$. Cơ năng của vật là:",
                "options": ["$0{,}04\\text{ J}$", "$0{,}08\\text{ J}$", "$0{,}4\\text{ J}$", "$0{,}8\\text{ J}$"],
                "correct_index": 0,
                "explanation_markdown": "$W = \\frac{1}{2}m a_{\\max} A = 0{,}5 \\cdot 0{,}2 \\cdot 10 \\cdot 0{,}04 = 0{,}04\\text{ J}$.",
            },
            {
                "prompt_markdown": "Đồ thị thế năng theo thời gian của một vật dao động điều hoà có hai lần liên tiếp bằng $0$ cách nhau $0{,}25\\text{ s}$. Tần số dao động của vật là:",
                "options": ["$1\\text{ Hz}$", "$2\\text{ Hz}$", "$4\\text{ Hz}$", "$0{,}5\\text{ Hz}$"],
                "correct_index": 1,
                "explanation_markdown": "Hai lần liên tiếp $W_t = 0$ (qua VTCB) cách nhau $\\frac{T}{2} = 0{,}25\\text{ s} \\Rightarrow T = 0{,}5\\text{ s} \\Rightarrow f = 2\\text{ Hz}$.",
            },
            {
                "prompt_markdown": "Một con lắc đơn dao động điều hoà với biên độ góc $\\alpha_0$. Khi động năng bằng thế năng thì góc lệch $\\alpha$ có độ lớn bằng:",
                "options": ["$\\frac{\\alpha_0}{2}$", "$\\frac{\\alpha_0\\sqrt{2}}{2}$", "$\\frac{\\alpha_0\\sqrt{3}}{2}$", "$\\frac{\\alpha_0}{4}$"],
                "correct_index": 1,
                "explanation_markdown": "Tương tự li độ thẳng, $W_{\\text{đ}} = W_t \\Rightarrow |\\alpha| = \\frac{\\alpha_0\\sqrt{2}}{2}$.",
            },
            {
                "prompt_markdown": "Một vật dao động điều hoà có cơ năng $W = 0{,}2\\text{ J}$. Khi vật đi qua vị trí có li độ $x = \\frac{A\\sqrt{3}}{2}$, động năng của vật bằng:",
                "options": ["$0{,}05\\text{ J}$", "$0{,}10\\text{ J}$", "$0{,}15\\text{ J}$", "$0{,}20\\text{ J}$"],
                "correct_index": 0,
                "explanation_markdown": "Tại $|x| = \\frac{A\\sqrt{3}}{2}$ thì $W_t = \\frac{3}{4}W = 0{,}15\\text{ J} \\Rightarrow W_{\\text{đ}} = W - W_t = 0{,}05\\text{ J}$.",
            },
            {
                "prompt_markdown": "Khi tăng khối lượng vật nặng của con lắc lò xo lên $4$ lần và giữ nguyên độ cứng $k$, biên độ $A$ thì cơ năng của con lắc sẽ:",
                "options": ["Tăng $4$ lần", "Tăng $2$ lần", "Giảm $2$ lần", "Không đổi"],
                "correct_index": 3,
                "explanation_markdown": "Cơ năng con lắc lò xo là $W = \\frac{1}{2}kA^2$, không phụ thuộc vào khối lượng $m$ khi giữ nguyên $k$ và $A$.",
            },
        ],
    },
]
