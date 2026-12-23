"""
Hóa học 10 — Tài liệu học tập chuẩn GDPT 2018 (7 chuyên đề trọng tâm: Chương I – Chương VII).
Chuẩn hóa danh pháp IUPAC, KaTeX và Định dạng đề thi Tốt nghiệp THPT từ 2025 (TN, Đúng/Sai, Trả lời ngắn).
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


CHEM_10_TOPICS: List[LessonSpec] = [
    # =========================================================================
    # CHƯƠNG I: CẤU TẠO NGUYÊN TỬ
    # =========================================================================
    {
        "id": "chem-10-ctst-1",
        "subject_id": "chemistry",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương I: Cấu tạo nguyên tử",
        "title": "Thành phần nguyên tử, Nguyên tố hóa học & Đồng vị",
        "summary": "Thành phần hạt nhân và lớp vỏ electron (p, n, e), kích thước – khối lượng nguyên tử, kí hiệu nguyên tử ᴬ_Z X, đồng vị và tính nguyên tử khối trung bình từ phổ khối lượng MS.",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1001,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Nắm vững cấu tạo gồm hạt nhân và lớp vỏ nguyên tử, đặc trưng của ba loại hạt cơ bản **proton ($p$), neutron ($n$), electron ($e$)**; phân biệt rành mạch **nguyên tố hóa học**, **số khối ($A$)** và **đồng vị**; giải thành thạo hệ bài toán hạt cơ bản của nguyên tử, ion và tính **nguyên tử khối trung bình** từ phổ khối lượng (MS).

![Sơ đồ cấu tạo nguyên tử, thành phần hạt p-n-e, đồng vị và phổ khối lượng MS](/diagrams/chemistry/chem-10-ctst-1.svg)

### 2. Kiến thức cốt lõi & Bản chất hóa học

> **[Định nghĩa]** **Nguyên tử** là hạt vô cùng nhỏ, trung hòa về điện, gồm **hạt nhân** mang điện tích dương ở tâm (chứa proton và neutron) và **lớp vỏ** mang điện tích âm (chứa các electron chuyển động xung quanh). **Nguyên tố hóa học** là tập hợp những nguyên tử có **cùng điện tích hạt nhân ($Z$)**. Các nguyên tử thuộc cùng một nguyên tố hóa học (cùng $Z$) nhưng có **số neutron ($N$) khác nhau** (nên số khối $A$ khác nhau) gọi là các **đồng vị** của nhau.

#### 2.1. Thành phần, Kích thước & Khối lượng nguyên tử

- **Tỉ lệ kích thước:** Đường kính nguyên tử khoảng $10^{-10}\text{ m}$ ($100\text{ pm} = 1\text{ \AA}$), lớn gấp khoảng **$10^4$ lần** đường kính hạt nhân ($\approx 10^{-14}\text{ m}$). Phần lớn thể tích nguyên tử là không gian trống.
- **Đơn vị khối lượng nguyên tử ($\text{amu}$):** $1\text{ amu} \approx 1{,}6605 \times 10^{-27}\text{ kg}$. Vì khối lượng electron chỉ bằng khoảng $\frac{1}{1836}$ khối lượng proton nên **khối lượng nguyên tử tập trung hầu như toàn bộ ở hạt nhân** ($m_{\text{nguyên tử}} \approx A\text{ amu}$).

| Loại hạt | Kí hiệu & Vị trí | Điện tích ($q$) | Điện tích tương đối | Khối lượng ($\text{kg}$) | Khối lượng ($\text{amu}$) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Proton** | $p$ (Hạt nhân) | $+1{,}602 \times 10^{-19}\text{ C}$ | $+1$ | $1{,}673 \times 10^{-27}$ | $\approx 1$ |
| **Neutron** | $n$ (Hạt nhân) | $0$ | $0$ | $1{,}675 \times 10^{-27}$ | $\approx 1$ |
| **Electron** | $e$ (Vỏ nguyên tử) | $-1{,}602 \times 10^{-19}\text{ C}$ | $-1$ | $9{,}109 \times 10^{-31}$ | $\approx 0{,}00055$ |

#### 2.2. Kí hiệu nguyên tử, Đồng vị & Nguyên tử khối trung bình

- **Kí hiệu nguyên tử:** ${}_Z^A\text{X}$, trong đó $Z$ là **số hiệu nguyên tử** (bằng số $p$, bằng số $e$ ở nguyên tử trung hòa, bằng số đơn vị điện tích hạt nhân) và $A = Z + N$ là **số khối** (tổng số nucleon).
- **Ví dụ đồng vị phổ biến:** Hydrogen có $3$ đồng vị ${}_1^1\text{H}$ (protium, không có neutron), ${}_1^2\text{H}$ (deuterium, $\text{D}$) và ${}_1^3\text{H}$ (tritium, $\text{T}$, phóng xạ); Chlorine có hai đồng vị bền ${}_{17}^{35}\text{Cl}$ ($75{,}77\%$) và ${}_{17}^{37}\text{Cl}$ ($24{,}23\%$).

| Đối tượng | Số proton ($p$) | Số neutron ($n$) | Số electron ($e$) | Tổng số hạt cơ bản ($S$) |
| :--- | :--- | :--- | :--- | :--- |
| Nguyên tử trung hòa $\text{X}$ | $Z$ | $N = A - Z$ | $Z$ | $2Z + N$ |
| Cation $\text{X}^{n+}$ (nhường $n$ e) | $Z$ | $N$ | $Z - n$ | $2Z + N - n$ |
| Anion $\text{X}^{m-}$ (nhận $m$ e) | $Z$ | $N$ | $Z + m$ | $2Z + N + m$ |

**Hệ thức số khối và tổng số hạt cơ bản:**
$$A = Z + N \qquad;\qquad S = 2Z + N$$

**Điều kiện bền hạt nhân (với $2 \le Z \le 82$):**
$$1 \le \frac{N}{Z} \le 1{,}5 \;\Longleftrightarrow\; \frac{S}{3{,}5} \le Z \le \frac{S}{3}$$

**Công thức nguyên tử khối trung bình (từ phổ khối lượng MS):**
$$\overline{A} = \frac{a_1 A_1 + a_2 A_2 + \dots + a_n A_n}{100}$$

> **[Công thức trọng tâm]** Khi biết phần trăm số nguyên tử $a_i$ của đồng vị ${}^{A_i}\text{X}$ và công thức phân tử hợp chất $\text{X}_k\text{Y}_m$ có phân tử khối trung bình $\overline{M}$, **phần trăm khối lượng của riêng đồng vị ${}^{A_i}\text{X}$** trong hợp chất được tính bằng: $\%m({}^{A_i}\text{X}) = \frac{k \cdot A_i \cdot (a_i / 100)}{\overline{M}} \cdot 100\%$.

### 3. Phân dạng bài tập & Phương pháp giải

1. **Dạng 1: Tìm $Z, N, A$ của nguyên tử hoặc ion từ tổng số hạt.**
   - *Bước 1:* Lập phương trình tổng số hạt ($2Z + N = S$ cho nguyên tử; $2Z + N - n = S$ cho $\text{X}^{n+}$; $2Z + N + m = S$ cho $\text{X}^{m-}$) và phương trình chênh lệch hạt mang điện – không mang điện.
   - *Bước 2:* Nếu đề chỉ cho duy nhất tổng số hạt $S$, dùng bất đẳng thức $\frac{S}{3{,}5} \le Z \le \frac{S}{3}$ để khoanh vùng $Z \in \mathbb{Z}^+$, rồi kiểm tra số khối $A = S - Z$ tương ứng với nguyên tố thực tế.
2. **Dạng 2: Tính $\overline{A}$ hoặc tỉ lệ phần trăm đồng vị từ phổ khối lượng (MS).**
   - *Bước 1:* Đọc cặp giá trị $(A_i, a_i\%)$ từ các đỉnh phổ khối lượng ($m/z$ chính là $A_i$ với ion mang điện tích $+1$; kiểm tra $\sum a_i = 100\%$).
   - *Bước 2:* Với $2$ đồng vị đã biết $\overline{A}$, đặt phần trăm đồng vị thứ nhất là $x\%$ và thứ hai là $(100 - x)\%$, giải phương trình bậc nhất hoặc dùng quy tắc đường chéo.

> **[Ví dụ minh họa]** Nguyên tố bromine ($\text{Br}$) có hai đồng vị bền ${}^{79}\text{Br}$ và ${}^{81}\text{Br}$ với nguyên tử khối trung bình $\overline{A}_{\text{Br}} = 79{,}91$. Tính phần trăm số nguyên tử của mỗi đồng vị.
> • **Bước 1:** Gọi $x\%$ là phần trăm số nguyên tử của ${}^{79}\text{Br}$, suy ra ${}^{81}\text{Br}$ chiếm $(100 - x)\%$.
> • **Bước 2:** Lập phương trình: $\frac{79x + 81(100 - x)}{100} = 79{,}91 \Rightarrow 8100 - 2x = 7991 \Rightarrow x = 54{,}5\%$.
> • **Kết luận:** ${}^{79}\text{Br}$ chiếm $54{,}5\%$ và ${}^{81}\text{Br}$ chiếm $45{,}5\%$.

### 4. Mẹo giải nhanh, Bẫy đề thi & Ứng dụng thực tế

> **[Mẹo giải nhanh]**
> • **Quy tắc đường chéo cho $2$ đồng vị $A_1 < \overline{A} < A_2$:** Tỉ lệ số nguyên tử luôn là $\frac{a_1}{a_2} = \frac{A_2 - \overline{A}}{\overline{A} - A_1}$, bấm máy trong $5$ giây không cần khai triển!
> • **Ước lượng nhanh $Z$ khi $S \le 60$:** Lấy phần nguyên của $\frac{S}{3}$ làm cận trên của $Z$; với các nguyên tố nhẹ ($Z \le 20$) thì $N \approx Z$ hoặc $N = Z + 1$, nên $Z$ thường chính là $\lfloor S/3 \rfloor$.

> **[Bẫy & Sai lầm thường gặp]**
> • **Bẫy 1 — Nhầm điện tích hạt nhân và số đơn vị điện tích hạt nhân:** Nguyên tử ${}_{17}^{35}\text{Cl}$ có số đơn vị điện tích hạt nhân là $17$, còn điện tích hạt nhân là **$+17$** (hoặc $+17e$), tuyệt đối không ghi $+35$!
> • **Bẫy 2 — Nghĩ rằng tạo ion làm thay đổi hạt nhân:** Quá trình tạo cation/anion **chỉ làm thay đổi số electron lớp vỏ**; số proton $Z$ và số neutron $N$ luôn giữ nguyên!
> • **Bẫy 3 — Lấy trung bình cộng khi tính $\overline{A}$:** Không được lấy $\frac{A_1 + A_2}{2}$ nếu hai đồng vị không chiếm tỉ lệ $50\% : 50\%$.
> • **Bẫy 4 — Quên hệ số $1$ của ${}_1^1\text{H}$:** Protium ${}_1^1\text{H}$ là đồng vị duy nhất trong tự nhiên có hạt nhân **không chứa neutron** ($N = 0$), nên câu "Mọi hạt nhân nguyên tử đều chứa cả proton và neutron" là **SAI**.

> **[Ứng dụng thực tế]** Phổ khối lượng (MS) giúp xác định nguồn gốc nông sản, mật ong tự nhiên và phát hiện gian lận thực phẩm thông qua tỉ lệ đồng vị bền ${}^{13}\text{C}/{}^{12}\text{C}$. Trong khảo cổ học, đồng vị phóng xạ ${}^{14}\text{C}$ dùng để định tuổi cổ vật hữu cơ hàng chục nghìn năm; trong y học hạt nhân, đồng vị ${}^{131}\text{I}$ được dùng chẩn đoán và điều trị bệnh tuyến giáp.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 10)",
                "prompt_markdown": r"Phổ khối lượng (MS) của nguyên tố chlorine trong tự nhiên cho hai đỉnh ứng với hai đồng vị bền: ${}^{35}\text{Cl}$ ($75{,}77\%$) và ${}^{37}\text{Cl}$ ($24{,}23\%$). a) Tính nguyên tử khối trung bình $\overline{A}_{\text{Cl}}$. b) Tính phần trăm khối lượng của đồng vị ${}^{37}\text{Cl}$ trong phân tử perchloric acid $\text{HClO}_4$ (cho $\text{H} = 1,\; \text{O} = 16$).",
                "hint_markdown": r"Áp dụng $\overline{A} = \frac{a_1 A_1 + a_2 A_2}{100}$ cho câu a. Ở câu b, trong $1\text{ mol }\text{HClO}_4$ có $1\text{ mol}$ nguyên tử $\text{Cl}$, trong đó đồng vị ${}^{37}\text{Cl}$ chiếm $0{,}2423\text{ mol}$.",
                "solution_markdown": r"""- **a) Nguyên tử khối trung bình của chlorine:**
  $$\overline{A}_{\text{Cl}} = \frac{35 \cdot 75{,}77 + 37 \cdot 24{,}23}{100} = \frac{2651{,}95 + 896{,}51}{100} = 35{,}4846 \approx 35{,}48.$$
- **b) Phần trăm khối lượng của ${}^{37}\text{Cl}$ trong $\text{HClO}_4$:**
  - Phân tử khối trung bình của $\text{HClO}_4$: $\overline{M}_{\text{HClO}_4} = 1 + 35{,}48 + 4 \cdot 16 = 100{,}48\text{ (g/mol)}$.
  - Trong $1\text{ mol }\text{HClO}_4$ có $0{,}2423\text{ mol }$ đồng vị ${}^{37}\text{Cl}$, ứng với khối lượng $m({}^{37}\text{Cl}) = 0{,}2423 \cdot 37 = 8{,}9651\text{ g}$.
  - Vậy:
    $$\%m({}^{37}\text{Cl}) = \frac{8{,}9651}{100{,}48} \cdot 100\% \approx 8{,}92\%.$$""",
            },
            {
                "source_label": "Vận dụng · Bài 2 (Hóa 10)",
                "prompt_markdown": r"Một nguyên tử nguyên tố $\text{R}$ có tổng số hạt cơ bản ($p, n, e$) bằng $40$, trong đó số hạt mang điện nhiều hơn số hạt không mang điện là $12$. Xác định số proton ($Z$), số neutron ($N$), số khối ($A$) và viết kí hiệu nguyên tử của $\text{R}$.",
                "hint_markdown": r"Nguyên tử trung hòa điện có số $p =$ số $e = Z$, nên tổng số hạt mang điện là $2Z$ và số hạt không mang điện là $N$. Giải hệ hai phương trình bậc nhất theo $Z$ và $N$.",
                "solution_markdown": r"""- **Bước 1 — Lập hệ phương trình hạt cơ bản:**
  - Tổng số hạt: $2Z + N = 40 \quad (1)$.
  - Số hạt mang điện nhiều hơn không mang điện: $2Z - N = 12 \quad (2)$.
- **Bước 2 — Giải hệ $(1)$ và $(2)$:**
  - Cộng vế theo vế $(1)$ và $(2)$: $4Z = 52 \Rightarrow Z = 13$.
  - Thay $Z = 13$ vào $(1)$: $N = 40 - 2 \cdot 13 = 14$.
  - Số khối: $A = Z + N = 13 + 14 = 27$.
- **Bước 3 — Kết luận:** Với $Z = 13$, $\text{R}$ là nguyên tố aluminium ($\text{Al}$). Kí hiệu nguyên tử: ${}_{13}^{27}\text{Al}$.""",
            },
            {
                "source_label": "Vận dụng cao · Bài 3 (Hóa 10)",
                "prompt_markdown": r"Cation $\text{M}^{2+}$ có tổng số hạt cơ bản ($p, n, e$) là $80$, trong đó số hạt mang điện nhiều hơn số hạt không mang điện là $20$. Xác định $Z, N, A$ của nguyên tố $\text{M}$, viết kí hiệu nguyên tử $\text{M}$ và tính tổng số hạt cơ bản trong nguyên tử trung hòa $\text{M}$.",
                "hint_markdown": r"Ion $\text{M}^{2+}$ được tạo thành khi nguyên tử $\text{M}$ nhường $2$ electron nên số $p = Z$, số $n = N$, còn số $e = Z - 2$. Cẩn thận đừng quên trừ $2$ ở tổng hạt mang điện!",
                "solution_markdown": r"""- **Bước 1 — Biểu diễn số hạt trong ion $\text{M}^{2+}$:**
  - Số proton $= Z$, số neutron $= N$, số electron $= Z - 2$.
  - Tổng số hạt mang điện trong $\text{M}^{2+}$ là $Z + (Z - 2) = 2Z - 2$.
- **Bước 2 — Lập và giải hệ phương trình:**
  - Tổng số hạt trong $\text{M}^{2+}$: $(2Z - 2) + N = 80 \Rightarrow 2Z + N = 82 \quad (1)$.
  - Hiệu số hạt mang điện và không mang điện trong $\text{M}^{2+}$: $(2Z - 2) - N = 20 \Rightarrow 2Z - N = 22 \quad (2)$.
  - Cộng $(1)$ và $(2)$: $4Z = 104 \Rightarrow Z = 26$ (iron, $\text{Fe}$).
  - Suy ra $N = 82 - 2 \cdot 26 = 30 \Rightarrow A = Z + N = 26 + 30 = 56$.
