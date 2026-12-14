import React from "react";
import { CheckCircle2, Info, XCircle } from "lucide-react";
import { MathText } from "./MathText";

export interface TrueFalseMatrixInputProps {
  statements: string[];
  values: (boolean | null)[];
  onChange: (subIdx: number, val: boolean) => void;
  disabled?: boolean;
  points?: number;
  reviewCorrectValues?: boolean[] | null;
}

function fmtPts(val: number): string {
  const rounded = Number(val.toFixed(2));
  return Number.isInteger(rounded) ? `${rounded}.0` : String(rounded);
}

export const TrueFalseMatrixInput: React.FC<TrueFalseMatrixInputProps> = ({
  statements,
  values,
  onChange,
  disabled = false,
  points = 1,
  reviewCorrectValues = null,
}) => {
  const p1 = fmtPts(0.1 * points);
  const p2 = fmtPts(0.25 * points);
  const p3 = fmtPts(0.5 * points);
  const p4 = fmtPts(1.0 * points);

  return (
    <div className="space-y-2.5">
      <div className="inline-flex flex-wrap items-center gap-1.5 px-3 py-1.5 rounded-xl bg-indigo-50/80 border border-indigo-200/80 text-[11px] font-semibold text-indigo-800">
        <Info className="w-3.5 h-3.5 text-indigo-600 shrink-0" />
        <span>
          Thang điểm bậc thang: 1 ý = {p1}đ · 2 ý = {p2}đ · 3 ý = {p3}đ · 4 ý = {p4}đ
        </span>
      </div>

      <div className="space-y-2">
        {statements.map((stmt, sIdx) => {
          const val = values[sIdx] ?? null;
          const hasReview =
            Array.isArray(reviewCorrectValues) && sIdx < reviewCorrectValues.length;
          const expected = hasReview ? Boolean(reviewCorrectValues[sIdx]) : null;
          const matched =
            hasReview && val !== null && val !== undefined && Boolean(val) === expected;

          let rowTone = "border-slate-200 bg-slate-50/70";
          if (hasReview) {
            rowTone = matched
              ? "border-emerald-300 bg-emerald-50/75"
              : "border-rose-300 bg-rose-50/65";
          }

          return (
            <div
              key={sIdx}
              className={`rounded-xl border p-3 flex flex-col sm:flex-row sm:items-center justify-between gap-2.5 min-w-0 transition-colors ${rowTone}`}
            >
              <div className="flex items-start gap-2 min-w-0 flex-1">
                <span className="font-mono-num font-bold text-xs px-2 py-0.5 rounded bg-white border border-slate-200 text-slate-800 shrink-0 mt-0.5">
                  {String.fromCharCode(97 + sIdx)})
                </span>
                <MathText text={stmt} className="flex-1 min-w-0 break-words !text-[15px] leading-relaxed" />
              </div>

              <div className="flex items-center gap-2 shrink-0 flex-wrap">
                {hasReview && expected !== null && (
                  <span
                    className={`inline-flex items-center gap-1 px-2 py-1 rounded-lg text-[11px] font-bold border ${
                      matched
                        ? "bg-emerald-600 text-white border-emerald-600"
                        : "bg-white text-rose-700 border-rose-300"
                    }`}
                  >
                    {matched ? (
                      <CheckCircle2 className="w-3 h-3" />
                    ) : (
                      <XCircle className="w-3 h-3" />
                    )}
                    Đáp án: {expected ? "Đúng" : "Sai"}
                  </span>
                )}

                <div className="inline-flex items-center gap-1.5">
                  <button
                    type="button"
                    disabled={disabled}
                    aria-pressed={val === true}
                    onClick={() => onChange(sIdx, true)}
                    className={`px-3 py-1.5 rounded-lg border text-xs font-bold transition-colors disabled:opacity-75 ${
                      val === true
                        ? "bg-emerald-600 text-white border-emerald-600 shadow-xs"
                        : "bg-white text-slate-700 border-slate-200 hover:bg-emerald-50"
                    }`}
                  >
                    Đúng
                  </button>
                  <button
                    type="button"
                    disabled={disabled}
                    aria-pressed={val === false}
                    onClick={() => onChange(sIdx, false)}
                    className={`px-3 py-1.5 rounded-lg border text-xs font-bold transition-colors disabled:opacity-75 ${
                      val === false
                        ? "bg-rose-600 text-white border-rose-600 shadow-xs"
                        : "bg-white text-slate-700 border-slate-200 hover:bg-rose-50"
                    }`}
                  >
                    Sai
                  </button>
                </div>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
};
