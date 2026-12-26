import { fireEvent, render, screen, waitFor } from "@testing-library/react";
import { afterEach, describe, expect, it, vi } from "vitest";
import { LanguageProvider } from "../context/LanguageContext";
import { makeUser } from "../test/fixtures";
import type { UserOut } from "../types";
import { AppSidebar } from "./layout/AppSidebar";
import { DesktopHeader } from "./layout/DesktopHeader";
import { LessonListView } from "./LessonListView";

const mockCreateLesson = vi.fn();
vi.mock("../api/client", async () => {
  const actual = await vi.importActual<typeof import("../api/client")>("../api/client");
  return {
    ...actual,
    createLesson: (...args: unknown[]) => mockCreateLesson(...args),
  };
});

vi.mock("../api/admin", () => ({
  fetchAdminStats: vi.fn().mockResolvedValue({
    total_users: 5,
    active_users: 5,
    banned_users: 0,
    total_admins: 1,
    total_teachers: 1,
    total_students: 3,
    total_lessons: 10,
    total_exams: 2,
    total_community_resources: 0,
    total_comments: 0,
    total_exam_attempts: 0,
  }),
  fetchAdminUsers: vi.fn().mockResolvedValue([]),
  fetchAdminLessons: vi.fn().mockResolvedValue([]),
  fetchAdminExams: vi.fn().mockResolvedValue([]),
  fetchAdminCommunityResources: vi.fn().mockResolvedValue([]),
  fetchAdminComments: vi.fn().mockResolvedValue([]),
  banAdminUser: vi.fn(),
  unbanAdminUser: vi.fn(),
  createAdminLesson: vi.fn(),
  createAdminUser: vi.fn(),
  deleteAdminComment: vi.fn(),
  deleteAdminCommunityResource: vi.fn(),
  deleteAdminExam: vi.fn(),
  deleteAdminLesson: vi.fn(),
  deleteAdminUser: vi.fn(),
  updateAdminComment: vi.fn(),
  updateAdminCommunityResource: vi.fn(),
  updateAdminExam: vi.fn(),
  updateAdminLesson: vi.fn(),
  updateAdminUser: vi.fn(),
}));

let mockCurrentUser: UserOut | null = null;
vi.mock("../context/AuthContext", () => ({
  useAuth: () => ({
    user: mockCurrentUser,
    authConfig: { google_enabled: true, dev_login_enabled: false },
    loading: false,
    authError: null,
    isSessionUnavailable: false,
    sessionVersion: 0,
    clearAuthError: vi.fn(),
    retrySession: vi.fn(),
    loginWithGoogle: vi.fn(),
    loginWithGoogleIdToken: vi.fn(),
    loginDev: vi.fn(),
    updateProfile: vi.fn(),
    uploadProfileMedia: vi.fn(),
    skipOnboarding: vi.fn(),
    logout: vi.fn(),
    refreshUser: vi.fn(),
  }),
}));

import { AddLessonModal } from "./AddLessonModal";
import { AdminDashboardView } from "./AdminDashboardView";

function renderDesktopHeader(user: UserOut | null) {
  return render(
    <LanguageProvider>
      <DesktopHeader
        step="welcome"
        isOverlayTopbar={false}
        navSearch=""
        onNavSearchChange={vi.fn()}
        onSubmitFullSearch={vi.fn()}
        onOpenLesson={vi.fn()}
        onOpenSandbox={vi.fn()}
        onOpenGeometry3D={vi.fn()}
        onOpenPractice={vi.fn()}
        onOpenSettingsPage={vi.fn()}
        onOpenStreakPopover={vi.fn()}
        streakCount={0}
        grade={12}
        showNotifications={false}
        notificationsRead={true}
        onToggleNotifications={vi.fn()}
        onCloseNotifications={vi.fn()}
        onOpenExamHub={vi.fn()}
        totalLessonsCount={10}
        user={user}
        authLoading={false}
        userInitials="TS"
        onOpenAdminPage={vi.fn()}
        onOpenProfilePage={vi.fn()}
        onOpenAuthModal={vi.fn()}
      />
    </LanguageProvider>
  );
}

function renderSidebar(isAdmin: boolean) {
  return render(
    <LanguageProvider>
      <AppSidebar
        step="welcome"
        studyMode="theory"
        workspaceInitialMode="lesson"
        showAchievements={true}
        isAdmin={isAdmin}
        totalLessonsCount={10}
        mobileMenuOpen={false}
        onCloseMobileMenu={vi.fn()}
        onGoHome={vi.fn()}
        onNavigateStudyMode={vi.fn()}
        onOpenExamHub={vi.fn()}
        onOpenCommunityHub={vi.fn()}
        onOpenLibraryHub={vi.fn()}
        onOpenAchievementsPage={vi.fn()}
        onOpenSettingsPage={vi.fn()}
        onOpenAdminPage={vi.fn()}
      />
    </LanguageProvider>
  );
}

