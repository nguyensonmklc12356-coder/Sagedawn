import React, { useCallback, useEffect, useState } from "react";
import { ArrowLeft, BookOpen, Clock, History, Search, Trophy, X } from "lucide-react";
import { DeskArt } from "./DeskArt";
import { GradePicker, subjectIds, useStudyNames } from "./lesson/StudyControls";
import { MathText } from "./MathText";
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
  onExamRouteSync?: (slug: string | null, mode?: ExamMode) => void;
}

const EXAM_TYPE_LABELS: Record<ExamType, string> = {
  "15m": "15 phút",
  midterm: "Giữa kỳ",
  final: "Cuối kỳ",
  thptqg: "THPTQG 2018",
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
  const names = useStudyNames();
  const requestId = React.useRef(0);
  const [historyOpen, setHistoryOpen] = useState(false);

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
    const seq = ++requestId.current;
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
      if (seq !== requestId.current) return;
      setExams(examList);
      setAttempts(attemptList);
      setAnalytics(analyticsData);
    } catch (err) {
      if (seq === requestId.current) setErrorMsg(err instanceof Error ? err.message : "Không thể tải danh sách đề thi");
    } finally {
      if (seq === requestId.current) setLoading(false);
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
      onExamRouteSync?.(att.exam.slug, mode);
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
        onExamRouteSync?.(detail.exam.slug, detail.mode);
      }
    } catch (err) {
      setErrorMsg(err instanceof Error ? err.message : "Không thể tải bài thi");
    } finally {
      setStartingId(null);
    }
  };

  useEffect(() => {
    if (activeAttempt || activeResult) window.scrollTo(0, 0);
  }, [activeAttempt, activeResult]);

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

  return <div className="dawn-wrap study-page explore">
    <header className="explore-hero exam-hero">
      <DeskArt kind="exam"/>
      <button className="study-back" onClick={onBack}><ArrowLeft size={16}/> Trang chủ</button>
      <h1>Luyện đề <em>thi thử</em></h1>
      <GradePicker grade={gradeFilter} onGradeChange={setGradeFilter}/>
    </header>
    <div className="study-row">
      <div className="study-modes" role="group" aria-label="Chọn môn thi">
        <button aria-pressed={subjectFilter === "all"} onClick={()=>setSubjectFilter("all")}>Tất cả</button>
        {subjectIds.map(id=><button key={id} aria-pressed={subjectFilter===id} onClick={()=>setSubjectFilter(id)}>{names[id]}</button>)}
      </div>
      <div className="study-filters">
        <select aria-label="Loại đề" value={examTypeFilter} onChange={e=>setExamTypeFilter(e.target.value as ExamType | "all")}>
          <option value="all">Tất cả loại đề</option>
          {Object.entries(EXAM_TYPE_LABELS).map(([id,label])=><option key={id} value={id}>{label}</option>)}
        </select>
        <label className="study-search"><Search size={17}/><input aria-label="Tìm đề thi" placeholder="Tìm đề thi…" value={searchQuery} onChange={e=>setSearchQuery(e.target.value)}/>
          {searchQuery && <button aria-label="Xóa tìm kiếm" onClick={()=>setSearchQuery("")}><X size={16}/></button>}
        </label>
      </div>
    </div>
    {errorMsg && <p role="alert" className="text-rose-700">{errorMsg}</p>}
    <div className="exam-grid">
      <aside className="exam-side">
        <button aria-pressed={!historyOpen} onClick={()=>setHistoryOpen(false)}><BookOpen size={18}/> Ngân hàng đề <span>{loading ? "…" : exams.length}</span></button>
        <button aria-pressed={historyOpen} onClick={()=>setHistoryOpen(true)}><History size={18}/> Lịch sử thi</button>
        <button onClick={onGoToStudy}><BookOpen size={18}/> Ôn lý thuyết</button>
        {analytics && analytics.total_attempts > 0 && <section>
          <strong><Trophy size={17}/> Thành tích</strong>
          <p>Đã nộp <b>{analytics.total_attempts} đề</b></p>
          <p>Trung bình <b>{analytics.average_score.toFixed(2)}</b></p>
          <p>Cao nhất <b>{analytics.best_score.toFixed(2)}</b></p>
          {!!analytics.chapter_mastery.length && <details><summary>Kết quả theo chương</summary>
            {analytics.chapter_mastery.map(ch=><p key={ch.subject_id+ch.chapter}>{ch.chapter} <b>{ch.percent}%</b></p>)}
          </details>}
        </section>}
      </aside>
      <div className="exam-items" aria-busy={loading}>
        {loading ? <p>Đang tải đề thi…</p> : historyOpen ? <>
          <h2>Lịch sử thi gần đây</h2>
          {!attempts.length && <p>Bạn chưa làm đề nào trong nhóm môn này.</p>}
          {attempts.map(att=><article className="exam-row" key={att.attempt_id}>
            <div>
              <span>{names[att.subject_id]} {att.grade} · {att.mode === "instant_practice" ? "Luyện tập" : "Thi thử"} · {new Date(att.submitted_at || att.started_at).toLocaleString("vi-VN")}</span>
              <h3>{att.exam_title}</h3>
              {att.status === "submitted" && att.score !== null && <strong>{att.score.toFixed(2)}/{att.max_score} điểm</strong>}
            </div>
            <button className="explore-action" disabled={!!startingId} onClick={()=>void handleOpenAttempt(att.attempt_id)}>
              {att.status === "submitted" ? "Xem kết quả" : "Làm tiếp"}
            </button>
          </article>)}
        </> : !exams.length ? <div className="study-empty">Không tìm thấy đề phù hợp.
          <button className="study-link" onClick={()=>{ setSubjectFilter("all"); setGradeFilter("all"); setExamTypeFilter("all"); setSearchQuery(""); }}>Xóa bộ lọc</button>
        </div> : exams.map(ex=>{
          const inProgress = (mode: ExamMode) => attempts.some(a=>a.exam_id===ex.id && a.status==="in_progress" && (a.mode || "timed_mock") === mode);
          return <article key={ex.id} data-exam-slug={ex.slug} className="exam-row">
            <div>
              <div className="exam-meta">
                <span className={"dawn-" + ex.subject_id}>{names[ex.subject_id]} {ex.grade}</span>
                <span>{EXAM_TYPE_LABELS[ex.exam_type] || ex.exam_type}</span>
                <span><Clock size={14}/>{ex.duration_minutes} phút</span>
                <span>{ex.question_count} câu</span>
              </div>
              <h3><MathText inline text={ex.title}/></h3>
              <details><summary>Cấu trúc đề · {ex.total_points} điểm</summary>
                <p>{ex.part_counts.multiple_choice} câu nhiều lựa chọn · {ex.part_counts.true_false} câu đúng/sai · {ex.part_counts.short_answer} câu trả lời ngắn</p>
                {ex.description && <MathText text={ex.description}/>}
              </details>
              {ex.best_score !== null && <strong>Cao nhất {ex.best_score.toFixed(2)}/{ex.total_points} điểm</strong>}
            </div>
            <div className="exam-actions">
              {(["timed_mock", "instant_practice"] as const).map(mode=>{
                const resume = inProgress(mode);
                return <button className="explore-action" key={mode} disabled={!!startingId}
                  title={mode==="timed_mock" ? "Làm bài có giới hạn thời gian" : "Kiểm tra đáp án trong lúc luyện tập"}
                  onClick={()=>void handleStartExam(ex.id, false, mode)}>
                  {startingId===ex.id+":"+mode ? "Đang mở…" : mode==="timed_mock" ? resume ? "Thi tiếp" : "Thi thử" : resume ? "Luyện tiếp" : "Luyện tập"}
                </button>;
              })}
              {inProgress("timed_mock") && <button className="study-link" disabled={!!startingId} onClick={()=>void handleStartExam(ex.id, true, "timed_mock")}>Thi từ đầu</button>}
            </div>
          </article>;
        })}
      </div>
    </div>
  </div>;
};
