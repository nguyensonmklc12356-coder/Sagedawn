import React, { useCallback, useEffect, useState } from "react";
import {
  AlertTriangle,
  ArrowLeft,
  Ban,
  BookOpen,
  CheckCircle2,
  Crown,
  Edit3,
  Eye,
  EyeOff,
  FileText,
  MessageSquare,
  Plus,
  RefreshCw,
  Search,
  Shield,
  ShieldAlert,
  Store,
  Trash2,
  Unlock,
  UserPlus,
  Users,
  X,
} from "lucide-react";
import {
  banAdminUser,
  createAdminLesson,
  createAdminUser,
  deleteAdminComment,
  deleteAdminCommunityResource,
  deleteAdminExam,
  deleteAdminLesson,
  deleteAdminUser,
  fetchAdminComments,
  fetchAdminCommunityResources,
  fetchAdminExams,
  fetchAdminLessons,
  fetchAdminStats,
  fetchAdminUsers,
  unbanAdminUser,
  updateAdminComment,
  updateAdminCommunityResource,
  updateAdminExam,
  updateAdminLesson,
  updateAdminUser,
} from "../api/client";
import { useAuth } from "../context/AuthContext";
import {
  AdminCommentItemOut,
  AdminCommunityResourceItemOut,
  AdminExamItemOut,
  AdminLessonItemOut,
  AdminStatsOut,
  AdminUserOut,
  BookSeries,
  ExamType,
  SubjectId,
  UserRole,
} from "../types";

interface AdminDashboardViewProps {
  onBack: () => void;
  onOpenAuth: () => void;
}

type AdminTab = "users" | "lessons" | "exams" | "community";

const SUBJECT_LABELS: Record<string, string> = {
  math: "Toán học",
  physics: "Vật lý",
  chemistry: "Hóa học",
};

const ROLE_BADGE: Record<UserRole, { label: string; cls: string }> = {
  admin: {
    label: "Admin",
    cls: "bg-amber-100 text-amber-800 border-amber-300",
  },
  teacher: {
    label: "Giáo viên",
    cls: "bg-indigo-100 text-indigo-800 border-indigo-200",
  },
  student: {
    label: "Học sinh",
    cls: "bg-slate-100 text-slate-700 border-slate-200",
  },
};

function formatDate(iso?: string | null): string {
  if (!iso) return "—";
  try {
    return new Date(iso).toLocaleString("vi-VN", {
      day: "2-digit",
      month: "2-digit",
      year: "numeric",
      hour: "2-digit",
      minute: "2-digit",
    });
  } catch {
    return iso;
  }
}

