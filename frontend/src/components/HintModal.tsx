import React, { useState, useEffect } from "react";
import { HintResponse, CellData } from "../types";
import { SvgAvatar } from "./SvgAvatars";
import { Lightbulb, Shield, Skull, X, Check, Eye, EyeOff } from "lucide-react";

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
  const [isAnswerRevealed, setIsAnswerRevealed] = useState(false);

  // Reset revealed state whenever a new hint modal opens
  useEffect(() => {
    if (isOpen) {
      setIsAnswerRevealed(false);
    }
  }, [isOpen, hint?.coord]);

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
          maxWidth: "420px",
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
        <p style={{ fontSize: "0.84rem", color: "var(--color-ink-muted)", marginBottom: "16px" }}>
          {lang === "vi"
            ? "Nhân vật tiếp theo đã bị ép buộc trạng thái từ manh mối:"
            : "Next suspect strictly forced by revealed evidence:"}
        </p>

        {/* Character Card Box (Always visible) */}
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
              width={56}
              height={56}
              style={{
                width: 56,
                height: 56,
                borderRadius: "50%",
                objectFit: "cover",
                border: "2px solid var(--color-line)",
                flexShrink: 0,
              }}
            />
          ) : (
            <SvgAvatar name={hint.name || ""} profession="" size={56} />
          )}

          <div style={{ flex: 1, minWidth: 0 }}>
            <div style={{ display: "flex", alignItems: "center", gap: "6px", marginBottom: "2px" }}>
              <span
                style={{
                  fontSize: "0.74rem",
                  fontWeight: 800,
                  background: "var(--color-surface)",
                  color: "var(--color-accent)",
                  padding: "1.5px 8px",
                  borderRadius: "var(--radius-chip)",
                  border: "1px solid var(--color-line)",
                }}
              >
                {hint.coord}
              </span>
              <span style={{ fontWeight: 800, fontSize: "1rem", color: "var(--color-ink)" }}>
                {hint.name}
              </span>
            </div>
            <div style={{ fontSize: "0.78rem", color: "var(--color-ink-muted)", fontWeight: 600 }}>
              {cell?.profession || "Nghi phạm"}
            </div>
          </div>
        </div>

        {/* Concealed vs Revealed Answer & Reasoning Section */}
        {!isAnswerRevealed ? (
          <div
            style={{
              padding: "16px",
              backgroundColor: "var(--color-surface-raised)",
              borderRadius: "var(--radius-control)",
              border: "1.5px dashed var(--color-line)",
              marginBottom: "18px",
            }}
          >
            <p style={{ fontSize: "0.82rem", color: "var(--color-ink-muted)", marginBottom: "12px", lineHeight: 1.4 }}>
              {lang === "vi"
                ? "Đáp án và giải thích đang được che để bạn thử sức tự suy luận."
                : "Answer is concealed so you can deduce it yourself first."}
            </p>
            <button
              type="button"
              onClick={() => setIsAnswerRevealed(true)}
              style={{
                display: "inline-flex",
                alignItems: "center",
                gap: "6px",
                padding: "9px 16px",
                backgroundColor: "var(--color-accent)",
                color: "#ffffff",
                borderRadius: "var(--radius-control)",
                fontWeight: 800,
                fontSize: "0.88rem",
                boxShadow: "0 2px 0 var(--color-accent-hover)",
              }}
            >
              <Eye size={16} />
              <span>{lang === "vi" ? "Xem đáp án & suy luận" : "Reveal Answer & Reason"}</span>
            </button>
          </div>
        ) : (
          <div style={{ animation: "fade-in 200ms ease-out" }}>
            {/* Forced Role Badge */}
            <div style={{ marginBottom: "12px" }}>
              <span
                style={{
                  display: "inline-flex",
                  alignItems: "center",
                  gap: "6px",
                  fontSize: "0.82rem",
                  fontWeight: 800,
                  background: isCriminal ? "var(--color-negative-bg)" : "var(--color-positive-bg)",
                  color: isCriminal ? "var(--color-negative)" : "var(--color-positive)",
                  border: `1.5px solid ${isCriminal ? "var(--color-negative)" : "var(--color-positive)"}`,
                  padding: "4px 12px",
                  borderRadius: "var(--radius-chip)",
                  textTransform: "uppercase",
                  boxShadow: `0 2px 6px ${isCriminal ? "rgba(239,68,68,0.2)" : "rgba(34,197,94,0.2)"}`,
                }}
              >
                {isCriminal ? <Skull size={15} /> : <Shield size={15} />}
                {isCriminal
                  ? lang === "vi" ? "Bắt buộc phải là: TỘI PHẠM" : "Forced: CRIMINAL"
                  : lang === "vi" ? "Bắt buộc phải là: VÔ TỘI" : "Forced: INNOCENT"}
              </span>
            </div>

            {/* Reason Explanation */}
            <div
              style={{
                background: "var(--color-surface)",
                border: "1px solid var(--color-line)",
                borderRadius: "var(--radius-control)",
                padding: "12px 14px",
                fontSize: "0.84rem",
                lineHeight: 1.45,
                color: "var(--color-ink)",
                textAlign: "left",
                marginBottom: "18px",
              }}
            >
              <strong style={{ display: "block", color: "var(--color-accent)", marginBottom: "4px", fontSize: "0.78rem" }}>
                {lang === "vi" ? "Căn cứ logic:" : "Deduction Reason:"}
              </strong>
              <span>{hint.reason}</span>
            </div>
          </div>
        )}

        {/* Action Button: Got It */}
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
            background: "var(--color-surface-raised)",
            color: "var(--color-ink)",
            border: "1.5px solid var(--color-line)",
            fontWeight: 800,
            fontSize: "0.92rem",
          }}
        >
          <Check size={18} />
          <span>{lang === "vi" ? "Đã hiểu manh mối" : "Got it"}</span>
        </button>
      </div>
    </div>
  );
};
