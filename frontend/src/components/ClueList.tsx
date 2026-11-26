import React from "react";
import { RevealedClueItem, CellData } from "../types";
import { FileText, Eye, Check, EyeOff } from "lucide-react";
import { getMentionedCharacters, renderHighlightedText } from "../utils/clueParser";

interface ClueListProps {
  clues: RevealedClueItem[];
  allCells?: CellData[];
  activeHighlightId: string | null;
  onToggleHighlight: (clueId: string, cells: string[]) => void;
  dimmedCoords?: Set<string>;
  onToggleDimCoord?: (coord: string) => void;
  onSelectInspect?: (clueId: string, cells: string[]) => void;
  /** Clue ids used as evidence by the active hint / demo step. */
  evidenceIds?: string[];
  lang: "vi" | "en";
}

export const ClueList: React.FC<ClueListProps> = ({
  clues,
  allCells = [],
  activeHighlightId,
  evidenceIds,
  onToggleHighlight,
  dimmedCoords,
  onToggleDimCoord,
  onSelectInspect,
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
      <div className="clue-list-header" style={{ display: "flex", alignItems: "center", justifyContent: "space-between", marginBottom: "4px" }}>
        <h3 style={{ fontSize: "var(--clue-header-font, 0.92rem)", fontWeight: 800, color: "var(--color-ink)", display: "flex", alignItems: "center", gap: "6px" }}>
          <FileText size={16} color="var(--color-accent)" />
          {lang === "vi" ? "Hồ sơ manh mối đã mở" : "Active Evidence Clues"}
        </h3>
        <span style={{ fontSize: "var(--clue-badge-font, 0.75rem)", fontWeight: 700, color: "var(--color-ink-muted)" }}>
          {clues.length} {lang === "vi" ? "manh mối" : "clues"}
        </span>
      </div>

      {clues.length === 0 ? (
        <div style={{ padding: "24px 16px", textAlign: "center", color: "var(--color-ink-muted)", fontSize: "0.85rem", fontStyle: "italic" }}>
          {lang === "vi" ? "Chưa có manh mối nào được mở. Hãy chạm vào các thẻ để suy luận và phán đoán!" : "No clues revealed yet. Tap character cards to call verdicts!"}
        </div>
      ) : (
        clues.map((clue) => {
          const isEvidence = Boolean(evidenceIds?.includes(clue.id));
          const isHighlighted = activeHighlightId === clue.id;
          const isDimmed = Boolean(clue.source_coord && dimmedCoords?.has(clue.source_coord));

          const handleInspect = () => {
            if (onSelectInspect) {
              onSelectInspect(clue.id, clue.referenced_cells);
            } else {
              onToggleHighlight(clue.id, clue.referenced_cells);
            }
          };

          return (
            <div
              key={clue.id}
              className="clue-item-card"
              style={{
                display: "flex",
                alignItems: "center",
                justifyContent: "space-between",
                gap: "10px",
                padding: "var(--clue-card-padding, 10px 12px)",
                background: isHighlighted || isEvidence
                  ? "var(--color-highlight)"
                  : isDimmed
                  ? "rgba(0, 0, 0, 0.04)"
                  : "var(--color-surface)",
                border: `${isEvidence ? "2px" : "1.5px"} solid ${isEvidence ? "#dc2626" : isHighlighted ? "var(--color-highlight-border)" : "var(--color-line)"}`,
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
                <div style={{ display: "flex", alignItems: "center", gap: "6px", marginBottom: "3px" }}>
                  <span
                    className="clue-source-coord"
                    style={{
                      fontSize: "var(--clue-coord-font, 0.68rem)",
                      fontWeight: 800,
                      background: "var(--color-surface-raised)",
                      color: isDimmed ? "var(--color-ink-muted)" : "var(--color-accent)",
                      padding: "var(--clue-coord-padding, 1px 6px)",
                      borderRadius: "var(--radius-chip)",
                      border: "1px solid var(--color-line)",
                    }}
                  >
                    {clue.source_coord}
                  </span>
                  <span
                    className="clue-source-name"
                    style={{
                      fontSize: "var(--clue-name-font, 0.75rem)",
                      fontWeight: 700,
                      color: "var(--color-ink-muted)",
                    }}
                  >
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
                  className="clue-text"
                  style={{
                    fontSize: "var(--clue-text-font, 0.82rem)",
                    fontWeight: 600,
                    color: "var(--color-ink)",
                    lineHeight: "var(--clue-text-lh, 1.35)",
                    textDecoration: isDimmed ? "line-through" : "none",
                  }}
                >
                  "{renderHighlightedText(clue.description, getMentionedCharacters(clue.description, allCells))}"
                </div>
              </div>

              {/* Highlight toggle button */}
              <button
                type="button"
                onClick={handleInspect}
                style={{
                  display: "flex",
                  alignItems: "center",
                  gap: "4px",
                  padding: "7px 10px",
                  fontSize: "0.75rem",
                  fontWeight: 700,
                  borderRadius: "var(--radius-control)",
                  background: isHighlighted ? "var(--color-accent)" : "var(--color-surface-raised)",
                  color: isHighlighted ? "#ffffff" : "var(--color-ink)",
                  border: "1px solid var(--color-line)",
                  flexShrink: 0,
                  opacity: isDimmed ? 0.6 : 1,
                }}
                title={lang === "vi" ? "Soi các ô clue này tham chiếu trên bàn cờ" : "Inspect highlighted cells on board"}
              >
                {isHighlighted ? <Check size={14} /> : <Eye size={14} />}
                <span>{isHighlighted ? (lang === "vi" ? "Đang soi" : "Active") : (lang === "vi" ? "Soi ô" : "Inspect")}</span>
              </button>
            </div>
          );
        })
      )}
    </div>
  );
};
