import React from "react";
import { AlertTriangle, RefreshCw, RotateCcw } from "lucide-react";

export const CHUNK_RELOAD_GUARD_KEY = "sagedawn_preload_reload_ts";
const DEFAULT_RELOAD_COOLDOWN_MS = 15_000;

const CHUNK_ERROR_PATTERNS: RegExp[] = [
  /ChunkLoadError/i,
  /Failed to fetch dynamically imported module/i,
  /Importing a module script failed/i,
  /Loading chunk [\d]+ failed/i,
  /error loading dynamically imported module/i,
];

export function isChunkLoadError(error: unknown): boolean {
  if (!error) return false;
  if (typeof error === "string") {
    return CHUNK_ERROR_PATTERNS.some((re) => re.test(error));
  }
  if (typeof error === "object") {
    const candidate = error as { name?: unknown; message?: unknown };
    if (typeof candidate.name === "string" && candidate.name === "ChunkLoadError") {
      return true;
    }
    if (
      typeof candidate.message === "string" &&
      CHUNK_ERROR_PATTERNS.some((re) => re.test(candidate.message as string))
    ) {
      return true;
    }
  }
  return false;
}

/**
 * Triggers a single page reload on dynamic chunk/preload failure.
 * Uses sessionStorage timestamp to prevent infinite reload loops.
 */
export function reloadOnceForChunkError(cooldownMs = DEFAULT_RELOAD_COOLDOWN_MS): boolean {
  if (typeof window === "undefined") return false;
  const now = Date.now();
  try {
    const rawPrev = window.sessionStorage.getItem(CHUNK_RELOAD_GUARD_KEY);
    if (rawPrev) {
      const prev = Number(rawPrev);
      if (Number.isFinite(prev) && now - prev < cooldownMs) {
        return false;
      }
    }
    window.sessionStorage.setItem(CHUNK_RELOAD_GUARD_KEY, String(now));
  } catch {
    // If sessionStorage is unavailable, avoid risking an infinite reload loop
    return false;
  }
  window.location.reload();
  return true;
}

export interface ErrorBoundaryFallbackProps {
  error: Error;
  isChunkError: boolean;
  reset: () => void;
  reload: () => void;
}

export interface ErrorBoundaryProps {
  children: React.ReactNode;
  name?: string;
  resetKey?: string | number;
  compact?: boolean;
  fallback?: React.ReactNode | ((props: ErrorBoundaryFallbackProps) => React.ReactNode);
  onReset?: () => void;
}

interface ErrorBoundaryState {
  hasError: boolean;
  error: Error | null;
}

export class ErrorBoundary extends React.Component<ErrorBoundaryProps, ErrorBoundaryState> {
  constructor(props: ErrorBoundaryProps) {
    super(props);
    this.state = { hasError: false, error: null };
  }

  static getDerivedStateFromError(error: Error): ErrorBoundaryState {
    return { hasError: true, error };
  }

  componentDidCatch(_error: Error, _errorInfo: React.ErrorInfo): void {
    // Intentionally omit stack traces from user UI and avoid noisy production console logs.
  }

  componentDidUpdate(prevProps: ErrorBoundaryProps): void {
    if (this.state.hasError && prevProps.resetKey !== this.props.resetKey) {
      this.setState({ hasError: false, error: null });
    }
  }

  private handleReset = (): void => {
    this.setState({ hasError: false, error: null });
    this.props.onReset?.();
  };

  private handleReload = (): void => {
    if (typeof window !== "undefined") {
      window.location.reload();
    }
  };

  render(): React.ReactNode {
    if (!this.state.hasError || !this.state.error) {
      return this.props.children;
    }

    const chunkError = isChunkLoadError(this.state.error);
    if (typeof this.props.fallback === "function") {
      return this.props.fallback({
        error: this.state.error,
        isChunkError: chunkError,
        reset: this.handleReset,
        reload: this.handleReload,
      });
    }
    if (this.props.fallback !== undefined) {
      return this.props.fallback;
    }

    const isCompact = Boolean(this.props.compact);
    const title = chunkError
      ? "Phiên bản ứng dụng vừa được cập nhật"
      : isCompact
      ? "Không thể hiển thị mô phỏng này"
      : "Đã xảy ra sự cố khi hiển thị trang";
    const description = chunkError
      ? "Không thể tải mô-đun mới nhất do bộ nhớ đệm hoặc kết nối mạng bị gián đoạn. Hãy thử lại hoặc tải lại trang để cập nhật."
      : isCompact
      ? "Mô-đun phòng Lab gặp lỗi ngoài dự kiến. Nội dung bài học của bạn vẫn được giữ an toàn."
      : "Ứng dụng đã chặn sự cố để không ảnh hưởng tới phần còn lại. Bạn có thể thử hiển thị lại hoặc tải lại trang.";

    return (
      <div
        role="alert"
        aria-live="assertive"
        data-error-boundary={this.props.name || "default"}
        className={
          isCompact
            ? "flex-1 flex items-center justify-center p-5 bg-slate-50/70"
            : "max-w-xl mx-auto w-full px-4 py-10 sm:py-16"
        }
      >
        <div
          className={`w-full rounded-3xl glass-card-3d text-center space-y-4 ${
            isCompact ? "max-w-md p-6" : "p-7 sm:p-9"
          }`}
        >
          <div className="w-12 h-12 rounded-2xl bg-gradient-to-br from-amber-50 to-rose-50 border border-amber-200/80 text-amber-600 flex items-center justify-center mx-auto shadow-2xs">
            <AlertTriangle className="w-6 h-6" />
          </div>
          <div className="space-y-1.5">
            <h2 className="font-display font-extrabold text-base sm:text-lg text-[#0F2152]">
              {title}
            </h2>
            <p className="text-xs sm:text-sm text-slate-600 leading-relaxed">
              {description}
            </p>
          </div>
          <div className="flex flex-wrap items-center justify-center gap-2.5 pt-1">
            <button
              type="button"
              onClick={this.handleReset}
              className="inline-flex items-center gap-1.5 px-4 py-2 rounded-xl bg-white hover:bg-slate-50 border border-indigo-200 text-indigo-700 text-xs font-bold shadow-xs transition-colors"
            >
              <RotateCcw className="w-3.5 h-3.5" />
              Thử lại
            </button>
            <button
              type="button"
              onClick={this.handleReload}
              className="inline-flex items-center gap-1.5 px-4 py-2 rounded-xl bg-gradient-to-r from-[#5B4CE6] to-[#2563EB] hover:brightness-105 text-white text-xs font-bold shadow-md transition-all"
            >
              <RefreshCw className="w-3.5 h-3.5" />
              Tải lại trang
            </button>
          </div>
        </div>
      </div>
    );
  }
}
