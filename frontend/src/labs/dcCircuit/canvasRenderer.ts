import { evalIV } from "./constants";
import type { CircuitMode, LinearFit, LoadType, PracticePoint, RecordedPoint } from "./constants";

export interface DcCircuitRenderParams {
  w: number;
  h: number;
  dt: number;
  now: number;
  driftOffsetRef: { current: number };
  mode: CircuitMode;
  wireAreaMm2: number;
  driftSpeedMmS: number;
  loadType: LoadType;
  probeU: number;
  baseR: number;
  ivCurrent: number;
  emf: number;
  rInt: number;
  rExt: number;
  effectiveR: number;
  shortCircuit: boolean;
  circuitI: number;
  circuitUN: number;
  powerOut: number;
  efficiency: number;
  focusTopic: string;
  timeSec: number;
  recordedPoints: RecordedPoint[];
  cellKind: "old" | "new";
  switchClosed: boolean;
  rheostatR: number;
  oldEmf: number;
  oldRInt: number;
  newEmf: number;
  newRInt: number;
  practiceI: number;
  practiceU: number;
  oldPts: PracticePoint[];
  newPts: PracticePoint[];
  oldFit: LinearFit | null;
  newFit: LinearFit | null;
}

function drawArrowHead(
  ctx: CanvasRenderingContext2D,
  x1: number,
  y1: number,
  x2: number,
  y2: number,
  color: string,
  lw = 2.4
): void {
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
}

function pointOnRectLoop(l: number, t: number, r: number, b: number, uRaw: number) {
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
}

function renderMicroWire(ctx: CanvasRenderingContext2D, p: DcCircuitRenderParams): void {
  const { w, h, dt, now, driftOffsetRef, driftSpeedMmS, wireAreaMm2 } = p;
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
    ctx.strokeStyle = "rgba(37, 99, 235, 0.28)";
    ctx.lineWidth = 1.6;
    ctx.beginPath();
    ctx.moveTo(ex + 5, ey);
    ctx.lineTo(Math.min(tubeR - 6, ex + 17), ey);
    ctx.stroke();

    ctx.fillStyle = "#4854df";
    ctx.beginPath();
    ctx.arc(ex, ey, 6, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = "#FFFFFF";
    ctx.font = "bold 9px 'JetBrains Mono', monospace";
    ctx.fillText("−", ex - 2.6, ey + 3);
  }

  ctx.fillStyle = "#1b294f";
  ctx.font = "bold 11.5px 'Be Vietnam Pro', sans-serif";
  ctx.fillText("Chiều dòng điện quy ước", tubeL, tubeT - 12);
  drawArrowHead(ctx, tubeL + 10, tubeT - 30, tubeL + 125, tubeT - 30, "#F59E0B", 2.8);
  ctx.fillStyle = "#B45309";
  ctx.font = "bold 11px 'JetBrains Mono', monospace";
  ctx.fillText("E, I", tubeL + 134, tubeT - 26);

  drawArrowHead(ctx, tubeR - 10, tubeT + tubeH + 22, tubeR - 125, tubeT + tubeH + 22, "#DC2626", 2.8);
  ctx.fillStyle = "#DC2626";
  ctx.font = "bold 11px 'JetBrains Mono', monospace";
  ctx.fillText("Electron", tubeL, tubeT + tubeH + 26);

  ctx.fillStyle = "#4854df";
  ctx.font = "bold 11.5px 'Be Vietnam Pro', sans-serif";
  ctx.fillText(
    `Tốc độ trôi v = ${driftSpeedMmS.toFixed(3)} mm/s`,
    tubeL,
    tubeT + tubeH + 48
  );
}

