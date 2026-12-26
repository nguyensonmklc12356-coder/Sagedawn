import React, { useMemo, useState } from "react";
import {
  ArrowLeft,
  ArrowRight,
  Bookmark,
  BookOpen,
  ExternalLink,
  FileText,
  FlaskConical,
  FolderHeart,
  GraduationCap,
  Link2,
  Plus,
  RefreshCw,
  Search,
  Sparkles,
  Trash2,
} from "lucide-react";
import {
  fetchCommunityResourceDetail,
  resolveMediaUrl,
  toggleSaveCommunityResource,
} from "../api/client";
import { safeHref } from "../utils/safeUrl";
import {
  CommunityResourceSummaryOut,
  DashboardOut,
  ExamMode,
  LessonResource,
  SavedSimulation,
  SimType,
  SubjectId,
} from "../types";

type LibraryTab = "all" | "exams" | "bookmarks" | "personal" | "simulations";

interface MyLibraryViewProps {
  dashboard: DashboardOut | null;
  loading?: boolean;
  onRefresh: () => Promise<void> | void;
  onBack: () => void;
  onOpenExamHub: () => void;
  onOpenExam: (slug: string, mode?: ExamMode) => void;
  onOpenCommunity: () => void;
  onOpenBuilder: () => void;
  onOpenLesson: (lessonId: string) => void;
  onOpenSimulation: (simType: SimType, params?: Record<string, unknown> | null) => void;
}

const SUBJECT_BADGE: Record<SubjectId, { label: string; cls: string }> = {
  math: { label: "Toán học", cls: "bg-indigo-50 text-indigo-700 border-indigo-200" },
  physics: { label: "Vật lí", cls: "bg-sky-50 text-sky-700 border-sky-200" },
  chemistry: { label: "Hóa học", cls: "bg-emerald-50 text-emerald-700 border-emerald-200" },
};

const RESOURCE_KIND_LABEL: Record<string, string> = {
  exam: "Đề thi",
  document: "Tài liệu / Sổ tay",
  lab_preset: "Kịch bản Lab",
};

function formatDate(iso: string | null | undefined): string {
  if (!iso) return "";
  try {
    return new Date(iso).toLocaleDateString("vi-VN", {
      day: "2-digit",
      month: "2-digit",
      year: "numeric",
    });
  } catch {
    return "";
  }
}

