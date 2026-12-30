import { describe, expect, it } from "vitest";
import {
  buildExamPath,
  buildLabPath,
  buildLessonPath,
  buildSearchPath,
  buildSubjectLessonsPath,
  computeExamRouteSyncPath,
  isAbortError,
  parseLocationRoute,
} from "./routes";
import {
  decodeBase64Utf8,
  isSafeRouteSegment,
  parsePresetFromSearch,
  safeDecodeURIComponent,
} from "../utils/safeRoute";

describe("safeRoute utilities", () => {
  it("decodes valid UTF-8 percent encoding and strips control characters", () => {
    expect(safeDecodeURIComponent("dao-%C4%91%E1%BB%99ng")).toBe("dao-động");
    expect(safeDecodeURIComponent("hello%00%0Aworld")).toBe("helloworld");
  });

  it("returns null instead of throwing on malformed percent-encoding", () => {
    expect(() => safeDecodeURIComponent("%E0%A4%A")).not.toThrow();
    expect(safeDecodeURIComponent("%E0%A4%A")).toBeNull();
    expect(safeDecodeURIComponent("%")).toBeNull();
    expect(safeDecodeURIComponent("%00%1F")).toBeNull();
  });

  it("rejects traversal and slash segments in isSafeRouteSegment", () => {
    expect(isSafeRouteSegment("phys-11-wave")).toBe(true);
    expect(isSafeRouteSegment("bai-học-sóng")).toBe(true);
    expect(isSafeRouteSegment("")).toBe(false);
    expect(isSafeRouteSegment(".")).toBe(false);
    expect(isSafeRouteSegment("..")).toBe(false);
    expect(isSafeRouteSegment("a/../b")).toBe(false);
    expect(isSafeRouteSegment("a/b")).toBe(false);
    expect(isSafeRouteSegment("a\\b")).toBe(false);
    expect(isSafeRouteSegment("%2e%2e")).toBe(false);
    expect(isSafeRouteSegment("%252e%252e")).toBe(false);
    expect(isSafeRouteSegment("a%00b")).toBe(false);
    expect(isSafeRouteSegment("a\u0000b")).toBe(false);
    expect(isSafeRouteSegment("a".repeat(256))).toBe(true);
    expect(isSafeRouteSegment("a".repeat(257))).toBe(false);
    expect(isSafeRouteSegment(null)).toBe(false);
  });

  it("decodes UTF-8 base64 presets safely and rejects invalid bytes", () => {
    const payload = JSON.stringify({ title: "Sóng dừng", k: 42 });
    const bytes = new TextEncoder().encode(payload);
    let binary = "";
    bytes.forEach((b) => {
      binary += String.fromCharCode(b);
    });
    const b64Url = btoa(binary).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");

    expect(decodeBase64Utf8(b64Url)).toBe(payload);
    expect(parsePresetFromSearch(`?preset=${b64Url}`)).toEqual({
      title: "Sóng dừng",
      k: 42,
    });
    expect(parsePresetFromSearch(`?preset=${encodeURIComponent('{"amp":1.5}')}`)).toEqual({
      amp: 1.5,
    });
    expect(decodeBase64Utf8("%%%not-base64%%%")).toBeNull();
    expect(decodeBase64Utf8("//8=")).toBeNull(); // invalid UTF-8 sequence
    expect(parsePresetFromSearch("?preset=[1,2,3]")).toBeNull();
    expect(parsePresetFromSearch("?preset=broken")).toBeNull();
  });
});

