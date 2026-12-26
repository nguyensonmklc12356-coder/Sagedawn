import type { BookSeries, SimType, SubjectId } from "./common";
import type {
  ExamCorrectAnswer,
  ExamDetailOut,
  ExamDifficulty,
  ExamQuestionType,
  ExamShortAnswerOptions,
  ExamType,
} from "./exams";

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
