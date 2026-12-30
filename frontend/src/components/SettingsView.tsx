import React, { useEffect, useState } from "react";
import {
  Activity,
  ArrowLeft,
  Bell,
  BookOpen,
  CheckCircle2,
  Globe,
  GraduationCap,
  HardDrive,
  KeyRound,
  LogIn,
  LogOut,
  Mail,
  MapPin,
  ShieldCheck,
  Sliders,
  Sparkles,
  Trash2,
  UserRound,
} from "lucide-react";
import { resolveMediaUrl } from "../api/client";
import { useAuth } from "../context/AuthContext";
import { AppLanguage, useLanguage } from "../context/LanguageContext";
import type { GradeFilter } from "../types";
import { PwaInstallPrompt } from "./PwaInstallPrompt";

export type SettingsSection = "account" | "learning" | "language" | "offline";

interface SettingsViewProps {
  grade: GradeFilter;
  onGradeChange: (g: GradeFilter) => void;
  showFpsHud: boolean;
  onToggleFpsHud: () => void;
  initialSection?: SettingsSection;
  onOpenAccountSettings?: () => void;
  onOpenProfile: () => void;
  onOpenAuth: () => void;
  onBack: () => void;
}

const LANGUAGE_OPTIONS: { code: AppLanguage; label: string; sub: string }[] = [
  { code: "vi", label: "Tiếng Việt", sub: "Mặc định · GDPT 2018" },
  { code: "en", label: "English", sub: "International UI" },
];

const COUNTRY_OPTIONS = [
  { code: "VN", label: "Việt Nam", tz: "Asia/Ho_Chi_Minh (GMT+7)" },
  { code: "SG", label: "Singapore", tz: "Asia/Singapore (GMT+8)" },
  { code: "JP", label: "Nhật Bản", tz: "Asia/Tokyo (GMT+9)" },
  { code: "US", label: "Hoa Kỳ", tz: "America/New_York (GMT-5)" },
  { code: "GLOBAL", label: "Quốc tế (UTC)", tz: "UTC (GMT+0)" },
];

