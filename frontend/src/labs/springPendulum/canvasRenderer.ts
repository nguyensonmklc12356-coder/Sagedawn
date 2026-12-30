import { drawHorizontal, drawVertical } from "./springBench";
import type { ApparatusType, InstantKinematics, OscillatorSample, ViewFocus } from "./constants";

export interface SpringRenderParams {
  w: number;
  h: number;
  viewFocus: ViewFocus;
  apparatus: ApparatusType;
  k: number;
  m: number;
  amplitude: number;
  phi0Deg: number;
  dampingGamma: number;
  isDampingActive: boolean;
  isForcedResonance: boolean;
  driveFreq: number;
  f0: number;
  deltaL0: number;
  pendulumLen: number;
  pendulumAngleDeg: number;
  gravityG: number;
  showVectors: boolean;
  maxLinearAmp: number;
  kin: InstantKinematics;
  history: OscillatorSample[];
}

function drawArrow(
  ctx: CanvasRenderingContext2D,
  canvasW: number,
  canvasH: number,
  x1: number,
  y1: number,
  dx: number,
  dy: number,
  color: string,
  label: string,
  labelOffsetY = -8
): void {
  const len = Math.hypot(dx, dy);
  if (len < 6) return;
  const x2 = x1 + dx;
  const y2 = y1 + dy;
  const ang = Math.atan2(dy, dx);
  ctx.save();
  ctx.strokeStyle = color;
  ctx.fillStyle = color;
  ctx.lineWidth = 3;
  ctx.beginPath();
  ctx.moveTo(x1, y1);
  ctx.lineTo(x2, y2);
  ctx.stroke();

  ctx.beginPath();
  ctx.moveTo(x2, y2);
  ctx.lineTo(x2 - 10 * Math.cos(ang - 0.42), y2 - 10 * Math.sin(ang - 0.42));
  ctx.lineTo(x2 - 10 * Math.cos(ang + 0.42), y2 - 10 * Math.sin(ang + 0.42));
  ctx.closePath();
  ctx.fill();

  ctx.font = canvasW < 480 ? "bold 11px 'JetBrains Mono', monospace" : "bold 12px 'JetBrains Mono', monospace";
  const labelW = ctx.measureText(label).width;
  const rawTx = dx >= 0 ? x2 + 6 : x2 - labelW - 6;
  const tx = Math.max(8, Math.min(Math.max(8, canvasW - labelW - 8), rawTx));
  const rawTy = dy === 0 ? y2 + labelOffsetY : dy > 0 ? y2 + 14 : y2 - 6;
  const ty = Math.max(14, Math.min(Math.max(14, canvasH - 8), rawTy));
  ctx.fillText(label, tx, ty);
  ctx.restore();
}

