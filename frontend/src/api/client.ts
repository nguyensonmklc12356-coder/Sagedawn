import {
  AdminCommentItemOut,
  AdminCommunityResourceItemOut,
  AdminCommunityResourceUpdatePayload,
  AdminExamItemOut,
  AdminExamUpdatePayload,
  AdminLessonCreatePayload,
  AdminLessonItemOut,
  AdminLessonUpdatePayload,
  AdminStatsOut,
  AdminUserCreatePayload,
  AdminUserOut,
  AdminUserUpdatePayload,
  AuthConfigOut,
  AuthTokenResponse,
  BookSeries,
  ClaimGuestDataOut,
  CommunityCommentOut,
  CommunityListResponse,
  CommunityPublishPayload,
  CommunityRemixOut,
  CommunityResourceDetailOut,
  CommunityResourceKind,
  CommunityResourceSummaryOut,
  DashboardOut,
  DevLoginPayload,
  ExamAnalyticsSummaryOut,
  ExamAnswersMap,
  ExamAnswerValue,
  ExamAttemptStartOut,
  ExamAttemptSummaryOut,
  ExamDetailOut,
  ExamDraftSaveOut,
  ExamExtractOut,
  ExamMode,
  ExamQuestionCheckOut,
  ExamSubmitOut,
  ExamSummaryOut,
  ExamType,
  GeometryParseResponse,
  GlobalSearchResponse,
  LeaderboardOut,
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
  UserOut,
  UserUpdatePayload,
} from "../types";
import { safeMediaUrl } from "../utils/safeUrl";

const API_BASE = (import.meta.env.VITE_API_BASE_URL || "").replace(/\/$/, "");

const LEGACY_CLIENT_SESSION_KEY = "sagedown_client_session";
const LEGACY_ACCESS_TOKEN_KEY = "sagedown_access_token";
const LEGACY_REFRESH_TOKEN_KEY = "sagedown_refresh_token";
const OLD_ACCESS_TOKEN_KEY = "sagedawn_access_token";
const OLD_REFRESH_TOKEN_KEY = "sagedawn_refresh_token";

const CLIENT_SESSION_KEY = "sagedawn_client_session";
const CSRF_COOKIE_NAME = "sd_csrf";

function purgeLegacyTokenStorage(): void {
  try {
    localStorage.removeItem(OLD_ACCESS_TOKEN_KEY);
    localStorage.removeItem(OLD_REFRESH_TOKEN_KEY);
    localStorage.removeItem(LEGACY_ACCESS_TOKEN_KEY);
    localStorage.removeItem(LEGACY_REFRESH_TOKEN_KEY);
  } catch {
    // ignore storage errors
  }
}

purgeLegacyTokenStorage();

function readWithMigration(newKey: string, oldKey: string): string | null {
  try {
    const current = localStorage.getItem(newKey);
    if (current !== null) return current;
    const legacy = localStorage.getItem(oldKey);
    if (legacy !== null) {
      localStorage.setItem(newKey, legacy);
      localStorage.removeItem(oldKey);
      return legacy;
    }
    return null;
  } catch {
    return null;
  }
}

function readCookie(name: string): string | null {
  if (typeof document === "undefined" || !document.cookie) return null;
  const prefix = `${name}=`;
  const parts = document.cookie.split(";");
  for (const part of parts) {
    const trimmed = part.trim();
    if (trimmed.startsWith(prefix)) {
      const raw = trimmed.slice(prefix.length);
      try {
        return decodeURIComponent(raw);
      } catch {
        return raw;
      }
    }
  }
  return null;
}

export function resolveMediaUrl(url: string | null | undefined): string {
  return safeMediaUrl(url, { allowBlob: false, apiBase: API_BASE }) ?? "";
}

