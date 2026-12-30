import React, { useEffect, useMemo, useState } from "react";
import { ArrowLeft } from "lucide-react";
import { SANDBOX_LABS, resolveInitialLab, type SandboxLabOption } from "./labCatalog";
import { useStudyNames } from "./lesson/StudyControls";
import { LabContainer } from "../labs/LabContainer";
import { SimType, SubjectId } from "../types";

interface SandboxViewProps {
  initialSimType?: SimType;
  initialPreset?: Record<string, unknown> | null;
  onReturnToExam?: () => void;
  onSimChange?: (simType: SimType, preset?: Record<string, unknown>) => void;
  onBack: () => void;
}

export const SandboxView: React.FC<SandboxViewProps> = ({
  initialSimType,
  initialPreset = null,
  onReturnToExam,
  onSimChange,
  onBack,
}) => {
  const names = useStudyNames();
  const resolvedInit = useMemo(
    () => resolveInitialLab(initialSimType, initialPreset),
    [initialSimType, initialPreset]
  );

  const [subjectFilter, setSubjectFilter] = useState<"all" | SubjectId>(
    initialSimType ? resolvedInit.subjectId : "physics"
  );
  const [model, setModel] = useState("");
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

  const labGroups = useMemo(() => {
    const labs = SANDBOX_LABS.filter(l => subjectFilter === "all" || l.subjectId === subjectFilter);
    return labs.filter((lab, i) => labs.findIndex(l => l.simType === lab.simType) === i);
  }, [subjectFilter]);

  const handleSelectLab = (lab: SandboxLabOption) => {
    setModel("");
    setSelected(lab);
    setActivePreset(null);
    const preset = lab.simType === "wave_interference" ? { mode: lab.defaultConfig.mode } :
      lab.simType === "spring_pendulum" ? { apparatus: lab.defaultConfig.apparatus } : undefined;
    onSimChange?.(lab.simType, preset);
  };

  const modelTitles: Partial<Record<SimType, Record<string, string>>> = {
    wave_interference: {
      water:"Giao thoa sóng nước", young:"Giao thoa khe Young", prop:"Truyền sóng", standing:"Sóng dừng" },
    spring_pendulum: {
      pendulum:"Con lắc đơn", horizontal:"Con lắc lò xo", vertical:"Con lắc lò xo đứng", resonance:"Tắt dần và cộng hưởng" },
  };
  const title = modelTitles[selected.simType]?.[model] ?? selected.shortLabel;
  return (
    <div className="dawn-wrap dawn-bench">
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

      <header className="bench-head">
        <div>
          <button className="study-back" onClick={onBack}><ArrowLeft size={16}/> Quay lại</button>
          <h1>{title}</h1>
        </div>
        <div className="study-filters">
          <select aria-label="Môn học" value={subjectFilter} onChange={e => {
            const id = e.target.value as SubjectId | "all";
            setSubjectFilter(id);
            if (id !== "all" && selected.subjectId !== id) {
              const first = SANDBOX_LABS.find(l => l.subjectId === id);
              if (first) handleSelectLab(first);
            }
          }}>
            <option value="all">Tất cả môn</option>
            {Object.entries(names).map(([id,name]) => <option key={id} value={id}>{name}</option>)}
          </select>
          <select aria-label="Đổi phòng thí nghiệm" value={selected.simType} onChange={e => {
            const next = labGroups.find(l => l.simType === e.target.value);
            if (next) handleSelectLab(next);
          }}>
            {labGroups.map(l => (
              <option key={l.simType} value={l.simType}>
                {l.simType === "spring_pendulum" ? "Dao động cơ" : l.simType === "wave_interference" ? "Sóng và giao thoa" : l.shortLabel}
              </option>
            ))}
          </select>
        </div>
      </header>
      {/* Stage Area */}
      <div className="bg-white border border-slate-200 rounded-2xl shadow-sm overflow-hidden flex flex-col min-h-[460px] lg:min-h-[620px] min-w-0">
        <LabContainer
          lessonId={null}
          onModelChange={setModel}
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
