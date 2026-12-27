import React from "react";
import { Edit3, Eye, EyeOff, Search, Trash2 } from "lucide-react";
import type { AdminExamItemOut } from "../../types";
import { SUBJECT_LABELS } from "./constants";

interface AdminExamsTabProps {
  exams: AdminExamItemOut[];
  loading: boolean;
  busy: boolean;
  search: string;
  onSearchChange: (val: string) => void;
  onTogglePublish: (ex: AdminExamItemOut) => void;
  onEditExam: (ex: AdminExamItemOut) => void;
  onDeleteExam: (ex: AdminExamItemOut) => void;
}

export const AdminExamsTab: React.FC<AdminExamsTabProps> = ({
  exams,
  loading,
  busy,
  search,
  onSearchChange,
  onTogglePublish,
  onEditExam,
  onDeleteExam,
}) => (
  <div className="glass-card-3d rounded-3xl p-4 sm:p-6 space-y-4">
    <div className="relative max-w-md">
      <Search className="w-4 h-4 text-slate-400 absolute left-3 top-1/2 -translate-y-1/2" />
      <input
        type="text"
        value={search}
        onChange={(e) => onSearchChange(e.target.value)}
        placeholder="Tìm đề thi theo tên hoặc slug..."
        className="w-full pl-9 pr-3 py-2 rounded-xl border border-slate-200 bg-white text-xs sm:text-sm focus:outline-none focus:ring-2 focus:ring-indigo-200"
      />
    </div>

    <div className="space-y-2.5 max-h-[600px] overflow-y-auto pr-1">
      {exams.map((ex) => (
        <div
          key={ex.id}
          className="p-3.5 rounded-2xl bg-white/90 border border-slate-200 hover:border-indigo-300 flex flex-wrap items-center justify-between gap-3"
        >
          <div className="min-w-0 flex-1 space-y-0.5">
            <div className="flex items-center gap-2 flex-wrap">
              <span className="px-2 py-0.5 rounded-md bg-violet-50 text-violet-700 text-[10.5px] font-bold">
                {SUBJECT_LABELS[ex.subject_id] || ex.subject_id} · Lớp {ex.grade}
              </span>
              <span className="px-2 py-0.5 rounded-md bg-slate-100 text-slate-600 text-[10.5px] font-semibold">
                {ex.duration_minutes} phút · {ex.question_count} câu · {ex.attempt_count} lượt thi
              </span>
              <span
                className={`px-2 py-0.5 rounded-md text-[10.5px] font-bold ${
                  ex.is_published
                    ? "bg-emerald-50 text-emerald-700"
                    : "bg-slate-200 text-slate-600"
                }`}
              >
                {ex.is_published ? "Công khai" : "Đang ẩn"}
              </span>
            </div>
            <div className="font-bold text-sm text-slate-900">{ex.title}</div>
            {ex.description && (
              <div className="text-xs text-slate-500 truncate">{ex.description}</div>
            )}
          </div>
          <div className="flex items-center gap-1.5 shrink-0">
            <button
              type="button"
              disabled={busy}
              onClick={() => onTogglePublish(ex)}
              className="px-3 py-1.5 rounded-lg bg-slate-100 hover:bg-slate-200 text-slate-700 text-xs font-bold inline-flex items-center gap-1"
            >
              {ex.is_published ? <EyeOff className="w-3.5 h-3.5" /> : <Eye className="w-3.5 h-3.5" />}
              {ex.is_published ? "Ẩn" : "Hiện"}
            </button>
            <button
              type="button"
              disabled={busy}
              onClick={() => onEditExam(ex)}
              className="px-3 py-1.5 rounded-lg bg-indigo-50 hover:bg-indigo-100 text-indigo-700 text-xs font-bold inline-flex items-center gap-1"
            >
              <Edit3 className="w-3.5 h-3.5" />
              Sửa
            </button>
            <button
              type="button"
              disabled={busy}
              onClick={() => onDeleteExam(ex)}
              className="px-3 py-1.5 rounded-lg bg-rose-50 hover:bg-rose-100 text-rose-700 text-xs font-bold inline-flex items-center gap-1"
            >
              <Trash2 className="w-3.5 h-3.5" />
              Xóa
            </button>
          </div>
        </div>
      ))}
      {!loading && exams.length === 0 && (
        <div className="py-8 text-center text-slate-400 text-sm">
          Không tìm thấy đề thi nào.
        </div>
      )}
    </div>
  </div>
);
