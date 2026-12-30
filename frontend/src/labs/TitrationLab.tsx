import { LabRange } from "./LabRange";
import React, { useEffect, useMemo, useRef, useState } from "react";
import { Droplet, Pause, Play, RotateCcw } from "lucide-react";
import { syncCanvasSize, useContainerSize } from "./canvasUtils";
import { MobileLabShell } from "./MobileLabShell";
import { LegendItem, SimulationLegend } from "./SimulationLegend";

interface TitrationLabProps {
  initialConfig: Record<string, unknown>;
  externalParams: Record<string, unknown> | null;
  syncSeq: number;
  onParamsChange?: (params: Record<string, unknown>) => void;
}

type IndicatorKey = "phenolphthalein" | "litmus" | "methyl_orange";

function computePH(ca: number, va: number, cb: number, vb: number): number {
  const nH = ca * va;
  const nOH = cb * vb;
  const totalV = Math.max(0.1, va + vb);
  const diff = nH - nOH;
  if (Math.abs(diff) < 1e-7) return 7.0;
  if (diff > 0) {
    return Math.max(0, Math.min(14, -Math.log10(diff / totalV)));
  }
  const pOH = -Math.log10(-diff / totalV);
  return Math.max(0, Math.min(14, 14 - pOH));
}

function getIndicatorColor(indicator: IndicatorKey, ph: number): { color: string; label: string } {
  if (indicator === "phenolphthalein") {
    if (ph < 8.2) return { color: "rgba(226, 232, 240, 0.45)", label: "Không màu" };
    if (ph <= 10.0) return { color: "rgba(244, 114, 182, 0.55)", label: "Hồng nhạt" };
    return { color: "rgba(219, 39, 119, 0.72)", label: "Hồng đậm" };
  }
  if (indicator === "litmus") {
    if (ph < 5.0) return { color: "rgba(239, 68, 68, 0.65)", label: "Đỏ (Acid)" };
    if (ph <= 8.0) return { color: "rgba(139, 92, 246, 0.58)", label: "Tím (Trung tính)" };
    return { color: "rgba(37, 99, 235, 0.65)", label: "Xanh (Base)" };
  }
  if (ph < 3.1) return { color: "rgba(239, 68, 68, 0.68)", label: "Đỏ" };
  if (ph <= 4.4) return { color: "rgba(249, 115, 22, 0.65)", label: "Da cam" };
  return { color: "rgba(250, 204, 21, 0.65)", label: "Vàng" };
}

