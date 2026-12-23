"""
Mở rộng ví dụ minh họa có hình ảnh, bài tập tự luận (gợi ý -> hướng dẫn giải)
và ngân hàng trắc nghiệm cho TOÀN BỘ 26 bài Vật lí 11 (Chuẩn GDPT 2018).
"""
from typing import Any, Dict, List

THEORY_VISUAL_APPEND_11: Dict[str, str] = {
    "phys-11-kntt-bai-05": r"""

---

### V. Hình ảnh & Ví dụ minh họa Chuyển hóa Năng lượng
![Đồ thị chuyển hóa động năng và thế năng theo li độ x](/uploads/phys_diag/bai5_conang.svg)

> **Ví dụ minh họa (Bài 5):** Một con lắc lò xo có độ cứng $k = 80\text{ N/m}$, vật nặng $m = 200\text{ g}$ dao động điều hòa với biên độ $A = 5\text{ cm}$. Tính cơ năng toàn phần và động năng của vật khi ở li độ $x = 3\text{ cm}$.
> - **Gợi ý:** Đổi $m = 0{,}2\text{ kg}$, $A = 0{,}05\text{ m}$, $x = 0{,}03\text{ m}$. Tính $W = \frac{1}{2}kA^2$ rồi suy ra $W_{\text{đ}} = W - W_t$.
> - **Lời giải chi tiết:** Cơ năng $W = \frac{1}{2}\cdot 80\cdot (0{,}05)^2 = 0{,}10\text{ J}$. Thế năng tại $x = 3\text{ cm}$ là $W_t = \frac{1}{2}\cdot 80\cdot (0{,}03)^2 = 0{,}036\text{ J}$. Vậy động năng $W_{\text{đ}} = 0{,}10 - 0{,}036 = 0{,}064\text{ J}$.
""",
    "phys-11-kntt-bai-06": r"""

---

### V. Hình ảnh & Ví dụ minh họa Dao động tắt dần & Cộng hưởng
![Đồ thị dao động tắt dần và đường cong cộng hưởng](/uploads/phys_diag/bai6_conghuong.svg)

> **Ví dụ minh họa (Bài 6):** Một con lắc đơn dài $l = 1\text{ m}$ ($g = \pi^2 \approx 10\text{ m/s}^2$) chịu ngoại lực tuần hoàn $F = F_0\cos(2\pi f t)$. Hỏi ở tần số $f$ nào của ngoại lực thì con lắc rung mạnh nhất?
> - **Gợi ý:** Cộng hưởng xảy ra khi $f = f_0 = \frac{1}{2\pi}\sqrt{\frac{g}{l}}$.
> - **Lời giải chi tiết:** Tần số riêng của con lắc là $f_0 = \frac{1}{2\pi}\sqrt{\frac{\pi^2}{1}} = 0{,}5\text{ Hz}$. Khi tần số ngoại lực $f = 0{,}5\text{ Hz}$ (tức chu kì $T = 2\text{ s}$), hiện tượng **cộng hưởng** xảy ra làm biên độ đạt cực đại.
""",
    "phys-11-kntt-bai-07": r"""

---

### V. Hình ảnh & Ví dụ minh họa Bài tập Tổng hợp Chương I
![Con lắc lò xo thẳng đứng, lực đàn hồi và trục tọa độ dao động](/uploads/phys_diag/bai5_conang.svg)

> **Ví dụ minh họa (Bài 7):** Một con lắc lò xo treo thẳng đứng ($k = 100\text{ N/m}$, $m = 400\text{ g}$, $g = 10\text{ m/s}^2$) được kéo xuống dưới vị trí cân bằng $6\text{ cm}$ rồi thả nhẹ. Tính độ biến dạng tại VTCB và lực đàn hồi cực đại tác dụng vào điểm treo.
> - **Gợi ý:** Tính $\Delta l_0 = \frac{mg}{k}$, biên độ $A = 6\text{ cm}$, rồi áp dụng $F_{\text{đh max}} = k(\Delta l_0 + A)$.
> - **Lời giải chi tiết:** $\Delta l_0 = \frac{0{,}4\cdot 10}{100} = 0{,}04\text{ m} = 4\text{ cm}$. Khi ở biên dưới ($x = +A$), lò xo dãn nhiều nhất $\Delta l_{\max} = 4 + 6 = 10\text{ cm} = 0{,}1\text{ m}$, nên $F_{\text{đh max}} = 100\cdot 0{,}1 = 10\text{ N}$.
""",
    "phys-11-kntt-bai-09": r"""

---

### V. Hình ảnh & Ví dụ minh họa Sóng ngang, Sóng dọc & Cường độ sóng
![Phân biệt sóng ngang, sóng dọc và cường độ sóng cầu](/uploads/phys_diag/bai9_songngang_doc.svg)

> **Ví dụ minh họa (Bài 9):** Một nguồn âm điểm phát sóng cầu đẳng hướng với công suất $P = 0{,}4\pi\text{ W}$. Tính cường độ sóng âm tại điểm $M$ cách nguồn $r = 10\text{ m}$.
> - **Gợi ý:** Sóng cầu lan truyền đều qua mặt cầu diện tích $S = 4\pi r^2$, áp dụng $I = \frac{P}{4\pi r^2}$.
> - **Lời giải chi tiết:** $I = \frac{0{,}4\pi}{4\pi \cdot 10^2} = 10^{-3}\text{ W/m}^2$. Nếu đi ra xa gấp đôi ($r' = 20\text{ m}$) thì cường độ sóng giảm $4$ lần còn $2{,}5\cdot 10^{-4}\text{ W/m}^2$.
""",
    "phys-11-kntt-bai-11": r"""

---

### V. Hình ảnh & Ví dụ minh họa Sóng điện từ
![Thang sóng điện từ và ba vectơ E, B, v vuông góc từng đôi](/uploads/phys_diag/bai11_thang_song_dt.svg)

> **Ví dụ minh họa (Bài 11):** Một đài phát thanh FM phát sóng điện từ có tần số $f = 100\text{ MHz}$ truyền trong không khí ($c = 3\cdot 10^8\text{ m/s}$). Tính bước sóng của sóng vô tuyến này.
> - **Gợi ý:** Đổi $f = 100\text{ MHz} = 10^8\text{ Hz}$, áp dụng $\lambda = \frac{c}{f}$.
> - **Lời giải chi tiết:** $\lambda = \frac{3\cdot 10^8}{10^8} = 3\text{ m}$. Đây là sóng cực ngắn thuộc dải VHF, có thể xuyên qua tầng điện li.
""",
    "phys-11-kntt-bai-13": r"""

---

### V. Hình ảnh & Ví dụ minh họa Sóng dừng
![So sánh sóng dừng hai đầu cố định và một đầu tự do](/uploads/phys_diag/bai13_songdung.svg)

> **Ví dụ minh họa (Bài 13):** Một dây đàn dài $l = 60\text{ cm}$ hai đầu cố định đang có sóng dừng với $3$ bụng sóng ở tần số $f = 300\text{ Hz}$. Tính bước sóng và tốc độ truyền sóng trên dây.
> - **Gợi ý:** Hai đầu cố định có $k = 3$ bụng sóng $\implies l = 3\frac{\lambda}{2}$.
> - **Lời giải chi tiết:** $\lambda = \frac{2l}{3} = \frac{2\cdot 0{,}6}{3} = 0{,}4\text{ m}$. Tốc độ truyền sóng trên dây là $v = \lambda f = 0{,}4\cdot 300 = 120\text{ m/s}$.
""",
    "phys-11-kntt-bai-14": r"""

---

### V. Sơ đồ Công thức & Ví dụ minh họa Tổng hợp Chương II
![Tổng hợp công thức sóng cơ, giao thoa, sóng điện từ và sóng dừng](/uploads/phys_diag/bai14_tonghop_song.svg)

> **Ví dụ minh họa (Bài 14):** Trên mặt nước có hai nguồn kết hợp cùng pha $S_1, S_2$ cách nhau $20\text{ cm}$, tần số $f = 20\text{ Hz}$, tốc độ truyền sóng $v = 80\text{ cm/s}$. Hỏi trên đoạn $S_1S_2$ có bao nhiêu cực đại giao thoa?
> - **Gợi ý:** Tính $\lambda = v/f$, sau đó giải bất đẳng thức $-\frac{S_1S_2}{\lambda} < k < \frac{S_1S_2}{\lambda}$.
> - **Lời giải chi tiết:** $\lambda = \frac{80}{20} = 4\text{ cm}$. Ta có $-\frac{20}{4} < k < \frac{20}{4} \iff -5 < k < 5$, nên $k \in \{-4, -3, \dots, 4\}$: có **$9$ cực đại** giao thoa.
""",
    "phys-11-kntt-bai-15": r"""

---

### V. Hình ảnh & Ví dụ minh họa Thực hành Đo tốc độ truyền âm
![Sơ đồ ống cộng hưởng cột khí đo tốc độ âm](/uploads/phys_diag/bai15_ong_conghuong.svg)

> **Ví dụ minh họa (Bài 15):** Dùng âm thoa tần số $f = 680\text{ Hz}$ đặt trên miệng ống cộng hưởng. Khi kéo pít-tông xuống, hai lần liên tiếp nghe âm to nhất ứng với chiều dài cột khí $l_1 = 12{,}5\text{ cm}$ và $l_2 = 37{,}5\text{ cm}$. Tính tốc độ âm trong không khí.
> - **Gợi ý:** Khoảng cách hai vị trí cộng hưởng liên tiếp đúng bằng nửa bước sóng: $l_2 - l_1 = \frac{\lambda}{2}$.
> - **Lời giải chi tiết:** $\lambda = 2(l_2 - l_1) = 2(0{,}375 - 0{,}125) = 0{,}5\text{ m}$. Tốc độ truyền âm $v = \lambda f = 0{,}5 \cdot 680 = 340\text{ m/s}$.
""",
    "phys-11-kntt-bai-20": r"""

---

### V. Hình ảnh & Ví dụ minh họa Điện thế & Hiệu điện thế
![Điện thế giảm dọc đường sức và hiệu điện thế U_MN](/uploads/phys_diag/bai20_dienthe.svg)

> **Ví dụ minh họa (Bài 20):** Trong điện trường đều $E = 2000\text{ V/m}$, hai điểm $M, N$ nằm trên cùng một đường sức điện cách nhau $d = 5\text{ cm}$ ($M$ ở phía trước theo chiều đường sức). Biết điện thế $V_N = 40\text{ V}$, tính $U_{MN}$ và $V_M$.
> - **Gợi ý:** $U_{MN} = E \cdot d = V_M - V_N$ (lưu ý dọc đường sức thì điện thế giảm nên $V_M > V_N$).
> - **Lời giải chi tiết:** $U_{MN} = 2000 \cdot 0{,}05 = 100\text{ V}$. Suy ra $V_M = V_N + U_{MN} = 40 + 100 = 140\text{ V}$.
""",
    "phys-11-kntt-bai-22": r"""

---

### V. Hình ảnh & Ví dụ minh họa Mô hình vi mô Dòng điện
![Mô hình vi mô ion Cu+ và electron tự do trôi trong dây kim loại](/uploads/phys_diag/bai22_dong_electron.svg)

> **Ví dụ minh họa (Bài 22):** Một viên pin sạc dự phòng ghi dung lượng $10\,000\text{ mAh}$ cung cấp dòng điện không đổi $I = 2\text{ A}$ cho một thiết bị. Tính tổng điện lượng chuyển qua mạch và thời gian sử dụng tối đa.
> - **Gợi ý:** Quy đổi $1\text{ mAh} = 3{,}6\text{ C}$ và $t = \frac{\Delta q}{I}$.
> - **Lời giải chi tiết:** Điện lượng $\Delta q = 10\,000 \cdot 3{,}6 = 36\,000\text{ C}$. Thời gian sử dụng $t = \frac{10\text{ Ah}}{2\text{ A}} = 5\text{ giờ}$.
""",
    "phys-11-kntt-bai-24": r"""

---

### V. Hình ảnh & Ví dụ minh họa Nguồn điện & Định luật Ôm toàn mạch
![Sơ đồ mạch kín và đồ thị độ giảm thế U_N = E - Ir](/uploads/phys_diag/bai24_nguondien_om.svg)

> **Ví dụ minh họa (Bài 24):** Một nguồn điện có suất điện động $\xi = 12\text{ V}$, điện trở trong $r = 1\;\Omega$ mắc với điện trở mạch ngoài $R_N = 5\;\Omega$. Tính cường độ dòng điện $I$ và hiệu điện thế mạch ngoài $U_N$.
> - **Gợi ý:** Áp dụng $I = \frac{\xi}{R_N + r}$ và $U_N = \xi - Ir = I R_N$.
> - **Lời giải chi tiết:** $I = \frac{12}{5 + 1} = 2\text{ A}$; $U_N = 12 - 2\cdot 1 = 10\text{ V}$ (độ sụt thế trong nguồn là $2\text{ V}$).
""",
    "phys-11-kntt-bai-25": r"""

---

### V. Hình ảnh & Ví dụ minh họa Công suất cực đại & Điện năng
![Đồ thị công suất mạch ngoài cực đại tại R_N = r](/uploads/phys_diag/bai25_congsuat.svg)

> **Ví dụ minh họa (Bài 25):** Một ấm siêu tốc ghi $220\text{ V} - 1800\text{ W}$ dùng đúng điện áp $220\text{ V}$ mỗi ngày $20\text{ phút}$. Tính điện năng tiêu thụ trong $30\text{ ngày}$ ra số $\text{kW.h}$ (số điện).
> - **Gợi ý:** Đổi $P = 1{,}8\text{ kW}$, tổng thời gian $t = 30 \cdot \frac{20}{60} = 10\text{ giờ}$.
> - **Lời giải chi tiết:** Điện năng $A = P\cdot t = 1{,}8 \cdot 10 = 18\text{ kW.h} = 64{,}8\cdot 10^6\text{ J}$.
""",
    "phys-11-kntt-bai-26": r"""

---

### V. Hình ảnh & Ví dụ minh họa Thực hành Đo suất điện động của Pin
![Sơ đồ thực hành và đồ thị đo Pin mới vs Pin cũ](/uploads/phys_diag/bai26_do_pin.svg)

> **Ví dụ minh họa (Bài 26):** Từ thí nghiệm đo pin thu được hai điểm trên đồ thị $(U - I)$ là $(I_1 = 0{,}2\text{ A}; U_1 = 2{,}8\text{ V})$ và $(I_2 = 0{,}6\text{ A}; U_2 = 2{,}4\text{ V})$. Tính suất điện động $\xi$ và điện trở trong $r$ của pin.
> - **Gợi ý:** Sử dụng $r = -\frac{U_2 - U_1}{I_2 - I_1}$ rồi thế vào $\xi = U_1 + I_1 r$.
> - **Lời giải chi tiết:** $r = \frac{2{,}8 - 2{,}4}{0{,}6 - 0{,}2} = 1{,}0\;\Omega$; $\xi = 2{,}8 + 0{,}2\cdot 1{,}0 = 3{,}0\text{ V}$.
""",
}