- **Bước 3 — Kết luận:** Kí hiệu nguyên tử là ${}_{26}^{56}\text{Fe}$. Tổng số hạt cơ bản trong nguyên tử trung hòa $\text{Fe}$ là $2 \cdot 26 + 30 = 82$ hạt.""",
            },
        ],
        "quiz": [
            _mc(
                r"Hạt nhân của hầu hết các nguyên tử (trừ đồng vị ${}_1^1\text{H}$) được cấu tạo bởi những loại hạt cơ bản nào sau đây?",
                [
                    r"Proton và electron",
                    r"Neutron và electron",
                    r"Proton và neutron",
                    r"Proton, neutron và electron",
                ],
                2,
                r"Hạt nhân nguyên tử chứa proton và neutron; các electron chuyển động ở lớp vỏ nguyên tử.",
            ),
            _mc(
                r"Kí hiệu nguyên tử ${}_{19}^{39}\text{K}$ cho biết số proton, số neutron và số electron của nguyên tử potassium lần lượt là:",
                [
                    r"$19,\; 39,\; 19$",
                    r"$19,\; 20,\; 19$",
                    r"$20,\; 19,\; 20$",
                    r"$19,\; 20,\; 20$",
                ],
                1,
                r"Số $p =$ số $e = Z = 19$; số neutron $N = A - Z = 39 - 19 = 20$.",
            ),
            _mc(
                r"Các đồng vị của cùng một nguyên tố hóa học luôn có cùng đặc điểm nào sau đây?",
                [
                    r"Số khối $A$",
                    r"Số neutron $N$",
                    r"Số proton $Z$",
                    r"Khối lượng nguyên tử",
                ],
                2,
                r"Đồng vị là các nguyên tử có cùng số proton $Z$ (cùng điện tích hạt nhân) nhưng khác số neutron $N$.",
            ),
            _mc(
                r"Anion $\text{S}^{2-}$ (tạo từ nguyên tử ${}_{16}^{32}\text{S}$) có số electron và số neutron lần lượt là:",
                [
                    r"$16$ và $16$",
                    r"$14$ và $16$",
                    r"$18$ và $16$",
                    r"$18$ và $18$",
                ],
                2,
                r"Nguyên tử $\text{S}$ nhận thêm $2$ electron tạo $\text{S}^{2-}$ nên số $e = 16 + 2 = 18$; số $n = 32 - 16 = 16$ không đổi.",
            ),
            _tf(
                r"Xét hai nguyên tử chlorine có kí hiệu ${}_{17}^{35}\text{Cl}$ và ${}_{17}^{37}\text{Cl}$. Xác định tính đúng/sai của các phát biểu sau:",
                [
                    r"Hai nguyên tử trên là đồng vị của nhau và cùng thuộc nguyên tố hóa học chlorine.",
                    r"Hạt nhân của nguyên tử ${}_{17}^{37}\text{Cl}$ có $20$ neutron và mang điện tích hạt nhân $+37$.",
                    r"Tổng số hạt cơ bản ($p, n, e$) trong một nguyên tử ${}_{17}^{35}\text{Cl}$ bằng $52$.",
                    r"Khi nguyên tử ${}_{17}^{35}\text{Cl}$ nhận $1$ electron thành ion $\text{Cl}^-$, số proton trong hạt nhân tăng thêm $1$ đơn vị.",
                ],
                [True, False, True, False],
                r"a) Đúng | b) Sai (điện tích hạt nhân bằng $+17$, không phải $+37$) | c) Đúng ($17 + 17 + 18 = 52$) | d) Sai (quá trình tạo ion chỉ thay đổi số electron lớp vỏ, số proton giữ nguyên).",
            ),
            _sa(
                r"Trong tự nhiên, nguyên tố copper ($\text{Cu}$) có hai đồng vị bền ${}^{63}\text{Cu}$ và ${}^{65}\text{Cu}$ với nguyên tử khối trung bình $\overline{A}_{\text{Cu}} = 63{,}54$. Phần trăm số nguyên tử của đồng vị ${}^{63}\text{Cu}$ bằng bao nhiêu phần trăm?",
                ["73"],
                73.0,
                r"Giải $\frac{63x + 65(100 - x)}{100} = 63{,}54 \Rightarrow 2x = 146 \Rightarrow x = 73\%$.",
                unit="%",
            ),
            _sa(
                r"Trong tự nhiên, nguyên tố boron ($\text{B}$) gồm hai đồng vị bền ${}^{10}\text{B}$ chiếm $20\%$ và ${}^{11}\text{B}$ chiếm $80\%$ số nguyên tử. Tính nguyên tử khối trung bình của boron (theo đơn vị $\text{amu}$).",
                ["10.8", "10,8"],
                10.8,
                r"$\overline{A}_{\text{B}} = \frac{10 \cdot 20 + 11 \cdot 80}{100} = \frac{1080}{100} = 10{,}8\text{ amu}$.",
                unit="amu",
            ),
        ],
    },
    # =========================================================================
    # CHƯƠNG II: BẢNG TUẦN HOÀN CÁC NGUYÊN TỐ HÓA HỌC
    # =========================================================================
    {
        "id": "chem-10-kntt-1",
        "subject_id": "chemistry",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương II: Bảng tuần hoàn các nguyên tố hóa học",
        "title": "Cấu hình electron nguyên tử & Quy luật biến đổi tuần hoàn",
        "summary": "Orbital nguyên tử (AO), nguyên lí Pauli – vững bền – quy tắc Hund, viết cấu hình electron (Z ≤ 30), xác định vị trí trong bảng tuần hoàn và xu hướng biến đổi bán kính, độ âm điện, tính kim loại – phi kim, oxide – hydroxide.",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1002,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Hiểu khái niệm **orbital nguyên tử (AO)** và hình dạng AO $s, p$; vận dụng thành thạo **nguyên lí Pauli**, **nguyên lí vững bền** và **quy tắc Hund** để viết đúng cấu hình electron nguyên tử ($Z \le 30$, gồm hai ngoại lệ $\text{Cr}, \text{Cu}$) và ion; suy ra vị trí trong **Bảng tuần hoàn**, công thức oxide cao nhất – hợp chất khí với hydrogen và so sánh chính xác quy luật biến đổi tuần hoàn.

![Sơ đồ mức năng lượng AO, cấu hình electron và quy luật biến đổi tuần hoàn](/diagrams/chemistry/chem-10-kntt-1.svg)

### 2. Kiến thức cốt lõi & Bản chất hóa học

> **[Định nghĩa]** **Orbital nguyên tử (AO)** là khu vực không gian xung quanh hạt nhân mà tại đó xác suất có mặt (xác suất tìm thấy) electron là lớn nhất (khoảng $90\%$). AO $s$ có dạng **hình cầu**; phân lớp $p$ gồm $3$ AO ($p_x, p_y, p_z$) có dạng **hình số 8 nổi** định hướng theo ba trục tọa độ vuông góc.

#### 2.1. Phân bố electron theo lớp, phân lớp & Ba quy tắc vàng

- **Số AO và số electron tối đa:** Lớp thứ $n$ ($n \le 4$) có $n^2$ AO và chứa tối đa $2n^2$ electron. Các phân lớp $s, p, d, f$ lần lượt có $1, 3, 5, 7$ AO và chứa tối đa $2, 6, 10, 14$ electron.
- **Nguyên lí Pauli:** Trên $1$ AO chỉ có tối đa **$2$ electron** và hai electron này phải có chiều tự quay ngược nhau ($\uparrow\downarrow$).
- **Nguyên lí vững bền (Thứ tự mức năng lượng Klechkowski):** Electron điền vào các phân lớp theo chiều năng lượng tăng dần. Khi viết **cấu hình electron chuẩn**, ta sắp xếp lại theo thứ tự lớp $n$ tăng dần ($3d$ đứng trước $4s$).
- **Quy tắc Hund:** Trong cùng một phân lớp chưa bão hòa, các electron phân bố vào các AO sao cho **số electron độc thân là tối đa** và chúng có chiều tự quay giống nhau.

**Thứ tự mức năng lượng điền electron (Klechkowski):**
$$1s \to 2s \to 2p \to 3s \to 3p \to 4s \to 3d \to 4p \to 5s \dots$$

**Hai ngoại lệ bán bão hòa và bão hòa phân lớp $3d$:**
$$\text{Cr}\; (Z = 24): [\text{Ar}]3d^5 4s^1 \qquad;\qquad \text{Cu}\; (Z = 29): [\text{Ar}]3d^{10} 4s^1$$

#### 2.2. Cấu tạo Bảng tuần hoàn & Quy luật biến đổi tuần hoàn

- **Nguyên tắc sắp xếp:** Tăng dần điện tích hạt nhân $Z$; cùng số lớp electron xếp vào $1$ hàng (**chu kì**, $7$ chu kì); cùng số electron hóa trị xếp vào $1$ cột (**nhóm**, $8$ nhóm A gồm nguyên tố $s, p$ và $8$ nhóm B gồm nguyên tố $d, f$).
- **Xác định vị trí nhanh:** Số thứ tự ô $= Z$; số thứ tự chu kì $=$ số lớp electron; số thứ tự nhóm A $=$ số electron lớp ngoài cùng. Với nguyên tố nhóm B có dạng $(n-1)d^a ns^b$: tổng $a + b = 3 \text{–} 7 \Rightarrow$ nhóm $\text{IIIB–VIIB}$; $a + b = 8, 9, 10 \Rightarrow$ nhóm $\text{VIIIB}$; $a + b = 11 \Rightarrow \text{IB}$; $a + b = 12 \Rightarrow \text{IIB}$.

| Đại lượng / Tính chất (Nhóm A) | Trong 1 chu kì (trái $\to$ phải) | Trong 1 nhóm A (trên $\to$ dưới) | Bản chất nguyên nhân |
| :--- | :--- | :--- | :--- |
| **Bán kính nguyên tử ($R$)** | **Giảm dần** | **Tăng dần** | Cùng lớp nhưng $Z$ tăng hút e mạnh / Số lớp e tăng nhanh |
| **Độ âm điện ($\chi$)** | **Tăng dần** (lớn nhất $\text{F} = 3{,}98$) | **Giảm dần** | Khả năng hút electron về phía hạt nhân tăng / giảm |
| **Tính kim loại** | **Giảm dần** | **Tăng dần** (mạnh nhất $\text{Cs}, \text{Fr}$) | Khả năng nhường electron giảm / tăng |
| **Tính phi kim** | **Tăng dần** (mạnh nhất $\text{F}$) | **Giảm dần** | Khả năng nhận electron tăng / giảm |
| **Tính acid / base của oxide & hydroxide** | Tính **base giảm**, tính **acid tăng** | Tính **base tăng**, tính **acid giảm** | Theo sự chuyển dịch từ kim loại $\to$ lưỡng tính $\to$ phi kim |

| Nhóm A | IVA | VA | VIA | VIIA |
| :--- | :--- | :--- | :--- | :--- |
| **Hóa trị cao nhất với O ($n$)** | IV | V | VI | VII |
| **Oxide cao nhất** | $\text{RO}_2$ | $\text{R}_2\text{O}_5$ | $\text{RO}_3$ | $\text{R}_2\text{O}_7$ |
| **Hydroxide tương ứng** | $\text{H}_2\text{RO}_3$ | $\text{HRO}_3$ / $\text{H}_3\text{RO}_4$ | $\text{H}_2\text{RO}_4$ | $\text{HRO}_4$ |
| **Hợp chất khí với H ($8 - n$)** | $\text{RH}_4$ | $\text{RH}_3$ | $\text{H}_2\text{R}$ | $\text{HR}$ |

**Liên hệ hóa trị của phi kim nhóm IVA–VIIA:**
$$\text{Hóa trị cao nhất với O} + \text{Hóa trị với H} = 8$$

> **[Công thức trọng tâm]** Nguyên tắc tạo cation từ kim loại chuyển tiếp ($d$): luôn **tách electron ở phân lớp ngoài cùng $4s$ trước**, sau đó mới tách đến $3d$. Ví dụ: $\text{Fe}\; ([\text{Ar}]3d^6 4s^2) \to \text{Fe}^{2+}\; ([\text{Ar}]3d^6) \to \text{Fe}^{3+}\; ([\text{Ar}]3d^5)$.

### 3. Phân dạng bài tập & Phương pháp giải

1. **Dạng 1: Viết cấu hình electron, đếm electron độc thân và xác định vị trí.**
   - *Bước 1:* Điền electron theo thứ tự mức năng lượng đến tổng bằng $Z$; đổi lại thứ tự $3d$ trước $4s$ (nhớ kiểm tra ngoại lệ $Z = 24, 29$).
   - *Bước 2:* Biểu diễn phân lớp ngoài cùng bằng ô lượng tử theo quy tắc Hund để đếm chính xác số electron độc thân.
2. **Dạng 2: Xác định nguyên tố từ phần trăm khối lượng trong oxide cao nhất / hợp chất khí với H.**
   - *Bước 1:* Dựa vào nhóm A (hoặc công thức $\text{RH}_{8-n}$) để suy ra công thức oxide cao nhất $\text{R}_2\text{O}_n$ (rút gọn nếu $n$ chẵn).
   - *Bước 2:* Lập tỉ lệ khối lượng $\%m_{\text{O}} = \frac{16n}{2M_R + 16n} \cdot 100\%$ hoặc tỉ lệ $\%m_{\text{R}}/\%m_{\text{H}}$, giải tìm $M_R$ và tra tên nguyên tố.
3. **Dạng 3: Tìm hai nguyên tố ở vị trí kề nhau (cùng chu kì hoặc cùng nhóm A).**
   - *Bước 1:* Cùng chu kì đứng kế tiếp: $Z_Y - Z_X = 1$. Cùng nhóm A thuộc hai chu kì liên tiếp: $Z_Y - Z_X = 8$ (thường gặp nhất; hoặc $18$ ở chu kì lớn, $2$ với chu kì 1–2).
   - *Bước 2:* Giải hệ với tổng $Z_X + Z_Y$ đề cho, rồi đối chiếu lại cấu hình electron để kiểm tra hai nguyên tố có thật sự thỏa vị trí hay không.

> **[Ví dụ minh họa]** Nguyên tố $\text{X}$ có $Z = 15$. Xác định vị trí của $\text{X}$, số electron độc thân và công thức oxide cao nhất, hợp chất khí với hydrogen của $\text{X}$.
> • **Bước 1:** Cấu hình electron: $1s^2 2s^2 2p^6 3s^2 3p^3$ (có $3$ lớp, $5$ e lớp ngoài cùng, phân lớp $3p^3$ có $3$ e độc thân theo quy tắc Hund).
> • **Bước 2:** Vị trí: ô $15$, chu kì $3$, nhóm $\text{VA}$ (phosphorus, $\text{P}$).
> • **Bước 3:** Oxide cao nhất $\text{P}_2\text{O}_5$, hydroxide tương ứng $\text{H}_3\text{PO}_4$, hợp chất khí với hydrogen là $\text{PH}_3$.

### 4. Mẹo giải nhanh, Bẫy đề thi & Ứng dụng thực tế

> **[Mẹo giải nhanh]**
> • **Nhớ nhanh số hiệu khí hiếm đầu mỗi hàng:** $\text{He}\;(2),\; \text{Ne}\;(10),\; \text{Ar}\;(18),\; \text{Kr}\;(36)$ — chỉ cần trừ đi mốc khí hiếm gần nhất là viết ngay cấu hình thu gọn trong $3$ giây!
> • **Tỉ lệ phần trăm quen thuộc của phi kim:** $\%m_{\text{O}}$ trong $\text{SO}_3$ là $60\%$; trong $\text{CO}_2$ là $72{,}73\%$; $\%m_{\text{H}}$ trong $\text{CH}_4$ là $25\%$, trong $\text{NH}_3$ là $17{,}65\%$.

> **[Bẫy & Sai lầm thường gặp]**
> • **Bẫy 1 — Rút nhầm electron ở $3d$ trước $4s$ khi tạo ion $\text{Fe}^{2+}$:** Nhiều học sinh viết $\text{Fe}^{2+}$ là $[\text{Ar}]3d^4 4s^2$ — sai hoàn toàn! Phải rút $2$ electron lớp ngoài cùng $4s$ trước để được $[\text{Ar}]3d^6$.
> • **Bẫy 2 — Nhầm nhóm của nguyên tố họ $d$ thành nhóm A:** Thấy $\text{Fe}$ ($[\text{Ar}]3d^6 4s^2$) có $2$ e lớp ngoài cùng liền kết luận nhóm $\text{IIA}$ là sai! Electron cuối điền vào $3d$ nên là nguyên tố họ $d$, thuộc nhóm $\text{VIIIB}$.
> • **Bẫy 3 — Đếm sai số electron độc thân của $p^4, p^5$ hoặc $d^6$:** Phân lớp $3p^5$ có $3$ AO gồm $2$ cặp ghép đôi và chỉ **$1$ electron độc thân**; $3d^6$ có $5$ AO gồm $1$ cặp ghép đôi và **$4$ electron độc thân**.
> • **Bẫy 4 — Quên fluorine không có oxide hóa trị VII:** Tuy $\text{F}$ thuộc nhóm VIIA nhưng $\chi_{\text{F}}$ lớn nhất nên không có hợp chất oxide hóa trị cao nhất $\text{F}_2\text{O}_7$.

> **[Ứng dụng thực tế]** Bảng tuần hoàn giúp các nhà khoa học dự đoán tính chất của nguyên tố chưa phát hiện và thiết kế vật liệu bán dẫn hiện đại: silicon ($\text{Si}$, nhóm IVA) pha tạp boron ($\text{B}$, nhóm IIIA) tạo bán dẫn loại $p$ và pha tạp phosphorus ($\text{P}$, nhóm VA) tạo bán dẫn loại $n$ — nền tảng chế tạo mọi vi mạch máy tính và pin mặt trời.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 10)",
                "prompt_markdown": r"Viết cấu hình electron đầy đủ và thu gọn của nguyên tử $\text{Fe}\; (Z = 26)$, $\text{Cr}\; (Z = 24)$ và hai ion $\text{Fe}^{2+}, \text{Fe}^{3+}$. Cho biết số electron độc thân ở trạng thái cơ bản của $\text{Fe}$ và vị trí của $\text{Fe}$ trong Bảng tuần hoàn.",
                "hint_markdown": r"Điền theo thứ tự Klechkowski ($4s$ trước $3d$) rồi sắp xếp lại theo lớp ($3d$ trước $4s$). Lưu ý ngoại lệ bán bão hòa $3d^5 4s^1$ của $\text{Cr}$ và nguyên tắc nhường electron từ $4s$ trước khi tạo ion dương kim loại chuyển tiếp.",
                "solution_markdown": r"""- **Nguyên tử $\text{Fe}\; (Z = 26)$:**
  - Cấu hình đầy đủ: $1s^2 2s^2 2p^6 3s^2 3p^6 3d^6 4s^2$; dạng thu gọn: $[\text{Ar}]3d^6 4s^2$.
  - Phân lớp $3d^6$ gồm $5$ AO có $1$ cặp ghép đôi và **$4$ electron độc thân** (quy tắc Hund).
  - Vị trí: ô $26$, chu kì $4$ ($4$ lớp e), nhóm $\text{VIIIB}$ (nguyên tố họ $d$, tổng $6 + 2 = 8$).
- **Nguyên tử $\text{Cr}\; (Z = 24)$:**
  - Do trạng thái bán bão hòa $3d^5$ bền vững hơn $3d^4 4s^2$, cấu hình đúng là $1s^2 2s^2 2p^6 3s^2 3p^6 3d^5 4s^1$ (hay $[\text{Ar}]3d^5 4s^1$).
- **Các ion của iron (nhường e lớp $4s$ trước):**
  - $\text{Fe}^{2+}$: $[\text{Ar}]3d^6$ (nhường $2$ e ở $4s$).
  - $\text{Fe}^{3+}$: $[\text{Ar}]3d^5$ (nhường $2$ e ở $4s$ và $1$ e ở $3d$, đạt bán bão hòa bền).""",
            },
            {
                "source_label": "Vận dụng · Bài 2 (Hóa 10)",
                "prompt_markdown": r"Nguyên tố $\text{R}$ thuộc nhóm $\text{VIA}$ trong Bảng tuần hoàn. Trong oxide cao nhất của $\text{R}$, nguyên tố oxygen chiếm $60\%$ về khối lượng. Xác định nguyên tố $\text{R}$, viết công thức hydroxide ứng với oxide cao nhất và công thức hợp chất khí với hydrogen của $\text{R}$.",
                "hint_markdown": r"Nhóm VIA có hóa trị cao nhất với oxygen bằng VI nên oxide cao nhất là $\text{RO}_3$. Lập phương trình $\%m_{\text{O}} = \frac{48}{M_R + 48} = 0{,}6$ để tìm $M_R$.",
                "solution_markdown": r"""- **Bước 1 — Lập công thức oxide cao nhất:**
  Vì $\text{R}$ thuộc nhóm $\text{VIA}$ nên hóa trị cao nhất với oxygen là $\text{VI}$, công thức oxide cao nhất là $\text{RO}_3$.
- **Bước 2 — Tính nguyên tử khối $M_R$:**
  $$\%m_{\text{O}} = \frac{3 \cdot 16}{M_R + 3 \cdot 16} = 0{,}6 \;\Longrightarrow\; \frac{48}{M_R + 48} = 0{,}6$$
  $$\Longrightarrow 48 = 0{,}6 M_R + 28{,}8 \;\Longrightarrow\; 0{,}6 M_R = 19{,}2 \;\Longrightarrow\; M_R = 32.$$
- **Bước 3 — Kết luận:** $\text{R}$ là nguyên tố **sulfur ($\text{S}$)**.
  - Oxide cao nhất: $\text{SO}_3$; hydroxide tương ứng: $\text{H}_2\text{SO}_4$ (sulfuric acid, acid mạnh).
  - Hóa trị với hydrogen là $8 - 6 = 2 \Rightarrow$ hợp chất khí với hydrogen: $\text{H}_2\text{S}$.""",
            },
            {
                "source_label": "Vận dụng cao · Bài 3 (Hóa 10)",
                "prompt_markdown": r"Hai nguyên tố $\text{X}$ và $\text{Y}$ đứng kế tiếp nhau trong cùng một chu kì của Bảng tuần hoàn ($Z_X < Z_Y$), có tổng số đơn vị điện tích hạt nhân $Z_X + Z_Y = 25$. a) Xác định $\text{X}, \text{Y}$ và viết cấu hình electron của chúng. b) Sắp xếp $\text{Na}\; (Z = 11)$, $\text{X}$, $\text{Y}$ theo chiều giảm dần bán kính nguyên tử, tăng dần độ âm điện và giảm dần tính base của các hydroxide tương ứng.",
                "hint_markdown": r"Hai nguyên tố đứng kế tiếp trong cùng chu kì có $Z_Y - Z_X = 1$. Sau khi tìm được $Z_X, Z_Y$, nhận xét cả ba nguyên tố đều thuộc chu kì 3 để áp dụng quy luật biến đổi từ trái sang phải.",
                "solution_markdown": r"""- **a) Xác định $\text{X}$ và $\text{Y}$:**
  - Ta có hệ phương trình: $Z_X + Z_Y = 25$ và $Z_Y - Z_X = 1$.
  - Giải hệ thu được $Z_X = 12$ (magnesium, $\text{Mg}$) và $Z_Y = 13$ (aluminium, $\text{Al}$).
  - Cấu hình electron:
    - $\text{Mg}\; (Z = 12): 1s^2 2s^2 2p^6 3s^2$ (chu kì $3$, nhóm $\text{IIA}$).
    - $\text{Al}\; (Z = 13): 1s^2 2s^2 2p^6 3s^2 3p^1$ (chu kì $3$, nhóm $\text{IIIA}$).
