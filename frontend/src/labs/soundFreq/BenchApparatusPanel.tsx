import React from "react";
import { Hammer } from "lucide-react";
import { SAMPLE_PRESETS } from "./constants";
import type { HammerPose } from "./constants";

interface BenchApparatusPanelProps {
  visibleOnMobile: boolean;
  usingMic: boolean;
  forkFreq: number;
  distanceCm: number;
  isForkVibrating: boolean;
  ampPower: boolean;
  oscPower: boolean;
  cableConnected: boolean;
  hammerPose: HammerPose;
  realVariance: boolean;
  waveAsymmetry: number;
  noiseLevel: number;
  showIdealGhost: boolean;
  miniWaveRef: React.RefObject<SVGPathElement>;
  onStrikeTuningFork: (overrideFreq?: number) => void;
  onSelectSource: (val: string) => void;
  onToggleCable: () => void;
  onToggleAmpPower: () => void;
  onToggleOscPower: () => void;
  onDistanceChange: (cm: number) => void;
  onRealVarianceChange: (val: boolean) => void;
  onWaveAsymmetryChange: (val: number) => void;
  onNoiseLevelChange: (val: number) => void;
  onShowIdealGhostChange: (val: boolean) => void;
  onApplyNoisePreset: (asym: number, noise: number, regen: boolean) => void;
  onRegenerateDistortion: () => void;
}

