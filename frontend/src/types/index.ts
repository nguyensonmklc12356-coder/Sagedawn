export type SubjectId = "math" | "physics" | "chemistry";
export type GradeFilter = "all" | 10 | 11 | 12;
export type BookSeries = "ALL" | "KNTT" | "CTST" | "CD";
export type SimType =
  | "geometry_3d"
  | "cubic_func"
  | "spring_pendulum"
  | "wave_interference"
  | "em_wave"
  | "sound_speed"
  | "sound_frequency"
  | "electric_field"
  | "dc_circuit"
  | "projectile_drag"
  | "acid_base_titration"
  | "none";

export interface SavedSimulation {
  id: string;
  lesson_id: string | null;
  sim_type: SimType;
  title: string;
  author_role: "teacher" | "student";
  description: string;
  params_json: Record<string, unknown>;
  is_system?: boolean;
  created_at: string;
}

export interface SubjectSummary {
  id: SubjectId;
  name: string;
  tagline: string;
  color_hex: string;
  total_lessons: number;
  lab_lessons: number;
  completed_lessons: number;
  progress_percent: number;
}

export interface LessonListItem {
  id: string;
  subject_id: SubjectId;
  grade: number;
  book_series: BookSeries;
  chapter: string;
  title: string;
  summary: string;
  has_lab: boolean;
  sim_type: SimType;
  is_completed: boolean;
  resource_count: number;
  best_score: number | null;
  quiz_count: number;
}

export interface SgkExercise {
  id: string;
  source_label: string;
  prompt_markdown: string;
  hint_markdown: string;
  solution_markdown: string;
  lab_params: Record<string, unknown> | null;
}

export interface QuizQuestion {
  id: string;
  question_type: ExamQuestionType;
  prompt_markdown: string;
  options: string[] | ExamShortAnswerOptions | null;
  correct_index: number | null;
  correct_answer: ExamCorrectAnswer | null;
  explanation_markdown: string;
}

export interface LessonResource {
  id: string;
  lesson_id: string;
  resource_type: "link" | "note" | "file";
  title: string;
  content: string;
  file_url: string | null;
  file_name: string | null;
  is_system?: boolean;
  created_at: string;
}

export interface QuizAttempt {
  id: string;
  score: number;
  total: number;
  submitted_at: string;
}

export interface LessonDetail {
  id: string;
  subject_id: SubjectId;
  grade: number;
  book_series: BookSeries;
  chapter: string;
  title: string;
  summary: string;
  has_lab: boolean;
  sim_type: SimType;
  sim_config: Record<string, unknown>;
  theory_markdown: string;
  is_completed: boolean;
  exercises: SgkExercise[];
  quiz_questions: QuizQuestion[];
  resources: LessonResource[];
  quiz_attempts: QuizAttempt[];
  saved_simulations?: SavedSimulation[];
}

export interface LessonCreatePayload {
  subject_id: SubjectId;
  grade: number;
  book_series: BookSeries;
  chapter: string;
  title: string;
  summary: string;
  sim_type: SimType;
  theory_markdown: string;
}

export interface QuizBreakdownItem {
  question_id: string;
  selected_index: number | null;
  correct_index: number | null;
  is_correct: boolean;
  explanation_markdown: string;
  question_type?: ExamQuestionType;
  student_answer?: unknown;
  correct_answer?: ExamCorrectAnswer | null;
  earned_points?: number;
  max_points?: number;
}

export interface QuizSubmitResponse {
  attempt_id: string;
  score: number;
  total: number;
  percentage: number;
  is_completed: boolean;
  breakdown: QuizBreakdownItem[];
}

export interface GeometryVertex {
  label: string;
  coords: [number, number, number];
  symbolic: [string, string, string];
  kind: "base" | "apex" | "top" | "derived" | "section";
}

export interface GeometryEdge {
  from: string;
  to: string;
  style_hint: "solid" | "section" | "altitude" | "aux";
}

export interface GeometrySection {
  label: string;
  vertices: string[];
  shape_name: string;
  color: string;
}

export interface GeometryRightAngle {
  vertex: string;
  leg1: string;
  leg2: string;
}

export interface GeometryMetric {
  label: string;
  symbolic: string;
  numeric: number;
}

export interface GeometryParseResponse {
  parser_source: "gemini" | "regex_sympy";
  solid_title: string;
  analysis_summary: string;
  vertices: GeometryVertex[];
  edges: GeometryEdge[];
  faces: string[][];
  section: GeometrySection | null;
  right_angles: GeometryRightAngle[];
  metrics: GeometryMetric[];
  steps_latex: string[];
}

export interface SearchHitItem {
  id: string;
  subject_id: SubjectId;
  grade: number;
  book_series: BookSeries;
  chapter: string;
  title: string;
  summary: string;
  has_lab: boolean;
  sim_type: SimType;
  is_completed: boolean;
  quiz_count: number;
  match_source: "title" | "chapter" | "simulation" | "summary" | "theory";
  snippet: string;
  score: number;
}

