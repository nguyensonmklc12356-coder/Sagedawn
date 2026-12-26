import React, { useEffect, useMemo, useState } from "react";
import {
  ArrowRight,
  Atom,
  BarChart3,
  BookOpen,
  Box,
  Calculator,
  CheckCircle2,
  ChevronDown,
  ChevronRight,
  ChevronUp,
  ClipboardCheck,
  FileText,
  FlaskConical,
  Home,
  Image as ImageIcon,
  Layers,
  LayoutGrid,
  MoreHorizontal,
  Play,
  Plus,
  Search,
  Sparkles,
  Star,
  Trophy,
} from "lucide-react";
import {
  BookSeries,
  GradeFilter,
  LessonListItem,
  PracticeTabMode,
  SimType,
  StudyDifficulty,
  StudyMode,
  SubjectId,
  WorkspaceLaunchMode,
} from "../types";
import { LessonThumbGraphic } from "./LessonThumbGraphic";

interface LessonListViewProps {
  subjectId: SubjectId;
  studyMode: StudyMode;
  onStudyModeChange: (mode: StudyMode) => void;
  onSubjectChange: (subject: SubjectId) => void;
  lessons: LessonListItem[];
  loading: boolean;
  grade: GradeFilter;
  book: BookSeries;
  searchQuery: string;
  onGradeChange: (g: GradeFilter) => void;
  onBookChange: (b: BookSeries) => void;
  onSearchChange: (q: string) => void;
  onSelectLesson: (
    lessonId: string,
    initialMode?: WorkspaceLaunchMode,
    difficulty?: StudyDifficulty,
    practiceTab?: PracticeTabMode
  ) => void;
  onOpenAddModal?: () => void;
  onOpenSandbox?: () => void;
  onOpenAchievements?: () => void;
  onBack: () => void;
}

const SUBJECT_META: Record<
  SubjectId,
  {
    name: string;
    tagline: string;
    badgeIcon: React.ReactNode;
    shortLabel: string;
    bannerImg: string;
    bannerWidth: number;
    bannerHeight: number;
    heroBg: string;
    badgeBg: string;
    quote: string;
    thirdBadgeLabel: string;
  }
> = {
  physics: {
    name: "Vật lý THPT",
    tagline: "Kiến thức vững vàng – Bứt phá điểm số 🚀",
    badgeIcon: <Atom className="w-5 h-5 text-white" />,
    shortLabel: "Vật lí",
    bannerImg: "/banner-daylight-physics.webp",
    bannerWidth: 1376,
    bannerHeight: 637,
    heroBg: "from-[#ECF3FF] via-[#D2E4FF] to-[#6395F7]",
    badgeBg: "from-[#3B82F6] to-[#2563EB] shadow-[0_6px_16px_rgba(37,99,235,0.35)]",
    quote: "Tiếp tục học tập để chinh phục những đỉnh cao tri thức nhé!",
    thirdBadgeLabel: "Khám phá khoa học",
  },
  math: {
    name: "Toán học THPT",
    tagline: "Tư duy sắc bén – Chinh phục Không gian 3D & Giải tích 🚀",
    badgeIcon: <Calculator className="w-5 h-5 text-white" />,
    shortLabel: "Toán học",
    bannerImg: "/banner-daylight-math.webp",
    bannerWidth: 1376,
    bannerHeight: 561,
    heroBg: "from-[#EEF3FF] via-[#D6E2FF] to-[#5C7CFA]",
    badgeBg: "from-[#4F46E5] to-[#2563EB] shadow-[0_6px_16px_rgba(79,70,229,0.35)]",
    quote: "Luyện tập tư duy mỗi ngày để chinh phục mọi bài toán khó nhé!",
    thirdBadgeLabel: "Bậc thầy tư duy",
  },
  chemistry: {
    name: "Hóa học THPT",
    tagline: "Phản ứng trực quan – Làm chủ phương trình & thí nghiệm 🚀",
    badgeIcon: <FlaskConical className="w-5 h-5 text-white" />,
    shortLabel: "Hóa học",
    bannerImg: "/banner-daylight-chem.webp",
    bannerWidth: 1376,
    bannerHeight: 568,
    heroBg: "from-[#ECFAFF] via-[#CBEFF9] to-[#2CB1DC]",
    badgeBg: "from-[#0EA5E9] to-[#0D9488] shadow-[0_6px_16px_rgba(14,165,233,0.35)]",
    quote: "Khám phá thế giới phản ứng để làm chủ Hóa học THPT nhé!",
    thirdBadgeLabel: "Chuyên gia thí nghiệm",
  },
};

const DIFFICULTY_OPTIONS: { id: StudyDifficulty; label: string }[] = [
  { id: "all", label: "Tất cả" },
  { id: "basic", label: "Dễ" },
  { id: "apply", label: "Trung bình" },
  { id: "advanced", label: "Khó" },
];

function getSimBadge(simType: SimType): { label: string; is3D: boolean } | null {
  if (simType === "none") return null;
  if (simType === "geometry_3d") return { label: "Lab 3D", is3D: true };
  if (
    simType === "spring_pendulum" ||
    simType === "wave_interference" ||
    simType === "em_wave" ||
    simType === "electric_field" ||
    simType === "dc_circuit"
  ) {
    return { label: "Lab 2D/3D", is3D: true };
  }
  return { label: "Lab 2D", is3D: false };
}