function generateUuid(): string {
  if (typeof crypto !== "undefined") {
    if (typeof crypto.randomUUID === "function") {
      return crypto.randomUUID();
    }
    if (typeof crypto.getRandomValues === "function") {
      const bytes = new Uint8Array(16);
      crypto.getRandomValues(bytes);
      bytes[6] = (bytes[6] & 0x0f) | 0x40;
      bytes[8] = (bytes[8] & 0x3f) | 0x80;
      const hex = Array.from(bytes, (b) => b.toString(16).padStart(2, "0")).join("");
      return `${hex.slice(0, 8)}-${hex.slice(8, 12)}-${hex.slice(12, 16)}-${hex.slice(16, 20)}-${hex.slice(20)}`;
    }
  }
  throw new Error("Web Crypto API unavailable for secure UUID generation");
}

export function getClientSessionId(): string {
  try {
    let existing = readWithMigration(CLIENT_SESSION_KEY, LEGACY_CLIENT_SESSION_KEY);
    if (!existing) {
      existing = generateUuid();
      localStorage.setItem(CLIENT_SESSION_KEY, existing);
    }
    return existing;
  } catch {
    return "guest-ephemeral-session";
  }
}

let inMemoryAccessToken: string | null = null;
let inMemoryCsrfToken: string | null = null;

export function getStoredAccessToken(): string | null {
  return inMemoryAccessToken;
}

export function getCsrfToken(): string | null {
  return readCookie(CSRF_COOKIE_NAME) || inMemoryCsrfToken;
}

export function setAuthSession(accessToken: string, csrfToken?: string | null): void {
  inMemoryAccessToken = accessToken;
  if (csrfToken !== undefined) {
    inMemoryCsrfToken = csrfToken ?? null;
  }
  purgeLegacyTokenStorage();
}

export function clearAuthTokens(): void {
  inMemoryAccessToken = null;
  inMemoryCsrfToken = null;
  purgeLegacyTokenStorage();
}

let inflightRefresh: Promise<AuthTokenResponse | null> | null = null;
let onUnauthorizedHandler: (() => void) | null = null;

export function setOnUnauthorizedHandler(handler: (() => void) | null): void {
  onUnauthorizedHandler = handler;
}

function isMutatingMethod(method?: string): boolean {
  const m = (method || "GET").toUpperCase();
  return m === "POST" || m === "PUT" || m === "PATCH" || m === "DELETE";
}

async function performTokenRefresh(): Promise<AuthTokenResponse | null> {
  if (!inflightRefresh) {
    const hadSession = Boolean(inMemoryAccessToken);
    inflightRefresh = (async () => {
      try {
        const headers = new Headers({
          "Content-Type": "application/json",
          "X-Client-Session": getClientSessionId(),
          "X-Requested-With": "sagedawn",
        });
        const csrf = getCsrfToken();
        if (csrf) {
          headers.set("X-CSRF-Token", csrf);
        }
        const res = await fetch(`${API_BASE}/api/auth/refresh`, {
          method: "POST",
          credentials: "include",
          headers,
          body: "{}",
        });
        if (!res.ok) {
          if (res.status === 401 || res.status === 403) {
            clearAuthTokens();
            if (hadSession) {
              onUnauthorizedHandler?.();
            }
          }
          return null;
        }
        const data = (await res.json()) as AuthTokenResponse;
        setAuthSession(data.access_token, data.csrf_token);
        return data;
      } catch {
        return null;
      } finally {
        inflightRefresh = null;
      }
    })();
  }
  return inflightRefresh;
}

export async function refreshSession(): Promise<AuthTokenResponse | null> {
  return performTokenRefresh();
}