function renderIvCurve(ctx: CanvasRenderingContext2D, p: DcCircuitRenderParams): void {
  const { w, h, dt, driftOffsetRef, ivCurrent, probeU, loadType, baseR } = p;
  const splitX = w < 640 ? w : w * 0.44;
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
  ctx.strokeStyle = "#20305a";
  ctx.lineWidth = 2.4;
  ctx.strokeRect(cL, cT, cR - cL, cB - cT);

  const nDots = 14;
  for (let i = 0; i < nDots; i++) {
    const pt = pointOnRectLoop(cL, cT, cR, cB, i / nDots + driftOffsetRef.current);
    ctx.fillStyle = "#F97316";
    ctx.beginPath();
    ctx.arc(pt.x, pt.y, 3.4, 0, Math.PI * 2);
    ctx.fill();
  }

  const srcCx = (cL + cR) * 0.5;
  ctx.fillStyle = "#FFF7ED";
  ctx.strokeStyle = "#EA580C";
  ctx.lineWidth = 1.6;
  ctx.fillRect(srcCx - 42, cT - 15, 84, 30);
  ctx.strokeRect(srcCx - 42, cT - 15, 84, 30);
  ctx.fillStyle = "#C2410C";
  ctx.font = "bold 11px 'JetBrains Mono', monospace";
  ctx.fillText(`U = ${probeU.toFixed(1)}V`, srcCx - 31, cT + 4);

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
    ctx.strokeStyle = loadType === "ntc" ? "#16A34A" : "#4854df";
    ctx.fillRect(srcCx - 38, loadCy - 14, 76, 28);
    ctx.strokeRect(srcCx - 38, loadCy - 14, 76, 28);
  }
  ctx.fillStyle = "#1b294f";
  ctx.font = "bold 10.5px 'JetBrains Mono', monospace";
  const loadLbl = loadType === "bulb" ? "Đèn" : loadType === "ntc" ? "NTC" : `R=${baseR}Ω`;
  ctx.fillText(loadLbl, srcCx - (loadType === "resistor" ? 22 : 12), loadCy + 4);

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

  const midY = (cT + cB) * 0.5;
  ctx.fillStyle = "#1b294f";
  ctx.fillRect(srcCx - 64, midY - 26, 128, 52);
  ctx.fillStyle = "#10B981";
  ctx.font = "bold 13px 'JetBrains Mono', monospace";
  ctx.fillText(`I = ${ivCurrent.toFixed(2)} A`, srcCx - 50, midY - 3);
  ctx.fillStyle = "#94A3B8";
  ctx.font = "10px 'JetBrains Mono', monospace";
  ctx.fillText(`R = ${ivCurrent > 0.001 ? (probeU / ivCurrent).toFixed(1) : "∞"} Ω`, srcCx - 50, midY + 15);

  if (splitX === w) ctx.translate(0, h);
  const gL = (splitX === w ? 0 : splitX) + 46;
  const gR = w - 22;
  const gT = 38;
  const gB = h - 38;
  const gw = gR - gL;
  const gh = gB - gT;
  const maxU = 12;
  const maxI = Math.max(1.5, evalIV(maxU, loadType, baseR) * 1.15);
  const toGX = (u: number) => gL + (u / maxU) * gw;
  const toGY = (iVal: number) => gB - (iVal / maxI) * gh;

  ctx.fillStyle = "#1b294f";
  ctx.font = "bold 11.5px 'Be Vietnam Pro', sans-serif";
  ctx.fillText("Đặc tuyến I(U)", gL, 20);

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

  ctx.strokeStyle = "#4854df";
  ctx.lineWidth = 2.8;
  ctx.beginPath();
  for (let k = 0; k <= 60; k++) {
    const u = (maxU * k) / 60;
    const iVal = evalIV(u, loadType, baseR);
    if (k === 0) ctx.moveTo(toGX(u), toGY(iVal));
    else ctx.lineTo(toGX(u), toGY(iVal));
  }
  ctx.stroke();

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
}

