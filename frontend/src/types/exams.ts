import type { SimType, SubjectId } from "./common";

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
