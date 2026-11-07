import React, { useState, useRef } from "react";
import { CellData } from "../types";
import { FlipCard } from "./FlipCard/FlipCard";
import { SvgAvatar } from "./SvgAvatars";
import { Shield, Skull, HelpCircle, EyeOff } from "lucide-react";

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
  isSelected: boolean;
  isHighlighted: boolean;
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
  isSelected,
  isHighlighted,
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

  // Scaled dimensions based on grid size
  const is5x5 = gridSize >= 5;
  const is4x4 = gridSize === 4;

  const frontAvatarSize = is5x5 ? 28 : is4x4 ? 36 : 44;
  const backAvatarSize = is5x5 ? 20 : is4x4 ? 24 : 30;

  // Render character portrait: image with SVG fallback
  const renderAvatar = (size: number, borderColor?: string) => {
    if (!imgError && cell.avatar) {
      return (
        <img
          src={cell.avatar}
          alt={cell.name}
          width={size}
          height={size}
          style={{
            width: size,
            height: size,
            borderRadius: "50%",
            objectFit: "cover",
            border: `2px solid ${borderColor || "var(--color-line)"}`,
            boxShadow: "0 2px 4px rgba(0,0,0,0.08)",
            display: "block",
            flexShrink: 0,
          }}
          onError={() => setImgError(true)}
        />
      );
    }
    return <SvgAvatar name={cell.name} profession={cell.profession} size={size} />;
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
        padding: is5x5 ? "4px 6px" : is4x4 ? "6px 7px" : "8px",
        boxSizing: "border-box",
        background: "var(--color-surface)",
        borderRadius: "var(--radius-card)",
        overflow: "hidden",
        position: "relative",
      }}
    >
      {renderMarkBadge()}

      {/* Top row: Coord badge and hidden status chip */}
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: is5x5 ? "1px" : "3px" }}>
        <span
          style={{
            fontSize: is5x5 ? "0.62rem" : "0.72rem",
            fontWeight: 800,
            background: "var(--color-surface-raised)",
            color: "var(--color-ink-muted)",
            padding: "1px 5px",
            borderRadius: "var(--radius-chip)",
            border: "1px solid var(--color-line)",
          }}
        >
          {cell.coord}
        </span>
        <span
          style={{
            display: "flex",
            alignItems: "center",
            gap: "2px",
            fontSize: is5x5 ? "0.58rem" : "0.66rem",
            fontWeight: 600,
            color: "var(--color-ink-muted)",
          }}
        >
          <HelpCircle size={is5x5 ? 9 : 11} />
          {lang === "vi" ? "Chưa rõ" : "Unknown"}
        </span>
      </div>

      {/* Center avatar & info */}
      <div style={{ flex: 1, minHeight: 0, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: "2px" }}>
        <div style={{ position: "relative" }}>
          {renderAvatar(frontAvatarSize)}
        </div>
        <div style={{ textAlign: "center", marginTop: "1px", width: "100%", overflow: "hidden" }}>
          <div style={{ fontWeight: 800, fontSize: is5x5 ? "0.68rem" : is4x4 ? "0.78rem" : "0.84rem", color: "var(--color-ink)", letterSpacing: "-0.01em", lineHeight: 1.15, whiteSpace: "nowrap", overflow: "hidden", textOverflow: "ellipsis", maxWidth: "100%" }}>
            {cell.name}
          </div>
          <div style={{ fontSize: is5x5 ? "0.52rem" : "0.65rem", color: "var(--color-ink-muted)", fontWeight: 600, whiteSpace: "nowrap", overflow: "hidden", textOverflow: "ellipsis", maxWidth: "100%" }}>
            {cell.profession}
          </div>
        </div>
      </div>

      {/* Bottom hint prompt */}
      <div
        style={{
          fontSize: is5x5 ? "0.54rem" : "0.64rem",
          fontWeight: 700,
          textAlign: "center",
          color: "var(--color-accent)",
          padding: is5x5 ? "1px 0" : "2.5px 0",
          borderTop: "1px dashed var(--color-line)",
          letterSpacing: "0.01em",
        }}
      >
        {lang === "vi" ? "Chạm phán đoán" : "Tap to call"}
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
        padding: is5x5 ? "4px 5px" : is4x4 ? "6px 7px" : "7px 8px",
        boxSizing: "border-box",
        background: statusBg,
        borderRadius: "var(--radius-card)",
        overflow: "hidden",
        position: "relative",
      }}
    >
      {renderMarkBadge()}

      {/* Top row: Coord badge & Proved Status Stamp */}
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: is5x5 ? "1px" : "3px" }}>
        <span
          style={{
            fontSize: is5x5 ? "0.58rem" : "0.68rem",
            fontWeight: 800,
            background: "var(--color-surface)",
            color: "var(--color-ink)",
            padding: "1px 4px",
            borderRadius: "5px",
            border: `1px solid ${statusColor}`,
          }}
        >
          {cell.coord}
        </span>
        <span
          style={{
            display: "inline-flex",
            alignItems: "center",
            gap: "2px",
            fontSize: is5x5 ? "0.52rem" : "0.58rem",
            fontWeight: 800,
            background: statusColor,
            color: "#ffffff",
            padding: is5x5 ? "1px 4px" : "1.5px 6px",
            borderRadius: "var(--radius-chip)",
            textTransform: "uppercase",
            letterSpacing: "0.02em",
            boxShadow: `0 1px 3px ${isCriminal ? "rgba(185,28,28,0.25)" : "rgba(21,128,61,0.25)"}`,
          }}
        >
          {isCriminal ? <Skull size={is5x5 ? 7 : 9} strokeWidth={2.5} /> : <Shield size={is5x5 ? 7 : 9} strokeWidth={2.5} />}
          {isCriminal
            ? lang === "vi" ? "Tội phạm" : "Criminal"
            : lang === "vi" ? "Vô tội" : "Innocent"}
        </span>
      </div>

      {/* Center: Avatar & Name/Profession */}
      <div style={{ display: "flex", alignItems: "center", justifyContent: "center", gap: "5px", padding: "1px 0" }}>
        {renderAvatar(backAvatarSize, statusColor)}
        <div style={{ textAlign: "left", minWidth: 0 }}>
          <div style={{ fontWeight: 800, fontSize: is5x5 ? "0.65rem" : "0.74rem", color: "var(--color-ink)", lineHeight: 1.1, whiteSpace: "nowrap", overflow: "hidden", textOverflow: "ellipsis" }}>
            {cell.name}
          </div>
          <div style={{ fontSize: is5x5 ? "0.52rem" : "0.58rem", color: "var(--color-ink-muted)", fontWeight: 600 }}>
            {cell.profession}
          </div>
        </div>
      </div>

      {/* Bottom Clue Box with strike-through / dimming support */}
      {cell.clue && (
        <div
          style={{
            flex: 1,
            minHeight: 0,
            marginTop: is5x5 ? "2px" : "3px",
            fontSize: is5x5 ? "0.58rem" : is4x4 ? "0.65rem" : "0.72rem",
            lineHeight: is5x5 ? 1.2 : 1.35,
            fontWeight: 600,
            color: isDimmedClue ? "var(--color-ink-muted)" : "var(--color-ink)",
            textDecoration: isDimmedClue ? "line-through" : "none",
            opacity: isDimmedClue ? 0.38 : 1,
            background: isDimmedClue ? "rgba(0,0,0,0.06)" : "var(--color-surface)",
            padding: is5x5 ? "3px 4px" : "4px 6px",
            borderRadius: "8px",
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
          <div style={{ wordBreak: "break-word", overflow: "hidden", display: "-webkit-box", WebkitLineClamp: is5x5 ? 3 : 4, WebkitBoxOrient: "vertical" }}>
            {cell.clue.description}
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
