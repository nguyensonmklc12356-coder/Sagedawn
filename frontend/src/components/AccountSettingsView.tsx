import React, { useState } from "react";
import {
  ArrowLeft,
  CheckCircle2,
  Globe,
  KeyRound,
  LogIn,
  LogOut,
  Mail,
  MapPin,
  ShieldCheck,
  Sliders,
  Trash2,
  User as UserIcon,
} from "lucide-react";
import { resolveMediaUrl } from "../api/client";
import { useAuth } from "../context/AuthContext";
import { AppLanguage, useLanguage } from "../context/LanguageContext";

interface AccountSettingsViewProps {
  onBack: () => void;
  onOpenSettings: () => void;
  onOpenProfile: () => void;
  onOpenAuth: () => void;
}

const LANGUAGE_OPTIONS = [
  { code: "vi", label: "Tiếng Việt (Mặc định)" },
  { code: "en", label: "English (International)" },
];

const COUNTRY_OPTIONS = [
  { code: "VN", label: "Việt Nam", tz: "Asia/Ho_Chi_Minh (GMT+7)" },
  { code: "SG", label: "Singapore", tz: "Asia/Singapore (GMT+8)" },
  { code: "JP", label: "Nhật Bản", tz: "Asia/Tokyo (GMT+9)" },
  { code: "US", label: "Hoa Kỳ", tz: "America/New_York (GMT-5)" },
  { code: "GLOBAL", label: "Quốc tế (UTC)", tz: "UTC (GMT+0)" },
];

