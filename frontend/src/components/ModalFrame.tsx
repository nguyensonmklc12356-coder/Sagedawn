import React, { createContext, useContext, useEffect, useRef } from "react";

const FOCUSABLE_SELECTOR = [
  "a[href]",
  "area[href]",
  "button:not([disabled])",
  'input:not([disabled]):not([type="hidden"])',
  "select:not([disabled])",
  "textarea:not([disabled])",
  "iframe",
  '[tabindex]:not([tabindex="-1"])',
].join(",");

const ModalDepthContext = createContext<number>(0);

interface OpenModalEntry {
  token: symbol;
  depth: number;
  order: number;
}

// Track nested modal depth and mount order so Escape only dismisses the topmost dialog,
// including when nested ModalFrames mount simultaneously (React runs child effects first).
const openModalStack: OpenModalEntry[] = [];
let nextModalOrder = 0;

function isTopmostModal(token: symbol): boolean {
  let top: OpenModalEntry | null = null;
  for (const entry of openModalStack) {
    if (
      !top ||
      entry.depth > top.depth ||
      (entry.depth === top.depth && entry.order > top.order)
    ) {
      top = entry;
    }
  }
  return top?.token === token;
}

function getFocusableElements(container: HTMLElement): HTMLElement[] {
  const candidates = Array.from(
    container.querySelectorAll<HTMLElement>(FOCUSABLE_SELECTOR)
  );
  return candidates.filter((el) => {
    if (el.hasAttribute("disabled")) return false;
    if (el.getAttribute("aria-hidden") === "true") return false;
    return el.offsetParent !== null || el === document.activeElement;
  });
}

export interface ModalFrameProps {
  isOpen?: boolean;
  onClose: () => void;
  ariaLabelledBy?: string;
  ariaLabel?: string;
  closeOnBackdrop?: boolean;
  closeOnEscape?: boolean;
  backdropClassName?: string;
  panelClassName?: string;
  backdropTestId?: string;
  panelTestId?: string;
  initialFocusRef?: React.RefObject<HTMLElement | null>;
  children: React.ReactNode;
}

export const ModalFrame: React.FC<ModalFrameProps> = ({
  isOpen = true,
  onClose,
  ariaLabelledBy,
  ariaLabel,
  closeOnBackdrop = true,
  closeOnEscape = true,
  backdropClassName = "fixed inset-0 z-50 bg-slate-900/60 backdrop-blur-xs flex items-center justify-center p-4 overflow-y-auto",
  panelClassName = "w-full max-w-md rounded-3xl bg-white border border-indigo-100 shadow-2xl p-6",
  backdropTestId,
  panelTestId,
  initialFocusRef,
  children,
}) => {
  const depth = useContext(ModalDepthContext);
  const panelRef = useRef<HTMLDivElement | null>(null);
  const onCloseRef = useRef(onClose);
  onCloseRef.current = onClose;
  const closeOnEscapeRef = useRef(closeOnEscape);
  closeOnEscapeRef.current = closeOnEscape;
  const initialFocusRefRef = useRef(initialFocusRef);
  initialFocusRefRef.current = initialFocusRef;

  useEffect(() => {
    if (!isOpen) return;

    const modalToken = Symbol("modal");
    nextModalOrder += 1;
    openModalStack.push({ token: modalToken, depth, order: nextModalOrder });
    const previouslyFocused =
      document.activeElement instanceof HTMLElement ? document.activeElement : null;

    const focusTimer = window.requestAnimationFrame(() => {
      const panel = panelRef.current;
      if (!panel) return;
      const targetRef = initialFocusRefRef.current;
      if (targetRef?.current && panel.contains(targetRef.current)) {
        targetRef.current.focus();
        return;
      }
      if (panel.contains(document.activeElement)) return;
      const focusable = getFocusableElements(panel);
      if (focusable.length > 0) {
        focusable[0].focus();
      } else {
        panel.focus();
      }
    });

    const handleKeyDown = (event: KeyboardEvent) => {
      if (!isTopmostModal(modalToken)) return;

      if (event.key === "Escape" && closeOnEscapeRef.current) {
        event.preventDefault();
        event.stopPropagation();
        onCloseRef.current();
        return;
      }

      if (event.key !== "Tab") return;
      const panel = panelRef.current;
      if (!panel) return;
      const focusable = getFocusableElements(panel);
      if (focusable.length === 0) {
        event.preventDefault();
        panel.focus();
        return;
      }

      const first = focusable[0];
      const last = focusable[focusable.length - 1];
      const active = document.activeElement as HTMLElement | null;

      if (event.shiftKey) {
        if (!active || active === first || !panel.contains(active)) {
          event.preventDefault();
          last.focus();
        }
      } else if (!active || active === last || !panel.contains(active)) {
        event.preventDefault();
        first.focus();
      }
    };

    document.addEventListener("keydown", handleKeyDown);
    return () => {
      window.cancelAnimationFrame(focusTimer);
      document.removeEventListener("keydown", handleKeyDown);
      const idx = openModalStack.findIndex((entry) => entry.token === modalToken);
      if (idx !== -1) openModalStack.splice(idx, 1);
      if (previouslyFocused && previouslyFocused.isConnected) {
        previouslyFocused.focus();
      }
    };
  }, [isOpen, depth]);

  if (!isOpen) return null;

  return (
    <div
      data-testid={backdropTestId}
      className={backdropClassName}
      onClick={(e) => {
        if (closeOnBackdrop && e.target === e.currentTarget) {
          onClose();
        }
      }}
    >
      <div
        ref={panelRef}
        role="dialog"
        aria-modal="true"
        aria-labelledby={ariaLabelledBy}
        aria-label={ariaLabelledBy ? undefined : ariaLabel}
        tabIndex={-1}
        data-testid={panelTestId}
        className={`${panelClassName} focus:outline-none`}
      >
        <ModalDepthContext.Provider value={depth + 1}>
          {children}
        </ModalDepthContext.Provider>
      </div>
    </div>
  );
};