async function apiFetch<T>(
  path: string,
  init?: RequestInit,
  options?: { skipAuthRefresh?: boolean }
): Promise<T> {
  const url = `${API_BASE}${path}`;
  const method = init?.method;
  const buildHeaders = (tokenOverride?: string | null): Headers => {
    const headers = new Headers(init?.headers || {});
    if (!headers.has("X-Client-Session")) {
      headers.set("X-Client-Session", getClientSessionId());
    }
    if (!headers.has("X-Requested-With")) {
      headers.set("X-Requested-With", "sagedawn");
    }
    if (isMutatingMethod(method) && !headers.has("X-CSRF-Token")) {
      const csrf = getCsrfToken();
      if (csrf) {
        headers.set("X-CSRF-Token", csrf);
      }
    }
    const token = tokenOverride !== undefined ? tokenOverride : getStoredAccessToken();
    if (token && !headers.has("Authorization")) {
      headers.set("Authorization", `Bearer ${token}`);
    }
    return headers;
  };

  let res = await fetch(url, {
    ...init,
    credentials: "include",
    headers: buildHeaders(),
  });

  if (
    res.status === 401 &&
    !options?.skipAuthRefresh &&
    !path.startsWith("/api/auth/refresh") &&
    !path.startsWith("/api/auth/logout") &&
    !path.startsWith("/api/auth/dev-login") &&
    !path.startsWith("/api/auth/oauth-exchange") &&
    !path.startsWith("/api/auth/google/token") &&
    Boolean(getStoredAccessToken() || getCsrfToken())
  ) {
    const refreshed = await performTokenRefresh();
    if (refreshed?.access_token) {
      res = await fetch(url, {
        ...init,
        credentials: "include",
        headers: buildHeaders(refreshed.access_token),
      });
    }
  }

  if (!res.ok) {
    let msg = `Lỗi HTTP ${res.status}`;
    try {
      const err = await res.json();
      msg = err.detail || msg;
    } catch {
      // ignore non-json error
    }
    const error = new Error(msg) as Error & { status?: number };
    error.status = res.status;
    throw error;
  }
  return res.json() as Promise<T>;
}

// ---------------------------------------------------------------------------
// Legacy Curriculum, Geometry & Simulation Endpoints
// ---------------------------------------------------------------------------

export async function fetchSubjects(grade?: number | "all", book?: BookSeries): Promise<SubjectSummary[]> {
  const params = new URLSearchParams();
  if (grade && grade !== "all") params.set("grade", String(grade));
  if (book && book !== "ALL") params.set("book", book);
  const qs = params.toString();
  return apiFetch<SubjectSummary[]>(`/api/subjects${qs ? `?${qs}` : ""}`);
}

export async function fetchLessons(filters: {
  subject?: SubjectId | "";
  grade?: number | "all";
  book?: BookSeries;
  q?: string;
}): Promise<LessonListItem[]> {
  const params = new URLSearchParams();
  if (filters.subject) params.set("subject", filters.subject);
  if (filters.grade && filters.grade !== "all") params.set("grade", String(filters.grade));
  if (filters.book && filters.book !== "ALL") params.set("book", filters.book);
  if (filters.q?.trim()) params.set("q", filters.q.trim());
  const qs = params.toString();
  return apiFetch<LessonListItem[]>(`/api/lessons${qs ? `?${qs}` : ""}`);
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

export async function fetchLessonDetail(lessonId: string, forceRefresh = false): Promise<LessonDetail> {
  if (!forceRefresh) {
    const cached = lessonDetailCache.get(lessonId);
    if (cached) return cached;
  }
  const detail = await apiFetch<LessonDetail>(`/api/lessons/${encodeURIComponent(lessonId)}`);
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
  }
): Promise<LessonResource> {
  const fd = new FormData();
  fd.append("resource_type", payload.resource_type);
  fd.append("title", payload.title);
  fd.append("content", payload.content);
  if (payload.file) {
    fd.append("file", payload.file);
  }
  const res = await apiFetch<LessonResource>(`/api/lessons/${encodeURIComponent(lessonId)}/resources`, {
    method: "POST",
    body: fd,
  });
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

export async function parseGeometryProblem(problemText: string): Promise<GeometryParseResponse> {
  return apiFetch<GeometryParseResponse>("/api/geometry/parse", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ problem_text: problemText }),
  });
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
  signal?: AbortSignal
): Promise<GlobalSearchResponse> {
  const params = new URLSearchParams();
  if (filters.q?.trim()) params.set("q", filters.q.trim());
  if (filters.subject && filters.subject !== "all") params.set("subject", filters.subject);
  if (filters.grade && filters.grade !== "all") params.set("grade", String(filters.grade));
  if (filters.only_lab) params.set("only_lab", "true");
  if (filters.limit) params.set("limit", String(filters.limit));
  const qs = params.toString();
  return apiFetch<GlobalSearchResponse>(`/api/search${qs ? `?${qs}` : ""}`, { signal });
}

// ---------------------------------------------------------------------------
// Auth & User Profile Endpoints (SPEC.md §2.3)
// ---------------------------------------------------------------------------

