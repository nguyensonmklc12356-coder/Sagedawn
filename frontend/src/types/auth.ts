import type { SubjectId } from "./common";
import type { CommunityResourceSummaryOut } from "./community";
import type { LessonResource, SavedSimulation, SubjectSummary } from "./curriculum";
import type { ExamAttemptSummaryOut } from "./exams";

// ---------------------------------------------------------------------------
// Auth & User Profile Contracts (SPEC.md §2.3)
// ---------------------------------------------------------------------------

export type UserRole = "student" | "teacher" | "admin";
export type AuthProvider = "google" | "dev";

export interface UserOut {
  id: string;
  email: string;
  full_name: string;
  avatar_url: string | null;
  banner_url?: string | null;
  bio?: string | null;
  role: UserRole;
  grade: 10 | 11 | 12 | null;
  school: string | null;
  province: string | null;
  auth_provider: AuthProvider;
  is_active?: boolean;
  banned_at?: string | null;
  ban_reason?: string | null;
  onboarding_completed: boolean;
  created_at: string;
}

export interface AuthTokenResponse {
  access_token: string;
  token_type: "bearer";
  expires_in: number;
  user: UserOut;
  csrf_token?: string | null;
}

export interface AuthConfigOut {
  google_enabled: boolean;
  dev_login_enabled: boolean;
  google_login_url?: string | null;
}

export interface DevLoginPayload {
  email?: string;
  full_name?: string;
  role?: "student" | "teacher";
  grade?: 10 | 11 | 12;
}

export interface UserUpdatePayload {
  full_name?: string;
  grade?: 10 | 11 | 12 | null;
  school?: string | null;
  province?: string | null;
  avatar_url?: string | null;
  banner_url?: string | null;
  bio?: string | null;
  onboarding_completed?: boolean;
}

export interface LessonProgressOut {
  lesson_id: string;
  is_completed: boolean;
  last_studied_at: string;
  completed_at: string | null;
}

export interface ClaimGuestDataOut {
  claimed_lesson_progress: number;
  claimed_quiz_attempts: number;
  claimed_lesson_resources: number;
  claimed_saved_simulations: number;
  claimed_exam_attempts: number;
  claimed_collections: number;
  total_claimed: number;
}

export interface StreakStatsOut {
  current_streak: number;
  longest_streak: number;
  active_days_total: number;
  last_active_date: string | null;
  studied_today: boolean;
}

export interface DashboardOverviewOut {
  total_lessons: number;
  total_completed_lessons: number;
  overall_progress_percent: number;
  total_quiz_attempts: number;
  average_quiz_percent: number;
  total_exam_attempts: number;
  average_exam_score: number;
  best_exam_score: number;
  saved_simulations_count: number;
  bookmarks_count: number;
}

export interface GradeProgressOut {
  grade: 10 | 11 | 12;
  total_lessons: number;
  completed_lessons: number;
  progress_percent: number;
  subjects: SubjectSummary[];
}

export interface WeakChapterOut {
  subject_id: SubjectId;
  subject_name: string;
  chapter: string;
  accuracy_percent: number;
  attempts: number;
  source: "exam" | "quiz" | "combined";
}

export interface RecentQuizAttemptOut {
  id: string;
  lesson_id: string;
  lesson_title: string;
  subject_id: SubjectId;
  grade: number;
  score: number;
  total: number;
  percentage: number;
  submitted_at: string;
}

export interface AchievementBadgeOut {
  id: string;
  title: string;
  description: string;
  icon: string;
  unlocked: boolean;
  progress: number;
  target: number;
}

export interface DashboardOut {
  is_authenticated: boolean;
  user: UserOut | null;
  streak: StreakStatsOut;
  overview: DashboardOverviewOut;
  subject_progress: SubjectSummary[];
  grade_progress: GradeProgressOut[];
  weak_chapters: WeakChapterOut[];
  recent_quiz_attempts: RecentQuizAttemptOut[];
  recent_exam_attempts: ExamAttemptSummaryOut[];
  saved_simulations: SavedSimulation[];
  bookmarks: CommunityResourceSummaryOut[];
  personal_resources: LessonResource[];
  achievements: AchievementBadgeOut[];
}
