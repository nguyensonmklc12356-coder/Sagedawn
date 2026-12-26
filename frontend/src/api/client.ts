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

export const DEFAULT_TIMEOUT_MS = 15_000;
export const UPLOAD_TIMEOUT_MS = 60_000;
export const GEOMETRY_TIMEOUT_MS = 25_000;

export interface ApiRequestOptions {
  signal?: AbortSignal;
  timeoutMs?: number;
}

interface InternalFetchOptions extends ApiRequestOptions {
  skipAuthRefresh?: boolean;
}

export interface ApiErrorInit {
  status: number;
  code: string;
  message: string;
  retryAfterMs?: number;
  isNetworkError?: boolean;
  isTimeout?: boolean;
  isAborted?: boolean;
  isRetryable?: boolean;
  fieldErrors?: Record<string, string>;
  requestId?: string;
}

export class ApiError extends Error {
  readonly status: number;
  readonly code: string;
  readonly retryAfterMs?: number;
  readonly isNetworkError: boolean;
  readonly isTimeout: boolean;
  readonly isAborted: boolean;
  readonly isRetryable: boolean;
  readonly fieldErrors?: Record<string, string>;
  readonly requestId?: string;

  constructor(init: ApiErrorInit) {
    super(init.message);
    this.name = init.isAborted ? "AbortError" : "ApiError";
    this.status = init.status;
    this.code = init.code;
    this.retryAfterMs = init.retryAfterMs;
    this.isNetworkError = Boolean(init.isNetworkError);
    this.isTimeout = Boolean(init.isTimeout);
    this.isAborted = Boolean(init.isAborted);
    this.isRetryable = Boolean(init.isRetryable);
    this.fieldErrors = init.fieldErrors;
    this.requestId = init.requestId;
    Object.setPrototypeOf(this, new.target.prototype);
  }
}

export type RefreshStatus = "ok" | "unauthorized" | "banned" | "transient_error";

export interface RefreshOutcome {
  status: RefreshStatus;
  data: AuthTokenResponse | null;
  error?: ApiError;
}

type AuthBroadcastMessage =
  | {
      type: "auth_updated";
      accessToken: string;
      csrfToken?: string | null;
      user?: UserOut | null;
    }
  | { type: "logout" };

export type AuthBroadcastEvent =
  | { type: "auth_updated"; user: UserOut | null }
  | { type: "logout" };

