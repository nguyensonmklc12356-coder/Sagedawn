import React from "react";
import { Edit3, Plus, Search, Trash2 } from "lucide-react";
import type { AdminLessonItemOut } from "../../types";
import { SUBJECT_LABELS } from "./constants";

interface AdminLessonsTabProps {
  lessons: AdminLessonItemOut[];
  loading: boolean;
  busy: boolean;
  search: string;
  subjectFilter: string;
  gradeFilter: string;
  onSearchChange: (val: string) => void;
  onSubjectFilterChange: (val: string) => void;
  onGradeFilterChange: (val: string) => void;
  onCreateLesson: () => void;
  onEditLesson: (ls: AdminLessonItemOut) => void;
  onDeleteLesson: (ls: AdminLessonItemOut) => void;
}

export const AdminLessonsTab: React.FC<AdminLessonsTabProps> = ({
  lessons,
  loading,
  busy,
  search,
  subjectFilter,
  gradeFilter,
  onSearchChange,
  onSubjectFilterChange,
  onGradeFilterChange,
  onCreateLesson,
  onEditLesson,
  onDeleteLesson,
}) => (
  <div className="dp-card p-5 sm:p-6 space-y-5">
    <div className="flex flex-wrap items-center justify-between gap-3">
      <div className="flex flex-wrap items-center gap-2.5 flex-1 min-w-[240px]">
        <div className="relative flex-1 min-w-[200px]">
          <Search className="w-4 h-4 text-[#64708c] absolute left-3.5 top-1/2 -translate-y-1/2" />
          <input
            type="text"
            value={search}
            onChange={(e) => onSearchChange(e.target.value)}
            placeholder="Tìm bài học, chương..."
            className="dp-input !pl-10 text-xs sm:text-sm"
          />
        </div>
        <select
          value={subjectFilter}
          onChange={(e) => onSubjectFilterChange(e.target.value)}
          className="dp-select !w-auto text-xs font-semibold"
        >
          <option value="all">Mọi môn</option>
          <option value="math">Toán học</option>
          <option value="physics">Vật lí</option>
          <option value="chemistry">Hóa học</option>
        </select>
        <select
          value={gradeFilter}
          onChange={(e) => onGradeFilterChange(e.target.value)}
          className="dp-select !w-auto text-xs font-semibold"
        >
          <option value="all">Mọi lớp</option>
          <option value="10">Lớp 10</option>
          <option value="11">Lớp 11</option>
          <option value="12">Lớp 12</option>
        </select>
      </div>

      <button type="button" onClick={onCreateLesson} className="dp-btn-primary text-xs sm:text-sm">
        <Plus size={15} />
        Thêm bài học
      </button>
    </div>

    <div className="space-y-2.5 max-h-[600px] overflow-y-auto pr-1">
      {lessons.map((ls) => (
        <div
          key={ls.id}
          className="p-4 rounded-2xl bg-[#fafbff] border border-[#222f5c1a] hover:border-[#9da6ea] flex flex-wrap items-center justify-between gap-3 transition-colors"
        >
          <div className="min-w-0 flex-1 space-y-1">
            <div className="flex items-center gap-2 flex-wrap">
              <span className="px-2.5 py-0.5 rounded-full bg-[#eceeff] text-[#3542c8] text-[11px] font-bold">
                {SUBJECT_LABELS[ls.subject_id] || ls.subject_id} · Lớp {ls.grade}
              </span>
              <span className="px-2 py-0.5 rounded-full bg-white border border-[#222f5c1a] text-[#52607a] text-[11px] font-semibold">
                {ls.book_series}
              </span>
              {ls.has_lab && (
                <span className="px-2.5 py-0.5 rounded-full bg-[#dcf7f2] text-[#0f6d63] text-[11px] font-bold">
                  Lab: {ls.sim_type}
                </span>
              )}
            </div>
            <div className="font-bold text-sm text-[#182449]">{ls.title}</div>
            <div className="text-xs text-[#52607a] truncate">{ls.chapter}</div>
          </div>
          <div className="flex items-center gap-1.5 shrink-0">
            <button
              type="button"
              disabled={busy}
              onClick={() => onEditLesson(ls)}
              className="px-3 py-1.5 rounded-lg bg-[#eceeff] hover:bg-[#dfe3ff] text-[#3542c8] text-xs font-bold inline-flex items-center gap-1"
            >
              <Edit3 size={13} />
              Sửa
            </button>
            <button
              type="button"
              disabled={busy}
              onClick={() => onDeleteLesson(ls)}
              className="px-3 py-1.5 rounded-lg bg-[#ffe8ec] hover:bg-[#ffd5dc] text-[#c23346] text-xs font-bold inline-flex items-center gap-1"
            >
              <Trash2 size={13} />
              Xóa
            </button>
          </div>
        </div>
      ))}
      {!loading && lessons.length === 0 && (
        <div className="py-10 text-center text-[#75809c] text-sm">
          Không có bài học nào khớp bộ lọc.
        </div>
      )}
    </div>
  </div>
);
