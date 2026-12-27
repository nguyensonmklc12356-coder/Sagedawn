import type {
  ExamAnalyticsSummaryOut,
  ExamAnswersMap,
  ExamAnswerValue,
  ExamAttemptStartOut,
  ExamAttemptSummaryOut,
  ExamDetailOut,
  ExamDraftSaveOut,
  ExamMode,
  ExamQuestionCheckOut,
  ExamSubmitOut,
  ExamSummaryOut,
  ExamType,
  SubjectId,
} from "../types";
import { ApiRequestOptions, apiFetch, getClientSessionId } from "./http";

// ---------------------------------------------------------------------------
// Exam Engine GDPT 2018 Endpoints (SPEC.md §2.4)
// ---------------------------------------------------------------------------

export async function fetchExams(
  filters?: {
    subject?: SubjectId | "all";
    grade?: number | "all";
    exam_type?: ExamType | "all";
    q?: string;
  },
  options?: ApiRequestOptions
): Promise<ExamSummaryOut[]> {
  const params = new URLSearchParams();
  if (filters?.subject && filters.subject !== "all") params.set("subject", filters.subject);
  if (filters?.grade && filters.grade !== "all") params.set("grade", String(filters.grade));
  if (filters?.exam_type && filters.exam_type !== "all") params.set("exam_type", filters.exam_type);
  if (filters?.q?.trim()) params.set("q", filters.q.trim());
  const qs = params.toString();
  return apiFetch<ExamSummaryOut[]>(`/api/exams${qs ? `?${qs}` : ""}`, undefined, options);
}

export async function fetchExamAnalytics(): Promise<ExamAnalyticsSummaryOut> {
  return apiFetch<ExamAnalyticsSummaryOut>("/api/exams/analytics/summary");
}

export async function fetchExamDetail(
  examIdOrSlug: string,
  options?: ApiRequestOptions
): Promise<ExamDetailOut> {
  return apiFetch<ExamDetailOut>(
    `/api/exams/${encodeURIComponent(examIdOrSlug)}`,
    undefined,
    options
  );
}

export async function startOrResumeExamAttempt(
  examIdOrSlug: string,
  forceNew = false,
  mode: ExamMode = "timed_mock"
): Promise<ExamAttemptStartOut> {
  const params = new URLSearchParams();
  if (forceNew) params.set("force_new", "true");
  params.set("mode", mode);
  const qs = params.toString();
  return apiFetch<ExamAttemptStartOut>(
    `/api/exams/${encodeURIComponent(examIdOrSlug)}/attempts${qs ? `?${qs}` : ""}`,
    {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ force_new: forceNew, mode }),
    }
  );
}

export async function checkExamQuestion(
  attemptId: string,
  questionId: string,
  answer: ExamAnswerValue
): Promise<ExamQuestionCheckOut> {
  return apiFetch<ExamQuestionCheckOut>(
    `/api/exam-attempts/${encodeURIComponent(attemptId)}/check-question`,
    {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ question_id: questionId, answer }),
    }
  );
}

/**
 * @deprecated Backend `POST /api/auth/claim-guest-data` (and login endpoints)
 * already claims guest exam attempts together with progress, quizzes, resources,
 * simulations, and collections.
 */
export async function claimGuestExamAttempts(): Promise<{ claimed_count: number }> {
  return apiFetch<{ claimed_count: number }>("/api/exam-attempts/claim", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ client_session_id: getClientSessionId() }),
  });
}

export async function saveExamDraft(
  attemptId: string,
  payload: {
    answers: ExamAnswersMap;
    flagged_ids: string[];
    time_spent_seconds: number;
  }
): Promise<ExamDraftSaveOut> {
  return apiFetch<ExamDraftSaveOut>(`/api/exam-attempts/${encodeURIComponent(attemptId)}`, {
    method: "PATCH",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
}

export async function submitExamAttempt(
  attemptId: string,
  payload?: {
    answers?: ExamAnswersMap;
    flagged_ids?: string[];
    time_spent_seconds?: number;
  }
): Promise<ExamSubmitOut> {
  return apiFetch<ExamSubmitOut>(`/api/exam-attempts/${encodeURIComponent(attemptId)}/submit`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload || {}),
  });
}

export async function fetchExamAttempts(filters?: {
  exam_id?: string;
  subject?: SubjectId | "all";
  limit?: number;
}): Promise<ExamAttemptSummaryOut[]> {
  const params = new URLSearchParams();
  if (filters?.exam_id) params.set("exam_id", filters.exam_id);
  if (filters?.subject && filters.subject !== "all") params.set("subject", filters.subject);
  if (filters?.limit) params.set("limit", String(filters.limit));
  const qs = params.toString();
  return apiFetch<ExamAttemptSummaryOut[]>(`/api/exam-attempts${qs ? `?${qs}` : ""}`);
}

export async function fetchExamAttemptDetail(
  attemptId: string
): Promise<ExamSubmitOut | ExamAttemptStartOut> {
  return apiFetch<ExamSubmitOut | ExamAttemptStartOut>(
    `/api/exam-attempts/${encodeURIComponent(attemptId)}`
  );
}
