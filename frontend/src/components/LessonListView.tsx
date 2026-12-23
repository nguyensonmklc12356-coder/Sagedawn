import React, { useEffect, useMemo, useState } from "react";
import {
  ArrowLeft,
  Atom,
  BookOpen,
  Box,
  Calculator,
  CheckCircle2,
  ChevronDown,
  ChevronUp,
  ClipboardCheck,
  FileText,
  Flame,
  FlaskConical,
  Image as ImageIcon,
  Layers,
  MoreHorizontal,
  Pencil,
  Play,
  Plus,
  Search,
  SlidersHorizontal,
  Star,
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
import { ChapterSpotlightEmblem, LessonThumbGraphic } from "./LessonThumbGraphic";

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
  onOpenAddModal: () => void;
  onOpenSandbox?: () => void;
  onBack: () => void;
}

const SUBJECT_META: Record<
  SubjectId,
  { name: string; tagline: string; badgeIcon: React.ReactNode; shortLabel: string; bannerImg: string }
> = {
  physics: {
    name: "Vật lý THPT",
    tagline: "Kiến thức vững vàng – Bứt phá điểm số 🚀",
    badgeIcon: <Atom className="w-5 h-5 text-white" />,
    shortLabel: "Vật lí",
    bannerImg: "/banner-daylight-physics.png",
  },
  math: {
    name: "Toán học THPT",
    tagline: "Tư duy logic – Chinh phục không gian 3D & Hàm số 🚀",
    badgeIcon: <Calculator className="w-5 h-5 text-white" />,
    shortLabel: "Toán học",
    bannerImg: "/banner-daylight-math.png",
  },
  chemistry: {
    name: "Hóa học THPT",
    tagline: "Phản ứng trực quan – Nắm trọn phương trình & thí nghiệm 🚀",
    badgeIcon: <FlaskConical className="w-5 h-5 text-white" />,
    shortLabel: "Hóa học",
    bannerImg: "/banner-daylight-chem.png",
  },
};

const BOOK_OPTIONS: { value: BookSeries; label: string }[] = [
  { value: "ALL", label: "Chuẩn GDPT 2018" },
];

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

  // 1. "Chuyên đề lựa chọn 11.1: ..." or "Chuyên đề lựa chọn: ..."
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

  // 2. "Chuyên đề lựa chọn Toán 10" (no colon)
  if (/^Chuyên đề lựa chọn\b/i.test(title)) {
    const numMatch = title.match(/([0-9]+\.[0-9]+)/);
    return {
      prefix: "Chuyên đề lựa chọn",
      mainTitle: title,
      shortPill: numMatch ? `CĐLC ${numMatch[1]}` : "CĐ lựa chọn",
    };
  }

  // 3. "Chương I: ...", "Chương I & II: ...", "Chương 1 & 2: ..."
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
      shortPill: `C.${numPart}`,
    };
  }

  // 4. "Chủ đề 1: ...", "Chủ đề 1 & 2: ...", "Chuyên đề 1: ..."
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

