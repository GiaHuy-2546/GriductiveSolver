import React, { useId, useLayoutEffect, useState } from "react";

/** Focused cards (evidence + target) rise above the blurred board by this much (see FlipCard.css). */
export const EV_LIFT = 8;
export const EV_SCALE = 1.04;

interface Point {
  x: number;
  y: number;
}

/** Layout box of a card, plus its visible top/bottom once lifted. */
interface Box {
  x: number;
  y: number;
  w: number;
  h: number;
  cx: number;
  top: number;
  bottom: number;
  scale: number;
}

interface EvidenceOverlayProps {
  /** The board grid element (position: relative); cards inside carry data-coord and data-focus. */
  gridRef: React.RefObject<HTMLDivElement>;
  /** Revealed cards whose clues prove the verdict (start of the string). */
  sources: string[];
  /** Cards whose verdict is being proved (end of the string). */
  targets: string[];
  /** Cells the proving clues count; outlined above the blurred board. */
  regions?: string[];
  gridSize: number;
  /** Changes whenever the cards move or change (size, flips), forcing a re-measure. */
  layoutKey: string;
  sourceLabel: string;
  targetLabel: (coord: string) => string;
  /** Clicking a target pin. When omitted the pins are purely decorative. */
  onTargetPinClick?: (coord: string) => void;
  targetPinLabel?: string;
}

/** Positions come from layout boxes (not transformed rects) plus the known lift, so animations never shift pins. */
function measure(grid: HTMLDivElement, coords: string[]): Record<string, Box> {
  const out: Record<string, Box> = {};
  coords.forEach((coord) => {
    const el = grid.querySelector<HTMLElement>(`[data-coord="${coord}"]`);
    if (!el) return;
    const role = el.getAttribute("data-focus");
    const lifted = role === "target" || role === "evidence";
    const w = el.offsetWidth;
    const h = el.offsetHeight;
    const scale = lifted ? EV_SCALE : 1;
    const cy = el.offsetTop + h / 2 - (lifted ? EV_LIFT : 0);
    out[coord] = {
      x: el.offsetLeft,
      y: el.offsetTop,
      w,
      h,
      cx: el.offsetLeft + w / 2,
      top: cy - (h / 2) * scale,
      bottom: cy + (h / 2) * scale,
      scale,
    };
  });
  return out;
}

const lerp = (a: Point, b: Point, t: number): Point => ({ x: a.x + (b.x - a.x) * t, y: a.y + (b.y - a.y) * t });

/**
 * A string that sags perpendicular to the line between the pins (downwards, or sideways when the
 * pins are stacked vertically). The curve is cut just before the target pin so the arrow stays visible.
 */
export function threadGeometry(a: Point, b: Point) {
  const dist = Math.max(1, Math.hypot(b.x - a.x, b.y - a.y));
  let nx = -(b.y - a.y) / dist;
  let ny = (b.x - a.x) / dist;
  if (ny < -1e-6 || (Math.abs(ny) <= 1e-6 && nx < 0)) {
    nx = -nx;
    ny = -ny;
  }
  const sag = 14 + dist * 0.14;
  const m = lerp(a, b, 0.5);
  const c = { x: m.x + nx * sag, y: m.y + ny * sag };
  // de Casteljau split at t: keeps the exact same curve, ending ~15px before the pin
  const approxLen = dist + sag * 0.5;
  const t = Math.max(0.55, 1 - 15 / approxLen);
  const p1 = lerp(a, c, t);
  const end = lerp(p1, lerp(c, b, t), t);
  const angle = (Math.atan2(end.y - p1.y, end.x - p1.x) * 180) / Math.PI;
  return { d: `M ${a.x} ${a.y} Q ${p1.x} ${p1.y} ${end.x} ${end.y}`, end, angle };
}

function prefersReducedMotion(): boolean {
  if (typeof document === "undefined") return false;
  if (document.documentElement.getAttribute("data-reduced-motion") === "true") return true;
  return typeof window.matchMedia === "function" && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
}

