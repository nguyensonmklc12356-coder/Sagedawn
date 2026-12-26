import React, { useEffect, useMemo, useRef, useState } from "react";
import { syncCanvasSize, useContainerSize } from "./canvasUtils";

type SweepMode = "none" | "probe" | "lambda" | "a" | "D";

interface YoungInterferenceLabProps {
  lightNm: number;
  setLightNm: (v: number) => void;
  slitAMm: number;
  setSlitAMm: (v: number) => void;
  screenDM: number;
  setScreenDM: (v: number) => void;
  screenXMm: number;
  setScreenXMm: (v: number) => void;
  isWhiteLight: boolean;
  setIsWhiteLight: (v: boolean) => void;
  running: boolean;
  onToggleRunning: () => void;
  resetSignal: number;
}

const X_MAX_MM = 10.0;
const C_LIGHT = 3e8;
const FIELD_W = 240;
const FIELD_H = 120;

export function youngWavelengthToRgb(nm: number): [number, number, number] {
  let r = 0;
  let g = 0;
  let b = 0;
  if (nm >= 380 && nm < 440) {
    r = -(nm - 440) / (440 - 380);
    b = 1;
  } else if (nm >= 440 && nm < 490) {
    g = (nm - 440) / (490 - 440);
    b = 1;
  } else if (nm >= 490 && nm < 510) {
    g = 1;
    b = -(nm - 510) / (510 - 490);
  } else if (nm >= 510 && nm < 580) {
    r = (nm - 510) / (580 - 510);
    g = 1;
  } else if (nm >= 580 && nm < 645) {
    r = 1;
    g = -(nm - 645) / (645 - 580);
  } else if (nm >= 645 && nm <= 760) {
    r = 1;
  }
  let factor = 1.0;
  if (nm >= 380 && nm < 420) factor = 0.35 + (0.65 * (nm - 380)) / 40;
  else if (nm > 700 && nm <= 760) factor = 0.35 + (0.65 * (760 - nm)) / 60;
  const gamma = 0.8;
  const adj = (c: number) => (c <= 0 ? 0 : Math.round(255 * Math.pow(c * factor, gamma)));
  return [adj(r), adj(g), adj(b)];
}

const WHITE_SPECTRUM = Array.from({ length: 37 }, (_, i) => {
  const nm = 390 + i * 10;
  return { nm, rgb: youngWavelengthToRgb(nm) };
});

function getColorNameVi(nm: number, isWhite: boolean): string {
  if (isWhite) return "Ánh sáng trắng";
  if (nm < 435) return "Ánh sáng tím";
  if (nm < 465) return "Ánh sáng chàm";
  if (nm < 500) return "Ánh sáng lam";
  if (nm < 565) return "Ánh sáng lục";
  if (nm < 595) return "Ánh sáng vàng";
  if (nm < 630) return "Ánh sáng cam";
  return "Ánh sáng đỏ";
}

function drawRoundedRect(ctx: CanvasRenderingContext2D, x: number, y: number, w: number, h: number, r: number) {
  const rad = Math.min(r, w / 2, h / 2);
  ctx.beginPath();
  ctx.moveTo(x + rad, y);
  ctx.lineTo(x + w - rad, y);
  ctx.quadraticCurveTo(x + w, y, x + w, y + rad);
  ctx.lineTo(x + w, y + h - rad);
  ctx.quadraticCurveTo(x + w, y + h, x + w - rad, y + h);
  ctx.lineTo(x + rad, y + h);
  ctx.quadraticCurveTo(x, y + h, x, y + h - rad);
  ctx.lineTo(x, y + rad);
  ctx.quadraticCurveTo(x, y, x + rad, y);
  ctx.closePath();
}

