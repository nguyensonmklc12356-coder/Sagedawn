import React, { useCallback, useEffect, useRef, useState } from "react";
import * as THREE from "three";
import { OrbitControls } from "three/examples/jsm/controls/OrbitControls.js";
import { AlertTriangle, Eye, EyeOff, RotateCcw, Sparkles, Tag } from "lucide-react";
import { parseGeometryProblem } from "../api/client";
import { MathText } from "../components/MathText";
import { GeometryParseResponse } from "../types";
import { MobileLabShell } from "./MobileLabShell";
import { LegendItem, SimulationLegend } from "./SimulationLegend";
import {
  attachWebGLContextListeners,
  clearSceneObjects,
  disposeThreeScene,
} from "./threeCleanup";

interface Geometry3DLabProps {
  initialConfig: Record<string, unknown>;
  externalParams: Record<string, unknown> | null;
  syncSeq: number;
  onParamsChange?: (params: Record<string, unknown>) => void;
}

const PRESET_PROMPTS: { label: string; text: string }[] = [
  {
    label: "Chóp S.ABCD (SA ⊥ đáy + Thiết diện)",
    text: "Cho hình chóp S.ABCD có đáy ABCD là hình vuông cạnh a, SA vuông góc với (ABCD) và SA = a*sqrt(2). Gọi M là trung điểm của SC. Dựng thiết diện của hình chóp cắt bởi mặt phẳng (ABM) và tính khoảng cách từ A đến (SBC).",
  },
  {
    label: "Chóp tứ giác đều S.ABCD",
    text: "Cho hình chóp đều S.ABCD có đáy ABCD là hình vuông cạnh a, tâm O, SO vuông góc với (ABCD) và SO = a*sqrt(2). Gọi M là trung điểm của SC.",
  },
  {
    label: "Tứ diện đều S.ABC",
    text: "Cho tứ diện đều S.ABC cạnh a. Gọi M, N lần lượt là trung điểm của SB và SC. Dựng thiết diện của tứ diện cắt bởi mặt phẳng (AMN).",
  },
  {
    label: "Lăng trụ đứng ABC.A'B'C'",
    text: "Cho lăng trụ đứng ABC.A'B'C' có đáy ABC là tam giác đều cạnh a, AA' = 1.5a. Gọi M là trung điểm của BB'. Dựng thiết diện cắt bởi mặt phẳng (AMC').",
  },
];

interface ProjectedLabel {
  label: string;
  x: number;
  y: number;
  visible: boolean;
  kind: string;
}

