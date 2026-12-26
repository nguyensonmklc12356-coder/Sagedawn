import type { BookSeries, SimType, SubjectId } from "./common";
import type { ExamCorrectAnswer, ExamQuestionType, ExamShortAnswerOptions } from "./exams";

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
