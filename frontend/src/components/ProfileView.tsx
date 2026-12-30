import React, { useEffect, useRef, useState } from "react";
import {
  Activity,
  AlertTriangle,
  ArrowLeft,
  Award,
  Bookmark,
  Camera,
  CheckCircle2,
  Crown,
  ExternalLink,
  FileText,
  Flame,
  FlaskConical,
  GraduationCap,
  Image as ImageIcon,
  Link2,
  LogIn,
  LogOut,
  MapPin,
  Save,
  School,
  Settings,
  Shield,
  Sparkles,
  Trophy,
  Upload,
  User as UserIcon,
  X,
} from "lucide-react";
import { resolveMediaUrl } from "../api/client";
import { useAuth } from "../context/AuthContext";
import { useLanguage } from "../context/LanguageContext";
import type { DashboardOut, GradeFilter, LeaderboardEntryOut, SimType, SubjectId } from "../types";
import { safeMediaUrl } from "../utils/safeUrl";
import { resolvePresetAssetUrl } from "../utils/assetUrls";
import { ModalFrame } from "./ModalFrame";

interface ProfileViewProps {
  dashboard: DashboardOut | null;
  currentRankEntry?: LeaderboardEntryOut | null;
  onBack: () => void;
  onOpenAuth: () => void;
  onOpenAchievements: () => void;
  onOpenSettings?: () => void;
  onOpenStreak?: () => void;
  onGradeSync?: (grade: GradeFilter) => void;
  onOpenSimulation?: (simType: SimType, params?: Record<string, unknown> | null) => void;
  onOpenCommunity?: () => void;
  onOpenSubject?: (subjectId: SubjectId) => void;
  onOpenLesson?: (lessonId: string, mode?: "lesson" | "lab" | "practice") => void;
}

type ProfileTab = "profile" | "activity" | "saved";

interface PresetMediaOption {
  label: string;
  url: string;
  thumbUrl: string;
}

const PRESET_BANNERS: PresetMediaOption[] = [
  { label: "Đài thiên văn Sagedawn", url: "/dawn-rooftop.webp", thumbUrl: "/dawn-rooftop.webp" },
  { label: "Khám phá bầu trời", url: "/dawn-observatory.webp", thumbUrl: "/dawn-observatory.webp" },
  { label: "Góc học tập bình minh", url: "/dawn-study.webp", thumbUrl: "/dawn-study.webp" },
  { label: "Phòng thí nghiệm", url: "/dawn-lab.webp", thumbUrl: "/dawn-lab.webp" },
  { label: "Không gian luyện tập", url: "/dawn-practice.webp", thumbUrl: "/dawn-practice.webp" },
  { label: "Khoa học tự nhiên", url: "/dawn-subjects.webp", thumbUrl: "/dawn-subjects.webp" },
];

const PRESET_AVATARS: PresetMediaOption[] = [
  { label: "Biểu tượng Sagedawn", url: "/icons/icon-512.png", thumbUrl: "/icons/icon-512.png" },
  { label: "Vật lí Lượng tử", url: "/card-physics-glow.webp", thumbUrl: "/card-physics-glow-thumb.webp" },
  { label: "Toán Hình học 3D", url: "/card-math-3d.webp", thumbUrl: "/card-math-3d-thumb.webp" },
  { label: "Hóa học Pha lê", url: "/card-chem-glow.webp", thumbUrl: "/card-chem-glow-thumb.webp" },
  { label: "Phòng Lab Vật lí", url: "/card-physics-lab.webp", thumbUrl: "/card-physics-lab-thumb.webp" },
  { label: "Con lắc Thủy tinh", url: "/thumb-pendulum-glass.webp", thumbUrl: "/thumb-pendulum-glass-thumb.webp" },
];

const ACCENT_THEMES = [
  { id: "indigo", label: "Lam bình minh", bg: "#eceeff", border: "#414ee8", text: "#303cc8" },
  { id: "amber", label: "Nắng sớm", bg: "#fff3d1", border: "#e5a324", text: "#8f5406" },
  { id: "mint", label: "Ngọc phòng lab", bg: "#dcf7f2", border: "#0f9486", text: "#0d5b54" },
  { id: "sky", label: "Trời quang", bg: "#e0efff", border: "#2b7de9", text: "#154482" },
] as const;

type AccentThemeId = (typeof ACCENT_THEMES)[number]["id"];

function getInitials(name: string): string {
  const parts = (name || "SD").trim().split(/\s+/);
  if (parts.length === 1) return parts[0].slice(0, 2).toUpperCase();
  return `${parts[0][0] || ""}${parts[parts.length - 1][0] || ""}`.toUpperCase();
}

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

