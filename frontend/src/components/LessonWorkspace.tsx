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
  resolveSectionFromMode,
} from "./lesson/quizHelpers";
import { MathText } from "./MathText";
import { StudySketch } from "./lesson/StudySketch";
import { useStudyNames } from "./lesson/StudyControls";
import { useLessonTheoryReader } from "./lesson/useLessonTheoryReader";

interface LessonWorkspaceProps {
  lesson: LessonDetail;
  initialViewMode?: WorkspaceLaunchMode;
  initialDifficulty?: ExerciseDifficultyFilter;
  initialPracticeTab?: PracticeTabMode;
  initialLabParams?: Record<string, unknown> | null;
  onReturnToExam?: () => void;
  onPracticeLocation?: (lessonId: string, tab?: PracticeTab) => void;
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
  onPracticeLocation,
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
  const [cursors, setCursors] = useState({ exercises: "", quiz: "" });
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
    setCursors({ exercises: "", quiz: "" });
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

  useEffect(() => {
    onPracticeLocation?.(lesson.id, section === "practice" ? practiceTab : undefined);
  }, [lesson.id, section, practiceTab, onPracticeLocation]);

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

  const names = useStudyNames();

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
      onGoToExercises={goToExercises}
      onTheoryClick={reader.handleTheoryClick}
      onTheoryKeyDown={reader.handleTheoryKeyDown}
    />
  );

  const clearCheck = (id: string) => {
    setInstantChecked(prev => {
      if (!prev[id]) return prev;
      const next = { ...prev };
      delete next[id];
      return next;
    });
  };

  const renderPractice = () => (
    <LessonPracticePanel
      lesson={lesson}
      practiceTab={practiceTab}
      currentId={cursors[practiceTab]}
      onCurrentChange={id => setCursors(prev => ({ ...prev, [practiceTab]: id }))}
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
      onSelectAnswer={(qId, ans) => {
        clearCheck(qId);
        setSelectedAnswers(prev => ({ ...prev, [qId]: ans }));
      }}
      onSelectTfStatement={(qId, sIdx, val) => {
        clearCheck(qId);
        setSelectedAnswers((prev) => {
          const existing = prev[qId];
          const curTf: (boolean | null)[] =
            existing && "tf" in existing && Array.isArray(existing.tf)
              ? [...existing.tf]
              : [null, null, null, null];
          curTf[sIdx] = val;
          return { ...prev, [qId]: { tf: curTf } };
        });
      }}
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
    <div className="dawn-wrap study-work flex flex-col gap-4 min-w-0">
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

      <header className="study-lesson">
        <StudySketch subject={lesson.subject_id}/>
        <div className="study-crumb">
          <button className="study-back" onClick={onBack}><ArrowLeft size={16}/>{names[lesson.subject_id]} {lesson.grade}</button>
          <span>{lesson.chapter}</span>
          {lesson.is_completed && <span className="study-done"><CheckCircle2 size={14}/> Đã hoàn thành</span>}
        </div>
        <h1><MathText text={lesson.title} inline/></h1>
        <div className="study-tabs" role="group" aria-label="Nội dung bài học">
          {([["theory", BookOpen, "Lý thuyết"], ["practice", ClipboardCheck, "Bài tập"],
            ["lab", FlaskConical, "Mô phỏng"], ["resources", FolderOpen, "Tài liệu"]] as const)
            .filter(([value]) => value !== "lab" || lesson.has_lab)
            .map(([value, Icon, label]) => <button key={value} aria-pressed={section === value}
              onClick={() => { setSplitPracticeLab(false); setSection(value); }}>
              <Icon size={18}/>{label}
            </button>)}
          {lesson.has_lab && section !== "lab" && <button className="study-split" aria-pressed={splitPracticeLab}
            onClick={() => setSplitPracticeLab(v => !v)} title="Xem bài học và mô phỏng cạnh nhau">
            <Columns2 size={17}/> Song song
          </button>}
        </div>
      </header>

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
        <div className={section !== "resources" ? "min-w-0" : "bg-white border border-slate-200 rounded-2xl p-4 sm:p-7 min-w-0"}>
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
