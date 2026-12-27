import React, { useState } from "react";
import { X } from "lucide-react";
import type {
  AdminExamItemOut,
  AdminExamUpdatePayload,
  AdminLessonCreatePayload,
  AdminLessonItemOut,
  BookSeries,
  ExamType,
  SubjectId,
} from "../../types";

interface LessonEditorModalProps {
  lesson: AdminLessonItemOut | null;
  busy: boolean;
  onClose: () => void;
  onSubmit: (editingLessonId: string | null, payload: AdminLessonCreatePayload) => Promise<boolean>;
}

export const LessonEditorModal: React.FC<LessonEditorModalProps> = ({
  lesson,
  busy,
  onClose,
  onSubmit,
}) => {
  const [subject, setSubject] = useState<SubjectId>((lesson?.subject_id as SubjectId) || "physics");
  const [grade, setGrade] = useState<10 | 11 | 12>((lesson?.grade as 10 | 11 | 12) || 11);
  const [book, setBook] = useState<BookSeries>((lesson?.book_series as BookSeries) || "ALL");
  const [chapter, setChapter] = useState(lesson?.chapter || "");
  const [title, setTitle] = useState(lesson?.title || "");
  const [summary, setSummary] = useState(lesson?.summary || "");
  const [simType, setSimType] = useState(lesson?.sim_type || "none");
  const [theory, setTheory] = useState(lesson?.theory_markdown || "");

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    const ok = await onSubmit(lesson?.id ?? null, {
      subject_id: subject,
      grade,
      book_series: book,
      chapter: chapter.trim(),
      title: title.trim(),
      summary: summary.trim(),
      sim_type: simType.trim() || "none",
      theory_markdown: theory,
    });
    if (ok) onClose();
  };

  return (
    <div className="fixed inset-0 z-50 bg-slate-900/60 backdrop-blur-xs flex items-center justify-center p-4 overflow-y-auto">
      <form
        onSubmit={handleSubmit}
        className="w-full max-w-xl rounded-3xl bg-white border border-indigo-100 shadow-2xl p-6 space-y-3.5 my-auto"
      >
        <div className="flex items-center justify-between">
          <h3 className="font-display font-extrabold text-lg text-slate-900">
            {lesson ? "Chỉnh sửa bài học" : "Thêm bài học mới"}
          </h3>
          <button type="button" onClick={onClose} className="p-1.5 rounded-full bg-slate-100">
            <X className="w-4 h-4" />
          </button>
        </div>
        <div className="grid grid-cols-3 gap-2.5">
          <select
            value={subject}
            onChange={(e) => setSubject(e.target.value as SubjectId)}
            className="px-3 py-2 rounded-xl border border-slate-200 text-xs font-bold"
          >
            <option value="math">Toán học</option>
            <option value="physics">Vật lý</option>
            <option value="chemistry">Hóa học</option>
          </select>
          <select
            value={grade}
            onChange={(e) => setGrade(Number(e.target.value) as 10 | 11 | 12)}
            className="px-3 py-2 rounded-xl border border-slate-200 text-xs font-bold"
          >
            <option value={10}>Lớp 10</option>
            <option value={11}>Lớp 11</option>
            <option value={12}>Lớp 12</option>
          </select>
          <select
            value={book}
            onChange={(e) => setBook(e.target.value as BookSeries)}
            className="px-3 py-2 rounded-xl border border-slate-200 text-xs font-bold"
          >
            <option value="ALL">Tất cả bộ sách</option>
            <option value="KNTT">KNTT</option>
            <option value="CTST">CTST</option>
            <option value="CD">Cánh Diều</option>
          </select>
        </div>
        <input
          type="text"
          required
          value={chapter}
          onChange={(e) => setChapter(e.target.value)}
          placeholder="Tên chương (VD: Chương I: Dao động)"
          className="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm"
        />
        <input
          type="text"
          required
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          placeholder="Tiêu đề bài học *"
          className="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm"
        />
        <input
          type="text"
          value={summary}
          onChange={(e) => setSummary(e.target.value)}
          placeholder="Tóm tắt ngắn"
          className="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm"
        />
        <input
          type="text"
          value={simType}
          onChange={(e) => setSimType(e.target.value)}
          placeholder="Loại Lab (none, geometry_3d, spring_pendulum...)"
          className="w-full px-3 py-2 rounded-xl border border-slate-200 text-xs font-mono"
        />
        <textarea
          rows={5}
          value={theory}
          onChange={(e) => setTheory(e.target.value)}
          placeholder="Nội dung lý thuyết (Markdown / LaTeX)..."
          className="w-full px-3 py-2 rounded-xl border border-slate-200 text-xs font-mono"
        />
        <div className="flex justify-end gap-2 pt-1">
          <button
            type="button"
            onClick={onClose}
            className="px-4 py-2 rounded-xl bg-slate-100 text-xs font-bold text-slate-700"
          >
            Hủy
          </button>
          <button
            type="submit"
            disabled={busy}
            className="px-5 py-2 rounded-xl bg-indigo-600 text-white text-xs font-bold shadow-md disabled:opacity-50"
          >
            {busy ? "Đang lưu..." : lesson ? "Cập nhật bài học" : "Tạo bài học"}
          </button>
        </div>
      </form>
    </div>
  );
};

