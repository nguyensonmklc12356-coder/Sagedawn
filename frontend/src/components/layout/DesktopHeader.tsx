import React from "react";
import {
  Bell,
  ChevronDown,
  Crown,
  Flame,
  LogIn,
  Sparkles,
  User as UserIcon,
  X,
} from "lucide-react";
import { resolveMediaUrl } from "../../api/http";
import { useLanguage } from "../../context/LanguageContext";
import type { Step } from "../../routes/routes";
import type { GradeFilter, UserOut, WorkspaceLaunchMode } from "../../types";
import { GlobalSearchBar } from "../GlobalSearchBar";
import { PwaInstallPrompt } from "../PwaInstallPrompt";

interface DesktopHeaderProps {
  step: Step;
  isOverlayTopbar: boolean;
  navSearch: string;
  onNavSearchChange: (val: string) => void;
  onSubmitFullSearch: (query: string) => void;
  onOpenLesson: (id: string, mode?: WorkspaceLaunchMode) => void;
  onOpenSandbox: () => void;
  onOpenGeometry3D: () => void;
  onOpenPractice: () => void;
  onOpenSettingsPage: () => void;
  onOpenStreakPopover: () => void;
  streakCount: number;
  grade: GradeFilter;
  showNotifications: boolean;
  notificationsRead: boolean;
  onToggleNotifications: () => void;
  onCloseNotifications: () => void;
  onOpenExamHub: () => void;
  totalLessonsCount: number;
  user: UserOut | null;
  authLoading: boolean;
  userInitials: string;
  onOpenAdminPage: () => void;
  onOpenProfilePage: () => void;
  onOpenAuthModal: () => void;
}

