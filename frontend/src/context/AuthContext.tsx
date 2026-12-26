import React, { createContext, useCallback, useContext, useEffect, useState } from "react";
import {
  claimGuestData,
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
  refreshSession,
  setOnUnauthorizedHandler,
  skipOnboarding as skipOnboardingApi,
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

interface AuthContextValue {
  user: UserOut | null;
  authConfig: AuthConfigOut;
  loading: boolean;
  authError: string | null;
  sessionVersion: number;
  clearAuthError: () => void;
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
  const [sessionVersion, setSessionVersion] = useState(0);

  const clearAuthError = useCallback(() => setAuthError(null), []);
  const bumpSessionVersion = useCallback(() => {
    setSessionVersion((v) => v + 1);
  }, []);

  const refreshUser = useCallback(async () => {
    if (!getStoredAccessToken()) {
      const refreshed = await refreshSession();
      if (refreshed?.user) {
        setUser(refreshed.user);
      } else {
        setUser(null);
      }
      return;
    }
    try {
      const me = await fetchMe();
      setUser(me);
    } catch (err) {
      const status = (err as { status?: number } | null)?.status;
      if (status === 401) {
        clearAuthTokens();
        setUser(null);
      }
    }
  }, []);

  useEffect(() => {
    setOnUnauthorizedHandler(() => {
      setUser(null);
      invalidateLessonCache();
      bumpSessionVersion();
    });
    return () => setOnUnauthorizedHandler(null);
  }, [bumpSessionVersion]);

  useEffect(() => {
    let active = true;
    const bootstrap = async () => {
      setLoading(true);
      try {
        // 1. Load backend auth config (fail-closed for dev login)
        fetchAuthConfig()
          .then((cfg) => {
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
            await claimGuestData().catch(() => {});
            if (!active) return;
            invalidateLessonCache();
            bumpSessionVersion();
            return;
          } catch (err) {
            if (!active) return;
            setAuthError(err instanceof Error ? err.message : "Đăng nhập Google thất bại");
          } finally {
            if (inflightOAuthExchange === pendingExchange) {
              inflightOAuthExchange = null;
            }
          }
        }

        // 3. Silently hydrate session from HttpOnly refresh cookie
        const refreshed = await refreshSession();
        if (active && refreshed?.user) {
          setUser(refreshed.user);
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
    window.location.href = getGoogleLoginUrl();
  }, []);

  const loginWithGoogleIdToken = useCallback(
    async (idToken: string): Promise<UserOut> => {
      setAuthError(null);
      const res = await loginWithGoogleIdTokenApi(idToken);
      setUser(res.user);
      await claimGuestData().catch(() => {});
      invalidateLessonCache();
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
      const res = await devLogin(payload);
      setUser(res.user);
      await claimGuestData().catch(() => {});
      invalidateLessonCache();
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
      bumpSessionVersion();
      return updated;
    },
    [bumpSessionVersion]
  );

  const skipOnboarding = useCallback(async (): Promise<UserOut> => {
    setAuthError(null);
    const updated = await skipOnboardingApi();
    setUser(updated);
    invalidateLessonCache();
    bumpSessionVersion();
    return updated;
  }, [bumpSessionVersion]);

  const logout = useCallback(async () => {
    setAuthError(null);
    await logoutAuth();
    setUser(null);
    invalidateLessonCache();
    bumpSessionVersion();
  }, [bumpSessionVersion]);

  return (
    <AuthContext.Provider
      value={{
        user,
        authConfig,
        loading,
        authError,
        sessionVersion,
        clearAuthError,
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
