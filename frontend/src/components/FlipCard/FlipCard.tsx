import React from "react";
import "./FlipCard.css";

interface FlipCardProps {
  isFlipped: boolean;
  isSelected?: boolean;
  isHighlighted?: boolean;
  isRejected?: boolean;
  onClick?: () => void;
  frontContent: React.ReactNode;
  backContent: React.ReactNode;
  ariaLabel?: string;
}

export const FlipCard: React.FC<FlipCardProps> = ({
  isFlipped,
  isSelected = false,
  isHighlighted = false,
  isRejected = false,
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
      data-selected={isSelected}
      data-highlighted={isHighlighted}
      data-rejected={isRejected}
      onClick={onClick}
      aria-label={ariaLabel}
    >
      <div className="flip-card__inner">
        <div className="flip-card__face flip-card__front">{frontContent}</div>
        <div className="flip-card__face flip-card__back">{backContent}</div>
      </div>
    </button>
  );
};
