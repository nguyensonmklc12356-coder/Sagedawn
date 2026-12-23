"""
Giáo án Lý thuyết đầy đủ, Bài tập vận dụng & Trắc nghiệm môn VẬT LÝ THPT (Lớp 10, 11, 12)
Biên soạn theo khung chuẩn Chương trình GDPT 2018 (Toán – Lý – Hóa THPT).
- Lớp 10 (9 bài) & Lớp 12 (8 bài): Giáo án chuyên sâu + SVG Daylight v2 từ `curriculum_physics_deep_10_12.py`.
- Lớp 11 (23 bài cốt lõi từ 26 bài gốc + 8 bài mở rộng CTST/CD): Chi tiết chuẩn giảng dạy + Phòng Lab tương tác 2D.
"""
from typing import Any, Dict, List

from .curriculum_phys11_kntt_ch12 import PHYS_11_KNTT_CH1_CH2
from .curriculum_phys11_kntt_ch34 import PHYS_11_KNTT_CH3_CH4
from .curriculum_phys11_kntt_enrichment import apply_phys11_enrichment
from .curriculum_physics_deep_10_12 import PHYSICS_10_12_DEEP_TOPICS
from .curriculum_physics_extra_10_12 import apply_all_phys10_12_enrichment

LessonSpec = Dict[str, Any]

