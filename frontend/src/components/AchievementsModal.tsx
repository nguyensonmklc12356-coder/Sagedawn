import React, { useEffect, useState } from "react";
import {
  AlertTriangle,
  Award,
  BookOpen,
  CalendarCheck,
  CheckCircle2,
  Flame,
  GraduationCap,
  History,
  Lock,
  Sparkles,
  Trophy,
  X,
} from "lucide-react";
import { fetchUserDashboard } from "../api/client";
import { useAuth } from "../context/AuthContext";
import { DashboardOut, GradeFilter, SubjectId, SubjectSummary } from "../types";

interface AchievementsModalProps {
  isOpen: boolean;
  grade: GradeFilter;
  subjects: SubjectSummary[];
  initialDashboard?: DashboardOut | null;
  onClose: () => void;
  onOpenSubject: (subjectId: SubjectId, grade?: 10 | 11 | 12) => void;
  onOpenLesson?: (lessonId: string, mode?: "lesson" | "lab" | "practice") => void;
}

const SUBJECT_LABELS: Record<SubjectId, string> = {
  math: "Toán học",
  physics: "Vật lí",
  chemistry: "Hóa học",
};

function formatShortDate(iso: string | null | undefined): string {
  if (!iso) return "";
  try {
    return new Date(iso).toLocaleDateString("vi-VN", {
      day: "2-digit",
      month: "2-digit",
      year: "numeric",
    });
  } catch {
    return "";
  }
}

