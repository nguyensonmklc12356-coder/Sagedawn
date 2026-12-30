import React from "react";
import { AlertTriangle, Plus, RotateCcw } from "lucide-react";
interface CircuitToolbarProps {
  mode: "source" | "practice26";
  switchClosed: boolean;
  shortCircuit: boolean;
  cellKind: "old" | "new";
  oldPtsCount: number;
  newPtsCount: number;
  recordedPointsCount: number;
  onToggleSwitch: () => void;
  onRecordPracticePoint: () => void;
  onFillPracticeSample: () => void;
  onClearPracticePoints: () => void;
  onRecordSourcePoint: () => void;
  onToggleShortCircuit: () => void;
  onClearSourcePoints: () => void;
}

export const CircuitToolbar: React.FC<CircuitToolbarProps> = ({
  mode, switchClosed, shortCircuit, cellKind, oldPtsCount, newPtsCount, recordedPointsCount,
  onToggleSwitch,
  onRecordPracticePoint,
  onFillPracticeSample,
  onClearPracticePoints,
  onRecordSourcePoint,
  onToggleShortCircuit,
  onClearSourcePoints,
}) => (
  <>
        {mode === "practice26" && (
          <div className="flex items-center gap-1.5 flex-wrap">
            <button
              type="button"
              onClick={onToggleSwitch}
              className={`px-2.5 py-1 rounded-lg text-[11px] font-bold border ${
                switchClosed
                  ? "bg-emerald-600 text-white border-emerald-600"
                  : "bg-red-50 text-red-700 border-red-200"
              }`}
            >
              {switchClosed ? "Khóa K đóng" : "Khóa K mở"}
            </button>
            <button
              type="button"
              disabled={!switchClosed}
              onClick={onRecordPracticePoint}
              className="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg bg-blue-600 hover:bg-blue-700 disabled:opacity-40 text-white text-[11px] font-semibold"
            >
              <Plus className="w-3 h-3" />
              Ghi ({cellKind === "old" ? `Pin cũ: ${oldPtsCount}` : `Pin mới: ${newPtsCount}`})
            </button>
            <button
              type="button"
              onClick={onFillPracticeSample}
              className="px-2.5 py-1 rounded-lg bg-amber-50 hover:bg-amber-100 text-amber-800 border border-amber-200 text-[11px] font-bold"
            >
              Mẫu chuẩn (5 điểm)
            </button>
            {(oldPtsCount > 0 || newPtsCount > 0) && (
              <button
                type="button"
                onClick={onClearPracticePoints}
                title="Xoá bảng 26.1"
                className="p-1.5 rounded-lg border border-slate-200 bg-white text-slate-600 hover:bg-slate-100"
              >
                <RotateCcw className="w-3 h-3" />
              </button>
            )}
          </div>
        )}
        {mode === "source" && (
          <div className="flex items-center gap-1.5 flex-wrap">
            <button
              type="button"
              onClick={onToggleSwitch}
              className={`px-2.5 py-1 rounded-lg text-[11px] font-bold border ${
                switchClosed
                  ? "bg-emerald-600 text-white border-emerald-600"
                  : "bg-red-50 text-red-700 border-red-200"
              }`}
            >
              {switchClosed ? "Khóa K đóng" : "Khóa K mở"}
            </button>
            <button
              type="button"
              onClick={onRecordSourcePoint}
              className="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg bg-emerald-600 hover:bg-emerald-700 text-white text-[11px] font-semibold"
            >
              <Plus className="w-3 h-3" />
              Ghi điểm đo ({recordedPointsCount})
            </button>
            <button
              type="button"
              onClick={onToggleShortCircuit}
              className={`inline-flex items-center gap-1 px-2.5 py-1 rounded-lg border text-[11px] font-semibold ${shortCircuit ? "bg-red-600 text-white border-red-600" : "bg-red-50 text-red-700 border-red-200"
                }`}
            >
              <AlertTriangle className="w-3 h-3" />
              {shortCircuit ? "Tắt đoản mạch" : "Thử đoản mạch"}
            </button>
            {recordedPointsCount > 0 && (
              <button
                type="button"
                onClick={onClearSourcePoints} aria-label="Xóa điểm đo"
                className="p-1.5 rounded-lg border border-slate-200 bg-white text-slate-600 hover:bg-slate-100"
              >
                <RotateCcw className="w-3 h-3" />
              </button>
            )}
          </div>
        )}
  </>
);