export interface GlobalSearchResponse {
  query: string;
  total: number;
  results: SearchHitItem[];
}

export type WorkspaceLaunchMode = "lesson" | "lab" | "practice";
export type StudyMode = "theory" | "practice" | "simulation";
export type StudyDifficulty = "all" | "basic" | "apply" | "advanced";
export type PracticeTabMode = "exercises" | "quiz";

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
  refresh_token: string;
  token_type: "bearer";
  expires_in: number;
  user: UserOut;
}

export interface AuthConfigOut {
  google_enabled: boolean;
  dev_login_enabled: boolean;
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
  role?: "student" | "teacher";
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

// ---------------------------------------------------------------------------
// Exam Engine GDPT 2018 Contracts (SPEC.md §2.4)
// ---------------------------------------------------------------------------

export type ExamMode = "timed_mock" | "instant_practice";
export type ExamType = "15m" | "midterm" | "final" | "thptqg";
export type ExamQuestionType = "multiple_choice" | "true_false" | "short_answer";
export type ExamDifficulty = "easy" | "medium" | "hard";

export interface ExamPartCounts {
  multiple_choice: number;
  true_false: number;
  short_answer: number;
}

export interface ExamSummaryOut {
  id: string;
  slug: string;
  title: string;
  description: string;
  subject_id: SubjectId;
  grade: number;
  exam_type: ExamType;
  duration_minutes: number;
  total_points: number;
  question_count: number;
  part_counts: ExamPartCounts;
  attempt_count: number;
  best_score: number | null;
}

export interface ExamShortAnswerOptions {
  unit?: string;
  placeholder?: string;
}

export interface ExamQuestionPublicOut {
  id: string;
  sort_order: number;
  question_type: ExamQuestionType;
  part_number: number;
  chapter: string;
  difficulty: ExamDifficulty;
  prompt_markdown: string;
  options: string[] | ExamShortAnswerOptions | null;
  points: number;
  lab_lesson_id: string | null;
  lab_sim_type: SimType | null;
}

export interface ExamDetailOut extends ExamSummaryOut {
  questions: ExamQuestionPublicOut[];
}

export type ExamAnswerValue =
  | { choice: 0 | 1 | 2 | 3 }
  | { tf: [boolean | null, boolean | null, boolean | null, boolean | null] }
  | { text: string };

export type ExamAnswersMap = Record<string, ExamAnswerValue>;

export interface ExamAttemptStartOut {
  attempt_id: string;
  exam_id: string;
  mode: ExamMode;
  status: "in_progress";
  started_at: string;
  updated_at: string;
  time_spent_seconds: number;
  remaining_seconds: number;
  answers: ExamAnswersMap;
  flagged_ids: string[];
  exam: ExamDetailOut;
}

export interface ExamQuestionCheckOut {
  question_id: string;
  earned_points: number;
  max_points: number;
  is_correct: boolean;
  correct_answer: ExamCorrectAnswer;
  explanation_markdown: string;
  lab_lesson_id: string | null;
  lab_sim_type: SimType | null;
  lab_preset_json: Record<string, unknown> | null;
}

export interface ExamDraftSaveOut {
  attempt_id: string;
  updated_at: string;
  saved_count: number;
}

export interface ExamChapterStat {
  chapter: string;
  earned: number;
  possible: number;
  percent: number;
  correct: number;
  total: number;
}

export type ExamCorrectAnswer =
  | { index: number }
  | { values: [boolean, boolean, boolean, boolean] }
  | { accepted: string[]; numeric_value: number; tolerance?: number };

export interface ExamBreakdownItem {
  question_id: string;
  sort_order: number;
  question_type: ExamQuestionType;
  part_number: number;
  chapter: string;
  prompt_markdown: string;
  options: string[] | ExamShortAnswerOptions | null;
  student_answer: ExamAnswerValue | null;
  correct_answer: ExamCorrectAnswer;
  earned_points: number;
  max_points: number;
  is_correct: boolean;
  explanation_markdown: string;
  lab_lesson_id: string | null;
  lab_sim_type: SimType | null;
  lab_preset_json: Record<string, unknown> | null;
}

export interface ExamSubmitOut {
  attempt_id: string;
  exam_id: string;
  exam_title: string;
  subject_id: SubjectId;
  grade: number;
  mode: ExamMode;
  status: "submitted";
  score: number;
  max_score: number;
  percentage: number;
  correct_count: number;
  total_questions: number;
  time_spent_seconds: number;
  started_at: string;
  submitted_at: string;
  chapter_stats: ExamChapterStat[];
  breakdown: ExamBreakdownItem[];
}

export interface ExamAttemptSummaryOut {
  attempt_id: string;
  exam_id: string;
  exam_slug: string;
  exam_title: string;
  subject_id: SubjectId;
  grade: number;
  mode: ExamMode;
  status: "in_progress" | "submitted";
  score: number | null;
  max_score: number;
  correct_count: number;
  total_questions: number;
  time_spent_seconds: number;
  started_at: string;
  submitted_at: string | null;
}

export interface ExamSubjectAnalytics {
  subject_id: SubjectId;
  attempts: number;
  average_score: number;
  best_score: number;
}

export interface ExamChapterMastery {
  subject_id: SubjectId;
  chapter: string;
  earned: number;
  possible: number;
  percent: number;
  attempts: number;
}

export interface ExamAnalyticsSummaryOut {
  total_attempts: number;
  average_score: number;
  best_score: number;
  by_subject: ExamSubjectAnalytics[];
  chapter_mastery: ExamChapterMastery[];
}

// ---------------------------------------------------------------------------
// Community Marketplace & AI Exam Extractor Contracts (SPEC.md §4.5)
// ---------------------------------------------------------------------------

export type CommunityResourceKind = "exam" | "question_set" | "document" | "lab_preset";

export interface CommunityQuestionDraft {
  temp_id: string;
  sort_order: number;
  question_type: ExamQuestionType;
  part_number: 1 | 2 | 3;
  chapter: string;
  difficulty: ExamDifficulty;
  prompt_markdown: string;
  options: string[] | ExamShortAnswerOptions | null;
  correct_answer: ExamCorrectAnswer;
  points: number;
  explanation_markdown: string;
  lab_lesson_id?: string | null;
  lab_sim_type?: SimType | null;
  lab_preset_json?: Record<string, unknown> | null;
}

export interface CommunityExamDraft {
  title: string;
  description: string;
  subject_id: SubjectId;
  grade: 10 | 11 | 12;
  book_series: BookSeries;
  exam_type: ExamType;
  duration_minutes: number;
  questions: CommunityQuestionDraft[];
}

export interface ExamExtractOut {
  extractor_source: "gemini" | "local_parser" | "manual_fallback";
  source_file_url: string | null;
  source_file_name: string | null;
  source_mime_type: string | null;
  warnings: string[];
  draft: CommunityExamDraft;
}

export interface CommunityCommentOut {
  id: string;
  resource_id: string;
  user_id: string | null;
  author_name: string;
  author_role: string;
  kind: "comment" | "issue_report";
  question_ref: string | null;
  body_markdown: string;
  status: "open" | "resolved";
  created_at: string;
}

export interface CommunityResourceSummaryOut {
  id: string;
  slug: string;
  title: string;
  description: string;
  resource_kind: CommunityResourceKind;
  subject_id: SubjectId;
  grade: 10 | 11 | 12;
  book_series: BookSeries;
  chapter: string;
  difficulty: ExamDifficulty;
  tags: string[];
  author_id: string | null;
  author_name: string;
  author_role: string;
  linked_exam_id: string | null;
  linked_exam_slug: string | null;
  linked_simulation_id: string | null;
  attachment_url: string | null;
  attachment_name: string | null;
  attachment_mime: string | null;
  remixed_from_id: string | null;
  avg_rating: number;
  rating_count: number;
  saves_count: number;
  remix_count: number;
  is_saved: boolean;
  user_rating: number | null;
  created_at: string;
  updated_at: string;
}

export interface CommunityResourceDetailOut extends CommunityResourceSummaryOut {
  content_markdown: string;
  exam_preview: ExamDetailOut | null;
  linked_simulation_sim_type?: SimType | null;
  linked_simulation_params?: Record<string, unknown> | null;
  comments: CommunityCommentOut[];
}

export interface CommunityListResponse {
  total: number;
  items: CommunityResourceSummaryOut[];
}

export interface CommunityPublishPayload {
  title: string;
  description: string;
  resource_kind: CommunityResourceKind;
  subject_id: SubjectId;
  grade: 10 | 11 | 12;
  book_series: BookSeries;
  chapter: string;
  difficulty: ExamDifficulty;
  tags?: string[];
  content_markdown?: string;
  attachment_url?: string | null;
  attachment_name?: string | null;
  attachment_mime?: string | null;
  remixed_from_id?: string | null;
  remixed_from_exam_id?: string | null;
  linked_simulation_id?: string | null;
  exam_draft?: CommunityExamDraft | null;
}

export interface CommunityRemixOut {
  remixed_from_id: string;
  remixed_from_exam_id: string | null;
  attachment_url: string | null;
  attachment_name: string | null;
  attachment_mime: string | null;
  exam_draft: CommunityExamDraft;
}

export interface LeaderboardEntryOut {
  rank: number;
  user_id: string;
  full_name: string;
  avatar_url: string | null;
  role: string;
  grade: number | null;
  school: string | null;
  province: string | null;
  xp: number;
  current_streak: number;
  longest_streak: number;
  completed_lessons: number;
  exams_submitted: number;
  avg_exam_score: number | null;
  badges_unlocked: number;
  is_current_user: boolean;
}

export interface LeaderboardOut {
  total_users: number;
  sort_by: "xp" | "streak";
  grade_filter: number | null;
  current_user_entry: LeaderboardEntryOut | null;
  entries: LeaderboardEntryOut[];
}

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
