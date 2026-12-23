import React, { useEffect, useState } from "react";
import { ArrowRight, Flame, Shield, Sparkles, Trophy, X } from "lucide-react";
import { useLanguage } from "../context/LanguageContext";

interface StreakPopoverProps {
  isOpen: boolean;
  currentStreak: number;
  longestStreak: number;
  lastActivityDates: string[];
  onClose: () => void;
  onOpenAchievements: () => void;
}

export function getStreakTier(days: number): {
  title: string;
  badgeClass: string;
  glowBg: string;
  nextMilestone: number;
} {
  if (days >= 14) {
    return {
      title: "Huyền thoại STEM",
      badgeClass: "bg-cyan-100 text-cyan-800 border-cyan-300",
      glowBg: "from-[#0F172A] via-[#1E3A8A] to-[#06B6D4]",
      nextMilestone: 30,
    };
  }
  if (days >= 7) {
    return {
      title: "Ngôi sao bền bỉ",
      badgeClass: "bg-violet-100 text-violet-800 border-violet-300",
      glowBg: "from-[#312E81] via-[#4F46E5] to-[#7C3AED]",
      nextMilestone: 14,
    };
  }
  if (days >= 3) {
    return {
      title: "Ngọn đuốc rực",
      badgeClass: "bg-amber-100 text-amber-800 border-amber-300",
      glowBg: "from-[#B45309] via-[#EA580C] to-[#F59E0B]",
      nextMilestone: 7,
    };
  }
  if (days >= 1) {
    return {
      title: "Tia lửa nhỏ",
      badgeClass: "bg-orange-100 text-orange-800 border-orange-200",
      glowBg: "from-[#1E293B] via-[#334155] to-[#EA580C]",
      nextMilestone: 3,
    };
  }
  return {
    title: "Chưa thắp lửa",
    badgeClass: "bg-slate-100 text-slate-600 border-slate-200",
    glowBg: "from-[#1E293B] via-[#334155] to-[#475569]",
    nextMilestone: 3,
  };
}

