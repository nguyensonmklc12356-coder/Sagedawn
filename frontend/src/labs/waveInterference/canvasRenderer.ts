import { WATER_SPAN_X_CM, getWaterTankMetrics, wavelengthToRGB } from "./constants";
import type { StandingWaveInfo, WaterOffscreenBuffer, WaveMode } from "./constants";

export interface WaveRenderParams {
  w: number;
  h: number;
  t: number;
  mode: WaveMode;
  waveForm: "transverse" | "longitudinal";
  freq: number;
  lambdaProp: number;
  probeDist: number;
  srcSepCm: number;
  waterLambdaCm: number;
  oppositePhase: boolean;
  probeM: { xNorm: number; yNorm: number };
  showHyperbolas: boolean;
  showWaveCrests: boolean;
  waterOffscreenRef: { current: WaterOffscreenBuffer | null };
  lightNm: number;
  slitAMm: number;
  screenDM: number;
  screenXMm: number;
  fringeI: number;
  stringLenM: number;
  fixedEnds: 1 | 2;
  standingInfo: StandingWaveInfo;
}

function renderPropWave(ctx: CanvasRenderingContext2D, p: WaveRenderParams): void {
  const { w, h, t, waveForm, freq, lambdaProp, probeDist } = p;
  const padL = 32;
  const padR = 24;
  const usableW = Math.max(120, w - padL - padR);
  const totalDistM = 8.0; // viewport spans 8 meters
  const toPxX = (xM: number) => padL + (xM / totalDistM) * usableW;
  const cy = h * 0.48;
  const ampPx = Math.min(54, h * 0.19);
  const omega = 2 * Math.PI * freq;
  const kWave = (2 * Math.PI) / Math.max(0.2, lambdaProp);

  // Grid + Axis
  ctx.strokeStyle = "#E2E8F0";
  ctx.lineWidth = 1;
  for (let mTick = 0; mTick <= 8; mTick++) {
    const px = toPxX(mTick);
    ctx.beginPath();
    ctx.moveTo(px, 28);
    ctx.lineTo(px, h - 32);
    ctx.stroke();
    ctx.fillStyle = "#64748B";
    ctx.font = "10px 'JetBrains Mono', monospace";
    ctx.fillText(`${mTick}m`, px - 8, h - 16);
  }
  ctx.strokeStyle = "#94A3B8";
  ctx.beginPath();
  ctx.moveTo(padL, cy);
  ctx.lineTo(w - padR, cy);
  ctx.stroke();

  if (waveForm === "transverse") {
    ctx.strokeStyle = "#2563EB";
    ctx.lineWidth = 2.5;
    ctx.beginPath();
    for (let px = padL; px <= w - padR; px += 2) {
      const xm = ((px - padL) / usableW) * totalDistM;
      const y = cy - ampPx * Math.cos(omega * t - kWave * xm);
      if (px === padL) ctx.moveTo(px, y);
      else ctx.lineTo(px, y);
    }
    ctx.stroke();
  }

  const count = 41;
  for (let i = 0; i < count; i++) {
    const xm = (i / (count - 1)) * totalDistM;
    const phase = omega * t - kWave * xm;
    const disp = Math.cos(phase);
    let px = toPxX(xm);
    let py = cy;
    if (waveForm === "transverse") {
      py = cy - ampPx * disp;
    } else {
      px = toPxX(xm) + 14 * disp;
    }
    const isHighlight = i === 10;
    ctx.fillStyle = isHighlight ? "#EA580C" : waveForm === "longitudinal" ? "#0F172A" : "#3B82F6";
    ctx.beginPath();
    ctx.arc(px, py, isHighlight ? 7 : 4.5, 0, Math.PI * 2);
    ctx.fill();
    if (isHighlight && waveForm === "transverse") {
      ctx.save();
      ctx.strokeStyle = "#FDBA74";
      ctx.setLineDash([3, 3]);
      ctx.beginPath();
      ctx.moveTo(toPxX(xm), cy - ampPx - 10);
      ctx.lineTo(toPxX(xm), cy + ampPx + 10);
      ctx.stroke();
      ctx.restore();
      ctx.fillStyle = "#C2410C";
      ctx.font = "bold 10px 'Be Vietnam Pro', sans-serif";
      ctx.fillText("Miếng xốp (dao động tại chỗ)", px - 40, cy - ampPx - 14);
    }
  }

  const xM = 1.5;
  const xN = Math.min(totalDistM - 0.2, xM + probeDist);
  const uM = Math.cos(omega * t - kWave * xM);
  const uN = Math.cos(omega * t - kWave * xN);
  const mPxX = waveForm === "transverse" ? toPxX(xM) : toPxX(xM) + 14 * uM;
  const mPxY = waveForm === "transverse" ? cy - ampPx * uM : cy;
  const nPxX = waveForm === "transverse" ? toPxX(xN) : toPxX(xN) + 14 * uN;
  const nPxY = waveForm === "transverse" ? cy - ampPx * uN : cy;

  [
    { lbl: "M", px: mPxX, py: mPxY, col: "#10B981", ph: omega * t - kWave * xM },
    { lbl: "N", px: nPxX, py: nPxY, col: "#7C3AED", ph: omega * t - kWave * xN },
  ].forEach((pt) => {
    ctx.fillStyle = pt.col;
    ctx.beginPath();
    ctx.arc(pt.px, pt.py, 7, 0, Math.PI * 2);
    ctx.fill();
    ctx.strokeStyle = "#FFFFFF";
    ctx.lineWidth = 2;
    ctx.stroke();
    ctx.fillStyle = pt.col;
    ctx.font = "bold 12px 'JetBrains Mono', monospace";
    ctx.fillText(pt.lbl, pt.px - 4, pt.py + 20);

    if (pt.lbl === "M") {
      const vSign = -Math.sin(pt.ph);
      const aSign = -Math.cos(pt.ph);
      const drawMiniVec = (vx: number, vy: number, color: string, txt: string) => {
        const len = Math.hypot(vx, vy);
        if (len < 6) return;
        const x2 = pt.px + vx;
        const y2 = pt.py + vy;
        const ang = Math.atan2(vy, vx);
        ctx.save();
        ctx.strokeStyle = color;
        ctx.fillStyle = color;
        ctx.lineWidth = 2.4;
        ctx.beginPath();
        ctx.moveTo(pt.px, pt.py);
        ctx.lineTo(x2, y2);
        ctx.stroke();
        ctx.beginPath();
        ctx.moveTo(x2, y2);
        ctx.lineTo(x2 - 7 * Math.cos(ang - 0.45), y2 - 7 * Math.sin(ang - 0.45));
        ctx.lineTo(x2 - 7 * Math.cos(ang + 0.45), y2 - 7 * Math.sin(ang + 0.45));
        ctx.closePath();
        ctx.fill();
        ctx.font = "bold 10px 'JetBrains Mono', monospace";
        ctx.fillText(txt, x2 + 4, y2 + (vy >= 0 ? 10 : -4));
        ctx.restore();
      };
      if (waveForm === "transverse") {
        drawMiniVec(0, -vSign * 36, "#10B981", "v⃗");
        drawMiniVec(0, -aSign * 36, "#DC2626", "a⃗");
      } else {
        drawMiniVec(vSign * 36, -18, "#10B981", "v⃗");
        drawMiniVec(aSign * 36, 18, "#DC2626", "a⃗");
      }
    }
  });

  if (lambdaProp <= totalDistM - 0.5) {
    const x1 = toPxX(1.0);
    const x2 = toPxX(1.0 + lambdaProp);
    const by = 24;
    ctx.strokeStyle = "#0F172A";
    ctx.lineWidth = 1.5;
    ctx.beginPath();
    ctx.moveTo(x1, by);
    ctx.lineTo(x2, by);
    ctx.moveTo(x1, by - 4);
    ctx.lineTo(x1, by + 4);
    ctx.moveTo(x2, by - 4);
    ctx.lineTo(x2, by + 4);
    ctx.stroke();
    ctx.fillStyle = "#0F172A";
    ctx.font = "bold 11px 'JetBrains Mono', monospace";
    ctx.fillText(`λ = ${lambdaProp.toFixed(2)} m`, (x1 + x2) / 2 - 30, by - 7);
  }
}

