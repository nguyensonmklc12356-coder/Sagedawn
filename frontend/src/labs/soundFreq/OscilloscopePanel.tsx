import React from "react";
import { TIME_DIV_STEPS, VOLTS_DIV_STEPS, formatTimeDivOSD } from "./constants";

interface OscilloscopePanelProps {
  visibleOnMobile: boolean;
  canvasRef: React.RefObject<HTMLCanvasElement>;
  isFrozen: boolean;
  triggerMode: "AUTO" | "NORM";
  oscPower: boolean;
  cableConnected: boolean;
  ampPower: boolean;
  displayedFreqHz: number;
  voltsDivIndex: number;
  timeDivIndex: number;
  voltsVal: number;
  timeValUs: number;
  timeDivLabel: string;
  periodUs: number;
  periodS: number;
  liveFreqHz: number;
  cursorStartDivs: number;
  cursorSpanDivs: number;
  onCanvasClick: (e: React.MouseEvent<HTMLCanvasElement>) => void;
  onAutoset: () => void;
  onToggleRunStop: () => void;
  onTriggerModeChange: (mode: "AUTO" | "NORM") => void;
  onVoltsDivIndexChange: (updater: (prev: number) => number) => void;
  onTimeDivIndexChange: (nextIdx: number) => void;
  onCursorStartChange: (val: number) => void;
  onCursorSpanChange: (val: number) => void;
  onSnapCursorsToWave: (waveIndex: 1 | 2) => void;
  onRecordTrial: (idx: 0 | 1 | 2) => void;
}

