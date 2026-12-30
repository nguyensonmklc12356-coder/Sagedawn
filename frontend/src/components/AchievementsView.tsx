import React, { useCallback, useEffect, useMemo, useRef, useState } from "react";
import {
  AlertTriangle,
  ArrowLeft,
  Award,
  BookOpen,
  CalendarCheck,
  CheckCircle2,
  ChevronDown,
  Crown,
  Flame,
  GraduationCap,
  Lock,
  Medal,
  RefreshCw,
  Sparkles,
  Trophy,
  Users,
} from "lucide-react";
import { fetchLeaderboard, fetchUserDashboard, resolveMediaUrl } from "../api/client";
import { useAuth } from "../context/AuthContext";
import { useLanguage } from "../context/LanguageContext";
import type {
  DashboardOut,
  GradeFilter,
  LeaderboardEntryOut,
  LeaderboardOut,
  SubjectId,
  SubjectSummary,
} from "../types";

interface AchievementsViewProps {
  grade: GradeFilter;
  subjects: SubjectSummary[];
  initialDashboard?: DashboardOut | null;
  onBack: () => void;
  onOpenAuth: () => void;
  onOpenSubject: (subjectId: SubjectId, grade?: 10 | 11 | 12) => void;
  onOpenExamHub: () => void;
  onOpenStreak?: () => void;
}

type AchievementsTab = "leaderboard" | "badges" | "progress";

const SUBJECT_LABELS: Record<SubjectId, string> = {
  math: "Toán học",
  physics: "Vật lí",
  chemistry: "Hóa học",
};

const AVATAR_TONES = [
  { bg: "#e9eaff", color: "#323ec4" },
  { bg: "#ffefc6", color: "#8c5605" },
  { bg: "#dcf7f2", color: "#0f6d63" },
  { bg: "#e0efff", color: "#154482" },
  { bg: "#ffe5df", color: "#9c3228" },
];

function getInitials(name: string): string {
  const parts = (name || "SD").trim().split(/\s+/);
  if (parts.length === 1) return parts[0].slice(0, 2).toUpperCase();
  return `${parts[0][0] || ""}${parts[parts.length - 1][0] || ""}`.toUpperCase();
}

function getAvatarTone(userId: string) {
  let hash = 0;
  for (let i = 0; i < userId.length; i += 1) {
    hash = (hash * 31 + userId.charCodeAt(i)) | 0;
  }
  return AVATAR_TONES[Math.abs(hash) % AVATAR_TONES.length];
}

const UserAvatar: React.FC<{
  entry: LeaderboardEntryOut;
  sizeClass: string;
  textClass?: string;
}> = ({ entry, sizeClass, textClass = "text-xs" }) => {
  const resolvedSrc = entry.avatar_url ? resolveMediaUrl(entry.avatar_url) : "";
  if (resolvedSrc) {
    return (
      <img
        src={resolvedSrc}
        alt={entry.full_name}
        referrerPolicy="no-referrer"
        className={`${sizeClass} rounded-full object-cover bg-white ring-2 ring-white shrink-0`}
      />
    );
  }
  const tone = getAvatarTone(entry.user_id);
  return (
    <div
      style={{ background: tone.bg, color: tone.color }}
      className={`${sizeClass} rounded-full font-extrabold flex items-center justify-center ring-2 ring-white shrink-0 ${textClass}`}
    >
      {getInitials(entry.full_name)}
    </div>
  );
};