- **b) So sánh tính chất trong cùng chu kì $3$ ($\text{Na} \to \text{Mg} \to \text{Al}$):**
  - Đi từ trái sang phải trong cùng chu kì, số lớp electron không đổi ($3$ lớp) nhưng điện tích hạt nhân tăng từ $+11$ đến $+13$ hút lớp vỏ mạnh hơn:
  - **Bán kính nguyên tử giảm dần:** $R_{\text{Na}} > R_{\text{Mg}} > R_{\text{Al}}$.
  - **Độ âm điện tăng dần:** $\chi_{\text{Na}} < \chi_{\text{Mg}} < \chi_{\text{Al}}$.
  - **Tính base của hydroxide giảm dần:** $\text{NaOH}$ (base mạnh) $> \text{Mg(OH)}_2$ (base yếu) $> \text{Al(OH)}_3$ (hydroxide lưỡng tính).""",
            },
        ],
        "quiz": [
            _mc(
                r"Cấu hình electron đúng ở trạng thái cơ bản của nguyên tử chromium ($\text{Cr},\; Z = 24$) là:",
                [
                    r"$[\text{Ar}]3d^4 4s^2$",
                    r"$[\text{Ar}]3d^5 4s^1$",
                    r"$[\text{Ar}]3d^6$",
                    r"$[\text{Ar}]4s^2 3d^4$",
                ],
                1,
                r"Chromium có ngoại lệ bán bão hòa phân lớp $3d$: $1$ electron chuyển từ $4s$ sang $3d$ tạo cấu hình bền $[\text{Ar}]3d^5 4s^1$.",
            ),
            _mc(
                r"Nguyên tử nguyên tố $\text{X}$ có cấu hình electron $1s^2 2s^2 2p^6 3s^2 3p^4$. Vị trí của $\text{X}$ trong Bảng tuần hoàn là:",
                [
                    r"Ô $16$, chu kì $3$, nhóm $\text{IVA}$",
                    r"Ô $16$, chu kì $3$, nhóm $\text{VIA}$",
                    r"Ô $14$, chu kì $3$, nhóm $\text{IVA}$",
                    r"Ô $16$, chu kì $4$, nhóm $\text{VIB}$",
                ],
                1,
                r"Tổng $16$ e $\Rightarrow$ ô $16$; có $3$ lớp e $\Rightarrow$ chu kì $3$; nguyên tố họ $p$ có $2 + 4 = 6$ e lớp ngoài cùng $\Rightarrow$ nhóm $\text{VIA}$.",
            ),
            _mc(
                r"Dãy nguyên tố nào sau đây được sắp xếp theo chiều **giảm dần** bán kính nguyên tử?",
                [
                    r"$\text{Si},\; \text{Al},\; \text{Mg},\; \text{Na}$",
                    r"$\text{Na},\; \text{Mg},\; \text{Al},\; \text{Si}$",
                    r"$\text{F},\; \text{Cl},\; \text{Br},\; \text{I}$",
                    r"$\text{Li},\; \text{Na},\; \text{K},\; \text{Rb}$",
                ],
                1,
                r"$\text{Na}, \text{Mg}, \text{Al}, \text{Si}$ cùng thuộc chu kì $3$; đi từ trái sang phải $Z$ tăng nên bán kính nguyên tử giảm dần.",
            ),
            _mc(
                r"Oxide cao nhất của nguyên tố $\text{R}$ có công thức là $\text{R}_2\text{O}_5$. Công thức hợp chất khí với hydrogen của $\text{R}$ là:",
                [r"$\text{RH}_5$", r"$\text{RH}_4$", r"$\text{RH}_3$", r"$\text{H}_2\text{R}$"],
                2,
                r"$\text{R}_2\text{O}_5$ cho biết hóa trị cao nhất với O là $5$ (nhóm $\text{VA}$) $\Rightarrow$ hóa trị với H là $8 - 5 = 3 \Rightarrow \text{RH}_3$.",
            ),
            _tf(
                r"Xét hai nguyên tố fluorine ($\text{F},\; Z = 9$) và chlorine ($\text{Cl},\; Z = 17$) trong Bảng tuần hoàn. Xác định tính đúng/sai của các phát biểu sau:",
                [
                    r"Cả $\text{F}$ và $\text{Cl}$ đều có $7$ electron lớp ngoài cùng nên cùng thuộc nhóm $\text{VIIA}$.",
                    r"Ở trạng thái cơ bản, nguyên tử $\text{Cl}$ có $3$ electron độc thân.",
                    r"Bán kính nguyên tử của $\text{Cl}$ lớn hơn bán kính nguyên tử của $\text{F}$.",
                    r"Độ âm điện và tính phi kim của $\text{F}$ lớn hơn của $\text{Cl}$.",
                ],
                [True, False, True, True],
                r"a) Đúng | b) Sai (phân lớp $3p^5$ chỉ có $1$ electron độc thân) | c) Đúng ($\text{Cl}$ có $3$ lớp e $> \text{F}$ có $2$ lớp e) | d) Đúng (trong nhóm A từ trên xuống dưới độ âm điện và tính phi kim giảm).",
            ),
            _sa(
                r"Ở trạng thái cơ bản, nguyên tử iron ($\text{Fe},\; Z = 26$) có bao nhiêu electron độc thân?",
                ["4"],
                4.0,
                r"Cấu hình của $\text{Fe}$ là $[\text{Ar}]3d^6 4s^2$; phân lớp $3d^6$ có $5$ AO gồm $1$ cặp ghép đôi và $4$ electron độc thân.",
                unit="electron",
            ),
            _sa(
                r"Oxide cao nhất của nguyên tố phi kim $\text{X}$ có công thức $\text{XO}_2$. Trong hợp chất khí với hydrogen của $\text{X}$, nguyên tố hydrogen chiếm $25\%$ về khối lượng. Nguyên tử khối của $\text{X}$ bằng bao nhiêu ($\text{amu}$)?",
                ["12"],
                12.0,
                r"$\text{XO}_2 \Rightarrow \text{X}$ thuộc nhóm $\text{IVA} \Rightarrow$ hợp chất khí $\text{XH}_4$. Ta có $\frac{4}{M_X + 4} = 0{,}25 \Rightarrow M_X = 12$ (carbon).",
                unit="amu",
            ),
        ],
    },
    # =========================================================================
    # CHƯƠNG III: LIÊN KẾT HÓA HỌC
    # =========================================================================
    {
        "id": "chem-10-kntt-2",
        "subject_id": "chemistry",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương III: Liên kết hóa học",
        "title": "Quy tắc Octet, Liên kết ion, Cộng hóa trị & Liên kết Hydrogen – Van der Waals",
        "summary": "Quy tắc Octet và ngoại lệ, liên kết ion và mạng tinh thể, liên kết cộng hóa trị (công thức Lewis, cho – nhận, xen phủ σ/π, năng lượng liên kết Eb), phân loại theo Δχ, liên kết hydrogen và tương tác Van der Waals.",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1003,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Vận dụng **quy tắc Octet** để giải thích sự hình thành **liên kết ion** và **liên kết cộng hóa trị**; viết đúng công thức Lewis, nhận diện **liên kết cho – nhận**, phân loại liên kết theo hiệu độ âm điện $\Delta\chi$, đếm chính xác liên kết **$\sigma$ và $\pi$**; giải thích sự biến đổi nhiệt độ sôi, độ tan nhờ **liên kết hydrogen** và **tương tác Van der Waals**.

![Sơ đồ liên kết ion, cộng hóa trị σ-π, liên kết hydrogen và tương tác Van der Waals](/diagrams/chemistry/chem-10-kntt-2.svg)

### 2. Kiến thức cốt lõi & Bản chất hóa học

> **[Định nghĩa]** **Quy tắc Octet (bát tử):** Khi hình thành liên kết hóa học, nguyên tử các nguyên tố nhóm A có xu hướng nhường, nhận hoặc góp chung electron để đạt lớp vỏ ngoài cùng bền vững gồm **$8$ electron** như khí hiếm gần nhất (riêng $\text{H, Li, Be}$ hướng tới $2$ electron như $\text{He}$). Một số ngoại lệ không tuân theo Octet như $\text{NO}$ (lẻ e), $\text{BF}_3$ ($6$ e), $\text{PCl}_5$ ($10$ e), $\text{SF}_6$ ($12$ e).

#### 2.1. Liên kết ion & Liên kết cộng hóa trị

- **Liên kết ion:** Là lực hút tĩnh điện giữa các ion mang điện tích trái dấu (cation kim loại điển hình và anion phi kim điển hình, ví dụ $\text{Na}^+$ và $\text{Cl}^-$). Hợp chất ion tạo **tinh thể ion** bền vững, cứng nhưng giòn, nhiệt độ nóng chảy – nhiệt độ sôi rất cao ($t_{\text{nc}}(\text{NaCl}) = 801^\circ\text{C}$), **dẫn điện khi nóng chảy hoặc tan trong nước** (không dẫn điện ở trạng thái rắn).
- **Liên kết cộng hóa trị:** Hình thành bằng một hay nhiều **cặp electron dùng chung**.
  - **Liên kết cho – nhận ($\text{A} \to \text{B}$):** Là trường hợp đặc biệt của liên kết cộng hóa trị mà cặp electron dùng chung **chỉ do một nguyên tử đóng góp** (nguyên tử cho còn cặp e riêng, nguyên tử nhận còn orbital trống), ví dụ: $\text{NH}_3 + \text{H}^+ \to \text{NH}_4^+$, $\text{H}_3\text{O}^+$, $\text{HNO}_3$, $\text{CO}$.
  - **Sự xen phủ orbital:** **Xen phủ trục** tạo **liên kết $\sigma$** (bền vững); **xen phủ bên** tạo **liên kết $\pi$** (kém bền hơn, dễ đứt gãy trong phản ứng cộng).
  - **Năng lượng liên kết ($E_b$, $\text{kJ/mol}$):** Năng lượng cần để phá vỡ $1\text{ mol}$ liên kết ở thể khí thành các nguyên tử khí; $E_b$ càng lớn thì liên kết càng bền (như $\text{N}\equiv\text{N}$ có $E_b = 945\text{ kJ/mol}$).

**Hiệu độ âm điện phân loại liên kết hóa học:**
$$\Delta\chi = \lvert \chi_B - \chi_A \rvert$$

| Giá trị $\Delta\chi = \lvert \chi_B - \chi_A \rvert$ | Loại liên kết hóa học | Ví dụ điển hình | Tính chất nổi bật |
| :--- | :--- | :--- | :--- |
| $0 \le \Delta\chi < 0{,}4$ | Cộng hóa trị **không phân cực** | $\text{H}_2,\; \text{Cl}_2,\; \text{N}_2,\; \text{CH}_4$ | Cặp e chung nằm giữa hoặc lệch không đáng kể |
| $0{,}4 \le \Delta\chi < 1{,}7$ | Cộng hóa trị **phân cực** | $\text{HCl},\; \text{H}_2\text{O},\; \text{NH}_3,\; \text{CO}_2$ | Cặp e chung lệch về phía nguyên tử có $\chi$ lớn hơn |
| $\Delta\chi \ge 1{,}7$ | **Liên kết ion** | $\text{NaCl},\; \text{K}_2\text{O},\; \text{MgCl}_2,\; \text{CaF}_2$ | Tinh thể rắn, $t_{\text{nc}}$ rất cao, dẫn điện khi tan/nóng chảy |

**Quy tắc đếm liên kết $\sigma$ và $\pi$ theo bội liên kết:**
$$\text{Liên kết đơn} = 1\sigma \quad;\quad \text{Liên kết đôi} = 1\sigma + 1\pi \quad;\quad \text{Liên kết ba} = 1\sigma + 2\pi$$

#### 2.2. Liên kết Hydrogen & Tương tác Van der Waals

- **Liên kết hydrogen ($\text{X}^{\delta-}-\text{H}^{\delta+}\cdots\text{Y}^{\delta-}$):** Là lực hút tĩnh điện yếu hình thành giữa nguyên tử $\text{H}$ đã liên kết cộng hóa trị với nguyên tử có độ âm điện lớn, bán kính nhỏ (**$\text{F, O, N}$**) và một nguyên tử có độ âm điện lớn (**$\text{F, O, N}$**) còn cặp electron hóa trị riêng ở phân tử khác (hoặc cùng phân tử).
- **Tương tác Van der Waals:** Là lực hút tĩnh điện yếu giữa các lưỡng cực tạm thời – cảm ứng, tồn tại giữa **mọi phân tử** (kể cả khí hiếm và phân tử không phân cực). Tương tác Van der Waals **tăng khi phân tử khối ($M$) và số electron trong phân tử tăng**.

| Loại tương tác liên phân tử | Điều kiện hình thành | Độ bền tương đối | Hệ quả vật lí điển hình |
| :--- | :--- | :--- | :--- |
| **Liên kết hydrogen** | Có $\text{H}$ gắn với $\text{F, O, N}$ và $\text{F, O, N}$ còn cặp e riêng | Mạnh hơn Van der Waals (nhưng yếu hơn nhiều so với liên kết CHT) | Tăng vọt $t_{\text{sôi}}$ của $\text{H}_2\text{O}, \text{HF}, \text{NH}_3$; $\text{C}_2\text{H}_5\text{OH}$ tan vô hạn trong nước; nước đá nổi trên nước lỏng |
| **Tương tác Van der Waals** | Có mặt giữa **mọi** phân tử trung hòa | Yếu nhất trong các loại liên kết/tương tác | Giải thích $t_{\text{sôi}}$ tăng dần theo $M$: $\text{F}_2 < \text{Cl}_2 < \text{Br}_2 < \text{I}_2$ và $\text{He} < \text{Ne} < \text{Ar} < \text{Kr}$ |

> **[Công thức trọng tâm]** So sánh thứ tự độ bền trung bình: **Liên kết ion / Cộng hóa trị** ($150\text{–}950\text{ kJ/mol}$) $\gg$ **Liên kết hydrogen** ($10\text{–}40\text{ kJ/mol}$) $>$ **Tương tác Van der Waals** ($1\text{–}10\text{ kJ/mol}$). Trong phân tử hữu cơ mạch hở gồm $N_{\text{nguyên tử}}$ nguyên tử, tổng số liên kết $\sigma$ luôn bằng **$N_{\text{nguyên tử}} - 1$**!

### 3. Phân dạng bài tập & Phương pháp giải

1. **Dạng 1: Phân loại liên kết theo $\Delta\chi$ và viết công thức Lewis.**
   - *Bước 1:* Tính $\Delta\chi = \lvert \chi_B - \chi_A \rvert$ và đối chiếu $3$ mốc $0{,}4$ và $1{,}7$ (lưu ý ngoại lệ $\text{HF}$ có $\Delta\chi = 1{,}78$ nhưng vẫn là cộng hóa trị phân cực mạnh).
   - *Bước 2:* Viết công thức Lewis: tính tổng số electron hóa trị, ghép cặp tạo khung liên kết sao cho mỗi nguyên tử thỏa Octet, thay cặp e chung bằng gạch nối và **giữ nguyên các chấm biểu diễn cặp e chưa liên kết**.
2. **Dạng 2: Đếm tổng số liên kết $\sigma$ và $\pi$ trong phân tử.**
   - *Bước 1:* Triển khai đầy đủ công thức cấu tạo (tách rõ mọi liên kết $\text{C}-\text{H}$, $\text{C=C}$, $\text{C}\equiv\text{C}$, $\text{C=O}$).
   - *Bước 2:* Đếm mỗi liên kết đơn là $1\sigma$, mỗi liên kết đôi là $1\sigma + 1\pi$, mỗi liên kết ba là $1\sigma + 2\pi$ rồi cộng dồn.
3. **Dạng 3: So sánh nhiệt độ sôi, độ tan bằng liên kết hydrogen và Van der Waals.**
   - *Bước 1:* Kiểm tra trước xem phân tử nào tạo được **liên kết hydrogen** (có nhóm $-\text{OH}, -\text{NH}_2, \text{HF}, \text{H}_2\text{O}$) — chất có liên kết hydrogen luôn có $t_{\text{sôi}}$ cao vượt trội so với chất không có cùng phân tử khối.
   - *Bước 2:* Với các chất cùng không có liên kết hydrogen, chất nào có $M$ lớn hơn (nhiều electron hơn) sẽ có tương tác Van der Waals mạnh hơn $\Rightarrow t_{\text{sôi}}$ cao hơn.

> **[Ví dụ minh họa]** Xác định số liên kết $\sigma$, số liên kết $\pi$ và loại liên kết trong phân tử carbon dioxide ($\text{CO}_2$, biết $\chi_{\text{C}} = 2{,}55,\; \chi_{\text{O}} = 3{,}44$).
> • **Bước 1:** Công thức cấu tạo là $\text{O=C=O}$ gồm $2$ liên kết đôi $\text{C=O}$, nên tổng có **$2$ liên kết $\sigma$** và **$2$ liên kết $\pi$**.
> • **Bước 2:** $\Delta\chi = \lvert 3{,}44 - 2{,}55 \rvert = 0{,}89 \in [0{,}4; 1{,}7) \Rightarrow$ mỗi liên kết $\text{C=O}$ là **cộng hóa trị phân cực**.
> • **Bước 3:** Vì phân tử $\text{CO}_2$ có cấu tạo đường thẳng đối xứng nên hai vectơ lưỡng cực triệt tiêu nhau $\Rightarrow$ toàn bộ phân tử $\text{CO}_2$ **không phân cực**.

### 4. Mẹo giải nhanh, Bẫy đề thi & Ứng dụng thực tế

> **[Mẹo giải nhanh]**
> • **Câu thần chú nhận diện liên kết hydrogen:** Chỉ cần nhớ bộ ba nguyên tố **"F–O–N"** (Fluorine – Oxygen – Nitrogen): phân tử phải có nguyên tử $\text{H}$ gắn **trực tiếp** vào $\text{F}, \text{O}$ hoặc $\text{N}$ thì mới tự tạo liên kết hydrogen giữa các phân tử cùng loại!
> • **Đếm siêu tốc liên kết $\sigma$ trong hydrocarbon mạch hở $\text{C}_x\text{H}_y$:** Số liên kết $\sigma = x + y - 1$ (bất kể có bao nhiêu nối đôi hay nối ba!).

> **[Bẫy & Sai lầm thường gặp]**
> • **Bẫy 1 — Thấy phân tử có $\text{O}$ và $\text{H}$ liền kết luận có liên kết hydrogen:** Dimethyl ether ($\text{CH}_3-\text{O}-\text{CH}_3$) có cả $\text{O}$ và $\text{H}$ nhưng $\text{H}$ chỉ gắn vào $\text{C}$ chứ **không gắn trực tiếp vào $\text{O}$**, nên không tạo được liên kết hydrogen giữa các phân tử cùng loại (do đó $t_{\text{sôi}} = -24^\circ\text{C}$, thấp hơn hẳn ethanol $\text{C}_2\text{H}_5\text{OH}$ có $t_{\text{sôi}} = 78{,}3^\circ\text{C}$!).
> • **Bẫy 2 — Nhầm lẫn phân cực của liên kết với phân cực của cả phân tử:** Liên kết $\text{C=O}$ trong $\text{CO}_2$ hay $\text{C}-\text{Cl}$ trong $\text{CCl}_4$ là liên kết phân cực, nhưng do hình học đối xứng nên toàn phân tử $\text{CO}_2, \text{CCl}_4$ lại **không phân cực**.
> • **Bẫy 3 — Cho rằng hợp chất ion dẫn điện ở trạng thái rắn:** Trong tinh thể rắn $\text{NaCl}$, các ion $\text{Na}^+$ và $\text{Cl}^-$ bị cố định tại nút mạng nên **không dẫn điện**; chúng chỉ dẫn điện khi nóng chảy hoặc hòa tan vào nước.
> • **Bẫy 4 — Quên giữ cặp electron riêng khi viết công thức Lewis:** Công thức Lewis khác công thức cấu tạo ở chỗ bắt buộc phải chấm đủ các cặp electron chưa liên kết quanh nguyên tử (như $2$ cặp trên $\text{O}$ trong $\text{H}_2\text{O}$).

> **[Ứng dụng thực tế]** Liên kết hydrogen giữ hai mạch xoắn kép **DNA** gắn kết bền vững nhưng vẫn đủ linh hoạt để tách mạch khi nhân đôi tế bào; đồng thời giúp **nước đá nhẹ hơn nước lỏng** tạo lớp băng nổi cách nhiệt bảo vệ hệ sinh thái thủy sinh vào mùa đông. Tương tác Van der Waals giúp con **thằn lằn (tắc kè)** bám chắc trên bề mặt kính thẳng đứng nhờ hàng triệu lông nano dưới bàn chân.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 10)",
                "prompt_markdown": r"Cho giá trị độ âm điện: $\chi(\text{H}) = 2{,}20$, $\chi(\text{C}) = 2{,}55$, $\chi(\text{N}) = 3{,}04$, $\chi(\text{Cl}) = 3{,}16$, $\chi(\text{Na}) = 0{,}93$, $\chi(\text{Mg}) = 1{,}31$. Tính hiệu độ âm điện $\Delta\chi$ và phân loại liên kết trong các phân tử: $\text{CH}_4$, $\text{NH}_3$, $\text{HCl}$, $\text{NaCl}$ và $\text{MgCl}_2$.",
                "hint_markdown": r"Tính $\Delta\chi = \lvert \chi_B - \chi_A \rvert$ cho từng cặp nguyên tố tạo liên kết, sau đó đối chiếu với các khoảng $[0; 0{,}4)$, $[0{,}4; 1{,}7)$ và $\ge 1{,}7$.",
                "solution_markdown": r"""- **$\text{CH}_4$ (liên kết $\text{C}-\text{H}$):** $\Delta\chi = \lvert 2{,}55 - 2{,}20 \rvert = 0{,}35 < 0{,}4 \Rightarrow$ **liên kết cộng hóa trị không phân cực**.
- **$\text{NH}_3$ (liên kết $\text{N}-\text{H}$):** $\Delta\chi = \lvert 3{,}04 - 2{,}20 \rvert = 0{,}84 \in [0{,}4; 1{,}7) \Rightarrow$ **liên kết cộng hóa trị phân cực**.
- **$\text{HCl}$ (liên kết $\text{H}-\text{Cl}$):** $\Delta\chi = \lvert 3{,}16 - 2{,}20 \rvert = 0{,}96 \in [0{,}4; 1{,}7) \Rightarrow$ **liên kết cộng hóa trị phân cực**.
- **$\text{NaCl}$:** $\Delta\chi = \lvert 3{,}16 - 0{,}93 \rvert = 2{,}23 \ge 1{,}7 \Rightarrow$ **liên kết ion**.
- **$\text{MgCl}_2$:** $\Delta\chi = \lvert 3{,}16 - 1{,}31 \rvert = 1{,}85 \ge 1{,}7 \Rightarrow$ **liên kết ion**.""",
            },
            {
                "source_label": "Vận dụng · Bài 2 (Hóa 10)",
                "prompt_markdown": r"Viết công thức cấu tạo và xác định tổng số liên kết $\sigma$, số liên kết $\pi$ trong mỗi phân tử sau: $\text{CO}_2$, $\text{N}_2$, ethylene ($\text{C}_2\text{H}_4$) và acetylene ($\text{C}_2\text{H}_2$). Giải thích tại sao khí $\text{N}_2$ lại khá trơ về mặt hóa học ở nhiệt độ thường.",
                "hint_markdown": r"Mỗi liên kết đơn góp $1\sigma$, liên kết đôi góp $1\sigma + 1\pi$, liên kết ba góp $1\sigma + 2\pi$. Liên hệ độ bền của $\text{N}_2$ với bội liên kết và năng lượng liên kết $E_b$.",
                "solution_markdown": r"""- **$\text{CO}_2$ ($\text{O=C=O}$):** Gồm $2$ liên kết đôi $\text{C=O} \Rightarrow$ **$2$ liên kết $\sigma$ và $2$ liên kết $\pi$**.
- **$\text{N}_2$ ($\text{N}\equiv\text{N}$):** Gồm $1$ liên kết ba $\text{N}\equiv\text{N} \Rightarrow$ **$1$ liên kết $\sigma$ và $2$ liên kết $\pi$**.
- **Ethylene ($\text{CH}_2\text{=CH}_2$):** Gồm $4$ liên kết đơn $\text{C}-\text{H}$ ($4\sigma$) và $1$ liên kết đôi $\text{C=C}$ ($1\sigma + 1\pi$) $\Rightarrow$ **$5$ liên kết $\sigma$ và $1$ liên kết $\pi$**.
- **Acetylene ($\text{H}-\text{C}\equiv\text{C}-\text{H}$):** Gồm $2$ liên kết đơn $\text{C}-\text{H}$ ($2\sigma$) và $1$ liên kết ba $\text{C}\equiv\text{C}$ ($1\sigma + 2\pi$) $\Rightarrow$ **$3$ liên kết $\sigma$ và $2$ liên kết $\pi$**.
- **Giải thích tính trơ của $\text{N}_2$:** Phân tử $\text{N}_2$ có liên kết ba bền vững với năng lượng liên kết rất lớn ($E_b = 945\text{ kJ/mol}$), cần cung cấp năng lượng cao mới phá vỡ được nên $\text{N}_2$ rất trơ ở nhiệt độ thường.""",
            },
            {
                "source_label": "Vận dụng cao · Bài 3 (Hóa 10)",
                "prompt_markdown": r"Dựa vào liên kết hydrogen và tương tác Van der Waals, hãy giải thích hai hiện tượng thực nghiệm sau: a) Phân tử khối của nước ($\text{H}_2\text{O},\; M = 18$) nhỏ hơn gần một nửa so với $\text{H}_2\text{S}$ ($M = 34$), nhưng ở điều kiện thường $\text{H}_2\text{O}$ là chất lỏng ($t_{\text{sôi}} = 100^\circ\text{C}$) còn $\text{H}_2\text{S}$ là chất khí ($t_{\text{sôi}} = -60^\circ\text{C}$). b) Nhiệt độ sôi của các khí hiếm tăng dần từ $\text{He}\; (-269^\circ\text{C}) < \text{Ne}\; (-246^\circ\text{C}) < \text{Ar}\; (-186^\circ\text{C}) < \text{Kr}\; (-153^\circ\text{C})$.",
                "hint_markdown": r"Ở câu a, so sánh độ âm điện và bán kính nguyên tử $\text{O}$ với $\text{S}$ để xét khả năng tạo liên kết hydrogen. Ở câu b, khí hiếm tồn tại dạng đơn nguyên tử nên chỉ có tương tác Van der Waals.",
                "solution_markdown": r"""- **a) So sánh $\text{H}_2\text{O}$ và $\text{H}_2\text{S}$:**
  - Nguyên tử $\text{O}$ có độ âm điện rất lớn ($\chi = 3{,}44$), bán kính nhỏ và còn $2$ cặp electron chưa liên kết nên giữa các phân tử $\text{H}_2\text{O}$ hình thành **mạng lưới liên kết hydrogen liên phân tử** khá bền vững. Muốn đun sôi nước phải tốn thêm nhiều năng lượng để phá vỡ các liên kết hydrogen này, khiến $t_{\text{sôi}}(\text{H}_2\text{O}) = 100^\circ\text{C}$.
  - Nguyên tử $\text{S}$ có độ âm điện nhỏ hơn nhiều ($\chi = 2{,}58$) và bán kính lớn hơn nên $\text{H}_2\text{S}$ hầu như **không tạo liên kết hydrogen**, giữa các phân tử chỉ có tương tác Van der Waals yếu nên có $t_{\text{sôi}} = -60^\circ\text{C}$ (thể khí).
