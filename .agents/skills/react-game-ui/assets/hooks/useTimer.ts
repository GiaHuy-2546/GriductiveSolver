import { useEffect, useRef, useState } from "react";

/**
 * Elapsed milliseconds while `running` is true. Pausing keeps the value.
 * Uses performance.now() differences so background tabs do not drift.
 * Render this inside its own small component so ticks do not re-render the board.
 */
export function useTimer(running: boolean, initialMs = 0): number {
  const [elapsedMs, setElapsedMs] = useState(initialMs);
  const elapsedRef = useRef(initialMs);

  useEffect(() => {
    if (!running) return;
    const startedAt = performance.now();
    const base = elapsedRef.current;

    const id = window.setInterval(() => {
      const next = base + (performance.now() - startedAt);
      elapsedRef.current = next;
      setElapsedMs(next);
    }, 250);

    return () => {
      window.clearInterval(id);
      elapsedRef.current = base + (performance.now() - startedAt);
    };
  }, [running]);

  return elapsedMs;
}

/** 83_000 -> "01:23" */
export function formatClock(ms: number): string {
  const totalSeconds = Math.floor(ms / 1000);
  const minutes = Math.floor(totalSeconds / 60);
  const seconds = totalSeconds % 60;
  return `${String(minutes).padStart(2, "0")}:${String(seconds).padStart(2, "0")}`;
}
