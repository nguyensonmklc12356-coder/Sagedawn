import React, { useEffect, useMemo, useRef, useState } from "react";
import { AlertTriangle, Box, Layers, Play } from "lucide-react";
import { syncCanvasSize, useContainerSize } from "./canvasUtils";
import { MobileLabShell } from "./MobileLabShell";
import { Physics3DViewport } from "./Physics3DViewport";
import { LegendItem, SimulationLegend } from "./SimulationLegend";

type ElecMode = "charges" | "uniform" | "capacitor";

interface ElectricFieldLabProps {
  initialConfig: Record<string, unknown>;
  externalParams: Record<string, unknown> | null;
  syncSeq: number;
  onParamsChange?: (params: Record<string, unknown>) => void;
}

const K_COULOMB = 9e9;

export const ElectricFieldLab: React.FC<ElectricFieldLabProps> = ({
  initialConfig,
  externalParams,
  syncSeq,
  onParamsChange,
}) => {
  const [focusTopic, setFocusTopic] = useState<string>(String(initialConfig.focusTopic ?? ""));
  const [moveDistCm, setMoveDistCm] = useState<number>(Number(initialConfig.moveDistCm ?? 4));
  const [mode, setMode] = useState<ElecMode>((initialConfig.mode as ElecMode) ?? "charges");
  // Point charges mode (in μC, cm)
  const [q1, setQ1] = useState(Number(initialConfig.q1 ?? 4));
  const [q2, setQ2] = useState(Number(initialConfig.q2 ?? -4));
  const [distCm, setDistCm] = useState(Number(initialConfig.distanceCm ?? 14));
  const [eps, setEps] = useState(Number(initialConfig.eps ?? 1));
  const [showFieldLines, setShowFieldLines] = useState(initialConfig.focusTopic !== "coulomb");
  const [probeM, setProbeM] = useState<{ xNorm: number; yNorm: number }>({ xNorm: 0.5, yNorm: 0.28 });

  // Uniform field mode
  const [plateU, setPlateU] = useState(Number(initialConfig.plateU ?? initialConfig.U ?? 600));
  const [plateDCm, setPlateDCm] = useState(Number(initialConfig.plateDCm ?? initialConfig.dCm ?? 10));
  const [particleType, setParticleType] = useState<"electron" | "proton">("electron");
  const [v0Factor, setV0Factor] = useState(Number(initialConfig.v0Factor ?? 1.0));
  const [launchCount, setLaunchCount] = useState(0);
  const [viewDim, setViewDim] = useState<"2d" | "3d">("2d");

  // Capacitor mode
  const [capMode, setCapMode] = useState<"single" | "series" | "parallel">("single");
  const [c1Uf, setC1Uf] = useState(Number(initialConfig.c1 ?? 4));
  const [c2Uf, setC2Uf] = useState(Number(initialConfig.c2 ?? 6));
  const [capU, setCapU] = useState(Number(initialConfig.capU ?? 120));
  const capLimit = 250;

  const wrapRef = useRef<HTMLDivElement | null>(null);
  const canvasRef = useRef<HTMLCanvasElement | null>(null);
  const dragProbeRef = useRef(false);
  const size = useContainerSize(wrapRef);

  const applyConfig = (cfg: Record<string, unknown>) => {
    if (cfg.focusTopic !== undefined) {
      const nextFocus = String(cfg.focusTopic);
      setFocusTopic(nextFocus);
      if (nextFocus === "coulomb") setShowFieldLines(false);
      else if (nextFocus === "field") setShowFieldLines(true);
    }
    if (cfg.moveDistCm !== undefined) setMoveDistCm(Number(cfg.moveDistCm));
    if (cfg.mode) setMode(cfg.mode as ElecMode);
    if (cfg.q1 !== undefined) setQ1(Number(cfg.q1));
    if (cfg.q2 !== undefined) setQ2(Number(cfg.q2));
    if (cfg.distanceCm !== undefined) setDistCm(Number(cfg.distanceCm));
    if (cfg.eps !== undefined) setEps(Number(cfg.eps));
    const nextPlateU = cfg.plateU ?? cfg.U;
    if (nextPlateU !== undefined) setPlateU(Number(nextPlateU));
    const nextPlateDCm = cfg.plateDCm ?? cfg.dCm;
    if (nextPlateDCm !== undefined) setPlateDCm(Number(nextPlateDCm));
    if (cfg.c1 !== undefined) setC1Uf(Number(cfg.c1));
    if (cfg.c2 !== undefined) setC2Uf(Number(cfg.c2));
    if (cfg.capU !== undefined) setCapU(Number(cfg.capU));
    setLaunchCount((c) => c + 1);
  };

  useEffect(() => {
    applyConfig(initialConfig);
  }, [initialConfig]);

  useEffect(() => {
    if (syncSeq > 0 && externalParams) {
      applyConfig(externalParams);
    }
  }, [syncSeq, externalParams]);

  useEffect(() => {
    onParamsChange?.({
      mode,
      q1,
      q2,
      distanceCm: distCm,
      eps,
      U: plateU,
      dCm: plateDCm,
      c1: c1Uf,
      c2: c2Uf,
      capU,
    });
  }, [mode, q1, q2, distCm, eps, plateU, plateDCm, c1Uf, c2Uf, capU, onParamsChange]);

  // Derived Coulomb + E at M
  const coulombForce = useMemo(() => {
    const r = distCm / 100;
    return (K_COULOMB * Math.abs(q1 * 1e-6 * q2 * 1e-6)) / (eps * r * r);
  }, [q1, q2, distCm, eps]);

  const probeStats = useMemo(() => {
    // Exact 1:1 isotropic cm-to-px mapping matching 2D charges canvas (centered at (0.5w, 0.54h))
    const spanXCm = 32;
    const safeW = Math.max(120, size.width);
    const safeH = Math.max(100, size.height);
    const pxPerCm = Math.max(4, safeW / spanXCm);
    const x1 = -distCm / 2;
    const x2 = distCm / 2;
    const mxCm = ((probeM.xNorm - 0.5) * safeW) / pxPerCm;
    const myCm = ((probeM.yNorm - 0.54) * safeH) / pxPerCm;

    const calcE = (qx: number, qValMicro: number) => {
      const dx = (mxCm - qx) / 100;
      const dy = myCm / 100;
      const r2 = Math.max(1e-4, dx * dx + dy * dy);
      const r = Math.sqrt(r2);
      const mag = (K_COULOMB * (qValMicro * 1e-6)) / (eps * r2); // signed
      return { ex: (mag * dx) / r, ey: (mag * dy) / r };
    };
    const e1 = calcE(x1, q1);
    const e2 = calcE(x2, q2);
    const ex = e1.ex + e2.ex;
    const ey = e1.ey + e2.ey;
    return {
      e1Mag: Math.hypot(e1.ex, e1.ey),
      e2Mag: Math.hypot(e2.ex, e2.ey),
      eTot: Math.hypot(ex, ey),
      e1,
      e2,
      ex,
      ey,
    };
  }, [probeM, q1, q2, distCm, eps, size.width, size.height]);

  const uniformE = useMemo(() => Math.abs(plateU) / (plateDCm / 100), [plateU, plateDCm]);

  const capStats = useMemo(() => {
    const cEq =
      capMode === "single"
        ? c1Uf
        : capMode === "parallel"
          ? c1Uf + c2Uf
          : (c1Uf * c2Uf) / Math.max(0.1, c1Uf + c2Uf);
    const qMicroC = cEq * capU;
    const energyMj = 0.5 * (cEq * 1e-6) * capU * capU * 1000;
    return { cEq, qMicroC, energyMj, breakdown: capU > capLimit };
  }, [capMode, c1Uf, c2Uf, capU]);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = syncCanvasSize(canvas, size.width, size.height);
    if (!ctx) return;

    let animId = 0;
    const startTs = performance.now();

    const drawArrow = (x1: number, y1: number, dx: number, dy: number, color: string, label: string) => {
      const len = Math.hypot(dx, dy);
      if (len < 4) return;
      const x2 = x1 + dx;
      const y2 = y1 + dy;
      const ang = Math.atan2(dy, dx);
      ctx.strokeStyle = color;
      ctx.fillStyle = color;
      ctx.lineWidth = 2.4;
      ctx.beginPath();
      ctx.moveTo(x1, y1);
      ctx.lineTo(x2, y2);
      ctx.stroke();

      ctx.beginPath();
      ctx.moveTo(x2, y2);
      ctx.lineTo(x2 - 8 * Math.cos(ang - 0.42), y2 - 8 * Math.sin(ang - 0.42));
      ctx.lineTo(x2 - 8 * Math.cos(ang + 0.42), y2 - 8 * Math.sin(ang + 0.42));
      ctx.closePath();
      ctx.fill();

      ctx.font = "bold 11px 'JetBrains Mono', monospace";
      ctx.fillText(label, x2 + 4, y2 - 4);
    };

    const render = (now: number) => {
      const w = size.width;
      const h = size.height;
      syncCanvasSize(canvas, w, h);

      ctx.clearRect(0, 0, w, h);
      ctx.fillStyle = "#FFFFFF";
      ctx.fillRect(0, 0, w, h);

      // Subtle engineering grid
      ctx.strokeStyle = "#F1F5F9";
      ctx.lineWidth = 1;
      for (let gx = 36; gx < w; gx += 36) {
        ctx.beginPath();
        ctx.moveTo(gx, 0);
        ctx.lineTo(gx, h);
        ctx.stroke();
      }
      for (let gy = 36; gy < h; gy += 36) {
        ctx.beginPath();
        ctx.moveTo(0, gy);
        ctx.lineTo(w, gy);
        ctx.stroke();
      }

      if (mode === "charges") {
        const spanXCm = 32;
        const pxPerCm = Math.max(4, w / spanXCm);
        const p1x = w * 0.5 - (distCm / 2) * pxPerCm;
        const p2x = w * 0.5 + (distCm / 2) * pxPerCm;
        const pyC = h * 0.54;

        // Draw electric field lines with directional arrowheads (+ -> -)
        if (showFieldLines) {
          const sources = [
            { x: p1x, y: pyC, q: q1 },
            { x: p2x, y: pyC, q: q2 },
          ];
          const traceLine = (sx: number, sy: number, dirSign: number) => {
            ctx.strokeStyle = "rgba(37, 99, 235, 0.34)";
            ctx.lineWidth = 1.4;
            ctx.beginPath();
            ctx.moveTo(sx, sy);
            let cx = sx;
            let cy = sy;
            const arrows: { x: number; y: number; ang: number }[] = [];
            for (let step = 0; step < 120; step++) {
              let ex = 0;
              let ey = 0;
              let hit = false;
              for (const src of sources) {
                const dx = cx - src.x;
                const dy = cy - src.y;
                const r2 = dx * dx + dy * dy;
                if (r2 < 240 && step > 3) {
                  hit = true;
                  break;
                }
                const inv = src.q / Math.pow(Math.max(40, r2), 1.5);
                ex += inv * dx;
                ey += inv * dy;
              }
              if (hit) break;
              const mag = Math.hypot(ex, ey);
              if (mag < 1e-9) break;
              const ux = (ex / mag) * dirSign;
              const uy = (ey / mag) * dirSign;
              cx += ux * 6;
              cy += uy * 6;
              ctx.lineTo(cx, cy);
              if (step === 18 || step === 48 || step === 82) {
                arrows.push({ x: cx, y: cy, ang: Math.atan2(uy * dirSign, ux * dirSign) });
              }
              if (cx < -10 || cx > w + 10 || cy < -10 || cy > h + 10) break;
            }
            ctx.stroke();

            // Draw direction arrowheads along field lines (+ toward -)
            ctx.fillStyle = "rgba(37, 99, 235, 0.72)";
            arrows.forEach((ar) => {
              ctx.beginPath();
              ctx.moveTo(ar.x + 5 * Math.cos(ar.ang), ar.y + 5 * Math.sin(ar.ang));
              ctx.lineTo(ar.x - 5 * Math.cos(ar.ang - 0.55), ar.y - 5 * Math.sin(ar.ang - 0.55));
              ctx.lineTo(ar.x - 5 * Math.cos(ar.ang + 0.55), ar.y - 5 * Math.sin(ar.ang + 0.55));
              ctx.closePath();
              ctx.fill();
            });
          };

          sources.forEach((src) => {
            if (Math.abs(src.q) < 0.2) return;
            const rays = Math.max(8, Math.round(Math.abs(src.q) * 2));
            const dir = src.q > 0 ? 1 : -1;
            for (let i = 0; i < rays; i++) {
              const ang = (2 * Math.PI * i) / rays;
              traceLine(src.x + Math.cos(ang) * 18, src.y + Math.sin(ang) * 18, dir);
            }
          });
        }

        // Distance caliper below charges
        const calY = pyC + 34;
        ctx.save();
        ctx.strokeStyle = "#64748B";
        ctx.lineWidth = 1.4;
        ctx.beginPath();
        ctx.moveTo(p1x, pyC + 20);
        ctx.lineTo(p1x, calY + 6);
        ctx.moveTo(p2x, pyC + 20);
        ctx.lineTo(p2x, calY + 6);
        ctx.moveTo(p1x, calY);
        ctx.lineTo(p2x, calY);
        ctx.stroke();
        ctx.restore();
        ctx.fillStyle = "#FFFFFF";
        ctx.fillRect((p1x + p2x) / 2 - 36, calY - 9, 72, 18);
        ctx.fillStyle = "#0F172A";
        ctx.font = "bold 11px 'JetBrains Mono', monospace";
        ctx.fillText(`r = ${distCm} cm`, (p1x + p2x) / 2 - 28, calY + 4);

        // Coulomb force arrows on q1 & q2
        if (Math.abs(q1) > 0 && Math.abs(q2) > 0) {
          const sameSign = q1 * q2 > 0;
          const fLen = Math.min(82, Math.max(28, Math.sqrt(coulombForce) * 18));
          drawArrow(p1x, pyC, sameSign ? -fLen : fLen, 0, "#EA580C", `F₂₁=${coulombForce.toFixed(1)}N`);
          drawArrow(p2x, pyC, sameSign ? fLen : -fLen, 0, "#EA580C", `F₁₂=${coulombForce.toFixed(1)}N`);
        }

        // Draw charges q1, q2 with radial aura
        [
          { label: `q₁ = ${q1 > 0 ? "+" : ""}${q1} μC`, x: p1x, y: pyC, val: q1 },
          { label: `q₂ = ${q2 > 0 ? "+" : ""}${q2} μC`, x: p2x, y: pyC, val: q2 },
        ].forEach((c) => {
          const aura = ctx.createRadialGradient(c.x, c.y, 8, c.x, c.y, 34);
          aura.addColorStop(0, c.val > 0 ? "rgba(220,38,38,0.28)" : c.val < 0 ? "rgba(37,99,235,0.28)" : "rgba(148,163,184,0.18)");
          aura.addColorStop(1, "rgba(255,255,255,0)");
          ctx.fillStyle = aura;
          ctx.beginPath();
          ctx.arc(c.x, c.y, 34, 0, Math.PI * 2);
          ctx.fill();

          ctx.fillStyle = c.val > 0 ? "#DC2626" : c.val < 0 ? "#2563EB" : "#94A3B8";
          ctx.beginPath();
          ctx.arc(c.x, c.y, 17, 0, Math.PI * 2);
          ctx.fill();
          ctx.strokeStyle = "#FFFFFF";
          ctx.lineWidth = 2.5;
          ctx.stroke();
          ctx.fillStyle = "#FFFFFF";
          ctx.font = "bold 15px 'JetBrains Mono', monospace";
          ctx.fillText(c.val > 0 ? "+" : c.val < 0 ? "−" : "0", c.x - 4.5, c.y + 5);

          // Crisp pill label above charge
          const lblW = ctx.measureText(c.label).width + 12;
          ctx.fillStyle = "rgba(255,255,255,0.92)";
          ctx.strokeStyle = "#CBD5E1";
          ctx.lineWidth = 1;
          ctx.fillRect(c.x - lblW / 2, c.y - 42, lblW, 18);
          ctx.strokeRect(c.x - lblW / 2, c.y - 42, lblW, 18);
          ctx.fillStyle = "#0F172A";
          ctx.font = "bold 11px 'JetBrains Mono', monospace";
          ctx.fillText(c.label, c.x - lblW / 2 + 6, c.y - 29);
        });

        // Probe Point M & Vector addition E = E1 + E2 (magnitude clamping preserves true collinear angle!)
        const mx = probeM.xNorm * w;
        const my = probeM.yNorm * h;
        const scaleE = 68 / Math.max(5e5, probeStats.eTot, probeStats.e1Mag, probeStats.e2Mag);
        const clampVec = (vx: number, vy: number, maxLen: number): [number, number] => {
          const len = Math.hypot(vx, vy);
          if (len <= maxLen || len < 1e-6) return [vx, vy];
          const k = maxLen / len;
          return [vx * k, vy * k];
        };

        const [e1dx, e1dy] = clampVec(probeStats.e1.ex * scaleE, probeStats.e1.ey * scaleE, 88);
        const [e2dx, e2dy] = clampVec(probeStats.e2.ex * scaleE, probeStats.e2.ey * scaleE, 88);
        const etdx = e1dx + e2dx;
        const etdy = e1dy + e2dy;

        drawArrow(mx, my, e1dx, e1dy, "#64748B", "E₁");
        drawArrow(mx, my, e2dx, e2dy, "#64748B", "E₂");
        drawArrow(mx, my, etdx, etdy, "#059669", "E⃗");

        ctx.save();
        ctx.strokeStyle = "#059669";
        ctx.setLineDash([3, 3]);
        ctx.lineWidth = 1.4;
        ctx.beginPath();
        ctx.moveTo(mx + e1dx, my + e1dy);
        ctx.lineTo(mx + etdx, my + etdy);
        ctx.moveTo(mx + e2dx, my + e2dy);
        ctx.lineTo(mx + etdx, my + etdy);
        ctx.stroke();
        ctx.restore();

        ctx.fillStyle = "#059669";
        ctx.beginPath();
        ctx.arc(mx, my, 6.5, 0, Math.PI * 2);
        ctx.fill();
        ctx.strokeStyle = "#FFFFFF";
        ctx.lineWidth = 2;
        ctx.stroke();

        // Non-overlapping badge above/below M away from E arrow
        const tagY = etdy >= 0 ? my - 26 : my + 14;
        ctx.fillStyle = "rgba(255,255,255,0.94)";
        ctx.strokeStyle = "#A7F3D0";
        ctx.fillRect(mx - 42, tagY, 84, 18);
        ctx.strokeRect(mx - 42, tagY, 84, 18);
        ctx.fillStyle = "#065F46";
        ctx.font = "bold 10.5px 'JetBrains Mono', monospace";
        ctx.fillText("Điểm M (click)", mx - 38, tagY + 12.5);

        // Top-left Readout Card (adapts cleanly between Bài 16 Coulomb vs Bài 17 Field)
        ctx.fillStyle = "rgba(255,255,255,0.95)";
        ctx.strokeStyle = focusTopic === "coulomb" ? "#FB923C" : "#CBD5E1";
        ctx.lineWidth = 1.4;
        ctx.fillRect(14, 14, 240, 66);
        ctx.strokeRect(14, 14, 240, 66);
        if (focusTopic === "coulomb") {
          ctx.fillStyle = "#C2410C";
          ctx.font = "bold 11px 'Be Vietnam Pro', sans-serif";
          ctx.fillText("Định luật Coulomb (Tĩnh điện):", 22, 31);
          ctx.font = "bold 11px 'JetBrains Mono', monospace";
          ctx.fillStyle = "#0F172A";
          ctx.fillText(`F₁₂ = F₂₁ = ${coulombForce.toFixed(2)} N`, 22, 49);
          ctx.fillStyle = q1 * q2 > 0 ? "#DC2626" : "#2563EB";
          ctx.fillText(q1 * q2 > 0 ? "Cùng dấu → ĐẨY NHAU" : q1 * q2 < 0 ? "Trái dấu → HÚT NHAU" : "F = 0 N", 22, 67);
        } else {
          ctx.fillStyle = "#0F172A";
          ctx.font = "bold 11px 'Be Vietnam Pro', sans-serif";
          ctx.fillText("Cường độ điện trường tại M:", 22, 31);
          ctx.font = "bold 11px 'JetBrains Mono', monospace";
          ctx.fillStyle = "#475569";
          ctx.fillText(`E₁=${(probeStats.e1Mag / 1e5).toFixed(1)}·10⁵ | E₂=${(probeStats.e2Mag / 1e5).toFixed(1)}·10⁵`, 22, 48);
          ctx.fillStyle = "#059669";
          ctx.fillText(`|E(M)| = ${(probeStats.eTot / 1e6).toFixed(2)}·10⁶ V/m`, 22, 66);
        }
      } else if (mode === "uniform") {
        // ĐIỆN TRƯỜNG ĐỀU & CHUYỂN ĐỘNG PARABOL HẠT ĐIỆN TÍCH
        const topPlateY = 48;
        const botPlateY = h - 48;
        const gapPx = botPlateY - topPlateY;
        const plateLeft = 96;
        const plateRight = w - 42;
        const topIsPos = plateU >= 0;

        // Visible DC Source box on left connected to plates
        const srcX = 28;
        const srcMidY = (topPlateY + botPlateY) / 2;
        ctx.strokeStyle = "#475569";
        ctx.lineWidth = 2;
        ctx.beginPath();
        ctx.moveTo(plateLeft, topPlateY - 6);
        ctx.lineTo(srcX, topPlateY - 6);
        ctx.lineTo(srcX, srcMidY - 22);
        ctx.moveTo(plateLeft, botPlateY + 6);
        ctx.lineTo(srcX, botPlateY + 6);
        ctx.lineTo(srcX, srcMidY + 22);
        ctx.stroke();

        ctx.fillStyle = "#FFF7ED";
        ctx.strokeStyle = "#EA580C";
        ctx.fillRect(srcX - 20, srcMidY - 22, 40, 44);
        ctx.strokeRect(srcX - 20, srcMidY - 22, 40, 44);
        ctx.fillStyle = "#C2410C";
        ctx.font = "bold 10px 'JetBrains Mono', monospace";
        ctx.fillText("Nguồn", srcX - 15, srcMidY - 5);
        ctx.fillText(`${Math.abs(plateU)}V`, srcX - 14, srcMidY + 11);

        // Top & Bottom Plates
        ctx.fillStyle = topIsPos ? "#DC2626" : "#2563EB";
        ctx.fillRect(plateLeft, topPlateY - 12, plateRight - plateLeft, 12);
        ctx.fillStyle = topIsPos ? "#2563EB" : "#DC2626";
        ctx.fillRect(plateLeft, botPlateY, plateRight - plateLeft, 12);

        ctx.fillStyle = "#FFFFFF";
        ctx.font = "bold 11px 'JetBrains Mono', monospace";
        for (let x = plateLeft + 24; x < plateRight - 20; x += 48) {
          ctx.fillText(topIsPos ? "+" : "−", x, topPlateY - 2);
          ctx.fillText(topIsPos ? "−" : "+", x, botPlateY + 10);
        }

        // Parallel uniform field lines
        const dirDown = topIsPos ? 1 : -1;
        for (let x = plateLeft + 36; x < plateRight - 24; x += 56) {
          ctx.strokeStyle = "rgba(249, 115, 22, 0.45)";
          ctx.lineWidth = 1.6;
          ctx.beginPath();
          ctx.moveTo(x, topPlateY + 4);
          ctx.lineTo(x, botPlateY - 4);
          ctx.stroke();

          const midY = (topPlateY + botPlateY) / 2;
          ctx.fillStyle = "rgba(234, 88, 12, 0.85)";
          ctx.beginPath();
          ctx.moveTo(x, midY + dirDown * 7);
          ctx.lineTo(x - 4.5, midY - dirDown * 4);
          ctx.lineTo(x + 4.5, midY - dirDown * 4);
          ctx.closePath();
          ctx.fill();
        }
        ctx.fillStyle = "#EA580C";
        ctx.font = "bold 11px 'JetBrains Mono', monospace";
        ctx.fillText(`E đều = ${Math.round(uniformE)} V/m`, plateRight - 145, topPlateY + 20);

        // Bài 19 (Thế năng điện & Công A = qEd) & Bài 20 (Đường đẳng thế & Điện thế V_M, U_MN) overlays
        if (focusTopic === "voltage" || focusTopic === "potential_energy") {
          const effD = Math.min(plateDCm, moveDistCm);
          const spanRatio = effD / Math.max(1, plateDCm);
          const absU = Math.abs(plateU);
          const workMj = 1e-6 * uniformE * (effD / 100) * 1e3; // q0 = 1 uC in mJ
          const uMN = uniformE * (effD / 100);

          if (focusTopic === "voltage") {
            ctx.save();
            ctx.setLineDash([5, 4]);
            ctx.strokeStyle = "#7C3AED";
            ctx.lineWidth = 1.4;
            for (const frac of [0.25, 0.5, 0.75]) {
              const ey = topPlateY + frac * gapPx;
              ctx.beginPath();
              ctx.moveTo(plateLeft + 10, ey);
              ctx.lineTo(plateRight - 10, ey);
              ctx.stroke();
              const vVal = topIsPos ? absU * (1 - frac) : absU * frac;
              ctx.fillStyle = "#6D28D9";
              ctx.font = "bold 10px 'JetBrains Mono', monospace";
              ctx.fillText(`V = ${vVal.toFixed(0)}V`, plateRight - 64, ey - 4);
            }
            ctx.restore();
          }

          // Points M and N spaced by d_MN along field direction
          const ptX = (plateLeft + plateRight) * 0.62;
          const mY = topPlateY + gapPx * 0.25;
          const nY = Math.min(botPlateY - 18, mY + gapPx * 0.62 * spanRatio);
          ctx.save();
          ctx.strokeStyle = "#0F766E";
          ctx.lineWidth = 2.2;
          ctx.beginPath();
          ctx.moveTo(ptX, mY);
          ctx.lineTo(ptX, nY);
          ctx.stroke();
          ctx.fillStyle = "#0F766E";
          ctx.beginPath();
          ctx.arc(ptX, mY, 5, 0, Math.PI * 2);
          ctx.arc(ptX, nY, 5, 0, Math.PI * 2);
          ctx.fill();
          ctx.font = "bold 11px 'JetBrains Mono', monospace";
          ctx.fillText("M", ptX + 8, mY + 4);
          ctx.fillText("N", ptX + 8, nY + 4);
          ctx.fillText(`d_MN = ${effD.toFixed(1)} cm`, ptX + 10, (mY + nY) / 2 + 4);
          ctx.restore();

          // Info panel at bottom-left between plates
          ctx.fillStyle = "rgba(255,255,255,0.94)";
          ctx.strokeStyle = focusTopic === "voltage" ? "#8B5CF6" : "#0D9488";
          ctx.lineWidth = 1.4;
          ctx.fillRect(plateLeft + 12, botPlateY - 58, 250, 48);
          ctx.strokeRect(plateLeft + 12, botPlateY - 58, 250, 48);
          ctx.fillStyle = focusTopic === "voltage" ? "#5B21B6" : "#0F766E";
          ctx.font = "bold 11px 'Be Vietnam Pro', sans-serif";
          if (focusTopic === "voltage") {
            ctx.fillText("Điện thế & Đường đẳng thế (Bài 20):", plateLeft + 20, botPlateY - 40);
            ctx.font = "bold 11px 'JetBrains Mono', monospace";
            ctx.fillText(`U_MN = V_M − V_N = E·d = ${uMN.toFixed(1)} V`, plateLeft + 20, botPlateY - 21);
          } else {
            ctx.fillText("Công lực điện & Thế năng (Bài 19, q₀=1μC):", plateLeft + 20, botPlateY - 40);
            ctx.font = "bold 11px 'JetBrains Mono', monospace";
            ctx.fillText(`A_MN = q₀·E·d = ${workMj.toFixed(3)} mJ`, plateLeft + 20, botPlateY - 21);
          }
        }

        // Parabolic particle trajectory
        const elapsed = (now - startTs) / 1000;
        const startX = plateLeft - 14;
        const startY = (topPlateY + botPlateY) / 2;
        const qSign = particleType === "electron" ? -1 : 1;
        const accelScreen = qSign * dirDown * (uniformE / 5000) * 140;
        const vxPx = 150 * v0Factor;

        const pts: { x: number; y: number; t: number }[] = [];
        let hitPlate = false;
        for (let t = 0; t <= 4.0; t += 0.02) {
          const px = startX + vxPx * t;
          const isInside = px >= plateLeft && px <= plateRight;
          const tIn = Math.max(0, (px - plateLeft) / vxPx);
          const py =
            startY +
            (isInside
              ? 0.5 * accelScreen * tIn * tIn
              : px > plateRight
                ? 0.5 * accelScreen * Math.pow((plateRight - plateLeft) / vxPx, 2) +
                  accelScreen * ((plateRight - plateLeft) / vxPx) * ((px - plateRight) / vxPx)
                : 0);
          pts.push({ x: px, y: py, t });
          if (py <= topPlateY + 3 || py >= botPlateY - 3) {
            hitPlate = true;
            break;
          }
          if (px > w - 12) break;
        }

        ctx.strokeStyle = particleType === "electron" ? "#2563EB" : "#DC2626";
        ctx.lineWidth = 2.8;
        ctx.beginPath();
        pts.forEach((p, i) => {
          if (i === 0) ctx.moveTo(p.x, p.y);
          else ctx.lineTo(p.x, p.y);
        });
        ctx.stroke();

        const maxT = pts[pts.length - 1]?.t || 1;
        const curT = Math.min(maxT, elapsed * 1.4);
        const curPt = pts.find((p) => p.t >= curT) || pts[pts.length - 1];
        if (curPt) {
          ctx.fillStyle = particleType === "electron" ? "#2563EB" : "#DC2626";
          ctx.beginPath();
          ctx.arc(curPt.x, curPt.y, 7.5, 0, Math.PI * 2);
          ctx.fill();
          ctx.strokeStyle = "#FFFFFF";
          ctx.lineWidth = 2;
          ctx.stroke();
          ctx.fillStyle = "#0F172A";
          ctx.font = "bold 11px 'JetBrains Mono', monospace";
          ctx.fillText(particleType === "electron" ? "e⁻" : "p⁺", curPt.x - 6, curPt.y - 12);

          const drawPVec = (dx: number, dy: number, col: string, lbl: string) => {
            if (Math.hypot(dx, dy) < 6) return;
            const x2 = curPt.x + dx;
            const y2 = curPt.y + dy;
            const ang = Math.atan2(dy, dx);
            ctx.save();
            ctx.strokeStyle = col;
            ctx.fillStyle = col;
            ctx.lineWidth = 2.5;
            ctx.beginPath();
            ctx.moveTo(curPt.x, curPt.y);
            ctx.lineTo(x2, y2);
            ctx.stroke();
            ctx.beginPath();
            ctx.moveTo(x2, y2);
            ctx.lineTo(x2 - 8 * Math.cos(ang - 0.45), y2 - 8 * Math.sin(ang - 0.45));
            ctx.lineTo(x2 - 8 * Math.cos(ang + 0.45), y2 - 8 * Math.sin(ang + 0.45));
            ctx.closePath();
            ctx.fill();
            ctx.font = "bold 11px 'JetBrains Mono', monospace";
            ctx.fillText(lbl, x2 + 5, y2 + (dy >= 0 ? 12 : -5));
            ctx.restore();
          };
          const insidePlates = curPt.x >= plateLeft && curPt.x <= plateRight;
          const tIn = Math.max(0, (curPt.x - plateLeft) / vxPx);
          const vyNow = insidePlates ? accelScreen * tIn : 0;
          drawPVec(36, (vyNow / Math.max(40, vxPx)) * 36, "#059669", "v");
          if (insidePlates) {
            drawPVec(0, qSign * dirDown * 44, "#DC2626", "a, F");
          }
        }

        if (hitPlate && gapPx > 0) {
          ctx.fillStyle = "#DC2626";
          ctx.font = "bold 11px 'Be Vietnam Pro', sans-serif";
          ctx.fillText("Hạt chạm bản tụ!", plateLeft + 12, topPlateY + 22);
        }

        if (curT < maxT) {
          animId = requestAnimationFrame(render);
          return;
        }
      } else {
        // TỤ ĐIỆN PHẲNG & ĐỒNG HỒ NĂNG LƯỢNG TRỰC QUAN
        const splitX = w * 0.58;
        ctx.strokeStyle = "#E2E8F0";
        ctx.beginPath();
        ctx.moveTo(splitX, 0);
        ctx.lineTo(splitX, h);
        ctx.stroke();

        const cy = h * 0.52;
        const drawCap = (cx: number, capY: number, cVal: number, lbl: string) => {
          const plateW = 9;
          const plateH = 76;
          const gap = 30;
          ctx.fillStyle = capStats.breakdown ? "#DC2626" : "#334155";
          ctx.fillRect(cx - gap / 2 - plateW, capY - plateH / 2, plateW, plateH);
          ctx.fillRect(cx + gap / 2, capY - plateH / 2, plateW, plateH);

          // Dielectric shading + internal electric field arrows
          ctx.fillStyle = capStats.breakdown ? "rgba(239, 68, 68, 0.25)" : "rgba(37, 99, 235, 0.12)";
          ctx.fillRect(cx - gap / 2, capY - plateH / 2 + 4, gap, plateH - 8);
          for (let fy = capY - 22; fy <= capY + 22; fy += 22) {
            ctx.strokeStyle = capStats.breakdown ? "#DC2626" : "#EA580C";
            ctx.lineWidth = 1.4;
            ctx.beginPath();
            ctx.moveTo(cx - gap / 2 + 4, fy);
            ctx.lineTo(cx + gap / 2 - 4, fy);
            ctx.stroke();
          }

          // Charge indicator (+ / - proportional to U)
          const numSigns = Math.min(5, Math.max(1, Math.round((capU / capLimit) * 5)));
          ctx.font = "bold 11px 'JetBrains Mono', monospace";
          for (let i = 0; i < numSigns; i++) {
            const sy = capY - plateH / 2 + 14 + i * ((plateH - 22) / Math.max(1, numSigns - 1));
            ctx.fillStyle = "#DC2626";
            ctx.fillText("+", cx - gap / 2 - 19, sy);
            ctx.fillStyle = "#2563EB";
            ctx.fillText("−", cx + gap / 2 + 12, sy);
          }

          ctx.fillStyle = "#0F172A";
          ctx.font = "bold 11px 'JetBrains Mono', monospace";
          ctx.fillText(`${lbl}=${cVal}μF`, cx - 26, capY + plateH / 2 + 18);
        };

        const cL = 44;
        const cR = splitX - 36;
        const midX = (cL + cR) / 2;
        ctx.strokeStyle = "#475569";
        ctx.lineWidth = 2.2;
        if (capMode === "single") {
          ctx.strokeRect(cL, cy - 62, cR - cL, 124);
          ctx.clearRect(midX - 18, cy - 68, 36, 16);
          drawCap(midX, cy - 62, c1Uf, "C₁");
        } else if (capMode === "series") {
          ctx.strokeRect(cL, cy - 62, cR - cL, 124);
          const x1 = cL + (cR - cL) * 0.33;
          const x2 = cL + (cR - cL) * 0.67;
          ctx.clearRect(x1 - 18, cy - 68, 36, 16);
          ctx.clearRect(x2 - 18, cy - 68, 36, 16);
          drawCap(x1, cy - 62, c1Uf, "C₁");
          drawCap(x2, cy - 62, c2Uf, "C₂");
        } else {
          ctx.strokeRect(cL, cy - 72, cR - cL, 144);
          ctx.beginPath();
          ctx.moveTo(cL + 34, cy - 72);
          ctx.lineTo(cL + 34, cy + 10);
          ctx.lineTo(cR - 34, cy + 10);
          ctx.lineTo(cR - 34, cy - 72);
          ctx.stroke();
          ctx.clearRect(midX - 18, cy - 78, 36, 16);
          ctx.clearRect(midX - 18, cy + 2, 36, 16);
          drawCap(midX, cy - 72, c1Uf, "C₁");
          drawCap(midX, cy + 10, c2Uf, "C₂");
        }

        // Source DC Battery box at bottom wire
        const batY = capMode === "parallel" ? cy + 72 : cy + 62;
        ctx.fillStyle = "#FFF7ED";
        ctx.strokeStyle = "#EA580C";
        ctx.fillRect(midX - 46, batY - 13, 92, 26);
        ctx.strokeRect(midX - 46, batY - 13, 92, 26);
        ctx.fillStyle = "#C2410C";
        ctx.font = "bold 11px 'JetBrains Mono', monospace";
        ctx.fillText(`Nguồn U=${capU}V`, midX - 38, batY + 4);

        // Right 42%: Visual Energy & Charge Gauges
        const rx = splitX + 20;
        const rw = Math.max(120, w - rx - 20);
        ctx.fillStyle = "#0F172A";
        ctx.font = "bold 12px 'Be Vietnam Pro', sans-serif";
        ctx.fillText("Tích trữ Điện tích & Năng lượng", rx, 34);

        const qMax = 12 * 300; // max possible microC for gauge scale
        const wMax = 0.5 * 12e-6 * 300 * 300 * 1000; // mJ
        const drawMeter = (lbl: string, valText: string, ratio: number, col: string, my: number) => {
          ctx.fillStyle = "#475569";
          ctx.font = "bold 11px 'Be Vietnam Pro', sans-serif";
          ctx.fillText(lbl, rx, my);
          ctx.fillStyle = "#0F172A";
          ctx.font = "bold 11.5px 'JetBrains Mono', monospace";
          ctx.fillText(valText, rx + rw - ctx.measureText(valText).width, my);
          ctx.fillStyle = "#E2E8F0";
          ctx.fillRect(rx, my + 8, rw, 14);
          ctx.fillStyle = col;
          ctx.fillRect(rx, my + 8, Math.max(4, Math.min(rw, ratio * rw)), 14);
        };

        drawMeter("Điện dung C_bộ", `${capStats.cEq.toFixed(2)} μF`, capStats.cEq / 24, "#2563EB", 72);
        drawMeter("Điện tích Q = C·U", `${capStats.qMicroC.toFixed(0)} μC`, capStats.qMicroC / qMax, "#EA580C", 122);
        drawMeter(
          "Năng lượng W = ½CU²",
          `${capStats.energyMj.toFixed(1)} mJ`,
          capStats.energyMj / wMax,
          capStats.breakdown ? "#DC2626" : "#059669",
          172
        );

        ctx.fillStyle = "#F8FAFC";
        ctx.strokeStyle = "#CBD5E1";
        ctx.fillRect(rx, 214, rw, 54);
        ctx.strokeRect(rx, 214, rw, 54);
        ctx.fillStyle = "#334155";
        ctx.font = "11px 'Be Vietnam Pro', sans-serif";
        const modeTxt =
          capMode === "single"
            ? "Tụ đơn: U tăng → Q tăng bậc 1, W tăng bậc 2"
            : capMode === "series"
              ? "Ghép nối tiếp: Q₁ = Q₂, C_bộ giảm (< C₁, C₂)"
              : "Ghép song song: U₁ = U₂, C_bộ = C₁ + C₂";
        ctx.fillText(modeTxt, rx + 8, 236);
        ctx.fillText(`Giới hạn đánh thủng: U_gh = ${capLimit} V`, rx + 8, 255);

        if (capStats.breakdown) {
          ctx.fillStyle = "#FEF2F2";
          ctx.strokeStyle = "#EF4444";
          ctx.fillRect(14, 12, w - 28, 28);
          ctx.strokeRect(14, 12, w - 28, 28);
          ctx.fillStyle = "#B91C1C";
          ctx.font = "bold 11px 'Be Vietnam Pro', sans-serif";
          ctx.fillText(
            `⚠ CẢNH BÁO ĐÁNH THỦNG: U = ${capU}V > U_gh = ${capLimit}V → Điện môi mất cách điện!`,
            24,
            30
          );
        }
      }
    };

    animId = requestAnimationFrame(render);
    return () => cancelAnimationFrame(animId);
  }, [
    mode,
    q1,
    q2,
    distCm,
    eps,
    showFieldLines,
    probeM,
    coulombForce,
    probeStats,
    plateU,
    plateDCm,
    particleType,
    v0Factor,
    launchCount,
    uniformE,
    focusTopic,
    moveDistCm,
    capMode,
    c1Uf,
    c2Uf,
    capU,
    capStats,
    viewDim,
    size.width,
    size.height,
  ]);

  const legendMeta = useMemo<{ formula: string; items: LegendItem[] }>(() => {
    if (mode === "charges") {
      return {
        formula: "F = k|q₁q₂|/(εr²) · E = E₁ + E₂",
        items: [
          { symbol: "q₁, q₂ (μC)", name: "Hai điện tích điểm nguồn", role: "Đỏ (+): phát ra đường sức điện; Xanh dương (−): thu đường sức điện. Độ lớn |q| càng lớn, mật độ đường sức và lực F càng mạnh.", colorClass: "bg-red-600 text-white border-red-600" },
          { symbol: "M (+q₀)", name: "Điểm thử & Điện trường tổng hợp E", role: "Chấm xanh lá (3D hoặc click đặt trên 2D) dùng để đo cường độ điện trường tổng hợp vectơ E = E₁ + E₂ tại vị trí bất kỳ.", colorClass: "bg-emerald-600 text-white border-emerald-600" },
          { symbol: "F₂₁, F₁₂ (N)", name: "Lực tương tác tĩnh điện Coulomb", role: "Mũi tên vàng/cam biểu diễn lực hút (trái dấu) hoặc đẩy (cùng dấu) dọc theo đường nối hai điện tích.", colorClass: "bg-amber-500 text-white border-amber-500" },
          { symbol: "Đường sức", name: "Đường sức & Hạt dẫn hướng", role: "Đường xanh lam và các hạt vàng chuyển động liên tục chỉ rõ chiều vectơ E đi từ điện tích (+) sang điện tích (−).", colorClass: "bg-sky-600 text-white border-sky-600" },
          { symbol: "r (cm), ε", name: "Khoảng cách & Hằng số điện môi", role: "Tăng r làm lực giảm theo r²; tăng ε (dầu, thủy tinh) làm điện trường và lực tương tác giảm đi ε lần.", colorClass: "bg-slate-800 text-white border-slate-800" },
        ],
      };
    }
    if (mode === "uniform") {
      return {
        formula: "E = U/d · F = qE · y = ½(qE/m)(x/v₀)²",
        items: [
          { symbol: "Bản (+)/(−)", name: "Hai bản kim loại phẳng song song", role: "Bản Đỏ tích điện dương, bản Xanh tích điện âm tạo hiệu điện thế U và điện trường đều ở khoảng giữa.", colorClass: "bg-red-600 text-white border-red-600" },
          { symbol: "E = U/d", name: "Vectơ cường độ điện trường đều (V/m)", role: "Các mũi tên xanh lam song song, cách đều hướng từ bản (+) sang bản (−). Tăng U hoặc giảm d làm E mạnh lên.", colorClass: "bg-sky-600 text-white border-sky-600" },
          { symbol: "e⁻ / p⁺", name: "Hạt mang điện bay vào trường", role: "Electron (vàng, q < 0) bị hút lệch về bản (+); Proton (đỏ, q > 0) bị đẩy lệch về bản (−) theo quỹ đạo parabol.", colorClass: "bg-amber-500 text-white border-amber-500" },
          { symbol: "v⃗, a⃗ (F⃗)", name: "Vectơ vận tốc & Gia tốc lực điện", role: "v⃗ (xanh lá) tiếp tuyến quỹ đạo; a⃗ = qE/m (đỏ) luôn hướng vuông góc bản tụ, làm cong quỹ đạo.", colorClass: "bg-emerald-600 text-white border-emerald-600" },
          { symbol: "v₀", name: "Tốc độ ban đầu theo phương ngang", role: "Tăng v₀ giúp hạt đi xuyên nhanh qua khe tụ nên độ lệch y giảm tỉ lệ nghịch với v₀².", colorClass: "bg-slate-800 text-white border-slate-800" },
        ],
      };
    }
    return {
      formula: "Q = C·U · W = ½CU² = ½QU",
      items: [
        { symbol: "C_bộ (μF)", name: "Điện dung tương đương của tụ", role: "Đặc trưng khả năng tích điện: ghép song song C = C₁ + C₂ (tăng điện dung); ghép nối tiếp 1/C = 1/C₁ + 1/C₂ (tăng chịu áp).", colorClass: "bg-blue-600 text-white border-blue-600" },
        { symbol: "U (V)", name: "Hiệu điện thế hai bản tụ", role: "Nguồn DC nạp điện tích lên hai bản; nếu vượt quá ngưỡng điện môi U_gh sẽ gây tia lửa đánh thủng tụ.", colorClass: "bg-orange-500 text-white border-orange-500" },
        { symbol: "Q (μC)", name: "Điện tích tích trữ trên mỗi bản", role: "Tỉ lệ thuận với U và C_bộ, hiển thị bằng mật độ dấu (+)/(−) trên hai bản cực kim loại.", colorClass: "bg-red-600 text-white border-red-600" },
        { symbol: "Lưỡng cực ε", name: "Sự phân cực lớp điện môi ở giữa", role: "Các phân tử điện môi xoay thẳng hàng theo vectơ E (đầu âm hướng bản dương, đầu dương hướng bản âm).", colorClass: "bg-sky-600 text-white border-sky-600" },
        { symbol: "W (mJ)", name: "Năng lượng điện trường trong tụ", role: "Tăng theo bình phương hiệu điện thế (W = ½CU²), thể hiện qua thanh đo năng lượng và cường độ điện trường.", colorClass: "bg-emerald-600 text-white border-emerald-600" },
      ],
    };
  }, [mode]);

  return (
    <MobileLabShell
      desktopViewportHeightClass="lg:h-[420px]"
      toolbar={
        <div className="p-3 border-b border-slate-200 bg-slate-50/70 space-y-2 shrink-0">
          <div className="flex items-center justify-between gap-2 flex-wrap">
            <div className="flex items-center gap-1 flex-wrap">
              {[
                { id: "charges" as ElecMode, label: "Lực Coulomb & Điện phổ" },
                { id: "uniform" as ElecMode, label: "Điện trường đều (E=U/d)" },
                { id: "capacitor" as ElecMode, label: "Tụ điện & Năng lượng" },
              ].map((tb) => (
                <button
                  key={tb.id}
                  type="button"
                  onClick={() => setMode(tb.id)}
                  className={`px-2.5 py-1 rounded-lg text-[11px] font-semibold border transition-colors ${
                    mode === tb.id
                      ? "bg-orange-500 text-white border-orange-500 shadow-xs"
                      : "bg-white text-slate-700 border-slate-200 hover:bg-orange-50"
                  }`}
                >
                  {tb.label}
                </button>
              ))}
            </div>

            <div className="flex items-center gap-1.5 flex-wrap">
              <div className="inline-flex rounded-lg border border-slate-200 bg-white p-0.5">
                <button
                  type="button"
                  onClick={() => setViewDim("2d")}
                  className={`inline-flex items-center gap-1 px-2 py-0.5 rounded-md text-[11px] font-bold transition-colors ${
                    viewDim === "2d" ? "bg-slate-900 text-white" : "text-slate-600 hover:bg-slate-100"
                  }`}
                >
                  <Layers className="w-3 h-3" />
                  2D Phân tích
                </button>
                <button
                  type="button"
                  onClick={() => setViewDim("3d")}
                  className={`inline-flex items-center gap-1 px-2 py-0.5 rounded-md text-[11px] font-bold transition-colors ${
                    viewDim === "3d" ? "bg-blue-600 text-white" : "text-slate-600 hover:bg-slate-100"
                  }`}
                >
                  <Box className="w-3 h-3" />
                  3D Trực quan
                </button>
              </div>
              {mode === "uniform" && (
                <button
                  type="button"
                  onClick={() => setLaunchCount((c) => c + 1)}
                  className="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg bg-orange-500 hover:bg-orange-600 text-white text-xs font-semibold"
                >
                  <Play className="w-3 h-3" />
                  Bắn hạt lại
                </button>
              )}
              {mode === "charges" && viewDim === "2d" && (
                <button
                  type="button"
                  onClick={() => setShowFieldLines((v) => !v)}
                  className={`px-2.5 py-1 rounded-lg text-[11px] font-semibold border ${
                    showFieldLines ? "bg-slate-900 text-white border-slate-900" : "bg-white text-slate-600 border-slate-200"
                  }`}
                >
                  {showFieldLines ? "Ẩn điện phổ" : "Hiện điện phổ"}
                </button>
              )}
              {mode === "capacitor" && (
                <button
                  type="button"
                  onClick={() => setCapU(280)}
                  className="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg bg-red-50 border border-red-200 text-red-700 text-[11px] font-semibold"
                >
                  <AlertTriangle className="w-3 h-3" />
                  Break-it: Quá áp đánh thủng
                </button>
              )}
            </div>
          </div>

          <div className="text-[11px] font-mono-num text-slate-600">
            {mode === "charges" && (
              <span>
                {focusTopic === "coulomb" ? "Định luật Coulomb: " : ""}
                F = <strong className="text-orange-600">{coulombForce.toFixed(2)} N</strong> · |E(M)| ={" "}
                <strong className="text-emerald-700">{(probeStats.eTot / 1e6).toFixed(2)}·10⁶ V/m</strong> · ε = {eps}
              </span>
            )}
            {mode === "uniform" && (
              <span>
                E = U/d = <strong className="text-orange-600">{Math.round(uniformE)} V/m</strong>
                {focusTopic === "potential_energy" ? (
                  <>
                    {" · "}A_MN (q₀=1μC, d={Math.min(plateDCm, moveDistCm)}cm) ={" "}
                    <strong className="text-emerald-700">
                      {(1e-3 * uniformE * (Math.min(plateDCm, moveDistCm) / 100)).toFixed(3)} mJ
                    </strong>
                  </>
                ) : focusTopic === "voltage" ? (
                  <>
                    {" · "}U_MN (d={Math.min(plateDCm, moveDistCm)}cm) ={" "}
                    <strong className="text-violet-700">
                      {(uniformE * (Math.min(plateDCm, moveDistCm) / 100)).toFixed(1)} V
                    </strong>
                  </>
                ) : (
                  <> · Lực điện F = |q|E = {(1.6e-19 * uniformE).toExponential(2)} N</>
                )}
              </span>
            )}
            {mode === "capacitor" && (
              <span>
                C_bộ = <strong className="text-blue-700">{capStats.cEq.toFixed(2)} μF</strong> · Q ={" "}
                <strong className="text-orange-600">{capStats.qMicroC.toFixed(1)} μC</strong> · W = ½CU² ={" "}
                {capStats.energyMj.toFixed(2)} mJ
              </span>
            )}
          </div>
        </div>
      }
      strip={
        <div className="px-3.5 py-2 bg-blue-50/80 border-b border-blue-200 text-xs text-blue-950 font-medium shrink-0">
          {mode === "charges" &&
            `Tương tác tĩnh điện: ${q1 * q2 > 0 ? "Hai điện tích CÙNG DẤU đẩy nhau" : "Hai điện tích TRÁI DẤU hút nhau"} với F = ${coulombForce.toFixed(
              2
            )} N. Click lên màn hình để đặt điểm M và xem tổng hợp vectơ E = E₁ + E₂.`}
          {mode === "uniform" &&
            `Điện trường đều hướng từ bản (+) sang bản (−): Hạt ${
              particleType === "electron"
                ? "electron (q < 0) chịu lực điện & gia tốc a (ĐỎ) NGƯỢC CHIỀU vectơ E → bẻ cong về bản dương"
                : "proton (q > 0) chịu lực điện & gia tốc a (ĐỎ) CÙNG CHIỀU vectơ E → bẻ cong về bản âm"
            }, tạo quỹ đạo parabol.`}
          {mode === "capacitor" &&
            `Tụ điện ${capStats.breakdown ? "⚠ CẢNH BÁO QUÁ ÁP! Điện trường vượt ngưỡng cách điện, tụ bị đánh thủng!" : "tích trữ năng lượng điện trường W = ½CU² tỷ lệ với bình phương hiệu điện thế."}`}
        </div>
      }
      viewport={
        <div className="relative flex-1 min-h-0 p-1.5 bg-slate-100/50 flex">
          <div ref={wrapRef} className="relative flex-1 rounded-xl overflow-hidden bg-white border border-slate-200">
            {viewDim === "2d" ? (
              <canvas
                ref={canvasRef}
                onPointerDown={(e) => {
                  if (mode !== "charges" || !canvasRef.current) return;
                  dragProbeRef.current = true;
                  e.currentTarget.setPointerCapture?.(e.pointerId);
                  const rect = canvasRef.current.getBoundingClientRect();
                  setProbeM({
                    xNorm: Math.max(0.06, Math.min(0.94, (e.clientX - rect.left) / Math.max(1, rect.width))),
                    yNorm: Math.max(0.08, Math.min(0.92, (e.clientY - rect.top) / Math.max(1, rect.height))),
                  });
                }}
                onPointerMove={(e) => {
                  if (mode !== "charges" || !dragProbeRef.current || !canvasRef.current) return;
                  const rect = canvasRef.current.getBoundingClientRect();
                  setProbeM({
                    xNorm: Math.max(0.06, Math.min(0.94, (e.clientX - rect.left) / Math.max(1, rect.width))),
                    yNorm: Math.max(0.08, Math.min(0.92, (e.clientY - rect.top) / Math.max(1, rect.height))),
                  });
                }}
                onPointerUp={() => {
                  dragProbeRef.current = false;
                }}
                onPointerLeave={() => {
                  dragProbeRef.current = false;
                }}
                className={`absolute inset-0 w-full h-full block touch-none ${mode === "charges" ? "cursor-crosshair" : ""}`}
              />
            ) : (
              <div className="absolute inset-0">
                <Physics3DViewport
                  params={{
                    scene: "electric",
                    elecMode: mode,
                    q1,
                    q2,
                    distanceCm: distCm,
                    eps,
                    plateU,
                    plateDCm,
                    particleType,
                    v0Factor,
                    capU,
                    capBreakdown: capStats.breakdown,
                  }}
                  hudText={
                    mode === "charges"
                      ? `Điện trường 3D: q₁=${q1} μC, q₂=${q2} μC, r=${distCm} cm | F = ${coulombForce.toFixed(2)} N | Các hạt vàng chạy dọc đường sức (+ → −)`
                      : mode === "capacitor"
                        ? `Tụ điện Phẳng 3D: C_bộ=${capStats.cEq.toFixed(2)} μF | U=${capU} V | Q=${capStats.qMicroC.toFixed(0)} μC | W=${capStats.energyMj.toFixed(1)} mJ`
                        : `Điện trường đều 3D: E = U/d = ${Math.round(uniformE)} V/m | Quỹ đạo parabol của hạt ${particleType === "electron" ? "e⁻" : "p⁺"}`
                  }
                />
              </div>
            )}
          </div>
        </div>
      }
      controls={
        <div className="border-t border-slate-200 p-3 bg-slate-50/70 grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-2.5 items-center shrink-0 min-w-0">
        {mode === "charges" && (
          <>
            <label className="block space-y-1">
              <div className="flex justify-between text-[11px] font-mono-num"><span>q₁</span><span className="font-bold text-red-600">{q1} μC</span></div>
              <input type="range" min={-8} max={8} step={1} value={q1} onChange={(e) => setQ1(Number(e.target.value))} className="w-full accent-red-500" />
            </label>
            <label className="block space-y-1">
              <div className="flex justify-between text-[11px] font-mono-num"><span>q₂</span><span className="font-bold text-blue-600">{q2} μC</span></div>
              <input type="range" min={-8} max={8} step={1} value={q2} onChange={(e) => setQ2(Number(e.target.value))} className="w-full accent-blue-600" />
            </label>
            <label className="block space-y-1">
              <div className="flex justify-between text-[11px] font-mono-num"><span>Khoảng cách r</span><span className="font-bold text-orange-600">{distCm} cm</span></div>
              <input type="range" min={6} max={24} step={1} value={distCm} onChange={(e) => setDistCm(Number(e.target.value))} className="w-full accent-orange-500" />
            </label>
            <select value={eps} onChange={(e) => setEps(Number(e.target.value))} className="px-2.5 py-2 rounded-xl border border-slate-200 bg-white text-xs font-semibold text-slate-700">
              <option value={1}>Chân không / Không khí (ε=1)</option>
              <option value={2.2}>Dầu cách điện (ε=2.2)</option>
              <option value={4}>Thủy tinh (ε=4)</option>
            </select>
          </>
        )}

        {mode === "uniform" && (
          <>
            <label className="block space-y-1">
              <div className="flex justify-between text-[11px] font-mono-num"><span>Hiệu điện thế U</span><span className="font-bold text-orange-600">{plateU} V</span></div>
              <input type="range" min={-1200} max={1200} step={100} value={plateU} onChange={(e) => setPlateU(Number(e.target.value))} className="w-full accent-orange-500" />
            </label>
            <label className="block space-y-1">
              <div className="flex justify-between text-[11px] font-mono-num"><span>Khoảng cách d</span><span className="font-bold text-orange-600">{plateDCm} cm</span></div>
              <input type="range" min={4} max={20} step={1} value={plateDCm} onChange={(e) => setPlateDCm(Number(e.target.value))} className="w-full accent-orange-500" />
            </label>
            {(focusTopic === "potential_energy" || focusTopic === "voltage") ? (
              <label className="block space-y-1">
                <div className="flex justify-between text-[11px] font-mono-num">
                  <span>Khoảng cách d_MN</span>
                  <span className="font-bold text-violet-700">{Math.min(plateDCm, moveDistCm)} cm</span>
                </div>
                <input
                  type="range"
                  min={1}
                  max={Math.max(2, plateDCm)}
                  step={0.5}
                  value={Math.min(plateDCm, moveDistCm)}
                  onChange={(e) => setMoveDistCm(Number(e.target.value))}
                  className="w-full accent-violet-600"
                />
              </label>
            ) : (
              <label className="block space-y-1">
                <div className="flex justify-between text-[11px] font-mono-num"><span>Tốc độ đầu v₀</span><span className="font-bold text-blue-600">{v0Factor.toFixed(1)}x</span></div>
                <input type="range" min={0.5} max={2.0} step={0.1} value={v0Factor} onChange={(e) => setV0Factor(Number(e.target.value))} className="w-full accent-blue-600" />
              </label>
            )}
            <div className="flex gap-1 bg-white border border-slate-200 rounded-xl p-1">
              {(["electron", "proton"] as const).map((pt) => (
                <button
                  key={pt}
                  type="button"
                  onClick={() => {
                    setParticleType(pt);
                    setLaunchCount((c) => c + 1);
                  }}
                  className={`flex-1 py-1 rounded-lg text-[11px] font-semibold ${
                    particleType === pt ? "bg-slate-900 text-white" : "text-slate-600"
                  }`}
                >
                  {pt === "electron" ? "Electron (e⁻)" : "Proton (p⁺)"}
                </button>
              ))}
            </div>
          </>
        )}

        {mode === "capacitor" && (
          <>
            <div className="flex gap-1 bg-white border border-slate-200 rounded-xl p-1">
              {[
                { id: "single" as const, lbl: "1 Tụ" },
                { id: "series" as const, lbl: "Nối tiếp" },
                { id: "parallel" as const, lbl: "Song song" },
              ].map((cm) => (
                <button
                  key={cm.id}
                  type="button"
                  onClick={() => setCapMode(cm.id)}
                  className={`flex-1 py-1 rounded-lg text-[10px] font-semibold ${
                    capMode === cm.id ? "bg-orange-500 text-white" : "text-slate-600"
                  }`}
                >
                  {cm.lbl}
                </button>
              ))}
            </div>
            <label className="block space-y-1">
              <div className="flex justify-between text-[11px] font-mono-num"><span>Tụ C₁</span><span className="font-bold text-blue-600">{c1Uf} μF</span></div>
              <input type="range" min={1} max={12} step={1} value={c1Uf} onChange={(e) => setC1Uf(Number(e.target.value))} className="w-full accent-blue-600" />
            </label>
            <label className="block space-y-1">
              <div className="flex justify-between text-[11px] font-mono-num"><span>Tụ C₂</span><span className="font-bold text-blue-600">{c2Uf} μF</span></div>
              <input type="range" min={1} max={12} step={1} value={c2Uf} disabled={capMode === "single"} onChange={(e) => setC2Uf(Number(e.target.value))} className="w-full accent-blue-600 disabled:opacity-40" />
            </label>
            <label className="block space-y-1">
              <div className="flex justify-between text-[11px] font-mono-num"><span>Hiệu điện thế U</span><span className={`font-bold ${capStats.breakdown ? "text-red-600" : "text-orange-600"}`}>{capU} V</span></div>
              <input type="range" min={10} max={300} step={10} value={capU} onChange={(e) => setCapU(Number(e.target.value))} className="w-full accent-orange-500" />
            </label>
          </>
        )}
      </div>
      }
      extra={
        <SimulationLegend
          title="Chú thích đại lượng, màu sắc & vai trò (Điện trường & Tụ điện)"
          formula={legendMeta.formula}
          items={legendMeta.items}
        />
      }
    />
  );
};
