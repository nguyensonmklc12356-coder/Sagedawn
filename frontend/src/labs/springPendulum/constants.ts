import type { LegendItem } from "../SimulationLegend";

export type ApparatusType = "pendulum" | "horizontal" | "vertical" | "resonance";
export type ViewFocus = "model2d" | "model3d" | "phase" | "graph" | "energy";

export interface SpringPendulumLabProps {
  initialConfig: Record<string, unknown>;
  externalParams: Record<string, unknown> | null;
  syncSeq: number;
  onParamsChange?: (params: Record<string, unknown>) => void;
}

export interface OscillatorSample {
  t: number;
  x: number;
  v: number;
  a: number;
  wKin: number;
  wPot: number;
  wTotal: number;
  curA: number;
}

export interface OmegaPaceMeta {
  label: string;
  badgeClass: string;
  barColor: string;
  ratio: number;
}

export interface InstantKinematics {
  t: number;
  gamma: number;
  curA: number;
  omega: number;
  phase: number;
  x: number;
  v: number;
  aAcc: number;
  effK: number;
  wKin: number;
  wPot: number;
  wTotal: number;
}

export const G_DEFAULT = 9.81;

export function resolveInitApparatus(cfg: Record<string, unknown>): ApparatusType {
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
}

export function resolveInitResSubMode(cfg: Record<string, unknown>): "damped" | "forced" {
  if (cfg.resSubMode === "forced" || cfg.apparatus === "forced" || cfg.mode === "forced") {
    return "forced";
  }
  return "damped";
}

export function resolveInitView(cfg: Record<string, unknown>): ViewFocus {
  if (cfg.viewFocus) return cfg.viewFocus as ViewFocus;
  if (cfg.mode === "phase") return "phase";
  return "model2d";
}

export function computeOmegaPaceMeta(activeOmega: number): OmegaPaceMeta {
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
}

export function computeInstantKinematics(params: {
  t: number;
  apparatus: ApparatusType;
  k: number;
  m: number;
  phi0Deg: number;
  dampingGamma: number;
  isDampingActive: boolean;
  isForcedResonance: boolean;
  driveFreq: number;
  omega0: number;
  maxLinearAmp: number;
  resonanceAmp: number;
}): InstantKinematics {
  const {
    t,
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
  } = params;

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

  return { t, gamma, curA, omega, phase, x, v, aAcc, effK, wKin, wPot, wTotal };
}

export function buildNarrationMessage(params: {
  running: boolean;
  isDampingActive: boolean;
  isForcedResonance: boolean;
  dampingGamma: number;
  kin: InstantKinematics;
}): string {
  const { running, isDampingActive, isForcedResonance, dampingGamma, kin } = params;
  const { x, v, aAcc, curA } = kin;

  if (running) {
    return isDampingActive && !isForcedResonance
      ? `Đang tắt dần (γ = ${dampingGamma.toFixed(2)}/s): Ma sát / Lực cản F_ms (CAM) luôn ngược chiều v, tiêu hao cơ năng thành nhiệt làm biên độ A(t) = ${(curA * 100).toFixed(1)} cm giảm dần về 0.`
      : "Chế độ chạy liên tục: Vectơ Xanh lá là vận tốc v (đổi chiều ở ±A) · Vectơ Đỏ là gia tốc a (luôn hướng về O). Nhấn Dừng để phân tích chi tiết.";
  }

  const atExtreme = Math.abs(x) > curA * 0.92;
  const atEq = Math.abs(x) < curA * 0.1;
  const sameDir = v * aAcc > 0;
  if (curA < 0.003) {
    return "Dao động đã tắt dần và dừng lại tại vị trí cân bằng O (x = 0, v = 0, a = 0).";
  }
  if (atExtreme) {
    return x > 0
      ? `Đang dừng tại biên dương (+A): v ≈ 0, gia tốc a⃗ hướng về O đạt cực đại (${Math.abs(aAcc).toFixed(2)} m/s²).`
      : `Đang dừng tại biên âm (-A): v ≈ 0, gia tốc a⃗ hướng về O đạt cực đại (${Math.abs(aAcc).toFixed(2)} m/s²).`;
  }
  if (atEq) {
    return `Đang qua VTCB O: tốc độ |v| cực đại (${Math.abs(v).toFixed(2)} m/s), động năng cực đại, gia tốc kéo về bằng 0.`;
  }
  if (sameDir) {
    return `Đang đi về VTCB O (${v > 0 ? "chiều +" : "chiều −"}): v⃗ và a⃗ cùng chiều → chuyển động nhanh dần.`;
  }
  return `Đang rời VTCB ra biên (${v > 0 ? "chiều +" : "chiều −"}): a⃗ hướng về O ngược chiều v⃗ → chuyển động chậm dần.`;
}

export function getSpringLegend(apparatus: ApparatusType): { formula: string; items: LegendItem[] } {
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
}
