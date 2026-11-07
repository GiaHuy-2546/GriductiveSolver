import React, { useState } from "react";
import { CellData } from "../types";
import { FlipCard } from "./FlipCard/FlipCard";
import { SvgAvatar } from "./SvgAvatars";
import { Shield, Skull, HelpCircle, FileText } from "lucide-react";

interface CharacterCardProps {
  cell: CellData;
  isSelected: boolean;
  isHighlighted: boolean;
  isRejected: boolean;
  onClick: () => void;
  lang: "vi" | "en";
}

export const CharacterCard: React.FC<CharacterCardProps> = ({
  cell,
  isSelected,
  isHighlighted,
  isRejected,
  onClick,
  lang,
}) => {
  const [imgError, setImgError] = useState(false);

  // Render character portrait: image or SVG fallback
  const renderAvatar = (size = 54) => {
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
            border: "2px solid var(--color-line)",
          }}
          onError={() => setImgError(true)}
        />
      );
    }
    return <SvgAvatar name={cell.name} profession={cell.profession} size={size} />;
  };

  // Face-down content (Front before flipped)
  const frontContent = (
    <div style={{ display: "flex", flexDirection: "column", height: "100%", padding: "8px", boxSizing: "border-box" }}>
      {/* Top row: Coord badge and hidden indicator */}
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: "4px" }}>
        <span
          style={{
            fontSize: "0.75rem",
            fontWeight: 800,
            background: "var(--color-surface-raised)",
            color: "var(--color-ink-muted)",
            padding: "2px 6px",
            borderRadius: "var(--radius-chip)",
            border: "1px solid var(--color-line)",
          }}
        >
          {cell.coord}
        </span>
        <span style={{ display: "flex", alignItems: "center", gap: "2px", fontSize: "0.7rem", color: "var(--color-ink-muted)" }}>
          <HelpCircle size={12} />
          {lang === "vi" ? "Chưa rõ" : "Hidden"}
        </span>
      </div>

      {/* Center avatar */}
      <div style={{ flex: 1, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: "4px" }}>
        <div style={{ position: "relative" }}>
          {renderAvatar(50)}
        </div>
        <div style={{ textAlign: "center", marginTop: "2px" }}>
          <div style={{ fontWeight: 700, fontSize: "0.85rem", color: "var(--color-ink)" }}>{cell.name}</div>
          <div style={{ fontSize: "0.7rem", color: "var(--color-ink-muted)" }}>{cell.profession}</div>
        </div>
      </div>

      {/* Bottom hint bar */}
      <div
        style={{
          fontSize: "0.65rem",
          textAlign: "center",
          color: "var(--color-ink-muted)",
          padding: "3px 0",
          borderTop: "1px dashed var(--color-line)",
        }}
      >
        {lang === "vi" ? "Nhấn để phán đoán" : "Tap to call"}
      </div>
    </div>
  );

  // Face-up content (Back side after proved/flipped)
  const isCriminal = cell.proved_status === "CRIMINAL";
  const badgeBg = isCriminal ? "var(--color-negative-bg)" : "var(--color-positive-bg)";
  const badgeBorder = isCriminal ? "var(--color-negative)" : "var(--color-positive)";
  const badgeColor = isCriminal ? "var(--color-negative)" : "var(--color-positive)";

  const backContent = (
    <div style={{ display: "flex", flexDirection: "column", height: "100%", padding: "8px", boxSizing: "border-box" }}>
      {/* Top row: Coord badge & Verified Status Stamp */}
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: "4px" }}>
        <span
          style={{
            fontSize: "0.75rem",
            fontWeight: 800,
            background: "var(--color-surface-raised)",
            color: "var(--color-ink-muted)",
            padding: "2px 6px",
            borderRadius: "var(--radius-chip)",
            border: "1px solid var(--color-line)",
          }}
        >
          {cell.coord}
        </span>
        <span
          style={{
            display: "inline-flex",
            alignItems: "center",
            gap: "3px",
            fontSize: "0.68rem",
            fontWeight: 800,
            background: badgeBg,
            color: badgeColor,
            border: `1px solid ${badgeBorder}`,
            padding: "2px 6px",
            borderRadius: "var(--radius-chip)",
            textTransform: "uppercase",
          }}
        >
          {isCriminal ? <Skull size={11} /> : <Shield size={11} />}
          {isCriminal
            ? lang === "vi" ? "Tội phạm" : "Criminal"
            : lang === "vi" ? "Vô tội" : "Innocent"}
        </span>
      </div>

      {/* Center avatar & info */}
      <div style={{ flex: 1, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: "2px" }}>
        {renderAvatar(42)}
        <div style={{ textAlign: "center", marginTop: "2px" }}>
          <div style={{ fontWeight: 700, fontSize: "0.82rem", color: "var(--color-ink)" }}>{cell.name}</div>
          <div style={{ fontSize: "0.68rem", color: "var(--color-ink-muted)" }}>{cell.profession}</div>
        </div>
      </div>

      {/* Bottom clue preview */}
      {cell.clue && (
        <div
          style={{
            fontSize: "0.68rem",
            lineHeight: 1.25,
            color: "var(--color-ink)",
            background: "var(--color-surface-raised)",
            padding: "4px 6px",
            borderRadius: "6px",
            border: "1px solid var(--color-line)",
            display: "flex",
            alignItems: "flex-start",
            gap: "4px",
          }}
        >
          <FileText size={12} style={{ flexShrink: 0, marginTop: "1px", color: "var(--color-accent)" }} />
          <span style={{ overflow: "hidden", textOverflow: "ellipsis", display: "-webkit-box", WebkitLineClamp: 2, WebkitBoxOrient: "vertical" }}>
            {cell.clue.description}
          </span>
        </div>
      )}
    </div>
  );

  return (
    <FlipCard
      isFlipped={cell.is_revealed}
      isSelected={isSelected}
      isHighlighted={isHighlighted}
      isRejected={isRejected}
      onClick={onClick}
      ariaLabel={`${cell.name} (${cell.coord}), ${cell.profession}`}
      frontContent={frontContent}
      backContent={backContent}
    />
  );
};
