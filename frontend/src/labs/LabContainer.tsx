import React, { Suspense, lazy, useCallback, useEffect, useRef, useState } from "react";
import {
  Atom,
  BookOpen,
  BookmarkCheck,
  ChevronDown,
  ChevronUp,
  GraduationCap,
  Maximize2,
  Plus,
  Trash2,
  UserCheck,
} from "lucide-react";
import { createSimulation, deleteSimulation, fetchSimulations } from "../api/client";
import { ErrorBoundary } from "../components/ErrorBoundary";
import { useAuth } from "../context/AuthContext";
import { SavedSimulation, SimType } from "../types";

const CubicFunctionLab = lazy(() =>
  import("./CubicFunctionLab").then((m) => ({ default: m.CubicFunctionLab }))
);
const Geometry3DLab = lazy(() =>
  import("./Geometry3DLab").then((m) => ({ default: m.Geometry3DLab }))
);
const ProjectileLab = lazy(() =>
  import("./ProjectileLab").then((m) => ({ default: m.ProjectileLab }))
);
const SpringPendulumLab = lazy(() =>
  import("./SpringPendulumLab").then((m) => ({ default: m.SpringPendulumLab }))
);
const TitrationLab = lazy(() =>
  import("./TitrationLab").then((m) => ({ default: m.TitrationLab }))
);
const WaveInterferenceLab = lazy(() =>
  import("./WaveInterferenceLab").then((m) => ({ default: m.WaveInterferenceLab }))
);
const EmWaveLab = lazy(() =>
  import("./EmWaveLab").then((m) => ({ default: m.EmWaveLab }))
);
const SoundSpeedLab = lazy(() =>
  import("./SoundSpeedLab").then((m) => ({ default: m.SoundSpeedLab }))
);
const SoundFrequencyLab = lazy(() =>
  import("./SoundFrequencyLab").then((m) => ({ default: m.SoundFrequencyLab }))
);
const ElectricFieldLab = lazy(() =>
  import("./ElectricFieldLab").then((m) => ({ default: m.ElectricFieldLab }))
);
const DcCircuitLab = lazy(() =>
  import("./DcCircuitLab").then((m) => ({ default: m.DcCircuitLab }))
);

interface LabContainerProps {
  lessonId?: string | null;
  instanceKey?: string;
  simType: SimType;
  simConfig: Record<string, unknown>;
  externalParams: Record<string, unknown> | null;
  syncSeq: number;
  initialSavedSims?: SavedSimulation[];
  onExpandLesson?: () => void;
  onModelChange?: (model: string) => void;
}