export const BenchApparatusPanel: React.FC<BenchApparatusPanelProps> = ({
  visibleOnMobile,
  usingMic,
  forkFreq,
  distanceCm,
  isForkVibrating,
  ampPower,
  oscPower,
  cableConnected,
  hammerPose,
  realVariance,
  waveAsymmetry,
  noiseLevel,
  showIdealGhost,
  miniWaveRef,
  onStrikeTuningFork,
  onSelectSource,
  onToggleCable,
  onToggleAmpPower,
  onToggleOscPower,
  onDistanceChange,
  onRealVarianceChange,
  onWaveAsymmetryChange,
  onNoiseLevelChange,
  onShowIdealGhostChange,
  onApplyNoisePreset,
  onRegenerateDistortion,
}) => {
  // Bench SVG dynamic coords (distanceCm 5..50 -> translate X)
  const offsetX = 50 + (distanceCm / 50) * 225;
  const micTipX = offsetX + 98;
  const midX = (138 + micTipX) / 2;
  const rodTopX = offsetX + 139;

  return (
    <div
      className={`${visibleOnMobile ? "block" : "hidden xl:block"} xl:col-span-5 bg-white rounded-2xl shadow-sm border border-slate-200 overflow-hidden`}
    >
      <div className="bg-slate-800 text-white px-4 py-2.5 flex flex-wrap items-center justify-between gap-2">
        <div>
          <h4 className="text-xs sm:text-sm font-bold flex items-center gap-1.5">
            <span>🔬</span> Hình 10.4. Bố trí thí nghiệm đo tần số sóng âm
          </h4>
          <p className="text-[11px] text-slate-300">Tương tác trực tiếp với âm thoa (4), micro (2), khuếch đại (3)</p>
        </div>
        <span className="font-mono text-xs bg-amber-400 text-slate-950 font-bold px-2 py-0.5 rounded shrink-0">
          {usingMic ? "Micro Trực tiếp" : `f₀ = ${forkFreq} Hz`}
        </span>
      </div>

      {/* Bench SVG */}
      <div className="relative w-full bg-[#5b9bd5] border-b border-slate-200 select-none">
        <svg viewBox="0 0 620 350" className="w-full h-auto block">
          <defs>
            <linearGradient id="sfSkyTableGrad" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stopColor="#5a9bd6" />
              <stop offset="72%" stopColor="#4a8bc6" />
              <stop offset="100%" stopColor="#3b78b0" />
            </linearGradient>
            <linearGradient id="sfMetalGrad" x1="0" y1="0" x2="1" y2="0">
              <stop offset="0%" stopColor="#cbd5e1" />
              <stop offset="50%" stopColor="#f8fafc" />
              <stop offset="100%" stopColor="#94a3b8" />
            </linearGradient>
          </defs>

          <rect x="0" y="0" width="620" height="350" fill="url(#sfSkyTableGrad)" />
          <rect x="0" y="275" width="620" height="75" fill="#376fa3" opacity="0.55" />
          <line x1="0" y1="275" x2="620" y2="275" stroke="#93c5fd" strokeWidth="1" strokeOpacity="0.5" />

          {/* Distance ruler */}
          <g>
            <line x1="138" y1="92" x2={micTipX} y2="92" stroke="#fef08a" strokeWidth="2" strokeDasharray="4 3" />
            <line x1="138" y1="84" x2="138" y2="100" stroke="#fef08a" strokeWidth="2" />
            <line x1={micTipX} y1="84" x2={micTipX} y2="100" stroke="#fef08a" strokeWidth="2" />
            <rect x={midX - 36} y="72" width="72" height="20" rx="4" fill="#0f172a" fillOpacity="0.82" />
            <text x={midX} y="86" textAnchor="middle" fill="#fef08a" fontSize="11" fontWeight="bold" fontFamily="monospace">
              d = {distanceCm} cm
            </text>
          </g>

          {/* Acoustic sound waves */}
          <g opacity={isForkVibrating ? 1 : 0}>
            <path d="M 150 110 Q 168 135 150 160" fill="none" stroke="#fde047" strokeWidth="2.5" strokeLinecap="round" opacity="0.9" />
            <path d="M 172 98 Q 196 135 172 172" fill="none" stroke="#fde047" strokeWidth="2.2" strokeLinecap="round" opacity="0.75" />
            <path d="M 196 86 Q 225 135 196 184" fill="none" stroke="#fde047" strokeWidth="1.8" strokeLinecap="round" opacity="0.6" />
            <path d="M 220 76 Q 254 135 220 194" fill="none" stroke="#fde047" strokeWidth="1.5" strokeLinecap="round" opacity="0.45" />
          </g>

          {/* (4) Tuning Fork & V-Stand */}
          <g>
            <circle cx="88" cy="52" r="12" fill="#0f172a" fillOpacity="0.75" />
            <text x="88" y="56" textAnchor="middle" fill="#ffffff" fontSize="11" fontWeight="bold">(4)</text>

            <g>
              <rect x="115" y="176" width="8" height="36" fill="url(#sfMetalGrad)" stroke="#475569" strokeWidth="1" />
              <path d="M 101 162 Q 101 182 119 182 Q 137 182 137 162" fill="none" stroke="url(#sfMetalGrad)" strokeWidth="9" strokeLinecap="round" />
              <rect
                x="96.5"
                y="72"
                width="9"
                height="92"
                rx="2"
                fill="url(#sfMetalGrad)"
                stroke="#64748b"
                strokeWidth="0.8"
                className={isForkVibrating ? "sf-vibrating-left" : ""}
              />
              <rect
                x="132.5"
                y="72"
                width="9"
                height="92"
                rx="2"
                fill="url(#sfMetalGrad)"
                stroke="#64748b"
                strokeWidth="0.8"
                className={isForkVibrating ? "sf-vibrating-right" : ""}
              />
            </g>

            <polygon points="108,215 128,225 68,295 48,285" fill="#1e293b" stroke="#0f172a" strokeWidth="1.2" />
            <rect x="44" y="268" width="18" height="14" rx="3" fill="#2dd4bf" stroke="#0f766e" strokeWidth="1.2" />
            <line x1="53" y1="295" x2="53" y2="306" stroke="#cbd5e1" strokeWidth="3" />
            <polygon points="124,215 135,228 205,274 195,260" fill="#334155" stroke="#0f172a" strokeWidth="1.2" />
            <circle cx="120" cy="218" r="16" fill="#1e293b" stroke="#0f172a" strokeWidth="1.5" />
            <circle cx="122" cy="218" r="7" fill="#eab308" stroke="#713f12" strokeWidth="1.5" />
          </g>

          {/* (2) Mic Stand Assembly */}
          <g transform={`translate(${offsetX.toFixed(1)}, 0)`}>
            <circle cx="138" cy="40" r="12" fill="#0f172a" fillOpacity="0.75" />
            <text x="138" y="44" textAnchor="middle" fill="#ffffff" fontSize="11" fontWeight="bold">(2)</text>
            <polygon points="95,274 185,274 195,288 85,288" fill="#1e293b" stroke="#0f172a" strokeWidth="1.2" />
            <rect x="136" y="48" width="6" height="228" fill="url(#sfMetalGrad)" stroke="#475569" strokeWidth="0.8" />
            <circle cx="139" cy="92" r="11" fill="#e2e8f0" stroke="#475569" strokeWidth="1.5" />
            <circle cx="139" cy="92" r="5" fill="#334155" />
            <rect x="102" y="88" width="28" height="8" rx="3" fill="#0f172a" />
            <rect x="96" y="87" width="8" height="10" rx="2" fill="#334155" stroke="#94a3b8" strokeWidth="0.8" />
          </g>

          {/* (3) Signal Amplifier Box (clickable) */}
          <g className="cursor-pointer" onClick={onToggleAmpPower}>
            <circle cx="232" cy="222" r="12" fill="#0f172a" fillOpacity="0.75" />
            <text x="232" y="226" textAnchor="middle" fill="#ffffff" fontSize="11" fontWeight="bold">(3)</text>
            <polygon points="255,212 315,212 328,296 242,296" fill="#1e293b" stroke="#0f172a" strokeWidth="2" />
            <polygon points="262,220 308,220 318,278 252,278" fill="#f8fafc" stroke="#94a3b8" strokeWidth="1" />
            <circle cx="275" cy="245" r="5" fill="#475569" />
            <line x1="275" y1="245" x2="275" y2={ampPower ? 233 : 256} stroke="#dc2626" strokeWidth="3.5" strokeLinecap="round" />
            <circle cx="295" cy="245" r="4.5" fill={ampPower ? "#22c55e" : "#475569"} stroke="#334155" strokeWidth="1" />
            <text x="285" y="268" textAnchor="middle" fill="#0f172a" fontSize="7.5" fontWeight="bold">KHUẾCH ĐẠI</text>
          </g>

          {/* Impact ring on right prong when hammer strikes */}
          <circle
            cx="144"
            cy="108"
            r={hammerPose.ringR}
            fill="none"
            stroke="#fef08a"
            strokeWidth="2.8"
            opacity={hammerPose.ringOp}
          />

          {/* Rubber Hammer (React-controlled SVG transform for crisp arc onto prong) */}
          <g
            data-hammer-group="true"
            transform={`translate(${hammerPose.x.toFixed(1)}, ${hammerPose.y.toFixed(1)}) rotate(${hammerPose.angle.toFixed(1)})`}
            className="cursor-pointer"
            onClick={() => onStrikeTuningFork()}
          >
            {/* Invisible larger hit target */}
            <rect x="-18" y="-18" width="160" height="36" fill="transparent" />
            {/* Wooden Handle */}
            <rect x="8" y="-4" width="120" height="8" rx="4" fill="#fde68a" stroke="#b45309" strokeWidth="1.2" />
            {/* End grip cap */}
            <rect x="118" y="-5" width="12" height="10" rx="3" fill="#d97706" stroke="#92400e" strokeWidth="0.9" />
            {/* Metal ferrule collar */}
            <rect x="7" y="-5" width="7" height="10" rx="1.5" fill="#cbd5e1" stroke="#475569" strokeWidth="0.9" />
            {/* Black Rubber Ball Head */}
            <circle cx="0" cy="0" r="13" fill="#1e293b" stroke="#0f172a" strokeWidth="1.6" />
            <circle cx="-4" cy="-4" r="4" fill="#64748b" opacity="0.55" />
          </g>

          {/* Static clickable prompt pill below hammer (never rotates with hammer) */}
          <g className="cursor-pointer" onClick={() => onStrikeTuningFork()}>
            <rect x="176" y="329" width="176" height="17" rx="8.5" fill="#0f172a" fillOpacity="0.65" />
            <text x="264" y="341" textAnchor="middle" fill="#fef08a" fontSize="10" fontWeight="bold">
              Nhấn vào búa để gõ âm thoa
            </text>
          </g>

          {/* (1) Mini Oscilloscope on Bench */}
          <g>
            <circle cx="585" cy="108" r="12" fill="#0f172a" fillOpacity="0.75" />
            <text x="585" y="112" textAnchor="middle" fill="#ffffff" fontSize="11" fontWeight="bold">(1)</text>
            <rect x="360" y="122" width="235" height="162" rx="10" fill="#f1f5f9" stroke="#64748b" strokeWidth="2" />
            <rect x="378" y="284" width="22" height="6" rx="2" fill="#1e293b" />
            <rect x="555" y="284" width="22" height="6" rx="2" fill="#1e293b" />
            <rect x="372" y="136" width="122" height="118" rx="4" fill="#0f172a" stroke="#38bdf8" strokeWidth="1.5" />
            <line x1="372" y1="195" x2="494" y2="195" stroke="#334155" strokeWidth="1" strokeDasharray="2 2" />
            <path ref={miniWaveRef} d="M 374 195 L 492 195" fill="none" stroke="#facc15" strokeWidth="2" />

            <rect x="502" y="136" width="84" height="118" rx="4" fill="#38bdf8" fillOpacity="0.28" stroke="#0284c7" strokeWidth="1" />
            <circle cx="520" cy="152" r="7" fill="#94a3b8" stroke="#475569" />
            <rect x="564" y="144" width="16" height="9" rx="2" fill="#22c55e" />
            <circle cx="520" cy="186" r="6" fill="#cbd5e1" stroke="#475569" />
            <circle cx="546" cy="186" r="6" fill="#cbd5e1" stroke="#475569" />
            <circle cx="570" cy="186" r="6" fill="#cbd5e1" stroke="#475569" />
            <rect x="514" y="202" width="12" height="7" rx="1.5" fill="#ef4444" />
            <rect x="540" y="202" width="12" height="7" rx="1.5" fill="#facc15" />

            <circle cx="522" cy="266" r="7" fill="#cbd5e1" stroke="#334155" strokeWidth="2" />
            <circle cx="522" cy="266" r="2.5" fill="#0f172a" />
            <circle cx="552" cy="266" r="7" fill="#cbd5e1" stroke="#334155" strokeWidth="2" />
            <rect x="374" y="264" width="14" height="8" rx="2" fill={oscPower ? "#22c55e" : "#475569"} />
          </g>

          {/* Cables */}
          <g>
            <path d={`M ${rodTopX} 92 C ${rodTopX + 45} 92, 315 180, 285 220`} fill="none" stroke="#1e293b" strokeWidth="3" />
            <path
              d="M 295 232 C 350 245, 445 295, 522 266"
              fill="none"
              stroke="#0f172a"
              strokeWidth="3.5"
              opacity={cableConnected ? 1 : 0.2}
            />
            {cableConnected && (
              <rect x="516" y="262" width="18" height="9" rx="2" transform="rotate(18 522 266)" fill="#1e293b" />
            )}
          </g>
        </svg>
      </div>

      {/* Apparatus Controls */}
      <div className="p-3.5 space-y-3 bg-slate-50">
        <div className="grid grid-cols-1 sm:grid-cols-2 gap-2.5">
          <button
            type="button"
            onClick={() => onStrikeTuningFork()}
            className="w-full py-2.5 px-3 rounded-xl font-bold text-xs sm:text-sm bg-amber-500 hover:bg-amber-400 active:scale-[0.99] text-slate-950 shadow-sm transition flex items-center justify-center gap-1.5"
          >
            <Hammer className="w-4 h-4" />
            <span>Gõ âm thoa ({forkFreq} Hz)</span>
          </button>

          <div>
            <label className="block text-[11px] font-bold text-slate-700 mb-1">
              Chọn nguồn âm / Âm thoa (4):
            </label>
            <select
              value={usingMic ? "mic" : String(forkFreq)}
              onChange={(e) => onSelectSource(e.target.value)}
              className="w-full rounded-xl border border-slate-300 bg-white px-2.5 py-2 text-xs font-semibold text-slate-800"
            >
              {SAMPLE_PRESETS.map((p) => (
                <option key={p.value} value={p.value}>
                  {p.label}
                </option>
              ))}
              {!usingMic && !SAMPLE_PRESETS.some((p) => p.value === String(forkFreq)) && (
                <option value={String(forkFreq)}>Nguồn tùy chỉnh: f = {forkFreq} Hz</option>
              )}
            </select>
          </div>
        </div>

        {/* Connections & Power */}
        <div className="bg-white p-2.5 rounded-xl border border-slate-200 space-y-2">
          <div className="text-[11px] font-bold text-slate-700 uppercase tracking-wider flex items-center justify-between gap-2">
            <span>⚡ Kết nối &amp; Nguồn điện</span>
            <span
              className={`px-2 py-0.5 rounded-full font-semibold ${
                cableConnected && ampPower && oscPower
                  ? "bg-emerald-100 text-emerald-800"
                  : "bg-rose-100 text-rose-800"
              }`}
            >
              {cableConnected && ampPower && oscPower ? "Đã kết nối chuẩn" : "Chưa đủ kết nối/nguồn"}
            </span>
          </div>
          <div className="grid grid-cols-1 sm:grid-cols-3 gap-1.5 min-w-0">
            <button
              type="button"
              onClick={onToggleCable}
              className={`px-2 py-1.5 rounded-lg text-[11px] font-semibold border transition flex items-center justify-between ${
                cableConnected
                  ? "bg-emerald-50 border-emerald-300 text-emerald-900"
                  : "bg-rose-50 border-rose-300 text-rose-900"
              }`}
            >
              <span>1. CH1</span>
              <span className="font-bold">{cableConnected ? "NỐI" : "RÚT"}</span>
            </button>
            <button
              type="button"
              onClick={onToggleAmpPower}
              className={`px-2 py-1.5 rounded-lg text-[11px] font-semibold border transition flex items-center justify-between ${
                ampPower
                  ? "bg-emerald-50 border-emerald-300 text-emerald-900"
                  : "bg-rose-50 border-rose-300 text-rose-900"
              }`}
            >
              <span>2. Khuếch đại</span>
              <span className="font-bold">{ampPower ? "BẬT" : "TẮT"}</span>
            </button>
            <button
              type="button"
              onClick={onToggleOscPower}
              className={`px-2 py-1.5 rounded-lg text-[11px] font-semibold border transition flex items-center justify-between ${
                oscPower
                  ? "bg-emerald-50 border-emerald-300 text-emerald-900"
                  : "bg-rose-50 border-rose-300 text-rose-900"
              }`}
            >
              <span>3. Dao động kí</span>
              <span className="font-bold">{oscPower ? "BẬT" : "TẮT"}</span>
            </button>
          </div>
        </div>

        {/* Distance + Noise Controls */}
        <div className="bg-white p-2.5 rounded-xl border border-slate-200 space-y-2.5">
          <div>
            <div className="flex items-center justify-between text-xs mb-1">
              <span className="font-bold text-slate-700">Khoảng cách Micro (2) – Âm thoa (4):</span>
              <div className="flex items-center gap-2">
                <span className="font-mono font-bold text-blue-700 bg-blue-50 px-1.5 py-0.5 rounded">
                  {distanceCm} cm {distanceCm === 20 ? "(Chuẩn)" : ""}
                </span>
                <button
                  type="button"
                  onClick={() => onDistanceChange(20)}
                  className="text-[11px] text-blue-600 hover:underline font-semibold"
                >
                  Đặt 20 cm
                </button>
              </div>
            </div>
            <input
              type="range"
              min={5}
              max={50}
              step={1}
              value={distanceCm}
              onChange={(e) => onDistanceChange(parseInt(e.target.value, 10))}
              className="w-full accent-blue-600 cursor-pointer"
            />
          </div>

          <label className="flex items-center justify-between pt-2 border-t border-slate-100 text-[11px] text-slate-700 font-medium cursor-pointer">
            <span>Mô phỏng sai số ngẫu nhiên nhỏ giữa các lần đo (ΔT, Δf):</span>
            <input
              type="checkbox"
              checked={realVariance}
              onChange={(e) => onRealVarianceChange(e.target.checked)}
              className="w-4 h-4 accent-blue-600 rounded"
            />
          </label>

          <div className="pt-2 border-t border-slate-200 space-y-2">
            <div className="flex items-center justify-between gap-2">
              <span className="text-[11px] font-bold text-rose-700">🌊 Tạp âm & Độ lệch chu kì sóng:</span>
              <span
                className={`font-mono text-[10px] px-2 py-0.5 rounded font-bold ${
                  waveAsymmetry === 0 && noiseLevel === 0
                    ? "bg-emerald-100 text-emerald-800"
                    : waveAsymmetry >= 60 || noiseLevel >= 55
                    ? "bg-rose-200 text-rose-950"
                    : "bg-amber-100 text-amber-900"
                }`}
              >
                {waveAsymmetry === 0 && noiseLevel === 0
                  ? "Lí tưởng"
                  : waveAsymmetry >= 60 || noiseLevel >= 55
                  ? "Lệch mạnh"
                  : "Thực tế"}
              </span>
            </div>

            <div className="grid grid-cols-1 sm:grid-cols-3 gap-1.5 min-w-0">
              <button
                type="button"
                onClick={() => onApplyNoisePreset(0, 0, false)}
                className={`py-1 px-1.5 rounded-lg text-[10px] font-bold border transition ${
                  waveAsymmetry === 0 && noiseLevel === 0
                    ? "border-emerald-500 bg-emerald-400 text-slate-950"
                    : "border-slate-300 bg-slate-100 text-slate-700"
                }`}
              >
                1. Lí tưởng
              </button>
              <button
                type="button"
                onClick={() => onApplyNoisePreset(35, 25, true)}
                className={`py-1 px-1.5 rounded-lg text-[10px] font-bold border transition ${
                  (waveAsymmetry > 0 || noiseLevel > 0) && waveAsymmetry < 60 && noiseLevel < 55
                    ? "border-amber-400 bg-amber-400 text-slate-950"
                    : "border-slate-300 bg-slate-100 text-slate-700"
                }`}
              >
                2. Tạp âm vừa
              </button>
              <button
                type="button"
                onClick={() => onApplyNoisePreset(75, 65, true)}
                className={`py-1 px-1.5 rounded-lg text-[10px] font-bold border transition ${
                  waveAsymmetry >= 60 || noiseLevel >= 55
                    ? "border-rose-500 bg-rose-500 text-white"
                    : "border-slate-300 bg-slate-100 text-slate-700"
                }`}
              >
                3. Tạp âm mạnh
              </button>
            </div>

            <div className="grid grid-cols-1 sm:grid-cols-2 gap-2 text-[11px] min-w-0">
              <div>
                <div className="flex justify-between font-semibold text-slate-700">
                  <span>Lệch chu kì</span>
                  <span className="font-mono text-rose-700">{waveAsymmetry}%</span>
                </div>
                <input
                  type="range"
                  min={0}
                  max={100}
                  step={5}
                  value={waveAsymmetry}
                  onChange={(e) => onWaveAsymmetryChange(parseInt(e.target.value, 10))}
                  className="w-full accent-rose-600 cursor-pointer"
                />
              </div>
              <div>
                <div className="flex justify-between font-semibold text-slate-700">
                  <span>Tạp âm nền</span>
                  <span className="font-mono text-amber-700">{noiseLevel}%</span>
                </div>
                <input
                  type="range"
                  min={0}
                  max={100}
                  step={5}
                  value={noiseLevel}
                  onChange={(e) => onNoiseLevelChange(parseInt(e.target.value, 10))}
                  className="w-full accent-amber-500 cursor-pointer"
                />
              </div>
            </div>

            <div className="flex items-center justify-between text-[11px]">
              <label className="flex items-center gap-1.5 text-slate-600 cursor-pointer">
                <input
                  type="checkbox"
                  checked={showIdealGhost}
                  onChange={(e) => onShowIdealGhostChange(e.target.checked)}
                  className="accent-sky-600"
                />
                <span>Đường sóng chuẩn mờ</span>
              </label>
              <button
                type="button"
                onClick={onRegenerateDistortion}
                className="font-bold text-blue-600 hover:underline"
              >
                🎲 Đổi dạng lệch
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};
