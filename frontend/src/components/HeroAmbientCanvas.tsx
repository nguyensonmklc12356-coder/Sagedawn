import React, { useEffect, useRef } from "react";

export interface HeroAmbientCanvasProps {
  className?: string;
}

interface Particle {
  nx: number;
  ny: number;
  vx: number;
  vy: number;
  r: number;
  alpha: number;
  phase: number;
  color: string;
}

const PARTICLE_COLORS = ["#6366F1", "#3B82F6", "#38BDF8", "#818CF8"];
const PARTICLE_COUNT = 22;

function createParticles(): Particle[] {
  const list: Particle[] = [];
  let seed = 4219;
  const rand = () => {
    seed = (seed * 16807) % 2147483647;
    return (seed - 1) / 2147483646;
  };
  for (let i = 0; i < PARTICLE_COUNT; i += 1) {
    list.push({
      nx: rand(),
      ny: 0.08 + rand() * 0.84,
      vx: (rand() - 0.5) * 0.016,
      vy: -0.004 - rand() * 0.009,
      r: 1.5 + rand() * 2.1,
      alpha: 0.28 + rand() * 0.34,
      phase: rand() * Math.PI * 2,
      color: PARTICLE_COLORS[i % PARTICLE_COLORS.length],
    });
  }
  return list;
}

function drawOrbit(
  ctx: CanvasRenderingContext2D,
  cx: number,
  cy: number,
  rx: number,
  ry: number,
  tiltRad: number,
  strokeColor: string,
  strokeAlpha: number,
  nodes: { angle: number; radius: number; color: string }[]
) {
  ctx.save();
  ctx.translate(cx, cy);
  ctx.rotate(tiltRad);

  ctx.beginPath();
  ctx.ellipse(0, 0, rx, ry, 0, 0, Math.PI * 2);
  ctx.strokeStyle = strokeColor;
  ctx.globalAlpha = strokeAlpha;
  ctx.lineWidth = 1.35;
  ctx.stroke();

  for (const node of nodes) {
    const nx = Math.cos(node.angle) * rx;
    const ny = Math.sin(node.angle) * ry;

    ctx.beginPath();
    ctx.arc(nx, ny, node.radius * 3.1, 0, Math.PI * 2);
    ctx.fillStyle = node.color;
    ctx.globalAlpha = 0.16;
    ctx.fill();

    ctx.beginPath();
    ctx.arc(nx, ny, node.radius, 0, Math.PI * 2);
    ctx.fillStyle = node.color;
    ctx.globalAlpha = 0.68;
    ctx.fill();
  }

  ctx.restore();
}

