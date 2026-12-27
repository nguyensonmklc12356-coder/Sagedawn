import type { LegendItem } from "../SimulationLegend";

export type WaveMode = "prop" | "water" | "young" | "standing";

export interface WaveInterferenceLabProps {
  initialConfig: Record<string, unknown>;
  externalParams: Record<string, unknown> | null;
  syncSeq: number;
  onParamsChange?: (params: Record<string, unknown>) => void;
}

export interface WaterOffscreenBuffer {
  canvas: HTMLCanvasElement;
  ctx: CanvasRenderingContext2D;
  img: ImageData;
  lutKey: string;
  cos1: Float32Array;
  sin1: Float32Array;
  cos2: Float32Array;
  sin2: Float32Array;
  att1: Float32Array;
  att2: Float32Array;
}

export interface StandingWaveInfo {
  lambdaS: number;
  kExact: number;
  kLoops: number;
  nodes: number;
  antinodes: number;
  isResonant: boolean;
  resonanceFactor: number;
}

export interface WaterTankMetrics {
  spanXCm: number;
  spanYCm: number;
  pxPerCm: number;
  s1XCm: number;
  s2XCm: number;
  cmToPx: (xCm: number, yCm: number) => { x: number; y: number };
}

export const WATER_SPAN_X_CM = 26;

export function wavelengthToRGB(nm: number): [number, number, number] {
  if (nm < 440) {
    const t = (440 - nm) / (440 - 380);
    return [Math.round(140 * t + 60), 40, 235];
  }
  if (nm < 490) {
    const t = (nm - 440) / 50;
    return [20, Math.round(210 * t), 245];
  }
  if (nm < 510) {
    const t = (510 - nm) / 20;
    return [16, 200, Math.round(220 * t)];
  }
  if (nm < 580) {
    const t = (nm - 510) / 70;
    return [Math.round(245 * t), 210, 20];
  }
  if (nm < 645) {
    const t = (645 - nm) / 65;
    return [245, Math.round(200 * t), 15];
  }
  return [235, 38, 38];
}

export function resolveWaveMode(raw: unknown): WaveMode {
  if (raw === "prop" || raw === "water" || raw === "young" || raw === "standing") return raw;
  if (raw === "ripple") return "water";
  return "prop";
}

export function getWaterTankMetrics(w: number, h: number, sepCm: number): WaterTankMetrics {
  const safeW = Math.max(120, w);
  const safeH = Math.max(100, h);
  const pxPerCm = safeW / WATER_SPAN_X_CM;
  const spanYCm = safeH / pxPerCm;
  return {
    spanXCm: WATER_SPAN_X_CM,
    spanYCm,
    pxPerCm,
    s1XCm: -sepCm / 2,
    s2XCm: sepCm / 2,
    cmToPx: (xCm: number, yCm: number) => ({
      x: safeW * 0.5 + xCm * pxPerCm,
      y: safeH * 0.5 + yCm * pxPerCm,
    }),
  };
}

export function computeStandingWaveInfo(
  stringLenM: number,
  fixedEnds: 1 | 2,
  standSpeed: number,
  standFreq: number
): StandingWaveInfo {
  const lambdaS = standSpeed / Math.max(1, standFreq);
  if (fixedEnds === 2) {
    const kExact = (2 * stringLenM) / lambdaS;
    const kRound = Math.max(1, Math.round(kExact));
    const detune = Math.abs(kExact - kRound);
    const isResonant = detune < 0.08;
    return {
      lambdaS,
      kExact,
      kLoops: kRound,
      nodes: kRound + 1,
      antinodes: kRound,
      isResonant,
      resonanceFactor: Math.max(0.18, 1 - detune * 3.5),
    };
  }
  const nHalfOdd = (4 * stringLenM) / lambdaS;
  const kIdx = Math.max(0, Math.round((nHalfOdd - 1) / 2));
  const targetOdd = 2 * kIdx + 1;
  const detune = Math.abs(nHalfOdd - targetOdd) / 2;
  const isResonant = detune < 0.08;
  return {
    lambdaS,
    kExact: nHalfOdd / 2,
    kLoops: kIdx + 0.5,
    nodes: kIdx + 1,
    antinodes: kIdx + 1,
    isResonant,
    resonanceFactor: Math.max(0.18, 1 - detune * 3.5),
  };
}

