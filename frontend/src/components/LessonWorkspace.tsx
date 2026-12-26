import React, { useEffect, useState } from "react";
import {
  ArrowLeft,
  BookOpen,
  CheckCircle2,
  ClipboardCheck,
  Columns2,
  FlaskConical,
  FolderOpen,
} from "lucide-react";
import { addLessonResource, deleteResource, submitQuiz } from "../api/curriculum";
import { LabContainer } from "../labs/LabContainer";
import type {
  LessonDetail,
  PracticeTabMode,
  QuizBreakdownItem,
  QuizSubmitResponse,
  SgkExercise,
  WorkspaceLaunchMode,
} from "../types";
import { LessonLightboxModal } from "./lesson/LessonLightboxModal";
import { LessonPracticePanel } from "./lesson/LessonPracticePanel";
import { LessonResourcesPanel } from "./lesson/LessonResourcesPanel";
import { LessonSimulationStudio } from "./lesson/LessonSimulationStudio";
import { LessonTheoryPanel } from "./lesson/LessonTheoryPanel";
import {
  ExerciseDifficultyFilter,
  FocusSection,
  PracticeTab,
  QuizDraftAnswer,
  getSubjectBadgeClass,
  resolveSectionFromMode,
} from "./lesson/quizHelpers";
import { useLessonTheoryReader } from "./lesson/useLessonTheoryReader";

interface LessonWorkspaceProps {
  lesson: LessonDetail;
  initialViewMode?: WorkspaceLaunchMode;
  initialDifficulty?: ExerciseDifficultyFilter;
  initialPracticeTab?: PracticeTabMode;
  initialLabParams?: Record<string, unknown> | null;
  onReturnToExam?: () => void;
  onBack: () => void;
  onLessonUpdated: (updated: LessonDetail) => void;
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
  const [exerciseFilter, setExerciseFilter] = useState<ExerciseDifficultyFilter>(initialDifficulty);
  const [onlyWrongQuiz, setOnlyWrongQuiz] = useState(false);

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

