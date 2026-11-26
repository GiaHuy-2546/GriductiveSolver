import React, { useId, useLayoutEffect, useState } from "react";

interface Point {
  x: number;
  y: number;
}

interface EvidenceOverlayProps {
  /** The board grid element (must be position: relative); cards inside carry data-coord. */
  gridRef: React.RefObject<HTMLDivElement>;
  /** Revealed cards whose clues prove the verdict. */
  sources: string[];
  /** Cards whose verdict is being proved. */
  targets: string[];
  /** Changes whenever the cards move or change (size, flips), forcing a re-measure. */
  layoutKey: string;
  /** Clicking a target pin. When omitted the pins are purely decorative. */
  onTargetPinClick?: (coord: string) => void;
  targetPinLabel?: string;
}

/** Measures card positions from layout boxes (not transformed rects, so animations do not shift pins). */
function measure(grid: HTMLDivElement, coords: string[]): Record<string, Point> {
  const out: Record<string, Point> = {};
  coords.forEach((coord) => {
    const el = grid.querySelector<HTMLElement>(`[data-coord="${coord}"]`);
    if (!el) return;
    out[coord] = { x: el.offsetLeft + el.offsetWidth / 2, y: el.offsetTop + 5 };
  });
  return out;
}

/** A string sagging under its own weight between two pins. */
function stringPath(a: Point, b: Point): string {
  const dist = Math.hypot(b.x - a.x, b.y - a.y);
  const sag = 16 + dist * 0.12;
  const cx = (a.x + b.x) / 2;
  const cy = Math.max(a.y, b.y) + sag;
  return `M ${a.x} ${a.y} Q ${cx} ${cy} ${b.x} ${b.y}`;
}

export const EvidenceOverlay: React.FC<EvidenceOverlayProps> = ({
  gridRef,
  sources,
  targets,
  layoutKey,
  onTargetPinClick,
  targetPinLabel,
}) => {
  const [points, setPoints] = useState<Record<string, Point>>({});
  const gradId = `ev-pin-${useId().replace(/[^a-zA-Z0-9_-]/g, "")}`;
  const coordsKey = [...sources, "|", ...targets].join(",");

  useLayoutEffect(() => {
    const grid = gridRef.current;
    if (!grid) return;
    const all = Array.from(new Set([...sources, ...targets]));
    let frame = 0;
    const update = () => {
      cancelAnimationFrame(frame);
      frame = requestAnimationFrame(() => setPoints(measure(grid, all)));
    };
    setPoints(measure(grid, all));
    const observer = typeof ResizeObserver !== "undefined" ? new ResizeObserver(update) : null;
    observer?.observe(grid);
    window.addEventListener("resize", update);
    return () => {
      cancelAnimationFrame(frame);
      observer?.disconnect();
      window.removeEventListener("resize", update);
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [gridRef, coordsKey, layoutKey]);

  if (targets.length === 0) return null;

  const strings: Array<{ key: string; d: string }> = [];
  sources.forEach((s) => {
    targets.forEach((t) => {
      const a = points[s];
      const b = points[t];
      if (a && b) strings.push({ key: `${s}-${t}`, d: stringPath(a, b) });
    });
  });

  const renderPin = (coord: string, isTarget: boolean) => {
    const p = points[coord];
    if (!p) return null;
    const r = isTarget ? 8.5 : 7;
    const clickable = isTarget && Boolean(onTargetPinClick);
    return (
      <g
        key={`pin-${coord}`}
        className={`ev-pin ${clickable ? "ev-pin--target" : ""}`}
        transform={`translate(${p.x} ${p.y})`}
        data-hint-keep={clickable ? "true" : undefined}
        role={clickable ? "button" : undefined}
        tabIndex={clickable ? 0 : undefined}
        aria-label={clickable ? targetPinLabel : undefined}
        onClick={
          clickable
            ? (e) => {
                e.stopPropagation();
                onTargetPinClick?.(coord);
              }
            : undefined
        }
        onKeyDown={
          clickable
            ? (e) => {
                if (e.key === "Enter" || e.key === " ") {
                  e.preventDefault();
                  e.stopPropagation();
                  onTargetPinClick?.(coord);
                }
              }
            : undefined
        }
      >
        {clickable && targetPinLabel && <title>{targetPinLabel}</title>}
        {/* Larger invisible hit area for touch */}
        {clickable && <circle r={18} fill="transparent" />}
        {isTarget && <circle className="ev-pin-ring" r={r} />}
        <ellipse cx={2.5} cy={r - 1} rx={r * 0.55} ry={r * 0.3} fill="rgba(0,0,0,0.28)" />
        <circle
          className="ev-pin-head"
          r={r}
          fill={`url(#${gradId}-${isTarget ? "t" : "s"})`}
          stroke={isTarget ? "#14532d" : "#7f1d1d"}
          strokeWidth={1.2}
        />
        <circle cx={-r * 0.32} cy={-r * 0.34} r={r * 0.3} fill="rgba(255,255,255,0.75)" />
      </g>
    );
  };

  return (
    <svg className="ev-overlay" aria-hidden={onTargetPinClick ? undefined : true}>
      <defs>
        <radialGradient id={`${gradId}-s`} cx="35%" cy="30%" r="75%">
          <stop offset="0%" stopColor="#f87171" />
          <stop offset="60%" stopColor="#dc2626" />
          <stop offset="100%" stopColor="#991b1b" />
        </radialGradient>
        <radialGradient id={`${gradId}-t`} cx="35%" cy="30%" r="75%">
          <stop offset="0%" stopColor="#f87171" />
          <stop offset="60%" stopColor="#dc2626" />
          <stop offset="100%" stopColor="#7f1d1d" />
        </radialGradient>
      </defs>

      {strings.map((s) => (
        <g key={`${s.key}-${layoutKey}`}>
          <path className="ev-string-shadow" d={s.d} pathLength={1} transform="translate(1.5 3)" />
          <path className="ev-string" d={s.d} pathLength={1} />
        </g>
      ))}

      {sources.map((c) => renderPin(c, false))}
      {targets.map((c) => renderPin(c, true))}
    </svg>
  );
};
