import React from "react";
import { AlertTriangle, Box, Layers, Plus, RotateCcw } from "lucide-react";
import type { CircuitMode } from "./constants";

interface CircuitToolbarProps {
  mode: CircuitMode;
  viewDim: "2d" | "3d";
  switchClosed: boolean;
  shortCircuit: boolean;
  cellKind: "old" | "new";
  rheostatR: number;
  rProtect: number;
  practiceI: number;
  practiceU: number;
  oldPtsCount: number;
  newPtsCount: number;
  recordedPointsCount: number;
  circuitI: number;
  circuitUN: number;
  powerOut: number;
  timeSec: number;
  efficiency: number;
  probeU: number;
  ivCurrent: number;
  wireAreaMm2: number;
  driftSpeedMmS: number;
  microI: number;
  onSelectMode: (mode: CircuitMode) => void;
  onSelectViewDim: (dim: "2d" | "3d") => void;
  onToggleSwitch: () => void;
  onRecordPracticePoint: () => void;
  onFillPracticeSample: () => void;
  onClearPracticePoints: () => void;
  onRecordSourcePoint: () => void;
  onToggleShortCircuit: () => void;
  onClearSourcePoints: () => void;
}

export const CircuitToolbar: React.FC<CircuitToolbarProps> = ({
  mode,
  viewDim,
  switchClosed,
  shortCircuit,
  cellKind,
  rheostatR,
  rProtect,
  practiceI,
  practiceU,
  oldPtsCount,
  newPtsCount,
  recordedPointsCount,
  circuitI,
  circuitUN,
  powerOut,
  timeSec,
  efficiency,
  probeU,
  ivCurrent,
  wireAreaMm2,
  driftSpeedMmS,
  microI,
  onSelectMode,
  onSelectViewDim,
  onToggleSwitch,
  onRecordPracticePoint,
  onFillPracticeSample,
  onClearPracticePoints,
  onRecordSourcePoint,
  onToggleShortCircuit,
  onClearSourcePoints,
}) => (
  <div className="p-3 border-b border-slate-200 bg-slate-50/70 space-y-2 shrink-0">
    <div className="flex items-center justify-between gap-2 flex-wrap">
      <div className="flex items-center gap-1 flex-wrap">
        {[
          { id: "source" as CircuitMode, label: "Nguồn điện & Ohm" },
          { id: "practice26" as CircuitMode, label: "Thực hành Bài 26 (Đo ℰ, r)" },
          { id: "iv_curve" as CircuitMode, label: "Đặc tuyến I–U (Bài 23)" },
          { id: "micro" as CircuitMode, label: "Dòng electron (I=Snve)" },
        ].map((tb) => (
          <button
            key={tb.id}
            type="button"
            onClick={() => onSelectMode(tb.id)}
            className={`px-2.5 py-1 rounded-lg text-[11px] font-semibold border transition-colors ${mode === tb.id
              ? "bg-orange-500 text-white border-orange-500 shadow-xs"
              : "bg-white text-slate-700 border-slate-200 hover:bg-orange-50"
              }`}
          >
            {tb.label}
          </button>
        ))}
      </div>

      <div className="flex items-center gap-1.5 flex-wrap">
        <div className="inline-flex rounded-lg border border-slate-200 bg-white p-0.5">
          <button
            type="button"
            onClick={() => onSelectViewDim("2d")}
            className={`inline-flex items-center gap-1 px-2 py-0.5 rounded-md text-[11px] font-bold transition-colors ${viewDim === "2d" ? "bg-slate-900 text-white" : "text-slate-600 hover:bg-slate-100"
              }`}
          >
            <Layers className="w-3 h-3" />
            2D Phân tích
          </button>
          <button
            type="button"
            onClick={() => onSelectViewDim("3d")}
            className={`inline-flex items-center gap-1 px-2 py-0.5 rounded-md text-[11px] font-bold transition-colors ${viewDim === "3d" ? "bg-blue-600 text-white" : "text-slate-600 hover:bg-slate-100"
              }`}
          >
            <Box className="w-3 h-3" />
            3D Trực quan
          </button>
        </div>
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
              {switchClosed ? "Khoá K: ĐANG ĐÓNG" : "Khoá K: ĐANG MỞ"}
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
              {switchClosed ? "Khoá K: ĐANG ĐÓNG" : "Khoá K: ĐANG MỞ"}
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
              {shortCircuit ? "Tắt đoản mạch" : "Break-it: Đoản mạch"}
            </button>
            {recordedPointsCount > 0 && (
              <button
                type="button"
                onClick={onClearSourcePoints}
                className="p-1.5 rounded-lg border border-slate-200 bg-white text-slate-600 hover:bg-slate-100"
              >
                <RotateCcw className="w-3 h-3" />
              </button>
            )}
          </div>
        )}
      </div>
    </div>

    <div className="text-[11px] font-mono-num text-slate-600">
      {mode === "practice26" && (
        <span>
          Đang đo: <strong className={cellKind === "old" ? "text-orange-600" : "text-emerald-700"}>{cellKind === "old" ? "Pin cũ" : "Pin mới"}</strong> · R_biến trở ={" "}
          <strong>{rheostatR} Ω</strong> (+ R₀={rProtect}Ω) · A: <strong className="text-emerald-700">{practiceI.toFixed(3)} A</strong> · V:{" "}
          <strong className="text-blue-700">{practiceU.toFixed(3)} V</strong>
        </span>
      )}
      {mode === "source" && (
        <span>
          I = ℰ/(R_N+r) = <strong className="text-emerald-700">{circuitI.toFixed(2)} A</strong> · U_N ={" "}
          <strong className="text-blue-700">{circuitUN.toFixed(2)} V</strong> · P_N ={" "}
          <strong className="text-violet-700">{powerOut.toFixed(1)} W</strong> · A_N({timeSec}s) ={" "}
          <strong className="text-orange-600">{(powerOut * timeSec).toFixed(0)} J</strong> · H ={" "}
          {efficiency.toFixed(0)}%
        </span>
      )}
      {mode === "iv_curve" && (
        <span>
          U = {probeU.toFixed(1)} V · I = <strong className="text-blue-700">{ivCurrent.toFixed(2)} A</strong> · R_tức thời ={" "}
          {(probeU / Math.max(0.01, ivCurrent)).toFixed(1)} Ω
        </span>
      )}
      {mode === "micro" && (
        <span>
          n(Cu) = 8,5·10²⁸ m⁻³ · S = {wireAreaMm2.toFixed(1)} mm² · v_trôi ={" "}
          <strong className="text-blue-700">{driftSpeedMmS.toFixed(3)} mm/s</strong> · q(1 phút) = {(microI * 60).toFixed(0)} C
        </span>
      )}
    </div>
  </div>
);
