# -*- coding: utf-8 -*-
"""
Vật lí 10 & Vật lí 12 — Giáo trình Chuyên sâu Trực quan chuẩn GDPT 2018 (17 bài học trọn bộ).
Lớp 10 (9 bài: Chương I – Chương IV) & Lớp 12 (8 bài: Chương I – Chương IV).
Biên soạn chuẩn KaTeX, đầy đủ 7 Semantic Callout Cards, sơ đồ trực quan SVG,
bài tập tự luận phân bậc và bộ 7 câu trắc nghiệm định dạng THPT 2025 (4 TN + 1 Đ/S + 2 TLN).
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


PHYSICS_10_12_DEEP_TOPICS: List[LessonSpec] = [
    # =========================================================================
    # VẬT LÍ LỚP 10 — CHƯƠNG I: MỞ ĐẦU & ĐỘNG HỌC
    # =========================================================================
    {
        "id": "phys-10-do-luong",
        "subject_id": "physics",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương I: Mở đầu & Động học",
        "title": "Mở đầu Vật lí, An toàn phòng thí nghiệm & Sai số trong phép đo",
        "summary": "Đối tượng và phương pháp thực nghiệm của Vật lí, hệ đơn vị chuẩn SI, quy tắc an toàn phòng thí nghiệm, phân biệt phép đo trực tiếp – gián tiếp và cách tính sai số tuyệt đối, sai số tỉ đối.",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1001,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Sau bài học này, học sinh nắm vững và vận dụng được:
> - Nêu được đối tượng nghiên cứu, mục tiêu, phương pháp thực nghiệm – mô hình của Vật lí và vai trò của hệ đơn vị đo lường quốc tế SI.
> - Nhận diện đúng các biển báo an toàn và tuân thủ quy tắc an toàn điện, nhiệt, quang học, phóng xạ trong phòng thí nghiệm Vật lí.
> - Phân biệt được phép đo trực tiếp và phép đo gián tiếp; xác định đúng sai số hệ thống, sai số ngẫu nhiên, sai số tuyệt đối và sai số tỉ đối.
> - Ghi kết quả đo chuẩn khoa học $A = \overline{A} \pm \Delta A$ với quy tắc làm tròn sai số tối đa $1$–$2$ chữ số có nghĩa.

![Sơ đồ quy tắc tính sai số tuyệt đối, sai số tỉ đối, cách đọc thước kẹp – đồng hồ và biển báo an toàn phòng thí nghiệm](/diagrams/physics/phys-10-do-luong.svg)

### 2. Kiến thức cốt lõi & Bản chất vật lí

> **[Định nghĩa]** **Phép đo một đại lượng vật lí** là phép so sánh nó với đại lượng cùng loại được quy ước làm đơn vị. Không có phép đo thực nghiệm nào đạt độ chính xác tuyệt đối: mọi kết quả đo đều chứa **sai số** do giới hạn dụng cụ (sai số hệ thống) và do thao tác, môi trường biến động ngẫu nhiên (sai số ngẫu nhiên). Biết đánh giá sai số chính là biết mức độ tin cậy của dữ liệu thí nghiệm.

#### 2.1. Hệ đơn vị SI, Phép đo trực tiếp – gián tiếp & An toàn phòng thí nghiệm

- **Phương pháp thực nghiệm (Galileo – Newton):** Quan sát hiện tượng → Đặt câu hỏi & xây dựng giả thuyết → Thiết kế và tiến hành thí nghiệm kiểm chứng → Phân tích số liệu, đánh giá sai số → Rút ra quy luật/định luật vật lí.
- **Bảy đơn vị cơ bản trong hệ SI:** Chiều dài ($\text{m}$), khối lượng ($\text{kg}$), thời gian ($\text{s}$), cường độ dòng điện ($\text{A}$), nhiệt độ nhiệt động ($\text{K}$), lượng chất ($\text{mol}$) và cường độ sáng ($\text{cd}$). Mọi đơn vị khác (như $\text{N} = \text{kg}\cdot\text{m/s}^2$, $\text{J} = \text{kg}\cdot\text{m}^2/\text{s}^2$) đều là **đơn vị dẫn xuất**.
- **An toàn phòng thí nghiệm:** Luôn kiểm tra dây dẫn, cách điện và tắt nguồn trước khi mắc mạch; không chiếu trực tiếp tia laser vào mắt; dùng kẹp cách nhiệt khi đun nóng; nhận diện chuẩn màu biển báo (tam giác vàng viền đen: **cảnh báo nguy hiểm**; hình tròn đỏ gạch chéo: **cấm**; hình tròn xanh dương: **bắt buộc**; hình chữ nhật xanh lá: **lối thoát hiểm / sơ cứu**).

| Loại phép đo / Sai số | Bản chất & Nguồn gốc phát sinh | Cách khắc phục hoặc biểu diễn |
| :--- | :--- | :--- |
| **Phép đo trực tiếp** | Đọc thẳng giá trị trên dụng cụ đo (thước kẻ, thước kẹp, cân, đồng hồ bấm giây) | Lặp lại $n$ lần để lấy trung bình cộng $\overline{A}$ |
| **Phép đo gián tiếp** | Tính qua công thức từ các đại lượng đo trực tiếp (ví dụ $v = \frac{s}{t}$, $g = \frac{2h}{t^2}$) | Dùng quy tắc cộng sai số tuyệt đối hoặc sai số tỉ đối |
| **Sai số hệ thống** ($\Delta A_{\text{dc}}$) | Do cấu tạo dụng cụ, điểm $0$ bị lệch hoặc giới hạn chia độ (ĐCNN) | Hiệu chỉnh dụng cụ về vạch $0$; thường lấy $\Delta A_{\text{dc}} = \frac{1}{2}$ hoặc $1$ ĐCNN |
| **Sai số ngẫu nhiên** ($\overline{\Delta A}$) | Do phản xạ mắt, rung động, gió, nhiệt độ thay đổi thất thường giữa các lần đo | Đo lặp lại nhiều lần ($n \ge 3$–$5$) rồi lấy trung bình cộng |

#### 2.2. Hệ thống Công thức Tính Sai số Chuẩn Thực nghiệm

**Giá trị trung bình của $n$ lần đo trực tiếp:**
$$\overline{A} = \frac{A_1 + A_2 + \dots + A_n}{n}$$

**Sai số tuyệt đối trung bình (sai số ngẫu nhiên):**
$$\overline{\Delta A} = \frac{\lvert \overline{A} - A_1 \rvert + \lvert \overline{A} - A_2 \rvert + \dots + \lvert \overline{A} - A_n \rvert}{n}$$

**Sai số tuyệt đối của phép đo trực tiếp & Cách ghi kết quả:**
$$\Delta A = \overline{\Delta A} + \Delta A_{\text{dc}} \qquad;\qquad A = \overline{A} \pm \Delta A$$

**Sai số tỉ đối (đánh giá độ chính xác của phép đo):**
$$\delta A = \frac{\Delta A}{\overline{A}} \cdot 100\%$$

**Quy tắc sai số của phép đo gián tiếp (tổng/hiệu và tích/thương/lũy thừa):**
$$F = X \pm Y \Rightarrow \Delta F = \Delta X + \Delta Y \qquad;\qquad F = k \cdot \frac{X^a Y^b}{Z^c} \Rightarrow \delta F = a\,\delta X + b\,\delta Y + c\,\delta Z$$

> **[Công thức trọng tâm]**
> - Trong quy tắc phép đo gián tiếp, **dù công thức là cộng hay trừ** ($F = X - Y$) thì sai số tuyệt đối vẫn luôn **cộng vào nhau** ($\Delta F = \Delta X + \Delta Y$), và **dù là nhân hay chia** ($F = X / Y$) thì sai số tỉ đối vẫn luôn **cộng vào nhau** ($\delta F = \delta X + \delta Y$).
> - Hệ số hằng số chính xác $k$ (như số $2$ trong $g = \frac{2h}{t^2}$ hay $\pi$ lấy đủ chữ số) có sai số bằng $0$, không đóng góp vào $\delta F$.
> - Khi ghi kết quả $A = \overline{A} \pm \Delta A$: sai số $\Delta A$ thường chỉ lấy $1$ (tối đa $2$) chữ số có nghĩa, còn $\overline{A}$ phải làm tròn đến **cùng hàng thập phân** với $\Delta A$!

### 3. Phân dạng bài tập & Phương pháp giải

#### Dạng 1: Xử lí bảng số liệu phép đo trực tiếp
- **Nhận diện:** Cho bảng $n$ lần đo của một đại lượng (chiều dài, thời gian, khối lượng) kèm độ chia nhỏ nhất (ĐCNN) hoặc sai số dụng cụ $\Delta A_{\text{dc}}$.
- **Các bước giải:** **Bước 1:** Tính $\overline{A} = \frac{1}{n}\sum A_i$ → **Bước 2:** Tính từng độ lệch $\Delta A_i = \lvert \overline{A} - A_i \rvert$ rồi lấy trung bình $\overline{\Delta A}$ → **Bước 3:** Cộng thêm sai số dụng cụ $\Delta A = \overline{\Delta A} + \Delta A_{\text{dc}}$ → **Bước 4:** Làm tròn $\Delta A$ (thường làm tròn lên đến $1$–$2$ chữ số có nghĩa) và đồng bộ chữ số thập phân của $\overline{A}$.
- **Lưu ý quan trọng:** Nếu đề không nói rõ $\Delta A_{\text{dc}}$, theo chuẩn SGK GDPT 2018 thường lấy $\Delta A_{\text{dc}} = \frac{1}{2}\text{ĐCNN}$ (với thước chia vạch) hoặc $1\text{ ĐCNN}$ (với đồng hồ hiện số) tùy quy ước ghi rõ trong đề.

#### Dạng 2: Tính sai số phép đo gián tiếp dạng tích, thương, lũy thừa
- **Nhận diện:** Cho các đại lượng đo trực tiếp $X = \overline{X} \pm \Delta X$, $Y = \overline{Y} \pm \Delta Y$, yêu cầu tìm $F = k X^a Y^b Z^{-c}$.
- **Các bước giải:** **Bước 1:** Tính giá trị trung bình $\overline{F}$ từ các giá trị trung bình $\overline{X}, \overline{Y}, \overline{Z}$ → **Bước 2:** Tính sai số tỉ đối từng thành phần $\delta X = \frac{\Delta X}{\overline{X}}$, $\delta Y = \frac{\Delta Y}{\overline{Y}}$ → **Bước 3:** Áp dụng $\delta F = \lvert a \rvert \delta X + \lvert b \rvert \delta Y + \lvert c \rvert \delta Z$ → **Bước 4:** Suy ra sai số tuyệt đối $\Delta F = \overline{F} \cdot \delta F$ và viết kết quả.
- **Lưu ý quan trọng:** Với căn bậc hai (ví dụ $T = 2\pi\sqrt{l/g} = 2\pi l^{1/2} g^{-1/2}$), số mũ là $\frac{1}{2}$ nên $\delta T = \frac{1}{2}\delta l + \frac{1}{2}\delta g$.

#### Dạng 3: So sánh độ chính xác hai phép đo & Nhận diện chữ số có nghĩa
- **Nhận diện:** So sánh phép đo nào chính xác hơn giữa hai đại lượng khác cỡ (ví dụ đo đường kính sợi tóc vs đo chiều dài sân trường).
- **Các bước giải:** **Bước 1:** Không so sánh $\Delta A$ tuyệt đối mà phải tính sai số tỉ đối $\delta A = \frac{\Delta A}{\overline{A}}\cdot 100\%$ → **Bước 2:** Phép đo nào có $\delta A$ **nhỏ hơn** thì **chính xác hơn**.

> **[Ví dụ minh họa]** Đo thời gian rơi của một viên bi bằng đồng hồ bấm giây (sai số dụng cụ $\Delta t_{\text{dc}} = 0{,}01\text{ s}$) qua $3$ lần đo thu được: $t_1 = 0{,}42\text{ s}$, $t_2 = 0{,}44\text{ s}$, $t_3 = 0{,}43\text{ s}$. Hãy viết kết quả đo và tính sai số tỉ đối.
> - **Bước 1 (Giá trị trung bình):** $\overline{t} = \frac{0{,}42 + 0{,}44 + 0{,}43}{3} = 0{,}43\text{ s}$.
> - **Bước 2 (Sai số ngẫu nhiên):** $\overline{\Delta t} = \frac{\lvert 0{,}43 - 0{,}42 \rvert + \lvert 0{,}43 - 0{,}44 \rvert + \lvert 0{,}43 - 0{,}43 \rvert}{3} = \frac{0{,}02}{3} \approx 0{,}007\text{ s}$.
> - **Bước 3 (Sai số tuyệt đối & Tỉ đối):** $\Delta t = \overline{\Delta t} + \Delta t_{\text{dc}} = 0{,}007 + 0{,}01 = 0{,}017\text{ s} \approx 0{,}02\text{ s}$. Kết quả viết chuẩn: $t = 0{,}43 \pm 0{,}02\text{ (s)}$. Sai số tỉ đối: $\delta t = \frac{0{,}02}{0{,}43}\cdot 100\% \approx 4{,}7\%$.

### 4. Bẫy đề thi, Mẹo giải nhanh & Ứng dụng thực tế

> **[Bẫy & Sai lầm thường gặp]**
> - **Bẫy 1 (Trừ sai số khi gặp hiệu hoặc thương):** Học sinh hay viết nhầm $\delta(s/t) = \delta s - \delta t$ hoặc $\Delta(x_2 - x_1) = \Delta x_2 - \Delta x_1$. Sai số luôn cộng dồn theo kịch bản xấu nhất: luôn dùng **dấu cộng**!
> - **Bẫy 2 (Quên nhân hệ số mũ trong lũy thừa):** Khi tính $g = \frac{2h}{t^2}$, rất nhiều bạn viết $\delta g = \delta h + \delta t$ mà quên mũ $2$ của $t$. Công thức đúng phải là $\delta g = \delta h + 2\delta t$.
> - **Bẫy 3 (Quên sai số dụng cụ $\Delta A_{\text{dc}}$):** Chỉ lấy $\overline{\Delta A}$ làm sai số cuối cùng sẽ cho ra sai số bằng $0$ nếu $3$ lần đo vô tình đọc trùng số! Luôn nhớ $\Delta A = \overline{\Delta A} + \Delta A_{\text{dc}}$.
> - **Bẫy 4 (Ghi lệch hàng thập phân):** Viết $l = 12{,}456 \pm 0{,}2\text{ cm}$ là sai chuẩn; vì $\Delta l$ ở hàng phần mười nên phải đồng bộ thành $l = 12{,}5 \pm 0{,}2\text{ cm}$.

> **[Mẹo giải nhanh]**
> - **Quy tắc chữ số có nghĩa (CSCN):** Đếm từ chữ số **khác $0$ đầu tiên bên trái** đến hết bên phải (VD: $0{,}0405$ có $3$ CSCN là $4, 0, 5$; số $2{,}50$ có $3$ CSCN).
> - **Nhớ nhanh công thức sai số tỉ đối bằng vi phân logarit:** Muốn tìm $\delta F$, chỉ cần nhìn số mũ tuyệt đối của từng biến trong $F$ rồi cộng tuyến tính: $V = \frac{4}{3}\pi R^3 \Rightarrow \delta V = 3\,\delta R$; $T = 2\pi\sqrt{l/g} \Rightarrow \delta T = 0{,}5\,\delta l + 0{,}5\,\delta g$.
> - **Mẹo giảm sai số đo chu kì:** Thay vì bấm giờ $1$ chu kì dao động (dễ lỗi phản xạ tay $\approx 0{,}1\text{ s}$), hãy đo thời gian của $10$–$20$ chu kì liên tiếp rồi chia cho $N$ để sai số giảm đi $N$ lần!

> **[Ứng dụng thực tế]** Trong sản xuất cơ khí chính xác, vi mạch bán dẫn và hàng không vũ trụ, mọi linh kiện đều ghi **dung sai kĩ thuật** (chính là $\pm \Delta A$, ví dụ trục piston $50{,}00 \pm 0{,}02\text{ mm}$). Các hệ thống định vị GPS phải đồng bộ đồng hồ nguyên tử với sai số tỉ đối cỡ $10^{-14}$ — chỉ lệch $1$ phần triệu giây đã làm sai lệch vị trí tới $300\text{ m}$!""",
        "exercises": [
            {
                "source_label": "Cơ bản · Xử lí số liệu phép đo trực tiếp (Vật lí 10)",
                "prompt_markdown": r"Một học sinh dùng thước thẳng có độ chia nhỏ nhất $0{,}1\text{ cm}$ (lấy sai số dụng cụ $\Delta l_{\text{dc}} = 0{,}1\text{ cm}$) đo chiều dài một thanh kim loại $5$ lần, thu được các giá trị: $12{,}4\text{ cm}$; $12{,}6\text{ cm}$; $12{,}5\text{ cm}$; $12{,}4\text{ cm}$; $12{,}6\text{ cm}$. Hãy tính giá trị trung bình, sai số tuyệt đối, sai số tỉ đối và viết kết quả phép đo.",
                "hint_markdown": r"Tính $\overline{l}$, sau đó tính $\overline{\Delta l} = \frac{1}{5}\sum \lvert \overline{l} - l_i \rvert$, cộng thêm $\Delta l_{\text{dc}} = 0{,}1\text{ cm}$ và làm tròn sai số đến $1$ chữ số có nghĩa.",
                "solution_markdown": r"""**Bước 1. Giá trị trung bình:**
$$\overline{l} = \frac{12{,}4 + 12{,}6 + 12{,}5 + 12{,}4 + 12{,}6}{5} = \frac{62{,}5}{5} = 12{,}5\text{ cm}.$$

**Bước 2. Sai số ngẫu nhiên trung bình:**
$$\overline{\Delta l} = \frac{0{,}1 + 0{,}1 + 0 + 0{,}1 + 0{,}1}{5} = \frac{0{,}4}{5} = 0{,}08\text{ cm}.$$

**Bước 3. Sai số tuyệt đối và sai số tỉ đối:**
$$\Delta l = \overline{\Delta l} + \Delta l_{\text{dc}} = 0{,}08 + 0{,}1 = 0{,}18\text{ cm} \approx 0{,}2\text{ cm}.$$
$$\delta l = \frac{\Delta l}{\overline{l}} \cdot 100\% = \frac{0{,}2}{12{,}5} \cdot 100\% = 1{,}6\%.$$

**Bước 4. Viết kết quả đo chuẩn:** $l = 12{,}5 \pm 0{,}2\text{ (cm)}$.""",
            },
            {
                "source_label": "Thông hiểu · Sai số gián tiếp đo tốc độ trung bình (Vật lí 10)",
                "prompt_markdown": r"Trong bài thực hành đo tốc độ trung bình của một xe đồ chơi chuyển động thẳng đều bằng công thức $v = \frac{s}{t}$, học sinh đo được quãng đường $s = 100{,}0 \pm 1{,}0\text{ (cm)}$ và thời gian $t = 2{,}00 \pm 0{,}04\text{ (s)}$. Xác định sai số tỉ đối và viết kết quả phép đo tốc độ $v$.",
                "hint_markdown": r"Áp dụng quy tắc sai số của phép chia: $\delta v = \delta s + \delta t$, rồi tính $\Delta v = \overline{v} \cdot \delta v$.",
                "solution_markdown": r"""**Bước 1. Tốc độ trung bình:**
$$\overline{v} = \frac{\overline{s}}{\overline{t}} = \frac{100{,}0}{2{,}00} = 50{,}0\text{ cm/s}.$$

**Bước 2. Sai số tỉ đối từng đại lượng và của tốc độ:**
$$\delta s = \frac{1{,}0}{100{,}0} \cdot 100\% = 1{,}0\% \qquad;\qquad \delta t = \frac{0{,}04}{2{,}00} \cdot 100\% = 2{,}0\%.$$
$$\delta v = \delta s + \delta t = 1{,}0\% + 2{,}0\% = 3{,}0\%.$$

**Bước 3. Sai số tuyệt đối và ghi kết quả:**
$$\Delta v = \overline{v} \cdot \delta v = 50{,}0 \cdot 0{,}03 = 1{,}5\text{ cm/s}.$$
Vậy kết quả phép đo là $v = 50{,}0 \pm 1{,}5\text{ (cm/s)}$ (hoặc làm tròn $1$ CSCN: $v = 50 \pm 2\text{ cm/s}$).""",
            },
            {
                "source_label": "Vận dụng · Sai số phép đo gia tốc rơi tự do (Vật lí 10)",
                "prompt_markdown": r"Học sinh tiến hành đo gia tốc rơi tự do $g$ bằng công thức $g = \frac{2h}{t^2}$. Kết quả đo độ cao là $h = 0{,}800 \pm 0{,}004\text{ (m)}$ và thời gian rơi là $t = 0{,}40 \pm 0{,}01\text{ (s)}$. Tính giá trị trung bình $\overline{g}$, sai số tỉ đối $\delta g$ và sai số tuyệt đối $\Delta g$.",
                "hint_markdown": r"Chú ý số mũ của thời gian là $2$: $\delta g = \delta h + 2\delta t$. Hằng số $2$ không gây sai số.",
                "solution_markdown": r"""**Bước 1. Giá trị trung bình của $g$:**
$$\overline{g} = \frac{2\overline{h}}{\overline{t}^2} = \frac{2 \cdot 0{,}800}{0{,}40^2} = \frac{1{,}600}{0{,}16} = 10{,}0\text{ m/s}^2.$$

**Bước 2. Sai số tỉ đối:**
$$\delta h = \frac{0{,}004}{0{,}800} \cdot 100\% = 0{,}5\% \qquad;\qquad \delta t = \frac{0{,}01}{0{,}40} \cdot 100\% = 2{,}5\%.$$
$$\delta g = \delta h + 2\delta t = 0{,}5\% + 2 \cdot 2{,}5\% = 5{,}5\%.$$

**Bước 3. Sai số tuyệt đối và kết quả đo:**
$$\Delta g = \overline{g} \cdot \delta g = 10{,}0 \cdot 0{,}055 = 0{,}55\text{ m/s}^2 \approx 0{,}6\text{ m/s}^2.$$
Viết chuẩn theo $1$ chữ số có nghĩa của sai số: $g = 10{,}0 \pm 0{,}6\text{ (m/s}^2\text{)}$.""",
            },
        ],
        "quiz": [
            _mc(
                r"Đơn vị nào sau đây **không** phải là một trong $7$ đơn vị cơ bản của hệ đo lường quốc tế SI?",
                [r"Kilôgam ($\text{kg}$)", r"Kenvin ($\text{K}$)", r"Niutơn ($\text{N}$)", r"Ampe ($\text{A}$)"],
                2,
                r"Niutơn ($\text{N} = \text{kg}\cdot\text{m/s}^2$) là đơn vị dẫn xuất; $7$ đơn vị cơ bản SI gồm $\text{m, kg, s, A, K, mol, cd}$.",
            ),
            _mc(
                r"Trong phòng thí nghiệm Vật lí, biển báo hình **tam giác đều, nền vàng, viền đen** mang ý nghĩa nào sau đây?",
                [
                    r"Cấm thực hiện hành vi",
                    r"Cảnh báo khu vực hoặc thiết bị nguy hiểm",
                    r"Quy định bắt buộc phải đeo đồ bảo hộ",
                    r"Chỉ dẫn lối thoát hiểm an toàn",
                ],
                1,
                r"Biển tam giác nền vàng viền đen là biển cảnh báo nguy hiểm (điện áp cao, tia laser, chất phóng xạ, nhiệt độ cao).",
            ),
            _mc(
                r"Phép đo nào dưới đây là **phép đo gián tiếp**?",
                [
                    r"Dùng thước kẹp đo đường kính một viên bi thép",
                    r"Dùng cân điện tử đo khối lượng quả nặng",
                    r"Dùng đồng hồ đo thời gian rơi của viên bi",
                    r"Đo khối lượng riêng chất rắn từ khối lượng $m$ và thể tích $V$ theo $\rho = m/V$",
                ],
                3,
                r"Đo $\rho = m/V$ phải đo trực tiếp $m$ và $V$ rồi tính qua công thức nên là phép đo gián tiếp.",
            ),
            _mc(
                r"Số đo $l = 0{,}0450\text{ m}$ có bao nhiêu chữ số có nghĩa?",
                [r"$2$", r"$3$", r"$4$", r"$5$"],
                1,
                r"Các chữ số $0$ đứng trước chữ số khác $0$ đầu tiên không có nghĩa; các chữ số có nghĩa là $4, 5, 0$ (tổng cộng $3$ chữ số).",
            ),
            _tf(
                r"Một nhóm học sinh đo đường kính của một hình trụ tròn đều bằng thước kẹp thu được $d = 20{,}0 \pm 0{,}2\text{ (mm)}$ và chiều cao $h = 50{,}0 \pm 0{,}5\text{ (mm)}$. Xét các nhận định sau:",
                [
                    r"Sai số tỉ đối của phép đo đường kính $d$ là $1{,}0\%$.",
                    r"Phép đo chiều cao $h$ có độ chính xác cao hơn phép đo đường kính $d$.",
                    r"Nếu tính diện tích đáy $S = \frac{\pi d^2}{4}$ thì sai số tỉ đối của $S$ là $\delta S = 2\,\delta d = 2{,}0\%$.",
                    r"Khi tính thể tích $V = \frac{\pi d^2 h}{4}$, sai số tỉ đối của $V$ bằng $\delta V = 2\,\delta d + \delta h = 3{,}0\%$.",
                ],
                [True, False, True, True],
                r"a) Đúng: $\delta d = \frac{0{,}2}{20{,}0}\cdot 100\% = 1{,}0\%$. b) Sai: $\delta h = \frac{0{,}5}{50{,}0}\cdot 100\% = 1{,}0\% = \delta d$, nên hai phép đo chính xác như nhau. c) Đúng: $S \propto d^2 \Rightarrow \delta S = 2\delta d = 2{,}0\%$. d) Đúng: $\delta V = 2\delta d + \delta h = 2\% + 1\% = 3{,}0\%$.",
            ),
            _sa(
                r"Để đo diện tích một tấm kim loại hình chữ nhật $S = a \cdot b$, học sinh đo chiều dài có sai số tỉ đối $\delta a = 1{,}5\%$ và chiều rộng có sai số tỉ đối $\delta b = 2{,}5\%$. Sai số tỉ đối của phép đo diện tích $\delta S$ bằng bao nhiêu phần trăm (chỉ nhập số)?",
                ["4", "4,0", "4.0"],
                4.0,
                r"Theo quy tắc sai số của phép nhân: $\delta S = \delta a + \delta b = 1{,}5\% + 2{,}5\% = 4\%$.",
                unit="%",
            ),
            _sa(
                r"Trong thí nghiệm đo gia tốc rơi tự do bằng công thức $g = \frac{2h}{t^2}$, sai số tỉ đối của phép đo độ cao là $\delta h = 1\%$ và của thời gian rơi là $\delta t = 2\%$. Sai số tỉ đối của gia tốc $g$ bằng bao nhiêu phần trăm (chỉ nhập số)?",
                ["5", "5,0", "5.0"],
                5.0,
                r"Áp dụng quy tắc sai số của thương và lũy thừa: $\delta g = \delta h + 2\delta t = 1\% + 2\cdot 2\% = 5\%$.",
                unit="%",
            ),
        ],
    },

    {
        "id": "phys-10-kntt-1",
        "subject_id": "physics",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương I: Động học",
        "title": "Đồ thị chuyển động, Chuyển động thẳng biến đổi đều & Sự rơi tự do",
        "summary": "Độ dịch chuyển, đồ thị (d–t) và (v–t), gia tốc tức thời, hệ 4 phương trình chuyển động thẳng biến đổi đều và quy luật chuyển động rơi tự do.",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1002,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Sau bài học này, học sinh nắm vững và vận dụng được:
> - Phân biệt chính xác quãng đường $s$ với độ dịch chuyển $\vec{d}$; khai thác thành thạo đồ thị độ dịch chuyển – thời gian $(d\text{–}t)$ và vận tốc – thời gian $(v\text{–}t)$.
> - Hiểu bản chất vectơ của gia tốc $\vec{a}$, điều kiện dấu cho chuyển động thẳng nhanh dần đều ($a \cdot v > 0$) và chậm dần đều ($a \cdot v < 0$).
> - Vận dụng linh hoạt bộ $4$ công thức chuyển động thẳng biến đổi đều và giải bài toán sự rơi tự do không vận tốc đầu.

![Đồ thị độ dịch chuyển d-t, đồ thị vận tốc v-t và chuyển động rơi tự do](/diagrams/physics/phys-10-kntt-1.svg)

### 2. Kiến thức cốt lõi & Bản chất vật lí

> **[Định nghĩa]** **Gia tốc** $\vec{a}$ là đại lượng vectơ đặc trưng cho độ nhanh chậm của sự thay đổi vận tốc theo thời gian: $\vec{a} = \frac{\Delta\vec{v}}{\Delta t}$. **Chuyển động thẳng biến đổi đều** là chuyển động có quỹ đạo thẳng và gia tốc $\vec{a}$ không đổi cả về hướng lẫn độ lớn. **Sự rơi tự do** là sự rơi của vật chỉ dưới tác dụng của trọng lực (bỏ qua lực cản không khí), là một chuyển động thẳng nhanh dần đều theo phương thẳng đứng xuống dưới với $v_0 = 0$ và gia tốc rơi tự do $g \approx 9{,}8\text{ m/s}^2$.

#### 2.1. Ý nghĩa hình học của Đồ thị $(d\text{–}t)$ và Đồ thị $(v\text{–}t)$

- Trên đồ thị **độ dịch chuyển – thời gian $(d\text{–}t)$**: **độ dốc** (hệ số góc $\tan\alpha = \frac{\Delta d}{\Delta t}$) tại mỗi điểm chính là **vận tốc** $v$. Đường thẳng xiên biểu diễn chuyển động thẳng đều; đường nằm ngang biểu diễn vật đứng yên ($v = 0$); đường parabol biểu diễn chuyển động thẳng biến đổi đều.
- Trên đồ thị **vận tốc – thời gian $(v\text{–}t)$**:
  - **Độ dốc** ($\frac{\Delta v}{\Delta t}$) chính là **gia tốc** $a$.
  - **Diện tích hình học** giới hạn bởi đồ thị $v(t)$ và trục thời gian $Ot$ biểu diễn **độ dịch chuyển** $d$ (phần phía trên trục $Ot$ có $d > 0$, phần phía dưới có $d < 0$). Tổng độ lớn các diện tích là **quãng đường** $s$!

#### 2.2. Hệ thống Công thức Chuyển động thẳng biến đổi đều & Rơi tự do

**Phương trình vận tốc tức thời:**
$$v = v_0 + at$$

**Phương trình độ dịch chuyển theo thời gian:**
$$d = v_0 t + \frac{1}{2}at^2$$

**Hệ thức độc lập thời gian:**
$$v^2 - v_0^2 = 2ad$$

**Công thức rơi tự do không vận tốc đầu ($v_0 = 0, a = g$):**
$$v = gt \qquad;\qquad h = \frac{1}{2}gt^2 \qquad;\qquad v = \sqrt{2gh} \qquad;\qquad t = \sqrt{\frac{2h}{g}}$$

| Đại lượng / Đặc điểm | Chuyển động thẳng đều | Chuyển động thẳng BĐĐ ($a = \text{const}$) | Sự rơi tự do ($v_0 = 0, a = g$) |
| :--- | :--- | :--- | :--- |
| Gia tốc $a$ ($\text{m/s}^2$) | $a = 0$ | $a = \frac{v - v_0}{t} = \text{const} \ne 0$ | $a = g \approx 9{,}8\text{ m/s}^2$ (hướng xuống) |
| Vận tốc tức thời $v$ | $v = \text{const}$ | $v = v_0 + at$ | $v = gt$ |
| Độ dịch chuyển $d$ | $d = vt$ | $d = v_0 t + \frac{1}{2}at^2 = \frac{v_0 + v}{2}t$ | $h = \frac{1}{2}gt^2$ |
| Đồ thị $(v\text{–}t)$ | Đường thẳng song song $Ot$ | Đường thẳng xiên có độ dốc $a$ | Tia xuất phát từ gốc $O$, độ dốc $g$ |
| Quãng đường các giây liên tiếp | Bằng nhau | Lập thành cấp số cộng công sai $\lvert a \rvert$ | Tỉ lệ $1 : 3 : 5 : 7 : \dots$ |

> **[Công thức trọng tâm]**
> - **Điều kiện phân loại nhanh/chậm dần đều:** Nhanh dần đều khi $\vec{a} \uparrow\uparrow \vec{v}$ ($a \cdot v > 0$); chậm dần đều khi $\vec{a} \uparrow\downarrow \vec{v}$ ($a \cdot v < 0$).
> - **Vận tốc trung bình trong chuyển động thẳng BĐĐ:** $v_{\text{tb}} = \frac{v_0 + v}{2}$ (chỉ dùng cho chuyển động thẳng biến đổi đều một chiều!).
> - **Quãng đường vật đi trong giây thứ $n$** (từ $t = n - 1$ đến $t = n$): $\Delta s_n = s(n) - s(n - 1) = v_0 + a\left(n - \frac{1}{2}\right)$. Với rơi tự do ($v_0 = 0$): $\Delta h_n = \frac{1}{2}g(2n - 1)$.

### 3. Phân dạng bài tập & Phương pháp giải

#### Dạng 1: Bài toán động học thẳng biến đổi đều & hãm phanh
- **Nhận diện:** Vật khởi hành, tăng tốc hoặc hãm phanh dừng lại; cho $3$ trong $5$ đại lượng $(v_0, v, a, t, d)$ tìm đại lượng còn lại.
- **Các bước giải:** **Bước 1:** Quy đổi đơn vị chuẩn SI (đặc biệt $1\text{ m/s} = 3{,}6\text{ km/h}$, chia $3{,}6$ để đổi $\text{km/h} \to \text{m/s}$) → **Bước 2:** Chọn chiều dương trùng chiều chuyển động ban đầu ($v_0 \ge 0$), suy ra dấu $a > 0$ (nhanh dần đều) hoặc $a < 0$ (chậm dần đều) → **Bước 3:** Chọn công thức khuyết đại lượng không đề cập (không có $t$ dùng $v^2 - v_0^2 = 2ad$).
- **Lưu ý quan trọng:** Với bài toán **hãm phanh**, luôn kiểm tra thời gian dừng hẳn $t_{\text{dừng}} = -\frac{v_0}{a}$. Nếu đề hỏi quãng đường trong $t > t_{\text{dừng}}$, vật đã dừng lại rồi nên quãng đường chỉ tính đến $t_{\text{dừng}}$!

#### Dạng 2: Khai thác đồ thị $(v\text{–}t)$ và $(d\text{–}t)$ nhiều giai đoạn
- **Nhận diện:** Cho đồ thị gấp khúc $(v\text{–}t)$ gồm các đoạn tăng tốc, đi đều, giảm tốc.
- **Các bước giải:** **Bước 1:** Đọc tọa độ $(t_i, v_i)$ tại các đỉnh gấp khúc → **Bước 2:** Tính gia tốc từng đoạn $a_i = \frac{v_2 - v_1}{t_2 - t_1}$ → **Bước 3:** Tính độ dịch chuyển mỗi giai đoạn bằng diện tích tam giác/hình chữ nhật/hình thang dưới đồ thị rồi cộng đại số.

#### Dạng 3: Bài toán Sự rơi tự do & Quãng đường giây cuối cùng
- **Nhận diện:** Thả rơi vật từ độ cao $h$, tìm thời gian rơi, vận tốc chạm đất, hoặc quãng đường rơi trong $k$ giây cuối cùng.
- **Các bước giải:** **Bước 1:** Viết $h = \frac{1}{2}gt^2$ và quãng đường rơi trước $k$ giây cuối là $h' = \frac{1}{2}g(t - k)^2$ → **Bước 2:** Lập hiệu $\Delta h = h - h' = \frac{1}{2}g\left[t^2 - (t - k)^2\right]$ để giải nhanh ẩn $t$ rồi suy ra $h$ và $v = gt$.

> **[Ví dụ minh họa]** Một ô tô đang chạy trên đường thẳng với tốc độ $72\text{ km/h}$ thì người lái hãm phanh, xe chuyển động chậm dần đều với độ lớn gia tốc $2{,}5\text{ m/s}^2$. Tính thời gian từ lúc hãm phanh đến khi dừng hẳn và quãng đường xe trượt thêm được.
> - **Bước 1 (Đổi đơn vị & Chọn chiều dương):** Đổi $v_0 = \frac{72}{3{,}6} = 20\text{ m/s}$. Chọn chiều dương là chiều chuyển động của xe, vì xe chậm dần đều nên $a = -2{,}5\text{ m/s}^2$, lúc dừng hẳn $v = 0$.
> - **Bước 2 (Thời gian dừng hẳn):** $t = \frac{v - v_0}{a} = \frac{0 - 20}{-2{,}5} = 8\text{ s}$.
> - **Bước 3 (Quãng đường hãm phanh):** Dùng hệ thức độc lập thời gian: $s = \frac{v^2 - v_0^2}{2a} = \frac{0 - 20^2}{2 \cdot (-2{,}5)} = 80\text{ m}$ (kiểm tra lại bằng diện tích tam giác đồ thị $(v\text{–}t)$: $s = \frac{1}{2} \cdot 8 \cdot 20 = 80\text{ m}$).

### 4. Bẫy đề thi, Mẹo giải nhanh & Ứng dụng thực tế

> **[Bẫy & Sai lầm thường gặp]**
> - **Bẫy 1 (Đánh đồng $a < 0$ với chậm dần đều):** Nếu chọn chiều dương ngược chiều chuyển động ($v < 0$) và $a < 0$ thì $a \cdot v > 0$: vật đang chạy **nhanh dần đều** theo chiều âm!
> - **Bẫy 2 (Bẫy hãm phanh vượt quá thời gian dừng):** Xe dừng sau $5\text{ s}$ mà đề hỏi quãng đường trong $7\text{ s}$ — thay thẳng $t = 7\text{ s}$ vào $v_0 t + \frac{1}{2}at^2$ sẽ cho kết quả sai vì xe bị tính "đi giật lùi" $2\text{ s}$ cuối!
> - **Bẫy 3 (Quên đổi $\text{km/h} \to \text{m/s}$):** Thay trực tiếp $v = 54\text{ km/h}$ cùng $t = 5\text{ s}$ vào $v = v_0 + at$ gây lệch đơn vị tới $3{,}6$ lần.
> - **Bẫy 4 (Nghĩ vật nặng rơi nhanh hơn vật nhẹ):** Trong chân không (bỏ qua lực cản không khí), mọi vật dù nặng hay nhẹ đều rơi tự do với **cùng gia tốc $g$** như nhau (thí nghiệm ống Newton).

> **[Mẹo giải nhanh]**
> - **Quy tắc $3{,}6$ thần tốc:** $18\text{ km/h} = 5\text{ m/s}$; $36\text{ km/h} = 10\text{ m/s}$; $54\text{ km/h} = 15\text{ m/s}$; $72\text{ km/h} = 20\text{ m/s}$; $90\text{ km/h} = 25\text{ m/s}$; $108\text{ km/h} = 30\text{ m/s}$.
> - **Dùng diện tích $(v\text{–}t)$ thay vì công thức dài:** Khi bài cho vận tốc đầu $v_0$, vận tốc cuối $v$ và thời gian $t$, quãng đường chính là diện tích hình thang $s = \frac{v_0 + v}{2} \cdot t$ — tính nhẩm trong $2$ giây không cần tìm $a$!
> - **Mẹo rơi tự do $g = 10\text{ m/s}^2$:** Sau $t = 1, 2, 3, 4, 5\text{ s}$, quãng đường rơi lần lượt là $5, 20, 45, 80, 125\text{ m}$ ($5t^2$), và quãng đường riêng từng giây là $5, 15, 25, 35, 45\text{ m}$.

> **[Ứng dụng thực tế]** Công thức quãng đường phanh $s_{\text{phanh}} = \frac{v_0^2}{2\lvert a \rvert}$ cho thấy nếu chạy xe tăng tốc độ lên **gấp đôi**, quãng đường phanh tăng lên **gấp $4$ lần** — đây là cơ sở vật lí để quy định khoảng cách an toàn trên đường cao tốc và thiết kế hệ thống phanh ABS/phanh khẩn cấp tự động (AEB) trên ô tô hiện đại.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Hãm phanh chuyển động thẳng chậm dần đều (Vật lí 10)",
                "prompt_markdown": r"Một ô tô đang chạy với tốc độ $v_0 = 54\text{ km/h}$ thì hãm phanh, chuyển động thẳng chậm dần đều và dừng lại hẳn sau $5\text{ s}$. Tính gia tốc $a$, vận tốc của xe sau $3\text{ s}$ kể từ lúc hãm phanh và tổng quãng đường xe đi được trong $5\text{ s}$ đó.",
                "hint_markdown": r"Đổi $54\text{ km/h} = 15\text{ m/s}$, chọn chiều dương trùng chiều chuyển động rồi áp dụng $v = v_0 + at$ và $s = \frac{v_0 + v}{2}t$.",
                "solution_markdown": r"""**Bước 1. Đổi đơn vị và tính gia tốc:**
Đổi $v_0 = \frac{54}{3{,}6} = 15\text{ m/s}$. Khi dừng hẳn sau $t = 5\text{ s}$, ta có $v = 0$:
$$a = \frac{v - v_0}{t} = \frac{0 - 15}{5} = -3\text{ m/s}^2.$$

**Bước 2. Vận tốc sau $3\text{ s}$ kể từ lúc hãm phanh:**
$$v_3 = v_0 + a t_3 = 15 + (-3)\cdot 3 = 6\text{ m/s} = 21{,}6\text{ km/h}.$$

**Bước 3. Quãng đường đi được trong $5\text{ s}$:**
$$s = v_0 t + \frac{1}{2}at^2 = 15\cdot 5 + \frac{1}{2}(-3)\cdot 5^2 = 75 - 37{,}5 = 37{,}5\text{ m}.$$""",
            },
            {
                "source_label": "Thông hiểu · Khai thác đồ thị (v–t) ba giai đoạn (Vật lí 10)",
                "prompt_markdown": r"Một tàu điện rời ga chuyển động thẳng theo $3$ giai đoạn liên tiếp: từ $0\text{ s}$ đến $4\text{ s}$ tăng tốc đều từ $0$ lên $12\text{ m/s}$; từ $4\text{ s}$ đến $10\text{ s}$ chạy thẳng đều ở tốc độ $12\text{ m/s}$; từ $10\text{ s}$ đến $14\text{ s}$ hãm phanh chậm dần đều đến khi dừng hẳn. Tính gia tốc từng giai đoạn, tổng độ dịch chuyển $d$ và tốc độ trung bình trên cả hành trình.",
                "hint_markdown": r"Đồ thị $(v\text{–}t)$ tạo với trục thời gian một hình thang cân có đáy lớn $14\text{ s}$, đáy nhỏ $6\text{ s}$ và chiều cao $12\text{ m/s}$.",
                "solution_markdown": r"""**Bước 1. Gia tốc của $3$ giai đoạn:**
- Giai đoạn 1 ($0 \to 4\text{ s}$): $a_1 = \frac{12 - 0}{4 - 0} = +3\text{ m/s}^2$.
- Giai đoạn 2 ($4 \to 10\text{ s}$): $a_2 = 0\text{ m/s}^2$ (chuyển động thẳng đều).
- Giai đoạn 3 ($10 \to 14\text{ s}$): $a_3 = \frac{0 - 12}{14 - 10} = -3\text{ m/s}^2$.

**Bước 2. Tổng độ dịch chuyển (diện tích hình thang dưới đồ thị $v\text{–}t$):**
$$d = \frac{(14 + 6) \cdot 12}{2} = 120\text{ m}.$$
(Kiểm tra theo từng đoạn: $d_1 = 24\text{ m}$, $d_2 = 72\text{ m}$, $d_3 = 24\text{ m} \Rightarrow d = 120\text{ m}$.)

**Bước 3. Tốc độ trung bình trên cả hành trình:**
$$v_{\text{tb}} = \frac{120}{14} = \frac{60}{7} \approx 8{,}57\text{ m/s}.$$""",
            },
            {
                "source_label": "Vận dụng · Sự rơi tự do và quãng đường giây cuối (Vật lí 10)",
                "prompt_markdown": r"Thả một hòn bi thép rơi tự do không vận tốc đầu từ đỉnh một tòa tháp cao $h = 80\text{ m}$ xuống mặt đất, lấy $g = 10\text{ m/s}^2$. Tính thời gian rơi, vận tốc ngay khi chạm đất và quãng đường hòn bi đi được trong giây cuối cùng trước khi chạm đất.",
                "hint_markdown": r"Tìm tổng thời gian rơi $t = \sqrt{2h/g}$, sau đó lấy tổng độ cao $h$ trừ đi quãng đường rơi trong $(t - 1)$ giây đầu tiên.",
                "solution_markdown": r"""**Bước 1. Thời gian rơi và vận tốc chạm đất:**
$$t = \sqrt{\frac{2h}{g}} = \sqrt{\frac{2 \cdot 80}{10}} = \sqrt{16} = 4\text{ s}.$$
$$v = gt = 10 \cdot 4 = 40\text{ m/s}.$$

**Bước 2. Quãng đường rơi trong $3\text{ s}$ đầu tiên:**
$$h_3 = \frac{1}{2}g t_3^2 = \frac{1}{2} \cdot 10 \cdot 3^2 = 45\text{ m}.$$

**Bước 3. Quãng đường rơi trong giây cuối cùng (giây thứ $4$):**
$$\Delta h_4 = h - h_3 = 80 - 45 = 35\text{ m}.$$""",
            },
        ],
        "quiz": [
            _mc(
                r"Trong chuyển động thẳng chậm dần đều, nhận xét nào sau đây là **đúng**?",
                [
                    r"Gia tốc luôn có giá trị âm ($a < 0$)",
                    r"Vectơ gia tốc cùng chiều với vectơ vận tốc",
                    r"Tích giữa gia tốc và vận tốc luôn âm ($a \cdot v < 0$)",
                    r"Quãng đường đi được tỉ lệ thuận với thời gian",
                ],
                2,
                r"Chuyển động thẳng chậm dần đều xảy ra khi vectơ gia tốc ngược chiều vectơ vận tốc, tức $a \cdot v < 0$ (không phụ thuộc chọn chiều dương).",
            ),
            _mc(
                r"Trên đồ thị vận tốc – thời gian $(v\text{–}t)$ của một vật chuyển động thẳng, **diện tích hình học** giới hạn bởi đồ thị và trục thời gian biểu thị đại lượng nào?",
                [
                    r"Gia tốc của chuyển động",
                    r"Độ dịch chuyển của vật trong khoảng thời gian xét",
                    r"Tốc độ tức thời tại thời điểm cuối",
                    r"Lực tổng hợp tác dụng lên vật",
                ],
                1,
                r"Trên đồ thị $(v\text{–}t)$, độ dốc biểu thị gia tốc $a$, còn diện tích giới hạn dưới đường biểu diễn là độ dịch chuyển $d$.",
            ),
            _mc(
                r"Trong ống Newton đã hút hết không khí, thả đồng thời một viên bi chì và một chiếc lông chim từ cùng độ cao. Hiện tượng nào xảy ra?",
                [
                    r"Viên bi chì chạm đáy ống trước do nặng hơn",
                    r"Chiếc lông chim chạm đáy trước do cản nhỏ hơn",
                    r"Cả hai rơi nhanh như nhau và chạm đáy ống cùng lúc",
                    r"Cả hai chuyển động thẳng đều xuống đáy ống",
                ],
                2,
                r"Khi không có lực cản không khí, mọi vật đều rơi tự do với cùng gia tốc $g$ như nhau nên chạm đáy đồng thời.",
            ),
            _mc(
                r"Một xe máy đang đi với vận tốc $10\text{ m/s}$ thì tăng tốc nhanh dần đều với gia tốc $a = 2\text{ m/s}^2$. Sau khi đi thêm được $24\text{ m}$, vận tốc của xe đạt bao nhiêu?",
                [r"$12\text{ m/s}$", r"$14\text{ m/s}$", r"$16\text{ m/s}$", r"$20\text{ m/s}$"],
                1,
                r"Áp dụng $v^2 - v_0^2 = 2as \Rightarrow v = \sqrt{10^2 + 2 \cdot 2 \cdot 24} = \sqrt{196} = 14\text{ m/s}$.",
            ),
            _tf(
                r"Một ô tô khởi hành từ trạng thái đứng yên chuyển động thẳng nhanh dần đều với gia tốc $a = 2\text{ m/s}^2$. Xét các nhận định sau:",
                [
                    r"Sau $5\text{ s}$, vận tốc của ô tô đạt $10\text{ m/s}$.",
                    r"Quãng đường ô tô đi được trong $5\text{ s}$ đầu là $25\text{ m}$.",
                    r"Đồ thị $(v\text{–}t)$ là đường thẳng đi qua gốc tọa độ với độ dốc bằng $2$.",
                    r"Trong riêng giây thứ $5$, ô tô đi được quãng đường $10\text{ m}$.",
                ],
                [True, True, True, False],
                r"a) Đúng: $v = 2 \cdot 5 = 10\text{ m/s}$. b) Đúng: $s_5 = \frac{1}{2}\cdot 2 \cdot 5^2 = 25\text{ m}$. c) Đúng: $v = 2t$ qua gốc $O$, hệ số góc $a = 2$. d) Sai: trong giây thứ $5$, $\Delta s_5 = s_5 - s_4 = 25 - 16 = 9\text{ m}$ (không phải $10\text{ m}$).",
            ),
            _sa(
                r"Một vật được thả rơi tự do không vận tốc đầu từ độ cao $h = 45\text{ m}$, lấy $g = 10\text{ m/s}^2$. Tính tốc độ của vật ngay trước khi chạm đất (theo đơn vị $\text{m/s}$).",
                ["30", "30,0", "30.0"],
                30.0,
                r"Áp dụng công thức rơi tự do $v = \sqrt{2gh} = \sqrt{2 \cdot 10 \cdot 45} = \sqrt{900} = 30\text{ m/s}$.",
                unit="m/s",
            ),
            _sa(
                r"Một đoàn tàu đang chạy với vận tốc $v_0 = 10\text{ m/s}$ thì tăng tốc thẳng nhanh dần đều với gia tốc $a = 0{,}5\text{ m/s}^2$ trong thời gian $20\text{ s}$. Tính quãng đường tàu đi được trong $20\text{ s}$ đó (theo đơn vị $\text{m}$).",
                ["300"],
                300.0,
                r"Quãng đường $s = v_0 t + \frac{1}{2}at^2 = 10 \cdot 20 + \frac{1}{2} \cdot 0{,}5 \cdot 20^2 = 200 + 100 = 300\text{ m}$.",
                unit="m",
            ),
        ],
    },

    {
        "id": "phys-10-kntt-2",
        "subject_id": "physics",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương I: Động học",
        "title": "Tốc độ, Vận tốc & Chuyển động ném ngang – ném xiên (Lab 2D)",
        "summary": "Tính tương đối của chuyển động, công thức cộng vận tốc, phân tích chuyển động ném ngang – ném xiên thành hai phương độc lập Ox và Oy, tầm xa, độ cao cực đại & ảnh hưởng lực cản không khí trên Lab 2D.",
        "has_lab": True,
        "sim_type": "projectile_drag",
        "sim_config": {"v0": 25, "angle": 45, "h0": 0, "planet": "earth", "airDrag": True},
        "sort_order": 1003,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Sau bài học này, học sinh nắm vững và vận dụng được:
> - Phân biệt tốc độ và vận tốc; vận dụng công thức cộng vận tốc $\vec{v}_{13} = \vec{v}_{12} + \vec{v}_{23}$ trong các bài toán chuyển động tương đối (thuyền qua sông, mưa rơi).
> - Phân tích được chuyển động ném ngang và ném xiên thành hai chuyển động thành phần độc lập theo phương ngang $Ox$ (thẳng đều) và phương thẳng đứng $Oy$ (biến đổi đều với gia tốc $g$).
> - Tính chính xác thời gian bay, độ cao cực đại $H_{\max}$, tầm bay xa $L$, vận tốc chạm đất và so sánh trực quan quỹ đạo lí tưởng với quỹ đạo có lực cản trên **Lab 2D**.

![Sơ đồ quỹ đạo parabol ném ngang và ném xiên, phân tích vận tốc vx – vy, tầm xa L và độ cao cực đại H](/diagrams/physics/phys-10-kntt-2.svg)

### 2. Kiến thức cốt lõi & Bản chất vật lí

> **[Định nghĩa]** **Tính tương đối của chuyển động** phát biểu rằng hình dạng quỹ đạo và vận tốc của một vật phụ thuộc vào hệ quy chiếu chọn để quan sát. **Chuyển động ném** (bỏ qua sức cản không khí) là chuyển động của vật được truyền vận tốc ban đầu $\vec{v}_0$ rồi chỉ còn chịu tác dụng duy nhất của trọng lực hướng thẳng đứng xuống dưới — do đó chuyển động theo hai trục $Ox$ và $Oy$ diễn ra hoàn toàn độc lập nhau.

#### 2.1. Công thức Cộng vận tốc (Chuyển động tương đối)

Gọi $(1)$ là vật chuyển động, $(2)$ là hệ quy chiếu chuyển động (dòng nước, gió, toa tàu), $(3)$ là hệ quy chiếu đứng yên (bờ sông, mặt đất):

**Công thức cộng vận tốc vectơ:**
$$\vec{v}_{13} = \vec{v}_{12} + \vec{v}_{23}$$

- Cùng chiều ($\vec{v}_{12} \uparrow\uparrow \vec{v}_{23}$, ví dụ thuyền xuôi dòng): $v_{13} = v_{12} + v_{23}$.
- Ngược chiều ($\vec{v}_{12} \uparrow\downarrow \vec{v}_{23}$, ví dụ thuyền ngược dòng): $v_{13} = \lvert v_{12} - v_{23} \rvert$.
- Vuông góc ($\vec{v}_{12} \perp \vec{v}_{23}$, ví dụ mũi thuyền hướng vuông góc bờ): $v_{13} = \sqrt{v_{12}^2 + v_{23}^2}$.

#### 2.2. Hệ phương trình Chuyển động Ném ngang & Ném xiên (Bỏ qua lực cản)

**Tầm xa chuyển động ném ngang từ độ cao $h_0$:**
$$t_{\text{bay}} = \sqrt{\frac{2h_0}{g}} \qquad;\qquad L = v_0 \sqrt{\frac{2h_0}{g}}$$

**Phương trình tọa độ chuyển động ném xiên từ mặt đất (góc $\alpha$):**
$$x = (v_0\cos\alpha)\,t \qquad;\qquad y = (v_0\sin\alpha)\,t - \frac{1}{2}gt^2$$

**Độ cao cực đại và Tầm bay xa của chuyển động ném xiên từ mặt đất:**
$$H_{\max} = \frac{v_0^2 \sin^2\alpha}{2g} \qquad;\qquad L = \frac{v_0^2 \sin(2\alpha)}{g}$$

| Đặc trưng chuyển động | Ném ngang từ độ cao $h_0$ ($\alpha = 0^\circ$) | Ném xiên góc $\alpha$ từ mặt đất ($h_0 = 0$) |
| :--- | :--- | :--- |
| Thành phần vận tốc $Ox$ | $v_x = v_0 = \text{const}$ | $v_x = v_0\cos\alpha = \text{const}$ |
| Thành phần vận tốc $Oy$ | $v_y = -gt$ (nếu $Oy$ hướng lên) | $v_y = v_0\sin\alpha - gt$ |
| Thời gian chuyển động | $t = \sqrt{\frac{2h_0}{g}}$ (chỉ phụ thuộc $h_0, g$) | $T = \frac{2v_0\sin\alpha}{g}$ (lên bằng xuống: $t_{\text{lên}} = \frac{v_0\sin\alpha}{g}$) |
| Tầm xa lí tưởng $L$ | $L = v_0\sqrt{\frac{2h_0}{g}}$ | $L = \frac{v_0^2\sin(2\alpha)}{g}$ (cực đại tại $\alpha = 45^\circ$) |
| Quỹ đạo & Ảnh hưởng lực cản | Nhánh parabol; có lực cản thì $L$ giảm, đường rơi dốc hơn | Parabol đối xứng; có lực cản thì quỹ đạo bất đối xứng, $H, L$ đều giảm |

> **[Công thức trọng tâm]**
> - **Độ lớn vận tốc tại thời điểm bất kì:** $v = \sqrt{v_x^2 + v_y^2}$; riêng lúc chạm đất của vật ném ngang: $v_{\text{đất}} = \sqrt{v_0^2 + 2gh_0}$.
> - **Góc ném tối ưu (không lực cản, $h_0 = 0$):** Tầm xa $L$ đạt cực đại $L_{\max} = \frac{v_0^2}{g}$ khi $\sin(2\alpha) = 1 \Leftrightarrow \alpha = 45^\circ$. Hai góc phụ nhau ($\alpha_1 + \alpha_2 = 90^\circ$, như $30^\circ$ và $60^\circ$) cho **cùng tầm xa $L$**!
> - **Thí nghiệm trên Lab 2D (`projectile_drag`):** Bật/tắt `airDrag` và đổi hành tinh (`earth`, `moon`, `mars`) để thấy rõ: trên Mặt Trăng ($g = 1{,}62\text{ m/s}^2$), tầm xa tăng gấp hơn $6$ lần so với Trái Đất; còn khi bật lực cản không khí, góc ném cho tầm xa lớn nhất thực tế nhỏ hơn $45^\circ$ (khoảng $38^\circ$–$42^\circ$).

### 3. Phân dạng bài tập & Phương pháp giải

#### Dạng 1: Bài toán cộng vận tốc (ca nô trên sông, máy bay gặp gió)
- **Nhận diện:** Cho vận tốc vật đối với môi trường ($v_{12}$) và vận tốc môi trường đối với đất ($v_{23}$).
- **Các bước giải:** **Bước 1:** Quy ước rõ chỉ số $(1)$ vật, $(2)$ nước/gió, $(3)$ bờ/đất → **Bước 2:** Xác định góc giữa $\vec{v}_{12}$ và $\vec{v}_{23}$ → **Bước 3:** Chiếu công thức $\vec{v}_{13} = \vec{v}_{12} + \vec{v}_{23}$ để tìm $v_{13}$ và thời gian di chuyển $t = s / v_{13}$.

#### Dạng 2: Chuyển động ném ngang từ độ cao $h_0$
- **Nhận diện:** Máy bay thả hàng, viên bi lăn khỏi mép bàn, thác nước đổ ngang.
- **Các bước giải:** **Bước 1:** Tìm thời gian rơi từ phương đứng $t = \sqrt{\frac{2h_0}{g}}$ → **Bước 2:** Tính tầm xa $L = v_0 t$ → **Bước 3:** Nếu hỏi vận tốc chạm đất, tính $v_y = gt = \sqrt{2gh_0}$ rồi tổng hợp $v = \sqrt{v_0^2 + v_y^2}$ và góc hợp với phương ngang $\tan\theta = \frac{v_y}{v_0}$.

#### Dạng 3: Chuyển động ném xiên góc $\alpha$ từ mặt đất
- **Nhận diện:** Đẩy tạ, đá bóng, vòi phun nước nghiêng góc $\alpha$ với phương ngang.
- **Các bước giải:** **Bước 1:** Tách ngay hai thành phần $v_{0x} = v_0\cos\alpha$ và $v_{0y} = v_0\sin\alpha$ → **Bước 2:** Tại đỉnh quỹ đạo có $v_y = 0 \Rightarrow t_{\text{lên}} = \frac{v_{0y}}{g}$ và $H_{\max} = \frac{v_{0y}^2}{2g}$ → **Bước 3:** Thời gian bay $T = 2t_{\text{lên}}$ và tầm xa $L = v_{0x}\cdot T = \frac{v_0^2\sin(2\alpha)}{g}$.

> **[Ví dụ minh họa]** Một vật được ném theo phương ngang từ độ cao $h_0 = 20\text{ m}$ với vận tốc đầu $v_0 = 15\text{ m/s}$ (lấy $g = 10\text{ m/s}^2$, bỏ qua lực cản). Tính thời gian bay, tầm ném xa và độ lớn vận tốc của vật ngay trước khi chạm đất.
> - **Bước 1 (Thời gian rơi theo trục $Oy$):** $t = \sqrt{\frac{2h_0}{g}} = \sqrt{\frac{2 \cdot 20}{10}} = 2\text{ s}$.
> - **Bước 2 (Tầm xa theo trục $Ox$):** $L = v_0 t = 15 \cdot 2 = 30\text{ m}$.
> - **Bước 3 (Vận tốc chạm đất):** Thành phần thẳng đứng $v_y = gt = 10 \cdot 2 = 20\text{ m/s}$, thành phần ngang $v_x = v_0 = 15\text{ m/s}$. Suy ra độ lớn vận tốc chạm đất $v = \sqrt{15^2 + 20^2} = \sqrt{625} = 25\text{ m/s}$.

### 4. Bẫy đề thi, Mẹo giải nhanh & Ứng dụng thực tế

> **[Bẫy & Sai lầm thường gặp]**
> - **Bẫy 1 (Tưởng ném ngang mạnh hơn thì rơi lâu hơn):** Thời gian chạm đất của vật ném ngang $t = \sqrt{\frac{2h_0}{g}}$ hoàn toàn **độc lập với $v_0$**! Hai viên bi cùng độ cao, một thả rơi tự do và một bắn ngang tốc độ $50\text{ m/s}$, sẽ chạm đất **cùng một thời điểm** (bỏ qua lực cản).
> - **Bẫy 2 (Tưởng tại đỉnh quỹ đạo ném xiên thì vận tốc bằng $0$):** Tại đỉnh quỹ đạo, chỉ có $v_y = 0$, còn thành phần ngang $v_x = v_0\cos\alpha \ne 0$! Vận tốc tại đỉnh khác $0$ và đạt cực tiểu $v_{\min} = v_0\cos\alpha$.
> - **Bẫy 3 (Dùng công thức $L = \frac{v_0^2\sin(2\alpha)}{g}$ khi ném xiên từ độ cao $h_0 > 0$):** Công thức đó chỉ đúng khi điểm ném và điểm chạm đất **ngang bằng nhau** ($h_0 = 0$). Khi $h_0 > 0$, phải giải phương trình $y(t) = h_0 + (v_0\sin\alpha)t - \frac{1}{2}gt^2 = 0$ để tìm thời gian bay!

> **[Mẹo giải nhanh]**
> - **Tỉ số đẹp $\frac{H_{\max}}{L} = \frac{\tan\alpha}{4}$:** Khi ném xiên từ mặt đất, nhớ ngay $L = 4H_{\max}\cot\alpha$. Đặc biệt ở góc $\alpha = 45^\circ$ thì tầm xa luôn đúng bằng **$4$ lần độ cao cực đại** ($L = 4H_{\max}$)!
> - **Phát hiện nhanh góc bổ sung:** Nếu đề bảo góc $30^\circ$ và góc $\alpha$ cho cùng tầm xa khi cùng $v_0$ từ mặt đất, chọn ngay $\alpha = 90^\circ - 30^\circ = 60^\circ$!
> - **Chuyển nhanh bài toán thuyền đi xuôi rồi ngược dòng:** Thời gian tổng không bằng $\frac{2s}{v_{12}}$ mà lớn hơn vì $t = \frac{s}{v_{12}+v_{23}} + \frac{s}{v_{12}-v_{23}} = \frac{2s v_{12}}{v_{12}^2 - v_{23}^2}$.

> **[Ứng dụng thực tế]** Nguyên lí độc lập chuyển động là cơ sở để tính toán điểm thả hàng cứu trợ từ máy bay trực thăng (phải thả **trước** khi bay tới đỉnh mục tiêu một khoảng $L = v_0\sqrt{2h_0/g}$), điều chỉnh góc phun vòi chữa cháy cao tầng, tối ưu góc đẩy tạ/ném lao trong điền kinh (thực tế góc đẩy tạ tối ưu khoảng $40^\circ$–$42^\circ$ do điểm rời tay cao hơn mặt đất $h_0 \approx 2\text{ m}$ và có lực cản không khí).""",
        "exercises": [
            {
                "source_label": "Cơ bản · Ném xiên từ mặt đất trên Lab 2D (Vật lí 10)",
                "prompt_markdown": r"Một vật được ném xiên từ mặt đất ($h_0 = 0$) với tốc độ ban đầu $v_0 = 25\text{ m/s}$, góc ném $\alpha = 45^\circ$ trên Trái Đất ($g = 9{,}81\text{ m/s}^2$, bỏ qua lực cản không khí). Tính độ cao cực đại $H_{\max}$, thời gian bay $T$ và tầm xa lí tưởng $L$.",
                "hint_markdown": r"Bấm **Nạp số liệu vào Lab** để quan sát quỹ đạo nét đứt lí tưởng; áp dụng $H_{\max} = \frac{v_0^2\sin^2\alpha}{2g}$, $T = \frac{2v_0\sin\alpha}{g}$ và $L = \frac{v_0^2\sin(2\alpha)}{g}$.",
                "solution_markdown": r"""**Bước 1. Phân tích vận tốc ban đầu:**
$$v_{0x} = v_{0y} = 25\sin 45^\circ = \frac{25\sqrt{2}}{2} \approx 17{,}68\text{ m/s}.$$

**Bước 2. Độ cao cực đại và thời gian bay:**
$$H_{\max} = \frac{v_{0y}^2}{2g} = \frac{312{,}5}{2 \cdot 9{,}81} \approx 15{,}93\text{ m}.$$
$$T = \frac{2v_{0y}}{g} = \frac{25\sqrt{2}}{9{,}81} \approx 3{,}60\text{ s}.$$

**Bước 3. Tầm xa lí tưởng:**
$$L = \frac{v_0^2 \sin(2 \cdot 45^\circ)}{g} = \frac{25^2 \cdot \sin 90^\circ}{9{,}81} = \frac{625}{9{,}81} \approx 63{,}71\text{ m}.$$
(Kiểm tra nhanh: $L = 4H_{\max} \approx 4 \cdot 15{,}93 = 63{,}72\text{ m}$.)""",
                "lab_params": {"v0": 25, "angle": 45, "h0": 0, "planet": "earth", "airDrag": False},
            },
            {
                "source_label": "Thông hiểu · Máy bay cứu trợ thả hàng ném ngang (Vật lí 10)",
                "prompt_markdown": r"Một máy bay cứu trợ bay ngang ở độ cao $h_0 = 125\text{ m}$ với tốc độ không đổi $v_0 = 40\text{ m/s}$ (lấy $g = 10\text{ m/s}^2$, bỏ qua lực cản). Cần thả gói hàng cách mục tiêu theo phương ngang bao xa để hàng rơi trúng đích, và tốc độ gói hàng ngay trước khi chạm đất bằng bao nhiêu?",
                "hint_markdown": r"Tính thời gian rơi theo phương đứng $t = \sqrt{2h_0/g}$, tầm xa $L = v_0 t$, rồi tính vận tốc chạm đất $v = \sqrt{v_0^2 + (gt)^2}$.",
                "solution_markdown": r"""**Bước 1. Thời gian rơi của gói hàng:**
$$t = \sqrt{\frac{2h_0}{g}} = \sqrt{\frac{2 \cdot 125}{10}} = \sqrt{25} = 5\text{ s}.$$

**Bước 2. Khoảng cách ngang cần thả trước mục tiêu:**
$$L = v_0 t = 40 \cdot 5 = 200\text{ m}.$$

**Bước 3. Tốc độ gói hàng ngay trước khi chạm đất:**
Thành phần vận tốc thẳng đứng $v_y = gt = 10 \cdot 5 = 50\text{ m/s}$, thành phần ngang $v_x = 40\text{ m/s}$:
$$v = \sqrt{v_x^2 + v_y^2} = \sqrt{40^2 + 50^2} = \sqrt{4100} = 10\sqrt{41} \approx 64{,}03\text{ m/s}.$$""",
                "lab_params": {"v0": 40, "angle": 0, "h0": 125, "planet": "earth", "airDrag": False},
            },
            {
                "source_label": "Vận dụng · So sánh chuyển động ném trên Trái Đất và Mặt Trăng (Vật lí 10)",
                "prompt_markdown": r"Một phi hành gia bắn một vật nhỏ từ mặt đất với tốc độ ban đầu $v_0 = 20\text{ m/s}$ dưới góc ném $\alpha = 45^\circ$ (bỏ qua lực cản). So sánh tầm xa lí tưởng của vật trên Trái Đất ($g_1 = 9{,}81\text{ m/s}^2$) và trên Mặt Trăng ($g_2 = 1{,}62\text{ m/s}^2$).",
                "hint_markdown": r"Nạp tham số vào Lab 2D để chuyển đổi giữa hành tinh Trái Đất và Mặt Trăng; dùng $L = \frac{v_0^2\sin(2\alpha)}{g}$ để tính và lập tỉ số $L_2 / L_1$.",
                "solution_markdown": r"""**Bước 1. Tầm xa trên Trái Đất:**
$$L_1 = \frac{v_0^2 \sin 90^\circ}{g_1} = \frac{20^2}{9{,}81} \approx 40{,}77\text{ m}.$$

**Bước 2. Tầm xa trên Mặt Trăng:**
$$L_2 = \frac{v_0^2 \sin 90^\circ}{g_2} = \frac{20^2}{1{,}62} \approx 246{,}91\text{ m}.$$

**Bước 3. So sánh tỉ số:**
$$\frac{L_2}{L_1} = \frac{g_1}{g_2} = \frac{9{,}81}{1{,}62} \approx 6{,}06\text{ lần}.$$
Do gia tốc trọng trường trên Mặt Trăng nhỏ hơn khoảng $6{,}06$ lần nên cùng vận tốc và góc bắn, vật bay xa gấp hơn $6$ lần.""",
                "lab_params": {"v0": 20, "angle": 45, "h0": 0, "planet": "moon", "airDrag": False},
            },
        ],
        "quiz": [
            _mc(
                r"Hai viên bi giống nhau ở cùng độ cao $h$: bi $1$ thả rơi tự do, bi $2$ ném ngang với vận tốc $v_0 = 20\text{ m/s}$. Bỏ qua sức cản không khí, nhận xét nào đúng?",
                [
                    r"Bi $1$ chạm đất trước vì đi đoạn đường ngắn hơn",
                    r"Bi $2$ chạm đất trước vì có vận tốc ban đầu lớn hơn",
                    r"Cả hai viên bi chạm đất cùng một thời điểm",
                    r"Thời gian chạm đất của bi $2$ tỉ lệ thuận với $v_0$",
                ],
                2,
                r"Chuyển động theo phương thẳng đứng $Oy$ của cả hai bi đều là rơi tự do $h = \frac{1}{2}gt^2$ nên thời gian rơi bằng nhau.",
            ),
            _mc(
                r"Trong chuyển động ném xiên từ mặt đất góc $\alpha$ (bỏ qua lực cản không khí), tại **đỉnh cao nhất** của quỹ đạo, vận tốc của vật có độ lớn bằng:",
                [r"$0$", r"$v_0\sin\alpha$", r"$v_0\cos\alpha$", r"$v_0$"],
                2,
                r"Tại đỉnh quỹ đạo, $v_y = 0$ nhưng thành phần vận tốc ngang không đổi $v_x = v_0\cos\alpha$, nên $v = v_0\cos\alpha$.",
            ),
            _mc(
                r"Bỏ qua lực cản không khí, để tầm bay xa của một vật ném xiên từ mặt đất đạt giá trị cực đại với cùng tốc độ đầu $v_0$, cần chọn góc ném $\alpha$ bằng bao nhiêu?",
                [r"$30^\circ$", r"$45^\circ$", r"$60^\circ$", r"$75^\circ$"],
                1,
                r"Tầm xa $L = \frac{v_0^2\sin(2\alpha)}{g}$ đạt cực đại khi $\sin(2\alpha) = 1 \Leftrightarrow \alpha = 45^\circ$.",
            ),
            _mc(
                r"Một chiếc thuyền hướng mũi vuông góc với bờ sông chạy với vận tốc $4\text{ m/s}$ so với nước. Nước sông chảy đều dọc theo bờ với vận tốc $3\text{ m/s}$. Tốc độ của thuyền so với bờ sông là:",
                [r"$1\text{ m/s}$", r"$5\text{ m/s}$", r"$7\text{ m/s}$", r"$3{,}5\text{ m/s}$"],
                1,
                r"Vì $\vec{v}_{12} \perp \vec{v}_{23}$ nên $v_{13} = \sqrt{4^2 + 3^2} = 5\text{ m/s}$.",
            ),
            _tf(
                r"Một quả bóng được đá xiên từ mặt đất với tốc độ ban đầu $v_0 = 20\text{ m/s}$ hợp với phương ngang góc $\alpha = 30^\circ$, lấy $g = 10\text{ m/s}^2$, bỏ qua lực cản không khí. Xét các nhận định sau:",
                [
                    r"Thành phần vận tốc ban đầu theo phương thẳng đứng là $v_{0y} = 10\text{ m/s}$.",
                    r"Thời gian từ lúc đá đến khi bóng đạt độ cao cực đại là $1\text{ s}$.",
                    r"Độ cao cực đại của quả bóng là $10\text{ m}$.",
                    r"Nếu đá lại cùng tốc độ $v_0 = 20\text{ m/s}$ dưới góc $\alpha' = 60^\circ$ thì bóng đạt cùng tầm xa $L$.",
                ],
                [True, True, False, True],
                r"a) Đúng: $v_{0y} = 20\sin 30^\circ = 10\text{ m/s}$. b) Đúng: $t_{\text{lên}} = \frac{v_{0y}}{g} = \frac{10}{10} = 1\text{ s}$. c) Sai: $H_{\max} = \frac{v_{0y}^2}{2g} = \frac{100}{20} = 5\text{ m}$. d) Đúng: vì $30^\circ + 60^\circ = 90^\circ$ nên $\sin 60^\circ = \sin 120^\circ$, tầm xa bằng nhau.",
            ),
            _sa(
                r"Một ca nô chạy xuôi dòng sông với vận tốc đối với nước là $12\text{ km/h}$, biết vận tốc dòng nước chảy so với bờ là $3\text{ km/h}$. Tốc độ của ca nô đối với bờ sông bằng bao nhiêu $\text{km/h}$?",
                ["15", "15,0", "15.0"],
                15.0,
                r"Khi xuôi dòng: $v_{13} = v_{12} + v_{23} = 12 + 3 = 15\text{ km/h}$.",
                unit="km/h",
            ),
            _sa(
                r"Ném ngang một viên bi từ độ cao $h_0 = 45\text{ m}$ với vận tốc ban đầu $v_0 = 12\text{ m/s}$, lấy $g = 10\text{ m/s}^2$ và bỏ qua sức cản không khí. Tính tầm ném xa $L$ của viên bi (theo đơn vị $\text{m}$).",
                ["36", "36,0", "36.0"],
                36.0,
                r"Thời gian rơi $t = \sqrt{\frac{2\cdot 45}{10}} = 3\text{ s} \Rightarrow L = v_0 t = 12 \cdot 3 = 36\text{ m}$.",
                unit="m",
            ),
        ],
    },

    {
        "id": "phys-10-kntt-3",
        "subject_id": "physics",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương II: Động lực học & Chuyển động tròn",
        "title": "Ba định luật Newton & Các lực cơ học",
        "summary": "Quán tính và khối lượng, Định luật II Newton F = ma, cặp lực – phản lực Định luật III, trọng lực, phản lực, lực căng dây, lực ma sát nghỉ – trượt và lực cản – lực nâng chất lưu.",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1004,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Sau bài học này, học sinh nắm vững và vận dụng được:
> - Phát biểu chính xác và hiểu bản chất vật lí của **Ba định luật Newton**; giải thích các hiện tượng quán tính và phân biệt cặp lực – phản lực với hai lực cân bằng.
> - Nhận diện, vẽ đúng giản đồ lực (Free-Body Diagram) gồm trọng lực $\vec{P}$, phản lực $\vec{N}$, lực căng dây $\vec{T}$, lực ma sát $\vec{F}_{\text{ms}}$ và lực cản chất lưu.
> - Vận dụng phương pháp động lực học (chiếu $\vec{F}_{\text{hl}} = m\vec{a}$ lên hệ trục $Oxy$) để giải bài toán vật trượt trên mặt ngang, mặt phẳng nghiêng và hệ hai vật nối dây.

![Sơ đồ phân tích lực trên mặt phẳng nghiêng và Ba định luật Newton](/diagrams/physics/phys-10-kntt-3.svg)

### 2. Kiến thức cốt lõi & Bản chất vật lí

> **[Định nghĩa]** **Lực** không phải là nguyên nhân *duy trì* chuyển động, mà là nguyên nhân làm **biến đổi vận tốc** (gây ra gia tốc) hoặc làm biến dạng vật. **Quán tính** là tính chất bảo toàn trạng thái đứng yên hoặc chuyển động thẳng đều của mọi vật; **khối lượng $m$** chính là đại lượng vô hướng đặc trưng cho mức quán tính của vật (vật khối lượng càng lớn càng khó thay đổi vận tốc).

#### 2.1. Ba Định luật Newton

- **Định luật I Newton (Quán tính):** Nếu một vật không chịu tác dụng của lực nào hoặc chịu tác dụng của các lực có hợp lực bằng $\vec{0}$, thì vật đang đứng yên sẽ tiếp tục đứng yên, đang chuyển động sẽ tiếp tục chuyển động thẳng đều.
- **Định luật II Newton (Cơ bản động lực học):** Gia tốc của vật cùng hướng với hợp lực tác dụng lên vật; độ lớn gia tốc tỉ lệ thuận với độ lớn hợp lực và tỉ lệ nghịch với khối lượng của vật.
- **Định luật III Newton (Tương tác):** Khi vật $A$ tác dụng lên vật $B$ một lực $\vec{F}_{AB}$, thì vật $B$ cũng tác dụng trở lại vật $A$ một lực $\vec{F}_{BA}$ cùng phương, ngược chiều, cùng độ lớn (cặp lực – phản lực).

**Định luật II Newton:**
$$\vec{a} = \frac{\vec{F}_{\text{hl}}}{m} \iff \vec{F}_{\text{hl}} = \sum \vec{F}_i = m\vec{a}$$

**Định luật III Newton:**
$$\vec{F}_{AB} = -\vec{F}_{BA}$$

#### 2.2. Các Lực Cơ học Thường gặp & Lực ma sát

**Trọng lực và Lực ma sát trượt:**
$$\vec{P} = m\vec{g} \qquad;\qquad F_{\text{mst}} = \mu_t N$$

**Vật trượt xuống mặt phẳng nghiêng góc $\alpha$ (có ma sát hệ số $\mu$):**
$$N = mg\cos\alpha \qquad;\qquad a = g(\sin\alpha - \mu\cos\alpha)$$

| Loại lực cơ học | Điểm đặt & Hướng | Công thức / Tính chất đặc trưng |
| :--- | :--- | :--- |
| **Trọng lực $\vec{P}$** | Tại trọng tâm vật; hướng thẳng đứng xuống tâm Trái Đất | $P = mg$ ($g \approx 9{,}8\text{ m/s}^2$) |
| **Phản lực pháp tuyến $\vec{N}$** | Tại bề mặt tiếp xúc; vuông góc và hướng ra khỏi mặt đỡ | Không luôn bằng $mg$! (VD: trên mặt nghiêng $N = mg\cos\alpha$) |
| **Lực căng dây $\vec{T}$** | Dọc theo sợi dây, hướng vào trong (kéo vật về phía dây) | Với dây nhẹ, ròng rọc nhẹ không ma sát: $T$ như nhau dọc dây |
| **Lực ma sát nghỉ $\vec{F}_{\text{msn}}$** | Tiếp tuyến mặt tiếp xúc, ngược chiều xu hướng trượt | $F_{\text{msn}} = F_{\text{kéo}\parallel} \le F_{\text{msn max}} = \mu_n N$ |
| **Lực ma sát trượt $\vec{F}_{\text{mst}}$** | Tiếp tuyến mặt tiếp xúc, ngược chiều vận tốc trượt | $F_{\text{mst}} = \mu_t N$; **không** phụ thuộc diện tích tiếp xúc và tốc độ |
| **Lực cản & Lực đẩy Archimedes** | Lực cản ngược chiều $\vec{v}$; lực đẩy $F_A$ hướng thẳng đứng lên | $F_A = \rho g V_{\text{chìm}}$; lực cản tăng nhanh theo tốc độ và tiết diện cản |

> **[Công thức trọng tâm]**
> - **Phân biệt Lực – Phản lực (ĐL III) với Hai lực cân bằng:** Hai lực cân bằng đặt vào **cùng một vật** nên triệt tiêu nhau; cặp lực – phản lực đặt vào **hai vật khác nhau** nên **không bao giờ** triệt tiêu nhau!
> - **Phản lực $N$ khi kéo chếch góc $\alpha$ trên sàn ngang:** Kéo chếch **lên** ($F_y$ hướng lên) thì $N = mg - F\sin\alpha$ (giảm ma sát!); đẩy chếch **xuống** thì $N = mg + F\sin\alpha$ (tăng ma sát!).
> - **Vận tốc giới hạn rơi trong chất lưu:** Khi lực cản tăng lên bằng trọng lực trừ lực đẩy ($F_c + F_A = P$), hợp lực bằng $0$ và vật rơi thẳng đều với tốc độ giới hạn không đổi (ví dụ hạt mưa, người nhảy dù).

### 3. Phân dạng bài tập & Phương pháp giải

#### Dạng 1: Phương pháp động lực học cho một vật (mặt ngang / lực kéo xiên)
- **Nhận diện:** Vật chịu lực kéo ngang hoặc chếch góc $\alpha$ trên mặt phẳng có ma sát.
- **Các bước giải:** **Bước 1:** Vẽ đầy đủ các vectơ lực $\vec{P}, \vec{N}, \vec{F}_{\text{kéo}}, \vec{F}_{\text{ms}}$ tác dụng lên vật → **Bước 2:** Chọn hệ trục $Ox$ theo chiều chuyển động, $Oy$ vuông góc mặt đỡ → **Bước 3:** Chiếu lên $Oy$ (có $a_y = 0$) để rút phản lực $N$, tính $F_{\text{ms}} = \mu N$ → **Bước 4:** Chiếu lên $Ox$ tìm $a = \frac{F_x - F_{\text{ms}}}{m}$, rồi kết hợp công thức động học tìm $v, s, t$.

#### Dạng 2: Vật chuyển động trên mặt phẳng nghiêng góc $\alpha$
- **Nhận diện:** Vật trượt xuống hoặc được kéo trượt lên dốc nghiêng góc $\alpha$.
- **Các bước giải:** **Bước 1:** Chọn $Ox$ song song mặt nghiêng (theo chiều chuyển động), $Oy$ vuông góc mặt nghiêng hướng lên → **Bước 2:** Phân tích trọng lực $\vec{P}$ thành $P_x = mg\sin\alpha$ (dọc dốc hướng xuống) và $P_y = mg\cos\alpha$ (ép vuông góc vào dốc) → **Bước 3:** Rút $N = P_y = mg\cos\alpha$, $F_{\text{ms}} = \mu mg\cos\alpha$ → **Bước 4:** Chiếu lên $Ox$ để tính gia tốc $a$.

#### Dạng 3: Hệ hai vật nối bằng dây nhẹ không dãn
- **Nhận diện:** Hai vật $m_1, m_2$ nối dây trượt trên sàn hoặc vắt qua ròng rọc cố định nhẹ.
- **Các bước giải:** **Bước 1:** Vì dây không dãn nên hai vật có cùng độ lớn gia tốc $a_1 = a_2 = a$ và cùng lực căng $T_1 = T_2 = T$ → **Bước 2:** Viết phương trình chiếu ĐL II Newton cho **từng vật** → **Bước 3:** Cộng hai phương trình để khử nội lực $T$ và tìm nhanh $a$, sau đó thay ngược lại một phương trình để tìm $T$.

> **[Ví dụ minh họa]** Một khối gỗ khối lượng $m = 5\text{ kg}$ trượt xuống một mặt phẳng nghiêng góc $\alpha = 30^\circ$ so với phương ngang. Biết hệ số ma sát trượt $\mu = 0{,}2$, lấy $g = 10\text{ m/s}^2$. Tính phản lực của mặt nghiêng và gia tốc trượt của khối gỗ.
> - **Bước 1 (Phân tích trọng lực):** $P_x = mg\sin 30^\circ = 5 \cdot 10 \cdot 0{,}5 = 25\text{ N}$; $P_y = mg\cos 30^\circ = 5 \cdot 10 \cdot \frac{\sqrt{3}}{2} = 25\sqrt{3} \approx 43{,}3\text{ N}$.
> - **Bước 2 (Phản lực và lực ma sát):** Chiếu theo $Oy$: $N = P_y = 25\sqrt{3} \approx 43{,}3\text{ N}$. Suy ra $F_{\text{ms}} = \mu N = 0{,}2 \cdot 43{,}3 \approx 8{,}66\text{ N}$.
> - **Bước 3 (Chiếu theo $Ox$ tìm gia tốc):** $P_x - F_{\text{ms}} = ma \Rightarrow a = \frac{25 - 8{,}66}{5} \approx 3{,}27\text{ m/s}^2$.

### 4. Bẫy đề thi, Mẹo giải nhanh & Ứng dụng thực tế

> **[Bẫy & Sai lầm thường gặp]**
> - **Bẫy 1 (Luôn mặc định $N = mg$):** Khi kéo vật bằng lực chếch góc $\alpha$ hoặc đặt trên mặt nghiêng, $N \ne mg$! Nếu thay $F_{\text{ms}} = \mu mg$ là sai ngay từ bước đầu.
> - **Bẫy 2 (Dùng $F_{\text{msn}} = \mu N$ cho mọi trường hợp ma sát nghỉ):** $\mu_n N$ chỉ là giá trị **cực đại** của ma sát nghỉ! Khi vật đang đứng yên trên sàn chịu lực đẩy ngang $5\text{ N}$ mà $\mu_n N = 20\text{ N}$, thì lực ma sát nghỉ thực tế chỉ bằng **$5\text{ N}$** (không phải $20\text{ N}$).
> - **Bẫy 3 (Cho rằng lực kéo lớn hơn phản lực nên vật mới chuyển động):** Theo Định luật III, lực ngựa kéo xe luôn bằng lực xe kéo lại ngựa! Xe chuyển động về phía trước là do lực ma sát nghỉ mặt đất đẩy vào móng ngựa lớn hơn lực cản trên bánh xe.

> **[Mẹo giải nhanh]**
> - **Mẹo nhớ $\sin / \cos$ trên mặt phẳng nghiêng:** Thử cho góc nghiêng $\alpha \to 0^\circ$ (mặt phẳng nằm ngang): khi đó lực kéo dọc mặt dốc phải bằng $0$ ($\sin 0^\circ = 0 \Rightarrow P_x = mg\sin\alpha$), còn phản lực bằng $mg$ ($\cos 0^\circ = 1 \Rightarrow N = mg\cos\alpha$). Không bao giờ nhầm!
> - **Công thức nhanh hệ vật nối dây trên sàn ngang không ma sát:** Kéo vật $m_1$ bằng lực $F$, lực căng dây nối sang vật $m_2$ phía sau đúng bằng phần tỉ lệ khối lượng được kéo: $T = F \cdot \frac{m_2}{m_1 + m_2}$.
> - **Ngưỡng trượt trên mặt phẳng nghiêng:** Vật chỉ tự trượt xuống dốc khi $P_x > F_{\text{ms}} \Leftrightarrow \tan\alpha > \mu$.

> **[Ứng dụng thực tế]** Dây đai an toàn và túi khí trên ô tô được thiết kế trực tiếp từ Định luật I và II Newton: khi phanh gấp, hành khách có quán tính lao về trước, túi khí kéo dài thời gian va chạm để giảm mạnh lực tác dụng lên cơ thể. Ma sát nghỉ giữa lốp xe có rãnh gai và mặt đường chính là lực đẩy giúp xe tăng tốc và bám cua an toàn; còn thiết kế thân tàu cao tốc, máy bay khí động học giúp giảm tối đa lực cản không khí.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Kéo vật trên sàn ngang có ma sát (Vật lí 10)",
                "prompt_markdown": r"Kéo một thùng hàng khối lượng $m = 20\text{ kg}$ ban đầu đứng yên trượt trên sàn ngang bằng một lực kéo không đổi nằm ngang $F = 80\text{ N}$. Biết hệ số ma sát trượt giữa thùng và sàn là $\mu = 0{,}2$, lấy $g = 10\text{ m/s}^2$. Tính gia tốc của thùng và quãng đường thùng đi được sau $4\text{ s}$.",
                "hint_markdown": r"Trên sàn ngang với lực kéo nằm ngang: $N = mg$, $F_{\text{ms}} = \mu N$, rồi chiếu $F - F_{\text{ms}} = ma$.",
                "solution_markdown": r"""**Bước 1. Áp lực và lực ma sát trượt:**
$$N = mg = 20 \cdot 10 = 200\text{ N} \Rightarrow F_{\text{ms}} = \mu N = 0{,}2 \cdot 200 = 40\text{ N}.$$

**Bước 2. Gia tốc của thùng hàng (Định luật II Newton):**
$$a = \frac{F - F_{\text{ms}}}{m} = \frac{80 - 40}{20} = 2\text{ m/s}^2.$$

**Bước 3. Quãng đường đi được sau $4\text{ s}$ ($v_0 = 0$):**
$$s = \frac{1}{2}at^2 = \frac{1}{2} \cdot 2 \cdot 4^2 = 16\text{ m}.$$""",
            },
            {
                "source_label": "Thông hiểu · Lực kéo chếch góc trên sàn có ma sát (Vật lí 10)",
                "prompt_markdown": r"Một người kéo một kiện hàng khối lượng $m = 10\text{ kg}$ trượt trên sàn ngang bằng lực kéo $F = 50\text{ N}$ hướng chếch lên trên một góc $\alpha = 37^\circ$ so với phương ngang (cho $\cos 37^\circ = 0{,}8$; $\sin 37^\circ = 0{,}6$). Biết hệ số ma sát trượt $\mu = 0{,}25$, lấy $g = 10\text{ m/s}^2$. Tính phản lực của sàn, lực ma sát trượt và gia tốc của kiện hàng.",
                "hint_markdown": r"Chiếu lên trục $Oy$ hướng lên: $N + F\sin\alpha - mg = 0 \Rightarrow N = mg - F\sin\alpha$. Sau đó chiếu lên $Ox$: $F\cos\alpha - \mu N = ma$.",
                "solution_markdown": r"""**Bước 1. Phân tích lực kéo $\vec{F}$:**
$$F_x = F\cos 37^\circ = 50 \cdot 0{,}8 = 40\text{ N} \qquad;\qquad F_y = F\sin 37^\circ = 50 \cdot 0{,}6 = 30\text{ N}.$$

**Bước 2. Chiếu lên trục $Oy$ tìm phản lực $N$ và lực ma sát:**
$$N = mg - F_y = 10 \cdot 10 - 30 = 70\text{ N}.$$
$$F_{\text{ms}} = \mu N = 0{,}25 \cdot 70 = 17{,}5\text{ N}.$$

**Bước 3. Chiếu lên trục $Ox$ tìm gia tốc $a$:**
$$a = \frac{F_x - F_{\text{ms}}}{m} = \frac{40 - 17{,}5}{10} = \frac{22{,}5}{10} = 2{,}25\text{ m/s}^2.$$""",
            },
            {
                "source_label": "Vận dụng · Hệ hai vật nối dây nhẹ trên mặt ngang (Vật lí 10)",
                "prompt_markdown": r"Hai khối hàng $m_1 = 3\text{ kg}$ và $m_2 = 2\text{ kg}$ đặt trên mặt sàn ngang nhẵn (bỏ qua ma sát) được nối với nhau bằng một sợi dây nhẹ không dãn. Tác dụng lực kéo nằm ngang $F = 20\text{ N}$ vào vật $m_1$ để kéo cả hệ chuyển động. Tính gia tốc của hệ và lực căng dây nối giữa hai vật.",
                "hint_markdown": r"Viết phương trình Định luật II Newton cho từng vật ($F - T = m_1 a$ và $T = m_2 a$), rồi cộng vế theo vế để tìm $a$ và $T$.",
                "solution_markdown": r"""**Bước 1. Chọn chiều dương cùng chiều lực kéo $\vec{F}$ và viết phương trình cho từng vật:**
- Với vật $m_1$: $F - T = m_1 a$.
- Với vật $m_2$: $T = m_2 a$.

**Bước 2. Cộng hai phương trình để tìm gia tốc chung:**
$$F = (m_1 + m_2)a \Rightarrow a = \frac{F}{m_1 + m_2} = \frac{20}{3 + 2} = 4\text{ m/s}^2.$$

**Bước 3. Tìm lực căng dây nối $T$:**
$$T = m_2 a = 2 \cdot 4 = 8\text{ N}.$$""",
            },
        ],
        "quiz": [
            _mc(
                r"Cặp lực và phản lực trong Định luật III Newton có đặc điểm nào sau đây?",
                [
                    r"Cân bằng nhau vì đặt vào cùng một vật",
                    r"Xuất hiện cùng lúc, cùng giá, ngược chiều, cùng độ lớn và đặt vào hai vật khác nhau",
                    r"Lực tác dụng luôn lớn hơn phản lực khi vật chuyển động có gia tốc",
                    r"Chỉ xuất hiện khi hai vật tiếp xúc và trượt lên nhau",
                ],
                1,
                r"Lực và phản lực luôn xuất hiện và mất đi đồng thời, cùng phương, ngược chiều, cùng độ lớn và đặt vào hai vật tương tác khác nhau nên không triệt tiêu nhau.",
            ),
            _mc(
                r"Khối lượng của một vật là đại lượng đặc trưng trực tiếp cho tính chất nào của vật?",
                [
                    r"Thể tích hình học của vật",
                    r"Mức quán tính của vật",
                    r"Vận tốc chuyển động của vật",
                    r"Độ nhám bề mặt của vật",
                ],
                1,
                r"Khối lượng là thước đo mức quán tính: vật có khối lượng càng lớn thì mức quán tính càng lớn (càng khó thay đổi vận tốc).",
            ),
            _mc(
                r"Một thùng gỗ đặt yên trên mặt sàn ngang. Người ta đẩy ngang thùng với lực $F = 12\text{ N}$ nhưng thùng vẫn đứng yên. Biết lực ma sát nghỉ cực đại là $25\text{ N}$. Độ lớn lực ma sát nghỉ lúc này bằng:",
                [r"$0\text{ N}$", r"$12\text{ N}$", r"$13\text{ N}$", r"$25\text{ N}$"],
                1,
                r"Khi vật đứng yên, lực ma sát nghỉ luôn cân bằng với thành phần ngoại lực song song mặt tiếp xúc: $F_{\text{msn}} = F = 12\text{ N}$.",
            ),
            _mc(
                r"Kéo một vật khối lượng $m$ trượt đều trên sàn ngang bằng lực $F$ chếch lên góc $\alpha$ so với phương ngang. So với khi kéo ngang, lực ma sát trượt trong trường hợp kéo chếch lên sẽ:",
                [
                    r"Nhỏ hơn vì áp lực $N = mg - F\sin\alpha$ giảm xuống",
                    r"Lớn hơn vì lực kéo có thêm thành phần thẳng đứng",
                    r"Không đổi vì $F_{\text{ms}}$ luôn bằng $\mu mg$",
                    r"Bằng $0$ vì vật bị nhấc lên khỏi sàn",
                ],
                0,
                r"Thành phần thẳng đứng hướng lên $F\sin\alpha$ làm giảm phản lực $N = mg - F\sin\alpha$, kéo theo lực ma sát trượt $F_{\text{ms}} = \mu N$ giảm.",
            ),
            _tf(
                r"Một vật khối lượng $m = 2\text{ kg}$ đặt trên mặt phẳng nghiêng nhẵn (bỏ qua ma sát) hợp với phương ngang góc $\alpha = 30^\circ$, lấy $g = 10\text{ m/s}^2$. Thả nhẹ cho vật trượt xuống dốc. Xét các nhận định sau:",
                [
                    r"Trọng lực tác dụng lên vật có độ lớn $P = 20\text{ N}$.",
                    r"Phản lực vuông góc của mặt phẳng nghiêng lên vật là $N = 20\text{ N}$.",
                    r"Thành phần trọng lực kéo vật trượt dọc xuống mặt nghiêng có độ lớn $P_x = 10\text{ N}$.",
                    r"Gia tốc trượt của vật xuống dốc là $a = 5\text{ m/s}^2$ và không phụ thuộc vào khối lượng $m$.",
                ],
                [True, False, True, True],
                r"a) Đúng: $P = mg = 20\text{ N}$. b) Sai: $N = mg\cos 30^\circ = 10\sqrt{3} \approx 17{,}3\text{ N} \ne 20\text{ N}$. c) Đúng: $P_x = mg\sin 30^\circ = 10\text{ N}$. d) Đúng: $a = g\sin 30^\circ = 5\text{ m/s}^2$, độc lập với $m$.",
            ),
            _sa(
                r"Một hợp lực không đổi có độ lớn $F = 18\text{ N}$ tác dụng vào một vật khối lượng $m = 4\text{ kg}$ đang đứng yên trên mặt phẳng ngang nhẵn. Độ lớn gia tốc của vật bằng bao nhiêu $\text{m/s}^2$?",
                ["4,5", "4.5"],
                4.5,
                r"Theo Định luật II Newton: $a = \frac{F}{m} = \frac{18}{4} = 4{,}5\text{ m/s}^2$.",
                unit="m/s²",
            ),
            _sa(
                r"Một khối sắt có khối lượng $m = 5\text{ kg}$ trượt trên mặt sàn nằm ngang với hệ số ma sát trượt $\mu = 0{,}3$, lấy $g = 10\text{ m/s}^2$. Tính độ lớn lực ma sát trượt tác dụng lên khối sắt (theo đơn vị $\text{N}$).",
                ["15", "15,0", "15.0"],
                15.0,
                r"Trên sàn ngang không có ngoại lực phương đứng: $N = mg = 50\text{ N} \Rightarrow F_{\text{mst}} = \mu N = 0{,}3 \cdot 50 = 15\text{ N}$.",
                unit="N",
            ),
        ],
    },

    {
        "id": "phys-10-cd-2",
        "subject_id": "physics",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương II: Động lực học & Chuyển động tròn",
        "title": "Tổng hợp, phân tích lực & Quy tắc Moment lực",
        "summary": "Quy tắc hình bình hành tổng hợp lực đồng quy, tổng hợp hai lực song song cùng chiều, phân tích lực theo hai phương vuông góc, moment lực M = F·d, ngẫu lực và điều kiện cân bằng tổng quát của vật rắn.",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1005,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Sau bài học này, học sinh nắm vững và vận dụng được:
> - Tổng hợp được hai lực đồng quy theo quy tắc hình bình hành, hai lực song song cùng chiều và phân tích một lực thành hai lực thành phần theo hai phương vuông góc.
> - Phát biểu đúng định nghĩa **moment lực** ($M = F \cdot d$), xác định chuẩn xác **cánh tay đòn $d$** và nêu được tác dụng làm quay của **ngẫu lực**.
> - Vận dụng đồng thời hai điều kiện cân bằng của vật rắn ($\sum \vec{F} = \vec{0}$ và $\sum M_{\text{cùng}} = \sum M_{\text{ngược}}$) để giải bài toán đòn bẩy, cần cẩu và thanh tựa tường.

![Sơ đồ quy tắc hình bình hành tổng hợp lực, cân bằng vật rắn và cánh tay đòn Moment lực](/diagrams/physics/phys-10-cd-2.svg)

### 2. Kiến thức cốt lõi & Bản chất vật lí

> **[Định nghĩa]** **Tổng hợp lực** là thay thế nhiều lực tác dụng đồng thời vào cùng một vật bằng một lực duy nhất (hợp lực) có tác dụng y hệt các lực ấy. **Moment lực** đối với một trục quay là đại lượng đặc trưng cho tác dụng làm quay của lực quanh trục ấy, đo bằng tích của độ lớn lực $F$ với **cánh tay đòn $d$** (khoảng cách **vuông góc** từ trục quay đến giá của lực).

#### 2.1. Tổng hợp hai lực đồng quy & Hai lực song song cùng chiều

**Độ lớn hợp lực của hai lực đồng quy hợp nhau góc $\alpha$:**
$$F = \sqrt{F_1^2 + F_2^2 + 2F_1 F_2 \cos\alpha}$$

**Bất đẳng thức tam giác giới hạn độ lớn hợp lực:**
$$\lvert F_1 - F_2 \rvert \le F \le F_1 + F_2$$

**Hợp lực của hai lực song song cùng chiều (quy tắc chia trong):**
$$F = F_1 + F_2 \qquad;\qquad \frac{F_1}{F_2} = \frac{d_2}{d_1}$$

#### 2.2. Moment lực, Ngẫu lực & Điều kiện Cân bằng Tổng quát của Vật rắn

**Moment lực và Moment của ngẫu lực:**
$$M = F \cdot d \qquad;\qquad M_{\text{ngẫu lực}} = F \cdot d_{\text{giữa 2 giá}}$$

**Điều kiện cân bằng tổng quát của một vật rắn:**
$$\sum \vec{F}_i = \vec{0} \qquad\text{và}\qquad \sum M_{\text{cùng chiều KĐH}} = \sum M_{\text{ngược chiều KĐH}}$$

| Trường hợp đặc biệt / Khái niệm | Điều kiện hình học | Công thức & Tính chất cốt lõi |
| :--- | :--- | :--- |
| Hai lực cùng phương, cùng chiều | $\alpha = 0^\circ$ | $F = F_1 + F_2$ (cực đại) |
| Hai lực cùng phương, ngược chiều | $\alpha = 180^\circ$ | $F = \lvert F_1 - F_2 \rvert$ (cực tiểu, hướng theo lực lớn hơn) |
| Hai lực vuông góc nhau | $\alpha = 90^\circ$ | $F = \sqrt{F_1^2 + F_2^2}$; $\tan\theta = F_2 / F_1$ |
| Hai lực cùng độ lớn $F_1 = F_2$ | Góc $\alpha$ bất kì | $F = 2F_1\cos\frac{\alpha}{2}$ (giá hợp lực là đường phân giác góc $\alpha$) |
| Ngẫu lực (hệ $2$ lực song song, ngược chiều, cùng độ lớn) | Khoảng cách hai giá là $d$ | Hợp lực bằng $\vec{0}$ (không gây tịnh tiến), chỉ làm vật quay với $M = F\cdot d$ không phụ thuộc vị trí trục quay! |
| Quy tắc Moment lực | Vật có trục quay cố định $O$ | Tổng moment làm quay cùng chiều KĐH bằng tổng moment làm quay ngược chiều KĐH |

> **[Công thức trọng tâm]**
> - **Đơn vị chuẩn SI của Moment lực:** $\text{N}\cdot\text{m}$ (nhớ đổi cánh tay đòn từ $\text{cm} \to \text{m}$ trước khi nhân!).
> - **Cánh tay đòn khi lực nghiêng góc $\theta$ so với thanh dài $l$:** $d = l\sin\theta$, do đó $M = F \cdot l \sin\theta$. Nếu giá của lực **đi qua trục quay $O$** thì $d = 0 \Rightarrow M = 0$ (lực không có tác dụng làm quay!).
> - **Hai lực song song cùng chiều chia trong:** Điểm đặt hợp lực luôn nằm **trong** khoảng giữa hai giá và **gần lực có độ lớn lớn hơn** ($F_1 d_1 = F_2 d_2$).

### 3. Phân dạng bài tập & Phương pháp giải

#### Dạng 1: Tổng hợp lực đồng quy và cân bằng chất điểm (dây treo đèn, vật trên dốc)
- **Nhận diện:** Vật đứng yên dưới tác dụng của $3$ lực đồng quy $\vec{F}_1 + \vec{F}_2 + \vec{F}_3 = \vec{0}$.
- **Các bước giải:** **Bước 1:** Vẽ giản đồ lực đồng quy tại vật → **Bước 2:** Chọn hệ trục $Oxy$ sao cho nhiều lực nằm trên trục nhất → **Bước 3:** Chiếu điều kiện cân bằng thành hệ $\sum F_x = 0$ và $\sum F_y = 0$ để giải ra lực căng $T$ hoặc phản lực $N$.

#### Dạng 2: Bài toán Quy tắc Moment lực cho thanh cứng, đòn bẩy, cầu thang
- **Nhận diện:** Thanh đồng chất (hoặc không đồng chất) tựa lên điểm tựa, bản lề hoặc treo bởi hai dây.
- **Các bước giải:** **Bước 1:** Xác định trọng tâm $G$ của thanh (với thanh đồng chất tiết diện đều, $G$ là trung điểm) và vẽ đủ mọi lực tác dụng lên thanh → **Bước 2:** Chọn trục quay $O$ đi qua điểm có **ẩn lực không cần tìm** (như bản lề hoặc một trong hai gối tựa) để loại ngay lực đó khỏi phương trình moment → **Bước 3:** Hạ đường vuông góc từ $O$ xuống giá từng lực để tính đúng cánh tay đòn $d_i$, rồi viết $\sum M_{\text{cùng}} = \sum M_{\text{ngược}}$ → **Bước 4:** Kết hợp $\sum \vec{F} = \vec{0}$ nếu đề hỏi thêm phản lực tại trục quay.

#### Dạng 3: Tổng hợp hai lực song song cùng chiều (đòn gánh, dầm cầu)
- **Nhận diện:** Một người gánh hai thúng hàng $P_1, P_2$ ở hai đầu đòn gánh nhẹ dài $l$, tìm vị trí đặt vai $O$ và lực đè lên vai.
- **Các bước giải:** **Bước 1:** Lực đè lên vai $P = P_1 + P_2$ → **Bước 2:** Dùng hệ $d_1 + d_2 = l$ và $\frac{d_1}{d_2} = \frac{P_2}{P_1}$ để tìm ngay vị trí đặt vai $d_1 = l \cdot \frac{P_2}{P_1 + P_2}$.

> **[Ví dụ minh họa]** Một thanh gỗ đồng chất, tiết diện đều dài $l = 4\text{ m}$, có trọng lượng $P = 120\text{ N}$ đặt nằm ngang trên một điểm tựa $O$ cách đầu trái $A$ một đoạn $OA = 1\text{ m}$. Cần tác dụng vào đầu $A$ một lực thẳng đứng hướng xuống có độ lớn bao nhiêu để thanh cân bằng nằm ngang, và khi đó phản lực tại điểm tựa $O$ bằng bao nhiêu?
> - **Bước 1 (Xác định cánh tay đòn đối với trục quay $O$):** Thanh đồng chất nên trọng tâm $G$ ở trung điểm ($AG = 2\text{ m}$), nằm bên phải $O$ một đoạn $d_P = OG = 2 - 1 = 1\text{ m}$. Lực $\vec{F}$ tại $A$ nằm bên trái $O$ có cánh tay đòn $d_F = OA = 1\text{ m}$.
> - **Bước 2 (Áp dụng Quy tắc Moment tại $O$):** $\vec{F}$ kéo thanh quay ngược chiều KĐH, $\vec{P}$ kéo thanh quay cùng chiều KĐH: $F \cdot d_F = P \cdot d_P \Rightarrow F \cdot 1 = 120 \cdot 1 \Rightarrow F = 120\text{ N}$.
> - **Bước 3 (Cân bằng lực theo phương thẳng đứng):** $N = F + P = 120 + 120 = 240\text{ N}$.

### 4. Bẫy đề thi, Mẹo giải nhanh & Ứng dụng thực tế

> **[Bẫy & Sai lầm thường gặp]**
> - **Bẫy 1 (Nhầm cánh tay đòn $d$ với độ dài đoạn thanh $OA$):** Nếu lực $\vec{F}$ không vuông góc với thanh mà hợp với thanh góc $\theta$, cánh tay đòn là $d = OA\sin\theta$, KHÔNG phải $OA$!
> - **Bẫy 2 (Quên trọng lượng của chính thanh cứng):** Khi đề ghi *"thanh đồng chất nặng $m$"* mà quên vẽ $\vec{P}$ tại trung điểm $G$ là sai toàn bộ bài; chỉ khi đề ghi rõ *"thanh nhẹ"* mới bỏ qua $\vec{P}$.
> - **Bẫy 3 (Quên kiểm tra bất đẳng thức hợp lực):** Hai lực $3\text{ N}$ và $5\text{ N}$ KHÔNG thể tổng hợp ra $1\text{ N}$ hay $9\text{ N}$ vì hợp lực phải thỏa $2\text{ N} \le F \le 8\text{ N}$.

> **[Mẹo giải nhanh]**
> - **Kĩ thuật chọn trục quay "tàng hình":** Đối với vật rắn cân bằng không có trục quay cố định (ví dụ thanh tựa lên hai gối đỡ $A, B$), ta có quyền chọn trục quay tại **bất kì điểm nào**! Chọn ngay trục tại $A$ sẽ triệt tiêu $N_A$ để giải một dòng ra $N_B$, rồi lấy $N_A = P_{\text{tổng}} - N_B$.
> - **Ba góc vàng tổng hợp hai lực bằng nhau ($F_1 = F_2 = F_0$):** Góc $60^\circ \Rightarrow F = F_0\sqrt{3}$; góc $90^\circ \Rightarrow F = F_0\sqrt{2}$; góc $120^\circ \Rightarrow F = F_0$!
> - **Căng dây ngang tuyệt đối là bất khả thi:** Khi treo vật nặng $P$ ở giữa sợi dây căng ngang hai đầu, $T = \frac{P}{2\sin\alpha}$; khi $\alpha \to 0^\circ$ thì $T \to \infty$, dây sẽ đứt trước khi thẳng tắp!

> **[Ứng dụng thực tế]** Tay nắm cửa luôn lắp ở mép xa bản lề nhất để tăng cánh tay đòn $d$ giúp mở cửa tốn ít lực nhất; thợ cơ khí lồng thêm ống thép nối dài cờ-lê khi vặn bu-lông rỉ sét để khuếch đại moment $M = F \cdot d$; vô-lăng ô tô và tay vặn vòi nước dùng **ngẫu lực** để chỉ tạo chuyển động quay êm ái mà không làm cong trục lái.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Tổng hợp hai lực đồng quy (Vật lí 10)",
                "prompt_markdown": r"Cho hai lực đồng quy có độ lớn $F_1 = 6\text{ N}$ và $F_2 = 8\text{ N}$. Hãy xác định: (a) Độ lớn hợp lực khi góc giữa hai lực là $\alpha = 90^\circ$; (b) Độ lớn hợp lực khi $\alpha = 60^\circ$; (c) Khoảng giá trị độ lớn có thể có của hợp lực khi $\alpha$ thay đổi tùy ý.",
                "hint_markdown": r"Áp dụng công thức $F = \sqrt{F_1^2 + F_2^2 + 2F_1 F_2 \cos\alpha}$ và bất đẳng thức $\lvert F_1 - F_2 \rvert \le F \le F_1 + F_2$.",
                "solution_markdown": r"""**a) Khi $\alpha = 90^\circ$ ($\cos 90^\circ = 0$):**
$$F = \sqrt{F_1^2 + F_2^2} = \sqrt{6^2 + 8^2} = \sqrt{100} = 10\text{ N}.$$

**b) Khi $\alpha = 60^\circ$ ($\cos 60^\circ = 0{,}5$):**
$$F = \sqrt{6^2 + 8^2 + 2 \cdot 6 \cdot 8 \cdot 0{,}5} = \sqrt{36 + 64 + 48} = \sqrt{148} \approx 12{,}17\text{ N}.$$

**c) Khoảng giá trị của hợp lực:**
$$\lvert 6 - 8 \rvert \le F \le 6 + 8 \iff 2\text{ N} \le F \le 14\text{ N}.$$""",
            },
            {
                "source_label": "Thông hiểu · Cân bằng thanh chắn đường theo Quy tắc Moment (Vật lí 10)",
                "prompt_markdown": r"Một thanh chắn đường $AB$ dài $l = 8\text{ m}$ có trọng lượng $P = 200\text{ N}$ và trọng tâm $G$ cách đầu trái $A$ một đoạn $AG = 2\text{ m}$. Thanh có thể quay quanh trục nằm ngang $O$ đặt cách đầu $A$ một đoạn $OA = 3\text{ m}$. Để giữ thanh nằm ngang cân bằng, cần tác dụng vào đầu phải $B$ một lực thẳng đứng hướng xuống $\vec{F}$ có độ lớn bao nhiêu? Tính lực nén của thanh lên trục quay $O$ lúc đó.",
                "hint_markdown": r"Xác định cánh tay đòn $d_P = OG = OA - AG = 1\text{ m}$ và $d_F = OB = l - OA = 5\text{ m}$. Lập phương trình $F \cdot d_F = P \cdot d_P$.",
                "solution_markdown": r"""**Bước 1. Xác định các cánh tay đòn đối với trục quay $O$:**
- Trọng tâm $G$ ở bên trái trục $O$: $d_P = OG = 3 - 2 = 1\text{ m}$ ($\vec{P}$ làm thanh quay ngược chiều KĐH).
- Đầu phải $B$ ở bên phải trục $O$: $d_F = OB = 8 - 3 = 5\text{ m}$ ($\vec{F}$ hướng xuống làm thanh quay cùng chiều KĐH).

**Bước 2. Áp dụng Quy tắc Moment lực:**
$$F \cdot d_F = P \cdot d_P \Rightarrow F \cdot 5 = 200 \cdot 1 \Rightarrow F = 40\text{ N}.$$

**Bước 3. Áp lực lên trục quay $O$:**
Vì cả $\vec{P}$ và $\vec{F}$ đều hướng thẳng đứng xuống dưới nên lực nén tổng cộng lên trục quay là:
$$N = P + F = 200 + 40 = 240\text{ N}.$$""",
            },
            {
                "source_label": "Vận dụng · Cân bằng vật treo bởi hai dây đối xứng (Vật lí 10)",
                "prompt_markdown": r"Một đèn tín hiệu giao thông có trọng lượng $P = 60\text{ N}$ được treo cố định ở chính giữa hai đoạn dây cáp nhẹ đối xứng, mỗi nhánh dây hợp với phương ngang một góc $\alpha = 30^\circ$. Tính lực căng $T$ của mỗi nhánh dây. Nếu người ta kéo căng dây hơn để góc giảm xuống còn $\alpha' = 15^\circ$ (cho $\sin 15^\circ \approx 0{,}259$), lực căng dây lúc này thay đổi thành bao nhiêu?",
                "hint_markdown": r"Do đối xứng nên $T_1 = T_2 = T$. Chiếu điều kiện cân bằng $\vec{T}_1 + \vec{T}_2 + \vec{P} = \vec{0}$ lên phương thẳng đứng: $2T\sin\alpha = P$.",
                "solution_markdown": r"""**Bước 1. Chiếu điều kiện cân bằng lên phương thẳng đứng:**
Tại điểm treo đèn có $3$ lực đồng quy: $\vec{P}, \vec{T}_1, \vec{T}_2$. Do đối xứng nên $T_1 = T_2 = T$:
$$T_1\sin\alpha + T_2\sin\alpha = P \iff 2T\sin\alpha = P \Rightarrow T = \frac{P}{2\sin\alpha}.$$

**Bước 2. Khi $\alpha = 30^\circ$:**
$$T = \frac{60}{2\sin 30^\circ} = \frac{60}{2 \cdot 0{,}5} = 60\text{ N}.$$

**Bước 3. Khi $\alpha' = 15^\circ$:**
$$T' = \frac{60}{2\sin 15^\circ} \approx \frac{60}{2 \cdot 0{,}259} \approx 115{,}8\text{ N}.$$
Nhận xét: Dây treo càng kéo gần phương ngang (góc $\alpha$ càng nhỏ) thì lực căng dây tăng lên rất mạnh.""",
            },
        ],
        "quiz": [
            _mc(
                r"Đơn vị chuẩn của moment lực $M = F \cdot d$ trong hệ đo lường quốc tế SI là:",
                [r"$\text{N/m}$", r"$\text{N}\cdot\text{m}$", r"$\text{kg}\cdot\text{m/s}$", r"$\text{N}\cdot\text{s}$"],
                1,
                r"Moment lực $M = F \cdot d$ có đơn vị là tích của đơn vị lực ($\text{N}$) và cánh tay đòn ($\text{m}$), tức $\text{N}\cdot\text{m}$.",
            ),
            _mc(
                r"Cặp lực có độ lớn $F_1 = 5\text{ N}$ và $F_2 = 12\text{ N}$ tác dụng đồng quy tại một điểm. Độ lớn hợp lực **không thể** nhận giá trị nào sau đây?",
                [r"$7\text{ N}$", r"$13\text{ N}$", r"$17\text{ N}$", r"$18\text{ N}$"],
                3,
                r"Hợp lực phải thỏa mãn $\lvert 5 - 12 \rvert \le F \le 5 + 12 \iff 7\text{ N} \le F \le 17\text{ N}$, nên không thể bằng $18\text{ N}$.",
            ),
            _mc(
                r"Cánh tay đòn của một lực $\vec{F}$ đối với trục quay $O$ là:",
                [
                    r"Khoảng cách từ trục quay $O$ đến điểm đặt của lực",
                    r"Khoảng cách vuông góc từ trục quay $O$ đến giá của lực",
                    r"Chiều dài toàn bộ vật rắn chịu lực",
                    r"Khoảng cách từ trọng tâm vật đến điểm đặt của lực",
                ],
                1,
                r"Theo định nghĩa, cánh tay đòn $d$ là khoảng cách từ trục quay đến giá của lực (đoạn hạ vuông góc từ $O$ xuống đường thẳng chứa vectơ lực).",
            ),
            _mc(
                r"Hai lực song song ngược chiều, cùng độ lớn $F = 10\text{ N}$, có hai giá cách nhau $d = 0{,}3\text{ m}$ tạo thành một ngẫu lực tác dụng lên vật rắn. Phát biểu nào đúng?",
                [
                    r"Ngẫu lực làm vật vừa tịnh tiến vừa quay với hợp lực $20\text{ N}$",
                    r"Ngẫu lực có hợp lực bằng $0$ và chỉ gây tác dụng quay với moment $M = 3\text{ N}\cdot\text{m}$",
                    r"Moment ngẫu lực phụ thuộc vào vị trí đặt trục quay trên vật",
                    r"Moment ngẫu lực bằng $0$ vì hai lực ngược chiều triệt tiêu nhau",
                ],
                1,
                r"Ngẫu lực có hợp lực $\vec{F}_1 + \vec{F}_2 = \vec{0}$ nhưng không cùng giá nên chỉ gây tác dụng quay với $M = F \cdot d = 10 \cdot 0{,}3 = 3\text{ N}\cdot\text{m}$ độc lập vị trí trục quay.",
            ),
            _tf(
                r"Hai lực song song cùng chiều $\vec{F}_1, \vec{F}_2$ tác dụng vào hai đầu $A, B$ của một thanh nhẹ dài $AB = 1{,}2\text{ m}$ với $F_1 = 40\text{ N}$ và $F_2 = 80\text{ N}$. Xét các nhận định sau:",
                [
                    r"Hợp lực $\vec{F}$ có độ lớn bằng $120\text{ N}$ và cùng chiều với hai lực thành phần.",
                    r"Điểm đặt $O$ của hợp lực nằm trên đoạn $AB$ và gần đầu $A$ hơn đầu $B$.",
                    r"Khoảng cách từ điểm đặt hợp lực $O$ đến đầu $A$ là $OA = 0{,}8\text{ m}$.",
                    r"Nếu đặt một điểm tựa đúng tại $O$, thanh sẽ nằm cân bằng ngang.",
                ],
                [True, False, True, True],
                r"a) Đúng: $F = F_1 + F_2 = 120\text{ N}$. b) Sai: hợp lực luôn gần lực lớn hơn ($F_2 = 80\text{ N}$ ở đầu $B$). c) Đúng: $\frac{OA}{OB} = \frac{F_2}{F_1} = 2$ và $OA + OB = 1{,}2 \Rightarrow OA = 0{,}8\text{ m}$, $OB = 0{,}4\text{ m}$. d) Đúng: moment hai đầu quanh $O$ bằng nhau ($40\cdot 0{,}8 = 80\cdot 0{,}4 = 32\text{ N}\cdot\text{m}$).",
            ),
            _sa(
                r"Hai lực đồng quy có độ lớn $F_1 = 9\text{ N}$ và $F_2 = 12\text{ N}$ hợp với nhau một góc $90^\circ$. Tính độ lớn của hợp lực (theo đơn vị $\text{N}$).",
                ["15", "15,0", "15.0"],
                15.0,
                r"Vì hai lực vuông góc nhau nên $F = \sqrt{9^2 + 12^2} = \sqrt{225} = 15\text{ N}$.",
                unit="N",
            ),
            _sa(
                r"Một thợ cơ khí tác dụng lực $F = 25\text{ N}$ theo phương vuông góc với tay cầm của chiếc cờ-lê tại vị trí cách tâm bu-lông một đoạn $d = 20\text{ cm}$. Tính độ lớn moment lực tác dụng lên bu-lông (theo đơn vị $\text{N}\cdot\text{m}$).",
                ["5", "5,0", "5.0"],
                5.0,
                r"Đổi $d = 20\text{ cm} = 0{,}2\text{ m}$. Moment lực $M = F \cdot d = 25 \cdot 0{,}2 = 5\text{ N}\cdot\text{m}$.",
                unit="N·m",
            ),
        ],
    },

    {
        "id": "phys-10-ctst-4",
        "subject_id": "physics",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương II: Động lực học & Chuyển động tròn",
        "title": "Chuyển động tròn đều & Lực hướng tâm",
        "summary": "Độ dịch chuyển góc (rad), tốc độ góc ω, chu kì T, tần số f, tốc độ dài v = ωR, gia tốc hướng tâm a_ht = v²/R và bản chất lực hướng tâm F_ht trong xe qua cua, cầu vồng và quỹ đạo vệ tinh.",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1006,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Sau bài học này, học sinh nắm vững và vận dụng được:
> - Định nghĩa chính xác đơn vị **radian ($\text{rad}$)**, tốc độ góc $\omega$, chu kì $T$, tần số $f$ và thiết lập mối liên hệ $v = \omega R$ trong chuyển động tròn đều.
> - Hiểu tại sao chuyển động tròn **đều** vẫn có gia tốc (do **hướng** của vectơ vận tốc luôn thay đổi), và xác định đúng hướng – độ lớn của gia tốc hướng tâm $\vec{a}_{\text{ht}}$.
> - Nhận diện bản chất **lực hướng tâm** (là hợp lực hoặc thành phần lực hướng vào tâm, không phải loại lực cơ học mới) để giải bài toán xe chạy qua cầu vồng, đường cua phẳng/nghiêng và vệ tinh nhân tạo.

![Sơ đồ chuyển động tròn đều với vectơ vận tốc tiếp tuyến, gia tốc hướng tâm và lực hướng tâm](/diagrams/physics/phys-10-ctst-4.svg)

### 2. Kiến thức cốt lõi & Bản chất vật lí

> **[Định nghĩa]** **Chuyển động tròn đều** là chuyển động theo quỹ đạo tròn có tốc độ dài $v$ không đổi (tốc độ góc $\omega$ không đổi). Tuy độ lớn $v$ không đổi, nhưng vectơ vận tốc $\vec{v}$ luôn tiếp tuyến với quỹ đạo nên **hướng liên tục xoay vào phía trong tâm** — sự đổi hướng liên tục đó sinh ra **gia tốc hướng tâm** $\vec{a}_{\text{ht}}$ luôn vuông góc với $\vec{v}$ và hướng thẳng vào tâm quỹ đạo.

#### 2.1. Động học Chuyển động Tròn đều

- **Đơn vị radian ($\text{rad}$):** Một góc ở tâm bằng $1\text{ rad}$ khi độ dài cung tròn chắn góc đúng bằng bán kính $R$ ($\Delta\theta = \frac{\Delta s}{R}$). Cả vòng tròn $360^\circ = 2\pi\text{ rad}$, do đó $180^\circ = \pi\text{ rad}$ và $1\text{ rad} \approx 57{,}3^\circ$.
- **Chu kì $T$ ($\text{s}$):** Thời gian vật quay hết $1$ vòng. **Tần số $f$ ($\text{Hz}$ hay vòng/s):** Số vòng vật quay được trong $1\text{ s}$ ($f = \frac{1}{T}$).

**Tốc độ góc và Mối liên hệ giữa tốc độ dài với tốc độ góc:**
$$\omega = \frac{\Delta\theta}{\Delta t} = \frac{2\pi}{T} = 2\pi f \qquad;\qquad v = \omega R = \frac{2\pi R}{T}$$

**Gia tốc hướng tâm:**
$$a_{\text{ht}} = \frac{v^2}{R} = \omega^2 R$$

#### 2.2. Động lực học Chuyển động Tròn đều — Lực hướng tâm

**Lực hướng tâm (hợp lực gây ra gia tốc hướng tâm):**
$$F_{\text{ht}} = m a_{\text{ht}} = \frac{mv^2}{R} = m\omega^2 R$$

| Tình huống thực tế | Lực nào đóng vai trò Lực hướng tâm? | Biểu thức động lực học đặc trưng |
| :--- | :--- | :--- |
| Vệ tinh quay quanh Trái Đất / Hành tinh quay quanh Mặt Trời | **Lực hấp dẫn** của thiên thể trung tâm | $F_{\text{hd}} = \frac{mv^2}{R}$ |
| Ô tô vào khúc cua trên **đường phẳng ngang** | **Lực ma sát nghỉ** giữa lốp xe và mặt đường | $F_{\text{msn}} = \frac{mv^2}{R} \le \mu_n mg \Rightarrow v_{\max} = \sqrt{\mu_n g R}$ |
| Ô tô chạy qua **đỉnh cầu vồng lên** (bán kính cong $R$) | Hiệu **Trọng lực trừ Phản lực** ($\vec{P} + \vec{N}$) | $P - N = \frac{mv^2}{R} \Rightarrow N = mg - \frac{mv^2}{R}$ |
| Ô tô chạy qua **đáy cầu võng xuống** | Hiệu **Phản lực trừ Trọng lực** | $N - P = \frac{mv^2}{R} \Rightarrow N = mg + \frac{mv^2}{R}$ |
| Vật buộc dây quay tròn trong mặt phẳng ngang (con lắc nón) | Thành phần ngang của **lực căng dây** $T\sin\alpha$ | $T\sin\alpha = m\omega^2 R$ và $T\cos\alpha = mg$ |
| Đường đua / đường sắt **nghiêng góc $\alpha$** vào tâm cua | Thành phần ngang của **phản lực $N\sin\alpha$** | $\tan\alpha = \frac{v^2}{gR}$ (xe không cần ma sát vẫn ôm cua!) |

> **[Công thức trọng tâm]**
> - **Mọi điểm trên cùng một vật rắn quay đều quanh trục cố định** (như cánh quạt, đĩa CD, kim đồng hồ) có **cùng tốc độ góc $\omega$, cùng chu kì $T$, cùng tần số $f$**, còn tốc độ dài $v = \omega r$ và gia tốc hướng tâm $a_{\text{ht}} = \omega^2 r$ **tỉ lệ thuận với khoảng cách $r$ tới trục quay**.
> - **Đổi đơn vị tốc độ quay công nghiệp (vòng/phút — rpm):** $f\text{ (Hz)} = \frac{n\text{ (vòng/phút)}}{60} \Rightarrow \omega = \frac{2\pi n}{60}\text{ rad/s}$.
> - **Độ lớn hợp lực trên đỉnh cầu vồng:** Khi $v \ge \sqrt{gR}$, phản lực $N \to 0$, xe bị **tách khỏi mặt cầu** (hiện tượng bay xe khi phóng quá nhanh qua cầu dốc!).

### 3. Phân dạng bài tập & Phương pháp giải

#### Dạng 1: Tính các đại lượng động học chuyển động tròn đều ($\omega, T, f, v, a_{\text{ht}}$)
- **Nhận diện:** Cho kim đồng hồ, cánh quạt, bánh xe quay $N$ vòng trong thời gian $\Delta t$, tìm $v$ và $a_{\text{ht}}$.
- **Các bước giải:** **Bước 1:** Tính $f = \frac{N}{\Delta t}$ (hoặc $T = \frac{\Delta t}{N}$), nhớ đổi phút/giờ sang giây và $\text{cm}/\text{km}$ sang $\text{m}$ → **Bước 2:** Tính $\omega = 2\pi f = \frac{2\pi}{T}$ → **Bước 3:** Áp dụng $v = \omega R$ và $a_{\text{ht}} = \omega^2 R = \frac{v^2}{R}$.

#### Dạng 2: Bài toán lực hướng tâm khi xe vào cua phẳng & qua cầu vồng
- **Nhận diện:** Tìm tốc độ an toàn cực đại khi vào cua có ma sát nghỉ $\mu_n$, hoặc tính áp lực của xe lên cầu vồng/cầu võng.
- **Các bước giải:** **Bước 1:** Vẽ các ngoại lực thực sự tác dụng lên xe ($\vec{P}, \vec{N}, \vec{F}_{\text{msn}}$) — **KHÔNG** vẽ thêm "lực hướng tâm" như một lực riêng biệt → **Bước 2:** Chiếu $\sum \vec{F} = m\vec{a}_{\text{ht}}$ lên phương bán kính hướng vào tâm quỹ đạo → **Bước 3:** Rút ra $N$ hoặc đặt điều kiện $F_{\text{msn}} \le \mu_n N$ để tìm $v_{\max}$.

#### Dạng 3: Chuyển động của vệ tinh nhân tạo & Chuyển động tròn trên mặt phẳng đứng
- **Nhận diện:** Vệ tinh quay quanh Trái Đất ở độ cao $h$, hoặc buộc vật quay tròn trong mặt phẳng thẳng đứng.
- **Các bước giải:** **Bước 1:** Chú ý bán kính quỹ đạo của vệ tinh tính từ **tâm Trái Đất**: $R = R_{\text{Đ}} + h$ → **Bước 2:** Dùng $v = \frac{2\pi R}{T}$ và $a_{\text{ht}} = \frac{v^2}{R} = g(h)$ để tìm tốc độ, chu kì hoặc gia tốc rơi tự do tại độ cao $h$.

> **[Ví dụ minh họa]** Một ô tô khối lượng $m = 1200\text{ kg}$ chạy vào khúc cua phẳng nằm ngang có bán kính $R = 50\text{ m}$. Biết hệ số ma sát nghỉ cực đại giữa lốp xe và mặt đường nhựa là $\mu_n = 0{,}5$, lấy $g = 10\text{ m/s}^2$. Tính tốc độ tối đa của xe để không bị trượt văng ra ngoài.
> - **Bước 1 (Xác định lực hướng tâm):** Trên đường phẳng ngang, lực ma sát nghỉ $\vec{F}_{\text{msn}}$ đóng vai trò lực hướng tâm: $F_{\text{msn}} = \frac{mv^2}{R}$.
> - **Bước 2 (Đặt điều kiện không trượt):** Để xe không trượt ra ngoài, $F_{\text{msn}} \le \mu_n N = \mu_n mg \iff \frac{mv^2}{R} \le \mu_n mg$.
> - **Bước 3 (Rút gọn $m$ và tính $v_{\max}$):** $v_{\max} = \sqrt{\mu_n g R} = \sqrt{0{,}5 \cdot 10 \cdot 50} = \sqrt{250} \approx 15{,}81\text{ m/s} \approx 56{,}9\text{ km/h}$.

### 4. Bẫy đề thi, Mẹo giải nhanh & Ứng dụng thực tế

> **[Bẫy & Sai lầm thường gặp]**
> - **Bẫy 1 (Vẽ "lực hướng tâm" thành một lực mới độc lập):** Học sinh hay liệt kê lực lên xe vào cua gồm "trọng lực, phản lực, ma sát và lực hướng tâm". Sai bản chất! Lực hướng tâm chỉ là **tên gọi vai trò** của hợp lực (ở đây chính là lực ma sát nghỉ) gây ra gia tốc hướng tâm.
> - **Bẫy 2 (Nghĩ chuyển động tròn đều có gia tốc bằng $0$):** Vì nghe từ *"đều"*, nhiều bạn chọn $a = 0$. Thực tế chỉ có độ lớn vận tốc không đổi, còn vectơ vận tốc đổi hướng liên tục nên luôn có $a_{\text{ht}} = v^2/R \ne 0$!
> - **Bẫy 3 (Quên cộng bán kính Trái Đất cho vệ tinh):** Đề cho vệ tinh ở độ cao $h = 600\text{ km}$ so với mặt đất, học sinh hay lấy $R = 600\text{ km}$ thay vì $R = R_{\text{Đ}} + h = 6400 + 600 = 7000\text{ km}$.
> - **Bẫy 4 (Dùng sai công thức khi so sánh $a_{\text{ht}}$ theo $R$):** Nếu giữ nguyên **tốc độ dài $v$**, $a_{\text{ht}} = \frac{v^2}{R}$ tỉ lệ **nghịch** với $R$; còn nếu giữ nguyên **tốc độ góc $\omega$**, $a_{\text{ht}} = \omega^2 R$ lại tỉ lệ **thuận** với $R$!

> **[Mẹo giải nhanh]**
> - **Nhớ nhanh chu kì $3$ kim đồng hồ:** Kim giây $T_s = 60\text{ s}$; kim phút $T_m = 3600\text{ s}$; kim giờ $T_h = 12\text{ giờ} = 43\,200\text{ s}$ (chú ý là $12\text{ giờ}$, không phải $24\text{ giờ}$!).
> - **Vệ tinh địa tĩnh:** Quay đồng bộ với Trái Đất trên mặt phẳng xích đạo nên có chu kì đúng bằng $T = 24\text{ giờ} = 86\,400\text{ s}$.
> - **Nhớ nhanh công thức tốc độ an toàn đường cua phẳng:** $v_{\max} = \sqrt{\mu_n g R}$ — hoàn toàn **không phụ thuộc khối lượng xe**! Trời mưa làm $\mu_n$ giảm $4$ lần thì tốc độ vào cua an toàn phải giảm đi **$2$ lần**!

> **[Ứng dụng thực tế]** Đường cao tốc ở các khúc cua luôn được thiết kế **nghiêng về phía tâm cua** để thành phần ngang của phản lực mặt đường $N\sin\alpha$ hỗ trợ lực hướng tâm, giúp xe ôm cua tốc độ cao an toàn ngay cả khi mặt đường trơn; máy ly tâm trong y học tách huyết tương – hồng cầu và lồng vắt máy giặt hoạt động nhờ nước/tế bào nặng cần lực hướng tâm lớn hơn lực bám giữ nên văng xuyên qua lỗ thoát.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Các đại lượng động học của bánh xe quay đều (Vật lí 10)",
                "prompt_markdown": r"Một bánh xe ô tô có bán kính $R = 40\text{ cm}$ quay đều quanh trục cố định với tần số $f = 5\text{ vòng/s}$. Tính chu kì quay $T$, tốc độ góc $\omega$, tốc độ dài $v$ và gia tốc hướng tâm $a_{\text{ht}}$ của một điểm nằm trên vành bánh xe.",
                "hint_markdown": r"Đổi $R = 0{,}4\text{ m}$, sau đó lần lượt áp dụng $T = 1/f$, $\omega = 2\pi f$, $v = \omega R$ và $a_{\text{ht}} = \omega^2 R$.",
                "solution_markdown": r"""**Bước 1. Chu kì và tốc độ góc:**
$$T = \frac{1}{f} = \frac{1}{5} = 0{,}2\text{ s}.$$
$$\omega = 2\pi f = 2\pi \cdot 5 = 10\pi \approx 31{,}42\text{ rad/s}.$$

**Bước 2. Tốc độ dài của một điểm trên vành bánh xe ($R = 0{,}4\text{ m}$):**
$$v = \omega R = 10\pi \cdot 0{,}4 = 4\pi \approx 12{,}57\text{ m/s}.$$

**Bước 3. Gia tốc hướng tâm:**
$$a_{\text{ht}} = \omega^2 R = (10\pi)^2 \cdot 0{,}4 = 40\pi^2 \approx 394{,}8\text{ m/s}^2.$$""",
            },
            {
                "source_label": "Thông hiểu · Áp lực của ô tô khi đi qua đỉnh cầu vồng (Vật lí 10)",
                "prompt_markdown": r"Một ô tô khối lượng $m = 1000\text{ kg}$ chạy đều với tốc độ $v = 36\text{ km/h}$ qua đỉnh một chiếc cầu vồng lên có bán kính cong $R = 50\text{ m}$, lấy $g = 10\text{ m/s}^2$. Tính áp lực của ô tô nén lên mặt cầu tại điểm cao nhất và tìm tốc độ tối thiểu để xe bắt đầu tách khỏi mặt cầu tại đỉnh cầu.",
                "hint_markdown": r"Đổi $36\text{ km/h} = 10\text{ m/s}$. Tại đỉnh cầu vồng, tâm quỹ đạo nằm phía dưới nên $P - N = \frac{mv^2}{R}$. Xe tách khỏi cầu khi $N = 0$.",
                "solution_markdown": r"""**Bước 1. Đổi đơn vị và chiếu phương trình lực hướng tâm tại đỉnh cầu:**
Đổi $v = \frac{36}{3{,}6} = 10\text{ m/s}$. Chọn chiều dương hướng vào tâm quỹ đạo (thẳng đứng xuống dưới):
$$P - N = \frac{mv^2}{R} \Rightarrow N = mg - \frac{mv^2}{R}.$$

**Bước 2. Tính áp lực của ô tô lên mặt cầu (bằng độ lớn phản lực $N$):**
$$N = 1000 \cdot 10 - \frac{1000 \cdot 10^2}{50} = 10\,000 - 2000 = 8000\text{ N}.$$

**Bước 3. Tốc độ tối thiểu để xe tách khỏi mặt cầu ($N = 0$):**
$$mg = \frac{mv_{\text{tách}}^2}{R} \Rightarrow v_{\text{tách}} = \sqrt{gR} = \sqrt{10 \cdot 50} = 10\sqrt{5} \approx 22{,}36\text{ m/s} \approx 80{,}5\text{ km/h}.$$""",
            },
            {
                "source_label": "Vận dụng · Gia tốc hướng tâm và chu kì vệ tinh nhân tạo (Vật lí 10)",
                "prompt_markdown": r"Một vệ tinh nhân tạo quan sát Trái Đất chuyển động tròn đều trên quỹ đạo có bán kính $R = 7000\text{ km}$ (tính từ tâm Trái Đất) với tốc độ dài không đổi $v = 7{,}5\text{ km/s}$. Hãy tính gia tốc hướng tâm của vệ tinh và chu kì quay một vòng quanh Trái Đất của vệ tinh (theo phút).",
                "hint_markdown": r"Đổi $R = 7 \cdot 10^6\text{ m}$ và $v = 7500\text{ m/s}$; dùng $a_{\text{ht}} = v^2 / R$ và $T = 2\pi R / v$.",
                "solution_markdown": r"""**Bước 1. Quy đổi về đơn vị SI:**
$$R = 7000\text{ km} = 7 \cdot 10^6\text{ m} \qquad;\qquad v = 7{,}5\text{ km/s} = 7500\text{ m/s}.$$

**Bước 2. Gia tốc hướng tâm của vệ tinh:**
$$a_{\text{ht}} = \frac{v^2}{R} = \frac{7500^2}{7 \cdot 10^6} = \frac{5{,}625 \cdot 10^7}{7 \cdot 10^6} \approx 8{,}04\text{ m/s}^2.$$

**Bước 3. Chu kì quay quanh Trái Đất:**
$$T = \frac{2\pi R}{v} = \frac{2\pi \cdot 7 \cdot 10^6}{7500} \approx 5864\text{ s} \approx 97{,}7\text{ phút}.$$""",
            },
        ],
        "quiz": [
            _mc(
                r"Trong chuyển động tròn đều, vectơ gia tốc hướng tâm $\vec{a}_{\text{ht}}$ có đặc điểm nào sau đây?",
                [
                    r"Luôn cùng phương, cùng chiều với vectơ vận tốc $\vec{v}$",
                    r"Có độ lớn không đổi và luôn hướng vào tâm quỹ đạo, vuông góc với $\vec{v}$",
                    r"Có độ lớn bằng $0$ vì tốc độ dài không đổi",
                    r"Luôn có hướng không đổi trong suốt quá trình chuyển động",
                ],
                1,
                r"Gia tốc hướng tâm có độ lớn $a_{\text{ht}} = v^2/R = \text{const}$, luôn hướng vào tâm quỹ đạo nên vuông góc với $\vec{v}$ và đổi hướng liên tục.",
            ),
            _mc(
                r"Góc ở tâm chắn cung tròn có độ dài bằng đúng $1$ bán kính đường tròn có số đo bằng:",
                [r"$1^\circ$", r"$1\text{ rad}$", r"$\pi\text{ rad}$", r"$2\pi\text{ rad}$"],
                1,
                r"Theo định nghĩa radian: $\Delta\theta = \frac{\Delta s}{R} = \frac{R}{R} = 1\text{ rad} \approx 57{,}3^\circ$.",
            ),
            _mc(
                r"Khi một ô tô chạy đều qua một khúc cua trên **mặt đường nằm ngang**, lực nào đóng vai trò là lực hướng tâm giúp xe đổi hướng an toàn?",
                [
                    r"Trọng lực của Trái Đất tác dụng lên ô tô",
                    r"Phản lực vuông góc của mặt đường",
                    r"Lực ma sát nghỉ giữa lốp xe và mặt đường hướng vào tâm cua",
                    r"Lực cản không khí ngược chiều chuyển động",
                ],
                2,
                r"Trên đường bằng phẳng, trọng lực và phản lực phương đứng cân bằng nhau; chính lực ma sát nghỉ ngang hướng vào tâm đóng vai trò lực hướng tâm.",
            ),
            _mc(
                r"Một đĩa tròn quay đều quanh trục cố định đi qua tâm. Xét hai điểm $A$ và $B$ trên đĩa với $r_A = 2r_B$. Tỉ số tốc độ dài $\frac{v_A}{v_B}$ và tỉ số gia tốc hướng tâm $\frac{a_A}{a_B}$ lần lượt là:",
                [r"$2$ và $2$", r"$2$ và $4$", r"$1$ và $2$", r"$4$ và $2$"],
                0,
                r"Hai điểm trên cùng đĩa quay có cùng $\omega$, nên $v = \omega r \Rightarrow \frac{v_A}{v_B} = \frac{r_A}{r_B} = 2$ và $a_{\text{ht}} = \omega^2 r \Rightarrow \frac{a_A}{a_B} = \frac{r_A}{r_B} = 2$.",
            ),
            _tf(
                r"Một cánh quạt trần có chiều dài mỗi cánh là $R = 0{,}6\text{ m}$ quay đều quanh trục với tốc độ $120\text{ vòng/phút}$ (lấy $\pi \approx 3{,}14$). Xét các nhận định sau:",
                [
                    r"Tần số quay của cánh quạt là $f = 2\text{ Hz}$ và chu kì quay là $T = 0{,}5\text{ s}$.",
                    r"Tốc độ góc của cánh quạt là $\omega = 4\pi\text{ rad/s}$.",
                    r"Tốc độ dài của đầu mút cánh quạt bằng $2{,}4\pi\text{ m/s}$.",
                    r"Một điểm ở chính giữa cánh quạt có tốc độ góc bằng một nửa tốc độ góc ở đầu mút cánh quạt.",
                ],
                [True, True, True, False],
                r"a) Đúng: $f = 120/60 = 2\text{ Hz} \Rightarrow T = 0{,}5\text{ s}$. b) Đúng: $\omega = 2\pi f = 4\pi\text{ rad/s}$. c) Đúng: $v = \omega R = 4\pi \cdot 0{,}6 = 2{,}4\pi\text{ m/s}$. d) Sai: mọi điểm trên cùng cánh quạt quay đều có **cùng** tốc độ góc $\omega$, chỉ có tốc độ dài $v$ giảm một nửa.",
            ),
            _sa(
                r"Một chất điểm chuyển động tròn đều trên đường tròn bán kính $R = 2\text{ m}$ với tốc độ dài không đổi $v = 6\text{ m/s}$. Độ lớn gia tốc hướng tâm của chất điểm bằng bao nhiêu $\text{m/s}^2$?",
                ["18", "18,0", "18.0"],
                18.0,
                r"Gia tốc hướng tâm $a_{\text{ht}} = \frac{v^2}{R} = \frac{6^2}{2} = 18\text{ m/s}^2$.",
                unit="m/s²",
            ),
            _sa(
                r"Một xe máy có tổng khối lượng $m = 200\text{ kg}$ chạy đều qua khúc cua phẳng có bán kính $R = 40\text{ m}$ với tốc độ $v = 10\text{ m/s}$. Độ lớn lực hướng tâm tác dụng lên xe bằng bao nhiêu $\text{N}$?",
                ["500"],
                500.0,
                r"Lực hướng tâm $F_{\text{ht}} = \frac{mv^2}{R} = \frac{200 \cdot 10^2}{40} = 500\text{ N}$.",
                unit="N",
            ),
        ],
    },

    # =========================================================================
    # VẬT LÍ LỚP 10 — CHƯƠNG III: NĂNG LƯỢNG, CÔNG VÀ CÔNG SUẤT
    # =========================================================================
    {
        "id": "phys-10-kntt-4",
        "subject_id": "physics",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương III: Năng lượng, Công và Công suất",
        "title": "Công, Công suất, Hiệu suất & Định luật bảo toàn Cơ năng",
        "summary": "Công cơ học A = F·s·cosα, công suất trung bình và tức thời P = F·v, hiệu suất H, động năng, thế năng trọng trường, định lí động năng và định luật bảo toàn cơ năng.",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1007,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Sau bài học này, học sinh nắm vững và vận dụng được:
> - Tính chính xác công cơ học $A = F s \cos\alpha$, phân biệt công phát động ($A > 0$), công cản ($A < 0$) và trường hợp lực không sinh công ($A = 0$).
> - Thiết lập và vận dụng công thức công suất trung bình, công suất tức thời $\mathcal{P} = F v \cos\alpha$ và hiệu suất chuyển hóa năng lượng $H$.
> - Vận dụng thành thạo **Định lí động năng** và **Định luật bảo toàn cơ năng** để giải nhanh các bài toán chuyển động không ma sát và có ma sát.

![Sơ đồ công cơ học A = F s cos alpha, đồ thị chuyển hóa Động năng – Thế năng và Định luật bảo toàn Cơ năng](/diagrams/physics/phys-10-kntt-4.svg)

### 2. Kiến thức cốt lõi & Bản chất vật lí

> **[Định nghĩa]** **Năng lượng** là đại lượng vô hướng đặc trưng cho khả năng sinh công của vật hoặc hệ vật; năng lượng không tự sinh ra cũng không tự mất đi mà chỉ truyền từ vật này sang vật khác hoặc chuyển hóa từ dạng này sang dạng khác. **Công cơ học** chính là số đo phần năng lượng được truyền hoặc chuyển hóa thông qua tác dụng của lực làm vật dịch chuyển; còn **công suất** đặc trưng cho *tốc độ* sinh công (công thực hiện trong $1\text{ s}$).

#### 2.1. Công cơ học, Công suất & Hiệu suất

**Công của một lực không đổi hợp với độ dịch chuyển góc $\alpha$:**
$$A = F \cdot s \cdot \cos\alpha$$

**Công suất trung bình và Công suất tức thời:**
$$\mathcal{P} = \frac{A}{t} \qquad;\qquad \mathcal{P}_{\text{tức thời}} = F \cdot v \cdot \cos\alpha$$

**Hiệu suất chuyển hóa năng lượng:**
$$H = \frac{A_{\text{có ích}}}{A_{\text{toàn phần}}} \cdot 100\% = \frac{\mathcal{P}_{\text{có ích}}}{\mathcal{P}_{\text{toàn phần}}} \cdot 100\%$$

#### 2.2. Động năng, Thế năng trọng trường, Định lí Động năng & Bảo toàn Cơ năng

**Động năng, Thế năng trọng trường và Cơ năng:**
$$W_{\text{đ}} = \frac{1}{2}mv^2 \qquad;\qquad W_t = mgh \qquad;\qquad W = W_{\text{đ}} + W_t = \frac{1}{2}mv^2 + mgh$$

**Định lí Động năng (đúng cho MỌI chuyển động, kể cả có ma sát):**
$$\Delta W_{\text{đ}} = \frac{1}{2}mv_2^2 - \frac{1}{2}mv_1^2 = A_{\text{ngoại lực}}$$

**Định luật Bảo toàn Cơ năng (khi chỉ có lực thế sinh công):**
$$W_1 = W_2 \iff \frac{1}{2}mv_1^2 + mgh_1 = \frac{1}{2}mv_2^2 + mgh_2$$

| Đại lượng / Trường hợp | Công thức & Đơn vị SI | Điều kiện dấu / Ý nghĩa vật lí |
| :--- | :--- | :--- |
| Công phát động | $A = Fs\cos\alpha > 0$ ($\text{J}$) | $0^\circ \le \alpha < 90^\circ$ (lực hỗ trợ chuyển động, làm tăng động năng) |
| Lực không sinh công | $A = 0$ ($\text{J}$) | $\alpha = 90^\circ$ (phản lực $\vec{N}$, lực hướng tâm $\vec{F}_{\text{ht}}$) hoặc $s = 0$ |
| Công cản | $A = Fs\cos\alpha < 0$ ($\text{J}$) | $90^\circ < \alpha \le 180^\circ$ (lực ma sát trượt, lực hãm phanh) |
| Công suất $\mathcal{P}$ | $1\text{ W} = 1\text{ J/s}$; $1\text{ kW} = 1000\text{ W}$ | $1\text{ HP (mã lực)} \approx 746\text{ W}$; $1\text{ kWh} = 3{,}6\cdot 10^6\text{ J}$ |
| Thế năng trọng trường $W_t$ | $W_t = mgh$ ($\text{J}$) | Phụ thuộc vào việc chọn **mốc thế năng** ($h > 0, h = 0$ hoặc $h < 0$) |
| Biến thiên cơ năng khi có ma sát | $W_2 - W_1 = A_{\text{cản}} = -F_{\text{ms}} \cdot s < 0$ | Cơ năng giảm dần, phần cơ năng hao hụt chuyển thành **nhiệt năng** |

> **[Công thức trọng tâm]**
> - **Mối liên hệ biến thiên thế năng và công của trọng lực:** $A_P = W_{t1} - W_{t2} = mg(h_1 - h_2)$ — công của trọng lực chỉ phụ thuộc độ chênh lệch độ cao điểm đầu và điểm cuối, **không phụ thuộc hình dạng đường đi** (trọng lực là **lực thế**).
> - **Đơn vị năng lượng điện $\text{kWh}$:** $1\text{ kWh}$ là đơn vị **công / năng lượng** (không phải công suất!): $1\text{ kWh} = 1000\text{ W} \cdot 3600\text{ s} = 3{,}6\text{ MJ}$.
> - **Hiệu suất luôn thỏa $0 < H < 100\%$:** Trong mọi động cơ thực tế luôn có năng lượng hao phí do ma sát, tỏa nhiệt hoặc sức cản nên không bao giờ đạt $100\%$.

### 3. Phân dạng bài tập & Phương pháp giải

#### Dạng 1: Tính Công, Công suất & Hiệu suất động cơ
- **Nhận diện:** Tính công lực kéo/ma sát/trọng lực; tính công suất xe chạy đều trên dốc hoặc máy bơm nước lên cao.
- **Các bước giải:** **Bước 1:** Xác định đúng góc $\alpha$ giữa vectơ lực $\vec{F}$ và vectơ độ dịch chuyển $\vec{s}$ → **Bước 2:** Tính $A = Fs\cos\alpha$ và $\mathcal{P} = \frac{A}{t}$ (hoặc $\mathcal{P} = Fv$ khi xe chạy đều) → **Bước 3:** Với hiệu suất, xác định rõ đâu là phần có ích (VD: nâng nước $A_{\text{ci}} = mgh$) và đâu là phần toàn phần (điện/nhiên liệu cấp vào $A_{\text{tp}} = \mathcal{P}_{\text{điện}} \cdot t$).

#### Dạng 2: Vận dụng Định luật Bảo toàn Cơ năng
- **Nhận diện:** Vật rơi tự do, ném lên/ném xiên không sức cản, trượt trên máng cong nhẵn, con lắc đơn không ma sát.
- **Các bước giải:** **Bước 1:** Chọn **mốc thế năng** tại vị trí thấp nhất (thường là mặt đất hoặc vị trí cân bằng) → **Bước 2:** Viết $W_1 = \frac{1}{2}mv_1^2 + mgh_1$ và $W_2 = \frac{1}{2}mv_2^2 + mgh_2$ → **Bước 3:** Cho $W_1 = W_2$, rút gọn khối lượng $m$ ở hai vế rồi giải nhanh $v$ hoặc $h$.

#### Dạng 3: Bài toán có lực ma sát / lực cản (Định lí Động năng hoặc Biến thiên Cơ năng)
- **Nhận diện:** Xe hãm phanh, vật trượt trên dốc/mặt ngang có ma sát, viên đạn xuyên qua tấm gỗ.
- **Các bước giải:** **Bước 1:** Viết $W_2 - W_1 = A_{\text{ngoại lực không thế}} = -F_{\text{ms}} \cdot s$ (hoặc $\Delta W_{\text{đ}} = \sum A_i$) → **Bước 2:** Thay đúng dấu âm cho công cản và giải trực tiếp ra quãng đường dừng $s$ hoặc lực cản trung bình $F_c$ mà không cần tìm gia tốc hay thời gian!

> **[Ví dụ minh họa]** Từ độ cao $h = 5\text{ m}$ so với mặt đất, một vật khối lượng $m = 0{,}5\text{ kg}$ được ném thẳng đứng xuống dưới với tốc độ ban đầu $v_0 = 10\text{ m/s}$ (lấy $g = 10\text{ m/s}^2$, bỏ qua lực cản không khí). Tính cơ năng của vật và tốc độ của vật ngay khi chạm đất.
> - **Bước 1 (Chọn mốc thế năng tại mặt đất và tính cơ năng ban đầu):** $W_1 = \frac{1}{2}mv_0^2 + mgh = \frac{1}{2} \cdot 0{,}5 \cdot 10^2 + 0{,}5 \cdot 10 \cdot 5 = 25 + 25 = 50\text{ J}$.
> - **Bước 2 (Áp dụng bảo toàn cơ năng lúc chạm đất $h_2 = 0$):** $W_2 = W_1 \iff \frac{1}{2}mv^2 = 50 \Rightarrow v^2 = \frac{2 \cdot 50}{0{,}5} = 200$.
> - **Bước 3 (Kết luận):** $v = \sqrt{200} = 10\sqrt{2} \approx 14{,}14\text{ m/s}$ (cùng kết quả dù ném ngang, ném xiên hay ném thẳng đứng lên với cùng $v_0 = 10\text{ m/s}$!).

### 4. Bẫy đề thi, Mẹo giải nhanh & Ứng dụng thực tế

> **[Bẫy & Sai lầm thường gặp]**
> - **Bẫy 1 (Áp dụng bảo toàn cơ năng khi có ma sát):** Khi có lực ma sát trượt hoặc lực cản không khí, cơ năng **không bảo toàn** mà bị giảm đi đúng bằng độ lớn công cản: $W_2 = W_1 - F_{\text{ms}}\cdot s$.
> - **Bẫy 2 (Nhầm hướng của lực nâng khi tính công suất xe lên dốc đều):** Xe chạy đều lên dốc nghiêng góc $\alpha$ có ma sát: lực kéo phải thắng cả thành phần trọng lực lẫn ma sát $F_k = mg\sin\alpha + F_{\text{ms}}$, do đó $\mathcal{P} = (mg\sin\alpha + F_{\text{ms}})v$.
> - **Bẫy 3 (Quên bình phương vận tốc trong động năng):** Tốc độ tăng gấp $3$ lần thì động năng $W_{\text{đ}} = \frac{1}{2}mv^2$ tăng gấp **$9$ lần** (không phải $3$ lần!), nên quãng đường phanh dưới cùng lực hãm cũng tăng gấp $9$ lần!
> - **Bẫy 4 (Dùng sai góc $\alpha$ cho lực ma sát):** Lực ma sát trượt luôn ngược chiều chuyển động ($\alpha = 180^\circ, \cos 180^\circ = -1$) nên công của lực ma sát trượt luôn **âm** ($A_{\text{ms}} = -F_{\text{ms}}s$).

> **[Mẹo giải nhanh]**
> - **Công thức tìm nhanh độ cao có $W_{\text{đ}} = n W_t$ (ném vật từ đất hoặc thả rơi tự do từ độ cao $H$):** Vì $W = W_{\text{đ}} + W_t = (n + 1)W_t = mgH$, suy ra ngay $h = \frac{H}{n + 1}$! (VD: tại nơi động năng bằng $3$ lần thế năng thì $h = \frac{H}{4}$!).
> - **Khi xe lên dốc cần về số thấp:** Công suất động cơ $\mathcal{P} = F_k \cdot v$ có giới hạn cực đại; khi về số thấp, tốc độ $v$ giảm xuống giúp **lực kéo $F_k = \mathcal{P}/v$ tăng vọt** để thắng trọng lực kéo xe vượt dốc!
> - **Vận tốc chạm đất không phụ thuộc hướng ném:** Khi bỏ qua sức cản, ném vật từ độ cao $h$ với cùng tốc độ $v_0$ theo *bất kì hướng nào* (lên, xuống, ngang, xiên), tốc độ lúc chạm đất đều bằng $v = \sqrt{v_0^2 + 2gh}$.

> **[Ứng dụng thực tế]** Nhà máy thủy điện Hòa Bình, Sơn La chuyển hóa thế năng trọng trường khổng lồ của nước trên hồ chứa ($mgh$) thành động năng quay tuabin và điện năng; tàu lượn siêu tốc (roller coaster) sử dụng liên tục chu trình chuyển hóa thế năng $\leftrightarrow$ động năng trên đường ray uốn lượn; xe điện hiện đại trang bị **phanh tái sinh (regenerative braking)** thu hồi một phần động năng khi giảm tốc nạp ngược vào pin để nâng cao hiệu suất sử dụng năng lượng.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Tính Công cơ học và Công suất trung bình (Vật lí 10)",
                "prompt_markdown": r"Một hành khách kéo chiếc vali khối lượng $m = 15\text{ kg}$ trượt thẳng trên sàn nhà ga một đoạn đường $s = 40\text{ m}$ trong thời gian $t = 20\text{ s}$ bằng lực kéo không đổi $F = 60\text{ N}$ hợp với phương ngang một góc $\alpha = 60^\circ$. Tính công của lực kéo và công suất trung bình của người đó.",
                "hint_markdown": r"Áp dụng trực tiếp $A = Fs\cos\alpha$ và $\mathcal{P} = \frac{A}{t}$.",
                "solution_markdown": r"""**Bước 1. Công của lực kéo:**
$$A = F \cdot s \cdot \cos\alpha = 60 \cdot 40 \cdot \cos 60^\circ = 2400 \cdot 0{,}5 = 1200\text{ J}.$$

**Bước 2. Công suất trung bình của người kéo:**
$$\mathcal{P} = \frac{A}{t} = \frac{1200}{20} = 60\text{ W}.$$""",
            },
            {
                "source_label": "Thông hiểu · Hiệu suất của máy bơm nước điện (Vật lí 10)",
                "prompt_markdown": r"Một máy bơm nước có công suất điện tiêu thụ là $\mathcal{P}_{\text{tp}} = 2\text{ kW}$ dùng để bơm đều $600\text{ kg}$ nước lên bể chứa ở độ cao $h = 12\text{ m}$ trong thời gian $t = 45\text{ s}$ (lấy $g = 10\text{ m/s}^2$). Tính công có ích, công toàn phần mà máy bơm tiêu thụ và hiệu suất của máy bơm.",
                "hint_markdown": r"Công có ích bằng độ tăng thế năng của nước $A_{\text{ci}} = mgh$; công toàn phần $A_{\text{tp}} = \mathcal{P}_{\text{tp}} \cdot t$ (đổi $2\text{ kW} = 2000\text{ W}$).",
                "solution_markdown": r"""**Bước 1. Công có ích để nâng $600\text{ kg}$ nước lên cao $12\text{ m}$:**
$$A_{\text{ci}} = mgh = 600 \cdot 10 \cdot 12 = 72\,000\text{ J} = 72\text{ kJ}.$$

**Bước 2. Công điện toàn phần máy bơm tiêu thụ trong $45\text{ s}$:**
$$A_{\text{tp}} = \mathcal{P}_{\text{tp}} \cdot t = 2000 \cdot 45 = 90\,000\text{ J} = 90\text{ kJ}.$$

**Bước 3. Hiệu suất của máy bơm:**
$$H = \frac{A_{\text{ci}}}{A_{\text{tp}}} \cdot 100\% = \frac{72\,000}{90\,000} \cdot 100\% = 80\%.$$""",
            },
            {
                "source_label": "Vận dụng · Bảo toàn Cơ năng kết hợp Định lí Động năng có ma sát (Vật lí 10)",
                "prompt_markdown": r"Một vật nhỏ khối lượng $m = 2\text{ kg}$ trượt không vận tốc đầu từ đỉnh một máng nghiêng nhẵn (bỏ qua ma sát) ở độ cao $h = 5\text{ m}$ so với chân dốc. Sau khi xuống tới chân dốc, vật trượt tiếp trên mặt phẳng nằm ngang có hệ số ma sát trượt $\mu = 0{,}25$ cho đến khi dừng lại hẳn (lấy $g = 10\text{ m/s}^2$). Tính tốc độ của vật tại chân dốc và quãng đường vật đi được trên mặt phẳng ngang.",
                "hint_markdown": r"Giai đoạn 1 (máng nhẵn): dùng bảo toàn cơ năng $\frac{1}{2}mv^2 = mgh$. Giai đoạn 2 (mặt ngang có ma sát): dùng định lí động năng $0 - \frac{1}{2}mv^2 = -\mu m g s$.",
                "solution_markdown": r"""**Bước 1. Tốc độ của vật tại chân dốc (chọn mốc thế năng tại mặt ngang):**
Do máng nghiêng nhẵn nên cơ năng bảo toàn:
$$mgh = \frac{1}{2}mv^2 \Rightarrow v = \sqrt{2gh} = \sqrt{2 \cdot 10 \cdot 5} = 10\text{ m/s}.$$

**Bước 2. Quãng đường đi được trên mặt ngang có ma sát:**
Trên mặt ngang, lực ma sát trượt là $F_{\text{ms}} = \mu mg$ sinh công âm. Áp dụng Định lí động năng từ chân dốc đến lúc dừng hẳn ($v_{\text{cuối}} = 0$):
$$0 - \frac{1}{2}mv^2 = A_{\text{ms}} = -\mu m g s \Rightarrow s = \frac{v^2}{2\mu g} = \frac{10^2}{2 \cdot 0{,}25 \cdot 10} = \frac{100}{5} = 20\text{ m}.$$
(Kiểm tra nhanh bằng biến thiên cơ năng cả hành trình: $mgh = \mu m g s \Rightarrow s = \frac{h}{\mu} = \frac{5}{0{,}25} = 20\text{ m}$.)""",
            },
        ],
        "quiz": [
            _mc(
                r"Một lực không đổi $\vec{F}$ tác dụng lên vật làm vật dịch chuyển đoạn $s$. Lực $\vec{F}$ **không sinh công** ($A = 0$) khi góc $\alpha$ giữa $\vec{F}$ và độ dịch chuyển bằng:",
                [r"$0^\circ$", r"$45^\circ$", r"$90^\circ$", r"$180^\circ$"],
                2,
                r"Vì $A = Fs\cos\alpha$ nên khi $\alpha = 90^\circ$ ($\cos 90^\circ = 0$), lực vuông góc với phương chuyển động sẽ không sinh công.",
            ),
            _mc(
                r"Đại lượng nào sau đây có đơn vị là **Jun ($\text{J}$)** hoặc **kilôoát giờ ($\text{kWh}$)**?",
                [r"Công suất", r"Lực cơ học", r"Công và Năng lượng", r"Hiệu suất"],
                2,
                r"$\text{J}$ và $\text{kWh}$ ($1\text{ kWh} = 3{,}6\cdot 10^6\text{ J}$) đều là đơn vị của công và năng lượng; còn $\text{W}, \text{kW}$ là đơn vị công suất.",
            ),
            _mc(
                r"Khi tốc độ của một ô tô tăng lên gấp **đôi** thì động năng của ô tô tăng lên gấp bao nhiêu lần?",
                [r"$2$ lần", r"$4$ lần", r"$6$ lần", r"$8$ lần"],
                1,
                r"Động năng $W_{\text{đ}} = \frac{1}{2}mv^2$ tỉ lệ thuận với bình phương tốc độ $v^2$, nên $v$ tăng $2$ lần thì $W_{\text{đ}}$ tăng $2^2 = 4$ lần.",
            ),
            _mc(
                r"Để cơ năng của một vật chuyển động trong trọng trường được **bảo toàn**, điều kiện cần thiết là:",
                [
                    r"Vật chuyển động theo quỹ đạo thẳng",
                    r"Chỉ có trọng lực (hoặc lực đàn hồi) sinh công, không có lực ma sát hay lực cản sinh công",
                    r"Vận tốc của vật phải không đổi",
                    r"Thế năng của vật luôn bằng động năng của vật",
                ],
                1,
                r"Cơ năng bảo toàn khi hệ kín đối với các lực không thế (lực cản, ma sát không sinh công), chỉ có các lực thế như trọng lực/lực đàn hồi sinh công.",
            ),
            _tf(
                r"Một vật nhỏ khối lượng $m = 1\text{ kg}$ được ném thẳng đứng lên cao từ mặt đất với tốc độ ban đầu $v_0 = 20\text{ m/s}$, lấy $g = 10\text{ m/s}^2$, bỏ qua lực cản không khí và chọn mốc thế năng tại mặt đất. Xét các nhận định sau:",
                [
                    r"Cơ năng ban đầu của vật là $200\text{ J}$.",
                    r"Độ cao cực đại mà vật đạt được là $20\text{ m}$.",
                    r"Tại độ cao $h = 5\text{ m}$, động năng của vật bằng $3$ lần thế năng của nó.",
                    r"Trong quá trình vật đi lên, cơ năng của vật tăng dần theo độ cao.",
                ],
                [True, True, True, False],
                r"a) Đúng: $W = \frac{1}{2}\cdot 1 \cdot 20^2 = 200\text{ J}$. b) Đúng: $H = \frac{W}{mg} = \frac{200}{10} = 20\text{ m}$. c) Đúng: ở $h = 5\text{ m}$, $W_t = 50\text{ J} \Rightarrow W_{\text{đ}} = 150\text{ J} = 3W_t$. d) Sai: bỏ qua lực cản nên cơ năng **không đổi** suốt quá trình bay.",
            ),
            _sa(
                r"Một cần cẩu nâng đều kiện hàng khối lượng $m = 500\text{ kg}$ lên độ cao $h = 8\text{ m}$ trong thời gian $10\text{ s}$ (lấy $g = 10\text{ m/s}^2$). Công suất có ích của cần cẩu bằng bao nhiêu $\text{kW}$?",
                ["4", "4,0", "4.0"],
                4.0,
                r"Công có ích $A = mgh = 500 \cdot 10 \cdot 8 = 40\,000\text{ J}$. Công suất $\mathcal{P} = \frac{40\,000}{10} = 4000\text{ W} = 4\text{ kW}$.",
                unit="kW",
            ),
            _sa(
                r"Thả một vật nhỏ trượt không vận tốc đầu từ độ cao $h = 20\text{ m}$ xuống chân một máng cong không ma sát, lấy $g = 10\text{ m/s}^2$. Tốc độ của vật khi tới chân máng bằng bao nhiêu $\text{m/s}$?",
                ["20", "20,0", "20.0"],
                20.0,
                r"Áp dụng bảo toàn cơ năng: $\frac{1}{2}mv^2 = mgh \Rightarrow v = \sqrt{2gh} = \sqrt{2 \cdot 10 \cdot 20} = 20\text{ m/s}$.",
                unit="m/s",
            ),
        ],
    },

    # =========================================================================
    # VẬT LÍ LỚP 10 — CHƯƠNG IV: ĐỘNG LƯỢNG & CƠ HỌC VẬT RẮN – CHẤT LỎNG
    # =========================================================================
    {
        "id": "phys-10-cd-4",
        "subject_id": "physics",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương IV: Động lượng & Cơ học vật rắn – chất lỏng",
        "title": "Động lượng & Định luật bảo toàn động lượng",
        "summary": "Vectơ động lượng p = mv, xung lượng của lực F·Δt = Δp, hệ kín, Định luật bảo toàn động lượng, phân biệt va chạm đàn hồi – va chạm mềm và nguyên lí chuyển động phản lực.",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1008,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Sau bài học này, học sinh nắm vững và vận dụng được:
> - Phát biểu đúng định nghĩa **động lượng** $\vec{p} = m\vec{v}$, **xung lượng của lực** $\vec{F}\Delta t$ và mối liên hệ giữa lực tổng hợp với tốc độ thay đổi động lượng ($\vec{F} = \frac{\Delta\vec{p}}{\Delta t}$).
> - Phát biểu và nhận diện điều kiện áp dụng **Định luật bảo toàn động lượng** cho hệ kín (hoặc gần kín theo một phương trong va chạm, đạn nổ, súng giật lùi).
> - Phân biệt rành mạch **va chạm đàn hồi** với **va chạm mềm**, tính chính xác vận tốc sau va chạm, độ hao hụt động năng và giải thích chuyển động phản lực của tên lửa.

![Sơ đồ so sánh va chạm đàn hồi, va chạm mềm, xung lượng lực và chuyển động phản lực tên lửa](/diagrams/physics/phys-10-cd-4.svg)

### 2. Kiến thức cốt lõi & Bản chất vật lí

> **[Định nghĩa]** **Động lượng** $\vec{p} = m\vec{v}$ là đại lượng vectơ cùng hướng với vận tốc, đặc trưng cho *khả năng truyền chuyển động* của một vật khi tương tác với vật khác (một xe tải chậm và một viên đạn bay nhanh đều có động lượng lớn và khó dừng lại). Tích $\vec{F}\Delta t$ gọi là **xung lượng của lực** trong khoảng thời gian $\Delta t$; xung lượng tác dụng lên vật đúng bằng độ biến thiên động lượng của vật đó.

#### 2.1. Động lượng & Dạng tổng quát của Định luật II Newton

**Vectơ động lượng và Xung lượng của lực:**
$$\vec{p} = m\vec{v} \qquad;\qquad \vec{F}\Delta t = \Delta\vec{p} = \vec{p}_2 - \vec{p}_1$$

**Biểu thức lực theo tốc độ biến thiên động lượng:**
$$\vec{F}_{\text{hl}} = \frac{\Delta\vec{p}}{\Delta t}$$

#### 2.2. Hệ kín, Định luật Bảo toàn Động lượng & Các loại Va chạm

Một hệ nhiều vật gọi là **hệ kín (hệ cô lập)** khi không có ngoại lực tác dụng hoặc các ngoại lực cân bằng nhau ($\sum \vec{F}_{\text{ngoại}} = \vec{0}$). Trong các tương tác cực ngắn như **va chạm** hay **nổ đạn**, nội lực rất lớn hơn ngoại lực nên hệ được coi là gần kín!

**Định luật Bảo toàn Động lượng cho hệ kín $2$ vật:**
$$\vec{p}_{\text{trước}} = \vec{p}_{\text{sau}} \iff m_1\vec{v}_1 + m_2\vec{v}_2 = m_1\vec{v}_1' + m_2\vec{v}_2'$$

**Vận tốc chung sau va chạm mềm (hai vật dính vào nhau):**
$$\vec{v} = \frac{m_1\vec{v}_1 + m_2\vec{v}_2}{m_1 + m_2}$$

| Tiêu chí so sánh | Va chạm đàn hồi (bi bida, nguyên tử khí) | Va chạm mềm / không đàn hồi (dính nhau, đạn cắm gỗ) |
| :--- | :--- | :--- |
| **Động lượng hệ $\vec{p}$** | **Được bảo toàn** ($\vec{p}_{\text{trước}} = \vec{p}_{\text{sau}}$) | **Được bảo toàn** ($\vec{p}_{\text{trước}} = \vec{p}_{\text{sau}}$) |
| **Động năng hệ $W_{\text{đ}}$** | **Được bảo toàn** ($W_{\text{đ trước}} = W_{\text{đ sau}}$) | **Không bảo toàn** (giảm đi, chuyển thành nhiệt và công biến dạng) |
| **Hình thái sau va chạm** | Hai vật bật tách nhau ra, không biến dạng vĩnh viễn | Hai vật gắn chặt, chuyển động cùng vận tốc $\vec{v}$ |
| **Nhiệt lượng tỏa ra $Q$** | $Q = 0$ | $Q = W_{\text{đ trước}} - W_{\text{đ sau}} > 0$ |

> **[Công thức trọng tâm]**
> - **Đơn vị chuẩn SI của động lượng:** $\text{kg}\cdot\text{m/s}$ (tương đương $\text{N}\cdot\text{s}$).
> - **Mối liên hệ động lượng và động năng:** $W_{\text{đ}} = \frac{p^2}{2m} \iff p = \sqrt{2m W_{\text{đ}}}$ — cực kì hữu ích trong cả Cơ học 10 lẫn Vật lí Hạt nhân 12!
> - **Chuyển động phản lực (súng giật lùi / tên lửa phóng khí):** Ban đầu hệ đứng yên ($\vec{p} = \vec{0}$), khi phóng khối khí/đạn $m$ về sau với $\vec{v}$, thân súng/tên lửa $M$ giật về trước với $\vec{V} = -\frac{m}{M}\vec{v}$ (ngược chiều $\vec{v}$, độ lớn $V = \frac{m}{M}v$).

### 3. Phân dạng bài tập & Phương pháp giải

#### Dạng 1: Tính xung lượng lực và lực tương tác trung bình khi va chạm tường
- **Nhận diện:** Quả bóng đập vào tường rồi bật ngược lại (hoặc bật theo góc), hỏi $\Delta p$ và lực trung bình $F$.
- **Các bước giải:** **Bước 1:** Chọn trục chiều dương rõ ràng (ví dụ theo chiều bật ra) → **Bước 2:** Ghi đúng dấu đại số $v_1$ và $v_2$ (nếu bật ngược lại thì $v_1$ và $v_2$ **trái dấu**, do đó $\lvert \Delta p \rvert = m(v_2 + v_1)$ chứ KHÔNG trừ nhau!) → **Bước 3:** Tính $F = \frac{\lvert \Delta p \rvert}{\Delta t}$.

#### Dạng 2: Va chạm mềm một chiều & Tính phần động năng chuyển hóa thành nhiệt
- **Nhận diện:** Hai vật chuyển động cùng chiều/ngược chiều trên cùng đường thẳng rồi dính vào nhau.
- **Các bước giải:** **Bước 1:** Chọn chiều dương theo chiều $\vec{v}_1$ → **Bước 2:** Chiếu bảo toàn động lượng $m_1 v_1 \pm m_2 v_2 = (m_1 + m_2)v$ để tìm $v$ (dấu của $v$ cho biết chiều chuyển động sau va chạm) → **Bước 3:** Tính nhiệt lượng tỏa ra $Q = \left(\frac{1}{2}m_1 v_1^2 + \frac{1}{2}m_2 v_2^2\right) - \frac{1}{2}(m_1 + m_2)v^2$.

#### Dạng 3: Bài toán Đạn nổ hai mảnh / Tổng hợp vectơ động lượng hai chiều
- **Nhận diện:** Đạn đang bay nổ thành $2$ mảnh bay theo phương vuông góc hoặc hợp góc $\alpha$.
- **Các bước giải:** **Bước 1:** Vẽ giản đồ vectơ thỏa mãn $\vec{p} = \vec{p}_1 + \vec{p}_2$ (chú ý $m_1 + m_2 = M$) → **Bước 2:** Dùng định lí Pitago (nếu vuông góc) hoặc định lí hàm số côsin $p_2 = \sqrt{p^2 + p_1^2 - 2p p_1\cos\alpha}$ để tìm $p_2$ → **Bước 3:** Chia cho $m_2$ để tìm $v_2$ và góc bay.

> **[Ví dụ minh họa]** Trên đường ray nằm ngang không ma sát, toa xe thứ nhất khối lượng $m_1 = 4\text{ tấn}$ chạy với tốc độ $v_1 = 3\text{ m/s}$ đến va chạm mềm và tự động móc nối vào toa xe thứ hai khối lượng $m_2 = 2\text{ tấn}$ đang đứng yên. Tính tốc độ chung của hai toa sau khi móc nối và phần động năng đã chuyển hóa thành nhiệt.
> - **Bước 1 (Áp dụng bảo toàn động lượng theo phương ngang):** $m_1 v_1 + 0 = (m_1 + m_2)v \Rightarrow v = \frac{4000 \cdot 3}{4000 + 2000} = 2\text{ m/s}$.
> - **Bước 2 (Động năng trước và sau va chạm):** $W_{\text{đ trước}} = \frac{1}{2}\cdot 4000 \cdot 3^2 = 18\,000\text{ J}$; $W_{\text{đ sau}} = \frac{1}{2}\cdot 6000 \cdot 2^2 = 12\,000\text{ J}$.
> - **Bước 3 (Nhiệt lượng tỏa ra):** $Q = W_{\text{đ trước}} - W_{\text{đ sau}} = 18\,000 - 12\,000 = 6000\text{ J} = 6\text{ kJ}$.

### 4. Bẫy đề thi, Mẹo giải nhanh & Ứng dụng thực tế

> **[Bẫy & Sai lầm thường gặp]**
> - **Bẫy 1 (Cộng/trừ đại số động lượng mà quên tính VECTƠ):** Quả bóng bay tới $v_1 = 10\text{ m/s}$ đập tường bật ngược lại $v_2 = 10\text{ m/s}$: nhiều học sinh tính $\Delta p = m(10 - 10) = 0$! Thực tế $\vec{v}_2 = -\vec{v}_1$ nên $\lvert \Delta\vec{p} \rvert = 2mv_1$ (tăng gấp đôi so với khi bóng dính vào tường!).
> - **Bẫy 2 (Tưởng động năng bảo toàn trong va chạm mềm):** Trong va chạm mềm, **CHỈ có động lượng** bảo toàn; động năng luôn **giảm**! Đừng bao giờ viết $\frac{1}{2}m_1 v_1^2 = \frac{1}{2}(m_1+m_2)v^2$.
> - **Bẫy 3 (Quên đổi đơn vị gam sang kg):** Khi đạn $m = 20\text{ g}$ và súng $M = 4\text{ kg}$, luôn đổi đồng nhất $m = 0{,}02\text{ kg}$ trước khi thay số.

> **[Mẹo giải nhanh]**
> - **Công thức tính nhanh nhiệt lượng tỏa ra trong va chạm mềm $1$ chiều:** $Q = \frac{1}{2}\frac{m_1 m_2}{m_1 + m_2}(v_1 - v_2)^2$ (với $v_1, v_2$ lấy đúng dấu đại số; nếu ngược chiều thì $(v_1 + v_2)^2$). Cực nhanh cho bài trắc nghiệm!
> - **Con lắc thử đạn (ballistic pendulum):** Đạn $m$ bắn vào khối gỗ $M$ treo dây: giai đoạn $1$ (va chạm mềm) dùng **bảo toàn động lượng** $v = \frac{mv_0}{m+M}$; giai đoạn $2$ (đung đưa lên độ cao $h$) dùng **bảo toàn cơ năng** $v = \sqrt{2gh}$!
> - **Tại sao nhảy từ cao xuống phải chùng đầu gối?** Từ $F = \frac{\Delta p}{\Delta t}$, cùng một lượng $\Delta p$ để dừng cơ thể, việc chùng gối kéo dài thời gian tiếp đất $\Delta t$ lên $5$–$10$ lần, làm lực xung kích $F$ lên khớp gối giảm đi $5$–$10$ lần!

> **[Ứng dụng thực tế]** Tên lửa vũ trụ bay được trong chân không vũ trụ (nơi không có không khí để "đẩy") hoàn toàn nhờ **nguyên lí bảo toàn động lượng**: đốt nhiên liệu phun luồng khí cực nhanh về phía sau tạo lực phản lực đẩy thân tên lửa tiến về phía trước; ngoài ra vùng biến dạng hấp thụ xung lực (crumple zone) ở đầu ô tô và nệm cao su bảo hộ thể thao đều hoạt động theo nguyên lí tăng $\Delta t$ để giảm lực va chạm $F = \Delta p / \Delta t$.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Xung lượng lực khi bóng bật ngược khỏi tường (Vật lí 10)",
                "prompt_markdown": r"Một quả bóng tennis khối lượng $m = 60\text{ g}$ bay theo phương ngang đập vuông góc vào bức tường cứng với tốc độ $v_1 = 20\text{ m/s}$ rồi bật ngược trở lại đúng theo phương cũ với tốc độ $v_2 = 15\text{ m/s}$. Biết thời gian tiếp xúc giữa bóng và tường là $\Delta t = 0{,}02\text{ s}$. Tính độ lớn độ biến thiên động lượng của bóng và lực trung bình tường tác dụng lên bóng.",
                "hint_markdown": r"Đổi $m = 0{,}06\text{ kg}$; chọn chiều dương theo chiều bật ngược ra nên $v_1 = -20\text{ m/s}$, $v_2 = +15\text{ m/s}$, rồi tính $\Delta p = m(v_2 - v_1)$ và $F = \frac{\Delta p}{\Delta t}$.",
                "solution_markdown": r"""**Bước 1. Chọn chiều dương theo chiều bóng bật ngược trở ra:**
Ta có $m = 0{,}06\text{ kg}$, $v_1 = -20\text{ m/s}$, $v_2 = +15\text{ m/s}$.

**Bước 2. Độ biến thiên động lượng của quả bóng:**
$$\Delta p = m(v_2 - v_1) = 0{,}06 \cdot [15 - (-20)] = 0{,}06 \cdot 35 = 2{,}1\text{ kg}\cdot\text{m/s}.$$

**Bước 3. Lực trung bình bức tường tác dụng lên bóng:**
$$F = \frac{\Delta p}{\Delta t} = \frac{2{,}1}{0{,}02} = 105\text{ N}.$$""",
            },
            {
                "source_label": "Thông hiểu · Va chạm mềm hai vật chuyển động ngược chiều (Vật lí 10)",
                "prompt_markdown": r"Trên một máng ngang không ma sát, viên bi $A$ khối lượng $m_1 = 0{,}4\text{ kg}$ chuyển động với tốc độ $v_1 = 5\text{ m/s}$ đến va chạm mềm (dính chặt) vào viên bi $B$ khối lượng $m_2 = 0{,}6\text{ kg}$ đang chuyển động ngược chiều với tốc độ $v_2 = 2\text{ m/s}$. Xác định hướng, tốc độ chung của hai bi sau va chạm và phần động năng đã chuyển hóa thành nhiệt.",
                "hint_markdown": r"Chọn chiều dương theo chiều chuyển động ban đầu của bi $A$, chiếu $m_1 v_1 - m_2 v_2 = (m_1 + m_2)v$, sau đó tính $Q = W_{\text{đ trước}} - W_{\text{đ sau}}$.",
                "solution_markdown": r"""**Bước 1. Áp dụng Định luật bảo toàn động lượng (chiều dương theo $\vec{v}_1$):**
$$m_1 v_1 - m_2 v_2 = (m_1 + m_2)v \Rightarrow v = \frac{0{,}4 \cdot 5 - 0{,}6 \cdot 2}{0{,}4 + 0{,}6} = \frac{2{,}0 - 1{,}2}{1{,}0} = +0{,}8\text{ m/s}.$$
Vì $v > 0$, sau va chạm hai viên bi dính vào nhau và chuyển động theo chiều ban đầu của bi $A$ với tốc độ $0{,}8\text{ m/s}$.

**Bước 2. Động năng trước và sau va chạm:**
$$W_{\text{đ trước}} = \frac{1}{2} \cdot 0{,}4 \cdot 5^2 + \frac{1}{2} \cdot 0{,}6 \cdot 2^2 = 5{,}0 + 1{,}2 = 6{,}2\text{ J}.$$
$$W_{\text{đ sau}} = \frac{1}{2} \cdot (0{,}4 + 0{,}6) \cdot 0{,}8^2 = 0{,}32\text{ J}.$$

**Bước 3. Nhiệt lượng tỏa ra trong va chạm:**
$$Q = W_{\text{đ trước}} - W_{\text{đ sau}} = 6{,}2 - 0{,}32 = 5{,}88\text{ J}.$$""",
            },
            {
                "source_label": "Vận dụng · Đạn nổ thành hai mảnh theo hai phương vuông góc (Vật lí 10)",
                "prompt_markdown": r"Một viên đạn khối lượng $M = 2\text{ kg}$ đang bay theo phương ngang với tốc độ $v = 100\text{ m/s}$ thì bất ngờ nổ vỡ thành hai mảnh. Mảnh thứ nhất có khối lượng $m_1 = 0{,}8\text{ kg}$ bay thẳng đứng xuống dưới với tốc độ $v_1 = 250\text{ m/s}$. Xác định hướng bay và tốc độ của mảnh thứ hai ngay sau khi đạn nổ.",
                "hint_markdown": r"Tính khối lượng $m_2 = M - m_1 = 1{,}2\text{ kg}$. Từ $\vec{p} = \vec{p}_1 + \vec{p}_2$ suy ra $\vec{p}_2 = \vec{p} - \vec{p}_1$; vì $\vec{p} \perp \vec{p}_1$ nên dùng Pitago $p_2 = \sqrt{p^2 + p_1^2}$.",
                "solution_markdown": r"""**Bước 1. Động lượng trước khi nổ và động lượng mảnh $1$:**
- $p = Mv = 2 \cdot 100 = 200\text{ kg}\cdot\text{m/s}$ (hướng nằm ngang).
- $p_1 = m_1 v_1 = 0{,}8 \cdot 250 = 200\text{ kg}\cdot\text{m/s}$ (hướng thẳng đứng xuống dưới).
- Khối lượng mảnh $2$: $m_2 = M - m_1 = 2 - 0{,}8 = 1{,}2\text{ kg}$.

**Bước 2. Áp dụng bảo toàn động lượng vectơ ($\vec{p}_2 = \vec{p} + (-\vec{p}_1)$):**
Do $\vec{p}$ nằm ngang và $(-\vec{p}_1)$ hướng thẳng đứng lên trên nên chúng vuông góc nhau:
$$p_2 = \sqrt{p^2 + p_1^2} = \sqrt{200^2 + 200^2} = 200\sqrt{2}\text{ kg}\cdot\text{m/s}.$$

**Bước 3. Tốc độ và hướng bay của mảnh thứ hai:**
$$v_2 = \frac{p_2}{m_2} = \frac{200\sqrt{2}}{1{,}2} = \frac{500\sqrt{2}}{3} \approx 235{,}7\text{ m/s}.$$
Góc hợp giữa $\vec{v}_2$ và phương ngang: $\tan\alpha = \frac{p_1}{p} = \frac{200}{200} = 1 \Rightarrow \alpha = 45^\circ$ (mảnh $2$ bay chếch lên trên góc $45^\circ$ so với hướng bay ban đầu).""",
            },
        ],
        "quiz": [
            _mc(
                r"Đơn vị nào sau đây là đơn vị của **động lượng** trong hệ SI?",
                [r"$\text{kg}\cdot\text{m/s}^2$", r"$\text{kg}\cdot\text{m/s}$", r"$\text{N/s}$", r"$\text{J/s}$"],
                1,
                r"Động lượng $p = mv$ có đơn vị $\text{kg}\cdot\text{m/s}$ (cũng bằng $\text{N}\cdot\text{s}$ theo hệ thức xung lượng).",
            ),
            _mc(
                r"Trong một hệ kín xảy ra **va chạm mềm** (hai vật dính vào nhau sau va chạm), đại lượng nào của hệ được bảo toàn?",
                [
                    r"Chỉ có động năng bảo toàn",
                    r"Chỉ có động lượng bảo toàn, còn động năng bị giảm",
                    r"Cả động lượng và động năng đều được bảo toàn",
                    r"Cả động lượng và động năng đều giảm",
                ],
                1,
                r"Trong va chạm mềm của hệ kín, tổng động lượng luôn bảo toàn, còn một phần động năng chuyển hóa thành nhiệt năng và công biến dạng.",
            ),
            _mc(
                r"Một quả bóng khối lượng $m$ đang chuyển động với tốc độ $v$ đập vuông góc vào tường rồi bật ngược lại với cùng tốc độ $v$. Độ lớn độ biến thiên động lượng của quả bóng là:",
                [r"$0$", r"$mv$", r"$2mv$", r"$\frac{1}{2}mv^2$"],
                2,
                r"Do vận tốc đảo ngược chiều ($\vec{v}_2 = -\vec{v}_1$), độ biến thiên động lượng có độ lớn $\lvert -mv - mv \rvert = 2mv$.",
            ),
            _mc(
                r"Tên lửa vũ trụ có thể tăng tốc trong khoảng không gian chân không (không có không khí) dựa trên định luật vật lí cơ bản nào?",
                [
                    r"Định luật bảo toàn động lượng (nguyên lí chuyển động phản lực)",
                    r"Định luật Archimedes về lực đẩy chất lưu",
                    r"Định luật bảo toàn thế năng trọng trường",
                    r"Định luật Hooke về lực đàn hồi",
                ],
                0,
                r"Tên lửa phụt dòng khí nóng có động lượng lớn về phía sau; theo bảo toàn động lượng hệ kín, thân tên lửa nhận động lượng ngược chiều tiến về phía trước.",
            ),
            _tf(
                r"Hai xe lăn trên mặt phẳng ngang không ma sát: xe $1$ khối lượng $m_1 = 2\text{ kg}$ chạy với tốc độ $v_1 = 6\text{ m/s}$ đuổi theo đâm vào xe $2$ khối lượng $m_2 = 4\text{ kg}$ đang đứng yên, sau va chạm hai xe dính chặt vào nhau. Xét các nhận định sau:",
                [
                    r"Động lượng ban đầu của hệ hai xe có độ lớn bằng $12\text{ kg}\cdot\text{m/s}$.",
                    r"Ngay sau va chạm, hai xe chuyển động cùng nhau với tốc độ $2\text{ m/s}$.",
                    r"Tổng động năng của hệ hai xe trước và sau va chạm bằng nhau và bằng $36\text{ J}$.",
                    r"Phần động năng chuyển hóa thành nhiệt trong va chạm bằng $24\text{ J}$.",
                ],
                [True, True, False, True],
                r"a) Đúng: $p = m_1 v_1 = 2\cdot 6 = 12\text{ kg}\cdot\text{m/s}$. b) Đúng: $v = \frac{12}{2 + 4} = 2\text{ m/s}$. c) Sai: $W_{\text{đ trước}} = \frac{1}{2}\cdot 2\cdot 36 = 36\text{ J}$, còn $W_{\text{đ sau}} = \frac{1}{2}\cdot 6\cdot 4 = 12\text{ J}$. d) Đúng: $Q = 36 - 12 = 24\text{ J}$.",
            ),
            _sa(
                r"Một vật khối lượng $m = 2{,}5\text{ kg}$ chuyển động thẳng với vận tốc $v = 8\text{ m/s}$. Độ lớn động lượng của vật bằng bao nhiêu $\text{kg}\cdot\text{m/s}$?",
                ["20", "20,0", "20.0"],
                20.0,
                r"Độ lớn động lượng $p = mv = 2{,}5 \cdot 8 = 20\text{ kg}\cdot\text{m/s}$.",
                unit="kg·m/s",
            ),
            _sa(
                r"Một khẩu súng trường khối lượng $M = 4\text{ kg}$ đặt tự do theo phương ngang bắn ra một viên đạn khối lượng $m = 20\text{ g}$ với tốc độ đầu nòng $v = 500\text{ m/s}$. Tính tốc độ giật lùi của súng ngay sau khi bắn (theo đơn vị $\text{m/s}$).",
                ["2,5", "2.5"],
                2.5,
                r"Đổi $m = 0{,}02\text{ kg}$. Theo bảo toàn động lượng: $MV = mv \Rightarrow V = \frac{0{,}02 \cdot 500}{4} = 2{,}5\text{ m/s}$.",
                unit="m/s",
            ),
        ],
    },

    {
        "id": "phys-10-ctst-3",
        "subject_id": "physics",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương IV: Động lượng & Cơ học vật rắn – chất lỏng",
        "title": "Định luật Hooke về biến dạng vật rắn & Áp suất chất lỏng",
        "summary": "Biến dạng kéo – nén đàn hồi của vật rắn, Định luật Hooke F_đh = k|Δl|, khối lượng riêng, áp suất thủy tĩnh p = p₀ + ρgh, nguyên lí Pascal và máy nén thủy lực.",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1009,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Sau bài học này, học sinh nắm vững và vận dụng được:
> - Phân biệt được **biến dạng kéo** và **biến dạng nén**, khái niệm **giới hạn đàn hồi** và phát biểu – vận dụng chuẩn xác **Định luật Hooke** $F_{\text{đh}} = k\lvert \Delta l \rvert$.
> - Giải thích được bản chất **khối lượng riêng** $\rho$, **áp suất** $p = F/S$ và thiết lập công thức áp suất chất lỏng theo độ sâu $p = p_0 + \rho g h$.
> - Vận dụng nguyên lí **bình thông nhau** và **nguyên lí Pascal** để giải bài toán máy ép thủy lực và đo áp suất chất lỏng.

![Sơ đồ đồ thị Định luật Hooke biến dạng lò xo và áp suất chất lỏng theo độ sâu](/diagrams/physics/phys-10-ctst-3.svg)

### 2. Kiến thức cốt lõi & Bản chất vật lí

> **[Định nghĩa]** **Biến dạng đàn hồi** là sự thay đổi hình dạng, kích thước của vật rắn khi chịu ngoại lực và có khả năng khôi phục hoàn toàn hình dạng ban đầu sau khi thôi tác dụng lực (nếu chưa vượt quá **giới hạn đàn hồi**). Trong chất lỏng đứng yên, do các phân tử có thể trượt linh hoạt lên nhau nên chất lỏng truyền nguyên vẹn áp suất theo mọi phương và tạo ra **áp suất thủy tĩnh** tăng tuyến tính theo độ sâu.

#### 2.1. Biến dạng Vật rắn & Định luật Hooke

- Khi bị kéo dãn ($l > l_0$) hoặc bị nén ($l < l_0$), bên trong lò xo xuất hiện **lực đàn hồi $\vec{F}_{\text{đh}}$** ngược chiều với chiều biến dạng nhằm kéo lò xo về chiều dài tự nhiên $l_0$.
- Trong giới hạn đàn hồi, **độ lớn lực đàn hồi tỉ lệ thuận với độ biến dạng $\lvert \Delta l \rvert = \lvert l - l_0 \rvert$** (Định luật Hooke).

**Định luật Hooke về lực đàn hồi của lò xo:**
$$F_{\text{đh}} = k \lvert \Delta l \rvert = k \lvert l - l_0 \rvert$$

- Độ cứng $k$ ($\text{N/m}$) phụ thuộc vào **vật liệu** và **kích thước hình học** của lò xo (không phụ thuộc vào lực kéo hay độ biến dạng!). Trên đồ thị $(F_{\text{đh}}\text{–}\lvert \Delta l \rvert)$, đường biểu diễn là đoạn thẳng qua gốc tọa độ có độ dốc bằng $k$.

#### 2.2. Khối lượng riêng, Áp suất chất lỏng & Nguyên lí Pascal

**Khối lượng riêng và Áp suất bề mặt:**
$$\rho = \frac{m}{V} \qquad;\qquad p = \frac{F_{\perp}}{S}$$

**Áp suất chất lỏng ở độ sâu $h$ và Độ chênh lệch áp suất:**
$$p = p_0 + \rho g h \qquad;\qquad \Delta p = \rho g \Delta h$$

**Nguyên lí máy ép thủy lực (Định luật Pascal):**
$$\frac{F_1}{S_1} = \frac{F_2}{S_2} \iff \frac{F_2}{F_1} = \frac{S_2}{S_1} = \left(\frac{d_2}{d_1}\right)^2$$

| Đại lượng vật lí | Kí hiệu & Công thức | Đơn vị chuẩn SI & Quy đổi thông dụng |
| :--- | :--- | :--- |
| Độ cứng lò xo | $k = F_{\text{đh}} / \lvert \Delta l \rvert$ | $\text{N/m}$ (lưu ý đổi $\Delta l$ từ $\text{cm} \to \text{m}$) |
| Khối lượng riêng | $\rho = m / V$ | $\text{kg/m}^3$ ($1\text{ g/cm}^3 = 1000\text{ kg/m}^3$; nước $\rho = 1000\text{ kg/m}^3$) |
| Áp suất $p$ | $p = F_{\perp} / S$ | $\text{Pa} = \text{N/m}^2$; $1\text{ atm} \approx 1{,}013 \cdot 10^5\text{ Pa}$; $1\text{ bar} = 10^5\text{ Pa}$; $1\text{ mmHg} \approx 133{,}3\text{ Pa}$ |
| Áp suất thủy tĩnh | $\Delta p = \rho g h$ | Chỉ phụ thuộc $\rho, g$ và **độ sâu thẳng đứng $h$**, không phụ thuộc hình dạng bình! |
| Nguyên lí Pascal | $F_2 / F_1 = S_2 / S_1$ | Lợi bao nhiêu lần về lực ($F_2/F_1$) thì thiệt bấy nhiêu lần về đường đi ($h_1/h_2 = S_2/S_1$) |

> **[Công thức trọng tâm]**
> - **Treo vật nặng vào lò xo thẳng đứng:** Tại vị trí cân bằng, $F_{\text{đh}} = P \iff k\lvert l - l_0 \rvert = mg$. Nếu treo $2$ vật khác nhau $m_1, m_2$ cho chiều dài $l_1, l_2$ thì rút nhanh độ cứng $k = \frac{\lvert m_2 - m_1 \rvert g}{\lvert l_2 - l_1 \rvert}$ mà chưa cần biết $l_0$!
> - **Áp suất tại hai điểm cùng độ sâu trong cùng một chất lỏng đứng yên** luôn **bằng nhau**, bất kể hình dạng ống nối (cơ sở của **bình thông nhau** và ống chữ U đo khối lượng riêng chất lỏng không hòa tan: $\rho_1 h_1 = \rho_2 h_2$).
> - **Áp suất tuyệt đối vs Áp suất dư (áp suất riêng của cột chất lỏng):** Ở độ sâu $h$ dưới mặt thoáng tiếp xúc khí quyển ($p_0 \approx 1{,}013 \cdot 10^5\text{ Pa}$), áp suất tuyệt đối là $p = p_0 + \rho g h$; độ chênh lệch so với mặt thoáng là $\Delta p = \rho g h$.

### 3. Phân dạng bài tập & Phương pháp giải

#### Dạng 1: Bài toán Định luật Hooke tìm $k$, $l_0$, độ biến dạng và lực đàn hồi
- **Nhận diện:** Treo vật nặng vào lò xo thẳng đứng (hoặc ghép hai lần treo) để tìm $k$, $l_0$, $l$ hoặc khối lượng $m$.
- **Các bước giải:** **Bước 1:** Quy đổi mọi độ dài về mét ($\text{m}$) và khối lượng về $\text{kg}$ → **Bước 2:** Viết cân bằng lực $k(l - l_0) = mg$ (với kéo dãn) hoặc $k(l_0 - l) = mg$ (với nén) → **Bước 3:** Nếu có $2$ trạng thái, trừ hai phương trình để khử $l_0$ tìm ngay $k$, rồi thay lại tìm $l_0$.

#### Dạng 2: Tính áp suất thủy tĩnh & Bình thông nhau chứa hai chất lỏng
- **Nhận diện:** Tính áp suất ở độ sâu $h$ dưới nước/biển, hoặc đổ dầu vào một nhánh ống chữ U đang chứa nước.
- **Các bước giải:** **Bước 1:** Xác định đúng khối lượng riêng $\rho$ theo $\text{kg/m}^3$ và đọc kĩ đề hỏi **áp suất tuyệt đối** ($p_0 + \rho g h$) hay **độ chênh lệch áp suất** ($\rho g h$) → **Bước 2:** Với ống chữ U hai chất lỏng, chọn mặt phân cách thấp hơn làm mặt phẳng đẳng áp $AB$: $p_A = p_B \iff \rho_1 g h_1 = \rho_2 g h_2 \Rightarrow \rho_1 h_1 = \rho_2 h_2$.

#### Dạng 3: Bài toán Máy ép / Máy nâng thủy lực theo Nguyên lí Pascal
- **Nhận diện:** Pít-tông nhỏ diện tích $S_1$ (hoặc đường kính $d_1$) và pít-tông lớn $S_2$ (hoặc $d_2$).
- **Các bước giải:** **Bước 1:** Viết $\frac{F_2}{F_1} = \frac{S_2}{S_1} = \left(\frac{d_2}{d_1}\right)^2$ (khi lập tỉ số, $S_1, S_2$ chỉ cần cùng đơn vị như $\text{cm}^2$ là được!) → **Bước 2:** Khi tính **áp suất dầu** $\Delta p = \frac{F_1}{S_1}$, bắt buộc đổi $S_1$ sang $\text{m}^2$ ($1\text{ cm}^2 = 10^{-4}\text{ m}^2$)!

> **[Ví dụ minh họa]** Một tàu ngầm đang lặn ở độ sâu $h = 50\text{ m}$ dưới mặt nước biển. Biết khối lượng riêng nước biển là $\rho = 1030\text{ kg/m}^3$, áp suất khí quyển tại mặt biển là $p_0 = 1{,}01 \cdot 10^5\text{ Pa}$ và $g = 10\text{ m/s}^2$. Tính áp suất tuyệt đối tác dụng lên vỏ tàu ngầm.
> - **Bước 1 (Tính áp suất do cột nước biển gây ra):** $\Delta p = \rho g h = 1030 \cdot 10 \cdot 50 = 515\,000\text{ Pa} = 5{,}15 \cdot 10^5\text{ Pa}$.
> - **Bước 2 (Cộng thêm áp suất khí quyển $p_0$):** $p = p_0 + \Delta p = 1{,}01 \cdot 10^5 + 5{,}15 \cdot 10^5 = 6{,}16 \cdot 10^5\text{ Pa} \approx 6{,}1\text{ atm}$.
> - **Nhận xét thực tế:** Cứ lặn sâu thêm khoảng $10\text{ m}$ nước, áp suất lại tăng thêm xấp xỉ $1\text{ atm}$ ($\approx 10^5\text{ Pa}$)!

### 4. Bẫy đề thi, Mẹo giải nhanh & Ứng dụng thực tế

> **[Bẫy & Sai lầm thường gặp]**
> - **Bẫy 1 (Thay chiều dài $l$ thay vì độ biến dạng $\Delta l$ vào Định luật Hooke):** Lò xo dài tự nhiên $20\text{ cm}$, bị kéo dài thành $25\text{ cm}$ thì $\Delta l = 5\text{ cm} = 0{,}05\text{ m}$, KHÔNG phải $25\text{ cm}$!
> - **Bẫy 2 (Đổi nhầm $\text{cm}^2 \to \text{m}^2$):** $1\text{ cm}^2 = 10^{-4}\text{ m}^2$ (chia cho $10\,000$, không phải chia $100$!). Tương tự $1\text{ g/cm}^3 = 1000\text{ kg/m}^3$.
> - **Bẫy 3 (Quên bình phương tỉ số đường kính trong máy thủy lực):** Đường kính pít-tông lớn gấp $5$ lần đường kính pít-tông nhỏ thì diện tích và lực nâng tăng gấp **$25$ lần** ($5^2$), không phải $5$ lần!
> - **Bẫy 4 (Nghĩ bình rộng hơn ở cùng độ sâu có áp suất lớn hơn):** Nghịch lí thủy tĩnh cho thấy áp suất ở đáy chỉ phụ thuộc độ sâu $h$ và $\rho$, hoàn toàn độc lập với thể tích hay diện tích mặt thoáng của bình chứa!

> **[Mẹo giải nhanh]**
> - **Quy tắc $10\text{ m}$ nước $\approx 1\text{ atm}$:** Dùng để ước lượng nhanh kiểm tra kết quả áp suất dưới nước ($\rho = 1000, g = 10 \Rightarrow \Delta p = 10^4 h\text{ Pa}$: sâu $10\text{ m}$ tăng $10^5\text{ Pa} = 100\text{ kPa}$).
> - **Đọc nhanh độ cứng từ đồ thị $(F\text{–}l)$:** Nếu đồ thị biểu diễn lực theo **chiều dài $l$** (không phải $\Delta l$), giao điểm với trục hoành ($F = 0$) chính là **chiều dài tự nhiên $l_0$**, còn hệ số góc $\frac{\Delta F}{\Delta l}$ chính là **độ cứng $k$**!
> - **Định luật bảo toàn công trong máy thủy lực:** $F_1 h_1 = F_2 h_2 \Rightarrow$ muốn pít-tông lớn nâng lên $1\text{ cm}$ với tỉ số diện tích $40$, pít-tông nhỏ phải ấn xuống tổng cộng $40\text{ cm}$.

> **[Ứng dụng thực tế]** Hệ thống giảm xóc lò xo trên ô tô – xe máy và lực kế lò xo khai thác trực tiếp Định luật Hooke; chân đập thủy điện luôn được xây **dày hơn rất nhiều** so với đỉnh đập để chịu áp suất nước cực đại ở đáy ($p \propto h$); hệ thống phanh dầu ô tô, kích nâng xe gara và ghế nha khoa đều ứng dụng nguyên lí Pascal khuếch đại lực nhẹ nhàng, chính xác.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Treo quả nặng vào lò xo theo Định luật Hooke (Vật lí 10)",
                "prompt_markdown": r"Một lò xo nhẹ có chiều dài tự nhiên $l_0 = 20\text{ cm}$ và độ cứng $k = 100\text{ N/m}$, treo thẳng đứng. Lấy $g = 10\text{ m/s}^2$ và giả sử lò xo luôn trong giới hạn đàn hồi. (a) Tính chiều dài lò xo khi treo quả nặng $m_1 = 500\text{ g}$. (b) Cần treo thêm bao nhiêu gam để lò xo có chiều dài $l_2 = 28\text{ cm}$?",
                "hint_markdown": r"Tại vị trí cân bằng $k\Delta l = mg$. Đổi khối lượng sang $\text{kg}$ và độ biến dạng sang $\text{m}$.",
                "solution_markdown": r"""**a) Khi treo quả nặng $m_1 = 500\text{ g} = 0{,}5\text{ kg}$:**
Ở vị trí cân bằng, lực đàn hồi cân bằng với trọng lực:
$$k\Delta l_1 = m_1 g \Rightarrow \Delta l_1 = \frac{0{,}5 \cdot 10}{100} = 0{,}05\text{ m} = 5\text{ cm}.$$
Chiều dài lò xo khi đó: $l_1 = l_0 + \Delta l_1 = 20 + 5 = 25\text{ cm}$.

**b) Để lò xo dài $l_2 = 28\text{ cm}$:**
Độ dãn của lò xo là $\Delta l_2 = l_2 - l_0 = 28 - 20 = 8\text{ cm} = 0{,}08\text{ m}$.
Tổng khối lượng cần treo:
$$m_2 = \frac{k\Delta l_2}{g} = \frac{100 \cdot 0{,}08}{10} = 0{,}8\text{ kg} = 800\text{ g}.$$
Vậy khối lượng cần treo thêm là: $\Delta m = m_2 - m_1 = 800 - 500 = 300\text{ g}$.""",
            },
            {
                "source_label": "Thông hiểu · Xác định độ cứng và chiều dài tự nhiên của lò xo (Vật lí 10)",
                "prompt_markdown": r"Treo một lò xo nhẹ thẳng đứng. Khi móc vào đầu dưới vật nặng khối lượng $m_1 = 200\text{ g}$ thì lò xo dài $l_1 = 24\text{ cm}$; khi thay bằng vật nặng $m_2 = 500\text{ g}$ thì lò xo dài $l_2 = 30\text{ cm}$ (lấy $g = 10\text{ m/s}^2$, các biến dạng đều trong giới hạn đàn hồi). Tìm độ cứng $k$ và chiều dài tự nhiên $l_0$ của lò xo.",
                "hint_markdown": r"Lập hệ hai phương trình $k(l_1 - l_0) = m_1 g$ và $k(l_2 - l_0) = m_2 g$, trừ vế theo vế để khử $l_0$ và tìm $k$.",
                "solution_markdown": r"""**Bước 1. Lập hệ phương trình cân bằng ở hai trạng thái:**
$$k(l_1 - l_0) = m_1 g \qquad;\qquad k(l_2 - l_0) = m_2 g.$$

**Bước 2. Trừ hai phương trình để tìm độ cứng $k$:**
$$k(l_2 - l_1) = (m_2 - m_1)g \Rightarrow k = \frac{(0{,}5 - 0{,}2) \cdot 10}{0{,}30 - 0{,}24} = \frac{3}{0{,}06} = 50\text{ N/m}.$$

**Bước 3. Tìm chiều dài tự nhiên $l_0$:**
Độ dãn khi treo vật $m_1$: $\Delta l_1 = \frac{m_1 g}{k} = \frac{0{,}2 \cdot 10}{50} = 0{,}04\text{ m} = 4\text{ cm}$.
Suy ra chiều dài tự nhiên của lò xo: $l_0 = l_1 - \Delta l_1 = 24 - 4 = 20\text{ cm}$.""",
            },
            {
                "source_label": "Vận dụng · Máy nâng ô tô thủy lực theo Nguyên lí Pascal (Vật lí 10)",
                "prompt_markdown": r"Một máy nâng ô tô thủy lực trong xưởng sửa chữa có pít-tông nhỏ diện tích $S_1 = 20\text{ cm}^2$ và pít-tông lớn diện tích $S_2 = 800\text{ cm}^2$. Để nâng đều một chiếc ô tô có trọng lượng $P = 16\,000\text{ N}$ đặt trên pít-tông lớn (bỏ qua ma sát và khối lượng các pít-tông), hãy tính lực nhấn tối thiểu $F_1$ tác dụng lên pít-tông nhỏ và áp suất tăng thêm trong dầu thủy lực.",
                "hint_markdown": r"Áp dụng $\frac{F_1}{S_1} = \frac{F_2}{S_2}$ với $F_2 = P$; khi tính áp suất $\Delta p = \frac{F_1}{S_1}$ nhớ đổi $S_1 = 20 \cdot 10^{-4}\text{ m}^2$.",
                "solution_markdown": r"""**Bước 1. Lực nhấn tối thiểu lên pít-tông nhỏ:**
Theo nguyên lí Pascal:
$$\frac{F_1}{S_1} = \frac{F_2}{S_2} \Rightarrow F_1 = P \cdot \frac{S_1}{S_2} = 16\,000 \cdot \frac{20}{800} = 400\text{ N}.$$
Nhận xét: Hệ thống khuếch đại lực lên $40$ lần!

**Bước 2. Áp suất tăng thêm trong chất lỏng thủy lực:**
Đổi $S_1 = 20\text{ cm}^2 = 20 \cdot 10^{-4}\text{ m}^2 = 2 \cdot 10^{-3}\text{ m}^2$:
$$\Delta p = \frac{F_1}{S_1} = \frac{400}{2 \cdot 10^{-3}} = 2 \cdot 10^5\text{ Pa} = 200\text{ kPa}.$$""",
            },
        ],
        "quiz": [
            _mc(
                r"Theo Định luật Hooke, trong giới hạn đàn hồi, độ lớn lực đàn hồi của lò xo tỉ lệ thuận với đại lượng nào?",
                [
                    r"Chiều dài toàn phần $l$ của lò xo",
                    r"Độ biến dạng $\lvert \Delta l \rvert = \lvert l - l_0 \rvert$ của lò xo",
                    r"Bình phương độ biến dạng $(\Delta l)^2$",
                    r"Khối lượng riêng của dây làm lò xo",
                ],
                1,
                r"Định luật Hooke: $F_{\text{đh}} = k\lvert \Delta l \rvert$, tỉ lệ thuận với độ biến dạng so với chiều dài tự nhiên $l_0$.",
            ),
            _mc(
                r"Độ cứng $k$ của một lò xo phụ thuộc vào yếu tố nào sau đây?",
                [
                    r"Độ lớn của ngoại lực kéo dãn lò xo",
                    r"Vật liệu chế tạo và kích thước hình học của lò xo",
                    r"Khối lượng quả nặng treo vào lò xo",
                    r"Gia tốc trọng trường tại nơi đặt lò xo",
                ],
                1,
                r"Độ cứng $k$ là đặc trưng nội tại của lò xo, chỉ phụ thuộc vào bản chất vật liệu và kích thước hình học (chiều dài, tiết diện dây, số vòng).",
            ),
            _mc(
                r"Áp suất do một cột chất lỏng đứng yên có khối lượng riêng $\rho$ gây ra tại điểm ở độ sâu $h$ so với mặt thoáng phụ thuộc vào những yếu tố nào?",
                [
                    r"Khối lượng riêng $\rho$, gia tốc trọng trường $g$ và độ sâu thẳng đứng $h$",
                    r"Hình dạng bình chứa và thể tích tổng cộng của chất lỏng",
                    r"Diện tích đáy bình chứa chất lỏng",
                    r"Chỉ phụ thuộc độ sâu $h$, không phụ thuộc bản chất chất lỏng",
                ],
                0,
                r"Công thức độ chênh lệch áp suất thủy tĩnh $\Delta p = \rho g h$ chỉ phụ thuộc vào $\rho, g$ và độ sâu thẳng đứng $h$.",
            ),
            _mc(
                r"Trong một máy ép thủy lực, đường kính của pít-tông lớn gấp $4$ lần đường kính của pít-tông nhỏ ($d_2 = 4d_1$). Nếu tác dụng lực $F_1 = 50\text{ N}$ lên pít-tông nhỏ thì lực nâng trên pít-tông lớn (bỏ qua ma sát) bằng:",
                [r"$200\text{ N}$", r"$400\text{ N}$", r"$800\text{ N}$", r"$1600\text{ N}$"],
                2,
                r"Theo nguyên lí Pascal: $F_2 = F_1 \cdot \frac{S_2}{S_1} = F_1 \cdot \left(\frac{d_2}{d_1}\right)^2 = 50 \cdot 4^2 = 800\text{ N}$.",
            ),
            _tf(
                r"Một bình hình trụ chứa nước ngọt có khối lượng riêng $\rho = 1000\text{ kg/m}^3$, chiều cao cột nước là $h = 2\text{ m}$, mặt thoáng tiếp xúc với khí quyển có áp suất $p_0 = 10^5\text{ Pa}$ (lấy $g = 10\text{ m/s}^2$). Xét các nhận định sau:",
                [
                    r"Độ chênh lệch áp suất giữa đáy bình và mặt thoáng nước là $20\,000\text{ Pa}$.",
                    r"Áp suất tuyệt đối tại đáy bình bằng $1{,}2 \cdot 10^5\text{ Pa}$.",
                    r"Nếu thay nước bằng dầu ăn có khối lượng riêng $\rho_{\text{dầu}} = 800\text{ kg/m}^3$ với cùng chiều cao $2\text{ m}$ thì áp suất tại đáy bình tăng lên.",
                    r"Mọi điểm nằm trên cùng một mặt phẳng nằm ngang trong lòng nước đều có cùng áp suất.",
                ],
                [True, True, False, True],
                r"a) Đúng: $\Delta p = \rho g h = 1000 \cdot 10 \cdot 2 = 20\,000\text{ Pa}$. b) Đúng: $p = 10^5 + 2\cdot 10^4 = 1{,}2 \cdot 10^5\text{ Pa}$. c) Sai: $\rho_{\text{dầu}} < \rho_{\text{nước}}$ nên áp suất đáy **giảm** xuống. d) Đúng: mặt phẳng ngang trong chất lỏng đồng chất đứng yên là mặt đẳng áp.",
            ),
            _sa(
                r"Một lò xo có độ cứng $k = 150\text{ N/m}$ bị kéo dãn một đoạn $\Delta l = 4\text{ cm}$ trong giới hạn đàn hồi. Độ lớn lực đàn hồi của lò xo bằng bao nhiêu $\text{N}$?",
                ["6", "6,0", "6.0"],
                6.0,
                r"Đổi $\Delta l = 4\text{ cm} = 0{,}04\text{ m}$. Theo Định luật Hooke: $F_{\text{đh}} = k\Delta l = 150 \cdot 0{,}04 = 6\text{ N}$.",
                unit="N",
            ),
            _sa(
                r"Tính độ chênh lệch áp suất chất lỏng giữa đáy một bể bơi sâu $h = 2{,}5\text{ m}$ và mặt thoáng nước (cho $\rho = 1000\text{ kg/m}^3$, $g = 10\text{ m/s}^2$), kết quả theo đơn vị $\text{kPa}$.",
                ["25", "25,0", "25.0"],
                25.0,
                r"Độ chênh lệch áp suất $\Delta p = \rho g h = 1000 \cdot 10 \cdot 2{,}5 = 25\,000\text{ Pa} = 25\text{ kPa}$.",
                unit="kPa",
            ),
        ],
    },

    # =========================================================================
    # VẬT LÍ LỚP 12 — CHƯƠNG I: VẬT LÍ NHIỆT
    # =========================================================================
    {
        "id": "phys-12-kntt-1",
        "subject_id": "physics",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương I: Vật lí nhiệt",
        "title": "Mô hình động học phân tử, Nội năng & Định luật I Nhiệt động lực học",
        "summary": "Cấu trúc phân tử 3 thể rắn – lỏng – khí, chuyển động nhiệt, khái niệm nội năng U, hai cách làm biến đổi nội năng (thực hiện công và truyền nhiệt), Định luật I Nhiệt động lực học ΔU = A + Q và quy ước dấu.",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1201,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Sau bài học này, học sinh nắm vững và vận dụng được:
> - Sử dụng **mô hình động học phân tử** để giải thích cấu trúc, khoảng cách, lực tương tác và đặc điểm chuyển động nhiệt của phân tử ở ba thể rắn, lỏng, khí cũng như các quá trình chuyển thể.
> - Định nghĩa chính xác **nội năng $U$** của một vật; phân biệt rõ hai cách làm biến đổi nội năng là **thực hiện công** và **truyền nhiệt**.
> - Phát biểu và áp dụng chuẩn xác **Định luật I Nhiệt động lực học** $\Delta U = A + Q$ kèm **quy ước dấu SGK GDPT 2018** để giải bài toán xi-lanh khí và hiệu suất động cơ nhiệt.

![Sơ đồ mô hình động học phân tử 3 thể rắn – lỏng – khí và quy ước dấu Định luật I Nhiệt động lực học](/diagrams/physics/phys-12-kntt-1.svg)

### 2. Kiến thức cốt lõi & Bản chất vật lí

> **[Định nghĩa]** **Mô hình động học phân tử về cấu tạo chất** gồm $3$ luận điểm: (1) Vật chất được cấu tạo từ các hạt riêng biệt gọi là phân tử; (2) Các phân tử chuyển động nhiệt không ngừng, nhiệt độ càng cao thì chuyển động càng nhanh; (3) Giữa các phân tử có đồng thời lực hút và lực đẩy (lực liên kết phân tử). **Nội năng $U$** của vật là tổng **động năng chuyển động nhiệt** và **thế năng tương tác** của tất cả các phân tử cấu tạo nên vật, nên $U$ phụ thuộc vào **nhiệt độ $T$** và **thể tích $V$** của vật.

#### 2.1. So sánh Ba thể Rắn – Lỏng – Khí theo Mô hình Động học Phân tử

| Đặc điểm cấu trúc vi mô | Thể rắn (kết tinh) | Thể lỏng | Thể khí |
| :--- | :--- | :--- | :--- |
| Khoảng cách giữa các phân tử | Rất gần nhau (cỡ kích thước phân tử) | Lớn hơn thể rắn đôi chút | Rất lớn so với kích thước phân tử |
| Lực tương tác phân tử | Rất mạnh, giữ phân tử thành mạng tinh thể | Trung bình (yếu hơn rắn, mạnh hơn khí) | Rất yếu (gần như bằng $0$ với khí lí tưởng) |
| Chuyển động nhiệt phân tử | Chỉ dao động quanh vị trí cân bằng cố định | Dao động quanh VTCB di chuyển được (trượt lên nhau) | Chuyển động hỗn loạn hoàn toàn tự do, va chạm liên tục |
| Hình dạng & Thể tích | Hình dạng và thể tích **xác định** | Thể tích xác định, hình dạng **theo bình chứa** | Không có hình dạng và thể tích riêng (chiếm toàn bộ bình) |

#### 2.2. Hai cách làm biến đổi Nội năng & Định luật I Nhiệt động lực học

- **Thực hiện công:** Có sự chuyển hóa trực tiếp giữa cơ năng (hoặc điện năng) và nội năng (VD: cọ xát hai bàn tay, nén khí nhanh trong bơm xe đạp làm ống bơm nóng lên).
- **Truyền nhiệt:** Nhiệt năng tự truyền từ vật có nhiệt độ cao sang vật có nhiệt độ thấp mà không có sự thực hiện công (gồm dẫn nhiệt, đối lưu, bức xạ nhiệt). Số đo phần nội năng trao đổi trong quá trình truyền nhiệt là **nhiệt lượng $Q$**.

**Định luật I Nhiệt động lực học (Bảo toàn năng lượng cho quá trình nhiệt):**
$$\Delta U = A + Q$$

**Công của khối khí khi dãn nở hoặc bị nén đẳng áp ở áp suất $p$:**
$$A = -p\,\Delta V = -p(V_2 - V_1)$$

**Hiệu suất động cơ nhiệt & Giới hạn Carnot lí tưởng:**
$$H = \frac{\lvert A \rvert}{Q_1} = \frac{Q_1 - Q_2}{Q_1} \le H_{\max} = 1 - \frac{T_2}{T_1}$$

| Đại lượng | Dấu DƯƠNG ($> 0$) | Dấu ÂM ($< 0$) | Bằng KHÔNG ($= 0$) |
| :--- | :--- | :--- | :--- |
| Nhiệt lượng $Q$ | Hệ **nhận** nhiệt lượng từ ngoài | Hệ **truyền (tỏa)** nhiệt lượng ra ngoài | Quá trình **đoạn nhiệt** (cách nhiệt hoàn toàn) |
| Công cơ học $A$ | Hệ **nhận công** (khí bị **nén**, $V_2 < V_1$) | Hệ **thực hiện công** (khí **dãn nở**, $V_2 > V_1$) | Quá trình **đẳng tích** ($V = \text{const}$) |
| Độ biến thiên $\Delta U$ | Nội năng của hệ **tăng** | Nội năng của hệ **giảm** | Quá trình **đẳng nhiệt của khí lí tưởng** hoặc **chu trình kín** |

> **[Công thức trọng tâm]**
> - **Quy tắc nhớ dấu siêu gọn "Vào Dương – Ra Âm":** Năng lượng đi **VÀO** hệ (nhận nhiệt $Q > 0$, nhận công/bị nén $A > 0$) mang dấu **DƯƠNG (+)**; năng lượng đi **RA** khỏi hệ (tỏa nhiệt $Q < 0$, sinh công/dãn nở $A < 0$) mang dấu **ÂM (−)**!
> - **Nội năng của khí lí tưởng:** Vì bỏ qua thế năng tương tác phân tử, nội năng của một khối khí lí tưởng **chỉ phụ thuộc vào nhiệt độ tuyệt đối $T$** (không phụ thuộc thể tích $V$!). Do đó với khí lí tưởng: đẳng nhiệt ($\Delta T = 0$) $\Rightarrow \Delta U = 0 \Rightarrow Q = -A$.
> - **Đơn vị $T_1, T_2$ trong hiệu suất cực đại $H_{\max} = 1 - \frac{T_2}{T_1}$:** Bắt buộc dùng nhiệt độ tuyệt đối **Kelvin ($\text{K}$)**!

### 3. Phân dạng bài tập & Phương pháp giải

#### Dạng 1: Vận dụng Định luật I Nhiệt động lực học $\Delta U = A + Q$
- **Nhận diện:** Cho các thông tin khí nhận/tỏa nhiệt lượng, dãn nở/bị nén (hoặc cho $p, \Delta V$), yêu cầu tìm $\Delta U$, $A$ hoặc $Q$.
- **Các bước giải:** **Bước 1:** Xác định đúng dấu của $Q$ và $A$ theo quy tắc *Vào Dương – Ra Âm* → **Bước 2:** Nếu khí dãn/nén đẳng áp, đổi $\Delta V$ từ lít sang $\text{m}^3$ ($1\text{ lít} = 10^{-3}\text{ m}^3$) để tính $\lvert A \rvert = p\lvert \Delta V \rvert$ (nhớ gắn dấu trừ khi dãn nở!) → **Bước 3:** Thay vào $\Delta U = A + Q$ và kết luận nội năng tăng ($\Delta U > 0$) hay giảm ($\Delta U < 0$).

#### Dạng 2: Chuyển hóa Cơ năng thành Nội năng (ma sát, rơi va chạm mềm, đạn xuyên gỗ)
- **Nhận diện:** Vật rơi xuống đất, ô tô phanh dừng hoặc viên đạn xuyên vào bia làm nóng vật.
- **Các bước giải:** **Bước 1:** Tính độ giảm cơ năng $\Delta W = W_1 - W_2$ → **Bước 2:** Xác định tỉ lệ phần trăm $k$ chuyển thành nội năng của riêng vật khảo sát ($\Delta U = k\Delta W$) → **Bước 3:** Kết hợp $\Delta U = mc\Delta t$ để suy ra độ tăng nhiệt độ $\Delta t$.

#### Dạng 3: Hiệu suất Động cơ nhiệt & Định luật II Nhiệt động lực học
- **Nhận diện:** Động cơ nhiệt nhận nhiệt $Q_1$ từ nguồn nóng $T_1$, sinh công $A$, nhả $Q_2$ cho nguồn lạnh $T_2$.
- **Các bước giải:** **Bước 1:** Áp dụng bảo toàn năng lượng cho một chu trình ($\Delta U = 0$): $\lvert A \rvert = Q_1 - Q_2$ → **Bước 2:** Tính hiệu suất thực tế $H = \frac{\lvert A \rvert}{Q_1}\cdot 100\%$ → **Bước 3:** Đổi $t_1, t_2$ sang $\text{K}$ để so sánh với giới hạn Carnot $H_{\max} = 1 - \frac{T_2}{T_1}$ (mọi động cơ nhiệt có $H > H_{\max}$ đều bất khả thi!).

> **[Ví dụ minh họa]** Người ta cung cấp nhiệt lượng $Q = 1500\text{ J}$ cho một khối khí đựng trong xi-lanh đặt nằm ngang. Khí nở ra đẩy pít-tông dịch chuyển và thực hiện một công có độ lớn $900\text{ J}$. Tính độ biến thiên nội năng của khối khí.
> - **Bước 1 (Xác định dấu của $Q$ và $A$):** Khí **nhận** nhiệt nên $Q = +1500\text{ J}$; khí nở ra **thực hiện công** (năng lượng đi ra khỏi khí) nên $A = -900\text{ J}$.
> - **Bước 2 (Áp dụng Định luật I Nhiệt động lực học):** $\Delta U = A + Q = -900 + 1500 = +600\text{ J}$.
> - **Bước 3 (Kết luận):** Nội năng của khối khí **tăng thêm $600\text{ J}$**.

### 4. Bẫy đề thi, Mẹo giải nhanh & Ứng dụng thực tế

> **[Bẫy & Sai lầm thường gặp]**
> - **Bẫy 1 (Đảo nhầm dấu công $A$ giữa sách Việt Nam và sách quốc tế):** Trong chương trình GDPT 2018, công thức viết là $\Delta U = A + Q$ với $A$ là công **khí nhận được** ($A > 0$ khi bị nén, $A < 0$ khi khí dãn nở sinh công). Đừng nhầm với công thức $\Delta U = Q - W$ của một số tài liệu nước ngoài!
> - **Bẫy 2 (Tưởng nhiệt độ không đổi thì nội năng luôn không đổi):** Điều đó chỉ đúng cho **khí lí tưởng**! Khi nước đá đang nóng chảy ở $0^\circ\text{C}$ hay nước đang sôi ở $100^\circ\text{C}$, **nhiệt độ không đổi** (động năng phân tử không đổi) nhưng vật nhận nhiệt làm phá vỡ liên kết nên **thế năng phân tử tăng → nội năng $U$ vẫn tăng mạnh**!
> - **Bẫy 3 (Quên đổi đơn vị lít sang $\text{m}^3$ khi tính công $p\Delta V$):** Nếu $p$ tính theo $\text{Pa}$ và $\Delta V$ để nguyên $\text{lít}$ thì kết quả sẽ sai lệch gấp $1000$ lần ($1\text{ Pa}\cdot\text{m}^3 = 1\text{ J}$, còn $1\text{ Pa}\cdot\text{lít} = 10^{-3}\text{ J}$).

> **[Mẹo giải nhanh]**
> - **Kiểm tra nhanh quá trình đặc biệt của khí lí tưởng:** Đẳng tích ($\Delta V = 0 \Rightarrow A = 0, \Delta U = Q$); Đẳng nhiệt ($\Delta T = 0 \Rightarrow \Delta U = 0, Q = -A$); Đoạn nhiệt ($Q = 0 \Rightarrow \Delta U = A$, nên nén đoạn nhiệt làm khí nóng lên đột ngột!).
> - **Nhớ quy đổi áp suất – thể tích tiện lợi:** $1\text{ atm}\cdot\text{lít} \approx 101{,}3\text{ J}$; $1\text{ bar}\cdot\text{lít} = 100\text{ J}$.
> - **Chu trình kín ($\Delta U_{\text{chu trình}} = 0$):** Sau một vòng khép kín trở lại trạng thái ban đầu, tổng độ biến thiên nội năng luôn bằng $0$, nên tổng nhiệt nhận được bằng tổng công sinh ra!

> **[Ứng dụng thực tế]** Động cơ đốt trong $4$ kì của ô tô – xe máy vận hành chính bằng Định luật I Nhiệt động lực học: kì nén (nén nhanh khí làm tăng nhiệt độ và nội năng) → kì nổ (đốt nhiên liệu cung cấp $Q$ làm khí dãn nở sinh công quay trục khuỷu); máy điều hòa không khí và tủ lạnh dùng máy nén khí kết hợp van tiết lưu (dãn nở đoạn nhiệt làm giảm mạnh nội năng và hạ nhiệt độ môi chất lạnh) để bơm nhiệt từ trong phòng ra ngoài.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Khí dãn nở đẳng áp theo Định luật I NĐLH (Vật lí 12)",
                "prompt_markdown": r"Một lượng khí đựng trong xi-lanh có pít-tông di động. Truyền cho khí nhiệt lượng $Q = 1200\text{ J}$ làm khí nở đẳng áp ở áp suất không đổi $p = 2 \cdot 10^5\text{ Pa}$ và thể tích tăng thêm $\Delta V = 2\text{ lít}$. Tính công mà khối khí thực hiện và độ biến thiên nội năng $\Delta U$ của khối khí.",
                "hint_markdown": r"Đổi $\Delta V = 2\text{ lít} = 2 \cdot 10^{-3}\text{ m}^3$. Vì khí nở ra sinh công nên $A = -p\Delta V < 0$, rồi thay vào $\Delta U = A + Q$.",
                "solution_markdown": r"""**Bước 1. Đổi đơn vị và tính công khối khí thực hiện:**
Đổi $\Delta V = 2\text{ lít} = 2 \cdot 10^{-3}\text{ m}^3$.
Độ lớn công khối khí thực hiện khi đẩy pít-tông:
$$\lvert A \rvert = p\,\Delta V = 2 \cdot 10^5 \cdot 2 \cdot 10^{-3} = 400\text{ J}.$$
Vì khí dãn nở (thực hiện công) nên theo quy ước dấu: $A = -400\text{ J}$.

**Bước 2. Độ biến thiên nội năng của khối khí:**
Khí nhận nhiệt lượng nên $Q = +1200\text{ J}$. Áp dụng Định luật I Nhiệt động lực học:
$$\Delta U = A + Q = -400 + 1200 = +800\text{ J}.$$
Vậy nội năng của khối khí tăng thêm $800\text{ J}$.""",
            },
            {
                "source_label": "Thông hiểu · Nén khí có truyền nhiệt ra môi trường (Vật lí 12)",
                "prompt_markdown": r"Người ta dùng pít-tông nén một khối khí trong xi-lanh bằng cách thực hiện lên khí một công có độ lớn $600\text{ J}$. Trong quá trình nén, khối khí truyền ra môi trường xung quanh một nhiệt lượng $150\text{ J}$. Xác định dấu của $A, Q$ và tính độ biến thiên nội năng của khối khí; hỏi nhiệt độ của khối khí (coi là khí lí tưởng) tăng hay giảm?",
                "hint_markdown": r"Khí nhận công ($A > 0$) và tỏa nhiệt ra ngoài ($Q < 0$). Áp dụng $\Delta U = A + Q$ và liên hệ với nhiệt độ khí lí tưởng.",
                "solution_markdown": r"""**Bước 1. Xác định dấu theo quy tắc "Vào Dương – Ra Âm":**
- Khí nhận công từ ngoài: $A = +600\text{ J}$.
- Khí truyền (tỏa) nhiệt ra môi trường: $Q = -150\text{ J}$.

**Bước 2. Tính độ biến thiên nội năng:**
$$\Delta U = A + Q = +600 + (-150) = +450\text{ J}.$$

**Bước 3. Kết luận về nhiệt độ:**
Vì $\Delta U > 0$, nội năng của khối khí lí tưởng tăng thêm $450\text{ J}$, suy ra **nhiệt độ của khối khí tăng lên**.""",
            },
            {
                "source_label": "Vận dụng · Hiệu suất động cơ nhiệt và giới hạn Carnot (Vật lí 12)",
                "prompt_markdown": r"Một động cơ nhiệt trong mỗi chu trình nhận từ nguồn nóng (nhiệt độ $t_1 = 327^\circ\text{C}$) một nhiệt lượng $Q_1 = 2500\text{ J}$, thực hiện công cơ học $\lvert A \rvert = 750\text{ J}$ và nhả nhiệt $Q_2$ cho nguồn lạnh ở nhiệt độ $t_2 = 27^\circ\text{C}$. Tính nhiệt lượng $Q_2$ tỏa ra nguồn lạnh, hiệu suất thực tế $H$ của động cơ và so sánh với hiệu suất lí tưởng cực đại $H_{\max}$ giữa hai nguồn nhiệt này.",
                "hint_markdown": r"Trong một chu trình $\Delta U = 0 \Rightarrow Q_2 = Q_1 - \lvert A \rvert$. Đổi nhiệt độ sang Kelvin ($T = t + 273$) để tính $H_{\max} = 1 - T_2/T_1$.",
                "solution_markdown": r"""**Bước 1. Nhiệt lượng tỏa cho nguồn lạnh trong mỗi chu trình:**
$$Q_2 = Q_1 - \lvert A \rvert = 2500 - 750 = 1750\text{ J}.$$

**Bước 2. Hiệu suất thực tế của động cơ:**
$$H = \frac{\lvert A \rvert}{Q_1} \cdot 100\% = \frac{750}{2500} \cdot 100\% = 30\%.$$

**Bước 3. Hiệu suất cực đại lí tưởng (Carnot):**
Đổi nhiệt độ tuyệt đối: $T_1 = 327 + 273 = 600\text{ K}$; $T_2 = 27 + 273 = 300\text{ K}$.
$$H_{\max} = \left(1 - \frac{T_2}{T_1}\right) \cdot 100\% = \left(1 - \frac{300}{600}\right) \cdot 100\% = 50\%.$$
Như vậy hiệu suất thực tế $H = 30\% < H_{\max} = 50\%$, hoàn toàn phù hợp với các định luật Nhiệt động lực học.""",
            },
        ],
        "quiz": [
            _mc(
                r"Nội năng của một vật là:",
                [
                    r"Tổng động năng và thế năng cơ học của vật trong trọng trường",
                    r"Tổng động năng và thế năng tương tác của tất cả các phân tử cấu tạo nên vật",
                    r"Nhiệt lượng mà vật nhận được khi đun nóng",
                    r"Chỉ bao gồm động năng chuyển động nhiệt của các phân tử",
                ],
                1,
                r"Theo định nghĩa, nội năng $U$ là tổng động năng chuyển động nhiệt và thế năng tương tác của toàn bộ các phân tử cấu tạo nên vật.",
            ),
            _mc(
                r"Trong hệ thức Định luật I Nhiệt động lực học $\Delta U = A + Q$, trường hợp $Q > 0$ và $A < 0$ diễn tả quá trình nào?",
                [
                    r"Hệ nhận nhiệt lượng và nhận công",
                    r"Hệ truyền nhiệt lượng và thực hiện công",
                    r"Hệ nhận nhiệt lượng và thực hiện công",
                    r"Hệ truyền nhiệt lượng và nhận công",
                ],
                2,
                r"Theo quy ước dấu chuẩn: $Q > 0$ là hệ nhận nhiệt, $A < 0$ là hệ thực hiện công (sinh công ra bên ngoài).",
            ),
            _mc(
                r"Khi một khối nước đá đang tan chảy ở nhiệt độ không đổi $0^\circ\text{C}$, phát biểu nào sau đây về nội năng của khối nước đá là **đúng**?",
                [
                    r"Nội năng không đổi vì nhiệt độ không đổi",
                    r"Nội năng tăng lên vì hệ nhận nhiệt làm tăng thế năng tương tác phân tử",
                    r"Nội năng giảm vì cấu trúc mạng tinh thể bị phá vỡ",
                    r"Nội năng bằng $0$ tại $0^\circ\text{C}$",
                ],
                1,
                r"Trong quá trình nóng chảy, nhiệt độ không đổi nên động năng trung bình không đổi, nhưng nhiệt lượng cung cấp dùng để phá vỡ liên kết làm tăng thế năng phân tử nên nội năng $U$ tăng.",
            ),
            _mc(
                r"Xét cấu trúc vi mô theo mô hình động học phân tử, đặc điểm nào sau đây là của **chất rắn kết tinh**?",
                [
                    r"Các phân tử chuyển động hỗn loạn hoàn toàn tự do, chiếm đầy bình chứa",
                    r"Các phân tử ở rất gần nhau, lực liên kết mạnh, chỉ dao động quanh vị trí cân bằng cố định",
                    r"Các phân tử có thể trượt tự do lên nhau nên không có hình dạng riêng",
                    r"Không tồn tại lực tương tác giữa các phân tử",
                ],
                1,
                r"Ở thể rắn kết tinh, lực liên kết phân tử rất mạnh giữ các hạt dao động quanh các nút mạng cố định, tạo nên hình dạng và thể tích xác định.",
            ),
            _tf(
                r"Một lượng khí lí tưởng đựng trong xi-lanh kín có pít-tông di chuyển không ma sát. Khối khí nhận nhiệt lượng $2000\text{ J}$, dãn nở đẳng áp ở áp suất $p = 10^5\text{ Pa}$ làm thể tích tăng thêm $5\text{ lít}$. Xét các nhận định sau:",
                [
                    r"Độ lớn công mà khối khí thực hiện đẩy pít-tông là $500\text{ J}$.",
                    r"Trong biểu thức $\Delta U = A + Q$, giá trị đại số của công là $A = +500\text{ J}$.",
                    r"Độ biến thiên nội năng của khối khí là $\Delta U = +1500\text{ J}$.",
                    r"Sau quá trình trên, nhiệt độ của khối khí tăng lên.",
                ],
                [True, False, True, True],
                r"a) Đúng: $\lvert A \rvert = 10^5 \cdot 5\cdot 10^{-3} = 500\text{ J}$. b) Sai: khí dãn nở thực hiện công nên $A = -500\text{ J}$. c) Đúng: $\Delta U = -500 + 2000 = +1500\text{ J}$. d) Đúng: với khí lí tưởng, $\Delta U > 0 \Rightarrow T$ tăng.",
            ),
            _sa(
                r"Truyền cho một khối khí đựng trong xi-lanh nhiệt lượng $800\text{ J}$. Khí nở ra đẩy pít-tông và thực hiện một công có độ lớn $300\text{ J}$. Độ biến thiên nội năng $\Delta U$ của khối khí bằng bao nhiêu $\text{J}$?",
                ["500"],
                500.0,
                r"Ta có $Q = +800\text{ J}$ và $A = -300\text{ J} \Rightarrow \Delta U = A + Q = -300 + 800 = 500\text{ J}$.",
                unit="J",
            ),
            _sa(
                r"Thực hiện công $450\text{ J}$ để nén một khối khí trong xi-lanh, đồng thời khối khí tỏa ra môi trường xung quanh nhiệt lượng $120\text{ J}$. Nội năng của khối khí tăng thêm bao nhiêu $\text{J}$?",
                ["330"],
                330.0,
                r"Khí nhận công ($A = +450\text{ J}$) và tỏa nhiệt ($Q = -120\text{ J}$) nên $\Delta U = 450 - 120 = 330\text{ J}$.",
                unit="J",
            ),
        ],
    },

    {
        "id": "phys-12-nhiet-chuyen-the",
        "subject_id": "physics",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương I: Vật lí nhiệt",
        "title": "Thang nhiệt độ, Nhiệt dung riêng, Nhiệt nóng chảy riêng & Nhiệt hóa hơi riêng",
        "summary": "Thang nhiệt độ Celsius – Kelvin – Fahrenheit, độ không tuyệt đối, công thức nhiệt dung riêng c, nhiệt nóng chảy riêng λ, nhiệt hóa hơi riêng L, đồ thị đun nóng chuyển thể và phương trình cân bằng nhiệt.",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1202,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Sau bài học này, học sinh nắm vững và vận dụng được:
> - Chuyển đổi thành thạo giữa **thang nhiệt độ Celsius ($^\circ\text{C}$)**, **thang nhiệt độ tuyệt đối Kelvin ($\text{K}$)** và **thang Fahrenheit ($^\circ\text{F}$)**; hiểu ý nghĩa vật lí của **độ không tuyệt đối ($0\text{ K}$)**.
> - Nêu đúng định nghĩa, đơn vị và ý nghĩa vật lí của **nhiệt dung riêng $c$**, **nhiệt nóng chảy riêng $\lambda$** và **nhiệt hóa hơi riêng $L$**; phân tích được đồ thị nhiệt độ – thời gian khi đun nóng chất từ rắn sang lỏng và hơi.
> - Vận dụng phương trình cân bằng nhiệt ($Q_{\text{tỏa}} = Q_{\text{thu}}$) và bài toán công suất thiết bị đun điện có hiệu suất để giải bài tập có chuyển thể.

![Đồ thị quá trình đun nóng nước đá sang nước lỏng và hơi nước kèm so sánh thang nhiệt độ Celsius và Kelvin](/diagrams/physics/phys-12-nhiet-chuyen-the.svg)

### 2. Kiến thức cốt lõi & Bản chất vật lí

> **[Định nghĩa]** **Nhiệt độ** là đại lượng đặc trưng cho mức độ nóng lạnh của vật và quyết định chiều truyền nhiệt tự phát (nhiệt luôn tự truyền từ vật nhiệt độ cao sang vật nhiệt độ thấp cho tới khi đạt **cân bằng nhiệt**). Trong thang nhiệt độ tuyệt đối **Kelvin**, mốc $0\text{ K}$ ($-273{,}15^\circ\text{C}$) là **độ không tuyệt đối** — giới hạn dưới mà tại đó động năng chuyển động nhiệt của phân tử đạt giá trị nhỏ nhất (không thể tồn tại nhiệt độ thấp hơn $0\text{ K}$).

#### 2.1. Liên hệ giữa các Thang đo Nhiệt độ

**Quy đổi thang đo Celsius, Kelvin và Fahrenheit:**
$$T(\text{K}) = t(^\circ\text{C}) + 273{,}15 \approx t(^\circ\text{C}) + 273 \qquad;\qquad t(^\circ\text{F}) = 1{,}8\,t(^\circ\text{C}) + 32$$

- **Lưu ý độ chia:** Mỗi độ chia trong thang Kelvin đúng bằng $1$ độ chia trong thang Celsius, nên **độ biến thiên nhiệt độ** là như nhau: $\Delta T(\text{K}) = \Delta t(^\circ\text{C})$!

#### 2.2. Nhiệt dung riêng, Nhiệt nóng chảy riêng & Nhiệt hóa hơi riêng

**Nhiệt lượng làm tăng nhiệt độ (không chuyển thể):**
$$Q = m \cdot c \cdot \Delta T$$

**Nhiệt lượng làm nóng chảy hoàn toàn ở nhiệt độ nóng chảy $t_{\text{nc}}$:**
$$Q = \lambda \cdot m$$

**Nhiệt lượng làm hóa hơi hoàn toàn ở nhiệt độ sôi $t_{\text{sôi}}$:**
$$Q = L \cdot m$$

**Phương trình cân bằng nhiệt (hệ cô lập nhiệt):**
$$Q_{\text{tỏa}} = Q_{\text{thu}} \iff \sum Q_{\text{nhận}} + \sum Q_{\text{tỏa (đại số)}} = 0$$

| Đại lượng nhiệt học | Kí hiệu & Đơn vị SI | Ý nghĩa vật lí & Giá trị tiêu biểu của Nước | Đoạn tương ứng trên đồ thị $(T\text{–}t)$ |
| :--- | :--- | :--- | :--- |
| **Nhiệt dung riêng** | $c$ ($\text{J/(kg}\cdot\text{K)}$) | Nhiệt lượng để $1\text{ kg}$ chất tăng thêm $1\text{ K}$ ($c_{\text{nước}} \approx 4200$; $c_{\text{đá}} \approx 2100$) | Các đoạn **nằm xiên đi lên** (nhiệt độ tăng tuyến tính, độ dốc $\propto \frac{1}{mc}$) |
| **Nhiệt nóng chảy riêng** | $\lambda$ ($\text{J/kg}$) | Nhiệt lượng để $1\text{ kg}$ chất rắn chuyển hoàn toàn sang lỏng ở $t_{\text{nc}}$ ($\lambda_{\text{đá}} \approx 3{,}34\cdot 10^5\text{ J/kg}$) | Đoạn **nằm ngang thứ nhất** tại $t_{\text{nc}} = 0^\circ\text{C}$ (rắn + lỏng cùng tồn tại) |
| **Nhiệt hóa hơi riêng** | $L$ ($\text{J/kg}$) | Nhiệt lượng để $1\text{ kg}$ chất lỏng chuyển hoàn toàn sang hơi ở $t_{\text{sôi}}$ ($L_{\text{nước}} \approx 2{,}26\cdot 10^6\text{ J/kg}$) | Đoạn **nằm ngang thứ hai** tại $t_{\text{sôi}} = 100^\circ\text{C}$ (lỏng + hơi cùng tồn tại) |

> **[Công thức trọng tâm]**
> - **Tại sao chất rắn kết tinh có đoạn nằm ngang còn chất rắn vô định hình (thủy tinh, nhựa, sáp) thì không?** Chất rắn kết tinh có mạng tinh thể đều đặn nên có **nhiệt độ nóng chảy xác định**; chất rắn vô định hình mềm dần ra trong cả một khoảng nhiệt độ rộng nên không có nhiệt độ nóng chảy cố định.
> - **Sự bay hơi vs Sự sôi:** Bay hơi xảy ra **trên mặt thoáng** ở *mọi nhiệt độ*; sôi xảy ra **cả trong lòng và trên mặt thoáng** tại một *nhiệt độ sôi xác định* (phụ thuộc áp suất mặt thoáng: áp suất càng cao thì nhiệt độ sôi càng tăng, như nồi áp suất sôi ở $\sim 120^\circ\text{C}$!).
> - **Công thức đo thực nghiệm bằng bếp điện công suất $\mathcal{P}$, hiệu suất $H$:** Nhiệt lượng có ích cấp trong thời gian $\tau$ là $Q_{\text{ci}} = H \cdot \mathcal{P} \cdot \tau = m c \Delta T$ (hoặc $\lambda m$, $L m$).

### 3. Phân dạng bài tập & Phương pháp giải

#### Dạng 1: Tính tổng nhiệt lượng qua nhiều giai đoạn chuyển thể & Thời gian đun
- **Nhận diện:** Đun nước đá từ nhiệt độ âm ($t_1 < 0^\circ\text{C}$) thành nước nóng hoặc hóa hơi hoàn toàn; tìm $Q$ tổng hoặc thời gian $\tau$.
- **Các bước giải:** **Bước 1:** Vẽ sơ đồ từng chặng nhiệt độ: $-t_1 \xrightarrow{Q_1 = mc_{\text{đá}}\Delta t_1} 0^\circ\text{C (đá)} \xrightarrow{Q_2 = \lambda m} 0^\circ\text{C (lỏng)} \xrightarrow{Q_3 = mc_{\text{n}}\Delta t_3} 100^\circ\text{C (lỏng)} \xrightarrow{Q_4 = L m} 100^\circ\text{C (hơi)}$ → **Bước 2:** Tính riêng từng chặng rồi cộng tổng $Q = \sum Q_i$ → **Bước 3:** Tính thời gian đun $\tau = \frac{Q}{H\cdot \mathcal{P}}$.

#### Dạng 2: Phương trình cân bằng nhiệt không có chuyển thể
- **Nhận diện:** Thả miếng kim loại nóng vào nước lạnh trong nhiệt lượng kế, tìm nhiệt độ cân bằng $t$ hoặc nhiệt dung riêng $c_x$.
- **Các bước giải:** **Bước 1:** Phân nhóm vật **tỏa nhiệt** ($t_1 > t$, dùng $t_1 - t$) và vật **thu nhiệt** ($t_2 < t$, dùng $t - t_2$) → **Bước 2:** Giải phương trình bậc nhất $m_1 c_1(t_1 - t) = (m_2 c_2 + m_{\text{bình}} c_{\text{bình}})(t - t_2)$ → **Bước 3:** Kiểm tra kết quả phải thỏa $t_2 < t < t_1$.

#### Dạng 3: Cân bằng nhiệt CÓ chuyển thể (thả nước đá vào nước nóng)
- **Nhận diện:** Thả khối nước đá $m_1$ ở $0^\circ\text{C}$ vào nước nóng $m_2$ ở $t_2$, chưa biết đá có tan hết hay không!
- **Các bước giải:** **Bước 1 (Kiểm tra trạng thái cuối):** So sánh nhiệt lượng tối đa nước nóng tỏa ra khi hạ về $0^\circ\text{C}$ ($Q_{\text{tỏa max}} = m_2 c t_2$) với nhiệt lượng cần để làm tan toàn bộ đá ($Q_{\text{tan hết}} = \lambda m_1$) → **Bước 2:**
  - Nếu $Q_{\text{tỏa max}} > Q_{\text{tan hết}}$: đá **tan hết**, nhiệt độ cuối $t > 0^\circ\text{C}$, giải $\lambda m_1 + m_1 c(t - 0) = m_2 c(t_2 - t)$.
  - Nếu $Q_{\text{tỏa max}} \le Q_{\text{tan hết}}$: đá chỉ **tan một phần**, nhiệt độ cân bằng giữ nguyên ở **$0^\circ\text{C}$**, lượng đá đã tan là $m_{\text{tan}} = \frac{Q_{\text{tỏa max}}}{\lambda}$!

> **[Ví dụ minh họa]** Tính tổng nhiệt lượng cần cung cấp để biến $m = 0{,}5\text{ kg}$ nước đá ở $-10^\circ\text{C}$ thành nước lỏng ở $20^\circ\text{C}$. Biết $c_{\text{đá}} = 2100\text{ J/(kg}\cdot\text{K)}$, $\lambda = 3{,}34 \cdot 10^5\text{ J/kg}$ và $c_{\text{nước}} = 4200\text{ J/(kg}\cdot\text{K)}$.
> - **Bước 1 (Làm nóng nước đá từ $-10^\circ\text{C}$ lên $0^\circ\text{C}$):** $Q_1 = m c_{\text{đá}} \Delta t_1 = 0{,}5 \cdot 2100 \cdot [0 - (-10)] = 10\,500\text{ J}$.
> - **Bước 2 (Nóng chảy hoàn toàn ở $0^\circ\text{C}$):** $Q_2 = \lambda m = 3{,}34 \cdot 10^5 \cdot 0{,}5 = 167\,000\text{ J}$.
> - **Bước 3 (Làm nóng nước lỏng từ $0^\circ\text{C}$ lên $20^\circ\text{C}$ & Cộng tổng):** $Q_3 = m c_{\text{nước}} \Delta t_3 = 0{,}5 \cdot 4200 \cdot 20 = 42\,000\text{ J}$. Tổng nhiệt lượng $Q = 10\,500 + 167\,000 + 42\,000 = 219\,500\text{ J} = 219{,}5\text{ kJ}$.

### 4. Bẫy đề thi, Mẹo giải nhanh & Ứng dụng thực tế

> **[Bẫy & Sai lầm thường gặp]**
> - **Bẫy 1 (Cộng thêm $273$ vào HIỆU nhiệt độ $\Delta t$):** Đun nước từ $20^\circ\text{C}$ lên $80^\circ\text{C}$ thì $\Delta T = \Delta t = 60\text{ K}$ (KHÔNG phải $60 + 273 = 333\text{ K}$!!). Chỉ cộng $273$ cho *giá trị nhiệt độ*, tuyệt đối không cộng cho *độ chênh lệch nhiệt độ*!
> - **Bẫy 2 (Bỏ qua bước kiểm tra đá tan hết hay chưa):** Mặc định viết $\lambda m_1 + m_1 c t = m_2 c(t_2 - t)$ khi đá chưa tan hết sẽ cho nghiệm $t < 0^\circ\text{C}$ (vô lí hoàn toàn vì nước nóng không thể tự làm đá lạnh đi!).
> - **Bẫy 3 (Quên nhiệt lượng chuyển thể $\lambda m$ hoặc dùng nhầm $c_{\text{nước}}$ cho nước đá):** Ở dưới $0^\circ\text{C}$ dùng $c_{\text{đá}} \approx 2100\text{ J/(kg}\cdot\text{K)}$; trên $0^\circ\text{C}$ mới dùng $c_{\text{nước}} \approx 4200\text{ J/(kg}\cdot\text{K)}$!
> - **Bẫy 4 (Bỏng hơi nước $100^\circ\text{C}$ nhẹ hơn nước sôi $100^\circ\text{C}$):** Ngược lại! Bỏng hơi nước $100^\circ\text{C}$ **nguy hiểm hơn rất nhiều** vì khi ngưng tụ trên da, mỗi gam hơi nước giải phóng thêm ngay $2260\text{ J}$ nhiệt hóa hơi riêng (lớn gấp hơn $5$ lần nhiệt lượng nó tỏa ra khi nguội từ $100^\circ\text{C}$ xuống $0^\circ\text{C}$)!

> **[Mẹo giải nhanh]**
> - **Đọc nhanh từ đồ thị nhiệt độ – thời gian $(T\text{–}\tau)$ khi công suất đun $\mathcal{P}$ không đổi:** Tỉ số nhiệt dung riêng giữa hai pha tỉ lệ nghịch với độ dốc ($\frac{c_2}{c_1} = \frac{\tan\alpha_1}{\tan\alpha_2}$); tỉ số nhiệt hóa hơi và nhiệt nóng chảy bằng đúng tỉ số độ dài hai đoạn nằm ngang ($\frac{L}{\lambda} = \frac{\Delta\tau_{\text{sôi}}}{\Delta\tau_{\text{nóng chảy}}}$)!
> - **Nhớ mốc quy đổi thang đo quen thuộc:** $0^\circ\text{C} = 273\text{ K} = 32^\circ\text{F}$; $27^\circ\text{C} = 300\text{ K}$; $100^\circ\text{C} = 373\text{ K} = 212^\circ\text{F}$; điểm trùng nhau $t(^\circ\text{C}) = t(^\circ\text{F})$ tại **$-40^\circ\text{C} = -40^\circ\text{F}$**!

> **[Ứng dụng thực tế]** Nước có nhiệt dung riêng rất lớn ($4200\text{ J/(kg}\cdot\text{K)}$) nên được dùng làm chất tản nhiệt cho động cơ ô tô, nhà máy điện và là "bộ điều hòa khí hậu khổng lồ" giúp các vùng ven biển có biên độ nhiệt ngày – đêm ôn hòa hơn sâu trong lục địa; cơ thể người tiết mồ hôi làm mát chính nhờ sự bay hơi lấy đi nhiệt hóa hơi riêng $L$ từ bề mặt da.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Phương trình cân bằng nhiệt & Đổi thang Kelvin (Vật lí 12)",
                "prompt_markdown": r"Thả một miếng đồng khối lượng $m_1 = 0{,}5\text{ kg}$ vừa đun nóng tới $t_1 = 100^\circ\text{C}$ vào một bình cách nhiệt chứa $m_2 = 0{,}4\text{ kg}$ nước ở nhiệt độ $t_2 = 20^\circ\text{C}$. Cho nhiệt dung riêng của đồng là $c_1 = 380\text{ J/(kg}\cdot\text{K)}$ và của nước là $c_2 = 4200\text{ J/(kg}\cdot\text{K)}$. Bỏ qua sự trao đổi nhiệt với bình và môi trường, tính nhiệt độ khi cân bằng nhiệt theo cả thang Celsius ($^\circ\text{C}$) và thang Kelvin ($\text{K}$).",
                "hint_markdown": r"Áp dụng $Q_{\text{tỏa}} = Q_{\text{thu}} \iff m_1 c_1(t_1 - t) = m_2 c_2(t - t_2)$, sau đó đổi $T = t + 273{,}15$.",
                "solution_markdown": r"""**Bước 1. Lập phương trình cân bằng nhiệt ($Q_{\text{đồng tỏa}} = Q_{\text{nước thu}}$):**
$$m_1 c_1 (t_1 - t) = m_2 c_2 (t - t_2)$$
$$0{,}5 \cdot 380 \cdot (100 - t) = 0{,}4 \cdot 4200 \cdot (t - 20)$$
$$190(100 - t) = 1680(t - 20).$$

**Bước 2. Giải tìm nhiệt độ cân bằng $t$ ($^\circ\text{C}$):**
$$19\,000 - 190t = 1680t - 33\,600 \iff 1870t = 52\,600 \Rightarrow t \approx 28{,}13^\circ\text{C}.$$

**Bước 3. Quy đổi sang thang Kelvin:**
$$T = t + 273{,}15 \approx 28{,}13 + 273{,}15 = 301{,}28\text{ K}.$$""",
            },
            {
                "source_label": "Thông hiểu · Ấm điện đun sôi và hóa hơi nước có hiệu suất (Vật lí 12)",
                "prompt_markdown": r"Dùng một ấm điện có công suất điện $\mathcal{P} = 1500\text{ W}$ và hiệu suất truyền nhiệt $H = 80\%$ để đun $m = 1{,}5\text{ kg}$ nước từ nhiệt độ ban đầu $20^\circ\text{C}$ đến khi sôi ở $100^\circ\text{C}$, rồi tiếp tục đun cho hóa hơi hết $\Delta m = 300\text{ g}$ nước. Biết $c = 4200\text{ J/(kg}\cdot\text{K)}$ và $L = 2{,}26 \cdot 10^6\text{ J/kg}$. Tính thời gian đun sôi nước và thời gian hóa hơi $300\text{ g}$ nước đó.",
                "hint_markdown": r"Tính công suất nhiệt có ích $\mathcal{P}_{\text{ci}} = H\mathcal{P} = 1200\text{ W}$, sau đó tính $Q_1 = mc\Delta t$, $Q_2 = L\Delta m$ và chia cho $\mathcal{P}_{\text{ci}}$.",
                "solution_markdown": r"""**Bước 1. Công suất nhiệt có ích cung cấp cho nước:**
$$\mathcal{P}_{\text{ci}} = H \cdot \mathcal{P} = 0{,}8 \cdot 1500 = 1200\text{ W}.$$

**Bước 2. Thời gian đun sôi $1{,}5\text{ kg}$ nước từ $20^\circ\text{C}$ lên $100^\circ\text{C}$:**
$$Q_1 = m c \Delta t = 1{,}5 \cdot 4200 \cdot (100 - 20) = 504\,000\text{ J}.$$
$$\tau_1 = \frac{Q_1}{\mathcal{P}_{\text{ci}}} = \frac{504\,000}{1200} = 420\text{ s} = 7\text{ phút}.$$

**Bước 3. Thời gian hóa hơi $\Delta m = 0{,}3\text{ kg}$ nước ở $100^\circ\text{C}$:**
$$Q_2 = L \cdot \Delta m = 2{,}26 \cdot 10^6 \cdot 0{,}3 = 678\,000\text{ J}.$$
$$\tau_2 = \frac{Q_2}{\mathcal{P}_{\text{ci}}} = \frac{678\,000}{1200} = 565\text{ s} \approx 9\text{ phút } 25\text{ giây}.$$""",
            },
            {
                "source_label": "Vận dụng · Cân bằng nhiệt có sự nóng chảy nước đá (Vật lí 12)",
                "prompt_markdown": r"Thả một cục nước đá khối lượng $m_1 = 0{,}2\text{ kg}$ đang ở $0^\circ\text{C}$ vào một bình cách nhiệt chứa $m_2 = 0{,}5\text{ kg}$ nước ở nhiệt độ $t_2 = 40^\circ\text{C}$. Biết nhiệt dung riêng của nước là $c = 4200\text{ J/(kg}\cdot\text{K)}$ và nhiệt nóng chảy riêng của nước đá là $\lambda = 3{,}36 \cdot 10^5\text{ J/kg}$. Hỏi cục nước đá có tan hết không và nhiệt độ cuối cùng của hỗn hợp khi cân bằng nhiệt là bao nhiêu?",
                "hint_markdown": r"Trước hết so sánh $Q_{\text{tỏa max}} = m_2 c t_2$ với $Q_{\text{tan hết}} = \lambda m_1$ để kết luận đá tan hết hay tan một phần rồi mới giải phương trình cân bằng nhiệt.",
                "solution_markdown": r"""**Bước 1. Kiểm tra cục nước đá có tan hết hay không:**
- Nhiệt lượng tối đa $0{,}5\text{ kg}$ nước nóng tỏa ra khi hạ về $0^\circ\text{C}$:
$$Q_{\text{tỏa max}} = m_2 c (t_2 - 0) = 0{,}5 \cdot 4200 \cdot 40 = 84\,000\text{ J}.$$
- Nhiệt lượng cần để làm tan hoàn toàn $0{,}2\text{ kg}$ nước đá ở $0^\circ\text{C}$:
$$Q_{\text{tan hết}} = \lambda m_1 = 3{,}36 \cdot 10^5 \cdot 0{,}2 = 67\,200\text{ J}.$$
Vì $Q_{\text{tỏa max}} > Q_{\text{tan hết}}$, cục nước đá **tan chảy hoàn toàn** và nhiệt độ cân bằng cuối cùng $t > 0^\circ\text{C}$.

**Bước 2. Lập phương trình cân bằng nhiệt tìm $t$:**
$$\lambda m_1 + m_1 c (t - 0) = m_2 c (t_2 - t)$$
$$67\,200 + 0{,}2 \cdot 4200 \cdot t = 0{,}5 \cdot 4200 \cdot (40 - t)$$
$$67\,200 + 840t = 84\,000 - 2100t \iff 2940t = 16\,800 \Rightarrow t = \frac{40}{7} \approx 5{,}71^\circ\text{C}.$$""",
            },
        ],
        "quiz": [
            _mc(
                r"Trong thang nhiệt độ tuyệt đối Kelvin, **độ không tuyệt đối** ($0\text{ K}$) tương ứng với nhiệt độ bao nhiêu trong thang Celsius?",
                [r"$0^\circ\text{C}$", r"$-100^\circ\text{C}$", r"$-273{,}15^\circ\text{C}$", r"$273{,}15^\circ\text{C}$"],
                2,
                r"Theo công thức quy đổi $T(\text{K}) = t(^\circ\text{C}) + 273{,}15$, khi $T = 0\text{ K}$ thì $t = -273{,}15^\circ\text{C}$.",
            ),
            _mc(
                r"Đơn vị chuẩn SI của **nhiệt dung riêng $c$** và **nhiệt nóng chảy riêng $\lambda$** lần lượt là:",
                [
                    r"$\text{J/kg}$ và $\text{J/(kg}\cdot\text{K)}$",
                    r"$\text{J/(kg}\cdot\text{K)}$ và $\text{J/kg}$",
                    r"$\text{J/K}$ và $\text{J/mol}$",
                    r"$\text{W/(kg}\cdot\text{K)}$ và $\text{W/kg}$",
                ],
                1,
                r"Từ $Q = mc\Delta T$ suy ra đơn vị $c$ là $\text{J/(kg}\cdot\text{K)}$; từ $Q = \lambda m$ suy ra đơn vị $\lambda$ là $\text{J/kg}$.",
            ),
            _mc(
                r"Trên đồ thị biểu diễn nhiệt độ theo thời gian khi đun đều một khối nước đá từ $-10^\circ\text{C}$ đến $120^\circ\text{C}$ ở áp suất chuẩn, các đoạn **nằm ngang** biểu thị quá trình nào?",
                [
                    r"Quá trình nước đá và nước lỏng tăng nhiệt độ",
                    r"Quá trình tắt bếp làm nhiệt độ giữ nguyên",
                    r"Quá trình nóng chảy (ở $0^\circ\text{C}$) và quá trình sôi hóa hơi (ở $100^\circ\text{C}$)",
                    r"Quá trình tỏa nhiệt ra môi trường xung quanh",
                ],
                2,
                r"Trong suốt quá trình chuyển thể (nóng chảy và sôi) của chất kết tinh tinh khiết, nhiệt độ giữ nguyên không đổi nên đồ thị có các đoạn nằm ngang.",
            ),
            _mc(
                r"Khi đun nước tăng từ $25^\circ\text{C}$ lên $75^\circ\text{C}$, độ tăng nhiệt độ $\Delta T$ của nước tính theo thang Kelvin là bao nhiêu?",
                [r"$50\text{ K}$", r"$323\text{ K}$", r"$223\text{ K}$", r"$100\text{ K}$"],
                0,
                r"Độ lớn $1$ độ chia trên thang Kelvin bằng đúng $1$ độ chia trên thang Celsius, nên $\Delta T = 75 - 25 = 50\text{ K}$.",
            ),
            _tf(
                r"Dùng một bếp điện có công suất nhiệt có ích không đổi $\mathcal{P} = 1000\text{ W}$ đun $m = 1\text{ kg}$ nước đang ở nhiệt độ $20^\circ\text{C}$ (cho $c = 4200\text{ J/(kg}\cdot\text{K)}$, $L = 2{,}26 \cdot 10^6\text{ J/kg}$). Xét các nhận định sau:",
                [
                    r"Nhiệt lượng cần thiết để đun $1\text{ kg}$ nước từ $20^\circ\text{C}$ đến sôi ở $100^\circ\text{C}$ là $336\text{ kJ}$.",
                    r"Thời gian đun nước từ $20^\circ\text{C}$ đến bắt đầu sôi là $336\text{ s}$.",
                    r"Nhiệt lượng cần để hóa hơi hoàn toàn $1\text{ kg}$ nước ở $100^\circ\text{C}$ nhỏ hơn nhiệt lượng đun sôi nó từ $20^\circ\text{C}$.",
                    r"Trong suốt thời gian nước đang sôi ở áp suất chuẩn, dù bếp vẫn cấp nhiệt nhưng nhiệt độ nước vẫn giữ ở $100^\circ\text{C}$.",
                ],
                [True, True, False, True],
                r"a) Đúng: $Q_1 = 1 \cdot 4200 \cdot 80 = 336\,000\text{ J} = 336\text{ kJ}$. b) Đúng: $\tau = 336\,000 / 1000 = 336\text{ s}$. c) Sai: $Q_{\text{hóa hơi}} = 2260\text{ kJ} \gg 336\text{ kJ}$ (gấp gần $7$ lần!). d) Đúng: nhiệt lượng lúc sôi dùng để thắng lực liên kết chuyển sang thể hơi.",
            ),
            _sa(
                r"Nhiệt độ bình thường của cơ thể người là $37^\circ\text{C}$. Quy đổi nhiệt độ này sang thang Kelvin (lấy $T(\text{K}) = t(^\circ\text{C}) + 273$), kết quả bằng bao nhiêu $\text{K}$?",
                ["310"],
                310.0,
                r"Áp dụng công thức quy đổi: $T = 37 + 273 = 310\text{ K}$.",
                unit="K",
            ),
            _sa(
                r"Tính nhiệt lượng (theo đơn vị $\text{kJ}$) cần cung cấp để làm nóng chảy hoàn toàn $0{,}5\text{ kg}$ nước đá đang ở $0^\circ\text{C}$, biết nhiệt nóng chảy riêng của nước đá là $\lambda = 3{,}34 \cdot 10^5\text{ J/kg}$.",
                ["167"],
                167.0,
                r"Nhiệt lượng nóng chảy: $Q = \lambda m = 3{,}34 \cdot 10^5 \cdot 0{,}5 = 167\,000\text{ J} = 167\text{ kJ}$.",
                unit="kJ",
            ),
        ],
    },

    # =========================================================================
    # VẬT LÍ LỚP 12 — CHƯƠNG II: KHÍ LÍ TƯỞNG
    # =========================================================================
    {
        "id": "phys-12-kntt-2",
        "subject_id": "physics",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương II: Khí lí tưởng",
        "title": "Các định luật chất khí (Boyle, Charles) & Phương trình trạng thái khí lí tưởng",
        "summary": "Ba thông số trạng thái (p, V, T), Định luật Boyle (đẳng nhiệt), Định luật Charles (đẳng áp), quá trình đẳng tích, Phương trình trạng thái pV/T = const, Phương trình Clapeyron pV = nRT và hệ đồ thị đẳng quá trình.",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1203,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Sau bài học này, học sinh nắm vững và vận dụng được:
> - Hiểu mô hình **khí lí tưởng** và ba thông số trạng thái cơ bản $(p, V, T)$; nhận diện và vẽ chuẩn xác hệ đồ thị các đẳng quá trình trên cả ba hệ tọa độ $(p\text{–}V)$, $(p\text{–}T)$ và $(V\text{–}T)$.
> - Phát biểu và vận dụng thành thạo **Định luật Boyle** (đẳng nhiệt), **Định luật Charles** (đẳng áp) và quá trình đẳng tích.
> - Giải thành thạo **Phương trình trạng thái khí lí tưởng** ($\frac{pV}{T} = \text{const}$) và **Phương trình Clapeyron** ($pV = nRT$) cho bóng thám không, bơm xe và bình khí nén.

![Hệ 3 đồ thị các đẳng quá trình khí lí tưởng Đẳng nhiệt Boyle, Đẳng áp Charles và Đẳng tích trên các mặt phẳng (p,V), (p,T), (V,T)](/diagrams/physics/phys-12-kntt-2.svg)

### 2. Kiến thức cốt lõi & Bản chất vật lí

> **[Định nghĩa]** **Khí lí tưởng** là mô hình chất khí trong đó các phân tử được coi là những **chất điểm** (thể tích riêng không đáng kể so với thể tích bình) và **chỉ tương tác với nhau khi va chạm** (va chạm hoàn toàn đàn hồi, bỏ qua lực hút/đẩy ở xa). Khí thực ở **áp suất thấp và nhiệt độ cao** tuân theo rất sát các định luật khí lí tưởng. Trạng thái của một lượng khí xác định được mô tả trọn vẹn qua bộ ba thông số: áp suất $p$, thể tích $V$ và nhiệt độ tuyệt đối $T$ ($\text{K}$).

#### 2.1. Các Đẳng quá trình & Phương trình Trạng thái Khí lí tưởng

**Định luật Boyle (Quá trình Đẳng nhiệt, $T = \text{const}$):**
$$p \cdot V = \text{const} \iff p_1 V_1 = p_2 V_2$$

**Định luật Charles (Quá trình Đẳng áp, $p = \text{const}$):**
$$\frac{V}{T} = \text{const} \iff \frac{V_1}{T_1} = \frac{V_2}{T_2}$$

**Phương trình Trạng thái Khí lí tưởng (cho một khối lượng khí xác định):**
$$\frac{p_1 V_1}{T_1} = \frac{p_2 V_2}{T_2} = \text{const}$$

**Phương trình Clapeyron (theo số mol khí $n = m/M$):**
$$pV = nRT = \frac{m}{M}RT \qquad\text{với } R = 8{,}31\text{ J/(mol}\cdot\text{K)}$$

#### 2.2. Bảng đối chiếu Ba Đẳng quá trình trên Ba Hệ tọa độ Đồ thị

| Đẳng quá trình | Biểu thức đại số | Đồ thị trên $(p\text{–}V)$ | Đồ thị trên $(V\text{–}T)$ | Đồ thị trên $(p\text{–}T)$ |
| :--- | :--- | :--- | :--- | :--- |
| **Đẳng nhiệt** ($T = \text{const}$, Boyle) | $p_1 V_1 = p_2 V_2$ | Đường **Hypebol** (đường ở trên ứng với $T$ lớn hơn) | Đường thẳng vuông góc trục $OT$ | Đường thẳng vuông góc trục $OT$ |
| **Đẳng áp** ($p = \text{const}$, Charles) | $\frac{V_1}{T_1} = \frac{V_2}{T_2}$ | Đường thẳng song song trục $OV$ | Đường thẳng kéo dài **qua gốc $O$** (độ dốc $\propto \frac{1}{p}$) | Đường thẳng song song trục $OT$ |
| **Đẳng tích** ($V = \text{const}$) | $\frac{p_1}{T_1} = \frac{p_2}{T_2}$ | Đường thẳng song song trục $Op$ | Đường thẳng song song trục $OT$ | Đường thẳng kéo dài **qua gốc $O$** (độ dốc $\propto \frac{1}{V}$) |

> **[Công thức trọng tâm]**
> - **Bắt buộc dùng Kelvin $T(\text{K}) = t(^\circ\text{C}) + 273$** trong **mọi** công thức có mặt $T$ (Charles, đẳng tích, phương trình trạng thái, Clapeyron)! Nếu dùng $t(^\circ\text{C})$ sẽ sai ngay lập tức!
> - **Quy đổi đơn vị khi dùng $pV = nRT$ với $R = 8{,}31\text{ J/(mol}\cdot\text{K)}$:** Bắt buộc $p$ tính theo $\text{Pa}$ ($1\text{ atm} = 1{,}013\cdot 10^5\text{ Pa}$; $1\text{ mmHg} \approx 133{,}3\text{ Pa}$), $V$ tính theo $\text{m}^3$ ($1\text{ lít} = 10^{-3}\text{ m}^3$), $T$ tính theo $\text{K}$ và $n = \frac{m}{M}$ tính theo $\text{mol}$.
> - **Nếu dùng $p$ theo $\text{atm}$ và $V$ theo $\text{lít}$:** Hằng số khí tương ứng là $R' \approx 0{,}082\text{ (atm}\cdot\text{lít)/(mol}\cdot\text{K)}$.

### 3. Phân dạng bài tập & Phương pháp giải

#### Dạng 1: Bài toán so sánh 2 trạng thái của một lượng khí xác định
- **Nhận diện:** Khí trong xi-lanh kín, bọt khí nổi lên từ đáy hồ, bóng thám không bay lên cao, lốp xe chạy nóng lên.
- **Các bước giải:** **Bước 1:** Liệt kê rõ Trạng thái 1 $(p_1, V_1, T_1)$ và Trạng thái 2 $(p_2, V_2, T_2)$ — đổi ngay mọi nhiệt độ sang $\text{K}$ → **Bước 2:** Kiểm tra xem có đại lượng nào không đổi không (nếu có thì gạch bỏ đại lượng đó từ $\frac{p_1 V_1}{T_1} = \frac{p_2 V_2}{T_2}$) → **Bước 3:** Lập tỉ số giải ẩn; lưu ý trong phương trình tỉ lệ $\frac{p_1 V_1}{T_1} = \frac{p_2 V_2}{T_2}$, chỉ cần $p_1, p_2$ cùng đơn vị và $V_1, V_2$ cùng đơn vị là được!

#### Dạng 2: Đọc và so sánh các đường đẳng quá trình trên đồ thị
- **Nhận diện:** Cho hai đường đẳng nhiệt $T_1, T_2$ trên $(p\text{–}V)$ hoặc hai đường đẳng áp $p_1, p_2$ trên $(V\text{–}T)$ yêu cầu so sánh lớn/nhỏ.
- **Các bước giải:** **Bước 1:** Kẻ một đường phụ song song với một trục tọa độ (cố định một thông số, ví dụ kẻ $T = T_0 = \text{const}$ cắt $p_1, p_2$ trên đồ thị $(V\text{–}T)$) → **Bước 2:** Từ $pV = \text{const}$ tại cùng $T_0$, điểm nào có $V$ **lớn hơn** thì $p$ phải **nhỏ hơn**! (Đường đẳng áp có độ dốc càng thấp trên $(V\text{–}T)$ thì áp suất $p$ càng **lớn**!)

#### Dạng 3: Phương trình Clapeyron $pV = nRT$ & Bài toán bơm khí / xì khí (khối lượng khí thay đổi)
- **Nhận diện:** Cho khối lượng khí $m$, khối lượng mol $M$ trong bình kín; hoặc bơm $N$ lần khí vào quả bóng; hoặc bình hở van để khí thoát ra ngoài.
- **Các bước giải:** **Bước 1:** Khi có thêm/bớt khí, KHÔNG dùng $\frac{p_1 V_1}{T_1} = \frac{p_2 V_2}{T_2}$ trực tiếp cho bình! Hãy dùng $pV = nRT$ để tính riêng số mol $n_1, n_2$ rồi lấy $\Delta n = n_1 - n_2$ → **Bước 2:** Với bài toán bơm đẳng nhiệt $N$ lần (mỗi lần hút thể tích $V_0$ ở áp suất $p_0$) vào bình dung tích $V$ ban đầu có áp suất $p_{\text{đầu}}$, gom toàn bộ khí bơm vào thành một hệ kín: $p_{\text{đầu}}V + N p_0 V_0 = p_{\text{cuối}} V$.

> **[Ví dụ minh họa]** Một quả bóng thám không chứa khí helium ở mặt đất có thể tích $V_1 = 200\text{ m}^3$, áp suất $p_1 = 1{,}0 \cdot 10^5\text{ Pa}$ và nhiệt độ $t_1 = 27^\circ\text{C}$. Khi bay lên độ cao có áp suất $p_2 = 0{,}25 \cdot 10^5\text{ Pa}$ và nhiệt độ $t_2 = -48^\circ\text{C}$, thể tích của quả bóng bằng bao nhiêu?
> - **Bước 1 (Đổi nhiệt độ sang Kelvin):** $T_1 = 27 + 273 = 300\text{ K}$; $T_2 = -48 + 273 = 225\text{ K}$.
> - **Bước 2 (Áp dụng Phương trình trạng thái khí lí tưởng):** $\frac{p_1 V_1}{T_1} = \frac{p_2 V_2}{T_2} \Rightarrow V_2 = V_1 \cdot \frac{p_1}{p_2} \cdot \frac{T_2}{T_1}$.
> - **Bước 3 (Thay số):** $V_2 = 200 \cdot \frac{1{,}0 \cdot 10^5}{0{,}25 \cdot 10^5} \cdot \frac{225}{300} = 200 \cdot 4 \cdot 0{,}75 = 600\text{ m}^3$. (Bóng phình to gấp $3$ lần trên tầng cao!)

### 4. Bẫy đề thi, Mẹo giải nhanh & Ứng dụng thực tế

> **[Bẫy & Sai lầm thường gặp]**
> - **Bẫy 1 (Thay nhiệt độ $^\circ\text{C}$ vào Định luật Charles hoặc $\frac{pV}{T}$):** Khí tăng từ $27^\circ\text{C}$ lên $54^\circ\text{C}$, nhiều học sinh nghĩ nhiệt độ tăng gấp đôi nên thể tích tăng gấp đôi! Thực tế $T_1 = 300\text{ K}$ lên $T_2 = 327\text{ K}$ chỉ tăng $9\%$!
> - **Bẫy 2 (Đọc ngược thứ tự áp suất trên đồ thị $(V\text{–}T)$):** Đường đẳng áp $p_1$ nằm **phía trên** đường $p_2$ trong đồ thị $(V\text{–}T)$ KHÔNG có nghĩa $p_1 > p_2$! Vì $V = \frac{nR}{p}T$, hệ số góc tỉ lệ **nghịch** với $p$, nên đường nằm trên có $p_1 < p_2$!
> - **Bẫy 3 (Quên áp suất khí quyển $p_0$ trong bài toán bọt khí dưới hồ):** Áp suất tại độ sâu $h$ dưới mặt hồ là $p_1 = p_0 + \rho g h$ (không phải chỉ $\rho g h$!), còn khi lên tới mặt nước là $p_2 = p_0$.
> - **Bẫy 4 (Dùng $M = 32\text{ g/mol}$ nhưng quên $n = m/M$ cũng tính theo gam):** Nếu $M$ tính bằng $\text{g/mol}$ thì $m$ tính bằng $\text{g}$ (để $n$ ra $\text{mol}$); tuyệt đối không lấy $m$ bằng $\text{kg}$ chia cho $M = 32$!

> **[Mẹo giải nhanh]**
> - **Một phương trình trị cả ba định luật:** Chỉ cần thuộc $\frac{p_1 V_1}{T_1} = \frac{p_2 V_2}{T_2}$: đẳng nhiệt che $T$, đẳng áp che $p$, đẳng tích che $V$ — không bao giờ nhầm tên định luật hay tỉ lệ thuận/nghịch!
> - **Đồ thị đẳng quá trình với gốc tọa độ:** Trên $(V\text{–}T)$ và $(p\text{–}T)$, phần sát gốc $O$ luôn vẽ **nét đứt** (vì gần $0\text{ K}$ khí thực đã hóa lỏng, không còn là khí lí tưởng!). Nếu vẽ theo thang Celsius $t(^\circ\text{C})$, đường đẳng áp/đẳng tích cắt trục hoành tại điểm **$-273^\circ\text{C}$**.
> - **Khối lượng riêng của khí lí tưởng:** Từ $pV = \frac{m}{M}RT$ suy ra ngay $\rho = \frac{m}{V} = \frac{pM}{RT}$ (dùng rất nhanh cho bài toán khinh khí cầu: không khí nóng có $T$ cao nên $\rho$ nhỏ, nhẹ hơn khí lạnh bên ngoài tạo lực đẩy Archimedes!).

> **[Ứng dụng thực tế]** Quả bóng thám không khí tượng chỉ được bơm căng một phần nhỏ dưới mặt đất vì càng lên cao áp suất khí quyển giảm mạnh làm bóng nở phình gấp nhiều lần; thợ lặn khi ngoi lên mặt nước bắt buộc phải thở ra từ từ và lên chậm để tránh không khí trong phổi dãn nở đột ngột theo Định luật Boyle gây vỡ phế nang; nhà sản xuất luôn khuyến cáo không để bình xịt gas/lốp ô tô ngoài nắng gắt vì quá trình đẳng tích làm áp suất tăng vọt dễ nổ bình.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Nén đẳng nhiệt khí lí tưởng theo Định luật Boyle (Vật lí 12)",
                "prompt_markdown": r"Một xi-lanh kín chứa $V_1 = 6\text{ lít}$ khí lí tưởng ở áp suất $p_1 = 1{,}5\text{ atm}$. Người ta đẩy pít-tông nén chậm khối khí (coi nhiệt độ không đổi) cho đến khi thể tích khí giảm xuống còn $V_2 = 2\text{ lít}$. Tính áp suất $p_2$ của khối khí sau khi nén và độ tăng áp suất $\Delta p$.",
                "hint_markdown": r"Nhiệt độ không đổi nên áp dụng Định luật Boyle $p_1 V_1 = p_2 V_2$.",
                "solution_markdown": r"""**Bước 1. Áp dụng Định luật Boyle cho quá trình đẳng nhiệt:**
$$p_1 V_1 = p_2 V_2 \Rightarrow p_2 = \frac{p_1 V_1}{V_2} = \frac{1{,}5 \cdot 6}{2} = 4{,}5\text{ atm}.$$

**Bước 2. Độ tăng áp suất của khối khí:**
$$\Delta p = p_2 - p_1 = 4{,}5 - 1{,}5 = 3{,}0\text{ atm}.$$""",
            },
            {
                "source_label": "Thông hiểu · Quá trình đẳng tích và giới hạn an toàn bình kín (Vật lí 12)",
                "prompt_markdown": r"Một bình thép kín có thể tích không đổi chứa khí lí tưởng ở nhiệt độ $t_1 = 27^\circ\text{C}$ và áp suất $p_1 = 2\text{ atm}$. (a) Tính áp suất của khí trong bình khi nung nóng bình đến $t_2 = 177^\circ\text{C}$. (b) Van an toàn của bình sẽ tự động mở xả khí khi áp suất trong bình vượt quá $4\text{ atm}$. Hỏi nhiệt độ tối đa (theo $^\circ\text{C}$) mà khí trong bình có thể đạt tới trước khi van mở?",
                "hint_markdown": r"Thể tích bình không đổi nên áp dụng $\frac{p_1}{T_1} = \frac{p_2}{T_2}$ với $T(\text{K}) = t(^\circ\text{C}) + 273$.",
                "solution_markdown": r"""**Bước 1. Quy đổi nhiệt độ sang thang Kelvin:**
$$T_1 = 27 + 273 = 300\text{ K} \qquad;\qquad T_2 = 177 + 273 = 450\text{ K}.$$

**a) Áp suất khí khi ở $177^\circ\text{C}$ (quá trình đẳng tích):**
$$\frac{p_1}{T_1} = \frac{p_2}{T_2} \Rightarrow p_2 = p_1 \cdot \frac{T_2}{T_1} = 2 \cdot \frac{450}{300} = 3\text{ atm}.$$

**b) Nhiệt độ tối đa trước khi van an toàn mở ($p_{\max} = 4\text{ atm}$):**
$$T_{\max} = T_1 \cdot \frac{p_{\max}}{p_1} = 300 \cdot \frac{4}{2} = 600\text{ K} \Rightarrow t_{\max} = 600 - 273 = 327^\circ\text{C}.$$""",
            },
            {
                "source_label": "Vận dụng · Áp suất khí trong bình kín theo Phương trình Clapeyron (Vật lí 12)",
                "prompt_markdown": r"Một bình thép dung tích $V = 20\text{ lít}$ chứa $m = 64\text{ g}$ khí oxygen ($\text{O}_2$, khối lượng mol $M = 32\text{ g/mol}$) ở nhiệt độ $t = 27^\circ\text{C}$. Coi khí oxygen là khí lí tưởng và lấy hằng số khí $R = 8{,}31\text{ J/(mol}\cdot\text{K)}$. Tính số mol khí và áp suất của khối khí trong bình (theo đơn vị $\text{Pa}$ và $\text{atm}$, biết $1\text{ atm} \approx 1{,}013 \cdot 10^5\text{ Pa}$).",
                "hint_markdown": r"Tính $n = m/M$, đổi $V = 20 \cdot 10^{-3}\text{ m}^3$ và $T = 300\text{ K}$, rồi áp dụng $pV = nRT$.",
                "solution_markdown": r"""**Bước 1. Tính số mol khí và quy đổi đơn vị SI:**
- Số mol khí oxygen: $n = \frac{m}{M} = \frac{64}{32} = 2\text{ mol}$.
- Thể tích bình: $V = 20\text{ lít} = 20 \cdot 10^{-3}\text{ m}^3 = 0{,}02\text{ m}^3$.
- Nhiệt độ tuyệt đối: $T = 27 + 273 = 300\text{ K}$.

**Bước 2. Áp dụng Phương trình Clapeyron $pV = nRT$:**
$$p = \frac{nRT}{V} = \frac{2 \cdot 8{,}31 \cdot 300}{0{,}02} = \frac{4986}{0{,}02} = 249\,300\text{ Pa} \approx 2{,}49 \cdot 10^5\text{ Pa}.$$

**Bước 3. Quy đổi sang đơn vị $\text{atm}$:**
$$p \approx \frac{2{,}493 \cdot 10^5}{1{,}013 \cdot 10^5} \approx 2{,}46\text{ atm}.$$""",
            },
        ],
        "quiz": [
            _mc(
                r"Trong hệ tọa độ $(p\text{–}V)$, đường biểu diễn **quá trình đẳng nhiệt** của một lượng khí lí tưởng xác định có dạng là:",
                [
                    r"Đường thẳng đi qua gốc tọa độ",
                    r"Đường thẳng song song với trục $OV$",
                    r"Đường hypebol",
                    r"Đường thẳng song song với trục $Op$",
                ],
                2,
                r"Theo Định luật Boyle, $pV = \text{const} \Rightarrow p = \frac{\text{const}}{V}$ nên đường đẳng nhiệt trong hệ $(p\text{–}V)$ là đường hypebol.",
            ),
            _mc(
                r"Theo **Định luật Charles**, trong quá trình đẳng áp của một khối lượng khí lí tưởng xác định, thể tích $V$ tỉ lệ thuận với đại lượng nào?",
                [
                    r"Nhiệt độ Celsius $t(^\circ\text{C})$",
                    r"Nhiệt độ tuyệt đối $T(\text{K})$",
                    r"Nghịch đảo nhiệt độ tuyệt đối $1/T$",
                    r"Bình phương nhiệt độ tuyệt đối $T^2$",
                ],
                1,
                r"Định luật Charles phát biểu $\frac{V}{T} = \text{const}$, tức thể tích tỉ lệ thuận với nhiệt độ tuyệt đối $T$ (tính bằng Kelvin).",
            ),
            _mc(
                r"Khi nén đẳng nhiệt một khối khí lí tưởng sao cho thể tích giảm đi $3$ lần thì áp suất của khối khí sẽ thay đổi như thế nào?",
                [
                    r"Giảm đi $3$ lần",
                    r"Tăng lên $3$ lần",
                    r"Tăng lên $9$ lần",
                    r"Không thay đổi",
                ],
                1,
                r"Do $pV = \text{const}$ nên $p$ tỉ lệ nghịch với $V$: $V$ giảm $3$ lần thì $p$ tăng $3$ lần.",
            ),
            _mc(
                r"Phương trình Clapeyron cho $n$ mol khí lí tưởng ở áp suất $p$, thể tích $V$ và nhiệt độ tuyệt đối $T$ là:",
                [
                    r"$pV = \frac{nT}{R}$",
                    r"$pT = nRV$",
                    r"$pV = nRT$",
                    r"$p = nRVT$",
                ],
                2,
                r"Phương trình Clapeyron chuẩn là $pV = nRT$ với $R = 8{,}31\text{ J/(mol}\cdot\text{K)}$.",
            ),
            _tf(
                r"Một lượng khí lí tưởng xác định thực hiện một quá trình biến đổi từ trạng thái $(1)$ có $p_1 = 2\text{ atm}, V_1 = 6\text{ lít}, t_1 = 27^\circ\text{C}$ sang trạng thái $(2)$ có $p_2 = 4\text{ atm}, V_2 = 4{,}5\text{ lít}$. Xét các nhận định sau:",
                [
                    r"Nhiệt độ tuyệt đối ban đầu của khối khí là $T_1 = 300\text{ K}$.",
                    r"Nhiệt độ tuyệt đối ở trạng thái $(2)$ là $T_2 = 450\text{ K}$.",
                    r"Nhiệt độ ở trạng thái $(2)$ tính theo thang Celsius là $t_2 = 177^\circ\text{C}$.",
                    r"Quá trình biến đổi từ $(1)$ sang $(2)$ là quá trình đẳng nhiệt.",
                ],
                [True, True, True, False],
                r"a) Đúng: $T_1 = 27 + 273 = 300\text{ K}$. b) Đúng: $T_2 = T_1 \frac{p_2 V_2}{p_1 V_1} = 300 \cdot \frac{4 \cdot 4{,}5}{2 \cdot 6} = 300 \cdot 1{,}5 = 450\text{ K}$. c) Đúng: $t_2 = 450 - 273 = 177^\circ\text{C}$. d) Sai: $T_2 \ne T_1$ nên không phải quá trình đẳng nhiệt.",
            ),
            _sa(
                r"Nén đẳng nhiệt một khối khí lí tưởng từ thể tích ban đầu $12\text{ lít}$ ở áp suất $1{,}5\text{ atm}$ xuống thể tích $4\text{ lít}$. Áp suất của khối khí sau khi nén bằng bao nhiêu $\text{atm}$?",
                ["4,5", "4.5"],
                4.5,
                r"Theo Định luật Boyle: $p_2 = \frac{p_1 V_1}{V_2} = \frac{1{,}5 \cdot 12}{4} = 4{,}5\text{ atm}$.",
                unit="atm",
            ),
            _sa(
                r"Đun nóng đẳng áp một khối khí lí tưởng có thể tích ban đầu $V_1 = 4\text{ lít}$ ở nhiệt độ $27^\circ\text{C}$ lên đến $177^\circ\text{C}$. Thể tích mới của khối khí bằng bao nhiêu lít?",
                ["6", "6,0", "6.0"],
                6.0,
                r"Đổi $T_1 = 300\text{ K}$, $T_2 = 450\text{ K}$. Theo Định luật Charles: $V_2 = 4 \cdot \frac{450}{300} = 6\text{ lít}$.",
                unit="lít",
            ),
        ],
    },

    {
        "id": "phys-12-ctst-2",
        "subject_id": "physics",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương II: Khí lí tưởng",
        "title": "Áp suất chất khí theo mô hình động học phân tử & Động năng phân tử",
        "summary": "Cơ chế vi mô gây ra áp suất chất khí từ va chạm phân tử lên thành bình, công thức p = (1/3)μm(v²_tb), hằng số Boltzmann k, động năng tịnh tiến trung bình E_đ = (3/2)kT, tốc độ căn quân phương v_rms và nội năng khí đơn nguyên tử.",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1204,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Sau bài học này, học sinh nắm vững và vận dụng được:
> - Giải thích bản chất vi mô của **áp suất chất khí** dựa trên va chạm đàn hồi liên tục của hàng tỉ tỉ phân tử khí lên thành bình.
> - Thiết lập và vận dụng bộ công thức cơ bản của thuyết động học phân tử chất khí: $p = \frac{1}{3}\mu m \overline{v^2} = \frac{2}{3}\mu \overline{E}_{\text{đ}} = \mu k T$.
> - Tính toán thành thạo **động năng tịnh tiến trung bình** $\overline{E}_{\text{đ}} = \frac{3}{2}kT$, **tốc độ căn quân phương** $v_{\text{rms}} = \sqrt{\overline{v^2}} = \sqrt{\frac{3RT}{M}}$ và giải thích ý nghĩa động học của nhiệt độ tuyệt đối $T$.

![Mô hình va chạm đàn hồi phân tử khí lên thành bình, công thức áp suất vi mô và động năng tịnh tiến trung bình phân tử](/diagrams/physics/phys-12-ctst-2.svg)

### 2. Kiến thức cốt lõi & Bản chất vật lí

> **[Định nghĩa]** **Áp suất chất khí** tác dụng lên thành bình là kết quả tổng hợp lực xung kích từ vô số vụ **va chạm đàn hồi** mỗi giây của các phân tử khí chuyển động hỗn loạn lên từng đơn vị diện tích thành bình. **Nhiệt độ tuyệt đối $T$** chính là **thước đo trực tiếp động năng tịnh tiến trung bình của phân tử khí** — hai khối khí khác loại (ví dụ $\text{H}_2$ và $\text{O}_2$) ở cùng nhiệt độ $T$ sẽ có **cùng động năng trung bình $\overline{E}_{\text{đ}}$**, nhưng phân tử nhẹ hơn phải chuyển động nhanh hơn!

#### 2.1. Công thức Áp suất Khí theo Mô hình Động học Phân tử

Xét khối khí gồm $N$ phân tử (mỗi phân tử có khối lượng $m$) chứa trong bình thể tích $V$, với mật độ phân tử $\mu = \frac{N}{V}$ ($\text{phân tử/m}^3$) và khối lượng riêng khí $\rho = \mu m = \frac{Nm}{V}$ ($\text{kg/m}^3$). Do chuyển động hỗn loạn đẳng hướng theo $3$ trục $Ox, Oy, Oz$ ($\overline{v_x^2} = \overline{v_y^2} = \overline{v_z^2} = \frac{1}{3}\overline{v^2}$), ta thu được hệ số đặc trưng $\frac{1}{3}$:

**Công thức cơ bản của Thuyết động học phân tử chất khí:**
$$p = \frac{1}{3}\mu m \overline{v^2} = \frac{1}{3}\rho\,\overline{v^2} = \frac{2}{3}\mu\,\overline{E}_{\text{đ}}$$

#### 2.2. Hằng số Boltzmann, Động năng Trung bình & Tốc độ Căn quân phương

Kết hợp với phương trình Clapeyron $pV = nRT = \frac{N}{N_A}RT$, định nghĩa **hằng số Boltzmann** $k = \frac{R}{N_A} \approx 1{,}38 \cdot 10^{-23}\text{ J/K}$ (với $N_A = 6{,}02 \cdot 10^{23}\text{ mol}^{-1}$):

**Liên hệ Áp suất – Mật độ phân tử & Động năng trung bình:**
$$p = \mu k T \qquad;\qquad \overline{E}_{\text{đ}} = \frac{1}{2}m\overline{v^2} = \frac{3}{2}kT$$

**Tốc độ căn quân phương (Root-Mean-Square Speed) của phân tử khí:**
$$v_{\text{rms}} = \sqrt{\overline{v^2}} = \sqrt{\frac{3kT}{m}} = \sqrt{\frac{3RT}{M}} = \sqrt{\frac{3p}{\rho}}$$

**Nội năng của $n$ mol khí lí tưởng đơn nguyên tử (He, Ne, Ar):**
$$U = N\,\overline{E}_{\text{đ}} = \frac{3}{2}nRT = \frac{3}{2}pV$$

| Đại lượng / Hằng số | Kí hiệu & Giá trị / Biểu thức | Đơn vị chuẩn SI | Phụ thuộc vào yếu tố nào? |
| :--- | :--- | :--- | :--- |
| Số Avogadro | $N_A = 6{,}02 \cdot 10^{23}$ | $\text{mol}^{-1}$ | Hằng số phổ quát (số phân tử trong $1\text{ mol}$) |
| Hằng số Boltzmann | $k = \frac{R}{N_A} = 1{,}38 \cdot 10^{-23}$ | $\text{J/K}$ | Hằng số khí tính cho **1 phân tử** |
| Mật độ phân tử | $\mu = \frac{N}{V} = \frac{p}{kT}$ | $\text{m}^{-3}$ | Tỉ lệ thuận với $p$, tỉ lệ nghịch với $T$ |
| Động năng tịnh tiến TB | $\overline{E}_{\text{đ}} = \frac{3}{2}kT$ | $\text{J}$ | **CHỈ phụ thuộc nhiệt độ tuyệt đối $T$**, độc lập bản chất khí! |
| Tốc độ căn quân phương | $v_{\text{rms}} = \sqrt{\frac{3RT}{M}}$ | $\text{m/s}$ | Tỉ lệ thuận với $\sqrt{T}$, tỉ lệ nghịch với $\sqrt{M}$ |

> **[Công thức trọng tâm]**
> - **Tại sao hệ số trong $p = \frac{2}{3}\mu\overline{E}_{\text{đ}}$ là $\frac{2}{3}$?** Vì $\overline{E}_{\text{đ}} = \frac{1}{2}m\overline{v^2} \Rightarrow m\overline{v^2} = 2\overline{E}_{\text{đ}}$, thay vào $p = \frac{1}{3}\mu m\overline{v^2}$ được ngay $p = \frac{2}{3}\mu\overline{E}_{\text{đ}}$!
> - **Mối liên hệ đơn vị khối lượng mol $M$ trong $v_{\text{rms}} = \sqrt{\frac{3RT}{M}}$:** Bắt buộc đổi $M$ sang **$\text{kg/mol}$**! Ví dụ: $\text{H}_2 \Rightarrow M = 0{,}002\text{ kg/mol}$; $\text{N}_2 \Rightarrow M = 0{,}028\text{ kg/mol}$; $\text{O}_2 \Rightarrow M = 0{,}032\text{ kg/mol}$!
> - **Cầu nối Vi mô – Vĩ mô:** Ở cùng áp suất $p$ và nhiệt độ $T$, mọi chất khí lí tưởng đều có cùng mật độ phân tử $\mu = \frac{p}{kT}$ (chính là **Định luật Avogadro**!).

### 3. Phân dạng bài tập & Phương pháp giải

#### Dạng 1: Tính động năng tịnh tiến trung bình $\overline{E}_{\text{đ}}$ và mật độ phân tử $\mu$
- **Nhận diện:** Cho nhiệt độ $t(^\circ\text{C})$ và áp suất $p$, yêu cầu tính $\overline{E}_{\text{đ}}$, $\mu$ hoặc số phân tử $N$ trong thể tích $V$.
- **Các bước giải:** **Bước 1:** Đổi ngay $T = t + 273$ và $p$ sang $\text{Pa}$ → **Bước 2:** Tính $\overline{E}_{\text{đ}} = \frac{3}{2}kT$ và $\mu = \frac{p}{kT}$ → **Bước 3:** Nếu hỏi tổng số phân tử trong bình, nhân $N = \mu V$ (nhớ đổi $V$ sang $\text{m}^3$).

#### Dạng 2: Tính và so sánh tốc độ căn quân phương $v_{\text{rms}}$
- **Nhận diện:** Cho nhiệt độ $T$ và loại khí (hoặc cho $p, \rho$), tính $v_{\text{rms}}$ hoặc lập tỉ số giữa hai loại khí / hai nhiệt độ.
- **Các bước giải:** **Bước 1:** Nếu cho $p$ và $\rho$, dùng ngay $v_{\text{rms}} = \sqrt{\frac{3p}{\rho}}$ (cực nhanh!) → **Bước 2:** Nếu cho $T$ và loại khí, đổi $M$ sang $\text{kg/mol}$ rồi tính $v_{\text{rms}} = \sqrt{\frac{3RT}{M}}$ → **Bước 3:** Khi so sánh hai khí ở cùng $T$, dùng tỉ số $\frac{v_1}{v_2} = \sqrt{\frac{M_2}{M_1}}$ (không cần đổi sang $\text{kg/mol}$!).

#### Dạng 3: Nội năng & Độ biến thiên nội năng khí lí tưởng đơn nguyên tử
- **Nhận diện:** Cho $n$ mol khí hiếm ($\text{He, Ne, Ar}$) thay đổi nhiệt độ từ $T_1$ lên $T_2$.
- **Các bước giải:** **Bước 1:** Tính $U = \frac{3}{2}nRT$ và $\Delta U = \frac{3}{2}nR\Delta T$ → **Bước 2:** Kết hợp với Định luật I Nhiệt động lực học $\Delta U = A + Q$ khi cần tính nhiệt lượng truyền vào khối khí!

> **[Ví dụ minh họa]** Tính động năng tịnh tiến trung bình và tốc độ căn quân phương $v_{\text{rms}}$ của các phân tử khí oxygen ($\text{O}_2$, $M = 32\text{ g/mol}$) ở nhiệt độ phòng $t = 27^\circ\text{C}$. Cho $k = 1{,}38 \cdot 10^{-23}\text{ J/K}$ và $R = 8{,}31\text{ J/(mol}\cdot\text{K)}$.
> - **Bước 1 (Đổi đơn vị chuẩn SI):** $T = 27 + 273 = 300\text{ K}$; $M = 32\text{ g/mol} = 0{,}032\text{ kg/mol}$.
> - **Bước 2 (Động năng tịnh tiến trung bình):** $\overline{E}_{\text{đ}} = \frac{3}{2}kT = 1{,}5 \cdot 1{,}38 \cdot 10^{-23} \cdot 300 = 6{,}21 \cdot 10^{-21}\text{ J}$.
> - **Bước 3 (Tốc độ căn quân phương):** $v_{\text{rms}} = \sqrt{\frac{3RT}{M}} = \sqrt{\frac{3 \cdot 8{,}31 \cdot 300}{0{,}032}} = \sqrt{233\,718{,}75} \approx 483{,}4\text{ m/s}$ (nhanh hơn cả tốc độ âm thanh trong không khí $\approx 340\text{ m/s}$!).

### 4. Bẫy đề thi, Mẹo giải nhanh & Ứng dụng thực tế

> **[Bẫy & Sai lầm thường gặp]**
> - **Bẫy 1 (Quên đổi $M$ từ $\text{g/mol}$ sang $\text{kg/mol}$ trong $v_{\text{rms}} = \sqrt{\frac{3RT}{M}}$):** Nếu thay $M = 32$ thay vì $0{,}032$, kết quả $v_{\text{rms}}$ bị nhỏ đi $\sqrt{1000} \approx 31{,}6$ lần (chỉ còn $\sim 15\text{ m/s}$ thay vì $\sim 483\text{ m/s}$ — kiểm tra cỡ số là phát hiện ngay!).
> - **Bẫy 2 (Tưởng khí nặng có động năng trung bình lớn hơn khí nhẹ ở cùng nhiệt độ):** Sai! Ở cùng nhiệt độ $T$, $\overline{E}_{\text{đ}} = \frac{3}{2}kT$ là **như nhau** cho mọi chất khí; khí nhẹ hơn đơn giản là bay nhanh hơn để bù lại khối lượng nhỏ!
> - **Bẫy 3 (Nhầm $\sqrt{\overline{v^2}}$ với vận tốc trung bình $\overline{v}$):** Giá trị trung bình của *bình phương vận tốc* $\overline{v^2}$ không bằng bình phương của *vận tốc trung bình* $(\overline{v})^2$; công thức áp suất luôn dùng $\overline{v^2}$ (vì động năng tỉ lệ với $v^2$).
> - **Bẫy 4 (Quên căn bậc hai khi tăng nhiệt độ tuyệt đối):** Muốn tốc độ căn quân phương $v_{\text{rms}}$ tăng lên **$2$ lần**, phải tăng nhiệt độ tuyệt đối $T$ lên **$4$ lần** (không phải $2$ lần!).

> **[Mẹo giải nhanh]**
> - **Ước lượng cỡ số $v_{\text{rms}}$ ở nhiệt độ phòng ($300\text{ K}$) để tự kiểm tra:** Khí không khí ($\text{N}_2, \text{O}_2$) cỡ **$480$–$520\text{ m/s}$**; khí siêu nhẹ $\text{H}_2$ cỡ **$1900\text{ m/s}$**! Nếu bấm máy ra $15\text{ m/s}$ hay $50\,000\text{ m/s}$ là chắc chắn nhầm đơn vị $M$!
> - **Cỡ số $\overline{E}_{\text{đ}}$ ở $300\text{ K}$:** Luôn khoảng $6{,}2 \cdot 10^{-21}\text{ J}$ (cỡ $10^{-21}\text{ J}$).
> - **Nhớ nhanh tỉ số khí quyển:** $\text{H}_2$ ($M = 2$) bay nhanh gấp $4$ lần $\text{O}_2$ ($M = 32$) và gấp $\sqrt{14} \approx 3{,}74$ lần $\text{N}_2$ ($M = 28$).

> **[Ứng dụng thực tế]** Công thức $v_{\text{rms}} = \sqrt{\frac{3RT}{M}}$ giải thích bí ẩn thiên văn học: tại sao Trái Đất giữ được bầu khí quyển giàu $\text{N}_2$ và $\text{O}_2$ nhưng lại **hầu như không còn khí $\text{H}_2$ và $\text{He}$ tự do** — vì các phân tử nhẹ $\text{H}_2, \text{He}$ có tốc độ nhiệt rất lớn nên phần đuôi phân bố vận tốc vượt qua tốc độ vũ trụ cấp II ($11{,}2\text{ km/s}$) và thoát dần ra ngoài không gian! Mặt Trăng có lực hấp dẫn yếu (tốc độ thoát chỉ $2{,}4\text{ km/s}$) nên không thể giữ được bất kì khí quyển nào.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Tính mật độ phân tử và động năng trung bình (Vật lí 12)",
                "prompt_markdown": r"Trong một bình kín chứa khí lí tưởng ở nhiệt độ $t = 27^\circ\text{C}$ và áp suất $p = 1{,}38 \cdot 10^5\text{ Pa}$. Cho hằng số Boltzmann $k = 1{,}38 \cdot 10^{-23}\text{ J/K}$. Tính mật độ phân tử khí $\mu$ (số phân tử trong $1\text{ m}^3$) và động năng tịnh tiến trung bình $\overline{E}_{\text{đ}}$ của mỗi phân tử khí.",
                "hint_markdown": r"Đổi $T = 27 + 273 = 300\text{ K}$, sau đó áp dụng $\mu = \frac{p}{kT}$ và $\overline{E}_{\text{đ}} = \frac{3}{2}kT$.",
                "solution_markdown": r"""**Bước 1. Đổi nhiệt độ sang thang Kelvin:**
$$T = 27 + 273 = 300\text{ K}.$$

**Bước 2. Mật độ phân tử khí trong bình:**
Từ $p = \mu k T$:
$$\mu = \frac{p}{kT} = \frac{1{,}38 \cdot 10^5}{1{,}38 \cdot 10^{-23} \cdot 300} = \frac{10^{28}}{300} \approx 3{,}33 \cdot 10^{25}\text{ phân tử/m}^3.$$

**Bước 3. Động năng tịnh tiến trung bình của mỗi phân tử:**
$$\overline{E}_{\text{đ}} = \frac{3}{2}kT = 1{,}5 \cdot 1{,}38 \cdot 10^{-23} \cdot 300 = 6{,}21 \cdot 10^{-21}\text{ J}.$$""",
            },
            {
                "source_label": "Thông hiểu · Tìm tốc độ căn quân phương từ áp suất và khối lượng riêng (Vật lí 12)",
                "prompt_markdown": r"Một bình chứa khí nitrogen ($\text{N}_2$) có khối lượng riêng $\rho = 1{,}2\text{ kg/m}^3$ và gây ra áp suất lên thành bình là $p = 10^5\text{ Pa}$. Tính trung bình của bình phương tốc độ $\overline{v^2}$ và tốc độ căn quân phương $v_{\text{rms}}$ của các phân tử khí trong bình.",
                "hint_markdown": r"Dùng trực tiếp dạng công thức áp suất theo khối lượng riêng $p = \frac{1}{3}\rho\overline{v^2}$, rút ra $v_{\text{rms}} = \sqrt{\frac{3p}{\rho}}$.",
                "solution_markdown": r"""**Bước 1. Tính trung bình của bình phương tốc độ phân tử:**
Từ công thức $p = \frac{1}{3}\rho\,\overline{v^2}$, suy ra:
$$\overline{v^2} = \frac{3p}{\rho} = \frac{3 \cdot 10^5}{1{,}2} = 2{,}5 \cdot 10^5\text{ m}^2/\text{s}^2.$$

**Bước 2. Tính tốc độ căn quân phương $v_{\text{rms}}$:**
$$v_{\text{rms}} = \sqrt{\overline{v^2}} = \sqrt{250\,000} = 500\text{ m/s}.$$""",
            },
            {
                "source_label": "Vận dụng · Nội năng khí đơn nguyên tử và so sánh tốc độ phân tử (Vật lí 12)",
                "prompt_markdown": r"Cho hằng số khí $R = 8{,}31\text{ J/(mol}\cdot\text{K)}$. (a) Tính nội năng của $n = 2\text{ mol}$ khí helium ($\text{He}$, khí lí tưởng đơn nguyên tử) ở nhiệt độ $t = 127^\circ\text{C}$. (b) Ở cùng một nhiệt độ $T$, tốc độ căn quân phương của phân tử khí hydrogen ($\text{H}_2, M_1 = 2\text{ g/mol}$) gấp bao nhiêu lần tốc độ căn quân phương của phân tử khí oxygen ($\text{O}_2, M_2 = 32\text{ g/mol}$)?",
                "hint_markdown": r"Phần (a) dùng $U = \frac{3}{2}nRT$ với $T = 400\text{ K}$. Phần (b) lập tỉ số từ $v_{\text{rms}} = \sqrt{\frac{3RT}{M}}$.",
                "solution_markdown": r"""**a) Nội năng của $2\text{ mol}$ khí helium đơn nguyên tử ở $t = 127^\circ\text{C}$:**
Đổi nhiệt độ tuyệt đối: $T = 127 + 273 = 400\text{ K}$.
$$U = \frac{3}{2}nRT = 1{,}5 \cdot 2 \cdot 8{,}31 \cdot 400 = 9972\text{ J} \approx 9{,}97\text{ kJ}.$$

**b) Tỉ số tốc độ căn quân phương giữa $\text{H}_2$ và $\text{O}_2$ ở cùng nhiệt độ $T$:**
Vì $v_{\text{rms}} = \sqrt{\frac{3RT}{M}}$ tỉ lệ nghịch với $\sqrt{M}$ nên:
$$\frac{v_{\text{rms}}(\text{H}_2)}{v_{\text{rms}}(\text{O}_2)} = \sqrt{\frac{M(\text{O}_2)}{M(\text{H}_2)}} = \sqrt{\frac{32}{2}} = \sqrt{16} = 4\text{ lần}.$$""",
            },
        ],
        "quiz": [
            _mc(
                r"Biểu thức đúng tính áp suất chất khí $p$ theo mật độ phân tử $\mu$, khối lượng một phân tử $m$ và trung bình bình phương tốc độ $\overline{v^2}$ là:",
                [
                    r"$p = \mu m \overline{v^2}$",
                    r"$p = \frac{1}{2}\mu m \overline{v^2}$",
                    r"$p = \frac{1}{3}\mu m \overline{v^2}$",
                    r"$p = \frac{2}{3}\mu m \overline{v^2}$",
                ],
                2,
                r"Do phân tử chuyển động hỗn loạn đẳng hướng theo $3$ phương không gian nên hệ số là $\frac{1}{3}$: $p = \frac{1}{3}\mu m \overline{v^2} = \frac{2}{3}\mu\overline{E}_{\text{đ}}$.",
            ),
            _mc(
                r"Động năng tịnh tiến trung bình $\overline{E}_{\text{đ}}$ của một phân tử khí lí tưởng phụ thuộc trực tiếp vào đại lượng nào?",
                [
                    r"Chỉ phụ thuộc vào nhiệt độ tuyệt đối $T$ ($\overline{E}_{\text{đ}} = \frac{3}{2}kT$)",
                    r"Chỉ phụ thuộc vào khối lượng mol $M$ của chất khí",
                    r"Phụ thuộc vào thể tích bình chứa $V$",
                    r"Phụ thuộc vào mật độ phân tử $\mu$",
                ],
                0,
                r"Theo thuyết động học phân tử, $\overline{E}_{\text{đ}} = \frac{3}{2}kT$ chỉ phụ thuộc duy nhất vào nhiệt độ tuyệt đối $T$.",
            ),
            _mc(
                r"Hai bình kín khác nhau chứa khí $\text{He}$ và khí $\text{N}_2$ ở **cùng một nhiệt độ**. So sánh động năng tịnh tiến trung bình của phân tử hai khí này:",
                [
                    r"Phân tử $\text{N}_2$ có động năng trung bình lớn hơn vì nặng hơn",
                    r"Phân tử $\text{He}$ có động năng trung bình lớn hơn vì bay nhanh hơn",
                    r"Phân tử hai khí có động năng tịnh tiến trung bình bằng nhau",
                    r"Không so sánh được nếu chưa biết áp suất hai bình",
                ],
                2,
                r"Cùng nhiệt độ $T$ nên $\overline{E}_{\text{đ}} = \frac{3}{2}kT$ của hai khí hoàn toàn bằng nhau.",
            ),
            _mc(
                r"Để tốc độ căn quân phương $v_{\text{rms}}$ của các phân tử một khối khí lí tưởng tăng lên gấp **đôi**, cần tăng nhiệt độ tuyệt đối $T$ của khối khí lên gấp bao nhiêu lần?",
                [r"$2$ lần", r"$4$ lần", r"$\sqrt{2}$ lần", r"$8$ lần"],
                1,
                r"Vì $v_{\text{rms}} = \sqrt{\frac{3RT}{M}} \propto \sqrt{T}$, muốn $v_{\text{rms}}$ tăng $2$ lần thì $T$ phải tăng $2^2 = 4$ lần.",
            ),
            _tf(
                r"Xét một khối khí lí tưởng đơn nguyên tử đựng trong bình kín ở nhiệt độ tuyệt đối $T$ và áp suất $p$, mật độ phân tử là $\mu$. Xét các nhận định sau:",
                [
                    r"Áp suất khí liên hệ với mật độ phân tử và nhiệt độ qua công thức $p = \mu k T$.",
                    r"Nếu nung nóng đẳng tích khối khí để $T$ tăng gấp đôi thì động năng tịnh tiến trung bình của phân tử tăng gấp đôi.",
                    r"Khi $T$ tăng gấp đôi (đẳng tích), tốc độ căn quân phương $v_{\text{rms}}$ cũng tăng gấp đôi.",
                    r"Nội năng của $n$ mol khí lí tưởng đơn nguyên tử là $U = \frac{3}{2}nRT$.",
                ],
                [True, True, False, True],
                r"a) Đúng: $p = \mu k T$. b) Đúng: $\overline{E}_{\text{đ}} = \frac{3}{2}kT \propto T$. c) Sai: $v_{\text{rms}} \propto \sqrt{T}$ nên chỉ tăng $\sqrt{2}$ lần. d) Đúng: $U = N \cdot \frac{3}{2}kT = \frac{3}{2}nRT$.",
            ),
            _sa(
                r"Một lượng khí lí tưởng có khối lượng riêng $\rho = 1{,}2\text{ kg/m}^3$ và áp suất $p = 10^5\text{ Pa}$. Tốc độ căn quân phương $v_{\text{rms}}$ của các phân tử khí bằng bao nhiêu $\text{m/s}$?",
                ["500"],
                500.0,
                r"Từ $p = \frac{1}{3}\rho\overline{v^2} \Rightarrow v_{\text{rms}} = \sqrt{\frac{3p}{\rho}} = \sqrt{\frac{3 \cdot 10^5}{1{,}2}} = \sqrt{250\,000} = 500\text{ m/s}$.",
                unit="m/s",
            ),
            _sa(
                r"Ở cùng một nhiệt độ tuyệt đối $T$, tốc độ căn quân phương của phân tử khí hydrogen ($\text{H}_2$, $M = 2\text{ g/mol}$) gấp bao nhiêu lần tốc độ căn quân phương của phân tử khí oxygen ($\text{O}_2$, $M = 32\text{ g/mol}$)?",
                ["4", "4,0", "4.0"],
                4.0,
                r"Tỉ số $\frac{v_{\text{rms}}(\text{H}_2)}{v_{\text{rms}}(\text{O}_2)} = \sqrt{\frac{32}{2}} = 4$.",
                unit="lần",
            ),
        ],
    },

    # =========================================================================
    # VẬT LÍ LỚP 12 — CHƯƠNG III: TỪ TRƯỜNG & CẢM ỨNG ĐIỆN TỪ
    # =========================================================================
    {
        "id": "phys-12-kntt-3",
        "subject_id": "physics",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương III: Từ trường & Cảm ứng điện từ",
        "title": "Từ trường, Cảm ứng từ B & Lực từ tác dụng lên dây dẫn mang dòng điện",
        "summary": "Khái niệm từ trường, đường sức từ của nam châm và dòng điện, vectơ cảm ứng từ B (Tesla), công thức lực từ F = BIl sinα, quy tắc bàn tay trái, thí nghiệm cân từ trường và moment ngẫu lực từ tác dụng lên khung dây.",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1205,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Sau bài học này, học sinh nắm vững và vận dụng được:
> - Nêu được khái niệm **từ trường**, tính chất cơ bản của từ trường, đặc điểm của **đường sức từ** (nam châm thẳng, nam châm chữ U, dòng điện thẳng, khung dây tròn, ống dây) và khái niệm **từ trường đều**.
> - Định nghĩa chính xác **cảm ứng từ $B$** ($\text{T}$ — Tesla) thông qua thí nghiệm đo lực từ tác dụng lên đoạn dây dẫn mang dòng điện.
> - Vận dụng thành thạo **Quy tắc bàn tay trái** xác định hướng lực từ, công thức $F = B I l \sin\alpha$ để giải bài toán cân bằng thanh dẫn trong từ trường đều và moment lực quay khung dây động cơ điện.

![Sơ đồ đường sức từ nam châm – dòng điện, Quy tắc bàn tay trái xác định lực từ F = BIl sin alpha và cân bằng khung dây](/diagrams/physics/phys-12-kntt-3.svg)

### 2. Kiến thức cốt lõi & Bản chất vật lí

> **[Định nghĩa]** **Từ trường** là trường lực gây ra bởi dòng điện hoặc nam châm, là dạng vật chất tồn tại xung quanh dòng điện hoặc nam châm mà biểu hiện cụ thể là sự xuất hiện của **lực từ** tác dụng lên một dòng điện hay một nam châm khác đặt trong nó. **Đường sức từ** là những đường cong khép kín (hoặc vô hạn ở hai đầu), không bao giờ cắt nhau; ở bên ngoài nam châm, đường sức từ đi ra ở cực Bắc ($N$) và đi vào ở cực Nam ($S$).

#### 2.1. Vectơ Cảm ứng từ $\vec{B}$ & Từ trường đều

- **Vectơ cảm ứng từ $\vec{B}$** tại một điểm đặc trưng cho từ trường về phương diện tác dụng lực: có hướng trùng với hướng cực Bắc của kim nam châm nhỏ nằm cân bằng tại điểm đó (tiếp tuyến đường sức từ), có độ lớn đo bằng thương số $B = \frac{F}{I l \sin\alpha}$ (đơn vị chuẩn SI là **Tesla, kí hiệu $\text{T}$**).
- **Từ trường đều** (VD: khoảng không gian giữa hai cực nam châm chữ U hoặc bên trong lòng ống dây điện dài) là từ trường có vectơ cảm ứng từ $\vec{B}$ như nhau tại mọi điểm: các đường sức từ là những **đường thẳng song song, cách đều nhau và cùng chiều**.

#### 2.2. Lực từ tác dụng lên đoạn dây mang dòng điện & Quy tắc bàn tay trái

**Lực từ tác dụng lên đoạn dây mang dòng $I$ hợp $\vec{B}$ góc $\alpha$:**
$$F = B \cdot I \cdot l \cdot \sin\alpha$$

**Định nghĩa cảm ứng từ $B$ (dây đặt vuông góc $\vec{B}$):**
$$B = \frac{F_{\max}}{I \cdot l}$$

**Moment ngẫu lực từ cực đại lên khung dây diện tích $S$:**
$$M_{\max} = N \cdot B \cdot I \cdot S$$

| Đối tượng / Quy tắc | Cách xác định hướng | Đặc điểm & Công thức bổ trợ |
| :--- | :--- | :--- |
| **Quy tắc nắm tay phải** (tìm chiều $\vec{B}$ dòng điện) | Nắm bàn tay phải: với **dây thẳng**, ngón cái chỉ chiều $I \Rightarrow 4$ ngón khum chỉ chiều đường sức từ tròn; với **ống dây**, $4$ ngón khum chỉ chiều $I \Rightarrow$ ngón cái chỉ cực Bắc $N$ (chiều $\vec{B}$ trong lòng ống) | Kí hiệu quy ước mặt phẳng giấy: $\odot$ là hướng **đi ra** (về phía mắt), $\otimes$ là hướng **đi vào** (vuông góc vào trang giấy) |
| **Quy tắc bàn tay trái** (tìm chiều lực từ $\vec{F}$) | Đặt bàn tay trái duỗi thẳng: để đường sức từ **đâm xuyên vào lòng bàn tay**, chiều từ cổ tay đến $4$ ngón tay chỉ **chiều dòng điện $I$**, khi đó **ngón cái choãi ra $90^\circ$** chỉ chiều lực từ $\vec{F}$ | Vectơ $\vec{F}$ luôn **vuông góc** với cả $\vec{B}$ lẫn đoạn dây dòng điện $\vec{I}$! |
| **Trường hợp $\alpha = 0^\circ$ hoặc $180^\circ$** | Dây dẫn nằm **song song** với đường sức từ $\vec{B}$ | $\sin\alpha = 0 \Rightarrow F = 0$ (từ trường không tác dụng lực lên dây!) |
| **Trường hợp $\alpha = 90^\circ$** | Dây dẫn nằm **vuông góc** với đường sức từ $\vec{B}$ | $\sin\alpha = 1 \Rightarrow F_{\max} = BIl$ (lực từ đạt cực đại) |
| **Cảm ứng từ dòng điện chuẩn** (tham khảo nhanh) | Dây thẳng dài: $B = 2\cdot 10^{-7}\frac{I}{r}$; Trong ống dây dài: $B = 4\pi\cdot 10^{-7}\frac{N}{L}I$ | $1\text{ T} = 1\text{ N/(A}\cdot\text{m)}$; từ trường Trái Đất cỡ $3\text{–}5\cdot 10^{-5}\text{ T}$ |

> **[Công thức trọng tâm]**
> - **Mối quan hệ vuông góc 3 chiều:** Lực từ $\vec{F}$ luôn vuông góc với mặt phẳng chứa đoạn dây và $\vec{B}$ ($\vec{F} \perp \vec{I}$ và $\vec{F} \perp \vec{B}$). Nếu đổi chiều dòng điện $I$ HOẶC đổi chiều từ trường $\vec{B}$ thì lực từ $\vec{F}$ **đảo ngược chiều**; nếu đổi chiều **cả hai** cùng lúc thì chiều $\vec{F}$ **không đổi**!
> - **Thí nghiệm cân từ trường (SGK GDPT 2018):** Treo khung dây có cạnh đáy dài $l$ vuông góc $\vec{B}$ của nam châm đặt trên cân điện tử: khi bật dòng $I$, số chỉ cân thay đổi một lượng $\Delta m \Rightarrow F = \Delta m \cdot g = N B I l \Rightarrow B = \frac{\Delta m \cdot g}{N I l}$.
> - **Cảm ứng từ $B$ là đặc trưng của bản thân từ trường**, hoàn toàn **không phụ thuộc** vào $I$, $l$ hay $F$ của đoạn dây thử đặt vào!

### 3. Phân dạng bài tập & Phương pháp giải

#### Dạng 1: Tính lực từ $F$, cảm ứng từ $B$ và xác định hướng bằng Quy tắc bàn tay trái
- **Nhận diện:** Cho $B, I, l, \alpha$ tìm $F$ (hoặc tìm $B$) và vẽ vectơ lực từ $\vec{F}$.
- **Các bước giải:** **Bước 1:** Quy đổi mọi đại lượng về SI ($l$ sang $\text{m}$, $I$ sang $\text{A}$, $B$ sang $\text{T}$ — chú ý $1\text{ mT} = 10^{-3}\text{ T}$) → **Bước 2:** Kiểm tra chính xác góc $\alpha$ là góc giữa **đoạn dây mang dòng điện** và **vectơ $\vec{B}$** → **Bước 3:** Tính $F = BIl\sin\alpha$ và dùng tay trái xác định chiều (luôn kiểm tra lại $\vec{F}$ có vuông góc với cả $\vec{B}$ và $\vec{I}$ không!).

#### Dạng 2: Bài toán cân bằng thanh kim loại mang dòng điện treo dây hoặc đặt trên ray
- **Nhận diện:** Thanh dẫn khối lượng $m$, dài $l$ đặt nằm ngang trong từ trường đều $\vec{B}$, hỏi dòng $I$ để lực căng dây bằng $0$, góc lệch dây treo $\theta$, hoặc lực căng dây khi đổi chiều dòng.
- **Các bước giải:** **Bước 1:** Vẽ giản đồ lực tác dụng lên thanh: trọng lực $\vec{P}$ (hướng xuống), lực từ $\vec{F}$ (dùng tay trái xác định hướng lên/xuống/ngang), lực căng dây $\vec{T}$ (hoặc phản lực $\vec{N}$ và ma sát) → **Bước 2:** Viết điều kiện cân bằng $\vec{P} + \vec{F} + \sum \vec{T} = \vec{0}$ → **Bước 3:** Chiếu lên hai phương vuông góc:
  - Nếu $\vec{F}$ hướng lên (cân bằng $\vec{P}$ để dây chùng $T = 0$): $BIl = mg \Rightarrow I = \frac{mg}{Bl}$.
  - Nếu $\vec{B}$ thẳng đứng thì $\vec{F}$ nằm ngang đẩy thanh lệch góc $\theta$: $\tan\theta = \frac{F}{P} = \frac{BIl}{mg}$.

#### Dạng 3: Khung dây mang dòng điện trong từ trường đều & Đo cảm ứng từ bằng cân điện tử
- **Nhận diện:** Khung chữ nhật gồm $N$ vòng có dòng $I$ đặt trong từ trường đều, hoặc thí nghiệm cân điện tử đo $B$.
- **Các bước giải:** **Bước 1:** Tính lực từ lên từng cạnh (chú ý các cạnh song song $\vec{B}$ có $F = 0$; hai cạnh vuông góc $\vec{B}$ chịu cặp lực ngược chiều tạo ngẫu lực quay!) → **Bước 2:** Tính moment ngẫu lực từ $M = N B I S \sin\theta$ (với $\theta$ là góc giữa pháp tuyến $\vec{n}$ và $\vec{B}$, đạt cực đại $N B I S$ khi mặt phẳng khung song song $\vec{B}$).

> **[Ví dụ minh họa]** Một đoạn dây dẫn thẳng dài $l = 40\text{ cm}$ mang dòng điện không đổi $I = 5\text{ A}$ đặt trong một từ trường đều có cảm ứng từ $B = 0{,}2\text{ T}$. Tính độ lớn lực từ tác dụng lên đoạn dây khi dây hợp với vectơ cảm ứng từ $\vec{B}$ góc $\alpha = 30^\circ$ và khi đặt dây vuông góc với đường sức từ.
> - **Bước 1 (Đổi đơn vị):** $l = 40\text{ cm} = 0{,}4\text{ m}$.
> - **Bước 2 (Khi $\alpha = 30^\circ$):** $F = B I l \sin 30^\circ = 0{,}2 \cdot 5 \cdot 0{,}4 \cdot 0{,}5 = 0{,}2\text{ N}$.
> - **Bước 3 (Khi $\alpha = 90^\circ$):** $F_{\max} = B I l \sin 90^\circ = 0{,}2 \cdot 5 \cdot 0{,}4 \cdot 1 = 0{,}4\text{ N}$.

### 4. Bẫy đề thi, Mẹo giải nhanh & Ứng dụng thực tế

> **[Bẫy & Sai lầm thường gặp]**
> - **Bẫy 1 (Dùng nhầm tay phải thay cho tay trái khi tìm chiều lực từ):** Nhớ câu thần chú: **"Trái tìm Lực – Phải tìm Từ trường"** (tay **trái** xác định **lực từ**, tay **phải** xác định **chiều đường sức từ $\vec{B}$**!).
> - **Bẫy 2 (Tưởng cảm ứng từ $B$ tỉ lệ nghịch với dòng điện $I$):** Nhìn công thức $B = \frac{F}{Il}$, học sinh dễ ngộ nhận tăng $I$ lên $2$ lần thì $B$ giảm $2$ lần. Sai hoàn toàn! Khi tăng $I$ lên $2$ lần, lực từ $F$ cũng tăng $2$ lần nên thương số $B = F/(Il)$ **không đổi**!
> - **Bẫy 3 (Quên nhân số vòng dây $N$ khi khung có $N$ vòng):** Nếu khung dây đặt trên cân điện tử có $N = 100$ vòng dây thì tổng chiều dài chịu lực là $N \cdot l$, nên $F = N B I l$!
> - **Bẫy 4 (Quên đếm $2$ sợi dây treo thanh dẫn):** Một thanh dẫn treo cân bằng bởi **hai dây** song song thì tổng lực căng là $2T$, nên lực căng trên **mỗi dây** bằng $\frac{P \pm F}{2}$!

> **[Mẹo giải nhanh]**
> - **Nhớ nhanh chiều $\odot$ và $\otimes$ như hình mũi tên bay:** Mũi tên bay thẳng về phía mắt ta thấy **chấm nhọn đầu mũi tên** ($\odot$ — đi ra); mũi tên bay đi xa vào trong trang giấy ta thấy **đuôi lông chữ thập** ($\otimes$ — đi vào)!
> - **Kiểm tra nhanh trường hợp $\vec{B}$ song song mặt phẳng ngang hay thẳng đứng:** Nếu $\vec{B}$ nằm ngang (vuông góc thanh ngang) thì lực từ hướng **thẳng đứng** (lên hoặc xuống, làm thay đổi lực căng dây hoặc cân bằng trọng lực); nếu $\vec{B}$ hướng thẳng đứng thì lực từ hướng **nằm ngang** (kéo dây treo lệch góc $\theta$ với $\tan\theta = F/P$).

> **[Ứng dụng thực tế]** Nguyên lí lực từ tác dụng lên khung dây mang dòng điện là trái tim của **động cơ điện một chiều** (quạt điện, xe máy điện, máy khoan), **loa điện động** (dòng điện âm tần chạy qua cuộn dây trong khe từ trường nam châm vĩnh cửu làm màng loa rung phát ra âm thanh), đồng hồ đo điện kim chỉ thị (ampe kế khung quay) và hệ thống **tàu đệm từ Maglev** siêu tốc.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Xác định cảm ứng từ B và độ lớn lực từ (Vật lí 12)",
                "prompt_markdown": r"Một đoạn dây dẫn thẳng dài $l = 25\text{ cm}$ mang dòng điện không đổi $I = 8\text{ A}$ đặt vuông góc với các đường sức từ của một từ trường đều thì chịu một lực từ có độ lớn $F = 0{,}6\text{ N}$. (a) Tính cảm ứng từ $B$ của từ trường đều đó. (b) Nếu giữ nguyên cường độ dòng điện và xoay đoạn dây để nó hợp với vectơ cảm ứng từ góc $\alpha = 30^\circ$ thì lực từ tác dụng lên dây lúc này bằng bao nhiêu?",
                "hint_markdown": r"Đổi $l = 0{,}25\text{ m}$; sử dụng $F = BIl\sin\alpha$ cho cả hai trường hợp $\alpha = 90^\circ$ và $\alpha = 30^\circ$.",
                "solution_markdown": r"""**a) Cảm ứng từ $B$ của từ trường đều:**
Đổi $l = 25\text{ cm} = 0{,}25\text{ m}$. Vì dây đặt vuông góc với $\vec{B}$ ($\alpha = 90^\circ, \sin 90^\circ = 1$):
$$B = \frac{F}{I \cdot l \cdot \sin 90^\circ} = \frac{0{,}6}{8 \cdot 0{,}25} = \frac{0{,}6}{2} = 0{,}3\text{ T}.$$

**b) Độ lớn lực từ khi dây hợp với $\vec{B}$ góc $\alpha = 30^\circ$:**
$$F' = B I l \sin 30^\circ = 0{,}3 \cdot 8 \cdot 0{,}25 \cdot 0{,}5 = 0{,}3\text{ N}.$$""",
            },
            {
                "source_label": "Thông hiểu · Thanh kim loại mang dòng điện treo cân bằng trong từ trường (Vật lí 12)",
                "prompt_markdown": r"Một thanh đồng thẳng dài $l = 50\text{ cm}$, khối lượng $m = 20\text{ g}$ được treo nằm ngang bởi hai sợi dây dẫn mảnh, nhẹ, không dãn đặt trong từ trường đều có vectơ cảm ứng từ $\vec{B}$ nằm ngang, vuông góc với thanh và có độ lớn $B = 0{,}4\text{ T}$ (lấy $g = 10\text{ m/s}^2$). (a) Tìm cường độ dòng điện $I$ chạy qua thanh (với chiều thích hợp) để lực căng ở hai dây treo bằng $0$. (b) Nếu giữ nguyên độ lớn $I$ trên nhưng đảo ngược chiều dòng điện thì lực căng của mỗi sợi dây treo bằng bao nhiêu?",
                "hint_markdown": r"Đổi $l = 0{,}5\text{ m}, m = 0{,}02\text{ kg}$. Để dây không căng ($T = 0$), lực từ phải hướng thẳng đứng lên trên và $BIl = mg$. Khi đổi chiều $I$, lực từ hướng xuống nên $2T = P + F$.",
                "solution_markdown": r"""**a) Cường độ dòng điện để lực căng dây bằng $0$:**
Trọng lượng của thanh đồng là $P = mg = 0{,}02 \cdot 10 = 0{,}2\text{ N}$.
Để hai dây treo không bị căng ($T = 0$), lực từ $\vec{F}$ phải hướng thẳng đứng **lên trên** và cân bằng với trọng lực $\vec{P}$:
$$F = P \iff B I l = mg \Rightarrow I = \frac{0{,}2}{0{,}4 \cdot 0{,}5} = 1\text{ A}.$$

**b) Lực căng mỗi sợi dây khi đảo ngược chiều dòng điện:**
Khi đảo ngược chiều $I$, lực từ $\vec{F}$ đổi chiều hướng thẳng đứng **xuống dưới** cùng chiều với trọng lực $\vec{P}$ (độ lớn vẫn $F = 0{,}2\text{ N}$). Điều kiện cân bằng của thanh:
$$2T = P + F = 0{,}2 + 0{,}2 = 0{,}4\text{ N} \Rightarrow T = 0{,}2\text{ N}.$$""",
            },
            {
                "source_label": "Vận dụng · Ngẫu lực từ tác dụng lên khung dây chữ nhật (Vật lí 12)",
                "prompt_markdown": r"Một khung dây dẫn phẳng hình chữ nhật $ABCD$ có cạnh $AB = CD = a = 20\text{ cm}$, $BC = DA = b = 10\text{ cm}$ gồm $1$ vòng dây được đặt trong từ trường đều $B = 0{,}5\text{ T}$ sao cho mặt phẳng khung song song với các đường sức từ và cạnh $AB$ vuông góc với $\vec{B}$. Cho dòng điện không đổi $I = 4\text{ A}$ chạy qua khung. Tính lực từ tác dụng lên từng cạnh của khung và moment ngẫu lực từ làm quay khung.",
                "hint_markdown": r"Hai cạnh $BC, DA$ song song với $\vec{B}$ nên lực từ bằng $0$. Hai cạnh $AB, CD$ vuông góc với $\vec{B}$ chịu cặp lực ngược chiều tạo ngẫu lực có cánh tay đòn bằng $b$, tức $M = F_a \cdot b = BIS$.",
                "solution_markdown": r"""**Bước 1. Lực từ tác dụng lên hai cạnh $BC$ và $DA$:**
Vì mặt phẳng khung song song với $\vec{B}$ và $AB \perp \vec{B}$ nên hai cạnh $BC, DA$ nằm **song song** với các đường sức từ ($\alpha = 0^\circ$ hoặc $180^\circ$):
$$F_{BC} = F_{DA} = B I b \sin 0^\circ = 0\text{ N}.$$

**Bước 2. Lực từ tác dụng lên hai cạnh $AB$ và $CD$ ($a = 0{,}2\text{ m}$):**
Cả hai cạnh đều vuông góc với $\vec{B}$ ($\alpha = 90^\circ$), có dòng điện ngược chiều nhau nên chịu hai lực từ song song, ngược chiều, vuông góc mặt phẳng khung và cùng độ lớn:
$$F_{AB} = F_{CD} = B I a = 0{,}5 \cdot 4 \cdot 0{,}2 = 0{,}4\text{ N}.$$

**Bước 3. Moment ngẫu lực từ làm quay khung:**
Khoảng cách giữa hai giá lực bằng cạnh $b = 0{,}1\text{ m}$:
$$M = F_{AB} \cdot b = 0{,}4 \cdot 0{,}1 = 0{,}04\text{ N}\cdot\text{m}.$$
(Kiểm tra bằng công thức diện tích $S = ab = 0{,}02\text{ m}^2$: $M = B I S = 0{,}5 \cdot 4 \cdot 0{,}02 = 0{,}04\text{ N}\cdot\text{m}$.)""",
            },
        ],
        "quiz": [
            _mc(
                r"Đơn vị chuẩn của **cảm ứng từ $B$** trong hệ đo lường quốc tế SI là:",
                [r"Vêbe ($\text{Wb}$)", r"Tesla ($\text{T}$)", r"Vôn ($\text{V}$)", r"Henry ($\text{H}$)"],
                1,
                r"Cảm ứng từ $B$ có đơn vị là Tesla ($\text{T}$); còn Vêbe ($\text{Wb}$) là đơn vị của từ thông $\Phi$.",
            ),
            _mc(
                r"Đặt một đoạn dây dẫn thẳng mang dòng điện $I$ nằm **song song** với các đường sức từ của một từ trường đều $\vec{B}$. Độ lớn lực từ tác dụng lên đoạn dây bằng:",
                [r"$BIl$", r"$\frac{1}{2}BIl$", r"$0$", r"$2BIl$"],
                2,
                r"Khi dây song song đường sức từ ($\alpha = 0^\circ$ hoặc $180^\circ$), $\sin\alpha = 0 \Rightarrow F = BIl\sin\alpha = 0$.",
            ),
            _mc(
                r"Theo **Quy tắc bàn tay trái** xác định hướng lực từ tác dụng lên đoạn dây mang dòng điện, chiều của **ngón tay cái choãi ra $90^\circ$** chỉ:",
                [
                    r"Chiều của đường sức từ $\vec{B}$",
                    r"Chiều của dòng điện $I$ chạy trong dây",
                    r"Chiều của lực từ $\vec{F}$ tác dụng lên đoạn dây",
                    r"Chiều chuyển động của các electron tự do",
                ],
                2,
                r"Đặt bàn tay trái sao cho $\vec{B}$ đâm vào lòng bàn tay, chiều từ cổ tay đến bốn ngón tay là chiều dòng $I$, khi đó ngón cái choãi $90^\circ$ chỉ chiều lực từ $\vec{F}$.",
            ),
            _mc(
                r"Trong một từ trường đều, nếu giữ nguyên chiều dài đoạn dây đặt vuông góc với $\vec{B}$ nhưng tăng cường độ dòng điện chạy qua dây lên gấp **đôi**, thì cảm ứng từ $B$ tại vị trí đặt dây sẽ:",
                [
                    r"Tăng lên gấp đôi",
                    r"Giảm đi một nửa",
                    r"Không thay đổi",
                    r"Tăng lên gấp bốn lần",
                ],
                2,
                r"Cảm ứng từ $B$ là đặc trưng của bản thân từ trường tại điểm xét, không phụ thuộc vào cường độ dòng điện thử $I$ (khi $I$ tăng $2$ lần thì $F$ cũng tăng $2$ lần để $B = F/(Il)$ không đổi).",
            ),
            _tf(
                r"Một đoạn dây dẫn thẳng dài $l = 0{,}2\text{ m}$ mang dòng điện $I = 5\text{ A}$ đặt trong từ trường đều có cảm ứng từ $B = 0{,}5\text{ T}$. Xét các nhận định sau:",
                [
                    r"Lực từ cực đại có thể tác dụng lên đoạn dây là $0{,}5\text{ N}$.",
                    r"Lực từ luôn có phương vuông góc với cả vectơ cảm ứng từ $\vec{B}$ lẫn đoạn dây dẫn.",
                    r"Khi đoạn dây hợp với $\vec{B}$ góc $30^\circ$, độ lớn lực từ bằng $0{,}25\text{ N}$.",
                    r"Nếu đồng thời đổi chiều cả dòng điện $I$ và chiều từ trường $\vec{B}$ thì lực từ $\vec{F}$ sẽ đảo ngược chiều.",
                ],
                [True, True, True, False],
                r"a) Đúng: $F_{\max} = BIl = 0{,}5 \cdot 5 \cdot 0{,}2 = 0{,}5\text{ N}$. b) Đúng: $\vec{F} \perp \vec{B}$ và $\vec{F} \perp \vec{I}$. c) Đúng: $F = 0{,}5\sin 30^\circ = 0{,}25\text{ N}$. d) Sai: đổi chiều đồng thời cả $I$ và $\vec{B}$ thì chiều lực từ $\vec{F}$ **giữ nguyên không đổi**.",
            ),
            _sa(
                r"Một đoạn dây dẫn thẳng dài $l = 0{,}5\text{ m}$ mang dòng điện $I = 4\text{ A}$ đặt vuông góc với vectơ cảm ứng từ $\vec{B}$ của một từ trường đều có độ lớn $B = 0{,}3\text{ T}$. Độ lớn lực từ tác dụng lên đoạn dây bằng bao nhiêu $\text{N}$?",
                ["0,6", "0.6"],
                0.6,
                r"Áp dụng công thức lực từ: $F = B I l \sin 90^\circ = 0{,}3 \cdot 4 \cdot 0{,}5 = 0{,}6\text{ N}$.",
                unit="N",
            ),
            _sa(
                r"Một thanh kim loại thẳng dài $l = 0{,}4\text{ m}$, khối lượng $m = 40\text{ g}$ đặt nằm ngang vuông góc với các đường sức từ ngang có cảm ứng từ $B = 0{,}5\text{ T}$ (lấy $g = 10\text{ m/s}^2$). Để lực từ hướng lên cân bằng hoàn toàn với trọng lực của thanh, cường độ dòng điện chạy qua thanh phải bằng bao nhiêu $\text{A}$?",
                ["2", "2,0", "2.0"],
                2.0,
                r"Cân bằng lực: $BIl = mg \Rightarrow I = \frac{0{,}04 \cdot 10}{0{,}5 \cdot 0{,}4} = \frac{0{,}4}{0{,}2} = 2\text{ A}$.",
                unit="A",
            ),
        ],
    },

    {
        "id": "phys-12-cam-ung-ac",
        "subject_id": "physics",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương III: Từ trường & Cảm ứng điện từ",
        "title": "Cảm ứng điện từ, Suất điện động cảm ứng, Dòng điện xoay chiều & Sóng điện từ",
        "summary": "Từ thông Φ = NBScosα, hiện tượng cảm ứng điện từ, Định luật Lenz, Định luật Faraday e_c = -ΔΦ/Δt, nguyên tắc tạo dòng điện xoay chiều, giá trị hiệu dụng, máy biến áp, truyền tải điện năng và bản chất sóng điện từ.",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1206,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Sau bài học này, học sinh nắm vững và vận dụng được:
> - Định nghĩa **từ thông $\Phi$** ($\text{Wb}$), nêu điều kiện xuất hiện dòng điện cảm ứng và vận dụng **Định luật Lenz** xác định chiều dòng điện cảm ứng, **Định luật Faraday** tính độ lớn suất điện động cảm ứng $\lvert e_c \rvert = \left\lvert \frac{\Delta\Phi}{\Delta t} \right\rvert$.
> - Giải thích nguyên tắc tạo ra **dòng điện xoay chiều** hình sin bằng khung dây quay đều trong từ trường; nắm vững ý nghĩa **giá trị hiệu dụng** ($I = I_0/\sqrt{2}$, $U = U_0/\sqrt{2}$), **máy biến áp** và giảm hao phí truyền tải điện năng.
> - Trình bày được mô hình **điện từ trường** và đặc điểm cốt lõi của **sóng điện từ** (sóng ngang, truyền trong chân không với $c = 3\cdot 10^8\text{ m/s}$, $\vec{E} \perp \vec{B} \perp \vec{v}$ và đồng pha).

![Sơ đồ Định luật Faraday – Lenz, đồ thị dòng điện xoay chiều hình sin, máy biến áp và sóng điện từ (E, B, v)](/diagrams/physics/phys-12-cam-ung-ac.svg)

### 2. Kiến thức cốt lõi & Bản chất vật lí

> **[Định nghĩa]** **Từ thông $\Phi$** qua một diện tích kín $S$ đặt trong từ trường đều là đại lượng vô hướng đặc trưng cho *số lượng đường sức từ xuyên qua diện tích đó*. Bất kì khi nào từ thông qua mạch kín **biến thiên** (do thay đổi $B$, $S$ hoặc góc $\alpha$), trong mạch xuất hiện **dòng điện cảm ứng** (hiện tượng **cảm ứng điện từ**). Theo **Định luật Lenz**, dòng điện cảm ứng luôn có chiều sao cho từ trường cảm ứng $\vec{B}_c$ nó sinh ra **chống lại sự biến thiên của từ thông ban đầu** (chính là biểu hiện của Định luật bảo toàn năng lượng!).

#### 2.1. Từ thông, Định luật Faraday & Nguyên tắc Tạo Dòng điện Xoay chiều

**Từ thông qua khung dây $N$ vòng diện tích $S$:**
$$\Phi = N \cdot B \cdot S \cdot \cos\alpha$$

**Định luật Faraday về suất điện động cảm ứng:**
$$e_c = -\frac{\Delta\Phi}{\Delta t} \qquad;\qquad \lvert e_c \rvert = \left\lvert \frac{\Delta\Phi}{\Delta t} \right\rvert = N \left\lvert \frac{\Delta(BS\cos\alpha)}{\Delta t} \right\rvert$$

**Suất điện động xoay chiều hình sin khi khung quay đều:**
$$e(t) = E_0\cos\left(\omega t + \varphi_e\right) \qquad\text{với } E_0 = \omega N B S = \omega\Phi_0$$

#### 2.2. Giá trị Hiệu dụng, Máy biến áp & Mô hình Sóng điện từ

**Liên hệ giá trị hiệu dụng và giá trị cực đại của dòng điện xoay chiều:**
$$I = \frac{I_0}{\sqrt{2}} \qquad;\qquad U = \frac{U_0}{\sqrt{2}} \qquad;\qquad E = \frac{E_0}{\sqrt{2}}$$

**Công thức Máy biến áp lí tưởng & Công suất hao phí truyền tải:**
$$\frac{U_1}{U_2} = \frac{N_1}{N_2} = \frac{I_2}{I_1} \qquad;\qquad \Delta\mathcal{P} = I^2 R_{\text{dây}} = \frac{\mathcal{P}^2}{U^2\cos^2\varphi} R_{\text{dây}}$$

| Chủ đề / Đại lượng | Công thức & Quy luật cốt lõi | Đặc điểm nhận biết quan trọng |
| :--- | :--- | :--- |
| **Định luật Lenz** | $\Phi$ **tăng** $\Rightarrow \vec{B}_c \uparrow\downarrow \vec{B}$; $\Phi$ **giảm** $\Rightarrow \vec{B}_c \uparrow\uparrow \vec{B}$ | Đưa nam châm lại gần ống dây $\Rightarrow$ ống dây **đẩy**; kéo ra xa $\Rightarrow$ ống dây **hút**! |
| **Giá trị hiệu dụng $I$** | Đo dựa trên **tác dụng tỏa nhiệt** trên điện trở thuần $R$: $\mathcal{P} = I^2 R$ | Vôn kế và Ampe kế xoay chiều luôn đo **giá trị hiệu dụng** (mạng lưới VN: $U = 220\text{ V}, f = 50\text{ Hz}$) |
| **Máy biến áp** | Hoạt động nhờ cảm ứng điện từ trên lõi thép kĩ thuật lá mỏng ghép cách điện | Chỉ biến đổi được **điện áp xoay chiều**, **không** thay đổi tần số $f$, không hoạt động với dòng một chiều không đổi! |
| **Truyền tải điện xa** | $\Delta\mathcal{P} \propto \frac{1}{U^2}$ | Tăng điện áp truyền tải $U$ lên $k$ lần giúp giảm công suất hao phí đi **$k^2$ lần**! |
| **Sóng điện từ** | $\lambda = \frac{c}{f} = cT$ ($c = 3\cdot 10^8\text{ m/s}$ trong chân không) | Sóng ngang; $\vec{E} \perp \vec{B} \perp \vec{v}$ tạo tam diện thuận; $\vec{E}$ và $\vec{B}$ **dao động cùng pha** tại mọi điểm! |

> **[Công thức trọng tâm]**
> - **Góc $\alpha$ trong công thức từ thông $\Phi = NBS\cos\alpha$:** Là góc giữa **vectơ pháp tuyến $\vec{n}$** của mặt khung với $\vec{B}$ (KHÔNG phải góc giữa *mặt phẳng khung* và $\vec{B}$!). Khi mặt phẳng khung **vuông góc** $\vec{B}$ thì $\alpha = 0^\circ \Rightarrow \Phi = NBS$ (cực đại); khi mặt phẳng khung **song song** $\vec{B}$ thì $\alpha = 90^\circ \Rightarrow \Phi = 0$.
> - **Tần số đổi chiều của dòng xoay chiều:** Trong $1$ chu kì $T$, dòng điện xoay chiều đổi chiều **$2$ lần**, nên trong $1\text{ s}$ đổi chiều **$2f$ lần** (lưới điện $50\text{ Hz}$ đổi chiều $100$ lần mỗi giây!).
> - **Điện áp xoay chiều dân dụng Việt Nam $220\text{ V} - 50\text{ Hz}$:** Có điện áp hiệu dụng $U = 220\text{ V}$, biên độ cực đại $U_0 = 220\sqrt{2} \approx 311\text{ V}$, tần số góc $\omega = 100\pi\text{ rad/s}$ và chu kì $T = 0{,}02\text{ s}$.

### 3. Phân dạng bài tập & Phương pháp giải

#### Dạng 1: Tính Từ thông $\Phi$, Suất điện động cảm ứng $\lvert e_c \rvert$ & Dòng cảm ứng $I_c$
- **Nhận diện:** Khung dây $N$ vòng đặt trong từ trường $B$ biến thiên đều theo thời gian, hoặc quay khung một góc.
- **Các bước giải:** **Bước 1:** Đổi diện tích $S$ từ $\text{cm}^2 \to \text{m}^2$ ($1\text{ cm}^2 = 10^{-4}\text{ m}^2$) và xác định đúng góc $\alpha = (\vec{n}, \vec{B})$ → **Bước 2:** Tính $\Phi_1 = N B_1 S \cos\alpha_1$ và $\Phi_2 = N B_2 S \cos\alpha_2$ → **Bước 3:** Tính $\lvert e_c \rvert = \frac{\lvert \Phi_2 - \Phi_1 \rvert}{\Delta t}$ và $I_c = \frac{\lvert e_c \rvert}{R}$ (nếu biết điện trở khung $R$).

#### Dạng 2: Đọc biểu thức Dòng điện / Điện áp xoay chiều & Tính công suất tỏa nhiệt
- **Nhận diện:** Cho biểu thức $u = U_0\cos(\omega t + \varphi)$ hoặc $i = I_0\cos(\omega t + \varphi)$ chạy qua điện trở thuần $R$.
- **Các bước giải:** **Bước 1:** Đọc trực tiếp $U_0, \omega, \varphi$ → **Bước 2:** Suy ra $U = U_0/\sqrt{2}$, $f = \omega / (2\pi)$, $T = 1/f$ → **Bước 3:** Tính dòng hiệu dụng $I = U/R$, công suất tỏa nhiệt $\mathcal{P} = I^2 R = U^2 / R$ và nhiệt lượng tỏa ra trong thời gian $t$ là $Q = \mathcal{P} \cdot t$.

#### Dạng 3: Máy biến áp lí tưởng & Bài toán Truyền tải điện năng đi xa
- **Nhận diện:** Cho số vòng dây $N_1, N_2$ và điện áp/công suất tải; hoặc bài toán tăng áp để giảm hao phí đường dây.
- **Các bước giải:** **Bước 1:** Áp dụng $\frac{U_1}{U_2} = \frac{N_1}{N_2}$ ($N_2 > N_1$: máy tăng áp; $N_2 < N_1$: máy hạ áp) → **Bước 2:** Với máy lí tưởng, $\mathcal{P}_1 = \mathcal{P}_2 \Rightarrow U_1 I_1 = U_2 I_2$ → **Bước 3:** Khi truyền tải điện, tăng $U$ lên $k$ lần (giữ nguyên $\mathcal{P}$ phát và $R_{\text{dây}}$) thì $I$ giảm $k$ lần và công suất hao phí $\Delta\mathcal{P}$ giảm $k^2$ lần!

> **[Ví dụ minh họa]** Một khung dây dẫn phẳng gồm $N = 100$ vòng, diện tích mỗi vòng $S = 200\text{ cm}^2$, đặt sao cho mặt phẳng khung vuông góc với đường sức từ của một từ trường đều. Trong khoảng thời gian $\Delta t = 0{,}05\text{ s}$, cảm ứng từ tăng đều từ $B_1 = 0{,}1\text{ T}$ lên $B_2 = 0{,}5\text{ T}$. Tính độ biến thiên từ thông và độ lớn suất điện động cảm ứng xuất hiện trong khung.
> - **Bước 1 (Đổi đơn vị & Xác định góc $\alpha$):** $S = 200\text{ cm}^2 = 0{,}02\text{ m}^2$. Mặt khung vuông góc $\vec{B}$ nên $\vec{n} \parallel \vec{B} \Rightarrow \alpha = 0^\circ$ ($\cos 0^\circ = 1$).
> - **Bước 2 (Độ biến thiên từ thông):** $\Delta\Phi = N S (B_2 - B_1)\cos 0^\circ = 100 \cdot 0{,}02 \cdot (0{,}5 - 0{,}1) = 0{,}8\text{ Wb}$.
> - **Bước 3 (Suất điện động cảm ứng):** $\lvert e_c \rvert = \frac{\lvert \Delta\Phi \rvert}{\Delta t} = \frac{0{,}8}{0{,}05} = 16\text{ V}$.

### 4. Bẫy đề thi, Mẹo giải nhanh & Ứng dụng thực tế

> **[Bẫy & Sai lầm thường gặp]**
> - **Bẫy 1 (Nhầm góc giữa MẶT PHẲNG khung và $\vec{B}$ với góc $\alpha$):** Nếu đề nói *"mặt phẳng khung hợp với $\vec{B}$ góc $30^\circ$"*, thì góc giữa pháp tuyến $\vec{n}$ và $\vec{B}$ là $\alpha = 90^\circ - 30^\circ = 60^\circ$ (dùng $\cos 60^\circ = 0{,}5$, KHÔNG dùng $\cos 30^\circ$!).
> - **Bẫy 2 (Dùng $I_0$ thay vì $I$ hiệu dụng để tính công suất tỏa nhiệt):** Công suất tỏa nhiệt trên điện trở thuần là $\mathcal{P} = I^2 R = \frac{I_0^2}{2}R$ — quên chia $\sqrt{2}$ (tức quên hệ số $\frac{1}{2}$) là sai gấp đôi ngay!
> - **Bẫy 3 (Đặt điện áp một chiều không đổi vào máy biến áp):** Nếu nối pin $12\text{ V}$ (dòng DC không đổi) vào sơ cấp máy biến áp thì từ thông qua lõi thép không đổi ($\Delta\Phi = 0$), nên điện áp cảm ứng ở cuộn thứ cấp luôn bằng **$0\text{ V}$**!
> - **Bẫy 4 (Nghĩ $\vec{E}$ và $\vec{B}$ trong sóng điện từ vuông pha):** Tuy $\vec{E}$ và $\vec{B}$ **vuông góc về phương trong không gian**, nhưng về thời gian chúng dao động **cùng pha** (cùng đạt cực đại và cùng qua $0$ tại một thời điểm)!

> **[Mẹo giải nhanh]**
> - **Nhớ nhanh công thức máy phát điện xoay chiều $f = n \cdot p$:** Với $p$ là số cặp cực từ, $n$ là tốc độ quay rôto tính bằng **vòng/giây** (nếu cho **vòng/phút** thì $f = \frac{n\cdot p}{60}$).
> - **Bẫy điện lượng chuyển qua khung khi từ thông đổi:** Tổng điện lượng cảm ứng $q = I_c \Delta t = \frac{\lvert \Delta\Phi \rvert}{R}$ hoàn toàn **không phụ thuộc vào thời gian biến thiên nhanh hay chậm $\Delta t$**!
> - **Tỉ lệ hao phí truyền tải điện siêu tốc:** Muốn giảm hao phí $\Delta\mathcal{P}$ đi $100$ lần, chỉ cần tăng điện áp truyền tải $U$ lên $\sqrt{100} = 10$ lần (lí do tồn tại đường dây siêu cao áp $500\text{ kV}$ Bắc – Nam!).

> **[Ứng dụng thực tế]** Cảm ứng điện từ là nền tảng của toàn bộ nền văn minh điện năng hiện đại: từ nhà máy phát điện xoay chiều, mạng lưới máy biến áp $500\text{ kV} \to 220\text{ V}$, bếp từ (dòng điện xoáy Foucault nung nóng trực tiếp đáy nồi kim loại mà mặt bếp không nóng), sạc không dây điện thoại, đàn guitar điện cho tới hệ thống truyền thông không dây (Wi-Fi, 5G, vệ tinh, radar) dựa trên sóng điện từ.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Suất điện động và dòng điện cảm ứng trong khung dây (Vật lí 12)",
                "prompt_markdown": r"Một khung dây tròn kín gồm $N = 50$ vòng, diện tích mỗi vòng $S = 40\text{ cm}^2$, điện trở toàn phần của khung là $R = 2\ \Omega$. Khung đặt trong từ trường đều sao cho vectơ pháp tuyến $\vec{n}$ hợp với vectơ cảm ứng từ $\vec{B}$ góc $\alpha = 60^\circ$. Cho cảm ứng từ giảm đều từ $B_1 = 0{,}8\text{ T}$ về $B_2 = 0$ trong khoảng thời gian $\Delta t = 0{,}02\text{ s}$. Tính từ thông ban đầu, suất điện động cảm ứng và cường độ dòng điện cảm ứng chạy trong khung.",
                "hint_markdown": r"Đổi $S = 40 \cdot 10^{-4}\text{ m}^2$, tính $\Phi_1 = NB_1 S \cos 60^\circ$, sau đó tính $\lvert e_c \rvert = \frac{\lvert \Delta\Phi \rvert}{\Delta t}$ và $I_c = \frac{\lvert e_c \rvert}{R}$.",
                "solution_markdown": r"""**Bước 1. Từ thông ban đầu qua khung dây ($S = 4 \cdot 10^{-3}\text{ m}^2$):**
$$\Phi_1 = N B_1 S \cos 60^\circ = 50 \cdot 0{,}8 \cdot 4 \cdot 10^{-3} \cdot 0{,}5 = 0{,}08\text{ Wb}.$$
Khi $B_2 = 0$ thì $\Phi_2 = 0$.

**Bước 2. Độ lớn suất điện động cảm ứng:**
$$\lvert e_c \rvert = \frac{\lvert \Phi_2 - \Phi_1 \rvert}{\Delta t} = \frac{0{,}08}{0{,}02} = 4\text{ V}.$$

**Bước 3. Cường độ dòng điện cảm ứng chạy trong khung:**
$$I_c = \frac{\lvert e_c \rvert}{R} = \frac{4}{2} = 2\text{ A}.$$""",
            },
            {
                "source_label": "Thông hiểu · Các đại lượng đặc trưng của dòng điện xoay chiều (Vật lí 12)",
                "prompt_markdown": r"Một máy phát điện xoay chiều tạo ra suất điện động có biểu thức $e = 220\sqrt{2}\cos(100\pi t)\text{ (V)}$ (với $t$ tính bằng giây) cấp cho một bếp điện chỉ có điện trở thuần $R = 110\ \Omega$. (a) Xác định suất điện động cực đại $E_0$, suất điện động hiệu dụng $E$, tần số $f$, chu kì $T$ và số lần dòng điện đổi chiều trong $1\text{ s}$. (b) Tính cường độ dòng điện hiệu dụng $I$, cường độ cực đại $I_0$ và công suất tỏa nhiệt $\mathcal{P}$ của bếp điện.",
                "hint_markdown": r"So sánh với $e = E_0\cos(\omega t + \varphi)$ để đọc $E_0, \omega$, sau đó áp dụng $E = E_0/\sqrt{2}$, $I = E/R$ và $\mathcal{P} = I^2 R$.",
                "solution_markdown": r"""**a) Các thông số của suất điện động xoay chiều:**
- Suất điện động cực đại: $E_0 = 220\sqrt{2}\text{ V} \approx 311\text{ V}$.
- Suất điện động hiệu dụng: $E = \frac{E_0}{\sqrt{2}} = 220\text{ V}$.
- Tần số và chu kì: $\omega = 100\pi\text{ rad/s} \Rightarrow f = \frac{\omega}{2\pi} = 50\text{ Hz}$; $T = \frac{1}{f} = 0{,}02\text{ s}$.
- Số lần dòng điện đổi chiều trong $1\text{ s}$: $2f = 100\text{ lần}$.

**b) Dòng điện và công suất tỏa nhiệt trên điện trở thuần $R = 110\ \Omega$:**
$$I = \frac{E}{R} = \frac{220}{110} = 2\text{ A} \qquad;\qquad I_0 = I\sqrt{2} = 2\sqrt{2}\text{ A}.$$
$$\mathcal{P} = I^2 R = 2^2 \cdot 110 = 440\text{ W}.$$""",
            },
            {
                "source_label": "Vận dụng · Máy biến áp lí tưởng và cường độ dòng sơ – thứ cấp (Vật lí 12)",
                "prompt_markdown": r"Một máy biến áp lí tưởng có cuộn sơ cấp gồm $N_1 = 500$ vòng dây mắc vào mạng điện xoay chiều có điện áp hiệu dụng $U_1 = 220\text{ V}$, cuộn thứ cấp gồm $N_2 = 100$ vòng dây nối với một tải điện trở thuần tiêu thụ công suất $\mathcal{P} = 220\text{ W}$. (a) Đây là máy tăng áp hay hạ áp? Tính điện áp hiệu dụng $U_2$ ở hai đầu cuộn thứ cấp. (b) Tính cường độ dòng điện hiệu dụng chạy trong cuộn thứ cấp $I_2$ và cuộn sơ cấp $I_1$.",
                "hint_markdown": r"Dùng $\frac{U_2}{U_1} = \frac{N_2}{N_1}$ để tìm $U_2$; sau đó dùng $\mathcal{P} = U_2 I_2 = U_1 I_1$ (vì máy lí tưởng có hiệu suất $100\%$).",
                "solution_markdown": r"""**a) Loại máy biến áp và điện áp thứ cấp:**
Vì $N_2 = 100 < N_1 = 500$ nên đây là **máy hạ áp**. Điện áp hiệu dụng ở cuộn thứ cấp:
$$U_2 = U_1 \cdot \frac{N_2}{N_1} = 220 \cdot \frac{100}{500} = 44\text{ V}.$$

**b) Cường độ dòng điện hiệu dụng ở hai cuộn dây:**
- Cường độ dòng hiệu dụng ở cuộn thứ cấp (tải thuần trở):
$$I_2 = \frac{\mathcal{P}}{U_2} = \frac{220}{44} = 5\text{ A}.$$
- Do máy biến áp lí tưởng ($\mathcal{P}_1 = \mathcal{P}_2 \Leftrightarrow U_1 I_1 = U_2 I_2$):
$$I_1 = I_2 \cdot \frac{N_2}{N_1} = 5 \cdot \frac{100}{500} = 1\text{ A}.$$""",
            },
        ],
        "quiz": [
            _mc(
                r"Đơn vị chuẩn SI của **từ thông $\Phi$** là:",
                [r"Tesla ($\text{T}$)", r"Vêbe ($\text{Wb}$)", r"Ampe ($\text{A}$)", r"Vôn trên mét ($\text{V/m}$)"],
                1,
                r"Từ thông $\Phi = NBS\cos\alpha$ có đơn vị là Vêbe ($1\text{ Wb} = 1\text{ T}\cdot\text{m}^2$).",
            ),
            _mc(
                r"Một dòng điện xoay chiều có biểu thức $i = 4\sqrt{2}\cos(100\pi t)\text{ (A)}$. Giá trị **cường độ dòng điện hiệu dụng** và **tần số** của dòng điện này lần lượt là:",
                [
                    r"$4\sqrt{2}\text{ A}$ và $100\text{ Hz}$",
                    r"$4\text{ A}$ và $50\text{ Hz}$",
                    r"$4\text{ A}$ và $100\text{ Hz}$",
                    r"$2\sqrt{2}\text{ A}$ và $50\text{ Hz}$",
                ],
                1,
                r"Ta có $I = \frac{I_0}{\sqrt{2}} = \frac{4\sqrt{2}}{\sqrt{2}} = 4\text{ A}$ và $f = \frac{\omega}{2\pi} = \frac{100\pi}{2\pi} = 50\text{ Hz}$.",
            ),
            _mc(
                r"Trong quá trình lan truyền **sóng điện từ** trong chân không, nhận xét nào sau đây về vectơ cường độ điện trường $\vec{E}$ và vectơ cảm ứng từ $\vec{B}$ là **đúng**?",
                [
                    r"$\vec{E}$ và $\vec{B}$ luôn cùng phương và ngược pha nhau",
                    r"$\vec{E}$ và $\vec{B}$ luôn vuông góc nhau về phương và dao động cùng pha theo thời gian",
                    r"$\vec{E}$ và $\vec{B}$ vuông góc nhau về phương và vuông pha nhau theo thời gian",
                    r"Sóng điện từ là sóng dọc nên không truyền được trong chân không",
                ],
                1,
                r"Sóng điện từ là sóng ngang truyền được trong chân không với $c = 3\cdot 10^8\text{ m/s}$; tại mọi điểm $\vec{E} \perp \vec{B} \perp \vec{v}$ và dao động **cùng pha**.",
            ),
            _mc(
                r"Khi truyền tải một công suất điện xác định đi xa trên đường dây có điện trở không đổi, nếu dùng máy biến áp tăng điện áp truyền tải lên **$10$ lần** thì công suất hao phí do tỏa nhiệt trên đường dây sẽ:",
                [
                    r"Giảm đi $10$ lần",
                    r"Tăng lên $10$ lần",
                    r"Giảm đi $100$ lần",
                    r"Không thay đổi",
                ],
                2,
                r"Công suất hao phí $\Delta\mathcal{P} = \frac{\mathcal{P}^2}{U^2\cos^2\varphi}R_{\text{dây}}$ tỉ lệ nghịch với $U^2$, nên $U$ tăng $10$ lần thì $\Delta\mathcal{P}$ giảm $10^2 = 100$ lần.",
            ),
            _tf(
                r"Đưa cực Bắc ($N$) của một nam châm thẳng tiến lại gần một ống dây dẫn kín nối với điện kế nhạy. Xét các nhận định sau:",
                [
                    r"Từ thông gửi qua ống dây tăng lên nên trong ống dây xuất hiện dòng điện cảm ứng.",
                    r"Theo Định luật Lenz, đầu ống dây đối diện với cực Bắc nam châm sẽ trở thành cực Bắc từ để đẩy lại nam châm.",
                    r"Nếu giữ nam châm đứng yên ngay bên trong lòng ống dây thì dòng điện cảm ứng đạt giá trị cực đại.",
                    r"Nếu kéo nam châm ra xa ống dây nhanh gấp đôi thì độ lớn suất điện động cảm ứng xuất hiện trong ống dây lớn hơn.",
                ],
                [True, True, False, True],
                r"a) Đúng: từ thông biến thiên sinh ra dòng cảm ứng. b) Đúng: dòng cảm ứng chống lại sự tiến lại gần nên tạo lực đẩy (cùng cực Bắc đối diện). c) Sai: nam châm đứng yên thì $\Delta\Phi = 0 \Rightarrow e_c = 0$, không có dòng cảm ứng! d) Đúng: tốc độ biến thiên $\lvert \Delta\Phi/\Delta t \rvert$ càng lớn thì $\lvert e_c \rvert$ càng lớn.",
            ),
            _sa(
                r"Một khung dây dẫn kín có $N = 100$ vòng, diện tích mỗi vòng $S = 100\text{ cm}^2$, đặt vuông góc với đường sức của một từ trường đều. Trong thời gian $0{,}05\text{ s}$, cảm ứng từ tăng đều từ $0{,}2\text{ T}$ lên $0{,}6\text{ T}$. Độ lớn suất điện động cảm ứng xuất hiện trong khung bằng bao nhiêu $\text{V}$?",
                ["8", "8,0", "8.0"],
                8.0,
                r"Đổi $S = 0{,}01\text{ m}^2$. Độ biến thiên từ thông $\Delta\Phi = 100 \cdot 0{,}01 \cdot (0{,}6 - 0{,}2) = 0{,}4\text{ Wb} \Rightarrow \lvert e_c \rvert = \frac{0{,}4}{0{,}05} = 8\text{ V}$.",
                unit="V",
            ),
            _sa(
                r"Một máy biến áp lí tưởng có cuộn sơ cấp gồm $N_1 = 1000$ vòng dây và cuộn thứ cấp gồm $N_2 = 250$ vòng dây. Đặt vào hai đầu cuộn sơ cấp điện áp xoay chiều hiệu dụng $U_1 = 220\text{ V}$ thì điện áp hiệu dụng ở hai đầu cuộn thứ cấp để hở bằng bao nhiêu $\text{V}$?",
                ["55", "55,0", "55.0"],
                55.0,
                r"Áp dụng công thức máy biến áp: $U_2 = U_1 \cdot \frac{N_2}{N_1} = 220 \cdot \frac{250}{1000} = 55\text{ V}$.",
                unit="V",
            ),
        ],
    },

    # =========================================================================
    # VẬT LÍ LỚP 12 — CHƯƠNG IV: VẬT LÍ HẠT NHÂN
    # =========================================================================
    {
        "id": "phys-12-kntt-4",
        "subject_id": "physics",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương IV: Vật lí hạt nhân",
        "title": "Cấu trúc hạt nhân, Độ hụt khối, Năng lượng liên kết & Phản ứng hạt nhân",
        "summary": "Thí nghiệm tán xạ hạt alpha Rutherford, kí hiệu hạt nhân Z-A-X, đồng vị, lực hạt nhân, hệ thức Einstein E = mc², độ hụt khối Δm, năng lượng liên kết riêng, các định luật bảo toàn, phản ứng phân hạch và nhiệt hạch.",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1207,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Sau bài học này, học sinh nắm vững và vận dụng được:
> - Trình bày được kết quả thí nghiệm tán xạ hạt $\alpha$ của Rutherford, cấu tạo hạt nhân nguyên tử (${}^{A}_{Z}\text{X}$), khái niệm **đồng vị**, kích thước hạt nhân và bản chất **lực hạt nhân**.
> - Vận dụng hệ thức **Einstein $E = mc^2$** để tính chính xác **độ hụt khối $\Delta m$**, **năng lượng liên kết $E_{\text{lk}}$** và **năng lượng liên kết riêng $E_{\text{lkr}}$** nhằm đánh giá mức độ bền vững của các hạt nhân.
> - Áp dụng các định luật bảo toàn trong **phản ứng hạt nhân**, tính năng lượng tỏa/thu và phân biệt rành mạch **phản ứng phân hạch** (U-235) với **phản ứng nhiệt hạch** (D + T).

![Đường cong năng lượng liên kết riêng theo số khối A đạt đỉnh tại Fe-56, sơ đồ phản ứng phân hạch dây chuyền U-235 và phản ứng nhiệt hạch D + T](/diagrams/physics/phys-12-kntt-4.svg)

### 2. Kiến thức cốt lõi & Bản chất vật lí

> **[Định nghĩa]** **Hạt nhân nguyên tử** ${}^{A}_{Z}\text{X}$ cấu tạo từ các **nucleon**, gồm $Z$ hạt **proton** mang điện $+e$ và $N = A - Z$ hạt **neutron** không mang điện ($A$ là số khối, tức tổng số nucleon). Các nucleon gắn kết chặt với nhau nhờ **lực hạt nhân** (tương tác mạnh): có cường độ lớn hơn lực đẩy tĩnh điện rất nhiều, không phụ thuộc điện tích nhưng chỉ có **bán kính tác dụng cực ngắn** (cỡ kích thước hạt nhân $\sim 10^{-15}\text{ m}$). **Đồng vị** là các hạt nhân có cùng số proton $Z$ nhưng khác số neutron $N$ (khác số khối $A$).

#### 2.1. Kích thước Hạt nhân, Độ hụt khối & Năng lượng Liên kết

- **Bán kính hạt nhân gần đúng:** $R \approx 1{,}2 \cdot 10^{-15} \cdot A^{1/3}\text{ (m)}$ ($1\text{ fm} = 10^{-15}\text{ m}$). Suy ra thể tích $V \propto A$ nên **khối lượng riêng mọi hạt nhân gần như bằng nhau** ($\sim 2{,}3 \cdot 10^{17}\text{ kg/m}^3$)!
- **Đơn vị khối lượng nguyên tử ($\text{amu}$ hay $\text{u}$):** $1\text{ amu} \approx 1{,}66055 \cdot 10^{-27}\text{ kg}$; quy đổi năng lượng theo hệ thức **Einstein $E = mc^2$**: **$1\text{ amu}\cdot c^2 \approx 931{,}5\text{ MeV}$** (với $1\text{ MeV} = 1{,}6 \cdot 10^{-13}\text{ J}$).
- Khối lượng hạt nhân $m_X$ luôn **nhỏ hơn** tổng khối lượng các nucleon riêng lẻ tạo thành nó — phần chênh lệch đó là **độ hụt khối $\Delta m$**.

**Độ hụt khối và Năng lượng liên kết của hạt nhân ${}^{A}_{Z}\text{X}$:**
$$\Delta m = Z m_p + (A - Z)m_n - m_X \qquad;\qquad E_{\text{lk}} = \Delta m \cdot c^2$$

**Năng lượng liên kết riêng (thước đo trực tiếp độ bền vững của hạt nhân):**
$$E_{\text{lkr}} = \frac{E_{\text{lk}}}{A}$$

#### 2.2. Phản ứng Hạt nhân, Phân hạch & Nhiệt hạch

Xét phản ứng hạt nhân ${}^{A_1}_{Z_1}\text{A} + {}^{A_2}_{Z_2}\text{B} \to {}^{A_3}_{Z_3}\text{C} + {}^{A_4}_{Z_4}\text{D}$. Bốn đại lượng luôn **được bảo toàn**: (1) **Số nucleon (số khối $A$)** ($A_1 + A_2 = A_3 + A_4$), (2) **Điện tích ($Z$)** ($Z_1 + Z_2 = Z_3 + Z_4$), (3) **Động lượng toàn phần $\vec{p}$**, và (4) **Năng lượng toàn phần**. (Lưu ý: **KHÔNG** bảo toàn khối lượng nghỉ, KHÔNG bảo toàn số proton/neutron riêng lẻ!)

**Năng lượng tỏa ($\Delta E > 0$) hoặc thu ($\Delta E < 0$) của phản ứng:**
$$\Delta E = (m_{\text{trước}} - m_{\text{sau}})c^2 = (\Delta m_{\text{sau}} - \Delta m_{\text{trước}})c^2 = E_{\text{lk sau}} - E_{\text{lk trước}}$$

| Tiêu chí so sánh | Phản ứng Phân hạch | Phản ứng Nhiệt hạch (Tổng hợp hạt nhân) |
| :--- | :--- | :--- |
| **Bản chất phản ứng** | Hạt nhân **rất nặng** ($A > 200$: ${}^{235}\text{U}, {}^{239}\text{Pu}$) hấp thụ neutron chậm tách thành $2$ hạt nhân trung bình + $2$–$3$ neutron | Hai hạt nhân **rất nhẹ** ($A \le 10$: ${}^{2}\text{H}, {}^{3}\text{H}$) kết hợp thành hạt nhân nặng hơn (như ${}^{4}\text{He}$) |
| **Phương trình tiêu biểu** | ${}^{1}_{0}\text{n} + {}^{235}_{92}\text{U} \to {}^{141}_{56}\text{Ba} + {}^{92}_{36}\text{Kr} + 3\,{}^{1}_{0}\text{n}$ | ${}^{2}_{1}\text{H} + {}^{3}_{1}\text{H} \to {}^{4}_{2}\text{He} + {}^{1}_{0}\text{n}$ |
| **Điều kiện xảy ra** | Dùng neutron chậm; hệ số nhân neutron $k \ge 1$ để duy trì phản ứng dây chuyền | Nhiệt độ cực cao ($\sim 10^8\text{ K}$) và mật độ plasma lớn để thắng lực đẩy Coulomb |
| **Năng lượng tỏa ra** | $\sim 200\text{ MeV}$ mỗi phản ứng (nhưng tính theo $1\text{ kg}$ nhiên liệu nhỏ hơn nhiệt hạch) | $\sim 17{,}6\text{ MeV}$ mỗi phản ứng, nhưng tính trên **$1\text{ kg}$ nhiên liệu lớn gấp $\sim 4$ lần phân hạch**! |
| **Chất thải & Hiện trạng** | Tạo nhiều mảnh vỡ phóng xạ tồn lưu lâu; đã thương mại hóa rộng rãi trong lò phản ứng ($k = 1$) | Nguồn nhiên liệu biển vô tận, rất sạch (ít chất thải phóng xạ); nguồn năng lượng của Mặt Trời & các ngôi sao |

> **[Công thức trọng tâm]**
> - **Độ bền vững của hạt nhân:** Hạt nhân có **năng lượng liên kết riêng $E_{\text{lkr}}$ càng lớn thì càng bền vững** (KHÔNG phải $E_{\text{lk}}$ lớn hơn là bền hơn!). Các hạt nhân trung bình có số khối $50 \le A \le 70$ (đỉnh cực đại quanh **${}^{56}_{26}\text{Fe}$** với $E_{\text{lkr}} \approx 8{,}8\text{ MeV/nucleon}$) là bền vững nhất — đó là lí do cả phân hạch (hạt nặng tách về trung bình) lẫn nhiệt hạch (hạt nhẹ gộp về bền hơn) đều **tỏa năng lượng khổng lồ**!
> - **Hệ số nhân neutron $k$ trong lò phản ứng phân hạch:** $k < 1$ (phản ứng tắt dần); **$k = 1$** (phản ứng dây chuyền tự duy trì ổn định có điều khiển — dùng thanh điều khiển Boron/Cadmium hấp thụ bớt neutron); $k > 1$ (phản ứng bùng nổ — bom nguyên tử).
> - **Biểu thức năng lượng theo động năng các hạt:** $\Delta E = (K_{\text{sau}} - K_{\text{trước}})$ (nếu $\Delta E > 0$, động năng sinh ra tăng thêm đúng bằng năng lượng tỏa ra!).

### 3. Phân dạng bài tập & Phương pháp giải

#### Dạng 1: Tính độ hụt khối $\Delta m$, năng lượng liên kết $E_{\text{lk}}$ và so sánh độ bền vững
- **Nhận diện:** Cho khối lượng $m_p, m_n, m_X$ (theo $\text{amu}$), tìm $\Delta m, E_{\text{lk}}, E_{\text{lkr}}$ và xếp thứ tự độ bền vững.
- **Các bước giải:** **Bước 1:** Xác định đúng $Z$ (chỉ số dưới) và số neutron $N = A - Z$ → **Bước 2:** Tính $\Delta m = Z m_p + (A - Z)m_n - m_X$ → **Bước 3:** Nhân với $931{,}5$ để ra $E_{\text{lk}}$ ($\text{MeV}$), rồi chia cho số khối $A$ để ra $E_{\text{lkr}}$ ($\text{MeV/nucleon}$); hạt nhân nào có $E_{\text{lkr}}$ lớn hơn thì bền hơn.

#### Dạng 2: Hoàn thành phương trình & Tính năng lượng phản ứng hạt nhân
- **Nhận diện:** Cho phương trình khuyết một hạt $X$, yêu cầu nhận diện $X$ và tính năng lượng tỏa/thu $\Delta E$.
- **Các bước giải:** **Bước 1:** Cân bằng tổng chỉ số trên ($A$) và tổng chỉ số dưới ($Z$) để tìm $A_X, Z_X$ (nhớ: proton ${}^{1}_{1}\text{p}$, neutron ${}^{1}_{0}\text{n}$, deuteri ${}^{2}_{1}\text{H}$, triti ${}^{3}_{1}\text{H}$, hạt alpha ${}^{4}_{2}\text{He}$, electron ${}^{0}_{-1}\text{e}$, positron ${}^{0}_{+1}\text{e}$) → **Bước 2:** Kiểm tra dữ kiện đề cho là **khối lượng $m$** (dùng **Trước $-$ Sau**: $m_{\text{trước}} - m_{\text{sau}}$) hay **năng lượng liên kết $E_{\text{lk}}$ / độ hụt khối $\Delta m$** (dùng **Sau $-$ Trước**: $E_{\text{lk sau}} - E_{\text{lk trước}}$)!

#### Dạng 3: Tính năng lượng vĩ mô từ khối lượng nhiên liệu hạt nhân & Công suất nhà máy
- **Nhận diện:** Phân hạch hết $m$ gam ${}^{235}\text{U}$ (hoặc tổng hợp $m$ gam He) tỏa bao nhiêu Jun, tương đương bao nhiêu tấn than, hoặc chạy lò công suất $\mathcal{P}$ hiệu suất $H$ trong bao lâu.
- **Các bước giải:** **Bước 1:** Tính số hạt nhân phản ứng $N = \frac{m(\text{g})}{A} \cdot N_A$ → **Bước 2:** Tổng năng lượng $E = N \cdot \Delta E$ (nhớ đổi $\text{MeV} \to \text{J}$ bằng cách nhân $1{,}6 \cdot 10^{-13}$) → **Bước 3:** Điện năng thu được $A_{\text{điện}} = H \cdot E = \mathcal{P}_{\text{điện}} \cdot t$.

> **[Ví dụ minh họa]** Tính độ hụt khối, năng lượng liên kết và năng lượng liên kết riêng của hạt nhân Helium ${}^{4}_{2}\text{He}$. Biết $m_p = 1{,}0073\text{ amu}$, $m_n = 1{,}0087\text{ amu}$, $m_{\text{He}} = 4{,}0015\text{ amu}$ và $1\text{ amu}\cdot c^2 = 931{,}5\text{ MeV}$.
> - **Bước 1 (Xác định số nucleon):** Hạt nhân ${}^{4}_{2}\text{He}$ có $Z = 2$ proton và $N = 4 - 2 = 2$ neutron ($A = 4$).
> - **Bước 2 (Tính độ hụt khối):** $\Delta m = 2\cdot 1{,}0073 + 2\cdot 1{,}0087 - 4{,}0015 = 4{,}0320 - 4{,}0015 = 0{,}0305\text{ amu}$.
> - **Bước 3 (Năng lượng liên kết & Liên kết riêng):** $E_{\text{lk}} = 0{,}0305 \cdot 931{,}5 \approx 28{,}41\text{ MeV}$; $E_{\text{lkr}} = \frac{28{,}41}{4} \approx 7{,}10\text{ MeV/nucleon}$ (rất bền so với các hạt nhân nhẹ lân cận!).

### 4. Bẫy đề thi, Mẹo giải nhanh & Ứng dụng thực tế

> **[Bẫy & Sai lầm thường gặp]**
> - **Bẫy 1 (Đảo ngược dấu Trước/Sau giữa $m$ và $E_{\text{lk}}$):** Nhớ câu thần chú bất hủ: **"Khối lượng lấy TRƯỚC trừ SAU ($m_{\text{tr}} - m_{\text{s}}$); Liên kết và Độ hụt khối lấy SAU trừ TRƯỚC ($E_{\text{lk s}} - E_{\text{lk tr}}$)"**! Nếu tính ra dấu dương là **tỏa năng lượng**, dấu âm là **thu năng lượng**.
> - **Bẫy 2 (Dùng $E_{\text{lk}}$ thay vì $E_{\text{lkr}}$ để so sánh độ bền vững):** Hạt nhân ${}^{235}\text{U}$ có $E_{\text{lk}} \approx 1780\text{ MeV}$ lớn hơn rất nhiều so với ${}^{56}\text{Fe}$ ($E_{\text{lk}} \approx 492\text{ MeV}$), nhưng **${}^{56}\text{Fe}$ bền vững hơn hẳn** vì $E_{\text{lkr}}(\text{Fe}) \approx 8{,}8 > E_{\text{lkr}}(\text{U}) \approx 7{,}6\text{ MeV/nucleon}$!
> - **Bẫy 3 (Quên độ hụt khối của neutron / proton tự do bằng $0$):** Hạt nhân đơn lẻ chỉ có $1$ hạt như ${}^{1}_{0}\text{n}$ hay ${}^{1}_{1}\text{p}$ có $E_{\text{lk}} = 0$!
> - **Bẫy 4 (Nghĩ phản ứng hạt nhân bảo toàn khối lượng nghỉ):** Nếu khối lượng bảo toàn ($m_{\text{trước}} = m_{\text{sau}}$) thì $\Delta E = 0$, không thể có năng lượng hạt nhân! Phản ứng hạt nhân chỉ bảo toàn **số khối $A$**, không bảo toàn khối lượng nghỉ $m$.

> **[Mẹo giải nhanh]**
> - **Nhớ nhanh quy đổi $1\text{ eV}$ và $1\text{ MeV}$:** $1\text{ eV} = 1{,}6 \cdot 10^{-19}\text{ J} \Rightarrow 1\text{ MeV} = 1{,}6 \cdot 10^{-13}\text{ J}$; và $1\text{ amu}\cdot c^2 = 931{,}5\text{ MeV}$.
> - **Phản ứng tỏa năng lượng luôn đi từ hạt nhân kém bền sang hạt nhân bền hơn:** Nếu thấy tổng $E_{\text{lk sau}} > E_{\text{lk trước}}$ (hoặc $m_{\text{sau}} < m_{\text{trước}}$) thì kết luận ngay phản ứng **tỏa năng lượng** mà không cần tính chi tiết!

> **[Ứng dụng thực tế]** Nhà máy điện hạt nhân dùng lò phản ứng phân hạch có điều khiển ($k = 1$) cung cấp nguồn điện nền ổn định không phát thải $\text{CO}_2$ (chỉ $1\text{ g}$ ${}^{235}\text{U}$ phân hạch tỏa năng lượng tương đương gần $3\text{ tấn}$ than đá!); đồng thời nhân loại đang hợp tác xây dựng lò phản ứng nhiệt hạch quốc tế **ITER** nhằm tái tạo "Mặt Trời nhân tạo" trên Trái Đất với nguồn nhiên liệu deuterium dồi dào từ nước biển.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Cấu tạo, bán kính và năng lượng liên kết của hạt nhân Carbon-12 (Vật lí 12)",
                "prompt_markdown": r"Xét hạt nhân Carbon ${}^{12}_{6}\text{C}$. Cho $m_p = 1{,}0073\text{ amu}$, $m_n = 1{,}0087\text{ amu}$, $m_{\text{C}} = 12{,}0000\text{ amu}$ và $1\text{ amu}\cdot c^2 = 931{,}5\text{ MeV}$. (a) Nêu số proton, số neutron và ước tính bán kính hạt nhân ${}^{12}_{6}\text{C}$ theo công thức $R = 1{,}2 \cdot 10^{-15} A^{1/3}\text{ (m)}$. (b) Tính độ hụt khối, năng lượng liên kết và năng lượng liên kết riêng của hạt nhân này.",
                "hint_markdown": r"Hạt nhân ${}^{12}_{6}\text{C}$ có $Z = 6, N = 6, A = 12$. Áp dụng $\Delta m = 6m_p + 6m_n - m_{\text{C}}$, $E_{\text{lk}} = \Delta m \cdot 931{,}5$ và $E_{\text{lkr}} = E_{\text{lk}}/12$.",
                "solution_markdown": r"""**a) Cấu tạo và bán kính hạt nhân ${}^{12}_{6}\text{C}$:**
- Số proton $Z = 6$; số neutron $N = A - Z = 12 - 6 = 6$; tổng số nucleon $A = 12$.
- Bán kính hạt nhân:
$$R \approx 1{,}2 \cdot 10^{-15} \cdot 12^{1/3} \approx 1{,}2 \cdot 10^{-15} \cdot 2{,}289 \approx 2{,}75 \cdot 10^{-15}\text{ m} = 2{,}75\text{ fm}.$$

**b) Độ hụt khối, năng lượng liên kết và năng lượng liên kết riêng:**
$$\Delta m = 6 \cdot 1{,}0073 + 6 \cdot 1{,}0087 - 12{,}0000 = 12{,}0960 - 12{,}0000 = 0{,}0960\text{ amu}.$$
$$E_{\text{lk}} = \Delta m \cdot 931{,}5 = 0{,}0960 \cdot 931{,}5 = 89{,}424 \approx 89{,}42\text{ MeV}.$$
$$E_{\text{lkr}} = \frac{E_{\text{lk}}}{12} = \frac{89{,}424}{12} = 7{,}452 \approx 7{,}45\text{ MeV/nucleon}.$$""",
            },
            {
                "source_label": "Thông hiểu · Phản ứng nhiệt hạch D + T và năng lượng tỏa ra (Vật lí 12)",
                "prompt_markdown": r"Xét phản ứng tổng hợp hạt nhân (nhiệt hạch) giữa hạt nhân deuterium và tritium: ${}^{2}_{1}\text{H} + {}^{3}_{1}\text{H} \to {}^{4}_{2}\text{He} + X$. Biết $m_{\text{D}} = 2{,}0136\text{ amu}$, $m_{\text{T}} = 3{,}0155\text{ amu}$, $m_{\text{He}} = 4{,}0015\text{ amu}$, $m_n = 1{,}0087\text{ amu}$ và $1\text{ amu}\cdot c^2 = 931{,}5\text{ MeV}$. (a) Xác định hạt $X$. (b) Phản ứng này tỏa hay thu bao nhiêu $\text{MeV}$ năng lượng?",
                "hint_markdown": r"Áp dụng bảo toàn số khối $A$ và điện tích $Z$ để tìm $X$; sau đó tính $\Delta E = (m_{\text{trước}} - m_{\text{sau}})\cdot 931{,}5\text{ MeV}$.",
                "solution_markdown": r"""**a) Xác định hạt $X$ (${}^{A_X}_{Z_X}X$):**
- Bảo toàn số khối: $2 + 3 = 4 + A_X \Rightarrow A_X = 1$.
- Bảo toàn điện tích: $1 + 1 = 2 + Z_X \Rightarrow Z_X = 0$.
Vậy $X$ chính là hạt **neutron** (${}^{1}_{0}\text{n}$).

**b) Năng lượng phản ứng:**
- Tổng khối lượng trước phản ứng: $m_{\text{trước}} = 2{,}0136 + 3{,}0155 = 5{,}0291\text{ amu}$.
- Tổng khối lượng sau phản ứng: $m_{\text{sau}} = 4{,}0015 + 1{,}0087 = 5{,}0102\text{ amu}$.
- Độ chênh lệch khối lượng: $m_{\text{trước}} - m_{\text{sau}} = 5{,}0291 - 5{,}0102 = +0{,}0189\text{ amu} > 0$.
Vậy phản ứng **tỏa năng lượng**:
$$\Delta E = 0{,}0189 \cdot 931{,}5 \approx 17{,}61\text{ MeV}.$$""",
            },
            {
                "source_label": "Vận dụng · Năng lượng phân hạch từ 1 gam Uranium-235 (Vật lí 12)",
                "prompt_markdown": r"Mỗi hạt nhân ${}^{235}_{92}\text{U}$ khi phân hạch tỏa ra năng lượng trung bình $\Delta E = 200\text{ MeV}$. Cho số Avogadro $N_A = 6{,}02 \cdot 10^{23}\text{ mol}^{-1}$, $1\text{ MeV} = 1{,}6 \cdot 10^{-13}\text{ J}$ và $1\text{ kWh} = 3{,}6 \cdot 10^6\text{ J}$. Tính tổng năng lượng tỏa ra (theo đơn vị $\text{J}$ và $\text{kWh}$) khi phân hạch hoàn toàn $m = 1\text{ g}$ đồng vị ${}^{235}_{92}\text{U}$.",
                "hint_markdown": r"Tính số hạt nhân $N = \frac{m}{235}N_A$, nhân với năng lượng mỗi phân hạch đổi sang $\text{J}$, rồi chia cho $3{,}6 \cdot 10^6$ để ra $\text{kWh}$.",
                "solution_markdown": r"""**Bước 1. Số hạt nhân ${}^{235}_{92}\text{U}$ có trong $1\text{ g}$:**
$$N = \frac{m}{A} N_A = \frac{1}{235} \cdot 6{,}02 \cdot 10^{23} \approx 2{,}562 \cdot 10^{21}\text{ hạt nhân}.$$

**Bước 2. Tổng năng lượng tỏa ra (theo đơn vị $\text{J}$):**
$$E = N \cdot \Delta E = 2{,}562 \cdot 10^{21} \cdot (200 \cdot 1{,}6 \cdot 10^{-13}) = 2{,}562 \cdot 10^{21} \cdot 3{,}2 \cdot 10^{-11} \approx 8{,}20 \cdot 10^{10}\text{ J}.$$

**Bước 3. Quy đổi sang đơn vị điện năng $\text{kWh}$:**
$$E \approx \frac{8{,}20 \cdot 10^{10}}{3{,}6 \cdot 10^6} \approx 22\,778\text{ kWh}.$$
Chỉ $1\text{ g}$ ${}^{235}\text{U}$ giải phóng năng lượng tương đương đốt gần $3\text{ tấn}$ than đá!""",
            },
        ],
        "quiz": [
            _mc(
                r"Các hạt nhân **đồng vị** của cùng một nguyên tố hóa học là những hạt nhân có đặc điểm nào sau đây?",
                [
                    r"Cùng số khối $A$, khác số proton $Z$",
                    r"Cùng số proton $Z$, khác số neutron $N$ (và khác số khối $A$)",
                    r"Cùng số neutron $N$, khác số proton $Z$",
                    r"Cùng khối lượng nghỉ nhưng khác điện tích",
                ],
                1,
                r"Đồng vị nằm cùng ô trong bảng tuần hoàn nên có cùng số proton $Z$, nhưng khác nhau về số neutron $N$ và số khối $A$.",
            ),
            _mc(
                r"Đại lượng vật lí nào sau đây đặc trưng trực tiếp cho **mức độ bền vững** của một hạt nhân nguyên tử?",
                [
                    r"Số khối $A$",
                    r"Độ hụt khối $\Delta m$",
                    r"Năng lượng liên kết $E_{\text{lk}}$",
                    r"Năng lượng liên kết riêng $E_{\text{lkr}} = E_{\text{lk}} / A$",
                ],
                3,
                r"Năng lượng liên kết riêng (năng lượng liên kết tính trung bình trên mỗi nucleon) càng lớn thì hạt nhân càng bền vững.",
            ),
            _mc(
                r"Trong một phản ứng hạt nhân bất kì, đại lượng nào sau đây **không** được bảo toàn?",
                [
                    r"Số khối (tổng số nucleon $A$)",
                    r"Điện tích hạt nhân ($Z$)",
                    r"Khối lượng nghỉ của các hạt nhân",
                    r"Động lượng toàn phần và năng lượng toàn phần",
                ],
                2,
                r"Trong phản ứng hạt nhân, khối lượng nghỉ không bảo toàn (chênh lệch khối lượng nghỉ chuyển thành năng lượng tỏa/thu theo $\Delta E = \Delta m c^2$).",
            ),
            _mc(
                r"Nguồn gốc năng lượng khổng lồ phát sáng liên tục hàng tỉ năm của Mặt Trời và các ngôi sao là nhờ phản ứng nào sau đây?",
                [
                    r"Phản ứng phân hạch dây chuyền của Uranium-235",
                    r"Phản ứng nhiệt hạch (tổng hợp các hạt nhân nhẹ hydrogen thành helium)",
                    r"Phản ứng hóa học đốt cháy khí hydrogen trong oxygen",
                    r"Phản ứng phóng xạ tự nhiên của đồng vị Polonium",
                ],
                1,
                r"Trong lõi Mặt Trời ở nhiệt độ hàng chục triệu K, các hạt nhân hydrogen tổng hợp thành helium qua phản ứng nhiệt hạch giải phóng năng lượng cực lớn.",
            ),
            _tf(
                r"Xét phản ứng phân hạch của hạt nhân Uranium-235 khi hấp thụ một neutron chậm: ${}^{1}_{0}\text{n} + {}^{235}_{92}\text{U} \to {}^{141}_{56}\text{Ba} + {}^{92}_{36}\text{Kr} + k\,{}^{1}_{0}\text{n}$. Xét các nhận định sau:",
                [
                    r"Số neutron tự do sinh ra sau mỗi phân hạch trên là $k = 3$.",
                    r"Tổng khối lượng nghỉ của các hạt sau phản ứng lớn hơn tổng khối lượng nghỉ của các hạt trước phản ứng.",
                    r"Năng lượng liên kết riêng của hạt nhân ${}^{141}_{56}\text{Ba}$ và ${}^{92}_{36}\text{Kr}$ lớn hơn năng lượng liên kết riêng của ${}^{235}_{92}\text{U}$.",
                    r"Trong lò phản ứng hạt nhân phát điện, người ta dùng thanh điều khiển để giữ hệ số nhân neutron bằng $1$ giúp phản ứng diễn ra ổn định.",
                ],
                [True, False, True, True],
                r"a) Đúng: bảo toàn số khối $1 + 235 = 141 + 92 + k \Rightarrow k = 3$. b) Sai: phản ứng phân hạch **tỏa năng lượng** nên $m_{\text{sau}} < m_{\text{trước}}$. c) Đúng: các hạt nhân trung bình tạo thành bền vững hơn hạt nhân nặng ban đầu. d) Đúng: giữ hệ số nhân neutron $k = 1$ để duy trì công suất ổn định.",
            ),
            _sa(
                r"Hạt nhân Uranium ${}^{235}_{92}\text{U}$ có bao nhiêu hạt **neutron**?",
                ["143"],
                143.0,
                r"Số neutron của hạt nhân là $N = A - Z = 235 - 92 = 143$.",
                unit="neutron",
            ),
            _sa(
                r"Xét phản ứng nhiệt hạch ${}^{2}_{1}\text{H} + {}^{3}_{1}\text{H} \to {}^{4}_{2}\text{He} + {}^{1}_{0}\text{n}$. Biết năng lượng liên kết của các hạt nhân ${}^{2}_{1}\text{H}$, ${}^{3}_{1}\text{H}$ và ${}^{4}_{2}\text{He}$ lần lượt là $2{,}2\text{ MeV}$, $8{,}5\text{ MeV}$ và $28{,}3\text{ MeV}$. Năng lượng tỏa ra của phản ứng này bằng bao nhiêu $\text{MeV}$?",
                ["17,6", "17.6"],
                17.6,
                r"Năng lượng liên kết của neutron tự do bằng $0$. Do đó $\Delta E = E_{\text{lk sau}} - E_{\text{lk trước}} = 28{,}3 - (2{,}2 + 8{,}5) = 17{,}6\text{ MeV}$.",
                unit="MeV",
            ),
        ],
    },

    {
        "id": "phys-12-ctst-4",
        "subject_id": "physics",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương IV: Vật lí hạt nhân",
        "title": "Hiện tượng phóng xạ, Chu kì bán rã & An toàn bức xạ hạt nhân",
        "summary": "Bản chất tự phát – ngẫu nhiên của phóng xạ, đặc tính 4 loại tia α, β⁻, β⁺, γ, định luật phóng xạ hàm mũ N(t) = N₀·2^(-t/T), chu kì bán rã T, độ phóng xạ H (Bq), định tuổi Carbon-14, y học hạt nhân và 3 nguyên tắc an toàn bức xạ.",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1208,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Sau bài học này, học sinh nắm vững và vận dụng được:
> - Trình bày được bản chất tự phát – ngẫu nhiên của **hiện tượng phóng xạ**; phân biệt rõ bản chất, điện tích, độ lệch trong điện/từ trường và khả năng đâm xuyên – ion hóa của các tia **$\alpha$, $\beta^-$, $\beta^+$ và $\gamma$**.
> - Vận dụng thành thạo **Định luật phóng xạ** $N(t) = N_0 2^{-t/T} = N_0 e^{-\lambda t}$, khái niệm **chu kì bán rã $T$**, **hằng số phóng xạ $\lambda$** và **độ phóng xạ $H = \lambda N$** ($\text{Bq}$) để giải bài toán định tuổi cổ vật và tỉ số hạt nhân con/mẹ.
> - Nêu được các ứng dụng quan trọng của đồng vị phóng xạ trong y học, công nghiệp, khảo cổ và thực hành đúng **3 nguyên tắc vàng đảm bảo an toàn phóng xạ** (Thời gian – Khoảng cách – Che chắn).

![Đồ thị phân rã phóng xạ hàm mũ theo chu kì bán rã T và so sánh khả năng đâm xuyên của tia alpha, beta, gamma](/diagrams/physics/phys-12-ctst-4.svg)

### 2. Kiến thức cốt lõi & Bản chất vật lí

> **[Định nghĩa]** **Hiện tượng phóng xạ** là quá trình phân rã tự phát của một hạt nhân không bền vững, phát ra các tia phóng xạ và biến đổi thành hạt nhân khác. Quá trình phóng xạ có tính **tự phát và ngẫu nhiên**, hoàn toàn **không phụ thuộc vào các tác động vật lí hay hóa học bên ngoài** (như nhiệt độ, áp suất, điện trường hay phản ứng hóa học). **Chu kì bán rã $T$** là khoảng thời gian sau đó một nửa ($50\%$) số hạt nhân phóng xạ ban đầu bị phân rã.

#### 2.1. So sánh Bản chất & Đặc tính các Tia phóng xạ ($\alpha, \beta^-, \beta^+, \gamma$)

| Loại tia phóng xạ | Bản chất vật lí & Kí hiệu | Biến đổi hạt nhân mẹ $\to$ con | Lệch trong điện / từ trường | Khả năng ion hóa & Đâm xuyên |
| :--- | :--- | :--- | :--- | :--- |
| **Tia $\alpha$** | Dòng hạt nhân ${}^{4}_{2}\text{He}$ (mang điện $+2e$) | $Z$ giảm $2$, $A$ giảm $4$ (lùi $2$ ô BTH) | Lệch về bản **âm** (ít lệch hơn $\beta$ vì nặng) | Ion hóa **rất mạnh**; đâm xuyên **rất yếu** (tờ giấy hoặc vài $\text{cm}$ không khí chặn được) |
| **Tia $\beta^-$** | Dòng electron ${}^{0}_{-1}\text{e}$ (mang điện $-e$; do $n \to p + e^- + \tilde{\nu}_e$) | $Z$ **tăng $1$**, $A$ không đổi (tiến $1$ ô BTH) | Lệch mạnh về bản **dương** | Ion hóa trung bình; xuyên qua giấy, bị chặn bởi tấm nhôm dày vài $\text{mm}$ |
| **Tia $\beta^+$** | Dòng positron ${}^{0}_{+1}\text{e}$ (mang điện $+e$; do $p \to n + e^+ + \nu_e$) | $Z$ **giảm $1$**, $A$ không đổi (lùi $1$ ô BTH) | Lệch mạnh về bản **âm** | Tương tự $\beta^-$; gặp electron tự do sẽ hủy cặp phát ra $2$ photon $\gamma$ |
| **Tia $\gamma$** | Sóng điện từ bước sóng cực ngắn (photon năng lượng cao, không mang điện) | **Không đổi $Z$ và $A$** (hạt nhân từ trạng thái kích thích về cơ bản) | **Không bị lệch** trong điện trường & từ trường | Ion hóa yếu nhất; đâm xuyên **cực mạnh** (cần lớp **chì dày** hoặc tường bê tông dày cản lại) |

#### 2.2. Định luật Phóng xạ, Hằng số phóng xạ & Độ phóng xạ $H$

**Số hạt nhân và Khối lượng chất phóng xạ còn lại sau thời gian $t$:**
$$N(t) = N_0 \cdot 2^{-t/T} = N_0 e^{-\lambda t} \qquad;\qquad m(t) = m_0 \cdot 2^{-t/T} = m_0 e^{-\lambda t}$$

**Số hạt nhân đã bị phân rã (= số hạt nhân con sinh ra nếu tỉ lệ $1:1$):**
$$\Delta N = N_0 - N(t) = N_0\left(1 - 2^{-t/T}\right) \qquad;\qquad \frac{\Delta N}{N(t)} = 2^{t/T} - 1$$

**Hằng số phóng xạ $\lambda$, Chu kì bán rã $T$ và Độ phóng xạ $H$:**
$$\lambda = \frac{\ln 2}{T} \approx \frac{0{,}693}{T} \qquad;\qquad H(t) = \lambda N(t) = H_0 \cdot 2^{-t/T} = H_0 e^{-\lambda t}$$

> **[Công thức trọng tâm]**
> - **Đơn vị chuẩn SI của Độ phóng xạ $H$:** **Becquerel ($\text{Bq}$)** ($1\text{ Bq} = 1\text{ phân rã/giây}$). Đơn vị cũ hay gặp trong y học: **Curie ($\text{Ci}$)** với $1\text{ Ci} = 3{,}7 \cdot 10^{10}\text{ Bq}$.
> - **Bắt buộc đổi $T$ sang GIÂY ($\text{s}$)** khi tính $\lambda = \frac{\ln 2}{T}$ để tính độ phóng xạ $H = \lambda N$ theo $\text{Bq}$! (Còn khi tính tỉ số $2^{-t/T}$, chỉ cần $t$ và $T$ cùng đơn vị ngày/giờ/năm là được!)
> - **Ba nguyên tắc vàng An toàn bức xạ hạt nhân:** (1) **Giảm tối đa thời gian** tiếp xúc nguồn phóng xạ; (2) **Tăng tối đa khoảng cách** tới nguồn (cường độ bức xạ giảm tỉ lệ nghịch bình phương khoảng cách $\propto 1/r^2$); (3) **Sử dụng tấm che chắn phù hợp** (nhôm/nhựa cho $\beta$, chì/bê tông dày cho $\gamma$, đeo trang bị phòng hộ và biển cảnh báo phóng xạ chuẩn quốc tế!).

### 3. Phân dạng bài tập & Phương pháp giải

#### Dạng 1: Cân bằng chuỗi phóng xạ & Đếm số lần phóng xạ $\alpha, \beta^-$
- **Nhận diện:** Hạt nhân mẹ ${}^{A_1}_{Z_1}\text{X}$ sau chuỗi $x$ phóng xạ $\alpha$ và $y$ phóng xạ $\beta^-$ biến thành hạt nhân con ${}^{A_2}_{Z_2}\text{Y}$.
- **Các bước giải:** **Bước 1:** Vì tia $\beta^-$ không làm đổi số khối $A$, tìm ngay số phóng xạ $\alpha$ trước: $x = \frac{A_1 - A_2}{4}$ → **Bước 2:** Dùng bảo toàn điện tích $Z_1 = Z_2 + 2x - y$ để rút ngay số phóng xạ $\beta^-$: $y = 2x - (Z_1 - Z_2)$.

#### Dạng 2: Bài toán Định luật phóng xạ & Độ phóng xạ $H = \lambda N$
- **Nhận diện:** Cho $T$, $m_0$ (hoặc $H_0$), tính lượng còn lại, lượng đã phân rã hoặc độ phóng xạ sau thời gian $t$.
- **Các bước giải:** **Bước 1:** Tính số chu kì bán rã $k = \frac{t}{T}$ → **Bước 2:** Tính lượng còn lại nhân $2^{-k}$, lượng đã phân rã nhân $(1 - 2^{-k})$ → **Bước 3:** Nếu tính $H$ theo $\text{Bq}$, đổi $T$ sang giây ($\text{s}$), tính $N = \frac{m}{A}N_A$ rồi tính $H = \frac{\ln 2}{T} N$.

#### Dạng 3: Xác định tuổi cổ vật (Carbon-14) & Tỉ số hạt nhân con / hạt nhân mẹ
- **Nhận diện:** Mẫu gỗ cổ có độ phóng xạ giảm còn $p\%$ so với gỗ tươi, hoặc mẫu đá cổ có tỉ số số hạt nhân con trên mẹ (hoặc tỉ số khối lượng $m_{\text{con}}/m_{\text{mẹ}}$).
- **Các bước giải:** **Bước 1:** Từ $\frac{H}{H_0} = 2^{-t/T}$, lấy logarit cơ số $2$: $t = T \log_2\left(\frac{H_0}{H}\right)$ → **Bước 2:** Với tỉ số số hạt con/mẹ: $\frac{N_{\text{con}}}{N_{\text{mẹ}}} = 2^{t/T} - 1 \Rightarrow t = T\log_2\left(1 + \frac{N_{\text{con}}}{N_{\text{mẹ}}}\right)$ → **Bước 3:** Nếu đề cho **tỉ số khối lượng** $\frac{m_{\text{con}}}{m_{\text{mẹ}}}$, phải nhớ nhân thêm tỉ số số khối: $\frac{m_{\text{con}}}{m_{\text{mẹ}}} = \frac{A_{\text{con}}}{A_{\text{mẹ}}}\left(2^{t/T} - 1\right)$!

> **[Ví dụ minh họa]** Đồng vị phóng xạ Iodine ${}^{131}_{53}\text{I}$ dùng trong điều trị ung thư tuyến giáp có chu kì bán rã $T = 8\text{ ngày}$. Ban đầu có một mẫu phóng xạ tinh khiết khối lượng $m_0 = 20\text{ mg}$. Tính khối lượng ${}^{131}_{53}\text{I}$ còn lại và khối lượng đã bị phân rã sau $t = 24\text{ ngày}$.
> - **Bước 1 (Tính số chu kì bán rã):** $k = \frac{t}{T} = \frac{24}{8} = 3$ chu kì bán rã.
> - **Bước 2 (Khối lượng còn lại):** $m = m_0 \cdot 2^{-k} = 20 \cdot 2^{-3} = \frac{20}{8} = 2{,}5\text{ mg}$ ($12{,}5\%$ ban đầu).
> - **Bước 3 (Khối lượng đã bị phân rã):** $\Delta m = m_0 - m = 20 - 2{,}5 = 17{,}5\text{ mg}$ (chiếm $87{,}5\%$ lượng ban đầu).

### 4. Bẫy đề thi, Mẹo giải nhanh & Ứng dụng thực tế

> **[Bẫy & Sai lầm thường gặp]**
> - **Bẫy 1 (Đọc nhầm đề hỏi "còn lại" hay "đã bị phân rã"):** Sau $2T$, lượng **còn lại** là $25\%$, còn lượng **đã phân rã** là $75\%$! Sai một từ khóa là mất trọn điểm câu trắc nghiệm!
> - **Bẫy 2 (Tưởng nung nóng hay nén áp suất cao sẽ đẩy nhanh tốc độ phóng xạ):** Sai hoàn toàn! Chu kì bán rã $T$ và hằng số phóng xạ $\lambda$ là **bất biến** trước mọi thay đổi nhiệt độ, áp suất hay trạng thái hóa học.
> - **Bẫy 3 (Quên tỉ số số khối $\frac{A_{\text{con}}}{A_{\text{mẹ}}}$ khi tính khối lượng hạt nhân con tạo thành):** $1$ hạt mẹ ${}^{210}\text{Po}$ phân rã $\alpha$ thành $1$ hạt con ${}^{206}\text{Pb}$, số hạt bằng nhau ($\Delta N_{\text{Po}} = N_{\text{Pb}}$) nhưng khối lượng hạt con là $m_{\text{Pb}} = \frac{206}{210}\Delta m_{\text{Po}}$ (nhỏ hơn $\Delta m_{\text{Po}}$ vì mất $4\text{ amu}$ theo hạt $\alpha$ bay đi!).
> - **Bẫy 4 (Quên đổi chu kì bán rã $T$ sang giây khi tính $H$ theo $\text{Bq}$):** Để nguyên $T$ tính theo ngày sẽ làm $H$ sai lệch tới $86\,400$ lần!

> **[Mẹo giải nhanh]**
> - **Bảng luỹ thừa vàng của $2^{-k}$ (nhẩm trong $2$ giây):** $k = 1 \to 50\%$; $k = 2 \to 25\%$; $k = 3 \to 12{,}5\%$; $k = 4 \to 6{,}25\%$; $k = 5 \to 3{,}125\%$. Tương ứng tỉ số $\frac{\Delta N}{N} = 2^k - 1$ là $1, 3, 7, 15, 31$!
> - **Xấp xỉ siêu nhanh khi $t \ll T$:** Khi thời gian đo cực nhỏ so với chu kì bán rã (ví dụ đo trong $1\text{ phút}$ với đồng vị $T = 10\text{ năm}$), số hạt phân rã xấp xỉ $\Delta N \approx N_0 \lambda t = H_0 \cdot t$ (không cần bấm $1 - e^{-10^{-7}}$ dễ làm máy tính làm tròn thành $0$!).

> **[Ứng dụng thực tế]** Trong **y học hạt nhân**, đồng vị ${}^{131}\text{I}$ điều trị cường giáp/ung thư tuyến giáp, ${}^{60}\text{Co}$ dùng trong máy xạ trị tiêu diệt tế bào u ác tính, còn ${}^{18}\text{F}$ (phát $\beta^+$) dùng trong máy chụp cắt lớp **PET/CT** chẩn đoán sớm ung thư; trong **khảo cổ học**, phương pháp định tuổi Carbon-14 ($T = 5730\text{ năm}$) xác định chính xác niên đại các hóa thạch hữu cơ cổ đại tới $50\,000\text{ năm}$; trong **nông nghiệp**, chiếu xạ tia $\gamma$ giúp diệt mầm bệnh, bảo quản trái cây xuất khẩu an toàn mà không làm thực phẩm bị nhiễm phóng xạ.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Viết và phân loại các phương trình phân rã phóng xạ (Vật lí 12)",
                "prompt_markdown": r"Hoàn thành các phương trình phóng xạ dưới đây bằng cách tìm hạt nhân/hạt còn thiếu $X, Y, Z$ và gọi đúng tên từng loại phóng xạ ($\alpha$, $\beta^-$ hay $\beta^+$): (a) ${}^{226}_{88}\text{Ra} \to {}^{222}_{86}\text{Rn} + X$; (b) ${}^{14}_{6}\text{C} \to {}^{14}_{7}\text{N} + Y + \tilde{\nu}_e$; (c) ${}^{18}_{9}\text{F} \to {}^{18}_{8}\text{O} + Z + \nu_e$.",
                "hint_markdown": r"Áp dụng bảo toàn số khối $A$ (chỉ số trên) và điện tích $Z$ (chỉ số dưới) cho từng phương trình (chú ý neutrino $\nu_e$ và phản neutrino $\tilde{\nu}_e$ có $A = 0, Z = 0$).",
                "solution_markdown": r"""**a) Phương trình ${}^{226}_{88}\text{Ra} \to {}^{222}_{86}\text{Rn} + X$:**
- $A_X = 226 - 222 = 4$; $Z_X = 88 - 86 = 2 \Rightarrow X$ là ${}^{4}_{2}\text{He}$ (**phóng xạ $\alpha$**).

**b) Phương trình ${}^{14}_{6}\text{C} \to {}^{14}_{7}\text{N} + Y + \tilde{\nu}_e$:**
- $A_Y = 14 - 14 = 0$; $Z_Y = 6 - 7 = -1 \Rightarrow Y$ là electron ${}^{0}_{-1}\text{e}$ (**phóng xạ $\beta^-$**).

**c) Phương trình ${}^{18}_{9}\text{F} \to {}^{18}_{8}\text{O} + Z + \nu_e$:**
- $A_Z = 18 - 18 = 0$; $Z_Z = 9 - 8 = +1 \Rightarrow Z$ là positron ${}^{0}_{+1}\text{e}$ (**phóng xạ $\beta^+$**, ứng dụng trong chụp ảnh PET y học).""",
            },
            {
                "source_label": "Thông hiểu · Độ phóng xạ, hằng số phóng xạ và số hạt nhân ban đầu (Vật lí 12)",
                "prompt_markdown": r"Một mẫu đồng vị phóng xạ Polonium ${}^{210}_{84}\text{Po}$ có chu kì bán rã $T = 138\text{ ngày}$ và độ phóng xạ ban đầu là $H_0 = 800\text{ kBq}$ (lấy $\ln 2 \approx 0{,}693$ và $1\text{ ngày} = 86\,400\text{ s}$). (a) Tính độ phóng xạ còn lại của mẫu sau $t = 276\text{ ngày}$. (b) Tính hằng số phóng xạ $\lambda$ (theo $\text{s}^{-1}$) và số hạt nhân ${}^{210}_{84}\text{Po}$ ban đầu $N_0$.",
                "hint_markdown": r"Phần (a) dùng $H = H_0 \cdot 2^{-t/T}$. Phần (b) đổi $T$ sang giây để tính $\lambda = \frac{\ln 2}{T}$, rồi suy ra $N_0 = \frac{H_0}{\lambda}$ (đổi $H_0 = 8 \cdot 10^5\text{ Bq}$).",
                "solution_markdown": r"""**a) Độ phóng xạ còn lại sau $t = 276\text{ ngày}$:**
Ta có $\frac{t}{T} = \frac{276}{138} = 2$ chu kì bán rã:
$$H = H_0 \cdot 2^{-t/T} = 800 \cdot 2^{-2} = \frac{800}{4} = 200\text{ kBq}.$$

**b) Hằng số phóng xạ và số hạt nhân ban đầu:**
Đổi chu kì bán rã sang giây: $T = 138 \cdot 86\,400 = 11\,923\,200\text{ s} \approx 1{,}192 \cdot 10^7\text{ s}$.
$$\lambda = \frac{\ln 2}{T} = \frac{0{,}693}{11\,923\,200} \approx 5{,}81 \cdot 10^{-8}\text{ s}^{-1}.$$
Từ $H_0 = \lambda N_0$ (với $H_0 = 800\text{ kBq} = 8 \cdot 10^5\text{ Bq}$):
$$N_0 = \frac{H_0}{\lambda} = \frac{8 \cdot 10^5}{5{,}81 \cdot 10^{-8}} \approx 1{,}38 \cdot 10^{13}\text{ hạt nhân}.$$""",
            },
            {
                "source_label": "Vận dụng · Định tuổi cổ vật bằng Carbon-14 và tỉ số hạt nhân con/mẹ (Vật lí 12)",
                "prompt_markdown": r"Trong một cuộc khai quật khảo cổ, người ta tìm thấy một mẫu gỗ cổ có độ phóng xạ của đồng vị ${}^{14}_{6}\text{C}$ chỉ bằng $25\%$ so với độ phóng xạ của một mẫu gỗ tươi cùng loại và cùng khối lượng. Biết chu kì bán rã của ${}^{14}_{6}\text{C}$ là $T = 5730\text{ năm}$. (a) Xác định niên đại (tuổi) của mẫu gỗ cổ vật đó. (b) Tại thời điểm đo, tỉ số giữa số hạt nhân con ${}^{14}_{7}\text{N}$ được tạo thành từ phân rã và số hạt nhân mẹ ${}^{14}_{6}\text{C}$ còn lại trong mẫu bằng bao nhiêu?",
                "hint_markdown": r"Từ $\frac{H}{H_0} = 2^{-t/T} = 0{,}25 = 2^{-2}$ suy ra $t = 2T$. Tỉ số hạt con / hạt mẹ còn lại là $\frac{\Delta N}{N} = 2^{t/T} - 1$.",
                "solution_markdown": r"""**a) Xác định tuổi của mẫu gỗ cổ vật:**
Áp dụng định luật giảm độ phóng xạ:
$$\frac{H}{H_0} = 2^{-t/T} = 25\% = \frac{1}{4} = 2^{-2} \Rightarrow \frac{t}{T} = 2.$$
Suy ra niên đại của mẫu gỗ cổ là:
$$t = 2T = 2 \cdot 5730 = 11\,460\text{ năm}.$$

**b) Tỉ số số hạt nhân con ${}^{14}_{7}\text{N}$ sinh ra và số hạt nhân mẹ ${}^{14}_{6}\text{C}$ còn lại:**
Mỗi hạt nhân mẹ ${}^{14}_{6}\text{C}$ phân rã $\beta^-$ tạo ra đúng $1$ hạt nhân con ${}^{14}_{7}\text{N}$ nên $N_{\text{con}} = \Delta N = N_0(1 - 2^{-t/T})$:
$$\frac{N_{\text{con}}}{N_{\text{mẹ}}} = \frac{1 - 2^{-t/T}}{2^{-t/T}} = 2^{t/T} - 1 = 2^2 - 1 = 3.$$""",
            },
        ],
        "quiz": [
            _mc(
                r"Trong các tia phóng xạ $\alpha$, $\beta^-$, $\beta^+$ và $\gamma$, tia nào **không bị lệch** khi đi qua điện trường đều và từ trường đều?",
                [r"Tia $\alpha$", r"Tia $\beta^-$", r"Tia $\beta^+$", r"Tia $\gamma$"],
                3,
                r"Tia $\gamma$ có bản chất là sóng điện từ (photon năng lượng cao) không mang điện tích nên không chịu tác dụng của lực điện hay lực từ.",
            ),
            _mc(
                r"Sắp xếp các tia phóng xạ theo thứ tự **khả năng đâm xuyên tăng dần** trong vật chất:",
                [
                    r"$\gamma < \beta < \alpha$",
                    r"$\alpha < \beta < \gamma$",
                    r"$\beta < \alpha < \gamma$",
                    r"$\alpha < \gamma < \beta$",
                ],
                1,
                r"Tia $\alpha$ đâm xuyên yếu nhất (tờ giấy chặn được), tiếp đến tia $\beta$ (tấm nhôm vài mm), mạnh nhất là tia $\gamma$ (cần lớp chì hoặc bê tông dày).",
            ),
            _mc(
                r"Phát biểu nào sau đây về **chu kì bán rã $T$** của một chất phóng xạ là **đúng**?",
                [
                    r"Chu kì bán rã giảm mạnh khi tăng nhiệt độ mẫu chất lên cao",
                    r"Chu kì bán rã phụ thuộc vào khối lượng ban đầu $m_0$ của mẫu chất",
                    r"Chu kì bán rã chỉ phụ thuộc vào bản chất hạt nhân phóng xạ, không phụ thuộc điều kiện môi trường bên ngoài",
                    r"Sau thời gian $2T$, toàn bộ chất phóng xạ đã bị phân rã hết hoàn toàn",
                ],
                2,
                r"Phóng xạ là quá trình hoàn toàn bên trong hạt nhân nên $T$ chỉ phụ thuộc bản chất hạt nhân, không phụ thuộc nhiệt độ, áp suất hay khối lượng mẫu.",
            ),
            _mc(
                r"Ba nguyên tắc cơ bản nhất để đảm bảo **an toàn phóng xạ** khi làm việc gần nguồn phóng xạ là:",
                [
                    r"Giảm thời gian tiếp xúc, tăng khoảng cách tới nguồn và sử dụng tấm che chắn phù hợp",
                    r"Tăng nhiệt độ phòng, giảm độ ẩm và giữ yên nguồn phóng xạ",
                    r"Tăng thời gian tiếp xúc để cơ thể quen dần và giảm khoảng cách",
                    r"Đóng kín cửa sổ và tắt toàn bộ thiết bị điện trong phòng",
                ],
                0,
                r"Ba nguyên tắc vàng bảo vệ bức xạ là: giảm tối đa thời gian phơi nhiễm, giữ khoảng cách càng xa càng tốt ($I \propto 1/r^2$) và dùng vật liệu che chắn thích hợp.",
            ),
            _tf(
                r"Một mẫu phóng xạ ban đầu chứa $N_0$ hạt nhân có chu kì bán rã $T = 10\text{ giờ}$ và hằng số phóng xạ $\lambda$. Xét các nhận định sau:",
                [
                    r"Sau $10\text{ giờ}$, số hạt nhân phóng xạ còn lại đúng bằng $0{,}5 N_0$.",
                    r"Sau $20\text{ giờ}$, phần trăm số hạt nhân đã bị phân rã là $75\%$.",
                    r"Độ phóng xạ $H$ của mẫu giảm dần theo quy luật hàm mũ giống như số hạt nhân còn lại $N(t)$.",
                    r"Đơn vị chuẩn SI của độ phóng xạ là Tesla ($\text{T}$).",
                ],
                [True, True, True, False],
                r"a) Đúng: sau $1T$, $N = N_0/2$. b) Đúng: sau $2T$, còn $25\%$ nên đã phân rã $100\% - 25\% = 75\%$. c) Đúng: $H(t) = \lambda N(t) = H_0 2^{-t/T}$. d) Sai: đơn vị SI của độ phóng xạ là Becquerel ($\text{Bq}$), không phải Tesla.",
            ),
            _sa(
                r"Một mẫu chất phóng xạ có chu kì bán rã $T = 8\text{ ngày}$ và khối lượng ban đầu $m_0 = 64\text{ g}$. Sau thời gian $24\text{ ngày}$, khối lượng chất phóng xạ còn lại bằng bao nhiêu gam?",
                ["8", "8,0", "8.0"],
                8.0,
                r"Số chu kì bán rã là $24 / 8 = 3$. Khối lượng còn lại $m = 64 \cdot 2^{-3} = \frac{64}{8} = 8\text{ g}$.",
                unit="g",
            ),
            _sa(
                r"Một đồng vị phóng xạ có chu kì bán rã $T$. Sau khoảng thời gian $t = 3T$, tỉ số giữa số hạt nhân đã bị phân rã ($\Delta N$) và số hạt nhân phóng xạ còn lại ($N$) bằng bao nhiêu?",
                ["7", "7,0", "7.0"],
                7.0,
                r"Áp dụng công thức $\frac{\Delta N}{N} = 2^{t/T} - 1 = 2^3 - 1 = 8 - 1 = 7$.",
                unit="",
            ),
        ],
    },
]