export function computeWaterProbeSnapXNorm(params: {
  target: "max" | "min";
  d1Cm: number;
  d2Cm: number;
  probeMYCm: number;
  srcSepCm: number;
  waterLambdaCm: number;
  oppositePhase: boolean;
  spanXCm: number;
}): number {
  const { target, d1Cm, d2Cm, probeMYCm, srcSepCm, waterLambdaCm, oppositePhase, spanXCm } = params;
  const signedDelta = d2Cm - d1Cm;
  const ratioSigned = signedDelta / Math.max(0.2, waterLambdaCm);
  const wantHalf = (target === "max" && oppositePhase) || (target === "min" && !oppositePhase);
  let targetRatio = wantHalf ? Math.floor(ratioSigned) + 0.5 : Math.round(ratioSigned);
  const maxAllowedRatio = (srcSepCm - 0.15) / Math.max(0.2, waterLambdaCm);
  if (Math.abs(targetRatio) > maxAllowedRatio) {
    targetRatio =
      Math.sign(targetRatio || 1) *
      (wantHalf ? Math.max(0.5, Math.floor(maxAllowedRatio) - 0.5) : Math.floor(maxAllowedRatio));
  }
  const targetDelta = targetRatio * waterLambdaCm;
  let newXCm = 0;
  if (Math.abs(targetDelta) > 1e-4) {
    const aH = Math.abs(targetDelta) * 0.5;
    const cH = srcSepCm * 0.5;
    const bH = Math.sqrt(Math.max(1e-4, cH * cH - aH * aH));
    const sgn = targetDelta > 0 ? -1 : 1;
    newXCm = sgn * aH * Math.sqrt(1 + (probeMYCm * probeMYCm) / (bH * bH));
  }
  return Math.max(0.05, Math.min(0.95, 0.5 + newXCm / spanXCm));
}

