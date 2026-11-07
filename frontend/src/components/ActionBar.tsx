import React from "react";
import { CellData } from "../types";
import { Shield, Skull, X } from "lucide-react";

interface ActionBarProps {
  selectedCell: CellData | null;
  onCall: (status: "CRIMINAL" | "INNOCENT") => void;
  onDeselect: () => void;
  lang: "vi" | "en";
  isBusy?: boolean;
}

export const ActionBar: React.FC<ActionBarProps> = ({
  selectedCell,
  onCall,
  onDeselect,
  lang,
  isBusy = false,
}) => {
  if (!selectedCell) {
    return (
      <div
        style={{
          padding: "14px 16px",
          background: "var(--color-surface)",
          borderTop: "2px solid var(--color-line)",
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
          color: "var(--color-ink-muted)",
          fontSize: "0.88rem",
          fontWeight: 600,
        }}
      >
        <span>
          💡 {lang === "vi" ? "Chạm vào một nhân vật úp mặt trên bảng để phán đoán." : "Tap a face-down suspect on the grid to make a call."}
        </span>
      </div>
    );
  }

  return (
    <div
      style={{
        padding: "12px 16px",
        background: "var(--color-surface)",
        borderTop: "2px solid var(--color-line)",
        boxShadow: "0 -4px 16px rgba(0, 0, 0, 0.04)",
      }}
    >
      <div
        style={{
          display: "flex",
          alignItems: "center",
          justifyContent: "space-between",
          marginBottom: "10px",
        }}
      >
        <div style={{ display: "flex", alignItems: "center", gap: "8px" }}>
          <span
            style={{
              fontWeight: 800,
              fontSize: "0.8rem",
              background: "var(--color-accent)",
              color: "#ffffff",
              padding: "2px 8px",
              borderRadius: "var(--radius-chip)",
            }}
          >
            {selectedCell.coord}
          </span>
          <span style={{ fontWeight: 700, fontSize: "0.95rem", color: "var(--color-ink)" }}>
            {selectedCell.name}
          </span>
          <span style={{ fontSize: "0.8rem", color: "var(--color-ink-muted)" }}>
            ({selectedCell.profession})
          </span>
        </div>

        <button
          type="button"
          onClick={onDeselect}
          style={{
            padding: "4px",
            color: "var(--color-ink-muted)",
            display: "grid",
            placeItems: "center",
            borderRadius: "50%",
          }}
          title={lang === "vi" ? "Bỏ chọn" : "Deselect"}
        >
          <X size={18} />
        </button>
      </div>

      {/* Two tactile call buttons: Criminal vs Innocent */}
      <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: "10px" }}>
        {/* CRIMINAL Button */}
        <button
          type="button"
          disabled={isBusy}
          onClick={() => onCall("CRIMINAL")}
          style={{
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            gap: "8px",
            padding: "12px 16px",
            background: "var(--color-negative)",
            color: "#ffffff",
            borderRadius: "var(--radius-control)",
            fontWeight: 800,
            fontSize: "0.95rem",
            boxShadow: "0 3px 0 #7f1d1d",
            transition: "transform var(--dur-press) ease, box-shadow var(--dur-press) ease",
          }}
          onMouseDown={(e) => {
            e.currentTarget.style.transform = "translateY(2px)";
            e.currentTarget.style.boxShadow = "0 1px 0 #7f1d1d";
          }}
          onMouseUp={(e) => {
            e.currentTarget.style.transform = "none";
            e.currentTarget.style.boxShadow = "0 3px 0 #7f1d1d";
          }}
        >
          <Skull size={18} />
          <span>{lang === "vi" ? "TỘI PHẠM" : "CRIMINAL"}</span>
          <span style={{ opacity: 0.65, fontSize: "0.75rem", fontWeight: 600 }}>[C]</span>
        </button>

        {/* INNOCENT Button */}
        <button
          type="button"
          disabled={isBusy}
          onClick={() => onCall("INNOCENT")}
          style={{
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            gap: "8px",
            padding: "12px 16px",
            background: "var(--color-positive)",
            color: "#ffffff",
            borderRadius: "var(--radius-control)",
            fontWeight: 800,
            fontSize: "0.95rem",
            boxShadow: "0 3px 0 #14532d",
            transition: "transform var(--dur-press) ease, box-shadow var(--dur-press) ease",
          }}
          onMouseDown={(e) => {
            e.currentTarget.style.transform = "translateY(2px)";
            e.currentTarget.style.boxShadow = "0 1px 0 #14532d";
          }}
          onMouseUp={(e) => {
            e.currentTarget.style.transform = "none";
            e.currentTarget.style.boxShadow = "0 3px 0 #14532d";
          }}
        >
          <Shield size={18} />
          <span>{lang === "vi" ? "VÔ TỘI" : "INNOCENT"}</span>
          <span style={{ opacity: 0.65, fontSize: "0.75rem", fontWeight: 600 }}>[I]</span>
        </button>
      </div>
    </div>
  );
};
