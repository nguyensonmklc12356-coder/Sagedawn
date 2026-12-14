import React, { useEffect, useMemo, useState } from "react";
import {
  Activity,
  ArrowLeft,
  Atom,
  Box,
  FlaskConical,
  Layers,
  Sparkles,
  Waves,
  Zap,
} from "lucide-react";
import { LabContainer } from "../labs/LabContainer";
import { SimType, SubjectId } from "../types";

interface SandboxViewProps {
  initialSimType?: SimType;
  initialPreset?: Record<string, unknown> | null;
  onReturnToExam?: () => void;
  onSimChange?: (simType: SimType) => void;
  onBack: () => void;
}

interface SandboxLabOption {
  id: string;
  simType: SimType;
  subjectId: SubjectId;
  shortLabel: string;
  dimBadge: "2D + 3D" | "3D" | "2D";
  defaultConfig: Record<string, unknown>;
  icon: React.ReactNode;
}

const SANDBOX_LABS: SandboxLabOption[] = [
  {
    id: "osc_pendulum",
    simType: "spring_pendulum",
    subjectId: "physics",
    shortLabel: "Con lắc đơn",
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
    icon: <Activity className="w-3.5 h-3.5" />,
  },
  {
    id: "osc_spring_h",
    simType: "spring_pendulum",
    subjectId: "physics",
    shortLabel: "Con lắc lò xo",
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
    icon: <Activity className="w-3.5 h-3.5" />,
  },
  {
    id: "wave_lab",
    simType: "wave_interference",
    subjectId: "physics",
    shortLabel: "Giao thoa sóng nước",
    dimBadge: "2D + 3D",
    defaultConfig: { mode: "water", srcSepCm: 10, waterLambdaCm: 2.4, oppositePhase: false },
    icon: <Waves className="w-3.5 h-3.5" />,
  },
  {
    id: "wave_young_lab",
    simType: "wave_interference",
    subjectId: "physics",
    shortLabel: "Giao thoa Khe Y-âng",
    dimBadge: "2D + 3D",
    defaultConfig: { mode: "young", slitAMm: 1.0, screenDM: 2.0, lightNm: 600, screenXMm: 1.2 },
    icon: <Sparkles className="w-3.5 h-3.5" />,
  },
  {
    id: "em_wave_lab",
    simType: "em_wave",
    subjectId: "physics",
    shortLabel: "Sóng điện từ 3D",
    dimBadge: "2D + 3D",
    defaultConfig: { viewDim: "3d", logFreq: 14.7, eAmpScale: 1.0, speed: 1.0 },
    icon: <Waves className="w-3.5 h-3.5" />,
  },
  {
    id: "sound_freq_lab",
    simType: "sound_frequency",
    subjectId: "physics",
    shortLabel: "Đo tần số sóng âm",
    dimBadge: "2D",
    defaultConfig: { forkFreq: 440, distanceCm: 20 },
    icon: <Activity className="w-3.5 h-3.5" />,
  },
  {
    id: "sound_speed_lab",
    simType: "sound_speed",
    subjectId: "physics",
    shortLabel: "Đo tốc độ truyền âm",
    dimBadge: "2D",
    defaultConfig: { freq: 500, speedOfSound: 340, pistonMm: 170 },
    icon: <Activity className="w-3.5 h-3.5" />,
  },
  {
    id: "electric_lab",
    simType: "electric_field",
    subjectId: "physics",
    shortLabel: "Điện trường & Tụ",
    dimBadge: "2D + 3D",
    defaultConfig: { mode: "charges", q1: 4, q2: -4, distanceCm: 14, eps: 1 },
    icon: <Sparkles className="w-3.5 h-3.5" />,
  },
  {
    id: "circuit_lab",
    simType: "dc_circuit",
    subjectId: "physics",
    shortLabel: "Dòng điện & Mạch",
    dimBadge: "2D + 3D",
    defaultConfig: { mode: "source", emf: 12, rInt: 1.5, rExt: 4.5, loadType: "resistor" },
    icon: <Zap className="w-3.5 h-3.5" />,
  },
  {
    id: "projectile_lab",
    simType: "projectile_drag",
    subjectId: "physics",
    shortLabel: "Ném xiên (Lý 10)",
    dimBadge: "2D",
    defaultConfig: { v0: 28, angle: 45, h0: 2, planet: "earth", airDrag: true },
    icon: <Atom className="w-3.5 h-3.5" />,
  },
  {
    id: "geo_3d",
    simType: "geometry_3d",
    subjectId: "math",
    shortLabel: "Hình học 3D",
    dimBadge: "3D",
    defaultConfig: {},
    icon: <Box className="w-3.5 h-3.5" />,
  },
  {
    id: "cubic_func",
    simType: "cubic_func",
    subjectId: "math",
    shortLabel: "Hàm bậc ba",
    dimBadge: "2D",
    defaultConfig: { a: 1, b: 0, c: -3, d: 1, x0: 1.2 },
    icon: <Atom className="w-3.5 h-3.5" />,
  },
  {
    id: "titration",
    simType: "acid_base_titration",
    subjectId: "chemistry",
    shortLabel: "Chuẩn độ Hóa 11",
    dimBadge: "2D",
    defaultConfig: { acidConc: 0.1, acidVol: 25, baseConc: 0.1, indicator: "phenolphthalein" },
    icon: <FlaskConical className="w-3.5 h-3.5" />,
  },
];

