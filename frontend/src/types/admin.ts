import type { AuthProvider, UserRole } from "./auth";
import type { BookSeries, SubjectId } from "./common";
import type { ExamType } from "./exams";

// ---------------------------------------------------------------------------
// Admin Management Contracts
// ---------------------------------------------------------------------------

export interface AdminStatsOut {
  total_users: number;
  active_users: number;
  banned_users: number;
  admin_users: number;
  teacher_users: number;
  student_users: number;
  total_lessons: number;
  total_exams: number;
  total_community_resources: number;
  total_comments: number;
  total_exam_attempts: number;
}

export interface AdminUserOut {
  id: string;
  email: string;
  full_name: string;
  avatar_url: string | null;
  role: UserRole;
  grade: 10 | 11 | 12 | null;
  school: string | null;
  province: string | null;
  bio: string | null;
  auth_provider: AuthProvider;
  is_active: boolean;
  is_super_admin: boolean;
  banned_at: string | null;
  ban_reason: string | null;
  onboarding_completed: boolean;
  created_at: string;
  last_login_at: string;
  exam_attempts_count: number;
  community_resources_count: number;
}

export interface AdminUserCreatePayload {
  email: string;
  full_name: string;
  role?: UserRole;
  grade?: 10 | 11 | 12 | null;
  school?: string | null;
  province?: string | null;
  bio?: string | null;
}

export interface AdminUserUpdatePayload {
  email?: string;
  full_name?: string;
  role?: UserRole;
  grade?: 10 | 11 | 12 | null;
  school?: string | null;
  province?: string | null;
  bio?: string | null;
  is_active?: boolean;
  ban_reason?: string | null;
}

export interface AdminLessonItemOut {
  id: string;
  subject_id: string;
  grade: number;
  book_series: string;
  chapter: string;
  title: string;
  summary: string;
  has_lab: boolean;
  sim_type: string;
  theory_markdown: string;
  sort_order: number;
  created_at: string;
}

export interface AdminLessonCreatePayload {
  subject_id: SubjectId;
  grade: 10 | 11 | 12;
  book_series: BookSeries;
  chapter: string;
  title: string;
  summary: string;
  sim_type: string;
  theory_markdown: string;
}

export interface AdminLessonUpdatePayload {
  subject_id?: SubjectId;
  grade?: 10 | 11 | 12;
  book_series?: BookSeries;
  chapter?: string;
  title?: string;
  summary?: string;
  sim_type?: string;
  has_lab?: boolean;
  theory_markdown?: string;
  sort_order?: number;
}

export interface AdminExamItemOut {
  id: string;
  slug: string;
  title: string;
  description: string;
  subject_id: string;
  grade: number;
  exam_type: string;
  duration_minutes: number;
  total_points: number;
  is_published: boolean;
  source_type: string;
  question_count: number;
  attempt_count: number;
  created_at: string;
}

export interface AdminExamUpdatePayload {
  title?: string;
  description?: string;
  subject_id?: SubjectId;
  grade?: 10 | 11 | 12;
  exam_type?: ExamType;
  duration_minutes?: number;
  is_published?: boolean;
}

export interface AdminCommunityResourceItemOut {
  id: string;
  slug: string;
  title: string;
  description: string;
  resource_kind: string;
  subject_id: string;
  grade: number;
  book_series: string;
  chapter: string;
  difficulty: string;
  author_id: string | null;
  author_name: string;
  author_role: string;
  avg_rating: number;
  rating_count: number;
  saves_count: number;
  is_published: boolean;
  created_at: string;
}

export interface AdminCommunityResourceUpdatePayload {
  title?: string;
  description?: string;
  subject_id?: SubjectId;
  grade?: 10 | 11 | 12;
  difficulty?: "easy" | "medium" | "hard";
  is_published?: boolean;
}

export interface AdminCommentItemOut {
  id: string;
  resource_id: string;
  resource_title: string;
  user_id: string | null;
  author_name: string;
  author_role: string;
  kind: "comment" | "issue_report";
  body_markdown: string;
  status: "open" | "resolved";
  created_at: string;
}
