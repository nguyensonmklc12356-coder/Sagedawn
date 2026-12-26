import React from "react";
import type { WaveMode } from "./constants";

interface WaveControlsProps {
  mode: WaveMode;
  waveForm: "transverse" | "longitudinal";
  freq: number;
  speed: number;
  probeDist: number;
  srcSepCm: number;
  waterLambdaCm: number;
  oppositePhase: boolean;
  showHyperbolas: boolean;
  showWaveCrests: boolean;
  lightNm: number;
  isWhiteLight: boolean;
  slitAMm: number;
  screenDM: number;
  screenXMm: number;
  fixedEnds: 1 | 2;
  standFreq: number;
  standSpeed: number;
  stringLenM: number;
  onWaveFormChange: (wf: "transverse" | "longitudinal") => void;
  onFreqChange: (val: number) => void;
  onSpeedChange: (val: number) => void;
  onProbeDistChange: (val: number) => void;
  onSrcSepCmChange: (val: number) => void;
  onWaterLambdaCmChange: (val: number) => void;
  onOppositePhaseChange: (val: boolean) => void;
  onShowHyperbolasChange: (val: boolean) => void;
  onShowWaveCrestsChange: (val: boolean) => void;
  onSnapWaterProbe: (target: "max" | "min") => void;
  onLightNmChange: (val: number) => void;
  onSlitAMmChange: (val: number) => void;
  onScreenDMChange: (val: number) => void;
  onScreenXMmChange: (val: number) => void;
  onFixedEndsChange: (val: 1 | 2) => void;
  onStandFreqChange: (val: number) => void;
  onStandSpeedChange: (val: number) => void;
  onStringLenMChange: (val: number) => void;
}