const SPRING_APPARATUS_MODES = new Set([
  "vertical",
  "resonance",
  "forced",
  "horizontal",
  "phase",
]);

function resolveInitialLab(simType?: SimType, preset?: Record<string, unknown> | null): SandboxLabOption {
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

export const SandboxView: React.FC<SandboxViewProps> = ({
  initialSimType,
  initialPreset = null,
  onReturnToExam,
  onSimChange,
  onBack,
}) => {
  const resolvedInit = useMemo(
    () => resolveInitialLab(initialSimType, initialPreset),
    [initialSimType, initialPreset]
  );

  const [subjectFilter, setSubjectFilter] = useState<"all" | SubjectId>(
    initialSimType ? resolvedInit.subjectId : "physics"
  );
  const [selected, setSelected] = useState<SandboxLabOption>(resolvedInit);
  const [activePreset, setActivePreset] = useState<Record<string, unknown> | null>(
    initialPreset ?? null
  );
  const [presetSeq, setPresetSeq] = useState<number>(initialPreset ? 1 : 0);

  useEffect(() => {
    if (initialSimType && initialSimType !== "none") {
      const next = resolveInitialLab(initialSimType, initialPreset);
      setSelected(next);
      setSubjectFilter(next.subjectId);
      if (initialPreset) {
        setActivePreset(initialPreset);
        setPresetSeq((n) => Math.max(1, n + 1));
      } else {
        setActivePreset(null);
      }
    }
  }, [initialSimType, initialPreset]);

  const filteredLabs = useMemo(() => {
    if (subjectFilter === "all") return SANDBOX_LABS;
    return SANDBOX_LABS.filter((l) => l.subjectId === subjectFilter);
  }, [subjectFilter]);

  const handleSelectLab = (lab: SandboxLabOption) => {
    setSelected(lab);
    setActivePreset(null);
    onSimChange?.(lab.simType);
  };

  return (
    <div className="max-w-[1440px] mx-auto px-3 sm:px-6 py-4 flex flex-col gap-3 min-w-0">
      {onReturnToExam && (
        <div className="bg-amber-50 border border-amber-200 rounded-2xl px-4 py-2.5 flex flex-wrap items-center justify-between gap-2 shadow-2xs">
          <span className="text-xs font-semibold text-amber-950">
            Đang kiểm chứng câu hỏi đề thi trên Mô phỏng 2D/3D với thông số đã nạp sẵn.
          </span>
          <button
            type="button"
            onClick={onReturnToExam}
            className="inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-xl bg-white hover:bg-amber-100 border border-amber-300 text-amber-900 text-xs font-bold shadow-2xs"
          >
            <ArrowLeft className="w-3.5 h-3.5" />
            Quay lại kết quả đề thi
          </button>
        </div>
      )}

      {/* Compact Two-Tier Top Selector: Subject Filter -> Single Experiment */}
      <div className="bg-white border border-slate-200 rounded-2xl px-3.5 sm:px-4 py-3 space-y-2.5 shadow-sm min-w-0">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <div className="flex items-center gap-3 min-w-0">
            <button
              type="button"
              onClick={onBack}
              className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-slate-100 hover:bg-slate-200 text-slate-700 text-xs font-semibold shrink-0"
            >
              <ArrowLeft className="w-3.5 h-3.5" />
              Quay lại
            </button>
            <div className="min-w-0">
              <h1 className="font-display text-sm sm:text-base font-bold text-slate-900 leading-tight truncate">
                Xưởng Mô phỏng Thí nghiệm 2D / 3D
              </h1>
              <p className="text-[11px] text-slate-500 truncate">
                Chọn chuyên đề bên dưới để thực hành thí nghiệm trực quan 2D/3D tự do.
              </p>
            </div>
          </div>

          <div className="flex items-center gap-2 flex-wrap">
            {/* Subject Filter */}
            <div className="inline-flex rounded-xl border border-slate-200 bg-slate-100/80 p-1 gap-1 flex-wrap">
              {[
                { id: "physics" as const, label: "Vật lý" },
                { id: "math" as const, label: "Toán học" },
                { id: "chemistry" as const, label: "Hóa học" },
                { id: "all" as const, label: "Tất cả" },
              ].map((tab) => (
                <button
                  key={tab.id}
                  type="button"
                  onClick={() => {
                    setSubjectFilter(tab.id);
                    if (tab.id !== "all" && selected.subjectId !== tab.id) {
                      const first = SANDBOX_LABS.find((l) => l.subjectId === tab.id);
                      if (first) handleSelectLab(first);
                    }
                  }}
                  className={`px-2.5 sm:px-3 py-1 rounded-lg text-xs font-bold transition-colors ${subjectFilter === tab.id ? "bg-white text-slate-900 shadow-xs" : "text-slate-600"
                    }`}
                >
                  {tab.label}
                </button>
              ))}
            </div>
          </div>
        </div>

        {/* Step Pills: 1 Simulation Active at a time */}
        <div className="flex items-center gap-1.5 flex-wrap pt-1 border-t border-slate-100">
          <span className="text-[11px] font-bold text-slate-500 mr-1">Chuyên đề:</span>
          {filteredLabs.map((lab) => {
            const active = selected.id === lab.id;
            return (
              <button
                key={lab.id}
                type="button"
                onClick={() => handleSelectLab(lab)}
                className={`inline-flex items-center gap-1.5 px-2.5 sm:px-3 py-1.5 rounded-xl border text-xs font-bold transition-all ${active
                  ? "bg-slate-900 text-white border-slate-900 shadow-xs"
                  : "bg-slate-50 text-slate-700 border-slate-200 hover:bg-orange-50 hover:border-orange-300"
                  }`}
              >
                {lab.icon}
                <span>{lab.shortLabel}</span>
                <span
                  className={`inline-flex items-center gap-0.5 px-1.5 py-0.5 rounded text-[9px] font-bold ${active
                    ? "bg-blue-500 text-white"
                    : lab.dimBadge.includes("3D")
                      ? "bg-blue-100 text-blue-700"
                      : "bg-slate-200 text-slate-700"
                    }`}
                >
                  {lab.dimBadge.includes("3D") ? <Box className="w-2.5 h-2.5" /> : <Layers className="w-2.5 h-2.5" />}
                  {lab.dimBadge}
                </span>
              </button>
            );
          })}
        </div>
      </div>

      {/* Stage Area */}
      <div className="bg-white border border-slate-200 rounded-2xl shadow-sm overflow-hidden flex flex-col min-h-[520px] lg:min-h-[620px] min-w-0">
        <LabContainer
          lessonId={null}
          instanceKey={selected.id}
          simType={selected.simType}
          simConfig={selected.defaultConfig}
          externalParams={activePreset}
          syncSeq={presetSeq}
        />
      </div>
    </div>
  );
};
