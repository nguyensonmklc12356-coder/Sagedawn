import React from "react";
import { BookOpen, FlaskConical, GraduationCap, Home, Trophy } from "lucide-react";
import { useLanguage } from "../context/LanguageContext";

export type MobileNavTabId = "welcome" | "theory" | "simulation" | "exam" | "achievements";

export interface MobileBottomNavProps {
  activeTab: MobileNavTabId | null;
  onSelectHome: () => void;
  onSelectTheory: () => void;
  onSelectSimulation: () => void;
  onSelectExam: () => void;
  onSelectAchievements: () => void;
}

export const MobileBottomNav: React.FC<MobileBottomNavProps> = ({
  activeTab,
  onSelectHome,
  onSelectTheory,
  onSelectSimulation,
  onSelectExam,
  onSelectAchievements,
}) => {
  const { t } = useLanguage();
  const tabs: Array<{
    id: MobileNavTabId;
    label: string;
    icon: React.ReactNode;
    onClick: () => void;
  }> = [
    {
      id: "welcome",
      label: t("Trang chủ", "Home"),
      icon: <Home className="w-[18px] h-[18px] shrink-0" />,
      onClick: onSelectHome,
    },
    {
      id: "theory",
      label: t("Lý thuyết", "Theory"),
      icon: <BookOpen className="w-[18px] h-[18px] shrink-0" />,
      onClick: onSelectTheory,
    },
    {
      id: "simulation",
      label: t("Mô phỏng", "Labs"),
      icon: <FlaskConical className="w-[18px] h-[18px] shrink-0" />,
      onClick: onSelectSimulation,
    },
    {
      id: "exam",
      label: t("Thi thử", "Exams"),
      icon: <GraduationCap className="w-[18px] h-[18px] shrink-0" />,
      onClick: onSelectExam,
    },
    {
      id: "achievements",
      label: t("Thành tích", "Awards"),
      icon: <Trophy className="w-[18px] h-[18px] shrink-0" />,
      onClick: onSelectAchievements,
    },
  ];

  return (
    <div className="lg:hidden fixed bottom-0 inset-x-0 z-[35] px-3 pb-[calc(0.65rem+env(safe-area-inset-bottom))] pointer-events-none">
      <nav
        data-testid="mobile-bottom-nav"
        aria-label="Điều hướng di động"
        className="pointer-events-auto max-w-md mx-auto rounded-[28px] bg-white/85 backdrop-blur-2xl border border-white/95 shadow-[0_16px_40px_-8px_rgba(15,23,42,0.28),0_2px_8px_rgba(79,70,229,0.12)] p-1.5"
      >
        <div className="grid grid-cols-5 gap-0.5">
          {tabs.map((tab) => {
            const isActive = activeTab === tab.id;
            return (
              <button
                key={tab.id}
                type="button"
                onClick={tab.onClick}
                aria-current={isActive ? "page" : undefined}
                data-active={isActive ? "true" : "false"}
                className={`min-h-[50px] rounded-[22px] flex flex-col items-center justify-center gap-0.5 px-1 transition-all active:scale-95 ${
                  isActive
                    ? "bg-gradient-to-br from-[#5B4CE6] to-[#2563EB] text-white font-extrabold shadow-[0_6px_16px_-4px_rgba(79,70,229,0.65)]"
                    : "bg-transparent text-slate-600 hover:text-indigo-600 font-semibold"
                }`}
              >
                {tab.icon}
                <span className="text-[10px] leading-tight truncate max-w-full">
                  {tab.label}
                </span>
              </button>
            );
          })}
        </div>
      </nav>
    </div>
  );
};