function renderModel2D(ctx: CanvasRenderingContext2D, p: SpringRenderParams): void {
  const { w, h, m, apparatus, isDampingActive, pendulumLen, pendulumAngleDeg, gravityG, showVectors, maxLinearAmp, kin } = p;
  const { t, gamma, omega, phase, v, aAcc } = kin;
  const isNarrow2d = w < 480;

  if (apparatus === "pendulum") {
    const alpha0Rad = (pendulumAngleDeg * Math.PI) / 180;
    const dampAmpAngle = isDampingActive ? alpha0Rad * Math.exp(-gamma * t) : alpha0Rad;
    const alpha = dampAmpAngle * Math.cos(phase);
    const pivotX = w / 2;
    const pivotY = 32;
    const cordPx = Math.min(h - 110, Math.max(isNarrow2d ? 105 : 130, pendulumLen * (isNarrow2d ? 95 : 125)));

    // Ceiling support
    const ceilW = isNarrow2d ? 110 : 180;
    ctx.fillStyle = "#a8bafa";
    ctx.strokeStyle = "#20305a";
    ctx.lineWidth = 2.5;
    ctx.beginPath();
    ctx.roundRect(pivotX - ceilW/2, pivotY-13, ceilW, 14, 6);
    ctx.fill(); ctx.stroke();

    // Equilibrium vertical axis
    ctx.save();
    ctx.strokeStyle = "#008972";
    ctx.setLineDash([6, 4]);
    ctx.lineWidth = 1.6;
    ctx.beginPath();
    ctx.moveTo(pivotX, pivotY);
    ctx.lineTo(pivotX, pivotY + cordPx + 50);
    ctx.stroke();
    ctx.restore();
    ctx.fillStyle = "#059669";
    ctx.font = "bold 12px 'JetBrains Mono', monospace";
    ctx.fillText("O", pivotX - 5, pivotY + cordPx + 68);

    // Arc track
    ctx.save();
    ctx.strokeStyle = "#CBD5E1";
    ctx.setLineDash([4, 4]);
    ctx.lineWidth = 1.5;
    ctx.beginPath();
    ctx.arc(pivotX, pivotY, cordPx, Math.PI / 2 - alpha0Rad - 0.08, Math.PI / 2 + alpha0Rad + 0.08);
    ctx.stroke();
    ctx.restore();

    // Bob position (positive angle to the right)
    const bobX = pivotX + cordPx * Math.sin(alpha);
    const bobY = pivotY + cordPx * Math.cos(alpha);

    // String
    ctx.strokeStyle = "#1E293B";
    ctx.lineWidth = 2.6;
    ctx.beginPath();
    ctx.moveTo(pivotX, pivotY);
    ctx.lineTo(bobX, bobY);
    ctx.stroke();

    // Pivot dot
    ctx.fillStyle = "#db8218";
    ctx.beginPath();
    ctx.arc(pivotX, pivotY, 6, 0, Math.PI * 2);
    ctx.fill();

    // Angle arc label
    if (Math.abs(alpha) > 0.02) {
      ctx.strokeStyle = "#db8218";
      ctx.lineWidth = 1.8;
      ctx.beginPath();
      if (alpha > 0) {
        ctx.arc(pivotX, pivotY, 44, Math.PI / 2 - alpha, Math.PI / 2);
      } else {
        ctx.arc(pivotX, pivotY, 44, Math.PI / 2, Math.PI / 2 - alpha);
      }
      ctx.stroke();
      ctx.fillStyle = "#EA580C";
      ctx.font = "bold 12px 'JetBrains Mono', monospace";
      ctx.fillText(`α = ${((alpha * 180) / Math.PI).toFixed(1)}°`, pivotX + (alpha > 0 ? 18 : -78), pivotY + 62);
    }

    // Bob
    const bobR = Math.min(24, Math.max(16, 14 + m * 5));
    ctx.fillStyle = "#ffca40";
    ctx.beginPath();
    ctx.arc(bobX, bobY, bobR, 0, Math.PI * 2);
    ctx.fill();
    ctx.strokeStyle = "#20305a";
    ctx.lineWidth = 2.5;
    ctx.stroke();
    ctx.fillStyle = "#FFFFFF";
    ctx.beginPath();
    ctx.arc(bobX-6, bobY-7, 3, 0, Math.PI*2);
    ctx.fill();
    ctx.fillStyle = "#20305a";
    ctx.font = "italic bold 18px Georgia,serif";
    ctx.fillText("m", bobX - 7, bobY + 6);

    if (showVectors) {
      const tx = Math.cos(alpha);
      const ty = -Math.sin(alpha);
      const nx = -Math.sin(alpha); // toward pivot
      const ny = -Math.cos(alpha);

      const vScale = 85 / Math.max(0.15, omega * maxLinearAmp);
      drawArrow(ctx, w, h, bobX, bobY - bobR - 12, tx * v * vScale, ty * v * vScale, "#008972", "v", -10);

      // Total acceleration = tangential a_t + centripetal a_n
      const aTang = aAcc;
      const aNorm = (v * v) / Math.max(0.2, pendulumLen);
      const aScale = 75 / Math.max(0.3, gravityG * Math.sin(alpha0Rad));
      const axPx = (tx * aTang + nx * aNorm) * aScale;
      const ayPx = (ty * aTang + ny * aNorm) * aScale;
      drawArrow(ctx, w, h, bobX, bobY + bobR + 12, axPx, ayPx, "#dc4254", "a", 14);

      // Gravity P & Tension T
      drawArrow(ctx, w, h, bobX, bobY + bobR, 0, 34, "#7C3AED", "P", 10);
      drawArrow(ctx, w, h, bobX + nx*bobR, bobY + ny*bobR, nx * 50, ny * 50, "#db8218", "T", -8);

      // Air drag F_can opposing tangential velocity v
      if (isDampingActive && Math.abs(v) > 0.02) {
        const fDragPx = Math.max(24, Math.min(68, (Math.abs(v) / Math.max(0.1, omega * maxLinearAmp)) * 55 + 16));
        const dirSign = v >= 0 ? -1 : 1;
        drawArrow(ctx, w, h, bobX, bobY, tx * dirSign * fDragPx, ty * dirSign * fDragPx, "#D97706", "F cản", 16);
      }
    }
  } else if (apparatus === "vertical") {
    drawVertical(ctx, p);
  } else {
    drawHorizontal(ctx, p);
  }
}

