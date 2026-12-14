import React, { useCallback, useEffect, useState } from "react";
import {
  ArrowLeft,
  Atom,
  BarChart3,
  BookOpen,
  Calculator,
  CheckCircle2,
  Clock,
  FileCheck2,
  FlaskConical,
  History,
  Play,
  Search,
  Sparkles,
  Trophy,
} from "lucide-react";
import {
  fetchExamAnalytics,
  fetchExamAttemptDetail,
  fetchExamAttempts,
  fetchExams,
  startOrResumeExamAttempt,
} from "../api/client";
import { useAuth } from "../context/AuthContext";
import {
  ExamAnalyticsSummaryOut,
  ExamAttemptStartOut,
  ExamAttemptSummaryOut,
  ExamMode,
  ExamSubmitOut,
  ExamSummaryOut,
  ExamType,
  GradeFilter,
  SimType,
  SubjectId,
} from "../types";
import { ExamResultView } from "./ExamResultView";
import { ExamRoomView } from "./ExamRoomView";

interface ExamHubViewProps {
  initialSubject?: SubjectId | "all";
  initialGrade?: GradeFilter;
  initialExamSlug?: string | null;
  initialAttemptId?: string | null;
  onBack: () => void;
  onGoToStudy: () => void;
  onOpenLabFromExam: (
    lessonId: string | null,
    simType: SimType | null,
    preset: Record<string, unknown> | null,
    attemptId: string
  ) => void;
  onExamRouteSync?: (slug: string | null) => void;
}

const SUBJECT_TABS: { id: "all" | SubjectId; label: string; icon: React.ReactNode }[] = [
  { id: "all", label: "Tất cả môn", icon: <Sparkles className="w-3.5 h-3.5" /> },
  { id: "math", label: "Toán học", icon: <Calculator className="w-3.5 h-3.5" /> },
  { id: "physics", label: "Vật lí", icon: <Atom className="w-3.5 h-3.5" /> },
  { id: "chemistry", label: "Hóa học", icon: <FlaskConical className="w-3.5 h-3.5" /> },
];

const EXAM_TYPE_LABELS: Record<ExamType, string> = {
  "15m": "15 phút",
  midterm: "Giữa kỳ",
  final: "Cuối kỳ",
  thptqg: "THPTQG 2018",
};

const SUBJECT_META: Record<SubjectId, { label: string; badge: string }> = {
  math: { label: "Toán học", badge: "bg-blue-50 text-blue-700 border-blue-200" },
  physics: { label: "Vật lí", badge: "bg-orange-50 text-orange-700 border-orange-200" },
  chemistry: { label: "Hóa học", badge: "bg-emerald-50 text-emerald-700 border-emerald-200" },
};

