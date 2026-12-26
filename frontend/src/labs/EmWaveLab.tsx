import React, { useEffect, useMemo, useRef, useState } from "react";
import * as THREE from "three";
import { OrbitControls } from "three/examples/jsm/controls/OrbitControls.js";
import { AlertTriangle, Box, Layers, Pause, Play, Radio, RotateCcw } from "lucide-react";
import { syncCanvasSize, useContainerSize } from "./canvasUtils";
import { MobileLabShell } from "./MobileLabShell";
import { LegendItem, SimulationLegend } from "./SimulationLegend";
import {
  attachWebGLContextListeners,
  clearSceneObjects,
  disposeThreeScene,
} from "./threeCleanup";

interface EmWaveLabProps {
  initialConfig: Record<string, unknown>;
  externalParams: Record<string, unknown> | null;
  syncSeq: number;
  onParamsChange?: (params: Record<string, unknown>) => void;
}

interface EmBand {
  id: string;
  name: string;
  shortName: string;
  minLogF: number;
  maxLogF: number;
  defaultLogF: number;
  lambdaText: string;
  freqText: string;
  color: string;
  bgClass: string;
  sourceAndApp: string;
}

const SPEED_OF_LIGHT = 3e8;

const EM_BANDS: EmBand[] = [
  {
    id: "radio",
    name: "Sóng vô tuyến",
    shortName: "Vô tuyến",
    minLogF: 4,
    maxLogF: 8.9,
    defaultLogF: 8.0, // 100 MHz -> 3 m
    lambdaText: "10⁻³ m – 10⁵ m",
    freqText: "3·10³ – 3·10¹¹ Hz",
    color: "#0EA5E9",
    bgClass: "bg-sky-500",
    sourceAndApp: "Mạch dao động điện từ / ăng-ten. Dùng trong phát thanh FM/AM, truyền hình, Wi-Fi, radar.",
  },
  {
    id: "microwave",
    name: "Sóng vi ba",
    shortName: "Vi ba",
    minLogF: 8.9,
    maxLogF: 11.48,
    defaultLogF: 9.39, // 2.45 GHz -> 12.2 cm
    lambdaText: "10⁻³ m – 0,3 m",
    freqText: "10⁹ – 3·10¹¹ Hz",
    color: "#06B6D4",
    bgClass: "bg-cyan-500",
    sourceAndApp: "Đèn Magnetron, mạch cao tần. Dùng trong lò vi sóng, thông tin vệ tinh, mạng 5G.",
  },
  {
    id: "infrared",
    name: "Tia hồng ngoại (IR)",
    shortName: "Hồng ngoại",
    minLogF: 11.48,
    maxLogF: 14.59,
    defaultLogF: 13.48, // 3e13 Hz -> 10 um
    lambdaText: "760 nm – 10⁻³ m",
    freqText: "3·10¹¹ – 3,95·10¹⁴ Hz",
    color: "#EF4444",
    bgClass: "bg-red-500",
    sourceAndApp: "Mọi vật có nhiệt độ T > 0 K, đèn hồng ngoại. Tác dụng nhiệt, sấy khô, điều khiển từ xa, camera đêm.",
  },
  {
    id: "visible",
    name: "Ánh sáng nhìn thấy",
    shortName: "Nhìn thấy",
    minLogF: 14.59,
    maxLogF: 14.9,
    defaultLogF: 14.7, // 5e14 Hz -> 600 nm
    lambdaText: "380 nm – 760 nm",
    freqText: "3,95·10¹⁴ – 7,89·10¹⁴ Hz",
    color: "#F59E0B",
    bgClass: "bg-amber-500",
    sourceAndApp: "Mặt Trời, đèn LED, tia laser. Kích thích thị giác (Đỏ → Tím), quang hợp, truyền tin cáp quang.",
  },
  {
    id: "uv",
    name: "Tia tử ngoại (UV)",
    shortName: "Tử ngoại",
    minLogF: 14.9,
    maxLogF: 16.48,
    defaultLogF: 15.18, // 1.5e15 Hz -> 200 nm
    lambdaText: "10 nm – 380 nm",
    freqText: "7,89·10¹⁴ – 3·10¹⁶ Hz",
    color: "#8B5CF6",
    bgClass: "bg-violet-500",
    sourceAndApp: "Vật nóng trên 2000 °C, hồ quang điện, đèn thuỷ ngân. Diệt khuẩn y tế, dò vết nứt bề mặt, tổng hợp vitamin D.",
  },
  {
    id: "xray",
    name: "Tia X (Röntgen)",
    shortName: "Tia X",
    minLogF: 16.48,
    maxLogF: 19.48,
    defaultLogF: 18.48, // 3e18 Hz -> 0.1 nm
    lambdaText: "10⁻¹¹ m – 10⁻⁸ m",
    freqText: "3·10¹⁶ – 3·10¹⁹ Hz",
    color: "#EC4899",
    bgClass: "bg-pink-500",
    sourceAndApp: "Ống tia X (chùm electron tốc độ cao đập vào đối catôt kim loại nặng). Chụp X-quang, soi hành lí.",
  },
  {
    id: "gamma",
    name: "Tia Gamma (γ)",
    shortName: "Gamma (γ)",
    minLogF: 19.48,
    maxLogF: 21.0,
    defaultLogF: 20.48, // 3e20 Hz -> 1e-12 m
    lambdaText: "< 10⁻¹¹ m",
    freqText: "> 3·10¹⁹ Hz",
    color: "#6366F1",
    bgClass: "bg-indigo-600",
    sourceAndApp: "Phân rã phóng xạ và phản ứng hạt nhân. Đâm xuyên cực mạnh: xạ trị ung thư, tiệt trùng thực phẩm.",
  },
];

