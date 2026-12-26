import "@testing-library/jest-dom/vitest";
import { afterAll, afterEach, vi } from "vitest";
import { cleanup } from "@testing-library/react";

// In-memory BroadcastChannel stub so Node 22 never keeps native MessagePort handles open.
const channelRegistry = new Map<string, Set<MockBroadcastChannel>>();

class MockBroadcastChannel {
  readonly name: string;
  onmessage: ((event: MessageEvent) => void) | null = null;
  onmessageerror: ((event: MessageEvent) => void) | null = null;
  private closed = false;
  private listeners = new Map<string, Set<EventListenerOrEventListenerObject>>();

  constructor(name: string) {
    this.name = name;
    let peers = channelRegistry.get(name);
    if (!peers) {
      peers = new Set();
      channelRegistry.set(name, peers);
    }
    peers.add(this);
  }

  postMessage(data: unknown): void {
    if (this.closed) return;
    const peers = channelRegistry.get(this.name);
    if (!peers) return;
    const event = { data, type: "message", target: this } as unknown as MessageEvent;
    for (const peer of peers) {
      if (peer === this || peer.closed) continue;
      peer.onmessage?.(event);
      const set = peer.listeners.get("message");
      if (set) {
        for (const listener of set) {
          if (typeof listener === "function") {
            listener(event);
          } else {
            listener.handleEvent(event);
          }
        }
      }
    }
  }

  addEventListener(type: string, listener: EventListenerOrEventListenerObject): void {
    let set = this.listeners.get(type);
    if (!set) {
      set = new Set();
      this.listeners.set(type, set);
    }
    set.add(listener);
  }

  removeEventListener(type: string, listener: EventListenerOrEventListenerObject): void {
    this.listeners.get(type)?.delete(listener);
  }

  dispatchEvent(_event: Event): boolean {
    return true;
  }

  close(): void {
    this.closed = true;
    this.listeners.clear();
    const peers = channelRegistry.get(this.name);
    if (peers) {
      peers.delete(this);
      if (peers.size === 0) {
        channelRegistry.delete(this.name);
      }
    }
  }
}

vi.stubGlobal("BroadcastChannel", MockBroadcastChannel);

if (typeof window !== "undefined") {
  if (typeof window.matchMedia !== "function") {
    Object.defineProperty(window, "matchMedia", {
      writable: true,
      configurable: true,
      value: (query: string): MediaQueryList => ({
        matches: false,
        media: query,
        onchange: null,
        addListener: vi.fn(),
        removeListener: vi.fn(),
        addEventListener: vi.fn(),
        removeEventListener: vi.fn(),
        dispatchEvent: vi.fn(() => false),
      }),
    });
  }

  if (typeof window.ResizeObserver !== "function") {
    class MockResizeObserver {
      observe(): void {}
      unobserve(): void {}
      disconnect(): void {}
    }
    Object.defineProperty(window, "ResizeObserver", {
      writable: true,
      configurable: true,
      value: MockResizeObserver,
    });
    vi.stubGlobal("ResizeObserver", MockResizeObserver);
  }

  if (typeof window.IntersectionObserver !== "function") {
    class MockIntersectionObserver {
      readonly root = null;
      readonly rootMargin = "";
      readonly thresholds: readonly number[] = [];
      observe(): void {}
      unobserve(): void {}
      disconnect(): void {}
      takeRecords(): IntersectionObserverEntry[] {
        return [];
      }
    }
    Object.defineProperty(window, "IntersectionObserver", {
      writable: true,
      configurable: true,
      value: MockIntersectionObserver,
    });
    vi.stubGlobal("IntersectionObserver", MockIntersectionObserver);
  }
}

afterEach(() => {
  cleanup();
  if (typeof window !== "undefined") {
    window.localStorage.clear();
    window.sessionStorage.clear();
  }
});

afterAll(() => {
  for (const peers of channelRegistry.values()) {
    for (const ch of [...peers]) {
      ch.close();
    }
  }
  channelRegistry.clear();
});