- **b) Xu hướng nhiệt độ sôi của các khí hiếm:**
  - Các khí hiếm tồn tại dạng đơn nguyên tử không phân cực nên giữa chúng chỉ có **tương tác Van der Waals**.
  - Đi từ $\text{He} \to \text{Ne} \to \text{Ar} \to \text{Kr}$, số electron và khối lượng nguyên tử tăng dần $\Rightarrow$ tương tác Van der Waals tăng dần $\Rightarrow$ cần nhiều nhiệt năng hơn để tách các nguyên tử khi hóa hơi, làm nhiệt độ sôi tăng dần.""",
            },
        ],
        "quiz": [
            _mc(
                r"Phân tử hoặc ion nào sau đây có chứa **liên kết cho – nhận**?",
                [r"$\text{CH}_4$", r"$\text{NH}_4^+$", r"$\text{Cl}_2$", r"$\text{NaCl}$"],
                1,
                r"Ion $\text{NH}_4^+$ được tạo từ $\text{NH}_3$ (nguyên tử $\text{N}$ góp cặp e riêng) và $\text{H}^+$ (có orbital $1s$ trống), chứa $1$ liên kết cho – nhận.",
            ),
            _mc(
                r"Chất nào sau đây có khả năng tạo **liên kết hydrogen** giữa các phân tử cùng loại?",
                [r"$\text{CH}_4$", r"$\text{H}_2\text{S}$", r"$\text{C}_2\text{H}_5\text{OH}$", r"$\text{CO}_2$"],
                2,
                r"Ethanol ($\text{C}_2\text{H}_5\text{OH}$) chứa nhóm $-\text{OH}$ (nguyên tử $\text{H}$ gắn trực tiếp vào $\text{O}$) nên tạo được liên kết hydrogen liên phân tử.",
            ),
            _mc(
                r"Liên kết ba trong phân tử nitrogen ($\text{N}\equiv\text{N}$) được cấu tạo gồm:",
                [
                    r"$3$ liên kết $\sigma$",
                    r"$3$ liên kết $\pi$",
                    r"$1$ liên kết $\sigma$ và $2$ liên kết $\pi$",
                    r"$2$ liên kết $\sigma$ và $1$ liên kết $\pi$",
                ],
                2,
                r"Mọi liên kết ba luôn gồm $1$ liên kết $\sigma$ (xen phủ trục) và $2$ liên kết $\pi$ (xen phủ bên).",
            ),
            _mc(
                r"Phát biểu nào sau đây **không đúng** về hợp chất ion (ví dụ $\text{NaCl}$)?",
                [
                    r"Có nhiệt độ nóng chảy và nhiệt độ sôi rất cao",
                    r"Dẫn điện tốt ở trạng thái rắn",
                    r"Dẫn điện được khi nóng chảy hoặc khi hòa tan trong nước",
                    r"Tồn tại ở trạng thái tinh thể rắn, cứng nhưng giòn ở điều kiện thường",
                ],
                1,
                r"Ở trạng thái rắn, các ion bị giữ chặt tại các nút mạng tinh thể nên không di chuyển tự do và không dẫn điện.",
            ),
            _tf(
                r"Xét bản chất các loại liên kết hóa học và tương tác giữa các phân tử. Xác định tính đúng/sai của các phát biểu sau:",
                [
                    r"Liên kết $\sigma$ được hình thành do sự xen phủ trục của các orbital và bền hơn liên kết $\pi$.",
                    r"Mỗi liên kết $\text{C=O}$ trong $\text{CO}_2$ đều phân cực, nhưng toàn bộ phân tử $\text{CO}_2$ không phân cực do có cấu tạo thẳng đối xứng.",
                    r"Tương tác Van der Waals mạnh hơn liên kết cộng hóa trị nhưng yếu hơn liên kết hydrogen.",
                    r"Nhờ tạo được liên kết hydrogen với nước, ethanol ($\text{C}_2\text{H}_5\text{OH}$) tan vô hạn trong nước.",
                ],
                [True, True, False, True],
                r"a) Đúng | b) Đúng | c) Sai (tương tác Van der Waals yếu nhất, yếu hơn cả liên kết hydrogen và yếu hơn rất nhiều so với liên kết cộng hóa trị) | d) Đúng.",
            ),
            _sa(
                r"Cho độ âm điện $\chi(\text{Mg}) = 1{,}31$ và $\chi(\text{Cl}) = 3{,}16$. Hiệu độ âm điện $\Delta\chi$ của liên kết trong phân tử $\text{MgCl}_2$ bằng bao nhiêu?",
                ["1.85", "1,85"],
                1.85,
                r"$\Delta\chi = \lvert 3{,}16 - 1{,}31 \rvert = 1{,}85$ ($\ge 1{,}7$, liên kết ion).",
            ),
            _sa(
                r"Tổng số liên kết $\sigma$ trong một phân tử propene ($\text{CH}_2\text{=CH}-\text{CH}_3$) là bao nhiêu?",
                ["8"],
                8.0,
                r"Propene ($\text{C}_3\text{H}_6$, mạch hở) có $6$ liên kết đơn $\text{C}-\text{H}$ ($6\sigma$), $1$ liên kết đơn $\text{C}-\text{C}$ ($1\sigma$) và $1$ liên kết đôi $\text{C=C}$ ($1\sigma + 1\pi$), tổng cộng $8$ liên kết $\sigma$ (nhanh: $3 + 6 - 1 = 8$).",
                unit="liên kết",
            ),
        ],
    },
    # =========================================================================
    # CHƯƠNG IV & V: PHẢN ỨNG OXI HÓA – KHỬ & NĂNG LƯỢNG HÓA HỌC
    # =========================================================================
    {
        "id": "chem-10-kntt-3",
        "subject_id": "chemistry",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương IV & V: Phản ứng oxi hóa – khử & Năng lượng hóa học",
        "title": "Cân bằng phản ứng oxi hóa – khử & Biến thiên Enthalpy chuẩn",
        "summary": "4 quy tắc xác định số oxi hóa, nhận diện chất khử – chất oxi hóa, phương pháp thăng bằng electron 4 bước, định luật bảo toàn electron và ý nghĩa nhiệt động của biến thiên Enthalpy chuẩn ΔrH°298.",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1004,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Áp dụng thành thạo **4 quy tắc xác định số oxi hóa** cho mọi nguyên tử và ion; phân biệt rõ **chất khử, chất oxi hóa, quá trình oxi hóa, quá trình khử**; cân bằng nhanh phản ứng oxi hóa – khử bằng **phương pháp thăng bằng electron** và giải toán bằng **bảo toàn electron**; nắm chắc khái niệm **phản ứng tỏa nhiệt – thu nhiệt** và **biến thiên enthalpy chuẩn ($\Delta_r H_{298}^\circ$)**.

![Sơ đồ thăng bằng electron trong phản ứng oxi hóa – khử và giản đồ năng lượng Enthalpy](/diagrams/chemistry/chem-10-kntt-3.svg)

### 2. Kiến thức cốt lõi & Bản chất hóa học

> **[Định nghĩa]** **Phản ứng oxi hóa – khử** là phản ứng hóa học trong đó có sự chuyển dịch electron giữa các chất phản ứng, thể hiện qua **sự thay đổi số oxi hóa** của ít nhất một nguyên tố. **Chất khử** là chất nhường electron (số oxi hóa **tăng**, bị oxi hóa); **chất oxi hóa** là chất nhận electron (số oxi hóa **giảm**, bị khử).

#### 2.1. Bốn quy tắc xác định số oxi hóa & Thăng bằng electron

1. **Đơn chất:** Số oxi hóa của mọi nguyên tử trong đơn chất luôn bằng **$0$** ($\stackrel{0}{\text{Fe}},\; \stackrel{0}{\text{O}}_2,\; \stackrel{0}{\text{Cl}}_2$).
2. **Phân tử và ion:** Trong phân tử trung hòa, **tổng số oxi hóa $= 0$**; trong ion đa nguyên tử, **tổng số oxi hóa $=$ điện tích của ion**.
3. **Các nguyên tố cố định trong hợp chất:** Kim loại kiềm nhóm $\text{IA}$ luôn $+1$; kiềm thổ nhóm $\text{IIA}$ luôn $+2$; $\text{Al}$ luôn $+3$; fluorine ($\text{F}$) luôn $-1$.
4. **Hydrogen và Oxygen:** Thông thường $\text{H} = +1$ (trừ hydride kim loại như $\text{NaH}, \text{CaH}_2$ có $\text{H} = -1$) và $\text{O} = -2$ (trừ peroxide $\text{H}_2\text{O}_2, \text{Na}_2\text{O}_2$ có $\text{O} = -1$ và $\text{OF}_2$ có $\text{O} = +2$).

| Khái niệm | Vai trò với electron | Chiều số oxi hóa | Ví dụ trong $3\text{Cu} + 8\text{HNO}_3 \to 3\text{Cu(NO}_3)_2 + 2\text{NO} + 4\text{H}_2\text{O}$ |
| :--- | :--- | :--- | :--- |
| **Chất khử** (chất bị oxi hóa) | **Nhường** electron | **Tăng** | $\stackrel{0}{\text{Cu}} \to \stackrel{+2}{\text{Cu}} + 2\text{e}$ (quá trình oxi hóa) |
| **Chất oxi hóa** (chất bị khử) | **Nhận** electron | **Giảm** | $\stackrel{+5}{\text{N}} + 3\text{e} \to \stackrel{+2}{\text{N}}$ (quá trình khử) |
| **Môi trường** | Không đổi số oxi hóa | Không đổi | $6$ phân tử $\text{HNO}_3$ tạo gốc $\text{NO}_3^-$ trong $3\text{Cu(NO}_3)_2$ |

**Định luật bảo toàn electron (trong mọi phản ứng oxi hóa – khử):**
$$\sum n_{e\text{ (nhường)}} = \sum n_{e\text{ (nhận)}}$$

#### 2.2. Phản ứng tỏa nhiệt, Thu nhiệt & Biến thiên Enthalpy chuẩn

- **Điều kiện chuẩn:** Áp suất $1\text{ bar}$ (với chất khí), nồng độ $1\text{ mol/L}$ (với chất tan trong dung dịch) và nhiệt độ thường chọn là $25^\circ\text{C}$ ($298\text{ K}$).
- **Biến thiên enthalpy chuẩn ($\Delta_r H_{298}^\circ$, đơn vị $\text{kJ}$):** Là nhiệt lượng tỏa ra hay thu vào của phản ứng hóa học ở điều kiện chuẩn. Phương trình nhiệt hóa học bắt buộc ghi rõ **trạng thái vật lí** $(s), (l), (g), (aq)$ của mọi chất kèm giá trị $\Delta_r H_{298}^\circ$.

| Tiêu chí so sánh | Phản ứng tỏa nhiệt | Phản ứng thu nhiệt |
| :--- | :--- | :--- |
| **Dấu của $\Delta_r H_{298}^\circ$** | $\Delta_r H_{298}^\circ < 0$ | $\Delta_r H_{298}^\circ > 0$ |
| **Chiều truyền nhiệt** | Giải phóng nhiệt năng **ra môi trường** (làm môi trường nóng lên) | Hấp thụ nhiệt năng **từ môi trường** (làm môi trường lạnh đi) |
| **Mức năng lượng hệ** | $\sum H(\text{chất đầu}) > \sum H(\text{sản phẩm})$ | $\sum H(\text{chất đầu}) < \sum H(\text{sản phẩm})$ |
| **Ví dụ điển hình** | Đốt cháy nhiên liệu ($\text{C}, \text{CH}_4$), trung hòa acid – base, tôi vôi $\text{CaO} + \text{H}_2\text{O}$ | Nung đá vôi $\text{CaCO}_3 \xrightarrow{t^\circ} \text{CaO} + \text{CO}_2$, hòa tan $\text{NH}_4\text{Cl}$, quang hợp |

**Tỉ lệ nhiệt lượng theo lượng chất phản ứng ($n$ mol ứng hệ số $a$):**
$$Q = \frac{n}{a} \cdot \lvert \Delta_r H_{298}^\circ \rvert$$

> **[Công thức trọng tâm]** Hai quy tắc biến đổi phương trình nhiệt hóa học: (1) Khi **nhân cả phương trình với hệ số $k$** thì $\Delta_r H_{298}^\circ$ cũng **nhân với $k$**; (2) Khi **đảo chiều phản ứng** thì $\Delta_r H_{298}^\circ$ giữ nguyên độ lớn nhưng **đổi dấu**.

### 3. Phân dạng bài tập & Phương pháp giải

1. **Dạng 1: Cân bằng phản ứng oxi hóa – khử (4 bước chuẩn).**
   - *Bước 1:* Xác định số oxi hóa của các nguyên tố thay đổi, nhận diện chất khử và chất oxi hóa.
   - *Bước 2:* Viết quá trình oxi hóa (nhường e) và quá trình khử (nhận e); với phân tử có nhiều nguyên tố cùng đổi số oxi hóa (như $\text{FeS}_2$), coi **cả phân tử có tổng số oxi hóa bằng $0$**.
   - *Bước 3:* Tìm bộ số nhân nhỏ nhất sao cho $\text{Tổng e nhường} = \text{Tổng e nhận}$.
   - *Bước 4:* Điền hệ số vào phương trình theo thứ tự ưu tiên: **Kim loại $\to$ Phi kim / gốc acid $\to$ $\text{H}$ $\to$ kiểm tra $\text{O}$**.
2. **Dạng 2: Giải nhanh bài toán kim loại tác dụng $\text{HNO}_3, \text{H}_2\text{SO}_4$ đặc bằng bảo toàn electron.**
   - *Bước 1:* Chỉ cần quan tâm trạng thái đầu và trạng thái cuối của chất khử ($\text{M}^0 \to \text{M}^{+n} + n\text{e}$) và sản phẩm khử ($\text{S}^{+6} + 2\text{e} \to \text{SO}_2$; $\text{N}^{+5} + 3\text{e} \to \text{NO}$; $\text{N}^{+5} + 1\text{e} \to \text{NO}_2$; $2\text{N}^{+5} + 8\text{e} \to \text{N}_2\text{O}$).
   - *Bước 2:* Viết thẳng $\sum n \cdot n_{\text{kim loại}} = \sum k \cdot n_{\text{sản phẩm khử}}$, giải ra ngay ẩn số mà không cần cân bằng từng phương trình!

> **[Ví dụ minh họa]** Cân bằng phản ứng $\text{KMnO}_4 + \text{HCl} \to \text{KCl} + \text{MnCl}_2 + \text{Cl}_2\uparrow + \text{H}_2\text{O}$.
> • **Bước 1:** $\text{Mn}$ giảm từ $+7$ xuống $+2$ (chất oxi hóa); $\text{Cl}$ tăng từ $-1$ lên $0$ (chất khử; một phần $\text{HCl}$ còn làm môi trường tạo muối).
> • **Bước 2:** $\stackrel{+7}{\text{Mn}} + 5\text{e} \to \stackrel{+2}{\text{Mn}}$ (nhân $2$); $2\stackrel{-1}{\text{Cl}} \to \stackrel{0}{\text{Cl}}_2 + 2\text{e}$ (nhân $5$).
> • **Bước 3:** Điền hệ số và cân bằng $\text{K}, \text{Cl}, \text{H}, \text{O}$: $2\text{KMnO}_4 + 16\text{HCl} \to 2\text{KCl} + 2\text{MnCl}_2 + 5\text{Cl}_2\uparrow + 8\text{H}_2\text{O}$.

### 4. Mẹo giải nhanh, Bẫy đề thi & Ứng dụng thực tế

> **[Mẹo giải nhanh]**
> • **Thần chú bất bại:** **"Khử cho – O nhận"** và **"Khử tăng – O giảm"** (Chất khử cho electron và số oxi hóa tăng; Chất oxi hóa nhận electron và số oxi hóa giảm).
> • **Cân bằng nhanh bài có môi trường ($\text{HNO}_3, \text{H}_2\text{SO}_4, \text{HCl}$):** Luôn điền hệ số vào **vế phải trước** (muối và sản phẩm khử), sau đó cộng tổng nguyên tử $\text{N}$ hoặc $\text{Cl}$ ở vế phải để điền ngay hệ số acid ở vế trái!

> **[Bẫy & Sai lầm thường gặp]**
> • **Bẫy 1 — Đếm nhầm tỉ lệ acid đóng vai trò chất oxi hóa / chất khử:** Trong $2\text{KMnO}_4 + 16\text{HCl} \to 2\text{KCl} + 2\text{MnCl}_2 + 5\text{Cl}_2 + 8\text{H}_2\text{O}$, chỉ có **$10$ phân tử $\text{HCl}$** tạo $5\text{Cl}_2$ là chất khử (tỉ lệ $10/16 = 5/8$), còn $6$ phân tử $\text{HCl}$ chỉ làm môi trường tạo muối!
> • **Bẫy 2 — Nhầm dấu $\Delta_r H$ tỏa nhiệt / thu nhiệt:** Học sinh hay nghĩ "tỏa ra là dấu $+$" — sai! Tỏa nhiệt nghĩa là hệ **mất** năng lượng ra ngoài nên $\Delta_r H < 0$; thu nhiệt thì hệ nhận năng lượng vào nên $\Delta_r H > 0$.
> • **Bẫy 3 — Ghi sai vị trí dấu trong số oxi hóa:** Số oxi hóa viết **dấu trước số sau** ($+2, -1, +7$), còn điện tích ion viết **số trước dấu sau** ($\text{Fe}^{2+}, \text{SO}_4^{2-}$).
> • **Bẫy 4 — Quên hệ số $2$ của phân tử $\text{N}_2\text{O}, \text{N}_2, \text{Cl}_2$:** Khi viết bán phản ứng tạo $\text{N}_2\text{O}$, phải viết $2\stackrel{+5}{\text{N}} + 8\text{e} \to \stackrel{+1}{\text{N}}_2\text{O}$ (trao đổi $8\text{e}$, không phải $4\text{e}$!).

> **[Ứng dụng thực tế]** Các túi **chườm nóng tự động** dùng phản ứng tỏa nhiệt oxi hóa bột sắt trong không khí ($4\text{Fe} + 3\text{O}_2 \to 2\text{Fe}_2\text{O}_3,\; \Delta_r H < 0$), còn túi **chườm lạnh tức thì** trong thể thao tận dụng quá trình hòa tan thu nhiệt của muối $\text{NH}_4\text{NO}_3$ trong nước. Ngoài ra, phản ứng oxi hóa – khử là trái tim của **pin lithium-ion**, công nghệ luyện gang thép và quá trình hô hấp tế bào.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 10)",
                "prompt_markdown": r"a) Xác định số oxi hóa của nguyên tố $\text{Mn}$ trong $\text{KMnO}_4$, $\text{Cr}$ trong $\text{K}_2\text{Cr}_2\text{O}_7$, $\text{N}$ trong $\text{NH}_4^+$ và $\text{S}$ trong $\text{SO}_4^{2-}$. b) Cân bằng phương trình sau bằng phương pháp thăng bằng electron và cho biết tỉ lệ số phân tử $\text{HNO}_3$ đóng vai trò chất oxi hóa trên tổng số phân tử $\text{HNO}_3$ tham gia: $\text{Cu} + \text{HNO}_3\text{ (loãng)} \to \text{Cu(NO}_3)_2 + \text{NO}\uparrow + \text{H}_2\text{O}$.",
                "hint_markdown": r"Dùng tổng số oxi hóa trong phân tử bằng $0$ và trong ion bằng điện tích ion. Với phương trình, chú ý chỉ những phân tử $\text{HNO}_3$ tạo ra khí $\text{NO}$ mới đóng vai trò chất oxi hóa.",
                "solution_markdown": r"""- **a) Xác định số oxi hóa:**
  - $\text{KMnO}_4$: $(+1) + x + 4(-2) = 0 \Rightarrow x = +7$ ($\stackrel{+7}{\text{Mn}}$).
  - $\text{K}_2\text{Cr}_2\text{O}_7$: $2(+1) + 2x + 7(-2) = 0 \Rightarrow 2x = +12 \Rightarrow x = +6$ ($\stackrel{+6}{\text{Cr}}$).
  - $\text{NH}_4^+$: $x + 4(+1) = +1 \Rightarrow x = -3$ ($\stackrel{-3}{\text{N}}$).
  - $\text{SO}_4^{2-}$: $x + 4(-2) = -2 \Rightarrow x = +6$ ($\stackrel{+6}{\text{S}}$).
- **b) Cân bằng phương trình bằng thăng bằng electron:**
  - Chất khử $\text{Cu}$: $\stackrel{0}{\text{Cu}} \to \stackrel{+2}{\text{Cu}} + 2\text{e}$ (nhân $3$).
  - Chất oxi hóa $\text{HNO}_3$: $\stackrel{+5}{\text{N}} + 3\text{e} \to \stackrel{+2}{\text{N}}$ (nhân $2$).
  - Phương trình đã cân bằng:
    $$3\text{Cu} + 8\text{HNO}_3 \to 3\text{Cu(NO}_3)_2 + 2\text{NO}\uparrow + 4\text{H}_2\text{O}.$$
  - Trong $8$ phân tử $\text{HNO}_3$, chỉ có $2$ phân tử bị khử thành $\text{NO}$ (tỉ lệ $= \frac{2}{8} = \frac{1}{4}$); $6$ phân tử còn lại tạo muối đóng vai trò môi trường.""",
            },
            {
                "source_label": "Vận dụng · Bài 2 (Hóa 10)",
                "prompt_markdown": r"Cân bằng phương trình phản ứng đốt quặng pyrite trong sản xuất sulfuric acid sau đây theo phương pháp thăng bằng electron và tính tổng hệ số (số nguyên tối giản) của tất cả các chất trong phương trình: $\text{FeS}_2 + \text{O}_2 \xrightarrow{t^\circ} \text{Fe}_2\text{O}_3 + \text{SO}_2$.",
                "hint_markdown": r"Trong $\text{FeS}_2$, cả $\text{Fe}$ và $\text{S}$ đều tăng số oxi hóa; hãy gộp cả phân tử $\text{FeS}_2$ có tổng số oxi hóa $0$ chuyển thành $\text{Fe}^{+3}$ và $2\text{S}^{+4}$ để nhường tổng cộng $11$ electron.",
                "solution_markdown": r"""- **Bước 1 — Viết quá trình oxi hóa và quá trình khử:**
  - Coi cả phân tử $\text{FeS}_2$ có tổng số oxi hóa bằng $0$:
    $$\text{FeS}_2 \to \stackrel{+3}{\text{Fe}} + 2\stackrel{+4}{\text{S}} + 11\text{e} \quad (\text{nhân } 4)$$
  - Quá trình khử của $\text{O}_2$:
    $$\stackrel{0}{\text{O}}_2 + 4\text{e} \to 2\stackrel{-2}{\text{O}} \quad (\text{nhân } 11)$$
- **Bước 2 — Đặt hệ số vào phương trình và kiểm tra cân bằng nguyên tử:**
  $$4\text{FeS}_2 + 11\text{O}_2 \xrightarrow{t^\circ} 2\text{Fe}_2\text{O}_3 + 8\text{SO}_2$$
  - Kiểm tra: $\text{Fe}: 4 = 4$; $\text{S}: 8 = 8$; $\text{O}: 22 = 2 \cdot 3 + 8 \cdot 2 = 22$ (chính xác!).
