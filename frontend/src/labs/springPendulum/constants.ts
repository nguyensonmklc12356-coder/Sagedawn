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