function renderSourceCircuit(ctx: CanvasRenderingContext2D, p: DcCircuitRenderParams): void {
  const {
    w,
    h,
    dt,
    driftOffsetRef,
    switchClosed,
    shortCircuit,
    circuitI,
    circuitUN,
    emf,
    rInt,
    rExt,
    effectiveR,
    powerOut,
    efficiency,
    focusTopic,
    timeSec,
    recordedPoints,
  } = p;

  const splitX = w < 640 ? w : w * 0.49;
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

  ctx.strokeStyle = switchClosed && shortCircuit ? "#DC2626" : "#20305a";
  ctx.lineWidth = 2.4;
  ctx.strokeRect(cL, cT, cR - cL, cB - cT);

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

  ctx.fillStyle = "#FFF7ED";
  ctx.strokeStyle = "#F97316";
  ctx.lineWidth = 1.5;
  ctx.fillStyle = "#ffdf80";
  ctx.strokeStyle = "#20305a";
  ctx.lineWidth = 2.5;
  ctx.beginPath();
  ctx.roundRect(srcCx - 66, cT - 24, 132, 48, 11);
  ctx.fill();
  ctx.stroke();
  ctx.setLineDash([]);

  ctx.strokeStyle = "#EF4444";
  ctx.lineWidth = 3;
  ctx.beginPath();
  ctx.moveTo(srcCx + 6, cT - 14);
  ctx.lineTo(srcCx + 6, cT + 14);
  ctx.stroke();
  ctx.strokeStyle = "#4854df";
  ctx.lineWidth = 4;
  ctx.beginPath();
  ctx.moveTo(srcCx - 6, cT - 8);
  ctx.lineTo(srcCx - 6, cT + 8);
  ctx.stroke();
  ctx.fillStyle = "#DC2626";
  ctx.font = "bold 11px 'JetBrains Mono', monospace";
  ctx.fillText("+", srcCx + 11, cT - 6);
  ctx.fillStyle = "#4854df";
  ctx.fillText("−", srcCx - 18, cT - 6);
  ctx.fillStyle = "#9A3412";
  ctx.font = "bold 10.5px 'JetBrains Mono', monospace";
  ctx.fillText(`ℰ=${emf}V, r=${rInt}Ω`, srcCx - 48, cT + 20);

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
  ctx.strokeStyle = shortCircuit ? "#DC2626" : "#4854df";
  ctx.lineWidth = 1.8;
  ctx.beginPath();
  ctx.roundRect(srcCx - rheoW / 2, cB - 14, rheoW, 28, 6);
  ctx.fill();
  ctx.stroke();
  const wiperX = srcCx - rheoW / 2 + 8 + (Math.min(20, rExt) / 20) * (rheoW - 16);
  drawArrowHead(ctx, wiperX, cB - 28, wiperX, cB - 14, "#EA580C", 2.2);
  ctx.fillStyle = shortCircuit ? "#B91C1C" : "#1D4ED8";
  ctx.font = "bold 10.5px 'JetBrains Mono', monospace";
  ctx.fillText(shortCircuit ? "ĐOẢN MẠCH!" : `R = ${rExt.toFixed(1)}Ω`, srcCx - 38, cB + 4);

  const midY = (cT + cB) / 2 - 4;
  ctx.fillStyle = "#1b294f";
  ctx.beginPath();
  ctx.roundRect(srcCx - 66, midY - 24, 132, 48, 11);
  ctx.fill();
  ctx.fillStyle = "#10B981";
  ctx.font = "bold 12px 'JetBrains Mono', monospace";
  ctx.fillText(`I = ${circuitI.toFixed(2)} A`, srcCx - 54, midY - 4);
  ctx.fillStyle = "#38BDF8";
  ctx.fillText(`U = ${circuitUN.toFixed(2)} V`, srcCx - 54, midY + 14);

  const effPct = Math.round(efficiency);
  ctx.fillStyle = "#F8FAFC";
  ctx.strokeStyle = "#E2E8F0";
  ctx.lineWidth = 1;
  ctx.fillRect(cL - 6, h - 50, splitX - cL - 10, 38);
  ctx.strokeRect(cL - 6, h - 50, splitX - cL - 10, 38);
  ctx.fillStyle = "#20305a";
  ctx.font = "bold 10px 'JetBrains Mono', monospace";
  ctx.fillText(`P nguồn=${(emf * circuitI).toFixed(1)}W  P=${powerOut.toFixed(1)}W  H=${effPct}%`, cL + 2, h - 34);
  const barW = splitX - cL - 28;
  ctx.fillStyle = "#E2E8F0";
  ctx.fillRect(cL + 2, h - 24, barW, 6);
  ctx.fillStyle = shortCircuit ? "#EF4444" : "#10B981";
  ctx.fillRect(cL + 2, h - 24, (barW * Math.min(100, effPct)) / 100, 6);

  if (splitX === w) ctx.translate(0, h);
  const gL = (splitX === w ? 0 : splitX) + 44;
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

    ctx.fillStyle = "#1b294f";
    ctx.font = "bold 11.5px 'Be Vietnam Pro', sans-serif";
    ctx.fillText("Công suất mạch ngoài", gL, 20);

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
    ctx.fillText(`Pₘₐₓ=${pMaxPossible.toFixed(1)}W (R=r)`, Math.min(gR - 125, pOptX + 4), Math.max(gT + 14, pOptY - 6));

    const curX = toPX(Math.min(rMaxPlot, effectiveR));
    const curY = toPY(powerOut);
    ctx.fillStyle = "#EA580C";
    ctx.beginPath();
    ctx.arc(curX, curY, 6, 0, Math.PI * 2);
    ctx.fill();

    const energyOutJ = powerOut * timeSec;
    const totalSrcJ = emf * circuitI * timeSec;
    ctx.fillStyle = "rgba(245,243,255,0.92)";
    ctx.strokeStyle = "#C4B5FD";
    ctx.fillRect(gL + 8, gB - 46, gw - 16, 38);
    ctx.strokeRect(gL + 8, gB - 46, gw - 16, 38);
    ctx.fillStyle = "#4C1D95";
    ctx.font = "bold 10px 'JetBrains Mono', monospace";
    ctx.fillText(`t=${timeSec}s: A = UIt = ${energyOutJ.toFixed(0)} J`, gL + 14, gB - 28);
    ctx.fillText(`A nguồn = ℰIt = ${totalSrcJ.toFixed(0)} J | H=${effPct}%`, gL + 14, gB - 13);
    ctx.fillStyle = "#475569";
    ctx.fillText("P(W)", gL - 36, gT + 6);
    ctx.fillText("R(Ω)", gR - 36, gB + 16);
  } else {
    const maxI = Math.max(5, emf / Math.max(0.2, rInt));
    const maxU = Math.max(15, emf * 1.15);
    const toGX = (iVal: number) => gL + (iVal / maxI) * gw;
    const toGY = (uVal: number) => gB - (uVal / maxU) * gh;

    ctx.fillStyle = "#1b294f";
    ctx.font = "bold 11.5px 'Be Vietnam Pro', sans-serif";
    ctx.fillText("Đặc tuyến U = ℰ − Ir", gL, 20);

    ctx.strokeStyle = "#4854df";
    ctx.lineWidth = 2.4;
    ctx.beginPath();
    ctx.moveTo(toGX(0), toGY(emf));
    ctx.lineTo(toGX(emf / rInt), toGY(0));
    ctx.stroke();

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

    recordedPoints.forEach((pt) => {
      ctx.fillStyle = "#10B981";
      ctx.beginPath();
      ctx.arc(toGX(pt.i), toGY(pt.u), 4.5, 0, Math.PI * 2);
      ctx.fill();
    });

    ctx.fillStyle = "#EA580C";
    ctx.beginPath();
    ctx.arc(cpx, cpy, 6, 0, Math.PI * 2);
    ctx.fill();

    ctx.fillStyle = "#475569";
    ctx.font = "10px 'JetBrains Mono', monospace";
    ctx.fillText(`ℰ=${emf}V`, gL + 4, toGY(emf) - 6);
    ctx.fillText(`I đoản=${(emf / rInt).toFixed(1)}A`, Math.min(gR - 64, toGX(emf / rInt) - 34), gB + 15);
    ctx.fillText("U(V)", gL - 36, gT + 6);
  }
}