describe("Admin and AddLessonModal UI gating", () => {
  afterEach(() => {
    mockCurrentUser = null;
    vi.clearAllMocks();
  });

  it.each<[string, UserOut | null]>([
    ["unauthenticated", null],
    ["student", makeUser({ role: "student" })],
    ["teacher", makeUser({ role: "teacher" })],
  ])("blocks AddLessonModal form and AdminDashboardView for %s", (_label, user) => {
    mockCurrentUser = user;

    const { unmount: unmountModal } = render(
      <AddLessonModal defaultSubject="physics" onClose={vi.fn()} onCreated={vi.fn()} />
    );
    expect(screen.getByText("Chỉ dành cho Quản trị viên")).toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "Tạo bài học" })).toBeNull();
    unmountModal();

    const { unmount: unmountAdmin } = render(
      <AdminDashboardView onBack={vi.fn()} onOpenAuth={vi.fn()} />
    );
    expect(
      screen.getByText("Khu vực dành riêng cho Quản trị viên (Admin)")
    ).toBeInTheDocument();
    expect(screen.queryByText("Bảng điều khiển Quản trị viên")).toBeNull();
    unmountAdmin();
  });

  it("allows admin users to see and submit AddLessonModal and view AdminDashboardView", async () => {
    const admin = makeUser({ role: "admin", email: "admin@example.test" });
    mockCurrentUser = admin;
    mockCreateLesson.mockResolvedValueOnce({
      id: "lesson-new",
      subject_id: "physics",
      grade: 11,
      book_series: "ALL",
      chapter: "Chương bổ sung",
      title: "Bài test",
      summary: "",
      has_lab: false,
      sim_type: "none",
      is_completed: false,
      resource_count: 0,
      best_score: null,
      quiz_count: 0,
    });

    const onCreated = vi.fn();
    const { unmount } = render(
      <AddLessonModal defaultSubject="physics" onClose={vi.fn()} onCreated={onCreated} />
    );
    fireEvent.change(screen.getByPlaceholderText(/Góc giữa đường thẳng/i), {
      target: { value: "Bài test" },
    });
    fireEvent.click(screen.getByRole("button", { name: "Tạo bài học" }));
    await waitFor(() => {
      expect(mockCreateLesson).toHaveBeenCalledTimes(1);
      expect(onCreated).toHaveBeenCalledTimes(1);
    });
    unmount();

    render(<AdminDashboardView onBack={vi.fn()} onOpenAuth={vi.fn()} />);
    await waitFor(() => {
      expect(screen.getByText("Bảng điều khiển Quản trị viên")).toBeInTheDocument();
    });
  });

  it("shows Admin navigation buttons in header and sidebar only for admins", () => {
    const { unmount: u1 } = renderDesktopHeader(makeUser({ role: "student" }));
    expect(screen.queryByTestId("open-admin-page-btn")).toBeNull();
    u1();

    const { unmount: u2 } = renderDesktopHeader(makeUser({ role: "teacher" }));
    expect(screen.queryByTestId("open-admin-page-btn")).toBeNull();
    u2();

    const { unmount: u3 } = renderDesktopHeader(makeUser({ role: "admin" }));
    expect(screen.getByTestId("open-admin-page-btn")).toBeInTheDocument();
    u3();

    const { unmount: s1 } = renderSidebar(false);
    expect(screen.queryByText(/Quản trị \(Admin\)/i)).toBeNull();
    s1();

    const { unmount: s2 } = renderSidebar(true);
    expect(screen.getByText(/Quản trị \(Admin\)/i)).toBeInTheDocument();
    s2();
  });

  it("hides 'Thêm bài' button in LessonListView when onOpenAddModal is omitted", () => {
    const baseProps = {
      subjectId: "physics" as const,
      studyMode: "theory" as const,
      onStudyModeChange: vi.fn(),
      onSubjectChange: vi.fn(),
      lessons: [],
      loading: false,
      grade: 11 as const,
      book: "ALL" as const,
      searchQuery: "",
      onGradeChange: vi.fn(),
      onBookChange: vi.fn(),
      onSearchChange: vi.fn(),
      onSelectLesson: vi.fn(),
      onBack: vi.fn(),
    };

    const { rerender } = render(<LessonListView {...baseProps} />);
    expect(screen.queryByRole("button", { name: /Thêm bài/i })).toBeNull();

    rerender(<LessonListView {...baseProps} onOpenAddModal={vi.fn()} />);
    expect(screen.getByRole("button", { name: /Thêm bài/i })).toBeInTheDocument();
  });
});
