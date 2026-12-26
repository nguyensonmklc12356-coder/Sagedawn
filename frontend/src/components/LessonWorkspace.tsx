import React, { useCallback, useEffect, useMemo, useRef, useState } from "react";
import {
  ArrowLeft,
  BookOpen,
  CheckCircle2,
  ChevronDown,
  ChevronRight,
  ClipboardCheck,
  Columns2,
  ExternalLink,
  FileUp,
  FlaskConical,
  FolderOpen,
  Image as ImageIcon,
  Lightbulb,
  PanelLeftClose,
  PanelLeftOpen,
  Sliders,
  Sparkles,
  Star,
  StickyNote,
  Trash2,
  Type,
  Link2,
  X,
  ZoomIn,
  ZoomOut,
} from "lucide-react";
import { addLessonResource, deleteResource, resolveMediaUrl, submitQuiz } from "../api/client";
import { safeHref } from "../utils/safeUrl";
import {
  ExamQuestionType,
  ExamShortAnswerOptions,
  LessonDetail,
  PracticeTabMode,
  QuizBreakdownItem,
  QuizQuestion,
  QuizSubmitResponse,
  SgkExercise,
  WorkspaceLaunchMode,
} from "../types";
import { LabContainer } from "../labs/LabContainer";
import { splitLessonContent } from "../utils/lessonParser";
import { MathText } from "./MathText";
import { OmrShortAnswerInput } from "./OmrShortAnswerInput";
import { TrueFalseMatrixInput } from "./TrueFalseMatrixInput";

interface LessonWorkspaceProps {
  lesson: LessonDetail;
  initialViewMode?: WorkspaceLaunchMode;
  initialDifficulty?: "all" | "basic" | "apply" | "advanced";
  initialPracticeTab?: PracticeTabMode;
  initialLabParams?: Record<string, unknown> | null;
  onReturnToExam?: () => void;
  onBack: () => void;
  onLessonUpdated: (updated: LessonDetail) => void;
}

type FocusSection = "theory" | "practice" | "lab" | "resources";
type PracticeTab = "exercises" | "quiz";

type QuizDraftAnswer =
  | { choice: number }
  | { tf: (boolean | null)[] }
  | { text: string };

const TF_MULTIPLIER: Record<number, number> = { 0: 0, 1: 0.1, 2: 0.25, 3: 0.5, 4: 1.0 };

function formatQuizScore(s: number): string {
  const rounded = Number.isInteger(s) ? s : Number(s.toFixed(2));
  return String(rounded);
}

function normalizeShortNum(raw: string | null | undefined): string {
  if (!raw) return "";
  return raw.trim().replace(/,/g, ".").replace(/\s+/g, "");
}

function isQuizQuestionAnswered(q: QuizQuestion, ans?: QuizDraftAnswer): boolean {
  if (!ans) return false;
  const qType: ExamQuestionType = q.question_type || "multiple_choice";
  if (qType === "true_false") {
    return "tf" in ans && Array.isArray(ans.tf) && ans.tf.some((v) => v === true || v === false);
  }
  if (qType === "short_answer") {
    return "text" in ans && Boolean(ans.text.trim());
  }
  return "choice" in ans && typeof ans.choice === "number";
}

function gradeQuizQuestionLocal(q: QuizQuestion, ans?: QuizDraftAnswer): QuizBreakdownItem {
  const qType: ExamQuestionType = q.question_type || "multiple_choice";
  const ca = q.correct_answer || null;

  if (qType === "true_false") {
    const correctVals =
      ca && "values" in ca && Array.isArray(ca.values)
        ? ca.values.map(Boolean)
        : [false, false, false, false];
    const studentTf = ans && "tf" in ans && Array.isArray(ans.tf) ? ans.tf : [null, null, null, null];
    let matches = 0;
    for (let i = 0; i < 4; i += 1) {
      if (studentTf[i] !== null && studentTf[i] !== undefined && Boolean(studentTf[i]) === correctVals[i]) {
        matches += 1;
      }
    }
    const earned = TF_MULTIPLIER[matches] ?? 0;
    return {
      question_id: q.id,
      selected_index: null,
      correct_index: null,
      is_correct: matches === 4,
      explanation_markdown: q.explanation_markdown,
      question_type: "true_false",
      student_answer: { tf: studentTf },
      correct_answer: {
        values: [
          Boolean(correctVals[0]),
          Boolean(correctVals[1]),
          Boolean(correctVals[2]),
          Boolean(correctVals[3]),
        ],
      },
      earned_points: earned,
      max_points: 1,
    };
  }

  if (qType === "short_answer") {
    const textVal = ans && "text" in ans ? ans.text : "";
    const normRaw = normalizeShortNum(textVal);
    let isCorrect = false;
    if (normRaw && ca && "accepted" in ca) {
      const accepted = (ca.accepted || []).map((a) => normalizeShortNum(a)).filter(Boolean);
      if (accepted.includes(normRaw)) {
        isCorrect = true;
      } else if (typeof ca.numeric_value === "number") {
        const parsed = Number(normRaw);
        const tol = typeof ca.tolerance === "number" ? ca.tolerance : 0.01;
        if (Number.isFinite(parsed) && Math.abs(parsed - ca.numeric_value) <= tol) {
          isCorrect = true;
        }
      }
    }
    return {
      question_id: q.id,
      selected_index: null,
      correct_index: null,
      is_correct: isCorrect,
      explanation_markdown: q.explanation_markdown,
      question_type: "short_answer",
      student_answer: { text: textVal },
      correct_answer: ca,
      earned_points: isCorrect ? 1 : 0,
      max_points: 1,
    };
  }

  const chosen = ans && "choice" in ans ? ans.choice : null;
  const correctIdx =
    typeof q.correct_index === "number"
      ? q.correct_index
      : ca && "index" in ca
        ? ca.index
        : 0;
  const isCorrect = chosen !== null && chosen === correctIdx;
  return {
    question_id: q.id,
    selected_index: chosen,
    correct_index: correctIdx,
    is_correct: isCorrect,
    explanation_markdown: q.explanation_markdown,
    question_type: "multiple_choice",
    student_answer: chosen !== null ? { choice: chosen } : null,
    correct_answer: { index: correctIdx },
    earned_points: isCorrect ? 1 : 0,
    max_points: 1,
  };
}

function resolveSectionFromMode(mode: WorkspaceLaunchMode, hasLab: boolean): FocusSection {
  if (mode === "lab" && hasLab) return "lab";
  if (mode === "practice") return "practice";
  return "theory";
}

