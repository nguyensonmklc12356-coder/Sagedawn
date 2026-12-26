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
  <div className="glass-card-3d rounded-3xl p-4 sm:p-6 space-y-4">
    <div className="flex flex-wrap items-center justify-between gap-3">
      <div className="flex flex-wrap items-center gap-2 flex-1 min-w-[240px]">
        <div className="relative flex-1 min-w-[200px]">
          <Search className="w-4 h-4 text-slate-400 absolute left-3 top-1/2 -translate-y-1/2" />
          <input
            type="text"
            value={search}
            onChange={(e) => onSearchChange(e.target.value)}
            placeholder="Tìm bài học, chương..."
            className="w-full pl-9 pr-3 py-2 rounded-xl border border-slate-200 bg-white text-xs sm:text-sm focus:outline-none focus:ring-2 focus:ring-indigo-200"
          />
        </div>
        <select
          value={subjectFilter}
          onChange={(e) => onSubjectFilterChange(e.target.value)}
          className="px-3 py-2 rounded-xl border border-slate-200 bg-white text-xs font-bold text-slate-700"
        >
          <option value="all">Mọi môn</option>
          <option value="math">Toán học</option>
          <option value="physics">Vật lý</option>
          <option value="chemistry">Hóa học</option>
        </select>
        <select
          value={gradeFilter}
          onChange={(e) => onGradeFilterChange(e.target.value)}
          className="px-3 py-2 rounded-xl border border-slate-200 bg-white text-xs font-bold text-slate-700"
        >
          <option value="all">Mọi lớp</option>
          <option value="10">Lớp 10</option>
          <option value="11">Lớp 11</option>
          <option value="12">Lớp 12</option>
        </select>
      </div>

      <button
        type="button"
        onClick={onCreateLesson}
        className="inline-flex items-center gap-1.5 px-4 py-2 rounded-xl bg-gradient-to-r from-indigo-600 to-blue-600 text-white text-xs sm:text-sm font-bold shadow-md hover:brightness-105"
      >
        <Plus className="w-4 h-4" />
        Thêm bài học
      </button>
    </div>

    <div className="space-y-2.5 max-h-[600px] overflow-y-auto pr-1">
      {lessons.map((ls) => (
        <div
          key={ls.id}
          className="p-3.5 rounded-2xl bg-white/90 border border-slate-200 hover:border-indigo-300 flex flex-wrap items-center justify-between gap-3"
        >
          <div className="min-w-0 flex-1 space-y-0.5">
            <div className="flex items-center gap-2 flex-wrap">
              <span className="px-2 py-0.5 rounded-md bg-indigo-50 text-indigo-700 text-[10.5px] font-bold">
                {SUBJECT_LABELS[ls.subject_id] || ls.subject_id} · Lớp {ls.grade}
              </span>
              <span className="px-2 py-0.5 rounded-md bg-slate-100 text-slate-600 text-[10.5px] font-semibold">
                {ls.book_series}
              </span>
              {ls.has_lab && (
                <span className="px-2 py-0.5 rounded-md bg-emerald-50 text-emerald-700 text-[10.5px] font-bold">
                  Lab: {ls.sim_type}
                </span>
              )}
            </div>
            <div className="font-bold text-sm text-slate-900">{ls.title}</div>
            <div className="text-xs text-slate-500 truncate">{ls.chapter}</div>
          </div>
          <div className="flex items-center gap-1.5 shrink-0">
            <button
              type="button"
              disabled={busy}
              onClick={() => onEditLesson(ls)}
              className="px-3 py-1.5 rounded-lg bg-indigo-50 hover:bg-indigo-100 text-indigo-700 text-xs font-bold inline-flex items-center gap-1"
            >
              <Edit3 className="w-3.5 h-3.5" />
              Sửa
            </button>
            <button
              type="button"
              disabled={busy}
              onClick={() => onDeleteLesson(ls)}
              className="px-3 py-1.5 rounded-lg bg-rose-50 hover:bg-rose-100 text-rose-700 text-xs font-bold inline-flex items-center gap-1"
            >
              <Trash2 className="w-3.5 h-3.5" />
              Xóa
            </button>
          </div>
        </div>
      ))}
      {!loading && lessons.length === 0 && (
        <div className="py-8 text-center text-slate-400 text-sm">
          Không có bài học nào khớp bộ lọc.
        </div>
      )}
    </div>
  </div>
);
