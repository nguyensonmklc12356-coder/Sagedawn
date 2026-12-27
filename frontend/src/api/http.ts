import type { AuthTokenResponse, UserOut } from "../types";
import { resolvePresetAssetUrl } from "../utils/assetUrls";
import { safeMediaUrl } from "../utils/safeUrl";

export const CONFIGURED_API_BASE = (import.meta.env.VITE_API_BASE_URL || "").trim().replace(/\/$/, "");

export function resolveRuntimeApiBase(
  configuredBase: string = CONFIGURED_API_BASE,
  currentHostname?: string
): string {
  const cleaned = configuredBase.trim().replace(/\/$/, "");
  if (!cleaned) return "";
  const host = (
    currentHostname ??
    (typeof window !== "undefined" && window.location ? window.location.hostname : "")
  )
    .trim()
    .toLowerCase();
  if (host.endsWith(".vercel.app")) {
    try {
      const parsed = new URL(cleaned);
      if (parsed.hostname.toLowerCase() !== host) {
        return "";
      }
    } catch {
      return "";
    }
  }
  return cleaned;
}

export const API_BASE = resolveRuntimeApiBase();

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

/**
 * Validates a media URL and maps legacy root-relative preset PNG paths
 * (stored in older profile rows) to their optimized WebP equivalents.
 * Non-preset paths (/uploads/*, /icons/*, external URLs) pass through unchanged.
 */
export function resolveMediaUrl(url: string | null | undefined): string {
  const safe = safeMediaUrl(url, { allowBlob: false, apiBase: API_BASE });
  if (!safe) return "";
  return resolvePresetAssetUrl(safe);
}

export const DEFAULT_TIMEOUT_MS = 15_000;
export const UPLOAD_TIMEOUT_MS = 60_000;
export const GEOMETRY_TIMEOUT_MS = 25_000;

export interface ApiRequestOptions {
  signal?: AbortSignal;
  timeoutMs?: number;
}