export const StreakPopover: React.FC<StreakPopoverProps> = ({
  isOpen,
  currentStreak,
  longestStreak,
  lastActivityDates,
  onClose,
  onOpenAchievements,
}) => {
  const { t } = useLanguage();
  const [freezeActive, setFreezeActive] = useState<boolean>(() => {
    try {
      return localStorage.getItem("sagedawn_streak_freeze") === "1";
    } catch {
      return false;
    }
  });

  useEffect(() => {
    if (!isOpen) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key === "Escape") onClose();
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [isOpen, onClose]);

  if (!isOpen) return null;

  const tier = getStreakTier(currentStreak);
  const progressPct = Math.min(100, Math.round((currentStreak / tier.nextMilestone) * 100));

  const today = new Date();
  const days7 = Array.from({ length: 7 }, (_, i) => {
    const d = new Date(today);
    d.setDate(today.getDate() - (6 - i));
    const key = d.toISOString().slice(0, 10);
    const weekday = ["CN", "T2", "T3", "T4", "T5", "T6", "T7"][d.getDay()];
    const lit =
      lastActivityDates.includes(key) || (currentStreak > 0 && 6 - i < currentStreak);
    return { key, weekday, lit, isToday: i === 6 };
  });

  const handleToggleFreeze = () => {
    const next = !freezeActive;
    setFreezeActive(next);
    try {
      localStorage.setItem("sagedawn_streak_freeze", next ? "1" : "0");
    } catch {
      // ignore
    }
  };

  return (
    <div
      className="fixed inset-0 z-50 bg-slate-950/55 backdrop-blur-xs flex items-center justify-center p-4"
      onClick={onClose}
    >
      <div
        className="w-full max-w-md rounded-3xl bg-white border border-indigo-100 shadow-2xl overflow-hidden animate-slide-enter"
        onClick={(e) => e.stopPropagation()}
      >
        {/* Top Flame Banner */}
        <div className={`bg-gradient-to-br ${tier.glowBg} text-white p-5 relative overflow-hidden`}>
          <button
            type="button"
            onClick={onClose}
            aria-label="Đóng bảng Streak"
            className="absolute top-3.5 right-3.5 p-1.5 rounded-full bg-white/15 hover:bg-white/25 text-white"
          >
            <X className="w-4 h-4" />
          </button>

          <div className="flex items-center gap-4">
            <div className="w-14 h-14 rounded-2xl bg-white/18 backdrop-blur-md border border-white/30 flex items-center justify-center shadow-inner shrink-0">
              <Flame className="w-8 h-8 text-amber-300 fill-amber-300/30" />
            </div>
            <div>
              <div className="inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full bg-white/20 text-[10.5px] font-extrabold">
                <Sparkles className="w-3 h-3 text-amber-300" />
                {tier.title}
              </div>
              <div className="font-display font-extrabold text-2xl mt-1 leading-none">
                {currentStreak} {t("ngày liên tiếp", "day streak")}
              </div>
              <div className="text-[11px] text-white/85 mt-1">
                {t("Kỷ lục dài nhất:", "Best record:")}{" "}
                <strong>{Math.max(longestStreak, currentStreak)} {t("ngày", "days")}</strong>
              </div>
            </div>
          </div>
        </div>

        {/* Body */}
        <div className="p-5 space-y-4">
          {/* 7-day calendar */}
          <div className="space-y-2">
            <div className="flex items-center justify-between text-xs font-bold text-slate-700">
              <span>{t("Lịch giữ lửa 7 ngày", "7-Day Streak Calendar")}</span>
              <span className="text-[11px] text-indigo-600">
                {t("Mục tiêu tiếp theo:", "Next milestone:")} {tier.nextMilestone} {t("ngày", "days")}
              </span>
            </div>

            <div className="grid grid-cols-7 gap-1.5">
              {days7.map((d) => (
                <div
                  key={d.key}
                  className={`rounded-2xl py-2 flex flex-col items-center justify-center gap-1 border text-[11px] font-bold ${
                    d.lit
                      ? "bg-amber-50 border-amber-300 text-amber-800 shadow-2xs"
                      : d.isToday && freezeActive
                      ? "bg-sky-50 border-sky-300 text-sky-700"
                      : "bg-slate-50 border-slate-200 text-slate-400"
                  }`}
                >
                  <span>{d.weekday}</span>
                  {d.lit ? (
                    <Flame className="w-4 h-4 text-amber-500 fill-amber-400" />
                  ) : d.isToday && freezeActive ? (
                    <Shield className="w-4 h-4 text-sky-500 fill-sky-200" />
                  ) : (
                    <span className="w-2 h-2 rounded-full bg-slate-300 my-1" />
                  )}
                </div>
              ))}
            </div>
          </div>

          {/* Milestone Progress Bar */}
          <div className="space-y-1.5">
            <div className="flex items-center justify-between text-[11px] font-bold text-slate-500">
              <span>Tiến độ mốc {tier.nextMilestone} ngày</span>
              <span className="font-mono-num text-indigo-700">
                {currentStreak}/{tier.nextMilestone}
              </span>
            </div>
            <div className="h-2.5 w-full rounded-full bg-slate-100 overflow-hidden">
              <div
                className="h-full rounded-full bg-gradient-to-r from-amber-400 via-orange-500 to-indigo-600 transition-all duration-300"
                style={{ width: `${Math.max(6, progressPct)}%` }}
              />
            </div>
            <div className="flex items-center justify-between text-[10px] text-slate-400 font-semibold">
              <span>3d · Tia lửa</span>
              <span>7d · Ngôi sao</span>
              <span>14d · Huyền thoại</span>
              <span>30d · Bậc thầy</span>
            </div>
          </div>

          {/* Streak Freeze Shield */}
          <div className="rounded-2xl bg-sky-50/80 border border-sky-200 p-3.5 flex items-center justify-between gap-3">
            <div className="flex items-center gap-2.5 min-w-0">
              <div className="w-9 h-9 rounded-xl bg-sky-100 text-sky-600 flex items-center justify-center shrink-0">
                <Shield className="w-5 h-5" />
              </div>
              <div className="min-w-0">
                <div className="text-xs font-extrabold text-sky-950">
                  {t("Khiên Đóng Băng Streak", "Streak Freeze Shield")}
                </div>
                <div className="text-[11px] text-sky-700">
                  {freezeActive
                    ? t("Đang kích hoạt — Chuỗi của bạn được bảo vệ hôm nay", "Active — Your streak is protected today")
                    : t("Bảo vệ chuỗi ngày học nếu hôm nay bạn bận", "Protect your streak if you miss a day")}
                </div>
              </div>
            </div>
            <button
              type="button"
              onClick={handleToggleFreeze}
              className={`px-3 py-1.5 rounded-xl text-xs font-bold shrink-0 border transition-colors ${
                freezeActive
                  ? "bg-sky-600 text-white border-sky-600"
                  : "bg-white text-sky-700 border-sky-300 hover:bg-sky-100"
              }`}
            >
              {freezeActive ? t("Đã bật", "Active") : t("Kích hoạt", "Activate")}
            </button>
          </div>

          <button
            type="button"
            onClick={() => {
              onClose();
              onOpenAchievements();
            }}
            className="w-full py-2.5 px-4 rounded-2xl bg-gradient-to-r from-[#5B4CE6] to-[#2563EB] text-white text-xs font-extrabold flex items-center justify-center gap-1.5 shadow-md"
          >
            <Trophy className="w-4 h-4 text-amber-300" />
            {t("Xem Bảng vàng & Thành tích đầy đủ", "View Full Leaderboard & Achievements")}
            <ArrowRight className="w-3.5 h-3.5" />
          </button>
        </div>
      </div>
    </div>
  );
};