function truncateCleanPill(text: string, maxLen = 18): string {
  const clean = text.trim();
  if (clean.length <= maxLen) return clean;
  const slice = clean.slice(0, maxLen);
  const lastSpace = slice.lastIndexOf(" ");
  if (lastSpace >= 6) {
    return `${slice.slice(0, lastSpace)}…`;
  }
  return `${slice.trim()}…`;
}

function getChapterParts(rawTitle: string): { prefix: string; mainTitle: string; shortPill: string } {
  const title = rawTitle.trim();

  const electiveColonMatch = title.match(/^(Chuyên đề lựa chọn(?:\s+[0-9]+(?:\.[0-9]+)?)?)\s*[:.\-–—]\s*(.+)$/i);
  if (electiveColonMatch) {
    const prefix = electiveColonMatch[1].trim();
    const numMatch = prefix.match(/([0-9]+(?:\.[0-9]+)?)$/);
    return {
      prefix,
      mainTitle: electiveColonMatch[2].trim(),
      shortPill: numMatch ? `CĐLC ${numMatch[1]}` : "CĐ lựa chọn",
    };
  }

  if (/^Chuyên đề lựa chọn\b/i.test(title)) {
    const numMatch = title.match(/([0-9]+\.[0-9]+)/);
    return {
      prefix: "Chuyên đề lựa chọn",
      mainTitle: title,
      shortPill: numMatch ? `CĐLC ${numMatch[1]}` : "CĐ lựa chọn",
    };
  }

  const chuongMatch = title.match(
    /^(Chương\s+[IVX0-9]+(?:\s*[&–\-]\s*[IVX0-9]+)?)\s*[:.\-–—]\s*(.+)$/i
  );
  if (chuongMatch) {
    const prefix = chuongMatch[1].trim();
    const numPart = prefix
      .replace(/^Chương\s+/i, "")
      .replace(/\s*[&–\-]\s*/g, "–")
      .toUpperCase();
    return {
      prefix,
      mainTitle: chuongMatch[2].trim(),
      shortPill: `Chương ${numPart}`,
    };
  }

  const topicMatch = title.match(
    /^((?:Chủ đề|Chuyên đề)\s+[IVX0-9]+(?:\s*[&–\-]\s*[IVX0-9]+)?)\s*[:.\-–—]\s*(.+)$/i
  );
  if (topicMatch) {
    const prefix = topicMatch[1].trim();
    const numPart = prefix
      .replace(/^(?:Chủ đề|Chuyên đề)\s+/i, "")
      .replace(/\s*[&–\-]\s*/g, "–")
      .toUpperCase();
    return {
      prefix,
      mainTitle: topicMatch[2].trim(),
      shortPill: `CĐ ${numPart}`,
    };
  }

  return {
    prefix: "Chuyên đề",
    mainTitle: title,
    shortPill: truncateCleanPill(title),
  };
}