const AUTH_BROADCAST_CHANNEL_NAME = "sagedawn-auth";
const UUID_RE = /^[0-9a-f]{8}-[0-9a-f]{4}-[1-5][0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i;
const SAFE_CODE_RE = /^[a-z0-9_.:-]{1,64}$/i;
const LESSON_UPLOAD_PATH_RE = /^\/api\/lessons\/[^/]+\/resources$/;

function isValidUuid(value: string | null | undefined): value is string {
  return Boolean(value && UUID_RE.test(value.trim()));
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

let ephemeralSessionId: string | null = null;

function tryGetClientSessionId(): string | null {
  try {
    const existing = readWithMigration(CLIENT_SESSION_KEY, LEGACY_CLIENT_SESSION_KEY);
    if (isValidUuid(existing)) {
      return existing.trim();
    }
    const fresh = generateUuid();
    localStorage.setItem(CLIENT_SESSION_KEY, fresh);
    return fresh;
  } catch {
    try {
      if (!isValidUuid(ephemeralSessionId)) {
        ephemeralSessionId = generateUuid();
      }
      return ephemeralSessionId;
    } catch {
      return null;
    }
  }
}

export function getClientSessionId(): string {
  return tryGetClientSessionId() ?? "";
}

let inMemoryAccessToken: string | null = null;
let inMemoryCsrfToken: string | null = null;
let tokenGeneration = 0;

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
  tokenGeneration += 1;
  purgeLegacyTokenStorage();
}

export function clearAuthTokens(): void {
  inMemoryAccessToken = null;
  inMemoryCsrfToken = null;
  tokenGeneration += 1;
  purgeLegacyTokenStorage();
}

let authChannel: BroadcastChannel | null = null;
const authBroadcastListeners = new Set<(event: AuthBroadcastEvent) => void>();

function ensureAuthChannel(): BroadcastChannel | null {
  if (authChannel) return authChannel;
  if (typeof BroadcastChannel === "undefined") return null;
  try {
    const ch = new BroadcastChannel(AUTH_BROADCAST_CHANNEL_NAME);
    ch.onmessage = (ev: MessageEvent) => {
      const data = ev?.data as Partial<AuthBroadcastMessage> | null;
      if (!data || typeof data !== "object") return;
      if (data.type === "auth_updated" && typeof data.accessToken === "string" && data.accessToken) {
        setAuthSession(data.accessToken, data.csrfToken);
        const event: AuthBroadcastEvent = {
          type: "auth_updated",
          user: data.user && typeof data.user === "object" ? data.user : null,
        };
        authBroadcastListeners.forEach((listener) => listener(event));
      } else if (data.type === "logout") {
        clearAuthTokens();
        const event: AuthBroadcastEvent = { type: "logout" };
        authBroadcastListeners.forEach((listener) => listener(event));
      }
    };
    authChannel = ch;
    return ch;
  } catch {
    return null;
  }
}

ensureAuthChannel();

function postAuthBroadcast(msg: AuthBroadcastMessage): void {
  try {
    const ch = ensureAuthChannel();
    ch?.postMessage(msg);
  } catch {
    // ignore cross-tab channel errors
  }
}

function broadcastAuthSession(res: AuthTokenResponse): void {
  postAuthBroadcast({
    type: "auth_updated",
    accessToken: res.access_token,
    csrfToken: res.csrf_token ?? null,
    user: res.user ?? null,
  });
}

function broadcastLogout(): void {
  postAuthBroadcast({ type: "logout" });
}

export function subscribeAuthBroadcast(
  listener: (event: AuthBroadcastEvent) => void
): () => void {
  ensureAuthChannel();
  authBroadcastListeners.add(listener);
  return () => {
    authBroadcastListeners.delete(listener);
  };
}

let inflightRefresh: Promise<RefreshOutcome> | null = null;
let onUnauthorizedHandler: ((error?: ApiError) => void) | null = null;

export function setOnUnauthorizedHandler(
  handler: ((error?: ApiError) => void) | null
): void {
  onUnauthorizedHandler = handler;
}

function isMutatingMethod(method?: string): boolean {
  const m = (method || "GET").toUpperCase();
  return m === "POST" || m === "PUT" || m === "PATCH" || m === "DELETE";
}

function sanitizeRequestId(raw: unknown): string | undefined {
  if (typeof raw !== "string") return undefined;
  const trimmed = raw.trim();
  if (!trimmed || trimmed.length > 128) return undefined;
  return /^[a-zA-Z0-9._:-]+$/.test(trimmed) ? trimmed : undefined;
}

function sanitizeCode(raw: unknown): string | undefined {
  if (typeof raw !== "string") return undefined;
  const trimmed = raw.trim();
  return SAFE_CODE_RE.test(trimmed) ? trimmed : undefined;
}

function parseRetryAfter(headerValue: string | null): number | undefined {
  if (!headerValue) return undefined;
  const trimmed = headerValue.trim();
  if (!trimmed) return undefined;
  if (/^\d+$/.test(trimmed)) {
    const seconds = Number(trimmed);
    return Number.isFinite(seconds) ? Math.max(0, seconds * 1000) : undefined;
  }
  const dateMs = Date.parse(trimmed);
  if (Number.isFinite(dateMs)) {
    return Math.max(0, dateMs - Date.now());
  }
  return undefined;
}

function looksLikeInternalDump(text: string): boolean {
  return (
    /traceback\s*\(most recent call last\)/i.test(text) ||
    /<!doctype\s+html/i.test(text) ||
    /<html[\s>]/i.test(text) ||
    /\bat\s+[^\s]+\s+\([^)]+:\d+:\d+\)/.test(text)
  );
}

