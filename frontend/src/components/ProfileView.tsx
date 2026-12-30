import React, { useEffect, useRef, useState } from "react";
import {
  ArrowLeft,
  Award,
  Camera,
  CheckCircle2,
  Crown,
  Flame,
  GraduationCap,
  Image as ImageIcon,
  Link2,
  LogIn,
  LogOut,
  MapPin,
  Save,
  School,
  Shield,
  Sparkles,
  Upload,
  User as UserIcon,
  X,
} from "lucide-react";
import { resolveMediaUrl } from "../api/client";
import { useAuth } from "../context/AuthContext";
import { useLanguage } from "../context/LanguageContext";
import { DashboardOut, LeaderboardEntryOut } from "../types";
import { safeMediaUrl } from "../utils/safeUrl";
import { resolvePresetAssetUrl } from "../utils/assetUrls";

interface ProfileViewProps {
  dashboard: DashboardOut | null;
  currentRankEntry?: LeaderboardEntryOut | null;
  onBack: () => void;
  onOpenAuth: () => void;
  onOpenAchievements: () => void;
}

interface PresetMediaOption {
  label: string;
  url: string;
  thumbUrl: string;
  thumbWidth: number;
  thumbHeight: number;
}

const PRESET_BANNERS: PresetMediaOption[] = [
  { label: "Sagedawn Lab Ngập Nắng", url: "/hero-daylight-home.webp", thumbUrl: "/hero-daylight-home-thumb.webp", thumbWidth: 320, thumbHeight: 129 },
  { label: "Vũ trụ Sagedawn", url: "/sagedawn-hero-bg.webp", thumbUrl: "/sagedawn-hero-bg-thumb.webp", thumbWidth: 320, thumbHeight: 179 },
  { label: "Vật lí Hiện đại", url: "/banner-daylight-physics.webp", thumbUrl: "/banner-daylight-physics-thumb.webp", thumbWidth: 320, thumbHeight: 148 },
  { label: "Toán học 3D", url: "/banner-daylight-math.webp", thumbUrl: "/banner-daylight-math-thumb.webp", thumbWidth: 320, thumbHeight: 130 },
  { label: "Hóa học Trực quan", url: "/banner-daylight-chem.webp", thumbUrl: "/banner-daylight-chem-thumb.webp", thumbWidth: 320, thumbHeight: 132 },
  { label: "Sóng & Quang học", url: "/banner-physics-hero.webp", thumbUrl: "/banner-physics-hero-thumb.webp", thumbWidth: 320, thumbHeight: 136 },
];

const PRESET_AVATARS: PresetMediaOption[] = [
  { label: "Sóc Sagedawn", url: "/icons/icon-512.png", thumbUrl: "/icons/icon-512.png", thumbWidth: 512, thumbHeight: 512 },
  { label: "Vật lí Lượng tử", url: "/card-physics-glow.webp", thumbUrl: "/card-physics-glow-thumb.webp", thumbWidth: 320, thumbHeight: 320 },
  { label: "Toán Hình học 3D", url: "/card-math-3d.webp", thumbUrl: "/card-math-3d-thumb.webp", thumbWidth: 320, thumbHeight: 215 },
  { label: "Hóa học Pha lê", url: "/card-chem-glow.webp", thumbUrl: "/card-chem-glow-thumb.webp", thumbWidth: 320, thumbHeight: 417 },
  { label: "Phòng Lab Vật lí", url: "/card-physics-lab.webp", thumbUrl: "/card-physics-lab-thumb.webp", thumbWidth: 320, thumbHeight: 215 },
  { label: "Con lắc Thủy tinh", url: "/thumb-pendulum-glass.webp", thumbUrl: "/thumb-pendulum-glass-thumb.webp", thumbWidth: 320, thumbHeight: 179 },
];

function getInitials(name: string): string {
  const parts = (name || "SD").trim().split(/\s+/);
  if (parts.length === 1) return parts[0].slice(0, 2).toUpperCase();
  return `${parts[0][0] || ""}${parts[parts.length - 1][0] || ""}`.toUpperCase();
}

