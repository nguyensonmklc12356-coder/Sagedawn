import React, { useState } from "react";
import {
  Activity,
  ArrowLeft,
  Bell,
  BookOpen,
  CheckCircle2,
  GraduationCap,
  Sliders,
  Sparkles,
  User as UserIcon,
} from "lucide-react";
import { useLanguage } from "../context/LanguageContext";
import { GradeFilter } from "../types";
import { PwaInstallPrompt } from "./PwaInstallPrompt";

interface SettingsViewProps {
  grade: GradeFilter;
  onGradeChange: (g: GradeFilter) => void;
  showFpsHud: boolean;
  onToggleFpsHud: () => void;
  onOpenAccountSettings: () => void;
  onOpenProfile: () => void;
  onOpenAuth: () => void;
  onBack: () => void;
}

export const SettingsView: React.FC<SettingsViewProps> = ({
  grade,
  onGradeChange,
  showFpsHud,
  onToggleFpsHud,
  onOpenAccountSettings,
  onOpenProfile: _onOpenProfile,
  onOpenAuth: _onOpenAuth,
  onBack,
}) => {
  const { t } = useLanguage();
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
    window.setTimeout(() => setSavedToast(null), 1600);
  };

  return (
    <div
      data-testid="settings-view"
      className="max-w-4xl mx-auto px-3.5 sm:px-7 py-5 sm:py-6 space-y-5 min-w-0"
    >
      {/* Header */}
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div className="space-y-1">
          <button
            type="button"
            onClick={onBack}
            className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-full pill-3d-glass text-xs font-bold text-[#0F2152]"
          >
            <ArrowLeft className="w-3.5 h-3.5 text-indigo-600" />
            {t("Quay lại Trang chủ", "Back to Home")}
          </button>
          <h1 className="font-display font-extrabold text-2xl sm:text-3xl text-[#0F2152] tracking-tight pt-1">
            {t("Cài đặt Hệ thống & Học tập", "System & Learning Settings")}
          </h1>
          <p className="text-xs sm:text-sm text-slate-600">
            {t(
              "Tùy chỉnh khối lớp, dữ liệu học Offline, giao diện đọc và liên kết sang trang Cài đặt Tài khoản riêng.",
              "Customize grade level, offline cache, reading mode, or switch to Account & Language settings."
            )}
          </p>
        </div>

        <button
          type="button"
          onClick={onOpenAccountSettings}
          className="btn-3d-primary px-4 py-2.5 rounded-full bg-gradient-to-r from-[#5B4CE6] to-[#2563EB] text-white text-xs font-extrabold inline-flex items-center gap-1.5 shrink-0"
        >
          <UserIcon className="w-3.5 h-3.5" />
          {t("Cài đặt Tài khoản & Ngôn ngữ →", "Account & Language Settings →")}
        </button>

        {savedToast && (
          <div className="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-full bg-emerald-50 border border-emerald-200 text-emerald-800 text-xs font-bold shadow-xs">
            <CheckCircle2 className="w-4 h-4 text-emerald-600" />
            {savedToast}
          </div>
        )}
      </div>

      {/* 2. Khối lớp & Chương trình học */}
      <section className="glass-card-3d rounded-3xl p-4 sm:p-6 space-y-4">
        <div className="flex items-center gap-2 text-sm font-extrabold text-slate-900">
          <GraduationCap className="w-4 h-4 text-indigo-600" />
          {t("Khối lớp & Khung chương trình", "Grade Level & Curriculum")}
        </div>

        <div className="space-y-2">
          <div className="text-xs font-bold text-slate-500">
            {t("Chọn khối lớp mặc định", "Default Grade Level")}
          </div>
          <div className="grid grid-cols-2 sm:grid-cols-4 gap-2.5">
            {([10, 11, 12, "all"] as GradeFilter[]).map((g) => (
              <button
                key={String(g)}
                type="button"
                onClick={() => {
                  onGradeChange(g);
                  flashSaved(
                    g === "all"
                      ? t("Đã chọn Tất cả khối", "Selected All Grades")
                      : t(`Đã chuyển sang Lớp ${g}`, `Switched to Grade ${g}`)
                  );
                }}
                className={`py-2.5 px-3 rounded-xl text-xs font-bold border transition-all ${
                  grade === g
                    ? "bg-gradient-to-r from-[#5B4CE6] to-[#2563EB] text-white border-indigo-600 shadow-sm"
                    : "bg-white hover:bg-indigo-50/70 border-slate-200 text-slate-700"
                }`}
              >
                {g === "all" ? t("Tất cả (10–12)", "All (10–12)") : t(`Lớp ${g}`, `Grade ${g}`)}
              </button>
            ))}
          </div>
        </div>

        <div className="py-3 px-4 rounded-2xl text-xs font-bold border bg-emerald-50/85 border-emerald-200 text-emerald-800 flex items-center gap-2">
          <Sparkles className="w-4 h-4 text-emerald-600 shrink-0" />
          {t(
            "Chuẩn Chương trình GDPT 2018 (Toán – Vật lí – Hóa học THPT · Kết nối tri thức / Chân trời / Cánh diều)",
            "Vietnam National Curriculum GDPT 2018 (Math · Physics · Chemistry)"
          )}
        </div>
      </section>

      {/* 3. PWA & Học Offline */}
      <section className="glass-card-3d rounded-3xl p-4 sm:p-6 space-y-3">
        <div className="flex items-center gap-2 text-sm font-extrabold text-slate-900">
          <BookOpen className="w-4 h-4 text-indigo-600" />
          {t("Ứng dụng PWA & Tải học Offline", "PWA App & Offline Cache")}
        </div>
        <PwaInstallPrompt />
      </section>

      {/* 4. Hiển thị & Tùy chỉnh học tập */}
      <section className="glass-card-3d rounded-3xl p-4 sm:p-6 space-y-3">
        <div className="flex items-center gap-2 text-sm font-extrabold text-slate-900">
          <Sliders className="w-4 h-4 text-indigo-600" />
          {t("Hiển thị & Tùy chỉnh học tập", "Display & Learning Preferences")}
        </div>

        <div className="grid sm:grid-cols-2 gap-3">
          <div className="flex items-center justify-between gap-3 rounded-2xl bg-white/90 border border-slate-200 px-4 py-3">
            <div className="flex items-center gap-2.5 min-w-0">
              <Bell className="w-4 h-4 text-amber-500 shrink-0" />
              <div className="min-w-0">
                <div className="text-xs font-bold text-slate-800">
                  {t("Nhắc nhở chuỗi ngày học", "Daily Streak Reminder")}
                </div>
                <div className="text-[11px] text-slate-500">
                  {t("Giữ lửa Streak mỗi ngày", "Keep your daily learning streak")}
                </div>
              </div>
            </div>
            <button
              type="button"
              role="switch"
              aria-checked={studyReminder}
              onClick={() => {
                const next = !studyReminder;
                setStudyReminder(next);
                try {
                  localStorage.setItem("sagedawn_pref_reminder", next ? "1" : "0");
                } catch {
                  // ignore
                }
                flashSaved(t("Đã cập nhật nhắc nhở", "Reminder preference saved"));
              }}
              className={`px-3 py-1.5 rounded-full text-xs font-bold border transition-colors shrink-0 ${
                studyReminder
                  ? "bg-indigo-600 text-white border-indigo-600"
                  : "bg-slate-100 text-slate-600 border-slate-200"
              }`}
            >
              {studyReminder ? t("Đang bật", "On") : t("Đang tắt", "Off")}
            </button>
          </div>

          <div className="flex items-center justify-between gap-3 rounded-2xl bg-white/90 border border-slate-200 px-4 py-3">
            <div className="flex items-center gap-2.5 min-w-0">
              <BookOpen className="w-4 h-4 text-indigo-500 shrink-0" />
              <div className="min-w-0">
                <div className="text-xs font-bold text-slate-800">
                  {t("Chế độ đọc tập trung", "Focus Reading Mode")}
                </div>
                <div className="text-[11px] text-slate-500">
                  {t("Cỡ chữ thoáng khi đọc lý thuyết", "Larger comfortable font for theory")}
                </div>
              </div>
            </div>
            <button
              type="button"
              role="switch"
              aria-checked={focusModeDefault}
              onClick={() => {
                const next = !focusModeDefault;
                setFocusModeDefault(next);
                try {
                  localStorage.setItem("sagedawn_pref_focus", next ? "1" : "0");
                } catch {
                  // ignore
                }
                flashSaved(t("Đã cập nhật chế độ đọc", "Reading mode saved"));
              }}
              className={`px-3 py-1.5 rounded-full text-xs font-bold border transition-colors shrink-0 ${
                focusModeDefault
                  ? "bg-indigo-600 text-white border-indigo-600"
                  : "bg-slate-100 text-slate-600 border-slate-200"
              }`}
            >
              {focusModeDefault ? t("Đang bật", "On") : t("Đang tắt", "Off")}
            </button>
          </div>

          <div className="sm:col-span-2 flex items-center justify-between gap-3 rounded-2xl bg-white/90 border border-slate-200 px-4 py-3">
            <div className="flex items-center gap-2.5 min-w-0">
              <Activity className="w-4 h-4 text-emerald-600 shrink-0" />
              <div className="min-w-0">
                <div className="text-xs font-bold text-slate-800">
                  {t("Hiển thị bộ đếm FPS thời gian thực", "Real-time FPS Counter")}
                </div>
                <div className="text-[11px] text-slate-500">
                  {t(
                    "Phím tắt Ctrl+Shift+F · Theo dõi mượt mà 60 FPS khi chạy mô phỏng 2D/3D",
                    "Shortcut Ctrl+Shift+F · Monitor 60 FPS performance in 2D/3D Labs"
                  )}
                </div>
              </div>
            </div>
            <button
              type="button"
              role="switch"
              aria-checked={showFpsHud}
              onClick={() => {
                onToggleFpsHud();
                flashSaved(t("Đã cập nhật FPS HUD", "FPS HUD updated"));
              }}
              className={`px-3 py-1.5 rounded-full text-xs font-bold border transition-colors shrink-0 ${
                showFpsHud
                  ? "bg-emerald-600 text-white border-emerald-600"
                  : "bg-slate-100 text-slate-700 border-slate-200 hover:bg-slate-200"
              }`}
            >
              {showFpsHud ? t("Đang bật", "On") : t("Đang tắt", "Off")}
            </button>
          </div>
        </div>
      </section>
    </div>
  );
};
