import { describe, expect, it } from "vitest";
import { describeWaterProbe, snapWaterProbePosition } from "./constants";

describe("water interference probe", () => {
  it("distinguishes a nearby fringe from an extremum in both phase settings", () => {
    for (const inverted of [false, true]) {
      const max = inverted ? "tiểu" : "đại";
      const min = inverted ? "đại" : "tiểu";
      expect(describeWaterProbe(2.4, inverted)).toBe("Gần cực " + min);
      expect(describeWaterProbe(2.5, inverted)).toBe("Cực " + min);
      expect(describeWaterProbe(2.02, inverted)).toBe("Gần cực " + max);
      expect(describeWaterProbe(2, inverted)).toBe("Cực " + max);
      expect(describeWaterProbe(2.25, inverted)).toBe("Trung gian");
    }
  });

  it("snaps onto a reachable fringe, including near the viewport edge", () => {
    for (const target of ["max", "min"] as const) {
      for (const oppositePhase of [true, false]) {
        for (const y of [0, 3, 20, 80]) {
          for (const x of [-11.9, 0, 11.9]) {
            const distance = (x: number, source: number, y: number) => Math.hypot(x - source, y);
            const snap = snapWaterProbePosition({
              target, oppositePhase, probeMYCm: y, spanXCm: 26, srcSepCm: 10, waterLambdaCm: 2.4,
              d1Cm: distance(x, -5, y), d2Cm: distance(x, 5, y),
            })!;
            expect(snap.xNorm).toBeGreaterThanOrEqual(0.05);
            expect(snap.xNorm).toBeLessThanOrEqual(0.95);
            const snappedX = (snap.xNorm - 0.5) * 26;
            const snappedY = snap.centeredY ? 0 : y;
            const ratio = Math.abs(distance(snappedX, -5, snappedY) - distance(snappedX, 5, snappedY)) / 2.4;
            expect(describeWaterProbe(ratio, oppositePhase)).toBe(target === "min" ? "Cực tiểu" : "Cực đại");
          }
        }
      }
    }
  });
});
