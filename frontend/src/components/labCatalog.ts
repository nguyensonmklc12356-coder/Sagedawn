import type { SimType, SubjectId } from "../types";

export interface SandboxLabOption {
  id: string;
  simType: SimType;
  subjectId: SubjectId;
  shortLabel: string;
  dimBadge: "2D + 3D" | "3D" | "2D";
  defaultConfig: Record<string, unknown>;
  description: string;
  lessonId?: string;
}

export const SANDBOX_LABS: SandboxLabOption[] = [
  {
    id: "osc_pendulum",
    simType: "spring_pendulum",
    subjectId: "physics",
    shortLabel: "Con lắc đơn",
    description: "Thay đổi chiều dài dây và đo chu kì dao động.",
    dimBadge: "2D + 3D",
    defaultConfig: {
      apparatus: "pendulum",
      viewFocus: "model2d",
      pendulumLen: 1.2,
      pendulumAngleDeg: 12,
      gravityG: 9.81,
      damping: false,
      speed: 1,
    },
  },
  {
    id: "osc_spring_h",
    simType: "spring_pendulum",
    subjectId: "physics",
    shortLabel: "Con lắc lò xo",
    description: "So sánh chuyển động của vật với đồ thị và đường tròn pha.",
    lessonId: "phys-11-kntt-bai-01",
    dimBadge: "2D + 3D",
    defaultConfig: {
      apparatus: "horizontal",
      viewFocus: "model2d",
      k: 50,
      m: 0.4,
      amplitude: 0.1,
      phi0Deg: 0,
      damping: false,
      speed: 1,
    },
  },
  {
    id: "wave_lab",
    simType: "wave_interference",
    subjectId: "physics",
    shortLabel: "Giao thoa sóng nước",
    description: "Di chuyển điểm đo để tìm các vị trí cực đại và cực tiểu.",
    dimBadge: "2D + 3D",
    defaultConfig: { mode: "water", srcSepCm: 10, waterLambdaCm: 2.4, oppositePhase: false },
  },
  {
    id: "wave_young_lab",
    simType: "wave_interference",
    subjectId: "physics",
    shortLabel: "Giao thoa khe Young",
    description: "Đổi bước sóng ánh sáng và đo khoảng vân trên màn.",
    dimBadge: "2D + 3D",
    defaultConfig: { mode: "young", slitAMm: 1.0, screenDM: 2.0, lightNm: 600, screenXMm: 1.2 },
  },
  {
    id: "em_wave_lab",
    simType: "em_wave",
    subjectId: "physics",
    shortLabel: "Sóng điện từ",
    description: "Xoay mô hình để quan sát hướng điện trường và từ trường.",
    dimBadge: "2D + 3D",
    defaultConfig: { viewDim: "3d", logFreq: 14.7, eAmpScale: 1.0, speed: 1.0 },
  },
  {
    id: "sound_freq_lab",
    simType: "sound_frequency",
    subjectId: "physics",
    shortLabel: "Đo tần số âm",
    description: "Đọc chu kì trên màn hình dao động kí để tính tần số âm.",
    dimBadge: "2D",
    defaultConfig: { forkFreq: 440, distanceCm: 20 },
  },
  {
    id: "sound_speed_lab",
    simType: "sound_speed",
    subjectId: "physics",
    shortLabel: "Đo tốc độ truyền âm",
    description: "Tìm hai vị trí cộng hưởng liên tiếp trong ống khí.",
    dimBadge: "2D",
    defaultConfig: { freq: 500, speedOfSound: 340, pistonMm: 170 },
  },
  {
    id: "electric_lab",
    simType: "electric_field",
    subjectId: "physics",
    shortLabel: "Điện trường và tụ điện",
    description: "Đặt các điện tích và quan sát sự thay đổi của đường sức.",
    dimBadge: "2D + 3D",
    defaultConfig: { mode: "charges", q1: 4, q2: -4, distanceCm: 14, eps: 1 },
  },
  {
    id: "circuit_lab",
    simType: "dc_circuit",
    subjectId: "physics",
    shortLabel: "Mạch điện một chiều",
    description: "Thay đổi điện trở và theo dõi cường độ dòng điện.",
    dimBadge: "2D + 3D",
    defaultConfig: { mode: "source", emf: 12, rInt: 1.5, rExt: 4.5, loadType: "resistor" },
  },
  {
    id: "projectile_lab",
    simType: "projectile_drag",
    subjectId: "physics",
    shortLabel: "Chuyển động ném xiên",
    description: "So sánh hai quỹ đạo khi có và khi bỏ qua lực cản.",
    dimBadge: "2D",
    defaultConfig: { v0: 28, angle: 45, h0: 2, planet: "earth", airDrag: true },
  },
  {
    id: "geo_3d",
    simType: "geometry_3d",
    subjectId: "math",
    shortLabel: "Hình học không gian",
    description: "Xoay hình chóp và quan sát thiết diện từ nhiều góc.",
    lessonId: "math-11-geometry-3d",
    dimBadge: "3D",
    defaultConfig: {},
  },
  {
    id: "cubic_func",
    simType: "cubic_func",
    subjectId: "math",
    shortLabel: "Hàm số và tiếp tuyến",
    description: "Kéo tiếp điểm trên đồ thị và quan sát hệ số góc.",
    dimBadge: "2D",
    defaultConfig: { a: 1, b: 0, c: -3, d: 1, x0: 1.2 },
  },
  {
    id: "titration",
    simType: "acid_base_titration",
    subjectId: "chemistry",
    shortLabel: "Chuẩn độ axit – bazơ",
    description: "Nhỏ từng giọt dung dịch và theo dõi màu của chất chỉ thị.",
    dimBadge: "2D",
    defaultConfig: { acidConc: 0.1, acidVol: 25, baseConc: 0.1, indicator: "phenolphthalein" },
  },
];

const SPRING_APPARATUS_MODES = new Set([
  "vertical",
  "resonance",
  "forced",
  "horizontal",
  "phase",
]);

export function resolveInitialLab(simType?: SimType, preset?: Record<string, unknown> | null): SandboxLabOption {
  if (!simType || simType === "none") return SANDBOX_LABS[0];
  if (simType === "wave_interference" && preset?.mode === "young") {
    return SANDBOX_LABS.find((l) => l.id === "wave_young_lab") || SANDBOX_LABS[0];
  }
  if (simType === "spring_pendulum") {
    const apparatus = typeof preset?.apparatus === "string" ? preset.apparatus : undefined;
    const mode = typeof preset?.mode === "string" ? preset.mode : undefined;
    if (apparatus === "pendulum" || mode === "pendulum") {
      return SANDBOX_LABS.find((l) => l.id === "osc_pendulum") || SANDBOX_LABS[0];
    }
    if (
      (apparatus && SPRING_APPARATUS_MODES.has(apparatus)) ||
      (mode && SPRING_APPARATUS_MODES.has(mode))
    ) {
      return SANDBOX_LABS.find((l) => l.id === "osc_spring_h") || SANDBOX_LABS[0];
    }
  }
  return SANDBOX_LABS.find((l) => l.simType === simType) || SANDBOX_LABS[0];
}

