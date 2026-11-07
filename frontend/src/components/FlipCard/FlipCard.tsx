import React from "react";
import "./FlipCard.css";

interface FlipCardProps {
  isFlipped: boolean;
  isFlipping?: boolean;
  isSelected?: boolean;
  isHighlighted?: boolean;
  isRejected?: boolean;
  isPulsing?: boolean;
  isHintTarget?: boolean;
  markColor?: "red" | "green" | "yellow" | "blue" | "purple";
  status?: "CRIMINAL" | "INNOCENT" | null;
  onClick?: (e: React.MouseEvent) => void;
  onPointerDown?: (e: React.PointerEvent) => void;
  onPointerUp?: (e: React.PointerEvent) => void;
  onPointerCancel?: (e: React.PointerEvent) => void;
  onContextMenu?: (e: React.MouseEvent) => void;
  frontContent: React.ReactNode;
  backContent: React.ReactNode;
  ariaLabel?: string;
  gridSize?: number;
}

export const FlipCard: React.FC<FlipCardProps> = ({
  isFlipped,
  isFlipping = false,
  isSelected = false,
  isHighlighted = false,
  isRejected = false,
  isPulsing = false,
  isHintTarget = false,
  markColor,
  status,
  onClick,
  onPointerDown,
  onPointerUp,
  onPointerCancel,
  onContextMenu,
  frontContent,
  backContent,
  ariaLabel,
  gridSize = 3,
}) => {
  const cardRadius = gridSize >= 5 ? "10px" : gridSize === 4 ? "14px" : "18px";

  return (
    <button
      type="button"
      className="flip-card"
      style={{ "--radius-card": cardRadius } as React.CSSProperties}
      data-flipped={isFlipped}
      data-flipping={isFlipping}
      data-selected={isSelected}
      data-highlighted={isHighlighted}
      data-rejected={isRejected}
      data-pulsing={isPulsing}
      data-hint={isHintTarget || undefined}
      data-mark={markColor || undefined}
      data-status={status || undefined}
      onClick={onClick}
      onPointerDown={onPointerDown}
      onPointerUp={onPointerUp}
      onPointerCancel={onPointerCancel}
      onContextMenu={onContextMenu}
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