function renderWaterInterference(ctx: CanvasRenderingContext2D, p: WaveRenderParams): void {
  const { w, h, t, srcSepCm, waterLambdaCm, oppositePhase, probeM, showHyperbolas, showWaveCrests, waterOffscreenRef } = p;
  const metrics = getWaterTankMetrics(w, h, srcSepCm);
  const fieldW = Math.min(360, Math.max(200, Math.round(w * 0.48)));
  const fieldH = Math.max(120, Math.round(fieldW * (h / Math.max(1, w))));
  const fSpanYCm = WATER_SPAN_X_CM * (fieldH / fieldW);
  const kW = (2 * Math.PI) / Math.max(0.4, waterLambdaCm);
  const omegaW = 4.6;

  if (
    !waterOffscreenRef.current ||
    waterOffscreenRef.current.canvas.width !== fieldW ||
    waterOffscreenRef.current.canvas.height !== fieldH
  ) {
    const offCanvas = document.createElement("canvas");
    offCanvas.width = fieldW;
    offCanvas.height = fieldH;
    const octx = offCanvas.getContext("2d");
    if (octx) {
      const img = octx.createImageData(fieldW, fieldH);
      const nPix = fieldW * fieldH;
      waterOffscreenRef.current = {
        canvas: offCanvas,
        ctx: octx,
        img,
        lutKey: "",
        cos1: new Float32Array(nPix),
        sin1: new Float32Array(nPix),
        cos2: new Float32Array(nPix),
        sin2: new Float32Array(nPix),
        att1: new Float32Array(nPix),
        att2: new Float32Array(nPix),
      };
    }
  }

  const buf = waterOffscreenRef.current;
  if (buf) {
    const curLutKey = `${fieldW}x${fieldH}-${srcSepCm.toFixed(2)}-${waterLambdaCm.toFixed(2)}`;
    if (buf.lutKey !== curLutKey) {
      buf.lutKey = curLutKey;
      let idx = 0;
      for (let py = 0; py < fieldH; py++) {
        const yCm = ((py + 0.5) / fieldH - 0.5) * fSpanYCm;
        const dy2 = yCm * yCm;
        for (let px = 0; px < fieldW; px++) {
          const xCm = ((px + 0.5) / fieldW - 0.5) * WATER_SPAN_X_CM;
          const dx1 = xCm - metrics.s1XCm;
          const dx2 = xCm - metrics.s2XCm;
          const r1Cm = Math.sqrt(dx1 * dx1 + dy2);
          const r2Cm = Math.sqrt(dx2 * dx2 + dy2);
          const a1 = kW * r1Cm;
          const a2 = kW * r2Cm;
          buf.cos1[idx] = Math.cos(a1);
          buf.sin1[idx] = Math.sin(a1);
          buf.cos2[idx] = Math.cos(a2);
          buf.sin2[idx] = Math.sin(a2);
          buf.att1[idx] = 1 / Math.sqrt(1 + 0.055 * r1Cm);
          buf.att2[idx] = 1 / Math.sqrt(1 + 0.055 * r2Cm);
          idx++;
        }
      }
    }

    const cosWt = Math.cos(omegaW * t);
    const sinWt = Math.sin(omegaW * t);
    const phaseSign = oppositePhase ? -1 : 1;
    const dArr = buf.img.data;
    const totalPix = fieldW * fieldH;
    for (let pix = 0; pix < totalPix; pix++) {
      const y1 = (cosWt * buf.cos1[pix] + sinWt * buf.sin1[pix]) * buf.att1[pix];
      const y2 = (cosWt * buf.cos2[pix] + sinWt * buf.sin2[pix]) * buf.att2[pix] * phaseSign;
      const ampSum = (y1 + y2) * 0.58;
      const u = Math.max(0, Math.min(1, (ampSum + 1) * 0.5));
      const idx = pix * 4;
      if (u < 0.5) {
        const s = u * 2;
        dArr[idx] = (8 + s * (20 - 8)) | 0;
        dArr[idx + 1] = (47 + s * (126 - 47)) | 0;
        dArr[idx + 2] = (94 + s * (196 - 94)) | 0;
      } else {
        const s = (u - 0.5) * 2;
        dArr[idx] = (20 + s * (224 - 20)) | 0;
        dArr[idx + 1] = (126 + s * (247 - 126)) | 0;
        dArr[idx + 2] = (196 + s * (255 - 196)) | 0;
      }
      dArr[idx + 3] = 255;
    }
    buf.ctx.putImageData(buf.img, 0, 0);
    ctx.save();
    ctx.imageSmoothingEnabled = true;
    ctx.drawImage(buf.canvas, 0, 0, w, h);
    ctx.restore();
  }

  const pS1 = metrics.cmToPx(metrics.s1XCm, 0);
  const pS2 = metrics.cmToPx(metrics.s2XCm, 0);

  if (showWaveCrests) {
    const lamPx = waterLambdaCm * metrics.pxPerCm;
    const maxR = Math.hypot(w, h) * 0.7;
    const shift1 = (((omegaW * t) / (2 * Math.PI)) % 1) * lamPx;
    const shift2 = (((omegaW * t + (oppositePhase ? Math.PI : 0)) / (2 * Math.PI)) % 1) * lamPx;
    ctx.save();
    ctx.lineWidth = 1.2;
    for (let r = shift1; r < maxR; r += lamPx) {
      ctx.strokeStyle = "rgba(251, 146, 60, 0.34)";
      ctx.beginPath();
      ctx.arc(pS1.x, pS1.y, r, 0, Math.PI * 2);
      ctx.stroke();
    }
    for (let r = shift2; r < maxR; r += lamPx) {
      ctx.strokeStyle = "rgba(186, 230, 253, 0.34)";
      ctx.beginPath();
      ctx.arc(pS2.x, pS2.y, r, 0, Math.PI * 2);
      ctx.stroke();
    }
    ctx.restore();
  }

  if (showHyperbolas) {
    const maxOrderM = Math.floor((srcSepCm - 0.08) / (waterLambdaCm * 0.5));
    ctx.save();
    for (let m = -maxOrderM; m <= maxOrderM; m++) {
      const delta = m * (waterLambdaCm * 0.5);
      const isHalf = Math.abs(m) % 2 === 1;
      const isMaxima = oppositePhase ? isHalf : !isHalf;
      ctx.strokeStyle = isMaxima ? "rgba(254, 240, 138, 0.88)" : "rgba(15, 23, 42, 0.62)";
      ctx.lineWidth = m === 0 && isMaxima ? 2.2 : isMaxima ? 1.55 : 1.25;
      ctx.setLineDash(isMaxima ? [] : [5, 4]);
      ctx.beginPath();
      let labelX = 0;
      let hasLabel = false;

      if (m === 0) {
        const pTop = metrics.cmToPx(0, -metrics.spanYCm * 0.5);
        const pBot = metrics.cmToPx(0, metrics.spanYCm * 0.5);
        ctx.moveTo(pTop.x, pTop.y);
        ctx.lineTo(pBot.x, pBot.y);
        labelX = pTop.x;
        hasLabel = true;
      } else {
        const aH = Math.abs(delta) * 0.5;
        const cH = srcSepCm * 0.5;
        const bH = Math.sqrt(Math.max(1e-4, cH * cH - aH * aH));
        const sgn = delta > 0 ? -1 : 1;
        let first = true;
        for (let u = -2.35; u <= 2.35; u += 0.06) {
          const xCm = sgn * aH * Math.cosh(u);
          const yCm = bH * Math.sinh(u);
          const pt = metrics.cmToPx(xCm, yCm);
          if (first) {
            ctx.moveTo(pt.x, pt.y);
            first = false;
          } else {
            ctx.lineTo(pt.x, pt.y);
          }
        }
        const yLabelCm = -metrics.spanYCm * 0.42;
        const xLabelCm = sgn * aH * Math.sqrt(1 + (yLabelCm * yLabelCm) / (bH * bH));
        const ptL = metrics.cmToPx(xLabelCm, yLabelCm);
        if (ptL.x > 26 && ptL.x < w - 26) {
          labelX = ptL.x;
          hasLabel = true;
        }
      }
      ctx.stroke();

      if (isMaxima && hasLabel && Math.abs(m) <= 8) {
        ctx.setLineDash([]);
        const kVal = oppositePhase ? (m > 0 ? (m - 1) / 2 + 0.5 : (m + 1) / 2 - 0.5) : m / 2;
        const txt = kVal === 0 ? "k=0" : `${kVal > 0 ? "+" : ""}${Number.isInteger(kVal) ? kVal : kVal.toFixed(1)}`;
        ctx.font = "bold 9.5px 'JetBrains Mono', monospace";
        const tw = ctx.measureText(txt).width + 6;
        ctx.fillStyle = "rgba(15, 23, 42, 0.72)";
        ctx.fillRect(labelX - tw / 2, 6, tw, 14);
        ctx.fillStyle = "#FEF08A";
        ctx.fillText(txt, labelX - tw / 2 + 3, 16);
      }
    }
    ctx.restore();
  }

  const buoyYCm = metrics.spanYCm * 0.25;
  const buoyD1 = Math.hypot(0 - metrics.s1XCm, buoyYCm);
  const buoyD2 = Math.hypot(0 - metrics.s2XCm, buoyYCm);
  const buoyDisp =
    0.5 *
    (Math.cos(omegaW * t - kW * buoyD1) +
      Math.cos(omegaW * t - kW * buoyD2 + (oppositePhase ? Math.PI : 0)));
  const pBuoy = metrics.cmToPx(0, buoyYCm);
  ctx.save();
  ctx.fillStyle = "#FACC15";
  ctx.strokeStyle = "#92400E";
  ctx.lineWidth = 1.8;
  ctx.beginPath();
  ctx.arc(pBuoy.x, pBuoy.y - buoyDisp * 4.5, 5.8 + buoyDisp * 1.1, 0, Math.PI * 2);
  ctx.fill();
  ctx.stroke();
  ctx.fillStyle = "rgba(15, 23, 42, 0.76)";
  ctx.fillRect(pBuoy.x + 8, pBuoy.y - 9, 58, 15);
  ctx.fillStyle = "#FEF08A";
  ctx.font = "bold 9.5px 'Be Vietnam Pro', sans-serif";
  ctx.fillText("Phao vàng", pBuoy.x + 12, pBuoy.y + 2);
  ctx.restore();

  const mx = probeM.xNorm * w;
  const my = probeM.yNorm * h;
  const mXCmNow = (probeM.xNorm - 0.5) * metrics.spanXCm;
  const mYCmNow = (probeM.yNorm - 0.5) * metrics.spanYCm;
  const d1Now = Math.hypot(mXCmNow - metrics.s1XCm, mYCmNow);
  const d2Now = Math.hypot(mXCmNow - metrics.s2XCm, mYCmNow);

  ctx.save();
  ctx.strokeStyle = "rgba(255, 255, 255, 0.85)";
  ctx.lineWidth = 1.6;
  ctx.setLineDash([5, 4]);
  ctx.beginPath();
  ctx.moveTo(pS1.x, pS1.y);
  ctx.lineTo(mx, my);
  ctx.lineTo(pS2.x, pS2.y);
  ctx.stroke();
  ctx.restore();

  [
    { label: "S₁", x: pS1.x, y: pS1.y, fill: "#F97316" },
    { label: "S₂", x: pS2.x, y: pS2.y, fill: "#0284C7" },
  ].forEach((s) => {
    ctx.fillStyle = s.fill;
    ctx.beginPath();
    ctx.arc(s.x, s.y, 9, 0, Math.PI * 2);
    ctx.fill();
    ctx.strokeStyle = "#FFFFFF";
    ctx.lineWidth = 2;
    ctx.stroke();
    ctx.fillStyle = "#FFFFFF";
    ctx.font = "bold 10px 'JetBrains Mono', monospace";
    ctx.fillText(s.label, s.x - 6, s.y + 3.5);
  });

  ctx.fillStyle = "#10B981";
  ctx.beginPath();
  ctx.arc(mx, my, 8, 0, Math.PI * 2);
  ctx.fill();
  ctx.strokeStyle = "#FFFFFF";
  ctx.lineWidth = 2.2;
  ctx.stroke();

  const badgeTxt = `M (kéo): Δd = ${((d2Now - d1Now) / Math.max(0.2, waterLambdaCm)).toFixed(2)}λ`;
  ctx.font = "bold 10.5px 'JetBrains Mono', monospace";
  const bw = ctx.measureText(badgeTxt).width + 12;
  const bx = Math.max(8, Math.min(w - bw - 8, mx + 12));
  const by = Math.max(24, Math.min(h - 24, my - 18));
  ctx.fillStyle = "rgba(15, 23, 42, 0.84)";
  ctx.fillRect(bx, by, bw, 19);
  ctx.strokeStyle = "#34D399";
  ctx.lineWidth = 1;
  ctx.strokeRect(bx, by, bw, 19);
  ctx.fillStyle = "#ECFDF5";
  ctx.fillText(badgeTxt, bx + 6, by + 13);
}

