import React, { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { Plus, RotateCcw, Sparkles, Volume2, VolumeX } from "lucide-react";
import { syncCanvasSize, useContainerSize } from "./canvasUtils";
import { MobileLabShell } from "./MobileLabShell";
import { LegendItem, SimulationLegend } from "./SimulationLegend";

interface SoundSpeedLabProps {
  initialConfig: Record<string, unknown>;
  externalParams: Record<string, unknown> | null;
  syncSeq: number;
  onParamsChange?: (params: Record<string, unknown>) => void;
}

function mean(arr: number[]): number {
  if (arr.length === 0) return 0;
  return arr.reduce((s, v) => s + v, 0) / arr.length;
}

export const SoundSpeedLab: React.FC<SoundSpeedLabProps> = ({
  initialConfig,
  externalParams,
  syncSeq,
  onParamsChange,
}) => {
  const resolveCfg = (cfg: Record<string, unknown>) => {
    const f = Number(cfg.freq ?? cfg.standFreq ?? 500);
    const v = Number(cfg.speedOfSound ?? cfg.standSpeed ?? 340);
    const lenRaw = cfg.pistonMm !== undefined
      ? Number(cfg.pistonMm)
      : cfg.stringLenM !== undefined
        ? Number(cfg.stringLenM) * 1000
        : 170;
    return {
      f: Math.min(1200, Math.max(200, Number.isFinite(f) ? f : 500)),
      v: Math.min(360, Math.max(320, Number.isFinite(v) ? v : 340)),
      mm: Math.min(660, Math.max(40, Number.isFinite(lenRaw) ? lenRaw : 170)),
    };
  };

  const init = resolveCfg(initialConfig);
  const [freq, setFreq] = useState<number>(init.f);
  const [soundSpeed, setSoundSpeed] = useState<number>(init.v);
  const [pistonMm, setPistonMm] = useState<number>(init.mm);
  const [audioOn, setAudioOn] = useState<boolean>(false);
  const [draggingPiston, setDraggingPiston] = useState<boolean>(false);

  // SGK Bảng 15.1 measurements (3 trials for l1 and l2 in mm)
  const [l1Trials, setL1Trials] = useState<number[]>([]);
  const [l2Trials, setL2Trials] = useState<number[]>([]);

  const wrapRef = useRef<HTMLDivElement | null>(null);
  const canvasRef = useRef<HTMLCanvasElement | null>(null);
  const size = useContainerSize(wrapRef);

  const audioCtxRef = useRef<AudioContext | null>(null);
  const oscRef = useRef<OscillatorNode | null>(null);
  const gainRef = useRef<GainNode | null>(null);

  useEffect(() => {
    const next = resolveCfg(initialConfig);
    setFreq(next.f);
    setSoundSpeed(next.v);
    setPistonMm(next.mm);
  }, [initialConfig]);

  useEffect(() => {
    if (syncSeq > 0 && externalParams) {
      const next = resolveCfg(externalParams);
      setFreq(next.f);
      setSoundSpeed(next.v);
      setPistonMm(next.mm);
    }
  }, [syncSeq, externalParams]);

  useEffect(() => {
    onParamsChange?.({
      freq,
      speedOfSound: soundSpeed,
      pistonMm: Math.round(pistonMm),
    });
  }, [freq, soundSpeed, pistonMm, onParamsChange]);

  const lambdaMm = useMemo(() => (soundSpeed * 1000) / Math.max(50, freq), [soundSpeed, freq]);
  const resL1Mm = useMemo(() => lambdaMm / 4, [lambdaMm]);
  const resL2Mm = useMemo(() => (3 * lambdaMm) / 4, [lambdaMm]);
  const resL3Mm = useMemo(() => (5 * lambdaMm) / 4, [lambdaMm]);

  // Sharp Lorentzian-like resonance score in [0.06, 1.0]
  const resonanceGain = useMemo(() => {
    const k = (2 * Math.PI) / lambdaMm;
    const sinVal = Math.abs(Math.sin(k * pistonMm));
    const q = 8.0;
    const response = 1 / (1 + q * q * Math.pow(Math.cos(k * pistonMm), 2));
    return Math.max(0.06, Math.min(1.0, response * (0.25 + 0.75 * sinVal)));
  }, [lambdaMm, pistonMm]);

  const nearHarmonic = useMemo(() => {
    const peaks = [
      { label: "Lần 1 (l₁ = λ/4)", val: resL1Mm },
      { label: "Lần 2 (l₂ = 3λ/4)", val: resL2Mm },
      ...(resL3Mm <= 660 ? [{ label: "Lần 3 (l₃ = 5λ/4)", val: resL3Mm }] : []),
    ];
    let best = peaks[0];
    let minDiff = Math.abs(pistonMm - best.val);
    for (const p of peaks) {
      const d = Math.abs(pistonMm - p.val);
      if (d < minDiff) {
        minDiff = d;
        best = p;
      }
    }
    return { ...best, diffMm: minDiff, isResonant: minDiff <= 8 };
  }, [pistonMm, resL1Mm, resL2Mm, resL3Mm]);

  // Web Audio API sync
  const toggleAudio = useCallback(() => {
    if (!audioOn) {
      try {
        const AudioCtx = window.AudioContext || (window as unknown as { webkitAudioContext: typeof AudioContext }).webkitAudioContext;
        const ctx =
          audioCtxRef.current && audioCtxRef.current.state !== "closed"
            ? audioCtxRef.current
            : new AudioCtx();
        if (ctx.state === "suspended") void ctx.resume().catch(() => {});
        const osc = ctx.createOscillator();
        const gain = ctx.createGain();
        osc.type = "sine";
        osc.frequency.setValueAtTime(freq, ctx.currentTime);
        gain.gain.setValueAtTime(0.01 + resonanceGain * 0.14, ctx.currentTime);
        osc.connect(gain);
        gain.connect(ctx.destination);
        osc.start();
        audioCtxRef.current = ctx;
        oscRef.current = osc;
        gainRef.current = gain;
        setAudioOn(true);
      } catch {
        setAudioOn(false);
      }
    } else {
      try {
        oscRef.current?.stop();
        oscRef.current?.disconnect();
        gainRef.current?.disconnect();
      } catch {
        // ignore cleanup error
      }
      oscRef.current = null;
      gainRef.current = null;
      setAudioOn(false);
    }
  }, [audioOn, freq, resonanceGain]);

  useEffect(() => {
    if (!audioOn || !audioCtxRef.current || !oscRef.current || !gainRef.current) return;
    const now = audioCtxRef.current.currentTime;
    oscRef.current.frequency.setTargetAtTime(freq, now, 0.03);
    gainRef.current.gain.setTargetAtTime(0.008 + resonanceGain * 0.15, now, 0.04);
  }, [audioOn, freq, resonanceGain]);

  useEffect(() => {
    return () => {
      try {
        oscRef.current?.stop();
        oscRef.current?.disconnect();
        gainRef.current?.disconnect();
      } catch {
        // ignore cleanup error
      }
      oscRef.current = null;
      gainRef.current = null;
      if (audioCtxRef.current && audioCtxRef.current.state !== "closed") {
        audioCtxRef.current.close().catch(() => {});
      }
      audioCtxRef.current = null;
    };
  }, []);

  // Tube geometry helpers for canvas + drag interaction
  const getTubeLayout = useCallback((w: number, h: number) => {
    const tubeL = Math.max(82, w * 0.14);
    const tubeR = Math.min(w - 64, w * 0.88);
    const tubeW = Math.max(200, tubeR - tubeL);
    const tubeY = h * 0.44;
    const tubeH = Math.min(82, Math.max(54, h * 0.25));
    return { tubeL, tubeR, tubeW, tubeY, tubeH };
  }, []);

  const updatePistonFromPointer = (clientX: number) => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const rect = canvas.getBoundingClientRect();
    const x = clientX - rect.left;
    const { tubeL, tubeW } = getTubeLayout(rect.width, rect.height);
    const mm = ((x - tubeL) / tubeW) * 660;
    setPistonMm(Math.round(Math.min(660, Math.max(40, mm))));
  };

  // Canvas animation (SGK Hình 15.1 Apparatus + Standing Air Wave)
  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = syncCanvasSize(canvas, size.width, size.height);
    if (!ctx) return;

    let animId = 0;
    const render = (now: number) => {
      const t = now / 1000;
      const w = size.width;
      const h = size.height;
      syncCanvasSize(canvas, w, h);

      ctx.clearRect(0, 0, w, h);
      ctx.fillStyle = "#F8FAFC";
      ctx.fillRect(0, 0, w, h);

      // Subtle lab grid
      ctx.strokeStyle = "#E2E8F0";
      ctx.lineWidth = 0.7;
      for (let gx = 0; gx < w; gx += 32) {
        ctx.beginPath();
        ctx.moveTo(gx, 0);
        ctx.lineTo(gx, h);
        ctx.stroke();
      }

      const { tubeL, tubeR, tubeW, tubeY, tubeH } = getTubeLayout(w, h);
      const pxPerMm = tubeW / 660;
      const pistonX = tubeL + pistonMm * pxPerMm;

      // Support stand (5) positioned clearly below the millimeter ruler labels
      ctx.fillStyle = "#475569";
      ctx.fillRect(tubeL - 10, tubeY + tubeH / 2 + 28, tubeW + 30, 7);
      ctx.fillRect(tubeL + 20, tubeY + tubeH / 2, 10, 28);
      ctx.fillRect(tubeR - 30, tubeY + tubeH / 2, 10, 28);

      // Speaker / Frequency source (4) + Signal Generator (3) on left end
      const spkX = tubeL - 36;
      ctx.fillStyle = "#1E293B";
      ctx.beginPath();
      ctx.roundRect(spkX - 24, tubeY - 26, 26, 52, 6);
      ctx.fill();
      ctx.fillStyle = "#475569";
      ctx.beginPath();
      ctx.moveTo(spkX + 2, tubeY - 18);
      ctx.lineTo(tubeL - 4, tubeY - tubeH * 0.44);
      ctx.lineTo(tubeL - 4, tubeY + tubeH * 0.44);
      ctx.lineTo(spkX + 2, tubeY + 18);
      ctx.closePath();
      ctx.fill();

      // Animated sound arcs from speaker
      for (let r = 0; r < 3; r++) {
        const phase = ((t * 3 + r * 0.33) % 1);
        ctx.strokeStyle = `rgba(249,115,22,${(1 - phase) * (0.35 + resonanceGain * 0.65)})`;
        ctx.lineWidth = 2;
        ctx.beginPath();
        ctx.arc(tubeL - 8, tubeY, 8 + phase * 18, -0.55, 0.55);
        ctx.stroke();
      }

      // Acrylic graduated tube body (1)
      ctx.fillStyle = "rgba(219, 234, 254, 0.38)";
      ctx.fillRect(tubeL, tubeY - tubeH / 2, tubeW, tubeH);

      // Standing wave glow inside air column [0 .. pistonMm]
      const colW = pistonX - tubeL;
      const airGrad = ctx.createLinearGradient(tubeL, 0, pistonX, 0);
      airGrad.addColorStop(0, `rgba(14, 165, 233, ${0.08 + resonanceGain * 0.16})`);
      airGrad.addColorStop(1, `rgba(16, 185, 129, ${0.12 + resonanceGain * 0.2})`);
      ctx.fillStyle = airGrad;
      ctx.fillRect(tubeL, tubeY - tubeH / 2 + 2, colW, tubeH - 4);

      // Standing wave oscillation curves (displacement amplitude: max at x=0, 0 at piston)
      const ampWave = (tubeH * 0.36) * (0.28 + 0.72 * resonanceGain);
      const timeOsc = Math.cos(t * 14);
      const kWave = (2 * Math.PI) / lambdaMm;

      // Envelope + live oscillating wave
      ctx.strokeStyle = nearHarmonic.isResonant ? "#059669" : "#0284C7";
      ctx.lineWidth = 2.4;
      ctx.beginPath();
      for (let i = 0; i <= 120; i++) {
        const mmPos = (i / 120) * pistonMm;
        const distFromPiston = pistonMm - mmPos;
        const yOff = ampWave * Math.sin(kWave * distFromPiston) * timeOsc;
        const x = tubeL + mmPos * pxPerMm;
        const y = tubeY + yOff;
        if (i === 0) ctx.moveTo(x, y);
        else ctx.lineTo(x, y);
      }
      ctx.stroke();

      ctx.strokeStyle = nearHarmonic.isResonant ? "rgba(16,185,129,0.45)" : "rgba(14,165,233,0.35)";
      ctx.lineWidth = 1.6;
      ctx.setLineDash([4, 3]);
      ctx.beginPath();
      for (let i = 0; i <= 120; i++) {
        const mmPos = (i / 120) * pistonMm;
        const distFromPiston = pistonMm - mmPos;
        const yOff = -ampWave * Math.sin(kWave * distFromPiston) * timeOsc;
        const x = tubeL + mmPos * pxPerMm;
        if (i === 0) ctx.moveTo(x, tubeY + yOff);
        else ctx.lineTo(x, tubeY + yOff);
      }
      ctx.stroke();
      ctx.setLineDash([]);

      // Glass tube borders & millimeter scale (0 .. 660 mm)
      ctx.strokeStyle = "#334155";
      ctx.lineWidth = 2.5;
      ctx.strokeRect(tubeL, tubeY - tubeH / 2, tubeW, tubeH);

      ctx.fillStyle = "#475569";
      ctx.font = "10px 'JetBrains Mono', monospace";
      ctx.textAlign = "center";
      for (let mm = 0; mm <= 660; mm += 20) {
        const rx = tubeL + mm * pxPerMm;
        const isMajor = mm % 100 === 0;
        const tickH = isMajor ? 10 : mm % 50 === 0 ? 7 : 4;
        ctx.strokeStyle = isMajor ? "#0F172A" : "#94A3B8";
        ctx.lineWidth = isMajor ? 1.4 : 0.9;
        ctx.beginPath();
        ctx.moveTo(rx, tubeY + tubeH / 2);
        ctx.lineTo(rx, tubeY + tubeH / 2 + tickH);
        ctx.stroke();
        if (isMajor) {
          ctx.fillText(`${mm}`, rx, tubeY + tubeH / 2 + 22);
        }
      }

      // Resonance target pins along ruler (l1, l2)
      [
        { val: resL1Mm, lbl: `l₁=${Math.round(resL1Mm)}` },
        { val: resL2Mm, lbl: `l₂=${Math.round(resL2Mm)}` },
      ].forEach((pk) => {
        if (pk.val <= 660) {
          const px = tubeL + pk.val * pxPerMm;
          ctx.strokeStyle = "rgba(16,185,129,0.5)";
          ctx.setLineDash([3, 3]);
          ctx.beginPath();
          ctx.moveTo(px, tubeY - tubeH / 2 - 14);
          ctx.lineTo(px, tubeY + tubeH / 2);
          ctx.stroke();
          ctx.setLineDash([]);
        }
      });

      // Draggable Piston (2) + rod + pulley cord
      const pisW = 26;
      const pisGrad = ctx.createLinearGradient(pistonX, 0, pistonX + pisW, 0);
      pisGrad.addColorStop(0, "#1E293B");
      pisGrad.addColorStop(0.5, "#64748B");
      pisGrad.addColorStop(1, "#334155");
      ctx.fillStyle = pisGrad;
      ctx.fillRect(pistonX, tubeY - tubeH / 2 + 2, pisW, tubeH - 4);

      // Red indicator line on piston face (vạch dấu)
      ctx.strokeStyle = "#EF4444";
      ctx.lineWidth = 3;
      ctx.beginPath();
      ctx.moveTo(pistonX, tubeY - tubeH / 2);
      ctx.lineTo(pistonX, tubeY + tubeH / 2 + 6);
      ctx.stroke();

      // Pull cord to right end
      ctx.strokeStyle = "#94A3B8";
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.moveTo(pistonX + pisW, tubeY);
      ctx.lineTo(tubeR + 18, tubeY);
      ctx.stroke();

      // Position badge above piston
      const badgeX = Math.min(w - 72, Math.max(72, pistonX));
      ctx.fillStyle = nearHarmonic.isResonant ? "#059669" : "#0F172A";
      ctx.beginPath();
      ctx.roundRect(badgeX - 48, tubeY - tubeH / 2 - 34, 96, 24, 6);
      ctx.fill();
      ctx.fillStyle = "#FFFFFF";
      ctx.font = "bold 11px 'JetBrains Mono', monospace";
      ctx.fillText(`l = ${Math.round(pistonMm)} mm`, badgeX, tubeY - tubeH / 2 - 18);

      // Top Sound Level Resonance Meter
      const meterW = Math.min(260, w * 0.36);
      const meterX = w - meterW - 18;
      const meterY = 14;
      ctx.fillStyle = "#FFFFFF";
      ctx.strokeStyle = "#CBD5E1";
      ctx.lineWidth = 1.2;
      ctx.beginPath();
      ctx.roundRect(meterX, meterY, meterW, 38, 8);
      ctx.fill();
      ctx.stroke();

      ctx.fillStyle = "#334155";
      ctx.font = "bold 10px 'Inter', sans-serif";
      ctx.textAlign = "left";
      ctx.fillText(
        nearHarmonic.isResonant ? "🔊 Âm thanh CỘNG HƯỞNG CỰC ĐẠI!" : "Mức cường độ âm nghe được:",
        meterX + 10,
        meterY + 14
      );
      ctx.fillStyle = "#E2E8F0";
      ctx.fillRect(meterX + 10, meterY + 21, meterW - 58, 9);
      ctx.fillStyle = nearHarmonic.isResonant ? "#10B981" : "#F59E0B";
      ctx.fillRect(meterX + 10, meterY + 21, (meterW - 58) * resonanceGain, 9);
      ctx.fillStyle = "#0F172A";
      ctx.font = "bold 10px 'JetBrains Mono', monospace";
      ctx.fillText(`${Math.round(resonanceGain * 100)}%`, meterX + meterW - 42, meterY + 29);

      // Hint on left top
      ctx.fillStyle = "#475569";
      ctx.font = "11px 'Inter', sans-serif";
      ctx.fillText("Kéo trực tiếp pít-tông (vạch đỏ) để tìm l₁ và l₂ nghe to nhất", 16, 28);
      ctx.textAlign = "left";

      animId = requestAnimationFrame(render);
    };

    animId = requestAnimationFrame(render);
    return () => cancelAnimationFrame(animId);
  }, [
    size.width,
    size.height,
    getTubeLayout,
    pistonMm,
    lambdaMm,
    resL1Mm,
    resL2Mm,
    resonanceGain,
    nearHarmonic.isResonant,
  ]);

  // Processed SGK Bảng 15.1 statistics
  const stats = useMemo(() => {
    const avg1 = mean(l1Trials);
    const avg2 = mean(l2Trials);
    const d1 = l1Trials.length ? mean(l1Trials.map((v) => Math.abs(v - avg1))) : 0;
    const d2 = l2Trials.length ? mean(l2Trials.map((v) => Math.abs(v - avg2))) : 0;
    const hasBoth = l1Trials.length > 0 && l2Trials.length > 0;
    const dMm = hasBoth ? Math.abs(avg2 - avg1) : 0;
    const errDMm = hasBoth ? d1 + d2 : 0;
    const lambdaMeasM = (2 * dMm) / 1000;
    const vMeas = hasBoth ? lambdaMeasM * freq : 0;
    const relErr = dMm > 0 ? errDMm / dMm : 0;
    const absErrV = vMeas * relErr;
    return { avg1, avg2, d1, d2, dMm, errDMm, lambdaMeasM, vMeas, relErr, absErrV, hasBoth };
  }, [l1Trials, l2Trials, freq]);

  const recordTrial = (which: 1 | 2) => {
    // Record rounded value with realistic +-1 mm reading jitter if desired, or exact ruler reading
    const val = Math.round(pistonMm);
    if (which === 1) {
      setL1Trials((prev) => (prev.length >= 3 ? [...prev.slice(1), val] : [...prev, val]));
    } else {
      setL2Trials((prev) => (prev.length >= 3 ? [...prev.slice(1), val] : [...prev, val]));
    }
  };

  const loadSgkSample = () => {
    setFreq(500);
    setSoundSpeed(340);
    setL1Trials([170, 171, 169]);
    setL2Trials([510, 509, 511]);
    setPistonMm(510);
  };

  const legendItems: LegendItem[] = [
    {
      symbol: "l₁, l₂ (mm)",
      name: "Hai vị trí cộng hưởng âm to nhất liên tiếp",
      role: "Tại miệng ống sát loa là bụng sóng, tại mặt pít-tông là nút sóng. Hai vị trí liên tiếp hơn kém nhau đúng λ/2.",
      colorClass: "bg-emerald-600 text-white border-emerald-600",
    },
    {
      symbol: "d = l̄₂ − l̄₁",
      name: "Khoảng cách dịch chuyển pít-tông (= λ/2)",
      role: "Dùng hiệu l₂ − l₁ giúp triệt tiêu sai số hệ thống do phần không khí dư ở miệng ống trụ.",
      colorClass: "bg-blue-600 text-white border-blue-600",
    },
    {
      symbol: "v = λ·f = 2df",
      name: "Tốc độ truyền âm trong không khí",
      role: "Xác định bước sóng λ = 2(l̄₂ − l̄₁), nhân với tần số phát âm f (Hz) sẽ cho tốc độ truyền âm thực nghiệm (m/s).",
      colorClass: "bg-orange-500 text-white border-orange-500",
    },
  ];

  return (
    <MobileLabShell
      desktopViewportHeightClass="lg:h-[300px]"
      controlsLabel="Thông số & Bảng 15.1"
      toolbar={
        <div className="p-3 border-b border-slate-200 bg-slate-50/80 space-y-2 shrink-0">
          <div className="flex items-center justify-between gap-2 flex-wrap">
            <div className="flex items-center gap-2 flex-wrap">
              <span className="px-2.5 py-1 rounded-lg bg-slate-900 text-white text-xs font-bold">
                Ống cộng hưởng cột khí (0–660 mm)
              </span>
              <button
                type="button"
                onClick={toggleAudio}
                className={`inline-flex items-center gap-1.5 px-3 py-1 rounded-lg text-xs font-bold transition-colors ${
                  audioOn
                    ? "bg-emerald-600 hover:bg-emerald-700 text-white shadow-xs"
                    : "bg-white border border-slate-300 hover:bg-slate-100 text-slate-800"
                }`}
              >
                {audioOn ? <Volume2 className="w-3.5 h-3.5" /> : <VolumeX className="w-3.5 h-3.5" />}
                {audioOn ? `Đang phát loa (${freq} Hz)` : "Bật tiếng loa thực nghiệm"}
              </button>
            </div>

            <div className="flex items-center gap-1.5 flex-wrap">
              <button
                type="button"
                onClick={() => recordTrial(1)}
                className="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg bg-blue-600 hover:bg-blue-700 text-white text-[11px] font-bold"
              >
                <Plus className="w-3 h-3" />
                Ghi l₁ ({l1Trials.length}/3)
              </button>
              <button
                type="button"
                onClick={() => recordTrial(2)}
                className="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg bg-emerald-600 hover:bg-emerald-700 text-white text-[11px] font-bold"
              >
                <Plus className="w-3 h-3" />
                Ghi l₂ ({l2Trials.length}/3)
              </button>
              <button
                type="button"
                onClick={loadSgkSample}
                className="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg bg-amber-50 hover:bg-amber-100 text-amber-800 border border-amber-200 text-[11px] font-bold"
              >
                <Sparkles className="w-3 h-3" />
                Mẫu chuẩn 500Hz
              </button>
              {(l1Trials.length > 0 || l2Trials.length > 0) && (
                <button
                  type="button"
                  onClick={() => {
                    setL1Trials([]);
                    setL2Trials([]);
                  }}
                  title="Xoá bảng số liệu"
                  className="p-1.5 rounded-lg border border-slate-200 bg-white text-slate-600 hover:bg-slate-100"
                >
                  <RotateCcw className="w-3 h-3" />
                </button>
              )}
            </div>
          </div>

          <div className="flex flex-wrap gap-x-4 gap-y-1 text-[11px] font-mono-num text-slate-700">
            <span>f = <strong className="text-orange-600">{freq} Hz</strong></span>
            <span>l pít-tông = <strong className="text-blue-700">{Math.round(pistonMm)} mm</strong></span>
            <span>λ lí thuyết = <strong className="text-slate-800">{Math.round(lambdaMm)} mm</strong></span>
            <span className={nearHarmonic.isResonant ? "text-emerald-700 font-bold" : "text-slate-500"}>
              {nearHarmonic.isResonant
                ? `✓ Đạt cộng hưởng (${nearHarmonic.label})`
                : `Cách đỉnh ${nearHarmonic.label}: ${Math.round(nearHarmonic.diffMm)} mm`}
            </span>
          </div>
        </div>
      }
      viewport={
        <div className="flex-1 min-h-0 p-1.5 bg-slate-100/60 flex">
          <div
            ref={wrapRef}
            className={`relative flex-1 rounded-xl overflow-hidden bg-slate-50 border border-slate-200 touch-none ${
              draggingPiston ? "cursor-grabbing" : "cursor-grab"
            }`}
            onPointerDown={(e) => {
              setDraggingPiston(true);
              (e.currentTarget as HTMLElement).setPointerCapture(e.pointerId);
              updatePistonFromPointer(e.clientX);
            }}
            onPointerMove={(e) => {
              if (draggingPiston) updatePistonFromPointer(e.clientX);
            }}
            onPointerUp={() => setDraggingPiston(false)}
            onPointerCancel={() => setDraggingPiston(false)}
          >
            <canvas ref={canvasRef} className="absolute inset-0 w-full h-full block touch-none" />
          </div>
        </div>
      }
      controls={
        <div className="border-t border-slate-200 p-3 bg-slate-50/70 grid grid-cols-1 sm:grid-cols-3 gap-3 items-center shrink-0 min-w-0">
          <label className="block space-y-1">
            <div className="flex justify-between text-[11px] font-mono-num">
              <span>Vị trí pít-tông l (mm)</span>
              <span className="font-bold text-blue-600">{Math.round(pistonMm)} mm</span>
            </div>
            <input
              type="range"
              min={40}
              max={660}
              step={1}
              value={pistonMm}
              onChange={(e) => setPistonMm(Number(e.target.value))}
              className="w-full accent-blue-600"
            />
          </label>

          <label className="block space-y-1">
            <div className="flex justify-between text-[11px] font-mono-num">
              <span>Tần số nguồn âm f</span>
              <span className="font-bold text-orange-600">{freq} Hz</span>
            </div>
            <div className="flex items-center gap-2">
              <input
                type="range"
                min={300}
                max={900}
                step={10}
                value={freq}
                onChange={(e) => setFreq(Number(e.target.value))}
                className="flex-1 accent-orange-500"
              />
              <button
                type="button"
                onClick={() => setFreq((prev) => (prev === 500 ? 440 : 500))}
                className="px-2 py-0.5 rounded bg-white border border-slate-200 text-[10px] font-bold text-slate-700 hover:bg-orange-50 shrink-0"
                title="Đổi nhanh giữa máy phát 500 Hz và âm thoa La 440 Hz"
              >
                {freq === 500 ? "440 Hz" : "500 Hz"}
              </button>
            </div>
          </label>

          <label className="block space-y-1">
            <div className="flex justify-between text-[11px] font-mono-num">
              <span>Tốc độ âm môi trường (theo t°C)</span>
              <span className="font-bold text-emerald-700">{soundSpeed.toFixed(1)} m/s</span>
            </div>
            <input
              type="range"
              min={330}
              max={355}
              step={0.5}
              value={soundSpeed}
              onChange={(e) => setSoundSpeed(Number(e.target.value))}
              className="w-full accent-emerald-600"
            />
          </label>
        </div>
      }
      extra={
        <>
          <div className="border-t border-slate-200 p-3.5 bg-white space-y-2.5 shrink-0">
            <div className="text-xs font-bold text-slate-900">
              Bảng 15.1. Xử lí kết quả thực hành (Tần số nguồn f = {freq} Hz)
            </div>
            <div className="grid md:grid-cols-2 gap-3">
              <div className="overflow-x-auto rounded-xl border border-slate-200">
                <table className="w-full text-[11px] text-center">
                  <thead className="bg-slate-100 text-slate-700 font-bold">
                    <tr>
                      <th className="p-2 text-left">Độ dài cột khí (mm)</th>
                      <th className="p-2">Lần 1</th>
                      <th className="p-2">Lần 2</th>
                      <th className="p-2">Lần 3</th>
                      <th className="p-2 text-blue-700">Trung bình</th>
                    </tr>
                  </thead>
                  <tbody className="font-mono-num divide-y divide-slate-100">
                    <tr>
                      <td className="p-2 text-left font-semibold text-blue-700">l₁ (cộng hưởng 1)</td>
                      {[0, 1, 2].map((i) => (
                        <td key={i} className="p-2">{l1Trials[i] ?? "—"}</td>
                      ))}
                      <td className="p-2 font-bold text-blue-800">{l1Trials.length ? stats.avg1.toFixed(1) : "—"}</td>
                    </tr>
                    <tr>
                      <td className="p-2 text-left font-semibold text-emerald-700">l₂ (cộng hưởng 2)</td>
                      {[0, 1, 2].map((i) => (
                        <td key={i} className="p-2">{l2Trials[i] ?? "—"}</td>
                      ))}
                      <td className="p-2 font-bold text-emerald-800">{l2Trials.length ? stats.avg2.toFixed(1) : "—"}</td>
                    </tr>
                  </tbody>
                </table>
              </div>

              <div className="rounded-xl border border-emerald-200 bg-emerald-50/60 p-3 text-[11px] font-mono-num space-y-1">
                <div className="font-sans font-bold text-emerald-900">Kết quả tính toán tự động:</div>
                {stats.hasBoth ? (
                  <>
                    <div>d = l̄₂ − l̄₁ = <strong>{stats.dMm.toFixed(1)} mm</strong> (±{stats.errDMm.toFixed(1)} mm)</div>
                    <div>Bước sóng λ = 2d = <strong>{stats.lambdaMeasM.toFixed(3)} m</strong></div>
                    <div>
                      Tốc độ âm v̄ = λ·f = <strong className="text-emerald-700 text-xs">{stats.vMeas.toFixed(1)} ± {stats.absErrV.toFixed(1)} m/s</strong>{" "}
                      (δv ≈ {(stats.relErr * 100).toFixed(2)}%)
                    </div>
                  </>
                ) : (
                  <div className="font-sans text-slate-600">
                    Hãy kéo pít-tông tới vị trí nghe to nhất lần 1 rồi bấm <strong>Ghi l₁</strong>, sau đó kéo tiếp tới vị trí to nhất lần 2 rồi bấm <strong>Ghi l₂</strong> (hoặc bấm <em>Mẫu chuẩn 500Hz</em>).
                  </div>
                )}
              </div>
            </div>
          </div>

          <SimulationLegend
            title="Chú thích đại lượng, màu sắc & vai trò (Thực hành Đo tốc độ truyền âm)"
            formula="d = l₂ − l₁ = λ/2  ·  λ = 2(l̄₂ − l̄₁)  ·  v = λ · f"
            items={legendItems}
          />
        </>
      }
    />
  );
};
