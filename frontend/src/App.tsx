import { Suspense, lazy, startTransition, useCallback, useEffect, useRef, useState } from "react";
import { RefreshCw, WifiOff } from "lucide-react";
import {
  fetchLessonDetail,
  fetchLessons,
  fetchSubjects,
  fetchUserDashboard,
  recordLessonProgress,
} from "./api/client";
import { AchievementsModal } from "./components/AchievementsModal";
import { AuthProfileModal } from "./components/AuthProfileModal";
import { ErrorBoundary } from "./components/ErrorBoundary";
import { ExamHubView } from "./components/ExamHubView";
import { FpsMonitor } from "./components/FpsMonitor";
import { LessonListView } from "./components/LessonListView";
import { AppSidebar } from "./components/layout/AppSidebar";
import { DesktopHeader } from "./components/layout/DesktopHeader";
import { MobileHeader } from "./components/layout/MobileHeader";
import { NotFoundView } from "./components/layout/NotFoundView";
import { MobileBottomNav, MobileNavTabId } from "./components/MobileBottomNav";
import { OnboardingModal } from "./components/OnboardingModal";
import { StreakPopover } from "./components/StreakPopover";
import { SubjectView } from "./components/SubjectView";
import { PageSkeleton } from "./components/ui/SagedawnUI";
import { WelcomeView } from "./components/WelcomeView";
import { AuthProvider, useAuth } from "./context/AuthContext";
import { LanguageProvider, useLanguage } from "./context/LanguageContext";
import {
  Step,
  buildExamPath,
  buildLabPath,
  buildLessonPath,
  buildSearchPath,
  buildSubjectLessonsPath,
  computeExamRouteSyncPath,
  isAbortError,
  parseLocationRoute,
} from "./routes/routes";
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
            pushPath(buildLessonPath(detail.id));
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

  const openSandbox = useCallback(
    (simType?: SimType, preset?: Record<string, unknown> | null) => {
      setSandboxInitSim(simType);
      setSandboxInitPreset(preset ?? null);
      setReturnToExamAttemptId(null);
      setStudyMode("simulation");
      setStep("sandbox");
      const targetSim = simType && simType !== "none" ? simType : "spring_pendulum";
      pushPath(buildLabPath(targetSim));
    },
    [pushPath]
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
          pushPath(buildLabPath(simType));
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
    pushPath(buildExamPath());
  }, [pushPath, returnToExamAttemptId]);

  // Deep Linking on initial load & browser back/forward (SPEC.md §2.6)
  const applyLocationRoute = useCallback(
    (pathname: string, search: string) => {
      const route = parseLocationRoute(pathname, search);
      switch (route.kind) {
        case "exam":
          setExamSlugLink(route.slug);
          setExamRestoreAttemptId(null);
          setStep("exam");
          return;
        case "subjects":
          setStep("subjects");
          return;
        case "lessons":
          if (route.subject) setSelectedSubject(route.subject);
          setStep("lessons");
          return;
        case "workspace":
          void openLesson(
            route.lessonId,
            route.preset ? "lab" : "lesson",
            "all",
            undefined,
            route.preset,
            null,
            true
          );
          return;
        case "search":
          setNavSearch(route.query);
          setStep("search");
          return;
        case "sandbox":
          setSandboxInitSim(route.sim);
          setSandboxInitPreset(route.preset);
          setReturnToExamAttemptId(null);
          setStudyMode("simulation");
          setStep("sandbox");
          return;
        case "practice_hub":
          setStudyMode("practice");
          setStep("practice_hub");
          return;
        case "sim_gallery":
          setStudyMode("simulation");
          setStep("sim_gallery");
          return;
        case "not_found":
          setNotFoundPath(route.displayPath);
          setStep("not_found");
          return;
        default:
          setStep(route.kind);
      }
    },
    [openLesson]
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

  const goHome = useCallback(() => {
    setStep("welcome");
    setMobileMenuOpen(false);
    pushPath("/");
  }, [pushPath]);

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
    pushPath(buildSubjectLessonsPath(selectedSubject));
  };

  const handleQuickPractice = () => {
    navigateToStudyMode("practice");
  };

  const handleSubmitFullSearch = (query: string) => {
    setNavSearch(query);
    setMobileMenuOpen(false);
    setStep("search");
    pushPath(buildSearchPath(query));
  };

  const openExamHub = () => {
    setExamSlugLink(null);
    setExamRestoreAttemptId(null);
    setStep("exam");
    setMobileMenuOpen(false);
    pushPath(buildExamPath());
  };

  const openExamWithMode = (slug: string, mode: ExamMode = "timed_mock") => {
    pushPath(buildExamPath(slug, mode));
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

  const handleNavSearchChange = (val: string) => {
    setNavSearch(val);
    if (step === "lessons") setSearchQuery(val);
  };

  const userInitials = user
    ? user.full_name
        .trim()
        .split(/\s+/)
        .slice(-2)
        .map((p) => p[0]?.toUpperCase() || "")
        .join("") || "SD"
    : "HS";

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

  return (
    <div className="min-h-screen flex bg-[#CEDDFC] mobile-aurora-shell text-[#0F172A] overflow-x-clip">
      <AppSidebar
        step={step}
        studyMode={studyMode}
        workspaceInitialMode={workspaceInitialMode}
        showAchievements={showAchievements}
        isAdmin={user?.role === "admin"}
        totalLessonsCount={totalLessonsCount}
        mobileMenuOpen={mobileMenuOpen}
        onCloseMobileMenu={() => setMobileMenuOpen(false)}
        onGoHome={goHome}
        onNavigateStudyMode={navigateToStudyMode}
        onOpenExamHub={openExamHub}
        onOpenCommunityHub={openCommunityHub}
        onOpenLibraryHub={openLibraryHub}
        onOpenAchievementsPage={openAchievementsPage}
        onOpenSettingsPage={openSettingsPage}
        onOpenAdminPage={openAdminPage}
      />

      {/* Right Main Area */}
      <div className="flex-1 min-w-0 flex flex-col relative">
        <MobileHeader
          step={step}
          activeLessonTitle={activeLesson?.title}
          streakCount={dashboard?.streak.current_streak ?? 0}
          mobileSearchOpen={mobileSearchOpen}
          navSearch={navSearch}
          user={user}
          userInitials={userInitials}
          onOpenMobileMenu={() => setMobileMenuOpen(true)}
          onGoHome={goHome}
          onOpenStreakPopover={() => setShowStreakPopover(true)}
          onToggleMobileSearch={() => setMobileSearchOpen((v) => !v)}
          onCloseMobileSearch={() => setMobileSearchOpen(false)}
          onOpenAdminPage={openAdminPage}
          onOpenProfilePage={openProfilePage}
          onOpenAuthModal={() => setShowAuthModal(true)}
          onNavSearchChange={handleNavSearchChange}
          onSubmitFullSearch={handleSubmitFullSearch}
          onOpenLesson={(id, mode) => void openLesson(id, mode)}
          onOpenSandbox={() => {
            setSandboxInitSim(undefined);
            setSandboxInitPreset(null);
            setReturnToExamAttemptId(null);
            setStep("sandbox");
            pushPath(buildLabPath("spring_pendulum"));
          }}
          onOpenGeometry3D={() => void handleQuickGeometry3D()}
          onOpenPractice={handleQuickPractice}
          onOpenSettingsPage={openSettingsPage}
        />

        <DesktopHeader
          step={step}
          isOverlayTopbar={isOverlayTopbar}
          navSearch={navSearch}
          onNavSearchChange={handleNavSearchChange}
          onSubmitFullSearch={handleSubmitFullSearch}
          onOpenLesson={(id, mode) => void openLesson(id, mode)}
          onOpenSandbox={() => {
            setSandboxInitSim(undefined);
            setSandboxInitPreset(null);
            setReturnToExamAttemptId(null);
            setStep("sandbox");
            pushPath(buildLabPath("spring_pendulum"));
          }}
          onOpenGeometry3D={() => void handleQuickGeometry3D()}
          onOpenPractice={handleQuickPractice}
          onOpenSettingsPage={openSettingsPage}
          onOpenStreakPopover={() => setShowStreakPopover(true)}
          streakCount={dashboard?.streak.current_streak ?? 0}
          grade={grade}
          showNotifications={showNotifications}
          notificationsRead={notificationsRead}
          onToggleNotifications={() => {
            setShowNotifications((v) => !v);
            setNotificationsRead(true);
          }}
          onCloseNotifications={() => setShowNotifications(false)}
          onOpenExamHub={openExamHub}
          totalLessonsCount={totalLessonsCount}
          user={user}
          authLoading={authLoading}
          userInitials={userInitials}
          onOpenAdminPage={openAdminPage}
          onOpenProfilePage={openProfilePage}
          onOpenAuthModal={() => setShowAuthModal(true)}
        />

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
                  pushPath(buildSubjectLessonsPath(subId));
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
                onBack={goHome}
                onGoToStudy={() => navigateToStudyMode("theory", true)}
                onOpenLabFromExam={handleOpenLabFromExam}
                onExamRouteSync={(slug) => {
                  const nextPath = computeExamRouteSyncPath(
                    slug,
                    window.location.pathname,
                    window.location.search
                  );
                  if (nextPath) pushPath(nextPath);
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
                  pushPath(buildSubjectLessonsPath(targetSub));
                }}
                onOpenSandbox={() => openSandbox(undefined, null)}
                onBack={goHome}
              />
            )}

            {step === "lessons" && (
              <LessonListView
                subjectId={selectedSubject}
                studyMode={studyMode}
                onStudyModeChange={setStudyMode}
                onSubjectChange={(sub) => {
                  setSelectedSubject(sub);
                  replacePath(buildSubjectLessonsPath(sub));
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
                onOpenSandbox={() => openSandbox(undefined, null)}
                onBack={() => {
                  setStep("subjects");
                  pushPath("/mon-hoc");
                }}
              />
            )}

            {step === "not_found" && (
              <NotFoundView
                notFoundPath={notFoundPath}
                onGoHome={goHome}
                onBrowseTheory={() => navigateToStudyMode("theory", true)}
              />
            )}

            <Suspense fallback={<PageSkeleton />}>
              {step === "community" && (
                <CommunityMarketplaceView
                  onBack={goHome}
                  onOpenBuilder={(remixDraft) => openExamBuilder(remixDraft ?? null)}
                  onOpenExam={(slug, mode) => openExamWithMode(slug, mode)}
                  onOpenAuth={() => setShowAuthModal(true)}
                  onOpenSimulation={(simType, params) => openSandbox(simType, params)}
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
                  onBack={goHome}
                />
              )}

              {step === "sim_gallery" && (
                <SimulationGalleryView
                  onLaunchLab={(simType, preset) => openSandbox(simType, preset)}
                  onOpenLessonLab={(lessonId) => void openLesson(lessonId, "lab")}
                  onBack={goHome}
                />
              )}

              {step === "achievements" && (
                <AchievementsView
                  grade={grade}
                  subjects={subjects}
                  initialDashboard={dashboard}
                  onBack={goHome}
                  onOpenAuth={() => setShowAuthModal(true)}
                  onOpenSubject={(subjId, targetGrade) => {
                    setSelectedSubject(subjId);
                    if (targetGrade) setGrade(targetGrade);
                    setStudyMode("theory");
                    setStep("lessons");
                    pushPath(buildSubjectLessonsPath(subjId));
                  }}
                  onOpenExamHub={openExamHub}
                />
              )}

              {step === "profile" && (
                <ProfileView
                  dashboard={dashboard}
                  onBack={goHome}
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
                  onBack={goHome}
                />
              )}

              {step === "account" && (
                <AccountSettingsView
                  onBack={goHome}
                  onOpenSettings={openSettingsPage}
                  onOpenProfile={openProfilePage}
                  onOpenAuth={() => setShowAuthModal(true)}
                />
              )}

              {step === "admin" && (
                <AdminDashboardView
                  onBack={goHome}
                  onOpenAuth={() => setShowAuthModal(true)}
                />
              )}

              {step === "library" && (
                <MyLibraryView
                  dashboard={dashboard}
                  onRefresh={loadDashboard}
                  onBack={goHome}
                  onOpenExamHub={openExamHub}
                  onOpenExam={(slug, mode) => openExamWithMode(slug, mode)}
                  onOpenCommunity={openCommunityHub}
                  onOpenBuilder={() => openExamBuilder(null)}
                  onOpenLesson={(lessonId) => void openLesson(lessonId, "lesson")}
                  onOpenSimulation={(simType, params) => openSandbox(simType, params)}
                />
              )}

              {step === "search" && (
                <SearchResultsView
                  initialQuery={navSearch}
                  onQueryChange={(nextQuery) => {
                    setNavSearch(nextQuery);
                    replacePath(buildSearchPath(nextQuery));
                  }}
                  onSelectLesson={(id, mode) => void openLesson(id, mode)}
                  onBack={goHome}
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
                      pushPath(buildSearchPath(navSearch));
                    } else {
                      setStep("lessons");
                      pushPath(buildSubjectLessonsPath(selectedSubject));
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
                      pushPath(buildLabPath(sim));
                    }
                  }}
                  onBack={() => {
                    if (returnToExamAttemptId) {
                      handleReturnToExamResult();
                    } else if (activeLesson) {
                      setStudyMode("simulation");
                      setStep("workspace");
                      pushPath(buildLessonPath(activeLesson.id));
                    } else {
                      setStudyMode("simulation");
                      setStep("lessons");
                      pushPath(buildSubjectLessonsPath(selectedSubject));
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
            goHome();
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
          pushPath(buildSubjectLessonsPath(subId));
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
            pushPath(buildLabPath(simType));
          }
        }}
        onOpenCommunity={openCommunityHub}
        onOpenSubject={(subId) => {
          setSelectedSubject(subId);
          setStudyMode("theory");
          setStep("lessons");
          pushPath(buildSubjectLessonsPath(subId));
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
