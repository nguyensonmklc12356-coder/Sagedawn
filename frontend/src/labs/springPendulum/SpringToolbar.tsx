import { Box, ChartSpline, CircleDot, Layers, Maximize2, Minimize2, Zap } from "lucide-react";
import type { ViewFocus } from "./constants";

const views = [
  ["model2d", "2D", "Mô hình 2D", Layers],
  ["model3d", "3D", "Mô hình 3D", Box],
  ["phase", "Pha", "Đường tròn pha", CircleDot],
  ["graph", "Đồ thị", "Đồ thị theo thời gian", ChartSpline],
  ["energy", "Năng lượng", "Năng lượng theo li độ", Zap],
] as const;

interface ToolbarProps {
  viewFocus: ViewFocus;
  onSelectViewFocus: (view: ViewFocus) => void;
  expanded: boolean;
  onExpand: () => void;
  focusTopic: string;
  onApplyConfig: (cfg: Record<string, unknown>) => void;
}

export function SpringToolbar({ viewFocus, onSelectViewFocus, expanded, onExpand, focusTopic, onApplyConfig }: ToolbarProps) {
  return <>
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

    <div className="sp-tabs" role="group" aria-label="Góc quan sát">
      {views.map(([id, label, title, Icon]) =>
        <button key={id} type="button" title={title} aria-label={title} aria-pressed={viewFocus === id} onClick={() => onSelectViewFocus(id)}>
          <Icon size={17}/><span>{label}</span>
        </button>
      )}
      <button type="button" className="sp-expand" aria-label={expanded ? "Thu nhỏ" : "Toàn màn hình"} title={expanded ? "Thu nhỏ" : "Toàn màn hình"} onClick={onExpand}>
        {expanded ? <Minimize2 size={18}/> : <Maximize2 size={18}/>}
      </button>
    </div>
  </>;
}