  const reader = useLessonTheoryReader(lesson, section, splitPracticeLab);
  const { resetTheoryReader } = reader;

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
    resetTheoryReader();
  }, [
    lesson.id,
    lesson.has_lab,
    initialViewMode,
    initialDifficulty,
    initialPracticeTab,
    initialLabParams,
    resetTheoryReader,
  ]);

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

  const subjectColor = getSubjectBadgeClass(lesson.subject_id);

  const toggleHint = (key: string) =>
    setRevealedHints((prev) => ({ ...prev, [key]: !prev[key] }));
  const toggleSolution = (key: string) =>
    setRevealedSolutions((prev) => ({ ...prev, [key]: !prev[key] }));

  const goToExercises = () => {
    setSection("practice");
    setPracticeTab("exercises");
  };

  const renderTheory = () => (
    <LessonTheoryPanel
      lesson={lesson}
      splitPracticeLab={splitPracticeLab}
      splitData={reader.splitData}
      featuredExamples={reader.featuredExamples}
      tocItems={reader.tocItems}
      activeTocSlug={reader.activeTocSlug}
      onSelectTocSlug={reader.setActiveTocSlug}
      mobileTocOpen={reader.mobileTocOpen}
      onToggleMobileToc={() => reader.setMobileTocOpen((v) => !v)}
      onCloseMobileToc={() => reader.setMobileTocOpen(false)}
      desktopTocCollapsed={reader.desktopTocCollapsed}
      onSetDesktopTocCollapsed={reader.setDesktopTocCollapsed}
      readingProgress={reader.readingProgress}
      readerScale={reader.readerScale}
      onToggleReaderScale={() =>
        reader.setReaderScale((s) => (s === "normal" ? "large" : "normal"))
      }
      theoryContentRef={reader.theoryContentRef}
      isBookmarked={reader.isBookmarked}
      onToggleBookmark={reader.toggleBookmark}
      personalNote={reader.personalNote}
      noteSavedMsg={reader.noteSavedMsg}
      onSaveNote={reader.handleSaveNote}
      revealedHints={revealedHints}
      revealedSolutions={revealedSolutions}
      onToggleHint={toggleHint}
      onToggleSolution={toggleSolution}
      onLaunchLab={() => handleLaunchLabMode()}
      onGoToExercises={goToExercises}
      onTheoryClick={reader.handleTheoryClick}
      onTheoryKeyDown={reader.handleTheoryKeyDown}
    />
  );

  const renderPractice = () => (
    <LessonPracticePanel
      lesson={lesson}
      practiceTab={practiceTab}
      onPracticeTabChange={setPracticeTab}
      exerciseFilter={exerciseFilter}
      onExerciseFilterChange={setExerciseFilter}
      revealedHints={revealedHints}
      revealedSolutions={revealedSolutions}
      onToggleHint={toggleHint}
      onToggleSolution={toggleSolution}
      onToggleAllHints={() => {
        const nextState = !Object.values(revealedHints).some(Boolean);
        const mapped: Record<string, boolean> = {};
        lesson.exercises.forEach((e) => {
          mapped[e.id] = nextState;
        });
        setRevealedHints(mapped);
      }}
      selectedAnswers={selectedAnswers}
      onSelectAnswer={(qId, ans) =>
        setSelectedAnswers((prev) => ({ ...prev, [qId]: ans }))
      }
      onSelectTfStatement={(qId, sIdx, val) =>
        setSelectedAnswers((prev) => {
          const existing = prev[qId];
          const curTf: (boolean | null)[] =
            existing && "tf" in existing && Array.isArray(existing.tf)
              ? [...existing.tf]
              : [null, null, null, null];
          curTf[sIdx] = val;
          return { ...prev, [qId]: { tf: curTf } };
        })
      }
      instantChecked={instantChecked}
      onInstantCheck={(qId, item) =>
        setInstantChecked((prev) => ({ ...prev, [qId]: item }))
      }
      quizResult={quizResult}
      onlyWrongQuiz={onlyWrongQuiz}
      onToggleOnlyWrongQuiz={() => setOnlyWrongQuiz((v) => !v)}
      onResetQuiz={() => {
        setQuizResult(null);
        setOnlyWrongQuiz(false);
        setSelectedAnswers({});
        setInstantChecked({});
      }}
      quizSubmitting={quizSubmitting}
      onSubmitQuiz={() => void handleQuizSubmit()}
    />
  );

  const renderResources = () => (
    <LessonResourcesPanel
      resources={lesson.resources}
      resType={resType}
      resTitle={resTitle}
      resContent={resContent}
      resSaving={resSaving}
      onResTypeChange={setResType}
      onResTitleChange={setResTitle}
      onResContentChange={setResContent}
      onResFileChange={setResFile}
      onSubmit={handleAddResource}
      onDelete={(resId) => void handleDeleteResource(resId)}
    />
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

      {/* Top Bar: Lesson Info + Clean Separation */}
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
              className={`inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-bold transition-colors ${
                !splitPracticeLab && section === "theory"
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
              className={`inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-bold transition-colors ${
                !splitPracticeLab && section === "practice"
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
                className={`inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-bold transition-colors ${
                  !splitPracticeLab && section === "lab"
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
              className={`inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-bold transition-colors ${
                !splitPracticeLab && section === "resources"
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
              className={`hidden xl:inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl border text-xs font-semibold transition-colors ${
                splitPracticeLab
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
                mobileSplitPane === "content" ? "bg-indigo-600 text-white" : "text-slate-600"
              }`}
            >
              Nội dung bài học
            </button>
            <button
              type="button"
              onClick={() => setMobileSplitPane("lab")}
              className={`flex-1 py-1.5 rounded-lg text-xs font-bold transition-colors ${
                mobileSplitPane === "lab" ? "bg-orange-500 text-white" : "text-slate-600"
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
        <LessonSimulationStudio
          lesson={lesson}
          activeExercisePrompt={activeExercisePrompt}
          externalLabParams={externalLabParams}
          labSyncSeq={labSyncSeq}
          onBackToTheory={() => setSection("theory")}
          onBackToExercises={goToExercises}
        />
      ) : (
        <div className="bg-white/95 border border-indigo-100/90 rounded-[22px] shadow-[0_10px_30px_rgba(49,62,130,0.06)] p-3.5 sm:p-7 flex-1 min-w-0">
          {section === "theory" && renderTheory()}
          {section === "practice" && renderPractice()}
          {section === "resources" && renderResources()}
        </div>
      )}

      {reader.lightbox && (
        <LessonLightboxModal
          lessonTitle={lesson.title}
          lightbox={reader.lightbox}
          zoomed={reader.lightboxZoomed}
          onToggleZoom={() => reader.setLightboxZoomed((z) => !z)}
          onClose={() => reader.setLightbox(null)}
        />
      )}
    </div>
  );
};
