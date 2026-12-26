import React from "react";
import {
  ArrowRight,
  BookOpen,
  Crown,
  FlaskConical,
  FolderHeart,
  GraduationCap,
  Home,
  Pencil,
  Settings,
  ShieldCheck,
  Store,
} from "lucide-react";
import { useLanguage } from "../../context/LanguageContext";
import type { Step } from "../../routes/routes";
import type { StudyMode, WorkspaceLaunchMode } from "../../types";

interface AppSidebarProps {
  step: Step;
  studyMode: StudyMode;
  workspaceInitialMode: WorkspaceLaunchMode;
  showAchievements: boolean;
  isAdmin: boolean;
  totalLessonsCount: number;
  mobileMenuOpen: boolean;
  onCloseMobileMenu: () => void;
  onGoHome: () => void;
  onNavigateStudyMode: (mode: StudyMode, forcePicker?: boolean) => void;
  onOpenExamHub: () => void;
  onOpenCommunityHub: () => void;
  onOpenLibraryHub: () => void;
  onOpenAchievementsPage: () => void;
  onOpenSettingsPage: () => void;
  onOpenAdminPage: () => void;
}

interface SidebarNavItem {
  id: string;
  label: string;
  inBottomBar: boolean;
  icon: React.ReactNode;
  active: boolean;
  onClick: () => void;
}

