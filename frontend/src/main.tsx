import React from "react";
import ReactDOM from "react-dom/client";
import App from "./App";
import { ErrorBoundary, reloadOnceForChunkError } from "./components/ErrorBoundary";
import "./index.css";

window.addEventListener("vite:preloadError", (event) => {
  if (reloadOnceForChunkError()) {
    event.preventDefault();
  }
});

ReactDOM.createRoot(document.getElementById("root")!).render(
  <React.StrictMode>
    <ErrorBoundary name="root">
      <App />
    </ErrorBoundary>
  </React.StrictMode>
);
