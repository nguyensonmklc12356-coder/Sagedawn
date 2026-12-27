import React from "react";
import {
  ArrowRight,
  Flame,
  Play,
  Sparkles,
  Store,
  Trophy,
} from "lucide-react";
import { DashboardOut, SubjectId, SubjectSummary } from "../types";
import { useLanguage } from "../context/LanguageContext";
import { HeroAmbientCanvas } from "./HeroAmbientCanvas";
import { getStreakTier } from "./StreakPopover";
import {
  QuickFlask3DIcon,
  QuickFolder3DIcon,
  QuickPlay3DIcon,
  QuickTrophy3DIcon,
} from "./Home3DIcons";

interface MobileHomeViewProps {
  userName?: string | null;
  subjects: SubjectSummary[];
  dashboard?: DashboardOut | null;
  onOpenExam: () => void;
  onOpenSubject: (subId: SubjectId) => void;
  onOpenLesson: (lessonId: string, mode?: "lesson" | "lab" | "practice") => void;
  onOpenPractice: () => void;
  onOpenSandbox: () => void;
  onOpenCommunity?: () => void;
  onOpenAchievements: () => void;
  onQuickGeometry3D: () => void;
}

const FLAGSHIP_LESSON_ID = "phys-11-kntt-bai-01";

export const MobileHomeView: React.FC<MobileHomeViewProps> = ({
  userName,
  subjects,
  dashboard,
  onOpenExam,
  onOpenSubject,
  onOpenLesson,
  onOpenPractice,
  onOpenSandbox,
  onOpenCommunity,
  onOpenAchievements,
  onQuickGeometry3D,
}) => {
  const { t } = useLanguage();
  const totalDone =
    dashboard?.overview.total_completed_lessons ??
    subjects.reduce((s, item) => s + item.completed_lessons, 0);
  const totalLessons =
    dashboard?.overview.total_lessons && dashboard.overview.total_lessons > 0
      ? dashboard.overview.total_lessons
      : subjects.reduce((s, item) => s + item.total_lessons, 0) || 97;
  const progressPct =
    dashboard?.overview.overall_progress_percent ??
    (totalLessons > 0 ? Math.round((totalDone / totalLessons) * 100) : 0);
  const currentStreak = dashboard?.streak.current_streak ?? 0;

  const shortName = userName
    ? userName.trim().split(/\s+/).slice(-1)[0]
    : null;

  const featuredLabs = [
    {
      id: "spring-pendulum",
      badge: "Vật lí 11 · 2D/3D",
      title: "Dao động điều hòa & Pha",
      desc: "Con lắc lò xo, đồ thị x-v-a và đường tròn pha trực quan.",
      thumb: "/card-physics-lab.webp",
      thumbWidth: 896,
      thumbHeight: 601,
      onOpen: () => onOpenLesson(FLAGSHIP_LESSON_ID, "lab"),
    },
    {
      id: "young-interference",
      badge: "Quang học · 2D/3D",
      title: "Giao thoa khe Young",
      desc: "Điều chỉnh bước sóng λ, khe a, màn D và đo khoảng vân i.",
      thumb: "/card-physics-glow.webp",
      thumbWidth: 768,
      thumbHeight: 768,
      onOpen: () => onOpenLesson("phys-11-kntt-bai-12", "lab"),
    },
    {
      id: "geometry-3d",
      badge: "Toán 11 · WebGL 3D",
      title: "Hình học không gian 3D",
      desc: "Xoay khối chóp, thiết diện 360° trực tiếp bằng ngón tay.",
      thumb: "/card-math-3d.webp",
      thumbWidth: 896,
      thumbHeight: 601,
      onOpen: onQuickGeometry3D,
    },
    {
      id: "titration",
      badge: "Hóa học · Lab 2D",
      title: "Chuẩn độ Acid – Base",
      desc: "Nhỏ giọt buret, đổi màu chỉ thị và đồ thị pH trực tiếp.",
      thumb: "/card-chem-lab.webp",
      thumbWidth: 896,
      thumbHeight: 601,
      onOpen: onOpenSandbox,
    },
  ];

  return (
    <div
      data-testid="mobile-home-view"
      className="lg:hidden min-h-screen text-slate-900 pb-6 relative overflow-hidden mobile-home-aurora"
    >

      {/* 1. FULL-BLEED IMMERSIVE ROBOT HERO (rounded-b-[36px], bleeds into iOS safe-area-inset-top) */}
      <section className="relative z-10 overflow-hidden rounded-b-[36px] bg-[#0F1E5C] shadow-[0_20px_50px_-14px_rgba(30,41,120,0.45)]">
        <div className="relative h-[calc(305px+env(safe-area-inset-top))] pt-[env(safe-area-inset-top)] w-full overflow-hidden">
          <img
            src="/hero-daylight-home.webp"
            alt="Robot Sagedawn trong phòng thí nghiệm"
            width={1376}
            height={553}
            loading="eager"
            decoding="async"
            fetchPriority="high"
            className="w-full h-full object-cover object-[98%_22%] scale-[1.06] select-none pointer-events-none"
          />
          <HeroAmbientCanvas className="absolute inset-0 w-full h-full pointer-events-none opacity-85" />
          {/* Top soft legibility scrim for floating iOS header */}
          <div className="absolute inset-x-0 top-0 h-20 bg-gradient-to-b from-slate-950/45 via-slate-950/15 to-transparent pointer-events-none" />
          {/* Bottom rich cosmic glass scrim for crisp white typography */}
          <div className="absolute inset-x-0 bottom-0 h-44 bg-gradient-to-t from-[#0D1A52] via-[#132476]/75 to-transparent pointer-events-none" />

          {/* Greeting Overlay at bottom of Hero */}
          <div className="absolute inset-x-0 bottom-0 p-5 space-y-1.5 z-10">
            <div className="inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full bg-white/18 backdrop-blur-md border border-white/30 text-[10.5px] font-extrabold text-sky-100">
              <Sparkles className="w-3 h-3 text-amber-300" />
              Sagedawn · Học STEM 2D/3D
            </div>
            <h1 className="font-display font-extrabold text-[24px] leading-[1.18] text-white tracking-tight drop-shadow-xs">
              {shortName ? t(`Chào ${shortName},`, `Hi ${shortName},`) : t("Chào bạn,", "Hi there,")}{" "}
              <span className="bg-gradient-to-r from-sky-200 via-white to-amber-200 bg-clip-text text-transparent">
                {t("học gì hôm nay?", "what's today's goal?")}
              </span>
            </h1>
            <p className="text-[12.5px] text-sky-100/90 leading-snug">
              {t(
                "Khám phá phòng thí nghiệm tương tác & đề thi thử chuẩn GDPT 2018.",
                "Explore interactive 2D/3D labs & national mock exams."
              )}
            </p>
          </div>
        </div>
      </section>

      {/* MAIN SPATIAL CONTENT CONTAINER */}
      <div className="relative z-10 px-4 pt-5 space-y-6">
        {/* 2. ASYMMETRIC BENTO GRID (No flat uniform 2x2 white boxes) */}
        <section className="space-y-3">
          {/* Primary Spotlight Bento Card — Flagship Pilot Lesson */}
          <div
            data-testid="mobile-flagship-card"
            className="relative overflow-hidden rounded-[28px] bg-gradient-to-br from-[#1E1B4B] via-[#3730A3] to-[#2563EB] p-5 text-white shadow-[0_18px_36px_-10px_rgba(55,48,163,0.48)] border border-white/25"
          >
            <div
              className="pointer-events-none absolute -right-10 -top-10 w-44 h-44 rounded-full opacity-40"
              style={{ background: "radial-gradient(circle, #38BDF8 0%, transparent 70%)" }}
            />
            <div className="relative z-10 space-y-3.5">
              <div className="flex items-center justify-between gap-2">
                <span className="inline-flex items-center gap-1 px-2.5 py-1 rounded-full bg-white/15 backdrop-blur-md border border-white/25 text-[10.5px] font-extrabold text-sky-100">
                  <Sparkles className="w-3 h-3 text-amber-300" />
                  Đề xuất cho bạn · Vật lí 11
                </span>
                <span className="text-[10.5px] font-extrabold text-cyan-200">
                  2D + 3D Lab
                </span>
              </div>

              <div>
                <h2 className="font-display font-extrabold text-[19px] leading-snug">
                  Bài 1: Dao động điều hoà
                </h2>
                <p className="text-xs text-indigo-100/90 mt-0.5 leading-relaxed">
                  Tương tác con lắc lò xo, đường tròn pha &amp; đồ thị x–v–a thời gian thực.
                </p>
              </div>

              <div className="flex items-center gap-2.5 pt-0.5">
                <button
                  type="button"
                  onClick={() => onOpenLesson(FLAGSHIP_LESSON_ID, "lab")}
                  className="flex-1 py-2.5 px-4 rounded-2xl bg-white text-[#1E1B4B] font-extrabold text-xs inline-flex items-center justify-center gap-1.5 shadow-md active:scale-[0.97] transition-transform"
                >
                  <Play className="w-3.5 h-3.5 fill-[#1E1B4B]" />
                  {t("Mở Lab 2D/3D", "Open 2D/3D Lab")}
                </button>
                <button
                  type="button"
                  onClick={() => onOpenLesson(FLAGSHIP_LESSON_ID, "lesson")}
                  className="py-2.5 px-4 rounded-2xl bg-white/15 hover:bg-white/25 backdrop-blur-md border border-white/30 text-white font-bold text-xs inline-flex items-center justify-center gap-1 active:scale-[0.97] transition-transform"
                >
                  {t("Lý thuyết", "Theory")}
                  <ArrowRight className="w-3.5 h-3.5" />
                </button>
              </div>
            </div>
          </div>

          {/* 4-Step Learning Path Bento (01 Lý thuyết -> 02 Mô phỏng -> 03 Thử thách -> 04 Luyện đề) */}
          <div className="grid grid-cols-2 gap-3">
            <button
              type="button"
              onClick={() => onOpenSubject("physics")}
              className="rounded-[22px] bg-white/88 backdrop-blur-xl border border-white/90 shadow-[inset_0_1px_0_rgba(255,255,255,1),0_10px_24px_-10px_rgba(14,116,144,0.18)] p-3.5 text-left flex flex-col justify-between min-h-[112px] active:scale-[0.97] transition-transform"
            >
              <div className="flex items-start justify-between gap-2">
                <QuickFolder3DIcon className="w-11 h-11 -ml-1 -mt-1 shrink-0 drop-shadow-[0_6px_10px_rgba(14,165,233,0.28)]" />
                <span className="px-1.5 py-0.5 rounded-md bg-sky-100/90 border border-sky-200/80 text-[9.5px] font-extrabold text-sky-700 leading-none">
                  01
                </span>
              </div>
              <div className="space-y-0.5 pt-2">
                <div className="font-display font-extrabold text-[14px] text-[#0F2152] leading-tight truncate">
                  {t("Lý thuyết", "Theory")}
                </div>
                <div className="text-[11px] text-slate-600 font-medium truncate">
                  {t(`${totalLessons} bài SGK`, `${totalLessons} Lessons`)}
                </div>
              </div>
            </button>

            <button
              type="button"
              onClick={onOpenSandbox}
              className="rounded-[22px] bg-white/88 backdrop-blur-xl border border-white/90 shadow-[inset_0_1px_0_rgba(255,255,255,1),0_10px_24px_-10px_rgba(79,70,229,0.2)] p-3.5 text-left flex flex-col justify-between min-h-[112px] active:scale-[0.97] transition-transform"
            >
              <div className="flex items-start justify-between gap-2">
                <QuickFlask3DIcon className="w-11 h-11 -ml-1 -mt-1 shrink-0 drop-shadow-[0_6px_10px_rgba(99,102,241,0.3)]" />
                <span className="px-1.5 py-0.5 rounded-md bg-indigo-100/90 border border-indigo-200/80 text-[9.5px] font-extrabold text-indigo-700 leading-none">
                  02
                </span>
              </div>
              <div className="space-y-0.5 pt-2">
                <div className="font-display font-extrabold text-[14px] text-[#0F2152] leading-tight truncate">
                  {t("Mô phỏng 2D/3D", "2D/3D Labs")}
                </div>
                <div className="text-[11px] text-slate-600 font-medium truncate">
                  {t("11 Phòng Lab", "11 Simulations")}
                </div>
              </div>
            </button>

            <button
              type="button"
              onClick={onOpenPractice}
              className="rounded-[22px] bg-white/88 backdrop-blur-xl border border-white/90 shadow-[inset_0_1px_0_rgba(255,255,255,1),0_10px_24px_-10px_rgba(180,83,9,0.16)] p-3.5 text-left flex flex-col justify-between min-h-[112px] active:scale-[0.97] transition-transform"
            >
              <div className="flex items-start justify-between gap-2">
                <QuickTrophy3DIcon className="w-11 h-11 -ml-1 -mt-1 shrink-0 drop-shadow-[0_6px_10px_rgba(245,158,11,0.3)]" />
                <span className="px-1.5 py-0.5 rounded-md bg-amber-100/90 border border-amber-200/80 text-[9.5px] font-extrabold text-amber-800 leading-none">
                  03
                </span>
              </div>
              <div className="space-y-0.5 pt-2">
                <div className="font-display font-extrabold text-[14px] text-[#0F2152] leading-tight truncate">
                  {t("Thử thách", "Challenges")}
                </div>
                <div className="text-[11px] text-slate-600 font-medium truncate">
                  {t("Luyện & Quiz", "Practice & Quiz")}
                </div>
              </div>
            </button>

            <button
              type="button"
              onClick={onOpenExam}
              className="rounded-[22px] bg-white/88 backdrop-blur-xl border border-white/90 shadow-[inset_0_1px_0_rgba(255,255,255,1),0_10px_24px_-10px_rgba(5,150,105,0.18)] p-3.5 text-left flex flex-col justify-between min-h-[112px] active:scale-[0.97] transition-transform"
            >
              <div className="flex items-start justify-between gap-2">
                <QuickPlay3DIcon className="w-11 h-11 -ml-1 -mt-1 shrink-0 drop-shadow-[0_6px_10px_rgba(16,185,129,0.28)]" />
                <span className="px-1.5 py-0.5 rounded-md bg-emerald-100/90 border border-emerald-200/80 text-[9.5px] font-extrabold text-emerald-700 leading-none">
                  04
                </span>
              </div>
              <div className="space-y-0.5 pt-2">
                <div className="font-display font-extrabold text-[14px] text-[#0F2152] leading-tight truncate">
                  {t("Luyện đề", "Mock Exams")}
                </div>
                <div className="text-[11px] text-slate-600 font-medium truncate">
                  {t("Đề 3 phần chuẩn Bộ", "3-Part Format")}
                </div>
              </div>
            </button>
          </div>
        </section>

        {/* 3. CINEMATIC POSTER LAB CAROUSEL */}
        <section className="space-y-3">
          <div className="flex items-center justify-between px-0.5">
            <h2 className="font-display font-extrabold text-[17px] text-[#0F2152] drop-shadow-[0_1px_0_rgba(255,255,255,0.65)]">
              {t("Trải nghiệm Lab nổi bật", "Featured Labs")}
            </h2>
            <button
              type="button"
              onClick={onOpenSandbox}
              className="px-3 py-1 rounded-full bg-white/68 backdrop-blur-md border border-white/85 text-[#1E1B4B] text-xs font-extrabold inline-flex items-center gap-1 shadow-xs active:scale-95 transition-transform"
            >
              {t("Tất cả", "All")}
              <ArrowRight className="w-3.5 h-3.5" />
            </button>
          </div>

          <div className="flex gap-3.5 overflow-x-auto snap-x snap-mandatory pb-2 -mx-4 px-4">
            {featuredLabs.map((lab) => (
              <button
                key={lab.id}
                type="button"
                onClick={lab.onOpen}
                className="relative h-[225px] w-[76vw] max-w-[280px] shrink-0 snap-start rounded-[28px] overflow-hidden shadow-[0_16px_32px_-10px_rgba(15,23,42,0.32)] border border-white/60 text-left group active:scale-[0.98] transition-transform"
              >
                <img
                  src={lab.thumb}
                  alt={lab.title}
                  width={lab.thumbWidth}
                  height={lab.thumbHeight}
                  loading="lazy"
                  decoding="async"
                  className="absolute inset-0 w-full h-full object-cover group-hover:scale-105 transition-transform duration-300"
                />
                <div className="absolute inset-0 bg-gradient-to-t from-slate-950/90 via-slate-950/35 to-slate-950/10" />

                <span className="absolute top-3 left-3 px-2.5 py-1 rounded-full bg-white/18 backdrop-blur-md border border-white/30 text-[10.5px] font-extrabold text-cyan-200">
                  {lab.badge}
                </span>

                <div className="absolute inset-x-0 bottom-0 p-4 space-y-2">
                  <div>
                    <h3 className="font-display font-extrabold text-[16px] text-white leading-snug">
                      {lab.title}
                    </h3>
                    <p className="text-[11.5px] text-slate-200/90 line-clamp-2 mt-0.5 leading-relaxed">
                      {lab.desc}
                    </p>
                  </div>
                  <div className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-full bg-white/20 backdrop-blur-md border border-white/35 text-white text-[11px] font-extrabold">
                    <Play className="w-3 h-3 fill-white" />
                    Chạy ngay
                  </div>
                </div>
              </button>
            ))}
          </div>
        </section>

        {/* 4. SPATIAL GLASS PROGRESS & STREAK CARD */}
        <section className="rounded-[24px] bg-white/88 backdrop-blur-xl border border-white/90 shadow-[inset_0_1px_0_rgba(255,255,255,1),0_12px_28px_-10px_rgba(30,58,138,0.18)] p-4 space-y-3.5">
          <div className="flex items-center justify-between gap-2">
            <div className="flex items-center gap-3">
              <div className="w-10 h-10 rounded-2xl bg-gradient-to-br from-amber-400 to-orange-500 text-white flex items-center justify-center shadow-sm">
                <Flame className="w-5 h-5" />
              </div>
              <div>
                <div className="flex items-center gap-1.5 flex-wrap">
                  <div className="font-display font-extrabold text-sm text-[#0F2152]">
                    {t(`Chuỗi học: ${currentStreak} ngày`, `Streak: ${currentStreak} days`)}
                  </div>
                  <span
                    className={`px-2 py-0.5 rounded-full border text-[10px] font-extrabold ${
                      getStreakTier(currentStreak).badgeClass
                    }`}
                  >
                    {getStreakTier(currentStreak).title}
                  </span>
                </div>
                <div className="text-xs text-slate-700 font-medium">
                  {t(`Hoàn thành ${totalDone}/${totalLessons} bài (${progressPct}%)`, `Completed ${totalDone}/${totalLessons} (${progressPct}%)`)}
                </div>
              </div>
            </div>

            <button
              type="button"
              onClick={onOpenAchievements}
              className="px-3 py-1.5 rounded-full bg-indigo-50 border border-indigo-100 text-indigo-700 text-xs font-extrabold inline-flex items-center gap-1 shrink-0"
            >
              <Trophy className="w-3.5 h-3.5" />
              {t("Bảng vàng", "Leaderboard")}
            </button>
          </div>

          <div className="h-2.5 w-full rounded-full bg-indigo-100/70 overflow-hidden">
            <div
              className="h-full rounded-full bg-gradient-to-r from-[#5B4CE6] via-[#3B82F6] to-[#38BDF8] transition-all duration-300"
              style={{ width: `${Math.min(100, Math.max(4, progressPct))}%` }}
            />
          </div>

          {onOpenCommunity && (
            <button
              type="button"
              onClick={onOpenCommunity}
              className="w-full py-2.5 px-3.5 rounded-2xl bg-indigo-50/70 hover:bg-indigo-100/70 border border-indigo-100/80 text-xs font-extrabold text-indigo-800 flex items-center justify-between"
            >
              <span className="inline-flex items-center gap-2">
                <Store className="w-4 h-4 text-indigo-600" />
                {t("Chợ học liệu & Đề cộng đồng", "Community Marketplace")}
              </span>
              <ArrowRight className="w-4 h-4 text-indigo-500" />
            </button>
          )}
        </section>
      </div>
    </div>
  );
};