export const ProfileView: React.FC<ProfileViewProps> = ({
  dashboard,
  currentRankEntry,
  onBack,
  onOpenAuth,
  onOpenAchievements,
}) => {
  const { user, updateProfile, uploadProfileMedia, logout } = useAuth();
  const { t } = useLanguage();

  const [fullName, setFullName] = useState(user?.full_name || "");
  const [bio, setBio] = useState(user?.bio || "");
  const [grade, setGrade] = useState<10 | 11 | 12 | "">(user?.grade || "");
  const [school, setSchool] = useState(user?.school || "");
  const [province, setProvince] = useState(user?.province || "");

  const [saving, setSaving] = useState(false);
  const [uploadingKind, setUploadingKind] = useState<"avatar" | "banner" | null>(null);
  const [statusMsg, setStatusMsg] = useState<string | null>(null);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);

  const [pickerKind, setPickerKind] = useState<"avatar" | "banner" | null>(null);
  const [urlInput, setUrlInput] = useState("");
  const fileInputRef = useRef<HTMLInputElement | null>(null);
  const [studyReminder, setStudyReminder] = useState<boolean>(() => {
    try {
      return localStorage.getItem("sagedawn_pref_reminder") !== "0";
    } catch {
      return true;
    }
  });
  const [focusModeDefault, setFocusModeDefault] = useState<boolean>(() => {
    try {
      return localStorage.getItem("sagedawn_pref_focus") === "1";
    } catch {
      return false;
    }
  });

  useEffect(() => {
    if (!user) return;
    setFullName(user.full_name || "");
    setBio(user.bio || "");
    setGrade(user.grade || "");
    setSchool(user.school || "");
    setProvince(user.province || "");
  }, [user]);

  const roleLabel =
    user?.role === "admin"
      ? "Quản trị viên"
      : user?.role === "teacher"
      ? "Giáo viên"
      : "Học sinh";

  const streakDays = dashboard?.streak?.current_streak ?? 0;
  const overview = dashboard?.overview;
  const totalLessons =
    overview?.total_lessons && overview.total_lessons > 0 ? overview.total_lessons : 97;
  const unlockedBadges = (dashboard?.achievements ?? []).filter((b) => b.unlocked);

  const handleSaveProfile = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!user) return;
    setSaving(true);
    setStatusMsg(null);
    setErrorMsg(null);
    try {
      await updateProfile({
        full_name: fullName.trim() || user.full_name,
        bio: bio.trim() || null,
        grade: grade === "" ? null : grade,
        school: school.trim() || null,
        province: province.trim() || null,
        onboarding_completed: true,
      });
      setStatusMsg("Đã lưu hồ sơ cá nhân của bạn!");
    } catch (err) {
      setErrorMsg(err instanceof Error ? err.message : "Không thể cập nhật hồ sơ");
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
      setErrorMsg("Đường dẫn ảnh không hợp lệ. Chỉ chấp nhận http://, https:// hoặc đường dẫn nội bộ /.");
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
        pickerKind === "avatar" ? "Đã cập nhật Avatar mới!" : "Đã cập nhật Ảnh bìa mới!"
      );
      setPickerKind(null);
      setUrlInput("");
    } catch (err) {
      setErrorMsg(err instanceof Error ? err.message : "Không thể cập nhật ảnh");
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
        pickerKind === "avatar" ? "Đã tải lên Avatar mới!" : "Đã tải lên Ảnh bìa mới!"
      );
      setPickerKind(null);
    } catch (err) {
      setErrorMsg(err instanceof Error ? err.message : "Tải ảnh lên thất bại");
    } finally {
      setUploadingKind(null);
    }
  };

  const bannerSrc = user?.banner_url
    ? resolvePresetAssetUrl(resolveMediaUrl(user.banner_url))
    : "/dawn-rooftop.webp";
  const avatarSrc = user?.avatar_url
    ? resolvePresetAssetUrl(resolveMediaUrl(user.avatar_url))
    : "";

  return (
    <div className="max-w-5xl mx-auto px-3 sm:px-7 py-5 sm:py-6 space-y-6 min-w-0">
      {/* Top Back Bar */}
      <div className="flex flex-wrap items-center justify-between gap-3">
        <button
          type="button"
          onClick={onBack}
          className="pill-3d-glass inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-full text-xs font-bold text-[#0F2152]"
        >
          <ArrowLeft className="w-3.5 h-3.5 text-indigo-600" />
          Trang chủ
        </button>

        {user && (
          <button
            type="button"
            onClick={() => void logout()}
            className="pill-3d-glass inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-full text-xs font-bold text-rose-600"
          >
            <LogOut className="w-3.5 h-3.5" />
            Đăng xuất
          </button>
        )}
      </div>

      {/* PROFILE COVER BANNER + AVATAR CARD */}
      <section className="glass-card-3d rounded-3xl overflow-hidden">
        {/* Banner Area */}
        <div className="relative h-44 sm:h-56 bg-gradient-to-r from-[#112365] via-[#2740B0] to-[#38BDF8] overflow-hidden group">
          <img
            src={bannerSrc}
            alt="Ảnh bìa hồ sơ"
            decoding="async"
            className="w-full h-full object-cover object-[70%_35%]"
          />
          <div className="absolute inset-0 bg-gradient-to-t from-slate-950/55 via-slate-950/15 to-transparent" />

          {user && (
            <button
              type="button"
              data-testid="change-banner-btn"
              onClick={() => {
                setPickerKind("banner");
                setUrlInput(user.banner_url || "");
              }}
              className="absolute top-3.5 right-3.5 px-3.5 py-2 rounded-xl bg-slate-950/65 hover:bg-slate-950/85 backdrop-blur-md border border-white/25 text-white text-xs font-bold inline-flex items-center gap-1.5 transition-all shadow-lg"
            >
              <ImageIcon className="w-3.5 h-3.5 text-sky-300" />
              Đổi ảnh bìa
            </button>
          )}
        </div>

        {/* Identity Row overlapping Banner */}
        <div className="px-5 sm:px-8 pb-6">
          <div className="flex flex-col sm:flex-row sm:items-end justify-between gap-4 -mt-12 sm:-mt-14 relative z-10">
            <div className="flex flex-col sm:flex-row sm:items-end gap-4">
              {/* Avatar */}
              <div className="relative w-24 h-24 sm:w-28 sm:h-28 shrink-0">
                {avatarSrc ? (
                  <img
                    src={avatarSrc}
                    alt={user?.full_name || "Avatar"}
                    referrerPolicy="no-referrer"
                    decoding="async"
                    className="w-full h-full rounded-full object-cover bg-white ring-4 ring-white shadow-xl"
                  />
                ) : (
                  <div className="w-full h-full rounded-full bg-gradient-to-br from-indigo-500 via-violet-500 to-sky-500 text-white text-2xl sm:text-3xl font-extrabold flex items-center justify-center ring-4 ring-white shadow-xl">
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
                    title="Đổi Avatar"
                    className="absolute bottom-0 right-0 w-9 h-9 rounded-full bg-indigo-600 hover:bg-indigo-700 text-white border-2 border-white shadow-md flex items-center justify-center transition-colors"
                  >
                    <Camera className="w-4 h-4" />
                  </button>
                )}
              </div>

              <div className="space-y-1 pt-1 sm:pb-1">
                <div className="flex flex-wrap items-center gap-2">
                  <h1 className="font-display font-extrabold text-xl sm:text-2xl text-[#0F2152] tracking-tight">
                    {user ? user.full_name : "Chế độ Khách (Chưa đăng nhập)"}
                  </h1>
                  {user && (
                    <span className="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full bg-indigo-50 border border-indigo-200 text-indigo-700 text-[11px] font-bold">
                      <Shield className="w-3 h-3" />
                      {roleLabel}
                    </span>
                  )}
                </div>
                <p className="text-xs text-slate-500">
                  {user
                    ? `${user.email}${user.grade ? ` · Lớp ${user.grade}` : ""}${
                        user.school ? ` · ${user.school}` : ""
                      }${user.province ? ` (${user.province})` : ""}`
                    : "Đăng nhập Google để lưu Avatar, Ảnh bìa, Tiểu sử và đồng bộ dữ liệu trên mọi thiết bị."}
                </p>
                {user?.bio && (
                  <p className="text-xs sm:text-sm text-slate-700 pt-0.5 max-w-xl">{user.bio}</p>
                )}
              </div>
            </div>

            <div className="flex flex-wrap items-center gap-2">
              <button
                type="button"
                onClick={onOpenAchievements}
                className="pill-3d-glass px-3.5 py-2 rounded-xl text-xs font-bold text-indigo-700 inline-flex items-center gap-1.5"
              >
                <Award className="w-3.5 h-3.5" />
                Bảng Thành tích
              </button>
              {!user && (
                <button
                  type="button"
                  onClick={onOpenAuth}
                  className="btn-3d-primary px-4 py-2 rounded-xl bg-gradient-to-r from-[#5B4CE6] to-[#2563EB] text-white text-xs font-extrabold inline-flex items-center gap-1.5"
                >
                  <LogIn className="w-3.5 h-3.5" />
                  Đăng nhập Google
                </button>
              )}
            </div>
          </div>

          {/* Mini Profile Stats */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 mt-6 pt-5 border-t border-indigo-100/90">
            <div className="course-card-3d rounded-2xl p-3 flex items-center gap-3 min-w-0">
              <div className="w-9 h-9 rounded-xl bg-amber-100 text-amber-600 flex items-center justify-center shrink-0">
                <Flame className="w-5 h-5" />
              </div>
              <div>
                <div className="font-mono-num font-extrabold text-base text-[#0F2152]">
                  {streakDays} ngày
                </div>
                <div className="text-[11px] font-medium text-slate-600">Chuỗi học hiện tại</div>
              </div>
            </div>

            <div className="course-card-3d rounded-2xl p-3 flex items-center gap-3 min-w-0">
              <div className="w-9 h-9 rounded-xl bg-indigo-100 text-indigo-600 flex items-center justify-center shrink-0">
                <Crown className="w-5 h-5" />
              </div>
              <div className="min-w-0">
                <div className="font-mono-num font-extrabold text-base text-[#0F2152] truncate">
                  {currentRankEntry ? `#${currentRankEntry.rank} · ${currentRankEntry.xp} XP` : "Chưa xếp hạng"}
                </div>
                <div className="text-[11px] font-medium text-slate-600">Bảng xếp hạng</div>
              </div>
            </div>

            <div className="course-card-3d rounded-2xl p-3 flex items-center gap-3 min-w-0">
              <div className="w-9 h-9 rounded-xl bg-emerald-100 text-emerald-600 flex items-center justify-center shrink-0">
                <GraduationCap className="w-5 h-5" />
              </div>
              <div className="min-w-0">
                <div className="font-mono-num font-extrabold text-base text-[#0F2152]">
                  {overview?.total_completed_lessons ?? 0}/{totalLessons}
                </div>
                <div className="text-[11px] font-medium text-slate-600">Bài học hoàn thành</div>
              </div>
            </div>

            <div className="course-card-3d rounded-2xl p-3 flex items-center gap-3 min-w-0">
              <div className="w-9 h-9 rounded-xl bg-violet-100 text-violet-600 flex items-center justify-center shrink-0">
                <Sparkles className="w-5 h-5" />
              </div>
              <div className="min-w-0">
                <div className="font-mono-num font-extrabold text-base text-[#0F2152]">
                  {unlockedBadges.length} huy hiệu
                </div>
                <div className="text-[11px] font-medium text-slate-600">Đã mở khóa</div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* EDIT PROFILE FORM */}
      {user ? (
        <section className="glass-card-3d rounded-3xl p-5 sm:p-7 space-y-4">
          <div className="flex items-center justify-between gap-2">
            <div>
              <h2 className="font-display font-extrabold text-lg text-[#0F2152] flex items-center gap-2">
                <UserIcon className="w-5 h-5 text-indigo-600" />
                Tùy chỉnh thông tin cá nhân
              </h2>
              <p className="text-xs text-slate-500">
                Thông tin này sẽ hiển thị trên Bảng xếp hạng và các học liệu bạn chia sẻ với cộng đồng.
              </p>
            </div>
          </div>

          {statusMsg && (
            <div className="p-3 rounded-xl bg-emerald-50 border border-emerald-200 text-xs font-bold text-emerald-800 flex items-center gap-2">
              <CheckCircle2 className="w-4 h-4 text-emerald-600 shrink-0" />
              {statusMsg}
            </div>
          )}
          {errorMsg && (
            <div className="p-3 rounded-xl bg-rose-50 border border-rose-200 text-xs font-bold text-rose-700">
              {errorMsg}
            </div>
          )}

          <form onSubmit={handleSaveProfile} className="space-y-4">
            <div className="grid sm:grid-cols-2 gap-4">
              <label className="block space-y-1.5">
                <span className="text-xs font-bold text-slate-700">Họ và tên</span>
                <input
                  type="text"
                  required
                  value={fullName}
                  onChange={(e) => setFullName(e.target.value)}
                  className="w-full px-3.5 py-2.5 rounded-xl border border-slate-200 bg-white/90 text-sm font-medium focus:outline-none focus:ring-2 focus:ring-indigo-300"
                />
              </label>

              <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
                <label className="block space-y-1.5">
                  <span className="text-xs font-bold text-slate-700">Khối lớp</span>
                  <select
                    value={grade}
                    onChange={(e) =>
                      setGrade(e.target.value ? (Number(e.target.value) as 10 | 11 | 12) : "")
                    }
                    className="w-full px-3 py-2.5 rounded-xl border border-slate-200 bg-white/90 text-xs font-bold"
                  >
                    <option value="">Chưa chọn</option>
                    <option value={10}>Lớp 10</option>
                    <option value={11}>Lớp 11</option>
                    <option value={12}>Lớp 12</option>
                  </select>
                </label>

                <div className="block space-y-1.5">
                  <span className="text-xs font-bold text-slate-700">Vai trò</span>
                  <div className="w-full px-3 py-2.5 rounded-xl border border-slate-200 bg-slate-50 text-xs font-bold text-indigo-700">
                    {roleLabel}
                  </div>
                  <p className="text-[11px] text-slate-500">
                    Vai trò giáo viên được cấp bởi quản trị viên.
                  </p>
                </div>
              </div>
            </div>

            <div className="grid sm:grid-cols-2 gap-4">
              <label className="block space-y-1.5">
                <span className="text-xs font-bold text-slate-700 inline-flex items-center gap-1">
                  <School className="w-3.5 h-3.5 text-indigo-500" />
                  Trường THPT
                </span>
                <input
                  type="text"
                  value={school}
                  onChange={(e) => setSchool(e.target.value)}
                  placeholder="VD: THPT Chu Văn An"
                  className="w-full px-3.5 py-2.5 rounded-xl border border-slate-200 bg-white/90 text-sm focus:outline-none focus:ring-2 focus:ring-indigo-300"
                />
              </label>

              <label className="block space-y-1.5">
                <span className="text-xs font-bold text-slate-700 inline-flex items-center gap-1">
                  <MapPin className="w-3.5 h-3.5 text-indigo-500" />
                  Tỉnh / Thành phố
                </span>
                <input
                  type="text"
                  value={province}
                  onChange={(e) => setProvince(e.target.value)}
                  placeholder="VD: Hà Nội"
                  className="w-full px-3.5 py-2.5 rounded-xl border border-slate-200 bg-white/90 text-sm focus:outline-none focus:ring-2 focus:ring-indigo-300"
                />
              </label>
            </div>

            <label className="block space-y-1.5">
              <span className="text-xs font-bold text-slate-700">Tiểu sử / Mục tiêu học tập</span>
              <textarea
                rows={3}
                maxLength={600}
                value={bio}
                onChange={(e) => setBio(e.target.value)}
                placeholder="VD: Mục tiêu 27+ khối A00 THPTQG 2026 — Đam mê Vật lí & Mô phỏng 3D!"
                className="w-full px-3.5 py-2.5 rounded-xl border border-slate-200 bg-white/90 text-sm focus:outline-none focus:ring-2 focus:ring-indigo-300"
              />
            </label>

            <div className="flex justify-end">
              <button
                type="submit"
                disabled={saving}
                className="btn-3d-primary px-5 py-2.5 rounded-xl bg-gradient-to-r from-[#5B4CE6] to-[#2563EB] text-white text-xs sm:text-sm font-extrabold inline-flex items-center gap-2 disabled:opacity-50"
              >
                <Save className="w-4 h-4" />
                {saving ? "Đang lưu..." : "Lưu thay đổi hồ sơ"}
              </button>
            </div>
          </form>

          <div className="pt-4 border-t border-indigo-100/90 grid sm:grid-cols-2 gap-3">
            <div className="daylight-tile flex items-center justify-between gap-3 rounded-2xl px-4 py-3">
              <div>
                <div className="text-xs font-bold text-[#0F2152]">Nhắc nhở chuỗi ngày học</div>
                <div className="text-[11px] text-slate-600">Hiển thị thông báo giữ streak hằng ngày</div>
              </div>
              <button
                type="button"
                role="switch"
                aria-checked={studyReminder}
                onClick={() => {
                  const next = !studyReminder;
                  setStudyReminder(next);
                  try {
                    localStorage.setItem("sagedawn_pref_reminder", next ? "1" : "0");
                  } catch {
                    // ignore
                  }
                }}
                className={`px-3 py-1 rounded-full text-xs font-bold border transition-colors ${
                  studyReminder
                    ? "bg-teal-600 text-white border-teal-600"
                    : "bg-white text-slate-600 border-slate-200"
                }`}
              >
                {studyReminder ? "Bật" : "Tắt"}
              </button>
            </div>

            <div className="daylight-tile flex items-center justify-between gap-3 rounded-2xl px-4 py-3">
              <div>
                <div className="text-xs font-bold text-[#0F2152]">Chế độ đọc tập trung</div>
                <div className="text-[11px] text-slate-600">Ưu tiên cỡ chữ thoáng khi học lý thuyết</div>
              </div>
              <button
                type="button"
                role="switch"
                aria-checked={focusModeDefault}
                onClick={() => {
                  const next = !focusModeDefault;
                  setFocusModeDefault(next);
                  try {
                    localStorage.setItem("sagedawn_pref_focus", next ? "1" : "0");
                  } catch {
                    // ignore
                  }
                }}
                className={`px-3 py-1 rounded-full text-xs font-bold border transition-colors ${
                  focusModeDefault
                    ? "bg-indigo-600 text-white border-indigo-600"
                    : "bg-white text-slate-600 border-slate-200"
                }`}
              >
                {focusModeDefault ? "Bật" : "Tắt"}
              </button>
            </div>
          </div>
        </section>
      ) : (
        <section className="glass-card-3d rounded-3xl p-8 text-center space-y-3">
          <UserIcon className="w-10 h-10 text-indigo-500 mx-auto" />
          <h2 className="font-display font-extrabold text-lg text-slate-900">
            {t("Đăng nhập để tùy chỉnh Avatar, Ảnh bìa & Tiểu sử", "Sign in to customize Avatar, Cover & Bio")}
          </h2>
          <p className="text-xs sm:text-sm text-slate-600 max-w-md mx-auto">
            Sau khi đăng nhập bằng Google, toàn bộ tiến độ bài học, bài thi thử và điểm XP của khách sẽ tự động được gộp về hồ sơ của bạn.
          </p>
          <button
            type="button"
            onClick={onOpenAuth}
            className="btn-3d-primary px-5 py-2.5 rounded-xl bg-gradient-to-r from-[#5B4CE6] to-[#2563EB] text-white text-xs font-extrabold inline-flex items-center gap-2"
          >
            <LogIn className="w-4 h-4" />
            Đăng nhập ngay
          </button>
        </section>
      )}

      {/* AVATAR / BANNER PICKER MODAL */}
      {pickerKind && (
        <div className="fixed inset-0 z-50 bg-[#0F2152]/55 backdrop-blur-sm flex items-center justify-center p-4">
          <div className="w-full max-w-lg max-h-[90vh] overflow-y-auto rounded-3xl bg-white border border-indigo-100 shadow-2xl p-4 sm:p-6 space-y-4 min-w-0 animate-slide-enter">
            <div className="flex items-center justify-between">
              <h3 className="font-display font-extrabold text-base sm:text-lg text-[#0F2152]">
                {pickerKind === "avatar" ? "Chọn hoặc tải lên Avatar" : "Chọn hoặc tải lên Ảnh bìa"}
              </h3>
              <button
                type="button"
                onClick={() => setPickerKind(null)}
                className="p-1.5 rounded-lg hover:bg-slate-100 text-slate-500"
              >
                <X className="w-4 h-4" />
              </button>
            </div>

            {/* 1. Upload from device */}
            <div className="p-3.5 rounded-2xl bg-indigo-50/70 border border-indigo-200 flex flex-wrap items-center justify-between gap-3">
              <div className="text-xs text-slate-700">
                <div className="font-bold text-indigo-900">Tải ảnh từ thiết bị</div>
                <div className="text-[11px] text-slate-500">Hỗ trợ PNG, JPG, WEBP</div>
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
                className="btn-3d-primary px-3.5 py-2 rounded-xl bg-gradient-to-r from-[#5B4CE6] to-[#2563EB] text-white text-xs font-bold inline-flex items-center gap-1.5 shrink-0"
              >
                <Upload className="w-3.5 h-3.5" />
                {uploadingKind ? "Đang tải..." : "Chọn ảnh"}
              </button>
            </div>

            {/* 2. Built-in Sagedawn Presets */}
            <div className="space-y-2">
              <div className="text-xs font-bold text-slate-700">Hoặc chọn mẫu Sagedawn có sẵn:</div>
              <div className="grid grid-cols-2 sm:grid-cols-3 gap-2.5">
                {(pickerKind === "avatar" ? PRESET_AVATARS : PRESET_BANNERS).map((preset) => (
                  <button
                    key={preset.url}
                    type="button"
                    disabled={saving}
                    onClick={() => void handleApplyPresetOrUrl(preset.url)}
                    className="group rounded-xl overflow-hidden border border-slate-200 hover:border-indigo-500 text-left transition-all"
                  >
                    <img
                      src={preset.thumbUrl}
                      alt={preset.label}
                      width={preset.thumbWidth}
                      height={preset.thumbHeight}
                      loading="lazy"
                      decoding="async"
                      className={`w-full object-cover group-hover:scale-105 transition-transform ${
                        pickerKind === "avatar" ? "h-20" : "h-16"
                      }`}
                    />
                    <div className="px-2 py-1 text-[10.5px] font-bold text-slate-700 truncate bg-slate-50">
                      {preset.label}
                    </div>
                  </button>
                ))}
              </div>
            </div>

            {/* 3. Paste Image URL */}
            <div className="space-y-1.5 pt-2 border-t border-slate-200">
              <div className="text-xs font-bold text-slate-700 inline-flex items-center gap-1">
                <Link2 className="w-3.5 h-3.5 text-indigo-500" />
                Hoặc dán đường dẫn ảnh (URL):
              </div>
              <div className="flex flex-wrap sm:flex-nowrap gap-2 min-w-0">
                <input
                  type="url"
                  value={urlInput}
                  onChange={(e) => setUrlInput(e.target.value)}
                  placeholder="https://..."
                  className="w-full sm:w-auto flex-1 min-w-0 px-3 py-2 rounded-xl border border-slate-200 text-xs focus:outline-none focus:ring-2 focus:ring-indigo-300"
                />
                <button
                  type="button"
                  disabled={saving || !urlInput.trim()}
                  onClick={() => void handleApplyPresetOrUrl(urlInput)}
                  className="w-full sm:w-auto px-4 py-2 rounded-xl bg-slate-900 text-white text-xs font-bold disabled:opacity-50 shrink-0"
                >
                  Áp dụng
                </button>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
