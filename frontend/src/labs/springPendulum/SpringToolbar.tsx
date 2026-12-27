import React from "react";
import { Box, CircleDot, Flame, Layers, LineChart, Pause, Play, RotateCcw, Zap } from "lucide-react";
import type { ApparatusType, OmegaPaceMeta, ViewFocus } from "./constants";

interface SpringToolbarProps {
  apparatus: ApparatusType;
  viewFocus: ViewFocus;
  focusTopic: string;
  speed: number;
  running: boolean;
  showVectors: boolean;
  isForcedResonance: boolean;
  resSubMode: "damped" | "forced";
  activeOmega: number;
  omega0: number;
  activePeriod: number;
  maxLinearAmp: number;
  deltaL0: number;
  omegaPaceMeta: OmegaPaceMeta;
  onSelectApparatus: (ap: ApparatusType) => void;
  onSelectViewFocus: (vf: ViewFocus) => void;
  onSetSpeed: (sp: number) => void;
  onToggleVectors: () => void;
  onToggleRunning: () => void;
  onReset: () => void;
  onApplyConfig: (cfg: Record<string, unknown>) => void;
  onSelectResSubMode: (mode: "damped" | "forced") => void;
  onSnapDriveFreq: () => void;
}

export const SpringToolbar: React.FC<SpringToolbarProps> = ({
  apparatus,
  viewFocus,
  focusTopic,
  speed,
  running,
  showVectors,
  isForcedResonance,
  resSubMode,
  activeOmega,
  omega0,
  activePeriod,
  maxLinearAmp,
  deltaL0,
  omegaPaceMeta,
  onSelectApparatus,
  onSelectViewFocus,
  onSetSpeed,
  onToggleVectors,
  onToggleRunning,
  onReset,
  onApplyConfig,
  onSelectResSubMode,
  onSnapDriveFreq,
}) => (
  <div className="px-3.5 py-2.5 border-b border-slate-200 bg-slate-50/90 space-y-2 shrink-0">
    <div className="flex items-center justify-between gap-2 flex-wrap">
      <div className="flex items-center gap-1.5 flex-wrap">
        <span className="text-[11px] font-bold text-slate-500 mr-1">Đối tượng:</span>
        {[
          { id: "pendulum" as ApparatusType, label: "Con lắc đơn" },
          { id: "horizontal" as ApparatusType, label: "Con lắc lò xo ngang" },
          { id: "vertical" as ApparatusType, label: "Con lắc lò xo đứng" },
          { id: "resonance" as ApparatusType, label: "Tắt dần & Cộng hưởng" },
        ].map((ap) => (
          <button
            key={ap.id}
            type="button"
            onClick={() => onSelectApparatus(ap.id)}
            className={`px-3 py-1.5 rounded-xl text-xs font-bold border transition-all ${apparatus === ap.id
              ? "bg-orange-500 text-white border-orange-500 shadow-xs"
              : "bg-white text-slate-700 border-slate-200 hover:bg-orange-50"
              }`}
          >
            {ap.label}
          </button>
        ))}
      </div>

      <div className="flex items-center gap-1.5 flex-wrap">
        {[0.25, 0.5, 1].map((sp) => (
          <button
            key={sp}
            type="button"
            onClick={() => onSetSpeed(sp)}
            className={`px-2 py-1 rounded-lg text-xs font-mono-num font-semibold border ${speed === sp ? "bg-slate-900 text-white border-slate-900" : "bg-white text-slate-700 border-slate-200"
              }`}
          >
            {sp}x
          </button>
        ))}
        <button
          type="button"
          onClick={onToggleVectors}
          className={`px-2.5 py-1 rounded-lg text-xs font-semibold border ${showVectors ? "bg-red-50 text-red-700 border-red-200" : "bg-white text-slate-500 border-slate-200"
            }`}
        >
          Vectơ v, a⃗, F
        </button>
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

    {(focusTopic === "osc_practice" || focusTopic === "energy_practice") && (
      <div className="flex items-center gap-1.5 flex-wrap pb-1.5 border-b border-slate-200/70">
        <span className="text-[10.5px] font-bold uppercase tracking-wide text-indigo-700 bg-indigo-50 border border-indigo-200 px-2 py-0.5 rounded-full">
          {focusTopic === "osc_practice" ? "Luyện tập dao động" : "Luyện tập cơ năng"}
        </span>
        {focusTopic === "osc_practice" ? (
          <>
            <button
              type="button"
              onClick={() => onApplyConfig({ apparatus: "horizontal", viewFocus: "graph", k: 63.16, m: 0.4, amplitude: 0.1, phi0Deg: -60 })}
              className="px-2 py-0.5 rounded-lg text-[11px] font-semibold bg-white border border-slate-200 hover:bg-indigo-50 text-slate-700"
            >
              Đồ thị x(t) chuẩn
            </button>
            <button
              type="button"
              onClick={() => onApplyConfig({ apparatus: "horizontal", viewFocus: "phase", k: 98.7, m: 0.1, amplitude: 0.1, phi0Deg: 150 })}
              className="px-2 py-0.5 rounded-lg text-[11px] font-semibold bg-white border border-slate-200 hover:bg-indigo-50 text-slate-700"
            >
              Đường tròn pha
            </button>
            <button
              type="button"
              onClick={() => onApplyConfig({ apparatus: "pendulum", viewFocus: "model2d", pendulumLen: 1.0, pendulumAngleDeg: 10 })}
              className="px-2 py-0.5 rounded-lg text-[11px] font-semibold bg-white border border-slate-200 hover:bg-indigo-50 text-slate-700"
            >
              Con lắc đơn (tr.19)
            </button>
          </>
        ) : (
          <>
            <button
              type="button"
              onClick={() => onApplyConfig({ apparatus: "pendulum", viewFocus: "energy", pendulumLen: 1.0, pendulumAngleDeg: 10, gravityG: 9.8 })}
              className="px-2 py-0.5 rounded-lg text-[11px] font-semibold bg-white border border-slate-200 hover:bg-indigo-50 text-slate-700"
            >
              Cơ năng con lắc đơn
            </button>
            <button
              type="button"
              onClick={() => onApplyConfig({ apparatus: "horizontal", viewFocus: "energy", k: 16, m: 0.4, amplitude: 0.05, phi0Deg: -60 })}
              className="px-2 py-0.5 rounded-lg text-[11px] font-semibold bg-white border border-slate-200 hover:bg-indigo-50 text-slate-700"
            >
              Cơ năng lò xo (BT3)
            </button>
            <button
              type="button"
              onClick={() => onApplyConfig({ apparatus: "pendulum", viewFocus: "model3d", pendulumLen: 1.2, pendulumAngleDeg: 12 })}
              className="px-2 py-0.5 rounded-lg text-[11px] font-semibold bg-white border border-slate-200 hover:bg-indigo-50 text-slate-700"
            >
              Con lắc 3D
            </button>
          </>
        )}
      </div>
    )}

    <div className="flex items-center justify-between gap-2 flex-wrap">
      <div className="inline-flex rounded-xl border border-slate-200 bg-white p-0.5 gap-0.5 flex-wrap">
        {[
          { id: "model2d" as ViewFocus, label: "Mô hình 2D", icon: <Layers className="w-3.5 h-3.5" /> },
          { id: "model3d" as ViewFocus, label: "Mô hình 3D", icon: <Box className="w-3.5 h-3.5" /> },
          { id: "phase" as ViewFocus, label: "Đường tròn pha", icon: <CircleDot className="w-3.5 h-3.5" /> },
          { id: "graph" as ViewFocus, label: "Đồ thị x–v–a & Cơ năng", icon: <LineChart className="w-3.5 h-3.5" /> },
          { id: "energy" as ViewFocus, label: "Cơ năng Wđ–Wt (x)", icon: <Flame className="w-3.5 h-3.5" /> },
        ].map((vf) => (
          <button
            key={vf.id}
            type="button"
            onClick={() => onSelectViewFocus(vf.id)}
            className={`inline-flex items-center gap-1 px-2.5 py-1 rounded-lg text-[11px] font-bold transition-colors ${viewFocus === vf.id
              ? vf.id === "model3d"
                ? "bg-blue-600 text-white"
                : "bg-slate-900 text-white"
              : "text-slate-600 hover:bg-slate-100"
              }`}
          >
            {vf.icon}
            {vf.label}
          </button>
        ))}
      </div>

      <div className="text-[11px] font-mono-num text-slate-600 flex items-center gap-2 flex-wrap">
        <span className={`inline-flex items-center gap-1.5 px-2.5 py-1 rounded-full border font-bold ${omegaPaceMeta.badgeClass}`}>
          <span>{isForcedResonance ? "ω_ngoại" : "ω"} = {activeOmega.toFixed(2)} rad/s</span>
          <span className="opacity-70">·</span>
          <span>{omegaPaceMeta.label}</span>
        </span>
        <span className="text-slate-700">
          {isForcedResonance && <>ω₀ = <strong>{omega0.toFixed(2)}</strong> · </>}
          f = {(activeOmega / (2 * Math.PI)).toFixed(2)} Hz · T = {activePeriod.toFixed(2)} s · v_max = {(activeOmega * maxLinearAmp).toFixed(2)} m/s
          {apparatus === "vertical" && ` · Δl₀ = ${(deltaL0 * 100).toFixed(1)} cm`}
        </span>
        {apparatus === "resonance" && (
          <div className="inline-flex rounded-lg border border-slate-200 bg-white p-0.5 gap-0.5">
            <button
              type="button"
              onClick={() => onSelectResSubMode("damped")}
              className={`px-2 py-0.5 rounded-md text-[10px] font-bold transition-colors ${resSubMode === "damped" ? "bg-amber-600 text-white" : "text-slate-600 hover:bg-slate-100"
                }`}
            >
              Tắt dần (Ma sát)
            </button>
            <button
              type="button"
              onClick={() => onSelectResSubMode("forced")}
              className={`px-2 py-0.5 rounded-md text-[10px] font-bold transition-colors ${resSubMode === "forced" ? "bg-blue-600 text-white" : "text-slate-600 hover:bg-slate-100"
                }`}
            >
              Cưỡng bức &amp; Cộng hưởng
            </button>
          </div>
        )}
        {isForcedResonance && (
          <button
            type="button"
            onClick={onSnapDriveFreq}
            className="inline-flex items-center gap-1 px-2 py-0.5 rounded bg-emerald-600 hover:bg-emerald-700 text-white font-semibold"
          >
            <Zap className="w-3 h-3" />
            Đặt f = f₀
          </button>
        )}
      </div>
    </div>
  </div>
);
