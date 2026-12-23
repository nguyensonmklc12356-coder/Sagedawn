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
  getStoredRefreshToken,
  invalidateLessonCache,
  loginWithGoogleIdToken as loginWithGoogleIdTokenApi,
  logoutAuth,
  setOnUnauthorizedHandler,
  skipOnboarding as skipOnboardingApi,
  updateMe,
  uploadProfileMedia as uploadProfileMediaApi,
} from "../api/client";
import { AuthConfigOut, DevLoginPayload, UserOut, UserUpdatePayload } from "../types";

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

export const AuthProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [user, setUser] = useState<UserOut | null>(null);
  const [authConfig, setAuthConfig] = useState<AuthConfigOut>({
    google_enabled: false,
    dev_login_enabled: true,
  });
  const [loading, setLoading] = useState(true);
  const [authError, setAuthError] = useState<string | null>(null);
  const [sessionVersion, setSessionVersion] = useState(0);

  const clearAuthError = useCallback(() => setAuthError(null), []);
  const bumpSessionVersion = useCallback(() => {
    setSessionVersion((v) => v + 1);
  }, []);

  const refreshUser = useCallback(async () => {
    const hasToken = !!getStoredAccessToken() || !!getStoredRefreshToken();
    if (!hasToken) {
      setUser(null);
      return;
    }
    try {
      const me = await fetchMe();
      setUser(me);
    } catch {
      clearAuthTokens();
      setUser(null);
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
        // 1. Load backend auth config
        fetchAuthConfig()
          .then((cfg) => {
            if (active) setAuthConfig(cfg);
          })
          .catch(() => {
            // keep safe defaults if backend is offline
          });

        // 2. Check for OAuth redirect exchange code in URL (?oauth_code=...)
        const params = new URLSearchParams(window.location.search);
        const oauthCode = params.get("oauth_code");
        if (oauthCode) {
          params.delete("oauth_code");
          const nextSearch = params.toString();
          const cleanUrl = `${window.location.pathname}${nextSearch ? `?${nextSearch}` : ""}${window.location.hash}`;
          window.history.replaceState(null, "", cleanUrl);

          try {
            const tokenRes = await exchangeOAuthCode(oauthCode);
            if (active) setUser(tokenRes.user);
            await claimGuestData().catch(() => {});
            invalidateLessonCache();
            if (active) bumpSessionVersion();
            return;
          } catch (err) {
            if (active) {
              setAuthError(err instanceof Error ? err.message : "Đăng nhập Google thất bại");
            }
          }
        }

        // 3. Hydrate existing JWT session
        if (getStoredAccessToken() || getStoredRefreshToken()) {
          await refreshUser();
        }
      } finally {
        if (active) setLoading(false);
      }
    };

    void bootstrap();
    return () => {
      active = false;
    };
  }, [refreshUser, bumpSessionVersion]);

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