export const AppSidebar: React.FC<AppSidebarProps> = ({
  step,
  studyMode,
  workspaceInitialMode,
  showAchievements,
  isAdmin,
  totalLessonsCount,
  mobileMenuOpen,
  onCloseMobileMenu,
  onGoHome,
  onNavigateStudyMode,
  onOpenExamHub,
  onOpenCommunityHub,
  onOpenLibraryHub,
  onOpenAchievementsPage,
  onOpenSettingsPage,
  onOpenAdminPage,
}) => {
  const { t } = useLanguage();

  const navItems: SidebarNavItem[] = [
    {
      id: "home",
      label: t("Trang chủ", "Home"),
      inBottomBar: true,
      icon: <Home className="w-4 h-4 shrink-0" />,
      active: step === "welcome",
      onClick: onGoHome,
    },
    {
      id: "theory-hub",
      label: t("Lý thuyết", "Theory"),
      inBottomBar: true,
      icon: <BookOpen className="w-4 h-4 shrink-0" />,
      active:
        ((step === "lessons" || step === "subjects") && studyMode === "theory") ||
        (step === "workspace" && workspaceInitialMode !== "practice" && workspaceInitialMode !== "lab"),
      onClick: () => onNavigateStudyMode("theory"),
    },
    {
      id: "practice",
      label: t("Bài tập", "Practice"),
      inBottomBar: false,
      icon: <Pencil className="w-4 h-4 shrink-0" />,
      active:
        step === "practice_hub" ||
        ((step === "lessons" || step === "subjects") && studyMode === "practice") ||
        (step === "workspace" && workspaceInitialMode === "practice"),
      onClick: () => onNavigateStudyMode("practice"),
    },
    {
      id: "sandbox",
      label: t("Mô phỏng 2D/3D", "2D/3D Labs"),
      inBottomBar: true,
      icon: <FlaskConical className="w-4 h-4 shrink-0" />,
      active:
        step === "sim_gallery" ||
        ((step === "lessons" || step === "subjects") && studyMode === "simulation") ||
        step === "sandbox" ||
        (step === "workspace" && workspaceInitialMode === "lab"),
      onClick: () => onNavigateStudyMode("simulation"),
    },
    {
      id: "exam",
      label: t("Luyện đề / Thi thử", "Mock Exams"),
      inBottomBar: true,
      icon: <GraduationCap className="w-4 h-4 shrink-0" />,
      active: step === "exam",
      onClick: onOpenExamHub,
    },
    {
      id: "community",
      label: t("Chợ học liệu", "Community"),
      inBottomBar: false,
      icon: <Store className="w-4 h-4 shrink-0" />,
      active: step === "community" || step === "exam_builder",
      onClick: onOpenCommunityHub,
    },
    {
      id: "library",
      label: t("Thư viện của tôi", "My Library"),
      inBottomBar: false,
      icon: <FolderHeart className="w-4 h-4 shrink-0" />,
      active: step === "library",
      onClick: onOpenLibraryHub,
    },
    {
      id: "achievements",
      label: t("Thành tích", "Achievements"),
      inBottomBar: true,
      icon: <ShieldCheck className="w-4 h-4 shrink-0" />,
      active: step === "achievements" || showAchievements,
      onClick: onOpenAchievementsPage,
    },
    {
      id: "settings",
      label: t("Cài đặt", "Settings"),
      inBottomBar: false,
      icon: <Settings className="w-4 h-4 shrink-0" />,
      active: step === "settings",
      onClick: onOpenSettingsPage,
    },
    ...(isAdmin
      ? [
          {
            id: "admin",
            label: t("Quản trị (Admin)", "Admin Panel"),
            inBottomBar: false,
            icon: <Crown className="w-4 h-4 shrink-0 text-amber-300" />,
            active: step === "admin",
            onClick: onOpenAdminPage,
          },
        ]
      : []),
  ];

  const sidebarContent = (
    <div className="flex flex-col justify-between h-full min-h-[608px] pt-0 pb-0 px-3 select-none relative overflow-x-hidden">
      <div
        className="pointer-events-none absolute top-[28%] -right-12 w-44 h-44 rounded-full opacity-40"
        style={{
          background: "radial-gradient(circle, rgba(56,189,248,0.48) 0%, transparent 70%)",
        }}
      />

      <div className="space-y-1.5 relative z-10 shrink-0">
        <button
          type="button"
          onClick={onGoHome}
          className="w-[calc(100%+1.5rem)] -mx-3 flex flex-col items-center text-center group"
        >
          <div className="w-full overflow-hidden">
            <img
              src="/sidebar-top-logo-exact.webp"
              alt="Sagedawn Logo 3D"
              width={448}
              height={168}
              decoding="async"
              style={{
                WebkitMaskImage: "linear-gradient(to bottom, black 82%, transparent 100%)",
                maskImage: "linear-gradient(to bottom, black 82%, transparent 100%)",
              }}
              className="w-full h-[58px] object-cover object-center group-hover:scale-[1.03] transition-transform duration-200 pointer-events-none"
            />
          </div>
          <div className="font-display font-extrabold text-[19px] tracking-tight text-white -mt-1 leading-none drop-shadow-xs">
            Sagedawn
          </div>
          <div className="text-[10.5px] text-sky-200/95 font-medium mt-0.5">
            {t("Học để vươn xa", "Learn to Reach Further")}
          </div>
        </button>

        <nav className="space-y-0.5">
          {navItems.map((item) => (
            <button
              key={item.id}
              type="button"
              onClick={item.onClick}
              className={`w-full flex items-center gap-2.5 px-3 py-[7px] rounded-xl text-[12.5px] font-semibold transition-all text-left ${
                item.active
                  ? "bg-gradient-to-r from-[#7B5CFA] via-[#4C7EFF] to-[#3CC8FF] text-white nav-active-3d"
                  : "text-indigo-50/95 hover:text-white hover:bg-white/12 hover:-translate-y-0.5 hover:shadow-[inset_0_1px_0_rgba(255,255,255,0.22),0_4px_12px_rgba(7,15,58,0.35)] active:translate-y-0.5"
              }`}
            >
              <span className={item.active ? "text-white drop-shadow-xs" : "text-[#67B8FF]"}>
                {item.icon}
              </span>
              <span className="truncate">{item.label}</span>
              {!item.active && item.inBottomBar && (
                <span className="lg:hidden ml-auto text-[9px] font-bold px-1.5 py-0.5 rounded bg-white/10 text-sky-200/80 shrink-0">
                  {t("Tab dưới", "Bottom")}
                </span>
              )}
              {item.active && <ArrowRight className="w-3.5 h-3.5 ml-auto shrink-0 opacity-95" />}
            </button>
          ))}
        </nav>
      </div>

      <button
        type="button"
        data-testid="sidebar-promo-card"
        onClick={() => onNavigateStudyMode("theory", true)}
        className="relative mt-auto -mx-3 w-[calc(100%+1.5rem)] flex-1 min-h-[220px] max-h-[382px] lg:max-h-[334px] overflow-hidden group text-center focus:outline-none block"
      >
        <div className="absolute inset-0 flex items-end justify-center pointer-events-none">
          <div
            data-testid="sidebar-promo-frame"
            className="relative h-full max-w-full aspect-[896/1336]"
          >
            <img
              src="/sidebar-bottom-exact.webp"
              alt="Học tốt hơn mỗi ngày cùng Sagedawn"
              width={448}
              height={668}
              decoding="async"
              style={{
                WebkitMaskImage: "linear-gradient(to bottom, transparent 0%, black 10%)",
                maskImage: "linear-gradient(to bottom, transparent 0%, black 10%)",
              }}
              className="w-full h-full object-contain object-bottom group-hover:scale-[1.02] transition-transform duration-300"
            />
            <div
              data-testid="sidebar-promo-text"
              className="absolute inset-x-0 flex items-center justify-center px-3"
              style={{ top: "36.5%", bottom: "36.5%" }}
            >
              <p className="text-[12px] font-bold text-white leading-[1.35] drop-shadow-[0_2px_10px_rgba(10,20,76,0.9)]">
                {t("Ôn tập ngay", "Quick Review")}
                <br />
                {t(`${totalLessonsCount} bài SGK`, `${totalLessonsCount} Lessons`)}
                <br />
                <span className="text-sky-100 font-extrabold">Sagedawn →</span>
              </p>
            </div>
          </div>
        </div>
      </button>
    </div>
  );

  return (
    <>
      {/* Desktop Fixed Cosmic Left Sidebar */}
      <aside className="hidden lg:block w-[224px] shrink-0 sticky top-0 h-screen pt-[env(safe-area-inset-top)] overflow-y-auto overflow-x-hidden bg-gradient-to-b from-[#10205E] via-[#132476] to-[#1D2898] border-r border-[#4A5BE8]/50 shadow-[4px_0_28px_-8px_rgba(13,22,74,0.45)] z-30">
        {sidebarContent}
      </aside>

      {/* Mobile Drawer Sidebar */}
      {mobileMenuOpen && (
        <div
          role="dialog"
          aria-modal="true"
          aria-label={t("Thanh điều hướng", "Navigation drawer")}
          className="fixed inset-0 z-50 lg:hidden flex"
        >
          <div className="w-64 h-full pt-[max(0.75rem,env(safe-area-inset-top))] bg-gradient-to-b from-[#112365] via-[#132476] to-[#1D2898] shadow-2xl overflow-y-auto">
            {sidebarContent}
          </div>
          <button
            type="button"
            aria-label={t("Đóng thanh điều hướng", "Close navigation drawer")}
            className="flex-1 bg-black/50 focus:outline-none focus-visible:ring-2 focus-visible:ring-inset focus-visible:ring-white/80"
            onClick={onCloseMobileMenu}
          />
        </div>
      )}
    </>
  );
};
