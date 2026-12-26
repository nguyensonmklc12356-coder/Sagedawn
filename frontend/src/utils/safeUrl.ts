// eslint-disable-next-line no-control-regex -- intentionally rejects ASCII control characters
const CONTROL_CHAR_RE = /[\u0000-\u001f\u007f]/;
const DUMMY_ORIGIN = "https://sagedawn.local";
const BACKEND_RELATIVE_PREFIXES = ["/uploads/", "/api/"];

const MAX_DECODE_PASSES = 16;
const HTTP_SCHEME_PREFIX_RE = /^https?:\/\/[^/\\\s]/i;

function decodePathToFixedPoint(rawPath: string): string | null {
  let candidate = rawPath;
  for (let pass = 0; pass < MAX_DECODE_PASSES; pass++) {
    if (
      CONTROL_CHAR_RE.test(candidate) ||
      candidate.includes("\\") ||
      /(^|[\\/])\.\.([\\/]|$)/.test(candidate)
    ) {
      return null;
    }
    try {
      const decoded = decodeURIComponent(candidate);
      if (decoded === candidate) {
        return candidate;
      }
      candidate = decoded;
    } catch {
      // Malformed percent-encoding in path should be rejected
      return null;
    }
  }
  // Still changing after MAX_DECODE_PASSES (deeply nested encoding) -> reject
  return null;
}

function splitPathOnly(url: string): string {
  const idx = url.search(/[?#]/);
  return idx === -1 ? url : url.slice(0, idx);
}

function isSafeRelativePath(url: string): boolean {
  if (!url.startsWith("/") || url.startsWith("//") || url.startsWith("/\\")) {
    return false;
  }
  const decodedPath = decodePathToFixedPoint(splitPathOnly(url));
  if (decodedPath === null) {
    return false;
  }
  if (
    !decodedPath.startsWith("/") ||
    decodedPath.startsWith("//") ||
    decodedPath.startsWith("/\\") ||
    decodedPath.includes("\\") ||
    /(^|[\\/])\.\.([\\/]|$)/.test(decodedPath)
  ) {
    return false;
  }
  try {
    const parsed = new URL(url, DUMMY_ORIGIN);
    return parsed.origin === DUMMY_ORIGIN;
  } catch {
    return false;
  }
}

function parseAllowedHttpUrl(url: string): string | null {
  if (!HTTP_SCHEME_PREFIX_RE.test(url)) {
    return null;
  }
  const schemeEnd = url.indexOf("://");
  const authority = url.slice(schemeEnd + 3).split(/[/?#]/, 1)[0];
  if (!authority || authority.includes("@")) {
    return null;
  }
  try {
    const parsed = new URL(url);
    if (parsed.protocol !== "http:" && parsed.protocol !== "https:") {
      return null;
    }
    if (parsed.username || parsed.password || !parsed.hostname) {
      return null;
    }
    return parsed.href;
  } catch {
    return null;
  }
}

export function safeHref(url?: string | null): string | null {
  if (!url || CONTROL_CHAR_RE.test(url)) return null;
  const trimmed = url.trim();
  if (!trimmed) return null;

  if (trimmed.startsWith("/")) {
    return isSafeRelativePath(trimmed) ? trimmed : null;
  }

  return parseAllowedHttpUrl(trimmed);
}

export function safeMediaUrl(
  url?: string | null,
  options?: { allowBlob?: boolean; apiBase?: string }
): string | null {
  if (!url || CONTROL_CHAR_RE.test(url)) return null;
  const trimmed = url.trim();
  if (!trimmed) return null;

  if (/^blob:/i.test(trimmed)) {
    if (!options?.allowBlob) return null;
    try {
      const parsed = new URL(trimmed);
      if (parsed.protocol !== "blob:") return null;
      if (
        typeof window !== "undefined" &&
        window.location.origin !== "null" &&
        parsed.origin !== window.location.origin
      ) {
        return null;
      }
      return trimmed;
    } catch {
      return null;
    }
  }

  if (trimmed.startsWith("/")) {
    if (!isSafeRelativePath(trimmed)) return null;
    const apiBase = (options?.apiBase || "").trim().replace(/\/$/, "");
    if (
      apiBase &&
      BACKEND_RELATIVE_PREFIXES.some((prefix) => trimmed.startsWith(prefix))
    ) {
      const safeBase = parseAllowedHttpUrl(apiBase);
      if (!safeBase) return null;
      return `${safeBase.replace(/\/$/, "")}${trimmed}`;
    }
    return trimmed;
  }

  return parseAllowedHttpUrl(trimmed);
}

export function safeMarkdownImageUrl(url?: string | null): string | null {
  if (!url || CONTROL_CHAR_RE.test(url)) return null;
  const trimmed = url.trim();
  if (!trimmed) return null;

  if (trimmed.startsWith("/diagrams/") || trimmed.startsWith("/uploads/")) {
    return isSafeRelativePath(trimmed) ? trimmed : null;
  }

  return parseAllowedHttpUrl(trimmed);
}
