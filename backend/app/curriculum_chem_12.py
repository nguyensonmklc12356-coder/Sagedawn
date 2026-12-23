"""
Hóa học 12 — Tài liệu học tập chuẩn GDPT 2018 (8 chuyên đề trọng tâm: Chương I – Chương VIII).
Chuẩn hóa danh pháp IUPAC, KaTeX và Định dạng đề thi Tốt nghiệp THPT từ 2025.
"""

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


CHEM_12_TOPICS: List[LessonSpec] = [
    # =========================================================================
    # CHƯƠNG I: ESTER – LIPID
    # =========================================================================
    {
        "id": "chem-12-kntt-1",
        "subject_id": "chemistry",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương I: Ester – Lipid",
        "title": "Ester, Lipid (Chất béo) & Xà phòng – Chất giặt rửa",
        "summary": "Danh pháp IUPAC và đồng phân ester, phản ứng ester hóa – xà phòng hóa, chất béo triglyceride, omega-3/omega-6 và cơ chế giặt rửa của xà phòng – chất giặt rửa tổng hợp.",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1201,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Nắm vững cấu tạo, danh pháp IUPAC và tính chất vật lí – hóa học đặc trưng của **ester** và **chất béo (triglyceride)**; phân biệt rành mạch thủy phân trong môi trường acid (thuận nghịch) với phản ứng xà phòng hóa (một chiều); giải thích được cơ chế làm sạch của **xà phòng** và **chất giặt rửa tổng hợp**, đồng thời giải thành thạo bài toán hiệu suất ester hóa và xà phòng hóa chất béo.

![Sơ đồ phản ứng ester hóa, xà phòng hóa và cấu trúc phân tử chất giặt rửa](/diagrams/chemistry/chem-12-kntt-1.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** Khi thay nhóm $-\text{OH}$ ở nhóm carboxyl của carboxylic acid bằng nhóm $-\text{OR'}$ ta thu được **ester** ($\text{RCOOR'}$). Vì không còn nguyên tử $\text{H}$ linh động gắn trực tiếp vào $\text{O}$ để tạo liên kết hydrogen giữa các phân tử, ester có nhiệt độ sôi thấp hơn hẳn carboxylic acid và alcohol cùng phân tử khối, đồng thời rất ít tan trong nước và thường có mùi thơm trái cây đặc trưng.

#### 2.1. Công thức, Đồng phân, Danh pháp & Tính chất hóa học của Ester

- **Ester no, đơn chức, mạch hở:** $\text{C}_n\text{H}_{2n}\text{O}_2$ ($n \ge 2$). Số đồng phân cấu tạo ester đơn chức hay gặp: $\text{C}_2\text{H}_4\text{O}_2$ ($1$), $\text{C}_3\text{H}_6\text{O}_2$ ($2$), $\text{C}_4\text{H}_8\text{O}_2$ ($4$).
- **Quy tắc gọi tên IUPAC:** $\text{Tên gốc R'} + \text{tên gốc acid RCOO}^-$ (đổi đuôi *-ic* thành *-ate*). Ví dụ: $\text{CH}_3\text{COOC}_2\text{H}_5$ là *ethyl acetate*; $\text{HCOOCH}_3$ là *methyl formate*; $\text{CH}_2=\text{CHCOOCH}_3$ là *methyl acrylate*.

**Phản ứng ester hóa (thuận nghịch, xúc tác $\text{H}_2\text{SO}_4$ đặc):**
$$\text{RCOOH} + \text{R'OH} \xrightleftharpoons{\text{H}_2\text{SO}_4\text{ đặc},\; t^\circ} \text{RCOOR'} + \text{H}_2\text{O}$$

**Phản ứng xà phòng hóa ester (một chiều trong môi trường kiềm):**
$$\text{RCOOR'} + \text{NaOH} \xrightarrow{t^\circ} \text{RCOONa} + \text{R'OH}$$

#### 2.2. Chất béo (Triglyceride), Acid béo Omega-3 / Omega-6 & Xà phòng

- **Chất béo** là triester của glycerol $\text{C}_3\text{H}_5(\text{OH})_3$ với các acid béo (acid đơn chức mạch carbon dài, không phân nhánh, thường $12\text{–}24\text{ C}$).

**Phản ứng xà phòng hóa chất béo (luôn theo tỉ lệ mol $1 : 3$):**
$$(\text{RCOO})_3\text{C}_3\text{H}_5 + 3\text{NaOH} \xrightarrow{t^\circ} 3\text{RCOONa} + \text{C}_3\text{H}_5(\text{OH})_3$$

**Hydrogen hóa chất béo lỏng thành chất béo rắn (bơ nhân tạo):**
$$(\text{C}_{17}\text{H}_{33}\text{COO})_3\text{C}_3\text{H}_5 + 3\text{H}_2 \xrightarrow{\text{Ni},\; t^\circ} (\text{C}_{17}\text{H}_{35}\text{COO})_3\text{C}_3\text{H}_5$$

| Acid béo / Chất béo | Công thức & Số nối đôi $\text{C=C}$ | Phân tử khối $M$ | Trạng thái & Đặc điểm |
| :--- | :--- | :--- | :--- |
| Palmitic acid / Tripalmitin | $\text{C}_{15}\text{H}_{31}\text{COOH}$ (no, $0$ nối đôi) | Acid $256$ / Chất béo $806$ | Chất béo rắn (mỡ động vật, dầu cọ) |
| Stearic acid / Tristearin | $\text{C}_{17}\text{H}_{35}\text{COOH}$ (no, $0$ nối đôi) | Acid $284$ / Chất béo $890$ | Chất béo rắn (mỡ bò, mỡ lợn) |
| Oleic acid / Triolein | $\text{C}_{17}\text{H}_{33}\text{COOH}$ ($1$ nối đôi *cis*) | Acid $282$ / Chất béo $884$ | Chất béo lỏng (dầu olive, dầu đậu nành) |
| Linoleic acid (Omega-6) | $\text{C}_{17}\text{H}_{31}\text{COOH}$ ($2$ nối đôi *cis*) | Acid $280$ / Chất béo $878$ | Chất béo lỏng; nối đôi đầu cách $\text{CH}_3$ ở $\text{C}_6$ |
| Linolenic acid (Omega-3) | $\text{C}_{17}\text{H}_{29}\text{COOH}$ ($3$ nối đôi *cis*) | Acid $278$ / Chất béo $872$ | Có trong cá biển, hạt lanh; nối đôi đầu ở $\text{C}_3$ |

- **Xà phòng vs Chất giặt rửa tổng hợp:** Phân tử đều gồm **đầu ưa nước** phân cực (xà phòng: $-\text{COO}^-\text{Na}^+$; chất giặt rửa tổng hợp: $-\text{OSO}_3^-\text{Na}^+$ hoặc $-\text{SO}_3^-\text{Na}^+$) và **đuôi kị nước** (gốc hydrocarbon dài bám vào vết dầu mỡ tạo hạt micelle kéo bẩn ra khỏi sợi vải).

> **[Công thức trọng tâm]** Các định luật bảo toàn giải nhanh THPTQG:
> • **Bảo toàn khối lượng xà phòng hóa chất béo:** $m_{\text{chất béo}} + m_{\text{NaOH}} = m_{\text{muối}} + m_{\text{glycerol}}$ (nhớ $n_{\text{NaOH}} = 3n_{\text{chất béo}}$ và $n_{\text{glycerol}} = n_{\text{chất béo}}$; $m_{\text{muối}} = m_{\text{chất béo}} + 28\cdot n_{\text{chất béo}}$ khi dùng $\text{NaOH}$!).
> • **Hiệu suất phản ứng ester hóa:** Luôn tính theo chất **hết trước** (so sánh $n_{\text{acid}}$ và $n_{\text{alcohol}}$ theo tỉ lệ $1:1$). Muốn tăng hiệu suất: dùng dư một chất đầu, dùng $\text{H}_2\text{SO}_4$ đặc vừa xúc tác vừa hút nước, hoặc chưng cất tách ester liên tục.
> • **Ester của phenol ($\text{RCOOC}_6\text{H}_4\text{R'}$):** Tác dụng $\text{NaOH}$ theo tỉ lệ **$1 : 2$**, tạo **$2$ muối và $1\text{ H}_2\text{O}$** (không tạo alcohol!).

### 3. Phân dạng toán & Quy trình giải chi tiết

1. **Dạng 1: Đếm đồng phân và nhận diện sản phẩm thủy phân ester đặc biệt.**
   - *Bước 1:* Xác định độ bất bão hòa $k = \frac{2C + 2 - H}{2}$; viết các cấu tạo theo nguyên tắc tăng dần số $\text{C}$ của gốc acid từ $\text{HCOO}-$.
   - *Bước 2:* Kiểm tra trường hợp đặc biệt: ester vinyl ($\text{RCOOCH=CHR'}$) thủy phân cho **aldehyde**; ester kiểu $\text{RCOOC(R')=CH}_2$ cho **ketone**; ester của phenol cho **2 muối + nước**.
2. **Dạng 2: Bài toán hiệu suất phản ứng ester hóa.**
   - *Bước 1:* Tính $n_{\text{acid}}, n_{\text{alcohol}}$; chọn số mol nhỏ hơn làm lượng phản ứng lí thuyết $n_{\text{lt}}$.
   - *Bước 2:* Tính $H = \frac{n_{\text{ester thực tế}}}{n_{\text{lt}}}\cdot 100\%$ hoặc ngược lại $m_{\text{ester}} = n_{\text{lt}}\cdot M_{\text{ester}}\cdot H$.
3. **Dạng 3: Bài toán xà phòng hóa ester đơn chức và chất béo.**
   - *Bước 1:* So sánh $n_{\text{NaOH}}$ với $n_{\text{ester}}$ (hoặc $3n_{\text{chất béo}}$).
   - *Bước 2:* Nếu $\text{NaOH}$ dư, **chất rắn khan sau cô cạn gồm cả muối và $\text{NaOH}$ dư** ($m_{\text{rắn}} = m_{\text{muối}} + m_{\text{NaOH dư}}$). Với chất béo, dùng ngay bảo toàn khối lượng để tính nhanh $m_{\text{xà phòng}}$.

> **[Ví dụ minh họa]** Đun nóng $12\text{ g}$ acetic acid ($\text{CH}_3\text{COOH}, M = 60$) với $13{,}8\text{ g}$ ethanol ($\text{C}_2\text{H}_5\text{OH}, M = 46$) có xúc tác $\text{H}_2\text{SO}_4$ đặc, thu được $11{,}44\text{ g}$ ethyl acetate ($M = 88$). Tính hiệu suất phản ứng ester hóa.
> • **Bước 1:** $n_{\text{acid}} = \frac{12}{60} = 0{,}2\text{ mol}$; $n_{\text{alcohol}} = \frac{13{,}8}{46} = 0{,}3\text{ mol}$. Vì $0{,}2 < 0{,}3$ nên hiệu suất tính theo acetic acid ($n_{\text{lt}} = 0{,}2\text{ mol}$).
> • **Bước 2:** $n_{\text{ester thực tế}} = \frac{11{,}44}{88} = 0{,}13\text{ mol} \Rightarrow H = \frac{0{,}13}{0{,}2}\cdot 100\% = 65\%$.

### 4. Mẹo giải nhanh, Bẫy đề thi & Ứng dụng thực tế

> **[Mẹo giải nhanh]**
> • **Nhớ nhanh tăng khối lượng khi xà phòng hóa $1\text{ mol}$ triglyceride:** Dùng $\text{NaOH}$: $m_{\text{muối}} - m_{\text{chất béo}} = 3\cdot 40 - 92 = 28\text{ g/mol}$; dùng $\text{KOH}$: $m_{\text{muối}} - m_{\text{chất béo}} = 3\cdot 56 - 92 = 76\text{ g/mol}$!
> • **Phân biệt nhanh nhóm muối xà phòng trong nước cứng:** Xà phòng ($\text{RCOONa}$) tạo kết tủa $(\text{RCOO})_2\text{Ca}$, $(\text{RCOO})_2\text{Mg}$ nên **mất tác dụng trong nước cứng**; chất giặt rửa tổng hợp ($\text{R-OSO}_3\text{Na}$) có muối $\text{Ca}^{2+}/\text{Mg}^{2+}$ tan tốt nên **giặt được cả trong nước cứng**!

> **[Bẫy & Sai lầm thường gặp]**
> • **Bẫy 1 — Quên tính $\text{NaOH}$ dư vào khối lượng chất rắn khan:** Đề hỏi "khối lượng chất rắn khan" chứ không phải "khối lượng muối" — quên cộng $m_{\text{NaOH dư}}$ là sai ngay.
> • **Bẫy 2 — Nhầm tỉ lệ $\text{NaOH}$ với ester của phenol:** Phenyl acetate ($\text{CH}_3\text{COOC}_6\text{H}_5$) phản ứng theo tỉ lệ $1 : 2$ với $\text{NaOH}$, khác hẳn benzyl acetate ($\text{CH}_3\text{COOCH}_2\text{C}_6\text{H}_5$, là ester alcohol, tỉ lệ $1 : 1$).
> • **Bẫy 3 — Đếm nhầm nhiệt độ sôi:** Thứ tự nhiệt độ sôi giảm dần với cùng $M$: $\text{Carboxylic acid} > \text{Alcohol} > \text{Ester}$ (vì ester không có liên kết hydrogen liên phân tử).
> • **Bẫy 4 — Tính hiệu suất ester hóa theo chất dư:** Luôn phải so sánh số mol hai chất đầu và tính $H$ theo chất có số mol nhỏ hơn.

> **[Ứng dụng thực tế]** Ester là thành phần tạo hương trong thực phẩm và mỹ phẩm (isoamyl acetate có mùi chuối chín, ethyl butyrate có mùi dứa, benzyl acetate có mùi hoa nhài); chất béo giàu omega-3/omega-6 bảo vệ tim mạch và não bộ; phản ứng xà phòng hóa dầu thực vật thải tạo xà phòng sinh học và biodiesel thân thiện môi trường.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 12)",
                "prompt_markdown": r"Đun nóng $8{,}8\text{ g}$ ethyl acetate ($\text{CH}_3\text{COOC}_2\text{H}_5,\; M = 88$) với $200\text{ mL}$ dung dịch $\text{NaOH}\; 1\text{ M}$. Sau khi phản ứng xảy ra hoàn toàn, cô cạn dung dịch thu được bao nhiêu gam chất rắn khan?",
                "hint_markdown": r"So sánh số mol ester và $\text{NaOH}$ để kiểm tra chất dư. Lưu ý chất rắn khan sau cô cạn gồm muối $\text{CH}_3\text{COONa}$ ($M = 82$) và $\text{NaOH}$ dư ($M = 40$).",
                "solution_markdown": r"""- Số mol các chất ban đầu: $n_{\text{ester}} = \frac{8{,}8}{88} = 0{,}1\text{ mol}$; $n_{\text{NaOH}} = 0{,}2\cdot 1 = 0{,}2\text{ mol}$.
- Phương trình phản ứng:
  $$\text{CH}_3\text{COOC}_2\text{H}_5 + \text{NaOH} \xrightarrow{t^\circ} \text{CH}_3\text{COONa} + \text{C}_2\text{H}_5\text{OH}$$
- Sau phản ứng thu được $0{,}1\text{ mol }\text{CH}_3\text{COONa}$ và còn dư $0{,}2 - 0{,}1 = 0{,}1\text{ mol }\text{NaOH}$ (ethanol và nước bay hơi hết khi cô cạn).
- Khối lượng chất rắn khan:
  $$m_{\text{rắn}} = 0{,}1\cdot 82 + 0{,}1\cdot 40 = 8{,}2 + 4{,}0 = 12{,}2\text{ (g)}.$$""",
            },
            {
                "source_label": "Vận dụng · Bài 2 (Hóa 12)",
                "prompt_markdown": r"Thủy phân hoàn toàn $88{,}4\text{ kg}$ triolein ($M = 884$) bằng dung dịch $\text{NaOH}$ vừa đủ. a) Tính khối lượng glycerol ($M = 92$) thu được. b) Tính khối lượng xà phòng chứa $80\%$ muối sodium oleate ($\text{C}_{17}\text{H}_{33}\text{COONa},\; M = 304$) sản xuất được từ lượng muối trên.",
                "hint_markdown": r"Mỗi $1\text{ mol}$ triolein tạo ra $1\text{ mol}$ glycerol và $3\text{ mol}$ sodium oleate. Từ khối lượng muối nguyên chất, chia cho $80\%$ để ra khối lượng bánh xà phòng thương phẩm.",
                "solution_markdown": r"""- **a) Tính khối lượng glycerol:**
  $$n_{\text{triolein}} = \frac{88{,}4}{884} = 0{,}1\text{ (kmol)} = 100\text{ (mol)}.$$
  Theo phương trình $(\text{C}_{17}\text{H}_{33}\text{COO})_3\text{C}_3\text{H}_5 + 3\text{NaOH} \xrightarrow{t^\circ} 3\text{C}_{17}\text{H}_{33}\text{COONa} + \text{C}_3\text{H}_5(\text{OH})_3$:
  $$n_{\text{glycerol}} = 100\text{ mol} \Rightarrow m_{\text{glycerol}} = 100\cdot 92 = 9\,200\text{ g} = 9{,}2\text{ (kg)}.$$
- **b) Tính khối lượng xà phòng ($80\%$ muối):**
  $$n_{\text{muối}} = 3\cdot 100 = 300\text{ mol} \Rightarrow m_{\text{muối}} = 300\cdot 304 = 91\,200\text{ g} = 91{,}2\text{ (kg)}.$$
  *(Kiểm tra bảo toàn khối lượng: $88{,}4 + 300\cdot 0{,}04 - 9{,}2 = 91{,}2\text{ kg}$, chính xác!)*
  Khối lượng xà phòng $80\%$ thu được là:
  $$m_{\text{xà phòng}} = \frac{91{,}2}{0{,}8} = 114\text{ (kg)}.$$""",
            },
            {
                "source_label": "Vận dụng cao · Bài 3 (Hóa 12)",
                "prompt_markdown": r"Để điều chế isoamyl acetate (dầu chuối, $\text{CH}_3\text{COOC}_5\text{H}_{11},\; M = 130$), người ta đun hồi lưu $15\text{ g}$ acetic acid ($M = 60$) với $26{,}4\text{ g}$ isoamyl alcohol ($\text{C}_5\text{H}_{11}\text{OH},\; M = 88$) có xúc tác $\text{H}_2\text{SO}_4$ đặc, biết hiệu suất phản ứng đạt $72\%$. Tính khối lượng isoamyl acetate thu được và nêu vai trò của dung dịch $\text{NaCl}$ bão hòa khi tách lớp ester sau phản ứng.",
                "hint_markdown": r"Tính số mol hai chất đầu để tìm chất giới hạn hiệu suất, sau đó tính $m_{\text{ester}} = n_{\text{lt}}\cdot 130\cdot 0{,}72$. Nhớ vai trò tăng khối lượng riêng lớp nước và giảm độ tan ester của $\text{NaCl}$ bão hòa.",
                "solution_markdown": r"""- **Bước 1 — Xác định chất giới hạn:**
  $$n_{\text{acid}} = \frac{15}{60} = 0{,}25\text{ mol};\qquad n_{\text{alcohol}} = \frac{26{,}4}{88} = 0{,}30\text{ mol}.$$
  Vì phản ứng xảy ra theo tỉ lệ $1 : 1$ và $0{,}25 < 0{,}30$, hiệu suất được tính theo acetic acid ($n_{\text{lt}} = 0{,}25\text{ mol}$).
- **Bước 2 — Tính khối lượng isoamyl acetate thu được:**
  $$m_{\text{ester}} = 0{,}25\cdot 130\cdot 72\% = 23{,}4\text{ (g)}.$$
- **Bước 3 — Vai trò dung dịch $\text{NaCl}$ bão hòa:** Làm tăng khối lượng riêng của lớp nước và giảm độ tan của isoamyl acetate trong nước, giúp ester nhẹ hơn nổi lên trên tách thành lớp rõ rệt để dễ dàng chiết tách.""",
            },
        ],
        "quiz": [
            _mc(
                r"Ester có công thức cấu tạo $\text{CH}_3\text{COOCH}_3$ có tên gọi theo danh pháp IUPAC là:",
                [r"Ethyl acetate", r"Methyl acetate", r"Methyl formate", r"Propyl formate"],
                1,
                r"Gốc alcohol là methyl ($-\text{CH}_3$) và gốc acid là acetate ($\text{CH}_3\text{COO}-$) $\Rightarrow$ Methyl acetate.",
            ),
            _mc(
                r"Chất béo nào sau đây tồn tại ở trạng thái **lỏng** ở điều kiện thường?",
                [r"Tristearin", r"Tripalmitin", r"Triolein", r"Mỡ lợn"],
                2,
                r"Triolein $(\text{C}_{17}\text{H}_{33}\text{COO})_3\text{C}_3\text{H}_5$ chứa gốc acid béo không no nên ở trạng thái lỏng.",
            ),
            _mc(
                r"Số đồng phân cấu tạo ester đơn chức ứng với công thức phân tử $\text{C}_4\text{H}_8\text{O}_2$ là:",
                [r"$2$", r"$3$", r"$4$", r"$5$"],
                2,
                r"Có $4$ đồng phân: $\text{HCOOCH}_2\text{CH}_2\text{CH}_3$, $\text{HCOOCH(CH}_3)_2$, $\text{CH}_3\text{COOC}_2\text{H}_5$, $\text{C}_2\text{H}_5\text{COOCH}_3$.",
            ),
            _mc(
                r"Vì sao không nên giặt quần áo bằng xà phòng trong nước cứng?",
                [
                    r"Xà phòng bị thủy phân hoàn toàn trong nước cứng",
                    r"Xà phòng tạo kết tủa muối $\text{Ca}^{2+}, \text{Mg}^{2+}$ làm giảm khả năng giặt rửa và bám lên sợi vải",
                    r"Xà phòng không hòa tan dầu mỡ ở nhiệt độ thường",
                    r"Xà phòng làm nước cứng chuyển sang môi trường acid mạnh",
                ],
                1,
                r"Muối $(\text{RCOO})_2\text{Ca}$ và $(\text{RCOO})_2\text{Mg}$ không tan tạo cặn bám lên vải, làm giảm tác dụng giặt rửa.",
            ),
            _tf(
                r"Cho các phát biểu về ester, chất béo và xà phòng sau đây. Xét tính đúng/sai của từng phát biểu:",
                [
                    r"Phản ứng ester hóa giữa carboxylic acid và alcohol có xúc tác $\text{H}_2\text{SO}_4$ đặc là phản ứng thuận nghịch.",
                    r"Nhiệt độ sôi của ethyl acetate cao hơn nhiệt độ sôi của acetic acid.",
                    r"Xà phòng hóa hoàn toàn $1\text{ mol}$ triolein cần dùng vừa đủ $3\text{ mol }\text{NaOH}$ và thu được $1\text{ mol}$ glycerol.",
                    r"Chất giặt rửa tổng hợp như $\text{CH}_3[\text{CH}_2]_{11}\text{OSO}_3\text{Na}$ vẫn dùng được trong nước cứng.",
                ],
                [True, False, True, True],
                r"a) Đúng | b) Sai (ethyl acetate không có liên kết hydrogen liên phân tử nên nhiệt độ sôi thấp hơn hẳn acetic acid) | c) Đúng | d) Đúng.",
            ),
            _sa(
                r"Đun nóng $8{,}8\text{ g}$ ethyl acetate ($M = 88$) với $200\text{ mL}$ dung dịch $\text{NaOH}\; 1\text{ M}$ đến phản ứng hoàn toàn, cô cạn dung dịch thu được bao nhiêu gam chất rắn khan?",
                ["12.2", "12,2"],
                12.2,
                r"$n_{\text{ester}} = 0{,}1\text{ mol}$, $n_{\text{NaOH dư}} = 0{,}1\text{ mol} \Rightarrow m_{\text{rắn}} = 0{,}1\cdot 82 + 0{,}1\cdot 40 = 12{,}2\text{ g}$.",
                unit="g",
            ),
            _sa(
                r"Đun nóng $6\text{ g}$ acetic acid ($M = 60$) với $6{,}9\text{ g}$ ethanol ($M = 46$) có xúc tác $\text{H}_2\text{SO}_4$ đặc với hiệu suất $75\%$. Tính khối lượng ethyl acetate ($M = 88$) thu được (đơn vị gam).",
                ["6.6", "6,6"],
                6.6,
                r"$n_{\text{acid}} = 0{,}1 < n_{\text{alcohol}} = 0{,}15 \Rightarrow m_{\text{ester}} = 0{,}1\cdot 88\cdot 0{,}75 = 6{,}6\text{ g}$.",
                unit="g",
            ),
        ],
    },

    # =========================================================================
    # CHƯƠNG II: CARBOHYDRATE
    # =========================================================================
    {
        "id": "chem-12-kntt-2",
        "subject_id": "chemistry",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương II: Carbohydrate",
        "title": "Carbohydrate: Glucose, Fructose, Saccharose, Maltose, Tinh bột & Cellulose",
        "summary": "Cấu tạo mạch hở và mạch vòng (hemiacetal/hemiketal, liên kết glycoside), phản ứng tráng bạc, Cu(OH)₂, nước Br₂, màu iodine và bài toán lên men – thủy phân – cellulose trinitrate.",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1202,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Hệ thống hóa đầy đủ cấu trúc mạch hở – mạch vòng, nhóm chức đặc trưng (polyalcohol, aldehyde, hemiacetal, liên kết $\alpha/\beta$-glycoside) của **glucose, fructose, saccharose, maltose, tinh bột và cellulose**; phân biệt chuẩn xác mọi thuốc thử nhận biết và giải nhanh các bài toán tráng gương, thủy phân, lên men rượu và điều chế cellulose trinitrate.

![Sơ đồ cấu trúc và phản ứng đặc trưng của Glucose, Fructose, Saccharose, Maltose, Tinh bột và Cellulose](/diagrams/chemistry/chem-12-kntt-2.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** **Carbohydrate** là hợp chất hữu cơ tạp chức thường có công thức chung $\text{C}_n(\text{H}_2\text{O})_m$, chia thành $3$ lớp theo mức độ phức tạp của mạch: **monosaccharide** (đơn vị đường đơn không thủy phân được: glucose, fructose), **disaccharide** (hai gốc đường đơn nối qua liên kết glycoside: saccharose, maltose) và **polysaccharide** (chuỗi polymer thiên nhiên hàng nghìn mắt xích $\text{C}_6\text{H}_{10}\text{O}_5$: tinh bột, cellulose). Điểm cốt lõi quyết định khả năng *mở vòng tráng bạc* là sự hiện diện của **nhóm $-\text{OH}$ hemiacetal tự do**.

#### 2.1. Cấu tạo đặc trưng & Bảng đối chiếu $6$ Carbohydrate chuẩn GDPT 2018

| Carbohydrate | Cấu tạo & Liên kết cốt lõi | $\text{Cu(OH)}_2/\text{OH}^-$ ($t^\circ$ thường) | $\text{AgNO}_3/\text{NH}_3$ (Tollens) | Nước $\text{Br}_2$ | Thủy phân ($\text{H}^+$, enzyme) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Glucose** ($\text{C}_6\text{H}_{12}\text{O}_6$) | Vòng $6$ cạnh ($\alpha/\beta$) $\rightleftharpoons$ hở ($5\text{ OH} + 1\text{ CHO}$) | **Phức xanh lam** (đun nóng $\to \text{Cu}_2\text{O}\downarrow$ đỏ gạch) | **Tráng bạc** ($2\text{Ag}$) | **Mất màu** ($\to$ gluconic acid) | Không |
| **Fructose** ($\text{C}_6\text{H}_{12}\text{O}_6$) | Vòng $5$ cạnh ($\alpha/\beta$) $\rightleftharpoons$ hở ($5\text{ OH} + 1\text{ C=O}$) | **Phức xanh lam** (đun nóng $\to \text{Cu}_2\text{O}\downarrow$ đỏ gạch) | **Tráng bạc** ($2\text{Ag}$, chuyển hóa trong $\text{OH}^-$) | **Không** làm mất màu | Không |
| **Saccharose** ($\text{C}_{12}\text{H}_{22}\text{O}_{11}$) | $\alpha$-glucose + $\beta$-fructose qua $\alpha\text{-}1,2$-glycoside (không còn $\text{OH}$ hemiacetal!) | **Phức xanh lam** (không có kết tủa đỏ gạch) | **Không** tráng bạc | **Không** | $\to$ Glucose + Fructose |
| **Maltose** ($\text{C}_{12}\text{H}_{22}\text{O}_{11}$) | $2$ gốc $\alpha$-glucose qua $\alpha\text{-}1,4$-glycoside (còn $1\text{ OH}$ hemiacetal) | **Phức xanh lam** (đun nóng $\to \text{Cu}_2\text{O}\downarrow$ đỏ gạch) | **Tráng bạc** ($2\text{Ag}$) | **Mất màu** | $\to 2$ Glucose |
| **Tinh bột** ($(\text{C}_6\text{H}_{10}\text{O}_5)_n$) | Amylose (không nhánh, $\alpha\text{-}1,4$) + Amylopectin (phân nhánh, $\alpha\text{-}1,4$ & $\alpha\text{-}1,6$) | Không (tác dụng **$\text{I}_2 \to$ màu xanh tím**) | Không | Không | $\to n$ Glucose |
| **Cellulose** ($(\text{C}_6\text{H}_{10}\text{O}_5)_n$) | Mạch không nhánh $\beta$-glucose qua $\beta\text{-}1,4$-glycoside; $3\text{ OH}$/mắt xích | Không (tan trong **nước Schweizer** $[\text{Cu(NH}_3)_4](\text{OH})_2$) | Không | Không | $\to n$ Glucose |

#### 2.2. Các phương trình phản ứng trọng tâm

**Phản ứng tráng bạc (thuốc thử Tollens) của glucose:**
$$\text{CH}_2\text{OH}[\text{CHOH}]_4\text{CHO} + 2[\text{Ag(NH}_3)_2]\text{OH} \xrightarrow{t^\circ} \text{CH}_2\text{OH}[\text{CHOH}]_4\text{COONH}_4 + 2\text{Ag}\downarrow + 3\text{NH}_3 + \text{H}_2\text{O}$$

**Oxi hóa glucose bằng nước bromine (phân biệt glucose với fructose):**
$$\text{CH}_2\text{OH}[\text{CHOH}]_4\text{CHO} + \text{Br}_2 + \text{H}_2\text{O} \longrightarrow \text{CH}_2\text{OH}[\text{CHOH}]_4\text{COOH} + 2\text{HBr}$$

**Phản ứng lên men rượu (từ glucose tạo ethanol):**
$$\text{C}_6\text{H}_{12}\text{O}_6 \xrightarrow{\text{enzyme}} 2\text{C}_2\text{H}_5\text{OH} + 2\text{CO}_2\uparrow$$

**Thủy phân saccharose và điều chế cellulose trinitrate:**
$$\text{C}_{12}\text{H}_{22}\text{O}_{11} + \text{H}_2\text{O} \xrightarrow{\text{H}^+,\; t^\circ} \text{C}_6\text{H}_{12}\text{O}_6\text{ (glucose)} + \text{C}_6\text{H}_{12}\text{O}_6\text{ (fructose)}$$

**Phản ứng nitro hóa cellulose tạo thuốc súng không khói:**
$$[\text{C}_6\text{H}_7\text{O}_2(\text{OH})_3]_n + 3n\text{HNO}_3 \xrightarrow{\text{H}_2\text{SO}_4\text{ đặc},\; t^\circ} [\text{C}_6\text{H}_7\text{O}_2(\text{ONO}_2)_3]_n + 3n\text{H}_2\text{O}$$

> **[Công thức trọng tâm]** Tỉ lệ sơ đồ hóa giải nhanh bài toán chuỗi Carbohydrate:
> • **Tráng gương:** $1\text{ Glucose / Fructose / Maltose} \to 2\text{ Ag}$; thủy phân hoàn toàn $1\text{ Saccharose}$ ($M = 342$) cho $1\text{ Glu} + 1\text{ Fruc} \to \mathbf{4\text{ Ag}}$; thủy phân hoàn toàn $1\text{ mắt xích Tinh bột}$ ($162$) cho $1\text{ Glu} \to \mathbf{2\text{ Ag}}$.
> • **Lên men rượu từ tinh bột:** $(\text{C}_6\text{H}_{10}\text{O}_5)_n\;(162) \to n\text{C}_6\text{H}_{12}\text{O}_6\;(180) \to 2n\text{C}_2\text{H}_5\text{OH}\;(92) + 2n\text{CO}_2$.
> • **Điều chế cellulose trinitrate:** $1\text{ mắt xích Cellulose}\;(162) + 3\text{ HNO}_3\;(189) \to 1\text{ Cellulose trinitrate}\;(297)$.

### 3. Phân dạng toán & Quy trình giải chi tiết

1. **Dạng 1: Phân biệt các dung dịch carbohydrate bằng thuốc thử.**
   - *Bước 1:* Dùng dung dịch $\text{I}_2$ nhận hồ tinh bột (xanh tím); dùng $\text{Cu(OH)}_2$ nhiệt độ thường nhận nhóm đa chức (glucose, fructose, saccharose, maltose tạo phức xanh lam).
   - *Bước 2:* Dùng $\text{AgNO}_3/\text{NH}_3$ (hoặc $\text{Cu(OH)}_2/t^\circ$) tách saccharose (không phản ứng); dùng **nước $\text{Br}_2$** phân biệt glucose (mất màu) với fructose (không mất màu).
2. **Dạng 2: Bài toán thủy phân – tráng gương có hiệu suất $H$.**
   - *Bước 1:* Viết sơ đồ hệ số mol (nhớ quy tắc: **tính chất sản phẩm $\to$ nhân $H$; tính chất đầu $\to$ chia $H$**).
   - *Bước 2:* Nếu thủy phân saccharose không hoàn toàn (hiệu suất $H < 100\%$), phần saccharose dư KHÔNG tráng bạc, nên $n_{\text{Ag}} = 4\cdot H\cdot n_{\text{saccharose ban đầu}}$.
3. **Dạng 3: Bài toán lên men rượu – độ cồn và tổng hợp cellulose trinitrate.**
   - *Bước 1:* Với nguyên liệu chứa $a\%$ tinh bột, tính $m_{\text{tinh bột nguyên chất}} = m_{\text{nguyên liệu}}\cdot a\%$.
   - *Bước 2:* Nếu đề cho độ cồn ($D^\circ$) và khối lượng riêng ethanol $d = 0{,}8\text{ g/mL}$, dùng $V_{\text{C}_2\text{H}_5\text{OH nguyên chất}} = V_{\text{dung dịch}}\cdot \frac{D^\circ}{100}$ và $m = V\cdot d$.

> **[Ví dụ minh họa]** Lên men $1\text{ tấn}$ khoai chứa $81\%$ tinh bột thành ethanol với hiệu suất toàn quá trình đạt $80\%$. Tính khối lượng ethanol (kg) thu được.
> • **Bước 1:** $m_{\text{tinh bột}} = 1000\cdot 81\% = 810\text{ kg} \Rightarrow n_{\text{mắt xích}} = \frac{810}{162} = 5\text{ kmol}$.
> • **Bước 2:** Theo sơ đồ $\text{C}_6\text{H}_{10}\text{O}_5 \to 2\text{C}_2\text{H}_5\text{OH}$, số kmol ethanol thu được là $2\cdot 5\cdot 80\% = 8\text{ kmol} \Rightarrow m_{\text{C}_2\text{H}_5\text{OH}} = 8\cdot 46 = 368\text{ kg}$.

### 4. Mẹo giải nhanh, Bẫy đề thi & Ứng dụng thực tế

> **[Mẹo giải nhanh]**
> • **Hiệu suất chuỗi nhiều giai đoạn:** Nếu giai đoạn $1$ đạt $H_1$ và giai đoạn $2$ đạt $H_2$, nhân gộp $H_{\text{tổng}} = H_1\cdot H_2$ và tính thẳng từ chất đầu tới chất cuối trong đúng $1$ phép bấm máy (không cần đổi sang số mol trung gian!).
> • **Nhớ "quy tắc nước $\text{Br}_2$":** Fructose chỉ tráng bạc được vì môi trường kiềm $\text{NH}_3/\text{OH}^-$ chuyển hóa nó thành glucose; trong nước $\text{Br}_2$ (môi trường trung tính/acid nhẹ), sự chuyển hóa này không xảy ra nên **chỉ glucose làm mất màu nước $\text{Br}_2$**.

> **[Bẫy & Sai lầm thường gặp]**
> • **Bẫy 1 — Cho rằng tinh bột và cellulose là đồng phân của nhau:** **SAI!** Tuy cùng công thức $(\text{C}_6\text{H}_{10}\text{O}_5)_n$ nhưng hệ số polymer hóa $n$ của cellulose lớn hơn tinh bột rất nhiều nên chúng KHÔNG cùng CTPT và KHÔNG phải đồng phân!
> • **Bẫy 2 — Nghĩ fructose có nhóm $-\text{CHO}$ vì tráng được bạc:** Fructose là polyhydroxy ketone (nhóm $-\text{CO}-$), nó chỉ tham gia tráng bạc nhờ cân bằng đồng phân hóa thành glucose trong môi trường kiềm.
> • **Bẫy 3 — Đếm sai tỉ lệ $\text{Ag}$ khi thủy phân saccharose:** $1\text{ mol}$ saccharose thủy phân cho $1\text{ mol}$ glucose $+ 1\text{ mol}$ fructose $\Rightarrow$ tạo **$4\text{ mol Ag}$** (nhiều bạn quên fructose cũng tráng bạc nên tính nhầm $2\text{ mol Ag}$!).
> • **Bẫy 4 — Quên nhân/chia hiệu suất đúng chiều:** Tính chất tham gia (nguyên liệu đầu vào) phải **chia** cho $H$, còn tính sản phẩm thu được phải **nhân** với $H$.

> **[Ứng dụng thực tế]** Glucose là nguồn năng lượng trực tiếp của tế bào (dung dịch truyền tĩnh mạch glucose $5\%$ trong y tế); mật ong giàu fructose ngọt gấp $1{,}7$ lần đường mía; phản ứng tráng gương ứng dụng tráng phích giữ nhiệt; tinh bột sản xuất xăng sinh học E5/E10 (bioethanol); cellulose làm giấy, sợi bông và thuốc súng không khói.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 12)",
                "prompt_markdown": r"Lên men $180\text{ g}$ glucose ($\text{C}_6\text{H}_{12}\text{O}_6,\; M = 180$) thành ethanol ($\text{C}_2\text{H}_5\text{OH},\; M = 46$) với hiệu suất $80\%$. Tính khối lượng ethanol thu được và thể tích khí $\text{CO}_2$ thoát ra ở điều kiện chuẩn ($24{,}79\text{ L/mol}$).",
                "hint_markdown": r"Phương trình lên men: $\text{C}_6\text{H}_{12}\text{O}_6 \xrightarrow{\text{enzyme}} 2\text{C}_2\text{H}_5\text{OH} + 2\text{CO}_2\uparrow$. Nhớ nhân với hiệu suất $H = 0{,}8$.",
                "solution_markdown": r"""- Số mol glucose ban đầu: $n_{\text{glucose}} = \frac{180}{180} = 1\text{ mol}$.
- Số mol ethanol và $\text{CO}_2$ thực tế thu được với hiệu suất $80\%$:
  $$n_{\text{C}_2\text{H}_5\text{OH}} = n_{\text{CO}_2} = 2\cdot 1\cdot 80\% = 1{,}6\text{ (mol)}.$$
- Khối lượng ethanol thu được: $m_{\text{C}_2\text{H}_5\text{OH}} = 1{,}6\cdot 46 = 73{,}6\text{ (g)}$.
- Thể tích khí $\text{CO}_2$ (đkc): $V_{\text{CO}_2} = 1{,}6\cdot 24{,}79 = 39{,}664\text{ (L)}$.""",
            },
            {
                "source_label": "Vận dụng · Bài 2 (Hóa 12)",
                "prompt_markdown": r"Thủy phân $34{,}2\text{ g}$ saccharose ($M = 342$) trong môi trường acid với hiệu suất $75\%$, sau đó trung hòa acid rồi cho toàn bộ dung dịch thu được tác dụng với lượng dư thuốc thử Tollens ($\text{AgNO}_3/\text{NH}_3$). Tính khối lượng bạc ($\text{Ag} = 108$) kết tủa thu được.",
                "hint_markdown": r"Chỉ phần saccharose đã thủy phân ($75\%$) mới tạo glucose và fructose; cả hai sản phẩm này đều tráng bạc nên $1\text{ mol}$ saccharose thủy phân cho $4\text{ mol Ag}$.",
                "solution_markdown": r"""- Số mol saccharose ban đầu: $n_{\text{saccharose}} = \frac{34{,}2}{342} = 0{,}1\text{ mol}$.
- Số mol saccharose bị thủy phân: $n_{\text{pư}} = 0{,}1\cdot 75\% = 0{,}075\text{ mol}$, tạo ra $0{,}075\text{ mol}$ glucose và $0{,}075\text{ mol}$ fructose (phần $0{,}025\text{ mol}$ saccharose dư không tham gia tráng bạc).
- Tổng số mol $\text{Ag}$ sinh ra:
  $$n_{\text{Ag}} = 2\cdot 0{,}075 + 2\cdot 0{,}075 = 0{,}3\text{ (mol)}.$$
- Khối lượng bạc thu được: $m_{\text{Ag}} = 0{,}3\cdot 108 = 32{,}4\text{ (g)}$.""",
            },
            {
                "source_label": "Vận dụng cao · Bài 3 (Hóa 12)",
                "prompt_markdown": r"Để sản xuất $29{,}7\text{ kg}$ cellulose trinitrate ($M = 297$) dùng làm thuốc súng không khói từ mùn cưa chứa $60\%$ cellulose (phần còn lại là tạp chất trơ), người ta cho tác dụng với lượng dư $\text{HNO}_3$ đặc (xúc tác $\text{H}_2\text{SO}_4$ đặc), hiệu suất phản ứng đạt $90\%$. Tính khối lượng mùn cưa (kg) tối thiểu cần dùng.",
                "hint_markdown": r"Mỗi $1\text{ mol}$ mắt xích cellulose ($162$) tạo $1\text{ mol}$ mắt xích cellulose trinitrate ($297$). Vì tính chất đầu nên phải chia cho hiệu suất $90\%$ và chia tiếp cho hàm lượng cellulose $60\%$ trong mùn cưa.",
                "solution_markdown": r"""- Sơ đồ phản ứng tính theo $1$ mắt xích:
  $$\text{C}_6\text{H}_7\text{O}_2(\text{OH})_3\;(162) + 3\text{HNO}_3 \xrightarrow{\text{H}_2\text{SO}_4\text{ đặc},\; t^\circ} \text{C}_6\text{H}_7\text{O}_2(\text{ONO}_2)_3\;(297) + 3\text{H}_2\text{O}$$
- Số kmol mắt xích cellulose trinitrate cần sản xuất: $n_{\text{sp}} = \frac{29{,}7}{297} = 0{,}1\text{ kmol}$.
- Khối lượng cellulose nguyên chất cần dùng (với hiệu suất $90\%$):
  $$m_{\text{cellulose}} = \frac{0{,}1\cdot 162}{0{,}9} = 18\text{ (kg)}.$$
- Do mùn cưa chỉ chứa $60\%$ cellulose nên khối lượng mùn cưa cần dùng là:
  $$m_{\text{mùn cưa}} = \frac{18}{0{,}6} = 30\text{ (kg)}.$$""",
            },
        ],
        "quiz": [
            _mc(
                r"Thuốc thử hóa học dùng để phân biệt trực tiếp dung dịch **glucose** và dung dịch **fructose** là:",
                [r"$\text{Cu(OH)}_2$ ở nhiệt độ thường", r"Dung dịch $\text{AgNO}_3/\text{NH}_3$", r"Nước $\text{Br}_2$", r"Dung dịch $\text{I}_2$"],
                2,
                r"Glucose làm mất màu nước $\text{Br}_2$ do có nhóm $-\text{CHO}$, còn fructose không phản ứng với nước $\text{Br}_2$.",
            ),
            _mc(
                r"Cặp chất nào sau đây là **đồng phân** của nhau?",
                [r"Tinh bột và Cellulose", r"Glucose và Fructose", r"Glucose và Saccharose", r"Saccharose và Cellulose"],
                1,
                r"Glucose và Fructose đều có cùng CTPT $\text{C}_6\text{H}_{12}\text{O}_6$ (còn tinh bột và cellulose có hệ số $n$ khác nhau).",
            ),
            _mc(
                r"Carbohydrate nào sau đây **không** tham gia phản ứng tráng bạc với thuốc thử Tollens?",
                [r"Glucose", r"Fructose", r"Maltose", r"Saccharose"],
                3,
                r"Saccharose không còn nhóm $-\text{OH}$ hemiacetal tự do nên không mở vòng được và không tráng bạc.",
            ),
            _mc(
                r"Cấu trúc mạch của cellulose được tạo thành từ các đơn vị nào sau đây?",
                [
                    r"Các đơn vị $\alpha$-glucose nối qua liên kết $\alpha\text{-}1,4$-glycoside",
                    r"Các đơn vị $\beta$-glucose nối qua liên kết $\beta\text{-}1,4$-glycoside không phân nhánh",
                    r"Các đơn vị $\alpha$-glucose và $\beta$-fructose xen kẽ",
                    r"Các đơn vị $\beta$-fructose tạo mạch phân nhánh",
                ],
                1,
                r"Cellulose gồm các mắt xích $\beta$-glucose nối nhau bởi liên kết $\beta\text{-}1,4$-glycoside tạo mạch dài không phân nhánh.",
            ),
            _tf(
                r"Xét tính đúng/sai của các phát biểu sau về carbohydrate:",
                [
                    r"Trong dung dịch, cả glucose, fructose và saccharose đều hòa tan $\text{Cu(OH)}_2$ ở nhiệt độ thường tạo phức màu xanh lam.",
                    r"Thủy phân hoàn toàn tinh bột hoặc cellulose trong môi trường acid đều thu được sản phẩm duy nhất là glucose.",
                    r"Amylose trong tinh bột tác dụng với dung dịch $\text{I}_2$ tạo hợp chất màu xanh tím.",
                    r"Saccharose và maltose đều không bị thủy phân trong môi trường acid.",
                ],
                [True, True, True, False],
                r"a) Đúng | b) Đúng | c) Đúng | d) Sai (cả saccharose và maltose là disaccharide nên đều bị thủy phân trong môi trường acid).",
            ),
            _sa(
                r"Lên men $180\text{ g}$ glucose ($M = 180$) thành ethanol ($M = 46$) với hiệu suất $80\%$. Tính khối lượng ethanol thu được (đơn vị gam).",
                ["73.6", "73,6"],
                73.6,
                r"$n_{\text{glucose}} = 1\text{ mol} \Rightarrow m_{\text{C}_2\text{H}_5\text{OH}} = 2\cdot 46\cdot 0{,}8 = 73{,}6\text{ g}$.",
                unit="g",
            ),
            _sa(
                r"Thủy phân hoàn toàn $34{,}2\text{ g}$ saccharose ($M = 342$) rồi cho toàn bộ sản phẩm thực hiện phản ứng tráng bạc dư. Tính khối lượng bạc ($\text{Ag} = 108$) thu được (đơn vị gam).",
                ["43.2", "43,2"],
                43.2,
                r"$n_{\text{saccharose}} = 0{,}1\text{ mol} \Rightarrow n_{\text{Ag}} = 4\cdot 0{,}1 = 0{,}4\text{ mol} \Rightarrow m_{\text{Ag}} = 43{,}2\text{ g}$.",
                unit="g",
            ),
        ],
    },

    # =========================================================================
    # CHƯƠNG III: HỢP CHẤT CHỨA NITROGEN
    # =========================================================================
    {
        "id": "chem-12-ctst-3",
        "subject_id": "chemistry",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương III: Hợp chất chứa Nitrogen",
        "title": "Hợp chất chứa Nitrogen: Amine, Amino Acid, Peptide & Protein",
        "summary": "Bậc và tính base của amine, cấu tạo ion lưỡng cực và tính điện di của amino acid, phản ứng màu Biuret, thủy phân peptide và sự đông tụ/biến tính protein – enzyme.",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1203,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Xác định đúng bậc, danh pháp và so sánh được lực base của **amine** (alkylamine vs arylamine); giải thích sâu bản chất **ion lưỡng cực**, tính lưỡng tính và sự di chuyển trong điện trường (điện di) của **amino acid**; hiểu liên kết peptide ($-\text{CO}-\text{NH}-$), phản ứng màu Biuret, sự biến tính **protein** và vai trò xúc tác của **enzyme**.

![Sơ đồ tính lưỡng tính amino acid, liên kết peptide và phản ứng màu Biuret](/diagrams/chemistry/chem-12-ctst-3.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** Cặp electron tự do trên nguyên tử $\text{N}$ là nguồn gốc tạo nên **tính base** của mọi amine (khả năng nhận proton $\text{H}^+$). Nhóm đẩy electron (alkyl $-\text{CH}_3, -\text{C}_2\text{H}_5$) làm tăng mật độ electron trên $\text{N}$ nên **tăng lực base** mạnh hơn $\text{NH}_3$; ngược lại vòng benzene ($-\text{C}_6\text{H}_5$) hút electron làm **giảm mạnh lực base** của aniline. Khi một phân tử mang đồng thời cả nhóm $-\text{NH}_2$ (base) và $-\text{COOH}$ (acid), ta thu được **amino acid** tồn tại chủ yếu ở dạng **ion lưỡng cực** $\text{H}_3\text{N}^+-\text{R}-\text{COO}^-$ — giải thích vì sao chúng là chất rắn kết tinh, nóng chảy cao và dễ tan trong nước!

#### 2.1. Amine: Bậc, Tính base & Phản ứng đặc trưng

- **Bậc của amine** = số nguyên tử $\text{H}$ trong $\text{NH}_3$ bị thay thế bởi gốc hydrocarbon (khác bậc alcohol!): $\text{RNH}_2$ (bậc I), $\text{R}_2\text{NH}$ (bậc II), $\text{R}_3\text{N}$ (bậc III).
- **Trật tự lực base trong nước:** $\text{C}_6\text{H}_5\text{NH}_2\text{ (aniline)} < \text{NH}_3 < \text{CH}_3\text{NH}_2 < (\text{CH}_3)_2\text{NH}$.
- **Phản ứng với $\text{HNO}_2$ (điểm mới GDPT 2018):** Alkylamine bậc I tạo alcohol và khí $\text{N}_2\uparrow$; **aniline** tác dụng $\text{HNO}_2$ ở $0\text{–}5^\circ\text{C}$ tạo **muối diazonium** $[\text{C}_6\text{H}_5\text{N}_2]^+\text{Cl}^-$ (nguyên liệu tổng hợp phẩm nhuộm azo).

**Phản ứng nhận biết aniline bằng nước bromine (tạo kết tủa trắng):**
$$\text{C}_6\text{H}_5\text{NH}_2 + 3\text{Br}_2 \longrightarrow \text{C}_6\text{H}_2\text{Br}_3\text{NH}_2\downarrow\text{ (trắng)} + 3\text{HBr}$$

#### 2.2. Amino Acid, Peptide & Protein

**Cân bằng ion của $\alpha$-amino acid theo $\text{pH}$ (điện di):**
$$\text{H}_3\text{N}^+\text{RCOOH}\; (\text{pH thấp}) \xrightleftharpoons{+\text{OH}^-} \text{H}_3\text{N}^+\text{RCOO}^-\; (\text{pH} = \text{pI}) \xrightleftharpoons{+\text{OH}^-} \text{H}_2\text{NRCOO}^-\; (\text{pH cao})$$

**Thủy phân hoàn toàn $k$-peptide trong môi trường acid/enzyme:**
$$(k\text{-peptide}) + (k - 1)\text{H}_2\text{O} \xrightarrow{\text{H}^+/\text{enzyme}} k\text{ }\alpha\text{-amino acid}$$

**Thủy phân $k$-peptide đơn chức trong dung dịch $\text{NaOH}$ dư:**
$$(k\text{-peptide}) + k\text{NaOH} \xrightarrow{t^\circ} \text{hỗn hợp muối} + \text{H}_2\text{O}$$

| Amino acid chuẩn GDPT 2018 | Kí hiệu & Công thức cấu tạo | $M$ | Tác dụng với quỳ tím |
| :--- | :--- | :--- | :--- |
| Glycine | $\text{Gly}$: $\text{H}_2\text{N}-\text{CH}_2-\text{COOH}$ | $75$ | Không đổi màu ($1\text{ NH}_2,\; 1\text{ COOH}$) |
| Alanine | $\text{Ala}$: $\text{CH}_3-\text{CH(NH}_2)-\text{COOH}$ | $89$ | Không đổi màu ($1\text{ NH}_2,\; 1\text{ COOH}$) |
| Valine | $\text{Val}$: $(\text{CH}_3)_2\text{CH}-\text{CH(NH}_2)-\text{COOH}$ | $117$ | Không đổi màu ($1\text{ NH}_2,\; 1\text{ COOH}$) |
| Lysine | $\text{Lys}$: $\text{H}_2\text{N}-[\text{CH}_2]_4-\text{CH(NH}_2)-\text{COOH}$ | $146$ | **Hóa xanh** ($2\text{ NH}_2 > 1\text{ COOH}$) |
| Glutamic acid | $\text{Glu}$: $\text{HOOC}-[\text{CH}_2]_2-\text{CH(NH}_2)-\text{COOH}$ | $147$ | **Hóa đỏ** ($2\text{ COOH} > 1\text{ NH}_2$) |

- **Phản ứng màu Biuret:** Peptide có từ **$2$ liên kết peptide trở lên** (tripeptide trở lên) và protein tác dụng với $\text{Cu(OH)}_2/\text{OH}^-$ tạo phức **màu tím đặc trưng** (**dipeptide không có phản ứng này!**). Ngoài ra, lòng trắng trứng (protein) tác dụng $\text{HNO}_3$ đặc tạo kết tủa **màu vàng** và bị đông tụ/biến tính bởi nhiệt độ, acid, kiềm hoặc muối kim loại nặng.

> **[Công thức trọng tâm]** Công thức tính nhanh THPTQG chương Nitrogen:
> • **Số liên kết peptide** trong $k$-peptide là $(k - 1)$; phân tử khối $M_{\text{peptide}} = \sum M_{\text{amino acid}} - 18(k - 1)$.
> • **Bảo toàn khối lượng muối amine + $\text{HCl}$:** $m_{\text{muối}} = m_{\text{amine}} + 36{,}5\cdot n_{\text{HCl}}$ (tương tự amino acid + $\text{HCl}$: tăng $36{,}5\text{ g/mol}$; amino acid + $\text{NaOH}$: $m_{\text{muối}} = m_{\text{AA}} + 22\cdot n_{\text{NaOH}}$!).
> • **Thủy phân $k$-peptide trong $\text{HCl}$ dư:** $(k\text{-peptide}) + (k - 1)\text{H}_2\text{O} + k\text{HCl} \to \text{muối chloride}$ (chú ý cả nước lẫn $\text{HCl}$!).

### 3. Phân dạng toán & Quy trình giải chi tiết

1. **Dạng 1: Phân biệt amine, amino acid, peptide và protein.**
   - *Bước 1:* Nhúng quỳ tím: hóa đỏ ($\text{Glu}$), hóa xanh (alkylamine, $\text{Lys}$), không đổi màu (aniline, $\text{Gly, Ala, Val}$, peptide, albumin).
   - *Bước 2:* Dùng nước $\text{Br}_2$ nhận aniline (kết tủa trắng); dùng $\text{Cu(OH)}_2/\text{OH}^-$ nhận tripeptide/protein (màu tím Biuret); đun nóng nhận albumin (đông tụ trắng).
2. **Dạng 2: Bài toán lưỡng tính amino acid tác dụng lần lượt $\text{HCl}$ và $\text{NaOH}$.**
   - *Bước 1:* Khi cho amino acid phản ứng với $\text{HCl}$ rồi cho hỗn hợp sau phản ứng tác dụng tiếp với $\text{NaOH}$, **coi như $\text{NaOH}$ tác dụng độc lập với cả amino acid ban đầu lẫn $\text{HCl}$ ban đầu**!
   - *Bước 2:* Tính nhanh $n_{\text{NaOH}} = n_{\text{HCl}} + n_{\text{COOH}}$ và dùng bảo toàn khối lượng suy ra khối lượng muối khan.
3. **Dạng 3: Thủy phân hoàn toàn và không hoàn toàn peptide.**
   - *Bước 1:* Đếm số tripeptide/dipeptide thu được khi thủy phân không hoàn toàn bằng cách trượt cửa sổ trên chuỗi ban đầu (VD: $\text{Gly–Ala–Val–Ala}$ cắt ra $2$ tripeptide là $\text{Gly–Ala–Val}$ và $\text{Ala–Val–Ala}$).
   - *Bước 2:* Tính $M_{\text{peptide}}$ theo quy tắc trừ $18(k - 1)$ rồi lập bảo toàn khối lượng với $\text{NaOH}$ hoặc $\text{HCl}$.

> **[Ví dụ minh họa]** Cho $14{,}6\text{ g}$ dipeptide $\text{Gly–Ala}$ tác dụng vừa đủ với dung dịch $\text{NaOH}$ đun nóng. Tính khối lượng muối khan thu được sau phản ứng.
> • **Bước 1:** $M_{\text{Gly–Ala}} = 75 + 89 - 18 = 146 \Rightarrow n_{\text{Gly–Ala}} = \frac{14{,}6}{146} = 0{,}1\text{ mol}$.
> • **Bước 2:** Phương trình $\text{Gly–Ala} + 2\text{NaOH} \xrightarrow{t^\circ} \text{Gly–Na} + \text{Ala–Na} + \text{H}_2\text{O}$.
> • **Bước 3 (Bảo toàn khối lượng):** $m_{\text{muối}} = 14{,}6 + 0{,}2\cdot 40 - 0{,}1\cdot 18 = 20{,}8\text{ g}$. (Kiểm tra: $0{,}1\cdot 97 + 0{,}1\cdot 111 = 20{,}8\text{ g}$, chính xác!)

### 4. Mẹo giải nhanh, Bẫy đề thi & Ứng dụng thực tế

> **[Mẹo giải nhanh]**
> • **Quy tắc tính hướng dịch chuyển điện di amino acid:** Nếu $\text{pH}_{\text{môi trường}} < \text{pI}$ $\Rightarrow$ dư $\text{H}^+$ nên amino acid tích điện **dương (cation)**, dịch chuyển về cực **âm (cathode)**; nếu $\text{pH} > \text{pI}$ $\Rightarrow$ tích điện **âm (anion)**, dịch chuyển về cực **dương (anode)**; nếu $\text{pH} \approx \text{pI}$ thì hầu như đứng yên!
> • **Tính nhanh khối lượng muối $\text{Gly}$/$\text{Ala}$ với kiềm:** Chỉ cần lấy $m_{\text{AA}} + 22\cdot n_{\text{NaOH}}$ (với $\text{KOH}$ là $+ 38\cdot n_{\text{KOH}}$) vì thay $1\text{ H}$ bằng $1\text{ Na}$ tăng $23 - 1 = 22\text{ g/mol}$.

> **[Bẫy & Sai lầm thường gặp]**
> • **Bẫy 1 — Cho rằng mọi amine đều làm xanh quỳ tím:** Aniline ($\text{C}_6\text{H}_5\text{NH}_2$) có lực base quá yếu nên **KHÔNG làm đổi màu quỳ tím**; ngoài ra aniline rất ít tan trong nước tạo hai lớp tách biệt.
> • **Bẫy 2 — Nhầm dipeptide có phản ứng màu Biuret:** Dipeptide ($\text{Gly–Ala}$) chỉ có **$1$ liên kết peptide** nên **KHÔNG** tạo phức màu tím Biuret với $\text{Cu(OH)}_2/\text{OH}^-$.
> • **Bẫy 3 — Đếm sai số phân tử $\text{H}_2\text{O}$ khi thủy phân $k$-peptide trong $\text{NaOH}$:** $k$-peptide đơn chức cộng $k\text{ NaOH}$ chỉ sinh ra **$1\text{ H}_2\text{O}$** (KHÔNG phải $k\text{ H}_2\text{O}$!), còn cộng $\text{HCl}$ thì tiêu thụ thêm $(k - 1)\text{ H}_2\text{O}$!
> • **Bẫy 4 — Xác định sai bậc của amine:** $\text{CH}_3\text{CH(NH}_2)\text{CH}_3$ vẫn là **amine bậc I** (chỉ có $1$ gốc hydrocarbon gắn vào nguyên tử $\text{N}$), dù nhóm $-\text{NH}_2$ gắn vào carbon bậc II!

> **[Ứng dụng thực tế]** Muối monosodium glutamate ($\text{MSG}$) là gia vị mì chính quen thuộc trong ẩm thực; hiện tượng đông tụ protein giải thích cách nấu riêu cua, làm đậu phụ, luộc trứng và sơ cứu ngộ độc kim loại nặng bằng lòng trắng trứng/sữa; enzyme sinh học được dùng trong bột giặt sinh học phân hủy vết bẩn protein ở nhiệt độ thấp và trong công nghệ sản xuất dược phẩm.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 12)",
                "prompt_markdown": r"Cho $7{,}5\text{ g}$ glycine ($\text{H}_2\text{NCH}_2\text{COOH},\; M = 75$) tác dụng hoàn toàn với dung dịch $\text{NaOH}$ dư. Cô cạn dung dịch sau phản ứng (giả sử chỉ thu lấy muối) thu được bao nhiêu gam muối sodium glycinate? Nếu cho $7{,}5\text{ g}$ glycine tác dụng vừa đủ với dung dịch $\text{HCl}$ thì thu được bao nhiêu gam muối?",
                "hint_markdown": r"Dùng tăng giảm khối lượng: tác dụng $\text{NaOH}$ tăng $22\text{ g/mol}$ ($M_{\text{muối}} = 97$); tác dụng $\text{HCl}$ cộng thêm $36{,}5\text{ g/mol}$ ($M_{\text{muối}} = 111{,}5$).",
                "solution_markdown": r"""- Số mol glycine: $n_{\text{Gly}} = \frac{7{,}5}{75} = 0{,}1\text{ mol}$.
- **Tác dụng với $\text{NaOH}$:**
  $$\text{H}_2\text{NCH}_2\text{COOH} + \text{NaOH} \longrightarrow \text{H}_2\text{NCH}_2\text{COONa} + \text{H}_2\text{O}$$
  $$m_{\text{muối Na}} = 0{,}1\cdot 97 = 9{,}7\text{ (g)}.$$
- **Tác dụng với $\text{HCl}$:**
  $$\text{H}_2\text{NCH}_2\text{COOH} + \text{HCl} \longrightarrow \text{ClH}_3\text{NCH}_2\text{COOH}$$
  $$m_{\text{muối Cl}} = 7{,}5 + 0{,}1\cdot 36{,}5 = 11{,}15\text{ (g)}.$$""",
            },
            {
                "source_label": "Vận dụng · Bài 2 (Hóa 12)",
                "prompt_markdown": r"Cho $14{,}7\text{ g}$ glutamic acid ($\text{HOOC}-[\text{CH}_2]_2-\text{CH(NH}_2)-\text{COOH},\; M = 147$) tác dụng hoàn toàn với $150\text{ mL}$ dung dịch $\text{HCl}\; 1\text{ M}$, thu được dung dịch $X$. Cho toàn bộ dung dịch $X$ tác dụng với lượng dư dung dịch $\text{NaOH}$. Tính số mol $\text{NaOH}$ đã tham gia phản ứng.",
                "hint_markdown": r"Coi $\text{NaOH}$ phản ứng độc lập với glutamic acid ban đầu (có $2$ nhóm $-\text{COOH}$ nên tỉ lệ $1 : 2$) và với toàn bộ lượng $\text{HCl}$ đã thêm vào.",
                "solution_markdown": r"""- Số mol các chất ban đầu:
  $$n_{\text{Glu}} = \frac{14{,}7}{147} = 0{,}1\text{ mol};\qquad n_{\text{HCl}} = 0{,}15\cdot 1 = 0{,}15\text{ mol}.$$
- Khi cho toàn bộ dung dịch $X$ tác dụng với $\text{NaOH}$ dư, các quá trình trung hòa tương đương với việc $\text{NaOH}$ tác dụng với từng chất ban đầu:
  - $1\text{ mol Glu}$ có $2$ nhóm $-\text{COOH}$ nên tiêu thụ $2\text{ mol }\text{NaOH} \Rightarrow n_{\text{NaOH (Glu)}} = 2\cdot 0{,}1 = 0{,}2\text{ mol}$.
  - $\text{HCl}$ tiêu thụ lượng $\text{NaOH}$ bằng đúng $n_{\text{HCl}} = 0{,}15\text{ mol}$.
- Tổng số mol $\text{NaOH}$ đã phản ứng:
  $$n_{\text{NaOH}} = 0{,}2 + 0{,}15 = 0{,}35\text{ (mol)}.$$""",
            },
            {
                "source_label": "Vận dụng cao · Bài 3 (Hóa 12)",
                "prompt_markdown": r"Thủy phân hoàn toàn $24{,}5\text{ g}$ tripeptide $\text{Gly–Ala–Val}$ trong dung dịch $\text{HCl}$ dư, đun nóng. Tính tổng khối lượng hỗn hợp muối khan thu được sau khi cô cạn cẩn thận dung dịch.",
                "hint_markdown": r"Tính $M_{\text{Gly–Ala–Val}} = 75 + 89 + 117 - 2\cdot 18 = 245$. Chú ý $1\text{ mol}$ tripeptide đơn chức cần $2\text{ mol }\text{H}_2\text{O}$ và $3\text{ mol }\text{HCl}$ để chuyển hết thành muối chloride.",
                "solution_markdown": r"""- Phân tử khối của tripeptide $\text{Gly–Ala–Val}$ ($k = 3$, có $2$ liên kết peptide):
  $$M_{\text{Gly–Ala–Val}} = 75 + 89 + 117 - 2\cdot 18 = 245\text{ (g/mol)}.$$
- Số mol tripeptide: $n_{\text{tripeptide}} = \frac{24{,}5}{245} = 0{,}1\text{ mol}$.
- Phương trình sơ đồ thủy phân hoàn toàn trong $\text{HCl}$ dư:
  $$\text{Gly–Ala–Val} + 2\text{H}_2\text{O} + 3\text{HCl} \xrightarrow{t^\circ} \text{Gly}\cdot\text{HCl} + \text{Ala}\cdot\text{HCl} + \text{Val}\cdot\text{HCl}$$
- Áp dụng định luật bảo toàn khối lượng:
  $$m_{\text{muối}} = m_{\text{tripeptide}} + m_{\text{H}_2\text{O}} + m_{\text{HCl}} = 24{,}5 + 0{,}2\cdot 18 + 0{,}3\cdot 36{,}5 = 24{,}5 + 3{,}6 + 10{,}95 = 39{,}05\text{ (g)}.$$""",
            },
        ],
        "quiz": [
            _mc(
                r"Dung dịch chất nào sau đây làm quỳ tím chuyển sang màu **xanh**?",
                [r"Aniline ($\text{C}_6\text{H}_5\text{NH}_2$)", r"Glycine", r"Glutamic acid", r"Lysine"],
                3,
                r"Lysine có $2$ nhóm $-\text{NH}_2$ và $1$ nhóm $-\text{COOH}$ nên dung dịch có môi trường base ($\text{pH} > 7$), làm quỳ tím hóa xanh.",
            ),
            _mc(
                r"Peptide nào sau đây **không** cho phản ứng màu Biuret với $\text{Cu(OH)}_2$ trong môi trường kiềm?",
                [r"$\text{Gly–Ala}$", r"$\text{Gly–Ala–Val}$", r"$\text{Ala–Gly–Gly}$", r"Albumin (lòng trắng trứng)"],
                0,
                r"$\text{Gly–Ala}$ là dipeptide (chỉ có $1$ liên kết peptide) nên không tạo phức màu tím Biuret.",
            ),
            _mc(
                r"Số liên kết peptide có trong phân tử tetrapeptide $\text{Gly–Ala–Gly–Val}$ là:",
                [r"$2$", r"$3$", r"$4$", r"$5$"],
                1,
                r"Tetrapeptide gồm $4$ gốc $\alpha$-amino acid nối tiếp nên có $4 - 1 = 3$ liên kết peptide.",
            ),
            _mc(
                r"Trong dung dịch có $\text{pH} = 2$ (môi trường acid mạnh), glycine ($\text{pI} \approx 6{,}0$) tồn tại chủ yếu ở dạng nào và di chuyển về cực nào khi đặt trong điện trường?",
                [
                    r"Dạng cation $\text{H}_3\text{N}^+\text{CH}_2\text{COOH}$, di chuyển về cực âm (cathode)",
                    r"Dạng anion $\text{H}_2\text{NCH}_2\text{COO}^-$, di chuyển về cực dương (anode)",
                    r"Dạng ion lưỡng cực, đứng yên không di chuyển",
                    r"Dạng phân tử trung hòa không mang điện",
                ],
                0,
                r"Vì $\text{pH} = 2 < \text{pI} = 6{,}0$, nhóm $-\text{COO}^-$ nhận $\text{H}^+$ tạo cation $\text{H}_3\text{N}^+\text{CH}_2\text{COOH}$ nên di chuyển về cực âm.",
            ),
            _tf(
                r"Xét tính đúng/sai của các phát biểu sau về hợp chất chứa nitrogen:",
                [
                    r"Aniline tác dụng với nước bromine ở nhiệt độ thường tạo kết tủa trắng 2,4,6-tribromoaniline.",
                    r"Methylamine có tính base mạnh hơn ammonia do nhóm $-\text{CH}_3$ đẩy electron về phía nguyên tử nitrogen.",
                    r"Amino acid là chất lỏng dễ bay hơi ở điều kiện thường do không có liên kết ion.",
                    r"Đun nóng dung dịch lòng trắng trứng (albumin) xảy ra hiện tượng đông tụ protein.",
                ],
                [True, True, False, True],
                r"a) Đúng | b) Đúng | c) Sai (amino acid tồn tại ở dạng ion lưỡng cực nên là chất rắn kết tinh, nhiệt độ nóng chảy cao) | d) Đúng.",
            ),
            _sa(
                r"Cho $7{,}5\text{ g}$ glycine ($M = 75$) tác dụng vừa đủ với dung dịch $\text{NaOH}$. Tính khối lượng muối sodium glycinate ($M = 97$) thu được (đơn vị gam).",
                ["9.7", "9,7"],
                9.7,
                r"$n_{\text{Gly}} = 0{,}1\text{ mol} \Rightarrow m_{\text{muối}} = 0{,}1\cdot 97 = 9{,}7\text{ g}$.",
                unit="g",
            ),
            _sa(
                r"Thủy phân không hoàn toàn pentapeptide $\text{Gly–Ala–Val–Ala–Gly}$ có thể thu được tối đa bao nhiêu loại tripeptide khác nhau?",
                ["3"],
                3,
                r"Có $3$ đoạn tripeptide liên tiếp khác nhau: $\text{Gly–Ala–Val}$, $\text{Ala–Val–Ala}$ và $\text{Val–Ala–Gly}$.",
            ),
        ],
    },

    # =========================================================================
    # CHƯƠNG IV: POLYMER
    # =========================================================================
    {
        "id": "chem-12-kntt-3",
        "subject_id": "chemistry",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương IV: Polymer",
        "title": "Đại cương Polymer, Chất dẻo, Tơ, Cao su & Vật liệu Composite",
        "summary": "Phân loại polymer, phản ứng trùng hợp vs trùng ngưng, chất dẻo (PE, PP, PVC, PS, PMMA), tơ (thiên nhiên, tổng hợp, bán tổng hợp), cao su lưu hóa, keo dán và vật liệu composite.",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1204,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Phân biệt rõ đặc điểm cấu trúc mạch (không nhánh, phân nhánh, mạng không gian) và tính chất vật lí của **polymer**; nắm vững hai cơ chế tổng hợp cốt lõi (**trùng hợp** và **trùng ngưng**); hệ thống hóa đầy đủ $5$ nhóm vật liệu polymer quan trọng theo GDPT 2018 (**chất dẻo, vật liệu composite, tơ, cao su và keo dán**) cùng giải pháp xử lí rác thải nhựa bền vững.

![Sơ đồ so sánh phản ứng trùng hợp với trùng ngưng và cấu trúc mạch polymer](/diagrams/chemistry/chem-12-kntt-3.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** **Polymer** là những hợp chất có phân tử khối rất lớn do hàng nghìn đơn vị nhỏ gọi là **mắt xích** liên kết cộng hóa trị với nhau tạo nên. Vì mỗi mẫu polymer là hỗn hợp nhiều chuỗi dài ngắn khác nhau nên polymer **không có nhiệt độ nóng chảy xác định** mà nóng chảy trong một khoảng nhiệt độ rộng; phần lớn là chất rắn, không bay hơi và không tan trong nước.

#### 2.1. Phân biệt Phản ứng Trùng hợp và Phản ứng Trùng ngưng

**Phản ứng trùng hợp (tổng hợp PE, PP, PVC, PS, PMMA, cao su buna...):**
$$n\text{CH}_2=\text{CH}-\text{Cl} \xrightarrow{t^\circ,\; p,\; \text{xt}} \left(-\text{CH}_2-\text{CHCl}-\right)_n\text{ (PVC)}$$

**Phản ứng trùng ngưng tổng hợp tơ nylon-6,6:**
$$n\text{H}_2\text{N}[\text{CH}_2]_6\text{NH}_2 + n\text{HOOC}[\text{CH}_2]_4\text{COOH} \xrightarrow{t^\circ} \left(-\text{NH}[\text{CH}_2]_6\text{NHCO}[\text{CH}_2]_4\text{CO}-\right)_n + 2n\text{H}_2\text{O}$$

**Phản ứng trùng hợp đồng thời (đồng trùng hợp) tạo cao su buna-S:**
$$n\text{CH}_2=\text{CH}-\text{CH}=\text{CH}_2 + n\text{C}_6\text{H}_5\text{CH}=\text{CH}_2 \xrightarrow{t^\circ,\; p,\; \text{xt}} \left(-\text{CH}_2-\text{CH}=\text{CH}-\text{CH}_2-\text{CH(C}_6\text{H}_5)-\text{CH}_2-\right)_n$$

**Hệ số polymer hóa $n$ (độ polymer hóa trung bình):**
$$n = \frac{\overline{M}_{\text{polymer}}}{M_{\text{mắt xích}}}$$

| Tiêu chí so sánh | Phản ứng Trùng hợp | Phản ứng Trùng ngưng |
| :--- | :--- | :--- |
| Điều kiện của monomer | Có **liên kết bội** ($\text{C=C}$) hoặc **vòng kém bền** (như caprolactam) | Có ít nhất **$2$ nhóm chức** có khả năng phản ứng ($-\text{OH}, -\text{COOH}, -\text{NH}_2$) |
| Sản phẩm phụ | **Không** sinh phân tử nhỏ ($M_{\text{mắt xích}} = M_{\text{monomer}}$) | **Có** giải phóng phân tử nhỏ (thường là $\text{H}_2\text{O}$) |
| Ví dụ tiêu biểu | PE, PP, PVC, PS, PMMA (thủy tinh hữu cơ), tơ nitron (olon), cao su buna, **tơ capron** (từ caprolactam) | Tơ nylon-6,6, tơ nylon-6 (từ $\varepsilon$-aminocaproic acid), tơ lapsan (PET), nhựa phenol-formaldehyde (PPF) |

#### 2.2. Hệ thống $5$ nhóm Vật liệu Polymer chuẩn GDPT 2018

| Nhóm vật liệu | Đại diện tiêu biểu & Nguồn gốc | Đặc điểm cấu trúc & Ứng dụng nổi bật |
| :--- | :--- | :--- |
| **Chất dẻo** | PE, PP, PVC, PS, PMMA (thủy tinh hữu cơ), PPF (nhựa bakelite) | Tính dẻo; PE/PP/PVC/PS mạch không nhánh (nhiệt dẻo tái chế được), nhựa bakelite mạch mạng không gian (nhiệt rắn) |
| **Vật liệu Composite** | Gồm **vật liệu cốt** (sợi thủy tinh, sợi carbon, bột gỗ) + **vật liệu nền** (nhựa polymer) | Nhẹ, độ bền cơ học và chịu ăn mòn vượt trội so với từng thành phần riêng lẻ (vỏ tàu, cánh máy bay, khung xe đạp) |
| **Tơ** | *Thiên nhiên:* bông, len, tơ tằm; *Bán tổng hợp:* tơ visco, cellulose acetate; *Tổng hợp:* nylon-6,6, capron, nitron (olon), lapsan | Mạch không nhánh, sắp xếp song song; tơ **polyamide** (nylon-6,6, capron, tơ tằm) kém bền trong acid/kiềm vì chứa liên kết $-\text{CO}-\text{NH}-$ |
| **Cao su** | *Thiên nhiên:* polyisoprene (cấu hình *cis*); *Tổng hợp:* buna, buna-S, buna-N, isoprene, chloroprene | Có tính đàn hồi cao; **lưu hóa cao su** bằng lưu huỳnh tạo cầu nối disulfide ($-\text{S}-\text{S}-$) chuyển mạch thẳng thành **mạng không gian** bền hơn |
| **Keo dán** | Nhựa vá săm, **keo dán epoxy** (2 thành phần: nhựa epoxy + chất đóng rắn), keo poly(urea-formaldehyde) | Kết dính bề mặt vật liệu mà không làm biến đổi bản chất hóa học của vật liệu được dán |

> **[Công thức trọng tâm]** Phân loại cấu trúc mạch polymer cực hay thi THPTQG:
> • **Mạch phân nhánh:** chỉ nhớ $2$ đại diện kinh điển — **amylopectin** (trong tinh bột) và **glycogen**.
> • **Mạch mạng không gian:** chỉ nhớ $2$ đại diện kinh điển — **cao su lưu hóa** và **nhựa bakelite** (nhựa rezit / phenol-formaldehyde đóng rắn).
> • **Mạch không nhánh:** hầu hết polymer còn lại (PE, PVC, PP, PS, amylose, cellulose, các loại tơ, cao su thiên nhiên chưa lưu hóa).

### 3. Phân dạng toán & Quy trình giải chi tiết

1. **Dạng 1: Xác định hệ số polymer hóa $n$ và phân tử khối polymer.**
   - *Bước 1:* Viết chính xác công thức $1$ mắt xích và tính $M_{\text{mắt xích}}$ (VD: PE $= 28$, PP $= 42$, PVC $= 62{,}5$, PS $= 104$, capron $= 113$, nylon-6,6 $= 226$).
   - *Bước 2:* Tính $n = \frac{\overline{M}_{\text{polymer}}}{M_{\text{mắt xích}}}$ (làm tròn số nguyên gần nhất).
2. **Dạng 2: Tìm tỉ lệ mắt xích trong đồng trùng hợp (cao su buna-S, buna-N).**
   - *Bước 1:* Đặt tỉ lệ số mắt xích là $a : b$ (VD: $a$ mắt xích buta-1,3-diene $\text{C}_4\text{H}_6$ và $b$ mắt xích styrene $\text{C}_8\text{H}_8$ hoặc acrylonitrile $\text{C}_3\text{H}_3\text{N}$).
   - *Bước 2:* Dựa vào dữ kiện phần trăm khối lượng $\text{N}$, phần trăm $\text{C}$, hoặc số mol $\text{Br}_2$ cộng vào nối đôi (chỉ mắt xích butadiene còn $1$ nối đôi $\text{C=C}$ tác dụng $\text{Br}_2$ tỉ lệ $1 : 1$!) để lập tỉ lệ $a / b$.
3. **Dạng 3: Bài toán hiệu suất tổng hợp PVC, PE, nhựa trong chuỗi sản xuất.**
   - *Bước 1:* Viết sơ đồ bảo toàn nguyên tố $\text{C}$ (VD: $2\text{CH}_4 \to \text{C}_2\text{H}_2 \to \text{CH}_2=\text{CHCl} \to \text{PVC}$).
   - *Bước 2:* Nhân gộp hiệu suất các giai đoạn $H_{\text{tổng}} = H_1\cdot H_2\cdot H_3$ rồi tính khối lượng / thể tích.

> **[Ví dụ minh họa]** Một mẫu cao su buna-N (đồng trùng hợp giữa buta-1,3-diene $\text{C}_4\text{H}_6$ và acrylonitrile $\text{CH}_2=\text{CH}-\text{CN}$) chứa $8{,}696\%$ khối lượng nitrogen. Tìm tỉ lệ số mắt xích buta-1,3-diene và acrylonitrile trong mẫu cao su đó.
> • **Bước 1:** Đặt công thức trung bình $(\text{C}_4\text{H}_6)_a(\text{C}_3\text{H}_3\text{N})_b$ với $M_{\text{C}_4\text{H}_6} = 54$, $M_{\text{C}_3\text{H}_3\text{N}} = 53$.
> • **Bước 2:** $\%m_{\text{N}} = \frac{14b}{54a + 53b} = 0{,}08696 \Leftrightarrow 14b = 4{,}6958a + 4{,}6089b \Leftrightarrow 9{,}391b \approx 4{,}696a \Rightarrow \frac{a}{b} = 2$. Vậy tỉ lệ mắt xích là $2 : 1$.

### 4. Mẹo giải nhanh, Bẫy đề thi & Ứng dụng thực tế

> **[Mẹo giải nhanh]**
> • **Mẹo nhớ $3$ loại tơ bán tổng hợp (nhân tạo) vs tổng hợp:** Tơ bán tổng hợp **chỉ gồm** các tơ chế biến từ **cellulose thiên nhiên** là **tơ visco** và **tơ cellulose acetate**! Còn tơ nylon-6,6, capron, nitron (olon), lapsan đều là **tơ tổng hợp**!
> • **Mẹo nhớ tơ nitron (olon):** Được trùng hợp từ acrylonitrile $\text{CH}_2=\text{CH}-\text{CN}$ (có chữ *nitron* nhưng KHÔNG chứa nhóm amide $-\text{CO}-\text{NH}-$ và được điều chế bằng **trùng hợp**, không phải trùng ngưng!).

> **[Bẫy & Sai lầm thường gặp]**
> • **Bẫy 1 — Cho rằng tơ visco và tơ cellulose acetate là tơ tổng hợp:** Đây là bẫy kinh điển — chúng thuộc nhóm **tơ bán tổng hợp (nhân tạo)** vì giữ nguyên khung mạch cellulose có sẵn trong thiên nhiên.
> • **Bẫy 2 — Nhầm tơ nylon-6 (tơ capron) chỉ điều chế bằng trùng ngưng:** Tơ nylon-6 có thể điều chế bằng **cả hai cách**: trùng ngưng $\varepsilon$-aminocaproic acid HOẶC **trùng hợp** mở vòng caprolactam!
> • **Bẫy 3 — Cho rằng mọi polymer đều bền trong môi trường kiềm/acid:** Các polymer chứa nhóm ester (tơ lapsan, PMMA) hoặc nhóm amide (tơ tằm, len, tơ nylon-6,6, capron) bị **thủy phân cắt mạch** khi đun nóng với dung dịch acid hoặc kiềm (đó là lí do không giặt áo lụa tơ tằm/len bằng xà phòng có độ kiềm cao!).
> • **Bẫy 4 — Quên hệ số $2$ khi tính từ methane $\text{CH}_4$ sang PVC:** $2\text{CH}_4$ mới tạo ra $1\text{ C}_2\text{H}_2 \to 1$ mắt xích PVC ($\text{C}_2\text{H}_3\text{Cl}$).

> **[Ứng dụng thực tế]** Vật liệu **composite sợi carbon** giúp giảm tới $30\text{–}50\%$ trọng lượng thân máy bay Boeing 787 và xe điện, tiết kiệm nhiên liệu vượt trội; cao su buna-N chịu dầu tốt dùng làm gioăng động cơ ô tô; nhựa phân hủy sinh học **PLA** (poly(lactic acid) sản xuất từ tinh bột ngô) đang thay thế dần túi nylon PE/PP khó phân hủy nhằm giảm ô nhiễm vi nhựa.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 12)",
                "prompt_markdown": r"Một mẫu poly(vinyl chloride) (PVC) có phân tử khối trung bình là $250\,000\text{ amu}$. Tính hệ số polymer hóa $n$ của mẫu PVC này và viết phương trình phản ứng trùng hợp điều chế PVC từ vinyl chloride.",
                "hint_markdown": r"Tính phân tử khối của $1$ mắt xích $-\text{CH}_2-\text{CHCl}-$ ($\text{C}_2\text{H}_3\text{Cl} = 62{,}5$), sau đó lấy $\overline{M}$ chia cho $62{,}5$.",
                "solution_markdown": r"""- Phương trình trùng hợp điều chế PVC:
  $$n\text{CH}_2=\text{CH}-\text{Cl} \xrightarrow{t^\circ,\; p,\; \text{xt}} \left(-\text{CH}_2-\text{CHCl}-\right)_n$$
- Phân tử khối của $1$ mắt xích PVC ($\text{C}_2\text{H}_3\text{Cl}$): $M_{\text{mắt xích}} = 2\cdot 12 + 3\cdot 1 + 35{,}5 = 62{,}5$.
- Hệ số polymer hóa trung bình:
  $$n = \frac{250\,000}{62{,}5} = 4\,000.$$""",
            },
            {
                "source_label": "Vận dụng · Bài 2 (Hóa 12)",
                "prompt_markdown": r"Cứ $5{,}668\text{ g}$ cao su buna-S phản ứng vừa hết với $3{,}462\text{ g}$ $\text{Br}_2$ trong $\text{CCl}_4$. Tính tỉ lệ số mắt xích buta-1,3-diene ($\text{C}_4\text{H}_6,\; M = 54$) và styrene ($\text{C}_8\text{H}_8,\; M = 104$) trong mẫu cao su trên (làm tròn đến tỉ lệ nguyên tối giản).",
                "hint_markdown": r"Trong cao su buna-S, chỉ mỗi mắt xích buta-1,3-diene còn $1$ liên kết đôi $\text{C=C}$ phản ứng với $\text{Br}_2$ theo tỉ lệ $1 : 1$, còn vòng benzene của styrene không cộng $\text{Br}_2$.",
                "solution_markdown": r"""- Số mol $\text{Br}_2$ phản ứng: $n_{\text{Br}_2} = \frac{3{,}462}{160} \approx 0{,}02164\text{ mol}$.
- Vì mỗi mắt xích $-\text{CH}_2-\text{CH}=\text{CH}-\text{CH}_2-$ cộng $1\text{ phân tử }\text{Br}_2$ nên số mol mắt xích butadiene là $n_{\text{C}_4\text{H}_6} = 0{,}02164\text{ mol}$.
- Khối lượng mắt xích butadiene: $m_{\text{C}_4\text{H}_6} = 0{,}02164\cdot 54 \approx 1{,}1685\text{ g}$.
- Khối lượng và số mol mắt xích styrene:
  $$m_{\text{C}_8\text{H}_8} = 5{,}668 - 1{,}1685 = 4{,}4995\text{ g} \Rightarrow n_{\text{C}_8\text{H}_8} = \frac{4{,}4995}{104} \approx 0{,}04326\text{ mol}.$$
- Tỉ lệ số mắt xích butadiene : styrene là $\frac{0{,}02164}{0{,}04326} = \frac{1}{2}$ (tỉ lệ $1 : 2$).""",
            },
            {
                "source_label": "Vận dụng cao · Bài 3 (Hóa 12)",
                "prompt_markdown": r"Trong công nghiệp hóa dầu, người ta sản xuất PVC từ khí thiên nhiên (chứa $90\%$ methane $\text{CH}_4$ theo thể tích) theo sơ đồ: $\text{CH}_4 \xrightarrow{H_1 = 20\%} \text{C}_2\text{H}_2 \xrightarrow{H_2 = 80\%} \text{CH}_2=\text{CHCl} \xrightarrow{H_3 = 90\%} \text{PVC}$. Tính thể tích khí thiên nhiên (đơn vị $\text{m}^3$ ở đkc, $24{,}79\text{ L/mol}$, làm tròn đến hàng đơn vị) cần dùng để sản xuất $1\text{ tấn}$ PVC.",
                "hint_markdown": r"Sơ đồ bảo toàn nguyên tố $\text{C}$: $2\text{CH}_4 \to 1\text{ mắt xích PVC}$ ($M = 62{,}5$). Tính số kmol PVC, nhân $2$ ra số kmol $\text{CH}_4$ lí thuyết, rồi chia cho tích hiệu suất $H_1 H_2 H_3$ và chia tiếp cho hàm lượng $90\%$.",
                "solution_markdown": r"""- Sơ đồ tổng hợp theo bảo toàn carbon: $2\text{CH}_4 \longrightarrow \text{C}_2\text{H}_2 \longrightarrow \text{C}_2\text{H}_3\text{Cl} \longrightarrow \frac{1}{n}\text{PVC}\;(62{,}5)$.
- Số kmol mắt xích PVC trong $1\text{ tấn} = 1000\text{ kg}$ PVC:
  $$n_{\text{PVC}} = \frac{1000}{62{,}5} = 16\text{ (kmol)}.$$
- Hiệu suất toàn bộ quá trình: $H_{\text{tổng}} = 0{,}20\cdot 0{,}80\cdot 0{,}90 = 0{,}144$ ($14{,}4\%$).
- Số kmol $\text{CH}_4$ thực tế cần dùng:
  $$n_{\text{CH}_4} = \frac{2\cdot 16}{0{,}144} = \frac{32}{0{,}144} \approx 222{,}22\text{ (kmol)}.$$
- Thể tích khí thiên nhiên ($90\%\text{ CH}_4$) ở đkc ($24{,}79\text{ m}^3/\text{kmol}$):
  $$V_{\text{khí thiên nhiên}} = \frac{222{,}22\cdot 24{,}79}{0{,}90} \approx 6\,121\text{ (m}^3\text{)}.$$""",
            },
        ],
        "quiz": [
            _mc(
                r"Polymer nào sau đây thuộc loại **tơ bán tổng hợp (nhân tạo)**?",
                [r"Tơ nylon-6,6", r"Tơ visco", r"Tơ nitron (olon)", r"Tơ tằm"],
                1,
                r"Tơ visco và tơ cellulose acetate được chế biến hóa học từ cellulose tự nhiên nên là tơ bán tổng hợp.",
            ),
            _mc(
                r"Polymer nào sau đây được điều chế bằng **phản ứng trùng ngưng**?",
                [r"Polyethylene (PE)", r"Poly(vinyl chloride) (PVC)", r"Tơ nylon-6,6", r"Tơ nitron (olon)"],
                2,
                r"Tơ nylon-6,6 được tổng hợp bằng phản ứng trùng ngưng giữa hexamethylenediamine và adipic acid (tách $\text{H}_2\text{O}$).",
            ),
            _mc(
                r"Polymer nào sau đây có cấu trúc **mạch mạng không gian**?",
                [r"Amylopectin", r"Poly(methyl methacrylate)", r"Cao su lưu hóa", r"Cellulose"],
                2,
                r"Cao su lưu hóa (và nhựa bakelite) có các cầu nối liên kết chéo giữa các mạch tạo mạng không gian.",
            ),
            _mc(
                r"Thành phần cấu tạo cơ bản của một **vật liệu composite** gồm hai phần chính là:",
                [
                    r"Vật liệu cốt và vật liệu nền",
                    r"Monomer và chất xúc tác",
                    r"Cao su thiên nhiên và lưu huỳnh",
                    r"Tinh bột và cellulose",
                ],
                0,
                r"Vật liệu composite được tổ hợp từ vật liệu cốt (tăng độ bền cơ học) phân tán trong vật liệu nền (gắn kết các thành phần).",
            ),
            _tf(
                r"Xét tính đúng/sai của các phát biểu sau về polymer và vật liệu polymer:",
                [
                    r"Đa số polymer là chất rắn, không bay hơi và không có nhiệt độ nóng chảy xác định.",
                    r"Tơ tằm và tơ nylon-6,6 đều thuộc loại tơ polyamide nên kém bền trong dung dịch acid và kiềm mạnh.",
                    r"Poly(methyl methacrylate) (thủy tinh hữu cơ) được tổng hợp bằng phản ứng trùng ngưng.",
                    r"Quá trình lưu hóa cao su tạo các cầu nối $-\text{S}-\text{S}-$ giúp cao su tăng độ bền cơ học và độ đàn hồi.",
                ],
                [True, True, False, True],
                r"a) Đúng | b) Đúng | c) Sai (PMMA được tổng hợp bằng phản ứng trùng hợp methyl methacrylate $\text{CH}_2=\text{C(CH}_3)\text{COOCH}_3$) | d) Đúng.",
            ),
            _sa(
                r"Một đoạn mạch phân tử polyethylene (PE, mắt xích $-\text{CH}_2-\text{CH}_2-$ có $M = 28$) có phân tử khối $84\,000\text{ amu}$. Hệ số polymer hóa $n$ của đoạn mạch này bằng bao nhiêu?",
                ["3000"],
                3000,
                r"$n = \frac{84\,000}{28} = 3\,000$.",
            ),
            _sa(
                r"Trùng hợp $100\text{ kg}$ ethylene với hiệu suất $85\%$ thu được bao nhiêu kilôgam polyethylene (PE)?",
                ["85"],
                85,
                r"Phản ứng trùng hợp bảo toàn khối lượng (không tách sản phẩm phụ) nên $m_{\text{PE}} = 100\cdot 85\% = 85\text{ kg}$.",
                unit="kg",
            ),
        ],
    },

    # =========================================================================
    # CHƯƠNG V: PIN ĐIỆN VÀ ĐIỆN PHÂN
    # =========================================================================
    {
        "id": "chem-12-kntt-4",
        "subject_id": "chemistry",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương V: Pin điện và Điện phân",
        "title": "Thế điện cực chuẩn, Pin điện hóa Galvani & Điện phân",
        "summary": "Cặp oxi hóa – khử, thế điện cực chuẩn E°, quy tắc alpha, nguyên tắc hoạt động pin Galvani, tính E°pin, thứ tự điện phân nóng chảy – dung dịch và định luật Faraday.",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1205,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Hiểu ý nghĩa của **cặp oxi hóa – khử** và **thế điện cực chuẩn ($E^\circ$)**; dự đoán chính xác chiều phản ứng oxi hóa – khử theo quy tắc $\alpha$; giải thích cấu tạo, chiều dòng electron, vai trò cầu muối và tính sức điện động chuẩn $E^\circ_{\text{pin}}$ của **pin Galvani**; làm chủ thứ tự phản ứng điện cực và **Định luật Faraday** trong điện phân nóng chảy và điện phân dung dịch.

![Sơ đồ Pin điện hóa Galvani Zn–Cu và Bình điện phân dung dịch](/diagrams/chemistry/chem-12-kntt-4.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** Trong **pin điện hóa Galvani**, phản ứng oxi hóa – khử *tự xảy ra* chuyển hóa **hóa năng thành điện năng**: kim loại có $E^\circ$ nhỏ hơn (tính khử mạnh hơn) nhường electron tại **Anode ($-$)** chạy qua dây dẫn ngoài sang **Cathode ($+$)** để khử ion có $E^\circ$ lớn hơn. Ngược lại, **điện phân** dùng nguồn điện một chiều bên ngoài ép **điện năng chuyển thành hóa năng** để thực hiện những phản ứng oxi hóa – khử *không tự xảy ra* (như điều chế $\text{Na, Al, Cl}_2$ hay tinh luyện đồng).

#### 2.1. Thế điện cực chuẩn ($E^\circ$) & Pin điện hóa Galvani

- **Quy ước điện cực chuẩn hydrogen:** $E^\circ_{2\text{H}^+/\text{H}_2} = 0{,}00\text{ V}$ (ở $25^\circ\text{C}$, nồng độ ion $1\text{ M}$, áp suất khí $1\text{ bar}$).
- **Ý nghĩa của $E^\circ$:** Giá trị $E^\circ_{\text{M}^{n+}/\text{M}}$ càng **nhỏ** $\Rightarrow$ kim loại $\text{M}$ có tính khử càng mạnh; $E^\circ$ càng **lớn** $\Rightarrow$ cation $\text{M}^{n+}$ có tính oxi hóa càng mạnh.
- **Quy tắc $\alpha$:** Khi viết hai cặp theo chiều tăng $E^\circ$ (trái yếu hơn phải), chất oxi hóa mạnh hơn (cặp $E^\circ$ lớn) phản ứng với chất khử mạnh hơn (cặp $E^\circ$ nhỏ) tạo thành chất oxi hóa yếu hơn và chất khử yếu hơn.

**Sức điện động chuẩn của pin điện hóa Galvani:**
$$E^\circ_{\text{pin}} = E^\circ_{\text{cathode}\; (+)} - E^\circ_{\text{anode}\; (-)} > 0$$

**Phản ứng tổng quát trong pin Galvani $\text{Zn–Cu}$:**
$$\text{Zn}(s) + \text{Cu}^{2+}(aq) \longrightarrow \text{Zn}^{2+}(aq) + \text{Cu}(s)$$

#### 2.2. Nguyên tắc Điện phân & Định luật Faraday

**Định luật Faraday (khối lượng chất thoát ra tại điện cực):**
$$m = \frac{A\cdot I\cdot t}{n\cdot F} \qquad \text{và} \qquad n_e = \frac{I\cdot t}{F} \quad (F = 96\,500\text{ C/mol})$$

**Điện phân dung dịch $\text{NaCl}$ bão hòa có màng ngăn xốp:**
$$2\text{NaCl} + 2\text{H}_2\text{O} \xrightarrow{\text{đpdd, có màng ngăn}} 2\text{NaOH} + \text{H}_2\uparrow + \text{Cl}_2\uparrow$$

**Điện phân dung dịch $\text{CuSO}_4$ với điện cực trơ (graphite / Pt):**
$$2\text{CuSO}_4 + 2\text{H}_2\text{O} \xrightarrow{\text{đpdd}} 2\text{Cu} + \text{O}_2\uparrow + 2\text{H}_2\text{SO}_4$$

| Tiêu chí so sánh | Pin điện hóa Galvani | Bình Điện phân (điện cực trơ) |
| :--- | :--- | :--- |
| Chuyển hóa năng lượng | Hóa năng $\longrightarrow$ Điện năng (tự diễn biến) | Điện năng $\longrightarrow$ Hóa năng (cưỡng bức bởi nguồn ngoài) |
| **Anode** (luôn xảy ra **oxi hóa**) | Cực **âm ($-$)** — kim loại mạnh hơn bị oxi hóa tan dần | Cực **dương ($+$)** — hút anion: $\text{I}^- > \text{Br}^- > \text{Cl}^- > \text{H}_2\text{O}$ (trừ $\text{SO}_4^{2-}, \text{NO}_3^-$) |
| **Cathode** (luôn xảy ra **khử**) | Cực **dương ($+$)** — ion có $E^\circ$ lớn bị khử bám lên cực | Cực **âm ($-$)** — hút cation: $\text{Ag}^+ > \text{Fe}^{3+} > \text{Cu}^{2+} > \text{H}^+ > \text{H}_2\text{O}$ |
| Quá trình điện phân của $\text{H}_2\text{O}$ | Không điện phân nước (chỉ đóng vai trò dung môi) | Cathode: $2\text{H}_2\text{O} + 2e \to \text{H}_2 + 2\text{OH}^-$; Anode: $2\text{H}_2\text{O} \to \text{O}_2 + 4\text{H}^+ + 4e$ |

> **[Công thức trọng tâm]** Quy tắc bất biến trong toàn bộ chương Điện hóa học:
> • **ANODE luôn xảy ra sự OXI HÓA** (nhớ: *Anode – Oxi hóa*, đều bắt đầu bằng nguyên âm); **CATHODE luôn xảy ra sự KHỬ** (*Cathode – Khử*, đều bắt đầu bằng phụ âm!). Chỉ có **dấu cực** là đảo nhau giữa Pin ($-$ là anode, $+$ là cathode) và Bình điện phân ($+$ là anode, $-$ là cathode)!
> • **Cầu muối ($\text{KCl}/\text{KNO}_3$ bão hòa)** trong pin Galvani có hai nhiệm vụ: khép kín mạch điện và dẫn ion di chuyển trung hòa điện tích hai nửa pin (anion về anode, cation về cathode).
> • Các ion kim loại mạnh ($\text{K}^+, \text{Na}^+, \text{Ca}^{2+}, \text{Mg}^{2+}, \text{Al}^{3+}$) và gốc acid có oxygen ($\text{SO}_4^{2-}, \text{NO}_3^-, \text{PO}_4^{3-}$) **KHÔNG** bị điện phân trong dung dịch nước — thay vào đó nước sẽ bị điện phân!

### 3. Phân dạng toán & Quy trình giải chi tiết

1. **Dạng 1: Xác định cực, chiều dòng điện và tính $E^\circ_{\text{pin}}$.**
   - *Bước 1:* So sánh $E^\circ$ của hai cặp oxi hóa – khử: cặp nhỏ hơn là **anode ($-$)**, cặp lớn hơn là **cathode ($+$)**.
   - *Bước 2:* Tính $E^\circ_{\text{pin}} = E^\circ_{\text{lớn}} - E^\circ_{\text{nhỏ}}$ (luôn dương); electron chảy ngoài mạch từ cực âm (anode) sang cực dương (cathode).
2. **Dạng 2: Bài toán điện phân $1$ chất tan dùng Định luật Faraday.**
   - *Bước 1:* Tính ngay số mol electron trao đổi $n_e = \frac{I\cdot t}{96\,500}$ (nhớ đổi $t$ ra **giây**!).
   - *Bước 2:* Viết bán phản ứng ở cathode và anode, bảo toàn electron suy ra $n_{\text{kim loại}}$, $n_{\text{khí}}$, $\Delta m_{\text{dung dịch}} = m_{\text{kết tủa}} + m_{\text{khí}}$.
3. **Dạng 3: Điện phân dung dịch hỗn hợp ($\text{CuSO}_4 + \text{NaCl}$) có giai đoạn chuyển tiếp.**
   - *Bước 1:* Tính $n_e = \frac{It}{F}$ và so sánh với số mol electron tối đa mỗi ion cần ($2n_{\text{Cu}^{2+}}$ ở cathode; $n_{\text{Cl}^-}$ ở anode).
   - *Bước 2:* Phân chia phần electron dư cho quá trình điện phân $\text{H}_2\text{O}$ ở cực tương ứng (sinh $\text{H}_2$ ở cathode hoặc $\text{O}_2$ ở anode).

> **[Ví dụ minh họa]** Cho $E^\circ_{\text{Fe}^{2+}/\text{Fe}} = -0{,}44\text{ V}$ và $E^\circ_{\text{Ag}^+/\text{Ag}} = +0{,}80\text{ V}$. Xác định anode, cathode, phản ứng xảy ra và $E^\circ_{\text{pin}}$ của pin Galvani $\text{Fe–Ag}$.
> • **Xác định cực:** Vì $-0{,}44 < +0{,}80$ nên thanh $\text{Fe}$ là **anode ($-$)** (xảy ra sự oxi hóa $\text{Fe} \to \text{Fe}^{2+} + 2e$) và thanh $\text{Ag}$ là **cathode ($+$)** (xảy ra sự khử $\text{Ag}^+ + e \to \text{Ag}$).
> • **Phản ứng trong pin:** $\text{Fe} + 2\text{Ag}^+ \longrightarrow \text{Fe}^{2+} + 2\text{Ag}$.
> • **Sức điện động chuẩn:** $E^\circ_{\text{pin}} = 0{,}80 - (-0{,}44) = 1{,}24\text{ V}$.

### 4. Mẹo giải nhanh, Bẫy đề thi & Ứng dụng thực tế

> **[Mẹo giải nhanh]**
> • **Mẹo nhớ hệ số cặp $t$ đẹp trong bài toán Faraday:** $96\,500 = 50\cdot 1930 = 100\cdot 965$, nên khi thấy thời gian $t = 965\text{ s}, 1930\text{ s}, 2895\text{ s}, 3860\text{ s}$ thì nhẩm ngay $\frac{t}{96\,500} = 0{,}01;\; 0{,}02;\; 0{,}03;\; 0{,}04$ rồi nhân trực tiếp với $I$ ra $n_e$ trong $2$ giây!
> • **Tinh luyện đồng bằng anode tan:** Khi dùng anode bằng đồng thô điện phân dung dịch $\text{CuSO}_4$, đồng ở anode tan ra ($\text{Cu} \to \text{Cu}^{2+} + 2e$) và bám sang cathode tinh khiết nên nồng độ $\text{CuSO}_4$ trong dung dịch **không đổi**!

> **[Bẫy & Sai lầm thường gặp]**
> • **Bẫy 1 — Nhân hệ số phương trình vào $E^\circ$ khi tính $E^\circ_{\text{pin}}$:** Trong pin $\text{Fe–Ag}$ có hệ số $2\text{Ag}^+$, nhiều bạn nhân đôi $0{,}80\text{ V}$ thành $1{,}60\text{ V}$ — **SAI TUYỆT ĐỐI!** Thế điện cực chuẩn là đại lượng cường độ, **KHÔNG phụ thuộc vào hệ số cân bằng**!
> • **Bẫy 2 — Nhầm dấu cực của Pin Galvani và Bình Điện phân:** Trong pin, Anode là cực âm ($-$); trong điện phân, Anode là cực dương ($+$). Luôn bám quy tắc bất biến: *Anode = Oxi hóa*, *Cathode = Khử*.
> • **Bẫy 3 — Cho rằng điện phân dung dịch $\text{NaCl}$ thu được kim loại $\text{Na}$:** Trong nước, $\text{H}_2\text{O}$ bị khử trước $\text{Na}^+$ nên ở cathode thoát khí $\text{H}_2$ và tạo $\text{NaOH}$; muốn điều chế $\text{Na}$ phải **điện phân nóng chảy** $\text{NaCl}$!
> • **Bẫy 4 — Quên đổi phút/giờ sang giây** khi thay vào $n_e = \frac{I\cdot t}{96\,500}$.

> **[Ứng dụng thực tế]** Pin **Lithium-ion** (mật độ năng lượng cao, sạc lại được hàng nghìn chu kì) cấp nguồn cho điện thoại, laptop và xe điện; **pin nhiên liệu hydrogen** chỉ thải ra nước sạch; kỹ thuật **mạ điện** (mạ $\text{Cr, Ni, Au, Ag}$) giúp chống gỉ và tăng thẩm mỹ; công nghiệp điện phân nóng chảy $\text{Al}_2\text{O}_3$ sản xuất nhôm và điện phân $\text{NaCl}$ sản xuất $\text{NaOH}$, nước Javel và khí $\text{Cl}_2$.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 12)",
                "prompt_markdown": r"Cho pin điện hóa $\text{Zn–Cu}$ với $E^\circ_{\text{Zn}^{2+}/\text{Zn}} = -0{,}76\text{ V}$ và $E^\circ_{\text{Cu}^{2+}/\text{Cu}} = +0{,}34\text{ V}$. a) Tính sức điện động chuẩn $E^\circ_{\text{pin}}$ của pin. b) Nếu trong quá trình pin hoạt động, khối lượng điện cực kẽm giảm đi $6{,}5\text{ g}$ thì khối lượng điện cực đồng tăng thêm bao nhiêu gam ($\text{Zn} = 65,\; \text{Cu} = 64$)?",
                "hint_markdown": r"Dùng $E^\circ_{\text{pin}} = E^\circ_{\text{cathode}} - E^\circ_{\text{anode}}$. Khi $1\text{ mol Zn}$ tan ở anode thì đồng thời có $1\text{ mol Cu}$ sinh ra bám vào cathode.",
                "solution_markdown": r"""- **a) Tính sức điện động chuẩn $E^\circ_{\text{pin}}$:**
  Vì $E^\circ_{\text{Zn}^{2+}/\text{Zn}} < E^\circ_{\text{Cu}^{2+}/\text{Cu}}$, $\text{Zn}$ là anode ($-$) và $\text{Cu}$ là cathode ($+$):
  $$E^\circ_{\text{pin}} = E^\circ_{\text{Cu}^{2+}/\text{Cu}} - E^\circ_{\text{Zn}^{2+}/\text{Zn}} = 0{,}34 - (-0{,}76) = 1{,}10\text{ (V)}.$$
- **b) Độ tăng khối lượng điện cực đồng:**
  Số mol $\text{Zn}$ bị oxi hóa: $n_{\text{Zn}} = \frac{6{,}5}{65} = 0{,}1\text{ mol}$.
  Theo phương trình $\text{Zn} + \text{Cu}^{2+} \longrightarrow \text{Zn}^{2+} + \text{Cu}$, số mol $\text{Cu}$ bám lên cathode là $n_{\text{Cu}} = 0{,}1\text{ mol}$:
  $$m_{\text{Cu tăng}} = 0{,}1\cdot 64 = 6{,}4\text{ (g)}.$$""",
            },
            {
                "source_label": "Vận dụng · Bài 2 (Hóa 12)",
                "prompt_markdown": r"Điện phân dung dịch $\text{CuSO}_4$ dư với điện cực trơ bằng dòng điện một chiều có cường độ $I = 5\text{ A}$ trong thời gian $t = 1\,930\text{ giây}$. Tính khối lượng kim loại $\text{Cu}$ ($\text{Cu} = 64$) bám vào cathode và thể tích khí $\text{O}_2$ thoát ra ở anode tại điều kiện chuẩn ($24{,}79\text{ L/mol}$).",
                "hint_markdown": r"Tính $n_e = \frac{I\cdot t}{96\,500} = 0{,}1\text{ mol}$. Tại cathode: $\text{Cu}^{2+} + 2e \to \text{Cu}$ ($n_{\text{Cu}} = \frac{n_e}{2}$); tại anode: $2\text{H}_2\text{O} \to \text{O}_2 + 4\text{H}^+ + 4e$ ($n_{\text{O}_2} = \frac{n_e}{4}$).",
                "solution_markdown": r"""- Số mol electron trao đổi ở hai điện cực:
  $$n_e = \frac{I\cdot t}{F} = \frac{5\cdot 1\,930}{96\,500} = 0{,}1\text{ (mol)}.$$
- **Tại cathode ($-$):** $\text{Cu}^{2+} + 2e \longrightarrow \text{Cu}$.
  $$n_{\text{Cu}} = \frac{0{,}1}{2} = 0{,}05\text{ mol} \Rightarrow m_{\text{Cu}} = 0{,}05\cdot 64 = 3{,}2\text{ (g)}.$$
- **Tại anode ($+$):** $2\text{H}_2\text{O} \longrightarrow \text{O}_2\uparrow + 4\text{H}^+ + 4e$.
  $$n_{\text{O}_2} = \frac{0{,}1}{4} = 0{,}025\text{ mol} \Rightarrow V_{\text{O}_2} = 0{,}025\cdot 24{,}79 \approx 0{,}62\text{ (L)}.$$""",
            },
            {
                "source_label": "Vận dụng cao · Bài 3 (Hóa 12)",
                "prompt_markdown": r"Điện phân $200\text{ mL}$ dung dịch chứa hỗn hợp $\text{CuSO}_4\; 0{,}5\text{ M}$ và $\text{NaCl}\; 0{,}5\text{ M}$ với điện cực trơ, màng ngăn xốp, cường độ dòng điện $I = 5\text{ A}$ trong $t = 2\,895\text{ giây}$. Tính khối lượng kim loại bám ở cathode và tổng thể tích khí thoát ra ở anode tại điều kiện chuẩn ($24{,}79\text{ L/mol}$, làm tròn đến hàng phần trăm).",
                "hint_markdown": r"Tính $n_e = \frac{5\cdot 2895}{96500} = 0{,}15\text{ mol}$, so sánh với $2n_{\text{Cu}^{2+}} = 0{,}2\text{ mol}$ ở cathode và $n_{\text{Cl}^-} = 0{,}1\text{ mol}$ ở anode (chú ý sau khi hết $\text{Cl}^-$, nước bị điện phân sinh $\text{O}_2$!).",
                "solution_markdown": r"""- Số mol ban đầu: $n_{\text{Cu}^{2+}} = 0{,}1\text{ mol}$; $n_{\text{Cl}^-} = 0{,}1\text{ mol}$; tổng số mol electron trao đổi:
  $$n_e = \frac{5\cdot 2\,895}{96\,500} = 0{,}15\text{ (mol)}.$$
- **Tại cathode ($-$):** Để khử hết $0{,}1\text{ mol }\text{Cu}^{2+}$ cần $0{,}2\text{ mol } e > 0{,}15\text{ mol}$, nên $\text{Cu}^{2+}$ còn dư và chỉ có quá trình $\text{Cu}^{2+} + 2e \longrightarrow \text{Cu}$:
  $$n_{\text{Cu}} = \frac{0{,}15}{2} = 0{,}075\text{ mol} \Rightarrow m_{\text{Cu}} = 0{,}075\cdot 64 = 4{,}8\text{ (g)}.$$
- **Tại anode ($+$):**
  - Giai đoạn $1$: $2\text{Cl}^- \longrightarrow \text{Cl}_2\uparrow + 2e$ tiêu thụ hết $0{,}1\text{ mol }\text{Cl}^-$, nhường $0{,}1\text{ mol } e$ và sinh ra $n_{\text{Cl}_2} = 0{,}05\text{ mol}$.
  - Giai đoạn $2$ (còn $0{,}15 - 0{,}1 = 0{,}05\text{ mol } e$): $2\text{H}_2\text{O} \longrightarrow \text{O}_2\uparrow + 4\text{H}^+ + 4e$, sinh ra $n_{\text{O}_2} = \frac{0{,}05}{4} = 0{,}0125\text{ mol}$.
- Tổng số mol khí ở anode là $0{,}05 + 0{,}0125 = 0{,}0625\text{ mol} \Rightarrow V_{\text{khí}} = 0{,}0625\cdot 24{,}79 \approx 1{,}55\text{ (L)}$.""",
            },
        ],
        "quiz": [
            _mc(
                r"Trong pin điện hóa Galvani $\text{Zn–Cu}$, tại điện cực âm (anode) xảy ra quá trình nào sau đây?",
                [
                    r"Sự oxi hóa $\text{Zn} \to \text{Zn}^{2+} + 2e$",
                    r"Sự khử $\text{Zn}^{2+} + 2e \to \text{Zn}$",
                    r"Sự oxi hóa $\text{Cu} \to \text{Cu}^{2+} + 2e$",
                    r"Sự khử $\text{Cu}^{2+} + 2e \to \text{Cu}$",
                ],
                0,
                r"Tại anode ($-$) của pin Galvani, kim loại mạnh hơn ($\text{Zn}$) bị oxi hóa thành $\text{Zn}^{2+}$ và nhường electron.",
            ),
            _mc(
                r"Khi điện phân dung dịch $\text{NaCl}$ bão hòa với điện cực trơ có màng ngăn xốp, sản phẩm thu được ở cathode ($-$) là:",
                [r"Kim loại $\text{Na}$ và khí $\text{Cl}_2$", r"Khí $\text{H}_2$ và dung dịch $\text{NaOH}$", r"Chỉ có khí $\text{Cl}_2$", r"Khí $\text{O}_2$ và dung dịch $\text{HCl}$"],
                1,
                r"Ion $\text{Na}^+$ không bị khử trong nước; $\text{H}_2\text{O}$ bị khử ở cathode: $2\text{H}_2\text{O} + 2e \to \text{H}_2\uparrow + 2\text{OH}^-$.",
            ),
            _mc(
                r"Cho $E^\circ_{\text{Mg}^{2+}/\text{Mg}} = -2{,}36\text{ V}$, $E^\circ_{\text{Fe}^{2+}/\text{Fe}} = -0{,}44\text{ V}$, $E^\circ_{\text{Cu}^{2+}/\text{Cu}} = +0{,}34\text{ V}$, $E^\circ_{\text{Ag}^+/\text{Ag}} = +0{,}80\text{ V}$. Ion kim loại nào có tính oxi hóa mạnh nhất?",
                [r"$\text{Mg}^{2+}$", r"$\text{Fe}^{2+}$", r"$\text{Cu}^{2+}$", r"$\text{Ag}^+$"],
                3,
                r"Cặp oxi hóa – khử có $E^\circ$ càng lớn thì dạng oxi hóa có tính oxi hóa càng mạnh; $E^\circ_{\text{Ag}^+/\text{Ag}} = +0{,}80\text{ V}$ lớn nhất.",
            ),
            _mc(
                r"Khi điện phân dung dịch $\text{CuSO}_4$ với điện cực trơ, sau một thời gian giá trị $\text{pH}$ của dung dịch sẽ thay đổi như thế nào?",
                [r"Tăng lên", r"Giảm xuống", r"Không đổi", r"Tăng rồi giảm"],
                1,
                r"Phương trình điện phân tạo ra $\text{H}_2\text{SO}_4$ ($2\text{H}_2\text{O} \to \text{O}_2 + 4\text{H}^+ + 4e$ ở anode) nên $[\text{H}^+]$ tăng và $\text{pH}$ giảm.",
            ),
            _tf(
                r"Xét pin Galvani $\text{Zn–Cu}$ với $E^\circ_{\text{Zn}^{2+}/\text{Zn}} = -0{,}76\text{ V}$ và $E^\circ_{\text{Cu}^{2+}/\text{Cu}} = +0{,}34\text{ V}$:",
                [
                    r"Sức điện động chuẩn của pin bằng $1{,}10\text{ V}$.",
                    r"Ở mạch ngoài, dòng electron dịch chuyển từ điện cực $\text{Zn}$ sang điện cực $\text{Cu}$.",
                    r"Trong quá trình pin hoạt động, khối lượng thanh đồng giảm dần còn khối lượng thanh kẽm tăng dần.",
                    r"Cầu muối giúp khép kín mạch điện và trung hòa điện tích ở hai dung dịch điện li.",
                ],
                [True, True, False, True],
                r"a) Đúng | b) Đúng | c) Sai ($\text{Zn}$ tan ra nên giảm khối lượng, $\text{Cu}$ bám thêm nên tăng khối lượng) | d) Đúng.",
            ),
            _sa(
                r"Cho $E^\circ_{\text{Fe}^{2+}/\text{Fe}} = -0{,}44\text{ V}$ và $E^\circ_{\text{Ag}^+/\text{Ag}} = +0{,}80\text{ V}$. Tính sức điện động chuẩn (đơn vị V) của pin điện hóa $\text{Fe–Ag}$.",
                ["1.24", "1,24"],
                1.24,
                r"$E^\circ_{\text{pin}} = E^\circ_{\text{Ag}^+/\text{Ag}} - E^\circ_{\text{Fe}^{2+}/\text{Fe}} = 0{,}80 - (-0{,}44) = 1{,}24\text{ V}$.",
                unit="V",
            ),
            _sa(
                r"Điện phân dung dịch $\text{CuSO}_4$ dư với dòng điện $I = 5\text{ A}$ trong $1\,930\text{ giây}$. Tính khối lượng đồng ($\text{Cu} = 64$) bám vào cathode (đơn vị gam).",
                ["3.2", "3,2"],
                3.2,
                r"$m = \frac{64\cdot 5\cdot 1\,930}{2\cdot 96\,500} = 3{,}2\text{ g}$.",
                unit="g",
            ),
        ],
    },

    # =========================================================================
    # CHƯƠNG VI: ĐẠI CƯƠNG VỀ KIM LOẠI
    # =========================================================================
    {
        "id": "chem-12-cd-4",
        "subject_id": "chemistry",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương VI: Đại cương về kim loại",
        "title": "Đại cương Kim loại, Hợp kim & Ăn mòn kim loại",
        "summary": "Liên kết kim loại, tính chất vật lí – hóa học chung, 3 phương pháp tách kim loại, tái chế kim loại, hợp kim (gang, thép, inox, đuyra) và cơ chế ăn mòn điện hóa – bảo vệ kim loại.",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1206,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Giải thích bản chất **liên kết kim loại** và $4$ tính chất vật lí chung của kim loại; nắm vững tính chất hóa học chung, **3 phương pháp tách kim loại** (điện phân nóng chảy, nhiệt luyện, thủy luyện), đặc điểm các **hợp kim** quan trọng; phân biệt rõ **ăn mòn hóa học** với **ăn mòn điện hóa** và đề xuất chính xác các biện pháp chống ăn mòn trong thực tiễn.

![Sơ đồ dãy điện hóa kim loại, cơ chế ăn mòn điện hóa Fe–C và bảo vệ cathode](/diagrams/chemistry/chem-12-cd-4.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** **Liên kết kim loại** hình thành do lực hút tĩnh điện giữa các cation kim loại nằm tại nút mạng tinh thể với "biển" **electron hóa trị chuyển động tự do** bao quanh. Chính các electron tự do linh động này mang điện tích, truyền nhiệt, phản xạ ánh sáng và cho phép các lớp mạng trượt lên nhau mà không gãy vỡ — tạo nên $4$ tính chất vật lí chung của mọi kim loại: **tính dẻo, tính dẫn điện, tính dẫn nhiệt và ánh kim**.

#### 2.1. Kỉ lục vật lí & Tính chất hóa học chung của Kim loại

- **Các kỉ lục vật lí cần nhớ:** Dẫn điện/nhiệt tốt nhất: $\text{Ag} > \text{Cu} > \text{Au} > \text{Al} > \text{Fe}$; dẻo nhất: $\text{Au}$; nóng chảy cao nhất: $\text{W}$ ($3410^\circ\text{C}$); nóng chảy thấp nhất (lỏng ở $t^\circ$ thường): $\text{Hg}$ ($-39^\circ\text{C}$); nhẹ nhất: $\text{Li}$; nặng nhất: $\text{Os}$; cứng nhất: $\text{Cr}$; mềm nhất: $\text{Cs}$.
- **Tính chất hóa học chung là tính khử** ($\text{M} \longrightarrow \text{M}^{n+} + ne$): tác dụng với phi kim ($\text{O}_2, \text{Cl}_2, \text{S}$), nước (kim loại nhóm IA và $\text{Ca, Sr, Ba}$), dung dịch acid ($\text{HCl}, \text{H}_2\text{SO}_4$ loãng chỉ hòa tan kim loại đứng trước $\text{H}$; $\text{HNO}_3$ và $\text{H}_2\text{SO}_4$ đặc nóng oxi hóa hầu hết kim loại trừ $\text{Au, Pt}$ — riêng **$\text{Al, Fe, Cr}$ bị thụ động trong $\text{HNO}_3$ đặc nguội và $\text{H}_2\text{SO}_4$ đặc nguội**!) và dung dịch muối.

#### 2.2. Ba phương pháp tách kim loại & Hợp kim thông dụng

**Nguyên tắc chung của quá trình tách (điều chế) kim loại từ quặng:**
$$\text{M}^{n+} + ne \longrightarrow \text{M}$$

**Nhiệt luyện tách sắt từ quặng hematite ($\text{Fe}_2\text{O}_3$):**
$$\text{Fe}_2\text{O}_3 + 3\text{CO} \xrightarrow{t^\circ} 2\text{Fe} + 3\text{CO}_2$$

**Điện phân nóng chảy $\text{Al}_2\text{O}_3$ có mặt cryolite:**
$$2\text{Al}_2\text{O}_3 \xrightarrow{\text{đpnc,\; cryolite}} 4\text{Al} + 3\text{O}_2\uparrow$$

| Phương pháp tách kim loại | Phạm vi kim loại áp dụng | Bản chất & Ví dụ tiêu biểu |
| :--- | :--- | :--- |
| **Điện phân nóng chảy** | Kim loại hoạt động mạnh ($\text{K, Na, Ca, Mg, Al}$) | Khử cation trong muối halide hoặc oxide nóng chảy ($\text{NaCl}, \text{MgCl}_2, \text{Al}_2\text{O}_3$) |
| **Nhiệt luyện** | Kim loại hoạt động trung bình và yếu (sau $\text{Al}$: $\text{Zn, Fe, Sn, Pb, Cu}$) | Dùng chất khử mạnh ($\text{C, CO, H}_2, \text{Al}$) khử oxide kim loại ở nhiệt độ cao |
| **Thủy luyện** | Kim loại hoạt động yếu ($\text{Cu, Ag, Au, Hg}$) | Hòa tan quặng vào dung dịch thích hợp rồi dùng kim loại mạnh hơn đẩy ra ($\text{Fe} + \text{CuSO}_4 \to \text{FeSO}_4 + \text{Cu}$) |

- **Hợp kim quan trọng:** **Gang** ($\text{Fe–C}$, chứa $2\text{–}5\%\text{ C}$, cứng nhưng giòn); **Thép** ($\text{Fe–C}$, chứa $< 2\%\text{ C}$, dẻo và chịu lực tốt); **Thép không gỉ (Inox)** ($\text{Fe–Cr–Ni}$ chống gỉ vượt trội); **Duralumin (Đuyra)** ($\text{Al–Cu–Mg–Mn}$, nhẹ và bền dùng chế tạo vỏ máy bay).

#### 2.3. Ăn mòn kim loại & Phương pháp bảo vệ

**Quá trình điện cực khi thép ($\text{Fe–C}$) gỉ trong không khí ẩm:**
$$\text{Anode (Fe): } \text{Fe} \longrightarrow \text{Fe}^{2+} + 2e,\qquad \text{Cathode (C): } \text{O}_2 + 2\text{H}_2\text{O} + 4e \longrightarrow 4\text{OH}^-$$

| Loại ăn mòn | Bản chất & Điều kiện phát sinh | Đặc điểm nhận diện |
| :--- | :--- | :--- |
| **Ăn mòn hóa học** | Phản ứng oxi hóa – khử trực tiếp giữa kim loại với khí khô ($\text{O}_2, \text{Cl}_2$) hoặc hơi nước ở nhiệt độ cao | **Không** phát sinh dòng điện; thường xảy ra ở chi tiết lò đốt, động cơ nóng |
| **Ăn mòn điện hóa** | Cần đủ **$3$ điều kiện**: (1) $2$ điện cực khác bản chất ($\text{KL–KL}$ hoặc $\text{KL–C}$); (2) Tiếp xúc nhau trực tiếp hoặc qua dây dẫn; (3) Cùng tiếp xúc với dung dịch chất điện li | **Phát sinh dòng điện**; kim loại mạnh hơn đóng vai trò **Anode ($-$)** bị ăn mòn nhanh chóng! |

> **[Công thức trọng tâm]** Bảo vệ kim loại chống ăn mòn & Giải nhanh bài toán tăng giảm khối lượng:
> • **Phương pháp bảo vệ bề mặt:** Sơn, mạ ($\text{Cr, Ni, Sn, Zn}$), bôi dầu mỡ để cách li kim loại khỏi môi trường điện li và $\text{O}_2$.
> • **Phương pháp điện hóa (bảo vệ cathode / hi sinh):** Nối vật cần bảo vệ (vỏ tàu thép $\text{Fe}$, đường ống ngầm) với kim loại **mạnh hơn** như **$\text{Zn}$ hoặc $\text{Mg}$** $\Rightarrow$ $\text{Zn/Mg}$ trở thành Anode bị ăn mòn thay cho $\text{Fe}$!
> • **Tăng giảm khối lượng khi kim loại $\text{M}$ đẩy muối:** $\Delta m_{\text{thanh KL}} = m_{\text{KL bám vào}} - m_{\text{KL tan ra}}$ (cùng hóa trị $2$: $\Delta m = n_{\text{pư}}\cdot(M_{\text{bám}} - M_{\text{tan}})$).

### 3. Phân dạng toán & Quy trình giải chi tiết

1. **Dạng 1: Nhận diện ăn mòn điện hóa và xác định kim loại bị ăn mòn.**
   - *Bước 1:* Kiểm tra xem có đủ $3$ điều kiện ăn mòn điện hóa không (đặc biệt lưu ý trường hợp cho kim loại mạnh vào dung dịch chứa muối của kim loại yếu hơn sẽ sinh ra kim loại yếu bám lên bề mặt $\Rightarrow$ tự hình thành pin điện hóa!).
   - *Bước 2:* Xác định kim loại hoạt động **mạnh hơn** $\Rightarrow$ đó là Anode bị ăn mòn trước.
2. **Dạng 2: Bài toán bảo toàn electron kim loại tác dụng acid ($\text{HCl}, \text{H}_2\text{SO}_4, \text{HNO}_3$).**
   - *Bước 1:* Thiết lập $n_{e\text{ nhường}} = \sum n\cdot n_{\text{KL}} = n_{e\text{ nhận}}$ ($2n_{\text{H}_2}$, $1n_{\text{NO}_2}$, $3n_{\text{NO}}$, $8n_{\text{N}_2\text{O}}$, $10n_{\text{N}_2}$, $2n_{\text{SO}_2}$).
   - *Bước 2:* Tính nhanh khối lượng muối: $m_{\text{muối Cl}} = m_{\text{KL}} + 71\cdot n_{\text{H}_2}$; $m_{\text{muối SO}_4} = m_{\text{KL}} + 96\cdot n_{\text{H}_2}$; $m_{\text{muối NO}_3} = m_{\text{KL}} + 62\cdot n_{e\text{ nhận}}$ (nếu không có $\text{NH}_4\text{NO}_3$).
3. **Dạng 3: Bài toán nhiệt luyện khử oxide và thủy luyện (tăng giảm khối lượng).**
   - *Bước 1:* Trong phản ứng nhiệt luyện bằng $\text{CO}$ hoặc $\text{H}_2$: $n_{\text{O (trong oxide bị khử)}} = n_{\text{CO pư}} = n_{\text{CO}_2} = n_{\text{H}_2\text{O}}$ và $m_{\text{chất rắn giảm}} = m_{\text{O mất đi}} = 16\cdot n_{\text{CO}_2}$!
   - *Bước 2:* Trong thủy luyện, xét thứ tự phản ứng (ion có tính oxi hóa mạnh phản ứng trước) rồi dùng $\Delta m$.

> **[Ví dụ minh họa]** Cho luồng khí $\text{CO}$ dư đi qua ống sứ nung nóng đựng $24\text{ g}$ hỗn hợp gồm $\text{Fe}_2\text{O}_3$ và $\text{CuO}$. Sau phản ứng hoàn toàn, thu được $17{,}6\text{ g}$ hỗn hợp kim loại và khí $\text{CO}_2$. Hấp thụ hết khí $\text{CO}_2$ vào nước vôi trong dư thu được bao nhiêu gam kết tủa $\text{CaCO}_3$?
> • **Bước 1:** Khối lượng chất rắn giảm chính là khối lượng oxygen bị $\text{CO}$ lấy đi: $m_{\text{O}} = 24 - 17{,}6 = 6{,}4\text{ g} \Rightarrow n_{\text{O}} = \frac{6{,}4}{16} = 0{,}4\text{ mol}$.
> • **Bước 2:** $n_{\text{CO}_2} = n_{\text{O}} = 0{,}4\text{ mol} \Rightarrow m_{\text{CaCO}_3} = 0{,}4\cdot 100 = 40\text{ g}$.

### 4. Mẹo giải nhanh, Bẫy đề thi & Ứng dụng thực tế

> **[Mẹo giải nhanh]**
> • **Nhớ nhanh công thức "tôn tráng kẽm vs sắt tây tráng thiếc":** Khi lớp mạ bị xước sâu tới lõi thép ($\text{Fe}$) trong không khí ẩm:
>   - **Tôn tráng kẽm ($\text{Zn–Fe}$):** $\text{Zn}$ mạnh hơn $\text{Fe}$ $\Rightarrow$ $\text{Zn}$ bị ăn mòn trước, lõi $\text{Fe}$ vẫn được bảo vệ!
>   - **Sắt tây tráng thiếc ($\text{Sn–Fe}$):** $\text{Fe}$ mạnh hơn $\text{Sn}$ $\Rightarrow$ lõi $\text{Fe}$ bị ăn mòn rất nhanh!
> • **Loại nhanh phản ứng nhiệt luyện:** $\text{CO}$ và $\text{H}_2$ **KHÔNG** khử được oxide của kim loại mạnh từ $\text{Al}$ trở về trước ($\text{K}_2\text{O}, \text{Na}_2\text{O}, \text{CaO}, \text{MgO}, \text{Al}_2\text{O}_3$ giữ nguyên không phản ứng!).

> **[Bẫy & Sai lầm thường gặp]**
> • **Bẫy 1 — Cho rằng $\text{Al}_2\text{O}_3$ hay $\text{MgO}$ bị $\text{CO}$ khử ở nhiệt độ cao:** Nhiệt luyện chỉ khử được oxide của kim loại **sau $\text{Al}$**; $\text{Al}$ và $\text{Mg}$ bắt buộc tách bằng **điện phân nóng chảy**!
> • **Bẫy 2 — Nhầm sắt tác dụng với $\text{HCl}$ tạo muối $\text{Fe}^{3+}$:** Với $\text{HCl}$ và $\text{H}_2\text{SO}_4$ loãng, $\text{Fe}$ chỉ lên $\text{Fe}^{2+}$ ($\text{FeCl}_2, \text{FeSO}_4$); chỉ với $\text{Cl}_2$, $\text{HNO}_3$ dư hoặc $\text{H}_2\text{SO}_4$ đặc nóng dư mới lên $\text{Fe}^{3+}$!
> • **Bẫy 3 — Cho rằng $\text{Na}$ đẩy được $\text{Cu}$ ra khỏi dung dịch $\text{CuSO}_4$:** Sai! $\text{Na}$ phản ứng mãnh liệt với $\text{H}_2\text{O}$ trước tạo $\text{NaOH} + \text{H}_2\uparrow$, sau đó $\text{NaOH}$ tạo kết tủa xanh $\text{Cu(OH)}_2\downarrow$ chứ không thu được $\text{Cu}$!
> • **Bẫy 4 — Quên điều kiện có mặt dung dịch chất điện li trong ăn mòn điện hóa:** Thanh thép đặt trong khí $\text{O}_2$ khô ở nhiệt độ cao chỉ bị **ăn mòn hóa học**.

> **[Ứng dụng thực tế]** Tái chế nhôm phế liệu tiết kiệm tới **$95\%$ điện năng** so với sản xuất nhôm mới từ quặng bauxite (điện phân nóng chảy $\text{Al}_2\text{O}_3$); gắn khối anode kẽm hy sinh bảo vệ vỏ tàu biển và chân đế giàn khoan dầu khí khỏi nước biển mặn; sử dụng hợp kim nhẹ duralumin và titan giúp ngành hàng không vũ trụ đạt độ bền cực cao với khối lượng tối thiểu.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 12)",
                "prompt_markdown": r"Để bảo vệ vỏ tàu biển làm bằng thép (hợp kim $\text{Fe–C}$) khỏi bị gỉ trong nước biển, người ta thường gắn các khối kim loại kẽm ($\text{Zn}$) vào phần vỏ tàu chìm dưới nước. Giải thích cơ chế bảo vệ và viết các quá trình xảy ra tại hai điện cực.",
                "hint_markdown": r"So sánh thế điện cực chuẩn giữa $\text{Zn}$ ($-0{,}76\text{ V}$) và $\text{Fe}$ ($-0{,}44\text{ V}$). Kim loại mạnh hơn đóng vai trò Anode bị oxi hóa hi sinh.",
                "solution_markdown": r"""- Khi gắn các khối $\text{Zn}$ lên vỏ tàu thép và ngâm trong nước biển (chất điện li chứa $\text{NaCl}$ và $\text{O}_2$ hòa tan), hệ tạo thành pin điện hóa $\text{Zn–Fe}$.
- Vì $\text{Zn}$ hoạt động hóa học mạnh hơn $\text{Fe}$ ($E^\circ_{\text{Zn}^{2+}/\text{Zn}} = -0{,}76\text{ V} < E^\circ_{\text{Fe}^{2+}/\text{Fe}} = -0{,}44\text{ V}$):
  - **Tại Anode ($-$, khối $\text{Zn}$):** Kẽm bị oxi hóa (ăn mòn hi sinh): $\text{Zn} \longrightarrow \text{Zn}^{2+} + 2e$.
  - **Tại Cathode ($+$, vỏ tàu thép):** Electron từ $\text{Zn}$ chạy sang vỏ tàu để khử $\text{O}_2$ hòa tan: $\text{O}_2 + 2\text{H}_2\text{O} + 4e \longrightarrow 4\text{OH}^-$.
- Nhờ vậy vỏ tàu bằng thép ($\text{Fe}$) được bảo vệ không bị oxi hóa; định kì chỉ cần thay thế các khối kẽm đã hao mòn (phương pháp bảo vệ điện hóa / cathode).""",
            },
            {
                "source_label": "Vận dụng · Bài 2 (Hóa 12)",
                "prompt_markdown": r"Khử hoàn toàn $16\text{ g}$ $\text{Fe}_2\text{O}_3$ ($M = 160$) bằng khí $\text{CO}$ dư ở nhiệt độ cao. Dẫn toàn bộ khí thoát ra vào dung dịch nước vôi trong $\text{Ca(OH)}_2$ dư. Tính khối lượng kim loại $\text{Fe}$ ($\text{Fe} = 56$) và khối lượng kết tủa $\text{CaCO}_3$ ($M = 100$) thu được.",
                "hint_markdown": r"Viết phương trình $\text{Fe}_2\text{O}_3 + 3\text{CO} \xrightarrow{t^\circ} 2\text{Fe} + 3\text{CO}_2$. Chú ý $n_{\text{Fe}} = 2n_{\text{Fe}_2\text{O}_3}$ và $n_{\text{CaCO}_3} = n_{\text{CO}_2} = 3n_{\text{Fe}_2\text{O}_3}$.",
                "solution_markdown": r"""- Số mol $\text{Fe}_2\text{O}_3$: $n_{\text{Fe}_2\text{O}_3} = \frac{16}{160} = 0{,}1\text{ mol}$.
- Phương trình phản ứng nhiệt luyện:
  $$\text{Fe}_2\text{O}_3 + 3\text{CO} \xrightarrow{t^\circ} 2\text{Fe} + 3\text{CO}_2\uparrow$$
- Số mol và khối lượng sắt thu được:
  $$n_{\text{Fe}} = 2\cdot 0{,}1 = 0{,}2\text{ mol} \Rightarrow m_{\text{Fe}} = 0{,}2\cdot 56 = 11{,}2\text{ (g)}.$$
- Hấp thụ $\text{CO}_2$ vào $\text{Ca(OH)}_2$ dư ($\text{CO}_2 + \text{Ca(OH)}_2 \to \text{CaCO}_3\downarrow + \text{H}_2\text{O}$):
  $$n_{\text{CaCO}_3} = n_{\text{CO}_2} = 3\cdot 0{,}1 = 0{,}3\text{ mol} \Rightarrow m_{\text{CaCO}_3} = 0{,}3\cdot 100 = 30\text{ (g)}.$$""",
            },
            {
                "source_label": "Vận dụng cao · Bài 3 (Hóa 12)",
                "prompt_markdown": r"Ngâm một thanh sắt ($\text{Fe} = 56$) nặng $20{,}0\text{ g}$ vào $200\text{ mL}$ dung dịch $\text{CuSO}_4\; 0{,}5\text{ M}$ cho đến khi phản ứng xảy ra hoàn toàn (giả sử toàn bộ kim loại đồng sinh ra đều bám chắc lên thanh sắt). a) Tính khối lượng thanh sắt sau phản ứng. b) Giải thích vì sao khi nhỏ thêm vài giọt dung dịch $\text{CuSO}_4$ vào ống nghiệm đang có phản ứng giữa hạt kẽm ($\text{Zn}$) và dung dịch $\text{H}_2\text{SO}_4$ loãng thì bọt khí $\text{H}_2$ thoát ra nhanh hơn hẳn.",
                "hint_markdown": r"Câu a) tính $n_{\text{CuSO}_4} = 0{,}1\text{ mol}$ và dùng tăng giảm khối lượng $\Delta m = n_{\text{pư}}\cdot(64 - 56)$. Câu b) xét sự hình thành cặp pin điện hóa $\text{Zn–Cu}$ gây ăn mòn điện hóa.",
                "solution_markdown": r"""- **a) Tính khối lượng thanh sắt sau phản ứng:**
  Số mol $\text{CuSO}_4$: $n_{\text{CuSO}_4} = 0{,}2\cdot 0{,}5 = 0{,}1\text{ mol}$. Số mol $\text{Fe}$ ban đầu $\frac{20}{56} \approx 0{,}357\text{ mol}$ (dư).
  Phương trình phản ứng: $\text{Fe} + \text{CuSO}_4 \longrightarrow \text{FeSO}_4 + \text{Cu}\downarrow$.
  Cứ $1\text{ mol Fe}$ ($56\text{ g}$) tan ra thì có $1\text{ mol Cu}$ ($64\text{ g}$) bám lên thanh sắt nên khối lượng thanh sắt tăng thêm:
  $$\Delta m = 0{,}1\cdot(64 - 56) = +0{,}8\text{ (g)} \Rightarrow m_{\text{sau}} = 20{,}0 + 0{,}8 = 20{,}8\text{ (g)}.$$
- **b) Giải thích hiện tượng nhỏ $\text{CuSO}_4$ vào $\text{Zn} + \text{H}_2\text{SO}_4$ loãng:**
  Ban đầu $\text{Zn}$ khử $\text{Cu}^{2+}$ tạo kim loại $\text{Cu}$ bám ngay lên bề mặt hạt $\text{Zn}$, hình thành vô số **pin điện hóa $\text{Zn–Cu}$** trong dung dịch chất điện li $\text{H}_2\text{SO}_4$. Lúc này xảy ra **ăn mòn điện hóa**: $\text{Zn}$ (anode) bị oxi hóa rất nhanh còn $\text{H}^+$ được khử thành $\text{H}_2$ ngay trên bề mặt $\text{Cu}$ (cathode), làm tốc độ thoát khí $\text{H}_2$ tăng vọt.""",
            },
        ],
        "quiz": [
            _mc(
                r"Kim loại nào sau đây có tính dẫn điện tốt nhất ở điều kiện thường?",
                [r"$\text{Cu}$", r"$\text{Ag}$", r"$\text{Au}$", r"$\text{Al}$"],
                1,
                r"Thứ tự độ dẫn điện giảm dần: $\text{Ag} > \text{Cu} > \text{Au} > \text{Al} > \text{Fe}$.",
            ),
            _mc(
                r"Trong công nghiệp, kim loại nhôm ($\text{Al}$) được điều chế bằng phương pháp nào sau đây?",
                [
                    r"Nhiệt luyện khử $\text{Al}_2\text{O}_3$ bằng $\text{CO}$",
                    r"Thủy luyện dung dịch $\text{AlCl}_3$ bằng $\text{Mg}$",
                    r"Điện phân nóng chảy $\text{Al}_2\text{O}_3$ (có mặt cryolite)",
                    r"Điện phân dung dịch $\text{Al}_2(\text{SO}_4)_3$",
                ],
                2,
                r"Nhôm là kim loại hoạt động mạnh nên bắt buộc tách bằng phương pháp điện phân nóng chảy $\text{Al}_2\text{O}_3$ có cryolite hạ nhiệt độ nóng chảy.",
            ),
            _mc(
                r"Gắn một lá đồng ($\text{Cu}$) tiếp xúc với một thanh sắt ($\text{Fe}$) rồi để ngoài không khí ẩm. Phát biểu nào sau đây đúng?",
                [
                    r"Chỉ có đồng bị ăn mòn điện hóa",
                    r"Sắt là cực âm (anode) và bị ăn mòn điện hóa",
                    r"Chỉ xảy ra ăn mòn hóa học",
                    r"Đồng là cực âm (anode) và bảo vệ sắt",
                ],
                1,
                r"Vì $\text{Fe}$ hoạt động mạnh hơn $\text{Cu}$, trong pin điện hóa $\text{Fe–Cu}$, sắt đóng vai trò anode ($-$) bị oxi hóa (ăn mòn).",
            ),
            _mc(
                r"Bộ ba kim loại nào sau đây bị **thụ động hóa** trong dung dịch $\text{HNO}_3$ đặc, nguội và $\text{H}_2\text{SO}_4$ đặc, nguội?",
                [r"$\text{Cu, Ag, Au}$", r"$\text{Al, Fe, Cr}$", r"$\text{Mg, Zn, Pb}$", r"$\text{Na, K, Ca}$"],
                1,
                r"Ba kim loại $\text{Al, Fe, Cr}$ tạo màng oxide mỏng bền bảo vệ bề mặt nên bị thụ động trong $\text{HNO}_3$ và $\text{H}_2\text{SO}_4$ đặc, nguội.",
            ),
            _tf(
                r"Xét tính đúng/sai của các phát biểu sau về kim loại, hợp kim và ăn mòn kim loại:",
                [
                    r"Các tính chất vật lí chung của kim loại (dẻo, dẫn điện, dẫn nhiệt, ánh kim) đều do các electron tự do gây ra.",
                    r"Gang là hợp kim của sắt với carbon có hàm lượng carbon cao hơn thép (từ $2\%$ đến $5\%$).",
                    r"Có thể dùng khí $\text{CO}$ ở nhiệt độ cao để khử $\text{MgO}$ thành kim loại $\text{Mg}$.",
                    r"Gắn tấm kẽm vào vỏ tàu biển bằng thép là ứng dụng phương pháp bảo vệ điện hóa (bảo vệ cathode).",
                ],
                [True, True, False, True],
                r"a) Đúng | b) Đúng | c) Sai ($\text{CO}$ chỉ khử được oxide của kim loại đứng sau $\text{Al}$) | d) Đúng.",
            ),
            _sa(
                r"Khử hoàn toàn $16\text{ g}$ $\text{Fe}_2\text{O}_3$ ($M = 160$) bằng khí $\text{CO}$ dư ở nhiệt độ cao thu được bao nhiêu gam kim loại sắt ($\text{Fe} = 56$)?",
                ["11.2", "11,2"],
                11.2,
                r"$n_{\text{Fe}_2\text{O}_3} = 0{,}1\text{ mol} \Rightarrow n_{\text{Fe}} = 0{,}2\text{ mol} \Rightarrow m_{\text{Fe}} = 11{,}2\text{ g}$.",
                unit="g",
            ),
            _sa(
                r"Nhúng một thanh sắt ($20\text{ g}$) vào $200\text{ mL}$ dung dịch $\text{CuSO}_4\; 0{,}5\text{ M}$ đến phản ứng hoàn toàn (toàn bộ $\text{Cu}$ bám lên thanh sắt). Khối lượng thanh kim loại tăng thêm bao nhiêu gam?",
                ["0.8", "0,8"],
                0.8,
                r"$n_{\text{CuSO}_4} = 0{,}1\text{ mol} \Rightarrow \Delta m = 0{,}1\cdot(64 - 56) = 0{,}8\text{ g}$.",
                unit="g",
            ),
        ],
    },

    # =========================================================================
    # CHƯƠNG VII: NGUYÊN TỐ NHÓM IA VÀ NHÓM IIA
    # =========================================================================
    {
        "id": "chem-12-ia-iia",
        "subject_id": "chemistry",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương VII: Nguyên tố nhóm IA và nhóm IIA",
        "title": "Nguyên tố nhóm IA (Kim loại kiềm) & nhóm IIA (Kim loại kiềm thổ, Nước cứng)",
        "summary": "Xu hướng biến đổi đơn chất và hợp chất nhóm IA – IIA, màu ngọn lửa nhận biết, quy trình Solvay sản xuất Na₂CO₃/NaHCO₃, độ tan – độ bền nhiệt và phân loại, làm mềm nước cứng.",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1207,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Hệ thống hóa quy luật biến đổi cấu tạo, tính chất vật lí – hóa học và **màu ngọn lửa** của các **kim loại kiềm (nhóm IA)** và **kim loại kiềm thổ (nhóm IIA)**; nắm vững **quy trình Solvay** sản xuất $\text{NaHCO}_3, \text{Na}_2\text{CO}_3$, độ tan – độ bền nhiệt của muối nhóm IIA, và làm chủ cách phân loại – phương pháp **làm mềm nước cứng**.

![Sơ đồ quy luật nhóm IA–IIA, quy trình Solvay và làm mềm nước cứng](/diagrams/chemistry/chem-12-ia-iia.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** Các nguyên tố **nhóm IA** ($\text{Li, Na, K, Rb, Cs}$; cấu hình $ns^1$) và **nhóm IIA** ($\text{Be, Mg, Ca, Sr, Ba}$; cấu hình $ns^2$) có bán kính nguyên tử lớn, năng lượng ion hóa rất thấp nên dễ nhường $1$ hoặc $2$ electron lớp ngoài cùng để đạt cấu hình bền khí hiếm. Do đó chúng là **những kim loại có tính khử mạnh nhất** (tăng dần từ trên xuống dưới trong mỗi nhóm) và trong tự nhiên chỉ tồn tại ở dạng hợp chất.

#### 2.1. So sánh Nhóm IA và Nhóm IIA & Quy luật Hợp chất

| Tiêu chí | Nhóm IA ($\text{Li} \to \text{Cs}$) | Nhóm IIA ($\text{Be} \to \text{Ba}$) |
| :--- | :--- | :--- |
| Cấu hình ngoài & Số oxi hóa | $ns^1$; chỉ có số oxi hóa **$+1$** trong hợp chất | $ns^2$; chỉ có số oxi hóa **$+2$** trong hợp chất |
| Tính chất vật lí & Bảo quản | Mềm, nhẹ, $t^\circ_{\text{nc}}$ thấp giảm đều từ $\text{Li} \to \text{Cs}$; bảo quản trong **dầu hỏa** | Cứng và nặng hơn IA; $t^\circ_{\text{nc}}$ biến đổi **không theo quy luật** (do khác kiểu mạng tinh thể) |
| Phản ứng với $\text{H}_2\text{O}$ | Tất cả phản ứng **mãnh liệt** ở $t^\circ$ thường tạo $\text{MOH} + \text{H}_2\uparrow$ | $\text{Ca, Sr, Ba}$ tác dụng ngay ở $t^\circ$ thường; $\text{Mg}$ chậm với nước nóng; $\text{Be}$ không tác dụng |
| **Màu ngọn lửa nhận biết** | $\text{Li}^+$: **đỏ tía**; $\text{Na}^+$: **vàng**; $\text{K}^+$: **tím nhạt** | $\text{Ca}^{2+}$: **đỏ cam**; $\text{Sr}^{2+}$: **đỏ son**; $\text{Ba}^{2+}$: **lục vàng** |
| Độ tan $\text{M(OH)}_2$ & $\text{MSO}_4$ | Mọi hydroxide và muối IA phổ biến đều dễ tan | Độ tan $\text{M(OH)}_2$ **tăng** ($\text{Mg} \to \text{Ba}$); độ tan $\text{MSO}_4$ **giảm** ($\text{MgSO}_4$ tan, $\text{BaSO}_4\downarrow$ không tan!) |
| Độ bền nhiệt muối carbonate | $\text{M}_2\text{CO}_3$ bền nhiệt; $\text{MHCO}_3$ dễ bị nhiệt phân | Độ bền nhiệt $\text{MCO}_3$ và $\text{M(NO}_3)_2$ **tăng dần** từ $\text{Mg}$ đến $\text{Ba}$ |

#### 2.2. Quy trình Solvay sản xuất $\text{NaHCO}_3$ và $\text{Na}_2\text{CO}_3$

**Giai đoạn kết tủa $\text{NaHCO}_3$ trong quy trình Solvay:**
$$\text{NaCl} + \text{NH}_3 + \text{CO}_2 + \text{H}_2\text{O} \longrightarrow \text{NaHCO}_3\downarrow + \text{NH}_4\text{Cl}$$

**Nhiệt phân $\text{NaHCO}_3$ thu soda ($\text{Na}_2\text{CO}_3$):**
$$2\text{NaHCO}_3 \xrightarrow{t^\circ} \text{Na}_2\text{CO}_3 + \text{CO}_2\uparrow + \text{H}_2\text{O}$$

*(Trong quy trình Solvay, $\text{CO}_2$ sinh ra từ nung đá vôi $\text{CaCO}_3 \to \text{CaO} + \text{CO}_2$, còn $\text{CaO}$ dùng để tái sinh $\text{NH}_3$ từ $\text{NH}_4\text{Cl}$ giúp tiết kiệm tối đa nguyên liệu và giảm chất thải!)*

#### 2.3. Nước cứng: Phân loại, Tác hại & Phương pháp làm mềm

- **Nước cứng** là nước chứa nhiều cation **$\text{Ca}^{2+}$ và $\text{Mg}^{2+}$** (gây đóng cặn nồi hơi làm tốn nhiên liệu và nguy cơ nổ lò hơi, làm tắc ống dẫn nước, giảm bọt xà phòng và làm giảm hương vị trà/thực phẩm).

**Làm mềm nước cứng tạm thời bằng đun sôi (kết tủa carbonate):**
$$\text{Ca(HCO}_3)_2 \xrightarrow{t^\circ} \text{CaCO}_3\downarrow + \text{CO}_2\uparrow + \text{H}_2\text{O}$$

**Kết tủa chung làm mềm mọi loại nước cứng bằng $\text{Na}_2\text{CO}_3$:**
$$\text{Ca}^{2+} + \text{CO}_3^{2-} \longrightarrow \text{CaCO}_3\downarrow,\qquad \text{Mg}^{2+} + \text{CO}_3^{2-} \longrightarrow \text{MgCO}_3\downarrow$$

| Loại nước cứng | Anion chứa kèm $\text{Ca}^{2+}, \text{Mg}^{2+}$ | Phương pháp làm mềm hiệu quả |
| :--- | :--- | :--- |
| **Tạm thời** | $\text{HCO}_3^-$ | Đun sôi; dùng $\text{Ca(OH)}_2$ **vừa đủ** ($\text{OH}^- + \text{HCO}_3^- \to \text{CO}_3^{2-} + \text{H}_2\text{O}$); $\text{Na}_2\text{CO}_3$; $\text{Na}_3\text{PO}_4$; trao đổi ion |
| **Vĩnh cửu** | $\text{Cl}^-,\; \text{SO}_4^{2-}$ | Dùng **$\text{Na}_2\text{CO}_3$**, **$\text{Na}_3\text{PO}_4$** hoặc **nhựa trao đổi ion** (đun sôi và $\text{Ca(OH)}_2$ **KHÔNG** có tác dụng!) |
| **Toàn phần** | Cả $\text{HCO}_3^-$ và $\text{Cl}^-, \text{SO}_4^{2-}$ | Dùng **$\text{Na}_2\text{CO}_3$**, **$\text{Na}_3\text{PO}_4$** hoặc **phương pháp trao đổi ion** |

> **[Công thức trọng tâm]** Những điểm hay hỏi trong câu Đúng/Sai và Trả lời ngắn Chương VII:
> • **Tính lưỡng tính của $\text{NaHCO}_3$ (baking soda):** Vừa tác dụng acid ($\text{HCO}_3^- + \text{H}^+ \to \text{CO}_2\uparrow + \text{H}_2\text{O}$ — chữa đau dạ dày dư acid), vừa tác dụng kiềm ($\text{HCO}_3^- + \text{OH}^- \to \text{CO}_3^{2-} + \text{H}_2\text{O}$), dung dịch có môi trường kiềm yếu ($\text{pH} > 7$).
> • **Phản ứng của $\text{CO}_2$ với $\text{Ca(OH)}_2/\text{Ba(OH)}_2$:** Dựa vào tỉ lệ $T = \frac{n_{\text{OH}^-}}{n_{\text{CO}_2}}$: nếu $T \ge 2$ chỉ tạo muối trung hòa $\text{MCO}_3\downarrow$; nếu $T \le 1$ chỉ tạo muối tan $\text{M(HCO}_3)_2$; nếu $1 < T < 2$ tạo cả hai muối và $n_{\text{CO}_3^{2-}} = n_{\text{OH}^-} - n_{\text{CO}_2}$!
> • **Bảo toàn điện tích trong mẫu nước cứng:** $2n_{\text{Ca}^{2+}} + 2n_{\text{Mg}^{2+}} = n_{\text{HCO}_3^-} + n_{\text{Cl}^-} + 2n_{\text{SO}_4^{2-}}$.

### 3. Phân dạng toán & Quy trình giải chi tiết

1. **Dạng 1: Phân loại nước cứng, chọn hóa chất và tính lượng $\text{Na}_2\text{CO}_3$ làm mềm.**
   - *Bước 1:* Kiểm tra anion: chỉ có $\text{HCO}_3^-$ (tạm thời), chỉ có $\text{Cl}^-/\text{SO}_4^{2-}$ (vĩnh cửu), có cả hai (toàn phần).
   - *Bước 2:* Lượng $\text{Na}_2\text{CO}_3$ tối thiểu luôn thỏa $n_{\text{Na}_2\text{CO}_3} = n_{\text{Ca}^{2+}} + n_{\text{Mg}^{2+}}$ (lưu ý dùng bảo toàn điện tích nếu đề ẩn $1$ nồng độ ion!).
2. **Dạng 2: Kim loại kiềm / kiềm thổ tác dụng với nước và bài toán $\text{pH}$.**
   - *Bước 1:* Từ số mol kim loại suy ra ngay $n_{\text{H}_2} = \frac{1}{2}n_{\text{IA}} + n_{\text{IIA}}$ và $n_{\text{OH}^-} = 2n_{\text{H}_2}$.
   - *Bước 2:* Tính $[\text{OH}^-] = \frac{n_{\text{OH}^-}}{V}$, suy ra $\text{pOH} = -\log[\text{OH}^-]$ và $\text{pH} = 14 - \text{pOH}$.
3. **Dạng 3: Nhiệt phân muối $\text{NaHCO}_3, \text{CaCO}_3$ và quy trình Solvay / hấp thụ $\text{CO}_2$.**
   - *Bước 1:* Viết phương trình cân bằng (chú ý tỉ lệ $2\text{NaHCO}_3 \to 1\text{Na}_2\text{CO}_3$).
   - *Bước 2:* Với bài toán sục $\text{CO}_2$ vào $\text{Ca(OH)}_2$, tính ngay $n_{\text{CO}_3^{2-}}$ theo công thức nhanh khi $1 < T < 2$ rồi so sánh với $n_{\text{Ca}^{2+}}$ để lấy kết tủa theo ion nhỏ hơn.

> **[Ví dụ minh họa]** Sục $0{,}3\text{ mol}$ khí $\text{CO}_2$ vào dung dịch chứa $0{,}2\text{ mol }\text{Ca(OH)}_2$. Tính khối lượng kết tủa $\text{CaCO}_3$ thu được.
> • **Bước 1:** $n_{\text{OH}^-} = 2\cdot 0{,}2 = 0{,}4\text{ mol}$. Tỉ lệ $T = \frac{0{,}4}{0{,}3} = 1{,}33 \in (1; 2) \Rightarrow$ tạo hai muối $\text{CaCO}_3$ và $\text{Ca(HCO}_3)_2$.
> • **Bước 2:** $n_{\text{CO}_3^{2-}} = n_{\text{OH}^-} - n_{\text{CO}_2} = 0{,}4 - 0{,}3 = 0{,}1\text{ mol} < n_{\text{Ca}^{2+}} = 0{,}2\text{ mol} \Rightarrow n_{\text{CaCO}_3} = 0{,}1\text{ mol} \Rightarrow m_{\text{CaCO}_3} = 10\text{ g}$.

### 4. Mẹo giải nhanh, Bẫy đề thi & Ứng dụng thực tế

> **[Mẹo giải nhanh]**
> • **Mẹo nhớ màu ngọn lửa $3$ cặp quan trọng nhất:** $\text{Na}$ = đèn đường **vàng**; $\text{K}$ = **tím** (như $\text{KMnO}_4$); $\text{Ba}$ = pháo hoa xanh **lục vàng**; $\text{Ca}$ = gạch nung **đỏ cam**!
> • **Mẹo nhận biết $\text{Na}_2\text{CO}_3$ và $\text{Na}_3\text{PO}_4$ là "chìa khóa vạn năng":** Khi câu trắc nghiệm hỏi hóa chất làm mềm được *cả $3$ loại nước cứng* (hoặc làm mềm nước cứng vĩnh cửu/toàn phần), chọn ngay **$\text{Na}_2\text{CO}_3$** hoặc **$\text{Na}_3\text{PO}_4$**!

> **[Bẫy & Sai lầm thường gặp]**
> • **Bẫy 1 — Cho rằng dùng $\text{Ca(OH)}_2$ DƯ làm mềm được nước cứng tạm thời:** **SAI!** Nếu dùng $\text{Ca(OH)}_2$ *dư*, ta lại tự đưa thêm ion $\text{Ca}^{2+}$ mới vào nước làm nước tiếp tục cứng! Phải dùng $\text{Ca(OH)}_2$ **vừa đủ**!
> • **Bẫy 2 — Nghĩ nhiệt độ nóng chảy nhóm IIA giảm đều giống nhóm IA:** Nhóm IA có cùng mạng tinh thể lập phương tâm khối nên $t^\circ_{\text{nc}}$ giảm đều ($\text{Li} > \text{Na} > \text{K} > \text{Rb} > \text{Cs}$); nhóm IIA có $3$ kiểu mạng tinh thể khác nhau nên $t^\circ_{\text{nc}}$ **không biến đổi theo một chiều đều đặn** ($\text{Mg}$ thấp bất thường so với $\text{Ca}$!).
> • **Bẫy 3 — Đun sôi làm mềm nước cứng vĩnh cửu:** Đun sôi chỉ phân hủy $\text{HCO}_3^-$ thành $\text{CO}_3^{2-}\downarrow$, hoàn toàn không làm kết tủa được $\text{CaCl}_2$ hay $\text{MgSO}_4$.
> • **Bẫy 4 — Quên muối $\text{CaSO}_4$ ít tan nhưng $\text{MgSO}_4$ tan tốt:** Trong nhóm IIA, độ tan muối sulfate giảm mạnh từ trên xuống ($\text{MgSO}_4$ tan $\to \text{CaSO}_4$ ít tan $\to \text{BaSO}_4$ không tan), ngược chiều với độ tan hydroxide $\text{M(OH)}_2$!

> **[Ứng dụng thực tế]** $\text{NaHCO}_3$ (baking soda) dùng làm bột nở bánh, thuốc giảm đau dạ dày do dư acid $\text{HCl}$ và bình chữa cháy; $\text{Na}_2\text{CO}_3$ (soda) là nguyên liệu sản xuất thủy tinh và chất tẩy rửa; **thạch cao nung** ($\text{CaSO}_4\cdot 0{,}5\text{H}_2\text{O}$) dùng đúc tượng và bó bột gãy xương trong y khoa; cột nhựa trao đổi ion trong máy lọc nước gia đình giúp loại sạch $\text{Ca}^{2+}, \text{Mg}^{2+}$ bảo vệ thiết bị đun nóng.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 12)",
                "prompt_markdown": r"Một mẫu nước cứng chứa các ion: $\text{Ca}^{2+}, \text{Mg}^{2+}, \text{HCO}_3^-, \text{Cl}^-$. a) Mẫu nước này thuộc loại nước cứng nào? b) Nếu chỉ đun sôi mẫu nước này thì có làm mềm hoàn toàn được không? Đề xuất $2$ hóa chất làm mềm hiệu quả mẫu nước trên và viết phương trình ion rút gọn.",
                "hint_markdown": r"Chú ý sự có mặt đồng thời của cả $\text{HCO}_3^-$ (tính cứng tạm thời) và $\text{Cl}^-$ (tính cứng vĩnh cửu). Để loại bỏ cả hai phải dùng tác nhân kết tủa trực tiếp $\text{Ca}^{2+}, \text{Mg}^{2+}$.",
                "solution_markdown": r"""- **a) Phân loại:** Vì mẫu nước chứa đồng thời cả $\text{HCO}_3^-$ và $\text{Cl}^-$ nên đây là **nước cứng toàn phần**.
- **b) Biện pháp làm mềm:**
  - Nếu chỉ đun sôi thì chỉ loại bỏ được phần tính cứng tạm thời ($\text{Ca(HCO}_3)_2 \xrightarrow{t^\circ} \text{CaCO}_3\downarrow + \text{CO}_2 + \text{H}_2\text{O}$), phần $\text{CaCl}_2, \text{MgCl}_2$ vẫn còn trong dung dịch nên **không làm mềm hoàn toàn được**.
  - Hai hóa chất làm mềm hiệu quả là **$\text{Na}_2\text{CO}_3$** và **$\text{Na}_3\text{PO}_4$** (hoặc dùng cột nhựa trao đổi ion). Phương trình ion rút gọn (với $\text{Na}_2\text{CO}_3$):
    $$\text{Ca}^{2+} + \text{CO}_3^{2-} \longrightarrow \text{CaCO}_3\downarrow,\qquad \text{Mg}^{2+} + \text{CO}_3^{2-} \longrightarrow \text{MgCO}_3\downarrow.$$""",
            },
            {
                "source_label": "Vận dụng · Bài 2 (Hóa 12)",
                "prompt_markdown": r"Cho $2{,}3\text{ g}$ kim loại sodium ($\text{Na} = 23$) tác dụng hoàn toàn với nước dư, thu được $1{,}0\text{ L}$ dung dịch $X$ và khí $\text{H}_2$. Tính thể tích khí $\text{H}_2$ thoát ra ở điều kiện chuẩn ($24{,}79\text{ L/mol}$) và tính giá trị $\text{pH}$ của dung dịch $X$ ở $25^\circ\text{C}$.",
                "hint_markdown": r"Phương trình $2\text{Na} + 2\text{H}_2\text{O} \to 2\text{NaOH} + \text{H}_2\uparrow$. Tính $[\text{OH}^-]$ trong $1{,}0\text{ L}$ dung dịch rồi suy ra $\text{pH} = 14 + \log[\text{OH}^-]$.",
                "solution_markdown": r"""- Số mol $\text{Na}$: $n_{\text{Na}} = \frac{2{,}3}{23} = 0{,}1\text{ mol}$.
- Phương trình phản ứng:
  $$2\text{Na} + 2\text{H}_2\text{O} \longrightarrow 2\text{NaOH} + \text{H}_2\uparrow$$
- Số mol và thể tích khí $\text{H}_2$ (đkc):
  $$n_{\text{H}_2} = \frac{0{,}1}{2} = 0{,}05\text{ mol} \Rightarrow V_{\text{H}_2} = 0{,}05\cdot 24{,}79 = 1{,}2395 \approx 1{,}24\text{ (L)}.$$
- Nồng độ $\text{OH}^-$ và $\text{pH}$ của dung dịch $X$:
  $$n_{\text{NaOH}} = 0{,}1\text{ mol} \Rightarrow [\text{OH}^-] = \frac{0{,}1}{1{,}0} = 0{,}1 = 10^{-1}\text{ M} \Rightarrow \text{pOH} = 1 \Rightarrow \text{pH} = 14 - 1 = 13.$$""",
            },
            {
                "source_label": "Vận dụng cao · Bài 3 (Hóa 12)",
                "prompt_markdown": r"Một mẫu nước cứng tạm thời có thể tích $100\text{ L}$ chứa $\text{Ca(HCO}_3)_2$ nồng độ $2\cdot 10^{-3}\text{ M}$ và $\text{Mg(HCO}_3)_2$ nồng độ $10^{-3}\text{ M}$. a) Nếu đun sôi $100\text{ L}$ nước này để kết tủa hoàn toàn dạng carbonate ($\text{CaCO}_3 = 100,\; \text{MgCO}_3 = 84$), tính tổng khối lượng cặn thu được. b) Nếu làm mềm lượng nước trên bằng dung dịch $\text{Na}_2\text{CO}_3$ ($M = 106$) thì cần dùng tối thiểu bao nhiêu gam $\text{Na}_2\text{CO}_3$?",
                "hint_markdown": r"Tính số mol $\text{Ca}^{2+}$ và $\text{Mg}^{2+}$ trong $100\text{ L}$ nước. Tổng số mol $\text{Na}_2\text{CO}_3$ tối thiểu đúng bằng $n_{\text{Ca}^{2+}} + n_{\text{Mg}^{2+}}$.",
                "solution_markdown": r"""- Số mol hai muối trong $100\text{ L}$ nước:
  $$n_{\text{Ca}^{2+}} = 100\cdot 2\cdot 10^{-3} = 0{,}2\text{ mol};\qquad n_{\text{Mg}^{2+}} = 100\cdot 10^{-3} = 0{,}1\text{ mol}.$$
- **a) Khối lượng cặn carbonate khi đun sôi:**
  $$\text{Ca(HCO}_3)_2 \xrightarrow{t^\circ} \text{CaCO}_3\downarrow + \text{CO}_2\uparrow + \text{H}_2\text{O};\qquad \text{Mg(HCO}_3)_2 \xrightarrow{t^\circ} \text{MgCO}_3\downarrow + \text{CO}_2\uparrow + \text{H}_2\text{O}$$
  $$m_{\text{cặn}} = 0{,}2\cdot 100 + 0{,}1\cdot 84 = 20 + 8{,}4 = 28{,}4\text{ (g)}.$$
- **b) Khối lượng $\text{Na}_2\text{CO}_3$ tối thiểu cần dùng:**
  $$n_{\text{Na}_2\text{CO}_3} = n_{\text{Ca}^{2+}} + n_{\text{Mg}^{2+}} = 0{,}2 + 0{,}1 = 0{,}3\text{ mol} \Rightarrow m_{\text{Na}_2\text{CO}_3} = 0{,}3\cdot 106 = 31{,}8\text{ (g)}.$$""",
            },
        ],
        "quiz": [
            _mc(
                r"Khi đốt hợp chất của kim loại nào sau đây trên ngọn lửa không màu sẽ cho ngọn lửa màu **vàng** đặc trưng?",
                [r"Potassium ($\text{K}$)", r"Sodium ($\text{Na}$)", r"Calcium ($\text{Ca}$)", r"Barium ($\text{Ba}$)"],
                1,
                r"Muối của $\text{Na}^+$ đốt cháy cho ngọn lửa màu vàng đặc trưng ($\text{K}^+$ tím nhạt, $\text{Ca}^{2+}$ đỏ cam, $\text{Ba}^{2+}$ lục vàng).",
            ),
            _mc(
                r"Hóa chất nào sau đây có thể làm mềm được **cả** nước cứng tạm thời và nước cứng vĩnh cửu?",
                [r"$\text{HCl}$", r"$\text{NaCl}$", r"$\text{Na}_2\text{CO}_3$", r"$\text{CaCl}_2$"],
                2,
                r"Ion $\text{CO}_3^{2-}$ trong $\text{Na}_2\text{CO}_3$ kết tủa trực tiếp cả $\text{Ca}^{2+}$ và $\text{Mg}^{2+}$ trong mọi loại nước cứng.",
            ),
            _mc(
                r"Trong công nghiệp, quá trình **Solvay** được sử dụng để sản xuất trực tiếp hợp chất quan trọng nào sau đây?",
                [r"$\text{NaOH}$ và $\text{Cl}_2$", r"$\text{NaHCO}_3$ và $\text{Na}_2\text{CO}_3$", r"$\text{CaSO}_4$ và $\text{CaO}$", r"$\text{KOH}$ và $\text{H}_2$"],
                1,
                r"Quy trình Solvay dùng $\text{NaCl}, \text{NH}_3, \text{CO}_2, \text{H}_2\text{O}$ kết tủa $\text{NaHCO}_3$, sau đó nung tạo $\text{Na}_2\text{CO}_3$.",
            ),
            _mc(
                r"Trong dãy hydroxide nhóm IIA từ $\text{Mg(OH)}_2$ đến $\text{Ba(OH)}_2$, độ tan trong nước biến đổi như thế nào?",
                [r"Tăng dần", r"Giảm dần", r"Không đổi", r"Tăng rồi giảm"],
                0,
                r"Độ tan của $\text{M(OH)}_2$ tăng dần từ $\text{Mg(OH)}_2$ (không tan) đến $\text{Ba(OH)}_2$ (tan tốt), trái ngược với $\text{MSO}_4$ giảm dần.",
            ),
            _tf(
                r"Xét tính đúng/sai của các phát biểu sau về nguyên tố nhóm IA, nhóm IIA và nước cứng:",
                [
                    r"Kim loại kiềm (nhóm IA) thường được bảo quản bằng cách ngâm chìm trong dầu hỏa.",
                    r"$\text{NaHCO}_3$ vừa tác dụng với dung dịch $\text{HCl}$, vừa tác dụng với dung dịch $\text{NaOH}$.",
                    r"Đun sôi nước có thể làm mềm hoàn toàn nước cứng vĩnh cửu chứa $\text{CaCl}_2$ và $\text{MgSO}_4$.",
                    r"Độ bền nhiệt của các muối carbonate nhóm IIA tăng dần từ $\text{MgCO}_3$ đến $\text{BaCO}_3$.",
                ],
                [True, True, False, True],
                r"a) Đúng | b) Đúng | c) Sai (đun sôi chỉ làm mềm nước cứng tạm thời chứa $\text{HCO}_3^-$) | d) Đúng.",
            ),
            _sa(
                r"Nhiệt phân hoàn toàn $16{,}8\text{ g}$ $\text{NaHCO}_3$ ($M = 84$) thu được bao nhiêu gam muối $\text{Na}_2\text{CO}_3$ ($M = 106$)?",
                ["10.6", "10,6"],
                10.6,
                r"$2\text{NaHCO}_3 \xrightarrow{t^\circ} \text{Na}_2\text{CO}_3 + \text{CO}_2 + \text{H}_2\text{O}$; $n_{\text{NaHCO}_3} = 0{,}2 \Rightarrow n_{\text{Na}_2\text{CO}_3} = 0{,}1 \Rightarrow m = 10{,}6\text{ g}$.",
                unit="g",
            ),
            _sa(
                r"Cần dùng tối thiểu bao nhiêu gam $\text{Na}_2\text{CO}_3$ ($M = 106$) để làm mềm hoàn toàn $10\text{ L}$ nước cứng chứa $\text{CaCl}_2\; 0{,}02\text{ M}$ và $\text{MgCl}_2\; 0{,}01\text{ M}$?",
                ["31.8", "31,8"],
                31.8,
                r"$n_{\text{Ca}^{2+}} + n_{\text{Mg}^{2+}} = 10\cdot(0{,}02 + 0{,}01) = 0{,}3\text{ mol} \Rightarrow m_{\text{Na}_2\text{CO}_3} = 0{,}3\cdot 106 = 31{,}8\text{ g}$.",
                unit="g",
            ),
        ],
    },

    # =========================================================================
    # CHƯƠNG VIII: KIM LOẠI CHUYỂN TIẾP VÀ PHỨC CHẤT
    # =========================================================================
    {
        "id": "chem-12-chuyen-tiep",
        "subject_id": "chemistry",
        "grade": 12,
        "book_series": "ALL",
        "chapter": "Chương VIII: Kim loại chuyển tiếp và Phức chất",
        "title": "Sơ lược về dãy Kim loại chuyển tiếp thứ nhất & Phức chất",
        "summary": "Cấu hình electron dãy chuyển tiếp thứ nhất (Sc→Cu), màu sắc ion đặc trưng, chuẩn độ Fe²⁺ bằng KMnO₄, cấu tạo – hình học phức chất (bát diện, tứ diện, vuông phẳng) và phản ứng thế phối tử.",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1208,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Viết đúng cấu hình electron của nguyên tử và ion thuộc **dãy kim loại chuyển tiếp thứ nhất** ($\text{Sc} \to \text{Cu}$, đặc biệt $\text{Cr, Cu}$); nhận diện màu sắc đặc trưng của các ion chuyển tiếp và thực hiện thành thạo bài toán **chuẩn độ $\text{Fe}^{2+}$ bằng $\text{KMnO}_4$**; nắm vững cấu tạo (nguyên tử trung tâm, phối tử, liên kết cho – nhận), dạng hình học và **phản ứng thế phối tử** của **phức chất**.

![Sơ đồ cấu hình 3d kim loại chuyển tiếp, màu ion và hình học phức chất](/diagrams/chemistry/chem-12-chuyen-tiep.svg)

### 2. Kiến thức cốt lõi & Bản chất trực giác

> **[Định nghĩa]** **Kim loại chuyển tiếp dãy thứ nhất** gồm $9$ nguyên tố từ $\text{Sc}\; (Z = 21)$ đến $\text{Cu}\; (Z = 29)$ có electron cuối cùng điền vào phân lớp $3d$ chưa bão hòa (hoặc ion có $3d$ chưa bão hòa). Nhờ có đồng thời cả electron $3d$ và $4s$ tham gia liên kết kim loại và nhiều orbital $d$ trống, chúng vừa có độ cứng – nhiệt độ nóng chảy cao, vừa có **nhiều trạng thái oxi hóa**, dung dịch muối có **màu sắc phong phú** và đặc biệt dễ tạo **phức chất** qua liên kết cộng hóa trị kiểu **cho – nhận**.

#### 2.1. Cấu hình electron, Màu sắc ion & Chuẩn độ $\text{Fe}^{2+}$ bằng $\text{KMnO}_4$

- **Cấu hình electron đặc biệt cần thuộc lòng:**
  - $\text{Cr}\; (Z = 24): [\text{Ar}]3d^5 4s^1$ (bán bão hòa $3d^5$ bền); $\text{Cu}\; (Z = 29): [\text{Ar}]3d^{10} 4s^1$ (bão hòa $3d^{10}$ bền).
  - $\text{Fe}\; (Z = 26): [\text{Ar}]3d^6 4s^2 \Rightarrow \text{Fe}^{2+}: [\text{Ar}]3d^6$ (nhường $4s$ trước!), $\text{Fe}^{3+}: [\text{Ar}]3d^5$.
- **Màu sắc ion kim loại chuyển tiếp trong dung dịch nước:** $\text{Cu}^{2+}$ (**xanh lam**), $\text{Fe}^{2+}$ (**lục nhạt**), $\text{Fe}^{3+}$ (**vàng nâu**), $\text{Cr}^{3+}$ (**xanh lục**), $\text{CrO}_4^{2-}$ (**vàng**), $\text{Cr}_2\text{O}_7^{2-}$ (**da cam**), $\text{MnO}_4^-$ (**tím**).

**Phương trình chuẩn độ $\text{Fe}^{2+}$ bằng $\text{KMnO}_4$:**
$$5\text{Fe}^{2+} + \text{MnO}_4^- + 8\text{H}^+ \longrightarrow 5\text{Fe}^{3+} + \text{Mn}^{2+} + 4\text{H}_2\text{O}$$

**Hệ thức định lượng tại điểm tương đương chuẩn độ $\text{Fe}^{2+}$:**
$$n_{\text{Fe}^{2+}} = 5\cdot n_{\text{MnO}_4^-} \Longleftrightarrow C_{\text{Fe}^{2+}}\cdot V_{\text{Fe}^{2+}} = 5\cdot C_{\text{KMnO}_4}\cdot V_{\text{KMnO}_4}$$

#### 2.2. Cấu tạo, Hình học & Phản ứng Thế phối tử của Phức chất

- **Cấu tạo phức chất:** Gồm **nguyên tử trung tâm** $\text{M}$ (cation kim loại chuyển tiếp có orbital trống — chất *nhận* cặp electron) liên kết **cho – nhận** với các **phối tử (ligand)** $\text{L}$ (phân tử trung hòa như $\text{H}_2\text{O}, \text{NH}_3, \text{CO}$ hoặc anion như $\text{Cl}^-, \text{OH}^-, \text{CN}^-$ — chất *cho* cặp electron hóa trị riêng). Số liên kết $\sigma$ phối tử tạo với nguyên tử trung tâm là **số phối trí** (phổ biến là $2, 4, 6$).

**Phản ứng thế phối tử tạo phức đồng–ammonia màu xanh thẫm:**
$$[\text{Cu(H}_2\text{O)}_6]^{2+}\text{ (xanh lam)} + 4\text{NH}_3 \rightleftharpoons [\text{Cu(NH}_3)_4(\text{H}_2\text{O})_2]^{2+}\text{ (xanh thẫm)} + 4\text{H}_2\text{O}$$

**Phản ứng thế phối tử tạo phức đồng–chloride màu vàng:**
$$[\text{Cu(H}_2\text{O)}_6]^{2+}\text{ (xanh lam)} + 4\text{Cl}^- \rightleftharpoons [\text{CuCl}_4]^{2-}\text{ (vàng)} + 6\text{H}_2\text{O}$$

| Dạng hình học phức chất | Số phối trí | Ví dụ chuẩn GDPT 2018 | Màu sắc / Đặc điểm nổi bật |
| :--- | :--- | :--- | :--- |
| **Đường thẳng** | $2$ | $[\text{Ag(NH}_3)_2]^+$ (phức Tollens) | Không màu; hòa tan kết tủa $\text{AgCl}$ trong $\text{NH}_3$ dư |
| **Tứ diện** | $4$ | $[\text{CoCl}_4]^{2-}$, $[\text{Zn(OH)}_4]^{2-}$, $[\text{CuCl}_4]^{2-}$ | $[\text{CoCl}_4]^{2-}$ màu xanh lam; $[\text{CuCl}_4]^{2-}$ màu vàng |
| **Vuông phẳng** | $4$ | $[\text{Pt(NH}_3)_2\text{Cl}_2]$ (**cisplatin**), $[\text{PtCl}_4]^{2-}$ | Có đồng phân hình học *cis–trans*; *cisplatin* là thuốc trị ung thư |
| **Bát diện** | $6$ | $[\text{Cu(H}_2\text{O)}_6]^{2+}$, $[\text{Fe(H}_2\text{O)}_6]^{3+}$, $[\text{Co(NH}_3)_6]^{3+}$ | Phổ biến nhất ở phức aqua của ion chuyển tiếp trong dung dịch nước |

> **[Công thức trọng tâm]** Quy tắc xác định số oxi hóa và điện tích phức chất:
> • **Tổng số oxi hóa nguyên tử trung tâm + tổng điện tích các phối tử = điện tích của ion phức!** (Phối tử trung hòa $\text{H}_2\text{O}, \text{NH}_3, \text{CO}$ có điện tích $= 0$; anion $\text{Cl}^-, \text{OH}^-, \text{CN}^-$ có điện tích $= -1$).
> • **Ví dụ nhanh:** Trong $[\text{Fe(CN)}_6]^{4-}$, gọi $x$ là số oxi hóa của $\text{Fe}$ $\Rightarrow x + 6(-1) = -4 \Rightarrow x = +2$ (số phối trí $= 6$). Trong phức trung hòa $[\text{Pt(NH}_3)_2\text{Cl}_2]$, $x + 2(0) + 2(-1) = 0 \Rightarrow x = +2$ (số phối trí $= 4$).

### 3. Phân dạng toán & Quy trình giải chi tiết

1. **Dạng 1: Xác định cấu hình electron ion chuyển tiếp và thành phần phức chất.**
   - *Bước 1:* Khi viết cấu hình cation $\text{M}^{n+}$, luôn viết cấu hình nguyên tử $\text{M}$ trước rồi **bóc electron ở phân lớp $4s$ trước**, sau đó mới bóc tiếp ở $3d$.
   - *Bước 2:* Với công thức phức chất đặt trong ngoặc vuông $[\text{M L}_k]^{q}$, đếm số phối tử đơn càng để đọc số phối trí và giải phương trình điện tích tìm số oxi hóa của $\text{M}$.
2. **Dạng 2: Bài toán chuẩn độ $\text{Fe}^{2+}$ bằng $\text{KMnO}_4$ (xác định nồng độ & độ tinh khiết mẫu).**
   - *Bước 1:* Tính $n_{\text{KMnO}_4} = C_M\cdot V_{\text{L}}$ (nhớ đổi $\text{mL} \to \text{L}$!) rồi nhân $5$ ra ngay $n_{\text{Fe}^{2+}}$ trong phần dung dịch đem chuẩn độ.
   - *Bước 2:* Nếu chỉ chuẩn độ $V_{\text{lấy}}$ trong tổng thể tích định mức $V_{\text{định mức}}$, nhớ nhân tỉ lệ pha loãng $\frac{V_{\text{định mức}}}{V_{\text{lấy}}}$ trước khi tính khối lượng $\text{FeSO}_4\cdot 7\text{H}_2\text{O}$ ($M = 278$) và phần trăm khối lượng!
3. **Dạng 3: Giải thích hiện tượng thí nghiệm trao đổi phối tử.**
   - *Bước 1:* Nhận diện phức aqua ban đầu trong nước (VD: $\text{CuSO}_4$ tan tạo phức bát diện $[\text{Cu(H}_2\text{O)}_6]^{2+}$ màu xanh lam).
   - *Bước 2:* Khi thêm $\text{NH}_3$ dư tạo phức $[\text{Cu(NH}_3)_4(\text{H}_2\text{O})_2]^{2+}$ màu **xanh thẫm**; khi thêm $\text{HCl}$ đặc (dư $\text{Cl}^-$) chuyển sang $[\text{CuCl}_4]^{2-}$ màu **vàng** (hoặc xanh lục khi đang chuyển tiếp).

> **[Ví dụ minh họa]** Xác định nguyên tử trung tâm, số oxi hóa, phối tử và số phối trí của các phức chất $[\text{Co(NH}_3)_4\text{Cl}_2]^+$ và $[\text{Fe(CN)}_6]^{3-}$.
> • Với $[\text{Co(NH}_3)_4\text{Cl}_2]^+$: nguyên tử trung tâm là $\text{Co}$ có số oxi hóa $+3$ (vì $x + 4(0) + 2(-1) = +1 \Rightarrow x = +3$); gồm $4$ phối tử $\text{NH}_3$ và $2$ phối tử $\text{Cl}^-$; số phối trí bằng $4 + 2 = 6$ (dạng bát diện).
> • Với $[\text{Fe(CN)}_6]^{3-}$: nguyên tử trung tâm là $\text{Fe}$ có số oxi hóa $+3$ ($x + 6(-1) = -3$); gồm $6$ phối tử $\text{CN}^-$; số phối trí bằng $6$ (dạng bát diện).

### 4. Mẹo giải nhanh, Bẫy đề thi & Ứng dụng thực tế

> **[Mẹo giải nhanh]**
> • **Kiểm tra nhanh kết quả chuẩn độ $\text{Fe}^{2+}/\text{KMnO}_4$:** Luôn nhớ tỉ lệ hệ số vàng **$5 : 1$** ($\text{Fe}^{2+} \to \text{Fe}^{3+} + 1e$ và $\text{Mn}^{+7} + 5e \to \text{Mn}^{2+}$), nên $n_{\text{Fe}^{2+}}$ luôn gấp $5$ lần $n_{\text{KMnO}_4}$!
> • **Nhớ cặp ngoại lệ cấu hình $3d$:** Chỉ có $2$ nguyên tố trong dãy $Z = 21 \to 29$ nhảy $1$ electron từ $4s$ sang $3d$ là **$\text{Cr}\; (24)$** ($3d^5 4s^1$) và **$\text{Cu}\; (29)$** ($3d^{10} 4s^1$); tất cả các nguyên tố còn lại đều có đuôi $4s^2$.

> **[Bẫy & Sai lầm thường gặp]**
> • **Bẫy 1 — Bóc nhầm electron $3d$ trước $4s$ khi tạo ion chuyển tiếp:** Cấu hình đúng của $\text{Fe}^{2+}$ là **$[\text{Ar}]3d^6$** (bóc hết $4s^2$ trước), **KHÔNG** phải $[\text{Ar}]3d^4 4s^2$!
> • **Bẫy 2 — Dùng $\text{HCl}$ thay cho $\text{H}_2\text{SO}_4$ loãng để tạo môi trường chuẩn độ $\text{KMnO}_4$:** **SAI!** Ion $\text{Cl}^-$ có tính khử và bị $\text{MnO}_4^-$ oxi hóa thành khí $\text{Cl}_2$ gây tiêu tốn dư $\text{KMnO}_4$, làm sai lệch hoàn toàn kết quả chuẩn độ! (Cũng không dùng $\text{HNO}_3$ vì $\text{HNO}_3$ tự oxi hóa $\text{Fe}^{2+}$!)
> • **Bẫy 3 — Nhầm giữa dấu hiệu kết thúc chuẩn độ $\text{KMnO}_4$:** Điểm kết thúc là lúc giọt $\text{KMnO}_4$ dư làm cả bình chuyển sang **màu hồng nhạt bền trong khoảng $20$ giây** (từ không màu / lục rất nhạt sang hồng nhạt), không cần thêm phenolphthalein!
> • **Bẫy 4 — Quên nhân hệ số pha loãng** khi đề lấy $10\text{ mL}$ hoặc $20\text{ mL}$ từ bình định mức $100\text{ mL}$ đem chuẩn độ.

> **[Ứng dụng thực tế]** Phức chất đóng vai trò sống còn trong sinh học và y học: nhân heme của **Hemoglobin** là phức chất chứa $\text{Fe}^{2+}$ gắn thuận nghịch và vận chuyển $\text{O}_2$ trong máu; **Chlorophyll** (diệp lục) là phức chất của $\text{Mg}^{2+}$ giúp cây xanh quang hợp; **Vitamin $\text{B}_{12}$** là phức chất chứa $\text{Co}$; và **Cisplatin** $[\text{Pt(NH}_3)_2\text{Cl}_2]$ là một trong những thuốc hóa trị ung thư hiệu quả và nổi tiếng nhất thế giới.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 12)",
                "prompt_markdown": r"a) Viết cấu hình electron của nguyên tử $\text{Cr}\; (Z = 24)$ và các ion $\text{Fe}^{3+}\; (Z = 26)$, $\text{Cu}^{2+}\; (Z = 29)$. b) Xác định nguyên tử trung tâm, số oxi hóa, phối tử và số phối trí của phức chất $[\text{Pt(NH}_3)_2\text{Cl}_2]$ (cisplatin) và $[\text{Cu(NH}_3)_4(\text{H}_2\text{O})_2]^{2+}$.",
                "hint_markdown": r"Lưu ý cấu hình bán bão hòa $3d^5 4s^1$ của $\text{Cr}$ và quy tắc nhường electron $4s$ trước khi tạo cation. Tổng số oxi hóa của nguyên tử trung tâm và điện tích các phối tử bằng điện tích của phức.",
                "solution_markdown": r"""- **a) Cấu hình electron:**
  - $\text{Cr}\; (Z = 24)$: $1s^2 2s^2 2p^6 3s^2 3p^6 3d^5 4s^1$ hay $[\text{Ar}]3d^5 4s^1$.
  - $\text{Fe}\; (Z = 26): [\text{Ar}]3d^6 4s^2 \xrightarrow{-3e} \text{Fe}^{3+}: [\text{Ar}]3d^5$.
  - $\text{Cu}\; (Z = 29): [\text{Ar}]3d^{10} 4s^1 \xrightarrow{-2e} \text{Cu}^{2+}: [\text{Ar}]3d^9$.
- **b) Thành phần các phức chất:**
  - $[\text{Pt(NH}_3)_2\text{Cl}_2]$: nguyên tử trung tâm là $\text{Pt}$ có số oxi hóa $+2$ (vì $x + 2\cdot 0 + 2\cdot(-1) = 0$); gồm $2$ phối tử $\text{NH}_3$ và $2$ phối tử $\text{Cl}^-$; số phối trí $= 4$ (hình học vuông phẳng).
  - $[\text{Cu(NH}_3)_4(\text{H}_2\text{O})_2]^{2+}$: nguyên tử trung tâm là $\text{Cu}$ có số oxi hóa $+2$; gồm $4$ phối tử $\text{NH}_3$ và $2$ phối tử $\text{H}_2\text{O}$; số phối trí $= 6$ (hình học bát diện).""",
            },
            {
                "source_label": "Vận dụng · Bài 2 (Hóa 12)",
                "prompt_markdown": r"Chuẩn độ $10{,}0\text{ mL}$ dung dịch $\text{FeSO}_4$ chưa biết nồng độ (đã thêm lượng dư dung dịch $\text{H}_2\text{SO}_4$ loãng) bằng dung dịch chuẩn $\text{KMnO}_4\; 0{,}02\text{ M}$ thì thấy tốn vừa đủ $12{,}0\text{ mL}$ để xuất hiện màu hồng nhạt bền. a) Tính nồng độ mol của dung dịch $\text{FeSO}_4$. b) Giải thích vì sao trong thí nghiệm này không được thay $\text{H}_2\text{SO}_4$ loãng bằng dung dịch $\text{HCl}$.",
                "hint_markdown": r"Sử dụng phương trình ion rút gọn $5\text{Fe}^{2+} + \text{MnO}_4^- + 8\text{H}^+ \to 5\text{Fe}^{3+} + \text{Mn}^{2+} + 4\text{H}_2\text{O}$ để suy ra $n_{\text{Fe}^{2+}} = 5\cdot n_{\text{KMnO}_4}$.",
                "solution_markdown": r"""- **a) Tính nồng độ mol của dung dịch $\text{FeSO}_4$:**
  Số mol $\text{KMnO}_4$ đã tiêu tốn: $n_{\text{KMnO}_4} = 0{,}012\cdot 0{,}02 = 2{,}4\cdot 10^{-4}\text{ mol}$.
  Theo phương trình chuẩn độ $5\text{Fe}^{2+} + \text{MnO}_4^- + 8\text{H}^+ \longrightarrow 5\text{Fe}^{3+} + \text{Mn}^{2+} + 4\text{H}_2\text{O}$:
  $$n_{\text{FeSO}_4} = 5\cdot n_{\text{KMnO}_4} = 5\cdot 2{,}4\cdot 10^{-4} = 1{,}2\cdot 10^{-3}\text{ (mol)}.$$
  Nồng độ mol dung dịch $\text{FeSO}_4$:
  $$C_M(\text{FeSO}_4) = \frac{1{,}2\cdot 10^{-3}}{0{,}010} = 0{,}12\text{ (M)}.$$
- **b) Lí do không dùng $\text{HCl}$:** Ion $\text{Cl}^-$ trong $\text{HCl}$ có tính khử nên sẽ bị $\text{MnO}_4^-$ oxi hóa thành khí $\text{Cl}_2$ ($2\text{MnO}_4^- + 10\text{Cl}^- + 16\text{H}^+ \to 2\text{Mn}^{2+} + 5\text{Cl}_2\uparrow + 8\text{H}_2\text{O}$), làm tăng giả thể tích $\text{KMnO}_4$ tiêu tốn và gây sai số nghiêm trọng.""",
            },
            {
                "source_label": "Vận dụng cao · Bài 3 (Hóa 12)",
                "prompt_markdown": r"Để xác định độ tinh khiết của một mẫu muối $\text{FeSO}_4\cdot 7\text{H}_2\text{O}$ ($M = 278$), người ta cân chính xác $1{,}50\text{ g}$ mẫu hòa tan hoàn toàn trong nước cất có chứa $\text{H}_2\text{SO}_4$ loãng dư rồi định mức thành $100{,}0\text{ mL}$ dung dịch $A$. Lấy $20{,}0\text{ mL}$ dung dịch $A$ chuẩn độ bằng dung dịch $\text{KMnO}_4\; 0{,}02\text{ M}$ thì thể tích $\text{KMnO}_4$ trung bình sau $3$ lần đo là $10{,}0\text{ mL}$. Tính phần trăm khối lượng $\text{FeSO}_4\cdot 7\text{H}_2\text{O}$ trong mẫu ban đầu (làm tròn đến hàng phần mười).",
                "hint_markdown": r"Tính $n_{\text{Fe}^{2+}}$ trong $20{,}0\text{ mL}$ dung dịch $A$ bằng $5\cdot n_{\text{KMnO}_4}$, sau đó nhân với hệ số pha loãng $\frac{100}{20} = 5$ để tìm tổng số mol trong $1{,}50\text{ g}$ mẫu ban đầu.",
                "solution_markdown": r"""- **Bước 1 — Số mol $\text{Fe}^{2+}$ trong $20{,}0\text{ mL}$ dung dịch $A$:**
  $$n_{\text{KMnO}_4} = 0{,}010\cdot 0{,}02 = 2\cdot 10^{-4}\text{ mol} \Rightarrow n_{\text{Fe}^{2+}\; (20\text{ mL})} = 5\cdot 2\cdot 10^{-4} = 10^{-3}\text{ mol}.$$
- **Bước 2 — Tổng số mol và khối lượng $\text{FeSO}_4\cdot 7\text{H}_2\text{O}$ trong $100{,}0\text{ mL}$ dung dịch $A$:**
  $$n_{\text{FeSO}_4\cdot 7\text{H}_2\text{O}} = 10^{-3}\cdot\frac{100}{20} = 5\cdot 10^{-3} = 0{,}005\text{ (mol)}.$$
  $$m_{\text{FeSO}_4\cdot 7\text{H}_2\text{O}} = 0{,}005\cdot 278 = 1{,}39\text{ (g)}.$$
- **Bước 3 — Phần trăm khối lượng (độ tinh khiết) của mẫu:**
  $$\%m = \frac{1{,}39}{1{,}50}\cdot 100\% \approx 92{,}7\%.$$""",
            },
        ],
        "quiz": [
            _mc(
                r"Cấu hình electron ở trạng thái cơ bản của nguyên tử chromium ($\text{Cr},\; Z = 24$) là:",
                [r"$[\text{Ar}]3d^4 4s^2$", r"$[\text{Ar}]3d^5 4s^1$", r"$[\text{Ar}]3d^6$", r"$[\text{Ar}]3d^3 4s^2 4p^1$"],
                1,
                r"Chromium đạt cấu hình phân lớp $3d^5$ bán bão hòa bền vững nên có cấu hình $[\text{Ar}]3d^5 4s^1$.",
            ),
            _mc(
                r"Khi nhỏ từ từ đến dư dung dịch $\text{NH}_3$ vào ống nghiệm chứa dung dịch $\text{CuSO}_4$, hiện tượng quan sát được là:",
                [
                    r"Xuất hiện kết tủa trắng không tan",
                    r"Xuất hiện kết tủa xanh lam, sau đó kết tủa tan dần tạo dung dịch màu xanh thẫm",
                    r"Dung dịch chuyển ngay sang màu vàng đậm",
                    r"Xuất hiện kết tủa nâu đỏ và có bọt khí thoát ra",
                ],
                1,
                r"Ban đầu tạo kết tủa $\text{Cu(OH)}_2$ màu xanh lam, sau đó tan trong $\text{NH}_3$ dư do tạo phức chất $[\text{Cu(NH}_3)_4(\text{H}_2\text{O})_2]^{2+}$ màu xanh thẫm.",
            ),
            _mc(
                r"Liên kết giữa nguyên tử trung tâm và các phối tử trong phức chất có bản chất là:",
                [r"Liên kết ion", r"Liên kết hydrogen", r"Liên kết cộng hóa trị kiểu cho – nhận", r"Tương tác van der Waals"],
                2,
                r"Phối tử dùng cặp electron hóa trị riêng cho vào orbital trống của nguyên tử trung tâm tạo liên kết cộng hóa trị cho – nhận.",
            ),
            _mc(
                r"Phức chất cisplatin $[\text{Pt(NH}_3)_2\text{Cl}_2]$ (thuốc điều trị ung thư) có dạng hình học nào sau đây?",
                [r"Đường thẳng", r"Tứ diện", r"Vuông phẳng", r"Bát diện"],
                2,
                r"Phức chất $[\text{Pt(NH}_3)_2\text{Cl}_2]$ có số phối trí $4$ và dạng hình học vuông phẳng.",
            ),
            _tf(
                r"Xét tính đúng/sai của các phát biểu sau về kim loại chuyển tiếp dãy thứ nhất và phức chất:",
                [
                    r"Cấu hình electron của ion $\text{Fe}^{2+}\; (Z = 26)$ là $[\text{Ar}]3d^6$.",
                    r"Trong dung dịch nước, ion $\text{Cu}^{2+}$ tồn tại chủ yếu ở dạng phức aqua bát diện $[\text{Cu(H}_2\text{O)}_6]^{2+}$ có màu xanh lam.",
                    r"Khi chuẩn độ dung dịch $\text{FeSO}_4$ bằng $\text{KMnO}_4$, có thể dùng dung dịch $\text{HCl}$ đặc thay cho $\text{H}_2\text{SO}_4$ loãng để tạo môi trường acid.",
                    r"Hemoglobin trong máu người là một phức chất chứa nhân sắt ($\text{Fe}^{2+}$) có chức năng vận chuyển khí $\text{O}_2$.",
                ],
                [True, True, False, True],
                r"a) Đúng | b) Đúng | c) Sai ($\text{Cl}^-$ bị $\text{MnO}_4^-$ oxi hóa tạo $\text{Cl}_2$ gây sai số chuẩn độ) | d) Đúng.",
            ),
            _sa(
                r"Trong phức chất $[\text{Co(NH}_3)_4\text{Cl}_2]^+$, số phối trí của nguyên tử trung tâm $\text{Co}$ bằng bao nhiêu?",
                ["6"],
                6,
                r"Phức có $4$ phối tử đơn càng $\text{NH}_3$ và $2$ phối tử đơn càng $\text{Cl}^-$ nên số phối trí là $4 + 2 = 6$.",
            ),
            _sa(
                r"Chuẩn độ $10{,}0\text{ mL}$ dung dịch $\text{FeSO}_4$ (trong môi trường $\text{H}_2\text{SO}_4$ loãng dư) cần vừa đủ $12{,}0\text{ mL}$ dung dịch $\text{KMnO}_4\; 0{,}02\text{ M}$. Tính nồng độ mol (M) của dung dịch $\text{FeSO}_4$.",
                ["0.12", "0,12"],
                0.12,
                r"$n_{\text{Fe}^{2+}} = 5\cdot 0{,}012\cdot 0{,}02 = 1{,}2\cdot 10^{-3}\text{ mol} \Rightarrow C_M = \frac{1{,}2\cdot 10^{-3}}{0{,}010} = 0{,}12\text{ M}$.",
                unit="M",
            ),
        ],
    },
]
