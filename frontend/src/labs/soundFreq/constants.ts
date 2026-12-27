import type { LegendItem } from "../SimulationLegend";

export interface SoundFrequencyLabProps {
  initialConfig: Record<string, unknown>;
  externalParams: Record<string, unknown> | null;
  syncSeq: number;
  onParamsChange?: (params: Record<string, unknown>) => void;
}

export interface HammerPose {
  x: number;
  y: number;
  angle: number;
  ringR: number;
  ringOp: number;
}

export interface DistortionState {
  seed1: number;
  seed2: number;
  seed3: number;
  noiseBuffer: number[];
}

export interface SoundTableStats {
  recordedCount: number;
  avgTStr: string;
  deltaTDetail: string;
  finalTStr: string;
  avgFStr: string;
  deltaFDetail: string;
  finalFStr: string;
  conclusionText: string;
}

export const VOLTS_DIV_STEPS = [20, 50, 100, 200, 500, 1000]; // mV/div
export const TIME_DIV_STEPS = [200, 500, 1000, 2000, 5000, 10000, 20000]; // us/div

export const SAMPLE_PRESETS = [
  { value: "440", label: "Âm thoa chuẩn A4: f = 440 Hz (T ≈ 2,273 ms)" },
  { value: "500", label: "Âm thoa PTN: f = 500 Hz (T = 2,000 ms - 4 ô ở 500µs)" },
  { value: "250", label: "Mẫu tham khảo: f = 250 Hz (T = 4,000 ms)" },
  { value: "512", label: "Âm thoa chuẩn C5: f = 512 Hz (T ≈ 1,953 ms)" },
  { value: "235", label: "Dây đàn Guitar số 2 (lệch): f = 235 Hz (T ≈ 4,255 ms)" },
  { value: "50", label: "Mẫu Bảng 10.1 trang 43: f = 50 Hz (T = 0,020 s)" },
  { value: "mic", label: "🎙️ Thu âm trực tiếp từ Micro thiết bị của bạn" },
];

export const INITIAL_HAMMER_POSE: HammerPose = {
  x: 194,
  y: 314,
  angle: -8,
  ringR: 10,
  ringOp: 0,
};

export function resolveInitFreq(cfg: Record<string, unknown>): number {
  const raw = cfg.forkFreq ?? cfg.standFreq ?? 440;
  const n = Number(raw);
  return Number.isFinite(n) && n > 0 ? n : 440;
}

export function formatTimeDivOSD(us: number): string {
  if (us < 1000) return `${us}us`;
  return `${(us / 1000).toFixed(1).replace(".0", "")}ms`;
}

export function getDefaultTimeDivForFreq(freq: number): number {
  if (freq <= 65) return 4; // 5000 us = 5 ms/div
  if (freq <= 280) return 2; // 1000 us = 1 ms/div
  return 1; // 500 us/div
}

export function createNoiseBuffer(seed1: number): number[] {
  const arr: number[] = [];
  for (let i = 0; i < 320; i++) {
    arr.push((Math.random() - 0.5) * 1.8 + 0.45 * Math.sin(i * 0.9 + seed1));
  }
  return arr;
}

export function createInitialDistortionState(): DistortionState {
  return {
    seed1: 0.73,
    seed2: 1.91,
    seed3: 3.17,
    noiseBuffer: Array.from(
      { length: 320 },
      (_, i) => Math.sin(i * 1.7) * 0.4 + Math.cos(i * 3.1) * 0.4 + Math.sin(i * 7.3) * 0.2
    ),
  };
}

export function computeTableStats(
  trialsT: [string, string, string],
  trialsF: [string, string, string],
  forkFreq: number
): SoundTableStats {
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
}

export const SOUND_LEGEND: LegendItem[] = [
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
