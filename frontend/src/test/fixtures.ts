import type { AuthTokenResponse, DashboardOut, UserOut } from "../types";

export function makeUser(overrides: Partial<UserOut> = {}): UserOut {
  return {
    id: "user-test-1",
    email: "student@example.test",
    full_name: "Nguyễn Minh An",
    avatar_url: null,
    banner_url: null,
    bio: null,
    role: "student",
    grade: 12,
    school: "THPT Test",
    province: "Hà Nội",
    auth_provider: "google",
    is_active: true,
    banned_at: null,
    ban_reason: null,
    onboarding_completed: true,
    created_at: "2026-01-01T00:00:00Z",
    ...overrides,
  };
}

export function makeAuthResponse(
  overrides: Partial<AuthTokenResponse> = {}
): AuthTokenResponse {
  return {
    access_token: "test-access-token-1",
    token_type: "bearer",
    expires_in: 900,
    csrf_token: "test-csrf-token-1",
    user: makeUser(),
    ...overrides,
  };
}

export function makeDashboard(overrides: Partial<DashboardOut> = {}): DashboardOut {
  return {
    is_authenticated: true,
    user: makeUser(),
    streak: {
      current_streak: 3,
      longest_streak: 7,
      active_days_total: 10,
      last_active_date: "2026-01-10",
      studied_today: true,
    },
    overview: {
      total_lessons: 10,
      total_completed_lessons: 2,
      overall_progress_percent: 20,
      total_quiz_attempts: 1,
      average_quiz_percent: 80,
      total_exam_attempts: 0,
      average_exam_score: 0,
      best_exam_score: 0,
      saved_simulations_count: 0,
      bookmarks_count: 0,
    },
    subject_progress: [],
    grade_progress: [],
    weak_chapters: [],
    recent_quiz_attempts: [],
    recent_exam_attempts: [],
    saved_simulations: [],
    bookmarks: [],
    personal_resources: [],
    achievements: [],
    ...overrides,
  };
}

export function jsonResponse(
  body: unknown,
  status = 200,
  headers: Record<string, string> = {}
): Response {
  return new Response(JSON.stringify(body), {
    status,
    headers: {
      "Content-Type": "application/json",
      ...headers,
    },
  });
}
