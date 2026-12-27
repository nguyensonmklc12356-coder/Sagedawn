import React, { useEffect, useState } from "react";
import { CheckCircle2, Download, HardDriveDownload, WifiOff } from "lucide-react";
import { fetchLessonDetail, fetchLessons, fetchSubjects } from "../api/client";
import { useLanguage } from "../context/LanguageContext";

interface BeforeInstallPromptEvent extends Event {
  prompt: () => Promise<void>;
  userChoice: Promise<{ outcome: "accepted" | "dismissed" }>;
}

interface PwaInstallPromptProps {
  compact?: boolean;
}

const OFFLINE_CACHE_FLAG = "sagedawn_offline_theory_cached";
const LEGACY_OFFLINE_CACHE_FLAG = "sagedown_offline_theory_cached";

function readOfflineCacheFlag(): boolean {
  try {
    let val = localStorage.getItem(OFFLINE_CACHE_FLAG);
    if (val === null) {
      const legacy = localStorage.getItem(LEGACY_OFFLINE_CACHE_FLAG);
      if (legacy !== null) {
        localStorage.setItem(OFFLINE_CACHE_FLAG, legacy);
        localStorage.removeItem(LEGACY_OFFLINE_CACHE_FLAG);
        val = legacy;
      }
    }
    return val === "1";
  } catch {
    return false;
  }
}

