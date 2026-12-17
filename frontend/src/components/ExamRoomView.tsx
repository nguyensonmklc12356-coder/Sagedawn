import React, { useCallback, useEffect, useMemo, useRef, useState } from "react";
import {
  AlertTriangle,
  ArrowLeft,
  CheckCircle2,
  Clock,
  Flag,
  FlaskConical,
  LayoutGrid,
  Save,
  Send,
  Sparkles,
  X,
  XCircle,
} from "lucide-react";
import { checkExamQuestion, saveExamDraft, submitExamAttempt } from "../api/client";
import {
  ExamAnswersMap,
  ExamAnswerValue,
  ExamAttemptStartOut,
  ExamQuestionCheckOut,
  ExamQuestionPublicOut,
  ExamShortAnswerOptions,
  ExamSubmitOut,
  SimType,
} from "../types";
import { MathText } from "./MathText";
import { OmrShortAnswerInput } from "./OmrShortAnswerInput";
import { TrueFalseMatrixInput } from "./TrueFalseMatrixInput";

interface ExamRoomViewProps {
  attempt: ExamAttemptStartOut;
  onSubmitted: (result: ExamSubmitOut) => void;
  onExitToHub: () => void;
  onOpenLab?: (
    lessonId: string | null,
    simType: SimType | null,
    preset: Record<string, unknown> | null,
    attemptId: string
  ) => void;
}

function formatClock(totalSeconds: number): string {
  const sec = Math.max(0, Math.floor(totalSeconds));
  const hrs = Math.floor(sec / 3600);
  const mins = Math.floor((sec % 3600) / 60);
  const rem = sec % 60;
  if (hrs > 0) {
    return `${String(hrs).padStart(2, "0")}:${String(mins).padStart(2, "0")}:${String(rem).padStart(2, "0")}`;
  }
  return `${String(mins).padStart(2, "0")}:${String(rem).padStart(2, "0")}`;
}

function isQuestionAnswered(q: ExamQuestionPublicOut, answers: ExamAnswersMap): boolean {
  const ans = answers[q.id];
  if (!ans) return false;
  if (q.question_type === "multiple_choice") {
    return "choice" in ans && typeof ans.choice === "number";
  }
  if (q.question_type === "true_false") {
    return "tf" in ans && Array.isArray(ans.tf) && ans.tf.some((v) => v === true || v === false);
  }
  if (q.question_type === "short_answer") {
    return "text" in ans && Boolean(ans.text?.trim());
  }
  return false;
}

