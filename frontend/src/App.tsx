import { Suspense, lazy, startTransition, useCallback, useEffect, useRef, useState } from "react";
import {
  ArrowLeft,
  ArrowRight,
  Bell,
  BookOpen,
  ChevronDown,
  Crown,
  Flame,
  FlaskConical,
  GraduationCap,
  FolderHeart,
  Home,
  LogIn,
  Menu,
  Pencil,
  RefreshCw,
  Search,
  Settings,
  ShieldCheck,
  Sparkles,
  Store,
  User as UserIcon,
  WifiOff,
  X,
} from "lucide-react";
import {
  fetchLessonDetail,
  fetchLessons,
  fetchSubjects,
  fetchUserDashboard,
  recordLessonProgress,
  resolveMediaUrl,
} from "./api/client";
import { AchievementsModal } from "./components/AchievementsModal";
import { AuthProfileModal } from "./components/AuthProfileModal";
import { ErrorBoundary } from "./components/ErrorBoundary";
import { ExamHubView } from "./components/ExamHubView";
import { FpsMonitor } from "./components/FpsMonitor";
import { GlobalSearchBar } from "./components/GlobalSearchBar";
import { LessonListView } from "./components/LessonListView";
import { MobileBottomNav, MobileNavTabId } from "./components/MobileBottomNav";
import { OnboardingModal } from "./components/OnboardingModal";
import { PwaInstallPrompt } from "./components/PwaInstallPrompt";
import { StreakPopover } from "./components/StreakPopover";
import { SubjectView } from "./components/SubjectView";
import { EmptyStateCard, PageSkeleton } from "./components/ui/SagedawnUI";
import { WelcomeView } from "./components/WelcomeView";
import { AuthProvider, useAuth } from "./context/AuthContext";
import { LanguageProvider, useLanguage } from "./context/LanguageContext";
import {
  isSafeRouteSegment,
  parsePresetFromSearch,
  safeDecodeURIComponent,
} from "./utils/safeRoute";
import { resolvePresetAssetUrl } from "./utils/assetUrls";

const AddLessonModal = lazy(() =>
  import("./components/AddLessonModal").then((m) => ({ default: m.AddLessonModal }))
);
const LessonWorkspace = lazy(() =>
  import("./components/LessonWorkspace").then((m) => ({ default: m.LessonWorkspace }))
);
const SandboxView = lazy(() =>
  import("./components/SandboxView").then((m) => ({ default: m.SandboxView }))
);
const SearchResultsView = lazy(() =>
  import("./components/SearchResultsView").then((m) => ({ default: m.SearchResultsView }))
);
const CommunityMarketplaceView = lazy(() =>
  import("./components/CommunityMarketplaceView").then((m) => ({
    default: m.CommunityMarketplaceView,
  }))
);
const SplitExamBuilderView = lazy(() =>
  import("./components/SplitExamBuilderView").then((m) => ({
    default: m.SplitExamBuilderView,
  }))
);
const MyLibraryView = lazy(() =>
  import("./components/MyLibraryView").then((m) => ({
    default: m.MyLibraryView,
  }))
);
const PracticeHubView = lazy(() =>
  import("./components/PracticeHubView").then((m) => ({
    default: m.PracticeHubView,
  }))
);
const SimulationGalleryView = lazy(() =>
  import("./components/SimulationGalleryView").then((m) => ({
    default: m.SimulationGalleryView,
  }))
);
const AchievementsView = lazy(() =>
  import("./components/AchievementsView").then((m) => ({
    default: m.AchievementsView,
  }))
);
const ProfileView = lazy(() =>
  import("./components/ProfileView").then((m) => ({
    default: m.ProfileView,
  }))
);
const SettingsView = lazy(() =>
  import("./components/SettingsView").then((m) => ({
    default: m.SettingsView,
  }))
);
const AccountSettingsView = lazy(() =>
  import("./components/AccountSettingsView").then((m) => ({
    default: m.AccountSettingsView,
  }))
);
const AdminDashboardView = lazy(() =>
  import("./components/AdminDashboardView").then((m) => ({
    default: m.AdminDashboardView,
  }))
);
import {
  BookSeries,
  CommunityRemixOut,
  DashboardOut,
  ExamMode,
  GradeFilter,
  LessonDetail,
  LessonListItem,
  PracticeTabMode,
  SimType,
  StudyDifficulty,
  StudyMode,
  SubjectId,
  SubjectSummary,
  WorkspaceLaunchMode,
} from "./types";

type Step =
  | "welcome"
  | "subjects"
  | "lessons"
  | "practice_hub"
  | "sim_gallery"
  | "achievements"
  | "profile"
  | "account"
  | "settings"
  | "admin"
  | "exam"
  | "community"
  | "exam_builder"
  | "library"
  | "search"
  | "workspace"
  | "sandbox"
  | "not_found";

const VALID_SIM_TYPES: SimType[] = [
  "geometry_3d",
  "cubic_func",
  "spring_pendulum",
  "wave_interference",
  "em_wave",
  "sound_speed",
  "sound_frequency",
  "electric_field",
  "dc_circuit",
  "projectile_drag",
  "acid_base_titration",
];

const VALID_SUBJECT_IDS: SubjectId[] = ["math", "physics", "chemistry"];

function isAbortError(err: unknown): boolean {
  if (!err || typeof err !== "object") return false;
  const candidate = err as { name?: unknown; isAborted?: unknown };
  return candidate.name === "AbortError" || candidate.isAborted === true;
}

