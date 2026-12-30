import { useRef, useState } from "react";
import {
  ArrowLeft, ArrowRight, BookOpenCheck, Check, CheckCircle2, ChevronDown, ClipboardCheck,
  History, LayoutList, Lightbulb, PencilLine, RotateCcw, Send, Square, X,
} from "lucide-react";
import type { ExamShortAnswerOptions, LessonDetail, QuizBreakdownItem, QuizQuestion, QuizSubmitResponse } from "../../types";
import { MathText } from "../MathText";
import { OmrShortAnswerInput } from "../OmrShortAnswerInput";
import { TrueFalseMatrixInput } from "../TrueFalseMatrixInput";
import {
  ExerciseDifficultyFilter, PracticeTab, QuizDraftAnswer, filterExercisesByDifficulty,
  formatQuizScore, gradeQuizQuestionLocal, isQuizQuestionAnswered,
} from "./quizHelpers";
import "./practice.css";

interface QuizInputs {
  onSelectAnswer: (id: string, answer: QuizDraftAnswer) => void;
  onSelectTfStatement: (id: string, index: number, value: boolean | null) => void;
  onInstantCheck: (id: string, result: QuizBreakdownItem) => void;
}

interface LessonPracticePanelProps extends QuizInputs {
  lesson: LessonDetail;
  practiceTab: PracticeTab;
  currentId: string;
  onCurrentChange: (id: string) => void;
  onPracticeTabChange: (tab: PracticeTab) => void;
  exerciseFilter: ExerciseDifficultyFilter;
  onExerciseFilterChange: (filter: ExerciseDifficultyFilter) => void;
  revealedHints: Record<string, boolean>;
  revealedSolutions: Record<string, boolean>;
  onToggleHint: (key: string) => void;
  onToggleSolution: (key: string) => void;
  onToggleAllHints: () => void;
  selectedAnswers: Record<string, QuizDraftAnswer>;
  instantChecked: Record<string, QuizBreakdownItem>;
  quizResult: QuizSubmitResponse | null;
  onlyWrongQuiz: boolean;
  onToggleOnlyWrongQuiz: () => void;
  onResetQuiz: () => void;
  quizSubmitting: boolean;
  onSubmitQuiz: () => void;
}

type QuestionProps = QuizInputs & {
  question: QuizQuestion;
  index: number;
  answer?: QuizDraftAnswer;
  result?: QuizBreakdownItem;
  locked: boolean;
};

