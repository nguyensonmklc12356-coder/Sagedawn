export type Physics3DSceneType = "spring" | "wave" | "electric" | "circuit";

export interface Physics3DParams {
  scene: Physics3DSceneType;
  // Oscillator / Spring / Simple Pendulum
  springClock?: { readonly current: number };
  springMode?: "pendulum" | "horizontal" | "vertical" | "resonance" | "phase";
  k?: number;
  m?: number;
  amplitude?: number;
  phi0Deg?: number;
  damping?: boolean;
  dampingGamma?: number;
  resSubMode?: "damped" | "forced";
  driveFreq?: number;
  omega0?: number;
  resonanceAmp?: number;
  deltaL0?: number;
  pendulumLen?: number;
  pendulumAngleDeg?: number;
  gravityG?: number;
  // Wave
  waveMode?: "prop" | "water" | "young" | "standing";
  waveForm?: "transverse" | "longitudinal";
  freq?: number;
  waveSpeed?: number;
  waterLambdaCm?: number;
  srcSepCm?: number;
  oppositePhase?: boolean;
  waterProbeXNorm?: number;
  waterProbeYNorm?: number;
  lightNm?: number;
  slitAMm?: number;
  screenDM?: number;
  screenXMm?: number;
  isWhiteLight?: boolean;
  stringLenM?: number;
  fixedEnds?: 1 | 2;
  standSpeed?: number;
  standFreq?: number;
  // Electric
  elecMode?: "charges" | "uniform" | "capacitor";
  q1?: number;
  q2?: number;
  distanceCm?: number;
  eps?: number;
  plateU?: number;
  plateDCm?: number;
  particleType?: "electron" | "proton";
  v0Factor?: number;
  capU?: number;
  capBreakdown?: boolean;
  // Circuit
  circuitMode?: "micro" | "iv_curve" | "source";
  microI?: number;
  wireAreaMm2?: number;
  emf?: number;
  rInt?: number;
  rExt?: number;
  shortCircuit?: boolean;
  switchOpen?: boolean;
  loadPowerRatio?: number;
  // Playback
  running?: boolean;
  speed?: number;
  showVectors?: boolean;
}

export interface SceneController {
  update: (dt: number, params: Physics3DParams) => void;
  onContextRestored?: () => void;
}
