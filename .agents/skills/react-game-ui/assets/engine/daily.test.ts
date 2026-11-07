import { describe, expect, it } from "vitest";
import { dailyKey, dailyRng } from "./daily";

describe("daily helpers", () => {
  it("formats the key in the chosen time zone", () => {
    // 03:00 UTC on Nov 8 is still Nov 7 in New York.
    expect(dailyKey(new Date("2026-11-08T03:00:00Z"), "America/New_York")).toBe("2026-11-07");
    expect(dailyKey(new Date("2026-11-08T03:00:00Z"), "UTC")).toBe("2026-11-08");
  });

  it("gives the same sequence for the same game and date", () => {
    const date = new Date("2026-11-07T12:00:00Z");
    const a = dailyRng("demo", date);
    const b = dailyRng("demo", date);
    expect([a(), a(), a()]).toEqual([b(), b(), b()]);
  });

  it("gives different sequences for different dates", () => {
    const a = dailyRng("demo", new Date("2026-11-07T12:00:00Z"));
    const b = dailyRng("demo", new Date("2026-11-08T12:00:00Z"));
    expect(a()).not.toBe(b());
  });

  it("stays within [0, 1)", () => {
    const next = dailyRng("demo", new Date("2026-11-07T12:00:00Z"));
    for (let i = 0; i < 1000; i++) {
      const value = next();
      expect(value).toBeGreaterThanOrEqual(0);
      expect(value).toBeLessThan(1);
    }
  });
});
