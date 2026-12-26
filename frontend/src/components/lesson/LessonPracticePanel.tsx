import React from "react";
import { CheckCircle2, ClipboardCheck, Lightbulb } from "lucide-react";
import type {
  ExamQuestionType,
  ExamShortAnswerOptions,
  LessonDetail,
  QuizBreakdownItem,
  QuizSubmitResponse,
} from "../../types";
import { MathText } from "../MathText";
import { OmrShortAnswerInput } from "../OmrShortAnswerInput";
import { TrueFalseMatrixInput } from "../TrueFalseMatrixInput";
import {
  ExerciseDifficultyFilter,
  PracticeTab,
  QuizDraftAnswer,
  filterExercisesByDifficulty,
  formatQuizScore,
  gradeQuizQuestionLocal,
  isQuizQuestionAnswered,
} from "./quizHelpers";

interface LessonPracticePanelProps {
  lesson: LessonDetail;
  practiceTab: PracticeTab;
  onPracticeTabChange: (tab: PracticeTab) => void;
  exerciseFilter: ExerciseDifficultyFilter;
  onExerciseFilterChange: (filter: ExerciseDifficultyFilter) => void;
  revealedHints: Record<string, boolean>;
  revealedSolutions: Record<string, boolean>;
  onToggleHint: (key: string) => void;
  onToggleSolution: (key: string) => void;
  onToggleAllHints: () => void;
  selectedAnswers: Record<string, QuizDraftAnswer>;
  onSelectAnswer: (questionId: string, answer: QuizDraftAnswer) => void;
  onSelectTfStatement: (questionId: string, sIdx: number, val: boolean | null) => void;
  instantChecked: Record<string, QuizBreakdownItem>;
  onInstantCheck: (questionId: string, item: QuizBreakdownItem) => void;
  quizResult: QuizSubmitResponse | null;
  onlyWrongQuiz: boolean;
  onToggleOnlyWrongQuiz: () => void;
  onResetQuiz: () => void;
  quizSubmitting: boolean;
  onSubmitQuiz: () => void;
}

export const LessonPracticePanel: React.FC<LessonPracticePanelProps> = ({
  lesson,
  practiceTab,
  onPracticeTabChange,
  exerciseFilter,
  onExerciseFilterChange,
  revealedHints,
  revealedSolutions,
  onToggleHint,
  onToggleSolution,
  onToggleAllHints,
  selectedAnswers,
  onSelectAnswer,
  onSelectTfStatement,
  instantChecked,
  onInstantCheck,
  quizResult,
  onlyWrongQuiz,
  onToggleOnlyWrongQuiz,
  onResetQuiz,
  quizSubmitting,
  onSubmitQuiz,
}) => {
  const filteredExercises = filterExercisesByDifficulty(lesson.exercises, exerciseFilter);

  return (
    <div className="max-w-5xl mx-auto space-y-5 py-1">
      {/* Top Practice Control Bar */}
      <div className="flex flex-wrap items-center justify-between gap-3 rounded-2xl bg-[#F5F7FF] border border-indigo-100 p-2.5 min-w-0">
        <div className="inline-flex flex-wrap w-full sm:w-auto rounded-xl bg-white border border-indigo-100 p-1 gap-1 shadow-2xs">
          <button
            type="button"
            onClick={() => onPracticeTabChange("exercises")}
            className={`flex-1 sm:flex-initial justify-center inline-flex items-center gap-1.5 px-3 sm:px-4 py-2 rounded-lg text-xs font-bold transition-all ${
              practiceTab === "exercises"
                ? "bg-gradient-to-r from-[#635BFF] to-[#4F46E5] text-white shadow-sm"
                : "text-slate-600 hover:text-indigo-700"
            }`}
          >
            <Lightbulb className="w-3.5 h-3.5 shrink-0" />
            Bài tập tự luận ({lesson.exercises.length})
          </button>
          <button
            type="button"
            onClick={() => onPracticeTabChange("quiz")}
            className={`flex-1 sm:flex-initial justify-center inline-flex items-center gap-1.5 px-3 sm:px-4 py-2 rounded-lg text-xs font-bold transition-all ${
              practiceTab === "quiz"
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
                  onClick={() => onExerciseFilterChange(f.id)}
                  className={`px-3 py-1 rounded-full text-xs font-bold transition-all ${
                    exerciseFilter === f.id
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
              onClick={onToggleAllHints}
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
            filteredExercises.map((ex, idx) => {
              const showHint = !!revealedHints[ex.id];
              const showSol = !!revealedSolutions[ex.id];
              const hintText =
                ex.hint_markdown?.trim() ||
                "Bước 1: Tóm tắt các đại lượng đề bài cho, đổi về đơn vị chuẩn SI rồi chọn công thức liên hệ trực tiếp trong phần Lý thuyết.";
              const labelText = ex.source_label || `Bài tập ${idx + 1}`;
              const isSgk = /^sgk\b|^cơ bản\b|^vận dụng\b/i.test(labelText);
              const isExtended = /mở rộng|nâng cao|tham khảo/i.test(labelText);
              const badgeCls = isSgk
                ? "text-emerald-700 bg-emerald-50 border-emerald-200"
                : isExtended
                  ? "text-violet-700 bg-violet-50 border-violet-200"
                  : "text-blue-700 bg-blue-50 border-blue-200";
              return (
                <div
                  key={ex.id}
                  className="perf-list-item border border-slate-200/90 rounded-2xl p-3.5 sm:p-5 bg-white shadow-sm hover:shadow-md transition-shadow space-y-3 min-w-0"
                >
                  <div className="flex items-center justify-between gap-2 flex-wrap">
                    <span className={`text-xs font-bold border px-3 py-1 rounded-full ${badgeCls}`}>
                      {labelText}
                    </span>
                  </div>

                  <MathText text={ex.prompt_markdown} />

                  <div className="flex flex-wrap gap-2">
                    <button
                      type="button"
                      onClick={() => onToggleHint(ex.id)}
                      className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg border border-amber-300 bg-amber-50 hover:bg-amber-100 text-amber-800 text-xs font-semibold"
                    >
                      <Lightbulb className="w-3.5 h-3.5" />
                      {showHint ? "Ẩn gợi ý" : "1. Xem gợi ý hướng giải"}
                    </button>
                    {showHint && (
                      <button
                        type="button"
                        onClick={() => onToggleSolution(ex.id)}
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
            })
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
                    onClick={onToggleOnlyWrongQuiz}
                    className={`px-2.5 py-1 rounded-lg border font-semibold ${
                      onlyWrongQuiz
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
                    onClick={onResetQuiz}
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
                            onClick={() => onInstantCheck(q.id, gradeQuizQuestionLocal(q, selectedAnswers[q.id]))}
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
                                onClick={() => onSelectAnswer(q.id, { choice: optIdx })}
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
                          onChange={(sIdx, val) => onSelectTfStatement(q.id, sIdx, val)}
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
                          onChange={(next) => onSelectAnswer(q.id, { text: next })}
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
                  onClick={onSubmitQuiz}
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
};