export const LessonWorkspace: React.FC<LessonWorkspaceProps> = ({
  lesson,
  initialViewMode = "lesson",
  initialDifficulty = "all",
  initialPracticeTab,
  initialLabParams = null,
  onReturnToExam,
  onBack,
  onLessonUpdated,
}) => {
  const [section, setSection] = useState<FocusSection>(() =>
    resolveSectionFromMode(initialViewMode, lesson.has_lab)
  );
  const [practiceTab, setPracticeTab] = useState<PracticeTab>(
    initialPracticeTab ?? (initialViewMode === "practice" ? "quiz" : "exercises")
  );
  const [splitPracticeLab, setSplitPracticeLab] = useState(false);
  const [mobileSplitPane, setMobileSplitPane] = useState<"content" | "lab">("lab");

  const [revealedHints, setRevealedHints] = useState<Record<string, boolean>>({});
  const [revealedSolutions, setRevealedSolutions] = useState<Record<string, boolean>>({});
  const [exerciseFilter, setExerciseFilter] = useState<"all" | "basic" | "apply" | "advanced">(initialDifficulty);
  const [onlyWrongQuiz, setOnlyWrongQuiz] = useState(false);
  const [activeTocSlug, setActiveTocSlug] = useState<string>("core-formulas");
  const [mobileTocOpen, setMobileTocOpen] = useState<boolean>(false);
  const [desktopTocCollapsed, setDesktopTocCollapsed] = useState<boolean>(false);
  const [readingProgress, setReadingProgress] = useState<number>(0);
  const [readerScale, setReaderScale] = useState<"normal" | "large">("normal");
  const [lightbox, setLightbox] = useState<{ src: string; caption: string } | null>(null);
  const [lightboxZoomed, setLightboxZoomed] = useState<boolean>(false);
  const theoryContentRef = useRef<HTMLDivElement | null>(null);
  const [isBookmarked, setIsBookmarked] = useState<boolean>(() => {
    try {
      const raw = localStorage.getItem("sagedawn_bookmarks");
      if (!raw) return false;
      const list = JSON.parse(raw) as string[];
      return Array.isArray(list) && list.includes(lesson.id);
    } catch {
      return false;
    }
  });
  const [personalNote, setPersonalNote] = useState<string>(() => {
    try {
      return localStorage.getItem(`sagedawn_notes_${lesson.id}`) || "";
    } catch {
      return "";
    }
  });
  const [noteSavedMsg, setNoteSavedMsg] = useState(false);

  const toggleBookmark = () => {
    try {
      const raw = localStorage.getItem("sagedawn_bookmarks");
      const list: string[] = raw ? JSON.parse(raw) : [];
      const next = list.includes(lesson.id)
        ? list.filter((id) => id !== lesson.id)
        : [lesson.id, ...list];
      localStorage.setItem("sagedawn_bookmarks", JSON.stringify(next));
      setIsBookmarked(next.includes(lesson.id));
    } catch {
      setIsBookmarked((v) => !v);
    }
  };

  const handleSaveNote = (val: string) => {
    setPersonalNote(val);
    try {
      localStorage.setItem(`sagedawn_notes_${lesson.id}`, val);
      setNoteSavedMsg(true);
      window.setTimeout(() => setNoteSavedMsg(false), 1200);
    } catch {
      // ignore
    }
  };

  // Synced parameters pushed from "Nạp số liệu vào Mô phỏng" or Exam "Mở Lab kiểm chứng"
  const [externalLabParams, setExternalLabParams] = useState<Record<string, unknown> | null>(
    initialLabParams ?? null
  );
  const [labSyncSeq, setLabSyncSeq] = useState(initialLabParams ? 1 : 0);
  const [activeExercisePrompt, setActiveExercisePrompt] = useState<SgkExercise | null>(null);

  // Quiz state
  const [selectedAnswers, setSelectedAnswers] = useState<Record<string, QuizDraftAnswer>>({});
  const [instantChecked, setInstantChecked] = useState<Record<string, QuizBreakdownItem>>({});
  const [quizResult, setQuizResult] = useState<QuizSubmitResponse | null>(null);
  const [quizSubmitting, setQuizSubmitting] = useState(false);

  // Resource form state
  const [resType, setResType] = useState<"note" | "link" | "file">("note");
  const [resTitle, setResTitle] = useState("");
  const [resContent, setResContent] = useState("");
  const [resFile, setResFile] = useState<File | null>(null);
  const [resSaving, setResSaving] = useState(false);

  useEffect(() => {
    setSection(resolveSectionFromMode(initialViewMode, lesson.has_lab));
    setPracticeTab(
      initialPracticeTab ??
      (initialDifficulty !== "all"
        ? "exercises"
        : initialViewMode === "practice"
          ? "quiz"
          : "exercises")
    );
    setSplitPracticeLab(false);
    setRevealedHints({});
    setRevealedSolutions({});
    setExerciseFilter(initialDifficulty);
    setOnlyWrongQuiz(false);
    setSelectedAnswers({});
    setInstantChecked({});
    setQuizResult(null);
    if (initialLabParams) {
      setExternalLabParams(initialLabParams);
      setLabSyncSeq((n) => Math.max(1, n + 1));
    } else {
      setExternalLabParams(null);
    }
    setActiveExercisePrompt(null);
    setActiveTocSlug("core-formulas");
    setMobileTocOpen(false);
    setReadingProgress(0);
    setLightbox(null);
  }, [lesson.id, lesson.has_lab, initialViewMode, initialDifficulty, initialPracticeTab, initialLabParams]);

  const splitData = useMemo(() => splitLessonContent(lesson), [lesson]);
  const featuredExamples = useMemo(() => lesson.exercises.slice(0, 2), [lesson.exercises]);
  const tocItems = useMemo(
    () => [
      ...(splitData.formulaHighlights.length > 0
        ? [{ id: "core-formulas", label: "Kiến thức & Công thức trọng tâm" }]
        : []),
      ...splitData.studentSections.map((sec) => {
        const slug = sec.cleanHeading
          .toLowerCase()
          .replace(/[^a-z0-9\u00C0-\u1EF9]+/g, "-")
          .replace(/^-|-$/g, "");
        return { id: `sec-${slug}`, label: sec.cleanHeading };
      }),
      ...(featuredExamples.length > 0 ? [{ id: "quick-examples", label: "Ví dụ & Vận dụng mẫu" }] : []),
    ],
    [splitData, featuredExamples.length]
  );

  useEffect(() => {
    if (tocItems.length > 0) {
      setActiveTocSlug((cur) => (tocItems.some((t) => t.id === cur) ? cur : tocItems[0].id));
    }
  }, [tocItems]);

  // Subtle reading progress bar + sticky TOC scroll spy in Theory tab
  useEffect(() => {
    if (section !== "theory" || splitPracticeLab) return;

    let rafId: number | null = null;
    const updateProgressAndToc = () => {
      rafId = null;
      const el = theoryContentRef.current;
      if (el) {
        const rect = el.getBoundingClientRect();
        const viewportH = window.innerHeight || 800;
        const totalScrollable = Math.max(1, rect.height - viewportH * 0.55);
        const scrolled = Math.max(0, 120 - rect.top);
        const pct = Math.min(100, Math.max(0, Math.round((scrolled / totalScrollable) * 100)));
        setReadingProgress(pct);
      }

      if (tocItems.length > 0) {
        let currentId = tocItems[0].id;
        for (const item of tocItems) {
          const targetEl = document.getElementById(item.id);
          if (!targetEl) continue;
          if (targetEl.getBoundingClientRect().top <= 165) {
            currentId = item.id;
          }
        }
        setActiveTocSlug((prev) => (prev === currentId ? prev : currentId));
      }
    };

    const onScroll = () => {
      if (rafId !== null) return;
      rafId = window.requestAnimationFrame(updateProgressAndToc);
    };

    updateProgressAndToc();
    window.addEventListener("scroll", onScroll, { passive: true });
    window.addEventListener("resize", onScroll, { passive: true });
    return () => {
      window.removeEventListener("scroll", onScroll);
      window.removeEventListener("resize", onScroll);
      if (rafId !== null) window.cancelAnimationFrame(rafId);
    };
  }, [section, splitPracticeLab, tocItems]);

  // Lightbox ESC key + body scroll lock
  useEffect(() => {
    if (!lightbox) return;
    setLightboxZoomed(false);
    const prevOverflow = document.body.style.overflow;
    document.body.style.overflow = "hidden";
    const onKeyDown = (ev: KeyboardEvent) => {
      if (ev.key === "Escape") {
        setLightbox(null);
      }
    };
    window.addEventListener("keydown", onKeyDown);
    return () => {
      document.body.style.overflow = prevOverflow;
      window.removeEventListener("keydown", onKeyDown);
    };
  }, [lightbox]);

  const openLightboxFromTarget = useCallback((target: EventTarget | null) => {
    if (!(target instanceof HTMLElement)) return;
    const trigger = target.closest<HTMLElement>("[data-lightbox-src]");
    if (!trigger) return;
    const src = trigger.getAttribute("data-lightbox-src");
    if (!src) return;
    const caption = trigger.getAttribute("data-lightbox-caption") || "";
    setLightbox({ src, caption });
  }, []);

  const handleTheoryClick = useCallback(
    (e: React.MouseEvent<HTMLDivElement>) => {
      openLightboxFromTarget(e.target);
    },
    [openLightboxFromTarget]
  );

  const handleTheoryKeyDown = useCallback(
    (e: React.KeyboardEvent<HTMLDivElement>) => {
      if (e.key !== "Enter" && e.key !== " ") return;
      const target = e.target;
      if (!(target instanceof HTMLElement)) return;
      if (target.closest("[data-lightbox-src]") && target.tagName !== "BUTTON") {
        e.preventDefault();
        openLightboxFromTarget(target);
      }
    },
    [openLightboxFromTarget]
  );

  const handleLaunchLabMode = (overrideParams?: Record<string, unknown>) => {
    if (overrideParams && Object.keys(overrideParams).length > 0) {
      setExternalLabParams(overrideParams);
      setLabSyncSeq((n) => n + 1);
    } else {
      setExternalLabParams(null);
    }
    setActiveExercisePrompt(null);
    setSplitPracticeLab(false);
    setSection("lab");
  };

  const handleQuizSubmit = async () => {
    setQuizSubmitting(true);
    try {
      const result = await submitQuiz(lesson.id, selectedAnswers);
      setQuizResult(result);
      onLessonUpdated({
        ...lesson,
        is_completed: result.is_completed,
        quiz_attempts: [
          {
            id: result.attempt_id,
            score: result.score,
            total: result.total,
            submitted_at: new Date().toISOString(),
          },
          ...lesson.quiz_attempts,
        ],
      });
    } catch (err) {
      alert(err instanceof Error ? err.message : "Lỗi nộp bài trắc nghiệm");
    } finally {
      setQuizSubmitting(false);
    }
  };

  const handleAddResource = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!resTitle.trim()) return;
    setResSaving(true);
    try {
      const created = await addLessonResource(lesson.id, {
        resource_type: resType,
        title: resTitle.trim(),
        content: resContent.trim(),
        file: resType === "file" ? resFile : null,
      });
      onLessonUpdated({
        ...lesson,
        resources: [created, ...lesson.resources],
      });
      setResTitle("");
      setResContent("");
      setResFile(null);
    } catch (err) {
      alert(err instanceof Error ? err.message : "Không thể lưu tài liệu");
    } finally {
      setResSaving(false);
    }
  };

  const handleDeleteResource = async (resId: string) => {
    try {
      await deleteResource(resId);
      onLessonUpdated({
        ...lesson,
        resources: lesson.resources.filter((r) => r.id !== resId),
      });
    } catch (err) {
      alert(err instanceof Error ? err.message : "Không thể xóa tài liệu");
    }
  };

  const subjectColor =
    lesson.subject_id === "math"
      ? "text-blue-600 bg-blue-50 border-blue-200"
      : lesson.subject_id === "physics"
        ? "text-orange-600 bg-orange-50 border-orange-200"
        : "text-emerald-600 bg-emerald-50 border-emerald-200";

  // ---------------------------------------------------------------------------
  // 1. LÝ THUYẾT (Clean, focused on concepts, formulas, illustrations)
  // ---------------------------------------------------------------------------
  const renderTheory = () => {
    const hasToc = tocItems.length >= 2;
    const showDesktopToc = hasToc && !desktopTocCollapsed && !splitPracticeLab;
    const theoryScaleCls =
      readerScale === "large"
        ? "text-[17px] sm:text-[18px] leading-[1.86] [&_.katex]:text-[1.06em]"
        : "text-[15px] sm:text-[15.5px] leading-[1.78]";

    return (
      <div
        onClick={handleTheoryClick}
        onKeyDown={handleTheoryKeyDown}
        className="max-w-6xl mx-auto py-1 space-y-5"
      >
        {/* Subtle Sticky Reading Progress Bar */}
        {!splitPracticeLab && (
          <div className="sticky top-0 z-20 -mx-1 px-1 pt-0.5 pb-1 bg-white/85 backdrop-blur-md rounded-b-xl">
            <div className="flex items-center justify-between gap-3 mb-1">
              <div className="flex items-center gap-2 min-w-0">
                {hasToc && desktopTocCollapsed && (
                  <button
                    type="button"
                    onClick={() => setDesktopTocCollapsed(false)}
                    className="hidden lg:inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full bg-indigo-50 hover:bg-indigo-100 border border-indigo-200/80 text-[11px] font-bold text-indigo-700 transition-colors shrink-0"
                  >
                    <PanelLeftOpen className="w-3.5 h-3.5" />
                    Hiện mục lục ({tocItems.length})
                  </button>
                )}
                <span className="text-[11px] font-semibold text-slate-500 truncate">
                  Tiến độ đọc lý thuyết
                </span>
              </div>
              <span className="text-[11px] font-mono-num font-bold text-indigo-700 shrink-0">
                {readingProgress}%
              </span>
            </div>
            <div className="h-1.5 w-full rounded-full bg-indigo-100/90 overflow-hidden">
              <div
                className="h-full rounded-full bg-gradient-to-r from-[#4F46E5] via-[#3B82F6] to-[#0EA5E9] transition-[width] duration-150 ease-out"
                style={{ width: `${readingProgress}%` }}
              />
            </div>
          </div>
        )}

        {/* Sunlit Daylight Glass Hero Banner for Theory */}
        <div className="relative rounded-[22px] overflow-hidden bg-gradient-to-br from-[#F7FAFF] via-[#EEF4FF] to-[#E2EEFF] border border-indigo-100 p-4 sm:p-6 text-[#0F2152] shadow-sm">
          <svg
            viewBox="0 0 420 180"
            className="absolute right-0 inset-y-0 h-full w-auto pointer-events-none opacity-85 hidden sm:block"
            aria-hidden="true"
          >
            <line x1="120" y1="142" x2="395" y2="142" stroke="#93C5FD" strokeOpacity="0.65" strokeWidth="1.2" />
            <line x1="255" y1="22" x2="255" y2="160" stroke="#93C5FD" strokeOpacity="0.65" strokeWidth="1.2" />
            <path d="M135 128 Q195 36 255 92 T385 52" fill="none" stroke="#3B82F6" strokeWidth="2.4" />
            <path d="M110 156 Q240 132 395 148" fill="none" stroke="#06B6D4" strokeOpacity="0.55" strokeWidth="1.6" />
            <circle cx="255" cy="92" r="4.5" fill="#06B6D4" />
          </svg>

          <div className="relative z-10 flex flex-wrap items-center justify-between gap-4 min-w-0">
            <div className="space-y-1.5 max-w-2xl min-w-0">
              <div className="inline-flex items-center gap-1.5 px-3 py-0.5 rounded-full bg-white/90 border border-indigo-200/80 text-[11px] font-bold text-indigo-700 shadow-2xs">
                <Sparkles className="w-3.5 h-3.5 text-amber-500" />
                Lý thuyết trọng tâm · {lesson.chapter}
              </div>
              <h2 className="font-display text-xl sm:text-2xl font-extrabold tracking-tight leading-snug text-[#0F2152]">
                {lesson.title}
              </h2>
              <p className="text-xs sm:text-[13px] text-slate-600 leading-relaxed line-clamp-2">
                {lesson.summary}
              </p>
            </div>

            <div className="flex items-center gap-2 shrink-0 flex-wrap">
              <button
                type="button"
                onClick={toggleBookmark}
                aria-pressed={isBookmarked}
                title={isBookmarked ? "Bỏ đánh dấu bài học" : "Đánh dấu bài học yêu thích"}
                className={`inline-flex items-center gap-1 px-3 py-2 rounded-full border text-xs font-bold shadow-2xs transition-colors ${
                  isBookmarked
                    ? "bg-amber-50 border-amber-300 text-amber-800"
                    : "bg-white hover:bg-amber-50 border-indigo-200 text-[#0F2152]"
                }`}
              >
                <Star className={`w-3.5 h-3.5 ${isBookmarked ? "fill-amber-400 text-amber-500" : "text-amber-500"}`} />
                {isBookmarked ? "Đã lưu" : "Đánh dấu"}
              </button>

              <button
                type="button"
                onClick={() => setReaderScale((s) => (s === "normal" ? "large" : "normal"))}
                title="Đổi cỡ chữ đọc bài"
                className="inline-flex items-center gap-1 px-3 py-2 rounded-full bg-white hover:bg-indigo-50 border border-indigo-200 text-[#0F2152] text-xs font-bold shadow-2xs transition-colors"
              >
                <Type className="w-3.5 h-3.5 text-indigo-600" />
                {readerScale === "large" ? "Cỡ chữ: Lớn" : "Cỡ chữ: Chuẩn"}
              </button>

              {lesson.has_lab && (
                <button
                  type="button"
                  onClick={() => handleLaunchLabMode()}
                  className="inline-flex items-center gap-1.5 px-4 py-2 rounded-full bg-orange-500 hover:bg-orange-600 text-white text-xs font-bold shadow-md transition-all"
                >
                  <FlaskConical className="w-3.5 h-3.5" />
                  Mở Lab 2D/3D
                </button>
              )}
            </div>
          </div>
        </div>

        {/* 2-Column Sagedawn Layout: Left Sticky Collapsible Section Pills + Right Reading Canvas */}
        <div className={`grid gap-6 items-start ${showDesktopToc ? "lg:grid-cols-12" : ""}`}>
          {hasToc && (
            <aside
              className={`${
                showDesktopToc
                  ? "lg:col-span-4 xl:col-span-3 lg:sticky lg:top-16 lg:max-h-[calc(100vh-88px)] lg:flex lg:flex-col"
                  : "lg:hidden"
              } rounded-2xl bg-[#F5F7FF] border border-indigo-100 p-3 space-y-2.5 shadow-2xs min-w-0`}
            >
              <button
                type="button"
                aria-expanded={mobileTocOpen}
                onClick={() => setMobileTocOpen((v) => !v)}
                className="lg:hidden w-full flex items-center justify-between gap-2 px-2 py-1.5 rounded-xl text-left text-xs font-extrabold text-indigo-800 hover:bg-white/80 transition-colors"
              >
                <span className="flex items-center gap-2 min-w-0">
                  <span>Mục lục bài học ({tocItems.length} phần)</span>
                  <span className="px-2 py-0.5 rounded-full bg-indigo-100 text-[10px] font-mono-num text-indigo-700">
                    {readingProgress}%
                  </span>
                </span>
                <ChevronDown
                  className={`w-4 h-4 text-indigo-600 shrink-0 transition-transform ${
                    mobileTocOpen ? "rotate-180" : ""
                  }`}
                />
              </button>

              <div className="hidden lg:flex px-2 pt-0.5 items-center justify-between gap-2">
                <div className="flex items-center gap-1.5 text-[11px] font-extrabold uppercase tracking-wider text-indigo-700 min-w-0">
                  <span className="truncate">Mục lục bài học</span>
                  <span className="px-1.5 py-0.5 rounded-md bg-white border border-indigo-100 text-[10px] font-mono-num text-indigo-600 shrink-0">
                    {tocItems.length}
                  </span>
                </div>
                <button
                  type="button"
                  onClick={() => setDesktopTocCollapsed(true)}
                  title="Thu gọn mục lục để đọc toàn màn hình"
                  className="p-1 rounded-lg text-slate-500 hover:text-indigo-700 hover:bg-white transition-colors shrink-0"
                >
                  <PanelLeftClose className="w-3.5 h-3.5" />
                </button>
              </div>

              <div className={`${mobileTocOpen ? "block" : "hidden"} lg:flex lg:flex-col lg:min-h-0 space-y-2.5`}>
                <div className="flex flex-col gap-1 lg:overflow-y-auto lg:pr-0.5">
                  {tocItems.map((item, idx) => {
                    const isActive = activeTocSlug === item.id;
                    return (
                      <button
                        key={item.id}
                        type="button"
                        onClick={() => {
                          setActiveTocSlug(item.id);
                          setMobileTocOpen(false);
                          requestAnimationFrame(() => {
                            requestAnimationFrame(() => {
                              document.getElementById(item.id)?.scrollIntoView({ behavior: "smooth", block: "start" });
                            });
                          });
                        }}
                        className={`w-full flex items-center justify-between gap-2 px-3 py-2 rounded-xl text-left text-xs font-bold transition-all ${isActive
                            ? "bg-gradient-to-r from-[#6D5DF6] via-[#5E72EB] to-[#4F6AF5] text-white shadow-[0_6px_16px_rgba(99,91,255,0.28)]"
                            : "text-slate-700 hover:bg-white hover:text-indigo-700"
                          }`}
                      >
                        <span className="flex items-center gap-2 min-w-0">
                          <span
                            className={`w-5 h-5 rounded-md flex items-center justify-center text-[10px] font-mono-num shrink-0 ${isActive ? "bg-white/20 text-white" : "bg-indigo-100 text-indigo-700"
                              }`}
                          >
                            {idx + 1}
                          </span>
                          <span className="truncate">
                            <MathText text={item.label} inline className="!text-xs font-bold" />
                          </span>
                        </span>
                        <ChevronRight className={`w-3.5 h-3.5 shrink-0 ${isActive ? "text-white" : "text-slate-400"}`} />
                      </button>
                    );
                  })}
                </div>

                <div className="pt-2 border-t border-indigo-100 space-y-2.5 shrink-0">
                  <button
                    type="button"
                    onClick={() => {
                      setMobileTocOpen(false);
                      setSection("practice");
                      setPracticeTab("exercises");
                    }}
                    className="w-full py-2 px-3 rounded-xl bg-white hover:bg-indigo-50 border border-indigo-200 text-indigo-700 text-xs font-bold flex items-center justify-center gap-1.5 transition-colors"
                  >
                    <ClipboardCheck className="w-3.5 h-3.5" />
                    Làm {lesson.exercises.length + lesson.quiz_questions.length} bài tập →
                  </button>

                  <div className="rounded-xl bg-white/90 border border-indigo-100 p-2.5 space-y-1.5">
                    <div className="flex items-center justify-between text-[11px] font-bold text-slate-700">
                      <span className="inline-flex items-center gap-1">
                        <StickyNote className="w-3.5 h-3.5 text-amber-500" />
                        Ghi chú cá nhân
                      </span>
                      {noteSavedMsg && <span className="text-[10px] text-emerald-600">Đã lưu</span>}
                    </div>
                    <textarea
                      value={personalNote}
                      onChange={(e) => handleSaveNote(e.target.value)}
                      rows={3}
                      placeholder="Ghi công thức cần nhớ hoặc câu hỏi của bạn..."
                      className="w-full rounded-lg border border-slate-200 bg-slate-50/70 px-2.5 py-1.5 text-xs text-slate-800 placeholder:text-slate-400 focus:bg-white focus:border-indigo-300 focus:outline-none resize-y"
                    />
                  </div>
                </div>
              </div>
            </aside>
          )}

          <div
            ref={theoryContentRef}
            className={`${showDesktopToc ? "lg:col-span-8 xl:col-span-9" : ""} space-y-6 min-w-0`}
          >
            {/* Formula Highlights Grid ("★ Kiến thức & Công thức trọng tâm") */}
            {splitData.formulaHighlights.length > 0 && (
              <div
                id="core-formulas"
                className="scroll-mt-24 rounded-2xl border border-indigo-100 bg-gradient-to-br from-[#F7F9FF] via-white to-sky-50/70 p-4 sm:p-5 space-y-3 shadow-2xs"
              >
                <div className="flex items-center gap-1.5 text-sm font-extrabold text-[#0F2152]">
                  <Star className="w-4 h-4 text-indigo-600 fill-indigo-600/20" />
                  Công thức Cốt lõi cần nhớ ({splitData.formulaHighlights.length})
                </div>
                <div
                  className={`grid gap-3 ${splitData.formulaHighlights.length === 1
                      ? "grid-cols-1"
                      : "sm:grid-cols-2"
                    }`}
                >
                  {splitData.formulaHighlights.map((f) => (
                    <div
                      key={f.id}
                      className="rounded-xl bg-white border border-indigo-100 hover:border-indigo-300 px-3.5 py-3 shadow-2xs overflow-x-auto transition-colors"
                    >
                      <div
                        className="text-[12px] font-bold text-indigo-700 leading-snug line-clamp-2 mb-2 min-w-0"
                        title={f.label.replace(/\$/g, "")}
                      >
                        <MathText text={f.label} inline className="!text-[12px] font-bold text-indigo-700" />
                      </div>
                      <div className="text-slate-900">
                        <MathText text={`$$${f.tex}$$`} />
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            )}

            {/* Core Student Markdown */}
            <div className="rounded-2xl border border-indigo-100/80 bg-white p-4 sm:p-7 shadow-2xs min-w-0">
              <MathText
                text={splitData.studentTheoryMarkdown}
                className={theoryScaleCls}
              />
            </div>

            {/* Quick Illustrated Worked Examples inside Theory (2-Step: Hint -> Solution) */}
            {featuredExamples.length > 0 && (
              <div id="quick-examples" className="scroll-mt-24 pt-2 space-y-3">
                <div className="flex flex-wrap items-center justify-between gap-2 min-w-0">
                  <h3 className="font-display font-bold text-base text-[#0F2152] flex items-center gap-1.5">
                    <Lightbulb className="w-4 h-4 text-amber-500" />
                    Ví dụ &amp; Vận dụng nhanh (Gợi ý trước → Hướng dẫn giải)
                  </h3>
                  <button
                    type="button"
                    onClick={() => {
                      setSection("practice");
                      setPracticeTab("exercises");
                    }}
                    className="text-xs font-bold text-indigo-600 hover:underline"
                  >
                    Xem toàn bộ {lesson.exercises.length} bài tập →
                  </button>
                </div>
                <div className="grid gap-3">
                  {featuredExamples.map((ex) => {
                    const hintKey = `preview-hint-${ex.id}`;
                    const solKey = `preview-sol-${ex.id}`;
                    const showHint = !!revealedHints[hintKey];
                    const showSol = !!revealedSolutions[solKey];
                    const hintText =
                      ex.hint_markdown?.trim() ||
                      "Bước 1: Tóm tắt các đại lượng đề bài cho, đổi về đơn vị chuẩn SI rồi chọn công thức phù hợp trong phần Công thức Cốt lõi.";

                    return (
                      <div key={ex.id} className="rounded-2xl border border-indigo-100 bg-[#F8FAFF] p-4 sm:p-5 space-y-3 min-w-0">
                        <div>
                          <span className="text-[11px] font-bold px-2.5 py-0.5 rounded-full bg-indigo-100/80 border border-indigo-200 text-indigo-700">
                            {ex.source_label}
                          </span>
                        </div>
                        <MathText text={ex.prompt_markdown} className={theoryScaleCls} />
                        <div className="flex flex-wrap gap-2">
                          <button
                            type="button"
                            onClick={() =>
                              setRevealedHints((prev) => ({ ...prev, [hintKey]: !prev[hintKey] }))
                            }
                            className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl border border-amber-300 bg-amber-50 hover:bg-amber-100 text-amber-800 text-xs font-semibold"
                          >
                            <Lightbulb className="w-3.5 h-3.5" />
                            {showHint ? "Ẩn gợi ý" : "1. Xem gợi ý"}
                          </button>

                          {showHint && (
                            <button
                              type="button"
                              onClick={() =>
                                setRevealedSolutions((prev) => ({ ...prev, [solKey]: !prev[solKey] }))
                              }
                              className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl border border-emerald-300 bg-emerald-50 hover:bg-emerald-100 text-emerald-800 text-xs font-semibold"
                            >
                              <CheckCircle2 className="w-3.5 h-3.5" />
                              {showSol ? "Ẩn hướng dẫn giải" : "2. Vẫn chưa làm được? Xem hướng dẫn giải"}
                            </button>
                          )}
                        </div>

                        {showHint && (
                          <div className="p-3.5 rounded-xl bg-amber-50/75 border border-amber-200 text-sm">
                            <div className="text-xs font-bold text-amber-800 mb-1">Gợi ý hướng suy nghĩ:</div>
                            <MathText text={hintText} className={readerScale === "large" ? "text-[15.5px]" : "text-[14px]"} />
                          </div>
                        )}

                        {showHint && showSol && (
                          <div className="p-3.5 rounded-xl bg-emerald-50/75 border border-emerald-200 text-sm">
                            <div className="text-xs font-bold text-emerald-800 mb-1">Hướng dẫn giải chi tiết:</div>
                            <MathText text={ex.solution_markdown} className={readerScale === "large" ? "text-[15.5px]" : "text-[14px]"} />
                          </div>
                        )}
                      </div>
                    );
                  })}
                </div>
              </div>
            )}
          </div>
        </div>
      </div>
    );
  };

  // ---------------------------------------------------------------------------
  // 2. BÀI TẬP & TRẮC NGHIỆM
  // ---------------------------------------------------------------------------
  const renderPractice = () => (
    <div className="max-w-5xl mx-auto space-y-5 py-1">
      {/* Sagedawn Top Practice Control Bar: Segmented Mode Switcher + Difficulty Capsule */}
      <div className="flex flex-wrap items-center justify-between gap-3 rounded-2xl bg-[#F5F7FF] border border-indigo-100 p-2.5 min-w-0">
        <div className="inline-flex flex-wrap w-full sm:w-auto rounded-xl bg-white border border-indigo-100 p-1 gap-1 shadow-2xs">
          <button
            type="button"
            onClick={() => setPracticeTab("exercises")}
            className={`flex-1 sm:flex-initial justify-center inline-flex items-center gap-1.5 px-3 sm:px-4 py-2 rounded-lg text-xs font-bold transition-all ${practiceTab === "exercises"
                ? "bg-gradient-to-r from-[#635BFF] to-[#4F46E5] text-white shadow-sm"
                : "text-slate-600 hover:text-indigo-700"
              }`}
          >
            <Lightbulb className="w-3.5 h-3.5 shrink-0" />
            Bài tập tự luận ({lesson.exercises.length})
          </button>
          <button
            type="button"
            onClick={() => setPracticeTab("quiz")}
            className={`flex-1 sm:flex-initial justify-center inline-flex items-center gap-1.5 px-3 sm:px-4 py-2 rounded-lg text-xs font-bold transition-all ${practiceTab === "quiz"
                ? "bg-gradient-to-r from-[#635BFF] to-[#4F46E5] text-white shadow-sm"
                : "text-slate-600 hover:text-indigo-700"
              }`}
          >
            <ClipboardCheck className="w-3.5 h-3.5 shrink-0" />
            Trắc nghiệm ({lesson.quiz_questions.length})
          </button>
        </div>

        {practiceTab === "exercises" && lesson.exercises.length > 0 && (
          <div className="flex items-center gap-2 flex-wrap">
            <div className="inline-flex items-center p-1 rounded-full bg-white border border-indigo-100 shadow-2xs gap-0.5 flex-wrap">
              {[
                { id: "all" as const, label: `Tất cả (${lesson.exercises.length})` },
                { id: "basic" as const, label: "Dễ" },
                { id: "apply" as const, label: "Trung bình" },
                { id: "advanced" as const, label: "Khó" },
              ].map((f) => (
                <button
                  key={f.id}
                  type="button"
                  onClick={() => setExerciseFilter(f.id)}
                  className={`px-3 py-1 rounded-full text-xs font-bold transition-all ${exerciseFilter === f.id
                      ? "bg-gradient-to-r from-[#635BFF] to-[#7C3AED] text-white shadow-2xs"
                      : "text-slate-600 hover:text-indigo-700 hover:bg-indigo-50"
                    }`}
                >
                  {f.label}
                </button>
              ))}
            </div>
            <button
              type="button"
              onClick={() => {
                const nextState = !Object.values(revealedHints).some(Boolean);
                const mapped: Record<string, boolean> = {};
                lesson.exercises.forEach((e) => {
                  mapped[e.id] = nextState;
                });
                setRevealedHints(mapped);
              }}
              className="px-3 py-1.5 rounded-full bg-amber-50 border border-amber-200 text-xs font-bold text-amber-700 hover:bg-amber-100"
            >
              {Object.values(revealedHints).some(Boolean) ? "Thu gọn gợi ý" : "Hiện tất cả gợi ý"}
            </button>
          </div>
        )}
      </div>

      {practiceTab === "exercises" && (
        <div className="space-y-4">
          {lesson.exercises.length === 0 ? (
            <p className="text-sm text-slate-500">Chưa có bài tập cho bài học này.</p>
          ) : (
            <>

              {lesson.exercises
                .filter((ex) => {
                  if (exerciseFilter === "all") return true;
                  const lbl = ex.source_label.toLowerCase();
                  if (exerciseFilter === "basic")
                    return (
                      lbl.includes("nhận biết") ||
                      lbl.includes("cơ bản") ||
                      lbl.includes("khởi động") ||
                      lbl.includes("bài 1")
                    );
                  if (exerciseFilter === "apply")
                    return (
                      lbl.includes("thông hiểu") ||
                      (lbl.includes("vận dụng") && !lbl.includes("vận dụng cao")) ||
                      lbl.includes("luyện tập") ||
                      lbl.includes("phiếu") ||
                      lbl.includes("pht")
                    );
                  return (
                    lbl.includes("vận dụng cao") ||
                    lbl.includes("thực hành") ||
                    lbl.includes("nâng cao") ||
                    lbl.includes("mở rộng")
                  );
                })
                .map((ex, idx) => {
                  const showHint = !!revealedHints[ex.id];
                  const showSol = !!revealedSolutions[ex.id];
                  const hintText =
                    ex.hint_markdown?.trim() ||
                    "Bước 1: Tóm tắt các đại lượng đề bài cho, đổi về đơn vị chuẩn SI rồi chọn công thức liên hệ trực tiếp trong phần Lý thuyết.";
                  const labelText = ex.source_label || `Bài tập ${idx + 1}`;
                  const isSgk = /^sgk\b|^cơ bản\b|^vận dụng\b/i.test(labelText);
                  const isExtended = /mở rộng|nâng cao|tham khảo/i.test(labelText);
                  const badgeCls = isSgk
                    ? 'text-emerald-700 bg-emerald-50 border-emerald-200'
                    : isExtended
                      ? 'text-violet-700 bg-violet-50 border-violet-200'
                      : 'text-blue-700 bg-blue-50 border-blue-200';
                  return (
                    <div key={ex.id} className="perf-list-item border border-slate-200/90 rounded-2xl p-3.5 sm:p-5 bg-white shadow-sm hover:shadow-md transition-shadow space-y-3 min-w-0">
                      <div className="flex items-center justify-between gap-2 flex-wrap">
                        <span className={`text-xs font-bold border px-3 py-1 rounded-full ${badgeCls}`}>
                          {labelText}
                        </span>
                      </div>

                      <MathText text={ex.prompt_markdown} />

                      <div className="flex flex-wrap gap-2">
                        <button
                          type="button"
                          onClick={() =>
                            setRevealedHints((prev) => ({ ...prev, [ex.id]: !prev[ex.id] }))
                          }
                          className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg border border-amber-300 bg-amber-50 hover:bg-amber-100 text-amber-800 text-xs font-semibold"
                        >
                          <Lightbulb className="w-3.5 h-3.5" />
                          {showHint ? "Ẩn gợi ý" : "1. Xem gợi ý hướng giải"}
                        </button>
                        {showHint && (
                          <button
                            type="button"
                            onClick={() =>
                              setRevealedSolutions((prev) => ({ ...prev, [ex.id]: !prev[ex.id] }))
                            }
                            className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg border border-emerald-300 bg-emerald-50 hover:bg-emerald-100 text-emerald-800 text-xs font-semibold"
                          >
                            <CheckCircle2 className="w-3.5 h-3.5" />
                            {showSol ? "Ẩn lời giải chi tiết" : "2. Vẫn chưa làm được? Xem lời giải chi tiết"}
                          </button>
                        )}
                      </div>

                      {showHint && (
                        <div className="p-3.5 rounded-xl bg-amber-50/70 border border-amber-200 text-sm">
                          <div className="text-xs font-bold text-amber-800 mb-1">Gợi ý hướng giải:</div>
                          <MathText text={hintText} />
                        </div>
                      )}

                      {showHint && showSol && (
                        <div className="p-4 rounded-xl bg-emerald-50/60 border border-emerald-200 text-sm">
                          <div className="text-xs font-bold text-emerald-800 mb-1">Lời giải chi tiết:</div>
                          <MathText text={ex.solution_markdown} />
                        </div>
                      )}
                    </div>
                  );
                })}
            </>
          )}
        </div>
      )}

      {practiceTab === "quiz" && (
        <div className="space-y-4">
          {lesson.quiz_questions.length === 0 ? (
            <p className="text-sm text-slate-500">Bài học này chưa có câu hỏi trắc nghiệm.</p>
          ) : (
            <>
              <div className="flex flex-wrap items-center justify-between gap-2 min-w-0 text-xs text-slate-600 bg-slate-50 border border-slate-200 rounded-xl px-3.5 sm:px-4 py-2.5">
                <span>
                  Tiến độ trả lời:{" "}
                  <strong className="font-mono-num text-slate-900">
                    {lesson.quiz_questions.filter((q) => isQuizQuestionAnswered(q, selectedAnswers[q.id])).length}/{lesson.quiz_questions.length}
                  </strong>{" "}
                  câu
                </span>
                {quizResult && (
                  <button
                    type="button"
                    onClick={() => setOnlyWrongQuiz((v) => !v)}
                    className={`px-2.5 py-1 rounded-lg border font-semibold ${onlyWrongQuiz
                      ? "bg-red-50 border-red-300 text-red-700"
                      : "bg-white border-slate-200 text-slate-700"
                      }`}
                  >
                    {onlyWrongQuiz ? "Đang lọc câu sai" : "Chỉ xem câu làm sai"}
                  </button>
                )}
              </div>

              {quizResult && (
                <div className="p-3.5 sm:p-4 rounded-xl bg-blue-50 border border-blue-200 flex flex-wrap items-center justify-between gap-3 min-w-0">
                  <div>
                    <div className="font-display font-bold text-blue-900">
                      Kết quả: {formatQuizScore(quizResult.score)}/{formatQuizScore(quizResult.total)} điểm ({quizResult.percentage}%)
                    </div>
                    <p className="text-xs text-blue-700 mt-0.5">
                      Đã lưu lịch sử làm bài vào cơ sở dữ liệu.
                    </p>
                  </div>
                  <button
                    type="button"
                    onClick={() => {
                      setQuizResult(null);
                      setOnlyWrongQuiz(false);
                      setSelectedAnswers({});
                      setInstantChecked({});
                    }}
                    className="px-3 py-1.5 rounded-lg bg-white border border-blue-200 text-xs font-semibold text-blue-700 hover:bg-blue-100"
                  >
                    Làm lại
                  </button>
                </div>
              )}

              {lesson.quiz_questions.length >= 6 && (
                <div className="flex flex-wrap gap-1.5 pb-1">
                  {lesson.quiz_questions.map((q, qIdx) => {
                    const isAnswered = isQuizQuestionAnswered(q, selectedAnswers[q.id]);
                    const itemRes =
                      quizResult?.breakdown.find((b) => b.question_id === q.id) ??
                      instantChecked[q.id];
                    let pillCls = isAnswered
                      ? "bg-blue-600 text-white border-blue-600"
                      : "bg-white text-slate-600 border-slate-200 hover:bg-slate-50";
                    if (itemRes) {
                      pillCls = itemRes.is_correct
                        ? "bg-emerald-600 text-white border-emerald-600"
                        : (itemRes.earned_points ?? 0) > 0
                          ? "bg-amber-500 text-white border-amber-500"
                          : "bg-red-500 text-white border-red-500";
                    }
                    return (
                      <button
                        key={q.id}
                        type="button"
                        onClick={() =>
                          document.getElementById(`quiz-q-${q.id}`)?.scrollIntoView({ behavior: "smooth", block: "center" })
                        }
                        className={`w-7 h-7 rounded-lg border text-xs font-mono-num font-bold transition-colors ${pillCls}`}
                        title={`Chuyển tới Câu ${qIdx + 1}`}
                      >
                        {qIdx + 1}
                      </button>
                    );
                  })}
                </div>
              )}

              {lesson.quiz_questions
                .map((q, idx) => ({ q, idx }))
                .filter(({ q }) => {
                  if (!onlyWrongQuiz || !quizResult) return true;
                  const itemRes = quizResult.breakdown.find((b) => b.question_id === q.id);
                  return itemRes ? !itemRes.is_correct : true;
                })
                .map(({ q, idx }) => {
                  const qType: ExamQuestionType = q.question_type || "multiple_choice";
                  const ans = selectedAnswers[q.id];
                  const itemRes =
                    quizResult?.breakdown.find((b) => b.question_id === q.id) ??
                    instantChecked[q.id];

                  const formatBadge =
                    qType === "true_false"
                      ? { label: "Đúng / Sai (4 ý)", cls: "bg-violet-50 text-violet-700 border-violet-200" }
                      : qType === "short_answer"
                        ? { label: "Trả lời ngắn (OMR)", cls: "bg-amber-50 text-amber-800 border-amber-200" }
                        : { label: "Trắc nghiệm", cls: "bg-indigo-50 text-indigo-700 border-indigo-200" };

                  return (
                    <div
                      id={`quiz-q-${q.id}`}
                      key={q.id}
                      data-question-id={q.id}
                      data-question-type={qType}
                      className="perf-list-item border border-slate-200 rounded-2xl p-3.5 sm:p-5 space-y-3 bg-white min-w-0"
                    >
                      <div className="flex flex-wrap items-center justify-between gap-2">
                        <div className="flex items-center gap-2">
                          <span className="text-xs font-bold text-slate-700 uppercase">Câu {idx + 1}</span>
                          <span className={`px-2 py-0.5 rounded-full border text-[10px] font-bold ${formatBadge.cls}`}>
                            {formatBadge.label}
                          </span>
                        </div>
                        {!quizResult && (
                          <button
                            type="button"
                            onClick={() =>
                              setInstantChecked((prev) => ({
                                ...prev,
                                [q.id]: gradeQuizQuestionLocal(q, selectedAnswers[q.id]),
                              }))
                            }
                            className="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg bg-emerald-50 hover:bg-emerald-100 border border-emerald-200 text-emerald-700 text-xs font-bold transition-colors"
                          >
                            <CheckCircle2 className="w-3.5 h-3.5" />
                            Kiểm tra câu này
                          </button>
                        )}
                      </div>

                      <MathText text={q.prompt_markdown} />

                      {qType === "multiple_choice" && Array.isArray(q.options) && (
                        <div className="grid sm:grid-cols-2 gap-2">
                          {q.options.map((opt, optIdx) => {
                            const isSelected = ans && "choice" in ans ? ans.choice === optIdx : false;
                            const correctIdx =
                              itemRes?.correct_index ??
                              (itemRes?.correct_answer && "index" in itemRes.correct_answer
                                ? itemRes.correct_answer.index
                                : null);
                            let cls = "border-slate-200 bg-white hover:bg-slate-50 text-slate-800";
                            if (itemRes) {
                              if (optIdx === correctIdx) {
                                cls = "border-emerald-500 bg-emerald-50 text-emerald-900";
                              } else if (isSelected && !itemRes.is_correct) {
                                cls = "border-red-400 bg-red-50 text-red-900";
                              }
                            } else if (isSelected) {
                              cls = "border-blue-600 bg-blue-50 text-blue-900 ring-1 ring-blue-200";
                            }

                            return (
                              <button
                                key={optIdx}
                                type="button"
                                disabled={!!quizResult}
                                onClick={() =>
                                  setSelectedAnswers((prev) => ({ ...prev, [q.id]: { choice: optIdx } }))
                                }
                                className={`w-full min-w-0 break-words text-left px-3.5 py-2.5 rounded-xl border text-sm transition-colors duration-100 flex items-center gap-2.5 ${cls}`}
                              >
                                <span className="font-mono-num font-bold text-xs w-6 h-6 rounded-md bg-slate-100 flex items-center justify-center shrink-0">
                                  {String.fromCharCode(65 + optIdx)}
                                </span>
                                <MathText text={opt} className="flex-1 min-w-0 break-words" />
                              </button>
                            );
                          })}
                        </div>
                      )}

                      {qType === "true_false" && Array.isArray(q.options) && (
                        <TrueFalseMatrixInput
                          statements={q.options}
                          values={
                            ans && "tf" in ans && Array.isArray(ans.tf)
                              ? ans.tf
                              : [null, null, null, null]
                          }
                          disabled={!!quizResult}
                          onChange={(sIdx, val) =>
                            setSelectedAnswers((prev) => {
                              const existing = prev[q.id];
                              const curTf: (boolean | null)[] =
                                existing && "tf" in existing && Array.isArray(existing.tf)
                                  ? [...existing.tf]
                                  : [null, null, null, null];
                              curTf[sIdx] = val;
                              return { ...prev, [q.id]: { tf: curTf } };
                            })
                          }
                          reviewCorrectValues={
                            itemRes?.correct_answer && "values" in itemRes.correct_answer
                              ? itemRes.correct_answer.values
                              : null
                          }
                        />
                      )}

                      {qType === "short_answer" && (
                        <OmrShortAnswerInput
                          value={ans && "text" in ans ? ans.text : ""}
                          disabled={!!quizResult}
                          unit={(q.options as ExamShortAnswerOptions | null)?.unit}
                          placeholder={
                            (q.options as ExamShortAnswerOptions | null)?.placeholder ||
                            "VD: -1,5 hoặc 12,8"
                          }
                          onChange={(next) =>
                            setSelectedAnswers((prev) => ({ ...prev, [q.id]: { text: next } }))
                          }
                        />
                      )}

                      {itemRes && (
                        <div
                          className={`p-3 rounded-xl border text-xs space-y-1.5 ${
                            itemRes.is_correct
                              ? "bg-emerald-50/70 border-emerald-200"
                              : (itemRes.earned_points ?? 0) > 0
                                ? "bg-amber-50/70 border-amber-200"
                                : "bg-slate-50 border-slate-200"
                          }`}
                        >
                          <div className="flex flex-wrap items-center justify-between gap-2">
                            <span
                              className={`font-bold ${
                                itemRes.is_correct
                                  ? "text-emerald-700"
                                  : (itemRes.earned_points ?? 0) > 0
                                    ? "text-amber-800"
                                    : "text-rose-700"
                              }`}
                            >
                              {itemRes.is_correct
                                ? "Chính xác"
                                : (itemRes.earned_points ?? 0) > 0
                                  ? "Đúng một phần"
                                  : "Chưa đúng"}{" "}
                              ({formatQuizScore(itemRes.earned_points ?? (itemRes.is_correct ? 1 : 0))}/
                              {formatQuizScore(itemRes.max_points ?? 1)} điểm)
                            </span>

                            {qType === "short_answer" &&
                              itemRes.correct_answer &&
                              "accepted" in itemRes.correct_answer && (
                                <span className="font-mono-num font-bold text-emerald-800">
                                  Đáp án:{" "}
                                  {itemRes.correct_answer.accepted?.length
                                    ? itemRes.correct_answer.accepted.join(" hoặc ")
                                    : itemRes.correct_answer.numeric_value}
                                </span>
                              )}
                          </div>

                          {itemRes.explanation_markdown && (
                            <div>
                              <span className="font-bold text-slate-800">Giải thích: </span>
                              <MathText text={itemRes.explanation_markdown} />
                            </div>
                          )}
                        </div>
                      )}
                    </div>
                  );
                })}

              {!quizResult && (
                <button
                  type="button"
                  disabled={quizSubmitting}
                  onClick={handleQuizSubmit}
                  className="w-full py-3 rounded-xl bg-blue-600 hover:bg-blue-700 text-white font-semibold text-sm shadow-sm disabled:opacity-50"
                >
                  {quizSubmitting ? "Đang chấm điểm..." : "Nộp bài & Lưu kết quả"}
                </button>
              )}

              {lesson.quiz_attempts.length > 0 && (
                <div className="pt-2 border-t border-slate-200">
                  <div className="text-xs font-bold text-slate-500 uppercase mb-2">
                    Lịch sử làm bài gần đây
                  </div>
                  <div className="space-y-1.5">
                    {lesson.quiz_attempts.slice(0, 5).map((att) => (
                      <div
                        key={att.id}
                        className="flex items-center justify-between text-xs px-3 py-2 rounded-lg bg-slate-50 border border-slate-200"
                      >
                        <span className="font-mono-num font-semibold text-slate-800">
                          Điểm: {formatQuizScore(att.score)}/{formatQuizScore(att.total)}
                        </span>
                        <span className="text-slate-500">
                          {new Date(att.submitted_at).toLocaleString("vi-VN")}
                        </span>
                      </div>
                    ))}
                  </div>
                </div>
              )}
            </>
          )}
        </div>
      )}
    </div>
  );

  // ---------------------------------------------------------------------------
  // 4. TÀI LIỆU
  // ---------------------------------------------------------------------------
  const renderResources = () => (
    <div className="max-w-3xl mx-auto space-y-5 py-1">
      <form
        onSubmit={handleAddResource}
        className="p-4 rounded-xl border border-slate-200 bg-slate-50/70 space-y-3"
      >
        <div className="text-xs font-bold text-slate-700 uppercase">
          Thêm tài liệu, ghi chú hoặc file bài tập
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-3 gap-2">
          {[
            { id: "note" as const, label: "Ghi chú", icon: <StickyNote className="w-3.5 h-3.5" /> },
            { id: "link" as const, label: "Liên kết", icon: <Link2 className="w-3.5 h-3.5" /> },
            { id: "file" as const, label: "Upload File", icon: <FileUp className="w-3.5 h-3.5" /> },
          ].map((t) => (
            <button
              key={t.id}
              type="button"
              onClick={() => setResType(t.id)}
              className={`flex items-center justify-center gap-1.5 py-2 rounded-lg border text-xs font-semibold ${resType === t.id
                ? "bg-slate-900 text-white border-slate-900"
                : "bg-white text-slate-600 border-slate-200"
                }`}
            >
              {t.icon}
              {t.label}
            </button>
          ))}
        </div>

        <input
          type="text"
          required
          value={resTitle}
          onChange={(e) => setResTitle(e.target.value)}
          placeholder="Tiêu đề tài liệu / ghi chú..."
          className="w-full px-3 py-2 rounded-lg border border-slate-200 bg-white text-sm"
        />

        {resType === "file" ? (
          <input
            type="file"
            required
            onChange={(e) => setResFile(e.target.files?.[0] || null)}
            className="w-full text-xs text-slate-600 file:mr-3 file:py-1.5 file:px-3 file:rounded-lg file:border-0 file:bg-blue-50 file:text-blue-700 file:font-semibold"
          />
        ) : (
          <textarea
            rows={2}
            value={resContent}
            onChange={(e) => setResContent(e.target.value)}
            placeholder={
              resType === "link"
                ? "Dán URL tài liệu tham khảo (https://...)"
                : "Nội dung ghi chú hoặc công thức cần nhớ..."
            }
            className="w-full px-3 py-2 rounded-lg border border-slate-200 bg-white text-sm"
          />
        )}

        <button
          type="submit"
          disabled={resSaving}
          className="px-4 py-2 rounded-lg bg-blue-600 hover:bg-blue-700 text-white text-xs font-semibold disabled:opacity-50"
        >
          {resSaving ? "Đang lưu..." : "Lưu vào bài học"}
        </button>
      </form>

      <div className="space-y-2.5">
        {lesson.resources.length === 0 ? (
          <p className="text-sm text-slate-500">Chưa có tài liệu nào được đính kèm.</p>
        ) : (
          lesson.resources.map((res) => (
            <div
              key={res.id}
              className="p-3.5 rounded-xl border border-slate-200 bg-white flex items-start justify-between gap-3"
            >
              <div className="min-w-0 space-y-1">
                <div className="flex items-center gap-2">
                  <span className="px-2 py-0.5 rounded-md bg-slate-100 text-slate-600 text-[11px] font-semibold uppercase">
                    {res.resource_type}
                  </span>
                  <h5 className="font-semibold text-sm text-slate-900 truncate">{res.title}</h5>
                </div>
                {res.resource_type === "link" && res.content ? (() => {
                  const safeLink = safeHref(res.content);
                  return safeLink ? (
                    <a
                      href={safeLink}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="inline-flex items-center gap-1 text-xs text-blue-600 hover:underline break-all"
                    >
                      {res.content}
                      <ExternalLink className="w-3 h-3 shrink-0" />
                    </a>
                  ) : (
                    <p className="text-xs text-amber-700 font-medium break-all">
                      Liên kết không hợp lệ hoặc không an toàn: {res.content}
                    </p>
                  );
                })() : res.resource_type === "file" && res.file_url ? (() => {
                  const safeFileUrl = resolveMediaUrl(res.file_url);
                  return safeFileUrl ? (
                    <a
                      href={safeFileUrl}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="inline-flex items-center gap-1 text-xs text-blue-600 hover:underline"
                    >
                      Tải xuống: {res.file_name || "Tệp đính kèm"}
                      <ExternalLink className="w-3 h-3 shrink-0" />
                    </a>
                  ) : (
                    <p className="text-xs text-amber-700 font-medium">
                      Đường dẫn tệp không hợp lệ hoặc không an toàn.
                    </p>
                  );
                })() : (
                  <p className="text-sm text-slate-600 whitespace-pre-wrap">{res.content}</p>
                )}
              </div>
              <button
                type="button"
                onClick={() => handleDeleteResource(res.id)}
                title="Xóa tài liệu"
                className="p-1.5 rounded-lg text-slate-400 hover:text-red-600 hover:bg-red-50 shrink-0"
              >
                <Trash2 className="w-4 h-4" />
              </button>
            </div>
          ))
        )}
      </div>
    </div>
  );

  // ---------------------------------------------------------------------------
  // 4. DEDICATED SIMULATION STAGE
  // ---------------------------------------------------------------------------
  const renderSimulationStudio = () => (
    <div className="flex-1 flex flex-col gap-3">
      {/* Top Bar inside Simulation Tab */}
      <div className="bg-white border border-slate-200 rounded-2xl px-4 py-2.5 flex flex-wrap items-center justify-between gap-2.5 shadow-2xs">
        <div className="flex items-center gap-2 min-w-0">
          <span className="inline-flex items-center gap-1.5 px-2.5 py-1 rounded-lg bg-orange-50 border border-orange-200 text-orange-700 text-xs font-bold">
            <Sliders className="w-3.5 h-3.5" />
            Phòng Thí nghiệm Mô phỏng 2D / 3D
          </span>
          {activeExercisePrompt && (
            <span className="text-xs text-slate-600 truncate max-w-full sm:max-w-[280px]">
              Đang nạp: <strong>{activeExercisePrompt.source_label}</strong>
            </span>
          )}
        </div>

        <button
          type="button"
          onClick={() => setSection("theory")}
          className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-slate-100 hover:bg-slate-200 text-slate-700 text-xs font-bold transition-colors"
        >
          <BookOpen className="w-3.5 h-3.5 text-blue-600" />
          Quay lại Lý thuyết
        </button>
      </div>

      {activeExercisePrompt && (
        <div className="bg-orange-50 border border-orange-200 rounded-2xl px-4 py-2 flex flex-wrap items-center justify-between gap-3 min-w-0">
          <div className="text-xs text-orange-950 min-w-0 flex-1">
            <span className="font-bold mr-2">[{activeExercisePrompt.source_label}]</span>
            <span className="opacity-90">Đang mô phỏng theo đúng số liệu của bài tập đã chọn.</span>
          </div>
          <button
            type="button"
            onClick={() => {
              setSection("practice");
              setPracticeTab("exercises");
            }}
            className="shrink-0 inline-flex items-center gap-1 px-3 py-1 rounded-lg bg-white border border-orange-200 text-orange-700 hover:bg-orange-100 text-xs font-semibold"
          >
            <ArrowLeft className="w-3.5 h-3.5" />
            Quay lại đề bài
          </button>
        </div>
      )}

      <div className="bg-white border border-slate-200 rounded-2xl shadow-sm flex flex-col overflow-hidden min-h-[480px] lg:min-h-[620px]">
        <LabContainer
          lessonId={lesson.id}
          simType={lesson.sim_type}
          simConfig={lesson.sim_config}
          externalParams={externalLabParams}
          syncSeq={labSyncSeq}
          initialSavedSims={lesson.saved_simulations}
          onExpandLesson={() => setSection("theory")}
        />
      </div>
    </div>
  );

  return (
    <div className="max-w-[1440px] mx-auto px-2.5 sm:px-6 py-3 sm:py-4 flex flex-col gap-4 min-h-[calc(100vh-64px)] min-w-0">
      {onReturnToExam && (
        <div className="bg-amber-50 border border-amber-200 rounded-2xl px-4 py-2.5 flex flex-wrap items-center justify-between gap-2 shadow-2xs">
          <span className="text-xs font-semibold text-amber-950">
            Đang mở Lab kiểm chứng cho câu hỏi đề thi với thông số đã nạp sẵn.
          </span>
          <button
            type="button"
            onClick={onReturnToExam}
            className="inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-xl bg-white hover:bg-amber-100 border border-amber-300 text-amber-900 text-xs font-bold shadow-2xs"
          >
            <ArrowLeft className="w-3.5 h-3.5" />
            Quay lại kết quả đề thi
          </button>
        </div>
      )}

      {/* Top Bar: Lesson Info + Clean Separation (Lý thuyết · Bài tập · Mô phỏng · Tài liệu) */}
      <div className="bg-white border border-slate-200 rounded-2xl px-3 sm:px-4 py-3 flex flex-wrap items-center justify-between gap-3 shadow-sm min-w-0">
        <div className="flex items-center gap-3 min-w-0 flex-1">
          <button
            type="button"
            onClick={onBack}
            className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-slate-100 hover:bg-slate-200 text-slate-700 text-xs font-semibold shrink-0"
          >
            <ArrowLeft className="w-3.5 h-3.5" />
            Mục lục Chương
          </button>
          <div className="min-w-0">
            <div className="flex items-center gap-2 flex-wrap">
              <span className={`text-[11px] font-bold px-2 py-0.5 rounded-md border ${subjectColor}`}>
                Lớp {lesson.grade} · GDPT 2018
              </span>
              <span className="text-xs text-slate-500 truncate">{lesson.chapter}</span>
              {lesson.is_completed && (
                <span className="inline-flex items-center gap-1 text-[11px] font-semibold text-emerald-700">
                  <CheckCircle2 className="w-3.5 h-3.5" />
                  Đã hoàn thành
                </span>
              )}
            </div>
            <h1 className="font-display text-base sm:text-lg font-bold text-slate-900 truncate mt-0.5">
              {lesson.title}
            </h1>
          </div>
        </div>

        {/* Separated Workspace Switcher */}
        <div className="flex items-center gap-2 flex-wrap">
          <div className="inline-flex rounded-xl border border-slate-200 bg-slate-100/80 p-1 gap-1 flex-wrap">
            <button
              type="button"
              onClick={() => {
                setSplitPracticeLab(false);
                setSection("theory");
              }}
              className={`inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-bold transition-colors ${!splitPracticeLab && section === "theory"
                ? "bg-white text-blue-700 shadow-xs"
                : "text-slate-600 hover:text-slate-900"
                }`}
            >
              <BookOpen className="w-3.5 h-3.5 text-blue-600" />
              Lý thuyết
            </button>

            <button
              type="button"
              onClick={() => {
                setSplitPracticeLab(false);
                setSection("practice");
              }}
              className={`inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-bold transition-colors ${!splitPracticeLab && section === "practice"
                ? "bg-white text-slate-900 shadow-xs"
                : "text-slate-600 hover:text-slate-900"
                }`}
            >
              <ClipboardCheck className="w-3.5 h-3.5 text-emerald-600" />
              Bài tập ({lesson.exercises.length + lesson.quiz_questions.length})
            </button>

            {lesson.has_lab && (
              <button
                type="button"
                onClick={() => {
                  setSplitPracticeLab(false);
                  setSection("lab");
                }}
                className={`inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-bold transition-colors ${!splitPracticeLab && section === "lab"
                  ? "bg-orange-500 text-white shadow-xs"
                  : "text-orange-700 hover:bg-orange-50"
                  }`}
              >
                <FlaskConical className="w-3.5 h-3.5" />
                Mô phỏng 2D / 3D
              </button>
            )}

            <button
              type="button"
              onClick={() => {
                setSplitPracticeLab(false);
                setSection("resources");
              }}
              className={`inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-bold transition-colors ${!splitPracticeLab && section === "resources"
                ? "bg-white text-slate-900 shadow-xs"
                : "text-slate-600 hover:text-slate-900"
                }`}
            >
              <FolderOpen className="w-3.5 h-3.5 text-slate-500" />
              Tài liệu ({lesson.resources.length})
            </button>
          </div>

          {lesson.has_lab && section !== "lab" && (
            <button
              type="button"
              onClick={() => setSplitPracticeLab((v) => !v)}
              title="Bật chế độ xem song song nội dung và mô phỏng"
              className={`hidden xl:inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl border text-xs font-semibold transition-colors ${splitPracticeLab
                ? "bg-slate-900 text-white border-slate-900"
                : "bg-white text-slate-600 border-slate-200 hover:bg-slate-50"
                }`}
            >
              <Columns2 className="w-3.5 h-3.5" />
              Song song
            </button>
          )}
        </div>
      </div>

      {/* MAIN BODY */}
      {splitPracticeLab && lesson.has_lab ? (
        <div className="flex flex-col gap-3 flex-1 min-w-0">
          {/* Mobile Tab Switcher when splitPracticeLab is active on < lg */}
          <div className="lg:hidden flex items-center gap-1.5 bg-white border border-slate-200 rounded-xl p-1">
            <button
              type="button"
              onClick={() => setMobileSplitPane("content")}
              className={`flex-1 py-1.5 rounded-lg text-xs font-bold transition-colors ${
                mobileSplitPane === "content"
                  ? "bg-indigo-600 text-white"
                  : "text-slate-600"
              }`}
            >
              Nội dung bài học
            </button>
            <button
              type="button"
              onClick={() => setMobileSplitPane("lab")}
              className={`flex-1 py-1.5 rounded-lg text-xs font-bold transition-colors ${
                mobileSplitPane === "lab"
                  ? "bg-orange-500 text-white"
                  : "text-slate-600"
              }`}
            >
              Mô phỏng Lab
            </button>
          </div>

          <div className="grid lg:grid-cols-12 gap-4 flex-1 items-start min-w-0">
            <div
              className={`${
                mobileSplitPane === "content" ? "block" : "hidden lg:block"
              } lg:col-span-5 bg-white border border-slate-200 rounded-2xl shadow-sm p-4 sm:p-5 overflow-y-auto lg:max-h-[calc(100vh-165px)] min-w-0`}
            >
              {section === "theory"
                ? renderTheory()
                : section === "resources"
                  ? renderResources()
                  : renderPractice()}
            </div>
            <div
              className={`${
                mobileSplitPane === "lab" ? "flex" : "hidden lg:flex"
              } lg:col-span-7 bg-white border border-slate-200 rounded-2xl shadow-sm flex-col overflow-y-auto lg:max-h-[calc(100vh-140px)] min-w-0`}
            >
              <LabContainer
                lessonId={lesson.id}
                simType={lesson.sim_type}
                simConfig={lesson.sim_config}
                externalParams={externalLabParams}
                syncSeq={labSyncSeq}
                initialSavedSims={lesson.saved_simulations}
                onExpandLesson={() => setSplitPracticeLab(false)}
              />
            </div>
          </div>
        </div>
      ) : section === "lab" && lesson.has_lab ? (
        renderSimulationStudio()
      ) : (
        <div className="bg-white/95 border border-indigo-100/90 rounded-[22px] shadow-[0_10px_30px_rgba(49,62,130,0.06)] p-3.5 sm:p-7 flex-1 min-w-0">
          {section === "theory" && renderTheory()}
          {section === "practice" && renderPractice()}
          {section === "resources" && renderResources()}
        </div>
      )}

      {/* Diagram Lightbox Modal */}
      {lightbox && (
        <div
          role="dialog"
          aria-modal="true"
          aria-label="Phóng to sơ đồ trực quan"
          onClick={() => setLightbox(null)}
          className="fixed inset-0 z-50 bg-[#070B1E]/85 backdrop-blur-md flex items-center justify-center p-3 sm:p-6"
        >
          <div
            onClick={(e) => e.stopPropagation()}
            className="relative max-w-5xl w-full max-h-[92vh] rounded-3xl bg-white border border-indigo-200/80 shadow-2xl overflow-hidden flex flex-col animate-slide-enter"
          >
            <div className="flex items-center justify-between gap-3 px-4 sm:px-5 py-3 border-b border-indigo-100 bg-gradient-to-r from-[#F7FAFF] via-white to-[#EEF4FF]">
              <div className="flex items-center gap-2 min-w-0">
                <span className="inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full bg-indigo-50 border border-indigo-200/80 text-[11px] font-bold text-indigo-700 shrink-0">
                  <ImageIcon className="w-3.5 h-3.5" />
                  Sơ đồ trực quan
                </span>
                <span className="hidden sm:inline text-xs font-semibold text-slate-500 truncate">
                  {lesson.title}
                </span>
              </div>

              <div className="flex items-center gap-2 shrink-0">
                <button
                  type="button"
                  onClick={() => setLightboxZoomed((z) => !z)}
                  className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-full bg-white hover:bg-indigo-50 border border-indigo-200 text-xs font-bold text-[#0F2152] transition-colors"
                >
                  {lightboxZoomed ? (
                    <>
                      <ZoomOut className="w-3.5 h-3.5 text-indigo-600" />
                      Thu vừa khung
                    </>
                  ) : (
                    <>
                      <ZoomIn className="w-3.5 h-3.5 text-indigo-600" />
                      Phóng đại 150%
                    </>
                  )}
                </button>
                <button
                  type="button"
                  onClick={() => setLightbox(null)}
                  aria-label="Đóng xem ảnh (ESC)"
                  className="inline-flex items-center gap-1 px-2.5 py-1.5 rounded-full bg-slate-100 hover:bg-rose-50 hover:text-rose-700 text-slate-700 text-xs font-bold transition-colors"
                >
                  <X className="w-4 h-4" />
                  <span className="hidden sm:inline">Đóng</span>
                </button>
              </div>
            </div>

            <div
              className="flex-1 overflow-auto p-4 sm:p-6 flex items-center justify-center"
              style={{
                backgroundColor: "#fafcff",
                backgroundImage: "radial-gradient(rgba(79,70,229,0.14) 1px, transparent 1px)",
                backgroundSize: "18px 18px",
              }}
            >
              <img
                src={lightbox.src}
                alt={lightbox.caption || "Sơ đồ trực quan"}
                onClick={() => setLightboxZoomed((z) => !z)}
                className={`rounded-xl transition-all duration-200 select-none ${
                  lightboxZoomed
                    ? "w-[140%] max-w-none h-auto cursor-zoom-out"
                    : lightbox.src.toLowerCase().split("?")[0].endsWith(".svg")
                      ? "w-full max-w-[920px] max-h-[72vh] h-auto object-contain cursor-zoom-in"
                      : "max-h-[72vh] w-auto max-w-full h-auto object-contain cursor-zoom-in"
                }`}
              />
            </div>

            {lightbox.caption && (
              <div className="px-4 sm:px-6 py-3 border-t border-indigo-100 bg-white text-center text-xs sm:text-sm text-slate-700 leading-relaxed">
                <MathText text={lightbox.caption} inline className="!text-xs sm:!text-sm text-slate-700" />
              </div>
            )}
          </div>
        </div>
      )}
    </div>
  );
};