describe("route parsing and URL builders", () => {
  it("never crashes on malformed percent-encoded URLs", () => {
    expect(() => parseLocationRoute("/%E0%A4%A", "")).not.toThrow();
    expect(parseLocationRoute("/%E0%A4%A", "")).toEqual({
      kind: "not_found",
      displayPath: "/%E0%A4%A",
    });

    expect(() => parseLocationRoute("/bai-hoc/%E0%A4%A", "")).not.toThrow();
    expect(parseLocationRoute("/bai-hoc/%E0%A4%A", "").kind).toBe("not_found");

    expect(parseLocationRoute("/de-thi/%E0%A4%A", "").kind).toBe("not_found");
    expect(parseLocationRoute("/lab/%E0%A4%A", "").kind).toBe("not_found");
  });

  it("parses deep links, Vietnamese unicode slugs, and query params", () => {
    expect(parseLocationRoute("/", "")).toEqual({ kind: "welcome" });
    expect(parseLocationRoute("/bai-hoc/", "?mon=physics")).toEqual({
      kind: "lessons",
      subject: "physics",
    });
    expect(parseLocationRoute("/bai-hoc", "?mon=invalid")).toEqual({
      kind: "lessons",
      subject: undefined,
    });

    const vnSlug = "bài-học-sóng-cơ";
    expect(parseLocationRoute(`/bai-hoc/${encodeURIComponent(vnSlug)}`, "")).toEqual({
      kind: "workspace",
      lessonId: vnSlug,
      preset: null,
    });
    expect(parseLocationRoute(`/de-thi/${encodeURIComponent("đề-thpt-2025")}`, "")).toEqual({
      kind: "exam",
      slug: "đề-thpt-2025",
    });
    expect(parseLocationRoute("/tim-kiem", "?q=dao+%C4%91%E1%BB%99ng")).toEqual({
      kind: "search",
      query: "dao động",
    });
    expect(parseLocationRoute("/dang-nhap", "")).toEqual({ kind: "auth" });
    expect(parseLocationRoute("/login", "")).toEqual({ kind: "auth" });
  });

  it("rejects traversal, null-byte, and overlong route segments and caps search q length", () => {
    expect(parseLocationRoute("/bai-hoc/..%2Fadmin", "").kind).toBe("not_found");
    expect(parseLocationRoute("/bai-hoc/a%00b", "").kind).toBe("not_found");
    expect(parseLocationRoute("/bai-hoc/valid-id%00", "").kind).toBe("not_found");
    expect(parseLocationRoute("/bai-hoc/%2e%2e", "").kind).toBe("not_found");
    expect(parseLocationRoute("/bai-hoc/%252e%252e", "").kind).toBe("not_found");
    expect(parseLocationRoute(`/bai-hoc/${"a".repeat(257)}`, "").kind).toBe("not_found");
    expect(parseLocationRoute(`/bai-hoc/${"a".repeat(256)}`, "")).toEqual({
      kind: "workspace",
      lessonId: "a".repeat(256),
      preset: null,
    });
    expect(parseLocationRoute("/de-thi/a%00b", "").kind).toBe("not_found");
    expect(parseLocationRoute("/de-thi/%252e%252e", "").kind).toBe("not_found");
    expect(parseLocationRoute("/lab/a%00b", "").kind).toBe("not_found");
    expect(parseLocationRoute("/tim-kiem", `?q=${"z".repeat(1000)}`)).toEqual({
      kind: "search",
      query: "z".repeat(256),
    });
    expect(parseLocationRoute("/de-thi/a/b", "").kind).toBe("not_found");
    expect(parseLocationRoute("/unknown-page", "").kind).toBe("not_found");
    expect(parseLocationRoute("/lab/not_a_real_sim", "")).toEqual({
      kind: "sandbox",
      sim: "spring_pendulum",
      preset: null,
    });
    expect(parseLocationRoute("/lab/wave_interference", "")).toEqual({
      kind: "sandbox",
      sim: "wave_interference",
      preset: null,
    });
  });

  it("builds encoded paths and preserves ?mode= on exam route sync", () => {
    expect(buildLessonPath("l/1")).toBe("/bai-hoc/l%2F1");
    expect(buildSubjectLessonsPath("chemistry")).toBe("/bai-hoc?mon=chemistry");
    expect(buildSearchPath("  sóng âm  ")).toBe("/tim-kiem?q=s%C3%B3ng%20%C3%A2m");
    expect(buildSearchPath("   ")).toBe("/tim-kiem");
    expect(buildLabPath("dc_circuit")).toBe("/lab/dc_circuit");
    expect(buildExamPath("de-1", "instant_practice")).toBe(
      "/de-thi/de-1?mode=instant_practice"
    );
    expect(buildExamPath(null)).toBe("/de-thi");

    expect(
      computeExamRouteSyncPath("de-2", "/de-thi/de-1", "?mode=instant_practice")
    ).toBe("/de-thi/de-2?mode=instant_practice");
    expect(
      computeExamRouteSyncPath("de-1", "/de-thi/de-1", "?mode=instant_practice")
    ).toBeNull();
  });

  it("identifies abort errors accurately", () => {
    const abortErr = new Error("aborted");
    abortErr.name = "AbortError";
    expect(isAbortError(abortErr)).toBe(true);
    expect(isAbortError({ isAborted: true })).toBe(true);
    expect(isAbortError(new Error("other"))).toBe(false);
    expect(isAbortError(null)).toBe(false);
  });
});
