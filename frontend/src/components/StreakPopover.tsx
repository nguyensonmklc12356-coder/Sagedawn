import React, { useState } from "react";
import { ArrowRight, Check, Flame, Shield, Sparkles, Trophy, X } from "lucide-react";
import { useLanguage } from "../context/LanguageContext";
import { ModalFrame } from "./ModalFrame";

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
  titleEn: string;
  badgeClass: string;
  glowBg: string;
  nextMilestone: number;
} {
  if (days >= 14) {
    return {
      title: "Huyền thoại STEM",
      titleEn: "STEM Legend",
      badgeClass: "bg-cyan-100 text-cyan-800 border-cyan-300",
      glowBg: "from-[#0F172A] via-[#1E3A8A] to-[#06B6D4]",
      nextMilestone: 30,
    };
  }
  if (days >= 7) {
    return {
      title: "Ngôi sao bền bỉ",
      titleEn: "Steady Star",
      badgeClass: "bg-violet-100 text-violet-800 border-violet-300",
      glowBg: "from-[#312E81] via-[#4F46E5] to-[#7C3AED]",
      nextMilestone: 14,
    };
  }
  if (days >= 3) {
    return {
      title: "Ngọn đuốc rực sáng",
      titleEn: "Bright Torch",
      badgeClass: "bg-amber-100 text-amber-800 border-amber-300",
      glowBg: "from-[#B45309] via-[#EA580C] to-[#F59E0B]",
      nextMilestone: 7,
    };
  }
  if (days >= 1) {
    return {
      title: "Tia lửa bình minh",
      titleEn: "Dawn Spark",
      badgeClass: "bg-orange-100 text-orange-800 border-orange-200",
      glowBg: "from-[#1E293B] via-[#334155] to-[#EA580C]",
      nextMilestone: 3,
    };
  }
  return {
    title: "Bắt đầu chuỗi học",
    titleEn: "Start your streak",
    badgeClass: "bg-slate-100 text-slate-600 border-slate-200",
    glowBg: "from-[#1E293B] via-[#334155] to-[#475569]",
    nextMilestone: 3,
  };
}

const MILESTONES = [
  { days: 3, labelVi: "Tia lửa", labelEn: "Spark" },
  { days: 7, labelVi: "Ngôi sao", labelEn: "Star" },
  { days: 14, labelVi: "Huyền thoại", labelEn: "Legend" },
  { days: 30, labelVi: "Bậc thầy", labelEn: "Master" },
];

