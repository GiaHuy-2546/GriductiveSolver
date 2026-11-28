import { useEffect, useRef, useState } from "react";

/**
 * Elapsed milliseconds while `running` is true. Pausing keeps the value.
 * Changing `resetKey` resets elapsed time back to 0.
 * Uses performance.now() differences so background tabs do not drift.
 */
export function useTimer(running: boolean, resetKey: string | number = 0): number {
  const [elapsedMs, setElapsedMs] = useState(0);
  const elapsedRef = useRef(0);
  const activeKeyRef = useRef(resetKey);

  useEffect(() => {
    if (activeKeyRef.current !== resetKey) {
      activeKeyRef.current = resetKey;
      elapsedRef.current = 0;
      setElapsedMs(0);
    }
  }, [resetKey]);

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
      if (activeKeyRef.current === resetKey) {
        elapsedRef.current = base + (performance.now() - startedAt);
      }
    };
  }, [running, resetKey]);

  return activeKeyRef.current !== resetKey ? 0 : elapsedMs;
}

/** 83_000 -> "01:23" */
export function formatClock(ms: number): string {
  const totalSeconds = Math.floor(ms / 1000);
  const minutes = Math.floor(totalSeconds / 60);
  const seconds = totalSeconds % 60;
  return `${String(minutes).padStart(2, "0")}:${String(seconds).padStart(2, "0")}`;
}