function renderPhaseCircle(ctx: CanvasRenderingContext2D, p: SpringRenderParams): void {
  const { w, h, isDampingActive, isForcedResonance, showVectors, maxLinearAmp, kin, history } = p;
  const { curA, omega, phase, x, aAcc } = kin;
  const isNarrowPhase = w < 600;
  const cx = w / 2;
  const cy = isNarrowPhase ? h * 0.54 : h * 0.48;
  const R = Math.max(52, Math.min(w, h) * (isNarrowPhase ? 0.27 : 0.31));

  ctx.strokeStyle = "#CBD5E1";
  ctx.lineWidth = 2;
  ctx.beginPath();
  ctx.arc(cx, cy, R, 0, Math.PI * 2);
  ctx.moveTo(cx - R - 35, cy);
  ctx.lineTo(cx + R + 35, cy);
  ctx.moveTo(cx, cy - R - 28);
  ctx.lineTo(cx, cy + R + 28);
  ctx.stroke();

  const rRatio = Math.min(1, curA / Math.max(0.005, maxLinearAmp));
  const px = cx + R * rRatio * Math.cos(phase);
  const py = cy - R * rRatio * Math.sin(phase);

  // Inward spiral trail when damping is active
  if (isDampingActive && !isForcedResonance && history.length > 2) {
    ctx.save();
    ctx.strokeStyle = "rgba(217, 119, 6, 0.72)";
    ctx.lineWidth = 2;
    ctx.beginPath();
    history.forEach((pt, idx) => {
      const xNorm = pt.x / Math.max(0.005, maxLinearAmp);
      const yNorm = -pt.v / Math.max(0.05, omega * maxLinearAmp);
      const sx = cx + R * xNorm;
      const sy = cy - R * yNorm;
      if (idx === 0) ctx.moveTo(sx, sy);
      else ctx.lineTo(sx, sy);
    });
    ctx.stroke();
    ctx.restore();
  }

  // Radius vector
  ctx.strokeStyle = "#db8218";
  ctx.lineWidth = 3;
  ctx.beginPath();
  ctx.moveTo(cx, cy);
  ctx.lineTo(px, py);
  ctx.stroke();

  // Projection line to Ox
  ctx.save();
  ctx.strokeStyle = "#4854df";
  ctx.setLineDash([5, 4]);
  ctx.lineWidth = 2;
  ctx.beginPath();
  ctx.moveTo(px, py);
  ctx.lineTo(px, cy);
  ctx.stroke();
  ctx.restore();

  // Moving circle point & projected x dot
  ctx.fillStyle = "#db8218";
  ctx.beginPath();
  ctx.arc(px, py, 8, 0, Math.PI * 2);
  ctx.fill();

  ctx.fillStyle = "#4854df";
  ctx.beginPath();
  ctx.arc(px, cy, 7, 0, Math.PI * 2);
  ctx.fill();

  // Tangential v & radial a on circle
  if (showVectors) {
    drawArrow(ctx, w, h, px, py, -Math.sin(phase) * 48, -Math.cos(phase) * 48, "#008972", "v tròn");
    drawArrow(ctx, w, h, px, cy, (aAcc >= 0 ? 1 : -1) * Math.min(60, Math.abs(x / Math.max(0.005, curA)) * 55), 0, "#dc4254", "a", 18);
  }

  // Curved CCW angular velocity arrow ω inside phase circle
  const arcR = R * 0.44;
  const arcStart = -phase - 0.55;
  const arcEnd = -phase - 1.55;
  ctx.save();
  ctx.strokeStyle = "#6366F1";
  ctx.lineWidth = 2.6;
  ctx.beginPath();
  ctx.arc(cx, cy, arcR, arcStart, arcEnd, true);
  ctx.stroke();
  const tipX = cx + arcR * Math.cos(arcEnd);
  const tipY = cy + arcR * Math.sin(arcEnd);
  const tanAng = arcEnd - Math.PI / 2;
  ctx.fillStyle = "#6366F1";
  ctx.beginPath();
  ctx.moveTo(tipX, tipY);
  ctx.lineTo(tipX - 9 * Math.cos(tanAng - 0.45), tipY - 9 * Math.sin(tanAng - 0.45));
  ctx.lineTo(tipX - 9 * Math.cos(tanAng + 0.45), tipY - 9 * Math.sin(tanAng + 0.45));
  ctx.closePath();
  ctx.fill();
  ctx.font = "bold 12px 'JetBrains Mono', monospace";
  ctx.fillText("ω", cx - 5, cy - arcR - 8);
  ctx.restore();

  ctx.fillStyle = "#0F172A";
  ctx.font = isNarrowPhase ? "bold 11.5px 'JetBrains Mono', monospace" : "bold 13px 'JetBrains Mono', monospace";
  ctx.fillText(`+A`, cx + R + 8, cy + 5);
  ctx.fillText(`-A`, cx - R - 24, cy + 5);
  if (isNarrowPhase) {
    ctx.font = "bold 11px 'JetBrains Mono', monospace";
    ctx.fillText(
      `x = ${(x * 100).toFixed(1)} cm · Φ = ${(((phase * 180) / Math.PI) % 360).toFixed(0)}°`,
      12,
      20
    );
    ctx.fillText(
      `ω = ${omega.toFixed(2)} rad/s · vₘₐₓ = ${(omega * curA).toFixed(2)} m/s`,
      12,
      36
    );
  } else {
    ctx.fillText(
      `x = ${(x * 100).toFixed(1)} cm · Pha Φ = ${(((phase * 180) / Math.PI) % 360).toFixed(0)}° · ω = ${omega.toFixed(2)} rad/s (vₘₐₓ = ${(omega * curA).toFixed(2)} m/s)`,
      20,
      28
    );
  }
}

