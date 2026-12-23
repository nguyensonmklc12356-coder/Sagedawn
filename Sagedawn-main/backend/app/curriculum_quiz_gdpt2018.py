"""Curated GDPT 2018 True/False and Short-Answer quiz bank for all 80 canonical lessons."""

from __future__ import annotations

from typing import Any, Dict, List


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


# =============================================================================
# VẬT LÍ — 37 BÀI HỌC CHUẨN GDPT 2018 (LỚP 10, 11, 12)
# =============================================================================
_PHYSICS_QUIZZES: Dict[str, List[Dict[str, Any]]] = {
    # --- Vật lí 10 (8 bài) ---
    "phys-10-kntt-1": [
        _tf(
            "Một ô tô khởi hành từ trạng thái đứng yên chuyển động thẳng nhanh dần đều với gia tốc $a = 2\\text{ m/s}^2$. Xét các nhận định sau:",
            [
                "Sau $5\\text{ s}$, vận tốc của ô tô đạt $10\\text{ m/s}$.",
                "Quãng đường ô tô đi được trong $5\\text{ s}$ đầu là $25\\text{ m}$.",
                "Đồ thị vận tốc – thời gian $v(t)$ là đường thẳng đi qua gốc tọa độ với hệ số góc bằng $2$.",
                "Trong giây thứ $5$, ô tô đi được quãng đường $10\\text{ m}$.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** $v = v_0 + at = 0 + 2 \\cdot 5 = 10\\text{ m/s}$.\n"
            "- **b) Đúng:** $s = \\frac{1}{2}at^2 = \\frac{1}{2} \\cdot 2 \\cdot 25 = 25\\text{ m}$.\n"
            "- **c) Đúng:** $v = 2t$ là đường thẳng qua gốc tọa độ có hệ số góc $a = 2$.\n"
            "- **d) Sai:** Quãng đường trong giây thứ 5 là $s_5 - s_4 = 25 - 16 = 9\\text{ m}$.",
        ),
        _sa(
            "Thả một viên bi rơi tự do từ độ cao $h = 80\\text{ m}$ tại nơi có $g = 10\\text{ m/s}^2$. Tốc độ của viên bi ngay trước khi chạm đất bằng bao nhiêu $\\text{m/s}$?",
            ["40", "40.0", "40,0"],
            40.0,
            "$v = \\sqrt{2gh} = \\sqrt{2 \\cdot 10 \\cdot 80} = \\sqrt{1600} = 40\\text{ m/s}$.",
            unit="m/s",
        ),
    ],
    "phys-10-kntt-2": [
        _tf(
            "Một vật được ném ngang từ độ cao $h = 20\\text{ m}$ với vận tốc ban đầu $v_0 = 15\\text{ m/s}$ (lấy $g = 10\\text{ m/s}^2$, bỏ qua lực cản không khí).",
            [
                "Theo phương ngang, vật chuyển động thẳng đều với vận tốc $15\\text{ m/s}$.",
                "Thời gian vật chuyển động từ lúc ném đến khi chạm đất là $2\\text{ s}$.",
                "Tầm bay xa của vật bằng $30\\text{ m}$.",
                "Nếu tăng vận tốc ném ngang $v_0$ lên gấp đôi thì thời gian chạm đất cũng tăng gấp đôi.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** Không có lực tác dụng theo phương ngang nên $v_x = v_0 = 15\\text{ m/s}$ không đổi.\n"
            "- **b) Đúng:** $t = \\sqrt{\\frac{2h}{g}} = \\sqrt{\\frac{40}{10}} = 2\\text{ s}$.\n"
            "- **c) Đúng:** $L = v_0 t = 15 \\cdot 2 = 30\\text{ m}$.\n"
            "- **d) Sai:** Thời gian rơi $t = \\sqrt{2h/g}$ chỉ phụ thuộc $h$ và $g$, không phụ thuộc $v_0$.",
        ),
        _sa(
            "Một vật được ném xiên từ mặt đất với vận tốc $v_0 = 20\\text{ m/s}$ hợp với phương ngang góc $\\alpha = 30^\\circ$ ($g = 10\\text{ m/s}^2$, bỏ qua lực cản). Độ cao cực đại vật đạt được là bao nhiêu mét?",
            ["5", "5.0", "5,0"],
            5.0,
            "$v_{0y} = v_0\\sin 30^\\circ = 10\\text{ m/s} \\implies H_{\\max} = \\frac{v_{0y}^2}{2g} = \\frac{100}{20} = 5\\text{ m}$.",
            unit="m",
        ),
    ],
    "phys-10-kntt-3": [
        _tf(
            "Một vật khối lượng $m = 4\\text{ kg}$ đang nằm yên trên mặt phẳng ngang, chịu tác dụng lực kéo ngang $F = 20\\text{ N}$. Biết hệ số ma sát trượt là $\\mu = 0{,}25$ và $g = 10\\text{ m/s}^2$.",
            [
                "Trọng lực tác dụng lên vật có độ lớn $P = 40\\text{ N}$.",
                "Lực ma sát trượt có độ lớn $F_{\\text{ms}} = 10\\text{ N}$.",
                "Gia tốc của vật có độ lớn $a = 2{,}5\\text{ m/s}^2$.",
                "Theo định luật I Newton, nếu ngừng tác dụng lực kéo khi vật đang chuyển động thì vật lập tức dừng lại ngay.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** $P = mg = 4 \\cdot 10 = 40\\text{ N}$.\n"
            "- **b) Đúng:** $F_{\\text{ms}} = \\mu N = 0{,}25 \\cdot 40 = 10\\text{ N}$.\n"
            "- **c) Đúng:** $a = \\frac{F - F_{\\text{ms}}}{m} = \\frac{20 - 10}{4} = 2{,}5\\text{ m/s}^2$.\n"
            "- **d) Sai:** Do có quán tính và lực ma sát hữu hạn, vật chuyển động chậm dần đều rồi mới dừng.",
        ),
        _sa(
            "Hợp lực có độ lớn $F = 18\\text{ N}$ tác dụng vào một vật có khối lượng $m = 4{,}5\\text{ kg}$ gây ra cho vật gia tốc bằng bao nhiêu $\\text{m/s}^2$?",
            ["4", "4.0", "4,0"],
            4.0,
            "Theo định luật II Newton: $a = \\frac{F}{m} = \\frac{18}{4{,}5} = 4\\text{ m/s}^2$.",
            unit="m/s²",
        ),
    ],
    "phys-10-cd-2": [
        _tf(
            "Xét sự tổng hợp lực và quy tắc moment lực tác dụng lên vật rắn:",
            [
                "Hai lực đồng quy có độ lớn $F_1 = 3\\text{ N}, F_2 = 4\\text{ N}$ vuông góc nhau có hợp lực $5\\text{ N}$.",
                "Độ lớn hợp lực của hai lực đồng quy luôn nằm trong đoạn $[|F_1 - F_2|; F_1 + F_2]$.",
                "Moment lực đối với một trục quay đặc trưng cho tác dụng làm quay của lực và có đơn vị $\\text{N}\\cdot\\text{m}$.",
                "Một thanh chịu tác dụng của ngẫu lực thì hợp lực khác không.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** $F = \\sqrt{3^2 + 4^2} = 5\\text{ N}$.\n"
            "- **b) Đúng:** Theo bất đẳng thức tam giác vectơ.\n"
            "- **c) Đúng:** $M = F\\cdot d$, đơn vị $\\text{N}\\cdot\\text{m}$.\n"
            "- **d) Sai:** Ngẫu lực gồm hai lực song song, ngược chiều, cùng độ lớn nên hợp lực bằng $\\vec{0}$.",
        ),
        _sa(
            "Một thanh nhẹ có trục quay cố định ở đầu $O$, chịu lực $F = 25\\text{ N}$ tác dụng vuông góc với thanh tại điểm cách $O$ một khoảng $d = 0{,}6\\text{ m}$. Moment lực đối với $O$ bằng bao nhiêu $\\text{N}\\cdot\\text{m}$?",
            ["15", "15.0", "15,0"],
            15.0,
            "$M = F\\cdot d = 25 \\times 0{,}6 = 15\\text{ N}\\cdot\\text{m}$.",
            unit="N·m",
        ),
    ],
    "phys-10-ctst-4": [
        _tf(
            "Một chất điểm chuyển động tròn đều trên đường tròn bán kính $r = 0{,}5\\text{ m}$ với tốc độ dài $v = 2\\text{ m/s}$.",
            [
                "Tốc độ góc của chất điểm là $\\omega = 4\\text{ rad/s}$.",
                "Gia tốc hướng tâm của chất điểm có độ lớn $8\\text{ m/s}^2$.",
                "Vectơ vận tốc luôn tiếp tuyến với quỹ đạo tròn và có độ lớn không đổi.",
                "Lực hướng tâm sinh công dương làm tăng tốc độ của vật chuyển động tròn đều.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** $\\omega = \\frac{v}{r} = \\frac{2}{0{,}5} = 4\\text{ rad/s}$.\n"
            "- **b) Đúng:** $a_{\\text{ht}} = \\frac{v^2}{r} = \\frac{4}{0{,}5} = 8\\text{ m/s}^2$.\n"
            "- **c) Đúng:** Đặc trưng của chuyển động tròn đều.\n"
            "- **d) Sai:** Lực hướng tâm luôn vuông góc với vectơ vận tốc nên không sinh công.",
        ),
        _sa(
            "Một vật khối lượng $m = 1{,}5\\text{ kg}$ chuyển động tròn đều trên quỹ đạo bán kính $r = 0{,}5\\text{ m}$ với tốc độ $v = 4\\text{ m/s}$. Độ lớn lực hướng tâm tác dụng lên vật bằng bao nhiêu $\\text{N}$?",
            ["48", "48.0", "48,0"],
            48.0,
            "$F_{\\text{ht}} = \\frac{mv^2}{r} = \\frac{1{,}5 \\times 16}{0{,}5} = 48\\text{ N}$.",
            unit="N",
        ),
    ],
    "phys-10-kntt-4": [
        _tf(
            "Một cần cẩu nâng đều một thùng hàng khối lượng $500\\text{ kg}$ lên độ cao $6\\text{ m}$ trong thời gian $15\\text{ s}$ (lấy $g = 10\\text{ m/s}^2$).",
            [
                "Công tối thiểu cần thực hiện để nâng thùng hàng là $30\\text{ kJ}$.",
                "Công suất có ích trung bình của cần cẩu là $2\\text{ kW}$.",
                "Nếu hiệu suất của động cơ cần cẩu là $80\\%$ thì công suất toàn phần cần cung cấp là $2{,}5\\text{ kW}$.",
                "Thế năng trọng trường của vật không phụ thuộc vào mốc chọn độ cao.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** $A_i = mgh = 500 \\cdot 10 \\cdot 6 = 30\\,000\\text{ J} = 30\\text{ kJ}$.\n"
            "- **b) Đúng:** $\\mathscr{P}_i = \\frac{30\\,000}{15} = 2000\\text{ W} = 2\\text{ kW}$.\n"
            "- **c) Đúng:** $\\mathscr{P}_{\\text{tp}} = \\frac{2}{0{,}8} = 2{,}5\\text{ kW}$.\n"
            "- **d) Sai:** Thế năng $W_t = mgh$ phụ thuộc trực tiếp vào vị trí chọn mốc thế năng.",
        ),
        _sa(
            "Thả một vật khối lượng $m = 2\\text{ kg}$ rơi tự do từ độ cao $10\\text{ m}$ ($g = 10\\text{ m/s}^2$, chọn mốc thế năng tại mặt đất). Động năng của vật khi ở độ cao $3\\text{ m}$ bằng bao nhiêu Joule?",
            ["140", "140.0", "140,0"],
            140.0,
            "Bảo toàn cơ năng: $W_{\\text{đ}} = mg(h_0 - h) = 2 \\cdot 10 \\cdot (10 - 3) = 140\\text{ J}$.",
            unit="J",
        ),
    ],
    "phys-10-cd-4": [
        _tf(
            "Xét hệ cô lập gồm hai xe lăn $A$ ($m_1 = 2\\text{ kg}$) chạy với vận tốc $v_1 = 3\\text{ m/s}$ đến va chạm mềm vào xe $B$ ($m_2 = 1\\text{ kg}$) đang đứng yên.",
            [
                "Động lượng ban đầu của hệ bằng $6\\text{ kg}\\cdot\\text{m/s}$.",
                "Động lượng của hệ được bảo toàn trong suốt quá trình va chạm.",
                "Sau va chạm, hai xe dính vào nhau và chuyển động với tốc độ $2\\text{ m/s}$.",
                "Động năng toàn phần của hệ sau va chạm bằng động năng ban đầu trước va chạm.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** $p = m_1 v_1 = 2 \\cdot 3 = 6\\text{ kg}\\cdot\\text{m/s}$.\n"
            "- **b) Đúng:** Hệ kín nên tổng động lượng bảo toàn.\n"
            "- **c) Đúng:** $v = \\frac{6}{2 + 1} = 2\\text{ m/s}$.\n"
            "- **d) Sai:** Va chạm mềm làm tiêu hao một phần cơ năng ($W_{\\text{đ1}} = 9\\text{ J} > W_{\\text{đ2}} = 6\\text{ J}$).",
        ),
        _sa(
            "Một lực $F = 12\\text{ N}$ tác dụng không đổi lên vật trong khoảng thời gian $\\Delta t = 0{,}5\\text{ s}$. Độ biến thiên động lượng của vật bằng bao nhiêu $\\text{kg}\\cdot\\text{m/s}$?",
            ["6", "6.0", "6,0"],
            6.0,
            "$\\Delta p = F\\Delta t = 12 \\cdot 0{,}5 = 6\\text{ kg}\\cdot\\text{m/s}$.",
            unit="kg·m/s",
        ),
    ],
    "phys-10-ctst-3": [
        _tf(
            "Một lò xo có chiều dài tự nhiên $l_0 = 20\\text{ cm}$, độ cứng $k = 50\\text{ N/m}$ được treo thẳng đứng và gắn vật nặng $m = 0{,}2\\text{ kg}$ ($g = 10\\text{ m/s}^2$).",
            [
                "Khi vật cân bằng, lực đàn hồi có độ lớn $2\\text{ N}$.",
                "Độ dãn của lò xo ở vị trí cân bằng là $4\\text{ cm}$.",
                "Chiều dài của lò xo khi vật cân bằng là $24\\text{ cm}$.",
                "Độ cứng $k$ của lò xo tỉ lệ thuận với lực kéo tác dụng vào nó.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** $F_{\\text{đh}} = P = mg = 0{,}2 \\cdot 10 = 2\\text{ N}$.\n"
            "- **b) Đúng:** $\\Delta l = \\frac{F_{\\text{đh}}}{k} = \\frac{2}{50} = 0{,}04\\text{ m} = 4\\text{ cm}$.\n"
            "- **c) Đúng:** $l = l_0 + \\Delta l = 20 + 4 = 24\\text{ cm}$.\n"
            "- **d) Sai:** Độ cứng $k$ chỉ phụ thuộc vào bản chất và kích thước lò xo, không phụ thuộc ngoại lực.",
        ),
        _sa(
            "Tính áp suất thủy tĩnh do cột nước cao $h = 3{,}5\\text{ m}$ gây ra tại đáy bể (khối lượng riêng $\\rho = 1000\\text{ kg/m}^3$, $g = 10\\text{ m/s}^2$) theo đơn vị $\\text{kPa}$.",
            ["35", "35.0", "35,0"],
            35.0,
            "$p = \\rho gh = 1000 \\cdot 10 \\cdot 3{,}5 = 35\\,000\\text{ Pa} = 35\\text{ kPa}$.",
            unit="kPa",
        ),
    ],
    # --- Vật lí 11 (23 bài) ---
    "phys-11-kntt-bai-01": [
        _tf(
            "Một vật dao động điều hòa theo phương trình $x = 5\\cos(4\\pi t + \\frac{\\pi}{6})\\;(\\text{cm})$.",
            [
                "Biên độ dao động của vật là $5\\text{ cm}$.",
                "Pha ban đầu của dao động là $\\frac{\\pi}{6}\\text{ rad}$.",
                "Chiều dài quỹ đạo chuyển động của vật là $10\\text{ cm}$.",
                "Ở thời điểm $t = 0$, vật đang đi qua vị trí cân bằng.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** $A = 5\\text{ cm}$.\n"
            "- **b) Đúng:** $\\varphi_0 = \\frac{\\pi}{6}\\text{ rad}$.\n"
            "- **c) Đúng:** $L = 2A = 10\\text{ cm}$.\n"
            "- **d) Sai:** Tại $t = 0$, $x = 5\\cos(\\frac{\\pi}{6}) = 2{,}5\\sqrt{3}\\text{ cm} \\neq 0$.",
        ),
        _sa(
            "Một chất điểm dao động điều hòa với phương trình $x = 8\\cos(2\\pi t - \\frac{\\pi}{3})\\;(\\text{cm})$. Tại $t = 0$, li độ của chất điểm bằng bao nhiêu $\\text{cm}$?",
            ["4", "4.0", "4,0"],
            4.0,
            "Tại $t = 0$: $x = 8\\cos(-\\frac{\\pi}{3}) = 8 \\cdot 0{,}5 = 4\\text{ cm}$.",
            unit="cm",
        ),
    ],
    "phys-11-kntt-bai-02": [
        _tf(
            "Hai dao động điều hòa cùng tần số có phương trình $x_1 = 4\\cos(10\\pi t + \\frac{\\pi}{3})\\;(\\text{cm})$ và $x_2 = 4\\cos(10\\pi t - \\frac{\\pi}{6})\\;(\\text{cm})$.",
            [
                "Chu kì của mỗi dao động là $0{,}2\\text{ s}$.",
                "Tần số của mỗi dao động là $5\\text{ Hz}$.",
                "Hai dao động này vuông pha nhau.",
                "Dao động $x_2$ sớm pha hơn dao động $x_1$ một góc $\\frac{\\pi}{2}$.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** $T = \\frac{2\\pi}{10\\pi} = 0{,}2\\text{ s}$.\n"
            "- **b) Đúng:** $f = \\frac{1}{T} = 5\\text{ Hz}$.\n"
            "- **c) Đúng:** $\\Delta\\varphi = \\frac{\\pi}{3} - (-\\frac{\\pi}{6}) = \\frac{\\pi}{2}$.\n"
            "- **d) Sai:** $\\varphi_{01} > \\varphi_{02}$ nên $x_1$ sớm pha hơn $x_2$.",
        ),
        _sa(
            "Một vật dao động điều hòa thực hiện được $30$ dao động toàn phần trong thời gian $15\\text{ s}$. Tần số dao động của vật bằng bao nhiêu $\\text{Hz}$?",
            ["2", "2.0", "2,0"],
            2.0,
            "$f = \\frac{N}{t} = \\frac{30}{15} = 2\\text{ Hz}$.",
            unit="Hz",
        ),
    ],
    "phys-11-kntt-bai-03": [
        _tf(
            "Một vật dao động điều hòa với phương trình $x = 4\\cos(5t)\\;(\\text{cm})$, $t$ tính bằng giây.",
            [
                "Tốc độ cực đại của vật là $20\\text{ cm/s}$.",
                "Gia tốc cực đại của vật có độ lớn $100\\text{ cm/s}^2$.",
                "Vectơ gia tốc luôn hướng về vị trí cân bằng.",
                "Khi vật qua vị trí cân bằng, gia tốc của vật đạt độ lớn cực đại.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** $v_{\\max} = \\omega A = 5 \\cdot 4 = 20\\text{ cm/s}$.\n"
            "- **b) Đúng:** $a_{\\max} = \\omega^2 A = 25 \\cdot 4 = 100\\text{ cm/s}^2$.\n"
            "- **c) Đúng:** $a = -\\omega^2 x$ luôn trái dấu với li độ $x$.\n"
            "- **d) Sai:** Tại vị trí cân bằng $x = 0 \\implies a = 0$.",
        ),
        _sa(
            "Một vật dao động điều hòa có biên độ $A = 5\\text{ cm}$ và tần số góc $\\omega = 4\\text{ rad/s}$. Tại li độ $x = 3\\text{ cm}$, tốc độ của vật bằng bao nhiêu $\\text{cm/s}$?",
            ["16", "16.0", "16,0"],
            16.0,
            "$v = \\omega\\sqrt{A^2 - x^2} = 4\\sqrt{5^2 - 3^2} = 4 \\cdot 4 = 16\\text{ cm/s}$.",
            unit="cm/s",
        ),
    ],
    "phys-11-kntt-bai-05": [
        _tf(
            "Một con lắc lò xo có độ cứng $k = 100\\text{ N/m}$, vật nặng $m = 0{,}25\\text{ kg}$ dao động điều hòa với biên độ $A = 4\\text{ cm}$.",
            [
                "Tần số góc của con lắc là $20\\text{ rad/s}$.",
                "Cơ năng dao động của con lắc bằng $0{,}08\\text{ J}$.",
                "Tại li độ $x = 2\\text{ cm}$, thế năng bằng $\\frac{1}{4}$ cơ năng.",
                "Chu kì biến thiên của động năng bằng chu kì dao động $T$.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** $\\omega = \\sqrt{\\frac{100}{0{,}25}} = 20\\text{ rad/s}$.\n"
            "- **b) Đúng:** $W = \\frac{1}{2}kA^2 = 0{,}5 \\cdot 100 \\cdot (0{,}04)^2 = 0{,}08\\text{ J}$.\n"
            "- **c) Đúng:** $\\frac{W_t}{W} = \\left(\\frac{x}{A}\\right)^2 = \\frac{1}{4}$.\n"
            "- **d) Sai:** Động năng và thế năng biến thiên tuần hoàn với chu kì $T' = \\frac{T}{2}$.",
        ),
        _sa(
            "Một con lắc lò xo dao động điều hòa với cơ năng $W = 0{,}5\\text{ J}$. Khi thế năng của con lắc bằng $0{,}15\\text{ J}$ thì động năng bằng bao nhiêu Joule?",
            ["0,35", "0.35"],
            0.35,
            "$W_{\\text{đ}} = W - W_t = 0{,}5 - 0{,}15 = 0{,}35\\text{ J}$.",
            unit="J",
        ),
    ],
    "phys-11-kntt-bai-06": [
        _tf(
            "Một con lắc lò xo gồm vật $m = 0{,}4\\text{ kg}$ và lò xo $k = 40\\text{ N/m}$ chịu tác dụng ngoại lực tuần hoàn $F = F_0\\cos(\\Omega t)$.",
            [
                "Tần số góc riêng của hệ là $\\omega_0 = 10\\text{ rad/s}$.",
                "Khi không có ngoại lực, ma sát môi trường làm dao động của con lắc tắt dần.",
                "Hiện tượng cộng hưởng xảy ra mạnh nhất khi $\\Omega = 10\\text{ rad/s}$.",
                "Trong dao động cưỡng bức ổn định, tần số của vật luôn bằng tần số riêng $\\omega_0$ dù $\\Omega \\neq \\omega_0$.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** $\\omega_0 = \\sqrt{\\frac{k}{m}} = \\sqrt{\\frac{40}{0{,}4}} = 10\\text{ rad/s}$.\n"
            "- **b) Đúng:** Ma sát tiêu hao cơ năng làm biên độ giảm dần.\n"
            "- **c) Đúng:** Cộng hưởng khi $\\Omega = \\omega_0 = 10\\text{ rad/s}$.\n"
            "- **d) Sai:** Dao động cưỡng bức có tần số luôn bằng tần số $\\Omega$ của ngoại lực.",
        ),
        _sa(
            "Một con lắc có tần số riêng $f_0 = 2{,}5\\text{ Hz}$ chịu tác dụng ngoại lực $F = F_0\\cos(2\\pi f t)$. Để xảy ra cộng hưởng thì tần số $f$ của ngoại lực bằng bao nhiêu $\\text{Hz}$?",
            ["2,5", "2.5"],
            2.5,
            "Điều kiện cộng hưởng cơ là $f = f_0 = 2{,}5\\text{ Hz}$.",
            unit="Hz",
        ),
    ],
    "phys-11-kntt-bai-08": [
        _tf(
            "Một sóng cơ hình sin lan truyền trên mặt nước với tần số $f = 20\\text{ Hz}$ và bước sóng $\\lambda = 0{,}5\\text{ m}$.",
            [
                "Chu kì sóng là $T = 0{,}05\\text{ s}$.",
                "Tốc độ truyền sóng trên mặt nước bằng $10\\text{ m/s}$.",
                "Hai điểm cách nhau $0{,}5\\text{ m}$ trên cùng phương truyền sóng luôn dao động cùng pha.",
                "Trong quá trình truyền sóng, các phần tử nước bị cuốn trôi đi theo phương truyền sóng.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** $T = \\frac{1}{20} = 0{,}05\\text{ s}$.\n"
            "- **b) Đúng:** $v = \\lambda f = 0{,}5 \\cdot 20 = 10\\text{ m/s}$.\n"
            "- **c) Đúng:** Khoảng cách $d = \\lambda$ nên $\\Delta\\varphi = 2\\pi$.\n"
            "- **d) Sai:** Sóng cơ chỉ truyền pha và năng lượng; các phần tử môi trường dao động quanh vị trí cân bằng.",
        ),
        _sa(
            "Một sóng cơ truyền với tốc độ $v = 12\\text{ m/s}$ và tần số $f = 15\\text{ Hz}$. Bước sóng của sóng bằng bao nhiêu mét?",
            ["0,8", "0.8"],
            0.8,
            "$\\lambda = \\frac{v}{f} = \\frac{12}{15} = 0{,}8\\text{ m}$.",
            unit="m",
        ),
    ],
    "phys-11-kntt-bai-09": [
        _tf(
            "So sánh đặc điểm của sóng ngang và sóng dọc:",
            [
                "Sóng ngang có phương dao động của phần tử vuông góc với phương truyền sóng.",
                "Sóng dọc có phương dao động của phần tử trùng với phương truyền sóng.",
                "Sóng âm truyền trong không khí là sóng dọc.",
                "Sóng ngang truyền được trong cả chất rắn, chất lỏng và chất khí.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** Định nghĩa sóng ngang.\n"
            "- **b) Đúng:** Định nghĩa sóng dọc.\n"
            "- **c) Đúng:** Trong chất khí chỉ truyền được sóng dọc.\n"
            "- **d) Sai:** Sóng ngang chỉ truyền được trong chất rắn và trên bề mặt chất lỏng.",
        ),
        _sa(
            "Một nguồn sóng có công suất phát $P = 20\\text{ W}$ truyền đều theo mọi phương qua một mặt cầu có diện tích $S = 2{,}5\\text{ m}^2$. Cường độ âm $I$ tại mặt cầu đó bằng bao nhiêu $\\text{W/m}^2$?",
            ["8", "8.0", "8,0"],
            8.0,
            "$I = \\frac{P}{S} = \\frac{20}{2{,}5} = 8\\text{ W/m}^2$.",
            unit="W/m²",
        ),
    ],
    "phys-11-kntt-bai-10": [
        _tf(
            "Trong bài thực hành đo tần số của sóng âm bằng dao động kí điện tử (Oscilloscope):",
            [
                "Micro chuyển đổi dao động âm thành tín hiệu điện áp biến thiên theo thời gian.",
                "Nếu $1$ chu kì sóng âm trên màn hình chiếm $4$ ô ngang và thang thời gian đặt ở $0{,}5\\text{ ms/ô}$ thì chu kì $T = 2\\text{ ms}$.",
                "Với chu kì $T = 2\\text{ ms}$, tần số sóng âm đo được bằng $500\\text{ Hz}$.",
                "Khi tăng khoảng cách từ âm thoa đến micro thì tần số sóng âm đo được giảm đi một nửa.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** Nguyên lí của đầu thu micro.\n"
            "- **b) Đúng:** $T = 4 \\times 0{,}5 = 2\\text{ ms} = 2\\times 10^{-3}\\text{ s}$.\n"
            "- **c) Đúng:** $f = \\frac{1}{2\\times 10^{-3}} = 500\\text{ Hz}$.\n"
            "- **d) Sai:** Khoảng cách chỉ làm giảm biên độ âm, không làm thay đổi tần số.",
        ),
        _sa(
            "Trên màn hình dao động kí với thang đo $0{,}5\\text{ ms/ô}$, khoảng cách giữa $5$ đỉnh sóng liên tiếp đo được là $10$ ô ngang. Tần số của sóng âm bằng bao nhiêu $\\text{Hz}$?",
            ["800", "800.0", "800,0"],
            800.0,
            "$5$ đỉnh sóng liên tiếp ứng với $4$ chu kì: $4T = 10 \\times 0{,}5 = 5\\text{ ms} \\implies T = 1{,}25\\text{ ms} \\implies f = \\frac{1}{0{,}00125} = 800\\text{ Hz}$.",
            unit="Hz",
        ),
    ],
    "phys-11-kntt-bai-11": [
        _tf(
            "Xét sóng điện từ lan truyền trong chân không với tốc độ $c = 3 \\times 10^8\\text{ m/s}$:",
            [
                "Sóng điện từ là sóng ngang có $\\vec{E} \\perp \\vec{B}$ và cả hai cùng vuông góc với phương truyền sóng.",
                "Tại mỗi điểm trong không gian, cường độ điện trường $\\vec{E}$ và cảm ứng từ $\\vec{B}$ dao động cùng pha.",
                "Sóng điện từ truyền được trong chân không.",
                "Tia X có bước sóng lớn hơn sóng vô tuyến.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** Tính chất sóng ngang của sóng điện từ.\n"
            "- **b) Đúng:** $\\vec{E}$ và $\\vec{B}$ luôn đồng pha.\n"
            "- **c) Đúng:** Khác với sóng cơ, sóng điện từ truyền được trong chân không.\n"
            "- **d) Sai:** Tia X có tần số rất lớn và bước sóng nhỏ hơn nhiều so với sóng vô tuyến.",
        ),
        _sa(
            "Một đài phát thanh phát sóng vô tuyến có tần số $f = 100\\text{ MHz}$ ($10^8\\text{ Hz}$) trong chân không ($c = 3\\times 10^8\\text{ m/s}$). Bước sóng của sóng này bằng bao nhiêu mét?",
            ["3", "3.0", "3,0"],
            3.0,
            "$\\lambda = \\frac{c}{f} = \\frac{3 \\times 10^8}{10^8} = 3\\text{ m}$.",
            unit="m",
        ),
    ],
    "phys-11-kntt-bai-12": [
        _tf(
            "Trong thí nghiệm Y-âng về giao thoa ánh sáng đơn sắc có bước sóng $\\lambda = 500\\text{ nm}$, hai khe cách nhau $a = 1\\text{ mm}$ và màn cách hai khe $D = 2\\text{ m}$.",
            [
                "Khoảng vân giao thoa trên màn là $i = 1{,}0\\text{ mm}$.",
                "Tại vân trung tâm có bậc giao thoa $k = 0$ luôn là vân sáng.",
                "Vân sáng bậc $3$ cách vân trung tâm $3{,}0\\text{ mm}$.",
                "Vân tối thứ nhất nằm cách vân trung tâm $1{,}0\\text{ mm}$.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** $i = \\frac{\\lambda D}{a} = \\frac{0{,}5 \\times 2}{1} = 1{,}0\\text{ mm}$.\n"
            "- **b) Đúng:** Tại $x = 0$, hiệu đường đi $\\Delta d = 0$ nên luôn là vân sáng trung tâm.\n"
            "- **c) Đúng:** $x_{s3} = 3i = 3{,}0\\text{ mm}$.\n"
            "- **d) Sai:** Vân tối thứ nhất nằm tại $x_{t1} = 0{,}5i = 0{,}5\\text{ mm}$.",
        ),
        _sa(
            "Trong thí nghiệm Y-âng có $a = 1{,}5\\text{ mm}$, $D = 3{,}0\\text{ m}$, ánh sáng có $\\lambda = 600\\text{ nm}$. Khoảng vân giao thoa $i$ bằng bao nhiêu $\\text{mm}$?",
            ["1,2", "1.2"],
            1.2,
            "$i = \\frac{\\lambda D}{a} = \\frac{0{,}60 \\times 3{,}0}{1{,}5} = 1{,}2\\text{ mm}$.",
            unit="mm",
        ),
    ],
    "phys-11-kntt-bai-13": [
        _tf(
            "Trên một sợi dây đàn hồi dài $L = 1{,}5\\text{ m}$ cố định ở hai đầu có sóng dừng với $3$ bụng sóng.",
            [
                "Số nút sóng trên dây (kể cả hai đầu cố định) là $4$ nút.",
                "Bước sóng truyền trên dây là $\\lambda = 1{,}0\\text{ m}$.",
                "Khoảng cách giữa hai nút sóng liên tiếp bằng $0{,}5\\text{ m}$.",
                "Tất cả các điểm trên một bó sóng đều dao động ngược pha với nhau.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** Hai đầu cố định có số nút $= k + 1 = 4$.\n"
            "- **b) Đúng:** $L = k\\frac{\\lambda}{2} \\implies \\lambda = \\frac{2L}{k} = \\frac{3}{3} = 1{,}0\\text{ m}$.\n"
            "- **c) Đúng:** Khoảng cách 2 nút liên tiếp là $\\frac{\\lambda}{2} = 0{,}5\\text{ m}$.\n"
            "- **d) Sai:** Các điểm thuộc cùng một bó sóng dao động cùng pha nhau.",
        ),
        _sa(
            "Sóng dừng trên dây dài $L = 0{,}8\\text{ m}$ có hai đầu cố định với tốc độ truyền sóng $v = 20\\text{ m/s}$ và $2$ bụng sóng. Tần số sóng bằng bao nhiêu $\\text{Hz}$?",
            ["25", "25.0", "25,0"],
            25.0,
            "$L = 2\\frac{\\lambda}{2} = \\lambda = 0{,}8\\text{ m} \\implies f = \\frac{v}{\\lambda} = \\frac{20}{0{,}8} = 25\\text{ Hz}$.",
            unit="Hz",
        ),
    ],
    "phys-11-kntt-bai-15": [
        _tf(
            "Trong thí nghiệm đo tốc độ truyền âm bằng ống cộng hưởng dùng âm thoa tần số $f = 680\\text{ Hz}$:",
            [
                "Tại các vị trí cộng hưởng, đầu hở của ống là bụng sóng và bề mặt pít-tông là nút sóng.",
                "Khoảng cách giữa hai vị trí cộng hưởng liên tiếp $l_2 - l_1$ bằng $\\frac{\\lambda}{2}$.",
                "Nếu đo được $l_2 - l_1 = 0{,}25\\text{ m}$ thì tốc độ truyền âm $v = 340\\text{ m/s}$.",
                "Để tìm được vị trí cộng hưởng đầu tiên, chiều dài cột khí tối thiểu phải bằng một bước sóng $\\lambda$.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** Điều kiện sóng dừng trong ống một đầu kín, một đầu hở.\n"
            "- **b) Đúng:** Hai bụng (hoặc hai nút) liên tiếp cách nhau $\\frac{\\lambda}{2}$.\n"
            "- **c) Đúng:** $\\lambda = 2(l_2 - l_1) = 0{,}5\\text{ m} \\implies v = \\lambda f = 0{,}5 \\times 680 = 340\\text{ m/s}$.\n"
            "- **d) Sai:** Cộng hưởng đầu tiên xảy ra tại $l_1 \\approx \\frac{\\lambda}{4}$.",
        ),
        _sa(
            "Dùng âm thoa $f = 500\\text{ Hz}$ đo được hai vị trí cộng hưởng liên tiếp trong ống cột khí tại $l_1 = 165\\text{ mm}$ và $l_2 = 505\\text{ mm}$. Tốc độ truyền âm tính được bằng bao nhiêu $\\text{m/s}$?",
            ["340", "340.0", "340,0"],
            340.0,
            "$\\lambda = 2(l_2 - l_1) = 2(0{,}505 - 0{,}165) = 0{,}68\\text{ m} \\implies v = \\lambda f = 0{,}68 \\times 500 = 340\\text{ m/s}$.",
            unit="m/s",
        ),
    ],
    "phys-11-kntt-bai-16": [
        _tf(
            "Hai điện tích điểm $q_1 = +2\\;\\mu\\text{C}$ và $q_2 = -8\\;\\mu\\text{C}$ đặt cách nhau $r = 40\\text{ cm}$ trong chân không ($k = 9\\times 10^9\\text{ N}\\cdot\\text{m}^2/\\text{C}^2$).",
            [
                "Hai điện tích này hút nhau với lực có phương trùng với đường thẳng nối hai điện tích.",
                "Độ lớn lực hút giữa chúng là $0{,}9\\text{ N}$.",
                "Nếu đưa hai điện tích vào dầu hỏa có hằng số điện môi $\\varepsilon = 2$ (giữ nguyên $r$) thì lực giảm đi $2$ lần.",
                "Nếu tăng khoảng cách $r$ lên $2$ lần thì lực tương tác giảm đi $2$ lần.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** Trái dấu hút nhau dọc theo đường nối.\n"
            "- **b) Đúng:** $F = \\frac{9\\times 10^9 \\times 2\\times 10^{-6} \\times 8\\times 10^{-6}}{(0{,}4)^2} = \\frac{0{,}144}{0{,}16} = 0{,}9\\text{ N}$.\n"
            "- **c) Đúng:** $F$ tỉ lệ nghịch với $\\varepsilon$.\n"
            "- **d) Sai:** $F$ tỉ lệ nghịch với $r^2$, nên $r$ tăng $2$ lần thì $F$ giảm $4$ lần.",
        ),
        _sa(
            "Hai điện tích điểm bằng nhau $q_1 = q_2 = 3\\;\\mu\\text{C}$ đặt cách nhau $r = 30\\text{ cm}$ trong chân không ($k = 9\\times 10^9$). Độ lớn lực đẩy Coulomb giữa chúng bằng bao nhiêu Newton?",
            ["0,9", "0.9"],
            0.9,
            "$F = \\frac{9\\times 10^9 \\times (3\\times 10^{-6})^2}{(0{,}3)^2} = \\frac{0{,}081}{0{,}09} = 0{,}9\\text{ N}$.",
            unit="N",
        ),
    ],
    "phys-11-kntt-bai-17": [
        _tf(
            "Một điện tích điểm $Q = +5\\times 10^{-8}\\text{ C}$ đặt trong chân không ($k = 9\\times 10^9$). Xét điểm $M$ cách $Q$ một khoảng $r = 30\\text{ cm}$.",
            [
                "Vectơ cường độ điện trường tại $M$ hướng ra xa điện tích $Q$.",
                "Cường độ điện trường tại $M$ có độ lớn $E = 5000\\text{ V/m}$.",
                "Đặt một điện tích thử $q = -2\\times 10^{-7}\\text{ C}$ tại $M$ thì lực điện tác dụng lên $q$ ngược hướng với $\\vec{E}$.",
                "Cường độ điện trường tại $M$ tỉ lệ thuận với độ lớn của điện tích thử $q$ đặt vào $M$.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** $Q > 0$ nên đường sức đi ra xa $Q$.\n"
            "- **b) Đúng:** $E = \\frac{9\\times 10^9 \\times 5\\times 10^{-8}}{(0{,}3)^2} = 5000\\text{ V/m}$.\n"
            "- **c) Đúng:** $\\vec{F} = q\\vec{E}$, với $q < 0$ thì $\\vec{F}$ ngược chiều $\\vec{E}$.\n"
            "- **d) Sai:** $\\vec{E}$ là đặc trưng của điện trường, không phụ thuộc điện tích thử $q$.",
        ),
        _sa(
            "Tại một điểm có cường độ điện trường $E = 4000\\text{ V/m}$, lực điện tác dụng lên điện tích $q = 5\\times 10^{-6}\\text{ C}$ có độ lớn bằng bao nhiêu $\\text{mN}$?",
            ["20", "20.0", "20,0"],
            20.0,
            "$F = |q|E = 5\\times 10^{-6} \\times 4000 = 0{,}02\\text{ N} = 20\\text{ mN}$.",
            unit="mN",
        ),
    ],
    "phys-11-kntt-bai-18": [
        _tf(
            "Giữa hai bản kim loại phẳng song song tích điện trái dấu đặt cách nhau $d = 5\\text{ cm}$ có hiệu điện thế $U = 200\\text{ V}$.",
            [
                "Các đường sức điện trường giữa hai bản là những đường thẳng song song và cách đều nhau.",
                "Cường độ điện trường đều giữa hai bản có độ lớn $E = 4000\\text{ V/m}$.",
                "Một electron ($e = -1{,}6\\times 10^{-19}\\text{ C}$) đặt trong khoảng hai bản chịu lực điện hướng về bản dương.",
                "Cường độ điện trường ở sát bản dương lớn hơn ở chính giữa hai bản.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** Định nghĩa điện trường đều.\n"
            "- **b) Đúng:** $E = \\frac{U}{d} = \\frac{200}{0{,}05} = 4000\\text{ V/m}$.\n"
            "- **c) Đúng:** Electron mang điện âm nên bị hút về bản dương.\n"
            "- **d) Sai:** Trong điện trường đều, $\\vec{E}$ như nhau tại mọi điểm.",
        ),
        _sa(
            "Một hạt bụi mang điện tích $q = 2\\;\\mu\\text{C}$ di chuyển dọc theo một đường sức trong điện trường đều $E = 3000\\text{ V/m}$ được quãng đường $d = 0{,}1\\text{ m}$. Công của lực điện bằng bao nhiêu $\\text{mJ}$?",
            ["0,6", "0.6"],
            0.6,
            "$A = qEd = 2\\times 10^{-6} \\times 3000 \\times 0{,}1 = 6\\times 10^{-4}\\text{ J} = 0{,}6\\text{ mJ}$.",
            unit="mJ",
        ),
    ],
    "phys-11-kntt-bai-19": [
        _tf(
            "Xét công của lực điện và thế năng điện trong điện trường tĩnh:",
            [
                "Công của lực điện khi điện tích $q$ di chuyển từ $M$ đến $N$ là $A_{MN} = qEd$ (với $d$ là hình chiếu lên phương đường sức).",
                "Công của lực điện không phụ thuộc hình dạng đường đi mà chỉ phụ thuộc vị trí điểm đầu và điểm cuối.",
                "Trường tĩnh điện là một trường thế.",
                "Khi điện tích di chuyển theo một đường cong kín trong điện trường tĩnh thì công của lực điện luôn dương.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** Công thức tính công lực điện trong điện trường đều.\n"
            "- **b) Đúng:** Tính chất trường thế.\n"
            "- **c) Đúng:** Trường tĩnh điện là trường thế.\n"
            "- **d) Sai:** Công theo đường cong kín bằng $0$ ($W_{M} - W_{M} = 0$).",
        ),
        _sa(
            "Một điện tích $q = 4\\;\\mu\\text{C}$ di chuyển trong điện trường từ điểm $M$ có thế năng $W_M = 8\\text{ mJ}$ đến điểm $N$ có thế năng $W_N = 2\\text{ mJ}$. Công của lực điện thực hiện bằng bao nhiêu $\\text{mJ}$?",
            ["6", "6.0", "6,0"],
            6.0,
            "$A_{MN} = W_M - W_N = 8 - 2 = 6\\text{ mJ}$.",
            unit="mJ",
        ),
    ],
    "phys-11-kntt-bai-20": [
        _tf(
            "Hai điểm $M, N$ nằm trong một điện trường có điện thế lần lượt là $V_M = 120\\text{ V}$ và $V_N = 40\\text{ V}$.",
            [
                "Hiệu điện thế $U_{MN}$ bằng $80\\text{ V}$.",
                "Công của lực điện khi di chuyển điện tích $q = +2\\;\\mu\\text{C}$ từ $M$ đến $N$ là $0{,}16\\text{ mJ}$.",
                "Đơn vị đo của điện thế và hiệu điện thế đều là Volt ($\\text{V}$).",
                "Nếu di chuyển một điện tích dương dọc theo chiều đường sức điện thì điện thế tại vị trí của điện tích tăng dần.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** $U_{MN} = V_M - V_N = 120 - 40 = 80\\text{ V}$.\n"
            "- **b) Đúng:** $A_{MN} = qU_{MN} = 2\\times 10^{-6} \\times 80 = 1{,}6\\times 10^{-4}\\text{ J} = 0{,}16\\text{ mJ}$.\n"
            "- **c) Đúng:** Đơn vị SI là Volt.\n"
            "- **d) Sai:** Điện thế giảm dọc theo chiều đường sức điện.",
        ),
        _sa(
            "Khi di chuyển một điện tích $q = 5\\;\\mu\\text{C}$ từ điểm $A$ đến điểm $B$, lực điện thực hiện một công $A_{AB} = 1{,}5\\text{ mJ}$. Hiệu điện thế $U_{AB}$ bằng bao nhiêu Volt?",
            ["300", "300.0", "300,0"],
            300.0,
            "$U_{AB} = \\frac{A_{AB}}{q} = \\frac{1{,}5\\times 10^{-3}}{5\\times 10^{-6}} = 300\\text{ V}$.",
            unit="V",
        ),
    ],
    "phys-11-kntt-bai-21": [
        _tf(
            "Một tụ điện phẳng có điện dung $C = 10\\;\\mu\\text{F}$ được tích điện dưới hiệu điện thế $U = 100\\text{ V}$.",
            [
                "Điện tích tích trữ trên bản tụ là $Q = 1\\text{ mC}$.",
                "Năng lượng điện trường tích trữ trong tụ điện là $W = 0{,}05\\text{ J}$.",
                "Nếu ghép song song tụ này với một tụ $C_2 = 10\\;\\mu\\text{F}$ thì điện dung tương đương của bộ tụ bằng $20\\;\\mu\\text{F}$.",
                "Nếu tăng hiệu điện thế đặt vào tụ lên gấp đôi thì điện dung $C$ của tụ điện cũng tăng gấp đôi.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** $Q = CU = 10\\times 10^{-6} \\times 100 = 10^{-3}\\text{ C} = 1\\text{ mC}$.\n"
            "- **b) Đúng:** $W = \\frac{1}{2}CU^2 = 0{,}5 \\times 10^{-5} \\times 10^4 = 0{,}05\\text{ J}$.\n"
            "- **c) Đúng:** Ghép song song $C_b = C_1 + C_2 = 20\\;\\mu\\text{F}$.\n"
            "- **d) Sai:** Điện dung $C$ là hằng số của tụ điện, không phụ thuộc $U$.",
        ),
        _sa(
            "Hai tụ điện $C_1 = 6\\;\\mu\\text{F}$ và $C_2 = 3\\;\\mu\\text{F}$ được ghép **nối tiếp** với nhau. Điện dung tương đương của bộ tụ bằng bao nhiêu $\\mu\\text{F}$?",
            ["2", "2.0", "2,0"],
            2.0,
            "$C_b = \\frac{C_1 C_2}{C_1 + C_2} = \\frac{6 \\cdot 3}{6 + 3} = 2\\;\\mu\\text{F}$.",
            unit="μF",
        ),
    ],
    "phys-11-kntt-bai-22": [
        _tf(
            "Một dòng điện không đổi cường độ $I = 3{,}2\\text{ A}$ chạy qua một dây dẫn kim loại trong thời gian $50\\text{ s}$ (biết $|e| = 1{,}6\\times 10^{-19}\\text{ C}$).",
            [
                "Điện lượng dịch chuyển qua tiết diện thẳng của dây dẫn là $160\\text{ C}$.",
                "Số electron dịch chuyển qua tiết diện thẳng trong $50\\text{ s}$ là $10^{21}$ hạt.",
                "Trong kim loại, hạt tải điện tự do là các electron dẫn.",
                "Chiều quy ước của dòng điện là chiều chuyển động của các electron tự do trong kim loại.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** $q = It = 3{,}2 \\times 50 = 160\\text{ C}$.\n"
            "- **b) Đúng:** $N = \\frac{q}{|e|} = \\frac{160}{1{,}6\\times 10^{-19}} = 10^{21}$.\n"
            "- **c) Đúng:** Hạt tải điện trong kim loại là electron tự do.\n"
            "- **d) Sai:** Chiều quy ước từ cực dương sang cực âm, ngược chiều chuyển động của electron.",
        ),
        _sa(
            "Trong thời gian $t = 20\\text{ s}$, có một điện lượng $q = 50\\text{ C}$ chuyển qua tiết diện thẳng của một dây dẫn. Cường độ dòng điện không đổi chạy qua dây dẫn bằng bao nhiêu Ampe?",
            ["2,5", "2.5"],
            2.5,
            "$I = \\frac{q}{t} = \\frac{50}{20} = 2{,}5\\text{ A}$.",
            unit="A",
        ),
    ],
    "phys-11-kntt-bai-23": [
        _tf(
            "Xét đặc tuyến Vôn – Ampe $I(U)$ và định luật Ôm đối với đoạn mạch chỉ có điện trở thuần $R = 12\\;\\Omega$:",
            [
                "Khi đặt hiệu điện thế $U = 6\\text{ V}$ vào hai đầu điện trở, cường độ dòng điện là $0{,}5\\text{ A}$.",
                "Đường đặc trưng $I(U)$ của điện trở kim loại ở nhiệt độ không đổi là đoạn thẳng đi qua gốc tọa độ.",
                "Nhiệt điện trở NTC có điện trở giảm khi nhiệt độ tăng.",
                "Dây tóc bóng đèn sợi đốt luôn tuân theo đường đặc tuyến tuyến tính $I(U)$ ở mọi mức điện áp.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** $I = \\frac{U}{R} = \\frac{6}{12} = 0{,}5\\text{ A}$.\n"
            "- **b) Đúng:** $I$ tỉ lệ thuận với $U$.\n"
            "- **c) Đúng:** NTC là nhiệt điện trở hệ số âm.\n"
            "- **d) Sai:** Dây tóc nóng sáng làm điện trở tăng mạnh, đường $I(U)$ bị cong phi tuyến.",
        ),
        _sa(
            "Đặt hiệu điện thế $U = 18\\text{ V}$ vào hai đầu một điện trở thì cường độ dòng điện qua nó là $I = 1{,}5\\text{ A}$. Giá trị của điện trở bằng bao nhiêu $\\Omega$?",
            ["12", "12.0", "12,0"],
            12.0,
            "$R = \\frac{U}{I} = \\frac{18}{1{,}5} = 12\\;\\Omega$.",
            unit="Ω",
        ),
    ],
    "phys-11-kntt-bai-24": [
        _tf(
            "Mắc một điện trở ngoài $R = 5\\;\\Omega$ vào hai cực của nguồn điện có suất điện động $\\mathscr{E} = 9\\text{ V}$ và điện trở trong $r = 1\\;\\Omega$.",
            [
                "Cường độ dòng điện chạy trong mạch kín là $I = 1{,}5\\text{ A}$.",
                "Hiệu điện thế hai cực của nguồn điện khi đó bằng $7{,}5\\text{ V}$.",
                "Độ giảm thế bên trong nguồn điện bằng $1{,}5\\text{ V}$.",
                "Nếu làm đoản mạch (nối trực tiếp hai cực với nhau, $R \\approx 0$) thì dòng điện qua nguồn bằng $1{,}5\\text{ A}$.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** $I = \\frac{\\mathscr{E}}{R + r} = \\frac{9}{5 + 1} = 1{,}5\\text{ A}$.\n"
            "- **b) Đúng:** $U_n = IR = 1{,}5 \\times 5 = 7{,}5\\text{ V}$.\n"
            "- **c) Đúng:** $U_r = Ir = 1{,}5 \\times 1 = 1{,}5\\text{ V}$.\n"
            "- **d) Sai:** Khi đoản mạch $I_{\\text{đm}} = \\frac{\\mathscr{E}}{r} = 9\\text{ A}$.",
        ),
        _sa(
            "Một nguồn điện có suất điện động $\\mathscr{E} = 12\\text{ V}$, điện trở trong $r = 1\\;\\Omega$ mắc với mạch ngoài $R = 3\\;\\Omega$. Hiệu điện thế hai cực của nguồn điện bằng bao nhiêu Volt?",
            ["9", "9.0", "9,0"],
            9.0,
            "$I = \\frac{12}{3 + 1} = 3\\text{ A} \\implies U_n = I\\cdot R = 3 \\cdot 3 = 9\\text{ V}$.",
            unit="V",
        ),
    ],
    "phys-11-kntt-bai-25": [
        _tf(
            "Một ấm điện ghi $(220\\text{ V} - 1100\\text{ W})$ hoạt động bình thường ở hiệu điện thế $220\\text{ V}$ trong thời gian $10\\text{ phút}$.",
            [
                "Cường độ dòng điện định mức qua ấm là $5\\text{ A}$.",
                "Điện trở của dây đun ấm là $44\\;\\Omega$.",
                "Điện năng ấm tiêu thụ trong $10\\text{ phút}$ là $660\\text{ kJ}$.",
                "Nếu hiệu điện thế sử dụng giảm xuống còn $110\\text{ V}$ thì công suất của ấm giảm đi $2$ lần.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** $I = \\frac{P}{U} = \\frac{1100}{220} = 5\\text{ A}$.\n"
            "- **b) Đúng:** $R = \\frac{U}{I} = \\frac{220}{5} = 44\\;\\Omega$.\n"
            "- **c) Đúng:** $A = P t = 1100 \\times 600 = 660\\,000\\text{ J} = 660\\text{ kJ}$.\n"
            "- **d) Sai:** $P = \\frac{U^2}{R}$, khi $U$ giảm $2$ lần thì $P$ giảm $4$ lần.",
        ),
        _sa(
            "Dòng điện $I = 2\\text{ A}$ chạy qua điện trở $R = 15\\;\\Omega$ trong thời gian $t = 10\\text{ s}$. Nhiệt lượng tỏa ra trên điện trở bằng bao nhiêu Joule?",
            ["600", "600.0", "600,0"],
            600.0,
            "Theo định luật Joule – Lenz: $Q = I^2 R t = 2^2 \\times 15 \\times 10 = 600\\text{ J}$.",
            unit="J",
        ),
    ],
    "phys-11-kntt-bai-26": [
        _tf(
            "Trong thí nghiệm đo suất điện động $\\mathscr{E}$ và điện trở trong $r$ của một pin điện hóa bằng phương pháp vẽ đồ thị $U(I)$:",
            [
                "Theo định luật Ôm toàn mạch, $U = \\mathscr{E} - rI$ là hàm bậc nhất giảm theo $I$.",
                "Giao điểm của đường thẳng kéo dài với trục tung ($I = 0$) cho biết giá trị suất điện động $\\mathscr{E}$.",
                "Độ lớn hệ số góc của đường thẳng $U(I)$ chính là điện trở trong $r$ của pin.",
                "Pin cũ bị chai có điện trở trong $r$ nhỏ hơn nhiều so với pin mới.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** Phương trình tuyến tính $U = \\mathscr{E} - rI$.\n"
            "- **b) Đúng:** Khi $I = 0$ (mạch hở) thì $U = \\mathscr{E}$.\n"
            "- **c) Đúng:** Hệ số góc là $-r$.\n"
            "- **d) Sai:** Pin cũ có điện trở trong $r$ tăng lớn, khiến đường $U(I)$ dốc xuống nhanh.",
        ),
        _sa(
            "Từ đồ thị thực nghiệm $U(I)$ của một pin điện hóa, ở trạng thái hở mạch đo được $U = 1{,}5\\text{ V}$, còn khi dòng điện $I = 0{,}5\\text{ A}$ thì hiệu điện thế hai cực pin giảm còn $1{,}1\\text{ V}$. Điện trở trong $r$ của pin bằng bao nhiêu $\\Omega$?",
            ["0,8", "0.8"],
            0.8,
            "$r = \\frac{\\mathscr{E} - U}{I} = \\frac{1{,}5 - 1{,}1}{0{,}5} = 0{,}8\\;\\Omega$.",
            unit="Ω",
        ),
    ],
    # --- Vật lí 12 (6 bài) ---
    "phys-12-kntt-1": [
        _tf(
            "Xét nội năng và Định luật I Nhiệt động lực học $\\Delta U = A + Q$:",
            [
                "Nội năng của một vật là tổng động năng và thế năng của các phân tử cấu tạo nên vật.",
                "Nội năng của một khối khí lí tưởng chỉ phụ thuộc vào nhiệt độ của khí.",
                "Khi truyền nhiệt lượng $200\\text{ J}$ cho khối khí và thực hiện công nén $50\\text{ J}$ lên khí thì $\\Delta U = 250\\text{ J}$.",
                "Độ tăng nhiệt độ $1^\\circ\\text{C}$ tương ứng với độ tăng $274\\text{ K}$.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** Định nghĩa nội năng.\n"
            "- **b) Đúng:** Khí lí tưởng bỏ qua thế năng tương tác phân tử nên $U$ chỉ phụ thuộc $T$.\n"
            "- **c) Đúng:** $Q = +200\\text{ J}, A = +50\\text{ J} \\implies \\Delta U = 250\\text{ J}$.\n"
            "- **d) Sai:** $\\Delta T(\\text{K}) = \\Delta t(^\\circ\\text{C}) = 1\\text{ K}$.",
        ),
        _sa(
            "Cần cung cấp nhiệt lượng bao nhiêu $\\text{kJ}$ để làm nóng chảy hoàn toàn $0{,}5\\text{ kg}$ nước đá ở $0^\\circ\\text{C}$, biết nhiệt nóng chảy riêng của nước đá là $\\lambda = 3{,}34 \\times 10^5\\text{ J/kg}$?",
            ["167", "167.0", "167,0"],
            167.0,
            "$Q = \\lambda m = 3{,}34 \\times 10^5 \\times 0{,}5 = 167\\,000\\text{ J} = 167\\text{ kJ}$.",
            unit="kJ",
        ),
    ],
    "phys-12-kntt-2": [
        _tf(
            "Một lượng khí lí tưởng xác định biến đổi qua các quá trình đẳng nhiệt, đẳng áp và đẳng tích:",
            [
                "Trong quá trình đẳng nhiệt ($T$ không đổi), $p_1 V_1 = p_2 V_2$.",
                "Trong quá trình đẳng áp ($p$ không đổi), thể tích $V$ tỉ lệ thuận với nhiệt độ tuyệt đối $T$.",
                "Phương trình trạng thái khí lí tưởng tổng quát là $\\frac{pV}{T} = \\text{hằng số}$.",
                "Ở $0^\\circ\\text{C}$, nếu áp suất không đổi và nhiệt độ tăng lên $273^\\circ\\text{C}$ thì thể tích khí giảm một nửa.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** Định luật Boyle.\n"
            "- **b) Đúng:** Định luật Charles/Gay-Lussac.\n"
            "- **c) Đúng:** Phương trình trạng thái.\n"
            "- **d) Sai:** $T_1 = 273\\text{ K}$, $T_2 = 546\\text{ K} = 2T_1$, nên thể tích tăng gấp đôi.",
        ),
        _sa(
            "Một lượng khí lí tưởng có thể tích $V_1 = 6\\text{ lít}$ ở áp suất $p_1 = 2\\text{ atm}$. Nén đẳng nhiệt khối khí đó tới áp suất $p_2 = 3\\text{ atm}$ thì thể tích mới bằng bao nhiêu lít?",
            ["4", "4.0", "4,0"],
            4.0,
            "$V_2 = \\frac{p_1 V_1}{p_2} = \\frac{2 \\times 6}{3} = 4\\text{ lít}$.",
            unit="lít",
        ),
    ],
    "phys-12-ctst-2": [
        _tf(
            "Theo mô hình động học phân tử chất khí với áp suất $p = \\frac{1}{3}\\mu m \\overline{v^2}$:",
            [
                "Áp suất chất khí gây ra bởi sự va chạm của các phân tử khí lên thành bình.",
                "Với một loại khí xác định ở cùng nhiệt độ, mật độ phân tử $\\mu$ tăng gấp đôi thì áp suất tăng gấp đôi.",
                "Động năng tịnh tiến trung bình của phân tử khí là $\\overline{E_{\\text{đ}}} = \\frac{3}{2} k_B T$.",
                "Khi tăng nhiệt độ tuyệt đối của khí lí tưởng lên $4$ lần thì tốc độ căn quân phương của phân tử tăng $4$ lần.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** Cơ chế gây áp suất của chất khí.\n"
            "- **b) Đúng:** $p = \\mu k_B T$ tỉ lệ thuận với $\\mu$.\n"
            "- **c) Đúng:** Công thức động năng trung bình với hằng số Boltzmann $k_B$.\n"
            "- **d) Sai:** $v_{\\text{rms}} = \\sqrt{\\overline{v^2}} \\propto \\sqrt{T}$, nên $T$ tăng $4$ lần thì $v_{\\text{rms}}$ tăng $2$ lần.",
        ),
        _sa(
            "Biết hằng số Boltzmann $k_B = 1{,}38\\times 10^{-23}\\text{ J/K}$. Ở nhiệt độ $T = 300\\text{ K}$, động năng tịnh tiến trung bình của một phân tử khí lí tưởng bằng $a \\times 10^{-21}\\text{ J}$. Tìm $a$ (làm tròn đến 2 chữ số thập phân).",
            ["6,21", "6.21"],
            6.21,
            "$\\overline{E_{\\text{đ}}} = \\frac{3}{2} k_B T = 1{,}5 \\times 1{,}38\\times 10^{-23} \\times 300 = 6{,}21\\times 10^{-21}\\text{ J}$.",
            unit="10⁻²¹ J",
        ),
    ],
    "phys-12-kntt-3": [
        _tf(
            "Một khung dây diện tích $S = 0{,}04\\text{ m}^2$ đặt trong từ trường đều $B = 0{,}5\\text{ T}$ sao cho vectơ pháp tuyến $\\vec{n}$ hợp với $\\vec{B}$ góc $\\alpha = 60^\\circ$.",
            [
                "Từ thông qua khung dây lúc đầu bằng $0{,}01\\text{ Wb}$.",
                "Nếu khung dây quay về vị trí $\\vec{n} \\parallel \\vec{B}$ thì từ thông đạt cực đại bằng $0{,}02\\text{ Wb}$.",
                "Trong mạch kín, suất điện động cảm ứng tỉ lệ thuận với tốc độ biến thiên của từ thông.",
                "Máy biến áp hoạt động hiệu quả với dòng điện một chiều không đổi.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** $\\Phi = BS\\cos 60^\\circ = 0{,}5 \\times 0{,}04 \\times 0{,}5 = 0{,}01\\text{ Wb}$.\n"
            "- **b) Đúng:** $\\Phi_{\\max} = BS = 0{,}02\\text{ Wb}$.\n"
            "- **c) Đúng:** Định luật Faraday: $e_c = -\\frac{\\Delta\\Phi}{\\Delta t}$.\n"
            "- **d) Sai:** Dòng điện không đổi không tạo từ thông biến thiên nên máy biến áp chỉ dùng cho dòng xoay chiều.",
        ),
        _sa(
            "Một đoạn dây dẫn thẳng dài $l = 0{,}5\\text{ m}$ mang dòng điện $I = 4\\text{ A}$ đặt vuông góc với đường sức từ trường đều $B = 0{,}3\\text{ T}$. Độ lớn lực từ tác dụng lên đoạn dây bằng bao nhiêu Newton?",
            ["0,6", "0.6"],
            0.6,
            "$F = BIl\\sin 90^\\circ = 0{,}3 \\times 4 \\times 0{,}5 = 0{,}6\\text{ N}$.",
            unit="N",
        ),
    ],
    "phys-12-kntt-4": [
        _tf(
            "Xét cấu tạo hạt nhân nguyên tử và năng lượng liên kết hạt nhân:",
            [
                "Hạt nhân ${}_{Z}^{A}\\text{X}$ gồm $Z$ proton và $(A - Z)$ neutron.",
                "Độ hụt khối $\\Delta m$ bằng tổng khối lượng các nucleon trừ đi khối lượng hạt nhân đó.",
                "Hạt nhân có năng lượng liên kết riêng càng lớn thì càng bền vững.",
                "Phản ứng phân hạch hạt nhân ${}_{92}^{235}\\text{U}$ là phản ứng thu năng lượng.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** Định nghĩa số khối và số hiệu nguyên tử.\n"
            "- **b) Đúng:** $\\Delta m = Zm_p + (A-Z)m_n - m_X$.\n"
            "- **c) Đúng:** Độ bền vững tỉ lệ thuận với năng lượng liên kết riêng.\n"
            "- **d) Sai:** Phân hạch và nhiệt hạch đều là các phản ứng tỏa năng lượng.",
        ),
        _sa(
            "Hạt nhân ${}_{6}^{12}\\text{C}$ có khối lượng $m = 12{,}000\\text{ amu}$; biết $m_p = 1{,}0073\\text{ amu}$, $m_n = 1{,}0087\\text{ amu}$. Tính độ hụt khối $\\Delta m$ của hạt nhân ${}_{6}^{12}\\text{C}$ theo đơn vị $10^{-3}\\text{ amu}$ (làm tròn đến hàng phần mười).",
            ["96", "96.0", "96,0"],
            96.0,
            "$\\Delta m = 6(1{,}0073 + 1{,}0087) - 12 = 6 \\times 2{,}016 - 12 = 0{,}096\\text{ amu} = 96 \\times 10^{-3}\\text{ amu}$.",
            unit="10⁻³ amu",
            tolerance=0.1,
        ),
    ],
    "phys-12-ctst-4": [
        _tf(
            "Xét hiện tượng phóng xạ tự nhiên và quy luật phân rã $N = N_0 2^{-t/T}$:",
            [
                "Quá trình phóng xạ có tính tự phát và không phụ thuộc nhiệt độ hay áp suất ngoài.",
                "Sau $2$ chu kì bán rã ($t = 2T$), số hạt nhân còn lại bằng $25\\%$ số hạt nhân ban đầu.",
                "Độ phóng xạ $H = \\lambda N$ giảm theo quy luật hàm số mũ cùng chu kì bán rã $T$.",
                "Tia $\\alpha$ là dòng các electron bay ra với tốc độ gần bằng tốc độ ánh sáng.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** Bản chất hạt nhân không chịu tác động bởi điều kiện vật lí – hóa học thông thường.\n"
            "- **b) Đúng:** $2^{-2} = \\frac{1}{4} = 25\\%$.\n"
            "- **c) Đúng:** $H(t) = H_0 2^{-t/T}$.\n"
            "- **d) Sai:** Tia $\\alpha$ là dòng hạt nhân ${}_{2}^{4}\\text{He}$, còn tia $\\beta^-$ mới là dòng electron.",
        ),
        _sa(
            "Một chất phóng xạ có chu kì bán rã $T = 4\\text{ ngày}$. Sau thời gian $t = 12\\text{ ngày}$, khối lượng chất phóng xạ ban đầu $m_0 = 160\\text{ g}$ còn lại bao nhiêu gam?",
            ["20", "20.0", "20,0"],
            20.0,
            "$m = m_0 \\cdot 2^{-12/4} = 160 \\cdot 2^{-3} = 20\\text{ g}$.",
            unit="g",
        ),
    ],
}

# =============================================================================
# TOÁN HỌC — 23 BÀI HỌC CHUẨN GDPT 2018 (LỚP 10, 11, 12)
# =============================================================================
_MATH_QUIZZES: Dict[str, List[Dict[str, Any]]] = {
    # --- Toán 10 (8 bài) ---
    "math-10-kntt-1": [
        _tf(
            "Cho hai tập hợp $A = \\{1; 2; 3; 4; 5\\}$ và $B = \\{3; 4; 5; 6; 7\\}$. Xét các khẳng định sau:",
            [
                "Giao của hai tập hợp là $A \\cap B = \\{3; 4; 5\\}$.",
                "Hợp của hai tập hợp $A \\cup B$ có đúng $7$ phần tử.",
                "Hiệu $A \\setminus B = \\{1; 2\\}$.",
                "Mệnh đề \"$\\forall x \\in A,\\; x > 1$\" là mệnh đề đúng.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** Các phần tử chung là $3, 4, 5$.\n"
            "- **b) Đúng:** $A \\cup B = \\{1; 2; 3; 4; 5; 6; 7\\}$ gồm 7 phần tử.\n"
            "- **c) Đúng:** Các phần tử thuộc $A$ nhưng không thuộc $B$ là $1, 2$.\n"
            "- **d) Sai:** Với $x = 1 \\in A$, $1 > 1$ là sai.",
        ),
        _sa(
            "Một lớp học có $40$ học sinh, trong đó có $25$ em thích Toán, $20$ em thích Lí và $10$ em thích cả hai môn. Có bao nhiêu học sinh thích ít nhất một trong hai môn Toán hoặc Lí?",
            ["35", "35.0", "35,0"],
            35.0,
            "$n(A \\cup B) = n(A) + n(B) - n(A \\cap B) = 25 + 20 - 10 = 35$.",
            unit="học sinh",
        ),
    ],
    "math-10-kntt-2": [
        _tf(
            "Cho hệ bất phương trình bậc nhất hai ẩn $\\begin{cases} x \\ge 0 \\\\ y \\ge 0 \\\\ x + y \\le 4 \\end{cases}$ có miền nghiệm $(S)$.",
            [
                "Điểm $M(1; 2)$ thuộc miền nghiệm $(S)$.",
                "Miền nghiệm $(S)$ là miền tam giác có $3$ đỉnh là $O(0; 0)$, $A(4; 0)$ và $B(0; 4)$.",
                "Giá trị lớn nhất của biểu thức $F = 2x + 3y$ trên $(S)$ bằng $12$.",
                "Điểm $N(3; 2)$ là một nghiệm của hệ bất phương trình trên.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** $1 \\ge 0, 2 \\ge 0, 1 + 2 = 3 \\le 4$.\n"
            "- **b) Đúng:** Ba đường biên tạo thành tam giác $OAB$.\n"
            "- **c) Đúng:** Tại $O, A, B$: $F(O)=0, F(A)=8, F(B)=12$.\n"
            "- **d) Sai:** $3 + 2 = 5 > 4$.",
        ),
        _sa(
            "Tìm giá trị lớn nhất của biểu thức $F(x, y) = 4x + 5y$ trên miền nghiệm tam giác có các đỉnh $O(0; 0)$, $A(3; 0)$, $B(0; 2)$.",
            ["12", "12.0", "12,0"],
            12.0,
            "$F(0,0)=0$, $F(3,0)=12$, $F(0,2)=10 \\implies \\max F = 12$.",
        ),
    ],
    "math-10-kntt-4": [
        _tf(
            "Cho hàm số bậc hai $y = f(x) = x^2 - 6x + 5$ có đồ thị là parabol $(P)$.",
            [
                "Đỉnh của parabol $(P)$ có tọa độ $I(3; -4)$.",
                "Hàm số nghịch biến trên $(-\\infty; 3)$ và đồng biến trên $(3; +\\infty)$.",
                "Bất phương trình $f(x) < 0$ có tập nghiệm là $(1; 5)$.",
                "Đồ thị $(P)$ cắt trục hoành tại hai điểm có hoành độ $-1$ và $-5$.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** $x_I = 3$, $y_I = 9 - 18 + 5 = -4$.\n"
            "- **b) Đúng:** Hệ số $a = 1 > 0$.\n"
            "- **c) Đúng:** Hai nghiệm $x = 1, x = 5$ nên $f(x) < 0 \\iff 1 < x < 5$.\n"
            "- **d) Sai:** Giao điểm với $Ox$ là $x = 1$ và $x = 5$.",
        ),
        _sa(
            "Tìm giá trị nhỏ nhất của hàm số $y = 2x^2 - 8x + 11$ trên $\\mathbb{R}$.",
            ["3", "3.0", "3,0"],
            3.0,
            "Đỉnh parabol có $x_I = \\frac{8}{4} = 2 \\implies y_{\\min} = 2(2)^2 - 8(2) + 11 = 3$.",
        ),
    ],
    "math-10-kntt-3": [
        _tf(
            "Cho tam giác $ABC$ có $a = BC = 7$, $b = AC = 5$, $c = AB = 8$.",
            [
                "Nửa chu vi của tam giác $ABC$ là $p = 10$.",
                "Theo công thức Heron, diện tích tam giác $ABC$ bằng $10\\sqrt{3}$.",
                "Theo định lí Côsin, $\\cos C = \\frac{a^2 + b^2 - c^2}{2ab} = \\frac{1}{7}$.",
                "Tam giác $ABC$ là tam giác tù.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** $p = \\frac{7 + 5 + 8}{2} = 10$.\n"
            "- **b) Đúng:** $S = \\sqrt{10(10-7)(10-5)(10-8)} = \\sqrt{300} = 10\\sqrt{3}$.\n"
            "- **c) Đúng:** $\\cos C = \\frac{49 + 25 - 64}{2 \\cdot 7 \\cdot 5} = \\frac{10}{70} = \\frac{1}{7}$.\n"
            "- **d) Sai:** $c^2 = 64 < a^2 + b^2 = 74$ nên tam giác nhọn.",
        ),
        _sa(
            "Tam giác $ABC$ có $AB = 5$, $AC = 8$ và $\\widehat{A} = 60^\\circ$. Độ dài cạnh $BC$ bằng bao nhiêu?",
            ["7", "7.0", "7,0"],
            7.0,
            "$BC^2 = 5^2 + 8^2 - 2\\cdot 5\\cdot 8\\cdot\\cos 60^\\circ = 25 + 64 - 40 = 49 \\implies BC = 7$.",
        ),
    ],
    "math-10-ctst-3": [
        _tf(
            "Trong mặt phẳng tọa độ $Oxy$, cho hai vectơ $\\vec{a} = (2; -1)$ và $\\vec{b} = (1; 2)$.",
            [
                "Độ dài vectơ $\\vec{a}$ bằng $\\sqrt{5}$.",
                "Tích vô hướng $\\vec{a} \\cdot \\vec{b} = 0$.",
                "Hai vectơ $\\vec{a}$ và $\\vec{b}$ vuông góc với nhau.",
                "Vectơ $\\vec{a} + \\vec{b}$ có tọa độ là $(3; -1)$.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** $|\\vec{a}| = \\sqrt{2^2 + (-1)^2} = \\sqrt{5}$.\n"
            "- **b) Đúng:** $\\vec{a}\\cdot\\vec{b} = 2\\cdot 1 + (-1)\\cdot 2 = 0$.\n"
            "- **c) Đúng:** Tích vô hướng bằng $0 \\implies \\vec{a} \\perp \\vec{b}$.\n"
            "- **d) Sai:** $\\vec{a} + \\vec{b} = (2+1; -1+2) = (3; 1)$.",
        ),
        _sa(
            "Trong mặt phẳng $Oxy$, cho $\\vec{u} = (3; -2)$ và $\\vec{v} = (4; 5)$. Tích vô hướng $\\vec{u} \\cdot \\vec{v}$ bằng bao nhiêu?",
            ["2", "2.0", "2,0"],
            2.0,
            "$\\vec{u}\\cdot\\vec{v} = 3\\cdot 4 + (-2)\\cdot 5 = 12 - 10 = 2$.",
        ),
    ],
    "math-10-ctst-4": [
        _tf(
            "Trong mặt phẳng $Oxy$, cho đường thẳng $d: 3x - 4y + 10 = 0$ và đường tròn $(C): (x - 1)^2 + (y + 2)^2 = 25$.",
            [
                "Đường thẳng $d$ có một vectơ pháp tuyến là $\\vec{n} = (3; -4)$.",
                "Đường tròn $(C)$ có tâm $I(1; -2)$ và bán kính $R = 5$.",
                "Khoảng cách từ tâm $I$ đến đường thẳng $d$ bằng $4{,}2$.",
                "Đường thẳng $d$ không cắt đường tròn $(C)$.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** Hệ số của $x, y$ trong phương trình tổng quát.\n"
            "- **b) Đúng:** $I(1; -2)$ và $R = \\sqrt{25} = 5$.\n"
            "- **c) Đúng:** $d(I, d) = \\frac{|3(1) - 4(-2) + 10|}{5} = \\frac{21}{5} = 4{,}2$.\n"
            "- **d) Sai:** Vì $d(I, d) = 4{,}2 < R = 5$ nên $d$ cắt $(C)$ tại $2$ điểm.",
        ),
        _sa(
            "Tính khoảng cách từ điểm $A(3; 1)$ đến đường thẳng $\\Delta: 4x + 3y - 5 = 0$.",
            ["2", "2.0", "2,0"],
            2.0,
            "$d(A, \\Delta) = \\frac{|4\\cdot 3 + 3\\cdot 1 - 5|}{\\sqrt{4^2 + 3^2}} = \\frac{10}{5} = 2$.",
        ),
    ],
    "math-10-cd-4": [
        _tf(
            "Xét đường Elip $(E): \\frac{x^2}{100} + \\frac{y^2}{36} = 1$ trong mặt phẳng $Oxy$.",
            [
                "Độ dài trục lớn của $(E)$ bằng $20$.",
                "Độ dài trục nhỏ của $(E)$ bằng $12$.",
                "Hai tiêu điểm của $(E)$ là $F_1(-8; 0)$ và $F_2(8; 0)$.",
                "Tâm sai của elip là $e = \\frac{c}{a} = 0{,}6$.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** $a = 10 \\implies 2a = 20$.\n"
            "- **b) Đúng:** $b = 6 \\implies 2b = 12$.\n"
            "- **c) Đúng:** $c = \\sqrt{a^2 - b^2} = \\sqrt{100 - 36} = 8$.\n"
            "- **d) Sai:** $e = \\frac{c}{a} = \\frac{8}{10} = 0{,}8$.",
        ),
        _sa(
            "Cho parabol $(P): y^2 = 12x$. Tiêu điểm $F(p/2; 0)$ của $(P)$ có hoành độ bằng bao nhiêu?",
            ["3", "3.0", "3,0"],
            3.0,
            "Ta có $2p = 12 \\implies p = 6 \\implies$ hoành độ tiêu điểm là $\\frac{p}{2} = 3$.",
        ),
    ],
    "math-10-cd-3": [
        _tf(
            "Từ tập hợp $E = \\{1; 2; 3; 4; 5; 6\\}$, xét các bài toán đếm sau:",
            [
                "Số hoán vị của $6$ phần tử thuộc tập $E$ là $6! = 720$.",
                "Số cách chọn $2$ phần tử bất kì từ $E$ (không phân biệt thứ tự) là $C_6^2 = 15$.",
                "Số số tự nhiên gồm $3$ chữ số đôi một khác nhau lập từ $E$ là $A_6^3 = 120$.",
                "Hệ số của $x^2$ trong khai triển $(x + 1)^5$ là $5$.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** $P_6 = 6! = 720$.\n"
            "- **b) Đúng:** $C_6^2 = 15$.\n"
            "- **c) Đúng:** $A_6^3 = 6\\cdot 5\\cdot 4 = 120$.\n"
            "- **d) Sai:** Hệ số của $x^2$ là $C_5^3 = 10$.",
        ),
        _sa(
            "Tìm hệ số của số hạng chứa $x^3$ trong khai triển nhị thức $(x + 2)^5$.",
            ["40", "40.0", "40,0"],
            40.0,
            "Số hạng chứa $x^3$ là $C_5^2 x^3 \\cdot 2^2 = 10 \\cdot 4 x^3 = 40 x^3$.",
        ),
    ],
    # --- Toán 11 (8 bài) ---
    "math-11-ctst-1": [
        _tf(
            "Xét các hàm số lượng giác $y = \\sin x$ và $y = \\cos x$ trên $\\mathbb{R}$:",
            [
                "Tập giá trị của cả hai hàm số đều là đoạn $[-1; 1]$.",
                "Hàm số $y = \\sin x$ là hàm số lẻ, đồ thị đối xứng qua gốc tọa độ $O$.",
                "Cả hai hàm số đều tuần hoàn với chu kì $T = 2\\pi$.",
                "Hàm số $y = \\cos x$ đồng biến trên khoảng $(0; \\pi)$.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** $-1 \\le \\sin x, \\cos x \\le 1$.\n"
            "- **b) Đúng:** $\\sin(-x) = -\\sin x$.\n"
            "- **c) Đúng:** Chu kì cơ sở là $2\\pi$.\n"
            "- **d) Sai:** Trên $(0; \\pi)$, $\\cos x$ giảm từ $1$ về $-1$ nên nghịch biến.",
        ),
        _sa(
            "Tìm giá trị lớn nhất của hàm số $y = 3\\sin(2x) + 5$ trên $\\mathbb{R}$.",
            ["8", "8.0", "8,0"],
            8.0,
            "Vì $\\sin(2x) \\le 1$ nên $y \\le 3(1) + 5 = 8$.",
        ),
    ],
    "math-11-kntt-1": [
        _tf(
            "Cho góc $\\alpha$ thỏa mãn $\\sin\\alpha = \\frac{3}{5}$ và $\\frac{\\pi}{2} < \\alpha < \\pi$.",
            [
                "Giá trị của $\\cos\\alpha$ bằng $-\\frac{4}{5}$.",
                "Giá trị của $\\sin(2\\alpha)$ bằng $-\\frac{24}{25}$.",
                "Giá trị của $\\cos(2\\alpha)$ bằng $\\frac{7}{25}$.",
                "Phương trình $\\sin x = \\frac{1}{2}$ có duy nhất $1$ nghiệm trên $[0; \\pi]$.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** Vì $\\alpha \\in (\\frac{\\pi}{2}; \\pi)$ nên $\\cos\\alpha = -\\sqrt{1 - \\frac{9}{25}} = -\\frac{4}{5}$.\n"
            "- **b) Đúng:** $\\sin 2\\alpha = 2\\sin\\alpha\\cos\\alpha = -\\frac{24}{25}$.\n"
            "- **c) Đúng:** $\\cos 2\\alpha = 1 - 2\\sin^2\\alpha = 1 - \\frac{18}{25} = \\frac{7}{25}$.\n"
            "- **d) Sai:** Có $2$ nghiệm trên $[0; \\pi]$ là $\\frac{\\pi}{6}$ và $\\frac{5\\pi}{6}$.",
        ),
        _sa(
            "Số nghiệm của phương trình $\\cos(2x) = 0$ trên khoảng $(0; 2\\pi)$ bằng bao nhiêu?",
            ["4", "4.0", "4,0"],
            4.0,
            "$2x = \\frac{\\pi}{2} + k\\pi \\implies x = \\frac{\\pi}{4} + k\\frac{\\pi}{2}$; trong $(0; 2\\pi)$ có 4 nghiệm: $\\frac{\\pi}{4}, \\frac{3\\pi}{4}, \\frac{5\\pi}{4}, \\frac{7\\pi}{4}$.",
            unit="nghiệm",
        ),
    ],
    "math-11-kntt-2": [
        _tf(
            "Cho cấp số cộng $(u_n)$ có $u_1 = -2$ và công sai $d = 3$.",
            [
                "Số hạng tổng quát của cấp số cộng là $u_n = 3n - 5$.",
                "Số hạng thứ $10$ của dãy là $u_{10} = 25$.",
                "Tổng $10$ số hạng đầu tiên là $S_{10} = 115$.",
                "Dãy số $v_n = 2^n$ là một cấp số cộng với công sai $d = 2$.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** $u_n = -2 + 3(n - 1) = 3n - 5$.\n"
            "- **b) Đúng:** $u_{10} = 30 - 5 = 25$.\n"
            "- **c) Đúng:** $S_{10} = \\frac{10(-2 + 25)}{2} = 115$.\n"
            "- **d) Sai:** $v_n = 2^n$ là cấp số nhân công bội $q = 2$.",
        ),
        _sa(
            "Cho cấp số nhân $(u_n)$ có $u_1 = 3$ và công bội $q = 2$. Tính tổng $5$ số hạng đầu tiên $S_5$ của cấp số nhân đó.",
            ["93", "93.0", "93,0"],
            93.0,
            "$S_5 = 3 \\cdot \\frac{2^5 - 1}{2 - 1} = 3 \\cdot 31 = 93$.",
        ),
    ],
    "math-11-ctst-2": [
        _tf(
            "Xét các giới hạn và tính liên tục của hàm số:",
            [
                "Giới hạn dãy số $\\lim_{n \\to +\\infty} \\frac{4n - 1}{2n + 3} = 2$.",
                "Giới hạn hàm số $\\lim_{x \\to 3} \\frac{x^2 - 9}{x - 3} = 6$.",
                "Mọi hàm số đa thức đều liên tục trên toàn bộ $\\mathbb{R}$.",
                "Giới hạn $\\lim_{n \\to +\\infty} (0{,}99)^n = +\\infty$.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** Tỉ số hệ số bậc cao nhất $\\frac{4}{2} = 2$.\n"
            "- **b) Đúng:** $\\lim_{x\\to 3}(x + 3) = 6$.\n"
            "- **c) Đúng:** Tính chất cơ bản của hàm đa thức.\n"
            "- **d) Sai:** Vì $|0{,}99| < 1$ nên $\\lim (0{,}99)^n = 0$.",
        ),
        _sa(
            "Tính giá trị của giới hạn $L = \\lim_{x \\to 1} \\frac{x^2 + 3x - 4}{x - 1}$.",
            ["5", "5.0", "5,0"],
            5.0,
            "$\\frac{(x - 1)(x + 4)}{x - 1} = x + 4 \\xrightarrow{x\\to 1} 5$.",
        ),
    ],
    "math-11-cd-3": [
        _tf(
            "Cho hàm số $y = f(x) = x^3 - 3x^2 + 4x - 1$ có đồ thị $(C)$.",
            [
                "Đạo hàm cấp một là $f'(x) = 3x^2 - 6x + 4$.",
                "Hệ số góc của tiếp tuyến tại điểm có hoành độ $x_0 = 1$ bằng $1$.",
                "Đạo hàm cấp hai là $f''(x) = 6x - 6$.",
                "Phương trình $f'(x) = 0$ có hai nghiệm phân biệt.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** Quy tắc đạo hàm đa thức.\n"
            "- **b) Đúng:** $f'(1) = 3 - 6 + 4 = 1$.\n"
            "- **c) Đúng:** $(3x^2 - 6x + 4)' = 6x - 6$.\n"
            "- **d) Sai:** $\\Delta' = 9 - 12 = -3 < 0$ nên $f'(x) > 0\\;\\forall x \\in \\mathbb{R}$.",
        ),
        _sa(
            "Cho hàm số $y = x^2 - 4x + 5$. Hệ số góc của tiếp tuyến với đồ thị tại điểm có hoành độ $x_0 = 5$ bằng bao nhiêu?",
            ["6", "6.0", "6,0"],
            6.0,
            "$y' = 2x - 4 \\implies y'(5) = 2(5) - 4 = 6$.",
        ),
    ],
    "math-11-cd-2": [
        _tf(
            "Xét tính chất lũy thừa, lôgarit và phương trình mũ – lôgarit:",
            [
                "Với $a > 0, a \\neq 1$: $\\log_a(a^5) = 5$.",
                "Phương trình $3^{2x - 1} = 27$ có nghiệm duy nhất $x = 2$.",
                "Hàm số $y = \\log_2 x$ đồng biến trên khoảng $(0; +\\infty)$.",
                "Nghiệm của bất phương trình $\\log_{0{,}5} x > 1$ là $x > 0{,}5$.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** Định nghĩa lôgarit.\n"
            "- **b) Đúng:** $2x - 1 = 3 \\iff x = 2$.\n"
            "- **c) Đúng:** Cơ số $2 > 1$ nên hàm đồng biến.\n"
            "- **d) Sai:** Cơ số $0{,}5 < 1$ nên đổi chiều: $0 < x < 0{,}5$.",
        ),
        _sa(
            "Tìm nghiệm của phương trình $\\log_2(3x - 2) = 4$.",
            ["6", "6.0", "6,0"],
            6.0,
            "$3x - 2 = 2^4 = 16 \\iff 3x = 18 \\iff x = 6$.",
        ),
    ],
    "math-11-kntt-3": [
        _tf(
            "Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành tâm $O$. Gọi $M, N$ lần lượt là trung điểm của $SA$ và $SD$.",
            [
                "Đường thẳng $MN$ song song với đường thẳng $BC$.",
                "Đường thẳng $MN$ song song với mặt phẳng $(ABCD)$.",
                "Giao tuyến của hai mặt phẳng $(SAB)$ và $(SCD)$ là đường thẳng đi qua $S$ và song song với $AB$.",
                "Mặt phẳng $(OMN)$ song song với mặt phẳng $(SCD)$.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** $MN$ là đường trung bình $\\triangle SAD \\implies MN \\parallel AD \\parallel BC$.\n"
            "- **b) Đúng:** $MN \\parallel AD \\subset (ABCD)$.\n"
            "- **c) Đúng:** Hai mặt phẳng chứa hai đường thẳng song song $AB \\parallel CD$.\n"
            "- **d) Sai:** $(OMN)$ cắt $(SCD)$ tại $N$ nên không song song.",
        ),
        _sa(
            "Cho hình chóp $S.ABCD$ đáy hình vuông cạnh $a = 8\\text{ cm}$. Gọi $M, N$ là trung điểm $SB, SC$. Độ dài đoạn thẳng $MN$ bằng bao nhiêu $\\text{cm}$?",
            ["4", "4.0", "4,0"],
            4.0,
            "$MN$ là đường trung bình của $\\triangle SBC$ nên $MN = \\frac{BC}{2} = \\frac{8}{2} = 4\\text{ cm}$.",
            unit="cm",
        ),
    ],
    "math-11-geometry-3d": [
        _tf(
            "Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình vuông cạnh $a = 2$, $SA \\perp (ABCD)$ và $SA = 2\\sqrt{2}$.",
            [
                "Đường thẳng $BC$ vuông góc với mặt phẳng $(SAB)$.",
                "Đường thẳng $BD$ vuông góc với mặt phẳng $(SAC)$.",
                "Góc giữa đường thẳng $SB$ và mặt phẳng $(ABCD)$ lớn hơn $45^\\circ$.",
                "Khoảng cách từ $A$ đến mặt phẳng $(SBC)$ bằng $\\sqrt{2}$.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** $BC \\perp AB$ và $BC \\perp SA$.\n"
            "- **b) Đúng:** $BD \\perp AC$ và $BD \\perp SA$.\n"
            "- **c) Đúng:** $\\tan(\\widehat{SBA}) = \\frac{SA}{AB} = \\sqrt{2} > 1 \\implies \\widehat{SBA} > 45^\\circ$.\n"
            "- **d) Sai:** $d(A,(SBC)) = \\frac{SA\\cdot AB}{\\sqrt{SA^2 + AB^2}} = \\frac{4\\sqrt{2}}{\\sqrt{12}} = \\frac{2\\sqrt{6}}{3}$.",
        ),
        _sa(
            "Cho hình chóp $S.ABC$ có $SA \\perp (ABC)$, $SA = 6\\text{ cm}$, tam giác $ABC$ vuông tại $B$ có $AB = 3\\text{ cm}, BC = 4\\text{ cm}$. Thể tích khối chóp $S.ABC$ bằng bao nhiêu $\\text{cm}^3$?",
            ["12", "12.0", "12,0"],
            12.0,
            "$S_{ABC} = \\frac{1}{2}\\cdot 3\\cdot 4 = 6\\text{ cm}^2 \\implies V = \\frac{1}{3} S_{ABC} \\cdot SA = \\frac{1}{3} \\cdot 6 \\cdot 6 = 12\\text{ cm}^3$.",
            unit="cm³",
        ),
    ],
    # --- Toán 12 (7 bài) ---
    "math-12-cubic-function": [
        _tf(
            "Cho hàm số bậc ba $y = f(x) = x^3 - 3x + 4$.",
            [
                "Hàm số đạt cực đại tại $x = -1$ với giá trị cực đại $y_{\\text{CĐ}} = 6$.",
                "Hàm số đạt cực tiểu tại $x = 1$ với giá trị cực tiểu $y_{\\text{CT}} = 2$.",
                "Hàm số nghịch biến trên khoảng $(-1; 1)$.",
                "Đồ thị hàm số có tâm đối xứng là $I(1; 2)$.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** $f(-1) = -1 + 3 + 4 = 6$.\n"
            "- **b) Đúng:** $f(1) = 1 - 3 + 4 = 2$.\n"
            "- **c) Đúng:** $f'(x) = 3x^2 - 3 < 0 \\iff -1 < x < 1$.\n"
            "- **d) Sai:** $f''(x) = 6x = 0 \\iff x = 0 \\implies$ tâm đối xứng là $I(0; 4)$.",
        ),
        _sa(
            "Tìm giá trị cực tiểu của hàm số $y = x^3 - 3x^2 + 7$.",
            ["3", "3.0", "3,0"],
            3.0,
            "$y' = 3x^2 - 6x = 0 \\iff x = 0$ (CĐ) hoặc $x = 2$ (CT). Giá trị cực tiểu $y(2) = 8 - 12 + 7 = 3$.",
        ),
    ],
    "math-12-ctst-1": [
        _tf(
            "Cho hàm số phân thức $y = \\frac{3x - 2}{x - 1}$ có đồ thị $(C)$.",
            [
                "Tiệm cận đứng của đồ thị $(C)$ là đường thẳng $x = 1$.",
                "Tiệm cận ngang của đồ thị $(C)$ là đường thẳng $y = 3$.",
                "Đạo hàm của hàm số là $y' = \\frac{-1}{(x - 1)^2} < 0\\;\\forall x \\neq 1$.",
                "Hàm số đồng biến trên các khoảng $(-\\infty; 1)$ và $(1; +\\infty)$.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** Nghiệm của mẫu $x - 1 = 0 \\iff x = 1$.\n"
            "- **b) Đúng:** $\\lim_{x \\to \\pm\\infty} y = 3$.\n"
            "- **c) Đúng:** $y' = \\frac{3(-1) - (-2)(1)}{(x-1)^2} = \\frac{-1}{(x-1)^2} < 0$.\n"
            "- **d) Sai:** Vì $y' < 0$ nên hàm số nghịch biến trên từng khoảng xác định.",
        ),
        _sa(
            "Đồ thị hàm số $y = \\frac{2x^2 - 3x + 5}{x - 2}$ có tiệm cận xiên là đường thẳng $y = ax + b$. Tính giá trị biểu thức $a + b$.",
            ["3", "3.0", "3,0"],
            3.0,
            "Chia đa thức: $y = 2x + 1 + \\frac{7}{x - 2}$. Tiệm cận xiên là $y = 2x + 1 \\implies a = 2, b = 1 \\implies a + b = 3$.",
        ),
    ],
    "math-12-kntt-3": [
        _tf(
            "Cho tích phân $I = \\int_0^2 (3x^2 + 2x)\\,dx$.",
            [
                "Một nguyên hàm của $f(x) = 3x^2 + 2x$ là $F(x) = x^3 + x^2$.",
                "Giá trị của tích phân $I$ bằng $12$.",
                "Diện tích hình phẳng giới hạn bởi $y = 3x^2 + 2x$, $y = 0$, $x = 0, x = 2$ bằng $12$.",
                "Giá trị tích phân $\\int_2^0 (3x^2 + 2x)\\,dx$ cũng bằng $12$.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** $(x^3 + x^2)' = 3x^2 + 2x$.\n"
            "- **b) Đúng:** $F(2) - F(0) = 8 + 4 = 12$.\n"
            "- **c) Đúng:** Vì $f(x) \\ge 0$ trên $[0; 2]$.\n"
            "- **d) Sai:** Đổi cận tích phân làm đổi dấu thành $-12$.",
        ),
        _sa(
            "Tính giá trị của tích phân $I = \\int_0^1 (6x^2 + 4x + 1)\\,dx$.",
            ["5", "5.0", "5,0"],
            5.0,
            "$I = \\left.(2x^3 + 2x^2 + x)\\right|_0^1 = 2 + 2 + 1 = 5$.",
        ),
    ],
    "math-12-kntt-2": [
        _tf(
            "Trong không gian $Oxyz$, cho ba điểm $A(1; 2; 0)$, $B(3; 0; 4)$ và $C(2; 1; -1)$.",
            [
                "Tọa độ vectơ $\\overrightarrow{AB} = (2; -2; 4)$.",
                "Trung điểm của đoạn thẳng $AB$ là $M(2; 1; 2)$.",
                "Tọa độ trọng tâm tam giác $ABC$ là $G(2; 1; 1)$.",
                "Độ dài đoạn thẳng $AB$ bằng $6$.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** $(3-1; 0-2; 4-0) = (2; -2; 4)$.\n"
            "- **b) Đúng:** $M(\\frac{1+3}{2}; \\frac{2+0}{2}; \\frac{0+4}{2}) = (2; 1; 2)$.\n"
            "- **c) Đúng:** $G(\\frac{1+3+2}{3}; \\frac{2+0+1}{3}; \\frac{0+4-1}{3}) = (2; 1; 1)$.\n"
            "- **d) Sai:** $AB = \\sqrt{4 + 4 + 16} = \\sqrt{24} = 2\\sqrt{6} \\neq 6$.",
        ),
        _sa(
            "Trong không gian $Oxyz$, cho $\\vec{a} = (2; -1; 3)$ và $\\vec{b} = (1; 4; 2)$. Tích vô hướng $\\vec{a} \\cdot \\vec{b}$ bằng bao nhiêu?",
            ["4", "4.0", "4,0"],
            4.0,
            "$\\vec{a}\\cdot\\vec{b} = 2\\cdot 1 + (-1)\\cdot 4 + 3\\cdot 2 = 2 - 4 + 6 = 4$.",
        ),
    ],
    "math-12-kntt-4": [
        _tf(
            "Trong không gian $Oxyz$, cho mặt phẳng $(P): x - 2y + 2z - 6 = 0$ và điểm $M(3; 1; 2)$.",
            [
                "Một vectơ pháp tuyến của mặt phẳng $(P)$ là $\\vec{n} = (1; -2; 2)$.",
                "Khoảng cách từ gốc tọa độ $O(0; 0; 0)$ đến $(P)$ bằng $2$.",
                "Khoảng cách từ điểm $M$ đến mặt phẳng $(P)$ bằng $\\frac{1}{3}$.",
                "Đường thẳng qua $M$ và vuông góc với $(P)$ có vectơ chỉ phương là $(1; 2; 2)$.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** Hệ số $(1; -2; 2)$.\n"
            "- **b) Đúng:** $d(O, (P)) = \\frac{|-6|}{\\sqrt{1+4+4}} = \\frac{6}{3} = 2$.\n"
            "- **c) Đúng:** $d(M, (P)) = \\frac{|3 - 2 + 4 - 6|}{3} = \\frac{1}{3}$.\n"
            "- **d) Sai:** Vectơ chỉ phương là $\\vec{n} = (1; -2; 2)$.",
        ),
        _sa(
            "Trong không gian $Oxyz$, mặt cầu $(S)$ có tâm $I(1; -2; 3)$ và tiếp xúc với mặt phẳng $(P): 2x - 2y + z - 3 = 0$. Bán kính $R$ của mặt cầu $(S)$ bằng bao nhiêu?",
            ["2", "2.0", "2,0"],
            2.0,
            "$R = d(I, (P)) = \\frac{|2(1) - 2(-2) + 3 - 3|}{\\sqrt{2^2 + (-2)^2 + 1^2}} = \\frac{6}{3} = 2$.",
        ),
    ],
    "math-12-cd-2": [
        _tf(
            "Cho mẫu số liệu ghép nhóm thống kê điểm kiểm tra của $40$ học sinh: nhóm $[4; 6)$ có $10$ HS, nhóm $[6; 8)$ có $20$ HS, nhóm $[8; 10)$ có $10$ HS.",
            [
                "Giá trị đại diện của các nhóm lần lượt là $5$, $7$, $9$.",
                "Số trung bình cộng của mẫu số liệu ghép nhóm là $\\bar{x} = 7$.",
                "Khoảng biến thiên của mẫu số liệu ghép nhóm là $R = 6$.",
                "Phương sai của mẫu số liệu ghép nhóm bằng $4$.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** Trung điểm các đoạn lần lượt là $5, 7, 9$.\n"
            "- **b) Đúng:** $\\bar{x} = \\frac{10\\cdot 5 + 20\\cdot 7 + 10\\cdot 9}{40} = 7$.\n"
            "- **c) Đúng:** $R = 10 - 4 = 6$.\n"
            "- **d) Sai:** $s^2 = \\frac{10(5-7)^2 + 20(7-7)^2 + 10(9-7)^2}{40} = \\frac{80}{40} = 2$.",
        ),
        _sa(
            "Mẫu số liệu ghép nhóm có phương sai $s^2 = 6{,}25$. Độ lệch chuẩn $s$ của mẫu số liệu đó bằng bao nhiêu?",
            ["2,5", "2.5"],
            2.5,
            "$s = \\sqrt{s^2} = \\sqrt{6{,}25} = 2{,}5$.",
        ),
    ],
    "math-12-ctst-4": [
        _tf(
            "Cho hai biến cố $A$ và $B$ có $P(A) = 0{,}4$, $P(B) = 0{,}5$ và $P(A \\cap B) = 0{,}2$.",
            [
                "Xác suất có điều kiện $P(B|A)$ bằng $0{,}5$.",
                "Xác suất có điều kiện $P(A|B)$ bằng $0{,}4$.",
                "Hai biến cố $A$ và $B$ độc lập với nhau.",
                "Xác suất của biến cố hợp $P(A \\cup B)$ bằng $0{,}9$.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** $P(B|A) = \\frac{0{,}2}{0{,}4} = 0{,}5$.\n"
            "- **b) Đúng:** $P(A|B) = \\frac{0{,}2}{0{,}5} = 0{,}4$.\n"
            "- **c) Đúng:** $P(A\\cap B) = P(A)P(B) = 0{,}2$.\n"
            "- **d) Sai:** $P(A \\cup B) = 0{,}4 + 0{,}5 - 0{,}2 = 0{,}7$.",
        ),
        _sa(
            "Một hộp có $5$ bi đỏ và $5$ bi xanh. Lấy lần lượt không hoàn lại $2$ viên bi. Biết viên thứ nhất lấy được màu đỏ, xác suất viên thứ hai lấy được màu xanh bằng bao nhiêu (làm tròn đến 2 chữ số thập phân)?",
            ["0,56", "0.56"],
            0.56,
            "Sau khi lấy $1$ bi đỏ còn $9$ bi gồm $4$ đỏ và $5$ xanh $\\implies P(X_2|Đ_1) = \\frac{5}{9} \\approx 0{,}56$.",
            tolerance=0.01,
        ),
    ],
}

# =============================================================================
# HÓA HỌC — 20 BÀI HỌC CHUẨN GDPT 2018 (LỚP 10, 11, 12)
# =============================================================================
_CHEMISTRY_QUIZZES: Dict[str, List[Dict[str, Any]]] = {
    # --- Hóa 10 (7 bài) ---
    "chem-10-ctst-1": [
        _tf(
            "Xét nguyên tử nguyên tố Potassium (${}_{19}^{39}\\text{K}$) và Chlorine với hai đồng vị ${}^{35}\\text{Cl}$ ($75\\%$), ${}^{37}\\text{Cl}$ ($25\\%$):",
            [
                "Hạt nhân nguyên tử ${}_{19}^{39}\\text{K}$ có $19$ proton và $20$ neutron.",
                "Nguyên tử trung hòa về điện nên số electron bằng số proton.",
                "Nguyên tử khối trung bình của Chlorine bằng $35{,}5$.",
                "Khối lượng của hạt nhân nguyên tử tập trung chủ yếu ở lớp vỏ electron.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** $Z = 19$, $N = 39 - 19 = 20$.\n"
            "- **b) Đúng:** Số hạt mang điện dương ($p$) bằng âm ($e$).\n"
            "- **c) Đúng:** $\\overline{A} = \\frac{35\\cdot 75 + 37\\cdot 25}{100} = 35{,}5$.\n"
            "- **d) Sai:** Khối lượng tập trung hầu hết ở hạt nhân.",
        ),
        _sa(
            "Nguyên tử $X$ có tổng số hạt proton, neutron, electron bằng $40$, trong đó số hạt không mang điện nhiều hơn số hạt mang điện dương là $1$. Số khối $A$ của nguyên tử $X$ bằng bao nhiêu?",
            ["27", "27.0", "27,0"],
            27.0,
            "$2Z + N = 40$ và $N - Z = 1 \\implies 3Z = 39 \\implies Z = 13, N = 14 \\implies A = 27$ (Al).",
        ),
    ],
    "chem-10-kntt-1": [
        _tf(
            "Cho nguyên tử nguyên tố Magnesium ($Z = 12$) ở trạng thái cơ bản:",
            [
                "Cấu hình electron của $\\text{Mg}$ là $1s^2 2s^2 2p^6 3s^2$.",
                "Nguyên tố $\\text{Mg}$ thuộc chu kì $3$, nhóm IIA trong bảng tuần hoàn.",
                "Số electron lớp ngoài cùng của $\\text{Mg}$ là $2$, nên $\\text{Mg}$ là kim loại.",
                "Trong cùng chu kì $3$, bán kính nguyên tử của $\\text{Mg}$ nhỏ hơn của $\\text{Cl}$ ($Z = 17$).",
            ],
            [True, True, True, False],
            "- **a) Đúng:** $2 + 2 + 6 + 2 = 12$.\n"
            "- **b) Đúng:** $3$ lớp electron (chu kì 3), $2e$ hóa trị lớp ngoài (nhóm IIA).\n"
            "- **c) Đúng:** Dễ nhường $2e$ đạt cấu hình khí hiếm.\n"
            "- **d) Sai:** Trong cùng chu kì, bán kính nguyên tử giảm dần khi $Z$ tăng, nên $R_{\\text{Mg}} > R_{\\text{Cl}}$.",
        ),
        _sa(
            "Nguyên tử nguyên tố Sulfur ($Z = 16$) ở trạng thái cơ bản có bao nhiêu electron ở lớp ngoài cùng?",
            ["6", "6.0", "6,0"],
            6.0,
            "Cấu hình: $1s^2 2s^2 2p^6 3s^2 3p^4 \\implies$ lớp thứ 3 có $2 + 4 = 6$ electron.",
        ),
    ],
    "chem-10-kntt-2": [
        _tf(
            "Xét các loại liên kết hóa học trong phân tử và tinh thể:",
            [
                "Theo quy tắc Octet, nguyên tử có xu hướng đạt lớp vỏ ngoài cùng $8$ electron bền vững như khí hiếm.",
                "Liên kết trong tinh thể $\\text{KCl}$ là liên kết ion hình thành do lực hút tĩnh điện giữa $\\text{K}^+$ và $\\text{Cl}^-$.",
                "Phân tử $\\text{NH}_3$ có liên kết cộng hóa trị phân cực và tạo được liên kết hydrogen với nước.",
                "Phân tử $\\text{CO}_2$ có cấu tạo đường thẳng nên là phân tử phân cực mạnh.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** Quy tắc Octet.\n"
            "- **b) Đúng:** Kim loại điển hình + phi kim điển hình tạo liên kết ion.\n"
            "- **c) Đúng:** Vì có cặp electron chưa liên kết trên N và liên kết $\\text{N}-\\text{H}$ phân cực.\n"
            "- **d) Sai:** Cấu tạo thẳng đối xứng $\\text{O}=\\text{C}=\\text{O}$ làm hai mômen lưỡng cực triệt tiêu nhau, nên $\\text{CO}_2$ không phân cực.",
        ),
        _sa(
            "Trong phân tử $\\text{N}_2$ ($\\text{N}\\equiv\\text{N}$), có tổng cộng bao nhiêu cặp electron dùng chung giữa hai nguyên tử nitrogen?",
            ["3", "3.0", "3,0"],
            3.0,
            "Mỗi nguyên tử $\\text{N}$ góp $3$ electron tạo $1$ liên kết ba gồm $3$ cặp electron dùng chung.",
        ),
    ],
    "chem-10-kntt-3": [
        _tf(
            "Xét phản ứng oxi hóa – khử: $\\text{Zn} + \\text{H}_2\\text{SO}_4\\;(\\text{loãng}) \\rightarrow \\text{ZnSO}_4 + \\text{H}_2\\uparrow$.",
            [
                "Số oxi hóa của $\\text{Zn}$ tăng từ $0$ lên $+2$, nên $\\text{Zn}$ là chất khử.",
                "Ion $\\text{H}^+$ trong $\\text{H}_2\\text{SO}_4$ nhận electron tạo khí $\\text{H}_2$, nên $\\text{H}_2\\text{SO}_4$ là chất oxi hóa.",
                "Để tạo thành $1\\text{ mol}$ khí $\\text{H}_2$, cần $2\\text{ mol}$ electron trao đổi.",
                "Phản ứng trên là phản ứng thu nhiệt ($\\Delta_r H^\\circ_{298} > 0$).",
            ],
            [True, True, True, False],
            "- **a) Đúng:** Quá trình oxi hóa $\\text{Zn} \\to \\text{Zn}^{2+} + 2e$.\n"
            "- **b) Đúng:** Quá trình khử $2\\text{H}^+ + 2e \\to \\text{H}_2$.\n"
            "- **c) Đúng:** $2\\text{ mol } e$ cho $1\\text{ mol H}_2$.\n"
            "- **d) Sai:** Phản ứng kim loại tan trong acid là phản ứng tỏa nhiệt ($\\Delta_r H^\\circ < 0$).",
        ),
        _sa(
            "Trong ion $\\text{Cr}_2\\text{O}_7^{2-}$, số oxi hóa của nguyên tử Chromium ($\\text{Cr}$) là bao nhiêu?",
            ["6", "6.0", "6,0"],
            6.0,
            "Đặt số oxi hóa của $\\text{Cr}$ là $x$: $2x + 7(-2) = -2 \\implies 2x = +12 \\implies x = +6$.",
        ),
    ],
    "chem-10-ctst-3": [
        _tf(
            "Cho phản ứng: $\\text{CaCO}_3(s) \\xrightarrow{t^\\circ} \\text{CaO}(s) + \\text{CO}_2(g)$. Biết $\\Delta_f H^\\circ_{298}$ (kJ/mol): $\\text{CaCO}_3 = -1206{,}9$; $\\text{CaO} = -635{,}1$; $\\text{CO}_2 = -393{,}5$.",
            [
                "Biến thiên enthalpy chuẩn của phản ứng được tính theo công thức $\\Delta_r H^\\circ = \\sum \\Delta_f H^\\circ(\\text{sp}) - \\sum \\Delta_f H^\\circ(\\text{cđ})$.",
                "Biến thiên enthalpy chuẩn của phản ứng nung vôi bằng $+178{,}3\\text{ kJ}$.",
                "Đây là phản ứng thu nhiệt nên cần cung cấp nhiệt liên tục để duy trì.",
                "Nhiệt tạo thành chuẩn của mọi đơn chất ở dạng bền nhất đều bằng $-100\\text{ kJ/mol}$.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** Công thức tính theo nhiệt tạo thành chuẩn.\n"
            "- **b) Đúng:** $\\Delta_r H^\\circ = (-635{,}1 - 393{,}5) - (-1206{,}9) = +178{,}3\\text{ kJ}$.\n"
            "- **c) Đúng:** $\\Delta_r H^\\circ > 0$ là phản ứng thu nhiệt.\n"
            "- **d) Sai:** Nhiệt tạo thành chuẩn của đơn chất bền nhất bằng $0$.",
        ),
        _sa(
            "Tính $\\Delta_r H^\\circ_{298}$ (kJ) của phản ứng $\\text{C}(s) + \\text{O}_2(g) \\rightarrow \\text{CO}_2(g)$, biết $\\Delta_f H^\\circ_{298}(\\text{CO}_2(g)) = -393{,}5\\text{ kJ/mol}$ (làm tròn đến hàng đơn vị).",
            ["-394", "-393.5", "-393,5"],
            -394.0,
            "$\\Delta_r H^\\circ = -393{,}5 - (0 + 0) = -393{,}5 \\approx -394\\text{ kJ}$.",
            unit="kJ",
            tolerance=0.6,
        ),
    ],
    "chem-10-kntt-4": [
        _tf(
            "Xét các yếu tố ảnh hưởng đến tốc độ phản ứng hóa học:",
            [
                "Tăng nồng độ chất phản ứng làm tăng số va chạm hiệu quả nên tốc độ phản ứng tăng.",
                "Đập nhỏ than củi trước khi đốt giúp tăng diện tích tiếp xúc, làm phản ứng cháy nhanh hơn.",
                "Chất xúc tác làm giảm năng lượng hoạt hóa nên phản ứng xảy ra nhanh hơn.",
                "Chất xúc tác bị tiêu hao hết sau khi phản ứng kết thúc.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** Ảnh hưởng của nồng độ.\n"
            "- **b) Đúng:** Ảnh hưởng của diện tích bề mặt.\n"
            "- **c) Đúng:** Cơ chế của chất xúc tác.\n"
            "- **d) Sai:** Chất xúc tác được bảo toàn về khối lượng và bản chất hóa học sau phản ứng.",
        ),
        _sa(
            "Một phản ứng có hệ số nhiệt độ Van't Hoff $\\gamma = 3$. Khi tăng nhiệt độ từ $20^\\circ\\text{C}$ lên $40^\\circ\\text{C}$, tốc độ phản ứng tăng lên bao nhiêu lần?",
            ["9", "9.0", "9,0"],
            9.0,
            "$\\frac{v_2}{v_1} = \\gamma^{(40 - 20)/10} = 3^2 = 9$ lần.",
            unit="lần",
        ),
    ],
    "chem-10-cd-4": [
        _tf(
            "Xét tính chất hóa học của các đơn chất nhóm Halogen ($\\text{F}_2, \\text{Cl}_2, \\text{Br}_2, \\text{I}_2$):",
            [
                "Từ $\\text{F}_2$ đến $\\text{I}_2$, nhiệt độ nóng chảy và nhiệt độ sôi tăng dần.",
                "Khí $\\text{Cl}_2$ tác dụng với dung dịch $\\text{NaOH}$ ở nhiệt độ thường tạo nước Javel ($\\text{NaCl}, \\text{NaClO}$).",
                "Dùng dung dịch $\\text{AgNO}_3$ phân biệt được các ion $\\text{Cl}^-, \\text{Br}^-, \\text{I}^-$ nhờ màu kết tủa khác nhau.",
                "Dung dịch $\\text{HF}$ có tính acid mạnh hơn dung dịch $\\text{HI}$.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** Do tương tác Van der Waals tăng khi khối lượng phân tử tăng.\n"
            "- **b) Đúng:** $\\text{Cl}_2 + 2\\text{NaOH} \\to \\text{NaCl} + \\text{NaClO} + \\text{H}_2\\text{O}$.\n"
            "- **c) Đúng:** $\\text{AgCl}$ trắng, $\\text{AgBr}$ vàng nhạt, $\\text{AgI}$ vàng đậm.\n"
            "- **d) Sai:** Tính acid tăng từ $\\text{HF}$ (yếu) đến $\\text{HI}$ (rất mạnh).",
        ),
        _sa(
            "Cho $100\\text{ mL}$ dung dịch $\\text{HCl}\\;0{,}5\\text{ M}$ tác dụng với dung dịch $\\text{AgNO}_3$ dư. Khối lượng kết tủa $\\text{AgCl}$ ($M = 143{,}5$) thu được bằng bao nhiêu gam (làm tròn đến 2 chữ số thập phân)?",
            ["7,18", "7.18", "7.175", "7,175"],
            7.175,
            "$n_{\\text{AgCl}} = n_{\\text{HCl}} = 0{,}05\\text{ mol} \\implies m = 0{,}05 \\times 143{,}5 = 7{,}175 \\approx 7{,}18\\text{ g}$.",
            unit="g",
            tolerance=0.01,
        ),
    ],
    # --- Hóa 11 (7 bài) ---
    "chem-11-kntt-1": [
        _tf(
            "Xét phản ứng thuận nghịch ở trạng thái cân bằng: $2\\text{SO}_2(g) + \\text{O}_2(g) \\rightleftharpoons 2\\text{SO}_3(g) \\quad \\Delta_r H^\\circ = -198\\text{ kJ}$.",
            [
                "Ở trạng thái cân bằng, tốc độ phản ứng thuận bằng tốc độ phản ứng nghịch.",
                "Biểu thức hằng số cân bằng là $K_C = \\frac{[\\text{SO}_3]^2}{[\\text{SO}_2]^2 [\\text{O}_2]}$.",
                "Khi tăng áp suất chung của hệ, cân bằng chuyển dịch theo chiều thuận.",
                "Khi tăng nhiệt độ của hệ, cân bằng chuyển dịch theo chiều thuận tạo thêm $\\text{SO}_3$.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** Định nghĩa trạng thái cân bằng động.\n"
            "- **b) Đúng:** Định luật tác dụng khối lượng.\n"
            "- **c) Đúng:** Chiều thuận giảm số mol khí (3 mol $\\to$ 2 mol).\n"
            "- **d) Sai:** Phản ứng thuận tỏa nhiệt ($\\Delta_r H^\\circ < 0$), tăng nhiệt độ làm cân bằng chuyển dịch theo chiều nghịch.",
        ),
        _sa(
            "Cho cân bằng $\\text{H}_2(g) + \\text{I}_2(g) \\rightleftharpoons 2\\text{HI}(g)$ ở $430^\\circ\\text{C}$. Tại trạng thái cân bằng, nồng độ $[\\text{H}_2] = 0{,}2\\text{ M}$, $[\\text{I}_2] = 0{,}2\\text{ M}$ và $[\\text{HI}] = 1{,}4\\text{ M}$. Giá trị hằng số cân bằng $K_C$ bằng bao nhiêu?",
            ["49", "49.0", "49,0"],
            49.0,
            "$K_C = \\frac{[\\text{HI}]^2}{[\\text{H}_2][\\text{I}_2]} = \\frac{1{,}4^2}{0{,}2 \\times 0{,}2} = \\frac{1{,}96}{0{,}04} = 49$.",
        ),
    ],
    "chem-11-titration": [
        _tf(
            "Thực hiện chuẩn độ $25{,}0\\text{ mL}$ dung dịch $\\text{HCl}$ chưa rõ nồng độ bằng dung dịch chuẩn $\\text{NaOH}\\;0{,}10\\text{ M}$ dùng chỉ thị Phenolphthalein:",
            [
                "Trước khi nhỏ $\\text{NaOH}$, dung dịch trong bình tam giác không màu.",
                "Tại điểm tương đương của phép chuẩn độ $\\text{HCl}$ bằng $\\text{NaOH}$, giá trị $\\text{pH} = 7{,}0$.",
                "Nếu tiêu tốn $25{,}0\\text{ mL}$ $\\text{NaOH}$ thì nồng độ dung dịch $\\text{HCl}$ là $0{,}10\\text{ M}$.",
                "Nếu tiếp tục nhỏ dư $\\text{NaOH}$ làm $\\text{pH} > 10$, dung dịch vẫn giữ nguyên không màu.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** Phenolphthalein không màu trong môi trường acid.\n"
            "- **b) Đúng:** Trung hòa hoàn toàn acid mạnh – base mạnh.\n"
            "- **c) Đúng:** $C_a = \\frac{0{,}10 \\times 25}{25} = 0{,}10\\text{ M}$.\n"
            "- **d) Sai:** Khi $\\text{pH} > 8{,}2$, Phenolphthalein chuyển màu hồng/đỏ tím.",
        ),
        _sa(
            "Chuẩn độ $20\\text{ mL}$ dung dịch $\\text{HCl}$ bằng dung dịch $\\text{NaOH}\\;0{,}1\\text{ M}$ hết đúng $30\\text{ mL}$ tại điểm tương đương. Nồng độ mol của dung dịch $\\text{HCl}$ bằng bao nhiêu $\\text{mol/L}$?",
            ["0,15", "0.15"],
            0.15,
            "$C_{\\text{HCl}} = \\frac{0{,}1 \\times 30}{20} = 0{,}15\\text{ M}$.",
            unit="M",
        ),
    ],
    "chem-11-kntt-3": [
        _tf(
            "Xét các hợp chất của Nitrogen ($\\text{N}_2, \\text{NH}_3, \\text{NH}_4^+, \\text{HNO}_3$):",
            [
                "Phân tử $\\text{NH}_3$ tan rất tốt trong nước và dung dịch có môi trường kiềm yếu.",
                "Muối ammonium ($\\text{NH}_4\\text{Cl}$) tác dụng với dung dịch kiềm đun nóng giải phóng khí $\\text{NH}_3$ mùi khai.",
                "Acid $\\text{HNO}_3$ có tính oxi hóa rất mạnh, oxi hóa được cả đồng ($\\text{Cu}$) tạo khí $\\text{NO}$ hoặc $\\text{NO}_2$.",
                "Khí $\\text{N}_2$ dễ dàng phản ứng với $\\text{O}_2$ ngay ở nhiệt độ phòng.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** Do tạo liên kết hydrogen với nước và nhận $\\text{H}^+$.\n"
            "- **b) Đúng:** Phản ứng nhận biết ion $\\text{NH}_4^+$.\n"
            "- **c) Đúng:** $\\text{N}^{+5}$ có tính oxi hóa mạnh.\n"
            "- **d) Sai:** Cần nhiệt độ rất cao ($\\sim 3000^\\circ\\text{C}$) hoặc tia lửa điện.",
        ),
        _sa(
            "Cho $5{,}35\\text{ gam}$ $\\text{NH}_4\\text{Cl}$ ($M = 53{,}5$) tác dụng hoàn toàn với lượng dư dung dịch $\\text{NaOH}$ đun nóng. Thể tích khí $\\text{NH}_3$ thu được ở điều kiện chuẩn ($24{,}79\\text{ L/mol}$) là bao nhiêu lít (làm tròn đến hàng phần trăm)?",
            ["2,48", "2.48"],
            2.48,
            "$n_{\\text{NH}_4\\text{Cl}} = 0{,}10\\text{ mol} \\implies V_{\\text{NH}_3} = 0{,}10 \\times 24{,}79 \\approx 2{,}48\\text{ lít}$.",
            unit="L",
            tolerance=0.02,
        ),
    ],
    "chem-11-cd-2": [
        _tf(
            "Xét các hợp chất của Sulfur ($\\text{S}, \\text{SO}_2, \\text{H}_2\\text{SO}_4$):",
            [
                "Khí $\\text{SO}_2$ vừa có tính khử vừa có tính oxi hóa và là tác nhân chính gây mưa acid.",
                "Dung dịch $\\text{H}_2\\text{SO}_4$ đặc có tính háo nước mạnh và tính oxi hóa mạnh.",
                "Dùng dung dịch $\\text{BaCl}_2$ để nhận biết ion sulfate ($\\text{SO}_4^{2-}$) nhờ tạo kết tủa trắng $\\text{BaSO}_4$ không tan trong acid.",
                "Khi pha loãng $\\text{H}_2\\text{SO}_4$ đặc, ta phải rót nước vào bình chứa sẵn acid đặc.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** $\\text{S}^{+4}$ là số oxi hóa trung gian.\n"
            "- **b) Đúng:** Tính chất đặc trưng của $\\text{H}_2\\text{SO}_4$ đặc.\n"
            "- **c) Đúng:** $\\text{Ba}^{2+} + \\text{SO}_4^{2-} \\to \\text{BaSO}_4\\downarrow$.\n"
            "- **d) Sai:** Phải rót từ từ acid đặc vào nước và khuấy đều.",
        ),
        _sa(
            "Hòa tan hoàn toàn $12{,}8\\text{ gam}$ $\\text{Cu}$ ($M = 64$) trong lượng dư $\\text{H}_2\\text{SO}_4$ đặc, nóng. Số mol khí $\\text{SO}_2$ sinh ra bằng bao nhiêu?",
            ["0,2", "0.2"],
            0.2,
            "Bảo toàn electron: $2 n_{\\text{Cu}} = 2 n_{\\text{SO}_2} \\implies n_{\\text{SO}_2} = n_{\\text{Cu}} = \\frac{12{,}8}{64} = 0{,}2\\text{ mol}$.",
            unit="mol",
        ),
    ],
    "chem-11-ctst-3": [
        _tf(
            "Xét các phương pháp tách biệt, tinh chế và xác định công thức phân tử hợp chất hữu cơ:",
            [
                "Phương pháp chưng cất phân đoạn dùng để tách các chất lỏng có nhiệt độ sôi khác nhau.",
                "Trên phổ khối lượng (MS), mảnh ion phân tử $[M^+]$ có giá trị $m/z$ lớn nhất giúp xác định phân tử khối $M$.",
                "Phổ hồng ngoại (IR) dùng để nhận biết sự có mặt của các nhóm chức (như $-\\text{OH}$, $\\text{C}=\\text{O}$).",
                "Các chất đồng phân luôn có cùng công thức cấu tạo nhưng khác công thức phân tử.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** Nguyên tắc chưng cất.\n"
            "- **b) Đúng:** Peak $[M^+]$ cho biết phân tử khối.\n"
            "- **c) Đúng:** Dựa vào số sóng hấp thụ đặc trưng.\n"
            "- **d) Sai:** Đồng phân có cùng công thức phân tử nhưng khác công thức cấu tạo.",
        ),
        _sa(
            "Một hợp chất hữu cơ $X$ có công thức đơn giản nhất là $\\text{CH}_2\\text{O}$. Trên phổ MS thấy peak ion phân tử $[M^+] = 60$. Số nguyên tử Carbon trong một phân tử $X$ bằng bao nhiêu?",
            ["2", "2.0", "2,0"],
            2.0,
            "$M = (12 + 2 + 16)n = 30n = 60 \\implies n = 2$ ($\\text{C}_2\\text{H}_4\\text{O}_2$), có $2$ nguyên tử C.",
        ),
    ],
    "chem-11-kntt-4": [
        _tf(
            "Xét các hydrocarbon mạch hở và hydrocarbon thơm (Arene):",
            [
                "Alkane chỉ chứa liên kết đơn ($\\sigma$) nên phản ứng đặc trưng là phản ứng thế halogen.",
                "Ethylene ($\\text{CH}_2=\\text{CH}_2$) làm mất màu dung dịch nước bromine ở điều kiện thường.",
                "Acetylene ($\\text{CH}\\equiv\\text{CH}$) phản ứng với $\\text{AgNO}_3/\\text{NH}_3$ tạo kết tủa màu vàng nhạt.",
                "Benzene ($\\text{C}_6\\text{H}_6$) dễ dàng làm mất màu dung dịch $\\text{Br}_2$ ở điều kiện thường không cần xúc tác.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** Phản ứng đặc trưng của alkane.\n"
            "- **b) Đúng:** Phản ứng cộng $\\text{Br}_2$ vào nối đôi $\\text{C}=\\text{C}$.\n"
            "- **c) Đúng:** Tạo $\\text{Ag}-\\text{C}\\equiv\\text{C}-\\text{Ag}\\downarrow$.\n"
            "- **d) Sai:** Benzene có hệ vòng thơm bền nên không làm mất màu nước bromine ở điều kiện thường.",
        ),
        _sa(
            "Đốt cháy hoàn toàn $0{,}2\\text{ mol}$ một alkene thu được $0{,}6\\text{ mol}$ khí $\\text{CO}_2$. Phân tử khối của alkene đó bằng bao nhiêu ($\\text{C} = 12, \\text{H} = 1$)?",
            ["42", "42.0", "42,0"],
            42.0,
            "Số nguyên tử C là $n = \\frac{0{,}6}{0{,}2} = 3 \\implies \\text{C}_3\\text{H}_6$ có $M = 3\\cdot 12 + 6 = 42$.",
            unit="g/mol",
        ),
    ],
    "chem-11-ctst-4": [
        _tf(
            "Xét tính chất hóa học của Alcohol, Phenol, Aldehyde và Carboxylic acid:",
            [
                "Ethanol ($\\text{C}_2\\text{H}_5\\text{OH}$) tác dụng với kim loại $\\text{Na}$ giải phóng khí $\\text{H}_2$.",
                "Phenol ($\\text{C}_6\\text{H}_5\\text{OH}$) tạo kết tủa trắng với nước bromine ngay ở điều kiện thường.",
                "Acetaldehyde ($\\text{CH}_3\\text{CHO}$) tham gia phản ứng tráng bạc với thuốc thử Tollens.",
                "Acetic acid ($\\text{CH}_3\\text{COOH}$) có tính acid yếu hơn phenol.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** $2\\text{C}_2\\text{H}_5\\text{OH} + 2\\text{Na} \\to 2\\text{C}_2\\text{H}_5\\text{ONa} + \\text{H}_2$.\n"
            "- **b) Đúng:** Tạo 2,4,6-tribromophenol kết tủa trắng.\n"
            "- **c) Đúng:** Nhóm $-\\text{CHO}$ bị oxi hóa bởi $[\\text{Ag(NH}_3)_2]^+$.\n"
            "- **d) Sai:** Acetic acid đẩy được $\\text{CO}_2$ từ muối carbonate, mạnh hơn phenol rất nhiều.",
        ),
        _sa(
            "Cho $4{,}4\\text{ gam}$ ethanal ($\\text{CH}_3\\text{CHO}$, $M = 44$) tác dụng hoàn toàn với lượng dư dung dịch $\\text{AgNO}_3/\\text{NH}_3$. Khối lượng bạc ($\\text{Ag}$, $M = 108$) thu được bằng bao nhiêu gam?",
            ["21,6", "21.6"],
            21.6,
            "$n_{\\text{CH}_3\\text{CHO}} = \\frac{4{,}4}{44} = 0{,}1\\text{ mol} \\implies n_{\\text{Ag}} = 0{,}2\\text{ mol} \\implies m_{\\text{Ag}} = 0{,}2 \\times 108 = 21{,}6\\text{ g}$.",
            unit="g",
        ),
    ],
    # --- Hóa 12 (6 bài) ---
    "chem-12-kntt-1": [
        _tf(
            "Xét tính chất của Ester và Chất béo (Lipid):",
            [
                "Ester no, đơn chức, mạch hở có công thức chung là $\\text{C}_n\\text{H}_{2n}\\text{O}_2$ ($n \\ge 2$).",
                "Phản ứng thủy phân ester trong môi trường kiềm (xà phòng hóa) là phản ứng một chiều.",
                "Chất béo lỏng (dầu thực vật) chứa nhiều gốc acid béo không no.",
                "Đun nóng ethyl acetate với dung dịch $\\text{NaOH}$ thu được sản phẩm gồm muối sodium formate và methanol.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** Công thức phân tử ester no đơn chức mạch hở.\n"
            "- **b) Đúng:** Phản ứng xà phòng hóa xảy ra hoàn toàn theo một chiều.\n"
            "- **c) Đúng:** Các nối đôi $\\text{C}=\\text{C}$ làm nhiệt độ nóng chảy thấp.\n"
            "- **d) Sai:** Sản phẩm là sodium acetate ($\\text{CH}_3\\text{COONa}$) và ethanol ($\\text{C}_2\\text{H}_5\\text{OH}$).",
        ),
        _sa(
            "Đun nóng $7{,}4\\text{ gam}$ methyl acetate ($\\text{CH}_3\\text{COOCH}_3$, $M = 74$) với lượng dư dung dịch $\\text{NaOH}$. Khối lượng muối $\\text{CH}_3\\text{COONa}$ ($M = 82$) thu được bằng bao nhiêu gam?",
            ["8,2", "8.2"],
            8.2,
            "$n_{\\text{ester}} = \\frac{7{,}4}{74} = 0{,}1\\text{ mol} \\implies m_{\\text{muối}} = 0{,}1 \\times 82 = 8{,}2\\text{ g}$.",
            unit="g",
        ),
    ],
    "chem-12-kntt-2": [
        _tf(
            "Xét tính chất hóa học của các Carbohydrate tiêu biểu:",
            [
                "Glucose và fructose đều hòa tan $\\text{Cu(OH)}_2$ ở nhiệt độ thường tạo dung dịch xanh lam.",
                "Saccharose không có nhóm $-\\text{CHO}$ tự do nên không tham gia phản ứng tráng bạc.",
                "Thủy phân hoàn toàn tinh bột hoặc cellulose đều thu được sản phẩm cuối cùng là glucose.",
                "Cellulose tan tốt trong nước lạnh và làm xanh tím dung dịch iodine.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** Đều có nhiều nhóm $-\\text{OH}$ kề nhau.\n"
            "- **b) Đúng:** Saccharose không còn nhóm hemiacetal mở vòng.\n"
            "- **c) Đúng:** Đều cấu tạo từ các gốc $\\text{C}_6\\text{H}_{10}\\text{O}_5$ của glucose.\n"
            "- **d) Sai:** Cellulose không tan trong nước và không tạo phức xanh tím với $\\text{I}_2$.",
        ),
        _sa(
            "Thủy phân hoàn toàn $34{,}2\\text{ gam}$ saccharose ($M = 342$) trong môi trường acid. Khối lượng glucose ($M = 180$) thu được bằng bao nhiêu gam?",
            ["18", "18.0", "18,0"],
            18.0,
            "$n_{\\text{saccharose}} = 0{,}1\\text{ mol} \\implies n_{\\text{glucose}} = 0{,}1\\text{ mol} \\implies m = 0{,}1 \\times 180 = 18\\text{ g}$.",
            unit="g",
        ),
    ],
    "chem-12-ctst-3": [
        _tf(
            "Xét tính chất của Amine, Amino acid, Peptide và Protein:",
            [
                "Aniline ($\\text{C}_6\\text{H}_5\\text{NH}_2$) tác dụng với nước bromine tạo kết tủa trắng 2,4,6-tribromoaniline.",
                "Amino acid là hợp chất lưỡng tính, tác dụng được với cả dung dịch acid mạnh và base mạnh.",
                "Dung dịch lòng trắng trứng (protein) đông tụ khi đun nóng và cho phản ứng màu biuret tím với $\\text{Cu(OH)}_2/\\text{OH}^-$.",
                "Dung dịch aniline làm giấy quỳ tím chuyển sang màu xanh đậm.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** Phản ứng đặc trưng nhận biết aniline.\n"
            "- **b) Đúng:** Chứa đồng thời nhóm $-\\text{NH}_2$ (base) và $-\\text{COOH}$ (acid).\n"
            "- **c) Đúng:** Tính chất đặc trưng của polypeptide và protein.\n"
            "- **d) Sai:** Aniline có tính base rất yếu, không làm đổi màu quỳ tím.",
        ),
        _sa(
            "Cho $8{,}9\\text{ gam}$ alanine ($\\text{CH}_3\\text{CH(NH}_2)\\text{COOH}$, $M = 89$) tác dụng vừa đủ với dung dịch $\\text{NaOH}\\;0{,}5\\text{ M}$. Thể tích dung dịch $\\text{NaOH}$ đã dùng bằng bao nhiêu $\\text{mL}$?",
            ["200", "200.0", "200,0"],
            200.0,
            "$n_{\\text{Ala}} = \\frac{8{,}9}{89} = 0{,}1\\text{ mol} = n_{\\text{NaOH}} \\implies V = \\frac{0{,}1}{0{,}5} = 0{,}2\\text{ L} = 200\\text{ mL}$.",
            unit="mL",
        ),
    ],
    "chem-12-kntt-3": [
        _tf(
            "Xét đại cương Polymer và các vật liệu polymer thông dụng:",
            [
                "Polyethylene (PE) và Poly(vinyl chloride) (PVC) được điều chế bằng phản ứng trùng hợp.",
                "Nylon-6,6 thuộc loại tơ tổng hợp polyamide được điều chế bằng phản ứng trùng ngưng.",
                "Cao su thiên nhiên là polymer của isoprene có cấu hình cis-1,4-polyisoprene.",
                "Tơ visco và tơ cellulose acetate thuộc loại tơ tổng hợp hoàn toàn.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** Đều đi từ monomer có liên kết đôi $\\text{C}=\\text{C}$.\n"
            "- **b) Đúng:** Trùng ngưng hexamethylenediamine và adipic acid.\n"
            "- **c) Đúng:** Cấu tạo mạch cao su thiên nhiên.\n"
            "- **d) Sai:** Đây là các tơ bán tổng hợp (tơ nhân tạo) xuất phát từ cellulose tự nhiên.",
        ),
        _sa(
            "Phân tử khối trung bình của một mẫu polyethylene (PE, $-\\text{CH}_2-\\text{CH}_2-$) là $42\\,000$. Hệ số trùng hợp $n$ của mẫu polymer đó bằng bao nhiêu?",
            ["1500", "1500.0"],
            1500.0,
            "Mắt xích $\\text{C}_2\\text{H}_4$ có $M = 28 \\implies n = \\frac{42\\,000}{28} = 1500$.",
        ),
    ],
    "chem-12-kntt-4": [
        _tf(
            "Xét Pin điện hóa Galvani $\\text{Zn} - \\text{Cu}$ với $E^\\circ_{\\text{Zn}^{2+}/\\text{Zn}} = -0{,}76\\text{ V}$ và $E^\\circ_{\\text{Cu}^{2+}/\\text{Cu}} = +0{,}34\\text{ V}$:",
            [
                "Thanh kẽm ($\\text{Zn}$) đóng vai trò là cực âm (anode), nơi xảy ra quá trình oxi hóa $\\text{Zn}$.",
                "Tại cực dương (cathode), ion $\\text{Cu}^{2+}$ bị khử thành kim loại $\\text{Cu}$ bám lên điện cực đồng.",
                "Suất điện động chuẩn của pin Galvani $\\text{Zn} - \\text{Cu}$ bằng $1{,}10\\text{ V}$.",
                "Ở mạch ngoài, dòng electron dịch chuyển từ cực đồng ($\\text{Cu}$) sang cực kẽm ($\\text{Zn}$).",
            ],
            [True, True, True, False],
            "- **a) Đúng:** Kim loại hoạt động mạnh hơn là anode.\n"
            "- **b) Đúng:** $\\text{Cu}^{2+} + 2e \\to \\text{Cu}$.\n"
            "- **c) Đúng:** $E^\\circ_{\\text{pin}} = 0{,}34 - (-0{,}76) = 1{,}10\\text{ V}$.\n"
            "- **d) Sai:** Electron di chuyển từ anode ($\\text{Zn}$) sang cathode ($\\text{Cu}$).",
        ),
        _sa(
            "Điện phân dung dịch $\\text{AgNO}_3$ với điện cực trơ bằng dòng điện $I = 1{,}93\\text{ A}$ trong thời gian $t = 500\\text{ s}$ ($F = 96\\,500$, $M_{\\text{Ag}} = 108$). Khối lượng bạc bám vào cathode bằng bao nhiêu gam?",
            ["1,08", "1.08"],
            1.08,
            "$n_e = \\frac{It}{F} = \\frac{1{,}93 \\times 500}{96\\,500} = 0{,}01\\text{ mol} \\implies m_{\\text{Ag}} = 0{,}01 \\times 108 = 1{,}08\\text{ g}$.",
            unit="g",
        ),
    ],
    "chem-12-cd-4": [
        _tf(
            "Xét tính chất chung của kim loại, ăn mòn kim loại và sơ lược phức chất:",
            [
                "Tính chất vật lí chung của kim loại (dẫn điện, dẫn nhiệt, dẻo, ánh kim) do các electron tự do gây ra.",
                "Để bảo vệ vỏ tàu biển bằng thép khỏi ăn mòn điện hóa, người ta gắn các tấm kẽm ($\\text{Zn}$) làm anode hi sinh.",
                "Nhôm ($\\text{Al}$) bền trong không khí nhờ có lớp màng oxide $\\text{Al}_2\\text{O}_3$ rất mỏng và bền bảo vệ.",
                "Phương pháp điện phân dung dịch được dùng để điều chế kim loại kiềm như $\\text{Na}, \\text{K}$.",
            ],
            [True, True, True, False],
            "- **a) Đúng:** Mô hình mạng tinh thể kim loại.\n"
            "- **b) Đúng:** $\\text{Zn}$ bị oxi hóa thay cho $\\text{Fe}$.\n"
            "- **c) Đúng:** Lớp $\\text{Al}_2\\text{O}_3$ ngăn oxi hóa tiếp diễn.\n"
            "- **d) Sai:** Kim loại mạnh ($\\text{Na}, \\text{K}, \\text{Mg}, \\text{Al}$) phải điều chế bằng **điện phân nóng chảy**.",
        ),
        _sa(
            "Trong phức chất bát diện $[\\text{Fe(CN)}_6]^{4-}$, số phối tử liên kết với nguyên tử trung tâm $\\text{Fe}^{2+}$ bằng bao nhiêu?",
            ["6", "6.0", "6,0"],
            6.0,
            "Có $6$ phối tử $\\text{CN}^-$ bao quanh ion trung tâm $\\text{Fe}^{2+}$ (số phối trí $= 6$).",
        ),
    ],
}

GDPT2018_LESSON_QUIZZES: Dict[str, List[Dict[str, Any]]] = {
    **_PHYSICS_QUIZZES,
    **_MATH_QUIZZES,
    **_CHEMISTRY_QUIZZES,
}