function AppShell() {
  const {
    user,
    loading: authLoading,
    sessionVersion,
    isSessionUnavailable,
    retrySession,
  } = useAuth();
  const { t } = useLanguage();

  const [step, setStep] = useState<Step>("welcome");
  const stepRef = useRef<Step>(step);
  stepRef.current = step;
  const didInitRouteRef = useRef(false);
  const [grade, setGrade] = useState<GradeFilter>(11);
  const [book, setBook] = useState<BookSeries>("ALL");
  const [selectedSubject, setSelectedSubject] = useState<SubjectId>("physics");
  const [searchQuery, setSearchQuery] = useState("");
  const [navSearch, setNavSearch] = useState("");

  const [subjects, setSubjects] = useState<SubjectSummary[]>([]);
  const [loadingSubjects, setLoadingSubjects] = useState(false);

  const [lessons, setLessons] = useState<LessonListItem[]>([]);
  const [loadingLessons, setLoadingLessons] = useState(false);

  const [activeLesson, setActiveLesson] = useState<LessonDetail | null>(null);
  const activeLessonRef = useRef<LessonDetail | null>(activeLesson);
  activeLessonRef.current = activeLesson;
  const [dashboard, setDashboard] = useState<DashboardOut | null>(null);
  const [workspaceInitialMode, setWorkspaceInitialMode] = useState<WorkspaceLaunchMode>("lesson");
  const [studyMode, setStudyMode] = useState<StudyMode>("theory");
  const [studyDifficulty, setStudyDifficulty] = useState<StudyDifficulty>("all");
  const [practiceTabMode, setPracticeTabMode] = useState<PracticeTabMode>("exercises");
  const [previousStep, setPreviousStep] = useState<Step>("lessons");
  const [loadingDetail, setLoadingDetail] = useState(false);

  // Exam & Lab Verification Preset handoff state (SPEC.md §2.6)
  const [examSlugLink, setExamSlugLink] = useState<string | null>(null);
  const [examRestoreAttemptId, setExamRestoreAttemptId] = useState<string | null>(null);
  const [workspaceLabParams, setWorkspaceLabParams] = useState<Record<string, unknown> | null>(null);
  const [sandboxInitSim, setSandboxInitSim] = useState<SimType | undefined>(undefined);
  const [sandboxInitPreset, setSandboxInitPreset] = useState<Record<string, unknown> | null>(null);
  const [returnToExamAttemptId, setReturnToExamAttemptId] = useState<string | null>(null);
  const [builderRemixDraft, setBuilderRemixDraft] = useState<CommunityRemixOut | null>(null);

  const [showAddModal, setShowAddModal] = useState(false);
  const [showAchievements, setShowAchievements] = useState(false);
  const [showStreakPopover, setShowStreakPopover] = useState(false);
  const [showNotifications, setShowNotifications] = useState(false);
  const [notificationsRead, setNotificationsRead] = useState(false);
  const [showAuthModal, setShowAuthModal] = useState(false);
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);
  const [mobileSearchOpen, setMobileSearchOpen] = useState(false);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);
  const [notFoundPath, setNotFoundPath] = useState("");
  const [sessionBannerDismissed, setSessionBannerDismissed] = useState(false);
  const [retryingSession, setRetryingSession] = useState(false);
  const [onboardingDismissed, setOnboardingDismissed] = useState(false);

  const prevSessionVersionRef = useRef(sessionVersion);
  const dashboardAbortRef = useRef<AbortController | null>(null);
  const dashboardSeqRef = useRef(0);
  const subjectsAbortRef = useRef<AbortController | null>(null);
  const subjectsSeqRef = useRef(0);
  const lessonsAbortRef = useRef<AbortController | null>(null);
  const lessonsSeqRef = useRef(0);
  const openLessonAbortRef = useRef<AbortController | null>(null);
  const openLessonSeqRef = useRef(0);
  const [showFpsHud, setShowFpsHud] = useState<boolean>(() => {
    try {
      const current = localStorage.getItem("sagedawn_fps_hud");
      if (current !== null) return current === "1";
      const legacy = localStorage.getItem("sagedown_fps_hud");
      if (legacy !== null) {
        localStorage.setItem("sagedawn_fps_hud", legacy);
        localStorage.removeItem("sagedown_fps_hud");
        return legacy === "1";
      }
      return false;
    } catch {
      return false;
    }
  });

  const pushPath = useCallback((path: string) => {
    try {
      const currentFull = `${window.location.pathname}${window.location.search}`;
      if (currentFull !== path) {
        window.history.pushState(null, "", path);
      }
    } catch {
      // ignore history errors
    }
  }, []);

  const replacePath = useCallback((path: string) => {
    try {
      const currentFull = `${window.location.pathname}${window.location.search}`;
      if (currentFull !== path) {
        window.history.replaceState(null, "", path);
      }
    } catch {
      // ignore history errors
    }
  }, []);

  useEffect(() => {
    if (!isSessionUnavailable) {
      setSessionBannerDismissed(false);
    }
  }, [isSessionUnavailable]);

  useEffect(() => {
    setOnboardingDismissed(false);
  }, [user?.id]);

  useEffect(() => {
    if (!mobileMenuOpen && !showNotifications) return;
    const onEscape = (e: KeyboardEvent) => {
      if (e.key !== "Escape") return;
      if (mobileMenuOpen) {
        e.preventDefault();
        setMobileMenuOpen(false);
      } else if (showNotifications) {
        e.preventDefault();
        setShowNotifications(false);
      }
    };
    window.addEventListener("keydown", onEscape);
    return () => window.removeEventListener("keydown", onEscape);
  }, [mobileMenuOpen, showNotifications]);

  useEffect(() => {
    return () => {
      dashboardAbortRef.current?.abort();
      subjectsAbortRef.current?.abort();
      lessonsAbortRef.current?.abort();
      openLessonAbortRef.current?.abort();
    };
  }, []);

  const toggleFpsHud = useCallback((next?: boolean) => {
    setShowFpsHud((prev) => {
      const val = next !== undefined ? next : !prev;
      try {
        localStorage.setItem("sagedawn_fps_hud", val ? "1" : "0");
      } catch {
        // ignore storage errors
      }
      return val;
    });
  }, []);

  useEffect(() => {
    const onShortcut = (e: KeyboardEvent) => {
      if ((e.ctrlKey || e.metaKey) && e.shiftKey && e.key.toLowerCase() === "f") {
        e.preventDefault();
        toggleFpsHud();
      }
    };
    window.addEventListener("keydown", onShortcut);
    return () => window.removeEventListener("keydown", onShortcut);
  }, [toggleFpsHud]);

  const loadDashboard = useCallback(async () => {
    dashboardAbortRef.current?.abort();
    const controller = new AbortController();
    dashboardAbortRef.current = controller;
    const seq = ++dashboardSeqRef.current;
    try {
      const data = await fetchUserDashboard({ signal: controller.signal });
      if (seq === dashboardSeqRef.current) {
        setDashboard(data);
      }
    } catch (err) {
      if (isAbortError(err) || seq !== dashboardSeqRef.current) return;
      // keep non-fatal if offline or backend unreachable
    }
  }, []);

  const loadSubjects = useCallback(async () => {
    subjectsAbortRef.current?.abort();
    const controller = new AbortController();
    subjectsAbortRef.current = controller;
    const seq = ++subjectsSeqRef.current;
    setLoadingSubjects(true);
    setErrorMsg(null);
    try {
      const data = await fetchSubjects(grade, book, { signal: controller.signal });
      if (seq === subjectsSeqRef.current) {
        setSubjects(data);
      }
    } catch (err) {
      if (isAbortError(err) || seq !== subjectsSeqRef.current) return;
      setErrorMsg(err instanceof Error ? err.message : "Không thể kết nối Backend API");
    } finally {
      if (seq === subjectsSeqRef.current) {
        setLoadingSubjects(false);
      }
    }
  }, [grade, book]);

  const loadLessons = useCallback(async () => {
    lessonsAbortRef.current?.abort();
    const controller = new AbortController();
    lessonsAbortRef.current = controller;
    const seq = ++lessonsSeqRef.current;
    setLoadingLessons(true);
    setErrorMsg(null);
    try {
      const data = await fetchLessons(
        {
          subject: selectedSubject,
          grade,
          book,
          q: searchQuery,
        },
        { signal: controller.signal }
      );
      if (seq === lessonsSeqRef.current) {
        setLessons(data);
      }
    } catch (err) {
      if (isAbortError(err) || seq !== lessonsSeqRef.current) return;
      setErrorMsg(err instanceof Error ? err.message : "Không thể tải danh sách bài học");
    } finally {
      if (seq === lessonsSeqRef.current) {
        setLoadingLessons(false);
      }
    }
  }, [selectedSubject, grade, book, searchQuery]);

  useEffect(() => {
    window.scrollTo(0, 0);
  }, [step]);

  useEffect(() => {
    if (step === "subjects" || showAchievements || step === "welcome") {
      void loadSubjects();
    }
    if (step === "welcome" || showAchievements || step === "library" || step === "profile") {
      void loadDashboard();
    }
  }, [step, showAchievements, loadSubjects, loadDashboard]);

  useEffect(() => {
    if (step === "lessons" || step === "practice_hub") {
      void loadLessons();
    }
  }, [step, loadLessons]);

  useEffect(() => {
    // Skip initial mount to avoid duplicating loadSubjects() + loadDashboard()
    if (prevSessionVersionRef.current === sessionVersion) return;
    prevSessionVersionRef.current = sessionVersion;

    void loadDashboard();
    void loadSubjects();
    if (stepRef.current === "lessons" || stepRef.current === "practice_hub") {
      void loadLessons();
    }
    if (stepRef.current === "workspace" && activeLessonRef.current) {
      const targetId = activeLessonRef.current.id;
      void fetchLessonDetail(targetId, true)
        .then((fresh) => {
          setActiveLesson((curr) => (curr?.id === targetId ? fresh : curr));
        })
        .catch(() => {});
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [sessionVersion]);

  const openLesson = useCallback(
    async (
      lessonId: string,
      mode: WorkspaceLaunchMode = "lesson",
      difficulty: StudyDifficulty = "all",
      practiceTab?: PracticeTabMode,
      initialLabParams?: Record<string, unknown> | null,
      fromExamAttemptId?: string | null,
      skipPushState = false
    ) => {
      openLessonAbortRef.current?.abort();
      const controller = new AbortController();
      openLessonAbortRef.current = controller;
      const seq = ++openLessonSeqRef.current;

      setErrorMsg(null);
      const loaderTimer = window.setTimeout(() => {
        if (seq === openLessonSeqRef.current) {
          setLoadingDetail(true);
        }
      }, 140);
      try {
        const detail = await fetchLessonDetail(lessonId, false, {
          signal: controller.signal,
        });
        if (seq !== openLessonSeqRef.current) return;
        try {
          localStorage.setItem(
            "sagedawn_last_lesson",
            JSON.stringify({
              id: detail.id,
              title: detail.title,
              chapter: detail.chapter,
              subjectId: detail.subject_id,
              grade: detail.grade,
              mode,
              updatedAt: Date.now(),
            })
          );
        } catch {
          // ignore storage quota errors
        }
        void recordLessonProgress(detail.id, false)
          .then(() => loadDashboard())
          .catch(() => {});
        startTransition(() => {
          setPreviousStep((prev) => (stepRef.current === "workspace" ? prev : stepRef.current));
          setSelectedSubject(detail.subject_id);
          setWorkspaceInitialMode(mode);
          setStudyDifficulty(difficulty);
          setPracticeTabMode(practiceTab ?? (mode === "practice" ? "quiz" : "exercises"));
          setWorkspaceLabParams(initialLabParams ?? null);
          setReturnToExamAttemptId(fromExamAttemptId ?? null);
          setActiveLesson(detail);
          setStep("workspace");
          if (!skipPushState) {
            pushPath(`/bai-hoc/${encodeURIComponent(detail.id)}`);
          }
        });
      } catch (err) {
        if (isAbortError(err) || seq !== openLessonSeqRef.current) return;
        setErrorMsg(err instanceof Error ? err.message : "Không thể mở chi tiết bài học");
      } finally {
        window.clearTimeout(loaderTimer);
        if (seq === openLessonSeqRef.current) {
          setLoadingDetail(false);
        }
      }
    },
    [pushPath, loadDashboard]
  );

  // Open Lab directly from ExamResultView ("Mở Lab kiểm chứng")
  const handleOpenLabFromExam = useCallback(
    (
      lessonId: string | null,
      simType: SimType | null,
      preset: Record<string, unknown> | null,
      attemptId: string
    ) => {
      if (lessonId) {
        void openLesson(lessonId, "lab", "all", undefined, preset, attemptId);
      } else {
        setReturnToExamAttemptId(attemptId);
        setSandboxInitSim(simType && simType !== "none" ? simType : "spring_pendulum");
        setSandboxInitPreset(preset ?? null);
        setStudyMode("simulation");
        setStep("sandbox");
        if (simType && simType !== "none") {
          pushPath(`/lab/${encodeURIComponent(simType)}`);
        }
      }
    },
    [openLesson, pushPath]
  );

  const handleReturnToExamResult = useCallback(() => {
    const attId = returnToExamAttemptId;
    setReturnToExamAttemptId(null);
    setWorkspaceLabParams(null);
    setSandboxInitPreset(null);
    setExamSlugLink(null);
    setExamRestoreAttemptId(attId);
    setStep("exam");
    pushPath("/de-thi");
  }, [pushPath, returnToExamAttemptId]);

  const navigateToNotFound = useCallback((rawPath: string) => {
    const safeDisplay = safeDecodeURIComponent(rawPath) ?? rawPath;
    setNotFoundPath(safeDisplay.slice(0, 120));
    setStep("not_found");
  }, []);

  // Deep Linking on initial load & browser back/forward (SPEC.md §2.6)
  const applyLocationRoute = useCallback(
    (pathname: string, search: string) => {
      const cleanPath = pathname.replace(/\/+$/, "") || "/";
      if (cleanPath === "/de-thi") {
        setExamSlugLink(null);
        setExamRestoreAttemptId(null);
        setStep("exam");
        return;
      }
      if (cleanPath.startsWith("/de-thi/")) {
        const slug = safeDecodeURIComponent(cleanPath.slice("/de-thi/".length));
        if (!slug || !isSafeRouteSegment(slug)) {
          navigateToNotFound(cleanPath);
          return;
        }
        // Preserve query string (e.g., ?mode=instant_practice) for ExamHubView
        setExamSlugLink(slug);
        setExamRestoreAttemptId(null);
        setStep("exam");
        return;
      }
      if (cleanPath === "/mon-hoc") {
        setStep("subjects");
        return;
      }
      if (cleanPath === "/bai-hoc") {
        try {
          const params = new URLSearchParams(search);
          const mon = params.get("mon") as SubjectId | null;
          if (mon && VALID_SUBJECT_IDS.includes(mon)) {
            setSelectedSubject(mon);
          }
        } catch {
          // ignore malformed search query
        }
        setStep("lessons");
        return;
      }
      if (cleanPath.startsWith("/bai-hoc/")) {
        const lid = safeDecodeURIComponent(cleanPath.slice("/bai-hoc/".length));
        if (!lid || !isSafeRouteSegment(lid)) {
          navigateToNotFound(cleanPath);
          return;
        }
        const preset = parsePresetFromSearch(search);
        void openLesson(lid, preset ? "lab" : "lesson", "all", undefined, preset, null, true);
        return;
      }
      if (cleanPath === "/tim-kiem") {
        try {
          const params = new URLSearchParams(search);
          const q = params.get("q") || "";
          setNavSearch(q);
        } catch {
          setNavSearch("");
        }
        setStep("search");
        return;
      }
      if (cleanPath.startsWith("/lab/")) {
        const decodedSim = safeDecodeURIComponent(cleanPath.slice("/lab/".length));
        if (!decodedSim || !isSafeRouteSegment(decodedSim)) {
          navigateToNotFound(cleanPath);
          return;
        }
        const rawSim = decodedSim as SimType;
        const sim = VALID_SIM_TYPES.includes(rawSim) ? rawSim : "spring_pendulum";
        const preset = parsePresetFromSearch(search);
        setSandboxInitSim(sim);
        setSandboxInitPreset(preset);
        setReturnToExamAttemptId(null);
        setStudyMode("simulation");
        setStep("sandbox");
        return;
      }
      if (cleanPath === "/cong-dong") {
        setStep("community");
        return;
      }
      if (cleanPath === "/cong-dong/tao-de") {
        setStep("exam_builder");
        return;
      }
      if (cleanPath === "/thu-vien") {
        setStep("library");
        return;
      }
      if (cleanPath === "/bai-tap") {
        setStudyMode("practice");
        setStep("practice_hub");
        return;
      }
      if (cleanPath === "/mo-phong") {
        setStudyMode("simulation");
        setStep("sim_gallery");
        return;
      }
      if (cleanPath === "/thanh-tich") {
        setStep("achievements");
        return;
      }
      if (cleanPath === "/ho-so") {
        setStep("profile");
        return;
      }
      if (cleanPath === "/tai-khoan") {
        setStep("account");
        return;
      }
      if (cleanPath === "/cai-dat") {
        setStep("settings");
        return;
      }
      if (cleanPath === "/admin" || cleanPath === "/quan-tri") {
        setStep("admin");
        return;
      }
      if (cleanPath === "/") {
        setStep("welcome");
        return;
      }
      navigateToNotFound(cleanPath);
    },
    [openLesson, navigateToNotFound]
  );

  useEffect(() => {
    if (!didInitRouteRef.current) {
      didInitRouteRef.current = true;
      applyLocationRoute(window.location.pathname, window.location.search);
    }
    const onPopState = () => {
      applyLocationRoute(window.location.pathname, window.location.search);
    };
    window.addEventListener("popstate", onPopState);
    return () => window.removeEventListener("popstate", onPopState);
  }, [applyLocationRoute]);

  const handleQuickGeometry3D = async () => {
    setSelectedSubject("math");
    setGrade(11);
    setMobileMenuOpen(false);
    await openLesson("math-11-geometry-3d", "lab");
  };

  const navigateToStudyMode = (targetMode: StudyMode, forcePicker = false) => {
    setMobileMenuOpen(false);
    setReturnToExamAttemptId(null);
    setWorkspaceLabParams(null);
    setStudyMode(targetMode);
    if (forcePicker) {
      setStep("subjects");
      pushPath("/mon-hoc");
      return;
    }
    if (targetMode === "practice") {
      setStep("practice_hub");
      pushPath("/bai-tap");
      return;
    }
    if (targetMode === "simulation") {
      setStep("sim_gallery");
      pushPath("/mo-phong");
      return;
    }
    setStep("lessons");
    pushPath(`/bai-hoc?mon=${encodeURIComponent(selectedSubject)}`);
  };

  const handleQuickPractice = () => {
    navigateToStudyMode("practice");
  };

  const handleSubmitFullSearch = (query: string) => {
    setNavSearch(query);
    setMobileMenuOpen(false);
    setStep("search");
    const trimmed = query.trim();
    pushPath(trimmed ? `/tim-kiem?q=${encodeURIComponent(trimmed)}` : "/tim-kiem");
  };

  const openExamHub = () => {
    setExamSlugLink(null);
    setExamRestoreAttemptId(null);
    setStep("exam");
    setMobileMenuOpen(false);
    pushPath("/de-thi");
  };

  const openExamWithMode = (slug: string, mode: ExamMode = "timed_mock") => {
    const url =
      mode === "instant_practice"
        ? `/de-thi/${encodeURIComponent(slug)}?mode=instant_practice`
        : `/de-thi/${encodeURIComponent(slug)}`;
    pushPath(url);
    setExamSlugLink(slug);
    setExamRestoreAttemptId(null);
    setStep("exam");
    setMobileMenuOpen(false);
  };

  const openCommunityHub = () => {
    setStep("community");
    setMobileMenuOpen(false);
    pushPath("/cong-dong");
  };

  const openExamBuilder = (remixDraft: CommunityRemixOut | null = null) => {
    setBuilderRemixDraft(remixDraft);
    setStep("exam_builder");
    setMobileMenuOpen(false);
    pushPath("/cong-dong/tao-de");
  };

  const openLibraryHub = () => {
    setStep("library");
    setMobileMenuOpen(false);
    pushPath("/thu-vien");
  };

  const openAchievementsPage = () => {
    setStep("achievements");
    setMobileMenuOpen(false);
    pushPath("/thanh-tich");
  };

  const openProfilePage = () => {
    setStep("profile");
    setMobileMenuOpen(false);
    pushPath("/ho-so");
  };

  const openSettingsPage = () => {
    setStep("settings");
    setMobileMenuOpen(false);
    pushPath("/cai-dat");
  };

  const openAccountPage = () => {
    setStep("account");
    setMobileMenuOpen(false);
    pushPath("/tai-khoan");
  };

  const openAdminPage = () => {
    setStep("admin");
    setMobileMenuOpen(false);
    pushPath("/admin");
  };

  const userInitials = user
    ? user.full_name
        .trim()
        .split(/\s+/)
        .slice(-2)
        .map((p) => p[0]?.toUpperCase() || "")
        .join("") || "SD"
    : "HS";

  const navItems = [
    {
      id: "home",
      label: t("Trang chủ", "Home"),
      inBottomBar: true,
      icon: <Home className="w-4 h-4 shrink-0" />,
      active: step === "welcome",
      onClick: () => {
        setStep("welcome");
        setMobileMenuOpen(false);
        pushPath("/");
      },
    },
    {
      id: "theory-hub",
      label: t("Lý thuyết", "Theory"),
      inBottomBar: true,
      icon: <BookOpen className="w-4 h-4 shrink-0" />,
      active:
        ((step === "lessons" || step === "subjects") && studyMode === "theory") ||
        (step === "workspace" && workspaceInitialMode !== "practice" && workspaceInitialMode !== "lab"),
      onClick: () => navigateToStudyMode("theory"),
    },
    {
      id: "practice",
      label: t("Bài tập", "Practice"),
      inBottomBar: false,
      icon: <Pencil className="w-4 h-4 shrink-0" />,
      active:
        step === "practice_hub" ||
        ((step === "lessons" || step === "subjects") && studyMode === "practice") ||
        (step === "workspace" && workspaceInitialMode === "practice"),
      onClick: () => navigateToStudyMode("practice"),
    },
    {
      id: "sandbox",
      label: t("Mô phỏng 2D/3D", "2D/3D Labs"),
      inBottomBar: true,
      icon: <FlaskConical className="w-4 h-4 shrink-0" />,
      active:
        step === "sim_gallery" ||
        ((step === "lessons" || step === "subjects") && studyMode === "simulation") ||
        step === "sandbox" ||
        (step === "workspace" && workspaceInitialMode === "lab"),
      onClick: () => navigateToStudyMode("simulation"),
    },
    {
      id: "exam",
      label: t("Luyện đề / Thi thử", "Mock Exams"),
      inBottomBar: true,
      icon: <GraduationCap className="w-4 h-4 shrink-0" />,
      active: step === "exam",
      onClick: openExamHub,
    },
    {
      id: "community",
      label: t("Chợ học liệu", "Community"),
      inBottomBar: false,
      icon: <Store className="w-4 h-4 shrink-0" />,
      active: step === "community" || step === "exam_builder",
      onClick: openCommunityHub,
    },
    {
      id: "library",
      label: t("Thư viện của tôi", "My Library"),
      inBottomBar: false,
      icon: <FolderHeart className="w-4 h-4 shrink-0" />,
      active: step === "library",
      onClick: openLibraryHub,
    },
    {
      id: "achievements",
      label: t("Thành tích", "Achievements"),
      inBottomBar: true,
      icon: <ShieldCheck className="w-4 h-4 shrink-0" />,
      active: step === "achievements" || showAchievements,
      onClick: openAchievementsPage,
    },
    {
      id: "settings",
      label: t("Cài đặt", "Settings"),
      inBottomBar: false,
      icon: <Settings className="w-4 h-4 shrink-0" />,
      active: step === "settings",
      onClick: openSettingsPage,
    },
    ...(user?.role === "admin"
      ? [
          {
            id: "admin",
            label: t("Quản trị (Admin)", "Admin Panel"),
            inBottomBar: false,
            icon: <Crown className="w-4 h-4 shrink-0 text-amber-300" />,
            active: step === "admin",
            onClick: openAdminPage,
          },
        ]
      : []),
  ];

  const totalLessonsCount =
    dashboard?.overview.total_lessons && dashboard.overview.total_lessons > 0
      ? dashboard.overview.total_lessons
      : subjects.reduce((s, item) => s + item.total_lessons, 0) || 97;

  const isOverlayTopbar = step === "welcome";

  const activeMobileTab: MobileNavTabId | null =
    step === "achievements" || showAchievements
      ? "achievements"
      : step === "welcome"
        ? "welcome"
        : step === "exam"
          ? "exam"
          : step === "sim_gallery" ||
              step === "sandbox" ||
              ((step === "lessons" || step === "subjects") && studyMode === "simulation") ||
              (step === "workspace" && workspaceInitialMode === "lab")
            ? "simulation"
            : ((step === "lessons" || step === "subjects") && studyMode === "theory") ||
                (step === "workspace" &&
                  workspaceInitialMode !== "practice" &&
                  workspaceInitialMode !== "lab")
              ? "theory"
              : null;

  const sidebarContent = (
    <div className="flex flex-col justify-between h-full min-h-[608px] pt-0 pb-0 px-3 select-none relative overflow-x-hidden">
      <div
        className="pointer-events-none absolute top-[28%] -right-12 w-44 h-44 rounded-full opacity-40"
        style={{
          background: "radial-gradient(circle, rgba(56,189,248,0.48) 0%, transparent 70%)",
        }}
      />

      <div className="space-y-1.5 relative z-10 shrink-0">
        <button
          type="button"
          onClick={() => {
            setStep("welcome");
            setMobileMenuOpen(false);
            pushPath("/");
          }}
          className="w-[calc(100%+1.5rem)] -mx-3 flex flex-col items-center text-center group"
        >
          <div className="w-full overflow-hidden">
            <img
              src="/sidebar-top-logo-exact.webp"
              alt="Sagedawn Logo 3D"
              width={448}
              height={168}
              decoding="async"
              style={{
                WebkitMaskImage: "linear-gradient(to bottom, black 82%, transparent 100%)",
                maskImage: "linear-gradient(to bottom, black 82%, transparent 100%)",
              }}
              className="w-full h-[58px] object-cover object-center group-hover:scale-[1.03] transition-transform duration-200 pointer-events-none"
            />
          </div>
          <div className="font-display font-extrabold text-[19px] tracking-tight text-white -mt-1 leading-none drop-shadow-xs">
            Sagedawn
          </div>
          <div className="text-[10.5px] text-sky-200/95 font-medium mt-0.5">
            {t("Học để vươn xa", "Learn to Reach Further")}
          </div>
        </button>

        <nav className="space-y-0.5">
          {navItems.map((item) => (
            <button
              key={item.id}
              type="button"
              onClick={item.onClick}
              className={`w-full flex items-center gap-2.5 px-3 py-[7px] rounded-xl text-[12.5px] font-semibold transition-all text-left ${item.active
                ? "bg-gradient-to-r from-[#7B5CFA] via-[#4C7EFF] to-[#3CC8FF] text-white nav-active-3d"
                : "text-indigo-50/95 hover:text-white hover:bg-white/12 hover:-translate-y-0.5 hover:shadow-[inset_0_1px_0_rgba(255,255,255,0.22),0_4px_12px_rgba(7,15,58,0.35)] active:translate-y-0.5"
                }`}
            >
              <span className={item.active ? "text-white drop-shadow-xs" : "text-[#67B8FF]"}>{item.icon}</span>
              <span className="truncate">{item.label}</span>
              {!item.active && item.inBottomBar && (
                <span className="lg:hidden ml-auto text-[9px] font-bold px-1.5 py-0.5 rounded bg-white/10 text-sky-200/80 shrink-0">
                  {t("Tab dưới", "Bottom")}
                </span>
              )}
              {item.active && <ArrowRight className="w-3.5 h-3.5 ml-auto shrink-0 opacity-95" />}
            </button>
          ))}
        </nav>
      </div>

      <button
        type="button"
        data-testid="sidebar-promo-card"
        onClick={() => navigateToStudyMode("theory", true)}
        className="relative mt-auto -mx-3 w-[calc(100%+1.5rem)] flex-1 min-h-[220px] max-h-[382px] lg:max-h-[334px] overflow-hidden group text-center focus:outline-none block"
      >
        <div className="absolute inset-0 flex items-end justify-center pointer-events-none">
          <div
            data-testid="sidebar-promo-frame"
            className="relative h-full max-w-full aspect-[896/1336]"
          >
            <img
              src="/sidebar-bottom-exact.webp"
              alt="Học tốt hơn mỗi ngày cùng Sagedawn"
              width={448}
              height={668}
              decoding="async"
              style={{
                WebkitMaskImage: "linear-gradient(to bottom, transparent 0%, black 10%)",
                maskImage: "linear-gradient(to bottom, transparent 0%, black 10%)",
              }}
              className="w-full h-full object-contain object-bottom group-hover:scale-[1.02] transition-transform duration-300"
            />
            <div
              data-testid="sidebar-promo-text"
              className="absolute inset-x-0 flex items-center justify-center px-3"
              style={{ top: "36.5%", bottom: "36.5%" }}
            >
              <p className="text-[12px] font-bold text-white leading-[1.35] drop-shadow-[0_2px_10px_rgba(10,20,76,0.9)]">
                {t("Ôn tập ngay", "Quick Review")}
                <br />
                {t(`${totalLessonsCount} bài SGK`, `${totalLessonsCount} Lessons`)}
                <br />
                <span className="text-sky-100 font-extrabold">Sagedawn →</span>
              </p>
            </div>
          </div>
        </div>
      </button>
    </div>
  );

  return (
    <div className="min-h-screen flex bg-[#CEDDFC] mobile-aurora-shell text-[#0F172A] overflow-x-clip">
      {/* Desktop Fixed Cosmic Left Sidebar */}
      <aside className="hidden lg:block w-[224px] shrink-0 sticky top-0 h-screen pt-[env(safe-area-inset-top)] overflow-y-auto overflow-x-hidden bg-gradient-to-b from-[#10205E] via-[#132476] to-[#1D2898] border-r border-[#4A5BE8]/50 shadow-[4px_0_28px_-8px_rgba(13,22,74,0.45)] z-30">
        {sidebarContent}
      </aside>

      {/* Mobile Drawer Sidebar */}
      {mobileMenuOpen && (
        <div
          role="dialog"
          aria-modal="true"
          aria-label={t("Thanh điều hướng", "Navigation drawer")}
          className="fixed inset-0 z-50 lg:hidden flex"
        >
          <div className="w-64 h-full pt-[max(0.75rem,env(safe-area-inset-top))] bg-gradient-to-b from-[#112365] via-[#132476] to-[#1D2898] shadow-2xl overflow-y-auto">
            {sidebarContent}
          </div>
          <button
            type="button"
            aria-label={t("Đóng thanh điều hướng", "Close navigation drawer")}
            className="flex-1 bg-black/50 focus:outline-none focus-visible:ring-2 focus-visible:ring-inset focus-visible:ring-white/80"
            onClick={() => setMobileMenuOpen(false)}
          />
        </div>
      )}

      {/* Right Main Area */}
      <div className="flex-1 min-w-0 flex flex-col relative">
        {/* Dedicated iOS-style Mobile App Header (< lg) */}
        <header
          data-testid="mobile-app-header"
          className={`lg:hidden z-40 min-h-[calc(3.5rem+env(safe-area-inset-top))] pt-[env(safe-area-inset-top)] px-3.5 flex items-center justify-between gap-2 ${
            step === "welcome"
              ? "absolute top-0 inset-x-0 bg-transparent"
              : "sticky top-0 bg-white/85 backdrop-blur-2xl backdrop-saturate-150 border-b border-white/80 shadow-xs"
          }`}
        >
          <div className="flex items-center gap-2 min-w-0">
            <button
              type="button"
              onClick={() => setMobileMenuOpen(true)}
              aria-label="Mở thanh điều hướng"
              className={`w-9 h-9 rounded-full flex items-center justify-center shrink-0 transition-colors ${
                step === "welcome"
                  ? "bg-white/20 backdrop-blur-md border border-white/35 text-white"
                  : "bg-slate-100/90 active:bg-slate-200 text-slate-800"
              }`}
            >
              <Menu className="w-[18px] h-[18px]" />
            </button>

            {step === "welcome" ? (
              <button
                type="button"
                onClick={() => {
                  setStep("welcome");
                  pushPath("/");
                }}
                className="font-display italic font-extrabold text-[19px] tracking-tight text-white drop-shadow-[0_2px_8px_rgba(15,23,42,0.45)] truncate"
              >
                Sagedawn
              </button>
            ) : (
              <button
                type="button"
                onClick={() => {
                  setStep("welcome");
                  pushPath("/");
                }}
                className="inline-flex items-center gap-1.5 text-sm font-extrabold text-slate-900 truncate min-w-0"
              >
                <ArrowLeft className="w-4 h-4 text-indigo-600 shrink-0" />
                <span className="truncate">
                  {step === "lessons" || step === "subjects"
                    ? t("Lý thuyết", "Theory")
                    : step === "practice_hub"
                    ? t("Bài tập", "Practice")
                    : step === "sim_gallery" || step === "sandbox"
                    ? t("Mô phỏng 2D/3D", "2D/3D Labs")
                    : step === "exam"
                    ? t("Thi thử THPTQG", "Mock Exams")
                    : step === "community" || step === "exam_builder"
                    ? t("Chợ học liệu", "Community")
                    : step === "library"
                    ? t("Thư viện", "Library")
                    : step === "achievements"
                    ? t("Thành tích", "Awards")
                    : step === "profile"
                    ? t("Hồ sơ", "Profile")
                    : step === "account"
                    ? t("Tài khoản", "Account")
                    : step === "settings"
                    ? t("Cài đặt", "Settings")
                    : step === "admin"
                    ? t("Quản trị (Admin)", "Admin Panel")
                    : step === "workspace"
                    ? activeLesson?.title || t("Bài học", "Lesson")
                    : step === "not_found"
                    ? t("Không tìm thấy trang", "Page Not Found")
                    : "Sagedawn"}
                </span>
              </button>
            )}
          </div>

          <div className="flex items-center gap-1.5 shrink-0">
            <button
              type="button"
              onClick={() => setShowStreakPopover(true)}
              title="Chuỗi ngày học & Khiên đóng băng Streak"
              className={`h-9 px-2.5 rounded-full text-xs font-extrabold inline-flex items-center gap-1 ${
                step === "welcome"
                  ? "bg-white/20 backdrop-blur-md border border-white/35 text-white"
                  : "bg-amber-50 border border-amber-200 text-amber-700"
              }`}
            >
              <Flame className={`w-3.5 h-3.5 ${step === "welcome" ? "text-amber-300" : "text-amber-500"}`} />
              <span className="font-mono-num">{dashboard?.streak.current_streak ?? 0}</span>
            </button>

            <button
              type="button"
              onClick={() => setMobileSearchOpen((v) => !v)}
              aria-label="Tìm kiếm"
              className={`w-9 h-9 rounded-full flex items-center justify-center ${
                step === "welcome"
                  ? "bg-white/20 backdrop-blur-md border border-white/35 text-white"
                  : "bg-slate-100/90 active:bg-slate-200 text-slate-700"
              }`}
            >
              {mobileSearchOpen ? <X className="w-4 h-4" /> : <Search className="w-4 h-4" />}
            </button>

            {user?.role === "admin" && (
              <button
                type="button"
                onClick={openAdminPage}
                title="Bảng điều khiển Quản trị viên (Admin)"
                className="h-9 px-2.5 rounded-full bg-gradient-to-r from-amber-400 to-orange-500 text-white text-xs font-extrabold inline-flex items-center gap-1 shadow-md"
              >
                <Crown className="w-3.5 h-3.5" />
                <span>Admin</span>
              </button>
            )}

            <button
              type="button"
              onClick={() => (user ? openProfilePage() : setShowAuthModal(true))}
              aria-label={user ? "Hồ sơ cá nhân" : "Đăng nhập"}
              className="w-9 h-9 rounded-full p-0.5 bg-white border border-indigo-200 shadow-2xs flex items-center justify-center overflow-hidden"
            >
              {user?.avatar_url ? (
                <img
                  src={resolvePresetAssetUrl(resolveMediaUrl(user.avatar_url))}
                  alt={user.full_name}
                  width={36}
                  height={36}
                  decoding="async"
                  className="w-full h-full rounded-full object-cover"
                />
              ) : (
                <span className="w-full h-full rounded-full bg-gradient-to-br from-indigo-500 to-violet-600 text-white text-[11px] font-extrabold flex items-center justify-center">
                  {user ? userInitials : <LogIn className="w-3.5 h-3.5" />}
                </span>
              )}
            </button>
          </div>
        </header>

        {/* Mobile Floating Search Overlay */}
        {mobileSearchOpen && (
          <div className="lg:hidden sticky top-14 z-30 px-3.5 py-2.5 bg-white/95 backdrop-blur-xl border-b border-slate-200 shadow-md">
            <GlobalSearchBar
              value={navSearch}
              onChange={(val) => {
                setNavSearch(val);
                if (step === "lessons") setSearchQuery(val);
              }}
              isOverlayTopbar={false}
              onSubmitFullSearch={(q) => {
                setMobileSearchOpen(false);
                handleSubmitFullSearch(q);
              }}
              onOpenLesson={(id, mode) => {
                setMobileSearchOpen(false);
                void openLesson(id, mode);
              }}
              onOpenSandbox={() => {
                setMobileSearchOpen(false);
                setSandboxInitSim(undefined);
                setSandboxInitPreset(null);
                setReturnToExamAttemptId(null);
                setStep("sandbox");
                pushPath("/lab/spring_pendulum");
              }}
              onOpenGeometry3D={() => {
                setMobileSearchOpen(false);
                void handleQuickGeometry3D();
              }}
              onOpenPractice={() => {
                setMobileSearchOpen(false);
                void handleQuickPractice();
              }}
              onOpenSettings={() => {
                setMobileSearchOpen(false);
                openSettingsPage();
              }}
            />
          </div>
        )}

        {/* Desktop Top Floating Translucent Search, PWA & Auth Bar (>= lg) */}
        <header
          className={`hidden lg:flex z-40 min-h-[calc(4rem+env(safe-area-inset-top))] pt-[env(safe-area-inset-top)] px-2.5 sm:px-7 items-center justify-between gap-1.5 sm:gap-4 ${isOverlayTopbar
            ? "absolute top-0 inset-x-0"
            : "sticky top-0 bg-[#E8EFFF]/88 backdrop-blur-xl border-b border-white/75 shadow-[0_6px_20px_-10px_rgba(37,63,168,0.16)]"
            }`}
        >
          <div className="flex items-center gap-1.5 sm:gap-3 flex-1 min-w-0">
            <GlobalSearchBar
              value={navSearch}
              onChange={(val) => {
                setNavSearch(val);
                if (step === "lessons") setSearchQuery(val);
              }}
              isOverlayTopbar={isOverlayTopbar}
              onSubmitFullSearch={handleSubmitFullSearch}
              onOpenLesson={(id, mode) => void openLesson(id, mode)}
              onOpenSandbox={() => {
                setSandboxInitSim(undefined);
                setSandboxInitPreset(null);
                setReturnToExamAttemptId(null);
                setStep("sandbox");
                pushPath("/lab/spring_pendulum");
              }}
              onOpenGeometry3D={() => void handleQuickGeometry3D()}
              onOpenPractice={() => void handleQuickPractice()}
              onOpenSettings={openSettingsPage}
            />
          </div>

          <div className="flex items-center gap-1.5 sm:gap-2.5 shrink-0">
            <PwaInstallPrompt compact />

            <button
              type="button"
              onClick={() => setShowStreakPopover(true)}
              title="Chuỗi ngày học & Khiên đóng băng Streak"
              className={`hidden sm:inline-flex items-center gap-1 px-3 py-1.5 rounded-full text-xs font-extrabold ${isOverlayTopbar
                ? "pill-3d-glass text-amber-700"
                : "bg-amber-50 border border-amber-200 text-amber-700 hover:bg-amber-100 transition-colors"
                }`}
            >
              <Flame className="w-3.5 h-3.5 text-amber-500" />
              <span className="font-mono-num">{dashboard?.streak.current_streak ?? 0}</span>
            </button>

            <button
              type="button"
              onClick={openSettingsPage}
              title="Đổi Khối lớp & Cài đặt"
              className={`hidden sm:inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-full text-xs font-bold ${isOverlayTopbar
                ? "pill-3d-glass text-[#0F2152]"
                : "bg-indigo-50 border border-indigo-200 text-indigo-700 hover:bg-indigo-100 transition-colors"
                }`}
            >
              {grade === "all" ? t("Tất cả khối", "All Grades") : t(`Lớp ${grade}`, `Grade ${grade}`)} · GDPT 2018
              <ChevronDown className="w-3.5 h-3.5 opacity-80" />
            </button>

            <div className="relative">
              <button
                type="button"
                onClick={() => {
                  setShowNotifications((v) => !v);
                  setNotificationsRead(true);
                }}
                aria-label="Thông báo cập nhật"
                className={`relative w-9 h-9 rounded-full flex items-center justify-center ${isOverlayTopbar
                  ? "pill-3d-glass text-[#0F2152]"
                  : "bg-slate-100 border border-slate-200 text-slate-700 hover:bg-slate-200 transition-colors"
                  }`}
              >
                <Bell className="w-4 h-4" />
                {!notificationsRead && (
                  <span className="absolute -top-0.5 -right-0.5 px-1 min-w-[16px] h-4 rounded-full bg-rose-500 text-white text-[9px] font-bold flex items-center justify-center shadow-[0_2px_0_#BE123C,0_4px_8px_rgba(244,63,94,0.45)]">
                    2
                  </span>
                )}
              </button>

              {showNotifications && (
                <div className="fixed left-3 right-3 top-16 sm:absolute sm:left-auto sm:right-0 sm:top-auto sm:mt-2 sm:w-80 rounded-2xl bg-white border border-indigo-100 shadow-[0_20px_44px_-12px_rgba(15,33,82,0.22)] p-4 text-xs text-slate-700 space-y-2.5 z-50 animate-slide-enter">
                  <div className="flex items-center justify-between">
                    <span className="font-display font-extrabold text-[#0F2152] flex items-center gap-1.5">
                      <Sparkles className="w-3.5 h-3.5 text-indigo-600" />
                      {t("Cập nhật mới trên Sagedawn", "What's New on Sagedawn")}
                    </span>
                    <button
                      type="button"
                      onClick={() => setShowNotifications(false)}
                      className="text-slate-400 hover:text-slate-700"
                    >
                      <X className="w-3.5 h-3.5" />
                    </button>
                  </div>
                  <button
                    type="button"
                    onClick={() => {
                      setShowNotifications(false);
                      openExamHub();
                    }}
                    className="w-full text-left p-2.5 rounded-xl bg-indigo-50/75 hover:bg-indigo-100/75 border border-indigo-100 transition-colors"
                  >
                    <div className="font-bold text-[#0F2152]">Kho Luyện đề GDPT 2018 đã mở!</div>
                    <p className="text-slate-600 mt-0.5 leading-relaxed">
                      Đủ 3 định dạng mới (TN 4 lựa chọn, Đúng/Sai, Trả lời ngắn) + Lab kiểm chứng.
                    </p>
                  </button>
                  <div className="p-2.5 rounded-xl bg-emerald-50/75 border border-emerald-100">
                    <div className="font-bold text-[#0F2152]">11 Phòng Lab 2D/3D &amp; Chế độ Offline</div>
                    <p className="text-slate-600 mt-0.5 leading-relaxed">
                      Vào Cài đặt để tải sẵn {totalLessonsCount} bài lý thuyết &amp; KaTeX học mọi lúc không cần mạng.
                    </p>
                  </div>
                </div>
              )}
            </div>

            {user?.role === "admin" && (
              <button
                type="button"
                data-testid="open-admin-page-btn"
                onClick={openAdminPage}
                title="Bảng điều khiển Quản trị viên (Admin)"
                className="inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-full text-xs font-extrabold bg-gradient-to-r from-amber-400 to-orange-500 text-white shadow-md hover:brightness-105 transition-all"
              >
                <Crown className="w-3.5 h-3.5" />
                <span>Admin</span>
              </button>
            )}

            {/* Dedicated Profile Page Button (next to Auth Pill) */}
            <button
              type="button"
              data-testid="open-profile-page-btn"
              onClick={openProfilePage}
              title="Trang Hồ sơ cá nhân & Tùy chỉnh Avatar/Banner"
              className={`inline-flex items-center justify-center gap-1.5 w-9 h-9 p-0 sm:w-auto sm:h-auto sm:px-3 sm:py-1.5 rounded-full text-xs font-bold shrink-0 ${
                step === "profile"
                  ? "btn-3d-primary bg-gradient-to-r from-[#5B4CE6] to-[#2563EB] text-white"
                  : isOverlayTopbar
                  ? "pill-3d-glass text-[#0F2152]"
                  : "bg-white border border-slate-200 text-slate-800 hover:bg-slate-100 transition-colors"
              }`}
            >
              <UserIcon className="w-3.5 h-3.5" />
              <span className="hidden sm:inline">{t("Hồ sơ", "Profile")}</span>
            </button>

            {/* Real Auth / Profile Pill (replaces hardcoded HS pill) */}
            <button
              type="button"
              data-testid="auth-profile-trigger"
              onClick={() => setShowAuthModal(true)}
              className={`inline-flex items-center justify-center gap-0 w-9 h-9 p-0 sm:w-auto sm:h-auto sm:gap-1.5 sm:pl-1 sm:pr-2.5 sm:py-1 rounded-full max-w-[165px] shrink-0 ${isOverlayTopbar
                ? "pill-3d-glass text-[#0F2152]"
                : "bg-slate-100 border border-slate-200 text-slate-800 hover:bg-slate-200 transition-colors"
                }`}
            >
              {user?.avatar_url ? (
                <img
                  src={resolvePresetAssetUrl(resolveMediaUrl(user.avatar_url))}
                  alt={user.full_name}
                  width={28}
                  height={28}
                  decoding="async"
                  className="w-7 h-7 rounded-full object-cover shrink-0 border border-indigo-200"
                />
              ) : (
                <span className="w-7 h-7 rounded-full bg-gradient-to-br from-indigo-500 to-violet-600 text-white text-[11px] font-extrabold flex items-center justify-center shadow-[inset_0_1.5px_0_rgba(255,255,255,0.45),0_2px_6px_rgba(79,70,229,0.45)] shrink-0">
                  {user ? userInitials : <LogIn className="w-3.5 h-3.5" />}
                </span>
              )}
              <span className="hidden sm:inline text-xs font-bold truncate">
                {authLoading ? "..." : user ? user.full_name : t("Đăng nhập", "Sign in")}
              </span>
              {user && <ChevronDown className="hidden sm:inline w-3.5 h-3.5 opacity-90 shrink-0" />}
            </button>
          </div>
        </header>

        {isSessionUnavailable && !sessionBannerDismissed && (
          <div className={`max-w-6xl mx-auto w-full px-4 sm:px-7 ${isOverlayTopbar ? "pt-16" : "mt-4"}`}>
            <div
              role="status"
              aria-live="polite"
              className="p-3.5 rounded-2xl bg-amber-50/95 backdrop-blur-md border border-amber-200 text-amber-900 text-xs sm:text-sm flex flex-wrap items-center justify-between gap-3 shadow-xs"
            >
              <div className="flex items-center gap-2.5 min-w-0">
                <WifiOff className="w-4 h-4 text-amber-600 shrink-0" />
                <span className="font-medium">
                  {t(
                    "Máy chủ xác thực tạm thời không phản hồi. Bạn vẫn có thể duyệt nội dung và thử kết nối lại bất cứ lúc nào.",
                    "Authentication server is temporarily unreachable. You can continue browsing and retry anytime."
                  )}
                </span>
              </div>
              <div className="flex items-center gap-2 shrink-0">
                <button
                  type="button"
                  disabled={retryingSession}
                  onClick={() => {
                    setRetryingSession(true);
                    void retrySession().finally(() => setRetryingSession(false));
                  }}
                  className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-amber-600 hover:bg-amber-700 text-white text-xs font-bold disabled:opacity-60 transition-colors"
                >
                  <RefreshCw className={`w-3.5 h-3.5 ${retryingSession ? "animate-spin" : ""}`} />
                  {retryingSession ? t("Đang thử...", "Retrying...") : t("Thử lại", "Retry")}
                </button>
                <button
                  type="button"
                  onClick={() => setSessionBannerDismissed(true)}
                  className="px-2 py-1 text-xs font-bold text-amber-800 hover:text-amber-950 underline"
                >
                  {t("Ẩn", "Dismiss")}
                </button>
              </div>
            </div>
          </div>
        )}

        {errorMsg && (
          <div className={`max-w-6xl mx-auto w-full px-4 sm:px-7 ${isOverlayTopbar && !(isSessionUnavailable && !sessionBannerDismissed) ? "pt-16" : "mt-4"}`}>
            <div className="p-3.5 rounded-xl bg-red-50 border border-red-200 text-red-700 text-sm flex items-center justify-between">
              <span>{errorMsg}</span>
              <button
                type="button"
                onClick={() => setErrorMsg(null)}
                className="text-xs font-bold underline ml-4"
              >
                Đóng
              </button>
            </div>
          </div>
        )}

        {loadingDetail && (
          <div className="fixed inset-0 z-50 bg-[#0F2152]/40 backdrop-blur-[2px] flex items-center justify-center">
            <div className="px-5 py-3.5 rounded-2xl bg-white border border-indigo-200/90 shadow-2xl text-sm font-bold text-[#0F2152]">
              Đang tải bài học &amp; mô phỏng...
            </div>
          </div>
        )}

        <main className="flex-1 min-w-0 pb-[calc(5.75rem+env(safe-area-inset-bottom))] lg:pb-0">
          <ErrorBoundary
            name="route"
            resetKey={`${step}-${activeLesson?.id ?? ""}-${examSlugLink ?? ""}-${sandboxInitSim ?? ""}-${notFoundPath}`}
          >
          {step === "welcome" && (
            <WelcomeView
              grade={grade}
              subjects={subjects}
              dashboard={dashboard}
              userName={user?.full_name}
              onStartExplore={() => navigateToStudyMode("theory", true)}
              onOpenExam={openExamHub}
              onOpenSubject={(subId) => {
                setSelectedSubject(subId);
                setStudyMode("theory");
                setStep("lessons");
                pushPath(`/bai-hoc?mon=${encodeURIComponent(subId)}`);
              }}
              onOpenLesson={(lessonId, mode) => void openLesson(lessonId, mode)}
              onOpenPractice={() => navigateToStudyMode("practice", true)}
              onOpenSandbox={() => navigateToStudyMode("simulation", true)}
              onOpenCommunity={openCommunityHub}
              onOpenAchievements={() => setShowAchievements(true)}
              onQuickGeometry3D={handleQuickGeometry3D}
            />
          )}

          {step === "exam" && (
            <ExamHubView
              initialSubject="all"
              initialGrade="all"
              initialExamSlug={examSlugLink}
              initialAttemptId={examRestoreAttemptId}
              onBack={() => {
                setStep("welcome");
                pushPath("/");
              }}
              onGoToStudy={() => navigateToStudyMode("theory", true)}
              onOpenLabFromExam={handleOpenLabFromExam}
              onExamRouteSync={(slug) => {
                if (!slug) {
                  pushPath("/de-thi");
                } else {
                  const targetPathname = `/de-thi/${encodeURIComponent(slug)}`;
                  let preservedSearch = "";
                  try {
                    const params = new URLSearchParams(window.location.search);
                    const modeParam = params.get("mode");
                    if (modeParam && window.location.pathname.startsWith("/de-thi/")) {
                      preservedSearch = `?mode=${encodeURIComponent(modeParam)}`;
                    }
                  } catch {
                    preservedSearch = "";
                  }
                  const targetPath = `${targetPathname}${preservedSearch}`;
                  if (`${window.location.pathname}${window.location.search}` !== targetPath) {
                    pushPath(targetPath);
                  }
                }
              }}
            />
          )}

          {step === "subjects" && (
            <SubjectView
              subjects={subjects}
              loading={loadingSubjects}
              selectedSubject={selectedSubject}
              studyMode={studyMode}
              grade={grade}
              book={book}
              onSelectSubject={setSelectedSubject}
              onStudyModeChange={setStudyMode}
              onGradeChange={setGrade}
              onBookChange={setBook}
              onEnterStudy={(overrideSubject) => {
                const targetSub = overrideSubject || selectedSubject;
                if (overrideSubject) setSelectedSubject(overrideSubject);
                setStep("lessons");
                pushPath(`/bai-hoc?mon=${encodeURIComponent(targetSub)}`);
              }}
              onOpenSandbox={() => {
                setSandboxInitSim(undefined);
                setSandboxInitPreset(null);
                setReturnToExamAttemptId(null);
                setStudyMode("simulation");
                setStep("sandbox");
                pushPath("/lab/spring_pendulum");
              }}
              onBack={() => {
                setStep("welcome");
                pushPath("/");
              }}
            />
          )}

          {step === "lessons" && (
            <LessonListView
              subjectId={selectedSubject}
              studyMode={studyMode}
              onStudyModeChange={setStudyMode}
              onSubjectChange={(sub) => {
                setSelectedSubject(sub);
                replacePath(`/bai-hoc?mon=${encodeURIComponent(sub)}`);
              }}
              lessons={lessons}
              loading={loadingLessons}
              grade={grade}
              book={book}
              searchQuery={searchQuery}
              onGradeChange={setGrade}
              onBookChange={setBook}
              onSearchChange={setSearchQuery}
              onSelectLesson={(id, mode, difficulty, practiceTab) =>
                void openLesson(id, mode, difficulty, practiceTab)
              }
              onOpenAddModal={
                user?.role === "admin" ? () => setShowAddModal(true) : undefined
              }
              onOpenAchievements={openAchievementsPage}
              onOpenSandbox={() => {
                setSandboxInitSim(undefined);
                setSandboxInitPreset(null);
                setReturnToExamAttemptId(null);
                setStudyMode("simulation");
                setStep("sandbox");
                pushPath("/lab/spring_pendulum");
              }}
              onBack={() => {
                setStep("subjects");
                pushPath("/mon-hoc");
              }}
            />
          )}

          {step === "not_found" && (
            <div className="max-w-2xl mx-auto w-full px-4 sm:px-7 py-14 sm:py-20">
              <EmptyStateCard
                icon={<span className="font-mono-num text-sm font-extrabold">404</span>}
                title={t("Không tìm thấy trang bạn yêu cầu", "Page not found")}
                description={
                  notFoundPath
                    ? t(
                        `Đường dẫn "${notFoundPath}" không tồn tại hoặc không hợp lệ. Vui lòng quay lại Trang chủ để tiếp tục học tập.`,
                        `The path "${notFoundPath}" does not exist or is invalid. Return home to continue learning.`
                      )
                    : t(
                        "Đường dẫn bạn truy cập không tồn tại hoặc đã thay đổi.",
                        "The page you requested does not exist or has moved."
                      )
                }
                action={
                  <div className="flex flex-wrap items-center justify-center gap-2.5">
                    <button
                      type="button"
                      onClick={() => {
                        setStep("welcome");
                        pushPath("/");
                      }}
                      className="inline-flex items-center gap-1.5 px-5 py-2.5 rounded-xl bg-gradient-to-r from-[#5B4CE6] to-[#2563EB] hover:brightness-105 text-white text-xs sm:text-sm font-bold shadow-md transition-all"
                    >
                      <Home className="w-4 h-4" />
                      {t("Về Trang chủ", "Back to Home")}
                    </button>
                    <button
                      type="button"
                      onClick={() => navigateToStudyMode("theory", true)}
                      className="inline-flex items-center gap-1.5 px-4 py-2.5 rounded-xl bg-white hover:bg-slate-50 border border-indigo-200 text-indigo-700 text-xs sm:text-sm font-bold shadow-xs transition-colors"
                    >
                      <BookOpen className="w-4 h-4" />
                      {t("Xem Lý thuyết", "Browse Theory")}
                    </button>
                  </div>
                }
              />
            </div>
          )}

          <Suspense fallback={<PageSkeleton />}>
            {step === "community" && (
              <CommunityMarketplaceView
                onBack={() => {
                  setStep("welcome");
                  pushPath("/");
                }}
                onOpenBuilder={(remixDraft) => openExamBuilder(remixDraft ?? null)}
                onOpenExam={(slug, mode) => openExamWithMode(slug, mode)}
                onOpenAuth={() => setShowAuthModal(true)}
                onOpenSimulation={(simType, params) => {
                  setSandboxInitSim(simType);
                  setSandboxInitPreset(params ?? null);
                  setReturnToExamAttemptId(null);
                  setStudyMode("simulation");
                  setStep("sandbox");
                  pushPath(`/lab/${encodeURIComponent(simType)}`);
                }}
              />
            )}

            {step === "exam_builder" && (
              <SplitExamBuilderView
                initialRemix={builderRemixDraft}
                onBack={openCommunityHub}
                onPublished={() => {
                  setBuilderRemixDraft(null);
                  openCommunityHub();
                }}
                onOpenAuth={() => setShowAuthModal(true)}
              />
            )}

            {step === "practice_hub" && (
              <PracticeHubView
                subjectId={selectedSubject}
                onSubjectChange={setSelectedSubject}
                lessons={lessons}
                loading={loadingLessons}
                grade={grade}
                book={book}
                searchQuery={searchQuery}
                onGradeChange={setGrade}
                onSearchChange={setSearchQuery}
                onSelectLesson={(id, mode, difficulty, practiceTab) =>
                  void openLesson(id, mode, difficulty, practiceTab)
                }
                onBack={() => {
                  setStep("welcome");
                  pushPath("/");
                }}
              />
            )}

            {step === "sim_gallery" && (
              <SimulationGalleryView
                onLaunchLab={(simType, preset) => {
                  setSandboxInitSim(simType);
                  setSandboxInitPreset(preset ?? null);
                  setReturnToExamAttemptId(null);
                  setStudyMode("simulation");
                  setStep("sandbox");
                  pushPath(`/lab/${encodeURIComponent(simType)}`);
                }}
                onOpenLessonLab={(lessonId) => void openLesson(lessonId, "lab")}
                onBack={() => {
                  setStep("welcome");
                  pushPath("/");
                }}
              />
            )}

            {step === "achievements" && (
              <AchievementsView
                grade={grade}
                subjects={subjects}
                initialDashboard={dashboard}
                onBack={() => {
                  setStep("welcome");
                  pushPath("/");
                }}
                onOpenAuth={() => setShowAuthModal(true)}
                onOpenSubject={(subjId, targetGrade) => {
                  setSelectedSubject(subjId);
                  if (targetGrade) setGrade(targetGrade);
                  setStudyMode("theory");
                  setStep("lessons");
                  pushPath(`/bai-hoc?mon=${encodeURIComponent(subjId)}`);
                }}
                onOpenExamHub={openExamHub}
              />
            )}

            {step === "profile" && (
              <ProfileView
                dashboard={dashboard}
                onBack={() => {
                  setStep("welcome");
                  pushPath("/");
                }}
                onOpenAuth={() => setShowAuthModal(true)}
                onOpenAchievements={openAchievementsPage}
              />
            )}

            {step === "settings" && (
              <SettingsView
                grade={grade}
                onGradeChange={setGrade}
                showFpsHud={showFpsHud}
                onToggleFpsHud={toggleFpsHud}
                onOpenAccountSettings={openAccountPage}
                onOpenProfile={openProfilePage}
                onOpenAuth={() => setShowAuthModal(true)}
                onBack={() => {
                  setStep("welcome");
                  pushPath("/");
                }}
              />
            )}

            {step === "account" && (
              <AccountSettingsView
                onBack={() => {
                  setStep("welcome");
                  pushPath("/");
                }}
                onOpenSettings={openSettingsPage}
                onOpenProfile={openProfilePage}
                onOpenAuth={() => setShowAuthModal(true)}
              />
            )}

            {step === "admin" && (
              <AdminDashboardView
                onBack={() => {
                  setStep("welcome");
                  pushPath("/");
                }}
                onOpenAuth={() => setShowAuthModal(true)}
              />
            )}

            {step === "library" && (
              <MyLibraryView
                dashboard={dashboard}
                onRefresh={loadDashboard}
                onBack={() => {
                  setStep("welcome");
                  pushPath("/");
                }}
                onOpenExamHub={openExamHub}
                onOpenExam={(slug, mode) => openExamWithMode(slug, mode)}
                onOpenCommunity={openCommunityHub}
                onOpenBuilder={() => openExamBuilder(null)}
                onOpenLesson={(lessonId) => void openLesson(lessonId, "lesson")}
                onOpenSimulation={(simType, params) => {
                  setSandboxInitSim(simType);
                  setSandboxInitPreset(params ?? null);
                  setReturnToExamAttemptId(null);
                  setStudyMode("simulation");
                  setStep("sandbox");
                  pushPath(`/lab/${encodeURIComponent(simType)}`);
                }}
              />
            )}

            {step === "search" && (
              <SearchResultsView
                initialQuery={navSearch}
                onQueryChange={(nextQuery) => {
                  setNavSearch(nextQuery);
                  const trimmed = nextQuery.trim();
                  replacePath(trimmed ? `/tim-kiem?q=${encodeURIComponent(trimmed)}` : "/tim-kiem");
                }}
                onSelectLesson={(id, mode) => void openLesson(id, mode)}
                onBack={() => {
                  setStep("welcome");
                  pushPath("/");
                }}
              />
            )}

            {step === "workspace" && activeLesson && (
              <LessonWorkspace
                key={`${activeLesson.id}-${workspaceInitialMode}-${studyDifficulty}-${practiceTabMode}`}
                lesson={activeLesson}
                initialViewMode={workspaceInitialMode}
                initialDifficulty={studyDifficulty}
                initialPracticeTab={practiceTabMode}
                initialLabParams={workspaceLabParams}
                onReturnToExam={returnToExamAttemptId ? handleReturnToExamResult : undefined}
                onBack={() => {
                  if (returnToExamAttemptId) {
                    handleReturnToExamResult();
                  } else if (previousStep === "search") {
                    setStep("search");
                    const trimmed = navSearch.trim();
                    pushPath(trimmed ? `/tim-kiem?q=${encodeURIComponent(trimmed)}` : "/tim-kiem");
                  } else {
                    setStep("lessons");
                    pushPath(`/bai-hoc?mon=${encodeURIComponent(selectedSubject)}`);
                  }
                }}
                onLessonUpdated={(updated) => {
                  setActiveLesson(updated);
                  void loadDashboard();
                  void loadSubjects();
                }}
              />
            )}

            {step === "sandbox" && (
              <SandboxView
                initialSimType={sandboxInitSim}
                initialPreset={sandboxInitPreset}
                onReturnToExam={returnToExamAttemptId ? handleReturnToExamResult : undefined}
                onSimChange={(sim) => {
                  if (!returnToExamAttemptId && sim !== "none") {
                    pushPath(`/lab/${encodeURIComponent(sim)}`);
                  }
                }}
                onBack={() => {
                  if (returnToExamAttemptId) {
                    handleReturnToExamResult();
                  } else if (activeLesson) {
                    setStudyMode("simulation");
                    setStep("workspace");
                    pushPath(`/bai-hoc/${encodeURIComponent(activeLesson.id)}`);
                  } else {
                    setStudyMode("simulation");
                    setStep("lessons");
                    pushPath(`/bai-hoc?mon=${encodeURIComponent(selectedSubject)}`);
                  }
                }}
              />
            )}
          </Suspense>
          </ErrorBoundary>
        </main>

        <MobileBottomNav
          activeTab={activeMobileTab}
          onSelectHome={() => {
            setShowAchievements(false);
            setStep("welcome");
            setMobileMenuOpen(false);
            pushPath("/");
          }}
          onSelectTheory={() => {
            setShowAchievements(false);
            navigateToStudyMode("theory");
          }}
          onSelectSimulation={() => {
            setShowAchievements(false);
            navigateToStudyMode("simulation");
          }}
          onSelectExam={() => {
            setShowAchievements(false);
            openExamHub();
          }}
          onSelectAchievements={() => {
            setShowAchievements(false);
            openAchievementsPage();
          }}
        />
      </div>

      {/* Achievements Modal */}
      <AchievementsModal
        isOpen={showAchievements}
        grade={grade}
        subjects={subjects}
        initialDashboard={dashboard}
        onClose={() => setShowAchievements(false)}
        onOpenSubject={(subId, subGrade) => {
          setSelectedSubject(subId);
          if (subGrade) setGrade(subGrade);
          setStep("lessons");
          pushPath(`/bai-hoc?mon=${encodeURIComponent(subId)}`);
        }}
        onOpenLesson={(lessonId, mode) => void openLesson(lessonId, mode)}
      />

      <StreakPopover
        isOpen={showStreakPopover}
        currentStreak={dashboard?.streak.current_streak ?? 0}
        longestStreak={dashboard?.streak.longest_streak ?? 0}
        lastActivityDates={[]}
        onClose={() => setShowStreakPopover(false)}
        onOpenAchievements={openAchievementsPage}
      />

      <AuthProfileModal
        isOpen={showAuthModal}
        onClose={() => setShowAuthModal(false)}
        onGradeSync={(g) => setGrade(g)}
        onOpenSimulation={(simType, params) => {
          setSandboxInitSim(simType);
          setSandboxInitPreset(params ?? null);
          setReturnToExamAttemptId(null);
          setStudyMode("simulation");
          setStep("sandbox");
          if (simType !== "none") {
            pushPath(`/lab/${encodeURIComponent(simType)}`);
          }
        }}
        onOpenCommunity={openCommunityHub}
        onOpenSubject={(subId) => {
          setSelectedSubject(subId);
          setStudyMode("theory");
          setStep("lessons");
          pushPath(`/bai-hoc?mon=${encodeURIComponent(subId)}`);
        }}
        onOpenLesson={(lessonId, mode) => void openLesson(lessonId, mode)}
      />

      <OnboardingModal
        isOpen={Boolean(user && !user.onboarding_completed && !showAuthModal && !onboardingDismissed)}
        defaultGrade={grade}
        onClose={() => setOnboardingDismissed(true)}
        onGradeSync={(g) => setGrade(g)}
      />

      {showAddModal && user?.role === "admin" && (
        <Suspense fallback={null}>
          <AddLessonModal
            defaultSubject={selectedSubject}
            onClose={() => setShowAddModal(false)}
            onCreated={(created) => {
              setShowAddModal(false);
              setLessons((prev) => [created, ...prev]);
              void openLesson(created.id, "lesson");
            }}
          />
        </Suspense>
      )}

      <FpsMonitor enabled={showFpsHud} />
    </div>
  );
}

export function App() {
  return (
    <LanguageProvider>
      <AuthProvider>
        <AppShell />
      </AuthProvider>
    </LanguageProvider>
  );
}

export default App;
