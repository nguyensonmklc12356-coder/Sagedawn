/// <reference types="vite/client" />

interface ImportMetaEnv {
  /** Optional API origin override; leave empty to use same-origin / Vite proxy. */
  readonly VITE_API_BASE_URL?: string;
}

interface ImportMeta {
  readonly env: ImportMetaEnv;
}
