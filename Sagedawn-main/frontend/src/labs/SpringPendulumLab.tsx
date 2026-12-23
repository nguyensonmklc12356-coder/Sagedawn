import React, { useEffect, useMemo, useRef, useState } from "react";
import { Activity, Box, CircleDot, Flame, Layers, LineChart, Pause, Play, RotateCcw, Zap } from "lucide-react";
import { syncCanvasSize, useContainerSize } from "./canvasUtils";
import { MobileLabShell } from "./MobileLabShell";
import { Physics3DViewport } from "./Physics3DViewport";
import { LegendItem, SimulationLegend } from "./SimulationLegend";

type ApparatusType = "pendulum" | "horizontal" | "vertical" | "resonance";
type ViewFocus = "model2d" | "model3d" | "phase" | "graph" | "energy";

interface SpringPendulumLabProps {
  initialConfig: Record<string, unknown>;
  externalParams: Record<string, unknown> | null;
  syncSeq: number;
  onParamsChange?: (params: Record<string, unknown>) => void;
}

const G_DEFAULT = 9.81;

export const SpringPendulumLab: React.FC<SpringPendulumLabProps> = ({
  initialConfig,
  externalParams,
  syncSeq,
  onParamsChange,
}) => {
  const resolveInitApparatus = (cfg: Record<string, unknown>): ApparatusType => {
    if (cfg.apparatus === "pendulum" || cfg.mode === "pendulum") return "pendulum";
    if (cfg.apparatus === "vertical" || cfg.mode === "vertical") return "vertical";
    if (
      cfg.apparatus === "resonance" ||
      cfg.mode === "resonance" ||
      cfg.apparatus === "forced" ||
      cfg.mode === "forced"
    ) {
      return "resonance";
    }
    if (cfg.apparatus === "horizontal" || cfg.mode === "horizontal" || cfg.mode === "phase") return "horizontal";
    return "pendulum";
  };

  const resolveInitResSubMode = (cfg: Record<string, unknown>): "damped" | "forced" => {
    if (cfg.resSubMode === "forced" || cfg.apparatus === "forced" || cfg.mode === "forced") {
      return "forced";
    }
    return "damped";
  };

  const resolveInitView = (cfg: Record<string, unknown>): ViewFocus => {
    if (cfg.viewFocus) return cfg.viewFocus as ViewFocus;
    if (cfg.mode === "phase") return "phase";
    return "model2d";
  };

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
  const historyRef = useRef<{ t: number; x: number; v: number; a: number; wKin: number; wPot: number; wTotal: number; curA: number }[]>([]);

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
    timeRef.current = 0;
    historyRef.current = [];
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

  const omegaPaceMeta = useMemo(() => {
    if (activeOmega < 4.5) {
      return {
        label: "Dao động chậm",
        badgeClass: "bg-sky-50 text-sky-700 border-sky-200",
        barColor: "#0284C7",
        ratio: Math.min(1, activeOmega / 20),
      };
    }
    if (activeOmega < 10.5) {
      return {
        label: "Nhịp vừa",
        badgeClass: "bg-emerald-50 text-emerald-700 border-emerald-200",
        barColor: "#059669",
        ratio: Math.min(1, activeOmega / 20),
      };
    }
    return {
      label: "Dao động nhanh",
      badgeClass: "bg-rose-50 text-rose-700 border-rose-200",
      barColor: "#E11D48",
      ratio: Math.min(1, activeOmega / 20),
    };
  }, [activeOmega]);

  const handleSetOmegaDirect = (newOmega: number) => {
    const wClamped = apparatus === "pendulum" ? Math.max(1.8, Math.min(8.0, newOmega)) : Math.max(2.0, Math.min(20.0, newOmega));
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

    const drawArrow = (
      x1: number,
      y1: number,
      dx: number,
      dy: number,
      color: string,
      label: string,
      labelOffsetY = -8
    ) => {
      const len = Math.hypot(dx, dy);
      if (len < 6) return;
      const x2 = x1 + dx;
      const y2 = y1 + dy;
      const ang = Math.atan2(dy, dx);
      ctx.save();
      ctx.strokeStyle = color;
      ctx.fillStyle = color;
      ctx.lineWidth = 3;
      ctx.beginPath();
      ctx.moveTo(x1, y1);
      ctx.lineTo(x2, y2);
      ctx.stroke();

      ctx.beginPath();
      ctx.moveTo(x2, y2);
      ctx.lineTo(x2 - 10 * Math.cos(ang - 0.42), y2 - 10 * Math.sin(ang - 0.42));
      ctx.lineTo(x2 - 10 * Math.cos(ang + 0.42), y2 - 10 * Math.sin(ang + 0.42));
      ctx.closePath();
      ctx.fill();

      ctx.font = size.width < 480 ? "bold 11px 'JetBrains Mono', monospace" : "bold 12px 'JetBrains Mono', monospace";
      const labelW = ctx.measureText(label).width;
      const rawTx = dx >= 0 ? x2 + 6 : x2 - labelW - 6;
      const tx = Math.max(8, Math.min(Math.max(8, size.width - labelW - 8), rawTx));
      const rawTy = dy === 0 ? y2 + labelOffsetY : dy > 0 ? y2 + 14 : y2 - 6;
      const ty = Math.max(14, Math.min(Math.max(14, size.height - 8), rawTy));
      ctx.fillText(label, tx, ty);
      ctx.restore();
    };

    const render = (now: number) => {
      const dt = Math.min(0.05, (now - lastTs) / 1000) * (running ? speed : 0);
      lastTs = now;
      timeRef.current += dt;

      const t = timeRef.current;
      const phi0 = (phi0Deg * Math.PI) / 180;
      const gamma = isDampingActive ? dampingGamma : 0;

      let curA = maxLinearAmp;
      let omega = omega0;
      if (isForcedResonance) {
        curA = resonanceAmp;
        omega = 2 * Math.PI * driveFreq;
      } else if (isDampingActive) {
        curA = maxLinearAmp * Math.exp(-gamma * t);
      }

      const phase = omega * t + phi0;
      const x = curA * Math.cos(phase); // linear displacement (s or x)
      const v = -omega * curA * Math.sin(phase);
      const aAcc = -omega * omega * x;
      const effK = apparatus === "pendulum" ? m * omega * omega : k;
      const wKin = 0.5 * m * v * v;
      const wPot = 0.5 * effK * x * x;
      const wTotal = wKin + wPot;

      if (running && dt > 0) {
        historyRef.current.push({ t, x, v, a: aAcc, wKin, wPot, wTotal, curA });
        if (historyRef.current.length > 260) historyRef.current.shift();
      }

      // Update fixed-width numeric telemetry + calm static guidance while running
      if (readoutXRef.current) {
        readoutXRef.current.textContent = `${(x * 100).toFixed(1)} cm`;
      }
      if (readoutVRef.current) {
        readoutVRef.current.textContent = `${v >= 0 ? "+" : ""}${v.toFixed(2)} m/s`;
      }
      if (readoutARef.current) {
        readoutARef.current.textContent = `${aAcc >= 0 ? "+" : ""}${aAcc.toFixed(2)} m/s²`;
      }
      if (narrationRef.current) {
        if (running) {
          narrationRef.current.textContent = isDampingActive && !isForcedResonance
            ? `Đang tắt dần (γ = ${dampingGamma.toFixed(2)}/s): Ma sát / Lực cản F_ms (CAM) luôn ngược chiều v, tiêu hao cơ năng thành nhiệt làm biên độ A(t) = ${(curA * 100).toFixed(1)} cm giảm dần về 0.`
            : "Chế độ chạy liên tục: Vectơ Xanh lá là vận tốc v (đổi chiều ở ±A) · Vectơ Đỏ là gia tốc a (luôn hướng về O). Nhấn Dừng để phân tích chi tiết.";
        } else {
          const atExtreme = Math.abs(x) > curA * 0.92;
          const atEq = Math.abs(x) < curA * 0.1;
          const sameDir = v * aAcc > 0;
          let stateMsg = "";
          if (curA < 0.003) {
            stateMsg = "Dao động đã tắt dần và dừng lại tại vị trí cân bằng O (x = 0, v = 0, a = 0).";
          } else if (atExtreme) {
            stateMsg =
              x > 0
                ? `Đang dừng tại biên dương (+A): v ≈ 0, gia tốc a⃗ hướng về O đạt cực đại (${Math.abs(aAcc).toFixed(2)} m/s²).`
                : `Đang dừng tại biên âm (-A): v ≈ 0, gia tốc a⃗ hướng về O đạt cực đại (${Math.abs(aAcc).toFixed(2)} m/s²).`;
          } else if (atEq) {
            stateMsg = `Đang qua VTCB O: tốc độ |v| cực đại (${Math.abs(v).toFixed(2)} m/s), động năng cực đại, gia tốc kéo về bằng 0.`;
          } else if (sameDir) {
            stateMsg = `Đang đi về VTCB O (${v > 0 ? "chiều +" : "chiều −"}): v⃗ và a⃗ cùng chiều → chuyển động nhanh dần.`;
          } else {
            stateMsg = `Đang rời VTCB ra biên (${v > 0 ? "chiều +" : "chiều −"}): a⃗ hướng về O ngược chiều v⃗ → chuyển động chậm dần.`;
          }
          narrationRef.current.textContent = stateMsg;
        }
      }

      const w = size.width;
      const h = size.height;
      syncCanvasSize(canvas, w, h);
      ctx.clearRect(0, 0, w, h);
      ctx.fillStyle = "#FFFFFF";
      ctx.fillRect(0, 0, w, h);

      // Subtle engineering grid
      ctx.strokeStyle = "#F1F5F9";
      ctx.lineWidth = 1;
      for (let gx = 40; gx < w; gx += 40) {
        ctx.beginPath();
        ctx.moveTo(gx, 0);
        ctx.lineTo(gx, h);
        ctx.stroke();
      }
      for (let gy = 40; gy < h; gy += 40) {
        ctx.beginPath();
        ctx.moveTo(0, gy);
        ctx.lineTo(w, gy);
        ctx.stroke();
      }

      // ============================================================
      // SINGLE-FOCUS VIEW 1: MÔ HÌNH 2D & VECTƠ (100% CANVAS)
      // ============================================================
      if (viewFocus === "model2d") {
        const isNarrow2d = w < 480;
        if (apparatus === "pendulum") {
          const alpha0Rad = (pendulumAngleDeg * Math.PI) / 180;
          const dampAmpAngle = isDampingActive ? alpha0Rad * Math.exp(-gamma * t) : alpha0Rad;
          const alpha = dampAmpAngle * Math.cos(phase);
          const pivotX = isNarrow2d ? w * 0.64 : w / 2;
          const pivotY = 44;
          const cordPx = Math.min(h - 110, Math.max(isNarrow2d ? 105 : 130, pendulumLen * (isNarrow2d ? 95 : 125)));

          // Ceiling support
          const ceilW = isNarrow2d ? 110 : 180;
          ctx.fillStyle = "#475569";
          ctx.fillRect(pivotX - ceilW / 2, pivotY - 8, ceilW, 8);

          // Equilibrium vertical axis
          ctx.save();
          ctx.strokeStyle = "#10B981";
          ctx.setLineDash([6, 4]);
          ctx.lineWidth = 1.6;
          ctx.beginPath();
          ctx.moveTo(pivotX, pivotY);
          ctx.lineTo(pivotX, pivotY + cordPx + 50);
          ctx.stroke();
          ctx.restore();
          ctx.fillStyle = "#059669";
          ctx.font = "bold 12px 'JetBrains Mono', monospace";
          ctx.fillText("VTCB (α = 0°)", pivotX + 8, pivotY + cordPx + 42);

          // Arc track
          ctx.save();
          ctx.strokeStyle = "#CBD5E1";
          ctx.setLineDash([4, 4]);
          ctx.lineWidth = 1.5;
          ctx.beginPath();
          ctx.arc(pivotX, pivotY, cordPx, Math.PI / 2 - alpha0Rad - 0.08, Math.PI / 2 + alpha0Rad + 0.08);
          ctx.stroke();
          ctx.restore();

          // Bob position (positive angle to the right)
          const bobX = pivotX + cordPx * Math.sin(alpha);
          const bobY = pivotY + cordPx * Math.cos(alpha);

          // String
          ctx.strokeStyle = "#1E293B";
          ctx.lineWidth = 2.6;
          ctx.beginPath();
          ctx.moveTo(pivotX, pivotY);
          ctx.lineTo(bobX, bobY);
          ctx.stroke();

          // Pivot dot
          ctx.fillStyle = "#F97316";
          ctx.beginPath();
          ctx.arc(pivotX, pivotY, 6, 0, Math.PI * 2);
          ctx.fill();

          // Angle arc label
          if (Math.abs(alpha) > 0.02) {
            ctx.strokeStyle = "#F97316";
            ctx.lineWidth = 1.8;
            ctx.beginPath();
            if (alpha > 0) {
              ctx.arc(pivotX, pivotY, 44, Math.PI / 2 - alpha, Math.PI / 2);
            } else {
              ctx.arc(pivotX, pivotY, 44, Math.PI / 2, Math.PI / 2 - alpha);
            }
            ctx.stroke();
            ctx.fillStyle = "#EA580C";
            ctx.font = "bold 12px 'JetBrains Mono', monospace";
            ctx.fillText(`α = ${((alpha * 180) / Math.PI).toFixed(1)}°`, pivotX + (alpha > 0 ? 18 : -78), pivotY + 62);
          }

          // Bob
          const bobR = Math.min(24, Math.max(16, 14 + m * 5));
          ctx.fillStyle = "#2563EB";
          ctx.beginPath();
          ctx.arc(bobX, bobY, bobR, 0, Math.PI * 2);
          ctx.fill();
          ctx.strokeStyle = "#1E40AF";
          ctx.lineWidth = 2.5;
          ctx.stroke();
          ctx.fillStyle = "#FFFFFF";
          ctx.font = "bold 12px 'JetBrains Mono', monospace";
          ctx.fillText("m", bobX - 5, bobY + 4);

          if (showVectors) {
            const tx = Math.cos(alpha);
            const ty = -Math.sin(alpha);
            const nx = -Math.sin(alpha); // toward pivot
            const ny = -Math.cos(alpha);

            const vScale = 85 / Math.max(0.15, omega * maxLinearAmp);
            drawArrow(bobX, bobY, tx * v * vScale, ty * v * vScale, "#10B981", `v (${v.toFixed(2)} m/s)`, -10);

            // Total acceleration = tangential a_t + centripetal a_n
            const aTang = aAcc;
            const aNorm = (v * v) / Math.max(0.2, pendulumLen);
            const aScale = 75 / Math.max(0.3, gravityG * Math.sin(alpha0Rad));
            const axPx = (tx * aTang + nx * aNorm) * aScale;
            const ayPx = (ty * aTang + ny * aNorm) * aScale;
            drawArrow(bobX, bobY, axPx, ayPx, "#DC2626", `a (${Math.hypot(aTang, aNorm).toFixed(2)} m/s²)`, 14);

            // Gravity P & Tension T
            drawArrow(bobX, bobY, 0, 56, "#7C3AED", "P", 10);
            drawArrow(bobX, bobY, nx * 62, ny * 62, "#F97316", "T", -8);

            // Air drag F_can opposing tangential velocity v
            if (isDampingActive && Math.abs(v) > 0.02) {
              const fDragPx = Math.max(24, Math.min(68, (Math.abs(v) / Math.max(0.1, omega * maxLinearAmp)) * 55 + 16));
              const dirSign = v >= 0 ? -1 : 1;
              drawArrow(bobX, bobY, tx * dirSign * fDragPx, ty * dirSign * fDragPx, "#D97706", "F_cản", 16);
            }
          }
        } else if (apparatus === "vertical") {
          const cxV = isNarrow2d ? w * 0.64 : w * 0.44;
          const ceilY = 38;
          const naturalPx = Math.max(54, h * 0.2);
          const naturalEndY = ceilY + naturalPx;
          const maxSpanCm = Math.max(15, deltaL0 * 100 + amplitude * 100 + 4);
          const pxPerM = (h - 140) / (maxSpanCm / 100);
          const eqY = naturalEndY + Math.min(h * 0.34, deltaL0 * pxPerM * 0.65);
          const ampPx = Math.min(h * 0.28, amplitude * pxPerM * 0.75);
          const normX = x / Math.max(0.01, curA);
          const blockY = Math.max(ceilY + 42, Math.min(h - 46, eqY + normX * ampPx));

          // Ceiling
          const ceilVW = isNarrow2d ? 100 : 150;
          ctx.fillStyle = "#475569";
          ctx.fillRect(cxV - ceilVW / 2, ceilY - 8, ceilVW, 8);

          // Vertical ruler scale
          const rulerEndX = isNarrow2d ? w - 12 : w * 0.76;
          ctx.save();
          ctx.setLineDash([5, 4]);
          ctx.strokeStyle = "#94A3B8";
          ctx.beginPath();
          ctx.moveTo(cxV + 26, naturalEndY);
          ctx.lineTo(rulerEndX, naturalEndY);
          ctx.stroke();

          ctx.strokeStyle = "#10B981";
          ctx.lineWidth = 1.6;
          ctx.beginPath();
          ctx.moveTo(cxV + 26, eqY);
          ctx.lineTo(rulerEndX, eqY);
          ctx.stroke();
          ctx.restore();

          ctx.font = isNarrow2d ? "bold 10.5px 'JetBrains Mono', monospace" : "bold 12px 'JetBrains Mono', monospace";
          ctx.fillStyle = "#64748B";
          ctx.fillText(isNarrow2d ? "l₀" : "Chiều dài tự nhiên l₀", cxV + (isNarrow2d ? 30 : 38), naturalEndY - 6);
          ctx.fillStyle = "#059669";
          ctx.fillText(
            isNarrow2d ? `O (Δl₀=${(deltaL0 * 100).toFixed(1)})` : `VTCB O (Δl₀ = ${(deltaL0 * 100).toFixed(1)} cm)`,
            cxV + (isNarrow2d ? 30 : 38),
            eqY - 6
          );

          // Spring coils
          ctx.strokeStyle = "#334155";
          ctx.lineWidth = 2.6;
          ctx.beginPath();
          ctx.moveTo(cxV, ceilY);
          const springEnd = blockY - 22;
          for (let i = 1; i < 14; i++) {
            const sy = ceilY + ((springEnd - ceilY) * i) / 14;
            const sx = cxV + (i % 2 === 0 ? -13 : 13);
            ctx.lineTo(sx, sy);
          }
          ctx.lineTo(cxV, springEnd);
          ctx.stroke();

          // Mass block
          ctx.fillStyle = "#F97316";
          ctx.fillRect(cxV - 24, blockY - 22, 48, 44);
          ctx.strokeStyle = "#C2410C";
          ctx.lineWidth = 2.5;
          ctx.strokeRect(cxV - 24, blockY - 22, 48, 44);
          ctx.fillStyle = "#FFFFFF";
          ctx.font = "bold 13px 'JetBrains Mono', monospace";
          ctx.fillText("m", cxV - 5, blockY + 5);

          if (showVectors) {
            const vScale = 65 / Math.max(0.1, omega * Math.max(0.02, curA));
            const aScale = 65 / Math.max(0.2, omega * omega * Math.max(0.02, curA));
            const fDh = k * (deltaL0 + x);
            const fScale = 65 / Math.max(1, k * (deltaL0 + amplitude));
            // v (green right side), a (red left side), F_đh (blue far right), F_cản (amber opposite v)
            drawArrow(cxV + 34, blockY, 0, v * vScale, "#10B981", `v (${v.toFixed(2)} m/s)`);
            drawArrow(cxV - 34, blockY, 0, aAcc * aScale, "#DC2626", `a (${aAcc.toFixed(2)} m/s²)`);
            drawArrow(cxV + 92, blockY, 0, -fDh * fScale, "#2563EB", `Fđh (${Math.abs(fDh).toFixed(1)}N)`);
            if (isDampingActive && Math.abs(v) > 0.02) {
              const dragDir = v >= 0 ? -1 : 1;
              const dragLen = Math.max(22, Math.min(62, (Math.abs(v) / Math.max(0.1, omega * maxLinearAmp)) * 52 + 16));
              drawArrow(cxV - 34, blockY, 0, dragDir * dragLen, "#D97706", "F_cản");
            }
          }

          const isCompressed = deltaL0 + x < 0;
          ctx.font = isNarrow2d ? "bold 11.5px 'Be Vietnam Pro', sans-serif" : "bold 13px 'Be Vietnam Pro', sans-serif";
          ctx.fillStyle = isCompressed ? "#DC2626" : "#059669";
          ctx.fillText(
            isCompressed ? "⚠ Lò xo đang bị NÉN (vượt lên trên l₀)" : "Trạng thái: Lò xo đang DÃN",
            isNarrow2d ? 12 : w * 0.56,
            h - 18
          );
        } else {
          // Horizontal spring or resonance (SINGLE BIG APPARATUS)
          const eqX = isNarrow2d ? w * 0.58 : w * 0.54;
          const trackY = isNarrow2d ? h * 0.62 : h * 0.52;
          const scalePx = Math.min(w * (isNarrow2d ? 0.24 : 0.3), 180) / Math.max(0.05, amplitude * (apparatus === "resonance" ? 1.8 : 1));
          const wallX = isNarrow2d ? 18 : 36;
          const springStart = wallX + 12;
          const blockX = Math.max(springStart + 38, Math.min(w - (isNarrow2d ? 34 : 50), eqX + x * scalePx));

          // Floor & Wall (rough textured amber track when friction/damping is active)
          ctx.fillStyle = "#475569";
          ctx.fillRect(wallX, trackY - 58, 12, 116);
          const trackSpan = Math.max(80, w - springStart - (isNarrow2d ? 16 : 30));
          if (isDampingActive) {
            ctx.fillStyle = "#B45309";
            ctx.fillRect(springStart, trackY + 27, trackSpan, 6);
            ctx.strokeStyle = "#F59E0B";
            ctx.lineWidth = 1.6;
            ctx.beginPath();
            for (let tx = springStart + 6; tx < springStart + trackSpan - 4; tx += 10) {
              ctx.moveTo(tx, trackY + 27);
              ctx.lineTo(tx - 5, trackY + 34);
            }
            ctx.stroke();
          } else {
            ctx.fillStyle = "#CBD5E1";
            ctx.fillRect(springStart, trackY + 28, trackSpan, 4);
          }

          // Ruler, initial ±A0 reference & live decaying ±A(t) markers (non-overlapping)
          const a0Px = maxLinearAmp * scalePx;
          const aPx = curA * scalePx;
          ctx.save();
          ctx.setLineDash([5, 4]);
          ctx.strokeStyle = "#10B981";
          ctx.lineWidth = 1.6;
          ctx.beginPath();
          ctx.moveTo(eqX, isNarrow2d ? trackY - 54 : 46);
          ctx.lineTo(eqX, trackY + 78);
          ctx.stroke();

          if (isDampingActive && !isForcedResonance) {
            ctx.strokeStyle = "rgba(148, 163, 184, 0.55)";
            ctx.beginPath();
            ctx.moveTo(eqX - a0Px, trackY - 46);
            ctx.lineTo(eqX - a0Px, trackY + 54);
            ctx.moveTo(eqX + a0Px, trackY - 46);
            ctx.lineTo(eqX + a0Px, trackY + 54);
            ctx.stroke();
          }

          ctx.strokeStyle = isDampingActive ? "#D97706" : "#94A3B8";
          ctx.beginPath();
          ctx.moveTo(eqX - aPx, trackY - 48);
          ctx.lineTo(eqX - aPx, trackY + 58);
          ctx.moveTo(eqX + aPx, trackY - 48);
          ctx.lineTo(eqX + aPx, trackY + 58);
          ctx.stroke();
          ctx.restore();

          ctx.font = "bold 11.5px 'JetBrains Mono', monospace";
          ctx.fillStyle = "#059669";
          ctx.fillText("O (x=0)", eqX - 24, trackY + 95);
          if (aPx > 52) {
            ctx.fillStyle = isDampingActive ? "#B45309" : "#64748B";
            ctx.fillText(`-${(curA * 100).toFixed(1)}cm`, eqX - aPx - 30, trackY + 75);
            ctx.fillText(`+${(curA * 100).toFixed(1)}cm`, eqX + aPx - 24, trackY + 75);
          } else {
            ctx.fillStyle = isDampingActive ? "#B45309" : "#64748B";
            ctx.fillText(`A(t)=±${(curA * 100).toFixed(1)}cm`, eqX - 46, trackY + 75);
          }

          // Smooth metallic shaded coil spring
          const springEnd = blockX - 28;
          const coils = 14;
          const span = Math.max(24, springEnd - springStart);
          ctx.save();
          ctx.lineCap = "round";
          ctx.lineJoin = "round";
          ctx.strokeStyle = "#475569";
          ctx.lineWidth = 3.2;
          ctx.beginPath();
          ctx.moveTo(springStart, trackY);
          ctx.lineTo(springStart + 10, trackY);
          for (let i = 0; i < coils; i++) {
            const xA = springStart + 10 + ((span - 20) * (i + 0.25)) / coils;
            const xB = springStart + 10 + ((span - 20) * (i + 0.75)) / coils;
            ctx.lineTo(xA, trackY - 14);
            ctx.lineTo(xB, trackY + 14);
          }
          ctx.lineTo(springEnd - 10, trackY);
          ctx.lineTo(springEnd, trackY);
          ctx.stroke();

          // Glossy mass block with rounded corners & shadow
          ctx.shadowColor = "rgba(15, 23, 42, 0.16)";
          ctx.shadowBlur = 10;
          ctx.shadowOffsetY = 4;
          const massGrad = ctx.createLinearGradient(blockX - 28, trackY - 26, blockX + 28, trackY + 26);
          massGrad.addColorStop(0, "#FB923C");
          massGrad.addColorStop(1, "#EA580C");
          ctx.fillStyle = massGrad;
          ctx.beginPath();
          ctx.roundRect(blockX - 28, trackY - 26, 56, 52, 10);
          ctx.fill();
          ctx.shadowBlur = 0;
          ctx.shadowOffsetY = 0;
          ctx.strokeStyle = "#C2410C";
          ctx.lineWidth = 2;
          ctx.stroke();
          ctx.restore();

          ctx.fillStyle = "#FFFFFF";
          ctx.font = "bold 14px 'JetBrains Mono', monospace";
          ctx.fillText("m", blockX - 6, trackY + 5);

          if (showVectors) {
            const vScale = 85 / Math.max(0.1, omega * Math.max(0.02, curA));
            const aScale = 85 / Math.max(0.2, omega * omega * Math.max(0.02, curA));
            drawArrow(blockX, trackY - 40, v * vScale, 0, "#10B981", `v = ${v.toFixed(2)} m/s`, -10);
            drawArrow(blockX, trackY + 42, aAcc * aScale, 0, "#DC2626", `a = ${aAcc.toFixed(2)} m/s²`, 14);
            if (!isDampingActive) {
              drawArrow(blockX, trackY + 64, (-k * x / Math.max(0.5, k * curA)) * 70, 0, "#2563EB", "F_kv", 13);
            } else if (Math.abs(v) > 0.015) {
              const fSign = v >= 0 ? -1 : 1;
              const fLen = Math.max(26, Math.min(72, (dampingGamma / 0.8) * 58 + 22));
              drawArrow(blockX, trackY + 26, fSign * fLen, 0, "#D97706", "F_ms (ngược v)", 16);
            }
            if (isForcedResonance) {
              const fExtVal = Math.cos(omega * t + phi0);
              drawArrow(blockX + 28 * Math.sign(fExtVal || 1), trackY - 12, fExtVal * 55, 0, "#7C3AED", "F_ngoại", -8);
            }
          }

          if (apparatus === "resonance") {
            ctx.fillStyle = "#0F172A";
            ctx.font = isNarrow2d ? "bold 11px 'Be Vietnam Pro', sans-serif" : "bold 12.5px 'Be Vietnam Pro', sans-serif";
            const resText = isNarrow2d
              ? isForcedResonance
                ? `Cưỡng bức f=${driveFreq.toFixed(2)}Hz · f₀=${f0.toFixed(2)}Hz → A=${(curA * 100).toFixed(1)}cm`
                : `Tắt dần γ=${dampingGamma.toFixed(2)}/s: A₀=${(maxLinearAmp * 100).toFixed(1)}→${(curA * 100).toFixed(1)}cm`
              : isForcedResonance
                ? `Cưỡng bức f = ${driveFreq.toFixed(2)} Hz · f₀ = ${f0.toFixed(2)} Hz → Biên độ ổn định A = ${(curA * 100).toFixed(1)} cm`
                : `Dao động tắt dần (γ = ${dampingGamma.toFixed(2)}/s): A₀ = ${(maxLinearAmp * 100).toFixed(1)} cm → A(t) = ${(curA * 100).toFixed(1)} cm`;
            ctx.fillText(resText, isNarrow2d ? 10 : 20, isNarrow2d ? 22 : 28);
          }
        }

        // Mini Live Energy HUD Card inside 2D model (shows real-time Wđ <-> Wt + heat loss!)
        const wMaxHud = Math.max(0.0005, 0.5 * effK * Math.max(maxLinearAmp, curA) ** 2);
        const heatLoss = Math.max(0, wMaxHud - wTotal);
        const showLossBar = isDampingActive && !isForcedResonance;
        const hudW = isNarrow2d ? Math.min(182, w - 32) : 218;
        const cardH = showLossBar ? (isNarrow2d ? 78 : 94) : (isNarrow2d ? 62 : 74);
        const cardX = isNarrow2d ? 10 : 16;
        const cardY = apparatus === "resonance" ? (isNarrow2d ? 32 : 42) : (isNarrow2d ? 10 : 16);
        ctx.save();
        ctx.fillStyle = "rgba(255, 255, 255, 0.94)";
        ctx.strokeStyle = showLossBar ? "#F59E0B" : "#CBD5E1";
        ctx.lineWidth = 1.2;
        ctx.beginPath();
        ctx.roundRect(cardX, cardY, hudW, cardH, 12);
        ctx.fill();
        ctx.stroke();

        ctx.fillStyle = "#0F172A";
        ctx.font = isNarrow2d ? "bold 10px 'Be Vietnam Pro', sans-serif" : "bold 11px 'Be Vietnam Pro', sans-serif";
        ctx.fillText(
          isNarrow2d ? `Cơ năng (W=${wTotal.toFixed(2)}J)` : `Chuyển hóa Cơ năng (W = ${wTotal.toFixed(3)} J)`,
          cardX + 9,
          cardY + (isNarrow2d ? 15 : 17)
        );

        const barX = cardX + (isNarrow2d ? 33 : 38);
        const barW = isNarrow2d ? Math.max(48, hudW - 86) : 114;
        const valX = barX + barW + (isNarrow2d ? 5 : 6);
        const drawMiniBar = (label: string, val: number, color: string, by: number) => {
          ctx.fillStyle = "#475569";
          ctx.font = isNarrow2d ? "bold 9.5px 'JetBrains Mono', monospace" : "bold 10px 'JetBrains Mono', monospace";
          ctx.fillText(label, cardX + 9, by + 9);
          ctx.fillStyle = "#E2E8F0";
          ctx.beginPath();
          ctx.roundRect(barX, by + 1, barW, isNarrow2d ? 8 : 9, 4);
          ctx.fill();
          ctx.fillStyle = color;
          const bw = Math.max(2, Math.min(barW, (val / wMaxHud) * barW));
          ctx.beginPath();
          ctx.roundRect(barX, by + 1, bw, isNarrow2d ? 8 : 9, 4);
          ctx.fill();
          ctx.fillStyle = "#0F172A";
          ctx.fillText(`${val.toFixed(2)}J`, valX, by + 9);
        };
        const rowStep = isNarrow2d ? 17 : 20;
        const firstBarY = cardY + (isNarrow2d ? 22 : 26);
        drawMiniBar("Wđ", wKin, "#10B981", firstBarY);
        drawMiniBar("Wt", wPot, "#2563EB", firstBarY + rowStep);
        if (showLossBar) {
          drawMiniBar("Qms", heatLoss, "#D97706", firstBarY + rowStep * 2);
        }

        // Angular frequency speed badge card right below Energy HUD
        const wCardY = cardY + cardH + (isNarrow2d ? 7 : 10);
        const wCardW = isNarrow2d ? hudW : 212;
        const wCardH = isNarrow2d ? 52 : 64;
        const vMaxCur = omega * curA;
        const paceLabel = omega < 4.5 ? "Chậm" : omega < 10.5 ? "Vừa" : "Nhanh";
        const paceClr = omega < 4.5 ? "#0284C7" : omega < 10.5 ? "#059669" : "#E11D48";
        ctx.fillStyle = "rgba(255, 255, 255, 0.94)";
        ctx.strokeStyle = "#C7D2FE";
        ctx.lineWidth = 1.2;
        ctx.beginPath();
        ctx.roundRect(cardX, wCardY, wCardW, wCardH, 12);
        ctx.fill();
        ctx.stroke();

        ctx.fillStyle = "#312E81";
        ctx.font = isNarrow2d ? "bold 10px 'Be Vietnam Pro', sans-serif" : "bold 11px 'Be Vietnam Pro', sans-serif";
        ctx.fillText(
          isNarrow2d ? `ω = ${omega.toFixed(2)} rad/s` : `Tần số góc ω = ${omega.toFixed(2)} rad/s`,
          cardX + 9,
          wCardY + (isNarrow2d ? 15 : 17)
        );
        ctx.fillStyle = paceClr;
        ctx.font = isNarrow2d ? "bold 9.5px 'Be Vietnam Pro', sans-serif" : "bold 10px 'Be Vietnam Pro', sans-serif";
        ctx.fillText(paceLabel, cardX + wCardW - (isNarrow2d ? 40 : 46), wCardY + (isNarrow2d ? 15 : 17));

        const wBarW = wCardW - 18;
        ctx.fillStyle = "#E2E8F0";
        ctx.beginPath();
        ctx.roundRect(cardX + 9, wCardY + (isNarrow2d ? 21 : 25), wBarW, isNarrow2d ? 6 : 7, 3.5);
        ctx.fill();
        ctx.fillStyle = paceClr;
        ctx.beginPath();
        ctx.roundRect(cardX + 9, wCardY + (isNarrow2d ? 21 : 25), Math.max(10, Math.min(wBarW, (omega / 20) * wBarW)), isNarrow2d ? 6 : 7, 3.5);
        ctx.fill();

        ctx.fillStyle = "#475569";
        ctx.font = isNarrow2d ? "600 9px 'JetBrains Mono', monospace" : "600 10px 'JetBrains Mono', monospace";
        ctx.fillText(
          `T=${(2 * Math.PI / Math.max(0.1, omega)).toFixed(2)}s · vmax=${vMaxCur.toFixed(2)}m/s`,
          cardX + 9,
          wCardY + (isNarrow2d ? 42 : 50)
        );
        ctx.restore();
      }

      // ============================================================
      // SINGLE-FOCUS VIEW 2: ĐƯỜNG TRÒN PHA (100% CANVAS)
      // ============================================================
      if (viewFocus === "phase") {
        const isNarrowPhase = w < 480;
        const cx = w / 2;
        const cy = isNarrowPhase ? h * 0.54 : h * 0.48;
        const R = Math.max(52, Math.min(w, h) * (isNarrowPhase ? 0.27 : 0.31));

        ctx.strokeStyle = "#CBD5E1";
        ctx.lineWidth = 2;
        ctx.beginPath();
        ctx.arc(cx, cy, R, 0, Math.PI * 2);
        ctx.moveTo(cx - R - 35, cy);
        ctx.lineTo(cx + R + 35, cy);
        ctx.moveTo(cx, cy - R - 28);
        ctx.lineTo(cx, cy + R + 28);
        ctx.stroke();

        const rRatio = Math.min(1, curA / Math.max(0.005, maxLinearAmp));
        const px = cx + R * rRatio * Math.cos(phase);
        const py = cy - R * rRatio * Math.sin(phase);

        // Inward spiral trail when damping is active
        if (isDampingActive && !isForcedResonance && historyRef.current.length > 2) {
          ctx.save();
          ctx.strokeStyle = "rgba(217, 119, 6, 0.72)";
          ctx.lineWidth = 2;
          ctx.beginPath();
          const pts = historyRef.current;
          pts.forEach((pt, idx) => {
            const xNorm = pt.x / Math.max(0.005, maxLinearAmp);
            const yNorm = -pt.v / Math.max(0.05, omega * maxLinearAmp);
            const sx = cx + R * xNorm;
            const sy = cy - R * yNorm;
            if (idx === 0) ctx.moveTo(sx, sy);
            else ctx.lineTo(sx, sy);
          });
          ctx.stroke();
          ctx.restore();
        }

        // Radius vector
        ctx.strokeStyle = "#F97316";
        ctx.lineWidth = 3;
        ctx.beginPath();
        ctx.moveTo(cx, cy);
        ctx.lineTo(px, py);
        ctx.stroke();

        // Projection line to Ox
        ctx.save();
        ctx.strokeStyle = "#2563EB";
        ctx.setLineDash([5, 4]);
        ctx.lineWidth = 2;
        ctx.beginPath();
        ctx.moveTo(px, py);
        ctx.lineTo(px, cy);
        ctx.stroke();
        ctx.restore();

        // Moving circle point & projected x dot
        ctx.fillStyle = "#F97316";
        ctx.beginPath();
        ctx.arc(px, py, 8, 0, Math.PI * 2);
        ctx.fill();

        ctx.fillStyle = "#2563EB";
        ctx.beginPath();
        ctx.arc(px, cy, 7, 0, Math.PI * 2);
        ctx.fill();

        // Tangential v & radial a on circle
        if (showVectors) {
          drawArrow(px, py, -Math.sin(phase) * 48, -Math.cos(phase) * 48, "#10B981", "v_tròn");
          drawArrow(px, cy, (aAcc >= 0 ? 1 : -1) * Math.min(60, Math.abs(x / Math.max(0.005, curA)) * 55), 0, "#DC2626", "a_x", 18);
        }

        // Curved CCW angular velocity arrow ω inside phase circle
        const arcR = R * 0.44;
        const arcStart = -phase - 0.55;
        const arcEnd = -phase - 1.55;
        ctx.save();
        ctx.strokeStyle = "#6366F1";
        ctx.lineWidth = 2.6;
        ctx.beginPath();
        ctx.arc(cx, cy, arcR, arcStart, arcEnd, true);
        ctx.stroke();
        const tipX = cx + arcR * Math.cos(arcEnd);
        const tipY = cy + arcR * Math.sin(arcEnd);
        const tanAng = arcEnd - Math.PI / 2;
        ctx.fillStyle = "#6366F1";
        ctx.beginPath();
        ctx.moveTo(tipX, tipY);
        ctx.lineTo(tipX - 9 * Math.cos(tanAng - 0.45), tipY - 9 * Math.sin(tanAng - 0.45));
        ctx.lineTo(tipX - 9 * Math.cos(tanAng + 0.45), tipY - 9 * Math.sin(tanAng + 0.45));
        ctx.closePath();
        ctx.fill();
        ctx.font = "bold 12px 'JetBrains Mono', monospace";
        ctx.fillText(`ω = ${omega.toFixed(2)} rad/s`, cx - 44, cy - arcR - 10);
        ctx.restore();

        ctx.fillStyle = "#0F172A";
        ctx.font = isNarrowPhase ? "bold 11.5px 'JetBrains Mono', monospace" : "bold 13px 'JetBrains Mono', monospace";
        ctx.fillText(`+A`, cx + R + 8, cy + 5);
        ctx.fillText(`-A`, cx - R - 24, cy + 5);
        if (isNarrowPhase) {
          ctx.font = "bold 11px 'JetBrains Mono', monospace";
          ctx.fillText(
            `x = ${(x * 100).toFixed(1)} cm · Φ = ${(((phase * 180) / Math.PI) % 360).toFixed(0)}°`,
            12,
            20
          );
          ctx.fillText(
            `ω = ${omega.toFixed(2)} rad/s · v_max = ${(omega * curA).toFixed(2)} m/s`,
            12,
            36
          );
        } else {
          ctx.fillText(
            `x = ${(x * 100).toFixed(1)} cm · Pha Φ = ${(((phase * 180) / Math.PI) % 360).toFixed(0)}° · ω = ${omega.toFixed(2)} rad/s (v_max = ${(omega * curA).toFixed(2)} m/s)`,
            20,
            28
          );
        }
      }

      // ============================================================
      // SINGLE-FOCUS VIEW 3: ĐỒ THỊ x - v - a KẾT HỢP CƠ NĂNG Wđ - Wt (SYNCHRONIZED)
      // ============================================================
      if (viewFocus === "graph") {
        const isNarrowGraph = w < 460;
        const padL = isNarrowGraph ? 38 : 56;
        const padR = isNarrowGraph ? 12 : 24;
        const plotW = Math.max(120, w - padL - padR);

        // Top Panel (54%): x(t), v(t), a(t)
        const topZeroY = h * 0.28;
        const topAmpPx = h * 0.19;

        // Bottom Panel (42%): Wđ(t), Wt(t), W(t) on the EXACT SAME time axis!
        const eTopY = isNarrowGraph ? h * 0.60 : h * 0.58;
        const eBotY = h - 22;
        const eHeight = Math.max(56, eBotY - eTopY);

        // Subtle Panel Dividers & Axes
        ctx.fillStyle = "#F8FAFC";
        ctx.fillRect(padL, eTopY - 8, plotW, eHeight + 16);

        ctx.strokeStyle = "#94A3B8";
        ctx.lineWidth = 1.4;
        ctx.beginPath();
        // Top axis
        ctx.moveTo(padL, 34);
        ctx.lineTo(padL, h * 0.51);
        ctx.moveTo(padL, topZeroY);
        ctx.lineTo(w - padR, topZeroY);
        // Bottom Energy axis
        ctx.moveTo(padL, eTopY - 6);
        ctx.lineTo(padL, eBotY);
        ctx.lineTo(w - padR, eBotY);
        ctx.stroke();

        const pts = historyRef.current;
        const denomX = Math.max(0.01, maxLinearAmp * (apparatus === "resonance" ? 1.8 : 1));
        const denomV = Math.max(0.05, omega * denomX);
        const denomA = Math.max(0.1, omega * omega * denomX);
        const wMaxGraph = Math.max(0.0005, 0.5 * effK * Math.max(maxLinearAmp, curA) ** 2 * 1.05);

        if (pts.length > 1) {
          const drawWave = (
            getter: (pt: { x: number; v: number; a: number }) => number,
            denom: number,
            color: string,
            widthPx: number
          ) => {
            ctx.strokeStyle = color;
            ctx.lineWidth = widthPx;
            ctx.beginPath();
            pts.forEach((pt, idx) => {
              const gx = padL + (idx / 260) * plotW;
              const gy = topZeroY - Math.max(-1, Math.min(1, getter(pt) / denom)) * topAmpPx;
              if (idx === 0) ctx.moveTo(gx, gy);
              else ctx.lineTo(gx, gy);
            });
            ctx.stroke();
          };
          drawWave((pt) => pt.x, denomX, "#F97316", 2.8);
          drawWave((pt) => pt.v, denomV, "#10B981", 2.1);
          drawWave((pt) => pt.a, denomA, "#DC2626", 1.9);

          // Exponential damping envelope ±A(t) when friction/damping is active
          if (isDampingActive && !isForcedResonance) {
            ctx.save();
            ctx.setLineDash([5, 4]);
            ctx.strokeStyle = "#B45309";
            ctx.lineWidth = 1.6;
            for (const sgn of [1, -1]) {
              ctx.beginPath();
              pts.forEach((pt, idx) => {
                const gx = padL + (idx / 260) * plotW;
                const gy = topZeroY - sgn * Math.min(1, pt.curA / denomX) * topAmpPx;
                if (idx === 0) ctx.moveTo(gx, gy);
                else ctx.lineTo(gx, gy);
              });
              ctx.stroke();
            }
            ctx.restore();
          }

          // Energy fills & curves synced at identical X position
          const drawEnergyCurve = (
            getter: (pt: { wKin: number; wPot: number; wTotal: number }) => number,
            color: string,
            fillRgba: string | null,
            dashed = false
          ) => {
            ctx.save();
            if (dashed) ctx.setLineDash([6, 4]);
            ctx.strokeStyle = color;
            ctx.lineWidth = dashed ? 2 : 2.5;
            ctx.beginPath();
            pts.forEach((pt, idx) => {
              const gx = padL + (idx / 260) * plotW;
              const gy = eBotY - Math.min(1, getter(pt) / wMaxGraph) * eHeight;
              if (idx === 0) ctx.moveTo(gx, gy);
              else ctx.lineTo(gx, gy);
            });
            ctx.stroke();

            if (fillRgba) {
              const lastX = padL + ((pts.length - 1) / 260) * plotW;
              ctx.lineTo(lastX, eBotY);
              ctx.lineTo(padL, eBotY);
              ctx.closePath();
              ctx.fillStyle = fillRgba;
              ctx.fill();
            }
            ctx.restore();
          };

          drawEnergyCurve((pt) => pt.wPot, "#2563EB", "rgba(37, 99, 235, 0.12)");
          drawEnergyCurve((pt) => pt.wKin, "#10B981", "rgba(16, 185, 129, 0.14)");
          drawEnergyCurve((pt) => pt.wTotal, "#EA580C", null, true);

          // Synchronized Vertical Time Cursor at latest point
          const headX = padL + ((pts.length - 1) / 260) * plotW;
          ctx.save();
          ctx.strokeStyle = "rgba(15, 23, 42, 0.25)";
          ctx.setLineDash([3, 3]);
          ctx.beginPath();
          ctx.moveTo(headX, 34);
          ctx.lineTo(headX, eBotY);
          ctx.stroke();
          ctx.restore();
        }

        // Legends
        if (isNarrowGraph) {
          ctx.font = "bold 10.5px 'Be Vietnam Pro', sans-serif";
          ctx.fillStyle = "#F97316";
          ctx.fillText("━━ x(t)", padL, 20);
          ctx.fillStyle = "#10B981";
          ctx.fillText("━━ v(t)", padL + 68, 20);
          ctx.fillStyle = "#DC2626";
          ctx.fillText("━━ a(t)", padL + 136, 20);

          ctx.fillStyle = "#0F172A";
          ctx.fillText("Cơ năng theo t (chu kì T/2):", padL, eTopY - 24);
          ctx.fillStyle = "#10B981";
          ctx.fillText("━━ Wđ(t)", padL, eTopY - 10);
          ctx.fillStyle = "#2563EB";
          ctx.fillText("━━ Wt(t)", padL + 74, eTopY - 10);
          ctx.fillStyle = "#EA580C";
          ctx.fillText("- - W = Wđ+Wt", padL + 148, eTopY - 10);
        } else {
          ctx.font = "bold 11.5px 'Be Vietnam Pro', sans-serif";
          ctx.fillStyle = "#F97316";
          ctx.fillText("━━ Li độ x(t)", 64, 24);
          ctx.fillStyle = "#10B981";
          ctx.fillText("━━ Vận tốc v(t)", 168, 24);
          ctx.fillStyle = "#DC2626";
          ctx.fillText("━━ Gia tốc a(t)", 280, 24);

          ctx.fillStyle = "#0F172A";
          ctx.fillText("Cơ năng đồng bộ theo t (chu kì T/2):", 64, eTopY - 14);
          ctx.fillStyle = "#10B981";
          ctx.fillText("━━ Wđ(t)", 295, eTopY - 14);
          ctx.fillStyle = "#2563EB";
          ctx.fillText("━━ Wt(t)", 370, eTopY - 14);
          ctx.fillStyle = "#EA580C";
          ctx.fillText("- - W = Wđ + Wt", 442, eTopY - 14);
        }
      }

      // ============================================================
      // SINGLE-FOCUS VIEW 4: CƠ NĂNG Wđ - Wt & ĐỒ THỊ PARABOL THEO LI ĐỘ x
      // ============================================================
      if (viewFocus === "energy") {
        const isNarrowEnergy = w < 480;
        const wMax = Math.max(0.0005, 0.5 * effK * Math.max(maxLinearAmp, curA) ** 2);
        const effAmp = Math.max(0.005, curA);

        // Left 50-54%: Parabolic Energy vs Displacement W(x)
        const gx0 = isNarrowEnergy ? 24 : 56;
        const gxSpan = isNarrowEnergy ? Math.max(106, w * 0.46 - 24) : Math.max(160, w * 0.52 - 70);
        const gMidX = gx0 + gxSpan / 2;
        const gTopY = 50;
        const gBotY = h - 46;
        const gH = Math.max(80, gBotY - gTopY);

        ctx.strokeStyle = "#94A3B8";
        ctx.lineWidth = 1.5;
        ctx.beginPath();
        ctx.moveTo(gx0 - 10, gBotY);
        ctx.lineTo(gx0 + gxSpan + 16, gBotY);
        ctx.moveTo(gMidX, gTopY - 12);
        ctx.lineTo(gMidX, gBotY);
        ctx.stroke();

        // Total energy horizontal dashed line W
        const wLineY = gBotY - (wTotal / wMax) * gH;
        ctx.save();
        ctx.strokeStyle = "#EA580C";
        ctx.lineWidth = 2.2;
        ctx.setLineDash([6, 4]);
        ctx.beginPath();
        ctx.moveTo(gx0, wLineY);
        ctx.lineTo(gx0 + gxSpan, wLineY);
        ctx.stroke();
        ctx.restore();

        // Parabola Wt(x) & Wđ(x)
        const steps = 60;
        const ampScale = Math.min(1, effAmp / Math.max(0.005, maxLinearAmp));
        ctx.strokeStyle = "#2563EB";
        ctx.lineWidth = 2.8;
        ctx.beginPath();
        for (let i = 0; i <= steps; i++) {
          const u = -1 + (2 * i) / steps;
          const px = gMidX + u * (gxSpan * 0.45) * ampScale;
          const wtVal = 0.5 * effK * (u * effAmp) ** 2;
          const py = gBotY - Math.min(1, wtVal / wMax) * gH;
          if (i === 0) ctx.moveTo(px, py);
          else ctx.lineTo(px, py);
        }
        ctx.stroke();

        ctx.strokeStyle = "#10B981";
        ctx.lineWidth = 2.8;
        ctx.beginPath();
        for (let i = 0; i <= steps; i++) {
          const u = -1 + (2 * i) / steps;
          const px = gMidX + u * (gxSpan * 0.45) * ampScale;
          const wdVal = Math.max(0, wTotal - 0.5 * effK * (u * effAmp) ** 2);
          const py = gBotY - Math.min(1, wdVal / wMax) * gH;
          if (i === 0) ctx.moveTo(px, py);
          else ctx.lineTo(px, py);
        }
        ctx.stroke();

        // Current vertical marker at x
        const curPx = gMidX + (x / effAmp) * (gxSpan * 0.45) * ampScale;
        const curWtY = gBotY - Math.min(1, wPot / wMax) * gH;
        const curWdY = gBotY - Math.min(1, wKin / wMax) * gH;
        ctx.save();
        ctx.strokeStyle = "rgba(15, 23, 42, 0.3)";
        ctx.setLineDash([4, 3]);
        ctx.beginPath();
        ctx.moveTo(curPx, gTopY);
        ctx.lineTo(curPx, gBotY);
        ctx.stroke();
        ctx.restore();

        ctx.fillStyle = "#2563EB";
        ctx.beginPath();
        ctx.arc(curPx, curWtY, 6, 0, Math.PI * 2);
        ctx.fill();
        ctx.fillStyle = "#10B981";
        ctx.beginPath();
        ctx.arc(curPx, curWdY, 6, 0, Math.PI * 2);
        ctx.fill();

        ctx.fillStyle = "#0F172A";
        ctx.font = isNarrowEnergy ? "bold 11px 'Be Vietnam Pro', sans-serif" : "bold 12px 'Be Vietnam Pro', sans-serif";
        ctx.fillText(isNarrowEnergy ? "Cơ năng W(x)" : "Đồ thị Cơ năng theo li độ x", isNarrowEnergy ? 12 : gx0, 26);
        ctx.font = isNarrowEnergy ? "bold 10px 'JetBrains Mono', monospace" : "bold 11px 'JetBrains Mono', monospace";
        ctx.fillStyle = "#64748B";
        ctx.fillText("-A", gMidX - gxSpan * 0.45 - 8, gBotY + 18);
        ctx.fillText("O", gMidX - 4, gBotY + 18);
        ctx.fillText("+A", gMidX + gxSpan * 0.45 - 8, gBotY + 18);
        ctx.fillStyle = "#EA580C";
        ctx.fillText(`W = ${wTotal.toFixed(isNarrowEnergy ? 2 : 3)} J`, gx0 + 2, Math.max(38, wLineY - 6));

        // Right 44%: Live Instantaneous Energy Bars + Heat Loss (when damped)
        const rightX0 = isNarrowEnergy ? w * 0.53 : w * 0.57;
        const rightW = Math.max(108, w - rightX0 - (isNarrowEnergy ? 8 : 24));
        const baseY = h - 46;
        const maxBarH = h - 115;
        const qHeat = Math.max(0, wMax - wTotal);
        const bars = isDampingActive && !isForcedResonance
          ? [
            { label: "Wđ", sub: `${wMax > 0 ? ((wKin / wMax) * 100).toFixed(0) : 0}%`, val: wKin, color: "#10B981" },
            { label: "Wt", sub: `${wMax > 0 ? ((wPot / wMax) * 100).toFixed(0) : 0}%`, val: wPot, color: "#2563EB" },
            { label: "W(t)", sub: `${wMax > 0 ? ((wTotal / wMax) * 100).toFixed(0) : 0}%`, val: wTotal, color: "#EA580C" },
            { label: "Qms", sub: `${wMax > 0 ? ((qHeat / wMax) * 100).toFixed(0) : 0}%`, val: qHeat, color: "#B45309" },
          ]
          : [
            { label: "Wđ", sub: `${wTotal > 0 ? ((wKin / wTotal) * 100).toFixed(0) : 0}%`, val: wKin, color: "#10B981" },
            { label: "Wt", sub: `${wTotal > 0 ? ((wPot / wTotal) * 100).toFixed(0) : 0}%`, val: wPot, color: "#2563EB" },
            { label: "W", sub: "100%", val: wTotal, color: "#EA580C" },
          ];
        const colW = rightW / bars.length;
        bars.forEach((b, i) => {
          const bx = rightX0 + i * colW + colW * 0.2;
          const bw = Math.min(64, colW * 0.6);
          const bh = Math.max(4, Math.min(maxBarH, (b.val / wMax) * maxBarH));
          ctx.fillStyle = b.color;
          ctx.beginPath();
          ctx.roundRect(bx, baseY - bh, bw, bh, [8, 8, 2, 2]);
          ctx.fill();

          ctx.fillStyle = "#0F172A";
          ctx.font = isNarrowEnergy ? "bold 9.5px 'JetBrains Mono', monospace" : "bold 11px 'JetBrains Mono', monospace";
          ctx.fillText(isNarrowEnergy ? `${b.val.toFixed(2)}` : `${b.val.toFixed(3)}J`, bx - 2, baseY - bh - 7);
          ctx.fillStyle = "#475569";
          ctx.fillText(b.sub, bx + bw / 2 - (isNarrowEnergy ? 9 : 12), baseY - bh - (isNarrowEnergy ? 19 : 23));
          ctx.fillStyle = "#0F172A";
          ctx.font = isNarrowEnergy ? "bold 10.5px 'Be Vietnam Pro', sans-serif" : "bold 12px 'Be Vietnam Pro', sans-serif";
          ctx.fillText(b.label, bx + bw / 2 - (isNarrowEnergy ? 8 : 9), baseY + 18);
        });
      }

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

  const springLegend = useMemo<{ formula: string; items: LegendItem[] }>(() => {
    if (apparatus === "pendulum") {
      return {
        formula: "ω = √(g/l) · T = 2π/ω · v_max = ω·s₀ · W = mgl(1 − cosα₀)",
        items: [
          { symbol: "ω (rad/s)", name: "Tần số góc — Tốc độ dao động nhanh/chậm", role: "ω càng lớn con lắc quét qua lại càng nhanh (chu kì T = 2π/ω ngắn lại, vận tốc qua VTCB v_max = ω·s₀ tăng mạnh).", colorClass: "bg-indigo-600 text-white border-indigo-600" },
          { symbol: "l (m), g", name: "Chiều dài dây & Gia tốc trọng trường", role: "Tăng ω (dao động nhanh hơn) tương ứng giảm chiều dài dây l hoặc tăng trọng trường g (ω = √(g/l)).", colorClass: "bg-orange-500 text-white border-orange-500" },
          { symbol: "α₀ (°), φ₀", name: "Biên độ góc & Pha ban đầu", role: "α₀ quyết định cơ năng toàn phần W và độ rộng quét; φ₀ xác định vị trí và chiều chuyển động lúc t = 0.", colorClass: "bg-blue-600 text-white border-blue-600" },
          { symbol: "v (Xanh lá)", name: "Vectơ vận tốc tiếp tuyến", role: "Đạt cực đại tại VTCB (α = 0) và bằng 0 ở hai biên; cùng chiều a khi vật đi về VTCB (nhanh dần).", colorClass: "bg-emerald-600 text-white border-emerald-600" },
          { symbol: "a (Đỏ), T, P", name: "Gia tốc, Lực căng dây & Trọng lực", role: "a là tổng hợp gia tốc tiếp tuyến (kéo về VTCB) và gia tốc hướng tâm; T lớn nhất ở VTCB.", colorClass: "bg-red-600 text-white border-red-600" },
          { symbol: "W_đ, W_t", name: "Động năng & Thế năng trọng trường", role: "Chuyển hóa qua lại liên tục: ở VTCB W_đ max, ở hai biên W_t max; tổng cơ năng bảo toàn khi không ma sát.", colorClass: "bg-slate-800 text-white border-slate-800" },
        ],
      };
    }
    if (apparatus === "resonance") {
      return {
        formula: "ω_ngoại = 2πf_ngoại ≈ ω₀ = √(k/m) ⇒ Cộng hưởng biên độ cực đại",
        items: [
          { symbol: "ω₀, ω_ngoại", name: "Tần số góc riêng & Tần số góc ngoại lực", role: "Quyết định nhịp nhanh/chậm của dao động. Khi ω_ngoại tiến gần ω₀ (f_ngoại ≈ f₀), hiện tượng cộng hưởng làm biên độ tăng vọt.", colorClass: "bg-indigo-600 text-white border-indigo-600" },
          { symbol: "k (N/m), m", name: "Độ cứng & Khối lượng hệ", role: "Quyết định trực tiếp tần số góc riêng ω₀ = √(k/m) và tần số riêng f₀ của hệ.", colorClass: "bg-orange-500 text-white border-orange-500" },
          { symbol: "Ma sát", name: "Lực cản môi trường", role: "Ma sát càng nhỏ thì đỉnh cộng hưởng càng cao và nhọn; ma sát lớn làm tắt đỉnh cộng hưởng.", colorClass: "bg-red-600 text-white border-red-600" },
        ],
      };
    }
    return {
      formula: "ω = √(k/m) · v_max = ωA · a_max = ω²A · W = ½kA² = W_đ + W_t",
      items: [
        { symbol: "ω (rad/s)", name: "Tần số góc — Độ nhanh/chậm dao động", role: "Cho biết góc pha quét được trong 1 giây: ω càng lớn vật dao động càng nhanh (T = 2π/ω giảm, v_max = ωA và a_max = ω²A tăng mạnh).", colorClass: "bg-indigo-600 text-white border-indigo-600" },
        { symbol: "k (N/m), m", name: "Độ cứng lò xo & Khối lượng vật", role: "Lò xo càng cứng (k lớn) hoặc vật càng nhẹ (m nhỏ) thì tần số góc ω = √(k/m) càng lớn.", colorClass: "bg-orange-500 text-white border-orange-500" },
        { symbol: "A (cm), Δl₀", name: "Biên độ & Độ giãn ở VTCB", role: "A quyết định cơ năng W = ½kA². Với lò xo treo thẳng đứng, VTCB thấp hơn chiều dài tự nhiên một đoạn Δl₀ = mg/k.", colorClass: "bg-blue-600 text-white border-blue-600" },
        { symbol: "v (Xanh lá)", name: "Vectơ vận tốc dao động", role: "Hướng theo chiều chuyển động; cực đại v_max = ωA tại VTCB và triệt tiêu ở hai biên ±A.", colorClass: "bg-emerald-600 text-white border-emerald-600" },
        { symbol: "a (Đỏ), F_kv", name: "Gia tốc & Lực kéo về / Đàn hồi", role: "Luôn hướng về VTCB O và tỉ lệ thuận với độ lệch x (a = −ω²x); đổi chiều mỗi khi vật qua VTCB.", colorClass: "bg-red-600 text-white border-red-600" },
        { symbol: "W_đ, W_t", name: "Chuyển hóa Động năng – Thế năng", role: "Thể hiện đồng thời trên cột năng lượng & đồ thị: W_đ + W_t = hằng số khi bỏ qua ma sát.", colorClass: "bg-slate-800 text-white border-slate-800" },
      ],
    };
  }, [apparatus]);

  return (
    <MobileLabShell
      desktopViewportHeightClass="lg:h-[420px]"
      toolbar={
        <div className="px-3.5 py-2.5 border-b border-slate-200 bg-slate-50/90 space-y-2 shrink-0">
          <div className="flex items-center justify-between gap-2 flex-wrap">
            <div className="flex items-center gap-1.5 flex-wrap">
              <span className="text-[11px] font-bold text-slate-500 mr-1">Đối tượng:</span>
              {[
                { id: "pendulum" as ApparatusType, label: "Con lắc đơn" },
                { id: "horizontal" as ApparatusType, label: "Con lắc lò xo ngang" },
                { id: "vertical" as ApparatusType, label: "Con lắc lò xo đứng" },
                { id: "resonance" as ApparatusType, label: "Tắt dần & Cộng hưởng" },
              ].map((ap) => (
                <button
                  key={ap.id}
                  type="button"
                  onClick={() => {
                    setApparatus(ap.id);
                    timeRef.current = 0;
                    historyRef.current = [];
                  }}
                  className={`px-3 py-1.5 rounded-xl text-xs font-bold border transition-all ${apparatus === ap.id
                    ? "bg-orange-500 text-white border-orange-500 shadow-xs"
                    : "bg-white text-slate-700 border-slate-200 hover:bg-orange-50"
                    }`}
                >
                  {ap.label}
                </button>
              ))}
            </div>

            <div className="flex items-center gap-1.5 flex-wrap">
              {[0.25, 0.5, 1].map((sp) => (
                <button
                  key={sp}
                  type="button"
                  onClick={() => setSpeed(sp)}
                  className={`px-2 py-1 rounded-lg text-xs font-mono-num font-semibold border ${speed === sp ? "bg-slate-900 text-white border-slate-900" : "bg-white text-slate-700 border-slate-200"
                    }`}
                >
                  {sp}x
                </button>
              ))}
              <button
                type="button"
                onClick={() => setShowVectors((v) => !v)}
                className={`px-2.5 py-1 rounded-lg text-xs font-semibold border ${showVectors ? "bg-red-50 text-red-700 border-red-200" : "bg-white text-slate-500 border-slate-200"
                  }`}
              >
                Vectơ v, a⃗, F
              </button>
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
                  historyRef.current = [];
                }}
                className="p-1.5 rounded-lg border border-slate-200 bg-white hover:bg-slate-100 text-slate-700"
              >
                <RotateCcw className="w-3.5 h-3.5" />
              </button>
            </div>
          </div>

          {(focusTopic === "osc_practice" || focusTopic === "energy_practice") && (
            <div className="flex items-center gap-1.5 flex-wrap pb-1.5 border-b border-slate-200/70">
              <span className="text-[10.5px] font-bold uppercase tracking-wide text-indigo-700 bg-indigo-50 border border-indigo-200 px-2 py-0.5 rounded-full">
                {focusTopic === "osc_practice" ? "Luyện tập dao động" : "Luyện tập cơ năng"}
              </span>
              {focusTopic === "osc_practice" ? (
                <>
                  <button
                    type="button"
                    onClick={() => applyConfig({ apparatus: "horizontal", viewFocus: "graph", k: 63.16, m: 0.4, amplitude: 0.1, phi0Deg: -60 })}
                    className="px-2 py-0.5 rounded-lg text-[11px] font-semibold bg-white border border-slate-200 hover:bg-indigo-50 text-slate-700"
                  >
                    Đồ thị x(t) chuẩn
                  </button>
                  <button
                    type="button"
                    onClick={() => applyConfig({ apparatus: "horizontal", viewFocus: "phase", k: 98.7, m: 0.1, amplitude: 0.1, phi0Deg: 150 })}
                    className="px-2 py-0.5 rounded-lg text-[11px] font-semibold bg-white border border-slate-200 hover:bg-indigo-50 text-slate-700"
                  >
                    Đường tròn pha
                  </button>
                  <button
                    type="button"
                    onClick={() => applyConfig({ apparatus: "pendulum", viewFocus: "model2d", pendulumLen: 1.0, pendulumAngleDeg: 10 })}
                    className="px-2 py-0.5 rounded-lg text-[11px] font-semibold bg-white border border-slate-200 hover:bg-indigo-50 text-slate-700"
                  >
                    Con lắc đơn (tr.19)
                  </button>
                </>
              ) : (
                <>
                  <button
                    type="button"
                    onClick={() => applyConfig({ apparatus: "pendulum", viewFocus: "energy", pendulumLen: 1.0, pendulumAngleDeg: 10, gravityG: 9.8 })}
                    className="px-2 py-0.5 rounded-lg text-[11px] font-semibold bg-white border border-slate-200 hover:bg-indigo-50 text-slate-700"
                  >
                    Cơ năng con lắc đơn
                  </button>
                  <button
                    type="button"
                    onClick={() => applyConfig({ apparatus: "horizontal", viewFocus: "energy", k: 16, m: 0.4, amplitude: 0.05, phi0Deg: -60 })}
                    className="px-2 py-0.5 rounded-lg text-[11px] font-semibold bg-white border border-slate-200 hover:bg-indigo-50 text-slate-700"
                  >
                    Cơ năng lò xo (BT3)
                  </button>
                  <button
                    type="button"
                    onClick={() => applyConfig({ apparatus: "pendulum", viewFocus: "model3d", pendulumLen: 1.2, pendulumAngleDeg: 12 })}
                    className="px-2 py-0.5 rounded-lg text-[11px] font-semibold bg-white border border-slate-200 hover:bg-indigo-50 text-slate-700"
                  >
                    Con lắc 3D
                  </button>
                </>
              )}
            </div>
          )}

          <div className="flex items-center justify-between gap-2 flex-wrap">
            <div className="inline-flex rounded-xl border border-slate-200 bg-white p-0.5 gap-0.5 flex-wrap">
              {[
                { id: "model2d" as ViewFocus, label: "Mô hình 2D", icon: <Layers className="w-3.5 h-3.5" /> },
                { id: "model3d" as ViewFocus, label: "Mô hình 3D", icon: <Box className="w-3.5 h-3.5" /> },
                { id: "phase" as ViewFocus, label: "Đường tròn pha", icon: <CircleDot className="w-3.5 h-3.5" /> },
                { id: "graph" as ViewFocus, label: "Đồ thị x–v–a & Cơ năng", icon: <LineChart className="w-3.5 h-3.5" /> },
                { id: "energy" as ViewFocus, label: "Cơ năng Wđ–Wt (x)", icon: <Flame className="w-3.5 h-3.5" /> },
              ].map((vf) => (
                <button
                  key={vf.id}
                  type="button"
                  onClick={() => setViewFocus(vf.id)}
                  className={`inline-flex items-center gap-1 px-2.5 py-1 rounded-lg text-[11px] font-bold transition-colors ${viewFocus === vf.id
                    ? vf.id === "model3d"
                      ? "bg-blue-600 text-white"
                      : "bg-slate-900 text-white"
                    : "text-slate-600 hover:bg-slate-100"
                    }`}
                >
                  {vf.icon}
                  {vf.label}
                </button>
              ))}
            </div>

            <div className="text-[11px] font-mono-num text-slate-600 flex items-center gap-2 flex-wrap">
              <span className={`inline-flex items-center gap-1.5 px-2.5 py-1 rounded-full border font-bold ${omegaPaceMeta.badgeClass}`}>
                <span>{isForcedResonance ? "ω_ngoại" : "ω"} = {activeOmega.toFixed(2)} rad/s</span>
                <span className="opacity-70">·</span>
                <span>{omegaPaceMeta.label}</span>
              </span>
              <span className="text-slate-700">
                {isForcedResonance && <>ω₀ = <strong>{omega0.toFixed(2)}</strong> · </>}
                f = {(activeOmega / (2 * Math.PI)).toFixed(2)} Hz · T = {activePeriod.toFixed(2)} s · v_max = {(activeOmega * maxLinearAmp).toFixed(2)} m/s
                {apparatus === "vertical" && ` · Δl₀ = ${(deltaL0 * 100).toFixed(1)} cm`}
              </span>
              {apparatus === "resonance" && (
                <div className="inline-flex rounded-lg border border-slate-200 bg-white p-0.5 gap-0.5">
                  <button
                    type="button"
                    onClick={() => {
                      setResSubMode("damped");
                      setDamping(true);
                      timeRef.current = 0;
                      historyRef.current = [];
                    }}
                    className={`px-2 py-0.5 rounded-md text-[10px] font-bold transition-colors ${resSubMode === "damped" ? "bg-amber-600 text-white" : "text-slate-600 hover:bg-slate-100"
                      }`}
                  >
                    Tắt dần (Ma sát)
                  </button>
                  <button
                    type="button"
                    onClick={() => {
                      setResSubMode("forced");
                      timeRef.current = 0;
                      historyRef.current = [];
                    }}
                    className={`px-2 py-0.5 rounded-md text-[10px] font-bold transition-colors ${resSubMode === "forced" ? "bg-blue-600 text-white" : "text-slate-600 hover:bg-slate-100"
                      }`}
                  >
                    Cưỡng bức &amp; Cộng hưởng
                  </button>
                </div>
              )}
              {isForcedResonance && (
                <button
                  type="button"
                  onClick={() => setDriveFreq(Number(f0.toFixed(2)))}
                  className="inline-flex items-center gap-1 px-2 py-0.5 rounded bg-emerald-600 hover:bg-emerald-700 text-white font-semibold"
                >
                  <Zap className="w-3 h-3" />
                  Đặt f = f₀
                </button>
              )}
            </div>
          </div>
        </div>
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
        <>
          <div className="border-t border-indigo-100 bg-indigo-50/60 px-3.5 py-2.5 flex flex-wrap items-center justify-between gap-3 shrink-0 min-w-0">
            <div className="flex items-center gap-2.5 w-full sm:w-auto sm:min-w-[200px] min-w-0">
              <span className="px-2 py-0.5 rounded-lg bg-indigo-600 text-white text-[11px] font-mono-num font-bold shrink-0">
                ω (rad/s)
              </span>
              <div className="min-w-0">
                <div className="text-xs font-bold text-slate-900">
                  {isForcedResonance ? "Tần số góc ngoại lực ω" : "Tần số góc dao động ω"} ={" "}
                  <span className="text-indigo-700 font-mono-num">{activeOmega.toFixed(2)} rad/s</span>
                </div>
                <div className="text-[11px] text-slate-600">
                  {apparatus === "pendulum"
                    ? `ω = √(g/l) · l = ${pendulumLen.toFixed(2)} m → ${omegaPaceMeta.label}`
                    : isForcedResonance
                      ? `ω₀ riêng = ${omega0.toFixed(2)} rad/s · Khi ω ≈ ω₀ xảy ra cộng hưởng`
                      : `ω = √(k/m) · v_max = ${(activeOmega * maxLinearAmp).toFixed(2)} m/s → ${omegaPaceMeta.label}`}
                </div>
              </div>
            </div>

            <div className="w-full sm:flex-1 sm:min-w-[180px] min-w-0 max-w-md flex items-center gap-2.5">
              <span className="text-[10px] font-semibold text-sky-700 shrink-0">Chậm</span>
              <input
                type="range"
                aria-label="Tần số góc dao động omega"
                min={apparatus === "pendulum" ? 1.8 : 2.0}
                max={apparatus === "pendulum" ? 8.0 : 20.0}
                step={0.1}
                value={Number(activeOmega.toFixed(1))}
                onChange={(e) => handleSetOmegaDirect(Number(e.target.value))}
                className="w-full accent-indigo-600"
              />
              <span className="text-[10px] font-semibold text-rose-700 shrink-0">Nhanh</span>
            </div>

            <div className="flex items-center gap-1.5 flex-wrap">
              {(apparatus === "pendulum"
                ? [
                  { label: "Chậm (2.2)", val: 2.2 },
                  { label: "Vừa (4.0)", val: 4.0 },
                  { label: "Nhanh (7.0)", val: 7.0 },
                ]
                : [
                  { label: "Chậm (3.0)", val: 3.0 },
                  { label: "Vừa (8.0)", val: 8.0 },
                  { label: "Nhanh (16.0)", val: 16.0 },
                ]
              ).map((preset) => (
                <button
                  key={preset.label}
                  type="button"
                  onClick={() => handleSetOmegaDirect(preset.val)}
                  className={`px-2 py-1 rounded-lg text-[11px] font-semibold border transition-colors ${Math.abs(activeOmega - preset.val) < 0.4
                      ? "bg-indigo-600 text-white border-indigo-600"
                      : "bg-white text-slate-700 border-indigo-200 hover:bg-indigo-100"
                    }`}
                >
                  {preset.label}
                </button>
              ))}
            </div>
          </div>

          <div className="border-t border-slate-200 p-3 bg-slate-50/70 grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-5 gap-3 items-center shrink-0">
        {apparatus === "pendulum" ? (
          <>
            <label className="block space-y-1">
              <div className="flex justify-between text-[11px] font-mono-num">
                <span>Chiều dài dây l</span>
                <span className="font-bold text-orange-600">{pendulumLen.toFixed(2)} m</span>
              </div>
              <input
                type="range"
                min={0.15}
                max={3.0}
                step={0.05}
                value={pendulumLen}
                onChange={(e) => setPendulumLen(Number(e.target.value))}
                className="w-full accent-orange-500"
              />
            </label>

            <label className="block space-y-1">
              <div className="flex justify-between text-[11px] font-mono-num">
                <span>Biên độ góc α₀</span>
                <span className="font-bold text-orange-600">{pendulumAngleDeg}°</span>
              </div>
              <input
                type="range"
                min={4}
                max={20}
                step={1}
                value={pendulumAngleDeg}
                onChange={(e) => setPendulumAngleDeg(Number(e.target.value))}
                className="w-full accent-orange-500"
              />
            </label>

            <label className="block space-y-1">
              <div className="flex justify-between text-[11px] font-mono-num">
                <span>Trọng trường g</span>
                <span className="font-bold text-blue-600">{gravityG.toFixed(2)} m/s²</span>
              </div>
              <input
                type="range"
                min={1.62}
                max={15}
                step={0.1}
                value={gravityG}
                onChange={(e) => setGravityG(Number(e.target.value))}
                className="w-full accent-blue-600"
              />
            </label>

            <label className="block space-y-1">
              <div className="flex justify-between text-[11px] font-mono-num">
                <span>Pha ban đầu φ₀</span>
                <span className="font-bold text-orange-600">{phi0Deg}°</span>
              </div>
              <input
                type="range"
                min={-180}
                max={180}
                step={15}
                value={phi0Deg}
                onChange={(e) => setPhi0Deg(Number(e.target.value))}
                className="w-full accent-orange-500"
              />
            </label>

            <div className="space-y-1.5">
              <label className="flex items-center gap-2 cursor-pointer bg-white border border-slate-200 rounded-xl px-2.5 py-1.5">
                <input
                  type="checkbox"
                  checked={damping}
                  onChange={(e) => {
                    setDamping(e.target.checked);
                    timeRef.current = 0;
                    historyRef.current = [];
                  }}
                  className="accent-amber-600 w-4 h-4"
                />
                <span className="text-[11px] font-semibold text-slate-700">Lực cản (Tắt dần)</span>
              </label>
              {isDampingActive && (
                <label className="block space-y-0.5">
                  <div className="flex justify-between text-[10px] font-mono-num text-amber-800">
                    <span>Hệ số cản γ</span>
                    <span className="font-bold">{dampingGamma.toFixed(2)} /s</span>
                  </div>
                  <input
                    type="range"
                    aria-label="Hệ số ma sát tắt dần gamma"
                    min={0.12}
                    max={0.85}
                    step={0.04}
                    value={dampingGamma}
                    onChange={(e) => {
                      setDampingGamma(Number(e.target.value));
                      timeRef.current = 0;
                      historyRef.current = [];
                    }}
                    className="w-full accent-amber-600"
                  />
                </label>
              )}
            </div>
          </>
        ) : (
          <>
            <label className="block space-y-1">
              <div className="flex justify-between text-[11px] font-mono-num">
                <span>Độ cứng k</span>
                <span className="font-bold text-orange-600">{k} N/m</span>
              </div>
              <input
                type="range"
                min={2}
                max={240}
                step={1}
                value={k}
                onChange={(e) => setK(Number(e.target.value))}
                className="w-full accent-orange-500"
              />
            </label>

            <label className="block space-y-1">
              <div className="flex justify-between text-[11px] font-mono-num">
                <span>Khối lượng m</span>
                <span className="font-bold text-orange-600">{m.toFixed(2)} kg</span>
              </div>
              <input
                type="range"
                min={0.1}
                max={2}
                step={0.1}
                value={m}
                onChange={(e) => setM(Number(e.target.value))}
                className="w-full accent-orange-500"
              />
            </label>

            <label className="block space-y-1">
              <div className="flex justify-between text-[11px] font-mono-num">
                <span>Biên độ A</span>
                <span className="font-bold text-orange-600">{Math.round(amplitude * 100)} cm</span>
              </div>
              <input
                type="range"
                min={0.04}
                max={0.22}
                step={0.01}
                value={amplitude}
                onChange={(e) => setAmplitude(Number(e.target.value))}
                className="w-full accent-orange-500"
              />
            </label>

            {isForcedResonance ? (
              <label className="block space-y-1">
                <div className="flex justify-between text-[11px] font-mono-num">
                  <span>Tần số ngoại lực</span>
                  <span className="font-bold text-blue-600">{driveFreq.toFixed(2)} Hz</span>
                </div>
                <input
                  type="range"
                  min={Number(Math.max(0.3, f0 * 0.25).toFixed(2))}
                  max={Number((f0 * 2.1).toFixed(2))}
                  step={0.02}
                  value={driveFreq}
                  onChange={(e) => setDriveFreq(Number(e.target.value))}
                  className="w-full accent-blue-600"
                />
              </label>
            ) : (
              <label className="block space-y-1">
                <div className="flex justify-between text-[11px] font-mono-num">
                  <span>Pha ban đầu φ₀</span>
                  <span className="font-bold text-orange-600">{phi0Deg}°</span>
                </div>
                <input
                  type="range"
                  min={-180}
                  max={180}
                  step={15}
                  value={phi0Deg}
                  onChange={(e) => setPhi0Deg(Number(e.target.value))}
                  className="w-full accent-orange-500"
                />
              </label>
            )}

            <div className="space-y-1.5">
              <label className="flex items-center gap-2 cursor-pointer bg-white border border-slate-200 rounded-xl px-2.5 py-1.5">
                <input
                  type="checkbox"
                  checked={isDampingActive}
                  onChange={(e) => {
                    const next = e.target.checked;
                    setDamping(next);
                    if (!next && apparatus === "resonance") setResSubMode("forced");
                    timeRef.current = 0;
                    historyRef.current = [];
                  }}
                  className="accent-amber-600 w-4 h-4"
                />
                <span className="text-[11px] font-semibold text-slate-700">Ma sát (Tắt dần)</span>
              </label>
              {isDampingActive && (
                <label className="block space-y-0.5">
                  <div className="flex justify-between text-[10px] font-mono-num text-amber-800">
                    <span>Hệ số ma sát γ</span>
                    <span className="font-bold">{dampingGamma.toFixed(2)} /s</span>
                  </div>
                  <input
                    type="range"
                    aria-label="Hệ số ma sát tắt dần gamma"
                    min={0.12}
                    max={0.85}
                    step={0.04}
                    value={dampingGamma}
                    onChange={(e) => {
                      setDampingGamma(Number(e.target.value));
                      timeRef.current = 0;
                      historyRef.current = [];
                    }}
                    className="w-full accent-amber-600"
                  />
                </label>
              )}
            </div>
          </>
        )}
      </div>
        </>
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
