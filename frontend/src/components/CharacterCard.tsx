import React, { useState, useRef, useMemo } from "react";
import { CellData, Classification } from "../types";
import { FlipCard, FocusRole } from "./FlipCard/FlipCard";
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
  focusRole?: FocusRole;
  /** Entailment class of a face-down card, shown as a badge during the algorithm demo. */
  classification?: Classification;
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
  focusRole,
  classification,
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
  const backAvatarSize = is5x5 ? 16 : is4x4 ? 18 : 20;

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
          border: `${borderColor ? "1px" : "2px"} solid ${borderColor || "var(--color-line)"}`,
          boxShadow: borderColor ? "0 1px 2px rgba(0,0,0,0.06)" : "0 2px 4px rgba(0,0,0,0.08)",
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

  // Entailment badge (algorithm demo): KB ⊨ C_i, KB ⊨ ¬C_i, or neither
  const renderClassBadge = () => {
    if (!classification || cell.is_revealed) return null;
    const spec =
      classification === "CRIMINAL"
        ? { text: "⊨ C", bg: "var(--color-negative)", fg: "#ffffff", vi: "Bị ép buộc: Criminal (KB ∧ ¬C là UNSAT)", en: "Forced: Criminal (KB ∧ ¬C is UNSAT)" }
        : classification === "INNOCENT"
        ? { text: "⊨ I", bg: "var(--color-positive)", fg: "#ffffff", vi: "Bị ép buộc: Innocent (KB ∧ C là UNSAT)", en: "Forced: Innocent (KB ∧ C is UNSAT)" }
        : classification === "UNKNOWN"
        ? { text: "?", bg: "var(--color-surface-raised)", fg: "var(--color-ink-muted)", vi: "Chưa xác định: cả hai truy vấn đều SAT", en: "Unknown: both queries are SAT" }
        : { text: "⊥", bg: "#7c3aed", fg: "#ffffff", vi: "KB mâu thuẫn", en: "Inconsistent KB" };
    return (
      <div
        className="class-badge"
        title={lang === "vi" ? spec.vi : spec.en}
        style={{
          position: "absolute",
          top: is5x5 ? "3px" : "5px",
          right: markColor ? (is5x5 ? "16px" : "20px") : is5x5 ? "3px" : "5px",
          zIndex: 9,
          padding: is5x5 ? "0 4px" : "1px 6px",
          borderRadius: "var(--radius-chip)",
          background: spec.bg,
          color: spec.fg,
          border: "1px solid rgba(0,0,0,0.12)",
          fontSize: is5x5 ? "0.56rem" : "0.68rem",
          fontWeight: 900,
          lineHeight: 1.35,
          letterSpacing: "0.01em",
          pointerEvents: "auto",
          animation: "ev-fade-in 200ms ease-out",
        }}
      >
        {spec.text}
      </div>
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
      {renderClassBadge()}

      {/* Top absolute coord badge: placed in top-left corner without taking vertical layout space */}
      <div
        style={{
          position: "absolute",
          top: is5x5 ? "3px" : "5px",
          left: is5x5 ? "4px" : "6px",
          zIndex: 2,
          pointerEvents: "none",
        }}
      >
        <span
          style={{
            fontSize: `var(--card-coord-font, ${is5x5 ? "0.60rem" : is4x4 ? "0.66rem" : "0.72rem"})`,
            fontWeight: 800,
            background: "var(--color-surface-raised)",
            color: "var(--color-ink-muted)",
            padding: is5x5 ? "0.5px 3.5px" : "1.5px 4.5px",
            borderRadius: "var(--radius-chip)",
            border: "1px solid var(--color-line)",
            lineHeight: 1.1,
            display: "inline-block",
          }}
        >
          {cell.coord}
        </span>
      </div>

      {/* Center avatar & info (shifted upwards so character profession is clearly visible within card) */}
      <div
        style={{
          flex: 1,
          minHeight: 0,
          display: "flex",
          flexDirection: "column",
          alignItems: "center",
          justifyContent: "center",
          paddingTop: is5x5 ? "2px" : "4px",
          width: "100%",
        }}
      >
        <div style={{ position: "relative", marginBottom: is5x5 ? "2px" : "3px" }}>
          {renderAvatar(frontAvatarSize, "--card-front-avatar")}
        </div>
        <div style={{ textAlign: "center", width: "100%", overflow: "hidden", flexShrink: 0 }}>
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
              lineHeight: 1.15,
              marginTop: "1px",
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

      {/* Header Row: Micro Coord badge + Micro Avatar + Compact Name & Profession all on one line */}
      <div
        style={{
          display: "flex",
          alignItems: "center",
          gap: is5x5 ? "3px" : "4px",
          marginBottom: is5x5 ? "2px" : "3px",
          minWidth: 0,
          flexShrink: 0,
        }}
      >
        {/* Coord badge: ultra small and compact */}
        <span
          style={{
            fontSize: `var(--card-back-coord-font, ${is5x5 ? "0.50rem" : is4x4 ? "0.54rem" : "0.58rem"})`,
            fontWeight: 800,
            background: "var(--color-surface)",
            color: "var(--color-ink)",
            padding: "0.5px 3.5px",
            borderRadius: "3px",
            border: `1px solid ${statusColor}`,
            flexShrink: 0,
            lineHeight: 1.1,
            letterSpacing: "-0.02em",
          }}
        >
          {cell.coord}
        </span>

        {/* Character Avatar: micro thumbnail */}
        {renderAvatar(backAvatarSize, "--card-back-avatar", statusColor)}

        {/* Character Name & Profession on single tight line */}
        <div
          style={{
            textAlign: "left",
            minWidth: 0,
            flex: 1,
            overflow: "hidden",
            display: "flex",
            alignItems: "baseline",
            gap: "4px",
            whiteSpace: "nowrap",
          }}
        >
          <span
            style={{
              fontWeight: 800,
              fontSize: `var(--card-back-name-font, ${is5x5 ? "0.60rem" : is4x4 ? "0.66rem" : "0.72rem"})`,
              color: "var(--color-ink)",
              lineHeight: 1.1,
              overflow: "hidden",
              textOverflow: "ellipsis",
            }}
          >
            {cell.name}
          </span>
          <span
            style={{
              fontSize: `var(--card-back-prof-font, ${is5x5 ? "0.48rem" : is4x4 ? "0.52rem" : "0.56rem"})`,
              color: "var(--color-ink-muted)",
              fontWeight: 600,
              overflow: "hidden",
              textOverflow: "ellipsis",
            }}
          >
            {cell.profession}
          </span>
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
            justifyContent: "center",
            boxShadow: "0 1px 2px rgba(0,0,0,0.04)",
            overflow: "hidden",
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
      focusRole={focusRole}
      coord={cell.coord}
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
