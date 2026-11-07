import type { AnimationEvent, ReactNode } from "react";
import "./FlipCard.css";

type Props = {
  /** Accessible name that includes the state, e.g. "Mia, marked innocent". */
  label: string;
  flipped: boolean;
  front: ReactNode;
  back: ReactNode;
  onActivate: () => void;
  disabled?: boolean;
  /**
   * Set true when a move on this card was rejected; clear it in onRejectEnd.
   * Also clear it on a short timer as a fallback in case the animation never fires.
   */
  rejected?: boolean;
  onRejectEnd?: () => void;
};

export function FlipCard({
  label,
  flipped,
  front,
  back,
  onActivate,
  disabled,
  rejected,
  onRejectEnd,
}: Props) {
  const handleAnimationEnd = (event: AnimationEvent<HTMLButtonElement>) => {
    if (event.animationName === "flip-card-shake") onRejectEnd?.();
  };

  return (
    <button
      type="button"
      className="flip-card"
      aria-label={label}
      aria-pressed={flipped}
      data-flipped={flipped}
      data-rejected={rejected || undefined}
      disabled={disabled}
      onClick={onActivate}
      onAnimationEnd={handleAnimationEnd}
    >
      <span className="flip-card__inner">
        <span className="flip-card__face flip-card__front">{front}</span>
        <span className="flip-card__face flip-card__back">{back}</span>
      </span>
    </button>
  );
}
