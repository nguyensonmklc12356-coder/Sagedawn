import React, { useState } from "react";
import {
  AlertTriangle,
  ArrowLeft,
  BookOpen,
  CheckCircle2,
  Crown,
  FileText,
  RefreshCw,
  ShieldAlert,
  Store,
  Users,
  X,
} from "lucide-react";
import { useAuth } from "../context/AuthContext";
import type { AdminExamItemOut, AdminLessonItemOut, AdminUserOut } from "../types";
import { AdminCommunityTab } from "./admin/AdminCommunityTab";
import { ExamEditorModal, LessonEditorModal } from "./admin/AdminContentModals";
import { AdminExamsTab } from "./admin/AdminExamsTab";
import { AdminLessonsTab } from "./admin/AdminLessonsTab";
import { AddUserModal, BanUserModal, EditUserModal } from "./admin/AdminUserModals";
import { AdminUsersTab } from "./admin/AdminUsersTab";
import { useAdminDashboardData } from "./admin/useAdminDashboardData";

interface AdminDashboardViewProps {
  onBack: () => void;
  onOpenAuth: () => void;
}

export const AdminDashboardView: React.FC<AdminDashboardViewProps> = ({
  onBack,
  onOpenAuth,
}) => {
  const { user } = useAuth();
  const {
    activeTab,
    setActiveTab,
    communitySubTab,
    setCommunitySubTab,
    stats,
    users,
    lessons,
    exams,
    resources,
    comments,
    loading,
    busy,
    toast,
    dismissToast,
    loadCurrentTab,
    filters,
    actions,
  } = useAdminDashboardData(user);

  const [showAddUser, setShowAddUser] = useState(false);
  const [editingUser, setEditingUser] = useState<AdminUserOut | null>(null);
  const [banTarget, setBanTarget] = useState<AdminUserOut | null>(null);

  const [showLessonModal, setShowLessonModal] = useState(false);
  const [editingLesson, setEditingLesson] = useState<AdminLessonItemOut | null>(null);

  const [editingExam, setEditingExam] = useState<AdminExamItemOut | null>(null);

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
            Vui lòng đăng nhập bằng tài khoản Quản trị viên được cấp quyền để truy cập bảng điều khiển.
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
          <button type="button" onClick={dismissToast} className="p-1 hover:opacity-70">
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

      {activeTab === "users" && (
        <AdminUsersTab
          currentUserId={user.id}
          users={users}
          loading={loading}
          busy={busy}
          search={filters.userSearch}
          roleFilter={filters.userRoleFilter}
          statusFilter={filters.userStatusFilter}
          onSearchChange={filters.setUserSearch}
          onRoleFilterChange={filters.setUserRoleFilter}
          onStatusFilterChange={filters.setUserStatusFilter}
          onAddUser={() => setShowAddUser(true)}
          onEditUser={setEditingUser}
          onBanUser={setBanTarget}
          onUnbanUser={(u) => void actions.unbanUser(u)}
          onDeleteUser={(u) => void actions.removeUser(u)}
        />
      )}

      {activeTab === "lessons" && (
        <AdminLessonsTab
          lessons={lessons}
          loading={loading}
          busy={busy}
          search={filters.lessonSearch}
          subjectFilter={filters.lessonSubjectFilter}
          gradeFilter={filters.lessonGradeFilter}
          onSearchChange={filters.setLessonSearch}
          onSubjectFilterChange={filters.setLessonSubjectFilter}
          onGradeFilterChange={filters.setLessonGradeFilter}
          onCreateLesson={() => {
            setEditingLesson(null);
            setShowLessonModal(true);
          }}
          onEditLesson={(ls) => {
            setEditingLesson(ls);
            setShowLessonModal(true);
          }}
          onDeleteLesson={(ls) => void actions.removeLesson(ls)}
        />
      )}

      {activeTab === "exams" && (
        <AdminExamsTab
          exams={exams}
          loading={loading}
          busy={busy}
          search={filters.examSearch}
          onSearchChange={filters.setExamSearch}
          onTogglePublish={(ex) => void actions.toggleExamPublish(ex)}
          onEditExam={setEditingExam}
          onDeleteExam={(ex) => void actions.removeExam(ex)}
        />
      )}

      {activeTab === "community" && (
        <AdminCommunityTab
          subTab={communitySubTab}
          onSubTabChange={setCommunitySubTab}
          resources={resources}
          comments={comments}
          loading={loading}
          busy={busy}
          search={filters.communitySearch}
          onSearchChange={filters.setCommunitySearch}
          onToggleResourcePublish={(res) => void actions.toggleResourcePublish(res)}
          onDeleteResource={(res) => void actions.removeResource(res)}
          onToggleCommentStatus={(cmt) => void actions.toggleCommentStatus(cmt)}
          onDeleteComment={(cmt) => void actions.removeComment(cmt)}
        />
      )}

      {showAddUser && (
        <AddUserModal
          busy={busy}
          onClose={() => setShowAddUser(false)}
          onSubmit={actions.createUser}
        />
      )}

      {editingUser && (
        <EditUserModal
          key={editingUser.id}
          user={editingUser}
          busy={busy}
          onClose={() => setEditingUser(null)}
          onSubmit={actions.saveEditUser}
        />
      )}

      {banTarget && (
        <BanUserModal
          key={banTarget.id}
          target={banTarget}
          busy={busy}
          onClose={() => setBanTarget(null)}
          onSubmit={actions.confirmBanUser}
        />
      )}

      {showLessonModal && (
        <LessonEditorModal
          key={editingLesson?.id ?? "new"}
          lesson={editingLesson}
          busy={busy}
          onClose={() => setShowLessonModal(false)}
          onSubmit={actions.saveLesson}
        />
      )}

      {editingExam && (
        <ExamEditorModal
          key={editingExam.id}
          exam={editingExam}
          busy={busy}
          onClose={() => setEditingExam(null)}
          onSubmit={actions.saveExam}
        />
      )}
    </div>
  );
};
