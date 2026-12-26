import React, { useEffect, useRef, useState } from "react";
import * as THREE from "three";
import { OrbitControls } from "three/examples/jsm/controls/OrbitControls.js";
import { AlertTriangle, RotateCcw } from "lucide-react";
import {
  attachWebGLContextListeners,
  clearSceneObjects,
  disposeObject3D,
  disposeThreeScene,
} from "./threeCleanup";

export type Physics3DSceneType = "spring" | "wave" | "electric" | "circuit";

export interface Physics3DParams {
  scene: Physics3DSceneType;
  // Oscillator / Spring / Simple Pendulum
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

function wavelengthNmToColor(nm: number): THREE.Color {
  if (nm < 440) return new THREE.Color(0.55, 0.25, 0.95);
  if (nm < 490) return new THREE.Color(0.1, 0.65, 0.98);
  if (nm < 520) return new THREE.Color(0.1, 0.85, 0.55);
  if (nm < 580) return new THREE.Color(0.95, 0.85, 0.12);
  if (nm < 640) return new THREE.Color(0.98, 0.5, 0.1);
  return new THREE.Color(0.94, 0.2, 0.2);
}

const _unit = new THREE.Vector3();
const _upY = new THREE.Vector3(0, 1, 0);
const _upX = new THREE.Vector3(1, 0, 0);
const _b1 = new THREE.Vector3();
const _b2 = new THREE.Vector3();
const _dirVec = new THREE.Vector3();
const _tangUnit = new THREE.Vector3();
const _normUnit = new THREE.Vector3();
const _aTotalVec = new THREE.Vector3();
const _pS1 = new THREE.Vector3();
const _pS2 = new THREE.Vector3();
const _pM = new THREE.Vector3();
const _colorScratch = new THREE.Color();

function createHelixGeometry(segments = 140): THREE.BufferGeometry {
  const geo = new THREE.BufferGeometry();
  const positions = new Float32Array((segments + 1) * 3);
  geo.setAttribute("position", new THREE.BufferAttribute(positions, 3));
  return geo;
}

function updateHelixBuffer(
  geo: THREE.BufferGeometry,
  sx: number,
  sy: number,
  sz: number,
  ex: number,
  ey: number,
  ez: number,
  coils: number,
  radius: number,
  segments = 140
): void {
  const dx = ex - sx;
  const dy = ey - sy;
  const dz = ez - sz;
  const rawLen = Math.hypot(dx, dy, dz);
  const len = Math.max(0.2, rawLen);
  if (rawLen > 1e-6) {
    _unit.set(dx / rawLen, dy / rawLen, dz / rawLen);
  } else {
    _unit.set(0, -1, 0);
  }
  const upRef = Math.abs(_unit.y) < 0.9 ? _upY : _upX;
  _b1.crossVectors(_unit, upRef).normalize();
  _b2.crossVectors(_unit, _b1).normalize();

  const posAttr = geo.attributes.position as THREE.BufferAttribute;
  const arr = posAttr.array as Float32Array;
  for (let i = 0; i <= segments; i++) {
    const u = i / segments;
    const taper = u < 0.08 ? u / 0.08 : u > 0.92 ? (1 - u) / 0.08 : 1;
    const angle = u * coils * Math.PI * 2;
    const r = radius * taper;
    const c = Math.cos(angle) * r;
    const s = Math.sin(angle) * r;
    const base = i * 3;
    arr[base] = sx + _unit.x * u * len + _b1.x * c + _b2.x * s;
    arr[base + 1] = sy + _unit.y * u * len + _b1.y * c + _b2.y * s;
    arr[base + 2] = sz + _unit.z * u * len + _b1.z * c + _b2.z * s;
  }
  posAttr.needsUpdate = true;
}

function updateLineEndpoints(
  line: THREE.Line,
  x1: number,
  y1: number,
  z1: number,
  x2: number,
  y2: number,
  z2: number
): void {
  const posAttr = line.geometry.attributes.position as THREE.BufferAttribute;
  const arr = posAttr.array as Float32Array;
  arr[0] = x1;
  arr[1] = y1;
  arr[2] = z1;
  arr[3] = x2;
  arr[4] = y2;
  arr[5] = z2;
  posAttr.needsUpdate = true;
}

export const Physics3DViewport: React.FC<{ params: Physics3DParams; hudText?: string }> = ({
  params,
  hudText,
}) => {
  const mountRef = useRef<HTMLDivElement | null>(null);
  const paramsRef = useRef<Physics3DParams>(params);
  paramsRef.current = params;
  const [webglError, setWebglError] = useState<"unavailable" | "lost" | null>(null);

  const runtimeRef = useRef<{
    scene: THREE.Scene;
    camera: THREE.PerspectiveCamera;
    renderer: THREE.WebGLRenderer;
    controls: OrbitControls;
    startLoop: () => void;
    stopLoop: () => void;
    renderOnce: () => void;
    setFrameCallback: (cb: ((dt: number) => void) | null) => void;
    setOnContextRestored: (cb: (() => void) | null) => void;
  } | null>(null);

  const cameraControlsRef = useRef<{
    camera: THREE.PerspectiveCamera;
    controls: OrbitControls;
    defaultPos: THREE.Vector3;
    defaultTarget: THREE.Vector3;
  } | null>(null);

  const sceneKey = `${params.scene}:${params.springMode ?? ""}:${params.waveMode ?? ""}:${params.elecMode ?? ""
    }:${params.circuitMode ?? ""}`;

  // Mount persistent WebGLRenderer, PerspectiveCamera, OrbitControls, and observers once
  useEffect(() => {
    const container = mountRef.current;
    if (!container) return;

    const width = Math.max(300, container.clientWidth);
    const height = Math.max(260, container.clientHeight);

    const scene = new THREE.Scene();
    scene.background = new THREE.Color("#0B1120");

    const camera = new THREE.PerspectiveCamera(44, width / height, 0.1, 120);
    const initialPos =
      paramsRef.current.scene === "wave" && paramsRef.current.waveMode === "water"
        ? new THREE.Vector3(0, 8.5, 10.5)
        : paramsRef.current.scene === "wave" && paramsRef.current.waveMode === "young"
          ? new THREE.Vector3(1.5, 5.2, 7.8)
          : new THREE.Vector3(5.6, 4.4, 8.4);
    const initialTarget = new THREE.Vector3(0, 0.35, 0);
    camera.position.copy(initialPos);

    let renderer: THREE.WebGLRenderer;
    try {
      renderer = new THREE.WebGLRenderer({ antialias: true, powerPreference: "high-performance" });
    } catch {
      setWebglError("unavailable");
      return;
    }
    setWebglError(null);
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 1.5));
    renderer.setSize(width, height);
    container.innerHTML = "";
    container.appendChild(renderer.domElement);

    const controls = new OrbitControls(camera, renderer.domElement);
    controls.enableDamping = true;
    controls.dampingFactor = 0.06;
    controls.enablePan = true;
    controls.enableZoom = true;
    controls.touches = { ONE: THREE.TOUCH.ROTATE, TWO: THREE.TOUCH.DOLLY_PAN };
    controls.target.copy(initialTarget);
    controls.update();

    cameraControlsRef.current = {
      camera,
      controls,
      defaultPos: initialPos,
      defaultTarget: initialTarget,
    };

    let lastTs: number | null = null;
    let animId = 0;
    let isInView = true;
    let isContextLost = false;
    let onFrame: ((dt: number) => void) | null = null;
    let onContextRestoredCb: (() => void) | null = null;

    const stopLoop = () => {
      if (animId !== 0) {
        cancelAnimationFrame(animId);
        animId = 0;
      }
    };

    const renderOnce = () => {
      if (isContextLost) return;
      controls.update();
      renderer.render(scene, camera);
    };

    const animate = (now: number) => {
      if (isContextLost) {
        animId = 0;
        return;
      }
      const dt = lastTs === null ? 0 : Math.max(0, Math.min(0.05, (now - lastTs) / 1000));
      lastTs = now;
      onFrame?.(dt);
      controls.update();
      renderer.render(scene, camera);
      if (!isContextLost && isInView && !document.hidden) {
        animId = requestAnimationFrame(animate);
      } else {
        animId = 0;
      }
    };

    const startLoop = () => {
      if (animId === 0 && !isContextLost && isInView && !document.hidden) {
        lastTs = null;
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
        onContextRestoredCb?.();
        renderOnce();
        startLoop();
      },
    });

    const io =
      typeof IntersectionObserver !== "undefined"
        ? new IntersectionObserver(
            (entries) => {
              isInView = entries.some((e) => e.isIntersecting);
              if (isInView) startLoop();
            },
            { threshold: 0.05 }
          )
        : null;
    if (io) io.observe(container);

    const handleVis = () => {
      if (!document.hidden) startLoop();
    };
    document.addEventListener("visibilitychange", handleVis);

    const handleWindowResize = () => {
      const w = container.clientWidth;
      const h = container.clientHeight;
      if (w < 10 || h < 10) return;
      camera.aspect = w / h;
      camera.updateProjectionMatrix();
      renderer.setSize(w, h);
    };

    const ro =
      typeof ResizeObserver !== "undefined"
        ? new ResizeObserver((entries) => {
            for (const entry of entries) {
              const w = entry.contentRect.width;
              const h = entry.contentRect.height;
              if (w < 10 || h < 10) continue;
              camera.aspect = w / h;
              camera.updateProjectionMatrix();
              renderer.setSize(w, h);
            }
          })
        : null;
    if (ro) {
      ro.observe(container);
    } else {
      window.addEventListener("resize", handleWindowResize);
    }

    runtimeRef.current = {
      scene,
      camera,
      renderer,
      controls,
      startLoop,
      stopLoop,
      renderOnce,
      setFrameCallback: (cb) => {
        onFrame = cb;
      },
      setOnContextRestored: (cb) => {
        onContextRestoredCb = cb;
      },
    };