export const AchievementsView: React.FC<AchievementsViewProps> = ({
  grade,
  subjects,
  initialDashboard,
  onBack,
  onOpenAuth,
  onOpenSubject,
  onOpenExamHub,
  onOpenStreak,
}) => {
  const { user, sessionVersion } = useAuth();
  const { t } = useLanguage();
  const [activeTab, setActiveTab] = useState<AchievementsTab>("leaderboard");
  const [badgeFilter, setBadgeFilter] = useState<"all" | "unlocked" | "locked">("all");
  const [showAllRankings, setShowAllRankings] = useState(false);

  const [dashboard, setDashboard] = useState<DashboardOut | null>(initialDashboard ?? null);
  const [leaderboard, setLeaderboard] = useState<LeaderboardOut | null>(null);
  const [lbGrade, setLbGrade] = useState<10 | 11 | 12 | "all">("all");
  const [lbSort, setLbSort] = useState<"xp" | "streak">("xp");
  const [loadingDash, setLoadingDash] = useState(false);
  const [loadingLb, setLoadingLb] = useState(false);
  const requestSeqRef = useRef(0);
  const abortRef = useRef<AbortController | null>(null);

  useEffect(() => {
    if (initialDashboard) {
      setDashboard((prev) => prev ?? initialDashboard);
    }
  }, [initialDashboard]);

  const loadAll = useCallback(async () => {
    abortRef.current?.abort();
    const controller = new AbortController();
    abortRef.current = controller;
    const reqId = requestSeqRef.current + 1;
    requestSeqRef.current = reqId;

    setLoadingDash(true);
    setLoadingLb(true);
    try {
      const [dashResult, lbResult] = await Promise.allSettled([
        fetchUserDashboard({ signal: controller.signal }),
        fetchLeaderboard(
          { grade: lbGrade, sort_by: lbSort, limit: 50 },
          { signal: controller.signal }
        ),
      ]);
      if (reqId !== requestSeqRef.current || controller.signal.aborted) {
        return;
      }
      if (dashResult.status === "fulfilled") {
        setDashboard(dashResult.value);
      }
      if (lbResult.status === "fulfilled") {
        setLeaderboard(lbResult.value);
      }
    } finally {
      if (reqId === requestSeqRef.current) {
        setLoadingDash(false);
        setLoadingLb(false);
      }
    }
  }, [lbGrade, lbSort]);

  useEffect(() => {
    void loadAll();
    return () => {
      abortRef.current?.abort();
    };
  }, [loadAll, sessionVersion]);

  const streak = dashboard?.streak;
  const overview = dashboard?.overview;
  const achievements = useMemo(() => dashboard?.achievements ?? [], [dashboard?.achievements]);
  const weakChapters = dashboard?.weak_chapters ?? [];
  const subjectList = dashboard?.subject_progress ?? subjects;
  const totalLessons =
    overview?.total_lessons && overview.total_lessons > 0
      ? overview.total_lessons
      : subjectList.reduce((s, item) => s + item.total_lessons, 0) || 97;

  const entries = leaderboard?.entries ?? [];
  const top3 = [entries[1] ?? null, entries[0] ?? null, entries[2] ?? null] as const;
  const visibleEntries = showAllRankings ? entries.slice(0, 30) : entries.slice(0, 10);

  const unlockedCount = useMemo(
    () => achievements.filter((a) => a.unlocked).length,
    [achievements]
  );

  const filteredBadges = useMemo(() => {
    if (badgeFilter === "unlocked") return achievements.filter((b) => b.unlocked);
    if (badgeFilter === "locked") return achievements.filter((b) => !b.unlocked);
    return achievements;
  }, [achievements, badgeFilter]);

  const last7Days = useMemo(() => {
    const activeCount = Math.min(7, streak?.current_streak ?? 0);
    return Array.from({ length: 7 }, (_, i) => {
      const dayFromRight = 6 - i;
      return {
        key: i,
        label: i === 6 ? t("Hôm nay", "Today") : `-${6 - i}n`,
        isLit: dayFromRight < activeCount,
      };
    });
  }, [streak?.current_streak, t]);

  return (
    <div className="dawn-wrap dawn-inner space-y-7" data-testid="achievements-view">
      {/* Calm Dawn Hero */}
      <section className="dawn-ach-hero space-y-6">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <div className="flex items-center gap-5">
            <button type="button" onClick={onBack} className="study-back !p-0">
              <ArrowLeft size={16} />
              {t("Trang chủ", "Home")}
            </button>
            <button
              type="button"
              onClick={() => void loadAll()}
              disabled={loadingDash || loadingLb}
              className="study-back !p-0"
            >
              <RefreshCw size={15} className={loadingDash || loadingLb ? "animate-spin" : ""} />
              {t("Làm mới", "Refresh")}
            </button>
          </div>

          {onOpenStreak && (
            <button
              type="button"
              onClick={onOpenStreak}
              className="inline-flex items-center gap-2 px-3.5 py-2 rounded-full bg-white/90 hover:bg-white border border-[#e6b34166] text-xs font-bold text-[#7c4805] transition-colors"
            >
              <Flame size={15} className="text-[#e28512] fill-[#ffbf31]" />
              {streak?.current_streak ?? 0} {t("ngày liên tiếp", "day streak")}
            </button>
          )}
        </div>

        <div className="flex flex-col lg:flex-row lg:items-end justify-between gap-6">
          <div className="space-y-3 max-w-xl">
            <h1 className="dp-title">{t("Thành tích của bạn", "Your achievements")}</h1>
            <p className="text-sm text-[#57492a] leading-relaxed">
              {t(
                "Theo dõi chuỗi ngày học, huy hiệu đã mở khóa và thứ hạng của bạn trong cộng đồng Sagedawn.",
                "Track your study streak, unlocked badges, and standing across Sagedawn."
              )}
            </p>
            <div className="grid grid-cols-7 gap-1 sm:flex sm:flex-wrap sm:items-center sm:gap-1.5 pt-1">
              {last7Days.map((d) => (
                <span
                  key={d.key}
                  className={`px-1 sm:px-2.5 py-1 rounded-full text-[10px] sm:text-[11px] font-bold border text-center whitespace-nowrap ${
                    d.isLit
                      ? "bg-[#ffbf31] text-[#3a2202] border-[#e29f15]"
                      : "bg-white/75 text-[#64593e] border-white"
                  }`}
                >
                  {d.key === 6 ? (
                    <>
                      <span className="sm:hidden">{t("Nay", "Now")}</span>
                      <span className="hidden sm:inline">{d.label}</span>
                    </>
                  ) : (
                    d.label
                  )}
                </span>
              ))}
            </div>
          </div>

          {/* Compact 4-Metric Strip */}
          <div className="grid grid-cols-2 sm:grid-cols-4 gap-3 lg:w-[460px] shrink-0">
            <div className="rounded-2xl bg-white/90 border border-[#222f5c14] p-3.5">
              <div className="text-[11px] font-semibold text-[#52607a] flex items-center gap-1">
                <Flame size={13} className="text-[#e28512]" />
                {t("Chuỗi học", "Streak")}
              </div>
              <div className="font-mono-num text-xl font-extrabold text-[#182449] mt-1">
                {streak?.current_streak ?? 0}d
              </div>
              <div className="text-[11px] text-[#64708c]">
                {t("Kỷ lục", "Best")} {streak?.longest_streak ?? 0}d
              </div>
            </div>

            <div className="rounded-2xl bg-white/90 border border-[#222f5c14] p-3.5">
              <div className="text-[11px] font-semibold text-[#52607a] flex items-center gap-1">
                <Crown size={13} className="text-[#414ee8]" />
                {t("Hạng", "Rank")}
              </div>
              <div className="font-mono-num text-xl font-extrabold text-[#182449] mt-1">
                {leaderboard?.current_user_entry ? `#${leaderboard.current_user_entry.rank}` : "—"}
              </div>
              <div className="text-[11px] text-[#64708c]">
                {leaderboard?.current_user_entry
                  ? `${leaderboard.current_user_entry.xp.toLocaleString("vi-VN")} XP`
                  : t("Khách", "Guest")}
              </div>
            </div>

            <div className="rounded-2xl bg-white/90 border border-[#222f5c14] p-3.5">
              <div className="text-[11px] font-semibold text-[#52607a] flex items-center gap-1">
                <BookOpen size={13} className="text-[#0f7d71]" />
                {t("Bài học", "Lessons")}
              </div>
              <div className="font-mono-num text-xl font-extrabold text-[#182449] mt-1">
                {overview?.total_completed_lessons ?? 0}/{totalLessons}
              </div>
              <div className="text-[11px] text-[#64708c]">
                {overview?.overall_progress_percent ?? 0}%
              </div>
            </div>

            <div className="rounded-2xl bg-white/90 border border-[#222f5c14] p-3.5">
              <div className="text-[11px] font-semibold text-[#52607a] flex items-center gap-1">
                <Award size={13} className="text-[#414ee8]" />
                {t("Huy hiệu", "Badges")}
              </div>
              <div className="font-mono-num text-xl font-extrabold text-[#182449] mt-1">
                {unlockedCount}/{achievements.length || 8}
              </div>
              <div className="text-[11px] text-[#64708c]">
                {overview && overview.total_exam_attempts > 0
                  ? `${overview.average_exam_score.toFixed(1)}đ`
                  : t("Chưa thi", "No exam")}
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Guest Nudge */}
      {!user && (
        <div className="dp-card p-4 sm:px-5 flex flex-wrap items-center justify-between gap-3">
          <div className="flex items-center gap-3 text-sm text-[#3c4866]">
            <Users size={18} className="text-[#414ee8] shrink-0" />
            <span>
              {t(
                "Đăng nhập để lưu điểm XP và xuất hiện trên bảng xếp hạng cùng cộng đồng.",
                "Sign in to save your XP and join the community leaderboard."
              )}
            </span>
          </div>
          <button type="button" onClick={onOpenAuth} className="dp-btn-primary text-xs py-2.5 px-4">
            {t("Đăng nhập", "Sign in")}
          </button>
        </div>
      )}

      {/* Calm Segmented Navigation so the page is never cluttered */}
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div className="dp-tabs" role="tablist" aria-label={t("Mục thành tích", "Achievement sections")}>
          <button
            type="button"
            role="tab"
            aria-selected={activeTab === "leaderboard"}
            onClick={() => setActiveTab("leaderboard")}
          >
            <Trophy size={15} />
            {t("Bảng xếp hạng", "Leaderboard")}
            <span className="text-[11px] px-1.5 py-0.5 rounded-md bg-[#eceefa] text-[#455070]">
              {leaderboard?.total_users ?? 0}
            </span>
          </button>
          <button
            type="button"
            role="tab"
            aria-selected={activeTab === "badges"}
            onClick={() => setActiveTab("badges")}
          >
            <Award size={15} />
            {t("Huy hiệu thành tựu", "Badges")}
            <span className="text-[11px] px-1.5 py-0.5 rounded-md bg-[#eceefa] text-[#455070]">
              {unlockedCount}/{achievements.length || 8}
            </span>
          </button>
          <button
            type="button"
            role="tab"
            aria-selected={activeTab === "progress"}
            onClick={() => setActiveTab("progress")}
          >
            <CalendarCheck size={15} />
            {t("Tiến độ & Ôn tập", "Progress & Review")}
          </button>
        </div>
      </div>

      {/* TAB 1: CLEAN LEADERBOARD (Default so existing filters & users render immediately) */}
      {activeTab === "leaderboard" && (
        <section className="dp-card p-5 sm:p-7 space-y-6">
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
            <div>
              <h2 className="dp-h2 flex items-center gap-2">
                <Trophy size={20} className="text-[#d38a26]" />
                {t("Bảng xếp hạng học tập", "Learning leaderboard")}
              </h2>
              <p className="dp-subtitle mt-0.5">
                {t(
                  "Cập nhật theo thời gian thực từ các thành viên hoạt động trên Sagedawn.",
                  "Live ranking across active Sagedawn learners."
                )}
              </p>
            </div>

            <div className="flex flex-wrap items-center gap-2">
              <div className="dawn-grades max-w-full" role="group" aria-label={t("Lọc khối lớp", "Grade filter")}>
                {(["all", 10, 11, 12] as const).map((g) => (
                  <button
                    key={String(g)}
                    type="button"
                    aria-pressed={lbGrade === g}
                    onClick={() => setLbGrade(g)}
                    className="whitespace-nowrap !px-2.5 sm:!px-4 !py-1.5 sm:!py-2 !text-xs sm:!text-sm"
                  >
                    {g === "all" ? t("Toàn quốc", "All") : `Lớp ${g}`}
                  </button>
                ))}
              </div>

              <div className="dp-tabs">
                <button
                  type="button"
                  aria-pressed={lbSort === "xp"}
                  onClick={() => setLbSort("xp")}
                  className="whitespace-nowrap !py-1.5 !px-3"
                >
                  XP
                </button>
                <button
                  type="button"
                  aria-pressed={lbSort === "streak"}
                  onClick={() => setLbSort("streak")}
                  className="whitespace-nowrap !py-1.5 !px-3"
                >
                  <Flame size={13} />
                  Streak
                </button>
              </div>
            </div>
          </div>

          {/* Clean Top-3 Podium */}
          <div className="dawn-podium-row pt-2">
            {([2, 1, 3] as const).map((place, idx) => {
              const entry = top3[idx];
              const isFirst = place === 1;
              return (
                <div
                  key={place}
                  data-place={place}
                  className={`dawn-podium-card ${
                    isFirst ? "order-1 md:order-2" : place === 2 ? "order-2 md:order-1" : "order-3"
                  }`}
                >
                  <span
                    className={`inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-xs font-extrabold ${
                      isFirst
                        ? "bg-[#ffbf31] text-[#3a2202]"
                        : place === 2
                        ? "bg-[#eceefa] text-[#384366]"
                        : "bg-[#ffe8d6] text-[#8a4512]"
                    }`}
                  >
                    {isFirst ? <Crown size={13} /> : <Medal size={13} />}
                    Top {place}
                  </span>

                  {entry ? (
                    <>
                      <UserAvatar
                        entry={entry}
                        sizeClass={isFirst ? "w-16 h-16" : "w-14 h-14"}
                        textClass={isFirst ? "text-lg" : "text-sm"}
                      />
                      <div className="space-y-0.5 max-w-full">
                        <div className="font-bold text-sm sm:text-base text-[#182449] truncate">
                          {entry.full_name}
                          {entry.is_current_user && (
                            <span className="ml-1.5 text-[10px] px-1.5 py-0.5 rounded-full bg-[#414ee8] text-white">
                              {t("Bạn", "You")}
                            </span>
                          )}
                        </div>
                        <div className="text-xs text-[#64708c] truncate">
                          {entry.grade ? `Lớp ${entry.grade}` : t("Thành viên", "Member")}
                          {entry.school ? ` · ${entry.school}` : ""}
                        </div>
                      </div>
                      <div className="flex items-center gap-2 pt-1">
                        <span className="px-2.5 py-1 rounded-full bg-[#eceeff] text-[#323ec4] font-mono-num text-xs font-extrabold">
                          {entry.xp.toLocaleString("vi-VN")} XP
                        </span>
                        <span className="px-2 py-1 rounded-full bg-[#fff4d4] text-[#8a5108] font-mono-num text-xs font-bold inline-flex items-center gap-1">
                          <Flame size={12} />
                          {entry.current_streak}d
                        </span>
                      </div>
                    </>
                  ) : (
                    <div className="py-5 text-xs text-[#7c87a3]">
                      {t("Đang chờ chủ nhân mới", "Open spot")}
                    </div>
                  )}
                </div>
              );
            })}
          </div>

          {/* Clean Single Ranked Table */}
          {entries.length > 0 && (
            <div className="space-y-3">
              <div className="overflow-x-auto rounded-2xl border border-[#222f5c1a]">
                <table className="w-full text-left text-xs sm:text-sm">
                  <thead className="bg-[#f5f7fe] text-[#455070] font-bold border-b border-[#222f5c16]">
                    <tr>
                      <th className="py-2.5 px-2 sm:py-3 sm:px-4">
                        <span className="sm:hidden">#</span>
                        <span className="hidden sm:inline">{t("Hạng", "Rank")}</span>
                      </th>
                      <th className="py-2.5 px-1.5 sm:py-3 sm:px-4">{t("Thành viên", "Member")}</th>
                      <th className="py-3 px-4 hidden md:table-cell">{t("Trường / Khối", "School")}</th>
                      <th className="py-3 px-4 text-center hidden sm:table-cell">{t("Bài học", "Lessons")}</th>
                      <th className="py-2.5 px-1.5 sm:py-3 sm:px-4 text-center">Streak</th>
                      <th className="py-2.5 px-2 sm:py-3 sm:px-4 text-right">XP</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-[#222f5c10]">
                    {visibleEntries.map((entry) => (
                      <tr
                        key={entry.user_id}
                        className={
                          entry.is_current_user
                            ? "bg-[#eef0ff] font-semibold"
                            : "hover:bg-[#fafbff] transition-colors"
                        }
                      >
                        <td className="py-2.5 px-2 sm:py-3 sm:px-4 font-mono-num font-bold text-[#52607a] whitespace-nowrap">
                          #{entry.rank}
                        </td>
                        <td className="py-2.5 px-1.5 sm:py-3 sm:px-4">
                          <div className="flex items-center gap-1.5 sm:gap-2.5 min-w-0">
                            <UserAvatar entry={entry} sizeClass="w-6 h-6 sm:w-8 sm:h-8" textClass="text-[9.5px] sm:text-[11px]" />
                            <span className="font-bold text-[#182449] truncate max-w-[96px] sm:max-w-none">
                              {entry.full_name}
                              {entry.is_current_user && (
                                <span className="ml-1 text-[10px] px-1.5 py-0.5 rounded-full bg-[#414ee8] text-white">
                                  {t("Bạn", "You")}
                                </span>
                              )}
                            </span>
                          </div>
                        </td>
                        <td className="py-3 px-4 text-[#52607a] hidden md:table-cell">
                          {entry.grade ? `Lớp ${entry.grade}` : "—"}
                          {entry.school ? ` · ${entry.school}` : ""}
                        </td>
                        <td className="py-3 px-4 text-center font-mono-num text-[#455070] hidden sm:table-cell">
                          {entry.completed_lessons}/{totalLessons}
                        </td>
                        <td className="py-2.5 px-1.5 sm:py-3 sm:px-4 text-center whitespace-nowrap">
                          <span className="inline-flex items-center gap-0.5 sm:gap-1 px-1.5 sm:px-2 py-0.5 rounded-full bg-[#fff4d4] text-[#8a5108] font-mono-num font-bold text-[10.5px] sm:text-xs">
                            <Flame size={10} />
                            {entry.current_streak}d
                          </span>
                        </td>
                        <td className="py-2.5 px-2 sm:py-3 sm:px-4 text-right font-mono-num font-extrabold text-[#414ee8] whitespace-nowrap text-[11px] sm:text-sm">
                          {entry.xp.toLocaleString("vi-VN")} XP
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>

              {entries.length > 10 && (
                <div className="flex justify-center">
                  <button
                    type="button"
                    onClick={() => setShowAllRankings((v) => !v)}
                    className="dp-btn-ghost text-xs"
                  >
                    <ChevronDown
                      size={14}
                      className={showAllRankings ? "rotate-180 transition-transform" : "transition-transform"}
                    />
                    {showAllRankings
                      ? t("Thu gọn danh sách", "Show less")
                      : t(`Xem thêm (${entries.length - 10} thành viên)`, `Show more (${entries.length - 10})`)}
                  </button>
                </div>
              )}
            </div>
          )}
        </section>
      )}

      {/* TAB 2: AIRY BADGES GRID */}
      {activeTab === "badges" && (
        <section className="dp-card p-5 sm:p-7 space-y-5">
          <div className="flex flex-wrap items-center justify-between gap-3">
            <div>
              <h2 className="dp-h2 flex items-center gap-2">
                <Award size={20} className="text-[#414ee8]" />
                {t("Huy hiệu thành tựu", "Achievement badges")} ({unlockedCount}/{achievements.length})
              </h2>
              <p className="dp-subtitle mt-0.5 inline-flex items-center gap-1.5">
                <Sparkles size={14} className="text-[#d38a26]" />
                {t("Mỗi huy hiệu mở khóa thưởng thêm +30 XP.", "Each unlocked badge awards +30 XP.")}
              </p>
            </div>

            <div className="dp-tabs">
              {(
                [
                  { id: "all", label: t("Tất cả", "All") },
                  { id: "unlocked", label: t("Đã mở", "Unlocked") },
                  { id: "locked", label: t("Chưa mở", "Locked") },
                ] as const
              ).map((f) => (
                <button
                  key={f.id}
                  type="button"
                  aria-pressed={badgeFilter === f.id}
                  onClick={() => setBadgeFilter(f.id)}
                >
                  {f.label}
                </button>
              ))}
            </div>
          </div>

          <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-4">
            {filteredBadges.map((badge) => {
              const pct = Math.min(
                100,
                Math.round((badge.progress / Math.max(1, badge.target)) * 100)
              );
              return (
                <div
                  key={badge.id}
                  className={`rounded-2xl p-4 border transition-colors ${
                    badge.unlocked
                      ? "bg-[#fffaf0] border-[#ecc054]"
                      : "bg-[#fafbff] border-[#222f5c18]"
                  }`}
                >
                  <div className="flex items-start gap-3">
                    <div
                      className={`w-10 h-10 rounded-xl flex items-center justify-center shrink-0 ${
                        badge.unlocked
                          ? "bg-[#ffbf31] text-[#3a2202]"
                          : "bg-[#eceefa] text-[#7883a0]"
                      }`}
                    >
                      {badge.unlocked ? <CheckCircle2 size={19} /> : <Lock size={17} />}
                    </div>
                    <div className="min-w-0 flex-1 space-y-1">
                      <div className="font-bold text-sm text-[#182449]">{badge.title}</div>
                      <p className="text-xs text-[#52607a] leading-relaxed">{badge.description}</p>
                    </div>
                  </div>
                  <div className="mt-4 space-y-1.5">
                    <div className="h-1.5 w-full rounded-full bg-[#e6eaf7] overflow-hidden">
                      <div
                        className="h-full rounded-full transition-all"
                        style={{
                          width: `${pct}%`,
                          background: badge.unlocked ? "#e29f15" : "#414ee8",
                        }}
                      />
                    </div>
                    <div className="flex justify-between text-[11px] font-mono-num font-bold text-[#64708c]">
                      <span>
                        {Math.round(badge.progress)}/{Math.round(badge.target)}
                      </span>
                      <span>{pct}%</span>
                    </div>
                  </div>
                </div>
              );
            })}
          </div>
        </section>
      )}

      {/* TAB 3: SUBJECT PROGRESS & FOCUS REVIEW */}
      {activeTab === "progress" && (
        <div className="grid lg:grid-cols-12 gap-6 items-start">
          <section className="lg:col-span-6 dp-card p-5 sm:p-6 space-y-4">
            <h2 className="dp-h2 flex items-center gap-2">
              <GraduationCap size={20} className="text-[#414ee8]" />
              {t("Tiến độ theo môn học", "Progress by subject")}
            </h2>
            <div className="space-y-4">
              {subjectList.map((subj) => (
                <div key={subj.id} className="space-y-2">
                  <div className="flex items-center justify-between text-sm font-bold">
                    <button
                      type="button"
                      onClick={() => onOpenSubject(subj.id, grade === "all" ? undefined : grade)}
                      className="text-[#182449] hover:text-[#414ee8]"
                    >
                      {SUBJECT_LABELS[subj.id] || subj.name}
                    </button>
                    <span className="font-mono-num text-xs text-[#414ee8]">
                      {subj.completed_lessons}/{subj.total_lessons} ({subj.progress_percent}%)
                    </span>
                  </div>
                  <div className="h-2.5 w-full rounded-full bg-[#eceefa] overflow-hidden">
                    <div
                      className="h-full rounded-full bg-[#414ee8] transition-all"
                      style={{ width: `${Math.min(100, subj.progress_percent)}%` }}
                    />
                  </div>
                </div>
              ))}
            </div>
          </section>

          <section className="lg:col-span-6 dp-card p-5 sm:p-6 space-y-4">
            <div className="flex items-center justify-between gap-2">
              <h2 className="dp-h2 flex items-center gap-2">
                <AlertTriangle size={19} className="text-[#d38a26]" />
                {t("Chương cần ôn thêm", "Chapters to focus on")}
              </h2>
              <button type="button" onClick={onOpenExamHub} className="dawn-link">
                {t("Luyện đề ngay", "Practice exams")}
              </button>
            </div>

            {weakChapters.length === 0 ? (
              <div className="dp-card-soft p-5 text-sm text-[#52607a] leading-relaxed">
                {t(
                  "Chưa phát hiện chương yếu. Hoàn thành thêm bài trắc nghiệm hoặc đề thi thử để hệ thống gợi ý chính xác phần cần ôn.",
                  "No weak chapters detected yet. Complete more quizzes or mock exams for tailored suggestions."
                )}
              </div>
            ) : (
              <div className="space-y-2.5">
                {weakChapters.slice(0, 5).map((wc, idx) => (
                  <div
                    key={`${wc.subject_id}-${wc.chapter}-${idx}`}
                    className="rounded-2xl bg-[#fff8e6] border border-[#f0cf7b] px-4 py-3 flex items-center justify-between gap-3"
                  >
                    <div className="min-w-0">
                      <div className="font-bold text-sm text-[#182449] truncate">{wc.chapter}</div>
                      <div className="text-xs text-[#7c5612] mt-0.5">
                        {wc.subject_name} · {wc.attempts} {t("lượt làm", "attempts")}
                      </div>
                    </div>
                    <button
                      type="button"
                      onClick={() => onOpenSubject(wc.subject_id)}
                      className="px-3 py-1.5 rounded-xl bg-white border border-[#e7be5d] font-mono-num text-xs font-bold text-[#7c4c08] hover:bg-[#ffefc6] shrink-0"
                    >
                      {wc.accuracy_percent}% · {t("Ôn", "Review")}
                    </button>
                  </div>
                ))}
              </div>
            )}
          </section>
        </div>
      )}
    </div>
  );
};
