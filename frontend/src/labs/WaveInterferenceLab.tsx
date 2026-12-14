import React, { useEffect, useMemo, useRef, useState } from "react";
import { Box, Layers, Pause, Play, RotateCcw, Sparkles } from "lucide-react";
import { syncCanvasSize, useContainerSize } from "./canvasUtils";
import { MobileLabShell } from "./MobileLabShell";
import { Physics3DViewport } from "./Physics3DViewport";
import { LegendItem, SimulationLegend } from "./SimulationLegend";
import { YoungInterferenceLab } from "./YoungInterferenceLab";

type WaveMode = "prop" | "water" | "young" | "standing";

interface WaveInterferenceLabProps {
  initialConfig: Record<string, unknown>;
  externalParams: Record<string, unknown> | null;
  syncSeq: number;
  onParamsChange?: (params: Record<string, unknown>) => void;
}

function wavelengthToRGB(nm: number): [number, number, number] {
  if (nm < 440) {
    const t = (440 - nm) / (440 - 380);
    return [Math.round(140 * t + 60), 40, 235];
  }
  if (nm < 490) {
    const t = (nm - 440) / 50;
    return [20, Math.round(210 * t), 245];
  }
  if (nm < 510) {
    const t = (510 - nm) / 20;
    return [16, 200, Math.round(220 * t)];
  }
  if (nm < 580) {
    const t = (nm - 510) / 70;
    return [Math.round(245 * t), 210, 20];
  }
  if (nm < 645) {
    const t = (645 - nm) / 65;
    return [245, Math.round(200 * t), 15];
  }
  return [235, 38, 38];
}

function resolveWaveMode(raw: unknown): WaveMode {
  if (raw === "prop" || raw === "water" || raw === "young" || raw === "standing") return raw;
  if (raw === "ripple") return "water";
  return "prop";
}

const WATER_SPAN_X_CM = 26;

function getWaterTankMetrics(w: number, h: number, sepCm: number) {
  const safeW = Math.max(120, w);
  const safeH = Math.max(100, h);
  const pxPerCm = safeW / WATER_SPAN_X_CM;
  const spanYCm = safeH / pxPerCm;
  return {
    spanXCm: WATER_SPAN_X_CM,
    spanYCm,
    pxPerCm,
    s1XCm: -sepCm / 2,
    s2XCm: sepCm / 2,
    cmToPx: (xCm: number, yCm: number) => ({
      x: safeW * 0.5 + xCm * pxPerCm,
      y: safeH * 0.5 + yCm * pxPerCm,
    }),
  };
}

