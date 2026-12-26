import type {
  BookSeries,
  GlobalSearchResponse,
  LessonCreatePayload,
  LessonDetail,
  LessonListItem,
  LessonProgressOut,
  LessonResource,
  QuizSubmitResponse,
  SavedSimulation,
  SimType,
  SubjectId,
  SubjectSummary,
} from "../types";
import { DEFAULT_TIMEOUT_MS, UPLOAD_TIMEOUT_MS, ApiRequestOptions, apiFetch } from "./http";

// ---------------------------------------------------------------------------
// Curriculum, Simulations & Search Endpoints
// ---------------------------------------------------------------------------

export async function fetchSubjects(
  grade?: number | "all",
  book?: BookSeries,
  options?: ApiRequestOptions
): Promise<SubjectSummary[]> {
  const params = new URLSearchParams();
  if (grade && grade !== "all") params.set("grade", String(grade));
  if (book && book !== "ALL") params.set("book", book);
  const qs = params.toString();
  return apiFetch<SubjectSummary[]>(`/api/subjects${qs ? `?${qs}` : ""}`, undefined, options);
}

export async function fetchLessons(
  filters: {
    subject?: SubjectId | "";
    grade?: number | "all";
    book?: BookSeries;
    q?: string;
  },
  options?: ApiRequestOptions
): Promise<LessonListItem[]> {
  const params = new URLSearchParams();
  if (filters.subject) params.set("subject", filters.subject);
  if (filters.grade && filters.grade !== "all") params.set("grade", String(filters.grade));
  if (filters.book && filters.book !== "ALL") params.set("book", filters.book);
  if (filters.q?.trim()) params.set("q", filters.q.trim());
  const qs = params.toString();
  return apiFetch<LessonListItem[]>(`/api/lessons${qs ? `?${qs}` : ""}`, undefined, options);
}

export async function createLesson(payload: LessonCreatePayload): Promise<LessonListItem> {
  return apiFetch<LessonListItem>("/api/lessons", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
}

const lessonDetailCache = new Map<string, LessonDetail>();

export function invalidateLessonCache(lessonId?: string): void {
  if (lessonId) {
    lessonDetailCache.delete(lessonId);
  } else {
    lessonDetailCache.clear();
  }
}

export async function fetchLessonDetail(
  lessonId: string,
  forceRefresh = false,
  options?: ApiRequestOptions
): Promise<LessonDetail> {
  if (!forceRefresh) {
    const cached = lessonDetailCache.get(lessonId);
    if (cached) return cached;
  }
  const detail = await apiFetch<LessonDetail>(
    `/api/lessons/${encodeURIComponent(lessonId)}`,
    undefined,
    options
  );
  lessonDetailCache.set(lessonId, detail);
  return detail;
}

export async function addLessonResource(
  lessonId: string,
  payload: {
    resource_type: "link" | "note" | "file";
    title: string;
    content: string;
    file?: File | null;
  },
  options?: ApiRequestOptions
): Promise<LessonResource> {
  const fd = new FormData();
  fd.append("resource_type", payload.resource_type);
  fd.append("title", payload.title);
  fd.append("content", payload.content);
  if (payload.file) {
    fd.append("file", payload.file);
  }
  const res = await apiFetch<LessonResource>(
    `/api/lessons/${encodeURIComponent(lessonId)}/resources`,
    {
      method: "POST",
      body: fd,
    },
    {
      timeoutMs: payload.file ? UPLOAD_TIMEOUT_MS : DEFAULT_TIMEOUT_MS,
      ...options,
    }
  );
  invalidateLessonCache(lessonId);
  return res;
}

export async function deleteResource(resId: string): Promise<void> {
  await apiFetch(`/api/resources/${encodeURIComponent(resId)}`, {
    method: "DELETE",
  });
  invalidateLessonCache();
}

export async function submitQuiz(
  lessonId: string,
  answers: Record<string, unknown>
): Promise<QuizSubmitResponse> {
  const res = await apiFetch<QuizSubmitResponse>(`/api/lessons/${encodeURIComponent(lessonId)}/quiz-submit`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ answers }),
  });
  invalidateLessonCache(lessonId);
  return res;
}

export async function recordLessonProgress(
  lessonId: string,
  isCompleted = false
): Promise<LessonProgressOut> {
  const res = await apiFetch<LessonProgressOut>(
    `/api/lessons/${encodeURIComponent(lessonId)}/progress`,
    {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ is_completed: isCompleted }),
    }
  );
  if (isCompleted || res.is_completed) {
    invalidateLessonCache(lessonId);
  }
  return res;
}

export async function fetchSimulations(filters?: {
  lesson_id?: string;
  sim_type?: SimType;
}): Promise<SavedSimulation[]> {
  const params = new URLSearchParams();
  if (filters?.lesson_id) params.set("lesson_id", filters.lesson_id);
  if (filters?.sim_type) params.set("sim_type", filters.sim_type);
  const qs = params.toString();
  return apiFetch<SavedSimulation[]>(`/api/simulations${qs ? `?${qs}` : ""}`);
}

export async function createSimulation(payload: {
  lesson_id?: string | null;
  sim_type: SimType;
  title: string;
  author_role: "teacher" | "student";
  description: string;
  params_json: Record<string, unknown>;
}): Promise<SavedSimulation> {
  const created = await apiFetch<SavedSimulation>("/api/simulations", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  invalidateLessonCache(payload.lesson_id || undefined);
  return created;
}

export async function deleteSimulation(simId: string): Promise<void> {
  await apiFetch(`/api/simulations/${encodeURIComponent(simId)}`, {
    method: "DELETE",
  });
  invalidateLessonCache();
}

export async function searchGlobal(
  filters: {
    q?: string;
    subject?: SubjectId | "all";
    grade?: number | "all";
    only_lab?: boolean;
    limit?: number;
  },
  signalOrOptions?: AbortSignal | ApiRequestOptions
): Promise<GlobalSearchResponse> {
  const params = new URLSearchParams();
  if (filters.q?.trim()) params.set("q", filters.q.trim());
  if (filters.subject && filters.subject !== "all") params.set("subject", filters.subject);
  if (filters.grade && filters.grade !== "all") params.set("grade", String(filters.grade));
  if (filters.only_lab) params.set("only_lab", "true");
  if (filters.limit) params.set("limit", String(filters.limit));
  const qs = params.toString();
  const options: ApiRequestOptions | undefined =
    signalOrOptions && typeof AbortSignal !== "undefined" && signalOrOptions instanceof AbortSignal
      ? { signal: signalOrOptions }
      : signalOrOptions && "aborted" in signalOrOptions
      ? { signal: signalOrOptions as AbortSignal }
      : (signalOrOptions as ApiRequestOptions | undefined);
  return apiFetch<GlobalSearchResponse>(`/api/search${qs ? `?${qs}` : ""}`, undefined, options);
}