export const OscilloscopePanel: React.FC<OscilloscopePanelProps> = ({
  visibleOnMobile,
  canvasRef,
  isFrozen,
  triggerMode,
  oscPower,
  cableConnected,
  ampPower,
  displayedFreqHz,
  voltsDivIndex,
  timeDivIndex,
  voltsVal,
  timeValUs,
  timeDivLabel,
  periodUs,
  periodS,
  liveFreqHz,
  cursorStartDivs,
  cursorSpanDivs,
  onCanvasClick,
  onAutoset,
  onToggleRunStop,
  onTriggerModeChange,
  onVoltsDivIndexChange,
  onTimeDivIndexChange,
  onCursorStartChange,
  onCursorSpanChange,
  onSnapCursorsToWave,
  onRecordTrial,
}) => {
  return (
    <div
      className={`${visibleOnMobile ? "block" : "hidden xl:block"} xl:col-span-7 bg-white rounded-2xl shadow-sm border border-slate-200 overflow-hidden`}
    >
      <div className="bg-slate-800 text-white px-4 py-2.5 flex flex-wrap items-center justify-between gap-2">
        <div>
          <h4 className="text-xs sm:text-sm font-bold flex items-center gap-1.5">
            <span>📺</span> Hình 10.2. Màn hình dao động kí điện tử
          </h4>
          <p className="text-[11px] text-slate-300">Chỉnh VOLTS/DIV, TIME/DIV, nhấn STOP để đo chu kì T bằng con trỏ</p>
        </div>
        <span
          className={`font-mono text-xs font-bold px-2.5 py-1 rounded ${
            isFrozen ? "bg-rose-500 text-white" : "bg-emerald-400 text-slate-950"
          }`}
        >
          {isFrozen ? "HOLD • STOP (Đang giữ sóng)" : "TRIG'D • RUN"}
        </span>
      </div>

      {/* Front Panel Replica */}
      <div className="p-3 bg-gradient-to-b from-slate-200 to-slate-300 border-b border-slate-300">
        <div className="bg-[#e8eef5] rounded-2xl p-3 border-2 border-slate-400 shadow-inner grid grid-cols-1 lg:grid-cols-12 gap-3 items-center">
          {/* LCD Screen */}
          <div className="lg:col-span-7 bg-[#1e293b] p-2 rounded-xl border-2 border-[#38bdf8] shadow-lg">
            <div className="flex flex-wrap items-center justify-between gap-1 text-[11px] font-mono px-2 py-1 bg-slate-900 text-slate-200 border-b border-slate-700 rounded-t">
              <div className="flex items-center gap-2">
                <span className="px-1.5 bg-amber-400 text-slate-950 font-bold rounded-sm">CH1</span>
                <span
                  className={`font-bold ${
                    triggerMode === "NORM"
                      ? "text-amber-400"
                      : isFrozen
                      ? "text-rose-400"
                      : "text-emerald-400"
                  }`}
                >
                  {triggerMode === "NORM" ? "NORM (WAIT)" : isFrozen ? "STOP" : "AUTO"}
                </span>
              </div>
              <div className="flex items-center gap-1">
                <span className="text-purple-400 font-bold">T</span>
                <span className="text-sky-300">0.000us</span>
              </div>
              <div className="text-amber-300 font-bold">
                {oscPower && cableConnected && ampPower
                  ? `f = ${displayedFreqHz.toFixed(1)} Hz`
                  : "f = --- Hz"}
              </div>
            </div>

            <div className="relative w-full aspect-[5/4] bg-[#05080f] overflow-hidden">
              <canvas
                ref={canvasRef}
                width={600}
                height={480}
                onClick={onCanvasClick}
                className="w-full h-full block cursor-crosshair touch-none"
                title="Nhấp vào màn hình để đặt nhanh con trỏ B"
              />
            </div>

            <div className="grid grid-cols-1 sm:grid-cols-3 gap-1 text-[10px] font-mono px-1.5 py-1 bg-slate-900 text-slate-200 border-t border-slate-700 rounded-b min-w-0">
              <div className="bg-slate-950/90 px-1.5 py-1 rounded border border-slate-700 leading-tight">
                <div className="text-red-400 font-bold">
                  1 {voltsVal >= 1000 ? `${(voltsVal / 1000).toFixed(1)}V~` : `${voltsVal.toFixed(1)}mV~`} 0.00div
                </div>
                <div className="text-amber-300 opacity-80">2 100mV~ 0.00div</div>
              </div>
              <div className="bg-slate-950/90 px-1.5 py-1 rounded border border-slate-700 leading-tight text-center">
                <div className="text-slate-300">(1MS/s) Depth:10K</div>
                <div className="text-white font-bold">M:{formatTimeDivOSD(timeValUs)}</div>
              </div>
              <div className="bg-slate-950/90 px-1.5 py-1 rounded border border-slate-700 leading-tight flex flex-col justify-between items-end">
                <div className="text-amber-400 font-bold">1 rising 0.00mV</div>
                <div className="text-cyan-300 font-bold">
                  Δt = {periodUs >= 1000 ? `${(periodUs / 1000).toFixed(2)}ms` : `${periodUs.toFixed(0)}us`}
                </div>
              </div>
            </div>
          </div>

          {/* Blue Hardware Panel */}
          <div className="lg:col-span-5 bg-[#4692dd] rounded-xl p-2.5 text-white border border-blue-700 shadow-inner space-y-2.5">
            <div className="flex flex-wrap items-center justify-between gap-1.5 pb-2 border-b border-blue-400/50">
              <span className="text-[11px] font-extrabold uppercase tracking-wider text-sky-100">Bảng Điều Khiển</span>
              <div className="flex items-center gap-1.5">
                <button
                  type="button"
                  onClick={onAutoset}
                  className="px-2 py-1 rounded-lg text-[11px] font-bold bg-sky-200 hover:bg-white text-slate-900 shadow transition"
                >
                  AUTOSET
                </button>
                <button
                  type="button"
                  onClick={onToggleRunStop}
                  className={`px-2.5 py-1 rounded-lg text-[11px] font-extrabold shadow transition ${
                    isFrozen ? "bg-rose-500 text-white" : "bg-emerald-400 text-slate-950"
                  }`}
                >
                  {isFrozen ? "STOP (Nhấn RUN)" : "RUN / STOP"}
                </button>
              </div>
            </div>

            {/* TRIGGER */}
            <div className="bg-blue-900/55 p-2 rounded-lg border border-blue-300/30">
              <div className="flex items-center justify-between text-[11px] mb-1">
                <span className="font-bold text-sky-100">TRIGGER:</span>
                <span
                  className={`font-mono text-[10px] px-1.5 py-0.5 rounded font-bold ${
                    triggerMode === "AUTO" ? "bg-emerald-400 text-slate-950" : "bg-amber-300 text-slate-950"
                  }`}
                >
                  {triggerMode === "AUTO" ? "AUTO (Chuẩn)" : "NORM (Trôi sóng)"}
                </span>
              </div>
              <div className="grid grid-cols-2 gap-1.5">
                <button
                  type="button"
                  onClick={() => onTriggerModeChange("AUTO")}
                  className={`py-1 px-2 rounded text-[11px] font-bold ${
                    triggerMode === "AUTO" ? "bg-amber-400 text-slate-950 shadow" : "bg-blue-800/80 text-blue-100"
                  }`}
                >
                  AUTO
                </button>
                <button
                  type="button"
                  onClick={() => onTriggerModeChange("NORM")}
                  className={`py-1 px-2 rounded text-[11px] font-bold ${
                    triggerMode === "NORM" ? "bg-amber-400 text-slate-950 shadow" : "bg-blue-800/80 text-blue-100"
                  }`}
                >
                  NORM
                </button>
              </div>
            </div>

            {/* VOLTS/DIV */}
            <div className="bg-blue-900/55 p-2 rounded-lg border border-blue-300/30 space-y-1">
              <div className="flex items-center justify-between text-[11px]">
                <span className="font-bold">VOLTS/DIV:</span>
                <span className="font-mono font-bold text-amber-300">
                  {voltsVal >= 1000 ? `${voltsVal / 1000} V/div` : `${voltsVal} mV/div`}
                </span>
              </div>
              <div className="flex items-center gap-1.5">
                <button
                  type="button"
                  onClick={() => onVoltsDivIndexChange((v) => Math.max(0, v - 1))}
                  className="px-2 py-0.5 rounded bg-blue-800 hover:bg-blue-700 font-bold text-xs"
                >
                  −
                </button>
                <input
                  type="range"
                  min={0}
                  max={VOLTS_DIV_STEPS.length - 1}
                  step={1}
                  value={voltsDivIndex}
                  onChange={(e) => onVoltsDivIndexChange(() => parseInt(e.target.value, 10))}
                  className="flex-1 accent-amber-400 cursor-pointer"
                />
                <button
                  type="button"
                  onClick={() => onVoltsDivIndexChange((v) => Math.min(VOLTS_DIV_STEPS.length - 1, v + 1))}
                  className="px-2 py-0.5 rounded bg-blue-800 hover:bg-blue-700 font-bold text-xs"
                >
                  +
                </button>
              </div>
            </div>

            {/* SEC/DIV */}
            <div className="bg-blue-900/55 p-2 rounded-lg border border-blue-300/30 space-y-1">
              <div className="flex items-center justify-between text-[11px]">
                <span className="font-bold">SEC/DIV (1 ô):</span>
                <span className="font-mono font-bold text-amber-300">{timeDivLabel}</span>
              </div>
              <div className="flex items-center gap-1.5">
                <button
                  type="button"
                  onClick={() => onTimeDivIndexChange(Math.max(0, timeDivIndex - 1))}
                  className="px-2 py-0.5 rounded bg-blue-800 hover:bg-blue-700 font-bold text-xs"
                >
                  −
                </button>
                <input
                  type="range"
                  min={0}
                  max={TIME_DIV_STEPS.length - 1}
                  step={1}
                  value={timeDivIndex}
                  onChange={(e) => onTimeDivIndexChange(parseInt(e.target.value, 10))}
                  className="flex-1 accent-amber-400 cursor-pointer"
                />
                <button
                  type="button"
                  onClick={() => onTimeDivIndexChange(Math.min(TIME_DIV_STEPS.length - 1, timeDivIndex + 1))}
                  className="px-2 py-0.5 rounded bg-blue-800 hover:bg-blue-700 font-bold text-xs"
                >
                  +
                </button>
              </div>
            </div>

            {/* Cursors */}
            <div className="bg-slate-900/85 p-2 rounded-lg border border-cyan-400/40 space-y-1.5">
              <div className="flex items-center justify-between text-[11px]">
                <span className="font-bold text-cyan-300">📏 Thước đo 1 chu kì:</span>
                <button
                  type="button"
                  onClick={() => onSnapCursorsToWave(1)}
                  className="text-[10px] bg-cyan-400 hover:bg-cyan-300 text-slate-950 font-bold px-2 py-0.5 rounded"
                >
                  Khớp 1 chu kì
                </button>
              </div>
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-1.5 text-[11px] font-mono min-w-0">
                <div className="bg-slate-800 px-2 py-0.5 rounded">
                  N: <span className="text-amber-300 font-bold">{cursorSpanDivs.toFixed(2)} ô</span>
                </div>
                <div className="bg-slate-800 px-2 py-0.5 rounded">
                  T: <span className="text-emerald-300 font-bold">{periodS.toFixed(5)} s</span>
                </div>
              </div>
              <div className="flex items-center gap-1.5 text-[10px]">
                <span className="text-slate-300 w-20">Đầu A:</span>
                <input
                  type="range"
                  min={0.2}
                  max={6.5}
                  step={0.05}
                  value={cursorStartDivs}
                  onChange={(e) => onCursorStartChange(parseFloat(e.target.value))}
                  className="flex-1 accent-cyan-400 cursor-pointer"
                />
              </div>
              <div className="flex items-center gap-1.5 text-[10px]">
                <span className="text-slate-300 w-20">Rộng N (ô):</span>
                <input
                  type="range"
                  min={0.5}
                  max={9.5}
                  step={0.05}
                  value={cursorSpanDivs}
                  onChange={(e) => onCursorSpanChange(parseFloat(e.target.value))}
                  className="flex-1 accent-cyan-400 cursor-pointer"
                />
              </div>
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-1.5 pt-0.5 min-w-0">
                <button
                  type="button"
                  onClick={() => onSnapCursorsToWave(1)}
                  className="py-1 px-1.5 rounded bg-slate-800 hover:bg-slate-700 text-cyan-200 text-[10px] font-semibold border border-cyan-500/30"
                >
                  Đo Sóng 1
                </button>
                <button
                  type="button"
                  onClick={() => onSnapCursorsToWave(2)}
                  className="py-1 px-1.5 rounded bg-slate-800 hover:bg-slate-700 text-cyan-200 text-[10px] font-semibold border border-cyan-500/30"
                >
                  Đo Sóng 2 (lệch)
                </button>
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* Live Formula Readout + Record Buttons */}
      <div className="p-3.5 bg-slate-50 flex flex-wrap items-center justify-between gap-2.5">
        <div className="space-y-1 text-xs">
          <div className="font-semibold text-slate-800">
            Công thức đọc trên màn hình:{" "}
            <span className="font-mono bg-white px-2 py-0.5 rounded border border-slate-200 text-blue-800 font-bold">
              T = Số ô (N) × TIME/DIV
            </span>
          </div>
          <div className="font-mono text-slate-600">
            N = {cursorSpanDivs.toFixed(2).replace(".", ",")} ô × {timeDivLabel} ={" "}
            {periodS.toFixed(5).replace(".", ",")} s ⇒ f = 1/T ≈{" "}
            {liveFreqHz.toFixed(1).replace(".", ",")} Hz
          </div>
        </div>

        <div className="flex items-center gap-1.5 flex-wrap">
          {([0, 1, 2] as const).map((idx) => (
            <button
              key={idx}
              type="button"
              onClick={() => onRecordTrial(idx)}
              className="px-2.5 py-1.5 rounded-xl text-xs font-bold bg-purple-700 hover:bg-purple-600 text-white shadow-sm transition"
            >
              + Ghi Lần {idx + 1}
            </button>
          ))}
        </div>
      </div>
    </div>
  );
};
