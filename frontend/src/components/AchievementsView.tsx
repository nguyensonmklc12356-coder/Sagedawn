import React, { useCallback, useEffect, useMemo, useRef, useState } from "react";
import {
  AlertTriangle,
  ArrowLeft,
  Award,
  BookOpen,
  CalendarCheck,
  CheckCircle2,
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
import {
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
}

const SUBJECT_LABELS: Record<SubjectId, string> = {
  math: "Toán học",
  physics: "Vật lí",
  chemistry: "Hóa học",
};

const AVATAR_GRADIENTS = [
  "from-indigo-500 to-sky-500",
  "from-amber-500 to-orange-500",
  "from-emerald-500 to-teal-500",
  "from-violet-500 to-fuchsia-500",
  "from-rose-500 to-pink-500",
  "from-cyan-500 to-blue-600",
];

function getInitials(name: string): string {
  const parts = (name || "SD").trim().split(/\s+/);
  if (parts.length === 1) return parts[0].slice(0, 2).toUpperCase();
  return `${parts[0][0] || ""}${parts[parts.length - 1][0] || ""}`.toUpperCase();
}

function getAvatarGradient(userId: string): string {
  let hash = 0;
  for (let i = 0; i < userId.length; i += 1) {
    hash = (hash * 31 + userId.charCodeAt(i)) | 0;
  }
  return AVATAR_GRADIENTS[Math.abs(hash) % AVATAR_GRADIENTS.length];
}

const UserAvatar: React.FC<{
  entry: LeaderboardEntryOut;
  sizeClass: string;
  ringClass?: string;
  textClass?: string;
}> = ({ entry, sizeClass, ringClass = "ring-2 ring-white", textClass = "text-sm" }) => {
  const resolvedSrc = entry.avatar_url ? resolveMediaUrl(entry.avatar_url) : "";
  if (resolvedSrc) {
    return (
      <img
        src={resolvedSrc}
        alt={entry.full_name}
        referrerPolicy="no-referrer"
        className={`${sizeClass} rounded-full object-cover bg-white ${ringClass}`}
      />
    );
  }
  return (
    <div
      className={`${sizeClass} rounded-full bg-gradient-to-br ${getAvatarGradient(
        entry.user_id
      )} text-white font-extrabold flex items-center justify-center shadow-inner ${ringClass} ${textClass}`}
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
}) => {
  const { user, sessionVersion } = useAuth();
  const { t } = useLanguage();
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
  const achievements = useMemo(
    () => dashboard?.achievements ?? [],
    [dashboard?.achievements]
  );
  const weakChapters = dashboard?.weak_chapters ?? [];
  const subjectList = dashboard?.subject_progress ?? subjects;
  const totalLessons =
    overview?.total_lessons && overview.total_lessons > 0
      ? overview.total_lessons
      : subjectList.reduce((s, item) => s + item.total_lessons, 0) || 97;

  const entries = leaderboard?.entries ?? [];
  const top1 = entries[0] ?? null;
  const top2 = entries[1] ?? null;
  const top3 = entries[2] ?? null;
  const restEntries = entries.slice(3);

  const unlockedCount = useMemo(
    () => achievements.filter((a) => a.unlocked).length,
    [achievements]
  );

  const last7Days = useMemo(() => {
    const activeCount = Math.min(7, streak?.current_streak ?? 0);
    return Array.from({ length: 7 }, (_, i) => {
      const dayFromRight = 6 - i;
      const isLit = dayFromRight < activeCount;
      return {
        key: i,
        label: i === 6 ? "Hôm nay" : `-${6 - i}n`,
        isLit,
      };
    });
  }, [streak?.current_streak]);

  const renderPodiumSlot = (
    entry: LeaderboardEntryOut | null,
    place: 1 | 2 | 3
  ) => {
    const isFirst = place === 1;
    const isSecond = place === 2;

    const pedestalHeight = isFirst ? "min-h-[250px] sm:min-h-[270px]" : isSecond ? "min-h-[215px]" : "min-h-[200px]";
    const pedestalBg = isFirst
      ? "bg-gradient-to-b from-[#FEF3C7] via-[#FFFBEB] to-white border-amber-300 shadow-[0_6px_0_#F59E0B,0_20px_38px_-8px_rgba(245,158,11,0.38)]"
      : isSecond
      ? "bg-gradient-to-b from-[#F1F5F9] via-[#F8FAFC] to-white border-slate-300 shadow-[0_5px_0_#94A3B8,0_16px_28px_-8px_rgba(100,116,139,0.26)]"
      : "bg-gradient-to-b from-[#FFEDD5] via-[#FFF7ED] to-white border-orange-300 shadow-[0_5px_0_#EA580C,0_16px_28px_-8px_rgba(234,88,12,0.22)]";

    const ringClass = isFirst
      ? "ring-4 ring-amber-400 shadow-[0_0_24px_rgba(251,191,36,0.65)]"
      : isSecond
      ? "ring-4 ring-slate-300 shadow-[0_0_16px_rgba(148,163,184,0.45)]"
      : "ring-4 ring-orange-300 shadow-[0_0_16px_rgba(251,146,60,0.45)]";

    return (
      <div
        className={`flex flex-col items-center justify-end ${
          isFirst ? "order-1 sm:order-2" : isSecond ? "order-2 sm:order-1" : "order-3"
        }`}
      >
        <div
          className={`w-full rounded-3xl border-2 p-4 sm:p-5 flex flex-col items-center justify-between text-center relative transition-transform hover:-translate-y-1 ${pedestalHeight} ${pedestalBg}`}
        >
          {/* Top Cup / Medal with Number */}
          <div className="flex flex-col items-center gap-1.5">
            {isFirst ? (
              <div className="relative flex flex-col items-center -mt-9 mb-1">
                <div className="w-14 h-14 rounded-2xl bg-gradient-to-br from-amber-300 via-yellow-400 to-amber-500 border-2 border-white shadow-lg flex items-center justify-center relative">
                  <Trophy className="w-8 h-8 text-amber-950 drop-shadow-xs" />
                  <span className="absolute -bottom-2 px-2 py-0.5 rounded-full bg-amber-950 text-amber-200 font-mono-num text-[11px] font-black border border-amber-300">
                    1
                  </span>
                </div>
              </div>
            ) : (
              <div className="flex items-center gap-1 -mt-7 mb-1">
                <span
                  className={`w-9 h-9 rounded-full border-2 border-white shadow-md flex items-center justify-center font-mono-num text-sm font-black ${
                    isSecond
                      ? "bg-gradient-to-br from-slate-200 to-slate-400 text-slate-900"
                      : "bg-gradient-to-br from-orange-200 to-amber-600 text-white"
                  }`}
                >
                  {place}
                </span>
              </div>
            )}

            {entry ? (
              <>
                <div className="relative mt-1">
                  <UserAvatar
                    entry={entry}
                    sizeClass={isFirst ? "w-20 h-20 sm:w-22 sm:h-22" : "w-16 h-16"}
                    ringClass={ringClass}
                    textClass={isFirst ? "text-xl" : "text-base"}
                  />
                  {isFirst && (
                    <Crown className="w-5 h-5 text-amber-500 fill-amber-400 absolute -top-3 -right-2 rotate-12 drop-shadow" />
                  )}
                </div>

                <div className="mt-2 space-y-0.5 max-w-full">
                  <div className="font-display font-extrabold text-sm sm:text-base text-[#0F2152] truncate px-1">
                    {entry.full_name}
                    {entry.is_current_user && (
                      <span className="ml-1.5 text-[10px] px-1.5 py-0.5 rounded-full bg-indigo-600 text-white align-middle">
                        Bạn
                      </span>
                    )}
                  </div>
                  <div className="text-[11px] text-slate-500 truncate px-1">
                    {entry.grade ? `Lớp ${entry.grade}` : "Thành viên"}
                    {entry.school ? ` · ${entry.school}` : entry.province ? ` · ${entry.province}` : ""}
                  </div>
                </div>
              </>
            ) : (
              <div className="py-6 space-y-2">
                <div className="w-16 h-16 rounded-full border-2 border-dashed border-slate-300 bg-white/70 mx-auto flex items-center justify-center text-slate-400">
                  <Medal className="w-6 h-6 opacity-60" />
                </div>
                <div className="text-xs font-bold text-slate-500">Vị trí Top {place}</div>
                <div className="text-[11px] text-slate-400">Đang chờ chủ nhân mới</div>
              </div>
            )}
          </div>

          {entry && (
            <div className="w-full pt-3 mt-3 border-t border-slate-200/80 flex items-center justify-center gap-2 flex-wrap">
              <span className="px-2.5 py-1 rounded-full bg-indigo-600 text-white font-mono-num text-xs font-extrabold shadow-xs">
                {entry.xp.toLocaleString("vi-VN")} XP
              </span>
              <span className="px-2 py-1 rounded-full bg-amber-100 text-amber-800 font-mono-num text-[11px] font-bold inline-flex items-center gap-1">
                <Flame className="w-3 h-3 text-amber-600" />
                {entry.current_streak}d
              </span>
            </div>
          )}
        </div>
      </div>
    );
  };

  return (
    <div className="max-w-[1320px] mx-auto px-3 sm:px-7 py-5 sm:py-6 space-y-6 min-w-0">
      {/* 1. HERO: STREAK & PERSONAL ACHIEVEMENT OVERVIEW */}
      <section className="slide-card-3d rounded-3xl bg-gradient-to-br from-[#112365] via-[#2740B0] to-[#4F46E5] text-white p-4 sm:p-7 relative overflow-hidden min-w-0">
        <div
          className="pointer-events-none absolute -right-12 -top-12 w-72 h-72 rounded-full opacity-35"
          style={{ background: "radial-gradient(circle, #FBBF24 0%, transparent 70%)" }}
        />

        <div className="relative z-10 flex flex-col xl:flex-row xl:items-center justify-between gap-6">
          <div className="space-y-3 max-w-2xl">
            <div className="flex flex-wrap items-center gap-2">
              <button
                type="button"
                onClick={onBack}
                className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-full bg-white/15 hover:bg-white/25 border border-white/25 text-xs font-bold text-white transition-colors"
              >
                <ArrowLeft className="w-3.5 h-3.5" />
                {t("Trang chủ", "Home")}
              </button>
              <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-amber-400/20 border border-amber-300/40 text-amber-100 text-[11px] font-bold">
                <Trophy className="w-3.5 h-3.5 text-amber-300" />
                {t("Bảng Vàng Thành Tích & Streak Sagedawn", "Sagedawn Achievements & Streak Leaderboard")}
              </span>
              <button
                type="button"
                onClick={() => void loadAll()}
                disabled={loadingDash || loadingLb}
                className="inline-flex items-center gap-1 px-2.5 py-1 rounded-full bg-white/15 hover:bg-white/25 text-[11px] font-bold text-white"
              >
                <RefreshCw className={`w-3 h-3 ${loadingDash || loadingLb ? "animate-spin" : ""}`} />
                {t("Làm mới", "Refresh")}
              </button>
            </div>

            <h1 className="font-display font-extrabold text-2xl sm:text-3xl tracking-tight">
              {t("Hồ sơ Vinh danh, Chuỗi ngày học & Xếp hạng", "Achievements, Study Streak & Rankings")}
            </h1>
            <p className="text-xs sm:text-sm text-sky-100/95">
              Tích lũy <strong>XP</strong> từ hoàn thành bài học (+20), giữ chuỗi ngày học (+15/ngày), luyện đề thi thử &amp; mở khóa huy hiệu để vươn lên bục Top 1 toàn quốc.
            </p>

            {/* 7-day streak dots */}
            <div className="flex flex-wrap items-center gap-2 pt-1">
              <span className="text-[11px] font-bold text-amber-200 inline-flex items-center gap-1 mr-1">
                <Flame className="w-3.5 h-3.5 text-amber-300" />
                7 ngày gần nhất:
              </span>
              {last7Days.map((d) => (
                <div
                  key={d.key}
                  className={`px-2.5 py-1 rounded-full text-[10.5px] font-bold border ${
                    d.isLit
                      ? "bg-amber-400 text-amber-950 border-amber-200 shadow-xs"
                      : "bg-white/10 text-sky-100/80 border-white/20"
                  }`}
                >
                  {d.label}
                </div>
              ))}
            </div>
          </div>

          {/* 4 Personal KPI Cards */}
          <div className="grid grid-cols-2 sm:grid-cols-4 xl:grid-cols-2 gap-3 shrink-0 xl:w-[370px] min-w-0">
            <div className="rounded-2xl bg-white/15 backdrop-blur-md border border-white/25 p-3.5 min-w-0 break-words">
              <div className="flex items-center gap-1.5 text-[11px] text-amber-200 font-bold">
                <Flame className="w-3.5 h-3.5 text-amber-300" />
                Chuỗi hiện tại
              </div>
              <div className="font-mono-num text-2xl font-extrabold mt-1">
                {streak?.current_streak ?? 0} ngày
              </div>
              <div className="text-[11px] text-sky-100/90">
                Kỷ lục: {streak?.longest_streak ?? 0} ngày
              </div>
            </div>

            <div className="rounded-2xl bg-white/15 backdrop-blur-md border border-white/25 p-3.5 min-w-0 break-words">
              <div className="flex items-center gap-1.5 text-[11px] text-cyan-200 font-bold">
                <Crown className="w-3.5 h-3.5 text-cyan-300" />
                Hạng &amp; Điểm XP
              </div>
              <div className="font-mono-num text-2xl font-extrabold mt-1">
                {leaderboard?.current_user_entry
                  ? `#${leaderboard.current_user_entry.rank}`
                  : "Khách"}
              </div>
              <div className="text-[11px] text-sky-100/90">
                {leaderboard?.current_user_entry
                  ? `${leaderboard.current_user_entry.xp.toLocaleString("vi-VN")} XP`
                  : "Đăng nhập để xếp hạng"}
              </div>
            </div>

            <div className="rounded-2xl bg-white/15 backdrop-blur-md border border-white/25 p-3.5 min-w-0 break-words">
              <div className="flex items-center gap-1.5 text-[11px] text-emerald-200 font-bold">
                <BookOpen className="w-3.5 h-3.5 text-emerald-300" />
                Bài hoàn thành
              </div>
              <div className="font-mono-num text-2xl font-extrabold mt-1">
                {overview?.total_completed_lessons ?? 0}/{totalLessons}
              </div>
              <div className="text-[11px] text-sky-100/90">
                {overview?.overall_progress_percent ?? 0}% chương trình
              </div>
            </div>

            <div className="rounded-2xl bg-white/15 backdrop-blur-md border border-white/25 p-3.5 min-w-0 break-words">
              <div className="flex items-center gap-1.5 text-[11px] text-violet-200 font-bold">
                <GraduationCap className="w-3.5 h-3.5 text-violet-300" />
                Thi thử &amp; Huy hiệu
              </div>
              <div className="font-mono-num text-2xl font-extrabold mt-1">
                {overview && overview.total_exam_attempts > 0
                  ? `${overview.average_exam_score.toFixed(1)}đ`
                  : "—"}
              </div>
              <div className="text-[11px] text-sky-100/90">
                {unlockedCount}/{achievements.length || 6} huy hiệu
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Guest Callout if not signed in */}
      {!user && (
        <div className="glass-card-3d rounded-2xl p-4 flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-l-4 border-l-indigo-600">
          <div className="flex items-center gap-2.5 text-xs sm:text-sm text-slate-700">
            <Users className="w-5 h-5 text-indigo-600 shrink-0" />
            <span>
              Bạn đang xem ở chế độ <strong>Khách</strong>. Đăng nhập tài khoản Google để tên &amp; avatar của bạn xuất hiện trên <strong>Bảng xếp hạng Toàn quốc</strong>!
            </span>
          </div>
          <button
            type="button"
            onClick={onOpenAuth}
            className="btn-3d-primary px-4 py-2 rounded-xl bg-gradient-to-r from-[#5B4CE6] to-[#2563EB] text-white text-xs font-extrabold shrink-0"
          >
            Đăng nhập lên Bảng vàng
          </button>
        </div>
      )}

      {/* 2. LEADERBOARD PODIUM (TOP 1 CENTER CUP + TOP 2/3 + CIRCULAR AVATAR CLUSTER) */}
      <section className="glass-card-3d rounded-3xl p-4 sm:p-7 space-y-6 min-w-0">
        <div className="flex flex-col md:flex-row md:items-center justify-between gap-3">
          <div>
            <h2 className="font-display font-extrabold text-xl sm:text-2xl text-[#0F2152] flex items-center gap-2 tracking-tight">
              <Trophy className="w-6 h-6 text-amber-500" />
              Bảng Xếp Hạng Học Tập ({leaderboard?.total_users ?? 0} thành viên)
            </h2>
            <p className="text-xs text-slate-600 mt-0.5">
              Dữ liệu thời gian thực từ tài khoản học sinh &amp; giáo viên đang hoạt động trên Sagedawn.
            </p>
          </div>

          {/* Filters */}
          <div className="flex flex-wrap items-center gap-2">
            {(["all", 10, 11, 12] as const).map((g) => (
              <button
                key={String(g)}
                type="button"
                onClick={() => setLbGrade(g)}
                className={`px-3 py-1.5 rounded-xl text-xs font-bold transition-all ${
                  lbGrade === g
                    ? "btn-3d-primary bg-gradient-to-r from-[#5B4CE6] to-[#2563EB] text-white"
                    : "pill-3d-glass text-slate-700"
                }`}
              >
                {g === "all" ? "Toàn quốc" : `Lớp ${g}`}
              </button>
            ))}

            <div className="h-5 w-px bg-slate-200 mx-0.5 hidden sm:block" />

            <button
              type="button"
              onClick={() => setLbSort("xp")}
              className={`px-3 py-1.5 rounded-xl text-xs font-bold ${
                lbSort === "xp"
                  ? "bg-amber-500 text-white shadow-xs"
                  : "bg-white border border-slate-200 text-slate-700"
              }`}
            >
              Xếp hạng XP
            </button>
            <button
              type="button"
              onClick={() => setLbSort("streak")}
              className={`px-3 py-1.5 rounded-xl text-xs font-bold inline-flex items-center gap-1 ${
                lbSort === "streak"
                  ? "bg-amber-500 text-white shadow-xs"
                  : "bg-white border border-slate-200 text-slate-700"
              }`}
            >
              <Flame className="w-3.5 h-3.5" />
              Top Streak
            </button>
          </div>
        </div>

        {/* TOP 1-2-3 PODIUM */}
        <div className="pt-8 pb-2">
          <div className="grid grid-cols-1 sm:grid-cols-3 gap-4 sm:gap-5 items-end max-w-4xl mx-auto">
            {renderPodiumSlot(top2, 2)}
            {renderPodiumSlot(top1, 1)}
            {renderPodiumSlot(top3, 3)}
          </div>
        </div>

        {/* CIRCULAR AVATAR CLUSTER FOR OTHER USERS */}
        <div className="rounded-2xl bg-white/80 border border-indigo-100 p-4 sm:p-5 space-y-3">
          <div className="flex flex-wrap items-center justify-between gap-2">
            <h3 className="font-display font-bold text-sm text-slate-800 flex items-center gap-1.5">
              <Users className="w-4 h-4 text-indigo-600" />
              Cộng đồng cùng đua top ({restEntries.length} thành viên tiếp theo)
            </h3>
            <span className="text-[11px] font-semibold text-slate-500">
              Di chuột vào avatar để xem nhanh XP
            </span>
          </div>

          {restEntries.length === 0 ? (
            <div className="text-xs text-slate-500 py-2">
              Hiện chưa có thêm thành viên từ hạng #4 trở đi trong bộ lọc này — hãy mời bạn bè tham gia để lấp đầy vòng tròn vinh danh!
            </div>
          ) : (
            <div className="flex flex-wrap items-center gap-3 pt-1">
              {restEntries.map((entry) => (
                <div
                  key={entry.user_id}
                  title={`#${entry.rank} ${entry.full_name} · ${entry.xp} XP · ${entry.current_streak}d streak`}
                  className="group relative flex flex-col items-center gap-1 w-14"
                >
                  <div className="relative">
                    <UserAvatar
                      entry={entry}
                      sizeClass="w-12 h-12"
                      ringClass={
                        entry.is_current_user
                          ? "ring-2 ring-indigo-600 shadow-md"
                          : "ring-2 ring-white shadow-sm group-hover:ring-indigo-400 transition-all"
                      }
                      textClass="text-xs"
                    />
                    <span className="absolute -bottom-1 -right-1 px-1.5 py-0.2 rounded-full bg-slate-900 text-white font-mono-num text-[9px] font-bold border border-white">
                      #{entry.rank}
                    </span>
                  </div>
                  <span className="text-[10px] font-semibold text-slate-700 truncate w-full text-center">
                    {entry.full_name.split(/\s+/).slice(-1)[0]}
                  </span>
                </div>
              ))}
            </div>
          )}
        </div>

        {/* FULL RANKED TABLE */}
        {entries.length > 0 && (
          <div className="overflow-x-auto rounded-2xl border border-indigo-100 bg-white/95 shadow-2xs">
            <table className="w-full text-left text-xs">
              <thead className="bg-gradient-to-r from-[#EEF3FF] via-[#F3F6FF] to-[#ECF4FF] text-[#0F2152] font-extrabold border-b border-indigo-200/80">
                <tr>
                  <th className="py-2.5 px-3.5">Hạng</th>
                  <th className="py-2.5 px-3.5">Thành viên</th>
                  <th className="py-2.5 px-3.5 hidden sm:table-cell">Trường / Khối</th>
                  <th className="py-2.5 px-3.5 text-center">Bài học</th>
                  <th className="py-2.5 px-3.5 text-center">Streak</th>
                  <th className="py-2.5 px-3.5 text-right">Điểm XP</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-indigo-50">
                {entries.slice(0, 20).map((entry) => (
                  <tr
                    key={entry.user_id}
                    className={
                      entry.is_current_user
                        ? "bg-indigo-50/85 font-semibold"
                        : "hover:bg-indigo-50/40 transition-colors"
                    }
                  >
                    <td className="py-2.5 px-3.5 font-mono-num font-extrabold text-slate-700">
                      #{entry.rank}
                    </td>
                    <td className="py-2.5 px-3.5">
                      <div className="flex items-center gap-2.5">
                        <UserAvatar entry={entry} sizeClass="w-8 h-8" textClass="text-[11px]" />
                        <div className="min-w-0">
                          <div className="font-bold text-[#0F2152] truncate">
                            {entry.full_name}
                            {entry.is_current_user && (
                              <span className="ml-1.5 text-[10px] px-1.5 py-0.5 rounded-full bg-indigo-600 text-white">
                                Bạn
                              </span>
                            )}
                          </div>
                        </div>
                      </div>
                    </td>
                    <td className="py-2.5 px-3.5 text-slate-600 hidden sm:table-cell">
                      {entry.grade ? `Lớp ${entry.grade}` : "—"}
                      {entry.school ? ` · ${entry.school}` : ""}
                    </td>
                    <td className="py-2.5 px-3.5 text-center font-mono-num text-slate-700">
                      {entry.completed_lessons}/{totalLessons}
                    </td>
                    <td className="py-2.5 px-3.5 text-center">
                      <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded-full bg-amber-50 text-amber-700 font-mono-num font-bold">
                        <Flame className="w-3 h-3 text-amber-500" />
                        {entry.current_streak}d
                      </span>
                    </td>
                    <td className="py-2.5 px-3.5 text-right font-mono-num font-extrabold text-indigo-700">
                      {entry.xp.toLocaleString("vi-VN")} XP
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </section>

      {/* 3. ACHIEVEMENT BADGES & SUBJECT / WEAK CHAPTER ANALYSIS */}
      <div className="grid lg:grid-cols-12 gap-5">
        {/* Badges Grid */}
        <section className="lg:col-span-7 glass-card-3d rounded-3xl p-4 sm:p-5 space-y-4 min-w-0">
          <div className="flex flex-wrap items-center justify-between gap-2">
            <h2 className="font-display font-extrabold text-lg text-[#0F2152] flex items-center gap-2">
              <Award className="w-5 h-5 text-indigo-600" />
              Huy hiệu Thành tựu ({unlockedCount}/{achievements.length})
            </h2>
            <span className="text-[11px] font-bold text-indigo-600 inline-flex items-center gap-1">
              <Sparkles className="w-3.5 h-3.5" />
              +30 XP / huy hiệu
            </span>
          </div>

          <div className="grid sm:grid-cols-2 gap-3">
            {achievements.map((badge) => {
              const pct = Math.min(
                100,
                Math.round((badge.progress / Math.max(1, badge.target)) * 100)
              );
              return (
                <div
                  key={badge.id}
                  className={`rounded-2xl p-3.5 border transition-all ${
                    badge.unlocked
                      ? "course-card-3d border-amber-300 bg-gradient-to-br from-amber-50/70 to-white"
                      : "bg-white/75 border-slate-200/80 opacity-85"
                  }`}
                >
                  <div className="flex items-start gap-3">
                    <div
                      className={`w-10 h-10 rounded-xl flex items-center justify-center shrink-0 ${
                        badge.unlocked
                          ? "bg-gradient-to-br from-amber-400 to-orange-500 text-white shadow-sm"
                          : "bg-slate-100 text-slate-400"
                      }`}
                    >
                      {badge.unlocked ? (
                        <CheckCircle2 className="w-5 h-5" />
                      ) : (
                        <Lock className="w-4 h-4" />
                      )}
                    </div>
                    <div className="min-w-0 flex-1 space-y-1.5">
                      <div className="font-bold text-xs sm:text-sm text-slate-900">
                        {badge.title}
                      </div>
                      <div className="text-[11px] text-slate-600 leading-snug">
                        {badge.description}
                      </div>
                      <div className="space-y-1 pt-0.5">
                        <div className="h-1.5 w-full rounded-full bg-slate-200 overflow-hidden">
                          <div
                            className={`h-full rounded-full ${
                              badge.unlocked
                                ? "bg-gradient-to-r from-amber-400 to-orange-500"
                                : "bg-indigo-500"
                            }`}
                            style={{ width: `${pct}%` }}
                          />
                        </div>
                        <div className="flex justify-between text-[10px] font-mono-num font-bold text-slate-500">
                          <span>
                            {Math.round(badge.progress)}/{Math.round(badge.target)}
                          </span>
                          <span>{pct}%</span>
                        </div>
                      </div>
                    </div>
                  </div>
                </div>
              );
            })}
          </div>
        </section>

        {/* Subject Progress & Weak Chapters */}
        <section className="lg:col-span-5 space-y-5 min-w-0">
          <div className="glass-card-3d rounded-3xl p-4 sm:p-5 space-y-3.5 min-w-0">
            <h2 className="font-display font-extrabold text-lg text-[#0F2152] flex items-center gap-2">
              <CalendarCheck className="w-5 h-5 text-emerald-600" />
              Tiến độ theo Môn học
            </h2>
            <div className="space-y-3">
              {subjectList.map((subj) => (
                <div key={subj.id} className="space-y-1.5">
                  <div className="flex items-center justify-between text-xs font-bold">
                    <button
                      type="button"
                      onClick={() =>
                        onOpenSubject(subj.id, grade === "all" ? undefined : grade)
                      }
                      className="text-slate-800 hover:text-indigo-700"
                    >
                      {SUBJECT_LABELS[subj.id] || subj.name}
                    </button>
                    <span className="font-mono-num text-indigo-700">
                      {subj.completed_lessons}/{subj.total_lessons} ({subj.progress_percent}%)
                    </span>
                  </div>
                  <div className="h-2.5 w-full rounded-full bg-slate-200/80 overflow-hidden">
                    <div
                      className="h-full rounded-full bg-gradient-to-r from-indigo-500 to-sky-400"
                      style={{ width: `${Math.min(100, subj.progress_percent)}%` }}
                    />
                  </div>
                </div>
              ))}
            </div>
          </div>

          <div className="glass-card-3d rounded-3xl p-4 sm:p-5 space-y-3.5 min-w-0">
            <div className="flex flex-wrap items-center justify-between gap-2">
              <h2 className="font-display font-extrabold text-lg text-[#0F2152] flex items-center gap-2">
                <AlertTriangle className="w-5 h-5 text-amber-500" />
                Chương cần ôn thêm
              </h2>
              <button
                type="button"
                onClick={onOpenExamHub}
                className="text-xs font-bold text-indigo-600 hover:underline"
              >
                Luyện đề ngay
              </button>
            </div>
            {weakChapters.length === 0 ? (
              <div className="text-xs text-slate-500 bg-white/70 rounded-2xl p-4 border border-slate-200/70">
                Chưa phát hiện chương yếu. Hãy làm thêm bài thi thử THPTQG hoặc trắc nghiệm để hệ thống phân tích lỗ hổng kiến thức cho bạn!
              </div>
            ) : (
              <div className="space-y-2">
                {weakChapters.slice(0, 5).map((wc, idx) => (
                  <div
                    key={`${wc.subject_id}-${wc.chapter}-${idx}`}
                    className="rounded-xl bg-amber-50/80 border border-amber-200 px-3 py-2 flex items-center justify-between gap-2 text-xs"
                  >
                    <div className="min-w-0">
                      <div className="font-bold text-slate-900 truncate">{wc.chapter}</div>
                      <div className="text-[11px] text-slate-500">
                        {wc.subject_name} · {wc.attempts} lượt
                      </div>
                    </div>
                    <button
                      type="button"
                      onClick={() => onOpenSubject(wc.subject_id)}
                      className="px-2.5 py-1 rounded-lg bg-white border border-amber-300 font-mono-num font-bold text-amber-800 shrink-0"
                    >
                      {wc.accuracy_percent}% · Ôn
                    </button>
                  </div>
                ))}
              </div>
            )}
          </div>
        </section>
      </div>
    </div>
  );
};
