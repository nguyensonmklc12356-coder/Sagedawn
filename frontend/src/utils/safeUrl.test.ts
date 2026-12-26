import { describe, expect, it } from "vitest";
import { safeHref, safeMarkdownImageUrl, safeMediaUrl } from "./safeUrl";

describe("safeUrl utilities", () => {
  describe("safeHref", () => {
    it("allows valid root-relative paths and http/https URLs", () => {
      expect(safeHref("/bai-hoc/ly-11?tab=lab#top")).toBe("/bai-hoc/ly-11?tab=lab#top");
      expect(safeHref("https://example.com/resource?a=1")).toBe(
        "https://example.com/resource?a=1"
      );
      expect(safeHref("http://localhost:8000/docs")).toBe("http://localhost:8000/docs");
    });

    it("rejects empty, nullish, and dangerous schemes including mixed case", () => {
      expect(safeHref(null)).toBeNull();
      expect(safeHref(undefined)).toBeNull();
      expect(safeHref("   ")).toBeNull();
      expect(safeHref("javascript:alert(1)")).toBeNull();
      expect(safeHref("JaVaScRiPt:alert(1)")).toBeNull();
      expect(safeHref("data:text/html,<script>alert(1)</script>")).toBeNull();
      expect(safeHref("vbscript:msgbox(1)")).toBeNull();
      expect(safeHref("file:///etc/passwd")).toBeNull();
    });

    it("rejects protocol-relative URLs, backslashes, traversal, and CRLF injection", () => {
      expect(safeHref("//evil.example/phish")).toBeNull();
      expect(safeHref("/\\evil.example/phish")).toBeNull();
      expect(safeHref("/uploads/../secret.txt")).toBeNull();
      expect(safeHref("/uploads/%2e%2e/secret.txt")).toBeNull();
      expect(safeHref("/uploads/%252e%252e/secret.txt")).toBeNull();
      expect(safeHref("/uploads/%252525252e%252525252e/secret")).toBeNull();
      expect(safeHref("/uploads/%E0%A4%A/bad")).toBeNull();
      expect(safeHref("/%2f%2fevil.com")).toBeNull();
      expect(safeHref("/%2fevil.com")).toBeNull();
      expect(safeHref("/%252f%252fevil.com")).toBeNull();
      expect(safeHref("/%5cevil.com")).toBeNull();
      expect(safeHref("http:evil.com")).toBeNull();
      expect(safeHref("https:evil.com")).toBeNull();
      expect(safeHref("http:////evil.com")).toBeNull();
      expect(safeHref("https://user:pass@evil.com/path")).toBeNull();
      expect(safeHref("https://sagedawn.edu.vn@evil.com/")).toBeNull();
      expect(safeHref("https://@evil.com/")).toBeNull();
      expect(safeHref("https://example.com\r\nSet-Cookie: evil=1")).toBeNull();
      expect(safeHref("/path\nwith-newline")).toBeNull();
      expect(safeHref("/path\r\n")).toBeNull();
      expect(safeHref("/path\u0000null")).toBeNull();
    });

    it("rejects relative paths that do not start with a leading slash", () => {
      expect(safeHref("relative/path")).toBeNull();
      expect(safeHref("../escape")).toBeNull();
    });
  });

  describe("safeMediaUrl", () => {
    it("allows valid relative media paths and https/http URLs", () => {
      expect(safeMediaUrl("/card-physics-glow.webp")).toBe("/card-physics-glow.webp");
      expect(safeMediaUrl("/uploads/avatar.png")).toBe("/uploads/avatar.png");
      expect(safeMediaUrl("https://cdn.example.com/img.webp")).toBe(
        "https://cdn.example.com/img.webp"
      );
    });

    it("joins apiBase only for /uploads/ and /api/ relative paths when apiBase is valid", () => {
      expect(
        safeMediaUrl("/uploads/a.png", { apiBase: "https://api.sagedawn.example/" })
      ).toBe("https://api.sagedawn.example/uploads/a.png");
      expect(
        safeMediaUrl("/api/files/1", { apiBase: "https://api.sagedawn.example" })
      ).toBe("https://api.sagedawn.example/api/files/1");
      expect(
        safeMediaUrl("/icons/icon-192.png", { apiBase: "https://api.sagedawn.example" })
      ).toBe("/icons/icon-192.png");
      expect(
        safeMediaUrl("/uploads/a.png", { apiBase: "javascript:alert(1)" })
      ).toBeNull();
    });

    it("gates blob URLs behind allowBlob and same-origin checks", () => {
      const sameOriginBlob = `blob:${window.location.origin}/1234-5678`;
      const crossOriginBlob = "blob:https://attacker.example/1234-5678";
      expect(safeMediaUrl(sameOriginBlob)).toBeNull();
      expect(safeMediaUrl(sameOriginBlob, { allowBlob: true })).toBe(sameOriginBlob);
      expect(safeMediaUrl(crossOriginBlob, { allowBlob: true })).toBeNull();
    });

    it("blocks javascript, data, protocol-relative, multi-pass traversal, userinfo, and control chars before trim", () => {
      expect(safeMediaUrl("javascript:alert(1)")).toBeNull();
      expect(safeMediaUrl("data:image/svg+xml,<svg onload=alert(1)>")).toBeNull();
      expect(safeMediaUrl("VbScRiPt:alert(1)")).toBeNull();
      expect(safeMediaUrl("//evil.example/tracker.png")).toBeNull();
      expect(safeMediaUrl("/%2f%2fevil.example/tracker.png")).toBeNull();
      expect(safeMediaUrl("/uploads/../etc/passwd")).toBeNull();
      expect(safeMediaUrl("/uploads/%252525252e%252525252e/secret")).toBeNull();
      expect(
        safeMediaUrl(`/uploads/${"25".repeat(18).replace(/(..)/g, "%$1")}2e%2e/secret`)
      ).toBeNull();
      expect(safeMediaUrl("http:evil.com/a.png")).toBeNull();
      expect(safeMediaUrl("http:////evil.com/a.png")).toBeNull();
      expect(safeMediaUrl("https://user:pass@evil.com/a.png")).toBeNull();
      // Control characters must be rejected before .trim()
      expect(safeMediaUrl("/uploads/pic.png\r\n")).toBeNull();
      expect(safeMediaUrl("\n/uploads/pic.png")).toBeNull();
      expect(safeMediaUrl("/uploads/pic.png\r\nX-Inject: 1")).toBeNull();
    });
  });

  describe("safeMarkdownImageUrl", () => {
    it("allows /diagrams/, /uploads/, and http/https URLs", () => {
      expect(safeMarkdownImageUrl("/diagrams/wave.svg")).toBe("/diagrams/wave.svg");
      expect(safeMarkdownImageUrl("/uploads/photo.webp")).toBe("/uploads/photo.webp");
      expect(safeMarkdownImageUrl("https://images.example.com/pic.png")).toBe(
        "https://images.example.com/pic.png"
      );
    });

    it("blocks other root-relative paths, multi-pass traversal, trailing control chars, and unsafe schemes", () => {
      expect(safeMarkdownImageUrl("/api/admin/export")).toBeNull();
      expect(safeMarkdownImageUrl("/icons/icon-192.png")).toBeNull();
      expect(safeMarkdownImageUrl("/diagrams/../secrets.txt")).toBeNull();
      expect(safeMarkdownImageUrl("/uploads/%2e%2e/secrets.txt")).toBeNull();
      expect(safeMarkdownImageUrl("/uploads/%252525252e%252525252e/secret.png")).toBeNull();
      expect(safeMarkdownImageUrl("//evil.example/x.svg")).toBeNull();
      expect(safeMarkdownImageUrl("javascript:alert(1)")).toBeNull();
      expect(safeMarkdownImageUrl("data:image/png;base64,AAAA")).toBeNull();
      expect(safeMarkdownImageUrl("http:evil.com/a.png")).toBeNull();
      expect(safeMarkdownImageUrl("https://user:pass@evil.com/a.png")).toBeNull();
      expect(safeMarkdownImageUrl("https://example.com/a.png\n")).toBeNull();
      expect(safeMarkdownImageUrl("https://example.com/a.png\r\nX-Inject: 1")).toBeNull();
    });
  });
});
