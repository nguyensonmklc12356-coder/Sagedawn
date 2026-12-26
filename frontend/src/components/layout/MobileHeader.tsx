import React from "react";
import { ArrowLeft, Crown, Flame, LogIn, Menu, Search, X } from "lucide-react";
import { resolveMediaUrl } from "../../api/http";
import { useLanguage } from "../../context/LanguageContext";
import type { Step } from "../../routes/routes";
import type { UserOut, WorkspaceLaunchMode } from "../../types";
import { GlobalSearchBar } from "../GlobalSearchBar";

interface MobileHeaderProps {
  step: Step;
  activeLessonTitle?: string;
  streakCount: number;
  mobileSearchOpen: boolean;
  navSearch: string;
  user: UserOut | null;
  userInitials: string;
  onOpenMobileMenu: () => void;
  onGoHome: () => void;
  onOpenStreakPopover: () => void;
  onToggleMobileSearch: () => void;
  onCloseMobileSearch: () => void;
  onOpenAdminPage: () => void;
  onOpenProfilePage: () => void;
  onOpenAuthModal: () => void;
  onNavSearchChange: (val: string) => void;
  onSubmitFullSearch: (query: string) => void;
  onOpenLesson: (id: string, mode?: WorkspaceLaunchMode) => void;
  onOpenSandbox: () => void;
  onOpenGeometry3D: () => void;
  onOpenPractice: () => void;
  onOpenSettingsPage: () => void;
}