interface ExamEditorModalProps {
  exam: AdminExamItemOut;
  busy: boolean;
  onClose: () => void;
  onSubmit: (examId: string, payload: AdminExamUpdatePayload) => Promise<boolean>;
}

export const ExamEditorModal: React.FC<ExamEditorModalProps> = ({
  exam,
  busy,
  onClose,
  onSubmit,
}) => {
  const [title, setTitle] = useState(exam.title);
  const [desc, setDesc] = useState(exam.description);
  const [subject, setSubject] = useState<SubjectId>((exam.subject_id as SubjectId) || "math");
  const [grade, setGrade] = useState<10 | 11 | 12>((exam.grade as 10 | 11 | 12) || 12);
  const [examType, setExamType] = useState<ExamType>((exam.exam_type as ExamType) || "thptqg");
  const [duration, setDuration] = useState(exam.duration_minutes);
  const [published, setPublished] = useState(exam.is_published);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    const ok = await onSubmit(exam.id, {
      title: title.trim(),
      description: desc.trim(),
      subject_id: subject,
      grade,
      exam_type: examType,
      duration_minutes: duration,
      is_published: published,
    });
    if (ok) onClose();
  };

  return (
    <div className="fixed inset-0 z-50 bg-slate-900/60 backdrop-blur-xs flex items-center justify-center p-4">
      <form
        onSubmit={handleSubmit}
        className="w-full max-w-md rounded-3xl bg-white border border-indigo-100 shadow-2xl p-6 space-y-3.5"
      >
        <div className="flex items-center justify-between">
          <h3 className="font-display font-extrabold text-lg text-slate-900">Chỉnh sửa đề thi</h3>
          <button type="button" onClick={onClose} className="p-1.5 rounded-full bg-slate-100">
            <X className="w-4 h-4" />
          </button>
        </div>
        <input
          type="text"
          required
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          placeholder="Tiêu đề đề thi"
          className="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm"
        />
        <textarea
          rows={3}
          value={desc}
          onChange={(e) => setDesc(e.target.value)}
          placeholder="Mô tả đề thi"
          className="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm"
        />
        <div className="grid grid-cols-3 gap-2">
          <select
            value={subject}
            onChange={(e) => setSubject(e.target.value as SubjectId)}
            className="px-2.5 py-2 rounded-xl border border-slate-200 text-xs font-bold"
          >
            <option value="math">Toán</option>
            <option value="physics">Lý</option>
            <option value="chemistry">Hóa</option>
          </select>
          <select
            value={grade}
            onChange={(e) => setGrade(Number(e.target.value) as 10 | 11 | 12)}
            className="px-2.5 py-2 rounded-xl border border-slate-200 text-xs font-bold"
          >
            <option value={10}>Lớp 10</option>
            <option value={11}>Lớp 11</option>
            <option value={12}>Lớp 12</option>
          </select>
          <select
            value={examType}
            onChange={(e) => setExamType(e.target.value as ExamType)}
            className="px-2.5 py-2 rounded-xl border border-slate-200 text-xs font-bold"
          >
            <option value="15m">15 phút</option>
            <option value="midterm">Giữa kỳ</option>
            <option value="final">Cuối kỳ</option>
            <option value="thptqg">THPTQG</option>
          </select>
        </div>
        <div className="flex items-center justify-between gap-3">
          <label className="flex items-center gap-2 text-xs font-bold text-slate-700">
            Thời gian (phút):
            <input
              type="number"
              min={5}
              max={240}
              value={duration}
              onChange={(e) => setDuration(Number(e.target.value))}
              className="w-20 px-2.5 py-1.5 rounded-lg border border-slate-200 text-xs"
            />
          </label>
          <label className="inline-flex items-center gap-2 text-xs font-bold text-slate-700 cursor-pointer">
            <input
              type="checkbox"
              checked={published}
              onChange={(e) => setPublished(e.target.checked)}
            />
            Công khai
          </label>
        </div>
        <div className="flex justify-end gap-2 pt-2">
          <button
            type="button"
            onClick={onClose}
            className="px-4 py-2 rounded-xl bg-slate-100 text-xs font-bold text-slate-700"
          >
            Hủy
          </button>
          <button
            type="submit"
            disabled={busy}
            className="px-5 py-2 rounded-xl bg-indigo-600 text-white text-xs font-bold shadow-md disabled:opacity-50"
          >
            {busy ? "Đang lưu..." : "Lưu đề thi"}
          </button>
        </div>
      </form>
    </div>
  );
};
