import { describe, expect, it } from "vitest";
import { bucket } from "./bucket";

// M0-05 sample: replaced by MurmurHash3 bucketing and the shared vectors in spec/ (M2).
describe("bucket", () => {
  it("is stable and in range", () => {
    const b = bucket("visitor-1", 100);
    expect(b).toBe(bucket("visitor-1", 100));
    expect(b).toBeGreaterThanOrEqual(0);
    expect(b).toBeLessThan(100);
  });
});
