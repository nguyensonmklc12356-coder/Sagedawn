import { useEffect, useRef, useState, type ComponentProps } from "react";
import {
  Bell, BookOpen, ChevronDown, ClipboardList, Flame, FlaskConical, FolderHeart, GraduationCap,
  LogOut, Menu, Settings, ShieldCheck, Store, Trophy, UserRound, X
} from "lucide-react";
import { useLanguage } from "../../context/LanguageContext";
import { resolveMediaUrl } from "../../api/http";
import type { UserOut } from "../../types";
import { GlobalSearchBar } from "../GlobalSearchBar";

interface DawnHeaderProps {
  search: ComponentProps<typeof GlobalSearchBar>;
  user: UserOut | null;
  initials: string;
  loading: boolean;
  unread: boolean;
  streak: number;
  onRead: () => void;
  onHome: () => void;
  activePage: "home" | "lessons" | "labs" | "exams" | "resources" | null;
  onStudy: () => void;
  onExams: () => void;
  onCommunity: () => void;
  onLibrary: () => void;
  onProfile: () => void;
  onAuth: () => void;
  onLogout?: () => void;
  onStreak: () => void;
  onAchievements: () => void;
  onAdmin: () => void;
}

export function DawnBrand() {
  return (
    <span className="dawn-brand">
      <span className="dawn-mark" aria-hidden="true"><i /><b /></span>
      Sagedawn
    </span>
  );
}