- **Bước 3 — Tổng hệ số nguyên tối giản:** $4 + 11 + 2 + 8 = 25$.""",
            },
            {
                "source_label": "Vận dụng cao · Bài 3 (Hóa 10)",
                "prompt_markdown": r"a) Hòa tan hoàn toàn $11{,}2\text{ g}$ iron ($\text{Fe},\; M = 56$) bằng lượng dư dung dịch $\text{H}_2\text{SO}_4$ đặc, nóng thu được khí $\text{SO}_2$ là sản phẩm khử duy nhất. Dùng định luật bảo toàn electron tính thể tích khí $\text{SO}_2$ thu được ở điều kiện chuẩn ($24{,}79\text{ L/mol}$). b) Cho phương trình nhiệt hóa học: $\text{C}(s) + \text{O}_2(g) \to \text{CO}_2(g),\; \Delta_r H_{298}^\circ = -393{,}5\text{ kJ}$. Tính lượng nhiệt tỏa ra khi đốt cháy hoàn toàn $60\text{ g}$ carbon nguyên chất ($M = 12$).",
                "hint_markdown": r"Ở câu a, $\text{H}_2\text{SO}_4$ đặc nóng dư oxi hóa $\text{Fe}$ lên số oxi hóa cao nhất $+3$ (nhường $3\text{e}$), còn $\text{S}^{+6}$ nhận $2\text{e}$ thành $\text{SO}_2$. Ở câu b, $1\text{ mol }\text{C}$ cháy tỏa $393{,}5\text{ kJ}$.",
                "solution_markdown": r"""- **a) Tính thể tích khí $\text{SO}_2$ bằng bảo toàn electron:**
  - Số mol iron: $n_{\text{Fe}} = \frac{11{,}2}{56} = 0{,}2\text{ mol}$.
  - Quá trình oxi hóa: $\stackrel{0}{\text{Fe}} \to \stackrel{+3}{\text{Fe}} + 3\text{e} \Rightarrow n_{e\text{ (nhường)}} = 3 \cdot 0{,}2 = 0{,}6\text{ mol}$.
  - Quá trình khử: $\stackrel{+6}{\text{S}} + 2\text{e} \to \stackrel{+4}{\text{S}}\text{ (SO}_2\text{)} \Rightarrow n_{e\text{ (nhận)}} = 2 \cdot n_{\text{SO}_2}$.
  - Áp dụng bảo toàn electron: $2 n_{\text{SO}_2} = 0{,}6 \Rightarrow n_{\text{SO}_2} = 0{,}3\text{ mol}$.
  - Thể tích khí ở đkc: $V_{\text{SO}_2} = 0{,}3 \cdot 24{,}79 = 7{,}437\text{ (L)}$.
- **b) Tính lượng nhiệt tỏa ra khi đốt $60\text{ g}$ carbon:**
  - Số mol carbon: $n_{\text{C}} = \frac{60}{12} = 5\text{ mol}$.
  - Theo phương trình nhiệt hóa học, đốt $1\text{ mol }\text{C}$ tỏa ra $393{,}5\text{ kJ}$, vậy đốt $5\text{ mol }\text{C}$ tỏa ra:
    $$Q = 5 \cdot 393{,}5 = 1\,967{,}5\text{ (kJ)}.$$""",
            },
        ],
        "quiz": [
            _mc(
                r"Số oxi hóa của nguyên tử chromium ($\text{Cr}$) trong hợp chất $\text{K}_2\text{Cr}_2\text{O}_7$ là:",
                [r"$+3$", r"$+4$", r"$+6$", r"$+7$"],
                2,
                r"Tổng số oxi hóa bằng $0$: $2(+1) + 2x + 7(-2) = 0 \Rightarrow x = +6$.",
            ),
            _mc(
                r"Trong phản ứng $\text{Zn} + 2\text{HCl} \to \text{ZnCl}_2 + \text{H}_2\uparrow$, nguyên tử $\text{Zn}$ đóng vai trò:",
                [
                    r"Chất oxi hóa (nhận electron)",
                    r"Chất khử (nhường electron)",
                    r"Chất xúc tác",
                    r"Môi trường phản ứng",
                ],
                1,
                r"$\stackrel{0}{\text{Zn}} \to \stackrel{+2}{\text{Zn}} + 2\text{e}$: số oxi hóa tăng, nhường electron nên $\text{Zn}$ là chất khử.",
            ),
            _mc(
                r"Đặc điểm nào sau đây luôn đúng với một phản ứng **tỏa nhiệt** ở điều kiện chuẩn?",
                [
                    r"$\Delta_r H_{298}^\circ > 0$ và hấp thụ nhiệt từ môi trường",
                    r"$\Delta_r H_{298}^\circ < 0$ và giải phóng nhiệt ra môi trường",
                    r"$\Delta_r H_{298}^\circ = 0$ ở mọi nhiệt độ",
                    r"Năng lượng của sản phẩm lớn hơn năng lượng chất đầu",
                ],
                1,
                r"Phản ứng tỏa nhiệt giải phóng năng lượng ra môi trường nên enthalpy của hệ giảm ($\Delta_r H_{298}^\circ < 0$).",
            ),
            _mc(
                r"Quá trình nào sau đây là phản ứng **thu nhiệt** trong thực tế?",
                [
                    r"Đốt cháy cồn ethanol trong đèn cồn",
                    r"Trung hòa dung dịch $\text{HCl}$ bằng dung dịch $\text{NaOH}$",
                    r"Nung đá vôi ($\text{CaCO}_3 \xrightarrow{t^\circ} \text{CaO} + \text{CO}_2$)",
                    r"Cho vôi sống $\text{CaO}$ tác dụng với nước (tôi vôi)",
                ],
                2,
                r"Phản ứng nhiệt phân đá vôi phải cấp nhiệt liên tục ($\Delta_r H_{298}^\circ = +178{,}5\text{ kJ} > 0$), là phản ứng thu nhiệt điển hình.",
            ),
            _tf(
                r"Xét phản ứng $2\text{KMnO}_4 + 16\text{HCl} \to 2\text{KCl} + 2\text{MnCl}_2 + 5\text{Cl}_2\uparrow + 8\text{H}_2\text{O}$ và kiến thức nhiệt hóa học. Xác định tính đúng/sai của các phát biểu sau:",
                [
                    r"Trong phản ứng trên, $\text{KMnO}_4$ là chất oxi hóa còn $\text{HCl}$ vừa là chất khử vừa là môi trường.",
                    r"Số oxi hóa của nguyên tử $\text{Mn}$ giảm từ $+7$ xuống $+2$ nên mỗi phân tử $\text{KMnO}_4$ nhận $5$ electron.",
                    r"Tỉ lệ số phân tử $\text{HCl}$ đóng vai trò chất khử trên tổng số phân tử $\text{HCl}$ tham gia là $5 : 16$.",
                    r"Khi viết phương trình nhiệt hóa học, không cần ghi trạng thái vật lí $(s), (l), (g)$ vì $\Delta_r H_{298}^\circ$ không phụ thuộc vào trạng thái của chất.",
                ],
                [True, True, False, False],
                r"a) Đúng | b) Đúng | c) Sai (tạo $5\text{Cl}_2$ cần $10$ phân tử $\text{HCl}$ làm chất khử nên tỉ lệ là $10 : 16 = 5 : 8$) | d) Sai ($\Delta_r H_{298}^\circ$ phụ thuộc mạnh vào trạng thái rắn, lỏng, khí của các chất).",
            ),
            _sa(
                r"Cho sơ đồ phản ứng $\text{Al} + \text{HNO}_3 \to \text{Al(NO}_3)_3 + \text{N}_2\text{O}\uparrow + \text{H}_2\text{O}$. Sau khi cân bằng với các hệ số nguyên tối giản, tổng hệ số của tất cả các chất trong phương trình bằng bao nhiêu?",
                ["64"],
                64.0,
                r"Phương trình cân bằng: $8\text{Al} + 30\text{HNO}_3 \to 8\text{Al(NO}_3)_3 + 3\text{N}_2\text{O} + 15\text{H}_2\text{O}$. Tổng hệ số $= 8 + 30 + 8 + 3 + 15 = 64$.",
            ),
            _sa(
                r"Cho phương trình nhiệt hóa học: $\text{H}_2(g) + \frac{1}{2}\text{O}_2(g) \to \text{H}_2\text{O}(l)$ với $\Delta_r H_{298}^\circ = -286\text{ kJ}$. Khi đốt cháy hoàn toàn $0{,}5\text{ mol }\text{H}_2(g)$ tạo $\text{H}_2\text{O}(l)$, phản ứng tỏa ra bao nhiêu $\text{kJ}$ nhiệt lượng?",
                ["143"],
                143.0,
                r"Đốt $1\text{ mol }\text{H}_2$ tỏa $286\text{ kJ} \Rightarrow$ đốt $0{,}5\text{ mol }\text{H}_2$ tỏa $0{,}5 \cdot 286 = 143\text{ kJ}$.",
                unit="kJ",
            ),
        ],
    },
    # =========================================================================
    # CHƯƠNG V: NĂNG LƯỢNG HÓA HỌC (CHUYÊN SÂU TÍNH ΔrH)
    # =========================================================================
    {
        "id": "chem-10-ctst-3",
        "subject_id": "chemistry",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương V: Năng lượng hóa học",
        "title": "Tính biến thiên Enthalpy phản ứng theo Nhiệt tạo thành & Năng lượng liên kết",
        "summary": "Enthalpy tạo thành chuẩn ΔfH°298, hai công thức cốt lõi tính biến thiên Enthalpy phản ứng ΔrH°298 theo nhiệt tạo thành (Sản phẩm − Chất đầu) và năng lượng liên kết Eb (Chất đầu − Sản phẩm), kỹ thuật đếm liên kết và bài toán nhiệt trị nhiên liệu.",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1005,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Hiểu chính xác định nghĩa **enthalpy tạo thành chuẩn ($\Delta_f H_{298}^\circ$)** và quy ước đơn chất bền; vận dụng thành thạo không nhầm dấu **hai công thức tính $\Delta_r H_{298}^\circ$** theo nhiệt tạo thành chuẩn và theo **năng lượng liên kết ($E_b$)**; biết đếm đúng số lượng từng loại liên kết trong phân tử cộng hóa trị và giải bài toán hiệu suất nhiệt của nhiên liệu thực tế.

![Sơ đồ chu trình tính ΔrH°298 theo nhiệt tạo thành chuẩn ΔfH° và năng lượng liên kết Eb](/diagrams/chemistry/chem-10-ctst-3.svg)

### 2. Kiến thức cốt lõi & Bản chất hóa học

> **[Định nghĩa]** **Enthalpy tạo thành chuẩn ($\Delta_f H_{298}^\circ$, đơn vị $\text{kJ/mol}$)** của một chất là biến thiên enthalpy của phản ứng tạo thành đúng **$1\text{ mol}$** chất đó từ các **đơn chất ở dạng bền vững nhất** tại điều kiện chuẩn ($25^\circ\text{C}, 1\text{ bar}$). Quy ước bắt buộc: **$\Delta_f H_{298}^\circ$ của mọi đơn chất ở dạng bền vững nhất đều bằng $0$**, ví dụ $\text{O}_2(g),\; \text{H}_2(g),\; \text{N}_2(g),\; \text{Cl}_2(g),\; \text{Br}_2(l),\; \text{I}_2(s),\; \text{C}(\text{graphite}),\; \text{Fe}(s)$.

#### 2.1. Hai công thức tính Biến thiên Enthalpy chuẩn của phản ứng

Xét phản ứng tổng quát: $a\text{A} + b\text{B} \to m\text{M} + n\text{N}$.

- **Phương pháp 1 — Theo Enthalpy tạo thành chuẩn ($\Delta_f H_{298}^\circ$):** Áp dụng cho mọi trạng thái $(s), (l), (g), (aq)$. Lấy tổng của **sản phẩm trừ chất đầu** (nhớ nhân hệ số tỉ lượng và giữ nguyên dấu âm/dương của từng $\Delta_f H_{298}^\circ$).
- **Phương pháp 2 — Theo Năng lượng liên kết ($E_b$):** Chỉ áp dụng khi **tất cả các chất đều ở thể khí $(g)$** và có liên kết cộng hóa trị. Bản chất trực giác: phá vỡ liên kết chất đầu cần **thu nhiệt** ($+E_b$), hình thành liên kết sản phẩm **tỏa nhiệt** ($-E_b$), do đó lấy tổng năng lượng liên kết của **chất đầu trừ sản phẩm**!

**Tính $\Delta_r H_{298}^\circ$ theo nhiệt tạo thành (Sau $-$ Đầu):**
$$\Delta_r H_{298}^\circ = \sum \Delta_f H_{298}^\circ(\text{sp}) - \sum \Delta_f H_{298}^\circ(\text{cđ})$$

**Tính $\Delta_r H_{298}^\circ$ theo năng lượng liên kết (Đầu $-$ Sau):**
$$\Delta_r H_{298}^\circ = \sum E_b(\text{cđ}) - \sum E_b(\text{sp})$$

| Tiêu chí so sánh | Phương pháp Nhiệt tạo thành ($\Delta_f H_{298}^\circ$) | Phương pháp Năng lượng liên kết ($E_b$) |
| :--- | :--- | :--- |
| **Chiều phép trừ** | **Sản phẩm $-$ Chất đầu** | **Chất đầu $-$ Sản phẩm** |
| **Điều kiện áp dụng** | Mọi trạng thái: rắn $(s)$, lỏng $(l)$, khí $(g)$, dung dịch $(aq)$ | Chỉ dùng khi **tất cả chất đều ở thể khí $(g)$**, liên kết CHT |
| **Đơn chất bền** ($\text{O}_2(g), \text{H}_2(g)\dots$) | $\Delta_f H_{298}^\circ = 0$ (bỏ qua ngay khi cộng) | **Không bằng $0$!** Phải tính $E_b(\text{O=O}), E_b(\text{H}-\text{H})\dots$ |
| **Độ chính xác** | Chính xác (giá trị thực nghiệm riêng từng chất) | Gần đúng (vì dùng $E_b$ trung bình) |

#### 2.2. Bảng đếm nhanh số liên kết trong các phân tử khí phổ biến

| Phân tử khí | Công thức cấu tạo | Thành phần liên kết trong $1$ phân tử |
| :--- | :--- | :--- |
| $\text{H}_2,\; \text{Cl}_2,\; \text{HCl}$ | $\text{H}-\text{H},\; \text{Cl}-\text{Cl},\; \text{H}-\text{Cl}$ | $1\text{ H}-\text{H}$ / $1\text{ Cl}-\text{Cl}$ / $1\text{ H}-\text{Cl}$ |
| $\text{O}_2,\; \text{N}_2$ | $\text{O=O},\; \text{N}\equiv\text{N}$ | $1\text{ O=O}$ / $1\text{ N}\equiv\text{N}$ |
| $\text{H}_2\text{O},\; \text{NH}_3,\; \text{CO}_2$ | $\text{H}-\text{O}-\text{H},\; \text{NH}_3,\; \text{O=C=O}$ | $2\text{ O}-\text{H}$ / $3\text{ N}-\text{H}$ / $2\text{ C=O}$ |
| $\text{CH}_4,\; \text{C}_2\text{H}_6$ | Alkane mạch hở | $4\text{ C}-\text{H}$ / $1\text{ C}-\text{C} + 6\text{ C}-\text{H}$ |
| $\text{C}_2\text{H}_4,\; \text{C}_2\text{H}_2$ | $\text{CH}_2\text{=CH}_2,\; \text{H}-\text{C}\equiv\text{C}-\text{H}$ | $1\text{ C=C} + 4\text{ C}-\text{H}$ / $1\text{ C}\equiv\text{C} + 2\text{ C}-\text{H}$ |
| $\text{C}_2\text{H}_5\text{OH}$ | $\text{CH}_3-\text{CH}_2-\text{OH}$ | $1\text{ C}-\text{C} + 5\text{ C}-\text{H} + 1\text{ C}-\text{O} + 1\text{ O}-\text{H}$ |

**Bài toán đun nóng vật chất có hiệu suất truyền nhiệt $H$:**
$$Q_{\text{ích}} = m \cdot c \cdot \Delta t = H \cdot Q_{\text{tỏa}}$$

> **[Công thức trọng tâm]** Khi một phản ứng tạo thành **$k$ mol** hợp chất $\text{X}$ trực tiếp từ các đơn chất bền ở điều kiện chuẩn (ví dụ $\text{N}_2(g) + 3\text{H}_2(g) \to 2\text{NH}_3(g)$), thì enthalpy tạo thành chuẩn của chất $\text{X}$ chính bằng $\Delta_f H_{298}^\circ(\text{X}) = \frac{\Delta_r H_{298}^\circ}{k}$ (nhớ chia cho hệ số $k$!).

### 3. Phân dạng bài tập & Phương pháp giải

1. **Dạng 1: Tính $\Delta_r H_{298}^\circ$ từ bảng giá trị $\Delta_f H_{298}^\circ$.**
   - *Bước 1:* Cân bằng chính xác phương trình hóa học; gạch chân các đơn chất bền để thay nhanh $\Delta_f H_{298}^\circ = 0$.
   - *Bước 2:* Tính riêng hai ngoặc vuông $\sum_{\text{sp}}$ và $\sum_{\text{cđ}}$, sau đó lấy $\sum_{\text{sp}} - \sum_{\text{cđ}}$ (đặc biệt cẩn thận dấu trừ trước số âm!).
2. **Dạng 2: Tính $\Delta_r H_{298}^\circ$ từ bảng năng lượng liên kết $E_b$.**
   - *Bước 1:* Viết công thức cấu tạo của từng phân tử để đếm đúng số liên kết, sau đó **nhân với hệ số cân bằng** của phân tử đó trong phương trình.
   - *Bước 2:* Tính $\sum E_b(\text{cđ}) - \sum E_b(\text{sp})$; nếu các liên kết giống hệt nhau có mặt ở cả hai vế (như $\text{C}-\text{H}$ không đổi trong phản ứng cộng $\text{H}_2$ vào alkene), có thể **triệt tiêu trước** để rút gọn phép tính!
3. **Dạng 3: Tính khối lượng nhiên liệu cần đốt (gas, cồn, than) kèm hiệu suất nhiệt.**
   - *Bước 1:* Tính $\Delta_r H_{298}^\circ$ cho phản ứng đốt cháy $1\text{ mol}$ nhiên liệu.
   - *Bước 2:* Tính nhiệt lượng có ích $Q_{\text{ích}} = m c \Delta t$, chia cho hiệu suất $H$ để ra tổng nhiệt cần tỏa $Q_{\text{tỏa}} = \frac{Q_{\text{ích}}}{H}$, rồi tìm $n_{\text{nhiên liệu}} = \frac{Q_{\text{tỏa}}}{\lvert \Delta_r H_{298}^\circ \rvert}$.

> **[Ví dụ minh họa]** Tính $\Delta_r H_{298}^\circ$ của phản ứng tổng hợp ammonia: $\text{N}_2(g) + 3\text{H}_2(g) \to 2\text{NH}_3(g)$, biết $E_b(\text{N}\equiv\text{N}) = 945$, $E_b(\text{H}-\text{H}) = 436$, $E_b(\text{N}-\text{H}) = 391\text{ kJ/mol}$.
> • **Bước 1:** Chất đầu có $1$ liên kết $\text{N}\equiv\text{N}$ và $3$ liên kết $\text{H}-\text{H}$: $\sum E_b(\text{cđ}) = 945 + 3 \cdot 436 = 2253\text{ kJ}$.
> • **Bước 2:** Sản phẩm có $2$ phân tử $\text{NH}_3$, mỗi phân tử gồm $3$ liên kết $\text{N}-\text{H}$ (tổng $6$ liên kết): $\sum E_b(\text{sp}) = 6 \cdot 391 = 2346\text{ kJ}$.
> • **Bước 3:** $\Delta_r H_{298}^\circ = 2253 - 2346 = -93\text{ kJ} < 0 \Rightarrow$ phản ứng **tỏa nhiệt**.

### 4. Mẹo giải nhanh, Bẫy đề thi & Ứng dụng thực tế

> **[Mẹo giải nhanh]**
> • **Câu thần chú chống nhầm ngược chiều trừ:** **"Tạo thành: Sau trừ Đầu ($f$: Final $-$ First); Liên kết: Phá trừ Tạo ($E_b$: Đầu $-$ Sau)"**!
> • **Triệt tiêu liên kết không đổi trong phản ứng cộng:** Với $\text{CH}_2\text{=CH}_2 + \text{H}_2 \to \text{CH}_3-\text{CH}_3$, $4$ liên kết $\text{C}-\text{H}$ ở hai vế tự triệt tiêu! Ta chỉ cần tính ngay: $\Delta_r H^\circ = [E_b(\text{C=C}) + E_b(\text{H}-\text{H})] - [E_b(\text{C}-\text{C}) + 2E_b(\text{C}-\text{H})]$.

> **[Bẫy & Sai lầm thường gặp]**
> • **Bẫy 1 — Đảo ngược dấu hai công thức $\Delta_f H^\circ$ và $E_b$:** Đây là lỗi sai phổ biến nhất trong đề thi — chỉ cần nhớ năng lượng liên kết $E_b$ luôn dương nên nếu sản phẩm bền hơn ($E_b(\text{sp})$ lớn hơn) thì phản ứng phải tỏa nhiệt ($\Delta_r H < 0 \Rightarrow$ lấy Đầu trừ Sản phẩm!).
> • **Bẫy 2 — Quên nhân số liên kết trong một phân tử:** Trong $2\text{H}_2\text{O}$ có $2 \times 2 = 4$ liên kết $\text{O}-\text{H}$; trong $2\text{NH}_3$ có $2 \times 3 = 6$ liên kết $\text{N}-\text{H}$; trong $\text{CO}_2$ có **$2$** liên kết $\text{C=O}$.
> • **Bẫy 3 — Gán $\Delta_f H_{298}^\circ = 0$ cho dạng thù hình / trạng thái không bền:** Chỉ $\text{O}_2(g)$ và $\text{Br}_2(l)$ có $\Delta_f H_{298}^\circ = 0$; còn ozone $\text{O}_3(g)$ ($+142{,}7\text{ kJ/mol}$), hơi $\text{Br}_2(g)$ ($+30{,}9\text{ kJ/mol}$) hay kim cương đều có $\Delta_f H_{298}^\circ \ne 0$.
> • **Bẫy 4 — Quên dấu ngoặc khi trừ số âm:** Ví dụ $(-1028{,}5) - (-1207) = -1028{,}5 + 1207 = +178{,}5\text{ kJ}$; quên đổi dấu trừ của trừ thành cộng sẽ ra kết quả sai hoàn toàn.

> **[Ứng dụng thực tế]** Kỹ sư nhiệt hóa học sử dụng giá trị $\Delta_r H_{298}^\circ$ để đánh giá **nhiệt trị nhiên liệu** cho tên lửa (hydrogen lỏng $\text{H}_2$ cho năng lượng trên $1\text{ kg}$ cao gấp gần $3$ lần xăng dầu), tối ưu hóa hiệu suất bếp gas LPG ($\text{C}_3\text{H}_8 / \text{C}_4\text{H}_{10}$) và thiết kế lò nung công nghiệp an toàn, tiết kiệm năng lượng.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 10)",
                "prompt_markdown": r"Cho năng lượng liên kết: $E_b(\text{H}-\text{H}) = 436\text{ kJ/mol}$, $E_b(\text{Cl}-\text{Cl}) = 243\text{ kJ/mol}$, $E_b(\text{H}-\text{Cl}) = 432\text{ kJ/mol}$. a) Tính biến thiên enthalpy chuẩn $\Delta_r H_{298}^\circ$ của phản ứng $\text{H}_2(g) + \text{Cl}_2(g) \to 2\text{HCl}(g)$ và kết luận phản ứng tỏa nhiệt hay thu nhiệt. b) Từ kết quả trên, suy ra enthalpy tạo thành chuẩn $\Delta_f H_{298}^\circ$ của khí $\text{HCl}(g)$.",
                "hint_markdown": r"Dùng công thức $\Delta_r H_{298}^\circ = \sum E_b(\text{cđ}) - \sum E_b(\text{sp})$. Ở câu b, chú ý phương trình tạo ra $2\text{ mol }\text{HCl}(g)$ từ các đơn chất bền, nên cần chia $2$.",
                "solution_markdown": r"""- **a) Tính $\Delta_r H_{298}^\circ$ theo năng lượng liên kết:**
  $$\Delta_r H_{298}^\circ = E_b(\text{H}-\text{H}) + E_b(\text{Cl}-\text{Cl}) - 2 \cdot E_b(\text{H}-\text{Cl})$$
  $$\Delta_r H_{298}^\circ = 436 + 243 - 2 \cdot 432 = 679 - 864 = -185\text{ (kJ)}.$$
  Vì $\Delta_r H_{298}^\circ = -185\text{ kJ} < 0$ nên đây là phản ứng **tỏa nhiệt mạnh**.
