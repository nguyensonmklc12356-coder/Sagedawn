import React from "react";
import type { ApparatusType, OmegaPaceMeta } from "./constants";

interface SpringControlsProps {
  apparatus: ApparatusType;
  isForcedResonance: boolean;
  isDampingActive: boolean;
  damping: boolean;
  dampingGamma: number;
  activeOmega: number;
  omega0: number;
  f0: number;
  k: number;
  m: number;
  amplitude: number;
  phi0Deg: number;
  driveFreq: number;
  pendulumLen: number;
  pendulumAngleDeg: number;
  gravityG: number;
  maxLinearAmp: number;
  omegaPaceMeta: OmegaPaceMeta;
  onSetOmegaDirect: (omega: number) => void;
  onPendulumLenChange: (val: number) => void;
  onPendulumAngleChange: (val: number) => void;
  onGravityChange: (val: number) => void;
  onPhi0Change: (val: number) => void;
  onKChange: (val: number) => void;
  onMChange: (val: number) => void;
  onAmplitudeChange: (val: number) => void;
  onDriveFreqChange: (val: number) => void;
  onTogglePendulumDamping: (checked: boolean) => void;
  onToggleSpringDamping: (checked: boolean) => void;
  onDampingGammaChange: (val: number) => void;
}

export const SpringControls: React.FC<SpringControlsProps> = ({
  apparatus,
  isForcedResonance,
  isDampingActive,
  damping,
  dampingGamma,
  activeOmega,
  omega0,
  f0,
  k,
  m,
  amplitude,
  phi0Deg,
  driveFreq,
  pendulumLen,
  pendulumAngleDeg,
  gravityG,
  maxLinearAmp,
  omegaPaceMeta,
  onSetOmegaDirect,
  onPendulumLenChange,
  onPendulumAngleChange,
  onGravityChange,
  onPhi0Change,
  onKChange,
  onMChange,
  onAmplitudeChange,
  onDriveFreqChange,
  onTogglePendulumDamping,
  onToggleSpringDamping,
  onDampingGammaChange,
}) => (
  <>
    <div className="border-t border-indigo-100 bg-indigo-50/60 px-3.5 py-2.5 flex flex-wrap items-center justify-between gap-3 shrink-0 min-w-0">
      <div className="flex items-center gap-2.5 w-full sm:w-auto sm:min-w-[200px] min-w-0">
        <span className="px-2 py-0.5 rounded-lg bg-indigo-600 text-white text-[11px] font-mono-num font-bold shrink-0">
          ω (rad/s)
        </span>
        <div className="min-w-0">
          <div className="text-xs font-bold text-slate-900">
            {isForcedResonance ? "Tần số góc ngoại lực ω" : "Tần số góc dao động ω"} ={" "}
            <span className="text-indigo-700 font-mono-num">{activeOmega.toFixed(2)} rad/s</span>
          </div>
          <div className="text-[11px] text-slate-600">
            {apparatus === "pendulum"
              ? `ω = √(g/l) · l = ${pendulumLen.toFixed(2)} m → ${omegaPaceMeta.label}`
              : isForcedResonance
                ? `ω₀ riêng = ${omega0.toFixed(2)} rad/s · Khi ω ≈ ω₀ xảy ra cộng hưởng`
                : `ω = √(k/m) · v_max = ${(activeOmega * maxLinearAmp).toFixed(2)} m/s → ${omegaPaceMeta.label}`}
          </div>
        </div>
      </div>

      <div className="w-full sm:flex-1 sm:min-w-[180px] min-w-0 max-w-md flex items-center gap-2.5">
        <span className="text-[10px] font-semibold text-sky-700 shrink-0">Chậm</span>
        <input
          type="range"
          aria-label="Tần số góc dao động omega"
          min={apparatus === "pendulum" ? 1.8 : 2.0}
          max={apparatus === "pendulum" ? 8.0 : 20.0}
          step={0.1}
          value={Number(activeOmega.toFixed(1))}
          onChange={(e) => onSetOmegaDirect(Number(e.target.value))}
          className="w-full accent-indigo-600"
        />
        <span className="text-[10px] font-semibold text-rose-700 shrink-0">Nhanh</span>
      </div>

      <div className="flex items-center gap-1.5 flex-wrap">
        {(apparatus === "pendulum"
          ? [
              { label: "Chậm (2.2)", val: 2.2 },
              { label: "Vừa (4.0)", val: 4.0 },
              { label: "Nhanh (7.0)", val: 7.0 },
            ]
          : [
              { label: "Chậm (3.0)", val: 3.0 },
              { label: "Vừa (8.0)", val: 8.0 },
              { label: "Nhanh (16.0)", val: 16.0 },
            ]
        ).map((preset) => (
          <button
            key={preset.label}
            type="button"
            onClick={() => onSetOmegaDirect(preset.val)}
            className={`px-2 py-1 rounded-lg text-[11px] font-semibold border transition-colors ${Math.abs(activeOmega - preset.val) < 0.4
              ? "bg-indigo-600 text-white border-indigo-600"
              : "bg-white text-slate-700 border-indigo-200 hover:bg-indigo-100"
              }`}
          >
            {preset.label}
          </button>
        ))}
      </div>
    </div>

    <div className="border-t border-slate-200 p-3 bg-slate-50/70 grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-5 gap-3 items-center shrink-0">
      {apparatus === "pendulum" ? (
        <>
          <label className="block space-y-1">
            <div className="flex justify-between text-[11px] font-mono-num">
              <span>Chiều dài dây l</span>
              <span className="font-bold text-orange-600">{pendulumLen.toFixed(2)} m</span>
            </div>
            <input
              type="range"
              min={0.15}
              max={3.0}
              step={0.05}
              value={pendulumLen}
              onChange={(e) => onPendulumLenChange(Number(e.target.value))}
              className="w-full accent-orange-500"
            />
          </label>

          <label className="block space-y-1">
            <div className="flex justify-between text-[11px] font-mono-num">
              <span>Biên độ góc α₀</span>
              <span className="font-bold text-orange-600">{pendulumAngleDeg}°</span>
            </div>
            <input
              type="range"
              min={4}
              max={20}
              step={1}
              value={pendulumAngleDeg}
              onChange={(e) => onPendulumAngleChange(Number(e.target.value))}
              className="w-full accent-orange-500"
            />
          </label>

          <label className="block space-y-1">
            <div className="flex justify-between text-[11px] font-mono-num">
              <span>Trọng trường g</span>
              <span className="font-bold text-blue-600">{gravityG.toFixed(2)} m/s²</span>
            </div>
            <input
              type="range"
              min={1.62}
              max={15}
              step={0.1}
              value={gravityG}
              onChange={(e) => onGravityChange(Number(e.target.value))}
              className="w-full accent-blue-600"
            />
          </label>

          <label className="block space-y-1">
            <div className="flex justify-between text-[11px] font-mono-num">
              <span>Pha ban đầu φ₀</span>
              <span className="font-bold text-orange-600">{phi0Deg}°</span>
            </div>
            <input
              type="range"
              min={-180}
              max={180}
              step={15}
              value={phi0Deg}
              onChange={(e) => onPhi0Change(Number(e.target.value))}
              className="w-full accent-orange-500"
            />
          </label>

          <div className="space-y-1.5">
            <label className="flex items-center gap-2 cursor-pointer bg-white border border-slate-200 rounded-xl px-2.5 py-1.5">
              <input
                type="checkbox"
                checked={damping}
                onChange={(e) => onTogglePendulumDamping(e.target.checked)}
                className="accent-amber-600 w-4 h-4"
              />
              <span className="text-[11px] font-semibold text-slate-700">Lực cản (Tắt dần)</span>
            </label>
            {isDampingActive && (
              <label className="block space-y-0.5">
                <div className="flex justify-between text-[10px] font-mono-num text-amber-800">
                  <span>Hệ số cản γ</span>
                  <span className="font-bold">{dampingGamma.toFixed(2)} /s</span>
                </div>
                <input
                  type="range"
                  aria-label="Hệ số ma sát tắt dần gamma"
                  min={0.12}
                  max={0.85}
                  step={0.04}
                  value={dampingGamma}
                  onChange={(e) => onDampingGammaChange(Number(e.target.value))}
                  className="w-full accent-amber-600"
                />
              </label>
            )}
          </div>
        </>
      ) : (
        <>
          <label className="block space-y-1">
            <div className="flex justify-between text-[11px] font-mono-num">
              <span>Độ cứng k</span>
              <span className="font-bold text-orange-600">{k} N/m</span>
            </div>
            <input
              type="range"
              min={2}
              max={240}
              step={1}
              value={k}
              onChange={(e) => onKChange(Number(e.target.value))}
              className="w-full accent-orange-500"
            />
          </label>

          <label className="block space-y-1">
            <div className="flex justify-between text-[11px] font-mono-num">
              <span>Khối lượng m</span>
              <span className="font-bold text-orange-600">{m.toFixed(2)} kg</span>
            </div>
            <input
              type="range"
              min={0.1}
              max={2}
              step={0.1}
              value={m}
              onChange={(e) => onMChange(Number(e.target.value))}
              className="w-full accent-orange-500"
            />
          </label>

          <label className="block space-y-1">
            <div className="flex justify-between text-[11px] font-mono-num">
              <span>Biên độ A</span>
              <span className="font-bold text-orange-600">{Math.round(amplitude * 100)} cm</span>
            </div>
            <input
              type="range"
              min={0.04}
              max={0.22}
              step={0.01}
              value={amplitude}
              onChange={(e) => onAmplitudeChange(Number(e.target.value))}
              className="w-full accent-orange-500"
            />
          </label>

          {isForcedResonance ? (
            <label className="block space-y-1">
              <div className="flex justify-between text-[11px] font-mono-num">
                <span>Tần số ngoại lực</span>
                <span className="font-bold text-blue-600">{driveFreq.toFixed(2)} Hz</span>
              </div>
              <input
                type="range"
                min={Number(Math.max(0.3, f0 * 0.25).toFixed(2))}
                max={Number((f0 * 2.1).toFixed(2))}
                step={0.02}
                value={driveFreq}
                onChange={(e) => onDriveFreqChange(Number(e.target.value))}
                className="w-full accent-blue-600"
              />
            </label>
          ) : (
            <label className="block space-y-1">
              <div className="flex justify-between text-[11px] font-mono-num">
                <span>Pha ban đầu φ₀</span>
                <span className="font-bold text-orange-600">{phi0Deg}°</span>
              </div>
              <input
                type="range"
                min={-180}
                max={180}
                step={15}
                value={phi0Deg}
                onChange={(e) => onPhi0Change(Number(e.target.value))}
                className="w-full accent-orange-500"
              />
            </label>
          )}

          <div className="space-y-1.5">
            <label className="flex items-center gap-2 cursor-pointer bg-white border border-slate-200 rounded-xl px-2.5 py-1.5">
              <input
                type="checkbox"
                checked={isDampingActive}
                onChange={(e) => onToggleSpringDamping(e.target.checked)}
                className="accent-amber-600 w-4 h-4"
              />
              <span className="text-[11px] font-semibold text-slate-700">Ma sát (Tắt dần)</span>
            </label>
            {isDampingActive && (
              <label className="block space-y-0.5">
                <div className="flex justify-between text-[10px] font-mono-num text-amber-800">
                  <span>Hệ số ma sát γ</span>
                  <span className="font-bold">{dampingGamma.toFixed(2)} /s</span>
                </div>
                <input
                  type="range"
                  aria-label="Hệ số ma sát tắt dần gamma"
                  min={0.12}
                  max={0.85}
                  step={0.04}
                  value={dampingGamma}
                  onChange={(e) => onDampingGammaChange(Number(e.target.value))}
                  className="w-full accent-amber-600"
                />
              </label>
            )}
          </div>
        </>
      )}
    </div>
  </>
);
