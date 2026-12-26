import React from "react";
import { fireEvent, render, screen } from "@testing-library/react";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { ErrorBoundary, isChunkLoadError } from "./ErrorBoundary";

const Thrower: React.FC<{ shouldThrow: boolean; message?: string }> = ({
  shouldThrow,
  message = "Secret internal stack trace info",
}) => {
  if (shouldThrow) {
    throw new Error(message);
  }
  return <div>Healthy content</div>;
};

describe("ErrorBoundary", () => {
  beforeEach(() => {
    vi.spyOn(console, "error").mockImplementation(() => {});
  });

  afterEach(() => {
    vi.restoreAllMocks();
  });

  it("catches thrown errors, renders alert fallback without leaking error details, and resets on retry", () => {
    let shouldThrow = true;
    const Controlled: React.FC = () => <Thrower shouldThrow={shouldThrow} />;

    const { rerender } = render(
      <ErrorBoundary name="test-boundary">
        <Controlled />
      </ErrorBoundary>
    );

    const alert = screen.getByRole("alert");
    expect(alert).toBeInTheDocument();
    expect(alert).toHaveAttribute("data-error-boundary", "test-boundary");
    expect(alert.textContent).not.toContain("Secret internal stack trace info");

    shouldThrow = false;
    fireEvent.click(screen.getByRole("button", { name: /Thử lại/i }));
    rerender(
      <ErrorBoundary name="test-boundary">
        <Controlled />
      </ErrorBoundary>
    );

    expect(screen.getByText("Healthy content")).toBeInTheDocument();
  });

  it("displays chunk update message for dynamic import failures and resets when resetKey changes", () => {
    const { rerender } = render(
      <ErrorBoundary resetKey="route-a">
        <Thrower
          shouldThrow={true}
          message="Failed to fetch dynamically imported module: /assets/lab.js"
        />
      </ErrorBoundary>
    );

    expect(
      screen.getByText("Phiên bản ứng dụng vừa được cập nhật")
    ).toBeInTheDocument();

    rerender(
      <ErrorBoundary resetKey="route-b">
        <Thrower shouldThrow={false} />
      </ErrorBoundary>
    );

    expect(screen.getByText("Healthy content")).toBeInTheDocument();
  });

  it("classifies chunk load errors accurately", () => {
    expect(isChunkLoadError(new Error("Loading chunk 42 failed"))).toBe(true);
    expect(isChunkLoadError({ name: "ChunkLoadError" })).toBe(true);
    expect(isChunkLoadError(new Error("Regular error"))).toBe(false);
    expect(isChunkLoadError(null)).toBe(false);
  });
});
