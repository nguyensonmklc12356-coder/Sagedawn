import React, { useEffect, useMemo, useRef, useState } from "react";
import { syncCanvasSize, useContainerSize } from "./canvasUtils";
import { MobileLabShell } from "./MobileLabShell";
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
      if (cfg.emf !== undefined) setOldEmf(Number(cfg.emf));
      if (cfg.rInt !== undefined) setOldRInt(Number(cfg.rInt));
      setCellKind("old");
    }
    setSwitchClosed(cfg.switchOpen !== undefined ? !Boolean(cfg.switchOpen) : true);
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
      emf,
      rInt,
      rExt,
    });
  }, [mode, microI, wireAreaMm2, loadType, probeU, baseR, emf, rInt, rExt, onParamsChange]);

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
      desktopViewportHeightClass="lg:h-[420px]"
      toolbar={
        <CircuitToolbar
          mode={mode}
          viewDim={viewDim}
          switchClosed={switchClosed}
          shortCircuit={shortCircuit}
          cellKind={cellKind}
          rheostatR={rheostatR}
          rProtect={rProtect}
          practiceI={practiceI}
          practiceU={practiceU}
          oldPtsCount={oldPts.length}
          newPtsCount={newPts.length}
          recordedPointsCount={recordedPoints.length}
          circuitI={circuitI}
          circuitUN={circuitUN}
          powerOut={powerOut}
          timeSec={timeSec}
          efficiency={efficiency}
          probeU={probeU}
          ivCurrent={ivCurrent}
          wireAreaMm2={wireAreaMm2}
          driftSpeedMmS={driftSpeedMmS}
          microI={microI}
          onSelectMode={setMode}
          onSelectViewDim={setViewDim}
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
      strip={
        <div className="px-3.5 py-2 bg-blue-50/80 border-b border-blue-200 text-xs text-blue-950 font-medium shrink-0">
          {mode === "practice26" &&
            (switchClosed
              ? `Đang đóng khoá K với ${cellKind === "old" ? "Pin cũ" : "Pin mới"}: Giảm biến trở R từ 100 Ω xuống nhỏ dần rồi bấm Ghi điểm để dựng đồ thị U(I). Ngắt khoá K sau mỗi lần đọc để tránh sai số do pin nóng!`
              : `Khoá K ĐANG MỞ (I = 0 A): Vôn kế V chỉ trực tiếp suất điện động hở mạch U ≈ ℰ = ${pEmf.toFixed(2)} V. Đóng khoá K để tiến hành đo các cặp (I, U).`)}
          {mode === "micro" &&
            `Bản chất dòng điện trong kim loại: Điện trường E⃗ tạo lực điện F⃗ = eE⃗ và gia tốc a⃗ đẩy electron tự do dịch chuyển có hướng (v_trôi = ${driftSpeedMmS.toFixed(
              3
            )} mm/s) ngược chiều dòng điện quy ước I.`}
          {mode === "iv_curve" &&
            (loadType === "resistor"
              ? "Điện trở thuần ở nhiệt độ không đổi: R không đổi nên I tỷ lệ thuận bậc nhất với U (đường thẳng qua gốc O)."
              : loadType === "bulb"
                ? "Đèn sợi đốt: Khi U tăng, dây tóc nóng lên mạnh làm điện trở R tăng → đường I(U) cong dần xuống (không tuân theo Ohm tuyến tính)."
                : "Nhiệt điện trở NTC: Khi nóng lên, mật độ hạt tải điện tăng làm R giảm mạnh → đường I(U) uốn vọt lên nhanh.")}
          {mode === "source" &&
            (!switchClosed
              ? `Khoá K ĐANG MỞ (I = 0 A): Mạch ngoài hở nên vôn kế V đo trực tiếp suất điện động nguồn U_N = ℰ = ${emf.toFixed(
                  2
                )} V.`
              : shortCircuit
                ? `⚠ ĐOẢN MẠCH (R_N ≈ 0): Dòng điện tăng vọt tới I_max = E/r = ${circuitI.toFixed(
                    1
                  )} A, toàn bộ năng lượng đốt nóng bên trong nguồn gây nguy hiểm cháy nổ!`
                : `Định luật Ôm toàn mạch: Dòng điện I = ${circuitI.toFixed(2)} A tạo độ sụt thế trong Ir = ${(
                    circuitI * rInt
                  ).toFixed(2)} V nên hiệu điện thế mạch ngoài U_N = E − Ir = ${circuitUN.toFixed(2)} V.${Math.abs(rExt - rInt) < 0.25 ? " Đạt CÔNG SUẤT MẠCH NGOÀI CỰC ĐẠI (R_N = r)!" : ""
                  }`)}
        </div>
      }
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
                  hudText={
                    mode === "micro"
                      ? `Mạng tinh thể đồng 3D (ion Cu⁺ màu cam) & Electron tự do trôi (xanh): v_trôi = ${driftSpeedMmS.toFixed(3)} mm/s`
                      : mode === "practice26"
                        ? `Đo Pin 3D (${cellKind === "old" ? "Pin cũ" : "Pin mới"}): ℰ=${pEmf.toFixed(2)}V, r=${pRInt.toFixed(2)}Ω, R_N=${pTotalExt.toFixed(1)}Ω | Khóa K: ${switchClosed ? "ĐÓNG" : "MỞ (I=0)"} | I=${practiceI.toFixed(2)}A, U_N=${practiceU.toFixed(2)}V`
                        : `Bàn mạch điện 3D: Nguồn ℰ=${emf}V, r=${rInt}Ω, Biến trở R_N=${rExt}Ω | I=${circuitI.toFixed(2)}A, U_N=${circuitUN.toFixed(2)}V`
                  }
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