export const WaveControls: React.FC<WaveControlsProps> = ({
  mode,
  waveForm,
  freq,
  speed,
  probeDist,
  srcSepCm,
  waterLambdaCm,
  oppositePhase,
  showHyperbolas,
  showWaveCrests,
  lightNm,
  isWhiteLight,
  slitAMm,
  screenDM,
  screenXMm,
  fixedEnds,
  standFreq,
  standSpeed,
  stringLenM,
  onWaveFormChange,
  onFreqChange,
  onSpeedChange,
  onProbeDistChange,
  onSrcSepCmChange,
  onWaterLambdaCmChange,
  onOppositePhaseChange,
  onShowHyperbolasChange,
  onShowWaveCrestsChange,
  onSnapWaterProbe,
  onLightNmChange,
  onSlitAMmChange,
  onScreenDMChange,
  onScreenXMmChange,
  onFixedEndsChange,
  onStandFreqChange,
  onStandSpeedChange,
  onStringLenMChange,
}) => (
  <div className="border-t border-slate-200 p-3 bg-slate-50/70 grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-2.5 items-center shrink-0 min-w-0">
    {mode === "prop" && (
      <>
        <div className="flex gap-1 bg-white border border-slate-200 rounded-xl p-1">
          {(["transverse", "longitudinal"] as const).map((wf) => (
            <button
              key={wf}
              type="button"
              onClick={() => onWaveFormChange(wf)}
              className={`flex-1 py-1 rounded-lg text-[11px] font-semibold ${waveForm === wf ? "bg-orange-500 text-white" : "text-slate-600"
                }`}
            >
              {wf === "transverse" ? "Sóng ngang" : "Sóng dọc"}
            </button>
          ))}
        </div>
        <label className="block space-y-1">
          <div className="flex justify-between text-[11px] font-mono-num"><span>Tần số f</span><span className="font-bold text-orange-600">{freq.toFixed(1)} Hz</span></div>
          <input type="range" min={0.5} max={4} step={0.25} value={freq} onChange={(e) => onFreqChange(Number(e.target.value))} className="w-full accent-orange-500" />
        </label>
        <label className="block space-y-1">
          <div className="flex justify-between text-[11px] font-mono-num"><span>Tốc độ v</span><span className="font-bold text-orange-600">{speed.toFixed(1)} m/s</span></div>
          <input type="range" min={1} max={10} step={0.5} value={speed} onChange={(e) => onSpeedChange(Number(e.target.value))} className="w-full accent-orange-500" />
        </label>
        <label className="block space-y-1">
          <div className="flex justify-between text-[11px] font-mono-num"><span>Khoảng cách d(M,N)</span><span className="font-bold text-purple-600">{probeDist.toFixed(2)} m</span></div>
          <input type="range" min={0.5} max={5} step={0.25} value={probeDist} onChange={(e) => onProbeDistChange(Number(e.target.value))} className="w-full accent-purple-600" />
        </label>
      </>
    )}

    {mode === "water" && (
      <>
        <label className="block space-y-1">
          <div className="flex justify-between text-[11px] font-mono-num"><span>Khoảng cách S₁S₂</span><span className="font-bold text-orange-600">{srcSepCm} cm</span></div>
          <input type="range" min={6} max={18} step={1} value={srcSepCm} onChange={(e) => onSrcSepCmChange(Number(e.target.value))} className="w-full accent-orange-500" />
        </label>
        <label className="block space-y-1">
          <div className="flex justify-between text-[11px] font-mono-num"><span>Bước sóng λ</span><span className="font-bold text-orange-600">{waterLambdaCm.toFixed(1)} cm</span></div>
          <input type="range" min={1.4} max={4.5} step={0.1} value={waterLambdaCm} onChange={(e) => onWaterLambdaCmChange(Number(e.target.value))} className="w-full accent-orange-500" />
        </label>
        <div className="flex flex-wrap items-center gap-1.5">
          <label className="inline-flex items-center gap-1.5 cursor-pointer bg-white border border-slate-200 rounded-lg px-2 py-1.5">
            <input type="checkbox" checked={oppositePhase} onChange={(e) => onOppositePhaseChange(e.target.checked)} className="accent-orange-500 w-3.5 h-3.5" />
            <span className="text-[11px] font-semibold text-slate-700">Ngược pha</span>
          </label>
          <label className="inline-flex items-center gap-1.5 cursor-pointer bg-white border border-slate-200 rounded-lg px-2 py-1.5">
            <input type="checkbox" checked={showHyperbolas} onChange={(e) => onShowHyperbolasChange(e.target.checked)} className="accent-amber-500 w-3.5 h-3.5" />
            <span className="text-[11px] font-semibold text-slate-700">Vân Hypebol</span>
          </label>
          <label className="inline-flex items-center gap-1.5 cursor-pointer bg-white border border-slate-200 rounded-lg px-2 py-1.5">
            <input type="checkbox" checked={showWaveCrests} onChange={(e) => onShowWaveCrestsChange(e.target.checked)} className="accent-sky-500 w-3.5 h-3.5" />
            <span className="text-[11px] font-semibold text-slate-700">Gợn tròn</span>
          </label>
        </div>
        <div className="flex flex-wrap items-center gap-1.5">
          <button
            type="button"
            onClick={() => onSnapWaterProbe("max")}
            className="px-2.5 py-1.5 rounded-lg bg-amber-50 border border-amber-300 text-amber-800 hover:bg-amber-100 text-[11px] font-bold"
          >
            Bắt Cực đại
          </button>
          <button
            type="button"
            onClick={() => onSnapWaterProbe("min")}
            className="px-2.5 py-1.5 rounded-lg bg-slate-100 border border-slate-300 text-slate-700 hover:bg-slate-200 text-[11px] font-bold"
          >
            Bắt Cực tiểu
          </button>
        </div>
      </>
    )}

    {mode === "young" && (
      <>
        <label className="block space-y-1">
          <div className="flex justify-between text-[11px] font-mono-num">
            <span>Bước sóng λ</span>
            <span className="font-bold text-orange-600">{isWhiteLight ? "AS trắng" : `${lightNm} nm`}</span>
          </div>
          <input
            type="range"
            min={390}
            max={750}
            step={10}
            value={lightNm}
            onChange={(e) => onLightNmChange(Number(e.target.value))}
            className="w-full accent-orange-500"
          />
        </label>
        <label className="block space-y-1">
          <div className="flex justify-between text-[11px] font-mono-num"><span>Khoảng cách 2 khe a</span><span className="font-bold text-orange-600">{slitAMm.toFixed(2)} mm</span></div>
          <input type="range" min={0.4} max={2.4} step={0.05} value={slitAMm} onChange={(e) => onSlitAMmChange(Number(e.target.value))} className="w-full accent-orange-500" />
        </label>
        <label className="block space-y-1">
          <div className="flex justify-between text-[11px] font-mono-num"><span>Màn chắn D</span><span className="font-bold text-orange-600">{screenDM.toFixed(2)} m</span></div>
          <input type="range" min={0.6} max={3.2} step={0.05} value={screenDM} onChange={(e) => onScreenDMChange(Number(e.target.value))} className="w-full accent-orange-500" />
        </label>
        <label className="block space-y-1">
          <div className="flex justify-between text-[11px] font-mono-num"><span>Vị trí M trên màn</span><span className="font-bold text-blue-600">{screenXMm.toFixed(2)} mm</span></div>
          <input type="range" min={-8} max={8} step={0.05} value={screenXMm} onChange={(e) => onScreenXMmChange(Number(e.target.value))} className="w-full accent-blue-600" />
        </label>
      </>
    )}

    {mode === "standing" && (
      <>
        <div className="flex gap-1 bg-white border border-slate-200 rounded-xl p-1">
          {[
            { val: 2 as const, label: "2 đầu cố định" },
            { val: 1 as const, label: "1 cố định, 1 tự do" },
          ].map((opt) => (
            <button
              key={opt.val}
              type="button"
              onClick={() => onFixedEndsChange(opt.val)}
              className={`flex-1 py-1 rounded-lg text-[10px] font-semibold ${fixedEnds === opt.val ? "bg-orange-500 text-white" : "text-slate-600"
                }`}
            >
              {opt.label}
            </button>
          ))}
        </div>
        <label className="block space-y-1">
          <div className="flex justify-between text-[11px] font-mono-num"><span>Tần số f</span><span className="font-bold text-orange-600">{standFreq.toFixed(1)} Hz</span></div>
          <input type="range" min={5} max={80} step={0.5} value={standFreq} onChange={(e) => onStandFreqChange(Number(e.target.value))} className="w-full accent-orange-500" />
        </label>
        <label className="block space-y-1">
          <div className="flex justify-between text-[11px] font-mono-num"><span>Tốc độ sóng v</span><span className="font-bold text-orange-600">{standSpeed} m/s</span></div>
          <input type="range" min={12} max={48} step={2} value={standSpeed} onChange={(e) => onStandSpeedChange(Number(e.target.value))} className="w-full accent-orange-500" />
        </label>
        <label className="block space-y-1">
          <div className="flex justify-between text-[11px] font-mono-num"><span>Chiều dài dây l</span><span className="font-bold text-orange-600">{stringLenM.toFixed(2)} m</span></div>
          <input type="range" min={0.6} max={2.0} step={0.1} value={stringLenM} onChange={(e) => onStringLenMChange(Number(e.target.value))} className="w-full accent-orange-500" />
        </label>
      </>
    )}
  </div>
);
