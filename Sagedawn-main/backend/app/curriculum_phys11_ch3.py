"""
Chương trình Vật lí 11 — Chương III: Điện trường (Chuẩn GDPT 2018)
Biên soạn độc quyền Sagedawn gắn liền Phòng Lab 2D/3D (electric_field).
Gồm 6 chuyên đề cốt lõi:
- phys-11-kntt-bai-16: Lực tương tác giữa hai điện tích
- phys-11-kntt-bai-17: Khái niệm điện trường
- phys-11-kntt-bai-18: Điện trường đều
- phys-11-kntt-bai-19: Thế năng điện
- phys-11-kntt-bai-20: Điện thế
- phys-11-kntt-bai-21: Tụ điện
"""

PHYS_11_CH3 = [
    # =========================================================================
    # BÀI 16: LỰC TƯƠNG TÁC GIỮA HAI ĐIỆN TÍCH
    # =========================================================================
    {
        "id": "phys-11-kntt-bai-16",
        "subject_id": "physics",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương III: Điện trường",
        "title": "Lực tương tác giữa hai điện tích",
        "summary": "Tương tác tĩnh điện, khái niệm điện tích điểm và đơn vị Coulomb (C), định luật Coulomb trong chân không và môi trường điện môi, ứng dụng sơn tĩnh điện & lọc bụi tĩnh điện, kèm 7 bài tập tự luận và 10 câu trắc nghiệm.",
        "sim_type": "electric_field",
        "sim_config": {
            "focusTopic": "coulomb",
            "mode": "charges",
            "q1": 4,
            "q2": -4,
            "distanceCm": 12,
            "eps": 1,
        },
        "sort_order": 16,
        "theory_markdown": r"""### I. Mục tiêu bài học (Chuẩn GDPT 2018)
- Trình bày được hai loại điện tích, bản chất tương tác hút – đẩy giữa các vật nhiễm điện và khái niệm điện tích điểm.
- Phát biểu và viết được biểu thức định luật Coulomb trong chân không và trong môi trường điện môi đồng tính, xác định đầy đủ điểm đặt, phương, chiều và độ lớn của lực tương tác.
- Vận dụng định luật Coulomb và nguyên lí chồng chất lực để giải các bài toán tương tác điện và bài toán cân bằng điện tích.
- Liên hệ được lực tương tác tĩnh điện với các công nghệ thực tiễn như sơn tĩnh điện và máy lọc bụi tĩnh điện.

---

### 1. Tương tác điện và điện tích điểm
- Trong tự nhiên tồn tại **hai loại điện tích**: điện tích dương ($q > 0$) và điện tích âm ($q < 0$). Các điện tích **cùng dấu đẩy nhau**, các điện tích **trái dấu hút nhau**.
- **Đơn vị đo điện tích** trong hệ SI là **coulomb** (kí hiệu $\text{C}$). Trong thực tế thường dùng các ước số: $1\ \text{mC} = 10^{-3}\ \text{C}$, $1\ \mu\text{C} = 10^{-6}\ \text{C}$, $1\ \text{nC} = 10^{-9}\ \text{C}$, $1\ \text{pC} = 10^{-12}\ \text{C}$.
- **Điện tích nguyên tố**: $e = 1,6\cdot 10^{-19}\ \text{C}$ (điện tích electron là $-e$, điện tích proton là $+e$).
- **Điện tích điểm** là một vật tích điện có kích thước rất nhỏ so với khoảng cách tới điểm mà ta xét.

> 💡 **Lưu ý giải toán:** Khi hai quả cầu kim loại giống hệt nhau mang điện tích $q_1, q_2$ tiếp xúc nhau rồi tách ra, điện tích được chia đều theo định luật bảo toàn điện tích: $q_1' = q_2' = \dfrac{q_1 + q_2}{2}$.

---

### 2. Định luật Coulomb
Lực tương tác tĩnh điện giữa hai điện tích điểm $q_1, q_2$ đặt cách nhau khoảng $r$ trong chân không có:
- **Phương**: nằm trên đường thẳng nối hai điện tích điểm.
- **Chiều**: hướng ra xa nhau nếu $q_1 q_2 > 0$ (lực đẩy); hướng vào nhau nếu $q_1 q_2 < 0$ (lực hút).
- **Độ lớn**: tỉ lệ thuận với tích độ lớn hai điện tích và tỉ lệ nghịch với bình phương khoảng cách giữa chúng.

**Biểu thức định luật Coulomb trong chân không**
$$F = \frac{|q_1 q_2|}{4\pi \varepsilon_0 r^2} = k \frac{|q_1 q_2|}{r^2}$$

Trong đó:
- $k = \dfrac{1}{4\pi \varepsilon_0} = 9\cdot 10^9\ \dfrac{\text{N}\cdot\text{m}^2}{\text{C}^2}$ là hệ số tỉ lệ Coulomb.
- $\varepsilon_0 = 8,85\cdot 10^{-12}\ \dfrac{\text{C}^2}{\text{N}\cdot\text{m}^2}$ là hằng số điện.
- $r$ là khoảng cách giữa hai điện tích điểm ($\text{m}$).

Khi đặt hai điện tích điểm trong môi trường điện môi đồng tính, đẳng hướng có **hằng số điện môi** $\varepsilon$ ($\varepsilon \ge 1$), lực tương tác giảm đi $\varepsilon$ lần so với trong chân không:

**Biểu thức định luật Coulomb trong điện môi đồng tính**
$$F = k \frac{|q_1 q_2|}{\varepsilon r^2}$$

![Sơ đồ lực tương tác Coulomb giữa hai điện tích điểm](/uploads/phys_diag/bai16_coulomb.svg)

| Môi trường | Chân không | Không khí (đktc) | Dầu cách điện | Nước nguyên chất |
| :--- | :---: | :---: | :---: | :---: |
| **Hằng số điện môi $\varepsilon$** | $1$ | $\approx 1,00059 \approx 1$ | $2,0 - 2,5$ | $\approx 81$ |

> 🔬 **Thực tế & Thực hành Lab Sagedawn:** Mở chế độ **Charges (Coulomb)** trên Lab, kéo thanh trượt $q_1, q_2$, khoảng cách $r$ và $\varepsilon$ để quan sát trực quan vectơ lực $\vec{F}_{12}, \vec{F}_{21}$ luôn trực đối và thay đổi theo quy luật nghịch đảo bình phương khoảng cách.

---

### 3. Nguyên lí chồng chất lực điện và ứng dụng thực tiễn
- Nếu một điện tích điểm $q_0$ chịu tác dụng đồng thời của nhiều điện tích điểm $q_1, q_2, \dots, q_n$, thì hợp lực điện tác dụng lên $q_0$ bằng tổng vectơ các lực thành phần:

**Nguyên lí chồng chất lực điện**
$$\vec{F} = \vec{F}_1 + \vec{F}_2 + \dots + \vec{F}_n$$

- **Ứng dụng công nghệ sơn tĩnh điện:** Bột sơn được tích điện âm khi đi qua súng phun, còn khung kim loại cần sơn được nối đất (tích điện dương cảm ứng). Lực hút Coulomb kéo hạt sơn bám đều, chắc vào cả các góc khuất, giảm hao hụt sơn và bảo vệ môi trường.
- **Ứng dụng máy lọc bụi tĩnh điện:** Không khí chứa khói bụi đi qua điện cực phóng điện làm hạt bụi nhiễm điện âm, sau đó bị hút chặt vào các bản cực thu bụi tích điện dương, giúp làm sạch khí thải công nghiệp và không khí trong phòng.

> ✅ **Ghi nhớ cốt lõi:** Lực Coulomb tỉ lệ nghịch với $\varepsilon r^2$; khi đổi từ chân không sang điện môi $\varepsilon$, muốn giữ nguyên độ lớn lực thì phải giảm khoảng cách đi $\sqrt{\varepsilon}$ lần ($r' = r/\sqrt{\varepsilon}$).
""",
        "exercises": [
            {
                "source_label": "Cơ bản · Tính lực Coulomb trong chân không",
                "prompt_markdown": r"Hai điện tích điểm $q_1 = 3\ \mu\text{C}$ và $q_2 = -6\ \mu\text{C}$ đặt cách nhau $r = 15\ \text{cm}$ trong chân không. Xác định tính chất (hút hay đẩy) và độ lớn của lực tương tác tĩnh điện giữa chúng.",
                "hint_markdown": r"Đổi $r = 0,15\ \text{m}$, các điện tích về đơn vị $\text{C}$, rồi áp dụng công thức $F = k\dfrac{|q_1 q_2|}{r^2}$.",
                "solution_markdown": r"""- Đổi đơn vị: $q_1 = 3\cdot 10^{-6}\ \text{C}$, $q_2 = -6\cdot 10^{-6}\ \text{C}$, $r = 0,15\ \text{m}$.
- Vì $q_1$ và $q_2$ trái dấu ($q_1 q_2 < 0$) nên lực tương tác giữa chúng là **lực hút**.
- Độ lớn lực tương tác Coulomb:
$$F = k\frac{|q_1 q_2|}{r^2} = 9\cdot 10^9 \cdot \frac{|3\cdot 10^{-6} \cdot (-6\cdot 10^{-6})|}{0,15^2} = \frac{0,162}{0,0225} = 7,2\ \text{N}$$
- **Đáp số:** Lực hút có độ lớn $7,2\ \text{N}$.""",
                "lab_params": {
                    "focusTopic": "coulomb",
                    "mode": "charges",
                    "q1": 3,
                    "q2": -6,
                    "distanceCm": 15,
                    "eps": 1,
                },
            },
            {
                "source_label": "Cơ bản · Ảnh hưởng của môi trường điện môi",
                "prompt_markdown": r"Hai điện tích điểm $q_1 = 8\ \mu\text{C}$ và $q_2 = 4\ \mu\text{C}$ đặt cách nhau $12\ \text{cm}$. Tính độ lớn lực tương tác giữa chúng khi đặt trong không khí ($\varepsilon = 1$) và khi nhúng vào điện môi có hằng số điện môi $\varepsilon = 4$.",
                "hint_markdown": r"Tính $F_0$ trong không khí trước, sau đó chia cho $\varepsilon = 4$ để tìm lực trong điện môi.",
                "solution_markdown": r"""- Đổi đơn vị: $q_1 = 8\cdot 10^{-6}\ \text{C}$, $q_2 = 4\cdot 10^{-6}\ \text{C}$, $r = 0,12\ \text{m}$.
- Do $q_1, q_2$ cùng dấu nên hai điện tích đẩy nhau.
- Độ lớn lực đẩy trong không khí ($\varepsilon = 1$):
$$F_0 = k\frac{|q_1 q_2|}{r^2} = 9\cdot 10^9 \cdot \frac{8\cdot 10^{-6} \cdot 4\cdot 10^{-6}}{0,12^2} = \frac{0,288}{0,0144} = 20\ \text{N}$$
- Khi đặt trong điện môi có $\varepsilon = 4$, lực tương tác giảm $4$ lần:
$$F = \frac{F_0}{\varepsilon} = \frac{20}{4} = 5\ \text{N}$$
- **Đáp số:** $F_0 = 20\ \text{N}$ (không khí); $F = 5\ \text{N}$ (điện môi $\varepsilon = 4$).""",
                "lab_params": {
                    "focusTopic": "coulomb",
                    "mode": "charges",
                    "q1": 8,
                    "q2": 4,
                    "distanceCm": 12,
                    "eps": 4,
                },
            },
            {
                "source_label": "Thông hiểu · Tìm khoảng cách để đạt lực cho trước",
                "prompt_markdown": r"Hai điện tích điểm $q_1 = 5\ \mu\text{C}$ và $q_2 = -5\ \mu\text{C}$ đặt trong chân không. Phải đặt chúng cách nhau bao nhiêu cm để lực hút tĩnh điện giữa chúng có độ lớn bằng $10\ \text{N}$?",
                "hint_markdown": r"Rút $r = \sqrt{\dfrac{k|q_1 q_2|}{F}}$ từ định luật Coulomb.",
                "solution_markdown": r"""- Từ công thức $F = k\dfrac{|q_1 q_2|}{r^2}$, ta rút ra bình phương khoảng cách:
$$r^2 = \frac{k|q_1 q_2|}{F} = \frac{9\cdot 10^9 \cdot 5\cdot 10^{-6} \cdot 5\cdot 10^{-6}}{10} = \frac{0,225}{10} = 0,0225\ \text{m}^2$$
- Suy ra khoảng cách giữa hai điện tích:
$$r = \sqrt{0,0225} = 0,15\ \text{m} = 15\ \text{cm}$$
- **Đáp số:** $15\ \text{cm}$.""",
                "lab_params": {
                    "focusTopic": "coulomb",
                    "mode": "charges",
                    "q1": 5,
                    "q2": -5,
                    "distanceCm": 15,
                    "eps": 1,
                },
            },
            {
                "source_label": "Thông hiểu · Cho hai quả cầu tiếp xúc rồi tách ra",
                "prompt_markdown": r"Hai quả cầu kim loại nhỏ giống hệt nhau mang điện tích $q_1 = 10\ \mu\text{C}$ và $q_2 = -6\ \mu\text{C}$, đặt cách nhau $10\ \text{cm}$ trong không khí. Tính lực tương tác giữa chúng trước khi tiếp xúc và sau khi cho chúng tiếp xúc nhau rồi đưa về vị trí cũ.",
                "hint_markdown": r"Sau tiếp xúc, mỗi quả cầu mang điện tích $q' = \dfrac{q_1 + q_2}{2}$.",
                "solution_markdown": r"""- Trước khi tiếp xúc ($r = 0,1\ \text{m}$), hai quả cầu hút nhau với lực:
$$F_1 = 9\cdot 10^9 \cdot \frac{|10\cdot 10^{-6} \cdot (-6\cdot 10^{-6})|}{0,1^2} = 54\ \text{N}$$
- Sau khi cho tiếp xúc nhau, điện tích phân bố đều trên hai quả cầu giống hệt nhau:
$$q_1' = q_2' = \frac{q_1 + q_2}{2} = \frac{10 + (-6)}{2} = 2\ \mu\text{C}$$
- Lúc này hai quả cầu cùng dấu dương nên đẩy nhau với lực:
$$F_2 = 9\cdot 10^9 \cdot \frac{(2\cdot 10^{-6})^2}{0,1^2} = 3,6\ \text{N}$$
- **Đáp số:** Trước tiếp xúc: lực hút $54\ \text{N}$; sau tiếp xúc: lực đẩy $3,6\ \text{N}$.""",
                "lab_params": {
                    "focusTopic": "coulomb",
                    "mode": "charges",
                    "q1": 2,
                    "q2": 2,
                    "distanceCm": 10,
                    "eps": 1,
                },
            },
            {
                "source_label": "Vận dụng · Thay đổi môi trường giữ nguyên độ lớn lực",
                "prompt_markdown": r"Hai điện tích điểm đặt cách nhau $r_1 = 24\ \text{cm}$ trong không khí thì tương tác với nhau bằng lực $F$. Nếu nhúng cả hệ vào dầu cách điện có hằng số điện môi $\varepsilon = 2,25$, phải đặt hai điện tích cách nhau bao nhiêu cm để độ lớn lực tương tác vẫn bằng $F$?",
                "hint_markdown": r"Lập tỉ số $F_1 = F_2 \Rightarrow r_1^2 = \varepsilon r_2^2$.",
                "solution_markdown": r"""- Độ lớn lực tương tác trong không khí ($\varepsilon_1 = 1$) và trong dầu ($\varepsilon_2 = 2,25$) bằng nhau:
$$k\frac{|q_1 q_2|}{r_1^2} = k\frac{|q_1 q_2|}{\varepsilon_2 r_2^2} \Rightarrow r_1^2 = \varepsilon_2 r_2^2$$
- Suy ra khoảng cách mới trong dầu:
$$r_2 = \frac{r_1}{\sqrt{\varepsilon_2}} = \frac{24}{\sqrt{2,25}} = \frac{24}{1,5} = 16\ \text{cm}$$
- **Đáp số:** $16\ \text{cm}$.""",
            },
            {
                "source_label": "Vận dụng · Tổng hợp lực Coulomb trên đường thẳng",
                "prompt_markdown": r"Tại hai điểm $A, B$ cách nhau $20\ \text{cm}$ trong không khí, đặt cố định hai điện tích $q_1 = 4\ \mu\text{C}$ (tại $A$) và $q_2 = -9\ \mu\text{C}$ (tại $B$). Xác định phương, chiều và độ lớn hợp lực điện tác dụng lên điện tích $q_3 = 2\ \mu\text{C}$ đặt tại trung điểm $M$ của đoạn $AB$.",
                "hint_markdown": r"Xác định chiều của $\vec{F}_{13}$ (đẩy) và $\vec{F}_{23}$ (hút) tại $M$ rồi tổng hợp vectơ.",
                "solution_markdown": r"""- Khoảng cách từ $M$ đến hai điện tích: $r_1 = r_2 = 10\ \text{cm} = 0,1\ \text{m}$.
- Vì $q_1 > 0, q_3 > 0$ nên $\vec{F}_{13}$ là lực đẩy, hướng từ $A$ sang $B$:
$$F_{13} = 9\cdot 10^9 \cdot \frac{4\cdot 10^{-6} \cdot 2\cdot 10^{-6}}{0,1^2} = 7,2\ \text{N}$$
- Vì $q_2 < 0, q_3 > 0$ nên $\vec{F}_{23}$ là lực hút, cũng hướng từ $A$ sang $B$:
$$F_{23} = 9\cdot 10^9 \cdot \frac{9\cdot 10^{-6} \cdot 2\cdot 10^{-6}}{0,1^2} = 16,2\ \text{N}$$
- Hai lực thành phần cùng phương, cùng chiều nên hợp lực hướng từ $A$ sang $B$ với độ lớn:
$$F_3 = F_{13} + F_{23} = 7,2 + 16,2 = 23,4\ \text{N}$$
- **Đáp số:** $23,4\ \text{N}$, hướng dọc đoạn $AB$ từ $A$ sang $B$.""",
            },
            {
                "source_label": "Vận dụng cao · Vị trí cân bằng của điện tích thứ ba",
                "prompt_markdown": r"Hai điện tích điểm cố định $q_1 = 4\ \mu\text{C}$ đặt tại $A$ và $q_2 = 16\ \mu\text{C}$ đặt tại $B$ cách nhau $18\ \text{cm}$ trong không khí. Tìm vị trí điểm $C$ để đặt một điện tích $q_3$ bất kì tại đó thì $q_3$ nằm cân bằng.",
                "hint_markdown": r"Để $\vec{F}_{13} + \vec{F}_{23} = \vec{0}$ với $q_1, q_2$ cùng dấu, điểm $C$ phải nằm trong đoạn $AB$ và thỏa mãn $\dfrac{\sqrt{|q_1|}}{CA} = \dfrac{\sqrt{|q_2|}}{CB}$.",
                "solution_markdown": r"""- Điều kiện cân bằng của $q_3$ là $\vec{F}_{13} + \vec{F}_{23} = \vec{0}$, tức là hai lực cùng phương, ngược chiều và cùng độ lớn.
- Do $q_1$ và $q_2$ cùng dấu dương, điểm $C$ phải nằm trên đoạn thẳng nối $AB$ (ở trong khoảng giữa $A$ và $B$), nên $CA + CB = 18\ \text{cm}$.
- Từ điều kiện độ lớn $F_{13} = F_{23}$:
$$k\frac{|q_1 q_3|}{CA^2} = k\frac{|q_2 q_3|}{CB^2} \Rightarrow \frac{CA}{CB} = \sqrt{\frac{|q_1|}{|q_2|}} = \sqrt{\frac{4}{16}} = \frac{1}{2}$$
- Suy ra $CB = 2\,CA$. Thay vào $CA + CB = 18\ \text{cm}$:
$$3\,CA = 18\ \text{cm} \Rightarrow CA = 6\ \text{cm};\quad CB = 12\ \text{cm}$$
- **Đáp số:** Điểm $C$ nằm trong đoạn $AB$, cách $A$ một đoạn $6\ \text{cm}$ và cách $B$ một đoạn $12\ \text{cm}$.""",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": r"Trong hệ đo lường SI, đơn vị của điện tích là gì?",
                "options": [r"Vôn ($\text{V}$)", r"Coulomb ($\text{C}$)", r"Fara ($\text{F}$)", r"Newton ($\text{N}$)"],
                "correct_index": 1,
                "explanation_markdown": r"Đơn vị đo điện tích trong hệ SI là coulomb, kí hiệu $\text{C}$.",
            },
            {
                "prompt_markdown": r"Hai điện tích điểm trong chân không tương tác nhau bằng lực $F$. Nếu tăng đồng thời độ lớn mỗi điện tích lên $2$ lần và giữ nguyên khoảng cách thì lực tương tác mới bằng bao nhiêu?",
                "options": [r"$2F$", r"$4F$", r"$F/2$", r"$F/4$"],
                "correct_index": 1,
                "explanation_markdown": r"Vì $F \propto |q_1 q_2|$ nên khi mỗi điện tích tăng $2$ lần, tích $|q_1 q_2|$ tăng $4$ lần $\Rightarrow F' = 4F$.",
            },
            {
                "prompt_markdown": r"Nếu tăng khoảng cách giữa hai điện tích điểm lên $3$ lần (giữ nguyên điện tích và môi trường) thì độ lớn lực Coulomb sẽ thay đổi thế nào?",
                "options": [r"Tăng $3$ lần", r"Giảm $3$ lần", r"Tăng $9$ lần", r"Giảm $9$ lần"],
                "correct_index": 3,
                "explanation_markdown": r"Vì $F \propto 1/r^2$ nên khi $r$ tăng $3$ lần thì $F$ giảm $3^2 = 9$ lần.",
            },
            {
                "prompt_markdown": r"Hai điện tích điểm $q_1 = 2\ \mu\text{C}$ và $q_2 = -4\ \mu\text{C}$ đặt cách nhau $10\ \text{cm}$ trong chân không. Độ lớn lực hút giữa chúng là bao nhiêu?",
                "options": [r"$0,72\ \text{N}$", r"$7,2\ \text{N}$", r"$72\ \text{N}$", r"$3,6\ \text{N}$"],
                "correct_index": 1,
                "explanation_markdown": r"$F = 9\cdot 10^9 \cdot \dfrac{2\cdot 10^{-6} \cdot 4\cdot 10^{-6}}{0,1^2} = 7,2\ \text{N}$.",
            },
            {
                "prompt_markdown": r"Đặt hai điện tích điểm vào trong một chất điện môi lỏng có hằng số điện môi $\varepsilon = 2,5$ (giữ nguyên khoảng cách). Lực tương tác giữa chúng sẽ:",
                "options": [r"tăng $2,5$ lần.", r"giảm $2,5$ lần.", r"giảm $6,25$ lần.", r"không thay đổi."],
                "correct_index": 1,
                "explanation_markdown": r"Trong điện môi đồng tính, $F = F_0 / \varepsilon$, nên lực tương tác giảm $2,5$ lần.",
            },
            {
                "prompt_markdown": r"Hai quả cầu kim loại giống hệt nhau mang điện tích $+12\ \mu\text{C}$ và $-4\ \mu\text{C}$. Sau khi cho chúng tiếp xúc nhau rồi tách ra, điện tích của mỗi quả cầu là:",
                "options": [r"$+8\ \mu\text{C}$", r"$+4\ \mu\text{C}$", r"$-4\ \mu\text{C}$", r"$+16\ \mu\text{C}$"],
                "correct_index": 1,
                "explanation_markdown": r"$q' = \dfrac{12 + (-4)}{2} = +4\ \mu\text{C}$.",
            },
            {
                "prompt_markdown": r"Đồ thị biểu diễn sự phụ thuộc của độ lớn lực Coulomb $F$ theo khoảng cách $r$ giữa hai điện tích điểm có dạng đường cong đi xuống. Nếu vẽ $F$ theo biến $1/r^2$ thì đồ thị có dạng nào?",
                "options": [r"Đường thẳng đi qua gốc tọa độ.", r"Đường parabol.", r"Đường tròn.", r"Đường thẳng song song trục hoành."],
                "correct_index": 0,
                "explanation_markdown": r"Do $F = (k|q_1 q_2|)\cdot \dfrac{1}{r^2}$ nên $F$ tỉ lệ thuận với $1/r^2$, đồ thị là đường thẳng đi qua gốc tọa độ.",
            },
            {
                "prompt_markdown": r"Một vật trung hòa điện bị mất đi $5\cdot 10^{12}$ electron. Điện tích của vật đó là bao nhiêu?",
                "options": [r"$-0,8\ \mu\text{C}$", r"$+0,8\ \mu\text{C}$", r"$+8\ \mu\text{C}$", r"$-8\ \mu\text{C}$"],
                "correct_index": 1,
                "explanation_markdown": r"Mất electron nên vật tích điện dương: $q = +N e = 5\cdot 10^{12} \cdot 1,6\cdot 10^{-19} = +8\cdot 10^{-7}\ \text{C} = +0,8\ \mu\text{C}$.",
            },
            {
                "prompt_markdown": r"Hai điện tích điểm đặt cách nhau $30\ \text{cm}$ trong không khí. Nhúng vào môi trường có $\varepsilon = 4$, muốn lực tương tác không đổi thì khoảng cách giữa chúng phải bằng:",
                "options": [r"$7,5\ \text{cm}$", r"$15\ \text{cm}$", r"$60\ \text{cm}$", r"$120\ \text{cm}$"],
                "correct_index": 1,
                "explanation_markdown": r"$r' = \dfrac{r}{\sqrt{\varepsilon}} = \dfrac{30}{\sqrt{4}} = 15\ \text{cm}$.",
            },
            {
                "prompt_markdown": r"Trong công nghệ sơn tĩnh điện, nguyên nhân chính giúp các hạt bột sơn bám đều và chắc vào khung kim loại là gì?",
                "options": [r"Lực hấp dẫn giữa hạt sơn và khung kim loại.", r"Lực đẩy tĩnh điện giữa các điện tích cùng dấu.", r"Lực hút Coulomb giữa hạt sơn tích điện và vật sơn tích điện trái dấu.", r"Áp suất khí nén cực lớn đẩy hạt sơn dính vào bề mặt."],
                "correct_index": 2,
                "explanation_markdown": r"Hạt sơn và khung kim loại mang điện tích trái dấu nên lực hút tĩnh điện Coulomb kéo hạt sơn bám đều khắp bề mặt.",
            },
        ],
    },
    # =========================================================================
    # BÀI 17: KHÁI NIỆM ĐIỆN TRƯỜNG
    # =========================================================================
    {
        "id": "phys-11-kntt-bai-17",
        "subject_id": "physics",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương III: Điện trường",
        "title": "Khái niệm điện trường",
        "summary": "Khái niệm điện trường, vectơ cường độ điện trường E = F/q, điện trường của điện tích điểm và nguyên lí chồng chất, điện phổ & đường sức điện, điện trường Trái Đất, kèm 7 bài tập tự luận và 10 câu trắc nghiệm.",
        "sim_type": "electric_field",
        "sim_config": {
            "focusTopic": "field",
            "mode": "charges",
            "q1": 6,
            "q2": -6,
            "distanceCm": 12,
            "eps": 1,
        },
        "sort_order": 17,
        "theory_markdown": r"""### I. Mục tiêu bài học (Chuẩn GDPT 2018)
- Nêu được khái niệm điện trường là dạng vật chất bao quanh điện tích và truyền tương tác điện.
- Định nghĩa được cường độ điện trường, viết biểu thức cường độ điện trường tổng quát và của một điện tích điểm.
- Vận dụng nguyên lí chồng chất điện trường để xác định vectơ cường độ điện trường tổng hợp tại một điểm.
- Mô tả được hình ảnh điện phổ, nêu các tính chất cơ bản của đường sức điện và giải thích hiện tượng liên quan đến điện trường Trái Đất.

---

### 1. Điện trường và cường độ điện trường
- **Điện trường** là môi trường (dạng vật chất) bao quanh điện tích và gắn liền với điện tích. Tính chất cơ bản của điện trường là **tác dụng lực điện** lên mọi điện tích khác đặt trong nó.
- Để đặc trưng cho tác dụng lực của điện trường tại một điểm về mặt mạnh – yếu và phương chiều, ta dùng **vectơ cường độ điện trường** $\vec{E}$:

**Định nghĩa vectơ cường độ điện trường**
$$\vec{E} = \frac{\vec{F}}{q}$$

- **Đơn vị cường độ điện trường** trong hệ SI là vôn trên mét ($\text{V/m}$) hoặc newton trên coulomb ($\text{N/C}$).
- Lực điện tác dụng lên điện tích $q$ đặt trong điện trường $\vec{E}$ là $\vec{F} = q\vec{E}$:
  - Nếu $q > 0$: $\vec{F}$ **cùng chiều** với $\vec{E}$.
  - Nếu $q < 0$: $\vec{F}$ **ngược chiều** với $\vec{E}$.

> 💡 **Lưu ý giải toán:** Cường độ điện trường $\vec{E}$ tại một điểm chỉ phụ thuộc vào hệ điện tích gây ra điện trường và vị trí điểm xét, hoàn toàn **không phụ thuộc** vào độ lớn hay dấu của điện tích thử $q$ đặt vào điểm đó.

---

### 2. Điện trường của điện tích điểm và nguyên lí chồng chất
Xét một điện tích điểm $Q$ đặt trong môi trường có hằng số điện môi $\varepsilon$. Vectơ cường độ điện trường $\vec{E}$ do $Q$ gây ra tại điểm $M$ cách nó khoảng $r$ có:
- **Điểm đặt:** tại điểm $M$ đang xét.
- **Phương:** đường thẳng nối $Q$ và $M$.
- **Chiều:** hướng **ra xa $Q$** nếu $Q > 0$; hướng **về phía $Q$** nếu $Q < 0$.

**Độ lớn cường độ điện trường của điện tích điểm**
$$E = k\frac{|Q|}{\varepsilon r^2} = \frac{|Q|}{4\pi \varepsilon_0 \varepsilon r^2}$$

Khi có nhiều điện tích điểm $Q_1, Q_2, \dots, Q_n$ cùng gây ra điện trường tại điểm $M$, vectơ cường độ điện trường tổng hợp tuân theo **nguyên lí chồng chất điện trường**:

**Nguyên lí chồng chất điện trường**
$$\vec{E}_M = \vec{E}_1 + \vec{E}_2 + \dots + \vec{E}_n$$

| Trường hợp đặc biệt của hai vectơ $\vec{E}_1, \vec{E}_2$ | Công thức tính độ lớn $E_M$ |
| :--- | :--- |
| Cùng phương, cùng chiều ($\alpha = 0^\circ$) | $E_M = E_1 + E_2$ |
| Cùng phương, ngược chiều ($\alpha = 180^\circ$) | $E_M = |E_1 - E_2|$ |
| Vuông góc nhau ($\alpha = 90^\circ$) | $E_M = \sqrt{E_1^2 + E_2^2}$ |
| Hợp với nhau góc $\alpha$ bất kì | $E_M = \sqrt{E_1^2 + E_2^2 + 2 E_1 E_2 \cos\alpha}$ |

---

### 3. Điện phổ và đường sức điện
- **Điện phổ** là hình ảnh các hạt cách điện nhỏ mịn (như hạt cám, vụn tóc) sắp xếp thành những đường cong trong điện trường, cho phép trực quan hóa hình dạng điện trường.
- **Đường sức điện** là đường mà tiếp tuyến tại mỗi điểm của nó trùng với giá của vectơ cường độ điện trường tại điểm đó, còn chiều của đường sức là chiều của vectơ $\vec{E}$.

![Sơ đồ điện phổ và đường sức điện trường](/uploads/phys_diag/bai17_dien_pho.svg)

**Các đặc điểm cốt lõi của đường sức điện tĩnh:**
1. Qua mỗi điểm trong điện trường chỉ vẽ được **một** đường sức điện (các đường sức **không bao giờ cắt nhau**).
2. Đường sức điện tĩnh là những đường **không khép kín**: đi ra từ điện tích dương (hoặc từ vô cực) và kết thúc ở điện tích âm (hoặc đi ra vô cực).
3. Nơi nào điện trường mạnh hơn thì các đường sức điện vẽ **mau (dày) hơn**; nơi nào điện trường yếu hơn thì vẽ **thưa hơn**.

- **Điện trường Trái Đất & ứng dụng lọc bụi mịn:** Trong thời tiết quang đãng, gần bề mặt Trái Đất luôn tồn tại điện trường hướng thẳng đứng từ trên xuống dưới với độ lớn khoảng $100 - 200\ \text{V/m}$. Nhờ nguyên lí tác dụng lực điện $\vec{F} = q\vec{E}$, các máy lọc không khí ion hóa hạt bụi mịn PM2.5 rồi dùng điện trường hút chúng về màng lọc.

> 🔬 **Thực tế & Thực hành Lab Sagedawn:** Chọn chế độ **Field** trên Lab để quan sát hệ đường sức của lưỡng cực điện ($q_1 > 0, q_2 < 0$) và thử đổi dấu $q_2$ sang dương để thấy vùng điện trường triệt tiêu ở giữa hai điện tích cùng dấu.

> ✅ **Ghi nhớ cốt lõi:** Đường sức điện đi ra từ điện tích dương, đi vào điện tích âm, không cắt nhau; điện tích thử dương chịu lực cùng chiều $\vec{E}$, còn điện tích thử âm chịu lực ngược chiều $\vec{E}$.
""",
        "exercises": [
            {
                "source_label": "Cơ bản · Tính cường độ điện trường theo lực điện",
                "prompt_markdown": r"Đặt một điện tích thử $q = 4\ \text{nC}$ tại điểm $M$ trong điện trường thì nó chịu tác dụng lực điện $F = 2,4\cdot 10^{-5}\ \text{N}$. Tính cường độ điện trường tại $M$. Nếu thay $q$ bằng điện tích $q' = -2\ \text{nC}$ thì cường độ điện trường và lực điện tại $M$ thay đổi thế nào?",
                "hint_markdown": r"Dùng $E = F/|q|$. Lưu ý $E$ tại $M$ không phụ thuộc vào điện tích thử.",
                "solution_markdown": r"""- Đổi đơn vị: $q = 4\cdot 10^{-9}\ \text{C}$.
- Độ lớn cường độ điện trường tại $M$:
$$E = \frac{F}{|q|} = \frac{2,4\cdot 10^{-5}}{4\cdot 10^{-9}} = 6000\ \text{V/m} = 6\ \text{kV/m}$$
- Khi thay bằng $q' = -2\ \text{nC}$:
  - Cường độ điện trường tại $M$ **không đổi**, vẫn bằng $6000\ \text{V/m}$.
  - Lực điện mới ngược chiều với $\vec{E}$ (do $q' < 0$) và có độ lớn:
$$F' = |q'| E = 2\cdot 10^{-9} \cdot 6000 = 1,2\cdot 10^{-5}\ \text{N}$$
- **Đáp số:** $E = 6000\ \text{V/m}$; $F' = 1,2\cdot 10^{-5}\ \text{N}$ (ngược chiều $\vec{E}$).""",
            },
            {
                "source_label": "Cơ bản · Điện trường của một điện tích điểm",
                "prompt_markdown": r"Một điện tích điểm $Q = 8\ \mu\text{C}$ đặt trong không khí. Xác định chiều và độ lớn của vectơ cường độ điện trường do $Q$ gây ra tại điểm $M$ cách $Q$ một đoạn $r = 20\ \text{cm}$.",
                "hint_markdown": r"Đổi $r = 0,2\ \text{m}$ và áp dụng $E = k\dfrac{|Q|}{r^2}$. Vì $Q > 0$ nên $\vec{E}$ hướng ra xa $Q$.",
                "solution_markdown": r"""- Đổi đơn vị: $Q = 8\cdot 10^{-6}\ \text{C}$, $r = 0,2\ \text{m}$.
- Vì $Q > 0$ nên vectơ cường độ điện trường $\vec{E}_M$ có phương dọc đường thẳng $QM$ và chiều **hướng ra xa $Q$**.
- Độ lớn cường độ điện trường tại $M$:
$$E_M = k\frac{|Q|}{r^2} = 9\cdot 10^9 \cdot \frac{8\cdot 10^{-6}}{0,2^2} = \frac{72\cdot 10^3}{0,04} = 1,8\cdot 10^6\ \text{V/m}$$
- **Đáp số:** $1,8\cdot 10^6\ \text{V/m}$, hướng ra xa $Q$.""",
                "lab_params": {
                    "focusTopic": "field",
                    "mode": "charges",
                    "q1": 8,
                    "q2": 0,
                    "distanceCm": 20,
                    "eps": 1,
                },
            },
            {
                "source_label": "Thông hiểu · Cường độ điện trường trong điện môi",
                "prompt_markdown": r"Đặt một điện tích điểm $Q = -6\ \mu\text{C}$ trong một loại dầu cách điện có hằng số điện môi $\varepsilon = 2$. Xác định chiều và độ lớn cường độ điện trường tại điểm $M$ cách $Q$ một đoạn $15\ \text{cm}$.",
                "hint_markdown": r"Dùng $E = k\dfrac{|Q|}{\varepsilon r^2}$. Vì $Q < 0$ nên $\vec{E}$ hướng về phía $Q$.",
                "solution_markdown": r"""- Đổi đơn vị: $|Q| = 6\cdot 10^{-6}\ \text{C}$, $r = 0,15\ \text{m}$.
- Vì $Q < 0$ nên $\vec{E}_M$ **hướng về phía điện tích $Q$**.
- Độ lớn cường độ điện trường tại $M$:
$$E_M = k\frac{|Q|}{\varepsilon r^2} = \frac{9\cdot 10^9 \cdot 6\cdot 10^{-6}}{2 \cdot 0,15^2} = \frac{54\cdot 10^3}{0,045} = 1,2\cdot 10^6\ \text{V/m}$$
- **Đáp số:** $1,2\cdot 10^6\ \text{V/m}$, hướng về phía $Q$.""",
                "lab_params": {
                    "focusTopic": "field",
                    "mode": "charges",
                    "q1": -6,
                    "q2": 0,
                    "distanceCm": 15,
                    "eps": 2,
                },
            },
            {
                "source_label": "Thông hiểu · Nguyên lí chồng chất tại trung điểm",
                "prompt_markdown": r"Hai điện tích điểm $q_1 = 5\ \mu\text{C}$ và $q_2 = -5\ \mu\text{C}$ đặt tại hai điểm $A, B$ cách nhau $20\ \text{cm}$ trong không khí. Tính độ lớn và xác định chiều của cường độ điện trường tổng hợp tại trung điểm $O$ của đoạn $AB$.",
                "hint_markdown": r"Tại $O$, $\vec{E}_1$ hướng ra xa $A$ (về $B$) và $\vec{E}_2$ hướng về $B$, nên hai vectơ cùng chiều.",
                "solution_markdown": r"""- Khoảng cách $OA = OB = 10\ \text{cm} = 0,1\ \text{m}$.
- Độ lớn các cường độ điện trường thành phần tại $O$:
$$E_1 = E_2 = 9\cdot 10^9 \cdot \frac{5\cdot 10^{-6}}{0,1^2} = 4,5\cdot 10^6\ \text{V/m}$$
- Do $q_1 > 0$ nên $\vec{E}_1$ hướng từ $A$ sang $B$; do $q_2 < 0$ nên $\vec{E}_2$ cũng hướng từ $A$ sang $B$.
- Suy ra cường độ điện trường tổng hợp hướng từ $A$ sang $B$ với độ lớn:
$$E_O = E_1 + E_2 = 4,5\cdot 10^6 + 4,5\cdot 10^6 = 9\cdot 10^6\ \text{V/m}$$
- **Đáp số:** $9\cdot 10^6\ \text{V/m}$, hướng từ $A$ sang $B$.""",
                "lab_params": {
                    "focusTopic": "field",
                    "mode": "charges",
                    "q1": 5,
                    "q2": -5,
                    "distanceCm": 20,
                    "eps": 1,
                },
            },
            {
                "source_label": "Vận dụng · Chồng chất điện trường vuông góc",
                "prompt_markdown": r"Hai điện tích điểm $q_1 = 3\ \mu\text{C}$ và $q_2 = 4\ \mu\text{C}$ đặt tại hai điểm $A, B$ trong chân không. Xét điểm $M$ sao cho $MA = MB = 10\ \text{cm}$ và $\widehat{AMB} = 90^\circ$. Tính độ lớn cường độ điện trường tổng hợp tại $M$.",
                "hint_markdown": r"Vì $\widehat{AMB} = 90^\circ$ nên $\vec{E}_1 \perp \vec{E}_2$, áp dụng định lí Pythagore $E_M = \sqrt{E_1^2 + E_2^2}$.",
                "solution_markdown": r"""- Đổi đơn vị: $MA = MB = 0,1\ \text{m}$.
- Độ lớn cường độ điện trường do từng điện tích gây ra tại $M$:
$$E_1 = 9\cdot 10^9 \cdot \frac{3\cdot 10^{-6}}{0,1^2} = 2,7\cdot 10^6\ \text{V/m}$$
$$E_2 = 9\cdot 10^9 \cdot \frac{4\cdot 10^{-6}}{0,1^2} = 3,6\cdot 10^6\ \text{V/m}$$
- Vì $MA \perp MB$ nên $\vec{E}_1 \perp \vec{E}_2$. Độ lớn điện trường tổng hợp tại $M$:
$$E_M = \sqrt{E_1^2 + E_2^2} = \sqrt{(2,7)^2 + (3,6)^2}\cdot 10^6 = 4,5\cdot 10^6\ \text{V/m}$$
- **Đáp số:** $4,5\cdot 10^6\ \text{V/m}$.""",
                "lab_params": {
                    "focusTopic": "field",
                    "mode": "charges",
                    "q1": 3,
                    "q2": 4,
                    "distanceCm": 10,
                    "eps": 1,
                },
            },
            {
                "source_label": "Vận dụng · Hạt bụi mịn lơ lửng trong điện trường Trái Đất",
                "prompt_markdown": r"Gần bề mặt Trái Đất vào ngày trời quang, điện trường hướng thẳng đứng xuống dưới với độ lớn $E = 150\ \text{V/m}$. Một hạt bụi mịn có khối lượng $m = 3\cdot 10^{-12}\ \text{kg}$ nằm lơ lửng trong không khí. Lấy $g = 10\ \text{m/s}^2$, xác định dấu và độ lớn điện tích của hạt bụi.",
                "hint_markdown": r"Để hạt bụi lơ lửng thì lực điện hướng thẳng đứng lên trên (ngược chiều $\vec{E}$) và cân bằng với trọng lực $P = mg$.",
                "solution_markdown": r"""- Hạt bụi cân bằng khi $\vec{F}_đ + \vec{P} = \vec{0}$.
- Trọng lực $\vec{P}$ hướng xuống nên lực điện $\vec{F}_đ$ phải hướng lên, tức là **ngược chiều** với $\vec{E}$. Do đó hạt bụi mang **điện tích âm** ($q < 0$).
- Cân bằng độ lớn: $|q| E = m g$, suy ra:
$$|q| = \frac{m g}{E} = \frac{3\cdot 10^{-12} \cdot 10}{150} = 2\cdot 10^{-13}\ \text{C}$$
- Vậy điện tích của hạt bụi là $q = -2\cdot 10^{-13}\ \text{C} = -0,2\ \text{pC}$.
- **Đáp số:** $q = -2\cdot 10^{-13}\ \text{C}$.""",
            },
            {
                "source_label": "Vận dụng cao · Điểm có cường độ điện trường triệt tiêu",
                "prompt_markdown": r"Tại hai điểm $A, B$ cách nhau $15\ \text{cm}$ trong không khí, đặt hai điện tích điểm $q_1 = 9\ \mu\text{C}$ (tại $A$) và $q_2 = -4\ \mu\text{C}$ (tại $B$). Tìm vị trí điểm $M$ mà tại đó cường độ điện trường tổng hợp bằng không.",
                "hint_markdown": r"Vì $q_1, q_2$ trái dấu và $|q_1| > |q_2|$, điểm $M$ nằm ngoài đoạn $AB$ về phía điện tích có độ lớn nhỏ hơn (phía $B$), nên $MA - MB = 15\ \text{cm}$.",
                "solution_markdown": r"""- Điều kiện để $\vec{E}_M = \vec{E}_1 + \vec{E}_2 = \vec{0}$ là $\vec{E}_1$ và $\vec{E}_2$ cùng phương, ngược chiều và $E_1 = E_2$.
- Do $q_1 > 0, q_2 < 0$ (trái dấu) và $|q_1| > |q_2|$, điểm $M$ phải nằm trên đường thẳng $AB$, ở ngoài đoạn $AB$ và gần $B$ hơn: $MA = MB + 15\ (\text{cm})$.
- Từ $E_1 = E_2$:
$$k\frac{|q_1|}{MA^2} = k\frac{|q_2|}{MB^2} \Rightarrow \frac{MA}{MB} = \sqrt{\frac{9}{4}} = \frac{3}{2}$$
- Thay $MA = MB + 15$ vào tỉ lệ trên:
$$\frac{MB + 15}{MB} = \frac{3}{2} \Rightarrow 2\,MB + 30 = 3\,MB \Rightarrow MB = 30\ \text{cm}$$
- Suy ra $MA = 30 + 15 = 45\ \text{cm}$.
- **Đáp số:** Điểm $M$ nằm trên đường thẳng $AB$, ngoài đoạn $AB$, cách $B$ là $30\ \text{cm}$ và cách $A$ là $45\ \text{cm}$.""",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": r"Đại lượng nào đặc trưng cho điện trường về phương diện tác dụng lực tại một điểm?",
                "options": [r"Điện tích thử.", r"Cường độ điện trường.", r"Điện dung.", r"Công của lực điện."],
                "correct_index": 1,
                "explanation_markdown": r"Vectơ cường độ điện trường $\vec{E} = \vec{F}/q$ đặc trưng cho tác dụng lực của điện trường tại điểm xét.",
            },
            {
                "prompt_markdown": r"Đơn vị nào sau đây là đơn vị của cường độ điện trường trong hệ SI?",
                "options": [r"$\text{V}\cdot\text{m}$", r"$\text{V/m}$", r"$\text{C/m}$", r"$\text{J/C}$"],
                "correct_index": 1,
                "explanation_markdown": r"Cường độ điện trường có đơn vị là vôn trên mét ($\text{V/m}$) hoặc $\text{N/C}$.",
            },
            {
                "prompt_markdown": r"Phát biểu nào sau đây về đường sức của điện trường tĩnh là **sai**?",
                "options": [r"Các đường sức điện không bao giờ cắt nhau.", r"Nơi điện trường mạnh hơn thì các đường sức vẽ dày hơn.", r"Đường sức điện tĩnh là những đường cong khép kín.", r"Đường sức đi ra từ điện tích dương và kết thúc ở điện tích âm."],
                "correct_index": 2,
                "explanation_markdown": r"Đường sức của điện trường tĩnh là những đường không khép kín.",
            },
            {
                "prompt_markdown": r"Đặt một điện tích âm $q < 0$ vào trong điện trường có vectơ cường độ $\vec{E}$. Lực điện $\vec{F}$ tác dụng lên $q$ có đặc điểm nào?",
                "options": [r"Cùng phương, cùng chiều với $\vec{E}$.", r"Cùng phương, ngược chiều với $\vec{E}$.", r"Vuông góc với $\vec{E}$.", r"Bằng không."],
                "correct_index": 1,
                "explanation_markdown": r"Từ $\vec{F} = q\vec{E}$, khi $q < 0$ thì $\vec{F}$ cùng phương và ngược chiều với $\vec{E}$.",
            },
            {
                "prompt_markdown": r"Tại một điểm $M$ trong điện trường, nếu tăng độ lớn điện tích thử $q$ lên $3$ lần thì độ lớn cường độ điện trường $E$ tại $M$ sẽ:",
                "options": [r"tăng $3$ lần.", r"giảm $3$ lần.", r"tăng $9$ lần.", r"không thay đổi."],
                "correct_index": 3,
                "explanation_markdown": r"Cường độ điện trường tại một điểm không phụ thuộc vào điện tích thử đặt tại điểm đó.",
            },
            {
                "prompt_markdown": r"Cường độ điện trường do điện tích điểm $Q = 4\ \mu\text{C}$ gây ra tại điểm cách nó $30\ \text{cm}$ trong chân không có độ lớn là:",
                "options": [r"$4\cdot 10^5\ \text{V/m}$", r"$1,2\cdot 10^5\ \text{V/m}$", r"$4\cdot 10^4\ \text{V/m}$", r"$3,6\cdot 10^5\ \text{V/m}$"],
                "correct_index": 0,
                "explanation_markdown": r"$E = 9\cdot 10^9 \cdot \dfrac{4\cdot 10^{-6}}{0,3^2} = \dfrac{36\cdot 10^3}{0,09} = 4\cdot 10^5\ \text{V/m}$.",
            },
            {
                "prompt_markdown": r"Một điện tích điểm $Q$ gây ra tại $A$ (cách $Q$ đoạn $r$) cường độ điện trường $E$. Tại điểm $B$ cách $Q$ đoạn $2r$, cường độ điện trường có độ lớn là:",
                "options": [r"$E/2$", r"$E/4$", r"$2E$", r"$4E$"],
                "correct_index": 1,
                "explanation_markdown": r"Vì $E \propto 1/r^2$ nên khi khoảng cách tăng $2$ lần, cường độ điện trường giảm $4$ lần.",
            },
            {
                "prompt_markdown": r"Đặt điện tích thử $q = -2\ \mu\text{C}$ vào điểm có cường độ điện trường $E = 5000\ \text{V/m}$. Độ lớn lực điện tác dụng lên $q$ bằng:",
                "options": [r"$0,01\ \text{N}$", r"$0,1\ \text{N}$", r"$10\ \text{N}$", r"$2,5\cdot 10^{-3}\ \text{N}$"],
                "correct_index": 0,
                "explanation_markdown": r"$F = |q| E = 2\cdot 10^{-6} \cdot 5000 = 0,01\ \text{N}$.",
            },
            {
                "prompt_markdown": r"Hai điện tích điểm giống nhau ($q_1 = q_2 = q > 0$) đặt tại $A$ và $B$. Cường độ điện trường tổng hợp tại trung điểm $O$ của đoạn $AB$ bằng:",
                "options": [r"$0$", r"$2E_1$", r"$E_1$", r"$E_1 / 2$"],
                "correct_index": 0,
                "explanation_markdown": r"Tại trung điểm $O$, $\vec{E}_1$ và $\vec{E}_2$ cùng độ lớn nhưng ngược chiều nhau nên triệt tiêu: $\vec{E}_O = \vec{0}$.",
            },
            {
                "prompt_markdown": r"Trong thời tiết quang đãng, vectơ cường độ điện trường của Trái Đất gần mặt đất có chiều như thế nào?",
                "options": [r"Hướng thẳng đứng từ dưới lên trên.", r"Hướng thẳng đứng từ trên xuống dưới.", r"Hướng nằm ngang từ Đông sang Tây.", r"Hướng nằm ngang từ Bắc xuống Nam."],
                "correct_index": 1,
                "explanation_markdown": r"Bề mặt Trái Đất tích điện âm so với tầng điện li nên điện trường gần mặt đất hướng thẳng đứng từ trên xuống dưới.",
            },
        ],
    },
    # =========================================================================
    # BÀI 18: ĐIỆN TRƯỜNG ĐỀU
    # =========================================================================
    {
        "id": "phys-11-kntt-bai-18",
        "subject_id": "physics",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương III: Điện trường",
        "title": "Điện trường đều",
        "summary": "Khái niệm điện trường đều giữa hai bản phẳng song song E = U/d, chuyển động của điện tích bay song song và vuông góc đường sức (quỹ đạo parabol), ứng dụng máy in phun mực & ống tia âm cực, kèm 7 bài tập tự luận và 10 câu trắc nghiệm.",
        "sim_type": "electric_field",
        "sim_config": {
            "focusTopic": "uniform_field",
            "mode": "uniform",
            "U": 200,
            "dCm": 8,
        },
        "sort_order": 18,
        "theory_markdown": r"""### I. Mục tiêu bài học (Chuẩn GDPT 2018)
- Định nghĩa được điện trường đều và nhận diện hệ đường sức của điện trường đều.
- Thiết lập và vận dụng được công thức tính cường độ điện trường đều giữa hai bản phẳng song song $E = U/d$.
- Phân tích được chuyển động của hạt mang điện bay vào điện trường đều theo phương song song và vuông góc với đường sức điện (quỹ đạo parabol).
- Giải thích được nguyên lí lái tia điện tích trong máy in phun mực, dao động kí điện tử (CRT) và thí nghiệm đo điện tích Millikan.

---

### 1. Điện trường đều giữa hai bản phẳng song song
- **Điện trường đều** là điện trường mà vectơ cường độ điện trường $\vec{E}$ tại mọi điểm đều **như nhau về phương, chiều và độ lớn**.
- **Đường sức của điện trường đều** là những **đường thẳng song song và cách đều nhau**, hướng từ bản tích điện dương sang bản tích điện âm.
- Để tạo ra điện trường đều trong phòng thí nghiệm, người ta dùng hai bản kim loại phẳng đặt song song, cách nhau một khoảng $d$ (rất nhỏ so với kích thước bản) và nối vào nguồn điện có hiệu điện thế không đổi $U$:

**Cường độ điện trường đều giữa hai bản phẳng song song**
$$E = \frac{U}{d}$$

Trong đó $U$ là hiệu điện thế giữa hai bản ($\text{V}$), $d$ là khoảng cách giữa hai bản ($\text{m}$), $E$ là cường độ điện trường ($\text{V/m}$).

![Sơ đồ điện trường đều giữa hai bản phẳng song song](/uploads/phys_diag/bai18_dien_truong_deu.svg)

> 🔬 **Thực tế & Thực hành Lab Sagedawn:** Chuyển sang chế độ **Uniform Field** trên Lab, thay đổi hiệu điện thế $U$ và khoảng cách bản $d$ để thấy mật độ đường sức song song tăng lên khi $U$ tăng hoặc $d$ giảm.

---

### 2. Chuyển động của điện tích trong điện trường đều
Một hạt có khối lượng $m$, điện tích $q$ đặt trong điện trường đều $\vec{E}$ (bỏ qua trọng lực với hạt vi mô như electron, proton) chịu lực điện không đổi $\vec{F} = q\vec{E}$, nên thu được gia tốc không đổi:

**Gia tốc của hạt mang điện trong điện trường đều**
$$\vec{a} = \frac{q\vec{E}}{m}$$

Xét hai trường hợp chuyển động điển hình:
1. **Bay dọc theo phương đường sức:** Hạt chuyển động thẳng **nhanh dần đều** (nếu $\vec{F}$ cùng chiều $\vec{v}_0$) hoặc **chậm dần đều** (nếu $\vec{F}$ ngược chiều $\vec{v}_0$).
2. **Bay vuông góc với đường sức ($\vec{v}_0 \perp \vec{E}$):** Giống hệt bài toán ném ngang trong trọng trường! Chọn trục $Ox$ theo $\vec{v}_0$, trục $Oy$ theo hướng lực điện $\vec{F}$:
   - Theo phương $Ox$: chuyển động thẳng đều $x = v_0 t$.
   - Theo phương $Oy$: chuyển động nhanh dần đều không vận tốc đầu $y = \dfrac{1}{2} a_y t^2$ với $a_y = \dfrac{|q|E}{m}$.

**Phương trình quỹ đạo parabol khi bay vuông góc đường sức**
$$y = \frac{|q| E}{2 m v_0^2} x^2$$

| Phương chuyển động | Vận tốc thành phần | Phương trình tọa độ |
| :--- | :--- | :--- |
| **Theo trục $Ox$ ($\perp \vec{E}$)** | $v_x = v_0$ (không đổi) | $x = v_0 t$ |
| **Theo trục $Oy$ ($\parallel \vec{F}$)** | $v_y = a_y t = \dfrac{|q|E}{m} t$ | $y = \dfrac{1}{2}\dfrac{|q|E}{m} t^2$ |

> 💡 **Lưu ý giải toán:** Khi electron bay vào vùng điện trường đều giữa hai bản phẳng, cần chú ý $q_e < 0$ nên lực điện hướng **về phía bản dương** (ngược chiều đường sức). Thời gian hạt bay hết chiều dài $L$ của bản tụ là $t = L/v_0$.

---

### 3. Ứng dụng thực tiễn của điện trường đều
- **Máy in phun mực:** Các giọt mực siêu nhỏ đi qua bộ phận tích điện rồi bay qua cặp bản phẳng lái tia. Bằng cách thay đổi hiệu điện thế $U$ giữa hai bản lái, máy tính điều khiển chính xác độ lệch $y$ của từng giọt mực để in chữ và hình ảnh sắc nét lên giấy.
- **Ống phóng tia điện tử (CRT) & máy gia tốc:** Điện trường đều dọc trục dùng để tăng tốc chùm electron đến vận tốc rất lớn, còn hai cặp bản lái ngang và dọc dùng để điều hướng chùm tia quét lên màn huỳnh quang.

> ✅ **Ghi nhớ cốt lõi:** Giữa hai bản phẳng song song có $E = U/d$; điện tích bay vuông góc đường sức vạch ra quỹ đạo parabol lệch về phía bản trái dấu với nó.
""",
        "exercises": [
            {
                "source_label": "Cơ bản · Cường độ điện trường giữa hai bản phẳng",
                "prompt_markdown": r"Hai bản kim loại phẳng đặt song song, cách nhau $d = 6\ \text{cm}$ và được nối vào nguồn điện có hiệu điện thế không đổi $U = 240\ \text{V}$. Tính độ lớn cường độ điện trường đều giữa hai bản phẳng.",
                "hint_markdown": r"Đổi $d = 0,06\ \text{m}$ rồi áp dụng công thức $E = U/d$.",
                "solution_markdown": r"""- Đổi đơn vị: $d = 6\ \text{cm} = 0,06\ \text{m}$.
- Độ lớn cường độ điện trường đều giữa hai bản phẳng:
$$E = \frac{U}{d} = \frac{240}{0,06} = 4000\ \text{V/m} = 4\ \text{kV/m}$$
- **Đáp số:** $4000\ \text{V/m}$.""",
                "lab_params": {
                    "focusTopic": "uniform_field",
                    "mode": "uniform",
                    "U": 240,
                    "dCm": 6,
                },
            },
            {
                "source_label": "Cơ bản · Lực điện và gia tốc của proton trong điện trường đều",
                "prompt_markdown": r"Đặt một hạt proton ($q = 1,6\cdot 10^{-19}\ \text{C}$, $m = 1,67\cdot 10^{-27}\ \text{kg}$) vào giữa hai bản phẳng song song cách nhau $d = 8\ \text{cm}$ có hiệu điện thế $U = 160\ \text{V}$. Tính lực điện và độ lớn gia tốc của proton (bỏ qua trọng lực).",
                "hint_markdown": r"Tính $E = U/d$, sau đó tính $F = qE$ và $a = F/m$.",
                "solution_markdown": r"""- Cường độ điện trường giữa hai bản:
$$E = \frac{U}{d} = \frac{160}{0,08} = 2000\ \text{V/m}$$
- Độ lớn lực điện tác dụng lên proton (hướng cùng chiều $\vec{E}$):
$$F = qE = 1,6\cdot 10^{-19} \cdot 2000 = 3,2\cdot 10^{-16}\ \text{N}$$
- Độ lớn gia tốc của proton:
$$a = \frac{F}{m} = \frac{3,2\cdot 10^{-16}}{1,67\cdot 10^{-27}} \approx 1,92\cdot 10^{11}\ \text{m/s}^2$$
- **Đáp số:** $F = 3,2\cdot 10^{-16}\ \text{N}$; $a \approx 1,92\cdot 10^{11}\ \text{m/s}^2$.""",
                "lab_params": {
                    "focusTopic": "uniform_field",
                    "mode": "uniform",
                    "U": 160,
                    "dCm": 8,
                },
            },
            {
                "source_label": "Thông hiểu · Electron tăng tốc dọc theo đường sức",
                "prompt_markdown": r"Một electron ($m_e = 9,1\cdot 10^{-31}\ \text{kg}$, $q_e = -1,6\cdot 10^{-19}\ \text{C}$) bắt đầu chuyển động không vận tốc đầu từ bản âm sang bản dương của hai bản phẳng song song cách nhau $10\ \text{cm}$, có hiệu điện thế $U = 182\ \text{V}$. Tính vận tốc của electron ngay trước khi đập vào bản dương.",
                "hint_markdown": r"Tính gia tốc $a = \dfrac{|q_e|U}{m_e d}$ rồi dùng $v^2 = 2ad$, hoặc dùng trực tiếp $\dfrac{1}{2} m_e v^2 = |q_e| U$.",
                "solution_markdown": r"""- Electron chịu lực điện không đổi hướng từ bản âm sang bản dương nên chuyển động nhanh dần đều với gia tốc $a = \dfrac{|q_e| E}{m_e} = \dfrac{|q_e| U}{m_e d}$.
- Khi đi hết quãng đường $d$ đến bản dương:
$$v^2 - 0 = 2ad = 2\cdot \frac{|q_e| U}{m_e d} \cdot d = \frac{2 |q_e| U}{m_e}$$
- Thay số:
$$v = \sqrt{\frac{2 \cdot 1,6\cdot 10^{-19} \cdot 182}{9,1\cdot 10^{-31}}} = \sqrt{64\cdot 10^{12}} = 8\cdot 10^6\ \text{m/s}$$
- **Đáp số:** $8\cdot 10^6\ \text{m/s}$.""",
                "lab_params": {
                    "focusTopic": "uniform_field",
                    "mode": "uniform",
                    "U": 182,
                    "dCm": 10,
                },
            },
            {
                "source_label": "Thông hiểu · Quãng đường hãm lại khi bay cùng chiều điện trường",
                "prompt_markdown": r"Giữa hai bản phẳng cách nhau $5\ \text{cm}$ có hiệu điện thế $U = 250\ \text{V}$. Một hạt mang điện $q = -2\ \mu\text{C}$, khối lượng $m = 4\cdot 10^{-6}\ \text{kg}$ bay vào điện trường dọc theo chiều đường sức với vận tốc ban đầu $v_0 = 10\ \text{m/s}$. Tính quãng đường hạt đi được cho tới khi dừng lại (bỏ qua trọng lực).",
                "hint_markdown": r"Do $q < 0$ nên lực điện ngược chiều $\vec{v}_0$, hạt chuyển động chậm dần đều với $a = -\dfrac{|q|E}{m}$.",
                "solution_markdown": r"""- Cường độ điện trường giữa hai bản: $E = \dfrac{250}{0,05} = 5000\ \text{V/m}$.
- Vì $q < 0$ nên lực điện hướng ngược chiều đường sức, tức ngược chiều chuyển động. Gia tốc của hạt:
$$a = -\frac{|q| E}{m} = -\frac{2\cdot 10^{-6} \cdot 5000}{4\cdot 10^{-6}} = -2500\ \text{m/s}^2$$
- Quãng đường hạt đi được đến khi dừng lại ($v = 0$):
$$s = \frac{0 - v_0^2}{2a} = \frac{-10^2}{2\cdot (-2500)} = 0,02\ \text{m} = 2\ \text{cm}$$
- **Đáp số:** $2\ \text{cm}$.""",
                "lab_params": {
                    "focusTopic": "uniform_field",
                    "mode": "uniform",
                    "U": 250,
                    "dCm": 5,
                },
            },
            {
                "source_label": "Vận dụng · Giọt dầu cân bằng giữa hai bản ngang",
                "prompt_markdown": r"Hai bản kim loại phẳng đặt nằm ngang, song song, cách nhau $d = 4\ \text{cm}$, bản trên tích điện dương và bản dưới tích điện âm. Một giọt dầu có khối lượng $m = 6,4\cdot 10^{-15}\ \text{kg}$ nằm lơ lửng giữa hai bản khi hiệu điện thế là $U = 320\ \text{V}$. Lấy $g = 10\ \text{m/s}^2$, xác định điện tích của giọt dầu và số electron dư trên giọt dầu.",
                "hint_markdown": r"Lực điện hướng lên trên nên $q < 0$. Cân bằng $|q|E = mg$ để tìm $|q|$, rồi chia cho $e = 1,6\cdot 10^{-19}\ \text{C}$.",
                "solution_markdown": r"""- Cường độ điện trường hướng thẳng đứng xuống dưới có độ lớn:
$$E = \frac{U}{d} = \frac{320}{0,04} = 8000\ \text{V/m}$$
- Để giọt dầu lơ lửng, lực điện phải hướng thẳng đứng lên trên (ngược chiều $\vec{E}$), suy ra giọt dầu mang **điện tích âm** (dư electron).
- Từ điều kiện cân bằng $|q| E = m g$:
$$|q| = \frac{m g}{E} = \frac{6,4\cdot 10^{-15} \cdot 10}{8000} = 8\cdot 10^{-18}\ \text{C} \Rightarrow q = -8\cdot 10^{-18}\ \text{C}$$
- Số electron dư trên giọt dầu:
$$N = \frac{|q|}{e} = \frac{8\cdot 10^{-18}}{1,6\cdot 10^{-19}} = 50\ \text{electron}$$
- **Đáp số:** $q = -8\cdot 10^{-18}\ \text{C}$; dư $50$ electron.""",
            },
            {
                "source_label": "Vận dụng · Quỹ đạo parabol của giọt mực trong máy in phun",
                "prompt_markdown": r"Trong đầu in của máy in phun mực, một giọt mực có khối lượng $m = 1,2\cdot 10^{-10}\ \text{kg}$, điện tích $q = -2,4\cdot 10^{-13}\ \text{C}$ bay vào giữa hai bản lái tia dài $L = 2\ \text{cm}$ với vận tốc ban đầu $v_0 = 20\ \text{m/s}$ vuông góc với các đường sức điện trường đều $E = 10^5\ \text{V/m}$. Bỏ qua trọng lực, tính độ lệch $y$ của giọt mực theo phương vuông góc với $\vec{v}_0$ khi vừa ra khỏi hai bản lái.",
                "hint_markdown": r"Tính thời gian bay $t = L/v_0$ và gia tốc $a_y = |q|E/m$, rồi tính $y = \dfrac{1}{2} a_y t^2$.",
                "solution_markdown": r"""- Đổi đơn vị: $L = 0,02\ \text{m}$.
- Thời gian giọt mực chuyển động trong vùng hai bản lái:
$$t = \frac{L}{v_0} = \frac{0,02}{20} = 10^{-3}\ \text{s}$$
- Gia tốc của giọt mực theo phương lực điện ($Oy$):
$$a_y = \frac{|q| E}{m} = \frac{2,4\cdot 10^{-13} \cdot 10^5}{1,2\cdot 10^{-10}} = 200\ \text{m/s}^2$$
- Độ lệch của giọt mực khi vừa ra khỏi bản lái:
$$y = \frac{1}{2} a_y t^2 = \frac{1}{2} \cdot 200 \cdot (10^{-3})^2 = 10^{-4}\ \text{m} = 0,1\ \text{mm}$$
- **Đáp số:** $0,1\ \text{mm}$.""",
            },
            {
                "source_label": "Vận dụng cao · Con lắc đơn cân bằng trong điện trường đều nằm ngang",
                "prompt_markdown": r"Một quả cầu nhỏ khối lượng $m = 4\ \text{g}$, mang điện tích $q = 5\ \mu\text{C}$ được treo bằng sợi dây cách điện mảnh, nhẹ trong một điện trường đều nằm ngang có cường độ $E = 6000\ \text{V/m}$. Lấy $g = 10\ \text{m/s}^2$, tính góc lệch $\alpha$ của dây treo so với phương thẳng đứng và lực căng dây $T$ khi quả cầu cân bằng.",
                "hint_markdown": r"Tại vị trí cân bằng: $\tan\alpha = \dfrac{F_đ}{P} = \dfrac{|q|E}{mg}$ và $T = \sqrt{P^2 + F_đ^2}$.",
                "solution_markdown": r"""- Đổi đơn vị: $m = 4\cdot 10^{-3}\ \text{kg}$, $q = 5\cdot 10^{-6}\ \text{C}$.
- Độ lớn trọng lực và lực điện tác dụng lên quả cầu:
$$P = m g = 4\cdot 10^{-3} \cdot 10 = 0,04\ \text{N}$$
$$F_đ = |q| E = 5\cdot 10^{-6} \cdot 6000 = 0,03\ \text{N}$$
- Vì $\vec{F}_đ \perp \vec{P}$, tại vị trí cân bằng dây treo lệch khỏi phương thẳng đứng một góc $\alpha$ thỏa mãn:
$$\tan\alpha = \frac{F_đ}{P} = \frac{0,03}{0,04} = 0,75 \Rightarrow \alpha \approx 36,87^\circ$$
- Độ lớn lực căng dây treo:
$$T = \sqrt{P^2 + F_đ^2} = \sqrt{0,04^2 + 0,03^2} = 0,05\ \text{N}$$
- **Đáp số:** $\alpha \approx 36,87^\circ$; $T = 0,05\ \text{N}$.""",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": r"Điện trường đều là điện trường có vectơ cường độ điện trường tại mọi điểm:",
                "options": [r"có cùng độ lớn nhưng khác chiều.", r"có cùng phương, cùng chiều và cùng độ lớn.", r"hướng về một tâm duy nhất.", r"tỉ lệ nghịch với bình phương khoảng cách."],
                "correct_index": 1,
                "explanation_markdown": r"Trong điện trường đều, $\vec{E}$ hoàn toàn như nhau về phương, chiều và độ lớn tại mọi điểm.",
            },
            {
                "prompt_markdown": r"Hình ảnh các đường sức của một điện trường đều là:",
                "options": [r"các đường tròn đồng tâm.", r"các tia xuất phát từ một điểm.", r"các đường thẳng song song và cách đều nhau.", r"các đường parabol song song."],
                "correct_index": 2,
                "explanation_markdown": r"Đường sức điện trường đều là những đường thẳng song song, cùng chiều và cách đều nhau.",
            },
            {
                "prompt_markdown": r"Hai bản kim loại phẳng song song cách nhau $4\ \text{cm}$, hiệu điện thế giữa hai bản là $120\ \text{V}$. Cường độ điện trường giữa hai bản bằng:",
                "options": [r"$30\ \text{V/m}$", r"$300\ \text{V/m}$", r"$3000\ \text{V/m}$", r"$480\ \text{V/m}$"],
                "correct_index": 2,
                "explanation_markdown": r"$E = U/d = 120 / 0,04 = 3000\ \text{V/m}$.",
            },
            {
                "prompt_markdown": r"Nếu giữ nguyên hiệu điện thế giữa hai bản phẳng song song nhưng tăng khoảng cách giữa hai bản lên $2$ lần thì cường độ điện trường giữa chúng sẽ:",
                "options": [r"tăng $2$ lần.", r"giảm $2$ lần.", r"tăng $4$ lần.", r"không đổi."],
                "correct_index": 1,
                "explanation_markdown": r"Vì $E = U/d$ nên khi $U$ không đổi và $d$ tăng $2$ lần thì $E$ giảm $2$ lần.",
            },
            {
                "prompt_markdown": r"Một electron bay vào khoảng không gian giữa hai bản phẳng song song tích điện trái dấu theo phương vuông góc với đường sức điện. Bỏ qua trọng lực, quỹ đạo của electron là:",
                "options": [r"đường thẳng hướng về bản âm.", r"một nhánh parabol cong về phía bản dương.", r"một nhánh parabol cong về phía bản âm.", r"cung tròn đều."],
                "correct_index": 1,
                "explanation_markdown": r"Electron mang điện âm nên lực điện kéo nó về phía bản dương; kết hợp chuyển động đều theo phương ngang tạo thành quỹ đạo parabol cong về bản dương.",
            },
            {
                "prompt_markdown": r"Khi một hạt mang điện bay vuông góc vào điện trường đều (bỏ qua trọng lực), thành phần vận tốc theo phương vuông góc với đường sức điện sẽ:",
                "options": [r"tăng đều theo thời gian.", r"giảm đều theo thời gian.", r"không thay đổi.", r"biến thiên điều hòa."],
                "correct_index": 2,
                "explanation_markdown": r"Không có thành phần lực nào tác dụng theo phương vuông góc với đường sức nên $v_x = v_0$ không đổi.",
            },
            {
                "prompt_markdown": r"Trong một điện trường đều $E = 2500\ \text{V/m}$, lực điện tác dụng lên điện tích $q = 4\ \mu\text{C}$ có độ lớn là:",
                "options": [r"$0,01\ \text{N}$", r"$0,1\ \text{N}$", r"$10\ \text{N}$", r"$6,25\cdot 10^{-3}\ \text{N}$"],
                "correct_index": 0,
                "explanation_markdown": r"$F = |q| E = 4\cdot 10^{-6} \cdot 2500 = 0,01\ \text{N}$.",
            },
            {
                "prompt_markdown": r"Một proton và một electron cùng được đặt tự do (không vận tốc đầu) trong cùng một điện trường đều. Nhận xét nào đúng?",
                "options": [r"Chúng chịu lực điện cùng chiều và cùng độ lớn.", r"Chúng chịu lực điện ngược chiều nhưng cùng độ lớn.", r"Chúng có cùng độ lớn gia tốc.", r"Proton có gia tốc lớn hơn electron."],
                "correct_index": 1,
                "explanation_markdown": r"Proton và electron có điện tích bằng nhau về độ lớn ($e$) nhưng trái dấu nên lực điện có cùng độ lớn và ngược chiều; do $m_e \ll m_p$ nên gia tốc electron lớn hơn nhiều.",
            },
            {
                "prompt_markdown": r"Để một giọt mực tích điện âm đi qua vùng bản lái tia bị lệch nhiều hơn, ta có thể thực hiện cách nào sau đây?",
                "options": [r"Giảm hiệu điện thế giữa hai bản lái.", r"Tăng vận tốc ban đầu $v_0$ của giọt mực.", r"Tăng hiệu điện thế giữa hai bản lái.", r"Tăng khoảng cách giữa hai bản lái (giữ nguyên $U$)."],
                "correct_index": 2,
                "explanation_markdown": r"Độ lệch $y = \dfrac{|q| U L^2}{2 m d v_0^2}$ tỉ lệ thuận với $U$, nên tăng $U$ làm giọt mực lệch nhiều hơn.",
            },
            {
                "prompt_markdown": r"Hai bản phẳng đặt nằm ngang, bản trên tích điện dương, bản dưới tích điện âm. Một hạt bụi mang điện tích dương được thả nhẹ ở chính giữa hai bản sẽ chuyển động thế nào (có tính trọng lực)?",
                "options": [r"Đứng yên lơ lửng.", r"Chuyển động nhanh dần đều đi xuống bản dưới.", r"Chuyển động chậm dần đều đi xuống.", r"Chuyển động đi lên bản trên."],
                "correct_index": 1,
                "explanation_markdown": r"Cả trọng lực $\vec{P}$ và lực điện $\vec{F}_đ$ (với $q > 0$, $\vec{E}$ hướng xuống) đều hướng thẳng đứng xuống dưới nên hạt chuyển động nhanh dần đều đi xuống.",
            },
        ],
    },
    # =========================================================================
    # BÀI 19: THẾ NĂNG ĐIỆN
    # =========================================================================
    {
        "id": "phys-11-kntt-bai-19",
        "subject_id": "physics",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương III: Điện trường",
        "title": "Thế năng điện",
        "summary": "Công của lực điện A_MN = qEd không phụ thuộc hình dạng đường đi (trường thế), thế năng điện trong điện trường đều W_M = qEd và điện trường bất kì, liên hệ A_MN = W_M - W_N, kèm 7 bài tập tự luận và 10 câu trắc nghiệm.",
        "sim_type": "electric_field",
        "sim_config": {
            "focusTopic": "potential_energy",
            "mode": "uniform",
            "U": 300,
            "dCm": 10,
            "moveDistCm": 4,
        },
        "sort_order": 19,
        "theory_markdown": r"""### I. Mục tiêu bài học (Chuẩn GDPT 2018)
- Viết được công thức tính công của lực điện trong điện trường đều và nêu được tính chất không phụ thuộc hình dạng đường đi của công lực điện.
- Định nghĩa được thế năng của một điện tích trong điện trường đều và trong điện trường bất kì.
- Vận dụng được mối liên hệ giữa công của lực điện và độ giảm thế năng điện ($A_{MN} = W_M - W_N$) cùng định lí động năng để giải bài tập.

---

### 1. Công của lực điện trong điện trường đều
Khi một điện tích điểm $q$ dịch chuyển từ điểm $M$ đến điểm $N$ trong điện trường đều $\vec{E}$ dọc theo một đoạn thẳng $MN$ hợp với vectơ $\vec{E}$ góc $\alpha$, công của lực điện là:

**Công của lực điện trong điện trường đều**
$$A_{MN} = q E s \cos\alpha = q E d$$

Trong đó:
- $s = MN$ là độ dài quãng đường ($\text{m}$).
- $d = s \cos\alpha = \overline{M'N'}$ là **độ dài đại số của hình chiếu** đoạn dịch chuyển $\overrightarrow{MN}$ lên một đường sức điện ($d > 0$ nếu hình chiếu cùng chiều $\vec{E}$; $d < 0$ nếu hình chiếu ngược chiều $\vec{E}$).

![Sơ đồ công của lực điện trong điện trường đều](/uploads/phys_diag/bai19_cong_dien_truong.svg)

**Tính chất trường thế của điện trường tĩnh:**
- Công của lực điện khi di chuyển điện tích từ $M$ đến $N$ **không phụ thuộc vào hình dạng đường đi**, mà chỉ phụ thuộc vào vị trí điểm đầu $M$ và điểm cuối $N$.
- Công của lực điện dọc theo một **đường cong kín bất kì luôn bằng $0$** ($A_{\text{kín}} = 0$).

> 💡 **Lưu ý giải toán:** Khi dùng $A_{MN} = q E d$, phải giữ nguyên **dấu đại số** của cả $q$ và $d$. Nếu điểm $M$ và $N$ nằm trên cùng một mặt phẳng vuông góc với $\vec{E}$ thì $d = 0 \Rightarrow A_{MN} = 0$.

---

### 2. Thế năng của một điện tích trong điện trường
Thế năng điện của một điện tích $q$ tại điểm $M$ đặc trưng cho **khả năng sinh công của điện trường** khi đặt điện tích $q$ tại điểm đó.

- **Trong điện trường đều** (chọn mốc thế năng tại bản âm, $d_M$ là khoảng cách từ $M$ tới bản âm):

**Thế năng điện trong điện trường đều**
$$W_M = q E d_M$$

- **Trong điện trường bất kì** (chọn mốc thế năng ở vô cực, nơi lực điện triệt tiêu): Thế năng của điện tích $q$ tại $M$ có giá trị bằng công của lực điện làm dịch chuyển điện tích $q$ từ $M$ ra vô cực:

**Thế năng điện trong điện trường bất kì**
$$W_M = A_{M\infty}$$

| Đại lượng | Kí hiệu | Đơn vị SI | Lưu ý dấu |
| :--- | :---: | :---: | :--- |
| Công lực điện | $A_{MN}$ | Jun ($\text{J}$) | Có thể dương, âm hoặc bằng $0$ |
| Thế năng điện | $W_M$ | Jun ($\text{J}$) | Phụ thuộc vào cách chọn mốc thế năng |
| Độ giảm thế năng | $W_M - W_N$ | Jun ($\text{J}$) | **Không phụ thuộc** vào cách chọn mốc |

---

### 3. Mối liên hệ giữa công của lực điện và thế năng điện
Khi điện tích $q$ di chuyển từ $M$ đến $N$ trong điện trường, công của lực điện bằng **độ giảm thế năng điện** của điện tích:

**Liên hệ công của lực điện và thế năng điện**
$$A_{MN} = W_M - W_N$$

Nếu điện tích chỉ chịu tác dụng của lực điện, cơ năng của nó được bảo toàn (tổng động năng và thế năng không đổi), đồng thời độ biến thiên động năng bằng công của lực điện:

**Định lí động năng cho điện tích trong điện trường**
$$W_{\text{đ}N} - W_{\text{đ}M} = A_{MN} = W_M - W_N$$

> 🔬 **Thực tế & Thực hành Lab Sagedawn:** Chọn chế độ **Potential Energy** trên Lab, di chuyển điện tích thử giữa hai bản phẳng theo đường thẳng hoặc đường gấp khúc để thấy giá trị $A_{MN}$ chỉ phụ thuộc khoảng cách hình chiếu dọc đường sức.

> ✅ **Ghi nhớ cốt lõi:** Lực điện là lực thế nên $A_{MN} = qEd = W_M - W_N$, không phụ thuộc hình dạng đường đi và luôn bằng $0$ trên mọi chu trình kín.
""",
        "exercises": [
            {
                "source_label": "Cơ bản · Công của lực điện dọc theo đường sức",
                "prompt_markdown": r"Giữa hai bản phẳng song song cách nhau $10\ \text{cm}$ có hiệu điện thế $U = 200\ \text{V}$. Tính công của lực điện khi một điện tích $q = 4\ \mu\text{C}$ dịch chuyển một đoạn $5\ \text{cm}$ dọc theo cùng chiều đường sức điện.",
                "hint_markdown": r"Tính $E = U/d_{\text{bản}}$, rồi áp dụng $A = q E s$ (vì cùng chiều đường sức nên $d = s = 0,05\ \text{m}$).",
                "solution_markdown": r"""- Cường độ điện trường giữa hai bản:
$$E = \frac{U}{d_{\text{bản}}} = \frac{200}{0,1} = 2000\ \text{V/m}$$
- Vì điện tích dịch chuyển cùng chiều đường sức nên $d = +0,05\ \text{m}$.
- Công của lực điện:
$$A = q E d = 4\cdot 10^{-6} \cdot 2000 \cdot 0,05 = 4\cdot 10^{-4}\ \text{J} = 0,4\ \text{mJ}$$
- **Đáp số:** $4\cdot 10^{-4}\ \text{J}$ (hay $0,4\ \text{mJ}$).""",
                "lab_params": {
                    "focusTopic": "potential_energy",
                    "mode": "uniform",
                    "U": 200,
                    "dCm": 10,
                    "moveDistCm": 5,
                },
            },
            {
                "source_label": "Cơ bản · Thế năng điện của điện tích tại một điểm",
                "prompt_markdown": r"Hai bản phẳng song song cách nhau $10\ \text{cm}$ có hiệu điện thế $U = 300\ \text{V}$. Chọn mốc thế năng tại bản âm. Tính thế năng điện của điện tích $q = 2\ \mu\text{C}$ đặt tại điểm $M$ cách bản âm $6\ \text{cm}$.",
                "hint_markdown": r"Tính $E = U/d_{\text{bản}}$ rồi dùng $W_M = q E d_M$.",
                "solution_markdown": r"""- Cường độ điện trường đều giữa hai bản:
$$E = \frac{300}{0,1} = 3000\ \text{V/m}$$
- Khoảng cách từ điểm $M$ đến bản âm (mốc thế năng) là $d_M = 0,06\ \text{m}$.
- Thế năng điện của $q$ tại $M$:
$$W_M = q E d_M = 2\cdot 10^{-6} \cdot 3000 \cdot 0,06 = 3,6\cdot 10^{-4}\ \text{J} = 0,36\ \text{mJ}$$
- **Đáp số:** $3,6\cdot 10^{-4}\ \text{J}$ (hay $0,36\ \text{mJ}$).""",
                "lab_params": {
                    "focusTopic": "potential_energy",
                    "mode": "uniform",
                    "U": 300,
                    "dCm": 10,
                    "moveDistCm": 6,
                },
            },
            {
                "source_label": "Thông hiểu · Công lực điện theo phương hợp góc với đường sức",
                "prompt_markdown": r"Giữa hai bản phẳng song song cách nhau $8\ \text{cm}$ có hiệu điện thế $U = 240\ \text{V}$. Một điện tích $q = -5\ \mu\text{C}$ di chuyển theo đoạn thẳng $MN = 8\ \text{cm}$ hợp với chiều đường sức điện một góc $\alpha = 60^\circ$. Tính công của lực điện trên đoạn $MN$.",
                "hint_markdown": r"Tính $E = U/d_{\text{bản}}$, hình chiếu $d = MN\cos 60^\circ$, rồi thay vào $A_{MN} = q E d$ (nhớ giữ dấu âm của $q$).",
                "solution_markdown": r"""- Cường độ điện trường đều: $E = \dfrac{240}{0,08} = 3000\ \text{V/m}$.
- Hình chiếu đại số của đoạn dịch chuyển lên đường sức điện:
$$d = MN \cos 60^\circ = 0,08 \cdot 0,5 = 0,04\ \text{m}$$
- Công của lực điện:
$$A_{MN} = q E d = (-5\cdot 10^{-6}) \cdot 3000 \cdot 0,04 = -6\cdot 10^{-4}\ \text{J} = -0,6\ \text{mJ}$$
- **Đáp số:** $-6\cdot 10^{-4}\ \text{J}$ (công cản).""",
                "lab_params": {
                    "focusTopic": "potential_energy",
                    "mode": "uniform",
                    "U": 240,
                    "dCm": 8,
                    "moveDistCm": 4,
                },
            },
            {
                "source_label": "Thông hiểu · Liên hệ giữa công lực điện và độ giảm thế năng",
                "prompt_markdown": r"Trong điện trường đều giữa hai bản phẳng cách nhau $10\ \text{cm}$ với $U = 400\ \text{V}$ (chọn mốc thế năng tại bản âm), một điện tích $q = 3\ \mu\text{C}$ dịch chuyển từ điểm $M$ (cách bản âm $8\ \text{cm}$) đến điểm $N$ (cách bản âm $3\ \text{cm}$). Tính thế năng tại $M$, tại $N$ và công $A_{MN}$.",
                "hint_markdown": r"Tính $W_M = q E d_M$, $W_N = q E d_N$, sau đó tính $A_{MN} = W_M - W_N$.",
                "solution_markdown": r"""- Cường độ điện trường giữa hai bản: $E = \dfrac{400}{0,1} = 4000\ \text{V/m}$.
- Thế năng điện tại $M$ ($d_M = 0,08\ \text{m}$) và tại $N$ ($d_N = 0,03\ \text{m}$):
$$W_M = 3\cdot 10^{-6} \cdot 4000 \cdot 0,08 = 9,6\cdot 10^{-4}\ \text{J}$$
$$W_N = 3\cdot 10^{-6} \cdot 4000 \cdot 0,03 = 3,6\cdot 10^{-4}\ \text{J}$$
- Công của lực điện khi điện tích đi từ $M$ đến $N$:
$$A_{MN} = W_M - W_N = 9,6\cdot 10^{-4} - 3,6\cdot 10^{-4} = 6\cdot 10^{-4}\ \text{J} = 0,6\ \text{mJ}$$
- **Đáp số:** $W_M = 0,96\ \text{mJ}$; $W_N = 0,36\ \text{mJ}$; $A_{MN} = 0,6\ \text{mJ}$.""",
                "lab_params": {
                    "focusTopic": "potential_energy",
                    "mode": "uniform",
                    "U": 400,
                    "dCm": 10,
                    "moveDistCm": 5,
                },
            },
            {
                "source_label": "Vận dụng · Công trên đường gấp khúc và chu trình kín",
                "prompt_markdown": r"Tam giác $ABC$ vuông tại $C$ có $AC = 6\ \text{cm}$, $BC = 8\ \text{cm}$ đặt trong điện trường đều $E = 5000\ \text{V/m}$ sao cho vectơ $\vec{E}$ cùng hướng với $\overrightarrow{AC}$. Tính công của lực điện khi di chuyển điện tích $q = 2\ \mu\text{C}$ dọc theo từng cạnh $AC$, $CB$, $BA$ và tổng công trên chu trình kín $ACBA$.",
                "hint_markdown": r"Chiếu từng cạnh lên phương đường sức song song với $AC$. Chú ý $CB \perp \vec{E}$.",
                "solution_markdown": r"""- Trên cạnh $AC$ (cùng chiều $\vec{E}$, $d_{AC} = +0,06\ \text{m}$):
$$A_{AC} = q E d_{AC} = 2\cdot 10^{-6} \cdot 5000 \cdot 0,06 = 6\cdot 10^{-4}\ \text{J}$$
- Trên cạnh $CB$ (vuông góc $\vec{E}$, $d_{CB} = 0$):
$$A_{CB} = 0$$
- Trên cạnh $BA$ (hình chiếu lên $\vec{E}$ là $\overrightarrow{CA}$, ngược chiều $\vec{E}$, $d_{BA} = -0,06\ \text{m}$):
$$A_{BA} = q E d_{BA} = 2\cdot 10^{-6} \cdot 5000 \cdot (-0,06) = -6\cdot 10^{-4}\ \text{J}$$
- Tổng công trên chu trình kín $ACBA$:
$$A_{ACBA} = A_{AC} + A_{CB} + A_{BA} = 6\cdot 10^{-4} + 0 - 6\cdot 10^{-4} = 0$$
- **Đáp số:** $A_{AC} = 0,6\ \text{mJ}$; $A_{CB} = 0$; $A_{BA} = -0,6\ \text{mJ}$; $A_{ACBA} = 0$.""",
            },
            {
                "source_label": "Vận dụng · Định lí động năng cho ion trong buồng gia tốc",
                "prompt_markdown": r"Một ion dương có khối lượng $m = 6,4\cdot 10^{-26}\ \text{kg}$ và điện tích $q = 3,2\cdot 10^{-19}\ \text{C}$ bắt đầu chuyển động không vận tốc đầu tại điểm $M$ trong điện trường đều $E = 2\cdot 10^4\ \text{V/m}$. Tính công của lực điện và vận tốc của ion khi nó đi được đoạn đường $d = 5\ \text{cm}$ dọc theo chiều đường sức điện đến điểm $N$.",
                "hint_markdown": r"Tính $A_{MN} = q E d$, sau đó áp dụng định lí động năng $\dfrac{1}{2} m v^2 = A_{MN}$.",
                "solution_markdown": r"""- Công của lực điện thực hiện trên đoạn $MN$ ($d = 0,05\ \text{m}$):
$$A_{MN} = q E d = 3,2\cdot 10^{-19} \cdot 2\cdot 10^4 \cdot 0,05 = 3,2\cdot 10^{-16}\ \text{J}$$
- Theo định lí động năng ($v_M = 0$):
$$\frac{1}{2} m v_N^2 = A_{MN} \Rightarrow v_N = \sqrt{\frac{2 A_{MN}}{m}} = \sqrt{\frac{2 \cdot 3,2\cdot 10^{-16}}{6,4\cdot 10^{-26}}} = \sqrt{10^{10}} = 10^5\ \text{m/s}$$
- **Đáp số:** $A_{MN} = 3,2\cdot 10^{-16}\ \text{J}$; $v_N = 10^5\ \text{m/s}$.""",
            },
            {
                "source_label": "Vận dụng cao · Bảo toàn cơ năng khi thả điện tích ra vô cực",
                "prompt_markdown": r"Trong điện trường của một điện tích dương cố định (chọn mốc thế năng ở vô cực), tại điểm $A$ một hạt bụi nhỏ khối lượng $m = 3,2\cdot 10^{-9}\ \text{kg}$ mang điện tích dương có thế năng điện $W_A = 1,6\cdot 10^{-5}\ \text{J}$. Thả nhẹ hạt bụi tại $A$ để nó chuyển động tự do ra rất xa (vô cực), bỏ qua trọng lực và lực cản không khí. Tính vận tốc cực đại của hạt bụi.",
                "hint_markdown": r"Áp dụng bảo toàn cơ năng giữa điểm $A$ và vô cực ($W_\infty = 0$): $W_A + 0 = 0 + \dfrac{1}{2} m v_{\max}^2$.",
                "solution_markdown": r"""- Vì hạt bụi chỉ chịu tác dụng của lực điện (lực thế) nên cơ năng được bảo toàn.
- Tại $A$, vận tốc ban đầu bằng $0$ nên $W_{\text{đ}A} = 0$. Ở vô cực, thế năng điện $W_\infty = 0$ và động năng đạt cực đại:
$$W_A + 0 = 0 + \frac{1}{2} m v_{\max}^2 \Rightarrow v_{\max} = \sqrt{\frac{2 W_A}{m}}$$
- Thay số:
$$v_{\max} = \sqrt{\frac{2 \cdot 1,6\cdot 10^{-5}}{3,2\cdot 10^{-9}}} = \sqrt{10^4} = 100\ \text{m/s}$$
- **Đáp số:** $100\ \text{m/s}$.""",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": r"Công của lực điện tác dụng lên một điện tích di chuyển từ điểm $M$ đến điểm $N$ trong điện trường tĩnh có đặc điểm nào?",
                "options": [r"Tỉ lệ thuận với chiều dài quãng đường đi được.", r"Không phụ thuộc vào hình dạng đường đi mà chỉ phụ thuộc vị trí $M$ và $N$.", r"Luôn luôn nhận giá trị dương.", r"Chỉ khác không khi điện tích đi dọc đường sức."],
                "correct_index": 1,
                "explanation_markdown": r"Điện trường tĩnh là trường thế, nên công lực điện chỉ phụ thuộc điểm đầu và điểm cuối, không phụ thuộc hình dạng đường đi.",
            },
            {
                "prompt_markdown": r"Trong công thức $A_{MN} = q E d$, đại lượng $d$ là gì?",
                "options": [r"Chiều dài quỹ đạo chuyển động của $q$.", r"Khoảng cách giữa hai bản phẳng.", r"Độ dài đại số của hình chiếu đoạn dịch chuyển $\overrightarrow{MN}$ lên đường sức điện.", r"Khoảng cách từ $M$ đến điện tích gây ra điện trường."],
                "correct_index": 2,
                "explanation_markdown": r"$d = s\cos\alpha$ là độ dài đại số của hình chiếu đoạn dịch chuyển lên phương đường sức điện.",
            },
            {
                "prompt_markdown": r"Một điện tích $q$ di chuyển dọc theo một đường tròn khép kín trong điện trường đều. Công của lực điện bằng bao nhiêu?",
                "options": [r"$q E \cdot 2\pi R$", r"$q E \cdot 2R$", r"$0$", r"$-q E \cdot \pi R$"],
                "correct_index": 2,
                "explanation_markdown": r"Điểm đầu trùng điểm cuối nên hình chiếu $d = 0 \Rightarrow A_{\text{kín}} = 0$.",
            },
            {
                "prompt_markdown": r"Một điện tích $q = 5\ \mu\text{C}$ dịch chuyển một đoạn $4\ \text{cm}$ ngược chiều đường sức của điện trường đều $E = 1000\ \text{V/m}$. Công của lực điện là:",
                "options": [r"$+2\cdot 10^{-4}\ \text{J}$", r"$-2\cdot 10^{-4}\ \text{J}$", r"$+2\cdot 10^{-2}\ \text{J}$", r"$0$"],
                "correct_index": 1,
                "explanation_markdown": r"Ngược chiều đường sức nên $d = -0,04\ \text{m} \Rightarrow A = 5\cdot 10^{-6} \cdot 1000 \cdot (-0,04) = -2\cdot 10^{-4}\ \text{J}$.",
            },
            {
                "prompt_markdown": r"Khi điện tích di chuyển vuông góc với các đường sức của một điện trường đều, công của lực điện có giá trị:",
                "options": [r"cực đại.", r"bằng $0$.", r"luôn dương.", r"luôn âm."],
                "correct_index": 1,
                "explanation_markdown": r"Vì $\alpha = 90^\circ \Rightarrow \cos 90^\circ = 0 \Rightarrow A = 0$.",
            },
            {
                "prompt_markdown": r"Biểu thức đúng thể hiện mối liên hệ giữa công của lực điện $A_{MN}$ và thế năng điện tại $M, N$ là:",
                "options": [r"$A_{MN} = W_N - W_M$", r"$A_{MN} = W_M - W_N$", r"$A_{MN} = W_M + W_N$", r"$A_{MN} = W_M / W_N$"],
                "correct_index": 1,
                "explanation_markdown": r"Công của lực điện bằng độ giảm thế năng điện: $A_{MN} = W_M - W_N$.",
            },
            {
                "prompt_markdown": r"Đơn vị của thế năng điện trong hệ SI là:",
                "options": [r"Vôn ($\text{V}$)", r"Coulomb ($\text{C}$)", r"Jun ($\text{J}$)", r"Vôn trên mét ($\text{V/m}$)"],
                "correct_index": 2,
                "explanation_markdown": r"Thế năng điện là một dạng năng lượng nên có đơn vị SI là jun ($\text{J}$).",
            },
            {
                "prompt_markdown": r"Nếu lực điện thực hiện công dương ($A_{MN} > 0$) lên một điện tích khi nó đi từ $M$ đến $N$, thì thế năng điện của điện tích sẽ:",
                "options": [r"tăng lên.", r"giảm đi.", r"không đổi.", r"bằng không."],
                "correct_index": 1,
                "explanation_markdown": r"$A_{MN} = W_M - W_N > 0 \Rightarrow W_N < W_M$, tức thế năng điện giảm đi.",
            },
            {
                "prompt_markdown": r"Một điện tích $q = -2\ \mu\text{C}$ chuyển động từ $M$ đến $N$ trong điện trường đều thì lực điện sinh công $A_{MN} = 8\cdot 10^{-4}\ \text{J}$. Biết thế năng tại $N$ là $W_N = 2\cdot 10^{-4}\ \text{J}$. Thế năng tại $M$ bằng:",
                "options": [r"$10^{-3}\ \text{J}$", r"$-6\cdot 10^{-4}\ \text{J}$", r"$6\cdot 10^{-4}\ \text{J}$", r"$4\cdot 10^{-4}\ \text{J}$"],
                "correct_index": 0,
                "explanation_markdown": r"$W_M = W_N + A_{MN} = 2\cdot 10^{-4} + 8\cdot 10^{-4} = 10^{-3}\ \text{J}$.",
            },
            {
                "prompt_markdown": r"Chọn mốc thế năng tại vô cực, thế năng điện của điện tích $q$ tại điểm $M$ trong điện trường bất kì được xác định bằng:",
                "options": [r"công lực điện đưa $q$ từ vô cực về $M$.", r"công lực điện đưa $q$ từ $M$ ra vô cực.", r"tích $qE$ tại $M$.", r"lực điện tại $M$."],
                "correct_index": 1,
                "explanation_markdown": r"Với mốc thế năng ở vô cực ($W_\infty = 0$), ta có $W_M = W_M - W_\infty = A_{M\infty}$.",
            },
        ],
    },
    # =========================================================================
    # BÀI 20: ĐIỆN THẾ
    # =========================================================================
    {
        "id": "phys-11-kntt-bai-20",
        "subject_id": "physics",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương III: Điện trường",
        "title": "Điện thế",
        "summary": "Khái niệm điện thế V = A/q và đơn vị Vôn (V), hiệu điện thế U_MN = V_M - V_N, công A_MN = qU_MN, liên hệ thế năng W_M = qV_M và mối liên hệ điện thế – cường độ điện trường E = U/d, kèm 7 bài tập tự luận và 10 câu trắc nghiệm.",
        "sim_type": "electric_field",
        "sim_config": {
            "focusTopic": "voltage",
            "mode": "uniform",
            "U": 120,
            "dCm": 4,
            "moveDistCm": 2,
        },
        "sort_order": 20,
        "theory_markdown": r"""### I. Mục tiêu bài học (Chuẩn GDPT 2018)
- Định nghĩa được điện thế tại một điểm trong điện trường, hiệu điện thế giữa hai điểm và đơn vị vôn ($\text{V}$).
- Thiết lập và vận dụng được các công thức liên hệ giữa thế năng điện, công của lực điện và hiệu điện thế ($W_M = q V_M$, $A_{MN} = q U_{MN}$).
- Phân tích được mối liên hệ giữa cường độ điện trường và điện thế trong điện trường đều ($E = U_{MN}/d_{MN}$), nhận diện được mặt đẳng thế.
- Vận dụng kiến thức về hiệu điện thế để giải thích các hiện tượng tăng tốc hạt, hãm tia điện tử và sự phóng điện trong không khí.

---

### 1. Điện thế và hiệu điện thế
- **Điện thế** tại một điểm $M$ trong điện trường là đại lượng đặc trưng cho điện trường tại điểm đó về phương diện **tạo ra thế năng** khi đặt điện tích thử $q$ vào. Nó được đo bằng thương số giữa công của lực điện làm dịch chuyển điện tích $q$ từ $M$ ra vô cực và độ lớn đại số của $q$:

**Định nghĩa điện thế tại một điểm**
$$V_M = \frac{A_{M\infty}}{q} = \frac{W_M}{q}$$

- **Đơn vị điện thế và hiệu điện thế** trong hệ SI là **vôn** (kí hiệu $\text{V}$): $1\ \text{V} = 1\ \text{J/C}$.
- **Hiệu điện thế** giữa hai điểm $M$ và $N$ trong điện trường là hiệu giữa điện thế tại $M$ và điện thế tại $N$:

**Hiệu điện thế giữa hai điểm và công của lực điện**
$$U_{MN} = V_M - V_N = \frac{A_{MN}}{q} \Rightarrow A_{MN} = q U_{MN} = q(V_M - V_N)$$

> 💡 **Lưu ý giải toán:** Giá trị điện thế $V_M$ phụ thuộc vào việc chọn mốc điện thế (thường chọn $V_\infty = 0$ hoặc chọn mặt đất/bản âm có $V = 0$), nhưng **hiệu điện thế $U_{MN} = V_M - V_N$ hoàn toàn không phụ thuộc vào cách chọn mốc**.

---

### 2. Mối liên hệ giữa điện thế và cường độ điện trường
Xét hai điểm $M, N$ trong điện trường đều $\vec{E}$, ta có $A_{MN} = q U_{MN} = q E d_{MN}$, suy ra:

**Liên hệ giữa cường độ điện trường và hiệu điện thế**
$$E = \frac{U_{MN}}{d_{MN}} = \frac{V_M - V_N}{d_{MN}}$$

Trong đó $d_{MN}$ là độ dài đại số của hình chiếu đoạn $\overrightarrow{MN}$ lên phương đường sức điện.

![Sơ đồ điện thế và hiệu điện thế giữa hai điểm](/uploads/phys_diag/bai20_dienthe.svg)

**Quy tắc chiều đường sức và mặt đẳng thế:**
- Nếu đi dọc theo chiều đường sức điện ($d_{MN} > 0$) thì $V_M - V_N = E d_{MN} > 0 \Rightarrow V_M > V_N$: **Đường sức điện luôn hướng từ nơi có điện thế cao sang nơi có điện thế thấp**.
- **Mặt đẳng thế** là tập hợp tất cả các điểm có cùng điện thế. Các đường sức điện luôn **vuông góc** với mặt đẳng thế; công của lực điện khi di chuyển điện tích trên cùng một mặt đẳng thế luôn bằng $0$.

| Đại lượng | Công thức liên hệ | Tính chất quan trọng |
| :--- | :--- | :--- |
| Thế năng điện | $W_M = q V_M$ | Phụ thuộc vào $q$ và mốc điện thế |
| Điện thế | $V_M = W_M / q$ | Không phụ thuộc $q$, phụ thuộc mốc |
| Hiệu điện thế | $U_{MN} = V_M - V_N = E d_{MN}$ | Không phụ thuộc $q$ và không phụ thuộc mốc |
| Công lực điện | $A_{MN} = q U_{MN}$ | Độc lập với hình dạng đường đi |

---

### 3. Đơn vị electron-vôn và ứng dụng kĩ thuật
- Trong vật lí nguyên tử và hạt nhân, năng lượng thường được đo bằng **electron-vôn** ($\text{eV}$): $1\ \text{eV}$ là năng lượng mà một electron thu được khi đi qua hiệu điện thế $1\ \text{V}$, với $1\ \text{eV} = 1,6\cdot 10^{-19}\ \text{J}$.
- **Ứng dụng bugi đánh lửa & ống tia X:** Khi hiệu điện thế đặt lên khe hở bugi vượt ngưỡng đánh thủng không khí ($E_{\max} \approx 3\cdot 10^6\ \text{V/m}$), tia lửa điện xuất hiện để đốt cháy hỗn hợp nhiên liệu. Trong ống tia X, hiệu điện thế hàng chục kilôvôn ($U \sim 10 - 100\ \text{kV}$) tăng tốc electron đạt động năng lớn trước khi đập vào đối catôt.

> 🔬 **Thực tế & Thực hành Lab Sagedawn:** Vào chế độ **Voltage** trên Lab, đặt vôn kế thăm dò giữa các vị trí khác nhau giữa hai bản phẳng để kiểm chứng quy luật điện thế giảm đều dọc theo đường sức và không đổi theo phương vuông góc đường sức.

> ✅ **Ghi nhớ cốt lõi:** Đường sức điện hướng theo chiều giảm của điện thế; $A_{MN} = q U_{MN}$ và $U_{MN} = E d_{MN}$ là cặp công thức nền tảng giải nhanh hầu hết bài toán điện thế.
""",
        "exercises": [
            {
                "source_label": "Cơ bản · Tính điện thế tại một điểm",
                "prompt_markdown": r"Để di chuyển một điện tích $q = 5\ \mu\text{C}$ từ điểm $M$ trong điện trường ra vô cực, lực điện thực hiện một công $A_{M\infty} = 2\cdot 10^{-3}\ \text{J}$. Tính điện thế tại $M$ (chọn mốc điện thế ở vô cực). Nếu đặt điện tích $q' = -3\ \mu\text{C}$ tại $M$ thì thế năng điện của nó bằng bao nhiêu?",
                "hint_markdown": r"Áp dụng $V_M = A_{M\infty}/q$ và $W_M' = q' V_M$.",
                "solution_markdown": r"""- Điện thế tại điểm $M$:
$$V_M = \frac{A_{M\infty}}{q} = \frac{2\cdot 10^{-3}}{5\cdot 10^{-6}} = 400\ \text{V}$$
- Thế năng điện của $q' = -3\ \mu\text{C}$ đặt tại $M$:
$$W_M' = q' V_M = (-3\cdot 10^{-6}) \cdot 400 = -1,2\cdot 10^{-3}\ \text{J} = -1,2\ \text{mJ}$$
- **Đáp số:** $V_M = 400\ \text{V}$; $W_M' = -1,2\ \text{mJ}$.""",
            },
            {
                "source_label": "Cơ bản · Hiệu điện thế và công của lực điện",
                "prompt_markdown": r"Giữa hai bản phẳng song song cách nhau $5\ \text{cm}$ có hiệu điện thế $U = 150\ \text{V}$. Xét hai điểm $M$ (cách bản âm $4\ \text{cm}$) và $N$ (cách bản âm $1\ \text{cm}$). Tính hiệu điện thế $U_{MN}$ và công của lực điện khi đưa điện tích $q = 2\ \mu\text{C}$ từ $M$ đến $N$.",
                "hint_markdown": r"Tính $E = U/d$, sau đó $U_{MN} = E(d_M - d_N)$ và $A_{MN} = q U_{MN}$.",
                "solution_markdown": r"""- Cường độ điện trường đều giữa hai bản:
$$E = \frac{150}{0,05} = 3000\ \text{V/m}$$
- Hiệu điện thế giữa $M$ và $N$ ($d_{MN} = d_M - d_N = 4 - 1 = 3\ \text{cm} = 0,03\ \text{m}$):
$$U_{MN} = E \cdot d_{MN} = 3000 \cdot 0,03 = 90\ \text{V}$$
- Công của lực điện khi đưa $q$ từ $M$ đến $N$:
$$A_{MN} = q U_{MN} = 2\cdot 10^{-6} \cdot 90 = 1,8\cdot 10^{-4}\ \text{J} = 0,18\ \text{mJ}$$
- **Đáp số:** $U_{MN} = 90\ \text{V}$; $A_{MN} = 0,18\ \text{mJ}$.""",
                "lab_params": {
                    "focusTopic": "voltage",
                    "mode": "uniform",
                    "U": 150,
                    "dCm": 5,
                    "moveDistCm": 3,
                },
            },
            {
                "source_label": "Thông hiểu · Xác định điện thế khi đổi mốc điện thế",
                "prompt_markdown": r"Hai bản phẳng song song cách nhau $6\ \text{cm}$ có hiệu điện thế $U = 120\ \text{V}$. Điểm $A$ cách bản âm $4\ \text{cm}$, điểm $B$ cách bản âm $2\ \text{cm}$. Tính điện thế $V_A, V_B$ và hiệu điện thế $U_{AB}$ trong hai trường hợp: (a) chọn mốc điện thế tại bản âm; (b) chọn mốc điện thế tại điểm $B$.",
                "hint_markdown": r"Tính $E = 2000\ \text{V/m}$, xác định điện thế từng điểm theo công thức $V_X - V_{\text{mốc}} = E d_{X,\text{mốc}}$.",
                "solution_markdown": r"""- Cường độ điện trường giữa hai bản: $E = \dfrac{120}{0,06} = 2000\ \text{V/m}$.
- **(a) Chọn mốc tại bản âm ($V_{\text{âm}} = 0\ \text{V}$):**
  - $V_A = E \cdot d_A = 2000 \cdot 0,04 = 80\ \text{V}$.
  - $V_B = E \cdot d_B = 2000 \cdot 0,02 = 40\ \text{V}$.
  - Hiệu điện thế: $U_{AB} = V_A - V_B = 80 - 40 = 40\ \text{V}$.
- **(b) Chọn mốc tại điểm $B$ ($V_B' = 0\ \text{V}$):**
  - Vì $A$ ở gần bản dương hơn $B$ một đoạn $2\ \text{cm}$: $V_A' = 0 + 2000 \cdot 0,02 = 40\ \text{V}$.
  - Hiệu điện thế: $U_{AB}' = V_A' - V_B' = 40 - 0 = 40\ \text{V}$ (không đổi).
- **Đáp số:** (a) $V_A = 80\ \text{V}, V_B = 40\ \text{V}, U_{AB} = 40\ \text{V}$; (b) $V_A' = 40\ \text{V}, V_B' = 0\ \text{V}, U_{AB}' = 40\ \text{V}$.""",
                "lab_params": {
                    "focusTopic": "voltage",
                    "mode": "uniform",
                    "U": 120,
                    "dCm": 6,
                    "moveDistCm": 2,
                },
            },
            {
                "source_label": "Thông hiểu · Electron chuyển động giữa hai điểm có hiệu điện thế cho trước",
                "prompt_markdown": r"Một electron ($q_e = -1,6\cdot 10^{-19}\ \text{C}$, $m_e = 9,1\cdot 10^{-31}\ \text{kg}$) xuất phát từ trạng thái nghỉ tại điểm $M$ và đi tới điểm $N$ trong điện trường với hiệu điện thế $U_{MN} = -100\ \text{V}$. Tính công của lực điện (theo $\text{J}$ và $\text{eV}$) và vận tốc của electron khi tới $N$.",
                "hint_markdown": r"Dùng $A_{MN} = q_e U_{MN}$ và định lí động năng $\dfrac{1}{2} m_e v_N^2 = A_{MN}$.",
                "solution_markdown": r"""- Công của lực điện tác dụng lên electron:
$$A_{MN} = q_e U_{MN} = (-1,6\cdot 10^{-19}) \cdot (-100) = 1,6\cdot 10^{-17}\ \text{J} = 100\ \text{eV}$$
- Vì $A_{MN} > 0$, electron được tăng tốc. Theo định lí động năng:
$$\frac{1}{2} m_e v_N^2 = A_{MN} \Rightarrow v_N = \sqrt{\frac{2 \cdot 1,6\cdot 10^{-17}}{9,1\cdot 10^{-31}}} \approx 5,93\cdot 10^6\ \text{m/s}$$
- **Đáp số:** $A_{MN} = 1,6\cdot 10^{-17}\ \text{J} = 100\ \text{eV}$; $v_N \approx 5,93\cdot 10^6\ \text{m/s}$.""",
                "lab_params": {
                    "focusTopic": "voltage",
                    "mode": "uniform",
                    "U": 200,
                    "dCm": 8,
                    "moveDistCm": 4,
                },
            },
            {
                "source_label": "Vận dụng · Hiệu điện thế hãm trong ống phóng điện tử",
                "prompt_markdown": r"Một electron đang chuyển động với vận tốc $v_0 = 2\cdot 10^7\ \text{m/s}$ thì đi vào vùng điện trường cản để hãm lại cho đến khi dừng hẳn. Tính độ lớn hiệu điện thế hãm $|U_h|$ cần thiết giữa điểm vào và điểm dừng.",
                "hint_markdown": r"Dùng định lí động năng $0 - \dfrac{1}{2} m_e v_0^2 = q_e U_h$.",
                "solution_markdown": r"""- Áp dụng định lí động năng cho electron từ lúc vào đến lúc dừng lại ($v = 0$):
$$0 - \frac{1}{2} m_e v_0^2 = -|q_e| \cdot |U_h|$$
- Suy ra độ lớn hiệu điện thế hãm cần thiết:
$$|U_h| = \frac{m_e v_0^2}{2 |q_e|} = \frac{9,1\cdot 10^{-31} \cdot (2\cdot 10^7)^2}{2 \cdot 1,6\cdot 10^{-19}} = \frac{36,4\cdot 10^{-17}}{3,2\cdot 10^{-19}} = 1137,5\ \text{V}$$
- **Đáp số:** $1137,5\ \text{V}$.""",
            },
            {
                "source_label": "Vận dụng · Liên hệ giữa E và mặt đẳng thế trong tam giác đều",
                "prompt_markdown": r"Ba điểm $A, B, C$ tạo thành tam giác đều cạnh $a = 10\ \text{cm}$ nằm trong một điện trường đều sao cho cạnh $AB$ song song với đường sức điện. Biết điện thế tại $A$ là $V_A = 120\ \text{V}$ và tại $B$ là $V_B = 40\ \text{V}$. Xác định chiều, độ lớn cường độ điện trường $E$ và điện thế tại đỉnh $C$.",
                "hint_markdown": r"Do $V_A > V_B$ nên $\vec{E}$ hướng từ $A$ sang $B$. Hình chiếu $H$ của $C$ lên $AB$ là trung điểm $AB$ và $V_C = V_H$.",
                "solution_markdown": r"""- Vì $V_A = 120\ \text{V} > V_B = 40\ \text{V}$ và $AB$ song song với đường sức nên vectơ $\vec{E}$ **hướng từ $A$ sang $B$**.
- Độ lớn cường độ điện trường đều:
$$E = \frac{V_A - V_B}{AB} = \frac{120 - 40}{0,1} = 800\ \text{V/m}$$
- Gọi $H$ là hình chiếu của $C$ lên $AB$. Trong tam giác đều, $H$ là trung điểm $AB$ ($AH = 5\ \text{cm} = 0,05\ \text{m}$) và $CH \perp \vec{E}$, nên $C$ và $H$ cùng nằm trên một mặt đẳng thế ($V_C = V_H$).
- Ta có $V_A - V_C = V_A - V_H = E \cdot AH = 800 \cdot 0,05 = 40\ \text{V}$, suy ra:
$$V_C = 120 - 40 = 80\ \text{V}$$
- **Đáp số:** $E = 800\ \text{V/m}$ (hướng từ $A$ sang $B$); $V_C = 80\ \text{V}$.""",
            },
            {
                "source_label": "Vận dụng cao · Điện áp đánh lửa bugi ô tô",
                "prompt_markdown": r"Không khí khô bị đánh thủng (xuất hiện tia lửa điện) khi cường độ điện trường đạt ngưỡng $E_{\max} = 3\cdot 10^6\ \text{V/m}$. Khe hở giữa hai điện cực của một bugi đánh lửa ô tô là $d = 0,8\ \text{mm}$. Tính hiệu điện thế tối thiểu cần đặt vào bugi để tạo tia lửa điện và công của lực điện khi có một điện lượng $\Delta q = 5\ \mu\text{C}$ phóng qua khe hở ở hiệu điện thế đó.",
                "hint_markdown": r"Đổi $d = 0,8\cdot 10^{-3}\ \text{m}$, tính $U_{\min} = E_{\max} d$ và $A = \Delta q \cdot U_{\min}$.",
                "solution_markdown": r"""- Đổi đơn vị: $d = 0,8\ \text{mm} = 0,8\cdot 10^{-3}\ \text{m}$.
- Hiệu điện thế tối thiểu để đánh thủng không khí qua khe hở bugi:
$$U_{\min} = E_{\max} \cdot d = 3\cdot 10^6 \cdot 0,8\cdot 10^{-3} = 2400\ \text{V} = 2,4\ \text{kV}$$
- Công của lực điện khi điện lượng $\Delta q = 5\cdot 10^{-6}\ \text{C}$ phóng qua khe hở:
$$A = \Delta q \cdot U_{\min} = 5\cdot 10^{-6} \cdot 2400 = 0,012\ \text{J} = 12\ \text{mJ}$$
- **Đáp số:** $U_{\min} = 2400\ \text{V}$; $A = 12\ \text{mJ}$.""",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": r"Điện thế tại một điểm trong điện trường đặc trưng cho điện trường về phương diện nào?",
                "options": [r"Tác dụng lực lên điện tích.", r"Khả năng tạo ra thế năng điện tại điểm đó.", r"Tốc độ dịch chuyển của điện tích.", r"Mật độ điện tích trong môi trường."],
                "correct_index": 1,
                "explanation_markdown": r"Điện thế $V_M = W_M / q$ đặc trưng cho khả năng tạo ra thế năng của điện trường tại điểm xét.",
            },
            {
                "prompt_markdown": r"Biểu thức đúng tính công của lực điện khi điện tích $q$ di chuyển từ điểm $M$ đến điểm $N$ là:",
                "options": [r"$A_{MN} = q(V_N - V_M)$", r"$A_{MN} = q(V_M - V_N)$", r"$A_{MN} = (V_M - V_N)/q$", r"$A_{MN} = q(V_M + V_N)$"],
                "correct_index": 1,
                "explanation_markdown": r"Ta có $A_{MN} = q U_{MN} = q(V_M - V_N)$.",
            },
            {
                "prompt_markdown": r"Trong điện trường đều, các đường sức điện luôn hướng theo chiều nào của điện thế?",
                "options": [r"Từ nơi có điện thế thấp sang nơi có điện thế cao.", r"Từ nơi có điện thế cao sang nơi có điện thế thấp.", r"Dọc theo mặt đẳng thế.", r"Bất kì tùy thuộc dấu điện tích thử."],
                "correct_index": 1,
                "explanation_markdown": r"Theo $V_M - V_N = E d_{MN}$, đi cùng chiều đường sức ($d_{MN} > 0$) thì $V_M > V_N$, tức điện thế giảm dần.",
            },
            {
                "prompt_markdown": r"Hiệu điện thế giữa hai điểm $M$ và $N$ là $U_{MN} = 50\ \text{V}$. Nếu chọn mốc điện thế sao cho $V_N = 10\ \text{V}$ thì $V_M$ bằng bao nhiêu?",
                "options": [r"$40\ \text{V}$", r"$60\ \text{V}$", r"$-40\ \text{V}$", r"$50\ \text{V}$"],
                "correct_index": 1,
                "explanation_markdown": r"$U_{MN} = V_M - V_N = 50\ \text{V} \Rightarrow V_M = 50 + 10 = 60\ \text{V}$.",
            },
            {
                "prompt_markdown": r"Công của lực điện làm dịch chuyển điện tích $q = -4\ \mu\text{C}$ từ $M$ đến $N$ có hiệu điện thế $U_{MN} = 25\ \text{V}$ là:",
                "options": [r"$+10^{-4}\ \text{J}$", r"$-10^{-4}\ \text{J}$", r"$-10^{-3}\ \text{J}$", r"$+10^{-3}\ \text{J}$"],
                "correct_index": 1,
                "explanation_markdown": r"$A_{MN} = q U_{MN} = (-4\cdot 10^{-6}) \cdot 25 = -10^{-4}\ \text{J}$.",
            },
            {
                "prompt_markdown": r"Đơn vị $1\ \text{V}$ tương đương với tổ hợp đơn vị nào sau đây?",
                "options": [r"$1\ \text{J}\cdot\text{C}$", r"$1\ \text{J/C}$", r"$1\ \text{N/C}$", r"$1\ \text{C/J}$"],
                "correct_index": 1,
                "explanation_markdown": r"Từ $V = A/q$, ta có $1\ \text{V} = 1\ \text{J/C}$.",
            },
            {
                "prompt_markdown": r"Giá trị của $1\ \text{eV}$ tính theo đơn vị jun ($\text{J}$) là:",
                "options": [r"$1,6\cdot 10^{-19}\ \text{J}$", r"$9,1\cdot 10^{-31}\ \text{J}$", r"$1,6\cdot 10^{19}\ \text{J}$", r"$10^{-6}\ \text{J}$"],
                "correct_index": 0,
                "explanation_markdown": r"$1\ \text{eV} = e \cdot 1\ \text{V} = 1,6\cdot 10^{-19}\ \text{J}$.",
            },
            {
                "prompt_markdown": r"Khi thay đổi vị trí chọn mốc điện thế, đại lượng nào sau đây **không thay đổi**?",
                "options": [r"Điện thế tại một điểm $V_M$.", r"Thế năng điện của $q$ tại $M$.", r"Hiệu điện thế $U_{MN}$ giữa hai điểm.", r"Cả điện thế và thế năng tại $M$."],
                "correct_index": 2,
                "explanation_markdown": r"Đổi mốc điện thế làm mọi điện thế cộng thêm cùng một hằng số, nên hiệu $U_{MN} = V_M - V_N$ không đổi.",
            },
            {
                "prompt_markdown": r"Trong điện trường đều $E = 2000\ \text{V/m}$, hai điểm $M, N$ nằm trên cùng một đường sức điện và cách nhau $4\ \text{cm}$ (theo chiều đường sức từ $M$ đến $N$). Hiệu điện thế $U_{MN}$ bằng:",
                "options": [r"$80\ \text{V}$", r"$-80\ \text{V}$", r"$500\ \text{V}$", r"$8000\ \text{V}$"],
                "correct_index": 0,
                "explanation_markdown": r"$U_{MN} = E \cdot d_{MN} = 2000 \cdot 0,04 = 80\ \text{V}$.",
            },
            {
                "prompt_markdown": r"Một điện tích $q$ di chuyển từ điểm $A$ đến điểm $B$ nằm trên cùng một mặt đẳng thế. Công của lực điện $A_{AB}$ bằng:",
                "options": [r"$q V_A$", r"$2 q V_A$", r"$0$", r"$-q V_A$"],
                "correct_index": 2,
                "explanation_markdown": r"Trên mặt đẳng thế $V_A = V_B \Rightarrow U_{AB} = 0 \Rightarrow A_{AB} = q U_{AB} = 0$.",
            },
        ],
    },
    # =========================================================================
    # BÀI 21: TỤ ĐIỆN
    # =========================================================================
    {
        "id": "phys-11-kntt-bai-21",
        "subject_id": "physics",
        "grade": 11,
        "book_series": "ALL",
        "chapter": "Chương III: Điện trường",
        "title": "Tụ điện",
        "summary": "Cấu tạo tụ điện và sự đánh thủng điện môi, điện dung C = Q/U và đơn vị Fara (F), ghép tụ điện nối tiếp & song song, năng lượng điện trường của tụ điện và ứng dụng đèn flash – mạch lọc nguồn, kèm 7 bài tập tự luận và 10 câu trắc nghiệm.",
        "sim_type": "electric_field",
        "sim_config": {
            "mode": "capacitor",
            "c1": 4,
            "c2": 6,
            "capU": 120,
        },
        "sort_order": 21,
        "theory_markdown": r"""### I. Mục tiêu bài học (Chuẩn GDPT 2018)
- Trình bày được cấu tạo của tụ điện, quá trình tích điện – phóng điện và ý nghĩa của các thông số ghi trên vỏ tụ điện.
- Định nghĩa được điện dung của tụ điện ($C = Q/U$) và các ước số thông dụng của đơn vị fara ($\mu\text{F}, \text{nF}, \text{pF}$).
- Thiết lập và vận dụng được công thức tính điện dung tương đương của bộ tụ ghép nối tiếp, ghép song song và năng lượng điện trường của tụ điện.
- Nêu được vai trò thực tiễn của tụ điện trong đèn flash máy ảnh, mạch lọc nguồn điện tử và màn hình cảm ứng điện dung.

---

### 1. Cấu tạo tụ điện và điện dung
- **Tụ điện** là một hệ hai vật dẫn (hai bản tụ) đặt gần nhau và ngăn cách nhau bằng một lớp cách điện (điện môi như không khí, giấy, gốm, mica, màng hóa học...). Nhiệm vụ chính của tụ điện là **tích trữ năng lượng dưới dạng năng lượng điện trường** và phóng điện khi cần thiết.
- Khi nối hai bản tụ với nguồn điện một chiều có hiệu điện thế $U$, hai bản tích điện bằng nhau về độ lớn và trái dấu ($+Q$ và $-Q$). Độ lớn $Q$ gọi là **điện tích của tụ điện**.
- **Điện dung** $C$ là đại lượng đặc trưng cho khả năng tích điện của tụ điện ở một hiệu điện thế nhất định:

**Định nghĩa điện dung của tụ điện**
$$C = \frac{Q}{U}$$

- **Đơn vị điện dung** trong hệ SI là **fara** ($\text{F}$). Trong kĩ thuật điện tử thường dùng các ước số:
  - $1\ \mu\text{F} = 10^{-6}\ \text{F}$ (micrôfara)
  - $1\ \text{nF} = 10^{-9}\ \text{F}$ (nanôfara)
  - $1\ \text{pF} = 10^{-12}\ \text{F}$ (picôfara)
- **Điện áp giới hạn ($U_{\max}$):** Trên vỏ tụ luôn ghi hai thông số, ví dụ `100 μF – 50 V`. Nếu đặt hiệu điện thế vượt quá $U_{\max}$, lớp điện môi sẽ bị **đánh thủng** (trở thành dẫn điện), làm hỏng tụ.

> 💡 **Lưu ý giải toán:** Điện dung $C$ chỉ phụ thuộc vào cấu tạo hình học của tụ và chất điện môi giữa hai bản, **không phụ thuộc** vào $Q$ hay $U$ đặt vào tụ.

---

### 2. Ghép tụ điện thành bộ
Để thu được điện dung hoặc điện áp làm việc mong muốn, người ta ghép các tụ điện nối tiếp hoặc song song:

![Sơ đồ cấu tạo và mạch ghép tụ điện](/uploads/phys_diag/bai21_tu_dien.svg)

**Điện dung tương đương của bộ tụ ghép song song**
$$C_b = C_1 + C_2 + \dots + C_n$$

**Điện dung tương đương của bộ tụ ghép nối tiếp**
$$\frac{1}{C_b} = \frac{1}{C_1} + \frac{1}{C_2} + \dots + \frac{1}{C_n}$$

| Đặc điểm mạch | Ghép song song | Ghép nối tiếp |
| :--- | :--- | :--- |
| **Hiệu điện thế** | $U_b = U_1 = U_2 = \dots = U_n$ | $U_b = U_1 + U_2 + \dots + U_n$ |
| **Điện tích** | $Q_b = Q_1 + Q_2 + \dots + Q_n$ | $Q_b = Q_1 = Q_2 = \dots = Q_n$ |
| **Trường hợp 2 tụ** | $C_b = C_1 + C_2$ (lớn hơn từng tụ) | $C_b = \dfrac{C_1 C_2}{C_1 + C_2}$ (nhỏ hơn từng tụ) |

> 🔬 **Thực tế & Thực hành Lab Sagedawn:** Chuyển sang chế độ **Capacitor** trên Lab, thay đổi $C_1, C_2$ và $U$, rồi đảo giữa ghép nối tiếp và song song để so sánh trực tiếp $C_b$, điện tích $Q$ và năng lượng tích trữ $W$.

---

### 3. Năng lượng của tụ điện và ứng dụng thực tiễn
Khi tụ điện được tích điện, năng lượng điện trường tích trữ bên trong khoảng không gian giữa hai bản tụ được xác định bởi ba dạng công thức tương đương:

**Năng lượng điện trường của tụ điện**
$$W = \frac{1}{2} Q U = \frac{1}{2} C U^2 = \frac{Q^2}{2 C}$$

**Ứng dụng thực tiễn nổi bật:**
- **Đèn flash máy ảnh & máy khử rung tim:** Tụ điện tích điện từ pin trong vài giây rồi phóng toàn bộ năng lượng chỉ trong vài mili giây, tạo ra công suất tức thời hàng trăm đến hàng nghìn oát.
- **Mạch lọc nguồn & ổn định điện áp:** Trong bộ sạc điện thoại và bo mạch máy tính, tụ hóa có điện dung lớn giúp san phẳng các gợn sóng điện áp xoay chiều sau chỉnh lưu, cấp nguồn một chiều êm và ổn định cho vi mạch.
- **Màn hình cảm ứng điện dung:** Khi ngón tay chạm vào mặt kính, điện dung tại điểm chạm thay đổi cục bộ, giúp bộ điều khiển xác định chính xác tọa độ cảm ứng.

> ✅ **Ghi nhớ cốt lõi:** Ghép song song làm tăng điện dung ($C_b = \sum C_i$, cùng $U$); ghép nối tiếp làm tăng khả năng chịu điện áp nhưng giảm điện dung ($1/C_b = \sum 1/C_i$, cùng $Q$).
""",
        "exercises": [
            {
                "source_label": "Cơ bản · Đọc thông số ghi trên vỏ tụ điện",
                "prompt_markdown": r"Trên vỏ một tụ điện hóa có ghi `10 μF – 50 V`. Nêu ý nghĩa của hai con số này, tính điện tích cực đại mà tụ có thể tích được và tính điện tích của tụ khi mắc vào nguồn điện có hiệu điện thế $U = 20\ \text{V}$.",
                "hint_markdown": r"Dùng $Q_{\max} = C U_{\max}$ và $Q = C U$.",
                "solution_markdown": r"""- Ý nghĩa thông số:
  - `10 μF` là điện dung của tụ: $C = 10\ \mu\text{F} = 10^{-5}\ \text{F}$.
  - `50 V` là hiệu điện thế giới hạn tối đa được phép đặt vào hai bản tụ để điện môi không bị đánh thủng: $U_{\max} = 50\ \text{V}$.
- Điện tích cực đại mà tụ tích được:
$$Q_{\max} = C U_{\max} = 10^{-5} \cdot 50 = 5\cdot 10^{-4}\ \text{C} = 500\ \mu\text{C}$$
- Điện tích của tụ khi mắc vào hiệu điện thế $U = 20\ \text{V}$:
$$Q = C U = 10^{-5} \cdot 20 = 2\cdot 10^{-4}\ \text{C} = 200\ \mu\text{C}$$
- **Đáp số:** $Q_{\max} = 500\ \mu\text{C}$; $Q = 200\ \mu\text{C}$.""",
                "lab_params": {
                    "mode": "capacitor",
                    "c1": 10,
                    "c2": 10,
                    "capU": 50,
                },
            },
            {
                "source_label": "Cơ bản · Năng lượng điện trường trong tụ đèn flash",
                "prompt_markdown": r"Một tụ điện có điện dung $C = 20\ \mu\text{F}$ trong mạch đèn flash được tích điện đến hiệu điện thế $U = 200\ \text{V}$. Tính điện tích và năng lượng điện trường của tụ. Nếu tụ phóng hết năng lượng đó trong thời gian $\Delta t = 2\ \text{ms}$ thì công suất phóng điện trung bình bằng bao nhiêu?",
                "hint_markdown": r"Áp dụng $Q = C U$, $W = \dfrac{1}{2} C U^2$ và $P = W/\Delta t$.",
                "solution_markdown": r"""- Điện tích của tụ điện:
$$Q = C U = 20\cdot 10^{-6} \cdot 200 = 4\cdot 10^{-3}\ \text{C} = 4\ \text{mC}$$
- Năng lượng điện trường tích trữ trong tụ:
$$W = \frac{1}{2} C U^2 = \frac{1}{2} \cdot 20\cdot 10^{-6} \cdot 200^2 = 0,4\ \text{J}$$
- Công suất phóng điện trung bình trong $\Delta t = 2\cdot 10^{-3}\ \text{s}$:
$$P = \frac{W}{\Delta t} = \frac{0,4}{2\cdot 10^{-3}} = 200\ \text{W}$$
- **Đáp số:** $Q = 4\ \text{mC}$; $W = 0,4\ \text{J}$; $P = 200\ \text{W}$.""",
                "lab_params": {
                    "mode": "capacitor",
                    "c1": 20,
                    "c2": 20,
                    "capU": 200,
                },
            },
            {
                "source_label": "Thông hiểu · Ghép hai tụ điện song song",
                "prompt_markdown": r"Hai tụ điện có điện dung $C_1 = 4\ \mu\text{F}$ và $C_2 = 6\ \mu\text{F}$ được ghép song song rồi mắc vào nguồn điện có hiệu điện thế $U = 100\ \text{V}$. Tính điện dung tương đương của bộ tụ, điện tích mỗi tụ và tổng năng lượng của bộ tụ.",
                "hint_markdown": r"Ghép song song: $C_b = C_1 + C_2$, $U_1 = U_2 = U$, $Q_i = C_i U$.",
                "solution_markdown": r"""- Điện dung tương đương của bộ tụ ghép song song:
$$C_b = C_1 + C_2 = 4 + 6 = 10\ \mu\text{F}$$
- Vì ghép song song nên $U_1 = U_2 = U = 100\ \text{V}$. Điện tích mỗi tụ:
$$Q_1 = C_1 U = 4\cdot 10^{-6} \cdot 100 = 400\ \mu\text{C}$$
$$Q_2 = C_2 U = 6\cdot 10^{-6} \cdot 100 = 600\ \mu\text{C}$$
- Tổng năng lượng của bộ tụ:
$$W_b = \frac{1}{2} C_b U^2 = \frac{1}{2} \cdot 10\cdot 10^{-6} \cdot 100^2 = 0,05\ \text{J}$$
- **Đáp số:** $C_b = 10\ \mu\text{F}$; $Q_1 = 400\ \mu\text{C}$; $Q_2 = 600\ \mu\text{C}$; $W_b = 0,05\ \text{J}$.""",
                "lab_params": {
                    "mode": "capacitor",
                    "c1": 4,
                    "c2": 6,
                    "capU": 100,
                },
            },
            {
                "source_label": "Thông hiểu · Ghép hai tụ điện nối tiếp",
                "prompt_markdown": r"Hai tụ điện $C_1 = 6\ \mu\text{F}$ và $C_2 = 12\ \mu\text{F}$ được ghép nối tiếp vào nguồn điện có hiệu điện thế $U = 90\ \text{V}$. Tính điện dung tương đương của bộ tụ, điện tích và hiệu điện thế trên mỗi tụ.",
                "hint_markdown": r"Ghép nối tiếp: $C_b = \dfrac{C_1 C_2}{C_1 + C_2}$, $Q_1 = Q_2 = Q_b = C_b U$, $U_i = Q_i / C_i$.",
                "solution_markdown": r"""- Điện dung tương đương của bộ tụ ghép nối tiếp:
$$C_b = \frac{C_1 C_2}{C_1 + C_2} = \frac{6 \cdot 12}{6 + 12} = 4\ \mu\text{F}$$
- Điện tích của bộ tụ và của từng tụ:
$$Q_1 = Q_2 = Q_b = C_b U = 4\cdot 10^{-6} \cdot 90 = 360\ \mu\text{C}$$
- Hiệu điện thế trên từng tụ:
$$U_1 = \frac{Q_1}{C_1} = \frac{360}{6} = 60\ \text{V};\quad U_2 = \frac{Q_2}{C_2} = \frac{360}{12} = 30\ \text{V}$$
- **Đáp số:** $C_b = 4\ \mu\text{F}$; $Q_1 = Q_2 = 360\ \mu\text{C}$; $U_1 = 60\ \text{V}$; $U_2 = 30\ \text{V}$.""",
                "lab_params": {
                    "mode": "capacitor",
                    "c1": 6,
                    "c2": 12,
                    "capU": 90,
                },
            },
            {
                "source_label": "Vận dụng · Bộ ba tụ ghép hỗn hợp",
                "prompt_markdown": r"Cho bộ tụ điện gồm $C_1 = 3\ \mu\text{F}$ ghép song song với $C_2 = 6\ \mu\text{F}$, tất cả ghép nối tiếp với $C_3 = 18\ \mu\text{F}$. Đặt vào hai đầu bộ tụ hiệu điện thế $U = 120\ \text{V}$. Tính điện dung tương đương, hiệu điện thế và điện tích trên từng tụ.",
                "hint_markdown": r"Tính $C_{12} = C_1 + C_2$, sau đó tính $C_b$ của $C_{12}$ nối tiếp $C_3$, rồi suy ngược lại $Q_3, U_3, U_{12}, Q_1, Q_2$.",
                "solution_markdown": r"""- Điện dung nhánh song song: $C_{12} = C_1 + C_2 = 3 + 6 = 9\ \mu\text{F}$.
- Điện dung tương đương cả bộ:
$$C_b = \frac{C_{12} C_3}{C_{12} + C_3} = \frac{9 \cdot 18}{9 + 18} = 6\ \mu\text{F}$$
- Điện tích bộ tụ cũng là điện tích trên $C_3$ và nhánh $C_{12}$:
$$Q_b = Q_{12} = Q_3 = C_b U = 6 \cdot 120 = 720\ \mu\text{C}$$
- Hiệu điện thế trên $C_3$ và trên nhánh song song:
$$U_3 = \frac{Q_3}{C_3} = \frac{720}{18} = 40\ \text{V};\quad U_1 = U_2 = U_{12} = 120 - 40 = 80\ \text{V}$$
- Điện tích trên $C_1$ và $C_2$:
$$Q_1 = C_1 U_1 = 3 \cdot 80 = 240\ \mu\text{C};\quad Q_2 = C_2 U_2 = 6 \cdot 80 = 480\ \mu\text{C}$$
- **Đáp số:** $C_b = 6\ \mu\text{F}$; $U_3 = 40\ \text{V}, Q_3 = 720\ \mu\text{C}$; $U_1 = U_2 = 80\ \text{V}, Q_1 = 240\ \mu\text{C}, Q_2 = 480\ \mu\text{C}$.""",
            },
            {
                "source_label": "Vận dụng · Điện áp giới hạn của bộ tụ ghép nối tiếp",
                "prompt_markdown": r"Hai tụ điện có thông số lần lượt là $C_1$: `4 μF – 60 V` và $C_2$: `12 μF – 40 V`. Khi ghép nối tiếp hai tụ này thành một bộ, hiệu điện thế tối đa $U_{\max}$ có thể đặt vào hai đầu bộ tụ để không tụ nào bị đánh thủng là bao nhiêu?",
                "hint_markdown": r"Tính $Q_{1\max}$ và $Q_{2\max}$. Vì ghép nối tiếp nên $Q_{\text{bộ}} \le \min(Q_{1\max}, Q_{2\max})$, từ đó tính $U_{\max} = Q_{\max}/C_b$.",
                "solution_markdown": r"""- Điện tích tối đa mỗi tụ chịu được:
$$Q_{1\max} = C_1 U_{1\max} = 4 \cdot 60 = 240\ \mu\text{C}$$
$$Q_{2\max} = C_2 U_{2\max} = 12 \cdot 40 = 480\ \mu\text{C}$$
- Do hai tụ ghép nối tiếp nên $Q_1 = Q_2 = Q_b$. Để không tụ nào bị đánh thủng, điện tích tối đa của bộ tụ là:
$$Q_{b\max} = \min(240,\ 480) = 240\ \mu\text{C}$$
- Điện dung tương đương của bộ tụ: $C_b = \dfrac{4 \cdot 12}{4 + 12} = 3\ \mu\text{F}$.
- Hiệu điện thế tối đa được phép đặt vào bộ tụ:
$$U_{\max} = \frac{Q_{b\max}}{C_b} = \frac{240}{3} = 80\ \text{V}$$
- **Đáp số:** $80\ \text{V}$.""",
            },
            {
                "source_label": "Vận dụng cao · Nối hai tụ sau khi ngắt nguồn và năng lượng hao hụt",
                "prompt_markdown": r"Tụ điện $C_1 = 4\ \mu\text{F}$ được tích điện đến hiệu điện thế $U_1 = 100\ \text{V}$ rồi ngắt khỏi nguồn. Sau đó nối song song hai bản của $C_1$ với hai bản của tụ điện $C_2 = 6\ \mu\text{F}$ chưa tích điện. Tính hiệu điện thế chung của bộ tụ và phần năng lượng điện trường đã chuyển hóa thành nhiệt (và tia lửa điện) khi nối mạch.",
                "hint_markdown": r"Áp dụng bảo toàn điện tích $Q = C_1 U_1 = (C_1 + C_2) U'$ để tìm $U'$, rồi tính $\Delta W = W_1 - W_2$.",
                "solution_markdown": r"""- Điện tích ban đầu tích trữ trên $C_1$:
$$Q = C_1 U_1 = 4\cdot 10^{-6} \cdot 100 = 400\ \mu\text{C}$$
- Sau khi ngắt nguồn và nối song song với $C_2$, tổng điện tích trên hai bản nối với nhau được bảo toàn:
$$U' = \frac{Q}{C_1 + C_2} = \frac{400}{4 + 6} = 40\ \text{V}$$
- Năng lượng điện trường trước khi nối:
$$W_1 = \frac{1}{2} C_1 U_1^2 = \frac{1}{2} \cdot 4\cdot 10^{-6} \cdot 100^2 = 0,02\ \text{J} = 20\ \text{mJ}$$
- Năng lượng điện trường của hệ hai tụ sau khi nối:
$$W_2 = \frac{1}{2} (C_1 + C_2) U'^2 = \frac{1}{2} \cdot 10\cdot 10^{-6} \cdot 40^2 = 0,008\ \text{J} = 8\ \text{mJ}$$
- Phần năng lượng chuyển hóa thành nhiệt và bức xạ tia lửa điện:
$$\Delta W = W_1 - W_2 = 20 - 8 = 12\ \text{mJ}$$
- **Đáp số:** $U' = 40\ \text{V}$; $\Delta W = 12\ \text{mJ}$.""",
            },
        ],
        "quiz": [
            {
                "prompt_markdown": r"Chức năng cơ bản nhất của tụ điện trong mạch điện là gì?",
                "options": [r"Tạo ra dòng điện một chiều liên tục như pin.", r"Tích trữ và phóng năng lượng điện trường.", r"Biến đổi điện năng thành cơ năng.", r"Tăng hiệu điện thế xoay chiều."],
                "correct_index": 1,
                "explanation_markdown": r"Tụ điện dùng để tích điện (tích trữ năng lượng điện trường) và phóng điện khi cần.",
            },
            {
                "prompt_markdown": r"Đơn vị đo điện dung của tụ điện trong hệ SI là:",
                "options": [r"Vôn ($\text{V}$)", r"Coulomb ($\text{C}$)", r"Fara ($\text{F}$)", r"Ôm ($\Omega$)"],
                "correct_index": 2,
                "explanation_markdown": r"Đơn vị đo điện dung là fara, kí hiệu $\text{F}$.",
            },
            {
                "prompt_markdown": r"Nếu tăng hiệu điện thế đặt vào hai bản của một tụ điện cố định lên $2$ lần (chưa vượt quá $U_{\max}$) thì điện dung $C$ của tụ sẽ:",
                "options": [r"tăng $2$ lần.", r"giảm $2$ lần.", r"tăng $4$ lần.", r"không thay đổi."],
                "correct_index": 3,
                "explanation_markdown": r"Điện dung $C$ là hằng số đặc trưng cho cấu tạo tụ, không phụ thuộc $U$ (khi $U$ tăng $2$ lần thì $Q$ tăng $2$ lần nên $C = Q/U$ không đổi).",
            },
            {
                "prompt_markdown": r"Một tụ điện có điện dung $5\ \mu\text{F}$ được mắc vào nguồn $U = 40\ \text{V}$. Điện tích của tụ điện bằng:",
                "options": [r"$200\ \mu\text{C}$", r"$8\ \mu\text{C}$", r"$0,125\ \mu\text{C}$", r"$20\ \mu\text{C}$"],
                "correct_index": 0,
                "explanation_markdown": r"$Q = C U = 5\ \mu\text{F} \cdot 40\ \text{V} = 200\ \mu\text{C}$.",
            },
            {
                "prompt_markdown": r"Ghép song song hai tụ điện $C_1 = 8\ \mu\text{F}$ và $C_2 = 12\ \mu\text{F}$ thì điện dung tương đương của bộ tụ bằng:",
                "options": [r"$4,8\ \mu\text{F}$", r"$20\ \mu\text{F}$", r"$10\ \mu\text{F}$", r"$4\ \mu\text{F}$"],
                "correct_index": 1,
                "explanation_markdown": r"Ghép song song: $C_b = C_1 + C_2 = 8 + 12 = 20\ \mu\text{F}$.",
            },
            {
                "prompt_markdown": r"Ghép nối tiếp hai tụ điện giống nhau, mỗi tụ có điện dung $C = 10\ \mu\text{F}$. Điện dung tương đương của bộ tụ là:",
                "options": [r"$20\ \mu\text{F}$", r"$10\ \mu\text{F}$", r"$5\ \mu\text{F}$", r"$2,5\ \mu\text{F}$"],
                "correct_index": 2,
                "explanation_markdown": r"Hai tụ giống nhau ghép nối tiếp: $C_b = C/2 = 5\ \mu\text{F}$.",
            },
            {
                "prompt_markdown": r"Năng lượng điện trường tích trữ trong tụ điện $C = 10\ \mu\text{F}$ khi hiệu điện thế giữa hai bản là $U = 60\ \text{V}$ bằng:",
                "options": [r"$0,018\ \text{J}$", r"$0,036\ \text{J}$", r"$0,3\ \text{J}$", r"$0,6\ \text{J}$"],
                "correct_index": 0,
                "explanation_markdown": r"$W = \dfrac{1}{2} C U^2 = 0,5 \cdot 10\cdot 10^{-6} \cdot 60^2 = 0,018\ \text{J}$.",
            },
            {
                "prompt_markdown": r"Trong một bộ tụ điện ghép nối tiếp, đại lượng nào có giá trị **như nhau** trên tất cả các tụ?",
                "options": [r"Hiệu điện thế.", r"Điện tích.", r"Năng lượng điện trường.", r"Điện dung."],
                "correct_index": 1,
                "explanation_markdown": r"Ở mạch ghép nối tiếp, các tụ luôn có cùng điện tích: $Q_1 = Q_2 = \dots = Q_b$.",
            },
            {
                "prompt_markdown": r"Khi tăng hiệu điện thế trên một tụ điện lên $3$ lần thì năng lượng điện trường tích trữ trong tụ sẽ:",
                "options": [r"tăng $3$ lần.", r"tăng $6$ lần.", r"tăng $9$ lần.", r"giảm $3$ lần."],
                "correct_index": 2,
                "explanation_markdown": r"Vì $W = \dfrac{1}{2} C U^2$ tỉ lệ thuận với $U^2$ nên khi $U$ tăng $3$ lần thì $W$ tăng $9$ lần.",
            },
            {
                "prompt_markdown": r"Giá trị $470\ \text{pF}$ tương đương với bao nhiêu fara?",
                "options": [r"$4,7\cdot 10^{-10}\ \text{F}$", r"$4,7\cdot 10^{-7}\ \text{F}$", r"$4,7\cdot 10^{-4}\ \text{F}$", r"$4,7\cdot 10^{-12}\ \text{F}$"],
                "correct_index": 0,
                "explanation_markdown": r"$470\ \text{pF} = 470\cdot 10^{-12}\ \text{F} = 4,7\cdot 10^{-10}\ \text{F}$.",
            },
        ],
    },
]