export const MobileHeader: React.FC<MobileHeaderProps> = ({
  step,
  activeLessonTitle,
  streakCount,
  mobileSearchOpen,
  navSearch,
  user,
  userInitials,
  onOpenMobileMenu,
  onGoHome,
  onOpenStreakPopover,
  onToggleMobileSearch,
  onCloseMobileSearch,
  onOpenAdminPage,
  onOpenProfilePage,
  onOpenAuthModal,
  onNavSearchChange,
  onSubmitFullSearch,
  onOpenLesson,
  onOpenSandbox,
  onOpenGeometry3D,
  onOpenPractice,
  onOpenSettingsPage,
}) => {
  const { t } = useLanguage();

  const mobilePageTitle =
    step === "lessons" || step === "subjects"
      ? t("Lý thuyết", "Theory")
      : step === "practice_hub"
      ? t("Bài tập", "Practice")
      : step === "sim_gallery" || step === "sandbox"
      ? t("Mô phỏng 2D/3D", "2D/3D Labs")
      : step === "exam"
      ? t("Thi thử THPTQG", "Mock Exams")
      : step === "community" || step === "exam_builder"
      ? t("Chợ học liệu", "Community")
      : step === "library"
      ? t("Thư viện", "Library")
      : step === "achievements"
      ? t("Thành tích", "Awards")
      : step === "profile"
      ? t("Hồ sơ", "Profile")
      : step === "account"
      ? t("Tài khoản", "Account")
      : step === "settings"
      ? t("Cài đặt", "Settings")
      : step === "admin"
      ? t("Quản trị (Admin)", "Admin Panel")
      : step === "workspace"
      ? activeLessonTitle || t("Bài học", "Lesson")
      : step === "not_found"
      ? t("Không tìm thấy trang", "Page Not Found")
      : "Sagedawn";

  return (
    <>
      <header
        data-testid="mobile-app-header"
        className={`lg:hidden z-40 min-h-[calc(3.5rem+env(safe-area-inset-top))] pt-[env(safe-area-inset-top)] px-3.5 flex items-center justify-between gap-2 ${
          step === "welcome"
            ? "absolute top-0 inset-x-0 bg-transparent"
            : "sticky top-0 bg-white/85 backdrop-blur-2xl backdrop-saturate-150 border-b border-white/80 shadow-xs"
        }`}
      >
        <div className="flex items-center gap-2 min-w-0">
          <button
            type="button"
            onClick={onOpenMobileMenu}
            aria-label="Mở thanh điều hướng"
            className={`w-9 h-9 rounded-full flex items-center justify-center shrink-0 transition-colors ${
              step === "welcome"
                ? "bg-white/20 backdrop-blur-md border border-white/35 text-white"
                : "bg-slate-100/90 active:bg-slate-200 text-slate-800"
            }`}
          >
            <Menu className="w-[18px] h-[18px]" />
          </button>

          {step === "welcome" ? (
            <button
              type="button"
              onClick={onGoHome}
              className="font-display italic font-extrabold text-[19px] tracking-tight text-white drop-shadow-[0_2px_8px_rgba(15,23,42,0.45)] truncate"
            >
              Sagedawn
            </button>
          ) : (
            <button
              type="button"
              onClick={onGoHome}
              className="inline-flex items-center gap-1.5 text-sm font-extrabold text-slate-900 truncate min-w-0"
            >
              <ArrowLeft className="w-4 h-4 text-indigo-600 shrink-0" />
              <span className="truncate">{mobilePageTitle}</span>
            </button>
          )}
        </div>

        <div className="flex items-center gap-1.5 shrink-0">
          <button
            type="button"
            onClick={onOpenStreakPopover}
            title="Chuỗi ngày học & Khiên đóng băng Streak"
            className={`h-9 px-2.5 rounded-full text-xs font-extrabold inline-flex items-center gap-1 ${
              step === "welcome"
                ? "bg-white/20 backdrop-blur-md border border-white/35 text-white"
                : "bg-amber-50 border border-amber-200 text-amber-700"
            }`}
          >
            <Flame className={`w-3.5 h-3.5 ${step === "welcome" ? "text-amber-300" : "text-amber-500"}`} />
            <span className="font-mono-num">{streakCount}</span>
          </button>

          <button
            type="button"
            onClick={onToggleMobileSearch}
            aria-label="Tìm kiếm"
            className={`w-9 h-9 rounded-full flex items-center justify-center ${
              step === "welcome"
                ? "bg-white/20 backdrop-blur-md border border-white/35 text-white"
                : "bg-slate-100/90 active:bg-slate-200 text-slate-700"
            }`}
          >
            {mobileSearchOpen ? <X className="w-4 h-4" /> : <Search className="w-4 h-4" />}
          </button>

          {user?.role === "admin" && (
            <button
              type="button"
              onClick={onOpenAdminPage}
              title="Bảng điều khiển Quản trị viên (Admin)"
              className="h-9 px-2.5 rounded-full bg-gradient-to-r from-amber-400 to-orange-500 text-white text-xs font-extrabold inline-flex items-center gap-1 shadow-md"
            >
              <Crown className="w-3.5 h-3.5" />
              <span>Admin</span>
            </button>
          )}

          <button
            type="button"
            onClick={() => (user ? onOpenProfilePage() : onOpenAuthModal())}
            aria-label={user ? "Hồ sơ cá nhân" : "Đăng nhập"}
            className="w-9 h-9 rounded-full p-0.5 bg-white border border-indigo-200 shadow-2xs flex items-center justify-center overflow-hidden"
          >
            {user?.avatar_url ? (
              <img
                src={resolveMediaUrl(user.avatar_url)}
                alt={user.full_name}
                width={36}
                height={36}
                decoding="async"
                referrerPolicy="no-referrer"
                className="w-full h-full rounded-full object-cover"
              />
            ) : (
              <span className="w-full h-full rounded-full bg-gradient-to-br from-indigo-500 to-violet-600 text-white text-[11px] font-extrabold flex items-center justify-center">
                {user ? userInitials : <LogIn className="w-3.5 h-3.5" />}
              </span>
            )}
          </button>
        </div>
      </header>

      {mobileSearchOpen && (
        <div className="lg:hidden sticky top-14 z-30 px-3.5 py-2.5 bg-white/95 backdrop-blur-xl border-b border-slate-200 shadow-md">
          <GlobalSearchBar
            value={navSearch}
            onChange={onNavSearchChange}
            isOverlayTopbar={false}
            onSubmitFullSearch={(q) => {
              onCloseMobileSearch();
              onSubmitFullSearch(q);
            }}
            onOpenLesson={(id, mode) => {
              onCloseMobileSearch();
              onOpenLesson(id, mode);
            }}
            onOpenSandbox={() => {
              onCloseMobileSearch();
              onOpenSandbox();
            }}
            onOpenGeometry3D={() => {
              onCloseMobileSearch();
              onOpenGeometry3D();
            }}
            onOpenPractice={() => {
              onCloseMobileSearch();
              onOpenPractice();
            }}
            onOpenSettings={() => {
              onCloseMobileSearch();
              onOpenSettingsPage();
            }}
          />
        </div>
      )}
    </>
  );
};
