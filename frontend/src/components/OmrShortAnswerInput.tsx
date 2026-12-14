import React, { useEffect, useState } from "react";
import { AlertCircle, Delete, Grid3X3, Keyboard } from "lucide-react";

export interface OmrShortAnswerInputProps {
  value: string;
  onChange: (next: string) => void;
  unit?: string;
  placeholder?: string;
  disabled?: boolean;
  showKeypadDefault?: boolean;
  maxLength?: number;
}

const BUBBLE_SYMBOLS = ["-", ",", "0", "1", "2", "3", "4", "5", "6", "7", "8", "9"] as const;
const KEYPAD_KEYS = ["7", "8", "9", "4", "5", "6", "1", "2", "3", "-", "0", ","] as const;

function sanitizeOmrCharacters(raw: string): string {
  const normalized = raw.replace(/\./g, ",");
  let out = "";
  let hasComma = false;

  for (let i = 0; i < normalized.length; i += 1) {
    const ch = normalized[i];
    if (ch >= "0" && ch <= "9") {
      out += ch;
    } else if (ch === "-") {
      if (out.length === 0) {
        out += "-";
      }
    } else if (ch === ",") {
      if (!hasComma) {
        hasComma = true;
        out += ",";
      }
    }
  }
  return out;
}

export const OmrShortAnswerInput: React.FC<OmrShortAnswerInputProps> = ({
  value,
  onChange,
  unit,
  placeholder = "VD: -1,5 hoặc 12,8",
  disabled = false,
  showKeypadDefault = false,
  maxLength = 4,
}) => {
  const [showKeypad, setShowKeypad] = useState<boolean>(showKeypadDefault);
  const [showOmrStrip, setShowOmrStrip] = useState<boolean>(false);
  const [lengthWarning, setLengthWarning] = useState<boolean>(false);

  const normalizedDisplay = sanitizeOmrCharacters(value || "").slice(0, maxLength);

  useEffect(() => {
    if ((value || "").length < maxLength) {
      setLengthWarning(false);
    }
  }, [value, maxLength]);

  const applyCandidate = (rawCandidate: string) => {
    if (disabled) return;
    const sanitized = sanitizeOmrCharacters(rawCandidate);
    if (sanitized.length > maxLength) {
      setLengthWarning(true);
      onChange(sanitized.slice(0, maxLength));
      return;
    }
    setLengthWarning(false);
    onChange(sanitized);
  };

  const handleInputChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    applyCandidate(e.target.value);
  };

  const handleKeypadPress = (key: string) => {
    if (disabled) return;
    if (key === "CLEAR") {
      setLengthWarning(false);
      onChange("");
      return;
    }
    if (key === "BACK") {
      setLengthWarning(false);
      onChange((value || "").slice(0, -1));
      return;
    }

    const current = sanitizeOmrCharacters(value || "");
    if (current.length >= maxLength) {
      setLengthWarning(true);
      return;
    }
    if (key === "-" && current.length > 0) {
      return;
    }
    if (key === "," && current.includes(",")) {
      return;
    }
    applyCandidate(current + key);
  };

  const handleBubbleClick = (colIdx: number, sym: string) => {
    if (disabled) return;
    if (sym === "-" && colIdx !== 0) return;
    if (sym === "," && colIdx === 0) return;

    const chars = normalizedDisplay.split("");
    // Fill up to colIdx if shorter only when appending directly next, else replace colIdx
    if (colIdx > chars.length) return;
    if (chars[colIdx] === sym) {
      chars.splice(colIdx, 1);
    } else {
      chars[colIdx] = sym;
    }
    applyCandidate(chars.join(""));
  };

  const cells = Array.from({ length: maxLength }, (_, idx) => normalizedDisplay[idx] ?? "");

  return (
    <div className="space-y-2.5">
      {/* 4 OMR Character Cells + Text Input + Unit */}
      <div className="flex flex-wrap items-center gap-3">
        <div
          className="inline-flex items-center gap-1.5 p-1.5 rounded-2xl bg-slate-100/90 border border-slate-200"
          aria-label="Phiếu tô 4 ô trả lời ngắn"
        >
          {cells.map((ch, idx) => (
            <div
              key={idx}
              data-omr-cell={idx}
              className={`w-9 h-10 sm:w-10 sm:h-11 rounded-xl border-2 font-mono-num text-base sm:text-lg font-extrabold flex items-center justify-center transition-colors ${
                ch
                  ? "bg-indigo-600 text-white border-indigo-600 shadow-2xs"
                  : "bg-white text-slate-300 border-slate-200"
              }`}
            >
              {ch || "·"}
            </div>
          ))}
        </div>

        <div className="flex flex-wrap items-center gap-2 w-full sm:w-auto sm:flex-1 sm:min-w-[200px] min-w-0">
          <input
            type="text"
            inputMode="decimal"
            value={value}
            disabled={disabled}
            onChange={handleInputChange}
            placeholder={placeholder}
            aria-label="Nhập đáp án trả lời ngắn (tối đa 4 ký tự)"
            className="w-full sm:w-56 px-3.5 py-2.5 rounded-xl border border-slate-300 bg-slate-50 focus:bg-white font-mono-num text-sm font-bold text-slate-900 focus:outline-none focus:ring-2 focus:ring-indigo-200 focus:border-indigo-500 disabled:opacity-60"
          />

          {unit && (
            <span className="px-3 py-2 rounded-xl bg-slate-100 border border-slate-200 text-xs font-bold text-slate-700 shrink-0">
              Đơn vị: {unit}
            </span>
          )}

          {!disabled && (
            <div className="inline-flex items-center gap-1.5">
              <button
                type="button"
                onClick={() => setShowKeypad((v) => !v)}
                className={`inline-flex items-center gap-1 px-2.5 py-2 rounded-xl border text-xs font-bold transition-colors ${
                  showKeypad
                    ? "bg-indigo-600 text-white border-indigo-600"
                    : "bg-white text-slate-700 border-slate-200 hover:bg-indigo-50"
                }`}
              >
                <Keyboard className="w-3.5 h-3.5" />
                <span>Bàn phím số</span>
              </button>
              <button
                type="button"
                onClick={() => setShowOmrStrip((v) => !v)}
                className={`hidden sm:inline-flex items-center gap-1 px-2.5 py-2 rounded-xl border text-xs font-bold transition-colors ${
                  showOmrStrip
                    ? "bg-indigo-50 text-indigo-700 border-indigo-300"
                    : "bg-white text-slate-600 border-slate-200 hover:bg-slate-50"
                }`}
              >
                <Grid3X3 className="w-3.5 h-3.5" />
                <span>Tô OMR</span>
              </button>
            </div>
          )}
        </div>
      </div>

      {/* Inline 4-character limit warning */}
      {lengthWarning && (
        <div
          role="alert"
          className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-amber-50 border border-amber-300 text-amber-900 text-xs font-semibold"
        >
          <AlertCircle className="w-3.5 h-3.5 text-amber-600 shrink-0" />
          <span>
            Phiếu tô trả lời ngắn tối đa {maxLength} ký tự (VD: -1,5 hoặc 12,8)
          </span>
        </div>
      )}

      {/* Compact Mobile/Toggleable Quick Numeric Keypad */}
      {showKeypad && !disabled && (
        <div className="w-full max-w-xs rounded-2xl border border-indigo-100 bg-slate-50 p-2.5 space-y-1.5 shadow-2xs">
          <div className="grid grid-cols-3 gap-1.5">
            {KEYPAD_KEYS.map((k) => (
              <button
                key={k}
                type="button"
                onClick={() => handleKeypadPress(k)}
                className="h-9 rounded-xl bg-white hover:bg-indigo-50 active:scale-95 border border-slate-200 font-mono-num text-sm font-extrabold text-slate-800 transition-all"
              >
                {k}
              </button>
            ))}
          </div>
          <div className="grid grid-cols-2 gap-1.5">
            <button
              type="button"
              onClick={() => handleKeypadPress("BACK")}
              className="h-9 rounded-xl bg-amber-50 hover:bg-amber-100 border border-amber-200 text-amber-900 text-xs font-bold inline-flex items-center justify-center gap-1"
            >
              <Delete className="w-3.5 h-3.5" />
              ⌫ Xóa 1 ký tự
            </button>
            <button
              type="button"
              onClick={() => handleKeypadPress("CLEAR")}
              className="h-9 rounded-xl bg-rose-50 hover:bg-rose-100 border border-rose-200 text-rose-700 text-xs font-bold"
            >
              Xóa hết
            </button>
          </div>
        </div>
      )}

      {/* Visual OMR Bubble Strip (4 columns x symbols) */}
      {showOmrStrip && (
        <div className="hidden sm:inline-block rounded-2xl border border-slate-200 bg-slate-50/80 p-3">
          <div className="text-[10px] font-bold uppercase tracking-wider text-slate-500 mb-2">
            Mô phỏng phiếu tô trắc nghiệm trả lời ngắn ({maxLength} cột)
          </div>
          <div className="grid grid-cols-4 gap-2">
            {cells.map((cellChar, colIdx) => (
              <div key={colIdx} className="flex flex-col items-center gap-1">
                <div className="w-7 h-7 rounded-lg bg-white border border-slate-300 font-mono-num text-xs font-extrabold text-indigo-700 flex items-center justify-center mb-1">
                  {cellChar || ""}
                </div>
                {BUBBLE_SYMBOLS.map((sym) => {
                  const invalidPos =
                    (sym === "-" && colIdx !== 0) || (sym === "," && colIdx === 0);
                  const active = cellChar === sym;
                  return (
                    <button
                      key={sym}
                      type="button"
                      disabled={disabled || invalidPos || colIdx > normalizedDisplay.length}
                      onClick={() => handleBubbleClick(colIdx, sym)}
                      className={`w-6 h-6 rounded-full border font-mono-num text-[11px] font-bold flex items-center justify-center transition-colors ${
                        invalidPos
                          ? "opacity-20 border-slate-200 bg-slate-100 text-slate-400 cursor-not-allowed"
                          : active
                            ? "bg-slate-900 text-white border-slate-900"
                            : "bg-white text-slate-700 border-slate-300 hover:border-indigo-400"
                      }`}
                    >
                      {sym}
                    </button>
                  );
                })}
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
};
