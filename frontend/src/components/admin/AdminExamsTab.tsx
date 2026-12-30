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
  <div className="dp-card p-5 sm:p-6 space-y-5">
    <div className="relative max-w-md">
      <Search className="w-4 h-4 text-[#64708c] absolute left-3.5 top-1/2 -translate-y-1/2" />
      <input
        type="text"
        value={search}
        onChange={(e) => onSearchChange(e.target.value)}
        placeholder="Tìm đề thi theo tên hoặc slug..."
        className="dp-input !pl-10 text-xs sm:text-sm"
      />
    </div>

    <div className="space-y-2.5 max-h-[600px] overflow-y-auto pr-1">
      {exams.map((ex) => (
        <div
          key={ex.id}
          className="p-4 rounded-2xl bg-[#fafbff] border border-[#222f5c1a] hover:border-[#9da6ea] flex flex-wrap items-center justify-between gap-3 transition-colors"
        >
          <div className="min-w-0 flex-1 space-y-1">
            <div className="flex items-center gap-2 flex-wrap">
              <span className="px-2.5 py-0.5 rounded-full bg-[#efe8ff] text-[#5c32bd] text-[11px] font-bold">
                {SUBJECT_LABELS[ex.subject_id] || ex.subject_id} · Lớp {ex.grade}
              </span>
              <span className="px-2.5 py-0.5 rounded-full bg-white border border-[#222f5c1a] text-[#52607a] text-[11px] font-semibold">
                {ex.duration_minutes} phút · {ex.question_count} câu · {ex.attempt_count} lượt thi
              </span>
              <span
                className={`px-2.5 py-0.5 rounded-full text-[11px] font-bold ${
                  ex.is_published
                    ? "bg-[#dcf7f2] text-[#0f6d63]"
                    : "bg-[#eceefa] text-[#52607a]"
                }`}
              >
                {ex.is_published ? "Công khai" : "Đang ẩn"}
              </span>
            </div>
            <div className="font-bold text-sm text-[#182449]">{ex.title}</div>
            {ex.description && (
              <div className="text-xs text-[#52607a] truncate">{ex.description}</div>
            )}
          </div>
          <div className="flex items-center gap-1.5 shrink-0">
            <button
              type="button"
              disabled={busy}
              onClick={() => onTogglePublish(ex)}
              className="dp-btn-ghost text-xs py-1.5 px-3"
            >
              {ex.is_published ? <EyeOff size={13} /> : <Eye size={13} />}
              {ex.is_published ? "Ẩn" : "Hiện"}
            </button>
            <button
              type="button"
              disabled={busy}
              onClick={() => onEditExam(ex)}
              className="px-3 py-1.5 rounded-lg bg-[#eceeff] hover:bg-[#dfe3ff] text-[#3542c8] text-xs font-bold inline-flex items-center gap-1"
            >
              <Edit3 size={13} />
              Sửa
            </button>
            <button
              type="button"
              disabled={busy}
              onClick={() => onDeleteExam(ex)}
              className="px-3 py-1.5 rounded-lg bg-[#ffe8ec] hover:bg-[#ffd5dc] text-[#c23346] text-xs font-bold inline-flex items-center gap-1"
            >
              <Trash2 size={13} />
              Xóa
            </button>
          </div>
        </div>
      ))}
      {!loading && exams.length === 0 && (
        <div className="py-10 text-center text-[#75809c] text-sm">Không tìm thấy đề thi nào.</div>
      )}
    </div>
  </div>
);
