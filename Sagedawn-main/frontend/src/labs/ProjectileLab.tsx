import React, { useEffect, useMemo, useRef, useState } from "react";
import { Play, RotateCcw } from "lucide-react";
import { syncCanvasSize, useContainerSize } from "./canvasUtils";
import { MobileLabShell } from "./MobileLabShell";
import { LegendItem, SimulationLegend } from "./SimulationLegend";

interface ProjectileLabProps {
  initialConfig: Record<string, unknown>;
  externalParams: Record<string, unknown> | null;
  syncSeq: number;
  onParamsChange?: (params: Record<string, unknown>) => void;
}

const PLANETS = {
  earth: { name: "Trái Đất", g: 9.81, sky: "#F8FAFC", ground: "#DCFCE7" },
  moon: { name: "Mặt Trăng", g: 1.62, sky: "#F1F5F9", ground: "#E2E8F0" },
  mars: { name: "Sao Hỏa", g: 3.72, sky: "#FFF7ED", ground: "#FFEDD5" },
} as const;

type PlanetKey = keyof typeof PLANETS;

function simulateTrajectory(v0: number, angleDeg: number, h0: number, g: number, dragCoeff: number) {
  const rad = (angleDeg * Math.PI) / 180;
  let x = 0;
  let y = h0;
  let vx = v0 * Math.cos(rad);
  let vy = v0 * Math.sin(rad);
  let t = 0;
  const dt = 0.025;
  const points: { x: number; y: number; t: number }[] = [{ x, y, t }];
  let maxH = y;

  for (let step = 0; step < 6000; step++) {
    const speed = Math.hypot(vx, vy);
    const ax = -dragCoeff * speed * vx;
    const ay = -g - dragCoeff * speed * vy;
    vx += ax * dt;
    vy += ay * dt;
    x += vx * dt;
    y += vy * dt;
    t += dt;
    if (y > maxH) maxH = y;
    if (y <= 0 && step > 0) {
      points.push({ x, y: 0, t });
      break;
    }
    points.push({ x, y, t });
  }
  return { points, maxH, range: points[points.length - 1].x, flightTime: t };
}

