import { act, fireEvent, render, screen, waitFor } from "@testing-library/react";
import { beforeEach, describe, expect, it, vi } from "vitest";
import { LanguageProvider } from "../context/LanguageContext";
import { makeDashboard, makeUser } from "../test/fixtures";
import type { LeaderboardOut } from "../types";
import { AchievementsView } from "./AchievementsView";

const mockFetchUserDashboard = vi.fn();
const mockFetchLeaderboard = vi.fn();

vi.mock("../api/client", async () => {
  const actual = await vi.importActual<typeof import("../api/client")>("../api/client");
  return {
    ...actual,
    fetchUserDashboard: (...args: unknown[]) => mockFetchUserDashboard(...args),
    fetchLeaderboard: (...args: unknown[]) => mockFetchLeaderboard(...args),
  };
});

vi.mock("../context/AuthContext", () => ({
  useAuth: () => ({
    user: makeUser(),
    sessionVersion: 0,
  }),
}));

function deferred<T>() {
  let resolve!: (value: T) => void;
  let reject!: (reason?: unknown) => void;
  const promise = new Promise<T>((res, rej) => {
    resolve = res;
    reject = rej;
  });
  return { promise, resolve, reject };
}

function makeLeaderboard(name: string, avatarUrl: string | null = null): LeaderboardOut {
  return {
    total_users: 1,
    sort_by: "xp",
    grade_filter: null,
    current_user_entry: null,
    entries: [
      {
        rank: 1,
        user_id: `u-${name}`,
        full_name: name,
        avatar_url: avatarUrl,
        role: "student",
        grade: 12,
        school: "THPT Demo",
        province: "Hà Nội",
        xp: 500,
        completed_lessons: 5,
        current_streak: 4,
        longest_streak: 7,
        exams_submitted: 2,
        avg_exam_score: 8.5,
        badges_unlocked: 3,
        is_current_user: false,
      },
    ],
  };
}

function renderAchievementsView() {
  return render(
    <LanguageProvider>
      <AchievementsView
        grade="all"
        subjects={[]}
        onBack={vi.fn()}
        onOpenAuth={vi.fn()}
        onOpenSubject={vi.fn()}
        onOpenExamHub={vi.fn()}
      />
    </LanguageProvider>
  );
}

describe("AchievementsView reliability and avatar safety", () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  it("ignores late responses from an older grade filter so active view is not overwritten", async () => {
    const initialLb = deferred<LeaderboardOut>();
    const grade10Lb = deferred<LeaderboardOut>();
    const grade12Lb = deferred<LeaderboardOut>();

    mockFetchUserDashboard.mockResolvedValue(makeDashboard());
    mockFetchLeaderboard.mockImplementation((params?: { grade?: 10 | 11 | 12 | "all" }) => {
      if (params?.grade === 10) return grade10Lb.promise;
      if (params?.grade === 12) return grade12Lb.promise;
      return initialLb.promise;
    });

    renderAchievementsView();

    // Switch quickly to Grade 10 (slow) and then Grade 12 (fast)
    fireEvent.click(screen.getByRole("button", { name: "Lớp 10" }));
    fireEvent.click(screen.getByRole("button", { name: "Lớp 12" }));

    // Resolve Grade 12 first
    await act(async () => {
      grade12Lb.resolve(makeLeaderboard("Quán Quân Lớp 12"));
      await grade12Lb.promise;
    });

    await waitFor(() => {
      expect(screen.getAllByText("Quán Quân Lớp 12").length).toBeGreaterThan(0);
    });

    // Now resolve the stale Grade 10 and initial requests late
    await act(async () => {
      initialLb.resolve(makeLeaderboard("Dữ Liệu Cũ Ban Đầu"));
      grade10Lb.resolve(makeLeaderboard("Quán Quân Lớp 10 Trễ"));
      await Promise.all([initialLb.promise, grade10Lb.promise]);
    });

    expect(screen.getAllByText("Quán Quân Lớp 12").length).toBeGreaterThan(0);
    expect(screen.queryByText("Quán Quân Lớp 10 Trễ")).toBeNull();
    expect(screen.queryByText("Dữ Liệu Cũ Ban Đầu")).toBeNull();

    // Ensure AbortSignal was passed and aborted for superseded requests
    const firstOpts = mockFetchLeaderboard.mock.calls[0][1] as { signal?: AbortSignal };
    const secondOpts = mockFetchLeaderboard.mock.calls[1][1] as { signal?: AbortSignal };
    const thirdOpts = mockFetchLeaderboard.mock.calls[2][1] as { signal?: AbortSignal };
    expect(firstOpts.signal?.aborted).toBe(true);
    expect(secondOpts.signal?.aborted).toBe(true);
    expect(thirdOpts.signal?.aborted).toBe(false);
  });

  it("renders leaderboard data even when fetchUserDashboard rejects (Promise.allSettled)", async () => {
    mockFetchUserDashboard.mockRejectedValue(new Error("Transient 500"));
    mockFetchLeaderboard.mockResolvedValue(makeLeaderboard("Học Viên Kiên Trì"));

    renderAchievementsView();

    await waitFor(() => {
      expect(screen.getAllByText("Học Viên Kiên Trì").length).toBeGreaterThan(0);
    });
  });

  it("falls back to initials instead of rendering empty img src when resolveMediaUrl rejects avatar_url", async () => {
    mockFetchUserDashboard.mockResolvedValue(makeDashboard());
    mockFetchLeaderboard.mockResolvedValue(
      makeLeaderboard("Nguyễn Bảo An", "javascript:alert(1)")
    );

    const { container } = renderAchievementsView();

    await waitFor(() => {
      expect(screen.getAllByText("Nguyễn Bảo An").length).toBeGreaterThan(0);
    });

    expect(container.querySelector("img")).toBeNull();
    expect(screen.getAllByText("NA").length).toBeGreaterThan(0);
  });
});