export const PwaInstallPrompt: React.FC<PwaInstallPromptProps> = ({ compact = false }) => {
  const { t } = useLanguage();
  const [deferredPrompt, setDeferredPrompt] = useState<BeforeInstallPromptEvent | null>(null);
  const [isInstalled, setIsInstalled] = useState(false);
  const [isOffline, setIsOffline] = useState<boolean>(() =>
    typeof navigator !== "undefined" ? !navigator.onLine : false
  );
  const [caching, setCaching] = useState(false);
  const [progress, setProgress] = useState<{ done: number; total: number }>({ done: 0, total: 0 });
  const [cachedReady, setCachedReady] = useState<boolean>(() => readOfflineCacheFlag());
  const [cacheError, setCacheError] = useState<string | null>(null);

  useEffect(() => {
    const onBeforeInstall = (e: Event) => {
      e.preventDefault();
      setDeferredPrompt(e as BeforeInstallPromptEvent);
    };
    const onAppInstalled = () => {
      setIsInstalled(true);
      setDeferredPrompt(null);
    };
    const onOnline = () => setIsOffline(false);
    const onOffline = () => setIsOffline(true);

    window.addEventListener("beforeinstallprompt", onBeforeInstall);
    window.addEventListener("appinstalled", onAppInstalled);
    window.addEventListener("online", onOnline);
    window.addEventListener("offline", onOffline);

    if (window.matchMedia?.("(display-mode: standalone)").matches) {
      setIsInstalled(true);
    }

    return () => {
      window.removeEventListener("beforeinstallprompt", onBeforeInstall);
      window.removeEventListener("appinstalled", onAppInstalled);
      window.removeEventListener("online", onOnline);
      window.removeEventListener("offline", onOffline);
    };
  }, []);

  const handleInstall = async () => {
    if (!deferredPrompt) return;
    await deferredPrompt.prompt();
    const choice = await deferredPrompt.userChoice;
    if (choice.outcome === "accepted") {
      setIsInstalled(true);
    }
    setDeferredPrompt(null);
  };

  const handlePrefetchOffline = async () => {
    if (caching) return;
    setCaching(true);
    setCacheError(null);
    try {
      await fetchSubjects("all", "ALL");
      const allLessons = await fetchLessons({ grade: "all", book: "ALL" });
      const total = allLessons.length;
      setProgress({ done: 0, total });

      const batchSize = 6;
      let done = 0;
      for (let i = 0; i < allLessons.length; i += batchSize) {
        const batch = allLessons.slice(i, i + batchSize);
        await Promise.all(
          batch.map((lesson) =>
            fetchLessonDetail(lesson.id, true).catch(() => null)
          )
        );
        done += batch.length;
        setProgress({ done: Math.min(done, total), total });
      }

      setCachedReady(true);
      try {
        localStorage.setItem(OFFLINE_CACHE_FLAG, "1");
      } catch {
        // ignore storage error
      }
    } catch (err) {
      setCacheError(err instanceof Error ? err.message : "Không thể tải dữ liệu offline");
    } finally {
      setCaching(false);
    }
  };

  if (compact) {
    return (
      <div className="flex items-center gap-1.5">
        {isOffline && (
          <span
            title="Chế độ ngoại tuyến (Offline)"
            className="hidden sm:inline-flex items-center gap-1 px-2.5 py-1 rounded-full bg-amber-100 border border-amber-300 text-amber-900 text-[11px] font-bold"
          >
            <WifiOff className="w-3 h-3" />
            Offline
          </span>
        )}
        {deferredPrompt && !isInstalled && (
          <button
            type="button"
            onClick={() => void handleInstall()}
            className="hidden md:inline-flex items-center gap-1.5 px-3 py-1.5 rounded-full bg-indigo-600 hover:bg-indigo-700 text-white text-xs font-bold shadow-xs"
          >
            <Download className="w-3.5 h-3.5" />
            {t("Cài đặt App", "Install App")}
          </button>
        )}
      </div>
    );
  }

  return (
    <div className="rounded-2xl border border-indigo-100 bg-indigo-50/60 p-3.5 space-y-2.5">
      <div className="flex items-center justify-between gap-2 flex-wrap">
        <div className="flex items-center gap-2 min-w-0">
          <HardDriveDownload className="w-4 h-4 text-indigo-600 shrink-0" />
          <div className="min-w-0">
            <div className="text-xs font-bold text-slate-900">
              {t("Ứng dụng PWA & Học Offline (kho bài học + KaTeX)", "PWA App & Offline Cache (Lesson Library + KaTeX)")}
            </div>
            <div className="text-[11px] text-slate-600">
              {cachedReady
                ? t("Đã lưu kho bài lý thuyết & công thức KaTeX vào bộ nhớ ngoại tuyến.", "Lesson library & KaTeX formulas cached for offline study.")
                : t("Lưu trước toàn bộ kho bài lý thuyết để ôn tập không cần Internet.", "Pre-download the lesson library for offline study.")}
            </div>
          </div>
        </div>

        {cachedReady && !caching && (
          <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded-full bg-emerald-100 text-emerald-800 text-[10px] font-bold">
            <CheckCircle2 className="w-3 h-3" />
            {t("Sẵn sàng Offline", "Offline Ready")}
          </span>
        )}
      </div>

      {caching && progress.total > 0 && (
        <div className="space-y-1">
          <div className="w-full h-2 rounded-full bg-white overflow-hidden border border-indigo-100">
            <div
              className="h-full bg-gradient-to-r from-indigo-600 to-sky-500 transition-all"
              style={{ width: `${Math.round((progress.done / progress.total) * 100)}%` }}
            />
          </div>
          <div className="text-[11px] font-mono-num text-indigo-700">
            Đang tải {progress.done}/{progress.total} bài học...
          </div>
        </div>
      )}

      {cacheError && (
        <div className="text-[11px] text-rose-600 font-medium">{cacheError}</div>
      )}

      <div className="flex flex-wrap items-center gap-2">
        <button
          type="button"
          disabled={caching || isOffline}
          onClick={() => void handlePrefetchOffline()}
          className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-indigo-600 hover:bg-indigo-700 text-white text-xs font-bold disabled:opacity-50"
        >
          <HardDriveDownload className="w-3.5 h-3.5" />
          {caching
            ? "Đang đồng bộ..."
            : cachedReady
              ? "Cập nhật kho bài học offline"
              : "Tải offline kho bài học"}
        </button>

        {deferredPrompt && !isInstalled && (
          <button
            type="button"
            onClick={() => void handleInstall()}
            className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-white hover:bg-slate-50 border border-indigo-200 text-indigo-700 text-xs font-bold"
          >
            <Download className="w-3.5 h-3.5" />
            Cài đặt lên thiết bị
          </button>
        )}
      </div>
    </div>
  );
};
