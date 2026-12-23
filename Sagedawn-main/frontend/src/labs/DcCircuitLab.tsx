import React, { useEffect, useMemo, useRef, useState } from "react";
import { AlertTriangle, Box, Layers, Plus, RotateCcw } from "lucide-react";
import { syncCanvasSize, useContainerSize } from "./canvasUtils";
import { MobileLabShell } from "./MobileLabShell";
import { Physics3DViewport } from "./Physics3DViewport";
import { LegendItem, SimulationLegend } from "./SimulationLegend";

type CircuitMode = "micro" | "iv_curve" | "source" | "practice26";

interface PracticePoint {
  rTotal: number;
  i: number;
  u: number;
}

function fitLinearUI(pts: PracticePoint[]): { emfFit: number; rFit: number } | null {
  if (pts.length < 2) return null;
  const n = pts.length;
  const meanI = pts.reduce((s, p) => s + p.i, 0) / n;
  const meanU = pts.reduce((s, p) => s + p.u, 0) / n;
  let num = 0;
  let den = 0;
  for (const p of pts) {
    const di = p.i - meanI;
    num += di * (p.u - meanU);
    den += di * di;
  }
  if (den < 1e-8) return null;
  const slope = num / den; // U = E - I.r -> slope = -r
  const rFit = Math.max(0, -slope);
  const emfFit = meanU - slope * meanI;
  return { emfFit, rFit };
}

interface DcCircuitLabProps {
  initialConfig: Record<string, unknown>;
  externalParams: Record<string, unknown> | null;
  syncSeq: number;
  onParamsChange?: (params: Record<string, unknown>) => void;
}

