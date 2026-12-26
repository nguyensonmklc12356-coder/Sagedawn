import React, { useCallback, useEffect, useState } from "react";
import {
  AlertTriangle,
  ArrowLeft,
  Bookmark,
  BookOpen,
  CheckCircle2,
  ExternalLink,
  FileText,
  FlaskConical,
  GitFork,
  GraduationCap,
  Layers,
  MessageSquare,
  Play,
  Plus,
  Search,
  Sparkles,
  Star,
  Trash2,
  UserCheck,
  X,
  Zap,
} from "lucide-react";
import {
  deleteCommunityComment,
  deleteCommunityResource,
  fetchCommunityCollections,
  fetchCommunityResourceDetail,
  fetchCommunityResources,
  fetchSimulations,
  postCommunityComment,
  rateCommunityResource,
  remixCommunityResource,
  resolveMediaUrl,
  toggleSaveCommunityResource,
  updateCommunityCommentStatus,
} from "../api/client";
import { useAuth } from "../context/AuthContext";
import {
  BookSeries,
  CommunityRemixOut,
  CommunityResourceDetailOut,
  CommunityResourceKind,
  CommunityResourceSummaryOut,
  ExamMode,
  GradeFilter,
  SimType,
  SubjectId,
} from "../types";
import { MathText } from "./MathText";

interface CommunityMarketplaceViewProps {
  onBack: () => void;
  onOpenBuilder: (remixDraft?: CommunityRemixOut | null) => void;
  onOpenExam: (examSlug: string, mode?: ExamMode) => void;
  onOpenAuth: () => void;
  onOpenSimulation?: (simType: SimType, params?: Record<string, unknown> | null) => void;
}

const KIND_META: Record<
  CommunityResourceKind,
  { label: string; badge: string; icon: React.ReactNode }
> = {
  exam: {
    label: "Đề thi",
    badge: "bg-indigo-50 text-indigo-700 border-indigo-200",
    icon: <GraduationCap className="w-3.5 h-3.5" />,
  },
  question_set: {
    label: "Bộ câu hỏi",
    badge: "bg-violet-50 text-violet-700 border-violet-200",
    icon: <Layers className="w-3.5 h-3.5" />,
  },
  document: {
    label: "Tài liệu",
    badge: "bg-sky-50 text-sky-700 border-sky-200",
    icon: <FileText className="w-3.5 h-3.5" />,
  },
  lab_preset: {
    label: "Kịch bản Lab",
    badge: "bg-emerald-50 text-emerald-700 border-emerald-200",
    icon: <FlaskConical className="w-3.5 h-3.5" />,
  },
};

const SUBJECT_META: Record<SubjectId, { label: string; badge: string }> = {
  math: { label: "Toán học", badge: "bg-blue-50 text-blue-700 border-blue-200" },
  physics: { label: "Vật lí", badge: "bg-orange-50 text-orange-700 border-orange-200" },
  chemistry: { label: "Hóa học", badge: "bg-emerald-50 text-emerald-700 border-emerald-200" },
};

const DIFFICULTY_LABELS: Record<string, string> = {
  easy: "Cơ bản",
  medium: "Vận dụng",
  hard: "Vận dụng cao",
};

const BOOK_LABELS: Record<BookSeries, string> = {
  ALL: "Tất cả bộ sách",
  KNTT: "Kết nối tri thức",
  CTST: "Chân trời sáng tạo",
  CD: "Cánh diều",
};

