import React from "react";
import { act, render, screen, waitFor } from "@testing-library/react";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { jsonResponse, makeAuthResponse, makeUser } from "../test/fixtures";

async function loadAuthModules() {
  vi.resetModules();
  const http = await import("../api/http");
  const authCtx = await import("./AuthContext");
  return { http, ...authCtx };
}

describe("AuthContext reliability and security", () => {
  beforeEach(() => {
    window.history.replaceState(null, "", "/");
    localStorage.clear();
    sessionStorage.clear();
  });

  afterEach(() => {
    vi.unstubAllGlobals();
    vi.unstubAllEnvs();
    window.history.replaceState(null, "", "/");
  });

  it("defaults dev_login_enabled to false and never enables dev login outside DEV mode", async () => {
    vi.stubEnv("DEV", false);
    const fetchMock = vi.fn(async (url: string) => {
      if (url.endsWith("/api/auth/config")) {
        // Even if a misconfigured server advertises dev_login_enabled: true
        return jsonResponse({ google_enabled: true, dev_login_enabled: true });
      }
      if (url.endsWith("/api/auth/refresh")) {
        return jsonResponse({ detail: "no session" }, 401);
      }
      return jsonResponse({}, 404);
    });
    vi.stubGlobal("fetch", fetchMock);

    const { AuthProvider, useAuth } = await loadAuthModules();

    const holder: { loginDev?: () => Promise<unknown> } = {};
    const Probe: React.FC = () => {
      const { authConfig, loading, user, loginDev } = useAuth();
      holder.loginDev = () => loginDev({ email: "admin@example.test", role: "teacher" });
      return (
        <div>
          <span data-testid="loading">{String(loading)}</span>
          <span data-testid="dev-enabled">{String(authConfig.dev_login_enabled)}</span>
          <span data-testid="google-enabled">{String(authConfig.google_enabled)}</span>
          <span data-testid="user">{user?.email ?? "none"}</span>
        </div>
      );
    };

    render(
      <AuthProvider>
        <Probe />
      </AuthProvider>
    );

    // Fail-closed initial value before config resolves
    expect(screen.getByTestId("dev-enabled").textContent).toBe("false");

    await waitFor(() => {
      expect(screen.getByTestId("loading").textContent).toBe("false");
      expect(screen.getByTestId("google-enabled").textContent).toBe("true");
    });

    expect(screen.getByTestId("dev-enabled").textContent).toBe("false");
    expect(screen.getByTestId("user").textContent).toBe("none");

    expect(holder.loginDev).toBeDefined();
    await expect(holder.loginDev!()).rejects.toThrow(/phát triển/i);
  });

  it("preserves user session and access token on HTTP 500 and network errors during refreshUser()", async () => {
    const user = makeUser({ email: "persist@example.test", role: "student" });
    let meMode: "ok" | "500" | "network" | "401" = "ok";

    const fetchMock = vi.fn(async (url: string) => {
      if (url.endsWith("/api/auth/config")) {
        return jsonResponse({ google_enabled: true, dev_login_enabled: false });
      }
      if (url.endsWith("/api/auth/me")) {
        if (meMode === "ok") return jsonResponse(user);
        if (meMode === "500") return jsonResponse({ detail: "boom" }, 500);
        if (meMode === "network") throw new TypeError("Failed to fetch");
        return jsonResponse({ detail: "expired" }, 401);
      }
      if (url.endsWith("/api/auth/refresh")) {
        return jsonResponse({ detail: "expired" }, 401);
      }
      return jsonResponse({}, 404);
    });
    vi.stubGlobal("fetch", fetchMock);

    const { AuthProvider, useAuth, http } = await loadAuthModules();
    http.setAuthSession("valid-token-1", "csrf-1");

    let triggerRefresh!: () => Promise<void>;
    const Probe: React.FC = () => {
      const { user: currentUser, isSessionUnavailable, loading, refreshUser } = useAuth();
      triggerRefresh = refreshUser;
      return (
        <div>
          <span data-testid="loading">{String(loading)}</span>
          <span data-testid="user">{currentUser?.email ?? "none"}</span>
          <span data-testid="unavail">{String(isSessionUnavailable)}</span>
        </div>
      );
    };

    render(
      <AuthProvider>
        <Probe />
      </AuthProvider>
    );

    await waitFor(() => {
      expect(screen.getByTestId("loading").textContent).toBe("false");
      expect(screen.getByTestId("user").textContent).toBe("persist@example.test");
    });

    // Transient HTTP 500 -> keep user and token
    meMode = "500";
    await act(async () => {
      await triggerRefresh();
    });
    expect(screen.getByTestId("user").textContent).toBe("persist@example.test");
    expect(screen.getByTestId("unavail").textContent).toBe("true");
    expect(http.getStoredAccessToken()).toBe("valid-token-1");

    // Transient network error -> keep user and token
    meMode = "network";
    await act(async () => {
      await triggerRefresh();
    });
    expect(screen.getByTestId("user").textContent).toBe("persist@example.test");
    expect(screen.getByTestId("unavail").textContent).toBe("true");
    expect(http.getStoredAccessToken()).toBe("valid-token-1");

    // Genuine 401 (with failed refresh) -> clear session
    meMode = "401";
    await act(async () => {
      await triggerRefresh();
    });
    expect(screen.getByTestId("user").textContent).toBe("none");
    expect(http.getStoredAccessToken()).toBeNull();
  });

  it("exchanges #oauth_code from URL fragment and immediately clears the hash", async () => {
    window.history.replaceState(null, "", "/mon-hoc?tab=1#oauth_code=secret-code-123");
    const oauthUser = makeUser({ email: "google@example.test", role: "student" });

    const fetchMock = vi.fn(async (url: string, init?: RequestInit) => {
      if (url.endsWith("/api/auth/config")) {
        return jsonResponse({ google_enabled: true, dev_login_enabled: false });
      }
      if (url.endsWith("/api/auth/oauth-exchange")) {
        expect(init?.body).toBe(JSON.stringify({ code: "secret-code-123" }));
        return jsonResponse(
          makeAuthResponse({ access_token: "oauth-token", user: oauthUser })
        );
      }
      return jsonResponse({}, 404);
    });
    vi.stubGlobal("fetch", fetchMock);

    const { AuthProvider, useAuth } = await loadAuthModules();
    const Probe: React.FC = () => {
      const { user, loading } = useAuth();
      return (
        <div>
          <span data-testid="loading">{String(loading)}</span>
          <span data-testid="user">{user?.email ?? "none"}</span>
          <span data-testid="role">{user?.role ?? "none"}</span>
        </div>
      );
    };

    render(
      <AuthProvider>
        <Probe />
      </AuthProvider>
    );

    await waitFor(() => {
      expect(screen.getByTestId("loading").textContent).toBe("false");
      expect(screen.getByTestId("user").textContent).toBe("google@example.test");
    });

    expect(window.location.hash).toBe("");
    expect(window.location.pathname + window.location.search).toBe("/mon-hoc?tab=1");
    expect(screen.getByTestId("role").textContent).toBe("student");
  });

  it("keeps dev_login_enabled false when /api/auth/config fails offline", async () => {
    const fetchMock = vi.fn(async () => {
      throw new TypeError("offline");
    });
    vi.stubGlobal("fetch", fetchMock);

    const { AuthProvider, useAuth } = await loadAuthModules();
    const Probe: React.FC = () => {
      const { authConfig, loading } = useAuth();
      return (
        <div>
          <span data-testid="loading">{String(loading)}</span>
          <span data-testid="dev-enabled">{String(authConfig.dev_login_enabled)}</span>
        </div>
      );
    };

    render(
      <AuthProvider>
        <Probe />
      </AuthProvider>
    );

    await waitFor(() => {
      expect(screen.getByTestId("loading").textContent).toBe("false");
    });
    expect(screen.getByTestId("dev-enabled").textContent).toBe("false");
  });
});