export function getGoogleLoginUrl(): string {
  return `${API_BASE}/api/auth/google/login`;
}

export async function fetchAuthConfig(): Promise<AuthConfigOut> {
  return apiFetch<AuthConfigOut>("/api/auth/config", undefined, { skipAuthRefresh: true });
}

export async function exchangeOAuthCode(code: string): Promise<AuthTokenResponse> {
  const res = await apiFetch<AuthTokenResponse>(
    "/api/auth/oauth-exchange",
    {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ code }),
    },
    { skipAuthRefresh: true }
  );
  setAuthSession(res.access_token, res.csrf_token);
  return res;
}

export async function loginWithGoogleIdToken(idToken: string): Promise<AuthTokenResponse> {
  const res = await apiFetch<AuthTokenResponse>(
    "/api/auth/google/token",
    {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ id_token: idToken }),
    },
    { skipAuthRefresh: true }
  );
  setAuthSession(res.access_token, res.csrf_token);
  return res;
}

export async function devLogin(payload?: DevLoginPayload): Promise<AuthTokenResponse> {
  const res = await apiFetch<AuthTokenResponse>(
    "/api/auth/dev-login",
    {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload || {}),
    },
    { skipAuthRefresh: true }
  );
  setAuthSession(res.access_token, res.csrf_token);
  return res;
}

export async function fetchMe(): Promise<UserOut> {
  return apiFetch<UserOut>("/api/auth/me");
}

export async function updateMe(payload: UserUpdatePayload): Promise<UserOut> {
  return apiFetch<UserOut>("/api/auth/me", {
    method: "PATCH",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
}

export async function uploadProfileMedia(
  kind: "avatar" | "banner",
  file: File
): Promise<UserOut> {
  const form = new FormData();
  form.append("kind", kind);
  form.append("file", file);
  return apiFetch<UserOut>("/api/users/me/media", {
    method: "POST",
    body: form,
  });
}

export async function skipOnboarding(): Promise<UserOut> {
  return apiFetch<UserOut>("/api/auth/onboarding/skip", {
    method: "POST",
  });
}

export async function claimGuestData(): Promise<ClaimGuestDataOut> {
  return apiFetch<ClaimGuestDataOut>("/api/auth/claim-guest-data", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ client_session_id: getClientSessionId() }),
  });
}

export async function fetchUserDashboard(): Promise<DashboardOut> {
  return apiFetch<DashboardOut>("/api/users/me/dashboard");
}

export async function fetchLeaderboard(params?: {
  grade?: 10 | 11 | 12 | "all";
  sort_by?: "xp" | "streak";
  limit?: number;
}): Promise<LeaderboardOut> {
  const qs = new URLSearchParams();
  if (params?.grade && params.grade !== "all") {
    qs.set("grade", String(params.grade));
  }
  if (params?.sort_by) {
    qs.set("sort_by", params.sort_by);
  }
  if (params?.limit) {
    qs.set("limit", String(params.limit));
  }
  const suffix = qs.toString() ? `?${qs.toString()}` : "";
  return apiFetch<LeaderboardOut>(`/api/users/leaderboard${suffix}`);
}

export async function logoutAuth(): Promise<void> {
  try {
    await apiFetch<{ ok: boolean }>(
      "/api/auth/logout",
      {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: "{}",
      },
      { skipAuthRefresh: true }
    );
  } catch {
    // clear local tokens regardless
  } finally {
    clearAuthTokens();
  }
}

// ---------------------------------------------------------------------------
// Exam Engine GDPT 2018 Endpoints (SPEC.md §2.4)
// ---------------------------------------------------------------------------

export async function fetchExams(filters?: {
  subject?: SubjectId | "all";
  grade?: number | "all";
  exam_type?: ExamType | "all";
  q?: string;
}): Promise<ExamSummaryOut[]> {
  const params = new URLSearchParams();
  if (filters?.subject && filters.subject !== "all") params.set("subject", filters.subject);
  if (filters?.grade && filters.grade !== "all") params.set("grade", String(filters.grade));
  if (filters?.exam_type && filters.exam_type !== "all") params.set("exam_type", filters.exam_type);
  if (filters?.q?.trim()) params.set("q", filters.q.trim());
  const qs = params.toString();
  return apiFetch<ExamSummaryOut[]>(`/api/exams${qs ? `?${qs}` : ""}`);
}