function renderYoungCanvas(ctx: CanvasRenderingContext2D, p: WaveRenderParams): void {
  const { w, h, lightNm, slitAMm, screenDM, screenXMm, fringeI } = p;
  const [rC, gC, bC] = wavelengthToRGB(lightNm);
  const rgbStr = `rgb(${rC},${gC},${bC})`;
  const slitX = w * 0.16;
  const scrX = w * 0.66;
  const cy = h * 0.5;
  const slitGapPx = Math.min(46, Math.max(18, slitAMm * 18));

  const xLimitMm = 8.0;
  const scrH = h - 56;
  const targetPxY = cy - (screenXMm / xLimitMm) * (scrH / 2);

  ctx.fillStyle = "#334155";
  ctx.fillRect(slitX - 4, 24, 8, cy - slitGapPx - 28);
  ctx.fillRect(slitX - 4, cy - slitGapPx + 5, 8, slitGapPx * 2 - 10);
  ctx.fillRect(slitX - 4, cy + slitGapPx + 5, 8, h - 24 - (cy + slitGapPx + 5));

  ctx.fillStyle = "#0F172A";
  ctx.font = "bold 11px 'JetBrains Mono', monospace";
  ctx.fillText(`F₁`, slitX - 24, cy - slitGapPx + 4);
  ctx.fillText(`F₂`, slitX - 24, cy + slitGapPx + 4);
  ctx.fillText(`a = ${slitAMm.toFixed(1)}mm`, slitX - 30, h - 10);
  ctx.fillText(`D = ${screenDM.toFixed(1)}m`, (slitX + scrX) / 2 - 22, h - 10);

  ctx.strokeStyle = `rgba(${rC},${gC},${bC},0.35)`;
  ctx.lineWidth = 2;
  ctx.beginPath();
  ctx.moveTo(slitX, cy - slitGapPx);
  ctx.lineTo(scrX, targetPxY);
  ctx.moveTo(slitX, cy + slitGapPx);
  ctx.lineTo(scrX, targetPxY);
  ctx.stroke();

  ctx.save();
  ctx.strokeStyle = "#CBD5E1";
  ctx.setLineDash([4, 4]);
  ctx.beginPath();
  ctx.moveTo(20, cy);
  ctx.lineTo(scrX + 20, cy);
  ctx.stroke();
  ctx.restore();

  const panelX = scrX + 16;
  const panelW = w - panelX - 24;
  ctx.fillStyle = "#0F172A";
  ctx.fillRect(panelX, 24, panelW, scrH);

  for (let py = 0; py < scrH; py += 2) {
    const xMm = ((cy - (24 + py)) / (scrH / 2)) * xLimitMm;
    const intensity = Math.cos((Math.PI * xMm) / Math.max(0.1, fringeI)) ** 2;
    ctx.fillStyle = `rgba(${rC},${gC},${bC},${intensity.toFixed(3)})`;
    ctx.fillRect(panelX + 2, 24 + py, panelW - 4, 2);
  }

  ctx.strokeStyle = "#FFFFFF";
  ctx.lineWidth = 2;
  ctx.beginPath();
  ctx.moveTo(panelX - 6, targetPxY);
  ctx.lineTo(panelX + panelW + 4, targetPxY);
  ctx.stroke();

  ctx.fillStyle = "#0F172A";
  ctx.font = "bold 11px 'Be Vietnam Pro', sans-serif";
  ctx.fillText(`Màn hứng vân (i = ${fringeI.toFixed(2)} mm)`, panelX, 16);
  ctx.fillStyle = rgbStr;
  ctx.fillRect(panelX - 4, 24, 4, scrH);
}