export const MyLibraryView: React.FC<MyLibraryViewProps> = ({
  dashboard,
  loading = false,
  onRefresh,
  onBack,
  onOpenExamHub,
  onOpenExam,
  onOpenCommunity,
  onOpenBuilder,
  onOpenLesson,
  onOpenSimulation,
}) => {
  const [activeTab, setActiveTab] = useState<LibraryTab>("all");
  const [query, setQuery] = useState("");
  const [removingBookmarkId, setRemovingBookmarkId] = useState<string | null>(null);
  const [refreshing, setRefreshing] = useState(false);

  const q = query.trim().toLowerCase();

  const examAttempts = useMemo(() => {
    const list = dashboard?.recent_exam_attempts ?? [];
    if (!q) return list;
    return list.filter(
      (item) =>
        item.exam_title.toLowerCase().includes(q) ||
        SUBJECT_BADGE[item.subject_id]?.label.toLowerCase().includes(q)
    );
  }, [dashboard?.recent_exam_attempts, q]);

  const bookmarks = useMemo(() => {
    const list = dashboard?.bookmarks ?? [];
    if (!q) return list;
    return list.filter(
      (item) =>
        item.title.toLowerCase().includes(q) ||
        item.description.toLowerCase().includes(q) ||
        (item.chapter || "").toLowerCase().includes(q)
    );
  }, [dashboard?.bookmarks, q]);

  const personalResources = useMemo(() => {
    const list = dashboard?.personal_resources ?? [];
    if (!q) return list;
    return list.filter(
      (item) =>
        item.title.toLowerCase().includes(q) ||
        item.content.toLowerCase().includes(q) ||
        (item.file_name || "").toLowerCase().includes(q)
    );
  }, [dashboard?.personal_resources, q]);

  const savedSimulations = useMemo(() => {
    const list = dashboard?.saved_simulations ?? [];
    if (!q) return list;
    return list.filter(
      (item) =>
        item.title.toLowerCase().includes(q) ||
        item.description.toLowerCase().includes(q) ||
        item.sim_type.toLowerCase().includes(q)
    );
  }, [dashboard?.saved_simulations, q]);

  const totalCount =
    (dashboard?.recent_exam_attempts?.length ?? 0) +
    (dashboard?.bookmarks?.length ?? 0) +
    (dashboard?.personal_resources?.length ?? 0) +
    (dashboard?.saved_simulations?.length ?? 0);

  const handleRefresh = async () => {
    setRefreshing(true);
    try {
      await onRefresh();
    } finally {
      setRefreshing(false);
    }
  };

  const handleRemoveBookmark = async (item: CommunityResourceSummaryOut) => {
    setRemovingBookmarkId(item.id);
    try {
      await toggleSaveCommunityResource(item.id);
      await onRefresh();
    } catch {
      // keep silent; dashboard refresh will reflect true state
    } finally {
      setRemovingBookmarkId(null);
    }
  };

  const handleOpenBookmark = async (item: CommunityResourceSummaryOut) => {
    if (item.resource_kind === "exam" && item.linked_exam_slug) {
      onOpenExam(item.linked_exam_slug, "timed_mock");
      return;
    }
    try {
      const detail = await fetchCommunityResourceDetail(item.id);
      if (item.resource_kind === "lab_preset" && detail.linked_simulation_sim_type) {
        onOpenSimulation(
          detail.linked_simulation_sim_type as SimType,
          detail.linked_simulation_params ?? null
        );
        return;
      }
      if (detail.attachment_url) {
        const safeUrl = resolveMediaUrl(detail.attachment_url);
        if (safeUrl) {
          window.open(safeUrl, "_blank", "noopener,noreferrer");
          return;
        }
      }
    } catch {
      // fall through to community marketplace
    }
    onOpenCommunity();
  };

  const handleOpenPersonalResource = (res: LessonResource) => {
    if (res.resource_type === "file" && res.file_url) {
      const safeUrl = resolveMediaUrl(res.file_url);
      if (safeUrl) {
        window.open(safeUrl, "_blank", "noopener,noreferrer");
      }
      return;
    }
    if (res.resource_type === "link" && res.content) {
      const safeUrl = safeHref(res.content);
      if (safeUrl) {
        window.open(safeUrl, "_blank", "noopener,noreferrer");
      }
      return;
    }
    onOpenLesson(res.lesson_id);
  };

  const showSection = (tab: Exclude<LibraryTab, "all">) =>
    activeTab === "all" || activeTab === tab;

  return (
    <div className="max-w-[1280px] mx-auto px-3 sm:px-7 py-5 sm:py-6 space-y-6 min-w-0">
      {/* Header Card */}
      <div className="glass-card-3d rounded-3xl p-4 sm:p-7 flex flex-col lg:flex-row lg:items-center justify-between gap-4 relative overflow-hidden min-w-0">
        <div
          className="pointer-events-none absolute -top-16 -right-12 w-56 h-56 rounded-full opacity-40"
          style={{ background: "radial-gradient(circle, rgba(99,102,241,0.28) 0%, transparent 70%)" }}
        />
        <div className="space-y-2 relative z-10">
          <div className="flex items-center gap-2.5">
            <button
              type="button"
              onClick={onBack}
              className="pill-3d-glass inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl text-xs font-bold text-slate-700"
            >
              <ArrowLeft className="w-3.5 h-3.5" />
              Trang chủ
            </button>
            <span className="inline-flex items-center gap-1 px-2.5 py-1 rounded-full bg-indigo-50/90 border border-indigo-200 text-[11px] font-bold text-indigo-700 shadow-2xs">
              <FolderHeart className="w-3.5 h-3.5" />
              {totalCount} mục cá nhân
            </span>
          </div>
          <h1 className="font-display font-extrabold text-2xl sm:text-3xl text-slate-900 tracking-tight">
            Thư viện của tôi
          </h1>
          <p className="text-sm text-slate-600 max-w-2xl">
            Nơi lưu trữ riêng biệt các đề thi thử gần đây, học liệu bạn đã đánh dấu từ Chợ học liệu, ghi chú bài học và kịch bản phòng Lab 2D/3D của riêng bạn.
          </p>
        </div>

        <div className="flex flex-wrap items-center gap-2.5 relative z-10">
          <button
            type="button"
            onClick={() => void handleRefresh()}
            disabled={refreshing || loading}
            className="pill-3d-glass inline-flex items-center gap-1.5 px-3.5 py-2.5 rounded-xl text-xs font-bold text-slate-700 disabled:opacity-60"
          >
            <RefreshCw className={`w-3.5 h-3.5 ${refreshing || loading ? "animate-spin" : ""}`} />
            Làm mới
          </button>
          <button
            type="button"
            onClick={onOpenCommunity}
            className="pill-3d-glass inline-flex items-center gap-1.5 px-3.5 py-2.5 rounded-xl text-xs font-bold text-indigo-700"
          >
            <Bookmark className="w-3.5 h-3.5" />
            Khám phá Chợ học liệu
          </button>
          <button
            type="button"
            onClick={onOpenBuilder}
            className="btn-3d-primary inline-flex items-center gap-1.5 px-4 py-2.5 rounded-xl bg-gradient-to-r from-[#5B4CE6] via-[#4F6AF5] to-[#38BDF8] text-white text-xs font-bold"
          >
            <Plus className="w-3.5 h-3.5" />
            Tạo đề / Đăng tài liệu
          </button>
        </div>
      </div>

      {/* Filter Tabs & Search */}
      <div className="flex flex-col md:flex-row md:items-center justify-between gap-3">
        <div className="flex flex-wrap gap-2">
          {(
            [
              { id: "all", label: `Tất cả (${totalCount})` },
              { id: "exams", label: `Đề thi (${dashboard?.recent_exam_attempts?.length ?? 0})` },
              { id: "bookmarks", label: `Đã lưu (${dashboard?.bookmarks?.length ?? 0})` },
              { id: "personal", label: `Ghi chú & File (${dashboard?.personal_resources?.length ?? 0})` },
              { id: "simulations", label: `Lab đã lưu (${dashboard?.saved_simulations?.length ?? 0})` },
            ] as Array<{ id: LibraryTab; label: string }>
          ).map((tab) => (
            <button
              key={tab.id}
              type="button"
              onClick={() => setActiveTab(tab.id)}
              className={`px-3.5 py-2 rounded-xl text-xs font-bold ${
                activeTab === tab.id
                  ? "btn-3d-primary bg-gradient-to-r from-[#5B4CE6] to-[#2563EB] text-white"
                  : "pill-3d-glass text-slate-700"
              }`}
            >
              {tab.label}
            </button>
          ))}
        </div>

        <div className="relative w-full md:w-72">
          <Search className="w-4 h-4 text-indigo-500 absolute left-3 top-1/2 -translate-y-1/2 pointer-events-none z-10" />
          <input
            type="text"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Tìm trong thư viện của bạn..."
            className="search-3d-glass w-full pl-9 pr-3 py-2 rounded-xl text-xs font-medium text-slate-800 placeholder:text-slate-400 focus:outline-none"
          />
        </div>
      </div>

      {/* Section 1: Recent Exam Attempts */}
      {showSection("exams") && (
        <section className="surface-3d-glass rounded-3xl p-4 sm:p-5 space-y-4 min-w-0">
          <div className="flex flex-wrap items-center justify-between gap-2">
            <div className="flex items-center gap-2">
              <GraduationCap className="w-5 h-5 text-indigo-600" />
              <h2 className="font-display font-bold text-lg text-slate-900">
                Đề thi thử gần đây ({examAttempts.length})
              </h2>
            </div>
            <button
              type="button"
              onClick={onOpenExamHub}
              className="text-xs font-bold text-indigo-600 hover:text-indigo-700 inline-flex items-center gap-1"
            >
              Vào kho đề thi <ArrowRight className="w-3.5 h-3.5" />
            </button>
          </div>

          {examAttempts.length === 0 ? (
            <div className="rounded-2xl bg-white/70 border border-dashed border-slate-300 p-6 text-center text-sm text-slate-500">
              Bạn chưa làm đề thi thử nào{q ? " khớp từ khóa" : ""}. Hãy thử sức ở mục{" "}
              <button type="button" onClick={onOpenExamHub} className="font-bold text-indigo-600 underline">
                Luyện đề / Thi thử
              </button>
              !
            </div>
          ) : (
            <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-3.5">
              {examAttempts.map((att) => {
                const subj = SUBJECT_BADGE[att.subject_id] || SUBJECT_BADGE.physics;
                return (
                  <div
                    key={att.attempt_id}
                    className="course-card-3d rounded-2xl p-4 flex flex-col justify-between gap-3 min-w-0 break-words"
                  >
                    <div className="space-y-2">
                      <div className="flex items-center justify-between gap-2">
                        <span className={`px-2 py-0.5 rounded-md border text-[11px] font-bold ${subj.cls}`}>
                          {subj.label} · Lớp {att.grade}
                        </span>
                        <span className="text-[11px] font-semibold text-slate-500">
                          {formatDate(att.submitted_at || att.started_at)}
                        </span>
                      </div>
                      <h3 className="font-bold text-sm text-slate-900 line-clamp-2">{att.exam_title}</h3>
                      <div className="text-xs font-semibold text-slate-600">
                        {att.status === "submitted" && att.score !== null ? (
                          <span className="text-emerald-700 font-bold">
                            Điểm: {att.score.toFixed(2)}/{att.max_score}
                          </span>
                        ) : (
                          <span className="text-amber-600 font-bold">Đang làm dở</span>
                        )}
                      </div>
                    </div>
                    <button
                      type="button"
                      onClick={() => onOpenExam(att.exam_slug, att.mode)}
                      className="w-full py-2 rounded-xl bg-indigo-50 hover:bg-indigo-100 text-indigo-700 text-xs font-bold transition-colors"
                    >
                      {att.status === "submitted" ? "Làm lại đề này" : "Tiếp tục làm bài"}
                    </button>
                  </div>
                );
              })}
            </div>
          )}
        </section>
      )}

      {/* Section 2: Bookmarked Community Resources */}
      {showSection("bookmarks") && (
        <section className="surface-3d-glass rounded-3xl p-4 sm:p-5 space-y-4 min-w-0">
          <div className="flex flex-wrap items-center justify-between gap-2">
            <div className="flex items-center gap-2">
              <Bookmark className="w-5 h-5 text-blue-600" />
              <h2 className="font-display font-bold text-lg text-slate-900">
                Học liệu cộng đồng đã lưu ({bookmarks.length})
              </h2>
            </div>
            <button
              type="button"
              onClick={onOpenCommunity}
              className="text-xs font-bold text-indigo-600 hover:text-indigo-700 inline-flex items-center gap-1"
            >
              Mở Chợ học liệu <ArrowRight className="w-3.5 h-3.5" />
            </button>
          </div>

          {bookmarks.length === 0 ? (
            <div className="rounded-2xl bg-white/70 border border-dashed border-slate-300 p-6 text-center text-sm text-slate-500">
              Chưa có học liệu nào được đánh dấu. Bấm nút <strong>Lưu</strong> trên đề thi hoặc tài liệu ở Chợ học liệu để ghim tại đây.
            </div>
          ) : (
            <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-3.5">
              {bookmarks.map((item) => {
                const subj = SUBJECT_BADGE[item.subject_id] || SUBJECT_BADGE.physics;
                return (
                  <div
                    key={item.id}
                    className="course-card-3d rounded-2xl p-4 flex flex-col justify-between gap-3 min-w-0 break-words"
                  >
                    <div className="space-y-2">
                      <div className="flex items-center justify-between gap-2">
                        <span className={`px-2 py-0.5 rounded-md border text-[11px] font-bold ${subj.cls}`}>
                          {subj.label} · Lớp {item.grade}
                        </span>
                        <span className="px-2 py-0.5 rounded-md bg-slate-100 text-[11px] font-semibold text-slate-600">
                          {RESOURCE_KIND_LABEL[item.resource_kind] || item.resource_kind}
                        </span>
                      </div>
                      <h3 className="font-bold text-sm text-slate-900 line-clamp-2">{item.title}</h3>
                      {item.description && (
                        <p className="text-xs text-slate-600 line-clamp-2">{item.description}</p>
                      )}
                    </div>
                    <div className="flex items-center gap-2">
                      <button
                        type="button"
                        onClick={() => void handleOpenBookmark(item)}
                        className="flex-1 py-2 rounded-xl bg-blue-50 hover:bg-blue-100 text-blue-700 text-xs font-bold transition-colors"
                      >
                        Mở học liệu
                      </button>
                      <button
                        type="button"
                        onClick={() => void handleRemoveBookmark(item)}
                        disabled={removingBookmarkId === item.id}
                        title="Bỏ lưu"
                        className="p-2 rounded-xl bg-slate-100 hover:bg-rose-50 text-slate-500 hover:text-rose-600 transition-colors disabled:opacity-50"
                      >
                        <Trash2 className="w-3.5 h-3.5" />
                      </button>
                    </div>
                  </div>
                );
              })}
            </div>
          )}
        </section>
      )}

      {/* Section 3: Personal Lesson Notes, Links & Files */}
      {showSection("personal") && (
        <section className="surface-3d-glass rounded-3xl p-4 sm:p-5 space-y-4 min-w-0">
          <div className="flex items-center gap-2">
            <FileText className="w-5 h-5 text-emerald-600" />
            <h2 className="font-display font-bold text-lg text-slate-900">
              Ghi chú &amp; File cá nhân trong bài học ({personalResources.length})
            </h2>
          </div>

          {personalResources.length === 0 ? (
            <div className="rounded-2xl bg-white/70 border border-dashed border-slate-300 p-6 text-center text-sm text-slate-500">
              Bạn chưa thêm ghi chú, liên kết hoặc file tài liệu nào trong các bài học Lý thuyết.
            </div>
          ) : (
            <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-3.5">
              {personalResources.map((res: LessonResource) => (
                <div
                  key={res.id}
                  className="course-card-3d rounded-2xl p-4 flex flex-col justify-between gap-3 min-w-0 break-words"
                >
                  <div className="space-y-1.5">
                    <div className="flex items-center justify-between gap-2 text-[11px] font-bold text-slate-500">
                      <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded-md bg-emerald-50 text-emerald-700 border border-emerald-200">
                        {res.resource_type === "link" ? (
                          <Link2 className="w-3 h-3" />
                        ) : res.resource_type === "file" ? (
                          <ExternalLink className="w-3 h-3" />
                        ) : (
                          <BookOpen className="w-3 h-3" />
                        )}
                        {res.resource_type === "link"
                          ? "Liên kết"
                          : res.resource_type === "file"
                          ? "Tệp đính kèm"
                          : "Ghi chú"}
                      </span>
                      <span>{formatDate(res.created_at)}</span>
                    </div>
                    <h3 className="font-bold text-sm text-slate-900 line-clamp-2">{res.title}</h3>
                    {res.content && (
                      <p className="text-xs text-slate-600 line-clamp-2">{res.content}</p>
                    )}
                  </div>
                  <div className="flex items-center gap-2">
                    <button
                      type="button"
                      onClick={() => handleOpenPersonalResource(res)}
                      className="flex-1 py-2 rounded-xl bg-emerald-50 hover:bg-emerald-100 text-emerald-700 text-xs font-bold transition-colors"
                    >
                      {res.resource_type === "note" ? "Xem trong bài học" : "Mở tài liệu"}
                    </button>
                    <button
                      type="button"
                      onClick={() => onOpenLesson(res.lesson_id)}
                      className="px-3 py-2 rounded-xl bg-slate-100 hover:bg-slate-200 text-slate-700 text-xs font-bold transition-colors"
                    >
                      Bài học
                    </button>
                  </div>
                </div>
              ))}
            </div>
          )}
        </section>
      )}

      {/* Section 4: Saved 2D/3D Lab Simulations */}
      {showSection("simulations") && (
        <section className="surface-3d-glass rounded-3xl p-4 sm:p-5 space-y-4 min-w-0">
          <div className="flex items-center gap-2">
            <FlaskConical className="w-5 h-5 text-violet-600" />
            <h2 className="font-display font-bold text-lg text-slate-900">
              Kịch bản Lab 2D/3D đã lưu ({savedSimulations.length})
            </h2>
          </div>

          {savedSimulations.length === 0 ? (
            <div className="rounded-2xl bg-white/70 border border-dashed border-slate-300 p-6 text-center text-sm text-slate-500">
              Bạn chưa lưu kịch bản thông số thí nghiệm nào. Khi thực hành trong phòng Lab, bấm <strong>Lưu kịch bản</strong> để giữ lại tại đây.
            </div>
          ) : (
            <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-3.5">
              {savedSimulations.map((sim: SavedSimulation) => (
                <div
                  key={sim.id}
                  className="course-card-3d rounded-2xl p-4 flex flex-col justify-between gap-3 min-w-0 break-words"
                >
                  <div className="space-y-1.5">
                    <div className="flex items-center justify-between gap-2 text-[11px] font-bold">
                      <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded-md bg-violet-50 text-violet-700 border border-violet-200">
                        <Sparkles className="w-3 h-3" />
                        {sim.sim_type}
                      </span>
                      <span className="text-slate-500">{formatDate(sim.created_at)}</span>
                    </div>
                    <h3 className="font-bold text-sm text-slate-900 line-clamp-2">{sim.title}</h3>
                    {sim.description && (
                      <p className="text-xs text-slate-600 line-clamp-2">{sim.description}</p>
                    )}
                  </div>
                  <button
                    type="button"
                    onClick={() => onOpenSimulation(sim.sim_type, sim.params_json)}
                    className="w-full py-2 rounded-xl bg-violet-50 hover:bg-violet-100 text-violet-700 text-xs font-bold transition-colors"
                  >
                    Chạy lại kịch bản Lab
                  </button>
                </div>
              ))}
            </div>
          )}
        </section>
      )}
    </div>
  );
};
