import React from "react";
import type { SoundTableStats } from "./constants";

interface MeasurementTableSectionProps {
  visibleOnMobile: boolean;
  trialsT: [string, string, string];
  trialsF: [string, string, string];
  tableStats: SoundTableStats;
  onEditT: (idx: 0 | 1 | 2, val: string) => void;
  onEditF: (idx: 0 | 1 | 2, val: string) => void;
  onFillSample440: () => void;
  onFillSample50: () => void;
  onClearTable: () => void;
}

export const MeasurementTableSection: React.FC<MeasurementTableSectionProps> = ({
  visibleOnMobile,
  trialsT,
  trialsF,
  tableStats,
  onEditT,
  onEditF,
  onFillSample440,
  onFillSample50,
  onClearTable,
}) => {
  return (
    <section
      className={`${visibleOnMobile ? "block" : "hidden xl:block"} bg-white rounded-2xl shadow-sm border border-slate-200 overflow-hidden`}
    >
      <div className="bg-slate-800 text-white px-4 py-2.5 flex flex-wrap items-center justify-between gap-2">
        <div>
          <h4 className="text-xs sm:text-sm font-bold flex items-center gap-2">
            <span>📋</span> Bảng ghi kết quả đo chu kì &amp; xử lí số liệu
          </h4>
          <p className="text-[11px] text-slate-300">
            Nhập trực tiếp hoặc bấm &quot;+ Ghi Lần 1, 2, 3&quot; để tự động tính giá trị trung bình và sai số
          </p>
        </div>
        <div className="flex items-center gap-2 flex-wrap">
          <button
            type="button"
            onClick={onFillSample440}
            className="px-2.5 py-1 rounded-lg text-[11px] font-bold bg-amber-400 hover:bg-amber-300 text-slate-950 transition"
          >
            Mẫu Âm thoa 440 Hz
          </button>
          <button
            type="button"
            onClick={onFillSample50}
            className="px-2.5 py-1 rounded-lg text-[11px] font-bold bg-sky-400 hover:bg-sky-300 text-slate-950 transition"
          >
            Mẫu chuẩn 50 Hz
          </button>
          <button
            type="button"
            onClick={onClearTable}
            className="px-2.5 py-1 rounded-lg text-[11px] font-semibold bg-slate-700 hover:bg-slate-600 text-slate-200 transition"
          >
            Xóa bảng (?)
          </button>
        </div>
      </div>

      <div className="p-4 grid grid-cols-1 lg:grid-cols-12 gap-5 items-start">
        <div className="lg:col-span-7 overflow-x-auto">
          <table className="w-full text-center border-collapse rounded-xl overflow-hidden shadow-sm text-xs sm:text-sm">
            <thead>
              <tr>
                <th rowSpan={2} className="py-2.5 px-3 font-bold w-1/4 bg-[#bfa2b8] text-[#1e1b18] border-2 border-white">
                  Đại lượng
                </th>
                <th colSpan={3} className="py-2 px-3 font-bold bg-[#bfa2b8] text-[#1e1b18] border-2 border-white">
                  Lần đo
                </th>
                <th rowSpan={2} className="py-2.5 px-3 font-bold w-1/4 bg-[#bfa2b8] text-[#1e1b18] border-2 border-white">
                  Giá trị trung bình
                </th>
              </tr>
              <tr>
                <th className="py-1.5 px-2 font-semibold bg-[#dccad8] text-[#1e1b18] border-2 border-white">Lần 1</th>
                <th className="py-1.5 px-2 font-semibold bg-[#dccad8] text-[#1e1b18] border-2 border-white">Lần 2</th>
                <th className="py-1.5 px-2 font-semibold bg-[#dccad8] text-[#1e1b18] border-2 border-white">Lần 3</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td className="py-3 px-3 font-semibold bg-[#e9dfe7] text-slate-900 border-2 border-white">Chu kì T(s)</td>
                {([0, 1, 2] as const).map((idx) => (
                  <td key={`T-${idx}`} className="p-1.5 bg-[#e9dfe7] border-2 border-white">
                    <input
                      type="number"
                      step="any"
                      placeholder="?"
                      value={trialsT[idx]}
                      onChange={(e) => onEditT(idx, e.target.value)}
                      className="w-full text-center font-mono font-bold bg-white/90 rounded-lg py-1 px-1.5 border border-purple-300 text-slate-900"
                    />
                  </td>
                ))}
                <td className="py-3 px-2 font-mono font-extrabold bg-[#e9dfe7] text-purple-950 border-2 border-white">
                  {tableStats.avgTStr}
                </td>
              </tr>
              <tr>
                <td className="py-3 px-3 font-semibold bg-[#e9dfe7] text-slate-900 border-2 border-white">Tần số f(Hz)</td>
                {([0, 1, 2] as const).map((idx) => (
                  <td key={`F-${idx}`} className="p-1.5 bg-[#e9dfe7] border-2 border-white">
                    <input
                      type="number"
                      step="any"
                      placeholder="?"
                      value={trialsF[idx]}
                      onChange={(e) => onEditF(idx, e.target.value)}
                      className="w-full text-center font-mono font-bold bg-white/90 rounded-lg py-1 px-1.5 border border-purple-300 text-slate-900"
                    />
                  </td>
                ))}
                <td className="py-3 px-2 font-mono font-extrabold bg-[#e9dfe7] text-purple-950 border-2 border-white">
                  {tableStats.avgFStr}
                </td>
              </tr>
            </tbody>
          </table>
          <p className="text-[11px] text-slate-500 mt-2">
            💡 Khi nhập Chu kì T(s), hệ thống tự tính f = 1/T (Hz) tương ứng và cập nhật Giá trị trung bình.
          </p>
        </div>

        {/* Error Calculations */}
        <div className="lg:col-span-5 bg-slate-50 rounded-xl p-3.5 border border-slate-200 space-y-2.5 text-xs">
          <h5 className="font-bold text-slate-800 uppercase tracking-wider border-b border-slate-200 pb-1.5">
            📐 Xử lí kết quả & Sai số phép đo (Trang 43)
          </h5>
          <div className="bg-white p-2.5 rounded-lg border border-slate-200">
            <div className="font-semibold text-slate-800">1. Sai số phép đo chu kì (ΔT_dc = 0):</div>
            <div className="font-mono text-[11px] text-slate-600 mt-1">{tableStats.deltaTDetail}</div>
            <div className="font-mono font-bold text-blue-800 mt-1">{tableStats.finalTStr}</div>
          </div>
          <div className="bg-white p-2.5 rounded-lg border border-slate-200">
            <div className="font-semibold text-slate-800">2. Sai số phép đo tần số (Δf_dc = 0):</div>
            <div className="font-mono text-[11px] text-slate-600 mt-1">{tableStats.deltaFDetail}</div>
            <div className="font-mono font-bold text-emerald-800 mt-1">{tableStats.finalFStr}</div>
          </div>
          <div className="bg-amber-50 p-2.5 rounded-lg border border-amber-200 text-xs text-amber-950">
            <strong>Nhận xét:</strong> {tableStats.conclusionText}
          </div>
        </div>
      </div>
    </section>
  );
};