export const TitrationLab: React.FC<TitrationLabProps> = ({
  initialConfig,
  externalParams,
  syncSeq,
  onParamsChange,
}) => {
  const [acidConc, setAcidConc] = useState(Number(initialConfig.acidConc ?? 0.1));
  const [acidVol, setAcidVol] = useState(Number(initialConfig.acidVol ?? 25));
  const [baseConc, setBaseConc] = useState(Number(initialConfig.baseConc ?? 0.1));
  const [indicator, setIndicator] = useState<IndicatorKey>(
    (initialConfig.indicator as IndicatorKey) ?? "phenolphthalein"
  );
  const [vbAdded, setVbAdded] = useState(0);
  const [autoDrip, setAutoDrip] = useState(false);

  const wrapRef = useRef<HTMLDivElement | null>(null);
  const canvasRef = useRef<HTMLCanvasElement | null>(null);
  const size = useContainerSize(wrapRef);
  const stirAngleRef = useRef(0);
  const dropYRef = useRef<number | null>(null);

  const eqVol = useMemo(
    () => (acidConc * acidVol) / Math.max(0.01, baseConc),
    [acidConc, acidVol, baseConc]
  );
  const maxVol = useMemo(() => Math.max(50, Math.ceil((eqVol * 1.4) / 10) * 10), [eqVol]);

  useEffect(() => {
    onParamsChange?.({ acidConc, acidVol, baseConc, indicator });
  }, [acidConc, acidVol, baseConc, indicator, onParamsChange]);

  useEffect(() => {
    if (initialConfig.acidConc !== undefined) setAcidConc(Number(initialConfig.acidConc));
    if (initialConfig.acidVol !== undefined) setAcidVol(Number(initialConfig.acidVol));
    if (initialConfig.baseConc !== undefined) setBaseConc(Number(initialConfig.baseConc));
    if (initialConfig.indicator) setIndicator(initialConfig.indicator as IndicatorKey);
    setVbAdded(0);
    setAutoDrip(false);
  }, [initialConfig]);

  useEffect(() => {
    if (syncSeq > 0 && externalParams) {
      if (externalParams.acidConc !== undefined) setAcidConc(Number(externalParams.acidConc));
      if (externalParams.acidVol !== undefined) setAcidVol(Number(externalParams.acidVol));
      if (externalParams.baseConc !== undefined) setBaseConc(Number(externalParams.baseConc));
      if (externalParams.indicator) setIndicator(externalParams.indicator as IndicatorKey);
      setVbAdded(0);
      setAutoDrip(false);
    }
  }, [syncSeq, externalParams]);

  useEffect(() => {
    if (!autoDrip) return;
    const id = window.setInterval(() => {
      setVbAdded((prev) => {
        if (prev >= maxVol) return maxVol;
        dropYRef.current = 0;
        return Math.min(maxVol, Math.round((prev + 0.25) * 100) / 100);
      });
    }, 100);
    return () => window.clearInterval(id);
  }, [autoDrip, maxVol]);

  useEffect(() => {
    if (autoDrip && vbAdded >= maxVol) {
      setAutoDrip(false);
    }
  }, [autoDrip, vbAdded, maxVol]);

  const currentPH = useMemo(
    () => computePH(acidConc, acidVol, baseConc, vbAdded),
    [acidConc, acidVol, baseConc, vbAdded]
  );
  const indState = useMemo(() => getIndicatorColor(indicator, currentPH), [indicator, currentPH]);
  const stageLabel =
    Math.abs(vbAdded - eqVol) <= 0.15
      ? "Điểm tương đương (Trung hòa)"
      : vbAdded < eqVol
        ? "Dư Acid (H⁺)"
        : "Dư Base (OH⁻)";

  const addDrops = (ml: number) => {
    dropYRef.current = 0;
    setVbAdded((v) => Math.min(maxVol, Math.round((v + ml) * 100) / 100));
  };

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = syncCanvasSize(canvas, size.width, size.height);
    if (!ctx) return;

    let animId = 0;
    let lastTs: number | null = null;
    const render = (now: number) => {
      const dt = lastTs === null ? 0.016 : Math.max(0, Math.min(0.05, (now - lastTs) / 1000));
      lastTs = now;
      stirAngleRef.current += dt * 8.4;
      if (dropYRef.current !== null) {
        dropYRef.current += dt * 330;
        if (dropYRef.current > 70) dropYRef.current = null;
      }

      const stacked = size.width < 570;
      const w = stacked ? size.width * 2 : size.width;
      const h = stacked ? size.height / 2 : size.height;
      syncCanvasSize(canvas, size.width, size.height);

      ctx.clearRect(0, 0, w, h);
      ctx.fillStyle = "#f6f9ff";
      ctx.fillRect(0, 0, size.width, size.height);

      const leftW = w * (stacked ? .5 : .48);
      ctx.strokeStyle = "#E2E8F0";
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.moveTo(leftW, 0);
      ctx.lineTo(leftW, h);
      ctx.stroke();

      const cx = leftW * 0.44;
      ctx.fillStyle = "#536383";
      ctx.fillRect(18, 18, 6, h - 38);
      ctx.fillRect(14, h - 24, leftW - 30, 8);

      const burTop = 20;
      const burH = Math.max(95, h - 205);
      ctx.strokeStyle = "#213158";
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.roundRect(cx - 10, burTop, 20, burH, 5);
      ctx.stroke();
      ctx.fillStyle = "#8996ee";
      ctx.beginPath();
      ctx.roundRect(16, burTop+20, cx-26, 9, 4);
      ctx.fill();
      ctx.stroke();

      const remRatio = Math.max(0, (maxVol - vbAdded) / maxVol);
      const liqH = (burH - 8) * remRatio;
      ctx.fillStyle = "rgba(56, 189, 248, 0.35)";
      ctx.fillRect(cx - 8, burTop + burH - liqH, 16, liqH);

      ctx.strokeStyle = "#475569";
      ctx.lineWidth = 1;
      for (let i = 0; i <= 10; i++) {
        const gy = burTop + 6 + ((burH - 10) * i) / 10;
        ctx.beginPath();
        ctx.moveTo(cx - 10, gy);
        ctx.lineTo(cx - (i % 2 === 0 ? 2 : 5), gy);
        ctx.stroke();
      }
      ctx.fillStyle = "#0F172A";
      ctx.fillRect(cx - 14, burTop + burH + 2, 28, 6);
      ctx.beginPath();
      ctx.moveTo(cx - 3, burTop + burH + 8);
      ctx.lineTo(cx + 3, burTop + burH + 8);
      ctx.lineTo(cx, burTop + burH + 22);
      ctx.closePath();
      ctx.fill();

      if (dropYRef.current !== null) {
        ctx.fillStyle = "#38BDF8";
        ctx.beginPath();
        ctx.arc(cx, burTop + burH + 24 + dropYRef.current, 3.5, 0, Math.PI * 2);
        ctx.fill();
      }

      const stirrerY = h - 52;
      ctx.fillStyle = "#ffcd48";
      ctx.strokeStyle = "#20305a";
      ctx.lineWidth = 2.5;
      ctx.beginPath();
      ctx.roundRect(cx-55, stirrerY, 110, 28, 8);
      ctx.fill();
      ctx.stroke();
      ctx.fillStyle = "#213158";
      ctx.font = "bold 10px 'Be Vietnam Pro', sans-serif";
      ctx.fillText("Máy khuấy từ", cx - 32, stirrerY + 18);

      const flaskBottom = stirrerY;
      const flaskTop = stirrerY - 90;
      ctx.fillStyle = "#e1ebff";
      ctx.beginPath();
      ctx.moveTo(cx-11,flaskTop); ctx.lineTo(cx-11,flaskTop+26);
      ctx.lineTo(cx-42,flaskBottom-2); ctx.lineTo(cx+42,flaskBottom-2);
      ctx.lineTo(cx+11,flaskTop+26); ctx.lineTo(cx+11,flaskTop);
      ctx.fill();
      ctx.fillStyle = indState.color;
      ctx.beginPath();
      ctx.moveTo(cx - 21, flaskTop + 42);
      ctx.lineTo(cx + 21, flaskTop + 42);
      ctx.lineTo(cx + 40, flaskBottom - 2);
      ctx.lineTo(cx - 40, flaskBottom - 2);
      ctx.closePath();
      ctx.fill();

      ctx.strokeStyle = "#213158";
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.moveTo(cx - 11, flaskTop);
      ctx.lineTo(cx - 11, flaskTop + 26);
      ctx.lineTo(cx - 42, flaskBottom - 2);
      ctx.lineTo(cx + 42, flaskBottom - 2);
      ctx.lineTo(cx + 11, flaskTop + 26);
      ctx.lineTo(cx + 11, flaskTop);
      ctx.moveTo(cx - 14, flaskTop);
      ctx.lineTo(cx + 14, flaskTop);
      ctx.stroke();
      ctx.strokeStyle = "#fff";
      ctx.lineWidth = 4;
      ctx.beginPath();
      ctx.moveTo(cx - 13, flaskTop + 44);
      ctx.lineTo(cx - 27, flaskBottom - 15);
      ctx.stroke();

      const barHalf = 10 * Math.abs(Math.cos(stirAngleRef.current)) + 2;
      ctx.fillStyle = "#FFFFFF";
      ctx.strokeStyle = "#475569";
      ctx.lineWidth = 1.5;
      ctx.fillRect(cx - barHalf, flaskBottom - 9, barHalf * 2, 5);
      ctx.strokeRect(cx - barHalf, flaskBottom - 9, barHalf * 2, 5);

      const phBoxX = Math.max(cx + 26, leftW - 92);
      const phBoxY = 110;
      ctx.fillStyle = "#0F172A";
      ctx.beginPath();
      ctx.roundRect(phBoxX, phBoxY, 82, 42, 10);
      ctx.fill();
      ctx.fillStyle = "#68efcf";
      ctx.font = "bold 15px 'JetBrains Mono', monospace";
      ctx.fillText(`pH ${currentPH.toFixed(2)}`, phBoxX + 6, phBoxY + 26);

      ctx.strokeStyle = "#0F172A";
      ctx.lineWidth = 1.5;
      ctx.beginPath();
      ctx.moveTo(phBoxX + 10, phBoxY + 42);
      ctx.quadraticCurveTo(cx + 35, flaskTop - 8, cx + 8, flaskBottom - 16);
      ctx.stroke();

      if (stacked) ctx.translate(-leftW, h);
      const padL = leftW + 40;
      const padR = 18;
      const padT = 32;
      const padB = 34;
      const gw = w - padL - padR;
      const gh = h - padT - padB;

      const toGX = (v: number) => padL + (v / maxVol) * gw;
      const toGY = (ph: number) => padT + gh - (ph / 14) * gh;

      ctx.fillStyle = "#0F172A";
      ctx.font = "bold 12px 'Plus Jakarta Sans', sans-serif";
      ctx.fillText("pH theo V(NaOH)", padL, 18);

      const bandRange =
        indicator === "phenolphthalein" ? [8.2, 10] : indicator === "litmus" ? [5, 8] : [3.1, 4.4];
      ctx.fillStyle = "rgba(16, 185, 129, 0.12)";
      ctx.fillRect(padL, toGY(bandRange[1]), gw, toGY(bandRange[0]) - toGY(bandRange[1]));

      ctx.strokeStyle = "#E2E8F0";
      ctx.lineWidth = 1;
      for (let ph = 0; ph <= 14; ph += 2) {
        ctx.beginPath();
        ctx.moveTo(padL, toGY(ph));
        ctx.lineTo(w - padR, toGY(ph));
        ctx.stroke();
        ctx.fillStyle = "#536383";
        ctx.font = "10px 'JetBrains Mono', monospace";
        ctx.fillText(String(ph), padL - 22, toGY(ph) + 3);
      }
      for (let i = 0; i <= 5; i++) {
        const vTick = Math.round((maxVol * i) / 5);
        ctx.beginPath();
        ctx.moveTo(toGX(vTick), padT);
        ctx.lineTo(toGX(vTick), h - padB);
        ctx.stroke();
        ctx.fillStyle = "#536383";
        ctx.fillText(`${vTick}mL`, toGX(vTick) - 12, h - padB + 15);
      }

      ctx.strokeStyle = "#CBD5E1";
      ctx.lineWidth = 1.5;
      ctx.beginPath();
      const stepV = maxVol / 200;
      let first = true;
      for (let v = 0; v <= maxVol; v += stepV) {
        const phVal = computePH(acidConc, acidVol, baseConc, v);
        if (first) {
          ctx.moveTo(toGX(v), toGY(phVal));
          first = false;
        } else {
          ctx.lineTo(toGX(v), toGY(phVal));
        }
      }
      ctx.stroke();

      ctx.strokeStyle = "#0a937e";
      ctx.lineWidth = 2.8;
      ctx.beginPath();
      first = true;
      for (let v = 0; v <= vbAdded; v += stepV) {
        const phVal = computePH(acidConc, acidVol, baseConc, v);
        if (first) {
          ctx.moveTo(toGX(v), toGY(phVal));
          first = false;
        } else {
          ctx.lineTo(toGX(v), toGY(phVal));
        }
      }
      ctx.lineTo(toGX(vbAdded), toGY(currentPH));
      ctx.stroke();

      ctx.fillStyle = "#0F172A";
      ctx.beginPath();
      ctx.arc(toGX(vbAdded), toGY(currentPH), 5, 0, Math.PI * 2);
      ctx.fill();

      animId = requestAnimationFrame(render);
    };

    animId = requestAnimationFrame(render);
    return () => cancelAnimationFrame(animId);
  }, [acidConc, acidVol, baseConc, vbAdded, currentPH, indicator, indState.color, maxVol, size.width, size.height]);

  const titrLegend: LegendItem[] = [
    { symbol: "C, V (HCl)", name: "Nồng độ & Thể tích dung dịch Acid hứng", role: "Xác định tổng số mol H⁺ ban đầu trong bình tam giác cần trung hòa.", colorClass: "bg-emerald-600 text-white border-emerald-600" },
    { symbol: "V tương đương (mL)", name: "Thể tích điểm tương đương NaOH", role: "Tại V = V tương đương, số mol OH⁻ nhỏ xuống vừa đúng bằng số mol H⁺ (pH = 7 với axit mạnh – bazơ mạnh).", colorClass: "bg-blue-600 text-white border-blue-600" },
    { symbol: "Đường pH(V)", name: "Đường cong chuẩn độ", role: "Gần điểm tương đương, pH nhảy vọt thẳng đứng chỉ sau 1 giọt nhỏ NaOH dư.", colorClass: "bg-slate-800 text-white border-slate-800" },
    { symbol: "Chỉ thị màu", name: "Phenolphthalein / Quỳ / Methyl da cam", role: "Đổi màu tại khoảng pH chuyển màu đặc trưng để nhận biết điểm dừng chuẩn độ bằng mắt thường.", colorClass: "bg-pink-600 text-white border-pink-600" },
  ];

  return (
    <MobileLabShell className="lab-titration"
      toolbar={<h3>Chuẩn độ HCl bằng NaOH</h3>}
      readings={<>
        <span>Đã nhỏ <b>{vbAdded.toFixed(2)} mL</b></span>
        <span>pH <b>{currentPH.toFixed(2)}</b></span>
        <span>Chỉ thị <b>{indState.label}</b></span>
      </>}
      strip={<span>{stageLabel} · Điểm tương đương ở {eqVol.toFixed(1)} mL NaOH</span>}
      actions={<>
            <button type="button" onClick={() => addDrops(0.1)} className="px-2.5 py-1 rounded-lg bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-mono-num font-semibold">+0,1 mL</button>
            <button type="button" onClick={() => addDrops(1)} className="px-2.5 py-1 rounded-lg bg-emerald-50 hover:bg-emerald-100 border border-emerald-200 text-emerald-800 text-xs font-mono-num font-semibold">+1 mL</button>
            <button type="button" onClick={() => addDrops(5)} className="px-2.5 py-1 rounded-lg bg-emerald-50 hover:bg-emerald-100 border border-emerald-200 text-emerald-800 text-xs font-mono-num font-semibold">+5 mL</button>
          <button type="button" className="sp-primary" onClick={() => setAutoDrip(a => !a)}>
              {autoDrip ? <Pause className="w-3 h-3" /> : <Play className="w-3 h-3" />}
              {autoDrip ? "Dừng" : "Nhỏ tự động"}
            </button>
            <button
              type="button"
              onClick={() => {
                setAutoDrip(false);
                setVbAdded(0);
              }}
            aria-label="Đặt lại thể tích"
            >
              <RotateCcw className="w-3.5 h-3.5" />
            </button>
      </>}
      viewport={
        <div ref={wrapRef} className="relative flex-1 w-full h-full overflow-hidden">
          <canvas ref={canvasRef} className="absolute inset-0 w-full h-full block touch-none" />
        </div>
      }
      controls={
        <div className="border-t border-slate-200 p-3.5 bg-slate-50/70 grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 items-center shrink-0 min-w-0">
          <label className="block space-y-1">
            <div className="flex justify-between text-xs font-mono-num">
              <span>C<sub>M</sub>(HCl)</span>
              <span className="font-bold text-emerald-700">{acidConc.toFixed(2)}M</span>
            </div>
            <LabRange min={0.05} max={0.2} step={0.05} value={acidConc} onChange={(e) => { setAcidConc(Number(e.target.value)); setVbAdded(0); }} className="w-full accent-emerald-600" />
          </label>

          <label className="block space-y-1">
            <div className="flex justify-between text-xs font-mono-num">
              <span>V(HCl)</span>
              <span className="font-bold text-emerald-700">{acidVol} mL</span>
            </div>
            <LabRange min={10} max={35} step={5} value={acidVol} onChange={(e) => { setAcidVol(Number(e.target.value)); setVbAdded(0); }} className="w-full accent-emerald-600" />
          </label>

          <label className="block space-y-1">
            <div className="flex justify-between text-xs font-mono-num">
              <span>C<sub>M</sub>(NaOH)</span>
              <span className="font-bold text-emerald-700">{baseConc.toFixed(2)}M</span>
            </div>
            <LabRange min={0.05} max={0.2} step={0.05} value={baseConc} onChange={(e) => { setBaseConc(Number(e.target.value)); setVbAdded(0); }} className="w-full accent-emerald-600" />
          </label>

          <div className="flex items-center gap-1.5">
            <Droplet className="w-4 h-4 text-emerald-600 shrink-0" />
            <select aria-label="Chất chỉ thị" value={indicator} onChange={(e) => setIndicator(e.target.value as IndicatorKey)} className="w-full px-2.5 py-2 rounded-xl border border-slate-200 bg-white text-xs font-semibold text-slate-800">
              <option value="phenolphthalein">Phenolphthalein</option>
              <option value="litmus">Quỳ tím</option>
              <option value="methyl_orange">Methyl da cam</option>
            </select>
          </div>
        </div>
      }
      extra={
        <SimulationLegend
          title="Chú thích đại lượng, màu sắc & vai trò (Chuẩn độ Acid – Base)"
          formula="Tại điểm tương đương: C(HCl) · V(HCl) = C(NaOH) · V(NaOH)"
          items={titrLegend}
        />
      }
    />
  );
};