export const ProjectileLab: React.FC<ProjectileLabProps> = ({
  initialConfig,
  externalParams,
  syncSeq,
}) => {
  const [v0, setV0] = useState(Number(initialConfig.v0 ?? 28));
  const [angle, setAngle] = useState(Number(initialConfig.angle ?? 45));
  const [h0, setH0] = useState(Number(initialConfig.h0 ?? 2));
  const [planet, setPlanet] = useState<PlanetKey>((initialConfig.planet as PlanetKey) ?? "earth");
  const [airDrag, setAirDrag] = useState(Boolean(initialConfig.airDrag ?? true));
  const [launchCount, setLaunchCount] = useState(0);

  const wrapRef = useRef<HTMLDivElement | null>(null);
  const canvasRef = useRef<HTMLCanvasElement | null>(null);
  const size = useContainerSize(wrapRef);

  useEffect(() => {
    if (initialConfig.v0 !== undefined) setV0(Number(initialConfig.v0));
    if (initialConfig.angle !== undefined) setAngle(Number(initialConfig.angle));
    if (initialConfig.h0 !== undefined) setH0(Number(initialConfig.h0));
    if (initialConfig.planet) setPlanet(initialConfig.planet as PlanetKey);
    if (initialConfig.airDrag !== undefined) setAirDrag(Boolean(initialConfig.airDrag));
    setLaunchCount((c) => c + 1);
  }, [initialConfig]);

  useEffect(() => {
    if (syncSeq > 0 && externalParams) {
      if (externalParams.v0 !== undefined) setV0(Number(externalParams.v0));
      if (externalParams.angle !== undefined) setAngle(Number(externalParams.angle));
      if (externalParams.h0 !== undefined) setH0(Number(externalParams.h0));
      if (externalParams.planet) setPlanet(externalParams.planet as PlanetKey);
      if (externalParams.airDrag !== undefined) setAirDrag(Boolean(externalParams.airDrag));
      setLaunchCount((c) => c + 1);
    }
  }, [syncSeq, externalParams]);

  const g = PLANETS[planet].g;
  const ideal = useMemo(() => simulateTrajectory(v0, angle, h0, g, 0), [v0, angle, h0, g]);
  const real = useMemo(
    () => simulateTrajectory(v0, angle, h0, g, airDrag ? 0.008 : 0),
    [v0, angle, h0, g, airDrag]
  );

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = syncCanvasSize(canvas, size.width, size.height);
    if (!ctx) return;

    let animId = 0;
    const startTs = performance.now();

    const render = (now: number) => {
      const elapsed = (now - startTs) / 1000;
      const w = size.width;
      const h = size.height;
      syncCanvasSize(canvas, w, h);

      const pMeta = PLANETS[planet];
      ctx.fillStyle = pMeta.sky;
      ctx.fillRect(0, 0, w, h);

      const groundH = 34;
      ctx.fillStyle = pMeta.ground;
      ctx.fillRect(0, h - groundH, w, groundH);
      ctx.strokeStyle = "#94A3B8";
      ctx.lineWidth = 1.5;
      ctx.beginPath();
      ctx.moveTo(0, h - groundH);
      ctx.lineTo(w, h - groundH);
      ctx.stroke();

      const maxX = Math.max(40, ideal.range * 1.12);
      const maxY = Math.max(20, ideal.maxH * 1.25);
      const padL = 42;
      const padR = 24;
      const padT = 24;
      const usableW = Math.max(40, w - padL - padR);
      const usableH = Math.max(40, h - groundH - padT);

      const toPxX = (x: number) => padL + (x / maxX) * usableW;
      const toPxY = (y: number) => h - groundH - (y / maxY) * usableH;

      ctx.strokeStyle = "#E2E8F0";
      ctx.lineWidth = 1;
      for (let i = 1; i <= 5; i++) {
        const gx = (maxX * i) / 5;
        ctx.beginPath();
        ctx.moveTo(toPxX(gx), padT);
        ctx.lineTo(toPxX(gx), h - groundH);
        ctx.stroke();
        ctx.fillStyle = "#64748B";
        ctx.font = "10px 'JetBrains Mono', monospace";
        ctx.fillText(`${Math.round(gx)}m`, toPxX(gx) - 10, h - groundH + 15);
      }

      if (h0 > 0) {
        ctx.fillStyle = "#64748B";
        ctx.fillRect(padL - 8, toPxY(h0), 16, h - groundH - toPxY(h0));
      }

      ctx.save();
      ctx.strokeStyle = "#2563EB";
      ctx.lineWidth = 2;
      ctx.setLineDash([6, 4]);
      ctx.beginPath();
      ideal.points.forEach((pt, idx) => {
        if (idx === 0) ctx.moveTo(toPxX(pt.x), toPxY(pt.y));
        else ctx.lineTo(toPxX(pt.x), toPxY(pt.y));
      });
      ctx.stroke();
      ctx.restore();

      const activePts = airDrag ? real.points : ideal.points;
      if (airDrag) {
        ctx.strokeStyle = "#F97316";
        ctx.lineWidth = 2.6;
        ctx.beginPath();
        real.points.forEach((pt, idx) => {
          if (idx === 0) ctx.moveTo(toPxX(pt.x), toPxY(pt.y));
          else ctx.lineTo(toPxX(pt.x), toPxY(pt.y));
        });
        ctx.stroke();
      }

      const totalT = activePts[activePts.length - 1].t;
      const speedMul = Math.max(1.2, totalT / 2.8);
      const curT = Math.min(totalT, elapsed * speedMul);
      let hi = activePts.findIndex((p) => p.t >= curT);
      if (hi < 0) hi = activePts.length - 1;
      const lo = Math.max(0, hi - 1);
      const p0 = activePts[lo];
      const p1 = activePts[hi];
      const segDt = Math.max(1e-5, p1.t - p0.t);
      const frac = lo === hi ? 0 : Math.max(0, Math.min(1, (curT - p0.t) / segDt));
      const curX = p0.x + (p1.x - p0.x) * frac;
      const curY = p0.y + (p1.y - p0.y) * frac;
      const instVx = lo === hi ? 0 : (p1.x - p0.x) / segDt;
      const instVy = lo === hi ? 0 : (p1.y - p0.y) / segDt;

      const cx = toPxX(curX);
      const cy = toPxY(curY);

      // Draw smooth horizontal vx (emerald) and vertical vy (red) velocity component arrows
      if (curT < totalT) {
        const vScale = 1.3;
        const drawVel = (dx: number, dy: number, col: string, lbl: string) => {
          if (Math.hypot(dx, dy) < 4) return;
          const x2 = cx + dx;
          const y2 = cy + dy;
          const ang = Math.atan2(y2 - cy, x2 - cx);
          ctx.strokeStyle = col;
          ctx.fillStyle = col;
          ctx.lineWidth = 2;
          ctx.beginPath();
          ctx.moveTo(cx, cy);
          ctx.lineTo(x2, y2);
          ctx.stroke();
          ctx.beginPath();
          ctx.moveTo(x2, y2);
          ctx.lineTo(x2 - 7 * Math.cos(ang - 0.5), y2 - 7 * Math.sin(ang - 0.5));
          ctx.lineTo(x2 - 7 * Math.cos(ang + 0.5), y2 - 7 * Math.sin(ang + 0.5));
          ctx.closePath();
          ctx.fill();
          ctx.font = "bold 10px 'JetBrains Mono', monospace";
          ctx.fillText(lbl, x2 + 4, y2 - 3);
        };
        drawVel(instVx * vScale, 0, "#10B981", "vₓ");
        drawVel(0, -instVy * vScale, "#DC2626", "vᵧ");
      }

      ctx.fillStyle = airDrag ? "#F97316" : "#2563EB";
      ctx.beginPath();
      ctx.arc(cx, cy, 7.5, 0, Math.PI * 2);
      ctx.fill();
      ctx.strokeStyle = "#FFFFFF";
      ctx.lineWidth = 2;
      ctx.stroke();

      if (curT < totalT) {
        animId = requestAnimationFrame(render);
      }
    };

    animId = requestAnimationFrame(render);
    return () => cancelAnimationFrame(animId);
  }, [ideal, real, planet, h0, airDrag, launchCount, size.width, size.height]);

  const projLegend: LegendItem[] = [
    { symbol: "v₀ (m/s), α", name: "Vận tốc ban đầu & Góc ném", role: "Góc α = 45° cho tầm xa lớn nhất khi h₀ = 0 và không có lực cản không khí.", colorClass: "bg-orange-500 text-white border-orange-500" },
    { symbol: "vₓ, vᵧ", name: "Thành phần vận tốc ngang & đứng", role: "vₓ (xanh lá) gần như không đổi nếu k = 0; vᵧ (đỏ) giảm dần do trọng lực g, bằng 0 tại đỉnh H_max.", colorClass: "bg-emerald-600 text-white border-emerald-600" },
    { symbol: "Đường xanh", name: "Quỹ đạo parabol lý tưởng (k = 0)", role: "Chuyển động chỉ dưới tác dụng trọng lực P = mg, bỏ qua ma sát không khí.", colorClass: "bg-blue-600 text-white border-blue-600" },
    { symbol: "Đường cam", name: "Quỹ đạo thực tế có lực cản", role: "Lực cản làm giảm cả độ cao cực đại H_max lẫn tầm bay xa L so với trường hợp lý tưởng.", colorClass: "bg-orange-600 text-white border-orange-600" },
  ];

  return (
    <MobileLabShell
      toolbar={
        <div className="p-3.5 border-b border-slate-200 bg-slate-50/70 flex items-center justify-between gap-2 flex-wrap shrink-0">
          <div>
            <h3 className="font-display font-bold text-sm text-slate-900">
              Lab Vật lý 10 · Chuyển động Ném xiên &amp; Lực cản không khí
            </h3>
            <div className="text-[11px] font-mono-num text-slate-600 mt-0.5">
              {PLANETS[planet].name} (g = {g} m/s²) ·{" "}
              <span className="text-blue-600 font-semibold">Lý tưởng: L = {ideal.range.toFixed(1)}m</span>
              {airDrag && (
                <span className="text-orange-600 font-semibold">
                  {" "}· Thực tế: L = {real.range.toFixed(1)}m (Hmax = {real.maxH.toFixed(1)}m)
                </span>
              )}
            </div>
          </div>

          <div className="flex items-center gap-1.5">
            <button
              type="button"
              onClick={() => setLaunchCount((c) => c + 1)}
              className="inline-flex items-center gap-1 px-3 py-1.5 rounded-lg bg-orange-500 hover:bg-orange-600 text-white text-xs font-semibold"
            >
              <Play className="w-3.5 h-3.5" />
              Bắn lại
            </button>
            <button
              type="button"
              onClick={() => {
                setV0(28);
                setAngle(45);
                setH0(2);
                setPlanet("earth");
                setAirDrag(true);
                setLaunchCount((c) => c + 1);
              }}
              className="p-1.5 rounded-lg border border-slate-200 bg-white hover:bg-slate-100 text-slate-700"
            >
              <RotateCcw className="w-3.5 h-3.5" />
            </button>
          </div>
        </div>
      }
      viewport={
        <div ref={wrapRef} className="relative flex-1 w-full h-full overflow-hidden">
          <canvas ref={canvasRef} className="absolute inset-0 w-full h-full block touch-none" />
          <div className="pointer-events-none absolute top-3 right-3 bg-white/95 border border-slate-200 rounded-xl px-3 py-2 text-[11px] space-y-1 shadow-xs">
            <div className="text-blue-600 font-semibold">┈ Quỹ đạo lý tưởng (k = 0)</div>
            {airDrag && <div className="text-orange-600 font-semibold">― Có lực cản không khí</div>}
          </div>
        </div>
      }
      controls={
        <div className="border-t border-slate-200 p-3.5 bg-slate-50/70 grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-5 gap-3 items-center shrink-0 min-w-0">
          <label className="block space-y-1">
            <div className="flex justify-between text-xs font-mono-num"><span>v₀</span><span className="font-bold text-orange-600">{v0} m/s</span></div>
            <input type="range" min={10} max={50} step={1} value={v0} onChange={(e) => setV0(Number(e.target.value))} className="w-full accent-orange-500" />
          </label>

          <label className="block space-y-1">
            <div className="flex justify-between text-xs font-mono-num"><span>Góc α</span><span className="font-bold text-orange-600">{angle}°</span></div>
            <input type="range" min={10} max={80} step={1} value={angle} onChange={(e) => setAngle(Number(e.target.value))} className="w-full accent-orange-500" />
          </label>

          <label className="block space-y-1">
            <div className="flex justify-between text-xs font-mono-num"><span>Độ cao h₀</span><span className="font-bold text-orange-600">{h0} m</span></div>
            <input type="range" min={0} max={20} step={1} value={h0} onChange={(e) => setH0(Number(e.target.value))} className="w-full accent-orange-500" />
          </label>

          <select value={planet} onChange={(e) => setPlanet(e.target.value as PlanetKey)} className="px-2.5 py-2 rounded-xl border border-slate-200 bg-white text-xs font-semibold text-slate-800">
            <option value="earth">Trái Đất (9.81)</option>
            <option value="moon">Mặt Trăng (1.62)</option>
            <option value="mars">Sao Hỏa (3.72)</option>
          </select>

          <label className="flex items-center gap-2 cursor-pointer bg-white border border-slate-200 rounded-xl px-3 py-2">
            <input type="checkbox" checked={airDrag} onChange={(e) => setAirDrag(e.target.checked)} className="accent-orange-500 w-4 h-4" />
            <span className="text-xs font-semibold text-slate-700">Lực cản</span>
          </label>
        </div>
      }
      extra={
        <SimulationLegend
          title="Chú thích đại lượng, vectơ & vai trò (Chuyển động ném xiên)"
          formula="x = (v₀cosα)t · y = h₀ + (v₀sinα)t − ½gt²"
          items={projLegend}
        />
      }
    />
  );
};