- **b) Suy ra $\Delta_f H_{298}^\circ$ của $\text{HCl}(g)$:**
  Phản ứng tạo thành $2\text{ mol }\text{HCl}(g)$ trực tiếp từ hai đơn chất bền $\text{H}_2(g)$ và $\text{Cl}_2(g)$ ở điều kiện chuẩn, do đó:
  $$\Delta_f H_{298}^\circ\big(\text{HCl}(g)\big) = \frac{-185}{2} = -92{,}5\text{ (kJ/mol)}.$$""",
            },
            {
                "source_label": "Vận dụng · Bài 2 (Hóa 10)",
                "prompt_markdown": r"Tính $\Delta_r H_{298}^\circ$ và cho biết phản ứng tỏa nhiệt hay thu nhiệt trong hai trường hợp sau: a) Nhiệt phân đá vôi: $\text{CaCO}_3(s) \to \text{CaO}(s) + \text{CO}_2(g)$, biết $\Delta_f H_{298}^\circ$ ($\text{kJ/mol}$) lần lượt là $-1207$; $-635$; $-393{,}5$. b) Đốt cháy methane: $\text{CH}_4(g) + 2\text{O}_2(g) \to \text{CO}_2(g) + 2\text{H}_2\text{O}(g)$, biết $E_b(\text{C}-\text{H}) = 414$, $E_b(\text{O=O}) = 498$, $E_b(\text{C=O}) = 799$, $E_b(\text{O}-\text{H}) = 464\text{ kJ/mol}$.",
                "hint_markdown": r"Câu a dùng $\sum \Delta_f H^\circ(\text{sp}) - \sum \Delta_f H^\circ(\text{cđ})$. Câu b dùng $\sum E_b(\text{cđ}) - \sum E_b(\text{sp})$ với $4$ liên kết $\text{C}-\text{H}$, $2$ liên kết $\text{O=O}$, $2$ liên kết $\text{C=O}$ và $4$ liên kết $\text{O}-\text{H}$.",
                "solution_markdown": r"""- **a) Phản ứng nhiệt phân $\text{CaCO}_3(s)$ (theo $\Delta_f H_{298}^\circ$):**
  $$\Delta_r H_{298}^\circ = \big[\Delta_f H_{298}^\circ(\text{CaO}) + \Delta_f H_{298}^\circ(\text{CO}_2)\big] - \Delta_f H_{298}^\circ(\text{CaCO}_3)$$
  $$\Delta_r H_{298}^\circ = (-635 - 393{,}5) - (-1207) = -1028{,}5 + 1207 = +178{,}5\text{ (kJ)} > 0.$$
  Kết luận: Phản ứng **thu nhiệt** (cần nung nóng liên tục).
- **b) Phản ứng đốt cháy $\text{CH}_4(g)$ (theo $E_b$):**
  - Tổng $E_b(\text{cđ}) = 4 \cdot 414 + 2 \cdot 498 = 1656 + 996 = 2652\text{ kJ}$.
  - Tổng $E_b(\text{sp}) = 2 \cdot 799 + 4 \cdot 464 = 1598 + 1856 = 3454\text{ kJ}$.
  $$\Delta_r H_{298}^\circ = 2652 - 3454 = -802\text{ (kJ)} < 0.$$
  Kết luận: Phản ứng **tỏa nhiệt mạnh** ($802\text{ kJ}$ cho mỗi mol methane cháy).""",
            },
            {
                "source_label": "Vận dụng cao · Bài 3 (Hóa 10)",
                "prompt_markdown": r"Phản ứng đốt cháy hoàn toàn khí propane ($\text{C}_3\text{H}_8,\; M = 44$) trong bình gas dân dụng: $\text{C}_3\text{H}_8(g) + 5\text{O}_2(g) \to 3\text{CO}_2(g) + 4\text{H}_2\text{O}(l)$. Biết $\Delta_f H_{298}^\circ$ ($\text{kJ/mol}$) của $\text{C}_3\text{H}_8(g) = -105$, $\text{CO}_2(g) = -393{,}5$, $\text{H}_2\text{O}(l) = -285{,}8$. a) Tính $\Delta_r H_{298}^\circ$ của phản ứng. b) Để đun sôi $2\text{ kg}$ nước từ $25^\circ\text{C}$ lên $100^\circ\text{C}$ (nhiệt dung riêng của nước $c = 4{,}2\text{ kJ/(kg}\cdot\text{K)}$, hiệu suất truyền nhiệt đạt $63\%$), cần đốt cháy bao nhiêu gam propane?",
                "hint_markdown": r"Nhớ $\Delta_f H_{298}^\circ(\text{O}_2, g) = 0$. Ở câu b, tính nhiệt lượng nước cần thu $Q_{\text{ích}} = m c \Delta t$, sau đó tính $Q_{\text{tỏa}} = \frac{Q_{\text{ích}}}{0{,}63}$ rồi suy ra số mol và khối lượng propane.",
                "solution_markdown": r"""- **a) Tính biến thiên enthalpy chuẩn của phản ứng:**
  $$\Delta_r H_{298}^\circ = \big[3(-393{,}5) + 4(-285{,}8)\big] - \big[(-105) + 5 \cdot 0\big]$$
  $$\Delta_r H_{298}^\circ = (-1180{,}5 - 1143{,}2) + 105 = -2218{,}7\text{ (kJ)}.$$
  Như vậy đốt cháy $1\text{ mol }\text{C}_3\text{H}_8$ tỏa ra $2218{,}7\text{ kJ}$.
- **b) Tính khối lượng propane cần đốt:**
  - Nhiệt lượng có ích cần để đun sôi $2\text{ kg}$ nước:
    $$Q_{\text{ích}} = m \cdot c \cdot \Delta t = 2 \cdot 4{,}2 \cdot (100 - 25) = 630\text{ (kJ)}.$$
  - Do hiệu suất truyền nhiệt là $63\%$, tổng nhiệt lượng phản ứng cháy phải tỏa ra là:
    $$Q_{\text{tỏa}} = \frac{630}{0{,}63} = 1000\text{ (kJ)}.$$
  - Số mol và khối lượng propane cần dùng:
    $$n_{\text{C}_3\text{H}_8} = \frac{1000}{2218{,}7} \approx 0{,}4507\text{ mol} \;\Longrightarrow\; m_{\text{C}_3\text{H}_8} \approx 0{,}4507 \cdot 44 \approx 19{,}83\text{ (g)}.$$""",
            },
        ],
        "quiz": [
            _mc(
                r"Khi tính biến thiên enthalpy chuẩn $\Delta_r H_{298}^\circ$ của phản ứng khí theo **năng lượng liên kết ($E_b$)**, công thức đúng là:",
                [
                    r"$\Delta_r H_{298}^\circ = \sum E_b(\text{sản phẩm}) - \sum E_b(\text{chất đầu})$",
                    r"$\Delta_r H_{298}^\circ = \sum E_b(\text{chất đầu}) - \sum E_b(\text{sản phẩm})$",
                    r"$\Delta_r H_{298}^\circ = \sum E_b(\text{chất đầu}) + \sum E_b(\text{sản phẩm})$",
                    r"$\Delta_r H_{298}^\circ = \sum \Delta_f H_{298}^\circ(\text{chất đầu}) - \sum \Delta_f H_{298}^\circ(\text{sản phẩm})$",
                ],
                1,
                r"Phá vỡ liên kết chất đầu cần thu năng lượng ($+$), tạo liên kết sản phẩm giải phóng năng lượng ($-$), nên lấy $\sum E_b(\text{cđ}) - \sum E_b(\text{sp})$.",
            ),
            _mc(
                r"Chất nào sau đây có enthalpy tạo thành chuẩn $\Delta_f H_{298}^\circ = 0\text{ kJ/mol}$?",
                [r"$\text{O}_3(g)$", r"$\text{CO}_2(g)$", r"$\text{O}_2(g)$", r"$\text{H}_2\text{O}(l)$"],
                2,
                r"$\text{O}_2(g)$ là dạng đơn chất bền vững nhất của oxygen ở $25^\circ\text{C}, 1\text{ bar}$ nên có $\Delta_f H_{298}^\circ = 0$.",
            ),
            _mc(
                r"Một phân tử ethanol ($\text{CH}_3-\text{CH}_2-\text{OH}$) chứa số lượng từng loại liên kết là:",
                [
                    r"$6\text{ C}-\text{H},\; 1\text{ C}-\text{C},\; 1\text{ C}-\text{O}$",
                    r"$5\text{ C}-\text{H},\; 1\text{ C}-\text{C},\; 1\text{ C}-\text{O},\; 1\text{ O}-\text{H}$",
                    r"$5\text{ C}-\text{H},\; 2\text{ C}-\text{C},\; 1\text{ O}-\text{H}$",
                    r"$4\text{ C}-\text{H},\; 1\text{ C}-\text{C},\; 1\text{ C=O},\; 1\text{ O}-\text{H}$",
                ],
                1,
                r"Khai triển $\text{CH}_3-\text{CH}_2-\text{O}-\text{H}$ gồm $5$ liên kết $\text{C}-\text{H}$, $1\text{ C}-\text{C}$, $1\text{ C}-\text{O}$ và $1\text{ O}-\text{H}$.",
            ),
            _mc(
                r"Cho phản ứng $\text{N}_2(g) + 3\text{H}_2(g) \to 2\text{NH}_3(g)$ có $\Delta_r H_{298}^\circ = -91{,}8\text{ kJ}$. Enthalpy tạo thành chuẩn $\Delta_f H_{298}^\circ$ của khí $\text{NH}_3(g)$ bằng:",
                [
                    r"$-91{,}8\text{ kJ/mol}$",
                    r"$+91{,}8\text{ kJ/mol}$",
                    r"$-45{,}9\text{ kJ/mol}$",
                    r"$-183{,}6\text{ kJ/mol}$",
                ],
                2,
                r"Phản ứng tạo thành $2\text{ mol }\text{NH}_3(g)$ từ đơn chất bền nên $\Delta_f H_{298}^\circ(\text{NH}_3, g) = \frac{-91{,}8}{2} = -45{,}9\text{ kJ/mol}$.",
            ),
            _tf(
                r"Xét hai phương pháp tính biến thiên enthalpy chuẩn $\Delta_r H_{298}^\circ$ của phản ứng hóa học. Xác định tính đúng/sai của các phát biểu sau:",
                [
                    r"Khi tính theo $\Delta_f H_{298}^\circ$, luôn lấy tổng enthalpy tạo thành chuẩn của sản phẩm trừ tổng của chất đầu (đã nhân hệ số cân bằng).",
                    r"Có thể áp dụng trực tiếp công thức năng lượng liên kết $E_b$ cho phản ứng $\text{CaCO}_3(s) \to \text{CaO}(s) + \text{CO}_2(g)$.",
                    r"Khi đảo chiều một phương trình nhiệt hóa học, giá trị $\Delta_r H_{298}^\circ$ giữ nguyên độ lớn và đổi dấu.",
                    r"Mọi đơn chất ở bất kì dạng thù hình hay trạng thái nào (như $\text{O}_3(g)$ hoặc $\text{Br}_2(g)$) đều có $\Delta_f H_{298}^\circ = 0$.",
                ],
                [True, False, True, False],
                r"a) Đúng | b) Sai (công thức $E_b$ chỉ áp dụng khi tất cả các chất đều ở thể khí và có liên kết cộng hóa trị) | c) Đúng | d) Sai (chỉ đơn chất ở dạng bền vững nhất tại $25^\circ\text{C}, 1\text{ bar}$ mới có $\Delta_f H_{298}^\circ = 0$).",
            ),
            _sa(
                r"Cho phản ứng $\text{H}_2(g) + \text{F}_2(g) \to 2\text{HF}(g)$ với $E_b(\text{H}-\text{H}) = 436$, $E_b(\text{F}-\text{F}) = 159$ và $E_b(\text{H}-\text{F}) = 565\text{ kJ/mol}$. Tính biến thiên enthalpy chuẩn $\Delta_r H_{298}^\circ$ (đơn vị $\text{kJ}$) của phản ứng trên.",
                ["-535"],
                -535.0,
                r"$\Delta_r H_{298}^\circ = 436 + 159 - 2 \cdot 565 = 595 - 1130 = -535\text{ kJ}$.",
                unit="kJ",
            ),
            _sa(
                r"Cho phản ứng khử quặng sắt: $\text{Fe}_2\text{O}_3(s) + 3\text{CO}(g) \to 2\text{Fe}(s) + 3\text{CO}_2(g)$. Biết $\Delta_f H_{298}^\circ$ ($\text{kJ/mol}$) của $\text{Fe}_2\text{O}_3(s) = -824$, $\text{CO}(g) = -110{,}5$, $\text{CO}_2(g) = -393{,}5$. Tính biến thiên enthalpy chuẩn $\Delta_r H_{298}^\circ$ (đơn vị $\text{kJ}$) của phản ứng.",
                ["-25"],
                -25.0,
                r"$\Delta_r H_{298}^\circ = [2 \cdot 0 + 3(-393{,}5)] - [-824 + 3(-110{,}5)] = -1180{,}5 - (-1155{,}5) = -25\text{ kJ}$.",
                unit="kJ",
            ),
        ],
    },
    # =========================================================================
    # CHƯƠNG VI: TỐC ĐỘ PHẢN ỨNG HÓA HỌC
    # =========================================================================
    {
        "id": "chem-10-kntt-4",
        "subject_id": "chemistry",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương VI: Tốc độ phản ứng hóa học",
        "title": "Tốc độ phản ứng hóa học & Các yếu tố ảnh hưởng",
        "summary": "Tốc độ trung bình v̄, Định luật tác dụng khối lượng v = k C_A^a C_B^b, hằng số tốc độ k, 5 yếu tố ảnh hưởng tốc độ phản ứng (nồng độ, áp suất, nhiệt độ, diện tích bề mặt, chất xúc tác & năng lượng hoạt hóa Ea) và quy tắc Van't Hoff.",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1006,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Nắm vững khái niệm và công thức **tốc độ trung bình ($\overline{v}$)**, viết đúng biểu thức tốc độ tức thời theo **Định luật tác dụng khối lượng** ($v = k \cdot C_A^a \cdot C_B^b$); giải thích cơ chế vi mô của **5 yếu tố ảnh hưởng đến tốc độ phản ứng** (nồng độ, áp suất, nhiệt độ, diện tích bề mặt, chất xúc tác) và tính toán thành thạo bài toán **hệ số nhiệt độ Van't Hoff ($\gamma$)**.

![Sơ đồ 5 yếu tố ảnh hưởng tốc độ phản ứng, năng lượng hoạt hóa Ea có xúc tác và quy tắc Van't Hoff](/diagrams/chemistry/chem-10-kntt-4.svg)

### 2. Kiến thức cốt lõi & Bản chất hóa học

> **[Định nghĩa]** **Tốc độ phản ứng hóa học** là đại lượng đặc trưng cho sự biến thiên nồng độ của một trong các chất phản ứng hoặc sản phẩm trong một đơn vị thời gian (thường tính bằng $\text{mol/(L}\cdot\text{s)}$ hay $\text{M/s}$). Theo **thuyết va chạm**, phản ứng chỉ xảy ra khi các hạt chất phản ứng va chạm **đúng hướng** và có động năng đủ lớn để vượt qua **năng lượng hoạt hóa ($E_a$)** (gọi là va chạm hiệu quả).

#### 2.1. Tốc độ trung bình & Định luật tác dụng khối lượng

Xét phản ứng hóa học tổng quát: $a\text{A} + b\text{B} \to m\text{M} + n\text{N}$.

- **Tốc độ trung bình ($\overline{v}$):** Nồng độ chất đầu giảm ($\Delta C < 0$) nên đặt dấu trừ phía trước; chia cho hệ số tỉ lượng để thu được cùng một giá trị $\overline{v} > 0$ bất kể đo theo chất nào.
- **Định luật tác dụng khối lượng (cho phản ứng đơn giản / sơ cấp):** Tốc độ tức thời tỉ lệ thuận với tích nồng độ các chất phản ứng với số mũ bằng hệ số tỉ lượng của chúng. **Hằng số tốc độ $k$** chính là tốc độ phản ứng khi nồng độ các chất đầu đều bằng $1\text{ M}$; giá trị $k$ **chỉ phụ thuộc vào bản chất chất phản ứng, nhiệt độ và chất xúc tác** (không phụ thuộc nồng độ!).

**Công thức tốc độ trung bình của phản ứng:**
$$\overline{v} = -\frac{1}{a}\frac{\Delta C_A}{\Delta t} = -\frac{1}{b}\frac{\Delta C_B}{\Delta t} = +\frac{1}{m}\frac{\Delta C_M}{\Delta t} = +\frac{1}{n}\frac{\Delta C_N}{\Delta t}$$

**Biểu thức tốc độ tức thời (Định luật tác dụng khối lượng):**
$$v = k \cdot C_A^a \cdot C_B^b$$

**Quy tắc hệ số nhiệt độ Van't Hoff ($\gamma \in [2; 4]$):**
$$\frac{v_{T_2}}{v_{T_1}} = \frac{t_1}{t_2} = \gamma^{\frac{T_2 - T_1}{10}}$$

#### 2.2. Năm yếu tố ảnh hưởng đến tốc độ phản ứng

| Yếu tố ảnh hưởng | Cơ chế tác động ở cấp độ phân tử | Ví dụ thực tiễn điển hình |
| :--- | :--- | :--- |
| **1. Nồng độ** | Tăng nồng độ $\to$ tăng mật độ hạt trong một đơn vị thể tích $\to$ tăng tần số va chạm hiệu quả $\to v$ tăng | Que đóm tàn đỏ bùng cháy mạnh khi đưa vào bình khí $\text{O}_2$ nguyên chất ($100\%$) so với không khí ($21\%$) |
| **2. Áp suất** *(chỉ với chất khí)* | Tăng áp suất (nén thể tích) $\to$ tăng nồng độ chất khí $\to$ tăng va chạm hiệu quả $\to v$ tăng | Nén hỗn hợp khí $\text{N}_2$ và $\text{H}_2$ ở áp suất cao ($200\text{ bar}$) trong tổng hợp $\text{NH}_3$ |
| **3. Nhiệt độ** | Tăng $T$ $\to$ tăng tốc độ chuyển động và **tăng mạnh tỉ lệ hạt có năng lượng $\ge E_a$** $\to v$ tăng theo quy tắc Van't Hoff | Nấu thức ăn trong nồi áp suất (nhiệt độ sôi cao hơn $100^\circ\text{C}$) nhanh chín; bảo quản thực phẩm trong tủ lạnh để hãm phân hủy |
| **4. Diện tích bề mặt** *(chất rắn)* | Nghiền nhỏ / đập vụn chất rắn $\to$ tăng diện tích tiếp xúc giữa các pha $\to v$ tăng | Chẻ nhỏ củi trước khi đốt; dùng đá vôi dạng bột tác dụng $\text{HCl}$ sủi bọt nhanh hơn đá vôi dạng viên |
| **5. Chất xúc tác** | Mở con đường phản ứng mới có **năng lượng hoạt hóa $E_a$ thấp hơn** $\to$ tăng vọt tỉ lệ va chạm hiệu quả $\to v$ tăng | Dùng $\text{MnO}_2$ đẩy nhanh phân hủy $\text{H}_2\text{O}_2$; **enzyme** trong cơ thể xúc tác tiêu hóa ở $37^\circ\text{C}$ |

> **[Công thức trọng tâm]** Quan hệ giữa tốc độ và thời gian hoàn thành phản ứng: Khi tốc độ tăng $K$ lần thì thời gian để phản ứng kết thúc **giảm đi $K$ lần** ($t_2 = \frac{t_1}{K}$). Với chất rắn nguyên chất tham gia phản ứng (ví dụ $\text{C}(s) + \text{O}_2(g) \to \text{CO}_2(g)$), nồng độ chất rắn không đổi nên **không đưa vào biểu thức tốc độ** ($v = k \cdot C_{\text{O}_2}$).

### 3. Phân dạng bài tập & Phương pháp giải

1. **Dạng 1: Tính tốc độ trung bình và biến thiên nồng độ.**
   - *Bước 1:* Xác định chất đo là chất đầu ($\Delta C = C_2 - C_1 < 0$, dùng dấu trừ) hay sản phẩm ($\Delta C > 0$, dùng dấu cộng).
   - *Bước 2:* Chia cho hệ số tỉ lượng để tìm $\overline{v}$, rồi suy ra tốc độ tiêu thụ hoặc tạo thành của bất kì chất nào khác trong phương trình.
2. **Dạng 2: Xét sự thay đổi tốc độ theo nồng độ / áp suất.**
   - *Bước 1:* Viết biểu thức $v = k \cdot C_A^a \cdot C_B^b$ (bỏ qua mọi chất rắn).
   - *Bước 2:* Khi tăng áp suất hỗn hợp khí lên $p$ lần (bằng cách nén thể tích giảm $p$ lần ở nhiệt độ không đổi), **nồng độ của mọi chất khí đều tăng $p$ lần**, nên $v$ tăng $p^{a + b}$ lần!
3. **Dạng 3: Bài toán hệ số nhiệt độ Van't Hoff ($\gamma$).**
   - *Bước 1:* Tính số bậc tăng $10^\circ\text{C}$: $m = \frac{T_2 - T_1}{10}$.
   - *Bước 2:* Dùng $\frac{v_2}{v_1} = \gamma^m$ để tìm tỉ số tốc độ, thời gian kết thúc $t_2 = \frac{t_1}{\gamma^m}$, hoặc giải phương trình mũ tìm $T_2$ / $\gamma$.

> **[Ví dụ minh họa]** Một phản ứng có hệ số nhiệt độ Van't Hoff $\gamma = 2$. Ở $30^\circ\text{C}$, phản ứng kết thúc sau $40\text{ phút}$. Hỏi ở $60^\circ\text{C}$ phản ứng kết thúc sau bao nhiêu phút?
> • **Bước 1:** Tính tỉ số tốc độ khi tăng từ $30^\circ\text{C}$ lên $60^\circ\text{C}$: $\frac{v_{60}}{v_{30}} = 2^{\frac{60 - 30}{10}} = 2^3 = 8$ lần.
> • **Bước 2:** Tốc độ tăng $8$ lần nên thời gian phản ứng giảm $8$ lần: $t_{60} = \frac{40}{8} = 5\text{ phút}$.

### 4. Mẹo giải nhanh, Bẫy đề thi & Ứng dụng thực tế

> **[Mẹo giải nhanh]**
> • **Phân biệt nhanh $v$ và $k$:** Thay đổi **nồng độ / áp suất / diện tích bề mặt** làm thay đổi tốc độ $v$ nhưng **giữ nguyên hằng số tốc độ $k$**; chỉ có thay đổi **nhiệt độ** (hoặc dùng xúc tác) mới làm thay đổi $k$!
> • **Kiểm tra bài toán Van't Hoff theo chiều thời gian:** Nhiệt độ **tăng** $\Rightarrow$ phản ứng chạy **nhanh hơn** $\Rightarrow$ thời gian $t$ **phải nhỏ hơn** (nếu ra $t_2 > t_1$ là chắc chắn đã nhân nhầm thay vì chia!).

> **[Bẫy & Sai lầm thường gặp]**
> • **Bẫy 1 — Cho rằng chất xúc tác bị tiêu hao hoặc làm đổi $\Delta_r H$:** Chất xúc tác tham gia tương tác trung gian để hạ $E_a$ nhưng **được hoàn nguyên về lượng và chất** sau phản ứng, và hoàn toàn **không làm thay đổi $\Delta_r H$** của phản ứng.
> • **Bẫy 2 — Đưa chất rắn vào biểu thức $v = k \cdot C_A^a \cdot C_B^b$:** Với phản ứng $\text{Fe}(s) + 2\text{HCl}(aq) \to \text{FeCl}_2(aq) + \text{H}_2(g)$, không viết $C_{\text{Fe}}$ vào biểu thức tốc độ.
> • **Bẫy 3 — Tăng áp suất với phản ứng không có chất khí:** Áp suất hầu như **không ảnh hưởng** đến tốc độ phản ứng chỉ gồm chất rắn và chất lỏng (vì chất rắn, lỏng gần như không nén được).
> • **Bẫy 4 — Quên chia cho hệ số tỉ lượng khi tính $\overline{v}$:** Trong $2\text{N}_2\text{O}_5 \to 4\text{NO}_2 + \text{O}_2$, tốc độ trung bình của phản ứng bằng $\frac{1}{2}$ tốc độ tiêu thụ $\text{N}_2\text{O}_5$ và bằng $\frac{1}{4}$ tốc độ tạo thành $\text{NO}_2$.

> **[Ứng dụng thực tế]** Bộ **chuyển đổi xúc tác (catalytic converter)** gắn trên ống xả ô tô chứa hợp kim $\text{Pt}/\text{Pd}/\text{Rh}$ phủ trên mạng tổ ong (tăng cực đại diện tích bề mặt tiếp xúc) giúp chuyển hóa nhanh khí độc $\text{CO}, \text{NO}_x$ thành $\text{CO}_2, \text{N}_2$ vô hại. Trong y sinh và công nghiệp thực phẩm, **enzyme** là chất xúc tác sinh học giúp hàng nghìn phản ứng trao đổi chất diễn ra tức thì ở $37^\circ\text{C}$.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 10)",
                "prompt_markdown": r"Cho phản ứng phân hủy $\text{N}_2\text{O}_5$: $2\text{N}_2\text{O}_5(g) \to 4\text{NO}_2(g) + \text{O}_2(g)$. Trong $100\text{ giây}$ đầu tiên, nồng độ khí $\text{N}_2\text{O}_5$ giảm từ $0{,}20\text{ M}$ xuống $0{,}16\text{ M}$. a) Tính tốc độ trung bình của phản ứng trong khoảng thời gian trên. b) Tính tốc độ trung bình tạo thành khí $\text{NO}_2$ trong cùng khoảng thời gian.",
                "hint_markdown": r"Áp dụng $\overline{v} = -\frac{1}{2}\cdot\frac{\Delta C_{\text{N}_2\text{O}_5}}{\Delta t}$. Từ $\overline{v} = +\frac{1}{4}\cdot\frac{\Delta C_{\text{NO}_2}}{\Delta t}$, nhân $4$ để ra tốc độ tạo thành $\text{NO}_2$.",
                "solution_markdown": r"""- **a) Tốc độ trung bình của phản ứng:**
  $$\overline{v} = -\frac{1}{2}\cdot\frac{C_2 - C_1}{\Delta t} = -\frac{1}{2}\cdot\frac{0{,}16 - 0{,}20}{100} = 2 \times 10^{-4}\text{ (M/s)}.$$