export const AccountSettingsView: React.FC<AccountSettingsViewProps> = ({
  onBack,
  onOpenSettings,
  onOpenProfile,
  onOpenAuth,
}) => {
  const { user, logout } = useAuth();
  const { lang: language, setLang, t } = useLanguage();
  const [country, setCountry] = useState<string>(() => {
    try {
      return localStorage.getItem("sagedawn_pref_country") || "VN";
    } catch {
      return "VN";
    }
  });
  const [statusMsg, setStatusMsg] = useState<string | null>(null);

  const flashMsg = (msg: string) => {
    setStatusMsg(msg);
    window.setTimeout(() => setStatusMsg(null), 1800);
  };

  const selectedCountryMeta =
    COUNTRY_OPTIONS.find((c) => c.code === country) ?? COUNTRY_OPTIONS[0];

  const handleLanguageChange = (code: AppLanguage) => {
    setLang(code);
    flashMsg(code === "vi" ? "Đã chuyển sang Tiếng Việt" : "Switched to English");
  };

  const handleCountryChange = (code: string) => {
    setCountry(code);
    try {
      localStorage.setItem("sagedawn_pref_country", code);
    } catch {
      // ignore
    }
    const found = COUNTRY_OPTIONS.find((c) => c.code === code);
    flashMsg(`Đã cập nhật khu vực: ${found?.label ?? code}`);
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
      flashMsg("Đã dọn bộ nhớ tạm trình duyệt");
    } catch {
      flashMsg("Không thể xóa bộ nhớ tạm");
    }
  };

  const avatarSrc = user?.avatar_url ? resolveMediaUrl(user.avatar_url) : "";

  return (
    <div
      data-testid="account-settings-view"
      className="max-w-4xl mx-auto px-3.5 sm:px-7 py-5 sm:py-6 space-y-5 min-w-0"
    >
      {/* Header */}
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div className="space-y-1">
          <div className="flex flex-wrap items-center gap-2">
            <button
              type="button"
              onClick={onBack}
              className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-full pill-3d-glass text-xs font-bold text-[#0F2152]"
            >
              <ArrowLeft className="w-3.5 h-3.5 text-indigo-600" />
              {t("Trang chủ", "Home")}
            </button>
            <button
              type="button"
              onClick={onOpenSettings}
              className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-full bg-white/90 border border-indigo-100 text-xs font-bold text-indigo-700 hover:bg-indigo-50"
            >
              <Sliders className="w-3.5 h-3.5" />
              {t("Cài đặt hệ thống", "System Settings")}
            </button>
          </div>
          <h1 className="font-display font-extrabold text-2xl sm:text-3xl text-[#0F2152] tracking-tight pt-1">
            {t("Cài đặt Tài khoản & Khu vực", "Account & Region Settings")}
          </h1>
          <p className="text-xs sm:text-sm text-slate-600">
            {t(
              "Quản lý tài khoản Google, ngôn ngữ hiển thị, quốc gia/múi giờ và bảo mật phiên đăng nhập.",
              "Manage your Google account, display language, country/timezone, and session security."
            )}
          </p>
        </div>

        {statusMsg && (
          <div className="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-full bg-emerald-50 border border-emerald-200 text-emerald-800 text-xs font-bold shadow-xs">
            <CheckCircle2 className="w-4 h-4 text-emerald-600" />
            {statusMsg}
          </div>
        )}
      </div>

      {/* 1. Thông tin Tài khoản & Liên kết Google */}
      <section className="glass-card-3d rounded-3xl p-4 sm:p-6 space-y-4">
        <div className="flex items-center justify-between gap-2">
          <div className="flex items-center gap-2 text-sm font-extrabold text-slate-900">
            <UserIcon className="w-4 h-4 text-indigo-600" />
            {t("Thông tin Tài khoản", "Account Information")}
          </div>
          {user && (
            <span className="inline-flex items-center gap-1 px-2.5 py-1 rounded-full bg-emerald-50 border border-emerald-200 text-[11px] font-bold text-emerald-700">
              <ShieldCheck className="w-3.5 h-3.5" />
              {user.auth_provider === "google"
                ? t("Đã xác thực Google", "Google Verified")
                : t("Tài khoản cục bộ", "Local Account")}
            </span>
          )}
        </div>

        {user ? (
          <div className="space-y-4">
            <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 rounded-2xl bg-indigo-50/70 border border-indigo-100 p-4">
              <div className="flex items-center gap-3.5 min-w-0">
                {avatarSrc ? (
                  <img
                    src={avatarSrc}
                    alt={user.full_name}
                    referrerPolicy="no-referrer"
                    className="w-14 h-14 rounded-2xl object-cover border-2 border-white shadow-sm shrink-0"
                  />
                ) : (
                  <div className="w-14 h-14 rounded-2xl bg-gradient-to-br from-indigo-500 to-violet-600 text-white font-extrabold flex items-center justify-center shadow-sm shrink-0">
                    {user.full_name.slice(0, 2).toUpperCase()}
                  </div>
                )}
                <div className="min-w-0 space-y-0.5">
                  <div className="font-display font-extrabold text-base text-slate-900 truncate">
                    {user.full_name}
                  </div>
                  <div className="text-xs text-slate-600 inline-flex items-center gap-1.5 truncate">
                    <Mail className="w-3.5 h-3.5 text-indigo-500 shrink-0" />
                    {user.email}
                  </div>
                  <div className="text-[11px] text-indigo-700 font-semibold">
                    {user.role === "admin"
                      ? "Quản trị viên"
                      : user.role === "teacher"
                      ? "Giáo viên"
                      : "Học sinh"}
                    {user.grade ? ` · Lớp ${user.grade}` : ""}
                    {user.school ? ` · ${user.school}` : ""}
                  </div>
                </div>
              </div>

              <div className="flex flex-wrap items-center gap-2 shrink-0">
                <button
                  type="button"
                  onClick={onOpenProfile}
                  className="px-3.5 py-2 rounded-xl bg-white hover:bg-indigo-50 border border-indigo-200 text-indigo-700 text-xs font-bold"
                >
                  {t("Đổi Avatar & Hồ sơ", "Edit Avatar & Profile")}
                </button>
                <button
                  type="button"
                  onClick={() => void logout()}
                  className="px-3.5 py-2 rounded-xl bg-rose-50 hover:bg-rose-100 border border-rose-200 text-rose-700 text-xs font-bold inline-flex items-center gap-1.5"
                >
                  <LogOut className="w-3.5 h-3.5" />
                  {t("Đăng xuất", "Sign out")}
                </button>
              </div>
            </div>
          </div>
        ) : (
          <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 rounded-2xl bg-slate-50 border border-slate-200 p-4">
            <div className="space-y-1">
              <div className="text-sm font-bold text-slate-900">
                {t("Chưa liên kết tài khoản Google", "Not signed in with Google")}
              </div>
              <p className="text-xs text-slate-600">
                {t(
                  "Đăng nhập để bảo vệ tiến độ học tập, điểm thi thử THPTQG và đồng bộ đa thiết bị.",
                  "Sign in to protect your study progress, mock exam scores, and sync across devices."
                )}
              </p>
            </div>
            <button
              type="button"
              onClick={onOpenAuth}
              className="btn-3d-primary px-4 py-2.5 rounded-xl bg-gradient-to-r from-[#5B4CE6] to-[#2563EB] text-white text-xs font-extrabold inline-flex items-center justify-center gap-1.5 shrink-0"
            >
              <LogIn className="w-4 h-4" />
              {t("Đăng nhập Google", "Sign in with Google")}
            </button>
          </div>
        )}
      </section>

      {/* 2. Ngôn ngữ & Quốc gia / Múi giờ */}
      <section className="glass-card-3d rounded-3xl p-4 sm:p-6 space-y-4">
        <div className="flex items-center gap-2 text-sm font-extrabold text-slate-900">
          <Globe className="w-4 h-4 text-indigo-600" />
          {t("Ngôn ngữ, Quốc gia & Múi giờ", "Language, Country & Timezone")}
        </div>

        <div className="grid sm:grid-cols-2 gap-4">
          <label className="block space-y-1.5">
            <span className="text-xs font-bold text-slate-700">
              {t("Ngôn ngữ giao diện", "Interface Language")}
            </span>
            <select
              value={language}
              onChange={(e) => handleLanguageChange(e.target.value as AppLanguage)}
              className="w-full px-3.5 py-2.5 rounded-xl border border-slate-200 bg-white text-xs font-bold text-slate-800 focus:outline-none focus:ring-2 focus:ring-indigo-300"
            >
              {LANGUAGE_OPTIONS.map((opt) => (
                <option key={opt.code} value={opt.code}>
                  {opt.label}
                </option>
              ))}
            </select>
          </label>

          <label className="block space-y-1.5">
            <span className="text-xs font-bold text-slate-700 inline-flex items-center gap-1">
              <MapPin className="w-3.5 h-3.5 text-indigo-500" />
              {t("Quốc gia / Khu vực", "Country / Region")}
            </span>
            <select
              value={country}
              onChange={(e) => handleCountryChange(e.target.value)}
              className="w-full px-3.5 py-2.5 rounded-xl border border-slate-200 bg-white text-xs font-bold text-slate-800 focus:outline-none focus:ring-2 focus:ring-indigo-300"
            >
              {COUNTRY_OPTIONS.map((opt) => (
                <option key={opt.code} value={opt.code}>
                  {opt.label}
                </option>
              ))}
            </select>
          </label>
        </div>

        <div className="rounded-2xl bg-indigo-50/70 border border-indigo-100 px-4 py-2.5 text-xs text-indigo-900 flex flex-wrap items-center justify-between gap-2">
          <span>
            {t("Múi giờ tính Streak:", "Streak Timezone:")} <strong>{selectedCountryMeta.tz}</strong>
          </span>
          <span className="text-[11px] text-indigo-700 font-semibold">
            {language === "vi" ? "Định dạng ngày DD/MM/YYYY" : "Date format MM/DD/YYYY · Curriculum stays in Vietnamese"}
          </span>
        </div>
      </section>

      {/* 3. Bảo mật & Dữ liệu cục bộ */}
      <section className="glass-card-3d rounded-3xl p-4 sm:p-6 space-y-3">
        <div className="flex items-center gap-2 text-sm font-extrabold text-slate-900">
          <KeyRound className="w-4 h-4 text-indigo-600" />
          {t("Bảo mật & Bộ nhớ trình duyệt", "Security & Browser Storage")}
        </div>

        <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3 rounded-2xl bg-white/90 border border-slate-200 px-4 py-3">
          <div>
            <div className="text-xs font-bold text-slate-800">
              {t("Dọn dữ liệu tạm & ghi chú cục bộ", "Clear local temporary cache")}
            </div>
            <div className="text-[11px] text-slate-500">
              {t(
                "Giữ nguyên phiên đăng nhập và đồng bộ đám mây, chỉ xóa bộ nhớ đệm giao diện trên máy này.",
                "Keeps your Google session and cloud sync intact; only clears local UI cache."
              )}
            </div>
          </div>
          <button
            type="button"
            onClick={handleClearLocalDrafts}
            className="px-3.5 py-2 rounded-xl bg-slate-100 hover:bg-slate-200 text-slate-700 text-xs font-bold inline-flex items-center gap-1.5 shrink-0"
          >
            <Trash2 className="w-3.5 h-3.5" />
            {t("Dọn bộ nhớ tạm", "Clear cache")}
          </button>
        </div>
      </section>
    </div>
  );
};