function getChapterQuote(title: string, subjectId: SubjectId): string {
  const lower = title.toLowerCase();
  if (lower.includes("dao động")) {
    return "Dao động là sự lặp lại một cách đều đặn theo thời gian quanh vị trí cân bằng.";
  }
  if (lower.includes("sóng")) {
    return "Sóng lan truyền dao động và năng lượng trong không gian mà không mang phần tử vật chất đi theo.";
  }
  if (lower.includes("điện trường")) {
    return "Điện trường là dạng vật chất đặc biệt bao quanh điện tích và truyền tương tác điện.";
  }
  if (lower.includes("dòng điện") || lower.includes("mạch điện")) {
    return "Dòng điện không đổi là dòng chuyển dời có hướng của các hạt mang điện với cường độ không đổi theo thời gian.";
  }
  if (subjectId === "math") {
    return "Toán học giúp mô hình hóa không gian và biến thiên hàm số một cách chính xác tuyệt đối.";
  }
  if (subjectId === "chemistry") {
    return "Quan sát biến đổi màu sắc, pH và cân bằng phản ứng là chìa khóa hiểu bản chất hóa học.";
  }
  return "Hiểu bản chất hiện tượng vật lí giúp giải quyết mọi dạng bài tập từ gốc rễ.";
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
      subtitle: string;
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
        const sub = `Lớp ${lesson.grade} · Chuẩn GDPT 2018`;
        const parts = getChapterParts(lesson.chapter);
        map.set(groupKey, groups.length);
        groups.push({
          key: groupKey,
          grade: lesson.grade,
          title: lesson.chapter,
          subtitle: sub,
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
  const totalQuizCount = useMemo(
    () => lessons.reduce((sum, l) => sum + (l.quiz_count || 0), 0),
    [lessons]
  );

  const spotlightCompleted = activeGroup
    ? activeGroup.items.filter((x) => x.is_completed).length
    : 0;
  const spotlightPct =
    activeGroup && activeGroup.items.length > 0
      ? Math.round((spotlightCompleted / activeGroup.items.length) * 100)
      : 0;

  return (
    <div className="max-w-[1320px] mx-auto px-3 sm:px-7 py-5 space-y-4 min-w-0">
      {/* SUNLIT DAYLIGHT GLASS SUBJECT HERO BANNER */}
      <section className="relative overflow-hidden rounded-[24px] bg-gradient-to-r from-[#F7FAFF] via-[#EEF5FF] to-[#E2EEFF] border border-white text-[#0F2152] shadow-[0_12px_30px_rgba(59,130,246,0.12)] px-4 sm:px-7 py-5 min-h-[218px] flex flex-col justify-center min-w-0">
        <img
          src={meta.bannerImg}
          alt={meta.name}
          style={{
            WebkitMaskImage: "linear-gradient(to right, transparent 0%, black 26%)",
            maskImage: "linear-gradient(to right, transparent 0%, black 26%)",
          }}
          className="hidden md:block absolute right-0 top-0 h-full w-auto object-contain object-right select-none pointer-events-none"
        />
        <div
          className="absolute inset-0 pointer-events-none"
          style={{
            background:
              "linear-gradient(90deg, rgba(247,250,255,0.95) 0%, rgba(241,246,255,0.80) 44%, transparent 66%)",
          }}
        />
        {/* Subtle bottom cyan-indigo energy ribbon */}
        <svg
          viewBox="0 0 1200 60"
          preserveAspectRatio="none"
          className="pointer-events-none absolute inset-x-0 bottom-0 h-12 w-full opacity-75"
          aria-hidden="true"
        >
          <defs>
            <linearGradient id="catRibbon" x1="0%" y1="0%" x2="100%" y2="0%">
              <stop offset="0%" stopColor="#6366F1" stopOpacity="0.18" />
              <stop offset="42%" stopColor="#0EA5E9" stopOpacity="0.55" />
              <stop offset="100%" stopColor="#6366F1" stopOpacity="0.12" />
            </linearGradient>
          </defs>
          <path d="M0 46 Q320 18 680 34 T1200 22" fill="none" stroke="url(#catRibbon)" strokeWidth="2" />
        </svg>

        <div className="relative z-10 flex flex-col gap-3 max-w-2xl">
          {/* Top Bar inside Hero Left Zone: Change Subject/Grade + Subject Switcher + Lý thuyết / Bài tập / Mô phỏng */}
          <div className="flex flex-wrap items-center gap-2">
            <button
              type="button"
              onClick={onBack}
              className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-full bg-white/90 hover:bg-white border border-indigo-200/80 text-xs font-bold text-[#0F2152] shadow-2xs transition-colors"
            >
              <ArrowLeft className="w-3.5 h-3.5 text-indigo-600" />
              Đổi môn / lớp
            </button>

            <div className="inline-flex items-center rounded-full bg-white/85 border border-indigo-100 p-0.5 gap-0.5 shadow-2xs">
              {(["physics", "math", "chemistry"] as SubjectId[]).map((sub) => (
                <button
                  key={sub}
                  type="button"
                  onClick={() => onSubjectChange(sub)}
                  className={`px-2.5 py-1 rounded-full text-[11px] font-bold transition-all ${subjectId === sub
                      ? "bg-[#0F2152] text-white shadow-2xs"
                      : "text-slate-700 hover:text-indigo-700 hover:bg-indigo-50/60"
                    }`}
                >
                  {SUBJECT_META[sub].shortLabel}
                </button>
              ))}
            </div>

            <div className="inline-flex flex-wrap items-center p-0.5 rounded-2xl sm:rounded-full bg-white/95 border border-indigo-100 shadow-2xs gap-0.5 max-w-full">
              <button
                type="button"
                onClick={() => onStudyModeChange("theory")}
                className={`inline-flex items-center gap-1 px-3 py-1 rounded-full text-[11.5px] font-bold transition-all ${studyMode === "theory"
                    ? "bg-gradient-to-r from-[#4F46E5] to-[#2563EB] text-white shadow-2xs"
                    : "text-slate-700 hover:bg-indigo-50"
                  }`}
              >
                <BookOpen className="w-3 h-3" />
                Lý thuyết
              </button>
              <button
                type="button"
                onClick={() => onStudyModeChange("practice")}
                className={`inline-flex items-center gap-1 px-3 py-1 rounded-full text-[11.5px] font-bold transition-all ${studyMode === "practice"
                    ? "bg-gradient-to-r from-[#635BFF] to-[#7C3AED] text-white shadow-2xs"
                    : "text-slate-700 hover:bg-indigo-50"
                  }`}
              >
                <Pencil className="w-3 h-3" />
                Bài tập
              </button>
              <button
                type="button"
                onClick={() => onStudyModeChange("simulation")}
                className={`inline-flex items-center gap-1 px-3 py-1 rounded-full text-[11.5px] font-bold transition-all ${studyMode === "simulation"
                    ? "bg-gradient-to-r from-[#0EA5E9] to-[#4F46E5] text-white shadow-2xs"
                    : "text-slate-700 hover:bg-indigo-50"
                  }`}
              >
                <FlaskConical className="w-3 h-3" />
                Mô phỏng
              </button>
            </div>
          </div>

          {/* Main Subject Title + Subtitle */}
          <div className="space-y-1 max-w-xl">
            <div className="flex items-center gap-2.5">
              <h2 className="font-display text-2xl sm:text-[2.15rem] font-extrabold tracking-tight leading-tight text-[#0F2152]">
                {meta.name}
              </h2>
              <span className="w-9 h-9 rounded-xl bg-gradient-to-br from-indigo-500 to-sky-500 flex items-center justify-center shadow-sm">
                {meta.badgeIcon}
              </span>
            </div>
            <p className="text-xs sm:text-sm text-slate-600 font-medium">{meta.tagline}</p>
          </div>

          {/* Bottom Stats Strip matching Daylight Glass */}
          <div className="flex flex-wrap items-center gap-2.5 text-xs font-bold text-[#0F2152]">
            <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-white/85 border border-indigo-100 shadow-2xs">
              <BookOpen className="w-3.5 h-3.5 text-indigo-600" />
              {lessons.length} bài học
            </span>
            <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-white/85 border border-indigo-100 shadow-2xs">
              <Star className="w-3.5 h-3.5 text-amber-500 fill-amber-400" />
              {studyMode === "practice"
                ? `${totalQuizCount} câu trắc nghiệm & tự luận`
                : "Chuẩn Chương trình GDPT 2018"}
            </span>
            <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-white/85 border border-indigo-100 shadow-2xs">
              <Flame className="w-3.5 h-3.5 text-orange-500" />
              {labCount} Phòng Lab tương tác
            </span>
          </div>
        </div>
      </section>

      {/* FLOATING FILTER CAPSULE BAR */}
      <div className="flex flex-wrap items-center justify-between gap-2.5 bg-white/75 backdrop-blur-sm border border-white rounded-2xl px-3 py-2.5 shadow-[0_6px_20px_rgba(49,62,130,0.06)]">
        <div className="flex items-center gap-1.5 flex-wrap">
          {(["all", 10, 11, 12] as GradeFilter[]).map((g) => {
            const active = grade === g;
            return (
              <button
                key={String(g)}
                type="button"
                onClick={() => onGradeChange(g)}
                className={`inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-full text-xs font-bold transition-all ${active
                    ? "bg-gradient-to-r from-[#2563EB] to-[#4F46E5] text-white shadow-[0_6px_16px_rgba(37,99,235,0.34)]"
                    : "bg-white border border-indigo-100 text-slate-700 hover:bg-indigo-50"
                  }`}
              >
                {g === "all" && <BookOpen className="w-3.5 h-3.5" />}
                {g === "all" ? "Tất cả lớp" : `Lớp ${g}`}
              </button>
            );
          })}

          <span className="h-5 w-px bg-indigo-100 mx-0.5 hidden sm:inline-block" />

          <span className="px-3 py-1.5 rounded-full text-xs font-bold bg-indigo-50 border border-indigo-200 text-indigo-700">
            {BOOK_OPTIONS[0].label}
          </span>

          {studyMode === "practice" && (
            <>
              <span className="h-5 w-px bg-indigo-100 mx-0.5 hidden sm:inline-block" />
              <div className="inline-flex flex-wrap items-center p-0.5 rounded-2xl sm:rounded-full bg-indigo-50/90 border border-indigo-100 gap-0.5 max-w-full">
                {DIFFICULTY_OPTIONS.map((opt) => (
                  <button
                    key={opt.id}
                    type="button"
                    onClick={() => setDifficulty(opt.id)}
                    className={`px-2.5 py-1 rounded-full text-[11px] font-bold transition-all ${difficulty === opt.id
                        ? "bg-gradient-to-r from-[#635BFF] to-[#7C3AED] text-white shadow-2xs"
                        : "text-slate-600 hover:text-indigo-700"
                      }`}
                  >
                    {opt.label}
                  </button>
                ))}
              </div>
            </>
          )}
        </div>

        <div className="flex flex-wrap items-center gap-2 w-full sm:w-auto sm:flex-initial justify-end sm:min-w-[240px] min-w-0">
          <div className="relative flex-1 min-w-0 sm:w-56">
            <Search className="w-3.5 h-3.5 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2" />
            <input
              type="text"
              value={searchQuery}
              onChange={(e) => onSearchChange(e.target.value)}
              placeholder="Tìm trong môn học..."
              className="w-full pl-9 pr-3 py-1.5 rounded-full border border-indigo-100 bg-white text-xs text-slate-900 focus:outline-none focus:ring-2 focus:ring-indigo-500/30 focus:border-indigo-400"
            />
          </div>
          {studyMode === "simulation" && onOpenSandbox && (
            <button
              type="button"
              onClick={onOpenSandbox}
              className="inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-full bg-gradient-to-r from-[#0EA5E9] to-[#4F46E5] text-white text-xs font-bold shadow-sm hover:brightness-105 shrink-0"
            >
              <FlaskConical className="w-3.5 h-3.5" />
              Mở Xưởng Lab tự do
            </button>
          )}
          <button
            type="button"
            onClick={onOpenAddModal}
            title="Thêm bài học mới"
            className="inline-flex items-center gap-1 px-3 py-1.5 rounded-full bg-white border border-indigo-100 hover:bg-indigo-50 text-indigo-700 text-xs font-bold shrink-0"
          >
            <Plus className="w-3.5 h-3.5" />
            <span className="hidden md:inline">Thêm bài</span>
          </button>
        </div>
      </div>

      {/* MAIN 2-COLUMN SPLIT: LEFT CHAPTER SPOTLIGHT (4 COLS) + RIGHT LESSON LIST (8 COLS) */}
      {loading && lessons.length === 0 ? (
        <div className="grid lg:grid-cols-12 gap-5">
          <div className="lg:col-span-4 h-96 rounded-[24px] bg-white border border-indigo-100 animate-pulse" />
          <div className="lg:col-span-8 h-96 rounded-[24px] bg-white border border-indigo-100 animate-pulse" />
        </div>
      ) : visibleLessons.length === 0 ? (
        <div className="bg-white/95 border border-indigo-100 rounded-[24px] p-10 text-center shadow-sm space-y-3">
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
            {studyMode === "simulation" && onOpenSandbox && (
              <button
                type="button"
                onClick={onOpenSandbox}
                className="inline-flex items-center gap-1.5 px-4 py-2 rounded-full bg-gradient-to-r from-[#0EA5E9] to-[#4F46E5] text-white text-sm font-bold shadow-sm"
              >
                <FlaskConical className="w-4 h-4" />
                Mở Xưởng Lab tự do
              </button>
            )}
          </div>
        </div>
      ) : (
        <div className="grid lg:grid-cols-12 gap-5 items-start">
          {/* LEFT 4 COLS: CHAPTER SPOTLIGHT CARD + QUICK CHAPTER SWITCHER */}
          {activeGroup && (
            <aside className="lg:col-span-4 lg:sticky lg:top-20 rounded-[24px] bg-gradient-to-b from-[#F8FAFF] via-[#F2F6FF] to-[#E8EEFF] border border-white shadow-[0_12px_32px_rgba(49,62,130,0.08)] p-5 space-y-4">
              {/* Top Grade-Book Pill + Quick Chapter Selector */}
              <div className="flex flex-col items-center gap-2.5">
                <span className="inline-flex items-center gap-1.5 px-3.5 py-1 rounded-full bg-white border border-indigo-200/80 text-xs font-bold text-indigo-800 shadow-2xs">
                  <SlidersHorizontal className="w-3 h-3 text-indigo-500" />
                  {activeGroup.subtitle}
                </span>

                {chapterGroups.length > 1 && (
                  <div className="w-full rounded-2xl bg-indigo-50/75 border border-indigo-100/90 p-2 flex flex-wrap items-center justify-center gap-1.5">
                    {chapterGroups.map((grp) => {
                      const isSel =
                        selectedChapterKey !== "all" && activeGroup.key === grp.key;
                      const pillLabel =
                        grade === "all" ? `L${grp.grade} · ${grp.shortPill}` : grp.shortPill;
                      return (
                        <button
                          key={grp.key}
                          type="button"
                          onClick={() => setSelectedChapterKey(grp.key)}
                          className={`px-2.5 py-1 rounded-full text-[11px] font-extrabold whitespace-nowrap border transition-all ${isSel
                              ? "bg-gradient-to-r from-[#2563EB] to-[#4F46E5] text-white border-indigo-600/80 shadow-[0_4px_12px_rgba(37,99,235,0.28)]"
                              : "bg-white text-[#0F2152] border-indigo-200/85 shadow-2xs hover:bg-indigo-50 hover:text-indigo-700 hover:border-indigo-300"
                            }`}
                          title={`Lớp ${grp.grade} · ${grp.title}`}
                        >
                          {pillLabel}
                        </button>
                      );
                    })}
                    <button
                      type="button"
                      onClick={() => setSelectedChapterKey("all")}
                      className={`px-2.5 py-1 rounded-full text-[11px] font-extrabold whitespace-nowrap border transition-all ${selectedChapterKey === "all"
                          ? "bg-[#0F2152] text-white border-[#0F2152] shadow-sm"
                          : "bg-white text-[#0F2152] border-indigo-200/85 shadow-2xs hover:bg-indigo-50 hover:text-indigo-700 hover:border-indigo-300"
                        }`}
                    >
                      Tất cả
                    </button>
                  </div>
                )}
              </div>

              {/* 3D Vector Topic Artwork */}
              <div className="py-1">
                <ChapterSpotlightEmblem chapterTitle={activeGroup.title} subjectId={subjectId} />
              </div>

              {/* Chapter Heading & Progress Bar */}
              <div className="text-center space-y-2">
                <div className="text-sm font-bold text-indigo-700">{activeGroup.prefix}</div>
                <h3 className="font-display text-2xl font-extrabold text-[#0F2152] leading-tight">
                  {activeGroup.mainTitle}
                </h3>

                <div className="space-y-1.5 pt-1">
                  <div className="h-2.5 w-full rounded-full bg-indigo-100 overflow-hidden p-0.5">
                    <div
                      className="h-full rounded-full bg-gradient-to-r from-[#2563EB] to-[#4F46E5] transition-all duration-300"
                      style={{ width: `${Math.max(8, spotlightPct)}%` }}
                    />
                  </div>
                  <div className="text-xs font-bold text-slate-600 font-mono-num">
                    {spotlightPct}% hoàn thành ({spotlightCompleted}/{activeGroup.items.length} bài)
                  </div>
                </div>
              </div>

              {/* Quote Inspiration Box matching mockup bottom */}
              <div className="rounded-2xl bg-white/85 border border-indigo-100/90 px-4 py-3.5 text-center shadow-2xs relative">
                <span className="text-2xl font-serif text-indigo-300 leading-none select-none block -mb-2 text-left">
                  &ldquo;
                </span>
                <p className="text-xs sm:text-[13px] italic font-medium text-indigo-950 leading-relaxed px-2">
                  {getChapterQuote(activeGroup.title, subjectId)}
                </p>
              </div>
            </aside>
          )}

          {/* RIGHT 8 COLS: NUMBERED LESSON CARDS */}
          <div className="lg:col-span-8 space-y-4 min-w-0">
            {displayedGroups.map((group) => {
              const isCollapsed = selectedChapterKey === "all" && !!collapsedAllView[group.key];
              return (
                <section
                  key={group.key}
                  className="bg-white/95 rounded-[24px] border border-white shadow-[0_12px_32px_rgba(49,62,130,0.08)] overflow-hidden"
                >
                  {/* Group Header */}
                  <div className="px-4 sm:px-5 py-3.5 border-b border-indigo-100/80 flex flex-wrap items-center justify-between gap-2 sm:gap-3 bg-gradient-to-r from-[#F7F9FF] to-white">
                    <div className="flex items-center gap-2.5 min-w-0">
                      <span className="w-7 h-7 rounded-lg bg-indigo-100 text-indigo-700 flex items-center justify-center shrink-0">
                        <Layers className="w-4 h-4" />
                      </span>
                      {grade === "all" && (
                        <span className="px-2 py-0.5 rounded-full bg-indigo-50 border border-indigo-200/80 text-[10.5px] font-extrabold text-indigo-700 shrink-0">
                          Lớp {group.grade}
                        </span>
                      )}
                      <h3 className="font-display text-base sm:text-lg font-extrabold text-slate-900 truncate">
                        {group.title}
                      </h3>
                    </div>

                    <div className="flex items-center gap-2 shrink-0">
                      <span className="text-xs font-bold text-slate-600">{group.items.length} bài học</span>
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
                            className="text-[11px] font-bold text-indigo-600 hover:text-indigo-800 px-2 py-1 rounded-lg hover:bg-indigo-50"
                          >
                            Xem tất cả chương
                          </button>
                        )
                      )}
                    </div>
                  </div>

                  {/* Lesson Rows */}
                  {!isCollapsed && (
                    <div className="p-3 sm:p-4 space-y-2.5 bg-[#F8FAFF]/65">
                      {group.items.map((lesson, idx) => {
                        const badge = getSimBadge(lesson.sim_type);
                        const menuOpen = openMenuLessonId === lesson.id;
                        return (
                          <div
                            key={lesson.id}
                            className="perf-list-item relative rounded-2xl bg-white border border-indigo-100/90 hover:border-indigo-300 px-3.5 py-3 shadow-2xs hover:shadow-md transition-[border-color,box-shadow] flex flex-col sm:flex-row sm:items-center justify-between gap-3"
                          >
                            {/* Left: Number Pill + Thumbnail + Text */}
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
                              <div className="w-8 h-8 rounded-full bg-[#EEF2FF] border border-indigo-100 text-indigo-700 font-mono-num text-xs font-extrabold flex items-center justify-center shrink-0 group-hover:bg-indigo-600 group-hover:text-white transition-colors">
                                {String(idx + 1).padStart(2, "0")}
                              </div>

                              <div className="w-[78px] h-[50px] rounded-xl overflow-hidden border border-indigo-100 shrink-0 shadow-2xs">
                                <LessonThumbGraphic
                                  simType={lesson.sim_type}
                                  subjectId={lesson.subject_id}
                                  title={lesson.title}
                                  index={idx}
                                />
                              </div>

                              <div className="min-w-0 flex-1 space-y-0.5">
                                <div className="flex items-center gap-1.5 flex-wrap">
                                  <h4 className="font-display text-[14px] sm:text-[14.5px] font-bold text-[#0F2152] group-hover:text-indigo-700 transition-colors line-clamp-1">
                                    {lesson.title}
                                  </h4>
                                  {badge && (
                                    <span
                                      className={`inline-flex items-center gap-1 px-2 py-0.5 rounded-full border text-[10px] font-bold shrink-0 ${badge.is3D
                                          ? "bg-indigo-50 text-indigo-700 border-indigo-200/90"
                                          : "bg-sky-50 text-sky-700 border-sky-200/90"
                                        }`}
                                    >
                                      {badge.is3D ? <Box className="w-2.5 h-2.5" /> : <Layers className="w-2.5 h-2.5" />}
                                      {badge.label}
                                    </span>
                                  )}
                                  {studyMode === "theory" && (lesson.subject_id === "math" || !badge) && (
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
                            <div className="flex flex-wrap items-center gap-2 shrink-0 pl-0 sm:pl-0">
                              {studyMode === "theory" ? (
                                <>
                                  <button
                                    type="button"
                                    onClick={() => onSelectLesson(lesson.id, "lesson", "all", "exercises")}
                                    className="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-full bg-gradient-to-r from-[#2563EB] to-[#4F46E5] hover:brightness-105 text-white text-xs font-bold shadow-[0_6px_14px_rgba(37,99,235,0.28)] transition-all"
                                  >
                                    <Play className="w-3 h-3 fill-current" />
                                    Học bài
                                  </button>

                                  {lesson.has_lab && (
                                    <button
                                      type="button"
                                      onClick={() => onSelectLesson(lesson.id, "lab")}
                                      className="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-full bg-[#F5F7FF] hover:bg-indigo-100 border border-indigo-200/80 text-indigo-700 text-xs font-bold transition-colors"
                                    >
                                      <FlaskConical className="w-3.5 h-3.5 text-violet-600" />
                                      Mở phòng
                                    </button>
                                  )}
                                </>
                              ) : studyMode === "simulation" ? (
                                <>
                                  <button
                                    type="button"
                                    onClick={() => onSelectLesson(lesson.id, "lab")}
                                    className="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-full bg-gradient-to-r from-[#0EA5E9] to-[#4F46E5] hover:brightness-105 text-white text-xs font-bold shadow-[0_6px_14px_rgba(14,165,233,0.32)] transition-all"
                                  >
                                    <FlaskConical className="w-3.5 h-3.5" />
                                    Mở phòng Lab
                                  </button>

                                  <button
                                    type="button"
                                    onClick={() => onSelectLesson(lesson.id, "lesson", "all", "exercises")}
                                    className="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-full bg-[#F5F7FF] hover:bg-indigo-100 border border-indigo-200/80 text-indigo-700 text-xs font-bold transition-colors"
                                  >
                                    <BookOpen className="w-3.5 h-3.5 text-indigo-600" />
                                    Lý thuyết
                                  </button>
                                </>
                              ) : (
                                <>
                                  <button
                                    type="button"
                                    onClick={() => onSelectLesson(lesson.id, "practice", difficulty, "exercises")}
                                    className="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-full bg-gradient-to-r from-[#635BFF] to-[#7C3AED] hover:brightness-105 text-white text-xs font-bold shadow-[0_6px_14px_rgba(99,91,255,0.28)] transition-all"
                                  >
                                    <Play className="w-3 h-3 fill-current" />
                                    Làm bài tập
                                  </button>

                                  <button
                                    type="button"
                                    onClick={() => onSelectLesson(lesson.id, "practice", "all", "quiz")}
                                    className="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-full bg-[#F5F7FF] hover:bg-indigo-100 border border-indigo-200/80 text-indigo-700 text-xs font-bold transition-colors"
                                  >
                                    <ClipboardCheck className="w-3.5 h-3.5 text-indigo-600" />
                                    Trắc nghiệm ({lesson.quiz_count || 10})
                                  </button>
                                </>
                              )}

                              {/* Overflow '...' menu */}
                              <div className="relative" onClick={(e) => e.stopPropagation()}>
                                <button
                                  type="button"
                                  onClick={() =>
                                    setOpenMenuLessonId((cur) => (cur === lesson.id ? null : lesson.id))
                                  }
                                  aria-label="Thêm tùy chọn bài học"
                                  className="w-8 h-8 rounded-full hover:bg-indigo-50 text-slate-500 hover:text-indigo-700 flex items-center justify-center transition-colors"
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