export const AchievementsModal: React.FC<AchievementsModalProps> = ({
  isOpen,
  grade,
  subjects,
  initialDashboard,
  onClose,
  onOpenSubject,
  onOpenLesson,
}) => {
  const { sessionVersion } = useAuth();
  const [dashboard, setDashboard] = useState<DashboardOut | null>(initialDashboard ?? null);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    if (initialDashboard) {
      setDashboard((prev) => prev ?? initialDashboard);
    }
  }, [initialDashboard]);

  useEffect(() => {
    if (!isOpen) return;
    let active = true;
    setLoading(true);
    fetchUserDashboard()
      .then((data) => {
        if (active) setDashboard(data);
      })
      .catch(() => {
        // keep fallback state
      })
      .finally(() => {
        if (active) setLoading(false);
      });
    return () => {
      active = false;
    };
  }, [isOpen, sessionVersion]);

  if (!isOpen) return null;

  const subjectProgress = dashboard?.subject_progress?.length ? dashboard.subject_progress : subjects;
  const totalDone =
    dashboard?.overview.total_completed_lessons ??
    subjectProgress.reduce((s, item) => s + item.completed_lessons, 0);
  const totalLessons =
    dashboard?.overview.total_lessons ??
    subjectProgress.reduce((s, item) => s + item.total_lessons, 0);
  const overallPct =
    dashboard?.overview.overall_progress_percent !== undefined
      ? Math.round(dashboard.overview.overall_progress_percent)
      : totalLessons > 0
      ? Math.round((totalDone / totalLessons) * 100)
      : 0;

  const streak = dashboard?.streak ?? {
    current_streak: 0,
    longest_streak: 0,
    active_days_total: 0,
    last_active_date: null,
    studied_today: false,
  };

  const overview = dashboard?.overview;
  const gradeProgress = dashboard?.grade_progress ?? [];
  const achievements = dashboard?.achievements ?? [];
  const weakChapters = dashboard?.weak_chapters ?? [];
  const recentQuizzes = dashboard?.recent_quiz_attempts ?? [];
  const recentExams = dashboard?.recent_exam_attempts ?? [];

  return (
    <div
      data-testid="achievements-modal"
      className="fixed inset-0 z-50 bg-slate-900/55 backdrop-blur-xs flex items-center justify-center p-3 sm:p-4 overflow-y-auto"
      onClick={(e) => {
        if (e.target === e.currentTarget) onClose();
      }}
    >
      <div className="w-full max-w-3xl max-h-[90vh] overflow-y-auto rounded-3xl bg-white border border-indigo-100 shadow-2xl p-4 sm:p-6 text-slate-900 space-y-5 my-auto min-w-0">
        {/* Header */}
        <div className="flex items-center justify-between gap-3">
          <div className="flex items-center gap-2.5 min-w-0">
            <div className="w-10 h-10 rounded-xl bg-amber-100 border border-amber-200 flex items-center justify-center text-amber-600 shrink-0">
              <Trophy className="w-5 h-5" />
            </div>
            <div className="min-w-0">
              <h3 className="font-display font-bold text-lg truncate">
                Thành tích &amp; Tiến độ học tập
              </h3>
              <p className="text-xs text-slate-500 truncate">
                {dashboard?.is_authenticated && dashboard.user
                  ? `Hồ sơ: ${dashboard.user.full_name} · Chuẩn GDPT 2018`
                  : `Phiên khách Sagedawn · Khối ${grade === "all" ? "10–12" : grade} · Chuẩn GDPT 2018`}
              </p>
            </div>
          </div>
          <button
            type="button"
            onClick={onClose}
            aria-label="Đóng cửa sổ thành tích"
            className="p-2 rounded-full bg-slate-100 hover:bg-slate-200 text-slate-600 shrink-0"
          >
            <X className="w-4 h-4" />
          </button>
        </div>

        {/* Streak & Overview Grid */}
        <div className="grid grid-cols-2 sm:grid-cols-4 gap-2.5">
          <div className="p-3.5 rounded-2xl bg-gradient-to-br from-orange-50 to-amber-50 border border-orange-200 min-w-0 break-words">
            <div className="flex items-center justify-between text-[11px] font-bold text-orange-700">
              <span>Chuỗi hiện tại</span>
              <Flame className="w-4 h-4 text-orange-500" />
            </div>
            <div className="font-display text-2xl font-extrabold text-slate-900 mt-1">
              {streak.current_streak} <span className="text-xs font-bold text-slate-600">ngày</span>
            </div>
            <div className="text-[11px] text-orange-700/90 mt-0.5 font-medium">
              {streak.studied_today ? "Hôm nay đã học" : "Chưa học hôm nay"}
            </div>
          </div>

          <div className="p-3.5 rounded-2xl bg-slate-50 border border-slate-200 min-w-0 break-words">
            <div className="flex items-center justify-between text-[11px] font-bold text-slate-600">
              <span>Kỷ lục chuỗi</span>
              <CalendarCheck className="w-4 h-4 text-indigo-500" />
            </div>
            <div className="font-display text-2xl font-extrabold text-slate-900 mt-1">
              {streak.longest_streak} <span className="text-xs font-bold text-slate-600">ngày</span>
            </div>
            <div className="text-[11px] text-slate-500 mt-0.5">
              Tổng {streak.active_days_total} ngày học
            </div>
          </div>

          <div className="p-3.5 rounded-2xl bg-indigo-50/70 border border-indigo-100 min-w-0 break-words">
            <div className="flex items-center justify-between text-[11px] font-bold text-indigo-700">
              <span>Hoàn thành bài</span>
              <CheckCircle2 className="w-4 h-4 text-emerald-600" />
            </div>
            <div className="font-display text-2xl font-extrabold text-indigo-800 mt-1">
              {totalDone}/{totalLessons}
            </div>
            <div className="text-[11px] text-indigo-700/80 mt-0.5 font-semibold">
              {overallPct}% toàn chương trình
            </div>
          </div>

          <div className="p-3.5 rounded-2xl bg-emerald-50/70 border border-emerald-200 min-w-0 break-words">
            <div className="flex items-center justify-between text-[11px] font-bold text-emerald-800">
              <span>Điểm TB đề thi</span>
              <GraduationCap className="w-4 h-4 text-emerald-600" />
            </div>
            <div className="font-display text-2xl font-extrabold text-emerald-900 mt-1">
              {overview && overview.average_exam_score > 0
                ? `${overview.average_exam_score}`
                : "--"}
              <span className="text-xs font-bold text-emerald-700">/10</span>
            </div>
            <div className="text-[11px] text-emerald-700 mt-0.5">
              {overview?.total_quiz_attempts ?? 0} lượt trắc nghiệm
              {overview && overview.average_quiz_percent > 0
                ? ` (${overview.average_quiz_percent}%)`
                : ""}
            </div>
          </div>
        </div>

        {/* Subject & Grade Progress */}
        <div className="grid md:grid-cols-2 gap-4">
          <div className="space-y-2.5">
            <h4 className="text-xs font-extrabold uppercase tracking-wider text-slate-500 flex items-center gap-1.5">
              <BookOpen className="w-3.5 h-3.5 text-indigo-600" />
              Tiến độ theo môn học
            </h4>
            <div className="space-y-2">
              {subjectProgress.map((sub) => (
                <button
                  key={sub.id}
                  type="button"
                  onClick={() => {
                    onClose();
                    onOpenSubject(sub.id);
                  }}
                  className="w-full text-left p-3 rounded-2xl bg-slate-50 hover:bg-indigo-50/60 border border-slate-200 transition-colors space-y-1.5"
                >
                  <div className="flex items-center justify-between text-xs font-bold">
                    <span>{sub.name}</span>
                    <span className="font-mono-num text-indigo-700">
                      {sub.completed_lessons}/{sub.total_lessons} bài ({sub.progress_percent}%)
                    </span>
                  </div>
                  <div className="w-full h-2 rounded-full bg-slate-200 overflow-hidden">
                    <div
                      className="h-full rounded-full bg-gradient-to-r from-indigo-600 to-sky-500 transition-all"
                      style={{ width: `${sub.progress_percent}%` }}
                    />
                  </div>
                </button>
              ))}
            </div>
          </div>

          <div className="space-y-2.5">
            <h4 className="text-xs font-extrabold uppercase tracking-wider text-slate-500 flex items-center gap-1.5">
              <GraduationCap className="w-3.5 h-3.5 text-indigo-600" />
              Tiến độ theo khối lớp
            </h4>
            <div className="space-y-2">
              {gradeProgress.length > 0 ? (
                gradeProgress.map((gp) => (
                  <div
                    key={gp.grade}
                    className="p-3 rounded-2xl bg-slate-50 border border-slate-200 space-y-1.5"
                  >
                    <div className="flex items-center justify-between text-xs font-bold">
                      <span>Lớp {gp.grade}</span>
                      <span className="font-mono-num text-slate-700">
                        {gp.completed_lessons}/{gp.total_lessons} bài ({gp.progress_percent}%)
                      </span>
                    </div>
                    <div className="w-full h-2 rounded-full bg-slate-200 overflow-hidden">
                      <div
                        className="h-full rounded-full bg-gradient-to-r from-violet-500 to-indigo-500 transition-all"
                        style={{ width: `${gp.progress_percent}%` }}
                      />
                    </div>
                  </div>
                ))
              ) : (
                <div className="p-4 rounded-2xl bg-slate-50 border border-slate-200 text-xs text-slate-500">
                  {loading ? "Đang tải thống kê theo khối..." : "Chưa có dữ liệu khối lớp."}
                </div>
              )}
            </div>
          </div>
        </div>

        {/* Achievement Badges */}
        <div className="space-y-2.5">
          <div className="flex items-center justify-between">
            <h4 className="text-xs font-extrabold uppercase tracking-wider text-slate-500 flex items-center gap-1.5">
              <Award className="w-3.5 h-3.5 text-amber-500" />
              Huy hiệu thành tích ({achievements.filter((a) => a.unlocked).length}/
              {achievements.length || 8})
            </h4>
            {loading && <span className="text-[11px] text-slate-400">Đang đồng bộ...</span>}
          </div>
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-2.5">
            {achievements.map((badge) => {
              const pct =
                badge.target > 0
                  ? Math.min(100, Math.round((badge.progress / badge.target) * 100))
                  : 0;
              return (
                <div
                  key={badge.id}
                  className={`p-3 rounded-2xl border transition-all flex flex-col justify-between gap-2 ${
                    badge.unlocked
                      ? "bg-gradient-to-br from-amber-50 to-emerald-50/70 border-amber-200 shadow-xs"
                      : "bg-slate-50 border-slate-200 opacity-85"
                  }`}
                >
                  <div className="flex items-start justify-between gap-2">
                    <span
                      className={`w-8 h-8 rounded-xl flex items-center justify-center shrink-0 ${
                        badge.unlocked
                          ? "bg-amber-400/20 text-amber-700"
                          : "bg-slate-200/80 text-slate-500"
                      }`}
                    >
                      {badge.unlocked ? (
                        <Sparkles className="w-4 h-4" />
                      ) : (
                        <Lock className="w-3.5 h-3.5" />
                      )}
                    </span>
                    <span
                      className={`px-2 py-0.5 rounded-full text-[10px] font-bold ${
                        badge.unlocked
                          ? "bg-emerald-100 text-emerald-700"
                          : "bg-slate-200 text-slate-600"
                      }`}
                    >
                      {badge.unlocked ? "Đã mở" : `${badge.progress}/${badge.target}`}
                    </span>
                  </div>
                  <div>
                    <div className="text-xs font-bold text-slate-900 leading-snug">
                      {badge.title}
                    </div>
                    <p className="text-[11px] text-slate-600 mt-0.5 leading-snug">
                      {badge.description}
                    </p>
                  </div>
                  <div className="w-full h-1.5 rounded-full bg-slate-200 overflow-hidden">
                    <div
                      className={`h-full rounded-full ${
                        badge.unlocked ? "bg-emerald-500" : "bg-indigo-400"
                      }`}
                      style={{ width: `${pct}%` }}
                    />
                  </div>
                </div>
              );
            })}
          </div>
        </div>

        {/* Weak Chapters & Recent History */}
        <div className="grid md:grid-cols-2 gap-4">
          <div className="space-y-2.5">
            <h4 className="text-xs font-extrabold uppercase tracking-wider text-slate-500 flex items-center gap-1.5">
              <AlertTriangle className="w-3.5 h-3.5 text-rose-500" />
              Chương cần ôn thêm (&lt; 75%)
            </h4>
            {weakChapters.length > 0 ? (
              <div className="space-y-2">
                {weakChapters.map((wc) => (
                  <div
                    key={`${wc.subject_id}-${wc.chapter}`}
                    className="p-3 rounded-2xl bg-rose-50/60 border border-rose-200 flex items-center justify-between gap-2"
                  >
                    <div className="min-w-0">
                      <div className="text-[11px] font-bold text-rose-700">
                        {wc.subject_name} · {wc.accuracy_percent}% ({wc.attempts} lượt)
                      </div>
                      <div className="text-xs font-bold text-slate-900 truncate">{wc.chapter}</div>
                    </div>
                    <button
                      type="button"
                      onClick={() => {
                        onClose();
                        onOpenSubject(wc.subject_id);
                      }}
                      className="px-2.5 py-1.5 rounded-xl bg-white hover:bg-rose-100 border border-rose-200 text-[11px] font-bold text-rose-700 shrink-0"
                    >
                      Ôn tập
                    </button>
                  </div>
                ))}
              </div>
            ) : (
              <div className="p-3.5 rounded-2xl bg-emerald-50/60 border border-emerald-200 text-xs text-emerald-800">
                Tuyệt vời! Hiện chưa có chương nào dưới 75% độ chính xác.
              </div>
            )}
          </div>

          <div className="space-y-2.5">
            <h4 className="text-xs font-extrabold uppercase tracking-wider text-slate-500 flex items-center gap-1.5">
              <History className="w-3.5 h-3.5 text-indigo-600" />
              Hoạt động Quiz &amp; Thi thử gần đây
            </h4>
            {recentExams.length === 0 && recentQuizzes.length === 0 ? (
              <div className="p-3.5 rounded-2xl bg-slate-50 border border-slate-200 text-xs text-slate-500">
                Chưa có lượt làm bài trắc nghiệm hoặc thi thử nào trong tài khoản này.
              </div>
            ) : (
              <div className="space-y-2 max-h-56 overflow-y-auto pr-1">
                {recentExams.slice(0, 4).map((ex) => (
                  <div
                    key={ex.attempt_id}
                    className="p-2.5 rounded-xl bg-indigo-50/50 border border-indigo-100 flex items-center justify-between gap-2 text-xs"
                  >
                    <div className="min-w-0">
                      <div className="font-bold text-slate-900 truncate">{ex.exam_title}</div>
                      <div className="text-[11px] text-slate-500">
                        Đề thi · {SUBJECT_LABELS[ex.subject_id]} {ex.grade} ·{" "}
                        {formatShortDate(ex.submitted_at || ex.started_at)}
                      </div>
                    </div>
                    <span className="px-2 py-1 rounded-lg bg-white border border-indigo-200 font-mono-num font-bold text-indigo-700 shrink-0">
                      {ex.score !== null ? `${ex.score}/${ex.max_score}` : "Đang làm"}
                    </span>
                  </div>
                ))}
                {recentQuizzes.slice(0, 4).map((qz) => (
                  <button
                    key={qz.id}
                    type="button"
                    onClick={() => {
                      if (onOpenLesson) {
                        onClose();
                        onOpenLesson(qz.lesson_id, "practice");
                      }
                    }}
                    className="w-full text-left p-2.5 rounded-xl bg-slate-50 hover:bg-indigo-50/50 border border-slate-200 flex items-center justify-between gap-2 text-xs transition-colors"
                  >
                    <div className="min-w-0">
                      <div className="font-bold text-slate-900 truncate">{qz.lesson_title}</div>
                      <div className="text-[11px] text-slate-500">
                        Quiz · {SUBJECT_LABELS[qz.subject_id]} {qz.grade} ·{" "}
                        {formatShortDate(qz.submitted_at)}
                      </div>
                    </div>
                    <span className="px-2 py-1 rounded-lg bg-white border border-slate-200 font-mono-num font-bold text-emerald-700 shrink-0">
                      {qz.score}/{qz.total} ({Math.round(qz.percentage)}%)
                    </span>
                  </button>
                ))}
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
};
