"""
Mở rộng hình ảnh minh họa, ví dụ giải mẫu có gợi ý -> lời giải chi tiết,
bài tập tự luận và ngân hàng câu hỏi trắc nghiệm cho toàn bộ 32 bài Vật lí
lớp 10 (KNTT, CTST, CD), lớp 11 (CTST, CD) và lớp 12 (KNTT, CTST, CD).
"""
from typing import Any, Dict, List

from .curriculum_physics_extra import _ex, _qz

THEORY_VISUAL_APPEND_10_12: Dict[str, str] = {
    "phys-10-kntt-1": r"""

---

### IV. Hình ảnh & Ví dụ minh họa Rơi tự do & Chuyển động biến đổi đều
![Đồ thị vận tốc - thời gian v(t) và quãng đường rơi tự do](/uploads/phys_diag/l10_roi_tu_do.svg)

> **Ví dụ minh họa:** Một hòn đá được thả rơi tự do không vận tốc đầu từ độ cao $h = 45\text{ m}$ ($g = 10\text{ m/s}^2$). Tính thời gian rơi đến khi chạm đất và vận tốc ngay trước khi chạm đất.
> - **Gợi ý:** Dùng công thức quãng đường rơi tự do $h = \frac{1}{2}gt^2$ để tìm $t$, sau đó tính $v = gt$.
> - **Lời giải chi tiết:** Thời gian rơi $t = \sqrt{\frac{2h}{g}} = \sqrt{\frac{2\cdot 45}{10}} = 3\text{ s}$. Vận tốc chạm đất $v = g t = 10\cdot 3 = 30\text{ m/s}$.
""",
    "phys-10-kntt-2": r"""

---

### IV. Hình ảnh & Ví dụ minh họa Chuyển động ném ngang & Ném xiên
![Quỹ đạo parabol và phân tích vận tốc chuyển động ném xiên](/uploads/phys_diag/l10_nem_xien.svg)

> **Ví dụ minh họa:** Một vật được ném ngang từ độ cao $h = 20\text{ m}$ với vận tốc ban đầu $v_0 = 15\text{ m/s}$ ($g = 10\text{ m/s}^2$). Tính thời gian bay và tầm ném xa $L$.
> - **Gợi ý:** Phân tích chuyển động theo trục $Oy$ (rơi tự do: $h = \frac{1}{2}gt^2$) và trục $Ox$ (thẳng đều: $L = v_0 t$).
> - **Lời giải chi tiết:** Thời gian chạm đất $t = \sqrt{\frac{2h}{g}} = \sqrt{\frac{40}{10}} = 2\text{ s}$. Tầm xa $L = v_0 t = 15 \cdot 2 = 30\text{ m}$.
""",
    "phys-10-kntt-3": r"""

---

### IV. Hình ảnh & Ví dụ minh họa Định luật Newton & Ma sát
![Phân tích lực tác dụng lên vật chuyển động trên mặt phẳng ngang và nghiêng](/uploads/phys_diag/l10_luc_newton.svg)

> **Ví dụ minh họa:** Một ô tô khối lượng $m = 1{,}2\text{ tấn}$ bắt đầu khởi hành nhanh dần đều dưới tác dụng của lực phát động $F = 3000\text{ N}$, lực cản tổng cộng $F_c = 600\text{ N}$. Tính gia tốc và vận tốc sau $10\text{ s}$.
> - **Gợi ý:** Đổi $m = 1200\text{ kg}$, tính hợp lực $F_{\text{hl}} = F - F_c$ rồi suy ra $a = F_{\text{hl}}/m$.
> - **Lời giải chi tiết:** $a = \frac{3000 - 600}{1200} = 2\text{ m/s}^2$. Sau $10\text{ s}$: $v = v_0 + at = 0 + 2\cdot 10 = 20\text{ m/s}$ ($72\text{ km/h}$).
""",
    "phys-10-kntt-4": r"""

---

### IV. Hình ảnh & Ví dụ minh họa Cơ năng & Định luật bảo toàn
![Chuyển hóa giữa động năng và thế năng khi vật trượt trên máng nghiêng](/uploads/phys_diag/l10_co_nang.svg)

> **Ví dụ minh họa:** Từ độ cao $h = 5\text{ m}$ so với mặt đất, ném một vật nhỏ thẳng đứng xuống dưới với vận tốc $v_0 = 10\text{ m/s}$ ($g = 10\text{ m/s}^2$, bỏ qua sức cản). Tính vận tốc vật khi chạm đất.
> - **Gợi ý:** Chọn mốc thế năng tại mặt đất. Áp dụng bảo toàn cơ năng: $\frac{1}{2}mv_0^2 + mgh = \frac{1}{2}mv^2$.
> - **Lời giải chi tiết:** Rút gọn $m$: $v = \sqrt{v_0^2 + 2gh} = \sqrt{10^2 + 2\cdot 10\cdot 5} = \sqrt{200} = 10\sqrt{2} \approx 14{,}14\text{ m/s}$.
""",
    "phys-10-ctst-1": r"""

---

### IV. Hình ảnh & Ví dụ minh họa Đồ thị d-t và v-t
![Đồ thị vận tốc - thời gian và mối liên hệ diện tích với độ dịch chuyển](/uploads/phys_diag/l10_roi_tu_do.svg)

> **Ví dụ minh họa:** Một xe đạp chuyển động thẳng nhanh dần đều từ trạng thái đứng yên, sau $8\text{ s}$ đạt tốc độ $12\text{ m/s}$. Tính gia tốc và độ dịch chuyển của xe trong $8\text{ s}$ đó từ đồ thị $v - t$.
> - **Gợi ý:** Gia tốc là độ dốc đường thẳng $v(t)$: $a = \frac{\Delta v}{\Delta t}$; độ dịch chuyển bằng diện tích tam giác dưới đồ thị $v - t$.
> - **Lời giải chi tiết:** Gia tốc $a = \frac{12 - 0}{8} = 1{,}5\text{ m/s}^2$. Độ dịch chuyển $d = \frac{1}{2}\cdot 8 \cdot 12 = 48\text{ m}$.
""",
    "phys-10-ctst-2": r"""

---

### IV. Hình ảnh & Ví dụ minh họa Chuyển động ném trên các hành tinh
![Quỹ đạo chuyển động ném xiên và các đại lượng tầm cao, tầm xa](/uploads/phys_diag/l10_nem_xien.svg)

> **Ví dụ minh họa:** Một viên bi được bắn xiên góc $\alpha = 30^\circ$ so với phương ngang với $v_0 = 20\text{ m/s}$. So sánh tầm xa trên Trái Đất ($g_1 = 10\text{ m/s}^2$) và trên Mặt Trăng ($g_2 = 1{,}6\text{ m/s}^2$).
> - **Gợi ý:** Áp dụng công thức tầm xa ném xiên từ mặt đất: $L = \frac{v_0^2 \sin(2\alpha)}{g}$.
> - **Lời giải chi tiết:** Trên Trái Đất: $L_1 = \frac{400\sin 60^\circ}{10} \approx 34{,}64\text{ m}$. Trên Mặt Trăng: $L_2 = \frac{400\sin 60^\circ}{1{,}6} \approx 216{,}5\text{ m}$ (xa gấp $6{,}25$ lần do trọng lực nhỏ hơn).
""",
    "phys-10-ctst-3": r"""

---

### IV. Hình ảnh & Ví dụ minh họa Định luật Hooke & Áp suất chất lỏng
![Sơ đồ lực đàn hồi lò xo và áp suất chất lỏng theo độ sâu](/uploads/phys_diag/l10_luc_newton.svg)

> **Ví dụ minh họa:** Một lò xo có chiều dài tự nhiên $l_0 = 20\text{ cm}$, độ cứng $k = 100\text{ N/m}$. Khi treo thẳng đứng quả nặng $m = 500\text{ g}$ ($g = 10\text{ m/s}^2$), tính chiều dài lò xo lúc cân bằng.
> - **Gợi ý:** Ở VTCB, lực đàn hồi cân bằng trọng lực: $k\Delta l = mg$.
> - **Lời giải chi tiết:** $\Delta l = \frac{0{,}5 \cdot 10}{100} = 0{,}05\text{ m} = 5\text{ cm}$. Chiều dài khi cân bằng $l = l_0 + \Delta l = 20 + 5 = 25\text{ cm}$.
""",
    "phys-10-ctst-4": r"""

---

### IV. Hình ảnh & Ví dụ minh họa Chuyển động tròn đều & Lực hướng tâm
![Vectơ vận tốc tiếp tuyến, lực hướng tâm và mômen lực quay](/uploads/phys_diag/l10_moment_tron.svg)

> **Ví dụ minh họa:** Một vệ tinh nhân tạo chuyển động tròn đều quanh Trái Đất ở độ cao sao cho bán kính quỹ đạo $R = 7000\text{ km}$ với tốc độ dài $v = 7{,}5\text{ km/s}$. Tính gia tốc hướng tâm của vệ tinh.
> - **Gợi ý:** Đổi $R = 7\cdot 10^6\text{ m}$, $v = 7500\text{ m/s}$ và dùng $a_{\text{ht}} = \frac{v^2}{R}$.
> - **Lời giải chi tiết:** $a_{\text{ht}} = \frac{7500^2}{7\cdot 10^6} \approx 8{,}04\text{ m/s}^2$.
""",
    "phys-10-cd-1": r"""

---

### IV. Hình ảnh & Ví dụ minh họa Tốc độ, Vận tốc & Chuyển động ném
![Phân tích vận tốc theo hai trục và quỹ đạo parabol khi ném vật](/uploads/phys_diag/l10_nem_xien.svg)

> **Ví dụ minh họa:** Một vật được ném xiên góc $45^\circ$ với tốc độ đầu $v_0 = 10\sqrt{2}\text{ m/s}$ ($g = 10\text{ m/s}^2$). Tính độ cao cực đại $H$ vật đạt được.
> - **Gợi ý:** Tách thành phần vận tốc ban đầu theo phương thẳng đứng $v_{0y} = v_0\sin 45^\circ$, rồi dùng $H = \frac{v_{0y}^2}{2g}$.
> - **Lời giải chi tiết:** $v_{0y} = 10\sqrt{2}\cdot \frac{\sqrt{2}}{2} = 10\text{ m/s}$. Độ cao cực đại $H = \frac{10^2}{2\cdot 10} = 5\text{ m}$.
""",
    "phys-10-cd-2": r"""

---

### IV. Hình ảnh & Ví dụ minh họa Tổng hợp lực & Quy tắc Moment
![Sơ đồ cánh tay đòn d và quy tắc moment cân bằng vật rắn có trục quay](/uploads/phys_diag/l10_moment_tron.svg)

> **Ví dụ minh họa:** Một thanh chắn đường dài $l = 8\text{ m}$ trọng lượng $P = 200\text{ N}$ có trọng tâm cách đầu trái $2\text{ m}$, trục quay đặt cách đầu trái $3\text{ m}$. Cần tác dụng lực thẳng đứng xuống ở đầu trái một lực $F$ bằng bao nhiêu để giữ thanh nằm ngang?
> - **Gợi ý:** Cánh tay đòn của $P$ là $d_P = 3 - 2 = 1\text{ m}$, của $F$ là $d_F = 3\text{ m}$. Cân bằng moment: $F\cdot d_F = P\cdot d_P$.
> - **Lời giải chi tiết:** $F \cdot 3 = 200 \cdot 1 \implies F = \frac{200}{3} \approx 66{,}7\text{ N}$.
""",
    "phys-10-cd-3": r"""

---

### IV. Hình ảnh & Ví dụ minh họa Công, Công suất & Hiệu suất
![Chuyển hóa năng lượng cơ học trên máng nghiêng có chiều cao h](/uploads/phys_diag/l10_co_nang.svg)

> **Ví dụ minh họa:** Một máy bơm đưa $600\text{ lít}$ nước lên cao $10\text{ m}$ trong $1\text{ phút}$ ($g = 10\text{ m/s}^2$, khối lượng riêng nước $1000\text{ kg/m}^3$). Biết hiệu suất máy bơm đạt $80\%$, tính công suất tiêu thụ điện của máy.
> - **Gợi ý:** Công có ích $A_i = mgh$ ($600\text{ lít} = 600\text{ kg}$). Từ công suất có ích $P_i = A_i / t$, suy ra $P_{\text{tp}} = P_i / H$.
> - **Lời giải chi tiết:** $A_i = 600\cdot 10\cdot 10 = 60\,000\text{ J} \implies P_i = \frac{60\,000}{60} = 1000\text{ W}$. Công suất toàn phần $P_{\text{tp}} = \frac{1000}{0{,}8} = 1250\text{ W}$.
""",
    "phys-10-cd-4": r"""

---

### IV. Hình ảnh & Ví dụ minh họa Động lượng & Va chạm
![Sơ đồ bảo toàn động lượng trước và sau va chạm hai vật](/uploads/phys_diag/l10_dong_luong.svg)

> **Ví dụ minh họa:** Một xe đẩy khối lượng $m_1 = 2\text{ kg}$ chuyển động tốc độ $v_1 = 3\text{ m/s}$ đến va chạm mềm và dính chặt vào xe $m_2 = 1\text{ kg}$ đang đứng yên trên sàn không ma sát. Tính vận tốc chung sau va chạm.
> - **Gợi ý:** Áp dụng bảo toàn động lượng trong va chạm mềm: $m_1 v_1 + 0 = (m_1 + m_2)V$.
> - **Lời giải chi tiết:** $2\cdot 3 = (2 + 1)V \implies V = \frac{6}{3} = 2\text{ m/s}$.
""",
    "phys-11-ctst-1": r"""

---

### IV. Hình ảnh & Ví dụ minh họa Năng lượng dao động & Dao động tắt dần
![Đồ thị động năng, thế năng và đường cong tắt dần - cộng hưởng](/uploads/phys_diag/bai5_conang.svg)

> **Ví dụ minh họa:** Con lắc lò xo có $k = 100\text{ N/m}$, $m = 250\text{ g}$ dao động với biên độ $A = 8\text{ cm}$. Tìm vị trí mà tại đó thế năng bằng $3$ lần động năng.
> - **Gợi ý:** Dùng $W_t + W_{\text{đ}} = W$ với $W_t = 3W_{\text{đ}} \implies W_t = \frac{3}{4}W \iff \frac{1}{2}kx^2 = \frac{3}{4}\cdot\frac{1}{2}kA^2$.
> - **Lời giải chi tiết:** $x^2 = \frac{3}{4}A^2 \implies x = \pm \frac{A\sqrt{3}}{2} = \pm 4\sqrt{3}\text{ cm} \approx \pm 6{,}93\text{ cm}$.
""",
    "phys-11-ctst-2": r"""

---

### IV. Hình ảnh & Ví dụ minh họa Giao thoa Young & Sóng dừng
![Hình ảnh sóng dừng hai đầu cố định và một đầu tự do](/uploads/phys_diag/bai13_songdung.svg)

> **Ví dụ minh họa:** Trong thí nghiệm Young với $a = 1\text{ mm}$, $D = 2\text{ m}$, ánh sáng đơn sắc có bước sóng $\lambda = 0{,}6\;\mu\text{m}$. Tính khoảng vân $i$ và vị trí vân sáng bậc $4$.
> - **Gợi ý:** Áp dụng $i = \frac{\lambda D}{a}$ và $x_{s4} = 4i$.
> - **Lời giải chi tiết:** $i = \frac{0{,}6\cdot 10^{-6}\cdot 2}{1\cdot 10^{-3}} = 1{,}2\cdot 10^{-3}\text{ m} = 1{,}2\text{ mm}$. Vân sáng bậc $4$ cách vân trung tâm $x_{s4} = 4\cdot 1{,}2 = 4{,}8\text{ mm}$.
""",
    "phys-11-ctst-3": r"""

---

### IV. Hình ảnh & Ví dụ minh họa Công lực điện, Điện thế & Tụ điện
![Điện thế giảm dọc đường sức và mối liên hệ U = E.d](/uploads/phys_diag/bai20_dienthe.svg)

> **Ví dụ minh họa:** Hai bản tụ điện phẳng song song cách nhau $d = 2\text{ cm}$, điện dung $C = 5\;\mu\text{F}$, được tích điện đến hiệu điện thế $U = 12\text{ V}$. Tính cường độ điện trường trong lòng tụ và năng lượng tụ tích trữ.
> - **Gợi ý:** Dùng $E = \frac{U}{d}$ (đổi $d = 0{,}02\text{ m}$) và $W = \frac{1}{2}CU^2$ (đổi $C = 5\cdot 10^{-6}\text{ F}$).
> - **Lời giải chi tiết:** $E = \frac{12}{0{,}02} = 600\text{ V/m}$. Năng lượng điện trường $W = \frac{1}{2}\cdot 5\cdot 10^{-6}\cdot 12^2 = 3{,}6\cdot 10^{-4}\text{ J}$.
""",
    "phys-11-ctst-4": r"""

---

### IV. Hình ảnh & Ví dụ minh họa Điện trở, Đường V-A & Công suất điện
![Đồ thị công suất mạch ngoài P(R_N) đạt cực đại tại R_N = r](/uploads/phys_diag/bai25_congsuat.svg)

> **Ví dụ minh họa:** Một bếp điện có điện trở $R = 44\;\Omega$ hoạt động ở hiệu điện thế $U = 220\text{ V}$ trong $15\text{ phút}$. Tính cường độ dòng điện, công suất tỏa nhiệt và điện năng tiêu thụ.
> - **Gợi ý:** Áp dụng $I = U/R$, $P = U I$ và $A = P\cdot t$ (đổi $15\text{ phút} = 900\text{ s}$).
> - **Lời giải chi tiết:** $I = \frac{220}{44} = 5\text{ A}$; công suất $P = 220\cdot 5 = 1100\text{ W} = 1{,}1\text{ kW}$; điện năng tiêu thụ $A = 1100\cdot 900 = 990\,000\text{ J} = 0{,}275\text{ kW.h}$.
""",
    "phys-11-cd-1": r"""

---

### IV. Hình ảnh & Ví dụ minh họa Dao động điều hòa & Năng lượng
![Đồ thị năng lượng dao động điều hòa Wd và Wt theo li độ x](/uploads/phys_diag/bai5_conang.svg)

> **Ví dụ minh họa:** Vật dao động điều hòa với phương trình $x = 5\cos\left(4\pi t + \frac{\pi}{3}\right)\text{ (cm)}$. Tính chu kì $T$, tốc độ cực đại $v_{\max}$ và gia tốc cực đại $a_{\max}$.
> - **Gợi ý:** Đọc trực tiếp $A = 5\text{ cm}$, $\omega = 4\pi\text{ rad/s}$ từ phương trình.
> - **Lời giải chi tiết:** $T = \frac{2\pi}{4\pi} = 0{,}5\text{ s}$; $v_{\max} = \omega A = 4\pi \cdot 5 = 20\pi \approx 62{,}8\text{ cm/s}$; $a_{\max} = \omega^2 A = (4\pi)^2\cdot 5 = 80\pi^2 \approx 789{,}6\text{ cm/s}^2$.
""",
    "phys-11-cd-2": r"""

---

### IV. Hình ảnh & Ví dụ minh họa Sóng ngang, Sóng dọc & Cường độ sóng
![Sơ đồ phân biệt sóng ngang, sóng dọc và cường độ sóng cầu](/uploads/phys_diag/bai9_songngang_doc.svg)

> **Ví dụ minh họa:** Một sợi dây đàn hồi truyền sóng ngang có tần số $f = 25\text{ Hz}$. Hai điểm gần nhau nhất trên cùng phương truyền sóng dao động ngược pha cách nhau $4\text{ cm}$. Tính tốc độ truyền sóng trên dây.
> - **Gợi ý:** Hai điểm gần nhất dao động ngược pha cách nhau $\frac{\lambda}{2} = 4\text{ cm} \implies \lambda = 8\text{ cm}$.
> - **Lời giải chi tiết:** Bước sóng $\lambda = 8\text{ cm} = 0{,}08\text{ m}$. Tốc độ truyền sóng $v = \lambda f = 0{,}08\cdot 25 = 2\text{ m/s}$.
""",
    "phys-11-cd-3": r"""

---

### IV. Hình ảnh & Ví dụ minh họa Tương tác tĩnh điện & Đường sức điện
![Minh họa đường sức điện, điện thế giảm dọc đường sức và công lực điện](/uploads/phys_diag/bai20_dienthe.svg)

> **Ví dụ minh họa:** Đặt hai điện tích $q_1 = +4\cdot 10^{-8}\text{ C}$ và $q_2 = -9\cdot 10^{-8}\text{ C}$ cách nhau $r = 30\text{ cm}$ trong không khí ($\varepsilon = 1$). Tính lực tương tác Coulomb giữa chúng.
> - **Gợi ý:** Đổi $r = 0{,}3\text{ m}$, áp dụng $F = \frac{k|q_1 q_2|}{\varepsilon r^2}$ với $k = 9\cdot 10^9\text{ N}\cdot\text{m}^2/\text{C}^2$.
> - **Lời giải chi tiết:** $F = \frac{9\cdot 10^9 \cdot 4\cdot 10^{-8} \cdot 9\cdot 10^{-8}}{0{,}3^2} = \frac{3{,}24\cdot 10^{-5}}{0{,}09} = 3{,}6\cdot 10^{-4}\text{ N}$ (lực hút).
""",
    "phys-11-cd-4": r"""

---

### IV. Hình ảnh & Ví dụ minh họa Định luật Ohm toàn mạch & Joule-Lenz
![Sơ đồ mạch kín gồm nguồn điện (xi, r) và điện trở ngoài R_N](/uploads/phys_diag/bai24_nguondien_om.svg)

> **Ví dụ minh họa:** Nguồn điện có suất điện động $\xi = 9\text{ V}$, điện trở trong $r = 1\;\Omega$ mắc vào điện trở ngoài $R = 8\;\Omega$. Tính cường độ dòng điện, hiệu điện thế hai đầu nguồn và nhiệt lượng tỏa ra trên $R$ trong $1\text{ phút}$.
> - **Gợi ý:** Dùng định luật Ohm toàn mạch $I = \frac{\xi}{R + r}$, $U_N = I R$ và $Q = I^2 R t$.
> - **Lời giải chi tiết:** $I = \frac{9}{8 + 1} = 1\text{ A}$; $U_N = 1\cdot 8 = 8\text{ V}$; nhiệt lượng $Q = 1^2 \cdot 8 \cdot 60 = 480\text{ J}$.
""",
    "phys-12-kntt-1": r"""

---

### IV. Hình ảnh & Ví dụ minh họa Định luật I Nhiệt động lực học
![Sơ đồ quy ước dấu nhiệt lượng Q, công A và độ biến thiên nội năng dU](/uploads/phys_diag/l12_ndlh.svg)

> **Ví dụ minh họa:** Đun nóng hoàn toàn $0{,}5\text{ kg}$ nước từ $20^\circ\text{C}$ lên $100^\circ\text{C}$ ($c = 4200\text{ J/kg}\cdot\text{K}$), đồng thời làm hóa hơi hoàn toàn $50\text{ g}$ nước ở $100^\circ\text{C}$ ($L = 2{,}26\cdot 10^6\text{ J/kg}$). Tính tổng nhiệt lượng cần cung cấp.
> - **Gợi ý:** Tổng nhiệt lượng $Q = m_{\text{nước}} c \Delta T + m_{\text{hơi}} L$ ($50\text{ g} = 0{,}05\text{ kg}$).
> - **Lời giải chi tiết:** $Q_1 = 0{,}5\cdot 4200\cdot 80 = 168\,000\text{ J}$; $Q_2 = 0{,}05\cdot 2{,}26\cdot 10^6 = 113\,000\text{ J}$. Tổng cộng $Q = 281\,000\text{ J} = 281\text{ kJ}$.
""",
    "phys-12-kntt-2": r"""

---

### IV. Hình ảnh & Ví dụ minh họa Đường đẳng nhiệt & Khí lí tưởng
![Đồ thị đẳng nhiệt p-V (hypebol) và phương trình trạng thái khí lí tưởng](/uploads/phys_diag/l12_khi_li_tuong.svg)

> **Ví dụ minh họa:** Một bình chứa $10\text{ lít}$ khí lí tưởng ở nhiệt độ $27^\circ\text{C}$ và áp suất $2\text{ atm}$. Nung nóng đẳng tích bình khí lên đến $177^\circ\text{C}$, tính áp suất mới trong bình.
> - **Gợi ý:** Đổi nhiệt độ sang thang Kelvin ($T = t^\circ\text{C} + 273$) và dùng $\frac{p_1}{T_1} = \frac{p_2}{T_2}$.
> - **Lời giải chi tiết:** $T_1 = 300\text{ K}$, $T_2 = 450\text{ K}$. Suy ra $p_2 = p_1\frac{T_2}{T_1} = 2\cdot \frac{450}{300} = 3\text{ atm}$.
""",
    "phys-12-kntt-3": r"""

---

### IV. Hình ảnh & Ví dụ minh họa Cảm ứng điện từ & Máy phát điện
![Sơ đồ từ thông qua khung dây và hiện tượng cảm ứng điện từ](/uploads/phys_diag/l12_cam_ung_dt.svg)

> **Ví dụ minh họa:** Một khung dây phẳng diện tích $S = 200\text{ cm}^2$ có $N = 100$ vòng đặt vuông góc với từ trường đều $B = 0{,}5\text{ T}$. Trong thời gian $\Delta t = 0{,}1\text{ s}$, cảm ứng từ giảm đều về $0$. Tính độ lớn suất điện động cảm ứng xuất hiện trong khung.
> - **Gợi ý:** Đổi $S = 0{,}02\text{ m}^2$, tính độ biến thiên từ thông $\Delta\Phi = N S \Delta B$ và $|e_c| = \frac{|\Delta\Phi|}{\Delta t}$.
> - **Lời giải chi tiết:** $|\Delta\Phi| = 100\cdot 0{,}02 \cdot 0{,}5 = 1\text{ Wb}$. Suất điện động cảm ứng $|e_c| = \frac{1}{0{,}1} = 10\text{ V}$.
""",
    "phys-12-kntt-4": r"""

---

### IV. Hình ảnh & Ví dụ minh họa Năng lượng liên kết & Phóng xạ
![Đồ thị suy giảm số hạt nhân theo chu kì bán rã T và độ hụt khối](/uploads/phys_diag/l12_hat_nhan.svg)

> **Ví dụ minh họa:** Chất phóng xạ Iốt ${}^{131}_{53}\text{I}$ có chu kì bán rã $T = 8\text{ ngày}$. Ban đầu có $100\text{ g}$ chất phóng xạ này, hỏi sau $24\text{ ngày}$ khối lượng Iốt còn lại là bao nhiêu gam?
> - **Gợi ý:** Xác định số chu kì bán rã $n = t / T$, rồi tính $m = m_0 \cdot 2^{-n}$.
> - **Lời giải chi tiết:** $n = \frac{24}{8} = 3$ chu kì. Khối lượng còn lại $m = 100 \cdot 2^{-3} = \frac{100}{8} = 12{,}5\text{ g}$ (đã phân rã $87{,}5\text{ g}$).
""",
    "phys-12-ctst-1": r"""

---

### IV. Hình ảnh & Ví dụ minh họa Động học phân tử & Nội năng
![Sơ đồ cân bằng nhiệt và biến thiên nội năng dU = A + Q](/uploads/phys_diag/l12_ndlh.svg)

> **Ví dụ minh họa:** Trong một xi-lanh kín, người ta nén khí thực hiện công $A = +300\text{ J}$ lên khối khí, đồng thời khối khí truyền ra môi trường ngoài một nhiệt lượng $120\text{ J}$. Tính độ biến thiên nội năng $\Delta U$ của khí.
> - **Gợi ý:** Nhận công $A > 0$, tỏa nhiệt $Q < 0$. Áp dụng $\Delta U = A + Q$.
> - **Lời giải chi tiết:** $A = +300\text{ J}$, $Q = -120\text{ J} \implies \Delta U = 300 - 120 = +180\text{ J}$ (nội năng tăng thêm $180\text{ J}$).
""",
    "phys-12-ctst-2": r"""

---

### IV. Hình ảnh & Ví dụ minh họa Áp suất khí & Đường đẳng nhiệt
![Đồ thị đẳng nhiệt và biến đổi trạng thái khí lí tưởng](/uploads/phys_diag/l12_khi_li_tuong.svg)

> **Ví dụ minh họa:** Động năng tịnh tiến trung bình của phân tử khí lí tưởng ở $27^\circ\text{C}$ là bao nhiêu eV? Cho hằng số Boltzmann $k_B = 1{,}38\cdot 10^{-23}\text{ J/K}$ và $1\text{ eV} = 1{,}6\cdot 10^{-19}\text{ J}$.
> - **Gợi ý:** Đổi $T = 27 + 273 = 300\text{ K}$, tính $E_{\text{đ}} = \frac{3}{2}k_B T$ theo đơn vị Jun rồi chia $1{,}6\cdot 10^{-19}$.
> - **Lời giải chi tiết:** $E_{\text{đ}} = 1{,}5 \cdot 1{,}38\cdot 10^{-23} \cdot 300 = 6{,}21\cdot 10^{-21}\text{ J} \approx 0{,}0388\text{ eV}$.
""",
    "phys-12-ctst-3": r"""

---

### IV. Hình ảnh & Ví dụ minh họa Cảm ứng điện từ & Sóng điện từ
![Sơ đồ định luật Faraday và dòng điện cảm ứng trong khung dây](/uploads/phys_diag/l12_cam_ung_dt.svg)

> **Ví dụ minh họa:** Một máy biến áp lí tưởng có cuộn sơ cấp $N_1 = 1000\text{ vòng}$ nối vào điện áp xoay chiều $U_1 = 220\text{ V}$. Muốn điện áp thứ cấp là $U_2 = 11\text{ V}$ để cấp cho đèn tín hiệu thì cuộn thứ cấp phải quấn bao nhiêu vòng?
> - **Gợi ý:** Dùng công thức máy biến áp lí tưởng: $\frac{U_1}{U_2} = \frac{N_1}{N_2}$.
> - **Lời giải chi tiết:** $N_2 = N_1\frac{U_2}{U_1} = 1000\cdot \frac{11}{220} = 50\text{ vòng}$.
""",
    "phys-12-ctst-4": r"""

---

### IV. Hình ảnh & Ví dụ minh họa Phóng xạ & An toàn bức xạ
![Đồ thị chu kì bán rã phóng xạ và năng lượng hạt nhân](/uploads/phys_diag/l12_hat_nhan.svg)

> **Ví dụ minh họa:** Một nguồn phóng xạ có độ phóng xạ ban đầu $H_0 = 8\cdot 10^6\text{ Bq}$ và chu kì bán rã $T = 12\text{ giờ}$. Hỏi sau $36\text{ giờ}$, độ phóng xạ của nguồn còn lại là bao nhiêu?
> - **Gợi ý:** Tính số chu kì $n = 36/12 = 3$ và áp dụng $H = H_0 \cdot 2^{-t/T}$.
> - **Lời giải chi tiết:** $H = 8\cdot 10^6 \cdot 2^{-3} = 1{,}0\cdot 10^6\text{ Bq}$.
""",
    "phys-12-cd-1": r"""

---

### IV. Hình ảnh & Ví dụ minh họa Thang nhiệt Kelvin & Định luật I NĐLH
![Nguyên lí I Nhiệt động lực học và bảo toàn năng lượng nhiệt](/uploads/phys_diag/l12_ndlh.svg)

> **Ví dụ minh họa:** Một khối khí nhận nhiệt lượng $Q = 450\text{ J}$ để nở ra và thực hiện một công đẩy pít-tông có độ lớn $200\text{ J}$. Tính độ biến thiên nội năng của khối khí.
> - **Gợi ý:** Khí nhận nhiệt $Q = +450\text{ J}$; khí **sinh công** nên trong quy ước $\Delta U = A + Q$ ta có $A = -200\text{ J}$.
> - **Lời giải chi tiết:** $\Delta U = -200 + 450 = +250\text{ J}$ (nội năng của khí tăng thêm $250\text{ J}$).
""",
    "phys-12-cd-2": r"""

---

### IV. Hình ảnh & Ví dụ minh họa Định luật Boyle & Khí lí tưởng
![Đường đẳng nhiệt Boyle p-V và phương trình Clapeyron](/uploads/phys_diag/l12_khi_li_tuong.svg)

> **Ví dụ minh họa:** Nén đẳng nhiệt một khối khí từ thể tích $12\text{ lít}$ ở áp suất $1\text{ atm}$ xuống thể tích còn $3\text{ lít}$. Tính áp suất mới của khối khí.
> - **Gợi ý:** Quá trình đẳng nhiệt áp dụng định luật Boyle: $p_1 V_1 = p_2 V_2$.
> - **Lời giải chi tiết:** $p_2 = \frac{p_1 V_1}{V_2} = \frac{1 \cdot 12}{3} = 4\text{ atm}$.
""",
    "phys-12-cd-3": r"""

---

### IV. Hình ảnh & Ví dụ minh họa Từ trường, Lực từ & Cảm ứng điện từ
![Mô hình khung dây quay trong từ trường và từ thông biến thiên](/uploads/phys_diag/l12_cam_ung_dt.svg)

> **Ví dụ minh họa:** Một đoạn dây dẫn thẳng dài $l = 0{,}5\text{ m}$ mang dòng điện $I = 4\text{ A}$ đặt trong từ trường đều $B = 0{,}2\text{ T}$ hợp với đường sức từ góc $\alpha = 30^\circ$. Tính lực từ tác dụng lên đoạn dây.
> - **Gợi ý:** Áp dụng công thức lực Ampere: $F = B I l \sin\alpha$.
> - **Lời giải chi tiết:** $F = 0{,}2 \cdot 4 \cdot 0{,}5 \cdot \sin 30^\circ = 0{,}4 \cdot 0{,}5 = 0{,}2\text{ N}$.
""",
    "phys-12-cd-4": r"""

---

### IV. Hình ảnh & Ví dụ minh họa Phản ứng hạt nhân & Năng lượng hạt nhân
![Đồ thị độ bền vững hạt nhân và quy luật phân rã phóng xạ](/uploads/phys_diag/l12_hat_nhan.svg)

> **Ví dụ minh họa:** Xét phản ứng nhiệt hạch tổng hợp một hạt nhân Heli tỏa ra năng lượng $\Delta E = 17{,}6\text{ MeV}$. Nếu tổng hợp được $1\text{ mol}$ khí Heli ($N_A = 6{,}02\cdot 10^{23}$ hạt nhân) thì năng lượng tỏa ra là bao nhiêu Jun? ($1\text{ MeV} = 1{,}6\cdot 10^{-13}\text{ J}$).
> - **Gợi ý:** Nhân năng lượng mỗi phản ứng với số Avogadro $N_A$ và đổi từ $\text{MeV}$ sang $\text{J}$.
> - **Lời giải chi tiết:** $E = 6{,}02\cdot 10^{23} \cdot 17{,}6 \cdot 1{,}6\cdot 10^{-13} \approx 1{,}695\cdot 10^{12}\text{ J}$ (lớn gấp hàng chục triệu lần đốt than).
""",
}


