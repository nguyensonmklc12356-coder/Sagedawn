import type {
  AuthConfigOut,
  AuthTokenResponse,
  ClaimGuestDataOut,
  DashboardOut,
  DevLoginPayload,
  LeaderboardOut,
  UserOut,
  UserUpdatePayload,
} from "../types";
import {
  API_BASE,
  ApiError,
  ApiRequestOptions,
  CONFIGURED_API_BASE,
  UPLOAD_TIMEOUT_MS,
  apiFetch,
  broadcastAuthSession,
  broadcastLogout,
  clearAuthTokens,
  getClientSessionId,
  setAuthSession,
} from "./http";
import { safeHref } from "../utils/safeUrl";

// ---------------------------------------------------------------------------
// Auth & User Profile Endpoints (SPEC.md §2.3)
// ---------------------------------------------------------------------------

export function getGoogleLoginUrl(serverLoginUrl?: string | null): string {
  if (serverLoginUrl) {
    const safe = safeHref(serverLoginUrl);
    if (safe) {
      try {
        const parsed = new URL(safe, "https://sagedawn.local");
        if (parsed.pathname === "/api/auth/google/login") {
          return safe;
        }
      } catch {
        // fallback below
      }
    }
  }
  return `${CONFIGURED_API_BASE || API_BASE}/api/auth/google/login`;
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

export async function fetchLeaderboard(
  params?: {
    grade?: 10 | 11 | 12 | "all";
    sort_by?: "xp" | "streak";
    limit?: number;
  },
  options?: ApiRequestOptions
): Promise<LeaderboardOut> {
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
  return apiFetch<LeaderboardOut>(`/api/users/leaderboard${suffix}`, undefined, options);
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
