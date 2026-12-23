import React, { useEffect, useState } from "react";
import {
  Activity,
  AlertTriangle,
  Bookmark,
  CheckCircle2,
  ExternalLink,
  FileText,
  Flame,
  FlaskConical,
  GraduationCap,
  LogIn,
  LogOut,
  MapPin,
  School,
  Shield,
  Sparkles,
  Trophy,
  User as UserIcon,
  X,
} from "lucide-react";
import { fetchUserDashboard, resolveMediaUrl } from "../api/client";
import { useAuth } from "../context/AuthContext";
import { DashboardOut, GradeFilter, SimType, SubjectId } from "../types";

interface AuthProfileModalProps {
  isOpen: boolean;
  onClose: () => void;
  onGradeSync?: (grade: GradeFilter) => void;
  onOpenSimulation?: (simType: SimType, params?: Record<string, unknown> | null) => void;
  onOpenCommunity?: () => void;
  onOpenSubject?: (subjectId: SubjectId) => void;
  onOpenLesson?: (lessonId: string, mode?: "lesson" | "lab" | "practice") => void;
}

type ProfileTab = "profile" | "activity" | "saved";

function formatShortDate(iso: string | null | undefined): string {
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

export const AuthProfileModal: React.FC<AuthProfileModalProps> = ({
  isOpen,
  onClose,
  onGradeSync,
  onOpenSimulation,
  onOpenCommunity,
  onOpenSubject,
  onOpenLesson,
}) => {
  const {
    user,
    authConfig,
    authError,
    sessionVersion,
    clearAuthError,
    loginWithGoogle,
    loginDev,
    updateProfile,
    logout,
  } = useAuth();

  // Always default to "profile" ("Hồ sơ & Cài đặt") on open and after login
  const [activeTab, setActiveTab] = useState<ProfileTab>("profile");
  const [dashboard, setDashboard] = useState<DashboardOut | null>(null);
  const [loadingDashboard, setLoadingDashboard] = useState(false);

  // Dev login form state
  const [devName, setDevName] = useState("Học sinh Sagedawn");
  const [devEmail, setDevEmail] = useState("student@sagedawn.local");
  const [devRole, setDevRole] = useState<"student" | "teacher">("student");
  const [devGrade, setDevGrade] = useState<10 | 11 | 12>(12);

  // Profile edit form state
  const [fullName, setFullName] = useState("");
  const [grade, setGrade] = useState<10 | 11 | 12 | "">("");
  const [school, setSchool] = useState("");
  const [province, setProvince] = useState("");
  const [role, setRole] = useState<"student" | "teacher">("student");

  const [busy, setBusy] = useState(false);
  const [localMsg, setLocalMsg] = useState<string | null>(null);
  const [localErr, setLocalErr] = useState<string | null>(null);

  useEffect(() => {
    if (user) {
      setFullName(user.full_name || "");
      setGrade(user.grade ?? "");
      setSchool(user.school || "");
      setProvince(user.province || "");
      setRole(user.role === "teacher" ? "teacher" : "student");
    }
    setLocalMsg(null);
    setLocalErr(null);
  }, [user, isOpen]);

  // Ensure "Hồ sơ & Cài đặt" is ALWAYS active on open and right after user signs in
  useEffect(() => {
    if (isOpen) {
      setActiveTab("profile");
    }
  }, [isOpen, user?.id]);

  // Fetch user dashboard when signed in & modal open
  useEffect(() => {
    if (!isOpen || !user) {
      if (!user) setDashboard(null);
      return;
    }
    let active = true;
    setLoadingDashboard(true);
    fetchUserDashboard()
      .then((data) => {
        if (active) setDashboard(data);
      })
      .catch(() => {
        // ignore dashboard fetch errors inside modal
      })
      .finally(() => {
        if (active) setLoadingDashboard(false);
      });
    return () => {
      active = false;
    };
  }, [isOpen, user, sessionVersion]);

  if (!isOpen) return null;

  const handleDevSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setBusy(true);
    setLocalErr(null);
    setLocalMsg(null);
    clearAuthError();
    try {
      const logged = await loginDev({
        email: devEmail.trim() || undefined,
        full_name: devName.trim() || undefined,
        role: devRole,
        grade: devGrade,
      });
      setActiveTab("profile");
      if (logged.grade && onGradeSync) {
        onGradeSync(logged.grade);
      }
      setLocalMsg("Đăng nhập thành công! Dữ liệu luyện đề & tiến độ khách đã được đồng bộ.");
    } catch (err) {
      setLocalErr(err instanceof Error ? err.message : "Không thể đăng nhập thử (Dev)");
    } finally {
      setBusy(false);
    }
  };

  const handleProfileSave = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!fullName.trim()) {
      setLocalErr("Vui lòng nhập họ và tên");
      return;
    }
    setBusy(true);
    setLocalErr(null);
    setLocalMsg(null);
    try {
      const updated = await updateProfile({
        full_name: fullName.trim(),
        grade: grade === "" ? null : grade,
        school: school.trim() || null,
        province: province.trim() || null,
        ...(user?.role === "admin" ? {} : { role }),
      });
      if (updated.grade && onGradeSync) {
        onGradeSync(updated.grade);
      }
      setLocalMsg("Đã lưu hồ sơ học tập lên hệ thống.");
    } catch (err) {
      setLocalErr(err instanceof Error ? err.message : "Không thể cập nhật hồ sơ");
    } finally {
      setBusy(false);
    }
  };

  const handleLogout = async () => {
    setBusy(true);
    try {
      await logout();
      setDashboard(null);
      setLocalMsg(null);
      setLocalErr(null);
    } finally {
      setBusy(false);
    }
  };

  const initials = user
    ? user.full_name
        .trim()
        .split(/\s+/)
        .slice(-2)
        .map((p) => p[0]?.toUpperCase() || "")
        .join("") || "SD"
    : "HS";

  const streakDays = dashboard?.streak.current_streak ?? 0;
  const longestStreak = dashboard?.streak.longest_streak ?? 0;
  const overview = dashboard?.overview;

  return (
    <div
      className="fixed inset-0 z-50 bg-slate-900/60 backdrop-blur-xs flex items-center justify-center p-4 overflow-y-auto"
      onClick={(e) => {
        if (e.target === e.currentTarget) onClose();
      }}
    >
      <div
        className={`w-full ${
          user ? "max-w-xl" : "max-w-md"
        } max-h-[90vh] overflow-y-auto rounded-3xl bg-white border border-indigo-100 shadow-2xl p-4 sm:p-6 text-slate-900 space-y-5 my-auto min-w-0`}
      >
        {/* Modal Header */}
        <div className="flex items-center justify-between gap-3">
          <div className="flex items-center gap-3 min-w-0">
            {user?.avatar_url ? (
              <img
                src={user.avatar_url}
                alt={user.full_name}
                className="w-11 h-11 rounded-2xl object-cover border border-indigo-200 shrink-0"
              />
            ) : (
              <div className="w-11 h-11 rounded-2xl bg-gradient-to-br from-indigo-600 to-violet-600 text-white font-display font-extrabold text-sm flex items-center justify-center shadow-md shrink-0">
                {initials}
              </div>
            )}
            <div className="min-w-0">
              <h3 className="font-display font-extrabold text-lg text-slate-900 truncate">
                {user ? "Hồ sơ học tập" : "Đăng nhập Sagedawn"}
              </h3>
              <p className="text-xs text-slate-500 truncate">
                {user ? user.email : "Lưu tiến độ học & lịch sử luyện đề THPTQG"}
              </p>
            </div>
          </div>

          <button
            type="button"
            onClick={onClose}
            aria-label="Đóng cửa sổ tài khoản"
            className="p-2 rounded-full bg-slate-100 hover:bg-slate-200 text-slate-600 shrink-0"
          >
            <X className="w-4 h-4" />
          </button>
        </div>

        {(authError || localErr) && (
          <div className="p-3 rounded-xl bg-rose-50 border border-rose-200 text-xs font-medium text-rose-700">
            {localErr || authError}
          </div>
        )}

        {localMsg && (
          <div className="p-3 rounded-xl bg-emerald-50 border border-emerald-200 text-xs font-medium text-emerald-800 flex items-center gap-2">
            <CheckCircle2 className="w-4 h-4 text-emerald-600 shrink-0" />
            <span>{localMsg}</span>
          </div>
        )}

        {!user ? (
          <div className="space-y-4">
            {/* Google OAuth Button */}
            <div className="space-y-2">
              <button
                type="button"
                disabled={!authConfig.google_enabled || busy}
                onClick={loginWithGoogle}
                className={`w-full py-2.5 px-4 rounded-xl border text-sm font-bold flex items-center justify-center gap-2.5 transition-all ${
                  authConfig.google_enabled
                    ? "bg-white hover:bg-slate-50 border-slate-300 text-slate-800 shadow-xs"
                    : "bg-slate-50 border-slate-200 text-slate-400 cursor-not-allowed"
                }`}
              >
                <svg viewBox="0 0 24 24" className="w-4 h-4 shrink-0" aria-hidden="true">
                  <path
                    fill="#EA4335"
                    d="M12 10.2v3.9h5.4c-.2 1.3-1.5 3.9-5.4 3.9-3.3 0-6-2.7-6-6s2.7-6 6-6c1.9 0 3.1.8 3.8 1.5l2.6-2.5C16.7 3.5 14.6 2.5 12 2.5 6.8 2.5 2.5 6.8 2.5 12s4.3 9.5 9.5 9.5c5.5 0 9.1-3.8 9.1-9.2 0-.6-.1-1.1-.2-1.6H12z"
                  />
                </svg>
                Tiếp tục với Google
              </button>
              {!authConfig.google_enabled && (
                <p className="text-[11px] text-slate-500 text-center">
                  Google OAuth chưa cấu hình credentials trên môi trường này — hãy dùng đăng nhập thử (Dev) bên dưới.
                </p>
              )}
            </div>

            {authConfig.dev_login_enabled && (
              <form onSubmit={handleDevSubmit} className="pt-3 border-t border-slate-200 space-y-3">
                <div className="flex items-center justify-between">
                  <span className="inline-flex items-center gap-1.5 text-xs font-extrabold text-indigo-700">
                    <Sparkles className="w-3.5 h-3.5" />
                    Đăng nhập nhanh (Local / Dev Mode)
                  </span>
                  <span className="px-2 py-0.5 rounded-full bg-indigo-50 text-indigo-700 text-[10px] font-bold border border-indigo-200">
                    Dev Auth
                  </span>
                </div>

                <div className="space-y-2.5">
                  <label className="block space-y-1">
                    <span className="text-[11px] font-bold text-slate-600">Họ và tên</span>
                    <input
                      type="text"
                      value={devName}
                      onChange={(e) => setDevName(e.target.value)}
                      placeholder="VD: Nguyễn Minh Anh"
                      className="w-full px-3 py-2 rounded-xl border border-slate-200 bg-slate-50 focus:bg-white text-sm focus:outline-none focus:ring-2 focus:ring-indigo-200"
                    />
                  </label>

                  <label className="block space-y-1">
                    <span className="text-[11px] font-bold text-slate-600">Email thử nghiệm</span>
                    <input
                      type="email"
                      value={devEmail}
                      onChange={(e) => setDevEmail(e.target.value)}
                      placeholder="student@sagedawn.local"
                      className="w-full px-3 py-2 rounded-xl border border-slate-200 bg-slate-50 focus:bg-white text-sm focus:outline-none focus:ring-2 focus:ring-indigo-200"
                    />
                  </label>

                  <div className="grid grid-cols-1 sm:grid-cols-2 gap-2.5">
                    <label className="block space-y-1">
                      <span className="text-[11px] font-bold text-slate-600">Vai trò</span>
                      <select
                        value={devRole}
                        onChange={(e) => setDevRole(e.target.value as "student" | "teacher")}
                        className="w-full px-3 py-2 rounded-xl border border-slate-200 bg-slate-50 text-xs font-semibold"
                      >
                        <option value="student">Học sinh</option>
                        <option value="teacher">Giáo viên</option>
                      </select>
                    </label>
                    <label className="block space-y-1">
                      <span className="text-[11px] font-bold text-slate-600">Khối lớp</span>
                      <select
                        value={devGrade}
                        onChange={(e) => setDevGrade(Number(e.target.value) as 10 | 11 | 12)}
                        className="w-full px-3 py-2 rounded-xl border border-slate-200 bg-slate-50 text-xs font-semibold"
                      >
                        <option value={10}>Lớp 10</option>
                        <option value={11}>Lớp 11</option>
                        <option value={12}>Lớp 12</option>
                      </select>
                    </label>
                  </div>
                </div>

                <button
                  type="submit"
                  disabled={busy}
                  className="w-full py-2.5 rounded-xl bg-gradient-to-r from-indigo-600 to-blue-600 hover:brightness-105 text-white text-sm font-bold flex items-center justify-center gap-2 shadow-md disabled:opacity-50"
                >
                  <LogIn className="w-4 h-4" />
                  {busy ? "Đang đăng nhập..." : "Đăng nhập Dev & Đồng bộ dữ liệu"}
                </button>

                <button
                  type="button"
                  disabled={busy}
                  onClick={async () => {
                    setBusy(true);
                    setLocalErr(null);
                    setLocalMsg(null);
                    clearAuthError();
                    try {
                      await loginDev({
                        email: "nguyensonmklc12356@gmail.com",
                        full_name: "Nguyễn Sơn (Admin)",
                        grade: 11,
                      });
                      setActiveTab("profile");
                      setLocalMsg("Đã đăng nhập với quyền Super Admin!");
                    } catch (err) {
                      setLocalErr(err instanceof Error ? err.message : "Đăng nhập Admin thất bại");
                    } finally {
                      setBusy(false);
                    }
                  }}
                  className="w-full py-2 rounded-xl bg-amber-50 hover:bg-amber-100 border border-amber-300 text-amber-900 text-xs font-extrabold flex items-center justify-center gap-1.5 disabled:opacity-50"
                >
                  <Shield className="w-3.5 h-3.5 text-amber-600" />
                  Đăng nhập nhanh Super Admin (nguyensonmklc12356@gmail.com)
                </button>
              </form>
            )}
          </div>
        ) : (
          <div className="space-y-4">
            {/* Profile Tabs */}
            <div className="grid grid-cols-1 sm:grid-cols-3 gap-1.5 p-1 rounded-2xl bg-slate-100 border border-slate-200">
              {(
                [
                  { id: "profile", label: "Hồ sơ & Cài đặt", icon: <UserIcon className="w-3.5 h-3.5" /> },
                  { id: "activity", label: "Hoạt động & Điểm số", icon: <Activity className="w-3.5 h-3.5" /> },
                  { id: "saved", label: "Lab & Học liệu đã lưu", icon: <Bookmark className="w-3.5 h-3.5" /> },
                ] as const
              ).map((tab) => (
                <button
                  key={tab.id}
                  type="button"
                  onClick={() => setActiveTab(tab.id)}
                  className={`py-2 px-2 rounded-xl text-[11px] font-bold flex items-center justify-center gap-1.5 transition-all ${
                    activeTab === tab.id
                      ? "bg-white text-indigo-700 shadow-xs border border-indigo-100"
                      : "text-slate-600 hover:text-slate-900"
                  }`}
                >
                  {tab.icon}
                  <span className="truncate">{tab.label}</span>
                </button>
              ))}
            </div>

            {activeTab === "profile" && (
              <form onSubmit={handleProfileSave} className="space-y-3.5">
                <div className="flex items-center gap-2 flex-wrap">
                  <span className="inline-flex items-center gap-1 px-2.5 py-1 rounded-full bg-indigo-50 border border-indigo-200 text-indigo-700 text-[11px] font-bold">
                    <Shield className="w-3 h-3" />
                    {user.auth_provider === "google" ? "Google Account" : "Tài khoản Dev"}
                  </span>
                  <span className="inline-flex items-center gap-1 px-2.5 py-1 rounded-full bg-emerald-50 border border-emerald-200 text-emerald-700 text-[11px] font-bold">
                    {user.role === "teacher" ? "Giáo viên" : user.role === "admin" ? "Quản trị" : "Học sinh"}
                  </span>
                  <span className="inline-flex items-center gap-1 px-2.5 py-1 rounded-full bg-amber-50 border border-amber-200 text-amber-800 text-[11px] font-bold">
                    <Flame className="w-3 h-3 text-orange-500" />
                    Chuỗi {streakDays} ngày
                  </span>
                </div>

                <label className="block space-y-1">
                  <span className="text-[11px] font-bold text-slate-600 flex items-center gap-1">
                    <UserIcon className="w-3 h-3 text-indigo-500" />
                    Họ và tên
                  </span>
                  <input
                    type="text"
                    required
                    value={fullName}
                    onChange={(e) => setFullName(e.target.value)}
                    className="w-full px-3 py-2 rounded-xl border border-slate-200 bg-slate-50 focus:bg-white text-sm focus:outline-none focus:ring-2 focus:ring-indigo-200"
                  />
                </label>

                <div className="grid grid-cols-1 sm:grid-cols-2 gap-2.5">
                  <label className="block space-y-1">
                    <span className="text-[11px] font-bold text-slate-600 flex items-center gap-1">
                      <GraduationCap className="w-3 h-3 text-indigo-500" />
                      Khối lớp
                    </span>
                    <select
                      value={grade}
                      onChange={(e) =>
                        setGrade(e.target.value ? (Number(e.target.value) as 10 | 11 | 12) : "")
                      }
                      className="w-full px-3 py-2 rounded-xl border border-slate-200 bg-slate-50 text-xs font-semibold"
                    >
                      <option value="">Chưa chọn</option>
                      <option value={10}>Lớp 10</option>
                      <option value={11}>Lớp 11</option>
                      <option value={12}>Lớp 12</option>
                    </select>
                  </label>

                  <label className="block space-y-1">
                    <span className="text-[11px] font-bold text-slate-600">Vai trò</span>
                    <select
                      value={role}
                      onChange={(e) => setRole(e.target.value as "student" | "teacher")}
                      className="w-full px-3 py-2 rounded-xl border border-slate-200 bg-slate-50 text-xs font-semibold"
                    >
                      <option value="student">Học sinh</option>
                      <option value="teacher">Giáo viên</option>
                    </select>
                  </label>
                </div>

                <div className="grid grid-cols-1 sm:grid-cols-2 gap-2.5">
                  <label className="block space-y-1">
                    <span className="text-[11px] font-bold text-slate-600 flex items-center gap-1">
                      <School className="w-3 h-3 text-indigo-500" />
                      Trường THPT
                    </span>
                    <input
                      type="text"
                      value={school}
                      onChange={(e) => setSchool(e.target.value)}
                      placeholder="VD: THPT Chu Văn An"
                      className="w-full px-3 py-2 rounded-xl border border-slate-200 bg-slate-50 focus:bg-white text-xs focus:outline-none focus:ring-2 focus:ring-indigo-200"
                    />
                  </label>

                  <label className="block space-y-1">
                    <span className="text-[11px] font-bold text-slate-600 flex items-center gap-1">
                      <MapPin className="w-3 h-3 text-indigo-500" />
                      Tỉnh / Thành phố
                    </span>
                    <input
                      type="text"
                      value={province}
                      onChange={(e) => setProvince(e.target.value)}
                      placeholder="VD: Hà Nội"
                      className="w-full px-3 py-2 rounded-xl border border-slate-200 bg-slate-50 focus:bg-white text-xs focus:outline-none focus:ring-2 focus:ring-indigo-200"
                    />
                  </label>
                </div>

                <div className="pt-2 flex flex-wrap items-center gap-2.5">
                  <button
                    type="submit"
                    disabled={busy}
                    className="flex-1 py-2.5 rounded-xl bg-indigo-600 hover:bg-indigo-700 text-white text-xs font-bold shadow-sm disabled:opacity-50"
                  >
                    {busy ? "Đang lưu..." : "Lưu thay đổi hồ sơ"}
                  </button>
                  <button
                    type="button"
                    disabled={busy}
                    onClick={handleLogout}
                    className="px-4 py-2.5 rounded-xl border border-rose-200 bg-rose-50 hover:bg-rose-100 text-rose-700 text-xs font-bold inline-flex items-center gap-1.5"
                  >
                    <LogOut className="w-3.5 h-3.5" />
                    Đăng xuất
                  </button>
                </div>
              </form>
            )}

            {activeTab === "activity" && (
              <div className="space-y-4">
                <div className="grid grid-cols-1 sm:grid-cols-3 gap-2.5">
                  <div className="p-3 rounded-2xl bg-amber-50 border border-amber-200 min-w-0">
                    <div className="text-[11px] font-bold text-amber-800 flex items-center gap-1">
                      <Flame className="w-3.5 h-3.5 text-orange-500" />
                      Chuỗi học
                    </div>
                    <div className="font-display text-xl font-extrabold text-slate-900 mt-1">
                      {streakDays} ngày
                    </div>
                    <div className="text-[10.5px] text-amber-700">Kỷ lục: {longestStreak} ngày</div>
                  </div>
                  <div className="p-3 rounded-2xl bg-indigo-50 border border-indigo-200">
                    <div className="text-[11px] font-bold text-indigo-800 flex items-center gap-1">
                      <Trophy className="w-3.5 h-3.5 text-indigo-600" />
                      Điểm TB thi
                    </div>
                    <div className="font-display text-xl font-extrabold text-slate-900 mt-1">
                      {overview && overview.average_exam_score > 0
                        ? `${overview.average_exam_score}/10`
                        : "--"}
                    </div>
                    <div className="text-[10.5px] text-indigo-700">
                      Cao nhất: {overview?.best_exam_score ?? 0}/10
                    </div>
                  </div>
                  <div className="p-3 rounded-2xl bg-emerald-50 border border-emerald-200">
                    <div className="text-[11px] font-bold text-emerald-800">Bài hoàn thành</div>
                    <div className="font-display text-xl font-extrabold text-slate-900 mt-1">
                      {overview?.total_completed_lessons ?? 0}/{overview?.total_lessons ?? 0}
                    </div>
                    <div className="text-[10.5px] text-emerald-700">
                      {overview?.total_quiz_attempts ?? 0} lượt quiz
                    </div>
                  </div>
                </div>

                {/* Weak chapters */}
                <div className="space-y-2">
                  <h4 className="text-xs font-extrabold text-slate-700 flex items-center gap-1.5">
                    <AlertTriangle className="w-3.5 h-3.5 text-rose-500" />
                    Chương cần cải thiện (&lt; 75%)
                  </h4>
                  {dashboard?.weak_chapters?.length ? (
                    <div className="space-y-1.5">
                      {dashboard.weak_chapters.map((wc) => (
                        <div
                          key={`${wc.subject_id}-${wc.chapter}`}
                          className="p-2.5 rounded-xl bg-rose-50/70 border border-rose-200 flex items-center justify-between gap-2 text-xs"
                        >
                          <div className="min-w-0">
                            <div className="font-bold text-slate-900 truncate">{wc.chapter}</div>
                            <div className="text-[11px] text-rose-700">
                              {wc.subject_name} · {wc.accuracy_percent}% ({wc.attempts} lượt)
                            </div>
                          </div>
                          {onOpenSubject && (
                            <button
                              type="button"
                              onClick={() => {
                                onClose();
                                onOpenSubject(wc.subject_id);
                              }}
                              className="px-2.5 py-1 rounded-lg bg-white border border-rose-200 text-[11px] font-bold text-rose-700 shrink-0"
                            >
                              Ôn ngay
                            </button>
                          )}
                        </div>
                      ))}
                    </div>
                  ) : (
                    <div className="p-3 rounded-xl bg-slate-50 border border-slate-200 text-xs text-slate-500">
                      {loadingDashboard
                        ? "Đang tải phân tích chương yếu..."
                        : "Chưa có chương nào dưới ngưỡng 75%."}
                    </div>
                  )}
                </div>

                {/* Recent quizzes & exams */}
                <div className="space-y-2">
                  <h4 className="text-xs font-extrabold text-slate-700">
                    Lịch sử làm bài gần đây
                  </h4>
                  {dashboard &&
                  (dashboard.recent_exam_attempts.length > 0 ||
                    dashboard.recent_quiz_attempts.length > 0) ? (
                    <div className="space-y-1.5 max-h-48 overflow-y-auto pr-1">
                      {dashboard.recent_exam_attempts.slice(0, 4).map((ex) => (
                        <div
                          key={ex.attempt_id}
                          className="p-2.5 rounded-xl bg-indigo-50/50 border border-indigo-100 flex items-center justify-between text-xs"
                        >
                          <div className="min-w-0">
                            <div className="font-bold text-slate-900 truncate">{ex.exam_title}</div>
                            <div className="text-[11px] text-slate-500">
                              Thi thử · {formatShortDate(ex.submitted_at || ex.started_at)}
                            </div>
                          </div>
                          <span className="font-mono-num font-bold text-indigo-700 shrink-0 ml-2">
                            {ex.score !== null ? `${ex.score}/${ex.max_score}` : "Đang làm"}
                          </span>
                        </div>
                      ))}
                      {dashboard.recent_quiz_attempts.slice(0, 4).map((qz) => (
                        <button
                          key={qz.id}
                          type="button"
                          onClick={() => {
                            if (onOpenLesson) {
                              onClose();
                              onOpenLesson(qz.lesson_id, "practice");
                            }
                          }}
                          className="w-full text-left p-2.5 rounded-xl bg-slate-50 hover:bg-indigo-50/50 border border-slate-200 flex items-center justify-between text-xs"
                        >
                          <div className="min-w-0">
                            <div className="font-bold text-slate-900 truncate">{qz.lesson_title}</div>
                            <div className="text-[11px] text-slate-500">
                              Quiz · {formatShortDate(qz.submitted_at)}
                            </div>
                          </div>
                          <span className="font-mono-num font-bold text-emerald-700 shrink-0 ml-2">
                            {qz.score}/{qz.total} ({Math.round(qz.percentage)}%)
                          </span>
                        </button>
                      ))}
                    </div>
                  ) : (
                    <div className="p-3 rounded-xl bg-slate-50 border border-slate-200 text-xs text-slate-500">
                      {loadingDashboard ? "Đang tải lịch sử..." : "Chưa có lượt làm bài nào."}
                    </div>
                  )}
                </div>
              </div>
            )}

            {activeTab === "saved" && (
              <div className="space-y-4 max-h-[55vh] overflow-y-auto pr-1">
                {/* Saved Simulations */}
                <div className="space-y-2">
                  <div className="flex items-center justify-between">
                    <h4 className="text-xs font-extrabold text-slate-700 flex items-center gap-1.5">
                      <FlaskConical className="w-3.5 h-3.5 text-indigo-600" />
                      Lab đã lưu ({overview?.saved_simulations_count ?? 0})
                    </h4>
                  </div>
                  {dashboard?.saved_simulations?.length ? (
                    <div className="space-y-1.5">
                      {dashboard.saved_simulations.map((sim) => (
                        <button
                          key={sim.id}
                          type="button"
                          onClick={() => {
                            if (onOpenSimulation) {
                              onClose();
                              onOpenSimulation(sim.sim_type, sim.params_json);
                            }
                          }}
                          className="w-full text-left p-2.5 rounded-xl bg-indigo-50/50 hover:bg-indigo-100/70 border border-indigo-100 flex items-center justify-between gap-2 text-xs transition-colors"
                        >
                          <div className="min-w-0">
                            <div className="font-bold text-slate-900 truncate">{sim.title}</div>
                            <div className="text-[11px] text-slate-500 truncate">
                              {sim.sim_type} · {formatShortDate(sim.created_at)}
                            </div>
                          </div>
                          <span className="px-2.5 py-1 rounded-lg bg-white border border-indigo-200 text-[11px] font-bold text-indigo-700 shrink-0">
                            Mở Lab
                          </span>
                        </button>
                      ))}
                    </div>
                  ) : (
                    <div className="p-3 rounded-xl bg-slate-50 border border-slate-200 text-xs text-slate-500">
                      Chưa có kịch bản Lab cá nhân nào được lưu.
                    </div>
                  )}
                </div>

                {/* Bookmarks from Community */}
                <div className="space-y-2">
                  <h4 className="text-xs font-extrabold text-slate-700 flex items-center gap-1.5">
                    <Bookmark className="w-3.5 h-3.5 text-amber-500" />
                    Học liệu đã đánh dấu ({overview?.bookmarks_count ?? 0})
                  </h4>
                  {dashboard?.bookmarks?.length ? (
                    <div className="space-y-1.5">
                      {dashboard.bookmarks.map((bm) => (
                        <button
                          key={bm.id}
                          type="button"
                          onClick={() => {
                            if (onOpenCommunity) {
                              onClose();
                              onOpenCommunity();
                            }
                          }}
                          className="w-full text-left p-2.5 rounded-xl bg-amber-50/50 hover:bg-amber-100/60 border border-amber-200 flex items-center justify-between gap-2 text-xs transition-colors"
                        >
                          <div className="min-w-0">
                            <div className="font-bold text-slate-900 truncate">{bm.title}</div>
                            <div className="text-[11px] text-slate-500 truncate">
                              {bm.author_name} · {bm.resource_kind}
                            </div>
                          </div>
                          <span className="px-2.5 py-1 rounded-lg bg-white border border-amber-200 text-[11px] font-bold text-amber-800 shrink-0">
                            Chợ học liệu
                          </span>
                        </button>
                      ))}
                    </div>
                  ) : (
                    <div className="p-3 rounded-xl bg-slate-50 border border-slate-200 text-xs text-slate-500">
                      Chưa đánh dấu học liệu cộng đồng nào.
                    </div>
                  )}
                </div>

                {/* Personal Lesson Resources */}
                <div className="space-y-2">
                  <h4 className="text-xs font-extrabold text-slate-700 flex items-center gap-1.5">
                    <FileText className="w-3.5 h-3.5 text-emerald-600" />
                    Tài liệu cá nhân ({dashboard?.personal_resources?.length ?? 0})
                  </h4>
                  {dashboard?.personal_resources?.length ? (
                    <div className="space-y-1.5">
                      {dashboard.personal_resources.map((res) => (
                        <div
                          key={res.id}
                          className="p-2.5 rounded-xl bg-emerald-50/50 border border-emerald-200 flex items-center justify-between gap-2 text-xs"
                        >
                          <div className="min-w-0">
                            <div className="font-bold text-slate-900 truncate">{res.title}</div>
                            <div className="text-[11px] text-slate-500 truncate">
                              {res.resource_type.toUpperCase()} · {formatShortDate(res.created_at)}
                            </div>
                          </div>
                          <div className="flex items-center gap-1.5 shrink-0">
                            {res.file_url && (
                              <a
                                href={resolveMediaUrl(res.file_url)}
                                target="_blank"
                                rel="noreferrer"
                                className="px-2 py-1 rounded-lg bg-white border border-emerald-200 text-[11px] font-bold text-emerald-700 inline-flex items-center gap-1"
                              >
                                <ExternalLink className="w-3 h-3" />
                                Tải
                              </a>
                            )}
                            {onOpenLesson && (
                              <button
                                type="button"
                                onClick={() => {
                                  onClose();
                                  onOpenLesson(res.lesson_id, "lesson");
                                }}
                                className="px-2 py-1 rounded-lg bg-white border border-slate-200 text-[11px] font-bold text-slate-700"
                              >
                                Xem bài
                              </button>
                            )}
                          </div>
                        </div>
                      ))}
                    </div>
                  ) : (
                    <div className="p-3 rounded-xl bg-slate-50 border border-slate-200 text-xs text-slate-500">
                      Chưa tải lên ghi chú hoặc tài liệu cá nhân nào.
                    </div>
                  )}
                </div>
              </div>
            )}
          </div>
        )}
      </div>
    </div>
  );
};