export const LabContainer: React.FC<LabContainerProps> = ({
  lessonId = null,
  instanceKey,
  simType,
  simConfig,
  externalParams,
  syncSeq,
  initialSavedSims,
  onExpandLesson,
  onModelChange,
}) => {
  const { user } = useAuth();
  const defaultSaveRole: "teacher" | "student" =
    user?.role === "admin" || user?.role === "teacher" ? "teacher" : "student";

  const [savedSims, setSavedSims] = useState<SavedSimulation[]>(initialSavedSims || []);
  const [localParams, setLocalParams] = useState<Record<string, unknown> | null>(externalParams);
  const [localSyncSeq, setLocalSyncSeq] = useState(syncSeq);
  const liveParamsRef = useRef<Record<string, unknown>>(simConfig);
  const fetchSimsSeqRef = useRef(0);

  const [showSavedDrawer, setShowSavedDrawer] = useState(false);
  const [showSaveForm, setShowSaveForm] = useState(false);
  const [saveTitle, setSaveTitle] = useState("");
  const [saveRole, setSaveRole] = useState<"teacher" | "student">(defaultSaveRole);
  const [saveDesc, setSaveDesc] = useState("");
  const [saving, setSaving] = useState(false);

  useEffect(() => {
    setSaveRole(defaultSaveRole);
  }, [defaultSaveRole]);

  useEffect(() => {
    liveParamsRef.current = simConfig;
    if (syncSeq > 0 && externalParams) {
      setLocalParams(externalParams);
      setLocalSyncSeq((n) => Math.max(n + 1, syncSeq));
    } else {
      setLocalParams(null);
    }
  }, [lessonId, simType, simConfig, syncSeq, externalParams]);

  useEffect(() => {
    if (initialSavedSims) {
      setSavedSims(initialSavedSims);
    }
    if (simType === "none") return;

    let cancelled = false;
    const seq = ++fetchSimsSeqRef.current;

    void fetchSimulations({ sim_type: simType })
      .then((list) => {
        if (cancelled || seq !== fetchSimsSeqRef.current) return;
        setSavedSims(
          lessonId
            ? list.filter((s) => !s.lesson_id || s.lesson_id === lessonId)
            : list
        );
      })
      .catch(() => {
        // Keep existing or initialSavedSims on transient fetch error
      });

    return () => {
      cancelled = true;
    };
  }, [lessonId, simType, initialSavedSims]);

  // Store live slider state in ref so rapid dragging never triggers parent React re-renders
  const handleParamsReport = useCallback((params: Record<string, unknown>) => {
    liveParamsRef.current = params;
    const model = params.apparatus ?? params.mode;
    if (typeof model === "string") onModelChange?.(model);
  }, [onModelChange]);

  const handleApplySaved = (sim: SavedSimulation) => {
    setLocalParams({ ...sim.params_json });
    setLocalSyncSeq((n) => n + 1);
    setShowSavedDrawer(false);
  };

  const handleSaveSim = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!saveTitle.trim() || simType === "none") return;
    setSaving(true);
    try {
      const created = await createSimulation({
        lesson_id: lessonId || null,
        sim_type: simType,
        title: saveTitle.trim(),
        author_role: saveRole,
        description: saveDesc.trim(),
        params_json: liveParamsRef.current,
      });
      setSavedSims((prev) => [created, ...prev]);
      setSaveTitle("");
      setSaveDesc("");
      setShowSaveForm(false);
      setShowSavedDrawer(true);
    } catch (err) {
      alert(err instanceof Error ? err.message : "Không thể lưu cấu hình mô phỏng");
    } finally {
      setSaving(false);
    }
  };

  const handleDeleteSaved = async (id: string) => {
    try {
      await deleteSimulation(id);
      setSavedSims((prev) => prev.filter((s) => s.id !== id));
    } catch (err) {
      alert(err instanceof Error ? err.message : "Không thể xóa cấu hình");
    }
  };

  if (simType === "none") {
    return (
      <div className="flex-1 flex flex-col items-center justify-center p-8 text-center bg-slate-50/70">
        <div className="w-14 h-14 rounded-2xl bg-white border border-slate-200 flex items-center justify-center mb-4 shadow-sm">
          <BookOpen className="w-7 h-7 text-blue-600" />
        </div>
        <h3 className="font-display text-lg font-bold text-slate-900">
          Bài học Lý thuyết
        </h3>
        <p className="text-sm text-slate-600 max-w-md mt-2 leading-relaxed">
          Bài học này tập trung kiến thức lý thuyết và hệ thống bài tập. Bạn có thể chuyển sang{" "}
          <strong>Xưởng Mô phỏng 2D/3D</strong> trên thanh tiêu đề nếu muốn thực hành tự do.
        </p>
        {onExpandLesson && (
          <button
            type="button"
            onClick={onExpandLesson}
            className="mt-5 inline-flex items-center gap-2 px-4 py-2.5 rounded-xl bg-slate-900 hover:bg-slate-800 text-white text-xs font-semibold shadow-sm transition-colors"
          >
            <Maximize2 className="w-3.5 h-3.5" />
            Quay lại đọc Lý thuyết
          </button>
        )}
      </div>
    );
  }

  const labKey = `${instanceKey ?? lessonId ?? "sandbox"}-${simType}`;
  const commonProps = {
    initialConfig: simConfig,
    externalParams: localParams,
    syncSeq: localSyncSeq,
    onParamsChange: handleParamsReport,
  };

  let labNode: React.ReactNode = null;
  switch (simType) {
    case "geometry_3d":
      labNode = <Geometry3DLab key={labKey} {...commonProps} />;
      break;
    case "cubic_func":
      labNode = <CubicFunctionLab key={labKey} {...commonProps} />;
      break;
    case "spring_pendulum":
      labNode = <SpringPendulumLab key={labKey} {...commonProps} />;
      break;
    case "wave_interference":
      labNode = <WaveInterferenceLab key={labKey} {...commonProps} />;
      break;
    case "em_wave":
      labNode = <EmWaveLab key={labKey} {...commonProps} />;
      break;
    case "sound_speed":
      labNode = <SoundSpeedLab key={labKey} {...commonProps} />;
      break;
    case "sound_frequency":
      labNode = <SoundFrequencyLab key={labKey} {...commonProps} />;
      break;
    case "electric_field":
      labNode = <ElectricFieldLab key={labKey} {...commonProps} />;
      break;
    case "dc_circuit":
      labNode = <DcCircuitLab key={labKey} {...commonProps} />;
      break;
    case "projectile_drag":
      labNode = <ProjectileLab key={labKey} {...commonProps} />;
      break;
    case "acid_base_titration":
      labNode = <TitrationLab key={labKey} {...commonProps} />;
      break;
    default:
      labNode = null;
  }

  return (
    <div className="flex flex-col h-full min-h-0 bg-white overflow-hidden">
      {/* Compact Preset & Save Toolbar */}
      <div className="px-3.5 py-2 border-b border-slate-200 bg-slate-50/80 flex flex-wrap items-center justify-between gap-2 shrink-0 min-w-0">
        <button
          type="button"
          onClick={() => setShowSavedDrawer((v) => !v)}
          className="inline-flex items-center gap-1.5 px-2.5 py-1 rounded-lg bg-white border border-slate-200 hover:border-slate-300 text-xs font-semibold text-slate-700"
        >
          <BookmarkCheck className="w-3.5 h-3.5 text-orange-500" />
          Kịch bản ({savedSims.length})
          {showSavedDrawer ? <ChevronUp className="w-3.5 h-3.5" /> : <ChevronDown className="w-3.5 h-3.5" />}
        </button>

        <button
          type="button"
          onClick={() => setShowSaveForm((v) => !v)}
          className="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg bg-slate-900 hover:bg-slate-800 text-white text-xs font-semibold transition-colors"
        >
          <Plus className="w-3.5 h-3.5" />
          Lưu thông số
        </button>
      </div>

      {/* Collapsible Saved Drawer */}
      {showSavedDrawer && (
        <div className="px-3.5 py-2.5 border-b border-slate-200 bg-slate-50 flex flex-wrap gap-2 shrink-0 max-h-32 overflow-y-auto">
          {savedSims.length === 0 ? (
            <span className="text-xs text-slate-500 italic">
              Chưa có kịch bản nào cho mô phỏng này. Bấm "Lưu thông số hiện tại" để tạo mẫu cho lớp.
            </span>
          ) : (
            savedSims.map((sim) => (
              <div
                key={sim.id}
                className="inline-flex items-center gap-1.5 rounded-lg border border-slate-200 bg-white pl-2.5 pr-1.5 py-1 text-xs hover:border-blue-400 transition-colors"
              >
                <button
                  type="button"
                  onClick={() => handleApplySaved(sim)}
                  title={sim.description || "Nạp cấu hình vào Lab"}
                  className="inline-flex items-center gap-1.5 font-semibold text-slate-700 hover:text-blue-700"
                >
                  <span
                    className={`px-1.5 py-0.5 rounded text-[10px] font-bold ${
                      sim.author_role === "teacher"
                        ? "bg-orange-100 text-orange-700"
                        : "bg-blue-100 text-blue-700"
                    }`}
                  >
                    {sim.author_role === "teacher" ? "GV" : "HS"}
                  </span>
                  <span>{sim.title}</span>
                </button>
                <button
                  type="button"
                  onClick={() => handleDeleteSaved(sim.id)}
                  title="Xóa kịch bản"
                  className="p-0.5 text-slate-400 hover:text-red-600 rounded"
                >
                  <Trash2 className="w-3.5 h-3.5" />
                </button>
              </div>
            ))
          )}
        </div>
      )}

      {/* Collapsible Save Form */}
      {showSaveForm && (
        <form
          onSubmit={handleSaveSim}
          className="px-3.5 py-2.5 border-b border-blue-200 bg-blue-50/70 flex flex-wrap items-center gap-2 shrink-0"
        >
          <div className="flex items-center gap-1 bg-white border border-slate-200 rounded-lg p-0.5">
            <button
              type="button"
              onClick={() => setSaveRole("teacher")}
              className={`inline-flex items-center gap-1 px-2 py-1 rounded-md text-xs font-semibold ${
                saveRole === "teacher" ? "bg-orange-500 text-white" : "text-slate-600"
              }`}
            >
              <UserCheck className="w-3 h-3" />
              Giáo viên
            </button>
            <button
              type="button"
              onClick={() => setSaveRole("student")}
              className={`inline-flex items-center gap-1 px-2 py-1 rounded-md text-xs font-semibold ${
                saveRole === "student" ? "bg-blue-600 text-white" : "text-slate-600"
              }`}
            >
              <GraduationCap className="w-3 h-3" />
              Học sinh
            </button>
          </div>
          <input
            type="text"
            required
            value={saveTitle}
            onChange={(e) => setSaveTitle(e.target.value)}
            placeholder="Tên kịch bản (VD: Cộng hưởng f = f₀, Giao thoa Y-âng 650nm...)"
            className="w-full sm:flex-1 sm:min-w-[200px] min-w-0 px-2.5 py-1.5 rounded-lg border border-slate-200 bg-white text-xs"
          />
          <input
            type="text"
            value={saveDesc}
            onChange={(e) => setSaveDesc(e.target.value)}
            placeholder="Ghi chú ngắn"
            className="w-full sm:w-40 min-w-0 px-2.5 py-1.5 rounded-lg border border-slate-200 bg-white text-xs"
          />
          <button
            type="submit"
            disabled={saving}
            className="px-3 py-1.5 rounded-lg bg-blue-600 hover:bg-blue-700 text-white text-xs font-semibold disabled:opacity-50 inline-flex items-center gap-1"
          >
            <Atom className="w-3.5 h-3.5" />
            {saving ? "Đang lưu..." : "Lưu lại"}
          </button>
        </form>
      )}

      {/* Actual Lab Component */}
      <div className="flex-1 min-h-0 flex flex-col overflow-y-auto">
        <ErrorBoundary name={`lab-${simType}`} resetKey={labKey} compact>
          <Suspense
            fallback={
              <div className="flex-1 flex items-center justify-center p-8 text-xs font-semibold text-slate-500">
                Đang nạp mô phỏng trực quan 2D/3D...
              </div>
            }
          >
            {labNode}
          </Suspense>
        </ErrorBoundary>
      </div>
    </div>
  );
};
