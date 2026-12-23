import React, { useMemo, useState } from "react";
import {
  ArrowLeft,
  Award,
  BarChart3,
  CheckCircle2,
  Clock,
  FlaskConical,
  RotateCcw,
  Target,
  XCircle,
} from "lucide-react";
import { ExamBreakdownItem, ExamMode, ExamSubmitOut, SimType } from "../types";
import { MathText } from "./MathText";

interface ExamResultViewProps {
  result: ExamSubmitOut;
  onBackToHub: () => void;
  onRetryExam: (examId: string, mode?: ExamMode) => void;
  onOpenLab: (
    lessonId: string | null,
    simType: SimType | null,
    preset: Record<string, unknown> | null,
    attemptId: string
  ) => void;
}

type BreakdownFilter = "all" | "wrong" | "with_lab";

function formatDuration(sec: number): string {
  const s = Math.max(0, Math.floor(sec));
  const m = Math.floor(s / 60);
  const rem = s % 60;
  return `${String(m).padStart(2, "0")}:${String(rem).padStart(2, "0")}`;
}

const PART_LABELS: Record<string, string> = {
  multiple_choice: "Phần I · Trắc nghiệm 4 lựa chọn",
  true_false: "Phần II · Đúng / Sai (4 ý a-b-c-d)",
  short_answer: "Phần III · Trả lời ngắn",
};