function renderPractice26(ctx: CanvasRenderingContext2D, p: DcCircuitRenderParams): void {
  const {
    w,
    h,
    dt,
    driftOffsetRef,
    switchClosed,
    practiceI,
    practiceU,
    cellKind,
    rheostatR,
    oldEmf,
    oldRInt,
    newEmf,
    newRInt,
    oldPts,
    newPts,
    oldFit,
    newFit,
  } = p;

  const splitX = w < 640 ? w : w * 0.49;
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
  ctx.strokeStyle = "#4854df";
  ctx.lineWidth = 4;
  ctx.beginPath();
  ctx.moveTo(cellX - 5, cT - 7);
  ctx.lineTo(cellX - 5, cT + 7);
  ctx.stroke();
  ctx.fillStyle = "#1b294f";
  ctx.font = "bold 10px 'JetBrains Mono', monospace";
  ctx.fillText(cellKind === "old" ? "Pin cũ" : "Pin mới", cellX - 20, cT - 26);

  const swX = cL + (cR - cL) * 0.74;
  ctx.fillStyle = "#FFFFFF";
  ctx.fillRect(swX - 18, cT - 12, 36, 24);
  ctx.fillStyle = "#1b294f";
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

  const r0Y = (cT + cB) * 0.38;
  ctx.fillStyle = "#FEF3C7";
  ctx.strokeStyle = "#D97706";
  ctx.lineWidth = 1.6;
  ctx.fillRect(cR - 11, r0Y - 18, 22, 36);
  ctx.strokeRect(cR - 11, r0Y - 18, 22, 36);
  ctx.fillStyle = "#92400E";
  ctx.font = "bold 9.5px 'JetBrains Mono', monospace";
  ctx.fillText("R₀", cR - 7, r0Y + 3);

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
  ctx.strokeStyle = "#4854df";
  ctx.lineWidth = 1.8;
  ctx.fillRect(srcCx - rheoW / 2, cB - 13, rheoW, 26);
  ctx.strokeRect(srcCx - rheoW / 2, cB - 13, rheoW, 26);
  const wX = srcCx - rheoW / 2 + 6 + (rheostatR / 100) * (rheoW - 12);
  drawArrowHead(ctx, wX, cB - 26, wX, cB - 13, "#EA580C", 2);
  ctx.fillStyle = "#1D4ED8";
  ctx.font = "bold 10px 'JetBrains Mono', monospace";
  ctx.fillText(`R = ${rheostatR}Ω`, srcCx - 28, cB + 4);

  const boxY = (cT + cB) / 2 + 12;
  ctx.fillStyle = "#1b294f";
  ctx.beginPath();
  ctx.roundRect(srcCx - 76, boxY - 22, 152, 46, 8);
  ctx.fill();
  ctx.fillStyle = switchClosed ? "#10B981" : "#94A3B8";
  ctx.font = "bold 12px 'JetBrains Mono', monospace";
  ctx.fillText(`A: I = ${practiceI.toFixed(3)} A`, srcCx - 64, boxY - 3);
  ctx.fillStyle = "#38BDF8";
  ctx.fillText(`V: U = ${practiceU.toFixed(3)} V`, srcCx - 64, boxY + 15);

  if (splitX === w) ctx.translate(0, h);
  const gL = (splitX === w ? 0 : splitX) + 46;
  const gR = w - 22;
  const gT = 40;
  const gB = h - 42;
  const gw = gR - gL;
  const gh = gB - gT;
  const maxI = 0.8;
  const maxU = Math.max(2.0, Math.ceil(Math.max(oldEmf, newEmf) * 1.25 * 2) / 2);
  const toGX = (iv: number) => gL + (iv / maxI) * gw;
  const toGY = (uv: number) => gB - (uv / maxU) * gh;

  ctx.fillStyle = "#1b294f";
  ctx.font = "bold 11.5px 'Be Vietnam Pro', sans-serif";
  ctx.fillText("U(I) · Pin cũ và pin mới", gL, 22);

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

  const drawRegressionOrPoints = (
    pts: PracticePoint[],
    fit: LinearFit | null,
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

  if (switchClosed) {
    ctx.fillStyle = cellKind === "old" ? "#EA580C" : "#059669";
    ctx.beginPath();
    ctx.arc(toGX(practiceI), toGY(practiceU), 6.5, 0, Math.PI * 2);
    ctx.fill();
    ctx.strokeStyle = "#1b294f";
    ctx.lineWidth = 1.8;
    ctx.stroke();
  }
  ctx.fillStyle = "#475569";
  ctx.font = "10px 'JetBrains Mono', monospace";
  ctx.fillText("U(V)", gL - 28, gT - 8);
  ctx.fillText("I(A)", gR - 22, gB + 26);
}

export function renderDcCircuitFrame(ctx: CanvasRenderingContext2D, p: DcCircuitRenderParams): void {
  const { w, h, mode } = p;
  ctx.clearRect(0, 0, w, h);
  ctx.fillStyle = "#f6f9ff";
  ctx.fillRect(0, 0, w, h);

  // Subtle engineering grid
  ctx.strokeStyle = "#e6edfa";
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

  ctx.save();
  if (mode !== "micro" && w < 640) {
    p = { ...p, h:h / 2 };
    ctx.fillStyle = "#cdd9ef";
    ctx.fillRect(0, h/2, w, 1);
  }
  if (mode === "micro") {
    renderMicroWire(ctx, p);
  } else if (mode === "iv_curve") {
    renderIvCurve(ctx, p);
  } else if (mode === "source") {
    renderSourceCircuit(ctx, p);
  } else if (mode === "practice26") {
    renderPractice26(ctx, p);
  }
  ctx.restore();
}