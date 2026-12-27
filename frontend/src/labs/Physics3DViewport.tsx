import React, { useEffect, useRef, useState } from "react";
import * as THREE from "three";
import { OrbitControls } from "three/examples/jsm/controls/OrbitControls.js";
import { AlertTriangle, RotateCcw } from "lucide-react";
import {
  attachWebGLContextListeners,
  clearSceneObjects,
  disposeThreeScene,
} from "./threeCleanup";
import {
  addStandardLightsAndGrid,
  createDefaultCameraTarget,
  getDefaultCameraPosition,
} from "./physics3d/materials";
import { buildSpringScene } from "./physics3d/mechanicsScenes";
import { buildWaveScene } from "./physics3d/waveScenes";
import { buildElectricScene } from "./physics3d/emElectricScenes";
import { buildCircuitScene } from "./physics3d/circuitScenes";
import type { Physics3DParams, Physics3DSceneType, SceneController } from "./physics3d/types";

export type { Physics3DParams, Physics3DSceneType };

function createSceneController(dynamicGroup: THREE.Group, cur: Physics3DParams): SceneController | null {
  switch (cur.scene) {
    case "spring":
      return buildSpringScene(dynamicGroup, cur);
    case "wave":
      return buildWaveScene(dynamicGroup, cur);
    case "electric":
      return buildElectricScene(dynamicGroup, cur);
    case "circuit":
      return buildCircuitScene(dynamicGroup, cur);
    default:
      return null;
  }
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

  const sceneKey = `${params.scene}:${params.springMode ?? ""}:${params.waveMode ?? ""}:${
    params.elecMode ?? ""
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
    const initialPos = getDefaultCameraPosition(paramsRef.current);
    const initialTarget = createDefaultCameraTarget();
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

    const cur = paramsRef.current;
    const defaultPos = getDefaultCameraPosition(cur);
    const defaultTarget = createDefaultCameraTarget();
    camera.position.copy(defaultPos);
    controls.target.copy(defaultTarget);
    controls.update();

    cameraControlsRef.current = { camera, controls, defaultPos, defaultTarget };

    addStandardLightsAndGrid(scene);

    const dynamicGroup = new THREE.Group();
    scene.add(dynamicGroup);

    const controller = createSceneController(dynamicGroup, cur);

    runtime.setFrameCallback((dt: number) => {
      controller?.update(dt, paramsRef.current);
    });
    runtime.setOnContextRestored(() => {
      controller?.onContextRestored?.();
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