export const LessonListView: React.FC<LessonListViewProps> = ({
  subjectId,
  studyMode,
  onStudyModeChange,
  onSubjectChange,
  lessons,
  loading,
  grade,
  book,
  searchQuery,
  onGradeChange,
  onBookChange,
  onSearchChange,
  onSelectLesson,
  onOpenAddModal,
  onOpenSandbox,
  onOpenAchievements,
  onBack,
}) => {
  const meta = SUBJECT_META[subjectId];
  const [selectedChapterKey, setSelectedChapterKey] = useState<string>("first");
  const [difficulty, setDifficulty] = useState<StudyDifficulty>("all");
  const [openMenuLessonId, setOpenMenuLessonId] = useState<string | null>(null);
  const [collapsedAllView, setCollapsedAllView] = useState<Record<string, boolean>>({});

  useEffect(() => {
    setSelectedChapterKey("first");
    setOpenMenuLessonId(null);
  }, [subjectId, grade, book]);

  useEffect(() => {
    if (!openMenuLessonId) return;
    const onOutside = () => setOpenMenuLessonId(null);
    window.addEventListener("click", onOutside);
    return () => window.removeEventListener("click", onOutside);
  }, [openMenuLessonId]);

  const visibleLessons = useMemo(() => {
    if (studyMode === "simulation") {
      return lessons.filter((l) => l.has_lab);
    }
    return lessons;
  }, [lessons, studyMode]);

  const chapterGroups = useMemo(() => {
    const groups: {
      key: string;
      grade: number;
      title: string;
      prefix: string;
      mainTitle: string;
      shortPill: string;
      items: LessonListItem[];
    }[] = [];
    const map = new Map<string, number>();

    visibleLessons.forEach((lesson) => {
      const groupKey = `${lesson.grade}::${lesson.chapter}`;
      const existingIdx = map.get(groupKey);
      if (existingIdx !== undefined) {
        groups[existingIdx].items.push(lesson);
      } else {
        const parts = getChapterParts(lesson.chapter);
        map.set(groupKey, groups.length);
        groups.push({
          key: groupKey,
          grade: lesson.grade,
          title: lesson.chapter,
          prefix: parts.prefix,
          mainTitle: parts.mainTitle,
          shortPill: parts.shortPill,
          items: [lesson],
        });
      }
    });
    return groups;
  }, [visibleLessons]);

  const activeGroup = useMemo(() => {
    if (chapterGroups.length === 0) return null;
    if (selectedChapterKey === "first" || selectedChapterKey === "all") {
      return chapterGroups[0];
    }
    return chapterGroups.find((g) => g.key === selectedChapterKey) ?? chapterGroups[0];
  }, [chapterGroups, selectedChapterKey]);

  const displayedGroups = useMemo(() => {
    if (searchQuery.trim() || selectedChapterKey === "all") {
      return chapterGroups;
    }
    return activeGroup ? [activeGroup] : chapterGroups;
  }, [chapterGroups, selectedChapterKey, activeGroup, searchQuery]);

  const labCount = useMemo(() => lessons.filter((l) => l.has_lab).length, [lessons]);
  const completedCount = useMemo(
    () => lessons.filter((l) => l.is_completed).length,
    [lessons]
  );
  const completedLabCount = useMemo(
    () => lessons.filter((l) => l.has_lab && l.is_completed).length,
    [lessons]
  );
  const totalQuizCount = useMemo(
    () => lessons.reduce((sum, l) => sum + (l.quiz_count || 0), 0),
    [lessons]
  );

  const progressPct =
    lessons.length > 0 ? Math.round((completedCount / lessons.length) * 100) : 0;

  // Circular SVG ring math
  const ringRadius = 46;
  const ringCircumference = 2 * Math.PI * ringRadius;
  const ringVisualPct = progressPct > 0 ? progressPct : 6;
  const ringOffset = ringCircumference * (1 - ringVisualPct / 100);

  return (
    <div className="max-w-[1340px] mx-auto px-3 sm:px-6 py-4 sm:py-5 space-y-4 min-w-0">
      {/* 1. DAYLIGHT COSMIC SUBJECT HERO BANNER */}
      <section
        className={`relative overflow-hidden rounded-[28px] bg-gradient-to-r ${meta.heroBg} border border-white/90 text-[#0F2152] shadow-[0_14px_34px_rgba(37,99,235,0.16)] px-5 sm:px-8 py-5 sm:py-6 min-h-[214px] flex flex-col justify-center min-w-0`}
      >
        <img
          src={meta.bannerImg}
          alt={meta.name}
          width={meta.bannerWidth}
          height={meta.bannerHeight}
          decoding="async"
          style={{
            WebkitMaskImage: "linear-gradient(to right, transparent 0%, black 28%)",
            maskImage: "linear-gradient(to right, transparent 0%, black 28%)",
          }}
          className="hidden md:block absolute right-0 top-0 h-full w-auto max-w-[62%] object-cover object-right select-none pointer-events-none"
        />
        <div
          className="absolute inset-0 pointer-events-none"
          style={{
            background:
              "linear-gradient(90deg, rgba(242,247,255,0.92) 0%, rgba(232,242,255,0.74) 44%, transparent 72%)",
          }}
        />

        <div className="relative z-10 flex flex-col gap-3 max-w-2xl">
          {/* Top Breadcrumb Pill + Compact Subject Switcher */}
          <div className="flex flex-wrap items-center gap-2">
            <div className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-full bg-white/90 border border-white text-xs font-bold text-[#0F2152] shadow-2xs">
              <button
                type="button"
                onClick={onBack}
                className="inline-flex items-center gap-1 hover:text-indigo-700 transition-colors"
              >
                <Home className="w-3.5 h-3.5 text-indigo-600" />
                <span>Môn học</span>
              </button>
              <ChevronRight className="w-3.5 h-3.5 text-slate-400" />
              <span className="text-indigo-700">{meta.shortLabel}</span>
            </div>

            <div className="inline-flex items-center rounded-full bg-white/80 border border-white/90 p-0.5 gap-0.5 shadow-2xs">
              {(["physics", "math", "chemistry"] as SubjectId[]).map((sub) => (
                <button
                  key={sub}
                  type="button"
                  onClick={() => onSubjectChange(sub)}
                  className={`px-2.5 py-1 rounded-full text-[11px] font-bold transition-all ${
                    subjectId === sub
                      ? "bg-gradient-to-r from-[#3B6AF7] to-[#6366F1] text-white shadow-xs"
                      : "text-slate-700 hover:text-indigo-700 hover:bg-white/80"
                  }`}
                >
                  {SUBJECT_META[sub].shortLabel}
                </button>
              ))}
            </div>

            {studyMode !== "theory" && (
              <button
                type="button"
                onClick={() => onStudyModeChange("theory")}
                className="inline-flex items-center gap-1 px-2.5 py-1 rounded-full bg-white/85 border border-indigo-100 text-[11px] font-bold text-indigo-700 hover:bg-white"
              >
                <BookOpen className="w-3 h-3" />
                Chuyển về Lý thuyết
              </button>
            )}
          </div>

          {/* Big Subject Title + Glowing Icon Badge */}
          <div className="space-y-1">
            <div className="flex items-center gap-3 flex-wrap">
              <h1 className="font-display text-3xl sm:text-[2.45rem] font-extrabold tracking-tight leading-none text-[#0F2152]">
                {meta.name}
              </h1>
              <span
                className={`w-10 h-10 rounded-2xl bg-gradient-to-br ${meta.badgeBg} flex items-center justify-center shrink-0`}
              >
                {meta.badgeIcon}
              </span>
            </div>
            <p className="text-xs sm:text-[15px] text-[#283B6B] font-semibold">
              {meta.tagline}
            </p>
          </div>

          {/* 3 Daylight Glass Stat Pills */}
          <div className="flex flex-wrap items-center gap-2.5 pt-0.5 text-xs font-bold text-[#0F2152]">
            <span className="inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-full bg-white/88 border border-white shadow-[0_4px_12px_rgba(37,99,235,0.08)]">
              <BookOpen className="w-3.5 h-3.5 text-blue-600" />
              {lessons.length} bài học
            </span>
            <span className="inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-full bg-white/88 border border-white shadow-[0_4px_12px_rgba(37,99,235,0.08)]">
              <Star className="w-3.5 h-3.5 text-amber-500 fill-amber-400" />
              {studyMode === "practice"
                ? `${totalQuizCount} câu trắc nghiệm & tự luận`
                : "Chuẩn chương trình GDPT 2018"}
            </span>
            <span className="inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-full bg-white/88 border border-white shadow-[0_4px_12px_rgba(37,99,235,0.08)]">
              <FlaskConical className="w-3.5 h-3.5 text-indigo-600" />
              {labCount} Phòng Lab tương tác
            </span>
          </div>
        </div>
      </section>

      {/* 2. FLOATING FILTER PILL BAR + SEARCH + ADD BUTTON */}
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div className="inline-flex flex-wrap items-center gap-1.5 bg-white/85 backdrop-blur-md border border-white rounded-full px-2 py-1.5 shadow-[0_6px_22px_rgba(49,62,130,0.07)]">
          {(["all", 10, 11, 12] as GradeFilter[]).map((g) => {
            const active = grade === g;
            return (
              <button
                key={String(g)}
                type="button"
                onClick={() => onGradeChange(g)}
                className={`inline-flex items-center gap-1.5 px-4 py-1.5 rounded-full text-xs font-bold transition-all ${
                  active
                    ? "bg-gradient-to-r from-[#3B6AF7] to-[#6366F1] text-white shadow-[0_6px_18px_rgba(79,70,229,0.42)]"
                    : "text-[#263560] hover:bg-indigo-50/80 hover:text-indigo-700"
                }`}
              >
                {g === "all" && <LayoutGrid className="w-3.5 h-3.5" />}
                {g === "all" ? "Tất cả lớp" : `Lớp ${g}`}
              </button>
            );
          })}

          <span className="px-3.5 py-1.5 rounded-full text-xs font-bold bg-[#EEF3FF] border border-indigo-100 text-[#2E4280]">
            Chuẩn GDPT 2018
          </span>

          {studyMode === "practice" && (
            <div className="inline-flex items-center p-0.5 rounded-full bg-indigo-50/90 border border-indigo-100 gap-0.5 ml-1">
              {DIFFICULTY_OPTIONS.map((opt) => (
                <button
                  key={opt.id}
                  type="button"
                  onClick={() => setDifficulty(opt.id)}
                  className={`px-2.5 py-1 rounded-full text-[11px] font-bold transition-all ${
                    difficulty === opt.id
                      ? "bg-gradient-to-r from-[#635BFF] to-[#7C3AED] text-white shadow-2xs"
                      : "text-slate-600 hover:text-indigo-700"
                  }`}
                >
                  {opt.label}
                </button>
              ))}
            </div>
          )}
        </div>

        <div className="flex items-center gap-2.5 flex-1 sm:flex-initial justify-end min-w-[240px]">
          <div className="relative flex-1 sm:w-64">
            <Search className="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2" />
            <input
              type="text"
              value={searchQuery}
              onChange={(e) => onSearchChange(e.target.value)}
              placeholder="Tìm trong môn học..."
              className="w-full pl-9 pr-4 py-2 rounded-full border border-white bg-white/90 text-xs sm:text-[13px] text-slate-900 shadow-[0_4px_16px_rgba(49,62,130,0.06)] focus:outline-none focus:ring-2 focus:ring-indigo-400/40"
            />
          </div>

          {studyMode === "simulation" && onOpenSandbox && (
            <button
              type="button"
              onClick={onOpenSandbox}
              className="inline-flex items-center gap-1.5 px-4 py-2 rounded-full bg-gradient-to-r from-[#0EA5E9] to-[#4F46E5] text-white text-xs font-bold shadow-[0_6px_16px_rgba(14,165,233,0.34)] hover:brightness-105 shrink-0"
            >
              <FlaskConical className="w-3.5 h-3.5" />
              Mở Lab tự do
            </button>
          )}

          {onOpenAddModal && (
            <button
              type="button"
              onClick={onOpenAddModal}
              title="Thêm bài học mới"
              className="inline-flex items-center gap-1.5 px-4 py-2 rounded-full bg-gradient-to-r from-[#635BFF] to-[#4F46E5] hover:brightness-105 text-white text-xs font-bold shadow-[0_6px_16px_rgba(99,91,255,0.38)] transition-all shrink-0"
            >
              <Plus className="w-3.5 h-3.5" />
              <span>Thêm bài</span>
            </button>
          )}
        </div>
      </div>

      {/* 3. MAIN 2-COLUMN DASHBOARD: LEFT PROGRESS & ACHIEVEMENTS (4 COLS) + RIGHT CHAPTER & LESSONS (8 COLS) */}
      {loading && lessons.length === 0 ? (
        <div className="grid lg:grid-cols-12 gap-5">
          <div className="lg:col-span-4 h-[420px] rounded-[26px] bg-white/90 border border-white animate-pulse" />
          <div className="lg:col-span-8 h-[420px] rounded-[26px] bg-white/90 border border-white animate-pulse" />
        </div>
      ) : visibleLessons.length === 0 ? (
        <div className="bg-white/95 border border-white rounded-[26px] p-10 text-center shadow-sm space-y-3">
          <p className="text-slate-700 font-semibold">
            {studyMode === "simulation"
              ? "Chưa có phòng thí nghiệm mô phỏng khớp với khối lớp đang lọc."
              : "Không tìm thấy bài học phù hợp với bộ lọc hiện tại."}
          </p>
          <div className="flex flex-wrap items-center justify-center gap-3">
            <button
              type="button"
              onClick={() => {
                onGradeChange("all");
                onBookChange("ALL");
                onSearchChange("");
              }}
              className="px-4 py-2 rounded-full bg-indigo-50 hover:bg-indigo-100 text-sm font-bold text-indigo-700"
            >
              Xem tất cả lớp &amp; sách
            </button>
          </div>
        </div>
      ) : (
        <div className="grid lg:grid-cols-12 gap-5 items-start">
          {/* LEFT 4 COLS: TIẾN ĐỘ HỌC TẬP + THÀNH TỰU NỔI BẬT + MASCOT QUOTE */}
          <aside className="lg:col-span-4 lg:sticky lg:top-20 rounded-[26px] bg-white/95 backdrop-blur-md border border-white shadow-[0_14px_34px_rgba(49,62,130,0.09)] p-5 space-y-5">
            {/* Header */}
            <div className="flex items-center gap-2">
              <span className="w-7 h-7 rounded-xl bg-indigo-50 text-indigo-600 flex items-center justify-center">
                <BarChart3 className="w-4 h-4" />
              </span>
              <h2 className="font-display font-extrabold text-base text-[#0F2152]">
                Tiến độ học tập
              </h2>
            </div>

            {/* Progress Ring + 2 Stat Tiles */}
            <div className="grid grid-cols-12 gap-3 items-center">
              <div className="col-span-6 flex items-center justify-center">
                <div className="relative w-[124px] h-[124px] flex items-center justify-center">
                  <svg className="w-full h-full -rotate-90" viewBox="0 0 112 112">
                    <defs>
                      <linearGradient id={`progRing-${subjectId}`} x1="0%" y1="0%" x2="100%" y2="100%">
                        <stop offset="0%" stopColor="#6366F1" />
                        <stop offset="55%" stopColor="#3B82F6" />
                        <stop offset="100%" stopColor="#38BDF8" />
                      </linearGradient>
                    </defs>
                    <circle
                      cx="56"
                      cy="56"
                      r={ringRadius}
                      fill="none"
                      stroke="#E6EEFF"
                      strokeWidth="10"
                    />
                    <circle
                      cx="56"
                      cy="56"
                      r={ringRadius}
                      fill="none"
                      stroke={`url(#progRing-${subjectId})`}
                      strokeWidth="10"
                      strokeLinecap="round"
                      strokeDasharray={ringCircumference}
                      strokeDashoffset={ringOffset}
                      className="transition-all duration-500"
                    />
                  </svg>
                  <div className="absolute inset-0 flex flex-col items-center justify-center text-center">
                    <span className="font-display font-extrabold text-[26px] leading-none text-[#0F2152] font-mono-num">
                      {progressPct}%
                    </span>
                    <span className="text-[11px] font-semibold text-slate-500 mt-1">
                      Hoàn thành
                    </span>
                  </div>
                </div>
              </div>

              <div className="col-span-6 space-y-2.5">
                <div className="rounded-2xl bg-[#F2F6FF] border border-indigo-100/80 px-3 py-2.5 flex items-center gap-2.5">
                  <span className="w-8 h-8 rounded-xl bg-white text-blue-600 shadow-2xs flex items-center justify-center shrink-0">
                    <BookOpen className="w-4 h-4" />
                  </span>
                  <div className="min-w-0">
                    <div className="font-display font-extrabold text-sm text-[#0F2152] font-mono-num leading-tight">
                      {completedCount} / {lessons.length}
                    </div>
                    <div className="text-[11px] font-semibold text-slate-500">Bài học</div>
                  </div>
                </div>

                <div className="rounded-2xl bg-[#F2F6FF] border border-indigo-100/80 px-3 py-2.5 flex items-center gap-2.5">
                  <span className="w-8 h-8 rounded-xl bg-white text-indigo-600 shadow-2xs flex items-center justify-center shrink-0">
                    <FlaskConical className="w-4 h-4" />
                  </span>
                  <div className="min-w-0">
                    <div className="font-display font-extrabold text-sm text-[#0F2152] font-mono-num leading-tight">
                      {completedLabCount} / {labCount}
                    </div>
                    <div className="text-[11px] font-semibold text-slate-500">Phòng lab</div>
                  </div>
                </div>
              </div>
            </div>

            {/* Thành tựu nổi bật */}
            <div className="space-y-3 pt-1">
              <div className="flex items-center justify-between gap-2">
                <div className="flex items-center gap-1.5 text-xs font-extrabold text-[#0F2152]">
                  <Star className="w-4 h-4 text-amber-500 fill-amber-400" />
                  <span>Thành tựu nổi bật</span>
                </div>
                {onOpenAchievements && (
                  <button
                    type="button"
                    onClick={onOpenAchievements}
                    className="inline-flex items-center gap-0.5 text-[11.5px] font-bold text-indigo-600 hover:text-indigo-800"
                  >
                    <span>Xem tất cả</span>
                    <ArrowRight className="w-3 h-3" />
                  </button>
                )}
              </div>

              <div className="grid grid-cols-3 gap-2">
                {[
                  {
                    label: "Học tập chăm chỉ",
                    bg: "from-amber-400 via-orange-400 to-amber-500",
                    ring: "ring-amber-200/80",
                    icon: <Trophy className="w-5 h-5 text-white drop-shadow-xs" />,
                  },
                  {
                    label: "Nhà khoa học trẻ",
                    bg: "from-indigo-500 via-blue-500 to-indigo-600",
                    ring: "ring-indigo-200/80",
                    icon: <FlaskConical className="w-5 h-5 text-white drop-shadow-xs" />,
                  },
                  {
                    label: meta.thirdBadgeLabel,
                    bg: "from-sky-400 via-blue-500 to-indigo-500",
                    ring: "ring-sky-200/80",
                    icon:
                      subjectId === "math" ? (
                        <Calculator className="w-5 h-5 text-white drop-shadow-xs" />
                      ) : subjectId === "chemistry" ? (
                        <Sparkles className="w-5 h-5 text-white drop-shadow-xs" />
                      ) : (
                        <Atom className="w-5 h-5 text-white drop-shadow-xs" />
                      ),
                  },
                ].map((badge) => (
                  <button
                    key={badge.label}
                    type="button"
                    onClick={onOpenAchievements}
                    className="group flex flex-col items-center text-center gap-1.5 p-2 rounded-2xl hover:bg-indigo-50/70 transition-colors"
                  >
                    <div
                      className={`w-11 h-11 rounded-2xl bg-gradient-to-br ${badge.bg} ring-4 ${badge.ring} flex items-center justify-center shadow-md group-hover:-translate-y-0.5 transition-transform`}
                    >
                      {badge.icon}
                    </div>
                    <span className="text-[10.5px] font-bold text-[#1E2E5C] leading-tight">
                      {badge.label}
                    </span>
                  </button>
                ))}
              </div>
            </div>

            {/* Motivational Mascot Quote Box */}
            <div className="rounded-2xl bg-gradient-to-r from-[#EBF2FF] via-[#E4EEFF] to-[#D8E7FF] border border-white/90 px-4 py-3 flex items-center justify-between gap-2 overflow-hidden relative">
              <div className="space-y-1 flex-1 min-w-0 z-10">
                <span className="font-serif text-3xl leading-none text-[#7B96E8] block -mb-2 select-none">
                  &ldquo;
                </span>
                <p className="text-xs font-bold text-[#1A2B5F] leading-relaxed">
                  {meta.quote}
                </p>
              </div>
              <img
                src="/mascot-squirrel-study.webp"
                alt="Linh vật Sagedawn"
                width={148}
                height={148}
                loading="lazy"
                decoding="async"
                className="w-[74px] h-[74px] object-contain shrink-0 rounded-xl mix-blend-multiply select-none pointer-events-none"
              />
            </div>
          </aside>

          {/* RIGHT 8 COLS: CHAPTER SWITCHER + NUMBERED LESSON LIST */}
          <div className="lg:col-span-8 space-y-4 min-w-0">
            {/* Compact Chapter Pills if > 1 chapter */}
            {chapterGroups.length > 1 && (
              <div className="flex items-center gap-1.5 flex-wrap">
                {chapterGroups.map((grp) => {
                  const isSel = selectedChapterKey !== "all" && activeGroup?.key === grp.key;
                  const pillLabel =
                    grade === "all" ? `L${grp.grade} · ${grp.shortPill}` : grp.shortPill;
                  return (
                    <button
                      key={grp.key}
                      type="button"
                      onClick={() => setSelectedChapterKey(grp.key)}
                      title={`Lớp ${grp.grade} · ${grp.title}`}
                      className={`px-3 py-1 rounded-full text-[11.5px] font-bold transition-all border ${
                        isSel
                          ? "bg-gradient-to-r from-[#3B6AF7] to-[#6366F1] text-white border-indigo-500 shadow-xs"
                          : "bg-white/90 text-[#1E2E5C] border-white hover:border-indigo-200 hover:bg-indigo-50/70"
                      }`}
                    >
                      {pillLabel}
                    </button>
                  );
                })}
                <button
                  type="button"
                  onClick={() => setSelectedChapterKey("all")}
                  className={`px-3 py-1 rounded-full text-[11.5px] font-bold transition-all border ${
                    selectedChapterKey === "all"
                      ? "bg-[#0F2152] text-white border-[#0F2152]"
                      : "bg-white/90 text-[#1E2E5C] border-white hover:border-indigo-200"
                  }`}
                >
                  Tất cả ({chapterGroups.length})
                </button>
              </div>
            )}

            {displayedGroups.map((group) => {
              const isCollapsed = selectedChapterKey === "all" && !!collapsedAllView[group.key];
              return (
                <section
                  key={group.key}
                  className="bg-white/95 backdrop-blur-md rounded-[26px] border border-white shadow-[0_14px_34px_rgba(49,62,130,0.09)] overflow-hidden"
                >
                  {/* Group Header */}
                  <div className="px-5 py-4 border-b border-indigo-100/70 flex flex-wrap items-center justify-between gap-2 sm:gap-3 bg-gradient-to-r from-[#F9FBFF] to-white">
                    <div className="flex items-center gap-2.5 min-w-0">
                      <span className="w-8 h-8 rounded-xl bg-indigo-50 text-indigo-600 flex items-center justify-center shrink-0">
                        <Layers className="w-4 h-4" />
                      </span>
                      {grade === "all" && (
                        <span className="px-2 py-0.5 rounded-full bg-indigo-50 border border-indigo-200/80 text-[10.5px] font-extrabold text-indigo-700 shrink-0">
                          Lớp {group.grade}
                        </span>
                      )}
                      <h3 className="font-display text-base sm:text-lg font-extrabold text-[#0F2152] truncate">
                        {group.title}
                      </h3>
                    </div>

                    <div className="flex items-center gap-3 shrink-0">
                      <span className="text-xs font-bold text-slate-500">
                        {group.items.length} bài học
                      </span>
                      {selectedChapterKey === "all" ? (
                        <button
                          type="button"
                          onClick={() =>
                            setCollapsedAllView((prev) => ({
                              ...prev,
                              [group.key]: !prev[group.key],
                            }))
                          }
                          className="p-1 rounded-lg hover:bg-indigo-50 text-indigo-600"
                          aria-label="Thu gọn hoặc mở rộng chương"
                        >
                          {isCollapsed ? (
                            <ChevronDown className="w-4 h-4" />
                          ) : (
                            <ChevronUp className="w-4 h-4" />
                          )}
                        </button>
                      ) : (
                        chapterGroups.length > 1 && (
                          <button
                            type="button"
                            onClick={() => setSelectedChapterKey("all")}
                            className="inline-flex items-center gap-1 text-xs font-bold text-indigo-600 hover:text-indigo-800 px-2 py-1 rounded-lg hover:bg-indigo-50"
                          >
                            <span>Xem tất cả chương</span>
                            <ArrowRight className="w-3.5 h-3.5" />
                          </button>
                        )
                      )}
                    </div>
                  </div>

                  {/* Lesson Rows */}
                  {!isCollapsed && (
                    <div className="p-3.5 sm:p-4 space-y-2.5 bg-[#F8FAFF]/60">
                      {group.items.map((lesson, idx) => {
                        const badge = getSimBadge(lesson.sim_type);
                        const menuOpen = openMenuLessonId === lesson.id;
                        return (
                          <div
                            key={lesson.id}
                            className="perf-list-item relative rounded-2xl bg-white border border-indigo-100/80 hover:border-indigo-300 px-3.5 py-3 shadow-[0_2px_10px_rgba(49,62,130,0.04)] hover:shadow-[0_8px_22px_rgba(79,70,229,0.10)] transition-all flex flex-col sm:flex-row sm:items-center justify-between gap-3"
                          >
                            {/* Left: Circular Index + Thumbnail + Title & Summary */}
                            <div
                              onClick={() =>
                                onSelectLesson(
                                  lesson.id,
                                  studyMode === "practice"
                                    ? "practice"
                                    : studyMode === "simulation"
                                      ? "lab"
                                      : "lesson",
                                  difficulty,
                                  "exercises"
                                )
                              }
                              className="flex items-center gap-3 min-w-0 cursor-pointer flex-1 group"
                            >
                              <div className="w-9 h-9 rounded-full bg-[#EEF3FF] text-[#3B5BDB] font-mono-num text-xs font-extrabold flex items-center justify-center shrink-0 group-hover:bg-indigo-600 group-hover:text-white transition-colors">
                                {String(idx + 1).padStart(2, "0")}
                              </div>

                              <div className="w-[82px] h-[52px] rounded-xl overflow-hidden border border-indigo-100 shrink-0 shadow-2xs">
                                <LessonThumbGraphic
                                  simType={lesson.sim_type}
                                  subjectId={lesson.subject_id}
                                  title={lesson.title}
                                  index={idx}
                                />
                              </div>

                              <div className="min-w-0 flex-1 space-y-0.5">
                                <div className="flex items-center gap-1.5 flex-wrap">
                                  <h4 className="font-display text-[14.5px] font-extrabold text-[#0F2152] group-hover:text-indigo-700 transition-colors line-clamp-1">
                                    {lesson.title}
                                  </h4>
                                  {badge && (
                                    <span
                                      className={`inline-flex items-center gap-1 px-2 py-0.5 rounded-full border text-[10px] font-bold shrink-0 ${
                                        badge.is3D
                                          ? "bg-[#EEF2FF] text-[#4F46E5] border-indigo-200/80"
                                          : "bg-sky-50 text-sky-700 border-sky-200/80"
                                      }`}
                                    >
                                      {badge.is3D ? (
                                        <Box className="w-2.5 h-2.5" />
                                      ) : (
                                        <Layers className="w-2.5 h-2.5" />
                                      )}
                                      {badge.label}
                                    </span>
                                  )}
                                  {studyMode === "theory" && !badge && (
                                    <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded-full border bg-teal-50/90 text-teal-700 border-teal-200/80 text-[10px] font-bold shrink-0">
                                      <ImageIcon className="w-2.5 h-2.5" />
                                      Sơ đồ trực quan
                                    </span>
                                  )}
                                  {lesson.is_completed && (
                                    <CheckCircle2 className="w-4 h-4 text-emerald-500 shrink-0" />
                                  )}
                                </div>

                                <p className="text-xs text-slate-500 line-clamp-1">
                                  {studyMode === "practice" && lesson.quiz_count > 0
                                    ? `${lesson.quiz_count} câu trắc nghiệm · ${lesson.summary}`
                                    : lesson.summary}
                                </p>
                              </div>
                            </div>

                            {/* Right Actions */}
                            <div className="flex flex-wrap items-center gap-2 shrink-0">
                              {studyMode === "theory" ? (
                                <>
                                  <button
                                    type="button"
                                    onClick={() =>
                                      onSelectLesson(lesson.id, "lesson", "all", "exercises")
                                    }
                                    className="inline-flex items-center gap-1.5 px-4 py-2 rounded-full bg-gradient-to-r from-[#5B5CF6] to-[#4F46E5] hover:brightness-105 text-white text-xs font-bold shadow-[0_6px_14px_rgba(79,70,229,0.3)] transition-all"
                                  >
                                    <Play className="w-3 h-3 fill-current" />
                                    Học bài
                                  </button>

                                  {lesson.has_lab && (
                                    <button
                                      type="button"
                                      onClick={() => onSelectLesson(lesson.id, "lab")}
                                      className="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-full bg-[#F4F6FF] hover:bg-indigo-100 border border-indigo-200/80 text-[#3B49DF] text-xs font-bold transition-colors"
                                    >
                                      <FlaskConical className="w-3.5 h-3.5 text-indigo-600" />
                                      Mở phòng
                                    </button>
                                  )}
                                </>
                              ) : studyMode === "simulation" ? (
                                <>
                                  <button
                                    type="button"
                                    onClick={() => onSelectLesson(lesson.id, "lab")}
                                    className="inline-flex items-center gap-1.5 px-4 py-2 rounded-full bg-gradient-to-r from-[#0EA5E9] to-[#4F46E5] hover:brightness-105 text-white text-xs font-bold shadow-[0_6px_14px_rgba(14,165,233,0.32)] transition-all"
                                  >
                                    <FlaskConical className="w-3.5 h-3.5" />
                                    Mở phòng
                                  </button>
                                  <button
                                    type="button"
                                    onClick={() =>
                                      onSelectLesson(lesson.id, "lesson", "all", "exercises")
                                    }
                                    className="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-full bg-[#F4F6FF] hover:bg-indigo-100 border border-indigo-200/80 text-[#3B49DF] text-xs font-bold transition-colors"
                                  >
                                    <BookOpen className="w-3.5 h-3.5" />
                                    Lý thuyết
                                  </button>
                                </>
                              ) : (
                                <>
                                  <button
                                    type="button"
                                    onClick={() =>
                                      onSelectLesson(lesson.id, "practice", difficulty, "exercises")
                                    }
                                    className="inline-flex items-center gap-1.5 px-4 py-2 rounded-full bg-gradient-to-r from-[#635BFF] to-[#7C3AED] hover:brightness-105 text-white text-xs font-bold shadow-[0_6px_14px_rgba(99,91,255,0.28)] transition-all"
                                  >
                                    <Play className="w-3 h-3 fill-current" />
                                    Làm bài tập
                                  </button>
                                  <button
                                    type="button"
                                    onClick={() =>
                                      onSelectLesson(lesson.id, "practice", "all", "quiz")
                                    }
                                    className="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-full bg-[#F4F6FF] hover:bg-indigo-100 border border-indigo-200/80 text-[#3B49DF] text-xs font-bold transition-colors"
                                  >
                                    <ClipboardCheck className="w-3.5 h-3.5" />
                                    Trắc nghiệm ({lesson.quiz_count || 10})
                                  </button>
                                </>
                              )}

                              {/* Overflow '...' menu */}
                              <div className="relative" onClick={(e) => e.stopPropagation()}>
                                <button
                                  type="button"
                                  onClick={() =>
                                    setOpenMenuLessonId((cur) =>
                                      cur === lesson.id ? null : lesson.id
                                    )
                                  }
                                  aria-label="Thêm tùy chọn bài học"
                                  className="w-8 h-8 rounded-full hover:bg-indigo-50 text-slate-400 hover:text-indigo-700 flex items-center justify-center transition-colors"
                                >
                                  <MoreHorizontal className="w-4 h-4" />
                                </button>

                                {menuOpen && (
                                  <div className="absolute right-0 bottom-full mb-1.5 z-40 w-48 rounded-2xl bg-white border border-indigo-100 shadow-xl p-1.5 text-xs font-semibold text-slate-700 space-y-0.5">
                                    <button
                                      type="button"
                                      onClick={() => {
                                        setOpenMenuLessonId(null);
                                        onSelectLesson(lesson.id, "practice", difficulty, "quiz");
                                      }}
                                      className="w-full flex items-center gap-2 px-3 py-2 rounded-xl hover:bg-indigo-50 text-left text-slate-800"
                                    >
                                      <ClipboardCheck className="w-3.5 h-3.5 text-emerald-600" />
                                      Thi Trắc nghiệm
                                    </button>
                                    <button
                                      type="button"
                                      onClick={() => {
                                        setOpenMenuLessonId(null);
                                        onSelectLesson(lesson.id, "lesson", difficulty, "exercises");
                                      }}
                                      className="w-full flex items-center gap-2 px-3 py-2 rounded-xl hover:bg-indigo-50 text-left text-slate-800"
                                    >
                                      <FileText className="w-3.5 h-3.5 text-blue-600" />
                                      Đọc Lý thuyết trọng tâm
                                    </button>
                                  </div>
                                )}
                              </div>
                            </div>
                          </div>
                        );
                      })}
                    </div>
                  )}
                </section>
              );
            })}
          </div>
        </div>
      )}
    </div>
  );
};