export async function fetchExamAnalytics(): Promise<ExamAnalyticsSummaryOut> {
  return apiFetch<ExamAnalyticsSummaryOut>("/api/exams/analytics/summary");
}

export async function fetchExamDetail(examIdOrSlug: string): Promise<ExamDetailOut> {
  return apiFetch<ExamDetailOut>(`/api/exams/${encodeURIComponent(examIdOrSlug)}`);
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

// ---------------------------------------------------------------------------
// Community Marketplace & AI Exam Extractor Endpoints (SPEC.md §4.5)
// ---------------------------------------------------------------------------

export async function fetchCommunityResources(filters?: {
  kind?: CommunityResourceKind | "all";
  subject?: SubjectId | "all";
  grade?: number | "all";
  book?: BookSeries;
  min_rating?: number | "all";
  sort?: "newest" | "top_rated" | "most_saved" | "most_remixed";
  q?: string;
  limit?: number;
  offset?: number;
}): Promise<CommunityListResponse> {
  const params = new URLSearchParams();
  if (filters?.kind && filters.kind !== "all") params.set("kind", filters.kind);
  if (filters?.subject && filters.subject !== "all") params.set("subject", filters.subject);
  if (filters?.grade && filters.grade !== "all") params.set("grade", String(filters.grade));
  if (filters?.book && filters.book !== "ALL") params.set("book", filters.book);
  if (filters?.min_rating !== undefined && filters.min_rating !== "all") {
    params.set("min_rating", String(filters.min_rating));
  }
  if (filters?.sort) params.set("sort", filters.sort);
  if (filters?.q?.trim()) params.set("q", filters.q.trim());
  if (filters?.limit !== undefined) params.set("limit", String(filters.limit));
  if (filters?.offset !== undefined) params.set("offset", String(filters.offset));
  const qs = params.toString();
  return apiFetch<CommunityListResponse>(`/api/community/resources${qs ? `?${qs}` : ""}`);
}

export async function fetchCommunityCollections(): Promise<CommunityResourceSummaryOut[]> {
  return apiFetch<CommunityResourceSummaryOut[]>("/api/community/collections");
}

export async function fetchCommunityResourceDetail(
  resourceIdOrSlug: string
): Promise<CommunityResourceDetailOut> {
  return apiFetch<CommunityResourceDetailOut>(
    `/api/community/resources/${encodeURIComponent(resourceIdOrSlug)}`
  );
}

export async function uploadCommunityFile(file: File): Promise<{
  file_url: string;
  file_name: string;
  mime_type: string;
  size_bytes: number;
  storage_provider: string;
}> {
  const fd = new FormData();
  fd.append("file", file);
  return apiFetch("/api/community/upload", {
    method: "POST",
    body: fd,
  });
}

export async function extractExamWithAi(payload: {
  file?: File | null;
  raw_text?: string;
  subject_id?: SubjectId;
  grade?: number;
  title?: string;
}): Promise<ExamExtractOut> {
  const fd = new FormData();
  if (payload.file) fd.append("file", payload.file);
  if (payload.raw_text !== undefined) fd.append("raw_text", payload.raw_text);
  if (payload.subject_id) fd.append("subject_id", payload.subject_id);
  if (payload.grade !== undefined) fd.append("grade", String(payload.grade));
  if (payload.title) fd.append("title", payload.title);
  return apiFetch<ExamExtractOut>("/api/ai/extract-exam", {
    method: "POST",
    body: fd,
  });
}

export async function publishCommunityResource(
  payload: CommunityPublishPayload
): Promise<CommunityResourceDetailOut> {
  return apiFetch<CommunityResourceDetailOut>("/api/community/resources", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
}

export async function rateCommunityResource(
  resourceId: string,
  stars: number,
  review_text = ""
): Promise<CommunityResourceDetailOut> {
  return apiFetch<CommunityResourceDetailOut>(
    `/api/community/resources/${encodeURIComponent(resourceId)}/rate`,
    {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ stars, review_text }),
    }
  );
}

