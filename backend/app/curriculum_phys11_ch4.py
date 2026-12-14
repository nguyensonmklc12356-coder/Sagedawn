r"""
Chương IV: Dòng điện & Mạch điện (Bài 22 – Bài 26) - Vật lý 11 Chương trình GDPT 2018.
Biên soạn độc lập theo văn phong giáo án trọng tâm Sagedawn gắn với phòng thí nghiệm tương tác 2D/3D,
kèm hệ thống bài tập phân hóa (Cơ bản → Vận dụng cao) và bộ 10 câu trắc nghiệm kiểm tra cho mỗi bài.
"""

PHYS_11_CH4 = [
    # =========================================================================
    # BÀI 22: CƯỜNG ĐỘ DÒNG ĐIỆN
    # =========================================================================
    {
        "id": "phys-11-kntt-bai-22",
        "subject_id": "physics",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương IV: Dòng điện & Mạch điện",
        "title": "Cường độ dòng điện",
        "summary": "Khái niệm cường độ dòng điện I = Δq/Δt, đơn vị Ampe (A) và Culông (C), ý nghĩa dung lượng pin mA·h, bản chất dòng điện trong kim loại và công thức vi mô I = Snve.",
        "sim_type": "dc_circuit",
        "sim_config": {"mode": "micro", "microI": 40.0, "wireAreaMm2": 30.0},
        "sort_order": 22,
        "theory_markdown": r"""### I. Mục tiêu bài học (Chuẩn GDPT 2018)
- Phân tích được ý nghĩa vật lý của **cường độ dòng điện** như đại lượng đặc trưng cho tác dụng mạnh, yếu của dòng điện.
- Vận dụng được công thức định nghĩa $I = \frac{\Delta q}{\Delta t}$, mối liên hệ giữa đơn vị Ampe ($\text{A}$), Culông ($\text{C}$) và giải thích được thông số dung lượng $\text{mA}\cdot\text{h}$ trên pin, ắc quy.
- Trình bày được bản chất dòng điện trong dây dẫn kim loại và tính được tốc độ dịch chuyển có hướng của electron qua công thức $I = S n v e$.

---

### 1. Cường độ dòng điện và đơn vị đo

Dòng điện là dòng dịch chuyển có hướng của các hạt mang điện. Mức độ mạnh yếu của các tác dụng (nhiệt, từ, hóa học, phát sáng) phụ thuộc vào lượng điện tích dịch chuyển qua tiết diện thẳng của vật dẫn trong mỗi đơn vị thời gian.

**Định nghĩa cường độ dòng điện:**
$$I = \frac{\Delta q}{\Delta t}$$

Trong đó $\Delta q$ là điện lượng dịch chuyển qua tiết diện thẳng của vật dẫn trong khoảng thời gian $\Delta t$. Với **dòng điện không đổi** (có chiều và cường độ không đổi theo thời gian), điện lượng dịch chuyển trong thời gian $t$ được tính bằng:

**Điện lượng của dòng điện không đổi:**
$$q = I \cdot t$$

- **Đơn vị cường độ dòng điện** trong hệ SI là **Ampe** (kí hiệu: $\text{A}$), đo bằng ampe kế mắc nối tiếp trong mạch.
- **Đơn vị điện lượng** là **Culông** (kí hiệu: $\text{C}$): $1\text{ C} = 1\text{ A}\cdot\text{s}$ là điện lượng chuyển qua tiết diện thẳng của dây dẫn trong $1\text{ s}$ khi có dòng điện không đổi $1\text{ A}$ chạy qua.
- Trên pin điện thoại, pin dự phòng hay ắc quy xe điện thường ghi thông số dung lượng theo $\text{mA}\cdot\text{h}$ hoặc $\text{A}\cdot\text{h}$ (chính là tổng điện lượng tối đa mà pin có thể cung cấp):

**Quy đổi đơn vị dung lượng pin sang Culông:**
$$1\text{ mA}\cdot\text{h} = 3,6\text{ C} \quad ; \quad 1\text{ A}\cdot\text{h} = 3600\text{ C}$$

> 💡 **Lưu ý giải toán:** Khi tính số hạt electron $N$ đi qua tiết diện dây dẫn trong thời gian $t$, sử dụng $N = \frac{q}{e} = \frac{I \cdot t}{1,6 \times 10^{-19}}$ (luôn đổi $t$ về giây $\text{s}$ và $I$ về $\text{A}$).

---

### 2. Bản chất dòng điện trong kim loại và công thức vi mô

Trong kim loại, các nguyên tử mất electron hóa trị trở thành ion dương dao động quanh nút mạng tinh thể; các **electron tự do** chuyển động nhiệt hỗn loạn theo mọi phương nên khi chưa có điện trường ngoài, dòng điện tổng hợp bằng $0$.

Khi đặt một hiệu điện thế vào hai đầu dây dẫn, điện trường $\vec{E}$ bên trong dây tác dụng lực điện $\vec{F} = -e\vec{E}$ làm các electron tự do dịch chuyển có hướng **ngược chiều điện trường** (và ngược chiều quy ước của dòng điện từ cực dương sang cực âm mạch ngoài).

![Mô hình vi mô dòng electron dịch chuyển có hướng trong dây dẫn kim loại](/uploads/phys_diag/bai22_dong_electron.svg)

Xét một đoạn dây kim loại có tiết diện thẳng $S$, mật độ electron tự do $n$ (số hạt trong $1\text{ m}^3$), điện tích nguyên tố $e = 1,6 \times 10^{-19}\text{ C}$ và tốc độ dịch chuyển có hướng (tốc độ trôi) là $v$. Trong khoảng thời gian $\Delta t$, toàn bộ electron trong hình trụ có thể tích $V = S \cdot v \Delta t$ đều đi qua tiết diện $S$, tạo nên điện lượng $\Delta q = (n S v \Delta t) e$.

**Liên hệ giữa cường độ dòng điện và tốc độ dịch chuyển có hướng:**
$$I = S \cdot n \cdot v \cdot e$$

**Tốc độ dịch chuyển có hướng của hạt mang điện:**
$$v = \frac{I}{S \cdot n \cdot e}$$

> 🔬 **Thực tế & Thực hành Lab Sagedawn:** Trong mô phỏng vi mô (`mode: micro`), hãy tăng dòng điện `microI` hoặc thu nhỏ tiết diện dây `wireAreaMm2` để quan sát tốc độ trôi $v$ tăng tỉ lệ thuận với $I$ và tỉ lệ nghịch với $S$. Dù $v$ rất nhỏ ($\sim 10^{-4}\text{ m/s}$), đèn vẫn sáng gần như tức thì khi đóng công tắc vì điện trường lan truyền dọc dây dẫn với tốc độ xấp xỉ tốc độ ánh sáng ($\sim 3 \times 10^8\text{ m/s}$).

---

### 3. Bảng tổng hợp đại lượng và bậc độ lớn thực tế

| Đại lượng | Kí hiệu | Đơn vị chuẩn SI | Giá trị tham khảo thực tế |
| :--- | :---: | :---: | :--- |
| Cường độ dòng điện | $I$ | $\text{A}$ | Cáp sạc USB-C: $3\text{–}5\text{ A}$; ấm siêu tốc: $8\text{–}10\text{ A}$; tia sét: $10^4\text{ A}$ |
| Điện lượng | $q$ | $\text{C}$ | Pin điện thoại $4800\text{ mA}\cdot\text{h} \approx 17\,280\text{ C}$ |
| Mật độ hạt tải | $n$ | $\text{m}^{-3}$ | Đồng ($\text{Cu}$): $\approx 8,5 \times 10^{28}\text{ m}^{-3}$; Nhôm ($\text{Al}$): $\approx 6,0 \times 10^{28}\text{ m}^{-3}$ |
| Tốc độ trôi | $v$ | $\text{m/s}$ | Khoảng $0,1\text{ mm/s}$ đến vài $\text{mm/s}$ trong dây dẫn dân dụng |

> ✅ **Ghi nhớ cốt lõi:** Dòng điện trong kim loại là dòng dịch chuyển có hướng của các electron tự do ngược chiều điện trường; công thức nền tảng là $I = \frac{\Delta q}{\Delta t} = S n v e$, và $1\text{ A}\cdot\text{h} = 3600\text{ C}$.
""",
        "exercises": [
            {
                "source_label": "Cơ bản · Tính điện lượng qua cáp sạc USB-C",
                "prompt_markdown": "Một cáp sạc nhanh USB-C truyền dòng điện không đổi $I = 3,0\\text{ A}$ vào pin máy tính bảng trong thời gian $t = 25\\text{ phút}$. Tính điện lượng $q$ và số electron đã dịch chuyển qua tiết diện thẳng của lõi cáp trong thời gian này.",
                "hint_markdown": "Đổi $t$ sang giây rồi dùng $q = I \\cdot t$ và $N = \\frac{q}{e}$ với $e = 1,6 \\times 10^{-19}\\text{ C}$.",
                "solution_markdown": "1. Đổi thời gian: $t = 25 \\times 60 = 1500\\text{ s}$.\n2. Điện lượng chuyển qua tiết diện cáp:\n$$q = I \\cdot t = 3,0 \\times 1500 = 4500\\text{ C}$$\n3. Số electron dịch chuyển qua tiết diện cáp:\n$$N = \\frac{q}{e} = \\frac{4500}{1,6 \\times 10^{-19}} = 2,8125 \\times 10^{22}\\text{ (electron)}$$",
                "lab_params": {"mode": "micro", "microI": 3.0, "wireAreaMm2": 1.5},
            },
            {
                "source_label": "Cơ bản · Ý nghĩa dung lượng pin xe máy điện LFP",
                "prompt_markdown": "Bộ pin LFP trên một chiếc xe máy điện có dung lượng danh định $25\\text{ A}\\cdot\\text{h}$.\n\na) Quy đổi dung lượng này sang đơn vị Culông ($\\text{C}$).\n\nb) Nếu xe di chuyển ổn định trên đường bằng với dòng điện xả trung bình $I = 10\\text{ A}$, thời gian vận hành liên tục tối đa của xe là bao lâu?",
                "hint_markdown": "Sử dụng $1\\text{ A}\\cdot\\text{h} = 3600\\text{ C}$ và $t = \\frac{q}{I}$.",
                "solution_markdown": "a) Tổng điện lượng cực đại bộ pin tích trữ:\n$$q = 25 \\times 3600 = 90\\,000\\text{ C} = 9,0 \\times 10^4\\text{ C}$$\n\nb) Thời gian vận hành liên tục tối đa:\n$$t = \\frac{25\\text{ A}\\cdot\\text{h}}{10\\text{ A}} = 2,5\\text{ giờ (150 phút)}$$",
            },
            {
                "source_label": "Thông hiểu · Tốc độ dịch chuyển có hướng trong dây đồng",
                "prompt_markdown": "Một dây dẫn bằng đồng có tiết diện $S = 2,5\\text{ mm}^2$ đang dẫn dòng điện không đổi $I = 8,0\\text{ A}$. Biết mật độ electron tự do trong đồng là $n = 8,5 \\times 10^{28}\\text{ m}^{-3}$ và $e = 1,6 \\times 10^{-19}\\text{ C}$. Tính tốc độ dịch chuyển có hướng $v$ của các electron tự do trong dây.",
                "hint_markdown": "Đổi $S = 2,5 \\times 10^{-6}\\text{ m}^2$ và áp dụng $v = \\frac{I}{S n e}$.",
                "solution_markdown": "Đổi tiết diện: $S = 2,5\\text{ mm}^2 = 2,5 \\times 10^{-6}\\text{ m}^2$.\n\nÁp dụng công thức vi mô $I = S n v e$, ta có:\n$$v = \\frac{I}{S n e} = \\frac{8,0}{2,5 \\times 10^{-6} \\times 8,5 \\times 10^{28} \\times 1,6 \\times 10^{-19}} = \\frac{8,0}{34\\,000} \\approx 2,35 \\times 10^{-4}\\text{ m/s}$$\n\nVậy tốc độ trôi của electron xấp xỉ $0,235\\text{ mm/s}$.",
                "lab_params": {"mode": "micro", "microI": 8.0, "wireAreaMm2": 2.5},
            },
            {
                "source_label": "Thông hiểu · Thời gian sạc đầy pin điện thoại",
                "prompt_markdown": "Một điện thoại thông minh dùng viên pin dung lượng $4800\\text{ mA}\\cdot\\text{h}$. Khi mức pin còn $20\\%$, người dùng cắm bộ sạc cung cấp dòng điện nạp trung bình $I = 2,4\\text{ A}$ (bỏ qua hao phí chuyển đổi). Tính điện lượng cần nạp thêm (theo $\\text{C}$) và thời gian để sạc đầy $100\\%$ pin.",
                "hint_markdown": "Phần dung lượng cần nạp chiếm $80\\%$ tổng dung lượng pin.",
                "solution_markdown": "1. Dung lượng cần nạp thêm:\n$$Q_{\\text{nạp}} = 80\\% \\times 4800 = 3840\\text{ mA}\\cdot\\text{h} = 3,84\\text{ A}\\cdot\\text{h}$$\n2. Quy đổi sang Culông:\n$$q = 3,84 \\times 3600 = 13\\,824\\text{ C}$$\n3. Thời gian sạc đầy:\n$$t = \\frac{3,84\\text{ A}\\cdot\\text{h}}{2,4\\text{ A}} = 1,6\\text{ giờ} = 1\\text{ giờ } 36\\text{ phút}$$",
            },
            {
                "source_label": "Vận dụng · So sánh tốc độ trôi trong dây nhôm và dây đồng",
                "prompt_markdown": "Trong tủ điện công nghiệp, một thanh cái nhôm tiết diện $S_1 = 10\\text{ mm}^2$ ($n_1 = 6,0 \\times 10^{28}\\text{ m}^{-3}$) được nối nối tiếp với dây đồng tiết diện $S_2 = 4,0\\text{ mm}^2$ ($n_2 = 8,5 \\times 10^{28}\\text{ m}^{-3}$). Khi dòng điện $I = 20\\text{ A}$ chạy qua đoạn mạch, hãy tính tốc độ trôi $v_1, v_2$ trong từng đoạn và tỉ số $\\frac{v_2}{v_1}$.",
                "hint_markdown": "Hai đoạn mắc nối tiếp nên có cùng cường độ dòng điện $I$; từ $I = S n v e$ suy ra $\\frac{v_2}{v_1} = \\frac{S_1 n_1}{S_2 n_2}$.",
                "solution_markdown": "1. Tốc độ trôi trong thanh nhôm:\n$$v_1 = \\frac{20}{10 \\times 10^{-6} \\times 6,0 \\times 10^{28} \\times 1,6 \\times 10^{-19}} = \\frac{20}{96\\,000} \\approx 2,08 \\times 10^{-4}\\text{ m/s}$$\n2. Tốc độ trôi trong dây đồng:\n$$v_2 = \\frac{20}{4,0 \\times 10^{-6} \\times 8,5 \\times 10^{28} \\times 1,6 \\times 10^{-19}} = \\frac{20}{54\\,400} \\approx 3,68 \\times 10^{-4}\\text{ m/s}$$\n3. Tỉ số tốc độ trôi:\n$$\\frac{v_2}{v_1} = \\frac{S_1 n_1}{S_2 n_2} = \\frac{10 \\times 6,0}{4,0 \\times 8,5} = \\frac{60}{34} \\approx 1,76$$",
                "lab_params": {"mode": "micro", "microI": 20.0, "wireAreaMm2": 4.0},
            },
            {
                "source_label": "Vận dụng · Dòng điện trung bình của tia sét và chùm tia điện tử",
                "prompt_markdown": "a) Một tia sét phóng từ đám mây dông xuống cột thu lôi, truyền điện lượng $q = 18\\text{ C}$ trong thời gian $\\Delta t = 1,2\\text{ ms}$. Tính cường độ dòng điện trung bình của tia sét.\n\nb) Trong ống phóng điện tử của máy hàn chùm tia, có $5,0 \\times 10^{15}$ electron đập vào bề mặt kim loại mỗi giây. Tính cường độ dòng điện của chùm tia.",
                "hint_markdown": "Dùng $I = \\frac{\\Delta q}{\\Delta t}$ và $I = \\frac{N e}{t}$, chú ý đổi $\\text{ms}$ sang $\\text{s}$.",
                "solution_markdown": "a) Cường độ dòng điện trung bình của tia sét:\n$$I_{\\text{tb}} = \\frac{18}{1,2 \\times 10^{-3}} = 15\\,000\\text{ A} = 15\\text{ kA}$$\n\nb) Cường độ dòng điện của chùm electron:\n$$I = \\frac{N e}{t} = 5,0 \\times 10^{15} \\times 1,6 \\times 10^{-19} = 8,0 \\times 10^{-4}\\text{ A} = 0,80\\text{ mA}$$",
            },
            {
                "source_label": "Vận dụng cao · Tính mật độ electron tự do và thời gian trôi trong dây bạc",
                "prompt_markdown": "Bạc ($\\text{Ag}$) có khối lượng riêng $D = 10,5 \\times 10^3\\text{ kg/m}^3$, khối lượng mol $M = 108\\text{ g/mol}$, mỗi nguyên tử bạc đóng góp $1$ electron tự do (lấy $N_A = 6,02 \\times 10^{23}\\text{ mol}^{-1}$). Một dây bạc tiết diện $S = 1,0\\text{ mm}^2$ dẫn dòng điện $I = 12\\text{ A}$. Tính mật độ electron tự do $n$ và thời gian trung bình để một electron trôi hết chiều dài $L = 1,0\\text{ m}$ của dây.",
                "hint_markdown": "Tính $n = \\frac{D N_A}{M}$ (với $M = 0,108\\text{ kg/mol}$), sau đó tìm $v = \\frac{I}{S n e}$ và $t = \\frac{L}{v}$.",
                "solution_markdown": "1. Mật độ electron tự do trong bạc:\n$$n = \\frac{D N_A}{M} = \\frac{10,5 \\times 10^3 \\times 6,02 \\times 10^{23}}{0,108} \\approx 5,85 \\times 10^{28}\\text{ m}^{-3}$$\n2. Tốc độ dịch chuyển có hướng của electron:\n$$v = \\frac{12}{1,0 \\times 10^{-6} \\times 5,85 \\times 10^{28} \\times 1,6 \\times 10^{-19}} \\approx 1,28 \\times 10^{-3}\\text{ m/s}$$\n3. Thời gian để một electron trôi hết đoạn dây $1,0\\text{ m}$:\n$$t = \\frac{L}{v} = \\frac{1,0}{1,28 \\times 10^{-3}} \\approx 781\\text{ s} \\approx 13\\text{ phút}$$",
                "lab_params": {"mode": "micro", "microI": 12.0, "wireAreaMm2": 1.0},
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Đại lượng nào đặc trưng cho tác dụng mạnh hay yếu của dòng điện?",
                "options": ["Cường độ dòng điện", "Điện trở suất", "Hiệu điện thế", "Điện dung"],
                "correct_index": 0,
                "explanation_markdown": "Cường độ dòng điện $I = \\frac{\\Delta q}{\\Delta t}$ đặc trưng cho tác dụng mạnh, yếu của dòng điện.",
            },
            {
                "prompt_markdown": "Đơn vị đo cường độ dòng điện trong hệ đo lường quốc tế SI là:",
                "options": ["Culông (C)", "Ampe (A)", "Vôn (V)", "Ôm (Ω)"],
                "correct_index": 1,
                "explanation_markdown": "Trong hệ SI, đơn vị của cường độ dòng điện là Ampe (A).",
            },
            {
                "prompt_markdown": "Thông số $5000\\text{ mA}\\cdot\\text{h}$ ghi trên một viên pin dự phòng biểu thị đại lượng vật lý nào?",
                "options": ["Công suất cực đại của pin", "Cường độ dòng điện định mức", "Tổng điện lượng tối đa pin có thể cung cấp", "Hiệu điện thế hai đầu pin"],
                "correct_index": 2,
                "explanation_markdown": "Tích của cường độ dòng điện và thời gian ($\\text{mA}\\cdot\\text{h}$) có thứ nguyên của điện lượng $q = I t$.",
            },
            {
                "prompt_markdown": "Một dòng điện không đổi $I = 2,5\\text{ A}$ chạy qua dây dẫn trong $40\\text{ s}$. Điện lượng dịch chuyển qua tiết diện thẳng của dây là:",
                "options": ["16 C", "100 C", "62,5 C", "42,5 C"],
                "correct_index": 1,
                "explanation_markdown": "Ta có $q = I \\cdot t = 2,5 \\times 40 = 100\\text{ C}$.",
            },
            {
                "prompt_markdown": "Giá trị $1\\text{ A}\\cdot\\text{h}$ tương đương với bao nhiêu Culông?",
                "options": ["3,6 C", "60 C", "360 C", "3600 C"],
                "correct_index": 3,
                "explanation_markdown": "$1\\text{ A}\\cdot\\text{h} = 1\\text{ A} \\times 3600\\text{ s} = 3600\\text{ C}$.",
            },
            {
                "prompt_markdown": "Hạt mang điện tự do tạo nên dòng điện trong dây dẫn kim loại là:",
                "options": ["Ion dương", "Ion âm", "Electron tự do", "Proton"],
                "correct_index": 2,
                "explanation_markdown": "Trong kim loại, các ion dương dao động quanh nút mạng tinh thể, chỉ có electron tự do dịch chuyển có hướng tạo thành dòng điện.",
            },
            {
                "prompt_markdown": "Trong dây dẫn kim loại có dòng điện chạy qua, chiều dịch chuyển có hướng của các electron tự do:",
                "options": [
                    "Cùng chiều với chiều quy ước của dòng điện",
                    "Ngược chiều với chiều điện trường bên trong dây",
                    "Cùng chiều với chiều điện trường bên trong dây",
                    "Vuông góc với trục của dây dẫn",
                ],
                "correct_index": 1,
                "explanation_markdown": "Vì electron mang điện âm ($q = -e < 0$), lực điện $\\vec{F} = -e\\vec{E}$ đẩy chúng dịch chuyển ngược chiều điện trường $\\vec{E}$ và ngược chiều quy ước của dòng điện.",
            },
            {
                "prompt_markdown": "Biểu thức đúng liên hệ giữa cường độ dòng điện $I$ với tiết diện dây $S$, mật độ electron tự do $n$, tốc độ trôi $v$ và điện tích nguyên tố $e$ là:",
                "options": ["$I = \\frac{S n e}{v}$", "$I = S n v e$", "$I = \\frac{n v e}{S}$", "$I = \\frac{S v e}{n}$"],
                "correct_index": 1,
                "explanation_markdown": "Trong thời gian $\\Delta t$, điện lượng qua tiết diện $S$ là $\\Delta q = n S v \\Delta t e \\Rightarrow I = S n v e$.",
            },
            {
                "prompt_markdown": "Giữ nguyên cường độ dòng điện qua một đoạn dây đồng nhưng giảm tiết diện dây xuống còn một nửa thì tốc độ dịch chuyển có hướng của electron tự do sẽ:",
                "options": ["Giảm đi một nửa", "Không thay đổi", "Tăng gấp đôi", "Tăng gấp bốn lần"],
                "correct_index": 2,
                "explanation_markdown": "Từ $v = \\frac{I}{S n e}$, khi $I, n, e$ không đổi và $S$ giảm $2$ lần thì $v$ tăng $2$ lần.",
            },
            {
                "prompt_markdown": "Trong $10\\text{ s}$ có $5,0 \\times 10^{19}$ electron đi qua tiết diện thẳng của một dây dẫn. Cường độ dòng điện chạy qua dây là:",
                "options": ["0,80 A", "8,0 A", "0,50 A", "1,6 A"],
                "correct_index": 0,
                "explanation_markdown": "$I = \\frac{N e}{t} = \\frac{5,0 \\times 10^{19} \\times 1,6 \\times 10^{-19}}{10} = 0,80\\text{ A}$.",
            },
        ],
    },
    # =========================================================================
    # BÀI 23: ĐIỆN TRỞ VÀ ĐỊNH LUẬT ÔM
    # =========================================================================
    {
        "id": "phys-11-kntt-bai-23",
        "subject_id": "physics",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương IV: Dòng điện & Mạch điện",
        "title": "Điện trở và Định luật Ôm",
        "summary": "Định nghĩa điện trở R = U/I, đường đặc trưng vôn – ampe, Định luật Ôm cho đoạn mạch thuần điện trở, nguyên nhân vật lý gây ra điện trở và ảnh hưởng của nhiệt độ lên dây tóc đèn, nhiệt điện trở NTC/PTC.",
        "sim_type": "dc_circuit",
        "sim_config": {"mode": "iv_curve", "loadType": "bulb", "probeU": 6.0, "baseR": 100},
        "sort_order": 23,
        "theory_markdown": r"""### I. Mục tiêu bài học (Chuẩn GDPT 2018)
- Định nghĩa được **điện trở** $R = \frac{U}{I}$, nêu được đơn vị Ôm ($\Omega$) và cách đọc **đường đặc trưng vôn – ampe** của linh kiện điện.
- Phát biểu và vận dụng được **Định luật Ôm** cho đoạn mạch chỉ chứa điện trở ở nhiệt độ không đổi.
- Giải thích được nguyên nhân gây ra điện trở trong kim loại và sự phụ thuộc của điện trở vào nhiệt độ đối với **dây tóc bóng đèn** và **nhiệt điện trở NTC, PTC**.

---

### 1. Điện trở và đường đặc trưng vôn – ampe

Điện trở là đại lượng vật lý đặc trưng cho mức độ cản trở dòng điện của một vật dẫn hoặc linh kiện điện.

**Định nghĩa điện trở:**
$$R = \frac{U}{I}$$

- Đơn vị điện trở trong hệ SI là **Ôm** (kí hiệu: $\Omega$), với $1\,\Omega = 1\text{ V/A}$. Các bội số thông dụng: $1\text{ k}\Omega = 10^3\,\Omega$, $1\text{ M}\Omega = 10^6\,\Omega$.
- Đồ thị biểu diễn sự phụ thuộc của cường độ dòng điện $I$ chạy qua linh kiện vào hiệu điện thế $U$ đặt vào hai đầu nó gọi là **đường đặc trưng vôn – ampe** ($I - U$).

![Đường đặc trưng vôn - ampe của điện trở thuần, dây tóc đèn và nhiệt điện trở](/uploads/phys_diag/bai23_dac_tuyen_iu.svg)

- Đối với **điện trở kim loại ở nhiệt độ không đổi**, đường đặc trưng $I - U$ là một đường thẳng đi qua gốc tọa độ với hệ số góc $k = \frac{I}{U} = \frac{1}{R}$. Đường thẳng càng dốc thì điện trở $R$ càng nhỏ.

---

### 2. Định luật Ôm cho đoạn mạch thuần điện trở

Với đoạn mạch chỉ chứa điện trở kim loại ở nhiệt độ không đổi, cường độ dòng điện tỉ lệ thuận với hiệu điện thế đặt vào hai đầu đoạn mạch và tỉ lệ nghịch với điện trở của nó.

**Biểu thức Định luật Ôm:**
$$I = \frac{U}{R}$$

- **Nguyên nhân gây ra điện trở trong kim loại:** Khi electron tự do dịch chuyển có hướng dưới tác dụng của điện trường, chúng liên tục va chạm với các ion dương đang dao động nhiệt quanh nút mạng tinh thể, làm cản trở chuyển động có hướng của dòng electron và chuyển một phần động năng thành nhiệt năng.

> 💡 **Lưu ý giải toán:** Định luật Ôm dạng $I = \frac{U}{R}$ với $R = \text{const}$ chỉ áp dụng đúng khi nhiệt độ vật dẫn không đổi (linh kiện tuyến tính). Với đèn sợi đốt hay nhiệt điện trở, $R = \frac{U}{I}$ vẫn đúng tại từng điểm làm việc nhưng giá trị $R$ thay đổi theo nhiệt độ.

---

### 3. Ảnh hưởng của nhiệt độ lên điện trở: Đèn sợi đốt và nhiệt điện trở

| Linh kiện | Quy luật biến thiên $R$ theo nhiệt độ $T$ | Hình dạng đường đặc trưng $I - U$ | Ứng dụng thực tế |
| :--- | :--- | :--- | :--- |
| **Điện trở chuẩn** | $R$ hầu như không đổi trong dải nhiệt độ làm việc | Đường thẳng đi qua gốc tọa độ | Hạn dòng LED, chia áp, định thiên mạch |
| **Dây tóc Vonfram** | $T$ tăng $\Rightarrow$ ion dao động mạnh $\Rightarrow R$ tăng nhanh | Đường cong uốn về phía trục $U$ ($I$ tăng chậm dần) | Đèn sợi đốt, đèn halogen |
| **Nhiệt điện trở NTC** | $T$ tăng $\Rightarrow$ mật độ hạt tải bán dẫn tăng mạnh $\Rightarrow R$ giảm nhanh | Đường cong uốn về phía trục $I$ | Cảm biến nhiệt tủ lạnh, đầu in 3D, BMS pin |
| **Nhiệt điện trở PTC** | $T$ vượt ngưỡng $\Rightarrow R$ tăng đột biến hàng nghìn lần | Dòng giảm mạnh sau ngưỡng điện áp | Cầu chì tự phục hồi, bảo vệ quá dòng |

> 🔬 **Thực tế & Thực hành Lab Sagedawn:** Mở chế độ `iv_curve` trong phòng Lab và chuyển đổi `loadType` giữa `resistor`, `bulb` và `ntc`, kéo thanh trượt `probeU` để quan sát sự khác biệt trực quan giữa đường tuyến tính và hai đường cong phi tuyến.

> ✅ **Ghi nhớ cốt lõi:** Điện trở đo bằng $R = \frac{U}{I}$; khi nhiệt độ tăng, điện trở kim loại (đèn sợi đốt) tăng do tăng va chạm mạng tinh thể, còn điện trở bán dẫn NTC giảm mạnh do mật độ hạt tải tự do tăng vọt.
""",
        "exercises": [
            {
                "source_label": "Cơ bản · Tính điện trở hạn dòng cho đèn LED",
                "prompt_markdown": "Khi đặt hiệu điện thế $U = 9,0\\text{ V}$ vào hai đầu một điện trở màng carbon, cường độ dòng điện chạy qua là $I = 15\\text{ mA}$. Tính giá trị điện trở $R$ và cường độ dòng điện chạy qua nó nếu hạ hiệu điện thế xuống còn $U' = 3,0\\text{ V}$ (coi nhiệt độ không đổi).",
                "hint_markdown": "Đổi $15\\text{ mA} = 0,015\\text{ A}$, tính $R = \\frac{U}{I}$ rồi tính $I' = \\frac{U'}{R}$.",
                "solution_markdown": "1. Giá trị điện trở:\n$$R = \\frac{U}{I} = \\frac{9,0}{0,015} = 600\\,\\Omega$$\n2. Cường độ dòng điện khi $U' = 3,0\\text{ V}$:\n$$I' = \\frac{U'}{R} = \\frac{3,0}{600} = 0,005\\text{ A} = 5,0\\text{ mA}$$",
                "lab_params": {"mode": "iv_curve", "loadType": "resistor", "probeU": 9.0, "baseR": 600},
            },
            {
                "source_label": "Cơ bản · Đọc điện trở từ đường đặc trưng vôn – ampe",
                "prompt_markdown": "Đường đặc trưng $I - U$ của hai điện trở kim loại $R_1, R_2$ ở nhiệt độ không đổi đều là đường thẳng đi qua gốc tọa độ. Tại $U = 12\\text{ V}$, cường độ dòng điện qua $R_1$ là $0,40\\text{ A}$ và qua $R_2$ là $0,15\\text{ A}$. Tính $R_1, R_2$ và cho biết đường nào có độ dốc lớn hơn.",
                "hint_markdown": "Độ dốc của đồ thị $I - U$ là $k = \\frac{1}{R}$.",
                "solution_markdown": "1. Tính giá trị từng điện trở:\n$$R_1 = \\frac{12}{0,40} = 30\\,\\Omega \\quad ; \\quad R_2 = \\frac{12}{0,15} = 80\\,\\Omega$$\n2. So sánh độ dốc: vì $k = \\frac{1}{R}$ và $R_1 < R_2$ nên $k_1 = \\frac{1}{30} > k_2 = \\frac{1}{80}$. Do đó đường đặc trưng của $R_1$ dốc hơn đường của $R_2$.",
                "lab_params": {"mode": "iv_curve", "loadType": "resistor", "probeU": 12.0, "baseR": 30},
            },
            {
                "source_label": "Thông hiểu · Điện trở dây tóc bóng đèn halogen ô tô",
                "prompt_markdown": "Một bóng đèn pha halogen $12\\text{ V}$ khi chưa bật (ở $25^\\circ\\text{C}$) có điện trở nguội $R_0 = 0,40\\,\\Omega$. Khi hoạt động bình thường ở hiệu điện thế $12\\text{ V}$, dòng điện qua đèn là $I = 4,5\\text{ A}$. Tính điện trở $R$ của dây tóc khi sáng bình thường và giải thích vì sao $R$ lớn hơn $R_0$ nhiều lần.",
                "hint_markdown": "Dùng $R = \\frac{U}{I}$ tại trạng thái sáng bình thường và liên hệ với dao động nhiệt của mạng tinh thể.",
                "solution_markdown": "1. Điện trở dây tóc khi sáng bình thường:\n$$R = \\frac{U}{I} = \\frac{12}{4,5} \\approx 2,67\\,\\Omega$$\n2. So sánh: $\\frac{R}{R_0} = \\frac{2,67}{0,40} \\approx 6,67$ lần.\n\n**Giải thích:** Khi đèn sáng, dây tóc Vonfram bị nung nóng lên khoảng $2500^\\circ\\text{C}$, làm các ion dương dao động nhiệt cực mạnh quanh nút mạng, tăng tần suất va chạm với electron tự do khiến điện trở tăng mạnh.",
                "lab_params": {"mode": "iv_curve", "loadType": "bulb", "probeU": 12.0, "baseR": 2.67},
            },
            {
                "source_label": "Thông hiểu · Cảm biến nhiệt điện trở NTC trong đầu in 3D",
                "prompt_markdown": "Đầu phun của một máy in 3D gắn cảm biến nhiệt điện trở NTC có điện trở $100\\text{ k}\\Omega$ ở nhiệt độ phòng $25^\\circ\\text{C}$ và giảm xuống còn $1,25\\text{ k}\\Omega$ khi đầu phun đạt $200^\\circ\\text{C}$. Nếu đặt điện áp đo không đổi $U = 5,0\\text{ V}$ vào cảm biến, tính cường độ dòng điện ở hai mức nhiệt độ đó.",
                "hint_markdown": "Đổi $\\text{k}\\Omega$ sang $\\Omega$ và áp dụng $I = \\frac{U}{R}$ cho từng trạng thái nhiệt độ.",
                "solution_markdown": "1. Ở nhiệt độ phòng $25^\\circ\\text{C}$ ($R_1 = 100\\,000\\,\\Omega$):\n$$I_1 = \\frac{5,0}{100\\,000} = 5,0 \\times 10^{-5}\\text{ A} = 50\\,\\mu\\text{A}$$\n2. Ở nhiệt độ in $200^\\circ\\text{C}$ ($R_2 = 1250\\,\\Omega$):\n$$I_2 = \\frac{5,0}{1250} = 4,0 \\times 10^{-3}\\text{ A} = 4,0\\text{ mA}$$\n\nKhi nhiệt độ tăng từ $25^\\circ\\text{C}$ lên $200^\\circ\\text{C}$, dòng điện qua cảm biến NTC tăng gấp $80$ lần.",
                "lab_params": {"mode": "iv_curve", "loadType": "ntc", "probeU": 5.0, "baseR": 1250},
            },
            {
                "source_label": "Vận dụng · Mạch ghép nối tiếp và song song hai điện trở",
                "prompt_markdown": "Cho hai điện trở $R_1 = 20\\,\\Omega$ và $R_2 = 60\\,\\Omega$ mắc vào nguồn điện áp không đổi $U = 24\\text{ V}$. Tính điện trở tương đương và cường độ dòng điện mạch chính trong hai trường hợp:\n\na) $R_1$ mắc nối tiếp với $R_2$.\n\nb) $R_1$ mắc song song với $R_2$.",
                "hint_markdown": "Dùng $R_{\\text{nt}} = R_1 + R_2$ và $R_{\\text{ss}} = \\frac{R_1 R_2}{R_1 + R_2}$.",
                "solution_markdown": "a) Mắc nối tiếp:\n$$R_{\\text{nt}} = 20 + 60 = 80\\,\\Omega \\implies I_{\\text{nt}} = \\frac{24}{80} = 0,30\\text{ A}$$\n\nb) Mắc song song:\n$$R_{\\text{ss}} = \\frac{20 \\times 60}{20 + 60} = 15\\,\\Omega \\implies I_{\\text{ss}} = \\frac{24}{15} = 1,6\\text{ A}$$",
            },
            {
                "source_label": "Vận dụng · Bảo vệ quá dòng bằng linh kiện PTC",
                "prompt_markdown": "Một cầu chì tự phục hồi PTC dùng để bảo vệ mạch nguồn $12\\text{ V}$ có điện trở $R_1 = 0,50\\,\\Omega$ khi mạch làm việc bình thường ở dòng $I_1 = 2,0\\text{ A}$. Khi tải bị chập, PTC nóng vượt ngưỡng làm điện trở tăng vọt lên $R_2 = 250\\,\\Omega$ và gánh toàn bộ điện áp $12\\text{ V}$. Tính độ sụt áp trên PTC lúc bình thường và cường độ dòng điện còn lại khi PTC kích hoạt bảo vệ.",
                "hint_markdown": "Tính $U_1 = I_1 R_1$ và $I_2 = \\frac{U}{R_2}$.",
                "solution_markdown": "1. Độ sụt áp trên PTC khi hoạt động bình thường:\n$$U_1 = I_1 R_1 = 2,0 \\times 0,50 = 1,0\\text{ V}$$\n2. Cường độ dòng điện duy trì khi PTC ngắt bảo vệ:\n$$I_2 = \\frac{12}{250} = 0,048\\text{ A} = 48\\text{ mA}$$\n\nNhờ $I_2$ rất nhỏ, mạch nguồn và dây dẫn được bảo vệ an toàn mà không cần thay cầu chì mới.",
            },
            {
                "source_label": "Vận dụng cao · Mạch phân áp với cảm biến nhiệt NTC",
                "prompt_markdown": "Một mạch cảnh báo nhiệt độ gồm cảm biến NTC mắc nối tiếp với điện trở chuẩn $R_0 = 10\\text{ k}\\Omega$ vào nguồn $U = 5,0\\text{ V}$. Điện áp tín hiệu $U_{\\text{ra}}$ được lấy trên hai đầu $R_0$. Biết ở $25^\\circ\\text{C}$ thì $R_{\\text{NTC}} = 10\\text{ k}\\Omega$. Khi nhiệt độ tăng tới ngưỡng cảnh báo, mạch đo được $U_{\\text{ra}} = 3,125\\text{ V}$. Tính $U_{\\text{ra}}$ ở $25^\\circ\\text{C}$ và giá trị $R_{\\text{NTC}}$ tại ngưỡng cảnh báo.",
                "hint_markdown": "Trong mạch nối tiếp, $I = \\frac{U_{\\text{ra}}}{R_0}$ và $U_{\\text{NTC}} = U - U_{\\text{ra}}$.",
                "solution_markdown": "1. Ở $25^\\circ\\text{C}$ ($R_{\\text{NTC}} = R_0 = 10\\text{ k}\\Omega$):\n$$U_{\\text{ra}} = U \\cdot \\frac{R_0}{R_0 + R_{\\text{NTC}}} = 5,0 \\times \\frac{10}{10 + 10} = 2,5\\text{ V}$$\n2. Tại ngưỡng cảnh báo ($U_{\\text{ra}} = 3,125\\text{ V}$):\n- Dòng điện trong mạch: $I = \\frac{3,125}{10\\,000} = 3,125 \\times 10^{-4}\\text{ A}$.\n- Điện áp trên cảm biến: $U_{\\text{NTC}} = 5,0 - 3,125 = 1,875\\text{ V}$.\n- Điện trở cảm biến NTC:\n$$R_{\\text{NTC}} = \\frac{1,875}{3,125 \\times 10^{-4}} = 6000\\,\\Omega = 6,0\\text{ k}\\Omega$$",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Đơn vị của điện trở trong hệ SI là:",
                "options": ["Vôn (V)", "Ampe (A)", "Ôm (Ω)", "Oát (W)"],
                "correct_index": 2,
                "explanation_markdown": "Đơn vị điện trở là Ôm ($\\Omega$), với $1\\,\\Omega = 1\\text{ V/A}$.",
            },
            {
                "prompt_markdown": "Biểu thức đúng của Định luật Ôm cho đoạn mạch thuần điện trở ở nhiệt độ không đổi là:",
                "options": ["$I = U \\cdot R$", "$I = \\frac{U}{R}$", "$I = \\frac{R}{U}$", "$U = \\frac{I}{R}$"],
                "correct_index": 1,
                "explanation_markdown": "Cường độ dòng điện tỉ lệ thuận với hiệu điện thế và tỉ lệ nghịch với điện trở: $I = \\frac{U}{R}$.",
            },
            {
                "prompt_markdown": "Đường đặc trưng vôn – ampe ($I - U$) của một điện trở kim loại ở nhiệt độ không đổi có dạng:",
                "options": [
                    "Đường cong đi lên ngày càng dốc",
                    "Đường thẳng đi qua gốc tọa độ",
                    "Đường thẳng song song với trục $U$",
                    "Đường parabol quay bề lõm xuống dưới",
                ],
                "correct_index": 1,
                "explanation_markdown": "Vì $I = \\frac{1}{R} U$ với $R = \\text{const}$ nên đồ thị $I - U$ là đường thẳng qua gốc tọa độ.",
            },
            {
                "prompt_markdown": "Khi đặt hiệu điện thế $18\\text{ V}$ vào hai đầu điện trở $45\\,\\Omega$, cường độ dòng điện chạy qua nó là:",
                "options": ["0,40 A", "2,5 A", "0,25 A", "810 A"],
                "correct_index": 0,
                "explanation_markdown": "$I = \\frac{U}{R} = \\frac{18}{45} = 0,40\\text{ A}$.",
            },
            {
                "prompt_markdown": "Nguyên nhân chủ yếu gây ra điện trở trong dây dẫn kim loại là:",
                "options": [
                    "Sự hút nhau giữa các electron tự do",
                    "Sự va chạm của electron tự do với các ion dương dao động quanh nút mạng tinh thể",
                    "Sự va chạm giữa các proton với nhau",
                    "Lực từ của Trái Đất tác dụng lên dòng điện",
                ],
                "correct_index": 1,
                "explanation_markdown": "Electron tự do khi trôi có hướng liên tục va chạm với các ion dương tại nút mạng tinh thể đang dao động nhiệt.",
            },
            {
                "prompt_markdown": "Khi bóng đèn sợi đốt Vonfram sáng mạnh lên, điện trở của dây tóc bóng đèn:",
                "options": ["Giảm dần về 0", "Không thay đổi", "Tăng lên rõ rệt do nhiệt độ tăng cao", "Tăng rồi giảm đột ngột"],
                "correct_index": 2,
                "explanation_markdown": "Nhiệt độ tăng làm dao động nhiệt của các ion dương mạnh lên, tăng cản trở electron nên điện trở kim loại tăng.",
            },
            {
                "prompt_markdown": "Đặc điểm đặc trưng của nhiệt điện trở loại NTC là khi nhiệt độ tăng thì điện trở của nó:",
                "options": ["Tăng tuyến tính", "Giảm mạnh", "Không đổi", "Bằng vô cùng"],
                "correct_index": 1,
                "explanation_markdown": "NTC (Negative Temperature Coefficient) có hệ số nhiệt điện trở âm: nhiệt độ tăng làm mật độ hạt tải bán dẫn tăng mạnh nên $R$ giảm nhanh.",
            },
            {
                "prompt_markdown": "Trên cùng một hệ trục $I - U$, đường đặc trưng của điện trở $R_1$ nằm phía trên (dốc hơn) đường đặc trưng của điện trở $R_2$. Kết luận đúng là:",
                "options": ["$R_1 > R_2$", "$R_1 < R_2$", "$R_1 = R_2$", "Không đủ dữ kiện so sánh"],
                "correct_index": 1,
                "explanation_markdown": "Độ dốc của đồ thị $I - U$ là $\\frac{1}{R}$; đường càng dốc thì $\\frac{1}{R}$ càng lớn nên $R$ càng nhỏ ($R_1 < R_2$).",
            },
            {
                "prompt_markdown": "Linh kiện nào thường được dùng làm cầu chì tự phục hồi để ngắt dòng khi xảy ra quá nhiệt/quá dòng?",
                "options": ["Điện trở màng carbon", "Nhiệt điện trở NTC", "Nhiệt điện trở PTC", "Dây dẫn siêu dẫn"],
                "correct_index": 2,
                "explanation_markdown": "Nhiệt điện trở PTC tăng điện trở đột biến khi nhiệt độ vượt ngưỡng, giúp hạn dòng sự cố tự động.",
            },
            {
                "prompt_markdown": "Nếu tăng hiệu điện thế hai đầu một điện trở thuần lên $3$ lần (giữ nhiệt độ không đổi) thì giá trị điện trở của nó:",
                "options": ["Tăng 3 lần", "Giảm 3 lần", "Không đổi", "Tăng 9 lần"],
                "correct_index": 2,
                "explanation_markdown": "Điện trở là đặc trưng của bản thân vật dẫn (phụ thuộc vật liệu, kích thước, nhiệt độ), không phụ thuộc vào $U$ hay $I$.",
            },
        ],
    },
    # =========================================================================
    # BÀI 24: NGUỒN ĐIỆN VÀ ĐỊNH LUẬT ÔM TOÀN MẠCH
    # =========================================================================
    {
        "id": "phys-11-kntt-bai-24",
        "subject_id": "physics",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương IV: Dòng điện & Mạch điện",
        "title": "Nguồn điện và Định luật Ôm toàn mạch",
        "summary": "Vai trò nguồn điện và lực lạ, định nghĩa suất điện động ℰ = A/q, điện trở trong r, hiệu điện thế mạch ngoài U = ℰ − Ir, định luật Ôm toàn mạch I = ℰ/(R + r) và hiện tượng đoản mạch.",
        "sim_type": "dc_circuit",
        "sim_config": {"focusTopic": "source_ohm", "mode": "source", "emf": 12.0, "rInt": 0.6, "rExt": 5.4},
        "sort_order": 24,
        "theory_markdown": r"""### I. Mục tiêu bài học (Chuẩn GDPT 2018)
- Trình bày được vai trò của **nguồn điện** và **lực lạ** trong việc duy trì hiệu điện thế và dòng điện lâu dài trong mạch kín.
- Định nghĩa và vận dụng được **suất điện động** $\mathcal{E} = \frac{A}{q}$, giải thích được vai trò của **điện trở trong** $r$ gây ra độ sụt áp $I r$.
- Vận dụng được **Định luật Ôm toàn mạch** $I = \frac{\mathcal{E}}{R + r}$, phân tích được hiện tượng **đoản mạch** và các biện pháp bảo vệ an toàn điện.

---

### 1. Nguồn điện, lực lạ và suất điện động

Để duy trì dòng điện liên tục trong mạch kín, cần có thiết bị tách và duy trì sự chênh lệch điện thế giữa hai cực gọi là **nguồn điện** (pin điện hóa, ắc quy, máy phát điện, pin mặt trời). Bên trong nguồn, các **lực lạ** (có bản chất hóa học, cơ học hoặc quang điện, khác với lực tĩnh điện) thực hiện công đưa điện tích dương dịch chuyển từ cực âm sang cực dương ngược chiều điện trường trong nguồn.

**Định nghĩa suất điện động của nguồn điện:**
$$\mathcal{E} = \frac{A}{q}$$

- Trong đó $A$ là công của lực lạ dịch chuyển một điện lượng dương $q$ bên trong nguồn từ cực âm đến cực dương.
- Đơn vị của suất điện động là **Vôn** ($\text{V}$), với $1\text{ V} = 1\text{ J/C}$. Về trị số, $\mathcal{E}$ bằng hiệu điện thế giữa hai cực của nguồn khi **mạch ngoài hở** ($I = 0$).

---

### 2. Điện trở trong và hiệu điện thế mạch ngoài

Mọi nguồn điện thực tế đều có vật liệu dẫn điện (dung dịch điện phân, cuộn dây, bản cực) bên trong nên luôn tồn tại **điện trở trong** $r$. Khi có dòng điện $I$ chạy qua mạch kín, một phần năng lượng bị hao hụt dưới dạng sụt áp nội bộ $U_{\text{trong}} = I r$.

![Sơ đồ mạch điện kín gồm nguồn điện có suất điện động và điện trở trong](/uploads/phys_diag/bai24_nguondien_om.svg)

**Hiệu điện thế giữa hai cực của nguồn khi mạch kín:**
$$U = \mathcal{E} - I \cdot r$$

---

### 3. Định luật Ôm toàn mạch và hiện tượng đoản mạch

Với mạch kín gồm nguồn điện $(\mathcal{E}, r)$ nối với mạch ngoài thuần điện trở tương đương $R$, vì $U = I R$ nên ta thu được:

**Định luật Ôm cho toàn mạch:**
$$I = \frac{\mathcal{E}}{R + r}$$

**Cường độ dòng điện đoản mạch ($R \to 0$):**
$$I_{\text{đm}} = \frac{\mathcal{E}}{r}$$

| Trạng thái mạch | Điều kiện mạch ngoài | Cường độ dòng điện $I$ | Hiệu điện thế hai cực $U$ | Đặc điểm thực tế |
| :--- | :---: | :---: | :---: | :--- |
| **Mạch hở** | $R \to \infty$ | $I = 0$ | $U = \mathcal{E}$ | Dùng vôn kế số đo gần đúng $\mathcal{E}$ |
| **Hoạt động bình thường** | $R > 0$ | $I = \frac{\mathcal{E}}{R + r}$ | $U = \mathcal{E} - I r < \mathcal{E}$ | Tải nhận công suất hữu ích $U I$ |
| **Đoản mạch (ngắn mạch)** | $R \approx 0$ | $I_{\text{đm}} = \frac{\mathcal{E}}{r}$ (rất lớn) | $U \approx 0$ | Gây quá nhiệt, hỏng nguồn, cháy nổ |

> 💡 **Lưu ý giải toán:** Khi ghép $n$ nguồn giống nhau $(\mathcal{E}_0, r_0)$ **nối tiếp**, bộ nguồn tương đương có $\mathcal{E}_b = n \mathcal{E}_0$ và $r_b = n r_0$; nếu ghép $m$ nguồn giống nhau **song song**, $\mathcal{E}_b = \mathcal{E}_0$ và $r_b = \frac{r_0}{m}$.

> 🔬 **Thực tế & Thực hành Lab Sagedawn:** Trong phòng Lab (`mode: source`), hãy giảm `rExt` tiến gần $0$ để quan sát dòng điện tăng vọt tới $I_{\text{đm}}$ trong khi hiệu điện thế hai cực $U$ tụt sâu về gần $0\text{ V}$. Đây là lý do mọi mạch điện thực tế đều phải lắp cầu chì hoặc aptomat (MCB).

> ✅ **Ghi nhớ cốt lõi:** Suất điện động $\mathcal{E} = \frac{A}{q}$ đặc trưng cho khả năng sinh công của nguồn; trong mạch kín thuần trở, $I = \frac{\mathcal{E}}{R + r}$ và $U = \mathcal{E} - I r$.
""",
        "exercises": [
            {
                "source_label": "Cơ bản · Tính suất điện động của cell pin Li-ion",
                "prompt_markdown": "Bên trong một cell pin Li-ion 18650, lực lạ thực hiện công $A = 7,4\\text{ J}$ để dịch chuyển một điện lượng $q = 2,0\\text{ C}$ từ cực âm sang cực dương. Tính suất điện động $\\mathcal{E}$ của cell pin này.",
                "hint_markdown": "Áp dụng trực tiếp công thức $\\mathcal{E} = \\frac{A}{q}$.",
                "solution_markdown": "Suất điện động của cell pin Li-ion:\n$$\\mathcal{E} = \\frac{A}{q} = \\frac{7,4}{2,0} = 3,7\\text{ V}$$",
            },
            {
                "source_label": "Cơ bản · Dòng điện và hiệu điện thế mạch ngoài",
                "prompt_markdown": "Một nguồn điện có suất điện động $\\mathcal{E} = 9,0\\text{ V}$, điện trở trong $r = 1,0\\,\\Omega$ được mắc với điện trở mạch ngoài $R = 8,0\\,\\Omega$ thành mạch kín. Tính cường độ dòng điện $I$ chạy trong mạch và hiệu điện thế $U$ giữa hai cực của nguồn.",
                "hint_markdown": "Dùng $I = \\frac{\\mathcal{E}}{R + r}$ và $U = I R$ (hoặc $U = \\mathcal{E} - I r$).",
                "solution_markdown": "1. Cường độ dòng điện trong mạch kín:\n$$I = \\frac{\\mathcal{E}}{R + r} = \\frac{9,0}{8,0 + 1,0} = 1,0\\text{ A}$$\n2. Hiệu điện thế giữa hai cực nguồn:\n$$U = \\mathcal{E} - I r = 9,0 - 1,0 \\times 1,0 = 8,0\\text{ V}$$",
                "lab_params": {"focusTopic": "source_ohm", "mode": "source", "emf": 9.0, "rInt": 1.0, "rExt": 8.0},
            },
            {
                "source_label": "Thông hiểu · Độ sụt áp trên ắc quy khởi động ô tô",
                "prompt_markdown": "Một ắc quy khởi động ô tô có suất điện động $\\mathcal{E} = 12,6\\text{ V}$ và điện trở trong $r = 0,04\\,\\Omega$. Khi người lái vặn chìa khóa đề nổ, mô-tơ khởi động rút dòng điện $I = 90\\text{ A}$. Tính hiệu điện thế giữa hai cực ắc quy lúc đề nổ và dòng đoản mạch cực đại nếu vô tình làm chập hai cọc bình.",
                "hint_markdown": "Áp dụng $U = \\mathcal{E} - I r$ và $I_{\\text{đm}} = \\frac{\\mathcal{E}}{r}$.",
                "solution_markdown": "1. Hiệu điện thế hai cực ắc quy khi đề nổ:\n$$U = \\mathcal{E} - I r = 12,6 - 90 \\times 0,04 = 9,0\\text{ V}$$\n2. Cường độ dòng điện đoản mạch cực đại:\n$$I_{\\text{đm}} = \\frac{\\mathcal{E}}{r} = \\frac{12,6}{0,04} = 315\\text{ A}$$\n\nDòng đoản mạch rất lớn dễ làm nóng chảy dây dẫn và gây cháy nổ ắc quy.",
            },
            {
                "source_label": "Thông hiểu · Xác định điện trở ngoài từ độ sụt áp",
                "prompt_markdown": "Một nguồn điện có $\\mathcal{E} = 15\\text{ V}$, $r = 0,5\\,\\Omega$ cấp điện cho một tải thuần trở $R$. Vôn kế mắc vào hai cực nguồn chỉ $U = 13,5\\text{ V}$. Tính cường độ dòng điện chạy trong mạch và giá trị điện trở tải $R$.",
                "hint_markdown": "Từ $U = \\mathcal{E} - I r$ rút ra $I$, sau đó tính $R = \\frac{U}{I}$.",
                "solution_markdown": "1. Cường độ dòng điện trong mạch:\n$$I = \\frac{\\mathcal{E} - U}{r} = \\frac{15 - 13,5}{0,5} = 3,0\\text{ A}$$\n2. Giá trị điện trở mạch ngoài:\n$$R = \\frac{U}{I} = \\frac{13,5}{3,0} = 4,5\\,\\Omega$$",
                "lab_params": {"focusTopic": "source_ohm", "mode": "source", "emf": 15.0, "rInt": 0.5, "rExt": 4.5},
            },
            {
                "source_label": "Vận dụng · Tìm suất điện động và điện trở trong qua hai phép đo",
                "prompt_markdown": "Mắc nguồn điện $(\\mathcal{E}, r)$ với điện trở ngoài $R_1 = 4,0\\,\\Omega$ thì dòng điện trong mạch là $I_1 = 2,0\\text{ A}$. Thay $R_1$ bằng $R_2 = 10,0\\,\\Omega$ thì dòng điện giảm xuống còn $I_2 = 1,0\\text{ A}$. Xác định suất điện động $\\mathcal{E}$ và điện trở trong $r$ của nguồn.",
                "hint_markdown": "Lập hệ phương trình $\\mathcal{E} = I_1(R_1 + r)$ và $\\mathcal{E} = I_2(R_2 + r)$.",
                "solution_markdown": "Áp dụng Định luật Ôm toàn mạch cho hai trường hợp:\n$$\\begin{cases} \\mathcal{E} = 2,0 \\cdot (4,0 + r) \\\\ \\mathcal{E} = 1,0 \\cdot (10,0 + r) \\end{cases}$$\n\nCho hai vế phải bằng nhau:\n$$8,0 + 2r = 10,0 + r \\implies r = 2,0\\,\\Omega$$\n\nThay $r = 2,0\\,\\Omega$ vào phương trình thứ hai:\n$$\\mathcal{E} = 1,0 \\times (10,0 + 2,0) = 12,0\\text{ V}$$",
                "lab_params": {"focusTopic": "source_ohm", "mode": "source", "emf": 12.0, "rInt": 2.0, "rExt": 4.0},
            },
            {
                "source_label": "Vận dụng · Mạch hỗn hợp nối tiếp và song song",
                "prompt_markdown": "Một nguồn điện có $\\mathcal{E} = 18\\text{ V}$, $r = 1,0\\,\\Omega$ cấp điện cho mạch ngoài gồm $R_1 = 6,0\\,\\Omega$ mắc song song với $R_2 = 12,0\\,\\Omega$, cụm này mắc nối tiếp với $R_3 = 4,0\\,\\Omega$. Tính cường độ dòng điện mạch chính và cường độ dòng điện qua từng điện trở $R_1, R_2$.",
                "hint_markdown": "Tính $R_{12}$, sau đó tính $R_N = R_{12} + R_3$, rồi áp dụng Định luật Ôm toàn mạch.",
                "solution_markdown": "1. Điện trở tương đương mạch ngoài:\n$$R_{12} = \\frac{6,0 \\times 12,0}{6,0 + 12,0} = 4,0\\,\\Omega \\implies R_N = R_{12} + R_3 = 4,0 + 4,0 = 8,0\\,\\Omega$$\n2. Cường độ dòng điện mạch chính:\n$$I = \\frac{\\mathcal{E}}{R_N + r} = \\frac{18}{8,0 + 1,0} = 2,0\\text{ A}$$\n3. Hiệu điện thế trên cụm song song: $U_{12} = I \\cdot R_{12} = 2,0 \\times 4,0 = 8,0\\text{ V}$.\n4. Dòng điện qua từng nhánh:\n$$I_1 = \\frac{8,0}{6,0} \\approx 1,33\\text{ A} \\quad ; \\quad I_2 = \\frac{8,0}{12,0} \\approx 0,67\\text{ A}$$",
                "lab_params": {"focusTopic": "source_ohm", "mode": "source", "emf": 18.0, "rInt": 1.0, "rExt": 8.0},
            },
            {
                "source_label": "Vận dụng cao · Bộ pin ghép nối tiếp và hiệu suất nguồn",
                "prompt_markdown": "Một bộ pin máy khoan cầm tay gồm $5$ cell pin giống nhau ghép nối tiếp, mỗi cell có $\\mathcal{E}_0 = 3,6\\text{ V}$ và $r_0 = 0,08\\,\\Omega$.\n\na) Tính suất điện động và điện trở trong của bộ pin.\n\nb) Khi cấp điện cho tải thuần trở $R$ sao cho hiệu suất của bộ pin đạt $H = \\frac{U}{\\mathcal{E}_b} = 90\\%$, tính giá trị $R$ và cường độ dòng điện qua mạch.",
                "hint_markdown": "Bộ $n$ nguồn nối tiếp có $\\mathcal{E}_b = n\\mathcal{E}_0, r_b = n r_0$; hiệu suất $H = \\frac{R}{R + r_b}$.",
                "solution_markdown": "a) Thông số bộ pin nối tiếp:\n$$\\mathcal{E}_b = 5 \\times 3,6 = 18,0\\text{ V} \\quad ; \\quad r_b = 5 \\times 0,08 = 0,40\\,\\Omega$$\n\nb) Từ công thức hiệu suất nguồn:\n$$H = \\frac{R}{R + r_b} = 0,90 \\implies R = 9 r_b = 9 \\times 0,40 = 3,6\\,\\Omega$$\nCường độ dòng điện trong mạch:\n$$I = \\frac{\\mathcal{E}_b}{R + r_b} = \\frac{18,0}{3,6 + 0,40} = 4,5\\text{ A}$$",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Suất điện động của nguồn điện đặc trưng cho:",
                "options": [
                    "Khả năng tích điện của nguồn",
                    "Khả năng thực hiện công của lực lạ bên trong nguồn",
                    "Mức độ cản trở dòng điện của mạch ngoài",
                    "Nhiệt lượng tỏa ra trên dây dẫn",
                ],
                "correct_index": 1,
                "explanation_markdown": "Suất điện động $\\mathcal{E} = \\frac{A}{q}$ đặc trưng cho khả năng sinh công của lực lạ dịch chuyển điện tích bên trong nguồn.",
            },
            {
                "prompt_markdown": "Đơn vị đo suất điện động là:",
                "options": ["Jun (J)", "Oát (W)", "Vôn (V)", "Ampe (A)"],
                "correct_index": 2,
                "explanation_markdown": "Suất điện động có đơn vị là Vôn ($\\text{V}$), với $1\\text{ V} = 1\\text{ J/C}$.",
            },
            {
                "prompt_markdown": "Khi mạch ngoài hở ($I = 0$), hiệu điện thế giữa hai cực của nguồn điện bằng:",
                "options": ["0 V", "Suất điện động $\\mathcal{E}$ của nguồn", "Tích $I r$", "Một nửa suất điện động"],
                "correct_index": 1,
                "explanation_markdown": "Từ $U = \\mathcal{E} - I r$, khi $I = 0$ thì $U = \\mathcal{E}$.",
            },
            {
                "prompt_markdown": "Biểu thức của Định luật Ôm cho toàn mạch gồm nguồn $(\\mathcal{E}, r)$ và mạch ngoài thuần trở $R$ là:",
                "options": ["$I = \\frac{\\mathcal{E}}{R - r}$", "$I = \\frac{\\mathcal{E}}{R + r}$", "$I = \\frac{\\mathcal{E} + r}{R}$", "$I = \\mathcal{E}(R + r)$"],
                "correct_index": 1,
                "explanation_markdown": "Định luật Ôm toàn mạch: $I = \\frac{\\mathcal{E}}{R + r}$.",
            },
            {
                "prompt_markdown": "Nguồn điện có $\\mathcal{E} = 12\\text{ V}, r = 1,5\\,\\Omega$ mắc với $R = 4,5\\,\\Omega$. Cường độ dòng điện trong mạch là:",
                "options": ["2,0 A", "2,67 A", "8,0 A", "1,5 A"],
                "correct_index": 0,
                "explanation_markdown": "$I = \\frac{12}{4,5 + 1,5} = 2,0\\text{ A}$.",
            },
            {
                "prompt_markdown": "Hiện tượng đoản mạch xảy ra khi:",
                "options": [
                    "Điện trở mạch ngoài tăng rất lớn",
                    "Nối trực tiếp hai cực của nguồn bằng dây dẫn có điện trở rất nhỏ ($R \\approx 0$)",
                    "Ngắt công tắc của mạch điện",
                    "Dùng nguồn điện có suất điện động nhỏ",
                ],
                "correct_index": 1,
                "explanation_markdown": "Khi $R \\approx 0$, dòng điện tăng vọt tới $I_{\\text{đm}} = \\frac{\\mathcal{E}}{r}$, gọi là hiện tượng đoản mạch.",
            },
            {
                "prompt_markdown": "Một nguồn điện có $\\mathcal{E} = 6,0\\text{ V}, r = 0,5\\,\\Omega$ đang cấp dòng $I = 2,0\\text{ A}$ cho mạch ngoài. Hiệu điện thế giữa hai cực nguồn là:",
                "options": ["6,0 V", "5,0 V", "7,0 V", "4,0 V"],
                "correct_index": 1,
                "explanation_markdown": "$U = \\mathcal{E} - I r = 6,0 - 2,0 \\times 0,5 = 5,0\\text{ V}$.",
            },
            {
                "prompt_markdown": "Bên trong nguồn điện, lực lạ có tác dụng dịch chuyển các điện tích dương:",
                "options": [
                    "Từ cực dương sang cực âm",
                    "Từ cực âm sang cực dương ngược chiều điện trường trong nguồn",
                    "Theo phương vuông góc với hai bản cực",
                    "Chỉ khi mạch ngoài bị đoản mạch",
                ],
                "correct_index": 1,
                "explanation_markdown": "Lực lạ thắng lực tĩnh điện để đẩy điện tích dương từ cực âm về cực dương, duy trì hiệu điện thế hai cực.",
            },
            {
                "prompt_markdown": "Khi giảm điện trở mạch ngoài $R$ của một mạch kín thì hiệu điện thế $U$ giữa hai cực của nguồn thực tế ($r > 0$) sẽ:",
                "options": ["Tăng lên", "Giảm xuống", "Không thay đổi", "Tăng rồi giảm"],
                "correct_index": 1,
                "explanation_markdown": "Khi $R$ giảm thì $I = \\frac{\\mathcal{E}}{R + r}$ tăng, do đó $U = \\mathcal{E} - I r$ giảm xuống.",
            },
            {
                "prompt_markdown": "Ghép nối tiếp $4$ pin giống nhau, mỗi pin có $\\mathcal{E}_0 = 1,5\\text{ V}, r_0 = 0,25\\,\\Omega$. Bộ pin thu được có:",
                "options": [
                    "$\\mathcal{E}_b = 1,5\\text{ V}; r_b = 1,0\\,\\Omega$",
                    "$\\mathcal{E}_b = 6,0\\text{ V}; r_b = 0,25\\,\\Omega$",
                    "$\\mathcal{E}_b = 6,0\\text{ V}; r_b = 1,0\\,\\Omega$",
                    "$\\mathcal{E}_b = 6,0\\text{ V}; r_b = 0,0625\\,\\Omega$",
                ],
                "correct_index": 2,
                "explanation_markdown": "Ghép nối tiếp $4$ nguồn giống nhau: $\\mathcal{E}_b = 4 \\times 1,5 = 6,0\\text{ V}$ và $r_b = 4 \\times 0,25 = 1,0\\,\\Omega$.",
            },
        ],
    },
    # =========================================================================
    # BÀI 25: NĂNG LƯỢNG VÀ CÔNG SUẤT ĐIỆN
    # =========================================================================
    {
        "id": "phys-11-kntt-bai-25",
        "subject_id": "physics",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương IV: Dòng điện & Mạch điện",
        "title": "Năng lượng và Công suất điện",
        "summary": "Năng lượng điện tiêu thụ W = A = UIt, định luật Jun – Len-xơ Q = I²Rt, đơn vị J và kW·h, công suất điện P = UI, công suất nguồn điện và hiệu suất truyền tải năng lượng trong mạch kín.",
        "sim_type": "dc_circuit",
        "sim_config": {"focusTopic": "energy_power", "mode": "source", "emf": 12.0, "rInt": 2.0, "rExt": 4.0, "timeSec": 60},
        "sort_order": 25,
        "theory_markdown": r"""### I. Mục tiêu bài học (Chuẩn GDPT 2018)
- Vận dụng được công thức tính **năng lượng điện tiêu thụ** $W = U I t$ và nhiệt lượng tỏa ra trên đoạn mạch thuần điện trở $Q = I^2 R t = \frac{U^2}{R} t$.
- Tính được **công suất điện** $P = U I$, quy đổi thành thạo giữa Jun ($\text{J}$) và kilôoát giờ ($\text{kW}\cdot\text{h}$) để ước tính hóa đơn tiền điện sinh hoạt.
- Phân tích được năng lượng, công suất của **nguồn điện**, định luật bảo toàn năng lượng trong mạch kín và điều kiện đạt công suất mạch ngoài cực đại.

---

### 1. Năng lượng tiêu thụ của đoạn mạch và định luật Jun – Len-xơ

Năng lượng điện mà một đoạn mạch tiêu thụ trong thời gian $t$ bằng công của lực điện thực hiện khi dịch chuyển điện lượng $q = I t$ qua hiệu điện thế $U$.

**Năng lượng điện tiêu thụ của đoạn mạch:**
$$W = A = U \cdot I \cdot t$$

Nếu đoạn mạch chỉ chứa điện trở thuần $R$, toàn bộ điện năng chuyển hóa thành nhiệt năng theo **định luật Jun – Len-xơ**:

**Nhiệt lượng tỏa ra trên đoạn mạch thuần trở:**
$$Q = I^2 \cdot R \cdot t = \frac{U^2}{R} \cdot t$$

- Đơn vị năng lượng trong hệ SI là **Jun** ($\text{J}$). Trong đo đếm điện năng dân dụng (công tơ điện), đơn vị phổ biến là **kilôoát giờ** ($\text{kW}\cdot\text{h}$, thường gọi là $1$ "số điện"):

**Quy đổi đơn vị điện năng:**
$$1\text{ kW}\cdot\text{h} = 1000\text{ W} \times 3600\text{ s} = 3,6 \times 10^6\text{ J} = 3600\text{ kJ}$$

---

### 2. Công suất tiêu thụ điện và thông số định mức

Công suất tiêu thụ điện của một đoạn mạch là năng lượng điện mà đoạn mạch tiêu thụ trong một đơn vị thời gian.

![Sơ đồ chuyển hóa năng lượng và công suất tiêu thụ trong mạch điện](/uploads/phys_diag/bai25_congsuat.svg)

**Công suất tiêu thụ điện của đoạn mạch:**
$$P = \frac{W}{t} = U \cdot I$$

Với đoạn mạch thuần trở $R$:

**Công suất tỏa nhiệt trên điện trở thuần:**
$$P = I^2 \cdot R = \frac{U^2}{R}$$

- Mọi thiết bị điện đều ghi cặp thông số định mức $(U_{\text{đm}} - P_{\text{đm}})$, cho biết công suất tiêu thụ đúng bằng $P_{\text{đm}}$ khi đặt đúng hiệu điện thế $U = U_{\text{đm}}$. Từ đó suy ra điện trở danh định $R = \frac{U_{\text{đm}}^2}{P_{\text{đm}}}$ và dòng định mức $I_{\text{đm}} = \frac{P_{\text{đm}}}{U_{\text{đm}}}$.

---

### 3. Năng lượng, công suất nguồn điện và hiệu suất mạch kín

Trong mạch kín, nguồn điện $(\mathcal{E}, r)$ sinh ra tổng năng lượng $A_{\text{ng}} = \mathcal{E} I t$; một phần cung cấp cho mạch ngoài $U I t$, phần còn lại tỏa nhiệt hao phí ngay bên trong nguồn $I^2 r t$.

**Công suất nguồn điện và bảo toàn năng lượng:**
$$P_{\text{ng}} = \mathcal{E} \cdot I = U \cdot I + I^2 \cdot r$$

**Hiệu suất của nguồn điện:**
$$H = \frac{P_{\text{ngoài}}}{P_{\text{ng}}} = \frac{U}{\mathcal{E}} = \frac{R}{R + r}$$

| Đại lượng | Biểu thức tổng quát | Đoạn mạch thuần trở $R$ | Đơn vị SI |
| :--- | :---: | :---: | :---: |
| Điện năng tiêu thụ mạch ngoài | $W = U I t$ | $Q = I^2 R t = \frac{U^2}{R} t$ | $\text{J}$ (hoặc $\text{kW}\cdot\text{h}$) |
| Công suất mạch ngoài | $P = U I$ | $P = I^2 R = \frac{U^2}{R}$ | $\text{W}$ |
| Công suất nguồn điện | $P_{\text{ng}} = \mathcal{E} I$ | $P_{\text{ng}} = \frac{\mathcal{E}^2}{R + r}$ | $\text{W}$ |
| Công suất mạch ngoài cực đại | $P_{\max} = \frac{\mathcal{E}^2}{4 r}$ | Đạt được khi $R = r$ ($H = 50\%$) | $\text{W}$ |

> 💡 **Lưu ý giải toán:** Khi mạch ngoài có biến trở $R$ thay đổi, nếu tồn tại hai giá trị $R_1 \ne R_2$ cho cùng một công suất mạch ngoài $P_N$ thì chúng luôn thỏa mãn hệ thức đẹp $R_1 \cdot R_2 = r^2$.

> 🔬 **Thực tế & Thực hành Lab Sagedawn:** Chọn `focusTopic: energy_power` trong phòng Lab, điều chỉnh `rExt` bằng đúng `rInt` để kiểm chứng công suất mạch ngoài đạt đỉnh $P_{\max} = \frac{\mathcal{E}^2}{4r}$ và theo dõi năng lượng tích lũy trong `timeSec` giây.

> ✅ **Ghi nhớ cốt lõi:** $W = U I t$, $P = U I$, $1\text{ kW}\cdot\text{h} = 3,6 \times 10^6\text{ J}$; trong mạch kín $\mathcal{E} I = U I + I^2 r$ và công suất mạch ngoài đạt cực đại khi $R = r$.
""",
        "exercises": [
            {
                "source_label": "Cơ bản · Tính điện năng và tiền điện bình nóng lạnh",
                "prompt_markdown": "Một bình nóng lạnh gia đình ghi $220\\text{ V} - 2500\\text{ W}$ hoạt động đúng hiệu điện thế định mức trung bình $45\\text{ phút}$ mỗi ngày. Tính điện năng tiêu thụ (theo $\\text{kW}\\cdot\\text{h}$) và số tiền điện phải trả trong $30\\text{ ngày}$, biết đơn giá điện trung bình là $2400\\text{ đồng/kW}\\cdot\\text{h}$.",
                "hint_markdown": "Đổi $P = 2,5\\text{ kW}$ và $45\\text{ phút} = 0,75\\text{ giờ}$, sau đó nhân với $30$ ngày.",
                "solution_markdown": "1. Điện năng tiêu thụ mỗi ngày:\n$$W_1 = P \\cdot t_1 = 2,5 \\times 0,75 = 1,875\\text{ kW}\\cdot\\text{h}$$\n2. Tổng điện năng tiêu thụ trong $30$ ngày:\n$$W = 30 \\times 1,875 = 56,25\\text{ kW}\\cdot\\text{h}$$\n3. Số tiền điện phải trả:\n$$T = 56,25 \\times 2400 = 135\\,000\\text{ đồng}$$",
            },
            {
                "source_label": "Cơ bản · Công suất và nhiệt lượng tỏa ra trên điện trở tải",
                "prompt_markdown": "Cho mạch điện kín gồm nguồn điện $\\mathcal{E} = 12\\text{ V}$, $r = 1,0\\,\\Omega$ mắc với điện trở mạch ngoài $R = 5,0\\,\\Omega$ hoạt động liên tục trong $t = 120\\text{ s}$. Tính công suất tiêu thụ và nhiệt lượng tỏa ra trên điện trở $R$.",
                "hint_markdown": "Tính $I = \\frac{\\mathcal{E}}{R + r}$, sau đó tính $P_R = I^2 R$ và $Q_R = P_R t$.",
                "solution_markdown": "1. Cường độ dòng điện trong mạch:\n$$I = \\frac{12}{5,0 + 1,0} = 2,0\\text{ A}$$\n2. Công suất tiêu thụ trên $R$:\n$$P_R = I^2 R = 2,0^2 \\times 5,0 = 20\\text{ W}$$\n3. Nhiệt lượng tỏa ra trên $R$ trong $120\\text{ s}$:\n$$Q_R = P_R \\cdot t = 20 \\times 120 = 2400\\text{ J}$$",
                "lab_params": {"focusTopic": "energy_power", "mode": "source", "emf": 12.0, "rInt": 1.0, "rExt": 5.0, "timeSec": 120},
            },
            {
                "source_label": "Thông hiểu · Công suất nguồn, hao phí nội bộ và hiệu suất",
                "prompt_markdown": "Một nguồn điện có $\\mathcal{E} = 24\\text{ V}$, $r = 2,0\\,\\Omega$ cung cấp điện cho tải thuần trở $R = 10,0\\,\\Omega$ trong $60\\text{ s}$. Tính công suất của nguồn, công suất hao phí bên trong nguồn và hiệu suất của nguồn điện.",
                "hint_markdown": "Dùng $P_{\\text{ng}} = \\mathcal{E} I$, $P_r = I^2 r$ và $H = \\frac{R}{R + r}$.",
                "solution_markdown": "1. Cường độ dòng điện mạch kín:\n$$I = \\frac{24}{10,0 + 2,0} = 2,0\\text{ A}$$\n2. Công suất của nguồn điện:\n$$P_{\\text{ng}} = \\mathcal{E} I = 24 \\times 2,0 = 48\\text{ W}$$\n3. Công suất tỏa nhiệt hao phí trong nguồn:\n$$P_r = I^2 r = 2,0^2 \\times 2,0 = 8,0\\text{ W}$$\n4. Hiệu suất của nguồn:\n$$H = \\frac{R}{R + r} = \\frac{10,0}{12,0} \\approx 83,3\\%$$",
                "lab_params": {"focusTopic": "energy_power", "mode": "source", "emf": 24.0, "rInt": 2.0, "rExt": 10.0, "timeSec": 60},
            },
            {
                "source_label": "Thông hiểu · Hiệu quả kinh tế khi chuyển sang đèn LED",
                "prompt_markdown": "Một phòng học thay toàn bộ $12$ bóng đèn sợi đốt công suất $60\\text{ W}$ bằng $12$ bóng đèn LED công suất $12\\text{ W}$ cho độ sáng tương đương. Trung bình mỗi ngày bật đèn $5\\text{ giờ}$, mỗi tháng học $24\\text{ ngày}$. Tính điện năng ($\\text{kW}\\cdot\\text{h}$) và số tiền điện tiết kiệm được trong $1\\text{ năm}$ ($12\\text{ tháng}$) với đơn giá $2500\\text{ đồng/kW}\\cdot\\text{h}$.",
                "hint_markdown": "Tính tổng công suất giảm $\\Delta P = 12(60 - 12)$ (W), đổi sang kW rồi nhân tổng số giờ chiếu sáng trong $1$ năm.",
                "solution_markdown": "1. Công suất điện giảm được:\n$$\\Delta P = 12 \\times (60 - 12) = 576\\text{ W} = 0,576\\text{ kW}$$\n2. Tổng thời gian chiếu sáng trong $1$ năm:\n$$t = 5 \\times 24 \\times 12 = 1440\\text{ giờ}$$\n3. Điện năng và chi phí tiết kiệm được:\n$$\\Delta W = 0,576 \\times 1440 = 829,44\\text{ kW}\\cdot\\text{h}$$\n$$\\Delta T = 829,44 \\times 2500 = 2\\,073\\,600\\text{ đồng}$$",
            },
            {
                "source_label": "Vận dụng · Thời gian đun sôi nước của ấm siêu tốc",
                "prompt_markdown": "Một ấm siêu tốc ghi $220\\text{ V} - 1800\\text{ W}$ hoạt động ở đúng hiệu điện thế $220\\text{ V}$ dùng để đun sôi $1,5\\text{ lít}$ nước ($m = 1,5\\text{ kg}$, nhiệt dung riêng $c = 4200\\text{ J/(kg}\\cdot\\text{K)}$) từ $25^\\circ\\text{C}$ lên $100^\\circ\\text{C}$. Biết hiệu suất đun của ấm là $87,5\\%$. Tính thời gian đun sôi lượng nước trên.",
                "hint_markdown": "Tính nhiệt lượng có ích $Q_i = m c \\Delta t$, suy ra điện năng tiêu thụ $A = \\frac{Q_i}{H}$, rồi tìm $t = \\frac{A}{P}$.",
                "solution_markdown": "1. Nhiệt lượng có ích cần cung cấp cho nước:\n$$Q_i = m c \\Delta t = 1,5 \\times 4200 \\times (100 - 25) = 472\\,500\\text{ J}$$\n2. Điện năng ấm tiêu thụ:\n$$A = \\frac{Q_i}{H} = \\frac{472\\,500}{0,875} = 540\\,000\\text{ J}$$\n3. Thời gian đun sôi nước:\n$$t = \\frac{A}{P} = \\frac{540\\,000}{1800} = 300\\text{ s} = 5\\text{ phút}$$",
            },
            {
                "source_label": "Vận dụng · Công suất thực tế của hai đèn mắc nối tiếp",
                "prompt_markdown": "Hai bóng đèn Đ₁ ($6\\text{ V} - 3\\text{ W}$) và Đ₂ ($6\\text{ V} - 6\\text{ W}$) mắc nối tiếp với nhau rồi nối vào nguồn $\\mathcal{E} = 15\\text{ V}$, $r = 2,0\\,\\Omega$. Coi điện trở mỗi đèn không đổi theo nhiệt độ. Tính công suất tiêu thụ thực tế của từng đèn và nhận xét độ sáng của chúng.",
                "hint_markdown": "Tính $R_1, R_2$ từ thông số định mức, tìm dòng mạch chính $I$, rồi tính $P_1 = I^2 R_1$ và $P_2 = I^2 R_2$.",
                "solution_markdown": "1. Điện trở và dòng định mức của từng đèn:\n$$R_1 = \\frac{6^2}{3} = 12\\,\\Omega \\; (I_{\\text{đm}1} = 0,5\\text{ A}) \\quad ; \\quad R_2 = \\frac{6^2}{6} = 6\\,\\Omega \\; (I_{\\text{đm}2} = 1,0\\text{ A})$$\n2. Cường độ dòng điện mạch chính:\n$$I = \\frac{15}{12 + 6 + 2,0} = 0,75\\text{ A}$$\n3. Công suất thực tế:\n$$P_1 = 0,75^2 \\times 12 = 6,75\\text{ W} > 3\\text{ W} \\quad ; \\quad P_2 = 0,75^2 \\times 6 = 3,375\\text{ W} < 6\\text{ W}$$\n\nĐèn Đ₁ sáng quá mức bình thường (dễ cháy), còn đèn Đ₂ sáng yếu hơn định mức.",
                "lab_params": {"focusTopic": "energy_power", "mode": "source", "emf": 15.0, "rInt": 2.0, "rExt": 18.0, "timeSec": 60},
            },
            {
                "source_label": "Vận dụng cao · Công suất mạch ngoài cực đại và hai giá trị biến trở",
                "prompt_markdown": "Một nguồn điện có $\\mathcal{E} = 12\\text{ V}$, $r = 3,0\\,\\Omega$ mắc với biến trở $R$.\n\na) Tìm giá trị $R$ để công suất tiêu thụ mạch ngoài đạt cực đại $P_{\\max}$ và tính $P_{\\max}$.\n\nb) Tìm hai giá trị $R_1, R_2$ của biến trở sao cho công suất mạch ngoài trong cả hai trường hợp đều bằng $9,0\\text{ W}$.",
                "hint_markdown": "Áp dụng bất đẳng thức Cô-si cho $P = \\frac{\\mathcal{E}^2}{(\\sqrt{R} + r/\\sqrt{R})^2}$; ở câu (b) giải phương trình bậc hai theo $R$.",
                "solution_markdown": "a) Công suất mạch ngoài:\n$$P = I^2 R = \\frac{\\mathcal{E}^2 R}{(R + r)^2} = \\frac{\\mathcal{E}^2}{\\left(\\sqrt{R} + \\frac{r}{\\sqrt{R}}\\right)^2} \\le \\frac{\\mathcal{E}^2}{4r}$$\n\nDấu bằng xảy ra khi $R = r = 3,0\\,\\Omega$, khi đó:\n$$P_{\\max} = \\frac{12^2}{4 \\times 3,0} = 12\\text{ W}$$\n\nb) Để $P = 9,0\\text{ W}$:\n$$\\frac{144 R}{(R + 3)^2} = 9 \\iff R^2 - 10R + 9 = 0 \\implies R_1 = 1,0\\,\\Omega \\; ; \\; R_2 = 9,0\\,\\Omega$$",
                "lab_params": {"focusTopic": "energy_power", "mode": "source", "emf": 12.0, "rInt": 3.0, "rExt": 3.0, "timeSec": 60},
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Công thức tính năng lượng điện tiêu thụ của một đoạn mạch có hiệu điện thế $U$, cường độ dòng điện $I$ trong thời gian $t$ là:",
                "options": ["$W = \\frac{U I}{t}$", "$W = U I t$", "$W = \\frac{U t}{I}$", "$W = U^2 I t$"],
                "correct_index": 1,
                "explanation_markdown": "Năng lượng điện tiêu thụ của đoạn mạch là $W = A = U I t$.",
            },
            {
                "prompt_markdown": "Đơn vị kilôoát giờ ($\\text{kW}\\cdot\\text{h}$) là đơn vị đo của đại lượng nào?",
                "options": ["Công suất điện", "Cường độ dòng điện", "Năng lượng điện (điện năng)", "Hiệu điện thế"],
                "correct_index": 2,
                "explanation_markdown": "Tích của công suất ($\\text{kW}$) và thời gian ($\\text{h}$) là năng lượng điện ($1\\text{ kW}\\cdot\\text{h} = 3,6 \\times 10^6\\text{ J}$).",
            },
            {
                "prompt_markdown": "Một thiết bị điện hoạt động ở hiệu điện thế $220\\text{ V}$ với cường độ dòng điện $2,5\\text{ A}$. Công suất tiêu thụ của thiết bị là:",
                "options": ["88 W", "550 W", "440 W", "222,5 W"],
                "correct_index": 1,
                "explanation_markdown": "$P = U I = 220 \\times 2,5 = 550\\text{ W}$.",
            },
            {
                "prompt_markdown": "Điện trở của một bóng đèn ghi $220\\text{ V} - 110\\text{ W}$ khi sáng bình thường là:",
                "options": ["2 Ω", "440 Ω", "220 Ω", "110 Ω"],
                "correct_index": 1,
                "explanation_markdown": "$R = \\frac{U_{\\text{đm}}^2}{P_{\\text{đm}}} = \\frac{220^2}{110} = 440\\,\\Omega$.",
            },
            {
                "prompt_markdown": "Theo định luật Jun – Len-xơ, nhiệt lượng tỏa ra trên một điện trở thuần $R$ khi dòng điện $I$ chạy qua trong thời gian $t$ tỉ lệ thuận với:",
                "options": ["Bình phương cường độ dòng điện $I^2$", "Cường độ dòng điện $I$", "Nghịch đảo điện trở $1/R$", "Nghịch đảo thời gian $1/t$"],
                "correct_index": 0,
                "explanation_markdown": "Nhiệt lượng $Q = I^2 R t$ tỉ lệ thuận với $I^2$, $R$ và $t$.",
            },
            {
                "prompt_markdown": "Một nguồn điện có suất điện động $\\mathcal{E} = 12\\text{ V}$ đang phát dòng điện $I = 1,5\\text{ A}$. Công suất của nguồn điện là:",
                "options": ["8,0 W", "18 W", "13,5 W", "10,5 W"],
                "correct_index": 1,
                "explanation_markdown": "Công suất nguồn điện $P_{\\text{ng}} = \\mathcal{E} I = 12 \\times 1,5 = 18\\text{ W}$.",
            },
            {
                "prompt_markdown": "Giá trị $2,5\\text{ kW}\\cdot\\text{h}$ tương đương với bao nhiêu Jun?",
                "options": ["$9,0 \\times 10^6\\text{ J}$", "$9,0 \\times 10^5\\text{ J}$", "$2,5 \\times 10^6\\text{ J}$", "$7,2 \\times 10^6\\text{ J}$"],
                "correct_index": 0,
                "explanation_markdown": "$2,5 \\times 3,6 \\times 10^6 = 9,0 \\times 10^6\\text{ J}$.",
            },
            {
                "prompt_markdown": "Trong mạch kín gồm nguồn $(\\mathcal{E}, r)$ và biến trở $R$, công suất tiêu thụ ở mạch ngoài đạt cực đại khi:",
                "options": ["$R = 0$", "$R = r$", "$R = 2r$", "$R \\to \\infty$"],
                "correct_index": 1,
                "explanation_markdown": "Công suất mạch ngoài $P = \\frac{\\mathcal{E}^2 R}{(R + r)^2}$ đạt cực đại $P_{\\max} = \\frac{\\mathcal{E}^2}{4r}$ khi $R = r$.",
            },
            {
                "prompt_markdown": "Khi công suất tiêu thụ mạch ngoài đạt cực đại ($R = r$), hiệu suất của nguồn điện bằng:",
                "options": ["25%", "50%", "75%", "100%"],
                "correct_index": 1,
                "explanation_markdown": "$H = \\frac{R}{R + r} = \\frac{r}{r + r} = 0,5 = 50\\%$.",
            },
            {
                "prompt_markdown": "Một bếp điện từ công suất $2000\\text{ W}$ hoạt động liên tục trong $30\\text{ phút}$ sẽ tiêu thụ lượng điện năng là:",
                "options": ["1,0 kW·h", "2,0 kW·h", "0,5 kW·h", "60 kW·h"],
                "correct_index": 0,
                "explanation_markdown": "$W = P t = 2,0\\text{ kW} \\times 0,5\\text{ h} = 1,0\\text{ kW}\\cdot\\text{h}$.",
            },
        ],
    },
    # =========================================================================
    # BÀI 26: THỰC HÀNH ĐO SUẤT ĐIỆN ĐỘNG VÀ ĐIỆN TRỞ TRONG CỦA PIN
    # =========================================================================
    {
        "id": "phys-11-kntt-bai-26",
        "subject_id": "physics",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương IV: Dòng điện & Mạch điện",
        "title": "Thực hành: Đo suất điện động và điện trở trong của pin",
        "summary": "Thiết kế mạch đo ℰ và r của pin điện hóa bằng vôn kế, ampe kế, biến trở và điện trở bảo vệ R₀; dựng đồ thị tuyến tính U = ℰ − Ir, xử lý số liệu, tính sai số và so sánh pin mới với pin cũ.",
        "sim_type": "dc_circuit",
        "sim_config": {"mode": "practice26", "emf": 1.4, "rInt": 2.2, "rExt": 10},
        "sort_order": 26,
        "theory_markdown": r"""### I. Mục tiêu bài học (Chuẩn GDPT 2018)
- Thiết kế và lắp ráp được mạch thí nghiệm đo **suất điện động $\mathcal{E}$** và **điện trở trong $r$** của pin điện hóa đảm bảo an toàn cho dụng cụ đo.
- Thu thập bảng số liệu $(I, U)$, vẽ được **đồ thị thực nghiệm $U = f(I)$** và xác định $\mathcal{E}, r$ từ giao điểm trục tung và độ dốc đường thẳng.
- Tính được sai số phép đo và giải thích được sự suy giảm chất lượng của pin cũ so với pin mới.

---

### 1. Cơ sở lý thuyết và phương án đo

Hiệu điện thế $U$ giữa hai cực của pin phụ thuộc bậc nhất vào cường độ dòng điện $I$ chạy qua mạch kín theo hệ thức:

**Phương trình đặc tuyến nguồn điện:**
$$U = \mathcal{E} - I \cdot r$$

Đồ thị biểu diễn $U$ theo $I$ là một **đường thẳng có độ dốc âm**:
- **Giao điểm với trục tung** (tại $I = 0$) cho trực tiếp suất điện động: $U_0 = \mathcal{E}$.
- **Độ lớn hệ số góc** của đường thẳng chính là điện trở trong $r$, được xác định từ hai điểm $M(I_M, U_M)$ và $N(I_N, U_N)$ nằm xa nhau trên đường thẳng khớp dữ liệu:

**Xác định điện trở trong từ đồ thị $U(I)$:**
$$r = \frac{U_M - U_N}{I_N - I_M}$$

![Sơ đồ mạch thí nghiệm đo suất điện động và điện trở trong của pin điện hóa](/uploads/phys_diag/bai26_do_pin.svg)

---

### 2. Dụng cụ, lắp ráp mạch và lưu ý an toàn

- **Dụng cụ:** Pin điện hóa cần đo (pin mới hoặc pin cũ), vôn kế số ($R_V$ rất lớn), ampe kế, biến trở con chạy $R_{\text{bt}}$, **điện trở bảo vệ $R_0$**, công tắc K, dây nối và bảng lắp mạch.
- **Nguyên tắc mắc mạch:** Vôn kế mắc **song song** trực tiếp vào hai cực pin; ampe kế, biến trở $R_{\text{bt}}$ và điện trở bảo vệ $R_0$ mắc **nối tiếp** nhau.
- **Vai trò của $R_0$:** Ngăn ngừa hiện tượng đoản mạch khi kéo biến trở $R_{\text{bt}} \to 0$, bảo vệ ampe kế và pin không bị quá dòng.
- **Thao tác chống phân cực pin:** Trước khi đóng công tắc K, đặt biến trở ở giá trị lớn nhất; đọc nhanh số chỉ $(I, U)$ rồi **ngắt công tắc K ngay** giữa các lần đo để pin không bị nóng lên hoặc suy giảm điện áp đột ngột.

> 💡 **Lưu ý giải toán:** Nếu đo hở mạch trực tiếp bằng vôn kế có điện trở nội $R_V$ hữu hạn, số chỉ thực tế là $U_V = \mathcal{E} \cdot \frac{R_V}{R_V + r} < \mathcal{E}$. Vôn kế càng tốt ($R_V \gg r$) thì sai số hệ thống càng nhỏ.

---

### 3. Quy trình tiến hành và mẫu bảng xử lý số liệu

1. Lắp mạch theo sơ đồ với công tắc K mở, chỉnh biến trở về mức cực đại.
2. Đóng K, ghi nhanh cặp giá trị $(I_1, U_1)$, sau đó mở K.
3. Giảm dần giá trị biến trở qua $5$ nấc khác nhau để thu đủ $5$ cặp dữ liệu $(I_k, U_k)$.
4. Vẽ các điểm thực nghiệm lên hệ trục tọa độ $(I, U)$, kẻ đường thẳng khớp tốt nhất đi qua gần các điểm nhất để đọc $\mathcal{E}$ và tính $r$.

**Mẫu bảng ghi kết quả thí nghiệm đo pin điện hóa:**

| Lần đo | Cường độ dòng điện $I$ ($\text{A}$) | Hiệu điện thế $U$ ($\text{V}$) | Ghi chú trạng thái biến trở |
| :---: | :---: | :---: | :--- |
| 1 | $0,05$ | $1,39$ | $R_{\text{bt}}$ cực đại |
| 2 | $0,10$ | $1,28$ | Giảm nấc 1 |
| 3 | $0,15$ | $1,17$ | Giảm nấc 2 |
| 4 | $0,20$ | $1,06$ | Giảm nấc 3 |
| 5 | $0,25$ | $0,95$ | $R_{\text{bt}} \approx 0$ (chỉ còn $R_0$) |

**Công thức ước lượng sai số phép đo lặp:**
$$\bar{x} = \frac{x_1 + x_2 + \dots + x_n}{n} \quad ; \quad \Delta x = \overline{\Delta x}_{\text{nn}} + \Delta x_{\text{dc}} \quad ; \quad \delta x = \frac{\Delta x}{\bar{x}} \cdot 100\%$$

> 🔬 **Thực tế & Thực hành Lab Sagedawn:** Mở chế độ `practice26` trong phòng Lab, thay đổi `rExt` để thu thập tập điểm $(I, U)$ và so sánh độ dốc đồ thị giữa pin mới ($r$ nhỏ, đường gần nằm ngang) với pin cũ ($r$ lớn, đường dốc xuống rất nhanh).

> ✅ **Ghi nhớ cốt lõi:** Đo $\mathcal{E}$ và $r$ bằng đồ thị tuyến tính $U = \mathcal{E} - I r$ giúp giảm sai số ngẫu nhiên; luôn mắc điện trở bảo vệ $R_0$ và ngắt công tắc K ngay sau mỗi lần đọc số liệu.
""",
        "exercises": [
            {
                "source_label": "Cơ bản · Đọc suất điện động và điện trở trong từ đồ thị U(I)",
                "prompt_markdown": "Từ bộ số liệu đo một viên pin kiềm mới, đường thẳng thực nghiệm $U = f(I)$ cắt trục tung tại $U_0 = 1,56\\text{ V}$ và đi qua điểm $N(I = 0,40\\text{ A}; U = 1,24\\text{ V})$. Xác định suất điện động $\\mathcal{E}$ và điện trở trong $r$ của viên pin.",
                "hint_markdown": "Giao điểm trục tung cho $\\mathcal{E} = U_0$; độ lớn hệ số góc cho $r = \\frac{U_0 - U_N}{I_N - 0}$.",
                "solution_markdown": "1. Suất điện động của pin:\n$$\\mathcal{E} = U_0 = 1,56\\text{ V}$$\n2. Điện trở trong của pin:\n$$r = \\frac{1,56 - 1,24}{0,40 - 0} = \\frac{0,32}{0,40} = 0,80\\,\\Omega$$",
                "lab_params": {"mode": "practice26", "emf": 1.56, "rInt": 0.8, "rExt": 3.1},
            },
            {
                "source_label": "Cơ bản · Chọn điện trở bảo vệ R₀ an toàn cho ampe kế",
                "prompt_markdown": "Trong mạch đo pin $\\mathcal{E} = 1,5\\text{ V}, r = 0,5\\,\\Omega$, ampe kế sử dụng có giới hạn đo $0,5\\text{ A}$.\n\na) Nếu không mắc điện trở bảo vệ $R_0$ mà kéo con chạy biến trở về $0\\,\\Omega$, dòng điện chạy qua ampe kế bằng bao nhiêu? Có an toàn không?\n\nb) Cần chọn điện trở bảo vệ $R_0$ tối thiểu bao nhiêu để dòng điện tối đa trong mạch không vượt quá $0,30\\text{ A}$?",
                "hint_markdown": "Dùng $I_{\\max} = \\frac{\\mathcal{E}}{R_0 + r}$.",
                "solution_markdown": "a) Khi không có $R_0$ và $R_{\\text{bt}} = 0$:\n$$I_{\\text{đm}} = \\frac{1,5}{0,5} = 3,0\\text{ A}$$\nGiá trị này gấp $6$ lần giới hạn đo của ampe kế ($0,5\\text{ A}$), gây nguy hiểm và dễ làm cháy đồng hồ đo.\n\nb) Để $I \\le 0,30\\text{ A}$:\n$$\\frac{1,5}{R_0 + 0,5} \\le 0,30 \\implies R_0 + 0,5 \\ge 5,0 \\implies R_0 \\ge 4,5\\,\\Omega$$\nTrong thực hành thường chọn $R_0 = 5\\,\\Omega$ hoặc $10\\,\\Omega$.",
                "lab_params": {"mode": "practice26", "emf": 1.5, "rInt": 0.5, "rExt": 5.0},
            },
            {
                "source_label": "Thông hiểu · Xử lý bảng số liệu thực nghiệm đo pin cũ",
                "prompt_markdown": "Một nhóm học sinh khảo sát một viên pin cũ và thu được $4$ cặp số liệu chuẩn khớp trên một đường thẳng: $(0,05\\text{ A}; 1,25\\text{ V})$, $(0,10\\text{ A}; 1,10\\text{ V})$, $(0,15\\text{ A}; 0,95\\text{ V})$ và $(0,20\\text{ A}; 0,80\\text{ V})$. Hãy xác định $\\mathcal{E}$, $r$ của pin cũ và dự đoán hiệu điện thế hai cực khi dòng điện tăng lên $I = 0,25\\text{ A}$.",
                "hint_markdown": "Tính $r = \\frac{U_1 - U_4}{I_4 - I_1}$, sau đó suy ra $\\mathcal{E} = U_1 + I_1 r$.",
                "solution_markdown": "1. Điện trở trong của pin cũ:\n$$r = \\frac{1,25 - 0,80}{0,20 - 0,05} = \\frac{0,45}{0,15} = 3,0\\,\\Omega$$\n2. Suất điện động của pin:\n$$\\mathcal{E} = U_1 + I_1 r = 1,25 + 0,05 \\times 3,0 = 1,40\\text{ V}$$\n3. Dự đoán hiệu điện thế khi $I = 0,25\\text{ A}$:\n$$U = 1,40 - 0,25 \\times 3,0 = 0,65\\text{ V}$$",
                "lab_params": {"mode": "practice26", "emf": 1.4, "rInt": 3.0, "rExt": 5.0},
            },
            {
                "source_label": "Thông hiểu · Tính giá trị trung bình và sai số suất điện động",
                "prompt_markdown": "Đo trực tiếp hiệu điện thế hở mạch của một viên pin vuông bằng vôn kế số (sai số dụng cụ $\\Delta U_{\\text{dc}} = 0,02\\text{ V}$) qua $4$ lần đo thu được các giá trị: $8,84\\text{ V}$; $8,88\\text{ V}$; $8,82\\text{ V}$ và $8,86\\text{ V}$. Tính giá trị trung bình $\\overline{\\mathcal{E}}$, sai số tuyệt đối $\\Delta \\mathcal{E}$, sai số tỉ đối $\\delta \\mathcal{E}$ và viết kết quả đo.",
                "hint_markdown": "Tính $\\overline{\\mathcal{E}}$, tính độ lệch tuyệt đối từng lần $\\Delta \\mathcal{E}_i = |\\mathcal{E}_i - \\overline{\\mathcal{E}}|$, rồi cộng thêm sai số dụng cụ.",
                "solution_markdown": "1. Giá trị trung bình:\n$$\\overline{\\mathcal{E}} = \\frac{8,84 + 8,88 + 8,82 + 8,86}{4} = 8,85\\text{ V}$$\n2. Sai số ngẫu nhiên trung bình:\n$$\\overline{\\Delta \\mathcal{E}}_{\\text{nn}} = \\frac{|8,84-8,85| + |8,88-8,85| + |8,82-8,85| + |8,86-8,85|}{4} = \\frac{0,01 + 0,03 + 0,03 + 0,01}{4} = 0,02\\text{ V}$$\n3. Sai số tuyệt đối và sai số tỉ đối:\n$$\\Delta \\mathcal{E} = 0,02 + 0,02 = 0,04\\text{ V} \\quad ; \\quad \\delta \\mathcal{E} = \\frac{0,04}{8,85} \\times 100\\% \\approx 0,45\\%$$\n4. Kết quả phép đo: $\\mathcal{E} = 8,85 \\pm 0,04\\text{ (V)}$.",
            },
            {
                "source_label": "Vận dụng · So sánh khả năng cấp tải giữa pin mới và pin cũ",
                "prompt_markdown": "Kết quả đo cho thấy một pin mới có $\\mathcal{E}_1 = 1,55\\text{ V}, r_1 = 0,5\\,\\Omega$ còn một pin cũ có $\\mathcal{E}_2 = 1,35\\text{ V}, r_2 = 4,5\\,\\Omega$. Khi mắc lần lượt từng pin vào cùng một bóng đèn nhỏ có điện trở $R = 4,5\\,\\Omega$, tính hiệu điện thế hai cực và công suất tiêu thụ trên đèn ở mỗi trường hợp.",
                "hint_markdown": "Tính $I = \\frac{\\mathcal{E}}{R + r}$, $U = I R$ và $P = I^2 R$ cho từng viên pin.",
                "solution_markdown": "1. Trường hợp dùng **pin mới**:\n$$I_1 = \\frac{1,55}{4,5 + 0,5} = 0,31\\text{ A} \\implies U_1 = 0,31 \\times 4,5 = 1,395\\text{ V}$$\n$$P_1 = 0,31^2 \\times 4,5 \\approx 0,432\\text{ W}$$\n2. Trường hợp dùng **pin cũ**:\n$$I_2 = \\frac{1,35}{4,5 + 4,5} = 0,15\\text{ A} \\implies U_2 = 0,15 \\times 4,5 = 0,675\\text{ V}$$\n$$P_2 = 0,15^2 \\times 4,5 \\approx 0,101\\text{ W}$$\n\nCông suất đèn giảm hơn $4$ lần khi dùng pin cũ, nguyên nhân chính là điện trở trong $r$ tăng vọt từ $0,5\\,\\Omega$ lên $4,5\\,\\Omega$.",
                "lab_params": {"mode": "practice26", "emf": 1.35, "rInt": 4.5, "rExt": 4.5},
            },
            {
                "source_label": "Vận dụng cao · Sai số hệ thống do điện trở nội hữu hạn của vôn kế",
                "prompt_markdown": "Khi đo hở mạch một nguồn pin có giá trị thực $\\mathcal{E} = 3,00\\text{ V}$ và $r = 2,0\\,\\Omega$ bằng một vôn kế kim có điện trở nội $R_V = 298\\,\\Omega$, hãy tính số chỉ $U_V$ của vôn kế và sai số tỉ đối do điện trở vôn kế gây ra. Đề xuất cách khắc phục sai số hệ thống này trong thực hành.",
                "hint_markdown": "Vôn kế nối hai cực nguồn tạo thành mạch kín với $R_N = R_V$.",
                "solution_markdown": "1. Dòng điện chạy qua vôn kế:\n$$I_V = \\frac{\\mathcal{E}}{R_V + r} = \\frac{3,00}{298 + 2,0} = 0,01\\text{ A}$$\n2. Số chỉ của vôn kế:\n$$U_V = I_V \\cdot R_V = 0,01 \\times 298 = 2,98\\text{ V}$$\n3. Sai số tỉ đối của phép đo trực tiếp:\n$$\\delta = \\frac{3,00 - 2,98}{3,00} \\times 100\\% \\approx 0,67\\%$$\n\n**Cách khắc phục:** Sử dụng vôn kế điện tử (đồng hồ vạn năng số) có điện trở nội rất lớn ($R_V \\ge 10\\text{ M}\\Omega$) để $I_V \\approx 0$, khi đó $U_V \\approx \\mathcal{E}$.",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": "Trong thí nghiệm đo $\\mathcal{E}$ và $r$ của pin điện hóa, đồ thị $U = f(I)$ có dạng:",
                "options": [
                    "Đường thẳng đi lên qua gốc tọa độ",
                    "Đường thẳng đi xuống, cắt trục tung tại $U_0 = \\mathcal{E}$",
                    "Đường thẳng song song với trục hoành",
                    "Đường cong hypebol",
                ],
                "correct_index": 1,
                "explanation_markdown": "Vì $U = \\mathcal{E} - I r$ nên đồ thị $U(I)$ là đường thẳng dốc xuống, cắt trục tung tại $\\mathcal{E}$.",
            },
            {
                "prompt_markdown": "Trên đồ thị thực nghiệm $U = f(I)$, điện trở trong $r$ của pin được xác định bằng:",
                "options": [
                    "Tung độ giao điểm với trục $U$",
                    "Hoành độ giao điểm với trục $I$",
                    "Độ lớn hệ số góc của đường thẳng đồ thị",
                    "Diện tích hình tam giác dưới đường thẳng",
                ],
                "correct_index": 2,
                "explanation_markdown": "Từ $U = \\mathcal{E} - I r$, độ lớn độ dốc $\\left|\\frac{\\Delta U}{\\Delta I}\\right|$ chính là điện trở trong $r$.",
            },
            {
                "prompt_markdown": "Vai trò chính của điện trở bảo vệ $R_0$ mắc nối tiếp với biến trở trong mạch đo pin là:",
                "options": [
                    "Tăng suất điện động của pin",
                    "Chống đoản mạch và bảo vệ ampe kế khi biến trở giảm về $0$",
                    "Giảm điện trở trong của pin",
                    "Thay thế cho công tắc K",
                ],
                "correct_index": 1,
                "explanation_markdown": "Điện trở $R_0$ giới hạn cường độ dòng điện cực đại trong mạch khi $R_{\\text{bt}} \\to 0$.",
            },
            {
                "prompt_markdown": "Vì sao trong quá trình đo cần đọc nhanh số liệu và ngắt công tắc K ngay giữa các lần đo?",
                "options": [
                    "Để tiết kiệm dây dẫn",
                    "Để tránh pin bị phân cực, nóng lên làm thay đổi $\\mathcal{E}$ và $r$",
                    "Để làm tăng điện trở của vôn kế",
                    "Để dòng điện đổi chiều liên tục",
                ],
                "correct_index": 1,
                "explanation_markdown": "Duy trì dòng xả liên tục làm pin nhanh nóng và phân cực hóa học, gây sai lệch giá trị $\\mathcal{E}, r$ giữa các lần đo.",
            },
            {
                "prompt_markdown": "Trước khi đóng công tắc K lần đầu tiên trong thí nghiệm, con chạy biến trở nên được đặt ở vị trí:",
                "options": [
                    "Điện trở bằng 0",
                    "Điện trở lớn nhất",
                    "Chính giữa biến trở",
                    "Vị trí bất kỳ đều như nhau",
                ],
                "correct_index": 1,
                "explanation_markdown": "Đặt biến trở ở giá trị lớn nhất giúp dòng điện khởi đầu nhỏ, đảm bảo an toàn cho ampe kế.",
            },
            {
                "prompt_markdown": "So với một viên pin mới cùng loại, viên pin cũ đã qua sử dụng lâu ngày thường có:",
                "options": [
                    "Suất điện động tăng lên và điện trở trong giảm đi",
                    "Suất điện động giảm nhẹ và điện trở trong tăng lên rất nhiều",
                    "Cả $\\mathcal{E}$ và $r$ đều không đổi",
                    "Điện trở trong tiến về 0",
                ],
                "correct_index": 1,
                "explanation_markdown": "Pin cũ bị suy giảm hóa chất bên trong làm $\\mathcal{E}$ giảm nhẹ nhưng $r$ tăng rất mạnh, gây sụt áp lớn khi có tải.",
            },
            {
                "prompt_markdown": "Đồ thị $U(I)$ của một pin cắt trục $U$ tại $1,50\\text{ V}$ và đi qua điểm $(0,20\\text{ A}; 1,10\\text{ V})$. Điện trở trong của pin là:",
                "options": ["0,5 Ω", "1,0 Ω", "2,0 Ω", "4,0 Ω"],
                "correct_index": 2,
                "explanation_markdown": "$r = \\frac{1,50 - 1,10}{0,20 - 0} = \\frac{0,40}{0,20} = 2,0\\,\\Omega$.",
            },
            {
                "prompt_markdown": "Trong mạch thí nghiệm đo pin, vôn kế và ampe kế lần lượt được mắc như thế nào?",
                "options": [
                    "Vôn kế nối tiếp, ampe kế song song với pin",
                    "Vôn kế song song với hai cực pin, ampe kế nối tiếp trong mạch chính",
                    "Cả hai đều mắc song song với pin",
                    "Cả hai đều mắc nối tiếp với biến trở",
                ],
                "correct_index": 1,
                "explanation_markdown": "Vôn kế đo hiệu điện thế hai cực pin nên mắc song song; ampe kế đo dòng mạch chính nên mắc nối tiếp.",
            },
            {
                "prompt_markdown": "Một phép đo cho giá trị trung bình $\\overline{\\mathcal{E}} = 1,50\\text{ V}$ và sai số tuyệt đối $\\Delta \\mathcal{E} = 0,03\\text{ V}$. Sai số tỉ đối của phép đo là:",
                "options": ["0,5%", "1,0%", "2,0%", "3,0%"],
                "correct_index": 2,
                "explanation_markdown": "$\\delta \\mathcal{E} = \\frac{0,03}{1,50} \\times 100\\% = 2,0\\%$.",
            },
            {
                "prompt_markdown": "Để giảm thiểu sai số hệ thống khi đo hiệu điện thế hai cực pin, nên chọn vôn kế có đặc điểm nào?",
                "options": [
                    "Điện trở nội $R_V$ càng nhỏ càng tốt",
                    "Điện trở nội $R_V$ càng lớn càng tốt ($R_V \\gg r$)",
                    "Điện trở nội $R_V$ bằng đúng $r$",
                    "Không phụ thuộc vào $R_V$",
                ],
                "correct_index": 1,
                "explanation_markdown": "Khi $R_V \\gg r$, dòng điện rẽ qua vôn kế gần bằng $0$ nên $U_V \\approx \\mathcal{E}$ với sai số rất nhỏ.",
            },
        ],
    },
]
