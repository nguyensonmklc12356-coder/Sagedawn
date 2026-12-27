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
  const {
    w,
    h,
    apparatus,
    k,
    m,
    amplitude,
    phi0Deg,
    dampingGamma,
    isDampingActive,
    isForcedResonance,
    driveFreq,
    f0,
    deltaL0,
    pendulumLen,
    pendulumAngleDeg,
    gravityG,
    showVectors,
    maxLinearAmp,
    kin,
  } = p;
  const { t, gamma, curA, omega, phase, x, v, aAcc, effK, wKin, wPot, wTotal } = kin;
  const phi0 = (phi0Deg * Math.PI) / 180;
  const isNarrow2d = w < 480;

  if (apparatus === "pendulum") {
    const alpha0Rad = (pendulumAngleDeg * Math.PI) / 180;
    const dampAmpAngle = isDampingActive ? alpha0Rad * Math.exp(-gamma * t) : alpha0Rad;
    const alpha = dampAmpAngle * Math.cos(phase);
    const pivotX = isNarrow2d ? w * 0.64 : w / 2;
    const pivotY = 44;
    const cordPx = Math.min(h - 110, Math.max(isNarrow2d ? 105 : 130, pendulumLen * (isNarrow2d ? 95 : 125)));

    // Ceiling support
    const ceilW = isNarrow2d ? 110 : 180;
    ctx.fillStyle = "#475569";
    ctx.fillRect(pivotX - ceilW / 2, pivotY - 8, ceilW, 8);

    // Equilibrium vertical axis
    ctx.save();
    ctx.strokeStyle = "#10B981";
    ctx.setLineDash([6, 4]);
    ctx.lineWidth = 1.6;
    ctx.beginPath();
    ctx.moveTo(pivotX, pivotY);
    ctx.lineTo(pivotX, pivotY + cordPx + 50);
    ctx.stroke();
    ctx.restore();
    ctx.fillStyle = "#059669";
    ctx.font = "bold 12px 'JetBrains Mono', monospace";
    ctx.fillText("VTCB (α = 0°)", pivotX + 8, pivotY + cordPx + 42);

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
    ctx.fillStyle = "#F97316";
    ctx.beginPath();
    ctx.arc(pivotX, pivotY, 6, 0, Math.PI * 2);
    ctx.fill();

    // Angle arc label
    if (Math.abs(alpha) > 0.02) {
      ctx.strokeStyle = "#F97316";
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
    ctx.fillStyle = "#2563EB";
    ctx.beginPath();
    ctx.arc(bobX, bobY, bobR, 0, Math.PI * 2);
    ctx.fill();
    ctx.strokeStyle = "#1E40AF";
    ctx.lineWidth = 2.5;
    ctx.stroke();
    ctx.fillStyle = "#FFFFFF";
    ctx.font = "bold 12px 'JetBrains Mono', monospace";
    ctx.fillText("m", bobX - 5, bobY + 4);

    if (showVectors) {
      const tx = Math.cos(alpha);
      const ty = -Math.sin(alpha);
      const nx = -Math.sin(alpha); // toward pivot
      const ny = -Math.cos(alpha);

      const vScale = 85 / Math.max(0.15, omega * maxLinearAmp);
      drawArrow(ctx, w, h, bobX, bobY, tx * v * vScale, ty * v * vScale, "#10B981", `v (${v.toFixed(2)} m/s)`, -10);

      // Total acceleration = tangential a_t + centripetal a_n
      const aTang = aAcc;
      const aNorm = (v * v) / Math.max(0.2, pendulumLen);
      const aScale = 75 / Math.max(0.3, gravityG * Math.sin(alpha0Rad));
      const axPx = (tx * aTang + nx * aNorm) * aScale;
      const ayPx = (ty * aTang + ny * aNorm) * aScale;
      drawArrow(ctx, w, h, bobX, bobY, axPx, ayPx, "#DC2626", `a (${Math.hypot(aTang, aNorm).toFixed(2)} m/s²)`, 14);

      // Gravity P & Tension T
      drawArrow(ctx, w, h, bobX, bobY, 0, 56, "#7C3AED", "P", 10);
      drawArrow(ctx, w, h, bobX, bobY, nx * 62, ny * 62, "#F97316", "T", -8);

      // Air drag F_can opposing tangential velocity v
      if (isDampingActive && Math.abs(v) > 0.02) {
        const fDragPx = Math.max(24, Math.min(68, (Math.abs(v) / Math.max(0.1, omega * maxLinearAmp)) * 55 + 16));
        const dirSign = v >= 0 ? -1 : 1;
        drawArrow(ctx, w, h, bobX, bobY, tx * dirSign * fDragPx, ty * dirSign * fDragPx, "#D97706", "F_cản", 16);
      }
    }
  } else if (apparatus === "vertical") {
    const cxV = isNarrow2d ? w * 0.64 : w * 0.44;
    const ceilY = 38;
    const naturalPx = Math.max(54, h * 0.2);
    const naturalEndY = ceilY + naturalPx;
    const maxSpanCm = Math.max(15, deltaL0 * 100 + amplitude * 100 + 4);
    const pxPerM = (h - 140) / (maxSpanCm / 100);
    const eqY = naturalEndY + Math.min(h * 0.34, deltaL0 * pxPerM * 0.65);
    const ampPx = Math.min(h * 0.28, amplitude * pxPerM * 0.75);
    const normX = x / Math.max(0.01, curA);
    const blockY = Math.max(ceilY + 42, Math.min(h - 46, eqY + normX * ampPx));

    // Ceiling
    const ceilVW = isNarrow2d ? 100 : 150;
    ctx.fillStyle = "#475569";
    ctx.fillRect(cxV - ceilVW / 2, ceilY - 8, ceilVW, 8);

    // Vertical ruler scale
    const rulerEndX = isNarrow2d ? w - 12 : w * 0.76;
    ctx.save();
    ctx.setLineDash([5, 4]);
    ctx.strokeStyle = "#94A3B8";
    ctx.beginPath();
    ctx.moveTo(cxV + 26, naturalEndY);
    ctx.lineTo(rulerEndX, naturalEndY);
    ctx.stroke();

    ctx.strokeStyle = "#10B981";
    ctx.lineWidth = 1.6;
    ctx.beginPath();
    ctx.moveTo(cxV + 26, eqY);
    ctx.lineTo(rulerEndX, eqY);
    ctx.stroke();
    ctx.restore();

    ctx.font = isNarrow2d ? "bold 10.5px 'JetBrains Mono', monospace" : "bold 12px 'JetBrains Mono', monospace";
    ctx.fillStyle = "#64748B";
    ctx.fillText(isNarrow2d ? "l₀" : "Chiều dài tự nhiên l₀", cxV + (isNarrow2d ? 30 : 38), naturalEndY - 6);
    ctx.fillStyle = "#059669";
    ctx.fillText(
      isNarrow2d ? `O (Δl₀=${(deltaL0 * 100).toFixed(1)})` : `VTCB O (Δl₀ = ${(deltaL0 * 100).toFixed(1)} cm)`,
      cxV + (isNarrow2d ? 30 : 38),
      eqY - 6
    );

    // Spring coils
    ctx.strokeStyle = "#334155";
    ctx.lineWidth = 2.6;
    ctx.beginPath();
    ctx.moveTo(cxV, ceilY);
    const springEnd = blockY - 22;
    for (let i = 1; i < 14; i++) {
      const sy = ceilY + ((springEnd - ceilY) * i) / 14;
      const sx = cxV + (i % 2 === 0 ? -13 : 13);
      ctx.lineTo(sx, sy);
    }
    ctx.lineTo(cxV, springEnd);
    ctx.stroke();

    // Mass block
    ctx.fillStyle = "#F97316";
    ctx.fillRect(cxV - 24, blockY - 22, 48, 44);
    ctx.strokeStyle = "#C2410C";
    ctx.lineWidth = 2.5;
    ctx.strokeRect(cxV - 24, blockY - 22, 48, 44);
    ctx.fillStyle = "#FFFFFF";
    ctx.font = "bold 13px 'JetBrains Mono', monospace";
    ctx.fillText("m", cxV - 5, blockY + 5);

    if (showVectors) {
      const vScale = 65 / Math.max(0.1, omega * Math.max(0.02, curA));
      const aScale = 65 / Math.max(0.2, omega * omega * Math.max(0.02, curA));
      const fDh = k * (deltaL0 + x);
      const fScale = 65 / Math.max(1, k * (deltaL0 + amplitude));
      // v (green right side), a (red left side), F_đh (blue far right), F_cản (amber opposite v)
      drawArrow(ctx, w, h, cxV + 34, blockY, 0, v * vScale, "#10B981", `v (${v.toFixed(2)} m/s)`);
      drawArrow(ctx, w, h, cxV - 34, blockY, 0, aAcc * aScale, "#DC2626", `a (${aAcc.toFixed(2)} m/s²)`);
      drawArrow(ctx, w, h, cxV + 92, blockY, 0, -fDh * fScale, "#2563EB", `Fđh (${Math.abs(fDh).toFixed(1)}N)`);
      if (isDampingActive && Math.abs(v) > 0.02) {
        const dragDir = v >= 0 ? -1 : 1;
        const dragLen = Math.max(22, Math.min(62, (Math.abs(v) / Math.max(0.1, omega * maxLinearAmp)) * 52 + 16));
        drawArrow(ctx, w, h, cxV - 34, blockY, 0, dragDir * dragLen, "#D97706", "F_cản");
      }
    }

    const isCompressed = deltaL0 + x < 0;
    ctx.font = isNarrow2d ? "bold 11.5px 'Be Vietnam Pro', sans-serif" : "bold 13px 'Be Vietnam Pro', sans-serif";
    ctx.fillStyle = isCompressed ? "#DC2626" : "#059669";
    ctx.fillText(
      isCompressed ? "⚠ Lò xo đang bị NÉN (vượt lên trên l₀)" : "Trạng thái: Lò xo đang DÃN",
      isNarrow2d ? 12 : w * 0.56,
      h - 18
    );
  } else {
    // Horizontal spring or resonance (SINGLE BIG APPARATUS)
    const eqX = isNarrow2d ? w * 0.58 : w * 0.54;
    const trackY = isNarrow2d ? h * 0.62 : h * 0.52;
    const scalePx = Math.min(w * (isNarrow2d ? 0.24 : 0.3), 180) / Math.max(0.05, amplitude * (apparatus === "resonance" ? 1.8 : 1));
    const wallX = isNarrow2d ? 18 : 36;
    const springStart = wallX + 12;
    const blockX = Math.max(springStart + 38, Math.min(w - (isNarrow2d ? 34 : 50), eqX + x * scalePx));

    // Floor & Wall (rough textured amber track when friction/damping is active)
    ctx.fillStyle = "#475569";
    ctx.fillRect(wallX, trackY - 58, 12, 116);
    const trackSpan = Math.max(80, w - springStart - (isNarrow2d ? 16 : 30));
    if (isDampingActive) {
      ctx.fillStyle = "#B45309";
      ctx.fillRect(springStart, trackY + 27, trackSpan, 6);
      ctx.strokeStyle = "#F59E0B";
      ctx.lineWidth = 1.6;
      ctx.beginPath();
      for (let tx = springStart + 6; tx < springStart + trackSpan - 4; tx += 10) {
        ctx.moveTo(tx, trackY + 27);
        ctx.lineTo(tx - 5, trackY + 34);
      }
      ctx.stroke();
    } else {
      ctx.fillStyle = "#CBD5E1";
      ctx.fillRect(springStart, trackY + 28, trackSpan, 4);
    }

    // Ruler, initial ±A0 reference & live decaying ±A(t) markers (non-overlapping)
    const a0Px = maxLinearAmp * scalePx;
    const aPx = curA * scalePx;
    ctx.save();
    ctx.setLineDash([5, 4]);
    ctx.strokeStyle = "#10B981";
    ctx.lineWidth = 1.6;
    ctx.beginPath();
    ctx.moveTo(eqX, isNarrow2d ? trackY - 54 : 46);
    ctx.lineTo(eqX, trackY + 78);
    ctx.stroke();

    if (isDampingActive && !isForcedResonance) {
      ctx.strokeStyle = "rgba(148, 163, 184, 0.55)";
      ctx.beginPath();
      ctx.moveTo(eqX - a0Px, trackY - 46);
      ctx.lineTo(eqX - a0Px, trackY + 54);
      ctx.moveTo(eqX + a0Px, trackY - 46);
      ctx.lineTo(eqX + a0Px, trackY + 54);
      ctx.stroke();
    }

    ctx.strokeStyle = isDampingActive ? "#D97706" : "#94A3B8";
    ctx.beginPath();
    ctx.moveTo(eqX - aPx, trackY - 48);
    ctx.lineTo(eqX - aPx, trackY + 58);
    ctx.moveTo(eqX + aPx, trackY - 48);
    ctx.lineTo(eqX + aPx, trackY + 58);
    ctx.stroke();
    ctx.restore();

    ctx.font = "bold 11.5px 'JetBrains Mono', monospace";
    ctx.fillStyle = "#059669";
    ctx.fillText("O (x=0)", eqX - 24, trackY + 95);
    if (aPx > 52) {
      ctx.fillStyle = isDampingActive ? "#B45309" : "#64748B";
      ctx.fillText(`-${(curA * 100).toFixed(1)}cm`, eqX - aPx - 30, trackY + 75);
      ctx.fillText(`+${(curA * 100).toFixed(1)}cm`, eqX + aPx - 24, trackY + 75);
    } else {
      ctx.fillStyle = isDampingActive ? "#B45309" : "#64748B";
      ctx.fillText(`A(t)=±${(curA * 100).toFixed(1)}cm`, eqX - 46, trackY + 75);
    }

    // Smooth metallic shaded coil spring
    const springEnd = blockX - 28;
    const coils = 14;
    const span = Math.max(24, springEnd - springStart);
    ctx.save();
    ctx.lineCap = "round";
    ctx.lineJoin = "round";
    ctx.strokeStyle = "#475569";
    ctx.lineWidth = 3.2;
    ctx.beginPath();
    ctx.moveTo(springStart, trackY);
    ctx.lineTo(springStart + 10, trackY);
    for (let i = 0; i < coils; i++) {
      const xA = springStart + 10 + ((span - 20) * (i + 0.25)) / coils;
      const xB = springStart + 10 + ((span - 20) * (i + 0.75)) / coils;
      ctx.lineTo(xA, trackY - 14);
      ctx.lineTo(xB, trackY + 14);
    }
    ctx.lineTo(springEnd - 10, trackY);
    ctx.lineTo(springEnd, trackY);
    ctx.stroke();

    // Glossy mass block with rounded corners & shadow
    ctx.shadowColor = "rgba(15, 23, 42, 0.16)";
    ctx.shadowBlur = 10;
    ctx.shadowOffsetY = 4;
    const massGrad = ctx.createLinearGradient(blockX - 28, trackY - 26, blockX + 28, trackY + 26);
    massGrad.addColorStop(0, "#FB923C");
    massGrad.addColorStop(1, "#EA580C");
    ctx.fillStyle = massGrad;
    ctx.beginPath();
    ctx.roundRect(blockX - 28, trackY - 26, 56, 52, 10);
    ctx.fill();
    ctx.shadowBlur = 0;
    ctx.shadowOffsetY = 0;
    ctx.strokeStyle = "#C2410C";
    ctx.lineWidth = 2;
    ctx.stroke();
    ctx.restore();

    ctx.fillStyle = "#FFFFFF";
    ctx.font = "bold 14px 'JetBrains Mono', monospace";
    ctx.fillText("m", blockX - 6, trackY + 5);

    if (showVectors) {
      const vScale = 85 / Math.max(0.1, omega * Math.max(0.02, curA));
      const aScale = 85 / Math.max(0.2, omega * omega * Math.max(0.02, curA));
      drawArrow(ctx, w, h, blockX, trackY - 40, v * vScale, 0, "#10B981", `v = ${v.toFixed(2)} m/s`, -10);
      drawArrow(ctx, w, h, blockX, trackY + 42, aAcc * aScale, 0, "#DC2626", `a = ${aAcc.toFixed(2)} m/s²`, 14);
      if (!isDampingActive) {
        drawArrow(ctx, w, h, blockX, trackY + 64, (-k * x / Math.max(0.5, k * curA)) * 70, 0, "#2563EB", "F_kv", 13);
      } else if (Math.abs(v) > 0.015) {
        const fSign = v >= 0 ? -1 : 1;
        const fLen = Math.max(26, Math.min(72, (dampingGamma / 0.8) * 58 + 22));
        drawArrow(ctx, w, h, blockX, trackY + 26, fSign * fLen, 0, "#D97706", "F_ms (ngược v)", 16);
      }
      if (isForcedResonance) {
        const fExtVal = Math.cos(omega * t + phi0);
        drawArrow(ctx, w, h, blockX + 28 * Math.sign(fExtVal || 1), trackY - 12, fExtVal * 55, 0, "#7C3AED", "F_ngoại", -8);
      }
    }

    if (apparatus === "resonance") {
      ctx.fillStyle = "#0F172A";
      ctx.font = isNarrow2d ? "bold 11px 'Be Vietnam Pro', sans-serif" : "bold 12.5px 'Be Vietnam Pro', sans-serif";
      const resText = isNarrow2d
        ? isForcedResonance
          ? `Cưỡng bức f=${driveFreq.toFixed(2)}Hz · f₀=${f0.toFixed(2)}Hz → A=${(curA * 100).toFixed(1)}cm`
          : `Tắt dần γ=${dampingGamma.toFixed(2)}/s: A₀=${(maxLinearAmp * 100).toFixed(1)}→${(curA * 100).toFixed(1)}cm`
        : isForcedResonance
          ? `Cưỡng bức f = ${driveFreq.toFixed(2)} Hz · f₀ = ${f0.toFixed(2)} Hz → Biên độ ổn định A = ${(curA * 100).toFixed(1)} cm`
          : `Dao động tắt dần (γ = ${dampingGamma.toFixed(2)}/s): A₀ = ${(maxLinearAmp * 100).toFixed(1)} cm → A(t) = ${(curA * 100).toFixed(1)} cm`;
      ctx.fillText(resText, isNarrow2d ? 10 : 20, isNarrow2d ? 22 : 28);
    }
  }

  // Mini Live Energy HUD Card inside 2D model (shows real-time Wđ <-> Wt + heat loss!)
  const wMaxHud = Math.max(0.0005, 0.5 * effK * Math.max(maxLinearAmp, curA) ** 2);
  const heatLoss = Math.max(0, wMaxHud - wTotal);
  const showLossBar = isDampingActive && !isForcedResonance;
  const hudW = isNarrow2d ? Math.min(182, w - 32) : 218;
  const cardH = showLossBar ? (isNarrow2d ? 78 : 94) : (isNarrow2d ? 62 : 74);
  const cardX = isNarrow2d ? 10 : 16;
  const cardY = apparatus === "resonance" ? (isNarrow2d ? 32 : 42) : (isNarrow2d ? 10 : 16);
  ctx.save();
  ctx.fillStyle = "rgba(255, 255, 255, 0.94)";
  ctx.strokeStyle = showLossBar ? "#F59E0B" : "#CBD5E1";
  ctx.lineWidth = 1.2;
  ctx.beginPath();
  ctx.roundRect(cardX, cardY, hudW, cardH, 12);
  ctx.fill();
  ctx.stroke();

  ctx.fillStyle = "#0F172A";
  ctx.font = isNarrow2d ? "bold 10px 'Be Vietnam Pro', sans-serif" : "bold 11px 'Be Vietnam Pro', sans-serif";
  ctx.fillText(
    isNarrow2d ? `Cơ năng (W=${wTotal.toFixed(2)}J)` : `Chuyển hóa Cơ năng (W = ${wTotal.toFixed(3)} J)`,
    cardX + 9,
    cardY + (isNarrow2d ? 15 : 17)
  );

  const barX = cardX + (isNarrow2d ? 33 : 38);
  const barW = isNarrow2d ? Math.max(48, hudW - 86) : 114;
  const valX = barX + barW + (isNarrow2d ? 5 : 6);
  const drawMiniBar = (label: string, val: number, color: string, by: number) => {
    ctx.fillStyle = "#475569";
    ctx.font = isNarrow2d ? "bold 9.5px 'JetBrains Mono', monospace" : "bold 10px 'JetBrains Mono', monospace";
    ctx.fillText(label, cardX + 9, by + 9);
    ctx.fillStyle = "#E2E8F0";
    ctx.beginPath();
    ctx.roundRect(barX, by + 1, barW, isNarrow2d ? 8 : 9, 4);
    ctx.fill();
    ctx.fillStyle = color;
    const bw = Math.max(2, Math.min(barW, (val / wMaxHud) * barW));
    ctx.beginPath();
    ctx.roundRect(barX, by + 1, bw, isNarrow2d ? 8 : 9, 4);
    ctx.fill();
    ctx.fillStyle = "#0F172A";
    ctx.fillText(`${val.toFixed(2)}J`, valX, by + 9);
  };
  const rowStep = isNarrow2d ? 17 : 20;
  const firstBarY = cardY + (isNarrow2d ? 22 : 26);
  drawMiniBar("Wđ", wKin, "#10B981", firstBarY);
  drawMiniBar("Wt", wPot, "#2563EB", firstBarY + rowStep);
  if (showLossBar) {
    drawMiniBar("Qms", heatLoss, "#D97706", firstBarY + rowStep * 2);
  }

  // Angular frequency speed badge card right below Energy HUD
  const wCardY = cardY + cardH + (isNarrow2d ? 7 : 10);
  const wCardW = isNarrow2d ? hudW : 212;
  const wCardH = isNarrow2d ? 52 : 64;
  const vMaxCur = omega * curA;
  const paceLabel = omega < 4.5 ? "Chậm" : omega < 10.5 ? "Vừa" : "Nhanh";
  const paceClr = omega < 4.5 ? "#0284C7" : omega < 10.5 ? "#059669" : "#E11D48";
  ctx.fillStyle = "rgba(255, 255, 255, 0.94)";
  ctx.strokeStyle = "#C7D2FE";
  ctx.lineWidth = 1.2;
  ctx.beginPath();
  ctx.roundRect(cardX, wCardY, wCardW, wCardH, 12);
  ctx.fill();
  ctx.stroke();

  ctx.fillStyle = "#312E81";
  ctx.font = isNarrow2d ? "bold 10px 'Be Vietnam Pro', sans-serif" : "bold 11px 'Be Vietnam Pro', sans-serif";
  ctx.fillText(
    isNarrow2d ? `ω = ${omega.toFixed(2)} rad/s` : `Tần số góc ω = ${omega.toFixed(2)} rad/s`,
    cardX + 9,
    wCardY + (isNarrow2d ? 15 : 17)
  );
  ctx.fillStyle = paceClr;
  ctx.font = isNarrow2d ? "bold 9.5px 'Be Vietnam Pro', sans-serif" : "bold 10px 'Be Vietnam Pro', sans-serif";
  ctx.fillText(paceLabel, cardX + wCardW - (isNarrow2d ? 40 : 46), wCardY + (isNarrow2d ? 15 : 17));

  const wBarW = wCardW - 18;
  ctx.fillStyle = "#E2E8F0";
  ctx.beginPath();
  ctx.roundRect(cardX + 9, wCardY + (isNarrow2d ? 21 : 25), wBarW, isNarrow2d ? 6 : 7, 3.5);
  ctx.fill();
  ctx.fillStyle = paceClr;
  ctx.beginPath();
  ctx.roundRect(cardX + 9, wCardY + (isNarrow2d ? 21 : 25), Math.max(10, Math.min(wBarW, (omega / 20) * wBarW)), isNarrow2d ? 6 : 7, 3.5);
  ctx.fill();

  ctx.fillStyle = "#475569";
  ctx.font = isNarrow2d ? "600 9px 'JetBrains Mono', monospace" : "600 10px 'JetBrains Mono', monospace";
  ctx.fillText(
    `T=${(2 * Math.PI / Math.max(0.1, omega)).toFixed(2)}s · vmax=${vMaxCur.toFixed(2)}m/s`,
    cardX + 9,
    wCardY + (isNarrow2d ? 42 : 50)
  );
  ctx.restore();
}