function formatValidationErrors(
  detail: unknown[]
): { message: string; fieldErrors: Record<string, string> } {
  const fieldErrors: Record<string, string> = {};
  const parts: string[] = [];

  for (const item of detail) {
    if (typeof item === "string") {
      const cleaned = item.trim();
      if (cleaned) {
        if (!fieldErrors._root) fieldErrors._root = cleaned;
        parts.push(cleaned);
      }
      continue;
    }
    if (!item || typeof item !== "object") continue;
    const entry = item as { loc?: unknown; msg?: unknown };
    const locArr = Array.isArray(entry.loc) ? entry.loc : [];
    const filteredLoc = locArr
      .filter((seg, idx) => {
        if (idx === 0 && (seg === "body" || seg === "query" || seg === "path" || seg === "header")) {
          return false;
        }
        return typeof seg === "string" || typeof seg === "number";
      })
      .map(String);
    const key = filteredLoc.join(".") || "_root";
    const rawMsg = typeof entry.msg === "string" ? entry.msg.trim() : "";
    const msg = rawMsg.replace(/^Value error,\s*/i, "") || "Giá trị không hợp lệ";
    if (!fieldErrors[key]) {
      fieldErrors[key] = msg;
    }
    parts.push(key === "_root" ? msg : `${key}: ${msg}`);
  }

  const summary =
    parts.length > 0
      ? `Dữ liệu không hợp lệ: ${parts.slice(0, 3).join("; ")}${parts.length > 3 ? "…" : ""}`
      : "Dữ liệu gửi lên không hợp lệ.";

  return { message: summary, fieldErrors };
}

function normalizeErrorResponse(res: Response, rawText: string): ApiError {
  let body: Record<string, unknown> | null = null;
  if (rawText && rawText.trim()) {
    try {
      const parsed: unknown = JSON.parse(rawText);
      if (parsed && typeof parsed === "object" && !Array.isArray(parsed)) {
        body = parsed as Record<string, unknown>;
      }
    } catch {
      body = null;
    }
  }

  const requestId =
    sanitizeRequestId(body?.request_id) ?? sanitizeRequestId(res.headers.get("x-request-id"));
  const bodyCode = sanitizeCode(body?.code) ?? sanitizeCode(res.headers.get("x-error-code"));
  const retryAfterMs = parseRetryAfter(res.headers.get("retry-after"));
  const status = res.status;

  if (status >= 500) {
    const isTransientGateway = status === 502 || status === 503 || status === 504;
    const baseMsg = isTransientGateway
      ? "Máy chủ tạm thời không khả dụng. Vui lòng thử lại sau."
      : "Lỗi hệ thống nội bộ. Vui lòng thử lại sau.";
    const message = requestId ? `${baseMsg} (Mã yêu cầu: ${requestId})` : baseMsg;
    return new ApiError({
      status,
      code:
        bodyCode ??
        (status === 502
          ? "bad_gateway"
          : status === 503
          ? "service_unavailable"
          : status === 504
          ? "gateway_timeout"
          : "server_error"),
      message,
      retryAfterMs,
      isRetryable: isTransientGateway,
      requestId,
    });
  }

  const detail = body?.detail;

  if (status === 422 && Array.isArray(detail)) {
    const { message, fieldErrors } = formatValidationErrors(detail);
    return new ApiError({
      status,
      code: bodyCode ?? "validation_error",
      message,
      fieldErrors,
      requestId,
      isRetryable: false,
    });
  }

  if (Array.isArray(detail)) {
    const { message, fieldErrors } = formatValidationErrors(detail);
    return new ApiError({
      status,
      code: bodyCode ?? `http_${status}`,
      message,
      fieldErrors,
      requestId,
      isRetryable: false,
    });
  }

  const safeDetail =
    typeof detail === "string" && detail.trim() && !looksLikeInternalDump(detail)
      ? detail.trim()
      : null;

  if (status === 401) {
    return new ApiError({
      status,
      code: bodyCode ?? "unauthorized",
      message: safeDetail ?? "Phiên đăng nhập không hợp lệ hoặc đã hết hạn.",
      requestId,
      isRetryable: false,
    });
  }

  if (status === 403) {
    return new ApiError({
      status,
      code: bodyCode ?? "forbidden",
      message: safeDetail ?? "Bạn không có quyền thực hiện thao tác này.",
      requestId,
      isRetryable: false,
    });
  }

  if (status === 429) {
    return new ApiError({
      status,
      code: bodyCode ?? "rate_limited",
      message: safeDetail ?? "Bạn thao tác quá nhanh. Vui lòng thử lại sau.",
      retryAfterMs,
      requestId,
      isRetryable: true,
    });
  }

  return new ApiError({
    status,
    code: bodyCode ?? (status === 422 ? "validation_error" : `http_${status}`),
    message: safeDetail ?? `Yêu cầu không hợp lệ (HTTP ${status}).`,
    retryAfterMs,
    requestId,
    isRetryable: false,
  });
}

