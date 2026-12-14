import React, { useEffect, useRef } from "react";

interface FpsMonitorProps {
  enabled: boolean;
}

/**
 * Lightweight zero-re-render FPS & frame-time HUD using direct DOM text updates every 500ms.
 */
export const FpsMonitor: React.FC<FpsMonitorProps> = ({ enabled }) => {
  const labelRef = useRef<HTMLSpanElement | null>(null);
  const dotRef = useRef<HTMLSpanElement | null>(null);

  useEffect(() => {
    if (!enabled) return;

    let rafId = 0;
    let frames = 0;
    let lastWindow = performance.now();

    const tick = (now: number) => {
      frames += 1;
      const elapsed = now - lastWindow;
      if (elapsed >= 500) {
        const fps = Math.round((frames * 1000) / elapsed);
        const frameMs = (elapsed / frames).toFixed(1);
        if (labelRef.current) {
          labelRef.current.textContent = `${fps} FPS · ${frameMs}ms`;
        }
        if (dotRef.current) {
          dotRef.current.className = `w-2 h-2 rounded-full ${
            fps >= 50 ? "bg-emerald-400" : fps >= 30 ? "bg-amber-400" : "bg-rose-500"
          }`;
        }
        frames = 0;
        lastWindow = now;
      }
      if (!document.hidden) {
        rafId = requestAnimationFrame(tick);
      } else {
        rafId = 0;
      }
    };

    const onVis = () => {
      if (!document.hidden && rafId === 0) {
        frames = 0;
        lastWindow = performance.now();
        rafId = requestAnimationFrame(tick);
      }
    };
    document.addEventListener("visibilitychange", onVis);
    rafId = requestAnimationFrame(tick);

    return () => {
      cancelAnimationFrame(rafId);
      document.removeEventListener("visibilitychange", onVis);
    };
  }, [enabled]);

  if (!enabled) return null;

  return (
    <div
      aria-live="off"
      className="fixed bottom-[calc(4.5rem+env(safe-area-inset-bottom))] lg:bottom-3 right-3 z-50 pointer-events-none inline-flex items-center gap-2 px-3 py-1.5 rounded-full bg-slate-950/90 border border-indigo-400/35 text-white text-[11px] font-mono-num font-bold shadow-lg"
    >
      <span ref={dotRef} className="w-2 h-2 rounded-full bg-emerald-400" />
      <span ref={labelRef}>60 FPS · 16.7ms</span>
    </div>
  );
};