export const HeroAmbientCanvas: React.FC<HeroAmbientCanvasProps> = ({ className = "" }) => {
  const canvasRef = useRef<HTMLCanvasElement | null>(null);
  const particlesRef = useRef<Particle[] | null>(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = canvas.getContext("2d");
    if (!ctx) return;

    if (!particlesRef.current) {
      particlesRef.current = createParticles();
    }

    let rafId: number | null = null;
    let width = 0;
    let height = 0;
    let dpr = Math.min(window.devicePixelRatio || 1, 1.5);
    let isVisible = true;
    let isDocHidden = typeof document !== "undefined" ? document.hidden : false;
    let reducedMotion = false;
    let elapsed = 0;
    let lastTs = 0;

    const mql =
      typeof window !== "undefined" && typeof window.matchMedia === "function"
        ? window.matchMedia("(prefers-reduced-motion: reduce)")
        : null;

    reducedMotion = Boolean(mql?.matches);
    canvas.dataset.reducedMotion = reducedMotion ? "true" : "false";

    const drawFrame = (t: number) => {
      if (width <= 0 || height <= 0) return;

      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ctx.clearRect(0, 0, width, height);

      // 1. Three phase-shifted interference sine waves
      const waveConfigs = [
        { color: "#6366F1", alpha: 0.16, amp: 14, freq: 0.011, speed: 0.85, phase: 0.0, yRatio: 0.66 },
        { color: "#3B82F6", alpha: 0.2, amp: 11, freq: 0.0145, speed: 1.05, phase: 1.7, yRatio: 0.72 },
        { color: "#38BDF8", alpha: 0.23, amp: 9.5, freq: 0.0175, speed: 1.25, phase: 3.3, yRatio: 0.78 },
      ];

      const step = width > 720 ? 10 : 8;
      for (const wv of waveConfigs) {
        const baseY = height * wv.yRatio;
        ctx.beginPath();
        for (let x = 0; x <= width + step; x += step) {
          const px = Math.min(x, width);
          const primary = Math.sin(px * wv.freq + t * wv.speed + wv.phase);
          const harmonic = 0.36 * Math.sin(px * (wv.freq * 1.65) - t * (wv.speed * 0.72) + wv.phase * 0.5);
          const y = baseY + (primary + harmonic) * wv.amp;
          if (x === 0) ctx.moveTo(px, y);
          else ctx.lineTo(px, y);
        }
        // Soft ambient halo stroke
        ctx.strokeStyle = wv.color;
        ctx.globalAlpha = wv.alpha * 0.36;
        ctx.lineWidth = 4.5;
        ctx.stroke();

        // Crisp core wave stroke
        ctx.globalAlpha = wv.alpha;
        ctx.lineWidth = 1.6;
        ctx.stroke();
      }

      // 2. Subtle rotating/pulsing orbital ellipses & nodes
      const orbitCx = width < 640 ? width * 0.74 : width * 0.62;
      const orbitCy = height * 0.42;
      const baseRx = Math.min(width * 0.24, 210);
      const pulse = 1 + 0.03 * Math.sin(t * 0.9);

      drawOrbit(
        ctx,
        orbitCx,
        orbitCy,
        baseRx * pulse,
        baseRx * 0.34 * pulse,
        -0.24 + Math.sin(t * 0.22) * 0.04,
        "#6366F1",
        0.16,
        [
          { angle: t * 0.65, radius: 3.1, color: "#6366F1" },
          { angle: t * 0.65 + Math.PI, radius: 2.3, color: "#38BDF8" },
        ]
      );

      drawOrbit(
        ctx,
        orbitCx + baseRx * 0.14,
        orbitCy + 10,
        baseRx * 0.72,
        baseRx * 0.28,
        0.38 - Math.cos(t * 0.2) * 0.04,
        "#38BDF8",
        0.18,
        [{ angle: -t * 0.8 + 1.1, radius: 2.7, color: "#3B82F6" }]
      );

      // 3. Drifting luminous particles
      const particles = particlesRef.current!;
      for (const p of particles) {
        const px = p.nx * width;
        const py = p.ny * height;
        const twinkle = 0.75 + 0.25 * Math.sin(t * 1.9 + p.phase);

        ctx.beginPath();
        ctx.arc(px, py, p.r * 2.8, 0, Math.PI * 2);
        ctx.fillStyle = p.color;
        ctx.globalAlpha = p.alpha * 0.22 * twinkle;
        ctx.fill();

        ctx.beginPath();
        ctx.arc(px, py, p.r, 0, Math.PI * 2);
        ctx.fillStyle = p.color;
        ctx.globalAlpha = p.alpha * twinkle;
        ctx.fill();
      }

      ctx.globalAlpha = 1;
    };

    const advanceParticles = (dt: number) => {
      const particles = particlesRef.current;
      if (!particles || dt <= 0) return;
      for (const p of particles) {
        p.nx += p.vx * dt;
        p.ny += p.vy * dt;
        if (p.nx < -0.02) p.nx = 1.02;
        else if (p.nx > 1.02) p.nx = -0.02;
        if (p.ny < 0.04) p.ny = 0.94;
      }
    };

    const stopLoop = () => {
      if (rafId !== null) {
        cancelAnimationFrame(rafId);
        rafId = null;
      }
    };

    const tick = (now: number) => {
      if (reducedMotion || !isVisible || isDocHidden) {
        rafId = null;
        return;
      }
      const dt = Math.min(0.05, Math.max(0, (now - lastTs) / 1000));
      lastTs = now;
      elapsed += dt;
      advanceParticles(dt);
      drawFrame(elapsed);
      rafId = requestAnimationFrame(tick);
    };

    const syncLoop = () => {
      if (!reducedMotion && isVisible && !isDocHidden && width > 0 && height > 0) {
        if (rafId === null) {
          lastTs = performance.now();
          rafId = requestAnimationFrame(tick);
        }
      } else {
        stopLoop();
      }
    };

    const measureAndResize = () => {
      const host = canvas.parentElement ?? canvas;
      const rect = host.getBoundingClientRect();
      const nextW = Math.max(1, Math.round(rect.width));
      const nextH = Math.max(1, Math.round(rect.height));
      const nextDpr = Math.min(window.devicePixelRatio || 1, 1.5);
      const targetBufW = Math.floor(nextW * nextDpr);
      const targetBufH = Math.floor(nextH * nextDpr);

      const changed =
        canvas.width !== targetBufW ||
        canvas.height !== targetBufH ||
        width !== nextW ||
        height !== nextH ||
        dpr !== nextDpr;

      width = nextW;
      height = nextH;
      dpr = nextDpr;

      if (changed) {
        canvas.width = targetBufW;
        canvas.height = targetBufH;
        // Resizing clears the buffer; always draw a frame immediately when reduced-motion or paused
        drawFrame(elapsed);
      }
      syncLoop();
    };

    measureAndResize();

    let resizeObserver: ResizeObserver | null = null;
    if (typeof ResizeObserver !== "undefined") {
      resizeObserver = new ResizeObserver(() => {
        measureAndResize();
      });
      resizeObserver.observe(canvas.parentElement ?? canvas);
    } else {
      window.addEventListener("resize", measureAndResize);
    }

    let intersectionObserver: IntersectionObserver | null = null;
    if (typeof IntersectionObserver !== "undefined") {
      intersectionObserver = new IntersectionObserver(
        (entries) => {
          const entry = entries[0];
          if (!entry) return;
          isVisible = entry.isIntersecting;
          if (isVisible && (reducedMotion || rafId === null)) {
            drawFrame(elapsed);
          }
          syncLoop();
        },
        { threshold: 0.05 }
      );
      intersectionObserver.observe(canvas);
    }

    const handleVisibilityChange = () => {
      isDocHidden = document.hidden;
      if (!isDocHidden) {
        lastTs = performance.now();
      }
      syncLoop();
    };
    document.addEventListener("visibilitychange", handleVisibilityChange);

    const handleMotionChange = (e: MediaQueryListEvent) => {
      reducedMotion = e.matches;
      canvas.dataset.reducedMotion = reducedMotion ? "true" : "false";
      if (reducedMotion) {
        stopLoop();
        drawFrame(elapsed);
      } else {
        syncLoop();
      }
    };
    if (mql) {
      if (typeof mql.addEventListener === "function") {
        mql.addEventListener("change", handleMotionChange);
      } else if (typeof mql.addListener === "function") {
        mql.addListener(handleMotionChange);
      }
    }

    return () => {
      stopLoop();
      resizeObserver?.disconnect();
      if (!resizeObserver) {
        window.removeEventListener("resize", measureAndResize);
      }
      intersectionObserver?.disconnect();
      document.removeEventListener("visibilitychange", handleVisibilityChange);
      if (mql) {
        if (typeof mql.removeEventListener === "function") {
          mql.removeEventListener("change", handleMotionChange);
        } else if (typeof mql.removeListener === "function") {
          mql.removeListener(handleMotionChange);
        }
      }
    };
  }, []);

  return (
    <canvas
      ref={canvasRef}
      data-testid="hero-ambient-canvas"
      aria-hidden="true"
      className={`pointer-events-none select-none ${className}`}
    />
  );
};