# Bổ sung bài tập & câu hỏi trắc nghiệm từ các bộ CTST & CD Lớp 11 (được gộp vào 23 bài Lớp 11)
_PHYS_11_SUPPLEMENTAL: List[LessonSpec] = [
    {
        "id": "phys-11-ctst-1",
        "subject_id": "physics",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương 1: Dao động",
        "title": "Động năng, Thế năng & Dao động tắt dần (Lab 2D)",
        "summary": "Quan sát biến thiên tuần hoàn năng lượng, dao động tắt dần có ma sát và hiện tượng cộng hưởng (Lab 2D).",
        "sim_type": "spring_pendulum",
        "sim_config": {"k": 50, "m": 0.5, "amplitude": 0.12, "damping": True, "speed": 0.5},
        "sort_order": 10,
        "theory_markdown": """### I. Mục tiêu bài học
- Phân tích sự chuyển hóa năng lượng giữa $W_{\\text{đ}}$ và $W_{\\text{t}}$ với chu kì $T' = \\frac{T}{2}$.
- Giải thích nguyên nhân dao động tắt dần, dao động cưỡng bức và điều kiện cộng hưởng ($f = f_0$).

### II. Kiến thức trọng tâm
- **Chu kì biến đổi của $W_{\\text{đ}}$ và $W_{\\text{t}}$:** Nếu vật dao động với chu kì $T$, tần số góc $\\omega$ thì động năng và thế năng biến thiên tuần hoàn với chu kì $\\frac{T}{2}$, tần số góc $2\\omega$.
- **Cộng hưởng cơ:** Biên độ dao động cưỡng bức đạt cực đại khi tần số ngoại lực bằng tần số riêng của hệ ($f_{\\text{nl}} = f_0$).""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Vật lý 11)",
                "prompt_markdown": "Cho con lắc $k = 50\\text{ N/m}, m = 0{,}5\\text{ kg}, A_0 = 12\\text{ cm}$ dao động có ma sát. Quan sát trên Lab xem đại lượng nào giảm dần và đại lượng nào gần như không đổi.",
                "hint_markdown": "Nạp vào Lab với chế độ Ma sát (Tắt dần) bật sẵn.",
                "solution_markdown": "Biên độ $A$ và cơ năng $W$ giảm dần theo thời gian do ma sát sinh công âm; chu kì $T$ gần như không đổi.",
                "lab_params": {"k": 50, "m": 0.5, "amplitude": 0.12, "damping": True, "speed": 0.5},
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Hiện tượng cộng hưởng cơ xảy ra khi:",
                "options": ["Tần số ngoại lực rất lớn", "Tần số ngoại lực bằng tần số riêng của hệ", "Lực cản môi trường bằng 0", "Biên độ ngoại lực rất nhỏ"],
                "correct_index": 1,
                "explanation_markdown": "Điều kiện cộng hưởng là $f_{\\text{cưỡng bức}} = f_0$.",
            }
        ],
    },
    {
        "id": "phys-11-ctst-2",
        "subject_id": "physics",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương 2: Sóng",
        "title": "Thí nghiệm Young về giao thoa ánh sáng & Sóng dừng (Lab 2D)",
        "summary": "Đo bước sóng ánh sáng bằng khe Young, hệ vân giao thoa và điều kiện sóng dừng (Lab 2D).",
        "sim_type": "wave_interference",
        "sim_config": {"mode": "young", "slitAMm": 1.5, "screenDM": 3.0, "lightNm": 600, "screenXMm": 1.2},
        "sort_order": 11,
        "theory_markdown": """### I. Mục tiêu bài học
- Tính khoảng vân $i = \\frac{\\lambda D}{a}$, xác định vị trí vân sáng/vân tối và đếm số vân trên trường giao thoa.

### II. Công thức Khe Young
- **Khoảng vân:** $i = \\frac{\\lambda D}{a}$.
- **Vân sáng bậc $k$:** $x_s = k\\cdot i$ ($k = 0, \\pm 1, \\pm 2, \\dots$).
- **Vân tối:** $x_t = (k + 0{,}5)\\cdot i$ (vân tối thứ nhất ứng với $x = \\pm 0{,}5i$).
- **Ánh sáng khả kiến:** $380\\text{ nm (tím)} \\le \\lambda \\le 760\\text{ nm (đỏ)}$.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Vật lý 11)",
                "prompt_markdown": "Trong thí nghiệm Young với $a = 1{,}5\\text{ mm}, D = 3\\text{ m}$, khoảng vân đo được là $i = 1{,}2\\text{ mm}$. Tính bước sóng $\\lambda$.",
                "hint_markdown": "$\\lambda = \\frac{a \\cdot i}{D}$.",
                "solution_markdown": "$\\lambda = \\frac{1{,}5 \\cdot 1{,}2}{3} = 0{,}6\\;\\mu\\text{m} = 600\\text{ nm}$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Khoảng cách giữa 5 vân sáng liên tiếp trong thí nghiệm Young bằng:",
                "options": ["$5i$", "$4i$", "$6i$", "$4{,}5i$"],
                "correct_index": 1,
                "explanation_markdown": "$n$ vân sáng liên tiếp có $n - 1 = 4$ khoảng vân.",
            }
        ],
    },
    {
        "id": "phys-11-ctst-3",
        "subject_id": "physics",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương 3: Điện trường",
        "title": "Công của lực điện, Thế năng điện & Ghép tụ điện (Lab 2D)",
        "summary": "Tính công lực điện trong điện trường đều và điện dung bộ tụ ghép nối tiếp/song song (Lab 2D).",
        "sim_type": "electric_field",
        "sim_config": {"mode": "capacitor", "c1": 4, "c2": 6, "capU": 100},
        "sort_order": 12,
        "theory_markdown": """### I. Mục tiêu bài học (Chuẩn giảng dạy)
- Chứng minh công của lực điện trong điện trường đều **không phụ thuộc hình dạng đường đi**, chỉ phụ thuộc vị trí điểm đầu và điểm cuối ($A = qEd$).
- Liên hệ được **thế năng điện**, **điện thế $V$**, **hiệu điện thế $U$** và cường độ điện trường ($U = Ed$).
- Tính chính xác điện dung, điện tích và hiệu điện thế của **bộ tụ điện ghép nối tiếp và song song**.

### II. Nội dung Lý thuyết trọng tâm

#### 1. Công của lực điện & Thế năng điện trường
- Công của lực điện làm di chuyển điện tích $q$ từ $M$ đến $N$ trong điện trường đều $\\vec{E}$:
$$A_{MN} = q E d_{MN} = q E s \\cos\\alpha$$
- Công trên đường cong kín luôn bằng **$0$** ($A = 0$).
- Hiệu điện thế giữa $M$ và $N$: $U_{MN} = V_M - V_N = \\frac{A_{MN}}{q} = E d_{MN}$ (đơn vị: Volt, $\\text{V}$).

#### 2. Tụ điện & Ghép tụ điện
- **Điện dung tụ điện:** $C = \\frac{Q}{U}$ (đơn vị: Farad, $\\text{F}$; $1\\;\\mu\\text{F} = 10^{-6}\\text{ F}$).
- **Năng lượng tụ điện tích điện:** $W = \\frac{1}{2} Q U = \\frac{1}{2} C U^2 = \\frac{Q^2}{2C}$.

| Cách ghép | Điện dung tương đương ($C_b$) | Điện tích ($Q_b$) | Hiệu điện thế ($U_b$) |
|---|---|---|---|
| **Ghép nối tiếp** | $\\frac{1}{C_b} = \\frac{1}{C_1} + \\frac{1}{C_2} + \\dots$ | $Q_b = Q_1 = Q_2$ | $U_b = U_1 + U_2$ |
| **Ghép song song** | $C_b = C_1 + C_2 + \\dots$ | $Q_b = Q_1 + Q_2$ | $U_b = U_1 = U_2$ |

### III. Ví dụ minh họa & Lưu ý sư phạm
**Ví dụ:** Hai tụ $C_1 = 4\\;\\mu\\text{F}$ và $C_2 = 6\\;\\mu\\text{F}$ ghép song song vào nguồn $U = 100\\text{ V}$. Tính điện dung bộ tụ và năng lượng tích trữ.
*Giải:*
$C_b = 4 + 6 = 10\\;\\mu\\text{F} = 10^{-5}\\text{ F}$.
Năng lượng điện trường trong bộ tụ: $W = \\frac{1}{2} C_b U^2 = \\frac{1}{2} \\cdot 10^{-5} \\cdot 100^2 = 0{,}05\\text{ J}$.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Vật lý 11)",
                "prompt_markdown": "Hai tụ $C_1 = 2\\;\\mu\\text{F}$ và $C_2 = 3\\;\\mu\\text{F}$ mắc nối tiếp. Tính điện dung tương đương $C_b$.",
                "hint_markdown": "$C_b = \\frac{C_1 C_2}{C_1 + C_2}$.",
                "solution_markdown": "$C_b = \\frac{2 \\cdot 3}{2 + 3} = 1{,}2\\;\\mu\\text{F}$.",
            },
            {
                "source_label": "Cơ bản · Bài 2 (Vật lý 11)",
                "prompt_markdown": "Tụ điện có điện dung $C = 5\\;\\mu\\text{F}$ được tích điện dưới hiệu điện thế $U = 12\\text{ V}$. Tính điện tích $Q$ và năng lượng $W$ của tụ.",
                "hint_markdown": "$Q = CU$, $W = \\frac{1}{2}CU^2$.",
                "solution_markdown": "$Q = 5\\cdot 10^{-6} \\cdot 12 = 60\\;\\mu\\text{C}$; $W = \\frac{1}{2} \\cdot 5\\cdot 10^{-6} \\cdot 12^2 = 3{,}6\\cdot 10^{-4}\\text{ J}$.",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Công của lực điện làm dịch chuyển điện tích $q$ dọc theo một đường cong kín bằng:",
                "options": ["$qEd$", "$-qEd$", "$0$", "$qU$"],
                "correct_index": 2,
                "explanation_markdown": "Trường tĩnh điện là trường thế nên công dọc theo đường cong kín luôn bằng $0$.",
            },
            {
                "prompt_markdown": "Khi ghép **song song** hai tụ điện $C_1$ và $C_2$, đại lượng nào của hai tụ luôn bằng nhau?",
                "options": ["Điện tích $Q$", "Hiệu điện thế $U$", "Điện dung $C$", "Năng lượng $W$"],
                "correct_index": 1,
                "explanation_markdown": "Hai tụ ghép song song nối chung hai cực nên luôn có cùng hiệu điện thế $U_1 = U_2 = U_b$.",
            },
        ],
    },
    {
        "id": "phys-11-ctst-4",
        "subject_id": "physics",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương 4: Dòng điện không đổi",
        "title": "Điện trở, Đường đặc trưng Vôn-Ampe & Năng lượng điện (Lab 2D)",
        "summary": "Đường đặc trưng Vôn-Ampe của vật dẫn kim loại, đèn sợi đốt và công thức năng lượng điện A = UIt (Lab 2D).",
        "sim_type": "dc_circuit",
        "sim_config": {"mode": "iv_curve", "loadType": "bulb", "probeU": 12, "baseR": 24},
        "sort_order": 13,
        "theory_markdown": """### I. Mục tiêu bài học (Chuẩn giảng dạy)
- Giải thích được sự phụ thuộc của điện trở kim loại vào nhiệt độ và nhận diện **đường đặc trưng Vôn–Ampe ($I-U$)** của điện trở thuần so với đèn sợi đốt.
- Phân biệt suất điện động nguồn điện ($\\mathscr{E} = \\frac{A_{\\text{lực lạ}}}{q}$) và vận dụng định luật Ohm toàn mạch.
- Tính thành thạo **năng lượng điện tiêu thụ**, công suất điện và quy đổi sang **kWh** (số điện sinh hoạt).

### II. Nội dung Lý thuyết trọng tâm

#### 1. Đường đặc trưng Vôn–Ampe & Điện trở
- **Vật dẫn kim loại ở nhiệt độ không đổi** (tuân theo Định luật Ohm $I = \\frac{U}{R}$): đường $I(U)$ là **đường thẳng đi qua gốc tọa độ $O$**, độ dốc $\\tan\\alpha = \\frac{1}{R}$.
- **Bóng đèn sợi đốt:** Khi $U$ tăng, dây tóc nóng lên mạnh làm điện trở $R$ tăng $\\implies$ đường $I(U)$ **cong xuống** (lệch khỏi đường thẳng).

#### 2. Năng lượng điện & Công suất điện
| Đại lượng | Công thức đoạn mạch tổng quát | Đoạn mạch chỉ có điện trở thuần $R$ | Đơn vị |
|---|---|---|---|
| **Năng lượng điện (Công)** | $A = U I t$ | $A = I^2 R t = \\frac{U^2}{R} t$ | $\\text{J}$ hoặc $\\text{kWh}$ ($1\\text{ kWh} = 3{,}6\\cdot 10^6\\text{ J}$) |
| **Công suất điện** | $\\mathcal{P} = U I$ | $\\mathcal{P} = I^2 R = \\frac{U^2}{R}$ | Watt ($\\text{W}$) |

- **Định luật Ohm cho toàn mạch:** $I = \\frac{\\mathscr{E}}{R_N + r}$; Hiệu điện thế mạch ngoài: $U_N = \\mathscr{E} - I r$.

### III. Ví dụ minh họa & Lưu ý sư phạm
**Ví dụ:** Một nguồn điện có $\\mathscr{E} = 12\\text{ V}, r = 1\\;\\Omega$ mắc với điện trở ngoài $R = 5\\;\\Omega$. Tính cường độ dòng điện, hiệu điện thế mạch ngoài và công suất tỏa nhiệt trên $R$.
*Giải:*
$$I = \\frac{12}{5 + 1} = 2\\text{ A}, \\quad U_N = 12 - 2\\cdot 1 = 10\\text{ V}, \\quad \\mathcal{P}_R = I^2 R = 2^2 \\cdot 5 = 20\\text{ W}$$""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Vật lý 11)",
                "prompt_markdown": "Một ấm điện ghi $220\\text{ V} - 1100\\text{ W}$ hoạt động đúng định mức trong $10$ phút. Tính điện năng tiêu thụ theo đơn vị J và kWh.",
                "hint_markdown": "$A = \\mathcal{P} \\cdot t$.",
                "solution_markdown": "$A = 1100 \\cdot (10 \\cdot 60) = 660\\,000\\text{ J} \\approx 0{,}183\\text{ kWh}$.",
            },
            {
                "source_label": "Cơ bản · Bài 2 (Vật lý 11)",
                "prompt_markdown": "Bóng đèn ghi $12\\text{ V} - 6\\text{ W}$. Tính điện trở định mức của đèn khi sáng bình thường và cường độ dòng điện định mức qua đèn.",
                "hint_markdown": "$I_{\\text{đm}} = \\frac{\\mathcal{P}_{\\text{đm}}}{U_{\\text{đm}}}$, $R_{\\text{đm}} = \\frac{U_{\\text{đm}}^2}{\\mathcal{P}_{\\text{đm}}}$.",
                "solution_markdown": "$I_{\\text{đm}} = \\frac{6}{12} = 0{,}5\\text{ A}$; $R_{\\text{đm}} = \\frac{12^2}{6} = 24\\;\\Omega$.",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "1 số điện (1 kWh) tương ứng với bao nhiêu Joule?",
                "options": ["$1000\\text{ J}$", "$3600\\text{ J}$", "$3{,}6 \\cdot 10^6\\text{ J}$", "$3{,}6 \\cdot 10^5\\text{ J}$"],
                "correct_index": 2,
                "explanation_markdown": "$1\\text{ kWh} = 1000\\text{ W} \\cdot 3600\\text{ s} = 3{,}6 \\cdot 10^6\\text{ J}$.",
            },
            {
                "prompt_markdown": "Đường đặc trưng Vôn–Ampe ($I$ theo $U$) của một điện trở kim loại ở nhiệt độ không đổi có dạng:",
                "options": ["Đường thẳng đi qua gốc tọa độ", "Đường cong parabol", "Đường thẳng không qua gốc tọa độ", "Đường hypebol"],
                "correct_index": 0,
                "explanation_markdown": "Theo định luật Ohm $I = \\frac{1}{R}U$, $I$ tỉ lệ bậc nhất với $U$ với hệ số góc $1/R$ nên là đường thẳng qua gốc $O$.",
            },
        ],
    },
    {
        "id": "phys-11-cd-1",
        "subject_id": "physics",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chủ đề 1: Dao động",
        "title": "Các đại lượng đặc trưng của Dao động điều hòa (Lab 2D)",
        "summary": "Hệ thức độc lập thời gian A² = x² + v²/ω², đồ thị hình sin và đường tròn pha (Lab 2D).",
        "sim_type": "spring_pendulum",
        "sim_config": {"k": 60, "m": 0.6, "amplitude": 0.1, "damping": False, "speed": 1},
        "sort_order": 10,
        "theory_markdown": """### I. Mục tiêu bài học (Chuẩn giảng dạy)
- Phát biểu được định nghĩa dao động điều hòa, đọc đúng biên độ $A$, chu kì $T$, tần số $f$, tần số góc $\\omega$, pha ban đầu $\\varphi_0$ từ phương trình và từ đồ thị $x - t$.
- Vận dụng linh hoạt **hệ thức độc lập thời gian** và **vòng tròn pha** để tính li độ, vận tốc, gia tốc ở mọi thời điểm.
- Phân tích được mối liên hệ pha giữa $x$, $v$, $a$ trên Lab mô phỏng 2D.

### II. Nội dung Lý thuyết trọng tâm

#### 1. Phương trình dao động điều hòa & Các đại lượng đặc trưng
$$x = A\\cos(\\omega t + \\varphi_0)$$
- **Li độ $x$:** Tọa độ của vật tính từ vị trí cân bằng $O$.
- **Biên độ $A > 0$:** Độ lệch cực đại ($x_{\\max} = A$, chiều dài quỹ đạo $L = 2A$).
- **Chu kì $T$ (s), Tần số $f$ (Hz), Tần số góc $\\omega$ (rad/s):**
$$\\omega = \\frac{2\\pi}{T} = 2\\pi f$$
- **Pha dao động $\\Phi = \\omega t + \\varphi_0$:** Xác định trạng thái (vị trí và chiều chuyển động) tại thời điểm $t$.

#### 2. Vận tốc, Gia tốc & Hệ thức độc lập thời gian
| Đại lượng | Phương trình | Quan hệ pha so với $x$ | Giá trị cực đại |
|---|---|---|---|
| Li độ $x$ | $A\\cos(\\omega t + \\varphi_0)$ | Gốc pha | $A$ (tại 2 biên) |
| Vận tốc $v = x'$ | $-\\omega A\\sin(\\omega t + \\varphi_0)$ | **Sớm pha $\\pi/2$** | $v_{\\max} = \\omega A$ (tại VTCB) |
| Gia tốc $a = v'$ | $-\\omega^2 x$ | **Ngược pha ($\\pi$)** | $a_{\\max} = \\omega^2 A$ (tại 2 biên) |

- **Hệ thức độc lập thời gian:**
$$A^2 = x^2 + \\frac{v^2}{\\omega^2} = \\frac{v^2}{\\omega^2} + \\frac{a^2}{\\omega^4}$$

### III. Ví dụ minh họa & Lưu ý sư phạm
**Ví dụ:** Một vật dao động điều hòa với tần số góc $\\omega = 10\\text{ rad/s}$. Khi ở li độ $x = 3\\text{ cm}$, vật có vận tốc $v = 40\\text{ cm/s}$. Tính biên độ $A$ và gia tốc cực đại.
*Giải:*
$$A = \\sqrt{x^2 + \\frac{v^2}{\\omega^2}} = \\sqrt{3^2 + \\frac{40^2}{10^2}} = \\sqrt{9 + 16} = 5\\text{ cm}$$
$$a_{\\max} = \\omega^2 A = 10^2 \\cdot 0{,}05 = 5\\text{ m/s}^2$$
> 💡 **Lưu ý giảng dạy:** Khi chiếu lên đường tròn pha (Lab bên phải), vectơ quay đi qua nửa trên đường tròn ứng với chiều âm ($v < 0$), nửa dưới ứng với chiều dương ($v > 0$).""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Vật lý 11)",
                "prompt_markdown": "Con lắc lò xo $k = 60\\text{ N/m}, m = 0{,}6\\text{ kg}$ dao động với $A = 10\\text{ cm}$. Tính tốc độ khi vật qua li độ $x = 6\\text{ cm}$.",
                "hint_markdown": "$\\omega = 10\\text{ rad/s}$, dùng $v = \\omega\\sqrt{A^2 - x^2}$.",
                "solution_markdown": "$|v| = 10\\sqrt{10^2 - 6^2} = 80\\text{ cm/s} = 0{,}8\\text{ m/s}$.",
                "lab_params": {"k": 60, "m": 0.6, "amplitude": 0.1, "damping": False, "speed": 1},
            },
            {
                "source_label": "Bài 2 (Luyện tập Vật lý 11)",
                "prompt_markdown": "Một vật dao động điều hòa có đồ thị $x(t)$ đạt cực đại dương lần đầu tại $t = 0{,}25\\text{ s}$ kể từ lúc qua VTCB theo chiều dương. Tính chu kì $T$ và tần số $f$.",
                "hint_markdown": "Từ VTCB đến biên dương hết $\\frac{T}{4}$.",
                "solution_markdown": "$\\frac{T}{4} = 0{,}25\\text{ s} \\implies T = 1\\text{ s}$ và $f = 1\\text{ Hz}$.",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Tại vị trí biên ($x = \\pm A$), độ lớn vận tốc của vật dao động điều hòa bằng:",
                "options": ["$\\omega A$", "$0$", "$\\omega^2 A$", "$\\frac{\\omega A}{2}$"],
                "correct_index": 1,
                "explanation_markdown": "Tại biên vật đổi chiều chuyển động nên vận tốc tức thời bằng $0$.",
            },
            {
                "prompt_markdown": "Trong dao động điều hòa, gia tốc luôn biến đổi như thế nào so với li độ?",
                "options": ["Cùng pha", "Ngược pha", "Sớm pha $\\pi/2$", "Trễ pha $\\pi/2$"],
                "correct_index": 1,
                "explanation_markdown": "Vì $a = -\\omega^2 x$ nên gia tốc luôn ngược pha với li độ và hướng về VTCB.",
            },
        ],
    },
    {
        "id": "phys-11-cd-2",
        "subject_id": "physics",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chủ đề 2: Sóng",
        "title": "Sóng dọc, Sóng ngang, Sóng âm & Sóng dừng (Lab 2D)",
        "summary": "Đặc trưng vật lí của sóng âm (tần số, cường độ âm, mức cường độ âm) và sóng dừng (Lab 2D).",
        "sim_type": "wave_interference",
        "sim_config": {"mode": "standing", "stringLenM": 0.9, "fixedEnds": 2, "standSpeed": 30, "standFreq": 50},
        "sort_order": 11,
        "theory_markdown": """### I. Mục tiêu bài học (Chuẩn giảng dạy)
- Phân biệt rõ **sóng ngang** và **sóng dọc** dựa vào phương dao động và môi trường truyền sóng.
- Tính được bước sóng $\\lambda$, cường độ âm $I$, mức cường độ âm $L$ (dB) và xác định số bụng/số nút trong **sóng dừng**.

### II. Nội dung Lý thuyết trọng tâm

#### 1. So sánh Sóng ngang và Sóng dọc
| Tiêu chí | Sóng ngang | Sóng dọc |
|---|---|---|
| Phương dao động | Vuông góc phương truyền sóng | Trùng phương truyền sóng |
| Môi trường truyền | Chất rắn và bề mặt chất lỏng | Chất rắn, chất lỏng và chất khí |
| Ví dụ | Sóng trên dây đàn, sóng mặt nước | Sóng âm trong không khí, sóng trên lò xo nén dãn |

- Công thức bước sóng: $\\lambda = vT = \\frac{v}{f}$ (khoảng cách giữa 2 điểm gần nhau nhất dao động cùng pha trên phương truyền).

#### 2. Sóng âm & Đặc trưng vật lí
- **Cường độ âm:** $I = \\frac{P}{4\\pi r^2}$ ($\\text{W/m}^2$).
- **Mức cường độ âm:** $L(\\text{B}) = \\log\\frac{I}{I_0}$ hoặc $L(\\text{dB}) = 10\\log\\frac{I}{I_0}$ (với $I_0 = 10^{-12}\\text{ W/m}^2$).
- Âm nghe được: $16\\text{ Hz} \\le f \\le 20\\,000\\text{ Hz}$; Hạ âm $< 16\\text{ Hz}$; Siêu âm $> 20\\,000\\text{ Hz}$.

#### 3. Điều kiện Sóng dừng
- **Hai đầu cố định:** $l = k\\frac{\\lambda}{2}$ ($k \\in \\mathbb{N}^*$) $\\implies$ có $k$ bụng sóng, $k+1$ nút sóng.
- **Một đầu cố định, một đầu tự do:** $l = (2k+1)\\frac{\\lambda}{4}$ ($k \\in \\mathbb{N}$) $\\implies$ có $k+1$ bụng, $k+1$ nút.

### III. Ví dụ minh họa & Lưu ý sư phạm
**Ví dụ:** Một sợi dây dài $l = 90\\text{ cm}$ căng ngang hai đầu cố định có sóng dừng với $3$ bụng sóng, tần số rung là $50\\text{ Hz}$. Tính tốc độ truyền sóng trên dây.
*Giải:*
Số bụng $k = 3 \\implies l = 3\\frac{\\lambda}{2} \\implies \\lambda = \\frac{2l}{3} = 0{,}6\\text{ m}$.
Tốc độ truyền sóng: $v = \\lambda f = 0{,}6 \\cdot 50 = 30\\text{ m/s}$.
> 💡 **Lưu ý giảng dạy:** Khoảng cách giữa hai nút (hoặc hai bụng) liên tiếp là $\\frac{\\lambda}{2}$; giữa nút và bụng kề nhau là $\\frac{\\lambda}{4}$.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Vật lý 11)",
                "prompt_markdown": "Một dây đàn dài $l = 60\\text{ cm}$ cố định hai đầu, tốc độ truyền sóng trên dây là $v = 240\\text{ m/s}$. Tính tần số âm cơ bản ($k = 1$).",
                "hint_markdown": "Âm cơ bản ứng với 1 bó sóng: $l = \\frac{\\lambda}{2} \\implies \\lambda = 2l$.",
                "solution_markdown": "$\\lambda = 1{,}2\\text{ m} \\implies f_0 = \\frac{v}{\\lambda} = \\frac{240}{1{,}2} = 200\\text{ Hz}$.",
            },
            {
                "source_label": "Cơ bản · Bài 2 (Vật lý 11)",
                "prompt_markdown": "Một nguồn âm điểm phát công suất $P$. Tại điểm $A$ có mức cường độ âm $60\\text{ dB}$. Tính cường độ âm tại $A$ biết $I_0 = 10^{-12}\\text{ W/m}^2$.",
                "hint_markdown": "Dùng $I = I_0 \\cdot 10^{L/10}$.",
                "solution_markdown": "$I = 10^{-12} \\cdot 10^{60/10} = 10^{-6}\\text{ W/m}^2$.",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Sóng âm truyền trong không khí là loại sóng nào?",
                "options": ["Sóng ngang", "Sóng dọc", "Sóng điện từ", "Sóng dừng"],
                "correct_index": 1,
                "explanation_markdown": "Trong chất khí chỉ truyền được sóng dọc (sự nén dãn của các lớp không khí).",
            },
            {
                "prompt_markdown": "Trên một dây có sóng dừng, khoảng cách giữa một nút sóng và một bụng sóng liên tiếp bằng:",
                "options": ["$\\lambda$", "$\\frac{\\lambda}{2}$", "$\\frac{\\lambda}{4}$", "$2\\lambda$"],
                "correct_index": 2,
                "explanation_markdown": "Khoảng cách giữa 2 nút liên tiếp là $\\lambda/2$, bụng nằm chính giữa nên cách nút $\\lambda/4$.",
            },
        ],
    },
    {
        "id": "phys-11-cd-3",
        "subject_id": "physics",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chủ đề 3: Trường tĩnh điện",
        "title": "Lực tương tác tĩnh điện & Đường sức điện trường (Lab 2D)",
        "summary": "Vẽ phổ đường sức điện trường đều, điện trường điểm và giải bài toán cân bằng điện tích (Lab 2D).",
        "sim_type": "electric_field",
        "sim_config": {"mode": "charges", "q1": 4, "q2": -4, "distanceCm": 12, "eps": 1},
        "sort_order": 12,
        "theory_markdown": """### I. Mục tiêu bài học (Chuẩn giảng dạy)
- Phát biểu và viết được công thức **Định luật Coulomb**, xác định phương chiều lực tương tác giữa hai điện tích điểm.
- Vẽ đúng phổ **đường sức điện** của điện tích điểm dương, âm và tụ điện phẳng (điện trường đều).
- Áp dụng **nguyên lý chồng chất điện trường** $\\vec{E} = \\vec{E}_1 + \\vec{E}_2$ để giải bài toán tổng hợp vectơ.

### II. Nội dung Lý thuyết trọng tâm

#### 1. Định luật Coulomb
$$F = k\\frac{|q_1 q_2|}{\\varepsilon r^2}, \\quad k = 9\\cdot 10^9\\text{ N}\\cdot\\text{m}^2/\\text{C}^2$$
- Hai điện tích cùng dấu đẩy nhau, trái dấu hút nhau dọc theo đường thẳng nối hai điện tích.
- $\\varepsilon$ là hằng số điện môi của môi trường ($\\varepsilon_{\\text{chân không}} = 1$).

#### 2. Cường độ điện trường & Đường sức điện
- Cường độ điện trường tại điểm $M$: $\\vec{E} = \\frac{\\vec{F}}{q}$, độ lớn $E = k\\frac{|Q|}{\\varepsilon r^2}$ (đơn vị: $\\text{V/m}$).
- **Chiều vectơ $\\vec{E}$:** Hướng **ra xa** điện tích nguồn $Q > 0$, hướng **lại gần** $Q < 0$.
- **Đặc điểm đường sức điện:**
  1. Qua mỗi điểm trong điện trường chỉ có 1 đường sức, các đường sức **không cắt nhau**.
  2. Đường sức là đường có hướng: đi ra từ $Q > 0$, kết thúc ở $Q < 0$ (hoặc ra vô cực).
  3. Nơi nào điện trường mạnh thì đường sức vẽ dày, nơi yếu vẽ thưa.

#### 3. Điện trường đều & Công của lực điện
- Trong tụ điện phẳng: $E = \\frac{U}{d}$ (đường sức là các đường thẳng song song cách đều).
- Công của lực điện: $A_{MN} = qEd$ (không phụ thuộc hình dạng đường đi, chỉ phụ thuộc vị trí đầu và cuối $\\implies$ trường tĩnh điện là **trường thế**).

### III. Ví dụ minh họa & Lưu ý sư phạm
**Ví dụ:** Hai điện tích $q_1 = +4\\cdot 10^{-8}\\text{ C}$ và $q_2 = -4\\cdot 10^{-8}\\text{ C}$ đặt tại $A, B$ cách nhau $20\\text{ cm}$ trong không khí. Tính cường độ điện trường tại trung điểm $O$ của $AB$.
*Giải:*
$r_1 = r_2 = 0{,}1\\text{ m}$. Tại $O$, $\\vec{E}_1$ hướng ra xa $A$ (về $B$), $\\vec{E}_2$ hướng vào $B$ $\\implies \\vec{E}_1 \\uparrow\\uparrow \\vec{E}_2$.
$$E_1 = E_2 = 9\\cdot 10^9 \\cdot \\frac{4\\cdot 10^{-8}}{0{,}1^2} = 3{,}6\\cdot 10^4\\text{ V/m}$$
$$E_O = E_1 + E_2 = 7{,}2\\cdot 10^4\\text{ V/m}$$
> 💡 **Lưu ý giảng dạy:** Lực điện tác dụng lên điện tích thử $q < 0$ luôn **ngược chiều** $\\vec{E}$; lên $q > 0$ luôn **cùng chiều** $\\vec{E}$.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Vật lý 11)",
                "prompt_markdown": "Tính cường độ điện trường tại điểm $M$ cách điện tích điểm $Q = 4\\cdot 10^{-8}\\text{ C}$ một đoạn $r = 20\\text{ cm}$ trong chân không.",
                "hint_markdown": "Đổi $r = 0{,}2\\text{ m}$, dùng $E = k\\frac{|Q|}{r^2}$.",
                "solution_markdown": "$E = 9\\cdot 10^9 \\cdot \\frac{4\\cdot 10^{-8}}{0{,}2^2} = 9000\\text{ V/m}$.",
            },
            {
                "source_label": "Cơ bản · Bài 2 (Vật lý 11)",
                "prompt_markdown": "Một electron ($q = -1{,}6\\cdot 10^{-19}\\text{ C}$) di chuyển dọc theo một đường sức điện trường đều $E = 2000\\text{ V/m}$ đi được quãng đường $d = 5\\text{ cm}$ theo chiều điện trường. Tính công của lực điện.",
                "hint_markdown": "Đi cùng chiều $\\vec{E}$ nên $d_{MN} = +0{,}05\\text{ m}$.",
                "solution_markdown": "$A = qEd = -1{,}6\\cdot 10^{-19} \\cdot 2000 \\cdot 0{,}05 = -1{,}6\\cdot 10^{-17}\\text{ J}$.",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Đường sức điện của một điện tích điểm âm có dạng là:",
                "options": ["Các đường tròn đồng tâm", "Các tia thẳng hướng ra xa điện tích", "Các tia thẳng hướng vào điện tích", "Các đường xoắn ốc"],
                "correct_index": 2,
                "explanation_markdown": "Đường sức điện luôn xuất phát ở điện tích dương hoặc vô cực và kết thúc ở điện tích âm.",
            },
            {
                "prompt_markdown": "Nếu tăng khoảng cách giữa hai điện tích điểm lên $3$ lần (giữ nguyên điện tích và môi trường) thì lực Coulomb thay đổi thế nào?",
                "options": ["Giảm $3$ lần", "Tăng $3$ lần", "Giảm $9$ lần", "Tăng $9$ lần"],
                "correct_index": 2,
                "explanation_markdown": "Vì $F \\propto \\frac{1}{r^2}$ nên khi $r$ tăng $3$ lần thì $F$ giảm $3^2 = 9$ lần.",
            },
        ],
    },
    {
        "id": "phys-11-cd-4",
        "subject_id": "physics",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chủ đề 4: Dòng điện, Mạch điện",
        "title": "Cường độ dòng điện, Định luật Ohm & Định luật Joule–Lenz (Lab 2D)",
        "summary": "Vận tốc trôi của electron I = Snve, điện trở dây dẫn R = ρl/S và nhiệt lượng tỏa ra Q = I²Rt (Lab 2D).",
        "sim_type": "dc_circuit",
        "sim_config": {"mode": "micro", "microI": 3.4, "wireAreaMm2": 1.0},
        "sort_order": 13,
        "theory_markdown": """### I. Mục tiêu bài học (Chuẩn giảng dạy)
- Định nghĩa đúng **cường độ dòng điện** ($I = \\frac{\\Delta q}{\\Delta t}$) và giải thích được biểu thức liên hệ với **tốc độ trôi** của electron tự do ($I = S n v |e|$).
- Nắm chắc **Định luật Ohm** cho vật dẫn kim loại ($I = \\frac{U}{R}$) và công thức điện trở theo kích thước dây dẫn ($R = \\rho\\frac{l}{S}$).
- Tính thành thạo nhiệt lượng tỏa ra theo **Định luật Joule – Lenz** ($Q = I^2 R t$).

### II. Nội dung Lý thuyết trọng tâm

#### 1. Cường độ dòng điện & Vận tốc trôi của Electron
- **Cường độ dòng điện không đổi:** $I = \\frac{q}{t}$ (đơn vị: Ampere, $\\text{A} = \\text{C/s}$).
- **Biểu thức vi mô:**
$$I = S \\cdot n \\cdot v \\cdot |e|$$
  - $S$ ($\\text{m}^2$): tiết diện thẳng dây dẫn; $n$ ($\\text{m}^{-3}$): mật độ hạt tải điện tự do; $v$ ($\\text{m/s}$): tốc độ dịch chuyển có hướng (vận tốc trôi, rất nhỏ cỡ $\\text{mm/s}$); $|e| = 1{,}6\\cdot 10^{-19}\\text{ C}$.

#### 2. Điện trở & Định luật Joule – Lenz
- **Điện trở dây dẫn đồng chất:** $R = \\rho\\frac{l}{S}$ ($\\rho$: điện trở suất, đơn vị $\\Omega\\cdot\\text{m}$).
- **Nhiệt lượng tỏa ra trên điện trở thuần $R$ (Định luật Joule – Lenz):**
$$Q = I^2 R t = U I t = \\frac{U^2}{R} t$$

### III. Ví dụ minh họa & Lưu ý sư phạm
**Ví dụ:** Một dây đồng có tiết diện $S = 1\\text{ mm}^2 = 10^{-6}\\text{ m}^2$, mật độ electron tự do $n = 8{,}5\\cdot 10^{28}\\text{ m}^{-3}$ mang dòng điện $I = 3{,}4\\text{ A}$. Tính vận tốc trôi $v$ của electron.
*Giải:*
$$v = \\frac{I}{S n |e|} = \\frac{3{,}4}{10^{-6} \\cdot 8{,}5\\cdot 10^{28} \\cdot 1{,}6\\cdot 10^{-19}} = 2{,}5\\cdot 10^{-4}\\text{ m/s} = 0{,}25\\text{ mm/s}$$""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Vật lý 11)",
                "prompt_markdown": "Trong thời gian $4\\text{ s}$, có điện lượng $12\\text{ C}$ chuyển qua tiết diện thẳng của dây dẫn. Tính cường độ dòng điện $I$.",
                "hint_markdown": "$I = \\frac{\\Delta q}{\\Delta t}$.",
                "solution_markdown": "$I = \\frac{12}{4} = 3\\text{ A}$.",
            },
            {
                "source_label": "Cơ bản · Bài 2 (Vật lý 11)",
                "prompt_markdown": "Một bếp điện có điện trở $R = 44\\;\\Omega$ mắc vào hiệu điện thế $220\\text{ V}$. Tính nhiệt lượng bếp tỏa ra trong $10$ phút.",
                "hint_markdown": "Dùng $Q = \\frac{U^2}{R} t$ với $t = 600\\text{ s}$.",
                "solution_markdown": "$Q = \\frac{220^2}{44} \\cdot 600 = 1100 \\cdot 600 = 660\\,000\\text{ J} = 660\\text{ kJ}$.",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Khi dòng điện $I = 2\\text{ A}$ chạy qua điện trở $R = 10\\;\\Omega$ trong $5\\text{ s}$, nhiệt lượng tỏa ra bằng:",
                "options": ["$100\\text{ J}$", "$200\\text{ J}$", "$400\\text{ J}$", "$50\\text{ J}$"],
                "correct_index": 1,
                "explanation_markdown": "$Q = I^2 R t = 2^2 \\cdot 10 \\cdot 5 = 200\\text{ J}$.",
            },
            {
                "prompt_markdown": "Nếu cắt đôi một đoạn dây dẫn đồng chất tiết diện đều rồi chập hai nửa lại thành một dây dẫn dài bằng một nửa ban đầu (nhưng tiết diện gấp đôi), điện trở của dây mới so với ban đầu sẽ:",
                "options": ["Giảm $2$ lần", "Giảm $4$ lần", "Tăng $2$ lần", "Không đổi"],
                "correct_index": 1,
                "explanation_markdown": "Từ $R = \\rho\\frac{l}{S}$: $l' = l/2$ và $S' = 2S \\implies R' = \\frac{1}{4} R$.",
            },
        ],
    },
]

# Chỉ bổ sung cho 8 bài phụ trợ CTST/CD Lớp 11; KHÔNG ghi đè giáo án chuyên sâu Lớp 10 & 12
apply_all_phys10_12_enrichment(_PHYS_11_SUPPLEMENTAL)

PHYSICS_CURRICULUM: List[LessonSpec] = [
    *[item for item in PHYSICS_10_12_DEEP_TOPICS if item["grade"] == 10],
    *apply_phys11_enrichment(PHYS_11_KNTT_CH1_CH2 + PHYS_11_KNTT_CH3_CH4),
    *_PHYS_11_SUPPLEMENTAL,
    *[item for item in PHYSICS_10_12_DEEP_TOPICS if item["grade"] == 12],
]