function formatSci(val: number, unit: string): string {
  if (!Number.isFinite(val) || val <= 0) return `0 ${unit}`;
  if (val >= 0.01 && val < 1000) {
    return `${val.toFixed(val >= 10 ? 1 : 2).replace(".", ",")} ${unit}`;
  }
  const exp = Math.floor(Math.log10(val));
  const mant = val / Math.pow(10, exp);
  const supMap: Record<string, string> = {
    "-": "⁻", "0": "⁰", "1": "¹", "2": "²", "3": "³", "4": "⁴",
    "5": "⁵", "6": "⁶", "7": "⁷", "8": "⁸", "9": "⁹",
  };
  const sup = String(exp).split("").map((c) => supMap[c] || c).join("");
  return `${mant.toFixed(2).replace(".", ",")}·10${sup} ${unit}`;
}

function formatWavelengthFriendly(lambdaM: number): string {
  if (lambdaM >= 0.01) return `${formatSci(lambdaM, "m")}`;
  if (lambdaM >= 1e-3) return `${(lambdaM * 1000).toFixed(2).replace(".", ",")} mm`;
  if (lambdaM >= 1e-6) return `${(lambdaM * 1e6).toFixed(2).replace(".", ",")} μm`;
  if (lambdaM >= 1e-9) return `${(lambdaM * 1e9).toFixed(1).replace(".", ",")} nm`;
  return formatSci(lambdaM, "m");
}

function bandForLogF(logF: number): EmBand {
  return (
    EM_BANDS.find((b) => logF >= b.minLogF && logF < b.maxLogF) ||
    EM_BANDS[EM_BANDS.length - 1]
  );
}