function QuizCard({ question: q, index, answer, result, locked, onSelectAnswer, onSelectTfStatement, onInstantCheck }: QuestionProps) {
  const type = q.question_type || "multiple_choice";
  const choice = answer && "choice" in answer ? answer.choice : null;
  const correct = result?.correct_answer;
  const key = result?.correct_index ?? (correct && "index" in correct ? correct.index : null);
  const partial = (result?.earned_points ?? 0) > 0;
  const short = q.options as ExamShortAnswerOptions | null;
  const complete = isQuizQuestionAnswered(q, answer);
  return <article className="drill-card" id={"task-" + q.id} data-question-id={q.id} data-question-type={type}>
    <div className="drill-kicker">
      <h2>Câu {index + 1}</h2>
      <span>{type === "true_false" ? "Đúng / Sai" : type === "short_answer" ? "Trả lời ngắn" : "Chọn một đáp án"}</span>
    </div>
    <MathText className="drill-prompt" text={q.prompt_markdown}/>
    {type === "multiple_choice" && Array.isArray(q.options) && <div className="drill-choices" role="group" aria-label={"Đáp án câu " + (index + 1)}>
      {q.options.map((opt, i) => {
        const state = result ? i === key ? "right" : i === choice ? "wrong" : "" : i === choice ? "chosen" : "";
        return <button key={i} disabled={locked} data-state={state} aria-pressed={choice === i} onClick={() => onSelectAnswer(q.id, {choice:i})}>
          <b>{String.fromCharCode(65 + i)}</b>
          <MathText text={opt} inline/>
          {state === "right" && <Check size={17} aria-label="Đáp án đúng"/>}
          {state === "wrong" && <X size={17} aria-label="Đáp án sai"/>}
        </button>;
      })}
    </div>}
    {type === "true_false" && Array.isArray(q.options) && <TrueFalseMatrixInput
      statements={q.options} disabled={locked}
      values={answer && "tf" in answer ? answer.tf : [null,null,null,null]}
      onChange={(i, value) => onSelectTfStatement(q.id, i, value)}
      reviewCorrectValues={correct && "values" in correct ? correct.values : null}
    />}
    {type === "short_answer" && <OmrShortAnswerInput
      value={answer && "text" in answer ? answer.text : ""} disabled={locked} unit={short?.unit}
      placeholder={short?.placeholder || "Ví dụ −1,5 hoặc 12,8"}
      onChange={text => onSelectAnswer(q.id, {text})}
    />}
    {!locked && !result && <button className="drill-check" disabled={!complete}
      onClick={() => onInstantCheck(q.id, gradeQuizQuestionLocal(q, answer))}>
      <CheckCircle2 size={17}/> Kiểm tra đáp án
    </button>}
    {result && <div role="status" className={"drill-note " + (result.is_correct ? "good" : partial ? "partial" : "wrong")}>
      <strong>{result.is_correct ? "Chính xác" : partial ? "Đúng một phần" : "Chưa đúng"} · {formatQuizScore(result.earned_points ?? (result.is_correct ? 1 : 0))}/{formatQuizScore(result.max_points ?? 1)} điểm</strong>
      {type === "short_answer" && correct && "accepted" in correct &&
        <p>Đáp án đúng là {correct.accepted?.length ? correct.accepted.join(" hoặc ") : correct.numeric_value}</p>}
      {result.explanation_markdown && <MathText text={result.explanation_markdown}/>}
    </div>}
  </article>;
}

