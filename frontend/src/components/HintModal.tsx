import React from "react";
import { HintResponse, CellData } from "../types";
import { SvgAvatar } from "./SvgAvatars";
import { Lightbulb, Shield, Skull, X, Check } from "lucide-react";

interface HintModalProps {
  hint: HintResponse | null;
  cell: CellData | null;
  isOpen: boolean;
  onClose: () => void;
  lang: "vi" | "en";
}

export const HintModal: React.FC<HintModalProps> = ({
  hint,
  cell,
  isOpen,
  onClose,
  lang,
}) => {
  if (!isOpen || !hint) return null;

  const isCriminal = hint.status === "CRIMINAL";

  return (
    <div
      style={{
        position: "fixed",
        inset: 0,
        backgroundColor: "rgba(15, 23, 42, 0.65)",
        backdropFilter: "blur(6px)",
        WebkitBackdropFilter: "blur(6px)",
        display: "grid",
        placeItems: "center",
        zIndex: 55,
        padding: "16px",
        animation: "fade-in 180ms ease-out",
      }}
      onClick={onClose}
    >
      <div
        style={{
          width: "100%",
          maxWidth: "400px",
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

        {/* Header Icon & Title */}
        <div
          style={{
            width: "52px",
            height: "52px",
            borderRadius: "50%",
            background: "var(--color-highlight)",
            color: "var(--color-highlight-border)",
            display: "grid",
            placeItems: "center",
            margin: "0 auto 12px auto",
            border: "2px solid var(--color-highlight-border)",
          }}
        >
          <Lightbulb size={28} />
        </div>

        <h3 style={{ fontSize: "1.2rem", fontWeight: 800, color: "var(--color-ink)", marginBottom: "4px" }}>
          {lang === "vi" ? "Gợi ý suy luận logic" : "Deductive Hint"}
        </h3>
        <p style={{ fontSize: "0.82rem", color: "var(--color-ink-muted)", marginBottom: "16px" }}>
          {lang === "vi"
            ? "Một vị trí đã bị ép buộc trạng thái từ các manh mối hiện có:"
            : "A suspect is strictly forced by currently revealed clues:"}
        </p>

        {/* Character Card Box */}
        <div
          style={{
            background: "var(--color-surface-raised)",
            borderRadius: "var(--radius-control)",
            border: "1.5px solid var(--color-line)",
            padding: "14px",
            marginBottom: "16px",
            display: "flex",
            alignItems: "center",
            gap: "14px",
            textAlign: "left",
          }}
        >
          {/* Avatar */}
          {cell?.avatar ? (
            <img
              src={cell.avatar}
              alt={hint.name || "Suspect"}
              width={54}
              height={54}
              style={{
                width: 54,
                height: 54,
                borderRadius: "50%",
                objectFit: "cover",
                border: "2px solid var(--color-line)",
                flexShrink: 0,
              }}
            />
          ) : (
            <SvgAvatar name={hint.name || ""} profession="" size={54} />
          )}

          <div style={{ flex: 1, minWidth: 0 }}>
            <div style={{ display: "flex", alignItems: "center", gap: "6px", marginBottom: "2px" }}>
              <span
                style={{
                  fontSize: "0.72rem",
                  fontWeight: 800,
                  background: "var(--color-surface)",
                  color: "var(--color-accent)",
                  padding: "1px 6px",
                  borderRadius: "var(--radius-chip)",
                  border: "1px solid var(--color-line)",
                }}
              >
                {hint.coord}
              </span>
              <span style={{ fontWeight: 800, fontSize: "0.95rem", color: "var(--color-ink)" }}>
                {hint.name}
              </span>
            </div>

            {/* Forced Role Badge */}
            <div style={{ marginTop: "4px" }}>
              <span
                style={{
                  display: "inline-flex",
                  alignItems: "center",
                  gap: "4px",
                  fontSize: "0.72rem",
                  fontWeight: 800,
                  background: isCriminal ? "var(--color-negative-bg)" : "var(--color-positive-bg)",
                  color: isCriminal ? "var(--color-negative)" : "var(--color-positive)",
                  border: `1px solid ${isCriminal ? "var(--color-negative)" : "var(--color-positive)"}`,
                  padding: "2px 8px",
                  borderRadius: "var(--radius-chip)",
                  textTransform: "uppercase",
                }}
              >
                {isCriminal ? <Skull size={12} /> : <Shield size={12} />}
                {isCriminal
                  ? lang === "vi" ? "Chắc chắn là TỘI PHẠM" : "Forced: CRIMINAL"
                  : lang === "vi" ? "Chắc chắn là VÔ TỘI" : "Forced: INNOCENT"}
              </span>
            </div>
          </div>
        </div>

        {/* Reason Explanation */}
        <div
          style={{
            background: "var(--color-surface)",
            border: "1px solid var(--color-line)",
            borderRadius: "var(--radius-control)",
            padding: "12px",
            fontSize: "0.82rem",
            lineHeight: 1.4,
            color: "var(--color-ink)",
            textAlign: "left",
            marginBottom: "20px",
          }}
        >
          <strong style={{ display: "block", color: "var(--color-accent)", marginBottom: "4px", fontSize: "0.78rem" }}>
            {lang === "vi" ? "Căn cứ suy luận:" : "Deduction Reason:"}
          </strong>
          <span>{hint.reason}</span>
        </div>

        {/* Dismiss Button */}
        <button
          type="button"
          onClick={onClose}
          style={{
            width: "100%",
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            gap: "8px",
            padding: "12px",
            borderRadius: "var(--radius-control)",
            background: "var(--color-accent)",
            color: "#ffffff",
            fontWeight: 800,
            fontSize: "0.95rem",
            boxShadow: "0 3px 0 var(--color-accent-hover)",
          }}
        >
          <Check size={18} />
          <span>{lang === "vi" ? "Đã hiểu manh mối" : "Got it"}</span>
        </button>
      </div>
    </div>
  );
};