export const EmWaveLab: React.FC<EmWaveLabProps> = ({
  initialConfig,
  externalParams,
  syncSeq,
  onParamsChange,
}) => {
  const resolveLogF = (cfg: Record<string, unknown>): number => {
    if (typeof cfg.logFreq === "number" && Number.isFinite(cfg.logFreq)) {
      return Math.min(21, Math.max(4, cfg.logFreq));
    }
    if (typeof cfg.freqHz === "number" && cfg.freqHz > 0) {
      return Math.min(21, Math.max(4, Math.log10(cfg.freqHz)));
    }
    if (typeof cfg.lambdaM === "number" && cfg.lambdaM > 0) {
      return Math.min(21, Math.max(4, Math.log10(SPEED_OF_LIGHT / cfg.lambdaM)));
    }
    if (typeof cfg.freq === "number" && cfg.freq > 0) {
      return Math.min(21, Math.max(4, Math.log10(cfg.freq)));
    }
    return 14.7;
  };

  const [viewDim, setViewDim] = useState<"3d" | "2d">(
    initialConfig.viewDim === "2d" ? "2d" : "3d"
  );
  const [logFreq, setLogFreq] = useState<number>(() => resolveLogF(initialConfig));
  const [eAmpScale, setEAmpScale] = useState<number>(Number(initialConfig.eAmpScale ?? 1.0));
  const [simSpeed, setSimSpeed] = useState<number>(Number(initialConfig.speed ?? 1.0));
  const [playing, setPlaying] = useState<boolean>(true);
  const [probeXNorm, setProbeXNorm] = useState<number>(0.35);
  const [webglError, setWebglError] = useState<"unavailable" | "lost" | null>(null);

  const stageWrapRef = useRef<HTMLDivElement | null>(null);
  const threeHostRef = useRef<HTMLDivElement | null>(null);
  const canvas2DRef = useRef<HTMLCanvasElement | null>(null);
  const cameraRef = useRef<THREE.PerspectiveCamera | null>(null);
  const controlsRef = useRef<OrbitControls | null>(null);
  const stageSize = useContainerSize(stageWrapRef);

  const stateRef = useRef({
    logFreq,
    eAmpScale,
    simSpeed,
    playing,
    probeXNorm,
    phase: 0,
  });

  useEffect(() => {
    stateRef.current.logFreq = logFreq;
    stateRef.current.eAmpScale = eAmpScale;
    stateRef.current.simSpeed = simSpeed;
    stateRef.current.playing = playing;
    stateRef.current.probeXNorm = probeXNorm;
  }, [logFreq, eAmpScale, simSpeed, playing, probeXNorm]);

  useEffect(() => {
    setLogFreq(resolveLogF(initialConfig));
    if (initialConfig.viewDim === "2d" || initialConfig.viewDim === "3d") {
      setViewDim(initialConfig.viewDim);
    }
  }, [initialConfig]);

  useEffect(() => {
    if (syncSeq > 0 && externalParams) {
      setLogFreq(resolveLogF(externalParams));
      if (externalParams.viewDim === "2d" || externalParams.viewDim === "3d") {
        setViewDim(externalParams.viewDim);
      }
      if (externalParams.eAmpScale !== undefined) {
        setEAmpScale(Number(externalParams.eAmpScale));
      }
    }
  }, [syncSeq, externalParams]);

  const freqHz = useMemo(() => Math.pow(10, logFreq), [logFreq]);
  const lambdaM = useMemo(() => SPEED_OF_LIGHT / freqHz, [freqHz]);
  const periodS = useMemo(() => 1 / freqHz, [freqHz]);
  const currentBand = useMemo(() => bandForLogF(logFreq), [logFreq]);

  useEffect(() => {
    onParamsChange?.({
      logFreq: Number(logFreq.toFixed(2)),
      freqHz,
      lambdaM,
      eAmpScale,
      viewDim,
    });
  }, [logFreq, freqHz, lambdaM, eAmpScale, viewDim, onParamsChange]);

  // 3D Three.js Stage (E ⊥ B ⊥ v in phase)
  useEffect(() => {
    if (viewDim !== "3d") {
      setWebglError(null);
      return;
    }
    const host = threeHostRef.current;
    if (!host) return;

    const width = Math.max(320, host.clientWidth || 720);
    const height = Math.max(280, host.clientHeight || 420);

    const scene = new THREE.Scene();
    scene.background = new THREE.Color("#07101F");
    scene.fog = new THREE.Fog("#07101F", 16, 36);

    const camera = new THREE.PerspectiveCamera(44, width / height, 0.1, 100);
    camera.position.set(4.8, 3.6, 8.6);
    cameraRef.current = camera;

    let renderer: THREE.WebGLRenderer;
    try {
      renderer = new THREE.WebGLRenderer({ antialias: true, powerPreference: "high-performance" });
    } catch {
      cameraRef.current = null;
      controlsRef.current = null;
      setWebglError("unavailable");
      return;
    }
    setWebglError(null);
    renderer.setSize(width, height);
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 1.5));
    host.innerHTML = "";
    host.appendChild(renderer.domElement);

    const controls = new OrbitControls(camera, renderer.domElement);
    controls.enableDamping = true;
    controls.dampingFactor = 0.07;
    controls.enablePan = true;
    controls.enableZoom = true;
    controls.touches = { ONE: THREE.TOUCH.ROTATE, TWO: THREE.TOUCH.DOLLY_PAN };
    controls.target.set(0, 0, 0);
    controls.minDistance = 4;
    controls.maxDistance = 20;
    controlsRef.current = controls;

    clearSceneObjects(scene);

    scene.add(new THREE.AmbientLight(0xffffff, 0.85));
    const dirLight = new THREE.DirectionalLight(0xffffff, 0.9);
    dirLight.position.set(6, 10, 7);
    scene.add(dirLight);

    // Subtle floor grid below the propagation axis
    const grid = new THREE.GridHelper(16, 16, 0x1e3a5f, 0x102138);
    grid.position.y = -2.2;
    scene.add(grid);

    // Main axes: X (v), Y (E), Z (B)
    const xLen = 11.4;
    const axisXMat = new THREE.LineBasicMaterial({ color: 0xfacc15 });
    const axisXGeo = new THREE.BufferGeometry().setFromPoints([
      new THREE.Vector3(-xLen / 2 - 0.5, 0, 0),
      new THREE.Vector3(xLen / 2 + 0.8, 0, 0),
    ]);
    scene.add(new THREE.Line(axisXGeo, axisXMat));

    // Propagation cone tip at +X
    const vCone = new THREE.Mesh(
      new THREE.ConeGeometry(0.16, 0.45, 16),
      new THREE.MeshBasicMaterial({ color: 0xfacc15 })
    );
    vCone.rotation.z = -Math.PI / 2;
    vCone.position.set(xLen / 2 + 0.9, 0, 0);
    scene.add(vCone);

    // Origin Y (E) & Z (B) reference axes
    const originX = -xLen / 2 - 0.35;
    scene.add(
      new THREE.Line(
        new THREE.BufferGeometry().setFromPoints([
          new THREE.Vector3(originX, -2.0, 0),
          new THREE.Vector3(originX, 2.0, 0),
        ]),
        new THREE.LineBasicMaterial({ color: 0xf97316, transparent: true, opacity: 0.75 })
      )
    );
    scene.add(
      new THREE.Line(
        new THREE.BufferGeometry().setFromPoints([
          new THREE.Vector3(originX, 0, -2.0),
          new THREE.Vector3(originX, 0, 2.0),
        ]),
        new THREE.LineBasicMaterial({ color: 0x38bdf8, transparent: true, opacity: 0.75 })
      )
    );

    // Wave envelope curves (high resolution)
    const curveCount = 160;
    const eCurvePositions = new Float32Array(curveCount * 3);
    const bCurvePositions = new Float32Array(curveCount * 3);
    const eCurveGeo = new THREE.BufferGeometry();
    eCurveGeo.setAttribute("position", new THREE.BufferAttribute(eCurvePositions, 3));
    const bCurveGeo = new THREE.BufferGeometry();
    bCurveGeo.setAttribute("position", new THREE.BufferAttribute(bCurvePositions, 3));

    const eLine = new THREE.Line(eCurveGeo, new THREE.LineBasicMaterial({ color: 0xfb923c, linewidth: 2 }));
    const bLine = new THREE.Line(bCurveGeo, new THREE.LineBasicMaterial({ color: 0x38bdf8, linewidth: 2 }));
    scene.add(eLine);
    scene.add(bLine);

    // Vector needles (vertical E along Y, horizontal B along Z)
    const vecCount = 34;
    const eArrows: THREE.ArrowHelper[] = [];
    const bArrows: THREE.ArrowHelper[] = [];
    for (let i = 0; i < vecCount; i++) {
      const eArrow = new THREE.ArrowHelper(
        new THREE.Vector3(0, 1, 0),
        new THREE.Vector3(0, 0, 0),
        1,
        0xf97316,
        0.16,
        0.09
      );
      const bArrow = new THREE.ArrowHelper(
        new THREE.Vector3(0, 0, 1),
        new THREE.Vector3(0, 0, 0),
        1,
        0x38bdf8,
        0.16,
        0.09
      );
      scene.add(eArrow);
      scene.add(bArrow);
      eArrows.push(eArrow);
      bArrows.push(bArrow);
    }

    // Highlighted Phase Probe ring & glowing E, B vectors at probeX
    const probeRing = new THREE.Mesh(
      new THREE.TorusGeometry(0.14, 0.03, 12, 24),
      new THREE.MeshBasicMaterial({ color: 0xfacc15 })
    );
    probeRing.rotation.y = Math.PI / 2;
    scene.add(probeRing);

    const probeE = new THREE.ArrowHelper(
      new THREE.Vector3(0, 1, 0),
      new THREE.Vector3(0, 0, 0),
      1,
      0xfef08a,
      0.24,
      0.14
    );
    const probeB = new THREE.ArrowHelper(
      new THREE.Vector3(0, 0, 1),
      new THREE.Vector3(0, 0, 0),
      1,
      0xa5f3fc,
      0.24,
      0.14
    );
    scene.add(probeE);
    scene.add(probeB);

    const handleResize = () => {
      if (!host) return;
      const w = Math.max(320, host.clientWidth);
      const h = Math.max(280, host.clientHeight);
      camera.aspect = w / h;
      camera.updateProjectionMatrix();
      renderer.setSize(w, h);
    };
    const resizeObs = typeof ResizeObserver !== "undefined" ? new ResizeObserver(handleResize) : null;
    if (resizeObs) {
      resizeObs.observe(host);
    } else {
      window.addEventListener("resize", handleResize);
    }

    const _dirUp = new THREE.Vector3(0, 1, 0);
    const _dirDown = new THREE.Vector3(0, -1, 0);
    const _dirFwdZ = new THREE.Vector3(0, 0, 1);
    const _dirBackZ = new THREE.Vector3(0, 0, -1);

    let animId = 0;
    let isInView = true;
    let isContextLost = false;
    let lastNow = performance.now();

    const stopLoop = () => {
      if (animId !== 0) {
        cancelAnimationFrame(animId);
        animId = 0;
      }
    };

    const animate = (now: number) => {
      if (isContextLost) {
        animId = 0;
        return;
      }
      const dt = Math.min(0.05, Math.max(0.001, (now - lastNow) / 1000));
      lastNow = now;
      const s = stateRef.current;

      // Visual wavenumber mapped smoothly from logFreq (from 1.4 cycles at radio -> 4.6 cycles at gamma)
      const visualCycles = 1.4 + ((s.logFreq - 4) / 17) * 3.2;
      const waveK = (Math.PI * 2 * visualCycles) / xLen;
      const visualOmega = (2.6 + ((s.logFreq - 4) / 17) * 3.2) * s.simSpeed;

      if (s.playing) {
        s.phase += dt * visualOmega;
      }

      const amp = 1.55 * s.eAmpScale;
      const eArr = eCurveGeo.attributes.position as THREE.BufferAttribute;
      const bArr = bCurveGeo.attributes.position as THREE.BufferAttribute;

      for (let i = 0; i < curveCount; i++) {
        const u = i / (curveCount - 1);
        const x = -xLen / 2 + u * xLen;
        const val = amp * Math.cos(waveK * (x + xLen / 2) - s.phase);
        eArr.setXYZ(i, x, val, 0);
        bArr.setXYZ(i, x, 0, val);
      }
      eArr.needsUpdate = true;
      bArr.needsUpdate = true;

      for (let i = 0; i < vecCount; i++) {
        const u = i / (vecCount - 1);
        const x = -xLen / 2 + u * xLen;
        const val = amp * Math.cos(waveK * (x + xLen / 2) - s.phase);
        const mag = Math.abs(val);

        const ea = eArrows[i];
        const ba = bArrows[i];
        if (mag < 0.04) {
          ea.visible = false;
          ba.visible = false;
        } else {
          ea.visible = true;
          ba.visible = true;
          ea.position.set(x, 0, 0);
          ea.setDirection(val >= 0 ? _dirUp : _dirDown);
          ea.setLength(mag, Math.min(0.18, mag * 0.35), Math.min(0.09, mag * 0.2));

          ba.position.set(x, 0, 0);
          ba.setDirection(val >= 0 ? _dirFwdZ : _dirBackZ);
          ba.setLength(mag, Math.min(0.18, mag * 0.35), Math.min(0.09, mag * 0.2));
        }
      }

      // Probe marker
      const px = -xLen / 2 + s.probeXNorm * xLen;
      const pVal = amp * Math.cos(waveK * (px + xLen / 2) - s.phase);
      probeRing.position.set(px, 0, 0);
      const pMag = Math.abs(pVal);
      if (pMag < 0.05) {
        probeE.visible = false;
        probeB.visible = false;
      } else {
        probeE.visible = true;
        probeB.visible = true;
        probeE.position.set(px, 0, 0);
        probeE.setDirection(pVal >= 0 ? _dirUp : _dirDown);
        probeE.setLength(pMag, 0.22, 0.12);
        probeB.position.set(px, 0, 0);
        probeB.setDirection(pVal >= 0 ? _dirFwdZ : _dirBackZ);
        probeB.setLength(pMag, 0.22, 0.12);
      }

      controls.update();
      renderer.render(scene, camera);
      if (!isContextLost && isInView && !document.hidden) {
        animId = requestAnimationFrame(animate);
      } else {
        animId = 0;
      }
    };

    const resume = () => {
      if (animId === 0 && !isContextLost && isInView && !document.hidden) {
        lastNow = performance.now();
        animId = requestAnimationFrame(animate);
      }
    };

    const detachContextListeners = attachWebGLContextListeners(renderer.domElement, {
      onLost: () => {
        isContextLost = true;
        stopLoop();
        setWebglError("lost");
      },
      onRestored: () => {
        isContextLost = false;
        setWebglError(null);
        resume();
      },
    });

    const io =
      typeof IntersectionObserver !== "undefined"
        ? new IntersectionObserver(
            (entries) => {
              isInView = entries.some((e) => e.isIntersecting);
              if (isInView) resume();
            },
            { threshold: 0.05 }
          )
        : null;
    if (io) io.observe(host);

    const onVis = () => {
      if (!document.hidden) resume();
    };
    document.addEventListener("visibilitychange", onVis);

    animId = requestAnimationFrame(animate);
    return () => {
      stopLoop();
      detachContextListeners();
      io?.disconnect();
      document.removeEventListener("visibilitychange", onVis);
      if (resizeObs) {
        resizeObs.disconnect();
      } else {
        window.removeEventListener("resize", handleResize);
      }
      cameraRef.current = null;
      controlsRef.current = null;
      disposeThreeScene(scene, renderer, controls, { forceContextLoss: true, container: host });
    };
  }, [viewDim]);

  // 2D Cross-section + Phase-locked curves
  useEffect(() => {
    if (viewDim !== "2d") return;
    const canvas = canvas2DRef.current;
    if (!canvas) return;
    const ctx = syncCanvasSize(canvas, stageSize.width, stageSize.height);
    if (!ctx) return;

    let animId = 0;
    let lastNow = performance.now();

    const drawArrow = (x1: number, y1: number, x2: number, y2: number, color: string, lw = 2) => {
      const ang = Math.atan2(y2 - y1, x2 - x1);
      ctx.strokeStyle = color;
      ctx.fillStyle = color;
      ctx.lineWidth = lw;
      ctx.beginPath();
      ctx.moveTo(x1, y1);
      ctx.lineTo(x2, y2);
      ctx.stroke();
      ctx.beginPath();
      ctx.moveTo(x2, y2);
      ctx.lineTo(x2 - 7 * Math.cos(ang - Math.PI / 6), y2 - 7 * Math.sin(ang - Math.PI / 6));
      ctx.lineTo(x2 - 7 * Math.cos(ang + Math.PI / 6), y2 - 7 * Math.sin(ang + Math.PI / 6));
      ctx.closePath();
      ctx.fill();
    };

    const render = (now: number) => {
      const dt = Math.min(0.05, Math.max(0.001, (now - lastNow) / 1000));
      lastNow = now;
      const w = stageSize.width;
      const h = stageSize.height;
      syncCanvasSize(canvas, w, h);

      const s = stateRef.current;
      const visualCycles = 1.4 + ((s.logFreq - 4) / 17) * 3.2;
      const visualOmega = (2.6 + ((s.logFreq - 4) / 17) * 3.2) * s.simSpeed;
      if (s.playing) {
        s.phase += dt * visualOmega;
      }

      ctx.fillStyle = "#08101F";
      ctx.fillRect(0, 0, w, h);

      const splitX = Math.max(300, w * 0.68);
      const axisL = 46;
      const axisR = splitX - 24;
      const axisW = axisR - axisL;
      const midE = h * 0.3;
      const midB = h * 0.72;
      const ampPx = Math.min(72, h * 0.17) * s.eAmpScale;
      const waveK = (Math.PI * 2 * visualCycles) / axisW;

      // Top lane: E(x,t) along vertical axis Oy
      ctx.fillStyle = "#94A3B8";
      ctx.font = "bold 11px 'Inter', sans-serif";
      ctx.fillText("Mặt phẳng dao động Điện trường E (trục Oy) — cùng pha với B", axisL, 24);
      drawArrow(axisL, midE, axisR + 12, midE, "#FACC15", 1.5);

      ctx.strokeStyle = "#F97316";
      ctx.lineWidth = 2.6;
      ctx.beginPath();
      for (let i = 0; i <= 160; i++) {
        const dx = (i / 160) * axisW;
        const y = midE - ampPx * Math.cos(waveK * dx - s.phase);
        if (i === 0) ctx.moveTo(axisL + dx, y);
        else ctx.lineTo(axisL + dx, y);
      }
      ctx.stroke();

      for (let i = 0; i <= 20; i++) {
        const dx = (i / 20) * axisW;
        const dy = ampPx * Math.cos(waveK * dx - s.phase);
        if (Math.abs(dy) > 6) {
          drawArrow(axisL + dx, midE, axisL + dx, midE - dy, "rgba(249,115,22,0.85)", 1.6);
        }
      }

      // Bottom lane: B(x,t) along Oz (displayed on perpendicular plane)
      ctx.fillStyle = "#94A3B8";
      ctx.fillText("Mặt phẳng dao động Từ trường B (trục Oz ⊥ Oy) — đạt cực đại & triệt tiêu CÙNG LÚC với E", axisL, h * 0.52);
      drawArrow(axisL, midB, axisR + 12, midB, "#FACC15", 1.5);

      ctx.strokeStyle = "#38BDF8";
      ctx.lineWidth = 2.6;
      ctx.beginPath();
      for (let i = 0; i <= 160; i++) {
        const dx = (i / 160) * axisW;
        const y = midB - ampPx * Math.cos(waveK * dx - s.phase);
        if (i === 0) ctx.moveTo(axisL + dx, y);
        else ctx.lineTo(axisL + dx, y);
      }
      ctx.stroke();

      for (let i = 0; i <= 20; i++) {
        const dx = (i / 20) * axisW;
        const dy = ampPx * Math.cos(waveK * dx - s.phase);
        if (Math.abs(dy) > 6) {
          drawArrow(axisL + dx, midB, axisL + dx, midB - dy, "rgba(56,189,248,0.85)", 1.6);
        }
      }

      // Probe vertical sync line
      const px = axisL + s.probeXNorm * axisW;
      const pCos = Math.cos(waveK * (s.probeXNorm * axisW) - s.phase);
      ctx.setLineDash([5, 4]);
      ctx.strokeStyle = "#FACC15";
      ctx.lineWidth = 1.4;
      ctx.beginPath();
      ctx.moveTo(px, 34);
      ctx.lineTo(px, h - 22);
      ctx.stroke();
      ctx.setLineDash([]);

      // Right card: Tam diện thuận cross-section looking along v
      const cx = splitX + (w - splitX) / 2;
      const cy = h * 0.5;
      const rad = Math.min(82, (w - splitX) * 0.34);

      ctx.fillStyle = "#0F172A";
      ctx.strokeStyle = "#1E293B";
      ctx.lineWidth = 1.5;
      ctx.beginPath();
      ctx.roundRect(splitX + 8, 20, w - splitX - 24, h - 40, 14);
      ctx.fill();
      ctx.stroke();

      ctx.fillStyle = "#E2E8F0";
      ctx.font = "bold 11px 'Inter', sans-serif";
      ctx.textAlign = "center";
      ctx.fillText("Mặt cắt vuông góc tia truyền v", cx, 46);
      ctx.fillStyle = "#94A3B8";
      ctx.font = "10px 'JetBrains Mono', monospace";
      ctx.fillText("(v hướng ra ngoài màn hình ⊙)", cx, 62);

      // Axes Y & Z
      drawArrow(cx, cy + rad, cx, cy - rad, "#475569", 1.2);
      drawArrow(cx - rad, cy, cx + rad, cy, "#475569", 1.2);

      // Instantaneous E (vertical) and B (horizontal) vectors at probe
      const vecLen = pCos * (rad * 0.8);
      if (Math.abs(vecLen) > 4) {
        drawArrow(cx, cy, cx, cy - vecLen, "#F97316", 3);
        drawArrow(cx, cy, cx + vecLen, cy, "#38BDF8", 3);
      }
      ctx.fillStyle = "#FACC15";
      ctx.beginPath();
      ctx.arc(cx, cy, 5, 0, Math.PI * 2);
      ctx.fill();

      ctx.fillStyle = "#FB923C";
      ctx.font = "bold 11px 'JetBrains Mono', monospace";
      ctx.fillText("E (Oy)", cx + 28, cy - rad + 12);
      ctx.fillStyle = "#38BDF8";
      ctx.fillText("B (Oz)", cx + rad - 16, cy - 10);
      ctx.fillStyle = "#E2E8F0";
      ctx.fillText(`cos(φ) = ${pCos.toFixed(2)}`, cx, h - 42);
      ctx.textAlign = "left";

      animId = requestAnimationFrame(render);
    };

    animId = requestAnimationFrame(render);
    return () => cancelAnimationFrame(animId);
  }, [viewDim, stageSize.width, stageSize.height]);

  const setCameraPreset = (preset: "iso" | "side") => {
    if (!cameraRef.current || !controlsRef.current) return;
    if (preset === "iso") {
      cameraRef.current.position.set(4.8, 3.6, 8.6);
    } else {
      cameraRef.current.position.set(0.2, 2.2, 10.6);
    }
    controlsRef.current.target.set(0, 0, 0);
    controlsRef.current.update();
  };

  const legendItems: LegendItem[] = [
    {
      symbol: "E (Cam)",
      name: "Vectơ cường độ điện trường E",
      role: "Dao động điều hoà dọc phương thẳng đứng Oy, vuông góc với phương truyền sóng và luôn đồng pha với B.",
      colorClass: "bg-orange-500 text-white border-orange-500",
    },
    {
      symbol: "B (Xanh)",
      name: "Vectơ cảm ứng từ B",
      role: "Dao động điều hoà dọc phương ngang Oz (E ⊥ B), đạt cực đại và bằng 0 cùng thời điểm với E.",
      colorClass: "bg-sky-500 text-white border-sky-500",
    },
    {
      symbol: "v = c (Vàng)",
      name: "Chiều truyền sóng điện từ",
      role: "Vuông góc với cả E và B tạo thành tam diện thuận. Trong chân không, mọi sóng ĐT truyền với c = 3·10⁸ m/s.",
      colorClass: "bg-amber-400 text-slate-950 border-amber-400",
    },
    {
      symbol: "λ = c/f",
      name: "Bước sóng & Thang sóng điện từ",
      role: "Tần số f tăng từ Sóng vô tuyến → Vi ba → Hồng ngoại → Ánh sáng → Tử ngoại → Tia X → Gamma thì bước sóng λ giảm.",
      colorClass: "bg-indigo-600 text-white border-indigo-600",
    },
  ];

  return (
    <MobileLabShell
      desktopViewportHeightClass="lg:h-[390px]"
      toolbar={
        <div className="p-3 border-b border-slate-200 bg-slate-50/80 space-y-2 shrink-0">
          <div className="flex items-center justify-between gap-2 flex-wrap">
            <div className="flex items-center gap-2 flex-wrap">
              <span className="inline-flex items-center gap-1.5 px-2.5 py-1 rounded-lg bg-slate-900 text-white text-xs font-bold">
                <Radio className="w-3.5 h-3.5 text-amber-400" />
                Sóng điện từ 3D · E ⊥ B ⊥ v
              </span>
              <span
                className="inline-flex items-center gap-1.5 px-2.5 py-1 rounded-full text-xs font-bold text-white shadow-xs"
                style={{ backgroundColor: currentBand.color }}
              >
                {currentBand.name}
              </span>
            </div>

            <div className="flex items-center gap-1.5 flex-wrap">
              <div className="inline-flex rounded-lg border border-slate-200 bg-white p-0.5">
                <button
                  type="button"
                  onClick={() => setViewDim("3d")}
                  className={`inline-flex items-center gap-1 px-2.5 py-1 rounded-md text-[11px] font-bold transition-colors ${
                    viewDim === "3d" ? "bg-blue-600 text-white" : "text-slate-600 hover:bg-slate-100"
                  }`}
                >
                  <Box className="w-3 h-3" />
                  3D Trực quan
                </button>
                <button
                  type="button"
                  onClick={() => setViewDim("2d")}
                  className={`inline-flex items-center gap-1 px-2.5 py-1 rounded-md text-[11px] font-bold transition-colors ${
                    viewDim === "2d" ? "bg-slate-900 text-white" : "text-slate-600 hover:bg-slate-100"
                  }`}
                >
                  <Layers className="w-3 h-3" />
                  2D Mặt cắt
                </button>
              </div>

              <button
                type="button"
                onClick={() => setPlaying((p) => !p)}
                className={`inline-flex items-center gap-1 px-2.5 py-1 rounded-lg text-[11px] font-bold text-white ${
                  playing ? "bg-slate-800 hover:bg-slate-700" : "bg-emerald-600 hover:bg-emerald-700"
                }`}
              >
                {playing ? <Pause className="w-3 h-3" /> : <Play className="w-3 h-3" />}
                {playing ? "Tạm dừng" : "Chạy sóng"}
              </button>

              {viewDim === "3d" && (
                <button
                  type="button"
                  onClick={() => setCameraPreset("iso")}
                  title="Đặt lại góc nhìn 3D"
                  className="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg border border-slate-200 bg-white hover:bg-slate-100 text-[11px] font-semibold text-slate-700"
                >
                  <RotateCcw className="w-3 h-3" />
                  Góc chuẩn
                </button>
              )}
            </div>
          </div>

          <div className="flex flex-wrap items-center gap-x-4 gap-y-1 text-[11px] font-mono-num text-slate-700">
            <span>
              Tần số f = <strong className="text-orange-600">{formatSci(freqHz, "Hz")}</strong>
            </span>
            <span>
              Bước sóng λ = c/f = <strong className="text-blue-700">{formatWavelengthFriendly(lambdaM)}</strong>
            </span>
            <span>
              Chu kì T = <strong className="text-slate-800">{formatSci(periodS, "s")}</strong>
            </span>
            <span>c = 3·10⁸ m/s</span>
          </div>
        </div>
      }
      strip={
        <div className="px-3.5 py-2 bg-blue-50/80 border-b border-blue-200 text-xs text-blue-950 font-medium shrink-0">
          <strong>{currentBand.name}:</strong> {currentBand.sourceAndApp} (Dải chuẩn: λ ≈ {currentBand.lambdaText} · f ≈ {currentBand.freqText})
        </div>
      }
      viewport={
        <div className="flex-1 min-h-0 p-1.5 bg-slate-100/60 flex">
          <div ref={stageWrapRef} className="relative flex-1 rounded-xl overflow-hidden bg-[#07101F] border border-slate-200 touch-none">
            {viewDim === "3d" ? (
              <>
                <div ref={threeHostRef} className="absolute inset-0 w-full h-full touch-none" />
                <div className="pointer-events-none absolute top-2.5 left-2.5 flex items-center gap-1.5 flex-wrap">
                  <span className="px-2.5 py-1 rounded-lg bg-slate-900/80 backdrop-blur-xs border border-white/15 text-[11px] font-semibold text-white">
                    3D Three.js · Kéo xoay 360° · Cuộn/chụm zoom
                  </span>
                  <span className="px-2 py-1 rounded-lg bg-orange-500/20 border border-orange-400/40 text-[11px] font-bold text-orange-300">
                    E (Oy)
                  </span>
                  <span className="px-2 py-1 rounded-lg bg-sky-500/20 border border-sky-400/40 text-[11px] font-bold text-sky-300">
                    B (Oz)
                  </span>
                  <span className="px-2 py-1 rounded-lg bg-amber-400/20 border border-amber-300/40 text-[11px] font-bold text-amber-200">
                    v = c (Ox)
                  </span>
                </div>
                {!webglError && (
                  <button
                    type="button"
                    onClick={() => setCameraPreset("side")}
                    className="absolute top-2.5 right-2.5 px-2.5 py-1 rounded-lg bg-slate-900/80 hover:bg-slate-800 border border-white/20 text-[11px] font-semibold text-white"
                  >
                    Nhìn ngang
                  </button>
                )}
                {webglError && (
                  <div
                    role="alert"
                    className="absolute inset-0 z-20 flex items-center justify-center bg-[#07101F]/95 p-4"
                  >
                    <div className="max-w-md rounded-2xl border border-amber-400/40 bg-slate-900 p-5 text-center text-slate-100 shadow-xl space-y-2.5">
                      <div className="mx-auto flex h-10 w-10 items-center justify-center rounded-full bg-amber-500/20 text-amber-300">
                        <AlertTriangle className="h-5 w-5" />
                      </div>
                      <div className="font-display text-sm font-bold text-white">
                        {webglError === "lost"
                          ? "Bối cảnh đồ họa WebGL 3D tạm thời bị gián đoạn"
                          : "Không thể khởi tạo chế độ hiển thị 3D (WebGL)"}
                      </div>
                      <p className="text-xs leading-relaxed text-slate-300">
                        {webglError === "lost"
                          ? "Trình duyệt vừa tạm thu hồi tài nguyên GPU. Mô phỏng sẽ tự động khôi phục khi sẵn sàng hoặc bạn có thể chuyển sang mặt cắt 2D."
                          : "Thiết bị hoặc trình duyệt hiện không hỗ trợ hoặc đã tắt WebGL. Bạn vẫn có thể quan sát trực quan ở chế độ 2D Mặt cắt."}
                      </p>
                      <button
                        type="button"
                        onClick={() => setViewDim("2d")}
                        className="inline-flex items-center gap-1.5 rounded-lg bg-blue-600 px-3 py-1.5 text-xs font-bold text-white hover:bg-blue-500"
                      >
                        <Layers className="w-3.5 h-3.5" />
                        Chuyển sang 2D Mặt cắt
                      </button>
                    </div>
                  </div>
                )}
              </>
            ) : (
              <canvas ref={canvas2DRef} className="absolute inset-0 w-full h-full block touch-none" />
            )}
          </div>
        </div>
      }
      controls={
        <div className="px-3.5 py-3 border-t border-slate-200 bg-white space-y-2.5 shrink-0">
          <div className="flex items-center justify-between gap-2 flex-wrap">
            <span className="text-xs font-bold text-slate-900">
              Thang sóng điện từ tương tác (chọn nhanh vùng bức xạ):
            </span>
            <span className="text-[11px] font-mono-num text-slate-500">
              λ giảm dần / f tăng dần →
            </span>
          </div>

          <div className="grid grid-cols-2 sm:grid-cols-4 lg:grid-cols-7 gap-1.5 min-w-0">
            {EM_BANDS.map((band) => {
              const active = band.id === currentBand.id;
              return (
                <button
                  key={band.id}
                  type="button"
                  onClick={() => setLogFreq(band.defaultLogF)}
                  className={`text-left px-2.5 py-2 rounded-xl border transition-all ${
                    active
                      ? "text-white shadow-sm scale-[1.01]"
                      : "bg-slate-50 text-slate-700 border-slate-200 hover:bg-slate-100"
                  }`}
                  style={active ? { backgroundColor: band.color, borderColor: band.color } : undefined}
                >
                  <div className="text-[11px] font-bold truncate">{band.shortName}</div>
                  <div className={`text-[10px] font-mono-num truncate ${active ? "text-white/90" : "text-slate-500"}`}>
                    {band.lambdaText}
                  </div>
                </button>
              );
            })}
          </div>

          <div className="grid grid-cols-1 sm:grid-cols-3 gap-3 pt-1 min-w-0">
            <label className="block space-y-1">
              <div className="flex justify-between text-[11px] font-mono-num">
                <span>Tần số f (log₁₀ f)</span>
                <span className="font-bold text-orange-600">{formatSci(freqHz, "Hz")}</span>
              </div>
              <input
                type="range"
                min={4}
                max={20.9}
                step={0.05}
                value={logFreq}
                onChange={(e) => setLogFreq(Number(e.target.value))}
                className="w-full accent-orange-500"
              />
            </label>

            <label className="block space-y-1">
              <div className="flex justify-between text-[11px] font-mono-num">
                <span>Biên độ E₀, B₀ (tỉ lệ)</span>
                <span className="font-bold text-blue-600">{eAmpScale.toFixed(1)}×</span>
              </div>
              <input
                type="range"
                min={0.4}
                max={1.3}
                step={0.1}
                value={eAmpScale}
                onChange={(e) => setEAmpScale(Number(e.target.value))}
                className="w-full accent-blue-600"
              />
            </label>

            <label className="block space-y-1">
              <div className="flex justify-between text-[11px] font-mono-num">
                <span>Điểm dò pha x_M &amp; Tốc độ</span>
                <span className="font-bold text-amber-600">{Math.round(probeXNorm * 100)}% · {simSpeed.toFixed(1)}×</span>
              </div>
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-2 min-w-0">
                <input
                  type="range"
                  min={0.05}
                  max={0.95}
                  step={0.02}
                  value={probeXNorm}
                  onChange={(e) => setProbeXNorm(Number(e.target.value))}
                  className="w-full accent-amber-500"
                  title="Vị trí điểm dò pha trên tia truyền"
                />
                <input
                  type="range"
                  min={0.2}
                  max={2.0}
                  step={0.2}
                  value={simSpeed}
                  onChange={(e) => setSimSpeed(Number(e.target.value))}
                  className="w-full accent-slate-700"
                  title="Tốc độ mô phỏng"
                />
              </div>
            </label>
          </div>
        </div>
      }
      extra={
        <SimulationLegend
          title="Chú thích đại lượng, màu sắc & vai trò (Sóng điện từ)"
          formula="λ = c / f = c · T  (c = 3·10⁸ m/s)  ·  E ⊥ B ⊥ v"
          items={legendItems}
        />
      }
    />
  );
};
