import React, { createContext, useCallback, useContext, useEffect, useRef, useState } from "react";
import {
  ApiError,
  clearAuthTokens,
  devLogin,
  exchangeOAuthCode,
  fetchAuthConfig,
  fetchMe,
  getGoogleLoginUrl,
  getStoredAccessToken,
  invalidateLessonCache,
  loginWithGoogleIdToken as loginWithGoogleIdTokenApi,
  logoutAuth,
  refreshSessionDetailed,
  setOnUnauthorizedHandler,
  skipOnboarding as skipOnboardingApi,
  subscribeAuthBroadcast,
  updateMe,
  uploadProfileMedia as uploadProfileMediaApi,
} from "../api/client";
import {
  AuthConfigOut,
  AuthTokenResponse,
  DevLoginPayload,
  UserOut,
  UserUpdatePayload,
} from "../types";
import { clearApiRuntimeCache } from "../utils/safeRoute";

export { clearApiRuntimeCache };

interface AuthContextValue {
  user: UserOut | null;
  authConfig: AuthConfigOut;
  loading: boolean;
  authError: string | null;
  isSessionUnavailable: boolean;
  sessionVersion: number;
  clearAuthError: () => void;
  retrySession: () => Promise<void>;
  loginWithGoogle: () => void;
  loginWithGoogleIdToken: (idToken: string) => Promise<UserOut>;
  loginDev: (payload?: DevLoginPayload) => Promise<UserOut>;
  updateProfile: (payload: UserUpdatePayload) => Promise<UserOut>;
  uploadProfileMedia: (kind: "avatar" | "banner", file: File) => Promise<UserOut>;
  skipOnboarding: () => Promise<UserOut>;
  logout: () => Promise<void>;
  refreshUser: () => Promise<void>;
}

const AuthContext = createContext<AuthContextValue | null>(null);

let inflightOAuthExchange: Promise<AuthTokenResponse> | null = null;
let inflightOAuthCode: string | null = null;

function consumeOAuthCodeFromHash(): string | null {
  const rawHash = window.location.hash || "";
  if (!rawHash || !rawHash.includes("oauth_code=")) return null;
  const hashParams = new URLSearchParams(rawHash.startsWith("#") ? rawHash.slice(1) : rawHash);
  const code = hashParams.get("oauth_code");
  if (!code) return null;
  window.history.replaceState(null, "", window.location.pathname + window.location.search);
  return code;
}