export const AdminDashboardView: React.FC<AdminDashboardViewProps> = ({
  onBack,
  onOpenAuth,
}) => {
  const { user } = useAuth();
  const [activeTab, setActiveTab] = useState<AdminTab>("users");
  const [communitySubTab, setCommunitySubTab] = useState<"resources" | "comments">("resources");

  const [stats, setStats] = useState<AdminStatsOut | null>(null);
  const [users, setUsers] = useState<AdminUserOut[]>([]);
  const [lessons, setLessons] = useState<AdminLessonItemOut[]>([]);
  const [exams, setExams] = useState<AdminExamItemOut[]>([]);
  const [resources, setResources] = useState<AdminCommunityResourceItemOut[]>([]);
  const [comments, setComments] = useState<AdminCommentItemOut[]>([]);

  const [loading, setLoading] = useState(false);
  const [busy, setBusy] = useState(false);
  const [toast, setToast] = useState<{ type: "ok" | "err"; text: string } | null>(null);

  // Filters
  const [userSearch, setUserSearch] = useState("");
  const [userRoleFilter, setUserRoleFilter] = useState<string>("all");
  const [userStatusFilter, setUserStatusFilter] = useState<"all" | "active" | "banned">("all");

  const [lessonSearch, setLessonSearch] = useState("");
  const [lessonSubjectFilter, setLessonSubjectFilter] = useState<string>("all");
  const [lessonGradeFilter, setLessonGradeFilter] = useState<string>("all");

  const [examSearch, setExamSearch] = useState("");
  const [communitySearch, setCommunitySearch] = useState("");

  // Modals: User
  const [showAddUser, setShowAddUser] = useState(false);
  const [newUserEmail, setNewUserEmail] = useState("");
  const [newUserName, setNewUserName] = useState("");
  const [newUserRole, setNewUserRole] = useState<UserRole>("student");
  const [newUserGrade, setNewUserGrade] = useState<10 | 11 | 12 | "">("");
  const [newUserSchool, setNewUserSchool] = useState("");
  const [newUserProvince, setNewUserProvince] = useState("");

  const [editingUser, setEditingUser] = useState<AdminUserOut | null>(null);
  const [editUserName, setEditUserName] = useState("");
  const [editUserEmail, setEditUserEmail] = useState("");
  const [editUserRole, setEditUserRole] = useState<UserRole>("student");
  const [editUserGrade, setEditUserGrade] = useState<10 | 11 | 12 | "">("");
  const [editUserSchool, setEditUserSchool] = useState("");
  const [editUserProvince, setEditUserProvince] = useState("");

  const [banTarget, setBanTarget] = useState<AdminUserOut | null>(null);
  const [banReason, setBanReason] = useState("");

  // Modals: Lesson
  const [showLessonModal, setShowLessonModal] = useState(false);
  const [editingLesson, setEditingLesson] = useState<AdminLessonItemOut | null>(null);
  const [lsSubject, setLsSubject] = useState<SubjectId>("physics");
  const [lsGrade, setLsGrade] = useState<10 | 11 | 12>(11);
  const [lsBook, setLsBook] = useState<BookSeries>("ALL");
  const [lsChapter, setLsChapter] = useState("");
  const [lsTitle, setLsTitle] = useState("");
  const [lsSummary, setLsSummary] = useState("");
  const [lsSimType, setLsSimType] = useState("none");
  const [lsTheory, setLsTheory] = useState("");

  // Modals: Exam
  const [editingExam, setEditingExam] = useState<AdminExamItemOut | null>(null);
  const [exTitle, setExTitle] = useState("");
  const [exDesc, setExDesc] = useState("");
  const [exSubject, setExSubject] = useState<SubjectId>("math");
  const [exGrade, setExGrade] = useState<10 | 11 | 12>(12);
  const [exType, setExType] = useState<ExamType>("thptqg");
  const [exDuration, setExDuration] = useState(50);
  const [exPublished, setExPublished] = useState(true);

  const flash = useCallback((type: "ok" | "err", text: string) => {
    setToast({ type, text });
    window.setTimeout(() => {
      setToast((prev) => (prev?.text === text ? null : prev));
    }, 3500);
  }, []);

  const loadStats = useCallback(async () => {
    try {
      const data = await fetchAdminStats();
      setStats(data);
    } catch {
      // handled by tab fetch
    }
  }, []);

  const loadCurrentTab = useCallback(async () => {
    if (!user || user.role !== "admin") return;
    setLoading(true);
    try {
      await loadStats();
      if (activeTab === "users") {
        const list = await fetchAdminUsers({
          q: userSearch.trim() || undefined,
          role: userRoleFilter === "all" ? undefined : userRoleFilter,
          status: userStatusFilter,
        });
        setUsers(list);
      } else if (activeTab === "lessons") {
        const list = await fetchAdminLessons({
          q: lessonSearch.trim() || undefined,
          subject: lessonSubjectFilter === "all" ? undefined : lessonSubjectFilter,
          grade: lessonGradeFilter === "all" ? undefined : Number(lessonGradeFilter),
        });
        setLessons(list);
      } else if (activeTab === "exams") {
        const list = await fetchAdminExams({
          q: examSearch.trim() || undefined,
        });
        setExams(list);
      } else if (activeTab === "community") {
        const [resList, cmtList] = await Promise.all([
          fetchAdminCommunityResources({ q: communitySearch.trim() || undefined }),
          fetchAdminComments(),
        ]);
        setResources(resList);
        setComments(cmtList);
      }
    } catch (err) {
      flash("err", err instanceof Error ? err.message : "Không thể tải dữ liệu quản trị");
    } finally {
      setLoading(false);
    }
  }, [
    user,
    activeTab,
    userSearch,
    userRoleFilter,
    userStatusFilter,
    lessonSearch,
    lessonSubjectFilter,
    lessonGradeFilter,
    examSearch,
    communitySearch,
    loadStats,
    flash,
  ]);

  useEffect(() => {
    void loadCurrentTab();
  }, [loadCurrentTab]);

  // Access guard
  if (!user || user.role !== "admin") {
    return (
      <div className="max-w-2xl mx-auto px-4 py-12">
        <div className="glass-card-3d rounded-3xl p-8 text-center space-y-4">
          <div className="w-14 h-14 mx-auto rounded-2xl bg-rose-100 text-rose-600 flex items-center justify-center">
            <ShieldAlert className="w-7 h-7" />
          </div>
          <h1 className="font-display font-extrabold text-2xl text-slate-900">
            Khu vực dành riêng cho Quản trị viên (Admin)
          </h1>
          <p className="text-sm text-slate-600">
            Vui lòng đăng nhập bằng tài khoản Admin (
            <span className="font-mono font-semibold text-indigo-700">
              nguyensonmklc12356@gmail.com
            </span>
            ) để truy cập bảng điều khiển toàn quyền.
          </p>
          <div className="flex items-center justify-center gap-3 pt-2">
            <button
              type="button"
              onClick={onBack}
              className="px-4 py-2.5 rounded-xl bg-slate-100 hover:bg-slate-200 text-slate-700 text-sm font-bold inline-flex items-center gap-1.5"
            >
              <ArrowLeft className="w-4 h-4" />
              Về trang chủ
            </button>
            <button
              type="button"
              onClick={onOpenAuth}
              className="px-5 py-2.5 rounded-xl bg-gradient-to-r from-indigo-600 to-blue-600 text-white text-sm font-bold shadow-md hover:brightness-105"
            >
              Đăng nhập Admin
            </button>
          </div>
        </div>
      </div>
    );
  }

  // --- User Handlers ---
  const handleCreateUser = async (e: React.FormEvent) => {
    e.preventDefault();
    setBusy(true);
    try {
      await createAdminUser({
        email: newUserEmail.trim(),
        full_name: newUserName.trim(),
        role: newUserRole,
        grade: newUserGrade === "" ? null : newUserGrade,
        school: newUserSchool.trim() || null,
        province: newUserProvince.trim() || null,
      });
      setShowAddUser(false);
      setNewUserEmail("");
      setNewUserName("");
      setNewUserRole("student");
      setNewUserGrade("");
      setNewUserSchool("");
      setNewUserProvince("");
      flash("ok", "Đã tạo tài khoản mới thành công!");
      await loadCurrentTab();
    } catch (err) {
      flash("err", err instanceof Error ? err.message : "Tạo tài khoản thất bại");
    } finally {
      setBusy(false);
    }
  };

  const openEditUser = (u: AdminUserOut) => {
    setEditingUser(u);
    setEditUserName(u.full_name);
    setEditUserEmail(u.email);
    setEditUserRole(u.role);
    setEditUserGrade(u.grade ?? "");
    setEditUserSchool(u.school || "");
    setEditUserProvince(u.province || "");
  };

  const handleSaveEditUser = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!editingUser) return;
    setBusy(true);
    try {
      await updateAdminUser(editingUser.id, {
        full_name: editUserName.trim(),
        email: editUserEmail.trim(),
        role: editUserRole,
        grade: editUserGrade === "" ? null : editUserGrade,
        school: editUserSchool.trim() || null,
        province: editUserProvince.trim() || null,
      });
      setEditingUser(null);
      flash("ok", "Đã cập nhật thông tin tài khoản!");
      await loadCurrentTab();
    } catch (err) {
      flash("err", err instanceof Error ? err.message : "Cập nhật thất bại");
    } finally {
      setBusy(false);
    }
  };

  const handleConfirmBan = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!banTarget) return;
    setBusy(true);
    try {
      await banAdminUser(banTarget.id, banReason.trim() || undefined);
      setBanTarget(null);
      setBanReason("");
      flash("ok", `Đã khóa (Ban) tài khoản ${banTarget.email}`);
      await loadCurrentTab();
    } catch (err) {
      flash("err", err instanceof Error ? err.message : "Không thể ban tài khoản");
    } finally {
      setBusy(false);
    }
  };

  const handleUnban = async (u: AdminUserOut) => {
    setBusy(true);
    try {
      await unbanAdminUser(u.id);
      flash("ok", `Đã mở khóa (Unban) tài khoản ${u.email}`);
      await loadCurrentTab();
    } catch (err) {
      flash("err", err instanceof Error ? err.message : "Không thể mở khóa tài khoản");
    } finally {
      setBusy(false);
    }
  };

  const handleDeleteUser = async (u: AdminUserOut) => {
    if (!window.confirm(`Xóa vĩnh viễn tài khoản "${u.full_name}" (${u.email})? Thao tác không thể hoàn tác!`)) {
      return;
    }
    setBusy(true);
    try {
      await deleteAdminUser(u.id);
      flash("ok", `Đã xóa tài khoản ${u.email}`);
      await loadCurrentTab();
    } catch (err) {
      flash("err", err instanceof Error ? err.message : "Không thể xóa tài khoản");
    } finally {
      setBusy(false);
    }
  };

  // --- Lesson Handlers ---
  const openCreateLesson = () => {
    setEditingLesson(null);
    setLsSubject("physics");
    setLsGrade(11);
    setLsBook("ALL");
    setLsChapter("");
    setLsTitle("");
    setLsSummary("");
    setLsSimType("none");
    setLsTheory("");
    setShowLessonModal(true);
  };

  const openEditLesson = (ls: AdminLessonItemOut) => {
    setEditingLesson(ls);
    setLsSubject((ls.subject_id as SubjectId) || "physics");
    setLsGrade((ls.grade as 10 | 11 | 12) || 11);
    setLsBook((ls.book_series as BookSeries) || "ALL");
    setLsChapter(ls.chapter);
    setLsTitle(ls.title);
    setLsSummary(ls.summary);
    setLsSimType(ls.sim_type || "none");
    setLsTheory(ls.theory_markdown || "");
    setShowLessonModal(true);
  };

  const handleSaveLesson = async (e: React.FormEvent) => {
    e.preventDefault();
    setBusy(true);
    try {
      if (editingLesson) {
        await updateAdminLesson(editingLesson.id, {
          subject_id: lsSubject,
          grade: lsGrade,
          book_series: lsBook,
          chapter: lsChapter.trim(),
          title: lsTitle.trim(),
          summary: lsSummary.trim(),
          sim_type: lsSimType.trim() || "none",
          theory_markdown: lsTheory,
        });
        flash("ok", "Đã cập nhật bài học!");
      } else {
        await createAdminLesson({
          subject_id: lsSubject,
          grade: lsGrade,
          book_series: lsBook,
          chapter: lsChapter.trim(),
          title: lsTitle.trim(),
          summary: lsSummary.trim(),
          sim_type: lsSimType.trim() || "none",
          theory_markdown: lsTheory,
        });
        flash("ok", "Đã thêm bài học mới!");
      }
      setShowLessonModal(false);
      await loadCurrentTab();
    } catch (err) {
      flash("err", err instanceof Error ? err.message : "Lưu bài học thất bại");
    } finally {
      setBusy(false);
    }
  };

  const handleDeleteLesson = async (ls: AdminLessonItemOut) => {
    if (!window.confirm(`Xóa bài học "${ls.title}"? Toàn bộ bài tập & quiz đi kèm sẽ bị xóa!`)) {
      return;
    }
    setBusy(true);
    try {
      await deleteAdminLesson(ls.id);
      flash("ok", `Đã xóa bài học "${ls.title}"`);
      await loadCurrentTab();
    } catch (err) {
      flash("err", err instanceof Error ? err.message : "Không thể xóa bài học");
    } finally {
      setBusy(false);
    }
  };

  // --- Exam Handlers ---
  const openEditExam = (ex: AdminExamItemOut) => {
    setEditingExam(ex);
    setExTitle(ex.title);
    setExDesc(ex.description);
    setExSubject((ex.subject_id as SubjectId) || "math");
    setExGrade((ex.grade as 10 | 11 | 12) || 12);
    setExType((ex.exam_type as ExamType) || "thptqg");
    setExDuration(ex.duration_minutes);
    setExPublished(ex.is_published);
  };

  const handleSaveExam = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!editingExam) return;
    setBusy(true);
    try {
      await updateAdminExam(editingExam.id, {
        title: exTitle.trim(),
        description: exDesc.trim(),
        subject_id: exSubject,
        grade: exGrade,
        exam_type: exType,
        duration_minutes: exDuration,
        is_published: exPublished,
      });
      setEditingExam(null);
      flash("ok", "Đã cập nhật đề thi!");
      await loadCurrentTab();
    } catch (err) {
      flash("err", err instanceof Error ? err.message : "Cập nhật đề thi thất bại");
    } finally {
      setBusy(false);
    }
  };

  const handleToggleExamPublish = async (ex: AdminExamItemOut) => {
    setBusy(true);
    try {
      await updateAdminExam(ex.id, { is_published: !ex.is_published });
      flash("ok", ex.is_published ? "Đã ẩn đề thi" : "Đã công khai đề thi");
      await loadCurrentTab();
    } catch (err) {
      flash("err", err instanceof Error ? err.message : "Thao tác thất bại");
    } finally {
      setBusy(false);
    }
  };

  const handleDeleteExam = async (ex: AdminExamItemOut) => {
    if (!window.confirm(`Xóa vĩnh viễn đề thi "${ex.title}"?`)) return;
    setBusy(true);
    try {
      await deleteAdminExam(ex.id);
      flash("ok", `Đã xóa đề thi "${ex.title}"`);
      await loadCurrentTab();
    } catch (err) {
      flash("err", err instanceof Error ? err.message : "Không thể xóa đề thi");
    } finally {
      setBusy(false);
    }
  };

  // --- Community Handlers ---
  const handleToggleResourcePublish = async (res: AdminCommunityResourceItemOut) => {
    setBusy(true);
    try {
      await updateAdminCommunityResource(res.id, { is_published: !res.is_published });
      flash("ok", res.is_published ? "Đã ẩn học liệu cộng đồng" : "Đã hiện học liệu cộng đồng");
      await loadCurrentTab();
    } catch (err) {
      flash("err", err instanceof Error ? err.message : "Thao tác thất bại");
    } finally {
      setBusy(false);
    }
  };

  const handleDeleteResource = async (res: AdminCommunityResourceItemOut) => {
    if (!window.confirm(`Xóa vĩnh viễn học liệu "${res.title}"?`)) return;
    setBusy(true);
    try {
      await deleteAdminCommunityResource(res.id);
      flash("ok", `Đã xóa học liệu "${res.title}"`);
      await loadCurrentTab();
    } catch (err) {
      flash("err", err instanceof Error ? err.message : "Không thể xóa học liệu");
    } finally {
      setBusy(false);
    }
  };

  const handleToggleCommentStatus = async (cmt: AdminCommentItemOut) => {
    setBusy(true);
    try {
      const next = cmt.status === "resolved" ? "open" : "resolved";
      await updateAdminComment(cmt.id, next);
      flash("ok", next === "resolved" ? "Đã đánh dấu đã xử lý" : "Đã mở lại");
      await loadCurrentTab();
    } catch (err) {
      flash("err", err instanceof Error ? err.message : "Thao tác thất bại");
    } finally {
      setBusy(false);
    }
  };

  const handleDeleteComment = async (cmt: AdminCommentItemOut) => {
    if (!window.confirm("Xóa bình luận này?")) return;
    setBusy(true);
    try {
      await deleteAdminComment(cmt.id);
      flash("ok", "Đã xóa bình luận");
      await loadCurrentTab();
    } catch (err) {
      flash("err", err instanceof Error ? err.message : "Không thể xóa bình luận");
    } finally {
      setBusy(false);
    }
  };

  return (
    <div className="max-w-7xl mx-auto px-3.5 sm:px-7 py-5 sm:py-6 space-y-5 min-w-0">
      {/* Header */}
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div className="space-y-1">
          <div className="flex items-center gap-2 flex-wrap">
            <button
              type="button"
              onClick={onBack}
              className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-full pill-3d-glass text-xs font-bold text-[#0F2152]"
            >
              <ArrowLeft className="w-3.5 h-3.5 text-indigo-600" />
              Trang chủ
            </button>
            <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-amber-100 border border-amber-300 text-amber-900 text-xs font-extrabold">
              <Crown className="w-3.5 h-3.5 text-amber-600" />
              Super Admin · {user.email}
            </span>
          </div>
          <h1 className="font-display font-extrabold text-2xl sm:text-3xl text-[#0F2152] tracking-tight pt-1">
            Bảng điều khiển Quản trị viên
          </h1>
          <p className="text-xs sm:text-sm text-slate-600">
            Toàn quyền thêm, sửa, xóa, phân quyền, khóa/mở khóa (Ban/Unban) tài khoản và quản lý toàn bộ nội dung Sagedawn.
          </p>
        </div>

        <button
          type="button"
          onClick={() => void loadCurrentTab()}
          disabled={loading}
          className="inline-flex items-center gap-2 px-4 py-2 rounded-xl bg-white border border-indigo-200 text-xs font-bold text-indigo-700 hover:bg-indigo-50 shadow-xs disabled:opacity-50"
        >
          <RefreshCw className={`w-3.5 h-3.5 ${loading ? "animate-spin" : ""}`} />
          Làm mới
        </button>
      </div>

      {/* Toast */}
      {toast && (
        <div
          className={`p-3.5 rounded-2xl border text-xs font-bold flex items-center justify-between gap-2 shadow-sm ${
            toast.type === "ok"
              ? "bg-emerald-50 border-emerald-200 text-emerald-800"
              : "bg-rose-50 border-rose-200 text-rose-700"
          }`}
        >
          <div className="flex items-center gap-2">
            {toast.type === "ok" ? (
              <CheckCircle2 className="w-4 h-4 shrink-0 text-emerald-600" />
            ) : (
              <AlertTriangle className="w-4 h-4 shrink-0 text-rose-600" />
            )}
            <span>{toast.text}</span>
          </div>
          <button type="button" onClick={() => setToast(null)} className="p-1 hover:opacity-70">
            <X className="w-3.5 h-3.5" />
          </button>
        </div>
      )}

      {/* KPI Cards */}
      <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-3">
        {[
          {
            label: "Tổng tài khoản",
            value: stats?.total_users ?? "—",
            sub: `${stats?.admin_users ?? 0} admin · ${stats?.teacher_users ?? 0} GV`,
            color: "from-indigo-500 to-blue-600",
          },
          {
            label: "Đang bị khóa (Ban)",
            value: stats?.banned_users ?? "—",
            sub: `${stats?.active_users ?? 0} đang hoạt động`,
            color: "from-rose-500 to-pink-600",
          },
          {
            label: "Bài học SGK",
            value: stats?.total_lessons ?? "—",
            sub: "Toán · Lý · Hóa",
            color: "from-sky-500 to-cyan-600",
          },
          {
            label: "Đề thi THPTQG",
            value: stats?.total_exams ?? "—",
            sub: `${stats?.total_exam_attempts ?? 0} lượt thi`,
            color: "from-violet-500 to-purple-600",
          },
          {
            label: "Chợ học liệu",
            value: stats?.total_community_resources ?? "—",
            sub: "Tài nguyên chia sẻ",
            color: "from-emerald-500 to-teal-600",
          },
          {
            label: "Bình luận / Báo lỗi",
            value: stats?.total_comments ?? "—",
            sub: "Kiểm duyệt cộng đồng",
            color: "from-amber-500 to-orange-600",
          },
        ].map((kpi) => (
          <div
            key={kpi.label}
            className="glass-card-3d rounded-2xl p-3.5 flex flex-col justify-between gap-1"
          >
            <div className="text-[11px] font-bold text-slate-500">{kpi.label}</div>
            <div
              className={`font-display font-extrabold text-2xl bg-gradient-to-r ${kpi.color} bg-clip-text text-transparent`}
            >
              {kpi.value}
            </div>
            <div className="text-[10.5px] font-medium text-slate-500 truncate">{kpi.sub}</div>
          </div>
        ))}
      </div>

      {/* Tabs */}
      <div className="flex flex-wrap gap-2 p-1.5 rounded-2xl bg-white/80 border border-indigo-100 shadow-xs">
        {(
          [
            { id: "users", label: "Tài khoản & Phân quyền", icon: <Users className="w-4 h-4" /> },
            { id: "lessons", label: "Quản lý Bài học", icon: <BookOpen className="w-4 h-4" /> },
            { id: "exams", label: "Quản lý Đề thi", icon: <FileText className="w-4 h-4" /> },
            { id: "community", label: "Cộng đồng & Bình luận", icon: <Store className="w-4 h-4" /> },
          ] as const
        ).map((tab) => (
          <button
            key={tab.id}
            type="button"
            onClick={() => setActiveTab(tab.id)}
            className={`flex-1 min-w-[140px] py-2.5 px-3.5 rounded-xl text-xs sm:text-sm font-bold flex items-center justify-center gap-2 transition-all ${
              activeTab === tab.id
                ? "bg-gradient-to-r from-indigo-600 to-blue-600 text-white shadow-md"
                : "text-slate-600 hover:bg-indigo-50 hover:text-indigo-700"
            }`}
          >
            {tab.icon}
            <span>{tab.label}</span>
          </button>
        ))}
      </div>

      {/* TAB 1: USERS */}
      {activeTab === "users" && (
        <div className="glass-card-3d rounded-3xl p-4 sm:p-6 space-y-4">
          <div className="flex flex-wrap items-center justify-between gap-3">
            <div className="flex flex-wrap items-center gap-2 flex-1 min-w-[240px]">
              <div className="relative flex-1 min-w-[200px]">
                <Search className="w-4 h-4 text-slate-400 absolute left-3 top-1/2 -translate-y-1/2" />
                <input
                  type="text"
                  value={userSearch}
                  onChange={(e) => setUserSearch(e.target.value)}
                  placeholder="Tìm theo tên, email, trường..."
                  className="w-full pl-9 pr-3 py-2 rounded-xl border border-slate-200 bg-white text-xs sm:text-sm focus:outline-none focus:ring-2 focus:ring-indigo-200"
                />
              </div>
              <select
                value={userRoleFilter}
                onChange={(e) => setUserRoleFilter(e.target.value)}
                className="px-3 py-2 rounded-xl border border-slate-200 bg-white text-xs font-bold text-slate-700"
              >
                <option value="all">Mọi vai trò</option>
                <option value="admin">Admin</option>
                <option value="teacher">Giáo viên</option>
                <option value="student">Học sinh</option>
              </select>
              <select
                value={userStatusFilter}
                onChange={(e) => setUserStatusFilter(e.target.value as "all" | "active" | "banned")}
                className="px-3 py-2 rounded-xl border border-slate-200 bg-white text-xs font-bold text-slate-700"
              >
                <option value="all">Mọi trạng thái</option>
                <option value="active">Đang hoạt động</option>
                <option value="banned">Đã bị Ban</option>
              </select>
            </div>

            <button
              type="button"
              onClick={() => setShowAddUser(true)}
              className="inline-flex items-center gap-1.5 px-4 py-2 rounded-xl bg-gradient-to-r from-indigo-600 to-blue-600 text-white text-xs sm:text-sm font-bold shadow-md hover:brightness-105"
            >
              <UserPlus className="w-4 h-4" />
              Thêm tài khoản
            </button>
          </div>

          <div className="overflow-x-auto">
            <table className="w-full text-left border-collapse text-xs sm:text-sm">
              <thead>
                <tr className="border-b border-slate-200 text-[11px] uppercase tracking-wider text-slate-500">
                  <th className="py-2.5 px-3">Người dùng</th>
                  <th className="py-2.5 px-3">Vai trò</th>
                  <th className="py-2.5 px-3">Trạng thái</th>
                  <th className="py-2.5 px-3">Hoạt động</th>
                  <th className="py-2.5 px-3 text-right">Thao tác</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-100">
                {users.map((u) => {
                  const badge = ROLE_BADGE[u.role] || ROLE_BADGE.student;
                  return (
                    <tr key={u.id} className="hover:bg-indigo-50/40 transition-colors">
                      <td className="py-3 px-3">
                        <div className="flex items-center gap-2.5">
                          <div className="w-9 h-9 rounded-xl bg-gradient-to-br from-indigo-500 to-violet-600 text-white font-bold text-xs flex items-center justify-center shrink-0">
                            {u.full_name.slice(0, 2).toUpperCase()}
                          </div>
                          <div className="min-w-0">
                            <div className="font-bold text-slate-900 flex items-center gap-1.5 flex-wrap">
                              <span className="truncate">{u.full_name}</span>
                              {u.is_super_admin && (
                                <span className="inline-flex items-center gap-0.5 px-1.5 py-0.5 rounded-md bg-amber-100 text-amber-800 text-[10px] font-extrabold border border-amber-300">
                                  <Crown className="w-3 h-3" />
                                  Super Admin
                                </span>
                              )}
                            </div>
                            <div className="text-[11px] text-slate-500 truncate">{u.email}</div>
                            {(u.grade || u.school) && (
                              <div className="text-[10.5px] text-slate-400 truncate">
                                {u.grade ? `Lớp ${u.grade}` : ""}
                                {u.grade && u.school ? " · " : ""}
                                {u.school || ""}
                              </div>
                            )}
                          </div>
                        </div>
                      </td>
                      <td className="py-3 px-3">
                        <span
                          className={`inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-[11px] font-bold border ${badge.cls}`}
                        >
                          <Shield className="w-3 h-3" />
                          {badge.label}
                        </span>
                      </td>
                      <td className="py-3 px-3">
                        {u.is_active ? (
                          <span className="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full bg-emerald-50 text-emerald-700 border border-emerald-200 text-[11px] font-bold">
                            Hoạt động
                          </span>
                        ) : (
                          <div className="space-y-0.5">
                            <span className="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full bg-rose-100 text-rose-700 border border-rose-300 text-[11px] font-bold">
                              <Ban className="w-3 h-3" />
                              Đã Ban
                            </span>
                            {u.ban_reason && (
                              <div className="text-[10.5px] text-rose-600 max-w-[200px] truncate" title={u.ban_reason}>
                                {u.ban_reason}
                              </div>
                            )}
                          </div>
                        )}
                      </td>
                      <td className="py-3 px-3 text-[11px] text-slate-600">
                        <div>{u.exam_attempts_count} lượt thi · {u.community_resources_count} học liệu</div>
                        <div className="text-slate-400">Đăng nhập: {formatDate(u.last_login_at)}</div>
                      </td>
                      <td className="py-3 px-3">
                        <div className="flex items-center justify-end gap-1.5 flex-wrap">
                          <button
                            type="button"
                            disabled={busy}
                            onClick={() => openEditUser(u)}
                            className="px-2.5 py-1.5 rounded-lg bg-indigo-50 hover:bg-indigo-100 text-indigo-700 text-[11px] font-bold inline-flex items-center gap-1"
                          >
                            <Edit3 className="w-3.5 h-3.5" />
                            Sửa
                          </button>

                          {!u.is_super_admin && u.id !== user.id && (
                            <>
                              {u.is_active ? (
                                <button
                                  type="button"
                                  disabled={busy}
                                  onClick={() => {
                                    setBanTarget(u);
                                    setBanReason("");
                                  }}
                                  className="px-2.5 py-1.5 rounded-lg bg-amber-50 hover:bg-amber-100 text-amber-800 text-[11px] font-bold inline-flex items-center gap-1"
                                >
                                  <Ban className="w-3.5 h-3.5" />
                                  Ban
                                </button>
                              ) : (
                                <button
                                  type="button"
                                  disabled={busy}
                                  onClick={() => void handleUnban(u)}
                                  className="px-2.5 py-1.5 rounded-lg bg-emerald-50 hover:bg-emerald-100 text-emerald-700 text-[11px] font-bold inline-flex items-center gap-1"
                                >
                                  <Unlock className="w-3.5 h-3.5" />
                                  Mở khóa
                                </button>
                              )}

                              <button
                                type="button"
                                disabled={busy}
                                onClick={() => void handleDeleteUser(u)}
                                className="px-2.5 py-1.5 rounded-lg bg-rose-50 hover:bg-rose-100 text-rose-700 text-[11px] font-bold inline-flex items-center gap-1"
                              >
                                <Trash2 className="w-3.5 h-3.5" />
                                Xóa
                              </button>
                            </>
                          )}
                        </div>
                      </td>
                    </tr>
                  );
                })}
                {!loading && users.length === 0 && (
                  <tr>
                    <td colSpan={5} className="py-8 text-center text-slate-400 text-sm">
                      Không tìm thấy tài khoản nào phù hợp.
                    </td>
                  </tr>
                )}
              </tbody>
            </table>
          </div>
        </div>
      )}

      {/* TAB 2: LESSONS */}
      {activeTab === "lessons" && (
        <div className="glass-card-3d rounded-3xl p-4 sm:p-6 space-y-4">
          <div className="flex flex-wrap items-center justify-between gap-3">
            <div className="flex flex-wrap items-center gap-2 flex-1 min-w-[240px]">
              <div className="relative flex-1 min-w-[200px]">
                <Search className="w-4 h-4 text-slate-400 absolute left-3 top-1/2 -translate-y-1/2" />
                <input
                  type="text"
                  value={lessonSearch}
                  onChange={(e) => setLessonSearch(e.target.value)}
                  placeholder="Tìm bài học, chương..."
                  className="w-full pl-9 pr-3 py-2 rounded-xl border border-slate-200 bg-white text-xs sm:text-sm focus:outline-none focus:ring-2 focus:ring-indigo-200"
                />
              </div>
              <select
                value={lessonSubjectFilter}
                onChange={(e) => setLessonSubjectFilter(e.target.value)}
                className="px-3 py-2 rounded-xl border border-slate-200 bg-white text-xs font-bold text-slate-700"
              >
                <option value="all">Mọi môn</option>
                <option value="math">Toán học</option>
                <option value="physics">Vật lý</option>
                <option value="chemistry">Hóa học</option>
              </select>
              <select
                value={lessonGradeFilter}
                onChange={(e) => setLessonGradeFilter(e.target.value)}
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
              onClick={openCreateLesson}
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
                    onClick={() => openEditLesson(ls)}
                    className="px-3 py-1.5 rounded-lg bg-indigo-50 hover:bg-indigo-100 text-indigo-700 text-xs font-bold inline-flex items-center gap-1"
                  >
                    <Edit3 className="w-3.5 h-3.5" />
                    Sửa
                  </button>
                  <button
                    type="button"
                    disabled={busy}
                    onClick={() => void handleDeleteLesson(ls)}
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
      )}

      {/* TAB 3: EXAMS */}
      {activeTab === "exams" && (
        <div className="glass-card-3d rounded-3xl p-4 sm:p-6 space-y-4">
          <div className="relative max-w-md">
            <Search className="w-4 h-4 text-slate-400 absolute left-3 top-1/2 -translate-y-1/2" />
            <input
              type="text"
              value={examSearch}
              onChange={(e) => setExamSearch(e.target.value)}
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
                    onClick={() => void handleToggleExamPublish(ex)}
                    className="px-3 py-1.5 rounded-lg bg-slate-100 hover:bg-slate-200 text-slate-700 text-xs font-bold inline-flex items-center gap-1"
                  >
                    {ex.is_published ? <EyeOff className="w-3.5 h-3.5" /> : <Eye className="w-3.5 h-3.5" />}
                    {ex.is_published ? "Ẩn" : "Hiện"}
                  </button>
                  <button
                    type="button"
                    disabled={busy}
                    onClick={() => openEditExam(ex)}
                    className="px-3 py-1.5 rounded-lg bg-indigo-50 hover:bg-indigo-100 text-indigo-700 text-xs font-bold inline-flex items-center gap-1"
                  >
                    <Edit3 className="w-3.5 h-3.5" />
                    Sửa
                  </button>
                  <button
                    type="button"
                    disabled={busy}
                    onClick={() => void handleDeleteExam(ex)}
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
      )}

      {/* TAB 4: COMMUNITY & COMMENTS */}
      {activeTab === "community" && (
        <div className="glass-card-3d rounded-3xl p-4 sm:p-6 space-y-4">
          <div className="flex flex-wrap items-center justify-between gap-3">
            <div className="inline-flex rounded-xl bg-slate-100 p-1 gap-1">
              <button
                type="button"
                onClick={() => setCommunitySubTab("resources")}
                className={`px-3.5 py-1.5 rounded-lg text-xs font-bold inline-flex items-center gap-1.5 ${
                  communitySubTab === "resources"
                    ? "bg-white text-indigo-700 shadow-xs"
                    : "text-slate-600"
                }`}
              >
                <Store className="w-3.5 h-3.5" />
                Học liệu ({resources.length})
              </button>
              <button
                type="button"
                onClick={() => setCommunitySubTab("comments")}
                className={`px-3.5 py-1.5 rounded-lg text-xs font-bold inline-flex items-center gap-1.5 ${
                  communitySubTab === "comments"
                    ? "bg-white text-indigo-700 shadow-xs"
                    : "text-slate-600"
                }`}
              >
                <MessageSquare className="w-3.5 h-3.5" />
                Bình luận / Báo lỗi ({comments.length})
              </button>
            </div>

            {communitySubTab === "resources" && (
              <div className="relative flex-1 max-w-sm">
                <Search className="w-4 h-4 text-slate-400 absolute left-3 top-1/2 -translate-y-1/2" />
                <input
                  type="text"
                  value={communitySearch}
                  onChange={(e) => setCommunitySearch(e.target.value)}
                  placeholder="Tìm học liệu, tác giả..."
                  className="w-full pl-9 pr-3 py-2 rounded-xl border border-slate-200 bg-white text-xs sm:text-sm"
                />
              </div>
            )}
          </div>

          {communitySubTab === "resources" ? (
            <div className="space-y-2.5 max-h-[600px] overflow-y-auto pr-1">
              {resources.map((res) => (
                <div
                  key={res.id}
                  className="p-3.5 rounded-2xl bg-white/90 border border-slate-200 flex flex-wrap items-center justify-between gap-3"
                >
                  <div className="min-w-0 flex-1 space-y-0.5">
                    <div className="flex items-center gap-2 flex-wrap">
                      <span className="px-2 py-0.5 rounded-md bg-emerald-50 text-emerald-700 text-[10.5px] font-bold">
                        {SUBJECT_LABELS[res.subject_id] || res.subject_id} · Lớp {res.grade}
                      </span>
                      <span className="text-[11px] text-slate-500">
                        Tác giả: <b>{res.author_name || "Ẩn danh"}</b> · ★ {res.avg_rating} ({res.rating_count})
                      </span>
                      <span
                        className={`px-2 py-0.5 rounded-md text-[10.5px] font-bold ${
                          res.is_published
                            ? "bg-blue-50 text-blue-700"
                            : "bg-slate-200 text-slate-600"
                        }`}
                      >
                        {res.is_published ? "Đang hiện" : "Đang ẩn"}
                      </span>
                    </div>
                    <div className="font-bold text-sm text-slate-900">{res.title}</div>
                  </div>
                  <div className="flex items-center gap-1.5 shrink-0">
                    <button
                      type="button"
                      disabled={busy}
                      onClick={() => void handleToggleResourcePublish(res)}
                      className="px-3 py-1.5 rounded-lg bg-slate-100 hover:bg-slate-200 text-slate-700 text-xs font-bold inline-flex items-center gap-1"
                    >
                      {res.is_published ? <EyeOff className="w-3.5 h-3.5" /> : <Eye className="w-3.5 h-3.5" />}
                      {res.is_published ? "Ẩn" : "Hiện"}
                    </button>
                    <button
                      type="button"
                      disabled={busy}
                      onClick={() => void handleDeleteResource(res)}
                      className="px-3 py-1.5 rounded-lg bg-rose-50 hover:bg-rose-100 text-rose-700 text-xs font-bold inline-flex items-center gap-1"
                    >
                      <Trash2 className="w-3.5 h-3.5" />
                      Xóa
                    </button>
                  </div>
                </div>
              ))}
              {!loading && resources.length === 0 && (
                <div className="py-8 text-center text-slate-400 text-sm">Chưa có học liệu nào.</div>
              )}
            </div>
          ) : (
            <div className="space-y-2.5 max-h-[600px] overflow-y-auto pr-1">
              {comments.map((cmt) => (
                <div
                  key={cmt.id}
                  className="p-3.5 rounded-2xl bg-white/90 border border-slate-200 flex flex-wrap items-start justify-between gap-3"
                >
                  <div className="min-w-0 flex-1 space-y-1">
                    <div className="flex items-center gap-2 flex-wrap text-[11px]">
                      <span className="font-bold text-slate-900">{cmt.author_name}</span>
                      <span
                        className={`px-2 py-0.5 rounded-md font-bold ${
                          cmt.kind === "issue_report"
                            ? "bg-rose-50 text-rose-700"
                            : "bg-indigo-50 text-indigo-700"
                        }`}
                      >
                        {cmt.kind === "issue_report" ? "Báo lỗi" : "Bình luận"}
                      </span>
                      <span
                        className={`px-2 py-0.5 rounded-md font-bold ${
                          cmt.status === "resolved"
                            ? "bg-emerald-50 text-emerald-700"
                            : "bg-amber-50 text-amber-700"
                        }`}
                      >
                        {cmt.status === "resolved" ? "Đã xử lý" : "Đang mở"}
                      </span>
                      <span className="text-slate-400">trên "{cmt.resource_title}"</span>
                    </div>
                    <p className="text-xs text-slate-700 whitespace-pre-wrap">{cmt.body_markdown}</p>
                  </div>
                  <div className="flex items-center gap-1.5 shrink-0">
                    <button
                      type="button"
                      disabled={busy}
                      onClick={() => void handleToggleCommentStatus(cmt)}
                      className="px-2.5 py-1.5 rounded-lg bg-emerald-50 hover:bg-emerald-100 text-emerald-700 text-xs font-bold"
                    >
                      {cmt.status === "resolved" ? "Mở lại" : "Đã xử lý"}
                    </button>
                    <button
                      type="button"
                      disabled={busy}
                      onClick={() => void handleDeleteComment(cmt)}
                      className="px-2.5 py-1.5 rounded-lg bg-rose-50 hover:bg-rose-100 text-rose-700 text-xs font-bold inline-flex items-center gap-1"
                    >
                      <Trash2 className="w-3.5 h-3.5" />
                      Xóa
                    </button>
                  </div>
                </div>
              ))}
              {!loading && comments.length === 0 && (
                <div className="py-8 text-center text-slate-400 text-sm">Chưa có bình luận nào.</div>
              )}
            </div>
          )}
        </div>
      )}

      {/* MODAL: ADD USER */}
      {showAddUser && (
        <div className="fixed inset-0 z-50 bg-slate-900/60 backdrop-blur-xs flex items-center justify-center p-4">
          <form
            onSubmit={handleCreateUser}
            className="w-full max-w-md rounded-3xl bg-white border border-indigo-100 shadow-2xl p-6 space-y-4"
          >
            <div className="flex items-center justify-between">
              <h3 className="font-display font-extrabold text-lg text-slate-900">Thêm tài khoản mới</h3>
              <button type="button" onClick={() => setShowAddUser(false)} className="p-1.5 rounded-full bg-slate-100">
                <X className="w-4 h-4" />
              </button>
            </div>
            <div className="space-y-3">
              <label className="block space-y-1">
                <span className="text-xs font-bold text-slate-600">Email *</span>
                <input
                  type="email"
                  required
                  value={newUserEmail}
                  onChange={(e) => setNewUserEmail(e.target.value)}
                  placeholder="user@gmail.com"
                  className="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm"
                />
              </label>
              <label className="block space-y-1">
                <span className="text-xs font-bold text-slate-600">Họ và tên *</span>
                <input
                  type="text"
                  required
                  value={newUserName}
                  onChange={(e) => setNewUserName(e.target.value)}
                  placeholder="Nguyễn Văn A"
                  className="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm"
                />
              </label>
              <div className="grid grid-cols-2 gap-2.5">
                <label className="block space-y-1">
                  <span className="text-xs font-bold text-slate-600">Vai trò</span>
                  <select
                    value={newUserRole}
                    onChange={(e) => setNewUserRole(e.target.value as UserRole)}
                    className="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm"
                  >
                    <option value="student">Học sinh</option>
                    <option value="teacher">Giáo viên</option>
                    <option value="admin">Admin</option>
                  </select>
                </label>
                <label className="block space-y-1">
                  <span className="text-xs font-bold text-slate-600">Khối lớp</span>
                  <select
                    value={newUserGrade}
                    onChange={(e) =>
                      setNewUserGrade(e.target.value === "" ? "" : (Number(e.target.value) as 10 | 11 | 12))
                    }
                    className="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm"
                  >
                    <option value="">Không chọn</option>
                    <option value={10}>Lớp 10</option>
                    <option value={11}>Lớp 11</option>
                    <option value={12}>Lớp 12</option>
                  </select>
                </label>
              </div>
              <div className="grid grid-cols-2 gap-2.5">
                <input
                  type="text"
                  value={newUserSchool}
                  onChange={(e) => setNewUserSchool(e.target.value)}
                  placeholder="Trường học"
                  className="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm"
                />
                <input
                  type="text"
                  value={newUserProvince}
                  onChange={(e) => setNewUserProvince(e.target.value)}
                  placeholder="Tỉnh / Thành phố"
                  className="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm"
                />
              </div>
            </div>
            <div className="flex justify-end gap-2 pt-2">
              <button
                type="button"
                onClick={() => setShowAddUser(false)}
                className="px-4 py-2 rounded-xl bg-slate-100 text-xs font-bold text-slate-700"
              >
                Hủy
              </button>
              <button
                type="submit"
                disabled={busy}
                className="px-5 py-2 rounded-xl bg-indigo-600 text-white text-xs font-bold shadow-md disabled:opacity-50"
              >
                {busy ? "Đang tạo..." : "Tạo tài khoản"}
              </button>
            </div>
          </form>
        </div>
      )}

      {/* MODAL: EDIT USER */}
      {editingUser && (
        <div className="fixed inset-0 z-50 bg-slate-900/60 backdrop-blur-xs flex items-center justify-center p-4">
          <form
            onSubmit={handleSaveEditUser}
            className="w-full max-w-md rounded-3xl bg-white border border-indigo-100 shadow-2xl p-6 space-y-4"
          >
            <div className="flex items-center justify-between">
              <h3 className="font-display font-extrabold text-lg text-slate-900">Chỉnh sửa tài khoản</h3>
              <button type="button" onClick={() => setEditingUser(null)} className="p-1.5 rounded-full bg-slate-100">
                <X className="w-4 h-4" />
              </button>
            </div>
            <div className="space-y-3">
              <label className="block space-y-1">
                <span className="text-xs font-bold text-slate-600">Email</span>
                <input
                  type="email"
                  required
                  disabled={editingUser.is_super_admin}
                  value={editUserEmail}
                  onChange={(e) => setEditUserEmail(e.target.value)}
                  className="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm disabled:bg-slate-100"
                />
              </label>
              <label className="block space-y-1">
                <span className="text-xs font-bold text-slate-600">Họ và tên</span>
                <input
                  type="text"
                  required
                  value={editUserName}
                  onChange={(e) => setEditUserName(e.target.value)}
                  className="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm"
                />
              </label>
              <div className="grid grid-cols-2 gap-2.5">
                <label className="block space-y-1">
                  <span className="text-xs font-bold text-slate-600">Vai trò</span>
                  <select
                    disabled={editingUser.is_super_admin}
                    value={editUserRole}
                    onChange={(e) => setEditUserRole(e.target.value as UserRole)}
                    className="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm disabled:bg-slate-100"
                  >
                    <option value="student">Học sinh</option>
                    <option value="teacher">Giáo viên</option>
                    <option value="admin">Admin</option>
                  </select>
                </label>
                <label className="block space-y-1">
                  <span className="text-xs font-bold text-slate-600">Khối lớp</span>
                  <select
                    value={editUserGrade}
                    onChange={(e) =>
                      setEditUserGrade(e.target.value === "" ? "" : (Number(e.target.value) as 10 | 11 | 12))
                    }
                    className="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm"
                  >
                    <option value="">Không chọn</option>
                    <option value={10}>Lớp 10</option>
                    <option value={11}>Lớp 11</option>
                    <option value={12}>Lớp 12</option>
                  </select>
                </label>
              </div>
              <div className="grid grid-cols-2 gap-2.5">
                <input
                  type="text"
                  value={editUserSchool}
                  onChange={(e) => setEditUserSchool(e.target.value)}
                  placeholder="Trường học"
                  className="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm"
                />
                <input
                  type="text"
                  value={editUserProvince}
                  onChange={(e) => setEditUserProvince(e.target.value)}
                  placeholder="Tỉnh / Thành phố"
                  className="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm"
                />
              </div>
            </div>
            <div className="flex justify-end gap-2 pt-2">
              <button
                type="button"
                onClick={() => setEditingUser(null)}
                className="px-4 py-2 rounded-xl bg-slate-100 text-xs font-bold text-slate-700"
              >
                Hủy
              </button>
              <button
                type="submit"
                disabled={busy}
                className="px-5 py-2 rounded-xl bg-indigo-600 text-white text-xs font-bold shadow-md disabled:opacity-50"
              >
                {busy ? "Đang lưu..." : "Lưu thay đổi"}
              </button>
            </div>
          </form>
        </div>
      )}

      {/* MODAL: BAN USER */}
      {banTarget && (
        <div className="fixed inset-0 z-50 bg-slate-900/60 backdrop-blur-xs flex items-center justify-center p-4">
          <form
            onSubmit={handleConfirmBan}
            className="w-full max-w-md rounded-3xl bg-white border border-rose-200 shadow-2xl p-6 space-y-4"
          >
            <div className="flex items-center justify-between">
              <h3 className="font-display font-extrabold text-lg text-rose-700 flex items-center gap-2">
                <Ban className="w-5 h-5" />
                Khóa (Ban) tài khoản
              </h3>
              <button type="button" onClick={() => setBanTarget(null)} className="p-1.5 rounded-full bg-slate-100">
                <X className="w-4 h-4" />
              </button>
            </div>
            <p className="text-xs text-slate-600">
              Tài khoản <b>{banTarget.full_name}</b> ({banTarget.email}) sẽ bị đăng xuất và không thể đăng nhập lại cho đến khi được mở khóa.
            </p>
            <label className="block space-y-1">
              <span className="text-xs font-bold text-slate-600">Lý do khóa (tùy chọn)</span>
              <textarea
                rows={3}
                value={banReason}
                onChange={(e) => setBanReason(e.target.value)}
                placeholder="VD: Spam bình luận / vi phạm nội quy..."
                className="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm"
              />
            </label>
            <div className="flex justify-end gap-2 pt-1">
              <button
                type="button"
                onClick={() => setBanTarget(null)}
                className="px-4 py-2 rounded-xl bg-slate-100 text-xs font-bold text-slate-700"
              >
                Hủy
              </button>
              <button
                type="submit"
                disabled={busy}
                className="px-5 py-2 rounded-xl bg-rose-600 hover:bg-rose-700 text-white text-xs font-bold shadow-md disabled:opacity-50"
              >
                {busy ? "Đang khóa..." : "Xác nhận Ban"}
              </button>
            </div>
          </form>
        </div>
      )}

      {/* MODAL: ADD / EDIT LESSON */}
      {showLessonModal && (
        <div className="fixed inset-0 z-50 bg-slate-900/60 backdrop-blur-xs flex items-center justify-center p-4 overflow-y-auto">
          <form
            onSubmit={handleSaveLesson}
            className="w-full max-w-xl rounded-3xl bg-white border border-indigo-100 shadow-2xl p-6 space-y-3.5 my-auto"
          >
            <div className="flex items-center justify-between">
              <h3 className="font-display font-extrabold text-lg text-slate-900">
                {editingLesson ? "Chỉnh sửa bài học" : "Thêm bài học mới"}
              </h3>
              <button
                type="button"
                onClick={() => setShowLessonModal(false)}
                className="p-1.5 rounded-full bg-slate-100"
              >
                <X className="w-4 h-4" />
              </button>
            </div>
            <div className="grid grid-cols-3 gap-2.5">
              <select
                value={lsSubject}
                onChange={(e) => setLsSubject(e.target.value as SubjectId)}
                className="px-3 py-2 rounded-xl border border-slate-200 text-xs font-bold"
              >
                <option value="math">Toán học</option>
                <option value="physics">Vật lý</option>
                <option value="chemistry">Hóa học</option>
              </select>
              <select
                value={lsGrade}
                onChange={(e) => setLsGrade(Number(e.target.value) as 10 | 11 | 12)}
                className="px-3 py-2 rounded-xl border border-slate-200 text-xs font-bold"
              >
                <option value={10}>Lớp 10</option>
                <option value={11}>Lớp 11</option>
                <option value={12}>Lớp 12</option>
              </select>
              <select
                value={lsBook}
                onChange={(e) => setLsBook(e.target.value as BookSeries)}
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
              value={lsChapter}
              onChange={(e) => setLsChapter(e.target.value)}
              placeholder="Tên chương (VD: Chương I: Dao động)"
              className="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm"
            />
            <input
              type="text"
              required
              value={lsTitle}
              onChange={(e) => setLsTitle(e.target.value)}
              placeholder="Tiêu đề bài học *"
              className="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm"
            />
            <input
              type="text"
              value={lsSummary}
              onChange={(e) => setLsSummary(e.target.value)}
              placeholder="Tóm tắt ngắn"
              className="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm"
            />
            <input
              type="text"
              value={lsSimType}
              onChange={(e) => setLsSimType(e.target.value)}
              placeholder="Loại Lab (none, geometry_3d, spring_pendulum...)"
              className="w-full px-3 py-2 rounded-xl border border-slate-200 text-xs font-mono"
            />
            <textarea
              rows={5}
              value={lsTheory}
              onChange={(e) => setLsTheory(e.target.value)}
              placeholder="Nội dung lý thuyết (Markdown / LaTeX)..."
              className="w-full px-3 py-2 rounded-xl border border-slate-200 text-xs font-mono"
            />
            <div className="flex justify-end gap-2 pt-1">
              <button
                type="button"
                onClick={() => setShowLessonModal(false)}
                className="px-4 py-2 rounded-xl bg-slate-100 text-xs font-bold text-slate-700"
              >
                Hủy
              </button>
              <button
                type="submit"
                disabled={busy}
                className="px-5 py-2 rounded-xl bg-indigo-600 text-white text-xs font-bold shadow-md disabled:opacity-50"
              >
                {busy ? "Đang lưu..." : editingLesson ? "Cập nhật bài học" : "Tạo bài học"}
              </button>
            </div>
          </form>
        </div>
      )}

      {/* MODAL: EDIT EXAM */}
      {editingExam && (
        <div className="fixed inset-0 z-50 bg-slate-900/60 backdrop-blur-xs flex items-center justify-center p-4">
          <form
            onSubmit={handleSaveExam}
            className="w-full max-w-md rounded-3xl bg-white border border-indigo-100 shadow-2xl p-6 space-y-3.5"
          >
            <div className="flex items-center justify-between">
              <h3 className="font-display font-extrabold text-lg text-slate-900">Chỉnh sửa đề thi</h3>
              <button type="button" onClick={() => setEditingExam(null)} className="p-1.5 rounded-full bg-slate-100">
                <X className="w-4 h-4" />
              </button>
            </div>
            <input
              type="text"
              required
              value={exTitle}
              onChange={(e) => setExTitle(e.target.value)}
              placeholder="Tiêu đề đề thi"
              className="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm"
            />
            <textarea
              rows={3}
              value={exDesc}
              onChange={(e) => setExDesc(e.target.value)}
              placeholder="Mô tả đề thi"
              className="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm"
            />
            <div className="grid grid-cols-3 gap-2">
              <select
                value={exSubject}
                onChange={(e) => setExSubject(e.target.value as SubjectId)}
                className="px-2.5 py-2 rounded-xl border border-slate-200 text-xs font-bold"
              >
                <option value="math">Toán</option>
                <option value="physics">Lý</option>
                <option value="chemistry">Hóa</option>
              </select>
              <select
                value={exGrade}
                onChange={(e) => setExGrade(Number(e.target.value) as 10 | 11 | 12)}
                className="px-2.5 py-2 rounded-xl border border-slate-200 text-xs font-bold"
              >
                <option value={10}>Lớp 10</option>
                <option value={11}>Lớp 11</option>
                <option value={12}>Lớp 12</option>
              </select>
              <select
                value={exType}
                onChange={(e) => setExType(e.target.value as ExamType)}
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
                  value={exDuration}
                  onChange={(e) => setExDuration(Number(e.target.value))}
                  className="w-20 px-2.5 py-1.5 rounded-lg border border-slate-200 text-xs"
                />
              </label>
              <label className="inline-flex items-center gap-2 text-xs font-bold text-slate-700 cursor-pointer">
                <input
                  type="checkbox"
                  checked={exPublished}
                  onChange={(e) => setExPublished(e.target.checked)}
                />
                Công khai
              </label>
            </div>
            <div className="flex justify-end gap-2 pt-2">
              <button
                type="button"
                onClick={() => setEditingExam(null)}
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
      )}
    </div>
  );
};
