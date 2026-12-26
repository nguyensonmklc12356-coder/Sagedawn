import React from "react";
import { Image as ImageIcon, X, ZoomIn, ZoomOut } from "lucide-react";
import { MathText } from "../MathText";
import type { LightboxState } from "./useLessonTheoryReader";

interface LessonLightboxModalProps {
  lessonTitle: string;
  lightbox: LightboxState;
  zoomed: boolean;
  onToggleZoom: () => void;
  onClose: () => void;
}

export const LessonLightboxModal: React.FC<LessonLightboxModalProps> = ({
  lessonTitle,
  lightbox,
  zoomed,
  onToggleZoom,
  onClose,
}) => (
  <div
    role="dialog"
    aria-modal="true"
    aria-label="Phóng to sơ đồ trực quan"
    onClick={onClose}
    className="fixed inset-0 z-50 bg-[#070B1E]/85 backdrop-blur-md flex items-center justify-center p-3 sm:p-6"
  >
    <div
      onClick={(e) => e.stopPropagation()}
      className="relative max-w-5xl w-full max-h-[92vh] rounded-3xl bg-white border border-indigo-200/80 shadow-2xl overflow-hidden flex flex-col animate-slide-enter"
    >
      <div className="flex items-center justify-between gap-3 px-4 sm:px-5 py-3 border-b border-indigo-100 bg-gradient-to-r from-[#F7FAFF] via-white to-[#EEF4FF]">
        <div className="flex items-center gap-2 min-w-0">
          <span className="inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full bg-indigo-50 border border-indigo-200/80 text-[11px] font-bold text-indigo-700 shrink-0">
            <ImageIcon className="w-3.5 h-3.5" />
            Sơ đồ trực quan
          </span>
          <span className="hidden sm:inline text-xs font-semibold text-slate-500 truncate">
            {lessonTitle}
          </span>
        </div>

        <div className="flex items-center gap-2 shrink-0">
          <button
            type="button"
            onClick={onToggleZoom}
            className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-full bg-white hover:bg-indigo-50 border border-indigo-200 text-xs font-bold text-[#0F2152] transition-colors"
          >
            {zoomed ? (
              <>
                <ZoomOut className="w-3.5 h-3.5 text-indigo-600" />
                Thu vừa khung
              </>
            ) : (
              <>
                <ZoomIn className="w-3.5 h-3.5 text-indigo-600" />
                Phóng đại 150%
              </>
            )}
          </button>
          <button
            type="button"
            onClick={onClose}
            aria-label="Đóng xem ảnh (ESC)"
            className="inline-flex items-center gap-1 px-2.5 py-1.5 rounded-full bg-slate-100 hover:bg-rose-50 hover:text-rose-700 text-slate-700 text-xs font-bold transition-colors"
          >
            <X className="w-4 h-4" />
            <span className="hidden sm:inline">Đóng</span>
          </button>
        </div>
      </div>

      <div
        className="flex-1 overflow-auto p-4 sm:p-6 flex items-center justify-center"
        style={{
          backgroundColor: "#fafcff",
          backgroundImage: "radial-gradient(rgba(79,70,229,0.14) 1px, transparent 1px)",
          backgroundSize: "18px 18px",
        }}
      >
        <img
          src={lightbox.src}
          alt={lightbox.caption || "Sơ đồ trực quan"}
          onClick={onToggleZoom}
          className={`rounded-xl transition-all duration-200 select-none ${
            zoomed
              ? "w-[140%] max-w-none h-auto cursor-zoom-out"
              : lightbox.src.toLowerCase().split("?")[0].endsWith(".svg")
                ? "w-full max-w-[920px] max-h-[72vh] h-auto object-contain cursor-zoom-in"
                : "max-h-[72vh] w-auto max-w-full h-auto object-contain cursor-zoom-in"
          }`}
        />
      </div>

      {lightbox.caption && (
        <div className="px-4 sm:px-6 py-3 border-t border-indigo-100 bg-white text-center text-xs sm:text-sm text-slate-700 leading-relaxed">
          <MathText text={lightbox.caption} inline className="!text-xs sm:!text-sm text-slate-700" />
        </div>
      )}
    </div>
  </div>
);
