import React, { useState } from "react";
import {
  ArrowRight,
  Atom,
  BookOpen,
  Box,
  Calendar,
  CheckCircle2,
  Flame,
  FlaskConical,
  Play,
  Sparkles,
  TrendingUp,
  Trophy,
  Users,
} from "lucide-react";
import { DashboardOut, GradeFilter, SubjectId, SubjectSummary } from "../types";
import {
  Cube3DGlowIcon,
  QuickFlask3DIcon,
  QuickFolder3DIcon,
  QuickPlay3DIcon,
  QuickTrophy3DIcon,
} from "./Home3DIcons";

interface WelcomeViewProps {
  grade: GradeFilter;
  subjects: SubjectSummary[];
  dashboard?: DashboardOut | null;
  onStartExplore: () => void;
  onOpenExam: () => void;
  onOpenSubject: (subId: SubjectId) => void;
  onOpenLesson: (lessonId: string, mode?: "lesson" | "lab" | "practice") => void;
  onOpenPractice: () => void;
  onOpenSandbox: () => void;
  onOpenCommunity?: () => void;
  onOpenAchievements: () => void;
  onQuickGeometry3D: () => void;
}

interface FeaturedLabSlide {
  id: string;
  lessonId: string;
  title: string;
  desc: string;
  thumb: string;
}

const FEATURED_LABS: FeaturedLabSlide[] = [
  {
    id: "pendulum",
    lessonId: "phys-11-kntt-bai-01",
    title: "Thí nghiệm con lắc đơn",
    desc: "Khám phá quy luật dao động qua mô phỏng trực quan.",
    thumb: "/thumb-pendulum-glass.png",
  },
  {
    id: "young",
    lessonId: "phys-11-kntt-bai-12",
    title: "Giao thoa khe Young",
    desc: "Quan sát hiệu đường đi sóng ánh sáng và hệ vân giao thoa.",
    thumb: "/card-physics-glow.png",
  },
  {
    id: "emwave",
    lessonId: "phys-11-kntt-bai-11",
    title: "Sóng điện từ 3D E⊥B⊥v",
    desc: "Xoay 360° kiểm chứng dao động đồng pha & thang sóng ĐT.",
    thumb: "/card-math-glow.png",
  },
  {
    id: "soundspeed",
    lessonId: "phys-11-kntt-bai-15",
    title: "Đo tốc độ truyền âm",
    desc: "Kéo pít-tông tìm cộng hưởng l₁, l₂ kèm âm thanh thật.",
    thumb: "/card-chem-glow.png",
  },
];

