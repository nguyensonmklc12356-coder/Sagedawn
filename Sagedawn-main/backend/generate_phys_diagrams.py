"""Generate crisp, educational SVG diagrams for Physics 10, 11, 12 lessons in backend/uploads/phys_diag."""
import html
import re
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent / "uploads" / "phys_diag"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def wrap_svg(title: str, body: str, footer: str) -> str:
    safe_title = html.escape(title)
    safe_footer = html.escape(footer)
    safe_body = re.sub(r"&(?!amp;|lt;|gt;|quot;|apos;|#)", "&amp;", body)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 340" width="640" height="340" font-family="'Segoe UI', Arial, sans-serif">
  <rect width="640" height="340" rx="14" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="2"/>
  <g stroke="#F1F5F9" stroke-width="1">
    <line x1="80" y1="36" x2="80" y2="288"/><line x1="160" y1="36" x2="160" y2="288"/>
    <line x1="240" y1="36" x2="240" y2="288"/><line x1="320" y1="36" x2="320" y2="288"/>
    <line x1="400" y1="36" x2="400" y2="288"/><line x1="480" y1="36" x2="480" y2="288"/>
    <line x1="560" y1="36" x2="560" y2="288"/>
    <line x1="24" y1="72" x2="616" y2="72"/><line x1="24" y1="126" x2="616" y2="126"/>
    <line x1="24" y1="180" x2="616" y2="180"/><line x1="24" y1="234" x2="616" y2="234"/>
  </g>
  <rect x="18" y="10" width="604" height="28" rx="8" fill="#EFF6FF"/>
  <text x="320" y="29" text-anchor="middle" font-size="14" font-weight="700" fill="#1E3A8A">{safe_title}</text>
  {safe_body}
  <rect x="18" y="296" width="604" height="32" rx="8" fill="#F8FAFC" stroke="#CBD5E1"/>
  <text x="320" y="317" text-anchor="middle" font-size="13" font-weight="700" fill="#0F172A">{safe_footer}</text>