def _ex(label: str, prompt: str, hint: str, sol: str, lab: Dict[str, Any] | None = None) -> Dict[str, Any]:
    out: Dict[str, Any] = {
        "source_label": label,
        "prompt_markdown": prompt,
        "hint_markdown": hint,
        "solution_markdown": sol,
    }
    if lab:
        out["lab_params"] = lab
    return out


def _qz(prompt: str, options: List[str], ans: int, exp: str) -> Dict[str, Any]:
    return {
        "prompt_markdown": prompt,
        "options": options,
        "correct_index": ans,
        "explanation_markdown": exp,
    }


EXTRA_EXERCISES_11: Dict[str, List[Dict[str, Any]]] = {
    "phys-11-kntt-bai-01": [
        _ex(
            "Vận dụng · Viết phương trình dao động",
            r"Một chất điểm dao động điều hòa với tần số góc $\omega = 10\pi\text{ rad/s}$, quỹ đạo dài $12\text{ cm}$. Tại $t = 0$, vật qua VTCB theo chiều dương. Viết phương trình li độ $x(t)$.",
            r"Tính $A = L/2 = 6\text{ cm}$. Tại $t=0$, $x=0$ và $v>0 \implies \varphi = -\frac{\pi}{2}$.",
            r"Biên độ $A = \frac{12}{2} = 6\text{ cm}$. Tại $t = 0$: $\cos\varphi = 0$ và $\sin\varphi < 0 \implies \varphi = -\frac{\pi}{2}$. Phương trình: $x = 6\cos\left(10\pi t - \frac{\pi}{2}\right)\text{ (cm)}$.",
            {"apparatus": "horizontal", "viewFocus": "phase", "k": 40, "m": 0.4, "amplitude": 0.06, "phi0Deg": -90},
        ),
        _ex(
            "Vận dụng cao · Đường tròn lượng giác",
            r"Vật dao động điều hòa theo phương trình $x = 8\cos\left(2\pi t - \frac{\pi}{3}\right)\text{ (cm)}$. Tính quãng đường ngắn nhất vật đi được trong khoảng thời gian $\Delta t = 0{,}25\text{ s}$ và tìm vị trí vật lúc $t = 1{,}5\text{ s}$.",
            r"Chu kì $T = \frac{2\pi}{2\pi} = 1\text{ s} \implies \Delta t = \frac{T}{4}$ ứng với góc quét $\Delta\alpha = \frac{\pi}{2}$. Quãng đường ngắn nhất xảy ra đối xứng quanh hai biên!",
            r"Góc quét $\Delta\alpha = \omega\Delta t = \frac{\pi}{2}$. Quãng đường nhỏ nhất trong $T/4$ khi vật đi đối xứng qua biên: $S_{\min} = 2A\left(1 - \cos\frac{\pi}{4}\right) = 16\left(1 - \frac{\sqrt{2}}{2}\right) \approx 4{,}69\text{ cm}$. Tại $t=1{,}5\text{ s}$: $x = 8\cos\left(3\pi - \frac{\pi}{3}\right) = -4\text{ cm}$.",
        ),
        _ex(
            "Thực tế · Chuyển động Pít-tông",
            r"Một pít-tông dao động điều hòa trong xi-lanh giữa hai điểm chết cách nhau $9\text{ cm}$ với tần số quay trục khuỷu $3000\text{ vòng/phút}$. Tính biên độ $A$ và chu kì $T$ của pít-tông.",
            r"Biên độ $A = L/2$. Đổi tốc độ quay $3000\text{ vòng/phút} = 50\text{ vòng/s} \implies f = 50\text{ Hz}$.",
            r"Biên độ $A = \frac{9}{2} = 4{,}5\text{ cm}$. Tần số $f = \frac{3000}{60} = 50\text{ Hz} \implies T = \frac{1}{50} = 0{,}02\text{ s}$.",
        ),
    ],
    "phys-11-kntt-bai-02": [
        _ex(
            "Thông hiểu · Tìm T, f, ω từ số dao động",
            r"Một con lắc thực hiện được $120$ dao động toàn phần trong thời gian $1\text{ phút}$. Tính chu kì $T$, tần số $f$ và tần số góc $\omega$.",
            r"Đổi $1\text{ phút} = 60\text{ s}$, sau đó áp dụng $T = \frac{\Delta t}{N}$ và $f = \frac{1}{T}$.",
            r"Chu kì $T = \frac{60}{120} = 0{,}5\text{ s}$; Tần số $f = \frac{1}{0{,}5} = 2\text{ Hz}$; Tần số góc $\omega = 2\pi f = 4\pi\text{ rad/s}$.",
        ),
        _ex(
            "Vận dụng · Độ lệch pha hai dao động",
            r"Hai dao động điều hòa cùng tần số $f = 2\text{ Hz}$ có đồ thị lệch nhau một khoảng thời gian $\Delta t = 0{,}125\text{ s}$. Hỏi hai dao động lệch pha nhau bao nhiêu radian?",
            r"Tính $T = 1/f = 0{,}5\text{ s}$, rồi áp dụng $\Delta\varphi = 2\pi \frac{\Delta t}{T}$.",
            r"Chu kì $T = 0{,}5\text{ s}$. Độ lệch pha $\Delta\varphi = 2\pi\frac{0{,}125}{0{,}5} = \frac{\pi}{2}\text{ rad}$ (hai dao động vuông pha).",
        ),
        _ex(
            "Thực tế · Đọc nhịp tim ECG",
            r"Trên băng giấy điện tâm đồ chạy tốc độ $25\text{ mm/s}$, khoảng cách giữa hai đỉnh sóng nhọn $R$ liên tiếp đo được là $20\text{ mm}$. Tính chu kì tim và nhịp tim (nhịp/phút).",
            r"Tính $T = \frac{\text{quãng đường}}{\text{tốc độ}} = \frac{20}{25}\text{ s}$, rồi tính nhịp tim $= \frac{60}{T}$.",
            r"Chu kì tim $T = \frac{20}{25} = 0{,}8\text{ s}$. Nhịp tim $\text{BPM} = \frac{60}{0{,}8} = 75\text{ nhịp/phút}$ (nhịp bình thường khỏe mạnh).",
        ),
    ],
    "phys-11-kntt-bai-03": [
        _ex(
            "Thông hiểu · Hệ thức độc lập thời gian",
            r"Một vật dao động điều hòa với $\omega = 5\text{ rad/s}$. Khi vật ở li độ $x = 3\text{ cm}$ thì có tốc độ $|v| = 20\text{ cm/s}$. Tính biên độ $A$ và gia tốc cực đại $a_{\max}$.",
            r"Áp dụng hệ thức độc lập $A^2 = x^2 + \frac{v^2}{\omega^2}$ và $a_{\max} = \omega^2 A$.",
            r"$A = \sqrt{3^2 + \left(\frac{20}{5}\right)^2} = \sqrt{9 + 16} = 5\text{ cm}$. Gia tốc cực đại $a_{\max} = 5^2 \cdot 5 = 125\text{ cm/s}^2 = 1{,}25\text{ m/s}^2$.",
        ),
        _ex(
            "Vận dụng · Tìm chiều chuyển động & gia tốc",
            r"Vật dao động với phương trình $x = 10\cos\left(4\pi t + \frac{\pi}{6}\right)\text{ (cm)}$. Xác định vận tốc, gia tốc tại $t = 0$ và cho biết lúc đó vật đang chuyển động nhanh dần hay chậm dần.",
            r"Tính $x(0)$, $v(0) = -\omega A\sin\varphi$, $a(0) = -\omega^2 x(0)$. So sánh dấu của $v(0)$ và $a(0)$.",
            r"Tại $t = 0$: $x = 5\sqrt{3}\text{ cm} > 0$, $v = -40\pi\sin\frac{\pi}{6} = -20\pi\text{ cm/s} < 0$, $a = -(4\pi)^2\cdot 5\sqrt{3} < 0$. Vì $v$ và $a$ cùng dấu âm (cùng hướng về VTCB) nên vật đang chuyển động **nhanh dần**.",
        ),
        _ex(
            "Vận dụng cao · Liên hệ v và a vuông pha",
            r"Một chất điểm dao động điều hòa có tốc độ cực đại $v_{\max} = 40\text{ cm/s}$ và gia tốc cực đại $a_{\max} = 4\text{ m/s}^2$. Tìm biên độ $A$ và tần số góc $\omega$.",
            r"Chia $a_{\max}$ cho $v_{\max}$: $\frac{a_{\max}}{v_{\max}} = \frac{\omega^2 A}{\omega A} = \omega$. Chú ý đổi cùng đơn vị $\text{cm}$ hoặc $\text{m}$.",
            r"Đổi $a_{\max} = 400\text{ cm/s}^2$. Ta có $\omega = \frac{400}{40} = 10\text{ rad/s}$. Biên độ $A = \frac{v_{\max}}{\omega} = \frac{40}{10} = 4\text{ cm}$.",
        ),
    ],
    "phys-11-kntt-bai-04": [
        _ex(
            "Thông hiểu · Tốc độ trung bình",
            r"Một vật dao động điều hòa có biên độ $A = 6\text{ cm}$, chu kì $T = 1{,}2\text{ s}$. Tính tốc độ trung bình của vật trong một chu kì toàn phần.",
            r"Trong $1$ chu kì $T$, tổng quãng đường là $S = 4A$. Áp dụng $v_{\text{tb}} = \frac{S}{T}$.",
            r"$v_{\text{tb}} = \frac{4\cdot 6}{1{,}2} = 20\text{ cm/s}$.",
        ),
        _ex(
            "Vận dụng · Tìm thời gian ngắn nhất đi giữa hai li độ",
            r"Vật dao động điều hòa với chu kì $T = 2\text{ s}$, biên độ $A = 8\text{ cm}$. Tính thời gian ngắn nhất để vật đi từ vị trí $x_1 = -4\text{ cm}$ đến $x_2 = +4\sqrt{3}\text{ cm}$.",
            r"Dùng trục thời gian / đường tròn: từ $-A/2$ về $O$ mất $T/12$, từ $O$ đến $A\sqrt{3}/2$ mất $T/6$.",
            r"Tổng thời gian $\Delta t = \frac{T}{12} + \frac{T}{6} = \frac{T}{4} = \frac{2}{4} = 0{,}5\text{ s}$.",
        ),
        _ex(
            "Vận dụng cao · Hai trạng thái vuông pha",
            r"Một chất điểm dao động điều hòa. Tại thời điểm $t_1$ có $x_1 = 3\text{ cm}, v_1 = 80\text{ cm/s}$; tại thời điểm $t_2$ có $x_2 = 4\text{ cm}, v_2 = 60\text{ cm/s}$. Tính $\omega$ và $A$.",
            r"Áp dụng $v_1^2 + \omega^2 x_1^2 = v_2^2 + \omega^2 x_2^2$.",
            r"$\omega^2 = \frac{80^2 - 60^2}{4^2 - 3^2} = \frac{2800}{7} = 400 \implies \omega = 20\text{ rad/s}$. Suy ra $A = \sqrt{3^2 + (80/20)^2} = 5\text{ cm}$.",
        ),
    ],
    "phys-11-kntt-bai-05": [
        _ex(
            "Thông hiểu · Tỉ số Động năng – Thế năng",
            r"Con lắc lò xo có cơ năng $W = 0{,}2\text{ J}$, biên độ $A = 10\text{ cm}$. Tính động năng và thế năng khi vật ở li độ $x = -5\text{ cm}$.",
            r"Dùng $W_t = W\left(\frac{x}{A}\right)^2$ và $W_{\text{đ}} = W - W_t$.",
            r"$W_t = 0{,}2\cdot\left(\frac{-5}{10}\right)^2 = 0{,}05\text{ J}$. Suy ra $W_{\text{đ}} = 0{,}2 - 0{,}05 = 0{,}15\text{ J}$ ($W_{\text{đ}} = 3W_t$).",
        ),
        _ex(
            "Vận dụng · Con lắc đơn",
            r"Một con lắc đơn dài $l = 1{,}6\text{ m}$ dao động nhỏ tại nơi có $g = 10\text{ m/s}^2$, khối lượng quả cầu $m = 200\text{ g}$, biên độ góc $\alpha_0 = 0{,}1\text{ rad}$. Tính chu kì $T$ và cơ năng $W$.",
            r"$T = 2\pi\sqrt{\frac{l}{g}}$ và với góc nhỏ $W \approx \frac{1}{2}mgl\alpha_0^2$.",
            r"$T = 2\pi\sqrt{\frac{1{,}6}{10}} = 0{,}8\pi \approx 2{,}51\text{ s}$. Cơ năng $W = \frac{1}{2}\cdot 0{,}2\cdot 10\cdot 1{,}6\cdot (0{,}1)^2 = 0{,}016\text{ J} = 16\text{ mJ}$.",
            {"apparatus": "pendulum", "viewFocus": "energy", "pendulumLen": 1.6, "pendulumAngleDeg": 6, "gravityG": 10},
        ),
        _ex(
            "Vận dụng cao · Thay đổi khối lượng giữ nguyên k",
            r"Gắn vật $m_1$ vào lò xo có độ cứng $k$ thì chu kì dao động là $T_1 = 0{,}6\text{ s}$. Thay bằng vật $m_2$ thì chu kì là $T_2 = 0{,}8\text{ s}$. Nếu gắn đồng thời cả $m_1$ và $m_2$ thì chu kì là bao nhiêu?",
            r"Vì $T^2 \propto m$, khi ghép $m = m_1 + m_2$ thì $T^2 = T_1^2 + T_2^2$.",
            r"$T = \sqrt{T_1^2 + T_2^2} = \sqrt{0{,}6^2 + 0{,}8^2} = 1{,}0\text{ s}$.",
        ),
    ],
    "phys-11-kntt-bai-06": [
        _ex(
            "Thông hiểu · Dao động tắt dần",
            r"Một con lắc lò xo có $k = 100\text{ N/m}$, vật $m = 0{,}1\text{ kg}$ dao động trên mặt phẳng ngang với biên độ ban đầu $A = 10\text{ cm}$. Độ giảm cơ năng sau khi vật dừng hẳn là bao nhiêu?",
            r"Khi dừng hẳn, toàn bộ cơ năng ban đầu $W = \frac{1}{2}kA^2$ đã chuyển thành nhiệt do ma sát.",
            r"$\Delta W = \frac{1}{2}\cdot 100\cdot (0{,}1)^2 = 0{,}5\text{ J}$.",
        ),
        _ex(
            "Vận dụng · Cộng hưởng hành khách trên xe buýt",
            r"Một khung xe có tần số dao động riêng $f_0 = 2\text{ Hz}$ chạy qua đoạn đường gồ ghề có các gờ giảm tốc cách đều nhau $d = 6\text{ m}$. Xe bị xóc mạnh nhất ở vận tốc bao nhiêu $\text{km/h}$?",
            r"Xóc mạnh nhất khi cộng hưởng: chu kì qua hai gờ liên tiếp $t = \frac{d}{v}$ bằng đúng chu kì riêng $T_0 = \frac{1}{f_0}$.",
            r"$T_0 = \frac{1}{2} = 0{,}5\text{ s}$. Vận tốc gây cộng hưởng $v = \frac{d}{T_0} = \frac{6}{0{,}5} = 12\text{ m/s} = 43{,}2\text{ km/h}$.",
        ),
        _ex(
            "Vận dụng · So sánh biên độ cưỡng bức",
            r"Một con lắc lò xo có $k = 40\text{ N/m}, m = 0{,}4\text{ kg}$. Lần lượt tác dụng hai ngoại lực tuần hoàn cùng biên độ $F_0$ có tần số $f_1 = 1{,}2\text{ Hz}$ và $f_2 = 1{,}55\text{ Hz}$. Trường hợp nào con lắc dao động biên độ lớn hơn?",
            r"Tính $f_0 = \frac{1}{2\pi}\sqrt{\frac{k}{m}}$ rồi so sánh xem $f_1$ hay $f_2$ gần $f_0$ hơn.",
            r"$f_0 = \frac{1}{2\pi}\sqrt{\frac{40}{0{,}4}} = \frac{10}{2\pi} \approx 1{,}59\text{ Hz}$. Vì $|f_2 - f_0| = 0{,}04\text{ Hz} < |f_1 - f_0| = 0{,}39\text{ Hz}$, ngoại lực tần số $f_2 = 1{,}55\text{ Hz}$ tạo biên độ lớn hơn nhiều.",
            {"apparatus": "resonance", "viewFocus": "model2d", "k": 40, "m": 0.4, "driveFreq": 1.55},
        ),
    ],
    "phys-11-kntt-bai-07": [
        _ex(
            "Thông hiểu · Tìm x khi Wđ = n·Wt",
            r"Một vật dao động điều hòa với biên độ $A = 8\text{ cm}$. Ở những li độ nào thì động năng bằng $3$ lần thế năng ($W_{\text{đ}} = 3W_t$)?",
            r"Từ $W = W_{\text{đ}} + W_t = 4W_t \implies \left(\frac{x}{A}\right)^2 = \frac{1}{4}$.",
            r"Ta có $\frac{x^2}{A^2} = \frac{1}{4} \implies |x| = \frac{A}{2} = 4\text{ cm}$, tức $x = \pm 4\text{ cm}$.",
        ),
        _ex(
            "Vận dụng · Con lắc lò xo treo thẳng đứng",
            r"Một lò xo nhẹ độ cứng $k = 50\text{ N/m}$ treo thẳng đứng vật nặng $m = 500\text{ g}$ ($g = 10\text{ m/s}^2$). Kéo vật xuống dưới VTCB $4\text{ cm}$ rồi thả nhẹ. Tính lực đàn hồi cực đại và cực tiểu của lò xo.",
            r"Tính độ giãn tại VTCB $\Delta l_0 = \frac{mg}{k}$. So sánh $\Delta l_0$ với $A = 4\text{ cm}$.",
            r"$\Delta l_0 = \frac{0{,}5\cdot 10}{50} = 0{,}10\text{ m} = 10\text{ cm} > A$. Do đó lực đàn hồi cực đại $F_{\max} = k(\Delta l_0 + A) = 50(0{,}10 + 0{,}04) = 7\text{ N}$; lực đàn hồi cực tiểu $F_{\min} = k(\Delta l_0 - A) = 50(0{,}10 - 0{,}04) = 3\text{ N}$.",
            {"apparatus": "vertical", "viewFocus": "energy", "k": 50, "m": 0.5, "amplitude": 0.04},
        ),
        _ex(
            "Vận dụng cao · Tính độ cứng k từ đồ thị năng lượng",
            r"Từ đồ thị thế năng $W_t(x)$ của một con lắc lò xo thấy ở biên $x = 6\text{ cm}$, thế năng đạt $W_t = 0{,}072\text{ J}$. Biết khối lượng $m = 0{,}1\text{ kg}$, tính $k$ và tốc độ cực đại $v_{\max}$.",
            r"Tại biên $W_t = W = \frac{1}{2}kA^2$, còn tại VTCB $\frac{1}{2}mv_{\max}^2 = W$.",
            r"$k = \frac{2W}{A^2} = \frac{2\cdot 0{,}072}{0{,}06^2} = 40\text{ N/m}$. Vận tốc cực đại $v_{\max} = \sqrt{\frac{2W}{m}} = \sqrt{\frac{0{,}144}{0{,}1}} = 1{,}2\text{ m/s}$.",
        ),
    ],
    "phys-11-kntt-bai-08": [
        _ex(
            "Thông hiểu · Tính bước sóng mặt nước",
            r"Một người quan sát chiếc phao trên mặt biển thấy phao nhô lên cao $10$ lần trong $18\text{ s}$, khoảng cách giữa hai ngọn sóng liên tiếp là $3\text{ m}$. Tính chu kì, bước sóng và tốc độ truyền sóng.",
            r"$10$ lần nhô lên liên tiếp ứng với $9$ chu kì ($9T = 18\text{ s}$).",
            r"Chu kì $T = \frac{18}{9} = 2\text{ s}$. Bước sóng $\lambda = 3\text{ m}$. Tốc độ truyền sóng $v = \frac{\lambda}{T} = \frac{3}{2} = 1{,}5\text{ m/s}$.",
        ),
        _ex(
            "Vận dụng · Độ lệch pha hai điểm",
            r"Sóng cơ tần số $f = 20\text{ Hz}$ truyền với tốc độ $v = 1{,}6\text{ m/s}$. Tính độ lệch pha giữa hai điểm $M, N$ trên phương truyền sóng cách nhau $d = 2\text{ cm}$.",
            r"Tính $\lambda = v/f$, sau đó áp dụng $\Delta\varphi = \frac{2\pi d}{\lambda}$.",
            r"$\lambda = \frac{1{,}6}{20} = 0{,}08\text{ m} = 8\text{ cm}$. Độ lệch pha $\Delta\varphi = \frac{2\pi\cdot 2}{8} = \frac{\pi}{2}\text{ rad}$.",
        ),
        _ex(
            "Vận dụng cao · Khoảng cách hai điểm ngược pha",
            r"Nguồn $O$ phát sóng với bước sóng $\lambda = 12\text{ cm}$. Tìm khoảng cách ngắn nhất giữa hai điểm trên cùng phương truyền sóng dao động ngược pha nhau và giữa hai điểm lệch pha $\frac{\pi}{3}$.",
            r"Ngược pha gần nhất cách $\frac{\lambda}{2}$; lệch pha $\Delta\varphi$ cách $d = \frac{\Delta\varphi}{2\pi}\lambda$.",
            r"Ngược pha gần nhất: $d_1 = \frac{12}{2} = 6\text{ cm}$. Lệch pha $\frac{\pi}{3}$: $d_2 = \frac{1}{6}\cdot 12 = 2\text{ cm}$.",
        ),
    ],
    "phys-11-kntt-bai-09": [
        _ex(
            "Thông hiểu · Công suất nguồn âm & Cường độ sóng",
            r"Một loa phóng thanh phát âm đẳng hướng có cường độ âm tại điểm cách loa $5\text{ m}$ là $I = 2\cdot 10^{-3}\text{ W/m}^2$. Tính công suất phát âm của loa.",
            r"Từ $I = \frac{P}{4\pi r^2} \implies P = I \cdot 4\pi r^2$.",
            r"$P = 2\cdot 10^{-3} \cdot 4\pi \cdot 5^2 = 0{,}2\pi \approx 0{,}628\text{ W}$.",
        ),
        _ex(
            "Vận dụng · So sánh thời gian truyền âm trong hai môi trường",
            r"Một người gõ búa vào một đầu đường ray bằng thép dài $1020\text{ m}$. Người ở đầu kia nghe thấy hai tiếng gõ cách nhau một khoảng thời gian $\Delta t$. Biết $v_{\text{thép}} = 5100\text{ m/s}$ và $v_{\text{không khí}} = 340\text{ m/s}$. Tính $\Delta t$.",
            r"Âm truyền qua thép đến trước với $t_1 = l/v_{\text{thép}}$, âm qua không khí đến sau $t_2 = l/v_{\text{kk}}$.",
            r"$t_1 = \frac{1020}{5100} = 0{,}2\text{ s}$; $t_2 = \frac{1020}{340} = 3{,}0\text{ s}$. Khoảng thời gian giữa hai tiếng là $\Delta t = 3{,}0 - 0{,}2 = 2{,}8\text{ s}$.",
        ),
        _ex(
            "Thực tế · Siêu âm & Độ sâu đáy biển",
            r"Tàu khảo sát phát xung siêu âm xuống đáy biển và thu được âm phản xạ sau $1{,}6\text{ s}$. Biết tốc độ truyền âm trong nước biển là $1500\text{ m/s}$. Tính độ sâu của đáy biển.",
            r"Sóng siêu âm đi xuống đáy rồi dội ngược lại nên tổng quãng đường là $2h = v\cdot t$.",
            r"Độ sâu đáy biển $h = \frac{v\cdot t}{2} = \frac{1500 \cdot 1{,}6}{2} = 1200\text{ m}$.",
        ),
    ],
    "phys-11-kntt-bai-10": [
        _ex(
            "Thông hiểu · Đọc dao động kí",
            r"Quan sát màn hình dao động kí thấy $4$ chu kì sóng âm liên tiếp chiếm đúng $8$ ô ngang. Núm chỉnh thời gian đặt ở mức $\text{TIME/DIV} = 0{,}5\text{ ms/ô}$. Tính chu kì $T$ và tần số $f$ của âm.",
            r"Mỗi chu kì chiếm $8/4 = 2$ ô. Nhân số ô với `TIME/DIV` và đổi $\text{ms} \to \text{s}$.",
            r"$T = 2 \cdot 0{,}5\text{ ms} = 1{,}0\text{ ms} = 10^{-3}\text{ s}$. Tần số $f = \frac{1}{10^{-3}} = 1000\text{ Hz}$.",
        ),
        _ex(
            "Vận dụng · Tính sai số đo tần số",
            r"Ba lần đo chu kì của một âm thoa thu được $T_1 = 2{,}26\text{ ms}$, $T_2 = 2{,}28\text{ ms}$, $T_3 = 2{,}27\text{ ms}$ (bỏ qua sai số dụng cụ). Tính $\overline{T}$, $\Delta T$ và viết kết quả $f = \overline{f} \pm \Delta f$.",
            r"$\overline{T} = \frac{T_1+T_2+T_3}{3}$, $\Delta T = \frac{\sum|\overline{T}-T_i|}{3}$, rồi $\Delta f = \overline{f}\frac{\Delta T}{\overline{T}}$.",
            r"$\overline{T} = 2{,}27\text{ ms}$; $\Delta T \approx 0{,}0067\text{ ms}$. Tần số trung bình $\overline{f} = \frac{1}{2{,}27\cdot 10^{-3}} \approx 440{,}5\text{ Hz}$, $\Delta f = 440{,}5\cdot \frac{0{,}0067}{2{,}27} \approx 1{,}3\text{ Hz} \implies f = 440{,}5 \pm 1{,}3\text{ Hz}$.",
        ),
        _ex(
            "Thông hiểu · Điều chỉnh thang TIME/DIV",
            r"Khi đo âm thanh có tần số lớn hơn (âm cao hơn) trên dao động kí, đường sin mau hơn quá sát nhau. Để quan sát rõ $2$–$3$ chu kì, ta cần tăng hay giảm giá trị `TIME/DIV`?",
            r"Muốn dãn rộng đường sin trên cùng số ô ngang thì mỗi ô phải ứng với khoảng thời gian nhỏ hơn.",
            r"Cần **giảm** giá trị `TIME/DIV` (ví dụ từ $2\text{ ms/ô}$ xuống $0{,}5\text{ ms/ô}$) để dãn ngang dạng sóng giúp đếm chu kì chính xác hơn.",
        ),
    ],
    "phys-11-kntt-bai-11": [
        _ex(
            "Thông hiểu · Tính bước sóng trong chân không",
            r"Sóng mạng di động 4G/5G hoạt động tại băng tần $f = 2{,}4\text{ GHz}$ ($1\text{ GHz} = 10^9\text{ Hz}$). Tính bước sóng của tín hiệu này trong không khí ($c = 3\cdot 10^8\text{ m/s}$).",
            r"$\lambda = \frac{c}{f} = \frac{3\cdot 10^8}{2{,}4\cdot 10^9}$.",
            r"$\lambda = 0{,}125\text{ m} = 12{,}5\text{ cm}$ (thuộc dải vi sóng cực ngắn).",
        ),
        _ex(
            "Vận dụng · Ánh sáng truyền từ không khí vào thủy tinh",
            r"Một chùm tia sáng đỏ có bước sóng trong chân không $\lambda_0 = 660\text{ nm}$ truyền vào khối thủy tinh có chiết suất $n = 1{,}5$ (vận tốc giảm $n$ lần: $v = c/n$). Tính tần số $f$ và bước sóng $\lambda$ trong thủy tinh.",
            r"Khi truyền giữa hai môi trường, **tần số $f$ không đổi**, còn $\lambda = \frac{\lambda_0}{n}$.",
            r"Tần số $f = \frac{3\cdot 10^8}{660\cdot 10^{-9}} \approx 4{,}55\cdot 10^{14}\text{ Hz}$. Bước sóng trong thủy tinh $\lambda = \frac{660}{1{,}5} = 440\text{ nm}$.",
        ),
        _ex(
            "Vận dụng · Giao tiếp tàu vũ trụ",
            r"Khoảng cách từ Trái Đất đến Sao Hỏa tại thời điểm gần nhau nhất là $5{,}58\cdot 10^7\text{ km}$. Tín hiệu vô tuyến điều khiển từ Trái Đất mất bao lâu để tới được tàu tự hành trên Sao Hỏa?",
            r"Đổi $S = 5{,}58\cdot 10^{10}\text{ m}$, lấy $t = S / c$.",
            r"$t = \frac{5{,}58\cdot 10^{10}}{3\cdot 10^8} = 186\text{ s} = 3\text{ phút } 6\text{ giây}$.",
        ),
    ],
    "phys-11-kntt-bai-12": [
        _ex(
            "Thông hiểu · Điều kiện cực đại / cực tiểu trên mặt nước",
            r"Hai nguồn kết hợp cùng pha $S_1, S_2$ phát sóng bước sóng $\lambda = 3\text{ cm}$. Điểm $M$ cách $S_1$ đoạn $d_1 = 15\text{ cm}$ và cách $S_2$ đoạn $d_2 = 22{,}5\text{ cm}$. $M$ thuộc vân cực đại hay cực tiểu bậc mấy?",
            r"Tính tỉ số $\frac{d_2 - d_1}{\lambda}$: nếu nguyên $\implies$ cực đại; nếu bán nguyên $(k+0{,}5)$ $\implies$ cực tiểu.",
            r"$\frac{d_2 - d_1}{\lambda} = \frac{22{,}5 - 15}{3} = 2{,}5 = 2 + 0{,}5$. Vậy $M$ nằm trên đường **cực tiểu thứ 3** ($k = 2$).",
            {"mode": "water", "waterLambdaCm": 3, "srcSepCm": 12, "oppositePhase": False},
        ),
        _ex(
            "Vận dụng · Thí nghiệm giao thoa Young",
            r"Trong thí nghiệm khe Young với $a = 1{,}2\text{ mm}$, $D = 2{,}4\text{ m}$, dùng ánh sáng đơn sắc có $\lambda = 600\text{ nm}$. Tính khoảng vân $i$ và vị trí vân sáng bậc $4$, vân tối thứ $3$.",
            r"$i = \frac{\lambda D}{a}$, nhớ đổi $\lambda = 0{,}6\;\mu\text{m}$ để $i$ ra thẳng đơn vị $\text{mm}$.",
            r"Khoảng vân $i = \frac{0{,}6 \cdot 2{,}4}{1{,}2} = 1{,}2\text{ mm}$. Vân sáng bậc $4$: $x_{s4} = 4i = 4{,}8\text{ mm}$. Vân tối thứ $3$: $x_{t3} = 2{,}5i = 3{,}0\text{ mm}$.",
            {"mode": "young", "lightNm": 600, "slitAMm": 1.2, "screenDM": 2.4},
        ),
        _ex(
            "Vận dụng cao · Đếm số cực đại khi 2 nguồn ngược pha",
            r"Hai nguồn kết hợp **ngược pha** $S_1, S_2$ cách nhau $18\text{ cm}$, bước sóng $\lambda = 4\text{ cm}$. Hỏi trên đoạn nối $S_1S_2$ có bao nhiêu điểm cực đại giao thoa?",
            r"Khi 2 nguồn ngược pha, cực đại thỏa $d_2 - d_1 = (k + 0{,}5)\lambda$, giải $-\frac{S_1S_2}{\lambda} < k + 0{,}5 < \frac{S_1S_2}{\lambda}$.",
            r"$-4{,}5 < k + 0{,}5 < 4{,}5 \iff -5 < k < 4 \implies k \in \{-4, -3, -2, -1, 0, 1, 2, 3\}$: có tất cả **$8$ cực đại**.",
        ),
    ],
    "phys-11-kntt-bai-13": [
        _ex(
            "Thông hiểu · Xác định số bụng & số nút (2 đầu cố định)",
            r"Sợi dây dài $l = 1{,}2\text{ m}$ hai đầu cố định có sóng dừng với tốc độ truyền sóng $v = 24\text{ m/s}$ và tần số $f = 40\text{ Hz}$. Tính số bụng sóng và số nút sóng trên dây.",
            r"Tính $\lambda = v/f$, sau đó dùng $k = \frac{l}{\lambda/2}$.",
            r"$\lambda = \frac{24}{40} = 0{,}6\text{ m}$. Số bó sóng $k = \frac{1{,}2}{0{,}3} = 4$. Vậy trên dây có **$4$ bụng sóng** và $4 + 1 =$ **$5$ nút sóng**.",
            {"mode": "standing", "fixedEnds": 2, "stringLenM": 1.2, "standSpeed": 24, "standFreq": 40},
        ),
        _ex(
            "Vận dụng · 1 đầu cố định, 1 đầu tự do",
            r"Một thanh thép dài $l = 75\text{ cm}$ một đầu kẹp chặt, đầu kia tự do rung tạo sóng dừng với $3$ nút sóng (kể cả đầu kẹp). Biết $f = 50\text{ Hz}$, tính tốc độ truyền sóng trên thanh.",
            r"Với $1$ đầu cố định và $1$ đầu tự do, $3$ nút sóng ứng với $k = 2$ (vì số nút $= k + 1$): $l = (2\cdot 2 + 1)\frac{\lambda}{4} = \frac{5\lambda}{4}$.",
            r"Bước sóng $\lambda = \frac{4l}{5} = \frac{4\cdot 0{,}75}{5} = 0{,}6\text{ m}$. Tốc độ truyền sóng $v = \lambda f = 0{,}6 \cdot 50 = 30\text{ m/s}$.",
        ),
        _ex(
            "Vận dụng cao · Tỉ số giữa hai họa âm liên tiếp",
            r"Một dây đàn hai đầu cố định phát âm cơ bản có tần số $f_1 = 110\text{ Hz}$ (tạo $1$ bó sóng). Để trên dây xuất hiện $4$ bó sóng mà giữ nguyên lực căng dây thì tần số rung bằng bao nhiêu?",
            r"Với hai đầu cố định, $f_k = k \cdot f_1$.",
            r"Ứng với $4$ bó sóng ($k = 4$), tần số là $f_4 = 4 \cdot 110 = 440\text{ Hz}$ (nốt La chuẩn).",
        ),
    ],
    "phys-11-kntt-bai-14": [
        _ex(
            "Vận dụng · Kết hợp đo khoảng vân trên màn Young",
            r"Trong thí nghiệm khe Young ($a = 0{,}8\text{ mm}, D = 1{,}6\text{ m}$), khoảng cách từ vân sáng trung tâm đến vân sáng bậc $5$ đo được là $4{,}5\text{ mm}$. Tính bước sóng ánh sáng $\lambda$.",
            r"Vân sáng bậc $5$ có $x_5 = 5i = 4{,}5\text{ mm} \implies i = 0{,}9\text{ mm}$. Dùng $\lambda = \frac{ia}{D}$.",
            r"Khoảng vân $i = \frac{4{,}5}{5} = 0{,}9\text{ mm}$. Bước sóng $\lambda = \frac{0{,}9 \cdot 0{,}8}{1{,}6} = 0{,}45\;\mu\text{m} = 450\text{ nm}$ (ánh sáng lam).",
        ),
        _ex(
            "Vận dụng · Hai điểm cùng pha & ngược pha trên dây sóng dừng",
            r"Trên dây có sóng dừng bước sóng $\lambda = 20\text{ cm}$. Khoảng cách từ một nút sóng đến điểm có biên độ bằng nửa biên độ cực đại của bụng sóng gần nhất là bao nhiêu?",
            r"Biên độ điểm trên sóng dừng cách nút đoạn $d$ là $A_M = A_{\text{bụng}}|\sin\frac{2\pi d}{\lambda}|$. Giải $|\sin\frac{2\pi d}{\lambda}| = \frac{1}{2}$.",
            r"$\frac{2\pi d}{\lambda} = \frac{\pi}{6} \implies d = \frac{\lambda}{12} = \frac{20}{12} \approx 1{,}67\text{ cm}$.",
        ),
        _ex(
            "Vận dụng · Sóng cơ truyền 2 điểm trên mặt nước",
            r"Một sóng cơ truyền với tần số $25\text{ Hz}$. Tại cùng thời điểm, hai điểm gần nhau nhất trên phương truyền sóng dao động ngược pha nhau cách nhau $6\text{ cm}$. Tính tốc độ truyền sóng.",
            r"Hai điểm gần nhau nhất dao động ngược pha cách nhau $\frac{\lambda}{2} = 6\text{ cm}$.",
            r"Bước sóng $\lambda = 2\cdot 6 = 12\text{ cm} = 0{,}12\text{ m}$. Tốc độ sóng $v = \lambda f = 0{,}12 \cdot 25 = 3{,}0\text{ m/s}$.",
        ),
    ],
    "phys-11-kntt-bai-15": [
        _ex(
            "Thông hiểu · Tính tốc độ âm bằng ống cộng hưởng",
            r"Dùng nguồn âm tần số $f = 500\text{ Hz}$ đặt trên miệng ống cộng hưởng chứa pít-tông. Chiều dài cột khí tại vị trí nghe âm to nhất thứ nhất là $l_1 = 16\text{ cm}$ và vị trí kế tiếp là $l_2 = 50\text{ cm}$. Tính tốc độ âm.",
            r"Áp dụng $\lambda = 2(l_2 - l_1)$ và $v = \lambda f$.",
            r"$\lambda = 2(0{,}50 - 0{,}16) = 0{,}68\text{ m}$. Tốc độ âm $v = 0{,}68 \cdot 500 = 340\text{ m/s}$.",
        ),
        _ex(
            "Vận dụng · Xử lí bảng số liệu thực hành",
            r"Trong thí nghiệm đo tốc độ âm với $f = 650 \pm 1\text{ Hz}$, khoảng dịch chuyển pít-tông giữa $2$ lần cộng hưởng liên tiếp có giá trị trung bình $d = 26{,}2 \pm 0{,}2\text{ cm}$. Tính tốc độ âm trung bình $\overline{v}$ và sai số tỉ đối $\delta v$.",
            r"$\overline{\lambda} = 2\overline{d}$, $\overline{v} = \overline{\lambda}\cdot \overline{f}$, $\delta v = \frac{\Delta d}{\overline{d}} + \frac{\Delta f}{\overline{f}}$.",
            r"$\overline{\lambda} = 0{,}524\text{ m} \implies \overline{v} = 0{,}524\cdot 650 = 340{,}6\text{ m/s}$. Sai số tỉ đối $\delta v = \frac{0{,}2}{26{,}2} + \frac{1}{650} \approx 0{,}92\% \implies \Delta v \approx 3{,}1\text{ m/s}$.",
        ),
        _ex(
            "Thông hiểu · Giải thích sai số đầu hở",
            r"Vì sao không lấy trực tiếp $\lambda = 4l_1$ để tính bước sóng mà phải đo $l_1$ và $l_2$ rồi tính $\lambda = 2(l_2 - l_1)$?",
            r"Bụng sóng ngoài miệng ống thực tế nằm nhô ra ngoài mép ống một đoạn hiệu chỉnh nhỏ $\Delta l$.",
            r"Khi dùng $l_1 + \Delta l = \frac{\lambda}{4}$ và $l_2 + \Delta l = \frac{3\lambda}{4}$, lấy hiệu $l_2 - l_1 = \frac{\lambda}{2}$ giúp **triệt tiêu hoàn toàn sai số mép miệng ống** $\Delta l$.",
        ),
    ],
    "phys-11-kntt-bai-16": [
        _ex(
            "Thông hiểu · Thay đổi khoảng cách và điện môi",
            r"Hai điện tích điểm đặt trong chân không cách nhau $r = 10\text{ cm}$ đẩy nhau lực $F = 1{,}8\text{ N}$. Nếu nhúng chúng vào dầu hỏa có $\varepsilon = 2$ và đưa lại gần còn cách nhau $r' = 5\text{ cm}$ thì lực đẩy lúc này là bao nhiêu?",
            r"Lực tỉ lệ nghịch với $\varepsilon \cdot r^2$: $\frac{F'}{F} = \frac{\varepsilon}{\varepsilon'}\left(\frac{r}{r'}\right)^2$.",
            r"Khi $r$ giảm $2$ lần thì $F$ tăng $4$ lần; nhưng $\varepsilon$ tăng $2$ lần làm $F$ giảm $2$ lần. Vậy $F' = 1{,}8 \cdot \frac{4}{2} = 3{,}6\text{ N}$.",
            {"mode": "charges", "q1": 4, "q2": 5, "distanceCm": 10, "eps": 2},
        ),
        _ex(
            "Vận dụng · Hai quả cầu tiếp xúc rồi tách ra",
            r"Hai quả cầu kim loại nhỏ giống hệt nhau mang điện tích $q_1 = +8\;\mu\text{C}$ và $q_2 = -2\;\mu\text{C}$ cho chạm vào nhau rồi đặt lại cách nhau $15\text{ cm}$ trong không khí. Tính lực tương tác giữa chúng sau khi tiếp xúc.",
            r"Sau tiếp xúc hai quả cầu giống nhau chia đều điện tích: $q'_1 = q'_2 = \frac{q_1 + q_2}{2}$.",
            r"Điện tích mỗi quả cầu sau chạm: $q' = \frac{8 + (-2)}{2} = +3\;\mu\text{C}$. Lực đẩy $F = 9\cdot 10^9 \frac{(3\cdot 10^{-6})^2}{(0{,}15)^2} = 3{,}6\text{ N}$.",
        ),
        _ex(
            "Vận dụng cao · Cân bằng điện tích thứ 3",
            r"Đặt $q_1 = +4\;\mu\text{C}$ tại $A$ và $q_2 = +9\;\mu\text{C}$ tại $B$ cách nhau $AB = 10\text{ cm}$ trong không khí. Phải đặt điện tích $q_3$ tại đâu để nó nằm cân bằng?",
            r"Vì $q_1, q_2$ cùng dấu nên $q_3$ phải nằm trên đoạn $AB$ (giữa $A$ và $B$) sao cho $\frac{r_1}{r_2} = \sqrt{\frac{|q_1|}{|q_2|}}$ và $r_1 + r_2 = 10\text{ cm}$.",
            r"Ta có $\frac{r_1}{r_2} = \frac{2}{3}$ và $r_1 + r_2 = 10\text{ cm} \implies r_1 = 4\text{ cm}$ (cách $A$), $r_2 = 6\text{ cm}$ (cách $B$).",
        ),
    ],
    "phys-11-kntt-bai-17": [
        _ex(
            "Thông hiểu · Chiều và độ lớn vectơ E",
            r"Điện tích nguồn $Q = -4\cdot 10^{-8}\text{ C}$ đặt trong không khí. Tính cường độ điện trường tại điểm $M$ cách $Q$ đoạn $20\text{ cm}$ và cho biết hướng của $\vec{E}$ tại $M$.",
            r"Đổi $r = 0{,}2\text{ m}$, áp dụng $E = k\frac{|Q|}{r^2}$. Nguồn âm nên $\vec{E}$ hướng vào $Q$.",
            r"$E = 9\cdot 10^9\frac{4\cdot 10^{-8}}{(0{,}2)^2} = 9000\text{ V/m}$. Vì $Q < 0$ nên $\vec{E}$ nằm trên đường nối $MQ$ và hướng **vào phía $Q$**.",
        ),
        _ex(
            "Vận dụng · Chồng chất điện trường vuông góc",
            r"Đặt $q_1 = +3\;\mu\text{C}$ tại $A$ và $q_2 = +4\;\mu\text{C}$ tại $B$ với $AB = 10\text{ cm}$. Điểm $M$ cách $A$ $6\text{ cm}$ và cách $B$ $8\text{ cm}$ (tạo tam giác $MAB$ vuông tại $M$). Tính cường độ điện trường tổng hợp tại $M$.",
            r"Tính $E_1$ và $E_2$ tại $M$. Vì $6^2 + 8^2 = 10^2$ nên $\vec{E}_1 \perp \vec{E}_2$, suy ra $E = \sqrt{E_1^2 + E_2^2}$.",
            r"$E_1 = 9\cdot 10^9 \frac{3\cdot 10^{-6}}{0{,}06^2} = 7{,}5\cdot 10^6\text{ V/m}$; $E_2 = 9\cdot 10^9 \frac{4\cdot 10^{-6}}{0{,}08^2} = 5{,}625\cdot 10^6\text{ V/m}$. Do vuông góc: $E = \sqrt{7{,}5^2 + 5{,}625^2}\cdot 10^6 \approx 9{,}38\cdot 10^6\text{ V/m}$.",
        ),
        _ex(
            "Vận dụng · Lực điện tác dụng lên electron",
            r"Đặt một electron ($e = -1{,}6\cdot 10^{-19}\text{ C}$) vào vùng có cường độ điện trường hướng thẳng đứng xuống dưới với $E = 2500\text{ V/m}$. Tính độ lớn và hướng lực điện tác dụng lên electron.",
            r"$F = |q|E$. Vì electron mang điện tích âm nên lực điện ngược chiều $\vec{E}$.",
            r"$F = 1{,}6\cdot 10^{-19} \cdot 2500 = 4\cdot 10^{-16}\text{ N}$, hướng **thẳng đứng lên trên**.",
        ),
    ],
    "phys-11-kntt-bai-18": [
        _ex(
            "Thông hiểu · Tính E và lực điện giữa hai bản phẳng",
            r"Hai bản kim loại phẳng đặt song song cách nhau $d = 2\text{ cm}$, nối với hiệu điện thế $U = 400\text{ V}$. Tính cường độ điện trường đều giữa hai bản và gia tốc của một electron ($m_e = 9{,}1\cdot 10^{-31}\text{ kg}$) trong vùng này.",
            r"Đổi $d = 0{,}02\text{ m}$, tính $E = U/d$ rồi $a = \frac{|e|E}{m_e}$.",
            r"$E = \frac{400}{0{,}02} = 20\,000\text{ V/m}$. Gia tốc $a = \frac{1{,}6\cdot 10^{-19}\cdot 20\,000}{9{,}1\cdot 10^{-31}} \approx 3{,}52\cdot 10^{15}\text{ m/s}^2$.",
            {"mode": "uniform", "plateU": 400, "plateDCm": 4, "particleType": "electron"},
        ),
        _ex(
            "Vận dụng · Quỹ đạo ném ngang điện tích",
            r"Một electron bay theo phương ngang với $v_0 = 2\cdot 10^7\text{ m/s}$ vào giữa hai bản tụ phẳng dài $l = 5\text{ cm}$ có điện trường đều $E = 9{,}1\cdot 10^3\text{ V/m}$ hướng thẳng đứng. Tính độ lệch theo phương đứng khi vừa ra khỏi bản.",
            r"Thời gian bay qua tụ $t = l/v_0$, độ lệch $y = \frac{1}{2}at^2$ với $a = \frac{|e|E}{m_e}$.",
            r"$a = \frac{1{,}6\cdot 10^{-19}\cdot 9{,}1\cdot 10^3}{9{,}1\cdot 10^{-31}} = 1{,}6\cdot 10^{15}\text{ m/s}^2$. Thời gian $t = \frac{0{,}05}{2\cdot 10^7} = 2{,}5\cdot 10^{-9}\text{ s}$. Độ lệch $y = \frac{1}{2}\cdot 1{,}6\cdot 10^{15}\cdot (2{,}5\cdot 10^{-9})^2 = 0{,}005\text{ m} = 5\text{ mm}$.",
        ),
        _ex(
            "Vận dụng cao · Hạt bụi lơ lửng cân bằng",
            r"Một hạt bụi nhỏ khối lượng $m = 10^{-9}\text{ g}$ nằm lơ lửng cân bằng giữa hai bản tụ nằm ngang cách nhau $d = 2\text{ cm}$ ($g = 10\text{ m/s}^2$). Biết hiệu điện thế giữa hai bản là $U = 500\text{ V}$ (bản trên âm, bản dưới dương). Tính điện tích hạt bụi.",
            r"Cân bằng lơ lửng: lực điện hướng lên cân bằng với trọng lực ($|q|E = mg$). Đổi $m = 10^{-12}\text{ kg}$.",
            r"Vì $\vec{E}$ hướng lên trên (bản dưới `+` đến bản trên `−`) và lực điện phải hướng lên nên $q > 0$. Độ lớn $q = \frac{mgd}{U} = \frac{10^{-12}\cdot 10\cdot 0{,}02}{500} = 4\cdot 10^{-16}\text{ C}$.",
        ),
    ],
    "phys-11-kntt-bai-19": [
        _ex(
            "Thông hiểu · Công lực điện theo góc xiên",
            r"Trong điện trường đều $E = 4000\text{ V/m}$, một điện tích $q = -2\cdot 10^{-6}\text{ C}$ di chuyển trên đoạn thẳng $MN = 10\text{ cm}$ hợp với chiều đường sức góc $\alpha = 60^\circ$. Tính công của lực điện.",
            r"Tính $d = MN\cos 60^\circ$, sau đó thay cả dấu âm của $q$ vào $A_{MN} = qEd$.",
            r"$d = 0{,}1\cdot\cos 60^\circ = 0{,}05\text{ m}$. Công $A_{MN} = (-2\cdot 10^{-6})\cdot 4000 \cdot 0{,}05 = -4\cdot 10^{-4}\text{ J}$.",
        ),
        _ex(
            "Vận dụng · Tính thế năng & độ giảm thế năng",
            r"Khi điện tích $q = +5\;\mu\text{C}$ di chuyển từ $M$ đến $N$, lực điện thực hiện công $A_{MN} = 2\cdot 10^{-3}\text{ J}$. Hỏi thế năng điện tại $M$ hay $N$ lớn hơn và chênh lệch bao nhiêu?",
            r"Dùng $A_{MN} = W_M - W_N$.",
            r"Vì $A_{MN} > 0$ nên thế năng giảm: $W_M - W_N = 2\cdot 10^{-3}\text{ J} \implies$ thế năng tại $M$ lớn hơn tại $N$ đúng $2\text{ mJ}$.",
        ),
        _ex(
            "Vận dụng · Công trên đường cong kín",
            r"Cho tam giác $ABC$ vuông tại $B$ nằm trong điện trường đều $\vec{E}$ cùng hướng $\vec{AB}$, với $AB = 6\text{ cm}, BC = 8\text{ cm}, E = 5000\text{ V/m}$. Tính công dịch chuyển điện tích $q = 4\cdot 10^{-8}\text{ C}$ theo đường $A \to B \to C \to A$.",
            r"Trên mỗi đoạn dùng $A = qEd$; riêng cả vòng kín $A \to B \to C \to A$ lực điện là lực thế nên tổng công bằng $0$.",
            r"$A_{AB} = qE\cdot AB = 4\cdot 10^{-8}\cdot 5000\cdot 0{,}06 = 1{,}2\cdot 10^{-5}\text{ J}$; $A_{BC} = 0$ (vuông góc đường sức); $A_{CA} = -1{,}2\cdot 10^{-5}\text{ J}$. Tổng công cả vòng kín $A = 0$.",
        ),
    ],
    "phys-11-kntt-bai-20": [
        _ex(
            "Thông hiểu · Hiệu điện thế từ công dịch chuyển",
            r"Để dịch chuyển một điện tích $q = +2\cdot 10^{-6}\text{ C}$ từ điểm $A$ đến điểm $B$, lực điện thực hiện công $A_{AB} = 6\cdot 10^{-4}\text{ J}$. Tính hiệu điện thế $U_{AB}$. Nếu $V_B = 20\text{ V}$ thì $V_A$ bằng bao nhiêu?",
            r"$U_{AB} = \frac{A_{AB}}{q} = V_A - V_B$.",
            r"$U_{AB} = \frac{6\cdot 10^{-4}}{2\cdot 10^{-6}} = 300\text{ V}$. Do $V_A - V_B = 300\text{ V} \implies V_A = 300 + 20 = 320\text{ V}$.",
        ),
        _ex(
            "Vận dụng · Định lý động năng tăng tốc electron",
            r"Một electron rời bản âm của tụ điện phẳng với vận tốc ban đầu bằng $0$ và tăng tốc sang bản dương dưới hiệu điện thế $U = 100\text{ V}$. Tính động năng (ra $\text{J}$ và $\text{eV}$) và tốc độ của electron khi chạm bản dương.",
            r"Độ biến thiên động năng $W_{\text{đ}} = |e|U$. Tốc độ $v = \sqrt{\frac{2|e|U}{m_e}}$.",
            r"$W_{\text{đ}} = 1{,}6\cdot 10^{-19}\cdot 100 = 1{,}6\cdot 10^{-17}\text{ J} = 100\text{ eV}$. Vận tốc $v = \sqrt{\frac{2\cdot 1{,}6\cdot 10^{-17}}{9{,}1\cdot 10^{-31}}} \approx 5{,}93\cdot 10^6\text{ m/s}$.",
        ),
        _ex(
            "Thực tế · Điện thế màng tế bào",
            r"Màng tế bào thần kinh dày $d = 8\text{ nm}$ có hiệu điện thế nghỉ giữa mặt ngoài và mặt trong là $U = 70\text{ mV}$. Tính cường độ điện trường xuyên qua màng tế bào (coi là đều).",
            r"Đổi $d = 8\cdot 10^{-9}\text{ m}$, $U = 0{,}07\text{ V}$, áp dụng $E = U/d$.",
            r"$E = \frac{0{,}07}{8\cdot 10^{-9}} = 8{,}75\cdot 10^6\text{ V/m}$ — giá trị rất lớn giúp tế bào điều khiển cổng ion nhanh chóng!",
        ),
    ],
    "phys-11-kntt-bai-21": [
        _ex(
            "Thông hiểu · Điện tích & Năng lượng 1 tụ",
            r"Một tụ điện ghi $100\;\mu\text{F} - 25\text{ V}$ được nạp đầy dưới hiệu điện thế $U = 12\text{ V}$. Tính điện tích $Q$ và năng lượng $W$ tích trữ trong tụ.",
            r"Đổi $C = 100\cdot 10^{-6}\text{ F}$, tính $Q = C U$ và $W = \frac{1}{2}C U^2$.",
            r"$Q = 100\cdot 12 = 1200\;\mu\text{C} = 1{,}2\text{ mC}$. Năng lượng $W = \frac{1}{2}\cdot 10^{-4}\cdot 12^2 = 7{,}2\cdot 10^{-3}\text{ J} = 7{,}2\text{ mJ}$.",
            {"mode": "capacitor", "capMode": "single", "c1Uf": 10, "capU": 120},
        ),
        _ex(
            "Vận dụng · Ghép tụ nối tiếp và song song",
            r"Cho hai tụ $C_1 = 4\;\mu\text{F}$ và $C_2 = 12\;\mu\text{F}$ mắc vào nguồn $U = 100\text{ V}$. Tính điện dung bộ và điện tích bộ tụ trong hai trường hợp: a) Mắc song song; b) Mắc nối tiếp.",
            r"Song song: $C_b = C_1 + C_2$. Nối tiếp: $C_b = \frac{C_1 C_2}{C_1 + C_2}$.",
            r"a) Song song: $C_b = 4 + 12 = 16\;\mu\text{F} \implies Q_b = 16\cdot 100 = 1600\;\mu\text{C}$.\n\nb) Nối tiếp: $C_b = \frac{4\cdot 12}{4 + 12} = 3\;\mu\text{F} \implies Q_b = 3\cdot 100 = 300\;\mu\text{C}$.",
            {"mode": "capacitor", "capMode": "series", "c1Uf": 4, "c2Uf": 12, "capU": 100},
        ),
        _ex(
            "Thực tế · Đèn Flash máy ảnh",
            r"Đèn flash máy ảnh sử dụng tụ điện $C = 500\;\mu\text{F}$ nạp đến $U = 300\text{ V}$, sau đó phóng toàn bộ năng lượng trong $2\text{ ms}$. Tính công suất phóng điện trung bình của chớp sáng.",
            r"Tính $W = \frac{1}{2}CU^2$ rồi tính công suất $P = W / t$.",
            r"$W = \frac{1}{2}\cdot 500\cdot 10^{-6}\cdot 300^2 = 22{,}5\text{ J}$. Công suất chớp sáng $P = \frac{22{,}5}{2\cdot 10^{-3}} = 11\,250\text{ W} = 11{,}25\text{ kW}$.",
        ),
    ],
    "phys-11-kntt-bai-22": [
        _ex(
            "Thông hiểu · Đếm số electron qua tiết diện",
            r"Một dòng điện không đổi cường độ $I = 1{,}6\text{ A}$ chạy qua dây dẫn kim loại trong thời gian $t = 10\text{ s}$. Tính điện lượng chuyển qua tiết diện dây và số electron đi qua đó.",
            r"$\Delta q = I\cdot t$ và số electron $N = \frac{\Delta q}{|e|}$ với $|e| = 1{,}6\cdot 10^{-19}\text{ C}$.",
            r"$\Delta q = 1{,}6 \cdot 10 = 16\text{ C}$. Số electron $N = \frac{16}{1{,}6\cdot 10^{-19}} = 10^{20}\text{ hạt}$.",
        ),
        _ex(
            "Vận dụng · Tính tốc độ trôi của electron",
            r"Dây đồng tiết diện $S = 2\text{ mm}^2$ có mật độ electron tự do $n = 8{,}5\cdot 10^{28}\text{ m}^{-3}$ tải dòng điện $I = 3{,}4\text{ A}$. Tính tốc độ dịch chuyển có hướng $v$ của electron (ra $\text{mm/s}$).",
            r"Đổi $S = 2\cdot 10^{-6}\text{ m}^2$, áp dụng $v = \frac{I}{S\cdot n\cdot |e|}$.",
            r"$v = \frac{3{,}4}{2\cdot 10^{-6} \cdot 8{,}5\cdot 10^{28} \cdot 1{,}6\cdot 10^{-19}} = \frac{3{,}4}{27\,200} = 1{,}25\cdot 10^{-4}\text{ m/s} = 0{,}125\text{ mm/s}$.",
            {"mode": "micro", "microI": 3.4, "wireAreaMm2": 2.0},
        ),
        _ex(
            "Thực tế · Quy đổi dung lượng Pin smartphone",
            r"Pin điện thoại dung lượng $5000\text{ mAh}$ cung cấp dòng trung bình $250\text{ mA}$ khi xem video liên tục. Tính thời gian hoạt động và điện lượng dự trữ (ra Culông).",
            r"$1\text{ mAh} = 3{,}6\text{ C}$, thời gian $t = \text{Dung lượng} / I$.",
            r"Điện lượng $\Delta q = 5000 \cdot 3{,}6 = 18\,000\text{ C}$. Thời gian sử dụng $t = \frac{5000}{250} = 20\text{ giờ}$.",
        ),
    ],
    "phys-11-kntt-bai-23": [
        _ex(
            "Thông hiểu · Đọc đường đặc trưng I–U",
            r"Trên đường đặc trưng Vôn–Ampe của hai dây kim loại, tại $U = 6\text{ V}$ dây (1) có dòng $I_1 = 0{,}5\text{ A}$, dây (2) có dòng $I_2 = 1{,}5\text{ A}$. Tính điện trở $R_1, R_2$ và cho biết đường nào dốc hơn.",
            r"Áp dụng $R = U/I$. Đường có $I$ lớn hơn ứng với $\tan\alpha = I/U$ lớn hơn nên dốc hơn.",
            r"$R_1 = \frac{6}{0{,}5} = 12\;\Omega$; $R_2 = \frac{6}{1{,}5} = 4\;\Omega$. Dây (2) có điện trở nhỏ hơn nên đường biểu diễn $(I-U)$ **dốc hơn**.",
            {"mode": "iv_curve", "loadType": "resistor", "probeU": 6, "baseR": 12},
        ),
        _ex(
            "Vận dụng · Điện trở đèn sợi đốt lúc nguội và lúc sáng",
            r"Bóng đèn sợi đốt ghi $12\text{ V} - 24\text{ W}$ khi đo ở nhiệt độ phòng với nguồn $U_0 = 1{,}5\text{ V}$ chỉ đo được $I_0 = 1{,}25\text{ A}$. Tính điện trở lúc sáng bình thường và lúc nguội; giải thích sự khác biệt.",
            r"$R_{\text{sáng}} = \frac{U_{\text{đm}}^2}{P_{\text{đm}}}$, còn $R_{\text{nguội}} = \frac{U_0}{I_0}$.",
            r"$R_{\text{sáng}} = \frac{12^2}{24} = 6\;\Omega$; $R_{\text{nguội}} = \frac{1{,}5}{1{,}25} = 1{,}2\;\Omega$. Khi sáng, nhiệt độ dây tóc Vonfram tăng cao làm các ion dao động nhiệt mạnh, cản trở electron nên $R$ tăng gấp $5$ lần.",
            {"mode": "iv_curve", "loadType": "bulb", "probeU": 12, "baseR": 4},
        ),
        _ex(
            "Vận dụng · Cảm biến nhiệt trở NTC",
            r"Một nhiệt trở NTC mắc vào nguồn không đổi $U = 5\text{ V}$. Ở $25^\circ\text{C}$ điện trở NTC là $100\;\Omega$; khi tăng lên $75^\circ\text{C}$ điện trở giảm còn $20\;\Omega$. Tính độ tăng cường độ dòng điện qua cảm biến.",
            r"Tính $I_1 = U/R_1$ và $I_2 = U/R_2$.",
            r"$I_1 = \frac{5}{100} = 0{,}05\text{ A}$; $I_2 = \frac{5}{20} = 0{,}25\text{ A}$. Dòng điện tăng thêm $0{,}20\text{ A}$ (gấp $5$ lần), giúp vi xử lý nhận biết nhiệt độ tăng.",
        ),
    ],
    "phys-11-kntt-bai-24": [
        _ex(
            "Thông hiểu · Đoản mạch & Sụt áp nguồn",
            r"Một ắc-quy xe máy có $\xi = 12\text{ V}, r = 0{,}4\;\Omega$. Tính cường độ dòng điện qua ắc-quy nếu xảy ra đoản mạch ($R_N \approx 0$) và tính hiệu điện thế hai cực khi cấp dòng $I = 5\text{ A}$.",
            r"Đoản mạch: $I_{\text{ngắn}} = \frac{\xi}{r}$. Khi có dòng $I$: $U_N = \xi - Ir$.",
            r"$I_{\text{ngắn}} = \frac{12}{0{,}4} = 30\text{ A}$ (rất nguy hiểm gây cháy dây). Khi $I = 5\text{ A}$: $U_N = 12 - 5\cdot 0{,}4 = 10\text{ V}$.",
            {"mode": "source", "emf": 12, "rInt": 0.5, "rExt": 2.0},
        ),
        _ex(
            "Vận dụng · Ghép mạch song song nối nguồn",
            r"Cho nguồn điện $\xi = 9\text{ V}, r = 1\;\Omega$ thắp sáng hai bóng đèn giống nhau mắc song song, mỗi bóng có điện trở $R = 4\;\Omega$. Tính cường độ dòng điện mạch chính và dòng qua mỗi bóng.",
            r"Tính điện trở tương đương mạch ngoài $R_N = R/2$, rồi tính $I = \frac{\xi}{R_N + r}$.",
            r"$R_N = \frac{4}{2} = 2\;\Omega$. Dòng mạch chính $I = \frac{9}{2 + 1} = 3\text{ A}$. Do hai đèn giống nhau mắc song song nên mỗi đèn nhận $I_{\text{đèn}} = 1{,}5\text{ A}$.",
        ),
        _ex(
            "Vận dụng cao · Xác định (ξ, r) từ 2 phép đo",
            r"Mắc nguồn $(\xi, r)$ với $R_1 = 2\;\Omega$ thì $I_1 = 3\text{ A}$; thay bằng $R_2 = 5\;\Omega$ thì $I_2 = 1{,}5\text{ A}$. Tìm suất điện động $\xi$ và điện trở trong $r$.",
            r"Lập hệ $\xi = I_1(R_1 + r) = I_2(R_2 + r)$.",
            r"$3(2 + r) = 1{,}5(5 + r) \iff 6 + 3r = 7{,}5 + 1{,}5r \implies r = 1\;\Omega$. Suy ra $\xi = 3(2 + 1) = 9\text{ V}$.",
        ),
    ],
    "phys-11-kntt-bai-25": [
        _ex(
            "Thông hiểu · Hiệu suất và công suất nguồn",
            r"Nguồn điện $\xi = 12\text{ V}, r = 2\;\Omega$ nối với mạch ngoài $R_N = 6\;\Omega$. Tính công suất tiêu thụ trên $R_N$, công suất của nguồn và hiệu suất nguồn.",
            r"$I = \frac{\xi}{R_N + r}$, $P_N = I^2 R_N$, $P_{\text{ng}} = \xi I$, $H = \frac{R_N}{R_N + r}$.",
            r"$I = \frac{12}{6 + 2} = 1{,}5\text{ A}$. $P_N = 1{,}5^2\cdot 6 = 13{,}5\text{ W}$; $P_{\text{ng}} = 12\cdot 1{,}5 = 18\text{ W}$; Hiệu suất $H = \frac{6}{8} = 75\%$.",
            {"mode": "source", "emf": 12, "rInt": 2.0, "rExt": 6.0},
        ),
        _ex(
            "Vận dụng · Công suất mạch ngoài cực đại",
            r"Nguồn điện có $\xi = 18\text{ V}, r = 1{,}5\;\Omega$ cấp điện cho biến trở $R_N$. Điều chỉnh $R_N$ bằng bao nhiêu để công suất tỏa nhiệt trên $R_N$ lớn nhất? Tính giá trị cực đại đó.",
            r"Công suất trên $R_N$ đạt cực đại khi $R_N = r$, khi đó $P_{\max} = \frac{\xi^2}{4r}$.",
            r"Điều chỉnh $R_N = r = 1{,}5\;\Omega$. Công suất cực đại $P_{\max} = \frac{18^2}{4\cdot 1{,}5} = 54\text{ W}$ (hiệu suất lúc này bằng $50\%$).",
            {"mode": "source", "emf": 18, "rInt": 1.5, "rExt": 1.5},
        ),
        _ex(
            "Thực tế · Bóng đèn khi nguồn khác định mức",
            r"Một bóng đèn $12\text{ V} - 6\text{ W}$ (coi điện trở không đổi) được mắc vào nguồn $U = 9\text{ V}$. Tính công suất tiêu thụ thực tế của bóng đèn.",
            r"Tính $R = \frac{U_{\text{đm}}^2}{P_{\text{đm}}}$ hoặc dùng $P = P_{\text{đm}}\left(\frac{U}{U_{\text{đm}}}\right)^2$.",
            r"$R = \frac{12^2}{6} = 24\;\Omega$. Công suất thực tế $P = \frac{9^2}{24} = 3{,}375\text{ W}$ (đèn sáng yếu hơn bình thường).",
        ),
    ],
    "phys-11-kntt-bai-26": [
        _ex(
            "Thông hiểu · Vai trò điện trở bảo vệ R₀",
            r"Trong mạch đo suất điện động bằng Ampe kế và Biến trở, vì sao luôn mắc nối tiếp một điện trở phụ $R_0 = 2\;\Omega$ bảo vệ pin thay vì chỉ dùng một mình biến trở?",
            r"Xét trường hợp khi người thao tác kéo con chạy biến trở về giá trị $R_b = 0$.",
            r"Nếu kéo biến trở về $0$ mà không có $R_0$, mạch ngoài bị **đoản mạch**, dòng tăng vọt làm hỏng pin và cháy Ampe kế. Có $R_0$, dòng tối đa bị giới hạn an toàn $I_{\max} = \frac{\xi}{R_0 + r}$.",
        ),
        _ex(
            "Vận dụng · Đọc kết quả đồ thị (U − I)",
            r"Từ thực nghiệm vẽ đồ thị $U_N(I)$ cho $2$ viên pin, đường pin mới cắt trục tung tại $3{,}0\text{ V}$ và đi qua điểm $(0{,}8\text{ A}; 2{,}6\text{ V})$; pin cũ đi qua $(0; 2{,}9\text{ V})$ và $(0{,}4\text{ A}; 1{,}9\text{ V})$. Tính $(\xi, r)$ của mỗi pin.",
            r"Tung độ cắt trục ($I = 0$) chính là $\xi$, còn $r = \frac{\xi - U}{I}$.",
            r"**Pin mới:** $\xi_1 = 3{,}0\text{ V}$, $r_1 = \frac{3{,}0 - 2{,}6}{0{,}8} = 0{,}5\;\Omega$.\n\n**Pin cũ:** $\xi_2 = 2{,}9\text{ V}$, $r_2 = \frac{2{,}9 - 1{,}9}{0{,}4} = 2{,}5\;\Omega$ (điện trở trong tăng gấp $5$ lần).",
        ),
        _ex(
            "Thông hiểu · Phương án 2 (Đo I và R)",
            r"Nếu dùng phương án 2 đo $I$ theo điện trở $R$: khi $R = 3\;\Omega$ đo được $I = 0{,}6\text{ A}$; khi $R = 7\;\Omega$ đo được $I = 0{,}3\text{ A}$. Tính $\xi$ và $r$.",
            r"Áp dụng $\frac{1}{I} = \frac{1}{\xi}R + \frac{r}{\xi}$.",
            r"Ta có $\xi = 0{,}6(3+r) = 0{,}3(7+r) \implies 1{,}8 + 0{,}6r = 2{,}1 + 0{,}3r \implies r = 1\;\Omega$ và $\xi = 2{,}4\text{ V}$.",
        ),
    ],
}

