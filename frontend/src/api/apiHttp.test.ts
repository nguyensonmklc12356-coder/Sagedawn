import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { jsonResponse, makeAuthResponse, makeUser } from "../test/fixtures";

const UUID_V4_RE =
  /^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i;

function clearCookies(): void {
  for (const part of document.cookie.split(";")) {
    const eq = part.indexOf("=");
    const name = (eq === -1 ? part : part.slice(0, eq)).trim();
    if (name) {
      document.cookie = `${name}=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/`;
    }
  }
}

async function loadFreshHttp() {
  vi.resetModules();
  return import("./http");
}

describe("api/http reliability and security", () => {
  beforeEach(() => {
    localStorage.clear();
    sessionStorage.clear();
    clearCookies();
  });

  afterEach(() => {
    vi.useRealTimers();
    vi.unstubAllGlobals();
    clearCookies();
  });

  it("purges legacy localStorage auth tokens on init, setAuthSession, and clearAuthTokens", async () => {
    localStorage.setItem("sagedawn_access_token", "legacy-acc");
    localStorage.setItem("sagedawn_refresh_token", "legacy-ref");
    localStorage.setItem("sagedown_access_token", "old-acc");
    localStorage.setItem("sagedown_refresh_token", "old-ref");

    const http = await loadFreshHttp();

    expect(localStorage.getItem("sagedawn_access_token")).toBeNull();
    expect(localStorage.getItem("sagedawn_refresh_token")).toBeNull();
    expect(localStorage.getItem("sagedown_access_token")).toBeNull();
    expect(localStorage.getItem("sagedown_refresh_token")).toBeNull();

    http.setAuthSession("in-mem-token", "csrf-1");
    expect(http.getStoredAccessToken()).toBe("in-mem-token");
    expect(localStorage.getItem("sagedawn_access_token")).toBeNull();
    expect(localStorage.getItem("sagedawn_refresh_token")).toBeNull();

    localStorage.setItem("sagedawn_refresh_token", "reinjected");
    http.clearAuthTokens();
    expect(http.getStoredAccessToken()).toBeNull();
    expect(localStorage.getItem("sagedawn_refresh_token")).toBeNull();
  });

  it("generates a valid UUID v4 X-Client-Session without using Math.random()", async () => {
    const mathRandomSpy = vi.spyOn(Math, "random");
    const http = await loadFreshHttp();

    const cid = http.getClientSessionId();
    expect(cid).toMatch(UUID_V4_RE);
    expect(mathRandomSpy).not.toHaveBeenCalled();
    expect(localStorage.getItem("sagedawn_client_session")).toBe(cid);
  });

  it("sends credentials: include, X-Requested-With, X-CSRF-Token, and Authorization headers", async () => {
    const fetchMock = vi.fn().mockResolvedValue(jsonResponse({ ok: true }));
    vi.stubGlobal("fetch", fetchMock);

    document.cookie = "sd_csrf=cookie-csrf-xyz; path=/";
    const http = await loadFreshHttp();
    http.setAuthSession("bearer-abc");

    await http.apiFetch("/api/test-mutate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ a: 1 }),
    });

    expect(fetchMock).toHaveBeenCalledTimes(1);
    const [, init] = fetchMock.mock.calls[0] as [string, RequestInit];
    const headers = new Headers(init.headers);
    expect(init.credentials).toBe("include");
    expect(headers.get("X-Requested-With")).toBe("sagedawn");
    expect(headers.get("X-CSRF-Token")).toBe("cookie-csrf-xyz");
    expect(headers.get("Authorization")).toBe("Bearer bearer-abc");
    expect(headers.get("X-Client-Session")).toMatch(UUID_V4_RE);
  });

  it("normalizes ApiError for string, FastAPI 422 array, HTML, traceback, plain text, 429, and 5xx", async () => {
    const http = await loadFreshHttp();

    // String detail
    vi.stubGlobal(
      "fetch",
      vi.fn().mockResolvedValueOnce(jsonResponse({ detail: "Không tìm thấy bài học." }, 404))
    );
    await expect(http.apiFetch("/api/missing")).rejects.toMatchObject({
      status: 404,
      message: "Không tìm thấy bài học.",
    });

    // FastAPI 422 validation array
    vi.stubGlobal(
      "fetch",
      vi.fn().mockResolvedValueOnce(
        jsonResponse(
          {
            detail: [
              { loc: ["body", "email"], msg: "field required" },
              { loc: ["body", "grade"], msg: "Value error, must be 10..12" },
            ],
          },
          422
        )
      )
    );
    await expect(http.apiFetch("/api/validate")).rejects.toMatchObject({
      status: 422,
      code: "validation_error",
      fieldErrors: {
        email: "field required",
        grade: "must be 10..12",
      },
    });

    // HTML error page (must not expose raw HTML)
    vi.stubGlobal(
      "fetch",
      vi.fn().mockResolvedValueOnce(
        new Response("<!doctype html><html><body>Internal Secret</body></html>", {
          status: 500,
          headers: { "x-request-id": "req-500" },
        })
      )
    );
    try {
      await http.apiFetch("/api/html-err");
      expect.unreachable("should throw");
    } catch (err) {
      expect(err).toBeInstanceOf(http.ApiError);
      const apiErr = err as InstanceType<typeof http.ApiError>;
      expect(apiErr.status).toBe(500);
      expect(apiErr.message).not.toMatch(/<html|Internal Secret/i);
      expect(apiErr.requestId).toBe("req-500");
    }

    // Python traceback in JSON detail (must be suppressed)
    vi.stubGlobal(
      "fetch",
      vi.fn().mockResolvedValueOnce(
        jsonResponse(
          { detail: "Traceback (most recent call last):\n  File 'secret.py'" },
          400
        )
      )
    );
    try {
      await http.apiFetch("/api/tb");
      expect.unreachable("should throw");
    } catch (err) {
      expect((err as Error).message).not.toMatch(/traceback|secret\.py/i);
    }

    // Plain text 400
    vi.stubGlobal(
      "fetch",
      vi.fn().mockResolvedValueOnce(new Response("Bad Gateway Text", { status: 400 }))
    );
    await expect(http.apiFetch("/api/plain")).rejects.toMatchObject({
      status: 400,
      message: "Yêu cầu không hợp lệ (HTTP 400).",
    });

    // 429 with Retry-After
    vi.stubGlobal(
      "fetch",
      vi.fn().mockResolvedValueOnce(
        jsonResponse({ detail: "Too many requests" }, 429, { "Retry-After": "12" })
      )
    );
    await expect(http.apiFetch("/api/limited")).rejects.toMatchObject({
      status: 429,
      code: "rate_limited",
      retryAfterMs: 12_000,
      isRetryable: true,
    });
  });

  it("handles 204 No Content and empty 200 responses without JSON parse error", async () => {
    const fetchMock = vi
      .fn()
      .mockResolvedValueOnce(new Response(null, { status: 204 }))
      .mockResolvedValueOnce(new Response("", { status: 200 }))
      .mockResolvedValueOnce(
        new Response("", { status: 200, headers: { "content-length": "0" } })
      );
    vi.stubGlobal("fetch", fetchMock);

    const http = await loadFreshHttp();
    await expect(http.apiFetch("/api/del", { method: "DELETE" })).resolves.toBeUndefined();
    await expect(http.apiFetch("/api/empty1")).resolves.toBeUndefined();
    await expect(http.apiFetch("/api/empty2")).resolves.toBeUndefined();
  });

  it("aborts on default timeout and honors caller AbortSignal", async () => {
    vi.useFakeTimers();
    const fetchMock = vi.fn(
      (_url: string, init?: RequestInit) =>
        new Promise<Response>((_resolve, reject) => {
          init?.signal?.addEventListener("abort", () => {
            reject(new DOMException("Aborted", "AbortError"));
          });
        })
    );
    vi.stubGlobal("fetch", fetchMock);

    const http = await loadFreshHttp();

    // Default timeout
    const timeoutPromise = http.apiFetch("/api/slow");
    const assertion = expect(timeoutPromise).rejects.toMatchObject({
      code: "timeout",
      isTimeout: true,
      isRetryable: true,
    });
    await vi.advanceTimersByTimeAsync(http.DEFAULT_TIMEOUT_MS + 50);
    await assertion;

    // Caller AbortSignal
    const controller = new AbortController();
    const abortPromise = http.apiFetch("/api/cancel", undefined, {
      signal: controller.signal,
    });
    controller.abort();
    await expect(abortPromise).rejects.toMatchObject({
      name: "AbortError",
      code: "aborted",
      isAborted: true,
    });
  });

  it("deduplicates concurrent 401 refreshes via single-flight mutex and retries requests", async () => {
    let refreshCount = 0;
    const fetchMock = vi.fn(async (url: string, init?: RequestInit) => {
      const headers = new Headers(init?.headers);
      if (url.endsWith("/api/auth/refresh")) {
        refreshCount += 1;
        await new Promise((r) => setTimeout(r, 20));
        return jsonResponse(
          makeAuthResponse({ access_token: "fresh-token", csrf_token: "fresh-csrf" })
        );
      }
      if (headers.get("Authorization") === "Bearer fresh-token") {
        return jsonResponse({ url, ok: true });
      }
      return jsonResponse({ detail: "expired" }, 401);
    });
    vi.stubGlobal("fetch", fetchMock);

    const http = await loadFreshHttp();
    http.setAuthSession("stale-token", "old-csrf");

    const results = await Promise.all([
      http.apiFetch<{ ok: boolean }>("/api/a"),
      http.apiFetch<{ ok: boolean }>("/api/b"),
      http.apiFetch<{ ok: boolean }>("/api/c"),
    ]);

    expect(refreshCount).toBe(1);
    expect(results.every((r) => r.ok)).toBe(true);
    expect(http.getStoredAccessToken()).toBe("fresh-token");
  });

  it("does not enter an infinite refresh loop when retried call still returns 401", async () => {
    let refreshCount = 0;
    const fetchMock = vi.fn(async (url: string) => {
      if (url.endsWith("/api/auth/refresh")) {
        refreshCount += 1;
        return jsonResponse(makeAuthResponse({ access_token: "still-bad" }));
      }
      return jsonResponse({ detail: "unauthorized" }, 401);
    });
    vi.stubGlobal("fetch", fetchMock);

    const http = await loadFreshHttp();
    http.setAuthSession("old-token");

    await expect(http.apiFetch("/api/protected")).rejects.toMatchObject({ status: 401 });
    expect(refreshCount).toBe(1);
  });

  it("preserves in-memory access token on 403, 429, 5xx, and network errors", async () => {
    const http = await loadFreshHttp();
    http.setAuthSession("keep-me");
    const onUnauth = vi.fn();
    http.setOnUnauthorizedHandler(onUnauth);

    const fetchMock = vi
      .fn()
      .mockResolvedValueOnce(jsonResponse({ detail: "forbidden" }, 403))
      .mockResolvedValueOnce(jsonResponse({ detail: "rate limit" }, 429))
      .mockResolvedValueOnce(jsonResponse({ detail: "server boom" }, 500))
      .mockRejectedValueOnce(new TypeError("Failed to fetch"));
    vi.stubGlobal("fetch", fetchMock);

    await expect(http.apiFetch("/api/1")).rejects.toMatchObject({ status: 403 });
    await expect(http.apiFetch("/api/2")).rejects.toMatchObject({ status: 429 });
    await expect(http.apiFetch("/api/3")).rejects.toMatchObject({ status: 500 });
    await expect(http.apiFetch("/api/4")).rejects.toMatchObject({
      code: "network_error",
      isNetworkError: true,
    });

    expect(http.getStoredAccessToken()).toBe("keep-me");
    expect(onUnauth).not.toHaveBeenCalled();
  });

  it("clears session on 401 refresh failure and on 403 account_banned", async () => {
    const http = await loadFreshHttp();
    const onUnauth = vi.fn();
    http.setOnUnauthorizedHandler(onUnauth);

    // 401 -> refresh 401 clears session
    http.setAuthSession("tok-1");
    vi.stubGlobal(
      "fetch",
      vi.fn(async (url: string) => {
        if (url.endsWith("/api/auth/refresh")) {
          return jsonResponse({ detail: "revoked" }, 401);
        }
        return jsonResponse({ detail: "expired" }, 401);
      })
    );
    await expect(http.apiFetch("/api/auth/me")).rejects.toMatchObject({ status: 401 });
    expect(http.getStoredAccessToken()).toBeNull();
    expect(onUnauth).toHaveBeenCalledTimes(1);

    // 403 account_banned clears session
    http.setAuthSession("tok-2");
    vi.stubGlobal(
      "fetch",
      vi.fn().mockResolvedValueOnce(
        jsonResponse({ detail: "Bị khóa", code: "account_banned" }, 403)
      )
    );
    await expect(http.apiFetch("/api/lessons")).rejects.toMatchObject({
      status: 403,
      code: "account_banned",
    });
    expect(http.getStoredAccessToken()).toBeNull();
    expect(onUnauth).toHaveBeenCalledTimes(2);

    // Confirm user fixture helper stays valid/unused lint clean
    expect(makeUser().role).toBe("student");
  });

  it("rejects malformed BroadcastChannel payloads and isolates throwing listeners", async () => {
    class FakeBroadcastChannel {
      static instances: FakeBroadcastChannel[] = [];
      onmessage: ((ev: MessageEvent) => void) | null = null;
      constructor(public name: string) {
        FakeBroadcastChannel.instances.push(this);
      }
      postMessage(): void {}
      close(): void {}
      static emit(data: unknown): void {
        for (const inst of FakeBroadcastChannel.instances) {
          inst.onmessage?.({ data } as MessageEvent);
        }
      }
    }

    vi.stubGlobal("BroadcastChannel", FakeBroadcastChannel);
    const http = await loadFreshHttp();
    http.setAuthSession("legit-tok", "legit-csrf");

    const received: unknown[] = [];
    http.subscribeAuthBroadcast(() => {
      throw new Error("listener exploded");
    });
    http.subscribeAuthBroadcast((event) => {
      received.push(event);
    });

    // Malformed payloads must be completely ignored
    FakeBroadcastChannel.emit(null);
    FakeBroadcastChannel.emit("bad-string");
    FakeBroadcastChannel.emit([]);
    FakeBroadcastChannel.emit({ type: "auth_updated", accessToken: "   ", csrfToken: "c" });
    FakeBroadcastChannel.emit({
      type: "auth_updated",
      accessToken: "new-tok",
      csrfToken: { evil: true },
    });
    FakeBroadcastChannel.emit({
      type: "auth_updated",
      accessToken: "new-tok",
      csrfToken: 123,
    });
    FakeBroadcastChannel.emit({
      type: "auth_updated",
      accessToken: "new-tok",
      csrfToken: "c",
      user: ["not-a-user"],
    });

    expect(http.getStoredAccessToken()).toBe("legit-tok");
    expect(http.getCsrfToken()).toBe("legit-csrf");
    expect(received).toHaveLength(0);

    // Valid payload updates token and reaches second listener even though first listener throws
    const validUser = makeUser({ id: "u-bcast" });
    expect(() => {
      FakeBroadcastChannel.emit({
        type: "auth_updated",
        accessToken: "  fresh-tok  ",
        csrfToken: "fresh-csrf",
        user: validUser,
      });
    }).not.toThrow();

    expect(http.getStoredAccessToken()).toBe("fresh-tok");
    expect(http.getCsrfToken()).toBe("fresh-csrf");
    expect(received).toEqual([{ type: "auth_updated", user: validUser }]);
  });

  it("throws aborted instead of server_error when caller aborts during a 500 refresh", async () => {
    const controller = new AbortController();
    const fetchMock = vi.fn(async (url: string) => {
      if (url.endsWith("/api/auth/refresh")) {
        controller.abort();
        return jsonResponse({ detail: "boom" }, 500);
      }
      return jsonResponse({ detail: "expired" }, 401);
    });
    vi.stubGlobal("fetch", fetchMock);

    const http = await loadFreshHttp();
    http.setAuthSession("tok-1", "csrf-1");

    await expect(
      http.apiFetch("/api/data", undefined, { signal: controller.signal })
    ).rejects.toMatchObject({
      code: "aborted",
      isAborted: true,
    });
  });

  it("does not clear a newer session when a stale 403 account_banned arrives after login in another tab", async () => {
    class FakeBroadcastChannel {
      static instances: FakeBroadcastChannel[] = [];
      onmessage: ((ev: MessageEvent) => void) | null = null;
      constructor(public name: string) {
        FakeBroadcastChannel.instances.push(this);
      }
      postMessage(): void {}
      close(): void {}
      static emit(data: unknown): void {
        for (const inst of FakeBroadcastChannel.instances) {
          inst.onmessage?.({ data } as MessageEvent);
        }
      }
    }

    vi.stubGlobal("BroadcastChannel", FakeBroadcastChannel);
    const http = await loadFreshHttp();
    const onUnauth = vi.fn();
    http.setOnUnauthorizedHandler(onUnauth);
    http.setAuthSession("tok-a");

    let resolveBanned!: (res: Response) => void;
    vi.stubGlobal(
      "fetch",
      vi.fn(
        () =>
          new Promise<Response>((resolve) => {
            resolveBanned = resolve;
          })
      )
    );

    const pending = http.apiFetch("/api/lessons");
    // Simulate another tab logging in with a fresh session before tok-a's 403 returns
    FakeBroadcastChannel.emit({
      type: "auth_updated",
      accessToken: "tok-b",
      csrfToken: "csrf-b",
      user: makeUser({ id: "user-b" }),
    });
    resolveBanned(jsonResponse({ detail: "Banned", code: "account_banned" }, 403));

    await expect(pending).rejects.toMatchObject({
      status: 403,
      code: "account_banned",
    });
    expect(http.getStoredAccessToken()).toBe("tok-b");
    expect(onUnauth).not.toHaveBeenCalled();
  });

  it("serializes refresh via Web Locks and skips duplicate POST when BroadcastChannel delivers a fresh token", async () => {
    class FakeBroadcastChannel {
      static instances: FakeBroadcastChannel[] = [];
      onmessage: ((ev: MessageEvent) => void) | null = null;
      constructor(public name: string) {
        FakeBroadcastChannel.instances.push(this);
      }
      postMessage(): void {}
      close(): void {}
      static emit(data: unknown): void {
        for (const inst of FakeBroadcastChannel.instances) {
          inst.onmessage?.({ data } as MessageEvent);
        }
      }
    }

    let lockName = "";
    const freshUser = makeUser({ id: "tab-a-user" });
    const lockRequest = vi.fn(async (name: string, cb: () => Promise<unknown>) => {
      lockName = name;
      // Simulate sibling tab completing refresh and broadcasting right before this tab enters lock
      FakeBroadcastChannel.emit({
        type: "auth_updated",
        accessToken: "tab-a-token",
        csrfToken: "tab-a-csrf",
        user: freshUser,
      });
      return cb();
    });

    vi.stubGlobal("BroadcastChannel", FakeBroadcastChannel);
    Object.defineProperty(navigator, "locks", {
      value: { request: lockRequest },
      configurable: true,
    });
    const fetchMock = vi.fn();
    vi.stubGlobal("fetch", fetchMock);

    try {
      const http = await loadFreshHttp();
      const outcome = await http.refreshSessionDetailed();
      expect(lockRequest).toHaveBeenCalledTimes(1);
      expect(lockName).toBe("sagedawn-auth-refresh");
      expect(fetchMock).not.toHaveBeenCalled();
      expect(outcome.status).toBe("ok");
      expect(outcome.data?.access_token).toBe("tab-a-token");
      expect(outcome.data?.user).toEqual(freshUser);
    } finally {
      Object.defineProperty(navigator, "locks", {
        value: undefined,
        configurable: true,
      });
    }
  });

  it("forces same-origin proxy on *.vercel.app when VITE_API_BASE_URL points cross-site", async () => {
    const http = await loadFreshHttp();

    expect(
      http.resolveRuntimeApiBase("https://sagedawn.onrender.com/", "sagedawn-edu.vercel.app")
    ).toBe("");
    expect(
      http.resolveRuntimeApiBase(
        "https://sagedawn.onrender.com",
        "sagedawn-git-branch.vercel.app"
      )
    ).toBe("");
    expect(
      http.resolveRuntimeApiBase("https://sagedawn-edu.vercel.app/", "sagedawn-edu.vercel.app")
    ).toBe("https://sagedawn-edu.vercel.app");
    expect(http.resolveRuntimeApiBase("not-a-valid-url", "sagedawn-edu.vercel.app")).toBe("");
    expect(http.resolveRuntimeApiBase("http://localhost:8000/", "localhost")).toBe(
      "http://localhost:8000"
    );
    expect(http.resolveRuntimeApiBase("", "sagedawn-edu.vercel.app")).toBe("");
  });

  it("validates server google_login_url and falls back safely in getGoogleLoginUrl", async () => {
    vi.stubEnv("VITE_API_BASE_URL", "https://sagedawn.onrender.com");
    try {
      vi.resetModules();
      const { getGoogleLoginUrl } = await import("./auth");

      expect(getGoogleLoginUrl("https://sagedawn.onrender.com/api/auth/google/login")).toBe(
        "https://sagedawn.onrender.com/api/auth/google/login"
      );
      expect(getGoogleLoginUrl("javascript:alert(1)")).toBe(
        "https://sagedawn.onrender.com/api/auth/google/login"
      );
      expect(getGoogleLoginUrl("https://evil.example/phish")).toBe(
        "https://sagedawn.onrender.com/api/auth/google/login"
      );
      expect(getGoogleLoginUrl("https://user:pass@sagedawn.onrender.com/api/auth/google/login")).toBe(
        "https://sagedawn.onrender.com/api/auth/google/login"
      );
      expect(getGoogleLoginUrl(null)).toBe(
        "https://sagedawn.onrender.com/api/auth/google/login"
      );
    } finally {
      vi.unstubAllEnvs();
    }
  });
});