function renderKinematicsEnergyGraph(ctx: CanvasRenderingContext2D, p: SpringRenderParams): void {
  const { w, h, isDampingActive, isForcedResonance, maxLinearAmp, kin, history } = p;
  const { curA, omega, effK } = kin;
  const isNarrowGraph = w < 575;
  const padL = isNarrowGraph ? 38 : 56;
  const padR = isNarrowGraph ? 12 : 24;
  const plotW = Math.max(120, w - padL - padR);

  // Top Panel (54%): x(t), v(t), a(t)
  const topZeroY = h * 0.28;
  const topAmpPx = Math.min(h * 0.17, topZeroY - 32);

  // Bottom Panel (42%): Wđ(t), Wt(t), W(t) on the EXACT SAME time axis!
  const eTopY = isNarrowGraph ? h * 0.60 : h * 0.58;
  const eBotY = h - 22;
  const eHeight = Math.max(56, eBotY - eTopY);

  // Subtle Panel Dividers & Axes
  ctx.fillStyle = "#F8FAFC";
  ctx.fillRect(padL, eTopY - 8, plotW, eHeight + 16);

  ctx.strokeStyle = "#94A3B8";
  ctx.lineWidth = 1.4;
  ctx.beginPath();
  // Top axis
  ctx.moveTo(padL, 34);
  ctx.lineTo(padL, h * 0.51);
  ctx.moveTo(padL, topZeroY);
  ctx.lineTo(w - padR, topZeroY);
  // Bottom Energy axis
  ctx.moveTo(padL, eTopY - 6);
  ctx.lineTo(padL, eBotY);
  ctx.lineTo(w - padR, eBotY);
  ctx.stroke();

  const denomX = Math.max(0.01, isForcedResonance ? curA : maxLinearAmp);
  const denomV = Math.max(0.05, omega * denomX);
  const denomA = Math.max(0.1, omega * omega * denomX);
  const wMaxGraph = Math.max(0.0005, 0.5 * effK * Math.max(maxLinearAmp, curA) ** 2 * 1.05);

  if (history.length > 1) {
    // Use simulation time so changing playback speed preserves the period.
    const elapsed = history[history.length - 1].t - history[0].t;
    const timeSpan = Math.max(elapsed, 4 * Math.PI / omega);
    const atTime = (t: number) => padL + (t - history[0].t) * plotW / timeSpan;
    const drawWave = (
      getter: (pt: { x: number; v: number; a: number }) => number,
      denom: number,
      color: string,
      widthPx: number
    ) => {
      ctx.strokeStyle = color;
      ctx.lineWidth = widthPx;
      ctx.beginPath();
      history.forEach((pt, idx) => {
        const gx = atTime(pt.t);
        const gy = topZeroY - Math.max(-1, Math.min(1, getter(pt) / denom)) * topAmpPx;
        if (idx === 0) ctx.moveTo(gx, gy);
        else ctx.lineTo(gx, gy);
      });
      ctx.stroke();
    };
    drawWave((pt) => pt.x, denomX, "#db8218", 2.8);
    drawWave((pt) => pt.v, denomV, "#008972", 2.1);
    drawWave((pt) => pt.a, denomA, "#dc4254", 1.9);

    // Exponential damping envelope ±A(t) when friction/damping is active
    if (isDampingActive && !isForcedResonance) {
      ctx.save();
      ctx.setLineDash([5, 4]);
      ctx.strokeStyle = "#B45309";
      ctx.lineWidth = 1.6;
      for (const sgn of [1, -1]) {
        ctx.beginPath();
        history.forEach((pt, idx) => {
          const gx = atTime(pt.t);
          const gy = topZeroY - sgn * Math.min(1, pt.curA / denomX) * topAmpPx;
          if (idx === 0) ctx.moveTo(gx, gy);
          else ctx.lineTo(gx, gy);
        });
        ctx.stroke();
      }
      ctx.restore();
    }

    // Energy fills & curves synced at identical X position
    const drawEnergyCurve = (
      getter: (pt: { wKin: number; wPot: number; wTotal: number }) => number,
      color: string,
      fillRgba: string | null,
      dashed = false
    ) => {
      ctx.save();
      if (dashed) ctx.setLineDash([6, 4]);
      ctx.strokeStyle = color;
      ctx.lineWidth = dashed ? 2 : 2.5;
      ctx.beginPath();
      history.forEach((pt, idx) => {
        const gx = atTime(pt.t);
        const gy = eBotY - Math.min(1, getter(pt) / wMaxGraph) * eHeight;
        if (idx === 0) ctx.moveTo(gx, gy);
        else ctx.lineTo(gx, gy);
      });
      ctx.stroke();

      if (fillRgba) {
        const lastX = atTime(history[history.length - 1].t);
        ctx.lineTo(lastX, eBotY);
        ctx.lineTo(padL, eBotY);
        ctx.closePath();
        ctx.fillStyle = fillRgba;
        ctx.fill();
      }
      ctx.restore();
    };

    drawEnergyCurve((pt) => pt.wPot, "#4854df", "rgba(37, 99, 235, 0.12)");
    drawEnergyCurve((pt) => pt.wKin, "#008972", "rgba(16, 185, 129, 0.14)");
    drawEnergyCurve((pt) => pt.wTotal, "#EA580C", null, true);

    // Synchronized Vertical Time Cursor at latest point
    const headX = atTime(history[history.length - 1].t);
    ctx.save();
    ctx.strokeStyle = "rgba(15, 23, 42, 0.25)";
    ctx.setLineDash([3, 3]);
    ctx.beginPath();
    ctx.moveTo(headX, 34);
    ctx.lineTo(headX, eBotY);
    ctx.stroke();
    ctx.font = "600 11px 'Be Vietnam Pro', sans-serif";
    ctx.fillStyle = "#48577a";
    ctx.fillText(history[0].t.toFixed(2) + " s", padL, h - 6);
    ctx.textAlign = "right";
    ctx.fillText((history[0].t + timeSpan).toFixed(2) + " s", w - padR, h - 6);
    ctx.restore();
  }

  // Legends
  if (isNarrowGraph) {
    ctx.font = "bold 10.5px 'Be Vietnam Pro', sans-serif";
    ctx.fillStyle = "#db8218";
    ctx.fillText("━━ x(t)", padL, 20);
    ctx.fillStyle = "#008972";
    ctx.fillText("━━ v(t)", padL + 68, 20);
    ctx.fillStyle = "#dc4254";
    ctx.fillText("━━ a(t)", padL + 136, 20);

    ctx.fillStyle = "#0F172A";
    ctx.fillText("Năng lượng theo thời gian", padL, eTopY - 24);
    ctx.fillStyle = "#008972";
    ctx.fillText("━━ Wđ(t)", padL, eTopY - 10);
    ctx.fillStyle = "#4854df";
    ctx.fillText("━━ Wt(t)", padL + 74, eTopY - 10);
    ctx.fillStyle = "#EA580C";
    ctx.fillText("┄ W", padL + 148, eTopY - 10);
  } else {
    ctx.font = "bold 11.5px 'Be Vietnam Pro', sans-serif";
    ctx.fillStyle = "#db8218";
    ctx.fillText("━━ Li độ x(t)", 64, 24);
    ctx.fillStyle = "#008972";
    ctx.fillText("━━ Vận tốc v(t)", 168, 24);
    ctx.fillStyle = "#dc4254";
    ctx.fillText("━━ Gia tốc a(t)", 280, 24);

    ctx.fillStyle = "#0F172A";
    ctx.fillText("Năng lượng theo thời gian", 64, eTopY - 14);
    ctx.fillStyle = "#008972";
    ctx.fillText("━━ Wđ(t)", 295, eTopY - 14);
    ctx.fillStyle = "#4854df";
    ctx.fillText("━━ Wt(t)", 370, eTopY - 14);
    ctx.fillStyle = "#EA580C";
    ctx.fillText("┄ Cơ năng", 442, eTopY - 14);
  }
}

