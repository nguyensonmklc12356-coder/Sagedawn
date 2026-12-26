import React, { useEffect, useMemo, useRef, useState } from "react";
import { Activity } from "lucide-react";
import { syncCanvasSize, useContainerSize } from "./canvasUtils";
import { MobileLabShell } from "./MobileLabShell";
import { Physics3DViewport } from "./Physics3DViewport";
import { SimulationLegend } from "./SimulationLegend";
import { renderSpringFrame } from "./springPendulum/canvasRenderer";
import {
  G_DEFAULT,
  buildNarrationMessage,
  computeInstantKinematics,
  computeOmegaPaceMeta,
  getSpringLegend,
  resolveInitApparatus,
  resolveInitResSubMode,
  resolveInitView,
} from "./springPendulum/constants";
import type {
  ApparatusType,
  OscillatorSample,
  SpringPendulumLabProps,
  ViewFocus,
} from "./springPendulum/constants";
import { SpringControls } from "./springPendulum/SpringControls";
import { SpringToolbar } from "./springPendulum/SpringToolbar";

export const SpringPendulumLab: React.FC<SpringPendulumLabProps> = ({
  initialConfig,
  externalParams,
  syncSeq,
  onParamsChange,
}) => {
  const [focusTopic, setFocusTopic] = useState<string>(String(initialConfig.focusTopic ?? ""));
  const [apparatus, setApparatus] = useState<ApparatusType>(() => resolveInitApparatus(initialConfig));
  const [viewFocus, setViewFocus] = useState<ViewFocus>(() => resolveInitView(initialConfig));

  // Spring parameters
  const [k, setK] = useState(Number(initialConfig.k ?? 50));
  const [m, setM] = useState(Number(initialConfig.m ?? 0.4));
  const [amplitude, setAmplitude] = useState(Number(initialConfig.amplitude ?? 0.1));
  const [phi0Deg, setPhi0Deg] = useState(Number(initialConfig.phi0Deg ?? 0));
  const [damping, setDamping] = useState(Boolean(initialConfig.damping ?? false));
  const [dampingGamma, setDampingGamma] = useState(Number(initialConfig.dampingGamma ?? 0.38));
  const [resSubMode, setResSubMode] = useState<"damped" | "forced">(() => resolveInitResSubMode(initialConfig));
  const [driveFreq, setDriveFreq] = useState(Number(initialConfig.driveFreq ?? 1.78));

  // Simple pendulum parameters
  const [pendulumLen, setPendulumLen] = useState(Number(initialConfig.pendulumLen ?? 1.2)); // meters
  const [pendulumAngleDeg, setPendulumAngleDeg] = useState(Number(initialConfig.pendulumAngleDeg ?? 12)); // degrees
  const [gravityG, setGravityG] = useState(Number(initialConfig.gravityG ?? G_DEFAULT));

  const [speed, setSpeed] = useState<number>(Number(initialConfig.speed ?? 1));
  const [running, setRunning] = useState(true);
  const [showVectors, setShowVectors] = useState(true);

  const wrapRef = useRef<HTMLDivElement | null>(null);
  const canvasRef = useRef<HTMLCanvasElement | null>(null);
  const narrationRef = useRef<HTMLDivElement | null>(null);
  const readoutXRef = useRef<HTMLSpanElement | null>(null);
  const readoutVRef = useRef<HTMLSpanElement | null>(null);
  const readoutARef = useRef<HTMLSpanElement | null>(null);
  const size = useContainerSize(wrapRef);
  const timeRef = useRef(0);
  const historyRef = useRef<OscillatorSample[]>([]);

  const resetHistory = () => {
    timeRef.current = 0;
    historyRef.current = [];
  };

  const applyConfig = (cfg: Record<string, unknown>) => {
    if (cfg.focusTopic !== undefined) setFocusTopic(String(cfg.focusTopic));
    const nextApp = resolveInitApparatus(cfg);
    setApparatus(nextApp);
    setViewFocus(resolveInitView(cfg));
    const nextG = cfg.gravityG !== undefined ? Number(cfg.gravityG) : gravityG;
    const nextM = cfg.m !== undefined ? Number(cfg.m) : m;
    if (cfg.k !== undefined) setK(Number(cfg.k));
    if (cfg.m !== undefined) setM(nextM);
    if (cfg.amplitude !== undefined) setAmplitude(Number(cfg.amplitude));
    if (cfg.phi0Deg !== undefined) setPhi0Deg(Number(cfg.phi0Deg));
    if (cfg.damping !== undefined) setDamping(Boolean(cfg.damping));
    if (cfg.dampingGamma !== undefined) setDampingGamma(Number(cfg.dampingGamma));
    if (
      cfg.resSubMode === "damped" ||
      cfg.resSubMode === "forced" ||
      cfg.apparatus === "forced" ||
      cfg.mode === "forced"
    ) {
      setResSubMode(resolveInitResSubMode(cfg));
    }
    if (cfg.driveFreq !== undefined) setDriveFreq(Number(cfg.driveFreq));
    if (cfg.pendulumLen !== undefined) setPendulumLen(Number(cfg.pendulumLen));
    if (cfg.pendulumAngleDeg !== undefined) setPendulumAngleDeg(Number(cfg.pendulumAngleDeg));
    if (cfg.gravityG !== undefined) setGravityG(nextG);
    if (cfg.omega !== undefined && Number(cfg.omega) > 0) {
      const targetW = Number(cfg.omega);
      if (nextApp === "pendulum") {
        setPendulumLen(Math.max(0.15, Math.min(3.0, Number((nextG / (targetW * targetW)).toFixed(2)))));
      } else {
        setK(Math.max(2, Math.min(250, Number((targetW * targetW * nextM).toFixed(1)))));
      }
    }
    if (cfg.speed !== undefined) setSpeed(Number(cfg.speed));
    resetHistory();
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
      apparatus,
      viewFocus,
      mode: apparatus,
      k,
      m,
      amplitude,
      phi0Deg,
      damping,
      dampingGamma,
      resSubMode,
      driveFreq,
      pendulumLen,
      pendulumAngleDeg,
      gravityG,
      speed,
    });
  }, [
    apparatus,
    viewFocus,
    k,
    m,
    amplitude,
    phi0Deg,
    damping,
    dampingGamma,
    resSubMode,
    driveFreq,
    pendulumLen,
    pendulumAngleDeg,
    gravityG,
    speed,
    onParamsChange,
  ]);

  // Derived physics quantities depending on apparatus
  const omega0 = useMemo(() => {
    if (apparatus === "pendulum") {
      return Math.sqrt(gravityG / Math.max(0.15, pendulumLen));
    }
    return Math.sqrt(k / Math.max(0.05, m));
  }, [apparatus, gravityG, pendulumLen, k, m]);

  const f0 = useMemo(() => omega0 / (2 * Math.PI), [omega0]);
  const isForcedResonance = apparatus === "resonance" && resSubMode === "forced";
  const isDampingActive = damping || (apparatus === "resonance" && resSubMode === "damped");
  const activeOmega = isForcedResonance ? 2 * Math.PI * driveFreq : omega0;
  const activePeriod = (2 * Math.PI) / Math.max(0.1, activeOmega);
  const deltaL0 = useMemo(() => (m * 10) / Math.max(1, k), [m, k]);

  const omegaPaceMeta = useMemo(() => computeOmegaPaceMeta(activeOmega), [activeOmega]);

  const handleSetOmegaDirect = (newOmega: number) => {
    const wClamped =
      apparatus === "pendulum" ? Math.max(1.8, Math.min(8.0, newOmega)) : Math.max(2.0, Math.min(20.0, newOmega));
    if (apparatus === "pendulum") {
      const targetLen = Number((gravityG / (wClamped * wClamped)).toFixed(2));
      setPendulumLen(Math.max(0.15, Math.min(3.0, targetLen)));
      return;
    }
    if (isForcedResonance) {
      setDriveFreq(Number((wClamped / (2 * Math.PI)).toFixed(2)));
      return;
    }
    const neededK = wClamped * wClamped * m;
    if (neededK <= 240) {
      setK(Math.max(2, Number(neededK.toFixed(1))));
    } else {
      setK(240);
      setM(Math.max(0.1, Math.min(2.0, Number((240 / (wClamped * wClamped)).toFixed(2)))));
    }
  };

  const maxLinearAmp = useMemo(() => {
    if (apparatus === "pendulum") {
      return pendulumLen * ((pendulumAngleDeg * Math.PI) / 180);
    }
    return amplitude;
  }, [apparatus, pendulumLen, pendulumAngleDeg, amplitude]);

  const resonanceAmp = useMemo(() => {
    const zeta = isDampingActive ? Math.max(0.08, dampingGamma * 0.45) : 0.04;
    const r = driveFreq / Math.max(0.1, f0);
    const denom = Math.sqrt((1 - r * r) ** 2 + (2 * zeta * r) ** 2);
    return Math.min(amplitude * 2.2, (amplitude * 0.28) / Math.max(0.11, denom));
  }, [driveFreq, f0, isDampingActive, dampingGamma, amplitude]);

  useEffect(() => {
    if (viewFocus === "model3d") return;
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = syncCanvasSize(canvas, size.width, size.height);
    if (!ctx) return;

    let animId = 0;
    let lastTs = performance.now();

    const render = (now: number) => {
      const dt = Math.min(0.05, (now - lastTs) / 1000) * (running ? speed : 0);
      lastTs = now;
      timeRef.current += dt;

      const kin = computeInstantKinematics({
        t: timeRef.current,
        apparatus,
        k,
        m,
        phi0Deg,
        dampingGamma,
        isDampingActive,
        isForcedResonance,
        driveFreq,
        omega0,
        maxLinearAmp,
        resonanceAmp,
      });

      if (running && dt > 0) {
        historyRef.current.push({
          t: kin.t,
          x: kin.x,
          v: kin.v,
          a: kin.aAcc,
          wKin: kin.wKin,
          wPot: kin.wPot,
          wTotal: kin.wTotal,
          curA: kin.curA,
        });
        if (historyRef.current.length > 260) historyRef.current.shift();
      }

      if (readoutXRef.current) {
        readoutXRef.current.textContent = `${(kin.x * 100).toFixed(1)} cm`;
      }
      if (readoutVRef.current) {
        readoutVRef.current.textContent = `${kin.v >= 0 ? "+" : ""}${kin.v.toFixed(2)} m/s`;
      }
      if (readoutARef.current) {
        readoutARef.current.textContent = `${kin.aAcc >= 0 ? "+" : ""}${kin.aAcc.toFixed(2)} m/s²`;
      }
      if (narrationRef.current) {
        narrationRef.current.textContent = buildNarrationMessage({
          running,
          isDampingActive,
          isForcedResonance,
          dampingGamma,
          kin,
        });
      }

      const w = size.width;
      const h = size.height;
      syncCanvasSize(canvas, w, h);
      renderSpringFrame(ctx, {
        w,
        h,
        viewFocus,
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
        history: historyRef.current,
      });

      if (running) {
        animId = requestAnimationFrame(render);
      }
    };

    animId = requestAnimationFrame(render);
    return () => cancelAnimationFrame(animId);
  }, [
    apparatus,
    viewFocus,
    k,
    m,
    amplitude,
    phi0Deg,
    damping,
    dampingGamma,
    resSubMode,
    isDampingActive,
    isForcedResonance,
    driveFreq,
    pendulumLen,
    pendulumAngleDeg,
    gravityG,
    speed,
    running,
    showVectors,
    omega0,
    f0,
    deltaL0,
    maxLinearAmp,
    resonanceAmp,
    size.width,
    size.height,
  ]);

  const springLegend = useMemo(() => getSpringLegend(apparatus), [apparatus]);

  return (
    <MobileLabShell
      desktopViewportHeightClass="lg:h-[420px]"
      toolbar={
        <SpringToolbar
          apparatus={apparatus}
          viewFocus={viewFocus}
          focusTopic={focusTopic}
          speed={speed}
          running={running}
          showVectors={showVectors}
          isForcedResonance={isForcedResonance}
          resSubMode={resSubMode}
          activeOmega={activeOmega}
          omega0={omega0}
          activePeriod={activePeriod}
          maxLinearAmp={maxLinearAmp}
          deltaL0={deltaL0}
          omegaPaceMeta={omegaPaceMeta}
          onSelectApparatus={(ap) => {
            setApparatus(ap);
            resetHistory();
          }}
          onSelectViewFocus={setViewFocus}
          onSetSpeed={setSpeed}
          onToggleVectors={() => setShowVectors((v) => !v)}
          onToggleRunning={() => setRunning((r) => !r)}
          onReset={resetHistory}
          onApplyConfig={applyConfig}
          onSelectResSubMode={(mode) => {
            setResSubMode(mode);
            if (mode === "damped") setDamping(true);
            resetHistory();
          }}
          onSnapDriveFreq={() => setDriveFreq(Number(f0.toFixed(2)))}
        />
      }
      strip={
        <div className="px-3.5 py-2 bg-slate-50 border-b border-slate-200 flex flex-wrap items-center justify-between gap-2 text-xs text-slate-700 shrink-0">
          <div className="flex items-start sm:items-center gap-2 w-full sm:w-auto sm:flex-1 min-w-0">
            <Activity className="w-4 h-4 text-blue-600 shrink-0" />
            <div ref={narrationRef} className="font-medium leading-snug text-slate-700">
              Chế độ chạy liên tục: Vectơ Xanh lá là vận tốc v⃗ · Vectơ Đỏ là gia tốc a⃗ (luôn hướng về O). Nhấn Dừng để phân tích chi tiết.
            </div>
          </div>
          <div className="flex items-center gap-1.5 font-mono-num text-[11px] shrink-0 flex-wrap">
            <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded-md bg-white border border-slate-200 min-w-[84px] justify-between">
              <span className="text-slate-400">x</span>
              <span ref={readoutXRef} className="font-bold text-slate-900 tabular-nums">0.0 cm</span>
            </span>
            <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded-md bg-emerald-50 border border-emerald-200 min-w-[96px] justify-between">
              <span className="text-emerald-700 font-bold">v</span>
              <span ref={readoutVRef} className="font-bold text-emerald-900 tabular-nums">+0.00 m/s</span>
            </span>
            <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded-md bg-red-50 border border-red-200 min-w-[104px] justify-between">
              <span className="text-red-700 font-bold">a</span>
              <span ref={readoutARef} className="font-bold text-red-900 tabular-nums">+0.00 m/s²</span>
            </span>
          </div>
        </div>
      }
      viewport={
        <div className="relative flex-1 min-h-0 p-2 bg-slate-100/50 flex">
          <div ref={wrapRef} className="relative flex-1 rounded-xl overflow-hidden bg-white border border-slate-200">
            {viewFocus === "model3d" ? (
              <div className="absolute inset-0">
                <Physics3DViewport
                  params={{
                    scene: "spring",
                    springMode: apparatus,
                    k,
                    m,
                    amplitude,
                    phi0Deg,
                    damping: isDampingActive,
                    dampingGamma,
                    resSubMode,
                    driveFreq,
                    omega0,
                    resonanceAmp,
                    deltaL0,
                    pendulumLen,
                    pendulumAngleDeg,
                    gravityG,
                    running,
                    speed,
                    showVectors,
                  }}
                  hudText={`ω = ${activeOmega.toFixed(2)} rad/s (${omegaPaceMeta.label})${isDampingActive ? ` | Ma sát γ = ${dampingGamma.toFixed(2)}/s (Vàng cam: F_ms ngược v)` : ""} | Xanh lá: v | Đỏ: a`}
                />
              </div>
            ) : (
              <>
                <canvas ref={canvasRef} className="absolute inset-0 w-full h-full block touch-pan-y" />
                {viewFocus === "model2d" && (
                  <div className="pointer-events-none hidden sm:flex absolute top-3 right-3 items-center gap-3 px-3 py-1.5 rounded-xl bg-white/95 border border-slate-200 text-[11px] font-semibold text-slate-700 shadow-xs flex-wrap max-w-[60%] justify-end">
                    <span className="inline-flex items-center gap-1.5">
                      <span className="w-2.5 h-2.5 rounded-full bg-emerald-500" />
                      v (Vận tốc)
                    </span>
                    <span className="inline-flex items-center gap-1.5">
                      <span className="w-2.5 h-2.5 rounded-full bg-red-600" />
                      a (Gia tốc)
                    </span>
                    {isDampingActive ? (
                      <span className="inline-flex items-center gap-1.5 text-amber-700 font-bold">
                        <span className="w-2.5 h-2.5 rounded-full bg-amber-600" />
                        {apparatus === "horizontal" || apparatus === "resonance" ? "F_ms (Ma sát)" : "F_cản"}
                      </span>
                    ) : (
                      <span className="inline-flex items-center gap-1.5">
                        <span className="w-2.5 h-2.5 rounded-full bg-blue-600" />
                        {apparatus === "pendulum" ? "T, P" : apparatus === "vertical" ? "Fđh" : "F_kv"}
                      </span>
                    )}
                  </div>
                )}
              </>
            )}
          </div>
        </div>
      }
      controls={
        <SpringControls
          apparatus={apparatus}
          isForcedResonance={isForcedResonance}
          isDampingActive={isDampingActive}
          damping={damping}
          dampingGamma={dampingGamma}
          activeOmega={activeOmega}
          omega0={omega0}
          f0={f0}
          k={k}
          m={m}
          amplitude={amplitude}
          phi0Deg={phi0Deg}
          driveFreq={driveFreq}
          pendulumLen={pendulumLen}
          pendulumAngleDeg={pendulumAngleDeg}
          gravityG={gravityG}
          maxLinearAmp={maxLinearAmp}
          omegaPaceMeta={omegaPaceMeta}
          onSetOmegaDirect={handleSetOmegaDirect}
          onPendulumLenChange={setPendulumLen}
          onPendulumAngleChange={setPendulumAngleDeg}
          onGravityChange={setGravityG}
          onPhi0Change={setPhi0Deg}
          onKChange={setK}
          onMChange={setM}
          onAmplitudeChange={setAmplitude}
          onDriveFreqChange={setDriveFreq}
          onTogglePendulumDamping={(checked) => {
            setDamping(checked);
            resetHistory();
          }}
          onToggleSpringDamping={(checked) => {
            setDamping(checked);
            if (!checked && apparatus === "resonance") setResSubMode("forced");
            resetHistory();
          }}
          onDampingGammaChange={(val) => {
            setDampingGamma(val);
            resetHistory();
          }}
        />
      }
      extra={
        <SimulationLegend
          title="Chú thích đại lượng, màu sắc & vai trò (Dao động cơ)"
          formula={springLegend.formula}
          items={springLegend.items}
        />
      }
    />
  );
};