export const ExamRoomView: React.FC<ExamRoomViewProps> = ({
  attempt,
  onSubmitted,
  onExitToHub,
  onOpenLab,
}) => {
  const isInstantPractice = attempt.mode === "instant_practice";
  const checkStorageKey = `sagedawn_exam_checks_${attempt.attempt_id}`;

  const [answers, setAnswers] = useState<ExamAnswersMap>(() => attempt.answers || {});
  const [flaggedIds, setFlaggedIds] = useState<string[]>(() => attempt.flagged_ids || []);
  const [remainingSeconds, setRemainingSeconds] = useState<number>(() =>
    Math.max(0, attempt.remaining_seconds)
  );
  const [timeSpentSeconds, setTimeSpentSeconds] = useState<number>(() =>
    Math.max(0, attempt.time_spent_seconds)
  );

  const [checkedMap, setCheckedMap] = useState<Record<string, ExamQuestionCheckOut>>(() => {
    if (!isInstantPractice) return {};
    try {
      const raw = sessionStorage.getItem(checkStorageKey);
      return raw ? (JSON.parse(raw) as Record<string, ExamQuestionCheckOut>) : {};
    } catch {
      return {};
    }
  });
  const [checkingId, setCheckingId] = useState<string | null>(null);
  const [checkErrorMap, setCheckErrorMap] = useState<Record<string, string>>({});

  const [saveStatus, setSaveStatus] = useState<"saved" | "saving" | "dirty" | "error">("saved");
  const [lastSavedTime, setLastSavedTime] = useState<string | null>(null);
  const [submitting, setSubmitting] = useState(false);
  const [submitError, setSubmitError] = useState<string | null>(null);
  const [showSubmitModal, setShowSubmitModal] = useState(false);
  const [mobilePaletteOpen, setMobilePaletteOpen] = useState(false);

  const autoSubmitFiredRef = useRef(false);
  const latestRef = useRef({
    answers,
    flaggedIds,
    timeSpentSeconds,
  });
  latestRef.current = { answers, flaggedIds, timeSpentSeconds };

  const questions = attempt.exam.questions;

  const answeredCount = useMemo(
    () => questions.filter((q) => isQuestionAnswered(q, answers)).length,
    [questions, answers]
  );

  const performDraftSave = useCallback(async () => {
    if (autoSubmitFiredRef.current || submitting) return;
    setSaveStatus("saving");
    try {
      const snap = latestRef.current;
      await saveExamDraft(attempt.attempt_id, {
        answers: snap.answers,
        flagged_ids: snap.flaggedIds,
        time_spent_seconds: snap.timeSpentSeconds,
      });
      setSaveStatus("saved");
      setLastSavedTime(
        new Date().toLocaleTimeString("vi-VN", {
          hour: "2-digit",
          minute: "2-digit",
          second: "2-digit",
        })
      );
    } catch {
      setSaveStatus("error");
    }
  }, [attempt.attempt_id, submitting]);

  const handleSubmit = useCallback(
    async (isAuto = false) => {
      if (submitting) return;
      if (isAuto && autoSubmitFiredRef.current) return;
      if (isAuto) {
        autoSubmitFiredRef.current = true;
      }
      setSubmitting(true);
      setSubmitError(null);
      try {
        const snap = latestRef.current;
        const result = await submitExamAttempt(attempt.attempt_id, {
          answers: snap.answers,
          flagged_ids: snap.flaggedIds,
          time_spent_seconds: snap.timeSpentSeconds,
        });
        setShowSubmitModal(false);
        try {
          sessionStorage.removeItem(checkStorageKey);
        } catch {
          // ignore storage cleanup errors
        }
        onSubmitted(result);
      } catch (err) {
        if (isAuto) autoSubmitFiredRef.current = false;
        setSubmitError(err instanceof Error ? err.message : "Không thể nộp bài thi");
      } finally {
        setSubmitting(false);
      }
    },
    [attempt.attempt_id, checkStorageKey, onSubmitted, submitting]
  );

  const handleCheckQuestion = async (q: ExamQuestionPublicOut) => {
    if (!isInstantPractice || checkingId) return;
    setCheckingId(q.id);
    setCheckErrorMap((prev) => {
      const next = { ...prev };
      delete next[q.id];
      return next;
    });

    const cur = answers[q.id];
    const answerPayload: ExamAnswerValue =
      cur ??
      (q.question_type === "true_false"
        ? { tf: [null, null, null, null] }
        : q.question_type === "short_answer"
          ? { text: "" }
          : ({} as ExamAnswerValue));

    try {
      const res = await checkExamQuestion(attempt.attempt_id, q.id, answerPayload);
      setCheckedMap((prev) => {
        const next = { ...prev, [q.id]: res };
        try {
          sessionStorage.setItem(checkStorageKey, JSON.stringify(next));
        } catch {
          // ignore quota error
        }
        return next;
      });
      setSaveStatus("saved");
    } catch (err) {
      setCheckErrorMap((prev) => ({
        ...prev,
        [q.id]: err instanceof Error ? err.message : "Không thể kiểm tra câu hỏi",
      }));
    } finally {
      setCheckingId(null);
    }
  };

  // 1-second timer: countdown + auto-submit ONLY for timed_mock; elapsed timer for instant_practice
  useEffect(() => {
    const id = window.setInterval(() => {
      setTimeSpentSeconds((prev) => prev + 1);
      if (!isInstantPractice) {
        setRemainingSeconds((prev) => {
          if (prev <= 1) {
            return 0;
          }
          return prev - 1;
        });
      }
    }, 1000);
    return () => window.clearInterval(id);
  }, [isInstantPractice]);

  useEffect(() => {
    if (!isInstantPractice && remainingSeconds <= 0 && !autoSubmitFiredRef.current) {
      void handleSubmit(true);
    }
  }, [isInstantPractice, remainingSeconds, handleSubmit]);

  // Periodic autosave every 15 seconds
  useEffect(() => {
    const id = window.setInterval(() => {
      void performDraftSave();
    }, 15000);
    return () => window.clearInterval(id);
  }, [performDraftSave]);

  // Debounced autosave 1.5s after answer/flag change
  const firstRenderRef = useRef(true);
  useEffect(() => {
    if (firstRenderRef.current) {
      firstRenderRef.current = false;
      return;
    }
    setSaveStatus("dirty");
    const timer = window.setTimeout(() => {
      void performDraftSave();
    }, 1500);
    return () => window.clearTimeout(timer);
  }, [answers, flaggedIds, performDraftSave]);

  const toggleFlag = (qId: string) => {
    setFlaggedIds((prev) =>
      prev.includes(qId) ? prev.filter((id) => id !== qId) : [...prev, qId]
    );
  };

  const setMcAnswer = (qId: string, choice: 0 | 1 | 2 | 3) => {
    setAnswers((prev) => ({
      ...prev,
      [qId]: { choice },
    }));
  };

  const setTfAnswer = (qId: string, subIdx: number, val: boolean) => {
    setAnswers((prev) => {
      const existing = prev[qId];
      const curTf: [boolean | null, boolean | null, boolean | null, boolean | null] =
        existing && "tf" in existing && Array.isArray(existing.tf)
          ? [...existing.tf] as [boolean | null, boolean | null, boolean | null, boolean | null]
          : [null, null, null, null];
      curTf[subIdx] = val;
      return {
        ...prev,
        [qId]: { tf: curTf },
      };
    });
  };

  const setShortAnswer = (qId: string, text: string) => {
    setAnswers((prev) => ({
      ...prev,
      [qId]: { text },
    }));
  };

  const scrollToQuestion = (qId: string) => {
    setMobilePaletteOpen(false);
    document.getElementById(`exam-q-${qId}`)?.scrollIntoView({
      behavior: "smooth",
      block: "center",
    });
  };

  const handleExit = async () => {
    await performDraftSave();
    onExitToHub();
  };

  const partGroups = useMemo(() => {
    const p1 = questions.filter((q) => q.question_type === "multiple_choice");
    const p2 = questions.filter((q) => q.question_type === "true_false");
    const p3 = questions.filter((q) => q.question_type === "short_answer");
    return [
      { key: "p1", title: "Phần I · Câu hỏi trắc nghiệm nhiều phương án lựa chọn", items: p1 },
      { key: "p2", title: "Phần II · Câu hỏi trắc nghiệm Đúng / Sai (a, b, c, d)", items: p2 },
      { key: "p3", title: "Phần III · Câu hỏi trắc nghiệm trả lời ngắn (Nhập số)", items: p3 },
    ].filter((g) => g.items.length > 0);
  }, [questions]);

  const timerTone =
    remainingSeconds <= 60
      ? "bg-rose-600 text-white border-rose-700 animate-pulse"
      : remainingSeconds <= 300
        ? "bg-amber-100 text-amber-900 border-amber-300"
        : "bg-indigo-50 text-indigo-900 border-indigo-200";

  const paletteContent = (
    <div className="space-y-3">
      <div className="flex items-center justify-between">
        <span className="text-xs font-extrabold uppercase tracking-wider text-slate-700">
          Bảng câu hỏi ({answeredCount}/{questions.length})
        </span>
        {flaggedIds.length > 0 && (
          <span className="px-2 py-0.5 rounded-full bg-amber-100 text-amber-800 text-[10px] font-bold">
            {flaggedIds.length} xem lại
          </span>
        )}
      </div>

      <div className="grid grid-cols-5 sm:grid-cols-6 gap-1.5">
        {questions.map((q, idx) => {
          const answered = isQuestionAnswered(q, answers);
          const flagged = flaggedIds.includes(q.id);
          return (
            <button
              key={q.id}
              type="button"
              onClick={() => scrollToQuestion(q.id)}
              title={`Câu ${idx + 1}${flagged ? " (Đánh dấu xem lại)" : ""}`}
              className={`relative h-8 rounded-lg border text-xs font-mono-num font-bold transition-all ${
                answered
                  ? "bg-indigo-600 text-white border-indigo-600"
                  : "bg-slate-50 text-slate-700 border-slate-200 hover:border-indigo-400"
              }`}
            >
              {idx + 1}
              {flagged && (
                <span className="absolute -top-1 -right-1 w-2.5 h-2.5 rounded-full bg-amber-400 border border-white" />
              )}
            </button>
          );
        })}
      </div>

      <div className="pt-2 border-t border-slate-100 flex flex-wrap gap-2 text-[10px] text-slate-600">
        <span className="inline-flex items-center gap-1">
          <span className="w-2.5 h-2.5 rounded bg-indigo-600" />
          Đã làm
        </span>
        <span className="inline-flex items-center gap-1">
          <span className="w-2.5 h-2.5 rounded bg-slate-100 border border-slate-300" />
          Chưa làm
        </span>
        <span className="inline-flex items-center gap-1">
          <span className="w-2.5 h-2.5 rounded-full bg-amber-400" />
          Xem lại
        </span>
      </div>

      <button
        type="button"
        onClick={() => setShowSubmitModal(true)}
        disabled={submitting}
        className={`w-full py-2.5 rounded-xl text-white text-xs font-bold flex items-center justify-center gap-1.5 shadow-md ${
          isInstantPractice
            ? "bg-gradient-to-r from-emerald-600 to-teal-600 hover:brightness-105"
            : "bg-gradient-to-r from-indigo-600 to-blue-600 hover:brightness-105"
        }`}
      >
        <Send className="w-3.5 h-3.5" />
        {isInstantPractice ? "Tổng kết buổi luyện" : "Nộp bài thi"}
      </button>
    </div>
  );

  return (
    <div className="max-w-7xl mx-auto px-3 sm:px-6 py-4 space-y-4 min-w-0">
      {/* Sticky Exam Room Top Bar */}
      <div className="sticky top-[calc(3.5rem+env(safe-area-inset-top))] lg:top-[calc(4rem+env(safe-area-inset-top))] z-30 bg-white/95 backdrop-blur-md border border-indigo-100 rounded-2xl p-3 sm:px-4 shadow-md flex flex-col sm:flex-row sm:items-center sm:justify-between gap-2.5 min-w-0">
        <div className="flex items-center gap-2.5 min-w-0 w-full sm:flex-1">
          <button
            type="button"
            onClick={() => void handleExit()}
            className="inline-flex items-center gap-1 px-2.5 py-1.5 rounded-xl bg-slate-100 hover:bg-slate-200 text-slate-700 text-xs font-bold shrink-0"
          >
            <ArrowLeft className="w-3.5 h-3.5" />
            <span className="hidden sm:inline">Lưu &amp; Thoát</span>
          </button>
          <div className="min-w-0 flex-1">
            <div className="flex items-center gap-2 min-w-0">
              <h1 className="font-display font-extrabold text-sm sm:text-base text-slate-900 truncate">
                {attempt.exam.title}
              </h1>
              <span
                className={`hidden md:inline-flex items-center gap-1 px-2 py-0.5 rounded-full text-[10px] font-bold border shrink-0 ${
                  isInstantPractice
                    ? "bg-emerald-50 text-emerald-700 border-emerald-200"
                    : "bg-indigo-50 text-indigo-700 border-indigo-200"
                }`}
              >
                {isInstantPractice ? "Luyện tập tức thì" : "Thi thử bấm giờ"}
              </span>
            </div>
            <div className="flex flex-wrap items-center gap-x-2 gap-y-0.5 text-[11px] text-slate-500">
              <span className="whitespace-nowrap">
                Đã trả lời{" "}
                <strong className="font-mono-num text-indigo-700">
                  {answeredCount}/{questions.length}
                </strong>{" "}
                câu
              </span>
              <span aria-hidden="true">·</span>
              <span
                data-testid="autosave-status"
                className={`whitespace-nowrap ${
                  saveStatus === "error"
                    ? "text-rose-600 font-semibold"
                    : saveStatus === "saving"
                      ? "text-indigo-600 font-semibold"
                      : "text-emerald-700 font-semibold"
                }`}
              >
                {saveStatus === "saving"
                  ? "Đang tự lưu..."
                  : saveStatus === "dirty"
                    ? "Chờ lưu..."
                    : saveStatus === "error"
                      ? "Lỗi tự lưu"
                      : lastSavedTime
                        ? `Đã tự lưu (${lastSavedTime})`
                        : "Tự lưu mỗi 15s"}
              </span>
            </div>
          </div>
        </div>

        <div className="flex items-center justify-between sm:justify-end gap-2 shrink-0 w-full sm:w-auto pt-1.5 sm:pt-0 border-t sm:border-t-0 border-slate-100">
          {isInstantPractice ? (
            <div
              data-testid="exam-elapsed-timer"
              className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl border bg-emerald-50 text-emerald-800 border-emerald-200 font-mono-num text-sm font-extrabold"
            >
              <Sparkles className="w-4 h-4 shrink-0 text-emerald-600" />
              <span>{formatClock(timeSpentSeconds)}</span>
            </div>
          ) : (
            <div
              data-testid="exam-countdown"
              className={`inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl border font-mono-num text-sm font-extrabold ${timerTone}`}
            >
              <Clock className="w-4 h-4 shrink-0" />
              <span>{formatClock(remainingSeconds)}</span>
            </div>
          )}

          <button
            type="button"
            onClick={() => void performDraftSave()}
            title="Lưu nháp ngay"
            className="hidden sm:inline-flex items-center gap-1 px-3 py-1.5 rounded-xl border border-slate-200 bg-white hover:bg-slate-50 text-xs font-bold text-slate-700"
          >
            <Save className="w-3.5 h-3.5 text-indigo-600" />
            Lưu nháp
          </button>

          <button
            type="button"
            onClick={() => setMobilePaletteOpen((v) => !v)}
            className="lg:hidden inline-flex items-center gap-1 px-2.5 py-1.5 rounded-xl border border-slate-200 bg-slate-50 text-xs font-bold text-slate-800"
          >
            <LayoutGrid className="w-3.5 h-3.5 text-indigo-600" />
            <span>
              {answeredCount}/{questions.length}
            </span>
          </button>

          <button
            type="button"
            onClick={() => setShowSubmitModal(true)}
            disabled={submitting}
            className={`inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-xl text-white text-xs font-bold shadow-sm disabled:opacity-50 ${
              isInstantPractice
                ? "bg-emerald-600 hover:bg-emerald-700"
                : "bg-indigo-600 hover:bg-indigo-700"
            }`}
          >
            <Send className="w-3.5 h-3.5" />
            {isInstantPractice ? "Tổng kết buổi luyện" : "Nộp bài"}
          </button>
        </div>
      </div>

      {submitError && (
        <div className="p-3 rounded-xl bg-rose-50 border border-rose-200 text-xs font-semibold text-rose-700">
          {submitError}
        </div>
      )}

      {/* Mobile Collapsible Question Palette */}
      {mobilePaletteOpen && (
        <div className="lg:hidden bg-white border border-indigo-100 rounded-2xl p-4 shadow-md">
          {paletteContent}
        </div>
      )}

      <div className="grid lg:grid-cols-12 gap-5 items-start">
        {/* Left / Main Questions Column */}
        <div className="lg:col-span-9 space-y-6 min-w-0">
          {partGroups.map((group) => (
            <div key={group.key} className="space-y-3.5">
              <div className="px-4 py-2.5 rounded-2xl bg-gradient-to-r from-indigo-600 to-blue-600 text-white font-display font-bold text-xs sm:text-sm shadow-sm">
                {group.title}
              </div>

              {group.items.map((q) => {
                const globalIndex = questions.findIndex((item) => item.id === q.id) + 1;
                const flagged = flaggedIds.includes(q.id);
                const ans = answers[q.id];
                const checkedRes = isInstantPractice ? checkedMap[q.id] : undefined;
                const checkErr = isInstantPractice ? checkErrorMap[q.id] : undefined;

                return (
                  <div
                    key={q.id}
                    id={`exam-q-${q.id}`}
                    data-question-id={q.id}
                    data-question-type={q.question_type}
                    className={`rounded-2xl bg-white border p-3.5 sm:p-5 shadow-xs space-y-3.5 transition-colors min-w-0 break-words ${
                      flagged ? "border-amber-400 ring-1 ring-amber-200" : "border-slate-200"
                    }`}
                  >
                    <div className="flex flex-wrap items-center justify-between gap-2">
                      <div className="flex items-center gap-2 flex-wrap">
                        <span className="px-2.5 py-0.5 rounded-lg bg-slate-900 text-white font-mono-num text-xs font-bold">
                          Câu {globalIndex}
                        </span>
                        <span className="px-2 py-0.5 rounded-md bg-indigo-50 text-indigo-700 border border-indigo-200 text-[11px] font-bold">
                          {q.points} điểm
                        </span>
                        <span className="text-xs text-slate-500">{q.chapter}</span>
                      </div>

                      <button
                        type="button"
                        onClick={() => toggleFlag(q.id)}
                        className={`inline-flex items-center gap-1 px-2.5 py-1 rounded-lg border text-xs font-bold transition-colors ${
                          flagged
                            ? "bg-amber-100 border-amber-300 text-amber-900"
                            : "bg-slate-50 border-slate-200 text-slate-600 hover:bg-amber-50"
                        }`}
                      >
                        <Flag className={`w-3.5 h-3.5 ${flagged ? "fill-amber-500 text-amber-600" : ""}`} />
                        {flagged ? "Đã đánh dấu xem lại" : "Xem lại"}
                      </button>
                    </div>

                    <MathText text={q.prompt_markdown} />

                    {/* Format 1: Multiple Choice (A, B, C, D) */}
                    {q.question_type === "multiple_choice" && Array.isArray(q.options) && (
                      <div className="grid sm:grid-cols-2 gap-2.5">
                        {q.options.map((opt, optIdx) => {
                          const chosen = ans && "choice" in ans ? ans.choice === optIdx : false;
                          const correctIdx =
                            checkedRes && "index" in checkedRes.correct_answer
                              ? checkedRes.correct_answer.index
                              : -1;
                          let cls =
                            "border-slate-200 bg-white hover:bg-slate-50 text-slate-800";
                          let badgeCls = "bg-slate-100 text-slate-700";

                          if (checkedRes) {
                            if (optIdx === correctIdx) {
                              cls =
                                "border-emerald-500 bg-emerald-50 text-emerald-950 ring-1 ring-emerald-200";
                              badgeCls = "bg-emerald-600 text-white";
                            } else if (chosen && optIdx !== correctIdx) {
                              cls = "border-rose-400 bg-rose-50 text-rose-950";
                              badgeCls = "bg-rose-500 text-white";
                            }
                          } else if (chosen) {
                            cls =
                              "border-indigo-600 bg-indigo-50 text-indigo-950 ring-1 ring-indigo-300";
                            badgeCls = "bg-indigo-600 text-white";
                          }

                          return (
                            <button
                              key={optIdx}
                              type="button"
                              onClick={() => setMcAnswer(q.id, optIdx as 0 | 1 | 2 | 3)}
                              className={`w-full text-left px-3.5 py-2.5 rounded-xl border text-sm transition-all flex items-start gap-2.5 ${cls}`}
                            >
                              <span
                                className={`font-mono-num font-bold text-xs w-6 h-6 rounded-md flex items-center justify-center shrink-0 mt-0.5 ${badgeCls}`}
                              >
                                {String.fromCharCode(65 + optIdx)}
                              </span>
                              <MathText text={opt} className="flex-1 min-w-0 break-words !text-sm" />
                            </button>
                          );
                        })}
                      </div>
                    )}

                    {/* Format 2: True / False 4 rows a-b-c-d */}
                    {q.question_type === "true_false" && Array.isArray(q.options) && (
                      <TrueFalseMatrixInput
                        statements={q.options}
                        values={
                          ans && "tf" in ans && Array.isArray(ans.tf)
                            ? ans.tf
                            : [null, null, null, null]
                        }
                        onChange={(sIdx, val) => setTfAnswer(q.id, sIdx, val)}
                        points={q.points}
                        reviewCorrectValues={
                          checkedRes && "values" in checkedRes.correct_answer
                            ? checkedRes.correct_answer.values
                            : null
                        }
                      />
                    )}

                    {/* Format 3: Short Answer 4-cell OMR numeric input */}
                    {q.question_type === "short_answer" && (
                      <OmrShortAnswerInput
                        value={ans && "text" in ans ? ans.text : ""}
                        onChange={(next) => setShortAnswer(q.id, next)}
                        unit={(q.options as ExamShortAnswerOptions | null)?.unit}
                        placeholder={
                          (q.options as ExamShortAnswerOptions | null)?.placeholder ||
                          "VD: -1,5 hoặc 12,8"
                        }
                      />
                    )}

                    {/* Instant Practice Mode: Per-Question Immediate Check & Explanation */}
                    {isInstantPractice && (
                      <div className="pt-2 border-t border-slate-100 space-y-2.5">
                        <div className="flex flex-wrap items-center gap-2">
                          <button
                            type="button"
                            disabled={checkingId === q.id}
                            onClick={() => void handleCheckQuestion(q)}
                            className="inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-xl bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-bold shadow-2xs disabled:opacity-50"
                          >
                            <CheckCircle2 className="w-3.5 h-3.5" />
                            {checkingId === q.id ? "Đang kiểm tra..." : "Kiểm tra ngay"}
                          </button>

                          {checkedRes && (
                            <span
                              className={`inline-flex items-center gap-1 px-2.5 py-1 rounded-full text-xs font-bold ${
                                checkedRes.is_correct
                                  ? "bg-emerald-100 text-emerald-800"
                                  : checkedRes.earned_points > 0
                                    ? "bg-amber-100 text-amber-800"
                                    : "bg-rose-100 text-rose-800"
                              }`}
                            >
                              {checkedRes.is_correct ? (
                                <CheckCircle2 className="w-3.5 h-3.5" />
                              ) : (
                                <XCircle className="w-3.5 h-3.5" />
                              )}
                              {checkedRes.earned_points.toFixed(2)}/{checkedRes.max_points.toFixed(2)} đ
                            </span>
                          )}

                          {checkedRes &&
                            (checkedRes.lab_sim_type ||
                              checkedRes.lab_lesson_id ||
                              q.lab_sim_type ||
                              q.lab_lesson_id) &&
                            onOpenLab && (
                              <button
                                type="button"
                                onClick={() =>
                                  onOpenLab(
                                    checkedRes.lab_lesson_id ?? q.lab_lesson_id,
                                    checkedRes.lab_sim_type ?? q.lab_sim_type,
                                    checkedRes.lab_preset_json ?? null,
                                    attempt.attempt_id
                                  )
                                }
                                className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-gradient-to-r from-orange-500 to-amber-500 hover:brightness-105 text-white text-xs font-bold shadow-2xs"
                              >
                                <FlaskConical className="w-3.5 h-3.5" />
                                Mở Lab kiểm chứng
                              </button>
                            )}
                        </div>

                        {checkErr && (
                          <div className="p-2.5 rounded-xl bg-rose-50 border border-rose-200 text-xs font-semibold text-rose-700">
                            {checkErr}
                          </div>
                        )}

                        {checkedRes && (
                          <div
                            className={`rounded-xl border p-3.5 space-y-2 ${
                              checkedRes.is_correct
                                ? "bg-emerald-50/70 border-emerald-200"
                                : checkedRes.earned_points > 0
                                  ? "bg-amber-50/70 border-amber-200"
                                  : "bg-slate-50 border-slate-200"
                            }`}
                          >
                            {q.question_type === "short_answer" &&
                              "accepted" in checkedRes.correct_answer && (
                                <div className="text-xs font-bold text-emerald-800">
                                  Đáp án chuẩn:{" "}
                                  <span className="font-mono-num">
                                    {checkedRes.correct_answer.accepted?.length
                                      ? checkedRes.correct_answer.accepted.join(" hoặc ")
                                      : checkedRes.correct_answer.numeric_value}
                                  </span>
                                </div>
                              )}
                            {checkedRes.explanation_markdown && (
                              <div className="space-y-1">
                                <div className="text-[11px] font-extrabold uppercase tracking-wide text-indigo-700">
                                  Giải thích chi tiết
                                </div>
                                <MathText
                                  text={checkedRes.explanation_markdown}
                                  className="!text-sm"
                                />
                              </div>
                            )}
                          </div>
                        )}
                      </div>
                    )}
                  </div>
                );
              })}
            </div>
          ))}

          {/* Bottom Submit CTA */}
          <div className="rounded-2xl bg-white border border-indigo-100 p-4 flex flex-wrap items-center justify-between gap-3 shadow-xs">
            <div className="text-xs text-slate-600">
              Bạn đã hoàn thành{" "}
              <strong className="font-mono-num text-indigo-700">
                {answeredCount}/{questions.length}
              </strong>{" "}
              câu hỏi.
              {flaggedIds.length > 0 && ` Còn ${flaggedIds.length} câu đang đánh dấu xem lại.`}
            </div>
            <button
              type="button"
              onClick={() => setShowSubmitModal(true)}
              disabled={submitting}
              className={`inline-flex items-center gap-2 px-5 py-2.5 rounded-xl text-white text-sm font-bold shadow-md hover:brightness-105 disabled:opacity-50 ${
                isInstantPractice
                  ? "bg-gradient-to-r from-emerald-600 to-teal-600"
                  : "bg-gradient-to-r from-indigo-600 to-blue-600"
              }`}
            >
              <CheckCircle2 className="w-4 h-4" />
              {isInstantPractice ? "Tổng kết buổi luyện" : "Hoàn thành & Nộp bài"}
            </button>
          </div>
        </div>

        {/* Desktop Right Sticky Navigator */}
        <aside className="hidden lg:block lg:col-span-3 sticky top-36 bg-white border border-indigo-100 rounded-2xl p-4 shadow-sm">
          {paletteContent}
        </aside>
      </div>

      {/* Submit Confirmation Modal */}
      {showSubmitModal && (
        <div className="fixed inset-0 z-50 bg-slate-900/55 flex items-center justify-center p-4">
          <div className="w-full max-w-md rounded-3xl bg-white border border-indigo-100 shadow-2xl p-4 sm:p-6 space-y-4">
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-2">
                <AlertTriangle className="w-5 h-5 text-amber-500" />
                <h3 className="font-display font-bold text-lg text-slate-900">
                  {isInstantPractice ? "Xác nhận tổng kết buổi luyện" : "Xác nhận nộp bài thi"}
                </h3>
              </div>
              <button
                type="button"
                onClick={() => setShowSubmitModal(false)}
                className="p-1.5 rounded-full bg-slate-100 hover:bg-slate-200 text-slate-600"
              >
                <X className="w-4 h-4" />
              </button>
            </div>

            <div className="rounded-2xl bg-slate-50 border border-slate-200 p-4 space-y-2 text-xs text-slate-700">
              <div className="flex justify-between">
                <span>Số câu đã trả lời:</span>
                <strong className="font-mono-num text-indigo-700">
                  {answeredCount}/{questions.length}
                </strong>
              </div>
              <div className="flex justify-between">
                <span>Số câu còn bỏ trống:</span>
                <strong className="font-mono-num text-rose-600">
                  {questions.length - answeredCount}
                </strong>
              </div>
              <div className="flex justify-between">
                <span>Đánh dấu xem lại:</span>
                <strong className="font-mono-num text-amber-700">{flaggedIds.length}</strong>
              </div>
              <div className="flex justify-between">
                <span>{isInstantPractice ? "Thời gian đã luyện:" : "Thời gian còn lại:"}</span>
                <strong className="font-mono-num text-slate-900">
                  {formatClock(isInstantPractice ? timeSpentSeconds : remainingSeconds)}
                </strong>
              </div>
            </div>

            <div className="flex items-center gap-2.5">
              <button
                type="button"
                onClick={() => setShowSubmitModal(false)}
                className="flex-1 py-2.5 rounded-xl border border-slate-200 bg-white hover:bg-slate-50 text-slate-700 text-xs font-bold"
              >
                Làm tiếp
              </button>
              <button
                type="button"
                disabled={submitting}
                onClick={() => void handleSubmit(false)}
                className={`flex-1 py-2.5 rounded-xl text-white text-xs font-bold shadow-sm disabled:opacity-50 ${
                  isInstantPractice
                    ? "bg-emerald-600 hover:bg-emerald-700"
                    : "bg-indigo-600 hover:bg-indigo-700"
                }`}
              >
                {submitting
                  ? "Đang chấm điểm..."
                  : isInstantPractice
                    ? "Tổng kết buổi luyện"
                    : "Xác nhận nộp bài"}
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
