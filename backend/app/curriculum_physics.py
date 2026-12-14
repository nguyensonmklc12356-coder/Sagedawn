"""
Giáo án Lý thuyết đầy đủ, Bài tập vận dụng & Trắc nghiệm môn VẬT LÝ THPT (Lớp 10, 11, 12)
Biên soạn theo khung chuẩn Chương trình GDPT 2018 (Toán – Lý – Hóa THPT).
Bao gồm trọn bộ 26 bài Vật lí 11 (Chuẩn GDPT 2018) chi tiết chuẩn giảng dạy + 4 Phòng Lab Vật lý 11 tương tác.
"""
from typing import Any, Dict, List

from .curriculum_phys11_kntt_ch12 import PHYS_11_KNTT_CH1_CH2
from .curriculum_phys11_kntt_ch34 import PHYS_11_KNTT_CH3_CH4
from .curriculum_phys11_kntt_enrichment import apply_phys11_enrichment

LessonSpec = Dict[str, Any]

PHYSICS_CURRICULUM: List[LessonSpec] = [
    # =========================================================================
    # VẬT LÝ LỚP 10 (GDPT 2018, GDPT 2018, CD)
    # =========================================================================
    {
        "id": "phys-10-kntt-1",
        "subject_id": "physics",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương II: Động học",
        "title": "Chuyển động thẳng biến đổi đều & Sự rơi tự do",
        "summary": "Gia tốc tức thời, 4 công thức động học thẳng biến đổi đều, đồ thị (v-t) và chuyển động rơi tự do.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 10,
        "theory_markdown": """### I. Mục tiêu bài học
- Phân biệt được tốc độ trung bình và vận tốc tức thời; nêu đúng định nghĩa và đơn vị của gia tốc $a$ ($\\text{m/s}^2$).
- Vận dụng hệ thống 4 công thức chuyển động thẳng biến đổi đều và giải bài toán rơi tự do không vận tốc đầu.

### II. Hệ thống Công thức Động học (Gia tốc $a = \\text{const}$)
| Đại lượng | Chuyển động thẳng BĐĐ | Rơi tự do ($v_0 = 0, a = g \\approx 9{,}8\\text{ m/s}^2$) |
| :--- | :--- | :--- |
| Vận tốc tức thời | $v = v_0 + at$ | $v = gt$ |
| Độ dịch chuyển / Quãng đường | $d = v_0 t + \\frac{1}{2}at^2$ | $h = \\frac{1}{2}gt^2$ |
| Công thức độc lập thời gian | $v^2 - v_0^2 = 2ad$ | $v^2 = 2gh$ |
| Vận tốc trung bình | $v_{\\text{tb}} = \\frac{v_0 + v}{2}$ | $t_{\\text{rơi}} = \\sqrt{\\frac{2h}{g}}$ |

### III. Lưu ý sư phạm trên lớp
- **Dấu của $a$ và $v$:** Chuyển động **nhanh dần đều** khi $a$ và $v$ **cùng dấu** ($a \\cdot v > 0$); **chậm dần đều** khi $a$ và $v$ **trái dấu** ($a \\cdot v < 0$) — KHÔNG phải cứ $a < 0$ là chậm dần đều!
- **Đọc đồ thị $(v-t)$:** Độ dốc của đường biểu diễn là gia tốc $a$; diện tích hình thang dưới đồ thị chính là độ dịch chuyển $d$.

### IV. Ví dụ minh họa
Một vật rơi tự do từ độ cao $h = 45\\text{ m}$ với $g = 10\\text{ m/s}^2$. Tính thời gian rơi và vận tốc chạm đất.
**Giải:** $t = \\sqrt{\\frac{2\\cdot 45}{10}} = 3\\text{ s}$; $v = gt = 10 \\cdot 3 = 30\\text{ m/s}$.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Vật lý 10)",
                "prompt_markdown": "Một ô tô đang chạy với vận tốc $v_0 = 54\\text{ km/h}$ thì hãm phanh, chuyển động thẳng chậm dần đều và dừng lại sau $5\\text{ s}$. Tính gia tốc $a$ và quãng đường đi được trong $5\\text{ s}$ đó.",
                "hint_markdown": "Đổi $54\\text{ km/h} = 15\\text{ m/s}$. Áp dụng $v = v_0 + at$ với $v = 0$.",
                "solution_markdown": "Đổi $v_0 = 15\\text{ m/s}$. Ta có $0 = 15 + a\\cdot 5 \\implies a = -3\\text{ m/s}^2$. Quãng đường $s = 15\\cdot 5 + \\frac{1}{2}(-3)\\cdot 5^2 = 37{,}5\\text{ m}$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Trong chuyển động thẳng chậm dần đều, nhận xét nào sau đây **đúng**?",
                "options": ["Gia tốc luôn âm ($a < 0$)", "Vectơ gia tốc cùng chiều với vectơ vận tốc", "Tích $a \\cdot v < 0$", "Vận tốc tăng đều theo thời gian"],
                "correct_index": 2,
                "explanation_markdown": "Chậm dần đều khi gia tốc và vận tốc ngược dấu nhau ($a \\cdot v < 0$).",
            }
        ],
    },
    {
        "id": "phys-10-kntt-2",
        "subject_id": "physics",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương II: Động học",
        "title": "Chuyển động ném ngang & Chuyển động ném xiên (Lab 2D)",
        "summary": "Phân tích chuyển động ném thành 2 phương độc lập Ox và Oy, tầm xa, độ cao cực đại & lực cản không khí.",
        "sim_type": "projectile_drag",
        "sim_config": {"v0": 25, "angle": 45, "h0": 0, "planet": "earth", "airDrag": True},
        "sort_order": 11,
        "theory_markdown": """### I. Mục tiêu bài học
- Phân tích được chuyển động ném thành hai chuyển động thành phần độc lập: thẳng đều theo phương ngang $Ox$ và rơi tự do/biến đổi đều theo phương đứng $Oy$.
- So sánh trực quan quỹ đạo parabol lí tưởng (không lực cản) và quỹ đạo thực tế (có lực cản không khí) trên Lab 2D.

### II. Công thức Chuyển động Ném (Bỏ qua lực cản)
| Dạng chuyển động | Phương ngang ($Ox$) | Phương đứng ($Oy$) | Tầm xa $L$ |
| :--- | :--- | :--- | :--- |
| **Ném ngang** từ độ cao $h_0$ | $x = v_0 t$ | $y = h_0 - \\frac{1}{2}gt^2$ | $L = v_0 \\sqrt{\\frac{2h_0}{g}}$ |
| **Ném xiên** góc $\\alpha$ từ đất | $x = (v_0\\cos\\alpha)t$ | $y = (v_0\\sin\\alpha)t - \\frac{1}{2}gt^2$ | $L = \\frac{v_0^2\\sin(2\\alpha)}{g}$ |

- **Độ cao cực đại (ném xiên từ đất):** $H_{\\max} = \\frac{v_0^2\\sin^2\\alpha}{2g}$.
- **Lưu ý quan trọng:** Thời gian rơi của vật ném ngang chỉ phụ thuộc vào độ cao $h_0$ ($t = \\sqrt{\\frac{2h_0}{g}}$), **không** phụ thuộc vào vận tốc ném ngang $v_0$!""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Vật lý 10)",
                "prompt_markdown": "Một vật được ném xiên từ mặt đất ($h_0 = 0$) với $v_0 = 25\\text{ m/s}$, góc $\\alpha = 45^\\circ$ trên Trái Đất ($g = 9{,}81\\text{ m/s}^2$). Tính tầm xa lí tưởng $L$.",
                "hint_markdown": "Bấm **Nạp số liệu vào Lab** để quan sát đường nét đứt lý tưởng và đọc ngay giá trị $L$.",
                "solution_markdown": "$L = \\frac{25^2 \\cdot \\sin 90^\\circ}{9{,}81} \\approx 63{,}71\\text{ m}$.",
                "lab_params": {"v0": 25, "angle": 45, "h0": 0, "planet": "earth", "airDrag": False},
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Hai viên bi giống nhau ở cùng độ cao $h$: bi 1 thả rơi tự do, bi 2 ném ngang với vận tốc $v_0$. Bi nào chạm đất trước (bỏ qua lực cản)?",
                "options": ["Bi 1 chạm đất trước", "Bi 2 chạm đất trước", "Cả hai chạm đất cùng lúc", "Tùy vào giá trị $v_0$"],
                "correct_index": 2,
                "explanation_markdown": "Cả hai có cùng chuyển động theo phương đứng $h = \\frac{1}{2}gt^2$ nên thời gian chạm đất như nhau.",
            }
        ],
    },
    {
        "id": "phys-10-kntt-3",
        "subject_id": "physics",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương IV: Động lực học",
        "title": "Ba định luật Newton & Lực ma sát, Lực cản",
        "summary": "Quán tính, định luật II Newton F = ma, cặp lực trực đối và phân loại lực ma sát trượt/nghỉ.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 12,
        "theory_markdown": """### I. Mục tiêu bài học
- Phát biểu chính xác ba định luật Newton và hiểu rõ bản chất quán tính của vật (khối lượng là thước đo mức quán tính).
- Vẽ giản đồ lực (Free-Body Diagram) và chiếu lên hệ trục tọa độ để giải bài toán lực kéo + lực ma sát.

### II. Nội dung Ba Định luật Newton & Lực cơ học
1. **Định luật I (Quán tính):** Nếu hợp lực tác dụng lên vật bằng $\\vec{0}$, vật đứng yên tiếp tục đứng yên, vật đang chuyển động tiếp tục chuyển động thẳng đều.
2. **Định luật II:** $\\vec{a} = \\frac{\\vec{F}_{\\text{hl}}}{m} \\iff \\vec{F}_{\\text{hl}} = m\\vec{a}$ ($1\\text{ N} = 1\\text{ kg}\\cdot\\text{m/s}^2$).
3. **Định luật III (Tương tác):** $\\vec{F}_{AB} = -\\vec{F}_{BA}$ (cặp lực - phản lực đặt lên **hai vật khác nhau**, không tự triệt tiêu!).
4. **Lực ma sát trượt:** $F_{\\text{mst}} = \\mu_t N$ (ngược chiều chuyển động, tỉ lệ với áp lực $N$, không phụ thuộc diện tích tiếp xúc).""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Vật lý 10)",
                "prompt_markdown": "Kéo một thùng hàng khối lượng $m = 20\\text{ kg}$ trượt trên sàn ngang với lực kéo $F = 80\\text{ N}$ theo phương ngang. Hệ số ma sát trượt $\\mu = 0{,}2$, lấy $g = 10\\text{ m/s}^2$. Tính gia tốc của thùng.",
                "hint_markdown": "Áp lực $N = mg = 200\\text{ N}$, lực ma sát $F_{\\text{ms}} = \\mu N$. Chiếu định luật II Newton: $F - F_{\\text{ms}} = ma$.",
                "solution_markdown": "$F_{\\text{ms}} = 0{,}2 \\cdot 200 = 40\\text{ N}$. Gia tốc $a = \\frac{80 - 40}{20} = 2\\text{ m/s}^2$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Cặp lực và phản lực trong Định luật III Newton có đặc điểm nào sau đây?",
                "options": ["Cân bằng nhau vì đặt vào cùng một vật", "Xuất hiện cùng lúc, cùng giá, ngược chiều, đặt vào hai vật khác nhau", "Lực tác dụng luôn lớn hơn phản lực", "Chỉ xuất hiện khi vật chuyển động"],
                "correct_index": 1,
                "explanation_markdown": "Lực và phản lực luôn đặt lên hai vật khác nhau nên không phải hai lực cân bằng.",
            }
        ],
    },
    {
        "id": "phys-10-kntt-4",
        "subject_id": "physics",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương V: Năng lượng, Công, Công suất",
        "title": "Công, Công suất, Động năng, Thế năng & Bảo toàn Cơ năng",
        "summary": "Công cơ học A = Fs cosα, định lí động năng, thế năng trọng trường và định luật bảo toàn cơ năng.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 13,
        "theory_markdown": """### I. Mục tiêu bài học
- Tính được công, công suất trung bình và công suất tức thời.
- Vận dụng Định lí động năng và Định luật bảo toàn cơ năng giải bài toán cơ học nhanh gọn.

### II. Bảng Công thức Năng lượng
| Khái niệm | Công thức | Đơn vị / Điều kiện |
| :--- | :--- | :--- |
| **Công cơ học** | $A = F \\cdot s \\cdot \\cos\\alpha$ | Joule (J). $\\alpha = 90^\\circ \\Rightarrow A = 0$ |
| **Công suất** | $\\mathcal{P} = \\frac{A}{t} = F \\cdot v$ | Watt (W). $1\\text{ kW} = 1000\\text{ W}$ |
| **Động năng** | $W_{\\text{đ}} = \\frac{1}{2}mv^2$ | Định lí động năng: $\\Delta W_{\\text{đ}} = A_{\\text{ngoại lực}}$ |
| **Thế năng trọng trường** | $W_{\\text{t}} = mgh$ | Chọn mốc thế năng $h = 0$ |
| **Cơ năng** | $W = \\frac{1}{2}mv^2 + mgh$ | Bảo toàn khi chỉ có trọng lực/đàn hồi sinh công |""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Vật lý 10)",
                "prompt_markdown": "Thả một vật khối lượng $m = 1\\text{ kg}$ trượt không ma sát từ đỉnh dốc cao $h = 5\\text{ m}$ xuống chân dốc ($g = 10\\text{ m/s}^2$). Tính vận tốc vật ở chân dốc.",
                "hint_markdown": "Áp dụng bảo toàn cơ năng $mgh = \\frac{1}{2}mv^2$.",
                "solution_markdown": "$v = \\sqrt{2gh} = \\sqrt{2 \\cdot 10 \\cdot 5} = 10\\text{ m/s}$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Khi một vật rơi tự do từ trên cao xuống (bỏ qua lực cản), đại lượng nào **không đổi**?",
                "options": ["Động năng", "Thế năng", "Cơ năng", "Động lượng"],
                "correct_index": 2,
                "explanation_markdown": "Thế năng chuyển hóa dần thành động năng nhưng tổng cơ năng $W = W_đ + W_t$ được bảo toàn.",
            }
        ],
    },
    # GDPT 2018 & CD Lý 10
    {
        "id": "phys-10-ctst-1",
        "subject_id": "physics",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương II: Mô tả chuyển động",
        "title": "Đồ thị độ dịch chuyển – thời gian & Vận tốc – thời gian",
        "summary": "Phân biệt quãng đường s và độ dịch chuyển d, đọc đồ thị (d-t) và (v-t).",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 10,
        "theory_markdown": """### I. Mục tiêu bài học
- Phân biệt quãng đường $s$ (đại lượng vô hướng, $\\ge 0$) và độ dịch chuyển $\\vec{d}$ (vectơ nối điểm đầu và điểm cuối).
- Khai thác thông tin từ đồ thị $(d-t)$ và $(v-t)$.

### II. Quy tắc đọc Đồ thị Động học
- **Đồ thị $(d-t)$ của chuyển động thẳng đều:** Đường thẳng xiên có hệ số góc (độ dốc) chính bằng **vận tốc $v = \\frac{\\Delta d}{\\Delta t}$**.
- **Đồ thị $(v-t)$:** Hệ số góc bằng **gia tốc $a$**; diện tích phần hình phẳng giới hạn bởi đồ thị và trục $Ot$ bằng **độ dịch chuyển $d$**.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Vật lý 10)",
                "prompt_markdown": "Một người đi bộ về hướng Đông $300\\text{ m}$, sau đó rẽ sang hướng Bắc $400\\text{ m}$. Tính quãng đường đi được và độ lớn độ dịch chuyển.",
                "hint_markdown": "Độ dịch chuyển là cạnh huyền tam giác vuông có hai cạnh góc vuông $300$ và $400$.",
                "solution_markdown": "Quãng đường $s = 300 + 400 = 700\\text{ m}$. Độ lớn độ dịch chuyển $d = \\sqrt{300^2 + 400^2} = 500\\text{ m}$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Một vật đi hết một vòng tròn bán kính $R$ và quay về đúng vị trí ban đầu. Độ dịch chuyển của vật bằng:",
                "options": ["$2\\pi R$", "$\\pi R^2$", "$2R$", "$0$"],
                "correct_index": 3,
                "explanation_markdown": "Điểm đầu và điểm cuối trùng nhau nên độ dịch chuyển $d = 0$.",
            }
        ],
    },
    {
        "id": "phys-10-ctst-2",
        "subject_id": "physics",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương III: Chuyển động biến đổi",
        "title": "Chuyển động ném & So sánh quỹ đạo trên các hành tinh (Lab 2D)",
        "summary": "Khảo sát tầm xa, độ cao cực đại phụ thuộc góc bắn và gia tốc trọng trường g (Lab 2D).",
        "sim_type": "projectile_drag",
        "sim_config": {"v0": 28, "angle": 45, "h0": 2, "planet": "moon", "airDrag": False},
        "sort_order": 11,
        "theory_markdown": """### I. Mục tiêu bài học
- Thiết lập phương trình quỹ đạo dạng parabol: $y = x\\tan\\alpha - \\frac{g}{2v_0^2\\cos^2\\alpha}x^2$.
- Khảo sát ảnh hưởng của gia tốc trọng trường $g$ (Trái Đất, Mặt Trăng, Sao Hỏa) lên tầm xa bằng Lab 2D.

### II. Kết luận thực nghiệm quan trọng
- Khi ném từ mặt đất bỏ qua lực cản, hai góc bù nhau ($\\alpha_1 + \\alpha_2 = 90^\\circ$, ví dụ $30^\\circ$ và $60^\\circ$) cho **cùng tầm xa $L$**, đạt cực đại tại $\\alpha = 45^\\circ$.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Vật lý 10)",
                "prompt_markdown": "Ném vật với $v_0 = 20\\text{ m/s}, \\alpha = 45^\\circ, h_0 = 0$ trên Mặt Trăng ($g = 1{,}62\\text{ m/s}^2$). Tầm xa tăng gấp mấy lần so với Trái Đất ($9{,}81\\text{ m/s}^2$)?",
                "hint_markdown": "Tỉ số tầm xa $\\frac{L_{\\text{Mặt Trăng}}}{L_{\\text{Trái Đất}}} = \\frac{g_{\\text{Trái Đất}}}{g_{\\text{Mặt Trăng}}}$.",
                "solution_markdown": "Tầm xa tăng gấp $\\frac{9{,}81}{1{,}62} \\approx 6{,}05$ lần ($L \\approx 246{,}9\\text{ m}$).",
                "lab_params": {"v0": 20, "angle": 45, "h0": 0, "planet": "moon", "airDrag": False},
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Ở cùng tốc độ đầu $v_0$ và bỏ qua lực cản, cặp góc ném nào từ mặt đất cho cùng tầm xa?",
                "options": ["$20^\\circ$ và $40^\\circ$", "$30^\\circ$ và $60^\\circ$", "$45^\\circ$ và $60^\\circ$", "$15^\\circ$ và $45^\\circ$"],
                "correct_index": 1,
                "explanation_markdown": "Vì $\\sin(2\\cdot 30^\\circ) = \\sin 60^\\circ = \\sin 120^\\circ = \\sin(2\\cdot 60^\\circ)$.",
            }
        ],
    },
    {
        "id": "phys-10-ctst-3",
        "subject_id": "physics",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương VII: Biến dạng của vật rắn & Áp suất",
        "title": "Định luật Hooke & Áp suất chất lỏng",
        "summary": "Biến dạng đàn hồi, giới hạn đàn hồi, định luật Hooke F = k|Δl| và áp suất thủy tĩnh p = p0 + ρgh.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 12,
        "theory_markdown": """### I. Mục tiêu bài học
- Phát biểu Định luật Hooke và nhận biết giới hạn đàn hồi của vật rắn.
- Tính được áp suất chất lỏng tại độ sâu $h$ và áp dụng nguyên lí Pascal.

### II. Công thức trọng tâm
1. **Định luật Hooke:** Trong giới hạn đàn hồi, độ lớn lực đàn hồi tỉ lệ thuận với độ biến dạng:
   $$F_{\\text{đh}} = k|\\Delta l| = k|l - l_0|$$
   *(Với $k$ là độ cứng lò xo, đơn vị $\\text{N/m}$; $\\Delta l$ đổi sang mét).*
2. **Áp suất chất lỏng ở độ sâu $h$:**
   $$p = p_0 + \\rho g h$$
   *(Trong đó $\\rho$ là khối lượng riêng $\\text{kg/m}^3$, $p_0 \\approx 1{,}013 \\cdot 10^5\\text{ Pa}$).*""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Vật lý 10)",
                "prompt_markdown": "Treo vật $m = 200\\text{ g}$ vào lò xo thẳng đứng có $k = 50\\text{ N/m}$, $g = 10\\text{ m/s}^2$. Tính độ giãn của lò xo khi cân bằng.",
                "hint_markdown": "Khi cân bằng $F_{\\text{đh}} = P = mg$. Nhớ đổi $200\\text{ g} = 0{,}2\\text{ kg}$.",
                "solution_markdown": "$\\Delta l = \\frac{mg}{k} = \\frac{0{,}2 \\cdot 10}{50} = 0{,}04\\text{ m} = 4\\text{ cm}$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Đơn vị của độ cứng lò xo $k$ trong hệ SI là:",
                "options": ["$\\text{N}\\cdot\\text{m}$", "$\\text{N/m}$", "$\\text{J/m}$", "$\\text{Pa}$"],
                "correct_index": 1,
                "explanation_markdown": "Từ $k = F / |\\Delta l|$, đơn vị là $\\text{N/m}$.",
            }
        ],
    },
    {
        "id": "phys-10-ctst-4",
        "subject_id": "physics",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương VIII: Động lực học chuyển động tròn",
        "title": "Chuyển động tròn đều & Lực hướng tâm",
        "summary": "Tốc độ góc ω, chu kì T, gia tốc hướng tâm a_ht = v²/r và bản chất lực hướng tâm.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 13,
        "theory_markdown": """### I. Mục tiêu bài học
- Liên hệ được giữa tốc độ dài $v$, tốc độ góc $\\omega$, chu kì $T$ và tần số $f$ trong chuyển động tròn đều.
- Hiểu rõ lực hướng tâm **không phải một loại lực mới**, mà là hợp lực hướng vào tâm quỹ đạo.

### II. Hệ thống Công thức Chuyển động tròn đều
$$v = \\omega r \\qquad ; \\qquad T = \\frac{2\\pi}{\\omega} = \\frac{1}{f} \\qquad ; \\qquad a_{\\text{ht}} = \\frac{v^2}{r} = \\omega^2 r$$
$$F_{\\text{ht}} = m a_{\\text{ht}} = \\frac{mv^2}{r} = m\\omega^2 r$$""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Vật lý 10)",
                "prompt_markdown": "Một ô tô khối lượng $1200\\text{ kg}$ chạy qua khúc cua phẳng bán kính $R = 50\\text{ m}$ với tốc độ $10\\text{ m/s}$. Tính độ lớn lực ma sát nghỉ đóng vai trò lực hướng tâm.",
                "hint_markdown": "Áp dụng $F_{\\text{ht}} = \\frac{mv^2}{R}$.",
                "solution_markdown": "$F_{\\text{ht}} = \\frac{1200 \\cdot 10^2}{50} = 2400\\text{ N}$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Trong chuyển động tròn đều, vectơ vận tốc luôn có hướng:",
                "options": ["Hướng vào tâm quỹ đạo", "Hướng ra xa tâm", "Tiếp tuyến với đường tròn quỹ đạo", "Trùng với gia tốc hướng tâm"],
                "correct_index": 2,
                "explanation_markdown": "Vectơ vận tốc luôn tiếp tuyến với quỹ đạo, vuông góc với vectơ gia tốc hướng tâm.",
            }
        ],
    },
    {
        "id": "phys-10-cd-1",
        "subject_id": "physics",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chủ đề 1: Mô tả chuyển động",
        "title": "Tốc độ, Vận tốc & Chuyển động ném xiên (Lab 2D)",
        "summary": "Thực hành đo tầm xa, độ cao cực đại và phân tích lực cản không khí bằng Lab 2D.",
        "sim_type": "projectile_drag",
        "sim_config": {"v0": 30, "angle": 35, "h0": 5, "planet": "earth", "airDrag": True},
        "sort_order": 10,
        "theory_markdown": """### I. Mục tiêu bài học
- Phân biệt tốc độ và vận tốc, vận dụng quy tắc cộng vận tốc $\\vec{v}_{13} = \\vec{v}_{12} + \\vec{v}_{23}$.
- Quan sát và giải thích sự bất đối xứng của quỹ đạo ném xiên khi có lực cản không khí trên Lab 2D.

### II. Công thức Cộng vận tốc
$$\\vec{v}_{13} = \\vec{v}_{12} + \\vec{v}_{23}$$
- Cùng chiều: $v = v_1 + v_2$; ngược chiều: $v = |v_1 - v_2|$; vuông góc: $v = \\sqrt{v_1^2 + v_2^2}$.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Vật lý 10)",
                "prompt_markdown": "Thử trên Lab: Đặt $v_0 = 30\\text{ m/s}$, góc $35^\\circ$, $h_0 = 5\\text{ m}$ trên Trái Đất. So sánh tầm xa khi tắt và bật lực cản không khí.",
                "hint_markdown": "Nạp thông số vào Lab, quan sát đường nét đứt (không lực cản) và đường nét liền màu cam (có lực cản).",
                "solution_markdown": "Khi bật lực cản không khí, tầm xa và độ cao cực đại đều giảm rõ rệt, nhánh rơi dốc hơn nhánh lên.",
                "lab_params": {"v0": 30, "angle": 35, "h0": 5, "planet": "earth", "airDrag": True},
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Một ca nô chạy xuôi dòng sông với vận tốc riêng $12\\text{ km/h}$, nước chảy $3\\text{ km/h}$. Vận tốc ca nô so với bờ là:",
                "options": ["$9\\text{ km/h}$", "$12\\text{ km/h}$", "$15\\text{ km/h}$", "$36\\text{ km/h}$"],
                "correct_index": 2,
                "explanation_markdown": "Xuôi dòng nên vận tốc tổng hợp là $12 + 3 = 15\\text{ km/h}$.",
            }
        ],
    },
    {
        "id": "phys-10-cd-2",
        "subject_id": "physics",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chủ đề 2: Lực và Chuyển động",
        "title": "Tổng hợp, phân tích lực & Quy tắc Moment lực",
        "summary": "Điều kiện cân bằng vật rắn chịu tác dụng 2, 3 lực không song song và quy tắc moment M = Fd.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 11,
        "theory_markdown": """### I. Mục tiêu bài học
- Biết tổng hợp hai lực đồng quy theo quy tắc hình bình hành: $F^2 = F_1^2 + F_2^2 + 2F_1 F_2\\cos\\alpha$.
- Vận dụng quy tắc moment lực giải bài toán đòn bẩy và vật rắn có trục quay cố định.

### II. Quy tắc Moment lực
- **Moment lực:** $M = F \\cdot d$ (đơn vị $\\text{N}\\cdot\\text{m}$), với $d$ là **cánh tay đòn** (khoảng cách từ trục quay đến giá của lực).
- **Điều kiện cân bằng:** Tổng các moment lực làm vật quay cùng chiều kim đồng hồ bằng tổng các moment lực làm vật quay ngược chiều kim đồng hồ: $\\sum M_{\\text{cùng}} = \\sum M_{\\text{ngược}}$.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Vật lý 10)",
                "prompt_markdown": "Thanh nhẹ dài $1{,}2\\text{ m}$ có trục quay ở $O$ cách đầu $A$ một đoạn $0{,}4\\text{ m}$. Treo vật $30\\text{ N}$ tại $A$. Cần tác dụng lực bao nhiêu tại đầu $B$ (vuông góc thanh) để thanh cân bằng nằm ngang?",
                "hint_markdown": "Cánh tay đòn $d_A = 0{,}4\\text{ m}$, $d_B = 1{,}2 - 0{,}4 = 0{,}8\\text{ m}$.",
                "solution_markdown": "$F_A d_A = F_B d_B \\implies 30 \\cdot 0{,}4 = F_B \\cdot 0{,}8 \\implies F_B = 15\\text{ N}$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Cánh tay đòn của lực là:",
                "options": ["Khoảng cách từ trục quay đến điểm đặt của lực", "Khoảng cách từ trục quay đến giá của lực", "Chiều dài thanh đòn bẩy", "Độ lớn của lực tác dụng"],
                "correct_index": 1,
                "explanation_markdown": "Theo định nghĩa, cánh tay đòn là đoạn vuông góc hạ từ trục quay tới giá của lực.",
            }
        ],
    },
    {
        "id": "phys-10-cd-3",
        "subject_id": "physics",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chủ đề 3: Năng lượng",
        "title": "Công cơ học, Công suất & Hiệu suất",
        "summary": "Tính công cơ học, công suất tức thời P = Fv và hiệu suất chuyển hóa năng lượng H.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 12,
        "theory_markdown": """### I. Mục tiêu bài học (Chuẩn giảng dạy)
- Nắm vững định nghĩa, đơn vị và các trường hợp âm/dương/triệt tiêu của **công cơ học** ($A = Fs\\cos\\alpha$).
- Phân biệt công suất trung bình và **công suất tức thời** ($\\mathcal{P} = Fv$), đổi thành thạo đơn vị kW, HP.
- Vận dụng công thức **hiệu suất $H$** để đánh giá tổn hao năng lượng trong máy cơ và động cơ nhiệt.

### II. Nội dung Lý thuyết trọng tâm

#### 1. Công cơ học
$$A = F \\cdot s \\cdot \\cos\\alpha$$
| Góc $\\alpha = (\\vec{F}, \\vec{s})$ | Giá trị $\\cos\\alpha$ | Tính chất công | Ý nghĩa vật lí |
|---|---|---|---|
| $0^\\circ \\le \\alpha < 90^\\circ$ | $\\cos\\alpha > 0$ | **Công phát động** ($A > 0$) | Lực hỗ trợ chuyển động (VD: lực kéo) |
| $\\alpha = 90^\\circ$ | $\\cos\\alpha = 0$ | **Công bằng $0$** | Lực vuông góc phương dịch chuyển (VD: phản lực, trọng lực trên đường ngang) |
| $90^\\circ < \\alpha \\le 180^\\circ$ | $\\cos\\alpha < 0$ | **Công cản** ($A < 0$) | Lực cản trở chuyển động (VD: lực ma sát) |

#### 2. Công suất & Hiệu suất
- **Công suất (tốc độ sinh công):** $\\mathcal{P} = \\frac{A}{t} = F \\cdot v \\cdot \\cos\\alpha$ (đơn vị: Watt, $\\text{W} = \\text{J/s}$; $1\\text{ HP} \\approx 736\\text{ W}$).
- **Hiệu suất:**
$$H = \\frac{A_{\\text{có ích}}}{A_{\\text{toàn phần}}} \\cdot 100\\% = \\frac{\\mathcal{P}_{\\text{có ích}}}{\\mathcal{P}_{\\text{toàn phần}}} \\cdot 100\\% \\quad (< 100\\%)$$

### III. Ví dụ minh họa & Lưu ý sư phạm
**Ví dụ:** Một ô tô chuyển động đều trên đường nằm ngang với tốc độ $v = 72\\text{ km/h} = 20\\text{ m/s}$ dưới lực kéo của động cơ $F = 1500\\text{ N}$. Tính công suất động cơ ô tô.
*Giải:*
$$\\mathcal{P} = F \\cdot v = 1500 \\cdot 20 = 30\\,000\\text{ W} = 30\\text{ kW}$$""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Vật lý 10)",
                "prompt_markdown": "Một cần cẩu nâng đều kiện hàng $500\\text{ kg}$ lên cao $12\\text{ m}$ trong $10\\text{ s}$ ($g = 10\\text{ m/s}^2$). Tính công suất có ích của cần cẩu.",
                "hint_markdown": "$A = mgh$, sau đó $\\mathcal{P} = A / t$.",
                "solution_markdown": "$A = 500 \\cdot 10 \\cdot 12 = 60\\,000\\text{ J}$. Công suất $\\mathcal{P} = \\frac{60000}{10} = 6000\\text{ W} = 6\\text{ kW}$.",
            },
            {
                "source_label": "Cơ bản · Bài 2 (Vật lý 10)",
                "prompt_markdown": "Một máy bơm nước có công suất tiêu thụ điện $2\\text{ kW}$, hiệu suất $80\\%$. Tính công có ích máy bơm thực hiện được trong $5\\text{ phút}$.",
                "hint_markdown": "$\\mathcal{P}_{\\text{có ích}} = H \\cdot \\mathcal{P}_{\\text{tp}}$, sau đó $A = \\mathcal{P}_{\\text{có ích}} \\cdot t$.",
                "solution_markdown": "$\\mathcal{P}_{\\text{có ích}} = 0{,}8 \\cdot 2000 = 1600\\text{ W} \\implies A = 1600 \\cdot 300 = 480\\,000\\text{ J} = 480\\text{ kJ}$.",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Lực vuông góc với phương chuyển động của vật thực hiện công bằng:",
                "options": ["$F \\cdot s$", "$-F \\cdot s$", "$0$", "$F / s$"],
                "correct_index": 2,
                "explanation_markdown": "Vì $\\cos 90^\\circ = 0$ nên $A = Fs\\cos 90^\\circ = 0$.",
            },
            {
                "prompt_markdown": "Đơn vị nào sau đây **không phải** là đơn vị của công suất?",
                "options": ["Watt (W)", "J/s", "kWh", "Mã lực (HP)"],
                "correct_index": 2,
                "explanation_markdown": "kWh là đơn vị của công / điện năng ($1\\text{ kWh} = 3{,}6\\cdot 10^6\\text{ J}$), không phải công suất.",
            },
        ],
    },
    {
        "id": "phys-10-cd-4",
        "subject_id": "physics",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chủ đề 4: Động lượng",
        "title": "Động lượng & Định luật bảo toàn động lượng",
        "summary": "Xung lượng của lực FΔt = Δp, hệ cô lập, va chạm đàn hồi và va chạm mềm.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 13,
        "theory_markdown": """### I. Mục tiêu bài học
- Tính được động lượng $\\vec{p} = m\\vec{v}$ ($\text{kg}\\cdot\\text{m/s}$) và liên hệ xung lượng của lực $\\vec{F}\\Delta t = \\Delta\\vec{p}$.
- Giải bài toán va chạm mềm và chuyển động bằng phản lực nhờ Định luật bảo toàn động lượng.

### II. Công thức Va chạm
- **Hệ kín (cô lập):** $\\sum \\vec{p}_{\\text{trước}} = \\sum \\vec{p}_{\\text{sau}}$.
- **Va chạm mềm** (hai vật dính vào nhau sau va chạm):
  $$m_1\\vec{v}_1 + m_2\\vec{v}_2 = (m_1 + m_2)\\vec{V}$$""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Vật lý 10)",
                "prompt_markdown": "Xe lăn 1 ($m_1 = 2\\text{ kg}$) chuyển động với $v_1 = 3\\text{ m/s}$ đến va chạm mềm dính vào xe lăn 2 ($m_2 = 4\\text{ kg}$) đang đứng yên. Tính vận tốc hai xe sau va chạm.",
                "hint_markdown": "Áp dụng $m_1 v_1 = (m_1 + m_2)V$.",
                "solution_markdown": "$V = \\frac{2 \\cdot 3}{2 + 4} = 1\\text{ m/s}$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Trong va chạm mềm giữa hai vật, đại lượng nào sau đây **được bảo toàn**?",
                "options": ["Động năng", "Cơ năng", "Động lượng", "Vận tốc mỗi vật"],
                "correct_index": 2,
                "explanation_markdown": "Va chạm mềm làm tiêu hao một phần động năng thành nhiệt, chỉ có động lượng được bảo toàn.",
            }
        ],
    },

    # =========================================================================
    # VẬT LÝ LỚP 11 GDPT 2018 (TRỌN BỘ 26 BÀI HỌC CHI TIẾT + 4 PHÒNG LAB TƯƠNG TÁC)
    # =========================================================================
    *apply_phys11_enrichment(PHYS_11_KNTT_CH1_CH2 + PHYS_11_KNTT_CH3_CH4),
    # GDPT 2018 & CD Lý 11 (giữ Lab tương tác cho 4 chương trọng tâm)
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
| **Công suất điện** | $\\mathcal{P} = U I$ | $\\mathcal{P} = I^2 R = \\frac{U^2}{R}$ | Watt ($\text{W}$) |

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
| Gia tốc $a = v'$ | $-\\omega^2 x$ | **Ngược pha ($\pi$)** | $a_{\\max} = \\omega^2 A$ (tại 2 biên) |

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
- **Cường độ âm:** $I = \\frac{P}{4\\pi r^2}$ ($\text{W/m}^2$).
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
  - $S$ ($\text{m}^2$): tiết diện thẳng dây dẫn; $n$ ($\text{m}^{-3}$): mật độ hạt tải điện tự do; $v$ ($\text{m/s}$): tốc độ dịch chuyển có hướng (vận tốc trôi, rất nhỏ cỡ $\\text{mm/s}$); $|e| = 1{,}6\\cdot 10^{-19}\\text{ C}$.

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

    # =========================================================================
    # VẬT LÝ LỚP 12 (GDPT 2018, GDPT 2018, CD) — GIÁO ÁN ĐẦY ĐỦ CHUẨN GDPT 2018
    # =========================================================================
    {
        "id": "phys-12-kntt-1",
        "subject_id": "physics",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương I: Vật lí nhiệt",
        "title": "Nội năng, Định luật I NĐLH & Nhiệt dung riêng, Nhiệt chuyển thể",
        "summary": "Quy ước dấu ΔU = A + Q, nhiệt dung riêng c, nhiệt nóng chảy riêng λ và nhiệt hóa hơi riêng L.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 10,
        "theory_markdown": """### I. Mục tiêu bài học
- Hiểu định nghĩa nội năng $U$ (tổng động năng và thế năng phân tử) và hai cách làm biến đổi nội năng (thực hiện công, truyền nhiệt).
- Áp dụng thành thạo quy ước dấu của Định luật I Nhiệt động lực học và công thức tính nhiệt lượng.

### II. Bảng Công thức Vật lí nhiệt 12
| Nội dung | Công thức | Quy ước / Đơn vị |
| :--- | :--- | :--- |
| **Định luật I NĐLH** | $\\Delta U = A + Q$ | $Q>0$: nhận nhiệt; $A>0$: nhận công; $A<0$: sinh công |
| **Nhiệt lượng thu/tỏa** | $Q = m \\cdot c \\cdot \\Delta T$ | $c$: nhiệt dung riêng ($\\text{J/kg}\\cdot\\text{K}$) |
| **Nhiệt nóng chảy** | $Q = \\lambda \\cdot m$ | $\\lambda$: nhiệt nóng chảy riêng ($\\text{J/kg}$) |
| **Nhiệt hóa hơi** | $Q = L \\cdot m$ | $L$: nhiệt hóa hơi riêng ($\\text{J/kg}$) |
| **Đổi thang nhiệt Kelvin** | $T(\\text{K}) = t(^\\circ\\text{C}) + 273$ | $\\Delta T(\\text{K}) = \\Delta t(^\\circ\\text{C})$ |

### III. Lưu ý lỗi sai trên lớp
- Học sinh thường quên đổi dấu của $A$: nếu đề nói *"khí dãn nở đẩy piston thực hiện một công $50\\text{ J}$"* thì phải thế $A = -50\\text{ J}$!""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Vật lý 12)",
                "prompt_markdown": "Truyền cho khối khí trong xilanh một nhiệt lượng $200\\text{ J}$. Khí nở ra đẩy piston thực hiện một công $80\\text{ J}$. Tính độ biến thiên nội năng $\\Delta U$ của khí.",
                "hint_markdown": "Nhận nhiệt $Q = +200\\text{ J}$, thực hiện công (sinh công) $A = -80\\text{ J}$.",
                "solution_markdown": "$\\Delta U = A + Q = -80 + 200 = +120\\text{ J}$ (nội năng tăng thêm $120\\text{ J}$).",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Ở áp suất chuẩn, nhiệt độ $27^\\circ\\text{C}$ tương ứng với bao nhiêu Kelvin?",
                "options": ["$246\\text{ K}$", "$273\\text{ K}$", "$300\\text{ K}$", "$327\\text{ K}$"],
                "correct_index": 2,
                "explanation_markdown": "$T = 27 + 273 = 300\\text{ K}$.",
            }
        ],
    },
    {
        "id": "phys-12-kntt-2",
        "subject_id": "physics",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương II: Khí lí tưởng",
        "title": "Định luật Boyle, Charles & Phương trình trạng thái khí lí tưởng",
        "summary": "Quá trình đẳng nhiệt, đẳng áp, phương trình Clapeyron pV = nRT và áp suất động học phân tử.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 11,
        "theory_markdown": """### I. Mục tiêu bài học
- Nhận dạng 3 đường đẳng quá trình trên đồ thị $(p-V)$, $(V-T)$, $(p-T)$.
- Giải bài toán trạng thái khí lí tưởng (bơm bóng, ống thủy ngân, bong bóng nổi lên từ đáy hồ).

### II. Bảng Các Định luật Chất khí
| Định luật / Phương trình | Điều kiện | Công thức |
| :--- | :--- | :--- |
| **Boyle** (Đẳng nhiệt) | $T = \\text{const}$ | $p_1 V_1 = p_2 V_2$ |
| **Charles** (Đẳng áp) | $p = \\text{const}$ | $\\frac{V_1}{T_1} = \\frac{V_2}{T_2}$ |
| **Phương trình trạng thái** | $m = \\text{const}$ | $\\frac{p_1 V_1}{T_1} = \\frac{p_2 V_2}{T_2}$ |
| **Clapeyron** | Khí lí tưởng bất kì | $pV = nRT$ ($R = 8{,}31\\text{ J/mol}\\cdot\\text{K}$) |
| **Áp suất động học** | Mật độ $\\mu$, động năng $\\overline{E_đ}$ | $p = \\frac{1}{3}\\mu m \\overline{v^2} = \\frac{2}{3}\\mu \\overline{E_đ}$ ; $\\overline{E_đ} = \\frac{3}{2}kT$ |

### III. Lưu ý cực kỳ quan trọng
- **BẮT BUỘC đổi nhiệt độ sang Kelvin ($T = t + 273$)** trước khi thay vào mọi công thức chất khí!""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Vật lý 12)",
                "prompt_markdown": "Một lượng khí có thể tích $6\\text{ L}$ ở áp suất $2\\text{ atm}$ và nhiệt độ $27^\\circ\\text{C}$. Đun nóng đẳng áp đến nhiệt độ $127^\\circ\\text{C}$ thì thể tích khí bằng bao nhiêu?",
                "hint_markdown": "Đổi $T_1 = 300\\text{ K}$, $T_2 = 400\\text{ K}$. Dùng Định luật Charles.",
                "solution_markdown": "$V_2 = V_1 \\frac{T_2}{T_1} = 6 \\cdot \\frac{400}{300} = 8\\text{ L}$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Trong hệ tọa độ $(p, V)$, đường đẳng nhiệt của một lượng khí lí tưởng xác định có dạng là:",
                "options": ["Đường thẳng qua gốc tọa độ", "Đường thẳng song song trục $Op$", "Đường Hypebol", "Đường Parabol"],
                "correct_index": 2,
                "explanation_markdown": "Vì $p = \\frac{\\text{const}}{V}$ nên đồ thị $(p-V)$ là một nhánh đường hypebol.",
            }
        ],
    },
    {
        "id": "phys-12-kntt-3",
        "subject_id": "physics",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương III: Từ trường",
        "title": "Lực từ, Cảm ứng điện từ & Dòng điện xoay chiều",
        "summary": "Lực từ F = BIl sinθ, từ thông Φ = NBS cosα, suất điện động Faraday và điện xoay chiều.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 12,
        "theory_markdown": """### I. Mục tiêu bài học
- Áp dụng quy tắc bàn tay trái xác định chiều lực từ và quy tắc nắm tay phải xác định chiều cảm ứng từ $\\vec{B}$.
- Tính từ thông, suất điện động cảm ứng và các giá trị hiệu dụng của dòng điện xoay chiều.

### II. Công thức Từ trường & Dòng điện xoay chiều
- **Lực từ lên đoạn dây dẫn:** $F = B I l \\sin\\theta$ ($\\theta$ là góc giữa $\\vec{B}$ và dòng $I$).
- **Từ thông qua khung $N$ vòng:** $\\Phi = N B S \\cos\\alpha$ ($\\alpha$ là góc giữa $\\vec{B}$ và pháp tuyến $\\vec{n}$).
- **Định luật Faraday:** $e_c = -\\frac{\\Delta\\Phi}{\\Delta t}$ ; với khung quay đều tốc độ $\\omega$: $e(t) = \\omega N B S \\sin(\\omega t)$.
- **Giá trị hiệu dụng xoay chiều:** $I = \\frac{I_0}{\\sqrt{2}}$, $U = \\frac{U_0}{\\sqrt{2}}$; máy biến áp $\\frac{U_1}{U_2} = \\frac{N_1}{N_2}$.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Vật lý 12)",
                "prompt_markdown": "Một đoạn dây dẫn dài $0{,}5\\text{ m}$ mang dòng điện $4\\text{ A}$ đặt vuông góc với từ trường đều $B = 0{,}2\\text{ T}$. Tính độ lớn lực từ tác dụng lên đoạn dây.",
                "hint_markdown": "Vuông góc nên $\\sin 90^\\circ = 1$.",
                "solution_markdown": "$F = 0{,}2 \\cdot 4 \\cdot 0{,}5 \\cdot 1 = 0{,}4\\text{ N}$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Mạng điện dân dụng Việt Nam có điện áp hiệu dụng $220\\text{ V}$. Điện áp cực đại $U_0$ xấp xỉ bằng:",
                "options": ["$220\\text{ V}$", "$155{,}6\\text{ V}$", "$311\\text{ V}$", "$440\\text{ V}$"],
                "correct_index": 2,
                "explanation_markdown": "$U_0 = U\\sqrt{2} = 220\\sqrt{2} \\approx 311\\text{ V}$.",
            }
        ],
    },
    {
        "id": "phys-12-kntt-4",
        "subject_id": "physics",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương IV: Vật lí hạt nhân",
        "title": "Năng lượng liên kết hạt nhân, Phản ứng hạt nhân & Phóng xạ",
        "summary": "Độ hụt khối Δm, năng lượng liên kết riêng, định luật phóng xạ N = N₀ 2^(-t/T) và độ phóng xạ H.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 13,
        "theory_markdown": """### I. Mục tiêu bài học
- Tính được độ hụt khối, năng lượng liên kết và năng lượng liên kết riêng (đánh giá độ bền vững hạt nhân).
- Giải bài toán định luật phóng xạ và năng lượng tỏa/thu trong phản ứng phân hạch, nhiệt hạch.

### II. Bảng Công thức Vật lí Hạt nhân
- **Độ hụt khối hạt nhân ${}_Z^A X$:** $\\Delta m = Z m_p + (A - Z)m_n - m_X$.
- **Năng lượng liên kết:** $W_{\\text{lk}} = \\Delta m \\cdot c^2$ ($1\\text{ amu}\\cdot c^2 \\approx 931{,}5\\text{ MeV}$).
- **Năng lượng liên kết riêng:** $\\varepsilon = \\frac{W_{\\text{lk}}}{A}$ (càng lớn hạt nhân càng bền vững).
- **Định luật phóng xạ:** $N(t) = N_0 \\cdot 2^{-t/T} = N_0 e^{-\\lambda t}$ ; độ phóng xạ $H = \\lambda N$ với $\\lambda = \\frac{\\ln 2}{T}$.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Vật lý 12)",
                "prompt_markdown": "Một mẫu chất phóng xạ có chu kì bán rã $T = 8$ ngày. Sau $24$ ngày, tỉ lệ phần trăm số hạt nhân **đã bị phân rã** là bao nhiêu?",
                "hint_markdown": "Tính $N/N_0 = 2^{-24/8} = 2^{-3} = \\frac{1}{8}$. Số hạt đã phân rã là $\\Delta N = N_0 - N$.",
                "solution_markdown": "Số hạt còn lại chiếm $\\frac{1}{8} = 12{,}5\\%$. Vậy số hạt nhân đã bị phân rã chiếm $100\\% - 12{,}5\\% = 87{,}5\\%$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Phản ứng hạt nhân nào sau đây là phản ứng **nhiệt hạch**?",
                "options": ["${}_1^2\\text{H} + {}_1^3\\text{H} \\to {}_2^4\\text{He} + {}_0^1\\text{n}$", "${}_{92}^{235}\\text{U} + {}_0^1\\text{n} \\to \\dots$", "${}_{88}^{226}\\text{Ra} \\to {}_{86}^{222}\\text{Rn} + {}_2^4\\text{He}$", "${}_6^{14}\\text{C} \\to {}_7^{14}\\text{N} + e^-$"],
                "correct_index": 0,
                "explanation_markdown": "Phản ứng nhiệt hạch là sự tổng hợp các hạt nhân rất nhẹ (như Deuterium và Tritium) thành hạt nhân nặng hơn.",
            }
        ],
    },
    # GDPT 2018 & CD Lý 12 (Tóm tắt chuẩn cho các đầu mục từng bộ sách)
    {
        "id": "phys-12-ctst-1",
        "subject_id": "physics",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương 1: Vật lí nhiệt",
        "title": "Mô hình động học phân tử & Định luật I Nhiệt động lực học",
        "summary": "Chuyển động nhiệt phân tử, sự chuyển thể và cân bằng nhiệt $Q_{\\text{tỏa}} = Q_{\\text{thu}}$.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 10,
        "theory_markdown": """### I. Mục tiêu bài học (Chuẩn giảng dạy)
- Giải thích được tính chất nhiệt dựa trên **mô hình động học phân tử** và cấu trúc các thể rắn, lỏng, khí.
- Nắm chắc **Định luật I Nhiệt động lực học** ($\\Delta U = A + Q$) cùng quy ước dấu chuẩn GDPT 2018 CTST.
- Giải thành thạo phương trình **cân bằng nhiệt** có kèm sự chuyển thể (nóng chảy / hóa hơi).

### II. Nội dung Lý thuyết trọng tâm

#### 1. Mô hình động học phân tử & Sự chuyển thể
- Các chất cấu tạo từ hạt riêng biệt (phân tử/nguyên tử) chuyển động nhiệt hỗn loạn không ngừng; giữa chúng có lực hút và lực đẩy.
- Nhiệt độ càng cao, tốc độ chuyển động nhiệt trung bình của các phân tử càng lớn.
- Trong quá trình **chuyển thể** (nóng chảy, đông đặc, sôi) của chất tinh khiết ở áp suất không đổi, **nhiệt độ giữ nguyên**: nhiệt lượng cung cấp dùng để phá vỡ liên kết phân tử.

#### 2. Định luật I Nhiệt động lực học & Quy ước dấu
$$\\Delta U = A + Q$$
| Đại lượng | Dấu dương ($> 0$) | Dấu âm ($< 0$) |
|---|---|---|
| Nhiệt lượng $Q$ | Hệ **nhận nhiệt** | Hệ **tỏa nhiệt** |
| Công $A$ | Hệ **nhận công** (bị nén) | Hệ **thực hiện công** (dãn nở) |
| Nội năng $\\Delta U$ | Nội năng **tăng** | Nội năng **giảm** |

#### 3. Cân bằng nhiệt
$$\\sum Q_{\\text{tỏa}} = \\sum Q_{\\text{thu}}, \\quad Q = m c \\Delta t$$
- Nhiệt nóng chảy: $Q = \\lambda m$; Nhiệt hóa hơi: $Q = L m$.

### III. Ví dụ minh họa & Lưu ý sư phạm
**Ví dụ:** Nén một khối khí trong xilanh bằng công $A = 120\\text{ J}$, đồng thời khí truyền ra môi trường nhiệt lượng $30\\text{ J}$. Tính độ biến thiên nội năng của khối khí.
*Giải:*
Khí nhận công $\\implies A = +120\\text{ J}$; truyền nhiệt ra ngoài $\\implies Q = -30\\text{ J}$.
$$\\Delta U = A + Q = 120 + (-30) = +90\\text{ J} \\text{ (nội năng tăng } 90\\text{ J)}$$
> 💡 **Lưu ý giảng dạy:** Lỗi sai phổ biến nhất của học sinh là quên dấu âm của $Q$ khi hệ tỏa nhiệt hoặc quên dấu âm của $A$ khi khí dãn nở sinh công.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Vật lý 12)",
                "prompt_markdown": "Tính nhiệt lượng cần thiết để đun nóng $2\\text{ kg}$ nước ($c = 4200\\text{ J/kg}\\cdot\\text{K}$) từ $20^\\circ\\text{C}$ lên $100^\\circ\\text{C}$.",
                "hint_markdown": "$Q = m c \\Delta t$.",
                "solution_markdown": "$Q = 2 \\cdot 4200 \\cdot (100 - 20) = 672\\,000\\text{ J} = 672\\text{ kJ}$.",
            },
            {
                "source_label": "Cơ bản · Bài 2 (Vật lý 12)",
                "prompt_markdown": "Truyền nhiệt lượng $200\\text{ J}$ cho một lượng khí trong xilanh, khí nở ra đẩy piston lên thực hiện một công $140\\text{ J}$. Tính độ biến thiên nội năng $\\Delta U$.",
                "hint_markdown": "Khí nhận nhiệt $Q = +200\\text{ J}$, sinh công nên $A = -140\\text{ J}$.",
                "solution_markdown": "$\\Delta U = A + Q = -140 + 200 = +60\\text{ J}$ (nội năng tăng $60\\text{ J}$).",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Trong quá trình nước đang sôi ở áp suất chuẩn $1\\text{ atm}$, nhiệt độ của nước:",
                "options": ["Tăng liên tục", "Giảm dần", "Giữ nguyên ở $100^\\circ\\text{C}$", "Tăng rồi giảm"],
                "correct_index": 2,
                "explanation_markdown": "Trong suốt quá trình chuyển thể (nóng chảy hoặc sôi), nhiệt độ của chất tinh khiết không đổi.",
            },
            {
                "prompt_markdown": "Trong công thức $\\Delta U = A + Q$, nếu hệ khí **nhận công** và **tỏa nhiệt** thì dấu của $A$ và $Q$ lần lượt là:",
                "options": ["$A > 0, Q > 0$", "$A > 0, Q < 0$", "$A < 0, Q > 0$", "$A < 0, Q < 0$"],
                "correct_index": 1,
                "explanation_markdown": "Nhận công thì $A > 0$, tỏa nhiệt ra môi trường thì $Q < 0$.",
            },
        ],
    },
    {
        "id": "phys-12-ctst-2",
        "subject_id": "physics",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương 2: Khí lí tưởng",
        "title": "Áp suất chất khí theo mô hình động học phân tử",
        "summary": "Thuyết động học phân tử chất khí, phương trình khí lí tưởng và tốc độ căn quân phương.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 11,
        "theory_markdown": """### I. Mục tiêu bài học (Chuẩn giảng dạy)
- Trình bày được các giả thuyết cơ bản của **mô hình khí lí tưởng**.
- Thiết lập và vận dụng công thức **áp suất chất khí theo mô hình động học phân tử** và **động năng tịnh tiến trung bình**.
- Áp dụng phương trình Clapeyron $pV = nRT$ và tính tốc độ căn quân phương $v_{\\text{rms}}$.

### II. Nội dung Lý thuyết trọng tâm

#### 1. Áp suất chất khí theo Thuyết động học phân tử
$$p = \\frac{1}{3} \\mu m \\overline{v^2} = \\frac{2}{3} \\mu \\overline{E_{\\text{đ}}}$$
- $\\mu = \\frac{N}{V}$: mật độ phân tử khí ($\\text{phân tử/m}^3$).
- $m$: khối lượng của 1 phân tử khí ($\text{kg}$); $\\overline{v^2}$: trung bình bình phương tốc độ chuyển động nhiệt.

#### 2. Động năng tịnh tiến trung bình & Nhiệt độ tuyệt đối
$$\\overline{E_{\\text{đ}}} = \\frac{1}{2} m \\overline{v^2} = \\frac{3}{2} k T$$
- Hằng số Boltzmann: $k = \\frac{R}{N_A} \\approx 1{,}38 \\cdot 10^{-23}\\text{ J/K}$.
- Tốc độ căn quân phương:
$$v_{\\text{rms}} = \\sqrt{\\overline{v^2}} = \\sqrt{\\frac{3kT}{m}} = \\sqrt{\\frac{3RT}{M}}$$

#### 3. Phương trình trạng thái khí lí tưởng (Clapeyron)
$$p V = n R T = \\frac{m}{M} R T \\quad (R = 8{,}31\\text{ J/mol}\\cdot\\text{K})$$

### III. Ví dụ minh họa & Lưu ý sư phạm
**Ví dụ:** Tính động năng tịnh tiến trung bình và tốc độ căn quân phương của phân tử khí Oxygen ($M = 32\\text{ g/mol} = 0{,}032\\text{ kg/mol}$) ở nhiệt độ $27^\\circ\\text{C}$ ($T = 300\\text{ K}$).
*Giải:*
$$\\overline{E_{\\text{đ}}} = \\frac{3}{2} k T = \\frac{3}{2} \\cdot 1{,}38\\cdot 10^{-23} \\cdot 300 = 6{,}21\\cdot 10^{-21}\\text{ J}$$
$$v_{\\text{rms}} = \\sqrt{\\frac{3RT}{M}} = \\sqrt{\\frac{3 \\cdot 8{,}31 \\cdot 300}{0{,}032}} \\approx 483{,}4\\text{ m/s}$$
> 💡 **Lưu ý giảng dạy:** Khi dùng $v_{\\text{rms}} = \\sqrt{\\frac{3RT}{M}}$, bắt buộc đổi khối lượng mol $M$ sang đơn vị **kg/mol** (ví dụ $\\text{O}_2$ là $0{,}032\\text{ kg/mol}$, không phải $32$).""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Vật lý 12)",
                "prompt_markdown": "Nếu nhiệt độ tuyệt đối $T$ của một khối khí lí tưởng tăng gấp 4 lần thì tốc độ căn quân phương $v_{\\text{rms}} = \\sqrt{\\overline{v^2}}$ của phân tử tăng bao nhiêu lần?",
                "hint_markdown": "$\\frac{1}{2}m\\overline{v^2} = \\frac{3}{2}kT \\implies v_{\\text{rms}} \\propto \\sqrt{T}$.",
                "solution_markdown": "Vì $v_{\\text{rms}} \\propto \\sqrt{T}$ nên khi $T$ tăng 4 lần, $v_{\\text{rms}}$ tăng $2$ lần.",
            },
            {
                "source_label": "Cơ bản · Bài 2 (Vật lý 12)",
                "prompt_markdown": "Tính mật độ phân tử của một khối khí lí tưởng ở áp suất $10^5\\text{ Pa}$ và nhiệt độ $27^\\circ\\text{C}$.",
                "hint_markdown": "Từ $p = \\mu k T \\implies \\mu = \\frac{p}{kT}$.",
                "solution_markdown": "$\\mu = \\frac{10^5}{1{,}38\\cdot 10^{-23} \\cdot 300} \\approx 2{,}42\\cdot 10^{25}\\text{ phân tử/m}^3$.",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Động năng tịnh tiến trung bình của phân tử khí lí tưởng tỉ lệ thuận với:",
                "options": ["Thể tích $V$", "Áp suất $p$", "Nhiệt độ tuyệt đối $T$", "Khối lượng phân tử $m$"],
                "correct_index": 2,
                "explanation_markdown": "$\\overline{E_đ} = \\frac{3}{2}kT$ chỉ phụ thuộc vào $T$.",
            },
            {
                "prompt_markdown": "Trong cùng một bình chứa hỗn hợp khí lí tưởng gồm $\\text{H}_2$ ($M=2$) và $\\text{O}_2$ ($M=32$) ở trạng thái cân bằng nhiệt, đại lượng nào của hai loại phân tử **bằng nhau**?",
                "options": ["Tốc độ căn quân phương", "Động năng tịnh tiến trung bình", "Áp suất riêng phần", "Động lượng trung bình"],
                "correct_index": 1,
                "explanation_markdown": "Ở cùng nhiệt độ $T$, $\\overline{E_{\\text{đ}}} = \\frac{3}{2}kT$ giống nhau cho mọi phân tử khí lí tưởng.",
            },
        ],
    },
    {
        "id": "phys-12-ctst-3",
        "subject_id": "physics",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương 3: Từ trường",
        "title": "Cảm ứng điện từ, Máy phát điện & Sóng điện từ",
        "summary": "Hiện tượng cảm ứng điện từ, máy phát điện xoay chiều, truyền tải điện năng và sóng điện từ.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 12,
        "theory_markdown": """### I. Mục tiêu bài học (Chuẩn giảng dạy)
- Nắm chắc hiện tượng **cảm ứng điện từ**, công thức từ thông $\\Phi$, suất điện động cảm ứng $e_c$ và **định luật Lenz**.
- Giải thích được nguyên tắc tạo dòng điện xoay chiều trong **máy phát điện** ($e = E_0\\sin\\omega t$) và nguyên tắc hoạt động **máy biến áp**.
- Trình bày các tính chất cơ bản của **sóng điện từ** và thang sóng điện từ.

### II. Nội dung Lý thuyết trọng tâm

#### 1. Từ thông & Định luật Lenz
- **Từ thông:** $\\Phi = N B S \\cos\\alpha$ (đơn vị: $\\text{Wb}$).
- **Suất điện động cảm ứng:** $e_c = -\\frac{\\Delta\\Phi}{\\Delta t}$.
- **Định luật Lenz:** Dòng điện cảm ứng có chiều sao cho từ trường do nó sinh ra **chống lại** sự biến thiên từ thông ban đầu.

#### 2. Dòng điện xoay chiều & Máy biến áp
- Khi khung dây quay đều với tốc độ góc $\\omega$: $e = \\omega N B S \\sin(\\omega t + \\varphi_0)$ với $E_0 = \\omega N B S$, giá trị hiệu dụng $E = \\frac{E_0}{\\sqrt{2}}$.
- **Máy biến áp lý tưởng:** $\\frac{U_1}{U_2} = \\frac{N_1}{N_2} = \\frac{I_2}{I_1}$ (chỉ hoạt động với dòng điện xoay chiều, không dùng cho dòng 1 chiều không đổi!).

#### 3. Sóng điện từ
- Là điện từ trường lan truyền trong không gian dưới dạng **sóng ngang** ($\vec{E} \\perp \\vec{B} \\perp \\vec{v}$).
- Tại mỗi điểm, $\\vec{E}$ và $\\vec{B}$ luôn dao động **cùng pha** theo thời gian.
- Truyền được trong **chân không** với tốc độ ánh sáng $c = 3\\cdot 10^8\\text{ m/s}$ ($\\lambda = \\frac{c}{f}$).

### III. Ví dụ minh họa & Lưu ý sư phạm
**Ví dụ:** Một đài phát thanh phát sóng điện từ có tần số $f = 100\\text{ MHz}$ ($10^8\\text{ Hz}$). Tính bước sóng của sóng này trong không khí/chân không.
*Giải:*
$$\\lambda = \\frac{c}{f} = \\frac{3\\cdot 10^8}{10^8} = 3\\text{ m}$$
> 💡 **Lưu ý giảng dạy:** Học sinh thường nhầm lẫn giữa sóng điện từ ($\vec{E}$ và $\vec{B}$ **cùng pha** nhưng **vuông phương**) với mối quan hệ lệch pha trong mạch dao động LC.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Vật lý 12)",
                "prompt_markdown": "Một máy biến áp lí tưởng có $N_1 = 1000$ vòng, $N_2 = 200$ vòng. Đặt điện áp hiệu dụng $U_1 = 220\\text{ V}$ vào cuộn sơ cấp. Tính điện áp $U_2$ ở cuộn thứ cấp.",
                "hint_markdown": "$\\frac{U_2}{U_1} = \\frac{N_2}{N_1}$.",
                "solution_markdown": "$U_2 = 220 \\cdot \\frac{200}{1000} = 44\\text{ V}$.",
            },
            {
                "source_label": "Cơ bản · Bài 2 (Vật lý 12)",
                "prompt_markdown": "Một khung dây gồm $50$ vòng diện tích $100\\text{ cm}^2$ quay đều với tốc độ $50\\text{ vòng/s}$ trong từ trường đều $B = 0{,}2\\text{ T}$ (trục quay vuông góc $\\vec{B}$). Tính suất điện động cực đại $E_0$.",
                "hint_markdown": "$\\omega = 2\\pi f = 100\\pi\\text{ rad/s}$, $E_0 = \\omega N B S$.",
                "solution_markdown": "$E_0 = 100\\pi \\cdot 50 \\cdot 0{,}2 \\cdot 0{,}01 = 10\\pi \\approx 31{,}4\\text{ V}$.",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Trong sóng điện từ, dao động của điện trường $\\vec{E}$ và từ trường $\\vec{B}$ tại một điểm luôn:",
                "options": ["Ngược pha nhau", "Vuông pha nhau", "Cùng pha nhau", "Lệch pha $60^\\circ$"],
                "correct_index": 2,
                "explanation_markdown": "Tại mọi điểm trên phương truyền sóng điện từ, $\\vec{E}$ và $\\vec{B}$ luôn dao động cùng pha và có phương vuông góc nhau.",
            },
            {
                "prompt_markdown": "Sóng điện từ nào sau đây được dùng trong y tế để chụp X-quang xương?",
                "options": ["Sóng vô tuyến", "Tia hồng ngoại", "Tia X (tia Röntgen)", "Ánh sáng nhìn thấy"],
                "correct_index": 2,
                "explanation_markdown": "Tia X có bước sóng rất ngắn ($10^{-11} \\div 10^{-8}\\text{ m}$), khả năng đâm xuyên mạnh qua mô mềm nhưng bị xương cản lại.",
            },
        ],
    },
    {
        "id": "phys-12-ctst-4",
        "subject_id": "physics",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương 4: Vật lí hạt nhân",
        "title": "Cấu trúc hạt nhân, Phóng xạ & An toàn bức xạ",
        "summary": "Ba tia phóng xạ α, β, γ, khả năng đâm xuyên và quy tắc an toàn bức xạ ion hóa.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 13,
        "theory_markdown": """### I. Mục tiêu bài học (Chuẩn giảng dạy)
- Nắm vững bản chất hiện tượng **phóng xạ** (tự phát, ngẫu nhiên, không phụ thuộc ngoại cảnh).
- Phân biệt rõ **3 loại tia phóng xạ ($\\alpha, \\beta, \\gamma$)** về bản chất, điện tích, độ lệch trong điện/từ trường và khả năng đâm xuyên.
- Thực hiện đúng 3 nguyên tắc vàng về **an toàn bức xạ**.

### II. Nội dung Lý thuyết trọng tâm

#### 1. So sánh 3 tia phóng xạ
| Tia phóng xạ | Bản chất | Điện tích | Độ lệch trong điện/từ trường | Khả năng đâm xuyên |
|---|---|---|---|---|
| **Tia $\\alpha$** | Hạt nhân ${}_2^4\\text{He}$ | $+2e$ | Lệch về bản âm | Yếu (chặn bởi tờ giấy hoặc vài cm không khí) |
| **Tia $\\beta^-$ / $\\beta^+$** | Electron / Positron | $-e$ / $+e$ | Lệch mạnh (khối lượng rất nhỏ) | Trung bình (chặn bởi tấm nhôm vài mm) |
| **Tia $\\gamma$** | Sóng điện từ $\\lambda$ cực ngắn | $0$ | **Không bị lệch** | Rất mạnh (cần chì hoặc bê tông dày) |

#### 2. Phương trình phóng xạ & Định luật phóng xạ
- Phóng xạ $\\alpha$: ${}_Z^A X \\to {}_{Z-2}^{A-4} Y + {}_2^4\\text{He}$.
- Phóng xạ $\\beta^-$: ${}_Z^A X \\to {}_{Z+1}^A Y + {}_{-1}^0 e + \\tilde{\\nu}_e$.
- Số hạt nhân còn lại sau thời gian $t$: $N(t) = N_0 2^{-t/T}$; số hạt đã phân rã: $\\Delta N = N_0(1 - 2^{-t/T})$.

#### 3. 3 Nguyên tắc An toàn bức xạ
1. **Thời gian:** Giảm tối đa thời gian tiếp xúc nguồn phóng xạ.
2. **Khoảng cách:** Đứng càng xa nguồn phóng xạ càng tốt ($I \\propto 1/r^2$).
3. **Che chắn:** Sử dụng tấm chắn bằng chì, bê tông dày và mặc đồ bảo hộ chuyên dụng.

### III. Ví dụ minh họa & Lưu ý sư phạm
**Ví dụ:** Chất phóng xạ ${}^{210}_{84}\\text{Po}$ có chu kì bán rã $T = 138$ ngày, ban đầu có $m_0 = 40\\text{ g}$. Sau $276$ ngày, tính khối lượng ${}^{210}_{84}\\text{Po}$ còn lại và khối lượng đã phân rã.
*Giải:*
$t = 276 = 2T \\implies m = m_0 \\cdot 2^{-2} = 40 \\cdot \\frac{1}{4} = 10\\text{ g}$.
Khối lượng đã phân rã: $\\Delta m = 40 - 10 = 30\\text{ g}$.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Vật lý 12)",
                "prompt_markdown": "Hạt nhân ${}_{88}^{226}\\text{Ra}$ phóng xạ $\\alpha$ biến đổi thành hạt nhân X. Xác định số khối $A$ và điện tích $Z$ của X.",
                "hint_markdown": "Bảo toàn số khối và bảo toàn điện tích: $226 = 4 + A$; $88 = 2 + Z$.",
                "solution_markdown": "$A = 222, Z = 86$, đó là hạt nhân Radon ${}_{86}^{222}\\text{Rn}$.",
            },
            {
                "source_label": "Cơ bản · Bài 2 (Vật lý 12)",
                "prompt_markdown": "Hạt nhân ${}_{11}^{24}\\text{Na}$ phóng xạ $\\beta^-$ với chu kì bán rã $15$ giờ. Viết phương trình phóng xạ và tính phần trăm hạt nhân còn lại sau $45$ giờ.",
                "hint_markdown": "$t = 45 = 3T \\implies \\frac{N}{N_0} = 2^{-3}$.",
                "solution_markdown": "${}_{11}^{24}\\text{Na} \\to {}_{12}^{24}\\text{Mg} + {}_{-1}^0 e + \\tilde{\\nu}_e$; còn lại $2^{-3} = 12{,}5\\%$.",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Tia phóng xạ nào **không bị lệch** khi đi qua điện trường hoặc từ trường?",
                "options": ["Tia $\\alpha$", "Tia $\\beta^-$", "Tia $\\beta^+$", "Tia $\\gamma$"],
                "correct_index": 3,
                "explanation_markdown": "Tia $\\gamma$ là sóng điện từ không mang điện tích nên không chịu tác dụng của lực điện và lực từ.",
            },
            {
                "prompt_markdown": "Khi phóng xạ $\\beta^-$, hạt nhân con so với hạt nhân mẹ có số proton $Z$ thay đổi như thế nào?",
                "options": ["Giảm 2", "Giảm 1", "Không đổi", "Tăng 1"],
                "correct_index": 3,
                "explanation_markdown": "Một neutron phân rã thành proton + electron nên $Z_{\\text{con}} = Z_{\\text{mẹ}} + 1$, số khối $A$ giữ nguyên.",
            },
        ],
    },
    {
        "id": "phys-12-cd-1",
        "subject_id": "physics",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chủ đề 1: Vật lí nhiệt",
        "title": "Nhiệt độ, Thang đo Kelvin & Định luật I NĐLH",
        "summary": "Thang đo Celsius, thang đo Kelvin (không độ tuyệt đối 0 K) và phương trình cân bằng nhiệt.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 10,
        "theory_markdown": """### I. Mục tiêu bài học (Chuẩn giảng dạy)
- Giải thích được khái niệm **nhiệt độ** (chiều truyền nhiệt năng từ vật nóng sang vật lạnh) và trạng thái **cân bằng nhiệt**.
- Chuyển đổi thành thạo giữa **thang nhiệt độ Celsius ($^\\circ\\text{C}$)** và **thang nhiệt độ tuyệt đối Kelvin ($\\text{K}$)**.
- Áp dụng **Định luật I Nhiệt động lực học** và phương trình cân bằng nhiệt để giải bài tập thực tế.

### II. Nội dung Lý thuyết trọng tâm

#### 1. Thang đo nhiệt độ Celsius & Kelvin
| Đặc điểm | Thang Celsius ($t$) | Thang Kelvin ($T$) |
|---|---|---|
| Mốc dưới (nước đá đang tan ở 1 atm) | $0^\\circ\\text{C}$ | $273{,}15\\text{ K}$ ($\approx 273\\text{ K}$) |
| Mốc trên (nước sôi ở 1 atm) | $100^\\circ\\text{C}$ | $373{,}15\\text{ K}$ ($\approx 373\\text{ K}$) |
| Không độ tuyệt đối | $-273{,}15^\\circ\\text{C}$ | $0\\text{ K}$ (mọi chuyển động nhiệt dừng lại theo cổ điển) |

- Công thức quy đổi: $T(\\text{K}) = t(^\\circ\\text{C}) + 273{,}15 \\approx t + 273$.
- Độ biến thiên nhiệt độ bằng nhau trên cả hai thang: $\\Delta T(\\text{K}) = \\Delta t(^\\circ\\text{C})$.

#### 2. Định luật I Nhiệt động lực học & Cân bằng nhiệt
$$\\Delta U = A + Q, \\qquad \\sum Q_{\\text{tỏa}} = \\sum Q_{\\text{thu}}$$
- Nhiệt lượng trao đổi không đổi thể: $Q = m c \\Delta T$.

### III. Ví dụ minh họa & Lưu ý sư phạm
**Ví dụ:** Nhiệt độ phòng là $27^\\circ\\text{C}$, sau khi bật điều hòa giảm xuống $20^\\circ\\text{C}$. Đổi hai nhiệt độ trên sang thang Kelvin và tính $\\Delta T$.
*Giải:*
$T_1 = 27 + 273 = 300\\text{ K}$; $T_2 = 20 + 273 = 293\\text{ K}$.
Độ giảm nhiệt độ: $\\Delta T = 300 - 293 = 7\\text{ K}$ (bằng $\\Delta t = 7^\\circ\\text{C}$).""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Vật lý 12)",
                "prompt_markdown": "Thả miếng đồng $0{,}5\\text{ kg}$ ($c = 380\\text{ J/kg}\\cdot\\text{K}$) ở $100^\\circ\\text{C}$ vào $1\\text{ kg}$ nước ($c_n = 4200\\text{ J/kg}\\cdot\\text{K}$) ở $20^\\circ\\text{C}$. Tìm nhiệt độ cân bằng $t$.",
                "hint_markdown": "$Q_{\\text{tỏa}} = Q_{\\text{thu}} \\implies 0{,}5\\cdot 380(100 - t) = 1\\cdot 4200(t - 20)$.",
                "solution_markdown": "$190(100 - t) = 4200(t - 20) \\implies 4390t = 103000 \\implies t \\approx 23{,}46^\\circ\\text{C}$.",
            },
            {
                "source_label": "Cơ bản · Bài 2 (Vật lý 12)",
                "prompt_markdown": "Nhiệt độ trung bình trên bề mặt Mặt Trăng ban ngày khoảng $127^\\circ\\text{C}$ và ban đêm xuống tới $-173^\\circ\\text{C}$. Đổi hai mức nhiệt độ này sang thang Kelvin.",
                "hint_markdown": "Dùng $T(\\text{K}) = t(^\\circ\\text{C}) + 273$.",
                "solution_markdown": "Ban ngày: $127 + 273 = 400\\text{ K}$; ban đêm: $-173 + 273 = 100\\text{ K}$.",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Khi nhiệt độ tăng thêm $10^\\circ\\text{C}$ thì trong thang Kelvin nhiệt độ tăng thêm bao nhiêu?",
                "options": ["$283\\text{ K}$", "$10\\text{ K}$", "$263\\text{ K}$", "$100\\text{ K}$"],
                "correct_index": 1,
                "explanation_markdown": "Độ chia 1 K bằng đúng độ chia 1 °C nên độ biến thiên $\\Delta T = \\Delta t = 10\\text{ K}$.",
            },
            {
                "prompt_markdown": "Nhiệt độ $0\\text{ K}$ (không độ tuyệt đối) tương ứng với bao nhiêu độ Celsius?",
                "options": ["$0^\\circ\\text{C}$", "$-100^\\circ\\text{C}$", "$-273{,}15^\\circ\\text{C}$", "$273{,}15^\\circ\\text{C}$"],
                "correct_index": 2,
                "explanation_markdown": "$t = T - 273{,}15 = 0 - 273{,}15 = -273{,}15^\\circ\\text{C}$.",
            },
        ],
    },
    {
        "id": "phys-12-cd-2",
        "subject_id": "physics",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chủ đề 2: Khí lí tưởng",
        "title": "Định luật Boyle & Phương trình trạng thái khí lí tưởng",
        "summary": "Áp suất, thể tích, nhiệt độ tuyệt đối và bài toán biến đổi trạng thái hai giai đoạn.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 11,
        "theory_markdown": """### I. Mục tiêu bài học (Chuẩn giảng dạy)
- Nắm vững khái niệm **khí lí tưởng** và nhận dạng chính xác các đường đẳng nhiệt, đẳng tích, đẳng áp trong các hệ tọa độ $(p,V), (p,T), (V,T)$.
- Vận dụng thành thạo **Định luật Boyle**, **Định luật Charles** và **Phương trình trạng thái khí lí tưởng** cho bài toán biến đổi trạng thái.

### II. Nội dung Lý thuyết trọng tâm

#### 1. Các định luật thực nghiệm & Phương trình trạng thái
| Quá trình | Đại lượng không đổi | Hệ thức liên hệ | Dạng đồ thị |
|---|---|---|---|
| **Đẳng nhiệt (Boyle)** | $T = \\text{const}$ | $p_1 V_1 = p_2 V_2$ | Đường Hyperbol trong hệ $(p, V)$ |
| **Đẳng áp (Charles)** | $p = \\text{const}$ | $\\frac{V_1}{T_1} = \\frac{V_2}{T_2}$ | Đường thẳng kéo dài qua gốc $O$ trong hệ $(V, T)$ |
| **Đẳng tích** | $V = \\text{const}$ | $\\frac{p_1}{T_1} = \\frac{p_2}{T_2}$ | Đường thẳng kéo dài qua gốc $O$ trong hệ $(p, T)$ |

- **Phương trình trạng thái tổng quát** (cho khối lượng khí xác định):
$$\\frac{p_1 V_1}{T_1} = \\frac{p_2 V_2}{T_2}, \\qquad p V = n R T$$

### III. Ví dụ minh họa & Lưu ý sư phạm
**Ví dụ:** Một xi-lanh chứa $12\\text{ lít}$ khí ở áp suất $1\\text{ atm}$, nhiệt độ $27^\\circ\\text{C}$ ($300\\text{ K}$). Nén khí xuống còn $4\\text{ lít}$ đồng thời làm tăng nhiệt độ lên $127^\\circ\\text{C}$ ($400\\text{ K}$). Tính áp suất sau khi nén.
*Giải:*
$$p_2 = \\frac{p_1 V_1 T_2}{V_2 T_1} = \\frac{1 \\cdot 12 \\cdot 400}{4 \\cdot 300} = 4\\text{ atm}$$
> 💡 **Lưu ý giảng dạy:** Tuyệt đối **phải đổi nhiệt độ $t(^\\circ\\text{C})$ sang Kelvin $T = t + 273$** trước khi thay vào mọi công thức chất khí!""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Vật lý 12)",
                "prompt_markdown": "Nén đẳng nhiệt $10\\text{ L}$ khí từ áp suất $1\\text{ atm}$ đến $2{,}5\\text{ atm}$. Tính thể tích khí sau khi nén.",
                "hint_markdown": "$p_1 V_1 = p_2 V_2$.",
                "solution_markdown": "$V_2 = \\frac{1 \\cdot 10}{2{,}5} = 4\\text{ L}$.",
            },
            {
                "source_label": "Cơ bản · Bài 2 (Vật lý 12)",
                "prompt_markdown": "Một bình kín chứa khí ở $27^\\circ\\text{C}$ và áp suất $2\\text{ atm}$. Đun nóng bình để áp suất tăng lên $3\\text{ atm}$. Tính nhiệt độ khí lúc này theo $^\\circ\\text{C}$.",
                "hint_markdown": "Quá trình đẳng tích: $\\frac{p_1}{T_1} = \\frac{p_2}{T_2}$ với $T_1 = 300\\text{ K}$.",
                "solution_markdown": "$T_2 = 300 \\cdot \\frac{3}{2} = 450\\text{ K} \\implies t_2 = 450 - 273 = 177^\\circ\\text{C}$.",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Trong quá trình đẳng tích, áp suất của một lượng khí xác định:",
                "options": ["Tỉ lệ nghịch với $T$", "Tỉ lệ thuận với nhiệt độ tuyệt đối $T$", "Không đổi", "Tỉ lệ thuận với $t(^\\circ\\text{C})$"],
                "correct_index": 1,
                "explanation_markdown": "Từ $pV = nRT$, khi $V = \\text{const}$ thì $p$ tỉ lệ thuận với $T$.",
            },
            {
                "prompt_markdown": "Đường đẳng nhiệt trong hệ tọa độ $(p, V)$ có dạng là đường nào?",
                "options": ["Đường thẳng qua gốc tọa độ", "Đường thẳng song song trục $Op$", "Đường hypebol", "Đường parabol"],
                "correct_index": 2,
                "explanation_markdown": "Theo định luật Boyle $pV = \\text{const}$, đồ thị $p$ theo $V$ là một nhánh đường hypebol.",
            },
        ],
    },
    {
        "id": "phys-12-cd-3",
        "subject_id": "physics",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chủ đề 3: Từ trường",
        "title": "Từ trường, Lực từ & Hiện tượng cảm ứng điện từ",
        "summary": "Cảm ứng từ B, từ thông, định luật Lenz và truyền tải điện năng đi xa giảm hao phí.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 12,
        "theory_markdown": """### I. Mục tiêu bài học (Chuẩn giảng dạy)
- Xác định được hướng và độ lớn **lực từ** tác dụng lên đoạn dây dẫn mang dòng điện đặt trong từ trường đều ($F = BI l\\sin\\alpha$).
- Tính được **từ thông $\\Phi$**, **suất điện động cảm ứng $e_c$** theo định luật Faraday và xác định chiều dòng điện cảm ứng bằng **định luật Lenz**.
- Hiểu nguyên tắc hoạt động của máy phát điện xoay chiều, máy biến áp và bài toán **truyền tải điện năng đi xa**.

### II. Nội dung Lý thuyết trọng tâm

#### 1. Lực từ & Quy tắc bàn tay trái
$$F = BI l\\sin\\alpha$$
- Trong đó $\\alpha = (\\vec{B}, \\vec{I})$, đơn vị cảm ứng từ $B$ là **Tesla (T)**.
- **Quy tắc bàn tay trái:** Đặt bàn tay trái hứng các đường sức từ $\\vec{B}$ (đâm vào lòng bàn tay), chiều từ cổ tay đến ngón tay chỉ chiều dòng điện $I$, ngón cái choãi ra $90^\\circ$ chỉ chiều lực từ $\\vec{F}$.

#### 2. Từ thông & Hiện tượng Cảm ứng điện từ
- **Từ thông qua khung dây $N$ vòng:** $\\Phi = NBS\\cos\\alpha$ (đơn vị: Weber - $\\text{Wb}$), với $\\alpha = (\\vec{n}, \\vec{B})$.
- **Suất điện động cảm ứng (Định luật Faraday):**
$$e_c = -\\frac{\\Delta\\Phi}{\\Delta t} \\implies |e_c| = N\\left|\\frac{\\Delta(BS\\cos\\alpha)}{\\Delta t}\\right|$$
- **Định luật Lenz:** Dòng điện cảm ứng xuất hiện có chiều sao cho từ trường của nó sinh ra **chống lại sự biến thiên** của từ thông ban đầu.

#### 3. Máy biến áp & Truyền tải điện năng đi xa
| Nội dung | Công thức chuẩn | Ý nghĩa thực tiễn |
|---|---|---|
| Tỉ số máy biến áp lý tưởng | $\\frac{U_1}{U_2} = \\frac{N_1}{N_2} = \\frac{I_2}{I_1}$ | Tăng áp khi $N_2 > N_1$, hạ áp khi $N_2 < N_1$ |
| Công suất hao phí đường dây | $\\Delta P = I^2 R = \\frac{P^2 R}{(U\\cos\\varphi)^2}$ | Tăng $U$ lên $n$ lần $\\implies \\Delta P$ giảm **$n^2$ lần** |

### III. Ví dụ minh họa & Lưu ý sư phạm
**Ví dụ:** Một khung dây phẳng có $N = 100$ vòng, diện tích mỗi vòng $S = 20\\text{ cm}^2$ đặt vuông góc với đường sức từ ($\\alpha = 0^\\circ$). Trong $0{,}1\\text{ s}$, cảm ứng từ $B$ tăng đều từ $0{,}2\\text{ T}$ lên $0{,}6\\text{ T}$. Tính độ lớn suất điện động cảm ứng.
*Giải:*
$$|e_c| = N S \\frac{|\\Delta B|}{\\Delta t} = 100 \\cdot (20\\cdot 10^{-4}) \\cdot \\frac{0{,}6 - 0{,}2}{0{,}1} = 0{,}8\\text{ V}$$
> 💡 **Lưu ý giảng dạy:** Nhắc học sinh cẩn thận góc $\\alpha$: công thức $\\Phi = NBS\\cos\\alpha$ dùng góc giữa $\\vec{B}$ và **pháp tuyến $\\vec{n}$**, nếu đề cho góc với **mặt phẳng khung** $\\beta$ thì $\\alpha = 90^\\circ - \\beta$.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Vật lý 12)",
                "prompt_markdown": "Nếu tăng điện áp truyền tải từ $10\\text{ kV}$ lên $50\\text{ kV}$ (giữ nguyên công suất phát) thì công suất hao phí trên dây giảm đi bao nhiêu lần?",
                "hint_markdown": "$\\Delta P \\propto \\frac{1}{U^2}$.",
                "solution_markdown": "$U$ tăng $5$ lần $\\implies \\Delta P$ giảm $5^2 = 25$ lần.",
            },
            {
                "source_label": "Cơ bản · Bài 2 (Vật lý 12)",
                "prompt_markdown": "Một đoạn dây dẫn thẳng dài $l = 0{,}5\\text{ m}$ mang dòng điện $I = 4\\text{ A}$ đặt hợp với vectơ cảm ứng từ $B = 0{,}2\\text{ T}$ một góc $30^\\circ$. Tính độ lớn lực từ tác dụng lên đoạn dây.",
                "hint_markdown": "Áp dụng $F = BIl\\sin\\alpha$.",
                "solution_markdown": "$F = 0{,}2 \\cdot 4 \\cdot 0{,}5 \\cdot \\sin 30^\\circ = 0{,}2\\text{ N}$.",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Đơn vị của từ thông $\\Phi$ trong hệ SI là:",
                "options": ["Tesla (T)", "Weber (Wb)", "Volt (V)", "Henry (H)"],
                "correct_index": 1,
                "explanation_markdown": "Đơn vị từ thông là Weber ($1\\text{ Wb} = 1\\text{ T}\\cdot\\text{m}^2$).",
            },
            {
                "prompt_markdown": "Một máy biến áp lý tưởng có cuộn sơ cấp $500$ vòng và cuộn thứ cấp $2500$ vòng. Nếu đặt vào cuộn sơ cấp hiệu điện thế hiệu dụng $220\\text{ V}$ thì điện áp đầu ra thứ cấp là:",
                "options": ["$44\\text{ V}$", "$550\\text{ V}$", "$1100\\text{ V}$", "$2200\\text{ V}$"],
                "correct_index": 2,
                "explanation_markdown": "$U_2 = U_1 \\cdot \\frac{N_2}{N_1} = 220 \\cdot \\frac{2500}{500} = 1100\\text{ V}$.",
            },
        ],
    },
    {
        "id": "phys-12-cd-4",
        "subject_id": "physics",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chủ đề 4: Hạt nhân nguyên tử",
        "title": "Phản ứng hạt nhân & Năng lượng hạt nhân",
        "summary": "4 định luật bảo toàn trong phản ứng hạt nhân và tính năng lượng tỏa/thu phản ứng.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 13,
        "theory_markdown": """### I. Mục tiêu bài học (Chuẩn giảng dạy)
- Nắm vững cấu tạo hạt nhân ${}_Z^A X$, độ hụt khối $\\Delta m$ và năng lượng liên kết riêng $\\varepsilon = \\frac{W_{\\text{lk}}}{A}$ để đánh giá độ bền vững hạt nhân.
- Vận dụng **4 định luật bảo toàn** trong phản ứng hạt nhân và tính được năng lượng tỏa/thu $\\Delta E$.
- Sử dụng thành thạo công thức phóng xạ $N = N_0 2^{-t/T}$.

### II. Nội dung Lý thuyết trọng tâm

#### 1. Độ hụt khối & Năng lượng liên kết
- Độ hụt khối: $\\Delta m = Z m_p + (A - Z) m_n - m_X > 0$.
- Năng lượng liên kết: $W_{\\text{lk}} = \\Delta m \\cdot c^2$ (với $1\\text{ u}c^2 = 931{,}5\\text{ MeV}$).
- Hạt nhân có số khối trung bình ($50 \\le A \\le 70$, như ${}^{56}\\text{Fe}$) có **năng lượng liên kết riêng lớn nhất**, bền vững nhất.

#### 2. 4 Định luật bảo toàn trong Phản ứng hạt nhân
1. Bảo toàn số khối (số nucleon): $A_1 + A_2 = A_3 + A_4$.
2. Bảo toàn điện tích $Z$: $Z_1 + Z_2 = Z_3 + Z_4$.
3. Bảo toàn động lượng: $\\vec{p}_1 + \\vec{p}_2 = \\vec{p}_3 + \\vec{p}_4$.
4. Bảo toàn năng lượng toàn phần.
*(Lưu ý quan trọng: **Không có** định luật bảo toàn khối lượng nghỉ, số proton hay số neutron riêng lẻ!)*

#### 3. Năng lượng phản ứng hạt nhân & Phóng xạ
$$\\Delta E = (m_{\\text{trước}} - m_{\\text{sau}})c^2 = (\\Delta m_{\\text{sau}} - \\Delta m_{\\text{trước}})c^2$$
- $\\Delta E > 0$: Phản ứng **tỏa năng lượng** (ví dụ phân hạch, nhiệt hạch).
- $\\Delta E < 0$: Phản ứng **thu năng lượng**.
- Định luật phóng xạ: $m(t) = m_0 2^{-t/T}$, $H(t) = \\lambda N(t)$ với $\\lambda = \\frac{\\ln 2}{T}$.

### III. Ví dụ minh họa & Lưu ý sư phạm
**Ví dụ:** Hạt nhân ${}_6^{14}\\text{C}$ phóng xạ $\\beta^-$ với chu kì bán rã $T = 5730$ năm. Một mẫu gỗ cổ có độ phóng xạ bằng $25\\%$ độ phóng xạ của cây mới chặt. Tính tuổi mẫu gỗ.
*Giải:*
$\\frac{H}{H_0} = 2^{-t/T} = \\frac{1}{4} = 2^{-2} \\implies \\frac{t}{T} = 2 \\implies t = 2 \\cdot 5730 = 11\\,460$ năm.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Vật lý 12)",
                "prompt_markdown": "Cho phản ứng ${}_1^2\\text{H} + {}_1^3\\text{H} \\to {}_2^4\\text{He} + X$. Xác định hạt $X$.",
                "hint_markdown": "Cân bằng $A$: $2+3 = 4+A_X$; cân bằng $Z$: $1+1 = 2+Z_X$.",
                "solution_markdown": "$A_X = 1, Z_X = 0 \\implies X$ là hạt neutron ${}_0^1\\text{n}$.",
            },
            {
                "source_label": "Cơ bản · Bài 2 (Vật lý 12)",
                "prompt_markdown": "Tính độ hụt khối và năng lượng liên kết của hạt nhân ${}_2^4\\text{He}$ biết $m_p = 1{,}0073\\text{ u}, m_n = 1{,}0087\\text{ u}, m_{\\text{He}} = 4{,}0015\\text{ u}$ và $1\\text{ u}c^2 = 931{,}5\\text{ MeV}$.",
                "hint_markdown": "$\\Delta m = 2m_p + 2m_n - m_{\\text{He}}$.",
                "solution_markdown": "$\\Delta m = 2(1{,}0073) + 2(1{,}0087) - 4{,}0015 = 0{,}0305\\text{ u} \\implies W_{\\text{lk}} = 0{,}0305 \\cdot 931{,}5 \\approx 28{,}41\\text{ MeV}$.",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Đại lượng nào sau đây **không** được bảo toàn trong phản ứng hạt nhân?",
                "options": ["Số khối $A$", "Điện tích $Z$", "Động lượng", "Khối lượng nghỉ"],
                "correct_index": 3,
                "explanation_markdown": "Trong phản ứng hạt nhân có sự biến đổi khối lượng nghỉ thành năng lượng ($\\Delta E = \\Delta m c^2$).",
            },
            {
                "prompt_markdown": "Hạt nhân có độ bền vững lớn nhất thường có số khối $A$ nằm trong khoảng nào?",
                "options": ["$A < 10$", "$50 \\le A \\le 70$", "$100 \\le A \\le 120$", "$A > 230$"],
                "correct_index": 1,
                "explanation_markdown": "Các hạt nhân trung bình ($50 \\le A \\le 70$) có năng lượng liên kết riêng lớn nhất (~8,8 MeV/nucleon).",
            },
        ],
    },
]

from .curriculum_physics_extra_10_12 import apply_all_phys10_12_enrichment

# Physics 11 (GDPT 2018) (curriculum_phys11_ch1..ch4) is authored directly from chương trình Vật lí 11 (Chuẩn GDPT 2018)
# with verified chương trình + Mở rộng exercises and 10 MCQs per lesson; only enrich Grades 10 & 12 here.
apply_all_phys10_12_enrichment(PHYSICS_CURRICULUM)


