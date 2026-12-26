import { afterEach, describe, expect, it, vi } from "vitest";
import { LEGACY_PRESET_PNG_TO_WEBP, resolvePresetAssetUrl } from "./assetUrls";

describe("assetUrls and resolveMediaUrl", () => {
  afterEach(() => {
    vi.unstubAllEnvs();
    vi.resetModules();
  });

  it("maps all 17 legacy preset PNG paths to their WebP equivalents", () => {
    const entries = Object.entries(LEGACY_PRESET_PNG_TO_WEBP);
    expect(entries).toHaveLength(17);

    for (const [legacyPng, webp] of entries) {
      expect(legacyPng.endsWith(".png")).toBe(true);
      expect(webp.endsWith(".webp")).toBe(true);
      expect(resolvePresetAssetUrl(legacyPng)).toBe(webp);
    }
  });

  it("preserves query strings and hash fragments on mapped assets", () => {
    expect(resolvePresetAssetUrl("/card-physics-glow.png?v=2#hero")).toBe(
      "/card-physics-glow.webp?v=2#hero"
    );
    expect(resolvePresetAssetUrl("  /hero-daylight-home.png?w=1200  ")).toBe(
      "/hero-daylight-home.webp?w=1200"
    );
    expect(resolvePresetAssetUrl("/card-physics-glow.PNG")).toBe(
      "/card-physics-glow.webp"
    );
    expect(resolvePresetAssetUrl("/Hero-Daylight-Home.PNG?v=2")).toBe(
      "/hero-daylight-home.webp?v=2"
    );
    expect(resolvePresetAssetUrl("/uploads/PHOTO.PNG")).toBe("/uploads/PHOTO.PNG");
  });

  it("leaves non-preset paths, external URLs, already-migrated webp, and empty values untouched", () => {
    expect(resolvePresetAssetUrl("/uploads/user-avatar.png")).toBe(
      "/uploads/user-avatar.png"
    );
    expect(resolvePresetAssetUrl("/icons/icon-192.png")).toBe("/icons/icon-192.png");
    expect(resolvePresetAssetUrl("/icons/icon-512.png")).toBe("/icons/icon-512.png");
    expect(resolvePresetAssetUrl("/card-math-glow.webp")).toBe("/card-math-glow.webp");
    expect(resolvePresetAssetUrl("https://cdn.example.com/hero-daylight-home.png")).toBe(
      "https://cdn.example.com/hero-daylight-home.png"
    );
    expect(resolvePresetAssetUrl("//cdn.example.com/card-math-glow.png")).toBe(
      "//cdn.example.com/card-math-glow.png"
    );
    expect(resolvePresetAssetUrl("")).toBe("");
    expect(resolvePresetAssetUrl("   ")).toBe("");
    expect(resolvePresetAssetUrl(null)).toBe("");
    expect(resolvePresetAssetUrl(undefined)).toBe("");
  });

  it("integrates with resolveMediaUrl using VITE_API_BASE_URL and blocks malicious URLs", async () => {
    vi.stubEnv("VITE_API_BASE_URL", "https://api.sagedawn.test/");
    vi.resetModules();
    const { resolveMediaUrl } = await import("../api/http");

    expect(resolveMediaUrl("/uploads/avatar.png")).toBe(
      "https://api.sagedawn.test/uploads/avatar.png"
    );
    expect(resolveMediaUrl("/card-chem-glow.png?v=3")).toBe("/card-chem-glow.webp?v=3");
    expect(resolveMediaUrl("/icons/icon-192.png")).toBe("/icons/icon-192.png");
    expect(resolveMediaUrl("javascript:alert(1)")).toBe("");
    expect(resolveMediaUrl("data:image/svg+xml,<svg onload=alert(1)>")).toBe("");
    expect(resolveMediaUrl("//evil.example/img.png")).toBe("");
    expect(resolveMediaUrl("/uploads/../etc/passwd")).toBe("");
    expect(resolveMediaUrl("blob:https://example.com/id")).toBe("");
  });
});
