import React, { useMemo, useState } from "react";
import {
  ArrowLeft,
  Atom,
  BookOpenCheck,
  Calculator,
  CheckCircle2,
  Flame,
  FlaskConical,
  Layers,
  Pencil,
  Search,
  Sparkles,
  Target,
  Trophy,
} from "lucide-react";
import {
  BookSeries,
  GradeFilter,
  LessonListItem,
  PracticeTabMode,
  StudyDifficulty,
  SubjectId,
  WorkspaceLaunchMode,
} from "../types";
import { useLanguage } from "../context/LanguageContext";

interface PracticeHubViewProps {
  subjectId: SubjectId;
  onSubjectChange: (id: SubjectId) => void;
  lessons: LessonListItem[];
  loading: boolean;
  grade: GradeFilter;
  book: BookSeries;
  searchQuery: string;
  onGradeChange: (g: GradeFilter) => void;
  onSearchChange: (q: string) => void;
  onSelectLesson: (
    lessonId: string,
    mode?: WorkspaceLaunchMode,
    difficulty?: StudyDifficulty,
    practiceTab?: PracticeTabMode
  ) => void;
  onBack: () => void;
}

const SUBJECT_TABS: { id: SubjectId; label: string; icon: React.ReactNode; grad: string }[] = [
  {
    id: "physics",
    label: "Vật lí",
    icon: <Atom className="w-4 h-4" />,
    grad: "from-[#4F46E5] to-[#0EA5E9]",
  },
  {
    id: "math",
    label: "Toán học",
    icon: <Calculator className="w-4 h-4" />,
    grad: "from-[#2563EB] to-[#6366F1]",
  },
  {
    id: "chemistry",
    label: "Hóa học",
    icon: <FlaskConical className="w-4 h-4" />,
    grad: "from-[#059669] to-[#14B8A6]",
  },
];

const DIFFICULTY_PILLS: { id: StudyDifficulty; label: string; badge: string }[] = [
  { id: "all", label: "Tất cả mức độ", badge: "bg-slate-100 text-slate-700" },
  { id: "basic", label: "Cơ bản", badge: "bg-emerald-50 text-emerald-700" },
  { id: "apply", label: "Thông hiểu / Vận dụng", badge: "bg-amber-50 text-amber-700" },
  { id: "advanced", label: "Vận dụng cao", badge: "bg-rose-50 text-rose-700" },
];