EXTRA_EXERCISES_10_12: Dict[str, List[Dict[str, Any]]] = {
    "phys-10-kntt-1": [
        _ex("Thông hiểu · Rơi tự do", r"Thả rơi tự do một vật từ độ cao $80\text{ m}$ ($g = 10\text{ m/s}^2$). Tính quãng đường vật rơi được trong giây cuối cùng trước khi chạm đất.", r"Tính tổng thời gian rơi $t = \sqrt{2h/g}$, sau đó lấy $h - h(t-1)$.", r"$t = \sqrt{160/10} = 4\text{ s}$. Quãng đường trong $3\text{ s}$ đầu: $h_3 = 5\cdot 3^2 = 45\text{ m}$. Quãng đường giây thứ 4 là $\Delta s = 80 - 45 = 35\text{ m}$."),
        _ex("Vận dụng · Hãm phanh khẩn cấp", r"Một ô tô đang chạy tốc độ $54\text{ km/h}$ thì hãm phanh chuyển động chậm dần đều với gia tốc $a = -3\text{ m/s}^2$. Tính quãng đường xe đi được cho đến khi dừng hẳn.", r"Đổi $54\text{ km/h} = 15\text{ m/s}$, dùng $v^2 - v_0^2 = 2as$ với $v = 0$.", r"$s = \frac{0 - 15^2}{2\cdot (-3)} = \frac{-225}{-6} = 37{,}5\text{ m}$."),
        _ex("Vận dụng cao · Hai vật gặp nhau", r"Cùng lúc từ điểm $A$ và $B$ cách nhau $60\text{ m}$: xe I xuất phát từ $A$ nhanh dần đều không vận tốc đầu gia tốc $2\text{ m/s}^2$ hướng về $B$; xe II chạy đều từ $B$ hướng về $A$ với vận tốc $10\text{ m/s}$. Sau bao lâu hai xe gặp nhau?", r"Viết phương trình tọa độ $x_1 = t^2$ và $x_2 = 60 - 10t$ rồi cho $x_1 = x_2$.", r"$t^2 + 10t - 60 = 0 \implies t = \frac{-10 + \sqrt{340}}{2} \approx 4{,}22\text{ s}$."),
    ],
    "phys-10-kntt-2": [
        _ex("Thông hiểu · Ném ngang từ máy bay", r"Một máy bay cứu trợ bay ngang ở độ cao $125\text{ m}$ với tốc độ $40\text{ m/s}$ ($g = 10\text{ m/s}^2$). Cần thả gói hàng cách mục tiêu theo phương ngang bao xa?", r"Tính thời gian rơi $t = \sqrt{2h/g}$ và tầm xa $L = v_0 t$.", r"$t = \sqrt{250/10} = 5\text{ s} \implies L = 40\cdot 5 = 200\text{ m}$.", {"v0": 40, "angleDeg": 0, "height": 125, "dragCoeff": 0}),
        _ex("Vận dụng · Ném xiên chạm mục tiêu", r"Bắn một quả bóng từ mặt đất với $v_0 = 20\text{ m/s}$ dưới góc nghiêng $60^\circ$ ($g = 10\text{ m/s}^2$). Tính độ cao cực đại $H$ và tầm xa $L$.", r"Dùng $H = \frac{(v_0\sin\alpha)^2}{2g}$ và $L = \frac{v_0^2\sin(2\alpha)}{g}$.", r"$H = \frac{(20\sin 60^\circ)^2}{20} = 15\text{ m}$; $L = \frac{400\sin 120^\circ}{10} = 20\sqrt{3} \approx 34{,}64\text{ m}$.", {"v0": 20, "angleDeg": 60, "height": 0, "dragCoeff": 0}),
        _ex("Vận dụng cao · Vận tốc lúc chạm đất", r"Từ đỉnh tháp cao $25\text{ m}$, ném ngang một vật với $v_0 = 20\text{ m/s}$ ($g = 10\text{ m/s}^2$). Tính độ lớn vận tốc của vật ngay trước khi chạm đất.", r"Vận tốc chạm đất $v = \sqrt{v_0^2 + v_y^2}$ với $v_y = \sqrt{2gh}$.", r"$v_y = \sqrt{2\cdot 10\cdot 25} = \sqrt{500}\text{ m/s} \implies v = \sqrt{400 + 500} = 30\text{ m/s}$."),
    ],
    "phys-10-kntt-3": [
        _ex("Thông hiểu · Định luật II Newton", r"Một lực không đổi tác dụng vào vật $m_1$ gây gia tốc $3\text{ m/s}^2$, tác dụng vào vật $m_2$ gây gia tốc $6\text{ m/s}^2$. Nếu ghép hai vật thành một khối $(m_1 + m_2)$ thì lực đó gây ra gia tốc bằng bao nhiêu?", r"Từ $F = m_1 a_1 = m_2 a_2 \implies \frac{1}{a} = \frac{1}{a_1} + \frac{1}{a_2}$.", r"$\frac{1}{a} = \frac{1}{3} + \frac{1}{6} = \frac{1}{2} \implies a = 2\text{ m/s}^2$."),
        _ex("Vận dụng · Kéo vật lên dốc", r"Kéo một thùng $m = 10\text{ kg}$ trượt đều lên mặt phẳng nghiêng góc $30^\circ$ bằng lực song song mặt dốc, hệ số ma sát $\mu = \frac{\sqrt{3}}{5}$, $g = 10\text{ m/s}^2$. Tính lực kéo $F$.", r"Trượt đều nên $F = mg\sin 30^\circ + \mu mg\cos 30^\circ$.", r"$F = 100\cdot 0{,}5 + \frac{\sqrt{3}}{5}\cdot 100\cdot \frac{\sqrt{3}}{2} = 50 + 30 = 80\text{ N}$."),
        _ex("Vận dụng cao · Hệ số ma sát từ quãng đường trượt", r"Một khúc gỗ trượt trên sàn với tốc độ đầu $4\text{ m/s}$ rồi dừng lại sau khi đi được $4\text{ m}$ ($g = 10\text{ m/s}^2$). Tính hệ số ma sát trượt $\mu$.", r"Tìm $a$ từ $0 - v_0^2 = 2as$, rồi suy ra $\mu = |a|/g$.", r"$a = -\frac{16}{8} = -2\text{ m/s}^2 \implies \mu = \frac{2}{10} = 0{,}2$."),
    ],
    "phys-10-kntt-4": [
        _ex("Thông hiểu · Công lực kéo xiên", r"Kéo vali khối lượng $15\text{ kg}$ đi đoạn $20\text{ m}$ trên sàn bằng lực $F = 50\text{ N}$ hợp với phương ngang góc $60^\circ$. Tính công của lực kéo.", r"Áp dụng $A = F s \cos\alpha$.", r"$A = 50 \cdot 20 \cdot \cos 60^\circ = 500\text{ J}$."),
        _ex("Vận dụng · Định lí động năng", r"Một viên đạn $m = 20\text{ g}$ bay ngang tốc độ $400\text{ m/s}$ xuyên qua tấm gỗ dày $5\text{ cm}$ và chui ra với tốc độ $100\text{ m/s}$. Tính lực cản trung bình của tấm gỗ.", r"Áp dụng $-F_c \cdot s = \frac{1}{2}m(v_2^2 - v_1^2)$, chú ý đổi $m = 0{,}02\text{ kg}$ và $s = 0{,}05\text{ m}$.", r"$-F_c \cdot 0{,}05 = 0{,}01(100^2 - 400^2) = -1500\text{ J} \implies F_c = 30\,000\text{ N}$."),
        _ex("Vận dụng cao · Con lắc vướng đinh", r"Kéo con lắc đơn dài $l = 1\text{ m}$ lệch góc $\alpha_0 = 60^\circ$ rồi thả nhẹ ($g = 10\text{ m/s}^2$). Tính vận tốc quả nặng khi đi qua vị trí cân bằng.", r"Bảo toàn cơ năng: $\frac{1}{2}mv^2 = mgl(1 - \cos\alpha_0)$.", r"$v = \sqrt{2gl(1 - \cos 60^\circ)} = \sqrt{2\cdot 10\cdot 1\cdot 0{,}5} = \sqrt{10} \approx 3{,}16\text{ m/s}$."),
    ],
    "phys-10-ctst-1": [
        _ex("Thông hiểu · Độ dịch chuyển từ đồ thị v-t", r"Một xe máy chuyển động thẳng với vận tốc ban đầu $4\text{ m/s}$, tăng tốc đều trong $5\text{ s}$ đạt $14\text{ m/s}$. Tính quãng đường xe đi được trong $5\text{ s}$.", r"Diện tích hình thang dưới đồ thị $v - t$: $d = \frac{(v_0 + v)t}{2}$.", r"$d = \frac{(4 + 14)\cdot 5}{2} = 45\text{ m}$."),
        _ex("Vận dụng · Vận tốc trung bình hai chặng", r"Một người đi nửa quãng đường đầu với tốc độ $12\text{ km/h}$, nửa quãng đường sau với tốc độ $20\text{ km/h}$ trên cùng đường thẳng. Tính tốc độ trung bình cả quãng đường.", r"Dùng $v_{\text{tb}} = \frac{2v_1 v_2}{v_1 + v_2}$ (không lấy trung bình cộng!).", r"$v_{\text{tb}} = \frac{2\cdot 12\cdot 20}{12 + 20} = 15\text{ km/h}$."),
        _ex("Vận dụng cao · Độ dịch chuyển tổng hợp", r"Một ca nô đi thẳng sang hướng Đông $6\text{ km}$, sau đó rẽ sang hướng Bắc đi tiếp $8\text{ km}$ hết tổng thời gian $30\text{ phút}$. Tính độ lớn độ dịch chuyển và vận tốc trung bình.", r"Áp dụng Pytago cho độ dịch chuyển $d = \sqrt{d_1^2 + d_2^2}$ rồi chia thời gian $0{,}5\text{ h}$.", r"$d = \sqrt{6^2 + 8^2} = 10\text{ km}$. Độ lớn vận tốc trung bình $v = 10 / 0{,}5 = 20\text{ km/h}$."),
    ],
    "phys-10-ctst-2": [
        _ex("Thông hiểu · Thời gian chạm đất ném ngang", r"Hai viên bi A và B thả từ cùng độ cao $h = 45\text{ m}$: A thả rơi tự do, B ném ngang với $v_0 = 25\text{ m/s}$ ($g = 10\text{ m/s}^2$). So sánh thời gian chạm đất và khoảng cách hai bi khi chạm đất.", r"Cả hai có thời gian chạm đất bằng nhau $t = \sqrt{2h/g}$; khoảng cách chính là $L = v_0 t$.", r"$t_A = t_B = 3\text{ s}$; khoảng cách hai bi lúc chạm đất là $L = 25 \cdot 3 = 75\text{ m}$.", {"v0": 25, "angleDeg": 0, "height": 45, "dragCoeff": 0}),
        _ex("Vận dụng · Góc ném tầm xa cực đại", r"Với cùng tốc độ đầu $v_0 = 30\text{ m/s}$ trên Hỏa tinh ($g = 3{,}7\text{ m/s}^2$), cần bắn xiên góc bao nhiêu để tầm xa đạt cực đại và giá trị cực đại ấy là bao nhiêu?", r"$\sin(2\alpha)$ cực đại bằng $1$ khi $2\alpha = 90^\circ \implies \alpha = 45^\circ$.", r"Góc ném tối ưu $\alpha = 45^\circ$, tầm xa cực đại $L_{\max} = \frac{30^2}{3{,}7} \approx 243{,}2\text{ m}$."),
        _ex("Vận dụng cao · Độ cao và tầm xa đồng thời", r"Bắn xiên góc $\alpha$ từ mặt đất sao cho tầm xa $L$ đúng bằng $4$ lần độ cao cực đại $H$. Tìm góc ném $\alpha$.", r"Lập tỉ số $\frac{H}{L} = \frac{\tan\alpha}{4} = \frac{1}{4}$.", r"$\tan\alpha = 1 \implies \alpha = 45^\circ$."),
    ],
    "phys-10-ctst-3": [
        _ex("Thông hiểu · Định luật Hooke", r"Treo vật $200\text{ g}$ vào lò xo nhẹ độ cứng $k = 50\text{ N/m}$ ($g = 10\text{ m/s}^2$). Tính độ dãn của lò xo.", r"$\Delta l = \frac{mg}{k}$, nhớ đổi $m = 0{,}2\text{ kg}$.", r"$\Delta l = \frac{0{,}2\cdot 10}{50} = 0{,}04\text{ m} = 4\text{ cm}$."),
        _ex("Vận dụng · Áp suất thủy tĩnh", r"Một tàu ngầm lặn xuống độ sâu $h = 150\text{ m}$ dưới mặt biển. Biết khối lượng riêng nước biển $\rho = 1030\text{ kg/m}^3$, áp suất khí quyển $p_0 = 10^5\text{ Pa}$, $g = 10\text{ m/s}^2$. Tính áp suất tổng cộng lên vỏ tàu.", r"Áp dụng $p = p_0 + \rho g h$.", r"$p = 10^5 + 1030\cdot 10\cdot 150 = 1{,}645\cdot 10^6\text{ Pa} \approx 16{,}45\text{ atm}$."),
        _ex("Vận dụng cao · Máy nén thủy lực", r"Trong máy ép thủy lực, tiết diện pít-tông nhỏ $S_1 = 2\text{ cm}^2$, pít-tông lớn $S_2 = 100\text{ cm}^2$. Để nâng ô tô nặng $1{,}5\text{ tấn}$ ($g = 10\text{ m/s}^2$), cần ấn pít-tông nhỏ một lực tối thiểu bao nhiêu?", r"Áp dụng nguyên lí Pascal: $\frac{F_1}{S_1} = \frac{F_2}{S_2}$.", r"$F_1 = 15\,000 \cdot \frac{2}{100} = 300\text{ N}$."),
    ],
    "phys-10-ctst-4": [
        _ex("Thông hiểu · Tốc độ góc và chu kì", r"Kim phút của một đồng hồ dài $10\text{ cm}$. Tính tốc độ góc và tốc độ dài đầu mút kim phút.", r"Chu kì kim phút là $T = 3600\text{ s}$, $\omega = 2\pi/T$, $v = \omega R$.", r"$\omega = \frac{2\pi}{3600} \approx 1{,}745\cdot 10^{-3}\text{ rad/s}$; $v = \omega \cdot 0{,}1 \approx 1{,}745\cdot 10^{-4}\text{ m/s}$."),
        _ex("Vận dụng · Lực hướng tâm xe vào cua", r"Một ô tô $m = 1000\text{ kg}$ chạy qua khúc cua bán kính $R = 50\text{ m}$ với tốc độ $36\text{ km/h}$. Tính lực ma sát nghỉ giữ xe không bị trượt văng.", r"Đổi $36\text{ km/h} = 10\text{ m/s}$. Lực ma sát nghỉ đóng vai trò lực hướng tâm $F_{\text{ht}} = \frac{mv^2}{R}$.", r"$F_{\text{msn}} = \frac{1000\cdot 10^2}{50} = 2000\text{ N}$."),
        _ex("Vận dụng cao · Cầu vồng lên", r"Một xe $1{,}2\text{ tấn}$ qua điểm cao nhất của cầu vồng lên bán kính cong $R = 40\text{ m}$ với tốc độ $10\text{ m/s}$ ($g = 10\text{ m/s}^2$). Tính áp lực xe đè lên mặt cầu.", r"Tại đỉnh cầu: $P - N = \frac{mv^2}{R} \implies N = m(g - v^2/R)$.", r"$N = 1200\cdot \left(10 - \frac{100}{40}\right) = 1200 \cdot 7{,}5 = 9000\text{ N}$."),
    ],
    "phys-10-cd-1": [
        _ex("Thông hiểu · Độ dịch chuyển & Tốc độ", r"Một người chạy bộ vòng quanh công viên hình tròn bán kính $R = 50\text{ m}$ hết đúng $1$ vòng trong $100\text{ s}$. So sánh tốc độ trung bình và vận tốc trung bình.", r"Quãng đường là chu vi $2\pi R$, nhưng độ dịch chuyển khi về đúng vị trí cũ bằng $0$.", r"Tốc độ trung bình $v_{\text{tb}} = \frac{2\pi\cdot 50}{100} = \pi \approx 3{,}14\text{ m/s}$; Vận tốc trung bình bằng $0$."),
        _ex("Vận dụng · Tầm bay xa ném xiên", r"Vận động viên đẩy tạ ném quả tạ với $v_0 = 14\text{ m/s}$ góc $45^\circ$ từ mặt đất ($g = 9{,}8\text{ m/s}^2$). Tính tầm xa.", r"Dùng $L = \frac{v_0^2\sin(2\alpha)}{g}$.", r"$L = \frac{196\cdot \sin 90^\circ}{9{,}8} = 20\text{ m}$.", {"v0": 14, "angleDeg": 45, "height": 0, "dragCoeff": 0}),
        _ex("Vận dụng cao · Ném từ độ cao h", r"Từ ban công cao $15\text{ m}$, ném ngang hòn sỏi với $v_0 = 10\text{ m/s}$ ($g = 10\text{ m/s}^2$). Hòn sỏi rơi cách chân tòa nhà bao xa?", r"$t = \sqrt{2h/g} = \sqrt{3}\text{ s} \implies L = v_0 t$.", r"$L = 10\sqrt{3} \approx 17{,}32\text{ m}$."),
    ],
    "phys-10-cd-2": [
        _ex("Thông hiểu · Tổng hợp hai lực vuông góc", r"Hai lực $\vec{F}_1, \vec{F}_2$ vuông góc nhau có độ lớn $6\text{ N}$ và $8\text{ N}$ cùng tác dụng vào một chất điểm. Tính hợp lực.", r"Dùng định lí Pytago: $F = \sqrt{F_1^2 + F_2^2}$.", r"$F = \sqrt{6^2 + 8^2} = 10\text{ N}$."),
        _ex("Vận dụng · Đòn bẩy nâng đá", r"Dùng đòn bẩy dài $2\text{ m}$ để bẩy hòn đá nặng $1200\text{ N}$. Điểm tựa cách đầu đặt hòn đá $0{,}4\text{ m}$. Tính lực ấn tối thiểu ở đầu kia.", r"Cánh tay đòn vật $d_1 = 0{,}4\text{ m}$, cánh tay đòn lực $d_2 = 2 - 0{,}4 = 1{,}6\text{ m}$.", r"$F_2 = P\frac{d_1}{d_2} = 1200\cdot \frac{0{,}4}{1{,}6} = 300\text{ N}$."),
        _ex("Vận dụng cao · Ngẫu lực quay vô lăng", r"Tài xế tác dụng ngẫu lực gồm hai lực song song ngược chiều độ lớn $F = 25\text{ N}$ vào hai điểm đối diện vành vô lăng đường kính $d = 40\text{ cm}$. Tính moment ngẫu lực.", r"Moment ngẫu lực $M = F\cdot d$ với $d = 0{,}4\text{ m}$.", r"$M = 25 \cdot 0{,}4 = 10\text{ N}\cdot\text{m}$."),
    ],
    "phys-10-cd-3": [
        _ex("Thông hiểu · Công suất động cơ", r"Cần trục nâng kiện hàng khối lượng $2\text{ tấn}$ lên cao $12\text{ m}$ đều trong $20\text{ s}$ ($g = 10\text{ m/s}^2$). Tính công suất cần trục.", r"Công nâng $A = mgh$, công suất $P = A/t$.", r"$A = 2000\cdot 10\cdot 12 = 240\,000\text{ J} \implies P = \frac{240\,000}{20} = 12\,000\text{ W} = 12\text{ kW}$."),
        _ex("Vận dụng · Lực kéo từ công suất", r"Một ô tô có công suất động cơ $P = 30\text{ kW}$ chạy đều với tốc độ $54\text{ km/h}$. Tính lực kéo của động cơ.", r"Đổi $54\text{ km/h} = 15\text{ m/s}$ và $P = 30\,000\text{ W}$, dùng $P = F\cdot v$.", r"$F = \frac{30\,000}{15} = 2000\text{ N}$."),
        _ex("Vận dụng cao · Hiệu suất mặt phẳng nghiêng", r"Dùng lực $F = 600\text{ N}$ kéo đều vật nặng $80\text{ kg}$ lên dốc dài $5\text{ m}$, cao $3\text{ m}$ ($g = 10\text{ m/s}^2$). Tính hiệu suất mặt phẳng nghiêng.", r"$A_i = mgh$, $A_{\text{tp}} = F\cdot l$, hiệu suất $H = \frac{A_i}{A_{\text{tp}}}\cdot 100\%$.", r"$A_i = 800\cdot 3 = 2400\text{ J}$; $A_{\text{tp}} = 600\cdot 5 = 3000\text{ J} \implies H = \frac{2400}{3000} = 80\%$."),
    ],
    "phys-10-cd-4": [
        _ex("Thông hiểu · Xung lượng của lực", r"Một quả bóng $m = 0{,}4\text{ kg}$ bay tới đập vuông góc vào tường với tốc độ $10\text{ m/s}$ và bật ngược lại với tốc độ $10\text{ m/s}$ trong thời gian va chạm $0{,}02\text{ s}$. Tính độ lớn lực tường tác dụng lên bóng.", r"Độ biến thiên động lượng $\Delta p = m(v_2 - v_1) = 0{,}4(-10 - 10) = -8\text{ kg}\cdot\text{m/s}$, lực $F = |\Delta p|/\Delta t$.", r"$F = \frac{8}{0{,}02} = 400\text{ N}$."),
        _ex("Vận dụng · Súng giật lùi", r"Khẩu pháo khối lượng $M = 500\text{ kg}$ bắn ngang viên đạn $m = 5\text{ kg}$ ra khỏi nòng với vận tốc $400\text{ m/s}$. Tính vận tốc giật lùi của pháo.", r"Bảo toàn động lượng: $MV + mv = 0 \implies |V| = \frac{mv}{M}$.", r"$|V| = \frac{5\cdot 400}{500} = 4\text{ m/s}$."),
        _ex("Vận dụng cao · Tổng động lượng hai vật vuông góc", r"Hai vật có động lượng $p_1 = 3\text{ kg}\cdot\text{m/s}$ và $p_2 = 4\text{ kg}\cdot\text{m/s}$ chuyển động theo hai phương vuông góc. Tính độ lớn tổng động lượng hệ.", r"$\vec{p} = \vec{p}_1 + \vec{p}_2 \implies p = \sqrt{p_1^2 + p_2^2}$.", r"$p = \sqrt{3^2 + 4^2} = 5\text{ kg}\cdot\text{m/s}$."),
    ],
    "phys-11-ctst-1": [
        _ex("Thông hiểu · Cơ năng con lắc lò xo", r"Con lắc lò xo có $k = 50\text{ N/m}$, biên độ $A = 10\text{ cm}$. Tính cơ năng dao động điều hòa.", r"Đổi $A = 0{,}1\text{ m}$, áp dụng $W = \frac{1}{2}kA^2$.", r"$W = \frac{1}{2}\cdot 50\cdot (0{,}1)^2 = 0{,}25\text{ J}$.", {"apparatus": "horizontal", "viewFocus": "energy", "k": 50, "m": 0.5, "amplitude": 0.1}),
        _ex("Vận dụng · Chu kì cộng hưởng", r"Một ô tô xóc nảy trên đường lát bê tông có các khe rãnh cách nhau $12\text{ m}$. Chu kì dao động riêng của khung xe là $0{,}8\text{ s}$. Xe xóc mạnh nhất ở tốc độ nào?", r"Cộng hưởng khi $t = L/v = T \implies v = L/T$.", r"$v = \frac{12}{0{,}8} = 15\text{ m/s} = 54\text{ km/h}$."),
        _ex("Vận dụng cao · Tiêu hao năng lượng tắt dần", r"Con lắc lò xo dao động tắt dần có biên độ ban đầu $10\text{ cm}$, sau một chu kì biên độ còn $9{,}5\text{ cm}$. Tính phần trăm cơ năng đã mất đi sau chu kì đầu tiên.", r"$\frac{\Delta W}{W} = 1 - \left(\frac{A'}{A}\right)^2$.", r"$\frac{\Delta W}{W} = 1 - 0{,}95^2 = 1 - 0{,}9025 = 9{,}75\%$."),
    ],
    "phys-11-ctst-2": [
        _ex("Thông hiểu · Thí nghiệm Young", r"Trong thí nghiệm Young ($a = 1{,}2\text{ mm}, D = 1{,}8\text{ m}$), đo được khoảng cách giữa $5$ vân sáng liên tiếp là $3{,}6\text{ mm}$. Tính bước sóng ánh sáng.", r"$5$ vân sáng liên tiếp ứng với $4i = 3{,}6\text{ mm} \implies i = 0{,}9\text{ mm}$; $\lambda = \frac{i a}{D}$.", r"$\lambda = \frac{0{,}9\cdot 10^{-3} \cdot 1{,}2\cdot 10^{-3}}{1{,}8} = 0{,}6\;\mu\text{m}$."),
        _ex("Vận dụng · Sóng dừng trên dây đàn", r"Dây đàn dài $80\text{ cm}$ cố định hai đầu phát âm cơ bản ($1$ bụng sóng) với tần số $110\text{ Hz}$. Tính tốc độ truyền sóng trên dây.", r"Âm cơ bản: $l = \lambda/2 \implies \lambda = 1{,}6\text{ m}$; $v = \lambda f$.", r"$v = 1{,}6\cdot 110 = 176\text{ m/s}$."),
        _ex("Vận dụng cao · Giao thoa hai bức xạ", r"Chiếu đồng thời $\lambda_1 = 0{,}48\;\mu\text{m}$ và $\lambda_2 = 0{,}64\;\mu\text{m}$ vào khe Young ($a = 1\text{ mm}, D = 2\text{ m}$). Tính khoảng cách ngắn nhất từ vân trung tâm tới vân cùng màu vân trung tâm.", r"Tìm BCNN bằng tỉ số tối giản $\frac{k_1}{k_2} = \frac{\lambda_2}{\lambda_1} = \frac{4}{3}$.", r"Vị trí trùng gần nhất: $x_{\min} = 4 i_1 = 4 \cdot \frac{0{,}48\cdot 2}{1} = 3{,}84\text{ mm}$."),
    ],
    "phys-11-ctst-3": [
        _ex("Thông hiểu · Công lực điện không phụ thuộc hình dạng đường đi", r"Dịch chuyển điện tích $q = +2\;\mu\text{C}$ trong điện trường đều $E = 2000\text{ V/m}$ đi đoạn $d = 5\text{ cm}$ dọc theo chiều đường sức. Tính công lực điện.", r"$A = qEd$ với $q = 2\cdot 10^{-6}\text{ C}$, $d = 0{,}05\text{ m}$.", r"$A = 2\cdot 10^{-6} \cdot 2000 \cdot 0{,}05 = 2\cdot 10^{-4}\text{ J}$."),
        _ex("Vận dụng · Bộ tụ ghép song song và nối tiếp", r"Cho hai tụ $C_1 = 4\;\mu\text{F}$ và $C_2 = 12\;\mu\text{F}$. Tính điện dung tương đương khi ghép song song và khi ghép nối tiếp.", r"Song song: $C = C_1 + C_2$; Nối tiếp: $C = \frac{C_1 C_2}{C_1 + C_2}$.", r"Song song: $C_{//}=16\;\mu\text{F}$; Nối tiếp: $C_{\text{nt}}=\frac{4\cdot 12}{4+12} = 3\;\mu\text{F}$."),
        _ex("Vận dụng cao · Năng lượng bộ tụ", r"Mắc nối tiếp $C_1 = 3\;\mu\text{F}$ với $C_2 = 6\;\mu\text{F}$ rồi nạp vào nguồn $U = 120\text{ V}$. Tính năng lượng toàn bộ tụ tích trữ.", r"Tìm $C_b = 2\;\mu\text{F}$, sau đó tính $W = \frac{1}{2}C_b U^2$.", r"$W = 0{,}5\cdot 2\cdot 10^{-6}\cdot 120^2 = 0{,}0144\text{ J} = 14{,}4\text{ mJ}$."),
    ],
    "phys-11-ctst-4": [
        _ex("Thông hiểu · Điện trở phụ thuộc nhiệt độ", r"Dây tóc bóng đèn bằng vonfram có điện trở ở $20^\circ\text{C}$ là $R_0 = 20\;\Omega$, hệ số nhiệt $\alpha = 4{,}5\cdot 10^{-3}\text{ K}^{-1}$. Tính điện trở khi đèn sáng ở $2020^\circ\text{C}$.", r"Áp dụng $R = R_0[1 + \alpha(t - t_0)]$.", r"$R = 20[1 + 4{,}5\cdot 10^{-3}\cdot 2000] = 20 \cdot 10 = 200\;\Omega$."),
        _ex("Vận dụng · Đường đặc trưng Vôn-Ampe", r"Một điện trở thuần có đường đặc trưng Vôn-Ampe là đường thẳng đi qua gốc $(0;0)$ và điểm $(U = 6\text{ V}; I = 0{,}3\text{ A})$. Tính $R$ và dòng điện khi $U = 15\text{ V}$.", r"$R = U/I$, từ đó tính $I' = U'/R$.", r"$R = 6/0{,}3 = 20\;\Omega$. Khi $U' = 15\text{ V}$ thì $I' = 15/20 = 0{,}75\text{ A}$."),
        _ex("Vận dụng cao · Đèn sáng bình thường", r"Hai bóng đèn ghi $12\text{ V} - 6\text{ W}$ và $12\text{ V} - 12\text{ W}$ mắc **song song** vào nguồn $U = 12\text{ V}$. Tính tổng cường độ dòng điện mạch chính.", r"Cả hai sáng đúng định mức: $I_1 = P_1/U$, $I_2 = P_2/U$, $I = I_1 + I_2$.", r"$I_1 = 0{,}5\text{ A}$, $I_2 = 1\text{ A} \implies I = 1{,}5\text{ A}$."),
    ],
    "phys-11-cd-1": [
        _ex("Thông hiểu · Pha dao động và vận tốc", r"Chất điểm dao động theo $x = 4\cos\left(5\pi t - \frac{\pi}{6}\right)\text{ (cm)}$. Tính li độ và tốc độ khi $t = 0{,}1\text{ s}$.", r"Thay $t = 0{,}1\text{ s}$ tìm pha $\Phi = \frac{\pi}{3}$, tính $x = A\cos\Phi$, $v = -\omega A\sin\Phi$.", r"$x = 4\cos(\pi/3) = 2\text{ cm}$; $|v| = 20\pi\sin(\pi/3) = 10\pi\sqrt{3} \approx 54{,}4\text{ cm/s}$."),
        _ex("Vận dụng · Khoảng thời gian ngắn nhất", r"Vật dao động điều hòa biên độ $A = 8\text{ cm}$, chu kì $T = 2\text{ s}$. Tính thời gian ngắn nhất vật đi từ $x = 0$ ra $x = 4\text{ cm}$.", r"Từ $0 \to A/2$ tương ứng góc quay $\pi/6 = T/12$.", r"$t_{\min} = \frac{T}{12} = \frac{2}{12} = \frac{1}{6}\text{ s}$."),
        _ex("Vận dụng cao · Hệ thức độc lập", r"Vật dao động điều hòa tại $x_1 = 4\text{ cm}$ có $|v_1| = 30\text{ cm/s}$; tại $x_2 = 3\text{ cm}$ có $|v_2| = 40\text{ cm/s}$. Tìm $A$ và $\omega$.", r"Từ $\omega^2 = \frac{v_2^2 - v_1^2}{x_1^2 - x_2^2}$, sau đó tính $A = \sqrt{x_1^2 + v_1^2/\omega^2}$.", r"$\omega^2 = \frac{1600 - 900}{16 - 9} = 100 \implies \omega = 10\text{ rad/s}$; $A = \sqrt{16 + 9} = 5\text{ cm}$."),
    ],
    "phys-11-cd-2": [
        _ex("Thông hiểu · Phương trình sóng cơ", r"Sóng truyền từ $O$ đến $M$ cách $O$ đoạn $d = 25\text{ cm}$ với $\lambda = 100\text{ cm}$, $f = 10\text{ Hz}$, biên độ $2\text{ cm}$. Viết biểu thức độ lệch pha giữa $O$ và $M$.", r"$\Delta\varphi = \frac{2\pi d}{\lambda}$.", r"$\Delta\varphi = \frac{2\pi \cdot 25}{100} = \frac{\pi}{2}\text{ rad}$ (hai điểm dao động vuông pha)."),
        _ex("Vận dụng · Mức cường độ âm", r"Một âm có cường độ $I = 10^{-5}\text{ W/m}^2$ (cho $I_0 = 10^{-12}\text{ W/m}^2$). Tính mức cường độ âm $L$ theo đơn vị $\text{dB}$.", r"Áp dụng $L = 10\lg\left(\frac{I}{I_0}\right)\text{ dB}$.", r"$L = 10\lg(10^7) = 70\text{ dB}$."),
        _ex("Vận dụng cao · Sóng dừng một đầu tự do", r"Ống sáo dài $60\text{ cm}$ một đầu kín một đầu hở có sóng dừng với $3$ nút sóng (kể cả đầu kín). Tính bước sóng.", r"Số nút = số bụng = $k + 1 = 3 \implies l = (2k + 1)\frac{\lambda}{4} = 5\frac{\lambda}{4}$.", r"$\lambda = \frac{4\cdot 60}{5} = 48\text{ cm} = 0{,}48\text{ m}$."),
    ],
    "phys-11-cd-3": [
        _ex("Thông hiểu · Điện trường tại một điểm", r"Đặt điện tích $q = 5\cdot 10^{-9}\text{ C}$ trong chân không. Tính cường độ điện trường tại điểm $M$ cách $q$ một đoạn $30\text{ cm}$.", r"Áp dụng $E = \frac{k|q|}{r^2}$ với $r = 0{,}3\text{ m}$.", r"$E = \frac{9\cdot 10^9\cdot 5\cdot 10^{-9}}{0{,}09} = 500\text{ V/m}$."),
        _ex("Vận dụng · Cân bằng hai lực tại M", r"Hai điện tích $q_1 = 4\;\mu\text{C}$ và $q_2 = 16\;\mu\text{C}$ đặt tại $A, B$ cách nhau $30\text{ cm}$. Tìm điểm $M$ có cường độ điện trường tổng hợp bằng $0$.", r"$q_1, q_2$ cùng dấu nên $M$ nằm trong $AB$ thỏa mãn $\frac{r_1}{r_2} = \sqrt{\frac{q_1}{q_2}} = \frac{1}{2}$.", r"$r_1 + r_2 = 30\text{ cm}$ và $r_2 = 2r_1 \implies r_1 = 10\text{ cm}$ (cách $A$ $10\text{ cm}$, cách $B$ $20\text{ cm}$)."),
        _ex("Vận dụng cao · Electron bay vào điện trường đều", r"Electron ($|e| = 1{,}6\cdot 10^{-19}\text{ C}$, $m = 9{,}1\cdot 10^{-31}\text{ kg}$) được tăng tốc từ nghỉ qua hiệu điện thế $U = 100\text{ V}$. Tính động năng đạt được theo $\text{J}$ và $\text{eV}$.", r"$W_{\text{đ}} = |e| U$.", r"$W_{\text{đ}} = 100\text{ eV} = 1{,}6\cdot 10^{-17}\text{ J}$."),
    ],
    "phys-11-cd-4": [
        _ex("Thông hiểu · Cường độ dòng điện và số electron", r"Dòng điện không đổi $I = 0{,}8\text{ A}$ chạy qua dây đồng. Tính số electron qua tiết diện dây trong $10\text{ s}$.", r"$q = I t$ và $N = \frac{q}{1{,}6\cdot 10^{-19}}$.", r"$q = 8\text{ C} \implies N = \frac{8}{1{,}6\cdot 10^{-19}} = 5\cdot 10^{19}$ electron."),
        _ex("Vận dụng · Hai điện trở song song nối nguồn", r"Mắc song song $R_1 = 6\;\Omega$ và $R_2 = 3\;\Omega$ vào nguồn $\xi = 6\text{ V}, r = 1\;\Omega$. Tính cường độ dòng mạch chính và hiệu suất nguồn.", r"$R_N = \frac{6\cdot 3}{6 + 3} = 2\;\Omega$; $I = \frac{\xi}{R_N + r}$; $H = \frac{R_N}{R_N + r}$.", r"$I = \frac{6}{2 + 1} = 2\text{ A}$; $H = \frac{2}{3} \approx 66{,}7\%$."),
        _ex("Vận dụng cao · Công suất tỏa nhiệt cực đại", r"Với nguồn điện $\xi = 12\text{ V}, r = 2\;\Omega$, điều chỉnh biến trở $R_N$ để công suất tỏa nhiệt trên $R_N$ đạt cực đại. Tính $R_N$ và công suất cực đại đó.", r"$P_{\max}$ xảy ra khi $R_N = r = 2\;\Omega$, lúc đó $P_{\max} = \frac{\xi^2}{4r}$.", r"$R_N = 2\;\Omega$; $P_{\max} = \frac{12^2}{4\cdot 2} = 18\text{ W}$."),
    ],
    "phys-12-kntt-1": [
        _ex("Thông hiểu · Cân bằng nhiệt đơn giản", r"Thả miếng đồng $0{,}5\text{ kg}$ ở $100^\circ\text{C}$ vào $1\text{ kg}$ nước ở $20^\circ\text{C}$ ($c_{\text{Cu}} = 380\text{ J/kg}\cdot\text{K}$, $c_{\text{n}} = 4200\text{ J/kg}\cdot\text{K}$). Tìm nhiệt độ cân bằng.", r"Phương trình $Q_{\text{tỏa}} = Q_{\text{thu}} \implies m_1 c_1(100 - t) = m_2 c_2(t - 20)$.", r"$190(100 - t) = 4200(t - 20) \implies 4390 t = 103\,000 \implies t \approx 23{,}46^\circ\text{C}$."),
        _ex("Vận dụng · Nhiệt nóng chảy riêng", r"Tính nhiệt lượng cần để làm nóng chảy hoàn toàn $2\text{ kg}$ nước đá ở $-10^\circ\text{C}$ thành nước ở $0^\circ\text{C}$. Cho $c_{\text{đá}} = 2100\text{ J/kg}\cdot\text{K}$, $\lambda_{\text{đá}} = 3{,}34\cdot 10^5\text{ J/kg}$.", r"$Q = m c_{\text{đá}} \Delta T + m\lambda_{\text{đá}}$.", r"$Q = 2\cdot 2100\cdot 10 + 2\cdot 3{,}34\cdot 10^5 = 42\,000 + 668\,000 = 710\,000\text{ J} = 710\text{ kJ}$."),
        _ex("Vận dụng cao · Định luật I NĐLH với khí giãn nở", r"Khối khí nhận nhiệt lượng $1000\text{ J}$ ở áp suất không đổi $p = 10^5\text{ Pa}$ và nở thêm thể tích $\Delta V = 4\text{ lít}$. Tính công khí thực hiện và $\Delta U$.", r"Đổi $\Delta V = 4\cdot 10^{-3}\text{ m}^3$, công khí sinh ra có độ lớn $p\Delta V \implies A = -p\Delta V$.", r"$|A'| = 10^5\cdot 4\cdot 10^{-3} = 400\text{ J} \implies A = -400\text{ J}$. Vậy $\Delta U = Q + A = 1000 - 400 = +600\text{ J}$."),
    ],
    "phys-12-kntt-2": [
        _ex("Thông hiểu · Định luật Charles đẳng áp", r"Một lượng khí ở $27^\circ\text{C}$ có thể tích $4\text{ lít}$. Nếu nung đẳng áp lên đến $127^\circ\text{C}$ thì thể tích mới là bao nhiêu?", r"Đổi sang $\text{K}$ ($300\text{ K}$ và $400\text{ K}$), áp dụng $V_1/T_1 = V_2/T_2$.", r"$V_2 = 4\cdot \frac{400}{300} = \frac{16}{3} \approx 5{,}33\text{ lít}$."),
        _ex("Vận dụng · Phương trình Clapeyron", r"Tính khối lượng khí Oxy ($M = 32\text{ g/mol}$) chứa trong bình thể tích $40\text{ lít}$ ở $27^\circ\text{C}$, áp suất $8{,}31\text{ atm}$ ($1\text{ atm} \approx 10^5\text{ Pa}$, $R = 8{,}31\text{ J/mol}\cdot\text{K}$).", r"Áp dụng $pV = \frac{m}{M}RT$ (đổi $V = 0{,}04\text{ m}^3$, $p = 8{,}31\cdot 10^5\text{ Pa}$).", r"$n = \frac{8{,}31\cdot 10^5 \cdot 0{,}04}{8{,}31 \cdot 300} = \frac{40}{3}\text{ mol} \implies m = \frac{40}{3}\cdot 32 \approx 426{,}7\text{ g}$."),
        _ex("Vận dụng cao · Tốc độ căn quân phương phân tử", r"Tính tốc độ căn quân phương $v_{\text{rms}}$ của phân tử khí Nitơ ($M = 0{,}028\text{ kg/mol}$) ở $T = 300\text{ K}$.", r"Dùng $v_{\text{rms}} = \sqrt{\frac{3RT}{M}}$.", r"$v_{\text{rms}} = \sqrt{\frac{3\cdot 8{,}31\cdot 300}{0{,}028}} \approx 516{,}8\text{ m/s}$."),
    ],
    "phys-12-kntt-3": [
        _ex("Thông hiểu · Từ thông cực đại", r"Khung dây tròn bán kính $r = 10\text{ cm}$, $50\text{ vòng}$ đặt trong từ trường $B = 0{,}4\text{ T}$ sao cho mặt phẳng khung hợp với đường sức góc $60^\circ$. Tính từ thông qua khung.", r"Góc hợp bởi pháp tuyến $\vec{n}$ và $\vec{B}$ là $\alpha = 90^\circ - 60^\circ = 30^\circ$.", r"$S = \pi(0{,}1)^2 \approx 0{,}0314\text{ m}^2$; $\Phi = 50\cdot 0{,}4\cdot 0{,}0314\cdot \cos 30^\circ \approx 0{,}544\text{ Wb}$."),
        _ex("Vận dụng · Giá trị hiệu dụng xoay chiều", r"Điện áp xoay chiều gia đình $u = 220\sqrt{2}\cos(100\pi t)\text{ (V)}$. Xác định điện áp hiệu dụng, tần số và chu kì.", r"$U = U_0/\sqrt{2}$, $f = \omega/(2\pi)$, $T = 1/f$.", r"$U = 220\text{ V}$; $f = \frac{100\pi}{2\pi} = 50\text{ Hz}$; $T = 0{,}02\text{ s}$."),
        _ex("Vận dụng cao · Khung quay tạo suất điện động", r"Khung dây $200\text{ vòng}$, diện tích $S = 100\text{ cm}^2$ quay đều tốc độ $50\text{ vòng/s}$ trong $B = 0{,}2\text{ T}$. Tính suất điện động cực đại và hiệu dụng.", r"$E_0 = N B S \omega$ với $\omega = 2\pi f = 100\pi\text{ rad/s}$.", r"$E_0 = 200\cdot 0{,}2\cdot 0{,}01 \cdot 100\pi = 40\pi \approx 125{,}7\text{ V}$; $E = E_0/\sqrt{2} \approx 88{,}9\text{ V}$."),
    ],
    "phys-12-kntt-4": [
        _ex("Thông hiểu · Độ hụt khối & Năng lượng liên kết", r"Hạt nhân ${}_8^{16}\text{O}$ có $m_{\text{O}} = 15{,}9905\text{ u}$, cho $m_p = 1{,}0073\text{ u}, m_n = 1{,}0087\text{ u}$. Tính năng lượng liên kết riêng của ${}^{16}\text{O}$.", r"$\Delta m = 8m_p + 8m_n - m_{\text{O}}$, $W_{\text{lkr}} = \frac{\Delta m \cdot 931{,}5}{16}$.", r"$\Delta m = 0{,}1375\text{ u} \implies W_{\text{lk}} = 128{,}08\text{ MeV} \implies W_{\text{lkr}} \approx 8{,}005\text{ MeV/nucleon}$."),
        _ex("Vận dụng · Năng lượng phản ứng hạt nhân", r"Phản ứng $D + T \to {}^4\text{He} + n$ có tổng khối lượng trước $m_{\text{tr}} = 5{,}0301\text{ u}$ và sau $m_{\text{sau}} = 5{,}0112\text{ u}$. Hỏi phản ứng tỏa hay thu bao nhiêu MeV?", r"$\Delta E = (m_{\text{tr}} - m_{\text{sau}}) \cdot 931{,}5\text{ MeV}$.", r"$m_{\text{tr}} > m_{\text{sau}}$ nên phản ứng **tỏa năng lượng**: $\Delta E = 0{,}0189\cdot 931{,}5 \approx 17{,}6\text{ MeV}$."),
        _ex("Vận dụng cao · Xác định tuổi cổ vật bằng C-14", r"Mẫu xương cổ có tỉ số độ phóng xạ $^{14}\text{C}$ chỉ còn bằng $12{,}5\%$ so với xương động vật vừa mới chết ($T = 5730\text{ năm}$). Tính tuổi mẫu xương.", r"$H/H_0 = 2^{-t/T} = 0{,}125 = 2^{-3}$.", r"$t = 3T = 3\cdot 5730 = 17\,190\text{ năm}$."),
    ],
    "phys-12-ctst-1": [
        _ex("Thông hiểu · Chuyển đổi nhiệt độ", r"Nhiệt độ thân nhiệt bình thường $37^\circ\text{C}$ tương ứng bao nhiêu Kelvin ($\text{K}$)? Nếu nhiệt độ tăng thêm $5^\circ\text{C}$ thì tăng thêm bao nhiêu Kelvin?", r"$T(\text{K}) = t(^\circ\text{C}) + 273{,}15$, độ chênh lệch hai thang bằng nhau.", r"$T = 37 + 273{,}15 = 310{,}15\text{ K}$; độ tăng vẫn là $5\text{ K}$."),
        _ex("Vận dụng · Công thức Định luật I NĐLH", r"Người ta cung cấp nhiệt lượng $1{,}5\text{ J}$ cho chất khí trong xi-lanh nằm ngang, khí nở ra đẩy pít-tông đi đều đoạn $5\text{ cm}$ chống lại lực ma sát $20\text{ N}$. Tính độ biến thiên nội năng.", r"Công khí thực hiện đẩy pít-tông $A' = F\cdot s = 20\cdot 0{,}05 = 1\text{ J} \implies A = -1\text{ J}$.", r"$\Delta U = Q + A = 1{,}5 - 1 = 0{,}5\text{ J}$."),
        _ex("Vận dụng cao · Đo nhiệt hóa hơi riêng bằng ấm điện", r"Ấm điện công suất $1500\text{ W}$ đun sôi nước ở $100^\circ\text{C}$. Sau $3\text{ phút}$ đun tiếp thấy lượng nước bay hơi mất $115\text{ g}$. Tính nhiệt hóa hơi riêng thực nghiệm.", r"$Q = P\cdot t = m L \implies L = \frac{P t}{m}$.", r"$L = \frac{1500\cdot 180}{0{,}115} \approx 2{,}35\cdot 10^6\text{ J/kg}$."),
    ],
    "phys-12-ctst-2": [
        _ex("Thông hiểu · Áp suất theo mật độ phân tử", r"Mật độ phân tử khí là $n = 2{,}5\cdot 10^{25}\text{ m}^{-3}$, động năng tịnh tiến trung bình mỗi phân tử là $6\cdot 10^{-21}\text{ J}$. Tính áp suất chất khí.", r"Áp dụng $p = \frac{2}{3} n E_{\text{đ}}$.", r"$p = \frac{2}{3}\cdot 2{,}5\cdot 10^{25}\cdot 6\cdot 10^{-21} = 10^5\text{ Pa}$."),
        _ex("Vận dụng · Bơm bóng bay đẳng nhiệt", r"Dùng bình khí Heli dung tích $10\text{ lít}$ áp suất $15\text{ atm}$ để bơm các quả bóng bay có thể tích $2\text{ lít}$ ở áp suất $1{,}25\text{ atm}$ (coi nhiệt độ không đổi và còn dư khí trong bình ở áp suất $1{,}25\text{ atm}$).", r"Bảo toàn $p_0 V_0 = p_1 (V_0 + N V_{\text{bóng}})$.", r"$15\cdot 10 = 1{,}25(10 + 2N) \implies 120 = 10 + 2N \implies N = 55\text{ quả}$."),
        _ex("Vận dụng cao · Số phân tử trong bình khí", r"Tính số phân tử khí trong phòng thể tích $60\text{ m}^3$ ở $27^\circ\text{C}$, áp suất $10^5\text{ Pa}$.", r"$p V = N k_B T \implies N = \frac{pV}{k_B T}$ ($k_B = 1{,}38\cdot 10^{-23}$).", r"$N = \frac{10^5\cdot 60}{1{,}38\cdot 10^{-23}\cdot 300} \approx 1{,}45\cdot 10^{27}\text{ phân tử}$."),
    ],
    "phys-12-ctst-3": [
        _ex("Thông hiểu · Suất điện động cảm ứng", r"Từ thông qua một vòng dây biến thiên đều từ $0{,}8\text{ Wb}$ xuống $0{,}2\text{ Wb}$ trong $0{,}05\text{ s}$. Tính độ lớn suất điện động cảm ứng.", r"$|e_c| = \left|\frac{\Delta\Phi}{\Delta t}\right|$.", r"$|e_c| = \frac{0{,}6}{0{,}05} = 12\text{ V}$."),
        _ex("Vận dụng · Bước sóng vô tuyến phát sóng", r"Mạch phát sóng điện từ hoạt động ở tần số $f = 15\text{ MHz}$. Tính bước sóng phát ra trong chân không.", r"$\lambda = c/f = 3\cdot 10^8 / (15\cdot 10^6)$.", r"$\lambda = 20\text{ m}$ (thuộc sóng ngắn)."),
        _ex("Vận dụng cao · Quy tắc bàn tay phải & Lenz", r"Đưa cực Bắc ($N$) của nam châm thẳng lại gần một vòng dây kim loại kín. Hỏi dòng điện cảm ứng xuất hiện trong vòng dây sẽ tạo ra mặt đối diện là cực gì và đẩy hay hút nam châm?", r"Theo định luật Lenz, dòng cảm ứng chống lại sự tăng từ thông khi lại gần.", r"Mặt đối diện trở thành cực Bắc ($N$) để **đẩy** nam châm ra, chống lại sự lại gần."),
    ],
    "phys-12-ctst-4": [
        _ex("Thông hiểu · Cấu tạo hạt nhân", r"Xác định số proton, neutron và số nucleon của hạt nhân Uranium ${}_{92}^{235}\text{U}$.", r"Số proton $Z = 92$, số khối $A = 235$, số neutron $N = A - Z$.", r"Có $92$ proton, $235 - 92 = 143$ neutron và tổng cộng $235$ nucleon."),
        _ex("Vận dụng · Bán kính hạt nhân", r"Biết bán kính hạt nhân tính gần đúng $R = 1{,}2\cdot 10^{-15}\cdot A^{1/3}\text{ (m)}$. Tính bán kính hạt nhân Carbon ${}^{12}\text{C}$ ($12^{1/3} \approx 2{,}289$).", r"Thế $A = 12$ vào công thức $R$.", r"$R \approx 1{,}2\cdot 10^{-15}\cdot 2{,}289 \approx 2{,}75\cdot 10^{-15}\text{ m} = 2{,}75\text{ fm}$."),
        _ex("Vận dụng cao · An toàn bức xạ & Định luật phóng xạ", r"Phòng thí nghiệm nhận lô mẫu phóng xạ ${}^{99}\text{Tc}$ ($T = 6\text{ giờ}$) có độ phóng xạ vượt mức an toàn $16$ lần. Cần lưu kho cách li tối thiểu bao lâu?", r"Cần giảm $16 = 2^4$ lần $\implies$ sau $4$ chu kì bán rã.", r"Thời gian cách li tối thiểu $t = 4 T = 4\cdot 6 = 24\text{ giờ}$."),
    ],
    "phys-12-cd-1": [
        _ex("Thông hiểu · Thang Kelvin & Celsius", r"Khoảng nhiệt độ hoạt động của siêu dẫn là $77\text{ K}$ (nhiệt độ nitơ lỏng). Đổi sang độ Celsius ($^\circ\text{C}$).", r"$t(^\circ\text{C}) = T(\text{K}) - 273{,}15$.", r"$t = 77 - 273{,}15 = -196{,}15^\circ\text{C}$."),
        _ex("Vận dụng · Cọ xát sinh nội năng", r"Thả một quả cầu thép $1\text{ kg}$ từ độ cao $46\text{ m}$ xuống cát mềm và dừng hẳn ($g = 10\text{ m/s}^2$). Giả sử $50\%$ cơ năng biến thành nội năng của quả cầu ($c = 460\text{ J/kg}\cdot\text{K}$). Tính độ tăng nhiệt độ quả cầu.", r"$0{,}5\cdot mgh = m c \Delta T$.", r"$\Delta T = \frac{0{,}5 \cdot 10 \cdot 46}{460} = 0{,}5^\circ\text{C}$."),
        _ex("Vận dụng cao · Tính nhiệt dung riêng thực hành", r"Đổ $200\text{ g}$ nước sôi $100^\circ\text{C}$ vào nhiệt lượng kế chứa $300\text{ g}$ nước ở $20^\circ\text{C}$ (bỏ qua trao đổi nhiệt với bình và môi trường). Tính nhiệt độ cân bằng.", r"Cùng chất nên $m_1(100 - t) = m_2(t - 20)$.", r"$200(100 - t) = 300(t - 20) \implies 500t = 26\,000 \implies t = 52^\circ\text{C}$."),
    ],
    "phys-12-cd-2": [
        _ex("Thông hiểu · Đẳng tích áp suất lốp xe", r"Lốp xe bơm căng lúc sáng sớm $17^\circ\text{C}$ đạt áp suất $2{,}9\text{ atm}$. Trưa nắng nhiệt độ khí trong lốp lên đến $47^\circ\text{C}$ (coi thể tích lốp không đổi). Tính áp suất lốp lúc trưa.", r"Đổi $T_1 = 290\text{ K}$, $T_2 = 320\text{ K}$, dùng $p_1/T_1 = p_2/T_2$.", r"$p_2 = 2{,}9\cdot \frac{320}{290} = 3{,}2\text{ atm}$."),
        _ex("Vận dụng · Hai bọt khí nổi lên", r"Một bọt khí từ đáy hồ sâu $10\text{ m}$ nổi lên mặt hồ (coi nhiệt độ không đổi, $p_0 = 10^5\text{ Pa}$, $\rho = 1000\text{ kg/m}^3$, $g = 10\text{ m/s}^2$). Thể tích bọt khí tăng lên bao nhiêu lần?", r"Áp suất ở đáy hồ $p_1 = p_0 + \rho g h = 2\cdot 10^5\text{ Pa}$.", r"Theo Boyle: $\frac{V_2}{V_1} = \frac{p_1}{p_0} = \frac{2\cdot 10^5}{10^5} = 2\text{ lần}$."),
        _ex("Vận dụng cao · Số mol và khối lượng riêng khí", r"Tính khối lượng riêng của khí Hiđrô ($M = 2\text{ g/mol}$) ở điều kiện chuẩn $T = 273\text{ K}$, $p = 1{,}013\cdot 10^5\text{ Pa}$.", r"Từ $pV = \frac{m}{M}RT \implies \rho = \frac{p M}{R T}$.", r"$\rho = \frac{1{,}013\cdot 10^5 \cdot 0{,}002}{8{,}31 \cdot 273} \approx 0{,}0893\text{ kg/m}^3$."),
    ],
    "phys-12-cd-3": [
        _ex("Thông hiểu · Lực từ lên dây dẫn", r"Đoạn dây dài $20\text{ cm}$ có dòng $5\text{ A}$ đặt vuông góc với cảm ứng từ $B = 0{,}3\text{ T}$. Tính độ lớn lực từ.", r"$\sin 90^\circ = 1 \implies F = B I l$.", r"$F = 0{,}3 \cdot 5 \cdot 0{,}2 = 0{,}3\text{ N}$."),
        _ex("Vận dụng · Dòng điện xoay chiều tạo nhiệt", r"Dòng điện xoay chiều $i = 4\sqrt{2}\cos(100\pi t)\text{ (A)}$ chạy qua điện trở $R = 25\;\Omega$ trong $2\text{ phút}$. Tính nhiệt lượng tỏa ra.", r"Tìm giá trị hiệu dụng $I = 4\text{ A}$, rồi áp dụng $Q = I^2 R t$.", r"$Q = 4^2 \cdot 25 \cdot 120 = 48\,000\text{ J} = 48\text{ kJ}$."),
        _ex("Vận dụng cao · Cảm ứng điện từ thanh chuyển động", r"Thanh kim loại dài $l = 0{,}4\text{ m}$ trượt đều tốc độ $v = 5\text{ m/s}$ trên hai ray song song vuông góc từ trường $B = 0{,}5\text{ T}$. Tính suất điện động cảm ứng xuất hiện ở hai đầu thanh.", r"$|e_c| = B l v \sin 90^\circ$.", r"$|e_c| = 0{,}5 \cdot 0{,}4 \cdot 5 = 1{,}0\text{ V}$."),
    ],
    "phys-12-cd-4": [
        _ex("Thông hiểu · Định luật bảo toàn số khối và điện tích", r"Hoàn thành phương trình phóng xạ $\alpha$: ${}_{88}^{226}\text{Ra} \to {}_2^4\text{He} + {}_Z^A\text{Rn}$. Tìm $A, Z$.", r"$A = 226 - 4$, $Z = 88 - 2$.", r"$A = 222$, $Z = 86$: hạt nhân con là Radon ${}_{86}^{222}\text{Rn}$."),
        _ex("Vận dụng · Phản ứng phân hạch Uranium", r"Mỗi phân hạch ${}^{235}\text{U}$ tỏa ra $200\text{ MeV}$. Nếu mỗi ngày lò phản ứng phân hạch hết $10^{20}$ hạt nhân ${}^{235}\text{U}$, công suất phát nhiệt trung bình bằng bao nhiêu?", r"$E = N\cdot 200\cdot 1{,}6\cdot 10^{-13}\text{ J}$, chia $t = 86\,400\text{ s}$.", r"$E = 3{,}2\cdot 10^9\text{ J} \implies P = \frac{3{,}2\cdot 10^9}{86\,400} \approx 37\,037\text{ W} \approx 37\text{ kW}$."),
        _ex("Vận dụng cao · Tỉ lệ số hạt con / mẹ phóng xạ", r"Chất phóng xạ $X$ ban đầu tinh khiết có chu kì bán rã $T$. Sau thời gian $t = 2T$, tỉ số giữa số hạt nhân con tạo thành và số hạt nhân mẹ còn lại bằng bao nhiêu?", r"$N_{\text{mẹ}} = N_0 \cdot 2^{-2} = N_0/4$; $N_{\text{con}} = N_0 - N_{\text{mẹ}} = \frac{3}{4}N_0$.", r"Tỉ số $\frac{N_{\text{con}}}{N_{\text{mẹ}}} = \frac{3/4}{1/4} = 3$."),
    ],
}


