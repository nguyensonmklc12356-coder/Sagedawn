import type { GeometryParseResponse } from "../types";
import { ApiRequestOptions, GEOMETRY_TIMEOUT_MS, apiFetch } from "./http";

export async function parseGeometryProblem(
  problemText: string,
  options?: ApiRequestOptions
): Promise<GeometryParseResponse> {
  return apiFetch<GeometryParseResponse>(
    "/api/geometry/parse",
    {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ problem_text: problemText }),
    },
    { timeoutMs: GEOMETRY_TIMEOUT_MS, ...options }
  );
}
