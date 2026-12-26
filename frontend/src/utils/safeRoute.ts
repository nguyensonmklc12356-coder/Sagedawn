export const API_RUNTIME_CACHE_NAME = "sagedawn-theory-api";
export const MAX_ROUTE_SEGMENT_LENGTH = 256;
export const MAX_SEARCH_QUERY_LENGTH = 256;
const MAX_SEGMENT_DECODE_PASSES = 16;

// eslint-disable-next-line no-control-regex -- intentionally strips ASCII control characters
const CONTROL_CHARS_RE = /[\u0000-\u001F\u007F]/g;
// eslint-disable-next-line no-control-regex -- intentionally detects ASCII control characters
const HAS_CONTROL_CHAR_RE = /[\u0000-\u001F\u007F]/;

/**
 * Safely decodes a URL path/query component without throwing URIError.
 * Strips ASCII control characters and returns null on malformed input or empty result.
 */
export function safeDecodeURIComponent(raw: string): string | null {
  if (typeof raw !== "string") return null;
  let decoded: string;
  try {
    decoded = decodeURIComponent(raw);
  } catch {
    return null;
  }
  const cleaned = decoded.replace(CONTROL_CHARS_RE, "");
  return cleaned.length > 0 ? cleaned : null;
}

/**
 * Rejects control chars (including %00), encoded/raw traversal tokens, embedded slashes,
 * multi-encoded payloads that fail to converge, and segments exceeding 256 characters.
 */
export function isSafeRouteSegment(segment: string | null | undefined): segment is string {
  if (typeof segment !== "string") return false;
  if (HAS_CONTROL_CHAR_RE.test(segment)) return false;
  const trimmed = segment.trim();
  if (!trimmed || trimmed.length > MAX_ROUTE_SEGMENT_LENGTH * 9) return false;

  let candidate = trimmed;
  for (let pass = 0; pass < MAX_SEGMENT_DECODE_PASSES; pass += 1) {
    if (
      HAS_CONTROL_CHAR_RE.test(candidate) ||
      candidate === "." ||
      candidate === ".." ||
      candidate.includes("/") ||
      candidate.includes("\\") ||
      candidate.includes("..")
    ) {
      return false;
    }
    let decoded: string;
    try {
      decoded = decodeURIComponent(candidate);
    } catch {
      return false;
    }
    if (decoded === candidate) {
      return candidate.trim().length > 0 && candidate.length <= MAX_ROUTE_SEGMENT_LENGTH;
    }
    candidate = decoded;
  }
  return false;
}

/**
 * Decodes a single raw URL route segment strictly: rejects embedded control characters
 * (such as %00), single/multi-encoded traversal (%2e%2e, %252e%252e), slashes, malformed
 * percent-encoding, and decoded segments longer than MAX_ROUTE_SEGMENT_LENGTH.
 */
export function parseSafeRouteSegment(raw: string): string | null {
  if (typeof raw !== "string" || !raw) return null;
  if (raw.length > MAX_ROUTE_SEGMENT_LENGTH * 9) return null;
  if (!isSafeRouteSegment(raw)) return null;
  try {
    const decoded = decodeURIComponent(raw);
    if (
      !decoded.trim() ||
      decoded.length > MAX_ROUTE_SEGMENT_LENGTH ||
      HAS_CONTROL_CHAR_RE.test(decoded)
    ) {
      return null;
    }
    return decoded;
  } catch {
    return null;
  }
}

/**
 * Strictly decodes a Base64 (or URL-safe Base64) string into UTF-8 using TextDecoder.
 * Replaces deprecated escape()/unescape() patterns and returns null on malformed input.
 */
export function decodeBase64Utf8(raw: string): string | null {
  if (typeof raw !== "string" || !raw) return null;
  try {
    let normalized = raw.replace(/-/g, "+").replace(/_/g, "/").replace(/\s+/g, "");
    if (!normalized || !/^[A-Za-z0-9+/]*={0,2}$/.test(normalized)) {
      return null;
    }
    const rem = normalized.length % 4;
    if (rem === 1) return null;
    if (rem > 0) {
      normalized += "=".repeat(4 - rem);
    }
    const binary = atob(normalized);
    const bytes = new Uint8Array(binary.length);
    for (let i = 0; i < binary.length; i += 1) {
      bytes[i] = binary.charCodeAt(i);
    }
    const decoder = new TextDecoder("utf-8", { fatal: true });
    return decoder.decode(bytes);
  } catch {
    return null;
  }
}

/**
 * Parses a simulation preset object from URL search params (?preset=...).
 * Supports UTF-8 Base64-encoded JSON or raw JSON object strings.
 */
export function parsePresetFromSearch(search: string): Record<string, unknown> | null {
  try {
    const params = new URLSearchParams(search);
    const raw = params.get("preset");
    if (!raw) return null;

    const decoded = decodeBase64Utf8(raw);
    if (decoded !== null) {
      try {
        const parsed: unknown = JSON.parse(decoded);
        if (parsed && typeof parsed === "object" && !Array.isArray(parsed)) {
          return parsed as Record<string, unknown>;
        }
      } catch {
        // Fall through to raw JSON parse
      }
    }

    const parsed: unknown = JSON.parse(raw);
    if (parsed && typeof parsed === "object" && !Array.isArray(parsed)) {
      return parsed as Record<string, unknown>;
    }
  } catch {
    // ignore malformed preset
  }
  return null;
}

/**
 * Deletes the Workbox runtime API cache so user-specific or stale metadata
 * never leaks across sessions or user switches.
 */
export async function clearApiRuntimeCache(): Promise<boolean> {
  try {
    if (typeof caches !== "undefined" && typeof caches.delete === "function") {
      return await caches.delete(API_RUNTIME_CACHE_NAME);
    }
  } catch {
    // ignore Cache Storage errors (e.g., private browsing restrictions)
  }
  return false;
}
