import React, { useEffect, useState } from "react";
import { ChevronDown, ChevronUp, Eye, Maximize2, Minimize2, SlidersHorizontal, X } from "lucide-react";

interface MobileLabShellProps {
  /** Top toolbar (mode selectors, play/pause, reset, telemetry) */
  toolbar: React.ReactNode;
  /** Optional physics interpretation strip */
  strip?: React.ReactNode;
  /** Primary 2D Canvas or 3D WebGL viewport (kept continuously mounted) */
  viewport: React.ReactNode;
  /** Desktop height class for the viewport wrapper (default "lg:h-[400px]") */
  desktopViewportHeightClass?: string;
  /** Parameter sliders & control inputs */
  controls: React.ReactNode;
  /** Optional secondary info (live analysis, data tables, SimulationLegend) */
  extra?: React.ReactNode;
  /** Label for the mobile controls tab / bottom sheet */
  controlsLabel?: string;
}

export const MobileLabShell: React.FC<MobileLabShellProps> = ({
  toolbar,
  strip,
  viewport,
  desktopViewportHeightClass = "lg:h-[400px]",
  controls,
  extra,
  controlsLabel = "Thông số & Điều khiển",
}) => {
  const [mobileTab, setMobileTab] = useState<"canvas" | "controls">("canvas");
  const [sheetOpen, setSheetOpen] = useState(false);
  const [isFullscreen, setIsFullscreen] = useState(false);

  // Trigger resize event so Three.js / ResizeObserver canvases adapt when toggling fullscreen or tabs
  useEffect(() => {
    const id = window.setTimeout(() => {
      window.dispatchEvent(new Event("resize"));
    }, 60);
    return () => window.clearTimeout(id);
  }, [mobileTab, sheetOpen, isFullscreen]);

  const showCanvasOnMobile = mobileTab === "canvas" || isFullscreen;
  const showControlsInlineMobile = mobileTab === "controls" && !isFullscreen;
  const showBottomSheetMobile = mobileTab === "canvas" && sheetOpen && !isFullscreen;

  return (
    <div className="flex flex-col bg-white min-w-0">
      {/* Toolbar */}
      <div className="min-w-0">{toolbar}</div>

      {/* Mobile Tab Switcher + Bottom Sheet Trigger (< lg only) */}
      {!isFullscreen && (
        <div className="lg:hidden px-2.5 py-2 border-b border-slate-200 bg-slate-100/90 flex flex-wrap items-center justify-between gap-2 min-w-0">
          <div className="inline-flex flex-wrap rounded-xl bg-white border border-slate-200 p-0.5 gap-0.5 min-w-0 max-w-full">
            <button
              type="button"
              onClick={() => {
                setMobileTab("canvas");
              }}
              className={`inline-flex items-center gap-1 px-2.5 py-1.5 rounded-lg text-[11px] font-bold transition-colors min-w-0 ${
                mobileTab === "canvas"
                  ? "bg-indigo-600 text-white shadow-2xs"
                  : "text-slate-600 hover:text-slate-900"
              }`}
            >
              <Eye className="w-3.5 h-3.5 shrink-0" />
              <span className="truncate">Mô phỏng</span>
            </button>
            <button
              type="button"
              onClick={() => {
                setSheetOpen(false);
                setMobileTab("controls");
              }}
              className={`inline-flex items-center gap-1 px-2.5 py-1.5 rounded-lg text-[11px] font-bold transition-colors min-w-0 ${
                mobileTab === "controls"
                  ? "bg-indigo-600 text-white shadow-2xs"
                  : "text-slate-600 hover:text-slate-900"
              }`}
            >
              <SlidersHorizontal className="w-3.5 h-3.5 shrink-0" />
              <span className="truncate">{controlsLabel}</span>
            </button>
          </div>

          <div className="flex items-center gap-1.5 shrink-0">
            {mobileTab === "canvas" && (
              <button
                type="button"
                onClick={() => setSheetOpen((v) => !v)}
                className={`inline-flex items-center gap-1 px-2.5 py-1.5 rounded-xl border text-[11px] font-bold transition-colors ${
                  sheetOpen
                    ? "bg-slate-900 text-white border-slate-900"
                    : "bg-white text-indigo-700 border-indigo-200"
                }`}
              >
                <SlidersHorizontal className="w-3 h-3" />
                <span>{sheetOpen ? "Ẩn bảng" : "Thông số"}</span>
                {sheetOpen ? <ChevronDown className="w-3 h-3" /> : <ChevronUp className="w-3 h-3" />}
              </button>
            )}
            <button
              type="button"
              onClick={() => setIsFullscreen(true)}
              aria-label="Toàn màn hình mô phỏng"
              className="p-1.5 rounded-xl bg-white border border-slate-200 text-slate-700 hover:bg-slate-50"
            >
              <Maximize2 className="w-3.5 h-3.5" />
            </button>
          </div>
        </div>
      )}

      {/* Optional Physics Interpretation Strip */}
      {strip && (
        <div className={`${showCanvasOnMobile ? "block" : "hidden lg:block"} min-w-0`}>
          {strip}
        </div>
      )}

      {/* Primary Viewport (always mounted in DOM to preserve WebGL/canvas context) */}
      <div
        className={
          isFullscreen
            ? "fixed inset-0 z-50 bg-slate-950 p-2 sm:p-4 flex flex-col gap-2"
            : `${showCanvasOnMobile ? "flex" : "hidden lg:flex"} flex-col relative max-lg:min-h-[300px] max-lg:h-[46vh] max-lg:max-h-[440px] lg:min-h-0 ${desktopViewportHeightClass} shrink-0 min-w-0`
        }
      >
        {isFullscreen && (
          <div className="flex items-center justify-between gap-2 px-2 py-1 text-white shrink-0">
            <span className="text-xs font-bold text-sky-300">Chế độ toàn màn hình mô phỏng</span>
            <button
              type="button"
              onClick={() => setIsFullscreen(false)}
              className="inline-flex items-center gap-1 px-3 py-1.5 rounded-xl bg-white/15 hover:bg-white/25 text-white text-xs font-bold"
            >
              <Minimize2 className="w-3.5 h-3.5" />
              Thu nhỏ
            </button>
          </div>
        )}

        <div className="relative flex-1 min-h-0 flex flex-col">
          {viewport}

          {/* Floating Desktop Fullscreen Button + Mobile Quick Bottom-Sheet Pill */}
          {!isFullscreen && (
            <button
              type="button"
              onClick={() => setIsFullscreen(true)}
              title="Mở toàn màn hình"
              className="hidden lg:inline-flex items-center gap-1 absolute bottom-3 right-3 z-20 px-2.5 py-1 rounded-lg bg-slate-900/75 hover:bg-slate-900 text-white text-[11px] font-semibold backdrop-blur-xs border border-white/15"
            >
              <Maximize2 className="w-3 h-3" />
              Toàn màn hình
            </button>
          )}
        </div>
      </div>

      {/* Controls & Extra: inline on desktop (>= lg) or mobile controls tab, or collapsible bottom-sheet on mobile */}
      {showBottomSheetMobile && (
        <div
          className="lg:hidden fixed inset-0 z-40 bg-slate-900/25 backdrop-blur-[1px]"
          onClick={() => setSheetOpen(false)}
          aria-hidden="true"
        />
      )}
      <div
        className={
          showBottomSheetMobile
            ? "lg:static lg:block fixed inset-x-0 bottom-0 z-50 max-h-[62vh] overflow-y-auto rounded-t-3xl bg-white border-t-2 border-indigo-200 pb-[calc(0.75rem+env(safe-area-inset-bottom))] shadow-[0_-16px_40px_rgba(15,23,42,0.28)]"
            : showControlsInlineMobile
              ? "block min-w-0"
              : "hidden lg:block min-w-0"
        }
      >
        {showBottomSheetMobile && (
          <div className="sticky top-0 z-10 bg-white/95 backdrop-blur-xs px-4 py-2.5 border-b border-indigo-100 flex items-center justify-between">
            <div className="flex items-center gap-2">
              <span className="w-8 h-1 rounded-full bg-slate-300 inline-block lg:hidden" />
              <span className="text-xs font-extrabold text-indigo-800">{controlsLabel}</span>
            </div>
            <button
              type="button"
              onClick={() => setSheetOpen(false)}
              className="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg bg-slate-100 hover:bg-slate-200 text-slate-700 text-[11px] font-bold"
            >
              <X className="w-3.5 h-3.5" />
              Thu gọn
            </button>
          </div>
        )}

        {controls}
        {extra}
      </div>
    </div>
  );
};