function renderPhaseCircle(ctx: CanvasRenderingContext2D, p: SpringRenderParams): void {
  const { w, h, isDampingActive, isForcedResonance, showVectors, maxLinearAmp, kin, history } = p;
  const { curA, omega, phase, x, aAcc } = kin;
  const isNarrowPhase = w < 480;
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
  ctx.strokeStyle = "#F97316";
  ctx.lineWidth = 3;
  ctx.beginPath();
  ctx.moveTo(cx, cy);
  ctx.lineTo(px, py);
  ctx.stroke();

  // Projection line to Ox
  ctx.save();
  ctx.strokeStyle = "#2563EB";
  ctx.setLineDash([5, 4]);
  ctx.lineWidth = 2;
  ctx.beginPath();
  ctx.moveTo(px, py);
  ctx.lineTo(px, cy);
  ctx.stroke();
  ctx.restore();

  // Moving circle point & projected x dot
  ctx.fillStyle = "#F97316";
  ctx.beginPath();
  ctx.arc(px, py, 8, 0, Math.PI * 2);
  ctx.fill();

  ctx.fillStyle = "#2563EB";
  ctx.beginPath();
  ctx.arc(px, cy, 7, 0, Math.PI * 2);
  ctx.fill();

  // Tangential v & radial a on circle
  if (showVectors) {
    drawArrow(ctx, w, h, px, py, -Math.sin(phase) * 48, -Math.cos(phase) * 48, "#10B981", "v_tròn");
    drawArrow(ctx, w, h, px, cy, (aAcc >= 0 ? 1 : -1) * Math.min(60, Math.abs(x / Math.max(0.005, curA)) * 55), 0, "#DC2626", "a_x", 18);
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
  ctx.fillText(`ω = ${omega.toFixed(2)} rad/s`, cx - 44, cy - arcR - 10);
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
      `ω = ${omega.toFixed(2)} rad/s · v_max = ${(omega * curA).toFixed(2)} m/s`,
      12,
      36
    );
  } else {
    ctx.fillText(
      `x = ${(x * 100).toFixed(1)} cm · Pha Φ = ${(((phase * 180) / Math.PI) % 360).toFixed(0)}° · ω = ${omega.toFixed(2)} rad/s (v_max = ${(omega * curA).toFixed(2)} m/s)`,
      20,
      28
    );
  }
}

