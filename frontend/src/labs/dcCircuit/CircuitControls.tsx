import React from "react";
import type { CircuitMode, LinearFit, LoadType, PracticePoint } from "./constants";

interface CircuitControlsProps {
  mode: CircuitMode;
  focusTopic: string;
  cellKind: "old" | "new";
  rheostatR: number;
  pEmf: number;
  pRInt: number;
  emf: number;
  rInt: number;
  rExt: number;
  shortCircuit: boolean;
  timeSec: number;
  loadType: LoadType;
  probeU: number;
  baseR: number;
  microI: number;
  wireAreaMm2: number;
  onCellKindChange: (kind: "old" | "new") => void;
  onRheostatRChange: (val: number) => void;
  onPEmfChange: (val: number) => void;
  onPRIntChange: (val: number) => void;
  onEmfChange: (val: number) => void;
  onRIntChange: (val: number) => void;
  onRExtChange: (val: number) => void;
  onTimeSecChange: (val: number) => void;
  onLoadTypeChange: (lt: LoadType) => void;
  onProbeUChange: (val: number) => void;
  onBaseRChange: (val: number) => void;
  onMicroIChange: (val: number) => void;
  onWireAreaChange: (val: number) => void;
}

export const CircuitControls: React.FC<CircuitControlsProps> = ({
  mode,
  focusTopic,
  cellKind,
  rheostatR,
  pEmf,
  pRInt,
  emf,
  rInt,
  rExt,
  shortCircuit,
  timeSec,
  loadType,
  probeU,
  baseR,
  microI,
  wireAreaMm2,
  onCellKindChange,
  onRheostatRChange,
  onPEmfChange,
  onPRIntChange,
  onEmfChange,
  onRIntChange,
  onRExtChange,
  onTimeSecChange,
  onLoadTypeChange,
  onProbeUChange,
  onBaseRChange,
  onMicroIChange,
  onWireAreaChange,
}) => (
  <div className="border-t border-slate-200 p-3 bg-slate-50/70 grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-2.5 items-center shrink-0 min-w-0">
    {mode === "practice26" && (
      <>
        <div className="flex gap-1 bg-white border border-slate-200 rounded-xl p-1 col-span-1 sm:col-span-2 lg:col-span-1">
          {[
            { id: "old" as const, lbl: "Pin cũ (r lớn)" },
            { id: "new" as const, lbl: "Pin mới (r nhỏ)" },
          ].map((ck) => (
            <button
              key={ck.id}
              type="button"
              onClick={() => onCellKindChange(ck.id)}
              className={`flex-1 py-1 rounded-lg text-[10px] font-bold ${
                cellKind === ck.id
                  ? ck.id === "old"
                    ? "bg-orange-500 text-white"
                    : "bg-emerald-600 text-white"
                  : "text-slate-600 hover:bg-slate-100"
              }`}
            >
              {ck.lbl}
            </button>
          ))}
        </div>
        <label className="block space-y-1">
          <div className="flex justify-between text-[11px] font-mono-num">
            <span>Biến trở R (0–100Ω)</span>
            <span className="font-bold text-blue-600">{rheostatR} Ω</span>
          </div>
          <input
            type="range"
            min={1}
            max={100}
            step={1}
            value={rheostatR}
            onChange={(e) => onRheostatRChange(Number(e.target.value))}
            className="w-full accent-blue-600"
          />
        </label>
        <label className="block space-y-1">
          <div className="flex justify-between text-[11px] font-mono-num">
            <span>ℰ thực ({cellKind === "old" ? "cũ" : "mới"})</span>
            <span className="font-bold text-orange-600">{pEmf.toFixed(2)} V</span>
          </div>
          <input
            type="range"
            min={1.0}
            max={3.0}
            step={0.05}
            value={pEmf}
            onChange={(e) => onPEmfChange(Number(e.target.value))}
            className="w-full accent-orange-500"
          />
        </label>
        <label className="block space-y-1">
          <div className="flex justify-between text-[11px] font-mono-num">
            <span>r thực ({cellKind === "old" ? "cũ" : "mới"})</span>
            <span className="font-bold text-orange-600">{pRInt.toFixed(2)} Ω</span>
          </div>
          <input
            type="range"
            min={0.2}
            max={4.0}
            step={0.1}
            value={pRInt}
            onChange={(e) => onPRIntChange(Number(e.target.value))}
            className="w-full accent-orange-500"
          />
        </label>
      </>
    )}
    {mode === "source" && (
      <>
        <label className="block space-y-1">
          <div className="flex justify-between text-[11px] font-mono-num"><span>Suất điện động E</span><span className="font-bold text-orange-600">{emf} V</span></div>
          <input type="range" min={3} max={24} step={1} value={emf} onChange={(e) => onEmfChange(Number(e.target.value))} className="w-full accent-orange-500" />
        </label>
        <label className="block space-y-1">
          <div className="flex justify-between text-[11px] font-mono-num"><span>Điện trở trong r</span><span className="font-bold text-orange-600">{rInt.toFixed(1)} Ω</span></div>
          <input type="range" min={0.5} max={5} step={0.5} value={rInt} onChange={(e) => onRIntChange(Number(e.target.value))} className="w-full accent-orange-500" />
        </label>
        <label className={`block space-y-1 ${focusTopic === "energy_power" ? "" : "sm:col-span-2"}`}>
          <div className="flex justify-between text-[11px] font-mono-num"><span>Biến trở mạch ngoài R_N</span><span className="font-bold text-blue-600">{rExt.toFixed(1)} Ω</span></div>
          <input type="range" min={0.5} max={20} step={0.5} value={rExt} disabled={shortCircuit} onChange={(e) => onRExtChange(Number(e.target.value))} className="w-full accent-blue-600 disabled:opacity-40" />
        </label>
        {focusTopic === "energy_power" && (
          <label className="block space-y-1">
            <div className="flex justify-between text-[11px] font-mono-num"><span>Thời gian t (Bài 25)</span><span className="font-bold text-violet-700">{timeSec} s</span></div>
            <input type="range" min={10} max={600} step={10} value={timeSec} onChange={(e) => onTimeSecChange(Number(e.target.value))} className="w-full accent-violet-600" />
          </label>
        )}
      </>
    )}

    {mode === "iv_curve" && (
      <>
        <div className="flex flex-wrap gap-1 bg-white border border-slate-200 rounded-xl p-1 col-span-1 sm:col-span-2">
          {[
            { id: "resistor" as const, lbl: "Điện trở chuẩn" },
            { id: "bulb" as const, lbl: "Đèn sợi đốt" },
            { id: "ntc" as const, lbl: "Nhiệt trở NTC" },
          ].map((lt) => (
            <button
              key={lt.id}
              type="button"
              onClick={() => onLoadTypeChange(lt.id)}
              className={`flex-1 py-1 rounded-lg text-[10px] font-semibold ${loadType === lt.id ? "bg-orange-500 text-white" : "text-slate-600"
                }`}
            >
              {lt.lbl}
            </button>
          ))}
        </div>
        <label className="block space-y-1">
          <div className="flex justify-between text-[11px] font-mono-num"><span>Hiệu điện thế U</span><span className="font-bold text-orange-600">{probeU.toFixed(1)} V</span></div>
          <input type="range" min={0.5} max={12} step={0.5} value={probeU} onChange={(e) => onProbeUChange(Number(e.target.value))} className="w-full accent-orange-500" />
        </label>
        <label className="block space-y-1">
          <div className="flex justify-between text-[11px] font-mono-num"><span>R₀ ban đầu</span><span className="font-bold text-blue-600">{baseR} Ω</span></div>
          <input type="range" min={2} max={20} step={2} value={baseR} onChange={(e) => onBaseRChange(Number(e.target.value))} className="w-full accent-blue-600" />
        </label>
      </>
    )}

    {mode === "micro" && (
      <>
        <label className="block space-y-1 col-span-1 sm:col-span-2">
          <div className="flex justify-between text-[11px] font-mono-num"><span>Cường độ dòng điện I</span><span className="font-bold text-orange-600">{microI.toFixed(1)} A</span></div>
          <input type="range" min={0.5} max={10} step={0.5} value={microI} onChange={(e) => onMicroIChange(Number(e.target.value))} className="w-full accent-orange-500" />
        </label>
        <label className="block space-y-1 col-span-1 sm:col-span-2">
          <div className="flex justify-between text-[11px] font-mono-num"><span>Tiết diện dây đồng S</span><span className="font-bold text-blue-600">{wireAreaMm2.toFixed(1)} mm²</span></div>
          <input type="range" min={0.4} max={4.0} step={0.2} value={wireAreaMm2} onChange={(e) => onWireAreaChange(Number(e.target.value))} className="w-full accent-blue-600" />
        </label>
      </>
    )}
  </div>
);