async function readResponseTextSafe(res: Response): Promise<string> {
  try {
    return await res.text();
  } catch {
    return "";
  }
}

async function parseResponseBody<T>(res: Response): Promise<T> {
  if (res.status === 204 || res.status === 205 || res.status === 304) {
    return undefined as T;
  }
  const contentLength = res.headers.get("content-length");
  if (contentLength !== null && contentLength.trim() === "0") {
    return undefined as T;
  }
  const text = await res.text();
  if (!text || !text.trim()) {
    return undefined as T;
  }
  try {
    return JSON.parse(text) as T;
  } catch {
    throw new ApiError({
      status: res.status,
      code: "invalid_response",
      message: "Phản hồi từ máy chủ không đúng định dạng JSON.",
      requestId: sanitizeRequestId(res.headers.get("x-request-id")),
      isRetryable: false,
    });
  }
}

function createTimeoutController(
  callerSignal: AbortSignal | undefined,
  timeoutMs: number
): {
  signal: AbortSignal;
  didTimeout: () => boolean;
  didCallerAbort: () => boolean;
  cleanup: () => void;
} {
  const controller = new AbortController();
  let timedOut = false;
  let callerAborted = false;

  const onCallerAbort = () => {
    callerAborted = true;
    controller.abort(callerSignal?.reason);
  };

  if (callerSignal) {
    if (callerSignal.aborted) {
      callerAborted = true;
      controller.abort(callerSignal.reason);
    } else {
      callerSignal.addEventListener("abort", onCallerAbort, { once: true });
    }
  }

  let timer: ReturnType<typeof setTimeout> | undefined;
  if (timeoutMs > 0 && !callerAborted) {
    timer = setTimeout(() => {
      timedOut = true;
      controller.abort(new Error("Request timeout"));
    }, timeoutMs);
  }

  const cleanup = () => {
    if (timer !== undefined) {
      clearTimeout(timer);
      timer = undefined;
    }
    if (callerSignal) {
      callerSignal.removeEventListener("abort", onCallerAbort);
    }
  };

  return {
    signal: controller.signal,
    didTimeout: () => timedOut,
    didCallerAbort: () => callerAborted,
    cleanup,
  };
}

function createAbortError(): ApiError {
  return new ApiError({
    status: 0,
    code: "aborted",
    message: "Yêu cầu đã bị hủy.",
    isAborted: true,
    isTimeout: false,
    isNetworkError: false,
    isRetryable: false,
  });
}