export const AuthProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [user, setUser] = useState<UserOut | null>(null);
  const [authConfig, setAuthConfig] = useState<AuthConfigOut>({
    google_enabled: false,
    dev_login_enabled: false,
  });
  const [loading, setLoading] = useState(true);
  const [authError, setAuthError] = useState<string | null>(null);
  const [isSessionUnavailable, setIsSessionUnavailable] = useState(false);
  const [sessionVersion, setSessionVersion] = useState(0);
  const authConfigLoadedRef = useRef(false);
  const prevUserIdRef = useRef<string | null>(null);

  useEffect(() => {
    const nextUserId = user?.id ?? null;
    if (prevUserIdRef.current !== null && prevUserIdRef.current !== nextUserId) {
      void clearApiRuntimeCache();
    }
    prevUserIdRef.current = nextUserId;
  }, [user?.id]);

  const clearAuthError = useCallback(() => setAuthError(null), []);
  const bumpSessionVersion = useCallback(() => {
    setSessionVersion((v) => v + 1);
  }, []);

  const loadAuthConfig = useCallback(async () => {
    try {
      const cfg = await fetchAuthConfig();
      authConfigLoadedRef.current = true;
      setAuthConfig({
        google_enabled: Boolean(cfg.google_enabled),
        dev_login_enabled: Boolean(import.meta.env.DEV && cfg.dev_login_enabled),
      });
    } catch {
      // keep fail-closed defaults if backend is offline
    }
  }, []);

  const refreshUser = useCallback(async () => {
    if (!getStoredAccessToken()) {
      const outcome = await refreshSessionDetailed();
      if (outcome.status === "ok" && outcome.data?.user) {
        setUser(outcome.data.user);
        setIsSessionUnavailable(false);
        setAuthError(null);
      } else if (outcome.status === "unauthorized") {
        setUser(null);
        setIsSessionUnavailable(false);
      } else if (outcome.status === "banned") {
        setUser(null);
        setIsSessionUnavailable(false);
        setAuthError(
          outcome.error?.message || "Tài khoản đã bị khóa bởi quản trị viên."
        );
      } else {
        // Transient error (429 / 5xx / timeout / network / generic 403): preserve UI state & user
        setIsSessionUnavailable(true);
        setAuthError(
          outcome.error?.message ||
            "Tạm thời không thể kết nối đến máy chủ xác thực."
        );
      }
      return;
    }

    try {
      const me = await fetchMe();
      setUser(me);
      setIsSessionUnavailable(false);
      setAuthError(null);
    } catch (err) {
      if (err instanceof ApiError) {
        if (err.status === 403 && err.code === "account_banned") {
          clearAuthTokens();
          setUser(null);
          setIsSessionUnavailable(false);
          setAuthError(err.message);
          return;
        }
        if (err.status === 401) {
          clearAuthTokens();
          setUser(null);
          setIsSessionUnavailable(false);
          return;
        }
        // Preserve existing user & in-memory token on 429, 5xx, timeout, network, or generic 403
        setIsSessionUnavailable(true);
        setAuthError(err.message);
        return;
      }
      setIsSessionUnavailable(true);
      setAuthError(
        err instanceof Error
          ? err.message
          : "Tạm thời không thể đồng bộ phiên đăng nhập."
      );
    }
  }, []);

  const retrySession = useCallback(async () => {
    setAuthError(null);
    if (!authConfigLoadedRef.current) {
      void loadAuthConfig();
    }
    await refreshUser();
  }, [loadAuthConfig, refreshUser]);

  useEffect(() => {
    setOnUnauthorizedHandler((error) => {
      setUser(null);
      setIsSessionUnavailable(false);
      if (error && error.status === 403 && error.code === "account_banned") {
        setAuthError(error.message);
      }
      invalidateLessonCache();
      void clearApiRuntimeCache();
      bumpSessionVersion();
    });
    return () => setOnUnauthorizedHandler(null);
  }, [bumpSessionVersion]);

  useEffect(() => {
    const unsubscribe = subscribeAuthBroadcast((event) => {
      if (event.type === "logout") {
        setUser(null);
        setIsSessionUnavailable(false);
        setAuthError(null);
        invalidateLessonCache();
        void clearApiRuntimeCache();
        bumpSessionVersion();
      } else if (event.type === "auth_updated") {
        setIsSessionUnavailable(false);
        setAuthError(null);
        if (event.user) {
          setUser(event.user);
          invalidateLessonCache();
          void clearApiRuntimeCache();
          bumpSessionVersion();
        } else {
          void refreshUser();
        }
      }
    });
    return unsubscribe;
  }, [bumpSessionVersion, refreshUser]);

  useEffect(() => {
    let active = true;
    const bootstrap = async () => {
      setLoading(true);
      try {
        // 1. Load backend auth config (fail-closed for dev login)
        void fetchAuthConfig()
          .then((cfg) => {
            authConfigLoadedRef.current = true;
            if (active) {
              setAuthConfig({
                google_enabled: Boolean(cfg.google_enabled),
                dev_login_enabled: Boolean(import.meta.env.DEV && cfg.dev_login_enabled),
              });
            }
          })
          .catch(() => {
            // keep fail-closed defaults if backend is offline
          });

        // 2. Check for OAuth redirect exchange code in URL fragment (#oauth_code=...)
        const hashCode = consumeOAuthCodeFromHash();
        if (hashCode && hashCode !== inflightOAuthCode) {
          inflightOAuthCode = hashCode;
          inflightOAuthExchange = exchangeOAuthCode(hashCode);
        }

        if (inflightOAuthExchange) {
          const pendingExchange = inflightOAuthExchange;
          try {
            const tokenRes = await pendingExchange;
            if (!active) return;
            setUser(tokenRes.user);
            setIsSessionUnavailable(false);
            setAuthError(null);
            invalidateLessonCache();
            void clearApiRuntimeCache();
            bumpSessionVersion();
            return;
          } catch (err) {
            if (!active) return;
            if (err instanceof ApiError && (err.isNetworkError || err.isTimeout || err.status >= 500 || err.status === 429)) {
              setIsSessionUnavailable(true);
            }
            setAuthError(err instanceof Error ? err.message : "Đăng nhập Google thất bại");
          } finally {
            if (inflightOAuthExchange === pendingExchange) {
              inflightOAuthExchange = null;
            }
          }
        }

        // 3. Reuse token if cross-tab sync already populated memory, else hydrate from HttpOnly refresh cookie
        if (getStoredAccessToken()) {
          try {
            const me = await fetchMe();
            if (!active) return;
            setUser(me);
            setIsSessionUnavailable(false);
            return;
          } catch (err) {
            if (!active) return;
            if (err instanceof ApiError && err.status !== 401 && !(err.status === 403 && err.code === "account_banned")) {
              setIsSessionUnavailable(true);
              setAuthError(err.message);
              return;
            }
            clearAuthTokens();
            setUser(null);
            setIsSessionUnavailable(false);
            if (err instanceof ApiError && err.status === 403 && err.code === "account_banned") {
              setAuthError(err.message);
            }
            return;
          }
        }

        const outcome = await refreshSessionDetailed();
        if (!active) return;
        if (outcome.status === "ok" && outcome.data?.user) {
          setUser(outcome.data.user);
          setIsSessionUnavailable(false);
        } else if (outcome.status === "banned") {
          setUser(null);
          setIsSessionUnavailable(false);
          setAuthError(
            outcome.error?.message || "Tài khoản đã bị khóa bởi quản trị viên."
          );
        } else if (outcome.status === "transient_error") {
          setIsSessionUnavailable(true);
        }
      } finally {
        if (active) setLoading(false);
      }
    };

    void bootstrap();
    return () => {
      active = false;
    };
  }, [bumpSessionVersion]);

  const loginWithGoogle = useCallback(() => {
    setAuthError(null);
    window.location.href = getGoogleLoginUrl(authConfig.google_login_url);
  }, [authConfig.google_login_url]);

  const loginWithGoogleIdToken = useCallback(
    async (idToken: string): Promise<UserOut> => {
      setAuthError(null);
      // Backend POST /api/auth/google/token already claims guest data for X-Client-Session
      const res = await loginWithGoogleIdTokenApi(idToken);
      setUser(res.user);
      setIsSessionUnavailable(false);
      invalidateLessonCache();
      void clearApiRuntimeCache();
      bumpSessionVersion();
      return res.user;
    },
    [bumpSessionVersion]
  );

  const loginDev = useCallback(
    async (payload?: DevLoginPayload): Promise<UserOut> => {
      if (!import.meta.env.DEV) {
        throw new Error("Chức năng đăng nhập thử chỉ khả dụng trong môi trường phát triển.");
      }
      setAuthError(null);
      // Backend POST /api/auth/dev-login already claims guest data for X-Client-Session
      const res = await devLogin(payload);
      setUser(res.user);
      setIsSessionUnavailable(false);
      invalidateLessonCache();
      void clearApiRuntimeCache();
      bumpSessionVersion();
      return res.user;
    },
    [bumpSessionVersion]
  );

  const updateProfile = useCallback(
    async (payload: UserUpdatePayload): Promise<UserOut> => {
      setAuthError(null);
      const updated = await updateMe(payload);
      setUser(updated);
      setIsSessionUnavailable(false);
      invalidateLessonCache();
      bumpSessionVersion();
      return updated;
    },
    [bumpSessionVersion]
  );

  const uploadProfileMedia = useCallback(
    async (kind: "avatar" | "banner", file: File): Promise<UserOut> => {
      setAuthError(null);
      const updated = await uploadProfileMediaApi(kind, file);
      setUser(updated);
      setIsSessionUnavailable(false);
      bumpSessionVersion();
      return updated;
    },
    [bumpSessionVersion]
  );

  const skipOnboarding = useCallback(async (): Promise<UserOut> => {
    setAuthError(null);
    const updated = await skipOnboardingApi();
    setUser(updated);
    setIsSessionUnavailable(false);
    invalidateLessonCache();
    bumpSessionVersion();
    return updated;
  }, [bumpSessionVersion]);

  const logout = useCallback(async () => {
    setAuthError(null);
    setIsSessionUnavailable(false);
    await logoutAuth();
    setUser(null);
    invalidateLessonCache();
    void clearApiRuntimeCache();
    bumpSessionVersion();
  }, [bumpSessionVersion]);

  return (
    <AuthContext.Provider
      value={{
        user,
        authConfig,
        loading,
        authError,
        isSessionUnavailable,
        sessionVersion,
        clearAuthError,
        retrySession,
        loginWithGoogle,
        loginWithGoogleIdToken,
        loginDev,
        updateProfile,
        uploadProfileMedia,
        skipOnboarding,
        logout,
        refreshUser,
      }}
    >
      {children}
    </AuthContext.Provider>
  );
};

export function useAuth(): AuthContextValue {
  const ctx = useContext(AuthContext);
  if (!ctx) {
    throw new Error("useAuth must be used inside AuthProvider");
  }
  return ctx;
}