export const PracticeHubView: React.FC<PracticeHubViewProps> = ({
  subjectId,
  onSubjectChange,
  lessons,
  loading,
  grade,
  searchQuery,
  onGradeChange,
  onSearchChange,
  onSelectLesson,
  onBack,
}) => {
  const { t } = useLanguage();
  const [difficulty, setDifficulty] = useState<StudyDifficulty>("all");
  const [selectedChapter, setSelectedChapter] = useState<string>("all");
  const [statusFilter, setStatusFilter] = useState<"all" | "todo" | "done">("all");

  const chapters = useMemo(() => {
    const set = new Set<string>();
    lessons.forEach((l) => set.add(l.chapter));
    return Array.from(set);
  }, [lessons]);

  const filteredLessons = useMemo(() => {
    const q = searchQuery.trim().toLowerCase();
    return lessons.filter((l) => {
      if (selectedChapter !== "all" && l.chapter !== selectedChapter) return false;
      if (statusFilter === "done" && !l.is_completed) return false;
      if (statusFilter === "todo" && l.is_completed) return false;
      if (
        q &&
        !l.title.toLowerCase().includes(q) &&
        !l.chapter.toLowerCase().includes(q) &&
        !l.summary.toLowerCase().includes(q)
      ) {
        return false;
      }
      return true;
    });
  }, [lessons, selectedChapter, searchQuery, statusFilter]);

  const labBackedCount = useMemo(
    () => lessons.filter((l) => l.has_lab).length,
    [lessons]
  );
  const totalQuiz = useMemo(
    () => lessons.reduce((sum, l) => sum + (l.quiz_count || 0), 0),
    [lessons]
  );
  const completedCount = useMemo(
    () => lessons.filter((l) => l.is_completed).length,
    [lessons]
  );

  return (
    <div className="max-w-[1320px] mx-auto px-3 sm:px-7 py-5 sm:py-6 space-y-5 min-w-0">
      {/* Vibrant Practice Arena Header */}
      <section className="slide-card-3d rounded-3xl bg-gradient-to-br from-[#312E81] via-[#4F46E5] to-[#F59E0B] text-white p-5 sm:p-7 relative overflow-hidden">
        <div
          className="pointer-events-none absolute -right-12 -top-12 w-64 h-64 rounded-full opacity-30"
          style={{ background: "radial-gradient(circle, #FDE047 0%, transparent 70%)" }}
        />
        <div className="relative z-10 flex flex-col lg:flex-row lg:items-center justify-between gap-5">
          <div className="space-y-2.5 max-w-2xl">
            <div className="flex flex-wrap items-center gap-2">
              <button
                type="button"
                onClick={onBack}
                className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-full bg-white/15 hover:bg-white/25 border border-white/25 text-xs font-bold text-white transition-colors"
              >
                <ArrowLeft className="w-3.5 h-3.5" />
                {t("Trang chủ", "Home")}
              </button>
              <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-amber-400/20 border border-amber-300/40 text-amber-100 text-[11px] font-bold">
                <Flame className="w-3.5 h-3.5 text-amber-300" />
                {t("Đấu trường Luyện tập · 3 Định dạng GDPT 2018", "Practice Arena · 3 GDPT 2018 Formats")}
              </span>
            </div>

            <h1 className="font-display font-extrabold text-2xl sm:text-3xl tracking-tight">
              {t("Trung tâm Bài tập & Thử thách Kiến thức", "Practice Hub & Knowledge Challenges")}
            </h1>
            <p className="text-xs sm:text-sm text-indigo-100/95">
              Chọn thẳng môn, khối lớp và mức độ mong muốn để làm bài tập tự luận kèm Lab kiểm chứng hoặc luyện nhanh trắc nghiệm 3 phần (TN · Đúng/Sai · Trả lời ngắn).
            </p>
          </div>

          {/* Live Stats Mini Cards */}
          <div className="grid grid-cols-1 sm:grid-cols-3 gap-2.5 shrink-0 min-w-0">
            <div className="rounded-2xl bg-white/15 backdrop-blur-md border border-white/25 px-3.5 py-3 text-center min-w-0">
              <div className="font-mono-num text-xl sm:text-2xl font-extrabold">{totalQuiz}</div>
              <div className="text-[11px] text-indigo-100 font-semibold">Câu Trắc nghiệm</div>
            </div>
            <div className="rounded-2xl bg-white/15 backdrop-blur-md border border-white/25 px-3.5 py-3 text-center min-w-0">
              <div className="font-mono-num text-xl sm:text-2xl font-extrabold">{labBackedCount}</div>
              <div className="text-[11px] text-indigo-100 font-semibold">Bài có Lab</div>
            </div>
            <div className="rounded-2xl bg-white/15 backdrop-blur-md border border-white/25 px-3.5 py-3 text-center min-w-0">
              <div className="font-mono-num text-xl sm:text-2xl font-extrabold">
                {completedCount}/{lessons.length}
              </div>
              <div className="text-[11px] text-indigo-100 font-semibold">Bài đã xong</div>
            </div>
          </div>
        </div>
      </section>

      {/* Top Filter Bar: Subject + Grade + Difficulty + Search */}
      <section className="glass-card-3d rounded-3xl p-4 sm:p-5 space-y-3.5">
        <div className="flex flex-col lg:flex-row lg:items-center justify-between gap-3">
          {/* Subject Pills */}
          <div className="flex flex-wrap items-center gap-2">
            {SUBJECT_TABS.map((tab) => {
              const active = subjectId === tab.id;
              return (
                <button
                  key={tab.id}
                  type="button"
                  onClick={() => {
                    onSubjectChange(tab.id);
                    setSelectedChapter("all");
                  }}
                  className={`inline-flex items-center gap-1.5 px-4 py-2 rounded-xl text-xs font-extrabold transition-all ${
                    active
                      ? `btn-3d-primary bg-gradient-to-r ${tab.grad} text-white`
                      : "pill-3d-glass text-slate-700"
                  }`}
                >
                  {tab.icon}
                  {tab.label}
                </button>
              );
            })}

            <div className="h-5 w-px bg-slate-200 mx-1 hidden sm:block" />

            {/* Grade Selector */}
            {(["all", 10, 11, 12] as GradeFilter[]).map((g) => (
              <button
                key={String(g)}
                type="button"
                onClick={() => {
                  onGradeChange(g);
                  setSelectedChapter("all");
                }}
                className={`px-3 py-2 rounded-xl text-xs font-bold transition-all ${
                  grade === g
                    ? "bg-slate-900 text-white shadow-sm"
                    : "bg-white/85 hover:bg-white border border-slate-200 text-slate-700"
                }`}
              >
                {g === "all" ? "Lớp 10–12" : `Lớp ${g}`}
              </button>
            ))}

            <div className="h-5 w-px bg-slate-200 mx-1 hidden sm:block" />

            {(
              [
                { id: "all", label: "Tất cả" },
                { id: "todo", label: "Chưa xong" },
                { id: "done", label: "Đã hoàn thành" },
              ] as const
            ).map((st) => (
              <button
                key={st.id}
                type="button"
                onClick={() => setStatusFilter(st.id)}
                className={`px-3 py-2 rounded-xl text-xs font-bold transition-all ${
                  statusFilter === st.id
                    ? "bg-teal-600 text-white shadow-sm"
                    : "bg-white/85 hover:bg-white border border-slate-200 text-slate-700"
                }`}
              >
                {st.label}
              </button>
            ))}
          </div>

          {/* Search Box */}
          <div className="relative w-full lg:w-72">
            <Search className="w-4 h-4 text-indigo-500 absolute left-3 top-1/2 -translate-y-1/2 pointer-events-none z-10" />
            <input
              type="text"
              value={searchQuery}
              onChange={(e) => onSearchChange(e.target.value)}
              placeholder="Tìm bài tập theo tên bài, chương..."
              className="search-3d-glass w-full pl-9 pr-3 py-2 rounded-xl text-xs font-medium text-slate-800 placeholder:text-slate-400 focus:outline-none"
            />
          </div>
        </div>

        {/* Difficulty & Chapter Filter Row */}
        <div className="flex flex-col md:flex-row md:items-center justify-between gap-2.5 pt-2 border-t border-slate-200/70">
          <div className="flex flex-wrap items-center gap-1.5">
            <span className="text-[11px] font-bold text-slate-500 mr-1 inline-flex items-center gap-1">
              <Target className="w-3.5 h-3.5 text-amber-500" />
              Mức độ:
            </span>
            {DIFFICULTY_PILLS.map((d) => (
              <button
                key={d.id}
                type="button"
                onClick={() => setDifficulty(d.id)}
                className={`px-2.5 py-1 rounded-lg text-[11px] font-bold transition-all ${
                  difficulty === d.id
                    ? "bg-amber-500 text-white shadow-xs"
                    : "bg-white/80 hover:bg-white border border-slate-200 text-slate-600"
                }`}
              >
                {d.label}
              </button>
            ))}
          </div>

          <div className="flex items-center gap-2 w-full md:w-auto min-w-0">
            <Layers className="w-3.5 h-3.5 text-indigo-500 shrink-0" />
            <select
              aria-label="Lọc theo chương"
              value={selectedChapter}
              onChange={(e) => setSelectedChapter(e.target.value)}
              className="px-3 py-1.5 rounded-xl border border-indigo-100 bg-white text-xs font-bold text-[#0F2152] focus:outline-none focus:ring-2 focus:ring-indigo-300 w-full sm:w-auto max-w-full sm:max-w-xs min-w-0"
            >
              <option value="all">Tất cả chương ({chapters.length})</option>
              {chapters.map((ch) => (
                <option key={ch} value={ch}>
                  {ch}
                </option>
              ))}
            </select>
          </div>
        </div>
      </section>

      {/* Practice Cards Grid */}
      {loading ? (
        <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-4">
          {[1, 2, 3, 4, 5, 6].map((n) => (
            <div key={n} className="glass-card-3d h-48 rounded-2xl animate-pulse p-5" />
          ))}
        </div>
      ) : filteredLessons.length === 0 ? (
        <div className="glass-card-3d rounded-3xl p-10 text-center space-y-3">
          <Trophy className="w-10 h-10 text-amber-400 mx-auto" />
          <div className="font-display font-extrabold text-lg text-[#0F2152]">
            Không tìm thấy bài tập phù hợp
          </div>
          <p className="text-xs sm:text-sm text-slate-600">
            Thử đổi bộ lọc khối lớp, chương hoặc xóa từ khóa tìm kiếm.
          </p>
          <button
            type="button"
            onClick={() => {
              setSelectedChapter("all");
              setStatusFilter("all");
              setDifficulty("all");
              onGradeChange("all");
              onSearchChange("");
            }}
            className="btn-3d-primary px-4 py-2 rounded-full bg-gradient-to-r from-[#5B4CE6] to-[#2563EB] text-white text-xs font-bold"
          >
            Đặt lại bộ lọc
          </button>
        </div>
      ) : (
        <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-4">
          {filteredLessons.map((lesson, idx) => (
            <div
              key={lesson.id}
              className="course-card-3d rounded-2xl p-4 sm:p-5 flex flex-col justify-between gap-4 perf-list-item min-w-0"
            >
              <div className="space-y-2.5 min-w-0">
                <div className="flex items-center justify-between gap-2">
                  <span className="px-2.5 py-0.5 rounded-full bg-indigo-50 border border-indigo-200/80 text-[11px] font-bold text-indigo-700 truncate max-w-[75%]">
                    Lớp {lesson.grade} · {lesson.chapter}
                  </span>
                  {lesson.is_completed ? (
                    <span className="inline-flex items-center gap-1 text-[11px] font-bold text-emerald-700 bg-emerald-50 border border-emerald-200 px-2 py-0.5 rounded-full shrink-0">
                      <CheckCircle2 className="w-3 h-3" />
                      Đã xong
                    </span>
                  ) : (
                    <span className="font-mono-num text-[11px] font-bold text-slate-500">
                      #{String(idx + 1).padStart(2, "0")}
                    </span>
                  )}
                </div>

                <h3 className="font-display font-extrabold text-[15px] text-[#0F2152] line-clamp-2 leading-snug">
                  {lesson.title}
                </h3>

                <div className="flex flex-wrap items-center gap-2 text-[11px] font-bold">
                  <span className="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg bg-amber-50 border border-amber-200 text-amber-800">
                    <Sparkles className="w-3 h-3 text-amber-500" />
                    {lesson.quiz_count} câu · ~{Math.max(5, lesson.quiz_count * 2)} phút
                  </span>
                  <span className="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg bg-sky-50 border border-sky-200 text-sky-800">
                    <Pencil className="w-3 h-3 text-sky-600" />
                    {lesson.best_score !== null
                      ? `Điểm cao nhất: ${lesson.best_score}`
                      : "Tự luận SGK"}
                  </span>
                  {lesson.has_lab && (
                    <span className="inline-flex items-center gap-1 px-2 py-1 rounded-lg bg-violet-50 border border-violet-200 text-violet-700">
                      Có Lab
                    </span>
                  )}
                </div>
              </div>

              <div className="grid grid-cols-1 sm:grid-cols-2 gap-2 pt-2 border-t border-slate-200/70">
                <button
                  type="button"
                  onClick={() => onSelectLesson(lesson.id, "practice", difficulty, "quiz")}
                  className="btn-3d-primary py-2 px-3 rounded-xl bg-gradient-to-r from-[#5B4CE6] to-[#2563EB] text-white text-xs font-bold inline-flex items-center justify-center gap-1.5"
                >
                  <BookOpenCheck className="w-3.5 h-3.5" />
                  Trắc nghiệm
                </button>
                <button
                  type="button"
                  onClick={() => onSelectLesson(lesson.id, "practice", difficulty, "exercises")}
                  className="pill-3d-glass py-2 px-3 rounded-xl text-slate-800 text-xs font-bold inline-flex items-center justify-center gap-1.5"
                >
                  <Pencil className="w-3.5 h-3.5 text-amber-600" />
                  Tự luận
                </button>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
};