function classifyFetchError(
  err: unknown,
  didTimeout: boolean,
  didCallerAbort: boolean,
  callerSignal?: AbortSignal
): ApiError {
  if (err instanceof ApiError) return err;
  if (didCallerAbort || callerSignal?.aborted) {
    return createAbortError();
  }
  if (didTimeout) {
    return new ApiError({
      status: 0,
      code: "timeout",
      message: "Yêu cầu quá thời gian chờ. Vui lòng thử lại.",
      isTimeout: true,
      isAborted: false,
      isNetworkError: false,
      isRetryable: true,
    });
  }
  return new ApiError({
    status: 0,
    code: "network_error",
    message: "Không thể kết nối đến máy chủ. Vui lòng kiểm tra mạng và thử lại.",
    isNetworkError: true,
    isTimeout: false,
    isAborted: false,
    isRetryable: true,
  });
}

function resolveDefaultTimeoutMs(path: string, init?: RequestInit): number {
  const cleanPath = path.split("?")[0];
  if (
    cleanPath === "/api/ai/extract-exam" ||
    cleanPath === "/api/community/upload" ||
    cleanPath === "/api/users/me/media" ||
    LESSON_UPLOAD_PATH_RE.test(cleanPath) ||
    (typeof FormData !== "undefined" && init?.body instanceof FormData)
  ) {
    return UPLOAD_TIMEOUT_MS;
  }
  if (cleanPath === "/api/geometry/parse") {
    return GEOMETRY_TIMEOUT_MS;
  }
  return DEFAULT_TIMEOUT_MS;
}

function shouldSkipAuthRefresh(path: string): boolean {
  if (
    path.startsWith("/api/auth/refresh") ||
    path.startsWith("/api/auth/logout") ||
    path.startsWith("/api/auth/oauth-exchange") ||
    path.startsWith("/api/auth/google/token") ||
    path.startsWith("/api/auth/config")
  ) {
    return true;
  }
  if (import.meta.env.DEV && path.startsWith("/api/auth/dev-login")) {
    return true;
  }
  return false;
}

function buildRequestHeaders(
  init: RequestInit | undefined,
  method: string | undefined,
  options?: { tokenOverride?: string | null; refreshCsrf?: boolean }
): Headers {
  const headers = new Headers(init?.headers || {});
  if (!headers.has("X-Client-Session")) {
    const cid = tryGetClientSessionId();
    if (cid) {
      headers.set("X-Client-Session", cid);
    }
  }
  if (!headers.has("X-Requested-With")) {
    headers.set("X-Requested-With", "sagedawn");
  }
  if (isMutatingMethod(method) && (options?.refreshCsrf || !headers.has("X-CSRF-Token"))) {
    const csrf = getCsrfToken();
    if (csrf) {
      headers.set("X-CSRF-Token", csrf);
    }
  }
  const token =
    options?.tokenOverride !== undefined ? options.tokenOverride : getStoredAccessToken();
  if (token && (options?.tokenOverride !== undefined || !headers.has("Authorization"))) {
    headers.set("Authorization", `Bearer ${token}`);
  }
  return headers;
}