export const SettingsView: React.FC<SettingsViewProps> = ({
  grade,
  onGradeChange,
  showFpsHud,
  onToggleFpsHud,
  initialSection = "account",
  onOpenProfile,
  onOpenAuth,
  onBack,
}) => {
  const { user, logout } = useAuth();
  const { lang: language, setLang, t } = useLanguage();

  const [activeSection, setActiveSection] = useState<SettingsSection>(initialSection);

  useEffect(() => {
    setActiveSection(initialSection);
  }, [initialSection]);

  const [country, setCountry] = useState<string>(() => {
    try {
      return localStorage.getItem("sagedawn_pref_country") || "VN";
    } catch {
      return "VN";
    }
  });
  const [studyReminder, setStudyReminder] = useState<boolean>(() => {
    try {
      return localStorage.getItem("sagedawn_pref_reminder") !== "0";
    } catch {
      return true;
    }
  });
  const [focusModeDefault, setFocusModeDefault] = useState<boolean>(() => {
    try {
      return localStorage.getItem("sagedawn_pref_focus") === "1";
    } catch {
      return false;
    }
  });
  const [savedToast, setSavedToast] = useState<string | null>(null);

  const flashSaved = (msg: string) => {
    setSavedToast(msg);
    window.setTimeout(() => setSavedToast(null), 1800);
  };

  const selectedCountryMeta =
    COUNTRY_OPTIONS.find((c) => c.code === country) ?? COUNTRY_OPTIONS[0];

  const handleLanguageChange = (code: AppLanguage) => {
    setLang(code);
    flashSaved(code === "vi" ? "Đã chuyển sang Tiếng Việt" : "Switched to English");
  };

  const handleCountryChange = (code: string) => {
    setCountry(code);
    try {
      localStorage.setItem("sagedawn_pref_country", code);
    } catch {
      // ignore
    }
    const found = COUNTRY_OPTIONS.find((c) => c.code === code);
    flashSaved(t(`Đã cập nhật khu vực: ${found?.label ?? code}`, `Region set to ${found?.label ?? code}`));
  };

  const handleClearLocalDrafts = () => {
    try {
      const keepKeys = new Set([
        "sagedawn_client_session",
        "sagedawn_pref_lang",
        "sagedawn_pref_country",
      ]);
      for (let i = localStorage.length - 1; i >= 0; i -= 1) {
        const key = localStorage.key(i);
        if (key && !keepKeys.has(key)) {
          localStorage.removeItem(key);
        }
      }
      flashSaved(t("Đã dọn bộ nhớ tạm trình duyệt", "Browser cache cleared"));
    } catch {
      flashSaved(t("Không thể xóa bộ nhớ tạm", "Could not clear cache"));
    }
  };

  const avatarSrc = user?.avatar_url ? resolveMediaUrl(user.avatar_url) : "";
  const initials = user
    ? user.full_name
        .trim()
        .split(/\s+/)
        .slice(-2)
        .map((p) => p[0]?.toUpperCase() || "")
        .join("") || "SD"
    : "HS";

  const roleLabel =
    user?.role === "admin"
      ? t("Quản trị viên", "Admin")
      : user?.role === "teacher"
      ? t("Giáo viên", "Teacher")
      : t("Học sinh", "Student");

  const navItems: { id: SettingsSection; label: string; icon: React.ReactNode }[] = [
    { id: "account", label: t("Tài khoản & Bảo mật", "Account & Security"), icon: <UserRound size={16} /> },
    { id: "learning", label: t("Học tập & Hiển thị", "Learning & Display"), icon: <Sliders size={16} /> },
    { id: "language", label: t("Ngôn ngữ & Khu vực", "Language & Region"), icon: <Globe size={16} /> },
    { id: "offline", label: t("PWA & Dữ liệu", "PWA & Storage"), icon: <HardDrive size={16} /> },
  ];

  return (
    <div data-testid="settings-view" className="dawn-wrap dawn-inner space-y-6">
      {/* Header */}
      <div className="flex flex-wrap items-end justify-between gap-4">
        <div className="space-y-2">
          <button type="button" onClick={onBack} className="study-back !p-0">
            <ArrowLeft size={16} />
            {t("Trang chủ", "Home")}
          </button>
          <h1 className="dp-title">{t("Cài đặt & Tài khoản", "Settings & Account")}</h1>
          <p className="dp-subtitle">
            {t(
              "Quản lý tài khoản Google, khối lớp mặc định, ngôn ngữ và trải nghiệm học tập của bạn.",
              "Manage your account, default grade level, language, and offline preferences."
            )}
          </p>
        </div>

        {savedToast && (
          <div className="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-emerald-50 border border-emerald-200 text-emerald-800 text-xs font-bold">
            <CheckCircle2 size={15} className="text-emerald-600" />
            {savedToast}
          </div>
        )}
      </div>

      {/* Unified Two-Column Dawn Layout */}
      <div className="dawn-settings-grid">
        <aside className="dp-card dawn-settings-nav" aria-label={t("Danh mục cài đặt", "Settings sections")}>
          {navItems.map((item) => (
            <button
              key={item.id}
              type="button"
              aria-current={activeSection === item.id ? "true" : undefined}
              onClick={() => setActiveSection(item.id)}
            >
              {item.icon}
              <span>{item.label}</span>
            </button>
          ))}
        </aside>

        <div className="space-y-5 min-w-0">
          {/* SECTION 1: ACCOUNT & SECURITY */}
          {activeSection === "account" && (
            <>
              <section className="dp-card p-5 sm:p-7 space-y-5">
                <div className="flex flex-wrap items-center justify-between gap-2">
                  <div>
                    <h2 className="dp-h2">{t("Tài khoản Sagedawn", "Sagedawn account")}</h2>
                    <p className="dp-subtitle mt-0.5">
                      {t(
                        "Đồng bộ tiến độ bài học, chuỗi ngày học và lịch sử luyện đề trên mọi thiết bị.",
                        "Sync study progress, streaks, and exam history across devices."
                      )}
                    </p>
                  </div>
                  {user && (
                    <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-[#dcf7f2] text-[#0f6d63] text-xs font-bold">
                      <ShieldCheck size={14} />
                      {user.auth_provider === "google"
                        ? t("Đã xác thực Google", "Google Verified")
                        : t("Tài khoản cục bộ", "Local Account")}
                    </span>
                  )}
                </div>

                {user ? (
                  <div className="dp-card-soft p-4 sm:p-5 flex flex-col sm:flex-row sm:items-center justify-between gap-4">
                    <div className="flex items-center gap-3.5 min-w-0">
                      {avatarSrc ? (
                        <img
                          src={avatarSrc}
                          alt={user.full_name}
                          referrerPolicy="no-referrer"
                          className="w-14 h-14 rounded-full object-cover border-2 border-white shadow-xs shrink-0"
                        />
                      ) : (
                        <div className="w-14 h-14 rounded-full bg-[#fae4b6] text-[#182449] font-extrabold text-base flex items-center justify-center shrink-0">
                          {initials}
                        </div>
                      )}
                      <div className="min-w-0 space-y-0.5">
                        <div className="font-extrabold text-base text-[#182449] truncate">
                          {user.full_name}
                        </div>
                        <div className="text-xs text-[#52607a] inline-flex items-center gap-1.5 truncate">
                          <Mail size={13} className="text-[#414ee8] shrink-0" />
                          {user.email}
                        </div>
                        <div className="text-xs font-semibold text-[#414ee8]">
                          {roleLabel}
                          {user.grade ? ` · ${t("Lớp", "Grade")} ${user.grade}` : ""}
                          {user.school ? ` · ${user.school}` : ""}
                        </div>
                      </div>
                    </div>

                    <div className="flex flex-wrap items-center gap-2 shrink-0">
                      <button type="button" onClick={onOpenProfile} className="dp-btn-ghost">
                        <UserRound size={15} />
                        {t("Mở hồ sơ cá nhân", "Edit profile")}
                      </button>
                      <button
                        type="button"
                        onClick={() => void logout()}
                        className="dp-btn-danger"
                      >
                        <LogOut size={15} />
                        {t("Đăng xuất", "Sign out")}
                      </button>
                    </div>
                  </div>
                ) : (
                  <div className="dp-card-soft p-5 flex flex-col sm:flex-row sm:items-center justify-between gap-4">
                    <div className="space-y-1">
                      <div className="font-bold text-sm text-[#182449]">
                        {t("Bạn đang dùng chế độ Khách", "You are browsing as a Guest")}
                      </div>
                      <p className="text-xs text-[#52607a] leading-relaxed">
                        {t(
                          "Đăng nhập tài khoản Google để bảo toàn tiến độ học tập và điểm thi thử của bạn.",
                          "Sign in with Google to protect your progress and sync across devices."
                        )}
                      </p>
                    </div>
                    <button type="button" onClick={onOpenAuth} className="dp-btn-primary shrink-0">
                      <LogIn size={16} />
                      {t("Đăng nhập", "Sign in")}
                    </button>
                  </div>
                )}
              </section>

              <section className="dp-card p-5 sm:p-7 space-y-4">
                <div className="flex items-center gap-2">
                  <KeyRound size={18} className="text-[#414ee8]" />
                  <h2 className="dp-h2">{t("Phiên đăng nhập & Dữ liệu cục bộ", "Session & Local Cache")}</h2>
                </div>

                <div className="dp-card-soft p-4 flex flex-col sm:flex-row sm:items-center justify-between gap-3">
                  <div>
                    <div className="text-sm font-bold text-[#182449]">
                      {t("Dọn bộ nhớ tạm & ghi chú cục bộ", "Clear local temporary cache")}
                    </div>
                    <div className="text-xs text-[#52607a] mt-0.5">
                      {t(
                        "Giữ nguyên phiên đăng nhập và dữ liệu đồng bộ, chỉ xóa bộ nhớ đệm trên trình duyệt này.",
                        "Keeps your sign-in session and cloud progress intact; only clears local UI cache."
                      )}
                    </div>
                  </div>
                  <button
                    type="button"
                    onClick={handleClearLocalDrafts}
                    className="dp-btn-ghost shrink-0"
                  >
                    <Trash2 size={14} />
                    {t("Dọn bộ nhớ tạm", "Clear cache")}
                  </button>
                </div>
              </section>
            </>
          )}

          {/* SECTION 2: LEARNING & DISPLAY */}
          {activeSection === "learning" && (
            <>
              <section className="dp-card p-5 sm:p-7 space-y-5">
                <div className="flex items-center gap-2">
                  <GraduationCap size={19} className="text-[#414ee8]" />
                  <h2 className="dp-h2">{t("Khối lớp & Chương trình học", "Grade & Curriculum")}</h2>
                </div>

                <div>
                  <span className="dp-label">{t("Khối lớp mặc định", "Default grade level")}</span>
                  <div className="grid grid-cols-2 sm:grid-cols-4 gap-2.5">
                    {([10, 11, 12, "all"] as GradeFilter[]).map((g) => (
                      <button
                        key={String(g)}
                        type="button"
                        onClick={() => {
                          onGradeChange(g);
                          flashSaved(
                            g === "all"
                              ? t("Đã chọn tất cả khối", "Selected all grades")
                              : t(`Đã chuyển sang Lớp ${g}`, `Switched to Grade ${g}`)
                          );
                        }}
                        className={`py-2.5 px-3 rounded-xl text-xs sm:text-sm font-bold border transition-colors ${
                          grade === g
                            ? "bg-[#414ee8] text-white border-[#414ee8]"
                            : "bg-white hover:bg-[#f3f5ff] border-[#222f5c22] text-[#182449]"
                        }`}
                      >
                        {g === "all" ? t("Tất cả (10–12)", "All (10–12)") : t(`Lớp ${g}`, `Grade ${g}`)}
                      </button>
                    ))}
                  </div>
                </div>

                <div className="rounded-2xl bg-[#dcf7f2] border border-[#a8e2d8] px-4 py-3 text-xs font-semibold text-[#0f5b53] flex items-center gap-2.5">
                  <Sparkles size={16} className="shrink-0" />
                  {t(
                    "Chuẩn Chương trình GDPT 2018 (Toán · Vật lí · Hóa học — Kết nối tri thức / Chân trời / Cánh diều)",
                    "Vietnam National Curriculum GDPT 2018 (Math · Physics · Chemistry)"
                  )}
                </div>
              </section>

              <section className="dp-card p-5 sm:p-7 space-y-4">
                <div className="flex items-center gap-2">
                  <Sliders size={18} className="text-[#414ee8]" />
                  <h2 className="dp-h2">{t("Hiển thị & Tùy chỉnh học tập", "Display & Preferences")}</h2>
                </div>

                <div className="space-y-3">
                  <div className="dp-card-soft p-4 flex items-center justify-between gap-4">
                    <div className="flex items-center gap-3 min-w-0">
                      <div className="w-9 h-9 rounded-xl bg-[#ffefc6] text-[#c2730a] flex items-center justify-center shrink-0">
                        <Bell size={17} />
                      </div>
                      <div className="min-w-0">
                        <div className="text-sm font-bold text-[#182449]">
                          {t("Nhắc nhở chuỗi ngày học", "Daily Streak Reminder")}
                        </div>
                        <div className="text-xs text-[#52607a]">
                          {t("Hiển thị gợi ý giữ lửa Streak mỗi ngày", "Keep your daily learning streak active")}
                        </div>
                      </div>
                    </div>
                    <button
                      type="button"
                      role="switch"
                      aria-checked={studyReminder}
                      aria-label={t("Nhắc nhở chuỗi ngày học", "Daily Streak Reminder")}
                      onClick={() => {
                        const next = !studyReminder;
                        setStudyReminder(next);
                        try {
                          localStorage.setItem("sagedawn_pref_reminder", next ? "1" : "0");
                        } catch {
                          // ignore
                        }
                        flashSaved(t("Đã lưu tùy chọn nhắc nhở", "Reminder preference saved"));
                      }}
                      className="dp-switch"
                    />
                  </div>

                  <div className="dp-card-soft p-4 flex items-center justify-between gap-4">
                    <div className="flex items-center gap-3 min-w-0">
                      <div className="w-9 h-9 rounded-xl bg-[#e9eaff] text-[#414ee8] flex items-center justify-center shrink-0">
                        <BookOpen size={17} />
                      </div>
                      <div className="min-w-0">
                        <div className="text-sm font-bold text-[#182449]">
                          {t("Chế độ đọc tập trung", "Focus Reading Mode")}
                        </div>
                        <div className="text-xs text-[#52607a]">
                          {t("Ưu tiên cỡ chữ thoáng khi đọc lý thuyết", "Larger comfortable font for theory")}
                        </div>
                      </div>
                    </div>
                    <button
                      type="button"
                      role="switch"
                      aria-checked={focusModeDefault}
                      aria-label={t("Chế độ đọc tập trung", "Focus Reading Mode")}
                      onClick={() => {
                        const next = !focusModeDefault;
                        setFocusModeDefault(next);
                        try {
                          localStorage.setItem("sagedawn_pref_focus", next ? "1" : "0");
                        } catch {
                          // ignore
                        }
                        flashSaved(t("Đã lưu chế độ đọc", "Reading mode saved"));
                      }}
                      className="dp-switch"
                    />
                  </div>

                  <div className="dp-card-soft p-4 flex items-center justify-between gap-4">
                    <div className="flex items-center gap-3 min-w-0">
                      <div className="w-9 h-9 rounded-xl bg-[#dcf7f2] text-[#0f7d71] flex items-center justify-center shrink-0">
                        <Activity size={17} />
                      </div>
                      <div className="min-w-0">
                        <div className="text-sm font-bold text-[#182449]">
                          {t("Bộ đếm FPS thời gian thực", "Real-time FPS Counter")}
                        </div>
                        <div className="text-xs text-[#52607a]">
                          {t(
                            "Phím tắt Ctrl+Shift+F · Theo dõi hiệu năng 60 FPS trong Lab 2D/3D",
                            "Shortcut Ctrl+Shift+F · Monitor 60 FPS in 2D/3D Labs"
                          )}
                        </div>
                      </div>
                    </div>
                    <button
                      type="button"
                      role="switch"
                      aria-checked={showFpsHud}
                      aria-label={t("Bộ đếm FPS thời gian thực", "Real-time FPS Counter")}
                      onClick={() => {
                        onToggleFpsHud();
                        flashSaved(t("Đã cập nhật bộ đếm FPS", "FPS counter updated"));
                      }}
                      className="dp-switch"
                    />
                  </div>
                </div>
              </section>
            </>
          )}

          {/* SECTION 3: LANGUAGE & REGION */}
          {activeSection === "language" && (
            <section className="dp-card p-5 sm:p-7 space-y-5">
              <div className="flex items-center gap-2">
                <Globe size={18} className="text-[#414ee8]" />
                <h2 className="dp-h2">{t("Ngôn ngữ & Múi giờ", "Language & Timezone")}</h2>
              </div>

              <div>
                <span className="dp-label">{t("Ngôn ngữ giao diện", "Interface language")}</span>
                <div className="grid sm:grid-cols-2 gap-3">
                  {LANGUAGE_OPTIONS.map((opt) => (
                    <button
                      key={opt.code}
                      type="button"
                      onClick={() => handleLanguageChange(opt.code)}
                      className={`p-4 rounded-2xl border text-left transition-colors ${
                        language === opt.code
                          ? "bg-[#eceeff] border-[#414ee8]"
                          : "bg-white hover:bg-[#f5f7fe] border-[#222f5c20]"
                      }`}
                    >
                      <div className="font-bold text-sm text-[#182449]">{opt.label}</div>
                      <div className="text-xs text-[#52607a] mt-0.5">{opt.sub}</div>
                    </button>
                  ))}
                </div>
              </div>

              <label className="block">
                <span className="dp-label inline-flex items-center gap-1">
                  <MapPin size={13} className="text-[#414ee8]" />
                  {t("Quốc gia / Khu vực tính Streak", "Country / Streak Region")}
                </span>
                <select
                  value={country}
                  onChange={(e) => handleCountryChange(e.target.value)}
                  className="dp-select"
                >
                  {COUNTRY_OPTIONS.map((opt) => (
                    <option key={opt.code} value={opt.code}>
                      {opt.label} — {opt.tz}
                    </option>
                  ))}
                </select>
              </label>

              <div className="dp-card-soft px-4 py-3 text-xs text-[#455070] flex flex-wrap items-center justify-between gap-2">
                <span>
                  {t("Múi giờ hiện tại:", "Current timezone:")}{" "}
                  <strong className="text-[#182449]">{selectedCountryMeta.tz}</strong>
                </span>
                <span>
                  {language === "vi"
                    ? "Định dạng ngày DD/MM/YYYY"
                    : "MM/DD/YYYY · Curriculum stays in Vietnamese"}
                </span>
              </div>
            </section>
          )}

          {/* SECTION 4: PWA & OFFLINE STORAGE */}
          {activeSection === "offline" && (
            <section className="dp-card p-5 sm:p-7 space-y-4">
              <div className="flex items-center gap-2">
                <HardDrive size={18} className="text-[#414ee8]" />
                <h2 className="dp-h2">{t("Ứng dụng PWA & Học ngoại tuyến", "PWA & Offline Library")}</h2>
              </div>
              <p className="dp-subtitle">
                {t(
                  "Tải sẵn kho bài học và công thức KaTeX để có thể ôn tập ngay cả khi không có mạng.",
                  "Pre-cache lessons and KaTeX formulas so you can study even without internet access."
                )}
              </p>
              <PwaInstallPrompt />
            </section>
          )}
        </div>
      </div>
    </div>
  );
};
