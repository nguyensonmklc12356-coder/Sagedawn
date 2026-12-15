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
import { HeroAmbientCanvas } from "./HeroAmbientCanvas";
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
  const totalDone =
    dashboard?.overview.total_completed_lessons ??
    subjects.reduce((s, item) => s + item.completed_lessons, 0);
  const totalLessons =
    dashboard?.overview.total_lessons ??
    (subjects.reduce((s, item) => s + item.total_lessons, 0) || 80);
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
      thumb: "/card-physics-lab.png",
      onOpen: () => onOpenLesson(FLAGSHIP_LESSON_ID, "lab"),
    },
    {
      id: "young-interference",
      badge: "Quang học · 2D/3D",
      title: "Giao thoa khe Young",
      desc: "Điều chỉnh bước sóng λ, khe a, màn D và đo khoảng vân i.",
      thumb: "/card-physics-glow.png",
      onOpen: () => onOpenLesson("phys-11-kntt-bai-12", "lab"),
    },
    {
      id: "geometry-3d",
      badge: "Toán 11 · WebGL 3D",
      title: "Hình học không gian 3D",
      desc: "Xoay khối chóp, thiết diện 360° trực tiếp bằng ngón tay.",
      thumb: "/card-math-3d.png",
      onOpen: onQuickGeometry3D,
    },
    {
      id: "titration",
      badge: "Hóa học · Lab 2D",
      title: "Chuẩn độ Acid – Base",
      desc: "Nhỏ giọt buret, đổi màu chỉ thị và đồ thị pH trực tiếp.",
      thumb: "/card-chem-lab.png",
      onOpen: onOpenSandbox,
    },
  ];

  return (
    <div
      data-testid="mobile-home-view"
      className="lg:hidden min-h-screen text-slate-900 pb-6 relative overflow-hidden mobile-home-aurora"
    >
      {/* Ambient Aurora Light Plumes & STEM Orbital Rings Backdrop */}
      <div
        aria-hidden="true"
        className="pointer-events-none select-none absolute inset-0 overflow-hidden z-0"
      >
        <div className="absolute top-[295px] -left-16 w-56 h-56 rounded-full bg-sky-300/35 blur-3xl" />
        <div className="absolute top-[470px] -right-16 w-60 h-60 rounded-full bg-indigo-400/22 blur-3xl" />
        <div className="absolute bottom-24 -left-12 w-56 h-56 rounded-full bg-blue-400/22 blur-3xl" />
        <svg
          viewBox="0 0 375 680"
          fill="none"
          xmlns="http://www.w3.org/2000/svg"
          className="absolute inset-x-0 top-[275px] h-[680px] w-full opacity-35"
          preserveAspectRatio="none"
        >
          <ellipse
            cx="320"
            cy="145"
            rx="170"
            ry="88"
            transform="rotate(-18 320 145)"
            stroke="rgba(255,255,255,0.7)"
            strokeWidth="1.1"
            strokeDasharray="6 6"
          />
          <ellipse
            cx="65"
            cy="340"
            rx="165"
            ry="96"
            transform="rotate(22 65 340)"
            stroke="rgba(99,102,241,0.35)"
            strokeWidth="1.1"
          />
          <ellipse
            cx="310"
            cy="550"
            rx="185"
            ry="92"
            transform="rotate(-14 310 550)"
            stroke="rgba(255,255,255,0.65)"
            strokeWidth="1.1"
            strokeDasharray="4 7"
          />
          <circle cx="328" cy="64" r="2.5" fill="rgba(255,255,255,0.85)" />
          <circle cx="28" cy="396" r="2.2" fill="rgba(99,102,241,0.45)" />
          <circle cx="344" cy="462" r="2.5" fill="rgba(56,189,248,0.6)" />
        </svg>
      </div>

      {/* 1. FULL-BLEED IMMERSIVE ROBOT HERO (rounded-b-[36px]) */}
      <section className="relative z-10 overflow-hidden rounded-b-[36px] bg-[#0F1E5C] shadow-[0_20px_50px_-14px_rgba(30,41,120,0.45)]">
        <div className="relative h-[305px] w-full overflow-hidden">
          <img
            src="/hero-daylight-home.png"
            alt="Robot Sagedawn trong phòng thí nghiệm"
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
              {shortName ? `Chào ${shortName},` : "Chào bạn,"}{" "}
              <span className="bg-gradient-to-r from-sky-200 via-white to-amber-200 bg-clip-text text-transparent">
                học gì hôm nay?
              </span>
            </h1>
            <p className="text-[12.5px] text-sky-100/90 leading-snug">
              Khám phá phòng thí nghiệm tương tác &amp; đề thi thử chuẩn GDPT 2018.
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
                  Mở Lab 2D/3D
                </button>
                <button
                  type="button"
                  onClick={() => onOpenLesson(FLAGSHIP_LESSON_ID, "lesson")}
                  className="py-2.5 px-4 rounded-2xl bg-white/15 hover:bg-white/25 backdrop-blur-md border border-white/30 text-white font-bold text-xs inline-flex items-center justify-center gap-1 active:scale-[0.97] transition-transform"
                >
                  Lý thuyết
                  <ArrowRight className="w-3.5 h-3.5" />
                </button>
              </div>
            </div>
          </div>

          {/* Asymmetric 2-Column Clean Frosted Glass Bento with 3D Pop-out Icons */}
          <div className="grid grid-cols-12 gap-3">
            {/* Left Tall Card: Thi thử THPTQG */}
            <button
              type="button"
              onClick={onOpenExam}
              className="col-span-6 rounded-[24px] bg-white/88 backdrop-blur-xl border border-white/90 shadow-[inset_0_1px_0_rgba(255,255,255,1),0_10px_26px_-10px_rgba(30,58,138,0.2)] p-4 text-left flex flex-col justify-between min-h-[164px] active:scale-[0.97] transition-transform relative overflow-hidden"
            >
              <div
                className="pointer-events-none absolute -right-6 -bottom-6 w-28 h-28 rounded-full opacity-25"
                style={{ background: "radial-gradient(circle, #6366F1 0%, transparent 70%)" }}
              />
              <QuickPlay3DIcon className="w-[52px] h-[52px] -ml-1 -mt-0.5 drop-shadow-[0_8px_12px_rgba(59,130,246,0.3)]" />
              <div className="relative z-10 space-y-0.5 pt-2">
                <div className="font-display font-extrabold text-[15px] text-slate-900 leading-tight">
                  Thi thử THPTQG
                </div>
                <div className="text-[11.5px] text-slate-500 font-medium">
                  Đề 3 phần chuẩn Bộ
                </div>
              </div>
            </button>

            {/* Right Column: 2 Compact Stacked Frosted Glass Cards */}
            <div className="col-span-6 flex flex-col gap-3">
              <button
                type="button"
                onClick={() => onOpenSubject("physics")}
                className="flex-1 rounded-[22px] bg-white/88 backdrop-blur-xl border border-white/90 shadow-[inset_0_1px_0_rgba(255,255,255,1),0_10px_24px_-10px_rgba(14,116,144,0.16)] px-3.5 py-3 text-left flex items-center gap-2.5 active:scale-[0.97] transition-transform relative overflow-hidden"
              >
                <div
                  className="pointer-events-none absolute -left-4 -top-4 w-20 h-20 rounded-full opacity-20"
                  style={{ background: "radial-gradient(circle, #38BDF8 0%, transparent 70%)" }}
                />
                <QuickFolder3DIcon className="relative z-10 w-11 h-11 -ml-1 shrink-0 drop-shadow-[0_6px_10px_rgba(14,165,233,0.28)]" />
                <div className="relative z-10 min-w-0">
                  <div className="font-display font-extrabold text-[13.5px] text-slate-900 leading-tight truncate">
                    Lý thuyết
                  </div>
                  <div className="text-[11px] text-slate-500 font-medium truncate">80 bài SGK</div>
                </div>
              </button>

              <button
                type="button"
                onClick={onOpenPractice}
                className="flex-1 rounded-[22px] bg-white/88 backdrop-blur-xl border border-white/90 shadow-[inset_0_1px_0_rgba(255,255,255,1),0_10px_24px_-10px_rgba(180,83,9,0.14)] px-3.5 py-3 text-left flex items-center gap-2.5 active:scale-[0.97] transition-transform relative overflow-hidden"
              >
                <div
                  className="pointer-events-none absolute -left-4 -bottom-4 w-20 h-20 rounded-full opacity-22"
                  style={{ background: "radial-gradient(circle, #F59E0B 0%, transparent 70%)" }}
                />
                <QuickTrophy3DIcon className="relative z-10 w-11 h-11 -ml-1 shrink-0 drop-shadow-[0_6px_10px_rgba(245,158,11,0.3)]" />
                <div className="relative z-10 min-w-0">
                  <div className="font-display font-extrabold text-[13.5px] text-slate-900 leading-tight truncate">
                    Bài tập
                  </div>
                  <div className="text-[11px] text-slate-500 font-medium truncate">Luyện &amp; Quiz</div>
                </div>
              </button>
            </div>
          </div>

          {/* Full-width Spatial Lab Gallery Banner Pill */}
          <button
            type="button"
            onClick={onOpenSandbox}
            className="w-full rounded-[22px] bg-white/88 backdrop-blur-xl border border-white/90 shadow-[inset_0_1px_0_rgba(255,255,255,1),0_10px_26px_-10px_rgba(30,58,138,0.18)] px-4 py-3 flex items-center justify-between gap-3 active:scale-[0.98] transition-transform"
          >
            <div className="flex items-center gap-3 min-w-0">
              <QuickFlask3DIcon className="w-12 h-12 -my-1 -ml-1 shrink-0 drop-shadow-[0_8px_12px_rgba(99,102,241,0.38)]" />
              <div className="text-left min-w-0">
                <div className="font-display font-extrabold text-[14.5px] text-[#0F2152] truncate">
                  Phòng Thí Nghiệm Ảo 2D/3D
                </div>
                <div className="text-[11.5px] text-indigo-900/75 font-semibold truncate">
                  11 mô hình Toán · Vật lí · Hóa học
                </div>
              </div>
            </div>
            <span className="w-8 h-8 rounded-full bg-gradient-to-br from-[#5B4CE6] to-[#0284C7] text-white flex items-center justify-center shrink-0 shadow-md">
              <ArrowRight className="w-4 h-4" />
            </span>
          </button>
        </section>

        {/* 3. CINEMATIC POSTER LAB CAROUSEL */}
        <section className="space-y-3">
          <div className="flex items-center justify-between px-0.5">
            <h2 className="font-display font-extrabold text-[17px] text-[#0F172A] drop-shadow-[0_1px_0_rgba(255,255,255,0.65)]">
              Trải nghiệm Lab nổi bật
            </h2>
            <button
              type="button"
              onClick={onOpenSandbox}
              className="px-3 py-1 rounded-full bg-white/68 backdrop-blur-md border border-white/85 text-[#1E1B4B] text-xs font-extrabold inline-flex items-center gap-1 shadow-xs active:scale-95 transition-transform"
            >
              Tất cả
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
                  loading="lazy"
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
                <div className="font-display font-extrabold text-sm text-slate-900">
                  Chuỗi học: {currentStreak} ngày
                </div>
                <div className="text-xs text-slate-700 font-medium">
                  Hoàn thành {totalDone}/{totalLessons} bài ({progressPct}%)
                </div>
              </div>
            </div>

            <button
              type="button"
              onClick={onOpenAchievements}
              className="px-3 py-1.5 rounded-full bg-indigo-50 border border-indigo-100 text-indigo-700 text-xs font-extrabold inline-flex items-center gap-1 shrink-0"
            >
              <Trophy className="w-3.5 h-3.5" />
              Bảng vàng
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
                Chợ học liệu &amp; Đề cộng đồng
              </span>
              <ArrowRight className="w-4 h-4 text-indigo-500" />
            </button>
          )}
        </section>
      </div>
    </div>
  );
};