export const ProfileView: React.FC<ProfileViewProps> = ({
  dashboard,
  currentRankEntry,
  onBack,
  onOpenAuth,
  onOpenAchievements,
  onOpenSettings,
  onOpenStreak,
  onGradeSync,
  onOpenSimulation,
  onOpenCommunity,
  onOpenSubject,
  onOpenLesson,
}) => {
  const { user, updateProfile, uploadProfileMedia, logout } = useAuth();
  const { t } = useLanguage();

  const [activeTab, setActiveTab] = useState<ProfileTab>("profile");
  const [fullName, setFullName] = useState(user?.full_name || "");
  const [bio, setBio] = useState(user?.bio || "");
  const [grade, setGrade] = useState<10 | 11 | 12 | "">(user?.grade || "");
  const [school, setSchool] = useState(user?.school || "");
  const [province, setProvince] = useState(user?.province || "");

  const [profileAccent, setProfileAccent] = useState<AccentThemeId>(() => {
    try {
      const saved = localStorage.getItem("sagedawn_profile_accent") as AccentThemeId | null;
      return ACCENT_THEMES.some((a) => a.id === saved) ? (saved as AccentThemeId) : "indigo";
    } catch {
      return "indigo";
    }
  });
  const [dailyGoalMinutes, setDailyGoalMinutes] = useState<number>(() => {
    try {
      const saved = Number(localStorage.getItem("sagedawn_daily_goal_min"));
      return [15, 30, 45, 60].includes(saved) ? saved : 30;
    } catch {
      return 30;
    }
  });

  const [saving, setSaving] = useState(false);
  const [uploadingKind, setUploadingKind] = useState<"avatar" | "banner" | null>(null);
  const [statusMsg, setStatusMsg] = useState<string | null>(null);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);

  const [pickerKind, setPickerKind] = useState<"avatar" | "banner" | null>(null);
  const [urlInput, setUrlInput] = useState("");
  const fileInputRef = useRef<HTMLInputElement | null>(null);

  useEffect(() => {
    if (!user) return;
    setFullName(user.full_name || "");
    setBio(user.bio || "");
    setGrade(user.grade || "");
    setSchool(user.school || "");
    setProvince(user.province || "");
  }, [user]);

  const activeAccentMeta =
    ACCENT_THEMES.find((item) => item.id === profileAccent) ?? ACCENT_THEMES[0];

  const roleLabel =
    user?.role === "admin"
      ? t("Quản trị viên", "Admin")
      : user?.role === "teacher"
      ? t("Giáo viên", "Teacher")
      : t("Học sinh", "Student");

  const streakDays = dashboard?.streak?.current_streak ?? 0;
  const longestStreak = dashboard?.streak?.longest_streak ?? 0;
  const overview = dashboard?.overview;
  const totalLessons =
    overview?.total_lessons && overview.total_lessons > 0 ? overview.total_lessons : 97;
  const unlockedBadges = (dashboard?.achievements ?? []).filter((b) => b.unlocked);

  const handleSaveProfile = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!user) return;
    if (!fullName.trim()) {
      setErrorMsg(t("Vui lòng nhập họ và tên", "Please enter your full name"));
      return;
    }
    setSaving(true);
    setStatusMsg(null);
    setErrorMsg(null);
    try {
      const updated = await updateProfile({
        full_name: fullName.trim(),
        bio: bio.trim() || null,
        grade: grade === "" ? null : grade,
        school: school.trim() || null,
        province: province.trim() || null,
        onboarding_completed: true,
      });
      if (updated.grade && onGradeSync) {
        onGradeSync(updated.grade);
      }
      setStatusMsg(t("Đã lưu hồ sơ cá nhân của bạn.", "Your profile has been saved."));
    } catch (err) {
      setErrorMsg(err instanceof Error ? err.message : t("Không thể cập nhật hồ sơ", "Could not save profile"));
    } finally {
      setSaving(false);
    }
  };

  const handleApplyPresetOrUrl = async (targetUrl: string) => {
    if (!user || !pickerKind) return;
    const cleaned = targetUrl.trim();
    if (!cleaned) return;
    const validatedUrl = safeMediaUrl(cleaned, { allowBlob: false });
    if (!validatedUrl) {
      setErrorMsg(
        t(
          "Đường dẫn ảnh không hợp lệ. Chỉ chấp nhận http://, https:// hoặc đường dẫn nội bộ /.",
          "Invalid image URL."
        )
      );
      return;
    }
    setSaving(true);
    setErrorMsg(null);
    setStatusMsg(null);
    try {
      await updateProfile(
        pickerKind === "avatar" ? { avatar_url: validatedUrl } : { banner_url: validatedUrl }
      );
      setStatusMsg(
        pickerKind === "avatar"
          ? t("Đã cập nhật ảnh đại diện mới.", "Avatar updated.")
          : t("Đã cập nhật ảnh bìa mới.", "Cover image updated.")
      );
      setPickerKind(null);
      setUrlInput("");
    } catch (err) {
      setErrorMsg(err instanceof Error ? err.message : t("Không thể cập nhật ảnh", "Could not update image"));
    } finally {
      setSaving(false);
    }
  };

  const handleUploadFile = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    e.target.value = "";
    if (!file || !pickerKind || !user) return;
    setUploadingKind(pickerKind);
    setErrorMsg(null);
    setStatusMsg(null);
    try {
      await uploadProfileMedia(pickerKind, file);
      setStatusMsg(
        pickerKind === "avatar"
          ? t("Đã tải lên ảnh đại diện mới.", "Avatar uploaded.")
          : t("Đã tải lên ảnh bìa mới.", "Cover image uploaded.")
      );
      setPickerKind(null);
    } catch (err) {
      setErrorMsg(err instanceof Error ? err.message : t("Tải ảnh lên thất bại", "Upload failed"));
    } finally {
      setUploadingKind(null);
    }
  };

  const handleSelectAccent = (id: AccentThemeId) => {
    setProfileAccent(id);
    try {
      localStorage.setItem("sagedawn_profile_accent", id);
    } catch {
      // ignore
    }
  };

  const handleSelectDailyGoal = (minutes: number) => {
    setDailyGoalMinutes(minutes);
    try {
      localStorage.setItem("sagedawn_daily_goal_min", String(minutes));
    } catch {
      // ignore
    }
  };

  const bannerSrc = user?.banner_url
    ? resolvePresetAssetUrl(resolveMediaUrl(user.banner_url))
    : "/dawn-rooftop.webp";
  const avatarSrc = user?.avatar_url
    ? resolvePresetAssetUrl(resolveMediaUrl(user.avatar_url))
    : "";

  return (
    <div className="dawn-wrap dawn-inner space-y-6" data-testid="profile-view">
      {/* Top Action Row */}
      <div className="flex flex-wrap items-center justify-between gap-3">
        <button type="button" onClick={onBack} className="study-back !p-0">
          <ArrowLeft size={16} />
          {t("Trang chủ", "Home")}
        </button>

        <div className="flex flex-wrap items-center gap-2">
          {onOpenSettings && (
            <button type="button" onClick={onOpenSettings} className="dp-btn-ghost">
              <Settings size={15} />
              {t("Cài đặt & Tài khoản", "Settings & Account")}
            </button>
          )}
          {user && (
            <button type="button" onClick={() => void logout()} className="dp-btn-danger">
              <LogOut size={15} />
              {t("Đăng xuất", "Sign out")}
            </button>
          )}
        </div>
      </div>

      {/* Hero Profile Card */}
      <section className="dp-card overflow-hidden">
        <div className="dawn-profile-cover">
          <img src={bannerSrc} alt={t("Ảnh bìa hồ sơ", "Profile cover")} decoding="async" />
          {user && (
            <button
              type="button"
              data-testid="change-banner-btn"
              onClick={() => {
                setPickerKind("banner");
                setUrlInput(user.banner_url || "");
              }}
              className="absolute top-4 right-4 z-10 inline-flex items-center gap-1.5 px-3.5 py-2 rounded-xl bg-white/90 hover:bg-white text-[#182449] text-xs font-bold border border-[#222f5c22] shadow-sm transition-colors"
            >
              <ImageIcon size={14} className="text-[#414ee8]" />
              {t("Đổi ảnh bìa", "Change cover")}
            </button>
          )}
        </div>

        <div className="px-5 sm:px-8 pb-6">
          <div className="flex flex-col md:flex-row md:items-end justify-between gap-4 -mt-12 sm:-mt-14 relative z-10">
            <div className="flex flex-col sm:flex-row sm:items-end gap-4 min-w-0">
              <div className="relative w-24 h-24 sm:w-28 sm:h-28 shrink-0">
                {avatarSrc ? (
                  <img
                    src={avatarSrc}
                    alt={user?.full_name || "Avatar"}
                    referrerPolicy="no-referrer"
                    decoding="async"
                    className="w-full h-full rounded-full object-cover bg-white ring-4 ring-white shadow-md"
                  />
                ) : (
                  <div
                    className="w-full h-full rounded-full text-2xl sm:text-3xl font-extrabold flex items-center justify-center ring-4 ring-white shadow-md"
                    style={{ background: activeAccentMeta.bg, color: activeAccentMeta.text }}
                  >
                    {user ? getInitials(user.full_name) : "HS"}
                  </div>
                )}

                {user && (
                  <button
                    type="button"
                    data-testid="change-avatar-btn"
                    onClick={() => {
                      setPickerKind("avatar");
                      setUrlInput(user.avatar_url || "");
                    }}
                    title={t("Đổi ảnh đại diện", "Change avatar")}
                    className="absolute bottom-0 right-0 w-9 h-9 rounded-full bg-[#414ee8] hover:bg-[#313dc5] text-white border-2 border-white shadow-sm flex items-center justify-center transition-colors"
                  >
                    <Camera size={16} />
                  </button>
                )}
              </div>

              <div className="space-y-1.5 pt-1 sm:pb-1 min-w-0">
                <div className="flex flex-wrap items-center gap-2">
                  <h1 className="font-extrabold text-2xl sm:text-3xl tracking-tight text-[#182449]">
                    {user ? user.full_name : t("Chế độ Khách", "Guest mode")}
                  </h1>
                  {user && (
                    <span
                      className="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-xs font-bold border"
                      style={{
                        background: activeAccentMeta.bg,
                        borderColor: `${activeAccentMeta.border}40`,
                        color: activeAccentMeta.text,
                      }}
                    >
                      <Shield size={12} />
                      {roleLabel}
                    </span>
                  )}
                </div>
                <p className="text-xs sm:text-sm text-[#52607a]">
                  {user
                    ? [
                        user.email,
                        user.grade ? `${t("Lớp", "Grade")} ${user.grade}` : null,
                        user.school || null,
                        user.province ? `(${user.province})` : null,
                      ]
                        .filter(Boolean)
                        .join(" · ")
                    : t(
                        "Đăng nhập để cá nhân hóa ảnh bìa, ảnh đại diện và lưu tiến độ học tập.",
                        "Sign in to personalize your profile and sync your progress."
                      )}
                </p>
                {user?.bio && (
                  <p className="text-sm text-[#2d385a] max-w-2xl leading-relaxed">{user.bio}</p>
                )}
              </div>
            </div>

            <div className="flex flex-wrap items-center gap-2 shrink-0">
              <button type="button" onClick={onOpenAchievements} className="dp-btn-ghost">
                <Award size={15} className="text-[#414ee8]" />
                {t("Thành tích", "Achievements")}
              </button>
              {!user && (
                <button type="button" onClick={onOpenAuth} className="dp-btn-primary">
                  <LogIn size={15} />
                  {t("Đăng nhập", "Sign in")}
                </button>
              )}
            </div>
          </div>

          {/* 4 Calm Dawn Stat Tiles */}
          <div className="grid grid-cols-2 lg:grid-cols-4 gap-3 mt-6 pt-5 border-t border-[#222f5c1a]">
            <button
              type="button"
              onClick={onOpenStreak}
              className="dp-card-soft p-3.5 flex items-center gap-3 text-left hover:bg-[#fff6dc] transition-colors"
            >
              <div className="w-10 h-10 rounded-xl bg-[#ffefc6] text-[#c2730a] flex items-center justify-center shrink-0">
                <Flame size={20} />
              </div>
              <div className="min-w-0">
                <div className="font-mono-num font-extrabold text-base text-[#182449]">
                  {streakDays} {t("ngày", "days")}
                </div>
                <div className="text-xs text-[#52607a]">
                  {t("Chuỗi học · Kỷ lục", "Streak · Best")} {Math.max(longestStreak, streakDays)}
                </div>
              </div>
            </button>

            <button
              type="button"
              onClick={onOpenAchievements}
              className="dp-card-soft p-3.5 flex items-center gap-3 text-left hover:bg-[#eceeff] transition-colors"
            >
              <div className="w-10 h-10 rounded-xl bg-[#e9eaff] text-[#414ee8] flex items-center justify-center shrink-0">
                <Crown size={20} />
              </div>
              <div className="min-w-0">
                <div className="font-mono-num font-extrabold text-base text-[#182449] truncate">
                  {currentRankEntry
                    ? `#${currentRankEntry.rank} · ${currentRankEntry.xp} XP`
                    : `${overview?.average_exam_score ? `${overview.average_exam_score}/10` : "—"}`}
                </div>
                <div className="text-xs text-[#52607a]">
                  {currentRankEntry ? t("Bảng xếp hạng", "Leaderboard") : t("Điểm TB thi thử", "Avg exam score")}
                </div>
              </div>
            </button>

            <div className="dp-card-soft p-3.5 flex items-center gap-3">
              <div className="w-10 h-10 rounded-xl bg-[#dcf7f2] text-[#0f7d71] flex items-center justify-center shrink-0">
                <GraduationCap size={20} />
              </div>
              <div className="min-w-0">
                <div className="font-mono-num font-extrabold text-base text-[#182449]">
                  {overview?.total_completed_lessons ?? 0}/{totalLessons}
                </div>
                <div className="text-xs text-[#52607a]">{t("Bài học hoàn thành", "Lessons done")}</div>
              </div>
            </div>

            <div className="dp-card-soft p-3.5 flex items-center gap-3">
              <div className="w-10 h-10 rounded-xl bg-[#e0efff] text-[#1f62b5] flex items-center justify-center shrink-0">
                <Sparkles size={20} />
              </div>
              <div className="min-w-0">
                <div className="font-mono-num font-extrabold text-base text-[#182449]">
                  {unlockedBadges.length}/{dashboard?.achievements?.length || 8}
                </div>
                <div className="text-xs text-[#52607a]">
                  {t("Huy hiệu · Mục tiêu", "Badges · Goal")} {dailyGoalMinutes}p/n
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {user ? (
        <>
          {/* Section Switcher Tabs */}
          <div className="flex flex-wrap items-center justify-between gap-3">
            <div className="dp-tabs" role="tablist" aria-label={t("Mục hồ sơ", "Profile sections")}>
              {(
                [
                  { id: "profile", label: t("Cá nhân hóa & Hồ sơ", "Personalize & Info"), icon: <UserIcon size={15} /> },
                  { id: "activity", label: t("Hoạt động & Điểm số", "Activity & Scores"), icon: <Activity size={15} /> },
                  { id: "saved", label: t("Lab & Học liệu đã lưu", "Saved Labs & Notes"), icon: <Bookmark size={15} /> },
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
                </button>
              ))}
            </div>
          </div>

          {statusMsg && (
            <div className="p-3.5 rounded-2xl bg-emerald-50 border border-emerald-200 text-xs sm:text-sm font-semibold text-emerald-800 flex items-center gap-2">
              <CheckCircle2 className="w-4 h-4 text-emerald-600 shrink-0" />
              {statusMsg}
            </div>
          )}
          {errorMsg && (
            <div className="p-3.5 rounded-2xl bg-rose-50 border border-rose-200 text-xs sm:text-sm font-semibold text-rose-700">
              {errorMsg}
            </div>
          )}

          {/* TAB 1: PERSONALIZE & PROFILE INFO */}
          {activeTab === "profile" && (
            <div className="grid lg:grid-cols-12 gap-6 items-start">
              <form onSubmit={handleSaveProfile} className="lg:col-span-8 dp-card p-5 sm:p-7 space-y-5">
                <div>
                  <h2 className="dp-h2">{t("Thông tin cá nhân", "Personal information")}</h2>
                  <p className="dp-subtitle mt-1">
                    {t(
                      "Hiển thị trên bảng xếp hạng và học liệu bạn chia sẻ với cộng đồng.",
                      "Displayed on leaderboards and resources you share with the community."
                    )}
                  </p>
                </div>

                <div className="grid sm:grid-cols-2 gap-4">
                  <label className="block">
                    <span className="dp-label">{t("Họ và tên", "Full name")}</span>
                    <input
                      type="text"
                      required
                      value={fullName}
                      onChange={(e) => setFullName(e.target.value)}
                      className="dp-input"
                    />
                  </label>

                  <div className="grid grid-cols-2 gap-3">
                    <label className="block">
                      <span className="dp-label">{t("Khối lớp", "Grade")}</span>
                      <select
                        value={grade}
                        onChange={(e) =>
                          setGrade(e.target.value ? (Number(e.target.value) as 10 | 11 | 12) : "")
                        }
                        className="dp-select"
                      >
                        <option value="">{t("Chưa chọn", "None")}</option>
                        <option value={10}>{t("Lớp 10", "Grade 10")}</option>
                        <option value={11}>{t("Lớp 11", "Grade 11")}</option>
                        <option value={12}>{t("Lớp 12", "Grade 12")}</option>
                      </select>
                    </label>

                    <div>
                      <span className="dp-label">{t("Vai trò", "Role")}</span>
                      <div className="dp-input bg-[#f5f7fe] text-[#414ee8] font-semibold">
                        {roleLabel}
                      </div>
                    </div>
                  </div>
                </div>

                <div className="grid sm:grid-cols-2 gap-4">
                  <label className="block">
                    <span className="dp-label inline-flex items-center gap-1">
                      <School size={13} className="text-[#414ee8]" />
                      {t("Trường THPT", "High School")}
                    </span>
                    <input
                      type="text"
                      value={school}
                      onChange={(e) => setSchool(e.target.value)}
                      placeholder="VD: THPT Chu Văn An"
                      className="dp-input"
                    />
                  </label>

                  <label className="block">
                    <span className="dp-label inline-flex items-center gap-1">
                      <MapPin size={13} className="text-[#414ee8]" />
                      {t("Tỉnh / Thành phố", "Province / City")}
                    </span>
                    <input
                      type="text"
                      value={province}
                      onChange={(e) => setProvince(e.target.value)}
                      placeholder="VD: Hà Nội"
                      className="dp-input"
                    />
                  </label>
                </div>

                <label className="block">
                  <span className="dp-label">
                    {t("Tiểu sử & Mục tiêu học tập", "Bio & Study Goal")}
                  </span>
                  <textarea
                    rows={3}
                    maxLength={600}
                    value={bio}
                    onChange={(e) => setBio(e.target.value)}
                    placeholder={t(
                      "VD: Mục tiêu 27+ khối A00 THPTQG — Yêu thích Vật lí & Mô phỏng 3D",
                      "e.g., Aiming for top scores in Physics & Math"
                    )}
                    className="dp-textarea"
                  />
                </label>

                <div className="flex justify-end pt-1">
                  <button type="submit" disabled={saving} className="dp-btn-primary">
                    <Save size={16} />
                    {saving ? t("Đang lưu...", "Saving...") : t("Lưu thay đổi hồ sơ", "Save profile")}
                  </button>
                </div>
              </form>

              {/* Personalization Side Column */}
              <div className="lg:col-span-4 space-y-5">
                <section className="dp-card p-5 space-y-4">
                  <h3 className="dp-h2 text-base">{t("Cá nhân hóa hồ sơ", "Personalize look")}</h3>

                  <div>
                    <span className="dp-label">{t("Sắc thái thẻ danh hiệu", "Profile badge tone")}</span>
                    <div className="grid grid-cols-2 gap-2">
                      {ACCENT_THEMES.map((theme) => (
                        <button
                          key={theme.id}
                          type="button"
                          onClick={() => handleSelectAccent(theme.id)}
                          className="p-2.5 rounded-xl border text-left text-xs font-bold flex items-center gap-2 transition-all"
                          style={{
                            background: theme.bg,
                            color: theme.text,
                            borderColor: profileAccent === theme.id ? theme.border : "transparent",
                            boxShadow: profileAccent === theme.id ? `0 0 0 2px ${theme.border}30` : "none",
                          }}
                        >
                          <span
                            className="w-3 h-3 rounded-full shrink-0"
                            style={{ background: theme.border }}
                          />
                          <span className="truncate">{theme.label}</span>
                        </button>
                      ))}
                    </div>
                  </div>

                  <div>
                    <span className="dp-label">{t("Mục tiêu học mỗi ngày", "Daily study target")}</span>
                    <div className="grid grid-cols-4 gap-2">
                      {[15, 30, 45, 60].map((min) => (
                        <button
                          key={min}
                          type="button"
                          onClick={() => handleSelectDailyGoal(min)}
                          className={`py-2 rounded-xl text-xs font-bold border transition-colors ${
                            dailyGoalMinutes === min
                              ? "bg-[#414ee8] text-white border-[#414ee8]"
                              : "bg-[#fafbff] text-[#455070] border-[#222f5c20] hover:bg-[#eef0ff]"
                          }`}
                        >
                          {min}p
                        </button>
                      ))}
                    </div>
                  </div>

                  <div className="pt-2 border-t border-[#222f5c16] grid grid-cols-2 gap-2">
                    <button
                      type="button"
                      onClick={() => {
                        setPickerKind("avatar");
                        setUrlInput(user.avatar_url || "");
                      }}
                      className="dp-btn-ghost text-xs py-2"
                    >
                      <Camera size={14} />
                      {t("Đổi Avatar", "Avatar")}
                    </button>
                    <button
                      type="button"
                      onClick={() => {
                        setPickerKind("banner");
                        setUrlInput(user.banner_url || "");
                      }}
                      className="dp-btn-ghost text-xs py-2"
                    >
                      <ImageIcon size={14} />
                      {t("Đổi Ảnh bìa", "Cover")}
                    </button>
                  </div>
                </section>
              </div>
            </div>
          )}

          {/* TAB 2: ACTIVITY & SCORES */}
          {activeTab === "activity" && (
            <div className="grid lg:grid-cols-12 gap-6 items-start">
              <section className="lg:col-span-7 dp-card p-5 sm:p-6 space-y-4">
                <div className="flex items-center justify-between gap-2">
                  <h2 className="dp-h2">{t("Lịch sử làm bài gần đây", "Recent study activity")}</h2>
                  <span className="text-xs font-semibold text-[#52607a]">
                    {overview?.total_quiz_attempts ?? 0} quiz · {overview?.total_exam_attempts ?? 0}{" "}
                    {t("đề thi", "exams")}
                  </span>
                </div>

                {dashboard &&
                (dashboard.recent_exam_attempts.length > 0 ||
                  dashboard.recent_quiz_attempts.length > 0) ? (
                  <div className="space-y-2.5">
                    {dashboard.recent_exam_attempts.slice(0, 6).map((ex) => (
                      <div
                        key={ex.attempt_id}
                        className="p-3.5 rounded-2xl bg-[#f5f7fe] border border-[#222f5c16] flex items-center justify-between gap-3"
                      >
                        <div className="min-w-0">
                          <div className="font-bold text-sm text-[#182449] truncate">
                            {ex.exam_title}
                          </div>
                          <div className="text-xs text-[#52607a] mt-0.5">
                            {t("Thi thử THPTQG", "Mock exam")} ·{" "}
                            {formatShortDate(ex.submitted_at || ex.started_at)}
                          </div>
                        </div>
                        <span className="px-3 py-1 rounded-full bg-white border border-[#222f5c1e] font-mono-num text-xs font-extrabold text-[#414ee8] shrink-0">
                          {ex.score !== null ? `${ex.score}/${ex.max_score}` : t("Đang làm", "In progress")}
                        </span>
                      </div>
                    ))}
                    {dashboard.recent_quiz_attempts.slice(0, 6).map((qz) => (
                      <button
                        key={qz.id}
                        type="button"
                        onClick={() => onOpenLesson?.(qz.lesson_id, "practice")}
                        className="w-full text-left p-3.5 rounded-2xl bg-white hover:bg-[#f5f7fe] border border-[#222f5c1a] flex items-center justify-between gap-3 transition-colors"
                      >
                        <div className="min-w-0">
                          <div className="font-bold text-sm text-[#182449] truncate">
                            {qz.lesson_title}
                          </div>
                          <div className="text-xs text-[#52607a] mt-0.5">
                            {t("Trắc nghiệm bài học", "Lesson quiz")} · {formatShortDate(qz.submitted_at)}
                          </div>
                        </div>
                        <span className="px-3 py-1 rounded-full bg-[#dcf7f2] font-mono-num text-xs font-extrabold text-[#0f6d63] shrink-0">
                          {qz.score}/{qz.total} ({Math.round(qz.percentage)}%)
                        </span>
                      </button>
                    ))}
                  </div>
                ) : (
                  <div className="dp-card-soft p-6 text-center text-sm text-[#52607a]">
                    {t("Chưa có lượt làm bài nào. Hãy bắt đầu một bài trắc nghiệm hoặc đề thi thử!", "No recent quiz or exam attempts yet.")}
                  </div>
                )}
              </section>

              <section className="lg:col-span-5 space-y-5">
                <div className="dp-card p-5 space-y-3">
                  <div className="flex items-center gap-2">
                    <Trophy size={18} className="text-[#414ee8]" />
                    <h3 className="dp-h2 text-base">{t("Tổng kết điểm số", "Score summary")}</h3>
                  </div>
                  <div className="grid grid-cols-2 gap-3">
                    <div className="dp-card-soft p-3.5">
                      <div className="text-xs text-[#52607a]">{t("Điểm TB thi thử", "Average exam")}</div>
                      <div className="font-mono-num text-2xl font-extrabold text-[#182449] mt-1">
                        {overview && overview.average_exam_score > 0
                          ? `${overview.average_exam_score.toFixed(1)}/10`
                          : "—"}
                      </div>
                    </div>
                    <div className="dp-card-soft p-3.5">
                      <div className="text-xs text-[#52607a]">{t("Điểm cao nhất", "Best score")}</div>
                      <div className="font-mono-num text-2xl font-extrabold text-[#414ee8] mt-1">
                        {overview && overview.best_exam_score > 0
                          ? `${overview.best_exam_score.toFixed(1)}/10`
                          : "—"}
                      </div>
                    </div>
                  </div>
                </div>

                <div className="dp-card p-5 space-y-3">
                  <div className="flex items-center gap-2">
                    <AlertTriangle size={18} className="text-[#d38a26]" />
                    <h3 className="dp-h2 text-base">{t("Chương cần ôn thêm", "Chapters to review")}</h3>
                  </div>
                  {dashboard?.weak_chapters?.length ? (
                    <div className="space-y-2">
                      {dashboard.weak_chapters.slice(0, 5).map((wc) => (
                        <div
                          key={`${wc.subject_id}-${wc.chapter}`}
                          className="p-3 rounded-xl bg-[#fff8e6] border border-[#f0cf7b] flex items-center justify-between gap-2"
                        >
                          <div className="min-w-0">
                            <div className="text-xs font-bold text-[#182449] truncate">
                              {wc.chapter}
                            </div>
                            <div className="text-[11px] text-[#7c5612]">
                              {wc.subject_name} · {wc.accuracy_percent}% ({wc.attempts}{" "}
                              {t("lượt", "tries")})
                            </div>
                          </div>
                          {onOpenSubject && (
                            <button
                              type="button"
                              onClick={() => onOpenSubject(wc.subject_id)}
                              className="px-2.5 py-1 rounded-lg bg-white border border-[#e7be5d] text-[11px] font-bold text-[#7c4c08] shrink-0 hover:bg-[#ffefc6]"
                            >
                              {t("Ôn ngay", "Review")}
                            </button>
                          )}
                        </div>
                      ))}
                    </div>
                  ) : (
                    <p className="text-xs text-[#52607a] leading-relaxed">
                      {t("Chưa có chương nào dưới 75%. Phong độ rất ổn định!", "No chapters below 75% accuracy.")}
                    </p>
                  )}
                </div>
              </section>
            </div>
          )}

          {/* TAB 3: SAVED LABS & RESOURCES */}
          {activeTab === "saved" && (
            <div className="grid lg:grid-cols-3 gap-5 items-start">
              {/* Saved Labs */}
              <section className="dp-card p-5 space-y-3.5">
                <div className="flex items-center justify-between">
                  <h3 className="dp-h2 text-base flex items-center gap-2">
                    <FlaskConical size={17} className="text-[#414ee8]" />
                    {t("Lab đã lưu", "Saved labs")}
                  </h3>
                  <span className="text-xs font-bold text-[#52607a]">
                    {overview?.saved_simulations_count ?? 0}
                  </span>
                </div>
                {dashboard?.saved_simulations?.length ? (
                  <div className="space-y-2">
                    {dashboard.saved_simulations.map((sim) => (
                      <button
                        key={sim.id}
                        type="button"
                        onClick={() => onOpenSimulation?.(sim.sim_type, sim.params_json)}
                        className="w-full text-left p-3 rounded-xl bg-[#f5f7fe] hover:bg-[#eceeff] border border-[#222f5c16] flex items-center justify-between gap-2 transition-colors"
                      >
                        <div className="min-w-0">
                          <div className="text-xs font-bold text-[#182449] truncate">{sim.title}</div>
                          <div className="text-[11px] text-[#52607a] truncate">
                            {sim.sim_type} · {formatShortDate(sim.created_at)}
                          </div>
                        </div>
                        <span className="text-[11px] font-bold text-[#414ee8] shrink-0">
                          {t("Mở", "Open")}
                        </span>
                      </button>
                    ))}
                  </div>
                ) : (
                  <p className="text-xs text-[#52607a]">
                    {t("Chưa có cấu hình Lab nào được lưu.", "No saved simulations yet.")}
                  </p>
                )}
              </section>

              {/* Bookmarks */}
              <section className="dp-card p-5 space-y-3.5">
                <div className="flex items-center justify-between">
                  <h3 className="dp-h2 text-base flex items-center gap-2">
                    <Bookmark size={17} className="text-[#d38a26]" />
                    {t("Học liệu đánh dấu", "Bookmarked")}
                  </h3>
                  <span className="text-xs font-bold text-[#52607a]">
                    {overview?.bookmarks_count ?? 0}
                  </span>
                </div>
                {dashboard?.bookmarks?.length ? (
                  <div className="space-y-2">
                    {dashboard.bookmarks.map((bm) => (
                      <button
                        key={bm.id}
                        type="button"
                        onClick={() => onOpenCommunity?.()}
                        className="w-full text-left p-3 rounded-xl bg-[#fff9eb] hover:bg-[#ffefc6] border border-[#f2d68a] flex items-center justify-between gap-2 transition-colors"
                      >
                        <div className="min-w-0">
                          <div className="text-xs font-bold text-[#182449] truncate">{bm.title}</div>
                          <div className="text-[11px] text-[#6e5620] truncate">
                            {bm.author_name} · {bm.resource_kind}
                          </div>
                        </div>
                        <span className="text-[11px] font-bold text-[#8c590a] shrink-0">
                          {t("Xem", "View")}
                        </span>
                      </button>
                    ))}
                  </div>
                ) : (
                  <p className="text-xs text-[#52607a]">
                    {t("Chưa đánh dấu học liệu cộng đồng nào.", "No community bookmarks yet.")}
                  </p>
                )}
              </section>

              {/* Personal Resources */}
              <section className="dp-card p-5 space-y-3.5">
                <div className="flex items-center justify-between">
                  <h3 className="dp-h2 text-base flex items-center gap-2">
                    <FileText size={17} className="text-[#0f7d71]" />
                    {t("Tài liệu cá nhân", "Personal files")}
                  </h3>
                  <span className="text-xs font-bold text-[#52607a]">
                    {dashboard?.personal_resources?.length ?? 0}
                  </span>
                </div>
                {dashboard?.personal_resources?.length ? (
                  <div className="space-y-2">
                    {dashboard.personal_resources.map((res) => {
                      const safeFileUrl = res.file_url ? resolveMediaUrl(res.file_url) : "";
                      return (
                        <div
                          key={res.id}
                          className="p-3 rounded-xl bg-[#edf9f6] border border-[#b5e4db] flex items-center justify-between gap-2"
                        >
                          <div className="min-w-0">
                            <div className="text-xs font-bold text-[#182449] truncate">
                              {res.title}
                            </div>
                            <div className="text-[11px] text-[#3a6861] truncate">
                              {res.resource_type.toUpperCase()} · {formatShortDate(res.created_at)}
                            </div>
                          </div>
                          <div className="flex items-center gap-1.5 shrink-0">
                            {safeFileUrl && (
                              <a
                                href={safeFileUrl}
                                target="_blank"
                                rel="noopener noreferrer"
                                className="px-2 py-1 rounded-lg bg-white border border-[#9fdad0] text-[11px] font-bold text-[#0f6d63] inline-flex items-center gap-1"
                              >
                                <ExternalLink size={11} />
                                {t("Tải", "Open")}
                              </a>
                            )}
                            {onOpenLesson && (
                              <button
                                type="button"
                                onClick={() => onOpenLesson(res.lesson_id, "lesson")}
                                className="px-2 py-1 rounded-lg bg-white border border-[#222f5c20] text-[11px] font-bold text-[#182449]"
                              >
                                {t("Bài", "Lesson")}
                              </button>
                            )}
                          </div>
                        </div>
                      );
                    })}
                  </div>
                ) : (
                  <p className="text-xs text-[#52607a]">
                    {t("Chưa có tài liệu cá nhân tải lên.", "No personal resources uploaded yet.")}
                  </p>
                )}
              </section>
            </div>
          )}
        </>
      ) : (
        <section className="dp-card p-8 sm:p-10 text-center space-y-4">
          <div className="w-14 h-14 mx-auto rounded-2xl bg-[#eceeff] text-[#414ee8] flex items-center justify-center">
            <UserIcon size={26} />
          </div>
          <h2 className="dp-h2">
            {t("Đăng nhập để mở khóa hồ sơ cá nhân", "Sign in to personalize your profile")}
          </h2>
          <p className="dp-subtitle max-w-md mx-auto">
            {t(
              "Tùy chỉnh ảnh bìa, ảnh đại diện, theo dõi lịch sử làm đề và lưu cấu hình thí nghiệm trên mọi thiết bị.",
              "Customize your cover and avatar, track your scores, and sync saved labs across devices."
            )}
          </p>
          <div className="pt-1">
            <button type="button" onClick={onOpenAuth} className="dp-btn-primary">
              <LogIn size={16} />
              {t("Đi tới trang đăng nhập", "Go to Sign in")}
            </button>
          </div>
        </section>
      )}

      {/* AVATAR / BANNER PICKER MODAL */}
      <ModalFrame
        isOpen={Boolean(pickerKind)}
        onClose={() => setPickerKind(null)}
        ariaLabelledBy="profile-media-picker-title"
        backdropClassName="fixed inset-0 z-50 bg-[#182449]/45 backdrop-blur-xs flex items-center justify-center p-4"
        panelClassName="w-full max-w-lg max-h-[88vh] overflow-y-auto dp-card p-5 sm:p-6 space-y-5"
      >
        {pickerKind && (
          <>
            <div className="flex items-center justify-between">
              <h3 id="profile-media-picker-title" className="dp-h2">
                {pickerKind === "avatar"
                  ? t("Chọn hoặc tải lên ảnh đại diện", "Choose or upload avatar")
                  : t("Chọn hoặc tải lên ảnh bìa", "Choose or upload cover image")}
              </h3>
              <button
                type="button"
                onClick={() => setPickerKind(null)}
                aria-label={t("Đóng", "Close")}
                className="p-2 rounded-xl hover:bg-[#f2f4ff] text-[#52607a]"
              >
                <X size={18} />
              </button>
            </div>

            <div className="p-4 rounded-2xl bg-[#f5f7fe] border border-[#222f5c1a] flex flex-wrap items-center justify-between gap-3">
              <div>
                <div className="text-sm font-bold text-[#182449]">
                  {t("Tải ảnh từ thiết bị", "Upload from device")}
                </div>
                <div className="text-xs text-[#52607a]">PNG, JPG, WEBP</div>
              </div>
              <input
                ref={fileInputRef}
                type="file"
                accept=".png,.jpg,.jpeg,.webp"
                onChange={(e) => void handleUploadFile(e)}
                className="hidden"
              />
              <button
                type="button"
                disabled={uploadingKind !== null}
                onClick={() => fileInputRef.current?.click()}
                className="dp-btn-primary text-xs py-2.5 px-4"
              >
                <Upload size={14} />
                {uploadingKind ? t("Đang tải...", "Uploading...") : t("Chọn ảnh", "Choose file")}
              </button>
            </div>

            <div className="space-y-2.5">
              <div className="text-xs font-bold text-[#455070]">
                {t("Bộ sưu tập Sagedawn", "Sagedawn presets")}
              </div>
              <div className="grid grid-cols-2 sm:grid-cols-3 gap-2.5">
                {(pickerKind === "avatar" ? PRESET_AVATARS : PRESET_BANNERS).map((preset) => (
                  <button
                    key={preset.url}
                    type="button"
                    disabled={saving}
                    onClick={() => void handleApplyPresetOrUrl(preset.url)}
                    className="group rounded-xl overflow-hidden border border-[#222f5c20] hover:border-[#414ee8] text-left transition-all"
                  >
                    <img
                      src={preset.thumbUrl}
                      alt={preset.label}
                      loading="lazy"
                      decoding="async"
                      className={`w-full object-cover group-hover:scale-105 transition-transform ${
                        pickerKind === "avatar" ? "h-20" : "h-16"
                      }`}
                    />
                    <div className="px-2.5 py-1.5 text-[11px] font-semibold text-[#182449] truncate bg-[#fafbff]">
                      {preset.label}
                    </div>
                  </button>
                ))}
              </div>
            </div>

            <div className="space-y-2 pt-3 border-t border-[#222f5c1a]">
              <span className="dp-label inline-flex items-center gap-1">
                <Link2 size={13} className="text-[#414ee8]" />
                {t("Hoặc dán đường dẫn ảnh (URL)", "Or paste an image URL")}
              </span>
              <div className="flex flex-wrap sm:flex-nowrap gap-2">
                <input
                  type="url"
                  value={urlInput}
                  onChange={(e) => setUrlInput(e.target.value)}
                  placeholder="https://..."
                  className="dp-input text-xs flex-1"
                />
                <button
                  type="button"
                  disabled={saving || !urlInput.trim()}
                  onClick={() => void handleApplyPresetOrUrl(urlInput)}
                  className="dp-btn-primary text-xs py-2.5 px-4 shrink-0"
                >
                  {t("Áp dụng", "Apply")}
                </button>
              </div>
            </div>
          </>
        )}
      </ModalFrame>
    </div>
  );
};