export const EvidenceOverlay: React.FC<EvidenceOverlayProps> = ({
  gridRef,
  sources,
  targets,
  regions = [],
  gridSize,
  layoutKey,
  sourceLabel,
  targetLabel,
  onTargetPinClick,
  targetPinLabel,
}) => {
  const [boxes, setBoxes] = useState<Record<string, Box>>({});
  const uid = `ev${useId().replace(/[^a-zA-Z0-9_-]/g, "")}`;
  const regionOnly = regions.filter((c) => !sources.includes(c) && !targets.includes(c));
  const coordsKey = [...sources, "|", ...targets, "|", ...regionOnly].join(",");

  useLayoutEffect(() => {
    const grid = gridRef.current;
    if (!grid) return;
    const all = Array.from(new Set([...sources, ...targets, ...regionOnly]));
    let frame = 0;
    const update = () => {
      cancelAnimationFrame(frame);
      frame = requestAnimationFrame(() => setBoxes(measure(grid, all)));
    };
    setBoxes(measure(grid, all));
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

  const reduced = prefersReducedMotion();
  const radius = gridSize >= 5 ? 8 : gridSize === 4 ? 12 : 16;
  const pinOf = (coord: string): Point | null => {
    const b = boxes[coord];
    return b ? { x: b.cx, y: b.top + 6 * b.scale } : null;
  };

  const threads: Array<{ key: string; a: Point; geo: ReturnType<typeof threadGeometry> }> = [];
  sources.forEach((s) => {
    targets.forEach((tg) => {
      const a = pinOf(s);
      const b = pinOf(tg);
      if (a && b) threads.push({ key: `${s}-${tg}`, a, geo: threadGeometry(a, b) });
    });
  });

  const renderSourcePin = (coord: string) => {
    const p = pinOf(coord);
    if (!p) return null;
    return (
      <g key={`pin-${coord}`} className="ev-pin" transform={`translate(${p.x} ${p.y})`}>
        <ellipse cx={2.5} cy={6} rx={4} ry={2.2} fill="rgba(0,0,0,0.3)" />
        <circle r={7} fill={`url(#${uid}-pin-red)`} stroke="#7f1d1d" strokeWidth={1.2} />
        <circle cx={-2.2} cy={-2.4} r={2.1} fill="rgba(255,255,255,0.75)" />
      </g>
    );
  };

  const renderTargetPin = (coord: string) => {
    const p = pinOf(coord);
    if (!p) return null;
    const clickable = Boolean(onTargetPinClick);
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
        {clickable && <circle r={18} fill="transparent" />}
        <circle className="ev-pin-ring" r={9} />
        <ellipse cx={2.5} cy={7.5} rx={5} ry={2.6} fill="rgba(0,0,0,0.3)" />
        <circle className="ev-pin-head" r={9} fill={`url(#${uid}-pin-green)`} stroke="#14532d" strokeWidth={1.3} />
        <circle r={3.2} fill="none" stroke="rgba(255,255,255,0.9)" strokeWidth={1.6} />
        <circle cx={-2.8} cy={-3} r={2} fill="rgba(255,255,255,0.7)" />
      </g>
    );
  };

  return (
    <>
      <svg className="ev-overlay" aria-hidden={onTargetPinClick ? undefined : true}>
        <defs>
          <radialGradient id={`${uid}-pin-red`} cx="35%" cy="30%" r="75%">
            <stop offset="0%" stopColor="#fca5a5" />
            <stop offset="55%" stopColor="#dc2626" />
            <stop offset="100%" stopColor="#7f1d1d" />
          </radialGradient>
          <radialGradient id={`${uid}-pin-green`} cx="35%" cy="30%" r="75%">
            <stop offset="0%" stopColor="#bbf7d0" />
            <stop offset="55%" stopColor="#16a34a" />
            <stop offset="100%" stopColor="#14532d" />
          </radialGradient>
          <filter id={`${uid}-glow`} x="-100%" y="-100%" width="300%" height="300%">
            <feGaussianBlur stdDeviation="2.6" result="blur" />
            <feMerge>
              <feMergeNode in="blur" />
              <feMergeNode in="blur" />
              <feMergeNode in="SourceGraphic" />
            </feMerge>
          </filter>
          {threads.map((th, i) => (
            <linearGradient
              key={th.key}
              id={`${uid}-thread-${i}`}
              gradientUnits="userSpaceOnUse"
              x1={th.a.x}
              y1={th.a.y}
              x2={th.geo.end.x}
              y2={th.geo.end.y}
            >
              <stop offset="0%" stopColor="#dc2626" />
              <stop offset="55%" stopColor="#ea580c" />
              <stop offset="100%" stopColor="#16a34a" />
            </linearGradient>
          ))}
        </defs>

        {/* Cells counted by the proving clues: crisp dashed frames over the blurred board */}
        {regionOnly.map((c) => {
          const b = boxes[c];
          if (!b) return null;
          return (
            <rect
              key={`region-${c}`}
              className="ev-region"
              x={b.x - 4}
              y={b.y - 4}
              width={b.w + 8}
              height={b.h + 8}
              rx={radius + 4}
            />
          );
        })}

        {/* Strings: clue -> conclusion, with light flowing towards the conclusion */}
        {threads.map((th, i) => (
          <g key={`${th.key}-${layoutKey}`}>
            <path className="ev-thread-shadow" d={th.geo.d} pathLength={1} transform="translate(1.5 3)" />
            <path className="ev-thread" d={th.geo.d} pathLength={1} stroke={`url(#${uid}-thread-${i})`} />
            <path className="ev-flow" d={th.geo.d} />
            {!reduced && (
              <circle className="ev-comet" r={3.6} filter={`url(#${uid}-glow)`}>
                <animateMotion
                  dur="1.7s"
                  begin={`${0.55 + i * 0.25}s`}
                  repeatCount="indefinite"
                  path={th.geo.d}
                  calcMode="spline"
                  keyTimes="0;1"
                  keyPoints="0;1"
                  keySplines="0.45 0 0.55 1"
                />
              </circle>
            )}
            <g className="ev-arrow" transform={`translate(${th.geo.end.x} ${th.geo.end.y}) rotate(${th.geo.angle})`}>
              <path d="M -11 -6.5 L 3 0 L -11 6.5 L -7.5 0 Z" />
            </g>
          </g>
        ))}

        {sources.map(renderSourcePin)}
        {targets.map(renderTargetPin)}
      </svg>

      {/* Role tags, centred on the bottom edge of each lifted card */}
      <div className="ev-labels" aria-hidden="true">
        {sources.map((c) => {
          const b = boxes[c];
          return b ? (
            <span key={`tag-${c}`} className="ev-tag ev-tag--source" style={{ left: b.cx, top: b.bottom }}>
              {sourceLabel}
            </span>
          ) : null;
        })}
        {targets.map((c) => {
          const b = boxes[c];
          return b ? (
            <span key={`tag-${c}`} className="ev-tag ev-tag--target" style={{ left: b.cx, top: b.bottom }}>
              {targetLabel(c)}
            </span>
          ) : null;
        })}
      </div>
    </>
  );
};