export const DesktopHeader: React.FC<DesktopHeaderProps> = ({
  step,
  isOverlayTopbar,
  navSearch,
  onNavSearchChange,
  onSubmitFullSearch,
  onOpenLesson,
  onOpenSandbox,
  onOpenGeometry3D,
  onOpenPractice,
  onOpenSettingsPage,
  onOpenStreakPopover,
  streakCount,
  grade,
  showNotifications,
  notificationsRead,
  onToggleNotifications,
  onCloseNotifications,
  onOpenExamHub,
  totalLessonsCount,
  user,
  authLoading,
  userInitials,
  onOpenAdminPage,
  onOpenProfilePage,
  onOpenAuthModal,
}) => {
  const { t } = useLanguage();

  return (
    <header
      className={`hidden lg:flex z-40 min-h-[calc(4rem+env(safe-area-inset-top))] pt-[env(safe-area-inset-top)] px-2.5 sm:px-7 items-center justify-between gap-1.5 sm:gap-4 ${
        isOverlayTopbar
          ? "absolute top-0 inset-x-0"
          : "sticky top-0 bg-[#E8EFFF]/88 backdrop-blur-xl border-b border-white/75 shadow-[0_6px_20px_-10px_rgba(37,63,168,0.16)]"
      }`}
    >
      <div className="flex items-center gap-1.5 sm:gap-3 flex-1 min-w-0">
        <GlobalSearchBar
          value={navSearch}
          onChange={onNavSearchChange}
          isOverlayTopbar={isOverlayTopbar}
          onSubmitFullSearch={onSubmitFullSearch}
          onOpenLesson={onOpenLesson}
          onOpenSandbox={onOpenSandbox}
          onOpenGeometry3D={onOpenGeometry3D}
          onOpenPractice={onOpenPractice}
          onOpenSettings={onOpenSettingsPage}
        />
      </div>

      <div className="flex items-center gap-1.5 sm:gap-2.5 shrink-0">
        <PwaInstallPrompt compact />

        <button
          type="button"
          onClick={onOpenStreakPopover}
          title="Chuỗi ngày học & Khiên đóng băng Streak"
          className={`hidden sm:inline-flex items-center gap-1 px-3 py-1.5 rounded-full text-xs font-extrabold ${
            isOverlayTopbar
              ? "pill-3d-glass text-amber-700"
              : "bg-amber-50 border border-amber-200 text-amber-700 hover:bg-amber-100 transition-colors"
          }`}
        >
          <Flame className="w-3.5 h-3.5 text-amber-500" />
          <span className="font-mono-num">{streakCount}</span>
        </button>

        <button
          type="button"
          onClick={onOpenSettingsPage}
          title="Đổi Khối lớp & Cài đặt"
          className={`hidden sm:inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-full text-xs font-bold ${
            isOverlayTopbar
              ? "pill-3d-glass text-[#0F2152]"
              : "bg-indigo-50 border border-indigo-200 text-indigo-700 hover:bg-indigo-100 transition-colors"
          }`}
        >
          {grade === "all" ? t("Tất cả khối", "All Grades") : t(`Lớp ${grade}`, `Grade ${grade}`)} · GDPT 2018
          <ChevronDown className="w-3.5 h-3.5 opacity-80" />
        </button>

        <div className="relative">
          <button
            type="button"
            onClick={onToggleNotifications}
            aria-label="Thông báo cập nhật"
            className={`relative w-9 h-9 rounded-full flex items-center justify-center ${
              isOverlayTopbar
                ? "pill-3d-glass text-[#0F2152]"
                : "bg-slate-100 border border-slate-200 text-slate-700 hover:bg-slate-200 transition-colors"
            }`}
          >
            <Bell className="w-4 h-4" />
            {!notificationsRead && (
              <span className="absolute -top-0.5 -right-0.5 px-1 min-w-[16px] h-4 rounded-full bg-rose-500 text-white text-[9px] font-bold flex items-center justify-center shadow-[0_2px_0_#BE123C,0_4px_8px_rgba(244,63,94,0.45)]">
                2
              </span>
            )}
          </button>

          {showNotifications && (
            <div className="fixed left-3 right-3 top-16 sm:absolute sm:left-auto sm:right-0 sm:top-auto sm:mt-2 sm:w-80 rounded-2xl bg-white border border-indigo-100 shadow-[0_20px_44px_-12px_rgba(15,33,82,0.22)] p-4 text-xs text-slate-700 space-y-2.5 z-50 animate-slide-enter">
              <div className="flex items-center justify-between">
                <span className="font-display font-extrabold text-[#0F2152] flex items-center gap-1.5">
                  <Sparkles className="w-3.5 h-3.5 text-indigo-600" />
                  {t("Cập nhật mới trên Sagedawn", "What's New on Sagedawn")}
                </span>
                <button
                  type="button"
                  onClick={onCloseNotifications}
                  className="text-slate-400 hover:text-slate-700"
                >
                  <X className="w-3.5 h-3.5" />
                </button>
              </div>
              <button
                type="button"
                onClick={() => {
                  onCloseNotifications();
                  onOpenExamHub();
                }}
                className="w-full text-left p-2.5 rounded-xl bg-indigo-50/75 hover:bg-indigo-100/75 border border-indigo-100 transition-colors"
              >
                <div className="font-bold text-[#0F2152]">Kho Luyện đề GDPT 2018 đã mở!</div>
                <p className="text-slate-600 mt-0.5 leading-relaxed">
                  Đủ 3 định dạng mới (TN 4 lựa chọn, Đúng/Sai, Trả lời ngắn) + Lab kiểm chứng.
                </p>
              </button>
              <div className="p-2.5 rounded-xl bg-emerald-50/75 border border-emerald-100">
                <div className="font-bold text-[#0F2152]">11 Phòng Lab 2D/3D &amp; Chế độ Offline</div>
                <p className="text-slate-600 mt-0.5 leading-relaxed">
                  Vào Cài đặt để tải sẵn {totalLessonsCount} bài lý thuyết &amp; KaTeX học mọi lúc không cần mạng.
                </p>
              </div>
            </div>
          )}
        </div>

        {user?.role === "admin" && (
          <button
            type="button"
            data-testid="open-admin-page-btn"
            onClick={onOpenAdminPage}
            title="Bảng điều khiển Quản trị viên (Admin)"
            className="inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-full text-xs font-extrabold bg-gradient-to-r from-amber-400 to-orange-500 text-white shadow-md hover:brightness-105 transition-all"
          >
            <Crown className="w-3.5 h-3.5" />
            <span>Admin</span>
          </button>
        )}

        {/* Dedicated Profile Page Button (next to Auth Pill) */}
        <button
          type="button"
          data-testid="open-profile-page-btn"
          onClick={onOpenProfilePage}
          title="Trang Hồ sơ cá nhân & Tùy chỉnh Avatar/Banner"
          className={`inline-flex items-center justify-center gap-1.5 w-9 h-9 p-0 sm:w-auto sm:h-auto sm:px-3 sm:py-1.5 rounded-full text-xs font-bold shrink-0 ${
            step === "profile"
              ? "btn-3d-primary bg-gradient-to-r from-[#5B4CE6] to-[#2563EB] text-white"
              : isOverlayTopbar
              ? "pill-3d-glass text-[#0F2152]"
              : "bg-white border border-slate-200 text-slate-800 hover:bg-slate-100 transition-colors"
          }`}
        >
          <UserIcon className="w-3.5 h-3.5" />
          <span className="hidden sm:inline">{t("Hồ sơ", "Profile")}</span>
        </button>

        {/* Real Auth / Profile Pill */}
        <button
          type="button"
          data-testid="auth-profile-trigger"
          onClick={onOpenAuthModal}
          className={`inline-flex items-center justify-center gap-0 w-9 h-9 p-0 sm:w-auto sm:h-auto sm:gap-1.5 sm:pl-1 sm:pr-2.5 sm:py-1 rounded-full max-w-[165px] shrink-0 ${
            isOverlayTopbar
              ? "pill-3d-glass text-[#0F2152]"
              : "bg-slate-100 border border-slate-200 text-slate-800 hover:bg-slate-200 transition-colors"
          }`}
        >
          {user?.avatar_url ? (
            <img
              src={resolveMediaUrl(user.avatar_url)}
              alt={user.full_name}
              width={28}
              height={28}
              decoding="async"
              referrerPolicy="no-referrer"
              className="w-7 h-7 rounded-full object-cover shrink-0 border border-indigo-200"
            />
          ) : (
            <span className="w-7 h-7 rounded-full bg-gradient-to-br from-indigo-500 to-violet-600 text-white text-[11px] font-extrabold flex items-center justify-center shadow-[inset_0_1.5px_0_rgba(255,255,255,0.45),0_2px_6px_rgba(79,70,229,0.45)] shrink-0">
              {user ? userInitials : <LogIn className="w-3.5 h-3.5" />}
            </span>
          )}
          <span className="hidden sm:inline text-xs font-bold truncate">
            {authLoading ? "..." : user ? user.full_name : t("Đăng nhập", "Sign in")}
          </span>
          {user && <ChevronDown className="hidden sm:inline w-3.5 h-3.5 opacity-90 shrink-0" />}
        </button>
      </div>
    </header>
  );
};