EXTRA_QUIZZES_11: Dict[str, List[Dict[str, Any]]] = {
    "phys-11-kntt-bai-01": [
        _qz(r"Một vật dao động điều hòa trên quỹ đạo thẳng dài $16\text{ cm}$. Biên độ dao động là:", [r"$16\text{ cm}$", r"$8\text{ cm}$", r"$4\text{ cm}$", r"$32\text{ cm}$"], 1, r"$A = L/2 = 16/2 = 8\text{ cm}$."),
        _qz(r"Trong $1$ chu kì dao động điều hòa biên độ $A$, quãng đường vật đi được bằng:", ["$A$", "$2A$", "$4A$", "$0$"], 2, r"Mỗi chu kì vật đi qua lại đủ 4 đoạn dài $A \implies S = 4A$."),
        _qz(r"Đại lượng xác định trạng thái (vị trí và chiều chuyển động) của vật tại thời điểm $t$ là:", ["Biên độ $A$", r"Tần số góc $\omega$", r"Pha dao động $(\omega t + \varphi)$", "Quãng đường $S$"], 2, r"Pha dao động $(\omega t + \varphi)$ cho biết cả vị trí lẫn chiều chuyển động."),
    ],
    "phys-11-kntt-bai-02": [
        _qz(r"Một vật thực hiện $60$ dao động toàn phần trong $30\text{ s}$. Tần số dao động là:", [r"$0{,}5\text{ Hz}$", r"$2\text{ Hz}$", r"$30\text{ Hz}$", r"$120\text{ Hz}$"], 1, r"$f = N/\Delta t = 60/30 = 2\text{ Hz}$."),
        _qz(r"Hai dao động cùng tần số lệch pha $\Delta\varphi = \pi\text{ rad}$ được gọi là:", ["Cùng pha", "Ngược pha", "Vuông pha", r"Lệch pha $60^\circ$"], 1, r"Hiệu pha bằng $(2k+1)\pi$ là hai dao động ngược pha."),
        _qz(r"Mối liên hệ đúng giữa tần số góc $\omega$ và chu kì $T$ là:", [r"$\omega = 2\pi T$", r"$\omega = \frac{2\pi}{T}$", r"$\omega = \frac{T}{2\pi}$", r"$\omega = \frac{1}{T}$"], 1, r"$\omega = 2\pi f = \frac{2\pi}{T}$."),
    ],
    "phys-11-kntt-bai-03": [
        _qz(r"Trong dao động điều hòa, vectơ gia tốc luôn hướng:", ["Cùng chiều vận tốc", "Theo chiều dương", "Về vị trí cân bằng", "Ra hai biên"], 2, r"Do $a = -\omega^2 x$, vectơ $\vec{a}$ luôn hướng về VTCB."),
        _qz(r"Vận tốc của vật dao động điều hòa có độ lớn cực đại khi vật ở:", ["Biên dương", "Biên âm", "Vị trí cân bằng", "Li độ $A/2$"], 2, r"Tại VTCB $x=0$, $|v|_{\max} = \omega A$."),
        _qz(r"Vật chuyển động chậm dần khi vectơ vận tốc và vectơ gia tốc:", ["Cùng chiều", "Ngược chiều", "Vuông góc", "Đều bằng $0$"], 1, r"Khi đi từ VTCB ra biên, $\vec{v}$ ngược hướng $\vec{a}$ nên chuyển động chậm dần."),
    ],
    "phys-11-kntt-bai-04": [
        _qz(r"Hệ thức độc lập thời gian đúng giữa $x, v, \omega, A$ là:", [r"$A^2 = x^2 + \omega^2 v^2$", r"$A^2 = x^2 + \frac{v^2}{\omega^2}$", r"$v^2 = \omega^2(A^2 + x^2)$", r"$x = v/\omega$"], 1, r"Do $x, v$ vuông pha nên $\frac{x^2}{A^2} + \frac{v^2}{(\omega A)^2} = 1 \iff A^2 = x^2 + \frac{v^2}{\omega^2}$."),
        _qz(r"Từ vị trí cân bằng đến vị trí $x = A/2$, thời gian ngắn nhất là:", ["$T/4$", "$T/6$", "$T/12$", "$T/8$"], 2, r"Góc quét $\arcsin(1/2) = \pi/6 \implies \Delta t = T/12$."),
        _qz(r"Một vật có $A = 5\text{ cm}, \omega = 4\text{ rad/s}$. Gia tốc cực đại là:", [r"$20\text{ cm/s}^2$", r"$80\text{ cm/s}^2$", r"$100\text{ cm/s}^2$", r"$16\text{ cm/s}^2$"], 1, r"$a_{\max} = \omega^2 A = 16\cdot 5 = 80\text{ cm/s}^2$."),
    ],
    "phys-11-kntt-bai-05": [
        _qz(r"Khi vật dao động điều hòa đi từ biên về vị trí cân bằng thì:", ["Động năng giảm, thế năng tăng", "Động năng tăng, thế năng giảm", "Cả hai đều tăng", "Cơ năng tăng"], 1, r"Về VTCB tốc độ tăng $\implies W_{\text{đ}}$ tăng và $W_t$ giảm, $W$ không đổi."),
        _qz(r"Chu kì biến thiên của động năng và thế năng là:", ["$2T$", "$T$", "$T/2$", "$T/4$"], 2, r"$W_{\text{đ}}, W_t$ biến thiên tuần hoàn với tần số $2f$ và chu kì $T/2$."),
        _qz(r"Chu kì của con lắc đơn biên độ nhỏ không phụ thuộc vào:", ["Chiều dài dây $l$", "Gia tốc trọng trường $g$", "Khối lượng quả nặng $m$", "Vĩ độ địa lí"], 2, r"$T = 2\pi\sqrt{l/g}$ không phụ thuộc $m$."),
    ],
    "phys-11-kntt-bai-06": [
        _qz(r"Nguyên nhân làm dao động cơ bị tắt dần trong không khí là:", ["Trọng lực", "Lực cản của môi trường", "Lực kéo về", "Lực đàn hồi"], 1, r"Lực cản/ma sát sinh công âm tiêu hao dần cơ năng."),
        _qz(r"Tần số của dao động cưỡng bức ở giai đoạn ổn định luôn bằng:", ["Tần số riêng của hệ", "Hiệu tần số riêng và ngoại lực", "Tần số của ngoại lực tuần hoàn", "Hai lần tần số riêng"], 2, r"Dao động cưỡng bức luôn dao động theo đúng tần số $f$ của ngoại lực."),
        _qz(r"Hiện tượng cộng hưởng cơ xảy ra khi:", [r"$f_{\text{ngoại}} = 2 f_0$", r"$f_{\text{ngoại}} = f_0$", r"$f_{\text{ngoại}} \ll f_0$", "Biên độ ngoại lực rất nhỏ"], 1, r"Cộng hưởng đạt đỉnh khi tần số ngoại lực bằng tần số riêng $f_0$."),
    ],
    "phys-11-kntt-bai-07": [
        _qz(r"Vị trí mà động năng bằng thế năng ($W_{\text{đ}} = W_t$) ứng với li độ:", [r"$x = \pm A/2$", r"$x = \pm A/\sqrt{2}$", r"$x = \pm A\sqrt{3}/2$", "$x = 0$"], 1, r"$W_t = \frac{1}{2}W \implies x^2 = \frac{A^2}{2} \implies x = \pm \frac{A}{\sqrt{2}}$."),
        _qz(r"Khi biên độ dao động điều hòa tăng gấp $2$ lần (giữ nguyên $\omega, m$) thì cơ năng tăng:", ["$2$ lần", "$4$ lần", "$8$ lần", "Không đổi"], 1, r"$W = \frac{1}{2}m\omega^2 A^2 \propto A^2$, tăng $A$ gấp $2$ thì $W$ tăng $4$ lần."),
        _qz(r"Ở li độ $x = \pm A/2$, tỉ số giữa động năng và thế năng bằng:", ["$1$", "$2$", "$3$", "$1/3$"], 2, r"$W_t = W/4 \implies W_{\text{đ}} = 3W/4 \implies W_{\text{đ}}/W_t = 3$."),
    ],
    "phys-11-kntt-bai-08": [
        _qz(r"Bước sóng $\lambda$ là khoảng cách ngắn nhất giữa hai điểm trên cùng phương truyền sóng dao động:", ["Ngược pha", "Vuông pha", "Cùng pha", r"Lệch pha $\pi/3$"], 2, r"$\lambda$ là khoảng cách ngắn nhất giữa hai điểm cùng pha trên một phương truyền."),
        _qz(r"Khi sóng truyền trên mặt nước, các phần tử nước:", ["Trôi theo sóng đi xa", "Dao động tại chỗ quanh VTCB", "Đứng yên hoàn toàn", "Chỉ đi ngang"], 1, r"Sóng chỉ truyền pha dao động và năng lượng, không truyền vật chất."),
        _qz(r"Công thức liên hệ tốc độ truyền sóng $v$, tần số $f$ và bước sóng $\lambda$ là:", [r"$v = \lambda/f$", r"$\lambda = v/f$", r"$f = \lambda v$", r"$\lambda = vf$"], 1, r"$\lambda = vT = \frac{v}{f}$."),
    ],
    "phys-11-kntt-bai-09": [
        _qz(r"Sóng dọc có thể truyền được trong các môi trường nào?", ["Chỉ chất rắn", "Chỉ chất lỏng và khí", "Rắn, lỏng và khí", "Cả chân không"], 2, r"Sóng dọc truyền qua biến dạng nén–dãn nên truyền được trong rắn, lỏng, khí (không truyền chân không)."),
        _qz(r"Cường độ sóng âm có đơn vị chuẩn SI là:", [r"$\text{W}$", r"$\text{J/s}$", r"$\text{W/m}^2$", r"$\text{Hz}$"], 2, r"$I = E/(S\Delta t)$ đo bằng $\text{W/m}^2$."),
        _qz(r"Khoảng tần số âm mà tai người bình thường nghe được là:", [r"Dưới $16\text{ Hz}$", r"Từ $16\text{ Hz}$ đến $20\,000\text{ Hz}$", r"Trên $20\,000\text{ Hz}$", "Mọi tần số"], 1, r"Âm nghe được nằm trong dải $16\text{ Hz}$ – $20\,000\text{ Hz}$."),
    ],
    "phys-11-kntt-bai-10": [
        _qz(r"Trong thí nghiệm đo tần số âm bằng dao động kí, thiết bị chuyển dao động âm thành tín hiệu điện là:", ["Âm thoa", "Micro", "Pin", "Biến trở"], 1, r"Micro thu sóng âm và biến đổi thành dao động điện đưa vào dao động kí."),
        _qz(r"Đo $3$ chu kì liên tiếp chiếm $6$ ô với `TIME/DIV` $= 1\text{ ms/ô}$. Tần số âm là:", [r"$200\text{ Hz}$", r"$500\text{ Hz}$", r"$1000\text{ Hz}$", r"$333\text{ Hz}$"], 1, r"Mỗi chu kì $2\text{ ô} = 2\text{ ms} = 0{,}002\text{ s} \implies f = 500\text{ Hz}$."),
        _qz(r"Để giảm sai số đọc đồ thị trên dao động kí ta nên:", ["Đo đúng nửa chu kì", "Đo nhiều chu kì liên tiếp rồi chia trung bình", r"Đứng xa âm thoa $5\text{ m}$", "Tắt nguồn micro"], 1, r"Đo $3$–$5$ chu kì liên tiếp làm giảm sai số chia đọc vạch."),
    ],
    "phys-11-kntt-bai-11": [
        _qz(r"Sóng nào sau đây **không** phải sóng điện từ?", ["Ánh sáng nhìn thấy", "Tia hồng ngoại", "Sóng siêu âm", "Tia X"], 2, r"Sóng siêu âm là sóng cơ học, không truyền được trong chân không."),
        _qz(r"Trong thang sóng điện từ, sắp xếp theo chiều bước sóng giảm dần đúng là:", [r"Tia X $\to$ Tử ngoại $\to$ Vô tuyến", r"Vô tuyến $\to$ Hồng ngoại $\to$ Ánh sáng $\to$ Tử ngoại", r"Gamma $\to$ Tia X $\to$ Ánh sáng", r"Hồng ngoại $\to$ Vô tuyến $\to$ Tia X"], 1, r"Bước sóng giảm dần: Vô tuyến $\to$ IR $\to$ Ánh sáng $\to$ UV $\to$ X $\to$ Gamma."),
        _qz(r"Tia được dùng trong máy điều khiển từ xa (remote TV) và sưởi ấm là:", ["Tia tử ngoại", "Tia hồng ngoại", "Tia X", "Tia Gamma"], 1, r"Hồng ngoại có tác dụng nhiệt mạnh và dùng phổ biến cho điều khiển từ xa."),
    ],
    "phys-11-kntt-bai-12": [
        _qz(r"Hai nguồn sóng kết hợp bắt buộc phải có:", ["Cùng biên độ và khác tần số", "Cùng phương, cùng tần số và hiệu số pha không đổi theo thời gian", "Hai sóng vuông góc", "Biên độ rất lớn"], 1, r"Đây là 3 điều kiện bắt buộc của hai nguồn kết hợp."),
        _qz(r"Trên đoạn nối hai nguồn cùng pha, khoảng cách giữa hai cực đại giao thoa liên tiếp là:", [r"$\lambda$", r"$\lambda/2$", r"$\lambda/4$", r"$2\lambda$"], 1, r"Hai cực đại (hoặc hai cực tiểu) liên tiếp trên đoạn nối $S_1S_2$ cách nhau $\lambda/2$."),
        _qz(r"Trong thí nghiệm Young, nếu tăng khoảng cách từ hai khe đến màn $D$ lên $2$ lần thì khoảng vân $i$:", ["Giảm $2$ lần", "Tăng $2$ lần", "Không đổi", "Tăng $4$ lần"], 1, r"$i = \frac{\lambda D}{a}$ tỉ lệ thuận với $D$."),
    ],
    "phys-11-kntt-bai-13": [
        _qz(r"Khoảng cách giữa một nút sóng và một bụng sóng liền kề trên dây có sóng dừng là:", [r"$\lambda$", r"$\lambda/2$", r"$\lambda/4$", r"$\lambda/8$"], 2, r"Hai nút liên tiếp cách $\lambda/2$; nút đến bụng gần nhất bằng nửa khoảng đó tức $\lambda/4$."),
        _qz(r"Dây dài $l$ hai đầu cố định có $k$ bụng sóng thì điều kiện đúng là:", [r"$l = k\lambda$", r"$l = k\frac{\lambda}{2}$", r"$l = (2k+1)\frac{\lambda}{4}$", r"$l = \frac{\lambda}{4}$"], 1, r"Hai đầu là 2 nút nên $l = k\cdot\frac{\lambda}{2}$ ($k$ bó sóng)."),
        _qz(r"Tại vị trí các nút sóng trên dây có sóng dừng thì:", ["Biên độ dao động cực đại", "Sóng tới và sóng phản xạ luôn ngược pha nhau triệt tiêu", "Vận tốc phần tử lớn nhất", "Năng lượng dồn hết về nút"], 1, r"Tại nút, hai sóng luôn ngược pha nên biên độ bằng $0$."),
    ],
    "phys-11-kntt-bai-14": [
        _qz(r"Một dây có sóng dừng bước sóng $\lambda = 24\text{ cm}$. Khoảng cách giữa $4$ nút sóng liên tiếp là:", [r"$24\text{ cm}$", r"$36\text{ cm}$", r"$48\text{ cm}$", r"$12\text{ cm}$"], 1, r"$4$ nút liên tiếp có $3$ khoảng nút $= 3\cdot(\lambda/2) = 3\cdot 12 = 36\text{ cm}$."),
        _qz(r"Ánh sáng đơn sắc có $i = 1{,}5\text{ mm}$. Vị trí vân tối thứ $2$ kể từ vân trung tâm là:", [r"$1{,}5\text{ mm}$", r"$2{,}25\text{ mm}$", r"$3{,}0\text{ mm}$", r"$0{,}75\text{ mm}$"], 1, r"Vân tối thứ $2$ ($k = 1$): $x_{t2} = 1{,}5\cdot i = 1{,}5\cdot 1{,}5 = 2{,}25\text{ mm}$."),
        _qz(r"Bước sóng của sóng vô tuyến có tần số $30\text{ MHz}$ trong không khí là:", [r"$1\text{ m}$", r"$10\text{ m}$", r"$100\text{ m}$", r"$0{,}1\text{ m}$"], 1, r"$\lambda = \frac{3\cdot 10^8}{30\cdot 10^6} = 10\text{ m}$."),
    ],
    "phys-11-kntt-bai-15": [
        _qz(r"Trong ống cộng hưởng cột khí 1 đầu hở – 1 đầu pít-tông, vị trí mặt pít-tông luôn là:", ["Bụng sóng", "Nút sóng", "Cực đại", "Không có sóng"], 1, r"Mặt pít-tông đóng vai trò vật cản cứng cố định $\implies$ nút sóng."),
        _qz(r"Hai vị trí cộng hưởng liên tiếp đo được là $15\text{ cm}$ và $45\text{ cm}$ với $f = 560\text{ Hz}$. Tốc độ âm đo được là:", [r"$336\text{ m/s}$", r"$168\text{ m/s}$", r"$340\text{ m/s}$", r"$672\text{ m/s}$"], 0, r"$\lambda = 2(0{,}45 - 0{,}15) = 0{,}6\text{ m} \implies v = 0{,}6\cdot 560 = 336\text{ m/s}$."),
        _qz(r"Nếu tốc độ truyền âm trong không khí tăng khi nhiệt độ tăng thì ở cùng tần số $f$, bước sóng $\lambda$:", ["Giảm", "Tăng", "Không đổi", "Bằng $0$"], 1, r"$\lambda = v/f$, $f$ không đổi nên $v$ tăng làm $\lambda$ tăng."),
    ],
    "phys-11-kntt-bai-16": [
        _qz(r"Nếu tăng đồng thời độ lớn hai điện tích lên $2$ lần và tăng khoảng cách lên $2$ lần thì lực Coulomb:", ["Tăng $4$ lần", "Tăng $2$ lần", "Không đổi", "Giảm $2$ lần"], 2, r"Tử số $|q_1q_2|$ tăng $4$ lần, mẫu số $r^2$ tăng $4$ lần $\implies F$ không đổi."),
        _qz(r"Đặt hai điện tích vào môi trường có hằng số điện môi $\varepsilon = 4$ (giữ nguyên $q_1, q_2, r$) thì lực điện:", ["Tăng $4$ lần", "Giảm $4$ lần", "Giảm $2$ lần", "Không đổi"], 1, r"$F = \frac{F_0}{\varepsilon}$ giảm đi $4$ lần."),
        _qz(r"Lực tương tác giữa hai điện tích điểm luôn có phương:", ["Vuông góc đoạn nối", "Trùng với đường thẳng nối hai điện tích", "Tiếp tuyến", "Bất kì"], 1, r"Lực tĩnh điện tác dụng dọc theo đường thẳng nối hai điện tích điểm."),
    ],
    "phys-11-kntt-bai-17": [
        _qz(r"Đơn vị chuẩn của cường độ điện trường $E$ là:", [r"$\text{N/m}$", r"$\text{V/m}$", r"$\text{J/C}$", r"$\text{C/m}^2$"], 1, r"Cường độ điện trường có đơn vị $\text{V/m}$ (hoặc $\text{N/C}$)."),
        _qz(r"Đặt điện tích thử $q < 0$ vào điện trường có vectơ $\vec{E}$ hướng sang phải. Lực điện tác dụng lên $q$ hướng:", ["Sang phải", "Sang trái", "Lên trên", "Xuống dưới"], 1, r"Với $q < 0$, $\vec{F} = q\vec{E}$ ngược hướng với $\vec{E}$."),
        _qz(r"Đặc điểm nào sau đây của đường sức điện là **sai**?", ["Các đường sức không cắt nhau", "Nơi trường mạnh vẽ mau hơn", "Đường sức điện trường tĩnh là đường cong kín", "Xuất phát từ điện tích dương"], 2, r"Đường sức điện trường tĩnh **không khép kín** (xuất phát ở dương hoặc vô cực, kết thúc ở âm hoặc vô cực)."),
    ],
    "phys-11-kntt-bai-18": [
        _qz(r"Công thức liên hệ cường độ điện trường đều giữa hai bản phẳng cách nhau $d$ có hiệu điện thế $U$ là:", [r"$E = U\cdot d$", "$E = U / d$", "$E = U / d^2$", "$E = d / U$"], 1, r"$E = U/d$ ($\text{V/m}$)."),
        _qz(r"Electron bay vào điện trường đều theo phương vuông góc với đường sức sẽ chuyển động theo quỹ đạo:", ["Đường thẳng đều", "Đường tròn", "Một nhánh Parabol hướng về bản dương", "Parabol hướng về bản âm"], 2, r"Electron âm bị hút về bản dương theo quỹ đạo tương tự ném ngang."),
        _qz(r"Nếu giữ nguyên hiệu điện thế $U$ giữa hai bản tụ và tăng khoảng cách $d$ lên $2$ lần thì $E$:", ["Tăng $2$ lần", "Giảm $2$ lần", "Không đổi", "Giảm $4$ lần"], 1, r"$E = U/d$ tỉ lệ nghịch với $d$."),
    ],
    "phys-11-kntt-bai-19": [
        _qz(r"Công của lực điện làm dịch chuyển điện tích giữa hai điểm $M, N$:", ["Phụ thuộc hình dạng đường đi", "Chỉ phụ thuộc vị trí điểm đầu $M$ và điểm cuối $N$", "Luôn dương", "Luôn bằng $0$"], 1, r"Trường tĩnh điện là trường thế nên công không phụ thuộc dạng đường đi."),
        _qz(r"Khi dịch chuyển điện tích theo một đường cong kín trong điện trường tĩnh thì công của lực điện bằng:", ["$qEd$", "Cực đại", "$0$", "$-qEd$"], 2, r"Điểm đầu trùng điểm cuối $\implies d = 0 \implies A = 0$."),
        _qz(r"Nếu dịch chuyển điện tích dương cùng chiều đường sức điện thì thế năng điện của nó:", ["Tăng lên", "Giảm đi", "Không đổi", "Bằng vô cực"], 1, r"$q > 0, d > 0 \implies A > 0$, mà $A_{MN} = W_M - W_N > 0 \implies W_N < W_M$."),
    ],
    "phys-11-kntt-bai-20": [
        _qz(r"Đi dọc theo một đường sức điện thì điện thế:", ["Tăng dần", "Giảm dần", "Không đổi", "Bằng $0$"], 1, r"Dọc chiều đường sức điện, điện thế giảm dần."),
        _qz(r"Hệ thức đúng giữa công $A_{MN}$, điện tích $q$ và hiệu điện thế $U_{MN}$ là:", ["$A_{MN} = U_{MN}/q$", r"$A_{MN} = q\cdot U_{MN}$", r"$U_{MN} = q\cdot A_{MN}$", "$A_{MN} = q^2 U_{MN}$"], 1, r"$U_{MN} = A_{MN}/q \implies A_{MN} = q\cdot U_{MN}$."),
        _qz(r"Đơn vị $1\text{ Vôn}$ ($1\text{ V}$) tương đương với:", [r"$1\text{ J}\cdot\text{C}$", r"$1\text{ J/C}$", r"$1\text{ N/C}$", r"$1\text{ C/J}$"], 1, r"$V = W/q \implies 1\text{ V} = 1\text{ J/C}$."),
    ],
    "phys-11-kntt-bai-21": [
        _qz(r"Năng lượng điện trường dự trữ trong tụ điện điện dung $C$ nạp hiệu điện thế $U$ là:", ["$W = C U^2$", r"$W = \frac{1}{2}C U^2$", r"$W = \frac{1}{2}C^2 U$", "$W = Q/U$"], 1, r"$W = \frac{1}{2}CU^2 = \frac{1}{2}QU$."),
        _qz(r"Hai tụ $C_1 = 3\;\mu\text{F}$ và $C_2 = 6\;\mu\text{F}$ ghép **nối tiếp** có điện dung tương đương bằng:", [r"$9\;\mu\text{F}$", r"$2\;\mu\text{F}$", r"$4{,}5\;\mu\text{F}$", r"$18\;\mu\text{F}$"], 1, r"$C_b = \frac{3\cdot 6}{3 + 6} = 2\;\mu\text{F}$."),
        _qz(r"Trên tụ điện có ghi $470\;\mu\text{F} - 16\text{ V}$. Con số $16\text{ V}$ có ý nghĩa là:", ["Hiệu điện thế bắt buộc", "Hiệu điện thế tối đa tụ chịu được an toàn", "Suất điện động của tụ", "Điện trở tụ"], 1, r"Đó là điện áp giới hạn đánh thủng $U_{\max}$ của tụ."),
    ],
    "phys-11-kntt-bai-22": [
        _qz(r"Hạt tải điện chủ yếu trong kim loại là:", ["Ion dương", "Ion âm", "Electron tự do", "Proton"], 2, r"Các electron tự do tách khỏi nguyên tử chuyển động trong mạng tinh thể ion dương."),
        _qz(r"Một viên pin $2000\text{ mAh}$ tương đương với điện lượng bao nhiêu Culông?", [r"$2000\text{ C}$", r"$7200\text{ C}$", r"$720\text{ C}$", r"$3600\text{ C}$"], 1, r"$2000 \cdot 3{,}6 = 7200\text{ C}$."),
        _qz(r"Khi mắc hai dây đồng có cùng dòng điện $I$, dây có tiết diện nhỏ hơn sẽ có tốc độ trôi $v$:", ["Nhỏ hơn", "Lớn hơn", "Bằng nhau", "Bằng $0$"], 1, r"$v = \frac{I}{S n |e|}$, $S$ nhỏ hơn thì $v$ lớn hơn."),
    ],
    "phys-11-kntt-bai-23": [
        _qz(r"Nguyên nhân chính gây ra điện trở của kim loại là:", ["Electron đứng yên", "Sự va chạm của electron tự do với các ion dương mạng tinh thể dao động nhiệt", "Dây dẫn quá dài", "Không có điện trường"], 1, r"Khi nhiệt độ tăng, ion dao động mạnh làm cản trở chuyển động trôi nhiều hơn."),
        _qz(r"Khi nhiệt độ tăng, điện trở của nhiệt điện trở NTC biến đổi như thế nào?", ["Tăng mạnh", "Giảm mạnh", "Không đổi", "Bằng $0$"], 1, r"NTC (Negative Temperature Coefficient) giảm điện trở khi nhiệt độ tăng."),
        _qz(r"Đặt hiệu điện thế $U = 12\text{ V}$ vào điện trở $R = 24\;\Omega$. Cường độ dòng điện là:", [r"$2\text{ A}$", r"$0{,}5\text{ A}$", r"$288\text{ A}$", r"$12\text{ A}$"], 1, r"$I = U/R = 12/24 = 0{,}5\text{ A}$."),
    ],
    "phys-11-kntt-bai-24": [
        _qz(r"Đoản mạch nguồn điện $(\xi, r)$ xảy ra khi điện trở mạch ngoài $R_N \approx 0$. Lúc đó dòng điện bằng:", [r"$0$", r"$\xi / r$", r"$r / \xi$", r"$\xi \cdot r$"], 1, r"$I_{\text{ngắn}} = \frac{\xi}{0 + r} = \frac{\xi}{r}$ tăng rất lớn."),
        _qz(r"Khi giảm điện trở mạch ngoài $R_N$ của một nguồn điện thực tế thì hiệu điện thế hai cực nguồn $U_N$:", ["Tăng lên", "Giảm xuống", "Không đổi", r"Luôn bằng $\xi$"], 1, r"$R_N$ giảm $\implies I$ tăng $\implies U_N = \xi - Ir$ giảm đi."),
        _qz(r"Suất điện động $\xi$ của nguồn điện được định nghĩa bằng thương số:", [r"Công lực lạ chia điện lượng dịch chuyển: $A/q$", r"$q/A$", r"$I\cdot r$", r"$U_N / I$"], 0, r"$\xi = A/q$, đặc trưng khả năng thực hiện công của nguồn."),
    ],
    "phys-11-kntt-bai-25": [
        _qz(r"$1$ số điện trên công tơ gia đình ($1\text{ kW.h}$) tương ứng với năng lượng:", [r"$3{,}6\cdot 10^3\text{ J}$", r"$3{,}6\cdot 10^6\text{ J}$", r"$1000\text{ J}$", r"$36\,000\text{ J}$"], 1, r"$1\text{ kW.h} = 1000\text{ W} \cdot 3600\text{ s} = 3{,}6\cdot 10^6\text{ J}$."),
        _qz(r"Với nguồn $(\xi, r)$, công suất tiêu thụ trên mạch ngoài $R_N$ đạt cực đại khi:", ["$R_N = 0$", "$R_N = r$", "$R_N = 2r$", r"$R_N \to \infty$"], 1, r"Theo bất đẳng thức Cô-si, $P_N = \frac{\xi^2 R_N}{(R_N+r)^2}$ đạt max tại $R_N = r$."),
        _qz(r"Công thức tính nhiệt lượng tỏa ra trên điện trở $R$ trong thời gian $t$ (Định luật Joule–Lenz) là:", ["$Q = I R t$", "$Q = I^2 R t$", "$Q = U I / t$", "$Q = U R t$"], 1, r"$Q = I^2 R t$."),
    ],
    "phys-11-kntt-bai-26": [
        _qz(r"Trong đồ thị thực hành $U = \xi - Ir$, giao điểm của đường thẳng với trục tung ($I = 0$) cho biết:", ["Điện trở trong $r$", r"Suất điện động $\xi$", "Dòng đoản mạch", "Công suất nguồn"], 1, r"Khi $I = 0$ thì $U = \xi$."),
        _qz(r"Vì sao không thể dùng đồng hồ Ôm kế chạm trực tiếp hai cực của viên pin còn điện để đo $r$?", ["Vì pin không có điện trở", "Vì dòng điện từ pin gây sai lệch và có thể làm hỏng mạch Ôm kế", "Vì Ôm kế chỉ đo được tụ điện", "Vì điện trở pin quá lớn"], 1, r"Pin là nguồn chủ động phát dòng nên làm sai lệch cầu đo điện trở của Ôm kế."),
        _qz(r"So với pin mới, đường đồ thị $U(I)$ của viên pin cũ sắp cạn có đặc điểm:", ["Nằm ngang", "Dốc xuống gắt hơn rõ rệt do $r$ tăng mạnh", "Không cắt trục tung", "Nằm cao hơn hẳn"], 1, r"Hệ số góc là $-r$; pin cũ có $r$ tăng mạnh nên đường dốc gắt hơn."),
    ],
}


def apply_all_phys11_enrichment(lessons: List[Dict[str, Any]]) -> None:
    """Enrich all 26 Physics 11 (GDPT 2018) lessons with diagrams, worked examples, extra exercises & quizzes."""
    for lesson in lessons:
        lid = lesson.get("id", "")
        if lid in THEORY_VISUAL_APPEND_11:
            lesson["theory_markdown"] = lesson["theory_markdown"].rstrip() + THEORY_VISUAL_APPEND_11[lid]
        if lid in EXTRA_EXERCISES_11:
            existing_ex = lesson.setdefault("exercises", [])
            existing_ex.extend(EXTRA_EXERCISES_11[lid])
        if lid in EXTRA_QUIZZES_11:
            existing_q = lesson.setdefault("quiz", [])
            existing_q.extend(EXTRA_QUIZZES_11[lid])
