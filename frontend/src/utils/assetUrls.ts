/**
 * Maps legacy root-relative preset PNG paths (which may already be saved in
 * database user profiles as avatar_url or banner_url) to their optimized WebP
 * equivalents in frontend/public/.
 *
 * PWA/iOS icons (/icons/*.png) remain PNG and are intentionally excluded.
 */
export const LEGACY_PRESET_PNG_TO_WEBP: Readonly<Record<string, string>> = {
  "/sidebar-top-logo-exact.png": "/sidebar-top-logo-exact.webp",
  "/sidebar-bottom-exact.png": "/sidebar-bottom-exact.webp",
  "/mascot-squirrel-study.png": "/mascot-squirrel-study.webp",
  "/card-physics-glow.png": "/card-physics-glow.webp",
  "/card-math-glow.png": "/card-math-glow.webp",
  "/card-chem-glow.png": "/card-chem-glow.webp",
  "/card-math-3d.png": "/card-math-3d.webp",
  "/card-physics-lab.png": "/card-physics-lab.webp",
  "/card-chem-lab.png": "/card-chem-lab.webp",
  "/thumb-pendulum-glass.png": "/thumb-pendulum-glass.webp",
  "/lab-pendulum-thumb.png": "/lab-pendulum-thumb.webp",
  "/hero-daylight-home.png": "/hero-daylight-home.webp",
  "/banner-daylight-math.png": "/banner-daylight-math.webp",
  "/banner-daylight-physics.png": "/banner-daylight-physics.webp",
  "/banner-daylight-chem.png": "/banner-daylight-chem.webp",
  "/banner-physics-hero.png": "/banner-physics-hero.webp",
  "/sagedawn-hero-bg.png": "/sagedawn-hero-bg.webp",
};

/**
 * Resolves a legacy root-relative preset PNG URL to its optimized WebP path.
 * Preserves query strings / hashes and leaves external URLs, /uploads/*,
 * /icons/*, and already-migrated .webp paths unchanged.
 */
export function resolvePresetAssetUrl(url: string | null | undefined): string {
  if (!url) return "";
  const trimmed = url.trim();
  if (!trimmed) return "";

  if (!trimmed.startsWith("/") || trimmed.startsWith("//")) {
    return trimmed;
  }

  const suffixIdx = trimmed.search(/[?#]/);
  const pathname = suffixIdx === -1 ? trimmed : trimmed.slice(0, suffixIdx);
  const suffix = suffixIdx === -1 ? "" : trimmed.slice(suffixIdx);
  const mapped =
    LEGACY_PRESET_PNG_TO_WEBP[pathname] ??
    LEGACY_PRESET_PNG_TO_WEBP[pathname.toLowerCase()];

  return mapped ? `${mapped}${suffix}` : trimmed;
}