function renderEnergyParabolaView(ctx: CanvasRenderingContext2D, p: SpringRenderParams): void {
  const { w, h, isDampingActive, isForcedResonance, maxLinearAmp, kin } = p;
  const { curA, x, effK, wKin, wPot, wTotal } = kin;
  const isNarrowEnergy = w < 480;
  const wMax = Math.max(0.0005, 0.5 * effK * Math.max(maxLinearAmp, curA) ** 2);
  const effAmp = Math.max(0.005, curA);

  // Left 50-54%: Parabolic Energy vs Displacement W(x)
  const gx0 = isNarrowEnergy ? 24 : 56;
  const gxSpan = isNarrowEnergy ? Math.max(106, w * 0.46 - 24) : Math.max(160, w * 0.52 - 70);
  const gMidX = gx0 + gxSpan / 2;
  const gTopY = 50;
  const gBotY = h - 46;
  const gH = Math.max(80, gBotY - gTopY);

  ctx.strokeStyle = "#94A3B8";
  ctx.lineWidth = 1.5;
  ctx.beginPath();
  ctx.moveTo(gx0 - 10, gBotY);
  ctx.lineTo(gx0 + gxSpan + 16, gBotY);
  ctx.moveTo(gMidX, gTopY - 12);
  ctx.lineTo(gMidX, gBotY);
  ctx.stroke();

  // Total energy horizontal dashed line W
  const wLineY = gBotY - (wTotal / wMax) * gH;
  ctx.save();
  ctx.strokeStyle = "#EA580C";
  ctx.lineWidth = 2.2;
  ctx.setLineDash([6, 4]);
  ctx.beginPath();
  ctx.moveTo(gx0, wLineY);
  ctx.lineTo(gx0 + gxSpan, wLineY);
  ctx.stroke();
  ctx.restore();

  // Parabola Wt(x) & Wđ(x)
  const steps = 60;
  const ampScale = Math.min(1, effAmp / Math.max(0.005, maxLinearAmp));
  ctx.strokeStyle = "#4854df";
  ctx.lineWidth = 2.8;
  ctx.beginPath();
  for (let i = 0; i <= steps; i++) {
    const u = -1 + (2 * i) / steps;
    const px = gMidX + u * (gxSpan * 0.45) * ampScale;
    const wtVal = 0.5 * effK * (u * effAmp) ** 2;
    const py = gBotY - Math.min(1, wtVal / wMax) * gH;
    if (i === 0) ctx.moveTo(px, py);
    else ctx.lineTo(px, py);
  }
  ctx.stroke();

  ctx.strokeStyle = "#008972";
  ctx.lineWidth = 2.8;
  ctx.beginPath();
  for (let i = 0; i <= steps; i++) {
    const u = -1 + (2 * i) / steps;
    const px = gMidX + u * (gxSpan * 0.45) * ampScale;
    const wdVal = Math.max(0, wTotal - 0.5 * effK * (u * effAmp) ** 2);
    const py = gBotY - Math.min(1, wdVal / wMax) * gH;
    if (i === 0) ctx.moveTo(px, py);
    else ctx.lineTo(px, py);
  }
  ctx.stroke();

  // Current vertical marker at x
  const curPx = gMidX + (x / effAmp) * (gxSpan * 0.45) * ampScale;
  const curWtY = gBotY - Math.min(1, wPot / wMax) * gH;
  const curWdY = gBotY - Math.min(1, wKin / wMax) * gH;
  ctx.save();
  ctx.strokeStyle = "rgba(15, 23, 42, 0.3)";
  ctx.setLineDash([4, 3]);
  ctx.beginPath();
  ctx.moveTo(curPx, gTopY);
  ctx.lineTo(curPx, gBotY);
  ctx.stroke();
  ctx.restore();

  ctx.fillStyle = "#4854df";
  ctx.beginPath();
  ctx.arc(curPx, curWtY, 6, 0, Math.PI * 2);
  ctx.fill();
  ctx.fillStyle = "#008972";
  ctx.beginPath();
  ctx.arc(curPx, curWdY, 6, 0, Math.PI * 2);
  ctx.fill();

  ctx.fillStyle = "#0F172A";
  ctx.font = isNarrowEnergy ? "bold 11px 'Be Vietnam Pro', sans-serif" : "bold 12px 'Be Vietnam Pro', sans-serif";
  ctx.fillText(isNarrowEnergy ? "Cơ năng W(x)" : "Đồ thị Cơ năng theo li độ x", isNarrowEnergy ? 12 : gx0, 26);
  ctx.font = isNarrowEnergy ? "bold 10px 'JetBrains Mono', monospace" : "bold 11px 'JetBrains Mono', monospace";
  ctx.fillStyle = "#64748B";
  ctx.fillText("-A", gMidX - gxSpan * 0.45 - 8, gBotY + 18);
  ctx.fillText("O", gMidX - 4, gBotY + 18);
  ctx.fillText("+A", gMidX + gxSpan * 0.45 - 8, gBotY + 18);
  ctx.fillStyle = "#EA580C";
  ctx.fillText(`W = ${wTotal.toFixed(isNarrowEnergy ? 2 : 3)} J`, gx0 + 2, Math.max(38, wLineY - 6));

  // Right 44%: Live Instantaneous Energy Bars + Heat Loss (when damped)
  const rightX0 = isNarrowEnergy ? w * 0.53 : w * 0.57;
  const rightW = Math.max(108, w - rightX0 - (isNarrowEnergy ? 8 : 24));
  const baseY = h - 46;
  const maxBarH = h - 115;
  const qHeat = Math.max(0, wMax - wTotal);
  const bars = isDampingActive && !isForcedResonance
    ? [
        { label: "Wđ", sub: `${wMax > 0 ? ((wKin / wMax) * 100).toFixed(0) : 0}%`, val: wKin, color: "#008972" },
        { label: "Wt", sub: `${wMax > 0 ? ((wPot / wMax) * 100).toFixed(0) : 0}%`, val: wPot, color: "#4854df" },
        { label: "W(t)", sub: `${wMax > 0 ? ((wTotal / wMax) * 100).toFixed(0) : 0}%`, val: wTotal, color: "#EA580C" },
        { label: "Qms", sub: `${wMax > 0 ? ((qHeat / wMax) * 100).toFixed(0) : 0}%`, val: qHeat, color: "#B45309" },
      ]
    : [
        { label: "Wđ", sub: `${wTotal > 0 ? ((wKin / wTotal) * 100).toFixed(0) : 0}%`, val: wKin, color: "#008972" },
        { label: "Wt", sub: `${wTotal > 0 ? ((wPot / wTotal) * 100).toFixed(0) : 0}%`, val: wPot, color: "#4854df" },
        { label: "W", sub: "100%", val: wTotal, color: "#EA580C" },
      ];
  const colW = rightW / bars.length;
  bars.forEach((b, i) => {
    const bx = rightX0 + i * colW + colW * 0.2;
    const bw = Math.min(64, colW * 0.6);
    const bh = Math.max(4, Math.min(maxBarH, (b.val / wMax) * maxBarH));
    ctx.fillStyle = b.color;
    ctx.beginPath();
    ctx.roundRect(bx, baseY - bh, bw, bh, [8, 8, 2, 2]);
    ctx.fill();

    ctx.fillStyle = "#0F172A";
    ctx.font = isNarrowEnergy ? "bold 9.5px 'JetBrains Mono', monospace" : "bold 11px 'JetBrains Mono', monospace";
    ctx.fillText(isNarrowEnergy ? `${b.val.toFixed(2)}` : `${b.val.toFixed(3)}J`, bx - 2, baseY - bh - 7);
    ctx.fillStyle = "#475569";
    ctx.fillText(b.sub, bx + bw / 2 - (isNarrowEnergy ? 9 : 12), baseY - bh - (isNarrowEnergy ? 19 : 23));
    ctx.fillStyle = "#0F172A";
    ctx.font = isNarrowEnergy ? "bold 10.5px 'Be Vietnam Pro', sans-serif" : "bold 12px 'Be Vietnam Pro', sans-serif";
    ctx.fillText(b.label, bx + bw / 2 - (isNarrowEnergy ? 8 : 9), baseY + 18);
  });
}

export function renderSpringFrame(ctx: CanvasRenderingContext2D, params: SpringRenderParams): void {
  const { w, h, viewFocus } = params;
  ctx.save();
  ctx.clearRect(0, 0, w, h);
  ctx.fillStyle = viewFocus === "model2d" ? "#f6f9ff" : "#fff";
  ctx.fillRect(0, 0, w, h);

  // Subtle engineering grid
  ctx.strokeStyle = "#e7edfa";
  ctx.lineWidth = 1;
  for (let gx = 40; gx < w; gx += 40) {
    ctx.beginPath();
    ctx.moveTo(gx, 0);
    ctx.lineTo(gx, h);
    ctx.stroke();
  }
  for (let gy = 40; gy < h; gy += 40) {
    ctx.beginPath();
    ctx.moveTo(0, gy);
    ctx.lineTo(w, gy);
    ctx.stroke();
  }

  if (viewFocus === "model2d") {
    renderModel2D(ctx, params);
  } else if (viewFocus === "phase") {
    renderPhaseCircle(ctx, params);
  } else if (viewFocus === "graph") {
    renderKinematicsEnergyGraph(ctx, params);
  } else if (viewFocus === "energy") {
    renderEnergyParabolaView(ctx, params);
  }
  ctx.restore();
}