EXTRA_QUIZZES_10_12: Dict[str, List[Dict[str, Any]]] = {
    "phys-10-kntt-1": [
        _qz(r"Trong chuyển động thẳng biến đổi đều, đại lượng nào không đổi theo thời gian?", ["Vận tốc tức thời", "Độ dịch chuyển", "Gia tốc", "Tọa độ"], 2, r"Gia tốc $\vec{a}$ là hằng số khác $\vec{0}$."),
        _qz(r"Sự rơi tự do là chuyển động của vật chỉ chịu tác dụng của:", ["Lực cản không khí", "Trọng lực", "Lực đẩy Archimedes", "Lực ma sát"], 1, r"Rơi tự do chỉ chịu tác dụng của trọng lực."),
        _qz(r"Đồ thị vận tốc - thời gian của chuyển động thẳng nhanh dần đều không có tính chất nào?", ["Là đường thẳng xiên góc", "Diện tích dưới đường biểu diễn là độ dịch chuyển", "Nằm ngang song song trục $Ot$", "Độ dốc chính là gia tốc $a$"], 2, r"Đường nằm ngang ứng với chuyển động thẳng đều ($a=0$)."),
        _qz(r"Một vật rơi tự do từ độ cao $20\text{ m}$ ($g = 10\text{ m/s}^2$). Thời gian rơi là:", [r"$1\text{ s}$", r"$2\text{ s}$", r"$4\text{ s}$", r"$0{,}5\text{ s}$"], 1, r"$t = \sqrt{2h/g} = \sqrt{40/10} = 2\text{ s}$."),
    ],
    "phys-10-kntt-2": [
        _qz(r"Quỹ đạo của chuyển động ném ngang (bỏ qua sức cản) là:", ["Đường thẳng xiên", "Một nhánh parabol", "Đường tròn", "Đường xoắn ốc"], 1, r"Phương trình $y = \frac{g}{2v_0^2}x^2$ là một nhánh parabol."),
        _qz(r"Ở điểm cao nhất của quỹ đạo ném xiên, thành phần nào bằng $0$?", ["Vận tốc ngang $v_x$", "Vận tốc đứng $v_y$", "Gia tốc trọng trường $g$", "Tầm xa $L$"], 1, r"Tại đỉnh parabol, $v_y = 0$, chỉ còn $v_x = v_0\cos\alpha$."),
        _qz(r"Thời gian rơi của vật ném ngang từ độ cao $h$ phụ thuộc vào:", ["Khối lượng $m$", "Vận tốc ném ngang $v_0$", "Độ cao $h$ và gia tốc rơi tự do $g$", "Hình dạng vật"], 2, r"$t = \sqrt{2h/g}$, không phụ thuộc $v_0$ và $m$."),
        _qz(r"Góc ném xiên để tầm xa đạt giá trị lớn nhất (cùng độ cao ném và rơi) là:", [r"$30^\circ$", r"$45^\circ$", r"$60^\circ$", r"$90^\circ$"], 1, r"$\sin(2\alpha)$ đạt cực đại bằng $1$ tại $\alpha = 45^\circ$."),
    ],
    "phys-10-kntt-3": [
        _qz(r"Đại lượng đặc trưng cho mức quán tính của một vật là:", ["Thể tích", "Khối lượng", "Vận tốc", "Nhiệt độ"], 1, r"Vật khối lượng càng lớn thì mức quán tính càng lớn."),
        _qz(r"Công thức tính độ lớn lực ma sát trượt là:", [r"$F_{\text{mst}} = \mu N$", r"$F_{\text{mst}} = m g$", r"$F_{\text{mst}} = k\Delta l$", r"$F_{\text{mst}} = m a$"], 0, r"Lực ma sát trượt tỉ lệ thuận với áp lực $N$ vuông góc mặt tiếp xúc."),
        _qz(r"Đơn vị chuẩn SI của lực là:", [r"Joule ($\text{J}$)", r"Newton ($\text{N}$)", r"Watt ($\text{W}$)", r"Pascal ($\text{Pa}$)"], 1, r"$1\text{ N} = 1\text{ kg}\cdot\text{m/s}^2$."),
        _qz(r"Nếu hợp lực tác dụng lên một vật đang chuyển động đột nhiên bằng $0$ thì vật sẽ:", ["Dừng lại ngay lập tức", "Tiếp tục chuyển động thẳng đều", "Chuyển động chậm dần rồi dừng", "Quay tròn"], 1, r"Theo Định luật I Newton (Quán tính), vật giữ nguyên vận tốc."),
    ],
    "phys-10-kntt-4": [
        _qz(r"Công cơ học bằng $0$ khi góc giữa vectơ lực và độ dịch chuyển bằng:", [r"$0^\circ$", r"$45^\circ$", r"$90^\circ$", r"$180^\circ$"], 2, r"$\cos 90^\circ = 0 \implies A = Fs\cos 90^\circ = 0$."),
        _qz(r"Công suất đặc trưng cho:", ["Độ lớn của lực", "Tốc độ thực hiện công", "Năng lượng dự trữ", "Độ bền vật liệu"], 1, r"$P = A/t$ đo công thực hiện trong một đơn vị thời gian."),
        _qz(r"Động năng của vật tăng gấp mấy lần nếu khối lượng giữ nguyên và tốc độ tăng gấp đôi?", ["$2$ lần", "$4$ lần", "$8$ lần", "Không đổi"], 1, r"$W_{\text{đ}} = \frac{1}{2}mv^2$ tỉ lệ với bình phương tốc độ."),
        _qz(r"Trong hệ kín chỉ có trọng lực tác dụng (không ma sát), đại lượng được bảo toàn là:", ["Động năng", "Thế năng", "Tổng động năng và thế năng (Cơ năng)", "Vận tốc"], 2, r"Động năng tăng bao nhiêu thì thế năng giảm bấy nhiêu nên cơ năng không đổi."),
    ],
    "phys-10-ctst-1": [
        _qz(r"Hệ số góc của đường thẳng trên đồ thị độ dịch chuyển – thời gian ($d - t$) cho biết:", ["Gia tốc", "Vận tốc", "Quãng đường", "Lực tác dụng"], 1, r"$v = \frac{\Delta d}{\Delta t}$ chính là độ dốc của đường $d - t$."),
        _qz(r"Khi vật đổi chiều chuyển động trên đường thẳng, quãng đường và độ dịch chuyển có mối liên hệ:", ["$s = d$", "$s < d$", "$s > d$", "Luôn bằng $0$"], 2, r"Khi quay đầu đi ngược lại, tổng quãng đường $s$ luôn lớn hơn độ lớn độ dịch chuyển $|d|$."),
        _qz(r"Diện tích phần hình phẳng giới hạn bởi đồ thị $v - t$ và trục thời gian có giá trị bằng:", ["Gia tốc trung bình", "Độ dịch chuyển", "Vận tốc cực đại", "Công suất"], 1, r"Tích phân $d = \int v\,dt$ biểu diễn diện tích dưới đường $v - t$."),
        _qz(r"Chuyển động thẳng đều có đồ thị $v - t$ là:", ["Đường thẳng song song trục $Ot$", "Đường thẳng đi qua gốc tọa độ", "Đường parabol", "Đường tròn"], 0, r"Vận tốc không đổi theo thời gian."),
    ],
    "phys-10-ctst-2": [
        _qz(r"Trên Mặt Trăng có gia tốc trọng trường nhỏ hơn Trái Đất khoảng $6$ lần. Nếu ném cùng vận tốc và góc ném, tầm xa trên Mặt Trăng so với Trái Đất sẽ:", ["Nhỏ hơn $6$ lần", "Bằng nhau", "Lớn gấp $6$ lần", "Lớn gấp $36$ lần"], 2, r"$L \propto 1/g$, $g$ giảm $6$ lần thì $L$ tăng $6$ lần."),
        _qz(r"Trong chuyển động ném ngang, chuyển động chiếu lên phương ngang $Ox$ là:", ["Nhanh dần đều", "Chậm dần đều", "Thẳng đều", "Rơi tự do"], 2, r"Không có lực theo phương ngang (bỏ qua cản không khí) nên $v_x = v_0$ không đổi."),
        _qz(r"Khi có lực cản không khí, tầm xa ném xiên thực tế so với lí thuyết sẽ:", ["Lớn hơn", "Ngắn hơn và đỉnh quỹ đạo lệch về phía rơi", "Không đổi", "Gấp đôi"], 1, r"Lực cản làm tiêu hao động năng, giảm cả $H$ và $L$."),
        _qz(r"Hai vật ném ngang ở cùng độ cao với vận tốc đầu khác nhau $v_1 > v_2$. Vật nào chạm đất trước?", ["Vật $1$", "Vật $2$", "Chạm đất cùng một lúc", "Chưa đủ dữ kiện"], 2, r"Thời gian rơi chỉ phụ thuộc $h$ và $g$: $t = \sqrt{2h/g}$."),
    ],
    "phys-10-ctst-3": [
        _qz(r"Giới hạn mà vượt qua nó lò xo không thể phục hồi hình dạng ban đầu gọi là:", ["Giới hạn đo", "Giới hạn đàn hồi", "Độ cứng $k$", "Điểm cân bằng"], 1, r"Vượt giới hạn đàn hồi, vật bị biến dạng dẻo."),
        _qz(r"Lực đàn hồi của lò xo có độ lớn tỉ lệ thuận với:", ["Chiều dài ban đầu $l_0$", r"Độ biến dạng $|\Delta l|$", "Khối lượng lò xo", "Thể tích lò xo"], 1, r"Định luật Hooke: $F_{\text{đh}} = k|\Delta l|$."),
        _qz(r"Áp suất chất lỏng ở độ sâu $h$ trong bình hở tỉ lệ thuận với:", ["Diện tích đáy bình", r"Độ sâu $h$ và khối lượng riêng $\rho$", "Hình dạng bình", "Màu sắc chất lỏng"], 1, r"$\Delta p = \rho g h$ chỉ phụ thuộc độ sâu $h$, không phụ thuộc tiết diện bình."),
        _qz(r"Đơn vị chuẩn của độ cứng lò xo $k$ trong hệ SI là:", [r"$\text{N}\cdot\text{m}$", r"$\text{N/m}$", r"$\text{J/m}^2$", r"$\text{kg/s}$"], 1, r"$k = F / |\Delta l| \implies \text{N/m}$."),
    ],
    "phys-10-ctst-4": [
        _qz(r"Công thức liên hệ đúng giữa tốc độ dài $v$, tốc độ góc $\omega$ và bán kính quỹ đạo $R$ là:", [r"$v = \omega / R$", r"$v = \omega R$", r"$\omega = v R$", r"$v = \omega R^2$"], 1, r"$v = \omega R$."),
        _qz(r"Vectơ gia tốc hướng tâm trong chuyển động tròn đều luôn hướng:", ["Theo chiều tiếp tuyến", "Ra xa tâm quay", "Vào tâm quỹ đạo", "Ngược chiều vận tốc"], 2, r"Gia tốc hướng tâm luôn vuông góc $\vec{v}$ và hướng vào tâm."),
        _qz(r"Đổi góc $180^\circ$ sang đơn vị radian được:", [r"$\pi/2\text{ rad}$", r"$\pi\text{ rad}$", r"$2\pi\text{ rad}$", r"$\pi/4\text{ rad}$"], 1, r"$180^\circ = \pi\text{ rad}$."),
        _qz(r"Lực nào đóng vai trò lực hướng tâm giúp Mặt Trăng quay quanh Trái Đất?", ["Lực từ", "Lực tĩnh điện", "Lực hấp dẫn", "Lực đàn hồi"], 2, r"Lực vạn vật hấp dẫn giữ Mặt Trăng trên quỹ đạo."),
    ],
    "phys-10-cd-1": [
        _qz(r"Khi nói ô tô chạy $60\text{ km/h}$ theo hướng Bắc – Nam là đang đề cập đến:", ["Tốc độ trung bình", "Vận tốc", "Gia tốc", "Quãng đường"], 1, r"Vận tốc gồm cả độ lớn và hướng chuyển động."),
        _qz(r"Đơn vị $1\text{ m/s}$ tương đương bao nhiêu $\text{km/h}$?", [r"$3{,}6\text{ km/h}$", r"$1/3{,}6\text{ km/h}$", r"$36\text{ km/h}$", r"$60\text{ km/h}$"], 0, r"$1\text{ m/s} = 3{,}6\text{ km/h}$."),
        _qz(r"Thành phần vận tốc ngang $v_x$ của vật ném xiên (bỏ qua ma sát) sẽ:", ["Giảm dần đến $0$ ở đỉnh", "Tăng dần khi rơi xuống", "Không đổi suốt quá trình bay", "Bằng $0$"], 2, r"$v_x = v_0\cos\alpha = \text{const}$."),
        _qz(r"Nếu tăng vận tốc ném ngang lên gấp đôi ở cùng độ cao $h$ thì tầm xa $L$ sẽ:", ["Không đổi", "Tăng gấp đôi", "Tăng gấp 4", "Giảm một nửa"], 1, r"$L = v_0 \sqrt{2h/g} \propto v_0$."),
    ],
    "phys-10-cd-2": [
        _qz(r"Biểu thức quy tắc Moment lực đối với một trục quay cố định là:", ["$M = F / d$", r"$M = F \cdot d$", r"$M = F \cdot d^2$", "$M = d / F$"], 1, r"Moment lực bằng tích độ lớn lực với cánh tay đòn $d$."),
        _qz(r"Cánh tay đòn của lực đối với trục quay là:", ["Khoảng cách từ điểm đặt lực đến trục quay", "Khoảng cách từ trục quay đến giá của lực", "Chiều dài của thanh", "Độ lớn của lực"], 1, r"Cánh tay đòn là đoạn vuông góc hạ từ trục quay tới giá của lực."),
        _qz(r"Để tháo đai ốc bị rỉ chặt, người thợ thường lồng thêm ống thép nối dài tay cờ lê nhằm mục đích:", ["Giảm lực ma sát", "Tăng cánh tay đòn $d$ để tăng Moment quay", "Làm cờ lê nặng hơn", "Giảm góc xoay"], 1, r"Cùng lực ấn $F$, tăng $d$ làm tăng $M = Fd$."),
        _qz(r"Hợp lực của hai lực cùng độ lớn $F$ hợp với nhau góc $120^\circ$ có độ lớn bằng:", ["$2F$", r"$F\sqrt{2}$", "$F$", "$0$"], 2, r"Hai vectơ tạo hình thoi có tam giác đều nên độ lớn hợp lực đúng bằng $F$."),
    ],
    "phys-10-cd-3": [
        _qz(r"Hiệu suất $H$ của một động cơ luôn thỏa mãn điều kiện nào?", [r"$H > 100\%$", r"$H = 100\%$ với mọi máy", r"$0 < H < 100\%$", "$H < 0$"], 2, r"Luôn có hao phí năng lượng do ma sát và tỏa nhiệt nên công có ích nhỏ hơn công toàn phần."),
        _qz(r"$1\text{ mã lực (HP)}$ xấp xỉ bằng bao nhiêu Watt?", [r"$100\text{ W}$", r"$746\text{ W}$", r"$1000\text{ W}$", r"$3600\text{ W}$"], 1, r"$1\text{ HP} \approx 746\text{ W}$."),
        _qz(r"Khi một lực vuông góc với hướng chuyển động (như lực hướng tâm), công của lực đó bằng:", ["Lớn nhất", "Âm", "Bằng $0$", "Bằng động năng"], 2, r"$\cos 90^\circ = 0 \implies A = 0$."),
        _qz(r"Đơn vị $\text{kW.h}$ trên hóa đơn tiền điện là đơn vị đo của:", ["Công suất", "Cường độ dòng điện", "Năng lượng (Công điện)", "Hiệu suất"], 2, r"$\text{kW}\cdot\text{h} = \text{Công suất} \times \text{Thời gian} = \text{Năng lượng}$."),
    ],
    "phys-10-cd-4": [
        _qz(r"Biểu thức định nghĩa động lượng của một vật khối lượng $m$ chuyển động với vận tốc $\vec{v}$ là:", [r"$\vec{p} = m\vec{a}$", r"$\vec{p} = m\vec{v}$", r"$p = \frac{1}{2}mv^2$", r"$p = F\Delta t^2$"], 1, r"$\vec{p} = m\vec{v}$ là đại lượng vectơ cùng hướng với vận tốc."),
        _qz(r"Chuyển động bằng phản lực (như tên lửa bay trong chân không) hoạt động dựa trên:", ["Định luật Hooke", "Định luật bảo toàn động lượng", "Lực đẩy Archimedes", "Ma sát không khí"], 1, r"Khí phụt ra sau mang động lượng hướng xuống đẩy thân tên lửa tiến lên."),
        _qz(r"Trong va chạm mềm (hai vật dính vào nhau sau va chạm), đại lượng nào được bảo toàn?", ["Động năng", "Chỉ có động lượng", "Cơ năng", "Vận tốc từng vật"], 1, r"Hệ kín luôn bảo toàn động lượng; động năng có phần biến thành nhiệt."),
        _qz(r"Đơn vị của động lượng là:", [r"$\text{kg}\cdot\text{m/s}$", r"$\text{N/s}$", r"$\text{J}\cdot\text{m}$", r"$\text{kg/m}^2$"], 0, r"$\text{kg}\cdot\text{m/s}$ (tương đương $\text{N}\cdot\text{s}$)."),
    ],
    "phys-11-ctst-1": [
        _qz(r"Trong dao động điều hòa, khi động năng giảm thì:", ["Thế năng giảm theo", "Thế năng tăng tương ứng sao cho tổng không đổi", "Cơ năng giảm", "Biên độ tăng"], 1, r"$W = W_{\text{đ}} + W_t = \text{const}$."),
        _qz(r"Chu kì biến thiên của động năng và thế năng là:", ["Bằng chu kì li độ $T$", "Bằng $T/2$", "Bằng $2T$", "Không tuần hoàn"], 1, r"Động năng và thế năng biến thiên tuần hoàn với tần số $2f$, chu kì $T/2$."),
        _qz(r"Dao động tắt dần là dao động có:", ["Biên độ giảm dần theo thời gian do lực cản", "Tần số tăng dần", "Chu kì tăng gấp đôi", "Pha ban đầu bằng $0$"], 0, r"Ma sát làm tiêu hao cơ năng thành nhiệt khiến biên độ giảm dần."),
        _qz(r"Ứng dụng nào sau đây sử dụng hiện tượng cộng hưởng?", ["Giảm xóc ô tô", "Hộp đàn ghi-ta khuếch đại âm thanh", "Cửa đóng tự động", "Phanh đĩa"], 1, r"Hộp cộng hưởng đàn ghi-ta khuếch đại dao động không khí trùng tần số dây."),
    ],
    "phys-11-ctst-2": [
        _qz(r"Trong thí nghiệm Young về giao thoa ánh sáng, công thức khoảng vân $i$ là:", [r"$i = \frac{\lambda a}{D}$", r"$i = \frac{\lambda D}{a}$", r"$i = \frac{a D}{\lambda}$", r"$i = \lambda a D$"], 1, r"$i = \frac{\lambda D}{a}$."),
        _qz(r"Khoảng cách giữa hai nút sóng liên tiếp trong sóng dừng bằng:", [r"$\lambda$", r"$\lambda / 2$", r"$\lambda / 4$", r"$2\lambda$"], 1, r"Hai nút hoặc hai bụng liên tiếp cách nhau nửa bước sóng $\lambda/2$."),
        _qz(r"Tại vị trí vân tối trên màn giao thoa Young, hiệu đường đi sóng ánh sáng bằng:", [r"Số nguyên lần $\lambda$", r"Số bán nguyên lần $\lambda$: $(k + 0{,}5)\lambda$", "$0$", r"$\lambda/4$"], 1, r"Hai sóng tới triệt tiêu nhau khi ngược pha: $\Delta d = (k + 0{,}5)\lambda$."),
        _qz(r"Ánh sáng đơn sắc nào sau đây có bước sóng lớn nhất trong chân không?", ["Tím", "Lam", "Lục", "Đỏ"], 3, r"Ánh sáng đỏ có bước sóng lớn nhất ($\approx 0{,}64 - 0{,}76\;\mu\text{m}$)."),
    ],
    "phys-11-ctst-3": [
        _qz(r"Công thức liên hệ hiệu điện thế $U$ giữa hai bản tụ phẳng cách nhau $d$ trong điện trường đều $E$ là:", ["$U = E / d$", r"$U = E \cdot d$", r"$E = U \cdot d$", "$U = E d^2$"], 1, r"$U = E d$."),
        _qz(r"Đơn vị chuẩn của điện dung $C$ là:", [r"Vôn ($\text{V}$)", r"Culông ($\text{C}$)", r"Fara ($\text{F}$)", r"Ôm ($\Omega$)"], 2, r"$1\text{ F} = 1\text{ C/V}$."),
        _qz(r"Khi ghép song song hai tụ điện giống nhau điện dung $C_0$, điện dung bộ tụ bằng:", ["$C_0 / 2$", "$2 C_0$", "$C_0$", "$4 C_0$"], 1, r"$C_{//} = C_1 + C_2 = 2C_0$."),
        _qz(r"Công của lực điện trường khi điện tích dịch chuyển theo đường cong kín bất kì luôn bằng:", ["$q E d$", "Lớn nhất", "Bằng $0$", "Âm"], 2, r"Trường tĩnh điện là trường thế nên công trên đường cong kín luôn bằng $0$."),
    ],
    "phys-11-ctst-4": [
        _qz(r"Đường đặc trưng Vôn–Ampe của vật dẫn kim loại ở nhiệt độ không đổi có dạng là:", ["Đường parabol", "Đường thẳng đi qua gốc tọa độ", "Đường tròn", "Đường hypebol"], 1, r"Tuân theo định luật Ohm $I = U/R$ nên $I(U)$ là đường thẳng tuyến tính qua gốc."),
        _qz(r"Định luật Joule–Lenz cho biết nhiệt lượng tỏa ra trên điện trở $R$ tỉ lệ thuận với:", ["Cường độ dòng điện $I$", "Bình phương cường độ dòng điện $I^2$", "Căn bậc hai của $I$", "Nghịch đảo của $R$"], 1, r"$Q = I^2 R t$."),
        _qz(r"Biến trở NTC có đặc điểm gì khi nhiệt độ tăng?", ["Điện trở tăng tuyến tính", "Điện trở giảm mạnh", "Không dẫn điện", "Phát sáng"], 1, r"Nhiệt điện trở bán dẫn NTC giảm mạnh điện trở khi nóng lên."),
        _qz(r"Biện pháp hiệu quả nhất để giảm hao phí điện năng khi truyền tải điện đi xa là:", ["Dùng dây dẫn bằng sắt", "Tăng điện áp truyền tải", "Giảm tiết diện dây", "Dùng pin mặt trời tại trạm"], 1, r"$P_{\text{hp}} = \frac{P^2 R}{U^2}$ nên tăng $U$ làm giảm hao phí theo bình phương."),
    ],
    "phys-11-cd-1": [
        _qz(r"Trong phương trình $x = A\cos(\omega t + \varphi)$, đại lượng $(\omega t + \varphi)$ gọi là:", ["Biên độ", "Pha ban đầu", "Pha dao động ở thời điểm $t$", "Tần số góc"], 2, r"Pha dao động xác định trạng thái (li độ và chiều chuyển động) tại thời điểm $t$."),
        _qz(r"Gia tốc trong dao động điều hòa luôn:", ["Cùng hướng với vận tốc", "Hướng về vị trí cân bằng", "Có độ lớn không đổi", "Bằng $0$ ở biên"], 1, r"$a = -\omega^2 x$ luôn trái dấu $x$, tức hướng về VTCB $x=0$."),
        _qz(r"Hệ thức đúng liên hệ giữa chu kì $T$ và tần số $f$ là:", ["$T = f$", r"$T = 2\pi f$", "$T = 1 / f$", "$T = f^2$"], 2, r"$T = 1/f$."),
        _qz(r"Khi vật đi qua vị trí cân bằng, đại lượng nào đạt độ lớn cực đại?", ["Li độ", "Gia tốc", "Lực kéo về", "Tốc độ"], 3, r"Tại VTCB $x = 0$, $a = 0$, $F = 0$, còn tốc độ $|v| = v_{\max} = \omega A$."),
    ],
    "phys-11-cd-2": [
        _qz(r"Sóng dọc có phương dao động của các phần tử môi trường:", ["Vuông góc phương truyền sóng", "Trùng với phương truyền sóng", "Thẳng đứng hướng xuống", "Tạo thành vòng tròn"], 1, r"Ví dụ sóng âm trong không khí, sóng nén dãn trên lò xo."),
        _qz(r"Sóng âm **không** thể truyền được trong môi trường nào?", ["Chất rắn", "Chất lỏng", "Chất khí", "Chân không"], 3, r"Sóng cơ học đòi hỏi môi trường đàn hồi vật chất nên không truyền qua chân không."),
        _qz(r"Bước sóng $\lambda$ là quãng đường sóng truyền đi được trong:", ["$1$ giây", "$1$ phút", "Một chu kì $T$", "Nửa chu kì"], 2, r"$\lambda = v T = v/f$."),
        _qz(r"Độ to của âm gắn liền với đặc trưng vật lí nào của sóng âm?", ["Tần số âm", "Mức cường độ âm", "Tốc độ âm", "Bước sóng"], 1, r"Độ cao ứng với tần số; độ to gắn liền với mức cường độ âm $L$."),
    ],
    "phys-11-cd-3": [
        _qz(r"Khi tăng khoảng cách giữa hai điện tích điểm lên gấp $3$ lần thì lực tương tác Coulomb giữa chúng:", ["Tăng $3$ lần", "Giảm $3$ lần", "Giảm $9$ lần", "Tăng $9$ lần"], 2, r"$F \propto 1/r^2$, $r$ tăng $3$ lần thì $F$ giảm $3^2 = 9$ lần."),
        _qz(r"Quy ước chiều đường sức điện trường của một điện tích dương cô lập là:", ["Hướng vào điện tích", "Hướng từ điện tích ra vô cực", "Tạo thành vòng tròn khép kín", "Song song nhau đều"], 1, r"Đường sức điện xuất phát từ điện tích dương (ra xa) và kết thúc ở điện tích âm."),
        _qz(r"Thế năng điện của điện tích $q$ đặt tại điểm có điện thế $V$ là:", ["$W_t = V/q$", "$W_t = q V$", "$W_t = q^2 V$", "$W_t = E q$"], 1, r"$W_t = q V$."),
        _qz(r"Cường độ điện trường tại một điểm được đo bằng đơn vị:", [r"$\text{J/C}$", r"$\text{V/m}$ (hoặc $\text{N/C}$)", r"$\text{N}\cdot\text{m}$", r"$\text{F/m}$"], 1, r"$E = F/q = U/d$ nên đơn vị là $\text{N/C}$ hay $\text{V/m}$."),
    ],
    "phys-11-cd-4": [
        _qz(r"Chiều quy ước của dòng điện chạy qua dây dẫn kim loại là:", ["Chiều chuyển động của electron", "Chiều chuyển động có hướng của điện tích dương", "Từ cực âm sang cực dương ngoài mạch", "Ngẫu nhiên"], 1, r"Quy ước từ cực dương qua mạch ngoài về cực âm (ngược chiều electron)."),
        _qz(r"Suất điện động $\xi$ của nguồn điện đo khả năng:", ["Tích trữ điện tích", "Thực hiện công của lực lạ dịch chuyển điện tích dương qua nguồn", "Cản trở dòng điện", "Phát sóng vô tuyến"], 1, r"$\xi = A_{\text{lạ}} / q$."),
        _qz(r"Khi đoản mạch ($R_N = 0$), cường độ dòng điện chạy qua nguồn $(\xi, r)$ bằng:", [r"$0$", r"$\xi / r$", r"$\xi \cdot r$", r"$r / \xi$"], 1, r"$I = \xi / (0 + r) = \xi/r$, dễ gây cháy nổ chập điện."),
        _qz(r"Công suất tiêu thụ của đoạn mạch thuần trở có dòng $I$ và hiệu điện thế $U$ là:", ["$P = U/I$", "$P = U I$", "$P = I^2/R$", "$P = U^2 R$"], 1, r"$P = U I = I^2 R = U^2/R$."),
    ],
    "phys-12-kntt-1": [
        _qz(r"Độ biến thiên nội năng trong Định luật I Nhiệt động lực học có biểu thức:", [r"$\Delta U = A - Q$", r"$\Delta U = A + Q$", r"$\Delta U = A \cdot Q$", r"$\Delta U = Q / A$"], 1, r"$\Delta U = A + Q$ (với quy ước vật nhận nhiệt $Q>0$, nhận công $A>0$)."),
        _qz(r"Ở áp suất chuẩn, nhiệt độ nước đá đang tan trên thang Kelvin là:", [r"$0\text{ K}$", r"$100\text{ K}$", r"$273{,}15\text{ K}$", r"$373{,}15\text{ K}$"], 2, r"$0^\circ\text{C} \leftrightarrow 273{,}15\text{ K}$."),
        _qz(r"Trong quá trình chất lỏng đang sôi ở áp suất không đổi, nhiệt độ của chất lỏng:", ["Tăng liên tục", "Giảm dần", "Không đổi dù vẫn nhận nhiệt", "Tăng gấp đôi"], 2, r"Nhiệt lượng nhận được dùng để phá vỡ liên kết hóa hơi (ẩn nhiệt hóa hơi)."),
        _qz(r"Nội năng của một khối khí lí tưởng phụ thuộc vào:", ["Chỉ thể tích", "Chỉ nhiệt độ", "Hình dạng bình chứa", "Vận tốc bay của bình"], 1, r"Khí lí tưởng bỏ qua thế năng tương tác nên nội năng chỉ gồm động năng tỉ lệ $T$."),
    ],
    "phys-12-kntt-2": [
        _qz(r"Quá trình đẳng nhiệt của một lượng khí xác định tuân theo định luật Boyle:", [r"$p/V = \text{const}$", r"$p\cdot V = \text{const}$", r"$V/T = \text{const}$", r"$p/T = \text{const}$"], 1, r"Áp suất tỉ lệ nghịch với thể tích khi nhiệt độ không đổi."),
        _qz(r"Trên hệ tọa độ $(p - V)$, đường đẳng nhiệt có dạng là:", ["Đường thẳng qua gốc", "Đường tròn", "Đường hypebol", "Đường thẳng song song trục $OV$"], 2, r"$p = \text{const}/V$ là đồ thị nhánh hypebol."),
        _qz(r"Trong phương trình Clapeyron $pV = nRT$, hằng số khí lí tưởng $R$ bằng:", [r"$1{,}38\cdot 10^{-23}\text{ J/K}$", r"$8{,}31\text{ J/(mol}\cdot\text{K)}$", r"$6{,}02\cdot 10^{23}\text{ mol}^{-1}$", r"$9{,}81\text{ m/s}^2$"], 1, r"$R \approx 8{,}31\text{ J/(mol}\cdot\text{K)}$."),
        _qz(r"Nếu tăng nhiệt độ tuyệt đối $T$ của khí lí tưởng lên $4$ lần thì tốc độ căn quân phương phân tử $v_{\text{rms}}$ sẽ:", ["Tăng $4$ lần", "Tăng $2$ lần", "Giảm $2$ lần", "Không đổi"], 1, r"$v_{\text{rms}} \propto \sqrt{T}$ nên $T$ tăng $4$ lần thì tốc độ tăng $2$ lần."),
    ],
    "phys-12-kntt-3": [
        _qz(r"Đơn vị đo của từ thông $\Phi$ là:", [r"Tesla ($\text{T}$)", r"Weber ($\text{Wb}$)", r"Henry ($\text{H}$)", r"Ampe ($\text{A}$)"], 1, r"$1\text{ Wb} = 1\text{ T}\cdot\text{m}^2$."),
        _qz(r"Hiện tượng cảm ứng điện từ xuất hiện trong mạch kín khi:", ["Từ trường cực mạnh và không đổi", "Từ thông qua mạch kín biến thiên theo thời gian", "Khung dây đứng yên trong từ trường đều", "Mạch không khép kín"], 1, r"Điều kiện cần và đủ là sự biến thiên từ thông $\Delta\Phi \ne 0$."),
        _qz(r"Máy biến áp hoạt động được với dòng điện nào sau đây?", ["Dòng một chiều pin khô không đổi", "Dòng điện xoay chiều biến thiên", "Mọi loại dòng điện", "Chỉ dòng siêu dẫn"], 1, r"Máy biến áp cần từ thông biến thiên liên tục do dòng xoay chiều tạo ra."),
        _qz(r"Cường độ dòng điện hiệu dụng $I$ liên hệ với biên độ cực đại $I_0$ bằng công thức:", ["$I = 2 I_0$", r"$I = I_0 / \sqrt{2}$", r"$I = I_0 \sqrt{2}$", "$I = I_0 / 2$"], 1, r"$I = I_0 / \sqrt{2}$."),
    ],
    "phys-12-kntt-4": [
        _qz(r"Hạt nhân nguyên tử được cấu tạo từ hai loại hạt cơ bản nào?", ["Electron và proton", "Proton và neutron", "Electron và neutron", "Photon và electron"], 1, r"Proton mang điện $+e$ và neutron không mang điện gọi chung là nucleon."),
        _qz(r"Quá trình phóng xạ có chịu ảnh hưởng bởi nhiệt độ hoặc áp suất cao bên ngoài không?", ["Tăng nhanh khi đun nóng", "Giảm khi nén áp suất cao", "Hoàn toàn tự phát, không phụ thuộc ngoại cảnh", "Chỉ xảy ra trong chân không"], 2, r"Phóng xạ có bản chất biến đổi nội tại bên trong hạt nhân."),
        _qz(r"Tia phóng xạ nào có bản chất là sóng điện từ năng lượng cực cao, đâm xuyên mạnh nhất?", [r"Tia $\alpha$", r"Tia $\beta^-$", r"Tia $\beta^+$", r"Tia $\gamma$"], 3, r"Tia gamma ($\gamma$) là photon năng lượng rất lớn, không bị lệch trong điện/từ trường."),
        _qz(r"Hằng số phóng xạ $\lambda$ liên hệ với chu kì bán rã $T$ theo hệ thức:", [r"$\lambda = \frac{\ln 2}{T}$", r"$\lambda = T\ln 2$", r"$\lambda = 1 / T$", r"$\lambda = 2T$"], 0, r"$\lambda = \frac{\ln 2}{T} \approx \frac{0{,}693}{T}$."),
    ],
    "phys-12-ctst-1": [
        _qz(r"Theo mô hình động học phân tử, chất khí dễ bị nén hơn chất lỏng và chất rắn vì:", ["Phân tử khí nhỏ hơn nhiều", "Khoảng cách giữa các phân tử khí rất lớn so với kích thước chúng", "Khí không có trọng lượng", "Phân tử khí đứng yên"], 1, r"Các phân tử khí ở xa nhau và tương tác yếu."),
        _qz(r"Nhiệt độ là thước đo trực tiếp của:", ["Khối lượng phân tử", "Động năng tịnh tiến trung bình của phân tử", "Áp suất khí quyển", "Thế năng đàn hồi"], 1, r"$E_{\text{đ}} = \frac{3}{2}k_B T$."),
        _qz(r"Trong thí nghiệm đo nhiệt nóng chảy riêng của nước đá, đại lượng cần giữ cố định trong suốt quá trình tan là:", ["Thể tích nước", r"Nhiệt độ hỗn hợp nước và đá ở $0^\circ\text{C}$", "Khối lượng nước lỏng", "Áp suất bằng $0$"], 1, r"Hỗn hợp đá đang tan giữ nguyên $0^\circ\text{C}$."),
        _qz(r"Khi vật truyền nhiệt ra môi trường ngoài thì trong phương trình $\Delta U = A + Q$, dấu của $Q$ là:", ["$Q > 0$", "$Q < 0$", "$Q = 0$", "Tùy khối lượng"], 1, r"Vật mất nhiệt (tỏa nhiệt) nên $Q < 0$."),
    ],
    "phys-12-ctst-2": [
        _qz(r"Nguyên nhân gây ra áp suất chất khí lên thành bình chứa là:", ["Trọng lực đè xuống", "Vô số va chạm đàn hồi của phân tử khí lên thành bình", "Lực đẩy tĩnh điện", "Lực hút giữa các phân tử"], 1, r"Mỗi va chạm truyền xung lượng tạo nên lực ép trung bình lên diện tích thành."),
        _qz(r"Trong bình kín thể tích không đổi, nếu tăng nhiệt độ tuyệt đối lên gấp đôi thì áp suất:", ["Giảm một nửa", "Tăng gấp đôi", "Tăng gấp 4", "Không đổi"], 1, r"Quá trình đẳng tích $p \propto T$."),
        _qz(r"Phương trình áp suất động học phân tử khí lí tưởng là:", [r"$p = \frac{1}{3} n m v^2_{\text{rms}}$", "$p = n m v^2$", r"$p = \frac{3}{2} k T$", "$p = m g h$"], 0, r"$p = \frac{1}{3} n m \overline{v^2} = \frac{2}{3} n E_{\text{đ}}$."),
        _qz(r"Hằng số Boltzmann $k_B$ liên hệ với $R$ và $N_A$ qua biểu thức:", [r"$k_B = R \cdot N_A$", "$k_B = R / N_A$", "$k_B = N_A / R$", "$k_B = R^2$"], 1, r"$k_B = \frac{R}{N_A} \approx 1{,}38\cdot 10^{-23}\text{ J/K}$."),
    ],
    "phys-12-ctst-3": [
        _qz(r"Độ lớn suất điện động cảm ứng tỉ lệ thuận với:", ["Độ lớn từ thông", "Tốc độ biến thiên của từ thông", "Điện trở mạch", "Diện tích xung quanh"], 1, r"Định luật Faraday: $|e_c| = \left|\frac{\Delta\Phi}{\Delta t}\right|$."),
        _qz(r"Sóng điện từ là:", ["Sóng dọc", r"Sóng ngang có $\vec{E} \perp \vec{B} \perp \vec{v}$", "Sóng chỉ truyền trong kim loại", "Sóng âm thanh"], 1, r"Sóng điện từ là sóng ngang và truyền được trong chân không."),
        _qz(r"Tốc độ truyền sóng điện từ trong chân không xấp xỉ:", [r"$340\text{ m/s}$", r"$3\cdot 10^8\text{ m/s}$", r"$3\cdot 10^5\text{ m/s}$", r"$1500\text{ m/s}$"], 1, r"Bằng tốc độ ánh sáng $c \approx 3\cdot 10^8\text{ m/s}$."),
        _qz(r"Bộ phận biến đổi cơ năng thành điện năng nhờ cảm ứng điện từ trong tuabin thủy điện là:", ["Ắc quy", "Máy phát điện xoay chiều", "Tụ điện", "Biến trở"], 1, r"Rotor quay tạo từ thông biến thiên qua cuộn dây stator."),
    ],
    "phys-12-ctst-4": [
        _qz(r"Hai hạt nhân được gọi là đồng vị khi chúng có:", ["Cùng số khối $A$, khác $Z$", "Cùng số proton $Z$, khác số neutron $N$", "Cùng số neutron $N$", "Cùng khối lượng"], 1, r"Đồng vị có cùng $Z$ (cùng vị trí trong bảng tuần hoàn) nhưng khác $A$."),
        _qz(r"Lực giữ các proton và neutron liên kết chặt chẽ trong hạt nhân là:", ["Lực hấp dẫn", "Lực tĩnh điện", "Lực tương tác mạnh (lực hạt nhân)", "Lực ma sát"], 2, r"Lực hạt nhân là lực hút cực mạnh tầm ngắn ($\sim 10^{-15}\text{ m}$)."),
        _qz(r"Tia $\beta^-$ thực chất là chùm hạt gì phóng ra từ hạt nhân?", ["Hạt nhân Heli", "Electron tốc độ cao", "Proton", "Neutron"], 1, r"Trong phân rã $\beta^-$, một neutron biến thành proton kèm theo $e^-$ và phản neutrino."),
        _qz(r"Nguyên tắc an toàn bức xạ cơ bản (ALARA) gồm ba yếu tố nào?", ["Thời gian ngắn – Khoảng cách xa – Che chắn tốt", "Đóng kín cửa – Tắt đèn – Uống nước", "Tăng áp suất – Giảm nhiệt độ", "Chạy nhanh – Đeo kính râm"], 0, r"Giảm thời gian tiếp xúc, tăng khoảng cách tới nguồn và dùng vật liệu che chắn như chì."),
    ],
    "phys-12-cd-1": [
        _qz(r"Nhiệt độ không tuyệt đối ($0\text{ K}$) ứng với giá trị nào trên thang Celsius?", [r"$0^\circ\text{C}$", r"$-100^\circ\text{C}$", r"$-273{,}15^\circ\text{C}$", r"$-373^\circ\text{C}$"], 2, r"$0\text{ K} = -273{,}15^\circ\text{C}$."),
        _qz(r"Hai cách làm thay đổi nội năng của một vật là:", ["Thực hiện công và truyền nhiệt", "Đốt nóng và sơn màu", "Đo khối lượng và thể tích", "Đưa lên cao và xoay tròn"], 0, r"Nội năng thay đổi qua công $A$ hoặc nhiệt lượng $Q$."),
        _qz(r"Nhiệt dung riêng của một chất là nhiệt lượng cần để $1\text{ kg}$ chất đó:", ["Nóng chảy hoàn toàn", "Hóa hơi hoàn toàn", r"Tăng nhiệt độ thêm $1\text{ K}$ ($1^\circ\text{C}$)", r"Tăng thêm $100^\circ\text{C}$"], 2, r"$c = \frac{Q}{m\Delta T}$."),
        _qz(r"Nước có nhiệt dung riêng rất lớn ($\approx 4200\text{ J/kg}\cdot\text{K}$) giúp:", ["Sôi cực nhanh", "Làm dịu biến động khí hậu ven biển và làm chất tản nhiệt tốt", "Không đóng băng", "Dẫn điện tốt"], 1, r"Nước hấp thụ hoặc tỏa nhiều nhiệt mà nhiệt độ thay đổi chậm."),
    ],
    "phys-12-cd-2": [
        _qz(r"Hệ thức đúng của Định luật Boyle đối với khí lí tưởng ở nhiệt độ không đổi là:", ["$p_1 V_1 = p_2 V_2$", "$p_1 / V_1 = p_2 / V_2$", "$p_1 + V_1 = p_2 + V_2$", "$p_1 V_2 = p_2 V_1$"], 0, r"$p V = \text{const}$."),
        _qz(r"Một khối khí xác định biến đổi từ trạng thái $1$ sang trạng thái $2$ thỏa mãn phương trình:", [r"$\frac{p_1 V_1}{T_1} = \frac{p_2 V_2}{T_2}$", "$p_1 V_1 T_1 = p_2 V_2 T_2$", r"$\frac{p_1 T_1}{V_1} = \frac{p_2 T_2}{V_2}$", "$p_1/T_1 = V_2/T_2$"], 0, r"Phương trình trạng thái khí lí tưởng."),
        _qz(r"Số phân tử có trong $1\text{ mol}$ bất kì chất khí lí tưởng nào bằng:", [r"Số Avogadro $N_A \approx 6{,}02\cdot 10^{23}$", "$8{,}31$", "$22{,}4$", "$10^5$"], 0, r"$1\text{ mol}$ luôn chứa $N_A = 6{,}02\cdot 10^{23}$ hạt."),
        _qz(r"Ở áp suất không đổi, khi làm lạnh một quả bóng cao su kín xuống nhiệt độ rất thấp thì thể tích bóng sẽ:", ["Tăng mạnh", "Giảm xuống", "Không đổi", "Nổ tung"], 1, r"Theo định luật Charles $V \propto T$, nhiệt độ giảm thì thể tích thu nhỏ lại."),
    ],
    "phys-12-cd-3": [
        _qz(r"Đơn vị đo cảm ứng từ $B$ trong hệ SI là:", [r"Weber ($\text{Wb}$)", r"Tesla ($\text{T}$)", r"Vôn ($\text{V}$)", r"Culông ($\text{C}$)"], 1, r"$B$ đo bằng Tesla ($\text{T}$)."),
        _qz(r"Xác định chiều lực từ tác dụng lên đoạn dây dẫn mang dòng điện đặt trong từ trường dùng quy tắc nào?", ["Bàn tay phải", "Bàn tay trái", "Tam giác lực", "Đòn bẩy"], 1, r"Quy tắc bàn tay trái cho biết hướng của lực từ $\vec{F}$."),
        _qz(r"Khi góc hợp bởi đoạn dây mang dòng $I$ và vectơ cảm ứng từ $\vec{B}$ bằng $0^\circ$ (song song), lực từ tác dụng lên dây có độ lớn:", ["Cực đại $BIl$", "Bằng $0$", "Bằng $BIl/2$", "Hướng thẳng đứng"], 1, r"$\sin 0^\circ = 0 \implies F = 0$."),
        _qz(r"Cấu tạo cơ bản của máy biến áp gồm:", ["Hai nam châm đứng yên", "Hai cuộn dây sơ cấp, thứ cấp quấn trên chung lõi thép kĩ thuật", "Một tụ điện và điện trở", "Một bóng bán dẫn"], 1, r"Lõi thép dẫn từ thông biến thiên từ cuộn sơ cấp sang thứ cấp."),
    ],
    "phys-12-cd-4": [
        _qz(r"Phản ứng **nhiệt hạch** là quá trình:", ["Phân tách hạt nhân nặng như Uranium", "Tổng hợp hai hạt nhân nhẹ thành hạt nhân nặng hơn ở nhiệt độ cực cao", r"Tự phát ra tia $\alpha$", "Chiếu tia X vào kim loại"], 1, r"Phản ứng nhiệt hạch xảy ra trong lòng Mặt Trời và các ngôi sao."),
        _qz(r"Phản ứng **phân hạch** dây chuyền có kiểm soát được ứng dụng trong:", ["Pin điện thoại", "Nhà máy điện hạt nhân", "Lò vi sóng", "Máy chụp X-quang"], 1, r"Các thanh điều khiển hấp thụ bớt neutron giữ hệ số nhân $k = 1$."),
        _qz(r"Công thức Einstein liên hệ giữa khối lượng và năng lượng là:", [r"$E = \frac{1}{2}mc^2$", "$E = m c^2$", "$E = m c$", "$E = m/c^2$"], 1, r"$E = mc^2$ với $c \approx 3\cdot 10^8\text{ m/s}$."),
        _qz(r"Để so sánh mức độ bền vững giữa các hạt nhân khác nhau, người ta dựa vào:", [r"Độ hụt khối $\Delta m$", r"Năng lượng liên kết riêng ($W_{\text{lk}}/A$)", "Số neutron $N$", "Bán kính hạt nhân"], 1, r"Năng lượng liên kết riêng càng lớn thì hạt nhân càng bền vững."),
    ],
}


def apply_all_phys10_12_enrichment(lessons: List[Dict[str, Any]]) -> None:
    """Enrich all 32 non-KNTT11 Physics lessons (Grade 10, 11 CTST/CD, 12)."""
    for lesson in lessons:
        lid = lesson.get("id", "")
        if lid in THEORY_VISUAL_APPEND_10_12:
            lesson["theory_markdown"] = lesson["theory_markdown"].rstrip() + THEORY_VISUAL_APPEND_10_12[lid]
        if lid in EXTRA_EXERCISES_10_12:
            existing_ex = lesson.setdefault("exercises", [])
            existing_ex.extend(EXTRA_EXERCISES_10_12[lid])
        if lid in EXTRA_QUIZZES_10_12:
            existing_q = lesson.setdefault("quiz", [])
            existing_q.extend(EXTRA_QUIZZES_10_12[lid])