export const DcCircuitLab: React.FC<DcCircuitLabProps> = ({
  initialConfig,
  externalParams,
  syncSeq,
  onParamsChange,
}) => {
  const [focusTopic, setFocusTopic] = useState<string>(String(initialConfig.focusTopic ?? ""));
  const [timeSec, setTimeSec] = useState<number>(Number(initialConfig.timeSec ?? 60));
  const [mode, setMode] = useState<CircuitMode>((initialConfig.mode as CircuitMode) ?? "source");

  // Micro drift mode (Bài 22)
  const [microI, setMicroI] = useState(Number(initialConfig.microI ?? 2.0)); // Amperes
  const [wireAreaMm2, setWireAreaMm2] = useState(Number(initialConfig.wireAreaMm2 ?? 1.0)); // mm^2

  // V-A characteristic mode (Bài 23)
  const [loadType, setLoadType] = useState<"resistor" | "bulb" | "ntc">(
    (initialConfig.loadType as "resistor" | "bulb" | "ntc") ?? "resistor"
  );
  const [probeU, setProbeU] = useState(Number(initialConfig.probeU ?? 6.0));
  const [baseR, setBaseR] = useState(Number(initialConfig.baseR ?? 10));

  // Source + Ohm full circuit mode (Bài 24, 25)
  const [emf, setEmf] = useState(Number(initialConfig.emf ?? 12.0));
  const [rInt, setRInt] = useState(Number(initialConfig.rInt ?? 1.5));
  const [rExt, setRExt] = useState(Number(initialConfig.rExt ?? 4.5));
  const [shortCircuit, setShortCircuit] = useState(false);
  const [recordedPoints, setRecordedPoints] = useState<{ r: number; i: number; u: number }[]>([]);
  const [viewDim, setViewDim] = useState<"2d" | "3d">("2d");

  // Bài 26 Practical mode (Pin cũ vs Pin mới, Khoá K, R0 bảo vệ, Biến trở 0..100 Ω)
  const [cellKind, setCellKind] = useState<"old" | "new">("old");
  const [switchClosed, setSwitchClosed] = useState<boolean>(true);
  const [rheostatR, setRheostatR] = useState<number>(Number(initialConfig.rExt ?? 10));
  const [rProtect] = useState<number>(2.0);
  const [oldEmf, setOldEmf] = useState<number>(1.4);
  const [oldRInt, setOldRInt] = useState<number>(2.2);
  const [newEmf, setNewEmf] = useState<number>(1.55);
  const [newRInt, setNewRInt] = useState<number>(0.5);
  const [oldPts, setOldPts] = useState<PracticePoint[]>([]);
  const [newPts, setNewPts] = useState<PracticePoint[]>([]);

  const wrapRef = useRef<HTMLDivElement | null>(null);
  const canvasRef = useRef<HTMLCanvasElement | null>(null);
  const size = useContainerSize(wrapRef);
  const driftOffsetRef = useRef(0);

  const applyConfig = (cfg: Record<string, unknown>) => {
    if (cfg.focusTopic !== undefined) setFocusTopic(String(cfg.focusTopic));
    if (cfg.timeSec !== undefined) setTimeSec(Number(cfg.timeSec));
    if (cfg.mode) setMode(cfg.mode as CircuitMode);
    if (cfg.microI !== undefined) setMicroI(Number(cfg.microI));
    if (cfg.wireAreaMm2 !== undefined) setWireAreaMm2(Number(cfg.wireAreaMm2));
    if (cfg.loadType) setLoadType(cfg.loadType as "resistor" | "bulb" | "ntc");
    if (cfg.probeU !== undefined) setProbeU(Number(cfg.probeU));
    if (cfg.baseR !== undefined) setBaseR(Number(cfg.baseR));
    if (cfg.emf !== undefined) setEmf(Number(cfg.emf));
    if (cfg.rInt !== undefined) setRInt(Number(cfg.rInt));
    if (cfg.rExt !== undefined) {
      setRExt(Number(cfg.rExt));
      setRheostatR(Math.min(100, Math.max(0, Number(cfg.rExt))));
    }
    if (cfg.mode === "practice26") {
      if (cfg.emf !== undefined) setOldEmf(Number(cfg.emf));
      if (cfg.rInt !== undefined) setOldRInt(Number(cfg.rInt));
      setCellKind("old");
    }
    setSwitchClosed(cfg.switchOpen !== undefined ? !Boolean(cfg.switchOpen) : true);
    setShortCircuit(false);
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
      microI,
      wireAreaMm2,
      loadType,
      probeU,
      baseR,
      emf,
      rInt,
      rExt,
    });
  }, [mode, microI, wireAreaMm2, loadType, probeU, baseR, emf, rInt, rExt, onParamsChange]);

  // Derived Micro values (Copper n = 8.5e28 e/m^3)
  const driftSpeedMmS = useMemo(() => {
    const nCu = 8.5e28;
    const eCharge = 1.6e-19;
    const areaM2 = wireAreaMm2 * 1e-6;
    const vM = microI / (areaM2 * nCu * eCharge);
    return vM * 1000; // mm/s
  }, [microI, wireAreaMm2]);

  // Derived IV curve current I(U)
  const evalIV = (u: number, lt: "resistor" | "bulb" | "ntc", r0: number) => {
    if (lt === "resistor") return u / Math.max(1, r0);
    if (lt === "bulb") {
      // Filament resistance increases strongly as U rises (I grows slower than linear)
      return (u / Math.max(1, r0)) / (1 + 0.14 * u);
    }
    // NTC thermistor: resistance drops as self-heating increases with U
    return (u / Math.max(1, r0 * 1.4)) * (1 + 0.12 * u);
  };

  const ivCurrent = useMemo(() => evalIV(probeU, loadType, baseR), [probeU, loadType, baseR]);

  // Derived Source circuit
  const effectiveR = shortCircuit ? 0.01 : rExt;
  const circuitI = useMemo(
    () => (switchClosed ? emf / (effectiveR + Math.max(0.1, rInt)) : 0),
    [emf, effectiveR, rInt, switchClosed]
  );
  const circuitUN = useMemo(
    () => (switchClosed ? Math.max(0, emf - circuitI * rInt) : emf),
    [emf, circuitI, rInt, switchClosed]
  );
  const powerOut = useMemo(
    () => (switchClosed ? circuitUN * circuitI : 0),
    [circuitUN, circuitI, switchClosed]
  );
  const efficiency = useMemo(
    () => (switchClosed ? (effectiveR / (effectiveR + Math.max(0.1, rInt))) * 100 : 0),
    [effectiveR, rInt, switchClosed]
  );

  // Derived Practice Bài 26 circuit
  const pEmf = cellKind === "old" ? oldEmf : newEmf;
  const pRInt = cellKind === "old" ? oldRInt : newRInt;
  const pTotalExt = rheostatR + rProtect;
  const practiceI = switchClosed ? pEmf / (pTotalExt + pRInt) : 0;
  const practiceU = switchClosed ? Math.max(0, pEmf - practiceI * pRInt) : pEmf;
  const oldFit = useMemo(() => fitLinearUI(oldPts), [oldPts]);
  const newFit = useMemo(() => fitLinearUI(newPts), [newPts]);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = syncCanvasSize(canvas, size.width, size.height);
    if (!ctx) return;

    const drawArrowHead = (x1: number, y1: number, x2: number, y2: number, color: string, lw = 2.4) => {
      const angle = Math.atan2(y2 - y1, x2 - x1);
      const head = 8;
      ctx.strokeStyle = color;
      ctx.fillStyle = color;
      ctx.lineWidth = lw;
      ctx.beginPath();
      ctx.moveTo(x1, y1);
      ctx.lineTo(x2, y2);
      ctx.stroke();
      ctx.beginPath();
      ctx.moveTo(x2, y2);
      ctx.lineTo(x2 - head * Math.cos(angle - Math.PI / 6), y2 - head * Math.sin(angle - Math.PI / 6));
      ctx.lineTo(x2 - head * Math.cos(angle + Math.PI / 6), y2 - head * Math.sin(angle + Math.PI / 6));
      ctx.closePath();
      ctx.fill();
    };

    const pointOnRectLoop = (l: number, t: number, r: number, b: number, uRaw: number) => {
      const u = ((uRaw % 1) + 1) % 1;
      const wLoop = r - l;
      const hLoop = b - t;
      const perim = 2 * (wLoop + hLoop);
      let d = u * perim;
      if (d <= wLoop) return { x: l + d, y: t };
      d -= wLoop;
      if (d <= hLoop) return { x: r, y: t + d };
      d -= hLoop;
      if (d <= wLoop) return { x: r - d, y: b };
      d -= wLoop;
      return { x: l, y: b - d };
    };

    let animId = 0;
    let lastNow = performance.now();
    const render = (now: number) => {
      const dt = Math.min(0.05, Math.max(0.001, (now - lastNow) / 1000));
      lastNow = now;
      const w = size.width;
      const h = size.height;
      syncCanvasSize(canvas, w, h);

      ctx.clearRect(0, 0, w, h);
      ctx.fillStyle = "#FFFFFF";
      ctx.fillRect(0, 0, w, h);

      // Subtle engineering grid
      ctx.strokeStyle = "#F1F5F9";
      ctx.lineWidth = 1;
      for (let gx = 0; gx < w; gx += 28) {
        ctx.beginPath();
        ctx.moveTo(gx, 0);
        ctx.lineTo(gx, h);
        ctx.stroke();
      }
      for (let gy = 0; gy < h; gy += 28) {
        ctx.beginPath();
        ctx.moveTo(0, gy);
        ctx.lineTo(w, gy);
        ctx.stroke();
      }

      if (mode === "micro") {
        driftOffsetRef.current += dt * (driftSpeedMmS * 95 + 18);
        const tSec = now / 1000;
        const tubeT = Math.max(76, h * 0.28);
        const tubeH = Math.min(132, Math.max(72, h * 0.36 * Math.sqrt(wireAreaMm2)));
        const tubeL = 48;
        const tubeR = w - 48;

        // Wire body with metallic gradient & (+) left / (-) right contact caps
        const wireGrad = ctx.createLinearGradient(0, tubeT, 0, tubeT + tubeH);
        wireGrad.addColorStop(0, "#FFEDD5");
        wireGrad.addColorStop(0.5, "#FFF7ED");
        wireGrad.addColorStop(1, "#FED7AA");
        ctx.fillStyle = wireGrad;
        ctx.strokeStyle = "#EA580C";
        ctx.lineWidth = 2.5;
        ctx.fillRect(tubeL, tubeT, tubeR - tubeL, tubeH);
        ctx.strokeRect(tubeL, tubeT, tubeR - tubeL, tubeH);

        // End terminal caps (+ left, - right)
        ctx.fillStyle = "#EF4444";
        ctx.fillRect(tubeL - 10, tubeT - 2, 10, tubeH + 4);
        ctx.fillStyle = "#FFFFFF";
        ctx.font = "bold 11px 'JetBrains Mono', monospace";
        ctx.fillText("+", tubeL - 8, tubeT + tubeH / 2 + 4);

        ctx.fillStyle = "#3B82F6";
        ctx.fillRect(tubeR, tubeT - 2, 10, tubeH + 4);
        ctx.fillStyle = "#FFFFFF";
        ctx.fillText("−", tubeR + 2, tubeT + tubeH / 2 + 4);

        // Vibrating Positive Cu+ ion lattice
        const cols = 8;
        const rows = 3;
        for (let r = 0; r < rows; r++) {
          for (let c = 0; c < cols; c++) {
            const bx = tubeL + ((c + 0.5) / cols) * (tubeR - tubeL);
            const by = tubeT + ((r + 0.5) / rows) * tubeH;
            const vibX = Math.sin(tSec * 14 + c * 1.7 + r * 2.3) * 1.6;
            const vibY = Math.cos(tSec * 16 + c * 2.1 + r) * 1.6;
            const ix = bx + vibX;
            const iy = by + vibY;
            ctx.fillStyle = "rgba(239, 68, 68, 0.22)";
            ctx.beginPath();
            ctx.arc(ix, iy, 10.5, 0, Math.PI * 2);
            ctx.fill();
            ctx.strokeStyle = "rgba(220, 38, 38, 0.45)";
            ctx.lineWidth = 1;
            ctx.stroke();
            ctx.fillStyle = "#DC2626";
            ctx.font = "bold 10px 'JetBrains Mono', monospace";
            ctx.fillText("+", ix - 3, iy + 3.5);
          }
        }

        // Drifting free electrons (moving right-to-left while conventional I points left-to-right)
        const span = tubeR - tubeL - 18;
        for (let i = 0; i < 26; i++) {
          const base = (i / 26) * span;
          const ex = tubeR - 9 - ((base + driftOffsetRef.current) % span);
          const ey = tubeT + 14 + ((i * 29) % Math.max(22, tubeH - 28)) + Math.sin(tSec * 7 + i) * 2.2;
          // Subtle motion trail to right
          ctx.strokeStyle = "rgba(37, 99, 235, 0.28)";
          ctx.lineWidth = 1.6;
          ctx.beginPath();
          ctx.moveTo(ex + 5, ey);
          ctx.lineTo(Math.min(tubeR - 6, ex + 17), ey);
          ctx.stroke();

          ctx.fillStyle = "#2563EB";
          ctx.beginPath();
          ctx.arc(ex, ey, 6, 0, Math.PI * 2);
          ctx.fill();
          ctx.fillStyle = "#FFFFFF";
          ctx.font = "bold 9px 'JetBrains Mono', monospace";
          ctx.fillText("−", ex - 2.6, ey + 3);
        }

        // Clear arrows & annotations
        ctx.fillStyle = "#0F172A";
        ctx.font = "bold 11.5px 'Be Vietnam Pro', sans-serif";
        ctx.fillText("Chiều quy ước dòng điện I & Điện trường E⃗ (từ + sang −)", tubeL, tubeT - 12);
        drawArrowHead(tubeL + 10, tubeT - 30, tubeL + 125, tubeT - 30, "#F59E0B", 2.8);
        ctx.fillStyle = "#B45309";
        ctx.font = "bold 11px 'JetBrains Mono', monospace";
        ctx.fillText("E⃗, I (cùng chiều)", tubeL + 134, tubeT - 26);

        drawArrowHead(tubeR - 10, tubeT + tubeH + 22, tubeR - 125, tubeT + tubeH + 22, "#DC2626", 2.8);
        ctx.fillStyle = "#DC2626";
        ctx.font = "bold 11px 'JetBrains Mono', monospace";
        ctx.fillText("F⃗_đ = (−e)E⃗, v⃗_trôi", tubeR - 260, tubeT + tubeH + 26);

        ctx.fillStyle = "#2563EB";
        ctx.font = "bold 11.5px 'Be Vietnam Pro', sans-serif";
        ctx.fillText(
          `Mạng Cu⁺ dao động nhiệt tại chỗ · Electron tự do trôi: v = ${driftSpeedMmS.toFixed(3)} mm/s`,
          tubeL,
          tubeT + tubeH + 48
        );
      } else if (mode === "iv_curve") {
        // Left: Schematic + Animated Loop + Digital Meters; Right: Gridded I-U Curve
        const splitX = w * 0.44;
        ctx.strokeStyle = "#CBD5E1";
        ctx.lineWidth = 1.2;
        ctx.beginPath();
        ctx.moveTo(splitX, 0);
        ctx.lineTo(splitX, h);
        ctx.stroke();

        driftOffsetRef.current = (driftOffsetRef.current + dt * Math.min(0.65, 0.08 + ivCurrent * 0.14)) % 1;

        const cL = 36;
        const cR = splitX - 36;
        const cT = 50;
        const cB = h - 50;
        ctx.strokeStyle = "#334155";
        ctx.lineWidth = 2.4;
        ctx.strokeRect(cL, cT, cR - cL, cB - cT);

        // Moving charge carriers around loop
        const nDots = 14;
        for (let i = 0; i < nDots; i++) {
          const pt = pointOnRectLoop(cL, cT, cR, cB, i / nDots + driftOffsetRef.current);
          ctx.fillStyle = "#F97316";
          ctx.beginPath();
          ctx.arc(pt.x, pt.y, 3.4, 0, Math.PI * 2);
          ctx.fill();
        }

        // Source at top
        const srcCx = (cL + cR) * 0.5;
        ctx.fillStyle = "#FFF7ED";
        ctx.strokeStyle = "#EA580C";
        ctx.lineWidth = 1.6;
        ctx.fillRect(srcCx - 42, cT - 15, 84, 30);
        ctx.strokeRect(srcCx - 42, cT - 15, 84, 30);
        ctx.fillStyle = "#C2410C";
        ctx.font = "bold 11px 'JetBrains Mono', monospace";
        ctx.fillText(`U = ${probeU.toFixed(1)}V`, srcCx - 31, cT + 4);

        // Load at bottom (glows if bulb)
        const loadCy = cB;
        if (loadType === "bulb") {
          const glow = Math.min(1, probeU / 12);
          const rad = ctx.createRadialGradient(srcCx, loadCy, 4, srcCx, loadCy, 34);
          rad.addColorStop(0, `rgba(250, 204, 21, ${(0.45 + glow * 0.55).toFixed(2)})`);
          rad.addColorStop(1, "rgba(250, 204, 21, 0)");
          ctx.fillStyle = rad;
          ctx.beginPath();
          ctx.arc(srcCx, loadCy, 34, 0, Math.PI * 2);
          ctx.fill();

          ctx.fillStyle = `rgba(254, 240, 138, ${(0.35 + glow * 0.65).toFixed(2)})`;
          ctx.beginPath();
          ctx.arc(srcCx, loadCy, 19, 0, Math.PI * 2);
          ctx.fill();
          ctx.strokeStyle = "#D97706";
          ctx.lineWidth = 1.8;
          ctx.stroke();
        } else {
          ctx.fillStyle = loadType === "ntc" ? "#DCFCE7" : "#EFF6FF";
          ctx.strokeStyle = loadType === "ntc" ? "#16A34A" : "#2563EB";
          ctx.fillRect(srcCx - 38, loadCy - 14, 76, 28);
          ctx.strokeRect(srcCx - 38, loadCy - 14, 76, 28);
        }
        ctx.fillStyle = "#0F172A";
        ctx.font = "bold 10.5px 'JetBrains Mono', monospace";
        const loadLbl = loadType === "bulb" ? "Đèn" : loadType === "ntc" ? "NTC" : `R=${baseR}Ω`;
        ctx.fillText(loadLbl, srcCx - (loadType === "resistor" ? 22 : 12), loadCy + 4);

        // Inline Ammeter circle on right branch
        ctx.fillStyle = "#FFFFFF";
        ctx.strokeStyle = "#0F766E";
        ctx.lineWidth = 2;
        ctx.beginPath();
        ctx.arc(cR, (cT + cB) * 0.5, 13, 0, Math.PI * 2);
        ctx.fill();
        ctx.stroke();
        ctx.fillStyle = "#0F766E";
        ctx.font = "bold 11px 'JetBrains Mono', monospace";
        ctx.fillText("A", cR - 3.5, (cT + cB) * 0.5 + 4);

        // Digital Ammeter & Resistance badge in center
        const midY = (cT + cB) * 0.5;
        ctx.fillStyle = "#0F172A";
        ctx.fillRect(srcCx - 64, midY - 26, 128, 52);
        ctx.fillStyle = "#10B981";
        ctx.font = "bold 13px 'JetBrains Mono', monospace";
        ctx.fillText(`I = ${ivCurrent.toFixed(2)} A`, srcCx - 50, midY - 3);
        ctx.fillStyle = "#94A3B8";
        ctx.font = "10px 'JetBrains Mono', monospace";
        ctx.fillText(`R_tđ = ${ivCurrent > 0.001 ? (probeU / ivCurrent).toFixed(1) : "∞"} Ω`, srcCx - 50, midY + 15);

        // Right: Gridded I(U) Graph
        const gL = splitX + 46;
        const gR = w - 22;
        const gT = 38;
        const gB = h - 38;
        const gw = gR - gL;
        const gh = gB - gT;
        const maxU = 12;
        const maxI = Math.max(1.5, evalIV(maxU, loadType, baseR) * 1.15);
        const toGX = (u: number) => gL + (u / maxU) * gw;
        const toGY = (iVal: number) => gB - (iVal / maxI) * gh;

        ctx.fillStyle = "#0F172A";
        ctx.font = "bold 11.5px 'Be Vietnam Pro', sans-serif";
        ctx.fillText("Đường đặc trưng Vôn–Ampe I(U)", gL, 20);

        // Graph internal grid
        ctx.strokeStyle = "#E2E8F0";
        ctx.lineWidth = 1;
        for (let k = 1; k <= 4; k++) {
          const gx = gL + (gw * k) / 4;
          const gy = gB - (gh * k) / 4;
          ctx.beginPath();
          ctx.moveTo(gx, gT);
          ctx.lineTo(gx, gB);
          ctx.moveTo(gL, gy);
          ctx.lineTo(gR, gy);
          ctx.stroke();
        }

        ctx.strokeStyle = "#64748B";
        ctx.lineWidth = 1.6;
        ctx.beginPath();
        ctx.moveTo(gL, gT);
        ctx.lineTo(gL, gB);
        ctx.lineTo(gR, gB);
        ctx.stroke();

        ctx.strokeStyle = "#2563EB";
        ctx.lineWidth = 2.8;
        ctx.beginPath();
        for (let k = 0; k <= 60; k++) {
          const u = (maxU * k) / 60;
          const iVal = evalIV(u, loadType, baseR);
          if (k === 0) ctx.moveTo(toGX(u), toGY(iVal));
          else ctx.lineTo(toGX(u), toGY(iVal));
        }
        ctx.stroke();

        // Crosshairs & Active dot
        const px = toGX(probeU);
        const py = toGY(ivCurrent);
        ctx.setLineDash([4, 4]);
        ctx.strokeStyle = "#F97316";
        ctx.lineWidth = 1.2;
        ctx.beginPath();
        ctx.moveTo(px, gB);
        ctx.lineTo(px, py);
        ctx.lineTo(gL, py);
        ctx.stroke();
        ctx.setLineDash([]);

        ctx.fillStyle = "#EA580C";
        ctx.beginPath();
        ctx.arc(px, py, 6, 0, Math.PI * 2);
        ctx.fill();
        ctx.fillStyle = "#C2410C";
        ctx.font = "bold 10px 'JetBrains Mono', monospace";
        ctx.fillText(`(${probeU.toFixed(1)}V, ${ivCurrent.toFixed(2)}A)`, Math.min(gR - 95, px + 8), Math.max(gT + 14, py - 8));

        ctx.fillStyle = "#475569";
        ctx.font = "10px 'JetBrains Mono', monospace";
        ctx.fillText("U(V)", gR - 26, gB + 16);
        ctx.fillText("I(A)", gL - 30, gT + 6);
      } else if (mode === "source") {
        // SOURCE & OHM FULL CIRCUIT + U(I) LAB PLOT (Bài 24, 25)
        const splitX = w * 0.49;
        ctx.strokeStyle = "#CBD5E1";
        ctx.lineWidth = 1.2;
        ctx.beginPath();
        ctx.moveTo(splitX, 0);
        ctx.lineTo(splitX, h);
        ctx.stroke();

        const loopSpd = switchClosed
          ? shortCircuit
            ? 0.95
            : Math.min(0.75, 0.08 + circuitI * 0.085)
          : 0;
        driftOffsetRef.current = (driftOffsetRef.current + dt * loopSpd) % 1;

        const cL = 34;
        const cR = splitX - 38;
        const cT = 50;
        const cB = h - 76;
        const srcCx = (cL + cR) / 2;

        ctx.strokeStyle = switchClosed && shortCircuit ? "#DC2626" : "#334155";
        ctx.lineWidth = 2.4;
        ctx.strokeRect(cL, cT, cR - cL, cB - cT);

        // Switch K indicator on left wire
        const swY = (cT + cB) / 2;
        ctx.fillStyle = "#FFFFFF";
        ctx.fillRect(cL - 6, swY - 14, 12, 28);
        ctx.fillStyle = switchClosed ? "#10B981" : "#EF4444";
        ctx.beginPath();
        ctx.arc(cL, swY - 12, 3.2, 0, Math.PI * 2);
        ctx.arc(cL, swY + 12, 3.2, 0, Math.PI * 2);
        ctx.fill();
        ctx.strokeStyle = switchClosed ? "#059669" : "#DC2626";
        ctx.lineWidth = 2.6;
        ctx.beginPath();
        ctx.moveTo(cL, swY + 12);
        ctx.lineTo(switchClosed ? cL : cL - 12, swY - 12);
        ctx.stroke();
        ctx.fillStyle = switchClosed ? "#059669" : "#DC2626";
        ctx.font = "bold 10px 'JetBrains Mono', monospace";
        ctx.fillText("K", cL - 18, swY + 4);

        // Animated current carrier dots traveling cleanly around all 4 sides when switch K is closed
        if (switchClosed) {
          const numDots = 16;
          for (let i = 0; i < numDots; i++) {
            const pt = pointOnRectLoop(cL, cT, cR, cB, i / numDots + driftOffsetRef.current);
            ctx.fillStyle = shortCircuit ? "#DC2626" : "#F97316";
            ctx.beginPath();
            ctx.arc(pt.x, pt.y, 3.6, 0, Math.PI * 2);
            ctx.fill();
          }
        }

        // Source dashed box at top (ℰ, r) with authentic (+) red & (-) blue cell plates
        ctx.fillStyle = "#FFF7ED";
        ctx.strokeStyle = "#F97316";
        ctx.lineWidth = 1.5;
        ctx.setLineDash([4, 3]);
        ctx.fillRect(srcCx - 66, cT - 24, 132, 48);
        ctx.strokeRect(srcCx - 66, cT - 24, 132, 48);
        ctx.setLineDash([]);

        // Cell plates (long + right side pointing to top-right loop, short - left side)
        ctx.strokeStyle = "#EF4444";
        ctx.lineWidth = 3;
        ctx.beginPath();
        ctx.moveTo(srcCx + 6, cT - 14);
        ctx.lineTo(srcCx + 6, cT + 14);
        ctx.stroke();
        ctx.strokeStyle = "#2563EB";
        ctx.lineWidth = 4;
        ctx.beginPath();
        ctx.moveTo(srcCx - 6, cT - 8);
        ctx.lineTo(srcCx - 6, cT + 8);
        ctx.stroke();
        ctx.fillStyle = "#DC2626";
        ctx.font = "bold 11px 'JetBrains Mono', monospace";
        ctx.fillText("+", srcCx + 11, cT - 6);
        ctx.fillStyle = "#2563EB";
        ctx.fillText("−", srcCx - 18, cT - 6);
        ctx.fillStyle = "#9A3412";
        ctx.font = "bold 10.5px 'JetBrains Mono', monospace";
        ctx.fillText(`ℰ=${emf}V, r=${rInt}Ω`, srcCx - 48, cT + 20);

        // Ammeter inline on right wire
        const amY = (cT + cB) / 2;
        ctx.fillStyle = "#FFFFFF";
        ctx.strokeStyle = "#0F766E";
        ctx.lineWidth = 2;
        ctx.beginPath();
        ctx.arc(cR, amY, 13, 0, Math.PI * 2);
        ctx.fill();
        ctx.stroke();
        ctx.fillStyle = "#0F766E";
        ctx.font = "bold 11px 'JetBrains Mono', monospace";
        ctx.fillText("A", cR - 3.5, amY + 4);

        // Rheostat R_N + parallel Voltmeter (V) at bottom with dynamic sliding wiper synced with rExt
        const rheoW = 104;
        const vL = srcCx - rheoW / 2 - 12;
        const vR = srcCx + rheoW / 2 + 12;
        const vY = cB - 44;
        ctx.strokeStyle = "#0284C7";
        ctx.lineWidth = 1.5;
        ctx.beginPath();
        ctx.moveTo(vL, cB);
        ctx.lineTo(vL, vY);
        ctx.lineTo(vR, vY);
        ctx.lineTo(vR, cB);
        ctx.stroke();
        ctx.fillStyle = "#FFFFFF";
        ctx.beginPath();
        ctx.arc(srcCx, vY, 11, 0, Math.PI * 2);
        ctx.fill();
        ctx.stroke();
        ctx.fillStyle = "#0284C7";
        ctx.font = "bold 10.5px 'JetBrains Mono', monospace";
        ctx.fillText("V", srcCx - 3.5, vY + 3.5);
        ctx.fillStyle = shortCircuit ? "#FEE2E2" : "#EFF6FF";
        ctx.strokeStyle = shortCircuit ? "#DC2626" : "#2563EB";
        ctx.lineWidth = 1.8;
        ctx.fillRect(srcCx - rheoW / 2, cB - 14, rheoW, 28);
        ctx.strokeRect(srcCx - rheoW / 2, cB - 14, rheoW, 28);
        const wiperX = srcCx - rheoW / 2 + 8 + (Math.min(20, rExt) / 20) * (rheoW - 16);
        drawArrowHead(wiperX, cB - 28, wiperX, cB - 14, "#EA580C", 2.2);
        ctx.fillStyle = shortCircuit ? "#B91C1C" : "#1D4ED8";
        ctx.font = "bold 10.5px 'JetBrains Mono', monospace";
        ctx.fillText(shortCircuit ? "ĐOẢN MẠCH!" : `R_N = ${rExt.toFixed(1)}Ω`, srcCx - 38, cB + 4);

        // Digital Ammeter & Voltmeter box in center
        const midY = (cT + cB) / 2 - 4;
        ctx.fillStyle = "#0F172A";
        ctx.fillRect(srcCx - 66, midY - 24, 132, 48);
        ctx.fillStyle = "#10B981";
        ctx.font = "bold 12px 'JetBrains Mono', monospace";
        ctx.fillText(`I = ${circuitI.toFixed(2)} A`, srcCx - 54, midY - 4);
        ctx.fillStyle = "#38BDF8";
        ctx.fillText(`U_N = ${circuitUN.toFixed(2)} V`, srcCx - 54, midY + 14);

        // Bottom power & efficiency gauge bar
        const effPct = Math.round(efficiency);
        ctx.fillStyle = "#F8FAFC";
        ctx.strokeStyle = "#E2E8F0";
        ctx.lineWidth = 1;
        ctx.fillRect(cL - 6, h - 50, splitX - cL - 10, 38);
        ctx.strokeRect(cL - 6, h - 50, splitX - cL - 10, 38);
        ctx.fillStyle = "#334155";
        ctx.font = "bold 10px 'JetBrains Mono', monospace";
        ctx.fillText(`P_ng=${(emf * circuitI).toFixed(1)}W  P_N=${powerOut.toFixed(1)}W  H=${effPct}%`, cL + 2, h - 34);
        const barW = splitX - cL - 28;
        ctx.fillStyle = "#E2E8F0";
        ctx.fillRect(cL + 2, h - 24, barW, 6);
        ctx.fillStyle = shortCircuit ? "#EF4444" : "#10B981";
        ctx.fillRect(cL + 2, h - 24, (barW * Math.min(100, effPct)) / 100, 6);

        // Right Plot: Power curve P_N(R_N) for Bài 25 OR Source U_N(I) for Bài 24
        const gL = splitX + 44;
        const gR = w - 22;
        const gT = 38;
        const gB = h - 38;
        const gw = gR - gL;
        const gh = gB - gT;

        ctx.strokeStyle = "#E2E8F0";
        ctx.lineWidth = 1;
        for (let k = 1; k <= 4; k++) {
          const gx = gL + (gw * k) / 4;
          const gy = gB - (gh * k) / 4;
          ctx.beginPath();
          ctx.moveTo(gx, gT);
          ctx.lineTo(gx, gB);
          ctx.moveTo(gL, gy);
          ctx.lineTo(gR, gy);
          ctx.stroke();
        }

        ctx.strokeStyle = "#64748B";
        ctx.lineWidth = 1.6;
        ctx.beginPath();
        ctx.moveTo(gL, gT);
        ctx.lineTo(gL, gB);
        ctx.lineTo(gR, gB);
        ctx.stroke();

        if (focusTopic === "energy_power") {
          const rMaxPlot = 20;
          const pMaxPossible = Math.max(10, (emf * emf) / (4 * Math.max(0.2, rInt)));
          const yTop = pMaxPossible * 1.18;
          const toPX = (rVal: number) => gL + (rVal / rMaxPlot) * gw;
          const toPY = (pVal: number) => gB - (pVal / yTop) * gh;

          ctx.fillStyle = "#0F172A";
          ctx.font = "bold 11.5px 'Be Vietnam Pro', sans-serif";
          ctx.fillText("Công suất P_N(R_N) & Năng lượng (Bài 25)", gL, 20);

          // Curve P_N = E^2 * R / (R + r)^2
          ctx.strokeStyle = "#7C3AED";
          ctx.lineWidth = 2.4;
          ctx.beginPath();
          for (let px = 0; px <= 60; px++) {
            const rv = (px / 60) * rMaxPlot;
            const ii = emf / (rv + Math.max(0.1, rInt));
            const pv = ii * ii * rv;
            const cx = toPX(rv);
            const cy = toPY(pv);
            if (px === 0) ctx.moveTo(cx, cy);
            else ctx.lineTo(cx, cy);
          }
          ctx.stroke();

          // Optimal point R_N = r (P_max)
          const pOptX = toPX(rInt);
          const pOptY = toPY(pMaxPossible);
          ctx.setLineDash([4, 3]);
          ctx.strokeStyle = "#10B981";
          ctx.beginPath();
          ctx.moveTo(pOptX, gB);
          ctx.lineTo(pOptX, pOptY);
          ctx.stroke();
          ctx.setLineDash([]);
          ctx.fillStyle = "#059669";
          ctx.font = "bold 9.5px 'JetBrains Mono', monospace";
          ctx.fillText(`P_max=${pMaxPossible.toFixed(1)}W (R_N=r)`, Math.min(gR - 125, pOptX + 4), Math.max(gT + 14, pOptY - 6));

          // Working point
          const curX = toPX(Math.min(rMaxPlot, effectiveR));
          const curY = toPY(powerOut);
          ctx.fillStyle = "#EA580C";
          ctx.beginPath();
          ctx.arc(curX, curY, 6, 0, Math.PI * 2);
          ctx.fill();

          // Energy A & Heat Q summary box
          const energyOutJ = powerOut * timeSec;
          const totalSrcJ = emf * circuitI * timeSec;
          ctx.fillStyle = "rgba(245,243,255,0.92)";
          ctx.strokeStyle = "#C4B5FD";
          ctx.fillRect(gL + 8, gB - 46, gw - 16, 38);
          ctx.strokeRect(gL + 8, gB - 46, gw - 16, 38);
          ctx.fillStyle = "#4C1D95";
          ctx.font = "bold 10px 'JetBrains Mono', monospace";
          ctx.fillText(`t=${timeSec}s: A_N = UIt = ${energyOutJ.toFixed(0)} J`, gL + 14, gB - 28);
          ctx.fillText(`A_ng = ℰIt = ${totalSrcJ.toFixed(0)} J | H=${effPct}%`, gL + 14, gB - 13);
          ctx.fillStyle = "#475569";
          ctx.fillText("P_N(W)", gL - 36, gT + 6);
          ctx.fillText("R_N(Ω)", gR - 36, gB + 16);
        } else {
          const maxI = Math.max(5, emf / Math.max(0.2, rInt));
          const maxU = Math.max(15, emf * 1.15);
          const toGX = (iVal: number) => gL + (iVal / maxI) * gw;
          const toGY = (uVal: number) => gB - (uVal / maxU) * gh;

          ctx.fillStyle = "#0F172A";
          ctx.font = "bold 11.5px 'Be Vietnam Pro', sans-serif";
          ctx.fillText("Đặc trưng nguồn điện U_N = ℰ − I·r (Bài 24)", gL, 20);

          // Line U = E - I.r
          ctx.strokeStyle = "#2563EB";
          ctx.lineWidth = 2.4;
          ctx.beginPath();
          ctx.moveTo(toGX(0), toGY(emf));
          ctx.lineTo(toGX(emf / rInt), toGY(0));
          ctx.stroke();

          // Crosshairs for current working point
          const cpx = toGX(circuitI);
          const cpy = toGY(circuitUN);
          ctx.setLineDash([4, 4]);
          ctx.strokeStyle = "#F97316";
          ctx.lineWidth = 1.2;
          ctx.beginPath();
          ctx.moveTo(cpx, gB);
          ctx.lineTo(cpx, cpy);
          ctx.lineTo(gL, cpy);
          ctx.stroke();
          ctx.setLineDash([]);

          // Recorded experimental points
          recordedPoints.forEach((pt) => {
            ctx.fillStyle = "#10B981";
            ctx.beginPath();
            ctx.arc(toGX(pt.i), toGY(pt.u), 4.5, 0, Math.PI * 2);
            ctx.fill();
          });

          // Current point
          ctx.fillStyle = "#EA580C";
          ctx.beginPath();
          ctx.arc(cpx, cpy, 6, 0, Math.PI * 2);
          ctx.fill();

          ctx.fillStyle = "#475569";
          ctx.font = "10px 'JetBrains Mono', monospace";
          ctx.fillText(`ℰ=${emf}V`, gL + 4, toGY(emf) - 6);
          ctx.fillText(`I_nm=${(emf / rInt).toFixed(1)}A`, Math.min(gR - 64, toGX(emf / rInt) - 34), gB + 15);
          ctx.fillText("U_N(V)", gL - 36, gT + 6);
        }
      } else if (mode === "practice26") {
        // SGK Hình 26.2 Circuit + Hình 26.3 Dual U(I) Comparison (Pin cũ vs Pin mới)
        const splitX = Math.max(250, w * 0.49);
        ctx.strokeStyle = "#E2E8F0";
        ctx.lineWidth = 1.4;
        ctx.beginPath();
        ctx.moveTo(splitX, 0);
        ctx.lineTo(splitX, h);
        ctx.stroke();

        const loopSpd = switchClosed ? Math.min(0.6, 0.08 + practiceI * 0.45) : 0;
        driftOffsetRef.current = (driftOffsetRef.current + dt * loopSpd) % 1;

        const cL = 32;
        const cR = splitX - 30;
        const cT = 56;
        const cB = h - 30;
        const srcCx = (cL + cR) / 2;

        // Wire rectangle
        ctx.strokeStyle = switchClosed ? "#1E293B" : "#94A3B8";
        ctx.lineWidth = 2.4;
        ctx.strokeRect(cL, cT, cR - cL, cB - cT);

        if (switchClosed) {
          for (let i = 0; i < 14; i++) {
            const pt = pointOnRectLoop(cL, cT, cR, cB, i / 14 + driftOffsetRef.current);
            ctx.fillStyle = cellKind === "old" ? "#EA580C" : "#10B981";
            ctx.beginPath();
            ctx.arc(pt.x, pt.y, 3.2, 0, Math.PI * 2);
            ctx.fill();
          }
        }

        // Source (Pin cũ / Pin mới) on left of top wire
        const cellX = cL + (cR - cL) * 0.34;
        ctx.fillStyle = cellKind === "old" ? "#FFF7ED" : "#ECFDF5";
        ctx.strokeStyle = cellKind === "old" ? "#EA580C" : "#10B981";
        ctx.lineWidth = 1.5;
        ctx.setLineDash([4, 3]);
        ctx.fillRect(cellX - 44, cT - 22, 88, 44);
        ctx.strokeRect(cellX - 44, cT - 22, 88, 44);
        ctx.setLineDash([]);
        ctx.strokeStyle = "#EF4444";
        ctx.lineWidth = 3;
        ctx.beginPath();
        ctx.moveTo(cellX + 5, cT - 12);
        ctx.lineTo(cellX + 5, cT + 12);
        ctx.stroke();
        ctx.strokeStyle = "#2563EB";
        ctx.lineWidth = 4;
        ctx.beginPath();
        ctx.moveTo(cellX - 5, cT - 7);
        ctx.lineTo(cellX - 5, cT + 7);
        ctx.stroke();
        ctx.fillStyle = "#0F172A";
        ctx.font = "bold 10px 'JetBrains Mono', monospace";
        ctx.fillText(cellKind === "old" ? "Pin cũ" : "Pin mới", cellX - 20, cT - 26);

        // Switch K on right of top wire
        const swX = cL + (cR - cL) * 0.74;
        ctx.fillStyle = "#FFFFFF";
        ctx.fillRect(swX - 18, cT - 12, 36, 24);
        ctx.fillStyle = "#0F172A";
        ctx.beginPath();
        ctx.arc(swX - 14, cT, 3.5, 0, Math.PI * 2);
        ctx.arc(swX + 14, cT, 3.5, 0, Math.PI * 2);
        ctx.fill();
        ctx.strokeStyle = switchClosed ? "#10B981" : "#EF4444";
        ctx.lineWidth = 3;
        ctx.beginPath();
        ctx.moveTo(swX - 14, cT);
        ctx.lineTo(swX + 12, switchClosed ? cT : cT - 16);
        ctx.stroke();
        ctx.fillStyle = switchClosed ? "#047857" : "#DC2626";
        ctx.font = "bold 10px 'JetBrains Mono', monospace";
        ctx.fillText(switchClosed ? "K đóng" : "K mở", swX - 16, cT - 22);

        // Protective resistor R0 on right vertical wire
        const r0Y = (cT + cB) * 0.38;
        ctx.fillStyle = "#FEF3C7";
        ctx.strokeStyle = "#D97706";
        ctx.lineWidth = 1.6;
        ctx.fillRect(cR - 11, r0Y - 18, 22, 36);
        ctx.strokeRect(cR - 11, r0Y - 18, 22, 36);
        ctx.fillStyle = "#92400E";
        ctx.font = "bold 9.5px 'JetBrains Mono', monospace";
        ctx.fillText("R₀", cR - 7, r0Y + 3);

        // Ammeter on right lower wire
        const amY = (cT + cB) * 0.72;
        ctx.fillStyle = "#FFFFFF";
        ctx.strokeStyle = "#0F766E";
        ctx.lineWidth = 2;
        ctx.beginPath();
        ctx.arc(cR, amY, 12, 0, Math.PI * 2);
        ctx.fill();
        ctx.stroke();
        ctx.fillStyle = "#0F766E";
        ctx.font = "bold 10.5px 'JetBrains Mono', monospace";
        ctx.fillText("A", cR - 3.5, amY + 4);

        // Voltmeter parallel across source poles + Rheostat R on bottom wire
        const vY = cB - 46;
        ctx.strokeStyle = "#0284C7";
        ctx.lineWidth = 1.4;
        ctx.beginPath();
        ctx.moveTo(cellX - 44, cT);
        ctx.lineTo(cellX - 44, vY);
        ctx.lineTo(cellX + 44, vY);
        ctx.lineTo(cellX + 44, cT);
        ctx.stroke();
        ctx.fillStyle = "#FFFFFF";
        ctx.beginPath();
        ctx.arc(cellX, vY, 11, 0, Math.PI * 2);
        ctx.fill();
        ctx.stroke();
        ctx.fillStyle = "#0284C7";
        ctx.font = "bold 10px 'JetBrains Mono', monospace";
        ctx.fillText("V", cellX - 3.5, vY + 3.5);

        const rheoW = 96;
        ctx.fillStyle = "#EFF6FF";
        ctx.strokeStyle = "#2563EB";
        ctx.lineWidth = 1.8;
        ctx.fillRect(srcCx - rheoW / 2, cB - 13, rheoW, 26);
        ctx.strokeRect(srcCx - rheoW / 2, cB - 13, rheoW, 26);
        const wX = srcCx - rheoW / 2 + 6 + (rheostatR / 100) * (rheoW - 12);
        drawArrowHead(wX, cB - 26, wX, cB - 13, "#EA580C", 2);
        ctx.fillStyle = "#1D4ED8";
        ctx.font = "bold 10px 'JetBrains Mono', monospace";
        ctx.fillText(`R = ${rheostatR}Ω`, srcCx - 28, cB + 4);

        // Dual Digital Meters Readout Panel
        const boxY = (cT + cB) / 2 + 12;
        ctx.fillStyle = "#0F172A";
        ctx.beginPath();
        ctx.roundRect(srcCx - 76, boxY - 22, 152, 46, 8);
        ctx.fill();
        ctx.fillStyle = switchClosed ? "#10B981" : "#94A3B8";
        ctx.font = "bold 12px 'JetBrains Mono', monospace";
        ctx.fillText(`A: I = ${practiceI.toFixed(3)} A`, srcCx - 64, boxY - 3);
        ctx.fillStyle = "#38BDF8";
        ctx.fillText(`V: U = ${practiceU.toFixed(3)} V`, srcCx - 64, boxY + 15);

        // Right Plot: U = f(I) comparing Old Cell (orange) vs New Cell (emerald)
        const gL = splitX + 46;
        const gR = w - 22;
        const gT = 40;
        const gB = h - 42;
        const gw = gR - gL;
        const gh = gB - gT;
        const maxI = 0.8;
        const maxU = Math.max(2.0, Math.ceil(Math.max(oldEmf, newEmf) * 1.25 * 2) / 2);
        const toGX = (iv: number) => gL + (iv / maxI) * gw;
        const toGY = (uv: number) => gB - (uv / maxU) * gh;

        ctx.fillStyle = "#0F172A";
        ctx.font = "bold 11.5px 'Be Vietnam Pro', sans-serif";
        ctx.fillText("Hình 26.3 · Đồ thị U(I): Pin cũ vs Pin mới", gL, 22);

        ctx.strokeStyle = "#E2E8F0";
        ctx.lineWidth = 1;
        for (let k = 1; k <= 4; k++) {
          const gx = gL + (gw * k) / 4;
          const gy = gB - (gh * k) / 4;
          ctx.beginPath();
          ctx.moveTo(gx, gT);
          ctx.lineTo(gx, gB);
          ctx.moveTo(gL, gy);
          ctx.lineTo(gR, gy);
          ctx.stroke();
          ctx.fillStyle = "#64748B";
          ctx.font = "9.5px 'JetBrains Mono', monospace";
          ctx.fillText(((maxI * k) / 4).toFixed(2), gx - 10, gB + 14);
          ctx.fillText(((maxU * k) / 4).toFixed(1), gL - 28, gy + 3);
        }
        ctx.strokeStyle = "#475569";
        ctx.lineWidth = 1.6;
        ctx.beginPath();
        ctx.moveTo(gL, gT);
        ctx.lineTo(gL, gB);
        ctx.lineTo(gR, gB);
        ctx.stroke();

        // Theoretical faint guide lines & fitted lines
        const drawRegressionOrPoints = (
          pts: PracticePoint[],
          fit: { emfFit: number; rFit: number } | null,
          color: string,
          theoEmf: number,
          theoR: number,
          label: string,
          legendRow: number
        ) => {
          const tEndI = Math.min(maxI, theoEmf / Math.max(0.05, theoR));
          const tEndU = Math.max(0, theoEmf - tEndI * theoR);
          ctx.save();
          ctx.setLineDash([4, 4]);
          ctx.strokeStyle = color + "55";
          ctx.lineWidth = 1.4;
          ctx.beginPath();
          ctx.moveTo(toGX(0), toGY(theoEmf));
          ctx.lineTo(toGX(tEndI), toGY(tEndU));
          ctx.stroke();
          ctx.restore();

          if (fit) {
            const fEndI = Math.min(maxI, fit.emfFit / Math.max(0.05, fit.rFit));
            const fEndU = Math.max(0, fit.emfFit - fEndI * fit.rFit);
            ctx.strokeStyle = color;
            ctx.lineWidth = 2.4;
            ctx.beginPath();
            ctx.moveTo(toGX(0), toGY(fit.emfFit));
            ctx.lineTo(toGX(fEndI), toGY(fEndU));
            ctx.stroke();
          }
          pts.forEach((pt) => {
            ctx.fillStyle = color;
            ctx.beginPath();
            ctx.arc(toGX(pt.i), toGY(pt.u), 4.8, 0, Math.PI * 2);
            ctx.fill();
            ctx.strokeStyle = "#FFFFFF";
            ctx.lineWidth = 1.2;
            ctx.stroke();
          });
          if (fit) {
            ctx.fillStyle = color;
            ctx.font = "bold 9.5px 'JetBrains Mono', monospace";
            ctx.fillText(
              `${label}: ℰ=${fit.emfFit.toFixed(2)}V, r=${fit.rFit.toFixed(2)}Ω`,
              gR - 172,
              gT + 14 + legendRow * 15
            );
          }
        };

        drawRegressionOrPoints(oldPts, oldFit, "#EA580C", oldEmf, oldRInt, "Pin cũ", 0);
        drawRegressionOrPoints(newPts, newFit, "#059669", newEmf, newRInt, "Pin mới", 1);

        // Current live probe dot
        if (switchClosed) {
          ctx.fillStyle = cellKind === "old" ? "#EA580C" : "#059669";
          ctx.beginPath();
          ctx.arc(toGX(practiceI), toGY(practiceU), 6.5, 0, Math.PI * 2);
          ctx.fill();
          ctx.strokeStyle = "#0F172A";
          ctx.lineWidth = 1.8;
          ctx.stroke();
        }
        ctx.fillStyle = "#475569";
        ctx.font = "10px 'JetBrains Mono', monospace";
        ctx.fillText("U(V)", gL - 28, gT - 8);
        ctx.fillText("I(A)", gR - 22, gB + 26);
      }

      animId = requestAnimationFrame(render);
    };

    animId = requestAnimationFrame(render);
    return () => cancelAnimationFrame(animId);
  }, [
    mode,
    microI,
    wireAreaMm2,
    driftSpeedMmS,
    loadType,
    probeU,
    baseR,
    ivCurrent,
    emf,
    rInt,
    rExt,
    shortCircuit,
    circuitI,
    circuitUN,
    powerOut,
    focusTopic,
    timeSec,
    recordedPoints,
    cellKind,
    switchClosed,
    rheostatR,
    oldEmf,
    oldRInt,
    newEmf,
    newRInt,
    practiceI,
    practiceU,
    oldPts,
    newPts,
    oldFit,
    newFit,
    viewDim,
    size.width,
    size.height,
  ]);

  const circuitLegend = useMemo<{ formula: string; items: LegendItem[] }>(() => {
    if (mode === "micro") {
      return {
        formula: "I = S · n · v_trôi · e",
        items: [
          { symbol: "Ion Cu⁺", name: "Nút mạng tinh thể đồng (Cam/Đỏ)", role: "Dao động nhiệt tại chỗ quanh vị trí cân bằng, va chạm với electron gây ra điện trở kim loại.", colorClass: "bg-orange-500 text-white border-orange-500" },
          { symbol: "e⁻ trôi", name: "Electron tự do dẫn điện (Xanh)", role: "Dịch chuyển có hướng từ cực âm (−) sang cực dương (+) ngược chiều điện trường E với vận tốc trôi v_trôi.", colorClass: "bg-blue-600 text-white border-blue-600" },
          { symbol: "E⃗, I", name: "Điện trường & Chiều dòng điện quy ước", role: "Luôn hướng từ cực dương (+) sang cực âm (−). Tăng I làm tốc độ trôi của electron tăng tỉ lệ thuận.", colorClass: "bg-amber-500 text-white border-amber-500" },
          { symbol: "S (mm²)", name: "Tiết diện dây dẫn", role: "Cùng một dòng điện I, dây dẫn càng lớn (S tăng) thì electron trôi chậm hơn (v_trôi giảm).", colorClass: "bg-slate-800 text-white border-slate-800" },
        ],
      };
    }
    if (mode === "iv_curve") {
      return {
        formula: "I = U / R_tđ(U)",
        items: [
          { symbol: "U (V)", name: "Hiệu điện thế đặt vào tải", role: "Tạo chênh lệch điện thế giữa hai đầu linh kiện để đẩy dòng điện chạy qua.", colorClass: "bg-orange-500 text-white border-orange-500" },
          { symbol: "I (A)", name: "Cường độ dòng điện (Ampe kế A)", role: "Tốc độ các hạt điện tích chạy trên vòng dây mạch kín và độ sáng bóng đèn tỉ lệ với I.", colorClass: "bg-emerald-600 text-white border-emerald-600" },
          { symbol: "Đường I(U)", name: "Đường đặc trưng Vôn–Ampe", role: "Điện trở chuẩn: thẳng tuyến tính; Đèn sợi đốt: cong thoải do R tăng khi nóng; NTC: cong dốc lên do R giảm khi nóng.", colorClass: "bg-blue-600 text-white border-blue-600" },
          { symbol: "(U, I)", name: "Điểm làm việc tức thời (Chấm cam)", role: "Hiển thị giao điểm tức thời giữa giá trị áp đặt vào và dòng điện đo được trên đồ thị.", colorClass: "bg-slate-800 text-white border-slate-800" },
        ],
      };
    }
    if (mode === "practice26") {
      return {
        formula: "U = ℰ − I·r  ·  U₀ = ℰ  ·  r = (U_M − U_N) / (I_N − I_M)",
        items: [
          { symbol: "K (Đóng/Mở)", name: "Công tắc điện K & R₀ bảo vệ", role: "Chỉ đóng khoá K khi đọc số chỉ (I, U), ngắt khoá K ngay sau khi đo để pin không bị nóng làm sai số r.", colorClass: "bg-slate-800 text-white border-slate-800" },
          { symbol: "Pin cũ (Cam)", name: "Pin đã qua sử dụng", role: "Điện trở trong r lớn nên đường thẳng U(I) dốc gắt xuống nhiều hơn rõ rệt khi I tăng.", colorClass: "bg-orange-500 text-white border-orange-500" },
          { symbol: "Pin mới (Xanh)", name: "Pin mới chưa sử dụng", role: "Suất điện động ℰ ổn định và điện trở trong r rất nhỏ nên đồ thị U(I) gần như thoải ngang.", colorClass: "bg-emerald-600 text-white border-emerald-600" },
          { symbol: "U₀ & Độ dốc", name: "Giao điểm trục tung & Độ dốc −r", role: "Kéo dài đường thẳng U(I) cắt trục tung tại I = 0 cho ngay U₀ = ℰ; độ dốc |ΔU/ΔI| chính là điện trở trong r.", colorClass: "bg-blue-600 text-white border-blue-600" },
        ],
      };
    }
    return {
      formula: "I = ℰ/(R_N + r) · U_N = ℰ − I·r · H = R_N/(R_N + r)",
      items: [
        { symbol: "ℰ (V), r (Ω)", name: "Suất điện động & Điện trở trong nguồn", role: "Pin/nguồn có cực (+) đỏ, (−) xanh: ℰ cấp năng lượng cho mạch, còn r gây sụt thế bên trong nguồn (I·r).", colorClass: "bg-orange-500 text-white border-orange-500" },
        { symbol: "R_N (Ω)", name: "Biến trở mạch ngoài & Con chạy", role: "Kéo con chạy thay đổi R_N làm biến thiên I, U_N và độ sáng bóng đèn; khi R_N = 0 xảy ra đoản mạch cực nguy hiểm!", colorClass: "bg-blue-600 text-white border-blue-600" },
        { symbol: "A, V", name: "Ampe kế nối tiếp & Vôn kế song song", role: "Ampe kế đo dòng toàn mạch I; Vôn kế mắc song song R_N đo hiệu điện thế mạch ngoài U_N.", colorClass: "bg-emerald-600 text-white border-emerald-600" },
        { symbol: "P_N, H (%)", name: "Công suất tiêu thụ & Hiệu suất nguồn", role: "P_N cực đại khi R_N = r; còn hiệu suất nguồn H = U_N/ℰ tăng dần khi R_N lớn hơn nhiều so với r.", colorClass: "bg-slate-800 text-white border-slate-800" },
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
                { id: "source" as CircuitMode, label: "Nguồn điện & Ohm" },
                { id: "practice26" as CircuitMode, label: "Thực hành Bài 26 (Đo ℰ, r)" },
                { id: "iv_curve" as CircuitMode, label: "Đặc tuyến I–U (Bài 23)" },
                { id: "micro" as CircuitMode, label: "Dòng electron (I=Snve)" },
              ].map((tb) => (
                <button
                  key={tb.id}
                  type="button"
                  onClick={() => setMode(tb.id)}
                  className={`px-2.5 py-1 rounded-lg text-[11px] font-semibold border transition-colors ${mode === tb.id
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
                  className={`inline-flex items-center gap-1 px-2 py-0.5 rounded-md text-[11px] font-bold transition-colors ${viewDim === "2d" ? "bg-slate-900 text-white" : "text-slate-600 hover:bg-slate-100"
                    }`}
                >
                  <Layers className="w-3 h-3" />
                  2D Phân tích
                </button>
                <button
                  type="button"
                  onClick={() => setViewDim("3d")}
                  className={`inline-flex items-center gap-1 px-2 py-0.5 rounded-md text-[11px] font-bold transition-colors ${viewDim === "3d" ? "bg-blue-600 text-white" : "text-slate-600 hover:bg-slate-100"
                    }`}
                >
                  <Box className="w-3 h-3" />
                  3D Trực quan
                </button>
              </div>
              {mode === "practice26" && (
                <div className="flex items-center gap-1.5 flex-wrap">
                  <button
                    type="button"
                    onClick={() => setSwitchClosed((s) => !s)}
                    className={`px-2.5 py-1 rounded-lg text-[11px] font-bold border ${
                      switchClosed
                        ? "bg-emerald-600 text-white border-emerald-600"
                        : "bg-red-50 text-red-700 border-red-200"
                    }`}
                  >
                    {switchClosed ? "Khoá K: ĐANG ĐÓNG" : "Khoá K: ĐANG MỞ"}
                  </button>
                  <button
                    type="button"
                    disabled={!switchClosed}
                    onClick={() => {
                      const pt = { rTotal: pTotalExt, i: practiceI, u: practiceU };
                      if (cellKind === "old") setOldPts((prev) => [...prev.slice(-6), pt]);
                      else setNewPts((prev) => [...prev.slice(-6), pt]);
                    }}
                    className="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg bg-blue-600 hover:bg-blue-700 disabled:opacity-40 text-white text-[11px] font-semibold"
                  >
                    <Plus className="w-3 h-3" />
                    Ghi ({cellKind === "old" ? `Pin cũ: ${oldPts.length}` : `Pin mới: ${newPts.length}`})
                  </button>
                  <button
                    type="button"
                    onClick={() => {
                      const sampleRs = [100, 30, 15, 7, 3];
                      setOldPts(
                        sampleRs.map((rVal) => {
                          const rt = rVal + rProtect;
                          const ii = oldEmf / (rt + oldRInt);
                          return { rTotal: rt, i: ii, u: oldEmf - ii * oldRInt };
                        })
                      );
                      setNewPts(
                        sampleRs.map((rVal) => {
                          const rt = rVal + rProtect;
                          const ii = newEmf / (rt + newRInt);
                          return { rTotal: rt, i: ii, u: newEmf - ii * newRInt };
                        })
                      );
                    }}
                    className="px-2.5 py-1 rounded-lg bg-amber-50 hover:bg-amber-100 text-amber-800 border border-amber-200 text-[11px] font-bold"
                  >
                    Mẫu chuẩn (5 điểm)
                  </button>
                  {(oldPts.length > 0 || newPts.length > 0) && (
                    <button
                      type="button"
                      onClick={() => {
                        setOldPts([]);
                        setNewPts([]);
                      }}
                      title="Xoá bảng 26.1"
                      className="p-1.5 rounded-lg border border-slate-200 bg-white text-slate-600 hover:bg-slate-100"
                    >
                      <RotateCcw className="w-3 h-3" />
                    </button>
                  )}
                </div>
              )}
              {mode === "source" && (
                <div className="flex items-center gap-1.5 flex-wrap">
                  <button
                    type="button"
                    onClick={() => setSwitchClosed((s) => !s)}
                    className={`px-2.5 py-1 rounded-lg text-[11px] font-bold border ${
                      switchClosed
                        ? "bg-emerald-600 text-white border-emerald-600"
                        : "bg-red-50 text-red-700 border-red-200"
                    }`}
                  >
                    {switchClosed ? "Khoá K: ĐANG ĐÓNG" : "Khoá K: ĐANG MỞ"}
                  </button>
                  <button
                    type="button"
                    onClick={() =>
                      setRecordedPoints((prev) => [...prev.slice(-7), { r: rExt, i: circuitI, u: circuitUN }])
                    }
                    className="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg bg-emerald-600 hover:bg-emerald-700 text-white text-[11px] font-semibold"
                  >
                    <Plus className="w-3 h-3" />
                    Ghi điểm đo ({recordedPoints.length})
                  </button>
                  <button
                    type="button"
                    onClick={() => setShortCircuit((s) => !s)}
                    className={`inline-flex items-center gap-1 px-2.5 py-1 rounded-lg border text-[11px] font-semibold ${shortCircuit ? "bg-red-600 text-white border-red-600" : "bg-red-50 text-red-700 border-red-200"
                      }`}
                  >
                    <AlertTriangle className="w-3 h-3" />
                    {shortCircuit ? "Tắt đoản mạch" : "Break-it: Đoản mạch"}
                  </button>
                  {recordedPoints.length > 0 && (
                    <button
                      type="button"
                      onClick={() => setRecordedPoints([])}
                      className="p-1.5 rounded-lg border border-slate-200 bg-white text-slate-600 hover:bg-slate-100"
                    >
                      <RotateCcw className="w-3 h-3" />
                    </button>
                  )}
                </div>
              )}
            </div>
          </div>

          <div className="text-[11px] font-mono-num text-slate-600">
            {mode === "practice26" && (
              <span>
                Đang đo: <strong className={cellKind === "old" ? "text-orange-600" : "text-emerald-700"}>{cellKind === "old" ? "Pin cũ" : "Pin mới"}</strong> · R_biến trở ={" "}
                <strong>{rheostatR} Ω</strong> (+ R₀={rProtect}Ω) · A: <strong className="text-emerald-700">{practiceI.toFixed(3)} A</strong> · V:{" "}
                <strong className="text-blue-700">{practiceU.toFixed(3)} V</strong>
              </span>
            )}
            {mode === "source" && (
              <span>
                I = ℰ/(R_N+r) = <strong className="text-emerald-700">{circuitI.toFixed(2)} A</strong> · U_N ={" "}
                <strong className="text-blue-700">{circuitUN.toFixed(2)} V</strong> · P_N ={" "}
                <strong className="text-violet-700">{powerOut.toFixed(1)} W</strong> · A_N({timeSec}s) ={" "}
                <strong className="text-orange-600">{(powerOut * timeSec).toFixed(0)} J</strong> · H ={" "}
                {efficiency.toFixed(0)}%
              </span>
            )}
            {mode === "iv_curve" && (
              <span>
                U = {probeU.toFixed(1)} V · I = <strong className="text-blue-700">{ivCurrent.toFixed(2)} A</strong> · R_tức thời ={" "}
                {(probeU / Math.max(0.01, ivCurrent)).toFixed(1)} Ω
              </span>
            )}
            {mode === "micro" && (
              <span>
                n(Cu) = 8,5·10²⁸ m⁻³ · S = {wireAreaMm2.toFixed(1)} mm² · v_trôi ={" "}
                <strong className="text-blue-700">{driftSpeedMmS.toFixed(3)} mm/s</strong> · q(1 phút) = {(microI * 60).toFixed(0)} C
              </span>
            )}
          </div>
        </div>
      }
      strip={
        <div className="px-3.5 py-2 bg-blue-50/80 border-b border-blue-200 text-xs text-blue-950 font-medium shrink-0">
          {mode === "practice26" &&
            (switchClosed
              ? `Đang đóng khoá K với ${cellKind === "old" ? "Pin cũ" : "Pin mới"}: Giảm biến trở R từ 100 Ω xuống nhỏ dần rồi bấm Ghi điểm để dựng đồ thị U(I). Ngắt khoá K sau mỗi lần đọc để tránh sai số do pin nóng!`
              : `Khoá K ĐANG MỞ (I = 0 A): Vôn kế V chỉ trực tiếp suất điện động hở mạch U ≈ ℰ = ${pEmf.toFixed(2)} V. Đóng khoá K để tiến hành đo các cặp (I, U).`)}
          {mode === "micro" &&
            `Bản chất dòng điện trong kim loại: Điện trường E⃗ tạo lực điện F⃗ = eE⃗ và gia tốc a⃗ đẩy electron tự do dịch chuyển có hướng (v_trôi = ${driftSpeedMmS.toFixed(
              3
            )} mm/s) ngược chiều dòng điện quy ước I.`}
          {mode === "iv_curve" &&
            (loadType === "resistor"
              ? "Điện trở thuần ở nhiệt độ không đổi: R không đổi nên I tỷ lệ thuận bậc nhất với U (đường thẳng qua gốc O)."
              : loadType === "bulb"
                ? "Đèn sợi đốt: Khi U tăng, dây tóc nóng lên mạnh làm điện trở R tăng → đường I(U) cong dần xuống (không tuân theo Ohm tuyến tính)."
                : "Nhiệt điện trở NTC: Khi nóng lên, mật độ hạt tải điện tăng làm R giảm mạnh → đường I(U) uốn vọt lên nhanh.")}
          {mode === "source" &&
            (!switchClosed
              ? `Khoá K ĐANG MỞ (I = 0 A): Mạch ngoài hở nên vôn kế V đo trực tiếp suất điện động nguồn U_N = ℰ = ${emf.toFixed(
                2
              )} V.`
              : shortCircuit
                ? `⚠ ĐOẢN MẠCH (R_N ≈ 0): Dòng điện tăng vọt tới I_max = E/r = ${circuitI.toFixed(
                  1
                )} A, toàn bộ năng lượng đốt nóng bên trong nguồn gây nguy hiểm cháy nổ!`
                : `Định luật Ôm toàn mạch: Dòng điện I = ${circuitI.toFixed(2)} A tạo độ sụt thế trong Ir = ${(
                  circuitI * rInt
                ).toFixed(2)} V nên hiệu điện thế mạch ngoài U_N = E − Ir = ${circuitUN.toFixed(2)} V.${Math.abs(rExt - rInt) < 0.25 ? " Đạt CÔNG SUẤT MẠCH NGOÀI CỰC ĐẠI (R_N = r)!" : ""
                }`)}
        </div>
      }
      viewport={
        <div className="relative flex-1 min-h-0 flex flex-col p-1.5 bg-slate-100/50 overflow-hidden">
          <div ref={wrapRef} className="relative flex-1 rounded-xl overflow-hidden bg-white border border-slate-200">
            {viewDim === "2d" ? (
              <canvas ref={canvasRef} className="absolute inset-0 w-full h-full block touch-none" />
            ) : (
              <div className="absolute inset-0">
                <Physics3DViewport
                  params={{
                    scene: "circuit",
                    circuitMode: mode === "practice26" ? "source" : mode,
                    microI,
                    wireAreaMm2,
                    emf: mode === "practice26" ? pEmf : emf,
                    rInt: mode === "practice26" ? pRInt : rInt,
                    rExt: mode === "practice26" ? pTotalExt : rExt,
                    shortCircuit: mode === "practice26" ? false : shortCircuit,
                    switchOpen: (mode === "practice26" || mode === "source") ? !switchClosed : false,
                    loadPowerRatio:
                      mode === "practice26"
                        ? (practiceU * practiceI) / Math.max(0.05, (pEmf * pEmf) / (4 * Math.max(0.2, pRInt)))
                        : powerOut / Math.max(1, (emf * emf) / (4 * Math.max(0.2, rInt))),
                  }}
                  hudText={
                    mode === "micro"
                      ? `Mạng tinh thể đồng 3D (ion Cu⁺ màu cam) & Electron tự do trôi (xanh): v_trôi = ${driftSpeedMmS.toFixed(3)} mm/s`
                      : mode === "practice26"
                        ? `Đo Pin 3D (${cellKind === "old" ? "Pin cũ" : "Pin mới"}): ℰ=${pEmf.toFixed(2)}V, r=${pRInt.toFixed(2)}Ω, R_N=${pTotalExt.toFixed(1)}Ω | Khóa K: ${switchClosed ? "ĐÓNG" : "MỞ (I=0)"} | I=${practiceI.toFixed(2)}A, U_N=${practiceU.toFixed(2)}V`
                        : `Bàn mạch điện 3D: Nguồn ℰ=${emf}V, r=${rInt}Ω, Biến trở R_N=${rExt}Ω | I=${circuitI.toFixed(2)}A, U_N=${circuitUN.toFixed(2)}V`
                  }
                />
              </div>
            )}
          </div>
        </div>
      }
      controls={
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
                  onClick={() => setCellKind(ck.id)}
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
                onChange={(e) => setRheostatR(Number(e.target.value))}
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
                onChange={(e) =>
                  cellKind === "old" ? setOldEmf(Number(e.target.value)) : setNewEmf(Number(e.target.value))
                }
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
                onChange={(e) =>
                  cellKind === "old" ? setOldRInt(Number(e.target.value)) : setNewRInt(Number(e.target.value))
                }
                className="w-full accent-orange-500"
              />
            </label>
          </>
        )}
        {mode === "source" && (
          <>
            <label className="block space-y-1">
              <div className="flex justify-between text-[11px] font-mono-num"><span>Suất điện động E</span><span className="font-bold text-orange-600">{emf} V</span></div>
              <input type="range" min={3} max={24} step={1} value={emf} onChange={(e) => setEmf(Number(e.target.value))} className="w-full accent-orange-500" />
            </label>
            <label className="block space-y-1">
              <div className="flex justify-between text-[11px] font-mono-num"><span>Điện trở trong r</span><span className="font-bold text-orange-600">{rInt.toFixed(1)} Ω</span></div>
              <input type="range" min={0.5} max={5} step={0.5} value={rInt} onChange={(e) => setRInt(Number(e.target.value))} className="w-full accent-orange-500" />
            </label>
            <label className={`block space-y-1 ${focusTopic === "energy_power" ? "" : "sm:col-span-2"}`}>
              <div className="flex justify-between text-[11px] font-mono-num"><span>Biến trở mạch ngoài R_N</span><span className="font-bold text-blue-600">{rExt.toFixed(1)} Ω</span></div>
              <input type="range" min={0.5} max={20} step={0.5} value={rExt} disabled={shortCircuit} onChange={(e) => setRExt(Number(e.target.value))} className="w-full accent-blue-600 disabled:opacity-40" />
            </label>
            {focusTopic === "energy_power" && (
              <label className="block space-y-1">
                <div className="flex justify-between text-[11px] font-mono-num"><span>Thời gian t (Bài 25)</span><span className="font-bold text-violet-700">{timeSec} s</span></div>
                <input type="range" min={10} max={600} step={10} value={timeSec} onChange={(e) => setTimeSec(Number(e.target.value))} className="w-full accent-violet-600" />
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
                  onClick={() => setLoadType(lt.id)}
                  className={`flex-1 py-1 rounded-lg text-[10px] font-semibold ${loadType === lt.id ? "bg-orange-500 text-white" : "text-slate-600"
                    }`}
                >
                  {lt.lbl}
                </button>
              ))}
            </div>
            <label className="block space-y-1">
              <div className="flex justify-between text-[11px] font-mono-num"><span>Hiệu điện thế U</span><span className="font-bold text-orange-600">{probeU.toFixed(1)} V</span></div>
              <input type="range" min={0.5} max={12} step={0.5} value={probeU} onChange={(e) => setProbeU(Number(e.target.value))} className="w-full accent-orange-500" />
            </label>
            <label className="block space-y-1">
              <div className="flex justify-between text-[11px] font-mono-num"><span>R₀ ban đầu</span><span className="font-bold text-blue-600">{baseR} Ω</span></div>
              <input type="range" min={2} max={20} step={2} value={baseR} onChange={(e) => setBaseR(Number(e.target.value))} className="w-full accent-blue-600" />
            </label>
          </>
        )}

        {mode === "micro" && (
          <>
            <label className="block space-y-1 col-span-1 sm:col-span-2">
              <div className="flex justify-between text-[11px] font-mono-num"><span>Cường độ dòng điện I</span><span className="font-bold text-orange-600">{microI.toFixed(1)} A</span></div>
              <input type="range" min={0.5} max={10} step={0.5} value={microI} onChange={(e) => setMicroI(Number(e.target.value))} className="w-full accent-orange-500" />
            </label>
            <label className="block space-y-1 col-span-1 sm:col-span-2">
              <div className="flex justify-between text-[11px] font-mono-num"><span>Tiết diện dây đồng S</span><span className="font-bold text-blue-600">{wireAreaMm2.toFixed(1)} mm²</span></div>
              <input type="range" min={0.4} max={4.0} step={0.2} value={wireAreaMm2} onChange={(e) => setWireAreaMm2(Number(e.target.value))} className="w-full accent-blue-600" />
            </label>
          </>
        )}
      </div>
      }
      extra={
        <>
          {mode === "practice26" && (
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
          )}

          <SimulationLegend
            title="Chú thích đại lượng, màu sắc & vai trò (Dòng điện & Mạch điện)"
            formula={circuitLegend.formula}
            items={circuitLegend.items}
          />
        </>
      }
    />
  );
};

