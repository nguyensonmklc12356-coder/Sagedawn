import React, { useEffect, useState } from "react";
import {
  ArrowLeft,
  BookOpen,
  ClipboardCheck,
  FlaskConical,
  Search,
  Sparkles,
} from "lucide-react";
import { searchGlobal } from "../api/client";
import { GradeFilter, SearchHitItem, SubjectId, WorkspaceLaunchMode } from "../types";
import { HighlightMatch, SIM_LABELS, SUBJECT_BADGE } from "../utils/vnSearch";

interface SearchResultsViewProps {
  initialQuery: string;
  onQueryChange: (q: string) => void;
  onSelectLesson: (lessonId: string, mode: WorkspaceLaunchMode) => void;
  onBack: () => void;
}

const MATCH_SOURCE_LABEL: Record<SearchHitItem["match_source"], string> = {
  title: "Khớp tên bài",
  simulation: "Khớp mô phỏng 2D/3D",
  chapter: "Khớp tên chương",
  summary: "Khớp tóm tắt",
  theory: "Khớp nội dung lí thuyết",
};

export const SearchResultsView: React.FC<SearchResultsViewProps> = ({
  initialQuery,
  onQueryChange,
  onSelectLesson,
  onBack,
}) => {
  const [subjectFilter, setSubjectFilter] = useState<SubjectId | "all">("all");
  const [gradeFilter, setGradeFilter] = useState<GradeFilter>("all");
  const [onlyLab, setOnlyLab] = useState(false);
  const [results, setResults] = useState<SearchHitItem[]>([]);
  const [total, setTotal] = useState(0);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    const controller = new AbortController();
    setLoading(true);
    const timer = window.setTimeout(async () => {
      try {
        const res = await searchGlobal(
          {
            q: initialQuery,
            subject: subjectFilter,
            grade: gradeFilter,
            only_lab: onlyLab,
            limit: 60,
          },
          controller.signal
        );
        setResults(res.results);
        setTotal(res.total);
      } catch (err) {
        if ((err as Error).name !== "AbortError") {
          setResults([]);
          setTotal(0);
        }
      } finally {
        if (!controller.signal.aborted) {
          setLoading(false);
        }
      }
    }, 120);

    return () => {
      window.clearTimeout(timer);
      controller.abort();
    };
  }, [initialQuery, subjectFilter, gradeFilter, onlyLab]);

  return (
    <div className="max-w-6xl mx-auto px-3 sm:px-7 py-5 sm:py-6 space-y-5 min-w-0">
      {/* Header + Filter Controls */}
      <div className="bg-white border border-indigo-100 rounded-2xl p-4 sm:p-5 shadow-sm space-y-4 min-w-0">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <div className="min-w-0">
            <button
              type="button"
              onClick={onBack}
              className="inline-flex items-center gap-1.5 text-xs font-bold text-indigo-600 hover:text-indigo-800 mb-1"
            >
              <ArrowLeft className="w-3.5 h-3.5" />
              Quay lại Trang chủ
            </button>
            <h2 className="font-display text-2xl font-extrabold text-slate-900 flex items-center gap-2">
              <Search className="w-5 h-5 text-indigo-600" />
              {initialQuery.trim()
                ? `Kết quả cho "${initialQuery.trim()}"`
                : "Khám phá toàn bộ bài học & mô phỏng"}
            </h2>
            <p className="text-xs text-slate-500 mt-0.5">
              {loading
                ? "Đang tìm kiếm..."
                : `Tìm thấy ${total} kết quả phù hợp trên toàn hệ thống Bài học & Phòng Lab`}
            </p>
          </div>

          <div className="relative w-full sm:w-80">
            <Search className="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2" />
            <input
              type="text"
              value={initialQuery}
              onChange={(e) => onQueryChange(e.target.value)}
              placeholder="Lọc thêm theo từ khóa..."
              className="w-full pl-10 pr-4 py-2 rounded-xl bg-slate-50 border border-slate-200 text-sm text-slate-900 focus:outline-none focus:bg-white focus:border-indigo-500"
            />
          </div>
        </div>

        {/* Cross-subject & grade filter bar */}
        <div className="flex flex-wrap items-center justify-between gap-3 pt-3 border-t border-slate-100">
          <div className="flex items-center gap-1.5 flex-wrap">
            {(
              [
                { id: "all", label: "Tất cả môn" },
                { id: "physics", label: "Vật Lí" },
                { id: "math", label: "Toán Học" },
                { id: "chemistry", label: "Hóa Học" },
              ] as const
            ).map((tab) => (
              <button
                key={tab.id}
                type="button"
                onClick={() => setSubjectFilter(tab.id)}
                className={`px-3 py-1.5 rounded-full text-xs font-bold transition-colors border ${
                  subjectFilter === tab.id
                    ? "bg-indigo-600 text-white border-indigo-600 shadow-xs"
                    : "bg-slate-50 text-slate-600 border-slate-200 hover:bg-indigo-50 hover:text-indigo-700"
                }`}
              >
                {tab.label}
              </button>
            ))}
          </div>

          <div className="flex items-center gap-2 flex-wrap">
            <div className="flex flex-wrap items-center bg-slate-100 rounded-2xl sm:rounded-full p-0.5 text-xs font-bold max-w-full">
              {(["all", 10, 11, 12] as GradeFilter[]).map((g) => (
                <button
                  key={String(g)}
                  type="button"
                  onClick={() => setGradeFilter(g)}
                  className={`px-2.5 py-1 rounded-full transition-colors ${
                    gradeFilter === g
                      ? "bg-white text-indigo-700 shadow-xs"
                      : "text-slate-600 hover:text-slate-900"
                  }`}
                >
                  {g === "all" ? "Tất cả" : `Lớp ${g}`}
                </button>
              ))}
            </div>

            <button
              type="button"
              onClick={() => setOnlyLab((v) => !v)}
              className={`inline-flex items-center gap-1.5 px-3 py-1.5 rounded-full text-xs font-bold border transition-colors ${
                onlyLab
                  ? "bg-amber-500 text-white border-amber-500"
                  : "bg-white text-slate-700 border-slate-200 hover:border-amber-300"
              }`}
            >
              <FlaskConical className="w-3.5 h-3.5" />
              Chỉ bài có Mô phỏng
            </button>
          </div>
        </div>
      </div>

      {/* Results Grid */}
      {results.length === 0 && !loading ? (
        <div className="bg-white border border-indigo-100 rounded-2xl p-10 text-center space-y-3 shadow-sm">
          <Sparkles className="w-8 h-8 text-indigo-400 mx-auto" />
          <div className="font-display text-lg font-bold text-slate-800">
            Chưa có bài học nào khớp bộ lọc hiện tại
          </div>
          <p className="text-xs text-slate-500 max-w-md mx-auto">
            Bạn có thể xóa bộ lọc môn/khối lớp hoặc thử tìm không dấu như &ldquo;dao dong&rdquo;, &ldquo;song am&rdquo;, &ldquo;chuan do&rdquo;, &ldquo;hinh hoc&rdquo;.
          </p>
        </div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {results.map((hit) => {
            const badge = SUBJECT_BADGE[hit.subject_id];
            const simLabel = SIM_LABELS[hit.sim_type];
            return (
              <div
                key={hit.id}
                className="perf-list-item bg-white border border-indigo-100 hover:border-indigo-300 rounded-2xl p-4 sm:p-5 shadow-sm hover:shadow-md transition-[border-color,box-shadow] duration-150 flex flex-col justify-between gap-3 min-w-0 break-words"
              >
                <div>
                  <div className="flex items-center justify-between gap-2 flex-wrap">
                    <div className="flex items-center gap-1.5 flex-wrap">
                      <span
                        className={`px-2.5 py-0.5 rounded-full text-[11px] font-bold border ${badge.pillClass}`}
                      >
                        {badge.label} {hit.grade} · GDPT 2018
                      </span>
                      {simLabel && (
                        <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold bg-amber-50 text-amber-700 border border-amber-200">
                          {simLabel}
                        </span>
                      )}
                    </div>
                    <span className="text-[11px] font-medium text-indigo-600/80">
                      {MATCH_SOURCE_LABEL[hit.match_source]}
                    </span>
                  </div>

                  <div className="text-[11px] text-slate-400 font-semibold mt-2">
                    {hit.chapter}
                  </div>
                  <h3 className="font-display text-base font-extrabold text-slate-900 mt-0.5">
                    <HighlightMatch text={hit.title} query={initialQuery} />
                  </h3>
                  {hit.snippet && (
                    <p className="text-xs text-slate-600 mt-1.5 line-clamp-2 leading-relaxed">
                      <HighlightMatch text={hit.snippet} query={initialQuery} />
                    </p>
                  )}
                </div>

                <div className="pt-3 border-t border-slate-100 flex items-center gap-2 flex-wrap">
                  <button
                    type="button"
                    onClick={() => onSelectLesson(hit.id, "lesson")}
                    className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl text-xs font-bold bg-indigo-600 hover:bg-indigo-700 text-white transition-colors"
                  >
                    <BookOpen className="w-3.5 h-3.5" />
                    Vào bài học
                  </button>
                  {hit.has_lab && (
                    <button
                      type="button"
                      onClick={() => onSelectLesson(hit.id, "lab")}
                      className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl text-xs font-bold bg-amber-50 hover:bg-amber-100 text-amber-800 border border-amber-200 transition-colors"
                    >
                      <FlaskConical className="w-3.5 h-3.5" />
                      Mô phỏng
                    </button>
                  )}
                  {hit.quiz_count > 0 && (
                    <button
                      type="button"
                      onClick={() => onSelectLesson(hit.id, "practice")}
                      className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl text-xs font-bold bg-emerald-50 hover:bg-emerald-100 text-emerald-800 border border-emerald-200 transition-colors"
                    >
                      <ClipboardCheck className="w-3.5 h-3.5" />
                      Trắc nghiệm ({hit.quiz_count})
                    </button>
                  )}
                </div>
              </div>
            );
          })}
        </div>
      )}
    </div>
  );
};
