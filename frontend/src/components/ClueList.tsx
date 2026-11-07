import React from "react";
import { RevealedClueItem } from "../types";
import { FileText, Eye, Check } from "lucide-react";

interface ClueListProps {
  clues: RevealedClueItem[];
  activeHighlightId: string | null;
  onToggleHighlight: (clueId: string, cells: string[]) => void;
  lang: "vi" | "en";
}

export const ClueList: React.FC<ClueListProps> = ({
  clues,
  activeHighlightId,
  onToggleHighlight,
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
        <h3 style={{ fontSize: "0.95rem", fontWeight: 800, color: "var(--color-ink)", display: "flex", alignItems: "center", gap: "6px" }}>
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
          return (
            <div
              key={clue.id}
              style={{
                display: "flex",
                alignItems: "center",
                justifyContent: "space-between",
                gap: "10px",
                padding: "10px 12px",
                background: isHighlighted ? "var(--color-highlight)" : "var(--color-surface)",
                border: `1.5px solid ${isHighlighted ? "var(--color-highlight-border)" : "var(--color-line)"}`,
                borderRadius: "var(--radius-control)",
                boxShadow: "0 2px 0 var(--color-line)",
                transition: "background var(--dur-state) ease, border-color var(--dur-state) ease",
              }}
            >
              <div style={{ flex: 1 }}>
                <div style={{ display: "flex", alignItems: "center", gap: "6px", marginBottom: "2px" }}>
                  <span
                    style={{
                      fontSize: "0.7rem",
                      fontWeight: 800,
                      background: "var(--color-surface-raised)",
                      color: "var(--color-accent)",
                      padding: "1px 6px",
                      borderRadius: "var(--radius-chip)",
                      border: "1px solid var(--color-line)",
                    }}
                  >
                    {clue.source_coord}
                  </span>
                  <span style={{ fontSize: "0.75rem", fontWeight: 700, color: "var(--color-ink-muted)" }}>
                    {clue.source_name}
                  </span>
                </div>
                <div style={{ fontSize: "0.84rem", fontWeight: 600, color: "var(--color-ink)", lineHeight: 1.3 }}>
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
                  padding: "6px 10px",
                  fontSize: "0.75rem",
                  fontWeight: 700,
                  borderRadius: "var(--radius-control)",
                  background: isHighlighted ? "var(--color-accent)" : "var(--color-surface-raised)",
                  color: isHighlighted ? "#ffffff" : "var(--color-ink)",
                  border: "1px solid var(--color-line)",
                  flexShrink: 0,
                }}
                title={lang === "vi" ? "Highlight các ô clue này tham chiếu" : "Highlight cells counted by this clue"}
              >
                {isHighlighted ? <Check size={14} /> : <Eye size={14} />}
                <span>{isHighlighted ? (lang === "vi" ? "Đang bật" : "Active") : (lang === "vi" ? "Xem ô" : "Inspect")}</span>
              </button>
            </div>
          );
        })
      )}
    </div>
  );
};
