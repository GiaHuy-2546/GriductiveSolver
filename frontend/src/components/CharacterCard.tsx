import React, { useState } from "react";
import { CellData } from "../types";
import { FlipCard } from "./FlipCard/FlipCard";
import { SvgAvatar } from "./SvgAvatars";
import { Shield, Skull, HelpCircle } from "lucide-react";

interface CharacterCardProps {
  cell: CellData;
  isSelected: boolean;
  isHighlighted: boolean;
  isRejected: boolean;
  isPulsing?: boolean;
  isFlipping?: boolean;
  onClick: () => void;
  lang: "vi" | "en";
}

export const CharacterCard: React.FC<CharacterCardProps> = ({
  cell,
  isSelected,
  isHighlighted,
  isRejected,
  isPulsing = false,
  isFlipping = false,
  onClick,
  lang,
}) => {
  const [imgError, setImgError] = useState(false);

  // Render character portrait: image with SVG fallback
  const renderAvatar = (size = 44, borderColor?: string) => {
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
          }}
          onError={() => setImgError(true)}
        />
      );
    }
    return <SvgAvatar name={cell.name} profession={cell.profession} size={size} />;
  };

  // 1. FRONT FACE (Face-down / Unsolved): Warm Cream Parchment
  const frontContent = (
    <div
      style={{
        display: "flex",
        flexDirection: "column",
        height: "100%",
        padding: "8px",
        boxSizing: "border-box",
        background: "var(--color-surface)",
        borderRadius: "var(--radius-card)",
        overflow: "hidden",
      }}
    >
      {/* Top row: Coord badge and hidden status chip */}
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: "4px" }}>
        <span
          style={{
            fontSize: "0.72rem",
            fontWeight: 800,
            background: "var(--color-surface-raised)",
            color: "var(--color-ink-muted)",
            padding: "1.5px 6px",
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
            fontSize: "0.68rem",
            fontWeight: 600,
            color: "var(--color-ink-muted)",
          }}
        >
          <HelpCircle size={11} />
          {lang === "vi" ? "Chưa rõ" : "Unknown"}
        </span>
      </div>

      {/* Center avatar & info */}
      <div style={{ flex: 1, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: "3px" }}>
        <div style={{ position: "relative" }}>
          {renderAvatar(44)}
        </div>
        <div style={{ textAlign: "center", marginTop: "2px" }}>
          <div style={{ fontWeight: 800, fontSize: "0.84rem", color: "var(--color-ink)", letterSpacing: "-0.01em" }}>
            {cell.name}
          </div>
          <div style={{ fontSize: "0.68rem", color: "var(--color-ink-muted)", fontWeight: 600 }}>
            {cell.profession}
          </div>
        </div>
      </div>

      {/* Bottom hint prompt */}
      <div
        style={{
          fontSize: "0.64rem",
          fontWeight: 700,
          textAlign: "center",
          color: "var(--color-accent)",
          padding: "3px 0",
          borderTop: "1px dashed var(--color-line)",
          letterSpacing: "0.02em",
        }}
      >
        {lang === "vi" ? "Chạm để phán đoán" : "Tap to call"}
      </div>
    </div>
  );

  // 2. BACK FACE (Face-up / Solved): Colored Dossier (Green for Innocent, Red for Criminal)
  const isCriminal = cell.proved_status === "CRIMINAL";
  const statusColor = isCriminal ? "var(--color-negative)" : "var(--color-positive)";
  const statusBg = isCriminal ? "var(--color-negative-bg)" : "var(--color-positive-bg)";

  const backContent = (
    <div
      style={{
        display: "flex",
        flexDirection: "column",
        height: "100%",
        padding: "7px 8px",
        boxSizing: "border-box",
        background: statusBg,
        borderRadius: "var(--radius-card)",
        overflow: "hidden",
      }}
    >
      {/* Top row: Coord badge & Proved Status Stamp (Smaller status text) */}
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: "3px" }}>
        <span
          style={{
            fontSize: "0.68rem",
            fontWeight: 800,
            background: "var(--color-surface)",
            color: "var(--color-ink)",
            padding: "1px 5px",
            borderRadius: "6px",
            border: `1px solid ${statusColor}`,
          }}
        >
          {cell.coord}
        </span>
        <span
          style={{
            display: "inline-flex",
            alignItems: "center",
            gap: "3px",
            fontSize: "0.58rem",
            fontWeight: 800,
            background: statusColor,
            color: "#ffffff",
            padding: "1.5px 6px",
            borderRadius: "var(--radius-chip)",
            textTransform: "uppercase",
            letterSpacing: "0.03em",
            boxShadow: `0 1px 3px ${isCriminal ? "rgba(185,28,28,0.25)" : "rgba(21,128,61,0.25)"}`,
          }}
        >
          {isCriminal ? <Skull size={9} strokeWidth={2.5} /> : <Shield size={9} strokeWidth={2.5} />}
          {isCriminal
            ? lang === "vi" ? "Tội phạm" : "Criminal"
            : lang === "vi" ? "Vô tội" : "Innocent"}
        </span>
      </div>

      {/* Center: Smaller Avatar & Name/Profession */}
      <div style={{ display: "flex", alignItems: "center", justifyContent: "center", gap: "6px", padding: "2px 0" }}>
        {renderAvatar(32, statusColor)}
        <div style={{ textAlign: "left" }}>
          <div style={{ fontWeight: 800, fontSize: "0.74rem", color: "var(--color-ink)", lineHeight: 1.15 }}>
            {cell.name}
          </div>
          <div style={{ fontSize: "0.58rem", color: "var(--color-ink-muted)", fontWeight: 600 }}>
            {cell.profession}
          </div>
        </div>
      </div>

      {/* Bottom Clue Box: Clear, generous text, NO file icon at start */}
      {cell.clue && (
        <div
          style={{
            flex: 1,
            minHeight: 0,
            marginTop: "3px",
            fontSize: "0.72rem",
            lineHeight: 1.35,
            fontWeight: 600,
            color: "var(--color-ink)",
            background: "var(--color-surface)",
            padding: "5px 7px",
            borderRadius: "10px",
            border: "1px solid var(--color-line)",
            display: "flex",
            flexDirection: "column",
            justifyContent: "center",
            boxShadow: "0 1px 2px rgba(0,0,0,0.04)",
          }}
        >
          <div style={{ wordBreak: "break-word" }}>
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
      status={cell.proved_status}
      onClick={onClick}
      ariaLabel={`${cell.name} (${cell.coord}), ${cell.profession}`}
      frontContent={frontContent}
      backContent={backContent}
    />
  );
};
