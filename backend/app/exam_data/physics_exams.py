"""GDPT 2018 Vật lí mock exams (Grades 10, 11, 12)."""

PHYSICS_EXAMS = [
    # =========================================================================
    # 1. VẬT LÍ 12 — ĐỀ THI THỬ TỐT NGHIỆP THPT 2026 (CHUẨN GDPT 2018)
    # =========================================================================
    {
        "id": "exam-phys-12-thptqg-2026-01",
        "slug": "thptqg-vat-li-2026-de-01",
        "title": "Đề thi thử Tốt nghiệp THPT 2026 — Môn Vật Lí (Đề số 01)",
        "description": (
            "Đề thi thử chuẩn cấu trúc GDPT 2018 gồm đủ 3 phần: Trắc nghiệm 4 lựa chọn (18 câu), "
            "Đúng/Sai 4 ý a-b-c-d (4 câu) và Trả lời ngắn (6 câu), bao phủ Vật lí nhiệt, Khí lí tưởng, "
            "Từ trường – Cảm ứng điện từ và Vật lí hạt nhân."
        ),
        "subject_id": "physics",
        "grade": 12,
        "exam_type": "thptqg",
        "duration_minutes": 50,
        "total_points": 10.0,
        "is_published": True,
        "questions": [
            # --- PHẦN I: TRẮC NGHIỆM (18 câu x 0.25 = 4.5đ) ---
            {
                "id": "p12-01-q01",
                "sort_order": 1,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương I: Vật lí nhiệt",
                "difficulty": "easy",
                "prompt_markdown": "Theo mô hình động học phân tử, ở cùng một trạng thái nhiệt độ, chuyển động nhiệt của các phân tử chất khí có đặc điểm nào sau đây?",
                "options_json": [
                    "Các phân tử đứng yên tại vị trí cân bằng cố định.",
                    "Các phân tử chuyển động hỗn loạn không ngừng theo mọi phương.",
                    "Các phân tử chỉ dao động quanh vị trí cân bằng xác định.",
                    "Lực tương tác giữa các phân tử rất lớn giữ chúng sát nhau.",
                ],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "Ở thể khí, khoảng cách giữa các phân tử rất lớn so với kích thước của chúng, lực liên kết rất yếu nên các phân tử chuyển động hỗn loạn không ngừng.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "p12-01-q02",
                "sort_order": 2,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương I: Vật lí nhiệt",
                "difficulty": "easy",
                "prompt_markdown": "Trong hệ thức của Định luật I Nhiệt động lực học $\\Delta U = A + Q$, quy ước dấu nào ứng với quá trình hệ **nhận nhiệt lượng** và **thực hiện công** ra bên ngoài?",
                "options_json": [
                    "$Q > 0$ và $A > 0$",
                    "$Q < 0$ và $A > 0$",
                    "$Q > 0$ và $A < 0$",
                    "$Q < 0$ và $A < 0$",
                ],
                "correct_answer_json": {"index": 2},
                "points": 0.25,
                "explanation_markdown": "Theo quy ước SGK GDPT 2018: hệ nhận nhiệt $Q > 0$, truyền nhiệt $Q < 0$; hệ nhận công $A > 0$, thực hiện công $A < 0$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "p12-01-q03",
                "sort_order": 3,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương I: Vật lí nhiệt",
                "difficulty": "medium",
                "prompt_markdown": "Cần cung cấp nhiệt lượng bao nhiêu để làm nóng chảy hoàn toàn $2\\text{ kg}$ nước đá ở $0^\\circ\\text{C}$? Biết nhiệt nóng chảy riêng của nước đá là $\\lambda = 3{,}34 \\times 10^5\\text{ J/kg}$.",
                "options_json": [
                    "$1{,}67 \\times 10^5\\text{ J}$",
                    "$6{,}68 \\times 10^5\\text{ J}$",
                    "$3{,}34 \\times 10^5\\text{ J}$",
                    "$6{,}68 \\times 10^4\\text{ J}$",
                ],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "$Q = \\lambda m = 3{,}34 \\times 10^5 \\times 2 = 6{,}68 \\times 10^5\\text{ J}$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "p12-01-q04",
                "sort_order": 4,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương II: Khí lí tưởng",
                "difficulty": "easy",
                "prompt_markdown": "Trong quá trình đẳng nhiệt của một lượng khí lí tưởng xác định, đại lượng nào sau đây tỉ lệ nghịch với thể tích $V$?",
                "options_json": ["Nhiệt độ tuyệt đối $T$", "Áp suất $p$", "Số mol khí $n$", "Khối lượng khí $m$"],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "Theo định luật Boyle, khi nhiệt độ không đổi thì $pV = \\text{hằng số}$, tức $p$ tỉ lệ nghịch với $V$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "p12-01-q05",
                "sort_order": 5,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương II: Khí lí tưởng",
                "difficulty": "medium",
                "prompt_markdown": "Một lượng khí lí tưởng có áp suất $1{,}5\\text{ atm}$ ở nhiệt độ $27^\\circ\\text{C}$. Đun nóng đẳng tích lượng khí đó lên tới $127^\\circ\\text{C}$ thì áp suất mới của khí là:",
                "options_json": ["$2{,}0\\text{ atm}$", "$3{,}0\\text{ atm}$", "$7{,}0\\text{ atm}$", "$1{,}125\\text{ atm}$"],
                "correct_answer_json": {"index": 0},
                "points": 0.25,
                "explanation_markdown": (
                    "Đổi sang Kelvin: $T_1 = 27 + 273 = 300\\text{ K}$, $T_2 = 127 + 273 = 400\\text{ K}$. "
                    "Quá trình đẳng tích: $\\frac{p_1}{T_1} = \\frac{p_2}{T_2} \\implies p_2 = 1{,}5 \\cdot \\frac{400}{300} = 2{,}0\\text{ atm}$."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "p12-01-q06",
                "sort_order": 6,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương II: Khí lí tưởng",
                "difficulty": "medium",
                "prompt_markdown": "Theo thuyết động học phân tử chất khí, động năng tịnh tiến trung bình của phân tử khí lí tưởng chỉ phụ thuộc vào:",
                "options_json": ["Áp suất chất khí", "Thể tích bình chứa", "Nhiệt độ tuyệt đối $T$", "Bản chất hóa học của khí"],
                "correct_answer_json": {"index": 2},
                "points": 0.25,
                "explanation_markdown": "$\\overline{E_\\text{đ}} = \\frac{3}{2} k_B T$, chỉ phụ thuộc vào nhiệt độ tuyệt đối $T$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "p12-01-q07",
                "sort_order": 7,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương III: Từ trường & Cảm ứng điện từ",
                "difficulty": "easy",
                "prompt_markdown": "Một đoạn dây dẫn thẳng dài $l$ mang dòng điện cường độ $I$ đặt trong từ trường đều có cảm ứng từ $B$ hợp với dây dẫn một góc $\\alpha$. Độ lớn lực từ tác dụng lên đoạn dây dẫn là:",
                "options_json": [
                    "$F = BIl\\cos\\alpha$",
                    "$F = BIl\\sin\\alpha$",
                    "$F = BIl\\tan\\alpha$",
                    "$F = \\frac{BI}{l}\\sin\\alpha$",
                ],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "Công thức lực Ampe: $F = BIl\\sin\\alpha$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "p12-01-q08",
                "sort_order": 8,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương III: Từ trường & Cảm ứng điện từ",
                "difficulty": "easy",
                "prompt_markdown": "Dòng điện xoay chiều có biểu thức $i = 4\\cos(100\\pi t)\\;(\\text{A})$. Cường độ dòng điện hiệu dụng bằng:",
                "options_json": ["$4\\text{ A}$", "$2\\text{ A}$", "$2\\sqrt{2}\\text{ A}$", "$4\\sqrt{2}\\text{ A}$"],
                "correct_answer_json": {"index": 2},
                "points": 0.25,
                "explanation_markdown": "$I = \\frac{I_0}{\\sqrt{2}} = \\frac{4}{\\sqrt{2}} = 2\\sqrt{2}\\text{ A}$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "p12-01-q09",
                "sort_order": 9,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương III: Từ trường & Cảm ứng điện từ",
                "difficulty": "medium",
                "prompt_markdown": "Một máy biến áp lí tưởng có số vòng dây cuộn sơ cấp $N_1 = 1000$ vòng và thứ cấp $N_2 = 250$ vòng. Đặt vào hai đầu cuộn sơ cấp điện áp xoay chiều có giá trị hiệu dụng $U_1 = 220\\text{ V}$ thì điện áp hiệu dụng hai đầu cuộn thứ cấp để hở là:",
                "options_json": ["$880\\text{ V}$", "$55\\text{ V}$", "$110\\text{ V}$", "$440\\text{ V}$"],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "$\\frac{U_2}{U_1} = \\frac{N_2}{N_1} \\implies U_2 = 220 \\cdot \\frac{250}{1000} = 55\\text{ V}$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "p12-01-q10",
                "sort_order": 10,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương IV: Vật lí hạt nhân",
                "difficulty": "easy",
                "prompt_markdown": "Hạt nhân ${}_{92}^{235}\\text{U}$ có số neutron bằng bao nhiêu?",
                "options_json": ["$92$", "$235$", "$143$", "$327$"],
                "correct_answer_json": {"index": 2},
                "points": 0.25,
                "explanation_markdown": "Số neutron $N = A - Z = 235 - 92 = 143$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "p12-01-q11",
                "sort_order": 11,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương IV: Vật lí hạt nhân",
                "difficulty": "easy",
                "prompt_markdown": "Trong các tia phóng xạ $\\alpha, \\beta^-, \\beta^+, \\gamma$, tia nào **không** bị lệch trong điện trường và từ trường?",
                "options_json": ["Tia $\\alpha$", "Tia $\\beta^-$", "Tia $\\beta^+$", "Tia $\\gamma$"],
                "correct_answer_json": {"index": 3},
                "points": 0.25,
                "explanation_markdown": "Tia $\\gamma$ là sóng điện từ có bước sóng rất ngắn, không mang điện tích nên không bị lệch trong điện trường và từ trường.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "p12-01-q12",
                "sort_order": 12,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương IV: Vật lí hạt nhân",
                "difficulty": "medium",
                "prompt_markdown": "Một chất phóng xạ có chu kì bán rã $T = 10$ ngày. Sau thời gian $t = 30$ ngày, phần trăm số hạt nhân ban đầu **còn lại** chưa bị phân rã là:",
                "options_json": ["$25\\%$", "$12{,}5\\%$", "$87{,}5\\%$", "$6{,}25\\%$"],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "$\\frac{N}{N_0} = 2^{-t/T} = 2^{-30/10} = 2^{-3} = \\frac{1}{8} = 12{,}5\\%$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "p12-01-mc13",
                "sort_order": 13,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương I: Vật lí nhiệt",
                "difficulty": "easy",
                "prompt_markdown": "Trong thang nhiệt độ Kelvin, nhiệt độ của nước tinh khiết đang tan ở áp suất tiêu chuẩn $1\\text{ atm}$ ($0^\\circ\\text{C}$) bằng bao nhiêu?",
                "options_json": ["$0\\text{ K}$", "$100\\text{ K}$", "$273\\text{ K}$", "$373\\text{ K}$"],
                "correct_answer_json": {"index": 2},
                "points": 0.25,
                "explanation_markdown": "Mối liên hệ giữa hai thang nhiệt độ: $T(\\text{K}) = t(^\\circ\\text{C}) + 273$, nên $0^\\circ\\text{C}$ ứng với $273\\text{ K}$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "p12-01-mc14",
                "sort_order": 14,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương I: Vật lí nhiệt",
                "difficulty": "easy",
                "prompt_markdown": "Nhiệt hóa hơi riêng $L$ của một chất lỏng được xác định bằng nhiệt lượng cần thiết để làm hóa hơi hoàn toàn:",
                "options_json": [
                    "$1\\text{ mol}$ chất lỏng đó ở nhiệt độ bất kì.",
                    "$1\\text{ kg}$ chất lỏng đó ở nhiệt độ sôi không đổi.",
                    "$1\\text{ lít}$ chất lỏng đó tăng thêm $1^\\circ\\text{C}$.",
                    "$1\\text{ gam}$ chất rắn chuyển sang thể lỏng.",
                ],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "Nhiệt hóa hơi riêng là nhiệt lượng cần cung cấp để $1\\text{ kg}$ chất lỏng chuyển hoàn toàn sang thể khí ở nhiệt độ sôi không đổi.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "p12-01-mc15",
                "sort_order": 15,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương II: Khí lí tưởng",
                "difficulty": "easy",
                "prompt_markdown": "Phương trình Clapeyron (phương trình trạng thái của $n$ mol khí lí tưởng) có dạng nào sau đây?",
                "options_json": ["$pV = nRT$", "$\\frac{p}{V} = nRT$", "$pT = nRV$", "$pV = \\frac{nR}{T}$"],
                "correct_answer_json": {"index": 0},
                "points": 0.25,
                "explanation_markdown": "Phương trình trạng thái Clapeyron cho $n$ mol khí lí tưởng là $pV = nRT$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "p12-01-mc16",
                "sort_order": 16,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương III: Từ trường & Cảm ứng điện từ",
                "difficulty": "easy",
                "prompt_markdown": "Đơn vị đo của từ thông $\\Phi$ trong hệ đo lường quốc tế SI là:",
                "options_json": ["Tesla ($\\text{T}$)", "Weber ($\\text{Wb}$)", "Volt ($\\text{V}$)", "Henry ($\\text{H}$)"],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "Từ thông $\\Phi = BS\\cos\\alpha$ có đơn vị là Weber ($\\text{Wb} = \\text{T}\\cdot\\text{m}^2$).",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "p12-01-mc17",
                "sort_order": 17,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương III: Từ trường & Cảm ứng điện từ",
                "difficulty": "medium",
                "prompt_markdown": "Theo định luật Lenz, dòng điện cảm ứng xuất hiện trong mạch kín có chiều sao cho từ trường do nó sinh ra có tác dụng:",
                "options_json": [
                    "Cùng chiều với từ trường ngoài trong mọi trường hợp.",
                    "Chống lại sự biến thiên từ thông ban đầu qua mạch kín.",
                    "Triệt tiêu hoàn toàn từ trường Trái Đất.",
                    "Làm tăng điện trở của mạch kín.",
                ],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "Định luật Lenz phát biểu rằng dòng điện cảm ứng có chiều sao cho từ trường cảm ứng chống lại sự biến thiên từ thông đã sinh ra nó.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "p12-01-mc18",
                "sort_order": 18,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương IV: Vật lí hạt nhân",
                "difficulty": "easy",
                "prompt_markdown": "Phản ứng nhiệt hạch là quá trình:",
                "options_json": [
                    "Một hạt nhân rất nặng vỡ thành hai hạt nhân trung bình.",
                    "Tổng hợp hai hạt nhân rất nhẹ thành một hạt nhân nặng hơn ở nhiệt độ rất cao.",
                    "Hạt nhân tự phát ra tia $\\gamma$ mà không thay đổi số khối.",
                    "Electron kết hợp với proton tạo thành nguyên tử hydrogen.",
                ],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "Phản ứng nhiệt hạch là sự kết hợp các hạt nhân nhẹ (như đồng vị hydrogen) thành hạt nhân nặng hơn (như helium) kèm tỏa năng lượng lớn.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            # --- PHẦN II: ĐÚNG / SAI (4 câu x 1.0 = 4.0đ) ---
            {
                "id": "p12-01-q13",
                "sort_order": 19,
                "question_type": "true_false",
                "part_number": 2,
                "chapter": "Chương I: Vật lí nhiệt",
                "difficulty": "medium",
                "prompt_markdown": (
                    "Dùng một ấm điện có công suất tỏa nhiệt hữu ích $1000\\text{ W}$ để đun $2\\text{ kg}$ nước từ $20^\\circ\\text{C}$ lên đến $100^\\circ\\text{C}$. "
                    "Biết nhiệt dung riêng của nước là $c = 4200\\text{ J/(kg}\\cdot\\text{K)}$."
                ),
                "options_json": [
                    "Nhiệt độ tăng thêm của nước theo thang Kelvin là $\\Delta T = 80\\text{ K}$.",
                    "Nhiệt lượng mà nước thu vào để đạt tới $100^\\circ\\text{C}$ là $672\\text{ kJ}$.",
                    "Thời gian đun nước đạt $100^\\circ\\text{C}$ là $672\\text{ s}$.",
                    "Trong quá trình đun, nội năng của nước giảm đi do nước tỏa nhiệt.",
                ],
                "correct_answer_json": {"values": [True, True, True, False]},
                "points": 1.0,
                "explanation_markdown": (
                    "- **a) Đúng:** Độ biến thiên nhiệt độ $\\Delta T(\\text{K}) = \\Delta t(^\\circ\\text{C}) = 100 - 20 = 80\\text{ K}$.\n"
                    "- **b) Đúng:** $Q = m c \\Delta T = 2 \\times 4200 \\times 80 = 672\\,000\\text{ J} = 672\\text{ kJ}$.\n"
                    "- **c) Đúng:** $t = \\frac{Q}{P} = \\frac{672\\,000}{1000} = 672\\text{ s}$.\n"
                    "- **d) Sai:** Nước nhận nhiệt lượng nên nội năng của nước **tăng lên**."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "p12-01-q14",
                "sort_order": 20,
                "question_type": "true_false",
                "part_number": 2,
                "chapter": "Chương II: Khí lí tưởng",
                "difficulty": "medium",
                "prompt_markdown": (
                    "Một xilanh chứa $0{,}5\\text{ mol}$ khí lí tưởng ở trạng thái $(1)$ có thể tích $V_1 = 6\\text{ lít}$ và nhiệt độ $T_1 = 300\\text{ K}$. "
                    "Biết hằng số khí $R = 8{,}31\\text{ J/(mol}\\cdot\\text{K)}$."
                ),
                "options_json": [
                    "Thể tích khí ở trạng thái $(1)$ đổi sang đơn vị chuẩn SI là $6 \\times 10^{-3}\\text{ m}^3$.",
                    "Áp suất khí ở trạng thái $(1)$ xấp xỉ $2{,}08 \\times 10^5\\text{ Pa}$.",
                    "Nếu nén đẳng nhiệt lượng khí về thể tích $V_2 = 3\\text{ lít}$ thì áp suất tăng gấp đôi.",
                    "Nếu làm nóng đẳng áp từ $300\\text{ K}$ lên $450\\text{ K}$ thì thể tích giảm xuống còn $4\\text{ lít}$.",
                ],
                "correct_answer_json": {"values": [True, True, True, False]},
                "points": 1.0,
                "explanation_markdown": (
                    "- **a) Đúng:** $1\\text{ lít} = 10^{-3}\\text{ m}^3 \\implies 6\\text{ lít} = 6\\times 10^{-3}\\text{ m}^3$.\n"
                    "- **b) Đúng:** $p_1 = \\frac{nRT_1}{V_1} = \\frac{0{,}5 \\times 8{,}31 \\times 300}{6 \\times 10^{-3}} = 207\\,750\\text{ Pa} \\approx 2{,}08 \\times 10^5\\text{ Pa}$.\n"
                    "- **c) Đúng:** Theo định luật Boyle, $V$ giảm $2$ lần thì $p$ tăng $2$ lần.\n"
                    "- **d) Sai:** Đẳng áp $V$ tỉ lệ thuận với $T$, nên $V_2 = 6 \\cdot \\frac{450}{300} = 9\\text{ lít}$ (tăng chứ không giảm)."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "p12-01-q15",
                "sort_order": 21,
                "question_type": "true_false",
                "part_number": 2,
                "chapter": "Chương III: Từ trường & Cảm ứng điện từ",
                "difficulty": "hard",
                "prompt_markdown": (
                    "Một khung dây dẫn phẳng kín có diện tích $S = 200\\text{ cm}^2$, gồm $N = 100$ vòng dây, quay đều với tốc độ góc $\\omega = 100\\pi\\text{ rad/s}$ "
                    "trong một từ trường đều có cảm ứng từ $B = 0{,}2\\text{ T}$ (trục quay vuông góc với $\\vec{B}$)."
                ),
                "options_json": [
                    "Từ thông cực đại qua một vòng dây là $\\Phi_{01} = 4\\times 10^{-3}\\text{ Wb}$.",
                    "Suất điện động cực đại cảm ứng trong khung dây bằng $40\\pi\\text{ V}$.",
                    "Tần số của suất điện động xoay chiều tạo ra là $50\\text{ Hz}$.",
                    "Tại thời điểm mặt phẳng khung dây song song với các đường sức từ, từ thông qua khung đạt giá trị cực đại.",
                ],
                "correct_answer_json": {"values": [True, True, True, False]},
                "points": 1.0,
                "explanation_markdown": (
                    "- **a) Đúng:** $\\Phi_{01} = BS = 0{,}2 \\times 200\\times 10^{-4} = 4\\times 10^{-3}\\text{ Wb}$.\n"
                    "- **b) Đúng:** $E_0 = NBS\\omega = 100 \\times 0{,}2 \\times 0{,}02 \\times 100\\pi = 40\\pi\\text{ V}$.\n"
                    "- **c) Đúng:** $f = \\frac{\\omega}{2\\pi} = \\frac{100\\pi}{2\\pi} = 50\\text{ Hz}$.\n"
                    "- **d) Sai:** Khi mặt phẳng khung song song với $\\vec{B}$, pháp tuyến $\\vec{n} \\perp \\vec{B}$ nên $\\Phi = 0$ (cực tiểu về độ lớn), còn suất điện động đạt cực đại."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "p12-01-q16",
                "sort_order": 22,
                "question_type": "true_false",
                "part_number": 2,
                "chapter": "Chương IV: Vật lí hạt nhân",
                "difficulty": "medium",
                "prompt_markdown": (
                    "Xét phản ứng phân hạch hạt nhân ${}_{92}^{235}\\text{U}$: "
                    "${}_{0}^{1}\\text{n} + {}_{92}^{235}\\text{U} \\rightarrow {}_{56}^{141}\\text{Ba} + {}_{36}^{92}\\text{Kr} + k\\,{}_{0}^{1}\\text{n}$. "
                    "Cho biết độ hụt khối của các hạt nhân lần lượt là $\\Delta m_{\\text{U}} = 1{,}915\\text{ amu}$, $\\Delta m_{\\text{Ba}} = 1{,}265\\text{ amu}$, $\\Delta m_{\\text{Kr}} = 0{,}845\\text{ amu}$ và $1\\text{ amu}\\cdot c^2 \\approx 931{,}5\\text{ MeV}$."
                ),
                "options_json": [
                    "Số hạt neutron sinh ra trong phản ứng là $k = 3$.",
                    "Đây là phản ứng hạt nhân tỏa năng lượng.",
                    "Tổng độ hụt khối sau phản ứng lớn hơn trước phản ứng một lượng $0{,}195\\text{ amu}$.",
                    "Năng lượng tỏa ra của một phản ứng phân hạch này nhỏ hơn $150\\text{ MeV}$.",
                ],
                "correct_answer_json": {"values": [True, True, True, False]},
                "points": 1.0,
                "explanation_markdown": (
                    "- **a) Đúng:** Bảo toàn số khối: $1 + 235 = 141 + 92 + k \\implies k = 3$.\n"
                    "- **b) Đúng:** Phản ứng phân hạch luôn tỏa năng lượng.\n"
                    "- **c) Đúng:** $\\Delta m_{\\text{sau}} - \\Delta m_{\\text{trước}} = (1{,}265 + 0{,}845) - 1{,}915 = 0{,}195\\text{ amu}$.\n"
                    "- **d) Sai:** $\\Delta E = 0{,}195 \\times 931{,}5 \\approx 181{,}6\\text{ MeV} > 150\\text{ MeV}$."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            # --- PHẦN III: TRẢ LỜI NGẮN (6 câu x 0.25 = 1.5đ) ---
            {
                "id": "p12-01-q17",
                "sort_order": 23,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương I: Vật lí nhiệt",
                "difficulty": "medium",
                "prompt_markdown": (
                    "Một khối khí nhận nhiệt lượng $Q = 150\\text{ J}$ đồng thời giãn nở và thực hiện một công có độ lớn $60\\text{ J}$ đẩy pít-tông. "
                    "Độ biến thiên nội năng $\\Delta U$ của khối khí bằng bao nhiêu Joule?"
                ),
                "options_json": {"unit": "J", "placeholder": "Nhập số (VD: 90)"},
                "correct_answer_json": {
                    "accepted": ["90", "90.0", "90,0"],
                    "numeric_value": 90.0,
                    "tolerance": 0.01,
                },
                "points": 0.25,
                "explanation_markdown": (
                    "Khí nhận nhiệt $\\implies Q = +150\\text{ J}$; khí thực hiện công $\\implies A = -60\\text{ J}$. "
                    "Theo định luật I NĐLH: $\\Delta U = A + Q = -60 + 150 = 90\\text{ J}$."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "p12-01-q18",
                "sort_order": 24,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương II: Khí lí tưởng",
                "difficulty": "medium",
                "prompt_markdown": (
                    "Một bình kín có thể tích không đổi chứa khí lí tưởng ở áp suất $1{,}2\\text{ atm}$ và nhiệt độ $27^\\circ\\text{C}$. "
                    "Nếu áp suất trong bình tăng lên tới $1{,}8\\text{ atm}$ thì nhiệt độ của khí khi đó bằng bao nhiêu $^\\circ\\text{C}$?"
                ),
                "options_json": {"unit": "°C", "placeholder": "Nhập nhiệt độ (VD: 177)"},
                "correct_answer_json": {
                    "accepted": ["177", "177.0", "177,0"],
                    "numeric_value": 177.0,
                    "tolerance": 0.1,
                },
                "points": 0.25,
                "explanation_markdown": (
                    "$T_1 = 27 + 273 = 300\\text{ K}$. Theo định luật Charles (đẳng tích): "
                    "$T_2 = T_1 \\frac{p_2}{p_1} = 300 \\cdot \\frac{1{,}8}{1{,}2} = 450\\text{ K}$. "
                    "Đổi ra độ C: $t_2 = 450 - 273 = 177^\\circ\\text{C}$."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "p12-01-q19",
                "sort_order": 25,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương III: Từ trường & Cảm ứng điện từ",
                "difficulty": "medium",
                "prompt_markdown": (
                    "Một vòng dây dẫn có diện tích $0{,}05\\text{ m}^2$ đặt vuông góc với đường sức của một từ trường đều. "
                    "Trong khoảng thời gian $0{,}2\\text{ s}$, cảm ứng từ $B$ tăng đều từ $0{,}1\\text{ T}$ lên $0{,}9\\text{ T}$. "
                    "Độ lớn suất điện động cảm ứng xuất hiện trong vòng dây bằng bao nhiêu Volt?"
                ),
                "options_json": {"unit": "V", "placeholder": "Nhập số thập phân (VD: 0,2)"},
                "correct_answer_json": {
                    "accepted": ["0,2", "0.2", "0.20", "0,20"],
                    "numeric_value": 0.2,
                    "tolerance": 0.01,
                },
                "points": 0.25,
                "explanation_markdown": (
                    "$|e_c| = \\left|\\frac{\\Delta \\Phi}{\\Delta t}\\right| = \\frac{S \\cdot |B_2 - B_1|}{\\Delta t} "
                    "= \\frac{0{,}05 \\times (0{,}9 - 0{,}1)}{0{,}2} = \\frac{0{,}04}{0{,}2} = 0{,}2\\text{ V}$."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "p12-01-q20",
                "sort_order": 26,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương IV: Vật lí hạt nhân",
                "difficulty": "hard",
                "prompt_markdown": (
                    "Một mẫu đồng vị phóng xạ có độ phóng xạ ban đầu là $H_0 = 80\\text{ kBq}$ và chu kì bán rã $T = 6\\text{ giờ}$. "
                    "Sau $18\\text{ giờ}$, độ phóng xạ của mẫu đó còn lại bao nhiêu $\\text{kBq}$?"
                ),
                "options_json": {"unit": "kBq", "placeholder": "Nhập độ phóng xạ (VD: 10)"},
                "correct_answer_json": {
                    "accepted": ["10", "10.0", "10,0"],
                    "numeric_value": 10.0,
                    "tolerance": 0.01,
                },
                "points": 0.25,
                "explanation_markdown": (
                    "$H = H_0 \\cdot 2^{-t/T} = 80 \\cdot 2^{-18/6} = 80 \\cdot 2^{-3} = \\frac{80}{8} = 10\\text{ kBq}$."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "p12-01-sa05",
                "sort_order": 27,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương II: Khí lí tưởng",
                "difficulty": "medium",
                "prompt_markdown": (
                    "Một bình kín chứa $2\\text{ mol}$ khí lí tưởng ở nhiệt độ $300\\text{ K}$ có thể tích $8{,}31\\text{ lít}$ ($8{,}31 \\times 10^{-3}\\text{ m}^3$). "
                    "Lấy $R = 8{,}31\\text{ J/(mol}\\cdot\\text{K)}$. Áp suất khí trong bình bằng bao nhiêu $\\text{kPa}$?"
                ),
                "options_json": {"unit": "kPa", "placeholder": "VD: 600"},
                "correct_answer_json": {
                    "accepted": ["600", "600.0", "600,0"],
                    "numeric_value": 600.0,
                    "tolerance": 0.5,
                },
                "points": 0.25,
                "explanation_markdown": (
                    "Từ phương trình Clapeyron $pV = nRT \\implies p = \\frac{2 \\times 8{,}31 \\times 300}{8{,}31 \\times 10^{-3}} = 600\\,000\\text{ Pa} = 600\\text{ kPa}$."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "p12-01-sa06",
                "sort_order": 28,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương IV: Vật lí hạt nhân",
                "difficulty": "hard",
                "prompt_markdown": (
                    "Hạt nhân ${}_{2}^{4}\\text{He}$ có độ hụt khối $\\Delta m = 0{,}0304\\text{ amu}$. Lấy $1\\text{ amu}\\cdot c^2 = 931{,}5\\text{ MeV}$. "
                    "Năng lượng liên kết riêng của hạt nhân ${}_{2}^{4}\\text{He}$ bằng bao nhiêu $\\text{MeV/nucleon}$ (làm tròn đến hàng phần trăm)?"
                ),
                "options_json": {"unit": "MeV/nucleon", "placeholder": "VD: 7,08"},
                "correct_answer_json": {
                    "accepted": ["7,08", "7.08"],
                    "numeric_value": 7.08,
                    "tolerance": 0.02,
                },
                "points": 0.25,
                "explanation_markdown": (
                    "$W_{\\text{lk}} = 0{,}0304 \\times 931{,}5 = 28{,}3176\\text{ MeV}$. "
                    "Năng lượng liên kết riêng $W_{\\text{lkr}} = \\frac{28{,}3176}{4} \\approx 7{,}08\\text{ MeV/nucleon}$."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
        ],
    },
    # =========================================================================
    # 2. VẬT LÍ 11 — ĐỀ THI TỔNG HỢP CUỐI NĂM (GẮN KẾT 7 LAB MÔ PHỎNG)
    # =========================================================================
    {
        "id": "exam-phys-11-final-2026-01",
        "slug": "vat-li-11-thi-thu-tong-hop-01",
        "title": "Đề thi tổng hợp Vật Lí 11 — Dao động, Sóng, Điện trường & Mạch điện",
        "description": (
            "Đề kiểm tra cuối năm Vật Lí 11 chuẩn GDPT 2018 tích hợp trực tiếp nút 'Mở Lab kiểm chứng' "
            "cho Con lắc lò xo, Giao thoa khe Young, Sóng dừng, Sóng điện từ, Tốc độ âm, Điện trường và Mạch điện DC."
        ),
        "subject_id": "physics",
        "grade": 11,
        "exam_type": "final",
        "duration_minutes": 50,
        "total_points": 10.0,
        "is_published": True,
        "questions": [
            # --- PHẦN I: TRẮC NGHIỆM (18 câu x 0.25 = 4.5đ) ---
            {
                "id": "p11-01-q01",
                "sort_order": 1,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương I: Dao động",
                "difficulty": "easy",
                "prompt_markdown": "Một vật dao động điều hòa với phương trình $x = 6\\cos(4\\pi t + \\frac{\\pi}{3})\\;(\\text{cm})$. Chu kì dao động của vật là:",
                "options_json": ["$0{,}25\\text{ s}$", "$0{,}5\\text{ s}$", "$2\\text{ s}$", "$4\\text{ s}$"],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "$T = \\frac{2\\pi}{\\omega} = \\frac{2\\pi}{4\\pi} = 0{,}5\\text{ s}$.",
                "lab_lesson_id": "phys-11-kntt-bai-01",
                "lab_sim_type": "spring_pendulum",
                "lab_preset_json": {"apparatus": "horizontal", "viewFocus": "graph", "k": 63.17, "m": 0.4, "amplitude": 0.06, "damping": False},
            },
            {
                "id": "p11-01-q02",
                "sort_order": 2,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương I: Dao động",
                "difficulty": "medium",
                "prompt_markdown": "Một con lắc lò xo gồm vật nặng $m = 0{,}4\\text{ kg}$ và lò xo có độ cứng $k = 40\\text{ N/m}$ dao động điều hòa với biên độ $A = 0{,}1\\text{ m}$. Cơ năng của con lắc bằng:",
                "options_json": ["$0{,}2\\text{ J}$", "$0{,}4\\text{ J}$", "$2{,}0\\text{ J}$", "$0{,}02\\text{ J}$"],
                "correct_answer_json": {"index": 0},
                "points": 0.25,
                "explanation_markdown": "$W = \\frac{1}{2}kA^2 = \\frac{1}{2} \\cdot 40 \\cdot (0{,}1)^2 = 0{,}2\\text{ J}$.",
                "lab_lesson_id": "phys-11-kntt-bai-05",
                "lab_sim_type": "spring_pendulum",
                "lab_preset_json": {"apparatus": "horizontal", "viewFocus": "energy", "k": 40, "m": 0.4, "amplitude": 0.1, "damping": False},
            },
            {
                "id": "p11-01-q03",
                "sort_order": 3,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương I: Dao động",
                "difficulty": "easy",
                "prompt_markdown": "Hiện tượng cộng hưởng cơ xảy ra khi nào?",
                "options_json": [
                    "Biên độ dao động giảm nhanh theo thời gian do ma sát.",
                    "Tần số của ngoại lực cưỡng bức bằng tần số dao động riêng của hệ.",
                    "Lực cản môi trường bằng không.",
                    "Vật dao động với biên độ cực tiểu.",
                ],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "Cộng hưởng cơ xảy ra khi $f_{\\text{ngoại lực}} = f_0$, làm biên độ dao động cưỡng bức đạt giá trị cực đại.",
                "lab_lesson_id": "phys-11-kntt-bai-06",
                "lab_sim_type": "spring_pendulum",
                "lab_preset_json": {"apparatus": "resonance", "k": 40, "m": 0.4, "amplitude": 0.1, "driveFreq": 1.59, "damping": True},
            },
            {
                "id": "p11-01-q04",
                "sort_order": 4,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương II: Sóng",
                "difficulty": "easy",
                "prompt_markdown": "Một sóng cơ truyền với tốc độ $v = 24\\text{ m/s}$ và tần số $f = 30\\text{ Hz}$. Bước sóng của sóng này là:",
                "options_json": ["$0{,}8\\text{ m}$", "$1{,}25\\text{ m}$", "$720\\text{ m}$", "$0{,}4\\text{ m}$"],
                "correct_answer_json": {"index": 0},
                "points": 0.25,
                "explanation_markdown": "$\\lambda = \\frac{v}{f} = \\frac{24}{30} = 0{,}8\\text{ m}$.",
                "lab_lesson_id": "phys-11-kntt-bai-08",
                "lab_sim_type": "wave_interference",
                "lab_preset_json": {"mode": "prop", "freq": 2.0, "speed": 4.0},
            },
            {
                "id": "p11-01-q05",
                "sort_order": 5,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương II: Sóng",
                "difficulty": "easy",
                "prompt_markdown": "Trong thí nghiệm Y-âng về giao thoa ánh sáng với bước sóng $\\lambda = 650\\text{ nm}$, khoảng cách hai khe $a = 1{,}0\\text{ mm}$ và khoảng cách từ hai khe đến màn $D = 2{,}0\\text{ m}$. Khoảng vân $i$ trên màn bằng:",
                "options_json": ["$0{,}65\\text{ mm}$", "$1{,}30\\text{ mm}$", "$2{,}60\\text{ mm}$", "$0{,}325\\text{ mm}$"],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "$i = \\frac{\\lambda D}{a} = \\frac{0{,}65\\text{ }\\mu\\text{m} \\times 2{,}0\\text{ m}}{1{,}0\\text{ mm}} = 1{,}30\\text{ mm}$.",
                "lab_lesson_id": "phys-11-kntt-bai-12",
                "lab_sim_type": "wave_interference",
                "lab_preset_json": {"mode": "young", "slitAMm": 1.0, "screenDM": 2.0, "lightNm": 650},
            },
            {
                "id": "p11-01-q06",
                "sort_order": 6,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương II: Sóng",
                "difficulty": "easy",
                "prompt_markdown": "Trong sóng điện từ lan truyền trong chân không, các vectơ cường độ điện trường $\\vec{E}$ và cảm ứng từ $\\vec{B}$ luôn:",
                "options_json": [
                    "Cùng phương, ngược chiều nhau.",
                    "Vuông góc với nhau và vuông góc với phương truyền sóng.",
                    "Trùng phương với phương truyền sóng.",
                    "Lệch pha nhau $\\frac{\\pi}{2}$ theo thời gian.",
                ],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "Sóng điện từ là sóng ngang: $\\vec{E}, \\vec{B}$ và vectơ vận tốc truyền sóng $\\vec{v}$ đôi một vuông góc tạo thành tam diện thuận, đồng thời $\\vec{E}$ và $\\vec{B}$ dao động cùng pha.",
                "lab_lesson_id": "phys-11-kntt-bai-11",
                "lab_sim_type": "em_wave",
                "lab_preset_json": {"viewDim": "3d", "eAmpScale": 1.0},
            },
            {
                "id": "p11-01-q07",
                "sort_order": 7,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương III: Điện trường",
                "difficulty": "easy",
                "prompt_markdown": "Hai điện tích điểm $q_1 = +4\\;\\mu\\text{C}$ và $q_2 = -4\\;\\mu\\text{C}$ đặt cách nhau $r = 20\\text{ cm}$ trong chân không ($k = 9\\times 10^9\\text{ N}\\cdot\\text{m}^2/\\text{C}^2$). Độ lớn lực tương tác giữa chúng bằng:",
                "options_json": ["$3{,}6\\text{ N}$", "$0{,}72\\text{ N}$", "$7{,}2\\text{ N}$", "$1{,}8\\text{ N}$"],
                "correct_answer_json": {"index": 0},
                "points": 0.25,
                "explanation_markdown": "$F = \\frac{k|q_1 q_2|}{r^2} = \\frac{9\\times 10^9 \\times (4\\times 10^{-6})^2}{(0{,}2)^2} = \\frac{0{,}144}{0{,}04} = 3{,}6\\text{ N}$.",
                "lab_lesson_id": "phys-11-kntt-bai-16",
                "lab_sim_type": "electric_field",
                "lab_preset_json": {"mode": "charges", "q1": 4, "q2": -4, "distanceCm": 20, "eps": 1},
            },
            {
                "id": "p11-01-q08",
                "sort_order": 8,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương III: Điện trường",
                "difficulty": "easy",
                "prompt_markdown": "Giữa hai bản kim loại phẳng song song cách nhau $d = 10\\text{ cm}$ có hiệu điện thế $U = 600\\text{ V}$. Cường độ điện trường đều giữa hai bản là:",
                "options_json": ["$60\\text{ V/m}$", "$6000\\text{ V/m}$", "$600\\text{ V/m}$", "$60\\,000\\text{ V/m}$"],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "$E = \\frac{U}{d} = \\frac{600}{0{,}10} = 6000\\text{ V/m}$.",
                "lab_lesson_id": "phys-11-kntt-bai-18",
                "lab_sim_type": "electric_field",
                "lab_preset_json": {"mode": "uniform", "U": 600, "dCm": 10},
            },
            {
                "id": "p11-01-q09",
                "sort_order": 9,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương III: Điện trường",
                "difficulty": "medium",
                "prompt_markdown": "Một tụ điện có điện dung $C = 4\\;\\mu\\text{F}$ được tích điện dưới hiệu điện thế $U = 120\\text{ V}$. Điện tích của tụ điện bằng:",
                "options_json": ["$480\\;\\mu\\text{C}$", "$30\\;\\mu\\text{C}$", "$240\\;\\mu\\text{C}$", "$4{,}8\\text{ mC}$"],
                "correct_answer_json": {"index": 0},
                "points": 0.25,
                "explanation_markdown": "$Q = C U = 4\\;\\mu\\text{F} \\times 120\\text{ V} = 480\\;\\mu\\text{C}$.",
                "lab_lesson_id": "phys-11-kntt-bai-21",
                "lab_sim_type": "electric_field",
                "lab_preset_json": {"mode": "capacitor", "c1": 4, "capU": 120},
            },
            {
                "id": "p11-01-q10",
                "sort_order": 10,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương IV: Dòng điện & Mạch điện",
                "difficulty": "easy",
                "prompt_markdown": "Một dây dẫn có dòng điện không đổi cường độ $I = 2{,}0\\text{ A}$ chạy qua trong thời gian $t = 60\\text{ s}$. Điện lượng chuyển qua tiết diện thẳng của dây dẫn là:",
                "options_json": ["$30\\text{ C}$", "$120\\text{ C}$", "$60\\text{ C}$", "$240\\text{ C}$"],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "$q = I t = 2{,}0 \\times 60 = 120\\text{ C}$.",
                "lab_lesson_id": "phys-11-kntt-bai-22",
                "lab_sim_type": "dc_circuit",
                "lab_preset_json": {"mode": "micro", "microI": 2.0, "timeSec": 60},
            },
            {
                "id": "p11-01-q11",
                "sort_order": 11,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương IV: Dòng điện & Mạch điện",
                "difficulty": "medium",
                "prompt_markdown": "Mắc điện trở $R = 4{,}5\\;\\Omega$ vào hai cực của nguồn điện có suất điện động $\\mathscr{E} = 12\\text{ V}$ và điện trở trong $r = 1{,}5\\;\\Omega$. Cường độ dòng điện trong mạch kín là:",
                "options_json": ["$2{,}0\\text{ A}$", "$2{,}67\\text{ A}$", "$8{,}0\\text{ A}$", "$1{,}5\\text{ A}$"],
                "correct_answer_json": {"index": 0},
                "points": 0.25,
                "explanation_markdown": "Theo định luật Ôm toàn mạch: $I = \\frac{\\mathscr{E}}{R + r} = \\frac{12}{4{,}5 + 1{,}5} = 2{,}0\\text{ A}$.",
                "lab_lesson_id": "phys-11-kntt-bai-24",
                "lab_sim_type": "dc_circuit",
                "lab_preset_json": {"mode": "source", "emf": 12.0, "rInt": 1.5, "rExt": 4.5},
            },
            {
                "id": "p11-01-q12",
                "sort_order": 12,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương IV: Dòng điện & Mạch điện",
                "difficulty": "medium",
                "prompt_markdown": "Trong mạch điện kín gồm nguồn điện $(\\mathscr{E}, r)$ và biến trở $R_n$, công suất tỏa nhiệt trên mạch ngoài $R_n$ đạt cực đại khi:",
                "options_json": ["$R_n = 0$", "$R_n = r$", "$R_n = 2r$", "$R_n \\to \\infty$"],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "$P_n = \\frac{\\mathscr{E}^2 R_n}{(R_n + r)^2} \\le \\frac{\\mathscr{E}^2}{4r}$, dấu bằng xảy ra khi $R_n = r$.",
                "lab_lesson_id": "phys-11-kntt-bai-26",
                "lab_sim_type": "dc_circuit",
                "lab_preset_json": {"mode": "source", "emf": 12.0, "rInt": 1.5, "rExt": 1.5},
            },
            # --- PHẦN II: ĐÚNG / SAI (4 câu x 1.0 = 4.0đ) ---
            {
                "id": "p11-01-q13",
                "sort_order": 13,
                "question_type": "true_false",
                "part_number": 2,
                "chapter": "Chương I: Dao động",
                "difficulty": "medium",
                "prompt_markdown": (
                    "Một con lắc lò xo nằm ngang có độ cứng $k = 40\\text{ N/m}$, vật nặng $m = 0{,}4\\text{ kg}$ dao động điều hòa không ma sát "
                    "với biên độ $A = 0{,}1\\text{ m}$."
                ),
                "options_json": [
                    "Tần số góc dao động của con lắc là $\\omega = 10\\text{ rad/s}$.",
                    "Tốc độ cực đại của vật nặng khi đi qua vị trí cân bằng là $1{,}0\\text{ m/s}$.",
                    "Gia tốc cực đại của vật nặng có độ lớn $10\\text{ m/s}^2$.",
                    "Tại li độ $x = 0{,}05\\text{ m}$, thế năng bằng $3$ lần động năng.",
                ],
                "correct_answer_json": {"values": [True, True, True, False]},
                "points": 1.0,
                "explanation_markdown": (
                    "- **a) Đúng:** $\\omega = \\sqrt{\\frac{k}{m}} = \\sqrt{\\frac{40}{0{,}4}} = 10\\text{ rad/s}$.\n"
                    "- **b) Đúng:** $v_{\\max} = \\omega A = 10 \\times 0{,}1 = 1{,}0\\text{ m/s}$.\n"
                    "- **c) Đúng:** $a_{\\max} = \\omega^2 A = 100 \\times 0{,}1 = 10\\text{ m/s}^2$.\n"
                    "- **d) Sai:** Tại $x = \\frac{A}{2}$, $W_t = \\frac{1}{4}W$ và $W_{\\text{đ}} = \\frac{3}{4}W$, nên động năng bằng $3$ lần thế năng ($W_t = \\frac{1}{3}W_{\\text{đ}}$)."
                ),
                "lab_lesson_id": "phys-11-kntt-bai-03",
                "lab_sim_type": "spring_pendulum",
                "lab_preset_json": {"apparatus": "horizontal", "viewFocus": "graph", "k": 40, "m": 0.4, "amplitude": 0.1, "damping": False},
            },
            {
                "id": "p11-01-q14",
                "sort_order": 14,
                "question_type": "true_false",
                "part_number": 2,
                "chapter": "Chương II: Sóng",
                "difficulty": "medium",
                "prompt_markdown": (
                    "Trên một sợi dây đàn hồi dài $L = 1{,}2\\text{ m}$ cố định ở hai đầu, người ta tạo sóng dừng với tần số $f = 30\\text{ Hz}$ "
                    "và tốc độ truyền sóng trên dây là $v = 24\\text{ m/s}$."
                ),
                "options_json": [
                    "Bước sóng trên dây bằng $0{,}8\\text{ m}$.",
                    "Số bó sóng (bụng sóng) quan sát được trên dây là $3$ bụng.",
                    "Số nút sóng trên dây (kể cả hai đầu cố định) là $4$ nút.",
                    "Khoảng cách giữa hai nút sóng liên tiếp bằng $0{,}8\\text{ m}$.",
                ],
                "correct_answer_json": {"values": [True, True, True, False]},
                "points": 1.0,
                "explanation_markdown": (
                    "- **a) Đúng:** $\\lambda = \\frac{v}{f} = \\frac{24}{30} = 0{,}8\\text{ m}$.\n"
                    "- **b) Đúng:** $L = k\\frac{\\lambda}{2} \\implies k = \\frac{2L}{\\lambda} = \\frac{2{,}4}{0{,}8} = 3$ bụng.\n"
                    "- **c) Đúng:** Hai đầu cố định nên số nút $= k + 1 = 4$ nút.\n"
                    "- **d) Sai:** Khoảng cách giữa hai nút liên tiếp là $\\frac{\\lambda}{2} = 0{,}4\\text{ m}$."
                ),
                "lab_lesson_id": "phys-11-kntt-bai-13",
                "lab_sim_type": "wave_interference",
                "lab_preset_json": {"mode": "standing", "stringLenM": 1.2, "fixedEnds": 2, "standSpeed": 24, "standFreq": 30},
            },
            {
                "id": "p11-01-q15",
                "sort_order": 15,
                "question_type": "true_false",
                "part_number": 2,
                "chapter": "Chương II: Sóng",
                "difficulty": "medium",
                "prompt_markdown": (
                    "Trong thí nghiệm đo tốc độ truyền âm trong không khí bằng ống cộng hưởng (có pít-tông thay đổi chiều dài cột khí) "
                    "với âm thoa tần số $f = 500\\text{ Hz}$, tốc độ âm thực tế là $v = 340\\text{ m/s}$."
                ),
                "options_json": [
                    "Bước sóng của sóng âm trong không khí bằng $0{,}68\\text{ m}$.",
                    "Vị trí cộng hưởng âm to thứ nhất ứng với chiều dài cột khí $l_1 \\approx 170\\text{ mm}$.",
                    "Vị trí cộng hưởng âm to thứ hai ứng với chiều dài cột khí $l_2 \\approx 510\\text{ mm}$.",
                    "Khoảng cách giữa hai vị trí cộng hưởng liên tiếp $l_2 - l_1$ bằng một bước sóng $\\lambda$.",
                ],
                "correct_answer_json": {"values": [True, True, True, False]},
                "points": 1.0,
                "explanation_markdown": (
                    "- **a) Đúng:** $\\lambda = \\frac{v}{f} = \\frac{340}{500} = 0{,}68\\text{ m} = 680\\text{ mm}$.\n"
                    "- **b) Đúng:** Cộng hưởng đầu tiên khi $l_1 = \\frac{\\lambda}{4} = 170\\text{ mm}$.\n"
                    "- **c) Đúng:** Cộng hưởng thứ hai khi $l_2 = \\frac{3\\lambda}{4} = 510\\text{ mm}$.\n"
                    "- **d) Sai:** $l_2 - l_1 = \\frac{\\lambda}{2} = 340\\text{ mm}$ (nửa bước sóng)."
                ),
                "lab_lesson_id": "phys-11-kntt-bai-15",
                "lab_sim_type": "sound_speed",
                "lab_preset_json": {"freq": 500, "speedOfSound": 340, "pistonMm": 170},
            },
            {
                "id": "p11-01-q16",
                "sort_order": 16,
                "question_type": "true_false",
                "part_number": 2,
                "chapter": "Chương IV: Dòng điện & Mạch điện",
                "difficulty": "medium",
                "prompt_markdown": (
                    "Một nguồn điện có suất điện động $\\mathscr{E} = 12\\text{ V}$, điện trở trong $r = 1{,}5\\;\\Omega$ "
                    "được nối với điện trở mạch ngoài $R_n = 4{,}5\\;\\Omega$ tạo thành mạch kín."
                ),
                "options_json": [
                    "Cường độ dòng điện chạy trong mạch bằng $2{,}0\\text{ A}$.",
                    "Hiệu điện thế hai đầu mạch ngoài bằng $9{,}0\\text{ V}$.",
                    "Hiệu suất của nguồn điện bằng $75\\%$.",
                    "Công suất tiêu thụ của mạch ngoài bằng $24\\text{ W}$.",
                ],
                "correct_answer_json": {"values": [True, True, True, False]},
                "points": 1.0,
                "explanation_markdown": (
                    "- **a) Đúng:** $I = \\frac{12}{4{,}5 + 1{,}5} = 2{,}0\\text{ A}$.\n"
                    "- **b) Đúng:** $U_n = I R_n = 2{,}0 \\times 4{,}5 = 9{,}0\\text{ V}$.\n"
                    "- **c) Đúng:** $H = \\frac{U_n}{\\mathscr{E}} = \\frac{9}{12} = 75\\%$.\n"
                    "- **d) Sai:** $P_n = U_n I = 9 \\times 2 = 18\\text{ W}$ (còn $24\\text{ W}$ là công suất toàn phần của nguồn)."
                ),
                "lab_lesson_id": "phys-11-kntt-bai-26",
                "lab_sim_type": "dc_circuit",
                "lab_preset_json": {"mode": "source", "emf": 12.0, "rInt": 1.5, "rExt": 4.5},
            },
            # --- PHẦN III: TRẢ LỜI NGẮN (4 câu x 0.75 = 3.0đ) ---
            {
                "id": "p11-01-q17",
                "sort_order": 17,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương I: Dao động",
                "difficulty": "medium",
                "prompt_markdown": (
                    "Một con lắc đơn có chiều dài $l = 1{,}0\\text{ m}$ dao động điều hòa tại nơi có gia tốc trọng trường $g = \\pi^2\\text{ m/s}^2$. "
                    "Tính chu kì dao động của con lắc đơn (đơn vị giây)."
                ),
                "options_json": {"unit": "s", "placeholder": "Nhập chu kì (VD: 2)"},
                "correct_answer_json": {
                    "accepted": ["2", "2.0", "2,0"],
                    "numeric_value": 2.0,
                    "tolerance": 0.02,
                },
                "points": 0.75,
                "explanation_markdown": "$T = 2\\pi\\sqrt{\\frac{l}{g}} = 2\\pi\\sqrt{\\frac{1}{\\pi^2}} = 2\\text{ s}$.",
                "lab_lesson_id": "phys-11-kntt-bai-02",
                "lab_sim_type": "spring_pendulum",
                "lab_preset_json": {"apparatus": "pendulum", "pendulumLen": 1.0, "pendulumAngleDeg": 10, "gravityG": 9.87},
            },
            {
                "id": "p11-01-q18",
                "sort_order": 18,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương II: Sóng",
                "difficulty": "medium",
                "prompt_markdown": (
                    "Trong thí nghiệm Y-âng về giao thoa ánh sáng, hai khe cách nhau $a = 1{,}2\\text{ mm}$, màn quan sát cách mặt phẳng hai khe $D = 2{,}4\\text{ m}$, "
                    "ánh sáng đơn sắc có bước sóng $\\lambda = 600\\text{ nm}$. Vị trí vân sáng bậc $3$ cách vân trung tâm bao nhiêu $\\text{mm}$?"
                ),
                "options_json": {"unit": "mm", "placeholder": "Nhập tọa độ (VD: 3.6)"},
                "correct_answer_json": {
                    "accepted": ["3.6", "3,6"],
                    "numeric_value": 3.6,
                    "tolerance": 0.01,
                },
                "points": 0.75,
                "explanation_markdown": (
                    "Khoảng vân $i = \\frac{\\lambda D}{a} = \\frac{0{,}60 \\times 2{,}4}{1{,}2} = 1{,}2\\text{ mm}$. "
                    "Vân sáng bậc $3$ nằm tại $x_3 = 3i = 3 \\times 1{,}2 = 3{,}6\\text{ mm}$."
                ),
                "lab_lesson_id": "phys-11-kntt-bai-12",
                "lab_sim_type": "wave_interference",
                "lab_preset_json": {"mode": "young", "slitAMm": 1.2, "screenDM": 2.4, "lightNm": 600, "screenXMm": 3.6},
            },
            {
                "id": "p11-01-q19",
                "sort_order": 19,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương III: Điện trường",
                "difficulty": "medium",
                "prompt_markdown": (
                    "Một điện tích điểm $q = +2\\;\\mu\\text{C}$ đặt trong chân không ($k = 9\\times 10^9\\text{ N}\\cdot\\text{m}^2/\\text{C}^2$). "
                    "Tính cường độ điện trường do điện tích này gây ra tại điểm $M$ cách nó $30\\text{ cm}$ (đơn vị $\\text{kV/m}$)."
                ),
                "options_json": {"unit": "kV/m", "placeholder": "Nhập số (VD: 200)"},
                "correct_answer_json": {
                    "accepted": ["200", "200.0", "200,0"],
                    "numeric_value": 200.0,
                    "tolerance": 0.1,
                },
                "points": 0.75,
                "explanation_markdown": (
                    "$E = \\frac{k|q|}{r^2} = \\frac{9\\times 10^9 \\times 2\\times 10^{-6}}{(0{,}3)^2} = \\frac{18\\,000}{0{,}09} = 200\\,000\\text{ V/m} = 200\\text{ kV/m}$."
                ),
                "lab_lesson_id": "phys-11-kntt-bai-17",
                "lab_sim_type": "electric_field",
                "lab_preset_json": {"mode": "charges", "q1": 2, "q2": 0, "distanceCm": 30, "eps": 1},
            },
            {
                "id": "p11-01-q20",
                "sort_order": 20,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương IV: Dòng điện & Mạch điện",
                "difficulty": "hard",
                "prompt_markdown": (
                    "Một nguồn điện có suất điện động $\\mathscr{E} = 12\\text{ V}$ và điện trở trong $r = 2\\;\\Omega$ mắc với điện trở ngoài $R$. "
                    "Để công suất tiêu thụ ở mạch ngoài đạt giá trị cực đại (bằng $18\\text{ W}$), điện trở $R$ phải có giá trị bằng bao nhiêu $\\Omega$?"
                ),
                "options_json": {"unit": "Ω", "placeholder": "Nhập giá trị R (VD: 2)"},
                "correct_answer_json": {
                    "accepted": ["2", "2.0", "2,0"],
                    "numeric_value": 2.0,
                    "tolerance": 0.01,
                },
                "points": 0.75,
                "explanation_markdown": (
                    "Công suất mạch ngoài $P_n = \\frac{\\mathscr{E}^2 R}{(R + r)^2}$ đạt giá trị cực đại khi $R = r = 2\\;\\Omega$. "
                    "Khi đó $P_{\\max} = \\frac{\\mathscr{E}^2}{4r} = \\frac{12^2}{4 \\cdot 2} = 18\\text{ W}$."
                ),
                "lab_lesson_id": "phys-11-kntt-bai-26",
                "lab_sim_type": "dc_circuit",
                "lab_preset_json": {"mode": "source", "emf": 12.0, "rInt": 2.0, "rExt": 2.0},
            },
        ],
    },
    # =========================================================================
    # 3. VẬT LÍ 10 — ĐỀ KIỂM TRA TỔNG HỢP (CÓ LAB CHUYỂN ĐỘNG NÉM)
    # =========================================================================
    {
        "id": "exam-phys-10-midterm-2026-01",
        "slug": "vat-li-10-on-tap-tong-hop-01",
        "title": "Đề ôn tập tổng hợp Vật Lí 10 — Động học, Động lực học & Năng lượng",
        "description": (
            "Đề kiểm tra tổng hợp Vật Lí 10 GDPT 2018: Chuyển động thẳng biến đổi đều, Chuyển động ném ngang – ném xiên (Lab 2D), "
            "Ba định luật Newton, Công – Cơ năng và Bảo toàn động lượng."
        ),
        "subject_id": "physics",
        "grade": 10,
        "exam_type": "midterm",
        "duration_minutes": 45,
        "total_points": 10.0,
        "is_published": True,
        "questions": [
            # --- PHẦN I: TRẮC NGHIỆM (18 câu x 0.25 = 4.5đ) ---
            {
                "id": "p10-01-q01",
                "sort_order": 1,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương I: Động học",
                "difficulty": "easy",
                "prompt_markdown": "Trong chuyển động thẳng biến đổi đều, đồ thị vận tốc – thời gian $v(t)$ có dạng là:",
                "options_json": [
                    "Đường thẳng song song với trục thời gian $Ot$.",
                    "Đường thẳng xiên góc.",
                    "Đường parabol đi qua gốc tọa độ.",
                    "Đường hypebol.",
                ],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "Vì $v = v_0 + at$ là hàm bậc nhất theo $t$ ($a \\neq 0$) nên đồ thị $v(t)$ là đường thẳng xiên góc.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "p10-01-q02",
                "sort_order": 2,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương I: Động học",
                "difficulty": "easy",
                "prompt_markdown": "Một vật được ném ngang từ độ cao $h = 20\\text{ m}$ với vận tốc ban đầu $v_0 = 15\\text{ m/s}$ (lấy $g = 10\\text{ m/s}^2$, bỏ qua sức cản không khí). Thời gian vật chạm đất bằng:",
                "options_json": ["$1\\text{ s}$", "$2\\text{ s}$", "$3\\text{ s}$", "$4\\text{ s}$"],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "$t = \\sqrt{\\frac{2h}{g}} = \\sqrt{\\frac{2\\times 20}{10}} = 2\\text{ s}$.",
                "lab_lesson_id": "phys-10-kntt-2",
                "lab_sim_type": "projectile_drag",
                "lab_preset_json": {"v0": 15, "angle": 0, "h0": 20, "planet": "earth", "airDrag": False},
            },
            {
                "id": "p10-01-q03",
                "sort_order": 3,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương I: Động học",
                "difficulty": "medium",
                "prompt_markdown": "Thả một vật rơi tự do từ độ cao $45\\text{ m}$ xuống đất tại nơi có $g = 10\\text{ m/s}^2$. Tốc độ của vật ngay trước khi chạm đất là:",
                "options_json": ["$15\\text{ m/s}$", "$20\\text{ m/s}$", "$30\\text{ m/s}$", "$45\\text{ m/s}$"],
                "correct_answer_json": {"index": 2},
                "points": 0.25,
                "explanation_markdown": "$v = \\sqrt{2gh} = \\sqrt{2 \\times 10 \\times 45} = \\sqrt{900} = 30\\text{ m/s}$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "p10-01-q04",
                "sort_order": 4,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương II: Động lực học & Chuyển động tròn",
                "difficulty": "easy",
                "prompt_markdown": "Theo định luật II Newton, gia tốc $\\vec{a}$ của một vật có khối lượng $m$ không đổi chịu tác dụng của hợp lực $\\vec{F}$ được xác định bởi:",
                "options_json": [
                    "$\\vec{a} = m\\vec{F}$",
                    "$\\vec{a} = \\frac{\\vec{F}}{m}$",
                    "$\\vec{a} = -\\frac{\\vec{F}}{m}$",
                    "$\\vec{a} = \\frac{m}{\\vec{F}}$",
                ],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "Định luật II Newton: $\\vec{a} = \\frac{\\vec{F}}{m}$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "p10-01-q05",
                "sort_order": 5,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương II: Động lực học & Chuyển động tròn",
                "difficulty": "easy",
                "prompt_markdown": "Hai lực đồng quy có độ lớn $F_1 = 6\\text{ N}$ và $F_2 = 8\\text{ N}$ hợp với nhau một góc $90^\\circ$. Độ lớn hợp lực của hai lực này bằng:",
                "options_json": ["$2\\text{ N}$", "$14\\text{ N}$", "$10\\text{ N}$", "$12\\text{ N}$"],
                "correct_answer_json": {"index": 2},
                "points": 0.25,
                "explanation_markdown": "$F = \\sqrt{F_1^2 + F_2^2} = \\sqrt{6^2 + 8^2} = 10\\text{ N}$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "p10-01-q06",
                "sort_order": 6,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương II: Động lực học & Chuyển động tròn",
                "difficulty": "medium",
                "prompt_markdown": "Một vật khối lượng $m = 2\\text{ kg}$ chuyển động tròn đều trên quỹ đạo bán kính $r = 0{,}5\\text{ m}$ với tốc độ $v = 4\\text{ m/s}$. Độ lớn lực hướng tâm tác dụng lên vật là:",
                "options_json": ["$16\\text{ N}$", "$32\\text{ N}$", "$64\\text{ N}$", "$8\\text{ N}$"],
                "correct_answer_json": {"index": 2},
                "points": 0.25,
                "explanation_markdown": "$F_{\\text{ht}} = \\frac{mv^2}{r} = \\frac{2 \\times 4^2}{0{,}5} = 64\\text{ N}$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "p10-01-q07",
                "sort_order": 7,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương III: Năng lượng, Công và Công suất",
                "difficulty": "easy",
                "prompt_markdown": "Kéo một vật chuyển động thẳng trên mặt ngang đoạn đường $s = 5\\text{ m}$ bằng lực không đổi $F = 20\\text{ N}$ hợp với hướng chuyển động góc $60^\\circ$. Công của lực $F$ bằng:",
                "options_json": ["$100\\text{ J}$", "$50\\text{ J}$", "$50\\sqrt{3}\\text{ J}$", "$25\\text{ J}$"],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "$A = F s \\cos\\alpha = 20 \\times 5 \\times \\cos 60^\\circ = 50\\text{ J}$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "p10-01-q08",
                "sort_order": 8,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương III: Năng lượng, Công và Công suất",
                "difficulty": "easy",
                "prompt_markdown": "Một động cơ thực hiện công $A = 12\\text{ kJ}$ trong thời gian $t = 1\\text{ phút}$. Công suất trung bình của động cơ là:",
                "options_json": ["$200\\text{ W}$", "$12\\,000\\text{ W}$", "$720\\text{ W}$", "$120\\text{ W}$"],
                "correct_answer_json": {"index": 0},
                "points": 0.25,
                "explanation_markdown": "$\\mathscr{P} = \\frac{A}{t} = \\frac{12\\,000}{60} = 200\\text{ W}$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "p10-01-q09",
                "sort_order": 9,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương III: Năng lượng, Công và Công suất",
                "difficulty": "medium",
                "prompt_markdown": "Một vật khối lượng $m = 1\\text{ kg}$ được thả rơi tự do từ độ cao $10\\text{ m}$ so với mặt đất ($g = 10\\text{ m/s}^2$). Tại độ cao $4\\text{ m}$, động năng của vật bằng:",
                "options_json": ["$40\\text{ J}$", "$60\\text{ J}$", "$100\\text{ J}$", "$10\\text{ J}$"],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "Cơ năng ban đầu $W = mgh_0 = 100\\text{ J}$. Tại $h = 4\\text{ m}$: $W_t = 40\\text{ J} \\implies W_{\\text{đ}} = W - W_t = 60\\text{ J}$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "p10-01-q10",
                "sort_order": 10,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương IV: Động lượng & Cơ học vật rắn – chất lỏng",
                "difficulty": "easy",
                "prompt_markdown": "Đơn vị của động lượng trong hệ SI là:",
                "options_json": ["$\\text{kg}\\cdot\\text{m/s}^2$", "$\\text{kg}\\cdot\\text{m/s}$", "$\\text{N/m}$", "$\\text{J}\\cdot\\text{s}$"],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "Động lượng $p = mv$ có đơn vị $\\text{kg}\\cdot\\text{m/s}$ (tương đương $\\text{N}\\cdot\\text{s}$).",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "p10-01-q11",
                "sort_order": 11,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương IV: Động lượng & Cơ học vật rắn – chất lỏng",
                "difficulty": "medium",
                "prompt_markdown": "Một lò xo nhẹ có độ cứng $k = 100\\text{ N/m}$. Để kéo dãn lò xo thêm $4\\text{ cm}$ trong giới hạn đàn hồi cần một lực đàn hồi có độ lớn:",
                "options_json": ["$400\\text{ N}$", "$4\\text{ N}$", "$25\\text{ N}$", "$0{,}4\\text{ N}$"],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "Theo định luật Hooke: $F_{\\text{đh}} = k|\\Delta l| = 100 \\times 0{,}04 = 4\\text{ N}$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "p10-01-q12",
                "sort_order": 12,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương IV: Động lượng & Cơ học vật rắn – chất lỏng",
                "difficulty": "medium",
                "prompt_markdown": "Áp suất chất lỏng gây ra tại độ sâu $h = 5\\text{ m}$ dưới mặt nước (khối lượng riêng $\\rho = 1000\\text{ kg/m}^3$, $g = 10\\text{ m/s}^2$) do riêng cột nước gây ra là:",
                "options_json": ["$5\\text{ kPa}$", "$50\\text{ kPa}$", "$500\\text{ kPa}$", "$2\\text{ kPa}$"],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "$p = \\rho g h = 1000 \\times 10 \\times 5 = 50\\,000\\text{ Pa} = 50\\text{ kPa}$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            # --- PHẦN II: ĐÚNG / SAI (3 câu x 1.0 = 3.0đ) ---
            {
                "id": "p10-01-q13",
                "sort_order": 13,
                "question_type": "true_false",
                "part_number": 2,
                "chapter": "Chương I: Động học",
                "difficulty": "medium",
                "prompt_markdown": (
                    "Từ mặt đất ($h_0 = 0$), một vật được ném xiên lên với vận tốc ban đầu $v_0 = 20\\text{ m/s}$ theo góc nghiêng $\\alpha = 30^\\circ$ "
                    "so với phương ngang (lấy $g = 10\\text{ m/s}^2$, bỏ qua lực cản không khí)."
                ),
                "options_json": [
                    "Thành phần vận tốc ban đầu theo phương ngang là $v_{0x} = 10\\sqrt{3}\\text{ m/s}$.",
                    "Thành phần vận tốc ban đầu theo phương thẳng đứng là $v_{0y} = 10\\text{ m/s}$.",
                    "Độ cao cực đại vật đạt được so với mặt đất là $5\\text{ m}$.",
                    "Tầm bay xa của vật bằng $40\\text{ m}$.",
                ],
                "correct_answer_json": {"values": [True, True, True, False]},
                "points": 1.0,
                "explanation_markdown": (
                    "- **a) Đúng:** $v_{0x} = v_0\\cos 30^\\circ = 20\\cdot\\frac{\\sqrt{3}}{2} = 10\\sqrt{3}\\text{ m/s}$.\n"
                    "- **b) Đúng:** $v_{0y} = v_0\\sin 30^\\circ = 20\\cdot 0{,}5 = 10\\text{ m/s}$.\n"
                    "- **c) Đúng:** $H_{\\max} = \\frac{v_{0y}^2}{2g} = \\frac{10^2}{2\\cdot 10} = 5\\text{ m}$.\n"
                    "- **d) Sai:** Thời gian bay $T = \\frac{2v_{0y}}{g} = 2\\text{ s}$, tầm xa $L = v_{0x}T = 20\\sqrt{3} \\approx 34{,}64\\text{ m} \\neq 40\\text{ m}$."
                ),
                "lab_lesson_id": "phys-10-kntt-2",
                "lab_sim_type": "projectile_drag",
                "lab_preset_json": {"v0": 20, "angle": 30, "h0": 0, "planet": "earth", "airDrag": False},
            },
            {
                "id": "p10-01-q14",
                "sort_order": 14,
                "question_type": "true_false",
                "part_number": 2,
                "chapter": "Chương II: Động lực học & Chuyển động tròn",
                "difficulty": "medium",
                "prompt_markdown": (
                    "Một vật khối lượng $m = 5\\text{ kg}$ đặt trên mặt sàn nằm ngang, chịu tác dụng của lực kéo nằm ngang $F = 25\\text{ N}$. "
                    "Hệ số ma sát trượt giữa vật và sàn là $\\mu = 0{,}2$, lấy $g = 10\\text{ m/s}^2$."
                ),
                "options_json": [
                    "Phản lực pháp tuyến của sàn lên vật có độ lớn $N = 50\\text{ N}$.",
                    "Độ lớn lực ma sát trượt tác dụng lên vật bằng $10\\text{ N}$.",
                    "Gia tốc chuyển động của vật là $a = 3\\text{ m/s}^2$.",
                    "Nếu xuất phát từ trạng thái đứng yên, sau $2\\text{ s}$ vật đi được quãng đường $12\\text{ m}$.",
                ],
                "correct_answer_json": {"values": [True, True, True, False]},
                "points": 1.0,
                "explanation_markdown": (
                    "- **a) Đúng:** $N = P = mg = 5 \\times 10 = 50\\text{ N}$.\n"
                    "- **b) Đúng:** $F_{\\text{ms}} = \\mu N = 0{,}2 \\times 50 = 10\\text{ N}$.\n"
                    "- **c) Đúng:** $a = \\frac{F - F_{\\text{ms}}}{m} = \\frac{25 - 10}{5} = 3\\text{ m/s}^2$.\n"
                    "- **d) Sai:** $s = \\frac{1}{2}at^2 = \\frac{1}{2}\\cdot 3 \\cdot 2^2 = 6\\text{ m} \\neq 12\\text{ m}$."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "p10-01-q15",
                "sort_order": 15,
                "question_type": "true_false",
                "part_number": 2,
                "chapter": "Chương IV: Động lượng & Cơ học vật rắn – chất lỏng",
                "difficulty": "medium",
                "prompt_markdown": (
                    "Một viên bi $A$ khối lượng $m_1 = 2\\text{ kg}$ đang chuyển động với vận tốc $v_1 = 6\\text{ m/s}$ đến va chạm mềm (dính vào nhau) "
                    "với viên bi $B$ khối lượng $m_2 = 1\\text{ kg}$ đang đứng yên trên mặt phẳng ngang không ma sát."
                ),
                "options_json": [
                    "Động lượng ban đầu của hệ hai viên bi là $12\\text{ kg}\\cdot\\text{m/s}$.",
                    "Sau va chạm, vận tốc chung của hệ hai viên bi là $4\\text{ m/s}$.",
                    "Động năng ban đầu của hệ trước va chạm là $36\\text{ J}$.",
                    "Cơ năng của hệ được bảo toàn hoàn toàn trong va chạm mềm này.",
                ],
                "correct_answer_json": {"values": [True, True, True, False]},
                "points": 1.0,
                "explanation_markdown": (
                    "- **a) Đúng:** $p_{\\text{trước}} = m_1 v_1 + 0 = 2 \\times 6 = 12\\text{ kg}\\cdot\\text{m/s}$.\n"
                    "- **b) Đúng:** Bảo toàn động lượng: $v = \\frac{12}{2 + 1} = 4\\text{ m/s}$.\n"
                    "- **c) Đúng:** $W_{\\text{đ1}} = \\frac{1}{2} m_1 v_1^2 = \\frac{1}{2}\\cdot 2\\cdot 36 = 36\\text{ J}$.\n"
                    "- **d) Sai:** Sau va chạm $W_{\\text{đ2}} = \\frac{1}{2}(3)(4^2) = 24\\text{ J} < 36\\text{ J}$; một phần cơ năng chuyển hóa thành nhiệt và biến dạng."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            # --- PHẦN III: TRẢ LỜI NGẮN (4 câu x 1.0 = 4.0đ) ---
            {
                "id": "p10-01-q16",
                "sort_order": 16,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương I: Động học",
                "difficulty": "medium",
                "prompt_markdown": (
                    "Một vật được ném ngang từ độ cao $h = 45\\text{ m}$ với vận tốc ban đầu $v_0 = 20\\text{ m/s}$ (lấy $g = 10\\text{ m/s}^2$, bỏ qua lực cản). "
                    "Tầm bay xa theo phương ngang của vật bằng bao nhiêu mét?"
                ),
                "options_json": {"unit": "m", "placeholder": "Nhập tầm xa (VD: 60)"},
                "correct_answer_json": {
                    "accepted": ["60", "60.0", "60,0"],
                    "numeric_value": 60.0,
                    "tolerance": 0.1,
                },
                "points": 1.0,
                "explanation_markdown": (
                    "Thời gian rơi: $t = \\sqrt{\\frac{2h}{g}} = \\sqrt{\\frac{90}{10}} = 3\\text{ s}$. "
                    "Tầm xa: $L = v_0 t = 20 \\times 3 = 60\\text{ m}$."
                ),
                "lab_lesson_id": "phys-10-kntt-2",
                "lab_sim_type": "projectile_drag",
                "lab_preset_json": {"v0": 20, "angle": 0, "h0": 45, "planet": "earth", "airDrag": False},
            },
            {
                "id": "p10-01-q17",
                "sort_order": 17,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương II: Động lực học & Chuyển động tròn",
                "difficulty": "medium",
                "prompt_markdown": (
                    "Một thanh cứng nhẹ đồng chất dài $1{,}2\\text{ m}$ có trục quay cố định ở đầu $O$. "
                    "Tác dụng lực $F = 15\\text{ N}$ vuông góc với thanh tại đầu còn lại. Moment của lực $F$ đối với trục quay $O$ bằng bao nhiêu $\\text{N}\\cdot\\text{m}$?"
                ),
                "options_json": {"unit": "N·m", "placeholder": "Nhập moment lực (VD: 18)"},
                "correct_answer_json": {
                    "accepted": ["18", "18.0", "18,0"],
                    "numeric_value": 18.0,
                    "tolerance": 0.01,
                },
                "points": 1.0,
                "explanation_markdown": "$M = F \\cdot d = 15 \\times 1{,}2 = 18\\text{ N}\\cdot\\text{m}$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "p10-01-q18",
                "sort_order": 18,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương III: Năng lượng, Công và Công suất",
                "difficulty": "medium",
                "prompt_markdown": (
                    "Một máy bơm nước đưa $600\\text{ kg}$ nước lên độ cao $10\\text{ m}$ trong thời gian $40\\text{ s}$ (lấy $g = 10\\text{ m/s}^2$). "
                    "Biết hiệu suất của máy bơm là $80\\%$. Công suất tiêu thụ điện của máy bơm bằng bao nhiêu $\\text{kW}$ (làm tròn đến 2 chữ số thập phân)?"
                ),
                "options_json": {"unit": "kW", "placeholder": "VD: 1,88"},
                "correct_answer_json": {
                    "accepted": ["1,88", "1.88"],
                    "numeric_value": 1.875,
                    "tolerance": 0.01,
                },
                "points": 1.0,
                "explanation_markdown": (
                    "Công có ích: $A_i = mgh = 600 \\times 10 \\times 10 = 60\\,000\\text{ J}$. "
                    "Công suất có ích: $\\mathscr{P}_i = \\frac{60\\,000}{40} = 1500\\text{ W} = 1{,}5\\text{ kW}$. "
                    "Công suất toàn phần: $\\mathscr{P} = \\frac{\\mathscr{P}_i}{H} = \\frac{1{,}5}{0{,}8} = 1{,}875 \\approx 1{,}88\\text{ kW}$."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "p10-01-q19",
                "sort_order": 19,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương IV: Động lượng & Cơ học vật rắn – chất lỏng",
                "difficulty": "medium",
                "prompt_markdown": (
                    "Một ô tô khối lượng $1{,}2\\text{ tấn}$ đang chạy với tốc độ $54\\text{ km/h}$. "
                    "Độ lớn động lượng của ô tô bằng bao nhiêu $10^3\\text{ kg}\\cdot\\text{m/s}$?"
                ),
                "options_json": {"unit": "10³ kg·m/s", "placeholder": "VD: 18"},
                "correct_answer_json": {
                    "accepted": ["18", "18.0", "18,0"],
                    "numeric_value": 18.0,
                    "tolerance": 0.05,
                },
                "points": 1.0,
                "explanation_markdown": (
                    "Đổi đơn vị: $m = 1{,}2\\text{ tấn} = 1200\\text{ kg}$; $v = 54\\text{ km/h} = 15\\text{ m/s}$. "
                    "Động lượng $p = mv = 1200 \\times 15 = 18\\,000\\text{ kg}\\cdot\\text{m/s} = 18 \\times 10^3\\text{ kg}\\cdot\\text{m/s}$."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
        ],
    },
]