export const WaveInterferenceLab: React.FC<WaveInterferenceLabProps> = ({
  initialConfig,
  externalParams,
  syncSeq,
  onParamsChange,
}) => {
  const [mode, setMode] = useState<WaveMode>(() => resolveWaveMode(initialConfig.mode));
  // Propagation params (Sóng ngang/dọc)
  const [waveForm, setWaveForm] = useState<"transverse" | "longitudinal">(
    (initialConfig.waveForm as "transverse" | "longitudinal") ?? "transverse"
  );
  const [freq, setFreq] = useState(Number(initialConfig.freq ?? 2.0));
  const [speed, setSpeed] = useState(Number(initialConfig.speed ?? 4.0));
  const [probeDist, setProbeDist] = useState(Number(initialConfig.probeDist ?? 2.0));

  // Water interference params
  const [srcSepCm, setSrcSepCm] = useState(Number(initialConfig.srcSepCm ?? 12));
  const [waterLambdaCm, setWaterLambdaCm] = useState(Number(initialConfig.waterLambdaCm ?? 2.5));
  const [oppositePhase, setOppositePhase] = useState(Boolean(initialConfig.oppositePhase ?? false));
  const [probeM, setProbeM] = useState<{ xNorm: number; yNorm: number }>({ xNorm: 0.62, yNorm: 0.34 });

  // Young double slit params
  const [slitAMm, setSlitAMm] = useState(Number(initialConfig.slitAMm ?? 1.0));
  const [screenDM, setScreenDM] = useState(Number(initialConfig.screenDM ?? 2.0));
  const [lightNm, setLightNm] = useState(Number(initialConfig.lightNm ?? 600));
  const [screenXMm, setScreenXMm] = useState(Number(initialConfig.screenXMm ?? 1.2));
  const [isWhiteLight, setIsWhiteLight] = useState(Boolean(initialConfig.isWhiteLight ?? false));
  const [youngResetSeq, setYoungResetSeq] = useState(0);

  // Standing wave params
  const [stringLenM, setStringLenM] = useState(Number(initialConfig.stringLenM ?? 1.2));
  const [fixedEnds, setFixedEnds] = useState<1 | 2>((initialConfig.fixedEnds as 1 | 2) ?? 2);
  const [standSpeed, setStandSpeed] = useState(Number(initialConfig.standSpeed ?? 24));
  const [standFreq, setStandFreq] = useState(Number(initialConfig.standFreq ?? 30));

  const [running, setRunning] = useState(true);
  const [viewDim, setViewDim] = useState<"2d" | "3d">("2d");
  const [focusTopic, setFocusTopic] = useState<string>(String(initialConfig.focusTopic ?? ""));
  const [showHyperbolas, setShowHyperbolas] = useState(true);
  const [showWaveCrests, setShowWaveCrests] = useState(false);

  const wrapRef = useRef<HTMLDivElement | null>(null);
  const canvasRef = useRef<HTMLCanvasElement | null>(null);
  const dragWaterProbeRef = useRef(false);
  const waterOffscreenRef = useRef<{
    canvas: HTMLCanvasElement;
    ctx: CanvasRenderingContext2D;
    img: ImageData;
    lutKey: string;
    cos1: Float32Array;
    sin1: Float32Array;
    cos2: Float32Array;
    sin2: Float32Array;
    att1: Float32Array;
    att2: Float32Array;
  } | null>(null);
  const size = useContainerSize(wrapRef);
  const timeRef = useRef(0);

  const applyConfig = (cfg: Record<string, unknown>) => {
    if (cfg.focusTopic !== undefined) setFocusTopic(String(cfg.focusTopic));
    if (cfg.mode !== undefined) setMode(resolveWaveMode(cfg.mode));
    if (cfg.waveForm) setWaveForm(cfg.waveForm as "transverse" | "longitudinal");
    if (cfg.freq !== undefined) setFreq(Number(cfg.freq));
    if (cfg.speed !== undefined) setSpeed(Number(cfg.speed));
    if (cfg.probeDist !== undefined) setProbeDist(Number(cfg.probeDist));
    if (cfg.srcSepCm !== undefined) setSrcSepCm(Number(cfg.srcSepCm));
    if (cfg.waterLambdaCm !== undefined) setWaterLambdaCm(Number(cfg.waterLambdaCm));
    if (cfg.oppositePhase !== undefined) setOppositePhase(Boolean(cfg.oppositePhase));
    if (cfg.slitAMm !== undefined) setSlitAMm(Number(cfg.slitAMm));
    if (cfg.screenDM !== undefined) setScreenDM(Number(cfg.screenDM));
    if (cfg.lightNm !== undefined) setLightNm(Number(cfg.lightNm));
    if (cfg.screenXMm !== undefined) setScreenXMm(Number(cfg.screenXMm));
    if (cfg.isWhiteLight !== undefined) setIsWhiteLight(Boolean(cfg.isWhiteLight));
    if (cfg.stringLenM !== undefined) setStringLenM(Number(cfg.stringLenM));
    if (cfg.fixedEnds !== undefined) setFixedEnds(Number(cfg.fixedEnds) === 1 ? 1 : 2);
    if (cfg.standSpeed !== undefined) setStandSpeed(Number(cfg.standSpeed));
    if (cfg.standFreq !== undefined) setStandFreq(Number(cfg.standFreq));
    timeRef.current = 0;
  };

  useEffect(() => {
    applyConfig(initialConfig);
  }, [initialConfig]);

  useEffect(() => {
    if (syncSeq > 0 && externalParams) {
      applyConfig(externalParams);
      setRunning(true);
    }
  }, [syncSeq, externalParams]);

  useEffect(() => {
    onParamsChange?.({
      mode,
      waveForm,
      freq,
      speed,
      probeDist,
      srcSepCm,
      waterLambdaCm,
      oppositePhase,
      slitAMm,
      screenDM,
      lightNm,
      screenXMm,
      stringLenM,
      fixedEnds,
      standSpeed,
      standFreq,
    });
  }, [
    mode,
    waveForm,
    freq,
    speed,
    probeDist,
    srcSepCm,
    waterLambdaCm,
    oppositePhase,
    slitAMm,
    screenDM,
    lightNm,
    screenXMm,
    stringLenM,
    fixedEnds,
    standSpeed,
    standFreq,
    onParamsChange,
  ]);

  // Derived quantities
  const lambdaProp = useMemo(() => speed / Math.max(0.2, freq), [speed, freq]);
  const fringeI = useMemo(() => ((lightNm * 1e-3) * screenDM) / Math.max(0.2, slitAMm), [lightNm, screenDM, slitAMm]); // mm

  const standingInfo = useMemo(() => {
    const lambdaS = standSpeed / Math.max(1, standFreq);
    if (fixedEnds === 2) {
      const kExact = (2 * stringLenM) / lambdaS;
      const kRound = Math.max(1, Math.round(kExact));
      const detune = Math.abs(kExact - kRound);
      const isResonant = detune < 0.08;
      return {
        lambdaS,
        kExact,
        kLoops: kRound,
        nodes: kRound + 1,
        antinodes: kRound,
        isResonant,
        resonanceFactor: Math.max(0.18, 1 - detune * 3.5),
      };
    }
    const nHalfOdd = (4 * stringLenM) / lambdaS;
    const kIdx = Math.max(0, Math.round((nHalfOdd - 1) / 2));
    const targetOdd = 2 * kIdx + 1;
    const detune = Math.abs(nHalfOdd - targetOdd) / 2;
    const isResonant = detune < 0.08;
    return {
      lambdaS,
      kExact: nHalfOdd / 2,
      kLoops: kIdx + 0.5,
      nodes: kIdx + 1,
      antinodes: kIdx + 1,
      isResonant,
      resonanceFactor: Math.max(0.18, 1 - detune * 3.5),
    };
  }, [stringLenM, fixedEnds, standSpeed, standFreq]);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = syncCanvasSize(canvas, size.width, size.height);
    if (!ctx) return;

    let animId = 0;
    let lastTs = performance.now();

    const render = (now: number) => {
      const dt = Math.min(0.05, (now - lastTs) / 1000) * (running ? 1 : 0);
      lastTs = now;
      timeRef.current += dt;
      const t = timeRef.current;

      const w = size.width;
      const h = size.height;
      syncCanvasSize(canvas, w, h);

      ctx.clearRect(0, 0, w, h);
      ctx.fillStyle = "#FFFFFF";
      ctx.fillRect(0, 0, w, h);

      if (mode === "prop") {
        // SÓNG NGANG vs SÓNG DỌC + 2 điểm M, N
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

        // Draw continuous wave curve for transverse, or density bands for longitudinal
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

        // Particles along wave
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
            // vertical oscillation guide showing it stays at x = const!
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

        // Points M (at x=1.5m) & N (at x=1.5+probeDist)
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

          // Velocity (green) & Acceleration (red) vectors for element M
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

        // Wavelength bracket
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
      } else if (mode === "water") {
        // GIAO THOA HAI NGUỒN MẶT NƯỚC S1, S2 (Isotropic 1:1 cm-to-px + smooth ocean LUT + exact hyperbolas)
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
            let p = 0;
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
                buf.cos1[p] = Math.cos(a1);
                buf.sin1[p] = Math.sin(a1);
                buf.cos2[p] = Math.cos(a2);
                buf.sin2[p] = Math.sin(a2);
                buf.att1[p] = 1 / Math.sqrt(1 + 0.055 * r1Cm);
                buf.att2[p] = 1 / Math.sqrt(1 + 0.055 * r2Cm);
                p++;
              }
            }
          }

          const cosWt = Math.cos(omegaW * t);
          const sinWt = Math.sin(omegaW * t);
          const phaseSign = oppositePhase ? -1 : 1;
          const dArr = buf.img.data;
          const totalPix = fieldW * fieldH;
          for (let p = 0; p < totalPix; p++) {
            const y1 = (cosWt * buf.cos1[p] + sinWt * buf.sin1[p]) * buf.att1[p];
            const y2 = (cosWt * buf.cos2[p] + sinWt * buf.sin2[p]) * buf.att2[p] * phaseSign;
            const ampSum = (y1 + y2) * 0.58;
            const u = Math.max(0, Math.min(1, (ampSum + 1) * 0.5));
            const idx = p * 4;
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

        // Optional expanding circular wavefront crests from S1 & S2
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

        // Exact Hyperbolic Interference Loci (Constructive = solid gold, Destructive = dashed dark)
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

        // Yellow Floating Buoy demonstrating in-place vertical oscillation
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

        // Probe M + wave paths d1, d2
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

        // S1 (Orange) & S2 (Blue) source markers matching Legend & 3D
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

        // Probe M marker + live Δd badge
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
      } else if (mode === "young") {
        // THÍ NGHIỆM Y-ÂNG GIAO THOA ÁNH SÁNG
        const [rC, gC, bC] = wavelengthToRGB(lightNm);
        const rgbStr = `rgb(${rC},${gC},${bC})`;
        const slitX = w * 0.16;
        const scrX = w * 0.66;
        const cy = h * 0.5;
        const slitGapPx = Math.min(46, Math.max(18, slitAMm * 18));

        // Rays from F1, F2 to target P on screen
        const xLimitMm = 8.0;
        const scrH = h - 56;
        const targetPxY = cy - (screenXMm / xLimitMm) * (scrH / 2);

        // Slit barrier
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

        // Light cone + d1, d2 lines
        ctx.strokeStyle = `rgba(${rC},${gC},${bC},0.35)`;
        ctx.lineWidth = 2;
        ctx.beginPath();
        ctx.moveTo(slitX, cy - slitGapPx);
        ctx.lineTo(scrX, targetPxY);
        ctx.moveTo(slitX, cy + slitGapPx);
        ctx.lineTo(scrX, targetPxY);
        ctx.stroke();

        // Central axis
        ctx.save();
        ctx.strokeStyle = "#CBD5E1";
        ctx.setLineDash([4, 4]);
        ctx.beginPath();
        ctx.moveTo(20, cy);
        ctx.lineTo(scrX + 20, cy);
        ctx.stroke();
        ctx.restore();

        // Fringe intensity pattern rendered on screen panel (right)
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

        // Target marker on screen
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
      } else {
        // SÓNG DỪNG TRÊN DÂY (2 đầu cố định hoặc 1 cố định - 1 tự do)
        const padL = 38;
        const padR = 38;
        const usableW = Math.max(120, w - padL - padR);
        const cy = h * 0.5;
        const maxAmpPx = Math.min(72, h * 0.28) * standingInfo.resonanceFactor;
        const kStand = (2 * Math.PI) / Math.max(0.05, standingInfo.lambdaS);
        const omegaVis = 8.0;

        // Supports
        ctx.fillStyle = "#334155";
        ctx.fillRect(padL - 8, cy - 34, 8, 68);
        if (fixedEnds === 2) {
          ctx.fillRect(w - padR, cy - 34, 8, 68);
        } else {
          // Free end ring rod
          ctx.strokeStyle = "#94A3B8";
          ctx.lineWidth = 2;
          ctx.beginPath();
          ctx.moveTo(w - padR, cy - 58);
          ctx.lineTo(w - padR, cy + 58);
          ctx.stroke();
        }

        // Boundary-locked standing wave (x=0 always clamped; x=L clamped when fixedEnds===2, free ring when fixedEnds===1)
        const kMode = (standingInfo.kLoops * Math.PI) / Math.max(0.2, stringLenM);
        const evalStandingU = (xm: number, timeCosVal: number) => {
          const base = maxAmpPx * Math.sin(kMode * xm) * timeCosVal;
          if (standingInfo.isResonant) return base;
          const envFactor = fixedEnds === 2 ? Math.sin((Math.PI * xm) / stringLenM) : Math.sin((0.5 * Math.PI * xm) / stringLenM);
          return base + 10 * envFactor * Math.sin(kStand * xm - omegaVis * t);
        };

        // Dashed envelope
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

        // Live oscillating string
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

        // Free-end sliding ring on right guide rod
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

        // Mark true physical nodes & antinodes (never place a Red Node on a free end!)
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

      if (running) {
        animId = requestAnimationFrame(render);
      }
    };

    animId = requestAnimationFrame(render);
    return () => cancelAnimationFrame(animId);
  }, [
    mode,
    waveForm,
    freq,
    speed,
    probeDist,
    lambdaProp,
    srcSepCm,
    waterLambdaCm,
    oppositePhase,
    probeM,
    slitAMm,
    screenDM,
    lightNm,
    screenXMm,
    fringeI,
    stringLenM,
    fixedEnds,
    standSpeed,
    standFreq,
    standingInfo,
    running,
    viewDim,
    showHyperbolas,
    showWaveCrests,
    size.width,
    size.height,
  ]);

  // Water probe calculation (exact 1:1 match with 2D water tank geometry)
  const waterMetrics = useMemo(
    () => getWaterTankMetrics(size.width, size.height, srcSepCm),
    [size.width, size.height, srcSepCm]
  );
  const probeMXCm = (probeM.xNorm - 0.5) * waterMetrics.spanXCm;
  const probeMYCm = (probeM.yNorm - 0.5) * waterMetrics.spanYCm;
  const d1Cm = Math.hypot(probeMXCm - waterMetrics.s1XCm, probeMYCm);
  const d2Cm = Math.hypot(probeMXCm - waterMetrics.s2XCm, probeMYCm);
  const deltaRatio = Math.abs(d2Cm - d1Cm) / Math.max(0.2, waterLambdaCm);
  const frac = Math.abs(deltaRatio - Math.round(deltaRatio));
  const halfFrac = Math.abs(deltaRatio - (Math.floor(deltaRatio) + 0.5));
  const waterProbeState = !oppositePhase
    ? frac < 0.14
      ? "CỰC ĐẠI giao thoa"
      : halfFrac < 0.14
        ? "CỰC TIỂU (triệt tiêu)"
        : "Trung gian"
    : halfFrac < 0.14
      ? "CỰC ĐẠI giao thoa (2 nguồn ngược pha)"
      : frac < 0.14
        ? "CỰC TIỂU (2 nguồn ngược pha)"
        : "Trung gian";

  const updateWaterProbeFromClient = (clientX: number, clientY: number) => {
    if (mode !== "water" || !canvasRef.current) return;
    const rect = canvasRef.current.getBoundingClientRect();
    setProbeM({
      xNorm: Math.max(0.04, Math.min(0.96, (clientX - rect.left) / Math.max(1, rect.width))),
      yNorm: Math.max(0.06, Math.min(0.94, (clientY - rect.top) / Math.max(1, rect.height))),
    });
  };

  const snapWaterProbe = (target: "max" | "min") => {
    const signedDelta = d2Cm - d1Cm;
    const ratioSigned = signedDelta / Math.max(0.2, waterLambdaCm);
    const wantHalf = (target === "max" && oppositePhase) || (target === "min" && !oppositePhase);
    let targetRatio = wantHalf ? Math.floor(ratioSigned) + 0.5 : Math.round(ratioSigned);
    const maxAllowedRatio = (srcSepCm - 0.15) / Math.max(0.2, waterLambdaCm);
    if (Math.abs(targetRatio) > maxAllowedRatio) {
      targetRatio = Math.sign(targetRatio || 1) * (wantHalf ? Math.max(0.5, Math.floor(maxAllowedRatio) - 0.5) : Math.floor(maxAllowedRatio));
    }
    const targetDelta = targetRatio * waterLambdaCm;
    let newXCm = 0;
    if (Math.abs(targetDelta) > 1e-4) {
      const aH = Math.abs(targetDelta) * 0.5;
      const cH = srcSepCm * 0.5;
      const bH = Math.sqrt(Math.max(1e-4, cH * cH - aH * aH));
      const sgn = targetDelta > 0 ? -1 : 1;
      newXCm = sgn * aH * Math.sqrt(1 + (probeMYCm * probeMYCm) / (bH * bH));
    }
    const nextXNorm = Math.max(0.05, Math.min(0.95, 0.5 + newXCm / waterMetrics.spanXCm));
    setProbeM((prev) => ({ ...prev, xNorm: nextXNorm }));
  };

  const waveLegend = useMemo<{ formula: string; items: LegendItem[] }>(() => {
    if (mode === "prop") {
      return {
        formula: "λ = v·T = v/f · Δφ = 2πd/λ",
        items: [
          { symbol: "λ (m)", name: "Bước sóng", role: "Quãng đường sóng truyền đi trong một chu kì T (khoảng cách 2 đỉnh sóng liên tiếp cùng pha).", colorClass: "bg-teal-600 text-white border-teal-600" },
          { symbol: "f (Hz), v", name: "Tần số nguồn & Tốc độ truyền sóng", role: "Tần số f phụ thuộc nguồn phát; tốc độ v phụ thuộc môi trường. Tăng f làm bước sóng λ thu ngắn lại.", colorClass: "bg-orange-500 text-white border-orange-500" },
          { symbol: "M, N", name: "Hai phần tử môi trường cách nhau d", role: "Các hạt dao động tại chỗ quanh VTCB với độ lệch pha Δφ = 2πd/λ (truyền năng lượng chứ không truyền vật chất).", colorClass: "bg-purple-600 text-white border-purple-600" },
          { symbol: "v, a", name: "Vận tốc & Gia tốc dao động phần tử", role: "Sóng ngang: dao động lên xuống vuông góc phương truyền; Sóng dọc: nén–dãn dọc phương truyền.", colorClass: "bg-emerald-600 text-white border-emerald-600" },
        ],
      };
    }
    if (mode === "water") {
      return {
        formula: "Cực đại: d₂ − d₁ = kλ · Cực tiểu: (k + ½)λ (cùng pha)",
        items: [
          { symbol: "S₁, S₂", name: "Hai nguồn sóng kết hợp (Cam & Xanh)", role: "Hai cần rung dao động cùng tần số, hiệu pha không đổi phát ra hai hệ sóng tròn lan tỏa trên mặt nước.", colorClass: "bg-orange-500 text-white border-orange-500" },
          { symbol: "Phao vàng", name: "Phần tử nước dao động tại chỗ", role: "Minh họa rõ phân tử nước chỉ nhấp nhô lên–xuống tại chỗ, không bị sóng cuốn đi ngang.", colorClass: "bg-amber-500 text-white border-amber-500" },
          { symbol: "Điểm M", name: "Vị trí khảo sát giao thoa (click 2D)", role: "So sánh hiệu đường đi d₂ − d₁ với bước sóng λ để xác định điểm tăng cường (cực đại) hay triệt tiêu (cực tiểu).", colorClass: "bg-blue-600 text-white border-blue-600" },
          { symbol: "Ngược pha", name: "Đảo trạng thái dao động hai nguồn", role: "Khi 2 nguồn ngược pha, điều kiện cực đại và cực tiểu đổi chỗ cho nhau (trung trực trở thành cực tiểu).", colorClass: "bg-slate-800 text-white border-slate-800" },
        ],
      };
    }
    if (mode === "young") {
      return {
        formula: "i = λD / a · Δd = d₂ − d₁ = ax / D · x_sáng = k·i · x_tối = (k + ½)·i",
        items: [
          { symbol: "F → F₁, F₂", name: "Nguồn sáng & Hai khe kết hợp", role: "Nguồn F phát sóng ánh sáng tới hai khe F₁, F₂ cách nhau khoảng a tạo ra hai nguồn sóng kết hợp cùng tần số, cùng pha.", colorClass: "bg-violet-600 text-white border-violet-600" },
          { symbol: "d₁, d₂, Δd", name: "Hai tia sáng & Hiệu đường đi tới M", role: "Hai sóng truyền dọc d₁, d₂ tới M giao thoa cùng pha (Δd = kλ → tăng cường 2A) hoặc ngược pha (Δd = (k+½)λ → triệt tiêu).", colorClass: "bg-sky-600 text-white border-sky-600" },
          { symbol: "i = λD/a", name: "Khoảng vân & Ảnh hưởng của λ, a, D", role: "Tăng bước sóng λ hoặc khoảng cách màn D làm vân giãn rộng; tăng khoảng cách hai khe a làm hệ vân khít lại.", colorClass: "bg-emerald-600 text-white border-emerald-600" },
          { symbol: "I(x) & M", name: "Đồ thị cường độ sáng & Vị trí M", role: "Cực đại sáng I = I_max tại x = k·i; cực tiểu tối I = 0 tại x = (k + 0,5)·i. Kéo điểm M trên màn để đo trực tiếp.", colorClass: "bg-amber-600 text-white border-amber-600" },
        ],
      };
    }
    return {
      formula: "2 đầu cố định: l = k·(λ/2) · 1 đầu tự do: l = (2k+1)·(λ/4)",
      items: [
        { symbol: "Nút (Đỏ)", name: "Điểm nút sóng luôn đứng yên", role: "Sóng tới và sóng phản xạ luôn ngược pha triệt tiêu nhau (biên độ = 0). Hai nút liên tiếp cách nhau λ/2.", colorClass: "bg-red-600 text-white border-red-600" },
        { symbol: "Bụng sóng", name: "Điểm dao động mạnh nhất (2A)", role: "Sóng tới và sóng phản xạ tăng cường cực đại; nằm chính giữa hai nút liên tiếp.", colorClass: "bg-blue-600 text-white border-blue-600" },
        { symbol: "l (m), f, v", name: "Chiều dài dây, Tần số & Tốc độ truyền", role: "Chỉ những tần số thỏa mãn điều kiện cộng hưởng sóng dừng mới tạo ra k bó sóng nguyên ổn định.", colorClass: "bg-orange-500 text-white border-orange-500" },
        { symbol: "Đầu dây", name: "Điều kiện biên (Cố định / Tự do)", role: "Đầu cố định luôn là Nút sóng; đầu tự do luôn là Bụng sóng.", colorClass: "bg-slate-800 text-white border-slate-800" },
      ],
    };
  }, [mode]);

  return (
    <MobileLabShell
      desktopViewportHeightClass={viewDim === "2d" && mode === "young" ? "lg:h-auto" : "lg:h-[420px]"}
      toolbar={
        <div className="p-3 border-b border-slate-200 bg-slate-50/70 space-y-2 shrink-0">
          <div className="flex items-center justify-between gap-2 flex-wrap">
            <div className="flex items-center gap-1 flex-wrap">
              {[
                { id: "prop" as WaveMode, label: "Sóng ngang / dọc" },
                { id: "water" as WaveMode, label: "Giao thoa mặt nước" },
                { id: "young" as WaveMode, label: "Giao thoa Y-âng" },
                { id: "standing" as WaveMode, label: "Sóng dừng trên dây" },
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
              <button
                type="button"
                onClick={() => setRunning((r) => !r)}
                className="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg bg-slate-900 text-white text-xs font-semibold"
              >
                {running ? <Pause className="w-3.5 h-3.5" /> : <Play className="w-3.5 h-3.5" />}
                {running ? "Dừng" : "Chạy"}
              </button>
              <button
                type="button"
                onClick={() => {
                  timeRef.current = 0;
                  setYoungResetSeq((s) => s + 1);
                }}
                className="p-1.5 rounded-lg border border-slate-200 bg-white hover:bg-slate-100 text-slate-700"
              >
                <RotateCcw className="w-3.5 h-3.5" />
              </button>
            </div>
          </div>

          <div className="text-[11px] font-mono-num text-slate-600 flex items-center justify-between gap-2 flex-wrap">
            {focusTopic === "wave_interference_water" && (
              <div className="w-full flex items-center gap-1.5 pb-1.5 border-b border-slate-200/70 flex-wrap font-sans">
                <span className="text-[10.5px] font-bold uppercase tracking-wide text-indigo-700 bg-indigo-50 border border-indigo-200 px-2 py-0.5 rounded-full">
                  Giao thoa sóng nước
                </span>
                <button
                  type="button"
                  onClick={() => setMode("water")}
                  className={`px-2.5 py-0.5 rounded-lg text-[11px] font-bold border ${
                    mode === "water"
                      ? "bg-indigo-600 text-white border-indigo-600"
                      : "bg-white text-slate-700 border-slate-200 hover:bg-indigo-50"
                  }`}
                >
                  Phần I: Giao thoa sóng mặt nước S₁, S₂
                </button>
                <button
                  type="button"
                  onClick={() => setMode("young")}
                  className={`px-2.5 py-0.5 rounded-lg text-[11px] font-bold border ${
                    mode === "young"
                      ? "bg-violet-600 text-white border-violet-600"
                      : "bg-white text-slate-700 border-slate-200 hover:bg-violet-50"
                  }`}
                >
                  Phần II: Giao thoa ánh sáng (Khe Y-âng)
                </button>
              </div>
            )}

            {focusTopic === "wave_practice" && (
              <div className="w-full flex items-center gap-1.5 pb-1.5 border-b border-slate-200/70 flex-wrap font-sans">
                <span className="text-[10.5px] font-bold uppercase tracking-wide text-amber-800 bg-amber-50 border border-amber-200 px-2 py-0.5 rounded-full">
                  4 Dạng bài tập sóng
                </span>
                <button
                  type="button"
                  onClick={() => applyConfig({ mode: "prop", waveForm: "transverse", freq: 10, speed: 1, probeDist: 0.1 })}
                  className={`px-2 py-0.5 rounded-lg text-[11px] font-semibold border ${
                    mode === "prop" ? "bg-indigo-600 text-white border-indigo-600" : "bg-white text-slate-700 border-slate-200"
                  }`}
                >
                  1. Truyền sóng (v = λf)
                </button>
                <button
                  type="button"
                  onClick={() => applyConfig({ mode: "water", srcSepCm: 10, waterLambdaCm: 2.0, oppositePhase: false })}
                  className={`px-2 py-0.5 rounded-lg text-[11px] font-semibold border ${
                    mode === "water" ? "bg-indigo-600 text-white border-indigo-600" : "bg-white text-slate-700 border-slate-200"
                  }`}
                >
                  2. Giao thoa S₁, S₂
                </button>
                <button
                  type="button"
                  onClick={() => applyConfig({ mode: "young", slitAMm: 1.0, screenDM: 2.0, lightNm: 600, screenXMm: 1.2 })}
                  className={`px-2 py-0.5 rounded-lg text-[11px] font-semibold border ${
                    mode === "young" ? "bg-indigo-600 text-white border-indigo-600" : "bg-white text-slate-700 border-slate-200"
                  }`}
                >
                  3. Khe Y-âng (i = λD/a)
                </button>
                <button
                  type="button"
                  onClick={() => applyConfig({ mode: "standing", stringLenM: 0.6, fixedEnds: 2, standSpeed: 264, standFreq: 220 })}
                  className={`px-2 py-0.5 rounded-lg text-[11px] font-semibold border ${
                    mode === "standing" ? "bg-indigo-600 text-white border-indigo-600" : "bg-white text-slate-700 border-slate-200"
                  }`}
                >
                  4. Sóng dừng
                </button>
              </div>
            )}
            {mode === "prop" && (
              <span>
                λ = v/f = <strong className="text-orange-600">{lambdaProp.toFixed(2)} m</strong> · T = {(1 / freq).toFixed(2)} s ·
                Δφ(M,N) = {((2 * probeDist) / lambdaProp).toFixed(2)}π rad
              </span>
            )}
            {mode === "water" && (
              <span>
                d₁ = {d1Cm.toFixed(1)} cm · d₂ = {d2Cm.toFixed(1)} cm · |d₂-d₁|/λ = {deltaRatio.toFixed(2)} →{" "}
                <strong className="text-emerald-700">{waterProbeState}</strong>
              </span>
            )}
            {mode === "young" && (
              <span>
                Khoảng vân i = λD/a = <strong className="text-blue-700">{fringeI.toFixed(2)} mm</strong> · Tại x ={" "}
                {screenXMm.toFixed(1)} mm: k = {(screenXMm / fringeI).toFixed(2)} (
                {Math.abs(screenXMm / fringeI - Math.round(screenXMm / fringeI)) < 0.08
                  ? `Vân sáng bậc ${Math.round(Math.abs(screenXMm / fringeI))}`
                  : Math.abs(Math.abs(screenXMm / fringeI) - (Math.floor(Math.abs(screenXMm / fringeI)) + 0.5)) < 0.08
                    ? `Vân tối thứ ${Math.floor(Math.abs(screenXMm / fringeI)) + 1}`
                    : "Trung gian"}
                )
              </span>
            )}
            {mode === "standing" && (
              <div className="flex items-center gap-1.5 flex-wrap w-full justify-between">
                <span>
                  l = {stringLenM.toFixed(2)} m · λ = {standingInfo.lambdaS.toFixed(2)} m ·{" "}
                  <strong className="text-orange-600">
                    {standingInfo.antinodes} bụng / {standingInfo.nodes} nút
                  </strong>
                </span>
                <div className="flex items-center gap-1">
                  <span className="text-[10px] text-slate-500">Khớp bậc:</span>
                  {[1, 2, 3, 4].map((kHarm) => {
                    const fTarget =
                      fixedEnds === 2
                        ? (kHarm * standSpeed) / (2 * stringLenM)
                        : ((2 * kHarm - 1) * standSpeed) / (4 * stringLenM);
                    return (
                      <button
                        key={kHarm}
                        type="button"
                        onClick={() => setStandFreq(Number(fTarget.toFixed(1)))}
                        className="px-1.5 py-0.5 rounded bg-emerald-50 border border-emerald-200 text-emerald-700 hover:bg-emerald-100 text-[10px] font-bold inline-flex items-center gap-0.5"
                      >
                        <Sparkles className="w-2.5 h-2.5" />
                        k={kHarm}
                      </button>
                    );
                  })}
                </div>
              </div>
            )}
          </div>
        </div>
      }
      strip={
        <div className="px-3.5 py-2 bg-blue-50/80 border-b border-blue-200 text-xs text-blue-950 font-medium shrink-0">
          {mode === "prop" &&
            (waveForm === "transverse"
              ? "Sóng ngang: Các phần tử môi trường (như M) dao động TẠI CHỖ theo phương thẳng đứng với vận tốc v⃗ (XANH) & gia tốc a⃗ (ĐỎ) hướng về vị trí cân bằng, trong khi pha dao động truyền ngang sang phải."
              : "Sóng dọc: Các phần tử dao động nén–dãn dọc theo phương truyền sóng (v⃗, a⃗ nằm ngang), truyền năng lượng mà phần tử vật chất không trôi theo sóng.")}
          {mode === "water" &&
            `Giao thoa 2 nguồn mặt nước: Click chọn điểm M bất kỳ để kiểm tra hiệu đường truyền |d₂ − d₁|/λ = ${deltaRatio.toFixed(
              2
            )} → ${waterProbeState}.`}
          {mode === "young" &&
            `Thí nghiệm khe Young: Hai chùm sáng kết hợp giao thoa trên màn tạo hệ vân sáng/tối xen kẽ đều đặn với khoảng vân i = λD/a = ${fringeI.toFixed(
              2
            )} mm.`}
          {mode === "standing" &&
            "Sóng dừng trên dây: Sóng tới và sóng phản xạ giao thoa tạo các điểm Nút ĐỎ luôn đứng yên (v = 0, a = 0) và các điểm Bụng dao động mạnh nhất với gia tốc a⃗ hướng về trục dây."}
        </div>
      }
      viewport={
        viewDim === "2d" && mode === "young" ? (
          <div className="p-1.5 bg-slate-100/50 shrink-0 overflow-y-auto">
            <YoungInterferenceLab
              lightNm={lightNm}
              setLightNm={setLightNm}
              slitAMm={slitAMm}
              setSlitAMm={setSlitAMm}
              screenDM={screenDM}
              setScreenDM={setScreenDM}
              screenXMm={screenXMm}
              setScreenXMm={setScreenXMm}
              isWhiteLight={isWhiteLight}
              setIsWhiteLight={setIsWhiteLight}
              running={running}
              onToggleRunning={() => setRunning((r) => !r)}
              resetSignal={youngResetSeq}
            />
          </div>
        ) : (
          <div className="relative flex-1 min-h-0 p-1.5 bg-slate-100/50 flex">
            <div ref={wrapRef} className="relative flex-1 rounded-xl overflow-hidden bg-white border border-slate-200">
              {viewDim === "2d" ? (
                <canvas
                  ref={canvasRef}
                  onPointerDown={(e) => {
                    if (mode !== "water") return;
                    dragWaterProbeRef.current = true;
                    e.currentTarget.setPointerCapture?.(e.pointerId);
                    updateWaterProbeFromClient(e.clientX, e.clientY);
                  }}
                  onPointerMove={(e) => {
                    if (mode !== "water" || !dragWaterProbeRef.current) return;
                    updateWaterProbeFromClient(e.clientX, e.clientY);
                  }}
                  onPointerUp={() => {
                    dragWaterProbeRef.current = false;
                  }}
                  onPointerLeave={() => {
                    dragWaterProbeRef.current = false;
                  }}
                  className={`absolute inset-0 w-full h-full block touch-none ${mode === "water" ? "cursor-crosshair" : ""}`}
                />
              ) : (
                <div className="absolute inset-0">
                  <Physics3DViewport
                    params={{
                      scene: "wave",
                      waveMode: mode,
                      waveForm,
                      freq,
                      waveSpeed: speed,
                      waterLambdaCm,
                      srcSepCm,
                      oppositePhase,
                      waterProbeXNorm: probeM.xNorm,
                      waterProbeYNorm: probeM.yNorm,
                      lightNm,
                      slitAMm,
                      screenDM,
                      screenXMm,
                      isWhiteLight,
                      stringLenM,
                      fixedEnds,
                      standSpeed,
                      standFreq,
                      running,
                    }}
                    hudText={
                      mode === "water"
                        ? `Bể sóng 3D: S₁ (Cam) & S₂ (Xanh) · λ = ${waterLambdaCm.toFixed(1)} cm · S₁S₂ = ${srcSepCm} cm (${oppositePhase ? "Ngược pha" : "Cùng pha"}) · Điểm M: |d₂−d₁|/λ = ${deltaRatio.toFixed(2)}`
                        : mode === "young"
                          ? `Giao thoa 3D Khe Young: Sóng từ F₁, F₂ giao thoa thành các dải cực đại (sáng) & cực tiểu (tối) dẫn thẳng vào màn E · ${isWhiteLight ? "Ánh sáng trắng" : `λ = ${lightNm} nm · i = ${fringeI.toFixed(2)} mm`}`
                          : mode === "standing"
                            ? `Sóng dừng 3D: Cần rung cam tạo sóng tới + phản xạ → ${standingInfo.antinodes} bụng & ${standingInfo.nodes} nút đứng yên`
                            : `Sóng cơ 3D (${waveForm === "transverse" ? "Ngang" : "Dọc"}): Nguồn cam dao động truyền pha cho các phần tử · λ = ${lambdaProp.toFixed(2)} m`
                    }
                  />
                </div>
              )}
            </div>
          </div>
        )
      }
      controls={
        <div className="border-t border-slate-200 p-3 bg-slate-50/70 grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-2.5 items-center shrink-0 min-w-0">
        {mode === "prop" && (
          <>
            <div className="flex gap-1 bg-white border border-slate-200 rounded-xl p-1">
              {(["transverse", "longitudinal"] as const).map((wf) => (
                <button
                  key={wf}
                  type="button"
                  onClick={() => setWaveForm(wf)}
                  className={`flex-1 py-1 rounded-lg text-[11px] font-semibold ${waveForm === wf ? "bg-orange-500 text-white" : "text-slate-600"
                    }`}
                >
                  {wf === "transverse" ? "Sóng ngang" : "Sóng dọc"}
                </button>
              ))}
            </div>
            <label className="block space-y-1">
              <div className="flex justify-between text-[11px] font-mono-num"><span>Tần số f</span><span className="font-bold text-orange-600">{freq.toFixed(1)} Hz</span></div>
              <input type="range" min={0.5} max={4} step={0.25} value={freq} onChange={(e) => setFreq(Number(e.target.value))} className="w-full accent-orange-500" />
            </label>
            <label className="block space-y-1">
              <div className="flex justify-between text-[11px] font-mono-num"><span>Tốc độ v</span><span className="font-bold text-orange-600">{speed.toFixed(1)} m/s</span></div>
              <input type="range" min={1} max={10} step={0.5} value={speed} onChange={(e) => setSpeed(Number(e.target.value))} className="w-full accent-orange-500" />
            </label>
            <label className="block space-y-1">
              <div className="flex justify-between text-[11px] font-mono-num"><span>Khoảng cách d(M,N)</span><span className="font-bold text-purple-600">{probeDist.toFixed(2)} m</span></div>
              <input type="range" min={0.5} max={5} step={0.25} value={probeDist} onChange={(e) => setProbeDist(Number(e.target.value))} className="w-full accent-purple-600" />
            </label>
          </>
        )}

        {mode === "water" && (
          <>
            <label className="block space-y-1">
              <div className="flex justify-between text-[11px] font-mono-num"><span>Khoảng cách S₁S₂</span><span className="font-bold text-orange-600">{srcSepCm} cm</span></div>
              <input type="range" min={6} max={18} step={1} value={srcSepCm} onChange={(e) => setSrcSepCm(Number(e.target.value))} className="w-full accent-orange-500" />
            </label>
            <label className="block space-y-1">
              <div className="flex justify-between text-[11px] font-mono-num"><span>Bước sóng λ</span><span className="font-bold text-orange-600">{waterLambdaCm.toFixed(1)} cm</span></div>
              <input type="range" min={1.4} max={4.5} step={0.1} value={waterLambdaCm} onChange={(e) => setWaterLambdaCm(Number(e.target.value))} className="w-full accent-orange-500" />
            </label>
            <div className="flex flex-wrap items-center gap-1.5">
              <label className="inline-flex items-center gap-1.5 cursor-pointer bg-white border border-slate-200 rounded-lg px-2 py-1.5">
                <input type="checkbox" checked={oppositePhase} onChange={(e) => setOppositePhase(e.target.checked)} className="accent-orange-500 w-3.5 h-3.5" />
                <span className="text-[11px] font-semibold text-slate-700">Ngược pha</span>
              </label>
              <label className="inline-flex items-center gap-1.5 cursor-pointer bg-white border border-slate-200 rounded-lg px-2 py-1.5">
                <input type="checkbox" checked={showHyperbolas} onChange={(e) => setShowHyperbolas(e.target.checked)} className="accent-amber-500 w-3.5 h-3.5" />
                <span className="text-[11px] font-semibold text-slate-700">Vân Hypebol</span>
              </label>
              <label className="inline-flex items-center gap-1.5 cursor-pointer bg-white border border-slate-200 rounded-lg px-2 py-1.5">
                <input type="checkbox" checked={showWaveCrests} onChange={(e) => setShowWaveCrests(e.target.checked)} className="accent-sky-500 w-3.5 h-3.5" />
                <span className="text-[11px] font-semibold text-slate-700">Gợn tròn</span>
              </label>
            </div>
            <div className="flex flex-wrap items-center gap-1.5">
              <button
                type="button"
                onClick={() => snapWaterProbe("max")}
                className="px-2.5 py-1.5 rounded-lg bg-amber-50 border border-amber-300 text-amber-800 hover:bg-amber-100 text-[11px] font-bold"
              >
                Bắt Cực đại
              </button>
              <button
                type="button"
                onClick={() => snapWaterProbe("min")}
                className="px-2.5 py-1.5 rounded-lg bg-slate-100 border border-slate-300 text-slate-700 hover:bg-slate-200 text-[11px] font-bold"
              >
                Bắt Cực tiểu
              </button>
            </div>
          </>
        )}

        {mode === "young" && (
          <>
            <label className="block space-y-1">
              <div className="flex justify-between text-[11px] font-mono-num">
                <span>Bước sóng λ</span>
                <span className="font-bold text-orange-600">{isWhiteLight ? "AS trắng" : `${lightNm} nm`}</span>
              </div>
              <input
                type="range"
                min={390}
                max={750}
                step={10}
                value={lightNm}
                onChange={(e) => {
                  setIsWhiteLight(false);
                  setLightNm(Number(e.target.value));
                }}
                className="w-full accent-orange-500"
              />
            </label>
            <label className="block space-y-1">
              <div className="flex justify-between text-[11px] font-mono-num"><span>Khoảng cách 2 khe a</span><span className="font-bold text-orange-600">{slitAMm.toFixed(2)} mm</span></div>
              <input type="range" min={0.4} max={2.4} step={0.05} value={slitAMm} onChange={(e) => setSlitAMm(Number(e.target.value))} className="w-full accent-orange-500" />
            </label>
            <label className="block space-y-1">
              <div className="flex justify-between text-[11px] font-mono-num"><span>Màn chắn D</span><span className="font-bold text-orange-600">{screenDM.toFixed(2)} m</span></div>
              <input type="range" min={0.6} max={3.2} step={0.05} value={screenDM} onChange={(e) => setScreenDM(Number(e.target.value))} className="w-full accent-orange-500" />
            </label>
            <label className="block space-y-1">
              <div className="flex justify-between text-[11px] font-mono-num"><span>Vị trí M trên màn</span><span className="font-bold text-blue-600">{screenXMm.toFixed(2)} mm</span></div>
              <input type="range" min={-8} max={8} step={0.05} value={screenXMm} onChange={(e) => setScreenXMm(Number(e.target.value))} className="w-full accent-blue-600" />
            </label>
          </>
        )}

        {mode === "standing" && (
          <>
            <div className="flex gap-1 bg-white border border-slate-200 rounded-xl p-1">
              {[
                { val: 2 as const, label: "2 đầu cố định" },
                { val: 1 as const, label: "1 cố định, 1 tự do" },
              ].map((opt) => (
                <button
                  key={opt.val}
                  type="button"
                  onClick={() => setFixedEnds(opt.val)}
                  className={`flex-1 py-1 rounded-lg text-[10px] font-semibold ${fixedEnds === opt.val ? "bg-orange-500 text-white" : "text-slate-600"
                    }`}
                >
                  {opt.label}
                </button>
              ))}
            </div>
            <label className="block space-y-1">
              <div className="flex justify-between text-[11px] font-mono-num"><span>Tần số f</span><span className="font-bold text-orange-600">{standFreq.toFixed(1)} Hz</span></div>
              <input type="range" min={5} max={80} step={0.5} value={standFreq} onChange={(e) => setStandFreq(Number(e.target.value))} className="w-full accent-orange-500" />
            </label>
            <label className="block space-y-1">
              <div className="flex justify-between text-[11px] font-mono-num"><span>Tốc độ sóng v</span><span className="font-bold text-orange-600">{standSpeed} m/s</span></div>
              <input type="range" min={12} max={48} step={2} value={standSpeed} onChange={(e) => setStandSpeed(Number(e.target.value))} className="w-full accent-orange-500" />
            </label>
            <label className="block space-y-1">
              <div className="flex justify-between text-[11px] font-mono-num"><span>Chiều dài dây l</span><span className="font-bold text-orange-600">{stringLenM.toFixed(2)} m</span></div>
              <input type="range" min={0.6} max={2.0} step={0.1} value={stringLenM} onChange={(e) => setStringLenM(Number(e.target.value))} className="w-full accent-orange-500" />
            </label>
          </>
        )}
      </div>
      }
      extra={
        <SimulationLegend
          title="Chú thích đại lượng, màu sắc & vai trò (Sóng & Giao thoa)"
          formula={waveLegend.formula}
          items={waveLegend.items}
        />
      }
    />
  );
};