export async function postCommunityComment(
  resourceId: string,
  payload: {
    kind: "comment" | "issue_report";
    question_ref?: string;
    body_markdown: string;
  }
): Promise<CommunityCommentOut> {
  return apiFetch<CommunityCommentOut>(
    `/api/community/resources/${encodeURIComponent(resourceId)}/comments`,
    {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    }
  );
}

export async function updateCommunityCommentStatus(
  commentId: string,
  status: "open" | "resolved"
): Promise<CommunityCommentOut> {
  return apiFetch<CommunityCommentOut>(
    `/api/community/comments/${encodeURIComponent(commentId)}`,
    {
      method: "PATCH",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ status }),
    }
  );
}

export async function deleteCommunityComment(commentId: string): Promise<void> {
  await apiFetch(`/api/community/comments/${encodeURIComponent(commentId)}`, {
    method: "DELETE",
  });
}

export async function toggleSaveCommunityResource(
  resourceId: string
): Promise<{ is_saved: boolean; saves_count: number }> {
  return apiFetch<{ is_saved: boolean; saves_count: number }>(
    `/api/community/resources/${encodeURIComponent(resourceId)}/save`,
    {
      method: "POST",
    }
  );
}

export async function remixCommunityResource(
  resourceId: string
): Promise<CommunityRemixOut> {
  return apiFetch<CommunityRemixOut>(
    `/api/community/resources/${encodeURIComponent(resourceId)}/remix`,
    {
      method: "POST",
    }
  );
}

export async function deleteCommunityResource(resourceId: string): Promise<void> {
  await apiFetch(`/api/community/resources/${encodeURIComponent(resourceId)}`, {
    method: "DELETE",
  });
}

// ---------------------------------------------------------------------------
// Admin Management API
// ---------------------------------------------------------------------------

export async function fetchAdminStats(): Promise<AdminStatsOut> {
  return apiFetch<AdminStatsOut>("/api/admin/stats");
}

export async function fetchAdminUsers(params?: {
  q?: string;
  role?: string;
  status?: "all" | "active" | "banned";
}): Promise<AdminUserOut[]> {
  const sp = new URLSearchParams();
  if (params?.q) sp.set("q", params.q);
  if (params?.role) sp.set("role", params.role);
  if (params?.status) sp.set("status", params.status);
  const qs = sp.toString();
  return apiFetch<AdminUserOut[]>(`/api/admin/users${qs ? `?${qs}` : ""}`);
}

export async function createAdminUser(payload: AdminUserCreatePayload): Promise<AdminUserOut> {
  return apiFetch<AdminUserOut>("/api/admin/users", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
}

export async function updateAdminUser(
  userId: string,
  payload: AdminUserUpdatePayload
): Promise<AdminUserOut> {
  return apiFetch<AdminUserOut>(`/api/admin/users/${encodeURIComponent(userId)}`, {
    method: "PATCH",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
}

export async function banAdminUser(userId: string, reason?: string): Promise<AdminUserOut> {
  return apiFetch<AdminUserOut>(`/api/admin/users/${encodeURIComponent(userId)}/ban`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ reason: reason || null }),
  });
}

export async function unbanAdminUser(userId: string): Promise<AdminUserOut> {
  return apiFetch<AdminUserOut>(`/api/admin/users/${encodeURIComponent(userId)}/unban`, {
    method: "POST",
  });
}

export async function deleteAdminUser(userId: string): Promise<{ ok: boolean; deleted_id: string }> {
  return apiFetch<{ ok: boolean; deleted_id: string }>(
    `/api/admin/users/${encodeURIComponent(userId)}`,
    { method: "DELETE" }
  );
}

export async function fetchAdminLessons(params?: {
  q?: string;
  subject?: string;
  grade?: number;
}): Promise<AdminLessonItemOut[]> {
  const sp = new URLSearchParams();
  if (params?.q) sp.set("q", params.q);
  if (params?.subject) sp.set("subject", params.subject);
  if (params?.grade) sp.set("grade", String(params.grade));
  const qs = sp.toString();
  return apiFetch<AdminLessonItemOut[]>(`/api/admin/lessons${qs ? `?${qs}` : ""}`);
}