export function getWaveLegend(mode: WaveMode): { formula: string; items: LegendItem[] } {
  if (mode === "prop") {
    return {
      formula: "λ = v·T = v/f · Δφ = 2πd/λ",
      items: [
        { symbol: "λ (m)", name: "Bước sóng", role: "Quãng đường sóng truyền đi trong một chu kì T (khoảng cách 2 đỉnh sóng liên tiếp cùng pha).", colorClass: "bg-teal-600 text-white border-teal-600" },
        { symbol: "f (Hz), v", name: "Tần số nguồn & Tốc độ truyền sóng", role: "Tần số f phụ thuộc nguồn phát; tốc độ v phụ thuộc môi trường. Tăng f làm bước sóng λ thu ngắn lại.", colorClass: "bg-orange-500 text-white border-orange-500" },
        { symbol: "M, N", name: "Hai phần tử môi trường cách nhau d", role: "Các hạt dao động tại chỗ quanh VTCB với độ lệch pha Δφ = 2πd/λ (truyền năng lượng chứ không truyền vật chất).", colorClass: "bg-purple-600 text-white border-purple-600" },
        { symbol: "v, a", name: "Vận tốc & Gia tốc dao động phần tử", role: "Sóng ngang: dao động lên xuống vuông góc phương truyền; Sóng dọc: nén–dãn dọc phương truyền.", colorClass: "bg-emerald-600 text-white border-emerald-600" },
      ],
    };
  }
  if (mode === "water") {
    return {
      formula: "Cực đại: d₂ − d₁ = kλ · Cực tiểu: (k + ½)λ (cùng pha)",
      items: [
        { symbol: "S₁, S₂", name: "Hai nguồn sóng kết hợp (Cam & Xanh)", role: "Hai cần rung dao động cùng tần số, hiệu pha không đổi phát ra hai hệ sóng tròn lan tỏa trên mặt nước.", colorClass: "bg-orange-500 text-white border-orange-500" },
        { symbol: "Phao vàng", name: "Phần tử nước dao động tại chỗ", role: "Minh họa rõ phân tử nước chỉ nhấp nhô lên–xuống tại chỗ, không bị sóng cuốn đi ngang.", colorClass: "bg-amber-500 text-white border-amber-500" },
        { symbol: "Điểm M", name: "Vị trí khảo sát giao thoa (click 2D)", role: "So sánh hiệu đường đi d₂ − d₁ với bước sóng λ để xác định điểm tăng cường (cực đại) hay triệt tiêu (cực tiểu).", colorClass: "bg-blue-600 text-white border-blue-600" },
        { symbol: "Ngược pha", name: "Đảo trạng thái dao động hai nguồn", role: "Khi 2 nguồn ngược pha, điều kiện cực đại và cực tiểu đổi chỗ cho nhau (trung trực trở thành cực tiểu).", colorClass: "bg-slate-800 text-white border-slate-800" },
      ],
    };
  }
  if (mode === "young") {
    return {
      formula: "i = λD / a · Δd = d₂ − d₁ = ax / D · x_sáng = k·i · x_tối = (k + ½)·i",
      items: [
        { symbol: "F → F₁, F₂", name: "Nguồn sáng & Hai khe kết hợp", role: "Nguồn F phát sóng ánh sáng tới hai khe F₁, F₂ cách nhau khoảng a tạo ra hai nguồn sóng kết hợp cùng tần số, cùng pha.", colorClass: "bg-violet-600 text-white border-violet-600" },
        { symbol: "d₁, d₂, Δd", name: "Hai tia sáng & Hiệu đường đi tới M", role: "Hai sóng truyền dọc d₁, d₂ tới M giao thoa cùng pha (Δd = kλ → tăng cường 2A) hoặc ngược pha (Δd = (k+½)λ → triệt tiêu).", colorClass: "bg-sky-600 text-white border-sky-600" },
        { symbol: "i = λD/a", name: "Khoảng vân & Ảnh hưởng của λ, a, D", role: "Tăng bước sóng λ hoặc khoảng cách màn D làm vân giãn rộng; tăng khoảng cách hai khe a làm hệ vân khít lại.", colorClass: "bg-emerald-600 text-white border-emerald-600" },
        { symbol: "I(x) & M", name: "Đồ thị cường độ sáng & Vị trí M", role: "Cực đại sáng I = I_max tại x = k·i; cực tiểu tối I = 0 tại x = (k + 0,5)·i. Kéo điểm M trên màn để đo trực tiếp.", colorClass: "bg-amber-600 text-white border-amber-600" },
      ],
    };
  }
  return {
    formula: "2 đầu cố định: l = k·(λ/2) · 1 đầu tự do: l = (2k+1)·(λ/4)",
    items: [
      { symbol: "Nút (Đỏ)", name: "Điểm nút sóng luôn đứng yên", role: "Sóng tới và sóng phản xạ luôn ngược pha triệt tiêu nhau (biên độ = 0). Hai nút liên tiếp cách nhau λ/2.", colorClass: "bg-red-600 text-white border-red-600" },
      { symbol: "Bụng sóng", name: "Điểm dao động mạnh nhất (2A)", role: "Sóng tới và sóng phản xạ tăng cường cực đại; nằm chính giữa hai nút liên tiếp.", colorClass: "bg-blue-600 text-white border-blue-600" },
      { symbol: "l (m), f, v", name: "Chiều dài dây, Tần số & Tốc độ truyền", role: "Chỉ những tần số thỏa mãn điều kiện cộng hưởng sóng dừng mới tạo ra k bó sóng nguyên ổn định.", colorClass: "bg-orange-500 text-white border-orange-500" },
      { symbol: "Đầu dây", name: "Điều kiện biên (Cố định / Tự do)", role: "Đầu cố định luôn là Nút sóng; đầu tự do luôn là Bụng sóng.", colorClass: "bg-slate-800 text-white border-slate-800" },
    ],
  };
}