async function performTokenRefreshDetailed(): Promise<RefreshOutcome> {
  if (!inflightRefresh) {
    const hadSession = Boolean(inMemoryAccessToken);
    inflightRefresh = (async (): Promise<RefreshOutcome> => {
      const tc = createTimeoutController(undefined, DEFAULT_TIMEOUT_MS);
      try {
        const headers = new Headers({
          "Content-Type": "application/json",
          "X-Requested-With": "sagedawn",
        });
        const cid = tryGetClientSessionId();
        if (cid) {
          headers.set("X-Client-Session", cid);
        }
        const csrf = getCsrfToken();
        if (csrf) {
          headers.set("X-CSRF-Token", csrf);
        }
        const res = await fetch(`${API_BASE}/api/auth/refresh`, {
          method: "POST",
          credentials: "include",
          headers,
          body: "{}",
          signal: tc.signal,
        });
        if (!res.ok) {
          const rawText = await readResponseTextSafe(res);
          const apiErr = normalizeErrorResponse(res, rawText);
          if (res.status === 401) {
            clearAuthTokens();
            if (hadSession) {
              onUnauthorizedHandler?.(apiErr);
            }
            return { status: "unauthorized", data: null, error: apiErr };
          }
          if (res.status === 403 && apiErr.code === "account_banned") {
            clearAuthTokens();
            if (hadSession) {
              broadcastLogout();
              onUnauthorizedHandler?.(apiErr);
            }
            return { status: "banned", data: null, error: apiErr };
          }
          // Generic 403 (e.g. CSRF mismatch), 429, 5xx -> keep existing session intact
          return { status: "transient_error", data: null, error: apiErr };
        }
        const data = await parseResponseBody<AuthTokenResponse>(res);
        if (!data || typeof data.access_token !== "string" || !data.access_token) {
          return {
            status: "transient_error",
            data: null,
            error: new ApiError({
              status: res.status,
              code: "invalid_response",
              message: "Phản hồi làm mới phiên đăng nhập không hợp lệ.",
              isRetryable: false,
            }),
          };
        }
        setAuthSession(data.access_token, data.csrf_token);
        broadcastAuthSession(data);
        return { status: "ok", data };
      } catch (err) {
        const apiErr = classifyFetchError(err, tc.didTimeout(), tc.didCallerAbort());
        return { status: "transient_error", data: null, error: apiErr };
      } finally {
        tc.cleanup();
        inflightRefresh = null;
      }
    })();
  }
  return inflightRefresh;
}

export async function refreshSessionDetailed(): Promise<RefreshOutcome> {
  return performTokenRefreshDetailed();
}

export async function refreshSession(): Promise<AuthTokenResponse | null> {
  const outcome = await performTokenRefreshDetailed();
  return outcome.status === "ok" ? outcome.data : null;
}

export async function apiFetch<T>(
  path: string,
  init?: RequestInit,
  options?: InternalFetchOptions
): Promise<T> {
  const url = `${API_BASE}${path}`;
  const method = init?.method;
  const callerSignal = options?.signal ?? init?.signal ?? undefined;
  const timeoutMs = options?.timeoutMs ?? resolveDefaultTimeoutMs(path, init);

  const executeOnce = async (
    tokenOverride?: string | null,
    refreshCsrf = false
  ): Promise<
    | { ok: true; data: T }
    | { ok: false; status: number; response: Response; error: ApiError }
  > => {
    if (callerSignal?.aborted) {
      throw createAbortError();
    }
    const tc = createTimeoutController(callerSignal, timeoutMs);
    try {
      const res = await fetch(url, {
        ...init,
        credentials: "include",
        headers: buildRequestHeaders(init, method, { tokenOverride, refreshCsrf }),
        signal: tc.signal,
      });
      if (!res.ok && res.status !== 304) {
        const rawText = await readResponseTextSafe(res);
        return {
          ok: false,
          status: res.status,
          response: res,
          error: normalizeErrorResponse(res, rawText),
        };
      }
      const data = await parseResponseBody<T>(res);
      return { ok: true, data };
    } catch (err) {
      throw classifyFetchError(err, tc.didTimeout(), tc.didCallerAbort(), callerSignal);
    } finally {
      tc.cleanup();
    }
  };

  const usedTokenGeneration = tokenGeneration;
  const hadSessionAtStart = Boolean(inMemoryAccessToken);
  let result = await executeOnce();

  if (
    !result.ok &&
    result.status === 401 &&
    !options?.skipAuthRefresh &&
    !shouldSkipAuthRefresh(path)
  ) {
    if (tokenGeneration > usedTokenGeneration && inMemoryAccessToken) {
      // Another request or tab already refreshed the access token — retry once without refreshing again
      result = await executeOnce(inMemoryAccessToken, true);
    } else if (
      tokenGeneration === usedTokenGeneration &&
      Boolean(getStoredAccessToken() || getCsrfToken())
    ) {
      const outcome = await performTokenRefreshDetailed();
      if (outcome.status === "ok" && outcome.data?.access_token) {
        result = await executeOnce(outcome.data.access_token, true);
      } else if (outcome.status === "banned" && outcome.error) {
        throw outcome.error;
      } else if (outcome.status === "transient_error" && outcome.error) {
        throw outcome.error;
      }
    }
  }

  if (!result.ok) {
    if (result.status === 403 && result.error.code === "account_banned") {
      clearAuthTokens();
      if (hadSessionAtStart) {
        broadcastLogout();
        onUnauthorizedHandler?.(result.error);
      }
    }
    throw result.error;
  }

  return result.data;
}