- **b) Tốc độ trung bình tạo thành khí $\text{NO}_2$:**
  - Theo định nghĩa: $\overline{v} = +\frac{1}{4}\cdot\frac{\Delta C_{\text{NO}_2}}{\Delta t}$.
  - Suy ra tốc độ tạo thành $\text{NO}_2$:
    $$\frac{\Delta C_{\text{NO}_2}}{\Delta t} = 4 \cdot \overline{v} = 4 \cdot (2 \times 10^{-4}) = 8 \times 10^{-4}\text{ (M/s)}.$$""",
            },
            {
                "source_label": "Vận dụng · Bài 2 (Hóa 10)",
                "prompt_markdown": r"Cho phản ứng đơn giản: $2\text{NO}(g) + \text{O}_2(g) \to 2\text{NO}_2(g)$ có biểu thức tốc độ $v = k \cdot C_{\text{NO}}^2 \cdot C_{\text{O}_2}$. Hỏi tốc độ phản ứng thay đổi như thế nào (ở nhiệt độ không đổi) khi: a) Tăng nồng độ $\text{NO}$ lên $3$ lần và giữ nguyên nồng độ $\text{O}_2$. b) Nén thể tích bình phản ứng giảm đi một nửa (tăng áp suất chung của hệ khí lên $2$ lần).",
                "hint_markdown": r"Ở câu b, nén thể tích bình giảm một nửa làm nồng độ của **cả hai chất khí** $\text{NO}$ và $\text{O}_2$ đều tăng lên $2$ lần.",
                "solution_markdown": r"""- **a) Tăng $C_{\text{NO}}$ lên $3$ lần, giữ nguyên $C_{\text{O}_2}$:**
  $$v_1 = k \cdot (3C_{\text{NO}})^2 \cdot C_{\text{O}_2} = 9 \cdot k \cdot C_{\text{NO}}^2 \cdot C_{\text{O}_2} = 9v_0.$$
  Vậy tốc độ phản ứng **tăng $9$ lần**.
- **b) Nén thể tích bình còn $\frac{1}{2}$ (áp suất tăng $2$ lần):**
  - Nồng độ cả $\text{NO}$ và $\text{O}_2$ đều tăng gấp đôi: $C'_{\text{NO}} = 2C_{\text{NO}}$ và $C'_{\text{O}_2} = 2C_{\text{O}_2}$.
  - Thay vào biểu thức tốc độ:
    $$v_2 = k \cdot (2C_{\text{NO}})^2 \cdot (2C_{\text{O}_2}) = 4 \cdot 2 \cdot v_0 = 8v_0.$$
  Vậy tốc độ phản ứng **tăng $8$ lần**.""",
            },
            {
                "source_label": "Vận dụng cao · Bài 3 (Hóa 10)",
                "prompt_markdown": r"Một phản ứng hóa học có hệ số nhiệt độ Van't Hoff $\gamma = 2{,}5$. a) Ở $20^\circ\text{C}$, phản ứng hoàn thành sau $50\text{ phút}$. Hỏi ở $40^\circ\text{C}$, phản ứng hoàn thành trong bao nhiêu phút? b) Muốn tốc độ phản ứng tăng gấp $15{,}625$ lần so với ở $20^\circ\text{C}$ thì cần nâng nhiệt độ lên bao nhiêu độ C?",
                "hint_markdown": r"Sử dụng công thức Van't Hoff $\frac{v_2}{v_1} = \frac{t_1}{t_2} = \gamma^{(T_2 - T_1)/10}$. Ở câu b, nhận xét $15{,}625 = 2{,}5^3$.",
                "solution_markdown": r"""- **a) Thời gian hoàn thành phản ứng ở $40^\circ\text{C}$:**
  - Tỉ số tốc độ:
    $$\frac{v_{40}}{v_{20}} = 2{,}5^{\frac{40 - 20}{10}} = 2{,}5^2 = 6{,}25\text{ lần}.$$
  - Vì thời gian hoàn thành tỉ lệ nghịch với tốc độ:
    $$t_{40} = \frac{t_{20}}{6{,}25} = \frac{50}{6{,}25} = 8\text{ (phút)}.$$
- **b) Tìm nhiệt độ $T$ để tốc độ tăng $15{,}625$ lần:**
  $$2{,}5^{\frac{T - 20}{10}} = 15{,}625 = 2{,}5^3 \;\Longrightarrow\; \frac{T - 20}{10} = 3 \;\Longrightarrow\; T = 50^\circ\text{C}.$$""",
            },
        ],
        "quiz": [
            _mc(
                r"Theo Định luật tác dụng khối lượng, biểu thức tốc độ tức thời của phản ứng đơn giản $2\text{A}(g) + \text{B}(g) \to \text{C}(g)$ là:",
                [
                    r"$v = k \cdot C_A \cdot C_B$",
                    r"$v = k \cdot C_A^2 \cdot C_B$",
                    r"$v = k \cdot C_A \cdot C_B^2$",
                    r"$v = k \cdot 2C_A \cdot C_B$",
                ],
                1,
                r"Số mũ nồng độ trong phản ứng sơ cấp bằng đúng hệ số tỉ lượng của từng chất phản ứng: $v = k \cdot C_A^2 \cdot C_B$.",
            ),
            _mc(
                r"Yếu tố nào sau đây **không làm thay đổi** giá trị hằng số tốc độ phản ứng $k$?",
                [
                    r"Nhiệt độ của phản ứng",
                    r"Bản chất của các chất phản ứng",
                    r"Nồng độ các chất tham gia phản ứng",
                    r"Sự có mặt của chất xúc tác",
                ],
                2,
                r"Hằng số tốc độ $k$ chỉ phụ thuộc vào bản chất chất phản ứng, nhiệt độ và xúc tác; không phụ thuộc nồng độ.",
            ),
            _mc(
                r"Chất xúc tác làm tăng tốc độ phản ứng chủ yếu bằng cách nào sau đây?",
                [
                    r"Làm tăng nồng độ các chất phản ứng",
                    r"Làm giảm năng lượng hoạt hóa $E_a$ của phản ứng",
                    r"Làm tăng biến thiên enthalpy $\Delta_r H$ của phản ứng",
                    r"Làm tăng nhiệt độ tự nhiên của hỗn hợp phản ứng",
                ],
                1,
                r"Chất xúc tác dẫn phản ứng theo con đường mới có năng lượng hoạt hóa $E_a$ thấp hơn, làm tăng mạnh tỉ lệ va chạm hiệu quả.",
            ),
            _mc(
                r"Hành động thực tế nào sau đây nhằm tăng tốc độ phản ứng bằng cách tăng **diện tích bề mặt tiếp xúc**?",
                [
                    r"Cho thức ăn vào tủ lạnh để bảo quản lâu hơn",
                    r"Chẻ nhỏ củi trước khi xếp vào bếp đốt",
                    r"Dùng men vi sinh để lên men làm sữa chua",
                    r"Thổi khí oxygen tinh khiết vào lò luyện thép",
                ],
                1,
                r"Chẻ nhỏ củi làm tăng diện tích tiếp xúc giữa chất rắn (củi) và khí oxygen trong không khí, giúp lửa cháy mạnh hơn.",
            ),
            _tf(
                r"Xét các yếu tố ảnh hưởng đến tốc độ phản ứng hóa học. Xác định tính đúng/sai của các phát biểu sau:",
                [
                    r"Tăng áp suất luôn làm tăng mạnh tốc độ của mọi phản ứng, kể cả phản ứng chỉ gồm chất rắn và chất lỏng.",
                    r"Trong phản ứng $\text{CaCO}_3(s) + 2\text{HCl}(aq) \to \text{CaCl}_2(aq) + \text{CO}_2(g) + \text{H}_2\text{O}(l)$, nghiền nhỏ đá vôi $\text{CaCO}_3$ làm tăng tốc độ thoát khí.",
                    r"Chất xúc tác bị tiêu hao dần trong quá trình phản ứng nên khối lượng xúc tác sau phản ứng luôn nhỏ hơn ban đầu.",
                    r"Với phản ứng có hệ số nhiệt độ Van't Hoff $\gamma = 2$, khi tăng nhiệt độ từ $25^\circ\text{C}$ lên $55^\circ\text{C}$ thì tốc độ phản ứng tăng $8$ lần.",
                ],
                [False, True, False, True],
                r"a) Sai (áp suất chỉ ảnh hưởng đáng kể đến phản ứng có chất khí tham gia) | b) Đúng (tăng diện tích bề mặt tiếp xúc) | c) Sai (chất xúc tác không bị tiêu hao sau phản ứng) | d) Đúng ($2^{(55 - 25)/10} = 2^3 = 8$ lần).",
            ),
            _sa(
                r"Cho phản ứng đơn giản $2\text{SO}_2(g) + \text{O}_2(g) \to 2\text{SO}_3(g)$. Khi tăng đồng thời nồng độ $\text{SO}_2$ lên $2$ lần và nồng độ $\text{O}_2$ lên $3$ lần (nhiệt độ không đổi), tốc độ phản ứng tăng lên bao nhiêu lần?",
                ["12"],
                12.0,
                r"$v = k \cdot C_{\text{SO}_2}^2 \cdot C_{\text{O}_2} \Rightarrow$ tốc độ tăng $2^2 \cdot 3 = 12$ lần.",
                unit="lần",
            ),
            _sa(
                r"Một phản ứng hóa học có hệ số nhiệt độ Van't Hoff $\gamma = 3$. Ở $20^\circ\text{C}$, phản ứng kết thúc sau $54\text{ phút}$. Hỏi ở $50^\circ\text{C}$, phản ứng kết thúc sau bao nhiêu phút?",
                ["2"],
                2.0,
                r"Tốc độ tăng $3^{(50 - 20)/10} = 3^3 = 27$ lần $\Rightarrow$ thời gian kết thúc giảm còn $\frac{54}{27} = 2\text{ phút}$.",
                unit="phút",
            ),
        ],
    },
    # =========================================================================
    # CHƯƠNG VII: NGUYÊN TỐ NHÓM VIIA – HALOGEN
    # =========================================================================
    {
        "id": "chem-10-cd-4",
        "subject_id": "chemistry",
        "grade": 10,
        "book_series": "ALL",
        "chapter": "Chương VII: Nguyên tố nhóm VIIA – Halogen",
        "title": "Đơn chất nhóm Halogen, Hydrogen Halide & Nhận biết ion Halide",
        "summary": "Cấu hình ns²np⁵, xu hướng biến đổi tính chất vật lí và tính oxi hóa giảm dần F₂ > Cl₂ > Br₂ > I₂, điều chế Cl₂ phòng thí nghiệm & công nghiệp, nước Javel, tính acid HF < HCl < HBr < HI, tính khử ion X⁻ và nhận biết bằng AgNO₃.",
        "has_lab": False,
        "sim_type": "none",
        "sim_config": {},
        "sort_order": 1007,
        "theory_markdown": r"""### 1. Mục tiêu & Tổng quan trực quan

> **[Mục tiêu]** Nắm vững cấu hình lớp vỏ $ns^2 np^5$, trạng thái – màu sắc và quy luật biến đổi **tính oxi hóa giảm dần** của đơn chất nhóm Halogen ($\text{F}_2 > \text{Cl}_2 > \text{Br}_2 > \text{I}_2$); hiểu rõ quy trình **điều chế $\text{Cl}_2$** trong phòng thí nghiệm và công nghiệp; giải thích được chiều tăng dần **tính acid của $\text{HX}$**, **tính khử của ion halide ($X^-$)** và **nhận biết các ion halide bằng dung dịch $\text{AgNO}_3$**.

![Sơ đồ xu hướng tính oxi hóa Halogen F₂→I₂, tính acid HX, tính khử X⁻ và phản ứng AgNO₃](/diagrams/chemistry/chem-10-cd-4.svg)

### 2. Kiến thức cốt lõi & Bản chất hóa học

> **[Định nghĩa]** **Nhóm Halogen (nhóm VIIA)** gồm các nguyên tố phi kim điển hình: fluorine ($\text{F}$), chlorine ($\text{Cl}$), bromine ($\text{Br}$), iodine ($\text{I}$) (và các nguyên tố phóng xạ $\text{At}, \text{Ts}$). Đều có cấu hình electron lớp ngoài cùng $ns^2 np^5$ ($7\text{ e}$) nên đặc trưng hóa học nổi bật là **tính oxi hóa mạnh** (dễ nhận $1\text{ e}$ tạo anion halide $X^-$ bền vững). Riêng **fluorine** có độ âm điện lớn nhất nên **chỉ có số oxi hóa $-1$** trong mọi hợp chất; còn $\text{Cl, Br, I}$ có các số oxi hóa $-1, +1, +3, +5, +7$.

#### 2.1. Đơn chất Halogen ($\text{X}_2$) & Điều chế Chlorine ($\text{Cl}_2$)

- **Tính chất vật lí:** Đi từ $\text{F}_2 \to \text{I}_2$, phân tử khối và tương tác Van der Waals tăng dần nên trạng thái chuyển từ khí $\to$ lỏng $\to$ rắn, màu sắc đậm dần và nhiệt độ nóng chảy, nhiệt độ sôi **tăng dần**: $\text{F}_2$ (khí, lục nhạt), $\text{Cl}_2$ (khí, vàng lục), $\text{Br}_2$ (lỏng, nâu đỏ), $\text{I}_2$ (rắn, đen tím, dễ thăng hoa).
- **Tính chất hóa học đặc trưng (Tính oxi hóa giảm dần: $\text{F}_2 > \text{Cl}_2 > \text{Br}_2 > \text{I}_2$):**
  - *Với kim loại:* $\text{Cl}_2, \text{Br}_2$ oxi hóa $\text{Fe}$ lên hóa trị cao nhất ($2\text{Fe} + 3\text{Cl}_2 \xrightarrow{t^\circ} 2\text{FeCl}_3$), riêng $\text{I}_2$ yếu hơn chỉ tạo $\text{FeI}_2$.
  - *Với $\text{H}_2$:* Mức độ phản ứng giảm nhanh: $\text{F}_2$ nổ ngay trong bóng tối ở $-252^\circ\text{C}$; $\text{Cl}_2$ cần ánh sáng/đốt; $\text{Br}_2$ đun nóng $200\text{–}400^\circ\text{C}$; $\text{I}_2$ phản ứng thuận nghịch cần đun nóng và xúc tác.
  - *Với nước:* $\text{F}_2$ phản ứng mãnh liệt giải phóng $\text{O}_2$ ($2\text{F}_2 + 2\text{H}_2\text{O} \to 4\text{HF} + \text{O}_2\uparrow$); $\text{Cl}_2$ phản ứng thuận nghịch tạo nước chlorine ($\text{Cl}_2 + \text{H}_2\text{O} \rightleftharpoons \text{HCl} + \text{HClO}$ có tính tẩy màu, diệt khuẩn mạnh).
  - *Với dung dịch kiềm:* Ở nhiệt độ thường tạo **nước Javel** (vừa oxi hóa vừa khử); ở $70\text{–}100^\circ\text{C}$ tạo chlorate ($3\text{Cl}_2 + 6\text{KOH} \xrightarrow{t^\circ} 5\text{KCl} + \text{KClO}_3 + 3\text{H}_2\text{O}$).
  - *Đẩy halogen yếu khỏi muối:* $\text{Cl}_2$ đẩy được $\text{Br}_2, \text{I}_2$; $\text{Br}_2$ đẩy được $\text{I}_2$ (chú ý $\text{I}_2$ làm xanh tím hồ tinh bột).

**Phản ứng tạo nước Javel (nhiệt độ thường):**
$$\text{Cl}_2 + 2\text{NaOH} \to \text{NaCl} + \text{NaClO} + \text{H}_2\text{O}$$

**Điều chế $\text{Cl}_2$ trong phòng thí nghiệm:**
$$\text{MnO}_2 + 4\text{HCl}_{\text{đặc}} \xrightarrow{t^\circ} \text{MnCl}_2 + \text{Cl}_2\uparrow + 2\text{H}_2\text{O}$$

**Điều chế $\text{Cl}_2$ trong công nghiệp (điện phân có màng ngăn):**
$$2\text{NaCl} + 2\text{H}_2\text{O} \xrightarrow{\text{đpdd có màng ngăn}} 2\text{NaOH} + \text{H}_2\uparrow + \text{Cl}_2\uparrow$$

#### 2.2. Hydrogen Halide ($\text{HX}$), Hydrohalic Acid & Nhận biết ion Halide ($X^-$)

- **Nhiệt độ sôi của $\text{HX}$:** $\text{HF}$ có nhiệt độ sôi **cao bất thường** ($19{,}5^\circ\text{C}$) nhờ tạo liên kết hydrogen bền giữa các phân tử; từ $\text{HCl} \to \text{HBr} \to \text{HI}$, nhiệt độ sôi tăng dần do tương tác Van der Waals tăng.
- **Tính acid & Tính khử:** Đi từ $\text{HF} \to \text{HI}$, bán kính halogen tăng mạnh làm liên kết $\text{H}-\text{X}$ dài và yếu dần, dễ phân li ra $\text{H}^+$ nên **tính acid tăng dần** ($\text{HF}$ yếu $< \text{HCl} < \text{HBr} < \text{HI}$) và **tính khử của ion $X^-$ tăng dần** ($\text{F}^- < \text{Cl}^- < \text{Br}^- < \text{I}^-$).