export function DawnHeader({
  search, user, initials, loading, unread, streak, onRead, onHome, activePage, onStudy, onExams,
  onCommunity, onLibrary, onProfile, onAuth, onLogout, onStreak, onAchievements, onAdmin
}: DawnHeaderProps) {
  const { t } = useLanguage();
  const [panel, setPanel] = useState("");
  const bar = useRef<HTMLElement>(null);
  useEffect(() => {
    if (!panel) return;
    const outside = (event: PointerEvent) => {
      if (!bar.current?.contains(event.target as Node)) setPanel("");
    };
    const escape = (event: KeyboardEvent) => {
      if (event.key === "Escape") setPanel("");
    };
    document.addEventListener("pointerdown", outside);
    document.addEventListener("keydown", escape);
    return () => {
      document.removeEventListener("pointerdown", outside);
      document.removeEventListener("keydown", escape);
    };
  }, [panel]);

  const toggle = (name: string) => setPanel(panel === name ? "" : name);
  const study = <>
    <button onClick={onStudy}><BookOpen />{t("Lý thuyết", "Theory")}</button>
    <button onClick={search.onOpenPractice}><ClipboardList />{t("Bài tập", "Practice")}</button>
  </>;
  const resources = <>
    <button onClick={onCommunity}><Store />{t("Chợ học liệu", "Community")}</button>
    <button onClick={onLibrary}><FolderHeart />{t("Thư viện của tôi", "My library")}</button>
  </>;
  const account = (isMobileDrawer: boolean) => <>
    <button onClick={onProfile}><UserRound />{t("Hồ sơ cá nhân", "Profile")}</button>
    <button onClick={onAchievements}><Trophy />{t("Thành tích", "Achievements")}</button>
    <button onClick={onStreak}><Flame />{t("Chuỗi học", "Streak")} · {streak} {t("ngày", "days")}</button>
    <button onClick={search.onOpenSettings}><Settings />{t("Cài đặt & Tài khoản", "Settings & Account")}</button>
    {user?.role === "admin" && <button onClick={onAdmin}><ShieldCheck />{t("Quản trị", "Admin")}</button>}
    {user && onLogout ? (
      <>
        <hr />
        <button onClick={onLogout} className="text-[#c23346]"><LogOut />{t("Đăng xuất", "Sign out")}</button>
      </>
    ) : !user && !isMobileDrawer ? (
      <button onClick={onAuth}><UserRound />{t("Đăng nhập", "Sign in")}</button>
    ) : null}
  </>;
  return (
    <header className="dawn-header" ref={bar} onClick={event => {
      const target = event.target as Element;
      if (target.closest(".dawn-pop button, .dawn-search, a, nav > button") && !target.closest(".dawn-alert-link")) setPanel("");
    }}>
      <div className="dawn-wrap dawn-bar">
        <a href="/" onClick={event => { event.preventDefault(); onHome(); window.scrollTo(0, 0); }} aria-label="Sagedawn"><DawnBrand /></a>
        <nav aria-label={t("Điều hướng chính", "Main navigation")}>
          <a aria-current={activePage === "home" ? "page" : undefined} href="/" onClick={event => { event.preventDefault(); onHome(); window.scrollTo(0, 0); }}>{t("Trang chủ", "Home")}</a>
          <div className="dawn-anchor">
            <button aria-current={activePage === "lessons" ? "page" : undefined} aria-expanded={panel === "lessons"} onClick={() => toggle("lessons")}>{t("Bài học", "Lessons")} <ChevronDown /></button>
            {panel === "lessons" && <div className="dawn-pop">{study}</div>}
          </div>
          <button aria-current={activePage === "labs" ? "page" : undefined} onClick={search.onOpenSandbox}>{t("Phòng lab", "Labs")}</button>
          <button aria-current={activePage === "exams" ? "page" : undefined} onClick={onExams}>{t("Luyện thi", "Exams")}</button>
          <div className="dawn-anchor">
            <button aria-current={activePage === "resources" ? "page" : undefined} aria-expanded={panel === "resources"} onClick={() => toggle("resources")}>{t("Học liệu", "Resources")} <ChevronDown /></button>
            {panel === "resources" && <div className="dawn-pop">{resources}</div>}
          </div>
        </nav>
        <div className="dawn-tools">
          <div className="dawn-search" onFocus={() => setPanel("")}><GlobalSearchBar {...search} /></div>
          <div className="dawn-anchor">
            <button className="dawn-bell" aria-label={t("Thông báo", "Notifications")} aria-expanded={panel === "news"}
              onClick={() => { toggle("news"); onRead(); }}>
              <Bell />{unread && <i />}
            </button>
            {panel === "news" && <div className="dawn-pop dawn-end">
              <button onClick={onExams}>{t("Luyện đề theo cấu trúc 3 phần", "Try three-part exams")}</button>
              <button onClick={search.onOpenSettings}>{t("Tải bài học để đọc ngoại tuyến", "Save lessons offline")}</button>
            </div>}
          </div>
          {user ? <button className="dawn-user" aria-expanded={panel === "user"} onClick={() => toggle("user")} aria-label={user.full_name}>
            {user.avatar_url ? <img alt="" src={resolveMediaUrl(user.avatar_url)} /> : <span>{initials}</span>}<ChevronDown />
          </button> : <button className="dawn-auth" onClick={onAuth}>{loading ? "…" : t("Đăng nhập", "Sign in")}</button>}
          <button className="dawn-menu" aria-expanded={panel === "mobile"} aria-label="Menu" onClick={() => toggle("mobile")}>
            {panel === "mobile" ? <X /> : <Menu />}
          </button>
        </div>
        {(panel === "user" || panel === "mobile") && <div className="dawn-pop dawn-end">
          {panel === "mobile" && <>{study}
            <button aria-current={activePage === "labs" ? "page" : undefined} onClick={search.onOpenSandbox}><FlaskConical />{t("Phòng lab", "Labs")}</button>
            <button aria-current={activePage === "exams" ? "page" : undefined} onClick={onExams}><GraduationCap />{t("Luyện thi", "Exams")}</button>{resources}<hr /></>}
          <button className="dawn-alert-link" onClick={() => { onRead(); setPanel("news"); }}><Bell />{t("Thông báo", "Notifications")}</button>
          {account(panel === "mobile")}
        </div>}
      </div>
    </header>
  );
}