export async function createAdminLesson(
  payload: AdminLessonCreatePayload
): Promise<AdminLessonItemOut> {
  invalidateLessonCache();
  return apiFetch<AdminLessonItemOut>("/api/admin/lessons", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
}

export async function updateAdminLesson(
  lessonId: string,
  payload: AdminLessonUpdatePayload
): Promise<AdminLessonItemOut> {
  invalidateLessonCache();
  return apiFetch<AdminLessonItemOut>(`/api/admin/lessons/${encodeURIComponent(lessonId)}`, {
    method: "PATCH",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
}

export async function deleteAdminLesson(
  lessonId: string
): Promise<{ ok: boolean; deleted_id: string }> {
  invalidateLessonCache();
  return apiFetch<{ ok: boolean; deleted_id: string }>(
    `/api/admin/lessons/${encodeURIComponent(lessonId)}`,
    { method: "DELETE" }
  );
}

export async function fetchAdminExams(params?: {
  q?: string;
  subject?: string;
  grade?: number;
}): Promise<AdminExamItemOut[]> {
  const sp = new URLSearchParams();
  if (params?.q) sp.set("q", params.q);
  if (params?.subject) sp.set("subject", params.subject);
  if (params?.grade) sp.set("grade", String(params.grade));
  const qs = sp.toString();
  return apiFetch<AdminExamItemOut[]>(`/api/admin/exams${qs ? `?${qs}` : ""}`);
}

export async function updateAdminExam(
  examId: string,
  payload: AdminExamUpdatePayload
): Promise<AdminExamItemOut> {
  return apiFetch<AdminExamItemOut>(`/api/admin/exams/${encodeURIComponent(examId)}`, {
    method: "PATCH",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
}

export async function deleteAdminExam(
  examId: string
): Promise<{ ok: boolean; deleted_id: string }> {
  return apiFetch<{ ok: boolean; deleted_id: string }>(
    `/api/admin/exams/${encodeURIComponent(examId)}`,
    { method: "DELETE" }
  );
}

export async function fetchAdminCommunityResources(params?: {
  q?: string;
  subject?: string;
}): Promise<AdminCommunityResourceItemOut[]> {
  const sp = new URLSearchParams();
  if (params?.q) sp.set("q", params.q);
  if (params?.subject) sp.set("subject", params.subject);
  const qs = sp.toString();
  return apiFetch<AdminCommunityResourceItemOut[]>(
    `/api/admin/community/resources${qs ? `?${qs}` : ""}`
  );
}

export async function updateAdminCommunityResource(
  resourceId: string,
  payload: AdminCommunityResourceUpdatePayload
): Promise<AdminCommunityResourceItemOut> {
  return apiFetch<AdminCommunityResourceItemOut>(
    `/api/admin/community/resources/${encodeURIComponent(resourceId)}`,
    {
      method: "PATCH",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    }
  );
}

export async function deleteAdminCommunityResource(
  resourceId: string
): Promise<{ ok: boolean; deleted_id: string }> {
  return apiFetch<{ ok: boolean; deleted_id: string }>(
    `/api/admin/community/resources/${encodeURIComponent(resourceId)}`,
    { method: "DELETE" }
  );
}

export async function fetchAdminComments(): Promise<AdminCommentItemOut[]> {
  return apiFetch<AdminCommentItemOut[]>("/api/admin/community/comments");
}

export async function updateAdminComment(
  commentId: string,
  status: "open" | "resolved"
): Promise<AdminCommentItemOut> {
  return apiFetch<AdminCommentItemOut>(
    `/api/admin/community/comments/${encodeURIComponent(commentId)}`,
    {
      method: "PATCH",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ status }),
    }
  );
}

export async function deleteAdminComment(
  commentId: string
): Promise<{ ok: boolean; deleted_id: string }> {
  return apiFetch<{ ok: boolean; deleted_id: string }>(
    `/api/admin/community/comments/${encodeURIComponent(commentId)}`,
    { method: "DELETE" }
  );
}