export async function retryIdempotent<T>(
  fn: () => Promise<T>,
  options?: {
    method?: string;
    maxRetries?: number;
    baseDelayMs?: number;
    maxDelayMs?: number;
    signal?: AbortSignal;
  }
): Promise<T> {
  const method = (options?.method || "GET").toUpperCase();
  const isIdempotent = method === "GET" || method === "HEAD" || method === "OPTIONS";
  const maxRetries = isIdempotent ? Math.max(0, options?.maxRetries ?? 1) : 0;
  const baseDelayMs = Math.max(0, options?.baseDelayMs ?? 300);
  const maxDelayMs = Math.max(baseDelayMs, options?.maxDelayMs ?? 5_000);

  let attempt = 0;
  while (true) {
    if (options?.signal?.aborted) {
      throw createAbortError();
    }
    try {
      return await fn();
    } catch (err) {
      if (
        attempt >= maxRetries ||
        !(err instanceof ApiError) ||
        !err.isRetryable ||
        err.isAborted
      ) {
        throw err;
      }
      const computedDelay = Math.min(maxDelayMs, baseDelayMs * 2 ** attempt);
      const delayMs =
        err.retryAfterMs !== undefined
          ? Math.min(maxDelayMs, Math.max(0, err.retryAfterMs))
          : computedDelay;
      attempt += 1;
      await new Promise<void>((resolve, reject) => {
        const sig = options?.signal;
        if (sig?.aborted) {
          reject(createAbortError());
          return;
        }
        const onAbort = () => {
          clearTimeout(timer);
          reject(createAbortError());
        };
        const timer = setTimeout(() => {
          sig?.removeEventListener("abort", onAbort);
          resolve();
        }, delayMs);
        sig?.addEventListener("abort", onAbort, { once: true });
      });
    }
  }
}

// ---------------------------------------------------------------------------
// Legacy Curriculum, Geometry & Simulation Endpoints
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

export async function parseGeometryProblem(
  problemText: string,
  options?: ApiRequestOptions
): Promise<GeometryParseResponse> {
  return apiFetch<GeometryParseResponse>(
    "/api/geometry/parse",
    {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ problem_text: problemText }),
    },
    { timeoutMs: GEOMETRY_TIMEOUT_MS, ...options }
  );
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
  broadcastAuthSession(res);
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
  broadcastAuthSession(res);
  return res;
}

export async function devLogin(payload?: DevLoginPayload): Promise<AuthTokenResponse> {
  if (!import.meta.env.DEV) {
    throw new ApiError({
      status: 403,
      code: "dev_auth_disabled",
      message: "Chức năng đăng nhập thử chỉ khả dụng trong môi trường phát triển.",
    });
  }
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
  broadcastAuthSession(res);
  return res;
}

export async function fetchMe(options?: ApiRequestOptions): Promise<UserOut> {
  return apiFetch<UserOut>("/api/auth/me", undefined, options);
}

export const fetchCurrentUser = fetchMe;

