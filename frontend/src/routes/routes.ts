import type { ExamMode, SimType, SubjectId } from "../types";
import {
  MAX_SEARCH_QUERY_LENGTH,
  parsePresetFromSearch,
  parseSafeRouteSegment,
  safeDecodeURIComponent,
} from "../utils/safeRoute";

export type Step =
  | "welcome"
  | "auth"
  | "subjects"
  | "lessons"
  | "practice_hub"
  | "sim_gallery"
  | "achievements"
  | "profile"
  | "account"
  | "settings"
  | "admin"
  | "exam"
  | "community"
  | "exam_builder"
  | "library"
  | "search"
  | "workspace"
  | "sandbox"
  | "not_found";

export const VALID_SIM_TYPES: readonly SimType[] = [
  "geometry_3d",
  "cubic_func",
  "spring_pendulum",
  "wave_interference",
  "em_wave",
  "sound_speed",
  "sound_frequency",
  "electric_field",
  "dc_circuit",
  "projectile_drag",
  "acid_base_titration",
];

export const VALID_SUBJECT_IDS: readonly SubjectId[] = ["math", "physics", "chemistry"];

export type ParsedRoute =
  | { kind: "welcome" }
  | { kind: "auth" }
  | { kind: "exam"; slug: string | null }
  | { kind: "subjects" }
  | { kind: "lessons"; subject?: SubjectId }
  | { kind: "workspace"; lessonId: string; preset: Record<string, unknown> | null }
  | { kind: "search"; query: string }
  | { kind: "sandbox"; sim: SimType; preset: Record<string, unknown> | null }
  | { kind: "community" }
  | { kind: "exam_builder" }
  | { kind: "library" }
  | { kind: "practice_hub" }
  | { kind: "sim_gallery" }
  | { kind: "achievements" }
  | { kind: "profile" }
  | { kind: "account" }
  | { kind: "settings" }
  | { kind: "admin" }
  | { kind: "not_found"; displayPath: string };

function buildNotFoundDisplay(rawPath: string): string {
  const safeDisplay = safeDecodeURIComponent(rawPath) ?? rawPath;
  return safeDisplay.slice(0, 120);
}

/**
 * Safely parses window location pathname + search into a typed route descriptor.
 * Never throws on malformed percent-encoding or invalid query parameters.
 */
export function parseLocationRoute(pathname: string, search: string): ParsedRoute {
  const cleanPath = pathname.replace(/\/+$/, "") || "/";

  if (cleanPath === "/de-thi") {
    return { kind: "exam", slug: null };
  }
  if (cleanPath.startsWith("/de-thi/")) {
    const slug = parseSafeRouteSegment(cleanPath.slice("/de-thi/".length));
    if (!slug) {
      return { kind: "not_found", displayPath: buildNotFoundDisplay(cleanPath) };
    }
    return { kind: "exam", slug };
  }
  if (cleanPath === "/mon-hoc") {
    return { kind: "subjects" };
  }
  if (cleanPath === "/bai-hoc") {
    let subject: SubjectId | undefined;
    try {
      const params = new URLSearchParams(search);
      const mon = params.get("mon") as SubjectId | null;
      if (mon && VALID_SUBJECT_IDS.includes(mon)) {
        subject = mon;
      }
    } catch {
      // ignore malformed search query
    }
    return { kind: "lessons", subject };
  }
  if (cleanPath.startsWith("/bai-hoc/")) {
    const lessonId = parseSafeRouteSegment(cleanPath.slice("/bai-hoc/".length));
    if (!lessonId) {
      return { kind: "not_found", displayPath: buildNotFoundDisplay(cleanPath) };
    }
    return {
      kind: "workspace",
      lessonId,
      preset: parsePresetFromSearch(search),
    };
  }
  if (cleanPath === "/tim-kiem") {
    let query = "";
    try {
      const params = new URLSearchParams(search);
      query = (params.get("q") || "").slice(0, MAX_SEARCH_QUERY_LENGTH);
    } catch {
      query = "";
    }
    return { kind: "search", query };
  }
  if (cleanPath.startsWith("/lab/")) {
    const decodedSim = parseSafeRouteSegment(cleanPath.slice("/lab/".length));
    if (!decodedSim) {
      return { kind: "not_found", displayPath: buildNotFoundDisplay(cleanPath) };
    }
    const rawSim = decodedSim as SimType;
    const sim = VALID_SIM_TYPES.includes(rawSim) ? rawSim : "spring_pendulum";
    return {
      kind: "sandbox",
      sim,
      preset: parsePresetFromSearch(search),
    };
  }
  if (cleanPath === "/cong-dong") return { kind: "community" };
  if (cleanPath === "/cong-dong/tao-de") return { kind: "exam_builder" };
  if (cleanPath === "/thu-vien") return { kind: "library" };
  if (cleanPath === "/bai-tap") return { kind: "practice_hub" };
  if (cleanPath === "/mo-phong") return { kind: "sim_gallery" };
  if (cleanPath === "/thanh-tich") return { kind: "achievements" };
  if (cleanPath === "/ho-so") return { kind: "profile" };
  if (cleanPath === "/tai-khoan") return { kind: "account" };
  if (cleanPath === "/cai-dat") return { kind: "settings" };
  if (cleanPath === "/dang-nhap" || cleanPath === "/login") return { kind: "auth" };
  if (cleanPath === "/admin" || cleanPath === "/quan-tri") return { kind: "admin" };
  if (cleanPath === "/") return { kind: "welcome" };

  return { kind: "not_found", displayPath: buildNotFoundDisplay(cleanPath) };
}

export function buildLessonPath(lessonId: string): string {
  return `/bai-hoc/${encodeURIComponent(lessonId)}`;
}

export function buildSubjectLessonsPath(subjectId: SubjectId): string {
  return `/bai-hoc?mon=${encodeURIComponent(subjectId)}`;
}

export function buildSearchPath(query: string): string {
  const trimmed = query.trim();
  return trimmed ? `/tim-kiem?q=${encodeURIComponent(trimmed)}` : "/tim-kiem";
}

export function buildLabPath(simType: SimType): string {
  return `/lab/${encodeURIComponent(simType)}`;
}

export function buildExamPath(slug?: string | null, mode: ExamMode = "timed_mock"): string {
  if (!slug) return "/de-thi";
  return mode === "instant_practice"
    ? `/de-thi/${encodeURIComponent(slug)}?mode=instant_practice`
    : `/de-thi/${encodeURIComponent(slug)}`;
}

/**
 * Computes the synced URL for ExamHubView while preserving ?mode=... when already
 * viewing a specific exam deep link.
 */
export function computeExamRouteSyncPath(
  slug: string | null,
  currentPathname: string,
  currentSearch: string
): string | null {
  if (!slug) return "/de-thi";
  const targetPathname = `/de-thi/${encodeURIComponent(slug)}`;
  let preservedSearch = "";
  try {
    const params = new URLSearchParams(currentSearch);
    const modeParam = params.get("mode");
    if (modeParam && currentPathname.startsWith("/de-thi/")) {
      preservedSearch = `?mode=${encodeURIComponent(modeParam)}`;
    }
  } catch {
    preservedSearch = "";
  }
  const targetPath = `${targetPathname}${preservedSearch}`;
  return `${currentPathname}${currentSearch}` !== targetPath ? targetPath : null;
}

export function isAbortError(err: unknown): boolean {
  if (!err || typeof err !== "object") return false;
  const candidate = err as { name?: unknown; isAborted?: unknown };
  return candidate.name === "AbortError" || candidate.isAborted === true;
}
