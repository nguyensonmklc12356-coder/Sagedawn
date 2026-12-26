import React from "react";
import { ArrowLeft, BookOpen, Sliders } from "lucide-react";
import { LabContainer } from "../../labs/LabContainer";
import type { LessonDetail, SgkExercise } from "../../types";

interface LessonSimulationStudioProps {
  lesson: LessonDetail;
  activeExercisePrompt: SgkExercise | null;
  externalLabParams: Record<string, unknown> | null;
  labSyncSeq: number;
  onBackToTheory: () => void;
  onBackToExercises: () => void;
}

export const LessonSimulationStudio: React.FC<LessonSimulationStudioProps> = ({
  lesson,
  activeExercisePrompt,
  externalLabParams,
  labSyncSeq,
  onBackToTheory,
  onBackToExercises,
}) => (
  <div className="flex-1 flex flex-col gap-3">
    <div className="bg-white border border-slate-200 rounded-2xl px-4 py-2.5 flex flex-wrap items-center justify-between gap-2.5 shadow-2xs">
      <div className="flex items-center gap-2 min-w-0">
        <span className="inline-flex items-center gap-1.5 px-2.5 py-1 rounded-lg bg-orange-50 border border-orange-200 text-orange-700 text-xs font-bold">
          <Sliders className="w-3.5 h-3.5" />
          Phòng Thí nghiệm Mô phỏng 2D / 3D
        </span>
        {activeExercisePrompt && (
          <span className="text-xs text-slate-600 truncate max-w-full sm:max-w-[280px]">
            Đang nạp: <strong>{activeExercisePrompt.source_label}</strong>
          </span>
        )}
      </div>

      <button
        type="button"
        onClick={onBackToTheory}
        className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-slate-100 hover:bg-slate-200 text-slate-700 text-xs font-bold transition-colors"
      >
        <BookOpen className="w-3.5 h-3.5 text-blue-600" />
        Quay lại Lý thuyết
      </button>
    </div>

    {activeExercisePrompt && (
      <div className="bg-orange-50 border border-orange-200 rounded-2xl px-4 py-2 flex flex-wrap items-center justify-between gap-3 min-w-0">
        <div className="text-xs text-orange-950 min-w-0 flex-1">
          <span className="font-bold mr-2">[{activeExercisePrompt.source_label}]</span>
          <span className="opacity-90">Đang mô phỏng theo đúng số liệu của bài tập đã chọn.</span>
        </div>
        <button
          type="button"
          onClick={onBackToExercises}
          className="shrink-0 inline-flex items-center gap-1 px-3 py-1 rounded-lg bg-white border border-orange-200 text-orange-700 hover:bg-orange-100 text-xs font-semibold"
        >
          <ArrowLeft className="w-3.5 h-3.5" />
          Quay lại đề bài
        </button>
      </div>
    )}

    <div className="bg-white border border-slate-200 rounded-2xl shadow-sm flex flex-col overflow-hidden min-h-[480px] lg:min-h-[620px]">
      <LabContainer
        lessonId={lesson.id}
        simType={lesson.sim_type}
        simConfig={lesson.sim_config}
        externalParams={externalLabParams}
        syncSeq={labSyncSeq}
        initialSavedSims={lesson.saved_simulations}
        onExpandLesson={onBackToTheory}
      />
    </div>
  </div>
);
