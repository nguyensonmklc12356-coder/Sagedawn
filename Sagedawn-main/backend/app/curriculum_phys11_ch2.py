r"""
Chương II: Sóng — Vật lí 11 (Chuẩn chương trình GDPT 2018).
Giáo án trọng tâm Sagedawn tích hợp phòng Lab mô phỏng 2D/3D tương tác,
hệ thống sơ đồ trực quan, bài tập tự luận phân hoá và trắc nghiệm củng cố.
"""

PHYS_11_CH2 = [
    # =========================================================================
    # BÀI 8: MÔ TẢ SÓNG
    # =========================================================================
    {
        "id": "phys-11-kntt-bai-08",
        "subject_id": "physics",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương II: Sóng",
        "title": "Mô tả sóng",
        "summary": "Quá trình truyền sóng cơ và truyền pha dao động, các đại lượng đặc trưng của sóng hình sin (biên độ, chu kì, tần số, bước sóng, tốc độ truyền sóng) và độ lệch pha giữa các phần tử môi trường.",
        "sim_type": "wave_interference",
        "sim_config": {
            "mode": "prop",
            "waveForm": "transverse",
            "freq": 2.0,
            "speed": 4.0,
            "probeDist": 2.0,
        },
        "sort_order": 8,
        "theory_markdown": r"""### I. Mục tiêu bài học (Chuẩn GDPT 2018)
- Mô tả được quá trình hình thành và lan truyền sóng cơ từ thí nghiệm mặt nước hoặc dây đàn hồi; nhận biết được sóng truyền **pha dao động** và **năng lượng**, không kéo theo các phần tử vật chất dịch chuyển xa khỏi vị trí cân bằng.
- Định nghĩa và phân biệt rõ các đại lượng đặc trưng của sóng hình sin: biên độ $A$, chu kì $T$, tần số $f$, bước sóng $\lambda$ và tốc độ truyền sóng $v$.
- Vận dụng thành thạo hệ thức $v = \lambda f = \dfrac{\lambda}{T}$ và công thức độ lệch pha $\Delta\varphi = \dfrac{2\pi d}{\lambda}$ để giải bài toán đồ thị và phương trình sóng.
- Đọc được biên độ, bước sóng, chiều truyền sóng trên đồ thị li độ – khoảng cách $(u - x)$ và thực hành kiểm chứng trên phòng Lab 2D/3D Sagedawn.

---

### 1. Quá trình truyền sóng cơ

![Sơ đồ sóng cơ hình sin và các đại lượng đặc trưng](/uploads/phys_diag/bai8_song_co.svg)

Khi kích thích một phần tử của môi trường vật chất đàn hồi (mặt nước, sợi dây căng, không khí...) dao động, nhờ lực liên kết đàn hồi giữa các phần tử lân cận, dao động này được truyền dần ra xung quanh tạo thành **sóng cơ**.

- **Bản chất lan truyền:** Các phần tử môi trường chỉ dao động quanh vị trí cân bằng tại chỗ của chúng; thứ lan truyền đi trong không gian là **trạng thái dao động (pha dao động)** và **năng lượng**.
- **Tính trễ pha:** Phần tử ở xa nguồn hơn sẽ nhận được dao động muộn hơn (trễ pha hơn) phần tử ở gần nguồn.

> ✅ **Ghi nhớ cốt lõi:** Tần số $f$ của sóng luôn bằng tần số dao động của nguồn phát và **không đổi** khi sóng truyền từ môi trường này sang môi trường khác; chỉ có tốc độ truyền sóng $v$ và bước sóng $\lambda$ thay đổi theo bản chất môi trường.

---

### 2. Các đại lượng đặc trưng của sóng hình sin

| Đại lượng | Kí hiệu | Định nghĩa trọng tâm | Đơn vị SI |
|---|---|---|---|
| **Biên độ sóng** | $A$ | Độ lệch cực đại của phần tử môi trường khỏi vị trí cân bằng | $\text{m}$ |
| **Chu kì sóng** | $T$ | Thời gian để một phần tử thực hiện một dao động toàn phần ($T = 1/f$) | $\text{s}$ |
| **Tần số sóng** | $f$ | Số dao động toàn phần phần tử thực hiện trong $1\text{ s}$ | $\text{Hz}$ |
| **Bước sóng** | $\lambda$ | Quãng đường sóng truyền đi được trong một chu kì; bằng khoảng cách giữa hai điểm gần nhau nhất trên cùng phương truyền dao động **cùng pha** | $\text{m}$ |
| **Tốc độ truyền sóng** | $v$ | Tốc độ lan truyền biến dạng (pha dao động) trong môi trường đồng tính | $\text{m/s}$ |

**Hệ thức liên hệ giữa tốc độ truyền sóng, bước sóng và tần số:**
$$v = \lambda f = \frac{\lambda}{T}$$

**Tốc độ dao động cực đại của phần tử môi trường:**
$$v_{\max} = \omega A = 2\pi f A$$

> 💡 **Lưu ý giải toán:** Tuyệt đối không nhầm **tốc độ truyền sóng** $v = \lambda f$ (hằng số trong môi trường đồng nhất) với **tốc độ dao động** của phần tử môi trường $v_{\text{pt}} = u'$ (biến thiên điều hoà theo thời gian với giá trị cực đại $v_{\max} = \omega A$). Khoảng cách giữa $n$ đỉnh sóng liên tiếp là $(n - 1)\lambda$.

---

### 3. Phương trình sóng và độ lệch pha

Nếu nguồn $O$ dao động điều hoà theo phương trình $u_O = A\cos(\omega t)$, thì sóng truyền dọc theo chiều dương trục $Ox$ tới điểm $M$ cách $O$ một khoảng $x$ có phương trình:

**Phương trình sóng hình sin truyền theo chiều dương trục Ox:**
$$u_M = A\cos\left(\omega t - \frac{2\pi x}{\lambda}\right) = A\cos\left(2\pi\left(\frac{t}{T} - \frac{x}{\lambda}\right)\right)$$

**Độ lệch pha giữa hai điểm cách nhau khoảng d trên cùng phương truyền:**
$$\Delta\varphi = \frac{2\pi d}{\lambda}$$

- **Hai điểm cùng pha:** $\Delta\varphi = 2k\pi \iff d = k\lambda$ ($k = 1, 2, 3, \dots$).
- **Hai điểm ngược pha:** $\Delta\varphi = (2k + 1)\pi \iff d = \left(k + \dfrac{1}{2}\right)\lambda$ ($k = 0, 1, 2, \dots$).
- **Hai điểm vuông pha:** $\Delta\varphi = \left(k + \dfrac{1}{2}\right)\pi \iff d = \left(k + \dfrac{1}{2}\right)\dfrac{\lambda}{2}$ ($k = 0, 1, 2, \dots$).

> 🔬 **Thực tế & Thực hành Lab Sagedawn:** Trong mô phỏng **Sóng truyền (mode `prop`)**, hãy đặt đầu dò `probeDist` lần lượt bằng $\lambda$, $\lambda/2$ và $\lambda/4$ để quan sát trực quan hai điểm cùng pha, ngược pha và vuông pha trên cùng một sợi dây đàn hồi.
""",
        "exercises": [
            {
                "source_label": "Cơ bản · Nhận diện đại lượng sóng",
                "prompt_markdown": "Một phao quan trắc hải dương học nổi trên mặt hồ nhô lên tới vị trí cao nhất $16$ lần liên tiếp trong khoảng thời gian $30\\text{ s}$. Biết khoảng cách giữa hai đỉnh sóng liền kề đo được là $3{,}6\\text{ m}$. Hãy tính chu kì, tần số, bước sóng và tốc độ truyền sóng trên mặt hồ.",
                "hint_markdown": "Khoảng thời gian giữa $16$ lần nhô lên cao nhất liên tiếp gồm $15$ chu kì sóng. Sau đó dùng công thức $v = \\lambda f$.",
                "solution_markdown": "1. **Chu kì và tần số sóng:**\nKhoảng thời gian giữa $16$ đỉnh sóng liên tiếp đi qua phao là $15$ chu kì:\n$$T = \\frac{30}{16 - 1} = 2{,}0\\text{ s}$$\n$$f = \\frac{1}{T} = \\frac{1}{2{,}0} = 0{,}5\\text{ Hz}$$\n\n2. **Bước sóng và tốc độ truyền sóng:**\nKhoảng cách giữa hai đỉnh sóng liền kề chính là một bước sóng: $\\lambda = 3{,}6\\text{ m}$.\n$$v = \\lambda f = 3{,}6 \\times 0{,}5 = 1{,}8\\text{ m/s}$$",
                "lab_params": {"mode": "prop", "waveForm": "transverse", "freq": 0.5, "speed": 1.8, "probeDist": 3.6},
            },
            {
                "source_label": "Cơ bản · Khoảng cách các đỉnh sóng",
                "prompt_markdown": "Một cần rung chạm mặt nước dao động điều hoà với tần số $f = 5\\text{ Hz}$, tạo ra các gợn sóng lan truyền với tốc độ $v = 1{,}5\\text{ m/s}$. Tính bước sóng $\\lambda$ và khoảng cách giữa $6$ đỉnh sóng liên tiếp nằm trên cùng một phương truyền.",
                "hint_markdown": "Áp dụng $\\lambda = v/f$; giữa $n$ đỉnh sóng liên tiếp có $(n - 1)$ bước sóng.",
                "solution_markdown": "1. **Bước sóng trên mặt nước:**\n$$\\lambda = \\frac{v}{f} = \\frac{1{,}5}{5} = 0{,}3\\text{ m} = 30\\text{ cm}$$\n\n2. **Khoảng cách giữa $6$ đỉnh sóng liên tiếp:**\n$$L = (6 - 1)\\lambda = 5 \\times 0{,}3 = 1{,}5\\text{ m}$$",
                "lab_params": {"mode": "prop", "waveForm": "transverse", "freq": 5.0, "speed": 1.5, "probeDist": 0.3},
            },
            {
                "source_label": "Thông hiểu · Tốc độ sóng và tốc độ dao động",
                "prompt_markdown": "Sóng hình sin lan truyền trên một sợi dây đàn hồi với tần số $f = 4\\text{ Hz}$, biên độ $A = 5\\text{ cm}$ và bước sóng $\\lambda = 0{,}8\\text{ m}$.\n\na) Tính tốc độ truyền sóng $v$ dọc theo sợi dây.\n\nb) Tính tốc độ dao động cực đại $v_{\\max}$ của một phần tử trên dây và tỉ số $v / v_{\\max}$.",
                "hint_markdown": "Phân biệt $v = \\lambda f$ và $v_{\\max} = 2\\pi f A$ (đổi $A$ sang mét trước khi tính).",
                "solution_markdown": "a) **Tốc độ truyền sóng dọc theo dây:**\n$$v = \\lambda f = 0{,}8 \\times 4 = 3{,}2\\text{ m/s}$$\n\nb) **Tốc độ dao động cực đại của phần tử dây:**\nĐổi $A = 5\\text{ cm} = 0{,}05\\text{ m}$:\n$$v_{\\max} = 2\\pi f A = 2\\pi \\times 4 \\times 0{,}05 = 0{,}4\\pi \\approx 1{,}26\\text{ m/s}$$\n\nTỉ số giữa tốc độ truyền sóng và tốc độ dao động cực đại:\n$$\\frac{v}{v_{\\max}} = \\frac{3{,}2}{0{,}4\\pi} = \\frac{8}{\\pi} \\approx 2{,}55$$",
                "lab_params": {"mode": "prop", "waveForm": "transverse", "freq": 4.0, "speed": 3.2, "probeDist": 0.8},
            },
            {
                "source_label": "Thông hiểu · Độ lệch pha giữa hai điểm",
                "prompt_markdown": "Một sóng cơ tần số $f = 2{,}5\\text{ Hz}$ truyền dọc trục $Ox$ với tốc độ $v = 5\\text{ m/s}$. Xét cặp điểm $M, N$ cách nhau $d_1 = 0{,}5\\text{ m}$ và cặp điểm $P, Q$ cách nhau $d_2 = 3{,}0\\text{ m}$ trên cùng phương truyền sóng. Tính độ lệch pha của mỗi cặp điểm và nhận xét trạng thái pha (cùng pha, ngược pha hay vuông pha).",
                "hint_markdown": "Tính bước sóng $\\lambda = v/f$, sau đó thay vào công thức $\\Delta\\varphi = \\dfrac{2\\pi d}{\\lambda}$.",
                "solution_markdown": "1. **Bước sóng:**\n$$\\lambda = \\frac{v}{f} = \\frac{5}{2{,}5} = 2{,}0\\text{ m}$$\n\n2. **Độ lệch pha giữa $M$ và $N$ ($d_1 = 0{,}5\\text{ m}$):**\n$$\\Delta\\varphi_{MN} = \\frac{2\\pi d_1}{\\lambda} = \\frac{2\\pi \\times 0{,}5}{2{,}0} = \\frac{\\pi}{2}\\text{ rad}$$\nVậy $M$ và $N$ dao động **vuông pha** với nhau.\n\n3. **Độ lệch pha giữa $P$ và $Q$ ($d_2 = 3{,}0\\text{ m}$):**\n$$\\Delta\\varphi_{PQ} = \\frac{2\\pi d_2}{\\lambda} = \\frac{2\\pi \\times 3{,}0}{2{,}0} = 3\\pi\\text{ rad}$$\nVì $3\\pi$ là bội lẻ của $\\pi$, nên $P$ và $Q$ dao động **ngược pha** với nhau.",
                "lab_params": {"mode": "prop", "waveForm": "transverse", "freq": 2.5, "speed": 5.0, "probeDist": 0.5},
            },
            {
                "source_label": "Vận dụng · Phương trình sóng cơ",
                "prompt_markdown": "Nguồn sóng $O$ dao động điều hoà với phương trình $u_O = 4\\cos(10\\pi t)\\ (\\text{cm})$. Sóng truyền dọc theo chiều dương trục $Ox$ với tốc độ $v = 4\\text{ m/s}$.\n\na) Xác định tần số $f$, chu kì $T$ và bước sóng $\\lambda$.\n\nb) Viết phương trình dao động tại điểm $M$ cách $O$ một đoạn $x = 20\\text{ cm}$.\n\nc) Tính li độ của phần tử tại $M$ ở thời điểm $t = 0{,}15\\text{ s}$.",
                "hint_markdown": "Tìm $\\omega = 10\\pi\\text{ rad/s} \\Rightarrow f = \\omega/(2\\pi)$, sau đó dùng $u_M = A\\cos\\left(\\omega t - \\dfrac{2\\pi x}{\\lambda}\\right)$.",
                "solution_markdown": "a) **Các đặc trưng sóng:**\n$$f = \\frac{\\omega}{2\\pi} = \\frac{10\\pi}{2\\pi} = 5\\text{ Hz}; \\quad T = \\frac{1}{f} = 0{,}2\\text{ s}$$\n$$\\lambda = \\frac{v}{f} = \\frac{4}{5} = 0{,}8\\text{ m} = 80\\text{ cm}$$\n\nb) **Phương trình sóng tại $M$ ($x = 20\\text{ cm}$):**\n$$u_M = 4\\cos\\left(10\\pi t - \\frac{2\\pi \\times 20}{80}\\right) = 4\\cos\\left(10\\pi t - \\frac{\\pi}{2}\\right)\\ (\\text{cm})$$\n\nc) **Li độ tại $M$ khi $t = 0{,}15\\text{ s}$:**\n$$u_M = 4\\cos\\left(10\\pi \\times 0{,}15 - \\frac{\\pi}{2}\\right) = 4\\cos(\\pi) = -4\\text{ cm}$$",
            },
            {
                "source_label": "Vận dụng · Sóng truyền qua hai môi trường",
                "prompt_markdown": "Một thiết bị phát chùm sóng siêu âm có tần số $f = 40\\text{ kHz}$ truyền từ không khí (tốc độ âm $v_1 = 340\\text{ m/s}$) xuyên xuống bể nước (tốc độ âm $v_2 = 1480\\text{ m/s}$). Tính bước sóng của sóng siêu âm trong không khí, trong nước và nhận xét sự biến đổi của bước sóng khi qua mặt phân cách.",
                "hint_markdown": "Khi sóng truyền từ môi trường này sang môi trường khác, tần số $f$ không đổi.",
                "solution_markdown": "1. **Tần số không đổi:** $f = 40\\text{ kHz} = 40\\,000\\text{ Hz}$.\n\n2. **Bước sóng trong không khí:**\n$$\\lambda_1 = \\frac{v_1}{f} = \\frac{340}{40\\,000} = 8{,}5 \\times 10^{-3}\\text{ m} = 8{,}5\\text{ mm}$$\n\n3. **Bước sóng trong nước:**\n$$\\lambda_2 = \\frac{v_2}{f} = \\frac{1480}{40\\,000} = 3{,}7 \\times 10^{-2}\\text{ m} = 37\\text{ mm}$$\n\n4. **Nhận xét:** Khi truyền từ không khí vào nước, tốc độ truyền sóng tăng $\\dfrac{1480}{340} \\approx 4{,}35$ lần nên bước sóng cũng tăng $4{,}35$ lần (từ $8{,}5\\text{ mm}$ lên $37\\text{ mm}$).",
            },
            {
                "source_label": "Vận dụng cao · Xác định chiều truyền sóng",
                "prompt_markdown": "Trên một sợi dây rất dài có sóng hình sin bước sóng $\\lambda = 60\\text{ cm}$, chu kì $T = 0{,}4\\text{ s}$ truyền qua hai điểm $A$ và $B$ cách nhau $d = 15\\text{ cm}$. Tại thời điểm $t_1$, điểm $A$ đang ở đỉnh sóng cao nhất ($u_A = +A_0$) còn điểm $B$ đang đi qua vị trí cân bằng theo chiều dương ($u_B = 0, v_B > 0$). Hãy xác định tốc độ truyền sóng và chiều truyền sóng (từ $A$ đến $B$ hay từ $B$ đến $A$).",
                "hint_markdown": "Tính độ lệch pha $\\Delta\\varphi$ giữa $A$ và $B$, biểu diễn trạng thái $A, B$ lên đường tròn pha để biết điểm nào sớm pha hơn (sóng truyền từ điểm sớm pha sang điểm trễ pha).",
                "solution_markdown": "1. **Tốc độ truyền sóng:**\n$$v = \\frac{\\lambda}{T} = \\frac{0{,}60}{0{,}4} = 1{,}5\\text{ m/s}$$\n\n2. **Độ lệch pha giữa $A$ và $B$:**\n$$\\Delta\\varphi = \\frac{2\\pi d}{\\lambda} = \\frac{2\\pi \\times 15}{60} = \\frac{\\pi}{2}\\text{ rad}$$\n\n3. **Xác định chiều truyền sóng:**\nBiểu diễn trên đường tròn pha tại thời điểm $t_1$:\n- Điểm $A$ ở biên dương ($u_A = +A_0$) nên pha dao động là $\\varphi_A = 0$.\n- Điểm $B$ qua vị trí cân bằng theo chiều dương ($u_B = 0, v_B > 0$) nên pha dao động là $\\varphi_B = -\\dfrac{\\pi}{2}$.\n- Ta có $\\varphi_A - \\varphi_B = 0 - \\left(-\\dfrac{\\pi}{2}\\right) = +\\dfrac{\\pi}{2} > 0$, chứng tỏ $A$ dao động **sớm pha** hơn $B$ một góc $\\dfrac{\\pi}{2}$.\n\nVậy sóng đang truyền **từ $A$ đến $B$**.",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Khi sóng cơ lan truyền trong một môi trường đàn hồi, đại lượng nào sau đây được truyền đi theo phương truyền sóng?",
                "options": [
                    "Các phần tử vật chất của môi trường",
                    "Pha dao động và năng lượng sóng",
                    "Khối lượng riêng của môi trường",
                    "Vị trí cân bằng của các phần tử",
                ],
                "correct_index": 1,
                "explanation_markdown": "Các phần tử môi trường chỉ dao động tại chỗ quanh vị trí cân bằng; sóng truyền pha dao động và năng lượng.",
            },
            {
                "prompt_markdown": "Bước sóng $\\lambda$ là khoảng cách giữa hai điểm gần nhau nhất trên cùng một phương truyền sóng dao động:",
                "options": [
                    "Ngược pha với nhau",
                    "Vuông pha với nhau",
                    "Cùng pha với nhau",
                    "Lệch pha nhau $\\pi/4$",
                ],
                "correct_index": 2,
                "explanation_markdown": "Theo định nghĩa, bước sóng là khoảng cách ngắn nhất giữa hai điểm dao động cùng pha trên cùng phương truyền sóng.",
            },
            {
                "prompt_markdown": "Hệ thức đúng liên hệ giữa tốc độ truyền sóng $v$, bước sóng $\\lambda$, chu kì $T$ và tần số $f$ là:",
                "options": [
                    "$\\lambda = v \\cdot f$",
                    "$v = \\lambda \\cdot T$",
                    "$\\lambda = \\dfrac{v}{f} = v \\cdot T$",
                    "$f = \\lambda \\cdot v$",
                ],
                "correct_index": 2,
                "explanation_markdown": "Trong một chu kì $T$, sóng truyền đi được quãng đường $\\lambda = vT = v/f$.",
            },
            {
                "prompt_markdown": "Khi một sóng cơ truyền từ không khí vào nước thì đại lượng nào sau đây **không đổi**?",
                "options": [
                    "Tần số sóng",
                    "Bước sóng",
                    "Tốc độ truyền sóng",
                    "Cả bước sóng và tốc độ truyền sóng",
                ],
                "correct_index": 0,
                "explanation_markdown": "Tần số sóng chỉ phụ thuộc vào nguồn phát nên không đổi khi chuyển môi trường.",
            },
            {
                "prompt_markdown": "Một sóng cơ có tần số $f = 10\\text{ Hz}$ truyền với tốc độ $v = 4\\text{ m/s}$. Bước sóng của sóng này bằng:",
                "options": [
                    "$40\\text{ cm}$",
                    "$2{,}5\\text{ m}$",
                    "$4\\text{ m}$",
                    "$40\\text{ m}$",
                ],
                "correct_index": 0,
                "explanation_markdown": "$\\lambda = v/f = 4/10 = 0{,}4\\text{ m} = 40\\text{ cm}$.",
            },
            {
                "prompt_markdown": "Trên một phương truyền sóng, khoảng cách giữa $5$ đỉnh sóng liên tiếp đo được là $2{,}4\\text{ m}$. Bước sóng bằng:",
                "options": [
                    "$0{,}48\\text{ m}$",
                    "$0{,}60\\text{ m}$",
                    "$0{,}80\\text{ m}$",
                    "$1{,}20\\text{ m}$",
                ],
                "correct_index": 1,
                "explanation_markdown": "Giữa $5$ đỉnh sóng liên tiếp có $4\\lambda = 2{,}4\\text{ m} \\Rightarrow \\lambda = 0{,}60\\text{ m}$.",
            },
            {
                "prompt_markdown": "Hai điểm nằm trên cùng một phương truyền sóng cách nhau một đoạn $d = \\dfrac{3\\lambda}{2}$ thì dao động:",
                "options": [
                    "Cùng pha",
                    "Vuông pha",
                    "Ngược pha",
                    "Lệch pha $\\pi/3$",
                ],
                "correct_index": 2,
                "explanation_markdown": "$\\Delta\\varphi = \\dfrac{2\\pi d}{\\lambda} = 3\\pi$ (bội lẻ của $\\pi$) nên hai điểm ngược pha.",
            },
            {
                "prompt_markdown": "Một sóng hình sin có phương trình $u = 6\\cos(20\\pi t - 0{,}5\\pi x)\\ (\\text{cm})$, trong đó $x$ tính bằng mét và $t$ tính bằng giây. Bước sóng của sóng này là:",
                "options": [
                    "$2\\text{ m}$",
                    "$4\\text{ m}$",
                    "$0{,}5\\text{ m}$",
                    "$6\\text{ m}$",
                ],
                "correct_index": 1,
                "explanation_markdown": "Đối chiếu $\\dfrac{2\\pi x}{\\lambda} = 0{,}5\\pi x \\Rightarrow \\lambda = \\dfrac{2}{0{,}5} = 4\\text{ m}$.",
            },
            {
                "prompt_markdown": "Một sóng có biên độ $A = 2\\text{ cm}$, tần số góc $\\omega = 10\\text{ rad/s}$ truyền đi với bước sóng $\\lambda = 0{,}5\\text{ m}$. Tốc độ dao động cực đại của phần tử môi trường là:",
                "options": [
                    "$5\\text{ m/s}$",
                    "$0{,}2\\text{ m/s}$",
                    "$20\\text{ m/s}$",
                    "$0{,}5\\text{ m/s}$",
                ],
                "correct_index": 1,
                "explanation_markdown": "$v_{\\max} = \\omega A = 10 \\times 0{,}02 = 0{,}2\\text{ m/s}$.",
            },
            {
                "prompt_markdown": "Trên cùng một phương truyền sóng, hai điểm gần nhau nhất dao động vuông pha cách nhau $12\\text{ cm}$. Bước sóng của sóng đó là:",
                "options": [
                    "$24\\text{ cm}$",
                    "$36\\text{ cm}$",
                    "$48\\text{ cm}$",
                    "$6\\text{ cm}$",
                ],
                "correct_index": 2,
                "explanation_markdown": "Hai điểm gần nhất vuông pha cách nhau $\\lambda/4 = 12\\text{ cm} \\Rightarrow \\lambda = 48\\text{ cm}$.",
            },
        ],
    },
    # =========================================================================
    # BÀI 9: SÓNG NGANG, SÓNG DỌC VÀ SỰ TRUYỀN NĂNG LƯỢNG CỦA SÓNG CƠ
    # =========================================================================
    {
        "id": "phys-11-kntt-bai-09",
        "subject_id": "physics",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương II: Sóng",
        "title": "Sóng ngang, sóng dọc và sự truyền năng lượng của sóng cơ",
        "summary": "Phân biệt sóng ngang và sóng dọc, môi trường truyền sóng, khái niệm cường độ sóng cầu và ứng dụng thực tế của sóng âm, hạ âm, siêu âm và sóng địa chấn.",
        "sim_type": "wave_interference",
        "sim_config": {
            "mode": "prop",
            "waveForm": "longitudinal",
            "freq": 2.0,
            "speed": 4.0,
            "probeDist": 2.0,
        },
        "sort_order": 9,
        "theory_markdown": r"""### I. Mục tiêu bài học (Chuẩn GDPT 2018)
- So sánh và phân biệt được **sóng ngang** với **sóng dọc** dựa vào phương dao động của phần tử môi trường so với phương truyền sóng.
- Nêu được điều kiện môi trường truyền của từng loại sóng (rắn, lỏng, khí) và giải thích các ví dụ điển hình như sóng âm, sóng trên dây, sóng địa chấn $P$ và $S$.
- Định nghĩa và vận dụng được công thức **cường độ sóng** $I = \dfrac{E}{S \cdot t} = \dfrac{P}{S}$ đối với nguồn phát sóng cầu đẳng hướng.
- Nhận biết được thang phân loại sóng âm (hạ âm, âm nghe được, siêu âm) cùng ứng dụng trong cảm biến siêu âm, y học và địa vật lí.

---

### 1. Sóng ngang và sóng dọc

![So sánh sóng ngang và sóng dọc](/uploads/phys_diag/bai9_songngang_doc.svg)

Dựa vào mối quan hệ giữa **phương dao động** của các phần tử môi trường và **phương truyền sóng**, sóng cơ được chia làm hai loại cơ bản:

| Tiêu chí | Sóng ngang | Sóng dọc |
|---|---|---|
| **Phương dao động** | **Vuông góc** với phương truyền sóng | **Trùng** với phương truyền sóng |
| **Đặc điểm biến dạng** | Tạo nên các đỉnh sóng (lồi) và hõm sóng (lõm) | Tạo nên các vùng **nén** và vùng **giãn** xen kẽ |
| **Môi trường truyền** | Chỉ truyền trong **chất rắn** và trên **bề mặt chất lỏng** | Truyền được trong cả **chất rắn, chất lỏng và chất khí** |
| **Ví dụ điển hình** | Sóng trên dây đàn, sóng mặt nước, sóng địa chấn thứ cấp $S$ | Sóng âm trong không khí, sóng trên lò xo dọc, sóng địa chấn sơ cấp $P$ |

> ✅ **Ghi nhớ cốt lõi:** Sóng cơ (cả sóng ngang lẫn sóng dọc) đều **không truyền được trong chân không** vì cần môi trường vật chất có tính đàn hồi để truyền tương tác.

---

### 2. Sự truyền năng lượng và cường độ sóng

Trong quá trình truyền sóng, năng lượng dao động được truyền từ nguồn ra các lớp phần tử môi trường xung quanh. Để đặc trưng cho mật độ năng lượng sóng truyền qua một đơn vị diện tích trong một đơn vị thời gian, ta định nghĩa **cường độ sóng** $I$:

**Định nghĩa cường độ sóng:**
$$I = \frac{E}{S \cdot t} = \frac{P}{S}$$

Trong đó: $E$ ($\text{J}$) là năng lượng sóng truyền qua diện tích $S$ ($\text{m}^2$) đặt vuông góc với phương truyền sóng trong thời gian $t$ ($\text{s}$); $P$ ($\text{W}$) là công suất nguồn sóng; $I$ có đơn vị là $\text{W/m}^2$.

Với một **nguồn điểm phát sóng cầu đẳng hướng** trong môi trường đồng nhất không hấp thụ năng lượng, mặt sóng ở khoảng cách $r$ là mặt cầu có diện tích $S = 4\pi r^2$:

**Cường độ sóng cầu theo khoảng cách r:**
$$I = \frac{P}{4\pi r^2}$$

> 💡 **Lưu ý giải toán:** Với cùng một nguồn phát công suất không đổi, cường độ sóng tỉ lệ nghịch với bình phương khoảng cách: $\dfrac{I_2}{I_1} = \left(\dfrac{r_1}{r_2}\right)^2$. Khi khoảng cách tăng $k$ lần thì cường độ sóng giảm $k^2$ lần.

---

### 3. Sóng âm, hạ âm và siêu âm

Sóng âm là sóng cơ truyền trong chất rắn, lỏng, khí (trong không khí và chất lỏng, sóng âm là **sóng dọc**). Tốc độ truyền âm phụ thuộc vào bản chất và nhiệt độ môi trường, thường thoả mãn $v_{\text{rắn}} > v_{\text{lỏng}} > v_{\text{khí}}$.

- **Hạ âm ($f < 16\text{ Hz}$):** Tai người không nghe thấy; thường phát sinh từ động đất, núi lửa, sóng thần và được voi, cá voi sử dụng để liên lạc tầm xa.
- **Âm nghe được ($16\text{ Hz} \le f \le 20\,000\text{ Hz}$):** Gây cảm giác âm thanh ở tai người; âm có tần số càng cao thì nghe càng **bổng** (cao độ lớn).
- **Siêu âm ($f > 20\,000\text{ Hz}$):** Có bước sóng ngắn, truyền thẳng tốt; ứng dụng rộng rãi trong siêu âm chẩn đoán y khoa, dò tìm khuyết tật kim loại, sonar hàng hải và cảm biến đo khoảng cách.

> 🔬 **Thực tế & Thực hành Lab Sagedawn:** Chuyển sang chế độ sóng dọc (`waveForm: "longitudinal"`) trong phòng Lab Sagedawn để quan sát từng vòng lò xo chỉ dao động qua lại tại chỗ trong khi vùng nén và vùng giãn tiến đều về phía trước.
""",
        "exercises": [
            {
                "source_label": "Cơ bản · Phân loại sóng ngang và sóng dọc",
                "prompt_markdown": "Xét bốn loại sóng sau: (1) Sóng âm từ loa phát thanh truyền trong không khí; (2) Sóng truyền trên dây đàn piano khi búa gõ; (3) Sóng địa chấn sơ cấp $P$ trong lòng Trái Đất; (4) Sóng địa chấn thứ cấp $S$ trong lớp vỏ Trái Đất.\n\na) Hãy phân loại mỗi sóng là sóng ngang hay sóng dọc.\n\nb) Giải thích vì sao các nhà địa vật lí biết lõi ngoài của Trái Đất ở trạng thái lỏng dựa vào việc quan sát sóng $P$ và sóng $S$.",
                "hint_markdown": "Sóng ngang không truyền được trong lòng chất lỏng và chất khí, trong khi sóng dọc truyền được qua cả ba thể rắn, lỏng, khí.",
                "solution_markdown": "a) **Phân loại:**\n- **Sóng dọc:** (1) Sóng âm trong không khí; (3) Sóng địa chấn sơ cấp $P$.\n- **Sóng ngang:** (2) Sóng trên dây đàn piano; (4) Sóng địa chấn thứ cấp $S$.\n\nb) **Giải thích cấu tạo lõi ngoài Trái Đất:**\nKhi động đất xảy ra, các trạm địa chấn ở phía đối diện Trái Đất vẫn ghi nhận được sóng dọc $P$ xuyên qua tâm Trái Đất nhưng hoàn toàn không ghi nhận được sóng ngang $S$ đi qua vùng lõi ngoài. Do sóng ngang chỉ truyền được trong chất rắn còn sóng dọc truyền được trong cả chất rắn và chất lỏng, các nhà khoa học kết luận lõi ngoài Trái Đất tồn tại ở **trạng thái lỏng**.",
            },
            {
                "source_label": "Cơ bản · Cường độ sóng cầu",
                "prompt_markdown": "Một còi báo động công suất phát âm $P = 12{,}56\\text{ W}$ phát sóng âm cầu đẳng hướng trong không khí (bỏ qua sự hấp thụ của môi trường, lấy $\\pi \\approx 3{,}14$). Tính cường độ âm tại điểm $M$ cách còi $r = 10\\text{ m}$.",
                "hint_markdown": "Sử dụng công thức cường độ sóng cầu $I = \\dfrac{P}{4\\pi r^2}$.",
                "solution_markdown": "Cường độ âm tại điểm $M$ cách nguồn $r = 10\\text{ m}$ là:\n$$I = \\frac{P}{4\\pi r^2} = \\frac{12{,}56}{4 \\times 3{,}14 \\times 10^2} = \\frac{12{,}56}{1256} = 0{,}01\\text{ W/m}^2 = 10^{-2}\\text{ W/m}^2$$",
            },
            {
                "source_label": "Thông hiểu · Sóng dọc trên lò xo đàn hồi",
                "prompt_markdown": "Một đầu lò xo dài được kích thích dao động dọc theo trục của nó với tần số $f = 3\\text{ Hz}$, tạo ra các vùng nén và vùng giãn truyền đi với tốc độ $v = 4{,}5\\text{ m/s}$. Tính khoảng cách giữa hai tâm vùng nén liên tiếp và khoảng cách ngắn nhất giữa một tâm vùng nén và một tâm vùng giãn.",
                "hint_markdown": "Khoảng cách giữa hai tâm nén liên tiếp bằng một bước sóng $\\lambda$; từ tâm nén đến tâm giãn gần nhất bằng $\\lambda/2$.",
                "solution_markdown": "1. **Khoảng cách giữa hai tâm vùng nén liên tiếp (bước sóng $\\lambda$):**\n$$\\lambda = \\frac{v}{f} = \\frac{4{,}5}{3} = 1{,}5\\text{ m}$$\n\n2. **Khoảng cách ngắn nhất giữa tâm vùng nén và tâm vùng giãn:**\n$$d = \\frac{\\lambda}{2} = \\frac{1{,}5}{2} = 0{,}75\\text{ m}$$",
                "lab_params": {"mode": "prop", "waveForm": "longitudinal", "freq": 3.0, "speed": 4.5, "probeDist": 1.5},
            },
            {
                "source_label": "Thông hiểu · Sự suy giảm cường độ theo khoảng cách",
                "prompt_markdown": "Một nguồn âm điểm phát sóng cầu đẳng hướng gây ra cường độ âm $I_1 = 8 \\times 10^{-5}\\text{ W/m}^2$ tại điểm $A$ cách nguồn $r_1 = 5\\text{ m}$.\n\na) Tính cường độ âm tại điểm $B$ cách nguồn $r_2 = 20\\text{ m}$.\n\nb) Để cảm biến đo được cường độ âm $I_3 = 2 \\times 10^{-4}\\text{ W/m}^2$ thì cần đặt cảm biến cách nguồn bao xa?",
                "hint_markdown": "Với cùng nguồn sóng cầu: $I_1 r_1^2 = I_2 r_2^2 = I_3 r_3^2$.",
                "solution_markdown": "a) **Cường độ âm tại $B$ ($r_2 = 20\\text{ m}$):**\n$$I_2 = I_1 \\left(\\frac{r_1}{r_2}\\right)^2 = 8 \\times 10^{-5} \\times \\left(\\frac{5}{20}\\right)^2 = 8 \\times 10^{-5} \\times \\frac{1}{16} = 5 \\times 10^{-6}\\text{ W/m}^2$$\n\nb) **Khoảng cách để có cường độ $I_3 = 2 \\times 10^{-4}\\text{ W/m}^2$:**\n$$r_3 = r_1 \\sqrt{\\frac{I_1}{I_3}} = 5 \\sqrt{\\frac{8 \\times 10^{-5}}{2 \\times 10^{-4}}} = 5\\sqrt{0{,}4} = \\sqrt{10} \\approx 3{,}16\\text{ m}$$",
            },
            {
                "source_label": "Vận dụng · Cảm biến siêu âm đo mực nước",
                "prompt_markdown": "Một cảm biến siêu âm lắp trên nắp bể chứa phát xung siêu âm tần số $f = 50\\text{ kHz}$ thẳng đứng xuống mặt nước và thu được xung phản xạ sau khoảng thời gian $\\Delta t = 12\\text{ ms}$. Biết tốc độ truyền âm trong không khí là $v = 340\\text{ m/s}$. Tính khoảng cách từ cảm biến tới mặt nước và bước sóng của xung siêu âm.",
                "hint_markdown": "Xung siêu âm đi xuống mặt nước rồi phản xạ quay lại cảm biến nên tổng quãng đường bằng $2h$.",
                "solution_markdown": "1. **Khoảng cách từ cảm biến tới mặt nước:**\n$$h = \\frac{v \\cdot \\Delta t}{2} = \\frac{340 \\times 12 \\times 10^{-3}}{2} = 2{,}04\\text{ m}$$\n\n2. **Bước sóng của xung siêu âm trong không khí:**\n$$\\lambda = \\frac{v}{f} = \\frac{340}{50\\,000} = 6{,}8 \\times 10^{-3}\\text{ m} = 6{,}8\\text{ mm}$$",
                "lab_params": {"mode": "prop", "waveForm": "longitudinal", "freq": 5.0, "speed": 3.4, "probeDist": 0.68},
            },
            {
                "source_label": "Vận dụng · Định vị tâm chấn động đất",
                "prompt_markdown": "Trong một trận động đất, sóng dọc $P$ lan truyền với tốc độ $v_P = 8{,}0\\text{ km/s}$ còn sóng ngang $S$ lan truyền với tốc độ $v_S = 4{,}8\\text{ km/s}$. Một trạm địa chấn ghi nhận sóng $P$ truyền đến trước sóng $S$ đúng $\\Delta t = 25\\text{ s}$. Tính khoảng cách từ trạm địa chấn tới tâm chấn.",
                "hint_markdown": "Hiệu thời gian truyền từ tâm chấn đến trạm là $\\Delta t = \\dfrac{d}{v_S} - \\dfrac{d}{v_P}$.",
                "solution_markdown": "Gọi $d$ ($\\text{km}$) là khoảng cách từ tâm chấn đến trạm địa chấn. Thời gian chênh lệch giữa hai sóng là:\n$$\\Delta t = \\frac{d}{v_S} - \\frac{d}{v_P} = d\\left(\\frac{1}{4{,}8} - \\frac{1}{8{,}0}\\right) = d \\cdot \\frac{8{,}0 - 4{,}8}{4{,}8 \\times 8{,}0} = d \\cdot \\frac{3{,}2}{38{,}4} = \\frac{d}{12}$$\n\nSuy ra khoảng cách tới tâm chấn:\n$$d = 12 \\times \\Delta t = 12 \\times 25 = 300\\text{ km}$$",
                "lab_params": {"mode": "prop", "waveForm": "longitudinal", "freq": 2.0, "speed": 8.0, "probeDist": 4.0},
            },
            {
                "source_label": "Vận dụng cao · Năng lượng sóng và công suất loa",
                "prompt_markdown": "Một micro có diện tích màng thu $S_0 = 2{,}5\\text{ cm}^2$ đặt vuông góc với phương truyền âm ở khoảng cách $r = 15\\text{ m}$ so với một loa phát sóng cầu đẳng hướng. Trong thời gian $t = 20\\text{ s}$, màng thu nhận được năng lượng âm $E = 4 \\times 10^{-6}\\text{ J}$. Bỏ qua sự hấp thụ của không khí, tính cường độ âm tại micro và công suất phát âm của loa (lấy $\\pi \\approx 3{,}14$).",
                "hint_markdown": "Đổi $S_0$ ra $\\text{m}^2$, tính $I = \\dfrac{E}{S_0 t}$, sau đó suy ra $P = I \\cdot 4\\pi r^2$.",
                "solution_markdown": "1. **Cường độ âm tại vị trí đặt micro:**\nĐổi $S_0 = 2{,}5\\text{ cm}^2 = 2{,}5 \\times 10^{-4}\\text{ m}^2$.\n$$I = \\frac{E}{S_0 \\cdot t} = \\frac{4 \\times 10^{-6}}{2{,}5 \\times 10^{-4} \\times 20} = \\frac{4 \\times 10^{-6}}{5 \\times 10^{-3}} = 8 \\times 10^{-4}\\text{ W/m}^2$$\n\n2. **Công suất phát âm của loa:**\n$$P = I \\cdot 4\\pi r^2 = 8 \\times 10^{-4} \\times 4 \\times 3{,}14 \\times 15^2 = 8 \\times 10^{-4} \\times 2826 \\approx 2{,}26\\text{ W}$$",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Sóng ngang là sóng trong đó phương dao động của các phần tử môi trường:",
                "options": [
                    "Trùng với phương truyền sóng",
                    "Vuông góc với phương truyền sóng",
                    "Hợp với phương truyền sóng một góc $45^\\circ$",
                    "Luôn nằm theo phương thẳng đứng",
                ],
                "correct_index": 1,
                "explanation_markdown": "Sóng ngang có phương dao động của các phần tử môi trường vuông góc với phương truyền sóng.",
            },
            {
                "prompt_markdown": "Sóng dọc **không** thể truyền được trong môi trường nào sau đây?",
                "options": [
                    "Không khí",
                    "Nước biển",
                    "Thanh thép",
                    "Chân không",
                ],
                "correct_index": 3,
                "explanation_markdown": "Sóng cơ nói chung không thể truyền trong chân không vì không có phần tử vật chất đàn hồi.",
            },
            {
                "prompt_markdown": "Sóng ngang truyền được trong các môi trường nào?",
                "options": [
                    "Chỉ trong chất khí và chất lỏng",
                    "Trong chất rắn và trên bề mặt chất lỏng",
                    "Trong cả chất rắn, lỏng, khí",
                    "Chỉ trong chân không",
                ],
                "correct_index": 1,
                "explanation_markdown": "Sóng ngang chỉ truyền trong chất rắn và trên bề mặt chất lỏng.",
            },
            {
                "prompt_markdown": "Đơn vị đo cường độ sóng trong hệ SI là:",
                "options": [
                    "$\\text{J/m}^2$",
                    "$\\text{W/m}$",
                    "$\\text{W/m}^2$",
                    "$\\text{W}\\cdot\\text{s}$",
                ],
                "correct_index": 2,
                "explanation_markdown": "Cường độ sóng $I = P/S$ có đơn vị là oát trên mét vuông ($\\text{W/m}^2$).",
            },
            {
                "prompt_markdown": "Trong không khí, sóng âm do loa phát ra là:",
                "options": [
                    "Sóng ngang",
                    "Sóng dọc",
                    "Sóng điện từ",
                    "Sóng dừng",
                ],
                "correct_index": 1,
                "explanation_markdown": "Trong chất khí, sóng cơ chỉ có thể truyền dưới dạng sóng dọc (nén và giãn không khí dọc theo phương truyền).",
            },
            {
                "prompt_markdown": "Sóng siêu âm là sóng cơ có tần số:",
                "options": [
                    "Nhỏ hơn $16\\text{ Hz}$",
                    "Từ $16\\text{ Hz}$ đến $20\\,000\\text{ Hz}$",
                    "Lớn hơn $20\\,000\\text{ Hz}$",
                    "Bằng đúng $1000\\text{ Hz}$",
                ],
                "correct_index": 2,
                "explanation_markdown": "Siêu âm có tần số vượt ngưỡng nghe của tai người ($f > 20\\,000\\text{ Hz}$).",
            },
            {
                "prompt_markdown": "Một nguồn điểm phát sóng cầu đẳng hướng. Nếu tăng khoảng cách từ điểm khảo sát đến nguồn lên gấp $3$ lần thì cường độ sóng tại đó:",
                "options": [
                    "Giảm $3$ lần",
                    "Giảm $9$ lần",
                    "Tăng $3$ lần",
                    "Giảm $6$ lần",
                ],
                "correct_index": 1,
                "explanation_markdown": "Do $I \\propto 1/r^2$, khi $r$ tăng $3$ lần thì $I$ giảm $3^2 = 9$ lần.",
            },
            {
                "prompt_markdown": "Tốc độ truyền âm trong các môi trường thường xếp theo thứ tự giảm dần là:",
                "options": [
                    "Khí > Lỏng > Rắn",
                    "Lỏng > Rắn > Khí",
                    "Rắn > Lỏng > Khí",
                    "Rắn = Lỏng = Khí",
                ],
                "correct_index": 2,
                "explanation_markdown": "Môi trường càng đặc và đàn hồi lớn thì tốc độ truyền âm càng cao: $v_{\\text{rắn}} > v_{\\text{lỏng}} > v_{\\text{khí}}$.",
            },
            {
                "prompt_markdown": "Một sóng dọc truyền trên lò xo có bước sóng $\\lambda = 80\\text{ cm}$. Khoảng cách ngắn nhất giữa một tâm vùng nén và một tâm vùng giãn là:",
                "options": [
                    "$20\\text{ cm}$",
                    "$40\\text{ cm}$",
                    "$80\\text{ cm}$",
                    "$160\\text{ cm}$",
                ],
                "correct_index": 1,
                "explanation_markdown": "Khoảng cách ngắn nhất từ tâm nén đến tâm giãn là $\\lambda/2 = 40\\text{ cm}$.",
            },
            {
                "prompt_markdown": "Sóng có tần số $f = 10\\text{ Hz}$ truyền trong không khí thuộc loại:",
                "options": [
                    "Âm nghe được",
                    "Siêu âm",
                    "Hạ âm",
                    "Sóng điện từ",
                ],
                "correct_index": 2,
                "explanation_markdown": "Vì $f = 10\\text{ Hz} < 16\\text{ Hz}$ nên đây là sóng hạ âm.",
            },
        ],
    },
    # =========================================================================
    # BÀI 10: THỰC HÀNH: ĐO TẦN SỐ CỦA SÓNG ÂM
    # =========================================================================
    {
        "id": "phys-11-kntt-bai-10",
        "subject_id": "physics",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương II: Sóng",
        "title": "Thực hành: Đo tần số của sóng âm",
        "summary": "Nguyên lí đo chu kì và tần số sóng âm bằng micro kết nối dao động kí điện tử, kĩ thuật đọc thang quét TIME/DIV và phương pháp xử lí sai số thực nghiệm.",
        "sim_type": "sound_frequency",
        "sim_config": {
            "forkFreq": 440,
            "distanceCm": 20,
        },
        "sort_order": 10,
        "theory_markdown": r"""### I. Mục tiêu bài học (Chuẩn GDPT 2018)
- Trình bày được nguyên lí chuyển đổi dao động âm thành tín hiệu điện và cách hiển thị đồ thị dao động âm trên màn hình dao động kí điện tử.
- Thiết kế và tiến hành đúng quy trình thí nghiệm đo chu kì $T$ và tần số $f$ của âm thoa hoặc nguồn phát âm chuẩn.
- Đọc chính xác số ô ngang trên lưới toạ độ kết hợp hệ số quét thời gian (`TIME/DIV`) để tính $T$ và $f$.
- Xử lí số liệu thực nghiệm, tính sai số tuyệt đối, sai số tỉ đối và viết đúng kết quả phép đo $f = \bar{f} \pm \Delta f$.

---

### 1. Nguyên lí đo tần số sóng âm bằng dao động kí

![Sơ đồ bố trí thí nghiệm đo tần số sóng âm bằng dao động kí](/uploads/phys_diag/bai10_song_am.svg)

Màng rung của **micro** dao động cưỡng bức đúng bằng tần số của sóng âm truyền tới và biến đổi dao động cơ này thành điện áp xoay chiều cùng tần số. Khi đưa tín hiệu điện áp vào **dao động kí điện tử**, màn hình sẽ vẽ đồ thị điện áp theo thời gian (dạng hình sin đối với âm đơn sắc từ âm thoa).

Nếu trên màn hình, $n$ chu kì sóng liên tiếp trải rộng đúng $N$ ô ngang và núm hệ số quét ngang đặt ở giá trị $k_t$ ($\text{ms/ô}$ hoặc $\mu\text{s/ô}$), thì chu kì và tần số sóng âm được xác định bởi:

**Công thức tính chu kì và tần số từ màn hình dao động kí:**
$$T = \frac{N \cdot k_t}{n}, \qquad f = \frac{1}{T}$$

> 💡 **Lưu ý giải toán:** Để giảm sai số đọc vạch chia, luôn đo bề rộng $N$ của **nhiều chu kì liên tiếp** ($n = 3 \div 5$) rồi chia cho $n$, đồng thời nhớ đổi $T$ từ mili-giây ($\text{ms}$) sang giây ($1\text{ ms} = 10^{-3}\text{ s}$) trước khi tính $f = 1/T$.

---

### 2. Dụng cụ và quy trình thí nghiệm

| STT | Thiết bị / Dụng cụ | Vai trò trong thí nghiệm |
|---|---|---|
| 1 | Bộ âm thoa có hộp cộng hưởng và búa cao su | Tạo nguồn sóng âm đơn sắc ổn định |
| 2 | Micro điện động và dây cáp tín hiệu | Thu sóng âm và chuyển thành tín hiệu điện |
| 3 | Dao động kí điện tử (hoặc cảm biến âm + phần mềm) | Hiển thị đồ thị sóng âm theo thời gian |
| 4 | Giá đỡ và thước đo khoảng cách | Giữ micro ổn định trước miệng hộp cộng hưởng |

**Quy trình tiến hành 5 bước:**
1. Lắp micro cố định hướng vào miệng hộp cộng hưởng của âm thoa (khoảng cách ban đầu $15 \div 25\text{ cm}$), nối micro với kênh vào `CH1` của dao động kí.
2. Bật dao động kí, điều chỉnh mức khuếch đại dọc (`VOLTS/DIV`) và chế độ kích đồng bộ (`TRIGGER`) để đường tín hiệu nằm gọn giữa màn hình.
3. Dùng búa cao su gõ nhẹ vào nhánh âm thoa; chỉnh núm quét ngang (`TIME/DIV`) sao cho trên màn hình hiện rõ từ $2$ đến $5$ chu kì sóng.
4. Nhấn nút dừng hình (`HOLD/STOP`), đọc số ô ngang $N$ ứng với $n$ chu kì liên tiếp và ghi vào bảng số liệu.
5. Lặp lại phép đo ít nhất $3 \div 5$ lần (hoặc đổi âm thoa tần số khác / thay đổi khoảng cách micro để kiểm chứng).

---

### 3. Xử lí số liệu và đánh giá sai số

Sau $m$ lần đo độc lập thu được các giá trị $T_1, T_2, \dots, T_m$:

**Giá trị trung bình và sai số tuyệt đối của chu kì:**
$$\bar{T} = \frac{T_1 + T_2 + \dots + T_m}{m}, \qquad \Delta T = \overline{\Delta T} + \Delta T_{\text{dc}}$$

Trong đó $\overline{\Delta T} = \dfrac{|\bar{T} - T_1| + \dots + |\bar{T} - T_m|}{m}$ là sai số ngẫu nhiên trung bình và $\Delta T_{\text{dc}}$ là sai số dụng cụ.

**Tần số trung bình và sai số tuyệt đối của tần số:**
$$\bar{f} = \frac{1}{\bar{T}}, \qquad \Delta f = \bar{f} \cdot \frac{\Delta T}{\bar{T}}$$

> 🔬 **Thực tế & Thực hành Lab Sagedawn:** Trong mô phỏng **Đo tần số sóng âm (`sound_frequency`)**, hãy thay đổi `forkFreq` từ $250\text{ Hz}$ đến $1000\text{ Hz}$ và kéo thanh `distanceCm` để thấy tần số chỉ làm thay đổi độ mau – thưa của sóng ngang, còn khoảng cách chỉ làm thay đổi biên độ dọc.
""",
        "exercises": [
            {
                "source_label": "Cơ bản · Đọc tần số trên dao động kí",
                "prompt_markdown": "Trên màn hình dao động kí đang hiển thị tín hiệu hình sin thu từ một âm thoa chuẩn, núm chọn thời gian quét ngang đặt ở mức $k_t = 0{,}5\\text{ ms/ô}$. Người đo quan sát thấy $2$ chu kì hoàn chỉnh chiếm đúng $8$ ô ngang. Tính chu kì $T$ và tần số $f$ của âm thoa.",
                "hint_markdown": "Tính tổng thời gian của $2$ chu kì bằng $8 \\times 0{,}5\\text{ ms}$, chia cho $2$ để tìm $T$ rồi đổi sang giây.",
                "solution_markdown": "1. **Chu kì của sóng âm:**\n$$T = \\frac{N \\cdot k_t}{n} = \\frac{8 \\times 0{,}5}{2} = 2{,}0\\text{ ms} = 2{,}0 \\times 10^{-3}\\text{ s}$$\n\n2. **Tần số của âm thoa:**\n$$f = \\frac{1}{T} = \\frac{1}{2{,}0 \\times 10^{-3}} = 500\\text{ Hz}$$",
                "lab_params": {"forkFreq": 500, "distanceCm": 20},
            },
            {
                "source_label": "Cơ bản · Chọn thang quét ngang tối ưu",
                "prompt_markdown": "Một dây đàn phát ra âm cơ bản có tần số $f = 250\\text{ Hz}$. Nếu màn hình dao động kí có chiều rộng $10$ ô ngang và các mức thang quét sẵn có là $0{,}2\\text{ ms/ô}$, $1{,}0\\text{ ms/ô}$ và $5{,}0\\text{ ms/ô}$, hãy tính số ô chiếm bởi $1$ chu kì ở mức $1{,}0\\text{ ms/ô}$ và cho biết nên chọn thang quét nào để quan sát rõ từ $2$ đến $3$ chu kì.",
                "hint_markdown": "Tính $T = 1/f$ theo đơn vị $\\text{ms}$, sau đó chia $T$ cho từng mức thang quét để xem số chu kì hiển thị trên $10$ ô.",
                "solution_markdown": "1. **Chu kì sóng âm:**\n$$T = \\frac{1}{f} = \\frac{1}{250} = 4{,}0 \\times 10^{-3}\\text{ s} = 4{,}0\\text{ ms}$$\n\n2. **Số ô ứng với $1$ chu kì ở mức $1{,}0\\text{ ms/ô}$:**\n$$N_1 = \\frac{4{,}0}{1{,}0} = 4\\text{ ô}$$\n\n3. **Chọn thang quét tối ưu:**\n- Ở mức $0{,}2\\text{ ms/ô}$: $1$ chu kì cần $20$ ô (không thấy trọn $1$ chu kì).\n- Ở mức $1{,}0\\text{ ms/ô}$: màn hình $10$ ô hiển thị đúng $\\dfrac{10}{4} = 2{,}5$ chu kì (rõ nét, dễ đọc).\n- Ở mức $5{,}0\\text{ ms/ô}$: màn hình $10$ ô chứa tới $12{,}5$ chu kì (quá dày).\n\nVậy nên chọn thang quét **$1{,}0\\text{ ms/ô}$**.",
                "lab_params": {"forkFreq": 250, "distanceCm": 25},
            },
            {
                "source_label": "Thông hiểu · Ảnh hưởng của khoảng cách micro",
                "prompt_markdown": "Trong thí nghiệm đo tần số âm thoa chuẩn $f = 440\\text{ Hz}$, giữ nguyên lực gõ và tất cả các núm chỉnh trên dao động kí, nhưng dịch chuyển micro ra xa hộp cộng hưởng từ khoảng cách $10\\text{ cm}$ tới $40\\text{ cm}$. Hình ảnh đồ thị sóng trên màn hình thay đổi như thế nào về chu kì hiển thị và biên độ đỉnh sóng? Giải thích.",
                "hint_markdown": "Tần số âm chỉ phụ thuộc nguồn phát, còn năng lượng sóng âm phân tán ra không gian khi truyền đi xa.",
                "solution_markdown": "1. **Bề rộng ngang của một chu kì:** Hoàn toàn **không thay đổi**, vì tần số và chu kì sóng âm chỉ phụ thuộc vào nguồn dao động (âm thoa $440\\text{ Hz}$), không phụ thuộc khoảng cách tới micro.\n\n2. **Độ cao đỉnh sóng (biên độ):** **Giảm mạnh** khi đưa micro ra xa. Vì sóng âm lan truyền ra không gian theo dạng sóng cầu, năng lượng phân bố trên diện tích mặt cầu tăng tỉ lệ với $r^2$ (kèm theo một phần suy hao do môi trường), nên cường độ âm và biên độ dao động tại màng micro giảm nhanh.",
                "lab_params": {"forkFreq": 440, "distanceCm": 40},
            },
            {
                "source_label": "Thông hiểu · Tần số và bước sóng của tiếng sáo",
                "prompt_markdown": "Khi thu sóng âm phát ra từ một ống sáo ở thang quét $k_t = 0{,}25\\text{ ms/ô}$, người ta đo được khoảng cách giữa $6$ đỉnh sóng liên tiếp trên màn hình bằng đúng $10$ ô ngang. Tính tần số âm thanh và bước sóng của âm đó trong không khí (biết tốc độ truyền âm $v = 340\\text{ m/s}$).",
                "hint_markdown": "Khoảng cách giữa $6$ đỉnh sóng liên tiếp tương ứng với $5$ chu kì sóng.",
                "solution_markdown": "1. **Chu kì và tần số sóng âm:**\nGiữa $6$ đỉnh sóng liên tiếp có $n = 6 - 1 = 5$ chu kì:\n$$T = \\frac{10 \\times 0{,}25}{5} = 0{,}5\\text{ ms} = 5 \\times 10^{-4}\\text{ s}$$\n$$f = \\frac{1}{T} = \\frac{1}{5 \\times 10^{-4}} = 2000\\text{ Hz}$$\n\n2. **Bước sóng trong không khí:**\n$$\\lambda = \\frac{v}{f} = \\frac{340}{2000} = 0{,}17\\text{ m} = 17\\text{ cm}$$",
                "lab_params": {"forkFreq": 2000, "distanceCm": 15},
            },
            {
                "source_label": "Vận dụng · Xử lí số liệu và tính sai số",
                "prompt_markdown": "Một nhóm học sinh đo chu kì sóng âm của một âm thoa chuẩn trong $4$ lần thí nghiệm độc lập, thu được các kết quả: $T_1 = 1{,}24\\text{ ms}$, $T_2 = 1{,}26\\text{ ms}$, $T_3 = 1{,}25\\text{ ms}$, $T_4 = 1{,}25\\text{ ms}$. Biết sai số dụng cụ $\\Delta T_{\\text{dc}} = 0{,}01\\text{ ms}$. Tính $\\bar{T}$, $\\Delta T$, $\\bar{f}$, $\\Delta f$ và viết kết quả đo tần số dưới dạng $f = \\bar{f} \\pm \\Delta f$.",
                "hint_markdown": "Tính $\\bar{T}$ và $\\overline{\\Delta T}$ trước, rồi dùng $\\bar{f} = 1/\\bar{T}$ và $\\Delta f = \\bar{f} \\cdot (\\Delta T / \\bar{T})$.",
                "solution_markdown": "1. **Chu kì trung bình và sai số chu kì:**\n$$\\bar{T} = \\frac{1{,}24 + 1{,}26 + 1{,}25 + 1{,}25}{4} = 1{,}25\\text{ ms} = 1{,}25 \\times 10^{-3}\\text{ s}$$\nSai số ngẫu nhiên từng lần: $|\\Delta T_1| = 0{,}01\\text{ ms}$, $|\\Delta T_2| = 0{,}01\\text{ ms}$, $|\\Delta T_3| = 0$, $|\\Delta T_4| = 0$.\n$$\\overline{\\Delta T} = \\frac{0{,}01 + 0{,}01 + 0 + 0}{4} = 0{,}005\\text{ ms}$$\n$$\\Delta T = \\overline{\\Delta T} + \\Delta T_{\\text{dc}} = 0{,}005 + 0{,}01 = 0{,}015\\text{ ms}$$\n\n2. **Tần số trung bình và sai số tần số:**\n$$\\bar{f} = \\frac{1}{1{,}25 \\times 10^{-3}} = 800\\text{ Hz}$$\n$$\\Delta f = \\bar{f} \\cdot \\frac{\\Delta T}{\\bar{T}} = 800 \\times \\frac{0{,}015}{1{,}25} = 9{,}6 \\approx 10\\text{ Hz}$$\n\n3. **Kết quả phép đo:**\n$$f = (800 \\pm 10)\\text{ Hz}$$",
                "lab_params": {"forkFreq": 800, "distanceCm": 20},
            },
            {
                "source_label": "Vận dụng · So sánh độ cao của hai âm thoa",
                "prompt_markdown": "Giữ cố định thang quét ngang $k_t = 0{,}5\\text{ ms/ô}$ trên dao động kí. Khi đo âm thoa thứ nhất, thấy $3$ chu kì chiếm $7{,}5$ ô; khi đo âm thoa thứ hai, thấy $4$ chu kì chiếm $8$ ô. Tính tần số từng âm thoa và cho biết âm thoa nào phát ra âm cao hơn.",
                "hint_markdown": "Áp dụng $T = N k_t / n$ cho từng âm thoa; âm có tần số lớn hơn thì nghe cao (bổng) hơn.",
                "solution_markdown": "1. **Âm thoa thứ nhất:**\n$$T_1 = \\frac{7{,}5 \\times 0{,}5}{3} = 1{,}25\\text{ ms} = 1{,}25 \\times 10^{-3}\\text{ s} \\implies f_1 = \\frac{1}{T_1} = 800\\text{ Hz}$$\n\n2. **Âm thoa thứ hai:**\n$$T_2 = \\frac{8 \\times 0{,}5}{4} = 1{,}0\\text{ ms} = 1{,}0 \\times 10^{-3}\\text{ s} \\implies f_2 = \\frac{1}{T_2} = 1000\\text{ Hz}$$\n\n3. **So sánh:** Vì $f_2 > f_1$ ($1000\\text{ Hz} > 800\\text{ Hz}$) nên **âm thoa thứ hai** phát ra âm cao hơn.",
            },
            {
                "source_label": "Vận dụng cao · Giảm sai số tỉ đối khi đo nhiều chu kì",
                "prompt_markdown": "Trong bài thực hành đo chu kì sóng âm trên dao động kí, biết sai số tuyệt đối khi đọc bề rộng lưới chia luôn là $\\delta N = 0{,}1\\text{ ô}$ và mỗi chu kì sóng chiếm $2{,}0\\text{ ô}$. Hãy tính sai số tỉ đối của phép đo chu kì $T$ trong hai trường hợp: (a) chỉ đo $1$ chu kì; (b) đo liên tiếp $5$ chu kì rồi chia cho $5$. Từ đó rút ra kết luận thực nghiệm.",
                "hint_markdown": "Sai số tỉ đối khi đo tổng bề rộng $N$ là $\\delta T = \\dfrac{\\delta N}{N}$.",
                "solution_markdown": "1. **Trường hợp đo $1$ chu kì ($N_1 = 2{,}0\\text{ ô}$):**\n$$\\delta T_1 = \\frac{\\delta N}{N_1} = \\frac{0{,}1}{2{,}0} = 0{,}05 = 5\\%$$\n\n2. **Trường hợp đo $5$ chu kì liên tiếp ($N_5 = 5 \\times 2{,}0 = 10{,}0\\text{ ô}$):**\n$$\\delta T_5 = \\frac{\\delta N}{N_5} = \\frac{0{,}1}{10{,}0} = 0{,}01 = 1\\%$$\n\n3. **Kết luận:** Đo tổng bề rộng của $n$ chu kì liên tiếp rồi chia cho $n$ giúp giảm sai số tỉ đối đi $n$ lần (ở đây giảm $5$ lần), nâng cao rõ rệt độ chính xác của phép đo tần số.",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Trong thí nghiệm đo tần số sóng âm, vai trò của micro là:",
                "options": [
                    "Khuếch đại trực tiếp tốc độ truyền âm trong không khí",
                    "Chuyển dao động sóng âm thành tín hiệu điện xoay chiều cùng tần số",
                    "Thay đổi bước sóng âm thanh cho dễ quan sát",
                    "Tạo ra sóng dừng trên màn hình dao động kí",
                ],
                "correct_index": 1,
                "explanation_markdown": "Micro thu dao động cơ của sóng âm và chuyển đổi thành tín hiệu điện áp xoay chiều có cùng tần số để đưa vào dao động kí.",
            },
            {
                "prompt_markdown": "Trục nằm ngang (trục hoành) trên màn hình dao động kí khi đo sóng âm biểu diễn đại lượng nào?",
                "options": [
                    "Khoảng cách không gian",
                    "Điện áp tín hiệu",
                    "Thời gian",
                    "Cường độ âm",
                ],
                "correct_index": 2,
                "explanation_markdown": "Dao động kí quét chùm tia theo thời gian trên trục ngang với hệ số `TIME/DIV`.",
            },
            {
                "prompt_markdown": "Núm chỉnh `TIME/DIV` trên dao động kí đặt ở $1\\text{ ms/ô}$. Nếu $1$ chu kì sóng chiếm $2{,}5$ ô thì tần số sóng âm bằng:",
                "options": [
                    "$250\\text{ Hz}$",
                    "$400\\text{ Hz}$",
                    "$500\\text{ Hz}$",
                    "$1000\\text{ Hz}$",
                ],
                "correct_index": 1,
                "explanation_markdown": "$T = 2{,}5\\text{ ms} = 2{,}5 \\times 10^{-3}\\text{ s} \\Rightarrow f = 1/T = 400\\text{ Hz}$.",
            },
            {
                "prompt_markdown": "Khi gõ mạnh hơn vào cùng một âm thoa chuẩn, đồ thị sóng âm trên dao động kí thay đổi như thế nào?",
                "options": [
                    "Biên độ dọc tăng lên, chu kì ngang không đổi",
                    "Chu kì ngang tăng lên, biên độ dọc không đổi",
                    "Cả biên độ và tần số đều tăng",
                    "Biên độ giảm xuống, tần số tăng lên",
                ],
                "correct_index": 0,
                "explanation_markdown": "Gõ mạnh hơn làm tăng biên độ dao động (âm to hơn), còn tần số riêng của âm thoa không đổi.",
            },
            {
                "prompt_markdown": "Trên màn hình dao động kí ($k_t = 0{,}2\\text{ ms/ô}$), khoảng cách giữa $4$ đỉnh sóng liên tiếp chiếm $6$ ô ngang. Chu kì của sóng âm là:",
                "options": [
                    "$0{,}3\\text{ ms}$",
                    "$0{,}4\\text{ ms}$",
                    "$0{,}6\\text{ ms}$",
                    "$1{,}2\\text{ ms}$",
                ],
                "correct_index": 1,
                "explanation_markdown": "$4$ đỉnh liên tiếp là $3$ chu kì: $T = (6 \\times 0{,}2)/3 = 0{,}4\\text{ ms}$.",
            },
            {
                "prompt_markdown": "Mối liên hệ đúng giữa sai số tỉ đối của tần số $f$ và sai số tỉ đối của chu kì $T$ trong phép đo gián tiếp $f = 1/T$ là:",
                "options": [
                    "$\\dfrac{\\Delta f}{\\bar{f}} = \\dfrac{\\Delta T}{\\bar{T}}$",
                    "$\\Delta f = \\dfrac{1}{\\Delta T}$",
                    "$\\dfrac{\\Delta f}{\\bar{f}} = 2\\dfrac{\\Delta T}{\\bar{T}}$",
                    "$\\Delta f = \\Delta T$",
                ],
                "correct_index": 0,
                "explanation_markdown": "Với $f = T^{-1}$, sai số tỉ đối của $f$ bằng đúng sai số tỉ đối của $T$: $\\delta f = \\delta T$.",
            },
            {
                "prompt_markdown": "Nếu đặt micro ra xa hộp cộng hưởng của âm thoa hơn thì trên màn hình dao động kí:",
                "options": [
                    "Số chu kì trên màn hình tăng lên",
                    "Số chu kì trên màn hình giảm đi",
                    "Độ cao đỉnh sóng (biên độ) giảm đi",
                    "Sóng biến thành đường thẳng đứng",
                ],
                "correct_index": 2,
                "explanation_markdown": "Càng xa nguồn, cường độ âm và biên độ tín hiệu thu được càng nhỏ, còn chu kì không đổi.",
            },
            {
                "prompt_markdown": "Một âm có tần số $f = 1000\\text{ Hz}$ có chu kì bằng:",
                "options": [
                    "$0{,}1\\text{ ms}$",
                    "$1\\text{ ms}$",
                    "$10\\text{ ms}$",
                    "$100\\text{ ms}$",
                ],
                "correct_index": 1,
                "explanation_markdown": "$T = 1/1000 = 10^{-3}\\text{ s} = 1\\text{ ms}$.",
            },
            {
                "prompt_markdown": "Tại sao trong thí nghiệm cần dùng búa cao su gõ vào âm thoa thay vì dùng vật kim loại cứng?",
                "options": [
                    "Để tăng tốc độ truyền âm trong không khí",
                    "Để hạn chế tạo ra hoạ âm cao và tránh làm hỏng nhánh âm thoa",
                    "Để làm giảm tần số cơ bản của âm thoa",
                    "Để micro không cần dùng nguồn điện",
                ],
                "correct_index": 1,
                "explanation_markdown": "Gõ bằng búa cao su giúp kích thích chủ yếu tần số cơ bản (dạng sin sạch) và bảo vệ âm thoa.",
            },
            {
                "prompt_markdown": "Nếu đo được $\\bar{T} = 2{,}00\\text{ ms}$ với $\\Delta T = 0{,}04\\text{ ms}$ thì sai số tuyệt đối $\\Delta f$ của tần số $f = 500\\text{ Hz}$ là:",
                "options": [
                    "$2\\text{ Hz}$",
                    "$5\\text{ Hz}$",
                    "$10\\text{ Hz}$",
                    "$20\\text{ Hz}$",
                ],
                "correct_index": 2,
                "explanation_markdown": "$\\Delta f = 500 \\times (0{,}04 / 2{,}00) = 10\\text{ Hz}$.",
            },
        ],
    },
    # =========================================================================
    # BÀI 11: SÓNG ĐIỆN TỪ
    # =========================================================================
    {
        "id": "phys-11-kntt-bai-11",
        "subject_id": "physics",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương II: Sóng",
        "title": "Sóng điện từ",
        "summary": "Bản chất sóng ngang của điện từ trường lan truyền, tốc độ ánh sáng trong chân không và môi trường chiết suất n, thang sóng điện từ từ sóng vô tuyến tới tia gamma cùng ứng dụng hiện đại.",
        "sim_type": "em_wave",
        "sim_config": {
            "viewDim": "3d",
            "logFreq": 14.7,
            "eAmpScale": 1.0,
            "speed": 1.0,
        },
        "sort_order": 11,
        "theory_markdown": r"""### I. Mục tiêu bài học (Chuẩn GDPT 2018)
- Nêu được bản chất và các đặc điểm cơ bản của **sóng điện từ**: là sóng ngang, truyền được trong chân không với tốc độ $c \approx 3 \times 10^8\text{ m/s}$, hai vectơ $\vec{E}$ và $\vec{B}$ luôn vuông góc nhau và dao động cùng pha.
- Trình bày được thứ tự các miền bức xạ trong **thang sóng điện từ** theo bước sóng hoặc tần số (sóng vô tuyến, vi ba, hồng ngoại, ánh sáng nhìn thấy, tử ngoại, tia X, tia gamma).
- Vận dụng được công thức $\lambda = \dfrac{c}{f}$ trong chân không và $v = \dfrac{c}{n}$, $\lambda' = \dfrac{\lambda_0}{n}$ trong môi trường trong suốt có chiết suất $n$.
- Liên hệ được ứng dụng của từng miền sóng điện từ trong viễn thông (5G, Wi-Fi, vệ tinh), quang học, y học và thiên văn.

---

### 1. Bản chất và đặc điểm của sóng điện từ

Sóng điện từ là sự lan truyền trong không gian của **điện trường biến thiên** và **từ trường biến thiên** (điện từ trường).

- **Sóng ngang đặc trưng:** Tại mọi điểm trên phương truyền sóng, vectơ cường độ điện trường $\vec{E}$ và vectơ cảm ứng từ $\vec{B}$ luôn **vuông góc với nhau** và **vuông góc với vectơ vận tốc truyền sóng** $\vec{v}$, hợp thành một tam diện thuận $(\vec{E}, \vec{B}, \vec{v})$.
- **Dao động cùng pha:** $\vec{E}$ và $\vec{B}$ luôn biến thiên tuần hoàn theo thời gian với cùng tần số và **cùng pha** nhau.
- **Truyền được trong chân không:** Khác với sóng cơ, sóng điện từ truyền được trong cả chân không với tốc độ cực đại $c = 299\,792\,458\text{ m/s} \approx 3 \times 10^8\text{ m/s}$.
- **Tốc độ trong môi trường trong suốt:** Khi đi vào môi trường có chiết suất $n > 1$, tần số $f$ không đổi nhưng tốc độ và bước sóng giảm $n$ lần:

**Tốc độ và bước sóng điện từ trong chân không và môi trường chiết suất n:**
$$\lambda_0 = \frac{c}{f}, \qquad v = \frac{c}{n}, \qquad \lambda = \frac{\lambda_0}{n}$$

> ✅ **Ghi nhớ cốt lõi:** Mọi bức xạ điện từ (từ sóng radio dài hàng kilômét đến tia gamma nhỏ hơn kích thước hạt nhân) đều có cùng bản chất vật lí và đều truyền trong chân không với cùng tốc độ $c \approx 3 \times 10^8\text{ m/s}$; chúng chỉ khác nhau về **tần số** (và **bước sóng**).

---

### 2. Thang sóng điện từ

![Thang sóng điện từ theo bước sóng và tần số](/uploads/phys_diag/bai11_thang_song_dt.svg)

| Miền sóng điện từ | Khoảng bước sóng trong chân không | Ứng dụng tiêu biểu |
|---|---|---|
| **Sóng vô tuyến** | Từ $1\text{ mm}$ đến $100\text{ km}$ | Phát thanh, truyền hình, mạng di động 4G/5G, Wi-Fi, radar, vệ tinh |
| **Tia hồng ngoại (IR)** | Từ $760\text{ nm}$ đến $1\text{ mm}$ | Điều khiển từ xa, camera ảnh nhiệt, sấy khô nông sản, cáp quang |
| **Ánh sáng nhìn thấy** | Từ $380\text{ nm}$ (tím) đến $760\text{ nm}$ (đỏ) | Chiếu sáng, thị giác, quang hợp, kính hiển vi và kính thiên văn quang học |
| **Tia tử ngoại (UV)** | Từ $10\text{ nm}$ đến $380\text{ nm}$ | Khử trùng nước và dụng cụ y tế, kiểm tra tiền giả, tổng hợp vitamin D |
| **Tia X (Tia Rơn-ghen)** | Từ $10^{-11}\text{ m}$ đến $10^{-8}\text{ m}$ | Chụp X-quang y tế, soi hành lí sân bay, kiểm tra khuyết tật đúc kim loại |
| **Tia gamma ($\gamma$)** | Nhỏ hơn $10^{-11}\text{ m}$ | Xạ trị ung thư, tiệt trùng thực phẩm, nghiên cứu hạt nhân và thiên văn |

> 💡 **Lưu ý giải toán:** Hãy nhớ mốc chuyển đổi nhanh: $1\text{ GHz} = 10^9\text{ Hz}$, $1\text{ MHz} = 10^6\text{ Hz}$, $1\text{ }\mu\text{m} = 10^{-6}\text{ m}$, $1\text{ nm} = 10^{-9}\text{ m}$. Trong bài toán radar hay liên lạc vệ tinh phản xạ, quãng đường sóng đi và về luôn bằng **$2d$**.

> 🔬 **Thực tế & Thực hành Lab Sagedawn:** Mở phòng Lab 3D **Sóng điện từ (`em_wave`)**, xoay không gian 3D để quan sát hai mặt phẳng dao động vuông góc của $\vec{E}$ và $\vec{B}$, đồng thời kéo thanh `logFreq` để duyệt qua toàn bộ thang sóng điện từ từ sóng vô tuyến tới tia gamma.
""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bước sóng Wi-Fi băng tần 5 GHz",
                "prompt_markdown": "Một bộ phát Wi-Fi hiện đại hoạt động ở băng tần $f = 5\\text{ GHz}$. Tính bước sóng của sóng điện từ này trong không khí (lấy $c = 3 \\times 10^8\\text{ m/s}$) và cho biết nó thuộc miền nào trong thang sóng điện từ.",
                "hint_markdown": "Đổi $5\\text{ GHz} = 5 \\times 10^9\\text{ Hz}$ rồi áp dụng $\\lambda = c/f$.",
                "solution_markdown": "1. **Bước sóng của tín hiệu Wi-Fi:**\n$$\\lambda = \\frac{c}{f} = \\frac{3 \\times 10^8}{5 \\times 10^9} = 0{,}06\\text{ m} = 6\\text{ cm}$$\n\n2. **Phân loại:** Vì $\\lambda = 6\\text{ cm}$ nằm trong khoảng từ $1\\text{ mm}$ đến $100\\text{ km}$, sóng này thuộc miền **sóng vô tuyến** (cụ thể là vùng sóng cực ngắn / vi ba).",
                "lab_params": {"viewDim": "3d", "logFreq": 9.7, "eAmpScale": 1.0, "speed": 1.0},
            },
            {
                "source_label": "Cơ bản · Dải tần số ánh sáng nhìn thấy",
                "prompt_markdown": "Ánh sáng nhìn thấy có bước sóng trong chân không trải dài từ $380\\text{ nm}$ (ánh sáng tím) đến $760\\text{ nm}$ (ánh sáng đỏ). Hãy tính dải tần số tương ứng của vùng ánh sáng nhìn thấy.",
                "hint_markdown": "Bước sóng lớn ứng với tần số nhỏ và ngược lại; sử dụng $f = c/\\lambda$ với $1\\text{ nm} = 10^{-9}\\text{ m}$.",
                "solution_markdown": "1. **Tần số nhỏ nhất (ứng với ánh sáng đỏ $\\lambda_{\\text{đỏ}} = 760\\text{ nm}$):**\n$$f_{\\min} = \\frac{3 \\times 10^8}{760 \\times 10^{-9}} \\approx 3{,}95 \\times 10^{14}\\text{ Hz}$$\n\n2. **Tần số lớn nhất (ứng với ánh sáng tím $\\lambda_{\\text{tím}} = 380\\text{ nm}$):**\n$$f_{\\max} = \\frac{3 \\times 10^8}{380 \\times 10^{-9}} \\approx 7{,}89 \\times 10^{14}\\text{ Hz}$$\n\nVậy ánh sáng nhìn thấy có tần số trong khoảng từ $3{,}95 \\times 10^{14}\\text{ Hz}$ đến $7{,}89 \\times 10^{14}\\text{ Hz}$.",
                "lab_params": {"viewDim": "3d", "logFreq": 14.7, "eAmpScale": 1.0, "speed": 1.0},
            },
            {
                "source_label": "Thông hiểu · Độ trễ tín hiệu vệ tinh địa tĩnh",
                "prompt_markdown": "Một vệ tinh viễn thông địa tĩnh quay đồng bộ với Trái Đất ở độ cao $h = 36\\,000\\text{ km}$ so với mặt đất. Tín hiệu truyền hình được phát thẳng từ trạm mặt đất lên vệ tinh rồi lập tức phát ngược xuống trạm thu gần đó. Tính độ trễ thời gian tối thiểu của tín hiệu (lấy $c = 3 \\times 10^8\\text{ m/s}$).",
                "hint_markdown": "Tổng quãng đường sóng điện từ truyền đi là $s = 2h$, thời gian trễ $t = s/c$.",
                "solution_markdown": "Tổng quãng đường sóng điện từ đi từ trạm phát lên vệ tinh rồi trở về trạm thu là:\n$$s = 2h = 2 \\times 36\\,000\\text{ km} = 72\\,000\\text{ km} = 7{,}2 \\times 10^7\\text{ m}$$\n\nĐộ trễ thời gian tối thiểu:\n$$t = \\frac{s}{c} = \\frac{7{,}2 \\times 10^7}{3 \\times 10^8} = 0{,}24\\text{ s}$$",
            },
            {
                "source_label": "Thông hiểu · Phân loại các bức xạ điện từ",
                "prompt_markdown": "Cho bốn bức xạ điện từ có bước sóng trong chân không lần lượt là: $\\lambda_1 = 15\\text{ m}$, $\\lambda_2 = 10\\text{ }\\mu\\text{m}$, $\\lambda_3 = 250\\text{ nm}$ và $\\lambda_4 = 0{,}05\\text{ nm}$.\n\na) Sắp xếp bốn bức xạ theo thứ tự **tần số tăng dần**.\n\nb) Gọi tên miền sóng điện từ của từng bức xạ và nêu một ứng dụng thực tế tương ứng.",
                "hint_markdown": "Tần số tỉ lệ nghịch với bước sóng ($f = c/\\lambda$), nên tần số tăng dần khi bước sóng giảm dần.",
                "solution_markdown": "a) **Thứ tự tần số tăng dần** (tương ứng bước sóng giảm dần):\n$$\\lambda_1\\ (15\\text{ m}) \\to \\lambda_2\\ (10\\text{ }\\mu\\text{m}) \\to \\lambda_3\\ (250\\text{ nm}) \\to \\lambda_4\\ (0{,}05\\text{ nm})$$\nSuy ra $f_1 < f_2 < f_3 < f_4$.\n\nb) **Tên miền sóng và ứng dụng:**\n- $\\lambda_1 = 15\\text{ m}$: **Sóng vô tuyến** — dùng trong phát thanh, liên lạc vô tuyến sóng ngắn.\n- $\\lambda_2 = 10\\text{ }\\mu\\text{m}$: **Tia hồng ngoại** — dùng trong camera ảnh nhiệt, cảm biến thân nhiệt.\n- $\\lambda_3 = 250\\text{ nm}$: **Tia tử ngoại** — dùng khử trùng nước uống và dụng cụ y tế.\n- $\\lambda_4 = 0{,}05\\text{ nm} = 5 \\times 10^{-11}\\text{ m}$: **Tia X** — dùng chụp X-quang chẩn đoán xương khớp.",
                "lab_params": {"viewDim": "2d", "logFreq": 15.1, "eAmpScale": 1.0, "speed": 1.0},
            },
            {
                "source_label": "Vận dụng · Sóng ánh sáng trong lõi cáp quang",
                "prompt_markdown": "Hệ thống truyền dẫn cáp quang sử dụng tia laser hồng ngoại có bước sóng trong chân không $\\lambda_0 = 1550\\text{ nm}$. Khi đi vào lõi sợi quang bằng thuỷ tinh có chiết suất $n = 1{,}50$, hãy tính tần số, tốc độ truyền và bước sóng của ánh sáng đó bên trong lõi sợi quang.",
                "hint_markdown": "Tần số không đổi khi ánh sáng đi vào thuỷ tinh; dùng $v = c/n$ và $\\lambda = \\lambda_0 / n$.",
                "solution_markdown": "1. **Tần số ánh sáng (không đổi):**\n$$f = \\frac{c}{\\lambda_0} = \\frac{3 \\times 10^8}{1550 \\times 10^{-9}} \\approx 1{,}94 \\times 10^{14}\\text{ Hz}$$\n\n2. **Tốc độ truyền trong lõi sợi quang:**\n$$v = \\frac{c}{n} = \\frac{3 \\times 10^8}{1{,}50} = 2{,}0 \\times 10^8\\text{ m/s}$$\n\n3. **Bước sóng trong lõi sợi quang:**\n$$\\lambda = \\frac{\\lambda_0}{n} = \\frac{1550}{1{,}50} \\approx 1033\\text{ nm}$$",
                "lab_params": {"viewDim": "3d", "logFreq": 14.3, "eAmpScale": 1.0, "speed": 1.0},
            },
            {
                "source_label": "Vận dụng · Radar hàng không định vị máy bay",
                "prompt_markdown": "Một trạm radar kiểm soát không lưu phát ra xung sóng điện từ có tần số $f = 3\\text{ GHz}$ hướng tới một máy bay và thu được xung phản xạ sau khoảng thời gian $\\Delta t = 0{,}4\\text{ ms}$. Tính khoảng cách từ trạm radar tới máy bay và bước sóng của xung radar.",
                "hint_markdown": "Khoảng cách đến máy bay là $d = \\dfrac{c \\cdot \\Delta t}{2}$.",
                "solution_markdown": "1. **Khoảng cách từ trạm radar đến máy bay:**\n$$d = \\frac{c \\cdot \\Delta t}{2} = \\frac{3 \\times 10^8 \\times 0{,}4 \\times 10^{-3}}{2} = 60\\,000\\text{ m} = 60\\text{ km}$$\n\n2. **Bước sóng của xung radar:**\n$$\\lambda = \\frac{c}{f} = \\frac{3 \\times 10^8}{3 \\times 10^9} = 0{,}1\\text{ m} = 10\\text{ cm}$$",
            },
            {
                "source_label": "Vận dụng cao · Hướng của vectơ điện trường và từ trường",
                "prompt_markdown": "Một sóng điện từ phẳng đơn sắc tần số $f = 60\\text{ MHz}$ truyền trong chân không theo chiều dương trục $Oz$ (hướng thẳng đứng lên trên). Tại thời điểm $t_0$ và tại điểm $M$, vectơ cường độ điện trường $\\vec{E}$ đạt cực đại hướng theo chiều dương trục $Ox$ (hướng Đông).\n\na) Tính bước sóng của sóng điện từ này.\n\nb) Xác định hướng và trạng thái của vectơ cảm ứng từ $\\vec{B}$ tại $M$ lúc $t_0$.\n\nc) Tại cùng thời điểm $t_0$, xác định hướng của $\\vec{E}$ và $\\vec{B}$ tại điểm $N$ nằm trên trục $Oz$ cách $M$ một đoạn $2{,}5\\text{ m}$.",
                "hint_markdown": "Áp dụng quy tắc tam diện thuận $(\\vec{E}, \\vec{B}, \\vec{v})$ và so sánh khoảng cách $MN$ với bước sóng $\\lambda$.",
                "solution_markdown": "a) **Bước sóng:**\n$$\\lambda = \\frac{c}{f} = \\frac{3 \\times 10^8}{60 \\times 10^6} = 5{,}0\\text{ m}$$\n\nb) **Vectơ $\\vec{B}$ tại $M$ lúc $t_0$:**\n- Vì $\\vec{E}$ và $\\vec{B}$ dao động cùng pha nên khi $\\vec{E}$ đạt cực đại thì $\\vec{B}$ cũng **đạt cực đại**.\n- Theo quy tắc tam diện thuận $(\\vec{E}, \\vec{B}, \\vec{v})$: $\\vec{E}$ hướng $+Ox$ (Đông), $\\vec{v}$ hướng $+Oz$ (lên trên) $\\implies$ $\\vec{B}$ hướng theo chiều dương trục **$+Oy$ (hướng Bắc)**.\n\nc) **Trạng thái tại $N$ cách $M$ đoạn $2{,}5\\text{ m}$:**\nTa có $MN = 2{,}5\\text{ m} = \\dfrac{\\lambda}{2}$, nên dao động điện từ tại $N$ **ngược pha** với tại $M$.\nDo đó tại $N$ lúc $t_0$: $\\vec{E}$ đạt cực đại hướng **$-Ox$ (hướng Tây)** và $\\vec{B}$ đạt cực đại hướng **$-Oy$ (hướng Nam)**.",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Phát biểu nào sau đây là **đúng** về bản chất của sóng điện từ?",
                "options": [
                    "Sóng điện từ là sóng dọc và không truyền được trong chân không",
                    "Sóng điện từ là sóng ngang và truyền được trong chân không",
                    "Vectơ $\\vec{E}$ và $\\vec{B}$ luôn dao động ngược pha nhau",
                    "Vectơ $\\vec{E}$ luôn song song với phương truyền sóng",
                ],
                "correct_index": 1,
                "explanation_markdown": "Sóng điện từ là sóng ngang, truyền được trong chân không, có $\\vec{E} \\perp \\vec{B} \\perp \\vec{v}$ và $\\vec{E}, \\vec{B}$ cùng pha.",
            },
            {
                "prompt_markdown": "Trong chân không, tất cả các sóng điện từ đều truyền với tốc độ xấp xỉ:",
                "options": [
                    "$340\\text{ m/s}$",
                    "$3 \\times 10^5\\text{ m/s}$",
                    "$3 \\times 10^8\\text{ m/s}$",
                    "$3 \\times 10^{10}\\text{ m/s}$",
                ],
                "correct_index": 2,
                "explanation_markdown": "Tốc độ sóng điện từ trong chân không là $c \\approx 3 \\times 10^8\\text{ m/s}$.",
            },
            {
                "prompt_markdown": "Trong thang sóng điện từ, thứ tự sắp xếp nào sau đây có **bước sóng giảm dần**?",
                "options": [
                    "Tia gamma, tia X, ánh sáng nhìn thấy, sóng vô tuyến",
                    "Sóng vô tuyến, tia hồng ngoại, ánh sáng nhìn thấy, tia tử ngoại",
                    "Tia tử ngoại, ánh sáng nhìn thấy, tia hồng ngoại, tia X",
                    "Ánh sáng nhìn thấy, sóng vô tuyến, tia hồng ngoại, tia gamma",
                ],
                "correct_index": 1,
                "explanation_markdown": "Bước sóng giảm dần từ sóng vô tuyến $\\to$ hồng ngoại $\\to$ ánh sáng nhìn thấy $\\to$ tử ngoại $\\to$ tia X $\\to$ tia gamma.",
            },
            {
                "prompt_markdown": "Bức xạ điện từ nào sau đây được dùng phổ biến trong điều khiển từ xa (remote) của ti-vi và điều hoà?",
                "options": [
                    "Tia X",
                    "Tia tử ngoại",
                    "Tia hồng ngoại",
                    "Tia gamma",
                ],
                "correct_index": 2,
                "explanation_markdown": "Điều khiển từ xa gia dụng sử dụng LED phát tia hồng ngoại có bước sóng khoảng $940\\text{ nm}$.",
            },
            {
                "prompt_markdown": "Một đài phát thanh FM phát sóng ở tần số $f = 100\\text{ MHz}$. Bước sóng của sóng này trong không khí là:",
                "options": [
                    "$0{,}3\\text{ m}$",
                    "$3\\text{ m}$",
                    "$30\\text{ m}$",
                    "$300\\text{ m}$",
                ],
                "correct_index": 1,
                "explanation_markdown": "$\\lambda = (3 \\times 10^8) / (100 \\times 10^6) = 3\\text{ m}$.",
            },
            {
                "prompt_markdown": "Khi sóng ánh sáng truyền từ không khí vào nước có chiết suất $n = 4/3$ thì:",
                "options": [
                    "Tần số tăng $4/3$ lần, bước sóng không đổi",
                    "Tần số không đổi, bước sóng giảm $4/3$ lần",
                    "Tốc độ tăng $4/3$ lần, tần số giảm $4/3$ lần",
                    "Cả tốc độ và bước sóng đều không đổi",
                ],
                "correct_index": 1,
                "explanation_markdown": "Tần số ánh sáng không đổi; tốc độ và bước sóng đều giảm $n = 4/3$ lần.",
            },
            {
                "prompt_markdown": "Trong các bức xạ sau, bức xạ nào có **tần số lớn nhất**?",
                "options": [
                    "Ánh sáng tím",
                    "Tia hồng ngoại",
                    "Tia X",
                    "Tia gamma",
                ],
                "correct_index": 3,
                "explanation_markdown": "Tia gamma có bước sóng ngắn nhất nên có tần số lớn nhất trong thang sóng điện từ.",
            },
            {
                "prompt_markdown": "Ánh sáng màu vàng có bước sóng $580\\text{ nm}$ trong chân không nằm trong miền:",
                "options": [
                    "Tia tử ngoại",
                    "Ánh sáng nhìn thấy",
                    "Tia hồng ngoại",
                    "Sóng vô tuyến",
                ],
                "correct_index": 1,
                "explanation_markdown": "Khoảng $380\\text{ nm} \\div 760\\text{ nm}$ là miền ánh sáng nhìn thấy.",
            },
            {
                "prompt_markdown": "Tại một điểm có sóng điện từ truyền qua, vectơ $\\vec{E}$ và vectơ $\\vec{B}$ luôn:",
                "options": [
                    "Cùng phương và cùng pha",
                    "Vuông góc nhau và vuông pha",
                    "Vuông góc nhau và cùng pha",
                    "Ngược chiều nhau và ngược pha",
                ],
                "correct_index": 2,
                "explanation_markdown": "$\\vec{E}$ và $\\vec{B}$ luôn vuông góc về phương không gian và dao động cùng pha theo thời gian.",
            },
            {
                "prompt_markdown": "Bức xạ có bước sóng $0{,}1\\text{ nm}$ ($10^{-10}\\text{ m}$) được dùng để chụp ảnh xương trong y tế thuộc miền:",
                "options": [
                    "Tia tử ngoại",
                    "Tia hồng ngoại",
                    "Tia X",
                    "Sóng vi ba",
                ],
                "correct_index": 2,
                "explanation_markdown": "Bước sóng $10^{-10}\\text{ m}$ nằm trong dải tia X ($10^{-11}\\text{ m} \\div 10^{-8}\\text{ m}$).",
            },
        ],
    },
    # =========================================================================
    # BÀI 12: GIAO THOA SÓNG
    # =========================================================================
    {
        "id": "phys-11-kntt-bai-12",
        "subject_id": "physics",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương II: Sóng",
        "title": "Giao thoa sóng",
        "summary": "Hiện tượng giao thoa của hai sóng kết hợp trên mặt nước, điều kiện cực đại và cực tiểu giao thoa, thí nghiệm giao thoa ánh sáng hai khe Y-âng và công thức khoảng vân.",
        "sim_type": "wave_interference",
        "sim_config": {
            "focusTopic": "wave_interference_water",
            "mode": "water",
            "srcSepCm": 10,
            "waterLambdaCm": 2.4,
            "oppositePhase": False,
            "slitAMm": 1.0,
            "screenDM": 2.0,
            "lightNm": 600,
            "screenXMm": 1.2,
        },
        "sort_order": 12,
        "theory_markdown": r"""### I. Mục tiêu bài học (Chuẩn GDPT 2018)
- Mô tả được hiện tượng **giao thoa sóng** trên mặt nước và nêu đúng điều kiện để hai nguồn là **hai nguồn kết hợp** (cùng tần số và hiệu số pha không đổi theo thời gian).
- Viết và vận dụng được điều kiện về hiệu đường đi để một điểm là cực đại hoặc cực tiểu giao thoa, đồng thời đếm được số vân cực đại, cực tiểu trên đoạn nối hai nguồn.
- Giải thích được thí nghiệm **giao thoa ánh sáng với hai khe Y-âng**, tính được khoảng vân $i = \dfrac{\lambda D}{a}$, vị trí vân sáng, vân tối và bước sóng ánh sáng.
- Quan sát trực quan hệ vân hypebol trên mặt nước và hệ vân sáng – tối của ánh sáng đơn sắc/trắng trên phòng Lab 2D/3D Sagedawn.

---

### 1. Hiện tượng giao thoa sóng cơ

![Sơ đồ giao thoa sóng mặt nước và thí nghiệm hai khe Y-âng](/uploads/phys_diag/bai12_giao_thoa.svg)

Khi hai sóng xuất phát từ **hai nguồn kết hợp** (cùng tần số, có độ lệch pha không đổi theo thời gian) gặp nhau trong không gian, chúng chồng chất lên nhau tạo thành những vị trí cố định dao động với biên độ cực đại xen kẽ những vị trí đứng yên (biên độ cực tiểu). Hiện tượng này gọi là **giao thoa sóng** — tính chất đặc trưng của mọi quá trình sóng.

Xét điểm $M$ cách hai nguồn kết hợp **cùng pha** $S_1, S_2$ các khoảng $d_1, d_2$:

**Điều kiện cực đại và cực tiểu giao thoa (hai nguồn cùng pha):**
$$d_2 - d_1 = k\lambda \quad (\text{cực đại}), \qquad d_2 - d_1 = \left(k + \frac{1}{2}\right)\lambda \quad (\text{cực tiểu}), \quad k \in \mathbb{Z}$$

- Đường trung trực của $S_1 S_2$ là đường cực đại trung tâm ($k = 0$); các đường cực đại và cực tiểu còn lại là các nhánh hypebol nhận $S_1, S_2$ làm tiêu điểm.
- Nếu hai nguồn **ngược pha**, điều kiện cực đại và cực tiểu đổi vai trò cho nhau (đường trung trực trở thành cực tiểu).

> 💡 **Lưu ý giải toán:** Để đếm số cực đại trên đoạn $S_1 S_2$ (hai nguồn cùng pha, không tính hai nguồn), giải bất đẳng thức $-\dfrac{S_1 S_2}{\lambda} < k < \dfrac{S_1 S_2}{\lambda}$; số cực tiểu thoả mãn $-\dfrac{S_1 S_2}{\lambda} < k + 0{,}5 < \dfrac{S_1 S_2}{\lambda}$.

---

### 2. Giao thoa ánh sáng với hai khe Y-âng

Trong thí nghiệm Y-âng, hai khe hẹp song song $S_1, S_2$ cách nhau một khoảng $a$ đóng vai trò hai nguồn sáng kết hợp cùng pha. Trên màn quan sát đặt song song và cách mặt phẳng hai khe một khoảng $D$ ($D \gg a$), ta thu được hệ vân sáng và vân tối song song, cách đều nhau.

**Khoảng vân và vị trí vân sáng, vân tối trong thí nghiệm Y-âng:**
$$i = \frac{\lambda D}{a}, \qquad x_s = k \cdot i \quad (\text{vân sáng}), \qquad x_t = \left(k + \frac{1}{2}\right)i \quad (\text{vân tối})$$

| Đại lượng | Kí hiệu | Đơn vị chuẩn tính nhanh |
|---|---|---|
| Bước sóng ánh sáng | $\lambda$ | $\mu\text{m}$ ($1\text{ }\mu\text{m} = 1000\text{ nm}$) |
| Khoảng cách hai khe | $a$ | $\text{mm}$ |
| Khoảng cách từ hai khe đến màn | $D$ | $\text{m}$ |
| Khoảng vân và toạ độ vân | $i,\ x$ | $\text{mm}$ |

> ✅ **Ghi nhớ cốt lõi:** Khoảng cách giữa hai vân sáng liên tiếp hoặc hai vân tối liên tiếp đều bằng $i$; khoảng cách giữa một vân sáng và một vân tối liền kề bằng $i/2$; khoảng cách giữa $n$ vân sáng liên tiếp bằng $(n - 1)i$.

---

### 3. Giao thoa với ánh sáng trắng

Khi thay ánh sáng đơn sắc bằng **ánh sáng trắng** ($380\text{ nm} \le \lambda \le 760\text{ nm}$):
- Tại chính giữa ($k = 0$), vân sáng của mọi màu đơn sắc trùng nhau tạo thành **vân sáng trung tâm màu trắng**.
- Hai bên vân trung tâm là các dải màu liên tục giống cầu vồng (tím ở trong, đỏ ở ngoài), gọi là **quang phổ bậc $1, 2, \dots$**.

> 🔬 **Thực tế & Thực hành Lab Sagedawn:** Chuyển đổi linh hoạt giữa chế độ **Sóng nước (`mode: "water"`)** và **Khe Y-âng (`mode: "young"`)** trong phòng Lab để so sánh trực tiếp cấu trúc hypebol mặt nước với hệ vân giao thoa ánh sáng đơn sắc và ánh sáng trắng.
""",
        "exercises": [
            {
                "source_label": "Cơ bản · Cực đại và cực tiểu sóng nước",
                "prompt_markdown": "Hai nguồn sóng kết hợp cùng pha $S_1, S_2$ trên mặt nước phát sóng có bước sóng $\\lambda = 2{,}4\\text{ cm}$. Xét điểm $M$ có $d_1 = 14{,}2\\text{ cm},\\ d_2 = 19{,}0\\text{ cm}$ và điểm $N$ có $d_1' = 11{,}0\\text{ cm},\\ d_2' = 14{,}6\\text{ cm}$. Hỏi tại $M$ và $N$ có cực đại hay cực tiểu giao thoa, bậc/thứ mấy?",
                "hint_markdown": "Tính tỉ số $(d_2 - d_1)/\\lambda$: nếu là số nguyên $k$ thì là cực đại bậc $|k|$; nếu là số bán nguyên $k + 0{,}5$ thì là cực tiểu.",
                "solution_markdown": "1. **Tại điểm $M$:**\n$$\\frac{d_2 - d_1}{\\lambda} = \\frac{19{,}0 - 14{,}2}{2{,}4} = \\frac{4{,}8}{2{,}4} = 2$$\nVì tỉ số là số nguyên $k = 2$, tại $M$ là **cực đại giao thoa bậc $2$**.\n\n2. **Tại điểm $N$:**\n$$\\frac{d_2' - d_1'}{\\lambda} = \\frac{14{,}6 - 11{,}0}{2{,}4} = \\frac{3{,}6}{2{,}4} = 1{,}5 = 1 + 0{,}5$$\nVì tỉ số là số bán nguyên, tại $N$ là **cực tiểu giao thoa thứ $2$** (ứng với $k = 1$).",
                "lab_params": {"mode": "water", "srcSepCm": 10, "waterLambdaCm": 2.4, "oppositePhase": False},
            },
            {
                "source_label": "Cơ bản · Khoảng vân giao thoa khe Y-âng",
                "prompt_markdown": "Trong thí nghiệm Y-âng về giao thoa ánh sáng dùng tia laser màu lục có bước sóng $\\lambda = 540\\text{ nm}$, khoảng cách giữa hai khe là $a = 0{,}9\\text{ mm}$, khoảng cách từ mặt phẳng hai khe đến màn là $D = 1{,}5\\text{ m}$. Tính khoảng vân $i$ và khoảng cách từ vân sáng trung tâm đến vân sáng bậc $4$.",
                "hint_markdown": "Đổi $\\lambda = 0{,}54\\text{ }\\mu\\text{m}$ rồi áp dụng $i = \\dfrac{\\lambda D}{a}$ và $x_{s4} = 4i$.",
                "solution_markdown": "1. **Khoảng vân giao thoa:**\nĐổi $\\lambda = 540\\text{ nm} = 0{,}54\\text{ }\\mu\\text{m}$.\n$$i = \\frac{\\lambda D}{a} = \\frac{0{,}54 \\times 1{,}5}{0{,}9} = 0{,}9\\text{ mm}$$\n\n2. **Vị trí vân sáng bậc $4$:**\n$$x_{s4} = 4i = 4 \\times 0{,}9 = 3{,}6\\text{ mm}$$",
                "lab_params": {"mode": "young", "slitAMm": 0.9, "screenDM": 1.5, "lightNm": 540, "screenXMm": 3.6, "isWhiteLight": False},
            },
            {
                "source_label": "Thông hiểu · Số cực đại, cực tiểu trên đoạn nối hai nguồn",
                "prompt_markdown": "Hai nguồn sóng nước kết hợp cùng pha $S_1, S_2$ đặt cách nhau $10\\text{ cm}$, dao động với tần số $f = 25\\text{ Hz}$, tốc độ truyền sóng trên mặt nước là $v = 60\\text{ cm/s}$. Tính số điểm dao động với biên độ cực đại và số điểm đứng yên trên đoạn thẳng nối $S_1 S_2$ (không kể hai nguồn).",
                "hint_markdown": "Tìm $\\lambda = v/f$, rồi giải bất đẳng thức đếm số giá trị nguyên $k$ trong khoảng $(-S_1 S_2 / \\lambda;\\ S_1 S_2 / \\lambda)$.",
                "solution_markdown": "1. **Bước sóng:**\n$$\\lambda = \\frac{v}{f} = \\frac{60}{25} = 2{,}4\\text{ cm}$$\n\n2. **Số điểm cực đại trên đoạn $S_1 S_2$:**\n$$-\\frac{10}{2{,}4} < k < \\frac{10}{2{,}4} \\iff -4{,}17 < k < 4{,}17$$\nCác giá trị nguyên: $k \\in \\{-4, -3, -2, -1, 0, 1, 2, 3, 4\\}$ $\\implies$ có **$9$ cực đại**.\n\n3. **Số điểm cực tiểu trên đoạn $S_1 S_2$:**\n$$-4{,}17 < k + 0{,}5 < 4{,}17 \\iff -4{,}67 < k < 3{,}67$$\nCác giá trị nguyên: $k \\in \\{-4, -3, -2, -1, 0, 1, 2, 3\\}$ $\\implies$ có **$8$ cực tiểu**.",
                "lab_params": {"mode": "water", "srcSepCm": 10, "waterLambdaCm": 2.4, "oppositePhase": False},
            },
            {
                "source_label": "Thông hiểu · Đo bước sóng laser đỏ bằng khe Y-âng",
                "prompt_markdown": "Trong thí nghiệm Y-âng, hai khe cách nhau $a = 1{,}2\\text{ mm}$, màn quan sát cách mặt phẳng hai khe $D = 2{,}4\\text{ m}$. Khoảng cách giữa $7$ vân sáng liên tiếp đo được trên màn là $7{,}8\\text{ mm}$. Tính khoảng vân $i$ và bước sóng $\\lambda$ của chùm tia laser.",
                "hint_markdown": "Khoảng cách giữa $7$ vân sáng liên tiếp bằng $6i$; suy ra $\\lambda = \\dfrac{a \\cdot i}{D}$.",
                "solution_markdown": "1. **Khoảng vân $i$:**\nGiữa $7$ vân sáng liên tiếp có $6$ khoảng vân:\n$$i = \\frac{7{,}8}{7 - 1} = 1{,}3\\text{ mm}$$\n\n2. **Bước sóng của tia laser:**\n$$\\lambda = \\frac{a \\cdot i}{D} = \\frac{1{,}2 \\times 1{,}3}{2{,}4} = 0{,}65\\text{ }\\mu\\text{m} = 650\\text{ nm}$$",
                "lab_params": {"mode": "young", "slitAMm": 1.2, "screenDM": 2.4, "lightNm": 650, "screenXMm": 1.3, "isWhiteLight": False},
            },
            {
                "source_label": "Vận dụng · Đếm số vân trong trường giao thoa",
                "prompt_markdown": "Thực hiện giao thoa ánh sáng Y-âng với $a = 1{,}0\\text{ mm}$, $D = 2{,}0\\text{ m}$, bước sóng $\\lambda = 600\\text{ nm}$. Xét miền giao thoa đối xứng có bề rộng $L = 13{,}2\\text{ mm}$ trên màn. Tính khoảng vân $i$, số vân sáng và số vân tối quan sát được trong miền này.",
                "hint_markdown": "Tính $i$, sau đó kiểm tra các giá trị nguyên $k$ thoả mãn $-L/2 \\le x \\le L/2$.",
                "solution_markdown": "1. **Khoảng vân:**\n$$i = \\frac{\\lambda D}{a} = \\frac{0{,}6 \\times 2{,}0}{1{,}0} = 1{,}2\\text{ mm}$$\n\n2. **Số vân sáng trên miền $L = 13{,}2\\text{ mm}$ (từ $-6{,}6\\text{ mm}$ đến $+6{,}6\\text{ mm}$):**\n$$-\\frac{6{,}6}{1{,}2} \\le k \\le \\frac{6{,}6}{1{,}2} \\iff -5{,}5 \\le k \\le 5{,}5 \\implies k \\in \\{-5, \\dots, 5\\}$$\nCó **$11$ vân sáng**.\n\n3. **Số vân tối trên miền $L$:**\n$$-5{,}5 \\le k + 0{,}5 \\le 5{,}5 \\iff -6 \\le k \\le 5 \\implies k \\in \\{-6, \\dots, 5\\}$$\nCó **$12$ vân tối** (hai mép trường giao thoa trùng đúng vị trí vân tối thứ $6$).",
                "lab_params": {"mode": "young", "slitAMm": 1.0, "screenDM": 2.0, "lightNm": 600, "screenXMm": 1.2, "isWhiteLight": False},
            },
            {
                "source_label": "Vận dụng · Giao thoa hai nguồn ngược pha",
                "prompt_markdown": "Hai nguồn sóng nước kết hợp **ngược pha** $A$ và $B$ đặt cách nhau $12\\text{ cm}$, phát sóng có bước sóng $\\lambda = 3{,}0\\text{ cm}$.\n\na) Hỏi trung điểm $O$ của $AB$ dao động với biên độ cực đại hay đứng yên?\n\nb) Tính số điểm cực đại và số điểm cực tiểu trên đoạn $AB$ (không kể $A, B$).",
                "hint_markdown": "Với hai nguồn ngược pha: cực đại khi $d_2 - d_1 = (k + 0{,}5)\\lambda$; cực tiểu khi $d_2 - d_1 = k\\lambda$.",
                "solution_markdown": "a) **Tại trung điểm $O$:** Có $d_2 - d_1 = 0$, do hai nguồn dao động ngược pha nên hai sóng tới $O$ triệt tiêu nhau $\\implies$ $O$ là điểm **đứng yên (cực tiểu giao thoa)**.\n\nb) **Số cực đại và cực tiểu trên đoạn $AB$:**\n- **Cực đại:** $-\\dfrac{12}{3{,}0} < k + 0{,}5 < \\dfrac{12}{3{,}0} \\iff -4{,}5 < k < 3{,}5 \\implies k \\in \\{-4, -3, -2, -1, 0, 1, 2, 3\\}$: có **$8$ cực đại**.\n- **Cực tiểu:** $-\\dfrac{12}{3{,}0} < k < \\dfrac{12}{3{,}0} \\iff -4 < k < 4 \\implies k \\in \\{-3, -2, -1, 0, 1, 2, 3\\}$: có **$7$ cực tiểu**.",
                "lab_params": {"mode": "water", "srcSepCm": 12, "waterLambdaCm": 3.0, "oppositePhase": True},
            },
            {
                "source_label": "Vận dụng cao · Giao thoa ánh sáng trắng",
                "prompt_markdown": "Chiếu đồng thời ánh sáng trắng có bước sóng $380\\text{ nm} \\le \\lambda \\le 760\\text{ nm}$ vào hai khe Y-âng cách nhau $a = 1{,}0\\text{ mm}$, màn cách hai khe $D = 2{,}0\\text{ m}$.\n\na) Tính bề rộng quang phổ bậc $1$ trên màn.\n\nb) Tại điểm $M$ cách vân sáng trung tâm $x_M = 4{,}2\\text{ mm}$, có bao nhiêu bức xạ đơn sắc cho vân sáng và tính bước sóng của từng bức xạ đó?",
                "hint_markdown": "Bề rộng quang phổ bậc $1$ là $\\Delta x_1 = i_{\\text{đỏ}} - i_{\\text{tím}}$. Tại $M$, rút $\\lambda = \\dfrac{a x_M}{k D}$ rồi chặn khoảng $0{,}38 \\le \\lambda \\le 0{,}76\\ (\\mu\\text{m})$.",
                "solution_markdown": "a) **Bề rộng quang phổ bậc $1$:**\n$$\\Delta x_1 = \\frac{D}{a}(\\lambda_{\\text{đỏ}} - \\lambda_{\\text{tím}}) = \\frac{2{,}0}{1{,}0}(0{,}76 - 0{,}38) = 0{,}76\\text{ mm}$$\n\nb) **Các bức xạ cho vân sáng tại $M$ ($x_M = 4{,}2\\text{ mm}$):**\n$$x_M = k\\frac{\\lambda D}{a} \\implies \\lambda = \\frac{a x_M}{k D} = \\frac{1{,}0 \\times 4{,}2}{k \\times 2{,}0} = \\frac{2{,}1}{k}\\ (\\mu\\text{m})$$\nĐiều kiện bước sóng thuộc vùng ánh sáng trắng:\n$$0{,}38 \\le \\frac{2{,}1}{k} \\le 0{,}76 \\iff 2{,}76 \\le k \\le 5{,}53 \\implies k \\in \\{3, 4, 5\\}$$\n\nVậy có **$3$ bức xạ đơn sắc** cho vân sáng tại $M$:\n- $k = 3 \\implies \\lambda_3 = 0{,}70\\text{ }\\mu\\text{m} = 700\\text{ nm}$ (đỏ).\n- $k = 4 \\implies \\lambda_4 = 0{,}525\\text{ }\\mu\\text{m} = 525\\text{ nm}$ (lục).\n- $k = 5 \\implies \\lambda_5 = 0{,}42\\text{ }\\mu\\text{m} = 420\\text{ nm}$ (tím).",
                "lab_params": {"mode": "young", "slitAMm": 1.0, "screenDM": 2.0, "lightNm": 525, "screenXMm": 4.2, "isWhiteLight": True},
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Hai nguồn sóng kết hợp là hai nguồn dao động cùng phương và có:",
                "options": [
                    "Cùng biên độ và khác tần số",
                    "Cùng tần số và hiệu số pha không đổi theo thời gian",
                    "Cùng bước sóng nhưng pha thay đổi ngẫu nhiên",
                    "Tần số gấp đôi nhau",
                ],
                "correct_index": 1,
                "explanation_markdown": "Điều kiện để tạo vân giao thoa ổn định là hai nguồn có cùng tần số và hiệu số pha không đổi theo thời gian.",
            },
            {
                "prompt_markdown": "Trong giao thoa sóng cơ với hai nguồn cùng pha, điểm $M$ là cực đại giao thoa khi hiệu đường đi $d_2 - d_1$ bằng:",
                "options": [
                    "Số nguyên lần bước sóng ($k\\lambda$)",
                    "Số bán nguyên lần bước sóng ($(k + 0{,}5)\\lambda$)",
                    "Một phần tư bước sóng ($\\lambda/4$)",
                    "Số lẻ lần $\\lambda/4$",
                ],
                "correct_index": 0,
                "explanation_markdown": "Hai nguồn cùng pha cho cực đại tại $d_2 - d_1 = k\\lambda$ ($k \\in \\mathbb{Z}$).",
            },
            {
                "prompt_markdown": "Trên mặt nước có giao thoa của hai nguồn kết hợp cùng pha, khoảng cách giữa hai cực đại liên tiếp nằm trên đoạn thẳng nối hai nguồn bằng:",
                "options": [
                    "$\\lambda$",
                    "$\\lambda/2$",
                    "$\\lambda/4$",
                    "$2\\lambda$",
                ],
                "correct_index": 1,
                "explanation_markdown": "Trên đoạn nối hai nguồn, hai cực đại liên tiếp cách nhau đúng nửa bước sóng ($\\lambda/2$).",
            },
            {
                "prompt_markdown": "Trong thí nghiệm Y-âng về giao thoa ánh sáng đơn sắc, công thức tính khoảng vân $i$ là:",
                "options": [
                    "$i = \\dfrac{\\lambda a}{D}$",
                    "$i = \\dfrac{a D}{\\lambda}$",
                    "$i = \\dfrac{\\lambda D}{a}$",
                    "$i = \\dfrac{D}{\\lambda a}$",
                ],
                "correct_index": 2,
                "explanation_markdown": "Khoảng vân $i = \\dfrac{\\lambda D}{a}$, tỉ lệ thuận với $\\lambda$ và $D$, tỉ lệ nghịch với $a$.",
            },
            {
                "prompt_markdown": "Trong thí nghiệm Y-âng, nếu giữ nguyên $\\lambda, a$ và tăng khoảng cách $D$ từ hai khe đến màn lên gấp đôi thì khoảng vân $i$ sẽ:",
                "options": [
                    "Giảm đi một nửa",
                    "Không thay đổi",
                    "Tăng gấp đôi",
                    "Tăng gấp bốn",
                ],
                "correct_index": 2,
                "explanation_markdown": "Vì $i = \\lambda D / a$ tỉ lệ thuận với $D$, nên tăng $D$ lên $2$ lần thì $i$ tăng $2$ lần.",
            },
            {
                "prompt_markdown": "Trong thí nghiệm Y-âng, vị trí vân tối thứ $3$ tính từ vân sáng trung tâm là:",
                "options": [
                    "$x = 3i$",
                    "$x = 2{,}5i$",
                    "$x = 3{,}5i$",
                    "$x = 1{,}5i$",
                ],
                "correct_index": 1,
                "explanation_markdown": "Các vân tối ở $0{,}5i$ (thứ 1), $1{,}5i$ (thứ 2), $2{,}5i$ (thứ 3).",
            },
            {
                "prompt_markdown": "Thí nghiệm Y-âng có $a = 2\\text{ mm}$, $D = 2\\text{ m}$, bước sóng $\\lambda = 500\\text{ nm}$. Khoảng vân trên màn là:",
                "options": [
                    "$0{,}25\\text{ mm}$",
                    "$0{,}50\\text{ mm}$",
                    "$1{,}00\\text{ mm}$",
                    "$2{,}00\\text{ mm}$",
                ],
                "correct_index": 1,
                "explanation_markdown": "$i = (0{,}5 \\times 2) / 2 = 0{,}50\\text{ mm}$.",
            },
            {
                "prompt_markdown": "Khi thực hiện giao thoa Y-âng bằng ánh sáng trắng, vân sáng trung tâm có màu:",
                "options": [
                    "Đỏ",
                    "Tím",
                    "Trắng",
                    "Vàng",
                ],
                "correct_index": 2,
                "explanation_markdown": "Tại $x = 0$, mọi bước sóng trong ánh sáng trắng đều cho vân sáng bậc $0$ trùng nhau tạo ra vân trung tâm màu trắng.",
            },
            {
                "prompt_markdown": "Hai nguồn sóng nước kết hợp cùng pha cách nhau $15\\text{ cm}$, bước sóng $\\lambda = 4\\text{ cm}$. Số điểm cực đại trên đoạn nối hai nguồn là:",
                "options": [
                    "$7$",
                    "$8$",
                    "$9$",
                    "$6$",
                ],
                "correct_index": 0,
                "explanation_markdown": "$-15/4 < k < 15/4 \\iff -3{,}75 < k < 3{,}75 \\implies k \\in \\{-3, \\dots, 3\\}$: có $7$ cực đại.",
            },
            {
                "prompt_markdown": "Khoảng cách giữa một vân sáng bậc $2$ và một vân sáng bậc $5$ nằm ở **cùng một phía** so với vân trung tâm là:",
                "options": [
                    "$7i$",
                    "$3i$",
                    "$2{,}5i$",
                    "$3{,}5i$",
                ],
                "correct_index": 1,
                "explanation_markdown": "Cùng phía nên $\\Delta x = 5i - 2i = 3i$.",
            },
        ],
    },
    # =========================================================================
    # BÀI 13: SÓNG DỪNG
    # =========================================================================
    {
        "id": "phys-11-kntt-bai-13",
        "subject_id": "physics",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương II: Sóng",
        "title": "Sóng dừng",
        "summary": "Sự phản xạ sóng ở đầu cố định và đầu tự do, cơ chế tạo sóng dừng với các nút và bụng sóng, điều kiện chiều dài dây và cột khí trong các nhạc cụ dây và hơi.",
        "sim_type": "wave_interference",
        "sim_config": {
            "mode": "standing",
            "stringLenM": 1.2,
            "fixedEnds": 2,
            "standSpeed": 24,
            "standFreq": 30,
        },
        "sort_order": 13,
        "theory_markdown": r"""### I. Mục tiêu bài học (Chuẩn GDPT 2018)
- Giải thích được cơ chế hình thành **sóng dừng** là sự giao thoa giữa sóng tới và sóng phản xạ truyền ngược chiều nhau trên cùng một phương truyền.
- Phân biệt được đặc điểm phản xạ sóng tại **đầu cố định** (ngược pha) và **đầu tự do** (cùng pha); xác định đúng vị trí nút sóng, bụng sóng và khoảng cách giữa chúng.
- Vận dụng được điều kiện có sóng dừng trên sợi dây hoặc cột khí có **hai đầu cố định** ($L = k\dfrac{\lambda}{2}$) và **một đầu cố định – một đầu tự do** ($L = (2k+1)\dfrac{\lambda}{4}$).
- Giải thích được nguyên tắc phát âm của đàn dây, sáo và đo tốc độ truyền sóng bằng phương pháp sóng dừng trên Lab Sagedawn.

---

### 1. Sự phản xạ sóng và sự hình thành sóng dừng

![Sơ đồ sóng dừng trên dây với các nút sóng và bụng sóng](/uploads/phys_diag/bai13_songdung.svg)

Khi sóng truyền trên sợi dây gặp vật cản ở đầu dây, sóng sẽ phản xạ ngược trở lại:
- **Phản xạ tại đầu cố định:** Sóng phản xạ luôn **ngược pha** với sóng tới tại điểm phản xạ (đầu cố định là một **nút sóng**).
- **Phản xạ tại đầu tự do:** Sóng phản xạ luôn **cùng pha** với sóng tới tại điểm phản xạ (đầu tự do là một **bụng sóng**).

Sự giao thoa giữa sóng tới và sóng phản xạ tạo nên hệ thống các điểm cố định trong không gian luôn đứng yên gọi là **nút sóng** và các điểm dao động với biên độ cực đại gọi là **bụng sóng** — đó là **sóng dừng**.

- Khoảng cách giữa **hai nút sóng liên tiếp** hoặc **hai bụng sóng liên tiếp** bằng $\dfrac{\lambda}{2}$.
- Khoảng cách giữa **một nút sóng và một bụng sóng liền kề** bằng $\dfrac{\lambda}{4}$.
- Các điểm nằm trong cùng một bó sóng luôn dao động **cùng pha**; hai điểm thuộc hai bó sóng liền kề luôn dao động **ngược pha**.

---

### 2. Điều kiện có sóng dừng trên dây và trong cột khí

| Cấu hình hai đầu | Điều kiện chiều dài $L$ | Tần số tạo sóng dừng | Số nút và số bụng |
|---|---|---|---|
| **Hai đầu cố định** (dây đàn, ống hở 2 đầu) | $L = k\dfrac{\lambda}{2}$ ($k = 1, 2, 3, \dots$) | $f_k = k\dfrac{v}{2L} = k f_1$ | $k$ bó sóng, $k$ bụng, $(k + 1)$ nút |
| **Một đầu cố định, một đầu tự do** (ống kín 1 đầu) | $L = (2k + 1)\dfrac{\lambda}{4}$ ($k = 0, 1, 2, \dots$) | $f_k = (2k + 1)\dfrac{v}{4L} = (2k+1)f_0$ | $(k + 1)$ nút, $(k + 1)$ bụng |

**Điều kiện sóng dừng hai đầu cố định:**
$$L = k\frac{\lambda}{2} \implies f_k = k\frac{v}{2L} \qquad (k = 1, 2, 3, \dots)$$

**Điều kiện sóng dừng một đầu cố định, một đầu tự do:**
$$L = (2k + 1)\frac{\lambda}{4} \implies f_k = (2k + 1)\frac{v}{4L} \qquad (k = 0, 1, 2, \dots)$$

> 💡 **Lưu ý giải toán:** Hiệu hai tần số liên tiếp tạo sóng dừng trên dây hai đầu cố định bằng đúng tần số âm cơ bản $f_1 = \dfrac{v}{2L}$; còn với dây một đầu cố định – một đầu tự do, hiệu hai tần số liên tiếp bằng $2f_0 = \dfrac{v}{2L}$.

---

### 3. Biên độ dao động tại một điểm bất kì trên dây có sóng dừng

Nếu biên độ dao động tại bụng sóng là $A_{\text{bụng}} = 2A$ (với $A$ là biên độ sóng tới), thì một điểm $M$ cách một nút sóng một đoạn $d$ (hoặc cách một bụng sóng một đoạn $d'$) có biên độ dao động là:

**Biên độ dao động tại điểm M trên dây có sóng dừng:**
$$A_M = A_{\text{bụng}}\left|\sin\left(\frac{2\pi d}{\lambda}\right)\right| = A_{\text{bụng}}\left|\cos\left(\frac{2\pi d'}{\lambda}\right)\right|$$

> ✅ **Ghi nhớ cốt lõi:** Trong sóng dừng **không có sự truyền năng lượng** dọc theo phương truyền sóng; năng lượng dao động chỉ chuyển hoá qua lại giữa động năng và thế năng đàn hồi trong từng bó sóng.

> 🔬 **Thực tế & Thực hành Lab Sagedawn:** Chọn chế độ **Sóng dừng (`mode: "standing"`)** trên Lab Sagedawn, thử chuyển `fixedEnds` giữa `2` (hai đầu cố định) và `1` (một đầu tự do), rồi điều chỉnh `standFreq` để tạo $1, 2, 3, 4$ bó sóng và quan sát pha dao động đối lập giữa các bó sóng liền kề.
""",
        "exercises": [
            {
                "source_label": "Cơ bản · Xác định bước sóng và tốc độ sóng dừng",
                "prompt_markdown": "Trên một sợi dây căng ngang dài $L = 1{,}2\\text{ m}$ có hai đầu cố định, khi kích thích rung ở tần số $f = 30\\text{ Hz}$ thì quan sát thấy sóng dừng ổn định với $3$ bó sóng.\n\na) Xác định số nút sóng (tính cả hai đầu dây) và bước sóng $\\lambda$.\n\nb) Tính tốc độ truyền sóng $v$ trên sợi dây.",
                "hint_markdown": "Với $k = 3$ bó sóng trên dây hai đầu cố định: $L = k\\lambda/2$, số nút bằng $k + 1$.",
                "solution_markdown": "a) **Số nút sóng và bước sóng:**\n- Số bó sóng $k = 3 \\implies$ số nút sóng là $k + 1 = 4$ nút (kể cả hai đầu cố định).\n- Từ điều kiện $L = k\\dfrac{\\lambda}{2}$:\n$$\\lambda = \\frac{2L}{k} = \\frac{2 \\times 1{,}2}{3} = 0{,}8\\text{ m}$$\n\nb) **Tốc độ truyền sóng trên dây:**\n$$v = \\lambda f = 0{,}8 \\times 30 = 24\\text{ m/s}$$",
                "lab_params": {"mode": "standing", "stringLenM": 1.2, "fixedEnds": 2, "standSpeed": 24, "standFreq": 30},
            },
            {
                "source_label": "Cơ bản · Âm cơ bản của dây đàn guitar",
                "prompt_markdown": "Một dây đàn guitar dài $L = 0{,}65\\text{ m}$ được căng cố định ở hai đầu. Khi gảy nhẹ vào chính giữa dây, dây rung ở chế độ âm cơ bản ($1$ bó sóng) với tần số $f_1 = 200\\text{ Hz}$. Tính bước sóng và tốc độ truyền sóng ngang trên dây đàn.",
                "hint_markdown": "Âm cơ bản ứng với $k = 1$, tức $L = \\lambda/2$.",
                "solution_markdown": "1. **Bước sóng trên dây đàn:**\n$$L = \\frac{\\lambda}{2} \\implies \\lambda = 2L = 2 \\times 0{,}65 = 1{,}3\\text{ m}$$\n\n2. **Tốc độ truyền sóng trên dây:**\n$$v = \\lambda f_1 = 1{,}3 \\times 200 = 260\\text{ m/s}$$",
                "lab_params": {"mode": "standing", "stringLenM": 0.65, "fixedEnds": 2, "standSpeed": 260, "standFreq": 200},
            },
            {
                "source_label": "Thông hiểu · Thanh đàn hồi một đầu cố định, một đầu tự do",
                "prompt_markdown": "Một thanh đàn hồi dài $L = 0{,}75\\text{ m}$ được kẹp chặt một đầu, đầu còn lại để tự do. Khi kích thích ở tần số $f = 50\\text{ Hz}$, trên thanh xuất hiện sóng dừng với $3$ nút sóng (kể cả đầu kẹp). Tính bước sóng và tốc độ truyền sóng trên thanh.",
                "hint_markdown": "Một đầu cố định, một đầu tự do có $(k + 1)$ nút sóng và $L = (2k + 1)\\dfrac{\\lambda}{4}$.",
                "solution_markdown": "1. **Xác định bậc sóng dừng $k$:**\nSố nút sóng bằng $k + 1 = 3 \\implies k = 2$.\n\n2. **Bước sóng và tốc độ truyền sóng:**\n$$L = (2k + 1)\\frac{\\lambda}{4} = \\frac{5\\lambda}{4} \\implies \\lambda = \\frac{4L}{5} = \\frac{4 \\times 0{,}75}{5} = 0{,}6\\text{ m}$$\n$$v = \\lambda f = 0{,}6 \\times 50 = 30\\text{ m/s}$$",
                "lab_params": {"mode": "standing", "stringLenM": 0.75, "fixedEnds": 1, "standSpeed": 30, "standFreq": 50},
            },
            {
                "source_label": "Thông hiểu · Hai tần số liên tiếp tạo sóng dừng",
                "prompt_markdown": "Trên một sợi dây đàn hồi căng cố định hai đầu, hai tần số liên tiếp tạo ra sóng dừng là $f_1 = 120\\text{ Hz}$ và $f_2 = 160\\text{ Hz}$. Biết tốc độ truyền sóng trên dây là $v = 48\\text{ m/s}$. Tính tần số âm cơ bản $f_0$, chiều dài dây $L$ và số bó sóng ứng với tần số $f_2$.",
                "hint_markdown": "Với dây hai đầu cố định, hiệu hai tần số liên tiếp bằng tần số cơ bản $f_0 = \\dfrac{v}{2L}$.",
                "solution_markdown": "1. **Tần số âm cơ bản $f_0$:**\n$$f_0 = f_2 - f_1 = 160 - 120 = 40\\text{ Hz}$$\n\n2. **Chiều dài sợi dây:**\n$$f_0 = \\frac{v}{2L} \\implies L = \\frac{v}{2f_0} = \\frac{48}{2 \\times 40} = 0{,}6\\text{ m}$$\n\n3. **Số bó sóng ở tần số $f_2 = 160\\text{ Hz}$:**\n$$k_2 = \\frac{f_2}{f_0} = \\frac{160}{40} = 4\\text{ bó sóng}$$",
                "lab_params": {"mode": "standing", "stringLenM": 0.6, "fixedEnds": 2, "standSpeed": 48, "standFreq": 160},
            },
            {
                "source_label": "Vận dụng · Hoạ âm của ống sáo kín một đầu",
                "prompt_markdown": "Một ống sáo hình trụ dài $L = 34\\text{ cm}$, một đầu kín và một đầu hở. Biết tốc độ truyền âm trong không khí là $v = 340\\text{ m/s}$. Tính tần số âm cơ bản và tần số hoạ âm kế tiếp mà cột không khí trong ống có thể cộng hưởng tạo sóng dừng.",
                "hint_markdown": "Ống kín một đầu – hở một đầu tương đương sóng dừng một đầu cố định, một đầu tự do: $f_k = (2k+1)\\dfrac{v}{4L}$.",
                "solution_markdown": "1. **Tần số âm cơ bản ($k = 0$):**\n$$f_0 = \\frac{v}{4L} = \\frac{340}{4 \\times 0{,}34} = 250\\text{ Hz}$$\n\n2. **Tần số hoạ âm kế tiếp ($k = 1$):**\n$$f_1 = 3f_0 = 3 \\times 250 = 750\\text{ Hz}$$",
            },
            {
                "source_label": "Vận dụng · Biên độ điểm bất kì trên dây sóng dừng",
                "prompt_markdown": "Trên một sợi dây dài có sóng dừng ổn định với bước sóng $\\lambda = 24\\text{ cm}$ và biên độ tại bụng sóng là $A_{\\text{bụng}} = 6\\text{ mm}$. Tính biên độ dao động của:\n\na) Điểm $M$ cách một nút sóng gần nhất một đoạn $4\\text{ cm}$.\n\nb) Điểm $N$ cách một bụng sóng gần nhất một đoạn $3\\text{ cm}$.",
                "hint_markdown": "Dùng $A_M = A_{\\text{bụng}}\\left|\\sin\\dfrac{2\\pi d}{\\lambda}\\right|$ cho khoảng cách tới nút và $A_N = A_{\\text{bụng}}\\left|\\cos\\dfrac{2\\pi d'}{\\lambda}\\right|$ cho khoảng cách tới bụng.",
                "solution_markdown": "a) **Biên độ tại $M$ (cách nút $d = 4\\text{ cm}$):**\n$$A_M = 6\\left|\\sin\\left(\\frac{2\\pi \\times 4}{24}\\right)\\right| = 6\\sin\\frac{\\pi}{3} = 3\\sqrt{3} \\approx 5{,}20\\text{ mm}$$\n\nb) **Biên độ tại $N$ (cách bụng $d' = 3\\text{ cm}$):**\n$$A_N = 6\\left|\\cos\\left(\\frac{2\\pi \\times 3}{24}\\right)\\right| = 6\\cos\\frac{\\pi}{4} = 3\\sqrt{2} \\approx 4{,}24\\text{ mm}$$",
            },
            {
                "source_label": "Vận dụng cao · Pha và khoảng cách hai điểm cùng biên độ",
                "prompt_markdown": "Một sợi dây có sóng dừng ổn định với bước sóng $\\lambda = 36\\text{ cm}$ và biên độ tại bụng sóng là $A_b = 4\\text{ cm}$. Xét hai điểm $P$ và $Q$ trên dây có cùng biên độ dao động $2\\text{ cm}$ nằm ở hai bó sóng liền kề nhau.\n\na) Hỏi $P$ và $Q$ dao động cùng pha hay ngược pha?\n\nb) Tính khoảng cách nhỏ nhất và khoảng cách lớn nhất có thể giữa hai vị trí cân bằng của $P$ và $Q$.",
                "hint_markdown": "Tính khoảng cách $d$ từ điểm có biên độ $A_b/2$ tới nút sóng gần nhất ($d = \\lambda/12$), rồi xét hai vị trí đối xứng qua nút chung và hai vị trí ở phía ngoài hai bó liền kề.",
                "solution_markdown": "a) **Pha dao động:** Vì $P$ và $Q$ thuộc hai bó sóng liền kề nhau (nằm hai bên một nút sóng) nên chúng luôn dao động **ngược pha**.\n\nb) **Khoảng cách giữa $P$ và $Q$:**\nKhoảng cách từ mỗi điểm tới nút sóng gần nhất thoả mãn:\n$$A_b\\sin\\left(\\frac{2\\pi d}{\\lambda}\\right) = \\frac{A_b}{2} \\implies \\frac{2\\pi d}{\\lambda} = \\frac{\\pi}{6} \\implies d = \\frac{\\lambda}{12} = 3\\text{ cm}$$\n- **Khoảng cách nhỏ nhất** (khi cả $P$ và $Q$ cùng nằm gần nút sóng chung giữa hai bó):\n$$d_{\\min} = 2d = 2 \\times 3 = 6\\text{ cm}$$\n- **Khoảng cách lớn nhất** (khi $P$ và $Q$ nằm gần hai nút phía ngoài của hai bó liền kề, mỗi bó dài $\\lambda/2 = 18\\text{ cm}$):\n$$d_{\\max} = \\lambda - 2d = 36 - 6 = 30\\text{ cm}$$",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Khi sóng truyền trên sợi dây phản xạ tại một đầu cố định, sóng phản xạ tại điểm phản xạ luôn:",
                "options": [
                    "Cùng pha với sóng tới",
                    "Ngược pha với sóng tới",
                    "Vuông pha với sóng tới",
                    "Lệch pha $\\pi/3$ so với sóng tới",
                ],
                "correct_index": 1,
                "explanation_markdown": "Tại đầu cố định, sóng phản xạ luôn ngược pha với sóng tới nên điểm phản xạ là một nút sóng.",
            },
            {
                "prompt_markdown": "Trong hệ sóng dừng trên một sợi dây, khoảng cách giữa hai nút sóng liên tiếp bằng:",
                "options": [
                    "Một bước sóng ($\\lambda$)",
                    "Nửa bước sóng ($\\lambda/2$)",
                    "Một phần tư bước sóng ($\\lambda/4$)",
                    "Hai bước sóng ($2\\lambda$)",
                ],
                "correct_index": 1,
                "explanation_markdown": "Hai nút sóng liên tiếp (hoặc hai bụng sóng liên tiếp) cách nhau đúng $\\lambda/2$.",
            },
            {
                "prompt_markdown": "Khoảng cách ngắn nhất giữa một nút sóng và một bụng sóng trong sóng dừng bằng:",
                "options": [
                    "$\\lambda$",
                    "$\\lambda/2$",
                    "$\\lambda/4$",
                    "$\\lambda/8$",
                ],
                "correct_index": 2,
                "explanation_markdown": "Nút và bụng liền kề cách nhau một phần tư bước sóng ($\\lambda/4$).",
            },
            {
                "prompt_markdown": "Điều kiện để có sóng dừng trên sợi dây dài $L$ có hai đầu cố định là:",
                "options": [
                    "$L = k\\lambda$",
                    "$L = k\\dfrac{\\lambda}{2}$ ($k = 1, 2, 3, \\dots$)",
                    "$L = (2k+1)\\dfrac{\\lambda}{4}$ ($k = 0, 1, 2, \\dots$)",
                    "$L = (2k+1)\\dfrac{\\lambda}{2}$",
                ],
                "correct_index": 1,
                "explanation_markdown": "Dây hai đầu cố định phải chứa một số nguyên lần nửa bước sóng: $L = k\\lambda/2$.",
            },
            {
                "prompt_markdown": "Trên sợi dây dài $1{,}0\\text{ m}$ hai đầu cố định có sóng dừng với $5$ bụng sóng. Bước sóng trên dây là:",
                "options": [
                    "$0{,}2\\text{ m}$",
                    "$0{,}4\\text{ m}$",
                    "$0{,}5\\text{ m}$",
                    "$0{,}8\\text{ m}$",
                ],
                "correct_index": 1,
                "explanation_markdown": "$5$ bụng sóng $\\implies k = 5$, $\\lambda = 2L/k = 2{,}0 / 5 = 0{,}4\\text{ m}$.",
            },
            {
                "prompt_markdown": "Một sợi dây dài $L$ có một đầu cố định và một đầu tự do. Khi trên dây có sóng dừng với bước sóng $\\lambda$ thì chiều dài $L$ thoả mãn:",
                "options": [
                    "$L = k\\dfrac{\\lambda}{2}$",
                    "$L = (2k + 1)\\dfrac{\\lambda}{4}$ ($k = 0, 1, 2, \\dots$)",
                    "$L = k\\lambda$",
                    "$L = 2k\\lambda$",
                ],
                "correct_index": 1,
                "explanation_markdown": "Dây một đầu cố định – một đầu tự do có chiều dài bằng số lẻ lần $\\lambda/4$.",
            },
            {
                "prompt_markdown": "Hai điểm $M$ và $N$ nằm trong **cùng một bó sóng** (không phải nút) của sóng dừng thì dao động:",
                "options": [
                    "Ngược pha",
                    "Vuông pha",
                    "Cùng pha",
                    "Lệch pha $\\pi/4$",
                ],
                "correct_index": 2,
                "explanation_markdown": "Mọi điểm thuộc cùng một bó sóng đều dao động cùng pha; hai bó liền kề dao động ngược pha.",
            },
            {
                "prompt_markdown": "Nếu biên độ của sóng tới trên dây là $A = 3\\text{ mm}$ thì biên độ dao động tại một bụng sóng dừng bằng:",
                "options": [
                    "$1{,}5\\text{ mm}$",
                    "$3\\text{ mm}$",
                    "$6\\text{ mm}$",
                    "$9\\text{ mm}$",
                ],
                "correct_index": 2,
                "explanation_markdown": "Tại bụng sóng, sóng tới và sóng phản xạ tăng cường cùng pha nên $A_{\\text{bụng}} = 2A = 6\\text{ mm}$.",
            },
            {
                "prompt_markdown": "Một dây đàn hai đầu cố định phát ra âm cơ bản có tần số $f_1 = 110\\text{ Hz}$. Tần số của hoạ âm bậc $3$ trên dây là:",
                "options": [
                    "$220\\text{ Hz}$",
                    "$330\\text{ Hz}$",
                    "$440\\text{ Hz}$",
                    "$550\\text{ Hz}$",
                ],
                "correct_index": 1,
                "explanation_markdown": "Hoạ âm bậc $3$ của dây hai đầu cố định có tần số $f_3 = 3f_1 = 330\\text{ Hz}$.",
            },
            {
                "prompt_markdown": "Một sợi dây hai đầu cố định có $4$ bó sóng dừng. Tổng số nút sóng (tính cả hai đầu dây) là:",
                "options": [
                    "$3$",
                    "$4$",
                    "$5$",
                    "$8$",
                ],
                "correct_index": 2,
                "explanation_markdown": "Số nút sóng trên dây hai đầu cố định bằng số bó cộng $1$: $4 + 1 = 5$ nút.",
            },
        ],
    },
    # =========================================================================
    # BÀI 14: TỔNG HỢP VÀ PHƯƠNG PHÁP GIẢI BÀI TẬP VỀ SÓNG (GHÉP VÀO BÀI 13)
    # =========================================================================
    {
        "id": "phys-11-kntt-bai-14",
        "subject_id": "physics",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương II: Sóng",
        "title": "Tổng hợp và phương pháp giải bài tập về sóng",
        "summary": "Hệ thống hoá 4 dạng bài tập trọng tâm Chương II: sóng cơ và độ lệch pha, sóng điện từ, giao thoa sóng nước – khe Y-âng và sóng dừng trên dây – cột khí.",
        "sim_type": "wave_interference",
        "sim_config": {
            "focusTopic": "wave_practice",
            "mode": "standing",
            "stringLenM": 0.6,
            "fixedEnds": 2,
            "standSpeed": 264,
            "standFreq": 220,
        },
        "sort_order": 14,
        "theory_markdown": r"""![Sơ đồ tổng hợp công thức và phương pháp giải bài tập Chương II: Sóng](/uploads/phys_diag/bai14_tonghop_song.svg)

#### Dạng 1: Sóng cơ, cường độ sóng và độ lệch pha
- **Phương pháp:** Nắm chắc tần số $f$ không đổi khi truyền qua các môi trường; tách rõ tốc độ truyền sóng $v = \lambda f$ với tốc độ dao động cực đại $v_{\max} = \omega A$. Với sóng cầu đẳng hướng, cường độ sóng giảm theo bình phương khoảng cách.

**Hệ thức cốt lõi sóng cơ và cường độ sóng:**
$$v = \lambda f = \frac{\lambda}{T}, \qquad \Delta\varphi = \frac{2\pi d}{\lambda}, \qquad I = \frac{P}{4\pi r^2}$$

> 💡 **Lưu ý giải toán:** Khi xác định chiều truyền sóng từ trạng thái hai điểm $A, B$, hãy đưa pha hai điểm lên đường tròn lượng giác — sóng luôn truyền từ điểm **sớm pha hơn** sang điểm **trễ pha hơn**.

---

#### Dạng 2: Sóng điện từ và thang sóng điện từ
- **Phương pháp:** Quy đổi chuẩn đơn vị ($\text{GHz}, \text{MHz}, \text{nm}, \mu\text{m}$); nhớ tốc độ chân không $c = 3 \times 10^8\text{ m/s}$; trong môi trường chiết suất $n$ thì $v = c/n$ và $\lambda = \lambda_0 / n$.

**Bước sóng điện từ trong chân không và môi trường:**
$$\lambda_0 = \frac{c}{f}, \qquad \lambda = \frac{\lambda_0}{n}$$

---

#### Dạng 3: Giao thoa sóng nước và giao thoa khe Y-âng
- **Phương pháp:**
  - *Sóng nước (hai nguồn cùng pha):* Tính $\lambda = v/f$, kiểm tra $(d_2 - d_1)/\lambda$ (nguyên $\to$ cực đại; bán nguyên $\to$ cực tiểu). Nếu hai nguồn ngược pha thì đảo điều kiện.
  - *Khe Y-âng:* Dùng bộ đơn vị chuẩn ($\lambda\ [\mu\text{m}]$, $D\ [\text{m}]$, $a\ [\text{mm}] \implies i, x\ [\text{mm}]$). Khi dịch màn hoặc đổi bước sóng, lập tỉ số trực tiếp $i_2 / i_1$.

**Khoảng vân và điều kiện vị trí vân giao thoa:**
$$i = \frac{\lambda D}{a}, \qquad x_s = k i, \qquad x_t = \left(k + \frac{1}{2}\right)i$$

---

#### Dạng 4: Sóng dừng trên dây đàn hồi và cột khí
- **Phương pháp:** Xác định rõ cấu hình biên (**2 đầu cố định** hay **1 đầu cố định – 1 đầu tự do**). Dùng khoảng cách giữa hai nút liên tiếp bằng $\lambda/2$ và hiệu hai tần số liên tiếp tạo sóng dừng bằng $\dfrac{v}{2L}$.

**Tần số tạo sóng dừng cho hai cấu hình biên:**
$$f_k = k\frac{v}{2L}\ (\text{2 đầu cố định}), \qquad f_k = (2k + 1)\frac{v}{4L}\ (\text{1 cố định, 1 tự do})$$

> 🔬 **Thực tế & Thực hành Lab Sagedawn:** Sau khi giải từng bài toán tổng hợp, hãy bấm **Nạp số liệu vào Mô phỏng** để đối chiếu số bó sóng, vị trí vân giao thoa hoặc độ lệch pha trực tiếp trên phòng Lab 2D/3D.
""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bước sóng và cường độ âm",
                "prompt_markdown": "Một loa phát sóng âm cầu đẳng hướng công suất $P = 6{,}28\\text{ W}$ ở tần số $f = 850\\text{ Hz}$ trong không khí (tốc độ âm $v = 340\\text{ m/s}$, lấy $\\pi \\approx 3{,}14$). Tính bước sóng âm và cường độ âm tại một điểm cách loa $r = 5\\text{ m}$.",
                "hint_markdown": "Dùng $\\lambda = v/f$ và $I = \\dfrac{P}{4\\pi r^2}$.",
                "solution_markdown": "1. **Bước sóng âm trong không khí:**\n$$\\lambda = \\frac{v}{f} = \\frac{340}{850} = 0{,}4\\text{ m} = 40\\text{ cm}$$\n\n2. **Cường độ âm tại điểm cách loa $5\\text{ m}$:**\n$$I = \\frac{P}{4\\pi r^2} = \\frac{6{,}28}{4 \\times 3{,}14 \\times 5^2} = \\frac{6{,}28}{314} = 0{,}02\\text{ W/m}^2$$",
            },
            {
                "source_label": "Cơ bản · Tín hiệu sóng milimét 5G",
                "prompt_markdown": "Trạm thu phát mạng di động 5G sử dụng băng tần sóng milimét có tần số $f = 28\\text{ GHz}$. Tính bước sóng của tín hiệu này trong không khí và thời gian truyền tín hiệu từ trạm phát tới điện thoại ở cách đó $600\\text{ m}$ (lấy $c = 3 \\times 10^8\\text{ m/s}$).",
                "hint_markdown": "Đổi $28\\text{ GHz} = 28 \\times 10^9\\text{ Hz}$; tính $\\lambda = c/f$ và $t = d/c$.",
                "solution_markdown": "1. **Bước sóng của tín hiệu 5G:**\n$$\\lambda = \\frac{c}{f} = \\frac{3 \\times 10^8}{28 \\times 10^9} \\approx 0{,}0107\\text{ m} = 10{,}7\\text{ mm}$$\n\n2. **Thời gian truyền tín hiệu:**\n$$t = \\frac{d}{c} = \\frac{600}{3 \\times 10^8} = 2 \\times 10^{-6}\\text{ s} = 2\\text{ }\\mu\\text{s}$$",
            },
            {
                "source_label": "Thông hiểu · Độ lệch pha trên phương truyền sóng",
                "prompt_markdown": "Một sóng cơ hình sin lan truyền dọc theo trục $Ox$ với tốc độ $v = 6\\text{ m/s}$ và chu kì $T = 0{,}25\\text{ s}$.\n\na) Tính bước sóng và khoảng cách nhỏ nhất giữa hai điểm dao động ngược pha trên phương truyền.\n\nb) Hai điểm $M, N$ trên phương truyền lệch pha nhau $\\Delta\\varphi = \\dfrac{5\\pi}{3}\\text{ rad}$. Tính khoảng cách $MN$.",
                "hint_markdown": "Tính $\\lambda = vT$, sau đó giải $\\Delta\\varphi = \\dfrac{2\\pi d}{\\lambda}$.",
                "solution_markdown": "a) **Bước sóng và khoảng cách ngược pha gần nhất:**\n$$\\lambda = v \\cdot T = 6 \\times 0{,}25 = 1{,}5\\text{ m}$$\nKhoảng cách ngắn nhất giữa hai điểm ngược pha: $d_{\\text{ngược}} = \\dfrac{\\lambda}{2} = 0{,}75\\text{ m}$.\n\nb) **Khoảng cách $MN$ ứng với $\\Delta\\varphi = \\dfrac{5\\pi}{3}\\text{ rad}$:**\n$$\\frac{2\\pi d}{\\lambda} = \\frac{5\\pi}{3} \\implies d = \\frac{5}{6}\\lambda = \\frac{5}{6} \\times 1{,}5 = 1{,}25\\text{ m}$$",
                "lab_params": {"mode": "prop", "waveForm": "transverse", "freq": 4.0, "speed": 6.0, "probeDist": 1.25},
            },
            {
                "source_label": "Vận dụng · Dịch chuyển màn trong thí nghiệm Y-âng",
                "prompt_markdown": "Trong thí nghiệm Y-âng có $a = 1{,}0\\text{ mm}$, bước sóng $\\lambda = 500\\text{ nm}$. Ban đầu màn cách hai khe $D_1 = 1{,}6\\text{ m}$. Dịch chuyển màn ra xa thêm $\\Delta D = 0{,}8\\text{ m}$.\n\na) Khoảng vân tăng thêm bao nhiêu milimét?\n\nb) Xét điểm $M$ cố định trên màn cách vân sáng trung tâm $3{,}6\\text{ mm}$. Trước và sau khi dịch màn, tại $M$ có vân sáng hay vân tối?",
                "hint_markdown": "Tính $i_1$ với $D_1 = 1{,}6\\text{ m}$ và $i_2$ với $D_2 = 2{,}4\\text{ m}$, rồi xét tỉ số $x_M / i_1$ và $x_M / i_2$.",
                "solution_markdown": "a) **Độ tăng khoảng vân:**\n$$i_1 = \\frac{0{,}5 \\times 1{,}6}{1{,}0} = 0{,}8\\text{ mm}; \\qquad i_2 = \\frac{0{,}5 \\times 2{,}4}{1{,}0} = 1{,}2\\text{ mm}$$\nKhoảng vân tăng thêm: $\\Delta i = i_2 - i_1 = 1{,}2 - 0{,}8 = 0{,}4\\text{ mm}$.\n\nb) **Trạng thái vân tại $M$ ($x_M = 3{,}6\\text{ mm}$):**\n- Trước khi dịch màn: $\\dfrac{x_M}{i_1} = \\dfrac{3{,}6}{0{,}8} = 4{,}5 \\implies$ tại $M$ là **vân tối thứ $5$**.\n- Sau khi dịch màn: $\\dfrac{x_M}{i_2} = \\dfrac{3{,}6}{1{,}2} = 3 \\implies$ tại $M$ chuyển thành **vân sáng bậc $3$**.",
                "lab_params": {"mode": "young", "slitAMm": 1.0, "screenDM": 2.4, "lightNm": 500, "screenXMm": 3.6, "isWhiteLight": False},
            },
            {
                "source_label": "Vận dụng · Sóng dừng trên dây đàn cello",
                "prompt_markdown": "Một dây đàn dài $L = 0{,}6\\text{ m}$ cố định ở hai đầu, tốc độ truyền sóng ngang trên dây là $v = 264\\text{ m/s}$.\n\na) Tính tần số âm cơ bản $f_1$ của dây đàn.\n\nb) Để trên dây xuất hiện sóng dừng với $3$ bụng sóng thì cần kích thích ở tần số bao nhiêu? Khi đó hai nút sóng liên tiếp cách nhau bao nhiêu xentimét?",
                "hint_markdown": "Áp dụng $f_k = k\\dfrac{v}{2L}$ với $k = 1$ và $k = 3$.",
                "solution_markdown": "a) **Tần số âm cơ bản ($k = 1$):**\n$$f_1 = \\frac{v}{2L} = \\frac{264}{2 \\times 0{,}6} = 220\\text{ Hz}$$\n\nb) **Trạng thái $3$ bụng sóng ($k = 3$):**\n- Tần số kích thích: $f_3 = 3f_1 = 3 \\times 220 = 660\\text{ Hz}$.\n- Khoảng cách giữa hai nút liên tiếp: $\\dfrac{\\lambda_3}{2} = \\dfrac{L}{3} = \\dfrac{0{,}6}{3} = 0{,}2\\text{ m} = 20\\text{ cm}$.",
                "lab_params": {"mode": "standing", "stringLenM": 0.6, "fixedEnds": 2, "standSpeed": 264, "standFreq": 220},
            },
            {
                "source_label": "Vận dụng cao · Cực đại giao thoa trên đường vuông góc",
                "prompt_markdown": "Hai nguồn sóng nước kết hợp cùng pha $A, B$ đặt cách nhau $16\\text{ cm}$, phát sóng có bước sóng $\\lambda = 3{,}0\\text{ cm}$. Xét điểm $M$ nằm trên đường thẳng đi qua $A$ và vuông góc với $AB$. Tính khoảng cách $AM$ nhỏ nhất để tại $M$ dao động với biên độ cực đại.",
                "hint_markdown": "Ta có $BM - AM = k\\lambda < AB$. Để $AM$ nhỏ nhất thì $k$ phải đạt giá trị nguyên lớn nhất có thể, rồi giải phương trình $\\sqrt{AM^2 + AB^2} - AM = k_{\\max}\\lambda$.",
                "solution_markdown": "1. **Tìm bậc cực đại lớn nhất $k_{\\max}$:**\nXét tam giác vuông $MAB$ vuông tại $A$: hiệu đường đi thoả mãn $BM - AM = k\\lambda < AB = 16\\text{ cm}$.\n$$k < \\frac{16}{3{,}0} = 5{,}33 \\implies k_{\\max} = 5$$\n\n2. **Tính $AM$ nhỏ nhất (ứng với $k = 5$):**\n$$BM - AM = 5 \\times 3{,}0 = 15\\text{ cm} \\implies \\sqrt{AM^2 + 16^2} = AM + 15$$\nBình phương hai vế:\n$$AM^2 + 256 = AM^2 + 30 \\cdot AM + 225 \\implies 30 \\cdot AM = 31 \\implies AM = \\frac{31}{30} \\approx 1{,}03\\text{ cm}$$",
                "lab_params": {"mode": "water", "srcSepCm": 16, "waterLambdaCm": 3.0, "oppositePhase": False},
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Một sóng cơ truyền với tốc độ $v = 12\\text{ m/s}$, tần số $f = 6\\text{ Hz}$. Hai điểm trên cùng phương truyền cách nhau $0{,}5\\text{ m}$ lệch pha nhau:",
                "options": [
                    "$\\pi/4\\text{ rad}$",
                    "$\\pi/2\\text{ rad}$",
                    "$\\pi\\text{ rad}$",
                    "$2\\pi\\text{ rad}$",
                ],
                "correct_index": 1,
                "explanation_markdown": "$\\lambda = 12/6 = 2\\text{ m} \\Rightarrow \\Delta\\varphi = 2\\pi(0{,}5)/2 = \\pi/2\\text{ rad}$.",
            },
            {
                "prompt_markdown": "Sóng điện từ có tần số $f = 15\\text{ MHz}$ có bước sóng trong chân không bằng:",
                "options": [
                    "$2\\text{ m}$",
                    "$20\\text{ m}$",
                    "$50\\text{ m}$",
                    "$200\\text{ m}$",
                ],
                "correct_index": 1,
                "explanation_markdown": "$\\lambda = (3 \\times 10^8) / (15 \\times 10^6) = 20\\text{ m}$.",
            },
            {
                "prompt_markdown": "Trong thí nghiệm Y-âng, nếu giảm khoảng cách $a$ giữa hai khe đi $2$ lần và giữ nguyên $\\lambda, D$ thì khoảng vân $i$ sẽ:",
                "options": [
                    "Giảm $2$ lần",
                    "Tăng $2$ lần",
                    "Tăng $4$ lần",
                    "Không đổi",
                ],
                "correct_index": 1,
                "explanation_markdown": "Khoảng vân $i = \\lambda D / a$ tỉ lệ nghịch với $a$, nên $a$ giảm $2$ lần thì $i$ tăng $2$ lần.",
            },
            {
                "prompt_markdown": "Trong thí nghiệm Y-âng, khoảng vân $i = 1{,}5\\text{ mm}$. Khoảng cách giữa vân sáng bậc $3$ và vân sáng bậc $2$ nằm ở **hai phía khác nhau** của vân trung tâm là:",
                "options": [
                    "$1{,}5\\text{ mm}$",
                    "$4{,}5\\text{ mm}$",
                    "$7{,}5\\text{ mm}$",
                    "$6{,}0\\text{ mm}$",
                ],
                "correct_index": 2,
                "explanation_markdown": "Nằm hai phía khác nhau nên khoảng cách là $(3 + 2)i = 5 \\times 1{,}5 = 7{,}5\\text{ mm}$.",
            },
            {
                "prompt_markdown": "Hai nguồn sóng nước kết hợp cùng pha có bước sóng $\\lambda = 4\\text{ cm}$. Điểm $M$ có $d_1 = 15\\text{ cm}$, $d_2 = 25\\text{ cm}$ thuộc:",
                "options": [
                    "Cực đại bậc $2$",
                    "Cực đại bậc $3$",
                    "Cực tiểu thứ $3$",
                    "Cực tiểu thứ $2$",
                ],
                "correct_index": 2,
                "explanation_markdown": "$(25 - 15)/4 = 2{,}5 = 2 + 0{,}5$, là cực tiểu thứ $3$.",
            },
            {
                "prompt_markdown": "Một dây đàn dài $0{,}8\\text{ m}$ cố định hai đầu có tốc độ truyền sóng $v = 160\\text{ m/s}$. Tần số âm cơ bản là:",
                "options": [
                    "$50\\text{ Hz}$",
                    "$100\\text{ Hz}$",
                    "$200\\text{ Hz}$",
                    "$400\\text{ Hz}$",
                ],
                "correct_index": 1,
                "explanation_markdown": "$f_1 = v / (2L) = 160 / (2 \\times 0{,}8) = 100\\text{ Hz}$.",
            },
            {
                "prompt_markdown": "Một cột khí dài $0{,}5\\text{ m}$ kín một đầu và hở một đầu, tốc độ âm $340\\text{ m/s}$. Tần số âm cơ bản cộng hưởng là:",
                "options": [
                    "$85\\text{ Hz}$",
                    "$170\\text{ Hz}$",
                    "$340\\text{ Hz}$",
                    "$680\\text{ Hz}$",
                ],
                "correct_index": 1,
                "explanation_markdown": "$f_0 = v / (4L) = 340 / (4 \\times 0{,}5) = 170\\text{ Hz}$.",
            },
            {
                "prompt_markdown": "Trong các hiện tượng sau, hiện tượng nào **không** xảy ra với sóng cơ?",
                "options": [
                    "Giao thoa sóng",
                    "Sóng dừng",
                    "Truyền qua môi trường chân không",
                    "Phản xạ khi gặp vật cản",
                ],
                "correct_index": 2,
                "explanation_markdown": "Sóng cơ cần môi trường vật chất đàn hồi nên không truyền được trong chân không.",
            },
            {
                "prompt_markdown": "Một nguồn phát sóng cầu có cường độ âm tại $r_1 = 2\\text{ m}$ là $I_1 = 3{,}6 \\times 10^{-4}\\text{ W/m}^2$. Tại $r_2 = 6\\text{ m}$, cường độ âm bằng:",
                "options": [
                    "$1{,}2 \\times 10^{-4}\\text{ W/m}^2$",
                    "$4{,}0 \\times 10^{-5}\\text{ W/m}^2$",
                    "$9{,}0 \\times 10^{-5}\\text{ W/m}^2$",
                    "$6{,}0 \\times 10^{-5}\\text{ W/m}^2$",
                ],
                "correct_index": 1,
                "explanation_markdown": "Khoảng cách tăng $3$ lần nên cường độ giảm $9$ lần: $3{,}6 \\times 10^{-4} / 9 = 4{,}0 \\times 10^{-5}\\text{ W/m}^2$.",
            },
        ],
    },
    # =========================================================================
    # BÀI 15: THỰC HÀNH: ĐO TỐC ĐỘ TRUYỀN ÂM
    # =========================================================================
    {
        "id": "phys-11-kntt-bai-15",
        "subject_id": "physics",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương II: Sóng",
        "title": "Thực hành: Đo tốc độ truyền âm",
        "summary": "Nguyên lí đo tốc độ truyền âm trong không khí bằng hiện tượng sóng dừng cộng hưởng trong ống trụ có pít-tông, kĩ thuật khử sai số đầu ống và xử lí sai số thực nghiệm.",
        "sim_type": "sound_speed",
        "sim_config": {
            "freq": 500,
            "speedOfSound": 340,
            "pistonMm": 170,
        },
        "sort_order": 15,
        "theory_markdown": r"""### I. Mục tiêu bài học (Chuẩn GDPT 2018)
- Giải thích được nguyên lí tạo **sóng dừng cộng hưởng** trong cột không khí một đầu kín (pít-tông) – một đầu hở (miệng ống) để xác định bước sóng âm thanh.
- Lắp ráp, vận hành thí nghiệm và xác định chính xác hai vị trí pít-tông liên tiếp $l_1, l_2$ cho âm nghe to nhất.
- Vận dụng công thức $v = 2(l_2 - l_1)f$ để tính tốc độ truyền âm và giải thích vì sao lấy hiệu $(l_2 - l_1)$ giúp khử hoàn toàn sai số hiệu ứng đầu ống.
- Tính được sai số tuyệt đối, sai số tỉ đối và đánh giá ảnh hưởng của nhiệt độ môi trường tới tốc độ truyền âm trong không khí.

---

### 1. Nguyên lí đo tốc độ truyền âm bằng ống cộng hưởng

![Sơ đồ ống cộng hưởng đo tốc độ truyền âm trong không khí](/uploads/phys_diag/bai15_ong_conghuong.svg)

Khi đặt một loa nhỏ phát sóng âm đơn sắc tần số $f$ đã biết ngay trước miệng ống trụ thuỷ tinh có pít-tông di chuyển bên trong:
- Mặt pít-tông đóng kín cột khí nên luôn là một **nút sóng**.
- Miệng ống hở thông với không khí bên ngoài nên gần miệng ống là một **bụng sóng**.

Âm nghe **to nhất** khi xảy ra cộng hưởng sóng dừng trong cột khí:
$$l_1 + e = \frac{\lambda}{4}, \qquad l_2 + e = \frac{3\lambda}{4}, \qquad \dots, \qquad l_n + e = (2n - 1)\frac{\lambda}{4}$$
(trong đó $e$ là độ hiệu chỉnh nhỏ do bụng sóng nằm hơi nhô ra ngoài miệng ống).

Lấy hiệu hai vị trí cộng hưởng liên tiếp để triệt tiêu hoàn toàn sai số hệ thống $e$:

**Công thức xác định bước sóng và tốc độ truyền âm trong phòng thí nghiệm:**
$$\Delta l = l_2 - l_1 = \frac{\lambda}{2} \implies \lambda = 2\Delta l \implies v = \lambda f = 2\Delta l \cdot f$$

> ✅ **Ghi nhớ cốt lõi:** Khoảng cách giữa hai vị trí pít-tông liên tiếp nghe âm to nhất luôn bằng đúng **nửa bước sóng** ($\Delta l = \lambda/2$), không phụ thuộc hiệu ứng đầu ống.

---

### 2. Dụng cụ và quy trình thí nghiệm

| STT | Thiết bị / Dụng cụ | Vai trò trong thí nghiệm |
|---|---|---|
| 1 | Ống trụ trong suốt có thước chia milimét và pít-tông kín khí | Thay đổi liên tục chiều dài cột khí $l$ |
| 2 | Máy phát âm tần (đọc được tần số $f$) và loa điện động nhỏ | Phát nguồn sóng âm đơn sắc ổn định |
| 3 | Giá đỡ thí nghiệm và dây nối | Cố định ống trụ và loa đồng trục |
| 4 | Nhiệt kế phòng | Ghi nhận nhiệt độ $t\ (^\circ\text{C})$ để đối chiếu lí thuyết |

**Quy trình tiến hành 5 bước:**
1. Lắp ống cộng hưởng nằm ngang hoặc thẳng đứng trên giá đỡ, đặt loa sát miệng ống và nối với máy phát tần số.
2. Đặt tần số máy phát ở một giá trị chuẩn (ví dụ $f = 500\text{ Hz}$ hoặc $600\text{ Hz}$), chỉnh âm lượng vừa đủ nghe.
3. Đẩy pít-tông sát miệng ống rồi kéo chậm dần ra xa; lắng nghe (hoặc quan sát mức cường độ âm) để ghi vị trí $l_1$ đầu tiên âm nghe to nhất.
4. Tiếp tục kéo pít-tông ra xa cho tới vị trí $l_2$ kế tiếp âm nghe to nhất; tính $d = l_2 - l_1$.
5. Lặp lại phép đo $3 \div 5$ lần với cùng tần số hoặc thay đổi sang các tần số khác ($500\text{ Hz}, 680\text{ Hz}, 850\text{ Hz}$) để lấy giá trị trung bình.

---

### 3. Xử lí số liệu, sai số và sự phụ thuộc nhiệt độ

**Giá trị trung bình và sai số của tốc độ truyền âm:**
$$\bar{v} = 2\bar{d}\cdot \bar{f}, \qquad \frac{\Delta v}{\bar{v}} = \frac{\Delta d}{\bar{d}} + \frac{\Delta f}{\bar{f}}$$

Trong không khí khô ở áp suất khí quyển chuẩn, tốc độ truyền âm tăng theo nhiệt độ $t\ (^\circ\text{C})$ theo công thức gần đúng:

**Sự phụ thuộc của tốc độ truyền âm vào nhiệt độ không khí:**
$$v(t) \approx 331{,}4 + 0{,}6\,t \quad (\text{m/s})$$

> 💡 **Lưu ý giải toán:** Khi tính $v = 2\Delta l \cdot f$, luôn đổi $\Delta l$ từ $\text{mm}$ sang $\text{m}$ ($1\text{ mm} = 10^{-3}\text{ m}$). Nếu đo giữa vị trí cộng hưởng thứ $1$ và thứ $n$ thì $l_n - l_1 = (n - 1)\dfrac{\lambda}{2}$.

> 🔬 **Thực tế & Thực hành Lab Sagedawn:** Trong mô phỏng **Đo tốc độ truyền âm (`sound_speed`)**, hãy kéo thanh `pistonMm` từ $40\text{ mm}$ đến $660\text{ mm}$ và theo dõi đồng hồ cường độ âm dB đạt đỉnh sắc nét tại các mốc $l_1, l_2, l_3$ để tự kiểm nghiệm công thức $v = 2(l_2 - l_1)f$.
""",
        "exercises": [
            {
                "source_label": "Cơ bản · Đo tốc độ âm từ hai vị trí cộng hưởng",
                "prompt_markdown": "Trong thí nghiệm đo tốc độ truyền âm bằng ống cộng hưởng với máy phát đặt ở tần số $f = 500\\text{ Hz}$, khi kéo pít-tông ra xa dần miệng ống người ta ghi nhận hai vị trí liên tiếp âm nghe to nhất là $l_1 = 170\\text{ mm}$ và $l_2 = 510\\text{ mm}$. Tính bước sóng $\\lambda$ và tốc độ truyền âm $v$ trong phòng thí nghiệm.",
                "hint_markdown": "Khoảng cách $l_2 - l_1 = \\lambda/2$, đổi sang mét rồi nhân với $f$.",
                "solution_markdown": "1. **Bước sóng âm:**\n$$\\frac{\\lambda}{2} = l_2 - l_1 = 510 - 170 = 340\\text{ mm} = 0{,}34\\text{ m} \\implies \\lambda = 0{,}68\\text{ m}$$\n\n2. **Tốc độ truyền âm trong không khí:**\n$$v = \\lambda f = 0{,}68 \\times 500 = 340\\text{ m/s}$$",
                "lab_params": {"freq": 500, "speedOfSound": 340, "pistonMm": 170},
            },
            {
                "source_label": "Cơ bản · Xác định các vị trí pít-tông cộng hưởng",
                "prompt_markdown": "Một máy phát âm tần đặt ở $f = 850\\text{ Hz}$ trước miệng ống cộng hưởng dài $650\\text{ mm}$. Biết tốc độ truyền âm trong phòng là $v = 340\\text{ m/s}$ (bỏ qua hiệu ứng đầu ống). Hãy xác định tất cả các vị trí pít-tông dọc theo ống mà âm nghe to nhất.",
                "hint_markdown": "Tính $\\lambda = v/f$, sau đó liệt kê $l_n = (2n - 1)\\dfrac{\\lambda}{4} \\le 650\\text{ mm}$.",
                "solution_markdown": "1. **Bước sóng âm:**\n$$\\lambda = \\frac{v}{f} = \\frac{340}{850} = 0{,}4\\text{ m} = 400\\text{ mm}$$\nSuy ra $\\dfrac{\\lambda}{4} = 100\\text{ mm}$ và $\\dfrac{\\lambda}{2} = 200\\text{ mm}$.\n\n2. **Các vị trí pít-tông cho âm nghe to nhất (trong chiều dài $650\\text{ mm}$):**\n- Lần $1$: $l_1 = 100\\text{ mm}$.\n- Lần $2$: $l_2 = 100 + 200 = 300\\text{ mm}$.\n- Lần $3$: $l_3 = 300 + 200 = 500\\text{ mm}$.\n(Lần $4$ ở $700\\text{ mm} > 650\\text{ mm}$ nên không nằm trong ống).",
                "lab_params": {"freq": 850, "speedOfSound": 340, "pistonMm": 100},
            },
            {
                "source_label": "Thông hiểu · Khử sai số hiệu ứng đầu ống",
                "prompt_markdown": "Giải thích tại sao trong thực hành đo tốc độ truyền âm người ta tính bước sóng bằng công thức $\\lambda = 2(l_2 - l_1)$ thay vì dùng $\\lambda = 4l_1$. Minh hoạ bằng số liệu thực đo với nguồn $f = 680\\text{ Hz}$ thu được $l_1 = 118\\text{ mm}$ và $l_2 = 368\\text{ mm}$; tính cả độ hiệu chỉnh đầu ống $e$.",
                "hint_markdown": "Do bụng sóng nằm nhô ra ngoài miệng ống một đoạn $e$, ta có $l_1 + e = \\lambda/4$ và $l_2 + e = 3\\lambda/4$.",
                "solution_markdown": "1. **Giải thích:** Bụng sóng thực tế không nằm đúng mặt phẳng miệng ống mà nhô ra ngoài một đoạn hiệu chỉnh $e$ (gọi là hiệu ứng đầu ống). Do đó $l_1 + e = \\dfrac{\\lambda}{4}$ và $l_2 + e = \\dfrac{3\\lambda}{4}$. Khi lấy hiệu $l_2 - l_1 = \\dfrac{\\lambda}{2}$, sai số hệ thống $e$ bị **triệt tiêu hoàn toàn**.\n\n2. **Minh hoạ với số liệu thực đo ($f = 680\\text{ Hz}$):**\n- Dùng hiệu $l_2 - l_1$: $\\lambda = 2(368 - 118) = 500\\text{ mm} = 0{,}50\\text{ m} \\implies v = 0{,}50 \\times 680 = 340\\text{ m/s}$ (chính xác).\n- Độ hiệu chỉnh đầu ống: $e = \\dfrac{\\lambda}{4} - l_1 = 125 - 118 = 7\\text{ mm}$.\n- Nếu tính trực tiếp từ $4l_1$: $v' = 4 \\times 0{,}118 \\times 680 \\approx 321\\text{ m/s}$ (sai lệch tới $19\\text{ m/s}$).",
                "lab_params": {"freq": 680, "speedOfSound": 340, "pistonMm": 368},
            },
            {
                "source_label": "Thông hiểu · Ảnh hưởng của nhiệt độ đến khoảng cộng hưởng",
                "prompt_markdown": "Sử dụng công thức gần đúng tốc độ truyền âm trong không khí khô $v(t) \\approx 331{,}4 + 0{,}6\\,t\\ (\\text{m/s})$. Với cùng máy phát tần số $f = 1000\\text{ Hz}$, hãy tính khoảng cách $\\Delta l = l_2 - l_1$ giữa hai vị trí cộng hưởng liên tiếp vào ngày mùa đông ($t_1 = 15^\\circ\\text{C}$) và ngày mùa hè ($t_2 = 35^\\circ\\text{C}$).",
                "hint_markdown": "Tính $v_1, v_2$ tại từng nhiệt độ, sau đó tính $\\Delta l = \\dfrac{v}{2f}$.",
                "solution_markdown": "1. **Ở nhiệt độ $t_1 = 15^\\circ\\text{C}$:**\n$$v_1 = 331{,}4 + 0{,}6 \\times 15 = 340{,}4\\text{ m/s}$$\n$$\\Delta l_1 = \\frac{v_1}{2f} = \\frac{340{,}4}{2000} = 0{,}1702\\text{ m} = 170{,}2\\text{ mm}$$\n\n2. **Ở nhiệt độ $t_2 = 35^\\circ\\text{C}$:**\n$$v_2 = 331{,}4 + 0{,}6 \\times 35 = 352{,}4\\text{ m/s}$$\n$$\\Delta l_2 = \\frac{v_2}{2f} = \\frac{352{,}4}{2000} = 0{,}1762\\text{ m} = 176{,}2\\text{ mm}$$\n\nKhi nhiệt độ phòng tăng từ $15^\\circ\\text{C}$ lên $35^\\circ\\text{C}$, khoảng cách giữa hai vị trí cộng hưởng liên tiếp tăng thêm $6{,}0\\text{ mm}$.",
                "lab_params": {"freq": 1000, "speedOfSound": 352, "pistonMm": 176},
            },
            {
                "source_label": "Vận dụng · Xử lí số liệu và tính sai số tốc độ âm",
                "prompt_markdown": "Với máy phát tần số $f = (600 \\pm 2)\\text{ Hz}$, một nhóm học sinh đo khoảng cách $d = l_2 - l_1$ qua $3$ lần thu được: $284\\text{ mm}$, $286\\text{ mm}$ và $285\\text{ mm}$. Biết sai số dụng cụ của thước là $\\Delta d_{\\text{dc}} = 1\\text{ mm}$. Tính $\\bar{d}$, $\\Delta d$, $\\bar{v}$, $\\Delta v$ và viết kết quả $v = \\bar{v} \\pm \\Delta v$.",
                "hint_markdown": "Tính $\\bar{d}$, $\\Delta d = \\overline{\\Delta d} + \\Delta d_{\\text{dc}}$, sau đó dùng $\\bar{v} = 2\\bar{d}\\bar{f}$ và $\\dfrac{\\Delta v}{\\bar{v}} = \\dfrac{\\Delta d}{\\bar{d}} + \\dfrac{\\Delta f}{\\bar{f}}$.",
                "solution_markdown": "1. **Khoảng cách trung bình và sai số khoảng cách:**\n$$\\bar{d} = \\frac{284 + 286 + 285}{3} = 285\\text{ mm} = 0{,}285\\text{ m}$$\n$$\\overline{\\Delta d} = \\frac{|285 - 284| + |285 - 286| + |285 - 285|}{3} \\approx 0{,}67\\text{ mm}$$\n$$\\Delta d = 0{,}67 + 1 = 1{,}67\\text{ mm}$$\n\n2. **Tốc độ truyền âm trung bình và sai số:**\n$$\\bar{v} = 2\\bar{d}\\cdot\\bar{f} = 2 \\times 0{,}285 \\times 600 = 342\\text{ m/s}$$\n$$\\frac{\\Delta v}{\\bar{v}} = \\frac{1{,}67}{285} + \\frac{2}{600} \\approx 0{,}00586 + 0{,}00333 = 0{,}00919$$\n$$\\Delta v = 342 \\times 0{,}00919 \\approx 3{,}14 \\approx 3\\text{ m/s}$$\n\n3. **Kết quả phép đo:**\n$$v = (342 \\pm 3)\\text{ m/s}$$",
                "lab_params": {"freq": 600, "speedOfSound": 342, "pistonMm": 285},
            },
            {
                "source_label": "Vận dụng · Đo qua nhiều lần cộng hưởng liên tiếp",
                "prompt_markdown": "Trong một ống cộng hưởng dài $700\\text{ mm}$ dùng nguồn phát tần số $f = 1100\\text{ Hz}$, học sinh xác định được vị trí cộng hưởng thứ nhất ở $l_1 = 72\\text{ mm}$ và vị trí cộng hưởng thứ tư ở $l_4 = 537\\text{ mm}$. Tính bước sóng, tốc độ truyền âm và độ hiệu chỉnh đầu ống $e$.",
                "hint_markdown": "Từ vị trí cộng hưởng thứ $1$ đến thứ $4$ có $3$ khoảng nửa bước sóng: $l_4 - l_1 = 3\\dfrac{\\lambda}{2}$.",
                "solution_markdown": "1. **Bước sóng âm:**\n$$l_4 - l_1 = 3\\frac{\\lambda}{2} = 537 - 72 = 465\\text{ mm} \\implies \\frac{\\lambda}{2} = 155\\text{ mm} \\implies \\lambda = 310\\text{ mm} = 0{,}31\\text{ m}$$\n\n2. **Tốc độ truyền âm:**\n$$v = \\lambda f = 0{,}31 \\times 1100 = 341\\text{ m/s}$$\n\n3. **Độ hiệu chỉnh đầu ống:**\n$$e = \\frac{\\lambda}{4} - l_1 = 77{,}5 - 72 = 5{,}5\\text{ mm}$$",
                "lab_params": {"freq": 1100, "speedOfSound": 341, "pistonMm": 537},
            },
            {
                "source_label": "Vận dụng cao · Nhận diện chất khí bằng ống cộng hưởng",
                "prompt_markdown": "Một ống cộng hưởng kín được bơm đầy một loại khí chưa biết ở $20^\\circ\\text{C}$. Khi đặt nguồn âm tần số $f = 750\\text{ Hz}$ ở miệng ống, khoảng cách giữa hai vị trí pít-tông liên tiếp nghe âm to nhất đo được là $\\Delta l = 178\\text{ mm}$. Tính tốc độ truyền âm trong chất khí đó và đối chiếu với bảng tốc độ âm ở $20^\\circ\\text{C}$ (khí $\\text{CO}_2$: $267\\text{ m/s}$; khí $\\text{O}_2$: $326\\text{ m/s}$; không khí: $343\\text{ m/s}$; khí $\\text{He}$: $1007\\text{ m/s}$) để xác định loại khí.",
                "hint_markdown": "Áp dụng $v = 2\\Delta l \\cdot f$ rồi so sánh với các giá trị trong bảng.",
                "solution_markdown": "Tốc độ truyền âm trong chất khí chứa trong ống là:\n$$v = 2\\Delta l \\cdot f = 2 \\times 0{,}178 \\times 750 = 267\\text{ m/s}$$\n\nĐối chiếu với bảng tốc độ âm ở $20^\\circ\\text{C}$, chất khí chứa trong ống cộng hưởng là **khí cacbonic ($\\text{CO}_2$)**.",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Thí nghiệm đo tốc độ truyền âm bằng ống cộng hưởng dựa trên hiện tượng vật lí nào?",
                "options": [
                    "Khúc xạ sóng âm",
                    "Sóng dừng cộng hưởng trong cột khí một đầu kín – một đầu hở",
                    "Giao thoa ánh sáng hai khe",
                    "Tán sắc sóng điện từ",
                ],
                "correct_index": 1,
                "explanation_markdown": "Khi chiều dài cột khí thoả mãn điều kiện sóng dừng một đầu kín – một đầu hở, cộng hưởng làm âm nghe to nhất.",
            },
            {
                "prompt_markdown": "Trong ống cộng hưởng chứa cột khí, vị trí mặt pít-tông và vị trí miệng ống hở lần lượt tương ứng với:",
                "options": [
                    "Bụng sóng và nút sóng",
                    "Nút sóng và bụng sóng",
                    "Hai nút sóng",
                    "Hai bụng sóng",
                ],
                "correct_index": 1,
                "explanation_markdown": "Đầu kín (pít-tông) cố định phân tử khí nên là nút sóng; miệng ống hở dao động tự do nên là bụng sóng.",
            },
            {
                "prompt_markdown": "Khoảng cách giữa hai vị trí pít-tông liên tiếp cho âm nghe to nhất trong ống cộng hưởng bằng:",
                "options": [
                    "$\\lambda$",
                    "$\\lambda/2$",
                    "$\\lambda/4$",
                    "$2\\lambda$",
                ],
                "correct_index": 1,
                "explanation_markdown": "Hai vị trí cộng hưởng liên tiếp cách nhau đúng nửa bước sóng ($\\Delta l = \\lambda/2$).",
            },
            {
                "prompt_markdown": "Công thức tính tốc độ truyền âm từ tần số $f$ và khoảng cách $d = l_2 - l_1$ giữa hai vị trí cộng hưởng liên tiếp là:",
                "options": [
                    "$v = d \\cdot f$",
                    "$v = 2d \\cdot f$",
                    "$v = 4d \\cdot f$",
                    "$v = \\dfrac{2f}{d}$",
                ],
                "correct_index": 1,
                "explanation_markdown": "Vì $\\lambda = 2d$ nên $v = \\lambda f = 2d \\cdot f$.",
            },
            {
                "prompt_markdown": "Với nguồn âm $f = 800\\text{ Hz}$, hai vị trí pít-tông liên tiếp nghe âm to nhất cách nhau $21{,}5\\text{ cm}$. Tốc độ truyền âm đo được là:",
                "options": [
                    "$332\\text{ m/s}$",
                    "$340\\text{ m/s}$",
                    "$344\\text{ m/s}$",
                    "$350\\text{ m/s}$",
                ],
                "correct_index": 2,
                "explanation_markdown": "$v = 2 \\times 0{,}215 \\times 800 = 344\\text{ m/s}$.",
            },
            {
                "prompt_markdown": "Việc lấy hiệu $(l_2 - l_1)$ thay vì dùng trực tiếp $l_1$ để tính bước sóng nhằm mục đích chính là:",
                "options": [
                    "Giảm tần số của máy phát",
                    "Khử sai số hệ thống do hiệu ứng đầu ống",
                    "Tăng biên độ sóng âm",
                    "Làm giảm tốc độ truyền âm",
                ],
                "correct_index": 1,
                "explanation_markdown": "Lấy hiệu $l_2 - l_1$ giúp triệt tiêu độ hiệu chỉnh đầu ống $e$ (vì bụng sóng hơi nhô ra ngoài miệng ống).",
            },
            {
                "prompt_markdown": "Khi nhiệt độ không khí trong phòng thí nghiệm tăng lên thì tốc độ truyền âm trong không khí sẽ:",
                "options": [
                    "Tăng lên",
                    "Giảm xuống",
                    "Không thay đổi",
                    "Giảm về $0$",
                ],
                "correct_index": 0,
                "explanation_markdown": "Theo công thức $v \\approx 331{,}4 + 0{,}6\\,t$, nhiệt độ tăng làm tốc độ truyền âm tăng.",
            },
            {
                "prompt_markdown": "Nếu giữ nguyên ống cộng hưởng và tăng tần số nguồn âm $f$ lên gấp đôi thì khoảng cách giữa hai vị trí cộng hưởng liên tiếp sẽ:",
                "options": [
                    "Tăng gấp đôi",
                    "Giảm một nửa",
                    "Không đổi",
                    "Giảm bốn lần",
                ],
                "correct_index": 1,
                "explanation_markdown": "Vì $v$ không đổi, tăng $f$ lên $2$ lần thì $\\lambda = v/f$ và $\\Delta l = \\lambda/2$ giảm một nửa.",
            },
            {
                "prompt_markdown": "Trong phép đo gián tiếp $v = 2d \\cdot f$, sai số tỉ đối của $v$ được tính bởi:",
                "options": [
                    "$\\dfrac{\\Delta v}{\\bar{v}} = \\dfrac{\\Delta d}{\\bar{d}} + \\dfrac{\\Delta f}{\\bar{f}}$",
                    "$\\Delta v = \\Delta d + \\Delta f$",
                    "$\\dfrac{\\Delta v}{\\bar{v}} = 2\\dfrac{\\Delta d}{\\bar{d}}$",
                    "$\\Delta v = 2\\Delta d \\cdot \\Delta f$",
                ],
                "correct_index": 0,
                "explanation_markdown": "Sai số tỉ đối của một tích bằng tổng các sai số tỉ đối của từng thừa số.",
            },
            {
                "prompt_markdown": "Khoảng cách giữa vị trí cộng hưởng thứ nhất $l_1$ và vị trí cộng hưởng thứ ba $l_3$ trong ống cộng hưởng bằng:",
                "options": [
                    "$\\lambda/2$",
                    "$\\lambda$",
                    "$3\\lambda/2$",
                    "$2\\lambda$",
                ],
                "correct_index": 1,
                "explanation_markdown": "$l_3 - l_1 = (3 - 1)\\dfrac{\\lambda}{2} = \\lambda$.",
            },
        ],
    },
]