export const YoungInterferenceLab: React.FC<YoungInterferenceLabProps> = ({
  lightNm,
  setLightNm,
  slitAMm,
  setSlitAMm,
  screenDM,
  setScreenDM,
  screenXMm,
  setScreenXMm,
  isWhiteLight,
  setIsWhiteLight,
  running,
  onToggleRunning,
  resetSignal,
}) => {
  const [animSpeed, setAnimSpeed] = useState(1.0);
  const [sweepMode, setSweepMode] = useState<SweepMode>("none");
  const [showWaveField, setShowWaveField] = useState(true);
  const [showWaves, setShowWaves] = useState(true);
  const [showRays, setShowRays] = useState(true);
  const [showRuler, setShowRuler] = useState(true);
  const [showLabels, setShowLabels] = useState(true);

  const diagramWrapRef = useRef<HTMLDivElement | null>(null);
  const diagramCanvasRef = useRef<HTMLCanvasElement | null>(null);
  const oscWrapRef = useRef<HTMLDivElement | null>(null);
  const oscCanvasRef = useRef<HTMLCanvasElement | null>(null);
  const screenWrapRef = useRef<HTMLDivElement | null>(null);
  const screenCanvasRef = useRef<HTMLCanvasElement | null>(null);

  const diagramSize = useContainerSize(diagramWrapRef);
  const oscSize = useContainerSize(oscWrapRef);
  const screenSize = useContainerSize(screenWrapRef);

  const wavePhaseRef = useRef(0);
  const sweepTimeRef = useRef(0);
  const dragDiagramRef = useRef(false);
  const dragScreenRef = useRef(false);

  const offscreenRef = useRef<{ canvas: HTMLCanvasElement; ctx: CanvasRenderingContext2D; imgData: ImageData } | null>(
    null
  );
  if (!offscreenRef.current && typeof document !== "undefined") {
    const fc = document.createElement("canvas");
    fc.width = FIELD_W;
    fc.height = FIELD_H;
    const fctx = fc.getContext("2d");
    if (fctx) {
      offscreenRef.current = { canvas: fc, ctx: fctx, imgData: fctx.createImageData(FIELD_W, FIELD_H) };
    }
  }

  useEffect(() => {
    wavePhaseRef.current = 0;
    sweepTimeRef.current = 0;
    setSweepMode("none");
  }, [resetSignal]);

  const fringeI = useMemo(() => ((lightNm * 1e-3) * screenDM) / Math.max(0.2, slitAMm), [lightNm, screenDM, slitAMm]);

  const probeInfo = useMemo(() => {
    const ratio = screenXMm / Math.max(0.05, fringeI);
    const deltaDUm = (slitAMm * screenXMm) / Math.max(0.2, screenDM);
    const intensity = isWhiteLight
      ? WHITE_SPECTRUM.reduce((acc, s) => {
          const iL = ((s.nm / 1000) * screenDM) / Math.max(0.2, slitAMm);
          return acc + Math.cos((Math.PI * screenXMm) / iL) ** 2;
        }, 0) / WHITE_SPECTRUM.length
      : Math.cos((Math.PI * screenXMm) / Math.max(0.05, fringeI)) ** 2;

    let badgeText = "Vị trí trung gian";
    let badgeTone: "bright" | "dark" | "mid" | "white" = "mid";
    if (isWhiteLight) {
      badgeText = Math.abs(screenXMm) < 0.1 ? "Vân trung tâm trắng" : "Quang phổ giao thoa";
      badgeTone = "white";
    } else {
      const nearestInt = Math.round(ratio);
      const nearestHalf = Math.floor(ratio) + 0.5;
      if (Math.abs(ratio - nearestInt) <= 0.08) {
        badgeText = nearestInt === 0 ? "Vân sáng trung tâm (k = 0)" : `Vân sáng bậc ${Math.abs(nearestInt)} (k = ${nearestInt})`;
        badgeTone = "bright";
      } else if (Math.abs(ratio - nearestHalf) <= 0.08) {
        const darkOrder = nearestHalf > 0 ? Math.ceil(nearestHalf) : Math.ceil(Math.abs(nearestHalf));
        badgeText = `Vân tối thứ ${darkOrder}`;
        badgeTone = "dark";
      }
    }
    return {
      ratio,
      deltaDUm,
      phasePi: 2 * ratio,
      intensityPct: Math.round(intensity * 100),
      badgeText,
      badgeTone,
      freq14: C_LIGHT / (lightNm * 1e-9) / 1e14,
      colorName: getColorNameVi(lightNm, isWhiteLight),
      rgb: isWhiteLight ? ([230, 244, 255] as [number, number, number]) : youngWavelengthToRgb(lightNm),
    };
  }, [screenXMm, fringeI, slitAMm, screenDM, lightNm, isWhiteLight]);

  const getDiagramGeometry = (w: number, h: number) => {
    const srcX = Math.max(40, w * 0.08);
    const barrierX = Math.max(125, w * 0.30);
    const dFrac = (screenDM - 0.5) / (3.0 - 0.5);
    const screenX = w * (0.60 + Math.max(0, Math.min(1, dFrac)) * 0.27);
    const centerY = h * 0.5;
    const aFrac = (slitAMm - 0.2) / (3.0 - 0.2);
    const slitHalfGap = 12 + Math.max(0, Math.min(1, aFrac)) * 34;
    const f1Y = centerY - slitHalfGap;
    const f2Y = centerY + slitHalfGap;
    const screenHalfH = Math.min(h * 0.42, 122);
    const probeY = centerY - (screenXMm / X_MAX_MM) * screenHalfH;
    return { srcX, barrierX, screenX, centerY, slitHalfGap, f1Y, f2Y, screenHalfH, probeY };
  };

  const liveRef = useRef({
    running,
    animSpeed,
    sweepMode,
    lightNm,
    slitAMm,
    screenDM,
    screenXMm,
    isWhiteLight,
    fringeI,
    showWaveField,
    showWaves,
    showRays,
    showRuler,
    showLabels,
    diagramSize,
    oscSize,
    screenSize,
    setLightNm,
    setSlitAMm,
    setScreenDM,
    setScreenXMm,
    setIsWhiteLight,
    getDiagramGeometry,
  });
  liveRef.current = {
    running,
    animSpeed,
    sweepMode,
    lightNm,
    slitAMm,
    screenDM,
    screenXMm,
    isWhiteLight,
    fringeI,
    showWaveField,
    showWaves,
    showRays,
    showRuler,
    showLabels,
    diagramSize,
    oscSize,
    screenSize,
    setLightNm,
    setSlitAMm,
    setScreenDM,
    setScreenXMm,
    setIsWhiteLight,
    getDiagramGeometry,
  };

  // Animation loop driving all 3 canvases at 60 FPS + optional auto-sweep.
  // Reads live physics parameters/setters from liveRef so auto-sweep does not tear down rAF every frame.
  useEffect(() => {
    let rafId = 0;
    let lastTs = performance.now();

    const drawAll = (now: number) => {
      const {
        running,
        animSpeed,
        sweepMode,
        lightNm,
        slitAMm,
        screenDM,
        screenXMm,
        isWhiteLight,
        fringeI,
        showWaveField,
        showWaves,
        showRays,
        showRuler,
        showLabels,
        diagramSize,
        oscSize,
        screenSize,
        setLightNm,
        setSlitAMm,
        setScreenDM,
        setScreenXMm,
        setIsWhiteLight,
        getDiagramGeometry,
      } = liveRef.current;

      const dt = Math.min(0.05, Math.max(0, (now - lastTs) / 1000));
      lastTs = now;

      if (running) {
        wavePhaseRef.current += dt * 1.45 * animSpeed;
        if (sweepMode !== "none") {
          sweepTimeRef.current += dt * animSpeed;
          const s = 0.5 - 0.5 * Math.cos(sweepTimeRef.current * 0.75);
          if (sweepMode === "probe") {
            setScreenXMm(Number(((s * 2 - 1) * 5.0).toFixed(2)));
          } else if (sweepMode === "lambda") {
            setIsWhiteLight(false);
            setLightNm(Math.round(390 + s * (750 - 390)));
          } else if (sweepMode === "a") {
            setSlitAMm(Number((0.4 + s * (2.0 - 0.4)).toFixed(2)));
          } else if (sweepMode === "D") {
            setScreenDM(Number((0.8 + s * (3.2 - 0.8)).toFixed(2)));
          }
        }
      }

      const rgb = isWhiteLight ? ([225, 240, 255] as [number, number, number]) : youngWavelengthToRgb(lightNm);
      const rgbStr = `${rgb[0]}, ${rgb[1]}, ${rgb[2]}`;
      const omegaT = wavePhaseRef.current * 2 * Math.PI;

      // 1. DIAGRAM CANVAS
      const dCanvas = diagramCanvasRef.current;
      if (dCanvas && diagramSize.width > 0) {
        const ctx = syncCanvasSize(dCanvas, diagramSize.width, diagramSize.height);
        if (ctx) {
          const w = diagramSize.width;
          const h = diagramSize.height;
          const g = getDiagramGeometry(w, h);

          ctx.fillStyle = "#020617";
          ctx.fillRect(0, 0, w, h);

          ctx.strokeStyle = "rgba(51, 65, 85, 0.22)";
          ctx.lineWidth = 1;
          for (let gx = 24; gx < w; gx += 28) {
            ctx.beginPath();
            ctx.moveTo(gx, 0);
            ctx.lineTo(gx, h);
            ctx.stroke();
          }
          for (let gy = 24; gy < h; gy += 28) {
            ctx.beginPath();
            ctx.moveTo(0, gy);
            ctx.lineTo(w, gy);
            ctx.stroke();
          }

          // Offscreen real-time 2D interference field
          if (showWaveField && offscreenRef.current) {
            const { canvas: fCanvas, ctx: fCtx, imgData } = offscreenRef.current;
            const data = imgData.data;
            const sx = FIELD_W / w;
            const sy = FIELD_H / h;
            const srcFx = g.srcX * sx;
            const srcFy = g.centerY * sy;
            const barFx = g.barrierX * sx;
            const scrFx = g.screenX * sx;
            const f1Fy = g.f1Y * sy;
            const f2Fy = g.f2Y * sy;

            const iScreenPx = Math.max(5, (fringeI / X_MAX_MM) * g.screenHalfH) * sy;
            const dWorldFx = Math.max(12, scrFx - barFx);
            const aWorldFy = Math.max(4, f2Fy - f1Fy);
            const envLambdaFx = (iScreenPx * aWorldFy) / dWorldFx;
            const kEnv = (2 * Math.PI) / Math.max(2.2, envLambdaFx);
            const propLambdaPx = (11 + ((lightNm - 380) / 380) * 10) * sx;
            const kProp = (2 * Math.PI) / Math.max(3, propLambdaPx);

            for (let py = 0; py < FIELD_H; py++) {
              const rowOff = py * FIELD_W * 4;
              for (let px = 0; px < FIELD_W; px++) {
                const idx = rowOff + px * 4;
                let amp = 0;
                if (px > srcFx && px < barFx - 1) {
                  const dx0 = px - srcFx;
                  const dy0 = py - srcFy;
                  const coneHalfH = 4 * sy + ((dx0 / Math.max(1, barFx - srcFx)) * (g.slitHalfGap + 18) * sy);
                  if (Math.abs(dy0) <= coneHalfH) {
                    const r0 = Math.hypot(dx0, dy0);
                    const edgeFade = 1 - Math.pow(Math.abs(dy0) / coneHalfH, 3);
                    const wave = Math.sin(kProp * r0 - omegaT);
                    amp = Math.max(0, wave * 0.5 + 0.5) * 0.55 * edgeFade;
                  }
                } else if (px > barFx + 1 && px < scrFx) {
                  const dx1 = px - barFx;
                  const dy1 = py - f1Fy;
                  const dy2 = py - f2Fy;
                  const r1 = Math.hypot(dx1, dy1);
                  const r2 = Math.hypot(dx1, dy2);
                  const env = Math.cos(0.5 * kEnv * (r2 - r1));
                  const carrier = Math.sin(0.5 * kProp * (r1 + r2) - omegaT);
                  const atten = 1 / (1 + 0.004 * (r1 + r2));
                  const waveVal = env * carrier * atten;
                  const energy = env * env * atten;
                  amp = Math.min(1, energy * 0.72 + Math.max(0, waveVal) * 0.45);
                }

                if (amp > 0.01) {
                  data[idx] = Math.min(255, Math.round(rgb[0] * amp));
                  data[idx + 1] = Math.min(255, Math.round(rgb[1] * amp));
                  data[idx + 2] = Math.min(255, Math.round(rgb[2] * amp));
                  data[idx + 3] = Math.min(240, Math.round(amp * 230));
                } else {
                  data[idx] = 0;
                  data[idx + 1] = 0;
                  data[idx + 2] = 0;
                  data[idx + 3] = 0;
                }
              }
            }
            fCtx.putImageData(imgData, 0, 0);
            ctx.save();
            ctx.imageSmoothingEnabled = true;
            ctx.drawImage(fCanvas, 0, 0, w, h);
            ctx.restore();
          }

          // Expanding circular ripples from source & F1, F2
          const visualLambda = 13 + ((lightNm - 380) / 380) * 13;
          if (showWaves) {
            const phaseOffset = (wavePhaseRef.current % 1) * visualLambda;
            ctx.save();
            ctx.beginPath();
            ctx.moveTo(g.srcX, g.centerY - 4);
            ctx.lineTo(g.barrierX - 2, g.f1Y - 16);
            ctx.lineTo(g.barrierX - 2, g.f2Y + 16);
            ctx.lineTo(g.srcX, g.centerY + 4);
            ctx.closePath();
            ctx.clip();
            ctx.lineWidth = 1.25;
            for (let rIn = phaseOffset; rIn < g.barrierX - g.srcX + visualLambda; rIn += visualLambda) {
              ctx.strokeStyle = `rgba(${rgbStr}, 0.38)`;
              ctx.beginPath();
              ctx.arc(g.srcX, g.centerY, rIn, -0.55, 0.55);
              ctx.stroke();
            }
            ctx.restore();

            ctx.save();
            ctx.beginPath();
            ctx.rect(g.barrierX + 2, 6, Math.max(10, g.screenX - g.barrierX - 4), h - 12);
            ctx.clip();
            const maxR = Math.hypot(g.screenX - g.barrierX, g.screenHalfH + g.slitHalfGap) + visualLambda;
            ctx.lineWidth = 1.15;
            for (let r = phaseOffset; r < maxR; r += visualLambda) {
              const alpha = Math.max(0.08, 0.45 * (1 - r / (maxR * 1.1)));
              ctx.strokeStyle = `rgba(${rgbStr}, ${alpha.toFixed(3)})`;
              ctx.beginPath();
              ctx.arc(g.barrierX, g.f1Y, r, -Math.PI * 0.48, Math.PI * 0.48);
              ctx.stroke();
              ctx.beginPath();
              ctx.arc(g.barrierX, g.f2Y, r, -Math.PI * 0.48, Math.PI * 0.48);
              ctx.stroke();
            }
            ctx.restore();
          }

          // Optical center axis
          ctx.save();
          ctx.setLineDash([5, 5]);
          ctx.strokeStyle = "rgba(148, 163, 184, 0.4)";
          ctx.lineWidth = 1;
          ctx.beginPath();
          ctx.moveTo(g.srcX, g.centerY);
          ctx.lineTo(g.screenX + 18, g.centerY);
          ctx.stroke();
          ctx.restore();

          // Source lamp F
          ctx.fillStyle = "#1e293b";
          ctx.strokeStyle = "#64748b";
          ctx.lineWidth = 1.5;
          drawRoundedRect(ctx, g.srcX - 28, g.centerY - 12, 28, 24, 5);
          ctx.fill();
          ctx.stroke();

          ctx.fillStyle = `rgb(${rgbStr})`;
          ctx.beginPath();
          ctx.arc(g.srcX, g.centerY, 4.5, 0, Math.PI * 2);
          ctx.fill();

          ctx.fillStyle = "#cbd5e1";
          ctx.font = "600 11px 'Be Vietnam Pro', sans-serif";
          ctx.textAlign = "center";
          ctx.fillText("Nguồn F", g.srcX - 12, g.centerY + 26);

          // Double slit barrier F1, F2
          const slitOpen = 4.5;
          ctx.strokeStyle = "#94a3b8";
          ctx.lineWidth = 5;
          ctx.beginPath();
          ctx.moveTo(g.barrierX, 14);
          ctx.lineTo(g.barrierX, g.f1Y - slitOpen);
          ctx.moveTo(g.barrierX, g.f1Y + slitOpen);
          ctx.lineTo(g.barrierX, g.f2Y - slitOpen);
          ctx.moveTo(g.barrierX, g.f2Y + slitOpen);
          ctx.lineTo(g.barrierX, h - 14);
          ctx.stroke();

          ctx.fillStyle = `rgb(${rgbStr})`;
          ctx.beginPath();
          ctx.arc(g.barrierX, g.f1Y, 3.2, 0, Math.PI * 2);
          ctx.arc(g.barrierX, g.f2Y, 3.2, 0, Math.PI * 2);
          ctx.fill();

          ctx.fillStyle = "#f8fafc";
          ctx.font = "600 11px 'JetBrains Mono', monospace";
          ctx.textAlign = "right";
          ctx.fillText("F₁", g.barrierX - 8, g.f1Y + 4);
          ctx.fillText("F₂", g.barrierX - 8, g.f2Y + 4);

          const dimAX = g.barrierX - 24;
          ctx.strokeStyle = "#38bdf8";
          ctx.lineWidth = 1.2;
          ctx.beginPath();
          ctx.moveTo(dimAX, g.f1Y);
          ctx.lineTo(dimAX, g.f2Y);
          ctx.moveTo(dimAX - 3, g.f1Y);
          ctx.lineTo(dimAX + 3, g.f1Y);
          ctx.moveTo(dimAX - 3, g.f2Y);
          ctx.lineTo(dimAX + 3, g.f2Y);
          ctx.stroke();
          ctx.fillStyle = "#38bdf8";
          ctx.textAlign = "right";
          ctx.fillText(`a=${slitAMm.toFixed(1)}mm`, dimAX - 4, g.centerY + 4);

          // Animated sinusoidal rays d1 & d2 to probe M (A)
          if (showRays) {
            const deltaPhi = (2 * Math.PI * screenXMm) / Math.max(0.05, fringeI);
            const rayWaveLen = 22;
            const dxR = g.screenX - g.barrierX;
            const len1 = Math.hypot(dxR, g.probeY - g.f1Y);
            const len2 = Math.hypot(dxR, g.probeY - g.f2Y);
            const p1 = (2 * Math.PI * len1) / rayWaveLen - omegaT;
            const p2 = (2 * Math.PI * len2) / rayWaveLen - (omegaT - deltaPhi);

            const drawRay = (x1: number, y1: number, x2: number, y2: number, ph: number, col: string) => {
              const dx = x2 - x1;
              const dy = y2 - y1;
              const len = Math.hypot(dx, dy);
              if (len < 5) return;
              const ux = dx / len;
              const uy = dy / len;
              const nx = -uy;
              const ny = ux;
              ctx.strokeStyle = "rgba(251, 191, 36, 0.25)";
              ctx.lineWidth = 1;
              ctx.beginPath();
              ctx.moveTo(x1, y1);
              ctx.lineTo(x2, y2);
              ctx.stroke();

              ctx.strokeStyle = col;
              ctx.lineWidth = 1.8;
              ctx.beginPath();
              const steps = Math.max(40, Math.floor(len / 2.5));
              for (let i = 0; i <= steps; i++) {
                const s = (i / steps) * len;
                const env = Math.min(1, s / 16) * Math.min(1, (len - s) / 10);
                const offset = Math.sin((2 * Math.PI * s) / rayWaveLen - ph) * 5.2 * env;
                const px = x1 + ux * s + nx * offset;
                const py = y1 + uy * s + ny * offset;
                if (i === 0) ctx.moveTo(px, py);
                else ctx.lineTo(px, py);
              }
              ctx.stroke();
            };

            drawRay(g.barrierX, g.f1Y, g.screenX, g.probeY, p1, "rgba(56, 189, 248, 0.94)");
            drawRay(g.barrierX, g.f2Y, g.screenX, g.probeY, p2, "rgba(232, 121, 249, 0.94)");

            ctx.fillStyle = "#7dd3fc";
            ctx.font = "600 11px 'Be Vietnam Pro', sans-serif";
            ctx.textAlign = "center";
            ctx.fillText("d₁", (g.barrierX + g.screenX) * 0.52, (g.f1Y + g.probeY) * 0.5 - 9);
            ctx.fillStyle = "#f0abfc";
            ctx.fillText("d₂", (g.barrierX + g.screenX) * 0.52, (g.f2Y + g.probeY) * 0.5 + 15);
          }

          // Vertical observation screen E
          const stripW = 12;
          for (let py = -g.screenHalfH; py <= g.screenHalfH; py += 1) {
            const xMm = -(py / g.screenHalfH) * X_MAX_MM;
            let cr = 0;
            let cg = 0;
            let cb = 0;
            if (isWhiteLight) {
              for (const s of WHITE_SPECTRUM) {
                const iL = ((s.nm / 1000) * screenDM) / Math.max(0.2, slitAMm);
                const vW = Math.cos((Math.PI * xMm) / iL) ** 2;
                cr += s.rgb[0] * vW;
                cg += s.rgb[1] * vW;
                cb += s.rgb[2] * vW;
              }
              const sc = 3.2 / WHITE_SPECTRUM.length;
              cr = Math.min(255, Math.round(cr * sc));
              cg = Math.min(255, Math.round(cg * sc));
              cb = Math.min(255, Math.round(cb * sc));
            } else {
              const valM = Math.cos((Math.PI * xMm) / Math.max(0.05, fringeI)) ** 2;
              cr = Math.round(rgb[0] * valM);
              cg = Math.round(rgb[1] * valM);
              cb = Math.round(rgb[2] * valM);
            }
            ctx.fillStyle = `rgb(${cr},${cg},${cb})`;
            ctx.fillRect(g.screenX, g.centerY + py, stripW, 1.5);
          }

          ctx.strokeStyle = "#64748b";
          ctx.lineWidth = 1.5;
          ctx.strokeRect(g.screenX, g.centerY - g.screenHalfH, stripW, g.screenHalfH * 2);

          ctx.fillStyle = "#e2e8f0";
          ctx.font = "600 11px 'Be Vietnam Pro', sans-serif";
          ctx.textAlign = "center";
          ctx.fillText("Màn E", g.screenX + stripW / 2, g.centerY - g.screenHalfH - 7);
          ctx.fillStyle = "#94a3b8";
          ctx.textAlign = "left";
          ctx.fillText("O", g.screenX + stripW + 6, g.centerY + 4);

          // Probe dot M
          ctx.fillStyle = "#fbbf24";
          ctx.strokeStyle = "#0f172a";
          ctx.lineWidth = 2;
          ctx.beginPath();
          ctx.arc(g.screenX, g.probeY, 6, 0, Math.PI * 2);
          ctx.fill();
          ctx.stroke();

          ctx.fillStyle = "#fde68a";
          ctx.font = "700 12px 'Be Vietnam Pro', sans-serif";
          ctx.textAlign = "left";
          ctx.fillText("M", g.screenX + stripW + 7, g.probeY + 4);

          // Distance D bracket
          const dimDY = h - 16;
          ctx.strokeStyle = "#38bdf8";
          ctx.lineWidth = 1.2;
          ctx.beginPath();
          ctx.moveTo(g.barrierX, dimDY);
          ctx.lineTo(g.screenX, dimDY);
          ctx.moveTo(g.barrierX + 6, dimDY - 3);
          ctx.lineTo(g.barrierX, dimDY);
          ctx.lineTo(g.barrierX + 6, dimDY + 3);
          ctx.moveTo(g.screenX - 6, dimDY - 3);
          ctx.lineTo(g.screenX, dimDY);
          ctx.lineTo(g.screenX - 6, dimDY + 3);
          ctx.stroke();

          const dText = `D = ${screenDM.toFixed(1)} m`;
          const tw = ctx.measureText(dText).width;
          const midDX = (g.barrierX + g.screenX) / 2;
          ctx.fillStyle = "#020617";
          ctx.fillRect(midDX - tw / 2 - 5, dimDY - 8, tw + 10, 15);
          ctx.fillStyle = "#38bdf8";
          ctx.textAlign = "center";
          ctx.fillText(dText, midDX, dimDY + 4);
        }
      }

      // 2. OSCILLOSCOPE CANVAS u1, u2, u = u1 + u2
      const oCanvas = oscCanvasRef.current;
      if (oCanvas && oscSize.width > 0) {
        const ctx = syncCanvasSize(oCanvas, oscSize.width, oscSize.height);
        if (ctx) {
          const w = oscSize.width;
          const h = oscSize.height;
          ctx.fillStyle = "#020617";
          ctx.fillRect(0, 0, w, h);

          const padL = 36;
          const padR = 84;
          const plotW = Math.max(80, w - padL - padR);
          const cy = h * 0.5;
          const ampSingle = h * 0.19;

          ctx.strokeStyle = "rgba(51, 65, 85, 0.5)";
          ctx.lineWidth = 1;
          ctx.beginPath();
          ctx.moveTo(padL, cy);
          ctx.lineTo(padL + plotW, cy);
          ctx.stroke();

          ctx.save();
          ctx.setLineDash([4, 4]);
          ctx.strokeStyle = "rgba(51, 65, 85, 0.35)";
          ctx.beginPath();
          ctx.moveTo(padL, cy - ampSingle * 2);
          ctx.lineTo(padL + plotW, cy - ampSingle * 2);
          ctx.moveTo(padL, cy + ampSingle * 2);
          ctx.lineTo(padL + plotW, cy + ampSingle * 2);
          ctx.stroke();
          ctx.restore();

          ctx.fillStyle = "#64748b";
          ctx.font = "500 10px 'JetBrains Mono', monospace";
          ctx.textAlign = "right";
          ctx.fillText("+2A", padL - 5, cy - ampSingle * 2 + 4);
          ctx.fillText("0", padL - 5, cy + 3);
          ctx.fillText("-2A", padL - 5, cy + ampSingle * 2 + 3);

          const deltaPhi = (2 * Math.PI * screenXMm) / Math.max(0.05, fringeI);
          const cyclesVisible = 3.5;

          ctx.save();
          ctx.setLineDash([5, 3]);
          ctx.strokeStyle = "rgba(56, 189, 248, 0.8)";
          ctx.lineWidth = 1.5;
          ctx.beginPath();
          for (let px = 0; px <= plotW; px++) {
            const theta = (px / plotW) * cyclesVisible * 2 * Math.PI - omegaT;
            const y = cy - Math.cos(theta) * ampSingle;
            if (px === 0) ctx.moveTo(padL + px, y);
            else ctx.lineTo(padL + px, y);
          }
          ctx.stroke();

          ctx.strokeStyle = "rgba(232, 121, 249, 0.8)";
          ctx.beginPath();
          for (let px = 0; px <= plotW; px++) {
            const theta = (px / plotW) * cyclesVisible * 2 * Math.PI - omegaT;
            const y = cy - Math.cos(theta - deltaPhi) * ampSingle;
            if (px === 0) ctx.moveTo(padL + px, y);
            else ctx.lineTo(padL + px, y);
          }
          ctx.stroke();
          ctx.restore();

          ctx.strokeStyle = "#fbbf24";
          ctx.lineWidth = 2.4;
          ctx.beginPath();
          let lastU1 = 0;
          let lastU2 = 0;
          let lastSum = 0;
          for (let px = 0; px <= plotW; px++) {
            const theta = (px / plotW) * cyclesVisible * 2 * Math.PI - omegaT;
            const u1 = Math.cos(theta);
            const u2 = Math.cos(theta - deltaPhi);
            const sum = u1 + u2;
            const y = cy - sum * ampSingle;
            if (px === 0) ctx.moveTo(padL + px, y);
            else ctx.lineTo(padL + px, y);
            if (px === plotW) {
              lastU1 = u1;
              lastU2 = u2;
              lastSum = sum;
            }
          }
          ctx.stroke();

          const meterX = padL + plotW + 34;
          ctx.strokeStyle = "#334155";
          ctx.lineWidth = 2;
          ctx.beginPath();
          ctx.moveTo(meterX, cy - ampSingle * 2);
          ctx.lineTo(meterX, cy + ampSingle * 2);
          ctx.stroke();

          ctx.fillStyle = "#38bdf8";
          ctx.beginPath();
          ctx.arc(meterX - 10, cy - lastU1 * ampSingle, 3.5, 0, Math.PI * 2);
          ctx.fill();
          ctx.fillStyle = "#e879f9";
          ctx.beginPath();
          ctx.arc(meterX + 10, cy - lastU2 * ampSingle, 3.5, 0, Math.PI * 2);
          ctx.fill();
          ctx.fillStyle = "#fbbf24";
          ctx.beginPath();
          ctx.arc(meterX, cy - lastSum * ampSingle, 5.5, 0, Math.PI * 2);
          ctx.fill();

          const ampResult = Math.abs(2 * Math.cos(deltaPhi / 2));
          ctx.fillStyle = "#e2e8f0";
          ctx.font = "600 10px 'Be Vietnam Pro', sans-serif";
          ctx.textAlign = "center";
          ctx.fillText("Tại điểm M", meterX, 14);
          ctx.fillStyle = ampResult > 1.7 ? "#34d399" : ampResult < 0.3 ? "#94a3b8" : "#fcd34d";
          ctx.fillText(`Biên độ: ${ampResult.toFixed(2)}A`, meterX, h - 7);
        }
      }

      // 3. SCREEN FRINGES + RULER + INTENSITY GRAPH
      const sCanvas = screenCanvasRef.current;
      if (sCanvas && screenSize.width > 0) {
        const ctx = syncCanvasSize(sCanvas, screenSize.width, screenSize.height);
        if (ctx) {
          const w = screenSize.width;
          const h = screenSize.height;
          ctx.fillStyle = "#020617";
          ctx.fillRect(0, 0, w, h);

          const pad = 32;
          const usableW = Math.max(40, w - pad * 2);
          const xMmToPx = (xv: number) => pad + ((xv + X_MAX_MM) / (2 * X_MAX_MM)) * usableW;
          const fringeTop = 14;
          const fringeH = Math.floor(h * 0.40);
          const rulerTop = fringeTop + fringeH;
          const rulerH = showRuler ? 26 : 8;
          const graphTop = rulerTop + rulerH + 10;
          const graphH = Math.max(48, h - graphTop - 12);

          for (let px = 0; px < usableW; px++) {
            const xMm = (px / usableW) * (2 * X_MAX_MM) - X_MAX_MM;
            let r = 0;
            let g = 0;
            let b = 0;
            if (isWhiteLight) {
              for (const s of WHITE_SPECTRUM) {
                const iL = ((s.nm / 1000) * screenDM) / Math.max(0.2, slitAMm);
                const val = Math.cos((Math.PI * xMm) / iL) ** 2;
                r += s.rgb[0] * val;
                g += s.rgb[1] * val;
                b += s.rgb[2] * val;
              }
              const scale = 3.1 / WHITE_SPECTRUM.length;
              r = Math.min(255, Math.round(r * scale));
              g = Math.min(255, Math.round(g * scale));
              b = Math.min(255, Math.round(b * scale));
            } else {
              const valM = Math.cos((Math.PI * xMm) / Math.max(0.05, fringeI)) ** 2;
              const disp = Math.pow(valM, 0.85);
              r = Math.round(rgb[0] * disp);
              g = Math.round(rgb[1] * disp);
              b = Math.round(rgb[2] * disp);
            }
            ctx.fillStyle = `rgb(${r},${g},${b})`;
            ctx.fillRect(pad + px, fringeTop, 1.5, fringeH);
          }

          ctx.strokeStyle = "#334155";
          ctx.lineWidth = 1;
          ctx.strokeRect(pad, fringeTop, usableW, fringeH);

          if (showLabels && !isWhiteLight) {
            const maxK = Math.floor(X_MAX_MM / Math.max(0.05, fringeI));
            const stepK = Math.max(1, Math.ceil((26 / usableW) * (2 * X_MAX_MM) / Math.max(0.05, fringeI)));
            ctx.font = "600 10px 'JetBrains Mono', monospace";
            ctx.textAlign = "center";
            for (let kk = -maxK; kk <= maxK; kk += stepK) {
              const cx = xMmToPx(kk * fringeI);
              if (cx < pad + 12 || cx > pad + usableW - 12) continue;
              const lbl = kk === 0 ? "O (k=0)" : `${kk > 0 ? "+" : ""}${kk}`;
              const lw = ctx.measureText(lbl).width + 8;
              ctx.fillStyle = "rgba(15,23,42,0.82)";
              ctx.fillRect(cx - lw / 2, fringeTop + 4, lw, 15);
              ctx.fillStyle = kk === 0 ? "#fde047" : "#e2e8f0";
              ctx.fillText(lbl, cx, fringeTop + 15);
            }
          } else if (showLabels && isWhiteLight) {
            const cx0 = xMmToPx(0);
            ctx.font = "600 10px 'Be Vietnam Pro', sans-serif";
            ctx.textAlign = "center";
            ctx.fillStyle = "rgba(15,23,42,0.85)";
            ctx.fillRect(cx0 - 44, fringeTop + 4, 88, 15);
            ctx.fillStyle = "#ffffff";
            ctx.fillText("Vân trung tâm O", cx0, fringeTop + 15);
          }

          if (showRuler) {
            ctx.fillStyle = "#0f172a";
            ctx.fillRect(pad, rulerTop, usableW, rulerH);
            ctx.strokeStyle = "#334155";
            ctx.strokeRect(pad, rulerTop, usableW, rulerH);
            ctx.strokeStyle = "#94a3b8";
            ctx.fillStyle = "#cbd5e1";
            ctx.font = "500 10px 'JetBrains Mono', monospace";
            ctx.textAlign = "center";
            for (let mm = -X_MAX_MM; mm <= X_MAX_MM + 0.001; mm += 0.5) {
              const cxR = xMmToPx(mm);
              const isMajor = Math.abs(mm - Math.round(mm)) < 0.01;
              const isEven = Math.abs(mm % 2) < 0.01;
              const tickH = isMajor ? (isEven ? 10 : 7) : 4;
              ctx.beginPath();
              ctx.moveTo(cxR, rulerTop);
              ctx.lineTo(cxR, rulerTop + tickH);
              ctx.stroke();
              if (isMajor && (isEven || w > 560)) {
                ctx.fillText(mm === 0 ? "0" : `${mm > 0 ? "+" : ""}${Math.round(mm)}`, cxR, rulerTop + 20);
              }
            }
            ctx.fillStyle = "#94a3b8";
            ctx.textAlign = "left";
            ctx.fillText("mm", pad + usableW + 5, rulerTop + 20);
          }

          // Intensity distribution graph I(x)/I_max
          ctx.fillStyle = "#0b1120";
          ctx.fillRect(pad, graphTop, usableW, graphH);
          ctx.strokeStyle = "#1e293b";
          ctx.strokeRect(pad, graphTop, usableW, graphH);

          const plotTop = graphTop + 8;
          const plotBot = graphTop + graphH - 4;
          const plotAmp = plotBot - plotTop;
          ctx.beginPath();
          for (let pxg = 0; pxg <= usableW; pxg++) {
            const xMm = (pxg / usableW) * (2 * X_MAX_MM) - X_MAX_MM;
            let normI = 0;
            if (isWhiteLight) {
              normI =
                WHITE_SPECTRUM.reduce((acc, sw) => {
                  const iLw = ((sw.nm / 1000) * screenDM) / Math.max(0.2, slitAMm);
                  return acc + Math.cos((Math.PI * xMm) / iLw) ** 2;
                }, 0) / WHITE_SPECTRUM.length;
            } else {
              normI = Math.cos((Math.PI * xMm) / Math.max(0.05, fringeI)) ** 2;
            }
            const gy = plotBot - normI * plotAmp;
            if (pxg === 0) ctx.moveTo(pad + pxg, gy);
            else ctx.lineTo(pad + pxg, gy);
          }
          ctx.strokeStyle = isWhiteLight ? "#e2e8f0" : `rgb(${rgbStr})`;
          ctx.lineWidth = 2;
          ctx.stroke();
          ctx.lineTo(pad + usableW, plotBot);
          ctx.lineTo(pad, plotBot);
          ctx.closePath();
          ctx.fillStyle = isWhiteLight ? "rgba(226,232,240,0.12)" : `rgba(${rgbStr}, 0.18)`;
          ctx.fill();

          ctx.fillStyle = "#94a3b8";
          ctx.font = "600 10px 'Be Vietnam Pro', sans-serif";
          ctx.textAlign = "left";
          ctx.fillText("Đồ thị cường độ I(x) / I_max", pad + 6, graphTop + 14);
          ctx.textAlign = "right";
          ctx.fillText("1,0", pad - 4, plotTop + 4);
          ctx.fillText("0", pad - 4, plotBot + 3);

          const probeCx = xMmToPx(screenXMm);
          ctx.save();
          ctx.setLineDash([4, 3]);
          ctx.strokeStyle = "rgba(251, 191, 36, 0.9)";
          ctx.lineWidth = 1.5;
          ctx.beginPath();
          ctx.moveTo(probeCx, fringeTop);
          ctx.lineTo(probeCx, plotBot);
          ctx.stroke();
          ctx.restore();

          const probeNormI = isWhiteLight
            ? WHITE_SPECTRUM.reduce((acc, sw) => {
                const iLw = ((sw.nm / 1000) * screenDM) / Math.max(0.2, slitAMm);
                return acc + Math.cos((Math.PI * screenXMm) / iLw) ** 2;
              }, 0) / WHITE_SPECTRUM.length
            : Math.cos((Math.PI * screenXMm) / Math.max(0.05, fringeI)) ** 2;
          const probeGy = plotBot - probeNormI * plotAmp;
          ctx.fillStyle = "#fbbf24";
          ctx.strokeStyle = "#0f172a";
          ctx.lineWidth = 2;
          ctx.beginPath();
          ctx.arc(probeCx, probeGy, 5, 0, Math.PI * 2);
          ctx.fill();
          ctx.stroke();
        }
      }

      rafId = requestAnimationFrame(drawAll);
    };

    rafId = requestAnimationFrame(drawAll);
    return () => cancelAnimationFrame(rafId);
  }, []);

  const handleDiagramPointer = (clientY: number) => {
    const c = diagramCanvasRef.current;
    if (!c) return;
    if (sweepMode === "probe") setSweepMode("none");
    const rect = c.getBoundingClientRect();
    const g = getDiagramGeometry(rect.width, rect.height);
    const norm = (g.centerY - (clientY - rect.top)) / Math.max(20, g.screenHalfH);
    setScreenXMm(Number(Math.max(-X_MAX_MM, Math.min(X_MAX_MM, norm * X_MAX_MM)).toFixed(2)));
  };

  const handleScreenPointer = (clientX: number) => {
    const c = screenCanvasRef.current;
    if (!c) return;
    if (sweepMode === "probe") setSweepMode("none");
    const rect = c.getBoundingClientRect();
    const pad = 32;
    const usable = Math.max(40, rect.width - pad * 2);
    const raw = ((clientX - rect.left - pad) / usable) * (2 * X_MAX_MM) - X_MAX_MM;
    setScreenXMm(Number(Math.max(-X_MAX_MM, Math.min(X_MAX_MM, raw)).toFixed(2)));
  };

  return (
    <div className="bg-slate-950 text-slate-100 rounded-xl p-2.5 sm:p-3 space-y-3 border border-slate-800 min-w-0">
      {/* Top Toolbar: Auto-Sweep + Speed + Presets */}
      <div className="flex flex-wrap items-center justify-between gap-2 pb-2.5 border-b border-slate-800">
        <div className="flex flex-wrap items-center gap-1.5">
          <span className="inline-flex items-center gap-1.5 text-[11px] font-bold text-sky-300 mr-1">
            <span className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse" />
            Quét động:
          </span>
          {(
            [
              { id: "none", label: "Thủ công" },
              { id: "probe", label: "▶ Quét điểm M" },
              { id: "lambda", label: "▶ Quét màu λ" },
              { id: "a", label: "▶ Quét khe a" },
              { id: "D", label: "▶ Dịch màn D" },
            ] as const
          ).map((sw) => (
            <button
              key={sw.id}
              type="button"
              onClick={() => {
                setSweepMode(sw.id);
                sweepTimeRef.current = 0;
                if (sw.id !== "none" && !running) onToggleRunning();
              }}
              className={`px-2 py-1 rounded-lg text-[11px] font-semibold border transition-colors ${
                sweepMode === sw.id
                  ? "bg-sky-500/25 border-sky-400 text-sky-200"
                  : "bg-slate-900 border-slate-700 text-slate-300 hover:bg-slate-800"
              }`}
            >
              {sw.label}
            </button>
          ))}
        </div>

        <div className="flex items-center gap-2 text-[11px]">
          <span className="text-slate-400">Tốc độ sóng:</span>
          {[0.5, 1.0, 1.8].map((sp) => (
            <button
              key={sp}
              type="button"
              onClick={() => setAnimSpeed(sp)}
              className={`px-2 py-0.5 rounded font-mono-num border ${
                animSpeed === sp
                  ? "bg-sky-500 text-slate-950 border-sky-400 font-bold"
                  : "bg-slate-900 text-slate-300 border-slate-700"
              }`}
            >
              {sp}x
            </button>
          ))}
        </div>
      </div>

      {/* Main Grid: 3 Synchronized Canvases + Live Probe Inspector */}
      <div className="grid lg:grid-cols-12 gap-3 items-start">
        <div className="lg:col-span-8 space-y-2.5">
          {/* Card 1: 2D Wave Interference Field */}
          <div className="rounded-xl border border-slate-800 bg-slate-900/70 overflow-hidden">
            <div className="px-3 py-1.5 border-b border-slate-800 flex flex-wrap items-center justify-between gap-2 text-[11px]">
              <span className="font-bold text-sky-300">1. Trường giao thoa sóng 2D động từ hai khe F₁, F₂</span>
              <div className="flex flex-wrap items-center gap-2 text-slate-300">
                <label className="inline-flex items-center gap-1 cursor-pointer">
                  <input type="checkbox" checked={showWaveField} onChange={(e) => setShowWaveField(e.target.checked)} className="accent-sky-400" />
                  Trường sóng 2D
                </label>
                <label className="inline-flex items-center gap-1 cursor-pointer">
                  <input type="checkbox" checked={showWaves} onChange={(e) => setShowWaves(e.target.checked)} className="accent-sky-400" />
                  Gợn sóng tròn
                </label>
                <label className="inline-flex items-center gap-1 cursor-pointer">
                  <input type="checkbox" checked={showRays} onChange={(e) => setShowRays(e.target.checked)} className="accent-sky-400" />
                  Sóng tia d₁, d₂
                </label>
              </div>
            </div>
            <div ref={diagramWrapRef} className="relative h-[255px] w-full bg-slate-950">
              <canvas
                ref={diagramCanvasRef}
                onPointerDown={(e) => {
                  dragDiagramRef.current = true;
                  handleDiagramPointer(e.clientY);
                }}
                onPointerMove={(e) => dragDiagramRef.current && handleDiagramPointer(e.clientY)}
                onPointerUp={() => { dragDiagramRef.current = false; }}
                onPointerLeave={() => { dragDiagramRef.current = false; }}
                className="w-full h-full block cursor-ns-resize touch-none"
              />
              <div className="pointer-events-none absolute top-2 left-2.5 px-2 py-0.5 rounded bg-slate-900/85 border border-slate-700 text-[10px] text-slate-300">
                Kéo điểm <strong className="text-amber-300">M</strong> dọc màn E để xem sóng trên d₁, d₂ cùng pha hay ngược pha
              </div>
            </div>
          </div>

          {/* Card 2: Oscilloscope u = u1 + u2 */}
          <div className="rounded-xl border border-slate-800 bg-slate-900/70 overflow-hidden">
            <div className="px-3 py-1.5 border-b border-slate-800 flex flex-wrap items-center justify-between gap-2 text-[11px]">
              <span className="font-bold text-amber-300">2. Dao động sóng tổng hợp tại M: u = u₁ + u₂</span>
              <div className="flex items-center gap-3 text-[10px] text-slate-300">
                <span className="inline-flex items-center gap-1"><span className="w-3 h-0.5 bg-sky-400 inline-block" /> u₁ (từ F₁)</span>
                <span className="inline-flex items-center gap-1"><span className="w-3 h-0.5 bg-fuchsia-400 inline-block" /> u₂ (từ F₂)</span>
                <span className="inline-flex items-center gap-1 font-bold text-white"><span className="w-3 h-0.5 bg-amber-400 inline-block" /> u = u₁+u₂</span>
              </div>
            </div>
            <div ref={oscWrapRef} className="h-[128px] w-full bg-slate-950">
              <canvas ref={oscCanvasRef} className="w-full h-full block touch-none" />
            </div>
          </div>

          {/* Card 3: Fringe Pattern + Ruler + I(x) Graph */}
          <div className="rounded-xl border border-slate-800 bg-slate-900/70 overflow-hidden">
            <div className="px-3 py-1.5 border-b border-slate-800 flex flex-wrap items-center justify-between gap-2 text-[11px]">
              <span className="font-bold text-emerald-300">3. Hệ vân trên màn E &amp; Đồ thị cường độ sáng I(x)</span>
              <div className="flex items-center gap-2 text-slate-300">
                <label className="inline-flex items-center gap-1 cursor-pointer">
                  <input type="checkbox" checked={showRuler} onChange={(e) => setShowRuler(e.target.checked)} className="accent-emerald-400" />
                  Thước mm
                </label>
                <label className="inline-flex items-center gap-1 cursor-pointer">
                  <input type="checkbox" checked={showLabels} onChange={(e) => setShowLabels(e.target.checked)} className="accent-emerald-400" />
                  Nhãn bậc k
                </label>
              </div>
            </div>
            <div ref={screenWrapRef} className="h-[205px] w-full bg-slate-950">
              <canvas
                ref={screenCanvasRef}
                onPointerDown={(e) => {
                  dragScreenRef.current = true;
                  handleScreenPointer(e.clientX);
                }}
                onPointerMove={(e) => dragScreenRef.current && handleScreenPointer(e.clientX)}
                onPointerUp={() => { dragScreenRef.current = false; }}
                onPointerLeave={() => { dragScreenRef.current = false; }}
                className="w-full h-full block cursor-ew-resize touch-none"
              />
            </div>
          </div>
        </div>

        {/* Right Analysis & Light Presets Panel */}
        <div className="lg:col-span-4 space-y-3">
          <div className="rounded-xl border border-slate-800 bg-slate-900/80 p-3 space-y-2.5">
            <div className="flex items-center justify-between gap-2">
              <span className="text-xs font-bold text-white">Nguồn sáng đơn sắc / Trắng</span>
              <span className="inline-flex items-center gap-1.5 px-2 py-0.5 rounded-full bg-slate-800 border border-slate-700 text-[11px]">
                <span
                  className="w-2.5 h-2.5 rounded-full"
                  style={{
                    background: isWhiteLight
                      ? "linear-gradient(135deg,#a855f7,#3b82f6,#22c55e,#eab308,#ef4444)"
                      : `rgb(${probeInfo.rgb[0]},${probeInfo.rgb[1]},${probeInfo.rgb[2]})`,
                  }}
                />
                {probeInfo.colorName}
              </span>
            </div>

            <div className="grid grid-cols-2 sm:grid-cols-3 gap-1.5 min-w-0">
              {[
                { val: 650, label: "Đỏ 650nm" },
                { val: 589, label: "Vàng 589nm" },
                { val: 532, label: "Lục 532nm" },
                { val: 450, label: "Lam 450nm" },
                { val: 405, label: "Tím 405nm" },
              ].map((p) => (
                <button
                  key={p.val}
                  type="button"
                  onClick={() => {
                    if (sweepMode === "lambda") setSweepMode("none");
                    setIsWhiteLight(false);
                    setLightNm(p.val);
                  }}
                  className={`py-1.5 px-1 rounded-lg text-[11px] font-semibold border transition-colors ${
                    !isWhiteLight && Math.abs(lightNm - p.val) <= 5
                      ? "bg-sky-500/20 border-sky-400 text-sky-200"
                      : "bg-slate-800/80 border-slate-700 text-slate-300 hover:bg-slate-700"
                  }`}
                >
                  {p.label}
                </button>
              ))}
              <button
                type="button"
                onClick={() => {
                  if (sweepMode === "lambda") setSweepMode("none");
                  setIsWhiteLight(true);
                }}
                className={`py-1.5 px-1 rounded-lg text-[11px] font-semibold border transition-colors ${
                  isWhiteLight
                    ? "bg-indigo-500/25 border-indigo-400 text-indigo-200"
                    : "bg-slate-800/80 border-slate-700 text-slate-300 hover:bg-slate-700"
                }`}
              >
                🌈 AS trắng
              </button>
            </div>
          </div>

          {/* Live Readout Analysis at M */}
          <div className="rounded-xl border border-slate-800 bg-slate-900/80 p-3 space-y-2.5 min-w-0">
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-2 min-w-0">
              <div className="rounded-lg bg-slate-950 border border-slate-800 p-2">
                <div className="text-[10px] text-slate-400">Khoảng vân i = λD/a</div>
                <div className="text-sm font-mono-num font-bold text-emerald-400 mt-0.5">
                  {isWhiteLight ? "Phụ thuộc λ" : `${fringeI.toFixed(3)} mm`}
                </div>
              </div>
              <div className="rounded-lg bg-slate-950 border border-slate-800 p-2">
                <div className="text-[10px] text-slate-400">Tần số f = c/λ</div>
                <div className="text-sm font-mono-num font-bold text-sky-400 mt-0.5">
                  {isWhiteLight ? "3,95–7,89×10¹⁴" : `${probeInfo.freq14.toFixed(2)}×10¹⁴ Hz`}
                </div>
              </div>
            </div>

            <div className="rounded-lg bg-slate-950 border border-slate-800 p-2.5 space-y-2">
              <div className="flex items-center justify-between gap-2">
                <span className="text-xs font-bold text-amber-300">Phân tích tại điểm M</span>
                <span
                  className={`px-2 py-0.5 rounded-full text-[10px] font-bold border ${
                    probeInfo.badgeTone === "bright"
                      ? "bg-emerald-500/20 text-emerald-300 border-emerald-500/40"
                      : probeInfo.badgeTone === "dark"
                        ? "bg-slate-700 text-slate-200 border-slate-500"
                        : probeInfo.badgeTone === "white"
                          ? "bg-indigo-500/20 text-indigo-200 border-indigo-400/40"
                          : "bg-sky-500/20 text-sky-200 border-sky-400/40"
                  }`}
                >
                  {probeInfo.badgeText}
                </span>
              </div>

              <div className="grid grid-cols-2 gap-x-2 gap-y-1.5 text-[11px] min-w-0 break-words">
                <span className="text-slate-400">Tọa độ x:</span>
                <span className="text-right font-mono-num text-white">{screenXMm >= 0 ? "+" : ""}{screenXMm.toFixed(2)} mm</span>
                <span className="text-slate-400">Tỉ số k = x / i:</span>
                <span className="text-right font-mono-num text-white">{isWhiteLight ? "Đa sắc" : probeInfo.ratio.toFixed(2)}</span>
                <span className="text-slate-400">Hiệu đường đi d₂−d₁:</span>
                <span className="text-right font-mono-num text-white">
                  {probeInfo.deltaDUm.toFixed(2)} μm{!isWhiteLight ? ` (${probeInfo.ratio.toFixed(2)}λ)` : ""}
                </span>
                <span className="text-slate-400">Độ lệch pha Δφ:</span>
                <span className="text-right font-mono-num text-white">
                  {isWhiteLight ? "Theo λ" : `${probeInfo.phasePi.toFixed(2)}π rad`}
                </span>
                <span className="text-slate-400">Cường độ sáng I/I_max:</span>
                <span className="text-right font-mono-num font-bold text-amber-300">{probeInfo.intensityPct}%</span>
              </div>

              <div className="pt-1.5 border-t border-slate-800 flex flex-wrap gap-1.5">
                <button
                  type="button"
                  onClick={() => { setSweepMode("none"); setScreenXMm(0); }}
                  className="px-2 py-1 rounded bg-slate-800 hover:bg-slate-700 text-[10px] font-semibold text-slate-200 border border-slate-700"
                >
                  Về tâm O (x=0)
                </button>
                <button
                  type="button"
                  onClick={() => {
                    setSweepMode("none");
                    const k = Math.round(screenXMm / Math.max(0.05, fringeI));
                    setScreenXMm(Number(Math.max(-X_MAX_MM, Math.min(X_MAX_MM, k * fringeI)).toFixed(2)));
                  }}
                  className="px-2 py-1 rounded bg-emerald-500/15 hover:bg-emerald-500/25 text-[10px] font-semibold text-emerald-300 border border-emerald-500/30"
                >
                  Vân sáng gần nhất
                </button>
                <button
                  type="button"
                  onClick={() => {
                    setSweepMode("none");
                    const kHalf = Math.floor(screenXMm / Math.max(0.05, fringeI)) + 0.5;
                    setScreenXMm(Number(Math.max(-X_MAX_MM, Math.min(X_MAX_MM, kHalf * fringeI)).toFixed(2)));
                  }}
                  className="px-2 py-1 rounded bg-slate-800 hover:bg-slate-700 text-[10px] font-semibold text-slate-300 border border-slate-600"
                >
                  Vân tối gần nhất
                </button>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};
