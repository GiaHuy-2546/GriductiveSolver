import React from "react";
import { RevealedClueItem } from "../types";
import { FileText, Eye, Check, EyeOff } from "lucide-react";

interface ClueListProps {
  clues: RevealedClueItem[];
  activeHighlightId: string | null;
  onToggleHighlight: (clueId: string, cells: string[]) => void;
  dimmedCoords?: Set<string>;
  onToggleDimCoord?: (coord: string) => void;
  lang: "vi" | "en";
}

export const ClueList: React.FC<ClueListProps> = ({
  clues,
  activeHighlightId,
  onToggleHighlight,
  dimmedCoords,
  onToggleDimCoord,
  lang,
}) => {
  return (
    <div
      style={{
        display: "flex",
        flexDirection: "column",
        gap: "8px",
        padding: "12px",
      }}
    >
      <div style={{ display: "flex", alignItems: "center", justifyContent: "space-between", marginBottom: "4px" }}>
        <h3 style={{ fontSize: "0.92rem", fontWeight: 800, color: "var(--color-ink)", display: "flex", alignItems: "center", gap: "6px" }}>
          <FileText size={16} color="var(--color-accent)" />
          {lang === "vi" ? "Manh mối đã mở" : "Active Evidence Clues"}
        </h3>
        <span style={{ fontSize: "0.75rem", fontWeight: 700, color: "var(--color-ink-muted)" }}>
          {clues.length} {lang === "vi" ? "manh mối" : "clues"}
        </span>
      </div>

      {clues.length === 0 ? (
        <div style={{ padding: "16px", textAlign: "center", color: "var(--color-ink-muted)", fontSize: "0.85rem", fontStyle: "italic" }}>
          {lang === "vi" ? "Chưa có manh mối nào được mở." : "No clues revealed yet."}
        </div>
      ) : (
        clues.map((clue) => {
          const isHighlighted = activeHighlightId === clue.id;
          const isDimmed = Boolean(clue.source_coord && dimmedCoords?.has(clue.source_coord));

          return (
            <div
              key={clue.id}
              style={{
                display: "flex",
                alignItems: "center",
                justifyContent: "space-between",
                gap: "10px",
                padding: "8px 10px",
                background: isHighlighted
                  ? "var(--color-highlight)"
                  : isDimmed
                  ? "rgba(0, 0, 0, 0.04)"
                  : "var(--color-surface)",
                border: `1.5px solid ${isHighlighted ? "var(--color-highlight-border)" : "var(--color-line)"}`,
                borderRadius: "var(--radius-control)",
                boxShadow: isDimmed ? "none" : "0 2px 0 var(--color-line)",
                opacity: isDimmed ? 0.42 : 1,
                transition: "all var(--dur-state) ease",
              }}
            >
              <div
                style={{
                  flex: 1,
                  minWidth: 0,
                  cursor: onToggleDimCoord && clue.source_coord ? "pointer" : "default",
                }}
                onClick={() => clue.source_coord && onToggleDimCoord?.(clue.source_coord)}
                title={lang === "vi" ? "Bấm để ẩn / gạch gợi ý đã dùng" : "Click to cross out used clue"}
              >
                <div style={{ display: "flex", alignItems: "center", gap: "6px", marginBottom: "2px" }}>
                  <span
                    style={{
                      fontSize: "0.68rem",
                      fontWeight: 800,
                      background: "var(--color-surface-raised)",
                      color: isDimmed ? "var(--color-ink-muted)" : "var(--color-accent)",
                      padding: "1px 6px",
                      borderRadius: "var(--radius-chip)",
                      border: "1px solid var(--color-line)",
                    }}
                  >
                    {clue.source_coord}
                  </span>
                  <span style={{ fontSize: "0.72rem", fontWeight: 700, color: "var(--color-ink-muted)" }}>
                    {clue.source_name}
                  </span>
                  {isDimmed && (
                    <span
                      style={{
                        display: "inline-flex",
                        alignItems: "center",
                        gap: "2px",
                        fontSize: "0.6rem",
                        fontWeight: 700,
                        color: "var(--color-ink-muted)",
                        background: "rgba(0,0,0,0.06)",
                        padding: "1px 5px",
                        borderRadius: "4px",
                      }}
                    >
                      <EyeOff size={10} />
                      {lang === "vi" ? "Đã gạch" : "Crossed"}
                    </span>
                  )}
                </div>
                <div
                  style={{
                    fontSize: "0.82rem",
                    fontWeight: 600,
                    color: "var(--color-ink)",
                    lineHeight: 1.3,
                    textDecoration: isDimmed ? "line-through" : "none",
                  }}
                >
                  "{clue.description}"
                </div>
              </div>

              {/* Highlight toggle button */}
              <button
                type="button"
                onClick={() => onToggleHighlight(clue.id, clue.referenced_cells)}
                style={{
                  display: "flex",
                  alignItems: "center",
                  gap: "4px",
                  padding: "5px 8px",
                  fontSize: "0.72rem",
                  fontWeight: 700,
                  borderRadius: "var(--radius-control)",
                  background: isHighlighted ? "var(--color-accent)" : "var(--color-surface-raised)",
                  color: isHighlighted ? "#ffffff" : "var(--color-ink)",
                  border: "1px solid var(--color-line)",
                  flexShrink: 0,
                  opacity: isDimmed ? 0.6 : 1,
                }}
                title={lang === "vi" ? "Highlight các ô clue này tham chiếu" : "Highlight cells counted by this clue"}
              >
                {isHighlighted ? <Check size={13} /> : <Eye size={13} />}
                <span>{isHighlighted ? (lang === "vi" ? "Bật" : "On") : (lang === "vi" ? "Soi" : "Inspect")}</span>
              </button>
            </div>
          );
        })
      )}
    </div>
  );
};
