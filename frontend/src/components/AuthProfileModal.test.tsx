import { fireEvent, render, screen, waitFor } from "@testing-library/react";
import { afterEach, describe, expect, it, vi } from "vitest";
import { makeDashboard, makeUser } from "../test/fixtures";

vi.mock("../api/client", async () => {
  const actual = await vi.importActual<typeof import("../api/client")>("../api/client");
  return {
    ...actual,
    fetchUserDashboard: vi.fn(),
  };
});

function createMockAuthValue(overrides: Record<string, unknown> = {}) {
  return {
    user: null,
    authConfig: { google_enabled: true, dev_login_enabled: false },
    loading: false,
    authError: null,
    isSessionUnavailable: false,
    sessionVersion: 0,
    clearAuthError: vi.fn(),
    retrySession: vi.fn(),
    loginWithGoogle: vi.fn(),
    loginWithGoogleIdToken: vi.fn(),
    loginDev: vi.fn(),
    updateProfile: vi.fn(),
    uploadProfileMedia: vi.fn(),
    skipOnboarding: vi.fn(),
    logout: vi.fn(),
    refreshUser: vi.fn(),
    ...overrides,
  };
}

describe("AuthProfileModal security regressions", () => {
  afterEach(() => {
    vi.unstubAllEnvs();
    vi.resetModules();
    vi.clearAllMocks();
  });

  it("hides Dev Login UI and any Super Admin quick login button when dev_login_enabled is false", async () => {
    vi.doMock("../context/AuthContext", () => ({
      useAuth: () =>
        createMockAuthValue({
          authConfig: { google_enabled: true, dev_login_enabled: false },
        }),
    }));

    const { AuthProfileModal } = await import("./AuthProfileModal");
    render(<AuthProfileModal isOpen={true} onClose={vi.fn()} />);

    expect(screen.getByRole("button", { name: /Tiếp tục với Google/i })).toBeInTheDocument();
    expect(screen.queryByText(/Đăng nhập nhanh/i)).toBeNull();
    expect(screen.queryByText(/Dev Auth/i)).toBeNull();
    expect(screen.queryByText(/Super Admin/i)).toBeNull();
    expect(screen.queryByRole("button", { name: /Đăng nhập Dev/i })).toBeNull();
    expect(screen.queryByDisplayValue(/admin/i)).toBeNull();
  });

  it("hides Dev Login UI in non-DEV builds even if authConfig.dev_login_enabled is true", async () => {
    vi.stubEnv("DEV", false);
    vi.doMock("../context/AuthContext", () => ({
      useAuth: () =>
        createMockAuthValue({
          authConfig: { google_enabled: false, dev_login_enabled: true },
        }),
    }));

    const { AuthProfileModal } = await import("./AuthProfileModal");
    render(<AuthProfileModal isOpen={true} onClose={vi.fn()} />);

    expect(screen.queryByText(/Đăng nhập nhanh/i)).toBeNull();
    expect(screen.queryByText(/Dev Auth/i)).toBeNull();
    expect(screen.queryByRole("button", { name: /Đăng nhập Dev/i })).toBeNull();
    expect(screen.queryByText(/Super Admin/i)).toBeNull();
  });

  it("shows read-only role and omits unsafe personal resource links when signed in", async () => {
    const { fetchUserDashboard } = await import("../api/client");
    vi.mocked(fetchUserDashboard).mockResolvedValue(
      makeDashboard({
        personal_resources: [
          {
            id: "res-bad",
            lesson_id: "l-1",
            resource_type: "file",
            title: "Evil file",
            content: "",
            file_url: "javascript:alert(1)",
            file_name: "evil.pdf",
            created_at: "2026-01-01T00:00:00Z",
          },
          {
            id: "res-ok",
            lesson_id: "l-1",
            resource_type: "file",
            title: "Safe file",
            content: "",
            file_url: "/uploads/safe.pdf",
            file_name: "safe.pdf",
            created_at: "2026-01-01T00:00:00Z",
          },
        ],
      })
    );

    vi.doMock("../context/AuthContext", () => ({
      useAuth: () =>
        createMockAuthValue({
          user: makeUser({ role: "student", avatar_url: "javascript:alert(1)" }),
        }),
    }));

    const { AuthProfileModal } = await import("./AuthProfileModal");
    const { container } = render(<AuthProfileModal isOpen={true} onClose={vi.fn()} />);

    // Unsafe avatar URL must not render an <img>
    expect(container.querySelector("img")).toBeNull();
    expect(screen.getByText(/Vai trò giáo viên được cấp bởi quản trị viên/i)).toBeInTheDocument();

    fireEvent.click(screen.getByRole("button", { name: /Lab & Học liệu đã lưu/i }));

    await waitFor(() => {
      expect(screen.getByText("Safe file")).toBeInTheDocument();
      expect(screen.getByText("Evil file")).toBeInTheDocument();
    });

    const downloadLinks = screen.getAllByRole("link", { name: /Tải/i });
    expect(downloadLinks).toHaveLength(1);
    expect(downloadLinks[0].getAttribute("href")).toBe("/uploads/safe.pdf");
  });
});