function renderStandingWave(ctx: CanvasRenderingContext2D, p: WaveRenderParams): void {
  const { w, h, t, stringLenM, fixedEnds, standingInfo } = p;
  const padL = 38;
  const padR = 38;
  const usableW = Math.max(120, w - padL - padR);
  const cy = h * 0.5;
  const maxAmpPx = Math.min(72, h * 0.28) * standingInfo.resonanceFactor;
  const kStand = (2 * Math.PI) / Math.max(0.05, standingInfo.lambdaS);
  const omegaVis = 8.0;

  ctx.fillStyle = "#334155";
  ctx.fillRect(padL - 8, cy - 34, 8, 68);
  if (fixedEnds === 2) {
    ctx.fillRect(w - padR, cy - 34, 8, 68);
  } else {
    ctx.strokeStyle = "#94A3B8";
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(w - padR, cy - 58);
    ctx.lineTo(w - padR, cy + 58);
    ctx.stroke();
  }

  const kMode = (standingInfo.kLoops * Math.PI) / Math.max(0.2, stringLenM);
  const evalStandingU = (xm: number, timeCosVal: number) => {
    const base = maxAmpPx * Math.sin(kMode * xm) * timeCosVal;
    if (standingInfo.isResonant) return base;
    const envFactor = fixedEnds === 2 ? Math.sin((Math.PI * xm) / stringLenM) : Math.sin((0.5 * Math.PI * xm) / stringLenM);
    return base + 10 * envFactor * Math.sin(kStand * xm - omegaVis * t);
  };

  ctx.save();
  ctx.strokeStyle = standingInfo.isResonant ? "rgba(249, 115, 22, 0.35)" : "rgba(148, 163, 184, 0.3)";
  ctx.setLineDash([4, 4]);
  ctx.lineWidth = 1.5;
  for (const sgn of [1, -1]) {
    ctx.beginPath();
    for (let px = padL; px <= w - padR; px += 2) {
      const xm = ((px - padL) / usableW) * stringLenM;
      const env = sgn * maxAmpPx * Math.abs(Math.sin(kMode * xm));
      const py = cy - env;
      if (px === padL) ctx.moveTo(px, py);
      else ctx.lineTo(px, py);
    }
    ctx.stroke();
  }
  ctx.restore();

  ctx.strokeStyle = standingInfo.isResonant ? "#F97316" : "#64748B";
  ctx.lineWidth = 3;
  ctx.beginPath();
  const timeCos = Math.cos(omegaVis * t);
  for (let px = padL; px <= w - padR; px += 2) {
    const xm = ((px - padL) / usableW) * stringLenM;
    const u = evalStandingU(xm, timeCos);
    const py = cy - u;
    if (px === padL) ctx.moveTo(px, py);
    else ctx.lineTo(px, py);
  }
  ctx.stroke();

  if (fixedEnds === 1) {
    const endPy = cy - evalStandingU(stringLenM, timeCos);
    ctx.fillStyle = "#F97316";
    ctx.strokeStyle = "#FFFFFF";
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.arc(w - padR, endPy, 6.5, 0, Math.PI * 2);
    ctx.fill();
    ctx.stroke();
  }

  const halfLoopLen = stringLenM / Math.max(0.5, standingInfo.kLoops);
  const nodeCount = standingInfo.nodes;
  for (let idx = 0; idx < nodeCount; idx++) {
    const xm = idx * halfLoopLen;
    if (xm <= stringLenM + 1e-4) {
      const px = padL + (xm / stringLenM) * usableW;
      ctx.fillStyle = standingInfo.isResonant ? "#DC2626" : "rgba(220, 38, 38, 0.45)";
      ctx.beginPath();
      ctx.arc(px, cy, 5, 0, Math.PI * 2);
      ctx.fill();
    }
  }
  const antCount = standingInfo.antinodes;
  for (let idx = 0; idx < antCount; idx++) {
    const xm = (idx + 0.5) * halfLoopLen;
    if (xm <= stringLenM + 1e-4) {
      const px = padL + (xm / stringLenM) * usableW;
      const uAnt = evalStandingU(xm, timeCos);
      const pyAnt = cy - uAnt;
      ctx.fillStyle = standingInfo.isResonant ? "#10B981" : "rgba(16, 185, 129, 0.45)";
      ctx.beginPath();
      ctx.arc(px, pyAnt, 5, 0, Math.PI * 2);
      ctx.fill();
      if (idx === 0 && Math.abs(uAnt) > 6) {
        const ay = uAnt > 0 ? 30 : -30;
        ctx.strokeStyle = "#DC2626";
        ctx.fillStyle = "#DC2626";
        ctx.lineWidth = 2.4;
        ctx.beginPath();
        ctx.moveTo(px, pyAnt);
        ctx.lineTo(px, pyAnt + ay);
        ctx.stroke();
        ctx.font = "bold 10px 'JetBrains Mono', monospace";
        ctx.fillText("a⃗", px + 5, pyAnt + ay);
      }
    }
  }

  ctx.fillStyle = "#0F172A";
  ctx.font = "bold 11px 'Be Vietnam Pro', sans-serif";
  ctx.fillText(
    standingInfo.isResonant
      ? `CỘNG HƯỞNG SÓNG DỪNG! (${standingInfo.antinodes} bụng, ${standingInfo.nodes} nút)`
      : `Chưa khớp bước sóng dừng (lệch tần số cộng hưởng!) — chỉnh f hoặc bấm nút k bên trên`,
    14,
    20
  );
}

export function renderWaveFrame(ctx: CanvasRenderingContext2D, p: WaveRenderParams): void {
  ctx.clearRect(0, 0, p.w, p.h);
  ctx.fillStyle = "#FFFFFF";
  ctx.fillRect(0, 0, p.w, p.h);

  if (p.mode === "prop") {
    renderPropWave(ctx, p);
  } else if (p.mode === "water") {
    renderWaterInterference(ctx, p);
  } else if (p.mode === "young") {
    renderYoungCanvas(ctx, p);
  } else {
    renderStandingWave(ctx, p);
  }
}