export const Geometry3DLab: React.FC<Geometry3DLabProps> = ({
  initialConfig,
  externalParams,
  syncSeq,
}) => {
  const defaultText =
    typeof initialConfig.defaultPrompt === "string"
      ? initialConfig.defaultPrompt
      : PRESET_PROMPTS[0].text;

  const initialProblemText =
    syncSeq > 0 && externalParams && typeof externalParams.problemText === "string"
      ? externalParams.problemText
      : defaultText;

  const [problemText, setProblemText] = useState(initialProblemText);
  const [data, setData] = useState<GeometryParseResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const [showLabels, setShowLabels] = useState(true);
  const [faceOpacity, setFaceOpacity] = useState(0.22);
  const [showSteps, setShowSteps] = useState(true);
  const [labels2D, setLabels2D] = useState<ProjectedLabel[]>([]);
  const [webglError, setWebglError] = useState<"unavailable" | "lost" | null>(null);

  const parseSeqRef = useRef(0);
  const mountRef = useRef<HTMLDivElement | null>(null);
  const faceOpacityRef = useRef(faceOpacity);
  faceOpacityRef.current = faceOpacity;

  const runtimeRef = useRef<{
    scene: THREE.Scene;
    camera: THREE.PerspectiveCamera;
    renderer: THREE.WebGLRenderer;
    controls: OrbitControls;
    scheduleRender: (frames?: number) => void;
    stopLoop: () => void;
    setFrameCallback: (cb: (() => boolean) | null) => void;
    setOnResize: (cb: (() => void) | null) => void;
    setOnContextRestored: (cb: (() => void) | null) => void;
  } | null>(null);

  const sceneCtxRef = useRef<{
    camera: THREE.PerspectiveCamera;
    controls: OrbitControls;
    faceMaterials: THREE.MeshBasicMaterial[];
    scheduleRender: (frames?: number) => void;
  } | null>(null);

  const runParse = useCallback(async (text: string) => {
    if (!text.trim()) return;
    const seq = ++parseSeqRef.current;
    setLoading(true);
    setError(null);
    try {
      const res = await parseGeometryProblem(text);
      if (seq !== parseSeqRef.current) return;
      setData(res);
    } catch (err) {
      if (seq !== parseSeqRef.current) return;
      setError(err instanceof Error ? err.message : "Không thể phân tích đề bài");
    } finally {
      if (seq === parseSeqRef.current) {
        setLoading(false);
      }
    }
  }, []);

  // Initial load & sync when lesson changes (skip defaultText if an external preset is already queued)
  useEffect(() => {
    if (syncSeq > 0 && externalParams && typeof externalParams.problemText === "string") {
      return;
    }
    setProblemText(defaultText);
    void runParse(defaultText);
  }, [defaultText, runParse]); // eslint-disable-line react-hooks/exhaustive-deps

  // Sync from "Nạp số liệu vào Lab" or Exam "Mở Lab kiểm chứng"
  useEffect(() => {
    if (syncSeq > 0 && externalParams && typeof externalParams.problemText === "string") {
      setProblemText(externalParams.problemText);
      void runParse(externalParams.problemText);
    }
  }, [syncSeq, externalParams, runParse]);

  // Update face opacity dynamically without rebuilding scene
  useEffect(() => {
    if (sceneCtxRef.current) {
      for (const mat of sceneCtxRef.current.faceMaterials) {
        mat.opacity = faceOpacity;
        mat.visible = faceOpacity > 0.01;
      }
      sceneCtxRef.current.scheduleRender(2);
    }
  }, [faceOpacity]);

  // Initialize reusable Three.js renderer/camera/controls once per mount
  useEffect(() => {
    const container = mountRef.current;
    if (!container) return;

    const width = container.clientWidth || 560;
    const height = container.clientHeight || 360;

    const scene = new THREE.Scene();
    scene.background = new THREE.Color("#F8FAFC");

    const camera = new THREE.PerspectiveCamera(42, width / height, 0.1, 100);
    camera.position.set(6.2, 4.8, 7.2);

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
    controls.dampingFactor = 0.08;
    controls.enablePan = true;
    controls.enableZoom = true;
    controls.touches = { ONE: THREE.TOUCH.ROTATE, TWO: THREE.TOUCH.DOLLY_PAN };
    controls.target.set(0, 1.5, 0);
    controls.update();

    let animId = 0;
    let settleFrames = 12;
    let isContextLost = false;
    let onFrame: (() => boolean) | null = null;
    let onResizeCb: (() => void) | null = null;
    let onContextRestoredCb: (() => void) | null = null;

    const stopLoop = () => {
      if (animId !== 0) {
        cancelAnimationFrame(animId);
        animId = 0;
      }
    };

    const animate = () => {
      if (isContextLost) {
        animId = 0;
        return;
      }
      controls.update();
      const camMoved = onFrame ? onFrame() : false;
      renderer.render(scene, camera);
      if (camMoved) {
        settleFrames = 18;
      } else {
        settleFrames -= 1;
      }
      if (settleFrames > 0) {
        animId = requestAnimationFrame(animate);
      } else {
        animId = 0;
      }
    };

    const scheduleRender = (frames = 25) => {
      if (isContextLost) return;
      settleFrames = Math.max(settleFrames, frames);
      if (animId === 0) {
        animId = requestAnimationFrame(animate);
      }
    };

    const onControlChange = () => scheduleRender(25);
    controls.addEventListener("change", onControlChange);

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
        scheduleRender(6);
      },
    });

    const handleResize = () => {
      if (!container) return;
      const nw = container.clientWidth || width;
      const nh = container.clientHeight || height;
      if (nw > 0 && nh > 0) {
        camera.aspect = nw / nh;
        camera.updateProjectionMatrix();
        renderer.setSize(nw, nh);
        onResizeCb?.();
        scheduleRender(4);
      }
    };
    const ro = typeof ResizeObserver !== "undefined" ? new ResizeObserver(handleResize) : null;
    if (ro) ro.observe(container);
    window.addEventListener("resize", handleResize);

    runtimeRef.current = {
      scene,
      camera,
      renderer,
      controls,
      scheduleRender,
      stopLoop,
      setFrameCallback: (cb) => {
        onFrame = cb;
      },
      setOnResize: (cb) => {
        onResizeCb = cb;
      },
      setOnContextRestored: (cb) => {
        onContextRestoredCb = cb;
      },
    };
    sceneCtxRef.current = { camera, controls, faceMaterials: [], scheduleRender };
    scheduleRender(2);

    return () => {
      stopLoop();
      detachContextListeners();
      controls.removeEventListener("change", onControlChange);
      if (ro) ro.disconnect();
      window.removeEventListener("resize", handleResize);
      sceneCtxRef.current = null;
      runtimeRef.current = null;
      disposeThreeScene(scene, renderer, controls, { forceContextLoss: true, container });
    };
  }, []);

  // Build & update Three.js geometry objects when `data` changes
  useEffect(() => {
    const container = mountRef.current;
    const runtime = runtimeRef.current;
    if (!container || !runtime) return;

    const { scene, camera, controls, scheduleRender, stopLoop } = runtime;
    clearSceneObjects(scene);

    if (!data) {
      setLabels2D([]);
      sceneCtxRef.current = { camera, controls, faceMaterials: [], scheduleRender };
      runtime.setFrameCallback(null);
      runtime.setOnResize(null);
      runtime.setOnContextRestored(null);
      scheduleRender(2);
      return;
    }

    const width = container.clientWidth || 560;
    const height = container.clientHeight || 360;

    // Subtle floor reference grid
    const grid = new THREE.GridHelper(12, 12, 0xcbd5e1, 0xe2e8f0);
    grid.position.y = -0.02;
    scene.add(grid);

    // Coordinate lookup
    const vertMap = new Map<string, THREE.Vector3>();
    data.vertices.forEach((v) => {
      vertMap.set(v.label, new THREE.Vector3(v.coords[0], v.coords[1], v.coords[2]));
    });

    // Compute solid centroid for outward face normals
    const centroid = new THREE.Vector3();
    let baseCount = 0;
    data.vertices.forEach((v) => {
      if (v.kind === "base" || v.kind === "apex" || v.kind === "top") {
        centroid.add(new THREE.Vector3(v.coords[0], v.coords[1], v.coords[2]));
        baseCount += 1;
      }
    });
    if (baseCount > 0) centroid.divideScalar(baseCount);

    // Build face meshes & outward normals
    const faceMaterials: THREE.MeshBasicMaterial[] = [];
    interface FaceInfo {
      vertices: string[];
      center: THREE.Vector3;
      normal: THREE.Vector3;
    }
    const faceInfos: FaceInfo[] = [];
    const currentOpacity = faceOpacityRef.current;

    data.faces.forEach((faceLabels) => {
      const pts = faceLabels.map((l) => vertMap.get(l)).filter((p): p is THREE.Vector3 => !!p);
      if (pts.length < 3) return;

      const faceCenter = new THREE.Vector3();
      pts.forEach((p) => faceCenter.add(p));
      faceCenter.divideScalar(pts.length);

      const e1 = new THREE.Vector3().subVectors(pts[1], pts[0]);
      const e2 = new THREE.Vector3().subVectors(pts[2], pts[0]);
      const normal = new THREE.Vector3().crossVectors(e1, e2);
      if (normal.lengthSq() > 1e-8) {
        normal.normalize();
        if (normal.dot(new THREE.Vector3().subVectors(faceCenter, centroid)) < 0) {
          normal.negate();
        }
        faceInfos.push({ vertices: faceLabels, center: faceCenter, normal });
      }

      // Triangulate polygon fan
      const positions: number[] = [];
      for (let i = 1; i < pts.length - 1; i++) {
        positions.push(
          pts[0].x, pts[0].y, pts[0].z,
          pts[i].x, pts[i].y, pts[i].z,
          pts[i + 1].x, pts[i + 1].y, pts[i + 1].z
        );
      }
      const geom = new THREE.BufferGeometry();
      geom.setAttribute("position", new THREE.Float32BufferAttribute(positions, 3));
      const mat = new THREE.MeshBasicMaterial({
        color: 0x3b82f6,
        transparent: true,
        opacity: currentOpacity,
        visible: currentOpacity > 0.01,
        side: THREE.DoubleSide,
        depthWrite: false,
      });
      faceMaterials.push(mat);
      scene.add(new THREE.Mesh(geom, mat));
    });

    // Section polygon mesh
    if (data.section && data.section.vertices.length >= 3) {
      const secPts = data.section.vertices
        .map((l) => vertMap.get(l))
        .filter((p): p is THREE.Vector3 => !!p);
      if (secPts.length >= 3) {
        const positions: number[] = [];
        for (let i = 1; i < secPts.length - 1; i++) {
          positions.push(
            secPts[0].x, secPts[0].y, secPts[0].z,
            secPts[i].x, secPts[i].y, secPts[i].z,
            secPts[i + 1].x, secPts[i + 1].y, secPts[i + 1].z
          );
        }
        const secGeom = new THREE.BufferGeometry();
        secGeom.setAttribute("position", new THREE.Float32BufferAttribute(positions, 3));
        const secMat = new THREE.MeshBasicMaterial({
          color: 0xf59e0b,
          transparent: true,
          opacity: 0.34,
          side: THREE.DoubleSide,
          depthWrite: false,
        });
        scene.add(new THREE.Mesh(secGeom, secMat));
      }
    }

    // Build edge pairs (both solid and dashed versions so we toggle visibility dynamically per camera angle!)
    interface EdgeEntry {
      from: string;
      to: string;
      hint: string;
      solidLine: THREE.Line;
      dashedLine: THREE.Line;
      adjFaces: FaceInfo[];
    }
    const edgeEntries: EdgeEntry[] = [];

    data.edges.forEach((edge) => {
      const p1 = vertMap.get(edge.from);
      const p2 = vertMap.get(edge.to);
      if (!p1 || !p2) return;

      const geom = new THREE.BufferGeometry().setFromPoints([p1, p2]);
      const color =
        edge.style_hint === "section"
          ? 0xd97706
          : edge.style_hint === "altitude"
          ? 0x059669
          : edge.style_hint === "aux"
          ? 0x94a3b8
          : 0x0f172a;

      const solidMat = new THREE.LineBasicMaterial({ color, linewidth: 2 });
      const dashedMat = new THREE.LineDashedMaterial({
        color,
        dashSize: 0.16,
        gapSize: 0.11,
      });

      const solidLine = new THREE.Line(geom, solidMat);
      const dashedLine = new THREE.Line(geom.clone(), dashedMat);
      dashedLine.computeLineDistances();

      const adjFaces = faceInfos.filter(
        (f) => f.vertices.includes(edge.from) && f.vertices.includes(edge.to)
      );

      scene.add(solidLine);
      scene.add(dashedLine);
      edgeEntries.push({
        from: edge.from,
        to: edge.to,
        hint: edge.style_hint,
        solidLine,
        dashedLine,
        adjFaces,
      });
    });

    // Right angle 3D symbols
    data.right_angles.forEach((ra) => {
      const pv = vertMap.get(ra.vertex);
      const p1 = vertMap.get(ra.leg1);
      const p2 = vertMap.get(ra.leg2);
      if (!pv || !p1 || !p2) return;
      const u = new THREE.Vector3().subVectors(p1, pv).normalize().multiplyScalar(0.32);
      const v = new THREE.Vector3().subVectors(p2, pv).normalize().multiplyScalar(0.32);
      const c1 = pv.clone().add(u);
      const c2 = pv.clone().add(u).add(v);
      const c3 = pv.clone().add(v);
      const raGeom = new THREE.BufferGeometry().setFromPoints([c1, c2, c3]);
      const raMat = new THREE.LineBasicMaterial({ color: 0x2563eb });
      scene.add(new THREE.Line(raGeom, raMat));
    });

    // Vertex spheres
    data.vertices.forEach((v) => {
      const pos = vertMap.get(v.label);
      if (!pos) return;
      const radius = v.kind === "derived" || v.kind === "section" ? 0.085 : 0.07;
      const color =
        v.kind === "section"
          ? 0xd97706
          : v.kind === "derived"
          ? 0x059669
          : 0x2563eb;
      const sphere = new THREE.Mesh(
        new THREE.SphereGeometry(radius, 16, 16),
        new THREE.MeshBasicMaterial({ color })
      );
      sphere.position.copy(pos);
      scene.add(sphere);
    });

    let lastCamSig = "";
    const tmpVec = new THREE.Vector3();
    const toCam = new THREE.Vector3();

    const updateVisibilityAndLabels = (): boolean => {
      const camSig = `${camera.position.x.toFixed(3)},${camera.position.y.toFixed(3)},${camera.position.z.toFixed(3)}`;
      if (camSig === lastCamSig) return false;
      lastCamSig = camSig;

      // Update dashed vs solid edges according to camera view direction (chuẩn SGK!)
      for (const e of edgeEntries) {
        if (e.hint === "altitude" || e.hint === "aux") {
          e.solidLine.visible = false;
          e.dashedLine.visible = true;
          continue;
        }
        if (e.hint === "section") {
          e.solidLine.visible = true;
          e.dashedLine.visible = false;
          continue;
        }
        if (e.adjFaces.length === 0) {
          e.solidLine.visible = true;
          e.dashedLine.visible = false;
          continue;
        }
        const anyFrontFacing = e.adjFaces.some((f) => {
          toCam.subVectors(camera.position, f.center);
          return f.normal.dot(toCam) > 0.05;
        });
        e.solidLine.visible = anyFrontFacing;
        e.dashedLine.visible = !anyFrontFacing;
      }

      const w = container.clientWidth || width;
      const h = container.clientHeight || height;
      const projected: ProjectedLabel[] = data.vertices.map((v) => {
        tmpVec.set(v.coords[0], v.coords[1], v.coords[2]).project(camera);
        return {
          label: v.label,
          x: (tmpVec.x * 0.5 + 0.5) * w,
          y: (-tmpVec.y * 0.5 + 0.5) * h,
          visible: tmpVec.z < 1,
          kind: v.kind,
        };
      });
      setLabels2D(projected);
      return true;
    };

    const resetCamSig = () => {
      lastCamSig = "";
    };

    sceneCtxRef.current = { camera, controls, faceMaterials, scheduleRender };
    runtime.setFrameCallback(updateVisibilityAndLabels);
    runtime.setOnResize(resetCamSig);
    runtime.setOnContextRestored(resetCamSig);
    scheduleRender(12);

    return () => {
      stopLoop();
      runtime.setFrameCallback(null);
      runtime.setOnResize(null);
      runtime.setOnContextRestored(null);
      clearSceneObjects(scene);
    };
  }, [data]);

  const resetCamera = () => {
    if (sceneCtxRef.current) {
      sceneCtxRef.current.camera.position.set(6.2, 4.8, 7.2);
      sceneCtxRef.current.controls.target.set(0, 1.5, 0);
      sceneCtxRef.current.controls.update();
    }
  };

  const geoLegend: LegendItem[] = [
    { symbol: "Nét đứt", name: "Cạnh khuất bị mặt trước che", role: "Tự động tính theo góc quay 3D để giúp học sinh quan sát đúng quy tắc vẽ hình không gian.", colorClass: "bg-slate-700 text-white border-slate-700" },
    { symbol: "Vàng hổ phách", name: "Mặt phẳng thiết diện & Đỉnh mới", role: "Hiển thị đa giác cắt khối chóp/lăng trụ bởi mặt phẳng đề bài cho.", colorClass: "bg-amber-500 text-white border-amber-500" },
    { symbol: "Xanh ngọc", name: "Điểm dựng dẫn xuất (Chân đường cao/K/H)", role: "Các điểm phụ dùng để chứng minh vuông góc và tính khoảng cách d(A, (P)).", colorClass: "bg-emerald-600 text-white border-emerald-600" },
    { symbol: "Độ mờ mặt", name: "Thanh điều chỉnh trong suốt", role: "Giảm độ mờ để nhìn xuyên vào trong khối đa diện, tăng độ mờ để phân biệt mặt phẳng cắt.", colorClass: "bg-blue-600 text-white border-blue-600" },
  ];

  return (
    <MobileLabShell
      controlsLabel="Phân tích & Số liệu 3D"
      toolbar={
        <div className="p-3.5 border-b border-slate-200 bg-slate-50/70 space-y-2.5 shrink-0">
          <div className="flex items-center justify-between gap-2 flex-wrap">
            <div className="flex items-center gap-2">
              <span className="font-display font-bold text-sm text-slate-900">
                Phòng Lab Hình học Không gian 3D
              </span>
              {data && (
                <span className="text-[11px] font-mono-num px-2 py-0.5 rounded-full bg-blue-50 border border-blue-200 text-blue-700">
                  {data.parser_source === "gemini" ? "Gemini AI + SymPy" : "Regex NLP + SymPy"}
                </span>
              )}
            </div>
            <div className="flex items-center gap-1.5">
              <button
                type="button"
                onClick={() => setShowLabels((v) => !v)}
                className={`inline-flex items-center gap-1 px-2.5 py-1 rounded-lg border text-xs font-semibold ${
                  showLabels ? "bg-slate-900 text-white border-slate-900" : "bg-white text-slate-600 border-slate-200"
                }`}
              >
                <Tag className="w-3 h-3" />
                Nhãn đỉnh
              </button>
              <button
                type="button"
                onClick={resetCamera}
                className="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg border border-slate-200 bg-white hover:bg-slate-100 text-slate-700 text-xs font-semibold"
              >
                <RotateCcw className="w-3 h-3" />
                Góc chuẩn
              </button>
            </div>
          </div>

          <div className="flex items-center gap-1.5 flex-wrap">
            {PRESET_PROMPTS.map((p) => (
              <button
                key={p.label}
                type="button"
                onClick={() => {
                  setProblemText(p.text);
                  void runParse(p.text);
                }}
                className="px-2.5 py-1 rounded-lg bg-white hover:bg-blue-50 border border-slate-200 hover:border-blue-300 text-[11px] font-semibold text-slate-700 transition-colors"
              >
                {p.label}
              </button>
            ))}
          </div>

          <div className="flex flex-col sm:flex-row gap-2">
            <textarea
              rows={2}
              value={problemText}
              onChange={(e) => setProblemText(e.target.value)}
              placeholder="Nhập đề bài hình học không gian tiếng Việt..."
              className="flex-1 px-3 py-2 rounded-xl border border-slate-200 bg-white text-xs sm:text-sm focus:outline-none focus:ring-2 focus:ring-blue-500/30 focus:border-blue-500 resize-none"
            />
            <button
              type="button"
              disabled={loading}
              onClick={() => void runParse(problemText)}
              className="px-4 py-2 rounded-xl bg-blue-600 hover:bg-blue-700 text-white text-xs sm:text-sm font-semibold inline-flex items-center justify-center gap-1.5 shrink-0 shadow-sm disabled:opacity-50"
            >
              <Sparkles className="w-4 h-4" />
              {loading ? "Đang dựng..." : "Phân tích & Vẽ 3D"}
            </button>
          </div>

          {error && <div className="text-xs text-red-600 font-medium">{error}</div>}
        </div>
      }
      viewport={
        <div className="relative w-full h-full flex-1 bg-[#F8FAFC] overflow-hidden touch-none">
          <div ref={mountRef} className="absolute inset-0 w-full h-full cursor-grab active:cursor-grabbing touch-none" />

          {!webglError &&
            showLabels &&
            labels2D.map(
              (lbl) =>
                lbl.visible && (
                  <div
                    key={lbl.label}
                    style={{
                      transform: `translate(${lbl.x}px, ${lbl.y}px) translate(-50%, -135%)`,
                    }}
                    className={`pointer-events-none absolute top-0 left-0 px-1.5 py-0.5 rounded text-[11px] font-mono-num font-bold shadow-xs border ${
                      lbl.kind === "section"
                        ? "bg-amber-100/95 text-amber-900 border-amber-300"
                        : lbl.kind === "derived"
                        ? "bg-emerald-100/95 text-emerald-900 border-emerald-300"
                        : "bg-white/90 text-slate-900 border-slate-300"
                    }`}
                  >
                    {lbl.label}
                  </div>
                )
            )}

          {webglError && (
            <div
              role="alert"
              className="absolute inset-0 z-20 flex items-center justify-center bg-slate-50/95 p-4"
            >
              <div className="max-w-md rounded-2xl border border-amber-200 bg-white p-5 text-center shadow-sm space-y-2">
                <div className="mx-auto flex h-10 w-10 items-center justify-center rounded-full bg-amber-100 text-amber-700">
                  <AlertTriangle className="h-5 w-5" />
                </div>
                <div className="font-display text-sm font-bold text-slate-900">
                  {webglError === "lost"
                    ? "Bối cảnh đồ họa WebGL 3D tạm thời bị gián đoạn"
                    : "Không thể khởi tạo chế độ hiển thị 3D (WebGL)"}
                </div>
                <p className="text-xs leading-relaxed text-slate-600">
                  {webglError === "lost"
                    ? "Trình duyệt vừa tạm thu hồi tài nguyên GPU. Hình học sẽ tự động khôi phục khi bối cảnh đồ họa sẵn sàng."
                    : "Thiết bị hoặc trình duyệt hiện không hỗ trợ hoặc đã tắt WebGL. Bạn vẫn có thể xem phần phân tích và các bước giải bên dưới."}
                </p>
              </div>
            </div>
          )}

          <div className="absolute bottom-3 left-3 bg-white/90 backdrop-blur border border-slate-200 rounded-xl px-3 py-1.5 flex items-center gap-2.5 shadow-sm">
            <span className="text-[11px] font-semibold text-slate-600">Độ mờ mặt:</span>
            <input
              type="range"
              min={0}
              max={0.65}
              step={0.05}
              value={faceOpacity}
              onChange={(e) => setFaceOpacity(Number(e.target.value))}
              className="w-20 sm:w-24 accent-blue-600"
            />
            <span className="text-[11px] font-mono-num text-slate-700 w-8">
              {Math.round(faceOpacity * 100)}%
            </span>
          </div>

          <button
            type="button"
            onClick={() => setShowSteps((v) => !v)}
            className="hidden lg:inline-flex absolute bottom-3 right-32 bg-white/90 backdrop-blur border border-slate-200 rounded-xl px-3 py-1.5 text-[11px] font-semibold text-slate-700 items-center gap-1.5 shadow-sm hover:bg-white"
          >
            {showSteps ? <EyeOff className="w-3.5 h-3.5" /> : <Eye className="w-3.5 h-3.5" />}
            {showSteps ? "Ẩn phân tích" : "Xem phân tích"}
          </button>
        </div>
      }
      controls={
        showSteps && data ? (
          <div className="border-t border-slate-200 bg-white px-4 py-3 lg:max-h-44 overflow-y-auto space-y-2 shrink-0">
            <div className="flex flex-wrap items-center justify-between gap-2">
              <div className="text-xs font-bold text-slate-900">
                {data.solid_title}
                {data.section && (
                  <span className="ml-2 px-2 py-0.5 rounded-full bg-amber-50 border border-amber-200 text-amber-800">
                    Thiết diện {data.section.label}: {data.section.shape_name} {data.section.vertices.join("")}
                  </span>
                )}
              </div>
              <div className="flex flex-wrap gap-2">
                {data.metrics.map((m) => (
                  <span
                    key={m.label}
                    className="text-[11px] font-mono-num px-2 py-0.5 rounded-md bg-slate-100 text-slate-800"
                  >
                    {m.label} ≈ {m.numeric}
                  </span>
                ))}
              </div>
            </div>

            <div className="space-y-1">
              {data.steps_latex.map((step, i) => (
                <div key={i} className="text-xs text-slate-700">
                  <MathText text={step} className="!text-xs" />
                </div>
              ))}
            </div>
          </div>
        ) : null
      }
      extra={
        <SimulationLegend
          title="Chú thích ký hiệu, màu sắc & vai trò (Hình học không gian 3D)"
          items={geoLegend}
          defaultOpen={false}
        />
      }
    />
  );
};