export const StreakPopover: React.FC<StreakPopoverProps> = ({
  isOpen,
  currentStreak,
  longestStreak,
  lastActivityDates,
  onClose,
  onOpenAchievements,
}) => {
  const { lang, t } = useLanguage();
  const [freezeActive, setFreezeActive] = useState<boolean>(() => {
    try {
      return localStorage.getItem("sagedawn_streak_freeze") === "1";
    } catch {
      return false;
    }
  });

  if (!isOpen) return null;

  const tier = getStreakTier(currentStreak);
  const progressPct = Math.min(100, Math.round((currentStreak / tier.nextMilestone) * 100));
  const remaining = Math.max(0, tier.nextMilestone - currentStreak);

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
    <ModalFrame
      isOpen={isOpen}
      onClose={onClose}
      ariaLabelledBy="dawn-streak-title"
      backdropClassName="fixed inset-0 z-50 bg-[#182449]/45 backdrop-blur-xs flex items-center justify-center p-4"
      panelClassName="dawn-streak-panel"
    >
      {/* Warm Sunrise Dawn Header */}
      <div className="dawn-streak-hero">
        <button
          type="button"
          onClick={onClose}
          aria-label={t("Đóng bảng Streak", "Close streak dialog")}
          className="absolute top-4 right-4 w-8 h-8 rounded-full bg-white/80 hover:bg-white text-[#455070] flex items-center justify-center border border-[#222f5c18] transition-colors"
        >
          <X size={16} />
        </button>

        <div className="flex items-center gap-4 pr-8">
          <div className="dawn-flame-orb" aria-hidden="true">
            <Flame
              size={30}
              className={
                currentStreak > 0
                  ? "text-[#e58410] fill-[#ffbf31]"
                  : "text-[#8e98b3] fill-[#e4e8f7]"
              }
            />
          </div>

          <div className="min-w-0">
            <span className="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full bg-white/90 border border-[#eab43c66] text-[11px] font-bold text-[#8a5108]">
              <Sparkles size={12} className="text-[#e59212]" />
              {lang === "vi" ? tier.title : tier.titleEn}
            </span>
            <h2
              id="dawn-streak-title"
              className="font-extrabold text-2xl sm:text-[28px] tracking-tight text-[#182449] mt-1 leading-tight"
            >
              {currentStreak} {t("ngày liên tiếp", "day streak")}
            </h2>
            <p className="text-xs text-[#5d4e2d] mt-0.5">
              {t("Kỷ lục dài nhất:", "Longest record:")}{" "}
              <strong className="font-mono-num text-[#182449]">
                {Math.max(longestStreak, currentStreak)} {t("ngày", "days")}
              </strong>
            </p>
          </div>
        </div>
      </div>

      {/* Body */}
      <div className="p-6 space-y-5">
        {/* Encouraging note */}
        <p className="text-xs sm:text-[13px] text-[#455070] leading-relaxed bg-[#fafbff] border border-[#222f5c14] rounded-2xl px-3.5 py-2.5">
          {currentStreak === 0
            ? t(
                "Hoàn thành 1 bài học hoặc 1 bài tập hôm nay để thắp tia lửa đầu tiên!",
                "Complete one lesson or practice set today to light your first flame!"
              )
            : t(
                `Tuyệt vời! Chỉ còn ${remaining} ngày nữa để chạm mốc ${tier.nextMilestone} ngày.`,
                `Great momentum! Just ${remaining} more days to reach the ${tier.nextMilestone}-day milestone.`
              )}
        </p>

        {/* 7-day Dawn Calendar */}
        <div className="space-y-2.5">
          <div className="flex items-center justify-between text-xs font-bold text-[#182449]">
            <span>{t("Nhịp học 7 ngày gần nhất", "Last 7 days")}</span>
            <span className="text-[11px] font-semibold text-[#414ee8]">
              {t("Mốc kế tiếp:", "Next goal:")} {tier.nextMilestone} {t("ngày", "days")}
            </span>
          </div>

          <div className="grid grid-cols-7 gap-2">
            {days7.map((d) => {
              const frozen = !d.lit && d.isToday && freezeActive;
              return (
                <div
                  key={d.key}
                  className="dawn-day-pill"
                  data-lit={d.lit ? "true" : undefined}
                  data-frozen={frozen ? "true" : undefined}
                  data-today={d.isToday ? "true" : undefined}
                >
                  <span>{d.weekday}</span>
                  {d.lit ? (
                    <Flame size={17} className="text-[#e58410] fill-[#ffbf31]" />
                  ) : frozen ? (
                    <Shield size={16} className="text-[#2371d6] fill-[#b9d8ff]" />
                  ) : (
                    <span className="w-2.5 h-2.5 rounded-full bg-[#dce1f2] my-1" />
                  )}
                </div>
              );
            })}
          </div>
        </div>

        {/* Milestone Roadmap */}
        <div className="space-y-2.5">
          <div className="flex items-center justify-between text-xs">
            <span className="font-bold text-[#455070]">
              {t(`Tiến độ mốc ${tier.nextMilestone} ngày`, `${tier.nextMilestone}-day milestone`)}
            </span>
            <span className="font-mono-num font-extrabold text-[#414ee8]">
              {currentStreak}/{tier.nextMilestone}
            </span>
          </div>

          <div className="h-2.5 w-full rounded-full bg-[#eceefa] overflow-hidden">
            <div
              className="h-full rounded-full transition-all duration-300"
              style={{
                width: `${Math.max(8, progressPct)}%`,
                background: "linear-gradient(90deg, #ffbf31 0%, #414ee8 100%)",
              }}
            />
          </div>

          <div className="grid grid-cols-2 sm:grid-cols-4 gap-2 pt-0.5">
            {MILESTONES.map((m) => {
              const reached = currentStreak >= m.days;
              return (
                <div
                  key={m.days}
                  className={`rounded-xl px-2.5 py-1.5 text-center border text-[11px] font-bold ${
                    reached
                      ? "bg-[#fff4d1] border-[#f0c050] text-[#7c4805]"
                      : "bg-[#fafbff] border-[#222f5c14] text-[#75809c]"
                  }`}
                >
                  <div className="inline-flex items-center gap-0.5 font-mono-num">
                    {reached && <Check size={11} />}
                    {m.days}d
                  </div>
                  <div className="font-semibold">
                    {lang === "vi" ? m.labelVi : m.labelEn}
                  </div>
                </div>
              );
            })}
          </div>
        </div>

        {/* Streak Freeze Shield */}
        <div className="rounded-2xl bg-[#eef6ff] border border-[#bfd9fb] p-3.5 flex items-center justify-between gap-3">
          <div className="flex items-center gap-3 min-w-0">
            <div className="w-10 h-10 rounded-xl bg-white text-[#2371d6] border border-[#bfd9fb] flex items-center justify-center shrink-0">
              <Shield size={19} />
            </div>
            <div className="min-w-0">
              <div className="text-xs font-extrabold text-[#163663]">
                {t("Khiên bảo vệ chuỗi học", "Streak Freeze Shield")}
              </div>
              <div className="text-[11px] text-[#355f99] mt-0.5">
                {freezeActive
                  ? t("Đang bật — Chuỗi của bạn được bảo vệ hôm nay", "Active — Protected for today")
                  : t("Giữ nguyên chuỗi nếu hôm nay bạn bận", "Keep your streak safe if you miss today")}
              </div>
            </div>
          </div>
          <button
            type="button"
            role="switch"
            aria-checked={freezeActive}
            aria-label={t("Bật hoặc tắt khiên bảo vệ chuỗi", "Toggle streak freeze shield")}
            onClick={handleToggleFreeze}
            className="dp-switch"
          />
        </div>

        {/* Footer CTA */}
        <button
          type="button"
          onClick={() => {
            onClose();
            onOpenAchievements();
          }}
          className="dp-btn-primary w-full whitespace-nowrap text-[13px] sm:text-sm"
        >
          <Trophy size={16} />
          {t("Xem thành tích & xếp hạng", "View achievements & ranks")}
          <ArrowRight size={15} />
        </button>
      </div>
    </ModalFrame>
  );
};
