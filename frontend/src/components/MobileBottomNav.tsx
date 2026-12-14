import React from "react";
import { BookOpen, FlaskConical, GraduationCap, Home, Trophy } from "lucide-react";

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
  const tabs: Array<{
    id: MobileNavTabId;
    label: string;
    icon: React.ReactNode;
    onClick: () => void;
  }> = [
    {
      id: "welcome",
      label: "Trang chủ",
      icon: <Home className="w-[18px] h-[18px] shrink-0" />,
      onClick: onSelectHome,
    },
    {
      id: "theory",
      label: "Lý thuyết",
      icon: <BookOpen className="w-[18px] h-[18px] shrink-0" />,
      onClick: onSelectTheory,
    },
    {
      id: "simulation",
      label: "Mô phỏng",
      icon: <FlaskConical className="w-[18px] h-[18px] shrink-0" />,
      onClick: onSelectSimulation,
    },
    {
      id: "exam",
      label: "Thi thử",
      icon: <GraduationCap className="w-[18px] h-[18px] shrink-0" />,
      onClick: onSelectExam,
    },
    {
      id: "achievements",
      label: "Thành tích",
      icon: <Trophy className="w-[18px] h-[18px] shrink-0" />,
      onClick: onSelectAchievements,
    },
  ];

  return (
    <nav
      data-testid="mobile-bottom-nav"
      aria-label="Điều hướng di động"
      className="lg:hidden fixed bottom-0 inset-x-0 z-[35] bg-white/95 backdrop-blur-md border-t border-indigo-100 shadow-[0_-6px_24px_rgba(15,23,42,0.08)] pb-[env(safe-area-inset-bottom)]"
    >
      <div className="grid grid-cols-5">
        {tabs.map((tab) => {
          const isActive = activeTab === tab.id;
          return (
            <button
              key={tab.id}
              type="button"
              onClick={tab.onClick}
              aria-current={isActive ? "page" : undefined}
              data-active={isActive ? "true" : "false"}
              className={`min-h-[54px] flex flex-col items-center justify-center gap-0.5 px-1 transition-colors relative ${
                isActive
                  ? "text-indigo-600 font-bold"
                  : "text-slate-500 hover:text-indigo-600 font-medium"
              }`}
            >
              {isActive && (
                <span
                  aria-hidden="true"
                  className="absolute top-0 inset-x-4 h-0.5 rounded-full bg-gradient-to-r from-indigo-500 to-sky-500"
                />
              )}
              <span
                className={`p-1 rounded-xl transition-colors ${
                  isActive ? "bg-indigo-50 text-indigo-600" : ""
                }`}
              >
                {tab.icon}
              </span>
              <span className="text-[10.5px] leading-tight truncate max-w-full">
                {tab.label}
              </span>
            </button>
          );
        })}
      </div>
    </nav>
  );
};
