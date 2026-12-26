import { defineConfig, loadEnv } from "vite";
import react from "@vitejs/plugin-react";
import { VitePWA } from "vite-plugin-pwa";

export default defineConfig(({ mode }) => {
  const env = loadEnv(mode, ".", "");
  const proxyTarget = env.VITE_API_PROXY_TARGET || "http://127.0.0.1:8000";

  return {
    plugins: [
      react(),
      VitePWA({
        // Use "prompt" so VitePWA does not force clientsClaim:true and hijack open tabs mid-session.
        // Paired with the vite:preloadError reload guard in src/main.tsx for safe post-deploy recovery.
        registerType: "prompt",
        manifestFilename: "manifest.json",
        manifest: {
          name: "Sagedawn — Học tập & Mô phỏng 2D/3D THPT",
          short_name: "Sagedawn",
          description:
            "Nền tảng học tập chuẩn GDPT 2018 với 11 Phòng Lab 2D/3D, luyện đề THPTQG và học lý thuyết offline.",
          start_url: "/",
          scope: "/",
          display: "standalone",
          theme_color: "#0F1E5C",
          background_color: "#0F1E5C",
          lang: "vi",
          icons: [
            {
              src: "/icons/icon-192.png",
              sizes: "192x192",
              type: "image/png",
              purpose: "any maskable",
            },
            {
              src: "/icons/icon-512.png",
              sizes: "512x512",
              type: "image/png",
              purpose: "any maskable",
            },
          ],
        },
        workbox: {
          skipWaiting: false,
          clientsClaim: false,
          cleanupOutdatedCaches: true,
          // Keep initial precache lean; diagrams/*.svg are cached lazily at runtime.
          globPatterns: ["**/*.{js,css,html,woff,woff2}", "icons/*.png"],
          globIgnores: ["diagrams/**"],
          navigateFallback: "/index.html",
          navigateFallbackDenylist: [/^\/api\//, /^\/uploads\//, /^\/robots\.txt$/, /^\/sitemap\.xml$/, /^\/llms\.txt$/],
          runtimeCaching: [
            {
              // Only cache unauthenticated same-origin public subject catalog metadata
              // (never personalized /api/subjects responses or /api/lessons/{id}).
              urlPattern: ({ url, request }) =>
                request.method === "GET" &&
                url.origin === self.location.origin &&
                !request.headers.get("authorization") &&
                !request.headers.get("x-client-session") &&
                !request.headers.get("x-client-session-id") &&
                !request.headers.get("cookie") &&
                url.pathname === "/api/subjects",
              handler: "NetworkFirst",
              options: {
                cacheName: "sagedawn-theory-api",
                networkTimeoutSeconds: 4,
                expiration: {
                  maxEntries: 30,
                  maxAgeSeconds: 24 * 60 * 60,
                },
                cacheableResponse: {
                  statuses: [200],
                },
                plugins: [
                  {
                    cacheWillUpdate: async ({ request, response }) => {
                      if (!response || response.status !== 200) return null;
                      if (
                        request.headers.get("authorization") ||
                        request.headers.get("x-client-session") ||
                        request.headers.get("x-client-session-id") ||
                        request.headers.get("cookie")
                      ) {
                        return null;
                      }
                      const cacheControl = (
                        response.headers.get("cache-control") || ""
                      ).toLowerCase();
                      if (
                        cacheControl.includes("no-store") ||
                        cacheControl.includes("private")
                      ) {
                        return null;
                      }
                      return response;
                    },
                  },
                ],
              },
            },
            {
              urlPattern: ({ url, request }) =>
                request.method === "GET" &&
                url.pathname.startsWith("/diagrams/") &&
                url.pathname.toLowerCase().endsWith(".svg"),
              handler: "CacheFirst",
              options: {
                cacheName: "sagedawn-diagrams",
                expiration: {
                  maxEntries: 150,
                  maxAgeSeconds: 30 * 24 * 60 * 60,
                },
                cacheableResponse: {
                  statuses: [200],
                },
              },
            },
            {
              urlPattern: ({ url, request }) => {
                if (request.method !== "GET") return false;
                let candidate = url.pathname;
                for (let pass = 0; pass < 8; pass += 1) {
                  let decoded: string;
                  try {
                    decoded = decodeURIComponent(candidate);
                  } catch {
                    return false;
                  }
                  if (decoded === candidate) break;
                  candidate = decoded;
                  if (pass === 7) return false;
                }
                const normalized = candidate.toLowerCase().replace(/^\/+/, "/");
                const rawLower = url.pathname.toLowerCase().replace(/^\/+/, "/");
                if (
                  normalized.startsWith("/api/") ||
                  normalized === "/api" ||
                  normalized.startsWith("/uploads/") ||
                  normalized === "/uploads" ||
                  rawLower.startsWith("/api/") ||
                  rawLower.startsWith("/uploads/")
                ) {
                  return false;
                }
                return /\.(png|webp|avif|jpe?g|svg)$/i.test(normalized);
              },
              handler: "CacheFirst",
              options: {
                cacheName: "sagedawn-images",
                expiration: {
                  maxEntries: 120,
                  maxAgeSeconds: 30 * 24 * 60 * 60,
                },
                cacheableResponse: {
                  statuses: [200],
                },
              },
            },
          ],
        },
      }),
    ],
    build: {
      rollupOptions: {
        output: {
          manualChunks(id) {
            if (id.includes("node_modules/three")) return "vendor-three";
            if (id.includes("node_modules/katex")) return "vendor-katex";
            if (id.includes("node_modules/lucide-react")) return "vendor-icons";
            if (id.includes("node_modules/react")) return "vendor-react";
          },
        },
      },
    },
    server: {
      host: true,
      port: 5173,
      proxy: {
        "/api": {
          target: proxyTarget,
          changeOrigin: true,
        },
        "/uploads": {
          target: proxyTarget,
          changeOrigin: true,
        },
      },
    },
    preview: {
      host: true,
      port: 4173,
      proxy: {
        "/api": {
          target: proxyTarget,
          changeOrigin: true,
        },
        "/uploads": {
          target: proxyTarget,
          changeOrigin: true,
        },
      },
    },
  };
});
