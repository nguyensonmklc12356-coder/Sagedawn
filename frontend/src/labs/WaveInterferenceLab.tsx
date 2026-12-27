import React, { useEffect, useMemo, useRef, useState } from "react";
import { syncCanvasSize, useContainerSize } from "./canvasUtils";
import { MobileLabShell } from "./MobileLabShell";
import { Physics3DViewport } from "./Physics3DViewport";
import { SimulationLegend } from "./SimulationLegend";
import { YoungInterferenceLab } from "./YoungInterferenceLab";
import { renderWaveFrame } from "./waveInterference/canvasRenderer";
import {
  computeStandingWaveInfo,
  computeWaterProbeSnapXNorm,
  getWaveLegend,
  getWaterTankMetrics,
  resolveWaveMode,
} from "./waveInterference/constants";
import type {
  WaterOffscreenBuffer,
  WaveInterferenceLabProps,
  WaveMode,
} from "./waveInterference/constants";
import { WaveControls } from "./waveInterference/WaveControls";
import { WaveToolbar } from "./waveInterference/WaveToolbar";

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
  const waterOffscreenRef = useRef<WaterOffscreenBuffer | null>(null);
  const size = useContainerSize(wrapRef);
  const timeRef = useRef(0);

  useEffect(() => {
    return () => {
      waterOffscreenRef.current = null;
    };
  }, []);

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
  const fringeI = useMemo(
    () => ((lightNm * 1e-3) * screenDM) / Math.max(0.2, slitAMm),
    [lightNm, screenDM, slitAMm]
  ); // mm

  const standingInfo = useMemo(
    () => computeStandingWaveInfo(stringLenM, fixedEnds, standSpeed, standFreq),
    [stringLenM, fixedEnds, standSpeed, standFreq]
  );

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

      const w = size.width;
      const h = size.height;
      syncCanvasSize(canvas, w, h);

      renderWaveFrame(ctx, {
        w,
        h,
        t: timeRef.current,
        mode,
        waveForm,
        freq,
        lambdaProp,
        probeDist,
        srcSepCm,
        waterLambdaCm,
        oppositePhase,
        probeM,
        showHyperbolas,
        showWaveCrests,
        waterOffscreenRef,
        lightNm,
        slitAMm,
        screenDM,
        screenXMm,
        fringeI,
        stringLenM,
        fixedEnds,
        standingInfo,
      });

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
    const nextXNorm = computeWaterProbeSnapXNorm({
      target,
      d1Cm,
      d2Cm,
      probeMYCm,
      srcSepCm,
      waterLambdaCm,
      oppositePhase,
      spanXCm: waterMetrics.spanXCm,
    });
    setProbeM((prev) => ({ ...prev, xNorm: nextXNorm }));
  };

  const waveLegend = useMemo(() => getWaveLegend(mode), [mode]);

  return (
    <MobileLabShell
      desktopViewportHeightClass={viewDim === "2d" && mode === "young" ? "lg:h-auto" : "lg:h-[420px]"}
      toolbar={
        <WaveToolbar
          mode={mode}
          viewDim={viewDim}
          running={running}
          focusTopic={focusTopic}
          lambdaProp={lambdaProp}
          freq={freq}
          probeDist={probeDist}
          d1Cm={d1Cm}
          d2Cm={d2Cm}
          deltaRatio={deltaRatio}
          waterProbeState={waterProbeState}
          fringeI={fringeI}
          screenXMm={screenXMm}
          stringLenM={stringLenM}
          fixedEnds={fixedEnds}
          standSpeed={standSpeed}
          standingInfo={standingInfo}
          onSelectMode={setMode}
          onSelectViewDim={setViewDim}
          onToggleRunning={() => setRunning((r) => !r)}
          onReset={() => {
            timeRef.current = 0;
            setYoungResetSeq((s) => s + 1);
          }}
          onApplyConfig={applyConfig}
          onSnapStandingFreq={setStandFreq}
        />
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
        <WaveControls
          mode={mode}
          waveForm={waveForm}
          freq={freq}
          speed={speed}
          probeDist={probeDist}
          srcSepCm={srcSepCm}
          waterLambdaCm={waterLambdaCm}
          oppositePhase={oppositePhase}
          showHyperbolas={showHyperbolas}
          showWaveCrests={showWaveCrests}
          lightNm={lightNm}
          isWhiteLight={isWhiteLight}
          slitAMm={slitAMm}
          screenDM={screenDM}
          screenXMm={screenXMm}
          fixedEnds={fixedEnds}
          standFreq={standFreq}
          standSpeed={standSpeed}
          stringLenM={stringLenM}
          onWaveFormChange={setWaveForm}
          onFreqChange={setFreq}
          onSpeedChange={setSpeed}
          onProbeDistChange={setProbeDist}
          onSrcSepCmChange={setSrcSepCm}
          onWaterLambdaCmChange={setWaterLambdaCm}
          onOppositePhaseChange={setOppositePhase}
          onShowHyperbolasChange={setShowHyperbolas}
          onShowWaveCrestsChange={setShowWaveCrests}
          onSnapWaterProbe={snapWaterProbe}
          onLightNmChange={(val) => {
            setIsWhiteLight(false);
            setLightNm(val);
          }}
          onSlitAMmChange={setSlitAMm}
          onScreenDMChange={setScreenDM}
          onScreenXMmChange={setScreenXMm}
          onFixedEndsChange={setFixedEnds}
          onStandFreqChange={setStandFreq}
          onStandSpeedChange={setStandSpeed}
          onStringLenMChange={setStringLenM}
        />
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
