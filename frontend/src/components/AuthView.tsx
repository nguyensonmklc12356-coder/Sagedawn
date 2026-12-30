import React, { useState } from "react";
import { ArrowLeft, CheckCircle2, LogIn, LogOut, Sparkles, UserRound } from "lucide-react";
import { resolveMediaUrl } from "../api/client";
import { useAuth } from "../context/AuthContext";
import { useLanguage } from "../context/LanguageContext";
import type { GradeFilter } from "../types";
import { DawnBrand } from "./layout/DawnHeader";

interface AuthViewProps {
  onBack: () => void;
  onSuccess: () => void;
  onOpenProfile: () => void;
  onGradeSync?: (grade: GradeFilter) => void;
}

export const AuthView: React.FC<AuthViewProps> = ({
  onBack,
  onSuccess,
  onOpenProfile,
  onGradeSync,
}) => {
  const { user, authConfig, authError, clearAuthError, loginWithGoogle, loginDev, logout } =
    useAuth();
  const { t } = useLanguage();

  const [showDevForm, setShowDevForm] = useState(false);
  const [devName, setDevName] = useState("Học sinh Sagedawn");
  const [devEmail, setDevEmail] = useState("");
  const [devRole, setDevRole] = useState<"student" | "teacher">("student");
  const [devGrade, setDevGrade] = useState<10 | 11 | 12>(11);
  const [busy, setBusy] = useState(false);
  const [localErr, setLocalErr] = useState<string | null>(null);
  const [localMsg, setLocalMsg] = useState<string | null>(null);

  const isDevLoginVisible = Boolean(import.meta.env.DEV && authConfig.dev_login_enabled);

  const handleDevSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!isDevLoginVisible) return;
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
      if (logged.grade && onGradeSync) {
        onGradeSync(logged.grade);
      }
      setLocalMsg(t("Đăng nhập thành công!", "Signed in successfully!"));
      onSuccess();
    } catch (err) {
      setLocalErr(err instanceof Error ? err.message : t("Không thể đăng nhập", "Sign-in failed"));
    } finally {
      setBusy(false);
    }
  };

  const handleLogout = async () => {
    setBusy(true);
    try {
      await logout();
      setLocalMsg(null);
      setLocalErr(null);
    } finally {
      setBusy(false);
    }
  };

  const avatarSrc = user?.avatar_url ? resolveMediaUrl(user.avatar_url) : "";
  const initials = user
    ? user.full_name
        .trim()
        .split(/\s+/)
        .slice(-2)
        .map((p) => p[0]?.toUpperCase() || "")
        .join("") || "SD"
    : "SD";

  return (
    <div className="dawn-auth-page" data-testid="auth-view">
      <div className="dawn-auth-box">
        <div className="flex items-center justify-between gap-3">
          <DawnBrand />
          <button type="button" onClick={onBack} className="study-back !p-0">
            <ArrowLeft size={15} />
            {t("Quay lại", "Back")}
          </button>
        </div>

        {!user ? (
          <>
            <h1>
              {t("Đăng nhập ", "Sign in to ")}
              <em>Sagedawn</em>
            </h1>
            <p className="dp-subtitle mt-2.5">
              {t(
                "Lưu tiến độ bài học, chuỗi ngày học và lịch sử luyện đề của bạn.",
                "Save your study progress, daily streak, and exam history."
              )}
            </p>

            {(authError || localErr) && (
              <div className="mt-5 p-3 rounded-xl bg-rose-50 border border-rose-200 text-xs font-medium text-rose-700">
                {localErr || authError}
              </div>
            )}

            {localMsg && (
              <div className="mt-5 p-3 rounded-xl bg-emerald-50 border border-emerald-200 text-xs font-medium text-emerald-800 flex items-center gap-2">
                <CheckCircle2 className="w-4 h-4 text-emerald-600 shrink-0" />
                <span>{localMsg}</span>
              </div>
            )}

            <div className="mt-7 space-y-3">
              <button
                type="button"
                disabled={!authConfig.google_enabled || busy}
                onClick={loginWithGoogle}
                className="dawn-google-btn"
              >
                <svg viewBox="0 0 24 24" className="w-5 h-5 shrink-0" aria-hidden="true">
                  <path
                    fill="#EA4335"
                    d="M12 5.4c1.6 0 3.1.6 4.2 1.6l3.1-3.1C17.4 2.1 14.9 1 12 1 7.7 1 4 3.5 2.2 7.1l3.6 2.8C6.7 7.3 9.1 5.4 12 5.4z"
                  />
                  <path
                    fill="#4285F4"
                    d="M23.5 12.3c0-.8-.1-1.6-.2-2.3H12v4.5h6.5c-.3 1.5-1.1 2.8-2.4 3.6l3.7 2.9c2.2-2 3.7-5 3.7-8.7z"
                  />
                  <path
                    fill="#FBBC05"
                    d="M5.8 14.1c-.2-.7-.4-1.4-.4-2.1s.1-1.5.4-2.1L2.2 7.1C1.4 8.6 1 10.2 1 12s.4 3.4 1.2 4.9l3.6-2.8z"
                  />
                  <path
                    fill="#34A853"
                    d="M12 23c3 0 5.5-1 7.3-2.7l-3.7-2.9c-1 .7-2.2 1.1-3.6 1.1-2.9 0-5.3-1.9-6.2-4.6l-3.6 2.8C4 20.5 7.7 23 12 23z"
                  />
                </svg>
                {t("Tiếp tục với Google", "Continue with Google")}
              </button>

              {!authConfig.google_enabled && (
                <p className="text-xs text-[#64708c] text-center">
                  {isDevLoginVisible
                    ? t(
                        "Google OAuth chưa cấu hình cục bộ — dùng đăng nhập thử bên dưới.",
                        "Google OAuth is not configured locally — use Dev sign-in below."
                      )
                    : t(
                        "Đăng nhập Google hiện chưa sẵn sàng.",
                        "Google sign-in is currently unavailable."
                      )}
                </p>
              )}
            </div>

            {isDevLoginVisible && (
              <div className="mt-6 pt-5 border-t border-[#222f5c1a]">
                {!showDevForm ? (
                  <button
                    type="button"
                    onClick={() => setShowDevForm(true)}
                    className="w-full text-xs font-semibold text-[#52607a] hover:text-[#414ee8] inline-flex items-center justify-center gap-1.5 py-1.5"
                  >
                    <Sparkles size={14} />
                    {t("Đăng nhập thử (Local Dev)", "Dev Sign-in (Local)")}
                  </button>
                ) : (
                  <form onSubmit={handleDevSubmit} className="space-y-3">
                    <div className="flex items-center justify-between text-xs font-bold text-[#414ee8]">
                      <span className="inline-flex items-center gap-1.5">
                        <Sparkles size={13} />
                        {t("Đăng nhập thử (Dev)", "Local Dev Sign-in")}
                      </span>
                      <button
                        type="button"
                        onClick={() => setShowDevForm(false)}
                        className="text-[#64708c] hover:text-[#182449] font-medium"
                      >
                        {t("Ẩn", "Hide")}
                      </button>
                    </div>
                    <input
                      type="text"
                      value={devName}
                      onChange={(e) => setDevName(e.target.value)}
                      placeholder={t("Họ và tên", "Full name")}
                      className="dp-input"
                    />
                    <input
                      type="email"
                      value={devEmail}
                      onChange={(e) => setDevEmail(e.target.value)}
                      placeholder="student@sagedawn.local"
                      className="dp-input"
                    />
                    <div className="grid grid-cols-2 gap-2.5">
                      <select
                        value={devRole}
                        onChange={(e) => setDevRole(e.target.value as "student" | "teacher")}
                        className="dp-select"
                      >
                        <option value="student">{t("Học sinh", "Student")}</option>
                        <option value="teacher">{t("Giáo viên", "Teacher")}</option>
                      </select>
                      <select
                        value={devGrade}
                        onChange={(e) => setDevGrade(Number(e.target.value) as 10 | 11 | 12)}
                        className="dp-select"
                      >
                        <option value={10}>{t("Lớp 10", "Grade 10")}</option>
                        <option value={11}>{t("Lớp 11", "Grade 11")}</option>
                        <option value={12}>{t("Lớp 12", "Grade 12")}</option>
                      </select>
                    </div>
                    <button type="submit" disabled={busy} className="dp-btn-primary w-full">
                      <LogIn size={16} />
                      {busy ? t("Đang vào...", "Signing in...") : t("Đăng nhập Dev", "Sign in (Dev)")}
                    </button>
                  </form>
                )}
              </div>
            )}

            <p className="mt-7 text-[12px] text-[#6b7694] text-center leading-relaxed">
              {t(
                "Tiến độ khi học ở chế độ khách sẽ tự động được gộp vào tài khoản của bạn.",
                "Your guest progress automatically merges into your account."
              )}
            </p>
          </>
        ) : (
          <div className="mt-7 space-y-5">
            <div className="flex items-center gap-3.5 p-4 rounded-2xl bg-[#f5f7fe] border border-[#222f5c18]">
              {avatarSrc ? (
                <img
                  src={avatarSrc}
                  alt={user.full_name}
                  referrerPolicy="no-referrer"
                  className="w-12 h-12 rounded-full object-cover border-2 border-white shrink-0"
                />
              ) : (
                <div className="w-12 h-12 rounded-full bg-[#fae4b6] text-[#182449] font-extrabold text-sm flex items-center justify-center shrink-0">
                  {initials}
                </div>
              )}
              <div className="min-w-0">
                <div className="font-bold text-[#182449] truncate">{user.full_name}</div>
                <div className="text-xs text-[#52607a] truncate">{user.email}</div>
              </div>
            </div>

            <div className="grid gap-2.5">
              <button type="button" onClick={onOpenProfile} className="dp-btn-primary w-full">
                <UserRound size={16} />
                {t("Đi tới hồ sơ cá nhân", "Go to Profile")}
              </button>
              <button
                type="button"
                disabled={busy}
                onClick={handleLogout}
                className="dp-btn-danger w-full"
              >
                <LogOut size={15} />
                {t("Đăng xuất", "Sign out")}
              </button>
            </div>
          </div>
        )}
      </div>
    </div>
  );
};
