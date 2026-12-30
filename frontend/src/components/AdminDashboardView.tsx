import React, { useState } from "react";
import {
  AlertTriangle,
  ArrowLeft,
  Ban,
  BookOpen,
  CheckCircle2,
  Crown,
  FileText,
  MessageSquare,
  Plus,
  RefreshCw,
  ShieldAlert,
  Store,
  UserPlus,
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
      <div className="dawn-wrap dawn-inner flex items-center justify-center min-h-[65vh]">
        <div className="dp-card max-w-lg w-full p-8 sm:p-10 text-center space-y-4">
          <div className="w-14 h-14 mx-auto rounded-2xl bg-[#ffe5df] text-[#c23346] flex items-center justify-center">
            <ShieldAlert size={26} />
          </div>
          <h1 className="dp-h2 text-2xl">
            Khu vực dành riêng cho Quản trị viên (Admin)
          </h1>
          <p className="dp-subtitle">
            Vui lòng đăng nhập bằng tài khoản Quản trị viên được cấp quyền để truy cập trung tâm công cụ quản trị.
          </p>
          <div className="flex flex-wrap items-center justify-center gap-3 pt-2">
            <button type="button" onClick={onBack} className="dp-btn-ghost">
              <ArrowLeft size={15} />
              Về trang chủ
            </button>
            <button type="button" onClick={onOpenAuth} className="dp-btn-primary">
              Đăng nhập Admin
            </button>
          </div>
        </div>
      </div>
    );
  }

  const kpiCards = [
    {
      label: "Tổng tài khoản",
      value: stats?.total_users ?? "—",
      sub: `${stats?.admin_users ?? 0} admin · ${stats?.teacher_users ?? 0} GV`,
      icon: <Users size={16} />,
      tintBg: "#eceeff",
      tintColor: "#414ee8",
    },
    {
      label: "Đang bị khóa",
      value: stats?.banned_users ?? "—",
      sub: `${stats?.active_users ?? 0} đang hoạt động`,
      icon: <Ban size={16} />,
      tintBg: "#ffe8ec",
      tintColor: "#c23346",
    },
    {
      label: "Bài học SGK",
      value: stats?.total_lessons ?? "—",
      sub: "Toán · Vật lí · Hóa học",
      icon: <BookOpen size={16} />,
      tintBg: "#e0efff",
      tintColor: "#1a5cb8",
    },
    {
      label: "Đề thi THPTQG",
      value: stats?.total_exams ?? "—",
      sub: `${stats?.total_exam_attempts ?? 0} lượt thi`,
      icon: <FileText size={16} />,
      tintBg: "#efe8ff",
      tintColor: "#6338c4",
    },
    {
      label: "Chợ học liệu",
      value: stats?.total_community_resources ?? "—",
      sub: "Tài nguyên chia sẻ",
      icon: <Store size={16} />,
      tintBg: "#dcf7f2",
      tintColor: "#0f7d71",
    },
    {
      label: "Bình luận / Báo lỗi",
      value: stats?.total_comments ?? "—",
      sub: "Kiểm duyệt cộng đồng",
      icon: <MessageSquare size={16} />,
      tintBg: "#ffefc6",
      tintColor: "#a86207",
    },
  ];

  return (
    <div className="dawn-wrap dawn-inner space-y-6" data-testid="admin-dashboard-view">
      {/* Dawn Admin Hero */}
      <section className="dawn-admin-hero space-y-5">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <div className="flex flex-wrap items-center gap-3">
            <button type="button" onClick={onBack} className="study-back !p-0">
              <ArrowLeft size={16} />
              Trang chủ
            </button>
            <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-[#fff4d1] border border-[#e9bc4f] text-[#7c4805] text-xs font-bold">
              <Crown size={13} />
              Super Admin · {user.email}
            </span>
          </div>

          <div className="flex flex-wrap items-center gap-2">
            <button
              type="button"
              onClick={() => void loadCurrentTab()}
              disabled={loading}
              className="dp-btn-ghost text-xs"
            >
              <RefreshCw size={14} className={loading ? "animate-spin" : ""} />
              Làm mới
            </button>
            <button
              type="button"
              onClick={() => {
                setActiveTab("users");
                setShowAddUser(true);
              }}
              className="dp-btn-ghost text-xs"
            >
              <UserPlus size={14} className="text-[#414ee8]" />
              Thêm tài khoản
            </button>
            <button
              type="button"
              onClick={() => {
                setActiveTab("lessons");
                setEditingLesson(null);
                setShowLessonModal(true);
              }}
              className="dp-btn-primary text-xs py-2.5 px-4"
            >
              <Plus size={14} />
              Thêm bài học
            </button>
          </div>
        </div>

        <div className="space-y-1.5 max-w-2xl">
          <h1 className="dp-title">Bảng điều khiển Quản trị viên</h1>
          <p className="dp-subtitle">
            Trung tâm công cụ quản trị toàn bộ tài khoản, phân quyền, nội dung bài học, đề thi và kiểm duyệt cộng đồng Sagedawn.
          </p>
        </div>
      </section>

      {/* Toast */}
      {toast && (
        <div
          className={`p-3.5 rounded-2xl border text-xs sm:text-sm font-semibold flex items-center justify-between gap-2 ${
            toast.type === "ok"
              ? "bg-emerald-50 border-emerald-200 text-emerald-800"
              : "bg-rose-50 border-rose-200 text-rose-700"
          }`}
        >
          <div className="flex items-center gap-2">
            {toast.type === "ok" ? (
              <CheckCircle2 size={16} className="shrink-0 text-emerald-600" />
            ) : (
              <AlertTriangle size={16} className="shrink-0 text-rose-600" />
            )}
            <span>{toast.text}</span>
          </div>
          <button
            type="button"
            onClick={dismissToast}
            aria-label="Đóng thông báo"
            className="p-1 hover:opacity-70"
          >
            <X size={15} />
          </button>
        </div>
      )}

      {/* Calm 6-KPI Strip */}
      <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-3">
        {kpiCards.map((kpi) => (
          <div key={kpi.label} className="dp-card p-4 flex flex-col justify-between gap-2">
            <div className="flex items-center justify-between gap-2">
              <span className="text-[11px] font-bold text-[#52607a] truncate">{kpi.label}</span>
              <span
                className="w-7 h-7 rounded-lg flex items-center justify-center shrink-0"
                style={{ background: kpi.tintBg, color: kpi.tintColor }}
              >
                {kpi.icon}
              </span>
            </div>
            <div className="font-mono-num font-extrabold text-2xl text-[#182449]">{kpi.value}</div>
            <div className="text-[11px] text-[#64708c] truncate">{kpi.sub}</div>
          </div>
        ))}
      </div>

      {/* Dedicated Tool Tabs */}
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div className="dp-tabs" role="tablist" aria-label="Công cụ quản trị">
          {(
            [
              { id: "users", label: "Tài khoản & Phân quyền", count: stats?.total_users, icon: <Users size={15} /> },
              { id: "lessons", label: "Quản lý Bài học", count: stats?.total_lessons, icon: <BookOpen size={15} /> },
              { id: "exams", label: "Quản lý Đề thi", count: stats?.total_exams, icon: <FileText size={15} /> },
              { id: "community", label: "Cộng đồng & Bình luận", count: stats?.total_community_resources, icon: <Store size={15} /> },
            ] as const
          ).map((tab) => (
            <button
              key={tab.id}
              type="button"
              role="tab"
              aria-selected={activeTab === tab.id}
              onClick={() => setActiveTab(tab.id)}
            >
              {tab.icon}
              <span>{tab.label}</span>
              {typeof tab.count === "number" && (
                <span className="text-[11px] px-1.5 py-0.5 rounded-md bg-[#eceefa] text-[#455070] font-mono-num">
                  {tab.count}
                </span>
              )}
            </button>
          ))}
        </div>
      </div>

      {/* Active Admin Tool Panel */}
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