    return () => {
      stopLoop();
      detachContextListeners();
      io?.disconnect();
      document.removeEventListener("visibilitychange", handleVis);
      if (ro) {
        ro.disconnect();
      } else {
        window.removeEventListener("resize", handleWindowResize);
      }
      cameraControlsRef.current = null;
      runtimeRef.current = null;
      disposeThreeScene(scene, renderer, controls, { forceContextLoss: true, container });
    };
  }, []);

  // Build scene contents whenever `sceneKey` changes, reusing the persistent renderer
  useEffect(() => {
    const runtime = runtimeRef.current;
    if (!runtime) return;

    const { scene, camera, controls, startLoop, stopLoop, renderOnce } = runtime;
    stopLoop();
    clearSceneObjects(scene);

    const defaultPos =
      paramsRef.current.scene === "wave" && paramsRef.current.waveMode === "water"
        ? new THREE.Vector3(0, 8.5, 10.5)
        : paramsRef.current.scene === "wave" && paramsRef.current.waveMode === "young"
          ? new THREE.Vector3(1.5, 5.2, 7.8)
          : new THREE.Vector3(5.6, 4.4, 8.4);
    const defaultTarget = new THREE.Vector3(0, 0.35, 0);
    camera.position.copy(defaultPos);
    controls.target.copy(defaultTarget);
    controls.update();

    cameraControlsRef.current = { camera, controls, defaultPos, defaultTarget };

    const ambient = new THREE.AmbientLight(0xffffff, 0.85);
    const dirLight = new THREE.DirectionalLight(0xffffff, 1.35);
    dirLight.position.set(6, 10, 7);
    const rimLight = new THREE.DirectionalLight(0x60a5fa, 0.55);
    rimLight.position.set(-7, 4, -6);
    scene.add(ambient, dirLight, rimLight);

    const grid = new THREE.GridHelper(16, 16, 0x334155, 0x1e293b);
    grid.position.y = -2.1;
    scene.add(grid);

    const dynamicGroup = new THREE.Group();
    scene.add(dynamicGroup);

    let simTime = 0;
    let prevYoungTexKey = "";

    const cur = paramsRef.current;
    let prevDampingKey = `${cur.damping}-${cur.resSubMode}-${cur.dampingGamma}`;

    // 1. OSCILLATOR / PENDULUM / SPRING 3D
    let springLine1: THREE.Line | null = null;
    let pendulumCord: THREE.Line | null = null;
    let block1: THREE.Mesh | null = null;
    let trackMat3D: THREE.MeshStandardMaterial | null = null;
    let arrowV: THREE.ArrowHelper | null = null;
    let arrowA: THREE.ArrowHelper | null = null;
    let arrowF: THREE.ArrowHelper | null = null;
    let arrowFriction: THREE.ArrowHelper | null = null;

    if (cur.scene === "spring") {
      const matMetal = new THREE.MeshStandardMaterial({ color: 0x475569, roughness: 0.35, metalness: 0.65 });
      const matRail = new THREE.MeshStandardMaterial({ color: 0x1e293b, roughness: 0.6 });
      const matBlock1 = new THREE.MeshStandardMaterial({ color: 0x3b82f6, roughness: 0.25, metalness: 0.35 });
      const lineMat1 = new THREE.LineBasicMaterial({ color: 0xe2e8f0 });

      if (cur.springMode === "pendulum") {
        // Simple Pendulum 3D stand + pivot + cord + bob
        const post = new THREE.Mesh(new THREE.CylinderGeometry(0.11, 0.14, 5.4, 16), matMetal);
        post.position.set(-1.9, 0.6, 0);
        const arm = new THREE.Mesh(new THREE.BoxGeometry(2.3, 0.14, 0.2), matMetal);
        arm.position.set(-0.85, 3.25, 0);
        const base = new THREE.Mesh(new THREE.BoxGeometry(2.8, 0.18, 1.8), matRail);
        base.position.set(-0.9, -2.0, 0);
        const pivot = new THREE.Mesh(
          new THREE.SphereGeometry(0.14, 16, 16),
          new THREE.MeshStandardMaterial({ color: 0xf97316 })
        );
        pivot.position.set(0, 3.18, 0);

        // Dashed vertical equilibrium reference
        const eqPts = [new THREE.Vector3(0, 3.18, 0), new THREE.Vector3(0, -1.8, 0)];
        const eqLine = new THREE.Line(
          new THREE.BufferGeometry().setFromPoints(eqPts),
          new THREE.LineBasicMaterial({ color: 0x10b981, transparent: true, opacity: 0.55 })
        );

        pendulumCord = new THREE.Line(
          new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(0, 3.18, 0), new THREE.Vector3(0, -0.5, 0)]),
          new THREE.LineBasicMaterial({ color: 0xf8fafc })
        );
        block1 = new THREE.Mesh(new THREE.SphereGeometry(0.38, 24, 24), matBlock1);
        dynamicGroup.add(post, arm, base, pivot, eqLine, pendulumCord, block1);
      } else if (cur.springMode === "vertical") {
        const post = new THREE.Mesh(new THREE.CylinderGeometry(0.12, 0.14, 5.4, 16), matMetal);
        post.position.set(-1.6, 0.6, 0);
        const arm = new THREE.Mesh(new THREE.BoxGeometry(2.2, 0.16, 0.2), matMetal);
        arm.position.set(-0.6, 3.25, 0);
        const base = new THREE.Mesh(new THREE.BoxGeometry(2.6, 0.18, 1.8), matRail);
        base.position.set(-0.6, -2.0, 0);
        const eqRing = new THREE.Mesh(
          new THREE.TorusGeometry(0.75, 0.025, 10, 40),
          new THREE.MeshBasicMaterial({ color: 0x10b981, transparent: true, opacity: 0.6 })
        );
        eqRing.rotation.x = Math.PI / 2;
        dynamicGroup.add(post, arm, base, eqRing);

        springLine1 = new THREE.Line(createHelixGeometry(140), lineMat1);
        block1 = new THREE.Mesh(new THREE.CylinderGeometry(0.46, 0.46, 0.72, 24), matBlock1);
        dynamicGroup.add(springLine1, block1);
      } else {
        // Horizontal spring (single isolated apparatus)
        trackMat3D = new THREE.MeshStandardMaterial({ color: cur.damping ? 0x78350f : 0x1e293b, roughness: cur.damping ? 0.95 : 0.6 });
        const track = new THREE.Mesh(new THREE.BoxGeometry(8.6, 0.22, 2.2), trackMat3D);
        track.position.set(0.2, -0.55, 0);
        const springWall = new THREE.Mesh(new THREE.BoxGeometry(0.28, 2.2, 2.2), matMetal);
        springWall.position.set(-4.0, 0.45, 0);
        const eqBar = new THREE.Mesh(
          new THREE.BoxGeometry(0.05, 0.07, 2.25),
          new THREE.MeshBasicMaterial({ color: 0x10b981 })
        );
        eqBar.position.set(0.2, -0.42, 0);
        dynamicGroup.add(track, springWall, eqBar);

        springLine1 = new THREE.Line(createHelixGeometry(140), lineMat1);
        block1 = new THREE.Mesh(new THREE.BoxGeometry(0.84, 0.76, 0.76), matBlock1);
        block1.position.set(0.2, -0.06, 0);
        dynamicGroup.add(springLine1, block1);
      }

      // Separate velocity (green), acceleration (red), and restoring/tension force (amber)
      arrowV = new THREE.ArrowHelper(new THREE.Vector3(1, 0, 0), new THREE.Vector3(), 1, 0x22c55e, 0.22, 0.14);
      arrowA = new THREE.ArrowHelper(new THREE.Vector3(-1, 0, 0), new THREE.Vector3(), 1, 0xef4444, 0.24, 0.15);
      arrowF = new THREE.ArrowHelper(new THREE.Vector3(0, 1, 0), new THREE.Vector3(), 1, 0xf97316, 0.2, 0.12);
      arrowFriction = new THREE.ArrowHelper(new THREE.Vector3(-1, 0, 0), new THREE.Vector3(), 1, 0xd97706, 0.22, 0.14);
      arrowFriction.visible = false;
      dynamicGroup.add(arrowV, arrowA, arrowF, arrowFriction);
    }

    // 2. WAVE 3D SCENE
    let waterMesh: THREE.Mesh | null = null;
    let waveBeads: THREE.Mesh[] = [];
    let waveNodeMarkers: THREE.Mesh[] = [];
    let srcSphere1: THREE.Mesh | null = null;
    let srcSphere2: THREE.Mesh | null = null;
    let srcRod1: THREE.Mesh | null = null;
    let srcRod2: THREE.Mesh | null = null;
    let srcHalo1: THREE.Mesh | null = null;
    let srcHalo2: THREE.Mesh | null = null;
    let waterBuoys: { mesh: THREE.Mesh; x: number; z: number }[] = [];
    let waterProbeOrb: THREE.Mesh | null = null;
    let waterProbeLine1: THREE.Line | null = null;
    let waterProbeLine2: THREE.Line | null = null;
    let waveSourceOrb: THREE.Mesh | null = null;
    let waveSourceRod: THREE.Mesh | null = null;
    let standingRightClamp: THREE.Mesh | null = null;
    let standingFreeRod: THREE.Mesh | null = null;
    let standingFreeRing: THREE.Mesh | null = null;
    let youngIncomingRings: THREE.Mesh[] = [];
    let youngFieldMesh: THREE.Mesh | null = null;
    let youngScreenMesh: THREE.Mesh | null = null;
    let youngScreenBack: THREE.Mesh | null = null;
    let youngScreenMat: THREE.MeshBasicMaterial | null = null;
    let youngLaserMat: THREE.MeshBasicMaterial | null = null;
    let youngSlitDot1: THREE.Mesh | null = null;
    let youngSlitDot2: THREE.Mesh | null = null;
    let youngBarTop: THREE.Mesh | null = null;
    let youngBarMid: THREE.Mesh | null = null;
    let youngBarBot: THREE.Mesh | null = null;
    let youngRayLine1: THREE.Line | null = null;
    let youngRayLine2: THREE.Line | null = null;
    let youngProbeM: THREE.Mesh | null = null;
    let youngPhotonBeads1: THREE.Mesh[] = [];
    let youngPhotonBeads2: THREE.Mesh[] = [];
    let waveBeadArrowV: THREE.ArrowHelper | null = null;
    let waveBeadArrowA: THREE.ArrowHelper | null = null;

    if (cur.scene === "wave") {
      if (cur.waveMode === "water") {
        // High-resolution smooth water surface (164 x 118 = >16 verts/wavelength, analytic normals)
        const geo = new THREE.PlaneGeometry(11.2, 8.0, 164, 118);
        geo.rotateX(-Math.PI / 2);
        const count = geo.attributes.position.count;
        geo.setAttribute("color", new THREE.BufferAttribute(new Float32Array(count * 3), 3));
        waterMesh = new THREE.Mesh(
          geo,
          new THREE.MeshStandardMaterial({
            vertexColors: true,
            roughness: 0.14,
            metalness: 0.18,
            side: THREE.DoubleSide,
          })
        );
        waterMesh.position.y = 0.2;

        // Sleek 3D Glass Ripple Tank Basin (floor + 4 tempered glass walls + 4 aluminum corner posts)
        const tankFloor = new THREE.Mesh(
          new THREE.BoxGeometry(11.4, 0.14, 8.2),
          new THREE.MeshStandardMaterial({ color: 0x081426, roughness: 0.85, metalness: 0.1 })
        );
        tankFloor.position.set(0, -0.42, 0);

        const glassMat = new THREE.MeshStandardMaterial({
          color: 0x38bdf8,
          transparent: true,
          opacity: 0.18,
          roughness: 0.08,
          metalness: 0.15,
        });
        const wallFront = new THREE.Mesh(new THREE.BoxGeometry(11.36, 0.96, 0.08), glassMat);
        wallFront.position.set(0, 0.06, 4.04);
        const wallBack = new THREE.Mesh(new THREE.BoxGeometry(11.36, 0.96, 0.08), glassMat);
        wallBack.position.set(0, 0.06, -4.04);
        const wallLeft = new THREE.Mesh(new THREE.BoxGeometry(0.08, 0.96, 8.08), glassMat);
        wallLeft.position.set(-5.64, 0.06, 0);
        const wallRight = new THREE.Mesh(new THREE.BoxGeometry(0.08, 0.96, 8.08), glassMat);
        wallRight.position.set(5.64, 0.06, 0);

        const matFrame = new THREE.MeshStandardMaterial({ color: 0x64748b, metalness: 0.65, roughness: 0.3 });
        const cornerGeo = new THREE.BoxGeometry(0.14, 1.04, 0.14);
        const corners = [
          [-5.66, 0.06, -4.06],
          [5.66, 0.06, -4.06],
          [-5.66, 0.06, 4.06],
          [5.66, 0.06, 4.06],
        ].map(([cx, cy, cz]) => {
          const m = new THREE.Mesh(cornerGeo, matFrame);
          m.position.set(cx, cy, cz);
          return m;
        });

        // Overhead Vibrator Support Gantry positioned OUTSIDE the water tank rim (x = ±5.78)
        const crossbar = new THREE.Mesh(new THREE.BoxGeometry(11.75, 0.12, 0.16), matFrame);
        crossbar.position.set(0, 2.15, 0);
        const postL = new THREE.Mesh(new THREE.CylinderGeometry(0.08, 0.09, 2.75, 14), matFrame);
        postL.position.set(-5.78, 0.82, 0);
        const postR = new THREE.Mesh(new THREE.CylinderGeometry(0.08, 0.09, 2.75, 14), matFrame);
        postR.position.set(5.78, 0.82, 0);

        // Two Oscillating Plungers (Rods + Glowing Dipper Spheres + Surface Ripple Rings)
        srcRod1 = new THREE.Mesh(
          new THREE.CylinderGeometry(0.045, 0.045, 1.8, 12),
          new THREE.MeshStandardMaterial({ color: 0xfdba74, metalness: 0.5 })
        );
        srcRod2 = new THREE.Mesh(
          new THREE.CylinderGeometry(0.045, 0.045, 1.8, 12),
          new THREE.MeshStandardMaterial({ color: 0x7dd3fc, metalness: 0.5 })
        );
        srcSphere1 = new THREE.Mesh(
          new THREE.SphereGeometry(0.22, 20, 20),
          new THREE.MeshStandardMaterial({ color: 0xf97316, emissive: 0xc2410c, emissiveIntensity: 0.65 })
        );
        srcSphere2 = new THREE.Mesh(
          new THREE.SphereGeometry(0.22, 20, 20),
          new THREE.MeshStandardMaterial({ color: 0x38bdf8, emissive: 0x0284c7, emissiveIntensity: 0.65 })
        );
        srcHalo1 = new THREE.Mesh(
          new THREE.TorusGeometry(0.32, 0.03, 10, 32),
          new THREE.MeshBasicMaterial({ color: 0xfb923c, transparent: true, opacity: 0.85 })
        );
        srcHalo1.rotation.x = Math.PI / 2;
        srcHalo2 = new THREE.Mesh(
          new THREE.TorusGeometry(0.32, 0.03, 10, 32),
          new THREE.MeshBasicMaterial({ color: 0x38bdf8, transparent: true, opacity: 0.85 })
        );
        srcHalo2.rotation.x = Math.PI / 2;

        // Synchronized 3D Probe Point M + path lines d1 (S1->M) and d2 (S2->M)
        waterProbeOrb = new THREE.Mesh(
          new THREE.SphereGeometry(0.17, 18, 18),
          new THREE.MeshStandardMaterial({ color: 0x10b981, emissive: 0x047857, emissiveIntensity: 0.65 })
        );
        waterProbeLine1 = new THREE.Line(
          new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(-2, 0.25, 0), new THREE.Vector3(1, 0.25, -1)]),
          new THREE.LineBasicMaterial({ color: 0xfdba74, transparent: true, opacity: 0.9 })
        );
        waterProbeLine2 = new THREE.Line(
          new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(2, 0.25, 0), new THREE.Vector3(1, 0.25, -1)]),
          new THREE.LineBasicMaterial({ color: 0x7dd3fc, transparent: true, opacity: 0.9 })
        );

        // Floating Medium Particle Buoys showing water elements oscillating UP & DOWN in place
        const buoyCoords = [
          { x: 0, z: 1.9 },
          { x: -1.8, z: 2.3 },
          { x: 2.4, z: -1.7 },
        ];
        const buoyGeo = new THREE.SphereGeometry(0.13, 16, 16);
        buoyCoords.forEach((bc) => {
          const mesh = new THREE.Mesh(
            buoyGeo,
            new THREE.MeshStandardMaterial({ color: 0xfacc15, emissive: 0xca8a04, emissiveIntensity: 0.55 })
          );
          dynamicGroup.add(mesh);
          waterBuoys.push({ mesh, x: bc.x, z: bc.z });
        });

        dynamicGroup.add(
          waterMesh,
          tankFloor,
          wallFront,
          wallBack,
          wallLeft,
          wallRight,
          ...corners,
          crossbar,
          postL,
          postR,
          srcRod1,
          srcRod2,
          srcSphere1,
          srcSphere2,
          srcHalo1,
          srcHalo2,
          waterProbeOrb,
          waterProbeLine1,
          waterProbeLine2
        );
      } else if (cur.waveMode === "young") {
        const bench = new THREE.Mesh(
          new THREE.BoxGeometry(10.8, 0.22, 4.2),
          new THREE.MeshStandardMaterial({ color: 0x0f172a, roughness: 0.7 })
        );
        bench.position.set(0.2, -1.15, 0);
        const axisRail = new THREE.Mesh(
          new THREE.BoxGeometry(9.4, 0.02, 0.03),
          new THREE.MeshBasicMaterial({ color: 0x475569, transparent: true, opacity: 0.55 })
        );
        axisRail.position.set(0.1, -0.02, 0);

        const laserColor = cur.isWhiteLight ? new THREE.Color(0xe2e8f0) : wavelengthNmToColor(cur.lightNm ?? 600);
        youngLaserMat = new THREE.MeshBasicMaterial({ color: laserColor, transparent: true, opacity: 0.45 });
        const laserBody = new THREE.Mesh(
          new THREE.CylinderGeometry(0.22, 0.24, 1.25, 18),
          new THREE.MeshStandardMaterial({ color: 0x475569, metalness: 0.4, roughness: 0.4 })
        );
        laserBody.rotation.z = Math.PI / 2;
        laserBody.position.set(-4.35, 0.2, 0);

        const beamIn = new THREE.Mesh(new THREE.CylinderGeometry(0.06, 0.26, 2.75, 14, 1, true), youngLaserMat);
        beamIn.rotation.z = Math.PI / 2;
        beamIn.position.set(-2.38, 0.2, 0);

        // Animated incoming wavefront rings from source F toward slits F1, F2
        for (let i = 0; i < 4; i++) {
          const ring = new THREE.Mesh(
            new THREE.RingGeometry(0.08, 0.11, 20),
            new THREE.MeshBasicMaterial({ color: laserColor, transparent: true, opacity: 0.55, side: THREE.DoubleSide })
          );
          ring.rotation.y = Math.PI / 2;
          ring.userData = { phaseOffset: i / 4 };
          dynamicGroup.add(ring);
          youngIncomingRings.push(ring);
        }

        // Dynamic Double-Slit Plate grounded flush onto optical bench (y = -1.04 .. 1.34)
        const barrierMat = new THREE.MeshStandardMaterial({ color: 0x334155, roughness: 0.5 });
        youngBarTop = new THREE.Mesh(new THREE.BoxGeometry(0.12, 2.38, 1.3), barrierMat);
        youngBarMid = new THREE.Mesh(new THREE.BoxGeometry(0.12, 2.38, 0.65), barrierMat);
        youngBarBot = new THREE.Mesh(new THREE.BoxGeometry(0.12, 2.38, 1.3), barrierMat);

        const slitDotMat = new THREE.MeshBasicMaterial({ color: 0xfef08a });
        youngSlitDot1 = new THREE.Mesh(new THREE.SphereGeometry(0.09, 12, 12), slitDotMat);
        youngSlitDot2 = new THREE.Mesh(new THREE.SphereGeometry(0.09, 12, 12), slitDotMat);

        // High-res 3D Dynamic Wave Interference Field Plane between slits (-0.95) and Screen (scrX)
        const fieldGeo = new THREE.PlaneGeometry(4.8, 3.5, 128, 96);
        fieldGeo.rotateX(-Math.PI / 2);
        const fCount = fieldGeo.attributes.position.count;
        fieldGeo.setAttribute("color", new THREE.BufferAttribute(new Float32Array(fCount * 3), 3));
        youngFieldMesh = new THREE.Mesh(
          fieldGeo,
          new THREE.MeshBasicMaterial({
            vertexColors: true,
            transparent: true,
            opacity: 0.9,
            side: THREE.DoubleSide,
          })
        );
        youngFieldMesh.position.set(1.45, -0.1, 0);

        // Animated optical paths d1 (F1 -> M) & d2 (F2 -> M) + traveling wave beads
        youngRayLine1 = new THREE.Line(
          new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(-0.95, 0.25, -0.4), new THREE.Vector3(3.8, 0.25, 0)]),
          new THREE.LineBasicMaterial({ color: 0x38bdf8, transparent: true, opacity: 0.9 })
        );
        youngRayLine2 = new THREE.Line(
          new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(-0.95, 0.25, 0.4), new THREE.Vector3(3.8, 0.25, 0)]),
          new THREE.LineBasicMaterial({ color: 0xe879f9, transparent: true, opacity: 0.9 })
        );

        const beadGeo = new THREE.SphereGeometry(0.06, 10, 10);
        const beadMat1 = new THREE.MeshBasicMaterial({ color: 0x7dd3fc });
        const beadMat2 = new THREE.MeshBasicMaterial({ color: 0xf0abfc });
        for (let i = 0; i < 6; i++) {
          const b1 = new THREE.Mesh(beadGeo, beadMat1);
          const b2 = new THREE.Mesh(beadGeo, beadMat2);
          dynamicGroup.add(b1, b2);
          youngPhotonBeads1.push(b1);
          youngPhotonBeads2.push(b2);
        }

        // Observation Screen E + dark laboratory frame backing + glowing marker sphere M
        const scrCanvas = document.createElement("canvas");
        scrCanvas.width = 256;
        scrCanvas.height = 128;
        const tex = new THREE.CanvasTexture(scrCanvas);
        youngScreenMat = new THREE.MeshBasicMaterial({ map: tex, side: THREE.DoubleSide });
        youngScreenMesh = new THREE.Mesh(new THREE.PlaneGeometry(3.5, 2.4), youngScreenMat);
        youngScreenMesh.rotation.y = -Math.PI / 2;
        youngScreenMesh.position.set(3.85, 0.25, 0);
        youngScreenBack = new THREE.Mesh(
          new THREE.BoxGeometry(0.1, 2.58, 3.66),
          new THREE.MeshStandardMaterial({ color: 0x1e293b, roughness: 0.55, metalness: 0.35 })
        );
        youngScreenBack.position.set(3.92, 0.22, 0);

        youngProbeM = new THREE.Mesh(
          new THREE.SphereGeometry(0.11, 14, 14),
          new THREE.MeshBasicMaterial({ color: 0xfbbf24 })
        );

        dynamicGroup.add(
          bench,
          axisRail,
          laserBody,
          beamIn,
          youngBarTop,
          youngBarMid,
          youngBarBot,
          youngSlitDot1,
          youngSlitDot2,
          youngFieldMesh,
          youngRayLine1,
          youngRayLine2,
          youngScreenMesh,
          youngScreenBack,
          youngProbeM
        );
      } else {
        const rod = new THREE.Mesh(
          new THREE.CylinderGeometry(0.03, 0.03, 9.6, 12),
          new THREE.MeshBasicMaterial({ color: 0x475569, transparent: true, opacity: 0.45 })
        );
        rod.rotation.z = Math.PI / 2;
        dynamicGroup.add(rod);

        // Oscillating Source Vibrator Driver at left end driving the medium particles
        const driverStand = new THREE.Mesh(
          new THREE.CylinderGeometry(0.08, 0.1, 2.8, 12),
          new THREE.MeshStandardMaterial({ color: 0x64748b, metalness: 0.6 })
        );
        driverStand.position.set(-4.85, -0.5, 0);
        waveSourceRod = new THREE.Mesh(
          new THREE.CylinderGeometry(0.04, 0.04, 0.7, 10),
          new THREE.MeshStandardMaterial({ color: 0xfdba74 })
        );
        waveSourceOrb = new THREE.Mesh(
          new THREE.SphereGeometry(0.22, 18, 18),
          new THREE.MeshStandardMaterial({ color: 0xf97316, emissive: 0xc2410c, emissiveIntensity: 0.65 })
        );
        dynamicGroup.add(driverStand, waveSourceRod, waveSourceOrb);

        const beadGeo = new THREE.SphereGeometry(0.13, 14, 14);
        for (let i = 0; i < 42; i++) {
          const isTracked = i === 14;
          const bead = new THREE.Mesh(
            beadGeo,
            new THREE.MeshStandardMaterial({
              color: isTracked ? 0xfacc15 : 0x38bdf8,
              emissive: isTracked ? 0xca8a04 : 0x0284c7,
              emissiveIntensity: isTracked ? 0.45 : 0.2,
              roughness: 0.25,
            })
          );
          if (isTracked) bead.scale.setScalar(1.38);
          dynamicGroup.add(bead);
          waveBeads.push(bead);
        }
        waveBeadArrowV = new THREE.ArrowHelper(new THREE.Vector3(0, 1, 0), new THREE.Vector3(), 0.7, 0x22c55e, 0.18, 0.11);
        waveBeadArrowA = new THREE.ArrowHelper(new THREE.Vector3(0, -1, 0), new THREE.Vector3(), 0.7, 0xef4444, 0.2, 0.12);
        dynamicGroup.add(waveBeadArrowV, waveBeadArrowA);

        for (let i = 0; i < 16; i++) {
          const ring = new THREE.Mesh(
            new THREE.TorusGeometry(0.24, 0.035, 10, 24),
            new THREE.MeshBasicMaterial({ color: 0xef4444 })
          );
          ring.rotation.y = Math.PI / 2;
          ring.visible = false;
          dynamicGroup.add(ring);
          waveNodeMarkers.push(ring);
        }

        if (cur.waveMode === "standing") {
          const rightStandMat = new THREE.MeshStandardMaterial({ color: 0x64748b, metalness: 0.65, roughness: 0.35 });
          standingRightClamp = new THREE.Mesh(new THREE.BoxGeometry(0.28, 2.6, 0.35), rightStandMat);
          standingRightClamp.position.set(4.65, -0.4, 0);
          standingFreeRod = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.05, 3.0, 12), rightStandMat);
          standingFreeRod.position.set(4.54, 0, 0);
          standingFreeRing = new THREE.Mesh(
            new THREE.TorusGeometry(0.14, 0.045, 10, 24),
            new THREE.MeshStandardMaterial({ color: 0xf97316, emissive: 0x9a3412, emissiveIntensity: 0.45 })
          );
          standingFreeRing.rotation.x = Math.PI / 2;
          standingFreeRing.position.set(4.54, 0, 0);
          dynamicGroup.add(standingRightClamp, standingFreeRod, standingFreeRing);
        }
      }
    }

    // 3. ELECTRIC 3D SCENE
    let chargeSphere1: THREE.Mesh | null = null;
    let chargeSphere2: THREE.Mesh | null = null;
    let probeSphere: THREE.Mesh | null = null;
    let probeFieldArrow: THREE.ArrowHelper | null = null;
    let fieldLineGroup: THREE.Group | null = null;
    let fieldTracerGroup: THREE.Group | null = null;
    let forceArrow1: THREE.ArrowHelper | null = null;
    let forceArrow2: THREE.ArrowHelper | null = null;
    let electronOrb: THREE.Mesh | null = null;
    let particleVelArrow: THREE.ArrowHelper | null = null;
    let particleAccArrow: THREE.ArrowHelper | null = null;
    let parabolaTrail: THREE.Line | null = null;
    let capTopMat: THREE.MeshStandardMaterial | null = null;
    let capBotMat: THREE.MeshStandardMaterial | null = null;
    let capDielectricMat: THREE.MeshStandardMaterial | null = null;
    let capFieldArrows: THREE.ArrowHelper[] = [];
    let capDipoles: THREE.Group[] = [];
    let capSparkMesh: THREE.Mesh | null = null;
    let lastFieldSignature = "";

    if (cur.scene === "electric") {
      if (cur.elecMode === "charges") {
        chargeSphere1 = new THREE.Mesh(
          new THREE.SphereGeometry(0.42, 24, 24),
          new THREE.MeshStandardMaterial({ color: 0xef4444, emissive: 0x7f1d1d, roughness: 0.25 })
        );
        chargeSphere2 = new THREE.Mesh(
          new THREE.SphereGeometry(0.42, 24, 24),
          new THREE.MeshStandardMaterial({ color: 0x3b82f6, emissive: 0x1e3a8a, roughness: 0.25 })
        );
        probeSphere = new THREE.Mesh(
          new THREE.SphereGeometry(0.18, 18, 18),
          new THREE.MeshStandardMaterial({ color: 0x10b981, emissive: 0x065f46, roughness: 0.2 })
        );
        probeSphere.position.set(0, 1.35, 0);
        probeFieldArrow = new THREE.ArrowHelper(
          new THREE.Vector3(1, 0, 0),
          new THREE.Vector3(0, 1.35, 0),
          1.1,
          0x10b981,
          0.24,
          0.13
        );
        fieldLineGroup = new THREE.Group();
        fieldTracerGroup = new THREE.Group();
        forceArrow1 = new THREE.ArrowHelper(new THREE.Vector3(1, 0, 0), new THREE.Vector3(), 1.2, 0xfacc15, 0.24, 0.14);
        forceArrow2 = new THREE.ArrowHelper(new THREE.Vector3(-1, 0, 0), new THREE.Vector3(), 1.2, 0xfacc15, 0.24, 0.14);
        dynamicGroup.add(
          chargeSphere1,
          chargeSphere2,
          probeSphere,
          probeFieldArrow,
          fieldLineGroup,
          fieldTracerGroup,
          forceArrow1,
          forceArrow2
        );
      } else if (cur.elecMode === "capacitor") {
        // Capacitor 3D: Two parallel conductive plates + dielectric slab + dipole polarization + breakdown arc
        capTopMat = new THREE.MeshStandardMaterial({ color: 0xef4444, emissive: 0x7f1d1d, emissiveIntensity: 0.35, metalness: 0.45, roughness: 0.3 });
        capBotMat = new THREE.MeshStandardMaterial({ color: 0x3b82f6, emissive: 0x1e3a8a, emissiveIntensity: 0.35, metalness: 0.45, roughness: 0.3 });
        const capTopPlate = new THREE.Mesh(new THREE.BoxGeometry(5.2, 0.22, 3.2), capTopMat);
        capTopPlate.position.set(0, 1.25, 0);
        const capBotPlate = new THREE.Mesh(new THREE.BoxGeometry(5.2, 0.22, 3.2), capBotMat);
        capBotPlate.position.set(0, -1.25, 0);

        const leadGeo = new THREE.CylinderGeometry(0.06, 0.06, 1.2, 12);
        const topLead = new THREE.Mesh(leadGeo, new THREE.MeshStandardMaterial({ color: 0xf87171, metalness: 0.6 }));
        topLead.position.set(0, 1.95, 0);
        const botLead = new THREE.Mesh(leadGeo, new THREE.MeshStandardMaterial({ color: 0x60a5fa, metalness: 0.6 }));
        botLead.position.set(0, -1.95, 0);

        capDielectricMat = new THREE.MeshStandardMaterial({
          color: 0x38bdf8,
          transparent: true,
          opacity: 0.24,
          roughness: 0.15,
        });
        const dielectricSlab = new THREE.Mesh(new THREE.BoxGeometry(4.9, 2.2, 2.9), capDielectricMat);

        dynamicGroup.add(capTopPlate, capBotPlate, topLead, botLead, dielectricSlab);

        for (let ix = -1.8; ix <= 1.8; ix += 1.2) {
          for (let iz = -0.8; iz <= 0.8; iz += 0.8) {
            const arr = new THREE.ArrowHelper(
              new THREE.Vector3(0, -1, 0),
              new THREE.Vector3(ix, 1.0, iz),
              2.0,
              0x38bdf8,
              0.24,
              0.12
            );
            dynamicGroup.add(arr);
            capFieldArrows.push(arr);
          }
        }

        // Polarized molecular dipoles inside dielectric (− near top + plate, + near bottom − plate)
        const dipPosGeo = new THREE.SphereGeometry(0.11, 10, 10);
        const dipPosMat = new THREE.MeshStandardMaterial({ color: 0xf87171, emissive: 0x991b1b });
        const dipNegMat = new THREE.MeshStandardMaterial({ color: 0x60a5fa, emissive: 0x1e40af });
        for (let ix = -1.2; ix <= 1.2; ix += 1.2) {
          for (let iz = -0.45; iz <= 0.45; iz += 0.9) {
            const grp = new THREE.Group();
            grp.position.set(ix, 0, iz);
            const negOrb = new THREE.Mesh(dipPosGeo, dipNegMat);
            negOrb.position.y = 0.14;
            const posOrb = new THREE.Mesh(dipPosGeo, dipPosMat);
            posOrb.position.y = -0.14;
            grp.add(negOrb, posOrb);
            dynamicGroup.add(grp);
            capDipoles.push(grp);
          }
        }

        capSparkMesh = new THREE.Mesh(
          new THREE.CylinderGeometry(0.08, 0.08, 2.3, 8),
          new THREE.MeshBasicMaterial({ color: 0xfef08a })
        );
        capSparkMesh.visible = false;
        dynamicGroup.add(capSparkMesh);
      } else {
        const topPlate = new THREE.Mesh(
          new THREE.BoxGeometry(6.2, 0.18, 3.0),
          new THREE.MeshStandardMaterial({ color: 0xef4444, emissive: 0x7f1d1d, emissiveIntensity: 0.25, roughness: 0.35 })
        );
        topPlate.position.set(0, 1.5, 0);
        const botPlate = new THREE.Mesh(
          new THREE.BoxGeometry(6.2, 0.18, 3.0),
          new THREE.MeshStandardMaterial({ color: 0x3b82f6, emissive: 0x1e3a8a, emissiveIntensity: 0.25, roughness: 0.35 })
        );
        botPlate.position.set(0, -1.5, 0);
        dynamicGroup.add(topPlate, botPlate);

        for (let ix = -2; ix <= 2; ix += 1.3) {
          for (let iz = -0.8; iz <= 0.8; iz += 0.8) {
            const eArr = new THREE.ArrowHelper(
              new THREE.Vector3(0, -1, 0),
              new THREE.Vector3(ix, 1.25, iz),
              2.5,
              0x38bdf8,
              0.24,
              0.12
            );
            dynamicGroup.add(eArr);
          }
        }

        parabolaTrail = new THREE.Line(
          new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(-2.8, 0, 0), new THREE.Vector3(2.8, 0, 0)]),
          new THREE.LineBasicMaterial({ color: 0xfde047, transparent: true, opacity: 0.55 })
        );
        electronOrb = new THREE.Mesh(
          new THREE.SphereGeometry(0.22, 20, 20),
          new THREE.MeshStandardMaterial({ color: 0xfacc15, emissive: 0xca8a04 })
        );
        particleVelArrow = new THREE.ArrowHelper(new THREE.Vector3(1, 0, 0), new THREE.Vector3(), 0.9, 0x22c55e, 0.2, 0.12);
        particleAccArrow = new THREE.ArrowHelper(new THREE.Vector3(0, 1, 0), new THREE.Vector3(), 0.9, 0xef4444, 0.22, 0.13);
        dynamicGroup.add(parabolaTrail, electronOrb, particleVelArrow, particleAccArrow);
      }
    }

    // 4. CIRCUIT 3D SCENE
    let driftElectrons: THREE.Mesh[] = [];
    let ionCores: THREE.Mesh[] = [];
    let circuitLoopCharges: THREE.Mesh[] = [];
    let rheostatSliderMesh: THREE.Mesh | null = null;
    let bulbFilamentMat: THREE.MeshStandardMaterial | null = null;
    let bulbPointLight: THREE.PointLight | null = null;
    let ammeterNeedlePivot: THREE.Group | null = null;

    if (cur.scene === "circuit") {
      if (cur.circuitMode === "micro") {
        const glassTube = new THREE.Mesh(
          new THREE.CylinderGeometry(1.45, 1.45, 7.6, 28, 1, true),
          new THREE.MeshStandardMaterial({
            color: 0xf59e0b,
            transparent: true,
            opacity: 0.22,
            roughness: 0.15,
            side: THREE.DoubleSide,
          })
        );
        glassTube.rotation.z = Math.PI / 2;
        dynamicGroup.add(glassTube);

        // End rings showing (+) right end and (-) left end matching wireEArrow (-1,0,0)
        const posRing = new THREE.Mesh(
          new THREE.TorusGeometry(1.46, 0.06, 12, 32),
          new THREE.MeshStandardMaterial({ color: 0xef4444, emissive: 0x991b1b })
        );
        posRing.rotation.y = Math.PI / 2;
        posRing.position.x = 3.8;
        const negRing = new THREE.Mesh(
          new THREE.TorusGeometry(1.46, 0.06, 12, 32),
          new THREE.MeshStandardMaterial({ color: 0x3b82f6, emissive: 0x1e40af })
        );
        negRing.rotation.y = Math.PI / 2;
        negRing.position.x = -3.8;
        dynamicGroup.add(posRing, negRing);

        // E-field & drift acceleration arrows inside wire
        const wireEArrow = new THREE.ArrowHelper(
          new THREE.Vector3(-1, 0, 0),
          new THREE.Vector3(1.5, 1.85, 0),
          3.0,
          0xfacc15,
          0.25,
          0.14
        );
        const wireAArrow = new THREE.ArrowHelper(
          new THREE.Vector3(1, 0, 0),
          new THREE.Vector3(-1.5, -1.85, 0),
          3.0,
          0xef4444,
          0.25,
          0.14
        );
        dynamicGroup.add(wireEArrow, wireAArrow);

        const ionGeo = new THREE.SphereGeometry(0.18, 16, 16);
        const ionMat = new THREE.MeshStandardMaterial({ color: 0xf97316, emissive: 0x7c2d12 });
        for (let ix = -2.8; ix <= 2.8; ix += 1.4) {
          for (let iy = -0.65; iy <= 0.65; iy += 0.65) {
            for (let iz = -0.5; iz <= 0.5; iz += 1.0) {
              const ion = new THREE.Mesh(ionGeo, ionMat);
              ion.userData = { bx: ix, by: iy, bz: iz, phase: ix * 1.7 + iy * 2.3 + iz };
              ion.position.set(ix, iy, iz);
              dynamicGroup.add(ion);
              ionCores.push(ion);
            }
          }
        }

        const eGeo = new THREE.SphereGeometry(0.11, 14, 14);
        const eMat = new THREE.MeshStandardMaterial({ color: 0x38bdf8, emissive: 0x0284c7, emissiveIntensity: 0.7 });
        for (let i = 0; i < 36; i++) {
          const e = new THREE.Mesh(eGeo, eMat);
          e.userData = {
            x: -3.6 + (i / 36) * 7.2,
            y: Math.sin(i * 2.1) * 0.9,
            z: Math.cos(i * 1.7) * 0.9,
          };
          dynamicGroup.add(e);
          driftElectrons.push(e);
        }
      } else {
        const board = new THREE.Mesh(
          new THREE.BoxGeometry(8.8, 0.24, 5.4),
          new THREE.MeshStandardMaterial({ color: 0x1e293b, roughness: 0.65 })
        );
        board.position.y = -0.5;
        dynamicGroup.add(board);

        // Battery unit on left rail with explicit (+) red & (-) blue terminals
        const batBody = new THREE.Mesh(
          new THREE.BoxGeometry(1.25, 0.92, 1.95),
          new THREE.MeshStandardMaterial({ color: 0x0f766e, roughness: 0.4 })
        );
        batBody.position.set(-3.0, 0.1, 0);
        const batCapPos = new THREE.Mesh(
          new THREE.CylinderGeometry(0.16, 0.16, 0.28, 16),
          new THREE.MeshStandardMaterial({ color: 0xef4444, emissive: 0x7f1d1d })
        );
        batCapPos.position.set(-3.0, 0.68, -0.62);
        const batCapNeg = new THREE.Mesh(
          new THREE.CylinderGeometry(0.16, 0.16, 0.28, 16),
          new THREE.MeshStandardMaterial({ color: 0x3b82f6, emissive: 0x1e3a8a })
        );
        batCapNeg.position.set(-3.0, 0.68, 0.62);
        dynamicGroup.add(batBody, batCapPos, batCapNeg);

        // Rheostat R_N on back rail: ceramic cylinder + copper coils + sliding wiper
        const rheoBase = new THREE.Mesh(
          new THREE.CylinderGeometry(0.3, 0.3, 3.2, 20),
          new THREE.MeshStandardMaterial({ color: 0x475569, metalness: 0.45 })
        );
        rheoBase.rotation.z = Math.PI / 2;
        rheoBase.position.set(0.1, 0.25, -1.65);
        dynamicGroup.add(rheoBase);

        const coilMat = new THREE.MeshStandardMaterial({ color: 0xd97706, metalness: 0.75, roughness: 0.25 });
        for (let cx = -1.35; cx <= 1.55; cx += 0.24) {
          const ring = new THREE.Mesh(new THREE.TorusGeometry(0.32, 0.035, 8, 18), coilMat);
          ring.rotation.y = Math.PI / 2;
          ring.position.set(cx, 0.25, -1.65);
          dynamicGroup.add(ring);
        }

        const sliderRail = new THREE.Mesh(
          new THREE.CylinderGeometry(0.05, 0.05, 3.4, 10),
          new THREE.MeshStandardMaterial({ color: 0x94a3b8, metalness: 0.8 })
        );
        sliderRail.rotation.z = Math.PI / 2;
        sliderRail.position.set(0.1, 0.88, -1.65);
        dynamicGroup.add(sliderRail);

        rheostatSliderMesh = new THREE.Mesh(
          new THREE.BoxGeometry(0.42, 0.55, 0.54),
          new THREE.MeshStandardMaterial({ color: 0xf97316, emissive: 0x9a3412, emissiveIntensity: 0.25 })
        );
        rheostatSliderMesh.position.set(0.1, 0.72, -1.65);
        dynamicGroup.add(rheostatSliderMesh);

        // Analog Ammeter unit on front rail with rotating needle
        const ammeterBody = new THREE.Mesh(
          new THREE.BoxGeometry(1.5, 0.55, 1.05),
          new THREE.MeshStandardMaterial({ color: 0x0f172a, roughness: 0.4 })
        );
        ammeterBody.position.set(0.0, -0.05, 1.65);
        const ammeterFace = new THREE.Mesh(
          new THREE.CylinderGeometry(0.42, 0.42, 0.08, 24),
          new THREE.MeshStandardMaterial({ color: 0xf8fafc, roughness: 0.2 })
        );
        ammeterFace.position.set(0.0, 0.24, 1.65);
        ammeterNeedlePivot = new THREE.Group();
        ammeterNeedlePivot.position.set(0.0, 0.3, 1.65);
        const needle = new THREE.Mesh(
          new THREE.BoxGeometry(0.05, 0.03, 0.36),
          new THREE.MeshBasicMaterial({ color: 0xef4444 })
        );
        needle.position.z = -0.14;
        ammeterNeedlePivot.add(needle);
        dynamicGroup.add(ammeterBody, ammeterFace, ammeterNeedlePivot);

        // Light bulb / load on right rail
        const bulbSocket = new THREE.Mesh(
          new THREE.CylinderGeometry(0.36, 0.42, 0.45, 20),
          new THREE.MeshStandardMaterial({ color: 0x94a3b8, metalness: 0.7 })
        );
        bulbSocket.position.set(3.0, -0.1, 0.15);
        const bulbGlass = new THREE.Mesh(
          new THREE.SphereGeometry(0.68, 24, 24),
          new THREE.MeshStandardMaterial({ color: 0xfef9c3, transparent: true, opacity: 0.32, roughness: 0.1 })
        );
        bulbGlass.position.set(3.0, 0.62, 0.15);
        bulbFilamentMat = new THREE.MeshStandardMaterial({
          color: 0xfef08a,
          emissive: 0xf59e0b,
          emissiveIntensity: 1.0,
        });
        const filament = new THREE.Mesh(new THREE.TorusGeometry(0.22, 0.05, 10, 24), bulbFilamentMat);
        filament.position.set(3.0, 0.58, 0.15);
        bulbPointLight = new THREE.PointLight(0xfde047, 2.0, 9);
        bulbPointLight.position.set(3.0, 0.7, 0.15);
        dynamicGroup.add(bulbSocket, bulbGlass, filament, bulbPointLight);

        // 3D Copper bus rails forming closed loop
        const wireMat = new THREE.MeshStandardMaterial({ color: 0xd97706, metalness: 0.7, roughness: 0.3 });
        const topWire = new THREE.Mesh(new THREE.CylinderGeometry(0.065, 0.065, 6.0, 12), wireMat);
        topWire.rotation.z = Math.PI / 2;
        topWire.position.set(0, -0.1, -1.65);
        const botWire = new THREE.Mesh(new THREE.CylinderGeometry(0.065, 0.065, 6.0, 12), wireMat);
        botWire.rotation.z = Math.PI / 2;
        botWire.position.set(0, -0.1, 1.65);
        const leftWire = new THREE.Mesh(new THREE.CylinderGeometry(0.065, 0.065, 3.3, 12), wireMat);
        leftWire.rotation.x = Math.PI / 2;
        leftWire.position.set(-3.0, -0.1, 0);
        const rightWire = new THREE.Mesh(new THREE.CylinderGeometry(0.065, 0.065, 3.3, 12), wireMat);
        rightWire.rotation.x = Math.PI / 2;
        rightWire.position.set(3.0, -0.1, 0);
        dynamicGroup.add(topWire, botWire, leftWire, rightWire);

        const cGeo = new THREE.SphereGeometry(0.11, 12, 12);
        const cMat = new THREE.MeshStandardMaterial({ color: 0x38bdf8, emissive: 0x0284c7, emissiveIntensity: 0.8 });
        for (let i = 0; i < 24; i++) {
          const c = new THREE.Mesh(cGeo, cMat);
          c.userData = { u: i / 24 };
          dynamicGroup.add(c);
          circuitLoopCharges.push(c);
        }
      }
    }

    const stepFrame = (dt: number) => {
      const p = paramsRef.current;
      const spd = p.speed ?? 1;
      const showVec = p.showVectors !== false;
      if (p.running !== false) {
        simTime += dt * spd;
      }

      // 1. Update Simple Pendulum / Spring 3D
      if (p.scene === "spring" && block1) {
        const curDampKey = `${p.damping}-${p.resSubMode}-${p.dampingGamma}`;
        if (curDampKey !== prevDampingKey) {
          prevDampingKey = curDampKey;
          simTime = 0;
        }
        const gamma3D = p.dampingGamma ?? 0.38;
        const isForced3D = p.springMode === "resonance" && p.resSubMode === "forced";
        if (trackMat3D) {
          trackMat3D.color.setHex(p.damping ? 0x78350f : 0x1e293b);
          trackMat3D.roughness = p.damping ? 0.95 : 0.6;
        }
        if (p.springMode === "pendulum" && pendulumCord) {
          const gVal = p.gravityG ?? 9.81;
          const lenM = p.pendulumLen ?? 1.2;
          const wP = p.omega0 ?? Math.sqrt(gVal / Math.max(0.15, lenM));
          const alpha0 = ((p.pendulumAngleDeg ?? 12) * Math.PI) / 180;
          const phi0 = ((p.phi0Deg ?? 0) * Math.PI) / 180;
          const dampF = p.damping ? Math.exp(-gamma3D * simTime) : 1;
          const alpha = alpha0 * dampF * Math.cos(wP * simTime + phi0);
          const omegaAng = -wP * alpha0 * dampF * Math.sin(wP * simTime + phi0);
          const visL = Math.min(4.2, Math.max(2.2, lenM * 2.3));
          const bx = visL * Math.sin(alpha);
          const by = 3.18 - visL * Math.cos(alpha);
          block1.position.set(bx, by, 0);

          updateLineEndpoints(pendulumCord, 0, 3.18, 0, bx, by, 0);

          _tangUnit.set(Math.cos(alpha), Math.sin(alpha), 0);
          _normUnit.set(-Math.sin(alpha), Math.cos(alpha), 0); // toward pivot
          const aTang = -gVal * Math.sin(alpha);
          const vTang = visL * omegaAng;
          const aNorm = (vTang * vTang) / visL;

          if (arrowV) {
            arrowV.visible = showVec && Math.abs(vTang) > 0.03;
            arrowV.position.set(bx, by, 0);
            _dirVec.copy(_tangUnit).multiplyScalar(vTang >= 0 ? 1 : -1);
            arrowV.setDirection(_dirVec);
            arrowV.setLength(Math.max(0.25, Math.min(1.6, Math.abs(vTang) * 0.9)), 0.22, 0.14);
          }
          if (arrowA) {
            _aTotalVec
              .set(0, 0, 0)
              .addScaledVector(_tangUnit, aTang * 0.45)
              .addScaledVector(_normUnit, aNorm * 0.25);
            const aLen = _aTotalVec.length();
            arrowA.visible = showVec && aLen > 0.05;
            arrowA.position.set(bx, by, 0);
            if (aLen > 0.01) {
              arrowA.setDirection(_aTotalVec.normalize());
              arrowA.setLength(Math.max(0.3, Math.min(1.7, aLen)), 0.24, 0.15);
            }
          }
          if (arrowF) {
            arrowF.visible = showVec;
            arrowF.position.set(bx, by, 0);
            arrowF.setDirection(_normUnit); // Tension T along string toward pivot
            arrowF.setLength(1.15, 0.2, 0.12);
          }
          if (arrowFriction) {
            arrowFriction.visible = Boolean(p.damping) && showVec && Math.abs(vTang) > 0.04;
            arrowFriction.position.set(bx, by, 0);
            _dirVec.copy(_tangUnit).multiplyScalar(vTang >= 0 ? -1 : 1);
            arrowFriction.setDirection(_dirVec);
            arrowFriction.setLength(Math.max(0.35, Math.min(1.1, gamma3D * 1.4)), 0.2, 0.12);
          }
        } else if (springLine1) {
          const w = p.omega0 ?? Math.sqrt((p.k ?? 50) / Math.max(0.05, p.m ?? 0.4));
          const A = isForced3D ? (p.resonanceAmp ?? 0.1) : (p.amplitude ?? 0.1);
          const phi0 = ((p.phi0Deg ?? 0) * Math.PI) / 180;
          const dampFactor = p.damping && !isForced3D ? Math.exp(-gamma3D * simTime) : 1;
          const wEff = isForced3D ? 2 * Math.PI * (p.driveFreq ?? 1.5) : w;
          const xMeters = A * dampFactor * Math.cos(wEff * simTime + phi0);
          const vMeters = -wEff * A * dampFactor * Math.sin(wEff * simTime + phi0);
          const aMeters = -wEff * wEff * xMeters;
          const visScale = 14;
          const disp = xMeters * visScale;

          if (p.springMode === "vertical") {
            const eqY = -(p.deltaL0 ?? 0.08) * 4;
            const massY = Math.max(-1.45, Math.min(2.1, eqY - disp));
            block1.position.set(0, massY, 0);
            updateHelixBuffer(springLine1.geometry, 0, 3.15, 0, 0, massY + 0.36, 0, 12, 0.34);
            if (arrowV) {
              arrowV.visible = showVec && Math.abs(vMeters) > 0.02;
              arrowV.position.set(0.65, massY, 0);
              _dirVec.set(0, vMeters >= 0 ? -1 : 1, 0);
              arrowV.setDirection(_dirVec);
              arrowV.setLength(Math.max(0.25, Math.min(1.6, Math.abs(vMeters) * 1.1)), 0.22, 0.14);
            }
            if (arrowA) {
              arrowA.visible = showVec && Math.abs(aMeters) > 0.05;
              arrowA.position.set(-0.65, massY, 0);
              _dirVec.set(0, aMeters >= 0 ? -1 : 1, 0);
              arrowA.setDirection(_dirVec);
              arrowA.setLength(Math.max(0.28, Math.min(1.7, Math.abs(aMeters) * 0.11)), 0.24, 0.15);
            }
            if (arrowF) {
              arrowF.visible = showVec;
              arrowF.position.set(0, massY + 0.42, 0);
              arrowF.setDirection(_upY);
              arrowF.setLength(0.9, 0.2, 0.12);
            }
            if (arrowFriction) {
              arrowFriction.visible = Boolean(p.damping) && showVec && Math.abs(vMeters) > 0.02;
              arrowFriction.position.set(0, massY, 0.52);
              _dirVec.set(0, vMeters >= 0 ? 1 : -1, 0);
              arrowFriction.setDirection(_dirVec);
              arrowFriction.setLength(Math.max(0.4, Math.min(1.15, gamma3D * 1.4)), 0.22, 0.14);
            }
          } else {
            const xWorld = 0.2 + disp;
            block1.position.set(xWorld, -0.06, 0);
            updateHelixBuffer(springLine1.geometry, -3.86, -0.06, 0, xWorld - 0.41, -0.06, 0, 12, 0.3);
            if (arrowV) {
              arrowV.visible = showVec && Math.abs(vMeters) > 0.02;
              arrowV.position.set(xWorld, 0.56, 0);
              _dirVec.set(vMeters >= 0 ? 1 : -1, 0, 0);
              arrowV.setDirection(_dirVec);
              arrowV.setLength(Math.max(0.25, Math.min(1.7, Math.abs(vMeters) * 1.1)), 0.22, 0.14);
            }
            if (arrowA) {
              arrowA.visible = showVec && Math.abs(aMeters) > 0.05;
              arrowA.position.set(xWorld, 0.94, 0);
              _dirVec.set(aMeters >= 0 ? 1 : -1, 0, 0);
              arrowA.setDirection(_dirVec);
              arrowA.setLength(Math.max(0.28, Math.min(1.7, Math.abs(aMeters) * 0.11)), 0.24, 0.15);
            }
            if (arrowF) {
              arrowF.visible = false;
            }
            if (arrowFriction) {
              arrowFriction.visible = Boolean(p.damping) && showVec && Math.abs(vMeters) > 0.02;
              arrowFriction.position.set(xWorld, -0.4, 0.25);
              _dirVec.set(vMeters >= 0 ? -1 : 1, 0, 0);
              arrowFriction.setDirection(_dirVec);
              arrowFriction.setLength(Math.max(0.45, Math.min(1.25, gamma3D * 1.5)), 0.22, 0.14);
            }
          }
        }
      }

      // 2. Update Wave 3D
      if (p.scene === "wave") {
        if (p.waveMode === "water" && waterMesh) {
          const posAttr = waterMesh.geometry.attributes.position as THREE.BufferAttribute;
          const normAttr = waterMesh.geometry.attributes.normal as THREE.BufferAttribute;
          const colAttr = waterMesh.geometry.attributes.color as THREE.BufferAttribute;
          const worldPerCm = 11.2 / 26;
          const sep = Math.max(1.2, (p.srcSepCm ?? 10) * worldPerCm);
          const halfSep = sep * 0.5;
          const lam = Math.max(0.48, (p.waterLambdaCm ?? 2.4) * worldPerCm);
          const kW = (2 * Math.PI) / lam;
          const baseAmp = Math.min(0.22, lam * 0.21);
          const w = 2 * Math.PI * 1.45;
          const phaseDiff = p.oppositePhase ? Math.PI : 0;

          // Oscillate the two physical source plungers S1 & S2 vertically in phase / opposite phase
          const osc1 = baseAmp * 1.35 * Math.cos(w * simTime);
          const osc2 = baseAmp * 1.35 * Math.cos(w * simTime + phaseDiff);
          const srcY1 = 0.34 + osc1;
          const srcY2 = 0.34 + osc2;
          if (srcSphere1) srcSphere1.position.set(-halfSep, srcY1, 0);
          if (srcSphere2) srcSphere2.position.set(halfSep, srcY2, 0);
          if (srcRod1) {
            const len1 = Math.max(0.4, 2.15 - srcY1);
            srcRod1.scale.y = len1 / 1.8;
            srcRod1.position.set(-halfSep, srcY1 + len1 / 2, 0);
          }
          if (srcRod2) {
            const len2 = Math.max(0.4, 2.15 - srcY2);
            srcRod2.scale.y = len2 / 1.8;
            srcRod2.position.set(halfSep, srcY2 + len2 / 2, 0);
          }
          if (srcHalo1) {
            const pulse1 = (simTime * 1.45) % 1;
            srcHalo1.position.set(-halfSep, 0.24 + osc1 * 0.35, 0);
            srcHalo1.scale.setScalar(0.65 + pulse1 * 2.0);
            (srcHalo1.material as THREE.MeshBasicMaterial).opacity = (1 - pulse1) * 0.8;
          }
          if (srcHalo2) {
            const pulse2 = (simTime * 1.45 + (p.oppositePhase ? 0.5 : 0)) % 1;
            srcHalo2.position.set(halfSep, 0.24 + osc2 * 0.35, 0);
            srcHalo2.scale.setScalar(0.65 + pulse2 * 2.0);
            (srcHalo2.material as THREE.MeshBasicMaterial).opacity = (1 - pulse2) * 0.8;
          }

          const evalWaterY = (wx: number, wz: number) => {
            const d1 = Math.hypot(wx + halfSep, wz);
            const d2 = Math.hypot(wx - halfSep, wz);
            const a1 = baseAmp / Math.sqrt(1 + 0.16 * d1);
            const a2 = baseAmp / Math.sqrt(1 + 0.16 * d2);
            return (
              a1 * Math.cos(w * simTime - kW * d1) +
              a2 * Math.cos(w * simTime - kW * d2 + phaseDiff)
            );
          };

          const posArr = posAttr.array as Float32Array;
          const normArr = normAttr.array as Float32Array;
          const colArr = colAttr.array as Float32Array;
          const maxPossibleY = Math.max(0.18, baseAmp * 2.0);
          const wt = w * simTime;

          for (let i = 0; i < posAttr.count; i++) {
            const i3 = i * 3;
            const x = posArr[i3];
            const z = posArr[i3 + 2];
            const dx1 = x + halfSep;
            const dx2 = x - halfSep;
            const d1 = Math.hypot(dx1, z);
            const d2 = Math.hypot(dx2, z);
            const r1Safe = Math.max(0.18, d1);
            const r2Safe = Math.max(0.18, d2);
            const a1 = baseAmp / Math.sqrt(1 + 0.16 * d1);
            const a2 = baseAmp / Math.sqrt(1 + 0.16 * d2);
            const ph1 = wt - kW * d1;
            const ph2 = wt - kW * d2 + phaseDiff;
            const c1 = Math.cos(ph1);
            const s1 = Math.sin(ph1);
            const c2 = Math.cos(ph2);
            const s2 = Math.sin(ph2);

            const y = a1 * c1 + a2 * c2;
            posArr[i3 + 1] = y;

            // Analytic surface normal for silky-smooth glossy lighting at 60 FPS
            const k1 = (a1 * kW * s1) / r1Safe;
            const k2 = (a2 * kW * s2) / r2Safe;
            const dydx = k1 * dx1 + k2 * dx2;
            const dydz = (k1 + k2) * z;
            const invLen = 1 / Math.sqrt(dydx * dydx + 1 + dydz * dydz);
            normArr[i3] = -dydx * invLen;
            normArr[i3 + 1] = invLen;
            normArr[i3 + 2] = -dydz * invLen;

            // Smooth ocean-blue color gradient (deep navy trough -> sapphire mid -> bright cyan-white crest)
            const u = Math.max(0, Math.min(1, (y / maxPossibleY + 1) * 0.5));
            if (u < 0.5) {
              const s = u * 2;
              colArr[i3] = 0.04 + s * 0.06;
              colArr[i3 + 1] = 0.18 + s * 0.34;
              colArr[i3 + 2] = 0.38 + s * 0.42;
            } else {
              const s = (u - 0.5) * 2;
              colArr[i3] = 0.1 + s * 0.78;
              colArr[i3 + 1] = 0.52 + s * 0.45;
              colArr[i3 + 2] = 0.8 + s * 0.2;
            }
          }
          posAttr.needsUpdate = true;
          normAttr.needsUpdate = true;
          colAttr.needsUpdate = true;

          // Update synchronized 3D Probe M & lines S1->M, S2->M
          const xM = ((p.waterProbeXNorm ?? 0.62) - 0.5) * 11.2;
          const zM = ((p.waterProbeYNorm ?? 0.34) - 0.5) * 8.0;
          const yM = 0.28 + evalWaterY(xM, zM);
          if (waterProbeOrb) {
            waterProbeOrb.position.set(xM, yM, zM);
          }
          if (waterProbeLine1) {
            updateLineEndpoints(waterProbeLine1, -halfSep, srcY1, 0, xM, yM, zM);
          }
          if (waterProbeLine2) {
            updateLineEndpoints(waterProbeLine2, halfSep, srcY2, 0, xM, yM, zM);
          }

          // Update floating buoy markers to prove water particles oscillate UP & DOWN around equilibrium
          waterBuoys.forEach((b) => {
            b.mesh.position.set(b.x, 0.26 + evalWaterY(b.x, b.z), b.z);
          });
        } else if (p.waveMode === "young" && youngScreenMat && youngLaserMat && youngScreenMesh) {
          const isWhite = Boolean(p.isWhiteLight);
          const lamNm = p.lightNm ?? 600;
          const aMm = Math.max(0.2, p.slitAMm ?? 1.0);
          const dM = Math.max(0.5, p.screenDM ?? 2.0);
          const xMm = p.screenXMm ?? 0;
          const fringeI = ((lamNm * 1e-3) * dM) / aMm;
          const rgb = isWhite ? new THREE.Color(0xe2e8f0) : wavelengthNmToColor(lamNm);
          youngLaserMat.color.copy(rgb);

          const slitX = -1.0;
          const slitHalf = 0.22 + ((aMm - 0.2) / 2.8) * 0.62;
          const scrX = 1.65 + ((dM - 0.5) / 2.7) * 2.45;
          const scrW = 3.5;
          const X_MAX = 10.0;
          const iWorld = Math.max(0.08, (fringeI / X_MAX) * (scrW / 2));

          // Update dynamic double-slit barrier openings & glowing dots (grounded at y = 0.15)
          const slitGap = 0.08;
          if (youngBarMid && youngBarTop && youngBarBot) {
            const midSpan = Math.max(0.12, 2 * slitHalf - slitGap);
            youngBarMid.scale.set(1, 1, midSpan / 0.65);
            youngBarMid.position.set(slitX, 0.15, 0);
            const sideSpan = Math.max(0.2, 1.85 - (slitHalf + slitGap * 0.5));
            youngBarTop.scale.set(1, 1, sideSpan / 1.3);
            youngBarTop.position.set(slitX, 0.15, -(slitHalf + slitGap * 0.5 + sideSpan / 2));
            youngBarBot.scale.set(1, 1, sideSpan / 1.3);
            youngBarBot.position.set(slitX, 0.15, slitHalf + slitGap * 0.5 + sideSpan / 2);
          }
          youngSlitDot1?.position.set(slitX + 0.06, 0.2, -slitHalf);
          youngSlitDot2?.position.set(slitX + 0.06, 0.2, slitHalf);

          // Move observation screen + backing frame dynamically with D
          youngScreenMesh.position.set(scrX, 0.25, 0);
          youngScreenBack?.position.set(scrX + 0.06, 0.22, 0);

          // Animate incoming rings from laser toward slits
          youngIncomingRings.forEach((ring) => {
            const ud = ring.userData as { phaseOffset: number };
            const prog = (simTime * 0.8 + ud.phaseOffset) % 1;
            ring.position.set(-3.7 + prog * 2.6, 0.2, 0);
            ring.scale.setScalar(0.8 + prog * 2.4);
            const mat = ring.material as THREE.MeshBasicMaterial;
            mat.color.copy(rgb);
            mat.opacity = Math.max(0.08, 0.55 * (1 - prog * 0.5));
          });

          // Update 3D Wave Interference Field Mesh (exact bright & dark lanes leading to screen!)
          if (youngFieldMesh) {
            const fieldSpan = Math.max(0.8, scrX - (slitX + 0.06));
            youngFieldMesh.scale.set(fieldSpan / 4.8, 1, 1);
            youngFieldMesh.position.set(slitX + 0.06 + fieldSpan / 2, -0.05, 0);
            const geo = youngFieldMesh.geometry as THREE.PlaneGeometry;
            const pos = geo.attributes.position as THREE.BufferAttribute;
            const colAttr = geo.attributes.color as THREE.BufferAttribute;
            const dWorld = scrX - slitX;
            const envLambda = Math.max(0.05, (2 * slitHalf * iWorld) / dWorld);
            const kEnv = (2 * Math.PI) / envLambda;
            const kProp = 10.5;
            const wTime = simTime * 6.0;

            for (let idx = 0; idx < pos.count; idx++) {
              const localX = pos.getX(idx);
              const worldX = slitX + 0.06 + ((localX + 2.4) / 4.8) * fieldSpan;
              const worldZ = pos.getZ(idx);
              const r1 = Math.hypot(worldX - slitX, worldZ + slitHalf);
              const r2 = Math.hypot(worldX - slitX, worldZ - slitHalf);
              const env = Math.cos(0.5 * kEnv * (r2 - r1));
              const carrier = Math.sin(0.5 * kProp * (r1 + r2) - wTime);
              const atten = 1 / (1 + 0.12 * (r1 + r2));
              const waveY = 0.16 * env * carrier * atten;
              pos.setY(idx, waveY);

              const bright = Math.min(1, env * env * 0.85 + Math.max(0, env * carrier) * 0.45);
              colAttr.setXYZ(
                idx,
                0.04 + rgb.r * bright * 0.96,
                0.05 + rgb.g * bright * 0.95,
                0.08 + rgb.b * bright * 0.92
              );
            }
            pos.needsUpdate = true;
            colAttr.needsUpdate = true;
          }

          // Update target sphere M on screen + animated photon rays d1, d2
          const zM = Math.max(-scrW / 2 + 0.05, Math.min(scrW / 2 - 0.05, (xMm / X_MAX) * (scrW / 2)));
          _pS1.set(slitX + 0.06, 0.2, -slitHalf);
          _pS2.set(slitX + 0.06, 0.2, slitHalf);
          _pM.set(scrX - 0.06, 0.25, zM);
          youngProbeM?.position.copy(_pM);

          if (youngRayLine1) {
            updateLineEndpoints(youngRayLine1, _pS1.x, _pS1.y, _pS1.z, _pM.x, _pM.y, _pM.z);
          }
          if (youngRayLine2) {
            updateLineEndpoints(youngRayLine2, _pS2.x, _pS2.y, _pS2.z, _pM.x, _pM.y, _pM.z);
          }
          youngPhotonBeads1.forEach((b, i) => {
            const u = (simTime * 0.45 + i / youngPhotonBeads1.length) % 1;
            b.position.lerpVectors(_pS1, _pM, u);
          });
          youngPhotonBeads2.forEach((b, i) => {
            const u = (simTime * 0.45 + i / youngPhotonBeads2.length) % 1;
            b.position.lerpVectors(_pS2, _pM, u);
          });

          // Update Observation Screen canvas texture ONLY when optical parameters change
          const curYoungTexKey = `${isWhite ? 1 : 0}-${lamNm}-${aMm.toFixed(2)}-${dM.toFixed(2)}-${xMm.toFixed(2)}`;
          if (curYoungTexKey !== prevYoungTexKey) {
            prevYoungTexKey = curYoungTexKey;
            const map = youngScreenMat.map as THREE.CanvasTexture;
            const imgCanvas = map.image as HTMLCanvasElement;
            const ctx = imgCanvas.getContext("2d");
            if (ctx) {
              ctx.fillStyle = "#040812";
              ctx.fillRect(0, 0, imgCanvas.width, imgCanvas.height);
              for (let px = 0; px < imgCanvas.width; px++) {
                const xSampleMm = (px / (imgCanvas.width - 1)) * (2 * X_MAX) - X_MAX;
                let cr = 0;
                let cg = 0;
                let cb = 0;
                if (isWhite) {
                  for (let l = 390; l <= 750; l += 20) {
                    const iL = ((l * 1e-3) * dM) / aMm;
                    const valW = Math.cos((Math.PI * xSampleMm) / iL) ** 2;
                    const lc = _colorScratch.copy(wavelengthNmToColor(l));
                    cr += lc.r * 255 * valW;
                    cg += lc.g * 255 * valW;
                    cb += lc.b * 255 * valW;
                  }
                  const sc = 3.0 / 19;
                  cr = Math.min(255, Math.round(cr * sc));
                  cg = Math.min(255, Math.round(cg * sc));
                  cb = Math.min(255, Math.round(cb * sc));
                } else {
                  const cosVal = Math.cos((Math.PI * xSampleMm) / Math.max(0.05, fringeI));
                  const intensity = Math.pow(cosVal * cosVal, 0.88);
                  cr = Math.round(rgb.r * 255 * intensity);
                  cg = Math.round(rgb.g * 255 * intensity);
                  cb = Math.round(rgb.b * 255 * intensity);
                }
                ctx.fillStyle = `rgb(${cr}, ${cg}, ${cb})`;
                ctx.fillRect(px, 0, 1, imgCanvas.height);
              }
              const cxO = imgCanvas.width / 2;
              ctx.fillStyle = "rgba(255,255,255,0.4)";
              ctx.fillRect(cxO - 1, 0, 2, imgCanvas.height);
              const mxPx = ((xMm + X_MAX) / (2 * X_MAX)) * imgCanvas.width;
              ctx.fillStyle = "#fbbf24";
              ctx.fillRect(mxPx - 1.5, 0, 3, imgCanvas.height);
              map.needsUpdate = true;
            }
          }
        } else if (waveBeads.length > 0) {
          const n = waveBeads.length;
          if (p.waveMode === "standing") {
            const L = Math.max(0.4, p.stringLenM ?? 1.2);
            const vS = Math.max(5, p.standSpeed ?? 24);
            const fS = Math.max(5, p.standFreq ?? 30);
            const isTwoFixed = (p.fixedEnds ?? 2) === 2;
            const lam = vS / fS;
            const kWave = (2 * Math.PI) / lam;
            const totalLen = 9.0;

            let kLoops = 1;
            let detune = 0;
            let nodeCount = 2;
            if (isTwoFixed) {
              const kExact = (2 * L) / lam;
              kLoops = Math.max(1, Math.round(kExact));
              detune = Math.abs(kExact - kLoops);
              nodeCount = kLoops + 1;
            } else {
              const nHalfOdd = (4 * L) / lam;
              const kIdx = Math.max(0, Math.round((nHalfOdd - 1) / 2));
              detune = Math.abs(nHalfOdd - (2 * kIdx + 1)) / 2;
              kLoops = kIdx + 0.5;
              nodeCount = kIdx + 1;
            }
            const isResonant3D = detune < 0.08;
            const resFactor = Math.max(0.2, 1 - detune * 3.5);
            const kMode3D = (kLoops * Math.PI) / L;
            const timeCos3D = Math.cos(6.5 * simTime);

            const evalStanding3D = (xReal: number) => {
              const base = Math.sin(kMode3D * xReal) * timeCos3D * 1.15 * resFactor;
              if (isResonant3D) return base;
              const env = isTwoFixed ? Math.sin((Math.PI * xReal) / L) : Math.sin((0.5 * Math.PI * xReal) / L);
              return base + 0.16 * env * Math.sin(kWave * xReal - 6.5 * simTime);
            };

            for (let i = 0; i < n; i++) {
              const u = i / (n - 1);
              const xReal = u * L;
              const xWorld = -4.5 + u * totalLen;
              waveBeads[i].position.set(xWorld, evalStanding3D(xReal), 0);
            }
            if (standingRightClamp) standingRightClamp.visible = isTwoFixed;
            if (standingFreeRod) standingFreeRod.visible = !isTwoFixed;
            if (standingFreeRing) {
              standingFreeRing.visible = !isTwoFixed;
              standingFreeRing.position.set(4.54, evalStanding3D(L), 0);
            }
            if (waveSourceOrb && waveSourceRod) {
              const drvY = timeCos3D * 0.16;
              waveSourceOrb.position.set(-4.65, drvY, 0);
              waveSourceRod.position.set(-4.75, drvY * 0.5, 0);
            }
            const tb = waveBeads[14].position;
            const vY = -Math.sin(kMode3D * ((14 / (n - 1)) * L)) * Math.sin(6.5 * simTime) * resFactor;
            const aY = -tb.y;
            if (waveBeadArrowV) {
              waveBeadArrowV.visible = Math.abs(vY) > 0.05;
              waveBeadArrowV.position.set(tb.x + 0.25, tb.y, 0);
              waveBeadArrowV.setDirection(new THREE.Vector3(0, vY >= 0 ? 1 : -1, 0));
              waveBeadArrowV.setLength(Math.max(0.25, Math.abs(vY) * 0.9), 0.18, 0.11);
            }
            if (waveBeadArrowA) {
              waveBeadArrowA.visible = Math.abs(aY) > 0.05;
              waveBeadArrowA.position.set(tb.x - 0.25, tb.y, 0);
              waveBeadArrowA.setDirection(new THREE.Vector3(0, aY >= 0 ? 1 : -1, 0));
              waveBeadArrowA.setLength(Math.max(0.25, Math.abs(aY) * 0.9), 0.2, 0.12);
            }
            const halfLoop3D = L / Math.max(0.5, kLoops);
            waveNodeMarkers.forEach((ring, idx) => {
              const xNode = idx * halfLoop3D;
              if (idx < nodeCount && xNode <= L + 0.02) {
                ring.visible = true;
                ring.position.set(-4.5 + (xNode / L) * totalLen, 0, 0);
              } else {
                ring.visible = false;
              }
            });
          } else {
            const kVis = (2 * Math.PI) / 3.2;
            const wVis = 2 * Math.PI * (p.freq ?? 2.0) * 0.55;
            for (let i = 0; i < n; i++) {
              const u = i / (n - 1);
              const x0 = -4.5 + u * 9.0;
              if (p.waveForm === "longitudinal") {
                const dx = 0.26 * Math.sin(wVis * simTime - kVis * (u * 9.0));
                waveBeads[i].position.set(x0 + dx, 0, 0);
              } else {
                const dy = 0.92 * Math.sin(wVis * simTime - kVis * (u * 9.0));
                waveBeads[i].position.set(x0, dy, 0);
              }
            }
            if (waveSourceOrb && waveSourceRod) {
              if (p.waveForm === "longitudinal") {
                const srcDx = 0.26 * Math.sin(wVis * simTime);
                waveSourceOrb.position.set(-4.72 + srcDx, 0, 0);
                waveSourceRod.rotation.z = Math.PI / 2;
                waveSourceRod.position.set(-4.9 + srcDx * 0.5, 0, 0);
              } else {
                const srcDy = 0.92 * Math.sin(wVis * simTime);
                waveSourceOrb.position.set(-4.72, srcDy, 0);
                waveSourceRod.rotation.z = 0;
                waveSourceRod.position.set(-4.78, srcDy * 0.5, 0);
              }
            }
            const tb = waveBeads[14].position;
            const ph = wVis * simTime - kVis * ((14 / (n - 1)) * 9.0);
            const vSign = Math.cos(ph);
            const aSign = -Math.sin(ph);
            if (p.waveForm === "longitudinal") {
              if (waveBeadArrowV) {
                waveBeadArrowV.visible = Math.abs(vSign) > 0.05;
                waveBeadArrowV.position.set(tb.x, 0.35, 0);
                waveBeadArrowV.setDirection(new THREE.Vector3(vSign >= 0 ? 1 : -1, 0, 0));
                waveBeadArrowV.setLength(Math.max(0.25, Math.abs(vSign) * 0.8), 0.18, 0.11);
              }
              if (waveBeadArrowA) {
                waveBeadArrowA.visible = Math.abs(aSign) > 0.05;
                waveBeadArrowA.position.set(tb.x, -0.35, 0);
                waveBeadArrowA.setDirection(new THREE.Vector3(aSign >= 0 ? 1 : -1, 0, 0));
                waveBeadArrowA.setLength(Math.max(0.25, Math.abs(aSign) * 0.8), 0.2, 0.12);
              }
            } else {
              if (waveBeadArrowV) {
                waveBeadArrowV.visible = Math.abs(vSign) > 0.05;
                waveBeadArrowV.position.set(tb.x + 0.25, tb.y, 0);
                waveBeadArrowV.setDirection(new THREE.Vector3(0, vSign >= 0 ? 1 : -1, 0));
                waveBeadArrowV.setLength(Math.max(0.25, Math.abs(vSign) * 0.8), 0.18, 0.11);
              }
              if (waveBeadArrowA) {
                waveBeadArrowA.visible = Math.abs(aSign) > 0.05;
                waveBeadArrowA.position.set(tb.x - 0.25, tb.y, 0);
                waveBeadArrowA.setDirection(new THREE.Vector3(0, aSign >= 0 ? 1 : -1, 0));
                waveBeadArrowA.setLength(Math.max(0.25, Math.abs(aSign) * 0.8), 0.2, 0.12);
              }
            }
          }
        }
      }

      // 3. Update Electric 3D
      if (p.scene === "electric") {
        if (p.elecMode === "charges" && chargeSphere1 && chargeSphere2 && fieldLineGroup) {
          const halfSep = Math.max(0.9, ((p.distanceCm ?? 14) / 25) * 3.0);
          chargeSphere1.position.set(-halfSep, 0, 0);
          chargeSphere2.position.set(halfSep, 0, 0);

          const q1v = p.q1 ?? 4;
          const q2v = p.q2 ?? -4;
          const s1 = 0.8 + Math.min(0.45, Math.abs(q1v) * 0.05);
          const s2 = 0.8 + Math.min(0.45, Math.abs(q2v) * 0.05);
          chargeSphere1.scale.setScalar(s1);
          chargeSphere2.scale.setScalar(s2);
          (chargeSphere1.material as THREE.MeshStandardMaterial).color.setHex(q1v > 0 ? 0xef4444 : q1v < 0 ? 0x3b82f6 : 0x64748b);
          (chargeSphere1.material as THREE.MeshStandardMaterial).emissive.setHex(q1v > 0 ? 0x7f1d1d : q1v < 0 ? 0x1e3a8a : 0x1e293b);
          (chargeSphere2.material as THREE.MeshStandardMaterial).color.setHex(q2v > 0 ? 0xef4444 : q2v < 0 ? 0x3b82f6 : 0x64748b);
          (chargeSphere2.material as THREE.MeshStandardMaterial).emissive.setHex(q2v > 0 ? 0x7f1d1d : q2v < 0 ? 0x1e3a8a : 0x1e293b);

          // Update test probe +q0 resultant E-field vector at M = (0, 1.35, 0)
          if (probeFieldArrow) {
            const mx = 0;
            const my = 1.35;
            const r1sq = Math.max(0.25, (mx + halfSep) ** 2 + my * my);
            const r2sq = Math.max(0.25, (mx - halfSep) ** 2 + my * my);
            const r1 = Math.sqrt(r1sq);
            const r2 = Math.sqrt(r2sq);
            const ex = (q1v * (mx + halfSep)) / (r1sq * r1) + (q2v * (mx - halfSep)) / (r2sq * r2);
            const ey = (q1v * my) / (r1sq * r1) + (q2v * my) / (r2sq * r2);
            const emag = Math.hypot(ex, ey);
            if (emag > 0.05) {
              probeFieldArrow.visible = true;
              probeFieldArrow.setDirection(new THREE.Vector3(ex / emag, ey / emag, 0));
              probeFieldArrow.setLength(Math.min(2.1, Math.max(0.65, emag * 0.7)), 0.24, 0.13);
            } else {
              probeFieldArrow.visible = false;
            }
          }

          const sig = `${q1v}:${q2v}:${halfSep.toFixed(2)}`;
          if (sig !== lastFieldSignature) {
            lastFieldSignature = sig;
            disposeObject3D(fieldLineGroup);
            fieldLineGroup.clear();
            if (fieldTracerGroup) {
              disposeObject3D(fieldTracerGroup);
              fieldTracerGroup.clear();
            }
            const azCount = 8;
            const polarOffsets = [-0.85, -0.35, 0.35, 0.85];
            const sources = [
              { x: -halfSep, q: q1v },
              { x: halfSep, q: q2v },
            ];
            let lineIdx = 0;
            sources.forEach((src) => {
              if (Math.abs(src.q) < 0.2) return;
              const sign = src.q > 0 ? 1 : -1;
              for (let a = 0; a < azCount; a++) {
                const az = (a / azCount) * Math.PI * 2;
                for (const po of polarOffsets) {
                  let px = src.x + 0.45 * Math.cos(po);
                  let py = 0.45 * Math.sin(po) * Math.cos(az);
                  let pz = 0.45 * Math.sin(po) * Math.sin(az);
                  const pts = [new THREE.Vector3(px, py, pz)];
                  for (let step = 0; step < 65; step++) {
                    const r1sq = Math.max(0.18, (px + halfSep) ** 2 + py * py + pz * pz);
                    const r2sq = Math.max(0.18, (px - halfSep) ** 2 + py * py + pz * pz);
                    const r1 = Math.sqrt(r1sq);
                    const r2 = Math.sqrt(r2sq);
                    const ex = (q1v * (px + halfSep)) / (r1sq * r1) + (q2v * (px - halfSep)) / (r2sq * r2);
                    const ey = (q1v * py) / (r1sq * r1) + (q2v * py) / (r2sq * r2);
                    const ez = (q1v * pz) / (r1sq * r1) + (q2v * pz) / (r2sq * r2);
                    const mag = Math.hypot(ex, ey, ez);
                    if (mag < 1e-4) break;
                    px += (sign * ex * 0.14) / mag;
                    py += (sign * ey * 0.14) / mag;
                    pz += (sign * ez * 0.14) / mag;
                    pts.push(new THREE.Vector3(px, py, pz));
                    if (Math.hypot(px, py, pz) > 6.5) break;
                    if (Math.hypot(px + halfSep, py, pz) < 0.42 || Math.hypot(px - halfSep, py, pz) < 0.42) break;
                  }
                  const line = new THREE.Line(
                    new THREE.BufferGeometry().setFromPoints(pts),
                    new THREE.LineBasicMaterial({ color: 0x38bdf8, transparent: true, opacity: 0.55 })
                  );
                  fieldLineGroup?.add(line);

                  // Add 2 smooth animated field-direction tracer dots on subset of field lines
                  if (fieldTracerGroup && lineIdx % 3 === 0 && pts.length > 4) {
                    const pathPts = sign > 0 ? pts : [...pts].reverse();
                    for (const phaseShift of [0, 0.5]) {
                      const tracer = new THREE.Mesh(
                        new THREE.SphereGeometry(0.08, 12, 12),
                        new THREE.MeshBasicMaterial({ color: 0xfde047 })
                      );
                      tracer.userData = { pathPts, offset: (lineIdx * 0.17 + phaseShift) % 1 };
                      fieldTracerGroup.add(tracer);
                    }
                  }
                  lineIdx++;
                }
              }
            });
          }

          if (probeSphere) {
            probeSphere.scale.setScalar(1 + 0.1 * Math.sin(simTime * 4));
          }

          if (fieldTracerGroup) {
            fieldTracerGroup.children.forEach((obj) => {
              const tracer = obj as THREE.Mesh;
              const { pathPts, offset } = tracer.userData as { pathPts: THREE.Vector3[]; offset: number };
              if (!pathPts || pathPts.length < 2) return;
              const u = (((simTime * 0.38 + offset) % 1) + 1) % 1;
              const fIdx = u * (pathPts.length - 1);
              const i0 = Math.max(0, Math.min(pathPts.length - 2, Math.floor(fIdx)));
              const frac = fIdx - i0;
              tracer.position.lerpVectors(pathPts[i0], pathPts[i0 + 1], frac);
            });
          }

          if (forceArrow1 && forceArrow2) {
            const hasPair = Math.abs(q1v) > 0.1 && Math.abs(q2v) > 0.1;
            forceArrow1.visible = hasPair;
            forceArrow2.visible = hasPair;
            if (hasPair) {
              const repel = q1v * q2v > 0;
              forceArrow1.position.set(-halfSep, 0.65, 0);
              forceArrow2.position.set(halfSep, 0.65, 0);
              forceArrow1.setDirection(new THREE.Vector3(repel ? -1 : 1, 0, 0));
              forceArrow2.setDirection(new THREE.Vector3(repel ? 1 : -1, 0, 0));
            }
          }
        } else if (p.elecMode === "capacitor") {
          const capUVal = p.capU ?? 120;
          const uRatio = Math.min(1, capUVal / 300);
          const epsVal = p.eps ?? 1;
          const isBreak = Boolean(p.capBreakdown);
          if (capTopMat && capBotMat) {
            capTopMat.emissive.setHex(isBreak ? 0xdc2626 : 0x7f1d1d);
            capTopMat.emissiveIntensity = isBreak ? 1.1 + Math.abs(Math.sin(simTime * 16)) * 0.8 : 0.15 + uRatio * 0.85;
            capBotMat.emissiveIntensity = 0.15 + uRatio * 0.85;
          }
          if (capDielectricMat) {
            capDielectricMat.opacity = Math.min(0.45, 0.08 + ((epsVal - 1) / 8) * 0.35);
            capDielectricMat.color.setHex(isBreak ? 0xf87171 : epsVal > 1.2 ? 0x38bdf8 : 0x94a3b8);
          }
          capFieldArrows.forEach((arr, idx) => {
            arr.visible = capUVal > 5;
            const pulse = 1.6 + 0.35 * Math.sin(simTime * 4 + idx * 0.6);
            arr.setLength(Math.max(0.5, pulse * (0.4 + 0.6 * uRatio)), 0.24, 0.12);
          });
          capDipoles.forEach((grp, idx) => {
            const stretch = 0.75 + uRatio * 0.65;
            grp.scale.set(1, stretch, 1);
            grp.rotation.z = Math.sin(simTime * 3.5 + idx) * (0.18 * (1 - uRatio * 0.7));
          });
          if (capSparkMesh) {
            capSparkMesh.visible = isBreak && Math.sin(simTime * 35) > -0.2;
            capSparkMesh.position.x = Math.sin(simTime * 19) * 1.1;
            capSparkMesh.rotation.z = Math.sin(simTime * 27) * 0.25;
          }
        } else if (electronOrb) {
          const isProton = p.particleType === "proton";
          const orbMat = electronOrb.material as THREE.MeshStandardMaterial;
          orbMat.color.setHex(isProton ? 0xf87171 : 0xfacc15);
          orbMat.emissive.setHex(isProton ? 0xb91c1c : 0xca8a04);

          const cycle = (simTime * 0.65) % 1;
          const x = -2.8 + cycle * 5.6;
          const deflectSign = isProton ? -1 : 1;
          const v0Fac = Math.max(0.4, p.v0Factor ?? 1);
          const accel = ((p.plateU ?? 500) / Math.max(2, p.plateDCm ?? 10)) * 0.015;
          const calcY = (uCycle: number) => {
            const t = (uCycle * 2.2) / v0Fac;
            return Math.max(-1.25, Math.min(1.25, deflectSign * accel * t * t));
          };
          const y = calcY(cycle);
          electronOrb.position.set(x, y, 0);

          if (parabolaTrail) {
            const trailPts: THREE.Vector3[] = [];
            for (let k = 0; k <= 28; k++) {
              const uk = k / 28;
              trailPts.push(new THREE.Vector3(-2.8 + uk * 5.6, calcY(uk), 0));
            }
            parabolaTrail.geometry.dispose();
            parabolaTrail.geometry = new THREE.BufferGeometry().setFromPoints(trailPts);
          }
          if (particleVelArrow) {
            particleVelArrow.position.set(x, y, 0);
            const vy = (deflectSign * accel * 2 * cycle * 2.2) / (v0Fac * v0Fac);
            const vDir = new THREE.Vector3(1.5, vy, 0).normalize();
            particleVelArrow.setDirection(vDir);
          }
          if (particleAccArrow) {
            particleAccArrow.position.set(x, y, 0);
            particleAccArrow.setDirection(new THREE.Vector3(0, deflectSign, 0));
          }
        }
      }

      // 4. Update Circuit 3D
      if (p.scene === "circuit") {
        if (p.circuitMode === "micro") {
          const driftSpd = Math.min(4.5, ((p.microI ?? 2) / Math.max(0.2, p.wireAreaMm2 ?? 1)) * 0.85);
          ionCores.forEach((ion) => {
            const { bx, by, bz, phase } = ion.userData as { bx: number; by: number; bz: number; phase: number };
            ion.position.set(
              bx + Math.sin(simTime * 11 + phase) * 0.03,
              by + Math.cos(simTime * 13 + phase) * 0.03,
              bz
            );
          });
          driftElectrons.forEach((e) => {
            const d = e.userData as { x: number; y: number; z: number };
            d.x += driftSpd * dt;
            if (d.x > 3.6) d.x = -3.6;
            e.position.set(d.x, d.y + Math.sin(simTime * 6 + d.x) * 0.04, d.z);
          });
        } else {
          const rExt = p.rExt ?? 4.5;
          const emfVal = p.emf ?? 12;
          const rIntVal = p.rInt ?? 1.5;
          const isOpen = Boolean(p.switchOpen);
          const curI = isOpen ? 0 : emfVal / Math.max(0.05, rExt + rIntVal);
          const pwr = isOpen ? 0 : p.shortCircuit ? 0.1 : Math.min(1.6, p.loadPowerRatio ?? 0.8);
          if (rheostatSliderMesh) {
            const ratio = Math.min(1, Math.max(0, rExt / 20));
            const targetX = -1.3 + ratio * 2.8;
            rheostatSliderMesh.position.x += (targetX - rheostatSliderMesh.position.x) * Math.min(1, dt * 10 + 0.15);
          }
          if (ammeterNeedlePivot) {
            const iNorm = Math.min(1, curI / 10);
            const targetRot = (0.55 - iNorm * 1.1) * Math.PI * 0.55;
            ammeterNeedlePivot.rotation.y += (targetRot - ammeterNeedlePivot.rotation.y) * Math.min(1, dt * 8 + 0.12);
          }
          if (bulbFilamentMat) {
            bulbFilamentMat.emissive.setHex(p.shortCircuit && !isOpen ? 0xef4444 : 0xf59e0b);
            bulbFilamentMat.emissiveIntensity = isOpen
              ? 0.05
              : p.shortCircuit
                ? 0.4 + Math.abs(Math.sin(simTime * 12)) * 1.4
                : 0.3 + pwr * 2.2;
          }
          if (bulbPointLight) {
            bulbPointLight.intensity = isOpen ? 0 : p.shortCircuit ? 0.6 : 0.35 + pwr * 2.8;
          }
          // Constant linear speed around true loop perimeter (6.0 top + 3.3 right + 6.0 bottom + 3.3 left = 18.6)
          const chargeSpd = isOpen ? 0 : p.shortCircuit ? 0.78 : Math.min(0.65, 0.08 + curI * 0.065);
          const wLoop = 6.0;
          const hLoop = 3.3;
          const perim = 2 * (wLoop + hLoop);
          circuitLoopCharges.forEach((c) => {
            const ud = c.userData as { u: number };
            ud.u = (ud.u + chargeSpd * dt) % 1;
            let d = ud.u * perim;
            let x = 0;
            let z = 0;
            if (d <= wLoop) {
              x = -3.0 + d;
              z = -1.65;
            } else if ((d -= wLoop) <= hLoop) {
              x = 3.0;
              z = -1.65 + d;
            } else if ((d -= hLoop) <= wLoop) {
              x = 3.0 - d;
              z = 1.65;
            } else {
              d -= wLoop;
              x = -3.0;
              z = 1.65 - d;
            }
            c.position.set(x, -0.02, z);
          });
        }
      }

      // frame rendered by persistent runtime loop
    };

    runtime.setFrameCallback(stepFrame);
    runtime.setOnContextRestored(() => {
      prevYoungTexKey = "";
      lastFieldSignature = "";
    });
    renderOnce();
    startLoop();

    return () => {
      stopLoop();
      runtime.setFrameCallback(null);
      runtime.setOnContextRestored(null);
      clearSceneObjects(scene);
    };
  }, [sceneKey]);

  const handleResetCamera = () => {
    const cc = cameraControlsRef.current;
    if (!cc) return;
    cc.camera.position.copy(cc.defaultPos);
    cc.controls.target.copy(cc.defaultTarget);
    cc.controls.update();
  };

  return (
    <div className="relative w-full h-full rounded-xl overflow-hidden bg-[#0B1120] border border-slate-800 touch-none">
      <div ref={mountRef} className="w-full h-full touch-none" />

      {webglError && (
        <div
          role="alert"
          className="absolute inset-0 z-20 flex items-center justify-center bg-[#0B1120]/95 p-4"
        >
          <div className="max-w-md rounded-2xl border border-amber-400/40 bg-slate-900 p-5 text-center text-slate-100 shadow-xl space-y-2">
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
                ? "Trình duyệt vừa tạm thu hồi tài nguyên GPU. Mô phỏng 3D sẽ tự động khôi phục khi sẵn sàng."
                : "Thiết bị hoặc trình duyệt hiện không hỗ trợ hoặc đã tắt WebGL. Vui lòng bật tăng tốc phần cứng hoặc chuyển sang chế độ 2D."}
            </p>
          </div>
        </div>
      )}

      {!webglError && (
        <div className="pointer-events-none absolute top-3 left-3 right-3 flex items-start justify-between gap-2">
          <div className="pointer-events-auto inline-flex items-center gap-2 px-3 py-1.5 rounded-xl bg-slate-900/85 border border-slate-700/80 backdrop-blur text-[11px] text-slate-200 shadow-lg">
            <span className="px-1.5 py-0.5 rounded bg-blue-600 text-white font-bold text-[10px]">3D Three.js</span>
            <span className="font-medium">Kéo xoay 360° · Cuộn zoom</span>
          </div>

          <button
            type="button"
            onClick={handleResetCamera}
            className="pointer-events-auto inline-flex items-center gap-1.5 px-2.5 py-1.5 rounded-xl bg-slate-900/85 hover:bg-slate-800 border border-slate-700 text-[11px] font-semibold text-slate-200 shadow-lg"
          >
            <RotateCcw className="w-3.5 h-3.5 text-sky-400" />
            Đặt lại góc nhìn
          </button>
        </div>
      )}

      {!webglError && hudText && (
        <div className="pointer-events-none absolute bottom-3 left-3 right-3">
          <div className="inline-block px-3.5 py-2 rounded-xl bg-slate-900/85 border border-slate-700/80 backdrop-blur text-xs text-slate-100 font-mono-num shadow-lg">
            {hudText}
          </div>
        </div>
      )}
    </div>
  );
};