</svg>'''


DIAGRAMS = {
    "bai5_conang.svg": wrap_svg(
        "ĐỒ THỊ CHUYỂN HÓA ĐỘNG NĂNG (Wđ) VÀ THẾ NĂNG (Wt)",
        """
        <line x1="70" y1="252" x2="570" y2="252" stroke="#475569" stroke-width="2"/>
        <line x1="320" y1="54" x2="320" y2="266" stroke="#475569" stroke-width="2"/>
        <line x1="120" y1="84" x2="520" y2="84" stroke="#EA580C" stroke-width="3" stroke-dasharray="8 5"/>
        <text x="530" y="89" font-size="14" font-weight="700" fill="#EA580C">W = const</text>
        <path d="M 120 84 Q 320 420 520 84" fill="none" stroke="#2563EB" stroke-width="3.5"/>
        <text x="455" y="140" font-size="14" font-weight="700" fill="#2563EB">Wt = ½kx²</text>
        <path d="M 120 252 Q 320 -84 520 252" fill="none" stroke="#059669" stroke-width="3.5"/>
        <text x="335" y="122" font-size="14" font-weight="700" fill="#059669">Wđ = ½mv²</text>
        <circle cx="179" cy="168" r="5.5" fill="#0F172A"/><circle cx="461" cy="168" r="5.5" fill="#0F172A"/>
        <text x="115" y="274" text-anchor="middle" font-size="13" font-weight="700" fill="#334155">−A</text>
        <text x="179" y="274" text-anchor="middle" font-size="12" font-weight="700" fill="#0F172A">−A/√2</text>
        <text x="320" y="274" text-anchor="middle" font-size="13" font-weight="700" fill="#334155">O</text>
        <text x="461" y="274" text-anchor="middle" font-size="12" font-weight="700" fill="#0F172A">+A/√2</text>
        <text x="520" y="274" text-anchor="middle" font-size="13" font-weight="700" fill="#334155">+A</text>
        """,
        "W = Wđ + Wt = ½kA² = ½mω²A²  |  Tại |x| = A/√2 thì Wđ = Wt = W/2",
    ),
    "bai6_conghuong.svg": wrap_svg(
        "DAO ĐỘNG TẮT DẦN & ĐƯỜNG CONG CỘNG HƯỞNG CƠ HỌC",
        """
        <line x1="50" y1="168" x2="290" y2="168" stroke="#64748B" stroke-width="1.8"/>
        <line x1="50" y1="62" x2="50" y2="262" stroke="#64748B" stroke-width="1.8"/>
        <path d="M 50 74 Q 170 112 285 152" fill="none" stroke="#F97316" stroke-width="1.8" stroke-dasharray="5 4"/>
        <path d="M 50 262 Q 170 224 285 184" fill="none" stroke="#F97316" stroke-width="1.8" stroke-dasharray="5 4"/>
        <path d="M 50 74 C 70 74, 76 250, 96 250 C 116 250, 122 100, 142 100 C 162 100, 168 228, 188 228 C 208 228, 214 122, 234 122 C 254 122, 260 202, 282 174" fill="none" stroke="#2563EB" stroke-width="3"/>
        <text x="170" y="60" text-anchor="middle" font-size="13" font-weight="700" fill="#1D4ED8">Dao động tắt dần</text>
        <line x1="320" y1="48" x2="320" y2="280" stroke="#CBD5E1" stroke-width="2"/>
        <line x1="350" y1="258" x2="600" y2="258" stroke="#64748B" stroke-width="1.8"/>
        <line x1="350" y1="62" x2="350" y2="258" stroke="#64748B" stroke-width="1.8"/>
        <line x1="470" y1="74" x2="470" y2="258" stroke="#EA580C" stroke-width="2" stroke-dasharray="5 4"/>
        <path d="M 358 246 Q 435 236 470 78 Q 505 236 590 250" fill="none" stroke="#0D9488" stroke-width="3.5"/>
        <path d="M 358 250 Q 430 242 470 156 Q 510 242 590 254" fill="none" stroke="#94A3B8" stroke-width="2.2" stroke-dasharray="5 3"/>
        <circle cx="470" cy="78" r="6" fill="#EA580C"/>
        <text x="470" y="62" text-anchor="middle" font-size="13" font-weight="700" fill="#C2410C">Đỉnh cộng hưởng (f = f₀)</text>
        <text x="470" y="275" text-anchor="middle" font-size="13" font-weight="700" fill="#C2410C">f₀</text>
        """,
        "Cộng hưởng xảy ra khi tần số ngoại lực f = f₀ · Ma sát càng nhỏ đỉnh càng nhọn",
    ),
    "bai9_songngang_doc.svg": wrap_svg(
        "SO SÁNH SÓNG NGANG, SÓNG DỌC & CƯỜNG ĐỘ SÓNG CẦU",
        """
        <text x="160" y="62" text-anchor="middle" font-size="13" font-weight="700" fill="#0F766E">SÓNG NGANG (⊥ phương truyền)</text>
        <path d="M 40 120 C 75 65, 105 65, 140 120 C 175 175, 205 175, 240 120 C 265 82, 285 82, 305 120" fill="none" stroke="#0D9488" stroke-width="3.5"/>
        <line x1="35" y1="120" x2="310" y2="120" stroke="#64748B" stroke-width="1.5"/>
        <text x="160" y="196" text-anchor="middle" font-size="13" font-weight="700" fill="#1D4ED8">SÓNG DỌC (∥ phương truyền)</text>
        <rect x="40" y="210" width="265" height="58" rx="10" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
        <g stroke="#1D4ED8" stroke-width="2.4">
          <line x1="56" y1="220" x2="56" y2="258"/><line x1="63" y1="220" x2="63" y2="258"/><line x1="70" y1="220" x2="70" y2="258"/>
          <line x1="94" y1="220" x2="94" y2="258"/><line x1="118" y1="220" x2="118" y2="258"/>
          <line x1="140" y1="220" x2="140" y2="258"/><line x1="147" y1="220" x2="147" y2="258"/><line x1="154" y1="220" x2="154" y2="258"/>
          <line x1="180" y1="220" x2="180" y2="258"/><line x1="206" y1="220" x2="206" y2="258"/>
          <line x1="230" y1="220" x2="230" y2="258"/><line x1="237" y1="220" x2="237" y2="258"/><line x1="244" y1="220" x2="244" y2="258"/>
          <line x1="274" y1="220" x2="274" y2="258"/>
        </g>
        <line x1="335" y1="50" x2="335" y2="280" stroke="#CBD5E1" stroke-width="2"/>
        <circle cx="390" cy="165" r="11" fill="#EA580C"/>
        <path d="M 455 102 A 85 85 0 0 1 455 228" fill="none" stroke="#0D9488" stroke-width="3"/>
        <path d="M 540 65 A 150 150 0 0 1 540 265" fill="none" stroke="#2563EB" stroke-width="3"/>
        <text x="480" y="75" font-size="13" font-weight="700" fill="#0F766E">I = P / (4πr²)</text>
        <text x="480" y="255" font-size="12" font-weight="700" fill="#1D4ED8">r tăng 2 ⇒ I giảm 4</text>
        """,
        "Sóng cơ truyền năng lượng (không truyền vật chất) · Chân không không truyền âm",
    ),
    "bai11_thang_song_dt.svg": wrap_svg(
        "THANG SÓNG ĐIỆN TỪ (c = λ·f ≈ 3·10⁸ m/s) & VECTƠ E ⊥ B ⊥ v",
        """
        <rect x="34" y="64" width="90" height="72" rx="8" fill="#DBEAFE" stroke="#60A5FA"/><text x="79" y="104" text-anchor="middle" font-size="12" font-weight="700" fill="#1E40AF">Vô tuyến</text>
        <rect x="130" y="64" width="90" height="72" rx="8" fill="#FEE2E2" stroke="#F87171"/><text x="175" y="104" text-anchor="middle" font-size="12" font-weight="700" fill="#991B1B">Hồng ngoại</text>
        <rect x="226" y="64" width="90" height="72" rx="8" fill="#FEF3C7" stroke="#F59E0B"/><text x="271" y="104" text-anchor="middle" font-size="12" font-weight="700" fill="#92400E">Ánh sáng</text>
        <rect x="322" y="64" width="90" height="72" rx="8" fill="#EDE9FE" stroke="#A78BFA"/><text x="367" y="104" text-anchor="middle" font-size="12" font-weight="700" fill="#5B21B6">Tử ngoại</text>
        <rect x="418" y="64" width="90" height="72" rx="8" fill="#CCFBF1" stroke="#2DD4BF"/><text x="463" y="104" text-anchor="middle" font-size="12" font-weight="700" fill="#0F766E">Tia X</text>
        <rect x="514" y="64" width="92" height="72" rx="8" fill="#D1FAE5" stroke="#34D399"/><text x="560" y="104" text-anchor="middle" font-size="12" font-weight="700" fill="#065F46">Tia Gamma</text>
        <text x="36" y="54" font-size="12" font-weight="700" fill="#2563EB">← Bước sóng λ tăng (km → pm)</text>
        <text x="604" y="54" text-anchor="end" font-size="12" font-weight="700" fill="#EA580C">Tần số f &amp; Năng lượng tăng →</text>
        <line x1="120" y1="220" x2="540" y2="220" stroke="#334155" stroke-width="2"/>
        <path d="M 120 220 C 165 155, 205 155, 250 220 C 295 285, 335 285, 380 220 C 425 155, 465 155, 510 220" fill="none" stroke="#EA580C" stroke-width="3"/>
        <path d="M 120 220 C 175 256, 215 252, 250 220 C 285 188, 325 188, 380 220 C 420 248, 465 248, 510 220" fill="none" stroke="#2563EB" stroke-width="2.8" stroke-dasharray="6 3"/>
        <text x="546" y="224" font-size="12" font-weight="700" fill="#0F172A">v truyền</text>
        <text x="205" y="164" font-size="12" font-weight="700" fill="#C2410C">E (Điện trường)</text>
        <text x="305" y="274" font-size="12" font-weight="700" fill="#1D4ED8">B (Từ trường)</text>
        """,
        "Sóng điện từ là sóng ngang (E ⊥ B ⊥ v), truyền được trong chân không với tốc độ c",
    ),
    "bai13_songdung.svg": wrap_svg(
        "SÓNG DỪNG: HAI ĐẦU CỐ ĐỊNH VS MỘT ĐẦU TỰ DO",
        """
        <text x="165" y="60" text-anchor="middle" font-size="13" font-weight="700" fill="#1D4ED8">Hai đầu cố định: l = k·(λ/2)</text>
        <line x1="45" y1="120" x2="295" y2="120" stroke="#94A3B8" stroke-width="1.5" stroke-dasharray="4 4"/>
        <path d="M 45 120 Q 86 64 128 120 Q 170 176 212 120 Q 254 64 295 120" fill="none" stroke="#2563EB" stroke-width="3"/>
        <path d="M 45 120 Q 86 176 128 120 Q 170 64 212 120 Q 254 176 295 120" fill="none" stroke="#93C5FD" stroke-width="2" stroke-dasharray="4 3"/>
        <circle cx="45" cy="120" r="5.5" fill="#E11D48"/><circle cx="128" cy="120" r="5.5" fill="#E11D48"/>
        <circle cx="212" cy="120" r="5.5" fill="#E11D48"/><circle cx="295" cy="120" r="5.5" fill="#E11D48"/>
        <text x="170" y="206" text-anchor="middle" font-size="12.5" font-weight="700" fill="#E11D48">k bụng sóng · (k + 1) nút sóng</text>
        <line x1="325" y1="48" x2="325" y2="280" stroke="#CBD5E1" stroke-width="2"/>
        <text x="475" y="60" text-anchor="middle" font-size="13" font-weight="700" fill="#C2410C">1 cố định, 1 tự do: l = (2k+1)·(λ/4)</text>
        <line x1="355" y1="120" x2="595" y2="120" stroke="#94A3B8" stroke-width="1.5" stroke-dasharray="4 4"/>
        <path d="M 355 120 Q 415 64 475 120 Q 535 176 595 152" fill="none" stroke="#EA580C" stroke-width="3"/>
        <path d="M 355 120 Q 415 176 475 120 Q 535 64 595 88" fill="none" stroke="#FDBA74" stroke-width="2" stroke-dasharray="4 3"/>
        <circle cx="355" cy="120" r="5.5" fill="#E11D48"/><circle cx="475" cy="120" r="5.5" fill="#E11D48"/>
        <circle cx="595" cy="152" r="5.5" fill="#059669"/>
        <text x="475" y="206" text-anchor="middle" font-size="12.5" font-weight="700" fill="#059669">Đầu tự do luôn là Bụng sóng</text>
        """,
        "Nút ↔ Nút = λ/2   |   Bụng ↔ Bụng = λ/2   |   Nút ↔ Bụng liền kề = λ/4",
    ),
    "bai14_tonghop_song.svg": wrap_svg(
        "TỔNG HỢP CÔNG THỨC SÓNG CƠ — GIAO THOA — SÓNG DỪNG",
        """
        <rect x="34" y="54" width="276" height="102" rx="12" fill="#F0FDFA" stroke="#0D9488" stroke-width="2"/>
        <text x="172" y="78" text-anchor="middle" font-size="13" font-weight="700" fill="#0F766E">1. SÓNG CƠ ĐƠN (λ = v/f)</text>
        <text x="172" y="102" text-anchor="middle" font-size="12.5" fill="#0F172A">Δφ = 2πd/λ</text>
        <text x="172" y="124" text-anchor="middle" font-size="12" fill="#334155">Cùng pha: d = kλ | Ngược pha: (k+½)λ</text>
        <text x="172" y="144" text-anchor="middle" font-size="12" fill="#334155">Khoảng n đỉnh sóng liên tiếp = (n−1)λ</text>

        <rect x="330" y="54" width="276" height="102" rx="12" fill="#EFF6FF" stroke="#2563EB" stroke-width="2"/>
        <text x="468" y="78" text-anchor="middle" font-size="13" font-weight="700" fill="#1D4ED8">2. GIAO THOA &amp; KHE Y-ÂNG</text>
        <text x="468" y="102" text-anchor="middle" font-size="12.5" fill="#0F172A">d₂ − d₁ = kλ (CĐ) · (k+½)λ (CT)</text>
        <text x="468" y="124" text-anchor="middle" font-size="12" fill="#334155">Đếm CĐ trên S₁S₂: −S₁S₂/λ &lt; k &lt; S₁S₂/λ</text>
        <text x="468" y="144" text-anchor="middle" font-size="12" fill="#334155">Ánh sáng: i = λD/a · x_sáng = k·i</text>

        <rect x="34" y="172" width="276" height="104" rx="12" fill="#FFF7ED" stroke="#EA580C" stroke-width="2"/>
        <text x="172" y="196" text-anchor="middle" font-size="13" font-weight="700" fill="#C2410C">3. SÓNG ĐIỆN TỪ (c = 3·10⁸ m/s)</text>
        <text x="172" y="220" text-anchor="middle" font-size="12.5" fill="#0F172A">λ = c / f  (hoặc λ = c·T)</text>
        <text x="172" y="242" text-anchor="middle" font-size="12" fill="#334155">Đổi đơn vị: 1 MHz = 10⁶ Hz; 1 nm = 10⁻⁹ m</text>
        <text x="172" y="262" text-anchor="middle" font-size="12" fill="#334155">Sóng ngang: E ⊥ B ⊥ v</text>

        <rect x="330" y="172" width="276" height="104" rx="12" fill="#FEF2F2" stroke="#DC2626" stroke-width="2"/>
        <text x="468" y="196" text-anchor="middle" font-size="13" font-weight="700" fill="#B91C1C">4. SÓNG DỪNG TRÊN DÂY / ỐNG</text>
        <text x="468" y="220" text-anchor="middle" font-size="12.5" fill="#0F172A">2 đầu cố định: l = k·(λ/2)</text>
        <text x="468" y="242" text-anchor="middle" font-size="12" fill="#334155">1 tự do, 1 cố định: l = (2k+1)·(λ/4)</text>
        <text x="468" y="262" text-anchor="middle" font-size="12" fill="#334155">1 bó sóng = λ/2 · Nút đến bụng = λ/4</text>
        """,
        "Kiểm tra đồng nhất đơn vị (mm, cm, m; Hz, MHz) trước khi thay vào công thức",
    ),
    "bai15_ong_conghuong.svg": wrap_svg(
        "THỰC HÀNH ĐO TỐC ĐỘ TRUYỀN ÂM BẰNG ỐNG CỘNG HƯỞNG",
        """
        <rect x="70" y="92" width="440" height="104" rx="8" fill="#F8FAFC" stroke="#475569" stroke-width="2.5"/>
        <rect x="395" y="95" width="22" height="98" fill="#64748B" stroke="#334155" stroke-width="2"/>
        <line x1="417" y1="144" x2="560" y2="144" stroke="#334155" stroke-width="6"/>
        <circle cx="48" cy="144" r="18" fill="#EA580C"/>
        <text x="48" y="149" text-anchor="middle" font-size="12" font-weight="700" fill="#FFFFFF">Loa</text>
        <path d="M 70 104 Q 145 144 235 144 Q 325 144 395 144" fill="none" stroke="#2563EB" stroke-width="3"/>
        <path d="M 70 184 Q 145 144 235 144 Q 325 144 395 144" fill="none" stroke="#93C5FD" stroke-width="2.2" stroke-dasharray="5 3"/>
        <circle cx="235" cy="144" r="6" fill="#E11D48"/>
        <circle cx="395" cy="144" r="6" fill="#E11D48"/>
        <line x1="235" y1="224" x2="395" y2="224" stroke="#059669" stroke-width="2.6"/>
        <text x="315" y="244" text-anchor="middle" font-size="13" font-weight="700" fill="#059669">l₂ − l₁ = λ/2 (Khử sai số miệng ống)</text>
        <text x="105" y="78" font-size="12" font-weight="700" fill="#1D4ED8">Miệng ống (Bụng âm to nhất)</text>
        <text x="406" y="78" text-anchor="middle" font-size="12" font-weight="700" fill="#E11D48">Pít-tông dịch chuyển (Nút)</text>
        """,
        "Bước sóng λ = 2·(l₂ − l₁)   ⇒   Tốc độ âm v = λ·f = 2f(l₂ − l₁)",
    ),
    "bai20_dienthe.svg": wrap_svg(
        "ĐIỆN THẾ V_M VÀ HIỆU ĐIỆN THẾ U_MN DỌC ĐƯỜNG SỨC ĐIỆN",
        """
        <rect x="64" y="60" width="16" height="196" rx="4" fill="#EF4444"/>
        <text x="72" y="274" text-anchor="middle" font-size="13" font-weight="700" fill="#DC2626">Bản (+)</text>
        <rect x="560" y="60" width="16" height="196" rx="4" fill="#2563EB"/>
        <text x="568" y="274" text-anchor="middle" font-size="13" font-weight="700" fill="#1D4ED8">Bản (−)</text>
        <line x1="92" y1="110" x2="548" y2="110" stroke="#EA580C" stroke-width="2.2"/>
        <line x1="92" y1="158" x2="548" y2="158" stroke="#EA580C" stroke-width="2.2"/>
        <line x1="92" y1="206" x2="548" y2="206" stroke="#EA580C" stroke-width="2.2"/>
        <line x1="175" y1="68" x2="175" y2="246" stroke="#0D9488" stroke-width="2.2" stroke-dasharray="5 4"/>
        <line x1="320" y1="68" x2="320" y2="246" stroke="#0D9488" stroke-width="2.2" stroke-dasharray="5 4"/>
        <line x1="465" y1="68" x2="465" y2="246" stroke="#0D9488" stroke-width="2.2" stroke-dasharray="5 4"/>
        <text x="175" y="58" text-anchor="middle" font-size="12.5" font-weight="700" fill="#0F766E">V_M = 120 V</text>
        <text x="320" y="58" text-anchor="middle" font-size="12.5" font-weight="700" fill="#0F766E">V_P = 60 V</text>
        <text x="465" y="58" text-anchor="middle" font-size="12.5" font-weight="700" fill="#0F766E">V_N = 0 V</text>
        <circle cx="175" cy="158" r="7" fill="#0F172A"/><text x="186" y="150" font-size="13" font-weight="700" fill="#0F172A">M</text>
        <circle cx="465" cy="158" r="7" fill="#0F172A"/><text x="476" y="150" font-size="13" font-weight="700" fill="#0F172A">N</text>
        """,
        "Dọc chiều đường sức E: Điện thế GIẢM dần · U_MN = V_M − V_N = A_MN/q = E·d",
    ),
    "bai22_dong_electron.svg": wrap_svg(
        "MÔ HÌNH VI MÔ DÒNG ĐIỆN TRONG DÂY KIM LOẠI (I = S·n·v·|e|)",
        """
        <rect x="68" y="84" width="504" height="136" rx="16" fill="#FFF7ED" stroke="#EA580C" stroke-width="3"/>
        <rect x="52" y="82" width="18" height="140" rx="4" fill="#EF4444"/><text x="61" y="158" text-anchor="middle" font-size="16" font-weight="700" fill="#FFFFFF">+</text>
        <rect x="570" y="82" width="18" height="140" rx="4" fill="#2563EB"/><text x="579" y="158" text-anchor="middle" font-size="16" font-weight="700" fill="#FFFFFF">−</text>
        <g>
          <circle cx="140" cy="120" r="14" fill="#FED7AA" stroke="#EA580C" stroke-width="2"/><text x="140" y="125" text-anchor="middle" font-size="14" font-weight="700" fill="#C2410C">+</text>
          <circle cx="240" cy="120" r="14" fill="#FED7AA" stroke="#EA580C" stroke-width="2"/><text x="240" y="125" text-anchor="middle" font-size="14" font-weight="700" fill="#C2410C">+</text>
          <circle cx="340" cy="120" r="14" fill="#FED7AA" stroke="#EA580C" stroke-width="2"/><text x="340" y="125" text-anchor="middle" font-size="14" font-weight="700" fill="#C2410C">+</text>
          <circle cx="440" cy="120" r="14" fill="#FED7AA" stroke="#EA580C" stroke-width="2"/><text x="440" y="125" text-anchor="middle" font-size="14" font-weight="700" fill="#C2410C">+</text>
          <circle cx="520" cy="120" r="14" fill="#FED7AA" stroke="#EA580C" stroke-width="2"/><text x="520" y="125" text-anchor="middle" font-size="14" font-weight="700" fill="#C2410C">+</text>
          <circle cx="140" cy="184" r="14" fill="#FED7AA" stroke="#EA580C" stroke-width="2"/><text x="140" y="189" text-anchor="middle" font-size="14" font-weight="700" fill="#C2410C">+</text>
          <circle cx="240" cy="184" r="14" fill="#FED7AA" stroke="#EA580C" stroke-width="2"/><text x="240" y="189" text-anchor="middle" font-size="14" font-weight="700" fill="#C2410C">+</text>
          <circle cx="340" cy="184" r="14" fill="#FED7AA" stroke="#EA580C" stroke-width="2"/><text x="340" y="189" text-anchor="middle" font-size="14" font-weight="700" fill="#C2410C">+</text>
          <circle cx="440" cy="184" r="14" fill="#FED7AA" stroke="#EA580C" stroke-width="2"/><text x="440" y="189" text-anchor="middle" font-size="14" font-weight="700" fill="#C2410C">+</text>
          <circle cx="520" cy="184" r="14" fill="#FED7AA" stroke="#EA580C" stroke-width="2"/><text x="520" y="189" text-anchor="middle" font-size="14" font-weight="700" fill="#C2410C">+</text>
        </g>
        <g fill="#2563EB">
          <circle cx="190" cy="152" r="9"/><circle cx="290" cy="146" r="9"/><circle cx="390" cy="158" r="9"/><circle cx="485" cy="148" r="9"/>
        </g>
        <text x="320" y="68" text-anchor="middle" font-size="13" font-weight="700" fill="#B45309">Chiều quy ước dòng điện I &amp; Điện trường E →</text>
        <text x="320" y="252" text-anchor="middle" font-size="13" font-weight="700" fill="#1D4ED8">← Electron tự do (e⁻) dịch chuyển ngược chiều điện trường với vận tốc trôi v</text>
        """,
        "I = Δq/Δt = S·n·v·|e|   |   1 mAh = 3,6 C   |   Số electron N = (I·t)/|e|",
    ),
    "bai24_nguondien_om.svg": wrap_svg(
        "MẠCH KÍN NGUỒN ĐIỆN (ξ, r) & ĐỒ THỊ ĐỘ GIẢM THẾ U_N(I)",
        """
        <rect x="64" y="74" width="220" height="168" rx="10" fill="none" stroke="#334155" stroke-width="3"/>
        <rect x="128" y="226" width="92" height="32" fill="#FFFFFF" stroke="#EA580C" stroke-width="2" stroke-dasharray="4 3"/>
        <line x1="162" y1="220" x2="162" y2="264" stroke="#EF4444" stroke-width="4"/>
        <line x1="184" y1="230" x2="184" y2="254" stroke="#2563EB" stroke-width="4"/>
        <text x="174" y="278" text-anchor="middle" font-size="12.5" font-weight="700" fill="#C2410C">Nguồn (ξ, r)</text>
        <rect x="132" y="58" width="84" height="30" rx="6" fill="#EFF6FF" stroke="#2563EB" stroke-width="2.4"/>
        <text x="174" y="78" text-anchor="middle" font-size="13" font-weight="700" fill="#1D4ED8">Biến trở R_N</text>
        <circle cx="284" cy="156" r="16" fill="#FFFFFF" stroke="#059669" stroke-width="2.4"/>
        <text x="284" y="161" text-anchor="middle" font-size="13" font-weight="700" fill="#059669">A</text>
        <line x1="330" y1="54" x2="330" y2="278" stroke="#CBD5E1" stroke-width="2"/>
        <line x1="365" y1="248" x2="590" y2="248" stroke="#64748B" stroke-width="2"/>
        <line x1="365" y1="68" x2="365" y2="248" stroke="#64748B" stroke-width="2"/>
        <line x1="365" y1="90" x2="565" y2="248" stroke="#0D9488" stroke-width="3.5"/>
        <text x="350" y="94" font-size="13" font-weight="700" fill="#C2410C">ξ</text>
        <text x="550" y="268" font-size="12.5" font-weight="700" fill="#DC2626">I_ngắn = ξ/r</text>
        <text x="460" y="138" font-size="13.5" font-weight="700" fill="#0F766E">U_N = ξ − I·r</text>
        """,
        "I = ξ / (R_N + r)   ·   Mạch hở (I = 0): U = ξ   ·   Đoản mạch (R_N = 0): I = ξ/r",
    ),
    "bai25_congsuat.svg": wrap_svg(
        "CÔNG SUẤT MẠCH NGOÀI CỰC ĐẠI KHI R_N = r & HIỆU SUẤT NGUỒN",
        """
        <line x1="88" y1="248" x2="560" y2="248" stroke="#475569" stroke-width="2"/>
        <line x1="88" y1="58" x2="88" y2="248" stroke="#475569" stroke-width="2"/>
        <path d="M 88 248 Q 165 74 245 74 Q 345 74 545 200" fill="none" stroke="#EA580C" stroke-width="3.6"/>
        <line x1="245" y1="74" x2="245" y2="248" stroke="#2563EB" stroke-width="2" stroke-dasharray="6 4"/>
        <line x1="88" y1="74" x2="245" y2="74" stroke="#2563EB" stroke-width="1.6" stroke-dasharray="5 4"/>
        <circle cx="245" cy="74" r="6" fill="#2563EB"/>
        <text x="260" y="68" font-size="13.5" font-weight="700" fill="#1D4ED8">P_N max = ξ² / (4r)</text>
        <text x="245" y="268" text-anchor="middle" font-size="13" font-weight="700" fill="#1D4ED8">R_N = r (Hiệu suất H = 50%)</text>
        <text x="550" y="268" font-size="13" font-weight="700" fill="#475569">R_N (Ω)</text>
        """,
        "A = UIt  ·  P = UI = I²R = U²/R  ·  1 kW.h = 3,6·10⁶ J  ·  H = R_N/(R_N + r)",
    ),
    "bai26_do_pin.svg": wrap_svg(
        "THỰC HÀNH ĐO SUẤT ĐIỆN ĐỘNG (ξ) & ĐIỆN TRỞ TRONG (r) CỦA PIN",
        """
        <rect x="64" y="70" width="230" height="170" rx="10" fill="none" stroke="#334155" stroke-width="2.6"/>
        <rect x="108" y="54" width="60" height="28" rx="4" fill="#EFF6FF" stroke="#2563EB" stroke-width="2"/>
        <text x="138" y="73" text-anchor="middle" font-size="12" font-weight="700" fill="#1D4ED8">R₀ bảo vệ</text>
        <rect x="194" y="54" width="66" height="28" rx="4" fill="#FFF7ED" stroke="#EA580C" stroke-width="2"/>
        <text x="227" y="73" text-anchor="middle" font-size="12" font-weight="700" fill="#C2410C">Biến trở</text>
        <circle cx="294" cy="154" r="15" fill="#FFFFFF" stroke="#059669" stroke-width="2.2"/><text x="294" y="159" text-anchor="middle" font-size="13" font-weight="700" fill="#059669">A</text>
        <circle cx="179" cy="166" r="15" fill="#FFFFFF" stroke="#0284C7" stroke-width="2.2"/><text x="179" y="171" text-anchor="middle" font-size="13" font-weight="700" fill="#0284C7">V</text>
        <line x1="100" y1="166" x2="164" y2="166" stroke="#0284C7" stroke-width="1.8"/><line x1="194" y1="166" x2="258" y2="166" stroke="#0284C7" stroke-width="1.8"/>
        <text x="179" y="262" text-anchor="middle" font-size="12.5" font-weight="700" fill="#0F172A">Mắc R₀ nối tiếp tránh đoản mạch</text>
        <line x1="330" y1="50" x2="330" y2="278" stroke="#CBD5E1" stroke-width="2"/>
        <line x1="365" y1="248" x2="590" y2="248" stroke="#64748B" stroke-width="2"/>
        <line x1="365" y1="68" x2="365" y2="248" stroke="#64748B" stroke-width="2"/>
        <line x1="365" y1="90" x2="570" y2="160" stroke="#059669" stroke-width="3.2"/>
        <line x1="365" y1="105" x2="495" y2="248" stroke="#DC2626" stroke-width="3.2" stroke-dasharray="6 4"/>
        <text x="480" y="114" font-size="12.5" font-weight="700" fill="#059669">Pin mới (r nhỏ, ít dốc)</text>
        <text x="452" y="196" font-size="12.5" font-weight="700" fill="#DC2626">Pin cũ (r lớn, dốc gắt)</text>
        """,
        "U = ξ − I·r  |  Giao trục tung (I=0) là ξ; độ dốc |ΔU/ΔI| chính là điện trở trong r",
    ),
    "l10_roi_tu_do.svg": wrap_svg(
        "CHUYỂN ĐỘNG THẲNG BIẾN ĐỔI ĐỀU & SỰ RƠI TỰ DO",
        """
        <line x1="65" y1="246" x2="310" y2="246" stroke="#475569" stroke-width="2"/>
        <line x1="65" y1="58" x2="65" y2="246" stroke="#475569" stroke-width="2"/>
        <path d="M 65 212 L 280 78" fill="none" stroke="#2563EB" stroke-width="3.5"/>
        <polygon points="65,246 65,212 240,103 240,246" fill="#DBEAFE" fill-opacity="0.55"/>
        <text x="152" y="200" text-anchor="middle" font-size="13" font-weight="700" fill="#1D4ED8">Diện tích = Quãng đường s</text>
        <text x="165" y="102" font-size="13" font-weight="700" fill="#1D4ED8">Độ dốc = Gia tốc a</text>
        <line x1="335" y1="48" x2="335" y2="280" stroke="#CBD5E1" stroke-width="2"/>
        <line x1="375" y1="62" x2="585" y2="62" stroke="#334155" stroke-width="4"/>
        <line x1="480" y1="62" x2="480" y2="262" stroke="#94A3B8" stroke-width="2" stroke-dasharray="5 4"/>
        <circle cx="480" cy="84" r="10" fill="#EA580C"/><text x="500" y="88" font-size="12" font-weight="700" fill="#0F172A">t = 1s: h₁ = 5m</text>
        <circle cx="480" cy="148" r="10" fill="#EA580C"/><text x="500" y="152" font-size="12" font-weight="700" fill="#0F172A">t = 2s: h₂ = 20m</text>
        <circle cx="480" cy="242" r="10" fill="#EA580C"/><text x="500" y="246" font-size="12" font-weight="700" fill="#0F172A">t = 3s: h₃ = 45m</text>
        """,
        "v = v₀ + at · d = v₀t + ½at² · v² − v₀² = 2ad   |   Rơi tự do: h = ½gt², v = gt",
    ),
    "l10_nem_xien.svg": wrap_svg(
        "CHUYỂN ĐỘNG NÉM XIÊN & LỰC CẢN KHÔNG KHÍ",
        """
        <line x1="45" y1="248" x2="595" y2="248" stroke="#334155" stroke-width="2.5"/>
        <path d="M 75 248 Q 315 24 555 248" fill="none" stroke="#2563EB" stroke-width="3.2" stroke-dasharray="7 4"/>
        <path d="M 75 248 Q 275 68 450 248" fill="none" stroke="#EA580C" stroke-width="3.2"/>
        <line x1="315" y1="136" x2="315" y2="248" stroke="#059669" stroke-width="2" stroke-dasharray="4 3"/>
        <circle cx="200" cy="148" r="8" fill="#EA580C"/>
        <line x1="200" y1="148" x2="262" y2="148" stroke="#059669" stroke-width="2.8"/>
        <line x1="200" y1="148" x2="200" y2="100" stroke="#DC2626" stroke-width="2.8"/>
        <text x="268" y="152" font-size="12.5" font-weight="700" fill="#059669">vₓ = const</text>
        <text x="208" y="102" font-size="12.5" font-weight="700" fill="#DC2626">vᵧ</text>
        <text x="324" y="198" font-size="13" font-weight="700" fill="#059669">H_max</text>
        <text x="460" y="92" font-size="13" font-weight="700" fill="#2563EB">┈ Lý tưởng (k = 0)</text>
        <text x="460" y="114" font-size="13" font-weight="700" fill="#EA580C">― Thực tế (có lực cản)</text>
        """,
        "Ném xiên: L = v₀²sin(2α)/g · H_max = v₀²sin²α/(2g) · Ném ngang: t = √(2h₀/g)",
    ),
    "l10_luc_newton.svg": wrap_svg(
        "BA ĐỊNH LUẬT NEWTON, LỰC MA SÁT & ĐỊNH LUẬT HOOKE",
        """
        <line x1="45" y1="224" x2="310" y2="224" stroke="#475569" stroke-width="2.5"/>
        <rect x="132" y="162" width="76" height="62" rx="6" fill="#2563EB"/>
        <text x="170" y="198" text-anchor="middle" font-size="15" font-weight="700" fill="#FFFFFF">m</text>
        <line x1="170" y1="162" x2="170" y2="96" stroke="#059669" stroke-width="3"/><text x="180" y="106" font-size="13" font-weight="700" fill="#059669">N</text>
        <line x1="170" y1="224" x2="170" y2="274" stroke="#7C3AED" stroke-width="3"/><text x="180" y="272" font-size="13" font-weight="700" fill="#7C3AED">P = mg</text>
        <line x1="208" y1="192" x2="294" y2="192" stroke="#EA580C" stroke-width="3"/><text x="255" y="182" font-size="13" font-weight="700" fill="#C2410C">F_kéo</text>
        <line x1="132" y1="212" x2="72" y2="212" stroke="#DC2626" stroke-width="2.8"/><text x="52" y="202" font-size="13" font-weight="700" fill="#DC2626">F_ms</text>
        <line x1="330" y1="48" x2="330" y2="280" stroke="#CBD5E1" stroke-width="2"/>
        <text x="475" y="68" text-anchor="middle" font-size="13.5" font-weight="700" fill="#0F766E">Định luật Hooke &amp; Áp suất</text>
        <rect x="360" y="88" width="230" height="82" rx="10" fill="#F0FDFA" stroke="#0D9488" stroke-width="2"/>
        <text x="475" y="118" text-anchor="middle" font-size="13" font-weight="700" fill="#0F172A">F_đh = k·|Δl|</text>
        <text x="475" y="144" text-anchor="middle" font-size="12" fill="#334155">Độ cứng k (N/m) · Độ dãn Δl</text>
        <rect x="360" y="186" width="230" height="82" rx="10" fill="#EFF6FF" stroke="#2563EB" stroke-width="2"/>
        <text x="475" y="216" text-anchor="middle" font-size="13" font-weight="700" fill="#0F172A">p = p₀ + ρ·g·h</text>
        <text x="475" y="242" text-anchor="middle" font-size="12" fill="#334155">Áp suất chất lỏng tăng theo độ sâu h</text>
        """,
        "Định luật II Newton: F = m·a · Ma sát trượt: F_ms = μ·N · Lực đẩy Ác-si-mét: F_A = ρgV",
    ),
    "l10_co_nang.svg": wrap_svg(
        "CÔNG CƠ HỌC, CÔNG SUẤT, ĐỘNG NĂNG – THẾ NĂNG & BẢO TOÀN CƠ NĂNG",
        """
        <path d="M 60 86 Q 170 264 310 250" fill="none" stroke="#0D9488" stroke-width="4"/>
        <circle cx="84" cy="118" r="14" fill="#EA580C"/><text x="110" y="114" font-size="13" font-weight="700" fill="#C2410C">Đỉnh (h max: Wt max, v=0)</text>
        <circle cx="268" cy="248" r="14" fill="#059669"/><text x="215" y="220" font-size="13" font-weight="700" fill="#059669">Chân dốc (h=0: Wđ max)</text>
        <line x1="350" y1="48" x2="350" y2="280" stroke="#CBD5E1" stroke-width="2"/>
        <rect x="372" y="64" width="236" height="62" rx="10" fill="#EFF6FF" stroke="#2563EB" stroke-width="2"/>
        <text x="490" y="92" text-anchor="middle" font-size="13" font-weight="700" fill="#1D4ED8">Công &amp; Công suất</text>
        <text x="490" y="114" text-anchor="middle" font-size="12.5" fill="#0F172A">A = F·s·cosα   ·   P = A/t = F·v</text>
        <rect x="372" y="140" width="236" height="62" rx="10" fill="#F0FDFA" stroke="#0D9488" stroke-width="2"/>
        <text x="490" y="168" text-anchor="middle" font-size="13" font-weight="700" fill="#0F766E">Động năng &amp; Thế năng</text>
        <text x="490" y="190" text-anchor="middle" font-size="12.5" fill="#0F172A">Wđ = ½mv²   ·   Wt = mgh</text>
        <rect x="372" y="216" width="236" height="58" rx="10" fill="#FFF7ED" stroke="#EA580C" stroke-width="2"/>
        <text x="490" y="242" text-anchor="middle" font-size="13" font-weight="700" fill="#C2410C">Hiệu suất H = A_ích / A_tp</text>
        """,
        "Không có ma sát: W = ½mv² + mgh = const   |   Có ma sát: ΔW = A_ngoại lực",
    ),
    "l10_moment_tron.svg": wrap_svg(
        "MOMENT LỰC CÂN BẰNG ĐÒN BẨY & CHUYỂN ĐỘNG TRÒN ĐỀU",
        """
        <polygon points="170,224 152,258 188,258" fill="#475569"/>
        <line x1="48" y1="224" x2="292" y2="224" stroke="#0F172A" stroke-width="5"/>
        <line x1="72" y1="224" x2="72" y2="152" stroke="#EA580C" stroke-width="3"/><text x="80" y="166" font-size="13" font-weight="700" fill="#C2410C">F₁ (d₁)</text>
        <line x1="252" y1="224" x2="252" y2="270" stroke="#2563EB" stroke-width="3"/><text x="260" y="266" font-size="13" font-weight="700" fill="#1D4ED8">F₂ (d₂)</text>
        <text x="170" y="92" text-anchor="middle" font-size="13.5" font-weight="700" fill="#0F172A">Quy tắc Moment: F₁·d₁ = F₂·d₂</text>
        <line x1="330" y1="48" x2="330" y2="280" stroke="#CBD5E1" stroke-width="2"/>
        <circle cx="475" cy="164" r="76" fill="#EFF6FF" fill-opacity="0.5" stroke="#2563EB" stroke-width="2.5"/>
        <circle cx="475" cy="164" r="5" fill="#0F172A"/>
        <circle cx="534" cy="116" r="10" fill="#EA580C"/>
        <line x1="534" y1="116" x2="492" y2="150" stroke="#DC2626" stroke-width="3"/><text x="488" y="130" font-size="12.5" font-weight="700" fill="#DC2626">F_ht</text>
        <line x1="534" y1="116" x2="496" y2="70" stroke="#059669" stroke-width="3"/><text x="518" y="72" font-size="12.5" font-weight="700" fill="#059669">v = ωr</text>
        """,
        "Moment: M = F·d (N·m)  |  Tròn đều: a_ht = v²/r = ω²r  |  F_ht = m·v²/r",
    ),
    "l10_dong_luong.svg": wrap_svg(
        "ĐỘNG LƯỢNG (p = m·v) & ĐỊNH LUẬT BẢO TOÀN ĐỘNG LƯỢNG",
        """
        <rect x="44" y="64" width="265" height="92" rx="12" fill="#EFF6FF" stroke="#2563EB" stroke-width="2"/>
        <text x="176" y="88" text-anchor="middle" font-size="13" font-weight="700" fill="#1D4ED8">Va chạm mềm (hệ cô lập)</text>
        <circle cx="90" cy="124" r="16" fill="#EA580C"/><text x="90" y="129" text-anchor="middle" font-size="12" font-weight="700" fill="#FFFFFF">m₁</text>
        <line x1="108" y1="124" x2="155" y2="124" stroke="#EA580C" stroke-width="3"/>
        <circle cx="215" cy="124" r="16" fill="#0D9488"/><text x="215" y="129" text-anchor="middle" font-size="12" font-weight="700" fill="#FFFFFF">m₂</text>
        <rect x="44" y="172" width="265" height="98" rx="12" fill="#F0FDFA" stroke="#0D9488" stroke-width="2"/>
        <text x="176" y="202" text-anchor="middle" font-size="13" font-weight="700" fill="#0F766E">m₁·v₁ + m₂·v₂ = (m₁ + m₂)·V</text>
        <text x="176" y="232" text-anchor="middle" font-size="12.5" fill="#0F172A">Ví dụ tên lửa: p_khí + p_tên_lửa = 0</text>
        <line x1="335" y1="48" x2="335" y2="280" stroke="#CBD5E1" stroke-width="2"/>
        <rect x="358" y="80" width="248" height="168" rx="12" fill="#FFF7ED" stroke="#EA580C" stroke-width="2"/>
        <text x="482" y="114" text-anchor="middle" font-size="14" font-weight="700" fill="#C2410C">Xung lượng của Lực</text>
        <text x="482" y="148" text-anchor="middle" font-size="14" font-weight="700" fill="#0F172A">F · Δt = Δp = p₂ − p₁</text>
        <text x="482" y="184" text-anchor="middle" font-size="12" fill="#334155">Túi khí ô tô tăng Δt va chạm</text>
        <text x="482" y="206" text-anchor="middle" font-size="12" fill="#334155">⇒ giảm cực mạnh lực F tác dụng!</text>
        """,
        "Hệ cô lập (ΣF_ngoại = 0): Tổng vectơ động lượng p = m·v luôn được bảo toàn",
    ),
    "l12_ndlh.svg": wrap_svg(
        "ĐỊNH LUẬT I NHIỆT ĐỘNG LỰC HỌC (ΔU = A + Q) & NHIỆT CHUYỂN THỂ",
        """
        <rect x="52" y="64" width="230" height="196" rx="12" fill="#FFF7ED" stroke="#EA580C" stroke-width="2.4"/>
        <text x="167" y="92" text-anchor="middle" font-size="13.5" font-weight="700" fill="#C2410C">Quy ước dấu ΔU = A + Q</text>
        <text x="167" y="124" text-anchor="middle" font-size="12.5" font-weight="700" fill="#059669">Q &gt; 0: Hệ nhận nhiệt</text>
        <text x="167" y="150" text-anchor="middle" font-size="12.5" font-weight="700" fill="#DC2626">Q &lt; 0: Hệ truyền nhiệt</text>
        <text x="167" y="182" text-anchor="middle" font-size="12.5" font-weight="700" fill="#059669">A &gt; 0: Hệ nhận công (nén)</text>
        <text x="167" y="208" text-anchor="middle" font-size="12.5" font-weight="700" fill="#DC2626">A &lt; 0: Hệ thực hiện công (dãn)</text>
        <text x="167" y="242" text-anchor="middle" font-size="12" fill="#334155">Nhiệt độ Kelvin: T(K) = t(°C) + 273</text>
        <line x1="310" y1="48" x2="310" y2="280" stroke="#CBD5E1" stroke-width="2"/>
        <line x1="340" y1="246" x2="598" y2="246" stroke="#475569" stroke-width="1.8"/>
        <line x1="340" y1="74" x2="340" y2="246" stroke="#475569" stroke-width="1.8"/>
        <polyline points="348,224 410,164 470,164 536,104 590,104" fill="none" stroke="#2563EB" stroke-width="3.4"/>
        <text x="440" y="154" text-anchor="middle" font-size="11.5" font-weight="700" fill="#DC2626">Nóng chảy (Q=λm)</text>
        <text x="562" y="94" text-anchor="middle" font-size="11.5" font-weight="700" fill="#DC2626">Sôi (Q=Lm)</text>
        <text x="380" y="180" font-size="11.5" font-weight="700" fill="#1D4ED8">Q = mcΔT</text>
        """,
        "Nội năng gồm động năng & thế năng phân tử  ·  Q = m·c·ΔT  |  Q_chuyển thể = λm, Lm",
    ),
    "l12_khi_li_tuong.svg": wrap_svg(
        "CÁC ĐỊNH LUẬT CHẤT KHÍ & PHƯƠNG TRÌNH TRẠNG THÁI KHÍ LÍ TƯỞNG",
        """
        <line x1="65" y1="246" x2="310" y2="246" stroke="#475569" stroke-width="2"/>
        <line x1="65" y1="62" x2="65" y2="246" stroke="#475569" stroke-width="2"/>
        <path d="M 88 76 Q 130 205 292 224" fill="none" stroke="#0D9488" stroke-width="3.5"/>
        <path d="M 118 70 Q 175 170 296 190" fill="none" stroke="#2563EB" stroke-width="2.6" stroke-dasharray="6 3"/>
        <text x="215" y="130" font-size="12.5" font-weight="700" fill="#1D4ED8">Đẳng nhiệt T₂ &gt; T₁</text>
        <text x="195" y="205" font-size="12.5" font-weight="700" fill="#0F766E">Boyle: p₁V₁ = p₂V₂</text>
        <text x="295" y="264" font-size="12" font-weight="700" fill="#334155">V</text>
        <text x="48" y="72" font-size="12" font-weight="700" fill="#334155">p</text>
        <line x1="335" y1="48" x2="335" y2="280" stroke="#CBD5E1" stroke-width="2"/>
        <rect x="355" y="64" width="250" height="62" rx="10" fill="#EFF6FF" stroke="#2563EB" stroke-width="2"/>
        <text x="480" y="92" text-anchor="middle" font-size="13" font-weight="700" fill="#1D4ED8">Clapeyron: p·V = n·R·T</text>
        <text x="480" y="114" text-anchor="middle" font-size="12" fill="#0F172A">R = 8,31 J/(mol·K) · T(K) = t + 273</text>
        <rect x="355" y="140" width="250" height="62" rx="10" fill="#FFF7ED" stroke="#EA580C" stroke-width="2"/>
        <text x="480" y="168" text-anchor="middle" font-size="13" font-weight="700" fill="#C2410C">Charles (Đẳng áp): V₁/T₁ = V₂/T₂</text>
        <rect x="355" y="216" width="250" height="58" rx="10" fill="#F0FDFA" stroke="#0D9488" stroke-width="2"/>
        <text x="480" y="242" text-anchor="middle" font-size="13" font-weight="700" fill="#0F766E">Áp suất động học: p = ⅓ μ m v̄²</text>
        """,
        "Phương trình trạng thái: (p₁V₁)/T₁ = (p₂V₂)/T₂ · Động năng trung bình Wđ = (3/2)kT",
    ),
    "l12_cam_ung_dt.svg": wrap_svg(
        "TỪ TRƯỜNG — LỰC TỪ (F = BILsinθ) & CẢM ỨNG ĐIỆN TỪ",
        """
        <rect x="52" y="88" width="58" height="148" rx="8" fill="#EF4444"/><text x="81" y="168" text-anchor="middle" font-size="18" font-weight="700" fill="#FFFFFF">N</text>
        <rect x="490" y="88" width="58" height="148" rx="8" fill="#2563EB"/><text x="519" y="168" text-anchor="middle" font-size="18" font-weight="700" fill="#FFFFFF">S</text>
        <line x1="120" y1="120" x2="480" y2="120" stroke="#0D9488" stroke-width="2.2" stroke-dasharray="6 4"/>
        <line x1="120" y1="162" x2="480" y2="162" stroke="#0D9488" stroke-width="2.2" stroke-dasharray="6 4"/>
        <line x1="120" y1="204" x2="480" y2="204" stroke="#0D9488" stroke-width="2.2" stroke-dasharray="6 4"/>
        <polygon points="230,104 370,130 370,220 230,194" fill="#FEF3C7" fill-opacity="0.88" stroke="#EA580C" stroke-width="3.2"/>
        <text x="300" y="72" text-anchor="middle" font-size="13.5" font-weight="700" fill="#0F766E">Đường sức từ B →   |   Khung dây N vòng quay ω</text>
        <text x="300" y="258" text-anchor="middle" font-size="13" font-weight="700" fill="#C2410C">Từ thông Φ = NBS·cos(α)   ⇒   e_c = −ΔΦ/Δt</text>
        """,
        "Suất điện động xoay chiều: e = E₀sin(ωt) · E_hiệu_dụng = E₀/√2 · Máy biến áp U₁/U₂ = N₁/N₂",
    ),
    "l12_hat_nhan.svg": wrap_svg(
        "CẤU TRÚC HẠT NHÂN — ĐỘ HỤT KHỐI — PHẢN ỨNG & PHÓNG XẠ",
        """
        <line x1="65" y1="248" x2="310" y2="248" stroke="#475569" stroke-width="2"/>
        <line x1="65" y1="62" x2="65" y2="248" stroke="#475569" stroke-width="2"/>
        <path d="M 65 76 Q 155 196 304 238" fill="none" stroke="#DC2626" stroke-width="3.5"/>
        <circle cx="145" cy="162" r="5" fill="#2563EB"/><text x="145" y="266" text-anchor="middle" font-size="12" font-weight="700" fill="#1D4ED8">T (N₀/2)</text>
        <circle cx="225" cy="205" r="5" fill="#2563EB"/><text x="225" y="266" text-anchor="middle" font-size="12" font-weight="700" fill="#1D4ED8">2T (N₀/4)</text>
        <text x="180" y="96" font-size="13" font-weight="700" fill="#DC2626">N(t) = N₀ · 2^(−t/T)</text>
        <line x1="335" y1="48" x2="335" y2="280" stroke="#CBD5E1" stroke-width="2"/>
        <rect x="355" y="64" width="250" height="92" rx="10" fill="#EFF6FF" stroke="#2563EB" stroke-width="2"/>
        <text x="480" y="92" text-anchor="middle" font-size="13" font-weight="700" fill="#1D4ED8">Năng lượng liên kết</text>
        <text x="480" y="116" text-anchor="middle" font-size="12.5" fill="#0F172A">Δm = Zm_p + (A−Z)m_n − m_X</text>
        <text x="480" y="138" text-anchor="middle" font-size="12" fill="#334155">W_lk = Δm·c² (1 uc² = 931,5 MeV)</text>
        <rect x="355" y="172" width="250" height="96" rx="10" fill="#FFF7ED" stroke="#EA580C" stroke-width="2"/>
        <text x="480" y="198" text-anchor="middle" font-size="13" font-weight="700" fill="#C2410C">4 Định luật Bảo toàn</text>
        <text x="480" y="222" text-anchor="middle" font-size="12" fill="#0F172A">Số khối A · Điện tích Z</text>
        <text x="480" y="244" text-anchor="middle" font-size="12" fill="#0F172A">Động lượng · Năng lượng toàn phần</text>
        """,
        "Năng lượng phản ứng: ΔE = (m_trước − m_sau)c²  (> 0: tỏa năng lượng, < 0: thu năng lượng)",
    ),
}


def main():
    for name, svg in DIAGRAMS.items():
        (OUT_DIR / name).write_text(svg, encoding="utf-8")
    print(f"Generated {len(DIAGRAMS)} Physics diagrams in {OUT_DIR}")


if __name__ == "__main__":
    main()