export function LessonPracticePanel(props: LessonPracticePanelProps) {
  const { lesson, practiceTab, currentId, onCurrentChange, exerciseFilter, selectedAnswers, quizResult,
    instantChecked, onlyWrongQuiz, quizSubmitting, revealedHints, revealedSolutions } = props;
  const quiz = practiceTab === "quiz";
  const [showAll, setShowAll] = useState(false);
  const [confirmSubmit, setConfirmSubmit] = useState(false);
  const root = useRef<HTMLDivElement>(null);
  const questions = lesson.quiz_questions;
  const resultFor = (id: string) => quizResult?.breakdown.find(b => b.question_id === id) ?? instantChecked[id];
  const answered = questions.filter(q => isQuizQuestionAnswered(q, selectedAnswers[q.id])).length;
  const exercises = filterExercisesByDifficulty(lesson.exercises, exerciseFilter);
  const visibleQuestions = questions.filter(q => !onlyWrongQuiz || !quizResult || !resultFor(q.id)?.is_correct);
  const tasks = quiz ? visibleQuestions : exercises;
  const activeIndex = Math.max(0, tasks.findIndex(item => item.id === currentId));
  const active = tasks[activeIndex];
  const number = (id: string) => (quiz ? questions : lesson.exercises).findIndex(item => item.id === id) + 1;
  const jump = (id: string) => {
    onCurrentChange(id);
    requestAnimationFrame(() => {
      const target = showAll ? document.getElementById("task-" + id) : root.current;
      if (target && (showAll || target.getBoundingClientRect().top < 0)) target.scrollIntoView?.({block:"start"});
    });
  };
  const submit = () => {
    if (answered < questions.length && !confirmSubmit) { setConfirmSubmit(true); return; }
    setConfirmSubmit(false);
    props.onSubmitQuiz();
  };
  const toggleAll = () => {
    setShowAll(!showAll);
    if (!showAll) requestAnimationFrame(() => {
      if (activeIndex) document.getElementById("task-" + active.id)?.scrollIntoView?.({block:"start"});
    });
  };
  return <div className="drill" ref={root}>
    <div className="drill-bar">
      <div role="group" className="study-modes" aria-label="Dạng bài tập">
        {([["exercises", PencilLine, "Tự luận", lesson.exercises.length], ["quiz", ClipboardCheck, "Trắc nghiệm", questions.length]] as const)
          .map(([tab, Icon, name, count]) => <button key={tab} aria-pressed={tab === practiceTab} onClick={() => {
            setConfirmSubmit(false);
            props.onPracticeTabChange(tab);
          }}><Icon size={17}/>{name} <span>{count}</span></button>)}
      </div>
      <div className="drill-tools">
        {!quiz && !!lesson.exercises.length && <select aria-label="Độ khó" value={exerciseFilter}
          onChange={e => { onCurrentChange(""); props.onExerciseFilterChange(e.target.value as ExerciseDifficultyFilter); }}>
          <option value="all">Mọi mức độ</option><option value="basic">Dễ</option>
          <option value="apply">Trung bình</option><option value="advanced">Khó</option>
        </select>}
        {tasks.length > 1 && <button onClick={toggleAll}>
          {showAll ? <Square size={16}/> : <LayoutList size={17}/>}{showAll ? "Từng câu" : "Xem tất cả"}
        </button>}
      </div>
    </div>
    <div className="drill-grid">
      <aside className="drill-side">
        <div className="drill-side-head"><strong>{quiz ? "Phiếu trả lời" : "Danh sách bài"}</strong>
          <span>{quiz ? answered + "/" + questions.length + " câu" : tasks.length + " bài"}</span>
        </div>
        {quiz && !!questions.length && <progress aria-label="Số câu đã trả lời" max={questions.length} value={answered}/>}
        <div className="drill-map">
          {tasks.map(item => {
            const res = quiz ? resultFor(item.id) : null;
            const done = "question_type" in item ? isQuizQuestionAnswered(item, selectedAnswers[item.id]) : revealedSolutions[item.id];
            const state = res ? res.is_correct ? "right" : res.earned_points ? "partial" : "wrong" : done ? "chosen" : "";
            const status = res ? res.is_correct ? "Đúng" : res.earned_points ? "Đúng một phần" : "Sai" :
              done ? quiz ? "Đã trả lời" : "Đã xem lời giải" : quiz ? "Chưa trả lời" : "";
            const label = (quiz ? "Câu " : "Bài ") + number(item.id) + (status ? " · " + status : "");
            return <button key={item.id} data-state={state} aria-current={item.id === active?.id ? "step" : undefined}
              title={label} aria-label={label} onClick={() => jump(item.id)}>{number(item.id)}</button>;
          })}
        </div>
        {!quiz && showAll && !!exercises.length && <button className="drill-link" onClick={props.onToggleAllHints}>
          {Object.values(revealedHints).some(Boolean) ? "Thu gọn gợi ý" : "Hiện tất cả gợi ý"}
        </button>}
        {quiz && quizResult && <div className="drill-result" role="status">
          <strong>{formatQuizScore(quizResult.score)}/{formatQuizScore(quizResult.total)} điểm · {quizResult.percentage}%</strong>
          <button className="drill-link" aria-pressed={onlyWrongQuiz} onClick={props.onToggleOnlyWrongQuiz}>{onlyWrongQuiz ? "Xem tất cả câu" : "Chỉ xem câu sai"}</button>
          <button className="drill-primary" onClick={() => { onCurrentChange(""); props.onResetQuiz(); }}><RotateCcw size={16}/> Làm lại</button>
        </div>}
        {quiz && !quizResult && !!questions.length && <>
          {confirmSubmit && answered < questions.length && <div className="drill-warning" role="alert">
            Còn {questions.length - answered} câu chưa trả lời đủ.
            <button className="drill-link" onClick={() => {
              setConfirmSubmit(false);
              const first = questions.find(q => !isQuizQuestionAnswered(q, selectedAnswers[q.id]));
              if (first) jump(first.id);
            }}>Làm tiếp</button>
          </div>}
          <button className="drill-primary" disabled={quizSubmitting} onClick={submit}><Send size={16}/>
            {quizSubmitting ? "Đang chấm…" : confirmSubmit && answered < questions.length ? "Vẫn nộp bài" : "Nộp bài"}
          </button>
        </>}
        {quiz && lesson.quiz_attempts.length > 0 && <details className="drill-history">
          <summary><History size={15}/> Lịch sử làm bài <ChevronDown size={15}/></summary>
          {lesson.quiz_attempts.slice(0,5).map(att => <p key={att.id}>
            <span>{new Date(att.submitted_at).toLocaleString("vi-VN")}</span>
            <b>{formatQuizScore(att.score)}/{formatQuizScore(att.total)}</b>
          </p>)}
        </details>}
      </aside>
      <div className="drill-main">
        {!active && <div className="drill-card">
          {quiz ? onlyWrongQuiz ? "Bạn đã làm đúng tất cả các câu." : "Bài học này chưa có câu trắc nghiệm." :
            exerciseFilter !== "all" ? "Chưa có bài tự luận ở mức này." : "Bài học này chưa có bài tự luận."}
          {!quiz && exerciseFilter !== "all" && <button className="drill-link" onClick={() => props.onExerciseFilterChange("all")}>Xem mọi mức độ</button>}
        </div>}
        {quiz ? visibleQuestions.filter(q => showAll || q.id === active?.id).map(q =>
          <QuizCard key={q.id} question={q} index={questions.indexOf(q)} answer={selectedAnswers[q.id]}
            result={resultFor(q.id)} locked={!!quizResult || quizSubmitting}
            onSelectAnswer={(id, answer) => { setConfirmSubmit(false); props.onSelectAnswer(id, answer); }}
            onSelectTfStatement={(id, i, value) => { setConfirmSubmit(false); props.onSelectTfStatement(id, i, value); }} onInstantCheck={props.onInstantCheck}/>
        ) : exercises.filter(ex => showAll || ex.id === active?.id).map(ex => {
          const hint = revealedHints[ex.id];
          const solution = revealedSolutions[ex.id];
          const [level, ...parts] = (ex.source_label || "").split(" · ");
          return <article key={ex.id} id={"task-" + ex.id} className="drill-card">
            <div className="drill-kicker"><h2>Bài {number(ex.id)}</h2>{parts.length > 0 && <span>{level}</span>}</div>
            {ex.source_label && <h3><MathText text={parts.length ? parts.join(" · ") : level} inline/></h3>}
            <MathText text={ex.prompt_markdown} className="drill-prompt"/>
            <div className="drill-help">
              {ex.hint_markdown?.trim() && <button aria-expanded={!!hint} onClick={() => props.onToggleHint(ex.id)}>
                <Lightbulb size={17}/>{hint ? "Ẩn gợi ý" : "Gợi ý"}
              </button>}
              {ex.solution_markdown?.trim() && <button aria-expanded={!!solution} onClick={() => props.onToggleSolution(ex.id)}>
                <BookOpenCheck size={17}/>{solution ? "Ẩn lời giải" : "Xem lời giải"}
              </button>}
            </div>
            {hint && ex.hint_markdown?.trim() && <div className="drill-note partial"><strong>Gợi ý</strong><MathText text={ex.hint_markdown}/></div>}
            {solution && ex.solution_markdown?.trim() && <div className="drill-note"><strong>Lời giải</strong><MathText text={ex.solution_markdown}/></div>}
          </article>;
        })}
        {!showAll && tasks.length > 1 && <div className="drill-nav">
          <button disabled={!activeIndex} onClick={() => jump(tasks[activeIndex-1].id)}><ArrowLeft size={17}/>{quiz ? "Câu trước" : "Bài trước"}</button>
          <span>{activeIndex+1} / {tasks.length}</span>
          <button disabled={activeIndex === tasks.length - 1} onClick={() => jump(tasks[activeIndex+1].id)}>{quiz ? "Câu sau" : "Bài sau"}<ArrowRight size={17}/></button>
        </div>}
      </div>
    </div>
  </div>;
}
