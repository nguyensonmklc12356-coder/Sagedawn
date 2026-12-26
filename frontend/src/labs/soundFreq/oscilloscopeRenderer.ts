import { TIME_DIV_STEPS, VOLTS_DIV_STEPS } from "./constants";
import type { DistortionState } from "./constants";

export interface OscilloscopeFrameParams {
  ampPower: boolean;
  cableConnected: boolean;
  cursorSpanDivs: number;
  cursorStartDivs: number;
  distanceCm: number;
  forkFreq: number;
  isFrozen: boolean;
  noiseLevel: number;
  oscPower: boolean;
  showIdealGhost: boolean;
  timeDivIndex: number;
  triggerMode: "AUTO" | "NORM";
  usingMic: boolean;
  voltsDivIndex: number;
  waveAsymmetry: number;
  phase: number;
  strikeEnergy: number;
  measuredFreq: number;
  distortion: DistortionState;
  micAnalyser: AnalyserNode | null;
  micData: Float32Array<ArrayBuffer> | null;
}

/**
 * Draws one oscilloscope frame onto the 2D canvas and returns the SVG path string
 * for the miniature bench oscilloscope display (or null when untouched).
 */
export function renderOscilloscopeFrame(
  canvas: HTMLCanvasElement,
  params: OscilloscopeFrameParams
): string | null {
  const ctx = canvas.getContext("2d");
  if (!ctx) return null;

  const {
    ampPower,
    cableConnected,
    cursorSpanDivs,
    cursorStartDivs,
    distanceCm,
    forkFreq,
    isFrozen,
    noiseLevel,
    oscPower,
    showIdealGhost,
    timeDivIndex,
    triggerMode,
    usingMic,
    voltsDivIndex,
    waveAsymmetry,
    phase,
    strikeEnergy,
    measuredFreq,
    distortion,
    micAnalyser,
    micData,
  } = params;

  const w = canvas.width;
  const h = canvas.height;
  ctx.clearRect(0, 0, w, h);

  if (!oscPower) {
    ctx.fillStyle = "#030712";
    ctx.fillRect(0, 0, w, h);
    ctx.fillStyle = "#64748b";
    ctx.font = "bold 14px Inter, sans-serif";
    ctx.textAlign = "center";
    ctx.fillText('DAO ĐỘNG KÍ ĐANG TẮT (Bật "3. Dao động kí" để khởi động)', w / 2, h / 2);
    return "M 374 195 L 492 195";
  }

  ctx.fillStyle = "#050811";
  ctx.fillRect(0, 0, w, h);

  const cols = 10;
  const rows = 8;
  const cellW = w / cols;
  const cellH = h / rows;

  // Dotted grid
  ctx.strokeStyle = "rgba(148, 163, 184, 0.25)";
  ctx.lineWidth = 1;
  ctx.setLineDash([2, 4]);
  for (let i = 1; i < cols; i++) {
    if (i === cols / 2) continue;
    ctx.beginPath();
    ctx.moveTo(i * cellW, 0);
    ctx.lineTo(i * cellW, h);
    ctx.stroke();
  }
  for (let j = 1; j < rows; j++) {
    if (j === rows / 2) continue;
    ctx.beginPath();
    ctx.moveTo(0, j * cellH);
    ctx.lineTo(w, j * cellH);
    ctx.stroke();
  }
  ctx.setLineDash([]);

  // Center axes & sub-ticks
  ctx.strokeStyle = "rgba(148, 163, 184, 0.55)";
  ctx.lineWidth = 1.2;
  ctx.beginPath();
  ctx.moveTo(0, h / 2);
  ctx.lineTo(w, h / 2);
  ctx.moveTo(w / 2, 0);
  ctx.lineTo(w / 2, h);
  ctx.stroke();

  for (let x = 0; x <= w; x += cellW / 5) {
    ctx.beginPath();
    ctx.moveTo(x, h / 2 - 4);
    ctx.lineTo(x, h / 2 + 4);
    ctx.stroke();
  }
  for (let y = 0; y <= h; y += cellH / 5) {
    ctx.beginPath();
    ctx.moveTo(w / 2 - 4, y);
    ctx.lineTo(w / 2 + 4, y);
    ctx.stroke();
  }

  // CH1 marker
  ctx.fillStyle = "#facc15";
  ctx.font = "bold 12px monospace";
  ctx.textAlign = "left";
  ctx.fillText("1→", 4, h / 2 - 6);

  const canReceiveSignal = cableConnected && ampPower;
  const voltsPerDiv = VOLTS_DIV_STEPS[voltsDivIndex];
  const timePerDivUs = TIME_DIV_STEPS[timeDivIndex];
  const totalScreenTimeS = (cols * timePerDivUs) / 1000000;

  const distFactor = 20 / Math.max(5, distanceCm);
  const peakSignalMv = canReceiveSignal ? 125 * distFactor * strikeEnergy : 0;
  const amplitudeDivs = peakSignalMv / voltsPerDiv;
  const amplitudePx = Math.min(rows * 0.46, amplitudeDivs) * cellH;
  const activeFreq = measuredFreq || forkFreq || 440;
  const phaseOffset = triggerMode === "AUTO" ? 0 : phase;
  const asymRatio = waveAsymmetry / 100;
  const noiseRatio = noiseLevel / 100;
  const { seed1, seed2, seed3, noiseBuffer } = distortion;

  // Ghost ideal wave
  if (!usingMic && canReceiveSignal && showIdealGhost && (asymRatio > 0 || noiseRatio > 0)) {
    ctx.save();
    ctx.strokeStyle = "rgba(56, 189, 248, 0.35)";
    ctx.lineWidth = 1.5;
    ctx.setLineDash([4, 4]);
    ctx.beginPath();
    for (let px = 0; px <= w; px += 3) {
      const t = (px / w) * totalScreenTimeS;
      const idealAngle = 2 * Math.PI * activeFreq * t + phaseOffset;
      const yIdeal = h / 2 - Math.sin(idealAngle) * amplitudePx;
      if (px === 0) ctx.moveTo(px, yIdeal);
      else ctx.lineTo(px, yIdeal);
    }
    ctx.stroke();
    ctx.restore();
  }

  const computeRealWaveY = (u: number, tSec: number, idx: number) => {
    const basePhase = 2 * Math.PI * activeFreq * tSec + phaseOffset;
    const phaseWarp =
      asymRatio *
      (0.52 * Math.sin(basePhase * 0.5 + seed1) +
        0.31 * Math.cos(basePhase * 0.33 - seed2) +
        0.22 * Math.sin(u * Math.PI * 3 + seed3));
    const envMod =
      1 +
      asymRatio *
        (0.34 * Math.sin(basePhase * 0.5 + seed2) + 0.24 * Math.cos(u * Math.PI * 2.5 + seed1));
    const baselineWander =
      asymRatio * amplitudePx * 0.22 * Math.sin(u * Math.PI * 2 + seed3 + phaseOffset * 0.3);
    const harmonicDistortion =
      asymRatio *
      (0.22 * Math.sin(2 * (basePhase + phaseWarp) + seed1) +
        0.14 * Math.cos(3 * (basePhase + phaseWarp) - seed2));
    const bufIdx = Math.min(noiseBuffer.length - 1, Math.floor(u * 300));
    const dynamicJitter = isFrozen
      ? 0
      : Math.sin(idx * 12.7 + phase * 7.1) * 0.55 + (Math.random() - 0.5) * 0.9;
    const highFreqNoise =
      noiseRatio *
      (amplitudePx * 0.38 + 14) *
      (noiseBuffer[bufIdx] * 0.65 +
        0.35 * Math.sin(basePhase * 7.5 + seed2) +
        dynamicJitter * 0.45);
    const signalVal = (Math.sin(basePhase + phaseWarp) * envMod + harmonicDistortion) * amplitudePx;
    return h / 2 - (signalVal + baselineWander + highFreqNoise);
  };

  // Main yellow trace
  ctx.save();
  ctx.strokeStyle = "#fde047";
  ctx.lineWidth = 2.5;
  ctx.shadowColor = "rgba(250, 204, 21, 0.45)";
  ctx.shadowBlur = 6;
  ctx.beginPath();

  let miniPath = "";
  if (usingMic && micAnalyser && micData && canReceiveSignal) {
    micAnalyser.getFloatTimeDomainData(micData);
    const sliceWidth = w / micData.length;
    let x = 0;
    for (let i = 0; i < micData.length; i++) {
      const v = micData[i] * (150 / voltsPerDiv);
      const y = h / 2 - v * cellH * 2.5;
      if (i === 0) ctx.moveTo(x, y);
      else ctx.lineTo(x, y);
      x += sliceWidth;
    }
  } else {
    let ptIdx = 0;
    for (let px = 0; px <= w; px += 2) {
      const u = px / w;
      const t = u * totalScreenTimeS;
      const y = canReceiveSignal ? computeRealWaveY(u, t, ptIdx) : h / 2;
      if (px === 0) ctx.moveTo(px, y);
      else ctx.lineTo(px, y);
      ptIdx++;
    }
    for (let mx = 0; mx <= 118; mx += 3) {
      const uMini = mx / 118;
      const tMini = uMini * totalScreenTimeS;
      const yFull = canReceiveSignal ? computeRealWaveY(uMini, tMini, mx) : h / 2;
      const dy = h / 2 - yFull;
      const yMini = 195 - Math.max(-38, Math.min(38, dy * 0.25));
      miniPath += `${mx === 0 ? "M " : " L "}${(374 + mx).toFixed(1)} ${yMini.toFixed(1)}`;
    }
  }
  ctx.stroke();
  ctx.restore();

  if (!usingMic && canReceiveSignal && (asymRatio > 0 || noiseRatio > 0)) {
    ctx.save();
    ctx.fillStyle = "rgba(15, 23, 42, 0.84)";
    ctx.fillRect(8, h - 30, 326, 22);
    ctx.strokeStyle = "rgba(244, 63, 94, 0.65)";
    ctx.strokeRect(8, h - 30, 326, 22);
    ctx.fillStyle = "#fda4af";
    ctx.font = "bold 11px Inter, sans-serif";
    ctx.textAlign = "left";
    ctx.fillText(
      `⚡ Lệch chu kì: ${waveAsymmetry}% • Tạp âm: ${noiseLevel}% (Xanh đứt: Sóng đều)`,
      14,
      h - 15
    );
    ctx.restore();
  }

  // Two period measurement cursors
  const endDiv = Math.min(9.8, cursorStartDivs + cursorSpanDivs);
  const xA = cursorStartDivs * cellW;
  const xB = endDiv * cellW;

  ctx.save();
  ctx.strokeStyle = "#22d3ee";
  ctx.lineWidth = 1.5;
  ctx.setLineDash([5, 3]);
  ctx.beginPath();
  ctx.moveTo(xA, 0);
  ctx.lineTo(xA, h);
  ctx.moveTo(xB, 0);
  ctx.lineTo(xB, h);
  ctx.stroke();
  ctx.setLineDash([]);

  const arrowY = 34;
  ctx.fillStyle = "rgba(15, 23, 42, 0.88)";
  ctx.fillRect((xA + xB) / 2 - 64, arrowY - 14, 128, 22);
  ctx.strokeStyle = "#22d3ee";
  ctx.strokeRect((xA + xB) / 2 - 64, arrowY - 14, 128, 22);

  ctx.beginPath();
  ctx.moveTo(xA, arrowY);
  ctx.lineTo(xB, arrowY);
  ctx.stroke();

  ctx.fillStyle = "#67e8f9";
  ctx.font = "bold 11px monospace";
  ctx.textAlign = "center";
  ctx.fillText(`N = ${cursorSpanDivs.toFixed(2)} ô`, (xA + xB) / 2, arrowY + 1);
  ctx.restore();

  return miniPath || null;
}
