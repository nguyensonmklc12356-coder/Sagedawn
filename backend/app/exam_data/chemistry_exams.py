"""GDPT 2018 Hóa học mock exams (Grades 10, 11, 12)."""

CHEMISTRY_EXAMS = [
    # =========================================================================
    # 1. HÓA HỌC 12 — ĐỀ THI THỬ TỐT NGHIỆP THPT 2026 (CHUẨN GDPT 2018)
    # =========================================================================
    {
        "id": "exam-chem-12-thptqg-2026-01",
        "slug": "thptqg-hoa-hoc-2026-de-01",
        "title": "Đề thi thử Tốt nghiệp THPT 2026 — Môn Hóa Học (Đề số 01)",
        "description": (
            "Đề thi thử chuẩn cấu trúc GDPT 2018 gồm đủ 3 phần: Trắc nghiệm 4 lựa chọn (18 câu), "
            "Đúng/Sai 4 ý a-b-c-d (4 câu) và Trả lời ngắn (6 câu), bao phủ Ester – Lipid, "
            "Carbohydrate, Hợp chất chứa Nitrogen – Polymer và Điện hóa học – Đại cương Kim loại."
        ),
        "subject_id": "chemistry",
        "grade": 12,
        "exam_type": "thptqg",
        "duration_minutes": 50,
        "total_points": 10.0,
        "is_published": True,
        "questions": [
            # --- PHẦN I: TRẮC NGHIỆM (18 câu x 0.25 = 4.5đ) ---
            {
                "id": "c12-01-q01",
                "sort_order": 1,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương I: Ester – Lipid",
                "difficulty": "easy",
                "prompt_markdown": "Tên gọi của ester có công thức cấu tạo $\\text{CH}_3\\text{COOC}_2\\text{H}_5$ là:",
                "options_json": ["Methyl acetate", "Ethyl acetate", "Ethyl formate", "Propyl acetate"],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "$\\text{CH}_3\\text{COOC}_2\\text{H}_5$ gồm gốc ethyl ($-\\text{C}_2\\text{H}_5$) và gốc acetate ($\\text{CH}_3\\text{COO}-$), đọc là **ethyl acetate**.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c12-01-q02",
                "sort_order": 2,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương I: Ester – Lipid",
                "difficulty": "easy",
                "prompt_markdown": "Thủy phân hoàn toàn chất béo trong dung dịch kiềm ($\\text{NaOH}$ hoặc $\\text{KOH}$) luôn thu được sản phẩm chung nào sau đây?",
                "options_json": ["Ethanol", "Glycerol", "Glucose", "Ethylene glycol"],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "Chất béo là triester của **glycerol** với các acid béo, nên khi xà phòng hóa luôn tạo ra glycerol $\\text{C}_3\\text{H}_5(\\text{OH})_3$ và muối của acid béo.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c12-01-q03",
                "sort_order": 3,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương I: Ester – Lipid",
                "difficulty": "medium",
                "prompt_markdown": "Đun nóng $8{,}8\\text{ gam}$ ethyl acetate ($M = 88$) với lượng dư dung dịch $\\text{NaOH}$. Khối lượng muối $\\text{CH}_3\\text{COONa}$ ($M = 82$) thu được sau phản ứng hoàn toàn là:",
                "options_json": ["$8{,}2\\text{ gam}$", "$4{,}1\\text{ gam}$", "$16{,}4\\text{ gam}$", "$9{,}8\\text{ gam}$"],
                "correct_answer_json": {"index": 0},
                "points": 0.25,
                "explanation_markdown": "$n_{\\text{ester}} = \\frac{8{,}8}{88} = 0{,}1\\text{ mol} \\implies n_{\\text{CH}_3\\text{COONa}} = 0{,}1\\text{ mol} \\implies m = 0{,}1 \\times 82 = 8{,}2\\text{ gam}$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c12-01-q04",
                "sort_order": 4,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương II: Carbohydrate",
                "difficulty": "easy",
                "prompt_markdown": "Carbohydrate nào sau đây thuộc loại **disaccharide**?",
                "options_json": ["Glucose", "Fructose", "Saccharose", "Cellulose"],
                "correct_answer_json": {"index": 2},
                "points": 0.25,
                "explanation_markdown": "Saccharose ($\\text{C}_{12}\\text{H}_{22}\\text{O}_{11}$) là disaccharide; glucose và fructose là monosaccharide; cellulose là polysaccharide.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c12-01-q05",
                "sort_order": 5,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương II: Carbohydrate",
                "difficulty": "easy",
                "prompt_markdown": "Thuốc thử nào sau đây dùng để nhận biết hồ tinh bột do tạo hợp chất màu xanh tím đặc trưng?",
                "options_json": [
                    "Dung dịch $\\text{I}_2$ trong $\\text{KI}$",
                    "Dung dịch $\\text{AgNO}_3$ trong $\\text{NH}_3$",
                    "Nước bromine",
                    "Dung dịch $\\text{NaOH}$ loãng",
                ],
                "correct_answer_json": {"index": 0},
                "points": 0.25,
                "explanation_markdown": "Amylose trong tinh bột có cấu trúc xoắn hấp phụ phân tử $\\text{I}_2$ tạo phức màu xanh tím.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c12-01-q06",
                "sort_order": 6,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương II: Carbohydrate",
                "difficulty": "medium",
                "prompt_markdown": "Cho $18\\text{ gam}$ glucose ($M = 180$) tác dụng hoàn toàn với lượng dư thuốc thử Tollens ($\\text{AgNO}_3/\\text{NH}_3$, đun nóng). Khối lượng bạc ($\\text{Ag}$, $M = 108$) kết tủa thu được là:",
                "options_json": ["$10{,}8\\text{ gam}$", "$21{,}6\\text{ gam}$", "$32{,}4\\text{ gam}$", "$43{,}2\\text{ gam}$"],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "$n_{\\text{glucose}} = \\frac{18}{180} = 0{,}1\\text{ mol} \\implies n_{\\text{Ag}} = 2 n_{\\text{glucose}} = 0{,}2\\text{ mol} \\implies m_{\\text{Ag}} = 0{,}2 \\times 108 = 21{,}6\\text{ gam}$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c12-01-q07",
                "sort_order": 7,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương III: Hợp chất chứa Nitrogen & Polymer",
                "difficulty": "easy",
                "prompt_markdown": "Chất nào sau đây là amine bậc hai?",
                "options_json": [
                    "$\\text{CH}_3\\text{NH}_2$",
                    "$\\text{CH}_3\\text{NHCH}_3$",
                    "$(\\text{CH}_3)_3\\text{N}$",
                    "$\\text{C}_6\\text{H}_5\\text{NH}_2$",
                ],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "Dimethylamine ($\\text{CH}_3\\text{NHCH}_3$) có nguyên tử N liên kết với 2 gốc hydrocarbon nên là amine bậc hai.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c12-01-q08",
                "sort_order": 8,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương III: Hợp chất chứa Nitrogen & Polymer",
                "difficulty": "easy",
                "prompt_markdown": "Dung dịch $\\alpha$-amino acid nào sau đây làm quỳ tím chuyển sang màu **hồng**?",
                "options_json": ["Glycine", "Alanine", "Glutamic acid", "Lysine"],
                "correct_answer_json": {"index": 2},
                "points": 0.25,
                "explanation_markdown": "Glutamic acid có $2$ nhóm $-\\text{COOH}$ và $1$ nhóm $-\\text{NH}_2$ nên dung dịch có môi trường acid, làm quỳ tím hóa hồng.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c12-01-q09",
                "sort_order": 9,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương III: Hợp chất chứa Nitrogen & Polymer",
                "difficulty": "easy",
                "prompt_markdown": "Polymer nào sau đây được điều chế bằng phản ứng **trùng ngưng**?",
                "options_json": ["Polyethylene (PE)", "Poly(vinyl chloride) (PVC)", "Nylon-6,6", "Polystyrene (PS)"],
                "correct_answer_json": {"index": 2},
                "points": 0.25,
                "explanation_markdown": "Nylon-6,6 được tổng hợp bằng phản ứng đồng trùng ngưng giữa hexamethylenediamine và adipic acid.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c12-01-q10",
                "sort_order": 10,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương IV: Điện hóa học & Đại cương Kim loại",
                "difficulty": "easy",
                "prompt_markdown": "Cho thế điện cực chuẩn $E^\\circ_{\\text{Zn}^{2+}/\\text{Zn}} = -0{,}76\\text{ V}$ và $E^\\circ_{\\text{Cu}^{2+}/\\text{Cu}} = +0{,}34\\text{ V}$. Suất điện động chuẩn của pin Galvani $\\text{Zn} - \\text{Cu}$ bằng:",
                "options_json": ["$0{,}42\\text{ V}$", "$1{,}10\\text{ V}$", "$-1{,}10\\text{ V}$", "$0{,}76\\text{ V}$"],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "$E^\\circ_{\\text{pin}} = E^\\circ_{\\text{cathode}} - E^\\circ_{\\text{anode}} = +0{,}34 - (-0{,}76) = 1{,}10\\text{ V}$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c12-01-q11",
                "sort_order": 11,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương IV: Điện hóa học & Đại cương Kim loại",
                "difficulty": "easy",
                "prompt_markdown": "Kim loại nào sau đây có tính dẫn điện tốt nhất ở điều kiện thường?",
                "options_json": ["Vàng ($\\text{Au}$)", "Đồng ($\\text{Cu}$)", "Bạc ($\\text{Ag}$)", "Nhôm ($\\text{Al}$)"],
                "correct_answer_json": {"index": 2},
                "points": 0.25,
                "explanation_markdown": "Thứ tự dẫn điện giảm dần của kim loại là: $\\text{Ag} > \\text{Cu} > \\text{Au} > \\text{Al} > \\text{Fe}$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c12-01-q12",
                "sort_order": 12,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương IV: Điện hóa học & Đại cương Kim loại",
                "difficulty": "medium",
                "prompt_markdown": "Để bảo vệ vỏ tàu biển bằng thép khỏi bị ăn mòn điện hóa trong nước biển, người ta thường gắn các khối kim loại nào lên phần chìm của vỏ tàu?",
                "options_json": ["Đồng ($\\text{Cu}$)", "Kẽm ($\\text{Zn}$)", "Thiếc ($\\text{Sn}$)", "Chì ($\\text{Pb}$)"],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "Phương pháp bảo vệ điện hóa dùng kim loại hoạt động hóa học mạnh hơn sắt (như $\\text{Zn}$) làm anode hi sinh bị ăn mòn thay cho vỏ tàu thép.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c12-01-mc13",
                "sort_order": 13,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương I: Ester – Lipid",
                "difficulty": "easy",
                "prompt_markdown": "Chất giặt rửa tổng hợp thường có ưu điểm nào sau đây so với xà phòng khi sử dụng với **nước cứng**?",
                "options_json": [
                    "Không tạo kết tủa với ion $\\text{Ca}^{2+}$ và $\\text{Mg}^{2+}$.",
                    "Có mùi thơm tự nhiên dễ chịu hơn.",
                    "Hoàn toàn được điều chế từ phản ứng xà phòng hóa dầu thực vật.",
                    "Làm giảm độ pH của nước xuống dưới $2$.",
                ],
                "correct_answer_json": {"index": 0},
                "points": 0.25,
                "explanation_markdown": "Muối calcium và magnesium của acid béo trong xà phòng ít tan tạo cặn, trong khi chất giặt rửa tổng hợp vẫn giữ được khả năng tạo bọt trong nước cứng.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c12-01-mc14",
                "sort_order": 14,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương II: Carbohydrate",
                "difficulty": "easy",
                "prompt_markdown": "Thành phần chính của sợi bông, gỗ và tre nứa là polysaccharide nào sau đây?",
                "options_json": ["Amylopectin", "Glycogen", "Cellulose", "Maltose"],
                "correct_answer_json": {"index": 2},
                "points": 0.25,
                "explanation_markdown": "Cellulose là polysaccharide cấu tạo từ các đơn vị $\\beta$-glucose liên kết $\\beta$-1,4-glycoside, tạo nên màng tế bào thực vật.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c12-01-mc15",
                "sort_order": 15,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương III: Hợp chất chứa Nitrogen & Polymer",
                "difficulty": "easy",
                "prompt_markdown": "Ở điều kiện thường, amine nào sau đây tồn tại ở trạng thái **khí** và có mùi khai khó chịu?",
                "options_json": [
                    "Aniline ($\\text{C}_6\\text{H}_5\\text{NH}_2$)",
                    "Methylamine ($\\text{CH}_3\\text{NH}_2$)",
                    "Glycine",
                    "Phenylammonium chloride",
                ],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "Methylamine ($\\text{CH}_3\\text{NH}_2$), dimethylamine, trimethylamine và ethylamine là những chất khí ở điều kiện thường.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c12-01-mc16",
                "sort_order": 16,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương III: Hợp chất chứa Nitrogen & Polymer",
                "difficulty": "easy",
                "prompt_markdown": "Cao su buna được tổng hợp trực tiếp từ phản ứng trùng hợp monomer nào?",
                "options_json": ["Isoprene", "Buta-1,3-diene", "Chloroprene", "Styrene"],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "Trùng hợp buta-1,3-diene ($\\text{CH}_2=\\text{CH}-\\text{CH}=\\text{CH}_2$) có xúc tác $\\text{Na}$ tạo polybuta-1,3-diene (cao su buna).",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c12-01-mc17",
                "sort_order": 17,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương IV: Điện hóa học & Đại cương Kim loại",
                "difficulty": "easy",
                "prompt_markdown": "Kim loại nào sau đây **không** phản ứng với dung dịch $\\text{HCl}$ loãng ở nhiệt độ thường?",
                "options_json": ["Magie ($\\text{Mg}$)", "Kẽm ($\\text{Zn}$)", "Sắt ($\\text{Fe}$)", "Đồng ($\\text{Cu}$)"],
                "correct_answer_json": {"index": 3},
                "points": 0.25,
                "explanation_markdown": "Trong dãy điện hóa, $\\text{Cu}$ đứng sau $\\text{H}$ ($E^\\circ_{\\text{Cu}^{2+}/\\text{Cu}} = +0{,}34\\text{ V} > 0$) nên không khử được ion $\\text{H}^+$ trong dung dịch $\\text{HCl}$ loãng.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c12-01-mc18",
                "sort_order": 18,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương IV: Điện hóa học & Đại cương Kim loại",
                "difficulty": "easy",
                "prompt_markdown": "Nguyên tắc chung để điều chế kim loại từ hợp chất của chúng là:",
                "options_json": [
                    "Oxi hóa ion kim loại thành nguyên tử kim loại.",
                    "Khử ion kim loại thành nguyên tử kim loại.",
                    "Cho kim loại tác dụng với nước ở nhiệt độ cao.",
                    "Điện phân nóng chảy mọi muối carbonate.",
                ],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "Điều chế kim loại dựa trên quá trình khử cation kim loại: $\\text{M}^{n+} + ne \\rightarrow \\text{M}$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            # --- PHẦN II: ĐÚNG / SAI (4 câu x 1.0 = 4.0đ) ---
            {
                "id": "c12-01-q13",
                "sort_order": 19,
                "question_type": "true_false",
                "part_number": 2,
                "chapter": "Chương I: Ester – Lipid",
                "difficulty": "medium",
                "prompt_markdown": (
                    "Thực hiện phản ứng ester hóa giữa $6{,}0\\text{ gam}$ acetic acid ($\\text{CH}_3\\text{COOH}$, $M = 60$) "
                    "và $6{,}9\\text{ gam}$ ethanol ($\\text{C}_2\\text{H}_5\\text{OH}$, $M = 46$) với xúc tác $\\text{H}_2\\text{SO}_4$ đặc, đun nóng, thu được $6{,}6\\text{ gam}$ ethyl acetate ($M = 88$)."
                ),
                "options_json": [
                    "Số mol acetic acid ban đầu bằng $0{,}10\\text{ mol}$ và số mol ethanol ban đầu bằng $0{,}15\\text{ mol}$.",
                    "Hiệu suất phản ứng ester hóa được tính theo số mol của acetic acid.",
                    "Hiệu suất của phản ứng ester hóa đạt $75\\%$.",
                    "$\\text{H}_2\\text{SO}_4$ đặc chỉ đóng vai trò chất xúc tác, không ảnh hưởng tới sự chuyển dịch cân bằng.",
                ],
                "correct_answer_json": {"values": [True, True, True, False]},
                "points": 1.0,
                "explanation_markdown": (
                    "- **a) Đúng:** $n_{\\text{acid}} = \\frac{6{,}0}{60} = 0{,}10\\text{ mol}$; $n_{\\text{alcohol}} = \\frac{6{,}9}{46} = 0{,}15\\text{ mol}$.\n"
                    "- **b) Đúng:** Vì $0{,}10 < 0{,}15$ nên hiệu suất tính theo chất hết trước (acetic acid).\n"
                    "- **c) Đúng:** $n_{\\text{ester}} = \\frac{6{,}6}{88} = 0{,}075\\text{ mol} \\implies H = \\frac{0{,}075}{0{,}10}\\times 100\\% = 75\\%$.\n"
                    "- **d) Sai:** $\\text{H}_2\\text{SO}_4$ đặc vừa làm xúc tác vừa **hút nước**, giúp cân bằng chuyển dịch theo chiều thuận tạo nhiều ester hơn."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c12-01-q14",
                "sort_order": 20,
                "question_type": "true_false",
                "part_number": 2,
                "chapter": "Chương II: Carbohydrate",
                "difficulty": "medium",
                "prompt_markdown": "Xét hai monosaccharide là glucose và fructose (đều có công thức phân tử $\\text{C}_6\\text{H}_{12}\\text{O}_6$).",
                "options_json": [
                    "Ở dạng mạch hở, phân tử glucose chứa nhóm chức aldehyde ($-\\text{CHO}$) còn fructose chứa nhóm chức ketone ($-\\text{CO}-$).",
                    "Cả glucose và fructose đều hòa tan được $\\text{Cu(OH)}_2$ ở nhiệt độ thường tạo dung dịch xanh lam.",
                    "Cả hai chất đều tham gia phản ứng tráng bạc với thuốc thử Tollens.",
                    "Có thể dùng phản ứng tráng bạc để phân biệt dung dịch glucose và dung dịch fructose.",
                ],
                "correct_answer_json": {"values": [True, True, True, False]},
                "points": 1.0,
                "explanation_markdown": (
                    "- **a) Đúng:** Glucose là polyhydroxy aldehyde; fructose là polyhydroxy ketone.\n"
                    "- **b) Đúng:** Cả hai đều có nhiều nhóm $-\\text{OH}$ liền kề nên tạo phức đồng(II) màu xanh lam.\n"
                    "- **c) Đúng:** Trong môi trường kiềm của thuốc thử Tollens, fructose chuyển hóa thuận nghịch thành glucose nên cả hai đều tráng bạc.\n"
                    "- **d) Sai:** Muốn phân biệt glucose và fructose phải dùng **nước bromine** (glucose làm mất màu nước bromine, fructose thì không)."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c12-01-q15",
                "sort_order": 21,
                "question_type": "true_false",
                "part_number": 2,
                "chapter": "Chương III: Hợp chất chứa Nitrogen & Polymer",
                "difficulty": "medium",
                "prompt_markdown": "Xét tripeptide mạch hở $\\text{Gly}-\\text{Ala}-\\text{Gly}$ được tạo thành từ glycine ($M = 75$) và alanine ($M = 89$).",
                "options_json": [
                    "Phân tử tripeptide này chứa $2$ liên kết peptide ($-\\text{CO}-\\text{NH}-$).",
                    "Phân tử khối của tripeptide $\\text{Gly}-\\text{Ala}-\\text{Gly}$ bằng $203$.",
                    "Khi thủy phân hoàn toàn $1\\text{ mol}$ $\\text{Gly}-\\text{Ala}-\\text{Gly}$ trong dung dịch $\\text{NaOH}$ dư cần dùng $3\\text{ mol}$ $\\text{NaOH}$.",
                    "Dung dịch tripeptide này không cho phản ứng màu biuret với $\\text{Cu(OH)}_2$ trong môi trường kiềm.",
                ],
                "correct_answer_json": {"values": [True, True, True, False]},
                "points": 1.0,
                "explanation_markdown": (
                    "- **a) Đúng:** Tripeptide có $3$ gốc $\\alpha$-amino acid nên có $3 - 1 = 2$ liên kết peptide.\n"
                    "- **b) Đúng:** $M = 2\\times 75 + 89 - 2\\times 18 = 150 + 89 - 36 = 203$.\n"
                    "- **c) Đúng:** Thủy phân tạo $2\\text{ mol}$ muối $\\text{Gly}-\\text{Na}$ và $1\\text{ mol}$ $\\text{Ala}-\\text{Na}$, tiêu tốn $3\\text{ mol}$ $\\text{NaOH}$.\n"
                    "- **d) Sai:** Peptide có từ $2$ liên kết peptide trở lên (tripeptide trở lên) đều có **phản ứng màu biuret** tạo phức màu tím."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c12-01-q16",
                "sort_order": 22,
                "question_type": "true_false",
                "part_number": 2,
                "chapter": "Chương IV: Điện hóa học & Đại cương Kim loại",
                "difficulty": "hard",
                "prompt_markdown": (
                    "Điện phân $200\\text{ mL}$ dung dịch $\\text{CuSO}_4$ với điện cực trơ bằng dòng điện một chiều có cường độ không đổi $I = 9{,}65\\text{ A}$ "
                    "trong thời gian $t = 1000\\text{ giây}$ (biết hằng số Faraday $F = 96\\,500\\text{ C/mol}$, $M_{\\text{Cu}} = 64$, lượng $\\text{Cu}^{2+}$ dư)."
                ),
                "options_json": [
                    "Số mol electron trao đổi ở mỗi điện cực là $0{,}10\\text{ mol}$.",
                    "Tại cathode xảy ra quá trình khử ion $\\text{Cu}^{2+}$ thành kim loại $\\text{Cu}$.",
                    "Khối lượng kim loại $\\text{Cu}$ bám lên cathode bằng $3{,}2\\text{ gam}$.",
                    "Tại anode thu được khí $\\text{H}_2$ thoát ra.",
                ],
                "correct_answer_json": {"values": [True, True, True, False]},
                "points": 1.0,
                "explanation_markdown": (
                    "- **a) Đúng:** $n_e = \\frac{It}{F} = \\frac{9{,}65 \\times 1000}{96\\,500} = 0{,}10\\text{ mol}$.\n"
                    "- **b) Đúng:** Tại cực âm (cathode): $\\text{Cu}^{2+} + 2e \\rightarrow \\text{Cu}$.\n"
                    "- **c) Đúng:** $n_{\\text{Cu}} = \\frac{0{,}10}{2} = 0{,}05\\text{ mol} \\implies m_{\\text{Cu}} = 0{,}05 \\times 64 = 3{,}2\\text{ gam}$.\n"
                    "- **d) Sai:** Tại anode (điện cực dương), nước bị oxi hóa sinh ra khí **oxygen ($\\text{O}_2$)**."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            # --- PHẦN III: TRẢ LỜI NGẮN (6 câu x 0.25 = 1.5đ) ---
            {
                "id": "c12-01-q17",
                "sort_order": 23,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương I: Ester – Lipid",
                "difficulty": "medium",
                "prompt_markdown": (
                    "Xà phòng hóa hoàn toàn $22{,}2\\text{ gam}$ hỗn hợp gồm methyl acetate ($\\text{CH}_3\\text{COOCH}_3$, $M = 74$) "
                    "và ethyl formate ($\\text{HCOOC}_2\\text{H}_5$, $M = 74$) bằng dung dịch $\\text{NaOH}$ vừa đủ. "
                    "Tính thể tích dung dịch $\\text{NaOH}\\;1{,}0\\text{ M}$ đã dùng (đơn vị $\\text{mL}$)."
                ),
                "options_json": {"unit": "mL", "placeholder": "Nhập thể tích (VD: 300)"},
                "correct_answer_json": {
                    "accepted": ["300", "300.0", "300,0"],
                    "numeric_value": 300.0,
                    "tolerance": 0.5,
                },
                "points": 0.25,
                "explanation_markdown": (
                    "Hai ester đồng phân đều có $M = 74$: $n_{\\text{ester}} = \\frac{22{,}2}{74} = 0{,}30\\text{ mol}$. "
                    "Do là ester đơn chức nên $n_{\\text{NaOH}} = 0{,}30\\text{ mol} \\implies V = \\frac{0{,}30}{1{,}0} = 0{,}3\\text{ lít} = 300\\text{ mL}$."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c12-01-q18",
                "sort_order": 24,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương II: Carbohydrate",
                "difficulty": "medium",
                "prompt_markdown": (
                    "Lên men $90\\text{ gam}$ glucose ($M = 180$) thành ethanol ($M = 46$) với hiệu suất $80\\%$: "
                    "$\\text{C}_6\\text{H}_{12}\\text{O}_6 \\xrightarrow{\\text{men}} 2\\text{C}_2\\text{H}_5\\text{OH} + 2\\text{CO}_2$. "
                    "Khối lượng ethanol thu được bằng bao nhiêu gam?"
                ),
                "options_json": {"unit": "g", "placeholder": "Nhập khối lượng (VD: 36,8)"},
                "correct_answer_json": {
                    "accepted": ["36,8", "36.8"],
                    "numeric_value": 36.8,
                    "tolerance": 0.05,
                },
                "points": 0.25,
                "explanation_markdown": (
                    "$n_{\\text{glucose}} = \\frac{90}{180} = 0{,}5\\text{ mol}$. "
                    "$n_{\\text{C}_2\\text{H}_5\\text{OH}} = 2 \\times 0{,}5 \\times 0{,}80 = 0{,}80\\text{ mol} \\implies m = 0{,}80 \\times 46 = 36{,}8\\text{ gam}$."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c12-01-q19",
                "sort_order": 25,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương III: Hợp chất chứa Nitrogen & Polymer",
                "difficulty": "medium",
                "prompt_markdown": (
                    "Cho $15{,}0\\text{ gam}$ glycine ($\\text{H}_2\\text{NCH}_2\\text{COOH}$, $M = 75$) tác dụng hoàn toàn với dung dịch $\\text{HCl}$ dư. "
                    "Cô cạn dung dịch sau phản ứng thu được bao nhiêu gam muối khan ($M_{\\text{HCl}} = 36{,}5$)?"
                ),
                "options_json": {"unit": "g", "placeholder": "Nhập khối lượng (VD: 22,3)"},
                "correct_answer_json": {
                    "accepted": ["22,3", "22.3"],
                    "numeric_value": 22.3,
                    "tolerance": 0.05,
                },
                "points": 0.25,
                "explanation_markdown": (
                    "$n_{\\text{Gly}} = \\frac{15{,}0}{75} = 0{,}20\\text{ mol}$. "
                    "Muối thu được là $\\text{ClH}_3\\text{NCH}_2\\text{COOH}$ có $M = 75 + 36{,}5 = 111{,}5$. "
                    "Khối lượng muối $= 0{,}20 \\times 111{,}5 = 22{,}3\\text{ gam}$."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c12-01-q20",
                "sort_order": 26,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương IV: Điện hóa học & Đại cương Kim loại",
                "difficulty": "hard",
                "prompt_markdown": (
                    "Nhúng một thanh sắt ($\\text{Fe}$, $M = 56$) vào $200\\text{ mL}$ dung dịch $\\text{CuSO}_4\\;0{,}5\\text{ M}$. "
                    "Sau khi phản ứng xảy ra hoàn toàn, nhấc thanh sắt ra rửa sạch và sấy khô. Khối lượng thanh sắt tăng thêm bao nhiêu gam ($M_{\\text{Cu}} = 64$)?"
                ),
                "options_json": {"unit": "g", "placeholder": "Nhập độ tăng khối lượng (VD: 0,8)"},
                "correct_answer_json": {
                    "accepted": ["0,8", "0.8"],
                    "numeric_value": 0.8,
                    "tolerance": 0.01,
                },
                "points": 0.25,
                "explanation_markdown": (
                    "$n_{\\text{CuSO}_4} = 0{,}2 \\times 0{,}5 = 0{,}10\\text{ mol}$. "
                    "Theo phương trình $\\text{Fe} + \\text{Cu}^{2+} \\rightarrow \\text{Fe}^{2+} + \\text{Cu}$: "
                    "$\\Delta m_{\\text{tăng}} = n_{\\text{Cu}}(64 - 56) = 0{,}10 \\times 8 = 0{,}8\\text{ gam}$."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c12-01-sa05",
                "sort_order": 27,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương III: Hợp chất chứa Nitrogen & Polymer",
                "difficulty": "medium",
                "prompt_markdown": (
                    "Phân tử khối của một mắt xích PVC (poly(vinyl chloride), $-\\text{CH}_2-\\text{CHCl}-$) bằng bao nhiêu ($\\text{C} = 12, \\text{H} = 1, \\text{Cl} = 35{,}5$)?"
                ),
                "options_json": {"unit": "amu", "placeholder": "VD: 62,5"},
                "correct_answer_json": {
                    "accepted": ["62,5", "62.5"],
                    "numeric_value": 62.5,
                    "tolerance": 0.05,
                },
                "points": 0.25,
                "explanation_markdown": (
                    "Công thức một mắt xích PVC là $-\\text{C}_2\\text{H}_3\\text{Cl}-$, có $M = 2 \\times 12 + 3 \\times 1 + 35{,}5 = 62{,}5$."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c12-01-sa06",
                "sort_order": 28,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương IV: Điện hóa học & Đại cương Kim loại",
                "difficulty": "medium",
                "prompt_markdown": (
                    "Cho các thế điện cực chuẩn $E^\\circ_{\\text{Mg}^{2+}/\\text{Mg}} = -2{,}37\\text{ V}$ và $E^\\circ_{\\text{Ag}^+/\\text{Ag}} = +0{,}80\\text{ V}$. "
                    "Suất điện động chuẩn của pin Galvani $\\text{Mg} - \\text{Ag}$ bằng bao nhiêu Volt?"
                ),
                "options_json": {"unit": "V", "placeholder": "VD: 3,17"},
                "correct_answer_json": {
                    "accepted": ["3,17", "3.17"],
                    "numeric_value": 3.17,
                    "tolerance": 0.01,
                },
                "points": 0.25,
                "explanation_markdown": (
                    "$E^\\circ_{\\text{pin}} = E^\\circ_{\\text{cathode}} - E^\\circ_{\\text{anode}} = +0{,}80 - (-2{,}37) = 3{,}17\\text{ V}$."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
        ],
    },
    # =========================================================================
    # 2. HÓA HỌC 11 — ĐỀ THI TỔNG HỢP (GẮN KẾT LAB CHUẨN ĐỘ ACID – BASE)
    # =========================================================================
    {
        "id": "exam-chem-11-final-2026-01",
        "slug": "hoa-hoc-11-thi-thu-tong-hop-01",
        "title": "Đề thi tổng hợp Hóa Học 11 — Cân bằng, Chuẩn độ & Hóa hữu cơ",
        "description": (
            "Đề kiểm tra tổng hợp Hóa Học 11 GDPT 2018 gồm 5 câu hỏi chuẩn độ pH liên kết trực tiếp "
            "với Phòng Lab Chuẩn độ Acid – Base 2D, cùng các chuyên đề Nitrogen – Sulfur, Hydrocarbon và Dẫn xuất Oxygen."
        ),
        "subject_id": "chemistry",
        "grade": 11,
        "exam_type": "final",
        "duration_minutes": 50,
        "total_points": 10.0,
        "is_published": True,
        "questions": [
            # --- PHẦN I: TRẮC NGHIỆM (18 câu x 0.25 = 4.5đ) ---
            {
                "id": "c11-01-q01",
                "sort_order": 1,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương I: Cân bằng hóa học & Chuẩn độ",
                "difficulty": "easy",
                "prompt_markdown": "Theo thuyết Brønsted – Lowry, chất nào sau đây đóng vai trò là **base** khi tan trong nước?",
                "options_json": ["$\\text{HCl}$", "$\\text{NH}_3$", "$\\text{CH}_3\\text{COOH}$", "$\\text{HNO}_3$"],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "Trong nước, $\\text{NH}_3 + \\text{H}_2\\text{O} \\rightleftharpoons \\text{NH}_4^+ + \\text{OH}^-$: $\\text{NH}_3$ nhận proton $\\text{H}^+$ nên là base.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c11-01-q02",
                "sort_order": 2,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương I: Cân bằng hóa học & Chuẩn độ",
                "difficulty": "easy",
                "prompt_markdown": "Khi chuẩn độ dung dịch $\\text{HCl}$ bằng dung dịch chuẩn $\\text{NaOH}$ dùng chỉ thị **Phenolphthalein**, tại điểm kết thúc chuẩn độ dung dịch trong bình tam giác chuyển từ:",
                "options_json": [
                    "Hồng sang không màu",
                    "Không màu sang hồng nhạt bền",
                    "Đỏ sang vàng",
                    "Xanh sang đỏ",
                ],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "Trong môi trường acid ($\\text{pH} < 8{,}2$), phenolphthalein không màu; ngay sau điểm tương đương khi dư nhẹ $\\text{NaOH}$ ($\\text{pH} > 8{,}2$), dung dịch hóa hồng nhạt bền.",
                "lab_lesson_id": "chem-11-titration",
                "lab_sim_type": "acid_base_titration",
                "lab_preset_json": {"acidConc": 0.1, "acidVol": 25, "baseConc": 0.1, "indicator": "phenolphthalein"},
            },
            {
                "id": "c11-01-q03",
                "sort_order": 3,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương I: Cân bằng hóa học & Chuẩn độ",
                "difficulty": "medium",
                "prompt_markdown": "Dung dịch $\\text{HCl}$ nồng độ $0{,}01\\text{ M}$ ở $25^\\circ\\text{C}$ có giá trị $\\text{pH}$ bằng:",
                "options_json": ["$1$", "$2$", "$12$", "$0{,}01$"],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "$\\text{HCl}$ điện li hoàn toàn nên $[\\text{H}^+] = 0{,}01 = 10^{-2}\\text{ M} \\implies \\text{pH} = -\\log(10^{-2}) = 2$.",
                "lab_lesson_id": "chem-11-titration",
                "lab_sim_type": "acid_base_titration",
                "lab_preset_json": {"acidConc": 0.01, "acidVol": 25, "baseConc": 0.05, "indicator": "litmus"},
            },
            {
                "id": "c11-01-q04",
                "sort_order": 4,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương II: Nitrogen và Sulfur",
                "difficulty": "easy",
                "prompt_markdown": "Khí $\\text{N}_2$ khá trơ về mặt hóa học ở nhiệt độ thường chủ yếu do nguyên nhân nào sau đây?",
                "options_json": [
                    "Phân tử có liên kết ba $\\text{N}\\equiv\\text{N}$ bền vững với năng lượng liên kết lớn.",
                    "Nguyên tử nitrogen có độ âm điện nhỏ nhất trong nhóm VA.",
                    "Phân tử nitrogen có khối lượng phân tử nhỏ.",
                    "Nitrogen là chất khí không tan trong nước.",
                ],
                "correct_answer_json": {"index": 0},
                "points": 0.25,
                "explanation_markdown": "Liên kết ba $\\text{N}\\equiv\\text{N}$ có năng lượng liên kết rất lớn ($945\\text{ kJ/mol}$), làm $\\text{N}_2$ bền vững ở nhiệt độ thường.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c11-01-q05",
                "sort_order": 5,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương II: Nitrogen và Sulfur",
                "difficulty": "easy",
                "prompt_markdown": "Khi pha loãng dung dịch $\\text{H}_2\\text{SO}_4$ đặc trong phòng thí nghiệm, cách làm nào sau đây **đúng** và an toàn?",
                "options_json": [
                    "Rót nhanh nước vào bình chứa acid đặc.",
                    "Rót từ từ acid đặc vào nước và khuấy nhẹ bằng đũa thủy tinh.",
                    "Đun nóng acid đặc trước khi rót nước vào.",
                    "Rót đồng thời nước và acid vào nhau từ trên cao.",
                ],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "Do $\\text{H}_2\\text{SO}_4$ đặc nặng hơn nước và tỏa nhiệt rất mạnh khi hòa tan, phải rót từ từ acid vào nước và khuấy đều.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c11-01-q06",
                "sort_order": 6,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương II: Nitrogen và Sulfur",
                "difficulty": "medium",
                "prompt_markdown": "Hiện tượng phú dưỡng (eutrophication) ở ao hồ xảy ra chủ yếu do nước bị dư thừa hợp chất của nguyên tố nào?",
                "options_json": [
                    "Nitrogen ($\\text{N}$) và Phosphorus ($\\text{P}$)",
                    "Natri ($\\text{Na}$) và Kali ($\\text{K}$)",
                    "Canxi ($\\text{Ca}$) và Magie ($\\text{Mg}$)",
                    "Sắt ($\\text{Fe}$) và Đồng ($\\text{Cu}$)",
                ],
                "correct_answer_json": {"index": 0},
                "points": 0.25,
                "explanation_markdown": "Dư thừa nguồn dinh dưỡng chứa hợp chất của Nitrogen ($\\text{NO}_3^-, \\text{NH}_4^+$) và Phosphorus ($\\text{PO}_4^{3-}$) làm tảo nở hoa gây phú dưỡng.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c11-01-q07",
                "sort_order": 7,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương III: Đại cương Hóa hữu cơ & Hydrocarbon",
                "difficulty": "easy",
                "prompt_markdown": "Trên phổ hồng ngoại (IR), nhóm chức nào thường có đỉnh hấp thụ đặc trưng rất tù và rộng ở vùng $3200 - 3600\\text{ cm}^{-1}$?",
                "options_json": ["Nhóm $-\\text{OH}$ của alcohol", "Nhóm $\\text{C}=\\text{O}$ của ketone", "Liên kết $\\text{C}=\\text{C}$ của alkene", "Liên kết $\\text{C}-\\text{H}$ của alkane"],
                "correct_answer_json": {"index": 0},
                "points": 0.25,
                "explanation_markdown": "Liên kết $\\text{O}-\\text{H}$ có liên kết hydrogen của alcohol cho dải hấp thụ rộng đặc trưng ở $3200 - 3600\\text{ cm}^{-1}$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c11-01-q08",
                "sort_order": 8,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương III: Đại cương Hóa hữu cơ & Hydrocarbon",
                "difficulty": "easy",
                "prompt_markdown": "Alkene nào sau đây có đồng phân hình học (cis – trans)?",
                "options_json": ["Ethene ($\\text{CH}_2=\\text{CH}_2$)", "Propene ($\\text{CH}_2=\\text{CH}-\\text{CH}_3$)", "But-2-ene ($\\text{CH}_3-\\text{CH}=\\text{CH}-\\text{CH}_3$)", "2-methylpropene"],
                "correct_answer_json": {"index": 2},
                "points": 0.25,
                "explanation_markdown": "Ở but-2-ene, mỗi nguyên tử C ở liên kết đôi đều gắn với $2$ nhóm thế khác nhau ($-\\text{H}$ và $-\\text{CH}_3$) nên có đồng phân cis – trans.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c11-01-q09",
                "sort_order": 9,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương III: Đại cương Hóa hữu cơ & Hydrocarbon",
                "difficulty": "medium",
                "prompt_markdown": "Alkyne nào sau đây tác dụng được với dung dịch $\\text{AgNO}_3$ trong $\\text{NH}_3$ tạo kết tủa màu vàng nhạt?",
                "options_json": ["But-2-yne", "Pent-2-yne", "Propyne ($\\text{CH}\\equiv\\text{C}-\\text{CH}_3$)", "Hex-3-yne"],
                "correct_answer_json": {"index": 2},
                "points": 0.25,
                "explanation_markdown": "Chỉ alk-1-yne có nguyên tử H linh động ở liên kết ba đầu mạch ($-\\text{C}\\equiv\\text{CH}$) như propyne mới phản ứng thế với $\\text{AgNO}_3/\\text{NH}_3$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c11-01-q10",
                "sort_order": 10,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương IV: Dẫn xuất chứa Oxygen",
                "difficulty": "easy",
                "prompt_markdown": "Alcohol bậc hai nào sau đây khi bị oxi hóa nhẹ bởi $\\text{CuO}$ đun nóng tạo thành ketone?",
                "options_json": ["Ethanol", "Propan-1-ol", "Propan-2-ol", "2-methylpropan-1-ol"],
                "correct_answer_json": {"index": 2},
                "points": 0.25,
                "explanation_markdown": "Propan-2-ol ($\\text{CH}_3-\\text{CH(OH)}-\\text{CH}_3$) là alcohol bậc hai nên bị oxi hóa thành acetone (ketone).",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c11-01-q11",
                "sort_order": 11,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương IV: Dẫn xuất chứa Oxygen",
                "difficulty": "easy",
                "prompt_markdown": "Chất nào sau đây vừa phản ứng được với kim loại $\\text{Na}$, vừa phản ứng được với dung dịch $\\text{NaOH}$?",
                "options_json": ["Ethanol", "Phenol ($\\text{C}_6\\text{H}_5\\text{OH}$)", "Benzyl alcohol", "Propan-1-ol"],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "Phenol có tính acid yếu nên phản ứng được cả với $\\text{Na}$ và dung dịch kiềm $\\text{NaOH}$, còn các alcohol thông thường không tác dụng với $\\text{NaOH}$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c11-01-q12",
                "sort_order": 12,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương IV: Dẫn xuất chứa Oxygen",
                "difficulty": "medium",
                "prompt_markdown": "Phản ứng nào sau đây chứng minh tính acid của acetic acid ($\\text{CH}_3\\text{COOH}$) mạnh hơn carbonic acid ($\\text{H}_2\\text{CO}_3$)?",
                "options_json": [
                    "$\\text{CH}_3\\text{COOH}$ làm quỳ tím hóa đỏ.",
                    "$\\text{CH}_3\\text{COOH}$ tác dụng với $\\text{CaCO}_3$ giải phóng khí $\\text{CO}_2$.",
                    "$\\text{CH}_3\\text{COOH}$ phản ứng với kim loại $\\text{Zn}$ giải phóng $\\text{H}_2$.",
                    "$\\text{CH}_3\\text{COOH}$ tác dụng với $\\text{C}_2\\text{H}_5\\text{OH}$ tạo ester.",
                ],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "Acid mạnh đẩy acid yếu ra khỏi muối: $2\\text{CH}_3\\text{COOH} + \\text{CaCO}_3 \\rightarrow (\\text{CH}_3\\text{COO})_2\\text{Ca} + \\text{CO}_2\\uparrow + \\text{H}_2\\text{O}$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            # --- PHẦN II: ĐÚNG / SAI (4 câu x 1.0 = 4.0đ) ---
            {
                "id": "c11-01-q13",
                "sort_order": 13,
                "question_type": "true_false",
                "part_number": 2,
                "chapter": "Chương I: Cân bằng hóa học & Chuẩn độ",
                "difficulty": "medium",
                "prompt_markdown": (
                    "Thực hiện thí nghiệm chuẩn độ $25{,}0\\text{ mL}$ dung dịch $\\text{HCl}$ nồng độ $0{,}10\\text{ M}$ bằng dung dịch chuẩn $\\text{NaOH}$ nồng độ $0{,}10\\text{ M}$ "
                    "với chất chỉ thị phenolphthalein ở $25^\\circ\\text{C}$."
                ),
                "options_json": [
                    "Trước khi nhỏ $\\text{NaOH}$, giá trị $\\text{pH}$ của dung dịch $\\text{HCl}$ trong bình tam giác bằng $1{,}0$.",
                    "Thể tích dung dịch $\\text{NaOH}$ cần dùng để đạt điểm tương đương là $25{,}0\\text{ mL}$.",
                    "Tại điểm tương đương, dung dịch trong bình tam giác có $\\text{pH} = 7{,}0$.",
                    "Nếu thay phenolphthalein bằng methyl da cam (đổi màu ở $\\text{pH } 3{,}1 - 4{,}4$), màu dung dịch sẽ chuyển từ vàng sang đỏ khi dư $\\text{NaOH}$.",
                ],
                "correct_answer_json": {"values": [True, True, True, False]},
                "points": 1.0,
                "explanation_markdown": (
                    "- **a) Đúng:** $[\\text{H}^+] = 0{,}10\\text{ M} \\implies \\text{pH} = 1{,}0$.\n"
                    "- **b) Đúng:** $V_{\\text{NaOH}} = \\frac{C_a V_a}{C_b} = \\frac{0{,}10 \\times 25{,}0}{0{,}10} = 25{,}0\\text{ mL}$.\n"
                    "- **c) Đúng:** Chuẩn độ acid mạnh bằng base mạnh tạo muối trung tính $\\text{NaCl}$ nên tại điểm tương đương $\\text{pH} = 7{,}0$.\n"
                    "- **d) Sai:** Methyl da cam có màu **đỏ** trong môi trường acid ($\\text{pH} < 3{,}1$) và chuyển sang màu **vàng** khi $\\text{pH} > 4{,}4$ (từ đỏ sang vàng, không phải vàng sang đỏ)."
                ),
                "lab_lesson_id": "chem-11-titration",
                "lab_sim_type": "acid_base_titration",
                "lab_preset_json": {"acidConc": 0.1, "acidVol": 25, "baseConc": 0.1, "indicator": "phenolphthalein"},
            },
            {
                "id": "c11-01-q14",
                "sort_order": 14,
                "question_type": "true_false",
                "part_number": 2,
                "chapter": "Chương I: Cân bằng hóa học & Chuẩn độ",
                "difficulty": "medium",
                "prompt_markdown": (
                    "Xét cân bằng tổng hợp ammonia trong công nghiệp (quy trình Haber): "
                    "$\\text{N}_2(g) + 3\\text{H}_2(g) \\rightleftharpoons 2\\text{NH}_3(g) \\quad \\Delta_r H^\\circ_{298} = -91{,}8\\text{ kJ}$."
                ),
                "options_json": [
                    "Phản ứng thuận là phản ứng tỏa nhiệt.",
                    "Khi tăng áp suất chung của hệ ở nhiệt độ không đổi, cân bằng chuyển dịch theo chiều thuận.",
                    "Khi tăng nhiệt độ của hệ, cân bằng chuyển dịch theo chiều thuận tạo thêm $\\text{NH}_3$.",
                    "Chất xúc tác sắt hoạt hóa giúp cân bằng nhanh đạt tới trạng thái ổn định nhưng không làm thay đổi hằng số cân bằng $K_C$.",
                ],
                "correct_answer_json": {"values": [True, True, False, True]},
                "points": 1.0,
                "explanation_markdown": (
                    "- **a) Đúng:** $\\Delta_r H^\\circ < 0$ là phản ứng tỏa nhiệt.\n"
                    "- **b) Đúng:** Chiều thuận làm giảm số mol khí (từ $4\\text{ mol}$ xuống $2\\text{ mol}$), nên tăng áp suất đẩy cân bằng theo chiều thuận.\n"
                    "- **c) Sai:** Tăng nhiệt độ làm cân bằng chuyển dịch theo chiều thu nhiệt (chiều nghịch).\n"
                    "- **d) Đúng:** Xúc tác làm tăng tốc độ phản ứng thuận và nghịch như nhau, không làm chuyển dịch cân bằng và không đổi $K_C$."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c11-01-q15",
                "sort_order": 15,
                "question_type": "true_false",
                "part_number": 2,
                "chapter": "Chương II: Nitrogen và Sulfur",
                "difficulty": "medium",
                "prompt_markdown": "Cho $6{,}4\\text{ gam}$ đồng ($\\text{Cu}$, $M = 64$) tác dụng hoàn toàn với lượng dư dung dịch $\\text{H}_2\\text{SO}_4$ đặc, nóng.",
                "options_json": [
                    "Trong phản ứng này, $\\text{H}_2\\text{SO}_4$ đặc đóng vai trò chất oxi hóa.",
                    "Sản phẩm khí không màu mùi hắc thoát ra là khí $\\text{SO}_2$.",
                    "Số mol khí $\\text{SO}_2$ thu được bằng $0{,}10\\text{ mol}$.",
                    "Khí $\\text{H}_2$ cũng được giải phóng đồng thời trong phản ứng này.",
                ],
                "correct_answer_json": {"values": [True, True, True, False]},
                "points": 1.0,
                "explanation_markdown": (
                    "- **a) Đúng:** Phương trình: $\\text{Cu} + 2\\text{H}_2\\text{SO}_4\\text{ (đặc)} \\xrightarrow{t^\\circ} \\text{CuSO}_4 + \\text{SO}_2\\uparrow + 2\\text{H}_2\\text{O}$.\n"
                    "- **b) Đúng:** $\\text{SO}_2$ là khí không màu, mùi hắc.\n"
                    "- **c) Đúng:** $n_{\\text{Cu}} = \\frac{6{,}4}{64} = 0{,}10\\text{ mol} \\implies n_{\\text{SO}_2} = 0{,}10\\text{ mol}$.\n"
                    "- **d) Sai:** $\\text{H}_2\\text{SO}_4$ đặc oxi hóa kim loại lên số oxi hóa cao và khử $\\text{S}^{+6}$ thành $\\text{SO}_2$, không sinh ra $\\text{H}_2$."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c11-01-q16",
                "sort_order": 16,
                "question_type": "true_false",
                "part_number": 2,
                "chapter": "Chương IV: Dẫn xuất chứa Oxygen",
                "difficulty": "medium",
                "prompt_markdown": "Xét hai hợp chất carbonyl: ethanal ($\\text{CH}_3\\text{CHO}$, $M = 44$) và propanone ($\\text{CH}_3\\text{COCH}_3$, $M = 58$).",
                "options_json": [
                    "Ethanal thuộc loại aldehyde còn propanone thuộc loại ketone.",
                    "Cả hai chất đều có thể bị khử bởi $\\text{NaBH}_4$ hoặc $\\text{LiAlH}_4$ tạo thành alcohol tương ứng.",
                    "Chỉ ethanal tham gia phản ứng tạo kết tủa bạc với thuốc thử Tollens.",
                    "Cả hai chất đều phản ứng tạo kết tủa vàng iodoform ($\\text{CHI}_3$) với $\\text{I}_2/\\text{NaOH}$.",
                ],
                "correct_answer_json": {"values": [True, True, True, True]},
                "points": 1.0,
                "explanation_markdown": (
                    "- **a) Đúng:** $\\text{CH}_3\\text{CHO}$ có nhóm $-\\text{CHO}$, $\\text{CH}_3\\text{COCH}_3$ có nhóm $-\\text{CO}-$.\n"
                    "- **b) Đúng:** Aldehyde bị khử tạo alcohol bậc I, ketone bị khử tạo alcohol bậc II.\n"
                    "- **c) Đúng:** Ketone không tráng bạc với thuốc thử Tollens.\n"
                    "- **d) Đúng:** Cả $\\text{CH}_3\\text{CHO}$ và $\\text{CH}_3\\text{COCH}_3$ đều có nhóm $\\text{CH}_3\\text{CO}-$ nên đều tạo kết tủa vàng $\\text{CHI}_3$."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            # --- PHẦN III: TRẢ LỜI NGẮN (4 câu x 0.75 = 3.0đ) ---
            {
                "id": "c11-01-q17",
                "sort_order": 17,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương I: Cân bằng hóa học & Chuẩn độ",
                "difficulty": "medium",
                "prompt_markdown": (
                    "Chuẩn độ $20{,}0\\text{ mL}$ dung dịch $\\text{HCl}$ nồng độ $0{,}15\\text{ M}$ bằng dung dịch chuẩn $\\text{NaOH}$ nồng độ $0{,}10\\text{ M}$ "
                    "với chất chỉ thị Methyl da cam. Thể tích dung dịch $\\text{NaOH}$ cần dùng tại điểm tương đương bằng bao nhiêu $\\text{mL}$?"
                ),
                "options_json": {"unit": "mL", "placeholder": "Nhập thể tích (VD: 30)"},
                "correct_answer_json": {
                    "accepted": ["30", "30.0", "30,0"],
                    "numeric_value": 30.0,
                    "tolerance": 0.1,
                },
                "points": 0.75,
                "explanation_markdown": (
                    "Tại điểm tương đương: $C_a V_a = C_b V_b \\implies V_{\\text{NaOH}} = \\frac{0{,}15 \\times 20{,}0}{0{,}10} = 30{,}0\\text{ mL}$."
                ),
                "lab_lesson_id": "chem-11-titration",
                "lab_sim_type": "acid_base_titration",
                "lab_preset_json": {"acidConc": 0.15, "acidVol": 20, "baseConc": 0.1, "indicator": "methyl_orange"},
            },
            {
                "id": "c11-01-q18",
                "sort_order": 18,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương I: Cân bằng hóa học & Chuẩn độ",
                "difficulty": "medium",
                "prompt_markdown": (
                    "Lấy $25{,}0\\text{ mL}$ dung dịch $\\text{HCl}$ chưa biết nồng độ chuẩn độ bằng dung dịch chuẩn $\\text{NaOH}\\;0{,}10\\text{ M}$ "
                    "(chỉ thị Phenolphthalein). Khi nhỏ vừa đúng $37{,}5\\text{ mL}$ $\\text{NaOH}$ thì đạt điểm tương đương. "
                    "Tính nồng độ mol của dung dịch $\\text{HCl}$ ban đầu (đơn vị $\\text{mol/L}$)."
                ),
                "options_json": {"unit": "M", "placeholder": "Nhập nồng độ (VD: 0.15)"},
                "correct_answer_json": {
                    "accepted": ["0.15", "0,15"],
                    "numeric_value": 0.15,
                    "tolerance": 0.005,
                },
                "points": 0.75,
                "explanation_markdown": (
                    "$C_{\\text{HCl}} = \\frac{C_{\\text{NaOH}} \\cdot V_{\\text{NaOH}}}{V_{\\text{HCl}}} = \\frac{0{,}10 \\times 37{,}5}{25{,}0} = 0{,}15\\text{ M}$."
                ),
                "lab_lesson_id": "chem-11-titration",
                "lab_sim_type": "acid_base_titration",
                "lab_preset_json": {"acidConc": 0.15, "acidVol": 25, "baseConc": 0.1, "indicator": "phenolphthalein"},
            },
            {
                "id": "c11-01-q19",
                "sort_order": 19,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương I: Cân bằng hóa học & Chuẩn độ",
                "difficulty": "hard",
                "prompt_markdown": (
                    "Cho $25{,}0\\text{ mL}$ dung dịch $\\text{HCl}\\;0{,}20\\text{ M}$ vào bình tam giác rồi nhỏ từ từ $25{,}0\\text{ mL}$ dung dịch $\\text{NaOH}\\;0{,}10\\text{ M}$ "
                    "(chỉ thị quỳ tím). Tính giá trị $\\text{pH}$ của dung dịch thu được sau khi trộn (làm tròn đến hàng phần trăm)."
                ),
                "options_json": {"unit": "pH", "placeholder": "Nhập pH (VD: 1.30)"},
                "correct_answer_json": {
                    "accepted": ["1.3", "1,3", "1.30", "1,30"],
                    "numeric_value": 1.3,
                    "tolerance": 0.02,
                },
                "points": 0.75,
                "explanation_markdown": (
                    "$n_{\\text{H}^+} = 0{,}025 \\times 0{,}20 = 0{,}005\\text{ mol}$; $n_{\\text{OH}^-} = 0{,}025 \\times 0{,}10 = 0{,}0025\\text{ mol}$. "
                    "Sau phản ứng còn dư $n_{\\text{H}^+} = 0{,}0025\\text{ mol}$ trong tổng thể tích $V = 0{,}050\\text{ lít}$. "
                    "Suy ra $[\\text{H}^+] = \\frac{0{,}0025}{0{,}050} = 0{,}05\\text{ M} \\implies \\text{pH} = -\\log(0{,}05) \\approx 1{,}30$."
                ),
                "lab_lesson_id": "chem-11-titration",
                "lab_sim_type": "acid_base_titration",
                "lab_preset_json": {"acidConc": 0.2, "acidVol": 25, "baseConc": 0.1, "indicator": "litmus"},
            },
            {
                "id": "c11-01-q20",
                "sort_order": 20,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương III: Đại cương Hóa hữu cơ & Hydrocarbon",
                "difficulty": "medium",
                "prompt_markdown": (
                    "Đốt cháy hoàn toàn $0{,}10\\text{ mol}$ một alkane $X$ thu được $0{,}40\\text{ mol}$ khí $\\text{CO}_2$. "
                    "Phân tử khối của alkane $X$ bằng bao nhiêu ($\\text{C} = 12, \\text{H} = 1$)?"
                ),
                "options_json": {"unit": "g/mol", "placeholder": "Nhập phân tử khối (VD: 58)"},
                "correct_answer_json": {
                    "accepted": ["58", "58.0", "58,0"],
                    "numeric_value": 58.0,
                    "tolerance": 0.1,
                },
                "points": 0.75,
                "explanation_markdown": (
                    "Số nguyên tử C của alkane: $n = \\frac{n_{\\text{CO}_2}}{n_X} = \\frac{0{,}40}{0{,}10} = 4$. "
                    "Vậy $X$ là butane ($\\text{C}_4\\text{H}_{10}$) có $M = 4\\times 12 + 10 = 58$."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
        ],
    },
    # =========================================================================
    # 3. HÓA HỌC 10 — ĐỀ KIỂM TRA TỔNG HỢP (CHUẨN GDPT 2018)
    # =========================================================================
    {
        "id": "exam-chem-10-midterm-2026-01",
        "slug": "hoa-hoc-10-on-tap-tong-hop-01",
        "title": "Đề ôn tập tổng hợp Hóa Học 10 — Nguyên tử, Liên kết, Enthalpy & Halogen",
        "description": (
            "Đề kiểm tra tổng hợp Hóa Học 10 GDPT 2018: Cấu tạo nguyên tử & Bảng tuần hoàn, "
            "Liên kết hóa học, Phản ứng oxi hóa – khử & Biến thiên Enthalpy, Tốc độ phản ứng & Nhóm Halogen."
        ),
        "subject_id": "chemistry",
        "grade": 10,
        "exam_type": "midterm",
        "duration_minutes": 45,
        "total_points": 10.0,
        "is_published": True,
        "questions": [
            # --- PHẦN I: TRẮC NGHIỆM (18 câu x 0.25 = 4.5đ) ---
            {
                "id": "c10-01-q01",
                "sort_order": 1,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương I: Cấu tạo nguyên tử & Bảng tuần hoàn",
                "difficulty": "easy",
                "prompt_markdown": "Cấu hình electron của nguyên tử nguyên tố Sodium (${}_{11}\\text{Na}$) ở trạng thái cơ bản là:",
                "options_json": [
                    "$1s^2 2s^2 2p^6 3s^1$",
                    "$1s^2 2s^2 2p^6 3s^2$",
                    "$1s^2 2s^2 2p^5 3s^2$",
                    "$1s^2 2s^2 2p^6 3p^1$",
                ],
                "correct_answer_json": {"index": 0},
                "points": 0.25,
                "explanation_markdown": "Với $Z = 11$, thứ tự phân bố electron là $1s^2 2s^2 2p^6 3s^1$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c10-01-q02",
                "sort_order": 2,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương I: Cấu tạo nguyên tử & Bảng tuần hoàn",
                "difficulty": "easy",
                "prompt_markdown": "Nguyên tố $X$ có số hiệu nguyên tử $Z = 17$. Vị trí của $X$ trong bảng tuần hoàn là:",
                "options_json": [
                    "Chu kì 3, nhóm VA",
                    "Chu kì 3, nhóm VIIA",
                    "Chu kì 2, nhóm VIIA",
                    "Chu kì 3, nhóm VIA",
                ],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "Cấu hình $1s^2 2s^2 2p^6 3s^2 3p^5$: có $3$ lớp electron (chu kì 3) và $7$ electron hóa trị ở phân lớp $s, p$ (nhóm VIIA).",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c10-01-q03",
                "sort_order": 3,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương I: Cấu tạo nguyên tử & Bảng tuần hoàn",
                "difficulty": "easy",
                "prompt_markdown": "Trong một chu kì, theo chiều tăng dần của điện tích hạt nhân nguyên tử, đại lượng nào sau đây nhìn chung **giảm dần**?",
                "options_json": ["Độ âm điện", "Tính phi kim", "Bán kính nguyên tử", "Năng lượng ion hóa thứ nhất"],
                "correct_answer_json": {"index": 2},
                "points": 0.25,
                "explanation_markdown": "Trong cùng chu kì, số lớp electron giữ nguyên nhưng điện tích hạt nhân tăng nên lực hút hạt nhân với lớp ngoài cùng tăng, làm bán kính nguyên tử giảm dần.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c10-01-q04",
                "sort_order": 4,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương II: Liên kết hóa học",
                "difficulty": "easy",
                "prompt_markdown": "Liên kết hóa học chủ yếu trong tinh thể muối ăn $\\text{NaCl}$ là:",
                "options_json": [
                    "Liên kết cộng hóa trị không phân cực",
                    "Liên kết cộng hóa trị phân cực",
                    "Liên kết ion",
                    "Liên kết hydrogen",
                ],
                "correct_answer_json": {"index": 2},
                "points": 0.25,
                "explanation_markdown": "$\\text{NaCl}$ hình thành từ lực hút tĩnh điện giữa cation $\\text{Na}^+$ và anion $\\text{Cl}^-$, là liên kết ion.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c10-01-q05",
                "sort_order": 5,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương II: Liên kết hóa học",
                "difficulty": "easy",
                "prompt_markdown": "Nhờ loại liên kết nào mà nước ($\\text{H}_2\\text{O}$) có nhiệt độ sôi ($100^\\circ\\text{C}$) cao hơn hẳn so với $\\text{H}_2\\text{S}$ ($-60^\\circ\\text{C}$)?",
                "options_json": ["Liên kết ion", "Liên kết hydrogen liên phân tử", "Liên kết cho – nhận", "Liên kết kim loại"],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "Giữa các phân tử nước tồn tại liên kết hydrogen bền vững $\\text{H}-\\text{O}\\cdots\\text{H}-\\text{O}$, làm tăng nhiệt độ nóng chảy và nhiệt độ sôi.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c10-01-q06",
                "sort_order": 6,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương II: Liên kết hóa học",
                "difficulty": "medium",
                "prompt_markdown": "Phân tử nào sau đây có **liên kết cộng hóa trị không phân cực**?",
                "options_json": ["$\\text{HCl}$", "$\\text{H}_2\\text{O}$", "$\\text{N}_2$", "$\\text{NH}_3$"],
                "correct_answer_json": {"index": 2},
                "points": 0.25,
                "explanation_markdown": "Phân tử $\\text{N}_2$ tạo bởi hai nguyên tử giống nhau nên hiệu độ âm điện $\\Delta\\chi = 0$, là liên kết cộng hóa trị không phân cực.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c10-01-q07",
                "sort_order": 7,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương III: Phản ứng oxi hóa – khử & Năng lượng hóa học",
                "difficulty": "easy",
                "prompt_markdown": "Số oxi hóa của nguyên tử Manganese ($\\text{Mn}$) trong hợp chất $\\text{KMnO}_4$ là:",
                "options_json": ["$+4$", "$+5$", "$+6$", "$+7$"],
                "correct_answer_json": {"index": 3},
                "points": 0.25,
                "explanation_markdown": "Đặt số oxi hóa của $\\text{Mn}$ là $x$: $+1 + x + 4(-2) = 0 \\implies x = +7$.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c10-01-q08",
                "sort_order": 8,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương III: Phản ứng oxi hóa – khử & Năng lượng hóa học",
                "difficulty": "easy",
                "prompt_markdown": "Phản ứng nào sau đây là phản ứng **tỏa nhiệt**?",
                "options_json": [
                    "Phản ứng có $\\Delta_r H^\\circ_{298} = +179{,}2\\text{ kJ}$",
                    "Phản ứng có $\\Delta_r H^\\circ_{298} = -890{,}3\\text{ kJ}$",
                    "Phản ứng nhiệt phân đá vôi $\\text{CaCO}_3$",
                    "Phản ứng quang hợp của cây xanh",
                ],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "Phản ứng tỏa nhiệt có biến thiên enthalpy chuẩn âm ($\\Delta_r H^\\circ_{298} < 0$).",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c10-01-q09",
                "sort_order": 9,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương III: Phản ứng oxi hóa – khử & Năng lượng hóa học",
                "difficulty": "medium",
                "prompt_markdown": "Cho phản ứng $\\text{Fe} + \\text{CuSO}_4 \\rightarrow \\text{FeSO}_4 + \\text{Cu}$. Chất đóng vai trò **chất khử** là:",
                "options_json": ["$\\text{Fe}$", "$\\text{CuSO}_4$", "$\\text{FeSO}_4$", "$\\text{Cu}$"],
                "correct_answer_json": {"index": 0},
                "points": 0.25,
                "explanation_markdown": "$\\text{Fe}$ nhường $2$ electron (số oxi hóa tăng từ $0$ lên $+2$) nên $\\text{Fe}$ là chất khử.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c10-01-q10",
                "sort_order": 10,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương IV: Tốc độ phản ứng & Nhóm Halogen",
                "difficulty": "easy",
                "prompt_markdown": "Khi tán nhỏ đá vôi ($\\text{CaCO}_3$) trước khi cho tác dụng với dung dịch $\\text{HCl}$, tốc độ phản ứng tăng lên do yếu tố nào?",
                "options_json": ["Nhiệt độ", "Áp suất", "Diện tích bề mặt tiếp xúc", "Nồng độ"],
                "correct_answer_json": {"index": 2},
                "points": 0.25,
                "explanation_markdown": "Nghiền nhỏ chất rắn làm tăng diện tích bề mặt tiếp xúc giữa $\\text{CaCO}_3$ và dung dịch $\\text{HCl}$, giúp phản ứng nhanh hơn.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c10-01-q11",
                "sort_order": 11,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương IV: Tốc độ phản ứng & Nhóm Halogen",
                "difficulty": "easy",
                "prompt_markdown": "Trong nhóm Halogen (từ $\\text{F}_2$ đến $\\text{I}_2$), tính oxi hóa của các đơn chất biến đổi như thế nào?",
                "options_json": ["Tăng dần", "Giảm dần", "Không thay đổi", "Tăng rồi giảm"],
                "correct_answer_json": {"index": 1},
                "points": 0.25,
                "explanation_markdown": "Từ $\\text{F}_2$ đến $\\text{I}_2$, bán kính nguyên tử tăng dần và độ âm điện giảm dần nên khả năng nhận electron (tính oxi hóa) giảm dần.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c10-01-q12",
                "sort_order": 12,
                "question_type": "multiple_choice",
                "part_number": 1,
                "chapter": "Chương IV: Tốc độ phản ứng & Nhóm Halogen",
                "difficulty": "medium",
                "prompt_markdown": "Thuốc thử dùng để nhận biết ion halide ($\\text{Cl}^-, \\text{Br}^-, \\text{I}^-$) trong dung dịch dựa vào màu sắc kết tủa khác nhau là:",
                "options_json": ["Dung dịch $\\text{AgNO}_3$", "Dung dịch $\\text{BaCl}_2$", "Dung dịch $\\text{NaOH}$", "Quỳ tím"],
                "correct_answer_json": {"index": 0},
                "points": 0.25,
                "explanation_markdown": "$\\text{AgCl}$ kết tủa trắng, $\\text{AgBr}$ kết tủa vàng nhạt, $\\text{AgI}$ kết tủa vàng đậm.",
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            # --- PHẦN II: ĐÚNG / SAI (3 câu x 1.0 = 3.0đ) ---
            {
                "id": "c10-01-q13",
                "sort_order": 13,
                "question_type": "true_false",
                "part_number": 2,
                "chapter": "Chương I: Cấu tạo nguyên tử & Bảng tuần hoàn",
                "difficulty": "medium",
                "prompt_markdown": (
                    "Trong tự nhiên, nguyên tố Chlorine ($\\text{Cl}$) có hai đồng vị bền là ${}^{35}\\text{Cl}$ (chiếm $75\\%$ số nguyên tử) "
                    "và ${}^{37}\\text{Cl}$ (chiếm $25\\%$ số nguyên tử)."
                ),
                "options_json": [
                    "Cả hai đồng vị đều có $17$ proton trong hạt nhân.",
                    "Đồng vị ${}^{37}\\text{Cl}$ có $20$ neutron trong hạt nhân.",
                    "Nguyên tử khối trung bình của Chlorine bằng $35{,}5$.",
                    "Hai đồng vị này có tính chất hóa học hoàn toàn khác nhau.",
                ],
                "correct_answer_json": {"values": [True, True, True, False]},
                "points": 1.0,
                "explanation_markdown": (
                    "- **a) Đúng:** Số hiệu nguyên tử của $\\text{Cl}$ là $Z = 17$.\n"
                    "- **b) Đúng:** $N = A - Z = 37 - 17 = 20$ neutron.\n"
                    "- **c) Đúng:** $\\overline{A}_{\\text{Cl}} = \\frac{35 \\times 75 + 37 \\times 25}{100} = 35{,}5$.\n"
                    "- **d) Sai:** Các đồng vị của cùng một nguyên tố có cùng cấu hình electron nên có tính chất hóa học tương tự nhau."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c10-01-q14",
                "sort_order": 14,
                "question_type": "true_false",
                "part_number": 2,
                "chapter": "Chương III: Phản ứng oxi hóa – khử & Năng lượng hóa học",
                "difficulty": "medium",
                "prompt_markdown": (
                    "Xét phản ứng đốt cháy khí methane: "
                    "$\\text{CH}_4(g) + 2\\text{O}_2(g) \\rightarrow \\text{CO}_2(g) + 2\\text{H}_2\\text{O}(l)$. "
                    "Cho biết nhiệt tạo thành chuẩn $\\Delta_f H^\\circ_{298}$ (kJ/mol): $\\text{CH}_4(g) = -74{,}6$; $\\text{CO}_2(g) = -393{,}5$; $\\text{H}_2\\text{O}(l) = -285{,}8$."
                ),
                "options_json": [
                    "Nhiệt tạo thành chuẩn của đơn chất $\\text{O}_2(g)$ bằng $0\\text{ kJ/mol}$.",
                    "Trong phản ứng trên, $\\text{CH}_4$ là chất khử và $\\text{O}_2$ là chất oxi hóa.",
                    "Biến thiên enthalpy chuẩn của phản ứng bằng $-890{,}5\\text{ kJ}$.",
                    "Đây là phản ứng thu nhiệt nên cần cung cấp nhiệt liên tục để duy trì sự cháy.",
                ],
                "correct_answer_json": {"values": [True, True, True, False]},
                "points": 1.0,
                "explanation_markdown": (
                    "- **a) Đúng:** Nhiệt tạo thành chuẩn của đơn chất bền nhất bằng $0$.\n"
                    "- **b) Đúng:** Carbon tăng số oxi hóa từ $-4$ lên $+4$, oxygen giảm từ $0$ xuống $-2$.\n"
                    "- **c) Đúng:** $\\Delta_r H^\\circ = (-393{,}5 + 2\\times(-285{,}8)) - (-74{,}6 + 0) = -965{,}1 + 74{,}6 = -890{,}5\\text{ kJ}$.\n"
                    "- **d) Sai:** $\\Delta_r H^\\circ < 0$ là phản ứng tỏa nhiệt mạnh; chỉ cần khơi mào ban đầu, phản ứng tự duy trì."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c10-01-q15",
                "sort_order": 15,
                "question_type": "true_false",
                "part_number": 2,
                "chapter": "Chương IV: Tốc độ phản ứng & Nhóm Halogen",
                "difficulty": "medium",
                "prompt_markdown": (
                    "Xét một phản ứng hóa học có hệ số nhiệt độ Van't Hoff $\\gamma = 2$. "
                    "Ở nhiệt độ $20^\\circ\\text{C}$, phản ứng kết thúc sau thời gian $40\\text{ phút}$."
                ),
                "options_json": [
                    "Khi tăng nhiệt độ lên $30^\\circ\\text{C}$, tốc độ phản ứng tăng lên $2$ lần.",
                    "Khi tăng nhiệt độ lên $40^\\circ\\text{C}$, tốc độ phản ứng tăng lên $4$ lần so với ở $20^\\circ\\text{C}$.",
                    "Ở $40^\\circ\\text{C}$, thời gian để phản ứng kết thúc là $10\\text{ phút}$.",
                    "Việc tăng nhiệt độ làm giảm năng lượng hoạt hóa của phản ứng nên tốc độ tăng.",
                ],
                "correct_answer_json": {"values": [True, True, True, False]},
                "points": 1.0,
                "explanation_markdown": (
                    "- **a) Đúng:** $\\frac{v_{30}}{v_{20}} = \\gamma^{(30-20)/10} = 2^1 = 2$.\n"
                    "- **b) Đúng:** $\\frac{v_{40}}{v_{20}} = 2^{(40-20)/10} = 2^2 = 4$.\n"
                    "- **c) Đúng:** Tốc độ tăng $4$ lần nên thời gian giảm $4$ lần: $t = \\frac{40}{4} = 10\\text{ phút}$.\n"
                    "- **d) Sai:** Tăng nhiệt độ làm tăng số va chạm hiệu quả; chỉ **chất xúc tác** mới làm giảm năng lượng hoạt hóa."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            # --- PHẦN III: TRẢ LỜI NGẮN (4 câu x 1.0 = 4.0đ) ---
            {
                "id": "c10-01-q16",
                "sort_order": 16,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương I: Cấu tạo nguyên tử & Bảng tuần hoàn",
                "difficulty": "medium",
                "prompt_markdown": (
                    "Tổng số hạt cơ bản (proton, neutron, electron) trong nguyên tử của nguyên tố $X$ là $34$, "
                    "trong đó số hạt mang điện nhiều hơn số hạt không mang điện là $10$. Tính số khối $A$ của nguyên tử $X$."
                ),
                "options_json": {"unit": "", "placeholder": "Nhập số khối (VD: 23)"},
                "correct_answer_json": {
                    "accepted": ["23", "23.0", "23,0"],
                    "numeric_value": 23.0,
                    "tolerance": 0.01,
                },
                "points": 1.0,
                "explanation_markdown": (
                    "Ta có hệ: $2Z + N = 34$ và $2Z - N = 10 \\implies 4Z = 44 \\implies Z = 11$, $N = 12$. "
                    "Số khối $A = Z + N = 11 + 12 = 23$ (Sodium)."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c10-01-q17",
                "sort_order": 17,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương III: Phản ứng oxi hóa – khử & Năng lượng hóa học",
                "difficulty": "medium",
                "prompt_markdown": (
                    "Xét phản ứng oxi hóa – khử sau khi đã cân bằng với các hệ số nguyên tối giản: "
                    "$a\\,\\text{Cu} + b\\,\\text{HNO}_3 \\rightarrow c\\,\\text{Cu(NO}_3)_2 + d\\,\\text{NO}\\uparrow + e\\,\\text{H}_2\\text{O}$. "
                    "Tính tổng các hệ số $(a + b)$."
                ),
                "options_json": {"unit": "", "placeholder": "Nhập tổng (VD: 11)"},
                "correct_answer_json": {
                    "accepted": ["11", "11.0", "11,0"],
                    "numeric_value": 11.0,
                    "tolerance": 0.01,
                },
                "points": 1.0,
                "explanation_markdown": (
                    "Phương trình cân bằng: $3\\text{Cu} + 8\\text{HNO}_3 \\rightarrow 3\\text{Cu(NO}_3)_2 + 2\\text{NO}\\uparrow + 4\\text{H}_2\\text{O}$. "
                    "Vậy $a = 3, b = 8 \\implies a + b = 11$."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c10-01-q18",
                "sort_order": 18,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương III: Phản ứng oxi hóa – khử & Năng lượng hóa học",
                "difficulty": "hard",
                "prompt_markdown": (
                    "Tính biến thiên enthalpy chuẩn $\\Delta_r H^\\circ_{298}$ (theo đơn vị $\\text{kJ}$) của phản ứng "
                    "$\\text{H}_2(g) + \\text{Cl}_2(g) \\rightarrow 2\\text{HCl}(g)$, biết năng lượng liên kết chuẩn (kJ/mol): "
                    "$E_b(\\text{H}-\\text{H}) = 436$, $E_b(\\text{Cl}-\\text{Cl}) = 243$, $E_b(\\text{H}-\\text{Cl}) = 432$."
                ),
                "options_json": {"unit": "kJ", "placeholder": "Nhập giá trị (VD: -185)"},
                "correct_answer_json": {
                    "accepted": ["-185", "-185.0", "-185,0"],
                    "numeric_value": -185.0,
                    "tolerance": 0.5,
                },
                "points": 1.0,
                "explanation_markdown": (
                    "$\\Delta_r H^\\circ_{298} = E_b(\\text{H}-\\text{H}) + E_b(\\text{Cl}-\\text{Cl}) - 2E_b(\\text{H}-\\text{Cl}) "
                    "= 436 + 243 - 2\\times 432 = 679 - 864 = -185\\text{ kJ}$."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
            {
                "id": "c10-01-q19",
                "sort_order": 19,
                "question_type": "short_answer",
                "part_number": 3,
                "chapter": "Chương IV: Tốc độ phản ứng & Nhóm Halogen",
                "difficulty": "medium",
                "prompt_markdown": (
                    "Cho $100\\text{ mL}$ dung dịch $\\text{NaCl}\\;0{,}20\\text{ M}$ tác dụng hoàn toàn với lượng dư dung dịch $\\text{AgNO}_3$. "
                    "Khối lượng kết tủa $\\text{AgCl}$ ($M = 143{,}5$) thu được bằng bao nhiêu gam?"
                ),
                "options_json": {"unit": "g", "placeholder": "Nhập khối lượng (VD: 2.87)"},
                "correct_answer_json": {
                    "accepted": ["2.87", "2,87"],
                    "numeric_value": 2.87,
                    "tolerance": 0.01,
                },
                "points": 1.0,
                "explanation_markdown": (
                    "$n_{\\text{NaCl}} = 0{,}10 \\times 0{,}20 = 0{,}02\\text{ mol} \\implies n_{\\text{AgCl}} = 0{,}02\\text{ mol}$. "
                    "Khối lượng kết tủa $= 0{,}02 \\times 143{,}5 = 2{,}87\\text{ gam}$."
                ),
                "lab_lesson_id": None,
                "lab_sim_type": None,
                "lab_preset_json": None,
            },
        ],
    },
]
