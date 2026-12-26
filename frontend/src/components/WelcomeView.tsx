import React, { useMemo } from "react";
import {
  ArrowRight,
  Atom,
  BookOpen,
  Box,
  Calculator,
  CheckCircle2,
  Clock,
  Flame,
  FlaskConical,
  Play,
  Sparkles,
  Trophy,
} from "lucide-react";
import { DashboardOut, GradeFilter, SubjectId, SubjectSummary } from "../types";
import { useLanguage } from "../context/LanguageContext";
import { useMediaQuery } from "../hooks/useMediaQuery";
import { HeroAmbientCanvas } from "./HeroAmbientCanvas";
import { MobileHomeView } from "./MobileHomeView";
import {
  QuickFlask3DIcon,
  QuickFolder3DIcon,
  QuickPlay3DIcon,
  QuickTrophy3DIcon,
} from "./Home3DIcons";

interface WelcomeViewProps {
  grade: GradeFilter;
  subjects: SubjectSummary[];
  dashboard?: DashboardOut | null;
  userName?: string | null;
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

interface LastLessonCache {
  id: string;
  title: string;
  chapter?: string;
  subjectId?: SubjectId;
  grade?: number;
  mode?: "lesson" | "lab" | "practice";
}

function getTimeGreeting(): string {
  const hour = new Date().getHours();
  if (hour < 12) return "Chào buổi sáng";
  if (hour < 18) return "Chào buổi chiều";
  return "Chào buổi tối";
}

function readLastLesson(): LastLessonCache | null {
  try {
    const raw = localStorage.getItem("sagedawn_last_lesson");
    if (!raw) return null;
    const parsed = JSON.parse(raw) as LastLessonCache;
    if (parsed && parsed.id && parsed.title) return parsed;
  } catch {
    // ignore invalid cache
  }
  return null;
}

const FLAGSHIP_LESSON_ID = "phys-11-kntt-bai-01";

interface TopLabCard {
  id: string;
  badge: string;
  title: string;
  desc: string;
  thumb: string;
  thumbWidth: number;
  thumbHeight: number;
  actionLabel: string;
  onOpen: () => void;
}

export const WelcomeView: React.FC<WelcomeViewProps> = ({
  grade,
  subjects,
  dashboard,
  userName,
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
  const { t } = useLanguage();
  const isDesktop = useMediaQuery("(min-width: 1024px)");
  const totalDone =
    dashboard?.overview.total_completed_lessons ??
    subjects.reduce((s, item) => s + item.completed_lessons, 0);
  const totalLessons =
    dashboard?.overview.total_lessons && dashboard.overview.total_lessons > 0
      ? dashboard.overview.total_lessons
      : subjects.reduce((s, item) => s + item.total_lessons, 0) || 97;
  const overallPct =
    dashboard?.overview.overall_progress_percent !== undefined
      ? Math.round(dashboard.overview.overall_progress_percent)
      : totalLessons > 0
      ? Math.round((totalDone / totalLessons) * 100)
      : 0;
  const currentStreak = dashboard?.streak.current_streak ?? 0;
  const averageExamScore = dashboard?.overview.average_exam_score ?? 0;
  const totalQuizAttempts = dashboard?.overview.total_quiz_attempts ?? 0;

  const ringRadius = 30;
  const ringCircumference = 2 * Math.PI * ringRadius;
  const ringOffset = ringCircumference * (1 - Math.max(0.05, overallPct / 100));
  const greeting = getTimeGreeting();
  const shortName = userName ? userName.trim().split(/\s+/).slice(-1)[0] : null;
  const lastLesson = useMemo(() => readLastLesson(), []);
  const orderedSubjects = useMemo(() => {
    const order: SubjectId[] = ["math", "physics", "chemistry"];
    return [...subjects].sort((a, b) => order.indexOf(a.id) - order.indexOf(b.id));
  }, [subjects]);

  const featuredLabs: TopLabCard[] = [
    {
      id: "spring-pendulum",
      badge: "Vật lí 11 · 2D + 3D",
      title: "Con lắc lò xo & Đường tròn pha",
      desc: "Quan sát dao động điều hòa, đồ thị x-v-a và vector quay thời gian thực.",
      thumb: "/thumb-pendulum-glass.webp",
      thumbWidth: 896,
      thumbHeight: 500,
      actionLabel: "Mở Lab Dao động",
      onOpen: () => onOpenLesson(FLAGSHIP_LESSON_ID, "lab"),
    },
    {
      id: "young-interference",
      badge: "Quang học · 2D + 3D",
      title: "Giao thoa khe Young",
      desc: "Điều chỉnh bước sóng λ, khoảng khe a, màn D và đo khoảng vân i trực quan.",
      thumb: "/card-physics-glow.webp",
      thumbWidth: 768,
      thumbHeight: 768,
      actionLabel: "Mở Lab Giao thoa",
      onOpen: () => onOpenLesson("phys-11-kntt-bai-12", "lab"),
    },
    {
      id: "geometry-3d",
      badge: "Toán 11 · WebGL 3D",
      title: "Hình học không gian 3D",
      desc: "Dựng hình chóp, thiết diện và xoay 360° trực tiếp với cảm ứng mượt mà.",
      thumb: "/card-math-3d.webp",
      thumbWidth: 896,
      thumbHeight: 601,
      actionLabel: "Mở 3D Lab",
      onOpen: onQuickGeometry3D,
    },
  ];

  if (!isDesktop) {
    return (
      <MobileHomeView
        userName={userName}
        subjects={subjects}
        dashboard={dashboard}
        onOpenExam={onOpenExam}
        onOpenSubject={onOpenSubject}
        onOpenLesson={onOpenLesson}
        onOpenPractice={onOpenPractice}
        onOpenSandbox={onOpenSandbox}
        onOpenCommunity={onOpenCommunity}
        onOpenAchievements={onOpenAchievements}
        onQuickGeometry3D={onQuickGeometry3D}
      />
    );
  }

  return (
    <div className="hidden lg:flex flex-col min-h-screen desktop-stem-aurora">
      {/* BLOCK 1: COMPACT DYNAMIC SUNLIT HERO + 4 QUICK-ACTION ENTRY CARDS */}
      <section className="relative overflow-hidden bg-[#EEF5FF] min-h-[300px] sm:min-h-[340px] lg:min-h-[390px] flex items-center pt-[calc(72px+env(safe-area-inset-top))] pb-12 px-4 sm:px-9">
        <img
          src="/hero-daylight-home.webp"
          alt="Sagedawn Robot trong phòng thí nghiệm ngập nắng"
          width={1376}
          height={553}
          loading="eager"
          decoding="async"
          fetchPriority="high"
          className="absolute inset-0 w-full h-full object-cover object-center lg:object-right select-none pointer-events-none"
        />
        <div
          className="absolute inset-0 pointer-events-none"
          style={{
            background:
              "linear-gradient(90deg, rgba(250,252,255,0.88) 0%, rgba(250,252,255,0.56) 44%, transparent 74%)",
          }}
        />

        <HeroAmbientCanvas className="absolute inset-0 w-full h-full z-[1]" />

        <div className="relative z-10 max-w-[1280px] w-full mx-auto grid lg:grid-cols-12 items-center">
          <div className="lg:col-span-6 space-y-2.5 pb-1 min-w-0">
            <div className="relative inline-block pr-8 max-w-full">
              <h1 className="font-display italic text-[2.75rem] sm:text-[3.5rem] font-extrabold tracking-tight leading-none text-[#0F2152] hero-wordmark-3d">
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

            <h2 className="font-display text-[1.5rem] sm:text-[1.95rem] font-extrabold text-[#0F2152] leading-[1.2] tracking-tight">
              {t("Chạm", "Touch")}{" "}
              <span className="italic bg-gradient-to-r from-[#6366F1] via-[#3B82F6] to-[#0EA5E9] bg-clip-text text-transparent pr-1">
                {t("vào tri thức,", "knowledge,")}
              </span>
              <br />
              {t("Khám phá", "Explore")}{" "}
              <span className="italic bg-gradient-to-r from-[#4F46E5] to-[#0284C7] bg-clip-text text-transparent pr-1">
                {t("thế giới", "the world")}
              </span>
            </h2>

            <p className="text-[13.5px] sm:text-sm text-slate-800 leading-snug max-w-[420px] font-medium">
              {t(
                "Nền tảng học tập hiện đại dành cho học sinh THPT với mô phỏng thí nghiệm trực quan và kho tri thức toàn diện.",
                "Modern STEM learning platform for high schoolers with interactive 2D/3D simulations and structured theory."
              )}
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
                {t("Bắt đầu khám phá", "Start Exploring")}
                <ArrowRight className="w-4 h-4" />
              </button>
            </div>
          </div>

          <div className="hidden lg:block lg:col-span-6" aria-hidden="true" />
        </div>
      </section>

      <div className="relative z-20 -mt-6 px-4 sm:px-7 max-w-[1320px] w-full mx-auto">
        <div className="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-4 gap-3 sm:gap-3.5">
          {[
            {
              step: "01",
              title: t("Lý thuyết trọng tâm", "Core Theory"),
              sub: t(`${totalLessons} bài Toán · Lý · Hóa`, `${totalLessons} Math · Physics · Chem`),
              badgeClass: "bg-sky-100/90 text-sky-700 border-sky-200/80",
              arrowHover: "group-hover:text-sky-600",
              icon: (
                <QuickFolder3DIcon className="w-12 h-12 -my-2 -ml-1 shrink-0 drop-shadow-[0_10px_14px_rgba(14,165,233,0.34)] transition-transform duration-150 group-hover:-translate-y-1 group-hover:scale-105" />
              ),
              onClick: () => onOpenSubject("physics"),
            },
            {
              step: "02",
              title: t("Mô phỏng thí nghiệm", "2D/3D Virtual Labs"),
              sub: t("Phòng Lab 2D/3D trực quan", "Interactive STEM Labs"),
              badgeClass: "bg-indigo-100/90 text-indigo-700 border-indigo-200/80",
              arrowHover: "group-hover:text-indigo-600",
              icon: (
                <QuickFlask3DIcon className="w-12 h-12 -my-2 -ml-1 shrink-0 drop-shadow-[0_10px_14px_rgba(99,102,241,0.34)] transition-transform duration-150 group-hover:-translate-y-1 group-hover:scale-105" />
              ),
              onClick: onOpenSandbox,
            },
            {
              step: "03",
              title: t("Thử thách kiến thức", "Practice & Quiz"),
              sub: t("Luyện tập & Nhận thưởng", "Exercises & Rewards"),
              badgeClass: "bg-amber-100/90 text-amber-800 border-amber-200/80",
              arrowHover: "group-hover:text-amber-600",
              icon: (
                <QuickTrophy3DIcon className="w-12 h-12 -my-2 -ml-1 shrink-0 drop-shadow-[0_10px_14px_rgba(245,158,11,0.38)] transition-transform duration-150 group-hover:-translate-y-1 group-hover:scale-105" />
              ),
              onClick: onOpenPractice,
            },
            {
              step: "04",
              title: t("Luyện đề / Thi thử", "Mock Exams"),
              sub: t("Đề 3 phần chuẩn THPTQG", "3-Part National Exam"),
              badgeClass: "bg-emerald-100/90 text-emerald-700 border-emerald-200/80",
              arrowHover: "group-hover:text-emerald-600",
              icon: (
                <QuickPlay3DIcon className="w-12 h-12 -my-2 -ml-1 shrink-0 drop-shadow-[0_10px_14px_rgba(16,185,129,0.34)] transition-transform duration-150 group-hover:-translate-y-1 group-hover:scale-105" />
              ),
              onClick: onOpenExam,
            },
          ].map((card) => (
            <button
              key={card.title}
              type="button"
              onClick={card.onClick}
              className="group relative text-left quick-card-3d rounded-2xl px-3.5 py-3 flex items-center justify-between gap-2 overflow-hidden min-w-0 w-full"
            >
              <div className="flex items-center gap-2.5 min-w-0">
                {card.icon}
                <div className="min-w-0">
                  <div className="flex items-center gap-1.5">
                    <span
                      className={`inline-flex items-center px-1.5 py-0.5 rounded-md border text-[9px] font-extrabold leading-none shrink-0 ${card.badgeClass}`}
                    >
                      {card.step}
                    </span>
                    <div className="font-display font-bold text-[12.5px] xl:text-[13px] text-[#0F2152] leading-snug">
                      {card.title}
                    </div>
                  </div>
                  <div className="text-[11px] text-slate-600 mt-0.5 leading-snug">{card.sub}</div>
                </div>
              </div>
              <ArrowRight
                className={`w-3.5 h-3.5 text-slate-400 ${card.arrowHover} group-hover:translate-x-0.5 transition-all shrink-0`}
              />
            </button>
          ))}
        </div>
      </div>

      {/* MAIN CONTENT: BLOCK 2 & BLOCK 3 */}
      <div className="relative z-10 px-4 sm:px-7 pt-5 pb-8 max-w-[1320px] w-full mx-auto space-y-6 flex-1">
        {/* BLOCK 2: PERSONAL LEARNING DASHBOARD (CONTINUE + SUBJECTS + FLAGSHIP + LABS) */}
        <section className="space-y-5">
          {/* Greeting + Continue Learning + 3 Subjects Row */}
          <div className="grid grid-cols-1 lg:grid-cols-12 gap-4 items-stretch">
            <div className="lg:col-span-5 glass-card-3d rounded-2xl p-4 sm:p-5 flex flex-col justify-between gap-3">
              <div className="space-y-1.5">
                <div className="flex items-center justify-between gap-2">
                  <span className="inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full bg-indigo-50 border border-indigo-200/80 text-[11px] font-bold text-indigo-700">
                    <Clock className="w-3 h-3" />
                    {lastLesson ? t("Tiếp tục học tập", "Continue Learning") : t("Gợi ý hôm nay", "Today's Pick")}
                  </span>
                  <span className="text-[11px] font-semibold text-slate-500">
                    {t(greeting, new Date().getHours() < 12 ? "Good morning" : new Date().getHours() < 18 ? "Good afternoon" : "Good evening")}
                    {shortName ? `, ${shortName}` : ""}!
                  </span>
                </div>
                <h3 className="font-display font-extrabold text-base sm:text-[17px] text-[#0F2152] leading-snug line-clamp-2">
                  {lastLesson ? lastLesson.title : "Vật lí 11 · Bài 1: Dao động điều hoà"}
                </h3>
                <p className="text-xs text-slate-600 leading-relaxed">
                  {lastLesson?.chapter
                    ? `${lastLesson.chapter} · ${t("Học thông minh – Hiểu trực quan", "Smart & Visual Learning")}`
                    : t("Bắt đầu hành trình chinh phục kiến thức THPT chuẩn GDPT 2018.", "Start your high school STEM learning journey.")}
                </p>
              </div>
              <div className="flex items-center gap-2 pt-1">
                <button
                  type="button"
                  onClick={() =>
                    onOpenLesson(
                      lastLesson?.id || FLAGSHIP_LESSON_ID,
                      lastLesson?.mode || "lesson"
                    )
                  }
                  className="inline-flex items-center gap-1.5 px-4 py-2 rounded-full bg-gradient-to-r from-[#4F46E5] to-[#2563EB] text-white text-xs font-bold shadow-[0_6px_14px_-4px_rgba(79,70,229,0.45)] hover:brightness-105 transition-all"
                >
                  <Play className="w-3.5 h-3.5 fill-current" />
                  {lastLesson ? t("Tiếp tục bài học", "Resume Lesson") : t("Bắt đầu bài 1", "Start Lesson 1")}
                </button>
                <button
                  type="button"
                  onClick={() => onOpenSubject(lastLesson?.subjectId || "physics")}
                  className="px-3.5 py-2 rounded-full bg-white border border-indigo-100 text-xs font-bold text-[#0F2152] hover:bg-indigo-50/70 transition-colors"
                >
                  {t("Xem mục lục môn", "Browse Subjects")}
                </button>
              </div>
            </div>

            <div className="lg:col-span-7 glass-card-3d rounded-2xl p-4 sm:p-5 flex flex-col justify-between gap-3">
              <div className="flex items-center justify-between gap-2">
                <div className="flex items-center gap-2">
                  <BookOpen className="w-4 h-4 text-indigo-600" />
                  <h3 className="font-display font-extrabold text-sm sm:text-[15px] text-[#0F2152]">
                    {t("Các môn học THPT", "High School Subjects")}
                  </h3>
                </div>
                <span className="text-[11px] font-semibold text-slate-600">
                  {grade === "all" ? t("Lớp 10–12", "Grades 10–12") : t(`Khối ${grade}`, `Grade ${grade}`)} · GDPT 2018
                </span>
              </div>

              <div className="grid grid-cols-1 sm:grid-cols-3 gap-2.5">
                {(orderedSubjects.length > 0
                  ? orderedSubjects
                  : ([
                      { id: "math", name: "Toán học", completed_lessons: 0, total_lessons: 34 },
                      { id: "physics", name: "Vật lí", completed_lessons: 0, total_lessons: 40 },
                      { id: "chemistry", name: "Hóa học", completed_lessons: 0, total_lessons: 23 },
                    ] as SubjectSummary[])
                ).map((sub) => {
                  const pct =
                    sub.total_lessons > 0
                      ? Math.round((sub.completed_lessons / sub.total_lessons) * 100)
                      : 0;
                  const meta =
                    sub.id === "math"
                      ? {
                          label: t("Toán học", "Mathematics"),
                          icon: <Calculator className="w-4 h-4 text-blue-600" />,
                          pill: "bg-blue-50/85 border-blue-200/75 hover:border-blue-300 hover:shadow-sm",
                          bar: "bg-gradient-to-r from-[#2563EB] to-[#38BDF8]",
                        }
                      : sub.id === "chemistry"
                      ? {
                          label: t("Hóa học", "Chemistry"),
                          icon: <FlaskConical className="w-4 h-4 text-teal-600" />,
                          pill: "bg-teal-50/80 border-teal-200/75 hover:border-teal-300 hover:shadow-sm",
                          bar: "bg-gradient-to-r from-[#059669] to-[#14B8A6]",
                        }
                      : {
                          label: t("Vật lí", "Physics"),
                          icon: <Atom className="w-4 h-4 text-indigo-600" />,
                          pill: "bg-indigo-50/85 border-indigo-200/75 hover:border-indigo-300 hover:shadow-sm",
                          bar: "bg-gradient-to-r from-[#4F46E5] to-[#6366F1]",
                        };

                  return (
                    <button
                      key={sub.id}
                      type="button"
                      onClick={() => onOpenSubject(sub.id)}
                      className={`text-left rounded-xl border p-3 transition-all hover:-translate-y-0.5 ${meta.pill}`}
                    >
                      <div className="flex items-center justify-between gap-2">
                        <span className="inline-flex items-center gap-1.5 font-display font-bold text-xs sm:text-[13px] text-[#0F2152]">
                          {meta.icon}
                          {meta.label}
                        </span>
                        <span className="text-[10.5px] font-mono-num font-bold text-slate-600">
                          {sub.completed_lessons}/{sub.total_lessons}
                        </span>
                      </div>
                      <div className="mt-2.5 h-1.5 w-full rounded-full bg-white/95 overflow-hidden">
                        <div
                          className={`h-full rounded-full ${meta.bar}`}
                          style={{ width: `${Math.max(4, pct)}%` }}
                        />
                      </div>
                    </button>
                  );
                })}
              </div>
            </div>
          </div>

          <div
            data-testid="flagship-pilot-card"
            className="glass-card-3d rounded-3xl p-4 sm:p-6 min-w-0 overflow-hidden"
          >
            <div className="grid grid-cols-1 lg:grid-cols-12 gap-5 items-center">
              <div className="lg:col-span-7 space-y-3 min-w-0">
                <div className="flex flex-wrap items-center gap-2">
                  <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-indigo-600 text-white text-[11px] font-extrabold shadow-sm">
                    <Sparkles className="w-3.5 h-3.5 text-amber-300" />
                    Flagship Pilot · Vật lí 11
                  </span>
                  <span className="px-2.5 py-1 rounded-full bg-sky-50 border border-sky-200 text-sky-800 text-[11px] font-bold">
                    Lý thuyết KaTeX · Lab 2D/3D · 3 Phần GDPT 2018
                  </span>
                </div>

                <h3 className="font-display font-extrabold text-xl sm:text-2xl text-[#0F2152] leading-snug tracking-tight">
                  Vật lí 11 · Bài 1: Dao động điều hoà
                </h3>

                <p className="text-[13.5px] sm:text-sm text-slate-600 leading-relaxed">
                  Trải nghiệm trọn vẹn bài học mũi nhọn: đọc lý thuyết công thức chuẩn KaTeX,
                  tương tác trực tiếp Con lắc lò xo &amp; Đường tròn pha 2D/3D, và thực hành bộ câu
                  hỏi 3 định dạng chuẩn thi THPTQG.
                </p>

                <div className="flex flex-wrap items-center gap-2.5 pt-1">
                  <button
                    type="button"
                    onClick={() => onOpenLesson(FLAGSHIP_LESSON_ID, "lesson")}
                    className="inline-flex items-center justify-center gap-2 px-5 py-2.5 rounded-full bg-gradient-to-r from-[#7C3AED] via-[#635BFF] to-[#38BDF8] text-white text-xs sm:text-sm font-bold btn-3d-primary"
                  >
                    <Play className="w-3.5 h-3.5 fill-current" />
                    {t("Vào học ngay", "Start Learning")}
                  </button>
                  <button
                    type="button"
                    onClick={() => onOpenLesson(FLAGSHIP_LESSON_ID, "lab")}
                    className="inline-flex items-center justify-center gap-2 px-4 py-2.5 rounded-full pill-3d-glass text-indigo-700 text-xs sm:text-sm font-bold"
                  >
                    <Box className="w-4 h-4" />
                    {t("Mở Lab 2D/3D", "Open 2D/3D Lab")}
                  </button>
                </div>
              </div>

              <div className="lg:col-span-5 min-w-0">
                <button
                  type="button"
                  onClick={() => onOpenLesson(FLAGSHIP_LESSON_ID, "lab")}
                  className="group relative block w-full aspect-[16/10] rounded-2xl overflow-hidden bg-slate-900 border border-white/90 shadow-[0_6px_0_#C2D2FA,0_14px_28px_-6px_rgba(52,85,204,0.28)]"
                >
                  <img
                    src="/thumb-pendulum-glass.webp"
                    alt="Mô phỏng Dao động điều hoà"
                    width={896}
                    height={500}
                    loading="lazy"
                    decoding="async"
                    className="w-full h-full object-cover brightness-105 group-hover:scale-105 transition-transform duration-300"
                  />
                  <div className="absolute inset-0 bg-gradient-to-t from-slate-950/65 via-slate-950/10 to-transparent flex items-end justify-between p-3.5">
                    <span className="text-xs font-bold text-white/95">
                      Con lắc lò xo &amp; Đường tròn pha
                    </span>
                    <span className="w-9 h-9 rounded-full bg-white text-indigo-600 shadow-md flex items-center justify-center group-hover:scale-110 transition-transform shrink-0">
                      <Play className="w-4 h-4 fill-current ml-0.5" />
                    </span>
                  </div>
                </button>
              </div>
            </div>
          </div>

          <div className="space-y-3">
            <div className="flex flex-wrap items-center justify-between gap-2">
              <div className="flex items-center gap-2 min-w-0">
                <span className="w-8 h-8 rounded-xl bg-gradient-to-b from-indigo-50 to-indigo-100 text-indigo-600 flex items-center justify-center shadow-[inset_0_1px_0_#fff,0_2.5px_0_#C7D2FE,0_4px_8px_rgba(79,70,229,0.18)] shrink-0">
                  <FlaskConical className="w-4 h-4" />
                </span>
                <h3 className="font-display font-extrabold text-base sm:text-lg text-[#0F2152]">
                  {t("Phòng Lab nổi bật", "Featured Labs")}
                </h3>
              </div>
              <button
                type="button"
                onClick={onOpenSandbox}
                className="inline-flex items-center gap-1.5 text-xs sm:text-sm font-bold text-indigo-600 hover:text-indigo-800 shrink-0"
              >
                {t("Xem tất cả phòng Lab", "View all Labs")}
                <ArrowRight className="w-4 h-4" />
              </button>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
              {featuredLabs.map((lab) => (
                <button
                  key={lab.id}
                  type="button"
                  onClick={lab.onOpen}
                  className="group course-card-3d rounded-2xl p-3 flex flex-col justify-between text-left min-w-0 w-full"
                >
                  <div className="space-y-3 w-full min-w-0">
                    <div className="relative w-full aspect-[16/9] rounded-xl overflow-hidden bg-slate-900">
                      <img
                        src={lab.thumb}
                        alt={lab.title}
                        width={lab.thumbWidth}
                        height={lab.thumbHeight}
                        loading="lazy"
                        decoding="async"
                        className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-300"
                      />
                      <span className="absolute top-2.5 left-2.5 px-2.5 py-0.5 rounded-full bg-slate-950/75 backdrop-blur-sm border border-white/25 text-[11px] font-bold text-cyan-200">
                        {lab.badge}
                      </span>
                    </div>

                    <div className="px-1 space-y-1 min-w-0">
                      <h4 className="font-display font-extrabold text-sm sm:text-[15px] text-[#0F2152] leading-snug group-hover:text-indigo-700 transition-colors">
                        {lab.title}
                      </h4>
                      <p className="text-xs text-slate-600 leading-relaxed line-clamp-2">
                        {lab.desc}
                      </p>
                    </div>
                  </div>

                  <div className="pt-3 px-1 flex items-center justify-between text-xs font-bold text-indigo-600 w-full">
                    <span>{lab.actionLabel}</span>
                    <ArrowRight className="w-4 h-4 group-hover:translate-x-0.5 transition-transform shrink-0" />
                  </div>
                </button>
              ))}
            </div>
          </div>
        </section>

        {/* BLOCK 3: COMPACT PROGRESS & STREAK SUMMARY STRIP */}
        <section className="glass-card-3d rounded-2xl p-4 sm:p-5 min-w-0">
          <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
            <div className="flex items-center gap-4 min-w-0">
              <div className="relative w-[72px] h-[72px] shrink-0 rounded-full progress-well-3d p-0.5 flex items-center justify-center">
                <svg
                  viewBox="0 0 80 80"
                  className="w-full h-full -rotate-90 drop-shadow-[0_2px_4px_rgba(79,70,229,0.28)]"
                >
                  <defs>
                    <linearGradient id="progressRing" x1="0%" y1="0%" x2="100%" y2="0%">
                      <stop offset="0%" stopColor="#38BDF8" />
                      <stop offset="100%" stopColor="#4F46E5" />
                    </linearGradient>
                  </defs>
                  <circle
                    cx="40"
                    cy="40"
                    r={ringRadius}
                    fill="none"
                    stroke="rgba(191,209,252,0.75)"
                    strokeWidth="8"
                  />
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
                <div className="absolute w-[44px] h-[44px] rounded-full progress-core-3d flex items-center justify-center font-display font-extrabold text-[13px] text-slate-900">
                  {overallPct}%
                </div>
              </div>

              <div className="space-y-1 text-xs sm:text-[13px] font-semibold text-slate-700 min-w-0">
                <div className="flex items-center gap-2 min-w-0">
                  <CheckCircle2 className="w-4 h-4 text-emerald-500 shrink-0" />
                  <span className="truncate">
                    {t(`Hoàn thành ${totalDone}/${totalLessons} bài`, `Completed ${totalDone}/${totalLessons} lessons`)}
                  </span>
                </div>
                <div className="flex items-center gap-2 min-w-0">
                  <Flame className="w-4 h-4 text-orange-500 shrink-0" />
                  <span className="truncate">
                    {t(`Chuỗi học: ${currentStreak} ngày`, `Study Streak: ${currentStreak} days`)}
                  </span>
                </div>
                <div className="flex items-center gap-2 min-w-0">
                  <Trophy className="w-4 h-4 text-amber-500 shrink-0" />
                  <span className="truncate">
                    {averageExamScore > 0
                      ? t(`Điểm TB đề thi: ${averageExamScore}/10`, `Avg Exam Score: ${averageExamScore}/10`)
                      : totalQuizAttempts > 0
                      ? t(`${totalQuizAttempts} lượt trắc nghiệm`, `${totalQuizAttempts} quiz attempts`)
                      : t("Điểm TB đề thi: Sẵn sàng thi thử", "Avg Exam Score: Ready to start")}
                  </span>
                </div>
              </div>
            </div>

            <div className="flex flex-wrap items-center gap-2.5 shrink-0">
              <button
                type="button"
                onClick={onOpenAchievements}
                className="inline-flex items-center justify-center gap-1.5 px-4 py-2.5 rounded-full pill-3d-glass text-indigo-700 text-xs sm:text-sm font-bold w-full sm:w-auto"
              >
                {t("Xem chi tiết", "View Details")}
                <ArrowRight className="w-4 h-4" />
              </button>
            </div>
          </div>
        </section>
      </div>
    </div>
  );
};