function renderKinematicsEnergyGraph(ctx: CanvasRenderingContext2D, p: SpringRenderParams): void {
  const { w, h, apparatus, isDampingActive, isForcedResonance, maxLinearAmp, kin, history } = p;
  const { curA, omega, effK } = kin;
  const isNarrowGraph = w < 460;
  const padL = isNarrowGraph ? 38 : 56;
  const padR = isNarrowGraph ? 12 : 24;
  const plotW = Math.max(120, w - padL - padR);

  // Top Panel (54%): x(t), v(t), a(t)
  const topZeroY = h * 0.28;
  const topAmpPx = h * 0.19;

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

  const denomX = Math.max(0.01, maxLinearAmp * (apparatus === "resonance" ? 1.8 : 1));
  const denomV = Math.max(0.05, omega * denomX);
  const denomA = Math.max(0.1, omega * omega * denomX);
  const wMaxGraph = Math.max(0.0005, 0.5 * effK * Math.max(maxLinearAmp, curA) ** 2 * 1.05);

  if (history.length > 1) {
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
        const gx = padL + (idx / 260) * plotW;
        const gy = topZeroY - Math.max(-1, Math.min(1, getter(pt) / denom)) * topAmpPx;
        if (idx === 0) ctx.moveTo(gx, gy);
        else ctx.lineTo(gx, gy);
      });
      ctx.stroke();
    };
    drawWave((pt) => pt.x, denomX, "#F97316", 2.8);
    drawWave((pt) => pt.v, denomV, "#10B981", 2.1);
    drawWave((pt) => pt.a, denomA, "#DC2626", 1.9);

    // Exponential damping envelope ±A(t) when friction/damping is active
    if (isDampingActive && !isForcedResonance) {
      ctx.save();
      ctx.setLineDash([5, 4]);
      ctx.strokeStyle = "#B45309";
      ctx.lineWidth = 1.6;
      for (const sgn of [1, -1]) {
        ctx.beginPath();
        history.forEach((pt, idx) => {
          const gx = padL + (idx / 260) * plotW;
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
        const gx = padL + (idx / 260) * plotW;
        const gy = eBotY - Math.min(1, getter(pt) / wMaxGraph) * eHeight;
        if (idx === 0) ctx.moveTo(gx, gy);
        else ctx.lineTo(gx, gy);
      });
      ctx.stroke();

      if (fillRgba) {
        const lastX = padL + ((history.length - 1) / 260) * plotW;
        ctx.lineTo(lastX, eBotY);
        ctx.lineTo(padL, eBotY);
        ctx.closePath();
        ctx.fillStyle = fillRgba;
        ctx.fill();
      }
      ctx.restore();
    };

    drawEnergyCurve((pt) => pt.wPot, "#2563EB", "rgba(37, 99, 235, 0.12)");
    drawEnergyCurve((pt) => pt.wKin, "#10B981", "rgba(16, 185, 129, 0.14)");
    drawEnergyCurve((pt) => pt.wTotal, "#EA580C", null, true);

    // Synchronized Vertical Time Cursor at latest point
    const headX = padL + ((history.length - 1) / 260) * plotW;
    ctx.save();
    ctx.strokeStyle = "rgba(15, 23, 42, 0.25)";
    ctx.setLineDash([3, 3]);
    ctx.beginPath();
    ctx.moveTo(headX, 34);
    ctx.lineTo(headX, eBotY);
    ctx.stroke();
    ctx.restore();
  }

  // Legends
  if (isNarrowGraph) {
    ctx.font = "bold 10.5px 'Be Vietnam Pro', sans-serif";
    ctx.fillStyle = "#F97316";
    ctx.fillText("━━ x(t)", padL, 20);
    ctx.fillStyle = "#10B981";
    ctx.fillText("━━ v(t)", padL + 68, 20);
    ctx.fillStyle = "#DC2626";
    ctx.fillText("━━ a(t)", padL + 136, 20);

    ctx.fillStyle = "#0F172A";
    ctx.fillText("Cơ năng theo t (chu kì T/2):", padL, eTopY - 24);
    ctx.fillStyle = "#10B981";
    ctx.fillText("━━ Wđ(t)", padL, eTopY - 10);
    ctx.fillStyle = "#2563EB";
    ctx.fillText("━━ Wt(t)", padL + 74, eTopY - 10);
    ctx.fillStyle = "#EA580C";
    ctx.fillText("- - W = Wđ+Wt", padL + 148, eTopY - 10);
  } else {
    ctx.font = "bold 11.5px 'Be Vietnam Pro', sans-serif";
    ctx.fillStyle = "#F97316";
    ctx.fillText("━━ Li độ x(t)", 64, 24);
    ctx.fillStyle = "#10B981";
    ctx.fillText("━━ Vận tốc v(t)", 168, 24);
    ctx.fillStyle = "#DC2626";
    ctx.fillText("━━ Gia tốc a(t)", 280, 24);

    ctx.fillStyle = "#0F172A";
    ctx.fillText("Cơ năng đồng bộ theo t (chu kì T/2):", 64, eTopY - 14);
    ctx.fillStyle = "#10B981";
    ctx.fillText("━━ Wđ(t)", 295, eTopY - 14);
    ctx.fillStyle = "#2563EB";
    ctx.fillText("━━ Wt(t)", 370, eTopY - 14);
    ctx.fillStyle = "#EA580C";
    ctx.fillText("- - W = Wđ + Wt", 442, eTopY - 14);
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
  ctx.strokeStyle = "#2563EB";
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

  ctx.strokeStyle = "#10B981";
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

  ctx.fillStyle = "#2563EB";
  ctx.beginPath();
  ctx.arc(curPx, curWtY, 6, 0, Math.PI * 2);
  ctx.fill();
  ctx.fillStyle = "#10B981";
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
        { label: "Wđ", sub: `${wMax > 0 ? ((wKin / wMax) * 100).toFixed(0) : 0}%`, val: wKin, color: "#10B981" },
        { label: "Wt", sub: `${wMax > 0 ? ((wPot / wMax) * 100).toFixed(0) : 0}%`, val: wPot, color: "#2563EB" },
        { label: "W(t)", sub: `${wMax > 0 ? ((wTotal / wMax) * 100).toFixed(0) : 0}%`, val: wTotal, color: "#EA580C" },
        { label: "Qms", sub: `${wMax > 0 ? ((qHeat / wMax) * 100).toFixed(0) : 0}%`, val: qHeat, color: "#B45309" },
      ]
    : [
        { label: "Wđ", sub: `${wTotal > 0 ? ((wKin / wTotal) * 100).toFixed(0) : 0}%`, val: wKin, color: "#10B981" },
        { label: "Wt", sub: `${wTotal > 0 ? ((wPot / wTotal) * 100).toFixed(0) : 0}%`, val: wPot, color: "#2563EB" },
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
  ctx.clearRect(0, 0, w, h);
  ctx.fillStyle = "#FFFFFF";
  ctx.fillRect(0, 0, w, h);

  // Subtle engineering grid
  ctx.strokeStyle = "#F1F5F9";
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
}
