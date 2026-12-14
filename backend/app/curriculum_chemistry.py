"""
Giáo án Lý thuyết đầy đủ, Bài tập vận dụng & Trắc nghiệm môn HÓA HỌC THPT (Lớp 10, 11, 12)
Biên soạn theo khung chuẩn Chương trình GDPT 2018 (Toán – Lý – Hóa THPT).
Gắn Lab cốt lõi chuẩn xác: acid_base_titration (Chuẩn độ Acid-Base Hóa 11).
"""
from typing import Any, Dict, List

LessonSpec = Dict[str, Any]

CHEMISTRY_CURRICULUM: List[LessonSpec] = [
    # =========================================================================
    # HÓA HỌC LỚP 10 (GDPT 2018, GDPT 2018, CD)
    # =========================================================================
    {
        "id": "chem-10-kntt-1",
        "subject_id": "chemistry",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương I & II: Cấu tạo nguyên tử & Bảng tuần hoàn",
        "title": "Cấu hình electron nguyên tử & Quy luật biến đổi tuần hoàn",
        "summary": "Orbital nguyên tử (AO), nguyên lí vững bền, quy tắc Hund, xác định vị trí và quy luật bán kính/độ âm điện.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 10,
        "theory_markdown": """### I. Mục tiêu bài học
- Viết đúng cấu hình electron của nguyên tử có $Z \\le 30$ (lưu ý ngoại lệ bán bão hòa/bão hòa $3d^5 4s^1$ của Cr và $3d^{10} 4s^1$ của Cu).
- Suy ra ngay vị trí trong Bảng tuần hoàn (ô, chu kì, nhóm A/B) và xu hướng biến đổi tính kim loại, phi kim, bán kính, độ âm điện.

### II. Kiến thức trọng tâm & Bảng Tổng hợp
1. **Thứ tự mức năng lượng (Quy tắc Klechkowski):**
   $$1s \\; 2s \\; 2p \\; 3s \\; 3p \\; 4s \\; 3d \\; 4p \\; 5s \\dots$$
2. **Cách viết cấu hình e chuẩn (xếp theo lớp $n$ tăng dần):**
   - Sau khi điền đủ mức năng lượng, sắp xếp lại $3d$ đứng trước $4s$ (VD: $\\text{Fe } (Z=26): [\\text{Ar}]3d^6 4s^2$).
3. **Quy luật biến đổi tuần hoàn (Nhóm A):**

| Đại lượng | Trong 1 chu kì (trái $\\rightarrow$ phải) | Trong 1 nhóm A (trên $\\rightarrow$ dưới) |
| :--- | :--- | :--- |
| Bán kính nguyên tử ($R$) | **Giảm dần** (điện tích hạt nhân tăng) | **Tăng dần** (số lớp e tăng) |
| Độ âm điện ($\\chi$) & Tính phi kim | **Tăng dần** | **Giảm dần** |
| Tính kim loại & Tính base của hydroxide | **Giảm dần** | **Tăng dần** |

### III. Ví dụ minh họa
Xác định vị trí của nguyên tố $\\text{Cl}$ ($Z = 17$) trong bảng tuần hoàn.
**Giải:** Cấu hình e: $1s^2 2s^2 2p^6 3s^2 3p^5$. Có 17e $\\rightarrow$ ô 17; có 3 lớp e $\\rightarrow$ chu kì 3; e cuối điền vào phân lớp $p$ và có $2+5=7$ e lớp ngoài cùng $\\rightarrow$ nhóm VIIA.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 10)",
                "prompt_markdown": "Viết cấu hình electron của nguyên tử $\\text{Fe}$ ($Z=26$) và ion $\\text{Fe}^{2+}, \\text{Fe}^{3+}$.",
                "hint_markdown": "Khi tạo ion dương, nguyên tử kim loại chuyển tiếp nhường electron ở lớp ngoài cùng $4s$ trước rồi mới đến $3d$.",
                "solution_markdown": "$\\text{Fe}: [\\text{Ar}]3d^6 4s^2$; $\\text{Fe}^{2+}: [\\text{Ar}]3d^6$; $\\text{Fe}^{3+}: [\\text{Ar}]3d^5$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Nguyên tử nguyên tố X có cấu hình electron lớp ngoài cùng là $3s^2 3p^4$. Vị trí của X trong bảng tuần hoàn là:",
                "options": ["Chu kì 3, nhóm IVA", "Chu kì 3, nhóm VIA", "Chu kì 4, nhóm IIIA", "Chu kì 3, nhóm VIB"],
                "correct_index": 1,
                "explanation_markdown": "Có 3 lớp e (chu kì 3), 6 e lớp ngoài cùng thuộc họ p (nhóm VIA).",
            }
        ],
    },
    {
        "id": "chem-10-kntt-2",
        "subject_id": "chemistry",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương III: Liên kết hóa học",
        "title": "Liên kết ion, Cộng hóa trị & Liên kết hydrogen",
        "summary": "Quy tắc Octet, phân loại liên kết theo hiệu độ âm điện Δχ, liên kết σ/π và liên kết hydrogen.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 11,
        "theory_markdown": """### I. Mục tiêu bài học
- Phân biệt được liên kết ion, liên kết cộng hóa trị phân cực/không phân cực và liên kết cho – nhận.
- Giải thích được tại sao $\\text{H}_2\\text{O}, \\text{NH}_3, \\text{C}_2\\text{H}_5\\text{OH}$ có nhiệt độ sôi cao bất thường nhờ liên kết hydrogen.

### II. Bảng Phân loại Liên kết hóa học
| Hiệu độ âm điện $\\Delta\\chi = |\\chi_B - \\chi_A|$ | Loại liên kết | Ví dụ điển hình |
| :--- | :--- | :--- |
| $0 \\le \\Delta\\chi < 0{,}4$ | Cộng hóa trị **không phân cực** | $\\text{H}_2, \\text{Cl}_2, \\text{N}_2, \\text{CH}_4$ |
| $0{,}4 \\le \\Delta\\chi < 1{,}7$ | Cộng hóa trị **phân cực** | $\\text{HCl}, \\text{H}_2\\text{O}, \\text{NH}_3, \\text{CO}_2$ |
| $\\Delta\\chi \\ge 1{,}7$ | **Liên kết ion** | $\\text{NaCl}, \\text{K}_2\\text{O}, \\text{CaF}_2$ |

- **Liên kết $\\sigma$ và $\\pi$:** Liên kết đơn gồm $1\\sigma$; liên kết đôi gồm $1\\sigma + 1\\pi$; liên kết ba gồm $1\\sigma + 2\\pi$.
- **Liên kết hydrogen ($X^{\\delta-}-\\text{H}^{\\delta+}\\cdots Y^{\\delta-}$):** Xảy ra khi H liên kết với nguyên tố độ âm điện lớn và bán kính nhỏ ($\\text{F, O, N}$).""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 10)",
                "prompt_markdown": "Đếm tổng số liên kết $\\sigma$ và liên kết $\\pi$ trong phân tử acetylene $\\text{HC} \\equiv \\text{CH}$.",
                "hint_markdown": "Mỗi liên kết đơn C–H là $1\\sigma$; liên kết ba C≡C gồm $1\\sigma + 2\\pi$.",
                "solution_markdown": "Phân tử $\\text{C}_2\\text{H}_2$ có tổng cộng $3$ liên kết $\\sigma$ (2 C–H và 1 C–C) và $2$ liên kết $\\pi$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Chất nào sau đây có khả năng tạo **liên kết hydrogen** giữa các phân tử?",
                "options": ["$\\text{CH}_4$", "$\\text{HCl}$", "$\\text{NH}_3$", "$\\text{CO}_2$"],
                "correct_index": 2,
                "explanation_markdown": "Phân tử $\\text{NH}_3$ có nguyên tử N độ âm điện lớn, bán kính nhỏ và còn cặp electron chưa liên kết.",
            }
        ],
    },
    {
        "id": "chem-10-kntt-3",
        "subject_id": "chemistry",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương IV & V: Phản ứng oxi hóa – khử & Năng lượng hóa học",
        "title": "Cân bằng Oxi hóa – Khử & Biến thiên Enthalpy (ΔrH)",
        "summary": "Thăng bằng electron, phản ứng tỏa nhiệt/thu nhiệt và 2 cách tính biến thiên Enthalpy chuẩn.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 12,
        "theory_markdown": """### I. Mục tiêu bài học
- Cân bằng thành thạo phương trình oxi hóa – khử bằng phương pháp thăng bằng electron.
- Tính được biến thiên enthalpy chuẩn $\\Delta_r H_{298}^0$ theo **nhiệt tạo thành chuẩn** và **năng lượng liên kết**.

### II. Quy tắc Ghi nhớ Bắt buộc
1. **Oxi hóa – Khử:** **Khử cho – O nhận** (Chất khử nhường electron, số oxi hóa tăng; Chất oxi hóa nhận electron, số oxi hóa giảm).
2. **Hai công thức tính $\\Delta_r H_{298}^0$ (Cẩn thận ngược chiều trừ nhau!):**
   - **Theo nhiệt tạo thành chuẩn ($\\Delta_f H_{298}^0$):** Lấy **Sản phẩm trừ Chất đầu** (đơn chất bền có $\\Delta_f H^0 = 0$):
     $$\\Delta_r H_{298}^0 = \\sum \\Delta_f H_{298}^0(\\text{sp}) - \\sum \\Delta_f H_{298}^0(\\text{cđ})$$
   - **Theo năng lượng liên kết ($E_b$):** Lấy **Chất đầu trừ Sản phẩm** (năng lượng cần để phá vỡ trừ năng lượng tỏa ra khi tạo thành):
     $$\\Delta_r H_{298}^0 = \\sum E_b(\\text{cđ}) - \\sum E_b(\\text{sp})$$
3. **Dấu:** $\\Delta_r H < 0$: phản ứng **tỏa nhiệt**; $\\Delta_r H > 0$: phản ứng **thu nhiệt**.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 10)",
                "prompt_markdown": "Cân bằng phản ứng: $\\text{Cu} + \\text{HNO}_3\\text{ (loãng)} \\to \\text{Cu(NO}_3)_2 + \\text{NO}\\uparrow + \\text{H}_2\\text{O}$.",
                "hint_markdown": "$\\text{Cu}^0 \\to \\text{Cu}^{+2} + 2e$ (nhân 3); $\\text{N}^{+5} + 3e \\to \\text{N}^{+2}$ (nhân 2).",
                "solution_markdown": "$3\\text{Cu} + 8\\text{HNO}_3 \\to 3\\text{Cu(NO}_3)_2 + 2\\text{NO}\\uparrow + 4\\text{H}_2\\text{O}$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Phản ứng tỏa nhiệt là phản ứng có:",
                "options": ["$\\Delta_r H_{298}^0 > 0$", "$\\Delta_r H_{298}^0 < 0$", "$\\Delta_r H_{298}^0 = 0$", "Luôn cần đun nóng liên tục"],
                "correct_index": 1,
                "explanation_markdown": "Phản ứng tỏa nhiệt giải phóng năng lượng ra môi trường nên enthalpy của hệ giảm ($\\Delta_r H < 0$).",
            }
        ],
    },
    {
        "id": "chem-10-kntt-4",
        "subject_id": "chemistry",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương VI & VII: Tốc độ phản ứng & Nhóm Halogen",
        "title": "Tốc độ phản ứng, Quy tắc Van't Hoff & Nhóm Halogen",
        "summary": "5 yếu tố ảnh hưởng tốc độ phản ứng, hệ số nhiệt độ Van't Hoff và tính chất F₂, Cl₂, Br₂, I₂.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 13,
        "theory_markdown": """### I. Mục tiêu bài học
- Giải thích được ảnh hưởng của nồng độ, áp suất, nhiệt độ, diện tích bề mặt và chất xúc tác đến tốc độ phản ứng.
- Nắm vững xu hướng biến đổi tính chất đơn chất Halogen và dung dịch acid $\\text{HX}$.

### II. Kiến thức trọng tâm
1. **5 yếu tố làm tăng tốc độ phản ứng:** Tăng nồng độ; tăng áp suất (đối với chất khí); tăng nhiệt độ; tăng diện tích bề mặt tiếp xúc (nghiền nhỏ); dùng chất xúc tác (làm giảm năng lượng hoạt hóa).
2. **Quy tắc Van't Hoff:** Khi nhiệt độ tăng thêm $10^\\circ\\text{C}$, tốc độ tăng $\\gamma$ lần ($\\gamma = 2\\text{–}4$):
   $$\\frac{v_{T_2}}{v_{T_1}} = \\gamma^{\\frac{T_2 - T_1}{10}}$$
3. **Nhóm Halogen (VIIA):**
   - Tính oxi hóa giảm dần: $\\text{F}_2 > \\text{Cl}_2 > \\text{Br}_2 > \\text{I}_2$.
   - Tính acid của dung dịch $\\text{HX}$ **tăng dần**: $\\text{HF}$ (yếu) $< \\text{HCl} < \\text{HBr} < \\text{HI}$.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 10)",
                "prompt_markdown": "Một phản ứng có hệ số nhiệt độ Van't Hoff $\\gamma = 3$. Nếu tăng nhiệt độ từ $20^\\circ\\text{C}$ lên $50^\\circ\\text{C}$ thì tốc độ phản ứng tăng bao nhiêu lần?",
                "hint_markdown": "Tính $\\gamma^{(50-20)/10} = 3^3$.",
                "solution_markdown": "Tốc độ tăng $3^{(50-20)/10} = 3^3 = 27$ lần.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Trong các dung dịch acid sau đây, dung dịch nào có thể **ăn mòn thủy tinh** ($\text{SiO}_2$)?",
                "options": ["$\\text{HCl}$", "$\\text{HBr}$", "$\\text{HI}$", "$\\text{HF}$"],
                "correct_index": 3,
                "explanation_markdown": "Hydrofluoric acid ($\\text{HF}$) phản ứng đặc trưng với $\\text{SiO}_2 + 4\\text{HF} \\to \\text{SiF}_4\\uparrow + 2\\text{H}_2\\text{O}$.",
            }
        ],
    },
    # GDPT 2018 & CD Hóa 10
    {
        "id": "chem-10-ctst-1",
        "subject_id": "chemistry",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương 1 & 2: Cấu tạo nguyên tử & Bảng tuần hoàn",
        "title": "Nguyên tố hóa học, Đồng vị & Nguyên tử khối trung bình",
        "summary": "Thành phần hạt nhân (p, n, e), đồng vị và tính nguyên tử khối trung bình.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 10,
        "theory_markdown": """### I. Mục tiêu bài học (Chuẩn giảng dạy)
- Nắm vững thành phần cấu tạo nguyên tử (proton, neutron, electron) và các đại lượng đặc trưng $Z, N, A$.
- Phân biệt khái niệm **nguyên tố hóa học**, **đồng vị** và tính chính xác **nguyên tử khối trung bình**.
- Xác định nhanh vị trí của nguyên tố trong Bảng tuần hoàn từ cấu hình electron.

### II. Nội dung Lý thuyết trọng tâm

#### 1. Thành phần hạt nhân & Đồng vị
| Loại hạt | Điện tích tương đối | Khối lượng ($\\text{amu}$) | Vị trí trong nguyên tử |
|---|---|---|---|
| Proton ($p$) | $+1$ | $\\approx 1$ | Hạt nhân |
| Neutron ($n$) | $0$ | $\\approx 1$ | Hạt nhân |
| Electron ($e$) | $-1$ | $\\approx 0{,}00055$ | Vỏ nguyên tử |

- Nguyên tử trung hòa về điện: $\\text{số } p = \\text{số } e = Z$; Số khối $A = Z + N$.
- **Nguyên tố hóa học:** Tập hợp các nguyên tử có cùng điện tích hạt nhân $Z$.
- **Đồng vị:** Các nguyên tử có cùng số proton $Z$ nhưng khác số neutron $N$ (nên khác số khối $A$).

#### 2. Nguyên tử khối trung bình
$$\\overline{A} = \\frac{a_1 A_1 + a_2 A_2 + \\dots + a_n A_n}{100}$$
(trong đó $a_i$ là phần trăm số nguyên tử của đồng vị có số khối $A_i$).

### III. Ví dụ minh họa & Lưu ý sư phạm
**Ví dụ:** Nguyên tố Copper ($\text{Cu}$) có hai đồng vị bền ${}^{63}\\text{Cu}$ và ${}^{65}\\text{Cu}$, biết $\\overline{A}_{\\text{Cu}} = 63{,}54$. Tính phần trăm số nguyên tử mỗi đồng vị.
*Giải:*
Gọi $x$ là % của ${}^{63}\\text{Cu} \\implies (100 - x)$ là % của ${}^{65}\\text{Cu}$.
$$\\frac{63x + 65(100 - x)}{100} = 63{,}54 \\implies 2x = 146 \\implies x = 73\\%$$
Vậy ${}^{63}\\text{Cu}$ chiếm $73\\%$ và ${}^{65}\\text{Cu}$ chiếm $27\\%$.
> 💡 **Lưu ý giảng dạy:** Tổng số hạt cơ bản trong nguyên tử $S = 2Z + N$; với các nguyên tố bền có $2 \\le Z \\le 82$, luôn thỏa mãn bất đẳng thức $1 \\le \\frac{N}{Z} \\le 1{,}5$.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 10)",
                "prompt_markdown": "Chlorine trong tự nhiên có 2 đồng vị bền: ${}^{35}\\text{Cl}$ (75,77%) và ${}^{37}\\text{Cl}$ (24,23%). Tính nguyên tử khối trung bình của Chlorine.",
                "hint_markdown": "$\\overline{A} = \\frac{35 \\cdot 75{,}77 + 37 \\cdot 24{,}23}{100}$.",
                "solution_markdown": "$\\overline{A} = 35{,}4846 \\approx 35{,}5$.",
            },
            {
                "source_label": "Cơ bản · Bài 2 (Hóa 10)",
                "prompt_markdown": "Một nguyên tử R có tổng số hạt cơ bản ($p, n, e$) là $34$, trong đó số hạt mang điện nhiều hơn số hạt không mang điện là $10$. Xác định $Z, A$ và kí hiệu nguyên tử R.",
                "hint_markdown": "Giải hệ $2Z + N = 34$ và $2Z - N = 10$.",
                "solution_markdown": "$4Z = 44 \\implies Z = 11, N = 12, A = 23$. R là Sodium (${}_{11}^{23}\\text{Na}$).",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Các đồng vị của cùng một nguyên tố hóa học luôn có cùng:",
                "options": ["Số khối $A$", "Số neutron $N$", "Số proton $Z$", "Nguyên tử khối"],
                "correct_index": 2,
                "explanation_markdown": "Đồng vị là những nguyên tử có cùng số proton $Z$ nhưng khác số neutron.",
            },
            {
                "prompt_markdown": "Nguyên tử ${}_{13}^{27}\\text{Al}$ có số neutron trong hạt nhân bằng:",
                "options": ["$13$", "$14$", "$27$", "$40$"],
                "correct_index": 1,
                "explanation_markdown": "Số neutron $N = A - Z = 27 - 13 = 14$.",
            },
        ],
    },
    {
        "id": "chem-10-ctst-2",
        "subject_id": "chemistry",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương 3: Liên kết hóa học",
        "title": "Quy tắc Octet, Liên kết cộng hóa trị & Tương tác Van der Waals",
        "summary": "Công thức Lewis, tương tác Van der Waals và ảnh hưởng đến nhiệt độ sôi/nóng chảy.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 11,
        "theory_markdown": """### I. Mục tiêu bài học (Chuẩn giảng dạy)
- Áp dụng **quy tắc Octet** viết đúng công thức electron, công thức Lewis và công thức cấu tạo của phân tử đơn giản.
- Phân biệt được **liên kết cộng hóa trị không phân cực, phân cực**, liên kết hydrogen và **tương tác Van der Waals**.
- Giải thích được quy luật biến đổi **nhiệt độ sôi và nhiệt độ nóng chảy** của các chất (đặc biệt nhóm Halogen, nước, alcohol).

### II. Nội dung Lý thuyết trọng tâm

#### 1. Quy tắc Octet & Phân loại liên kết theo hiệu độ âm điện ($\\Delta\\chi$)
- Khi tham gia liên kết, nguyên tử nhóm A có xu hướng đạt lớp vỏ bền vững giống khí hiếm ($8\\text{e}$ ngoài cùng, riêng H là $2\\text{e}$).
- Dựa vào $\\Delta\\chi = |\\chi_B - \\chi_A|$:
  - $0 \\le \\Delta\\chi < 0{,}4$: Liên kết cộng hóa trị **không cực** (VD: $\\text{H}_2, \\text{Cl}_2, \\text{N}_2$).
  - $0{,}4 \\le \\Delta\\chi < 1{,}7$: Liên kết cộng hóa trị **có cực** (VD: $\\text{HCl}, \\text{H}_2\\text{O}, \\text{NH}_3$).
  - $\\Delta\\chi \\ge 1{,}7$: Liên kết **ion** (VD: $\\text{NaCl}, \\text{K}_2\\text{O}$).

#### 2. Liên kết Hydrogen & Tương tác Van der Waals
| Loại tương tác | Điều kiện hình thành | Ảnh hưởng tính chất vật lí |
|---|---|---|
| **Liên kết Hydrogen** | H liên kết với nguyên tử âm điện mạnh có cặp e tự do ($\text{F, O, N}$) | Làm **tăng mạnh** nhiệt độ sôi và độ tan trong nước (VD: $\\text{H}_2\\text{O}$ sôi ở $100^\\circ\\text{C}$, cao hơn $\\text{H}_2\\text{S}$ $-60^\\circ\\text{C}$) |
| **Tương tác Van der Waals** | Tương tác tĩnh điện lưỡng cực tức thời giữa mọi phân tử | Tăng khi kích thước & phân tử khối $M$ tăng (VD: $t^0_{\\text{sôi}}$ tăng từ $\\text{F}_2 \\to \\text{Cl}_2 \\to \\text{Br}_2 \\to \\text{I}_2$) |

### III. Ví dụ minh họa & Lưu ý sư phạm
**Ví dụ:** Viết công thức Lewis của phân tử $\\text{CO}_2$ và xác định số cặp electron dùng chung.
*Giải:* $\\text{C}$ có $4\\text{e}$ hóa trị, mỗi $\\text{O}$ có $6\\text{e}$ hóa trị. Tạo 2 liên kết đôi: $:\\ddot{\\text{O}}=\\text{C}=\\ddot{\\text{O}}:$ (có 4 cặp electron dùng chung).""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 10)",
                "prompt_markdown": "Giải thích vì sao ở điều kiện thường $\\text{F}_2, \\text{Cl}_2$ là chất khí, $\\text{Br}_2$ là chất lỏng còn $\\text{I}_2$ là chất rắn.",
                "hint_markdown": "Xét sự tăng khối lượng phân tử và số electron làm tăng tương tác Van der Waals.",
                "solution_markdown": "Từ $\\text{F}_2$ đến $\\text{I}_2$, phân tử khối và số electron tăng mạnh nên tương tác Van der Waals giữa các phân tử tăng dần, dẫn tới nhiệt độ nóng chảy và nhiệt độ sôi tăng.",
            },
            {
                "source_label": "Cơ bản · Bài 2 (Hóa 10)",
                "prompt_markdown": "Vì sao $\\text{NH}_3$ ($M = 17$) có nhiệt độ sôi ($-33^\\circ\\text{C}$) cao hơn nhiều so với $\\text{PH}_3$ ($M = 34$, $t^0_{\\text{sôi}} = -87{,}7^\\circ\\text{C}$)?",
                "hint_markdown": "Xét khả năng tạo liên kết hydrogen giữa các phân tử $\\text{NH}_3$.",
                "solution_markdown": "Do nguyên tử N có độ âm điện lớn và kích thước nhỏ nên giữa các phân tử $\\text{NH}_3$ tạo được **liên kết hydrogen** liên phân tử, còn $\\text{PH}_3$ thì không.",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Trong phân tử $\\text{N}_2$, hai nguyên tử Nitrogen liên kết với nhau bằng:",
                "options": ["1 liên kết đơn", "1 liên kết đôi", "1 liên kết ba ($1\\sigma + 2\\pi$)", "Liên kết ion"],
                "correct_index": 2,
                "explanation_markdown": "Mỗi nguyên tử N góp 3 electron tạo liên kết ba bền vững $\\text{N}\\equiv\\text{N}$.",
            },
            {
                "prompt_markdown": "Chất nào sau đây có thể tạo **liên kết hydrogen** liên phân tử?",
                "options": ["$\\text{CH}_4$", "$\\text{C}_2\\text{H}_5\\text{OH}$", "$\\text{H}_2\\text{S}$", "$\\text{CO}_2$"],
                "correct_index": 1,
                "explanation_markdown": "Ethanol ($\\text{C}_2\\text{H}_5\\text{OH}$) có nhóm $-\\text{OH}$ nên tạo được liên kết hydrogen giữa các phân tử.",
            },
        ],
    },
    {
        "id": "chem-10-ctst-3",
        "subject_id": "chemistry",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương 5: Năng lượng hóa học",
        "title": "Biến thiên Enthalpy chuẩn theo Năng lượng liên kết",
        "summary": "Tính ΔrH từ năng lượng liên kết Eb và giải thích ý nghĩa nhiệt hóa học.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 12,
        "theory_markdown": """### I. Mục tiêu bài học (Chuẩn giảng dạy)
- Phân biệt phản ứng **tỏa nhiệt** ($\\Delta_r H_{298}^0 < 0$) và phản ứng **thu nhiệt** ($\\Delta_r H_{298}^0 > 0$).
- Thành thạo **2 phương pháp tính biến thiên enthalpy chuẩn** của phản ứng: theo **năng lượng liên kết ($E_b$)** và theo **nhiệt tạo thành chuẩn ($\\Delta_f H_{298}^0$)**.

### II. Nội dung Lý thuyết trọng tâm

#### 1. So sánh 2 công thức tính $\\Delta_r H_{298}^0$ (Rất hay nhầm dấu!)
| Dữ kiện đề bài | Công thức chuẩn | Ghi nhớ nhanh |
|---|---|---|
| Cho **năng lượng liên kết** $E_b$ (các chất ở thể khí) | $\\Delta_r H_{298}^0 = \\sum E_b(\\text{chất đầu}) - \\sum E_b(\\text{sản phẩm})$ | **Đầu trừ Sản phẩm** |
| Cho **enthalpy tạo thành chuẩn** $\\Delta_f H_{298}^0$ | $\\Delta_r H_{298}^0 = \\sum \\Delta_f H_{298}^0(\\text{sản phẩm}) - \\sum \\Delta_f H_{298}^0(\\text{chất đầu})$ | **Sản phẩm trừ Đầu** |

- Lưu ý: Nhiệt tạo thành chuẩn của mọi **đơn chất bền** ở điều kiện chuẩn (như $\\text{O}_2(g), \\text{H}_2(g), \\text{C}(\\text{graphite})$) đều bằng **$0$**.

#### 2. Cách đếm liên kết khi dùng $E_b$
- $\\text{CH}_4$: $4$ liên kết $\\text{C-H}$; $\\text{CO}_2$: $2$ liên kết $\\text{C=O}$; $\\text{H}_2\\text{O}$: $2$ liên kết $\\text{O-H}$.
- $\\text{C}_2\\text{H}_4$: $1$ liên kết $\\text{C=C}$ và $4$ liên kết $\\text{C-H}$.

### III. Ví dụ minh họa & Lưu ý sư phạm
**Ví dụ:** Tính $\\Delta_r H_{298}^0$ của phản ứng đốt cháy methane: $\\text{CH}_4(g) + 2\\text{O}_2(g) \\to \\text{CO}_2(g) + 2\\text{H}_2\\text{O}(g)$, biết $E_b(\\text{C-H})=414$, $E_b(\\text{O=O})=498$, $E_b(\\text{C=O})=799$, $E_b(\\text{O-H})=464\\text{ kJ/mol}$.
*Giải:*
$$\\Delta_r H_{298}^0 = [4\\cdot 414 + 2\\cdot 498] - [2\\cdot 799 + 4\\cdot 464] = 2652 - 3454 = -802\\text{ kJ} < 0$$
Phản ứng **tỏa nhiệt** mạnh ($802\\text{ kJ}$).""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 10)",
                "prompt_markdown": "Cho $E_b(\\text{H-H}) = 436\\text{ kJ/mol}$, $E_b(\\text{Cl-Cl}) = 243\\text{ kJ/mol}$, $E_b(\\text{H-Cl}) = 432\\text{ kJ/mol}$. Tính $\\Delta_r H_{298}^0$ của $\\text{H}_2 + \\text{Cl}_2 \\to 2\\text{HCl}$.",
                "hint_markdown": "$\\Delta_r H^0 = E_b(\\text{H-H}) + E_b(\\text{Cl-Cl}) - 2\\cdot E_b(\\text{H-Cl})$.",
                "solution_markdown": "$\\Delta_r H_{298}^0 = 436 + 243 - 2\\cdot 432 = -185\\text{ kJ}$ (phản ứng tỏa nhiệt mạnh).",
            },
            {
                "source_label": "Cơ bản · Bài 2 (Hóa 10)",
                "prompt_markdown": "Cho phản ứng $\\text{CaCO}_3(s) \\to \\text{CaO}(s) + \\text{CO}_2(g)$ với $\\Delta_f H_{298}^0$ lần lượt là $-1207$, $-635$, $-393{,}5\\text{ kJ/mol}$. Tính $\\Delta_r H_{298}^0$ và kết luận phản ứng tỏa hay thu nhiệt.",
                "hint_markdown": "Dùng $\\sum \\Delta_f H^0(\\text{sp}) - \\sum \\Delta_f H^0(\\text{đầu})$.",
                "solution_markdown": "$\\Delta_r H_{298}^0 = (-635 - 393{,}5) - (-1207) = +178{,}5\\text{ kJ} > 0 \\implies$ phản ứng **thu nhiệt**.",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Khi tính $\\Delta_r H_{298}^0$ dựa vào **năng lượng liên kết $E_b$**, ta lấy:",
                "options": ["Tổng $E_b(\\text{sản phẩm}) - \\sum E_b(\\text{chất đầu})$", "Tổng $E_b(\\text{chất đầu}) - \\sum E_b(\\text{sản phẩm})$", "Tổng $\\Delta_f H^0(\\text{chất đầu}) - \\sum \\Delta_f H^0(\\text{sp})$", "Không cần nhân hệ số phương trình"],
                "correct_index": 1,
                "explanation_markdown": "Phá vỡ liên kết chất đầu cần thu năng lượng ($+$), tạo liên kết sản phẩm tỏa năng lượng ($-$).",
            },
            {
                "prompt_markdown": "Nhiệt tạo thành chuẩn $\\Delta_f H_{298}^0$ của chất nào sau đây bằng $0$?",
                "options": ["$\\text{CO}_2(g)$", "$\\text{H}_2\\text{O}(l)$", "$\\text{O}_2(g)$", "$\\text{NH}_3(g)$"],
                "correct_index": 2,
                "explanation_markdown": "Đơn chất bền nhất ở điều kiện chuẩn ($25^\\circ\\text{C}, 1\\text{ bar}$) có $\\Delta_f H_{298}^0 = 0$.",
            },
        ],
    },
    {
        "id": "chem-10-ctst-4",
        "subject_id": "chemistry",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương 6 & 7: Tốc độ phản ứng & Nguyên tố nhóm VIIA",
        "title": "Định luật tác dụng khối lượng & Hydrogen Halide",
        "summary": "Biểu thức tốc độ tức thời v = k C_A^a C_B^b và tính khử tăng dần của ion X⁻.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 13,
        "theory_markdown": """### I. Mục tiêu bài học (Chuẩn giảng dạy)
- Viết được biểu thức tốc độ tức thời theo **Định luật tác dụng khối lượng** và công thức hệ số nhiệt độ Van't Hoff $\\gamma$.
- Phân tích được 5 yếu tố ảnh hưởng đến tốc độ phản ứng (nồng độ, áp suất, nhiệt độ, diện tích bề mặt, chất xúc tác).
- So sánh tính acid của $\\text{HF} < \\text{HCl} < \\text{HBr} < \\text{HI}$ và tính khử của các ion halide $X^-$.

### II. Nội dung Lý thuyết trọng tâm

#### 1. Tốc độ phản ứng & Định luật tác dụng khối lượng
- Cho phản ứng đơn giản $aA + bB \\to \\text{sp}$:
$$v = k \\cdot C_A^a \\cdot C_B^b$$
- Hằng số tốc độ $k$ chỉ phụ thuộc vào **bản chất chất phản ứng** và **nhiệt độ** (không phụ thuộc nồng độ!).
- Quy tắc **Van't Hoff**: khi nhiệt độ tăng lên $\\Delta T = 10^\\circ\\text{C}$ thì tốc độ tăng $\\gamma$ lần:
$$\\frac{v_2}{v_1} = \\gamma^{\\frac{T_2 - T_1}{10}}$$

#### 2. Hydrogen Halide ($\text{HX}$) & Nhận biết ion Halide ($X^-$)
| Acid HX | Đặc điểm tính acid trong nước | Tác dụng $\\text{AgNO}_3$ ($X^-$) | Tính khử ion $X^-$ |
|---|---|---|---|
| $\\text{HF}$ | Acid yếu (ăn mòn thủy tinh $\\text{SiO}_2$) | $\\text{AgF}$ tan | Yếu nhất |
| $\\text{HCl}$ | Acid mạnh | $\\text{AgCl}$ kết tủa **trắng** | Khử $\\text{MnO}_2, \\text{KMnO}_4$ khi đặc |
| $\\text{HBr}$ | Acid mạnh hơn $\\text{HCl}$ | $\\text{AgBr}$ kết tủa **vàng nhạt** | Khử được $\\text{H}_2\\text{SO}_4$ đặc thành $\\text{SO}_2$ |
| $\\text{HI}$ | Acid mạnh nhất trong dãy | $\\text{AgI}$ kết tủa **vàng đậm** | Khử $\\text{H}_2\\text{SO}_4$ đặc xuống tận $\\text{H}_2\\text{S}$ |

### III. Ví dụ minh họa & Lưu ý sư phạm
**Ví dụ:** Một phản ứng có hệ số nhiệt độ $\\gamma = 2$. Khi tăng nhiệt độ từ $20^\\circ\\text{C}$ lên $50^\\circ\\text{C}$, tốc độ phản ứng tăng bao nhiêu lần?
*Giải:*
$$\\frac{v_2}{v_1} = 2^{\\frac{50 - 20}{10}} = 2^3 = 8\\text{ lần}$$
> 💡 **Lưu ý giảng dạy:** Lưu ý không nhầm lẫn trong dãy $\\text{HF} \\to \\text{HI}$: độ phân cực liên kết giảm nhưng năng lượng liên kết H–X giảm nhanh hơn khiến khả năng nhường $\\text{H}^+$ tăng mạnh!""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 10)",
                "prompt_markdown": "Cho phản ứng $2\\text{NO}(g) + \\text{O}_2(g) \\to 2\\text{NO}_2(g)$ có biểu thức $v = k[\\text{NO}]^2[\\text{O}_2]$. Nếu tăng nồng độ $\\text{NO}$ lên 2 lần và giữ nguyên $\\text{O}_2$, tốc độ tăng mấy lần?",
                "hint_markdown": "Thay $[\\text{NO}]' = 2[\\text{NO}]$ vào biểu thức $v$.",
                "solution_markdown": "Vì $[\\text{NO}]$ có số mũ 2 nên tốc độ tăng $2^2 = 4$ lần.",
            },
            {
                "source_label": "Cơ bản · Bài 2 (Hóa 10)",
                "prompt_markdown": "Một phản ứng có $\\gamma = 3$. Ở $30^\\circ\\text{C}$ phản ứng kết thúc trong $27\\text{ phút}$. Hỏi ở $50^\\circ\\text{C}$ phản ứng kết thúc trong bao lâu?",
                "hint_markdown": "Tốc độ tăng $\\gamma^{\\Delta t/10}$ lần thì thời gian phản ứng giảm bấy nhiêu lần.",
                "solution_markdown": "Tốc độ tăng $3^{(50-30)/10} = 9$ lần $\\implies$ thời gian giảm còn $\\frac{27}{9} = 3\\text{ phút}$.",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Hằng số tốc độ phản ứng $k$ trong biểu thức $v = k C_A^a C_B^b$ phụ thuộc yếu tố nào sau đây?",
                "options": ["Nồng độ chất đầu", "Áp suất khí", "Nhiệt độ", "Thể tích bình"],
                "correct_index": 2,
                "explanation_markdown": "Hằng số tốc độ $k$ chỉ phụ thuộc vào bản chất chất phản ứng và nhiệt độ.",
            },
            {
                "prompt_markdown": "Dung dịch acid nào sau đây **không thể** đựng trong bình thủy tinh vì phản ứng hòa tan $\\text{SiO}_2$?",
                "options": ["$\\text{HCl}$", "$\\text{HF}$", "$\\text{HBr}$", "$\\text{HI}$"],
                "correct_index": 1,
                "explanation_markdown": "$\\text{SiO}_2 + 4\\text{HF} \\to \\text{SiF}_4\\uparrow + 2\\text{H}_2\\text{O}$ (dùng khắc chữ lên thủy tinh).",
            },
        ],
    },
    {
        "id": "chem-10-cd-1",
        "subject_id": "chemistry",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chủ đề 1 & 2: Cấu tạo nguyên tử & Bảng tuần hoàn",
        "title": "Thành phần nguyên tử, Cấu hình e & Bảng tuần hoàn",
        "summary": "Hạt p, n, e, định luật tuần hoàn và cách xác định công thức oxide cao nhất/hydroxide.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 10,
        "theory_markdown": """### I. Mục tiêu bài học (Chuẩn giảng dạy)
- Viết đúng **cấu hình electron** nguyên tử ($1s^2 2s^2 2p^6\\dots$) theo nguyên lí vững bền, Pauli và quy tắc Hund.
- Xác định được ô, chu kì, nhóm nguyên tố và **hóa trị cao nhất với O / với H**.
- Giải thích sự biến đổi tuần hoàn tính kim loại, phi kim, bán kính nguyên tử, độ âm điện và tính acid–base của oxide/hydroxide.

### II. Nội dung Lý thuyết trọng tâm

#### 1. Quy tắc xác định vị trí từ Cấu hình Electron
- **Số thứ tự ô** $= Z$ (số electron).
- **Số thứ tự chu kì** $=$ số lớp electron.
- **Số thứ tự nhóm A** $=$ số electron lớp ngoài cùng (nguyên tố $s, p$).

#### 2. Công thức Oxide cao nhất & Hợp chất khí với Hydrogen
| Nhóm | IVA | VA | VIA | VIIA |
|---|---|---|---|---|
| Hóa trị cao nhất với O ($n$) | IV | V | VI | VII |
| Oxide cao nhất | $\\text{RO}_2$ | $\\text{R}_2\\text{O}_5$ | $\\text{RO}_3$ | $\\text{R}_2\\text{O}_7$ |
| Hợp chất khí với H ($8 - n$) | $\\text{RH}_4$ | $\\text{RH}_3$ | $\\text{H}_2\\text{R}$ | $\\text{HR}$ |

- **Quy luật biến đổi trong 1 Chu kì (trái $\\to$ phải):** Bán kính $R$ giảm; độ âm điện $\\chi$ tăng; tính phi kim tăng; tính base của oxide/hydroxide giảm, tính acid tăng.

### III. Ví dụ minh họa & Lưu ý sư phạm
**Ví dụ:** Nguyên tố X có $Z = 17$. Viết cấu hình electron, xác định vị trí và công thức oxide cao nhất của X.
*Giải:*
Cấu hình e: $1s^2 2s^2 2p^6 3s^2 3p^5$ (3 lớp, $7\\text{e}$ lớp ngoài cùng).
$\implies$ Ô 17, chu kì 3, nhóm VIIA (Chlorine). Oxide cao nhất là $\\text{Cl}_2\\text{O}_7$, hydroxide tương ứng là $\\text{HClO}_4$ (acid rất mạnh).""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 10)",
                "prompt_markdown": "Nguyên tố R thuộc nhóm VIA. Hợp chất khí với H của R là $\\text{H}_2\\text{R}$ và oxide cao nhất là $\\text{RO}_3$. Biết trong $\\text{RO}_3$, oxi chiếm 60% khối lượng. Xác định R.",
                "hint_markdown": "Giải phương trình $\\frac{48}{M_R + 48} = 0{,}6$.",
                "solution_markdown": "$M_R + 48 = 80 \\implies M_R = 32$ (Sulfur, $\\text{S}$).",
            },
            {
                "source_label": "Cơ bản · Bài 2 (Hóa 10)",
                "prompt_markdown": "Sắp xếp các nguyên tố $\\text{Na} (Z=11)$, $\\text{Mg} (Z=12)$, $\\text{Al} (Z=13)$ theo chiều tăng dần tính kim loại và giải thích ngắn gọn.",
                "hint_markdown": "Trong cùng chu kì 3, đi từ trái sang phải bán kính giảm, tính kim loại giảm.",
                "solution_markdown": "Chiều tăng dần tính kim loại: $\\text{Al} < \\text{Mg} < \\text{Na}$ (do điện tích hạt nhân tăng từ Na đến Al hút e mạnh hơn).",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Oxide cao nhất của nguyên tố R có dạng $\\text{R}_2\\text{O}_5$. Công thức hợp chất khí với hydrogen của R là:",
                "options": ["$\\text{RH}_5$", "$\\text{RH}_3$", "$\\text{RH}_2$", "$\\text{RH}_4$"],
                "correct_index": 1,
                "explanation_markdown": "R thuộc nhóm VA ($n=5$) nên hóa trị với H là $8 - 5 = 3 \\implies \\text{RH}_3$.",
            },
            {
                "prompt_markdown": "Nguyên tử có cấu hình electron $1s^2 2s^2 2p^6 3s^2 3p^1$ thuộc vị trí nào trong Bảng tuần hoàn?",
                "options": ["Chu kì 3, nhóm IA", "Chu kì 3, nhóm IIIA", "Chu kì 2, nhóm IIIA", "Chu kì 3, nhóm VA"],
                "correct_index": 1,
                "explanation_markdown": "Có 3 lớp e (chu kì 3) và $2+1=3\\text{e}$ lớp ngoài cùng (nhóm IIIA).",
            },
        ],
    },
    {
        "id": "chem-10-cd-2",
        "subject_id": "chemistry",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chủ đề 3: Liên kết hóa học",
        "title": "Liên kết ion, Cộng hóa trị & Liên kết cho – nhận",
        "summary": "Hình thành ion dương/âm, liên kết cho-nhận trong NH4+ và sự xen phủ orbital σ, π.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 11,
        "theory_markdown": """### I. Mục tiêu bài học (Chuẩn giảng dạy)
- Trình bày được bản chất **liên kết ion** (lực hút tĩnh điện giữa cation và anion) và tính chất tinh thể ion.
- Hiểu rõ cơ chế **liên kết cho – nhận** (cặp electron chung do 1 nguyên tử đóng góp) và biểu diễn được trong $\\text{NH}_4^+, \\text{HNO}_3$.
- Phân biệt sự **xen phủ trục** (tạo liên kết $\\sigma$) và **xen phủ bên** (tạo liên kết $\\pi$).

### II. Nội dung Lý thuyết trọng tâm

#### 1. Liên kết Ion vs Liên kết Cộng hóa trị
| Tiêu chí | Liên kết Ion | Liên kết Cộng hóa trị |
|---|---|---|
| Bản chất | Lực hút tĩnh điện giữa ion trái dấu (nhường – nhận electron) | Dùng chung một hay nhiều cặp electron |
| Hiệu độ âm điện | $\\Delta\\chi \\ge 1{,}7$ (thường giữa KL điển hình & PK điển hình) | $0 \\le \\Delta\\chi < 1{,}7$ |
| Tính chất chung | Tinh thể bền, nhiệt độ nóng chảy/sôi **rất cao**, dẫn điện khi nóng chảy/tan | Tồn tại ở khí/lỏng/rắn, nhiệt độ nóng chảy thường thấp hơn |

#### 2. Liên kết cho – nhận & Liên kết $\\sigma, \\pi$
- **Liên kết cho – nhận ($\\text{A} \\to \\text{B}$):** Nguyên tử A có cặp electron tự do chưa tham gia liên kết (chất cho) nhường cho nguyên tử B có orbital trống (chất nhận), ví dụ $\\text{NH}_3 + \\text{H}^+ \\to \\text{NH}_4^+$.
- **Liên kết đơn** luôn gồm $1$ liên kết $\\sigma$; **liên kết đôi** gồm $1\\sigma + 1\\pi$; **liên kết ba** gồm $1\\sigma + 2\\pi$.

### III. Ví dụ minh họa & Lưu ý sư phạm
**Ví dụ:** Đếm số liên kết $\\sigma$ và liên kết $\\pi$ trong phân tử ethyne ($\text{H-C}\\equiv\\text{C-H}$) và ethylene ($\text{CH}_2=\\text{CH}_2$).
*Giải:*
- Trong $\\text{H-C}\\equiv\\text{C-H}$: có 2 liên kết đơn C–H ($2\\sigma$) và 1 liên kết ba C$\\equiv$C ($1\\sigma + 2\\pi$) $\\implies$ tổng **$3\\sigma$ và $2\\pi$**.
- Trong $\\text{CH}_2=\\text{CH}_2$: tổng **$5\\sigma$ và $1\\pi$**.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 10)",
                "prompt_markdown": "Trong tinh thể muối ăn $\\text{NaCl}$, các ion $\\text{Na}^+$ và $\\text{Cl}^-$ liên kết với nhau bằng loại liên kết nào và có cấu trúc mạng gì?",
                "hint_markdown": "Xét $\\Delta\\chi = 3{,}16 - 0{,}93 = 2{,}23$.",
                "solution_markdown": "Liên kết ion; tinh thể mạng lập phương tâm diện tạo nên nhiệt độ nóng chảy cao ($801^\\circ\\text{C}$).",
            },
            {
                "source_label": "Cơ bản · Bài 2 (Hóa 10)",
                "prompt_markdown": "Xác định số liên kết $\\sigma$ và số liên kết $\\pi$ trong phân tử $\\text{CO}_2$ ($\\text{O=C=O}$) và $\\text{N}_2$ ($\\text{N}\\equiv\\text{N}$).",
                "hint_markdown": "Mỗi liên kết đôi có $1\\sigma + 1\\pi$; liên kết ba có $1\\sigma + 2\\pi$.",
                "solution_markdown": "$\\text{CO}_2$ có $2\\sigma$ và $2\\pi$; $\\text{N}_2$ có $1\\sigma$ và $2\\pi$.",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Phân tử hoặc ion nào sau đây có chứa **liên kết cho – nhận**?",
                "options": ["$\\text{CH}_4$", "$\\text{NH}_4^+$", "$\\text{Cl}_2$", "$\\text{H}_2\\text{O}$"],
                "correct_index": 1,
                "explanation_markdown": "Trong ion $\\text{NH}_4^+$ có 3 liên kết cộng hóa trị thông thường và 1 liên kết cho–nhận $\\text{N} \\to \\text{H}^+$.",
            },
            {
                "prompt_markdown": "Liên kết đôi giữa hai nguyên tử carbon ($\text{C=C}$) được tạo thành từ:",
                "options": ["2 liên kết $\\sigma$", "2 liên kết $\\pi$", "1 liên kết $\\sigma$ và 1 liên kết $\\pi$", "1 liên kết ion và 1 liên kết $\\sigma$"],
                "correct_index": 2,
                "explanation_markdown": "Liên kết đôi luôn gồm 1 liên kết $\\sigma$ (xen phủ trục) và 1 liên kết $\\pi$ (xen phủ bên).",
            },
        ],
    },
    {
        "id": "chem-10-cd-3",
        "subject_id": "chemistry",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chủ đề 4 & 5: Phản ứng oxi hóa – khử & Năng lượng hóa học",
        "title": "Số oxi hóa, Thăng bằng e & Nhiệt phản ứng",
        "summary": "4 quy tắc xác định số oxi hóa và cân bằng phản ứng oxi hóa - khử phức tạp.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 12,
        "theory_markdown": """### I. Mục tiêu bài học (Chuẩn giảng dạy)
- Áp dụng chính xác **4 quy tắc xác định số oxi hóa** cho mọi nguyên tử trong đơn chất, phân tử và ion đa nguyên tử.
- Phân biệt rõ chất khử (nhường e, số oxi hóa tăng) và chất oxi hóa (nhận e, số oxi hóa giảm).
- Cân bằng thành thạo phương trình oxi hóa – khử bằng **phương pháp thăng bằng electron** (4 bước chuẩn).

### II. Nội dung Lý thuyết trọng tâm

#### 1. 4 Quy tắc xác định Số oxi hóa
1. Trong **đơn chất**, số oxi hóa của nguyên tử luôn bằng **$0$**.
2. Trong **phân tử trung hòa**, tổng số oxi hóa của tất cả nguyên tử $= 0$; trong **ion đa nguyên tử**, tổng số oxi hóa $=$ điện tích ion.
3. Trong hầu hết hợp chất: $\\text{H}$ là $+1$ (trừ hydride kim loại như $\\text{NaH}$ là $-1$); $\\text{O}$ là $-2$ (trừ $\\text{H}_2\\text{O}_2$ là $-1$, $\\text{OF}_2$ là $+2$).
4. Kim loại kiềm (IA) luôn $+1$, kiềm thổ (IIA) luôn $+2$, $\\text{Al}$ luôn $+3$, Fluorine luôn $-1$.

#### 2. Quy trình 4 bước Thăng bằng Electron
- **Bước 1:** Xác định số oxi hóa các nguyên tố thay đổi, chỉ rõ chất khử và chất oxi hóa (**Khử cho – O nhận**).
- **Bước 2:** Viết quá trình oxi hóa (nhường e) và quá trình khử (nhận e).
- **Bước 3:** Tìm hệ số thích hợp sao cho **Tổng số e nhường = Tổng số e nhận**.
- **Bước 4:** Đặt hệ số vào phương trình, cân bằng kim loại $\\to$ gốc acid/phi kim $\\to$ $\\text{H}$ $\\to$ kiểm tra $\\text{O}$.

### III. Ví dụ minh họa & Lưu ý sư phạm
**Ví dụ:** Cân bằng phản ứng: $\\text{Cu} + \\text{HNO}_3 \\to \\text{Cu(NO}_3)_2 + \\text{NO}\\uparrow + \\text{H}_2\\text{O}$.
*Giải:*
- $\\stackrel{0}{\\text{Cu}} \\to \\stackrel{+2}{\\text{Cu}} + 2\\text{e}$ (nhân $3$)
- $\\stackrel{+5}{\\text{N}} + 3\\text{e} \\to \\stackrel{+2}{\\text{N}}$ (nhân $2$)
Cân bằng xong: $3\\text{Cu} + 8\\text{HNO}_3 \\to 3\\text{Cu(NO}_3)_2 + 2\\text{NO}\\uparrow + 4\\text{H}_2\\text{O}$.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 10)",
                "prompt_markdown": "Xác định số oxi hóa của nguyên tử Mn trong $\\text{KMnO}_4$, $\\text{MnO}_2$ và Cr trong $\\text{K}_2\\text{Cr}_2\\text{O}_7$.",
                "hint_markdown": "Áp dụng tổng số oxi hóa bằng $0$, với $\\text{K} = +1, \\text{O} = -2$.",
                "solution_markdown": "Trong $\\text{KMnO}_4$: $\\text{Mn} = +7$; trong $\\text{MnO}_2$: $\\text{Mn} = +4$; trong $\\text{K}_2\\text{Cr}_2\\text{O}_7$: $\\text{Cr} = +6$.",
            },
            {
                "source_label": "Cơ bản · Bài 2 (Hóa 10)",
                "prompt_markdown": "Cân bằng phản ứng sau theo phương pháp thăng bằng electron và tính tổng hệ số các chất trong phương trình: $\\text{FeS}_2 + \\text{O}_2 \\xrightarrow{t^0} \\text{Fe}_2\\text{O}_3 + \\text{SO}_2$.",
                "hint_markdown": "Coi cả phân tử $\\text{FeS}_2$ có tổng số oxi hóa $0$ chuyển lên $\\text{Fe}^{+3}$ và $2\\text{S}^{+4}$ nhường $11\\text{e}$.",
                "solution_markdown": "$4\\text{FeS}_2 + 11\\text{O}_2 \\xrightarrow{t^0} 2\\text{Fe}_2\\text{O}_3 + 8\\text{SO}_2$. Tổng hệ số $= 4 + 11 + 2 + 8 = 25$.",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Số oxi hóa của S trong phân tử $\\text{H}_2\\text{SO}_4$ là:",
                "options": ["$+2$", "$+4$", "$+6$", "$-2$"],
                "correct_index": 2,
                "explanation_markdown": "$2(+1) + x + 4(-2) = 0 \\implies x = +6$.",
            },
            {
                "prompt_markdown": "Trong phản ứng $3\\text{Cu} + 8\\text{HNO}_3 \\to 3\\text{Cu(NO}_3)_2 + 2\\text{NO} + 4\\text{H}_2\\text{O}$, tỉ lệ số phân tử $\\text{HNO}_3$ đóng vai trò **chất oxi hóa** trên tổng số phân tử $\\text{HNO}_3$ tham gia phản ứng là:",
                "options": ["$2 : 8$ ($1:4$)", "$6 : 8$ ($3:4$)", "$3 : 8$", "$1 : 2$"],
                "correct_index": 0,
                "explanation_markdown": "Trong $8$ phân tử $\\text{HNO}_3$, chỉ có $2$ phân tử bị khử thành $\\text{NO}$, $6$ phân tử còn lại tạo muối nitrate.",
            },
        ],
    },
    {
        "id": "chem-10-cd-4",
        "subject_id": "chemistry",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chủ đề 6 & 7: Tốc độ phản ứng & Nhóm Halogen",
        "title": "Đơn chất Halogen & Nhận biết ion Halide",
        "summary": "Điều chế Cl2 trong phòng thí nghiệm & công nghiệp, nước Javel và nhận biết F-, Cl-, Br-, I-.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 13,
        "theory_markdown": """### I. Mục tiêu bài học (Chuẩn giảng dạy)
- Nắm vững tính chất hóa học đặc trưng của nhóm **Halogen ($\\text{F}_2, \\text{Cl}_2, \\text{Br}_2, \\text{I}_2$)** (tính oxi hóa mạnh, giảm dần từ F đến I).
- Biết quy trình **điều chế khí $\\text{Cl}_2$** trong phòng thí nghiệm và trong công nghiệp (điện phân dung dịch $\\text{NaCl}$ có màng ngăn).
- Phân biệt được các ion halide ($\text{F}^-, \\text{Cl}^-, \\text{Br}^-, \\text{I}^-$) bằng dung dịch $\\text{AgNO}_3$.

### II. Nội dung Lý thuyết trọng tâm

#### 1. Xu hướng biến đổi & Phản ứng của Đơn chất Halogen
- Tính oxi hóa giảm dần: $\\text{F}_2 > \\text{Cl}_2 > \\text{Br}_2 > \\text{I}_2$ (halogen mạnh đẩy halogen yếu ra khỏi dung dịch muối: $\\text{Cl}_2 + 2\\text{NaBr} \\to 2\\text{NaCl} + \\text{Br}_2$).
- **Phản ứng với kiềm (tạo nước Javel):** $\\text{Cl}_2 + 2\\text{NaOH} \\xrightarrow{t^0\\text{ thường}} \\text{NaCl} + \\text{NaClO} + \\text{H}_2\\text{O}$.
- Nước Javel ($\text{NaClO}$) và Clorua vôi ($\text{CaOCl}_2$) có tính oxi hóa mạnh $\\implies$ dùng tẩy trắng, khử trùng.

#### 2. Điều chế Chlorine ($\\text{Cl}_2$)
| Quy mô | Nguyên liệu & Phương trình | Lưu ý kỹ thuật |
|---|---|---|
| **Phòng thí nghiệm** | $\\text{MnO}_2 + 4\\text{HCl đặc} \\xrightarrow{t^0} \\text{MnCl}_2 + \\text{Cl}_2\\uparrow + 2\\text{H}_2\\text{O}$ (hoặc dùng $\\text{KMnO}_4$ không cần đun) | Thu $\\text{Cl}_2$ bằng cách đẩy không khí ngửa bình; dẫn qua $\\text{NaCl}$ bão hòa giữ $\\text{HCl}$, $\\text{H}_2\\text{SO}_4$ đặc làm khô |
| **Công nghiệp** | $2\\text{NaCl} + 2\\text{H}_2\\text{O} \\xrightarrow{\\text{đpdd có màng ngăn}} 2\\text{NaOH} + \\text{H}_2\\uparrow + \\text{Cl}_2\\uparrow$ | Màng ngăn xốp ngăn không cho $\\text{Cl}_2$ tác dụng $\\text{NaOH}$ tạo nước Javel |

### III. Ví dụ minh họa & Lưu ý sư phạm
**Ví dụ:** Sục khí $\\text{Cl}_2$ dư vào dung dịch $\\text{KI}$ có chứa vài giọt hồ tinh bột. Nêu hiện tượng và viết phương trình.
*Giải:*
Dung dịch chuyển sang màu **xanh tím** do $\\text{Cl}_2 + 2\\text{KI} \\to 2\\text{KCl} + \\text{I}_2$, và $\\text{I}_2$ tạo hợp chất màu xanh tím với hồ tinh bột.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 10)",
                "prompt_markdown": "Phân biệt 3 dung dịch không màu mất nhãn: $\\text{NaCl}, \\text{NaBr}, \\text{NaI}$.",
                "hint_markdown": "Dùng một thuốc thử duy nhất là dung dịch $\\text{AgNO}_3$.",
                "solution_markdown": "Nhỏ dung dịch $\\text{AgNO}_3$ vào 3 mẫu: kết tủa trắng là $\\text{NaCl}$ ($\\text{AgCl}$), vàng nhạt là $\\text{NaBr}$ ($\\text{AgBr}$), vàng đậm là $\\text{NaI}$ ($\\text{AgI}$).",
            },
            {
                "source_label": "Cơ bản · Bài 2 (Hóa 10)",
                "prompt_markdown": "Trong phòng thí nghiệm, cho $17{,}4\\text{ g}$ $\\text{MnO}_2$ ($M=87$) tác dụng hoàn toàn với lượng dư dung dịch $\\text{HCl}$ đặc, đun nóng. Tính thể tích khí $\\text{Cl}_2$ thu được ở điều kiện chuẩn ($24{,}79\\text{ L/mol}$).",
                "hint_markdown": "$n_{\\text{Cl}_2} = n_{\\text{MnO}_2}$.",
                "solution_markdown": "$n_{\\text{MnO}_2} = \\frac{17{,}4}{87} = 0{,}2\\text{ mol} \\implies V_{\\text{Cl}_2} = 0{,}2 \\cdot 24{,}79 = 4{,}958\\text{ L}$.",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Trong phản ứng $\\text{Cl}_2 + 2\\text{NaOH} \\to \\text{NaCl} + \\text{NaClO} + \\text{H}_2\\text{O}$, khí $\\text{Cl}_2$ đóng vai trò:",
                "options": ["Chỉ là chất oxi hóa", "Chỉ là chất khử", "Vừa là chất oxi hóa, vừa là chất khử", "Chất xúc tác"],
                "correct_index": 2,
                "explanation_markdown": "$\\text{Cl}_2^0$ vừa giảm xuống $-1$ (trong $\\text{NaCl}$) vừa tăng lên $+1$ (trong $\\text{NaClO}$).",
            },
            {
                "prompt_markdown": "Trong thí nghiệm điều chế $\\text{Cl}_2$ từ $\\text{MnO}_2$ và $\\text{HCl}$ đặc, bông tẩm dung dịch nào được nút ở miệng bình thu để ngăn khí $\\text{Cl}_2$ độc thoát ra?",
                "options": ["Nước cất", "Dung dịch $\\text{NaCl}$", "Dung dịch $\\text{NaOH}$", "Dung dịch $\\text{H}_2\\text{SO}_4$"],
                "correct_index": 2,
                "explanation_markdown": "$\\text{NaOH}$ phản ứng nhanh với $\\text{Cl}_2$ dư tạo muối không bay hơi, giữ an toàn phòng thí nghiệm.",
            },
        ],
    },

    # =========================================================================
    # HÓA HỌC LỚP 11 (GDPT 2018, GDPT 2018, CD) — GIÁO ÁN ĐẦY ĐỦ + LAB CHUẨN ĐỘ
    # =========================================================================
    {
        "id": "chem-11-kntt-1",
        "subject_id": "chemistry",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương I: Cân bằng hóa học",
        "title": "Cân bằng hóa học, Hằng số KC & Nguyên lí Le Chatelier",
        "summary": "Phản ứng thuận nghịch, hằng số cân bằng KC và 3 yếu tố làm chuyển dịch cân bằng (T, P, C).",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 10,
        "theory_markdown": """### I. Mục tiêu bài học
- Viết được biểu thức hằng số cân bằng $K_C$ (chỉ gồm chất khí và chất tan, **không** đưa chất rắn vào biểu thức!).
- Vận dụng nguyên lí chuyển dịch cân bằng Le Chatelier cho quá trình tổng hợp $\\text{NH}_3$ và sản xuất $\\text{H}_2\\text{SO}_4$.

### II. Nguyên lí Chuyển dịch cân bằng Le Chatelier
| Tác động vào hệ cân bằng | Chiều chuyển dịch cân bằng |
| :--- | :--- |
| **Tăng nồng độ** một chất | Chuyển dịch theo chiều **làm giảm** nồng độ chất đó |
| **Tăng nhiệt độ** ($T$) | Chuyển dịch theo chiều **thu nhiệt** ($\\Delta H > 0$) |
| **Tăng áp suất** ($P$) | Chuyển dịch theo chiều **giảm số mol khí** |
| **Thêm chất xúc tác** | **Không** làm chuyển dịch cân bằng (chỉ giúp nhanh đạt cân bằng) |

- **Hằng số cân bằng $K_C$:** Với $aA + bB \\rightleftharpoons cC + dD$: $K_C = \\frac{[C]^c [D]^d}{[A]^a [B]^b}$ ($K_C$ **chỉ phụ thuộc nhiệt độ**).""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 11)",
                "prompt_markdown": "Cho cân bằng: $\\text{N}_2(g) + 3\\text{H}_2(g) \\rightleftharpoons 2\\text{NH}_3(g)$ ($\\Delta_r H = -92\\text{ kJ}$). Khi tăng áp suất và hạ nhiệt độ vừa phải, cân bằng chuyển dịch theo chiều nào?",
                "hint_markdown": "Vế trái có $4\\text{ mol}$ khí, vế phải có $2\\text{ mol}$ khí; chiều thuận tỏa nhiệt.",
                "solution_markdown": "Tăng áp suất $\\to$ chiều giảm mol khí (chiều thuận). Hạ nhiệt độ $\\to$ chiều tỏa nhiệt (chiều thuận). Cả hai đều làm tăng hiệu suất tạo $\\text{NH}_3$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Yếu tố nào sau đây **không** làm chuyển dịch cân bằng hóa học?",
                "options": ["Nhiệt độ", "Áp suất", "Nồng độ", "Chất xúc tác"],
                "correct_index": 3,
                "explanation_markdown": "Chất xúc tác làm tăng tốc độ phản ứng thuận và nghịch như nhau nên không làm chuyển dịch cân bằng.",
            }
        ],
    },
    {
        "id": "chem-11-kntt-2",
        "subject_id": "chemistry",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương I: Cân bằng hóa học",
        "title": "Thuyết Brønsted–Lowry, pH & Chuẩn độ Acid – Base (Lab 2D)",
        "summary": "Thuyết acid-base cho/nhận H+, tính pH dung dịch và thực hành chuẩn độ HCl bằng NaOH (Lab 2D).",
        "sim_type": "acid_base_titration",
        "sim_config": {"acidConc": 0.1, "acidVol": 25, "baseConc": 0.1, "indicator": "phenolphthalein"},
        "sort_order": 11,
        "theory_markdown": """### I. Mục tiêu bài học
- Nhận biết acid (cho $\\text{H}^+$) và base (nhận $\\text{H}^+$) theo thuyết Brønsted – Lowry; giải thích môi trường của muối thủy phân.
- Tính được $\\text{pH}$ dung dịch acid/base mạnh và thực hiện đúng thao tác **chuẩn độ Acid – Base** trên Lab 2D.

### II. Công thức pH & Bảng Chất chỉ thị
- **Tích số ion của nước ($25^\\circ\\text{C}$):** $[\\text{H}^+][\\text{OH}^-] = 10^{-14} \\implies \\text{pH} + \\text{pOH} = 14$.
- $\\text{pH} = -\\log[\\text{H}^+]$ ($\\text{pH} < 7$: acid; $\\text{pH} = 7$: trung tính; $\\text{pH} > 7$: base).
- **Công thức chuẩn độ tại điểm tương đương:** $C_a \\cdot V_a = C_b \\cdot V_b$.

| Chất chỉ thị | Môi trường Acid | Khoảng đổi màu | Môi trường Base |
| :--- | :--- | :--- | :--- |
| **Phenolphthalein** | Không màu | $\\text{pH } 8{,}2 - 10{,}0$ | Hồng / Đỏ tím |
| **Quỳ tím (Litmus)** | Đỏ | $\\text{pH } 5{,}0 - 8{,}0$ | Xanh |
| **Methyl da cam** | Đỏ | $\\text{pH } 3{,}1 - 4{,}4$ | Vàng |""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 11)",
                "prompt_markdown": "Chuẩn độ $25\\text{ mL}$ dung dịch $\\text{HCl}\\;0{,}10\\text{ M}$ bằng dung dịch chuẩn $\\text{NaOH}\\;0{,}10\\text{ M}$ dùng chỉ thị Phenolphthalein. Tính thể tích $\\text{NaOH}$ tại điểm tương đương và quan sát sự đổi màu trên Lab.",
                "hint_markdown": "Bấm **Nạp số liệu vào Lab** và nhỏ từ từ đến $25{,}0\\text{ mL}$ (sau đó nhấn `+0.1 mL`) để thấy pH nhảy vọt.",
                "solution_markdown": "$V_{\\text{NaOH}} = \\frac{0{,}10 \\cdot 25}{0{,}10} = 25{,}0\\text{ mL}$. Qua $25{,}0\\text{ mL}$, $\\text{pH}$ tăng vọt qua $8{,}2$ làm dung dịch hóa hồng bền.",
                "lab_params": {"acidConc": 0.1, "acidVol": 25, "baseConc": 0.1, "indicator": "phenolphthalein"},
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Dung dịch $\\text{NaOH}$ nồng độ $0{,}01\\text{ M}$ ở $25^\\circ\\text{C}$ có giá trị $\\text{pH}$ bằng:",
                "options": ["$2$", "$12$", "$13$", "$7$"],
                "correct_index": 1,
                "explanation_markdown": "$[\\text{OH}^-] = 10^{-2}\\text{ M} \\implies \\text{pOH} = 2 \\implies \\text{pH} = 14 - 2 = 12$.",
            }
        ],
    },
    {
        "id": "chem-11-kntt-3",
        "subject_id": "chemistry",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương II: Nitrogen – Sulfur",
        "title": "Nitrogen, Ammonia, Nitric Acid & Sulfuric Acid",
        "summary": "Tính trơ của N₂, tính base/khử của NH₃, tính oxi hóa mạnh của HNO₃ và H₂SO₄ đặc.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 12,
        "theory_markdown": """### I. Mục tiêu bài học
- Giải thích tính trơ của khí $\\text{N}_2$ ở nhiệt độ thường (do liên kết ba $\\text{N}\\equiv\\text{N}$ có năng lượng liên kết $945\\text{ kJ/mol}$).
- Phân biệt tính chất của $\\text{H}_2\\text{SO}_4$ loãng (tính acid) và $\\text{H}_2\\text{SO}_4$ đặc (oxi hóa mạnh + háo nước), lưu ý $\\text{Fe, Al, Cr}$ bị **thụ động** trong $\\text{HNO}_3$ đặc nguội và $\\text{H}_2\\text{SO}_4$ đặc nguội.

### II. Các Phản ứng Trọng tâm
- **Tổng hợp Ammonia (Haber–Bosch):** $\\text{N}_2(g) + 3\\text{H}_2(g) \\xrightleftharpoons{\\text{Fe}, t^0, p} 2\\text{NH}_3(g)$.
- **Kim loại + $\\text{HNO}_3$ / $\\text{H}_2\\text{SO}_4$ đặc:** Không giải phóng $\\text{H}_2$ mà tạo sản phẩm khử ($\\text{NO}_2, \\text{NO}, \\text{N}_2\\text{O}, \\text{N}_2$ hoặc $\\text{SO}_2$).""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 11)",
                "prompt_markdown": "Cho $6{,}4\\text{ g}$ đồng ($\text{Cu} = 64$) tác dụng hoàn toàn với dung dịch $\\text{H}_2\\text{SO}_4$ đặc, nóng dư. Tính thể tích khí $\\text{SO}_2$ thu được ở điều kiện chuẩn ($24{,}79\\text{ L/mol}$).",
                "hint_markdown": "Bảo toàn electron: $2\\cdot n_{\\text{Cu}} = 2\\cdot n_{\\text{SO}_2}$.",
                "solution_markdown": "$n_{\\text{Cu}} = 0{,}1\\text{ mol} \\implies n_{\\text{SO}_2} = 0{,}1\\text{ mol} \\implies V_{\\text{SO}_2} = 2{,}479\\text{ L}$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Kim loại nào sau đây **bị thụ động** trong dung dịch $\\text{HNO}_3$ đặc, nguội?",
                "options": ["$\\text{Cu}$", "$\\text{Zn}$", "$\\text{Al}$", "$\\text{Mg}$"],
                "correct_index": 2,
                "explanation_markdown": "Ba kim loại $\\text{Al, Fe, Cr}$ bị thụ động hóa trong $\\text{HNO}_3$ đặc nguội và $\\text{H}_2\\text{SO}_4$ đặc nguội.",
            }
        ],
    },
    {
        "id": "chem-11-kntt-4",
        "subject_id": "chemistry",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương IV & V: Đại cương Hóa hữu cơ & Hydrocarbon",
        "title": "Alkane, Alkene, Alkyne & Arene (Hydrocarbon thơm)",
        "summary": "Danh pháp IUPAC, đồng phân hình học cis-trans, quy tắc Markovnikov và phản ứng vòng benzene.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 13,
        "theory_markdown": """### I. Mục tiêu bài học
- Gọi tên đúng theo danh pháp thay thế IUPAC và xác định đồng phân hình học *cis–trans* của alkene.
- Phân biệt phản ứng đặc trưng của từng loại hydrocarbon bằng thuốc thử hóa học.

### II. Bảng Tổng hợp Hydrocarbon
| Loại HC | Công thức chung | Phản ứng đặc trưng / Thuốc thử nhận biết |
| :--- | :--- | :--- |
| **Alkane** | $\\text{C}_n\\text{H}_{2n+2}$ ($n \\ge 1$) | Phản ứng thế halogen (ánh sáng), cracking |
| **Alkene** | $\\text{C}_n\\text{H}_{2n}$ ($n \\ge 2$) | Làm mất màu nước $\\text{Br}_2$, $\\text{KMnO}_4$; cộng **Markovnikov** |
| **Alk-1-yne** | $\\text{C}_n\\text{H}_{2n-2}$ ($n \\ge 2$) | Tác dụng $\\text{AgNO}_3/\\text{NH}_3$ tạo kết tủa **vàng nhạt** ($\\text{R-C}\\equiv\\text{CAg}\\downarrow$) |
| **Arene** | $\\text{C}_n\\text{H}_{2n-6}$ ($n \\ge 6$) | Thế vào vòng (xúc tác $\\text{FeBr}_3$); oxi hóa nhánh alkyl bằng $\\text{KMnO}_4$ đun nóng |""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 11)",
                "prompt_markdown": "Phân biệt 3 khí không màu: ethane ($\text{C}_2\\text{H}_6$), ethylene ($\text{C}_2\\text{H}_4$) và acetylene ($\text{C}_2\\text{H}_2$).",
                "hint_markdown": "Dùng dung dịch $\\text{AgNO}_3/\\text{NH}_3$ nhận biết $\\text{C}_2\\text{H}_2$ trước, sau đó dùng nước bromine.",
                "solution_markdown": "1. Dẫn qua $\\text{AgNO}_3/\\text{NH}_3$: tạo kết tủa vàng nhạt $\\text{Ag}_2\\text{C}_2\\downarrow$ là $\\text{C}_2\\text{H}_2$.\n2. Hai khí còn lại dẫn qua nước $\\text{Br}_2$: làm mất màu nước bromine là $\\text{C}_2\\text{H}_4$; không hiện tượng là $\\text{C}_2\\text{H}_6$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Sản phẩm **chính** khi cho propene ($\text{CH}_3-\\text{CH}=\\text{CH}_2$) tác dụng với $\\text{HBr}$ theo quy tắc Markovnikov là:",
                "options": ["$\\text{CH}_3-\\text{CH}_2-\\text{CH}_2\\text{Br}$", "$\\text{CH}_3-\\text{CHBr}-\\text{CH}_3$", "$\\text{CH}_2\\text{Br}-\\text{CH}=\\text{CH}_2$", "$\\text{CH}_3-\\text{CBr}=\\text{CH}_2$"],
                "correct_index": 1,
                "explanation_markdown": "Nguyên tử H ưu tiên cộng vào C bậc thấp hơn (nhiều H hơn, tức $=\\text{CH}_2$), còn Br cộng vào $-\\text{CH}=$ tạo sản phẩm chính 2-bromopropane.",
            }
        ],
    },
    # GDPT 2018 & CD Hóa 11 (giữ Lab Chuẩn độ cho Chương 1)
    {
        "id": "chem-11-ctst-1",
        "subject_id": "chemistry",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương 1: Cân bằng hóa học",
        "title": "Sự điện li, pH dung dịch & Thực hành Chuẩn độ Acid – Base (Lab 2D)",
        "summary": "Chất điện li mạnh/yếu, thang pH và kỹ thuật chuẩn độ thể tích bằng Lab 2D.",
        "sim_type": "acid_base_titration",
        "sim_config": {"acidConc": 0.15, "acidVol": 20, "baseConc": 0.1, "indicator": "methyl_orange"},
        "sort_order": 10,
        "theory_markdown": """### I. Mục tiêu bài học (Chuẩn giảng dạy)
- Phân biệt rõ **chất điện li mạnh**, **chất điện li yếu** và **chất không điện li**; viết đúng phương trình điện li.
- Định nghĩa được $\\text{pH} = -\\log[\\text{H}^+]$, sử dụng thành thạo thang pH đánh giá môi trường acid, trung tính, kiềm.
- Thực hành thành thạo quy trình **chuẩn độ acid – base** và chọn chất chỉ thị màu phù hợp trên Lab 2D.

### II. Nội dung Lý thuyết trọng tâm

#### 1. Sự điện li & Thuyết Brønsted – Lowry
| Phân loại | Bản chất phân li trong nước | Ví dụ tiêu biểu |
|---|---|---|
| **Chất điện li mạnh** ($\to$) | Phân li **hoàn toàn** thành ion | Acid mạnh ($\text{HCl, HNO}_3, \\text{H}_2\\text{SO}_4$); Base mạnh ($\text{NaOH, KOH, Ba(OH)}_2$); hầu hết muối |
| **Chất điện li yếu** ($\rightleftharpoons$) | Phân li **một phần** thành ion | Acid yếu ($\text{CH}_3\\text{COOH, HF, HClO, H}_2\\text{CO}_3$); Base yếu ($\text{NH}_3$) |
| **Chất không điện li** | Không phân li thành ion | Saccharose, glucose, ethanol, benzene |

- **Thuyết Brønsted – Lowry:** Acid là chất **cho proton $\\text{H}^+$**, Base là chất **nhận proton $\\text{H}^+$** (VD: $\\text{CH}_3\\text{COO}^- + \\text{H}_2\\text{O} \\rightleftharpoons \\text{CH}_3\\text{COOH} + \\text{OH}^-$ nên $\\text{CH}_3\\text{COO}^-$ là base).

#### 2. Tích số ion của nước, pH & Chỉ thị màu
- Ở $25^\\circ\\text{C}$: $K_w = [\\text{H}^+][\\text{OH}^-] = 10^{-14}$.
- $\\text{pH} = -\\log[\\text{H}^+] \\implies [\\text{H}^+] = 10^{-\\text{pH}}$; $\\text{pH} + \\text{pOH} = 14$.
- **Chuẩn độ Acid – Base:** Tại điểm tương đương ($n_{\\text{H}^+} = n_{\\text{OH}^-}$):
$$C_a V_a = C_b V_b \\quad (\\text{với acid/base đơn chức})$$

### III. Ví dụ minh họa & Lưu ý sư phạm
**Ví dụ:** Tính $\\text{pH}$ của dung dịch $\\text{Ba(OH)}_2\\;0{,}005\\text{ M}$ ở $25^\\circ\\text{C}$.
*Giải:*
$\\text{Ba(OH)}_2 \\to \\text{Ba}^{2+} + 2\\text{OH}^- \\implies [\\text{OH}^-] = 2 \\cdot 0{,}005 = 0{,}01 = 10^{-2}\\text{ M}$.
$$\\text{pOH} = 2 \\implies \\text{pH} = 14 - 2 = 12$$
> 💡 **Lưu ý giảng dạy:** Khi chuẩn độ $\\text{HCl}$ bằng $\\text{NaOH}$ trên Lab 2D bên phải, bước nhảy pH rất rộng ($\\text{pH} \\approx 3{,}3 \\to 10{,}7$) nên dùng được cả Methyl da cam, Quỳ tím lẫn Phenolphthalein!""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 11)",
                "prompt_markdown": "Chuẩn độ $20\\text{ mL}$ dung dịch $\\text{HCl}\\;0{,}15\\text{ M}$ bằng dung dịch $\\text{NaOH}\\;0{,}10\\text{ M}$. Tính thể tích $\\text{NaOH}$ cần dùng để đạt điểm tương đương.",
                "hint_markdown": "Nạp số liệu vào Lab 2D để thực hiện nhỏ giọt kiểm chứng.",
                "solution_markdown": "$V_{\\text{NaOH}} = \\frac{0{,}15 \\cdot 20}{0{,}10} = 30{,}0\\text{ mL}$.",
                "lab_params": {"acidConc": 0.15, "acidVol": 20, "baseConc": 0.1, "indicator": "methyl_orange"},
            },
            {
                "source_label": "Cơ bản · Bài 2 (Hóa 11)",
                "prompt_markdown": "Trộn $100\\text{ mL}$ dung dịch $\\text{HCl}\\;0{,}03\\text{ M}$ với $100\\text{ mL}$ dung dịch $\\text{NaOH}\\;0{,}01\\text{ M}$. Tính $\\text{pH}$ của dung dịch thu được sau phản ứng.",
                "hint_markdown": "Tính $n_{\\text{H}^+}$ dư, chia cho tổng thể tích $0{,}2\\text{ L}$.",
                "solution_markdown": "$n_{\\text{H}^+} = 0{,}003$, $n_{\\text{OH}^-} = 0{,}001 \\implies n_{\\text{H}^+\\text{ dư}} = 0{,}002\\text{ mol}$. $[\\text{H}^+] = \\frac{0{,}002}{0{,}2} = 0{,}01\\text{ M} \\implies \\text{pH} = 2$.",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Chất nào sau đây là chất **điện li yếu**?",
                "options": ["$\\text{NaCl}$", "$\\text{HCl}$", "$\\text{CH}_3\\text{COOH}$", "$\\text{KOH}$"],
                "correct_index": 2,
                "explanation_markdown": "Acetic acid $\\text{CH}_3\\text{COOH}$ phân li một phần trong nước nên là chất điện li yếu.",
            },
            {
                "prompt_markdown": "Dung dịch $\\text{H}_2\\text{SO}_4\\;0{,}005\\text{ M}$ ở $25^\\circ\\text{C}$ có giá trị $\\text{pH}$ bằng bao nhiêu?",
                "options": ["$2{,}3$", "$2{,}0$", "$3{,}0$", "$12{,}0$"],
                "correct_index": 1,
                "explanation_markdown": "$[\\text{H}^+] = 2 \\cdot 0{,}005 = 0{,}01 = 10^{-2}\\text{ M} \\implies \\text{pH} = 2$.",
            },
        ],
    },
    {
        "id": "chem-11-ctst-2",
        "subject_id": "chemistry",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương 2: Nitrogen và Sulfur",
        "title": "Ammonia, Muối Ammonium & Hiện tượng phú dưỡng",
        "summary": "Nhận biết ion NH₄⁺, tác hại mưa acid và hiện tượng phú dưỡng nguồn nước.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 11,
        "theory_markdown": """### I. Mục tiêu bài học (Chuẩn giảng dạy)
- Giải thích được cấu tạo phân tử **Ammonia ($\\text{NH}_3$)**, tính base yếu và tính khử của $\\text{NH}_3$.
- Trình bày quy trình tổng hợp ammonia theo phương pháp **Haber – Bosch** và phân tích nguyên lý chuyển dịch cân bằng.
- Nhận biết ion **ammonium ($\\text{NH}_4^+$)** và giải thích nguyên nhân, hậu quả của **mưa acid** và **hiện tượng phú dưỡng**.

### II. Nội dung Lý thuyết trọng tâm

#### 1. Ammonia ($\\text{NH}_3$) & Tổng hợp công nghiệp
- Phân tử $\\text{NH}_3$ có dạng chóp tam giác, còn **1 cặp electron tự do** trên N nên dễ nhận $\\text{H}^+$ (tính base yếu: làm **xanh quỳ tím ẩm**, kết tủa nhiều hydroxide kim loại như $\\text{Al(OH)}_3, \\text{Fe(OH)}_3$; riêng với $\\text{Cu(OH)}_2$ tạo phức xanh lam tan được!).
- **Cân bằng Haber – Bosch:**
$$\\text{N}_2(g) + 3\\text{H}_2(g) \\xrightleftharpoons{450^\\circ\\text{C}, 200\\text{ bar}, \\text{Fe}} 2\\text{NH}_3(g) \\quad \\Delta_r H_{298}^0 = -91{,}8\\text{ kJ}$$

#### 2. Muối Ammonium ($\\text{NH}_4^+$) & Môi trường
- **Nhận biết ion $\\text{NH}_4^+$:** Đun nhẹ với dung dịch kiềm thấy thoát ra khí mùi khai làm **xanh giấy quỳ ẩm**:
$$\\text{NH}_4^+ + \\text{OH}^- \\xrightarrow{t^0} \\text{NH}_3\\uparrow + \\text{H}_2\\text{O}$$
- **Nhiệt phân muối ammonium:** $\\text{NH}_4\\text{Cl} \\xrightarrow{t^0} \\text{NH}_3 + \\text{HCl}$; $\\text{NH}_4\\text{HCO}_3 \\xrightarrow{t^0} \\text{NH}_3 + \\text{CO}_2 + \\text{H}_2\\text{O}$ (dùng làm bột nở).
- **Hiện tượng phú dưỡng:** Dư thừa hợp chất chứa **Nitrogen (N) và Phosphorus (P)** (từ phân bón hóa học, nước thải sinh hoạt) đổ vào ao hồ làm tảo nở hoa dày đặc, che ánh sáng và làm giảm mạnh oxygen hòa tan, gây chết cá và sinh vật thủy sinh.

### III. Ví dụ minh họa & Lưu ý sư phạm
**Ví dụ:** Nhỏ từ từ dung dịch $\\text{NH}_3$ đến dư vào ống nghiệm chứa dung dịch $\\text{CuSO}_4$. Nêu hiện tượng quan sát được.
*Giải:* Ban đầu xuất hiện **kết tủa xanh lam** $\\text{Cu(OH)}_2$, sau đó kết tủa **tan dần** tạo dung dịch màu **xanh thẫm** do tạo phức chất $[\\text{Cu(NH}_3)_4]^{2+}$.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 11)",
                "prompt_markdown": "Viết phương trình ion rút gọn khi nhỏ dung dịch $\\text{NaOH}$ vào ống nghiệm chứa $\\text{NH}_4\\text{Cl}$ và đun nhẹ.",
                "hint_markdown": "Ion $\\text{NH}_4^+$ tác dụng với $\\text{OH}^-$ sinh ra khí $\\text{NH}_3$ và nước.",
                "solution_markdown": "$\\text{NH}_4^+ + \\text{OH}^- \\xrightarrow{t^0} \\text{NH}_3\\uparrow + \\text{H}_2\\text{O}$.",
            },
            {
                "source_label": "Cơ bản · Bài 2 (Hóa 11)",
                "prompt_markdown": "Trình bày 2 biện pháp hạn chế hiện tượng phú dưỡng tại các ao, hồ nuôi trồng thủy sản.",
                "hint_markdown": "Kiểm soát nguồn thải N, P và tuần hoàn oxygen.",
                "solution_markdown": "1. Bón phân đạm, lân đúng liều lượng, tránh rửa trôi xuống ao hồ.\n2. Xử lý nước thải sinh hoạt, công nghiệp đạt chuẩn trước khi xả thải và khơi thông dòng chảy.",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Khí nào sau đây là nguyên nhân chính gây ra **mưa acid**?",
                "options": ["$\\text{N}_2$ và $\\text{O}_2$", "$\\text{SO}_2$ và $\\text{NO}_x$", "$\\text{CH}_4$ và $\\text{H}_2$", "$\\text{NH}_3$ và $\\text{He}$"],
                "correct_index": 1,
                "explanation_markdown": "Khí $\\text{SO}_2$ và $\\text{NO}_x$ oxi hóa trong khí quyển tạo $\\text{H}_2\\text{SO}_4$ và $\\text{HNO}_3$ gây mưa acid.",
            },
            {
                "prompt_markdown": "Hiện tượng phú dưỡng ao, hồ chủ yếu do sự tích tụ quá mức hợp chất của hai nguyên tố nào sau đây?",
                "options": ["C và H", "N và P", "S và Cl", "Fe và Cu"],
                "correct_index": 1,
                "explanation_markdown": "Các ion $\\text{NO}_3^-, \\text{NH}_4^+$ (N) và $\\text{PO}_4^{3-}$ (P) kích thích tảo sinh sôi quá mức gây phú dưỡng.",
            },
        ],
    },
    {
        "id": "chem-11-ctst-3",
        "subject_id": "chemistry",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương 3 & 4: Đại cương Hóa hữu cơ",
        "title": "Công thức phân tử, Phổ MS – IR & Đồng phân",
        "summary": "Đọc phổ khối lượng MS xác định M, phổ hồng ngoại IR nhận diện nhóm chức (-OH, C=O) và độ bất bão hòa k.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 12,
        "theory_markdown": """### I. Nội dung trọng tâm (Hóa học 11 — GDPT 2018)
- **Phổ khối lượng (MS):** Peak ion phân tử $[M^+]$ có giá trị $m/z$ lớn nhất thường cho biết **phân tử khối $M$**.
- **Phổ hồng ngoại (IR):** Tín hiệu tù rộng vùng $3200\\text{–}3600\\text{ cm}^{-1}$ đặc trưng cho nhóm $-\\text{OH}$; peak nhọn mạnh vùng $1700\\text{–}1750\\text{ cm}^{-1}$ đặc trưng cho nhóm $\\text{C}=\\text{O}$.
- **Độ bất bão hòa $k$** của $\\text{C}_x\\text{H}_y\\text{O}_z$: $k = \\frac{2x + 2 - y}{2}$ ($k$ bằng tổng số liên kết $\\pi$ + số vòng).""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 11)",
                "prompt_markdown": "Hợp chất hữu cơ X có công thức đơn giản nhất là $\\text{CH}_2\\text{O}$ và trên phổ MS có peak ion phân tử $[M^+] = 60$. Tìm CTPT của X.",
                "hint_markdown": "$M_X = 60 = n \\cdot (12 + 2 + 16) = 30n$.",
                "solution_markdown": "$n = 2 \\implies$ CTPT của X là $\\text{C}_2\\text{H}_4\\text{O}_2$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Peak hấp thụ mạnh và nhọn ở vùng số sóng khoảng $1710\\text{ cm}^{-1}$ trên phổ IR đặc trưng cho liên kết nào?",
                "options": ["$\\text{O–H}$ (alcohol)", "$\\text{C=O}$ (carbonyl)", "$\\text{C–H}$ (alkane)", "$\\text{N–H}$ (amine)"],
                "correct_index": 1,
                "explanation_markdown": "Nhóm $\\text{C=O}$ có peak hấp thụ rất đặc trưng ở vùng $1680\\text{–}1750\\text{ cm}^{-1}$.",
            }
        ],
    },
    {
        "id": "chem-11-ctst-4",
        "subject_id": "chemistry",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương 5 & 6: Dẫn xuất chứa Oxi",
        "title": "Alcohol, Phenol, Aldehyde & Carboxylic Acid",
        "summary": "So sánh tính acid phenol vs acetic acid, phản ứng tráng bạc Tollens và phản ứng với Na, NaOH, NaHCO₃.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 13,
        "theory_markdown": """### I. Bảng phân biệt Nhanh các Nhóm chức Oxi (Hóa 11)
| Thuốc thử | Alcohol ($\text{R-OH}$) | Phenol ($\text{C}_6\\text{H}_5\\text{OH}$) | Aldehyde ($\text{R-CHO}$) | Acid ($\text{R-COOH}$) |
| :--- | :--- | :--- | :--- | :--- |
| Kim loại $\\text{Na}$ | $\\text{H}_2\\uparrow$ | $\\text{H}_2\\uparrow$ | Không | $\\text{H}_2\\uparrow$ |
| $\\text{NaOH}$ | Không | Tan tạo muối | Không | Phản ứng tạo muối |
| $\\text{NaHCO}_3$ | Không | **Không** | Không | $\\text{CO}_2\\uparrow$ |
| $\\text{AgNO}_3/\\text{NH}_3$ | Không | Không | **Kết tủa Ag trắng** | Không (trừ $\\text{HCOOH}$) |
| Nước $\\text{Br}_2$ | Không | **Kết tủa trắng** | Mất màu (oxi hóa) | Không |""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 11)",
                "prompt_markdown": "Cho $4{,}4\\text{ g}$ acetaldehyde ($\text{CH}_3\\text{CHO}$) tác dụng hoàn toàn với lượng dư dung dịch $\\text{AgNO}_3/\\text{NH}_3$. Tính khối lượng bạc ($\text{Ag} = 108$) thu được.",
                "hint_markdown": "$1\\text{ mol CH}_3\\text{CHO} \\to 2\\text{ mol Ag}$.",
                "solution_markdown": "$n_{\\text{CH}_3\\text{CHO}} = \\frac{4{,}4}{44} = 0{,}1\\text{ mol} \\implies n_{\\text{Ag}} = 0{,}2\\text{ mol} \\implies m_{\\text{Ag}} = 21{,}6\\text{ g}$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Dung dịch chất nào sau đây làm quỳ tím chuyển sang màu **đỏ**?",
                "options": ["Ethanol ($\\text{C}_2\\text{H}_5\\text{OH}$)", "Phenol ($\\text{C}_6\\text{H}_5\\text{OH}$)", "Acetic acid ($\\text{CH}_3\\text{COOH}$)", "Acetaldehyde ($\\text{CH}_3\\text{CHO}$)"],
                "correct_index": 2,
                "explanation_markdown": "Phenol có tính acid rất yếu không làm đổi màu quỳ tím; chỉ có carboxylic acid như $\\text{CH}_3\\text{COOH}$ làm quỳ tím hóa đỏ.",
            }
        ],
    },
    {
        "id": "chem-11-cd-1",
        "subject_id": "chemistry",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chủ đề 1: Cân bằng hóa học",
        "title": "Cân bằng trong dung dịch nước, pH & Chuẩn độ (Lab 2D)",
        "summary": "Thủy phân muối (Al³⁺, Fe³⁺, CO₃²⁻), tính pH và thực hành chuẩn độ Acid-Base trên Lab 2D.",
        "sim_type": "acid_base_titration",
        "sim_config": {"acidConc": 0.1, "acidVol": 25, "baseConc": 0.15, "indicator": "litmus"},
        "sort_order": 10,
        "theory_markdown": """### I. Mục tiêu bài học (Chuẩn giảng dạy)
- Nắm vững khái niệm cân bằng ion trong dung dịch, giải thích được bản chất và dự đoán $\\text{pH}$ của **phản ứng thủy phân muối** ($\text{Al}^{3+}, \\text{Fe}^{3+}, \\text{NH}_4^+, \\text{CO}_3^{2-}, \\text{CH}_3\\text{COO}^-$).
- Tính thành thạo $\\text{pH}$ của dung dịch acid mạnh, base mạnh và dung dịch sau pha trộn.
- Thực hành chính xác kỹ thuật **chuẩn độ acid – base** với chỉ thị Quỳ tím trên Lab 2D.

### II. Nội dung Lý thuyết trọng tâm

#### 1. Thủy phân Muối trong nước
- **Quy tắc chung:** Muối của gốc nào mạnh thì môi trường nghiêng về phía đó; gốc yếu sẽ phản ứng với nước (thủy phân):

| Loại muối | Ví dụ tiêu biểu | Ion thủy phân & Phương trình | Môi trường / pH |
|---|---|---|---|
| **Acid mạnh + Base mạnh** | $\\text{NaCl, KNO}_3, \\text{Na}_2\\text{SO}_4$ | Không thủy phân | Trung tính ($\\text{pH} = 7$) |
| **Acid mạnh + Base yếu** | $\\text{NH}_4\\text{Cl, AlCl}_3, \\text{Fe(NO}_3)_3$ | $\\text{NH}_4^+ + \\text{H}_2\\text{O} \\rightleftharpoons \\text{NH}_3 + \\text{H}_3\\text{O}^+$ | **Acid ($\\text{pH} < 7$)**, quỳ hóa đỏ |
| **Acid yếu + Base mạnh** | $\\text{Na}_2\\text{CO}_3, \\text{CH}_3\\text{COONa}, \\text{K}_2\\text{S}$ | $\\text{CO}_3^{2-} + \\text{H}_2\\text{O} \\rightleftharpoons \\text{HCO}_3^- + \\text{OH}^-$ | **Base ($\\text{pH} > 7$)**, quỳ hóa xanh |

#### 2. pH & Phương pháp chuẩn độ Acid – Base
- **pH:** $\\text{pH} = -\\log[\\text{H}^+]$; ở $25^\\circ\\text{C}$: $\\text{pH} + \\text{pOH} = 14$.
- **Chuẩn độ:** Dùng dung dịch chuẩn biết trước nồng độ (VD $\\text{NaOH}$ trên buret) nhỏ từ từ vào dung dịch $\\text{HCl}$ trong bình tam giác có chất chỉ thị đến khi đổi màu bền tại điểm tương đương ($C_a V_a = C_b V_b$).

### III. Ví dụ minh họa & Lưu ý sư phạm
**Ví dụ:** Giải thích vì sao dung dịch phèn chua ($\text{KAl(SO}_4)_2\\cdot 12\\text{H}_2\\text{O}$) có $\\text{pH} < 7$ và có tác dụng làm trong nước đục.
*Giải:* Ion $\\text{Al}^{3+}$ bị thủy phân mạnh trong nước: $\\text{Al}^{3+} + 3\\text{H}_2\\text{O} \\rightleftharpoons \\text{Al(OH)}_3\\downarrow + 3\\text{H}^+$, tạo môi trường acid ($\\text{pH} < 7$) và kết tủa keo $\\text{Al(OH)}_3$ kéo theo chất bẩn lắng xuống đáy.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 11)",
                "prompt_markdown": "Chuẩn độ $25\\text{ mL}$ $\\text{HCl}\\;0{,}10\\text{ M}$ bằng dung dịch $\\text{NaOH}\\;0{,}15\\text{ M}$. Tính thể tích $\\text{NaOH}$ tại điểm tương đương.",
                "hint_markdown": "Nạp số liệu vào Lab 2D để quan sát Quỳ tím chuyển từ đỏ sang tím rồi xanh.",
                "solution_markdown": "$V_{\\text{NaOH}} = \\frac{25 \\cdot 0{,}10}{0{,}15} \\approx 16{,}67\\text{ mL}$.",
                "lab_params": {"acidConc": 0.1, "acidVol": 25, "baseConc": 0.15, "indicator": "litmus"},
            },
            {
                "source_label": "Cơ bản · Bài 2 (Hóa 11)",
                "prompt_markdown": "Cho 4 dung dịch có cùng nồng độ $0{,}1\\text{ M}$: $\\text{NaCl}, \\text{AlCl}_3, \\text{CH}_3\\text{COONa}, \\text{NaOH}$. Sắp xếp theo chiều **tăng dần giá trị pH**.",
                "hint_markdown": "Xác định tính acid/trung tính/kiềm yếu/kiềm mạnh của từng chất.",
                "solution_markdown": "Chiều tăng pH: $\\text{AlCl}_3$ ($\text{pH} < 7$) $< \\text{NaCl}$ ($\\text{pH} = 7$) $< \\text{CH}_3\\text{COONa}$ ($\\text{pH} > 7$) $< \\text{NaOH}$ (base mạnh).",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Dung dịch muối nào sau đây có $\\text{pH} > 7$ (làm quỳ tím hóa xanh)?",
                "options": ["$\\text{NaCl}$", "$\\text{NH}_4\\text{Cl}$", "$\\text{Na}_2\\text{CO}_3$", "$\\text{KNO}_3$"],
                "correct_index": 2,
                "explanation_markdown": "Ion $\\text{CO}_3^{2-}$ thủy phân tạo $\\text{OH}^-$ làm dung dịch có môi trường kiềm ($\\text{pH} > 7$).",
            },
            {
                "prompt_markdown": "Khi chuẩn độ $\\text{HCl}$ bằng $\\text{NaOH}$ dùng chỉ thị **Quỳ tím**, màu dung dịch tại điểm kết thúc ($\text{pH} \\approx 7$) chuyển từ:",
                "options": ["Không màu sang hồng", "Đỏ sang tím", "Vàng sang đỏ", "Xanh sang đỏ"],
                "correct_index": 1,
                "explanation_markdown": "Ban đầu trong acid $\\text{HCl}$, quỳ tím có màu đỏ; tại điểm trung hòa $\\text{pH} = 7$ có màu tím (dư NaOH hóa xanh).",
            },
        ],
    },
    {
        "id": "chem-11-cd-2",
        "subject_id": "chemistry",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chủ đề 2: Nitrogen và Sulfur",
        "title": "Sulfur Dioxide, Sulfuric Acid & Muối Sulfate",
        "summary": "Tính háo nước của H₂SO₄ đặc, quy tắc pha loãng an toàn và nhận biết ion SO₄²⁻ bằng Ba²⁺.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 11,
        "theory_markdown": """### I. Mục tiêu bài học (Chuẩn giảng dạy)
- Nắm vững tính chất hóa học vừa có **tính oxi hóa** vừa có **tính khử** của $\\text{SO}_2$ (số oxi hóa $+4$).
- Phân biệt rõ tính chất của $\\text{H}_2\\text{SO}_4$ **loãng** (acid mạnh thông thường) và $\\text{H}_2\\text{SO}_4$ **đặc** (tính oxi hóa cực mạnh + tính háo nước).
- Thực hành an toàn pha loãng $\\text{H}_2\\text{SO}_4$ đặc và nhận biết ion sulfate $\\text{SO}_4^{2-}$.

### II. Nội dung Lý thuyết trọng tâm

#### 1. Sulfur Dioxide ($\\text{SO}_2$)
- Là chất khí mùi hắc, độc, nguyên nhân hàng đầu gây **mưa acid**.
- $\\stackrel{+4}{\\text{S}}$ nằm ở mức trung gian nên $\\text{SO}_2$ vừa là **chất khử** (làm mất màu dung dịch $\\text{Br}_2, \\text{KMnO}_4$), vừa là **chất oxi hóa** ($\\text{SO}_2 + 2\\text{H}_2\\text{S} \\to 3\\text{S}\\downarrow + 2\\text{H}_2\\text{O}$).

#### 2. So sánh $\\text{H}_2\\text{SO}_4$ Loãng và $\\text{H}_2\\text{SO}_4$ Đặc
| Tiêu chí | $\\text{H}_2\\text{SO}_4$ Loãng | $\\text{H}_2\\text{SO}_4$ Đặc |
|---|---|---|
| Tác dụng kim loại | Chỉ tác dụng kim loại đứng **trước H** $\\to \\text{H}_2\\uparrow$ (muối hóa trị thấp như $\\text{FeSO}_4$) | Oxi hóa hầu hết kim loại (trừ $\\text{Au, Pt}$), **kể cả Cu, Ag** $\\to \\text{SO}_2\\uparrow$, đưa Fe lên $\\text{Fe}^{3+}$; thụ động hóa $\\text{Fe, Al, Cr}$ khi đặc nguội! |
| Tính háo nước | Không | Rất mạnh: than hóa đường $\\text{C}_{12}\\text{H}_{22}\\text{O}_{11} \\xrightarrow{\\text{H}_2\\text{SO}_4\\text{ đặc}} 12\\text{C} + 11\\text{H}_2\\text{O}$ |

- **An toàn pha loãng:** Luôn **rót từ từ acid đặc vào nước** (chạy dọc đũa thủy tinh) và khuấy nhẹ; tuyệt đối **không rót nước vào acid đặc** vì tỏa nhiệt cực lớn gây sôi bắn acid!
- **Nhận biết ion $\\text{SO}_4^{2-}$:** Dùng $\\text{BaCl}_2$ hoặc $\\text{Ba(NO}_3)_2$ tạo kết tủa trắng $\\text{BaSO}_4$ bền, **không tan trong acid mạnh**.

### III. Ví dụ minh họa & Lưu ý sư phạm
**Ví dụ:** Cho $6{,}4\\text{ g}$ Copper ($\text{Cu}$) tác dụng hoàn toàn với lượng dư $\\text{H}_2\\text{SO}_4$ đặc, nóng. Tính thể tích khí $\\text{SO}_2$ thu được (ở đkc $24{,}79\\text{ L/mol}$).
*Giải:* $\\text{Cu} + 2\\text{H}_2\\text{SO}_4(\\text{đặc}) \\xrightarrow{t^0} \\text{CuSO}_4 + \\text{SO}_2\\uparrow + 2\\text{H}_2\\text{O}$.
$n_{\\text{SO}_2} = n_{\\text{Cu}} = \\frac{6{,}4}{64} = 0{,}1\\text{ mol} \\implies V = 0{,}1 \\cdot 24{,}79 = 2{,}479\\text{ L}$.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 11)",
                "prompt_markdown": "Nhỏ dung dịch $\\text{H}_2\\text{SO}_4$ đặc lên đường saccharose ($\text{C}_{12}\\text{H}_{22}\\text{O}_{11}$) thấy đường hóa đen và trào bọt khí. Giải thích hiện tượng.",
                "hint_markdown": "Xét tính háo nước kết hợp tính oxi hóa mạnh của $\\text{H}_2\\text{SO}_4$ đặc.",
                "solution_markdown": "Ban đầu $\\text{H}_2\\text{SO}_4$ đặc hút nước làm đường hóa than đen ($\\text{C}$), sau đó $\\text{C}$ tiếp tục bị $\\text{H}_2\\text{SO}_4$ đặc oxi hóa tạo khí $\\text{CO}_2$ và $\\text{SO}_2$ đẩy bọt than trào lên.",
            },
            {
                "source_label": "Cơ bản · Bài 2 (Hóa 11)",
                "prompt_markdown": "Vì sao người ta có thể dùng bồn bằng **thép (sắt)** hoặc **nhôm** để chuyên chở $\\text{H}_2\\text{SO}_4$ đặc nguội?",
                "hint_markdown": "Xét hiện tượng thụ động hóa của Fe, Al, Cr trong $\\text{H}_2\\text{SO}_4$ đặc nguội.",
                "solution_markdown": "Do $\\text{Fe}$ và $\\text{Al}$ bị **thụ động hóa** trong $\\text{H}_2\\text{SO}_4$ đặc nguội (hình thành lớp màng oxide mỏng bảo vệ kim loại không cho phản ứng tiếp).",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Thuốc thử đặc trưng để nhận biết ion sulfate ($\\text{SO}_4^{2-}$) trong dung dịch là:",
                "options": ["$\\text{AgNO}_3$", "$\\text{BaCl}_2$", "$\\text{NaOH}$", "$\\text{HCl}$"],
                "correct_index": 1,
                "explanation_markdown": "$\\text{Ba}^{2+} + \\text{SO}_4^{2-} \\to \\text{BaSO}_4\\downarrow$ (trắng, không tan trong acid mạnh).",
            },
            {
                "prompt_markdown": "Kim loại nào sau đây phản ứng được với dung dịch $\\text{H}_2\\text{SO}_4$ **đặc, nóng** nhưng **không** phản ứng với $\\text{H}_2\\text{SO}_4$ loãng?",
                "options": ["$\text{Zn}$", "$\text{Fe}$", "$\text{Cu}$", "$\text{Mg}$"],
                "correct_index": 2,
                "explanation_markdown": "Cu đứng sau H nên không tác dụng $\\text{H}_2\\text{SO}_4$ loãng, nhưng bị oxi hóa bởi $\\text{H}_2\\text{SO}_4$ đặc nóng sinh khí $\\text{SO}_2$.",
            },
        ],
    },
    {
        "id": "chem-11-cd-3",
        "subject_id": "chemistry",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chủ đề 4: Hydrocarbon",
        "title": "Alkane, Alkene, Alkyne & Nguồn Hydrocarbon thiên nhiên",
        "summary": "Phân biệt cracking/reforming alkane, phản ứng trùng hợp alkene và chỉ số octane của xăng.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 12,
        "theory_markdown": """### I. Mục tiêu bài học (Chuẩn giảng dạy)
- Nắm chắc công thức tổng quát, đồng phân và phản ứng đặc trưng của **Alkane** (thế halogen, cracking, reforming), **Alkene** (cộng theo quy tắc Markovnikov, trùng hợp), **Alkyne** (thế kim loại ở nối ba đầu mạch).
- Phân biệt được quá trình **cracking** và **reforming** dầu mỏ cùng ý nghĩa **chỉ số octane** của xăng.

### II. Nội dung Lý thuyết trọng tâm

#### 1. Bảng so sánh 3 dãy đồng đẳng Hydrocarbon mạch hở
| Dãy đồng đẳng | CTTQ | Đặc điểm liên kết | Phản ứng đặc trưng nhất |
|---|---|---|---|
| **Alkane** | $\\text{C}_n\\text{H}_{2n+2}$ ($n \\ge 1$) | Chỉ có liên kết đơn $\\sigma$ | **Thế** $\\text{Cl}_2/\\text{Br}_2$ (ánh sáng); Cracking; Reforming |
| **Alkene** | $\\text{C}_n\\text{H}_{2n}$ ($n \\ge 2$) | Có 1 liên kết đôi $\\text{C=C}$ | **Cộng** $\\text{H}_2, \\text{Br}_2, \\text{HX}$; **Trùng hợp**; Mất màu $\\text{KMnO}_4$ |
| **Alkyne** | $\\text{C}_n\\text{H}_{2n-2}$ ($n \\ge 2$) | Có 1 liên kết ba $\\text{C}\\equiv\\text{C}$ | Cộng 2 giai đoạn; **Alkyne đầu mạch** ($\\text{RC}\\equiv\\text{CH}$) tạo kết tủa vàng với $\\text{AgNO}_3/\\text{NH}_3$ |

#### 2. Chế biến dầu mỏ: Cracking vs Reforming
- **Cracking alkane:** Bẻ gãy mạch carbon dài thành **alkane mạch ngắn + alkene** (tăng sản lượng xăng và nguyên liệu hóa dầu). VD: $\\text{C}_{10}\\text{H}_{22} \\xrightarrow{t^0, \\text{xt}} \\text{C}_5\\text{H}_{12} + \\text{C}_5\\text{H}_{10}$.
- **Reforming alkane:** Chuyển alkane mạch thẳng (dễ kích nổ) thành **alkane mạch nhánh hoặc hydrocarbon thơm** có **chỉ số octane cao** (VD: xăng RON 95 chống kích nổ tốt hơn RON 92).

### III. Ví dụ minh họa & Lưu ý sư phạm
**Ví dụ:** Sản phẩm chính khi cho propene ($\text{CH}_3-\\text{CH=CH}_2$) tác dụng với $\\text{HBr}$ là gì?
*Giải:* Theo quy tắc **Markovnikov** ("giàu thêm giàu": $\\text{H}$ cộng vào C bậc thấp nhiều H hơn, $\\text{Br}$ vào C bậc cao hơn), sản phẩm chính là **2-bromopropane**: $\\text{CH}_3-\\text{CHBr}-\\text{CH}_3$.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 11)",
                "prompt_markdown": "Đốt cháy hoàn toàn $0{,}1\\text{ mol}$ một alkane X thu được $0{,}4\\text{ mol CO}_2$. Tìm CTPT của X.",
                "hint_markdown": "Số nguyên tử C $= \\frac{n_{\\text{CO}_2}}{n_X}$.",
                "solution_markdown": "Số C $= \\frac{0{,}4}{0{,}1} = 4 \\implies$ X là butane ($\text{C}_4\\text{H}_{10}$).",
            },
            {
                "source_label": "Cơ bản · Bài 2 (Hóa 11)",
                "prompt_markdown": "Nêu phương pháp hóa học phân biệt 3 bình khí riêng biệt mất nhãn: ethane ($\text{C}_2\\text{H}_6$), ethylene ($\text{C}_2\\text{H}_4$) và acetylene ($\text{C}_2\\text{H}_2$).",
                "hint_markdown": "Dùng $\\text{AgNO}_3/\\text{NH}_3$ nhận biết $\\text{C}_2\\text{H}_2$, sau đó dùng nước $\\text{Br}_2$ nhận biết $\\text{C}_2\\text{H}_4$.",
                "solution_markdown": "1. Sục qua dung dịch $\\text{AgNO}_3/\\text{NH}_3$: tạo kết tủa vàng nhạt ($\text{Ag}_2\\text{C}_2$) là $\\text{C}_2\\text{H}_2$.\n2. Hai khí còn lại sục qua nước $\\text{Br}_2$: làm mất màu nước $\\text{Br}_2$ là $\\text{C}_2\\text{H}_4$, không hiện tượng là $\\text{C}_2\\text{H}_6$.",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Trùng hợp ethylene ($\text{CH}_2=\\text{CH}_2$) thu được polymer nào sau đây?",
                "options": ["PVC", "PE (Polyethylene)", "PP", "PS"],
                "correct_index": 1,
                "explanation_markdown": "$n\\text{CH}_2=\\text{CH}_2 \\xrightarrow{t^0, p, \\text{xt}} (-\\text{CH}_2-\\text{CH}_2-)_n$ (PE).",
            },
            {
                "prompt_markdown": "Khí nào sau đây tạo **kết tủa vàng nhạt** khi sục vào dung dịch $\\text{AgNO}_3/\\text{NH}_3$?",
                "options": ["Methane", "Ethylene", "Propane", "Propyne ($\text{CH}_3-\\text{C}\\equiv\\text{CH}$)"],
                "correct_index": 3,
                "explanation_markdown": "Propyne có liên kết ba đầu mạch ($\\equiv\\text{CH}$) thế được ion $\\text{Ag}^+$ tạo kết tủa vàng $\\text{CH}_3-\\text{C}\\equiv\\text{CAg}$.",
            },
        ],
    },
    {
        "id": "chem-11-cd-4",
        "subject_id": "chemistry",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chủ đề 5 & 6: Dẫn xuất chứa Oxi",
        "title": "Alcohol – Phenol – Hợp chất Carbonyl & Carboxylic Acid",
        "summary": "Bậc của alcohol, phản ứng tạo iodoform của nhóm CH₃CO- và phản ứng ester hóa.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 13,
        "theory_markdown": """### I. Nội dung trọng tâm (Chương trình GDPT 2018 Hóa 11)
- **Phản ứng tạo iodoform ($\\text{CHI}_3\\downarrow$ vàng nhạt):** Xảy ra với các hợp chất chứa nhóm $\\text{CH}_3-\\text{CO}-$ (như $\\text{CH}_3\\text{CHO}$, acetone $\\text{CH}_3\\text{COCH}_3$) hoặc $\\text{CH}_3-\\text{CH(OH)}-$ (như ethanol $\\text{C}_2\\text{H}_5\\text{OH}$) khi tác dụng với $\\text{I}_2/\\text{NaOH}$.
- **Oxi hóa alcohol:** Alcohol bậc I $\\xrightarrow{\\text{CuO}, t^0}$ Aldehyde; Alcohol bậc II $\\xrightarrow{\\text{CuO}, t^0}$ Ketone.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 11)",
                "prompt_markdown": "Viết phương trình oxi hóa không hoàn toàn propan-2-ol ($\\text{CH}_3\\text{CH(OH)CH}_3$) bằng $\\text{CuO}$ đun nóng.",
                "hint_markdown": "Propan-2-ol là alcohol bậc II nên sản phẩm là ketone.",
                "solution_markdown": "$\\text{CH}_3\\text{CH(OH)CH}_3 + \\text{CuO} \\xrightarrow{t^0} \\text{CH}_3\\text{COCH}_3 + \\text{Cu} + \\text{H}_2\\text{O}$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Chất nào sau đây cho phản ứng tạo kết tủa vàng iodoform ($\\text{CHI}_3$) với dung dịch $\\text{I}_2/\\text{NaOH}$?",
                "options": ["Methanol ($\\text{CH}_3\\text{OH}$)", "Acetone ($\\text{CH}_3\\text{COCH}_3$)", "Propan-1-ol", "Formic acid"],
                "correct_index": 1,
                "explanation_markdown": "Acetone có nhóm $\\text{CH}_3-\\text{CO}-$ nên tạo kết tủa vàng $\\text{CHI}_3$.",
            }
        ],
    },

    # =========================================================================
    # HÓA HỌC LỚP 12 (GDPT 2018, GDPT 2018, CD) — GIÁO ÁN ĐẦY ĐỦ CHUẨN GDPT 2018
    # =========================================================================
    {
        "id": "chem-12-kntt-1",
        "subject_id": "chemistry",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương I: Ester – Lipid",
        "title": "Ester, Chất béo & Xà phòng – Chất giặt rửa",
        "summary": "Danh pháp ester, phản ứng ester hóa thuận nghịch, phản ứng xà phòng hóa và chỉ số chất béo.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 10,
        "theory_markdown": """### I. Mục tiêu bài học
- Gọi đúng tên ester $\\text{RCOOR'}$ (tên gốc $\\text{R'}$ + tên gốc acid $\\text{RCOO-}$ đổi đuôi *–ate*).
- Tính được hiệu suất phản ứng ester hóa và khối lượng xà phòng trong phản ứng thủy phân chất béo.

### II. Kiến thức trọng tâm Chương Ester – Lipid
1. **Phản ứng ester hóa (thuận nghịch):**
   $$\\text{RCOOH} + \\text{R'OH} \\xrightleftharpoons{\\text{H}_2\\text{SO}_4\\text{ đặc}, t^0} \\text{RCOOR'} + \\text{H}_2\\text{O}$$
2. **Phản ứng xà phòng hóa (một chiều):**
   $$\\text{RCOOR'} + \\text{NaOH} \\xrightarrow{t^0} \\text{RCOONa} + \\text{R'OH}$$
3. **Chất béo (Triglyceride):** Ester của glycerol $\\text{C}_3\\text{H}_5(\\text{OH})_3$ với 3 acid béo (palmitic $\\text{C}_{15}\\text{H}_{31}\\text{COOH}$, stearic $\\text{C}_{17}\\text{H}_{35}\\text{COOH}$, oleic $\\text{C}_{17}\\text{H}_{33}\\text{COOH}$, linoleic $\\text{C}_{17}\\text{H}_{31}\\text{COOH}$).
   - Xà phòng hóa chất béo luôn theo tỉ lệ mol: $1\\text{ mol chất béo} + 3\\text{ mol NaOH} \\to 3\\text{ mol muối} + 1\\text{ mol glycerol}$.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 12)",
                "prompt_markdown": "Đun nóng $8{,}8\\text{ g}$ ethyl acetate ($\text{CH}_3\\text{COOC}_2\\text{H}_5, M = 88$) với $200\\text{ mL}$ dung dịch $\\text{NaOH}\\;1\\text{ M}$. Cô cạn dung dịch sau phản ứng thu được bao nhiêu gam chất rắn khan?",
                "hint_markdown": "$n_{\\text{ester}} = 0{,}1\\text{ mol}$, $n_{\\text{NaOH}} = 0{,}2\\text{ mol}$ (dư $0{,}1\\text{ mol}$). Chất rắn gồm muối $\\text{CH}_3\\text{COONa}$ và $\\text{NaOH}$ dư.",
                "solution_markdown": "$m_{\\text{rắn}} = 0{,}1 \\cdot 82 + 0{,}1 \\cdot 40 = 12{,}2\\text{ g}$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Ester có công thức $\\text{CH}_3\\text{COOCH}_3$ có tên gọi là:",
                "options": ["Ethyl acetate", "Methyl acetate", "Methyl formate", "Propyl formate"],
                "correct_index": 1,
                "explanation_markdown": "Gốc alcohol là methyl ($-\\text{CH}_3$) và gốc acid là acetate ($\\text{CH}_3\\text{COO}-$).",
            }
        ],
    },
    {
        "id": "chem-12-kntt-2",
        "subject_id": "chemistry",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương II: Carbohydrate",
        "title": "Glucose, Fructose, Saccharose, Tinh bột & Cellulose",
        "summary": "Phân loại mono/di/polysaccharide, phản ứng tráng bạc, phức xanh Cu(OH)₂ và thủy phân tinh bột.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 11,
        "theory_markdown": """### I. Bảng Tổng hợp Tính chất Carbohydrate
| Chất | Phân loại / Công thức | $\\text{Cu(OH)}_2/\\text{OH}^-$ | $\\text{AgNO}_3/\\text{NH}_3$ | Thủy phân ($\text{H}^+$) |
| :--- | :--- | :--- | :--- | :--- |
| **Glucose** | Monosaccharide ($\\text{C}_6\\text{H}_{12}\\text{O}_6$) | Phức xanh lam | **Tráng bạc** ($2\\text{Ag}$) | Không |
| **Fructose** | Monosaccharide ($\\text{C}_6\\text{H}_{12}\\text{O}_6$) | Phức xanh lam | **Tráng bạc** ($2\\text{Ag}$) | Không |
| **Saccharose** | Disaccharide ($\\text{C}_{12}\\text{H}_{22}\\text{O}_{11}$) | Phức xanh lam | **Không** | $\\to$ Glucose + Fructose |
| **Tinh bột** | Polysaccharide ($(\\text{C}_6\\text{H}_{10}\\text{O}_5)_n$) | Không (+ $I_2 \\to$ xanh tím) | Không | $\\to$ Glucose |
| **Cellulose** | Polysaccharide ($(\\text{C}_6\\text{H}_{10}\\text{O}_5)_n$) | Không | Không | $\\to$ Glucose |""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 12)",
                "prompt_markdown": "Lên men $180\\text{ g}$ glucose thành ethanol ($\text{C}_2\\text{H}_5\\text{OH}$) với hiệu suất $80\\%$. Tính khối lượng ethanol thu được.",
                "hint_markdown": "$\\text{C}_6\\text{H}_{12}\\text{O}_6 \\to 2\\text{C}_2\\text{H}_5\\text{OH} + 2\\text{CO}_2$.",
                "solution_markdown": "$n_{\\text{glucose}} = 1\\text{ mol} \\implies m_{\\text{C}_2\\text{H}_5\\text{OH}} = 2 \\cdot 46 \\cdot 80\\% = 73{,}6\\text{ g}$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Để phân biệt dung dịch **glucose** và dung dịch **saccharose**, thuốc thử nào sau đây dùng được?",
                "options": ["$\\text{Cu(OH)}_2$ ở nhiệt độ thường", "Dung dịch $\\text{AgNO}_3/\\text{NH}_3$ đun nóng", "Dung dịch $\\text{NaOH}$", "Nước vôi trong"],
                "correct_index": 1,
                "explanation_markdown": "Cả hai đều hòa tan $\\text{Cu(OH)}_2$ tạo phức xanh lam, nhưng chỉ glucose tham gia phản ứng tráng bạc.",
            }
        ],
    },
    {
        "id": "chem-12-kntt-3",
        "subject_id": "chemistry",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương III & IV: Hợp chất chứa Nitrogen & Polymer",
        "title": "Amine, Amino Acid, Peptide – Protein & Vật liệu Polymer",
        "summary": "Tính base của amine, tính lưỡng tính của amino acid, phản ứng màu Biuret và điều chế polymer.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 12,
        "theory_markdown": """### I. Kiến thức trọng tâm
1. **Amine:** Tính base tăng theo hướng $\\text{C}_6\\text{H}_5\\text{NH}_2 < \\text{NH}_3 < \\text{CH}_3\\text{NH}_2 < (\\text{CH}_3)_2\\text{NH}$. Aniline tạo kết tủa trắng với nước $\\text{Br}_2$.
2. **Amino acid ($\\text{H}_2\\text{N-R-COOH}$):** Có tính **lưỡng tính** (tác dụng cả $\\text{HCl}$ và $\\text{NaOH}$). Glycine ($M=75$), Alanine ($M=89$), Glutamic acid ($M=147$, làm quỳ hóa đỏ), Lysine ($M=146$, làm quỳ hóa xanh).
3. **Peptide & Protein:** Peptide có từ **2 liên kết peptide trở lên** (tripeptide trở lên) cho **phản ứng màu Biuret** (màu tím) với $\\text{Cu(OH)}_2/\\text{OH}^-$.
4. **Polymer:** Phân biệt **trùng hợp** (monomer có nối đôi/vòng kém bền: PE, PVC, PP, PS) và **trùng ngưng** (tách phân tử nhỏ như $\\text{H}_2\\text{O}$: tơ nylon-6,6, tơ lapsan).""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 12)",
                "prompt_markdown": "Cho $7{,}5\\text{ g}$ glycine ($\text{H}_2\\text{NCH}_2\\text{COOH}, M = 75$) tác dụng hoàn toàn với dung dịch $\\text{NaOH}$ dư. Tính khối lượng muối thu được.",
                "hint_markdown": "$n_{\\text{Gly}} = 0{,}1\\text{ mol}$, muối là $\\text{H}_2\\text{NCH}_2\\text{COONa}$ ($M = 97$).",
                "solution_markdown": "$m_{\\text{muối}} = 0{,}1 \\cdot 97 = 9{,}7\\text{ g}$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Peptide nào sau đây **không** cho phản ứng màu Biuret với $\\text{Cu(OH)}_2/\\text{OH}^-$?",
                "options": ["Gly–Ala", "Gly–Ala–Val", "Ala–Gly–Gly", "Albumin (lòng trắng trứng)"],
                "correct_index": 0,
                "explanation_markdown": "Gly–Ala là dipeptide (chỉ có 1 liên kết peptide) nên không cho phản ứng màu Biuret.",
            }
        ],
    },
    {
        "id": "chem-12-kntt-4",
        "subject_id": "chemistry",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương V & VI: Pin điện – Điện phân & Đại cương Kim loại",
        "title": "Thế điện cực chuẩn, Pin Galvani & Điện phân dung dịch",
        "summary": "Dãy điện hóa, tính E°pin = E°(+) - E°(-), thứ tự điện phân và định luật Faraday.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 13,
        "theory_markdown": """### I. Kiến thức trọng tâm Điện hóa học
1. **Pin điện hóa Galvani:**
   - **Anode (-):** Cực âm, kim loại mạnh hơn ($E^0$ nhỏ hơn) bị **oxi hóa** ($\\text{M} \\to \\text{M}^{n+} + ne$).
   - **Cathode (+):** Cực dương, ion kim loại yếu hơn ($E^0$ lớn hơn) bị **khử**.
   - **Sức điện động chuẩn:** $E^0_{\\text{pin}} = E^0_{\\text{cathode}} - E^0_{\\text{anode}}$ (luôn $> 0$).
2. **Điện phân & Định luật Faraday:**
   - Tại **Cathode (-)** (hút cation, khử theo thứ tự ion có tính oxi hóa mạnh trước): $\\text{Ag}^+ > \\text{Fe}^{3+} > \\text{Cu}^{2+} > \\text{H}_2\\text{O}$ (ion kiềm, kiềm thổ, $\\text{Al}^{3+}$ không bị điện phân trong dung dịch).
   - **Định luật Faraday:** $m = \\frac{A \\cdot I \\cdot t}{n \\cdot F}$ với $F = 96500\\text{ C/mol}$.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 12)",
                "prompt_markdown": "Cho $E^0_{\\text{Zn}^{2+}/\\text{Zn}} = -0{,}76\\text{ V}$ và $E^0_{\\text{Cu}^{2+}/\\text{Cu}} = +0{,}34\\text{ V}$. Tính sức điện động chuẩn của pin điện hóa Zn–Cu.",
                "hint_markdown": "$E^0_{\\text{pin}} = E^0_{\\text{Cu}^{2+}/\\text{Cu}} - E^0_{\\text{Zn}^{2+}/\\text{Zn}}$.",
                "solution_markdown": "$E^0_{\\text{pin}} = 0{,}34 - (-0{,}76) = 1{,}10\\text{ V}$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Khi điện phân dung dịch $\\text{CuSO}_4$ với điện cực trơ, ở **Cathode (-)** xảy ra quá trình nào đầu tiên?",
                "options": ["$\\text{Cu}^{2+} + 2e \\to \\text{Cu}$", "$2\\text{H}_2\\text{O} + 2e \\to \\text{H}_2 + 2\\text{OH}^-$", "$2\\text{H}_2\\text{O} \\to \\text{O}_2 + 4\\text{H}^+ + 4e$", "$\\text{SO}_4^{2-}$ bị oxi hóa"],
                "correct_index": 0,
                "explanation_markdown": "Tại cathode (-) xảy ra quá trình khử $\\text{Cu}^{2+}$ thành kim loại $\\text{Cu}$ bám lên điện cực.",
            }
        ],
    },
    # GDPT 2018 & CD Hóa 12
    {
        "id": "chem-12-ctst-1",
        "subject_id": "chemistry",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương 1: Ester – Lipid",
        "title": "Cấu tạo, Tính chất hóa học của Ester & Lipid",
        "summary": "Đồng phân ester đơn chức, phản ứng cộng H₂ chuyển chất béo lỏng thành rắn (bơ nhân tạo).",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 10,
        "theory_markdown": """### I. Mục tiêu bài học (Chuẩn giảng dạy)
- Nắm vững khái niệm, danh pháp (IUPAC) và cách viết đầy đủ đồng phân cấu tạo của **Ester đơn chức**.
- Phân biệt được phản ứng **thủy phân ester** trong môi trường acid (thuận nghịch) và môi trường kiềm / **xà phòng hóa** (một chiều).
- Hiểu cấu tạo của **chất béo (triglyceride)** và ứng dụng phản ứng **hydrogen hóa** chuyển dầu thực vật thành bơ nhân tạo.

### II. Nội dung Lý thuyết trọng tâm

#### 1. Ester ($\text{RCOOR}'$)
- **Ester no, đơn chức, mạch hở:** $\\text{C}_n\\text{H}_{2n}\\text{O}_2$ ($n \\ge 2$). Số đồng phân ester: $\\text{C}_2\\text{H}_4\\text{O}_2$ ($1$), $\\text{C}_3\\text{H}_6\\text{O}_2$ ($2$), $\\text{C}_4\\text{H}_8\\text{O}_2$ ($4$).
- **Gọi tên:** Tên gốc $\\text{R}'$ + tên gốc acid $\\text{RCOO}$ (đuôi *–ate*). VD: $\\text{CH}_3\\text{COOC}_2\\text{H}_5$ là *ethyl acetate* (mùi chuối/dứa dễ chịu tùy ester).
- **Thủy phân trong kiềm (Xà phòng hóa — một chiều):**
$$\\text{RCOOR}' + \\text{NaOH} \\xrightarrow{t^0} \\text{RCOONa} + \\text{R}'\\text{OH}$$

#### 2. Lipid & Chất béo (Triglyceride)
| Loại chất béo | Gốc acid béo đặc trưng | Trạng thái ở điều kiện thường | Ví dụ |
|---|---|---|---|
| **Chất béo rắn** | Gốc no ($\text{C}_{15}\\text{H}_{31}-, \\text{C}_{17}\\text{H}_{35}-$) | Rắn (mỡ động vật) | Tristearin $(\\text{C}_{17}\\text{H}_{35}\\text{COO})_3\\text{C}_3\\text{H}_5$ ($M=890$) |
| **Chất béo lỏng** | Gốc không no ($\text{C}_{17}\\text{H}_{33}-, \\text{C}_{17}\\text{H}_{31}-$) | Lỏng (dầu thực vật) | Triolein $(\\text{C}_{17}\\text{H}_{33}\\text{COO})_3\\text{C}_3\\text{H}_5$ ($M=884$) |

- **Hydrogen hóa chất béo lỏng:** $(\\text{C}_{17}\\text{H}_{33}\\text{COO})_3\\text{C}_3\\text{H}_5 + 3\\text{H}_2 \\xrightarrow{\\text{Ni}, t^0} (\\text{C}_{17}\\text{H}_{35}\\text{COO})_3\\text{C}_3\\text{H}_5$ (tạo bơ thực vật / margarine).

### III. Ví dụ minh họa & Lưu ý sư phạm
**Ví dụ:** Thủy phân hoàn toàn $8{,}8\\text{ g}$ ethyl acetate ($\text{CH}_3\\text{COOC}_2\\text{H}_5, M=88$) bằng $150\\text{ mL}$ $\\text{NaOH}\\;1\\text{ M}$, cô cạn thu được bao nhiêu gam chất rắn khan?
*Giải:*
$n_{\\text{ester}} = 0{,}1\\text{ mol}$, $n_{\\text{NaOH}} = 0{,}15\\text{ mol} \\implies$ $\\text{NaOH}$ dư $0{,}05\\text{ mol}$.
Chất rắn khan gồm $0{,}1\\text{ mol } \\text{CH}_3\\text{COONa}$ ($82$) và $0{,}05\\text{ mol } \\text{NaOH}$ dư ($40$):
$$m_{\\text{rắn}} = 0{,}1\\cdot 82 + 0{,}05\\cdot 40 = 10{,}2\\text{ g}$$""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 12)",
                "prompt_markdown": "Viết công thức cấu tạo các đồng phân ester có công thức phân tử $\\text{C}_3\\text{H}_6\\text{O}_2$ và gọi tên.",
                "hint_markdown": "Thay đổi chiều dài gốc acid và gốc alcohol (tối thiểu gốc alcohol có 1 C).",
                "solution_markdown": "1. $\\text{HCOOC}_2\\text{H}_5$ (Ethyl formate)\n2. $\\text{CH}_3\\text{COOCH}_3$ (Methyl acetate).",
            },
            {
                "source_label": "Cơ bản · Bài 2 (Hóa 12)",
                "prompt_markdown": "Cho $26{,}52\\text{ g}$ triolein ($M = 884$) tác dụng hoàn toàn với khí $\\text{H}_2$ dư (xúc tác Ni, $t^0$). Tính khối lượng tristearin ($M = 890$) thu được.",
                "hint_markdown": "$n_{\\text{tristearin}} = n_{\\text{triolein}}$.",
                "solution_markdown": "$n_{\\text{triolein}} = \\frac{26{,}52}{884} = 0{,}03\\text{ mol} \\implies m_{\\text{tristearin}} = 0{,}03 \\cdot 890 = 26{,}7\\text{ g}$.",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Chất béo nào sau đây ở trạng thái **lỏng** ở điều kiện thường?",
                "options": ["Tristearin", "Tripalmitin", "Triolein", "Mỡ động vật"],
                "correct_index": 2,
                "explanation_markdown": "Triolein chứa gốc acid béo không no oleic ($\\text{C}_{17}\\text{H}_{33}\\text{COO}-$) nên ở trạng thái lỏng.",
            },
            {
                "prompt_markdown": "Ester $\\text{HCOOCH}_3$ có tên gọi là gì?",
                "options": ["Ethyl formate", "Methyl acetate", "Methyl formate", "Ethyl acetate"],
                "correct_index": 2,
                "explanation_markdown": "Gốc alcohol $-\\text{CH}_3$ (methyl) + gốc acid $\\text{HCOO}-$ (formate) $\\implies$ Methyl formate.",
            },
        ],
    },
    {
        "id": "chem-12-ctst-2",
        "subject_id": "chemistry",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương 2: Carbohydrate",
        "title": "Monosaccharide, Disaccharide & Polysaccharide",
        "summary": "Cấu trúc mạch vòng, phản ứng màu hồ tinh bột với iodine và điều chế cellulose trinitrate.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 11,
        "theory_markdown": """### I. Nội dung trọng tâm (Hóa học 12 — GDPT 2018)
- **Tinh bột** gồm amylose (không phân nhánh, xoắn lò xo) và amylopectin (phân nhánh). Phân tử amylose hấp phụ $\\text{I}_2$ tạo màu **xanh tím**.
- **Cellulose** mỗi mắt xích $\\text{C}_6\\text{H}_7\\text{O}_2(\\text{OH})_3$ có 3 nhóm $-\\text{OH}$ tự do, tác dụng $\\text{HNO}_3$ đặc ($\\text{H}_2\\text{SO}_4$ đặc) tạo thuốc súng không khói **cellulose trinitrate**.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 12)",
                "prompt_markdown": "Tính khối lượng cellulose cần thiết để điều chế $29{,}7\\text{ kg}$ cellulose trinitrate ($M = 297$) với hiệu suất $90\\%$.",
                "hint_markdown": "$1\\text{ mol mắt xích } \\text{C}_6\\text{H}_{10}\\text{O}_5\\; (162) \\to 1\\text{ mol } \\text{C}_6\\text{H}_7\\text{O}_2(\\text{ONO}_2)_3\\; (297)$.",
                "solution_markdown": "$n_{\\text{sp}} = 100\\text{ mol} \\implies m_{\\text{cellulose}} = \\frac{100 \\cdot 162}{0{,}9} = 18\\,000\\text{ g} = 18\\text{ kg}$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Cặp chất nào sau đây là **đồng phân** của nhau?",
                "options": ["Glucose và Saccharose", "Glucose và Fructose", "Tinh bột và Cellulose", "Saccharose và Cellulose"],
                "correct_index": 1,
                "explanation_markdown": "Glucose và Fructose có cùng CTPT $\\text{C}_6\\text{H}_{12}\\text{O}_6$ (tinh bột và cellulose có hệ số $n$ khác nhau nên không phải đồng phân).",
            }
        ],
    },
    {
        "id": "chem-12-ctst-3",
        "subject_id": "chemistry",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương 3 & 4: Hợp chất chứa Nitrogen & Polymer",
        "title": "Amine, Aniline, Amino Acid & Chất dẻo, Cao su",
        "summary": "Tính base của amine, nhận biết aniline và các loại polymer thông dụng (PE, PVC, cao su buna).",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 12,
        "theory_markdown": """### I. Mục tiêu bài học (Chuẩn giảng dạy)
- Nắm vững cấu tạo, bậc của **Amine** và giải thích **tính base** ($\\text{RNH}_2$ làm xanh quỳ tím; riêng **aniline** $\\text{C}_6\\text{H}_5\\text{NH}_2$ có tính base rất yếu không làm đổi màu quỳ tím).
- Hiểu tính **lưỡng tính** và dạng **ion lưỡng cực** của **Amino Acid** ($\\text{H}_2\\text{N-R-COOH}$).
- Phân loại **Polymer** theo nguồn gốc (thiên nhiên, tổng hợp, bán tổng hợp) và phản ứng trùng hợp/trùng ngưng, lưu hóa cao su.

### II. Nội dung Lý thuyết trọng tâm

#### 1. Amine & Amino Acid
| Hợp chất | Đặc điểm nhóm chức & Tính chất đặc trưng | Nhận biết nhanh |
|---|---|---|
| **Alkylamine ($\text{CH}_3\\text{NH}_2, \\text{C}_2\\text{H}_5\\text{NH}_2$)** | Base mạnh hơn $\\text{NH}_3$ nhờ gốc alkyl đẩy e | Mùi khai, làm **xanh quỳ tím**, tác dụng acid $\\to$ muối ammonium |
| **Arylamine (Aniline $\\text{C}_6\\text{H}_5\\text{NH}_2$)** | Base rất yếu (vòng benzene hút e), không đổi màu quỳ | Phản ứng **nước $\\text{Br}_2$** tạo **kết tủa trắng** 2,4,6-tribromoaniline |
| **Amino Acid** (Gly $75$, Ala $89$, Glu $147$, Lys $146$) | Lưỡng tính: tác dụng cả $\\text{HCl}$ và $\\text{NaOH}$ | Gly/Ala trung tính ($\text{pH} \\approx 7$); Glu (2 COOH) hóa đỏ quỳ; Lys (2 $\text{NH}_2$) hóa xanh quỳ |

#### 2. Polymer & Vật liệu Polymer
- **Phân loại theo nguồn gốc:**
  - *Thiên nhiên:* Tinh bột, cellulose, tơ tằm, cao su thiên nhiên (polyisoprene).
  - *Bán tổng hợp (nhân tạo):* Tơ visco, tơ cellulose acetate.
  - *Tổng hợp:* PE, PVC, PP, PS, Tơ nylon-6,6 (trùng ngưng), Cao su buna.
- **Lưu hóa cao su:** Đun cao su với lưu huỳnh tạo cầu nối disulfide ($-\\text{S}-\\text{S}-$) giúp mạng mạch phân nhánh $\\to$ không gian, tăng độ bền cơ học và độ đàn hồi.

### III. Ví dụ minh họa & Lưu ý sư phạm
**Ví dụ:** Cho $7{,}5\\text{ g}$ glycine ($\text{H}_2\\text{NCH}_2\\text{COOH}, M=75$) tác dụng hoàn toàn với dung dịch $\\text{NaOH}$ dư, cô cạn thu được bao nhiêu gam muối?
*Giải:* $n_{\\text{Gly}} = \\frac{7{,}5}{75} = 0{,}1\\text{ mol} \\implies m_{\\text{H}_2\\text{NCH}_2\\text{COONa}} = 0{,}1 \\cdot (75 + 22) = 9{,}7\\text{ g}$.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 12)",
                "prompt_markdown": "Trung hòa hoàn toàn $100\\text{ mL}$ dung dịch methylamine ($\text{CH}_3\\text{NH}_2$) cần vừa đủ $50\\text{ mL}$ $\\text{HCl}\\;0{,}4\\text{ M}$. Tính nồng độ mol của dung dịch methylamine.",
                "hint_markdown": "$n_{\\text{CH}_3\\text{NH}_2} = n_{\\text{HCl}}$.",
                "solution_markdown": "$n_{\\text{HCl}} = 0{,}05 \\cdot 0{,}4 = 0{,}02\\text{ mol} \\implies C_M = \\frac{0{,}02}{0{,}1} = 0{,}2\\text{ M}$.",
            },
            {
                "source_label": "Cơ bản · Bài 2 (Hóa 12)",
                "prompt_markdown": "Trình bày cách phân biệt 3 lọ dung dịch mất nhãn: aniline, glycine và dung dịch glutamic acid.",
                "hint_markdown": "Dùng quỳ tím tách glutamic acid, sau đó dùng nước bromine nhận biết aniline.",
                "solution_markdown": "1. Nhúng quỳ tím: hóa đỏ là glutamic acid (2 nhóm $-\\text{COOH}$).\n2. Hai mẫu còn lại cho tác dụng nước $\\text{Br}_2$: xuất hiện kết tủa trắng là aniline, không hiện tượng là glycine.",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Polymer nào sau đây thuộc loại **polymer thiên nhiên**?",
                "options": ["Poly(vinyl chloride)", "Polyethylene", "Tinh bột", "Tơ nylon-6,6"],
                "correct_index": 2,
                "explanation_markdown": "Tinh bột và cellulose là các polymer có sẵn trong tự nhiên.",
            },
            {
                "prompt_markdown": "Chất nào sau đây vừa tác dụng được với dung dịch $\\text{HCl}$, vừa tác dụng được với dung dịch $\\text{NaOH}$?",
                "options": ["Methylamine", "Aniline", "Alanine ($\text{CH}_3\\text{CH(NH}_2)\\text{COOH}$)", "Ethyl acetate"],
                "correct_index": 2,
                "explanation_markdown": "Alanine là amino acid có cả nhóm base $-\\text{NH}_2$ và nhóm acid $-\\text{COOH}$ nên có tính lưỡng tính.",
            },
        ],
    },
    {
        "id": "chem-12-ctst-4",
        "subject_id": "chemistry",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương 5 & 7: Điện phân & Nguyên tố nhóm IA, IIA",
        "title": "Điện phân, Định luật Faraday & Nước cứng",
        "summary": "Tính khối lượng chất thoát ra khi điện phân và các phương pháp làm mềm nước cứng.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 13,
        "theory_markdown": """### I. Mục tiêu bài học (Chuẩn giảng dạy)
- Viết đúng thứ tự các quá trình khử ở **cathode ($-$)** và oxi hóa ở **anode ($+$)** khi điện phân nóng chảy và điện phân dung dịch.
- Áp dụng thành thạo **Định luật Faraday** tính khối lượng kim loại bám vào điện cực hoặc thể tích khí thoát ra.
- Phân loại được **nước cứng** (tạm thời, vĩnh cửu, toàn phần) và đề xuất đúng hóa chất làm mềm từng loại nước cứng.

### II. Nội dung Lý thuyết trọng tâm

#### 1. Điện phân & Định luật Faraday
- **Thứ tự phản ứng tại điện cực:**
  - Tại **Cathode ($-$)** (xảy ra sự khử cation có tính oxi hóa mạnh hơn trước): $\\text{Ag}^+ > \\text{Fe}^{3+} > \\text{Cu}^{2+} > \\text{H}^+ > \\text{Fe}^{2+} > \\text{H}_2\\text{O}$.
  - Tại **Anode ($+$)** (điện cực trơ graphite/Pt): $\\text{I}^- > \\text{Br}^- > \\text{Cl}^- > \\text{H}_2\\text{O}$ (ion $\\text{SO}_4^{2-}, \\text{NO}_3^-$ không bị điện phân, nước bị oxi hóa: $2\\text{H}_2\\text{O} \\to \\text{O}_2\\uparrow + 4\\text{H}^+ + 4\\text{e}$).
- **Công thức Faraday:**
$$m = \\frac{A \\cdot I \\cdot t}{n \\cdot F} \\qquad (F = 96\\,500\\text{ C/mol})$$

#### 2. Phân loại & Cách làm mềm Nước cứng (Chứa nhiều $\\text{Ca}^{2+}, \\text{Mg}^{2+}$)
| Loại nước cứng | Anion đi kèm | Biện pháp làm mềm hiệu quả |
|---|---|---|
| **Tạm thời** | $\\text{HCO}_3^-$ | Đun sôi ($\\text{Ca(HCO}_3)_2 \\xrightarrow{t^0} \\text{CaCO}_3\\downarrow + \\text{CO}_2 + \\text{H}_2\\text{O}$), $\\text{Ca(OH)}_2$ **vừa đủ**, $\\text{Na}_2\\text{CO}_3$, $\\text{Na}_3\\text{PO}_4$ |
| **Vĩnh cửu** | $\\text{Cl}^-, \\text{SO}_4^{2-}$ | Chỉ dùng hóa chất kết tủa ($\text{Na}_2\\text{CO}_3$, $\\text{Na}_3\\text{PO}_4$) hoặc **nhựa trao đổi ion** (đun sôi KHÔNG hết!) |
| **Toàn phần** | Cả $\\text{HCO}_3^-$ và $\\text{Cl}^-, \\text{SO}_4^{2-}$ | $\\text{Na}_2\\text{CO}_3$, $\\text{Na}_3\\text{PO}_4$ hoặc phương pháp trao đổi ion |

### III. Ví dụ minh họa & Lưu ý sư phạm
**Ví dụ:** Điện phân hoàn toàn dung dịch chứa $0{,}2\\text{ mol CuSO}_4$ với điện cực trơ trong bình kín, thu được dung dịch X sau điện phân. Giải thích vì sao dung dịch X làm quỳ tím hóa đỏ?
*Giải:*
$2\\text{CuSO}_4 + 2\\text{H}_2\\text{O} \\xrightarrow{\\text{đpdd}} 2\\text{Cu} + \\text{O}_2\\uparrow + 2\\text{H}_2\\text{SO}_4$. Sinh ra acid mạnh $\\text{H}_2\\text{SO}_4$ làm quỳ tím hóa đỏ.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 12)",
                "prompt_markdown": "Điện phân dung dịch $\\text{CuSO}_4$ với dòng điện cường độ $I = 5\\text{ A}$ trong thời gian $1930\\text{ s}$. Tính khối lượng $\\text{Cu}$ ($64$) bám vào cathode.",
                "hint_markdown": "Áp dụng $m = \\frac{A \\cdot I \\cdot t}{n \\cdot F}$ với $A=64, n=2, F=96500$.",
                "solution_markdown": "$m = \\frac{64 \\cdot 5 \\cdot 1930}{2 \\cdot 96500} = 3{,}2\\text{ g}$.",
            },
            {
                "source_label": "Cơ bản · Bài 2 (Hóa 12)",
                "prompt_markdown": "Một mẫu nước cứng chứa các ion: $\\text{Ca}^{2+}, \\text{Mg}^{2+}, \\text{HCO}_3^-, \\text{Cl}^-$. Mẫu nước này thuộc loại nước cứng nào và dùng hóa chất nào để làm mềm?",
                "hint_markdown": "Có cả $\\text{HCO}_3^-$ và $\\text{Cl}^-$ nên là nước cứng toàn phần.",
                "solution_markdown": "Là **nước cứng toàn phần**. Làm mềm bằng dung dịch $\\text{Na}_2\\text{CO}_3$ hoặc $\\text{Na}_3\\text{PO}_4$ (hoặc cột nhựa trao đổi ion).",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Hóa chất nào sau đây làm mềm được **cả** nước cứng tạm thời và nước cứng vĩnh cửu?",
                "options": ["$\\text{HCl}$", "$\\text{NaCl}$", "$\\text{Na}_2\\text{CO}_3$", "$\\text{CaCl}_2$"],
                "correct_index": 2,
                "explanation_markdown": "Ion $\\text{CO}_3^{2-}$ kết tủa hoàn toàn cả $\\text{Ca}^{2+}$ và $\\text{Mg}^{2+}$ ra khỏi nước.",
            },
            {
                "prompt_markdown": "Trong quá trình điện phân dung dịch $\\text{NaCl}$ bão hòa với điện cực trơ (có màng ngăn xốp), sản phẩm thu được ở **cathode ($-$)** là:",
                "options": ["Kim loại Na và khí $\\text{Cl}_2$", "Khí $\\text{H}_2$ và dung dịch $\\text{NaOH}$", "Chỉ có khí $\\text{Cl}_2$", "Khí $\\text{O}_2$ và dung dịch $\\text{HCl}$"],
                "correct_index": 1,
                "explanation_markdown": "Ion $\\text{Na}^+$ không bị khử trong nước; nước bị khử ở cathode: $2\\text{H}_2\\text{O} + 2\\text{e} \\to \\text{H}_2\\uparrow + 2\\text{OH}^-$.",
            },
        ],
    },
    {
        "id": "chem-12-cd-1",
        "subject_id": "chemistry",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chủ đề 1: Ester – Lipid",
        "title": "Ester, Chất béo & Cơ chế giặt rửa của Xà phòng",
        "summary": "Cấu tạo đầu ưa nước -COO⁻ và đuôi kị nước của xà phòng, chất giặt rửa tổng hợp.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 10,
        "theory_markdown": """### I. Nội dung trọng tâm (Chương trình GDPT 2018 Hóa 12)
- **Xà phòng** là muối sodium hoặc potassium của acid béo ($\\text{RCOONa}$): có đầu ưa nước ($-\\text{COO}^-$) và đuôi kị nước (gốc hydrocarbon dài).
- **Nhược điểm của xà phòng:** Không nên giặt bằng xà phòng trong nước cứng vì tạo kết tủa muối $(\\text{RCOO})_2\\text{Ca}$ làm giảm tác dụng giặt rửa (khắc phục bằng chất giặt rửa tổng hợp $\\text{R-OSO}_3\\text{Na}$).""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 12)",
                "prompt_markdown": "Thủy phân hoàn toàn $89\\text{ kg}$ tristearin ($M = 890$) bằng lượng vừa đủ dung dịch $\\text{NaOH}$. Tính khối lượng glycerol ($M = 92$) thu được.",
                "hint_markdown": "$n_{\\text{tristearin}} = n_{\\text{glycerol}}$.",
                "solution_markdown": "$n = \\frac{89000}{890} = 100\\text{ mol} \\implies m_{\\text{glycerol}} = 100 \\cdot 92 = 9200\\text{ g} = 9{,}2\\text{ kg}$.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Muối nào sau đây là thành phần chính của xà phòng?",
                "options": ["$\\text{CH}_3\\text{COONa}$", "$\\text{C}_{17}\\text{H}_{35}\\text{COONa}$", "$\\text{HCOONa}$", "$\\text{Na}_2\\text{CO}_3$"],
                "correct_index": 1,
                "explanation_markdown": "Sodium stearate ($\\text{C}_{17}\\text{H}_{35}\\text{COONa}$) là muối của acid béo stearic, thành phần chính của xà phòng.",
            }
        ],
    },
    {
        "id": "chem-12-cd-2",
        "subject_id": "chemistry",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chủ đề 2: Carbohydrate",
        "title": "Tính chất hóa học đặc trưng của Glucose, Saccharose & Tinh bột",
        "summary": "Nhóm chức hemiacetal trong glucose, phản ứng oxi hóa bằng nước bromine và thủy phân.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 11,
        "theory_markdown": """### I. Mục tiêu bài học (Chuẩn giảng dạy)
- Nắm chắc cấu tạo mạch vòng, dạng mở vòng (nhóm $-\\text{CHO}$ / $-\\text{CO}-$) và tính chất hóa học của **Glucose, Fructose, Saccharose, Tinh bột và Cellulose**.
- Phân biệt được phản ứng **tráng bạc (thuốc thử Tollens)**, phản ứng hòa tan **$\text{Cu(OH)}_2$ tạo phức xanh lam** và cách dùng **nước bromine** phân biệt glucose với fructose.
- Giải thành thạo bài toán thủy phân saccharose, tinh bột và hiệu suất phản ứng tráng gương / lên men rượu.

### II. Nội dung Lý thuyết trọng tâm

#### 1. Bảng tổng hợp Tính chất Hóa học Carbohydrate
| Chất | Hòa tan $\\text{Cu(OH)}_2$ ở $t^0$ thường | Phản ứng $\\text{AgNO}_3/\\text{NH}_3$ (Tollens) | Làm mất màu **nước $\\text{Br}_2$** | Thủy phân (môi trường $\\text{H}^+$) |
|---|---|---|---|---|
| **Glucose** ($\\text{C}_6\\text{H}_{12}\\text{O}_6$) | Có (xanh lam) | **Có** ($\\to 2\\text{Ag}$) | **Có** (chỉ glucose làm mất màu!) | Không |
| **Fructose** ($\\text{C}_6\\text{H}_{12}\\text{O}_6$) | Có (xanh lam) | **Có** ($\\to 2\\text{Ag}$, do chuyển hóa thành glucose trong $\\text{OH}^-$) | **Không** | Không |
| **Saccharose** ($\\text{C}_{12}\\text{H}_{22}\\text{O}_{11}$) | Có (xanh lam) | **Không** | Không | **Có** ($\\to$ Glucose + Fructose) |
| **Tinh bột / Cellulose** | Không | Không | Không (Tinh bột + $\\text{I}_2$ xanh tím) | **Có** ($\\to$ Glucose) |

#### 2. Phản ứng Lên men & Phản ứng riêng của Glucose
- **Oxi hóa glucose bằng nước $\\text{Br}_2$:** $\\text{CH}_2\\text{OH(CHOH)}_4\\text{CHO} + \\text{Br}_2 + \\text{H}_2\\text{O} \\to \\text{CH}_2\\text{OH(CHOH)}_4\\text{COOH} + 2\\text{HBr}$ (gluconic acid).
- **Lên men rượu:** $\\text{C}_6\\text{H}_{12}\\text{O}_6 \\xrightarrow{\\text{enzyme}} 2\\text{C}_2\\text{H}_5\\text{OH} + 2\\text{CO}_2\\uparrow$.

### III. Ví dụ minh họa & Lưu ý sư phạm
**Ví dụ:** Lên men $90\\text{ g}$ glucose ($M=180$) thành ethanol với hiệu suất $80\\%$, toàn bộ khí $\\text{CO}_2$ sinh ra hấp thụ vào nước vôi trong dư thu được bao nhiêu gam kết tủa $\\text{CaCO}_3$?
*Giải:* $n_{\\text{glucose}} = 0{,}5\\text{ mol} \\implies n_{\\text{CO}_2} = 2\\cdot 0{,}5 \\cdot 0{,}8 = 0{,}8\\text{ mol} \\implies m_{\\text{CaCO}_3} = 0{,}8 \\cdot 100 = 80\\text{ g}$.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 12)",
                "prompt_markdown": "Nêu phương pháp hóa học phân biệt 3 dung dịch: glucose, fructose và saccharose.",
                "hint_markdown": "Dùng $\\text{AgNO}_3/\\text{NH}_3$ tách saccharose, sau đó dùng nước $\\text{Br}_2$ phân biệt glucose và fructose.",
                "solution_markdown": "1. Cho $\\text{AgNO}_3/\\text{NH}_3$ đun nóng: không tráng bạc là saccharose.\n2. Hai mẫu còn lại nhỏ nước $\\text{Br}_2$: làm mất màu nước $\\text{Br}_2$ là glucose, không mất màu là fructose.",
            },
            {
                "source_label": "Cơ bản · Bài 2 (Hóa 12)",
                "prompt_markdown": "Thủy phân hoàn toàn $34{,}2\\text{ g}$ saccharose ($M=342$), sau đó cho toàn bộ sản phẩm thực hiện phản ứng tráng bạc với lượng dư $\\text{AgNO}_3/\\text{NH}_3$. Tính khối lượng $\\text{Ag}$ thu được.",
                "hint_markdown": "$1\\text{ mol saccharose} \\to 1\\text{ mol glucose} + 1\\text{ mol fructose} \\to 4\\text{ mol Ag}$.",
                "solution_markdown": "$n_{\\text{saccharose}} = 0{,}1\\text{ mol} \\implies n_{\\text{Ag}} = 0{,}4\\text{ mol} \\implies m_{\\text{Ag}} = 0{,}4 \\cdot 108 = 43{,}2\\text{ g}$.",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Thuốc thử dùng để phân biệt dung dịch **glucose** và **fructose** là:",
                "options": ["$\\text{Cu(OH)}_2$", "$\\text{AgNO}_3/\\text{NH}_3$", "Nước $\\text{Br}_2$", "Kim loại $\\text{Na}$"],
                "correct_index": 2,
                "explanation_markdown": "Trong môi trường trung tính/acid nhẹ của nước $\\text{Br}_2$, fructose không chuyển hóa thành glucose nên không làm mất màu nước bromine.",
            },
            {
                "prompt_markdown": "Thủy phân hoàn toàn tinh bột trong môi trường acid thu được sản phẩm duy nhất là:",
                "options": ["Fructose", "Glucose", "Saccharose", "Ethanol"],
                "correct_index": 1,
                "explanation_markdown": "Tinh bột là polysaccharide gồm các gốc $\\alpha$-glucose nên thủy phân hoàn toàn thu được glucose.",
            },
        ],
    },
    {
        "id": "chem-12-cd-3",
        "subject_id": "chemistry",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chủ đề 3 & 4: Amine – Amino Acid – Polymer",
        "title": "Peptide, Protein, Enzyme & Polymer",
        "summary": "Thủy phân hoàn toàn/không hoàn toàn peptide, biến tính protein và ứng dụng polymer.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 12,
        "theory_markdown": """### I. Mục tiêu bài học (Chuẩn giảng dạy)
- Định nghĩa đúng **liên kết peptide ($-\\text{CO}-\\text{NH}-$)** và cách đếm số liên kết peptide trong chuỗi $k$-peptide.
- Phân biệt phản ứng **thủy phân hoàn toàn** và **thủy phân không hoàn toàn** peptide, phản ứng màu **biuret** đặc trưng của peptide/protein.
- Giải thích hiện tượng **đông tụ / biến tính protein** và vai trò sinh học của **enzyme**.

### II. Nội dung Lý thuyết trọng tâm

#### 1. Peptide & Protein
- **Peptide** tạo thành từ các gốc $\\alpha$-amino acid nối qua **liên kết peptide ($-\\text{CO}-\\text{NH}-$)**; phân tử gồm $k$ gốc có **$(k - 1)$ liên kết peptide**.
- **Phản ứng thủy phân:**
  - Thủy phân $1\\text{ mol}$ $k$-peptide hoàn toàn trong môi trường trung tính cần **$(k - 1)\\text{ mol } \\text{H}_2\\text{O}$**.
  - Thủy phân trong kiềm dư: $(k\\text{-peptide}) + k\\text{NaOH} \\to \\text{muối} + \\text{H}_2\\text{O}$ (nếu là $\\alpha$-amino acid có 1 nhóm COOH).
- **Phản ứng màu Biuret:** Peptide có từ **3 gốc $\\alpha$-amino acid trở lên** (tripeptide trở lên, tức từ **2 liên kết peptide** trở lên) tác dụng với $\\text{Cu(OH)}_2$ trong $\\text{OH}^-$ cho phức **màu tím đặc trưng** (**dipeptide KHÔNG cho phản ứng màu biuret**!).

#### 2. Biến tính Protein & Enzyme
- Protein bị đông tụ khi **đun nóng** (VD: luộc trứng, nấu riêu cua) hoặc tiếp xúc acid, base, muối kim loại nặng.
- **Enzyme** là chất xúc tác sinh học có bản chất chủ yếu là protein, hoạt động **chọn lọc cao** ở nhiệt độ và $\\text{pH}$ tối ưu.

### III. Ví dụ minh họa & Lưu ý sư phạm
**Ví dụ:** Thủy phân không hoàn toàn pentapeptide Gly–Ala–Val–Ala–Gly có thể thu được tối đa bao nhiêu loại tripeptide khác nhau?
*Giải:* Các tripeptide mạch liên tiếp cắt ra được gồm: (1) Gly–Ala–Val, (2) Ala–Val–Ala, (3) Val–Ala–Gly $\\implies$ thu được **3 loại** tripeptide.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 12)",
                "prompt_markdown": "Tripeptide Gly–Ala–Val có bao nhiêu liên kết peptide và khi thủy phân hoàn toàn thu được các $\\alpha$-amino acid nào?",
                "hint_markdown": "Số liên kết peptide = số gốc $- 1$.",
                "solution_markdown": "Có $3 - 1 = 2$ liên kết peptide; thủy phân hoàn toàn thu được Glycine, Alanine và Valine.",
            },
            {
                "source_label": "Cơ bản · Bài 2 (Hóa 12)",
                "prompt_markdown": "Khi nhỏ $\\text{Cu(OH)}_2$ trong môi trường kiềm vào ống nghiệm chứa dung dịch Gly–Ala và dung dịch lòng trắng trứng (albumin), hiện tượng khác nhau thế nào?",
                "hint_markdown": "Phản ứng màu biuret chỉ xảy ra từ tripeptide trở lên.",
                "solution_markdown": "Gly–Ala là **dipeptide** nên không xuất hiện màu tím biuret; lòng trắng trứng (protein) hòa tan $\\text{Cu(OH)}_2$ tạo phức **màu tím** đặc trưng.",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Số liên kết peptide có trong phân tử tetrapeptide Gly–Ala–Gly–Val là:",
                "options": ["$2$", "$3$", "$4$", "$5$"],
                "correct_index": 1,
                "explanation_markdown": "Tetrapeptide gồm 4 gốc $\\alpha$-amino acid nên có $4 - 1 = 3$ liên kết peptide.",
            },
            {
                "prompt_markdown": "Peptide nào sau đây **không** có phản ứng màu biuret với $\\text{Cu(OH)}_2$ trong môi trường kiềm?",
                "options": ["Gly–Ala", "Gly–Ala–Val", "Gly–Ala–Gly–Val", "Albumin (lòng trắng trứng)"],
                "correct_index": 0,
                "explanation_markdown": "Chỉ các peptide từ tripeptide trở lên (chứa $\\ge 2$ liên kết peptide) mới có phản ứng màu biuret; Gly–Ala chỉ có 1 liên kết peptide.",
            },
        ],
    },
    {
        "id": "chem-12-cd-4",
        "subject_id": "chemistry",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chủ đề 5 & 8: Pin điện – Ăn mòn & Sơ lược Phức chất",
        "title": "Ăn mòn kim loại, Bảo vệ kim loại & Sơ lược Phức chất",
        "summary": "Điều kiện ăn mòn điện hóa, phương pháp bảo vệ hi sinh (Zn gắn vỏ tàu thép) và phức chất kim loại chuyển tiếp.",
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 13,
        "theory_markdown": """### I. Nội dung trọng tâm (Chương trình GDPT 2018 Hóa 12)
- **3 Điều kiện ăn mòn điện hóa học:**
  1. Hai điện cực khác bản chất (kim loại – kim loại hoặc kim loại – phi kim C).
  2. Tiếp xúc trực tiếp hoặc qua dây dẫn.
  3. Cùng tiếp xúc với một dung dịch chất điện li (kim loại mạnh hơn đóng vai trò Anode bị ăn mòn!).
- **Sơ lược Phức chất:** Gồm nguyên tử trung tâm (kim loại chuyển tiếp như $\\text{Fe, Cu, Ag}$) liên kết cho–nhận với các phối tử ($\\text{H}_2\\text{O}, \\text{NH}_3, \\text{Cl}^-, \\text{CN}^-$), VD: $[\\text{Cu(NH}_3)_4]^{2+}$ màu xanh lam đậm.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 12)",
                "prompt_markdown": "Để bảo vệ vỏ tàu biển làm bằng thép (chủ yếu là Fe), người ta gắn các lá kẽm (Zn) vào phần vỏ tàu chìm dưới nước. Giải thích cơ chế.",
                "hint_markdown": "So sánh độ hoạt động của Zn và Fe trong cặp pin điện hóa Zn–Fe.",
                "solution_markdown": "Trong môi trường nước biển (chất điện li), cặp $\\text{Zn–Fe}$ tạo thành pin điện hóa; vì $\\text{Zn}$ mạnh hơn $\\text{Fe}$ nên $\\text{Zn}$ là Anode bị ăn mòn hi sinh, bảo vệ vỏ tàu $\\text{Fe}$ không bị gỉ.",
            }
        ],
        "quiz": [
            {
                "prompt_markdown": "Gắn một lá đồng ($\text{Cu}$) lên một thanh sắt ($\text{Fe}$) rồi để ngoài không khí ẩm. Kim loại nào bị ăn mòn điện hóa?",
                "options": ["Chỉ đồng bị ăn mòn", "Chỉ sắt bị ăn mòn", "Cả hai bị ăn mòn như nhau", "Không xảy ra ăn mòn"],
                "correct_index": 1,
                "explanation_markdown": "Sắt hoạt động hóa học mạnh hơn đồng nên sắt đóng vai trò cực âm (Anode) và bị oxi hóa (ăn mòn).",
            }
        ],
    },
]

