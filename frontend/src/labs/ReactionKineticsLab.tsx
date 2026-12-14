import React, { useEffect, useMemo, useRef, useState } from "react";
import { RotateCcw } from "lucide-react";
import { safeRoundRect, syncCanvasSize, useContainerSize } from "./canvasUtils";
import { LegendItem, SimulationLegend } from "./SimulationLegend";

interface ReactionKineticsLabProps {
  initialConfig: Record<string, unknown>;
  externalParams: Record<string, unknown> | null;
  syncSeq: number;
}

type ChemMode = "kinetics" | "equilibrium" | "enthalpy" | "halide";

export const ReactionKineticsLab: React.FC<ReactionKineticsLabProps> = ({
  initialConfig,
  externalParams,
  syncSeq,
}) => {
  const [mode, setMode] = useState<ChemMode>((initialConfig.mode as ChemMode) ?? "kinetics");
  const [tempC, setTempC] = useState(Number(initialConfig.tempC ?? 35));
  const [conc, setConc] = useState(Number(initialConfig.conc ?? 1.0));
  const [catalyst, setCatalyst] = useState(Boolean(initialConfig.catalyst ?? false));
  const [pressureAtm, setPressureAtm] = useState(Number(initialConfig.pressureAtm ?? 1.0));
  const [exothermic, setExothermic] = useState(Boolean(initialConfig.exothermic ?? true));
  const [halideSalt, setHalideSalt] = useState<"NaCl" | "NaBr" | "NaI" | "NaF">("NaCl");
  const [addedAgNO3, setAddedAgNO3] = useState(false);

  const wrapRef = useRef<HTMLDivElement | null>(null);
  const canvasRef = useRef<HTMLCanvasElement | null>(null);
  const size = useContainerSize(wrapRef);

  const particlesRef = useRef(
    Array.from({ length: 24 }, (_, i) => ({
      x: ((i * 29) % 160) + 20,
      y: ((i * 47) % 140) + 20,
      vx: Math.cos(i * 1.1),
      vy: Math.sin(i * 1.7),
      kind: i % 2 === 0 ? "A" : "B",
    }))
  );

  useEffect(() => {
    if (initialConfig.mode) setMode(initialConfig.mode as ChemMode);
    if (initialConfig.tempC !== undefined) setTempC(Number(initialConfig.tempC));
    if (initialConfig.conc !== undefined) setConc(Number(initialConfig.conc));
    if (initialConfig.catalyst !== undefined) setCatalyst(Boolean(initialConfig.catalyst));
    if (initialConfig.pressureAtm !== undefined) setPressureAtm(Number(initialConfig.pressureAtm));
    if (initialConfig.exothermic !== undefined) setExothermic(Boolean(initialConfig.exothermic));
  }, [initialConfig]);

  useEffect(() => {
    if (syncSeq > 0 && externalParams?.mode) {
      setMode(externalParams.mode as ChemMode);
    }
  }, [syncSeq, externalParams]);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = syncCanvasSize(canvas, size.width, size.height);
    if (!ctx) return;

    let animId = 0;
    let lastTs: number | null = null;
    const render = (now: number) => {
      const dt = lastTs === null ? 0.016 : Math.max(0, Math.min(0.05, (now - lastTs) / 1000));
      lastTs = now;
      const w = size.width;
      const h = size.height;
      syncCanvasSize(canvas, w, h);

      ctx.clearRect(0, 0, w, h);
      ctx.fillStyle = "#FFFFFF";
      ctx.fillRect(0, 0, w, h);

      if (mode === "kinetics") {
        const vx = 24;
        const vy = 48;
        const vw = Math.max(120, w * 0.44);
        const vh = Math.max(100, h - 76);
        ctx.fillStyle = "#F8FAFC";
        ctx.fillRect(vx, vy, vw, vh);
        ctx.strokeStyle = "#334155";
        ctx.lineWidth = 2.5;
        ctx.strokeRect(vx, vy, vw, vh);

        const activeCount = Math.min(particlesRef.current.length, Math.round(10 + conc * 7));
        const speed = (0.8 + (tempC - 10) / 35) * (catalyst ? 1.35 : 1) * (dt * 60);
        const rateRel = Math.pow(2, (tempC - 25) / 10) * conc * (catalyst ? 1.8 : 1);

        particlesRef.current.slice(0, activeCount).forEach((p) => {
          p.x += p.vx * speed;
          p.y += p.vy * speed;
          if (p.x < 10 || p.x > vw - 10) p.vx *= -1;
          if (p.y < 10 || p.y > vh - 10) p.vy *= -1;
          p.x = Math.max(10, Math.min(vw - 10, p.x));
          p.y = Math.max(10, Math.min(vh - 10, p.y));

          ctx.fillStyle = p.kind === "A" ? "#10B981" : "#2563EB";
          ctx.beginPath();
          ctx.arc(vx + p.x, vy + p.y, 6, 0, Math.PI * 2);
          ctx.fill();
        });

        ctx.fillStyle = "#0F172A";
        ctx.font = "bold 12px 'JetBrains Mono', monospace";
        ctx.fillText(`Tốc độ tương đối: v = ${rateRel.toFixed(2)}x (${catalyst ? "Có xúc tác" : "Không xúc tác"})`, 18, 28);

        const gx = vx + vw + 32;
        const gw = Math.max(80, w - gx - 20);
        const gy = h - 36;
        const gh = Math.max(80, h - 84);
        ctx.strokeStyle = "#94A3B8";
        ctx.beginPath();
        ctx.moveTo(gx, 48);
        ctx.lineTo(gx, gy);
        ctx.lineTo(gx + gw, gy);
        ctx.stroke();

        ctx.strokeStyle = "#10B981";
        ctx.lineWidth = 2.6;
        ctx.beginPath();
        for (let t = 0; t <= 10; t += 0.25) {
          const prod = 1 - Math.exp(-0.22 * rateRel * t);
          const px = gx + (t / 10) * gw;
          const py = gy - prod * gh;
          if (t === 0) ctx.moveTo(px, py);
          else ctx.lineTo(px, py);
        }
        ctx.stroke();
        ctx.fillStyle = "#10B981";
        ctx.fillText("Lượng sản phẩm tạo thành", gx, 40);
      } else if (mode === "equilibrium") {
        const brownIntensity = Math.min(
          0.88,
          Math.max(0.08, 0.35 + (tempC - 25) * 0.008 - (pressureAtm - 1) * 0.14)
        );
        const tx = w / 2 - 42;
        const ty = 55;
        const tw = 84;
        const th = Math.max(100, h - 105);

        ctx.fillStyle = `rgba(180, 83, 9, ${brownIntensity})`;
        safeRoundRect(ctx, tx, ty, tw, th, [8, 8, 38, 38]);
        ctx.fill();
        ctx.strokeStyle = "#334155";
        ctx.lineWidth = 2.5;
        safeRoundRect(ctx, tx, ty, tw, th, [8, 8, 38, 38]);
        ctx.stroke();

        ctx.fillStyle = "#0F172A";
        ctx.font = "bold 12px 'JetBrains Mono', monospace";
        ctx.fillText("2NO₂ (nâu đỏ) ⇌ N₂O₄ (không màu), ΔH < 0", 18, 28);
        ctx.font = "12px 'Be Vietnam Pro', sans-serif";
        ctx.fillText(
          tempC > 45
            ? "Tăng nhiệt độ → Cân bằng chuyển dịch chiều nghịch (nâu đậm hơn)"
            : pressureAtm > 1.8
              ? "Tăng áp suất → Cân bằng chuyển dịch chiều thuận (nhạt màu)"
              : "Trạng thái cân bằng trung bình",
          20,
          h - 18
        );
      } else if (mode === "enthalpy") {
        const padL = 58;
        const padR = 36;
        const startY = exothermic ? 90 : h - 98;
        const endY = exothermic ? h - 90 : 95;
        const peakY = 46;
        const midX = w / 2;

        ctx.strokeStyle = "#94A3B8";
        ctx.beginPath();
        ctx.moveTo(padL, 35);
        ctx.lineTo(padL, h - 40);
        ctx.lineTo(w - padR, h - 40);
        ctx.stroke();

        ctx.strokeStyle = exothermic ? "#EF4444" : "#2563EB";
        ctx.lineWidth = 3;
        ctx.beginPath();
        ctx.moveTo(padL + 16, startY);
        ctx.lineTo(padL + 90, startY);
        ctx.quadraticCurveTo(midX, peakY, w - padR - 90, endY);
        ctx.lineTo(w - padR - 16, endY);
        ctx.stroke();

        ctx.strokeStyle = "#10B981";
        ctx.lineWidth = 2;
        ctx.beginPath();
        ctx.moveTo(w - padR - 60, startY);
        ctx.lineTo(w - padR - 60, endY);
        ctx.stroke();

        ctx.fillStyle = "#0F172A";
        ctx.font = "bold 12px 'JetBrains Mono', monospace";
        ctx.fillText(
          exothermic
            ? "Phản ứng TỎA NHIỆT: ΔrH = -285.8 kJ < 0 (Giải phóng nhiệt)"
            : "Phản ứng THU NHIỆT: ΔrH = +178.0 kJ > 0 (Hấp thụ nhiệt)",
          20,
          26
        );
        ctx.fillText("Chất đầu", padL + 20, startY - 10);
        ctx.fillText("Sản phẩm", w - padR - 86, endY - 10);
      } else {
        const tx = w / 2 - 44;
        const ty = 58;
        const tw = 88;
        const th = Math.max(110, h - 102);

        ctx.fillStyle = "rgba(219, 234, 254, 0.45)";
        safeRoundRect(ctx, tx + 2, ty + 35, tw - 4, th - 36, [0, 0, 36, 36]);
        ctx.fill();

        if (addedAgNO3 && halideSalt !== "NaF") {
          const pptColor =
            halideSalt === "NaCl" ? "#FFFFFF" : halideSalt === "NaBr" ? "#FEF08A" : "#FACC15";
          ctx.fillStyle = pptColor;
          safeRoundRect(ctx, tx + 4, ty + th - 48, tw - 8, 44, [0, 0, 32, 32]);
          ctx.fill();
          ctx.strokeStyle = "#94A3B8";
          ctx.lineWidth = 1.5;
          ctx.stroke();
        }

        ctx.strokeStyle = "#334155";
        ctx.lineWidth = 2.5;
        safeRoundRect(ctx, tx, ty, tw, th, [6, 6, 38, 38]);
        ctx.stroke();

        ctx.fillStyle = "#0F172A";
        ctx.font = "bold 12px 'JetBrains Mono', monospace";
        const msg = !addedAgNO3
          ? `Ống nghiệm chứa dung dịch ${halideSalt} (trong suốt)`
          : halideSalt === "NaF"
            ? "NaF + AgNO₃ → Không kết tủa (AgF tan)"
            : halideSalt === "NaCl"
              ? "NaCl + AgNO₃ → Kết tủa AgCl TRẮNG"
              : halideSalt === "NaBr"
                ? "NaBr + AgNO₃ → Kết tủa AgBr VÀNG NHẠT"
                : "NaI + AgNO₃ → Kết tủa AgI VÀNG ĐẬM";
        ctx.fillText(msg, 20, 28);
      }

      if (mode === "kinetics") {
        animId = requestAnimationFrame(render);
      }
    };
    animId = requestAnimationFrame(render);
    return () => cancelAnimationFrame(animId);
  }, [mode, tempC, conc, catalyst, pressureAtm, exothermic, halideSalt, addedAgNO3, size.width, size.height]);

  const chemLegend = useMemo<{ formula: string; items: LegendItem[] }>(() => {
    if (mode === "equilibrium") {
      return {
        formula: "2NO₂ (nâu đỏ) ⇌ N₂O₄ (không màu), ΔH < 0",
        items: [
          { symbol: "T (°C)", name: "Nhiệt độ hệ cân bằng", role: "Chiều thuận tỏa nhiệt nên tăng T làm cân bằng dịch về NO₂ (màu nâu đỏ đậm lên); làm lạnh màu nhạt đi.", colorClass: "bg-amber-600 text-white border-amber-600" },
          { symbol: "P (atm)", name: "Áp suất bình kín", role: "Tăng P làm cân bằng chuyển dịch về phía ít mol khí hơn (N₂O₄), khiến hỗn hợp khí nhạt màu dần.", colorClass: "bg-emerald-600 text-white border-emerald-600" },
        ],
      };
    }
    if (mode === "enthalpy") {
      return {
        formula: "ΔrH° = ΣH_sp − ΣH_cđ · E_a (Năng lượng hoạt hóa)",
        items: [
          { symbol: "ΔrH < 0", name: "Phản ứng tỏa nhiệt", role: "Sản phẩm bền năng lượng hơn chất đầu, giải phóng nhiệt lượng ra môi trường.", colorClass: "bg-red-600 text-white border-red-600" },
          { symbol: "ΔrH > 0", name: "Phản ứng thu nhiệt", role: "Hệ hấp thụ nhiệt từ môi trường; sản phẩm có mức năng lượng cao hơn chất phản ứng.", colorClass: "bg-blue-600 text-white border-blue-600" },
        ],
      };
    }
    if (mode === "halide") {
      return {
        formula: "X⁻ + Ag⁺ → AgX↓ (F⁻ không kết tủa)",
        items: [
          { symbol: "AgCl / Br / I", name: "Màu kết tủa bạc halide", role: "AgF tan; AgCl trắng; AgBr vàng nhạt; AgI vàng đậm — phản ánh sự biến đổi tính chất dãy halogen.", colorClass: "bg-amber-500 text-white border-amber-500" },
        ],
      };
    }
    return {
      formula: "v = k · C_Aᵃ · C_Bᵇ · Quy tắc Van't Hoff: γ ≈ 2–4",
      items: [
        { symbol: "T (°C)", name: "Nhiệt độ phản ứng", role: "Tăng nhiệt độ giúp phân tử chuyển động nhanh hơn và tăng số va chạm hiệu quả vượt qua rào cản E_a.", colorClass: "bg-orange-500 text-white border-orange-500" },
        { symbol: "C (M)", name: "Nồng độ chất phản ứng (Hạt A, B)", role: "Tăng nồng độ làm mật độ phân tử (hạt xanh lục & xanh lam) dày đặc hơn, tăng xác suất va chạm.", colorClass: "bg-blue-600 text-white border-blue-600" },
        { symbol: "Xúc tác", name: "Chất xúc tác", role: "Làm giảm năng lượng hoạt hóa E_a, giúp phản ứng đạt sản phẩm nhanh hơn mà không bị tiêu hao.", colorClass: "bg-emerald-600 text-white border-emerald-600" },
      ],
    };
  }, [mode]);

  return (
    <div className="flex flex-col bg-white">
      <div className="p-3.5 border-b border-slate-200 bg-slate-50/70 flex items-center justify-between gap-2 flex-wrap shrink-0">
        <div>
          <h3 className="font-display font-bold text-sm text-slate-900">
            Lab Hóa học 10–11 · Tốc độ phản ứng, Cân bằng, Enthalpy &amp; Halide
          </h3>
          <div className="flex gap-1.5 mt-1.5 flex-wrap">
            {[
              { id: "kinetics" as ChemMode, label: "Tốc độ phản ứng" },
              { id: "equilibrium" as ChemMode, label: "Cân bằng Le Chatelier" },
              { id: "enthalpy" as ChemMode, label: "Biến thiên Enthalpy" },
              { id: "halide" as ChemMode, label: "Nhận biết Halide" },
            ].map((m) => (
              <button
                key={m.id}
                type="button"
                onClick={() => setMode(m.id)}
                className={`px-2.5 py-1 rounded-lg text-[11px] font-semibold border ${mode === m.id ? "bg-emerald-600 text-white border-emerald-600" : "bg-white text-slate-700 border-slate-200"
                  }`}
              >
                {m.label}
              </button>
            ))}
          </div>
        </div>
        <button
          type="button"
          onClick={() => {
            setTempC(35);
            setConc(1.0);
            setCatalyst(false);
            setAddedAgNO3(false);
          }}
          className="p-1.5 rounded-lg border border-slate-200 bg-white text-slate-700"
        >
          <RotateCcw className="w-3.5 h-3.5" />
        </button>
      </div>

      <div ref={wrapRef} className="relative h-[360px] sm:h-[400px] shrink-0 overflow-hidden">
        <canvas ref={canvasRef} className="absolute inset-0 w-full h-full block" />
      </div>

      <div className="border-t border-slate-200 p-3.5 bg-slate-50/70 grid grid-cols-1 sm:grid-cols-3 gap-3 items-center shrink-0 min-w-0">
        {mode === "kinetics" && (
          <>
            <label className="space-y-1">
              <div className="flex justify-between text-xs font-mono-num"><span>Nhiệt độ T</span><strong className="text-emerald-700">{tempC}°C</strong></div>
              <input type="range" min={10} max={80} step={5} value={tempC} onChange={(e) => setTempC(Number(e.target.value))} className="w-full accent-emerald-600" />
            </label>
            <label className="space-y-1">
              <div className="flex justify-between text-xs font-mono-num"><span>Nồng độ C</span><strong className="text-emerald-700">{conc.toFixed(1)}M</strong></div>
              <input type="range" min={0.4} max={2.0} step={0.2} value={conc} onChange={(e) => setConc(Number(e.target.value))} className="w-full accent-emerald-600" />
            </label>
            <label className="flex items-center gap-2 bg-white border border-slate-200 rounded-xl px-3 py-2 cursor-pointer">
              <input type="checkbox" checked={catalyst} onChange={(e) => setCatalyst(e.target.checked)} className="accent-emerald-600" />
              <span className="text-xs font-semibold text-slate-700">Chất xúc tác</span>
            </label>
          </>
        )}
        {mode === "equilibrium" && (
          <>
            <label className="space-y-1">
              <div className="flex justify-between text-xs font-mono-num"><span>Nhiệt độ T</span><strong className="text-amber-700">{tempC}°C</strong></div>
              <input type="range" min={0} max={80} step={5} value={tempC} onChange={(e) => setTempC(Number(e.target.value))} className="w-full accent-amber-600" />
            </label>
            <label className="space-y-1 col-span-1 sm:col-span-2">
              <div className="flex justify-between text-xs font-mono-num"><span>Áp suất P</span><strong className="text-emerald-700">{pressureAtm.toFixed(1)} atm</strong></div>
              <input type="range" min={0.5} max={3.0} step={0.5} value={pressureAtm} onChange={(e) => setPressureAtm(Number(e.target.value))} className="w-full accent-emerald-600" />
            </label>
          </>
        )}
        {mode === "enthalpy" && (
          <div className="col-span-1 sm:col-span-3 flex flex-wrap gap-2">
            <button type="button" onClick={() => setExothermic(true)} className={`flex-1 min-w-[140px] py-2 px-3 rounded-xl text-xs font-semibold border ${exothermic ? "bg-red-600 text-white border-red-600" : "bg-white text-slate-700 border-slate-200"}`}>
              Phản ứng tỏa nhiệt (ΔrH &lt; 0)
            </button>
            <button type="button" onClick={() => setExothermic(false)} className={`flex-1 min-w-[140px] py-2 px-3 rounded-xl text-xs font-semibold border ${!exothermic ? "bg-blue-600 text-white border-blue-600" : "bg-white text-slate-700 border-slate-200"}`}>
              Phản ứng thu nhiệt (ΔrH &gt; 0)
            </button>
          </div>
        )}
        {mode === "halide" && (
          <>
            <select
              value={halideSalt}
              onChange={(e) => {
                setHalideSalt(e.target.value as "NaCl" | "NaBr" | "NaI" | "NaF");
                setAddedAgNO3(false);
              }}
              className="px-3 py-2 rounded-xl border border-slate-200 bg-white text-xs font-semibold w-full"
            >
              <option value="NaF">Dung dịch NaF</option>
              <option value="NaCl">Dung dịch NaCl</option>
              <option value="NaBr">Dung dịch NaBr</option>
              <option value="NaI">Dung dịch NaI</option>
            </select>
            <button type="button" onClick={() => setAddedAgNO3(true)} className="col-span-1 sm:col-span-2 py-2 px-3 rounded-xl bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-semibold">
              Nhỏ dung dịch AgNO₃ vào ống nghiệm
            </button>
          </>
        )}
      </div>

      <SimulationLegend
        title="Chú thích đại lượng, màu sắc & vai trò (Hóa học)"
        formula={chemLegend.formula}
        items={chemLegend.items}
      />
    </div>
  );
};
