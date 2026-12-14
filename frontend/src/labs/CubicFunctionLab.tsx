import React, { useEffect, useRef, useState } from "react";
import { RotateCcw } from "lucide-react";
import { syncCanvasSize, useContainerSize } from "./canvasUtils";
import { MobileLabShell } from "./MobileLabShell";
import { LegendItem, SimulationLegend } from "./SimulationLegend";

interface CubicFunctionLabProps {
  initialConfig: Record<string, unknown>;
  externalParams: Record<string, unknown> | null;
  syncSeq: number;
  onParamsChange?: (params: Record<string, unknown>) => void;
}

export const CubicFunctionLab: React.FC<CubicFunctionLabProps> = ({
  initialConfig,
  externalParams,
  syncSeq,
}) => {
  const [a, setA] = useState(Number(initialConfig.a ?? 1));
  const [b, setB] = useState(Number(initialConfig.b ?? 0));
  const [c, setC] = useState(Number(initialConfig.c ?? -3));
  const [d, setD] = useState(Number(initialConfig.d ?? 1));
  const [x0, setX0] = useState(Number(initialConfig.x0 ?? 1.2));

  const wrapRef = useRef<HTMLDivElement | null>(null);
  const canvasRef = useRef<HTMLCanvasElement | null>(null);
  const size = useContainerSize(wrapRef);
  const draggingRef = useRef(false);

  useEffect(() => {
    if (initialConfig.a !== undefined) setA(Number(initialConfig.a));
    if (initialConfig.b !== undefined) setB(Number(initialConfig.b));
    if (initialConfig.c !== undefined) setC(Number(initialConfig.c));
    if (initialConfig.d !== undefined) setD(Number(initialConfig.d));
    if (initialConfig.x0 !== undefined) setX0(Number(initialConfig.x0));
  }, [initialConfig]);

  useEffect(() => {
    if (syncSeq > 0 && externalParams) {
      if (externalParams.a !== undefined) setA(Number(externalParams.a));
      if (externalParams.b !== undefined) setB(Number(externalParams.b));
      if (externalParams.c !== undefined) setC(Number(externalParams.c));
      if (externalParams.d !== undefined) setD(Number(externalParams.d));
      if (externalParams.x0 !== undefined) setX0(Number(externalParams.x0));
    }
  }, [syncSeq, externalParams]);

  const f = (x: number) => a * x ** 3 + b * x ** 2 + c * x + d;
  const df = (x: number) => 3 * a * x ** 2 + 2 * b * x + c;

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = syncCanvasSize(canvas, size.width, size.height);
    if (!ctx) return;

    const w = size.width;
    const h = size.height;
    const xMin = -5;
    const xMax = 5;
    const yMin = -6;
    const yMax = 6;
    const toPxX = (x: number) => ((x - xMin) / (xMax - xMin)) * w;
    const toPxY = (y: number) => h - ((y - yMin) / (yMax - yMin)) * h;

    ctx.clearRect(0, 0, w, h);
    ctx.fillStyle = "#FFFFFF";
    ctx.fillRect(0, 0, w, h);

    const stepX = 0.05;
    for (let x = xMin; x < xMax; x += stepX) {
      const slope = df(x + stepX / 2);
      ctx.fillStyle =
        slope >= 0 ? "rgba(16, 185, 129, 0.08)" : "rgba(249, 115, 22, 0.08)";
      const px1 = toPxX(x);
      const px2 = toPxX(x + stepX);
      ctx.fillRect(px1, 0, px2 - px1 + 0.5, h);
    }

    ctx.strokeStyle = "#E2E8F0";
    ctx.lineWidth = 1;
    for (let gx = -4; gx <= 4; gx++) {
      const px = toPxX(gx);
      ctx.beginPath();
      ctx.moveTo(px, 0);
      ctx.lineTo(px, h);
      ctx.stroke();
    }
    for (let gy = -5; gy <= 5; gy++) {
      const py = toPxY(gy);
      ctx.beginPath();
      ctx.moveTo(0, py);
      ctx.lineTo(w, py);
      ctx.stroke();
    }

    ctx.strokeStyle = "#64748B";
    ctx.lineWidth = 1.5;
    ctx.beginPath();
    ctx.moveTo(0, toPxY(0));
    ctx.lineTo(w, toPxY(0));
    ctx.moveTo(toPxX(0), 0);
    ctx.lineTo(toPxX(0), h);
    ctx.stroke();

    ctx.fillStyle = "#64748B";
    ctx.font = "11px 'JetBrains Mono', monospace";
    for (let gx = -4; gx <= 4; gx++) {
      if (gx !== 0) ctx.fillText(String(gx), toPxX(gx) - 4, toPxY(0) + 14);
    }

    ctx.save();
    ctx.strokeStyle = "#F97316";
    ctx.lineWidth = 2;
    ctx.setLineDash([6, 4]);
    ctx.beginPath();
    for (let px = 0; px <= w; px += 2) {
      const x = xMin + (px / w) * (xMax - xMin);
      const py = toPxY(df(x));
      if (px === 0) ctx.moveTo(px, py);
      else ctx.lineTo(px, py);
    }
    ctx.stroke();
    ctx.restore();

    ctx.strokeStyle = "#2563EB";
    ctx.lineWidth = 2.8;
    ctx.beginPath();
    for (let px = 0; px <= w; px += 2) {
      const x = xMin + (px / w) * (xMax - xMin);
      const py = toPxY(f(x));
      if (px === 0) ctx.moveTo(px, py);
      else ctx.lineTo(px, py);
    }
    ctx.stroke();

    const y0 = f(x0);
    const slope0 = df(x0);
    ctx.strokeStyle = "#0F172A";
    ctx.lineWidth = 1.8;
    ctx.beginPath();
    ctx.moveTo(toPxX(xMin), toPxY(slope0 * (xMin - x0) + y0));
    ctx.lineTo(toPxX(xMax), toPxY(slope0 * (xMax - x0) + y0));
    ctx.stroke();

    const disc = b * b - 3 * a * c;
    if (Math.abs(a) > 1e-6 && disc > 0) {
      const roots = [(-b - Math.sqrt(disc)) / (3 * a), (-b + Math.sqrt(disc)) / (3 * a)];
      roots.forEach((rx) => {
        const px = toPxX(rx);
        const py = toPxY(f(rx));
        ctx.fillStyle = "#10B981";
        ctx.beginPath();
        ctx.arc(px, py, 5, 0, Math.PI * 2);
        ctx.fill();
      });
    }

    const mx = toPxX(x0);
    const my = toPxY(y0);
    const clampedMy = Math.max(12, Math.min(h - 12, my));
    ctx.fillStyle = "#DC2626";
    ctx.beginPath();
    ctx.arc(mx, my, 7, 0, Math.PI * 2);
    ctx.fill();
    ctx.strokeStyle = "#FFFFFF";
    ctx.lineWidth = 2;
    ctx.stroke();

    ctx.fillStyle = "#0F172A";
    ctx.font = "bold 12px 'JetBrains Mono', monospace";
    ctx.fillText(`M(${x0.toFixed(2)}; ${y0.toFixed(2)})`, Math.min(mx + 10, w - 130), Math.max(clampedMy - 10, 18));
  }, [a, b, c, d, x0, size.width, size.height]); // eslint-disable-line react-hooks/exhaustive-deps

  const updateX0FromClient = (clientX: number) => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const rect = canvas.getBoundingClientRect();
    const rel = Math.max(0, Math.min(1, (clientX - rect.left) / Math.max(1, rect.width)));
    const nx = -5 + rel * 10;
    setX0(Math.round(nx * 20) / 20);
  };

  const y0 = f(x0);
  const k = df(x0);
  const intercept = y0 - k * x0;

  const disc = b * b - 3 * a * c;
  const extremaInfo = (() => {
    if (Math.abs(a) < 1e-6) return "Suy biến bậc 2 (a = 0)";
    if (disc <= 0) return a > 0 ? "Luôn đồng biến trên ℝ (0 cực trị)" : "Luôn nghịch biến trên ℝ (0 cực trị)";
    const r1 = (-b - Math.sqrt(disc)) / (3 * a);
    const r2 = (-b + Math.sqrt(disc)) / (3 * a);
    const xLeft = Math.min(r1, r2);
    const xRight = Math.max(r1, r2);
    return `Cực trị tại x = ${xLeft.toFixed(2)} (y=${f(xLeft).toFixed(2)}) & x = ${xRight.toFixed(2)} (y=${f(xRight).toFixed(2)}) · Điểm uốn xI = ${(-b / (3 * a)).toFixed(2)}`;
  })();

  const cubicLegend: LegendItem[] = [
    { symbol: "f(x) Xanh", name: "Đồ thị hàm bậc ba y = ax³+bx²+cx+d", role: "Hệ số a quyết định nhánh ngoài cùng đi lên (a > 0) hay đi xuống (a < 0) khi x → +∞.", colorClass: "bg-blue-600 text-white border-blue-600" },
    { symbol: "f'(x) Cam", name: "Đồ thị đạo hàm bậc hai", role: "Dấu của f'(x) quyết định tính đơn điệu: f'(x) > 0 (vùng nền xanh) hàm đồng biến; f'(x) < 0 (nền cam) hàm nghịch biến.", colorClass: "bg-orange-500 text-white border-orange-500" },
    { symbol: "M & Tiếp tuyến", name: "Điểm trượt M(x₀; y₀) & Tiếp tuyến đen", role: "Hệ số góc tiếp tuyến k = f'(x₀): k = 0 tại các điểm cực trị (chấm xanh lục).", colorClass: "bg-red-600 text-white border-red-600" },
    { symbol: "Cực trị & Uốn", name: "Chấm xanh lục (Cực đại / Cực tiểu)", role: "Nghiệm của f'(x) = 0 là hoành độ cực trị; trung điểm hai cực trị là tâm đối xứng (điểm uốn) x_I = −b/(3a).", colorClass: "bg-emerald-600 text-white border-emerald-600" },
  ];

  return (
    <MobileLabShell
      toolbar={
        <div className="p-3.5 border-b border-slate-200 bg-slate-50/70 flex items-center justify-between gap-2 flex-wrap shrink-0">
          <div>
            <h3 className="font-display font-bold text-sm text-slate-900">
              Lab Toán 12 · Khảo sát Hàm bậc ba &amp; Tiếp tuyến
            </h3>
            <p className="text-[11px] text-slate-500">
              Kéo trực tiếp điểm đỏ <span className="font-semibold text-red-600">M(x₀; y₀)</span> trên đồ thị ·{" "}
              <span className="text-emerald-600 font-semibold">Vùng xanh: Đồng biến</span> ·{" "}
              <span className="text-orange-600 font-semibold">Vùng cam: Nghịch biến</span>
            </p>
          </div>
          <button
            type="button"
            onClick={() => {
              setA(1);
              setB(0);
              setC(-3);
              setD(1);
              setX0(1.2);
            }}
            className="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg border border-slate-200 bg-white text-xs font-semibold text-slate-700 hover:bg-slate-100"
          >
            <RotateCcw className="w-3 h-3" />
            Mặc định
          </button>
        </div>
      }
      viewport={
        <div ref={wrapRef} className="relative flex-1 w-full h-full overflow-hidden">
          <canvas
            ref={canvasRef}
            onPointerDown={(e) => {
              draggingRef.current = true;
              e.currentTarget.setPointerCapture(e.pointerId);
              updateX0FromClient(e.clientX);
            }}
            onPointerMove={(e) => {
              if (draggingRef.current) updateX0FromClient(e.clientX);
            }}
            onPointerUp={() => {
              draggingRef.current = false;
            }}
            onPointerCancel={() => {
              draggingRef.current = false;
            }}
            className="absolute inset-0 w-full h-full block cursor-ew-resize touch-none"
          />

          <div className="pointer-events-none absolute top-3 left-3 bg-white/95 border border-slate-200 rounded-xl px-3 py-2 text-[11px] font-mono-num space-y-1 shadow-xs max-w-[90%]">
            <div className="text-blue-600 font-semibold truncate">
              ― f(x) = {a}x³ {b >= 0 ? "+" : ""}{b}x² {c >= 0 ? "+" : ""}{c}x {d >= 0 ? "+" : ""}{d}
            </div>
            <div className="text-orange-600 font-semibold truncate">
              ┈ f'(x) = {3 * a}x² {2 * b >= 0 ? "+" : ""}{2 * b}x {c >= 0 ? "+" : ""}{c}
            </div>
            <div className="text-slate-900 font-bold truncate">
              Tiếp tuyến: y = {k.toFixed(2)}x {intercept >= 0 ? "+" : ""} {intercept.toFixed(2)}
            </div>
          </div>
        </div>
      }
      controls={
        <>
          <div className="border-t border-slate-200 px-3.5 py-2 bg-blue-50/50 text-[11px] font-mono-num text-slate-700 shrink-0">
            <strong className="text-blue-700">Phân tích tức thời:</strong> {extremaInfo}
          </div>

          <div className="border-t border-slate-200 p-3.5 bg-slate-50/70 grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-5 gap-3 shrink-0 min-w-0">
            {[
              { label: "a", val: a, min: -2, max: 2, step: 0.5, set: setA },
              { label: "b", val: b, min: -4, max: 4, step: 0.5, set: setB },
              { label: "c", val: c, min: -6, max: 6, step: 0.5, set: setC },
              { label: "d", val: d, min: -4, max: 4, step: 0.5, set: setD },
              { label: "x₀", val: x0, min: -3.5, max: 3.5, step: 0.1, set: setX0 },
            ].map((item) => (
              <label key={item.label} className="block space-y-1">
                <div className="flex justify-between text-xs font-mono-num">
                  <span className="font-semibold text-slate-700">{item.label}</span>
                  <span className="text-blue-600 font-bold">{item.val.toFixed(1)}</span>
                </div>
                <input type="range" min={item.min} max={item.max} step={item.step} value={item.val} onChange={(e) => item.set(Number(e.target.value))} className="w-full accent-blue-600" />
              </label>
            ))}
          </div>
        </>
      }
      extra={
        <SimulationLegend
          title="Chú thích đại lượng, màu sắc & vai trò (Khảo sát hàm bậc ba)"
          formula="y' = 3ax² + 2bx + c · Phương trình tiếp tuyến: y = f'(x₀)(x − x₀) + f(x₀)"
          items={cubicLegend}
        />
      }
    />
  );
};
