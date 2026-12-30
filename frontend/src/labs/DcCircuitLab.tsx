import React, { useEffect, useMemo, useRef, useState } from "react";
import { syncCanvasSize, useContainerSize } from "./canvasUtils";
import { MobileLabShell, LabViews, LabMode } from "./MobileLabShell";
import { Physics3DViewport } from "./Physics3DViewport";
import { SimulationLegend } from "./SimulationLegend";
import { renderDcCircuitFrame } from "./dcCircuit/canvasRenderer";
import { CircuitControls, Practice26Table } from "./dcCircuit/CircuitControls";
import { CircuitToolbar } from "./dcCircuit/CircuitToolbar";
import {
  evalIV,
  fitLinearUI,
  getCircuitLegend,
} from "./dcCircuit/constants";
import type {
  CircuitMode,
  DcCircuitLabProps,
  LoadType,
  PracticePoint,
  RecordedPoint,
} from "./dcCircuit/constants";

export const DcCircuitLab: React.FC<DcCircuitLabProps> = ({
  initialConfig,
  externalParams,
  syncSeq,
  onParamsChange,
}) => {
  const [focusTopic, setFocusTopic] = useState<string>(String(initialConfig.focusTopic ?? ""));
  const [timeSec, setTimeSec] = useState<number>(Number(initialConfig.timeSec ?? 60));
  const [mode, setMode] = useState<CircuitMode>((initialConfig.mode as CircuitMode) ?? "source");

  // Micro drift mode (Bài 22)
  const [microI, setMicroI] = useState(Number(initialConfig.microI ?? 2.0)); // Amperes
  const [wireAreaMm2, setWireAreaMm2] = useState(Number(initialConfig.wireAreaMm2 ?? 1.0)); // mm^2

  // V-A characteristic mode (Bài 23)
  const [loadType, setLoadType] = useState<LoadType>(
    (initialConfig.loadType as LoadType) ?? "resistor"
  );
  const [probeU, setProbeU] = useState(Number(initialConfig.probeU ?? 6.0));
  const [baseR, setBaseR] = useState(Number(initialConfig.baseR ?? 10));

  // Source + Ohm full circuit mode (Bài 24, 25)
  const [emf, setEmf] = useState(Number(initialConfig.emf ?? 12.0));
  const [rInt, setRInt] = useState(Number(initialConfig.rInt ?? 1.5));
  const [rExt, setRExt] = useState(Number(initialConfig.rExt ?? 4.5));
  const [shortCircuit, setShortCircuit] = useState(false);
  const [recordedPoints, setRecordedPoints] = useState<RecordedPoint[]>([]);
  const [viewDim, setViewDim] = useState<"2d" | "3d">("2d");

  // Bài 26 Practical mode (Pin cũ vs Pin mới, Khoá K, R0 bảo vệ, Biến trở 0..100 Ω)
  const [cellKind, setCellKind] = useState<"old" | "new">("old");
  const [switchClosed, setSwitchClosed] = useState<boolean>(true);
  const [rheostatR, setRheostatR] = useState<number>(Number(initialConfig.rExt ?? 10));
  const [rProtect] = useState<number>(2.0);
  const [oldEmf, setOldEmf] = useState<number>(1.4);
  const [oldRInt, setOldRInt] = useState<number>(2.2);
  const [newEmf, setNewEmf] = useState<number>(1.55);
  const [newRInt, setNewRInt] = useState<number>(0.5);
  const [oldPts, setOldPts] = useState<PracticePoint[]>([]);
  const [newPts, setNewPts] = useState<PracticePoint[]>([]);

  const wrapRef = useRef<HTMLDivElement | null>(null);
  const canvasRef = useRef<HTMLCanvasElement | null>(null);
  const size = useContainerSize(wrapRef);
  const driftOffsetRef = useRef(0);

  const applyConfig = (cfg: Record<string, unknown>) => {
    if (cfg.focusTopic !== undefined) setFocusTopic(String(cfg.focusTopic));
    if (cfg.timeSec !== undefined) setTimeSec(Number(cfg.timeSec));
    if (cfg.mode) setMode(cfg.mode as CircuitMode);
    if (cfg.microI !== undefined) setMicroI(Number(cfg.microI));
    if (cfg.wireAreaMm2 !== undefined) setWireAreaMm2(Number(cfg.wireAreaMm2));
    if (cfg.loadType) setLoadType(cfg.loadType as LoadType);
    if (cfg.probeU !== undefined) setProbeU(Number(cfg.probeU));
    if (cfg.baseR !== undefined) setBaseR(Number(cfg.baseR));
    if (cfg.emf !== undefined) setEmf(Number(cfg.emf));
    if (cfg.rInt !== undefined) setRInt(Number(cfg.rInt));
    if (cfg.rExt !== undefined) {
      setRExt(Number(cfg.rExt));
      setRheostatR(Math.min(100, Math.max(0, Number(cfg.rExt))));
    }
    if (cfg.mode === "practice26") {
      const isNew = cfg.cellKind === "new";
      if (cfg.emf !== undefined) (isNew ? setNewEmf : setOldEmf)(Number(cfg.emf));
      if (cfg.rInt !== undefined) (isNew ? setNewRInt : setOldRInt)(Number(cfg.rInt));
      setCellKind(isNew ? "new" : "old");
    }
    setSwitchClosed(cfg.switchOpen !== undefined ? !cfg.switchOpen : true);
    setShortCircuit(false);
  };

  useEffect(() => {
    applyConfig(initialConfig);
  }, [initialConfig]);

  useEffect(() => {
    if (syncSeq > 0 && externalParams) {
      applyConfig(externalParams);
    }
  }, [syncSeq, externalParams]);

  useEffect(() => {
    onParamsChange?.({
      mode,
      microI,
      wireAreaMm2,
      loadType,
      probeU,
      baseR,
      emf: mode === "practice26" ? (cellKind === "old" ? oldEmf : newEmf) : emf,
      rInt: mode === "practice26" ? (cellKind === "old" ? oldRInt : newRInt) : rInt,
      rExt: mode === "practice26" ? rheostatR : rExt,
      switchOpen: !switchClosed, cellKind, timeSec,
    });
  }, [mode, microI, wireAreaMm2, loadType, probeU, baseR, emf, rInt, rExt, oldEmf, newEmf, oldRInt, newRInt, switchClosed, cellKind, timeSec, rheostatR, onParamsChange]);

  // Derived Micro values (Copper n = 8.5e28 e/m^3)
  const driftSpeedMmS = useMemo(() => {
    const nCu = 8.5e28;
    const eCharge = 1.6e-19;
    const areaM2 = wireAreaMm2 * 1e-6;
    const vM = microI / (areaM2 * nCu * eCharge);
    return vM * 1000; // mm/s
  }, [microI, wireAreaMm2]);

  const ivCurrent = useMemo(() => evalIV(probeU, loadType, baseR), [probeU, loadType, baseR]);

  // Derived Source circuit
  const effectiveR = shortCircuit ? 0.01 : rExt;
  const circuitI = useMemo(
    () => (switchClosed ? emf / (effectiveR + Math.max(0.1, rInt)) : 0),
    [emf, effectiveR, rInt, switchClosed]
  );
  const circuitUN = useMemo(
    () => (switchClosed ? Math.max(0, emf - circuitI * rInt) : emf),
    [emf, circuitI, rInt, switchClosed]
  );
  const powerOut = useMemo(
    () => (switchClosed ? circuitUN * circuitI : 0),
    [circuitUN, circuitI, switchClosed]
  );
  const efficiency = useMemo(
    () => (switchClosed ? (effectiveR / (effectiveR + Math.max(0.1, rInt))) * 100 : 0),
    [effectiveR, rInt, switchClosed]
  );

  // Derived Practice Bài 26 circuit
  const pEmf = cellKind === "old" ? oldEmf : newEmf;
  const pRInt = cellKind === "old" ? oldRInt : newRInt;
  const pTotalExt = rheostatR + rProtect;
  const practiceI = switchClosed ? pEmf / (pTotalExt + pRInt) : 0;
  const practiceU = switchClosed ? Math.max(0, pEmf - practiceI * pRInt) : pEmf;
  const oldFit = useMemo(() => fitLinearUI(oldPts), [oldPts]);
  const newFit = useMemo(() => fitLinearUI(newPts), [newPts]);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = syncCanvasSize(canvas, size.width, size.height);
    if (!ctx) return;

    let animId = 0;
    let lastNow = performance.now();
    const render = (now: number) => {
      const dt = Math.min(0.05, Math.max(0.001, (now - lastNow) / 1000));
      lastNow = now;
      const w = size.width;
      const h = size.height;
      syncCanvasSize(canvas, w, h);

      renderDcCircuitFrame(ctx, {
        w,
        h,
        dt,
        now,
        driftOffsetRef,
        mode,
        wireAreaMm2,
        driftSpeedMmS,
        loadType,
        probeU,
        baseR,
        ivCurrent,
        emf,
        rInt,
        rExt,
        effectiveR,
        shortCircuit,
        circuitI,
        circuitUN,
        powerOut,
        efficiency,
        focusTopic,
        timeSec,
        recordedPoints,
        cellKind,
        switchClosed,
        rheostatR,
        oldEmf,
        oldRInt,
        newEmf,
        newRInt,
        practiceI,
        practiceU,
        oldPts,
        newPts,
        oldFit,
        newFit,
      });

      animId = requestAnimationFrame(render);
    };

    animId = requestAnimationFrame(render);
    return () => cancelAnimationFrame(animId);
  }, [
    mode,
    microI,
    wireAreaMm2,
    driftSpeedMmS,
    loadType,
    probeU,
    baseR,
    ivCurrent,
    emf,
    rInt,
    rExt,
    effectiveR,
    shortCircuit,
    circuitI,
    circuitUN,
    powerOut,
    efficiency,
    focusTopic,
    timeSec,
    recordedPoints,
    cellKind,
    switchClosed,
    rheostatR,
    oldEmf,
    oldRInt,
    newEmf,
    newRInt,
    practiceI,
    practiceU,
    oldPts,
    newPts,
    oldFit,
    newFit,
    viewDim,
    size.width,
    size.height,
  ]);

  const circuitLegend = useMemo(() => getCircuitLegend(mode), [mode]);

  return (
    <MobileLabShell
      className={viewDim === "2d" && mode !== "micro" ? "lab-stacked" : ""}
      toolbar={<>
        <LabViews view={viewDim} onChange={setViewDim}/>
        <LabMode value={mode} options={{ source:"Nguồn điện", practice26:"Đo suất điện động", iv_curve:"Đặc tuyến I–U", micro:"Dòng electron" }} onChange={setMode}/>
      </>}
      readings={<>
        {mode === "source" && <>
          <span>I = <b>{circuitI.toFixed(2)} A</b></span><span>U = <b>{circuitUN.toFixed(2)} V</b></span>
          <span>P = <b>{powerOut.toFixed(1)} W</b></span><span>H = <b>{efficiency.toFixed(0)}%</b></span>
          <span>A ({timeSec} s) = <b>{(powerOut * timeSec).toFixed(0)} J</b></span>
        </>}
        {mode === "practice26" && <>
          <span>{cellKind === "old" ? "Pin cũ" : "Pin mới"} · R₀ = {rProtect} Ω</span>
          <span>I = <b>{practiceI.toFixed(3)} A</b></span><span>U = <b>{practiceU.toFixed(3)} V</b></span>
        </>}
        {mode === "micro" && <><span>Tốc độ trôi <b>{driftSpeedMmS.toFixed(3)} mm/s</b></span><span>Điện lượng trong một phút <b>{(microI*60).toFixed(0)} C</b></span></>}
        {mode === "iv_curve" && <><span>U = <b>{probeU.toFixed(1)} V</b></span><span>I = <b>{ivCurrent.toFixed(2)} A</b></span>
          <span>R = <b>{ivCurrent ? (probeU / ivCurrent).toFixed(1) + " Ω" : "—"}</b></span></>}
      </>}
      actions={(mode === "practice26" || mode === "source") &&
        <CircuitToolbar
          mode={mode}
          switchClosed={switchClosed}
          shortCircuit={shortCircuit}
          cellKind={cellKind}
          oldPtsCount={oldPts.length}
          newPtsCount={newPts.length}
          recordedPointsCount={recordedPoints.length}
          onToggleSwitch={() => setSwitchClosed((s) => !s)}
          onRecordPracticePoint={() => {
            const pt = { rTotal: pTotalExt, i: practiceI, u: practiceU };
            if (cellKind === "old") setOldPts((prev) => [...prev.slice(-6), pt]);
            else setNewPts((prev) => [...prev.slice(-6), pt]);
          }}
          onFillPracticeSample={() => {
            const sampleRs = [100, 30, 15, 7, 3];
            setOldPts(
              sampleRs.map((rVal) => {
                const rt = rVal + rProtect;
                const ii = oldEmf / (rt + oldRInt);
                return { rTotal: rt, i: ii, u: oldEmf - ii * oldRInt };
              })
            );
            setNewPts(
              sampleRs.map((rVal) => {
                const rt = rVal + rProtect;
                const ii = newEmf / (rt + newRInt);
                return { rTotal: rt, i: ii, u: newEmf - ii * newRInt };
              })
            );
          }}
          onClearPracticePoints={() => {
            setOldPts([]);
            setNewPts([]);
          }}
          onRecordSourcePoint={() =>
            setRecordedPoints((prev) => [...prev.slice(-7), { r: rExt, i: circuitI, u: circuitUN }])
          }
          onToggleShortCircuit={() => setShortCircuit((s) => !s)}
          onClearSourcePoints={() => setRecordedPoints([])}
        />
      }
      strip={mode === "micro" ? "Electron trôi ngược chiều dòng điện quy ước." :
        mode === "iv_curve" ? "Đổi linh kiện và so sánh độ dốc của đồ thị I theo U." :
        !switchClosed ? "Mạch hở. Vôn kế chỉ suất điện động của nguồn." :
        mode === "practice26" ? "Thay đổi biến trở và ghi ít nhất hai điểm đo cho mỗi pin." :
        shortCircuit ? <strong role="alert" className="text-red-700">Đoản mạch · Dòng điện tăng mạnh khi điện trở ngoài gần bằng 0.</strong> :
        "Thay đổi điện trở ngoài để xem dòng điện và công suất thay đổi."}
      viewport={
        <div className="relative flex-1 min-h-0 flex flex-col p-1.5 bg-slate-100/50 overflow-hidden">
          <div ref={wrapRef} className="relative flex-1 rounded-xl overflow-hidden bg-white border border-slate-200">
            {viewDim === "2d" ? (
              <canvas ref={canvasRef} className="absolute inset-0 w-full h-full block touch-none" />
            ) : (
              <div className="absolute inset-0">
                <Physics3DViewport
                  params={{
                    scene: "circuit",
                    circuitMode: mode === "practice26" ? "source" : mode,
                    microI,
                    wireAreaMm2,
                    emf: mode === "practice26" ? pEmf : emf,
                    rInt: mode === "practice26" ? pRInt : rInt,
                    rExt: mode === "practice26" ? pTotalExt : rExt,
                    shortCircuit: mode === "practice26" ? false : shortCircuit,
                    switchOpen: (mode === "practice26" || mode === "source") ? !switchClosed : false,
                    loadPowerRatio:
                      mode === "practice26"
                        ? (practiceU * practiceI) / Math.max(0.05, (pEmf * pEmf) / (4 * Math.max(0.2, pRInt)))
                        : powerOut / Math.max(1, (emf * emf) / (4 * Math.max(0.2, rInt))),
                  }}
                />
              </div>
            )}
          </div>
        </div>
      }
      controls={
        <CircuitControls
          mode={mode}
          focusTopic={focusTopic}
          cellKind={cellKind}
          rheostatR={rheostatR}
          pEmf={pEmf}
          pRInt={pRInt}
          emf={emf}
          rInt={rInt}
          rExt={rExt}
          shortCircuit={shortCircuit}
          timeSec={timeSec}
          loadType={loadType}
          probeU={probeU}
          baseR={baseR}
          microI={microI}
          wireAreaMm2={wireAreaMm2}
          onCellKindChange={setCellKind}
          onRheostatRChange={setRheostatR}
          onPEmfChange={(val) => (cellKind === "old" ? setOldEmf(val) : setNewEmf(val))}
          onPRIntChange={(val) => (cellKind === "old" ? setOldRInt(val) : setNewRInt(val))}
          onEmfChange={setEmf}
          onRIntChange={setRInt}
          onRExtChange={setRExt}
          onTimeSecChange={setTimeSec}
          onLoadTypeChange={setLoadType}
          onProbeUChange={setProbeU}
          onBaseRChange={setBaseR}
          onMicroIChange={setMicroI}
          onWireAreaChange={setWireAreaMm2}
        />
      }
      extra={
        <>
          {mode === "practice26" && (
            <Practice26Table oldPts={oldPts} newPts={newPts} oldFit={oldFit} newFit={newFit} />
          )}

          <SimulationLegend
            title="Chú thích đại lượng, màu sắc & vai trò (Dòng điện & Mạch điện)"
            formula={circuitLegend.formula}
            items={circuitLegend.items}
          />
        </>
      }
    />
  );
};