export const WelcomeView: React.FC<WelcomeViewProps> = ({
  grade,
  subjects,
  dashboard,
  onStartExplore,
  onOpenExam,
  onOpenSubject,
  onOpenLesson,
  onOpenPractice,
  onOpenSandbox,
  onOpenCommunity,
  onOpenAchievements,
  onQuickGeometry3D,
}) => {
  const [labSlideIdx, setLabSlideIdx] = useState(0);
  const currentLab = FEATURED_LABS[labSlideIdx];

  const totalDone =
    dashboard?.overview.total_completed_lessons ??
    subjects.reduce((s, item) => s + item.completed_lessons, 0);
  const totalLessons =
    dashboard?.overview.total_lessons && dashboard.overview.total_lessons > 0
      ? dashboard.overview.total_lessons
      : subjects.reduce((s, item) => s + item.total_lessons, 0);
  const overallPct =
    dashboard?.overview.overall_progress_percent !== undefined
      ? Math.round(dashboard.overview.overall_progress_percent)
      : totalLessons > 0
      ? Math.round((totalDone / totalLessons) * 100)
      : 0;
  const currentStreak = dashboard?.streak.current_streak ?? 0;
  const averageExamScore = dashboard?.overview.average_exam_score ?? 0;
  const totalQuizAttempts = dashboard?.overview.total_quiz_attempts ?? 0;

  const ringRadius = 32;
  const ringCircumference = 2 * Math.PI * ringRadius;
  const ringOffset = ringCircumference * (1 - Math.max(0.05, overallPct / 100));

  return (
    <div className="flex flex-col min-h-screen bg-[radial-gradient(ellipse_at_18%_0%,_#C9DFFF_0%,_#D7E1FD_48%,_#D8D6FF_100%)]">
      {/* SUNLIT DAYLIGHT GLASS HERO MATCHING SOURCE 1:1 */}
      <section className="relative overflow-hidden bg-[#EEF5FF] min-h-[385px] lg:min-h-[435px] xl:min-h-[452px] flex items-center pt-[68px] pb-12 px-5 sm:px-9">
        <img
          src="/hero-daylight-home.png"
          alt="Sagedawn Robot trong phòng thí nghiệm ngập nắng"
          className="absolute inset-0 w-full h-full object-cover object-center lg:object-right select-none pointer-events-none"
        />
        {/* Light left mist scrim only — keeps text legible without hiding glass desk, plant or book */}
        <div
          className="absolute inset-0 pointer-events-none"
          style={{
            background:
              "linear-gradient(90deg, rgba(250,252,255,0.72) 0%, rgba(250,252,255,0.42) 34%, transparent 50%)",
          }}
        />

        <div className="relative z-10 max-w-[1280px] w-full mx-auto grid lg:grid-cols-12 items-center">
          <div className="lg:col-span-5 space-y-2 pb-1">
            {/* Wordmark Sagedawn with crisp SVG Orbital Ring + subtle 3D raised depth */}
            <div className="relative inline-block pr-8">
              <h1 className="font-display italic text-[3.2rem] sm:text-[3.75rem] font-extrabold tracking-tight leading-none text-[#0F2152] hero-wordmark-3d">
                Sage
                <span className="bg-gradient-to-r from-[#6D28D9] via-[#5B6CF9] to-[#38BDF8] bg-clip-text text-transparent pr-1.5">
                  dawn
                </span>
              </h1>
              <svg
                viewBox="0 0 340 105"
                className="pointer-events-none absolute -top-2 -left-2 w-[108%] h-[126%]"
                aria-hidden="true"
              >
                <defs>
                  <linearGradient id="sdHeroOrbit" x1="0%" y1="100%" x2="100%" y2="0%">
                    <stop offset="0%" stopColor="#F59E0B" stopOpacity="0.9" />
                    <stop offset="50%" stopColor="#6366F1" stopOpacity="0.9" />
                    <stop offset="100%" stopColor="#38BDF8" stopOpacity="1" />
                  </linearGradient>
                </defs>
                <ellipse
                  cx="175"
                  cy="54"
                  rx="148"
                  ry="31"
                  fill="none"
                  stroke="url(#sdHeroOrbit)"
                  strokeWidth="1.9"
                  transform="rotate(-9 175 54)"
                />
                <path
                  d="M306 14l2.5 6.5 6.5 2.5-6.5 2.5-2.5 6.5-2.5-6.5-6.5-2.5 6.5-2.5z"
                  fill="#0EA5E9"
                />
              </svg>
            </div>

            <h2 className="font-display text-[1.65rem] sm:text-[2rem] font-extrabold text-[#0F2152] leading-[1.18] tracking-tight">
              Chạm{" "}
              <span className="italic bg-gradient-to-r from-[#6366F1] via-[#3B82F6] to-[#0EA5E9] bg-clip-text text-transparent pr-1">
                vào tri thức,
              </span>
              <br />
              Khám phá{" "}
              <span className="italic bg-gradient-to-r from-[#4F46E5] to-[#0284C7] bg-clip-text text-transparent pr-1">
                thế giới
              </span>
            </h2>

            <p className="text-[13px] sm:text-[13.5px] text-slate-800 leading-snug max-w-[390px] font-medium">
              Nền tảng học tập hiện đại dành cho học sinh THPT với mô phỏng thí nghiệm trực quan và
              kho tri thức toàn diện.
            </p>

            <div className="pt-2">
              <button
                type="button"
                onClick={onStartExplore}
                className="inline-flex items-center gap-2.5 px-5 py-2.5 rounded-full bg-gradient-to-r from-[#7C3AED] via-[#635BFF] to-[#38BDF8] text-white font-bold text-sm btn-3d-primary"
              >
                <span className="w-5 h-5 rounded-full bg-white/25 shadow-[inset_0_1px_0_rgba(255,255,255,0.55)] flex items-center justify-center">
                  <Play className="w-2.5 h-2.5 fill-current ml-0.5" />
                </span>
                Bắt đầu khám phá
                <ArrowRight className="w-4 h-4" />
              </button>
            </div>
          </div>

          <div className="hidden lg:block lg:col-span-7" aria-hidden="true" />
        </div>
      </section>

      {/* FLOATING 4 QUICK-ACTION FROSTED CARDS WITH POP-OUT 3D ICONS */}
      <div className="relative z-20 -mt-6 px-4 sm:px-7 max-w-[1320px] w-full mx-auto">
        <div className="grid sm:grid-cols-2 xl:grid-cols-4 gap-3.5">
          {[
            {
              title: "Mô phỏng thí nghiệm",
              sub: "Vật lí · Hóa học · Toán học",
              icon: <QuickFlask3DIcon className="w-14 h-14 -my-3 -ml-1.5 shrink-0 drop-shadow-[0_10px_14px_rgba(99,102,241,0.34)] transition-transform duration-150 group-hover:-translate-y-1 group-hover:scale-105" />,
              onClick: onOpenSandbox,
            },
            {
              title: "Luyện đề / Thi thử",
              sub: "Theo chương trình THPT",
              icon: <QuickPlay3DIcon className="w-14 h-14 -my-3 -ml-1.5 shrink-0 drop-shadow-[0_10px_14px_rgba(59,130,246,0.34)] transition-transform duration-150 group-hover:-translate-y-1 group-hover:scale-105" />,
              onClick: onOpenExam,
            },
            {
              title: "Lý thuyết trọng tâm",
              sub: "80 bài giảng Toán – Lý – Hóa",
              icon: <QuickFolder3DIcon className="w-14 h-14 -my-3 -ml-1.5 shrink-0 drop-shadow-[0_10px_14px_rgba(59,130,246,0.34)] transition-transform duration-150 group-hover:-translate-y-1 group-hover:scale-105" />,
              onClick: () => onOpenSubject("physics"),
            },
            {
              title: "Thử thách kiến thức",
              sub: "Luyện tập & Nhận thưởng",
              icon: <QuickTrophy3DIcon className="w-14 h-14 -my-3 -ml-1.5 shrink-0 drop-shadow-[0_10px_14px_rgba(245,158,11,0.38)] transition-transform duration-150 group-hover:-translate-y-1 group-hover:scale-105" />,
              onClick: onOpenPractice,
            },
          ].map((card) => (
            <button
              key={card.title}
              type="button"
              onClick={card.onClick}
              className="group text-left quick-card-3d rounded-2xl px-4 py-3 flex items-center justify-between gap-2.5 overflow-visible"
            >
              <div className="flex items-center gap-3 min-w-0">
                {card.icon}
                <div className="min-w-0">
                  <div className="font-display font-bold text-[13.5px] text-slate-900 truncate">
                    {card.title}
                  </div>
                  <div className="text-[11.5px] text-slate-600 truncate">{card.sub}</div>
                </div>
              </div>
              <ArrowRight className="w-4 h-4 text-slate-400 group-hover:text-indigo-600 group-hover:translate-x-0.5 transition-all shrink-0" />
            </button>
          ))}
        </div>
      </div>

      {/* MAIN 3-COLUMN BENTO GRID MATCHING REFERENCE DENSITY */}
      <div className="px-4 sm:px-7 pt-3.5 pb-6 max-w-[1320px] w-full mx-auto space-y-3.5 flex-1">
        <div className="grid lg:grid-cols-12 gap-3.5 items-stretch">
          {/* COL 1: PHÒNG THÍ NGHIỆM ẢO */}
          <div className="lg:col-span-5 glass-card-3d rounded-2xl p-4 flex flex-col justify-between">
            <div className="flex items-center justify-between gap-2 mb-2.5">
              <div className="flex items-center gap-2">
                <span className="w-7 h-7 rounded-lg bg-gradient-to-b from-indigo-50 to-indigo-100 text-indigo-600 flex items-center justify-center shadow-[inset_0_1px_0_#fff,0_2.5px_0_#C7D2FE,0_4px_8px_rgba(79,70,229,0.18)]">
                  <FlaskConical className="w-4 h-4" />
                </span>
                <h3 className="font-display font-extrabold text-[15px] text-slate-900">
                  Phòng thí nghiệm ảo
                </h3>
              </div>
              <button
                type="button"
                onClick={onOpenSandbox}
                className="inline-flex items-center gap-1 text-xs font-bold text-indigo-600 hover:text-indigo-800"
              >
                Xem tất cả
                <ArrowRight className="w-3.5 h-3.5" />
              </button>
            </div>

            <div className="grid sm:grid-cols-12 gap-3.5 items-center flex-1">
              <div className="sm:col-span-7 space-y-1.5">
                <button
                  type="button"
                  onClick={() => onOpenLesson(currentLab.lessonId, "lab")}
                  className="group relative block w-full aspect-[16/9.5] rounded-xl overflow-hidden bg-slate-900 border border-white/90 shadow-[0_4px_0_#C2D2FA,0_12px_24px_-6px_rgba(52,85,204,0.28)] hover:-translate-y-0.5 active:translate-y-0.5 transition-transform duration-150"
                >
                  <img
                    src={currentLab.thumb}
                    alt={currentLab.title}
                    className="w-full h-full object-cover brightness-105 saturate-115 group-hover:scale-105 transition-transform duration-300"
                  />
                  <div className="absolute inset-0 bg-slate-900/15 group-hover:bg-slate-900/5 transition-colors flex items-center justify-center">
                    <span className="w-10 h-10 rounded-full bg-white text-indigo-600 shadow-[inset_0_2px_0_#fff,0_3.5px_0_#C7D4FA,0_10px_20px_rgba(15,23,42,0.35)] flex items-center justify-center group-hover:scale-110 transition-transform">
                      <Play className="w-4 h-4 fill-current ml-0.5" />
                    </span>
                  </div>
                </button>

                <div className="flex items-center justify-center gap-1.5 pt-0.5">
                  {FEATURED_LABS.map((lab, idx) => (
                    <button
                      key={lab.id}
                      type="button"
                      aria-label={lab.title}
                      onClick={() => setLabSlideIdx(idx)}
                      className={`h-1.5 rounded-full transition-all ${idx === labSlideIdx
                          ? "w-4 bg-indigo-600"
                          : "w-1.5 bg-slate-300 hover:bg-indigo-300"
                        }`}
                    />
                  ))}
                </div>
              </div>

              <div className="sm:col-span-5 flex flex-col justify-between space-y-2">
                <div>
                  <h4 className="font-display font-bold text-sm text-slate-900 leading-snug">
                    {currentLab.title}
                  </h4>
                  <p className="text-xs text-slate-600 mt-1 leading-relaxed">
                    {currentLab.desc}
                  </p>
                </div>

                <button
                  type="button"
                  onClick={() => onOpenLesson(currentLab.lessonId, "lab")}
                  className="inline-flex items-center justify-center gap-1.5 px-3.5 py-2 rounded-full bg-gradient-to-r from-[#9B5CFF] via-[#7B61FF] to-[#568BFF] text-white text-xs font-bold btn-3d-primary"
                >
                  Trải nghiệm ngay
                  <ArrowRight className="w-3.5 h-3.5" />
                </button>
              </div>
            </div>
          </div>

          {/* COL 2: LUYỆN ĐỀ / THI THỬ NỔI BẬT (Elevated 3D glowing sapphire cards) */}
          <div className="lg:col-span-4 glass-card-3d rounded-2xl p-4 flex flex-col justify-between">
            <div className="flex items-center justify-between gap-2 mb-2.5">
              <div className="flex items-center gap-2 min-w-0">
                <span className="w-7 h-7 shrink-0 rounded-lg bg-gradient-to-b from-blue-50 to-blue-100 text-blue-600 flex items-center justify-center shadow-[inset_0_1px_0_#fff,0_2.5px_0_#BFDBFE,0_4px_8px_rgba(37,99,235,0.18)]">
                  <BookOpen className="w-4 h-4" />
                </span>
                <h3 className="font-display font-extrabold text-[15px] text-slate-900 truncate">
                  Luyện đề / Thi thử nổi bật
                </h3>
              </div>
              <button
                type="button"
                onClick={onOpenExam}
                className="inline-flex items-center gap-1 shrink-0 text-xs font-bold text-indigo-600 hover:text-indigo-800"
              >
                Xem tất cả
                <ArrowRight className="w-3.5 h-3.5" />
              </button>
            </div>

            <div className="grid grid-cols-3 gap-2.5 flex-1">
              {[
                {
                  id: "physics" as SubjectId,
                  label: `Vật Lí ${grade === "all" ? "11" : grade}`,
                  img: "/card-physics-glow.png",
                  onClick: () => onOpenSubject("physics"),
                },
                {
                  id: "math" as SubjectId,
                  label: "Toán Hình 3D",
                  img: "/card-math-glow.png",
                  onClick: onQuickGeometry3D,
                },
                {
                  id: "chemistry" as SubjectId,
                  label: `Hóa Học ${grade === "all" ? "11" : grade}`,
                  img: "/card-chem-glow.png",
                  onClick: () => onOpenSubject("chemistry"),
                },
              ].map((c) => (
                <button
                  key={c.id}
                  type="button"
                  onClick={c.onClick}
                  className="group rounded-2xl course-card-3d p-1.5 flex flex-col items-center text-center"
                >
                  <div className="w-full flex-1 min-h-[118px] rounded-xl overflow-hidden bg-[#0E1638] shadow-[inset_0_2px_6px_rgba(0,0,0,0.45),0_1px_0_rgba(255,255,255,0.85)]">
                    <img
                      src={c.img}
                      alt={c.label}
                      className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-300"
                    />
                  </div>
                  <div className="pt-1.5 pb-0.5 font-display font-bold text-xs text-slate-900 truncate w-full">
                    {c.label}
                  </div>
                </button>
              ))}
            </div>
          </div>

          {/* COL 3: TIẾN ĐỘ HỌC TẬP + TRÌNH CHIẾU F5 & 3D CUBE CARD */}
          <div className="lg:col-span-3 flex flex-col gap-3.5">
            <div className="glass-card-3d rounded-2xl p-3.5 flex-1 flex flex-col justify-between">
              <div className="flex items-center justify-between gap-2 mb-1">
                <div className="flex items-center gap-1.5">
                  <TrendingUp className="w-4 h-4 text-indigo-600" />
                  <h3 className="font-display font-extrabold text-sm text-slate-900">
                    Tiến độ học tập
                  </h3>
                </div>
                <button
                  type="button"
                  onClick={onOpenAchievements}
                  className="text-[11px] font-bold text-indigo-600 hover:text-indigo-800"
                >
                  Xem chi tiết →
                </button>
              </div>

              <div className="flex items-center gap-3">
                <div className="relative w-[76px] h-[76px] shrink-0 rounded-full progress-well-3d p-0.5 flex items-center justify-center">
                  <svg viewBox="0 0 80 80" className="w-full h-full -rotate-90 drop-shadow-[0_2px_4px_rgba(79,70,229,0.28)]">
                    <defs>
                      <linearGradient id="progressRing" x1="0%" y1="0%" x2="100%" y2="0%">
                        <stop offset="0%" stopColor="#38BDF8" />
                        <stop offset="100%" stopColor="#4F46E5" />
                      </linearGradient>
                    </defs>
                    <circle cx="40" cy="40" r={ringRadius} fill="none" stroke="rgba(191,209,252,0.75)" strokeWidth="8" />
                    <circle
                      cx="40"
                      cy="40"
                      r={ringRadius}
                      fill="none"
                      stroke="url(#progressRing)"
                      strokeWidth="8"
                      strokeLinecap="round"
                      strokeDasharray={ringCircumference}
                      strokeDashoffset={ringOffset}
                    />
                  </svg>
                  <div className="absolute w-[46px] h-[46px] rounded-full progress-core-3d flex items-center justify-center font-display font-extrabold text-[13px] text-slate-900">
                    {overallPct}%
                  </div>
                </div>

                <div className="space-y-1 text-[11px] font-semibold text-slate-700 min-w-0">
                  <div className="flex items-center gap-1.5">
                    <CheckCircle2 className="w-3.5 h-3.5 text-emerald-500 shrink-0" />
                    <span className="truncate">Hoàn thành {totalDone}/{totalLessons} bài</span>
                  </div>
                  <div className="flex items-center gap-1.5">
                    <Flame className="w-3.5 h-3.5 text-orange-500 shrink-0" />
                    <span className="truncate">Chuỗi học: {currentStreak} ngày</span>
                  </div>
                  <div className="flex items-center gap-1.5">
                    <Trophy className="w-3.5 h-3.5 text-amber-500 shrink-0" />
                    <span className="truncate">
                      {averageExamScore > 0
                        ? `Điểm TB đề thi: ${averageExamScore}/10`
                        : totalQuizAttempts > 0
                        ? `${totalQuizAttempts} lượt trắc nghiệm`
                        : "Điểm TB đề thi: Chưa thi thử"}
                    </span>
                  </div>
                </div>
              </div>
            </div>

            {/* Elevated 3D Purple-Blue Highlight Card (1 crisp tactile white button + 3D Cube) */}
            <div className="group rounded-2xl bg-gradient-to-r from-[#8868FF] via-[#6277FF] to-[#3B82F6] p-3.5 text-white slide-card-3d flex items-center justify-between gap-2 overflow-hidden relative">
              <div className="space-y-1.5 min-w-0 z-10">
                <div className="flex items-center gap-1 text-xs font-extrabold">
                  <Sparkles className="w-3.5 h-3.5 text-amber-300 shrink-0" />
                  <span>Hình học 3D &amp; Lab</span>
                </div>
                <p className="text-[10.5px] text-indigo-50 leading-tight max-w-[170px]">
                  Dựng khối không gian 3D &amp; Xưởng thí nghiệm trực quan.
                </p>
                <div className="pt-0.5">
                  <button
                    type="button"
                    onClick={onQuickGeometry3D}
                    className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-full bg-white text-indigo-700 hover:bg-indigo-50 text-[11px] font-bold btn-3d-white"
                  >
                    <Box className="w-3 h-3" />
                    Mở 3D Lab →
                  </button>
                </div>
              </div>

              <Cube3DGlowIcon className="w-16 h-16 shrink-0 drop-shadow-[0_10px_16px_rgba(24,42,126,0.52)] transition-transform duration-200 group-hover:-translate-y-1 group-hover:scale-105" />
            </div>
          </div>
        </div>

        {/* BOTTOM ROW: TIN TỨC & SỰ KIỆN + CỘNG ĐỒNG SAGEDAWN */}
        <div id="cong-dong-sagedawn" className="grid lg:grid-cols-12 gap-3.5">
          <div className="lg:col-span-8 glass-card-3d rounded-2xl p-4">
            <div className="flex items-center justify-between gap-2 mb-2.5">
              <div className="flex items-center gap-2">
                <Calendar className="w-4 h-4 text-indigo-600" />
                <h3 className="font-display font-extrabold text-[15px] text-slate-900">
                  Tin tức &amp; Chuyên đề nổi bật
                </h3>
              </div>
              <button
                type="button"
                onClick={() => onOpenSubject("physics")}
                className="text-xs font-bold text-indigo-600 hover:text-indigo-800"
              >
                Xem thêm →
              </button>
            </div>

            <div className="grid sm:grid-cols-3 gap-3">
              {[
                {
                  lessonId: "phys-11-kntt-bai-11",
                  badge: "Mới · 3D",
                  title: "Sóng điện từ E⊥B⊥v",
                  sub: "Xoay 3D & Thang sóng điện từ 7 dải chuẩn.",
                  thumb: "/card-math-3d.png",
                },
                {
                  lessonId: "phys-11-kntt-bai-15",
                  badge: "Thực hành",
                  title: "Đo tốc độ truyền âm",
                  sub: "Kéo pít-tông cộng hưởng kèm Web Audio.",
                  thumb: "/lab-pendulum-thumb.png",
                },
                {
                  lessonId: "phys-11-kntt-bai-26",
                  badge: "Đồ thị U(I)",
                  title: "Đo ℰ và r pin điện hoá",
                  sub: "So sánh Pin cũ vs Pin mới với khoá K.",
                  thumb: "/card-physics-lab.png",
                },
              ].map((news) => (
                <button
                  key={news.lessonId}
                  type="button"
                  onClick={() => onOpenLesson(news.lessonId, "lab")}
                  className="group text-left rounded-xl news-card-3d overflow-hidden flex flex-col"
                >
                  <div className="relative h-20 w-full bg-slate-900 overflow-hidden">
                    <img
                      src={news.thumb}
                      alt={news.title}
                      className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-300"
                    />
                    <span className="absolute top-1.5 left-1.5 px-2 py-0.5 rounded-full bg-slate-900/80 text-white text-[10px] font-bold">
                      {news.badge}
                    </span>
                  </div>
                  <div className="p-2.5">
                    <div className="font-bold text-xs text-slate-900 group-hover:text-indigo-700 truncate">
                      {news.title}
                    </div>
                    <p className="text-[11px] text-slate-600 mt-0.5 line-clamp-1">{news.sub}</p>
                  </div>
                </button>
              ))}
            </div>
          </div>

          <div className="lg:col-span-4 glass-card-3d rounded-2xl p-4 flex flex-col justify-between">
            <div className="flex items-center justify-between gap-2 mb-2.5">
              <div className="flex items-center gap-2">
                <Users className="w-4 h-4 text-indigo-600" />
                <h3 className="font-display font-extrabold text-[15px] text-slate-900">
                  Cộng đồng Sagedawn
                </h3>
              </div>
              <button
                type="button"
                onClick={onOpenCommunity ?? onOpenSandbox}
                className="text-xs font-bold text-indigo-600 hover:text-indigo-800"
              >
                Tham gia ngay →
              </button>
            </div>

            <div className="space-y-2.5 flex-1">
              <div className="p-2.5 rounded-xl bg-gradient-to-b from-white to-indigo-50/90 border border-white shadow-[inset_0_1.5px_0_#fff,0_3px_0_#C7D5FA,0_8px_16px_-6px_rgba(79,70,229,0.18)] flex items-start gap-2.5">
                <Atom className="w-4 h-4 text-indigo-600 mt-0.5 shrink-0" />
                <div>
                  <div className="text-xs font-bold text-slate-900">Kho kịch bản thí nghiệm</div>
                  <p className="text-[11px] text-slate-600">
                    Lưu &amp; chia sẻ cấu hình thí nghiệm ngay trong Xưởng 2D/3D.
                  </p>
                </div>
              </div>
              <div className="p-2.5 rounded-xl bg-gradient-to-b from-white to-emerald-50/90 border border-white shadow-[inset_0_1.5px_0_#fff,0_3px_0_#A7F3D0,0_8px_16px_-6px_rgba(16,185,129,0.16)] flex items-start gap-2.5">
                <CheckCircle2 className="w-4 h-4 text-emerald-600 mt-0.5 shrink-0" />
                <div>
                  <div className="text-xs font-bold text-slate-900">Chuẩn Chương trình GDPT 2018</div>
                  <p className="text-[11px] text-slate-600">
                    Bám sát 26 bài Vật lí 11 cùng hệ thống mô phỏng 2D/3D trực quan.
                  </p>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};