export interface InternalFetchOptions extends ApiRequestOptions {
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
const AUTH_REFRESH_LOCK_NAME = "sagedawn-auth-refresh";
const UUID_RE = /^[0-9a-f]{8}-[0-9a-f]{4}-[1-5][0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i;
const SAFE_CODE_RE = /^[a-z0-9_.:-]{1,64}$/i;
const LESSON_UPLOAD_PATH_RE = /^\/api\/lessons\/[^/]+\/resources$/;

function isPlainObject(value: unknown): value is Record<string, unknown> {
  if (typeof value !== "object" || value === null || Array.isArray(value)) {
    return false;
  }
  const proto = Object.getPrototypeOf(value);
  return proto === Object.prototype || proto === null;
}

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
let lastAuthResponse: AuthTokenResponse | null = null;
let tokenGeneration = 0;

export function getStoredAccessToken(): string | null {
  return inMemoryAccessToken;
}

export function getCsrfToken(): string | null {
  return readCookie(CSRF_COOKIE_NAME) || inMemoryCsrfToken;
}

export function setAuthSession(accessToken: string, csrfToken?: string | null): void {
  if (lastAuthResponse && lastAuthResponse.access_token !== accessToken) {
    lastAuthResponse = null;
  }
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
  lastAuthResponse = null;
  tokenGeneration += 1;
  purgeLegacyTokenStorage();
}

let authChannel: BroadcastChannel | null = null;
const authBroadcastListeners = new Set<(event: AuthBroadcastEvent) => void>();

function notifyAuthBroadcastListeners(event: AuthBroadcastEvent): void {
  authBroadcastListeners.forEach((listener) => {
    try {
      listener(event);
    } catch {
      // Isolate listener errors so one throwing subscriber cannot block others
    }
  });
}

function ensureAuthChannel(): BroadcastChannel | null {
  if (authChannel) return authChannel;
  if (typeof BroadcastChannel === "undefined") return null;
  try {
    const ch = new BroadcastChannel(AUTH_BROADCAST_CHANNEL_NAME);
    ch.onmessage = (ev: MessageEvent) => {
      if (!isPlainObject(ev?.data)) return;
      const data = ev.data as Partial<AuthBroadcastMessage>;
      if (data.type === "auth_updated") {
        if (typeof data.accessToken !== "string") return;
        const trimmedToken = data.accessToken.trim();
        if (!trimmedToken) return;
        if (
          data.csrfToken !== undefined &&
          data.csrfToken !== null &&
          typeof data.csrfToken !== "string"
        ) {
          return;
        }
        if (data.user !== undefined && data.user !== null && !isPlainObject(data.user)) {
          return;
        }
        const validatedUser = data.user ? (data.user as unknown as UserOut) : null;
        setAuthSession(trimmedToken, data.csrfToken);
        lastAuthResponse = validatedUser
          ? {
              access_token: trimmedToken,
              token_type: "bearer",
              expires_in: 900,
              csrf_token: data.csrfToken ?? null,
              user: validatedUser,
            }
          : null;
        notifyAuthBroadcastListeners({
          type: "auth_updated",
          user: validatedUser,
        });
      } else if (data.type === "logout") {
        clearAuthTokens();
        notifyAuthBroadcastListeners({ type: "logout" });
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

export function broadcastAuthSession(res: AuthTokenResponse): void {
  postAuthBroadcast({
    type: "auth_updated",
    accessToken: res.access_token,
    csrfToken: res.csrf_token ?? null,
    user: res.user ?? null,
  });
}

export function broadcastLogout(): void {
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
    const preWaitGeneration = tokenGeneration;
    const hadSession = Boolean(inMemoryAccessToken);
    inflightRefresh = (async (): Promise<RefreshOutcome> => {
      const executeRefreshInsideLock = async (): Promise<RefreshOutcome> => {
        if (tokenGeneration > preWaitGeneration && inMemoryAccessToken) {
          if (lastAuthResponse && lastAuthResponse.access_token === inMemoryAccessToken) {
            return { status: "ok", data: lastAuthResponse };
          }
          return {
            status: "ok",
            data: {
              access_token: inMemoryAccessToken,
              token_type: "bearer",
              expires_in: 900,
              csrf_token: inMemoryCsrfToken,
              // AuthContext checks outcome.data?.user and calls refreshUser() when broadcast omits user.
              user: undefined as unknown as UserOut,
            },
          };
        }

        const genBeforeFetch = tokenGeneration;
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
              if (tokenGeneration === genBeforeFetch) {
                clearAuthTokens();
                if (hadSession) {
                  onUnauthorizedHandler?.(apiErr);
                }
              }
              return { status: "unauthorized", data: null, error: apiErr };
            }
            if (res.status === 403 && apiErr.code === "account_banned") {
              if (tokenGeneration === genBeforeFetch) {
                clearAuthTokens();
                if (hadSession) {
                  broadcastLogout();
                  onUnauthorizedHandler?.(apiErr);
                }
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
          lastAuthResponse = data;
          broadcastAuthSession(data);
          return { status: "ok", data };
        } catch (err) {
          const apiErr = classifyFetchError(err, tc.didTimeout(), tc.didCallerAbort());
          return { status: "transient_error", data: null, error: apiErr };
        } finally {
          tc.cleanup();
        }
      };

      const runWithCrossTabLock = async (): Promise<RefreshOutcome> => {
        const locks = typeof navigator !== "undefined" ? navigator.locks : undefined;
        if (locks && typeof locks.request === "function") {
          let enteredCallback = false;
          try {
            return await locks.request(AUTH_REFRESH_LOCK_NAME, async () => {
              enteredCallback = true;
              return executeRefreshInsideLock();
            });
          } catch (err) {
            if (enteredCallback) {
              throw err;
            }
            // Fall back to in-tab single-flight mutex if Web Locks is unavailable/blocked
            return executeRefreshInsideLock();
          }
        }
        return executeRefreshInsideLock();
      };

      try {
        return await runWithCrossTabLock();
      } finally {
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
  let activeTokenGeneration = usedTokenGeneration;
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
      activeTokenGeneration = tokenGeneration;
      result = await executeOnce(inMemoryAccessToken, true);
    } else if (
      tokenGeneration === usedTokenGeneration &&
      Boolean(getStoredAccessToken() || getCsrfToken())
    ) {
      const outcome = await performTokenRefreshDetailed();
      if (callerSignal?.aborted) {
        throw createAbortError();
      }
      if (outcome.status === "ok" && outcome.data?.access_token) {
        activeTokenGeneration = tokenGeneration;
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
      if (tokenGeneration === activeTokenGeneration) {
        clearAuthTokens();
        if (hadSessionAtStart) {
          broadcastLogout();
          onUnauthorizedHandler?.(result.error);
        }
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