export async function updateMe(payload: UserUpdatePayload): Promise<UserOut> {
  return apiFetch<UserOut>("/api/auth/me", {
    method: "PATCH",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
}

export async function uploadProfileMedia(
  kind: "avatar" | "banner",
  file: File,
  options?: ApiRequestOptions
): Promise<UserOut> {
  const form = new FormData();
  form.append("kind", kind);
  form.append("file", file);
  return apiFetch<UserOut>(
    "/api/users/me/media",
    {
      method: "POST",
      body: form,
    },
    { timeoutMs: UPLOAD_TIMEOUT_MS, ...options }
  );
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

export async function fetchUserDashboard(options?: ApiRequestOptions): Promise<DashboardOut> {
  return apiFetch<DashboardOut>("/api/users/me/dashboard", undefined, options);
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
    broadcastLogout();
  }
}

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

// ---------------------------------------------------------------------------
// Community Marketplace & AI Exam Extractor Endpoints (SPEC.md §4.5)
// ---------------------------------------------------------------------------

export async function fetchCommunityResources(
  filters?: {
    kind?: CommunityResourceKind | "all";
    subject?: SubjectId | "all";
    grade?: number | "all";
    book?: BookSeries;
    min_rating?: number | "all";
    sort?: "newest" | "top_rated" | "most_saved" | "most_remixed";
    q?: string;
    limit?: number;
    offset?: number;
  },
  options?: ApiRequestOptions
): Promise<CommunityListResponse> {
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
  return apiFetch<CommunityListResponse>(
    `/api/community/resources${qs ? `?${qs}` : ""}`,
    undefined,
    options
  );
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

export async function uploadCommunityFile(
  file: File,
  options?: ApiRequestOptions
): Promise<{
  file_url: string;
  file_name: string;
  mime_type: string;
  size_bytes: number;
  storage_provider: string;
}> {
  const fd = new FormData();
  fd.append("file", file);
  return apiFetch(
    "/api/community/upload",
    {
      method: "POST",
      body: fd,
    },
    { timeoutMs: UPLOAD_TIMEOUT_MS, ...options }
  );
}

export async function extractExamWithAi(
  payload: {
    file?: File | null;
    raw_text?: string;
    subject_id?: SubjectId;
    grade?: number;
    title?: string;
  },
  options?: ApiRequestOptions
): Promise<ExamExtractOut> {
  const fd = new FormData();
  if (payload.file) fd.append("file", payload.file);
  if (payload.raw_text !== undefined) fd.append("raw_text", payload.raw_text);
  if (payload.subject_id) fd.append("subject_id", payload.subject_id);
  if (payload.grade !== undefined) fd.append("grade", String(payload.grade));
  if (payload.title) fd.append("title", payload.title);
  return apiFetch<ExamExtractOut>(
    "/api/ai/extract-exam",
    {
      method: "POST",
      body: fd,
    },
    { timeoutMs: UPLOAD_TIMEOUT_MS, ...options }
  );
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
  const created = await apiFetch<AdminLessonItemOut>("/api/admin/lessons", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  invalidateLessonCache();
  return created;
}

export async function updateAdminLesson(
  lessonId: string,
  payload: AdminLessonUpdatePayload
): Promise<AdminLessonItemOut> {
  const updated = await apiFetch<AdminLessonItemOut>(
    `/api/admin/lessons/${encodeURIComponent(lessonId)}`,
    {
      method: "PATCH",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    }
  );
  invalidateLessonCache();
  return updated;
}

export async function deleteAdminLesson(
  lessonId: string
): Promise<{ ok: boolean; deleted_id: string }> {
  const deleted = await apiFetch<{ ok: boolean; deleted_id: string }>(
    `/api/admin/lessons/${encodeURIComponent(lessonId)}`,
    { method: "DELETE" }
  );
  invalidateLessonCache();
  return deleted;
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