export const ExamResultView: React.FC<ExamResultViewProps> = ({
  result,
  onBackToHub,
  onRetryExam,
  onOpenLab,
}) => {
  const [filter, setFilter] = useState<BreakdownFilter>("all");

  const filteredItems = useMemo(() => {
    if (filter === "wrong") {
      return result.breakdown.filter((item) => !item.is_correct);
    }
    if (filter === "with_lab") {
      return result.breakdown.filter((item) => Boolean(item.lab_sim_type || item.lab_lesson_id));
    }
    return result.breakdown;
  }, [result.breakdown, filter]);

  const labCount = useMemo(
    () => result.breakdown.filter((b) => Boolean(b.lab_sim_type || b.lab_lesson_id)).length,
    [result.breakdown]
  );

  const partSummary = useMemo(() => {
    const groups: {
      key: "multiple_choice" | "true_false" | "short_answer";
      label: string;
      earned: number;
      possible: number;
      correct: number;
      total: number;
    }[] = [
      { key: "multiple_choice", label: "Phần I · Trắc nghiệm", earned: 0, possible: 0, correct: 0, total: 0 },
      { key: "true_false", label: "Phần II · Đúng / Sai", earned: 0, possible: 0, correct: 0, total: 0 },
      { key: "short_answer", label: "Phần III · Trả lời ngắn", earned: 0, possible: 0, correct: 0, total: 0 },
    ];
    for (const item of result.breakdown) {
      const target = groups.find((g) => g.key === item.question_type);
      if (!target) continue;
      target.earned += item.earned_points;
      target.possible += item.max_points;
      target.total += 1;
      if (item.is_correct) target.correct += 1;
    }
    return groups.filter((g) => g.total > 0);
  }, [result.breakdown]);

  const scoreTone =
    result.percentage >= 80
      ? "from-emerald-600 via-teal-600 to-cyan-600"
      : result.percentage >= 50
        ? "from-indigo-600 via-blue-600 to-sky-500"
        : "from-amber-500 via-orange-500 to-rose-500";

  const renderQuestionReview = (item: ExamBreakdownItem) => {
    const qType = item.question_type;

    if (qType === "multiple_choice") {
      const options = Array.isArray(item.options) ? item.options : [];
      const correctIdx =
        "index" in item.correct_answer ? item.correct_answer.index : -1;
      const studentChoice =
        item.student_answer && "choice" in item.student_answer
          ? item.student_answer.choice
          : null;

      return (
        <div className="grid sm:grid-cols-2 gap-2">
          {options.map((opt, optIdx) => {
            const isCorrectOpt = optIdx === correctIdx;
            const isChosen = optIdx === studentChoice;
            let cls = "border-slate-200 bg-white text-slate-700";
            if (isCorrectOpt) {
              cls = "border-emerald-500 bg-emerald-50 text-emerald-950 ring-1 ring-emerald-200";
            } else if (isChosen && !isCorrectOpt) {
              cls = "border-rose-400 bg-rose-50 text-rose-950";
            }
            return (
              <div
                key={optIdx}
                className={`px-3.5 py-2.5 rounded-xl border text-sm flex items-start gap-2.5 ${cls}`}
              >
                <span
                  className={`font-mono-num font-bold text-xs w-6 h-6 rounded-md flex items-center justify-center shrink-0 mt-0.5 ${
                    isCorrectOpt
                      ? "bg-emerald-600 text-white"
                      : isChosen
                        ? "bg-rose-500 text-white"
                        : "bg-slate-100 text-slate-700"
                  }`}
                >
                  {String.fromCharCode(65 + optIdx)}
                </span>
                <MathText text={opt} className="flex-1 min-w-0 break-words !text-sm" />
              </div>
            );
          })}
        </div>
      );
    }

    if (qType === "true_false") {
      const statements = Array.isArray(item.options) ? item.options : [];
      const correctVals =
        "values" in item.correct_answer ? item.correct_answer.values : [false, false, false, false];
      const studentVals =
        item.student_answer && "tf" in item.student_answer
          ? item.student_answer.tf
          : [null, null, null, null];

      return (
        <div className="space-y-2">
          {statements.map((stmt, sIdx) => {
            const sChoice = studentVals[sIdx];
            const cVal = correctVals[sIdx];
            const matched = sChoice !== null && sChoice !== undefined && Boolean(sChoice) === Boolean(cVal);
            return (
              <div
                key={sIdx}
                className={`rounded-xl border p-3 flex flex-col sm:flex-row sm:items-center justify-between gap-2.5 ${
                  matched
                    ? "bg-emerald-50/70 border-emerald-200"
                    : "bg-rose-50/60 border-rose-200"
                }`}
              >
                <div className="flex items-start gap-2 min-w-0 flex-1">
                  <span className="font-mono-num font-bold text-xs px-2 py-0.5 rounded bg-white border border-slate-200 text-slate-800 shrink-0 mt-0.5">
                    {String.fromCharCode(97 + sIdx)})
                  </span>
                  <MathText text={stmt} className="flex-1 min-w-0 break-words !text-sm" />
                </div>

                <div className="flex items-center gap-2 text-xs shrink-0 flex-wrap">
                  <span className="px-2.5 py-1 rounded-lg bg-white border border-slate-200 font-semibold text-slate-700">
                    Bạn chọn:{" "}
                    <strong className={matched ? "text-emerald-700" : "text-rose-600"}>
                      {sChoice === true ? "Đúng" : sChoice === false ? "Sai" : "Bỏ trống"}
                    </strong>
                  </span>
                  <span className="px-2.5 py-1 rounded-lg bg-emerald-600 text-white font-bold">
                    Đáp án: {cVal ? "Đúng" : "Sai"}
                  </span>
                </div>
              </div>
            );
          })}
        </div>
      );
    }

    // short_answer
    const studentText =
      item.student_answer && "text" in item.student_answer
        ? item.student_answer.text?.trim() || "(Bỏ trống)"
        : "(Bỏ trống)";
    const acceptedList =
      "accepted" in item.correct_answer && item.correct_answer.accepted?.length > 0
        ? item.correct_answer.accepted.join(" hoặc ")
        : "numeric_value" in item.correct_answer
          ? String(item.correct_answer.numeric_value)
          : "";

    return (
      <div className="grid sm:grid-cols-2 gap-2.5 text-sm">
        <div
          className={`p-3 rounded-xl border ${
            item.is_correct
              ? "bg-emerald-50 border-emerald-200 text-emerald-950"
              : "bg-rose-50 border-rose-200 text-rose-950"
          }`}
        >
          <div className="text-[11px] font-bold uppercase opacity-75">Câu trả lời của bạn</div>
          <div className="font-mono-num font-bold text-base mt-0.5">{studentText}</div>
        </div>
        <div className="p-3 rounded-xl border bg-emerald-50 border-emerald-200 text-emerald-950">
          <div className="text-[11px] font-bold uppercase text-emerald-700">Đáp án chuẩn</div>
          <div className="font-mono-num font-bold text-base mt-0.5 text-emerald-800">{acceptedList}</div>
        </div>
      </div>
    );
  };

  return (
    <div className="max-w-6xl mx-auto px-3 sm:px-7 py-5 space-y-5 min-w-0">
      {/* Top Action Bar */}
      <div className="flex flex-wrap items-center justify-between gap-3">
        <button
          type="button"
          onClick={onBackToHub}
          className="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-full pill-3d-glass text-xs font-bold text-[#0F2152]"
        >
          <ArrowLeft className="w-3.5 h-3.5 text-indigo-600" />
          Về kho đề thi
        </button>

        <button
          type="button"
          onClick={() => onRetryExam(result.exam_id, result.mode)}
          className="inline-flex items-center gap-1.5 px-4 py-2 rounded-full bg-white hover:bg-indigo-50 border border-indigo-200 text-indigo-700 text-xs font-bold shadow-xs"
        >
          <RotateCcw className="w-3.5 h-3.5" />
          Làm lại đề này
        </button>
      </div>

      {/* Score Summary Hero */}
      <section className={`rounded-[26px] bg-gradient-to-br ${scoreTone} text-white p-5 sm:p-7 shadow-xl`}>
        <div className="flex flex-col md:flex-row md:items-center justify-between gap-5">
          <div className="space-y-2 max-w-2xl">
            <div className="flex flex-wrap items-center gap-2">
              <div className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-white/20 backdrop-blur-xs text-xs font-bold">
                <Award className="w-3.5 h-3.5" />
                Kết quả bài thi chuẩn GDPT 2018 · Lớp {result.grade}
              </div>
              <span className="inline-flex items-center px-3 py-1 rounded-full bg-slate-900/25 border border-white/25 text-xs font-bold">
                {result.mode === "instant_practice"
                  ? "Chế độ: Luyện tập tức thì"
                  : "Chế độ: Thi thử bấm giờ"}
              </span>
            </div>
            <h1 className="font-display text-xl sm:text-2xl font-extrabold leading-snug">
              {result.exam_title}
            </h1>
            <p className="text-xs sm:text-sm text-white/90">
              Hoàn thành lúc {new Date(result.submitted_at).toLocaleString("vi-VN")} · Thời gian làm bài{" "}
              <strong className="font-mono-num">{formatDuration(result.time_spent_seconds)}</strong>
            </p>
          </div>

          <div className="grid grid-cols-1 sm:grid-cols-3 gap-2.5 sm:gap-3 shrink-0 min-w-0">
            <div className="rounded-2xl bg-white/18 backdrop-blur-xs border border-white/25 px-3.5 py-3 text-center min-w-0">
              <div className="text-[11px] font-semibold text-white/85">Điểm số</div>
              <div className="font-display font-extrabold text-2xl sm:text-3xl font-mono-num mt-0.5">
                {result.score.toFixed(2)}
              </div>
              <div className="text-[10px] text-white/80">/ {result.max_score} điểm</div>
            </div>
            <div className="rounded-2xl bg-white/18 backdrop-blur-xs border border-white/25 px-3.5 py-3 text-center min-w-0">
              <div className="text-[11px] font-semibold text-white/85">Đạt trọn câu</div>
              <div className="font-display font-extrabold text-2xl sm:text-3xl font-mono-num mt-0.5">
                {result.correct_count}/{result.total_questions}
              </div>
              <div className="text-[10px] text-white/80">{result.percentage}%</div>
            </div>
            <div className="rounded-2xl bg-white/18 backdrop-blur-xs border border-white/25 px-3.5 py-3 text-center min-w-0">
              <div className="text-[11px] font-semibold text-white/85">Thời gian</div>
              <div className="font-display font-extrabold text-xl sm:text-2xl font-mono-num mt-1">
                {formatDuration(result.time_spent_seconds)}
              </div>
              <div className="text-[10px] text-white/80 flex items-center justify-center gap-1 mt-0.5">
                <Clock className="w-3 h-3" />
                đã dùng
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* 3-Part Score Breakdown Summary */}
      {partSummary.length > 0 && (
        <section className="grid sm:grid-cols-3 gap-3">
          {partSummary.map((part) => (
            <div
              key={part.key}
              className="glass-card-3d rounded-2xl p-4 flex items-center justify-between gap-3"
            >
              <div>
                <div className="text-xs font-bold text-slate-600">{part.label}</div>
                <div className="text-[11px] text-slate-500 mt-0.5">
                  Đạt trọn {part.correct}/{part.total} câu
                </div>
              </div>
              <div className="text-right font-mono-num">
                <div className="text-lg font-extrabold text-indigo-700">
                  {part.earned.toFixed(2)}
                </div>
                <div className="text-[10px] font-semibold text-slate-500">
                  / {part.possible.toFixed(2)} đ
                </div>
              </div>
            </div>
          ))}
        </section>
      )}

      {/* Chapter Strength / Weakness Analytics */}
      {result.chapter_stats.length > 0 && (
        <section className="glass-card-3d rounded-3xl p-5 sm:p-6 space-y-4">
          <div className="flex flex-wrap items-center justify-between gap-2">
            <div className="flex items-center gap-2">
              <BarChart3 className="w-5 h-5 text-indigo-600" />
              <h2 className="font-display font-extrabold text-base sm:text-lg text-slate-900">
                Thống kê điểm mạnh / điểm yếu theo Chương
              </h2>
            </div>
            <div className="flex flex-wrap items-center gap-x-3 gap-y-1.5 text-[11px] font-semibold text-slate-600">
              <span className="inline-flex items-center gap-1">
                <span className="w-2.5 h-2.5 rounded-full bg-emerald-500" />
                Vững (≥75%)
              </span>
              <span className="inline-flex items-center gap-1">
                <span className="w-2.5 h-2.5 rounded-full bg-amber-500" />
                Trung bình (50–74%)
              </span>
              <span className="inline-flex items-center gap-1">
                <span className="w-2.5 h-2.5 rounded-full bg-rose-500" />
                Cần ôn lại (&lt;50%)
              </span>
            </div>
          </div>

          <div className="grid md:grid-cols-2 gap-3">
            {result.chapter_stats.map((ch) => {
              const barColor =
                ch.percent >= 75
                  ? "bg-emerald-500"
                  : ch.percent >= 50
                    ? "bg-amber-500"
                    : "bg-rose-500";
              const pillCls =
                ch.percent >= 75
                  ? "bg-emerald-50 text-emerald-700 border-emerald-200"
                  : ch.percent >= 50
                    ? "bg-amber-50 text-amber-800 border-amber-200"
                    : "bg-rose-50 text-rose-700 border-rose-200";
              const tag = ch.percent >= 75 ? "Điểm mạnh" : ch.percent >= 50 ? "Khá" : "Cần củng cố";

              return (
                <div
                  key={ch.chapter}
                  className="rounded-2xl bg-white border border-slate-200 p-3.5 space-y-2"
                >
                  <div className="flex items-start justify-between gap-2">
                    <div className="text-xs sm:text-[13px] font-bold text-slate-900 leading-snug">
                      {ch.chapter}
                    </div>
                    <span className={`px-2 py-0.5 rounded-full border text-[10px] font-bold shrink-0 ${pillCls}`}>
                      {tag}
                    </span>
                  </div>
                  <div className="w-full h-2.5 rounded-full bg-slate-100 overflow-hidden">
                    <div
                      className={`h-full rounded-full ${barColor} transition-all`}
                      style={{ width: `${Math.min(100, Math.max(4, ch.percent))}%` }}
                    />
                  </div>
                  <div className="flex items-center justify-between text-[11px] font-mono-num text-slate-600">
                    <span>
                      Đạt <strong>{ch.earned.toFixed(2)}</strong> / {ch.possible.toFixed(2)} điểm
                    </span>
                    <span>
                      {ch.correct}/{ch.total} câu ({ch.percent}%)
                    </span>
                  </div>
                </div>
              );
            })}
          </div>
        </section>
      )}

      {/* Breakdown Filter + Questions */}
      <section className="space-y-4">
        <div className="flex flex-wrap items-center justify-between gap-3 bg-white border border-slate-200 rounded-2xl p-3.5 shadow-2xs">
          <div className="flex items-center gap-2">
            <Target className="w-4 h-4 text-indigo-600" />
            <h2 className="font-display font-extrabold text-base text-slate-900">
              Đáp án &amp; Lời giải chi tiết ({filteredItems.length} câu)
            </h2>
          </div>

          <div className="flex items-center gap-1.5 flex-wrap">
            {[
              { id: "all" as const, label: `Tất cả (${result.breakdown.length})` },
              {
                id: "wrong" as const,
                label: `Câu chưa đúng (${result.breakdown.filter((b) => !b.is_correct).length})`,
              },
              { id: "with_lab" as const, label: `Có Lab kiểm chứng (${labCount})` },
            ].map((tab) => (
              <button
                key={tab.id}
                type="button"
                onClick={() => setFilter(tab.id)}
                className={`px-3 py-1.5 rounded-xl text-xs font-bold border transition-colors ${
                  filter === tab.id
                    ? "bg-indigo-600 text-white border-indigo-600"
                    : "bg-slate-50 text-slate-700 border-slate-200 hover:bg-indigo-50"
                }`}
              >
                {tab.label}
              </button>
            ))}
          </div>
        </div>

        <div className="space-y-4">
          {filteredItems.map((item) => {
            const hasLab = Boolean(item.lab_sim_type || item.lab_lesson_id);
            const displayIdx =
              result.breakdown.findIndex((b) => b.question_id === item.question_id) + 1;

            return (
              <div
                key={item.question_id}
                className="perf-list-item rounded-2xl bg-white border border-slate-200 p-3.5 sm:p-5 shadow-xs space-y-3.5 min-w-0 break-words"
              >
                <div className="flex flex-wrap items-center justify-between gap-2">
                  <div className="flex items-center gap-2 flex-wrap">
                    <span
                      className={`inline-flex items-center gap-1 px-2.5 py-1 rounded-full text-xs font-bold ${
                        item.is_correct
                          ? "bg-emerald-100 text-emerald-800"
                          : item.earned_points > 0
                            ? "bg-amber-100 text-amber-800"
                            : "bg-rose-100 text-rose-800"
                      }`}
                    >
                      {item.is_correct ? (
                        <CheckCircle2 className="w-3.5 h-3.5" />
                      ) : (
                        <XCircle className="w-3.5 h-3.5" />
                      )}
                      Câu {displayIdx} · {item.earned_points.toFixed(2)}/{item.max_points.toFixed(2)} đ
                    </span>
                    <span className="px-2.5 py-0.5 rounded-full bg-indigo-50 border border-indigo-200 text-indigo-700 text-[11px] font-bold">
                      {PART_LABELS[item.question_type] || `Phần ${item.part_number}`}
                    </span>
                    <span className="text-xs text-slate-500">{item.chapter}</span>
                  </div>

                  {hasLab && (
                    <button
                      type="button"
                      onClick={() =>
                        onOpenLab(
                          item.lab_lesson_id,
                          item.lab_sim_type,
                          item.lab_preset_json,
                          result.attempt_id
                        )
                      }
                      className="inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-xl bg-gradient-to-r from-orange-500 to-amber-500 hover:brightness-105 text-white text-xs font-bold shadow-sm transition-all"
                    >
                      <FlaskConical className="w-3.5 h-3.5" />
                      Mở Lab kiểm chứng
                    </button>
                  )}
                </div>

                <MathText text={item.prompt_markdown} />

                {renderQuestionReview(item)}

                {item.explanation_markdown && (
                  <div className="rounded-xl bg-slate-50 border border-slate-200 p-3.5 space-y-1">
                    <div className="text-xs font-extrabold text-indigo-700 uppercase tracking-wide">
                      Lời giải chi tiết
                    </div>
                    <MathText text={item.explanation_markdown} className="!text-sm" />
                  </div>
                )}
              </div>
            );
          })}
        </div>
      </section>
    </div>
  );
};
