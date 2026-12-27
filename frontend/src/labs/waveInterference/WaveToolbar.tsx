import React from "react";
import { Box, Layers, Pause, Play, RotateCcw, Sparkles } from "lucide-react";
import type { StandingWaveInfo, WaveMode } from "./constants";

interface WaveToolbarProps {
  mode: WaveMode;
  viewDim: "2d" | "3d";
  running: boolean;
  focusTopic: string;
  lambdaProp: number;
  freq: number;
  probeDist: number;
  d1Cm: number;
  d2Cm: number;
  deltaRatio: number;
  waterProbeState: string;
  fringeI: number;
  screenXMm: number;
  stringLenM: number;
  fixedEnds: 1 | 2;
  standSpeed: number;
  standingInfo: StandingWaveInfo;
  onSelectMode: (mode: WaveMode) => void;
  onSelectViewDim: (dim: "2d" | "3d") => void;
  onToggleRunning: () => void;
  onReset: () => void;
  onApplyConfig: (cfg: Record<string, unknown>) => void;
  onSnapStandingFreq: (freq: number) => void;
}

export const WaveToolbar: React.FC<WaveToolbarProps> = ({
  mode,
  viewDim,
  running,
  focusTopic,
  lambdaProp,
  freq,
  probeDist,
  d1Cm,
  d2Cm,
  deltaRatio,
  waterProbeState,
  fringeI,
  screenXMm,
  stringLenM,
  fixedEnds,
  standSpeed,
  standingInfo,
  onSelectMode,
  onSelectViewDim,
  onToggleRunning,
  onReset,
  onApplyConfig,
  onSnapStandingFreq,
}) => (
  <div className="p-3 border-b border-slate-200 bg-slate-50/70 space-y-2 shrink-0">
    <div className="flex items-center justify-between gap-2 flex-wrap">
      <div className="flex items-center gap-1 flex-wrap">
        {[
          { id: "prop" as WaveMode, label: "Sóng ngang / dọc" },
          { id: "water" as WaveMode, label: "Giao thoa mặt nước" },
          { id: "young" as WaveMode, label: "Giao thoa Y-âng" },
          { id: "standing" as WaveMode, label: "Sóng dừng trên dây" },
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
        <button
          type="button"
          onClick={onToggleRunning}
          className="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg bg-slate-900 text-white text-xs font-semibold"
        >
          {running ? <Pause className="w-3.5 h-3.5" /> : <Play className="w-3.5 h-3.5" />}
          {running ? "Dừng" : "Chạy"}
        </button>
        <button
          type="button"
          onClick={onReset}
          className="p-1.5 rounded-lg border border-slate-200 bg-white hover:bg-slate-100 text-slate-700"
        >
          <RotateCcw className="w-3.5 h-3.5" />
        </button>
      </div>
    </div>

    <div className="text-[11px] font-mono-num text-slate-600 flex items-center justify-between gap-2 flex-wrap">
      {focusTopic === "wave_interference_water" && (
        <div className="w-full flex items-center gap-1.5 pb-1.5 border-b border-slate-200/70 flex-wrap font-sans">
          <span className="text-[10.5px] font-bold uppercase tracking-wide text-indigo-700 bg-indigo-50 border border-indigo-200 px-2 py-0.5 rounded-full">
            Giao thoa sóng nước
          </span>
          <button
            type="button"
            onClick={() => onSelectMode("water")}
            className={`px-2.5 py-0.5 rounded-lg text-[11px] font-bold border ${
              mode === "water"
                ? "bg-indigo-600 text-white border-indigo-600"
                : "bg-white text-slate-700 border-slate-200 hover:bg-indigo-50"
            }`}
          >
            Phần I: Giao thoa sóng mặt nước S₁, S₂
          </button>
          <button
            type="button"
            onClick={() => onSelectMode("young")}
            className={`px-2.5 py-0.5 rounded-lg text-[11px] font-bold border ${
              mode === "young"
                ? "bg-violet-600 text-white border-violet-600"
                : "bg-white text-slate-700 border-slate-200 hover:bg-violet-50"
            }`}
          >
            Phần II: Giao thoa ánh sáng (Khe Y-âng)
          </button>
        </div>
      )}

      {focusTopic === "wave_practice" && (
        <div className="w-full flex items-center gap-1.5 pb-1.5 border-b border-slate-200/70 flex-wrap font-sans">
          <span className="text-[10.5px] font-bold uppercase tracking-wide text-amber-800 bg-amber-50 border border-amber-200 px-2 py-0.5 rounded-full">
            4 Dạng bài tập sóng
          </span>
          <button
            type="button"
            onClick={() => onApplyConfig({ mode: "prop", waveForm: "transverse", freq: 10, speed: 1, probeDist: 0.1 })}
            className={`px-2 py-0.5 rounded-lg text-[11px] font-semibold border ${
              mode === "prop" ? "bg-indigo-600 text-white border-indigo-600" : "bg-white text-slate-700 border-slate-200"
            }`}
          >
            1. Truyền sóng (v = λf)
          </button>
          <button
            type="button"
            onClick={() => onApplyConfig({ mode: "water", srcSepCm: 10, waterLambdaCm: 2.0, oppositePhase: false })}
            className={`px-2 py-0.5 rounded-lg text-[11px] font-semibold border ${
              mode === "water" ? "bg-indigo-600 text-white border-indigo-600" : "bg-white text-slate-700 border-slate-200"
            }`}
          >
            2. Giao thoa S₁, S₂
          </button>
          <button
            type="button"
            onClick={() => onApplyConfig({ mode: "young", slitAMm: 1.0, screenDM: 2.0, lightNm: 600, screenXMm: 1.2 })}
            className={`px-2 py-0.5 rounded-lg text-[11px] font-semibold border ${
              mode === "young" ? "bg-indigo-600 text-white border-indigo-600" : "bg-white text-slate-700 border-slate-200"
            }`}
          >
            3. Khe Y-âng (i = λD/a)
          </button>
          <button
            type="button"
            onClick={() => onApplyConfig({ mode: "standing", stringLenM: 0.6, fixedEnds: 2, standSpeed: 264, standFreq: 220 })}
            className={`px-2 py-0.5 rounded-lg text-[11px] font-semibold border ${
              mode === "standing" ? "bg-indigo-600 text-white border-indigo-600" : "bg-white text-slate-700 border-slate-200"
            }`}
          >
            4. Sóng dừng
          </button>
        </div>
      )}
      {mode === "prop" && (
        <span>
          λ = v/f = <strong className="text-orange-600">{lambdaProp.toFixed(2)} m</strong> · T = {(1 / freq).toFixed(2)} s ·
          Δφ(M,N) = {((2 * probeDist) / lambdaProp).toFixed(2)}π rad
        </span>
      )}
      {mode === "water" && (
        <span>
          d₁ = {d1Cm.toFixed(1)} cm · d₂ = {d2Cm.toFixed(1)} cm · |d₂-d₁|/λ = {deltaRatio.toFixed(2)} →{" "}
          <strong className="text-emerald-700">{waterProbeState}</strong>
        </span>
      )}
      {mode === "young" && (
        <span>
          Khoảng vân i = λD/a = <strong className="text-blue-700">{fringeI.toFixed(2)} mm</strong> · Tại x ={" "}
          {screenXMm.toFixed(1)} mm: k = {(screenXMm / fringeI).toFixed(2)} (
          {Math.abs(screenXMm / fringeI - Math.round(screenXMm / fringeI)) < 0.08
            ? `Vân sáng bậc ${Math.round(Math.abs(screenXMm / fringeI))}`
            : Math.abs(Math.abs(screenXMm / fringeI) - (Math.floor(Math.abs(screenXMm / fringeI)) + 0.5)) < 0.08
              ? `Vân tối thứ ${Math.floor(Math.abs(screenXMm / fringeI)) + 1}`
              : "Trung gian"}
          )
        </span>
      )}
      {mode === "standing" && (
        <div className="flex items-center gap-1.5 flex-wrap w-full justify-between">
          <span>
            l = {stringLenM.toFixed(2)} m · λ = {standingInfo.lambdaS.toFixed(2)} m ·{" "}
            <strong className="text-orange-600">
              {standingInfo.antinodes} bụng / {standingInfo.nodes} nút
            </strong>
          </span>
          <div className="flex items-center gap-1">
            <span className="text-[10px] text-slate-500">Khớp bậc:</span>
            {[1, 2, 3, 4].map((kHarm) => {
              const fTarget =
                fixedEnds === 2
                  ? (kHarm * standSpeed) / (2 * stringLenM)
                  : ((2 * kHarm - 1) * standSpeed) / (4 * stringLenM);
              return (
                <button
                  key={kHarm}
                  type="button"
                  onClick={() => onSnapStandingFreq(Number(fTarget.toFixed(1)))}
                  className="px-1.5 py-0.5 rounded bg-emerald-50 border border-emerald-200 text-emerald-700 hover:bg-emerald-100 text-[10px] font-bold inline-flex items-center gap-0.5"
                >
                  <Sparkles className="w-2.5 h-2.5" />
                  k={kHarm}
                </button>
              );
            })}
          </div>
        </div>
      )}
    </div>
  </div>
);