export const CommunityMarketplaceView: React.FC<CommunityMarketplaceViewProps> = ({
  onBack,
  onOpenBuilder,
  onOpenExam,
  onOpenAuth,
  onOpenSimulation,
}) => {
  const { user } = useAuth();

  const [activeTab, setActiveTab] = useState<"discover" | "collections">("discover");

  // Discover filters
  const [kindFilter, setKindFilter] = useState<CommunityResourceKind | "all">("all");
  const [subjectFilter, setSubjectFilter] = useState<SubjectId | "all">("all");
  const [gradeFilter, setGradeFilter] = useState<GradeFilter>("all");
  const [bookFilter, setBookFilter] = useState<BookSeries>("ALL");
  const [minRating, setMinRating] = useState<number | "all">("all");
  const [sortBy, setSortBy] = useState<"newest" | "top_rated" | "most_saved" | "most_remixed">("newest");
  const [searchQuery, setSearchQuery] = useState("");

  // Lists
  const [items, setItems] = useState<CommunityResourceSummaryOut[]>([]);
  const [total, setTotal] = useState(0);
  const [collections, setCollections] = useState<CommunityResourceSummaryOut[]>([]);
  const [loading, setLoading] = useState(true);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);

  // Detail modal
  const [selectedDetail, setSelectedDetail] = useState<CommunityResourceDetailOut | null>(null);
  const [loadingDetail, setLoadingDetail] = useState(false);
  const [detailError, setDetailError] = useState<string | null>(null);

  // Rating & comments inside modal
  const [hoverStars, setHoverStars] = useState<number | null>(null);
  const [reviewText, setReviewText] = useState("");
  const [ratingBusy, setRatingBusy] = useState(false);

  const [commentKind, setCommentKind] = useState<"comment" | "issue_report">("comment");
  const [questionRef, setQuestionRef] = useState("");
  const [commentBody, setCommentBody] = useState("");
  const [commentBusy, setCommentBusy] = useState(false);

  const [actionBusyId, setActionBusyId] = useState<string | null>(null);
  const [confirmDeleteId, setConfirmDeleteId] = useState<string | null>(null);

  const loadDiscover = useCallback(async () => {
    setLoading(true);
    setErrorMsg(null);
    try {
      const res = await fetchCommunityResources({
        kind: kindFilter,
        subject: subjectFilter,
        grade: gradeFilter === "all" ? "all" : gradeFilter,
        book: bookFilter,
        min_rating: minRating,
        sort: sortBy,
        q: searchQuery,
        limit: 40,
      });
      setItems(res.items);
      setTotal(res.total);
    } catch (err) {
      setErrorMsg(err instanceof Error ? err.message : "Không thể tải kho học liệu cộng đồng");
    } finally {
      setLoading(false);
    }
  }, [kindFilter, subjectFilter, gradeFilter, bookFilter, minRating, sortBy, searchQuery]);

  const loadCollections = useCallback(async () => {
    setLoading(true);
    setErrorMsg(null);
    try {
      const cols = await fetchCommunityCollections();
      setCollections(cols);
    } catch (err) {
      setErrorMsg(err instanceof Error ? err.message : "Không thể tải bộ sưu tập đã lưu");
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    if (activeTab === "discover") {
      void loadDiscover();
    } else {
      void loadCollections();
    }
  }, [activeTab, loadDiscover, loadCollections, user?.id]);

  const handleOpenDetail = async (resourceIdOrSlug: string) => {
    setLoadingDetail(true);
    setDetailError(null);
    setConfirmDeleteId(null);
    try {
      const detail = await fetchCommunityResourceDetail(resourceIdOrSlug);
      setSelectedDetail(detail);
      setReviewText("");
    } catch (err) {
      setErrorMsg(err instanceof Error ? err.message : "Không thể mở chi tiết học liệu");
    } finally {
      setLoadingDetail(false);
    }
  };

  const handleToggleSave = async (resId: string) => {
    setActionBusyId(resId);
    try {
      const res = await toggleSaveCommunityResource(resId);
      setItems((prev) =>
        prev.map((item) =>
          item.id === resId ? { ...item, is_saved: res.is_saved, saves_count: res.saves_count } : item
        )
      );
      setCollections((prev) => {
        if (!res.is_saved) return prev.filter((item) => item.id !== resId);
        return prev.map((item) =>
          item.id === resId ? { ...item, is_saved: true, saves_count: res.saves_count } : item
        );
      });
      if (activeTab === "collections" && res.is_saved) {
        void loadCollections();
      }
      setSelectedDetail((prev) =>
        prev && prev.id === resId
          ? { ...prev, is_saved: res.is_saved, saves_count: res.saves_count }
          : prev
      );
    } catch (err) {
      setErrorMsg(err instanceof Error ? err.message : "Không thể lưu học liệu");
    } finally {
      setActionBusyId(null);
    }
  };

  const handleRemix = async (resId: string) => {
    if (!user) {
      onOpenAuth();
      return;
    }
    setActionBusyId(resId);
    setDetailError(null);
    try {
      const remix = await remixCommunityResource(resId);
      setSelectedDetail(null);
      onOpenBuilder(remix);
    } catch (err) {
      const msg = err instanceof Error ? err.message : "Không thể remix học liệu";
      if (selectedDetail) setDetailError(msg);
      else setErrorMsg(msg);
    } finally {
      setActionBusyId(null);
    }
  };

  const handleRate = async (stars: number) => {
    if (!selectedDetail) return;
    if (!user) {
      onOpenAuth();
      return;
    }
    setRatingBusy(true);
    setDetailError(null);
    try {
      const updated = await rateCommunityResource(selectedDetail.id, stars, reviewText);
      setSelectedDetail(updated);
      setItems((prev) =>
        prev.map((item) =>
          item.id === updated.id
            ? {
                ...item,
                avg_rating: updated.avg_rating,
                rating_count: updated.rating_count,
                user_rating: updated.user_rating,
              }
            : item
        )
      );
    } catch (err) {
      setDetailError(err instanceof Error ? err.message : "Không thể gửi đánh giá");
    } finally {
      setRatingBusy(false);
    }
  };

  const handlePostComment = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!selectedDetail) return;
    if (!user) {
      onOpenAuth();
      return;
    }
    if (!commentBody.trim()) {
      setDetailError("Vui lòng nhập nội dung bình luận hoặc mô tả lỗi.");
      return;
    }
    setCommentBusy(true);
    setDetailError(null);
    try {
      const created = await postCommunityComment(selectedDetail.id, {
        kind: commentKind,
        question_ref: commentKind === "issue_report" ? questionRef.trim() || undefined : undefined,
        body_markdown: commentBody.trim(),
      });
      setSelectedDetail((prev) =>
        prev ? { ...prev, comments: [created, ...prev.comments] } : prev
      );
      setCommentBody("");
      setQuestionRef("");
    } catch (err) {
      setDetailError(err instanceof Error ? err.message : "Không thể gửi bình luận");
    } finally {
      setCommentBusy(false);
    }
  };

  const handleToggleCommentStatus = async (commentId: string, nextStatus: "open" | "resolved") => {
    if (!selectedDetail) return;
    setDetailError(null);
    try {
      const updated = await updateCommunityCommentStatus(commentId, nextStatus);
      setSelectedDetail((prev) =>
        prev
          ? {
              ...prev,
              comments: prev.comments.map((c) => (c.id === commentId ? updated : c)),
            }
          : prev
      );
    } catch (err) {
      setDetailError(err instanceof Error ? err.message : "Không thể cập nhật trạng thái báo lỗi");
    }
  };

  const handleDeleteComment = async (commentId: string) => {
    if (!selectedDetail) return;
    setDetailError(null);
    try {
      await deleteCommunityComment(commentId);
      setSelectedDetail((prev) =>
        prev
          ? {
              ...prev,
              comments: prev.comments.filter((c) => c.id !== commentId),
            }
          : prev
      );
    } catch (err) {
      setDetailError(err instanceof Error ? err.message : "Không thể xóa bình luận");
    }
  };

  const handleDeleteResource = async (resId: string) => {
    setActionBusyId(resId);
    setDetailError(null);
    try {
      await deleteCommunityResource(resId);
      setSelectedDetail(null);
      setConfirmDeleteId(null);
      setItems((prev) => prev.filter((item) => item.id !== resId));
      setCollections((prev) => prev.filter((item) => item.id !== resId));
      setTotal((prev) => Math.max(0, prev - 1));
    } catch (err) {
      setDetailError(err instanceof Error ? err.message : "Không thể xóa học liệu");
    } finally {
      setActionBusyId(null);
    }
  };

  const displayedList = activeTab === "discover" ? items : collections;

  return (
    <div className="max-w-6xl mx-auto px-3 sm:px-7 py-5 sm:py-6 space-y-6 min-w-0">
      {/* Header Hero */}
      <div className="slide-card-3d rounded-3xl bg-gradient-to-br from-[#132476] via-[#2740B0] to-[#3B82F6] text-white p-4 sm:p-7 relative overflow-hidden">
        <div
          className="pointer-events-none absolute -right-12 -top-12 w-56 h-56 rounded-full opacity-30"
          style={{ background: "radial-gradient(circle, #38BDF8 0%, transparent 70%)" }}
        />
        <div className="relative z-10 flex flex-col lg:flex-row lg:items-center lg:justify-between gap-4">
          <div className="space-y-2 min-w-0">
            <button
              type="button"
              onClick={onBack}
              className="inline-flex items-center gap-1.5 text-xs font-bold text-sky-100 hover:text-white transition-colors"
            >
              <ArrowLeft className="w-3.5 h-3.5" />
              Quay lại Trang chủ
            </button>
            <div className="flex items-center gap-2.5 flex-wrap">
              <span className="px-2.5 py-0.5 rounded-full bg-white/15 border border-white/25 text-[11px] font-bold inline-flex items-center gap-1">
                <Sparkles className="w-3 h-3 text-amber-300" />
                Chợ Học Liệu Mở · GDPT 2018
              </span>
              <span className="text-xs text-sky-100 font-medium">
                Đề thi 3 phần · Tài liệu KaTeX · Kịch bản Lab 2D/3D
              </span>
            </div>
            <h1 className="font-display text-2xl sm:text-3xl font-extrabold tracking-tight">
              Cộng đồng Sagedawn
            </h1>
            <p className="text-xs sm:text-sm text-sky-100/95 max-w-2xl">
              Khám phá, lưu trữ, đánh giá và Remix đề thi chuẩn cấu trúc 2025/2026 từ giáo viên và học sinh
              trên cả nước, hoặc tải PDF/ảnh lên để AI tự động bóc tách thành đề thi tương tác.
            </p>
          </div>

          <div className="flex flex-wrap items-center gap-2.5 shrink-0">
            <button
              type="button"
              data-testid="open-split-builder-cta"
              onClick={() => onOpenBuilder(null)}
              className="btn-3d-white px-4 py-2.5 rounded-2xl bg-white text-[#132476] font-extrabold text-xs sm:text-sm inline-flex items-center gap-2"
            >
              <Plus className="w-4 h-4" />
              Tạo &amp; Bóc tách Đề AI
            </button>
          </div>
        </div>
      </div>

      {/* Sub-tabs */}
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div className="glass-card-3d inline-flex flex-wrap p-1 rounded-2xl max-w-full">
          <button
            type="button"
            onClick={() => setActiveTab("discover")}
            className={`px-4 py-2 rounded-xl text-xs sm:text-sm font-bold transition-all ${
              activeTab === "discover"
                ? "btn-3d-primary bg-gradient-to-r from-[#5B4CE6] to-[#2563EB] text-white"
                : "text-slate-600 hover:text-slate-900"
            }`}
          >
            Khám phá cộng đồng ({total})
          </button>
          <button
            type="button"
            onClick={() => setActiveTab("collections")}
            className={`px-4 py-2 rounded-xl text-xs sm:text-sm font-bold inline-flex items-center gap-1.5 transition-all ${
              activeTab === "collections"
                ? "btn-3d-primary bg-gradient-to-r from-[#5B4CE6] to-[#2563EB] text-white"
                : "text-slate-600 hover:text-slate-900"
            }`}
          >
            <Bookmark className="w-3.5 h-3.5" />
            Bộ sưu tập của tôi ({collections.length})
          </button>
        </div>

        {!user && (
          <button
            type="button"
            onClick={onOpenAuth}
            className="text-xs font-bold text-indigo-700 bg-indigo-50 hover:bg-indigo-100 border border-indigo-200 px-3.5 py-2 rounded-xl inline-flex items-center gap-1.5"
          >
            <UserCheck className="w-3.5 h-3.5" />
            Đăng nhập để đánh giá, bình luận &amp; đồng bộ bộ sưu tập
          </button>
        )}
      </div>

      {/* Filter Bar (Discover Tab) */}
      {activeTab === "discover" && (
        <div className="rounded-2xl bg-white/95 border border-slate-200 p-4 shadow-xs space-y-3">
          <div className="flex flex-col md:flex-row gap-3">
            <div className="relative flex-1 min-w-0">
              <Search className="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2" />
              <input
                type="text"
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                placeholder="Tìm theo tiêu đề, tác giả, chương, thẻ (không cần gõ dấu)..."
                className="w-full pl-10 pr-4 py-2.5 rounded-xl border border-slate-200 bg-slate-50 focus:bg-white text-xs sm:text-sm focus:outline-none focus:ring-2 focus:ring-indigo-200"
              />
            </div>

            <div className="flex flex-wrap gap-2">
              <select
                aria-label="Sắp xếp học liệu"
                value={sortBy}
                onChange={(e) =>
                  setSortBy(e.target.value as "newest" | "top_rated" | "most_saved" | "most_remixed")
                }
                className="px-3 py-2 rounded-xl border border-slate-200 bg-slate-50 text-xs font-bold text-slate-700"
              >
                <option value="newest">Mới nhất</option>
                <option value="top_rated">Đánh giá cao nhất</option>
                <option value="most_saved">Lưu nhiều nhất</option>
                <option value="most_remixed">Remix nhiều nhất</option>
              </select>

              <select
                aria-label="Lọc theo sao tối thiểu"
                value={String(minRating)}
                onChange={(e) =>
                  setMinRating(e.target.value === "all" ? "all" : Number(e.target.value))
                }
                className="px-3 py-2 rounded-xl border border-slate-200 bg-slate-50 text-xs font-bold text-slate-700"
              >
                <option value="all">Mọi đánh giá</option>
                <option value="4">Từ 4.0★ trở lên</option>
                <option value="4.5">Từ 4.5★ trở lên</option>
              </select>
            </div>
          </div>

          <div className="flex flex-wrap items-center gap-2 pt-1">
            {/* Kind */}
            {(
              [
                { id: "all", label: "Tất cả loại" },
                { id: "exam", label: "Đề thi" },
                { id: "question_set", label: "Bộ câu hỏi" },
                { id: "document", label: "Tài liệu" },
                { id: "lab_preset", label: "Kịch bản Lab" },
              ] as const
            ).map((k) => (
              <button
                key={k.id}
                type="button"
                onClick={() => setKindFilter(k.id)}
                className={`px-3 py-1.5 rounded-xl text-xs font-bold border transition-colors ${
                  kindFilter === k.id
                    ? "bg-indigo-600 text-white border-indigo-600"
                    : "bg-slate-50 text-slate-600 border-slate-200 hover:bg-slate-100"
                }`}
              >
                {k.label}
              </button>
            ))}

            <span className="h-4 w-px bg-slate-200 mx-1 hidden sm:inline-block" />

            {/* Subject */}
            <select
              aria-label="Lọc theo môn học"
              value={subjectFilter}
              onChange={(e) => setSubjectFilter(e.target.value as SubjectId | "all")}
              className="px-2.5 py-1.5 rounded-xl border border-slate-200 bg-slate-50 text-xs font-bold text-slate-700"
            >
              <option value="all">Tất cả môn</option>
              <option value="math">Toán học</option>
              <option value="physics">Vật lí</option>
              <option value="chemistry">Hóa học</option>
            </select>

            {/* Grade */}
            <select
              aria-label="Lọc theo khối lớp"
              value={String(gradeFilter)}
              onChange={(e) =>
                setGradeFilter(
                  e.target.value === "all" ? "all" : (Number(e.target.value) as 10 | 11 | 12)
                )
              }
              className="px-2.5 py-1.5 rounded-xl border border-slate-200 bg-slate-50 text-xs font-bold text-slate-700"
            >
              <option value="all">Mọi khối (10–12)</option>
              <option value="12">Lớp 12</option>
              <option value="11">Lớp 11</option>
              <option value="10">Lớp 10</option>
            </select>

            {/* Book Series */}
            <select
              aria-label="Lọc theo bộ sách"
              value={bookFilter}
              onChange={(e) => setBookFilter(e.target.value as BookSeries)}
              className="px-2.5 py-1.5 rounded-xl border border-slate-200 bg-slate-50 text-xs font-bold text-slate-700"
            >
              {(["ALL", "KNTT", "CTST", "CD"] as BookSeries[]).map((b) => (
                <option key={b} value={b}>
                  {BOOK_LABELS[b]}
                </option>
              ))}
            </select>
          </div>
        </div>
      )}

      {errorMsg && (
        <div className="p-3.5 rounded-2xl bg-rose-50 border border-rose-200 text-rose-700 text-xs sm:text-sm font-medium flex items-center justify-between gap-3">
          <span>{errorMsg}</span>
          <button type="button" onClick={() => setErrorMsg(null)} className="underline font-bold">
            Đóng
          </button>
        </div>
      )}

      {/* Grid of Resources */}
      {loading ? (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {[1, 2, 3].map((n) => (
            <div
              key={n}
              className="h-56 rounded-2xl bg-white/80 border border-slate-200 animate-pulse p-5"
            />
          ))}
        </div>
      ) : displayedList.length === 0 ? (
        <div className="rounded-3xl bg-white border border-slate-200 p-8 text-center space-y-3">
          <BookOpen className="w-10 h-10 text-indigo-400 mx-auto" />
          <div className="font-display font-bold text-base text-slate-800">
            {activeTab === "collections"
              ? "Bộ sưu tập của bạn đang trống"
              : "Không tìm thấy học liệu phù hợp"}
          </div>
          <p className="text-xs sm:text-sm text-slate-500 max-w-md mx-auto">
            {activeTab === "collections"
              ? "Hãy bấm nút Lưu trên các đề thi hoặc tài liệu ở mục Khám phá cộng đồng để ôn tập nhanh."
              : "Thử xóa bộ lọc tìm kiếm hoặc tự tạo đề thi mới bằng AI Extractor ngay."}
          </p>
          {activeTab === "collections" ? (
            <button
              type="button"
              onClick={() => setActiveTab("discover")}
              className="px-4 py-2 rounded-xl bg-indigo-600 text-white text-xs font-bold"
            >
              Khám phá cộng đồng
            </button>
          ) : (
            <button
              type="button"
              onClick={() => onOpenBuilder(null)}
              className="px-4 py-2 rounded-xl bg-indigo-600 text-white text-xs font-bold"
            >
              Tạo &amp; Bóc tách Đề AI
            </button>
          )}
        </div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {displayedList.map((item) => {
            const kMeta = KIND_META[item.resource_kind] || KIND_META.document;
            const sMeta = SUBJECT_META[item.subject_id] || SUBJECT_META.math;
            return (
              <div
                key={item.id}
                data-testid={`community-card-${item.id}`}
                className="course-card-3d rounded-2xl p-4 flex flex-col justify-between gap-3.5 min-w-0"
              >
                <div className="space-y-2.5 min-w-0">
                  <div className="flex flex-wrap items-center gap-1.5">
                    <span
                      className={`inline-flex items-center gap-1 px-2 py-0.5 rounded-full border text-[11px] font-bold ${kMeta.badge}`}
                    >
                      {kMeta.icon}
                      {kMeta.label}
                    </span>
                    <span
                      className={`px-2 py-0.5 rounded-full border text-[11px] font-bold ${sMeta.badge}`}
                    >
                      {sMeta.label} · L{item.grade}
                    </span>
                    {item.book_series !== "ALL" && (
                      <span className="px-2 py-0.5 rounded-full bg-slate-100 border border-slate-200 text-[10px] font-bold text-slate-600">
                        {item.book_series}
                      </span>
                    )}
                  </div>

                  <button
                    type="button"
                    onClick={() => void handleOpenDetail(item.slug || item.id)}
                    className="text-left block w-full group"
                  >
                    <h3 className="font-display font-extrabold text-sm sm:text-[15px] text-slate-900 group-hover:text-indigo-700 line-clamp-2">
                      {item.title}
                    </h3>
                  </button>

                  <p className="text-xs text-slate-600 line-clamp-2 leading-relaxed">
                    {item.description || item.chapter}
                  </p>

                  {item.tags.length > 0 && (
                    <div className="flex flex-wrap gap-1">
                      {item.tags.slice(0, 3).map((tag) => (
                        <span
                          key={tag}
                          className="px-2 py-0.5 rounded-md bg-slate-100 text-slate-600 text-[10px] font-semibold"
                        >
                          #{tag}
                        </span>
                      ))}
                    </div>
                  )}
                </div>

                <div className="space-y-3 pt-2 border-t border-slate-100">
                  <div className="flex items-center justify-between gap-2 text-[11px] text-slate-500">
                    <div className="truncate font-semibold text-slate-700">
                      {item.author_name || "Cộng đồng"}{" "}
                      <span className="text-[10px] font-bold text-indigo-600">
                        (
                        {item.author_role === "teacher"
                          ? "Giáo viên"
                          : item.author_role === "admin"
                            ? "Quản trị"
                            : "Học sinh"}
                        )
                      </span>
                    </div>
                    <div className="flex items-center gap-2.5 shrink-0 font-mono-num">
                      <span className="inline-flex items-center gap-0.5 text-amber-600 font-bold">
                        <Star className="w-3.5 h-3.5 fill-amber-400 text-amber-500" />
                        {item.avg_rating > 0 ? item.avg_rating.toFixed(1) : "—"}
                        <span className="text-slate-400 font-normal">({item.rating_count})</span>
                      </span>
                      <span title="Lượt lưu" className="inline-flex items-center gap-0.5">
                        <Bookmark className="w-3 h-3" />
                        {item.saves_count}
                      </span>
                      <span title="Lượt remix" className="inline-flex items-center gap-0.5">
                        <GitFork className="w-3 h-3" />
                        {item.remix_count}
                      </span>
                    </div>
                  </div>

                  <div className="flex flex-wrap items-center gap-1.5">
                    <button
                      type="button"
                      onClick={() => void handleOpenDetail(item.slug || item.id)}
                      className="flex-1 min-w-[92px] py-2 px-2.5 rounded-xl bg-indigo-50 hover:bg-indigo-100 text-indigo-700 text-xs font-bold text-center transition-colors"
                    >
                      Xem chi tiết
                    </button>

                    {item.linked_exam_slug && (
                      <button
                        type="button"
                        onClick={() => onOpenExam(item.linked_exam_slug!, "timed_mock")}
                        className="py-2 px-2.5 rounded-xl bg-indigo-600 hover:bg-indigo-700 text-white text-xs font-bold inline-flex items-center gap-1"
                      >
                        <Play className="w-3 h-3" />
                        Làm bài
                      </button>
                    )}

                    <button
                      type="button"
                      disabled={actionBusyId === item.id}
                      onClick={() => void handleToggleSave(item.id)}
                      title={item.is_saved ? "Bỏ lưu khỏi bộ sưu tập" : "Lưu vào bộ sưu tập"}
                      className={`p-2 rounded-xl border text-xs font-bold transition-colors ${
                        item.is_saved
                          ? "bg-amber-50 border-amber-300 text-amber-700"
                          : "bg-slate-50 border-slate-200 text-slate-600 hover:bg-slate-100"
                      }`}
                    >
                      <Bookmark className={`w-3.5 h-3.5 ${item.is_saved ? "fill-amber-500" : ""}`} />
                    </button>

                    <button
                      type="button"
                      disabled={actionBusyId === item.id}
                      onClick={() => void handleRemix(item.id)}
                      title="Remix & tùy chỉnh đề này"
                      className="p-2 rounded-xl border border-slate-200 bg-slate-50 hover:bg-indigo-50 text-slate-700 hover:text-indigo-700 text-xs font-bold transition-colors"
                    >
                      <GitFork className="w-3.5 h-3.5" />
                    </button>
                  </div>
                </div>
              </div>
            );
          })}
        </div>
      )}

      {/* Loading detail overlay */}
      {loadingDetail && (
        <div className="fixed inset-0 z-50 bg-slate-900/45 flex items-center justify-center p-4">
          <div className="px-5 py-3 rounded-2xl bg-white border border-indigo-200 shadow-xl text-sm font-bold text-slate-800">
            Đang tải chi tiết học liệu...
          </div>
        </div>
      )}

      {/* Detail Modal */}
      {selectedDetail && (
        <div
          className="fixed inset-0 z-50 bg-slate-900/60 backdrop-blur-xs flex items-center justify-center p-3 sm:p-5 overflow-y-auto"
          onClick={(e) => {
            if (e.target === e.currentTarget) setSelectedDetail(null);
          }}
        >
          <div className="w-full max-w-3xl rounded-3xl bg-white border border-indigo-100 shadow-2xl p-4 sm:p-6 text-slate-900 space-y-5 my-auto max-h-[92vh] overflow-y-auto min-w-0 break-words">
            {/* Modal Header */}
            <div className="flex items-start justify-between gap-3">
              <div className="space-y-1.5 min-w-0">
                <div className="flex flex-wrap items-center gap-1.5">
                  <span
                    className={`inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full border text-[11px] font-bold ${
                      (KIND_META[selectedDetail.resource_kind] || KIND_META.document).badge
                    }`}
                  >
                    {(KIND_META[selectedDetail.resource_kind] || KIND_META.document).label}
                  </span>
                  <span className="px-2.5 py-0.5 rounded-full bg-slate-100 border border-slate-200 text-[11px] font-bold text-slate-700">
                    {(SUBJECT_META[selectedDetail.subject_id] || SUBJECT_META.math).label} · Lớp{" "}
                    {selectedDetail.grade}
                  </span>
                  <span className="px-2.5 py-0.5 rounded-full bg-slate-100 text-[11px] font-bold text-slate-600">
                    {DIFFICULTY_LABELS[selectedDetail.difficulty] || selectedDetail.difficulty}
                  </span>
                  {selectedDetail.remixed_from_id && (
                    <span className="px-2.5 py-0.5 rounded-full bg-violet-50 border border-violet-200 text-[11px] font-bold text-violet-700 inline-flex items-center gap-1">
                      <GitFork className="w-3 h-3" />
                      Bản Remix
                    </span>
                  )}
                </div>
                <h2 className="font-display text-xl sm:text-2xl font-extrabold text-slate-900">
                  {selectedDetail.title}
                </h2>
                <p className="text-xs text-slate-500">
                  Tác giả: <strong className="text-slate-700">{selectedDetail.author_name}</strong> ·{" "}
                  {selectedDetail.chapter}
                </p>
              </div>
              <button
                type="button"
                onClick={() => setSelectedDetail(null)}
                aria-label="Đóng chi tiết học liệu"
                className="p-2 rounded-full bg-slate-100 hover:bg-slate-200 text-slate-600 shrink-0"
              >
                <X className="w-4 h-4" />
              </button>
            </div>

            {detailError && (
              <div className="p-3 rounded-xl bg-rose-50 border border-rose-200 text-xs font-medium text-rose-700">
                {detailError}
              </div>
            )}

            {/* Action Toolbar */}
            <div className="flex flex-wrap items-center gap-2">
              {selectedDetail.linked_exam_slug && (
                <>
                  <button
                    type="button"
                    onClick={() => {
                      const slug = selectedDetail.linked_exam_slug!;
                      setSelectedDetail(null);
                      onOpenExam(slug, "timed_mock");
                    }}
                    className="px-4 py-2 rounded-xl bg-indigo-600 hover:bg-indigo-700 text-white text-xs sm:text-sm font-bold inline-flex items-center gap-1.5 shadow-sm"
                  >
                    <Play className="w-4 h-4" />
                    Làm bài ngay
                  </button>
                  <button
                    type="button"
                    onClick={() => {
                      const slug = selectedDetail.linked_exam_slug!;
                      setSelectedDetail(null);
                      onOpenExam(slug, "instant_practice");
                    }}
                    className="px-3.5 py-2 rounded-xl bg-emerald-600 hover:bg-emerald-700 text-white text-xs sm:text-sm font-bold inline-flex items-center gap-1.5 shadow-sm"
                  >
                    <Zap className="w-4 h-4" />
                    Luyện tập tức thì
                  </button>
                </>
              )}

              {selectedDetail.resource_kind === "lab_preset" && onOpenSimulation && (
                <button
                  type="button"
                  onClick={async () => {
                    let simType: SimType =
                      selectedDetail.linked_simulation_sim_type ?? "wave_interference";
                    let simParams: Record<string, unknown> | null =
                      selectedDetail.linked_simulation_params ?? null;
                    if (
                      !selectedDetail.linked_simulation_sim_type &&
                      selectedDetail.linked_simulation_id
                    ) {
                      try {
                        const sims = await fetchSimulations();
                        const matched = sims.find(
                          (s) => s.id === selectedDetail.linked_simulation_id
                        );
                        if (matched) {
                          simType = matched.sim_type;
                          simParams = matched.params_json ?? null;
                        }
                      } catch {
                        // fallback safely to default simType/simParams
                      }
                    }
                    setSelectedDetail(null);
                    onOpenSimulation(simType, simParams);
                  }}
                  className="px-3.5 py-2 rounded-xl bg-emerald-50 hover:bg-emerald-100 border border-emerald-200 text-emerald-800 text-xs font-bold inline-flex items-center gap-1.5"
                >
                  <FlaskConical className="w-3.5 h-3.5" />
                  Mở Xưởng Lab 2D/3D
                </button>
              )}

              <button
                type="button"
                disabled={actionBusyId === selectedDetail.id}
                onClick={() => void handleRemix(selectedDetail.id)}
                className="px-3.5 py-2 rounded-xl bg-violet-50 hover:bg-violet-100 border border-violet-200 text-violet-700 text-xs font-bold inline-flex items-center gap-1.5"
              >
                <GitFork className="w-3.5 h-3.5" />
                Remix &amp; Tùy chỉnh
              </button>

              <button
                type="button"
                disabled={actionBusyId === selectedDetail.id}
                onClick={() => void handleToggleSave(selectedDetail.id)}
                className={`px-3.5 py-2 rounded-xl border text-xs font-bold inline-flex items-center gap-1.5 ${
                  selectedDetail.is_saved
                    ? "bg-amber-50 border-amber-300 text-amber-800"
                    : "bg-slate-50 border-slate-200 text-slate-700 hover:bg-slate-100"
                }`}
              >
                <Bookmark
                  className={`w-3.5 h-3.5 ${selectedDetail.is_saved ? "fill-amber-500" : ""}`}
                />
                {selectedDetail.is_saved ? "Đã lưu" : "Lưu"} ({selectedDetail.saves_count})
              </button>

              {user && (user.id === selectedDetail.author_id || user.role === "admin") && (
                <div className="ml-auto flex items-center gap-1.5">
                  {confirmDeleteId === selectedDetail.id ? (
                    <>
                      <button
                        type="button"
                        disabled={actionBusyId === selectedDetail.id}
                        onClick={() => void handleDeleteResource(selectedDetail.id)}
                        className="px-3 py-1.5 rounded-xl bg-rose-600 text-white text-xs font-bold"
                      >
                        Xác nhận xóa
                      </button>
                      <button
                        type="button"
                        onClick={() => setConfirmDeleteId(null)}
                        className="px-2.5 py-1.5 rounded-xl bg-slate-100 text-slate-600 text-xs font-bold"
                      >
                        Hủy
                      </button>
                    </>
                  ) : (
                    <button
                      type="button"
                      onClick={() => setConfirmDeleteId(selectedDetail.id)}
                      className="px-3 py-1.5 rounded-xl bg-rose-50 hover:bg-rose-100 border border-rose-200 text-rose-700 text-xs font-bold inline-flex items-center gap-1"
                    >
                      <Trash2 className="w-3.5 h-3.5" />
                      Xóa học liệu
                    </button>
                  )}
                </div>
              )}
            </div>

            {/* Description & Markdown KaTeX Content */}
            {(selectedDetail.description || selectedDetail.content_markdown) && (
              <div className="p-4 rounded-2xl bg-slate-50 border border-slate-200 space-y-2">
                {selectedDetail.description && (
                  <p className="text-xs sm:text-sm text-slate-700 leading-relaxed">
                    {selectedDetail.description}
                  </p>
                )}
                {selectedDetail.content_markdown && (
                  <MathText text={selectedDetail.content_markdown} />
                )}
              </div>
            )}

            {/* Attachment Link */}
            {selectedDetail.attachment_url && (() => {
              const safeAttachmentUrl = resolveMediaUrl(selectedDetail.attachment_url);
              if (!safeAttachmentUrl) {
                return (
                  <div className="p-3.5 rounded-2xl bg-amber-50 border border-amber-200 text-xs font-medium text-amber-800">
                    Đường dẫn tệp đính kèm không hợp lệ hoặc không an toàn.
                  </div>
                );
              }
              return (
                <div className="p-3.5 rounded-2xl bg-sky-50/70 border border-sky-200 space-y-2.5">
                  <div className="flex items-center justify-between gap-2 flex-wrap">
                    <div className="text-xs font-bold text-sky-900 flex items-center gap-1.5">
                      <FileText className="w-4 h-4 text-sky-600" />
                      Tệp đính kèm gốc: {selectedDetail.attachment_name || "Tệp nguồn"}
                    </div>
                    <a
                      href={safeAttachmentUrl}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="inline-flex items-center gap-1 px-3 py-1.5 rounded-xl bg-white border border-sky-200 text-sky-700 hover:bg-sky-100 text-xs font-bold"
                    >
                      Mở tệp gốc
                      <ExternalLink className="w-3.5 h-3.5" />
                    </a>
                  </div>
                  {selectedDetail.attachment_mime?.startsWith("image/") && (
                    <img
                      src={safeAttachmentUrl}
                      alt={selectedDetail.attachment_name || "Ảnh đính kèm"}
                      className="max-h-64 rounded-xl border border-sky-200 object-contain bg-white mx-auto"
                    />
                  )}
                </div>
              );
            })()}

            {/* Exam Preview */}
            {selectedDetail.exam_preview && (
              <div className="rounded-2xl border border-indigo-100 bg-indigo-50/40 p-4 space-y-3">
                <div className="flex flex-wrap items-center justify-between gap-2">
                  <div className="text-xs sm:text-sm font-extrabold text-indigo-950">
                    Xem trước cấu trúc đề ({selectedDetail.exam_preview.question_count} câu ·{" "}
                    {selectedDetail.exam_preview.duration_minutes} phút ·{" "}
                    {selectedDetail.exam_preview.total_points} điểm)
                  </div>
                  <div className="text-[11px] font-bold text-indigo-700">
                    TN: {selectedDetail.exam_preview.part_counts.multiple_choice} · Đ/S:{" "}
                    {selectedDetail.exam_preview.part_counts.true_false} · TLN:{" "}
                    {selectedDetail.exam_preview.part_counts.short_answer}
                  </div>
                </div>
                <div className="space-y-2 max-h-64 overflow-y-auto pr-1">
                  {selectedDetail.exam_preview.questions.slice(0, 6).map((q, idx) => (
                    <div
                      key={q.id}
                      className="p-3 rounded-xl bg-white border border-indigo-100 text-xs space-y-1"
                    >
                      <div className="flex items-center justify-between gap-2 text-[11px] font-bold text-indigo-700">
                        <span>
                          Câu {idx + 1} · Phần {q.part_number} (
                          {q.question_type === "multiple_choice"
                            ? "Trắc nghiệm"
                            : q.question_type === "true_false"
                              ? "Đúng/Sai"
                              : "Trả lời ngắn"}
                          )
                        </span>
                        <span>{q.points}đ</span>
                      </div>
                      <MathText text={q.prompt_markdown} />
                    </div>
                  ))}
                  {selectedDetail.exam_preview.questions.length > 6 && (
                    <div className="text-center text-xs text-slate-500 font-medium">
                      ... và {selectedDetail.exam_preview.questions.length - 6} câu hỏi khác khi làm bài
                    </div>
                  )}
                </div>
              </div>
            )}

            {/* 1-5 Star Rating */}
            <div className="p-4 rounded-2xl border border-slate-200 bg-white space-y-3">
              <div className="flex flex-wrap items-center justify-between gap-2">
                <div>
                  <h4 className="font-display font-bold text-sm text-slate-900">
                    Đánh giá chất lượng học liệu
                  </h4>
                  <p className="text-xs text-slate-500">
                    Trung bình: <strong>{selectedDetail.avg_rating.toFixed(1)}/5</strong> (
                    {selectedDetail.rating_count} lượt)
                    {selectedDetail.user_rating ? ` · Bạn đã chọn ${selectedDetail.user_rating}★` : ""}
                  </p>
                </div>
                <div className="flex items-center gap-1">
                  {[1, 2, 3, 4, 5].map((star) => {
                    const active = (hoverStars ?? selectedDetail.user_rating ?? 0) >= star;
                    return (
                      <button
                        key={star}
                        type="button"
                        disabled={ratingBusy}
                        aria-label={`Đánh giá ${star} sao`}
                        onMouseEnter={() => setHoverStars(star)}
                        onMouseLeave={() => setHoverStars(null)}
                        onClick={() => void handleRate(star)}
                        className="p-1 rounded-lg hover:bg-amber-50 transition-colors"
                      >
                        <Star
                          className={`w-5 h-5 ${
                            active ? "fill-amber-400 text-amber-500" : "text-slate-300"
                          }`}
                        />
                      </button>
                    );
                  })}
                </div>
              </div>
              <input
                type="text"
                value={reviewText}
                onChange={(e) => setReviewText(e.target.value)}
                placeholder="Nhận xét ngắn trước khi bấm chọn số sao (tuỳ chọn)..."
                className="w-full px-3 py-2 rounded-xl border border-slate-200 bg-slate-50 text-xs focus:bg-white focus:outline-none focus:ring-2 focus:ring-indigo-200"
              />
            </div>

            {/* Comments & Issue Reports */}
            <div className="space-y-3">
              <h4 className="font-display font-bold text-sm text-slate-900 flex items-center gap-1.5">
                <MessageSquare className="w-4 h-4 text-indigo-600" />
                Thảo luận &amp; Báo lỗi câu hỏi ({selectedDetail.comments.length})
              </h4>

              {user ? (
                <form
                  onSubmit={handlePostComment}
                  className="p-3.5 rounded-2xl bg-slate-50 border border-slate-200 space-y-2.5"
                >
                  <div className="flex flex-wrap items-center gap-2">
                    <select
                      aria-label="Loại phản hồi"
                      value={commentKind}
                      onChange={(e) =>
                        setCommentKind(e.target.value as "comment" | "issue_report")
                      }
                      className="px-3 py-1.5 rounded-xl border border-slate-200 bg-white text-xs font-bold"
                    >
                      <option value="comment">Bình luận chung</option>
                      <option value="issue_report">Báo lỗi câu hỏi / đáp án</option>
                    </select>
                    {commentKind === "issue_report" && (
                      <input
                        type="text"
                        value={questionRef}
                        onChange={(e) => setQuestionRef(e.target.value)}
                        placeholder="Vị trí câu (VD: Câu 10)"
                        className="px-3 py-1.5 rounded-xl border border-slate-200 bg-white text-xs flex-1 min-w-[140px]"
                      />
                    )}
                  </div>
                  <textarea
                    rows={2}
                    value={commentBody}
                    onChange={(e) => setCommentBody(e.target.value)}
                    placeholder="Viết bình luận hoặc mô tả lỗi (hỗ trợ công thức KaTeX $...$)..."
                    className="w-full px-3 py-2 rounded-xl border border-slate-200 bg-white text-xs focus:outline-none focus:ring-2 focus:ring-indigo-200"
                  />
                  <div className="flex justify-end">
                    <button
                      type="submit"
                      disabled={commentBusy}
                      className="px-4 py-1.5 rounded-xl bg-indigo-600 hover:bg-indigo-700 text-white text-xs font-bold disabled:opacity-50"
                    >
                      {commentBusy ? "Đang gửi..." : "Gửi phản hồi"}
                    </button>
                  </div>
                </form>
              ) : (
                <div className="p-3 rounded-2xl bg-indigo-50/70 border border-indigo-100 flex flex-wrap items-center justify-between gap-2">
                  <span className="text-xs text-indigo-900">
                    Đăng nhập để bình luận hoặc báo lỗi câu hỏi cho tác giả.
                  </span>
                  <button
                    type="button"
                    onClick={onOpenAuth}
                    className="px-3 py-1.5 rounded-xl bg-indigo-600 text-white text-xs font-bold shrink-0"
                  >
                    Đăng nhập
                  </button>
                </div>
              )}

              <div className="space-y-2.5">
                {selectedDetail.comments.map((c) => {
                  const canModerate =
                    Boolean(user) &&
                    (user!.id === selectedDetail.author_id || user!.role === "admin");
                  const canDelete =
                    canModerate || (Boolean(user) && user!.id === c.user_id);

                  return (
                    <div
                      key={c.id}
                      className="p-3.5 rounded-2xl border border-slate-200 bg-white space-y-2"
                    >
                      <div className="flex flex-wrap items-center justify-between gap-2">
                        <div className="flex flex-wrap items-center gap-1.5 text-xs">
                          <strong className="text-slate-900">{c.author_name}</strong>
                          <span className="text-[10px] font-bold text-slate-500">
                            ({c.author_role === "teacher" ? "Giáo viên" : "Học sinh"})
                          </span>
                          {c.kind === "issue_report" && (
                            <span className="px-2 py-0.5 rounded-full bg-rose-50 border border-rose-200 text-rose-700 text-[10px] font-bold inline-flex items-center gap-1">
                              <AlertTriangle className="w-3 h-3" />
                              Báo lỗi {c.question_ref ? `· ${c.question_ref}` : ""}
                            </span>
                          )}
                          {c.kind === "issue_report" && (
                            <span
                              className={`px-2 py-0.5 rounded-full text-[10px] font-bold inline-flex items-center gap-1 ${
                                c.status === "resolved"
                                  ? "bg-emerald-50 text-emerald-700 border border-emerald-200"
                                  : "bg-amber-50 text-amber-700 border border-amber-200"
                              }`}
                            >
                              {c.status === "resolved" && <CheckCircle2 className="w-3 h-3" />}
                              {c.status === "resolved" ? "Đã xử lý" : "Đang mở"}
                            </span>
                          )}
                        </div>

                        <div className="flex items-center gap-1.5">
                          {canModerate && c.kind === "issue_report" && (
                            <button
                              type="button"
                              onClick={() =>
                                void handleToggleCommentStatus(
                                  c.id,
                                  c.status === "resolved" ? "open" : "resolved"
                                )
                              }
                              className="px-2 py-1 rounded-lg bg-slate-100 hover:bg-emerald-50 text-[11px] font-bold text-slate-700 hover:text-emerald-700"
                            >
                              {c.status === "resolved" ? "Mở lại" : "Đánh dấu đã sửa"}
                            </button>
                          )}
                          {canDelete && (
                            <button
                              type="button"
                              onClick={() => void handleDeleteComment(c.id)}
                              aria-label="Xóa bình luận"
                              className="p-1 rounded-lg text-slate-400 hover:text-rose-600 hover:bg-rose-50"
                            >
                              <Trash2 className="w-3.5 h-3.5" />
                            </button>
                          )}
                        </div>
                      </div>
                      <MathText text={c.body_markdown} className="text-xs text-slate-700" />
                    </div>
                  );
                })}
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
