import React, { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { SimulationLegend } from "./SimulationLegend";
import { BenchApparatusPanel } from "./soundFreq/BenchApparatusPanel";
import {
  INITIAL_HAMMER_POSE,
  SOUND_LEGEND,
  TIME_DIV_STEPS,
  VOLTS_DIV_STEPS,
  computeTableStats,
  createInitialDistortionState,
  createNoiseBuffer,
  getDefaultTimeDivForFreq,
  resolveInitFreq,
} from "./soundFreq/constants";
import type { HammerPose, SoundFrequencyLabProps } from "./soundFreq/constants";
import { LabGuideView } from "./soundFreq/LabGuideView";
import { MeasurementTableSection } from "./soundFreq/MeasurementTableSection";
import { OscilloscopePanel } from "./soundFreq/OscilloscopePanel";
import { renderOscilloscopeFrame } from "./soundFreq/oscilloscopeRenderer";
import { useSoundAudio } from "./soundFreq/useSoundAudio";

export const SoundFrequencyLab: React.FC<SoundFrequencyLabProps> = ({
  initialConfig,
  externalParams,
  syncSeq,
  onParamsChange,
}) => {
  const [activeTab, setActiveTab] = useState<"lab" | "guide">("lab");
  const [mobileSection, setMobileSection] = useState<"osc" | "bench" | "table">("osc");
  const [audioEnabled, setAudioEnabled] = useState(true);
  const [forkFreq, setForkFreq] = useState<number>(() => resolveInitFreq(initialConfig));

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
  const [hammerPose, setHammerPose] = useState<HammerPose>(INITIAL_HAMMER_POSE);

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
  const distortionRef = useRef(createInitialDistortionState());

  const handleMicConnected = useCallback(() => {
    showToast("Đã kết nối Micro thiết bị! Hãy phát âm thanh hoặc huýt sáo.", "🎙️");
  }, [showToast]);

  const handleMicUnavailable = useCallback(() => {
    setForkFreq(440);
    showToast("Không thể truy cập Micro thực tế. Đã chuyển về Âm thoa 440 Hz.", "⚠️");
  }, [showToast]);

  const {
    usingMic,
    micAnalyserRef,
    micDataRef,
    stopLiveMicrophone,
    playTuningForkSound,
    startLiveMicrophone,
  } = useSoundAudio({
    audioEnabled,
    onMicConnected: handleMicConnected,
    onMicUnavailable: handleMicUnavailable,
  });

  useEffect(() => {
    return () => {
      if (toastTimerRef.current) {
        window.clearTimeout(toastTimerRef.current);
        toastTimerRef.current = null;
      }
      if (strikeRafRef.current !== null) {
        window.cancelAnimationFrame(strikeRafRef.current);
        strikeRafRef.current = null;
      }
    };
  }, []);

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
        setHammerPose(INITIAL_HAMMER_POSE);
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
      triggerHammerAnim,
    ]
  );

  const handleSelectSource = async (val: string) => {
    if (val === "mic") {
      await startLiveMicrophone();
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
        const miniPath = renderOscilloscopeFrame(canvas, {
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
          phase: phaseRef.current,
          strikeEnergy: strikeEnergyRef.current,
          measuredFreq: strikeMeasuredFreqRef.current,
          distortion: distortionRef.current,
          micAnalyser: micAnalyserRef.current,
          micData: micDataRef.current,
        });
        if (miniPath && miniWaveRef.current) {
          miniWaveRef.current.setAttribute("d", miniPath);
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
    micAnalyserRef,
    micDataRef,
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

  const tableStats = useMemo(
    () => computeTableStats(trialsT, trialsF, forkFreq),
    [trialsT, trialsF, forkFreq]
  );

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
              <BenchApparatusPanel
                visibleOnMobile={mobileSection === "bench"}
                usingMic={usingMic}
                forkFreq={forkFreq}
                distanceCm={distanceCm}
                isForkVibrating={isForkVibrating}
                ampPower={ampPower}
                oscPower={oscPower}
                cableConnected={cableConnected}
                hammerPose={hammerPose}
                realVariance={realVariance}
                waveAsymmetry={waveAsymmetry}
                noiseLevel={noiseLevel}
                showIdealGhost={showIdealGhost}
                miniWaveRef={miniWaveRef}
                onStrikeTuningFork={strikeTuningFork}
                onSelectSource={handleSelectSource}
                onToggleCable={() => {
                  const next = !cableConnected;
                  setCableConnected(next);
                  showToast(next ? "Đã cắm dây đo vào cổng CH1." : "Đã rút dây đo khỏi cổng CH1.", "🔌");
                }}
                onToggleAmpPower={() => {
                  const next = !ampPower;
                  setAmpPower(next);
                  showToast(next ? "Đã bật bộ khuếch đại (3)." : "Đã tắt bộ khuếch đại (3).", "🎛️");
                }}
                onToggleOscPower={() => {
                  const next = !oscPower;
                  setOscPower(next);
                  showToast(next ? "Đã bật dao động kí (1)." : "Đã tắt dao động kí (1).", "📺");
                }}
                onDistanceChange={setDistanceCm}
                onRealVarianceChange={setRealVariance}
                onWaveAsymmetryChange={setWaveAsymmetry}
                onNoiseLevelChange={setNoiseLevel}
                onShowIdealGhostChange={setShowIdealGhost}
                onApplyNoisePreset={(asym, noise, regen) => {
                  setWaveAsymmetry(asym);
                  setNoiseLevel(noise);
                  if (regen) regenerateNoise();
                  snapCursorsToWave(1);
                }}
                onRegenerateDistortion={() => {
                  regenerateNoise();
                  snapCursorsToWave(1);
                }}
              />

              <OscilloscopePanel
                visibleOnMobile={mobileSection === "osc"}
                canvasRef={canvasRef}
                isFrozen={isFrozen}
                triggerMode={triggerMode}
                oscPower={oscPower}
                cableConnected={cableConnected}
                ampPower={ampPower}
                displayedFreqHz={strikeMeasuredFreqRef.current || forkFreq}
                voltsDivIndex={voltsDivIndex}
                timeDivIndex={timeDivIndex}
                voltsVal={voltsVal}
                timeValUs={timeValUs}
                timeDivLabel={timeDivLabel}
                periodUs={periodUs}
                periodS={periodS}
                liveFreqHz={liveFreqHz}
                cursorStartDivs={cursorStartDivs}
                cursorSpanDivs={cursorSpanDivs}
                onCanvasClick={handleCanvasClick}
                onAutoset={() => {
                  setTriggerMode("AUTO");
                  setVoltsDivIndex(1);
                  const td = getDefaultTimeDivForFreq(forkFreq);
                  setTimeDivIndex(td);
                  snapCursorsToWave(1, td, forkFreq);
                  showToast("Đã tự động căn chỉnh thang đo và khớp 1 chu kì sóng!", "✨");
                }}
                onToggleRunStop={() => {
                  const next = !isFrozen;
                  setIsFrozen(next);
                  showToast(
                    next ? "Đã STOP: Giữ cố định đồ thị sóng để đọc chu kì T." : "Đã RUN: Tiếp tục quét thời gian thực.",
                    next ? "⏸️" : "▶️"
                  );
                }}
                onTriggerModeChange={setTriggerMode}
                onVoltsDivIndexChange={setVoltsDivIndex}
                onTimeDivIndexChange={(next) => {
                  setTimeDivIndex(next);
                  snapCursorsToWave(1, next);
                }}
                onCursorStartChange={setCursorStartDivs}
                onCursorSpanChange={setCursorSpanDivs}
                onSnapCursorsToWave={(waveIdx) => snapCursorsToWave(waveIdx)}
                onRecordTrial={recordTrial}
              />
            </div>

            <MeasurementTableSection
              visibleOnMobile={mobileSection === "table"}
              trialsT={trialsT}
              trialsF={trialsF}
              tableStats={tableStats}
              onEditT={handleEditT}
              onEditF={handleEditF}
              onFillSample440={() => {
                stopLiveMicrophone();
                setForkFreq(440);
                setTimeDivIndex(1);
                setTrialsT(["0.00227", "0.00225", "0.00229"]);
                setTrialsF(["440.5", "444.4", "436.7"]);
                snapCursorsToWave(1, 1, 440);
                showToast("Đã điền bộ số liệu mẫu Âm thoa 440 Hz vào Bảng 10.1!", "📊");
              }}
              onFillSample50={() => {
                stopLiveMicrophone();
                setForkFreq(50);
                strikeMeasuredFreqRef.current = 50;
                setTimeDivIndex(4);
                setTrialsT(["0.020", "0.019", "0.021"]);
                setTrialsF(["50", "52", "48"]);
                snapCursorsToWave(1, 4, 50);
                showToast("Đã điền mẫu tham khảo 50 Hz!", "📘");
              }}
              onClearTable={() => {
                setTrialsT(["", "", ""]);
                setTrialsF(["", "", ""]);
                showToast("Đã xóa trắng Bảng 10.1 để tự đo lại từ đầu.", "🧹");
              }}
            />
          </>
        ) : (
          <LabGuideView />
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
