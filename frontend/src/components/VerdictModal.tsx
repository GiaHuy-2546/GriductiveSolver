import React from "react";
import { CellData } from "../types";
import { SvgAvatar } from "./SvgAvatars";
import { Shield, Skull, X } from "lucide-react";

interface VerdictModalProps {
  cell: CellData | null;
  isOpen: boolean;
  onClose: () => void;
  onCall: (status: "CRIMINAL" | "INNOCENT") => void;
  lang: "vi" | "en";
  isBusy?: boolean;
}

export const VerdictModal: React.FC<VerdictModalProps> = ({
  cell,
  isOpen,
  onClose,
  onCall,
  lang,
  isBusy = false,
}) => {
  if (!isOpen || !cell) return null;

  return (
    <div
      style={{
        position: "fixed",
        inset: 0,
        backgroundColor: "rgba(15, 23, 42, 0.65)",
        backdropFilter: "blur(8px)",
        WebkitBackdropFilter: "blur(8px)",
        display: "grid",
        placeItems: "center",
        zIndex: 50,
        padding: "16px",
        animation: "fade-in 180ms ease-out",
      }}
      onClick={onClose}
    >
      <div
        style={{
          width: "100%",
          maxWidth: "380px",
          maxHeight: "90dvh",
          overflowY: "auto",
          backgroundColor: "var(--color-surface)",
          border: "2px solid var(--color-line)",
          borderRadius: "var(--radius-panel)",
          boxShadow: "var(--shadow-modal)",
          padding: "24px 20px",
          textAlign: "center",
          color: "var(--color-ink)",
          position: "relative",
          animation: "popup-spring 260ms var(--ease-spring)",
        }}
        onClick={(e) => e.stopPropagation()}
      >
        {/* Close Button */}
        <button
          type="button"
          onClick={onClose}
          style={{
            position: "absolute",
            top: "14px",
            right: "14px",
            padding: "6px",
            borderRadius: "50%",
            color: "var(--color-ink-muted)",
            display: "grid",
            placeItems: "center",
          }}
          aria-label="Close"
        >
          <X size={20} />
        </button>

        {/* Coordinate & Title */}
        <div style={{ marginBottom: "16px" }}>
          <span
            style={{
              display: "inline-block",
              fontSize: "0.78rem",
              fontWeight: 800,
              backgroundColor: "var(--color-surface-raised)",
              color: "var(--color-accent)",
              border: "1px solid var(--color-line)",
              padding: "2px 10px",
              borderRadius: "var(--radius-chip)",
              marginBottom: "6px",
            }}
          >
            {cell.coord}
          </span>
          <h3 style={{ fontSize: "1.15rem", fontWeight: 800, color: "var(--color-ink)" }}>
            {lang === "vi" ? "Đưa ra phán đoán" : "Declare Verdict"}
          </h3>
        </div>

        {/* Focused Suspect Card Preview */}
        <div
          style={{
            display: "flex",
            flexDirection: "column",
            alignItems: "center",
            gap: "8px",
            padding: "16px",
            backgroundColor: "var(--color-surface-raised)",
            borderRadius: "var(--radius-card)",
            border: "1.5px solid var(--color-line)",
            marginBottom: "20px",
          }}
        >
          <div style={{ position: "relative" }}>
            <img
              src={cell.avatar}
              alt={cell.name}
              width={72}
              height={72}
              style={{
                width: 72,
                height: 72,
                borderRadius: "50%",
                objectFit: "cover",
                border: "3px solid var(--color-line)",
                boxShadow: "0 4px 12px rgba(0, 0, 0, 0.08)",
              }}
              onError={(e) => {
                // Hide broken image so SvgAvatar shows
                e.currentTarget.style.display = "none";
              }}
            />
          </div>
          <div>
            <div style={{ fontSize: "1.1rem", fontWeight: 800, color: "var(--color-ink)" }}>
              {cell.name}
            </div>
            <div style={{ fontSize: "0.85rem", color: "var(--color-ink-muted)", fontWeight: 600 }}>
              {cell.profession}
            </div>
          </div>
          <div style={{ fontSize: "0.8rem", color: "var(--color-ink-muted)", marginTop: "2px" }}>
            {lang === "vi" ? "Dựa trên các manh mối, nhân vật này là:" : "Based on active clues, this suspect is:"}
          </div>
        </div>

        {/* The Two Sleek Action Buttons (Red & Green) */}
        <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: "12px" }}>
          {/* INNOCENT Button (Green) */}
          <button
            type="button"
            disabled={isBusy}
            onClick={() => onCall("INNOCENT")}
            style={{
              display: "flex",
              flexDirection: "column",
              alignItems: "center",
              justifyContent: "center",
              gap: "6px",
              padding: "14px 12px",
              backgroundColor: "var(--color-positive)",
              color: "#ffffff",
              borderRadius: "var(--radius-control)",
              fontWeight: 800,
              fontSize: "0.92rem",
              boxShadow: "0 4px 0 #14532d",
              transition: "transform var(--dur-press) ease, box-shadow var(--dur-press) ease",
            }}
            onMouseDown={(e) => {
              e.currentTarget.style.transform = "translateY(2px)";
              e.currentTarget.style.boxShadow = "0 1px 0 #14532d";
            }}
            onMouseUp={(e) => {
              e.currentTarget.style.transform = "none";
              e.currentTarget.style.boxShadow = "0 4px 0 #14532d";
            }}
          >
            <Shield size={24} />
            <span>{lang === "vi" ? "VÔ TỘI" : "INNOCENT"}</span>
            <span style={{ fontSize: "0.75rem", opacity: 0.9, fontWeight: 800, background: "rgba(0,0,0,0.18)", padding: "1px 6px", borderRadius: "4px" }}>
              [ {lang === "vi" ? "Phím Q" : "Key Q"} ]
            </span>
          </button>

          {/* CRIMINAL Button (Red) */}
          <button
            type="button"
            disabled={isBusy}
            onClick={() => onCall("CRIMINAL")}
            style={{
              display: "flex",
              flexDirection: "column",
              alignItems: "center",
              justifyContent: "center",
              gap: "6px",
              padding: "14px 12px",
              backgroundColor: "var(--color-negative)",
              color: "#ffffff",
              borderRadius: "var(--radius-control)",
              fontWeight: 800,
              fontSize: "0.92rem",
              boxShadow: "0 4px 0 #7f1d1d",
              transition: "transform var(--dur-press) ease, box-shadow var(--dur-press) ease",
            }}
            onMouseDown={(e) => {
              e.currentTarget.style.transform = "translateY(2px)";
              e.currentTarget.style.boxShadow = "0 1px 0 #7f1d1d";
            }}
            onMouseUp={(e) => {
              e.currentTarget.style.transform = "none";
              e.currentTarget.style.boxShadow = "0 4px 0 #7f1d1d";
            }}
          >
            <Skull size={24} />
            <span>{lang === "vi" ? "TỘI PHẠM" : "CRIMINAL"}</span>
            <span style={{ fontSize: "0.75rem", opacity: 0.9, fontWeight: 800, background: "rgba(0,0,0,0.18)", padding: "1px 6px", borderRadius: "4px" }}>
              [ {lang === "vi" ? "Phím E" : "Key E"} ]
            </span>
          </button>
        </div>
      </div>

      <style>{`
        @keyframes fade-in {
          from { opacity: 0; }
          to { opacity: 1; }
        }
        @keyframes popup-spring {
          from {
            opacity: 0;
            transform: scale(0.9) translateY(12px);
          }
          to {
            opacity: 1;
            transform: scale(1) translateY(0);
          }
        }
      `}</style>
    </div>
  );
};
