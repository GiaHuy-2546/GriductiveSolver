import React from "react";
import "./FlipCard.css";

interface FlipCardProps {
  isFlipped: boolean;
  isFlipping?: boolean;
  isSelected?: boolean;
  isHighlighted?: boolean;
  highlightColor?: string;
  highlightGlow?: string;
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
  highlightColor,
  highlightGlow,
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
  const cardRadius = gridSize >= 5 ? "8px" : gridSize === 4 ? "12px" : "16px";

  const cardStyle: React.CSSProperties = {
    "--radius-card": cardRadius,
    ...(isHighlighted && highlightColor
      ? {
          "--card-highlight-border": highlightColor,
          "--card-highlight-glow":
            highlightGlow || `0 0 0 3.5px ${highlightColor}, 0 0 14px ${highlightColor}66`,
        }
      : {}),
  } as React.CSSProperties;

  return (
    <button
      type="button"
      className="flip-card"
      style={cardStyle}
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
