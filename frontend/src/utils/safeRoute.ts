export const API_RUNTIME_CACHE_NAME = "sagedawn-theory-api";

// eslint-disable-next-line no-control-regex -- intentionally strips ASCII control characters
const CONTROL_CHARS_RE = /[\u0000-\u001F\u007F]/g;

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
 * Rejects path traversal tokens and embedded slashes for single-segment slugs/IDs.
 */
export function isSafeRouteSegment(segment: string | null | undefined): segment is string {
  if (typeof segment !== "string") return false;
  const trimmed = segment.trim();
  if (!trimmed || trimmed === "." || trimmed === "..") return false;
  if (trimmed.includes("/") || trimmed.includes("\\")) return false;
  if (trimmed.includes("..")) return false;
  return true;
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
