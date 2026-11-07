import React from "react";
import "./FlipCard.css";

interface FlipCardProps {
  isFlipped: boolean;
  isFlipping?: boolean;
  isSelected?: boolean;
  isHighlighted?: boolean;
  isRejected?: boolean;
  isPulsing?: boolean;
  status?: "CRIMINAL" | "INNOCENT" | null;
  onClick?: () => void;
  frontContent: React.ReactNode;
  backContent: React.ReactNode;
  ariaLabel?: string;
}

export const FlipCard: React.FC<FlipCardProps> = ({
  isFlipped,
  isFlipping = false,
  isSelected = false,
  isHighlighted = false,
  isRejected = false,
  isPulsing = false,
  status,
  onClick,
  frontContent,
  backContent,
  ariaLabel,
}) => {
  return (
    <button
      type="button"
      className="flip-card"
      data-flipped={isFlipped}
      data-flipping={isFlipping}
      data-selected={isSelected}
      data-highlighted={isHighlighted}
      data-rejected={isRejected}
      data-pulsing={isPulsing}
      data-status={status || undefined}
      onClick={onClick}
      aria-label={ariaLabel}
    >
      <div className="flip-card__inner">
        <div className="flip-card__face flip-card__front">{frontContent}</div>
        <div className="flip-card__face flip-card__back" data-status={status || undefined}>
          {backContent}
        </div>
      </div>
    </button>
  );
};
