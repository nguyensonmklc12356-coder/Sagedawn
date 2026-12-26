import React, { useState } from "react";
import { ShieldAlert, X } from "lucide-react";
import { createLesson } from "../api/client";
import { useAuth } from "../context/AuthContext";
import { BookSeries, LessonListItem, SimType, SubjectId } from "../types";
import { ModalFrame } from "./ModalFrame";

interface AddLessonModalProps {
  defaultSubject: SubjectId;
  onClose: () => void;
  onCreated: (lesson: LessonListItem) => void;
}

export const AddLessonModal: React.FC<AddLessonModalProps> = ({
  defaultSubject,
  onClose,
  onCreated,
}) => {
  const { user } = useAuth();
  const [subjectId, setSubjectId] = useState<SubjectId>(defaultSubject);
  const [grade, setGrade] = useState<number>(11);
  const [bookSeries, setBookSeries] = useState<BookSeries>("ALL");
  const [chapter, setChapter] = useState("Chương bổ sung");
  const [title, setTitle] = useState("");
  const [summary, setSummary] = useState("");
  const [simType, setSimType] = useState<SimType>("none");
  const [theoryMarkdown, setTheoryMarkdown] = useState("");
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState<string | null>(null);

  if (!user || user.role !== "admin") {
    return (
      <ModalFrame
        isOpen={true}
        onClose={onClose}
        ariaLabelledBy="add-lesson-denied-title"
        backdropClassName="fixed inset-0 z-50 bg-slate-900/40 backdrop-blur-xs flex items-center justify-center p-4"
        panelClassName="bg-white border border-slate-200 rounded-2xl w-full max-w-md shadow-xl p-6 space-y-4 text-center"
      >
        <div className="w-12 h-12 mx-auto rounded-2xl bg-rose-100 text-rose-600 flex items-center justify-center">
          <ShieldAlert className="w-6 h-6" />
        </div>
        <h3 id="add-lesson-denied-title" className="font-display text-lg font-bold text-slate-900">
          Chỉ dành cho Quản trị viên
        </h3>
        <p className="text-sm text-slate-600">
          Bạn cần quyền Quản trị viên để thêm bài học mới vào hệ thống.
        </p>
        <button
          type="button"
          onClick={onClose}
          className="px-4 py-2 rounded-xl bg-slate-100 hover:bg-slate-200 text-sm font-semibold text-slate-700"
        >
          Đóng
        </button>
      </ModalFrame>
    );
  }

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (user.role !== "admin") {
      setError("Chỉ Quản trị viên mới có quyền thêm bài học.");
      return;
    }
    if (!title.trim()) {
      setError("Vui lòng nhập tên bài học.");
      return;
    }
    setSubmitting(true);
    setError(null);
    try {
      const created = await createLesson({
        subject_id: subjectId,
        grade,
        book_series: bookSeries,
        chapter: chapter.trim() || "Chương bổ sung",
        title: title.trim(),
        summary: summary.trim(),
        sim_type: simType,
        theory_markdown: theoryMarkdown.trim(),
      });
      onCreated(created);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Không thể tạo bài học mới.");
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <ModalFrame
      isOpen={true}
      onClose={onClose}
      closeOnBackdrop={false}
      ariaLabelledBy="add-lesson-modal-title"
      backdropClassName="fixed inset-0 z-50 bg-slate-900/40 backdrop-blur-xs flex items-center justify-center p-4"
      panelClassName="bg-white border border-slate-200 rounded-2xl w-full max-w-xl shadow-xl overflow-hidden"
    >
      <div className="flex items-center justify-between px-6 py-4 border-b border-slate-200">
        <h3 id="add-lesson-modal-title" className="font-display text-lg font-bold text-slate-900">Thêm bài học mới</h3>
        <button
          type="button"
          onClick={onClose}
          aria-label="Đóng"
          className="p-1.5 rounded-lg text-slate-500 hover:bg-slate-100"
        >
          <X className="w-5 h-5" />
        </button>
      </div>

        <form onSubmit={handleSubmit} className="p-4 sm:p-6 space-y-4 max-h-[80vh] overflow-y-auto">
          {error && (
            <div className="p-3 rounded-xl bg-red-50 border border-red-200 text-red-700 text-sm">
              {error}
            </div>
          )}

          <div className="grid grid-cols-1 sm:grid-cols-3 gap-3">
            <div>
              <label className="block text-xs font-semibold text-slate-600 mb-1">Môn học</label>
              <select
                value={subjectId}
                onChange={(e) => setSubjectId(e.target.value as SubjectId)}
                className="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm bg-white"
              >
                <option value="math">Toán học</option>
                <option value="physics">Vật lý</option>
                <option value="chemistry">Hóa học</option>
              </select>
            </div>
            <div>
              <label className="block text-xs font-semibold text-slate-600 mb-1">Khối lớp</label>
              <select
                value={grade}
                onChange={(e) => setGrade(Number(e.target.value))}
                className="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm bg-white"
              >
                <option value={10}>Lớp 10</option>
                <option value={11}>Lớp 11</option>
                <option value={12}>Lớp 12</option>
              </select>
            </div>
            <div>
              <label className="block text-xs font-semibold text-slate-600 mb-1">Chương trình</label>
              <select
                value={bookSeries}
                onChange={(e) => setBookSeries(e.target.value as BookSeries)}
                className="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm bg-white"
              >
                <option value="ALL">Chuẩn GDPT 2018</option>
              </select>
            </div>
          </div>

          <div>
            <label className="block text-xs font-semibold text-slate-600 mb-1">Tên chương</label>
            <input
              type="text"
              value={chapter}
              onChange={(e) => setChapter(e.target.value)}
              className="w-full px-3.5 py-2 rounded-xl border border-slate-200 text-sm"
            />
          </div>

          <div>
            <label className="block text-xs font-semibold text-slate-600 mb-1">Tiêu đề bài học *</label>
            <input
              type="text"
              required
              value={title}
              onChange={(e) => setTitle(e.target.value)}
              placeholder="VD: Góc giữa đường thẳng và mặt phẳng"
              className="w-full px-3.5 py-2 rounded-xl border border-slate-200 text-sm"
            />
          </div>

          <div>
            <label className="block text-xs font-semibold text-slate-600 mb-1">Mô tả ngắn</label>
            <input
              type="text"
              value={summary}
              onChange={(e) => setSummary(e.target.value)}
              placeholder="Tóm tắt mục tiêu bài học..."
              className="w-full px-3.5 py-2 rounded-xl border border-slate-200 text-sm"
            />
          </div>

          <div>
            <label className="block text-xs font-semibold text-slate-600 mb-1">Gắn Phòng Lab mô phỏng (tùy chọn)</label>
            <select
              value={simType}
              onChange={(e) => setSimType(e.target.value as SimType)}
              className="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm bg-white"
            >
              <option value="none">Chưa gắn phòng Lab (Chỉ lý thuyết &amp; tài liệu)</option>
              <option value="geometry_3d">Toán 11: Hình học không gian 3D</option>
              <option value="cubic_func">Toán 12: Khảo sát hàm bậc ba</option>
              <option value="spring_pendulum">Vật lý 11: Dao động điều hòa &amp; Cộng hưởng</option>
              <option value="wave_interference">Vật lý 11: Sóng cơ, Giao thoa &amp; Sóng dừng</option>
              <option value="em_wave">Vật lý 11: Sóng điện từ 3D (E ⊥ B ⊥ v) &amp; Thang sóng</option>
              <option value="sound_frequency">Vật lý 11: Thực hành Đo tần số sóng âm (Dao động kí)</option>
              <option value="sound_speed">Vật lý 11: Thực hành Đo tốc độ truyền âm (Ống cộng hưởng)</option>
              <option value="electric_field">Vật lý 11: Điện trường, Lực Coulomb &amp; Tụ điện</option>
              <option value="dc_circuit">Vật lý 11: Dòng điện, Định luật Ôm &amp; Nguồn điện</option>
              <option value="projectile_drag">Vật lý 10: Ném xiên có lực cản</option>
              <option value="acid_base_titration">Hóa học 11: Chuẩn độ Acid – Base</option>
            </select>
          </div>

          <div>
            <label className="block text-xs font-semibold text-slate-600 mb-1">
              Lý thuyết trọng tâm (Hỗ trợ Markdown + công thức KaTeX $...$)
            </label>
            <textarea
              rows={4}
              value={theoryMarkdown}
              onChange={(e) => setTheoryMarkdown(e.target.value)}
              placeholder="### Công thức chính&#10;$$E = mc^2$$"
              className="w-full px-3.5 py-2 rounded-xl border border-slate-200 text-sm font-mono"
            />
          </div>

          <div className="flex justify-end gap-2 pt-2">
            <button
              type="button"
              onClick={onClose}
              className="px-4 py-2 rounded-xl border border-slate-200 text-sm font-semibold text-slate-700 hover:bg-slate-50"
            >
              Hủy
            </button>
            <button
              type="submit"
              disabled={submitting}
              className="px-5 py-2 rounded-xl bg-blue-600 hover:bg-blue-700 text-white text-sm font-semibold disabled:opacity-50"
            >
              {submitting ? "Đang lưu..." : "Tạo bài học"}
            </button>
          </div>
        </form>
    </ModalFrame>
  );
};

