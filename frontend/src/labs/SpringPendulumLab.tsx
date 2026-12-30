import React, { useEffect, useMemo, useRef, useState } from "react";
import { BookOpen, ChevronDown, Pause, Play, RotateCcw, StepForward, Timer } from "lucide-react";
import "./springPendulum/spring.css";
import { syncCanvasSize, useContainerSize } from "./canvasUtils";
import { Physics3DViewport } from "./Physics3DViewport";
import { renderSpringFrame } from "./springPendulum/canvasRenderer";
import {
  G_DEFAULT,
  computeInstantKinematics,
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
  const clock = useRef<HTMLSpanElement>(null);
  const energy = useRef<HTMLDivElement>(null);
  const kinetic = useRef<HTMLSpanElement>(null);
  const potential = useRef<HTMLSpanElement>(null);
  const total = useRef<HTMLSpanElement>(null);
  const [revision, refresh] = useState(0);
  const [expanded, setExpanded] = useState(false);
  useEffect(() => {
    if (!expanded) return;
    const onKey = (e: KeyboardEvent) => { if (e.key === "Escape") setExpanded(false); };
    const old = document.body.style.overflow;
    document.body.style.overflow = "hidden";
    document.addEventListener("keydown", onKey);
    return () => {
      document.body.style.overflow = old;
      document.removeEventListener("keydown", onKey);
    };
  }, [expanded]);
  const readoutXRef = useRef<HTMLSpanElement | null>(null);
  const readoutVRef = useRef<HTMLSpanElement | null>(null);
  const readoutARef = useRef<HTMLSpanElement | null>(null);
  const size = useContainerSize(wrapRef);
  const timeRef = useRef(0);
  const historyRef = useRef<OscillatorSample[]>([]);

  const resetHistory = React.useCallback(() => {
    timeRef.current = 0;
    historyRef.current = [];
    refresh(n => n + 1);
  }, []);

  const current = useRef({ m, gravityG });
  useEffect(() => { current.current = { m, gravityG }; }, [m, gravityG]);

  const applyConfig = React.useCallback((cfg: Record<string, unknown>) => {
    if (cfg.focusTopic !== undefined) setFocusTopic(String(cfg.focusTopic));
    const nextApp = resolveInitApparatus(cfg);
    setApparatus(nextApp);
    setViewFocus(resolveInitView(cfg));
    const nextG = cfg.gravityG !== undefined ? Number(cfg.gravityG) : current.current.gravityG;
    const nextM = cfg.m !== undefined ? Number(cfg.m) : current.current.m;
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
  }, [resetHistory]);

  useEffect(() => {
    applyConfig(initialConfig);
  }, [initialConfig, applyConfig]);

  useEffect(() => {
    if (syncSeq > 0 && externalParams) {
      applyConfig(externalParams);
      setRunning(true);
    }
  }, [syncSeq, externalParams, applyConfig]);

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
    const canvas = canvasRef.current;


    let animId = 0;
    let lastTs = performance.now();

    const render = (now: number) => {
      const dt = Math.max(0, Math.min(0.05, (now - lastTs) / 1000)) * (running ? speed : 0);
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

      const history = historyRef.current;
      if (history.length && history[history.length - 1].t === kin.t) history.pop();
      history.push({
          t: kin.t,
          x: kin.x,
          v: kin.v,
          a: kin.aAcc,
          wKin: kin.wKin,
          wPot: kin.wPot,
          wTotal: kin.wTotal,
          curA: kin.curA,
        });
      if (history.length > 260) history.shift();

      const write = (el: HTMLSpanElement | null, n: number, digits: number) => {
        const value = (Number(n.toFixed(digits)) || 0).toFixed(digits).replace(".", ",").replace("-", "−");
        if (el && el.textContent !== value) el.textContent = value;
      };
      write(clock.current, kin.t, 2);
      write(readoutXRef.current, kin.x * 100, 1);
      write(readoutVRef.current, kin.v, 2);
      write(readoutARef.current, kin.aAcc, 2);
      write(kinetic.current, kin.wKin, 3);
      write(potential.current, kin.wPot, 3);
      write(total.current, kin.wTotal, 3);
      if (energy.current) energy.current.style.transform = "scaleX(" + (kin.wTotal ? kin.wKin / kin.wTotal : 0) + ")";

      const { width: w, height: h } = size;
      const ctx = canvas && syncCanvasSize(canvas, w, h);
      if (ctx) renderSpringFrame(ctx, {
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
    revision,
    size,
  ]);

  const simple = apparatus === "pendulum";
  const format = (n: number) => n.toFixed(2).replace(".", ",");
  return (
    <div className={"sp-lab" + (expanded ? " sp-full" : "")}>
      <div className="sp-layout">
        <section className="sp-stage" aria-label="Bàn thí nghiệm">
          <SpringToolbar viewFocus={viewFocus} onSelectViewFocus={setViewFocus}
            expanded={expanded} onExpand={() => setExpanded(v => !v)}
            focusTopic={focusTopic} onApplyConfig={applyConfig}/>
          <div className="sp-window">
            <div className="sp-readings">
              <div><i>{simple ? "s" : "x"}</i><span>Li độ</span><b ref={readoutXRef}/> cm</div>
              <div><i>v</i><span>Vận tốc</span><b ref={readoutVRef}/> m/s</div>
              <div><i>a</i><span>{simple ? "Gia tốc tiếp tuyến" : "Gia tốc"}</span><b ref={readoutARef}/> m/s²</div>
            </div>
            <div className="sp-scene" ref={wrapRef}>
              {viewFocus === "model3d" ?
                <Physics3DViewport
                  params={{
                    scene: "spring",
                    springClock: timeRef,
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
                />
                : <canvas ref={canvasRef} aria-label="Mô phỏng dao động và các vectơ"/>}
            </div>
            <div className="sp-play">
              <button className="sp-primary" type="button" aria-label={running ? "Tạm dừng" : "Chạy tiếp"}
                onClick={() => setRunning(v => !v)}>
                {running ? <Pause size={17} fill="currentColor"/> : <Play size={17} fill="currentColor"/>}
                <span>{running ? "Tạm dừng" : "Chạy tiếp"}</span>
              </button>
              <button type="button" aria-label="Về thời điểm ban đầu" title="Về thời điểm ban đầu" onClick={resetHistory}><RotateCcw size={17}/></button>
              {!running && <button type="button" aria-label="Tiến 0,01 giây" title="Tiến 0,01 giây"
                onClick={() => { timeRef.current += .01; refresh(n => n + 1); }}><StepForward size={17}/></button>}
              <div className="sp-time"><Timer size={16}/><span ref={clock}/> s</div>
              <div className="sp-segment" role="group" aria-label="Tốc độ phát">
                {[.25, .5, 1].map((v,i) => <button key={v} type="button" aria-pressed={speed === v} onClick={() => setSpeed(v)}>{["¼×","½×","1×"][i]}</button>)}
              </div>
              {["model2d","model3d","phase"].includes(viewFocus) &&
                <label className="sp-switch"><input type="checkbox" checked={showVectors} onChange={e => setShowVectors(e.target.checked)}/><span/>Vectơ</label>}
            </div>
          </div>
          <div className="sp-energy">
            <div><strong>Cơ năng</strong> <b ref={total}/> J</div>
            <div>Động năng <b ref={kinetic}/> J</div>
            <div>Thế năng <b ref={potential}/> J</div>
            <div className="sp-meter"><div ref={energy}/></div>
          </div>
        </section>
        <SpringControls
          apparatus={apparatus}
          isForcedResonance={isForcedResonance}
          isDampingActive={isDampingActive}
          dampingGamma={dampingGamma}
          activeOmega={activeOmega}
          f0={f0}
          k={k}
          m={m}
          amplitude={amplitude}
          phi0Deg={phi0Deg}
          driveFreq={driveFreq}
          pendulumLen={pendulumLen}
          pendulumAngleDeg={pendulumAngleDeg}
          gravityG={gravityG}
          onSetOmegaDirect={handleSetOmegaDirect}
          onPendulumLenChange={setPendulumLen}
          onPendulumAngleChange={setPendulumAngleDeg}
          onGravityChange={setGravityG}
          onPhi0Change={setPhi0Deg}
          onKChange={setK}
          onMChange={setM}
          onAmplitudeChange={setAmplitude}
          onDriveFreqChange={setDriveFreq}
          onApparatus={ap => { setApparatus(ap); resetHistory(); }}
          onMode={mode => { setResSubMode(mode); setDamping(mode === "damped"); resetHistory(); }}
          onToggleSpringDamping={checked => { setDamping(checked); resetHistory(); }}
          onDampingGammaChange={val => { setDampingGamma(val); resetHistory(); }}
        />
      </div>
      <details className="sp-notes">
        <summary><BookOpen size={17}/>Ghi chú thí nghiệm
          <span>T = {format(activePeriod)} s <em>·</em> f = {format(1 / activePeriod)} Hz</span><ChevronDown size={16}/></summary>
        <div className="sp-facts">
          <p><b>Chu kì T = {format(activePeriod)} s</b>Mỗi giây vật thực hiện khoảng {format(1 / activePeriod)} dao động.</p>
          <p><b>ω = {isForcedResonance ? "2πf" : simple ? "√(g/ℓ)" : "√(k/m)"} = {format(activeOmega)} rad/s</b>
            {isForcedResonance ? "So sánh biên độ khi thay đổi tần số cưỡng bức quanh tần số riêng." :
              simple ? "Công thức gần đúng khi góc lệch nhỏ." : "Giữ nguyên khối lượng và tăng độ cứng để quan sát chu kì giảm."}</p>
          <p><b>{simple ? "Chuyển động theo cung tròn" : apparatus === "vertical" ? "Lực đàn hồi" : "Lực kéo về F = −kx"}</b>
            {simple ? "T là lực căng dây, P là trọng lực." : apparatus === "vertical" ? "Mũi tên F biểu diễn lực đàn hồi. Tại vị trí cân bằng, lực này cân bằng trọng lực." : "Mũi tên F luôn hướng về O. Tại O, lực kéo về bằng 0."}
            {isDampingActive && " Lực cản ngược chiều vận tốc."}</p>
        </div>
      </details>
    </div>
  );
};
