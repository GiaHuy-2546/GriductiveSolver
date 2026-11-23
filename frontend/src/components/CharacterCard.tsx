import React, { useState, useRef, useMemo } from "react";
import { CellData } from "../types";
import { FlipCard } from "./FlipCard/FlipCard";
import { SvgAvatar } from "./SvgAvatars";
import { EyeOff } from "lucide-react";
import { getMentionedCharacters, renderHighlightedText } from "../utils/clueParser";

export type MarkColor = "red" | "green" | "yellow" | "blue" | "purple";

export const MARK_PALETTE: Record<MarkColor, { hex: string; name_vi: string; name_en: string }> = {
  red: { hex: "#ef4444", name_vi: "Đỏ", name_en: "Red" },
  green: { hex: "#22c55e", name_vi: "Xanh lá", name_en: "Green" },
  yellow: { hex: "#eab308", name_vi: "Vàng", name_en: "Yellow" },
  blue: { hex: "#3b82f6", name_vi: "Xanh dương", name_en: "Blue" },
  purple: { hex: "#a855f7", name_vi: "Tím", name_en: "Purple" },
};

interface CharacterCardProps {
  cell: CellData;
  allCells?: CellData[];
  isSelected: boolean;
  isHighlighted: boolean;
  highlightColor?: string;
  highlightGlow?: string;
  isRejected: boolean;
  isPulsing?: boolean;
  isFlipping?: boolean;
  isHintTarget?: boolean;
  markColor?: MarkColor;
  isDimmedClue?: boolean;
  gridSize?: number;
  onClick: (e: React.MouseEvent) => void;
  onLongPress: () => void;
  lang: "vi" | "en";
}

