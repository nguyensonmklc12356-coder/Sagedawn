import React from "react";
import type { StandingWaveInfo, WaveMode } from "./constants";

interface WaveToolbarProps {
  mode: WaveMode;
  isWhiteLight: boolean;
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
  onApplyConfig: (cfg: Record<string, unknown>) => void;
  onSnapStandingFreq: (freq: number) => void;
}

export const WaveToolbar: React.FC<WaveToolbarProps> = ({
  mode, isWhiteLight,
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
  onApplyConfig,
  onSnapStandingFreq,
}) => (
  <>
      {focusTopic === "wave_practice" && (
        <div className="w-full flex items-center gap-1.5 pb-1.5 border-b border-slate-200/70 flex-wrap font-sans">
          <span className="text-[10.5px] font-bold uppercase tracking-wide text-amber-800 bg-amber-50 border border-amber-200 px-2 py-0.5 rounded-full">
            Bài tập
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
            2. Hai nguồn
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
    {mode === "young" && <>
      <span>{isWhiteLight ? "Ánh sáng trắng" : <>Khoảng vân <b>{fringeI.toFixed(3)} mm</b></>}</span>
      <span>Vị trí M <b>{screenXMm.toFixed(2)} mm</b></span>
      {!isWhiteLight && <span>x/i = <b>{(screenXMm/fringeI).toFixed(2)}</b></span>}
    </>}
      {mode === "standing" && (
        <div className="flex items-center gap-1.5 flex-wrap w-full justify-between">
          <span>
            l = {stringLenM.toFixed(2)} m · λ = {standingInfo.lambdaS.toFixed(2)} m ·{" "}
            <strong className="text-orange-600">
              {standingInfo.antinodes} bụng / {standingInfo.nodes} nút
            </strong>
          </span>
          <div className="flex items-center gap-1">
            <span className="text-[10px] text-slate-500">Chọn bậc</span>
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
                  k={kHarm}
                </button>
              );
            })}
          </div>
        </div>
      )}
  </>
);
