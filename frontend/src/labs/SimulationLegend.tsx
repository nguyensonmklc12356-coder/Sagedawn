import React, { useState } from "react";
import { BookOpen, ChevronDown, ChevronUp, Info } from "lucide-react";

export interface LegendItem {
  symbol: string;
  name: string;
  role: string;
  colorClass?: string;
}

interface SimulationLegendProps {
  title?: string;
  formula?: string;
  items: LegendItem[];
  defaultOpen?: boolean;
}

export const SimulationLegend: React.FC<SimulationLegendProps> = ({
  title = "Chú thích đại lượng, ký hiệu & vai trò",
  formula,
  items,
  defaultOpen = true,
}) => {
  const [open, setOpen] = useState(defaultOpen);

  if (items.length === 0) return null;

  return (
    <div className="border-t border-slate-200 bg-white shrink-0">
      <div className="px-3.5 py-2 bg-slate-50/90 flex items-center justify-between gap-2 flex-wrap">
        <button
          type="button"
          onClick={() => setOpen((v) => !v)}
          className="inline-flex items-center gap-2 text-xs font-bold text-slate-800 hover:text-blue-700"
        >
          <span className="w-5 h-5 rounded-md bg-blue-100 text-blue-700 flex items-center justify-center shrink-0">
            <Info className="w-3.5 h-3.5" />
          </span>
          <span>{title}</span>
          {open ? <ChevronUp className="w-3.5 h-3.5 text-slate-500" /> : <ChevronDown className="w-3.5 h-3.5 text-slate-500" />}
        </button>

        {formula && (
          <span className="inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full bg-blue-50 border border-blue-200 text-[11px] font-mono-num font-semibold text-blue-800">
            <BookOpen className="w-3 h-3 text-blue-600" />
            {formula}
          </span>
        )}
      </div>

      {open && (
        <div className="px-3.5 py-3 grid sm:grid-cols-2 xl:grid-cols-3 gap-2.5 bg-white">
          {items.map((item, idx) => (
            <div
              key={`${item.symbol}-${idx}`}
              className="flex items-start gap-2.5 rounded-xl border border-slate-200/80 bg-slate-50/60 px-3 py-2"
            >
              <span
                className={`mt-0.5 px-1.5 py-0.5 rounded-md text-[11px] font-mono-num font-bold shrink-0 border ${
                  item.colorClass || "bg-slate-900 text-white border-slate-900"
                }`}
              >
                {item.symbol}
              </span>
              <div className="min-w-0">
                <div className="text-[11px] font-bold text-slate-900 leading-snug">{item.name}</div>
                <p className="text-[11px] text-slate-600 leading-relaxed mt-0.5">{item.role}</p>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
};