export const CharacterCard: React.FC<CharacterCardProps> = ({
  cell,
  allCells = [],
  isSelected,
  isHighlighted,
  highlightColor,
  highlightGlow,
  isRejected,
  isPulsing = false,
  isFlipping = false,
  isHintTarget = false,
  markColor,
  isDimmedClue = false,
  gridSize = 3,
  onClick,
  onLongPress,
  lang,
}) => {
  const [imgError, setImgError] = useState(false);
  const timerRef = useRef<number | null>(null);
  const longPressFired = useRef<boolean>(false);

  // Mentioned characters inside this card's clue (for colored names)
  const cardMentions = useMemo(() => {
    if (!cell.clue?.description || !allCells.length) return [];
    return getMentionedCharacters(cell.clue.description, allCells);
  }, [cell.clue?.description, allCells]);

  // Scaled dimensions based on grid size
  const is5x5 = gridSize >= 5;
  const is4x4 = gridSize === 4;

  const frontAvatarSize = is5x5 ? 32 : is4x4 ? 40 : 48;
  const backAvatarSize = is5x5 ? 20 : is4x4 ? 24 : 28;

  // Render character portrait: image with SVG fallback
  const renderAvatar = (fallbackSize: number, cssVar?: string, borderColor?: string) => {
    const sizeStyle = cssVar ? `var(${cssVar}, ${fallbackSize}px)` : `${fallbackSize}px`;

    return (
      <div
        style={{
          width: sizeStyle,
          height: sizeStyle,
          borderRadius: "50%",
          overflow: "hidden",
          border: `2px solid ${borderColor || "var(--color-line)"}`,
          boxShadow: "0 2px 4px rgba(0,0,0,0.08)",
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
          flexShrink: 0,
        }}
      >
        {!imgError && cell.avatar ? (
          <img
            src={cell.avatar}
            alt={cell.name}
            style={{
              width: "100%",
              height: "100%",
              borderRadius: "50%",
              objectFit: "cover",
              display: "block",
            }}
            onError={() => setImgError(true)}
          />
        ) : (
          <SvgAvatar name={cell.name} profession={cell.profession} size="100%" />
        )}
      </div>
    );
  };

  // Long press event handlers (450ms) - only allowed for revealed cards with clues
  const handlePointerDown = (e: React.PointerEvent) => {
    if (e.button !== 0 || !cell.is_revealed) return;
    longPressFired.current = false;
    timerRef.current = window.setTimeout(() => {
      longPressFired.current = true;
      onLongPress();
    }, 450);
  };

  const clearTimer = () => {
    if (timerRef.current) {
      clearTimeout(timerRef.current);
      timerRef.current = null;
    }
  };

  const handleClick = (e: React.MouseEvent) => {
    if (longPressFired.current) {
      e.preventDefault();
      e.stopPropagation();
      return;
    }
    onClick(e);
  };

  // Mark Badge rendering in card corner
  const renderMarkBadge = () => {
    if (!markColor) return null;
    const colorHex = MARK_PALETTE[markColor].hex;
    return (
      <div
        style={{
          position: "absolute",
          top: "4px",
          right: "4px",
          width: is5x5 ? "9px" : "12px",
          height: is5x5 ? "9px" : "12px",
          borderRadius: "50%",
          backgroundColor: colorHex,
          border: "2px solid #ffffff",
          boxShadow: `0 0 6px ${colorHex}`,
          zIndex: 8,
          pointerEvents: "none",
        }}
        title={`Đánh dấu: ${MARK_PALETTE[markColor].name_vi}`}
      />
    );
  };

  // 1. FRONT FACE (Face-down / Unsolved): Warm Cream Parchment
  const frontContent = (
    <div
      style={{
        display: "flex",
        flexDirection: "column",
        height: "100%",
        padding: `var(--card-padding, ${is5x5 ? "4px 5px" : is4x4 ? "6px" : "8px"})`,
        boxSizing: "border-box",
        background: "var(--color-surface)",
        borderRadius: "var(--radius-card, 16px)",
        overflow: "hidden",
        position: "relative",
      }}
    >
      {renderMarkBadge()}

      {/* Top row: Coord badge only */}
      <div style={{ display: "flex", alignItems: "center", marginBottom: is5x5 ? "1px" : "3px" }}>
        <span
          style={{
            fontSize: `var(--card-coord-font, ${is5x5 ? "0.62rem" : is4x4 ? "0.70rem" : "0.76rem"})`,
            fontWeight: 800,
            background: "var(--color-surface-raised)",
            color: "var(--color-ink-muted)",
            padding: is5x5 ? "1px 4px" : "1.5px 5px",
            borderRadius: "var(--radius-chip)",
            border: "1px solid var(--color-line)",
          }}
        >
          {cell.coord}
        </span>
      </div>

      {/* Center avatar & info (takes all available vertical space with plenty of room) */}
      <div
        style={{
          flex: 1,
          minHeight: 0,
          display: "flex",
          flexDirection: "column",
          alignItems: "center",
          justifyContent: "center",
          gap: is5x5 ? "2px" : "4px",
          width: "100%",
        }}
      >
        <div style={{ position: "relative" }}>
          {renderAvatar(frontAvatarSize, "--card-front-avatar")}
        </div>
        <div style={{ textAlign: "center", marginTop: "1px", width: "100%", overflow: "hidden" }}>
          <div
            style={{
              fontWeight: 800,
              fontSize: `var(--card-name-font, ${is5x5 ? "0.70rem" : is4x4 ? "0.78rem" : "0.86rem"})`,
              color: "var(--color-ink)",
              letterSpacing: "-0.01em",
              lineHeight: 1.15,
              whiteSpace: "nowrap",
              overflow: "hidden",
              textOverflow: "ellipsis",
              maxWidth: "100%",
            }}
          >
            {cell.name}
          </div>
          <div
            style={{
              fontSize: `var(--card-prof-font, ${is5x5 ? "0.54rem" : is4x4 ? "0.62rem" : "0.68rem"})`,
              color: "var(--color-ink-muted)",
              fontWeight: 600,
              whiteSpace: "nowrap",
              overflow: "hidden",
              textOverflow: "ellipsis",
              maxWidth: "100%",
            }}
          >
            {cell.profession}
          </div>
        </div>
      </div>
    </div>
  );

  // 2. BACK FACE (Face-up / Solved): Colored Dossier
  const isCriminal = cell.proved_status === "CRIMINAL";
  const statusColor = isCriminal ? "var(--color-negative)" : "var(--color-positive)";
  const statusBg = isCriminal ? "var(--color-negative-bg)" : "var(--color-positive-bg)";

  const backContent = (
    <div
      style={{
        display: "flex",
        flexDirection: "column",
        height: "100%",
        padding: `var(--card-padding, ${is5x5 ? "4px 5px" : is4x4 ? "5px 6px" : "7px 8px"})`,
        boxSizing: "border-box",
        background: statusBg,
        borderRadius: "var(--radius-card, 16px)",
        overflow: "hidden",
        position: "relative",
      }}
    >
      {renderMarkBadge()}

      {/* Header Row: Coord badge + Avatar + Name & Profession all at top-left! */}
      <div
        style={{
          display: "flex",
          alignItems: "center",
          gap: is5x5 ? "4px" : "6px",
          marginBottom: is5x5 ? "3px" : "4px",
          minWidth: 0,
          flexShrink: 0,
        }}
      >
        {/* Coord badge with status accent border */}
        <span
          style={{
            fontSize: `var(--card-coord-font, ${is5x5 ? "0.60rem" : is4x4 ? "0.68rem" : "0.74rem"})`,
            fontWeight: 800,
            background: "var(--color-surface)",
            color: "var(--color-ink)",
            padding: is5x5 ? "1px 4px" : "1.5px 5px",
            borderRadius: "5px",
            border: `1.5px solid ${statusColor}`,
            flexShrink: 0,
          }}
        >
          {cell.coord}
        </span>

        {/* Character Avatar at top-left next to coord */}
        {renderAvatar(backAvatarSize, "--card-back-avatar", statusColor)}

        {/* Character Name & Profession */}
        <div style={{ textAlign: "left", minWidth: 0, flex: 1, overflow: "hidden" }}>
          <div
            style={{
              fontWeight: 800,
              fontSize: `var(--card-name-font, ${is5x5 ? "0.66rem" : is4x4 ? "0.74rem" : "0.80rem"})`,
              color: "var(--color-ink)",
              lineHeight: 1.1,
              whiteSpace: "nowrap",
              overflow: "hidden",
              textOverflow: "ellipsis",
            }}
          >
            {cell.name}
          </div>
          <div
            style={{
              fontSize: `var(--card-prof-font, ${is5x5 ? "0.50rem" : is4x4 ? "0.56rem" : "0.62rem"})`,
              color: "var(--color-ink-muted)",
              fontWeight: 600,
              whiteSpace: "nowrap",
              overflow: "hidden",
              textOverflow: "ellipsis",
            }}
          >
            {cell.profession}
          </div>
        </div>
      </div>

      {/* Clue Box - takes almost the entire card now! */}
      {cell.clue && (
        <div
          style={{
            flex: 1,
            minHeight: 0,
            fontSize: `var(--card-clue-font, ${is5x5 ? "0.62rem" : is4x4 ? "0.68rem" : "0.75rem"})`,
            lineHeight: `var(--card-clue-line-height, ${is5x5 ? 1.25 : 1.35})`,
            fontWeight: 600,
            color: isDimmedClue ? "var(--color-ink-muted)" : "var(--color-ink)",
            textDecoration: isDimmedClue ? "line-through" : "none",
            opacity: isDimmedClue ? 0.38 : 1,
            background: isDimmedClue ? "rgba(0,0,0,0.06)" : "var(--color-surface)",
            padding: `var(--card-clue-padding, ${is5x5 ? "3px 5px" : is4x4 ? "5px 6px" : "6px 8px"})`,
            borderRadius: is5x5 ? "6px" : "8px",
            border: "1px solid var(--color-line)",
            display: "flex",
            flexDirection: "column",
            justifyContent: "flex-start",
            boxShadow: "0 1px 2px rgba(0,0,0,0.04)",
            overflowY: "auto",
            position: "relative",
            transition: "opacity 200ms ease, text-decoration 200ms ease",
          }}
          title={isDimmedClue ? (lang === "vi" ? "Gợi ý đã ẩn (nhấn giữ để hiện lại)" : "Clue hidden (long press to unhide)") : undefined}
        >
          {isDimmedClue && (
            <div style={{ position: "absolute", top: "2px", right: "3px", opacity: 0.6 }}>
              <EyeOff size={10} color="var(--color-ink-muted)" />
            </div>
          )}
          <div style={{ wordBreak: "break-word" }}>
            {renderHighlightedText(cell.clue.description, cardMentions)}
          </div>
        </div>
      )}
    </div>
  );

  return (
    <FlipCard
      isFlipped={cell.is_revealed}
      isFlipping={isFlipping}
      isSelected={isSelected}
      isHighlighted={isHighlighted}
      highlightColor={highlightColor}
      highlightGlow={highlightGlow}
      isRejected={isRejected}
      isPulsing={isPulsing}
      isHintTarget={isHintTarget}
      markColor={markColor}
      status={cell.proved_status}
      onClick={handleClick}
      onPointerDown={handlePointerDown}
      onPointerUp={clearTimer}
      onPointerCancel={clearTimer}
      onContextMenu={(e) => {
        e.preventDefault();
        if (cell.is_revealed) {
          onLongPress();
        }
      }}
      ariaLabel={`${cell.name} (${cell.coord}), ${cell.profession}`}
      frontContent={frontContent}
      backContent={backContent}
      gridSize={gridSize}
    />
  );
};