interface Practice26TableProps {
  oldPts: PracticePoint[];
  newPts: PracticePoint[];
  oldFit: LinearFit | null;
  newFit: LinearFit | null;
}

export const Practice26Table: React.FC<Practice26TableProps> = ({ oldPts, newPts, oldFit, newFit }) => (
  <div className="border-t border-slate-200 p-3 bg-white grid md:grid-cols-2 gap-3 text-[11px] shrink-0">
    {[
      { label: "Pin cũ (r lớn)", pts: oldPts, fit: oldFit, ring: "border-orange-200 bg-orange-50/40", hdr: "text-orange-800" },
      { label: "Pin mới (r nhỏ)", pts: newPts, fit: newFit, ring: "border-emerald-200 bg-emerald-50/40", hdr: "text-emerald-800" },
    ].map((col) => (
      <div key={col.label} className={`rounded-xl border p-2.5 space-y-1.5 ${col.ring}`}>
        <div className="flex items-center justify-between gap-2">
          <span className={`font-bold ${col.hdr}`}>Bảng 26.1 · {col.label}</span>
          {col.fit ? (
            <span className="font-mono-num font-bold text-slate-800">
              ℰ_đo = {col.fit.emfFit.toFixed(2)} V · r_đo = {col.fit.rFit.toFixed(2)} Ω
            </span>
          ) : (
            <span className="text-slate-500">Cần ≥ 2 điểm đo để vẽ đường thẳng</span>
          )}
        </div>
        {col.pts.length > 0 && (
          <div className="flex flex-wrap gap-1.5 font-mono-num">
            {col.pts.map((p, idx) => (
              <span key={idx} className="px-2 py-0.5 rounded bg-white border border-slate-200 text-slate-700">
                #{idx + 1}: I={p.i.toFixed(2)}A, U={p.u.toFixed(2)}V
              </span>
            ))}
          </div>
        )}
      </div>
    ))}
  </div>
);
