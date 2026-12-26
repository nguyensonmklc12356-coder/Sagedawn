import React, { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { Hammer } from "lucide-react";
import { LegendItem, SimulationLegend } from "./SimulationLegend";

interface SoundFrequencyLabProps {
  initialConfig: Record<string, unknown>;
  externalParams: Record<string, unknown> | null;
  syncSeq: number;
  onParamsChange?: (params: Record<string, unknown>) => void;
}

const VOLTS_DIV_STEPS = [20, 50, 100, 200, 500, 1000]; // mV/div
const TIME_DIV_STEPS = [200, 500, 1000, 2000, 5000, 10000, 20000]; // us/div

const SAMPLE_PRESETS = [
  { value: "440", label: "Âm thoa chuẩn A4: f = 440 Hz (T ≈ 2,273 ms)" },
  { value: "500", label: "Âm thoa PTN: f = 500 Hz (T = 2,000 ms - 4 ô ở 500µs)" },
  { value: "250", label: "Mẫu tham khảo: f = 250 Hz (T = 4,000 ms)" },
  { value: "512", label: "Âm thoa chuẩn C5: f = 512 Hz (T ≈ 1,953 ms)" },
  { value: "235", label: "Dây đàn Guitar số 2 (lệch): f = 235 Hz (T ≈ 4,255 ms)" },
  { value: "50", label: "Mẫu Bảng 10.1 trang 43: f = 50 Hz (T = 0,020 s)" },
  { value: "mic", label: "🎙️ Thu âm trực tiếp từ Micro thiết bị của bạn" },
];

function formatTimeDivOSD(us: number): string {
  if (us < 1000) return `${us}us`;
  return `${(us / 1000).toFixed(1).replace(".0", "")}ms`;
}

function getDefaultTimeDivForFreq(freq: number): number {
  if (freq <= 65) return 4; // 5000 us = 5 ms/div
  if (freq <= 280) return 2; // 1000 us = 1 ms/div
  return 1; // 500 us/div
}

function createNoiseBuffer(seed1: number): number[] {
  const arr: number[] = [];
  for (let i = 0; i < 320; i++) {
    arr.push((Math.random() - 0.5) * 1.8 + 0.45 * Math.sin(i * 0.9 + seed1));
  }
  return arr;
}

const SOUND_LEGEND: LegendItem[] = [
  {
    symbol: "f₀ (Hz)",
    name: "Tần số nguồn âm (Âm thoa)",
    role: "Số dao động toàn phần trong 1 giây; quyết định độ cao của âm (440 Hz chuẩn nốt La A4).",
    colorClass: "bg-amber-400 text-slate-950 border-amber-500",
  },
  {
    symbol: "T (s)",
    name: "Chu kì dao động sóng âm",
    role: "Đọc từ màn hình: T = Số ô ngang (N) × TIME/DIV. Suy ra tần số f = 1 / T.",
    colorClass: "bg-cyan-600 text-white border-cyan-700",
  },
  {
    symbol: "TIME/DIV",
    name: "Thang thời gian trục ngang",
    role: "Giá trị thời gian ứng với 1 ô lưới ngang trên dao động kí (tính bằng µs/ô hoặc ms/ô).",
    colorClass: "bg-blue-700 text-white border-blue-800",
  },
  {
    symbol: "VOLTS/DIV",
    name: "Độ nhạy điện áp trục đứng",
    role: "Điều chỉnh độ cao biên độ đồ thị điện áp thu từ Micro qua bộ khuếch đại (mV/ô).",
    colorClass: "bg-rose-600 text-white border-rose-700",
  },
  {
    symbol: "d (cm)",
    name: "Khoảng cách Micro – Âm thoa",
    role: "Chuẩn thực hành là 20 cm. Đưa quá xa làm biên độ sóng yếu và dễ nhiễu tạp âm phòng.",
    colorClass: "bg-emerald-600 text-white border-emerald-700",
  },
  {
    symbol: "ΔT̄, Δf̄",
    name: "Sai số tuyệt đối phép đo",
    role: "Tính trung bình 3 lần đo độc lập trong Bảng 10.1 để kết luận f = f̄ ± Δf.",
    colorClass: "bg-purple-700 text-white border-purple-800",
  },
];

export const SoundFrequencyLab: React.FC<SoundFrequencyLabProps> = ({
  initialConfig,
  externalParams,
  syncSeq,
  onParamsChange,
}) => {
  const resolveInitFreq = (cfg: Record<string, unknown>): number => {
    const raw = cfg.forkFreq ?? cfg.standFreq ?? 440;
    const n = Number(raw);
    return Number.isFinite(n) && n > 0 ? n : 440;
  };

  const [activeTab, setActiveTab] = useState<"lab" | "guide">("lab");
  const [mobileSection, setMobileSection] = useState<"osc" | "bench" | "table">("osc");
  const [audioEnabled, setAudioEnabled] = useState(true);
  const [forkFreq, setForkFreq] = useState<number>(() => resolveInitFreq(initialConfig));
  const [usingMic, setUsingMic] = useState(false);

  const [cableConnected, setCableConnected] = useState(true);
  const [ampPower, setAmpPower] = useState(true);
  const [oscPower, setOscPower] = useState(true);
  const [triggerMode, setTriggerMode] = useState<"AUTO" | "NORM">("AUTO");

  const [distanceCm, setDistanceCm] = useState<number>(() => Number(initialConfig.distanceCm ?? 20));
  const [voltsDivIndex, setVoltsDivIndex] = useState<number>(1); // 50 mV/div
  const [timeDivIndex, setTimeDivIndex] = useState<number>(() =>
    getDefaultTimeDivForFreq(resolveInitFreq(initialConfig))
  );
  const [isFrozen, setIsFrozen] = useState(false);
  const [realVariance, setRealVariance] = useState(true);

  const [waveAsymmetry, setWaveAsymmetry] = useState<number>(() => Number(initialConfig.waveAsymmetry ?? 35));
  const [noiseLevel, setNoiseLevel] = useState<number>(() => Number(initialConfig.noiseLevel ?? 25));
  const [showIdealGhost, setShowIdealGhost] = useState(true);

  const [cursorStartDivs, setCursorStartDivs] = useState(0.6);
  const [cursorSpanDivs, setCursorSpanDivs] = useState<number>(() => {
    const f = resolveInitFreq(initialConfig);
    const td = TIME_DIV_STEPS[getDefaultTimeDivForFreq(f)];
    return Number(Math.max(0.5, Math.min(9.2, 1000000 / f / td)).toFixed(2));
  });

  const [hasStruckOnce, setHasStruckOnce] = useState(true);
  const [isForkVibrating, setIsForkVibrating] = useState(true);
  const [hammerPose, setHammerPose] = useState({ x: 194, y: 314, angle: -8, ringR: 10, ringOp: 0 });

  // Table 10.1 editable values
  const [trialsT, setTrialsT] = useState<[string, string, string]>(["0.00227", "0.00225", "0.00229"]);
  const [trialsF, setTrialsF] = useState<[string, string, string]>(["440.5", "444.4", "436.7"]);

  // Toast UI
  const [toast, setToast] = useState<{ msg: string; emoji: string; visible: boolean }>({
    msg: "",
    emoji: "✅",
    visible: false,
  });
  const toastTimerRef = useRef<number | null>(null);

  const showToast = useCallback((msg: string, emoji = "✅") => {
    setToast({ msg, emoji, visible: true });
    if (toastTimerRef.current) window.clearTimeout(toastTimerRef.current);
    toastTimerRef.current = window.setTimeout(() => {
      setToast((prev) => ({ ...prev, visible: false }));
    }, 2800);
  }, []);

  // Mutable animation & distortion refs for smooth 60fps Canvas drawing without re-render churn
  const canvasRef = useRef<HTMLCanvasElement | null>(null);
  const miniWaveRef = useRef<SVGPathElement | null>(null);
  const strikeRafRef = useRef<number | null>(null);
  const strikeEnergyRef = useRef<number>(0.88);
  const strikeMeasuredFreqRef = useRef<number>(resolveInitFreq(initialConfig));
  const phaseRef = useRef<number>(0);
  const distortionRef = useRef({
    seed1: 0.73,
    seed2: 1.91,
    seed3: 3.17,
    noiseBuffer: Array.from(
      { length: 320 },
      (_, i) => Math.sin(i * 1.7) * 0.4 + Math.cos(i * 3.1) * 0.4 + Math.sin(i * 7.3) * 0.2
    ),
  });

  // Web Audio API refs
  const isMountedRef = useRef(true);
  const micRequestSeqRef = useRef(0);
  const audioCtxRef = useRef<AudioContext | null>(null);
  const micStreamRef = useRef<MediaStream | null>(null);
  const micSourceRef = useRef<MediaStreamAudioSourceNode | null>(null);
  const micAnalyserRef = useRef<AnalyserNode | null>(null);
  const micDataRef = useRef<Float32Array<ArrayBuffer> | null>(null);

  const stopLiveMicrophone = useCallback(() => {
    micRequestSeqRef.current += 1;
    if (micSourceRef.current) {
      try {
        micSourceRef.current.disconnect();
      } catch {
        // ignore disconnect error
      }
      micSourceRef.current = null;
    }
    if (micAnalyserRef.current) {
      try {
        micAnalyserRef.current.disconnect();
      } catch {
        // ignore disconnect error
      }
      micAnalyserRef.current = null;
    }
    if (micStreamRef.current) {
      micStreamRef.current.getTracks().forEach((t) => t.stop());
      micStreamRef.current = null;
    }
    micDataRef.current = null;
    if (isMountedRef.current) {
      setUsingMic(false);
    }
  }, []);

  useEffect(() => {
    isMountedRef.current = true;
    return () => {
      isMountedRef.current = false;
      stopLiveMicrophone();
      if (toastTimerRef.current) {
        window.clearTimeout(toastTimerRef.current);
        toastTimerRef.current = null;
      }
      if (strikeRafRef.current !== null) {
        window.cancelAnimationFrame(strikeRafRef.current);
        strikeRafRef.current = null;
      }
      if (audioCtxRef.current && audioCtxRef.current.state !== "closed") {
        audioCtxRef.current.close().catch(() => {});
      }
      audioCtxRef.current = null;
    };
  }, [stopLiveMicrophone]);

  const triggerHammerAnim = useCallback(() => {
    if (strikeRafRef.current !== null) {
      window.cancelAnimationFrame(strikeRafRef.current);
    }
    const startT = performance.now();
    const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
    const easeOut = (t: number) => 1 - Math.pow(1 - t, 2);

    const tick = () => {
      const u = (performance.now() - startT) / 680;
      if (u >= 1) {
        strikeRafRef.current = null;
        setHammerPose({ x: 194, y: 314, angle: -8, ringR: 10, ringOp: 0 });
        return;
      }
      let hx = 194;
      let hy = 314;
      let ang = -8;
      if (u < 0.3) {
        const t = easeOut(u / 0.3);
        hx = lerp(194, 178, t);
        hy = lerp(314, 122, t);
        ang = lerp(-8, 42, t);
      } else if (u < 0.48) {
        const t = (u - 0.3) / 0.18;
        hx = lerp(178, 154, t);
        hy = lerp(122, 112, t);
        ang = lerp(42, 24, t);
      } else if (u < 0.65) {
        const t = easeOut((u - 0.48) / 0.17);
        hx = lerp(154, 174, t);
        hy = lerp(112, 128, t);
        ang = lerp(24, 38, t);
      } else {
        const t = easeOut((u - 0.65) / 0.35);
        hx = lerp(174, 194, t);
        hy = lerp(128, 314, t);
        ang = lerp(38, -8, t);
      }

      let ringR = 10;
      let ringOp = 0;
      if (u >= 0.45 && u <= 0.96) {
        const pt = (u - 0.45) / 0.51;
        ringR = 10 + pt * 20;
        ringOp = 0.95 * (1 - pt);
      }
      setHammerPose({ x: hx, y: hy, angle: ang, ringR, ringOp });
      strikeRafRef.current = window.requestAnimationFrame(tick);
    };

    strikeRafRef.current = window.requestAnimationFrame(tick);
  }, []);

  const regenerateNoise = useCallback(() => {
    const s1 = Math.random() * Math.PI * 2;
    distortionRef.current = {
      seed1: s1,
      seed2: Math.random() * Math.PI * 2,
      seed3: Math.random() * Math.PI * 2,
      noiseBuffer: createNoiseBuffer(s1),
    };
  }, []);

  const getLocalWavePeriodDivs = useCallback(
    (waveIndex: 1 | 2, targetTimeDivIdx = timeDivIndex, targetFreq = strikeMeasuredFreqRef.current) => {
      const timeDivUs = TIME_DIV_STEPS[targetTimeDivIdx];
      const idealDivs = 1000000 / Math.max(20, targetFreq) / timeDivUs;
      const asymRatio = waveAsymmetry / 100;
      const sign = waveIndex % 2 === 1 ? -1 : 1;
      const stretchFactor =
        1 + sign * asymRatio * (0.14 * Math.sin(distortionRef.current.seed1 + waveIndex * 1.3) + 0.09);
      return Math.max(0.5, Math.min(9.2, Number((idealDivs * stretchFactor).toFixed(2))));
    },
    [timeDivIndex, waveAsymmetry]
  );

  const snapCursorsToWave = useCallback(
    (waveIndex: 1 | 2, targetTimeDivIdx = timeDivIndex, targetFreq = strikeMeasuredFreqRef.current) => {
      const divs1 = getLocalWavePeriodDivs(1, targetTimeDivIdx, targetFreq);
      if (waveIndex === 1) {
        setCursorStartDivs(0.6);
        setCursorSpanDivs(divs1);
      } else {
        const start2 = Math.min(6.5, Number((0.6 + divs1).toFixed(2)));
        setCursorStartDivs(start2);
        setCursorSpanDivs(getLocalWavePeriodDivs(2, targetTimeDivIdx, targetFreq));
      }
    },
    [getLocalWavePeriodDivs, timeDivIndex]
  );

  // Sync external config or exercise lab_params
  const applyConfig = useCallback(
    (cfg: Record<string, unknown>) => {
      const f = resolveInitFreq(cfg);
      setForkFreq(f);
      strikeMeasuredFreqRef.current = f;
      const tdIdx = getDefaultTimeDivForFreq(f);
      setTimeDivIndex(tdIdx);
      if (cfg.distanceCm !== undefined) setDistanceCm(Number(cfg.distanceCm));
      if (cfg.waveAsymmetry !== undefined) setWaveAsymmetry(Number(cfg.waveAsymmetry));
      if (cfg.noiseLevel !== undefined) setNoiseLevel(Number(cfg.noiseLevel));
      snapCursorsToWave(1, tdIdx, f);
    },
    [snapCursorsToWave]
  );

  useEffect(() => {
    applyConfig(initialConfig);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [initialConfig]);

  useEffect(() => {
    if (syncSeq > 0 && externalParams) {
      applyConfig(externalParams);
      setIsFrozen(false);
      strikeEnergyRef.current = 1.0;
    }
  }, [syncSeq, externalParams, applyConfig]);

  useEffect(() => {
    onParamsChange?.({
      forkFreq,
      distanceCm,
      waveAsymmetry,
      noiseLevel,
      timeDivUs: TIME_DIV_STEPS[timeDivIndex],
      voltsDivMv: VOLTS_DIV_STEPS[voltsDivIndex],
    });
  }, [forkFreq, distanceCm, waveAsymmetry, noiseLevel, timeDivIndex, voltsDivIndex, onParamsChange]);

  const playTuningForkSound = useCallback(
    (freqHz: number) => {
      if (!audioEnabled || usingMic) return;
      try {
        const AudioCtx =
          window.AudioContext || (window as unknown as { webkitAudioContext?: typeof AudioContext }).webkitAudioContext;
        if (!AudioCtx) return;
        if (!audioCtxRef.current || audioCtxRef.current.state === "closed") {
          audioCtxRef.current = new AudioCtx();
        }
        const ctx = audioCtxRef.current;
        if (ctx.state === "suspended") ctx.resume().catch(() => {});

        const now = ctx.currentTime;
        const osc = ctx.createOscillator();
        const overtone = ctx.createOscillator();
        const gainNode = ctx.createGain();
        const overtoneGain = ctx.createGain();

        osc.type = "sine";
        osc.frequency.setValueAtTime(freqHz, now);

        overtone.type = "sine";
        overtone.frequency.setValueAtTime(freqHz * 6.27, now);

        gainNode.gain.setValueAtTime(0.001, now);
        gainNode.gain.exponentialRampToValueAtTime(0.24, now + 0.02);
        gainNode.gain.exponentialRampToValueAtTime(0.0008, now + 2.3);

        overtoneGain.gain.setValueAtTime(0.04, now);
        overtoneGain.gain.exponentialRampToValueAtTime(0.0001, now + 0.16);

        osc.connect(gainNode);
        overtone.connect(overtoneGain);
        overtoneGain.connect(gainNode);
        gainNode.connect(ctx.destination);

        osc.onended = () => {
          try {
            osc.disconnect();
            gainNode.disconnect();
          } catch {
            // ignore disconnect error
          }
        };
        overtone.onended = () => {
          try {
            overtone.disconnect();
            overtoneGain.disconnect();
          } catch {
            // ignore disconnect error
          }
        };

        osc.start(now);
        overtone.start(now);
        osc.stop(now + 2.35);
        overtone.stop(now + 0.18);
      } catch {
        // Ignore browser autoplay block
      }
    },
    [audioEnabled, usingMic]
  );

  const strikeTuningFork = useCallback(
    (overrideFreq?: number) => {
      const baseFreq = overrideFreq ?? forkFreq;
      setHasStruckOnce(true);
      setIsForkVibrating(true);
      triggerHammerAnim();
      strikeEnergyRef.current = 1.0;

      const measured = realVariance
        ? Number((baseFreq + (Math.random() - 0.5) * 0.016 * baseFreq).toFixed(2))
        : baseFreq;
      strikeMeasuredFreqRef.current = measured;

      regenerateNoise();
      playTuningForkSound(measured);
      snapCursorsToWave(1, timeDivIndex, measured);

      if (!cableConnected || !ampPower || !oscPower) {
        showToast("Đã gõ âm thoa nhưng chưa bật đủ nguồn hoặc dây đo!", "⚠️");
      } else {
        showToast(`Đã gõ âm thoa (${baseFreq} Hz)! Nhấn RUN/STOP để giữ sóng và đọc chu kì T.`, "🔨");
      }
    },
    [
      ampPower,
      cableConnected,
      forkFreq,
      oscPower,
      playTuningForkSound,
      realVariance,
      regenerateNoise,
      showToast,
      snapCursorsToWave,
      timeDivIndex,
    ]
  );

  const handleSelectSource = async (val: string) => {
    if (val === "mic") {
      stopLiveMicrophone();
      const reqSeq = ++micRequestSeqRef.current;
      try {
        const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
        if (!isMountedRef.current || reqSeq !== micRequestSeqRef.current) {
          stream.getTracks().forEach((t) => t.stop());
          return;
        }
        micStreamRef.current = stream;
        const AudioCtx =
          window.AudioContext || (window as unknown as { webkitAudioContext?: typeof AudioContext }).webkitAudioContext;
        if (!audioCtxRef.current || audioCtxRef.current.state === "closed") {
          audioCtxRef.current = new AudioCtx();
        }
        if (audioCtxRef.current.state === "suspended") {
          audioCtxRef.current.resume().catch(() => {});
        }
        const source = audioCtxRef.current.createMediaStreamSource(stream);
        const analyser = audioCtxRef.current.createAnalyser();
        analyser.fftSize = 2048;
        micSourceRef.current = source;
        micAnalyserRef.current = analyser;
        micDataRef.current = new Float32Array(new ArrayBuffer(analyser.fftSize * 4));
        source.connect(analyser);
        setUsingMic(true);
        showToast("Đã kết nối Micro thiết bị! Hãy phát âm thanh hoặc huýt sáo.", "🎙️");
      } catch {
        if (!isMountedRef.current || reqSeq !== micRequestSeqRef.current) return;
        stopLiveMicrophone();
        setForkFreq(440);
        showToast("Không thể truy cập Micro thực tế. Đã chuyển về Âm thoa 440 Hz.", "⚠️");
      }
      return;
    }

    stopLiveMicrophone();
    const f = parseInt(val, 10) || 440;
    const tdIdx = getDefaultTimeDivForFreq(f);
    setForkFreq(f);
    setTimeDivIndex(tdIdx);
    strikeMeasuredFreqRef.current = f;
    setIsFrozen(false);
    strikeEnergyRef.current = 1.0;
    triggerHammerAnim();
    playTuningForkSound(f);
    snapCursorsToWave(1, tdIdx, f);
    showToast(`Đã chọn nguồn âm f₀ = ${f} Hz và gõ âm thoa!`, "🔨");
  };

  // Animation & Oscilloscope rendering loop
  useEffect(() => {
    let rafId = 0;

    const render = () => {
      if (!isFrozen) {
        phaseRef.current += 0.16;
        if (strikeEnergyRef.current > 0.35) {
          strikeEnergyRef.current *= 0.9992;
        }
      }

      const canvas = canvasRef.current;
      if (canvas) {
        const ctx = canvas.getContext("2d");
        if (ctx) {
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
            if (miniWaveRef.current) {
              miniWaveRef.current.setAttribute("d", "M 374 195 L 492 195");
            }
          } else {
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
            const peakSignalMv = canReceiveSignal ? 125 * distFactor * strikeEnergyRef.current : 0;
            const amplitudeDivs = peakSignalMv / voltsPerDiv;
            const amplitudePx = Math.min(rows * 0.46, amplitudeDivs) * cellH;
            const activeFreq = strikeMeasuredFreqRef.current || forkFreq || 440;
            const phaseOffset = triggerMode === "AUTO" ? 0 : phaseRef.current;
            const asymRatio = waveAsymmetry / 100;
            const noiseRatio = noiseLevel / 100;
            const { seed1, seed2, seed3, noiseBuffer } = distortionRef.current;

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
                : Math.sin(idx * 12.7 + phaseRef.current * 7.1) * 0.55 + (Math.random() - 0.5) * 0.9;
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
            if (usingMic && micAnalyserRef.current && micDataRef.current && canReceiveSignal) {
              micAnalyserRef.current.getFloatTimeDomainData(micDataRef.current);
              const arr = micDataRef.current;
              const sliceWidth = w / arr.length;
              let x = 0;
              for (let i = 0; i < arr.length; i++) {
                const v = arr[i] * (150 / voltsPerDiv);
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

            if (miniPath && miniWaveRef.current) {
              miniWaveRef.current.setAttribute("d", miniPath);
            }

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
          }
        }
      }

      rafId = window.requestAnimationFrame(render);
    };

    rafId = window.requestAnimationFrame(render);
    return () => window.cancelAnimationFrame(rafId);
  }, [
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
  ]);

  // Derived readouts
  const voltsVal = VOLTS_DIV_STEPS[voltsDivIndex];
  const timeValUs = TIME_DIV_STEPS[timeDivIndex];
  const periodUs = cursorSpanDivs * timeValUs;
  const periodS = periodUs / 1000000;
  const liveFreqHz = periodS > 0 ? 1 / periodS : 0;

  // Derived Table 10.1 statistics
  const tableStats = useMemo(() => {
    const parsedT = trialsT.map((s) => parseFloat(s)).filter((v) => !Number.isNaN(v) && v > 0);
    const parsedF = trialsF.map((s) => parseFloat(s)).filter((v) => !Number.isNaN(v) && v > 0);
    const recordedCount = Math.min(parsedT.length, parsedF.length);

    let avgTStr = "?";
    let deltaTDetail = "ΔT̄ = (|T̄ - T₁| + |T̄ - T₂| + |T̄ - T₃|) / 3 = ?";
    let finalTStr = "T = T̄ ± ΔT = ? (s)";

    if (parsedT.length > 0) {
      const avgT = parsedT.reduce((a, b) => a + b, 0) / parsedT.length;
      const decT = avgT >= 0.01 ? 4 : 5;
      avgTStr = avgT.toFixed(decT);
      if (parsedT.length === 3) {
        const diffs = parsedT.map((t) => Math.abs(avgT - t));
        const deltaT = diffs.reduce((a, b) => a + b, 0) / 3;
        deltaTDetail = `ΔT̄ = (${diffs.map((d) => d.toFixed(decT)).join(" + ")}) / 3 = ${deltaT.toFixed(decT)} s`;
        finalTStr = `T = ${avgT.toFixed(decT)} ± ${deltaT.toFixed(decT)} (s)`;
      } else {
        deltaTDetail = `Đã nhập ${parsedT.length}/3 lần đo chu kì T...`;
        finalTStr = `T̄ tạm tính = ${avgT.toFixed(decT)} (s)`;
      }
    }

    let avgFStr = "?";
    let deltaFDetail = "Δf̄ = (|f̄ - f₁| + |f̄ - f₂| + |f̄ - f₃|) / 3 = ?";
    let finalFStr = "f = f̄ ± Δf = ? (Hz)";
    let conclusionText =
      "Tần số sóng âm đo được trên dao động kí gần đúng với tần số ghi trên âm thoa (sai lệch rất nhỏ do nhiễu âm thanh môi trường và sai số đọc số ô trên màn hình).";

    if (parsedF.length > 0) {
      const avgF = parsedF.reduce((a, b) => a + b, 0) / parsedF.length;
      avgFStr = avgF.toFixed(2);
      if (parsedF.length === 3) {
        const diffs = parsedF.map((f) => Math.abs(avgF - f));
        const deltaF = diffs.reduce((a, b) => a + b, 0) / 3;
        deltaFDetail = `Δf̄ = (${diffs.map((d) => d.toFixed(2)).join(" + ")}) / 3 = ${deltaF.toFixed(2)} Hz`;
        finalFStr = `f = ${avgF.toFixed(2)} ± ${deltaF.toFixed(2)} (Hz)`;
        const relSigma = ((deltaF / avgF) * 100).toFixed(2);
        const relErr = (forkFreq > 0 ? (Math.abs(avgF - forkFreq) / forkFreq) * 100 : 0).toFixed(2);
        conclusionText = `Tần số trung bình đo được là f̄ = ${avgF.toFixed(2)} Hz (sai số tỉ đối δf ≈ ${relSigma}%, lệch ${relErr}% so với tần số chuẩn ${forkFreq} Hz ghi trên âm thoa).`;
      } else {
        deltaFDetail = `Đã nhập ${parsedF.length}/3 lần đo tần số f...`;
        finalFStr = `f̄ tạm tính = ${avgF.toFixed(2)} (Hz)`;
      }
    }

    return { recordedCount, avgTStr, deltaTDetail, finalTStr, avgFStr, deltaFDetail, finalFStr, conclusionText };
  }, [trialsT, trialsF, forkFreq]);

  const recordTrial = (idx: 0 | 1 | 2) => {
    if (!cableConnected || !ampPower || !oscPower) {
      showToast("Hãy nối dây đo và bật nguồn trước khi ghi kết quả!", "⚠️");
      return;
    }
    const timeDivUs = TIME_DIV_STEPS[timeDivIndex];
    let measuredDivs = cursorSpanDivs;
    if (realVariance) {
      const offsetDiv = idx === 0 ? 0 : idx === 1 ? -0.04 : 0.04;
      measuredDivs = Math.max(0.2, cursorSpanDivs + offsetDiv);
    }
    const pS = (measuredDivs * timeDivUs) / 1000000;
    const fHz = 1 / pS;
    const tStr = String(pS >= 0.01 ? Number(pS.toFixed(4)) : Number(pS.toFixed(5)));
    const fStr = String(Number(fHz.toFixed(1)));

    setTrialsT((prev) => {
      const next = [...prev] as [string, string, string];
      next[idx] = tStr;
      return next;
    });
    setTrialsF((prev) => {
      const next = [...prev] as [string, string, string];
      next[idx] = fStr;
      return next;
    });
    showToast(`Đã ghi kết quả Lần ${idx + 1}: T = ${tStr} s, f = ${fStr} Hz`, "📝");
  };

  const handleEditT = (idx: 0 | 1 | 2, val: string) => {
    setTrialsT((prev) => {
      const next = [...prev] as [string, string, string];
      next[idx] = val;
      return next;
    });
    const tNum = parseFloat(val);
    if (!Number.isNaN(tNum) && tNum > 0) {
      setTrialsF((prev) => {
        const next = [...prev] as [string, string, string];
        next[idx] = (1 / tNum).toFixed(1);
        return next;
      });
    }
  };

  const handleEditF = (idx: 0 | 1 | 2, val: string) => {
    setTrialsF((prev) => {
      const next = [...prev] as [string, string, string];
      next[idx] = val;
      return next;
    });
  };

  const handleAutoSetup = () => {
    stopLiveMicrophone();
    setDistanceCm(20);
    setCableConnected(true);
    setAmpPower(true);
    setOscPower(true);
    setTriggerMode("AUTO");
    setVoltsDivIndex(1);
    const tdIdx = getDefaultTimeDivForFreq(forkFreq);
    setTimeDivIndex(tdIdx);
    setIsFrozen(false);
    strikeTuningFork();
    showToast("Đã lắp đặt chuẩn Hình 10.4 (d = 20 cm, AUTO, 50mV/div) và gõ âm thoa!", "⚡");
  };

  const handleCanvasClick = (e: React.MouseEvent<HTMLCanvasElement>) => {
    const rect = e.currentTarget.getBoundingClientRect();
    const relX = (e.clientX - rect.left) / rect.width;
    const clickedDiv = relX * 10;
    if (clickedDiv > cursorStartDivs + 0.3) {
      const newSpan = Math.max(0.5, Math.min(9.5, Number((clickedDiv - cursorStartDivs).toFixed(2))));
      setCursorSpanDivs(newSpan);
    }
  };

  // Bench SVG dynamic coords (distanceCm 5..50 -> translate X)
  const offsetX = 50 + (distanceCm / 50) * 225;
  const micTipX = offsetX + 98;
  const midX = (138 + micTipX) / 2;
  const rodTopX = offsetX + 139;

  const stepsStatus = [
    { title: "Bước 1: Khoảng cách", desc: "Đặt micro cách âm thoa 20 cm (Hình 10.4).", done: distanceCm === 20 },
    { title: "Bước 2: Nối dây đo", desc: "Nối micro & bộ khuếch đại vào cổng CH1 dao động kí.", done: cableConnected },
    { title: "Bước 3: Bật nguồn", desc: "Bật công tắc bộ khuếch đại (3) và bật dao động kí (1).", done: ampPower && oscPower },
    { title: "Bước 4: Chỉnh máy", desc: "Đặt TRIGGER ở AUTO, chỉnh VOLTS/DIV & TIME/DIV.", done: triggerMode === "AUTO" },
    { title: "Bước 5: Gõ & STOP", desc: "Dùng búa cao su gõ âm thoa, nhấn STOP để giữ sóng.", done: hasStruckOnce && isFrozen },
    { title: "Bước 6: Ghi Bảng 10.1", desc: "Đọc chu kì T, ghi đủ 3 lần đo và tính tần số f.", done: tableStats.recordedCount >= 3 },
  ];

  const timeDivLabel = timeValUs >= 1000 ? `${timeValUs / 1000} ms/ô` : `${timeValUs} µs/ô`;

  return (
    <div className="flex flex-col bg-slate-100 rounded-2xl border border-slate-200 overflow-hidden">
      <style>{`
        @keyframes sfProngLeft { 0%,100% { transform: translateX(0px); } 25% { transform: translateX(-2px); } 75% { transform: translateX(2px); } }
        @keyframes sfProngRight { 0%,100% { transform: translateX(0px); } 25% { transform: translateX(2px); } 75% { transform: translateX(-2px); } }
        .sf-vibrating-left { animation: sfProngLeft 0.06s infinite linear; }
        .sf-vibrating-right { animation: sfProngRight 0.06s infinite linear; }
      `}</style>

      {/* Lab Banner Header */}
      <div className="bg-gradient-to-r from-sky-800 via-blue-800 to-indigo-900 text-white px-4 py-3 flex flex-wrap items-center justify-between gap-3">
        <div className="flex items-center gap-3">
          <div className="w-9 h-9 rounded-xl bg-amber-400 text-slate-950 flex items-center justify-center font-extrabold text-base shadow shrink-0">
            10
          </div>
          <div>
            <div className="flex items-center gap-2 flex-wrap">
              <span className="text-[11px] font-bold uppercase tracking-wider px-2 py-0.5 rounded bg-sky-600/80 text-sky-100">
                Vật lí 11 • Kết nối tri thức
              </span>
              <span className="text-[11px] text-sky-200">Thực hành Dao động kí (Hình 10.1 – 10.4)</span>
            </div>
            <h3 className="text-sm sm:text-base font-bold leading-tight mt-0.5">
              Thực hành Đo tần số của sóng âm
            </h3>
          </div>
        </div>

        <div className="flex items-center gap-2 flex-wrap">
          <button
            type="button"
            onClick={() => setActiveTab("lab")}
            className={`px-3 py-1.5 rounded-lg text-xs font-semibold transition ${
              activeTab === "lab"
                ? "bg-white text-blue-900 shadow"
                : "bg-blue-700/70 hover:bg-blue-700 text-white"
            }`}
          >
            Phòng thí nghiệm ảo
          </button>
          <button
            type="button"
            onClick={() => setActiveTab("guide")}
            className={`px-3 py-1.5 rounded-lg text-xs font-semibold transition ${
              activeTab === "guide"
                ? "bg-white text-blue-900 shadow"
                : "bg-blue-700/70 hover:bg-blue-700 text-white"
            }`}
          >
            Quy trình thực hành &amp; Lý thuyết
          </button>
          <button
            type="button"
            onClick={handleAutoSetup}
            className="px-3 py-1.5 rounded-lg text-xs font-bold bg-emerald-400 hover:bg-emerald-300 text-slate-950 shadow transition flex items-center gap-1"
          >
            <span>⚡</span> Lắp nhanh theo chuẩn
          </button>
          <button
            type="button"
            onClick={() => {
              const next = !audioEnabled;
              setAudioEnabled(next);
              showToast(next ? "Đã bật âm thanh mô phỏng âm thoa." : "Đã tắt âm thanh.", next ? "🔊" : "🔇");
            }}
            className="px-3 py-1.5 rounded-lg text-xs font-bold bg-amber-400 hover:bg-amber-300 text-slate-950 shadow transition flex items-center gap-1"
          >
            <span>{audioEnabled ? "🔊" : "🔇"}</span>
            <span>{audioEnabled ? "Âm thanh: BẬT" : "Âm thanh: TẮT"}</span>
          </button>
        </div>
      </div>

      {/* Main Lab Content */}
      <div className="p-3 sm:p-4 space-y-4">
        {/* 6-step Progress Tracker */}
        <section className="bg-white rounded-2xl shadow-sm border border-slate-200 p-3">
          <div className="flex items-center justify-between flex-wrap gap-2 mb-2">
            <div className="flex items-center gap-2 flex-wrap">
              <span className="text-[11px] font-bold uppercase tracking-wider text-blue-700 bg-blue-50 px-2.5 py-0.5 rounded-md border border-blue-200">
                Tiến độ thao tác thực hành
              </span>
              <span className="text-xs text-slate-600">
                Thực hiện lần lượt từ Bước 1 đến Bước 6 hoặc nhấn &quot;Lắp nhanh theo chuẩn&quot;
              </span>
            </div>
          </div>

          <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-2 min-w-0">
            {stepsStatus.map((s) => (
              <div
                key={s.title}
                className={`p-2 rounded-xl border text-xs transition ${
                  s.done ? "bg-emerald-50/90 border-emerald-300" : "bg-slate-50 border-slate-200"
                }`}
              >
                <div className="font-bold text-slate-800 flex items-center justify-between gap-1">
                  <span className="truncate">{s.title}</span>
                  <span className={s.done ? "text-emerald-600 font-extrabold shrink-0" : "text-slate-400 font-semibold shrink-0"}>
                    {s.done ? "✓ Xong" : "○ Chờ"}
                  </span>
                </div>
                <p className="text-[11px] text-slate-600 mt-1 leading-snug">{s.desc}</p>
              </div>
            ))}
          </div>
        </section>

        {activeTab === "lab" ? (
          <>
            {/* Mobile Section Switcher (< xl) */}
            <div className="xl:hidden flex items-center gap-1.5 bg-white rounded-xl border border-slate-200 p-1">
              {[
                { id: "osc" as const, label: "1. Dao động kí" },
                { id: "bench" as const, label: "2. Bố trí & Nguồn" },
                { id: "table" as const, label: "3. Bảng 10.1" },
              ].map((tab) => (
                <button
                  key={tab.id}
                  type="button"
                  onClick={() => setMobileSection(tab.id)}
                  className={`flex-1 py-1.5 px-2 rounded-lg text-[11px] font-bold transition-colors ${
                    mobileSection === tab.id
                      ? "bg-blue-600 text-white shadow-2xs"
                      : "text-slate-600 hover:bg-slate-50"
                  }`}
                >
                  {tab.label}
                </button>
              ))}
            </div>

            <div className="grid grid-cols-1 xl:grid-cols-12 gap-4 items-start">
              {/* LEFT COLUMN: Bench SVG (Hình 10.4) & Apparatus Controls */}
              <div className={`${mobileSection === "bench" ? "block" : "hidden xl:block"} xl:col-span-5 bg-white rounded-2xl shadow-sm border border-slate-200 overflow-hidden`}>
                <div className="bg-slate-800 text-white px-4 py-2.5 flex flex-wrap items-center justify-between gap-2">
                  <div>
                    <h4 className="text-xs sm:text-sm font-bold flex items-center gap-1.5">
                      <span>🔬</span> Hình 10.4. Bố trí thí nghiệm đo tần số sóng âm
                    </h4>
                    <p className="text-[11px] text-slate-300">Tương tác trực tiếp với âm thoa (4), micro (2), khuếch đại (3)</p>
                  </div>
                  <span className="font-mono text-xs bg-amber-400 text-slate-950 font-bold px-2 py-0.5 rounded shrink-0">
                    {usingMic ? "Micro Trực tiếp" : `f₀ = ${forkFreq} Hz`}
                  </span>
                </div>

                {/* Bench SVG */}
                <div className="relative w-full bg-[#5b9bd5] border-b border-slate-200 select-none">
                  <svg viewBox="0 0 620 350" className="w-full h-auto block">
                    <defs>
                      <linearGradient id="sfSkyTableGrad" x1="0" y1="0" x2="0" y2="1">
                        <stop offset="0%" stopColor="#5a9bd6" />
                        <stop offset="72%" stopColor="#4a8bc6" />
                        <stop offset="100%" stopColor="#3b78b0" />
                      </linearGradient>
                      <linearGradient id="sfMetalGrad" x1="0" y1="0" x2="1" y2="0">
                        <stop offset="0%" stopColor="#cbd5e1" />
                        <stop offset="50%" stopColor="#f8fafc" />
                        <stop offset="100%" stopColor="#94a3b8" />
                      </linearGradient>
                    </defs>

                    <rect x="0" y="0" width="620" height="350" fill="url(#sfSkyTableGrad)" />
                    <rect x="0" y="275" width="620" height="75" fill="#376fa3" opacity="0.55" />
                    <line x1="0" y1="275" x2="620" y2="275" stroke="#93c5fd" strokeWidth="1" strokeOpacity="0.5" />

                    {/* Distance ruler */}
                    <g>
                      <line x1="138" y1="92" x2={micTipX} y2="92" stroke="#fef08a" strokeWidth="2" strokeDasharray="4 3" />
                      <line x1="138" y1="84" x2="138" y2="100" stroke="#fef08a" strokeWidth="2" />
                      <line x1={micTipX} y1="84" x2={micTipX} y2="100" stroke="#fef08a" strokeWidth="2" />
                      <rect x={midX - 36} y="72" width="72" height="20" rx="4" fill="#0f172a" fillOpacity="0.82" />
                      <text x={midX} y="86" textAnchor="middle" fill="#fef08a" fontSize="11" fontWeight="bold" fontFamily="monospace">
                        d = {distanceCm} cm
                      </text>
                    </g>

                    {/* Acoustic sound waves */}
                    <g opacity={isForkVibrating ? 1 : 0}>
                      <path d="M 150 110 Q 168 135 150 160" fill="none" stroke="#fde047" strokeWidth="2.5" strokeLinecap="round" opacity="0.9" />
                      <path d="M 172 98 Q 196 135 172 172" fill="none" stroke="#fde047" strokeWidth="2.2" strokeLinecap="round" opacity="0.75" />
                      <path d="M 196 86 Q 225 135 196 184" fill="none" stroke="#fde047" strokeWidth="1.8" strokeLinecap="round" opacity="0.6" />
                      <path d="M 220 76 Q 254 135 220 194" fill="none" stroke="#fde047" strokeWidth="1.5" strokeLinecap="round" opacity="0.45" />
                    </g>

                    {/* (4) Tuning Fork & V-Stand */}
                    <g>
                      <circle cx="88" cy="52" r="12" fill="#0f172a" fillOpacity="0.75" />
                      <text x="88" y="56" textAnchor="middle" fill="#ffffff" fontSize="11" fontWeight="bold">(4)</text>

                      <g>
                        <rect x="115" y="176" width="8" height="36" fill="url(#sfMetalGrad)" stroke="#475569" strokeWidth="1" />
                        <path d="M 101 162 Q 101 182 119 182 Q 137 182 137 162" fill="none" stroke="url(#sfMetalGrad)" strokeWidth="9" strokeLinecap="round" />
                        <rect
                          x="96.5"
                          y="72"
                          width="9"
                          height="92"
                          rx="2"
                          fill="url(#sfMetalGrad)"
                          stroke="#64748b"
                          strokeWidth="0.8"
                          className={isForkVibrating ? "sf-vibrating-left" : ""}
                        />
                        <rect
                          x="132.5"
                          y="72"
                          width="9"
                          height="92"
                          rx="2"
                          fill="url(#sfMetalGrad)"
                          stroke="#64748b"
                          strokeWidth="0.8"
                          className={isForkVibrating ? "sf-vibrating-right" : ""}
                        />
                      </g>

                      <polygon points="108,215 128,225 68,295 48,285" fill="#1e293b" stroke="#0f172a" strokeWidth="1.2" />
                      <rect x="44" y="268" width="18" height="14" rx="3" fill="#2dd4bf" stroke="#0f766e" strokeWidth="1.2" />
                      <line x1="53" y1="295" x2="53" y2="306" stroke="#cbd5e1" strokeWidth="3" />
                      <polygon points="124,215 135,228 205,274 195,260" fill="#334155" stroke="#0f172a" strokeWidth="1.2" />
                      <circle cx="120" cy="218" r="16" fill="#1e293b" stroke="#0f172a" strokeWidth="1.5" />
                      <circle cx="122" cy="218" r="7" fill="#eab308" stroke="#713f12" strokeWidth="1.5" />
                    </g>

                    {/* (2) Mic Stand Assembly */}
                    <g transform={`translate(${offsetX.toFixed(1)}, 0)`}>
                      <circle cx="138" cy="40" r="12" fill="#0f172a" fillOpacity="0.75" />
                      <text x="138" y="44" textAnchor="middle" fill="#ffffff" fontSize="11" fontWeight="bold">(2)</text>
                      <polygon points="95,274 185,274 195,288 85,288" fill="#1e293b" stroke="#0f172a" strokeWidth="1.2" />
                      <rect x="136" y="48" width="6" height="228" fill="url(#sfMetalGrad)" stroke="#475569" strokeWidth="0.8" />
                      <circle cx="139" cy="92" r="11" fill="#e2e8f0" stroke="#475569" strokeWidth="1.5" />
                      <circle cx="139" cy="92" r="5" fill="#334155" />
                      <rect x="102" y="88" width="28" height="8" rx="3" fill="#0f172a" />
                      <rect x="96" y="87" width="8" height="10" rx="2" fill="#334155" stroke="#94a3b8" strokeWidth="0.8" />
                    </g>

                    {/* (3) Signal Amplifier Box (clickable) */}
                    <g
                      className="cursor-pointer"
                      onClick={() => {
                        const next = !ampPower;
                        setAmpPower(next);
                        showToast(next ? "Đã bật công tắc bộ khuếch đại tín hiệu (3)." : "Đã tắt bộ khuếch đại tín hiệu (3).", "🎛️");
                      }}
                    >
                      <circle cx="232" cy="222" r="12" fill="#0f172a" fillOpacity="0.75" />
                      <text x="232" y="226" textAnchor="middle" fill="#ffffff" fontSize="11" fontWeight="bold">(3)</text>
                      <polygon points="255,212 315,212 328,296 242,296" fill="#1e293b" stroke="#0f172a" strokeWidth="2" />
                      <polygon points="262,220 308,220 318,278 252,278" fill="#f8fafc" stroke="#94a3b8" strokeWidth="1" />
                      <circle cx="275" cy="245" r="5" fill="#475569" />
                      <line x1="275" y1="245" x2="275" y2={ampPower ? 233 : 256} stroke="#dc2626" strokeWidth="3.5" strokeLinecap="round" />
                      <circle cx="295" cy="245" r="4.5" fill={ampPower ? "#22c55e" : "#475569"} stroke="#334155" strokeWidth="1" />
                      <text x="285" y="268" textAnchor="middle" fill="#0f172a" fontSize="7.5" fontWeight="bold">KHUẾCH ĐẠI</text>
                    </g>

                    {/* Impact ring on right prong when hammer strikes */}
                    <circle
                      cx="144"
                      cy="108"
                      r={hammerPose.ringR}
                      fill="none"
                      stroke="#fef08a"
                      strokeWidth="2.8"
                      opacity={hammerPose.ringOp}
                    />

                    {/* Rubber Hammer (React-controlled SVG transform for crisp arc onto prong) */}
                    <g
                      data-hammer-group="true"
                      transform={`translate(${hammerPose.x.toFixed(1)}, ${hammerPose.y.toFixed(1)}) rotate(${hammerPose.angle.toFixed(1)})`}
                      className="cursor-pointer"
                      onClick={() => strikeTuningFork()}
                    >
                      {/* Invisible larger hit target */}
                      <rect x="-18" y="-18" width="160" height="36" fill="transparent" />
                      {/* Wooden Handle */}
                      <rect x="8" y="-4" width="120" height="8" rx="4" fill="#fde68a" stroke="#b45309" strokeWidth="1.2" />
                      {/* End grip cap */}
                      <rect x="118" y="-5" width="12" height="10" rx="3" fill="#d97706" stroke="#92400e" strokeWidth="0.9" />
                      {/* Metal ferrule collar */}
                      <rect x="7" y="-5" width="7" height="10" rx="1.5" fill="#cbd5e1" stroke="#475569" strokeWidth="0.9" />
                      {/* Black Rubber Ball Head */}
                      <circle cx="0" cy="0" r="13" fill="#1e293b" stroke="#0f172a" strokeWidth="1.6" />
                      <circle cx="-4" cy="-4" r="4" fill="#64748b" opacity="0.55" />
                    </g>

                    {/* Static clickable prompt pill below hammer (never rotates with hammer) */}
                    <g className="cursor-pointer" onClick={() => strikeTuningFork()}>
                      <rect x="176" y="329" width="176" height="17" rx="8.5" fill="#0f172a" fillOpacity="0.65" />
                      <text x="264" y="341" textAnchor="middle" fill="#fef08a" fontSize="10" fontWeight="bold">
                        Nhấn vào búa để gõ âm thoa
                      </text>
                    </g>

                    {/* (1) Mini Oscilloscope on Bench */}
                    <g>
                      <circle cx="585" cy="108" r="12" fill="#0f172a" fillOpacity="0.75" />
                      <text x="585" y="112" textAnchor="middle" fill="#ffffff" fontSize="11" fontWeight="bold">(1)</text>
                      <rect x="360" y="122" width="235" height="162" rx="10" fill="#f1f5f9" stroke="#64748b" strokeWidth="2" />
                      <rect x="378" y="284" width="22" height="6" rx="2" fill="#1e293b" />
                      <rect x="555" y="284" width="22" height="6" rx="2" fill="#1e293b" />
                      <rect x="372" y="136" width="122" height="118" rx="4" fill="#0f172a" stroke="#38bdf8" strokeWidth="1.5" />
                      <line x1="372" y1="195" x2="494" y2="195" stroke="#334155" strokeWidth="1" strokeDasharray="2 2" />
                      <path ref={miniWaveRef} d="M 374 195 L 492 195" fill="none" stroke="#facc15" strokeWidth="2" />

                      <rect x="502" y="136" width="84" height="118" rx="4" fill="#38bdf8" fillOpacity="0.28" stroke="#0284c7" strokeWidth="1" />
                      <circle cx="520" cy="152" r="7" fill="#94a3b8" stroke="#475569" />
                      <rect x="564" y="144" width="16" height="9" rx="2" fill="#22c55e" />
                      <circle cx="520" cy="186" r="6" fill="#cbd5e1" stroke="#475569" />
                      <circle cx="546" cy="186" r="6" fill="#cbd5e1" stroke="#475569" />
                      <circle cx="570" cy="186" r="6" fill="#cbd5e1" stroke="#475569" />
                      <rect x="514" y="202" width="12" height="7" rx="1.5" fill="#ef4444" />
                      <rect x="540" y="202" width="12" height="7" rx="1.5" fill="#facc15" />

                      <circle cx="522" cy="266" r="7" fill="#cbd5e1" stroke="#334155" strokeWidth="2" />
                      <circle cx="522" cy="266" r="2.5" fill="#0f172a" />
                      <circle cx="552" cy="266" r="7" fill="#cbd5e1" stroke="#334155" strokeWidth="2" />
                      <rect x="374" y="264" width="14" height="8" rx="2" fill={oscPower ? "#22c55e" : "#475569"} />
                    </g>

                    {/* Cables */}
                    <g>
                      <path d={`M ${rodTopX} 92 C ${rodTopX + 45} 92, 315 180, 285 220`} fill="none" stroke="#1e293b" strokeWidth="3" />
                      <path
                        d="M 295 232 C 350 245, 445 295, 522 266"
                        fill="none"
                        stroke="#0f172a"
                        strokeWidth="3.5"
                        opacity={cableConnected ? 1 : 0.2}
                      />
                      {cableConnected && (
                        <rect x="516" y="262" width="18" height="9" rx="2" transform="rotate(18 522 266)" fill="#1e293b" />
                      )}
                    </g>
                  </svg>
                </div>

                {/* Apparatus Controls */}
                <div className="p-3.5 space-y-3 bg-slate-50">
                  <div className="grid grid-cols-1 sm:grid-cols-2 gap-2.5">
                    <button
                      type="button"
                      onClick={() => strikeTuningFork()}
                      className="w-full py-2.5 px-3 rounded-xl font-bold text-xs sm:text-sm bg-amber-500 hover:bg-amber-400 active:scale-[0.99] text-slate-950 shadow-sm transition flex items-center justify-center gap-1.5"
                    >
                      <Hammer className="w-4 h-4" />
                      <span>Gõ âm thoa ({forkFreq} Hz)</span>
                    </button>

                    <div>
                      <label className="block text-[11px] font-bold text-slate-700 mb-1">
                        Chọn nguồn âm / Âm thoa (4):
                      </label>
                      <select
                        value={usingMic ? "mic" : String(forkFreq)}
                        onChange={(e) => handleSelectSource(e.target.value)}
                        className="w-full rounded-xl border border-slate-300 bg-white px-2.5 py-2 text-xs font-semibold text-slate-800"
                      >
                        {SAMPLE_PRESETS.map((p) => (
                          <option key={p.value} value={p.value}>
                            {p.label}
                          </option>
                        ))}
                        {!usingMic && !SAMPLE_PRESETS.some((p) => p.value === String(forkFreq)) && (
                          <option value={String(forkFreq)}>Nguồn tùy chỉnh: f = {forkFreq} Hz</option>
                        )}
                      </select>
                    </div>
                  </div>

                  {/* Connections & Power */}
                  <div className="bg-white p-2.5 rounded-xl border border-slate-200 space-y-2">
                    <div className="text-[11px] font-bold text-slate-700 uppercase tracking-wider flex items-center justify-between gap-2">
                      <span>⚡ Kết nối &amp; Nguồn điện</span>
                      <span
                        className={`px-2 py-0.5 rounded-full font-semibold ${
                          cableConnected && ampPower && oscPower
                            ? "bg-emerald-100 text-emerald-800"
                            : "bg-rose-100 text-rose-800"
                        }`}
                      >
                        {cableConnected && ampPower && oscPower ? "Đã kết nối chuẩn" : "Chưa đủ kết nối/nguồn"}
                      </span>
                    </div>
                    <div className="grid grid-cols-1 sm:grid-cols-3 gap-1.5 min-w-0">
                      <button
                        type="button"
                        onClick={() => {
                          const next = !cableConnected;
                          setCableConnected(next);
                          showToast(next ? "Đã cắm dây đo vào cổng CH1." : "Đã rút dây đo khỏi cổng CH1.", "🔌");
                        }}
                        className={`px-2 py-1.5 rounded-lg text-[11px] font-semibold border transition flex items-center justify-between ${
                          cableConnected
                            ? "bg-emerald-50 border-emerald-300 text-emerald-900"
                            : "bg-rose-50 border-rose-300 text-rose-900"
                        }`}
                      >
                        <span>1. CH1</span>
                        <span className="font-bold">{cableConnected ? "NỐI" : "RÚT"}</span>
                      </button>
                      <button
                        type="button"
                        onClick={() => {
                          const next = !ampPower;
                          setAmpPower(next);
                          showToast(next ? "Đã bật bộ khuếch đại (3)." : "Đã tắt bộ khuếch đại (3).", "🎛️");
                        }}
                        className={`px-2 py-1.5 rounded-lg text-[11px] font-semibold border transition flex items-center justify-between ${
                          ampPower
                            ? "bg-emerald-50 border-emerald-300 text-emerald-900"
                            : "bg-rose-50 border-rose-300 text-rose-900"
                        }`}
                      >
                        <span>2. Khuếch đại</span>
                        <span className="font-bold">{ampPower ? "BẬT" : "TẮT"}</span>
                      </button>
                      <button
                        type="button"
                        onClick={() => {
                          const next = !oscPower;
                          setOscPower(next);
                          showToast(next ? "Đã bật dao động kí (1)." : "Đã tắt dao động kí (1).", "📺");
                        }}
                        className={`px-2 py-1.5 rounded-lg text-[11px] font-semibold border transition flex items-center justify-between ${
                          oscPower
                            ? "bg-emerald-50 border-emerald-300 text-emerald-900"
                            : "bg-rose-50 border-rose-300 text-rose-900"
                        }`}
                      >
                        <span>3. Dao động kí</span>
                        <span className="font-bold">{oscPower ? "BẬT" : "TẮT"}</span>
                      </button>
                    </div>
                  </div>

                  {/* Distance + Noise Controls */}
                  <div className="bg-white p-2.5 rounded-xl border border-slate-200 space-y-2.5">
                    <div>
                      <div className="flex items-center justify-between text-xs mb-1">
                        <span className="font-bold text-slate-700">Khoảng cách Micro (2) – Âm thoa (4):</span>
                        <div className="flex items-center gap-2">
                          <span className="font-mono font-bold text-blue-700 bg-blue-50 px-1.5 py-0.5 rounded">
                            {distanceCm} cm {distanceCm === 20 ? "(Chuẩn)" : ""}
                          </span>
                          <button
                            type="button"
                            onClick={() => setDistanceCm(20)}
                            className="text-[11px] text-blue-600 hover:underline font-semibold"
                          >
                            Đặt 20 cm
                          </button>
                        </div>
                      </div>
                      <input
                        type="range"
                        min={5}
                        max={50}
                        step={1}
                        value={distanceCm}
                        onChange={(e) => setDistanceCm(parseInt(e.target.value, 10))}
                        className="w-full accent-blue-600 cursor-pointer"
                      />
                    </div>

                    <label className="flex items-center justify-between pt-2 border-t border-slate-100 text-[11px] text-slate-700 font-medium cursor-pointer">
                      <span>Mô phỏng sai số ngẫu nhiên nhỏ giữa các lần đo (ΔT, Δf):</span>
                      <input
                        type="checkbox"
                        checked={realVariance}
                        onChange={(e) => setRealVariance(e.target.checked)}
                        className="w-4 h-4 accent-blue-600 rounded"
                      />
                    </label>

                    <div className="pt-2 border-t border-slate-200 space-y-2">
                      <div className="flex items-center justify-between gap-2">
                        <span className="text-[11px] font-bold text-rose-700">🌊 Tạp âm & Độ lệch chu kì sóng:</span>
                        <span
                          className={`font-mono text-[10px] px-2 py-0.5 rounded font-bold ${
                            waveAsymmetry === 0 && noiseLevel === 0
                              ? "bg-emerald-100 text-emerald-800"
                              : waveAsymmetry >= 60 || noiseLevel >= 55
                              ? "bg-rose-200 text-rose-950"
                              : "bg-amber-100 text-amber-900"
                          }`}
                        >
                          {waveAsymmetry === 0 && noiseLevel === 0
                            ? "Lí tưởng"
                            : waveAsymmetry >= 60 || noiseLevel >= 55
                            ? "Lệch mạnh"
                            : "Thực tế"}
                        </span>
                      </div>

                      <div className="grid grid-cols-1 sm:grid-cols-3 gap-1.5 min-w-0">
                        <button
                          type="button"
                          onClick={() => {
                            setWaveAsymmetry(0);
                            setNoiseLevel(0);
                            snapCursorsToWave(1);
                          }}
                          className={`py-1 px-1.5 rounded-lg text-[10px] font-bold border transition ${
                            waveAsymmetry === 0 && noiseLevel === 0
                              ? "border-emerald-500 bg-emerald-400 text-slate-950"
                              : "border-slate-300 bg-slate-100 text-slate-700"
                          }`}
                        >
                          1. Lí tưởng
                        </button>
                        <button
                          type="button"
                          onClick={() => {
                            setWaveAsymmetry(35);
                            setNoiseLevel(25);
                            regenerateNoise();
                            snapCursorsToWave(1);
                          }}
                          className={`py-1 px-1.5 rounded-lg text-[10px] font-bold border transition ${
                            (waveAsymmetry > 0 || noiseLevel > 0) && waveAsymmetry < 60 && noiseLevel < 55
                              ? "border-amber-400 bg-amber-400 text-slate-950"
                              : "border-slate-300 bg-slate-100 text-slate-700"
                          }`}
                        >
                          2. Tạp âm vừa
                        </button>
                        <button
                          type="button"
                          onClick={() => {
                            setWaveAsymmetry(75);
                            setNoiseLevel(65);
                            regenerateNoise();
                            snapCursorsToWave(1);
                          }}
                          className={`py-1 px-1.5 rounded-lg text-[10px] font-bold border transition ${
                            waveAsymmetry >= 60 || noiseLevel >= 55
                              ? "border-rose-500 bg-rose-500 text-white"
                              : "border-slate-300 bg-slate-100 text-slate-700"
                          }`}
                        >
                          3. Tạp âm mạnh
                        </button>
                      </div>

                      <div className="grid grid-cols-1 sm:grid-cols-2 gap-2 text-[11px] min-w-0">
                        <div>
                          <div className="flex justify-between font-semibold text-slate-700">
                            <span>Lệch chu kì</span>
                            <span className="font-mono text-rose-700">{waveAsymmetry}%</span>
                          </div>
                          <input
                            type="range"
                            min={0}
                            max={100}
                            step={5}
                            value={waveAsymmetry}
                            onChange={(e) => setWaveAsymmetry(parseInt(e.target.value, 10))}
                            className="w-full accent-rose-600 cursor-pointer"
                          />
                        </div>
                        <div>
                          <div className="flex justify-between font-semibold text-slate-700">
                            <span>Tạp âm nền</span>
                            <span className="font-mono text-amber-700">{noiseLevel}%</span>
                          </div>
                          <input
                            type="range"
                            min={0}
                            max={100}
                            step={5}
                            value={noiseLevel}
                            onChange={(e) => setNoiseLevel(parseInt(e.target.value, 10))}
                            className="w-full accent-amber-500 cursor-pointer"
                          />
                        </div>
                      </div>

                      <div className="flex items-center justify-between text-[11px]">
                        <label className="flex items-center gap-1.5 text-slate-600 cursor-pointer">
                          <input
                            type="checkbox"
                            checked={showIdealGhost}
                            onChange={(e) => setShowIdealGhost(e.target.checked)}
                            className="accent-sky-600"
                          />
                          <span>Đường sóng chuẩn mờ</span>
                        </label>
                        <button
                          type="button"
                          onClick={() => {
                            regenerateNoise();
                            snapCursorsToWave(1);
                          }}
                          className="font-bold text-blue-600 hover:underline"
                        >
                          🎲 Đổi dạng lệch
                        </button>
                      </div>
                    </div>
                  </div>
                </div>
              </div>

              {/* RIGHT COLUMN: Digital Oscilloscope (Hình 10.1 & 10.2) */}
              <div className={`${mobileSection === "osc" ? "block" : "hidden xl:block"} xl:col-span-7 bg-white rounded-2xl shadow-sm border border-slate-200 overflow-hidden`}>
                <div className="bg-slate-800 text-white px-4 py-2.5 flex flex-wrap items-center justify-between gap-2">
                  <div>
                    <h4 className="text-xs sm:text-sm font-bold flex items-center gap-1.5">
                      <span>📺</span> Hình 10.2. Màn hình dao động kí điện tử
                    </h4>
                    <p className="text-[11px] text-slate-300">Chỉnh VOLTS/DIV, TIME/DIV, nhấn STOP để đo chu kì T bằng con trỏ</p>
                  </div>
                  <span
                    className={`font-mono text-xs font-bold px-2.5 py-1 rounded ${
                      isFrozen ? "bg-rose-500 text-white" : "bg-emerald-400 text-slate-950"
                    }`}
                  >
                    {isFrozen ? "HOLD • STOP (Đang giữ sóng)" : "TRIG'D • RUN"}
                  </span>
                </div>

                {/* Front Panel Replica */}
                <div className="p-3 bg-gradient-to-b from-slate-200 to-slate-300 border-b border-slate-300">
                  <div className="bg-[#e8eef5] rounded-2xl p-3 border-2 border-slate-400 shadow-inner grid grid-cols-1 lg:grid-cols-12 gap-3 items-center">
                    {/* LCD Screen */}
                    <div className="lg:col-span-7 bg-[#1e293b] p-2 rounded-xl border-2 border-[#38bdf8] shadow-lg">
                      <div className="flex flex-wrap items-center justify-between gap-1 text-[11px] font-mono px-2 py-1 bg-slate-900 text-slate-200 border-b border-slate-700 rounded-t">
                        <div className="flex items-center gap-2">
                          <span className="px-1.5 bg-amber-400 text-slate-950 font-bold rounded-sm">CH1</span>
                          <span
                            className={`font-bold ${
                              triggerMode === "NORM"
                                ? "text-amber-400"
                                : isFrozen
                                ? "text-rose-400"
                                : "text-emerald-400"
                            }`}
                          >
                            {triggerMode === "NORM" ? "NORM (WAIT)" : isFrozen ? "STOP" : "AUTO"}
                          </span>
                        </div>
                        <div className="flex items-center gap-1">
                          <span className="text-purple-400 font-bold">T</span>
                          <span className="text-sky-300">0.000us</span>
                        </div>
                        <div className="text-amber-300 font-bold">
                          {oscPower && cableConnected && ampPower
                            ? `f = ${(strikeMeasuredFreqRef.current || forkFreq).toFixed(1)} Hz`
                            : "f = --- Hz"}
                        </div>
                      </div>

                      <div className="relative w-full aspect-[5/4] bg-[#05080f] overflow-hidden">
                        <canvas
                          ref={canvasRef}
                          width={600}
                          height={480}
                          onClick={handleCanvasClick}
                          className="w-full h-full block cursor-crosshair touch-none"
                          title="Nhấp vào màn hình để đặt nhanh con trỏ B"
                        />
                      </div>

                      <div className="grid grid-cols-1 sm:grid-cols-3 gap-1 text-[10px] font-mono px-1.5 py-1 bg-slate-900 text-slate-200 border-t border-slate-700 rounded-b min-w-0">
                        <div className="bg-slate-950/90 px-1.5 py-1 rounded border border-slate-700 leading-tight">
                          <div className="text-red-400 font-bold">
                            1 {voltsVal >= 1000 ? `${(voltsVal / 1000).toFixed(1)}V~` : `${voltsVal.toFixed(1)}mV~`} 0.00div
                          </div>
                          <div className="text-amber-300 opacity-80">2 100mV~ 0.00div</div>
                        </div>
                        <div className="bg-slate-950/90 px-1.5 py-1 rounded border border-slate-700 leading-tight text-center">
                          <div className="text-slate-300">(1MS/s) Depth:10K</div>
                          <div className="text-white font-bold">M:{formatTimeDivOSD(timeValUs)}</div>
                        </div>
                        <div className="bg-slate-950/90 px-1.5 py-1 rounded border border-slate-700 leading-tight flex flex-col justify-between items-end">
                          <div className="text-amber-400 font-bold">1 rising 0.00mV</div>
                          <div className="text-cyan-300 font-bold">
                            Δt = {periodUs >= 1000 ? `${(periodUs / 1000).toFixed(2)}ms` : `${periodUs.toFixed(0)}us`}
                          </div>
                        </div>
                      </div>
                    </div>

                    {/* Blue Hardware Panel */}
                    <div className="lg:col-span-5 bg-[#4692dd] rounded-xl p-2.5 text-white border border-blue-700 shadow-inner space-y-2.5">
                      <div className="flex flex-wrap items-center justify-between gap-1.5 pb-2 border-b border-blue-400/50">
                        <span className="text-[11px] font-extrabold uppercase tracking-wider text-sky-100">Bảng Điều Khiển</span>
                        <div className="flex items-center gap-1.5">
                          <button
                            type="button"
                            onClick={() => {
                              setTriggerMode("AUTO");
                              setVoltsDivIndex(1);
                              const td = getDefaultTimeDivForFreq(forkFreq);
                              setTimeDivIndex(td);
                              snapCursorsToWave(1, td, forkFreq);
                              showToast("Đã tự động căn chỉnh thang đo và khớp 1 chu kì sóng!", "✨");
                            }}
                            className="px-2 py-1 rounded-lg text-[11px] font-bold bg-sky-200 hover:bg-white text-slate-900 shadow transition"
                          >
                            AUTOSET
                          </button>
                          <button
                            type="button"
                            onClick={() => {
                              const next = !isFrozen;
                              setIsFrozen(next);
                              showToast(
                                next ? "Đã STOP: Giữ cố định đồ thị sóng để đọc chu kì T." : "Đã RUN: Tiếp tục quét thời gian thực.",
                                next ? "⏸️" : "▶️"
                              );
                            }}
                            className={`px-2.5 py-1 rounded-lg text-[11px] font-extrabold shadow transition ${
                              isFrozen ? "bg-rose-500 text-white" : "bg-emerald-400 text-slate-950"
                            }`}
                          >
                            {isFrozen ? "STOP (Nhấn RUN)" : "RUN / STOP"}
                          </button>
                        </div>
                      </div>

                      {/* TRIGGER */}
                      <div className="bg-blue-900/55 p-2 rounded-lg border border-blue-300/30">
                        <div className="flex items-center justify-between text-[11px] mb-1">
                          <span className="font-bold text-sky-100">TRIGGER:</span>
                          <span
                            className={`font-mono text-[10px] px-1.5 py-0.5 rounded font-bold ${
                              triggerMode === "AUTO" ? "bg-emerald-400 text-slate-950" : "bg-amber-300 text-slate-950"
                            }`}
                          >
                            {triggerMode === "AUTO" ? "AUTO (Chuẩn)" : "NORM (Trôi sóng)"}
                          </span>
                        </div>
                        <div className="grid grid-cols-2 gap-1.5">
                          <button
                            type="button"
                            onClick={() => setTriggerMode("AUTO")}
                            className={`py-1 px-2 rounded text-[11px] font-bold ${
                              triggerMode === "AUTO" ? "bg-amber-400 text-slate-950 shadow" : "bg-blue-800/80 text-blue-100"
                            }`}
                          >
                            AUTO
                          </button>
                          <button
                            type="button"
                            onClick={() => setTriggerMode("NORM")}
                            className={`py-1 px-2 rounded text-[11px] font-bold ${
                              triggerMode === "NORM" ? "bg-amber-400 text-slate-950 shadow" : "bg-blue-800/80 text-blue-100"
                            }`}
                          >
                            NORM
                          </button>
                        </div>
                      </div>

                      {/* VOLTS/DIV */}
                      <div className="bg-blue-900/55 p-2 rounded-lg border border-blue-300/30 space-y-1">
                        <div className="flex items-center justify-between text-[11px]">
                          <span className="font-bold">VOLTS/DIV:</span>
                          <span className="font-mono font-bold text-amber-300">
                            {voltsVal >= 1000 ? `${voltsVal / 1000} V/div` : `${voltsVal} mV/div`}
                          </span>
                        </div>
                        <div className="flex items-center gap-1.5">
                          <button
                            type="button"
                            onClick={() => setVoltsDivIndex((v) => Math.max(0, v - 1))}
                            className="px-2 py-0.5 rounded bg-blue-800 hover:bg-blue-700 font-bold text-xs"
                          >
                            −
                          </button>
                          <input
                            type="range"
                            min={0}
                            max={VOLTS_DIV_STEPS.length - 1}
                            step={1}
                            value={voltsDivIndex}
                            onChange={(e) => setVoltsDivIndex(parseInt(e.target.value, 10))}
                            className="flex-1 accent-amber-400 cursor-pointer"
                          />
                          <button
                            type="button"
                            onClick={() => setVoltsDivIndex((v) => Math.min(VOLTS_DIV_STEPS.length - 1, v + 1))}
                            className="px-2 py-0.5 rounded bg-blue-800 hover:bg-blue-700 font-bold text-xs"
                          >
                            +
                          </button>
                        </div>
                      </div>

                      {/* SEC/DIV */}
                      <div className="bg-blue-900/55 p-2 rounded-lg border border-blue-300/30 space-y-1">
                        <div className="flex items-center justify-between text-[11px]">
                          <span className="font-bold">SEC/DIV (1 ô):</span>
                          <span className="font-mono font-bold text-amber-300">{timeDivLabel}</span>
                        </div>
                        <div className="flex items-center gap-1.5">
                          <button
                            type="button"
                            onClick={() => {
                              const next = Math.max(0, timeDivIndex - 1);
                              setTimeDivIndex(next);
                              snapCursorsToWave(1, next);
                            }}
                            className="px-2 py-0.5 rounded bg-blue-800 hover:bg-blue-700 font-bold text-xs"
                          >
                            −
                          </button>
                          <input
                            type="range"
                            min={0}
                            max={TIME_DIV_STEPS.length - 1}
                            step={1}
                            value={timeDivIndex}
                            onChange={(e) => {
                              const next = parseInt(e.target.value, 10);
                              setTimeDivIndex(next);
                              snapCursorsToWave(1, next);
                            }}
                            className="flex-1 accent-amber-400 cursor-pointer"
                          />
                          <button
                            type="button"
                            onClick={() => {
                              const next = Math.min(TIME_DIV_STEPS.length - 1, timeDivIndex + 1);
                              setTimeDivIndex(next);
                              snapCursorsToWave(1, next);
                            }}
                            className="px-2 py-0.5 rounded bg-blue-800 hover:bg-blue-700 font-bold text-xs"
                          >
                            +
                          </button>
                        </div>
                      </div>

                      {/* Cursors */}
                      <div className="bg-slate-900/85 p-2 rounded-lg border border-cyan-400/40 space-y-1.5">
                        <div className="flex items-center justify-between text-[11px]">
                          <span className="font-bold text-cyan-300">📏 Thước đo 1 chu kì:</span>
                          <button
                            type="button"
                            onClick={() => snapCursorsToWave(1)}
                            className="text-[10px] bg-cyan-400 hover:bg-cyan-300 text-slate-950 font-bold px-2 py-0.5 rounded"
                          >
                            Khớp 1 chu kì
                          </button>
                        </div>
                        <div className="grid grid-cols-1 sm:grid-cols-2 gap-1.5 text-[11px] font-mono min-w-0">
                          <div className="bg-slate-800 px-2 py-0.5 rounded">
                            N: <span className="text-amber-300 font-bold">{cursorSpanDivs.toFixed(2)} ô</span>
                          </div>
                          <div className="bg-slate-800 px-2 py-0.5 rounded">
                            T: <span className="text-emerald-300 font-bold">{periodS.toFixed(5)} s</span>
                          </div>
                        </div>
                        <div className="flex items-center gap-1.5 text-[10px]">
                          <span className="text-slate-300 w-20">Đầu A:</span>
                          <input
                            type="range"
                            min={0.2}
                            max={6.5}
                            step={0.05}
                            value={cursorStartDivs}
                            onChange={(e) => setCursorStartDivs(parseFloat(e.target.value))}
                            className="flex-1 accent-cyan-400 cursor-pointer"
                          />
                        </div>
                        <div className="flex items-center gap-1.5 text-[10px]">
                          <span className="text-slate-300 w-20">Rộng N (ô):</span>
                          <input
                            type="range"
                            min={0.5}
                            max={9.5}
                            step={0.05}
                            value={cursorSpanDivs}
                            onChange={(e) => setCursorSpanDivs(parseFloat(e.target.value))}
                            className="flex-1 accent-cyan-400 cursor-pointer"
                          />
                        </div>
                        <div className="grid grid-cols-1 sm:grid-cols-2 gap-1.5 pt-0.5 min-w-0">
                          <button
                            type="button"
                            onClick={() => snapCursorsToWave(1)}
                            className="py-1 px-1.5 rounded bg-slate-800 hover:bg-slate-700 text-cyan-200 text-[10px] font-semibold border border-cyan-500/30"
                          >
                            Đo Sóng 1
                          </button>
                          <button
                            type="button"
                            onClick={() => snapCursorsToWave(2)}
                            className="py-1 px-1.5 rounded bg-slate-800 hover:bg-slate-700 text-cyan-200 text-[10px] font-semibold border border-cyan-500/30"
                          >
                            Đo Sóng 2 (lệch)
                          </button>
                        </div>
                      </div>
                    </div>
                  </div>
                </div>

                {/* Live Formula Readout + Record Buttons */}
                <div className="p-3.5 bg-slate-50 flex flex-wrap items-center justify-between gap-2.5">
                  <div className="space-y-1 text-xs">
                    <div className="font-semibold text-slate-800">
                      Công thức đọc trên màn hình:{" "}
                      <span className="font-mono bg-white px-2 py-0.5 rounded border border-slate-200 text-blue-800 font-bold">
                        T = Số ô (N) × TIME/DIV
                      </span>
                    </div>
                    <div className="font-mono text-slate-600">
                      N = {cursorSpanDivs.toFixed(2).replace(".", ",")} ô × {timeDivLabel} ={" "}
                      {periodS.toFixed(5).replace(".", ",")} s ⇒ f = 1/T ≈{" "}
                      {liveFreqHz.toFixed(1).replace(".", ",")} Hz
                    </div>
                  </div>

                  <div className="flex items-center gap-1.5 flex-wrap">
                    {([0, 1, 2] as const).map((idx) => (
                      <button
                        key={idx}
                        type="button"
                        onClick={() => recordTrial(idx)}
                        className="px-2.5 py-1.5 rounded-xl text-xs font-bold bg-purple-700 hover:bg-purple-600 text-white shadow-sm transition"
                      >
                        + Ghi Lần {idx + 1}
                      </button>
                    ))}
                  </div>
                </div>
              </div>
            </div>

            {/* BOTTOM ROW: Bảng 10.1 */}
            <section className={`${mobileSection === "table" ? "block" : "hidden xl:block"} bg-white rounded-2xl shadow-sm border border-slate-200 overflow-hidden`}>
              <div className="bg-slate-800 text-white px-4 py-2.5 flex flex-wrap items-center justify-between gap-2">
                <div>
                  <h4 className="text-xs sm:text-sm font-bold flex items-center gap-2">
                    <span>📋</span> Bảng ghi kết quả đo chu kì &amp; xử lí số liệu
                  </h4>
                  <p className="text-[11px] text-slate-300">
                    Nhập trực tiếp hoặc bấm &quot;+ Ghi Lần 1, 2, 3&quot; để tự động tính giá trị trung bình và sai số
                  </p>
                </div>
                <div className="flex items-center gap-2 flex-wrap">
                  <button
                    type="button"
                    onClick={() => {
                      stopLiveMicrophone();
                      setForkFreq(440);
                      setTimeDivIndex(1);
                      setTrialsT(["0.00227", "0.00225", "0.00229"]);
                      setTrialsF(["440.5", "444.4", "436.7"]);
                      snapCursorsToWave(1, 1, 440);
                      showToast("Đã điền bộ số liệu mẫu Âm thoa 440 Hz vào Bảng 10.1!", "📊");
                    }}
                    className="px-2.5 py-1 rounded-lg text-[11px] font-bold bg-amber-400 hover:bg-amber-300 text-slate-950 transition"
                  >
                    Mẫu Âm thoa 440 Hz
                  </button>
                  <button
                    type="button"
                    onClick={() => {
                      stopLiveMicrophone();
                      setForkFreq(50);
                      strikeMeasuredFreqRef.current = 50;
                      setTimeDivIndex(4);
                      setTrialsT(["0.020", "0.019", "0.021"]);
                      setTrialsF(["50", "52", "48"]);
                      snapCursorsToWave(1, 4, 50);
                      showToast("Đã điền mẫu tham khảo 50 Hz!", "📘");
                    }}
                    className="px-2.5 py-1 rounded-lg text-[11px] font-bold bg-sky-400 hover:bg-sky-300 text-slate-950 transition"
                  >
                    Mẫu chuẩn 50 Hz
                  </button>
                  <button
                    type="button"
                    onClick={() => {
                      setTrialsT(["", "", ""]);
                      setTrialsF(["", "", ""]);
                      showToast("Đã xóa trắng Bảng 10.1 để tự đo lại từ đầu.", "🧹");
                    }}
                    className="px-2.5 py-1 rounded-lg text-[11px] font-semibold bg-slate-700 hover:bg-slate-600 text-slate-200 transition"
                  >
                    Xóa bảng (?)
                  </button>
                </div>
              </div>

              <div className="p-4 grid grid-cols-1 lg:grid-cols-12 gap-5 items-start">
                <div className="lg:col-span-7 overflow-x-auto">
                  <table className="w-full text-center border-collapse rounded-xl overflow-hidden shadow-sm text-xs sm:text-sm">
                    <thead>
                      <tr>
                        <th rowSpan={2} className="py-2.5 px-3 font-bold w-1/4 bg-[#bfa2b8] text-[#1e1b18] border-2 border-white">
                          Đại lượng
                        </th>
                        <th colSpan={3} className="py-2 px-3 font-bold bg-[#bfa2b8] text-[#1e1b18] border-2 border-white">
                          Lần đo
                        </th>
                        <th rowSpan={2} className="py-2.5 px-3 font-bold w-1/4 bg-[#bfa2b8] text-[#1e1b18] border-2 border-white">
                          Giá trị trung bình
                        </th>
                      </tr>
                      <tr>
                        <th className="py-1.5 px-2 font-semibold bg-[#dccad8] text-[#1e1b18] border-2 border-white">Lần 1</th>
                        <th className="py-1.5 px-2 font-semibold bg-[#dccad8] text-[#1e1b18] border-2 border-white">Lần 2</th>
                        <th className="py-1.5 px-2 font-semibold bg-[#dccad8] text-[#1e1b18] border-2 border-white">Lần 3</th>
                      </tr>
                    </thead>
                    <tbody>
                      <tr>
                        <td className="py-3 px-3 font-semibold bg-[#e9dfe7] text-slate-900 border-2 border-white">Chu kì T(s)</td>
                        {([0, 1, 2] as const).map((idx) => (
                          <td key={`T-${idx}`} className="p-1.5 bg-[#e9dfe7] border-2 border-white">
                            <input
                              type="number"
                              step="any"
                              placeholder="?"
                              value={trialsT[idx]}
                              onChange={(e) => handleEditT(idx, e.target.value)}
                              className="w-full text-center font-mono font-bold bg-white/90 rounded-lg py-1 px-1.5 border border-purple-300 text-slate-900"
                            />
                          </td>
                        ))}
                        <td className="py-3 px-2 font-mono font-extrabold bg-[#e9dfe7] text-purple-950 border-2 border-white">
                          {tableStats.avgTStr}
                        </td>
                      </tr>
                      <tr>
                        <td className="py-3 px-3 font-semibold bg-[#e9dfe7] text-slate-900 border-2 border-white">Tần số f(Hz)</td>
                        {([0, 1, 2] as const).map((idx) => (
                          <td key={`F-${idx}`} className="p-1.5 bg-[#e9dfe7] border-2 border-white">
                            <input
                              type="number"
                              step="any"
                              placeholder="?"
                              value={trialsF[idx]}
                              onChange={(e) => handleEditF(idx, e.target.value)}
                              className="w-full text-center font-mono font-bold bg-white/90 rounded-lg py-1 px-1.5 border border-purple-300 text-slate-900"
                            />
                          </td>
                        ))}
                        <td className="py-3 px-2 font-mono font-extrabold bg-[#e9dfe7] text-purple-950 border-2 border-white">
                          {tableStats.avgFStr}
                        </td>
                      </tr>
                    </tbody>
                  </table>
                  <p className="text-[11px] text-slate-500 mt-2">
                    💡 Khi nhập Chu kì T(s), hệ thống tự tính f = 1/T (Hz) tương ứng và cập nhật Giá trị trung bình.
                  </p>
                </div>

                {/* Error Calculations */}
                <div className="lg:col-span-5 bg-slate-50 rounded-xl p-3.5 border border-slate-200 space-y-2.5 text-xs">
                  <h5 className="font-bold text-slate-800 uppercase tracking-wider border-b border-slate-200 pb-1.5">
                    📐 Xử lí kết quả & Sai số phép đo (Trang 43)
                  </h5>
                  <div className="bg-white p-2.5 rounded-lg border border-slate-200">
                    <div className="font-semibold text-slate-800">1. Sai số phép đo chu kì (ΔT_dc = 0):</div>
                    <div className="font-mono text-[11px] text-slate-600 mt-1">{tableStats.deltaTDetail}</div>
                    <div className="font-mono font-bold text-blue-800 mt-1">{tableStats.finalTStr}</div>
                  </div>
                  <div className="bg-white p-2.5 rounded-lg border border-slate-200">
                    <div className="font-semibold text-slate-800">2. Sai số phép đo tần số (Δf_dc = 0):</div>
                    <div className="font-mono text-[11px] text-slate-600 mt-1">{tableStats.deltaFDetail}</div>
                    <div className="font-mono font-bold text-emerald-800 mt-1">{tableStats.finalFStr}</div>
                  </div>
                  <div className="bg-amber-50 p-2.5 rounded-lg border border-amber-200 text-xs text-amber-950">
                    <strong>Nhận xét:</strong> {tableStats.conclusionText}
                  </div>
                </div>
              </div>
            </section>
          </>
        ) : (
          /* VIEW 2: SGK GUIDE & QUESTIONS */
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div className="bg-white rounded-2xl shadow-sm border border-slate-200 p-4 space-y-3 text-xs sm:text-sm text-slate-700">
              <h4 className="text-sm sm:text-base font-bold text-sky-700 border-b border-slate-200 pb-2">
                1. Dụng cụ & Tiến hành thí nghiệm (Hình 10.3 – 10.4)
              </h4>
              <ul className="space-y-1.5 list-disc pl-5">
                <li><strong>Dao động kí điện tử và dây đo (1):</strong> Hiển thị đồ thị tín hiệu điện theo thời gian.</li>
                <li><strong>Micro (2):</strong> Thu sóng âm và chuyển thành dao động điện cùng tần số.</li>
                <li><strong>Bộ khuếch đại tín hiệu (3):</strong> Khuếch đại biên độ tín hiệu trước khi đưa vào cổng CH1.</li>
                <li><strong>Âm thoa và búa cao su (4):</strong> Nguồn phát sóng âm chuẩn khi gõ.</li>
              </ul>
              <div className="bg-rose-50 border border-rose-200 rounded-xl p-3 text-rose-950 space-y-1">
                <div className="font-bold text-rose-700">❗ Lưu ý cài đặt dao động kí:</div>
                <ul className="list-disc pl-5 space-y-1 text-xs">
                  <li>Đặt Micro cách âm thoa <strong>20 cm</strong>.</li>
                  <li>Đặt <strong>TRIGGER MODE</strong> ở chế độ <strong>AUTO</strong>.</li>
                  <li>Chỉnh <strong>VOLTS/DIV</strong> và <strong>SEC/DIV</strong> cho tới khi thấy sóng rõ trên màn hình.</li>
                  <li>Nhấn nút <strong>STOP</strong> khi sóng ổn định để đọc chính xác số ô 1 chu kì.</li>
                </ul>
              </div>
            </div>

            <div className="bg-white rounded-2xl shadow-sm border border-slate-200 p-4 space-y-3 text-xs sm:text-sm text-slate-700">
              <h4 className="text-sm sm:text-base font-bold text-indigo-700 border-b border-slate-200 pb-2">
                💡 Giải đáp câu hỏi Báo cáo Thực hành (Trang 41 – 43)
              </h4>
              <div className="p-3 rounded-xl bg-slate-50 border border-slate-200">
                <div className="font-bold text-slate-900">Câu 1 (Hình 10.2 trang 41):</div>
                <p className="text-xs text-slate-600 mt-1">
                  1 chu kì chiếm N ô ngang. Với N = 4 ô ở thang 1 ms/ô thì T = 4 ms ⇒ f = 250 Hz; với thang 500 µs/ô (âm thoa 440 Hz), N ≈ 4,55 ô ⇒ T ≈ 2,27 ms ⇒ f ≈ 440 Hz.
                </p>
              </div>
              <div className="p-3 rounded-xl bg-slate-50 border border-slate-200">
                <div className="font-bold text-slate-900">Câu 2: Tại sao tần số tín hiệu điện bằng tần số âm thoa?</div>
                <p className="text-xs text-slate-600 mt-1">
                  Sóng âm làm màng micro dao động cưỡng bức đúng bằng tần số âm thoa f₀, rồi biến đổi thành dòng điện xoay chiều cùng tần số đưa vào dao động kí.
                </p>
              </div>
              <div className="p-3 rounded-xl bg-slate-50 border border-slate-200">
                <div className="font-bold text-slate-900">Câu 3: Giảm ảnh hưởng của tiếng ồn môi trường?</div>
                <p className="text-xs text-slate-600 mt-1">
                  Thực hiện trong phòng kín yên tĩnh, hướng micro thẳng vào nhánh âm thoa cách 20 cm và nhấn STOP ngay khi đồ thị sin ổn định.
                </p>
              </div>
            </div>
          </div>
        )}
      </div>

      {/* Inline Toast */}
      {toast.visible && (
        <div className="fixed bottom-4 right-4 z-50 max-w-sm bg-slate-900 text-white px-4 py-2.5 rounded-xl shadow-xl border border-slate-700 text-xs sm:text-sm flex items-center gap-2">
          <span className="text-base">{toast.emoji}</span>
          <span>{toast.msg}</span>
        </div>
      )}

      {/* Standard Legend Footer */}
      <SimulationLegend
        title="Chú thích đại lượng, công cụ & vai trò (Thực hành Bài 10)"
        formula="T = N × (TIME/DIV)  •  f = 1 / T  •  δf = Δf̄ / f̄"
        items={SOUND_LEGEND}
      />
    </div>
  );
};