export const ExamHubView: React.FC<ExamHubViewProps> = ({
  initialSubject = "all",
  initialGrade = "all",
  initialExamSlug = null,
  initialAttemptId = null,
  onBack,
  onGoToStudy,
  onOpenLabFromExam,
  onExamRouteSync,
}) => {
  const { user } = useAuth();

  const [subjectFilter, setSubjectFilter] = useState<"all" | SubjectId>(initialSubject);
  const [gradeFilter, setGradeFilter] = useState<GradeFilter>(initialGrade);
  const [examTypeFilter, setExamTypeFilter] = useState<ExamType | "all">("all");
  const [searchQuery, setSearchQuery] = useState("");

  const [exams, setExams] = useState<ExamSummaryOut[]>([]);
  const [attempts, setAttempts] = useState<ExamAttemptSummaryOut[]>([]);
  const [analytics, setAnalytics] = useState<ExamAnalyticsSummaryOut | null>(null);
  const [loading, setLoading] = useState(true);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);
  const [startingId, setStartingId] = useState<string | null>(null);

  const [activeAttempt, setActiveAttempt] = useState<ExamAttemptStartOut | null>(null);
  const [activeResult, setActiveResult] = useState<ExamSubmitOut | null>(null);

  const loadHubData = useCallback(async () => {
    setLoading(true);
    setErrorMsg(null);
    try {
      const [examList, attemptList, analyticsData] = await Promise.all([
        fetchExams({
          subject: subjectFilter,
          grade: gradeFilter,
          exam_type: examTypeFilter,
          q: searchQuery,
        }),
        fetchExamAttempts({ subject: subjectFilter, limit: 15 }).catch(() => []),
        fetchExamAnalytics().catch(() => null),
      ]);
      setExams(examList);
      setAttempts(attemptList);
      setAnalytics(analyticsData);
    } catch (err) {
      setErrorMsg(err instanceof Error ? err.message : "Không thể tải danh sách đề thi");
    } finally {
      setLoading(false);
    }
  }, [subjectFilter, gradeFilter, examTypeFilter, searchQuery]);

  useEffect(() => {
    if (!activeAttempt && !activeResult) {
      void loadHubData();
    }
  }, [loadHubData, activeAttempt, activeResult, user?.id]);

  // Restore specific attempt (e.g., returning from "Mở Lab kiểm chứng")
  useEffect(() => {
    if (!initialAttemptId) return;
    let alive = true;
    void fetchExamAttemptDetail(initialAttemptId)
      .then((detail) => {
        if (!alive) return;
        if (detail.status === "submitted") {
          setActiveAttempt(null);
          setActiveResult(detail);
        } else {
          setActiveResult(null);
          setActiveAttempt(detail);
        }
      })
      .catch(() => {
        // ignore if attempt missing
      });
    return () => {
      alive = false;
    };
  }, [initialAttemptId]);

  // Deep link /de-thi/:slug auto-launch (initialAttemptId restore takes precedence)
  const handledSlugRef = React.useRef<string | null>(null);
  useEffect(() => {
    if (!initialExamSlug) {
      handledSlugRef.current = null;
      return;
    }
    if (initialAttemptId || handledSlugRef.current === initialExamSlug) return;
    handledSlugRef.current = initialExamSlug;
    let deepLinkMode: ExamMode = "timed_mock";
    try {
      const searchParams = new URLSearchParams(window.location.search);
      if (searchParams.get("mode") === "instant_practice") {
        deepLinkMode = "instant_practice";
      }
    } catch {
      // fallback to timed_mock
    }
    void handleStartExam(initialExamSlug, false, deepLinkMode);
  }, [initialExamSlug, initialAttemptId]); // eslint-disable-line react-hooks/exhaustive-deps

  const handleStartExam = async (
    examIdOrSlug: string,
    forceNew = false,
    mode: ExamMode = "timed_mock"
  ) => {
    setStartingId(`${examIdOrSlug}:${mode}`);
    setErrorMsg(null);
    try {
      const att = await startOrResumeExamAttempt(examIdOrSlug, forceNew, mode);
      setActiveResult(null);
      setActiveAttempt(att);
      onExamRouteSync?.(att.exam.slug);
    } catch (err) {
      setErrorMsg(err instanceof Error ? err.message : "Không thể mở phòng thi");
    } finally {
      setStartingId(null);
    }
  };

  const handleOpenAttempt = async (attemptId: string) => {
    setStartingId(attemptId);
    setErrorMsg(null);
    try {
      const detail = await fetchExamAttemptDetail(attemptId);
      if (detail.status === "submitted") {
        setActiveAttempt(null);
        setActiveResult(detail);
      } else {
        setActiveResult(null);
        setActiveAttempt(detail);
      }
    } catch (err) {
      setErrorMsg(err instanceof Error ? err.message : "Không thể tải bài thi");
    } finally {
      setStartingId(null);
    }
  };

  if (activeAttempt) {
    return (
      <ExamRoomView
        attempt={activeAttempt}
        onSubmitted={(res) => {
          setActiveAttempt(null);
          setActiveResult(res);
          void loadHubData();
        }}
        onExitToHub={() => {
          setActiveAttempt(null);
          onExamRouteSync?.(null);
          void loadHubData();
        }}
        onOpenLab={onOpenLabFromExam}
      />
    );
  }

  if (activeResult) {
    return (
      <ExamResultView
        result={activeResult}
        onBackToHub={() => {
          setActiveResult(null);
          onExamRouteSync?.(null);
          void loadHubData();
        }}
        onRetryExam={(examId, mode) =>
          void handleStartExam(examId, true, mode ?? activeResult.mode)
        }
        onOpenLab={onOpenLabFromExam}
      />
    );
  }

  return (
    <div className="max-w-6xl mx-auto px-3 sm:px-7 py-5 sm:py-6 space-y-5 min-w-0">
      {/* Header & Filters */}
      <section className="glass-card-3d rounded-[24px] p-4 sm:p-6 space-y-4 min-w-0">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <button
            type="button"
            onClick={onBack}
            className="inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-full pill-3d-glass text-xs font-bold text-[#0F2152]"
          >
            <ArrowLeft className="w-3.5 h-3.5 text-indigo-600" />
            Quay lại Trang chủ
          </button>

          <div className="flex items-center gap-2 flex-wrap">
            <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-indigo-50 border border-indigo-200 text-indigo-700 text-xs font-bold">
              <FileCheck2 className="w-3.5 h-3.5" />
              {exams.length} đề thi chuẩn GDPT 2018
            </span>
            <button
              type="button"
              onClick={onGoToStudy}
              className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-white hover:bg-indigo-50 border border-slate-200 text-slate-700 text-xs font-bold"
            >
              <BookOpen className="w-3.5 h-3.5 text-indigo-600" />
              Ôn Lý thuyết
            </button>
          </div>
        </div>

        <div className="space-y-1">
          <h1 className="font-display text-2xl sm:text-3xl font-extrabold text-[#0F2152] tracking-tight">
            Luyện đề &amp; Thi thử THPTQG (GDPT 2018)
          </h1>
          <p className="text-xs sm:text-sm text-slate-600">
            Đầy đủ 3 dạng thức câu hỏi mới: Trắc nghiệm 4 lựa chọn, Đúng/Sai 4 ý (a-b-c-d) và Trả lời ngắn — kèm đồng hồ bấm giờ, giải thích KaTeX và Lab kiểm chứng.
          </p>
        </div>

        {/* Filter Controls */}
        <div className="flex flex-col gap-3 pt-1">
          <div className="flex flex-wrap items-center gap-2">
            {SUBJECT_TABS.map((tab) => {
              const active = subjectFilter === tab.id;
              return (
                <button
                  key={tab.id}
                  type="button"
                  onClick={() => setSubjectFilter(tab.id)}
                  className={`inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-full text-xs font-bold transition-all ${
                    active
                      ? "bg-gradient-to-r from-[#4F46E5] to-[#2563EB] text-white btn-3d-primary"
                      : "pill-3d-glass text-slate-700"
                  }`}
                >
                  {tab.icon}
                  {tab.label}
                </button>
              );
            })}

            <span className="h-5 w-px bg-indigo-200/80 mx-1 hidden sm:inline-block" />

            {(["all", 10, 11, 12] as GradeFilter[]).map((g) => {
              const active = gradeFilter === g;
              return (
                <button
                  key={String(g)}
                  type="button"
                  onClick={() => setGradeFilter(g)}
                  className={`px-3.5 py-1.5 rounded-full text-xs font-bold transition-all ${
                    active
                      ? "bg-gradient-to-r from-[#7C3AED] to-[#635BFF] text-white btn-3d-primary"
                      : "pill-3d-glass text-slate-700"
                  }`}
                >
                  {g === "all" ? "Tất cả lớp" : `Lớp ${g}`}
                </button>
              );
            })}
          </div>

          <div className="flex flex-wrap items-center gap-2.5">
            <div className="relative w-full sm:flex-1 sm:min-w-[210px] max-w-md min-w-0">
              <Search className="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2 pointer-events-none" />
              <input
                type="text"
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                placeholder="Tìm tên đề thi, chuyên đề..."
                className="w-full pl-9 pr-3 py-2 rounded-xl border border-indigo-100 bg-white text-xs sm:text-sm text-slate-800 focus:outline-none focus:ring-2 focus:ring-indigo-200"
              />
            </div>

            <div className="flex items-center gap-1.5 flex-wrap">
              {(["all", "thptqg", "final", "midterm", "15m"] as const).map((et) => (
                <button
                  key={et}
                  type="button"
                  onClick={() => setExamTypeFilter(et)}
                  className={`px-3 py-1.5 rounded-xl text-xs font-bold border transition-colors ${
                    examTypeFilter === et
                      ? "bg-slate-900 text-white border-slate-900"
                      : "bg-white text-slate-600 border-slate-200 hover:bg-slate-50"
                  }`}
                >
                  {et === "all" ? "Mọi loại đề" : EXAM_TYPE_LABELS[et]}
                </button>
              ))}
            </div>
          </div>
        </div>
      </section>

      {errorMsg && (
        <div className="p-3.5 rounded-2xl bg-rose-50 border border-rose-200 text-xs sm:text-sm font-medium text-rose-700">
          {errorMsg}
        </div>
      )}

      {/* Analytics Summary Banner */}
      {analytics && analytics.total_attempts > 0 && (
        <section className="grid lg:grid-cols-12 gap-4">
          <div className="lg:col-span-5 glass-card-3d rounded-2xl p-4 sm:p-5 space-y-3">
            <div className="flex items-center gap-2">
              <Trophy className="w-4 h-4 text-amber-500" />
              <h2 className="font-display font-extrabold text-sm sm:text-base text-slate-900">
                Tổng quan thành tích luyện đề
              </h2>
            </div>
            <div className="grid grid-cols-1 sm:grid-cols-3 gap-2">
              <div className="rounded-xl bg-white border border-indigo-100 p-3 text-center min-w-0">
                <div className="text-[11px] text-slate-500">Đã nộp</div>
                <div className="font-display font-extrabold text-xl text-indigo-700 font-mono-num">
                  {analytics.total_attempts}
                </div>
              </div>
              <div className="rounded-xl bg-white border border-indigo-100 p-3 text-center min-w-0">
                <div className="text-[11px] text-slate-500">Trung bình</div>
                <div className="font-display font-extrabold text-xl text-blue-700 font-mono-num">
                  {analytics.average_score.toFixed(2)}
                </div>
              </div>
              <div className="rounded-xl bg-white border border-indigo-100 p-3 text-center min-w-0">
                <div className="text-[11px] text-slate-500">Cao nhất</div>
                <div className="font-display font-extrabold text-xl text-emerald-600 font-mono-num">
                  {analytics.best_score.toFixed(2)}
                </div>
              </div>
            </div>
          </div>

          <div className="lg:col-span-7 glass-card-3d rounded-2xl p-4 sm:p-5 space-y-2.5">
            <div className="flex items-center gap-2">
              <BarChart3 className="w-4 h-4 text-indigo-600" />
              <h2 className="font-display font-extrabold text-sm sm:text-base text-slate-900">
                Độ vững kiến thức theo Chương
              </h2>
            </div>
            {analytics.chapter_mastery.length === 0 ? (
              <p className="text-xs text-slate-500">Chưa có thống kê theo chương.</p>
            ) : (
              <div className="grid sm:grid-cols-2 gap-2 max-h-32 overflow-y-auto pr-1">
                {analytics.chapter_mastery.slice(0, 6).map((ch) => (
                  <div
                    key={`${ch.subject_id}-${ch.chapter}`}
                    className="rounded-xl bg-white border border-slate-200 px-3 py-2 space-y-1"
                  >
                    <div className="flex items-center justify-between gap-2 text-[11px] font-bold">
                      <span className="truncate text-slate-800">{ch.chapter}</span>
                      <span className="font-mono-num text-indigo-700 shrink-0">{ch.percent}%</span>
                    </div>
                    <div className="w-full h-1.5 rounded-full bg-slate-100 overflow-hidden">
                      <div
                        className={`h-full rounded-full ${
                          ch.percent >= 75
                            ? "bg-emerald-500"
                            : ch.percent >= 50
                              ? "bg-amber-500"
                              : "bg-rose-500"
                        }`}
                        style={{ width: `${Math.min(100, Math.max(4, ch.percent))}%` }}
                      />
                    </div>
                  </div>
                ))}
              </div>
            )}
          </div>
        </section>
      )}

      {/* Exam Cards Grid */}
      {loading ? (
        <div className="glass-card-3d rounded-3xl p-10 text-center text-sm font-semibold text-slate-500">
          Đang tải ngân hàng đề thi chuẩn GDPT 2018...
        </div>
      ) : exams.length === 0 ? (
        <div className="glass-card-3d rounded-3xl p-10 text-center space-y-3">
          <div className="font-display font-bold text-lg text-slate-900">
            Không tìm thấy đề thi phù hợp bộ lọc
          </div>
          <p className="text-xs sm:text-sm text-slate-600">
            Thử đổi môn học, khối lớp hoặc xóa từ khóa tìm kiếm để xem toàn bộ ngân hàng đề.
          </p>
          <button
            type="button"
            onClick={() => {
              setSubjectFilter("all");
              setGradeFilter("all");
              setExamTypeFilter("all");
              setSearchQuery("");
            }}
            className="px-4 py-2 rounded-xl bg-indigo-600 text-white text-xs font-bold"
          >
            Xem tất cả đề thi
          </button>
        </div>
      ) : (
        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-4">
          {exams.map((ex) => {
            const subMeta = SUBJECT_META[ex.subject_id] || SUBJECT_META.math;
            const inProgressTimed = attempts.find(
              (a) =>
                a.exam_id === ex.id &&
                a.status === "in_progress" &&
                (a.mode || "timed_mock") === "timed_mock"
            );
            const inProgressPractice = attempts.find(
              (a) =>
                a.exam_id === ex.id &&
                a.status === "in_progress" &&
                a.mode === "instant_practice"
            );
            const isBusy =
              startingId?.startsWith(`${ex.id}:`) || startingId?.startsWith(`${ex.slug}:`);

            return (
              <div
                key={ex.id}
                data-exam-slug={ex.slug}
                className="glass-card-3d rounded-2xl p-4 sm:p-5 flex flex-col justify-between gap-4 min-w-0"
              >
                <div className="space-y-2.5 min-w-0">
                  <div className="flex items-center justify-between gap-2 flex-wrap">
                    <div className="flex items-center gap-1.5 flex-wrap">
                      <span className={`px-2.5 py-0.5 rounded-full text-[11px] font-bold border ${subMeta.badge}`}>
                        {subMeta.label} {ex.grade}
                      </span>
                      <span className="px-2 py-0.5 rounded-full bg-slate-100 border border-slate-200 text-slate-700 text-[10px] font-bold">
                        {EXAM_TYPE_LABELS[ex.exam_type] || ex.exam_type}
                      </span>
                    </div>
                    <span className="inline-flex items-center gap-1 text-[11px] font-mono-num font-bold text-slate-600">
                      <Clock className="w-3.5 h-3.5 text-indigo-500" />
                      {ex.duration_minutes} phút
                    </span>
                  </div>

                  <h3 className="font-display font-extrabold text-base text-slate-900 leading-snug">
                    {ex.title}
                  </h3>

                  {ex.description && (
                    <p className="text-xs text-slate-600 line-clamp-2 leading-relaxed">
                      {ex.description}
                    </p>
                  )}

                  {/* 3-Part Structure Chips */}
                  <div className="flex flex-wrap gap-1.5 pt-1 text-[10px] font-bold">
                    <span className="px-2 py-0.5 rounded-md bg-white border border-slate-200 text-slate-700">
                      P.I: {ex.part_counts.multiple_choice} TN
                    </span>
                    <span className="px-2 py-0.5 rounded-md bg-white border border-slate-200 text-slate-700">
                      P.II: {ex.part_counts.true_false} Đ/S
                    </span>
                    <span className="px-2 py-0.5 rounded-md bg-white border border-slate-200 text-slate-700">
                      P.III: {ex.part_counts.short_answer} TLN
                    </span>
                  </div>
                </div>

                <div className="pt-3 border-t border-indigo-100/70 space-y-2.5">
                  <div className="flex items-center justify-between gap-2 text-[11px] font-mono-num text-slate-600">
                    {ex.best_score !== null ? (
                      <span className="inline-flex items-center gap-1 text-emerald-700 font-bold">
                        <CheckCircle2 className="w-3.5 h-3.5" />
                        Cao nhất: {ex.best_score.toFixed(2)}/{ex.total_points}
                      </span>
                    ) : (
                      <span>{ex.question_count} câu · {ex.total_points} điểm</span>
                    )}

                    {(inProgressTimed || inProgressPractice) && (
                      <button
                        type="button"
                        disabled={Boolean(isBusy)}
                        onClick={() =>
                          void handleStartExam(
                            ex.id,
                            false,
                            inProgressTimed ? "timed_mock" : "instant_practice"
                          )
                        }
                        className="inline-flex items-center gap-1 px-2 py-0.5 rounded-md bg-amber-100 text-amber-900 border border-amber-300 font-sans font-bold text-[10px] hover:bg-amber-200"
                      >
                        <Play className="w-2.5 h-2.5 fill-current" />
                        Làm tiếp
                      </button>
                    )}
                  </div>

                  <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
                    <button
                      type="button"
                      disabled={Boolean(isBusy)}
                      onClick={() => void handleStartExam(ex.id, Boolean(inProgressTimed), "timed_mock")}
                      className="px-2.5 py-2 rounded-xl bg-gradient-to-r from-[#635BFF] to-[#3B82F6] text-white text-xs font-bold inline-flex items-center justify-center gap-1 btn-3d-primary disabled:opacity-50"
                    >
                      <Clock className="w-3.5 h-3.5 shrink-0" />
                      <span className="truncate">
                        {startingId === `${ex.id}:timed_mock` ? "Đang mở..." : "Thi thử bấm giờ"}
                      </span>
                    </button>

                    <button
                      type="button"
                      disabled={Boolean(isBusy)}
                      onClick={() => void handleStartExam(ex.id, false, "instant_practice")}
                      className="px-2.5 py-2 rounded-xl bg-emerald-50 hover:bg-emerald-100 border border-emerald-300 text-emerald-800 text-xs font-bold inline-flex items-center justify-center gap-1 transition-colors disabled:opacity-50"
                    >
                      <Sparkles className="w-3.5 h-3.5 shrink-0 text-emerald-600" />
                      <span className="truncate">
                        {startingId === `${ex.id}:instant_practice`
                          ? "Đang mở..."
                          : "Luyện tập tức thì"}
                      </span>
                    </button>
                  </div>
                </div>
              </div>
            );
          })}
        </div>
      )}

      {/* Attempt History */}
      {attempts.length > 0 && (
        <section className="glass-card-3d rounded-2xl p-4 sm:p-5 space-y-3">
          <div className="flex items-center gap-2">
            <History className="w-4 h-4 text-indigo-600" />
            <h2 className="font-display font-extrabold text-sm sm:text-base text-slate-900">
              Lịch sử làm bài gần đây
            </h2>
          </div>

          <div className="space-y-2">
            {attempts.slice(0, 8).map((att) => (
              <div
                key={att.attempt_id}
                className="rounded-xl bg-white border border-slate-200 px-3.5 py-2.5 flex flex-wrap items-center justify-between gap-2.5"
              >
                <div className="min-w-0 flex-1">
                  <div className="flex items-center gap-2 flex-wrap">
                    <div className="font-bold text-xs sm:text-sm text-slate-900 truncate">
                      {att.exam_title}
                    </div>
                    <span
                      className={`px-2 py-0.5 rounded-full text-[10px] font-bold border ${
                        att.mode === "instant_practice"
                          ? "bg-emerald-50 text-emerald-700 border-emerald-200"
                          : "bg-indigo-50 text-indigo-700 border-indigo-200"
                      }`}
                    >
                      {att.mode === "instant_practice" ? "Luyện tập tức thì" : "Thi thử bấm giờ"}
                    </span>
                  </div>
                  <div className="text-[11px] text-slate-500 flex items-center gap-2 flex-wrap">
                    <span>{SUBJECT_META[att.subject_id]?.label || att.subject_id} {att.grade}</span>
                    <span>·</span>
                    <span>
                      {new Date(att.submitted_at || att.started_at).toLocaleString("vi-VN")}
                    </span>
                  </div>
                </div>

                <div className="flex items-center gap-2.5 shrink-0">
                  {att.status === "submitted" && att.score !== null ? (
                    <span className="px-2.5 py-1 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-800 font-mono-num text-xs font-bold">
                      {att.score.toFixed(2)}/{att.max_score} đ
                    </span>
                  ) : (
                    <span className="px-2.5 py-1 rounded-lg bg-amber-50 border border-amber-200 text-amber-800 text-xs font-bold">
                      Đang làm dở
                    </span>
                  )}
                  <button
                    type="button"
                    onClick={() => void handleOpenAttempt(att.attempt_id)}
                    className="px-3 py-1.5 rounded-lg bg-slate-900 hover:bg-slate-800 text-white text-xs font-bold"
                  >
                    {att.status === "submitted" ? "Xem chi tiết" : "Làm tiếp"}
                  </button>
                </div>
              </div>
            ))}
          </div>
        </section>
      )}
    </div>
  );
};