| Acid $\text{HX}$ | Tính acid trong nước | Tác dụng với $\text{H}_2\text{SO}_4$ đặc (muối rắn $\text{NaX}$) | Nhận biết $X^-$ bằng $\text{AgNO}_3$ |
| :--- | :--- | :--- | :--- |
| **$\text{HF}$** | **Acid yếu** (ăn mòn thủy tinh: $\text{SiO}_2 + 4\text{HF} \to \text{SiF}_4\uparrow + 2\text{H}_2\text{O}$) | Phản ứng trao đổi tạo $\text{HF}$ | Không kết tủa ($\text{AgF}$ tan tốt) |
| **$\text{HCl}$** | Acid mạnh | Phản ứng trao đổi tạo khí $\text{HCl}$ (không khử $\text{H}_2\text{SO}_4$) | $\text{AgCl}$ kết tủa **trắng** |
| **$\text{HBr}$** | Acid mạnh hơn $\text{HCl}$ | $\text{Br}^-$ khử $\text{H}_2\text{SO}_4$ đặc tạo khí **$\text{SO}_2$** và hơi **$\text{Br}_2$** | $\text{AgBr}$ kết tủa **vàng nhạt** |
| **$\text{HI}$** | Acid **mạnh nhất** trong dãy | $\text{I}^-$ khử mạnh $\text{H}_2\text{SO}_4$ đặc tạo khí **$\text{H}_2\text{S}$** và **$\text{I}_2$** | $\text{AgI}$ kết tủa **vàng đậm** |

**Thứ tự tính acid của $\text{HX}$ và tính khử của ion $X^-$:**
$$\text{HF} < \text{HCl} < \text{HBr} < \text{HI} \qquad;\qquad \text{F}^- < \text{Cl}^- < \text{Br}^- < \text{I}^-$$

> **[Công thức trọng tâm]** Bảo toàn khối lượng siêu tốc khi kim loại tác dụng với dung dịch $\text{HCl}$ giải phóng khí $\text{H}_2$: vì $n_{\text{Cl}^-\text{ (trong muối)}} = n_{\text{HCl}} = 2n_{\text{H}_2}$ nên khối lượng muối chloride khan luôn bằng **$m_{\text{muối}} = m_{\text{kim loại}} + 71 \cdot n_{\text{H}_2}$**!

### 3. Phân dạng bài tập & Phương pháp giải

1. **Dạng 1: Phân biệt ion halide ($\text{F}^-, \text{Cl}^-, \text{Br}^-, \text{I}^-$) và giải thích thí nghiệm điều chế $\text{Cl}_2$.**
   - *Bước 1:* Nhỏ dung dịch $\text{AgNO}_3$ vào $4$ mẫu thử $\to$ đọc ngay $4$ hiện tượng đặc trưng: không kết tủa ($\text{F}^-$), trắng ($\text{Cl}^-$), vàng nhạt ($\text{Br}^-$), vàng đậm ($\text{I}^-$).
   - *Bước 2:* Trong thí nghiệm điều chế $\text{Cl}_2$ tinh khiết khô: dẫn hỗn hợp khí lần lượt qua **bình 1 chứa $\text{NaCl}$ bão hòa** (giữ khí $\text{HCl}$ lẫn vào) $\to$ **bình 2 chứa $\text{H}_2\text{SO}_4$ đặc** (hút hơi nước) $\to$ thu khí bằng cách **đẩy không khí đặt ngửa bình** (vì $M_{\text{Cl}_2} = 71 > 29$) và nút miệng bình bằng **bông tẩm dung dịch $\text{NaOH}$** để hấp thụ $\text{Cl}_2$ độc dư.
2. **Dạng 2: Bài toán kim loại tác dụng acid $\text{HCl}$ và halogen đẩy halogen khỏi dung dịch muối.**
   - *Bước 1:* Với hỗn hợp kim loại + $\text{HCl}$, lập hệ khối lượng kim loại và bảo toàn electron ($\sum n \cdot n_{\text{KL}} = 2n_{\text{H}_2}$), dùng ngay $m_{\text{muối}} = m_{\text{KL}} + 71 n_{\text{H}_2}$.
   - *Bước 2:* Với phản ứng $\text{Cl}_2 + 2\text{NaBr} \to 2\text{NaCl} + \text{Br}_2$, mỗi $1\text{ mol }\text{Cl}_2$ phản ứng làm khối lượng muối khan giảm đi $2 \cdot (80 - 35{,}5) = 89\text{ g}$ (vì $\text{Br}_2$ bay hơi hết khi cô cạn!).

> **[Ví dụ minh họa]** Sục khí $\text{Cl}_2$ dư qua dung dịch $\text{KI}$ có chứa vài giọt hồ tinh bột. Nêu hiện tượng và viết phương trình hóa học.
> • **Bước 1:** Vì $\text{Cl}_2$ có tính oxi hóa mạnh hơn $\text{I}_2$ nên đẩy $\text{I}_2$ ra khỏi muối: $\text{Cl}_2 + 2\text{KI} \to 2\text{KCl} + \text{I}_2$.
> • **Bước 2:** Đơn chất $\text{I}_2$ sinh ra tác dụng với hồ tinh bột tạo phức hợp màu **xanh tím** đặc trưng, nên dung dịch chuyển ngay sang màu xanh tím.

### 4. Mẹo giải nhanh, Bẫy đề thi & Ứng dụng thực tế

> **[Mẹo giải nhanh]**
> • **Phân biệt nhanh $4$ kết tủa bạc halide:** Tăng dần sắc vàng theo chiều đi xuống nhóm VIIA: **$\text{AgF}$ (tan) $\to$ $\text{AgCl}$ (trắng) $\to$ $\text{AgBr}$ (vàng nhạt) $\to$ $\text{AgI}$ (vàng đậm)**!
> • **Thứ tự bình rửa khí $\text{Cl}_2$:** Luôn nhớ **"Rửa $\text{HCl}$ trước ($\text{NaCl}$ bão hòa), làm khô sau ($\text{H}_2\text{SO}_4$ đặc)"** — nếu đổi ngược thứ tự, khí $\text{Cl}_2$ đi qua nước muối sau cùng sẽ bị ẩm trở lại!

> **[Bẫy & Sai lầm thường gặp]**
> • **Bẫy 1 — Cho rằng $\text{F}_2$ đẩy được $\text{Cl}_2$ ra khỏi dung dịch $\text{NaCl}$:** Sai! Dù $\text{F}_2$ có tính oxi hóa mạnh nhất, khi sục vào dung dịch muối nó phản ứng mãnh liệt ngay với nước ($2\text{F}_2 + 2\text{H}_2\text{O} \to 4\text{HF} + \text{O}_2\uparrow$) nên không đẩy được $\text{Cl}_2$.
> • **Bẫy 2 — Nghĩ $\text{HF}$ là acid mạnh nhất vì $\text{F}$ có độ âm điện lớn nhất:** Sai ngược! Liên kết $\text{H}-\text{F}$ rất ngắn, năng lượng liên kết cực lớn ($565\text{ kJ/mol}$) và có liên kết hydrogen mạnh khiến $\text{HF}$ rất khó tách $\text{H}^+$, nên $\text{HF}$ là **acid yếu**.
> • **Bẫy 3 — Dùng $\text{H}_2\text{SO}_4$ đặc + $\text{NaBr}/\text{NaI}$ để điều chế $\text{HBr}/\text{HI}$:** Không được! Vì $\text{Br}^-$ và $\text{I}^-$ có tính khử mạnh sẽ khử $\text{H}_2\text{SO}_4$ đặc tạo $\text{SO}_2/\text{H}_2\text{S}$ lẫn $\text{Br}_2/\text{I}_2$ (chỉ dùng phương pháp sulfate để điều chế $\text{HCl}, \text{HF}$).
> • **Bẫy 4 — Quên màng ngăn khi điện phân dung dịch $\text{NaCl}$ công nghiệp:** Nếu không có màng ngăn xốp, $\text{Cl}_2$ sinh ra ở anode sẽ tác dụng ngay với $\text{NaOH}$ ở cathode tạo **nước Javel** ($\text{NaCl}, \text{NaClO}$) thay vì thu được $\text{Cl}_2$ và $\text{NaOH}$ riêng biệt.

> **[Ứng dụng thực tế]** Muối ăn $\text{NaCl}$ trộn thêm lượng nhỏ **$\text{KI}$ / $\text{KIO}_3$** (muối iod) giúp phòng chống bệnh bướu cổ và rối loạn tuyến giáp; **$\text{NaF}$** được bổ sung vào kem đánh răng giúp tái khoáng men răng chống sâu răng; **$\text{Cl}_2$** và nước Javel dùng khử trùng nước sinh hoạt, còn **$\text{HF}$** dùng khắc hoa văn nghệ thuật trên thủy tinh và sản xuất vi mạch silicon.""",
        "exercises": [
            {
                "source_label": "Cơ bản · Bài 1 (Hóa 10)",
                "prompt_markdown": r"Trong phòng thí nghiệm, cho $17{,}4\text{ g}\; \text{MnO}_2$ ($M = 87$) tác dụng hoàn toàn với lượng dư dung dịch $\text{HCl}$ đặc, đun nóng. a) Tính thể tích khí $\text{Cl}_2$ thu được ở điều kiện chuẩn ($24{,}79\text{ L/mol}$). b) Nêu rõ vai trò của bình dung dịch $\text{NaCl}$ bão hòa, bình $\text{H}_2\text{SO}_4$ đặc và bông tẩm dung dịch $\text{NaOH}$ trong sơ đồ điều chế $\text{Cl}_2$.",
                "hint_markdown": r"Viết phương trình $\text{MnO}_2 + 4\text{HCl}_{\text{đặc}} \xrightarrow{t^\circ} \text{MnCl}_2 + \text{Cl}_2\uparrow + 2\text{H}_2\text{O}$ để thấy $n_{\text{Cl}_2} = n_{\text{MnO}_2}$. Chú ý thứ tự làm sạch khí trước rồi mới làm khô.",
                "solution_markdown": r"""- **a) Tính thể tích khí $\text{Cl}_2$ thu được:**
  - Số mol $\text{MnO}_2$: $n_{\text{MnO}_2} = \frac{17{,}4}{87} = 0{,}2\text{ mol}$.
  - Phương trình hóa học:
    $$\text{MnO}_2 + 4\text{HCl}_{\text{đặc}} \xrightarrow{t^\circ} \text{MnCl}_2 + \text{Cl}_2\uparrow + 2\text{H}_2\text{O}$$
  - Theo tỉ lệ phương trình: $n_{\text{Cl}_2} = n_{\text{MnO}_2} = 0{,}2\text{ mol}$.
  - Thể tích khí $\text{Cl}_2$ ở đkc:
    $$V_{\text{Cl}_2} = 0{,}2 \cdot 24{,}79 = 4{,}958\text{ (L)}.$$
- **b) Vai trò các hóa chất phụ trợ trong bộ dụng cụ:**
  - **Bình dung dịch $\text{NaCl}$ bão hòa (đặt trước):** Hòa tan giữ lại khí $\text{HCl}$ bay hơi lẫn vào, đồng thời hạn chế $\text{Cl}_2$ tan trong nước.
  - **Bình $\text{H}_2\text{SO}_4$ đặc (đặt sau):** Hút ẩm (hơi nước) để thu được khí $\text{Cl}_2$ khô tinh khiết.
  - **Bông tẩm dung dịch $\text{NaOH}$ ở miệng bình thu:** Phản ứng hấp thụ khí $\text{Cl}_2$ dư ($\text{Cl}_2 + 2\text{NaOH} \to \text{NaCl} + \text{NaClO} + \text{H}_2\text{O}$), ngăn khí độc thoát ra môi trường phòng thí nghiệm.""",
            },
            {
                "source_label": "Vận dụng · Bài 2 (Hóa 10)",
                "prompt_markdown": r"Cho $11{,}9\text{ g}$ hỗn hợp gồm $\text{Al}$ ($M = 27$) và $\text{Zn}$ ($M = 65$) tác dụng vừa đủ với dung dịch $\text{HCl}$, sau phản ứng thu được $9{,}916\text{ L}$ khí $\text{H}_2$ (ở đkc, $24{,}79\text{ L/mol}$). a) Tính khối lượng mỗi kim loại trong hỗn hợp ban đầu. b) Tính tổng khối lượng muối chloride khan thu được sau khi cô cạn dung dịch.",
                "hint_markdown": r"Đặt $n_{\text{Al}} = x,\; n_{\text{Zn}} = y$, lập hệ phương trình từ tổng khối lượng $11{,}9\text{ g}$ và số mol $\text{H}_2$ ($1{,}5x + y = n_{\text{H}_2}$). Ở câu b có thể dùng công thức nhanh $m_{\text{muối}} = m_{\text{KL}} + 71 n_{\text{H}_2}$.",
                "solution_markdown": r"""- **a) Tính khối lượng mỗi kim loại:**
  - Số mol khí $\text{H}_2$: $n_{\text{H}_2} = \frac{9{,}916}{24{,}79} = 0{,}4\text{ mol}$.
  - Phương trình hóa học:
    $$2\text{Al} + 6\text{HCl} \to 2\text{AlCl}_3 + 3\text{H}_2\uparrow \qquad;\qquad \text{Zn} + 2\text{HCl} \to \text{ZnCl}_2 + \text{H}_2\uparrow$$
  - Gọi $x, y$ lần lượt là số mol $\text{Al}$ và $\text{Zn}$. Ta có hệ phương trình:
    $$27x + 65y = 11{,}9 \qquad \text{và} \qquad 1{,}5x + y = 0{,}4$$
  - Giải hệ: rút $y = 0{,}4 - 1{,}5x$ thế vào phương trình đầu $\Rightarrow 27x + 65(0{,}4 - 1{,}5x) = 11{,}9 \Rightarrow 70{,}5x = 14{,}1 \Rightarrow x = 0{,}2\text{ mol}$ và $y = 0{,}1\text{ mol}$.
  - Khối lượng mỗi kim loại: $m_{\text{Al}} = 0{,}2 \cdot 27 = 5{,}4\text{ g}$; $m_{\text{Zn}} = 0{,}1 \cdot 65 = 6{,}5\text{ g}$.
- **b) Tổng khối lượng muối chloride khan:**
  - Dùng công thức bảo toàn khối lượng:
    $$m_{\text{muối}} = m_{\text{KL}} + 71 \cdot n_{\text{H}_2} = 11{,}9 + 71 \cdot 0{,}4 = 40{,}3\text{ (g)}.$$
  *(Kiểm tra trực tiếp: $0{,}2 \cdot 133{,}5 + 0{,}1 \cdot 136 = 26{,}7 + 13{,}6 = 40{,}3\text{ g}$, khớp hoàn toàn!)*""",
            },
            {
                "source_label": "Vận dụng cao · Bài 3 (Hóa 10)",
                "prompt_markdown": r"a) Chỉ dùng một thuốc thử duy nhất, hãy trình bày cách nhận biết $4$ dung dịch không màu mất nhãn: $\text{NaF}$, $\text{NaCl}$, $\text{NaBr}$, $\text{NaI}$ và viết các phương trình hóa học xảy ra. b) Sục hoàn toàn $2{,}479\text{ L}$ khí $\text{Cl}_2$ (ở đkc) vào dung dịch chứa $0{,}3\text{ mol }\text{NaBr}$. Sau khi phản ứng xảy ra hoàn toàn, cô cạn dung dịch thu được bao nhiêu gam muối khan?",
                "hint_markdown": r"Thuốc thử duy nhất cho câu a là dung dịch $\text{AgNO}_3$. Ở câu b, kiểm tra xem $\text{Cl}_2$ hay $\text{NaBr}$ dư; lưu ý $\text{Br}_2$ sinh ra bay hơi hoàn toàn khi cô cạn, nên muối khan gồm $\text{NaCl}$ tạo thành và $\text{NaBr}$ dư.",
                "solution_markdown": r"""- **a) Nhận biết $4$ dung dịch bằng dung dịch $\text{AgNO}_3$:**
  - Lấy mỗi dung dịch một ít làm mẫu thử, nhỏ vài giọt dung dịch $\text{AgNO}_3$ vào từng mẫu:
    - Không có hiện tượng gì (vì $\text{AgF}$ tan tốt) $\Rightarrow$ **$\text{NaF}$**.
    - Xuất hiện kết tủa **trắng** $\Rightarrow$ **$\text{NaCl}$**: $\text{NaCl} + \text{AgNO}_3 \to \text{AgCl}\downarrow + \text{NaNO}_3$.
    - Xuất hiện kết tủa **vàng nhạt** $\Rightarrow$ **$\text{NaBr}$**: $\text{NaBr} + \text{AgNO}_3 \to \text{AgBr}\downarrow + \text{NaNO}_3$.
    - Xuất hiện kết tủa **vàng đậm** $\Rightarrow$ **$\text{NaI}$**: $\text{NaI} + \text{AgNO}_3 \to \text{AgI}\downarrow + \text{NaNO}_3$.
- **b) Tính khối lượng muối khan sau phản ứng:**
  - Số mol $\text{Cl}_2$: $n_{\text{Cl}_2} = \frac{2{,}479}{24{,}79} = 0{,}1\text{ mol}$.
  - Phương trình: $\text{Cl}_2 + 2\text{NaBr} \to 2\text{NaCl} + \text{Br}_2$.
  - Vì $2n_{\text{Cl}_2} = 0{,}2 < 0{,}3\text{ mol}$ nên $\text{Cl}_2$ hết, $\text{NaBr}$ dư $0{,}3 - 0{,}2 = 0{,}1\text{ mol}$, và tạo thành $0{,}2\text{ mol }\text{NaCl}$ (khi cô cạn $\text{Br}_2$ và $\text{H}_2\text{O}$ bay hơi hết).
  - Khối lượng muối khan thu được ($\text{NaCl} = 58{,}5;\; \text{NaBr} = 103$):
    $$m_{\text{muối khan}} = 0{,}2 \cdot 58{,}5 + 0{,}1 \cdot 103 = 11{,}7 + 10{,}3 = 22{,}0\text{ (g)}.$$""",
            },
        ],
        "quiz": [
            _mc(
                r"Dung dịch hydrohalic acid nào sau đây **không thể** đựng trong bình thủy tinh vì có phản ứng hòa tan $\text{SiO}_2$?",
                [r"$\text{HCl}$", r"$\text{HF}$", r"$\text{HBr}$", r"$\text{HI}$"],
                1,
                r"Hydrofluoric acid ($\text{HF}$) hòa tan được silicon dioxide trong thủy tinh: $\text{SiO}_2 + 4\text{HF} \to \text{SiF}_4\uparrow + 2\text{H}_2\text{O}$.",
            ),
            _mc(
                r"Khi nhỏ vài giọt dung dịch $\text{AgNO}_3$ vào ống nghiệm chứa dung dịch $\text{NaBr}$, hiện tượng quan sát được là:",
                [
                    r"Xuất hiện kết tủa màu trắng",
                    r"Xuất hiện kết tủa màu vàng nhạt",
                    r"Xuất hiện kết tủa màu vàng đậm",
                    r"Không có hiện tượng gì",
                ],
                1,
                r"$\text{Ag}^+ + \text{Br}^- \to \text{AgBr}\downarrow$ có màu vàng nhạt đặc trưng (khác $\text{AgCl}$ trắng và $\text{AgI}$ vàng đậm).",
            ),
            _mc(
                r"Trong phản ứng điều chế nước Javel: $\text{Cl}_2 + 2\text{NaOH} \to \text{NaCl} + \text{NaClO} + \text{H}_2\text{O}$, khí $\text{Cl}_2$ đóng vai trò:",
                [
                    r"Chỉ là chất oxi hóa",
                    r"Chỉ là chất khử",
                    r"Vừa là chất oxi hóa, vừa là chất khử",
                    r"Chất xúc tác",
                ],
                2,
                r"Số oxi hóa của $\text{Cl}$ từ $0$ vừa giảm xuống $-1$ (trong $\text{NaCl}$) vừa tăng lên $+1$ (trong $\text{NaClO}$) nên $\text{Cl}_2$ tự oxi hóa – khử.",
            ),
            _mc(
                r"Dãy nào sau đây sắp xếp đúng theo chiều **tăng dần** tính acid của các dung dịch hydrohalic acid?",
                [
                    r"$\text{HI} < \text{HBr} < \text{HCl} < \text{HF}$",
                    r"$\text{HF} < \text{HCl} < \text{HBr} < \text{HI}$",
                    r"$\text{HCl} < \text{HF} < \text{HBr} < \text{HI}$",
                    r"$\text{HF} < \text{HBr} < \text{HCl} < \text{HI}$",
                ],
                1,
                r"Từ $\text{HF}$ đến $\text{HI}$, độ dài liên kết $\text{H}-\text{X}$ tăng và năng lượng liên kết giảm mạnh nên khả năng phân li $\text{H}^+$ tăng dần: $\text{HF} < \text{HCl} < \text{HBr} < \text{HI}$.",
            ),
            _tf(
                r"Xét tính chất của đơn chất nhóm Halogen và hợp chất halide. Xác định tính đúng/sai của các phát biểu sau:",
                [
                    r"Ở điều kiện thường, nhiệt độ sôi của các đơn chất halogen tăng dần từ $\text{F}_2$ đến $\text{I}_2$ do phân tử khối và tương tác Van der Waals tăng dần.",
                    r"Trong các hợp chất, nguyên tố fluorine có thể thể hiện nhiều số oxi hóa dương như $+1, +3, +5, +7$.",
                    r"Cho dung dịch $\text{H}_2\text{SO}_4$ đặc tác dụng với muối rắn $\text{NaI}$ để điều chế khí $\text{HI}$ tinh khiết bằng phản ứng trao đổi.",
                    r"Trong công nghiệp, khi điện phân dung dịch $\text{NaCl}$ bão hòa để thu riêng $\text{Cl}_2$ và $\text{NaOH}$ cần phải có màng ngăn xốp giữa hai điện cực.",
                ],
                [True, False, False, True],
                r"a) Đúng | b) Sai (fluorine có độ âm điện lớn nhất nên chỉ có số oxi hóa $-1$ trong mọi hợp chất) | c) Sai (ion $\text{I}^-$ khử mạnh $\text{H}_2\text{SO}_4$ đặc tạo $\text{I}_2$ và $\text{H}_2\text{S}$) | d) Đúng (màng ngăn ngăn $\text{Cl}_2$ tác dụng với $\text{NaOH}$ tạo nước Javel).",
            ),
            _sa(
                r"Cho lượng dư dung dịch $\text{AgNO}_3$ tác dụng hoàn toàn với $100\text{ mL}$ dung dịch $\text{NaCl}\; 0{,}2\text{ M}$. Sau phản ứng thu được bao nhiêu gam kết tủa trắng $\text{AgCl}$ ($M = 143{,}5$)?",
                ["2.87", "2,87"],
                2.87,
                r"$n_{\text{AgCl}} = n_{\text{NaCl}} = 0{,}1 \cdot 0{,}2 = 0{,}02\text{ mol} \Rightarrow m_{\text{AgCl}} = 0{,}02 \cdot 143{,}5 = 2{,}87\text{ g}$.",
                unit="g",
            ),
            _sa(
                r"Hòa tan hoàn toàn $4{,}8\text{ g}$ magnesium ($\text{Mg},\; M = 24$) trong lượng dư dung dịch $\text{HCl}$, sau đó cô cạn dung dịch thu được bao nhiêu gam muối $\text{MgCl}_2$ khan ($M = 95$)?",
                ["19"],
                19.0,
                r"$n_{\text{MgCl}_2} = n_{\text{Mg}} = \frac{4{,}8}{24} = 0{,}2\text{ mol} \Rightarrow m_{\text{MgCl}_2} = 0{,}2 \cdot 95 = 19\text{ g}$.",
                unit="g",
            ),
        ],
    },
]
