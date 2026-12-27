import { useCallback, useEffect, useState } from "react";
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
} from "../../api/admin";
import type {
  AdminCommentItemOut,
  AdminCommunityResourceItemOut,
  AdminExamItemOut,
  AdminExamUpdatePayload,
  AdminLessonCreatePayload,
  AdminLessonItemOut,
  AdminStatsOut,
  AdminUserCreatePayload,
  AdminUserOut,
  AdminUserUpdatePayload,
  UserOut,
} from "../../types";
import type { AdminTab } from "./constants";

export function useAdminDashboardData(user: UserOut | null) {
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

  const createUser = useCallback(
    async (payload: AdminUserCreatePayload): Promise<boolean> => {
      setBusy(true);
      try {
        await createAdminUser(payload);
        flash("ok", "Đã tạo tài khoản mới thành công!");
        await loadCurrentTab();
        return true;
      } catch (err) {
        flash("err", err instanceof Error ? err.message : "Tạo tài khoản thất bại");
        return false;
      } finally {
        setBusy(false);
      }
    },
    [flash, loadCurrentTab]
  );

  const saveEditUser = useCallback(
    async (userId: string, payload: AdminUserUpdatePayload): Promise<boolean> => {
      setBusy(true);
      try {
        await updateAdminUser(userId, payload);
        flash("ok", "Đã cập nhật thông tin tài khoản!");
        await loadCurrentTab();
        return true;
      } catch (err) {
        flash("err", err instanceof Error ? err.message : "Cập nhật thất bại");
        return false;
      } finally {
        setBusy(false);
      }
    },
    [flash, loadCurrentTab]
  );

  const confirmBanUser = useCallback(
    async (target: AdminUserOut, reason: string): Promise<boolean> => {
      setBusy(true);
      try {
        await banAdminUser(target.id, reason.trim() || undefined);
        flash("ok", `Đã khóa (Ban) tài khoản ${target.email}`);
        await loadCurrentTab();
        return true;
      } catch (err) {
        flash("err", err instanceof Error ? err.message : "Không thể ban tài khoản");
        return false;
      } finally {
        setBusy(false);
      }
    },
    [flash, loadCurrentTab]
  );

  const unbanUser = useCallback(
    async (u: AdminUserOut) => {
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
    },
    [flash, loadCurrentTab]
  );

  const removeUser = useCallback(
    async (u: AdminUserOut) => {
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
    },
    [flash, loadCurrentTab]
  );

  const saveLesson = useCallback(
    async (editingLessonId: string | null, payload: AdminLessonCreatePayload): Promise<boolean> => {
      setBusy(true);
      try {
        if (editingLessonId) {
          await updateAdminLesson(editingLessonId, payload);
          flash("ok", "Đã cập nhật bài học!");
        } else {
          await createAdminLesson(payload);
          flash("ok", "Đã thêm bài học mới!");
        }
        await loadCurrentTab();
        return true;
      } catch (err) {
        flash("err", err instanceof Error ? err.message : "Lưu bài học thất bại");
        return false;
      } finally {
        setBusy(false);
      }
    },
    [flash, loadCurrentTab]
  );

  const removeLesson = useCallback(
    async (ls: AdminLessonItemOut) => {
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
    },
    [flash, loadCurrentTab]
  );

  const saveExam = useCallback(
    async (examId: string, payload: AdminExamUpdatePayload): Promise<boolean> => {
      setBusy(true);
      try {
        await updateAdminExam(examId, payload);
        flash("ok", "Đã cập nhật đề thi!");
        await loadCurrentTab();
        return true;
      } catch (err) {
        flash("err", err instanceof Error ? err.message : "Cập nhật đề thi thất bại");
        return false;
      } finally {
        setBusy(false);
      }
    },
    [flash, loadCurrentTab]
  );

  const toggleExamPublish = useCallback(
    async (ex: AdminExamItemOut) => {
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
    },
    [flash, loadCurrentTab]
  );

  const removeExam = useCallback(
    async (ex: AdminExamItemOut) => {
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
    },
    [flash, loadCurrentTab]
  );

  const toggleResourcePublish = useCallback(
    async (res: AdminCommunityResourceItemOut) => {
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
    },
    [flash, loadCurrentTab]
  );

  const removeResource = useCallback(
    async (res: AdminCommunityResourceItemOut) => {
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
    },
    [flash, loadCurrentTab]
  );

  const toggleCommentStatus = useCallback(
    async (cmt: AdminCommentItemOut) => {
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
    },
    [flash, loadCurrentTab]
  );

  const removeComment = useCallback(
    async (cmt: AdminCommentItemOut) => {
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
    },
    [flash, loadCurrentTab]
  );

  return {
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
    dismissToast: () => setToast(null),
    loadCurrentTab,
    filters: {
      userSearch,
      setUserSearch,
      userRoleFilter,
      setUserRoleFilter,
      userStatusFilter,
      setUserStatusFilter,
      lessonSearch,
      setLessonSearch,
      lessonSubjectFilter,
      setLessonSubjectFilter,
      lessonGradeFilter,
      setLessonGradeFilter,
      examSearch,
      setExamSearch,
      communitySearch,
      setCommunitySearch,
    },
    actions: {
      createUser,
      saveEditUser,
      confirmBanUser,
      unbanUser,
      removeUser,
      saveLesson,
      removeLesson,
      saveExam,
      toggleExamPublish,
      removeExam,
      toggleResourcePublish,
      removeResource,
      toggleCommentStatus,
      removeComment,
    },
  };
}
