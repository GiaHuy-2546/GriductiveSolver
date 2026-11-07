import React from "react";
import { AlertCircle, AlertTriangle, CheckCircle, Info, X } from "lucide-react";

export interface ToastMessage {
  type: "success" | "error" | "warning" | "info";
  title: string;
  message: string;
}

interface FeedbackToastProps {
  toast: ToastMessage | null;
  onDismiss: () => void;
}

export const FeedbackToast: React.FC<FeedbackToastProps> = ({ toast, onDismiss }) => {
  if (!toast) return null;

  const isError = toast.type === "error";
  const isSuccess = toast.type === "success";
  const isWarning = toast.type === "warning";

  const borderColor = isError
    ? "var(--color-negative)"
    : isSuccess
    ? "var(--color-positive)"
    : isWarning
    ? "#eab308"
    : "var(--color-accent)";

  const bgColor = isError
    ? "var(--color-negative-bg)"
    : isSuccess
    ? "var(--color-positive-bg)"
    : "var(--color-surface)";

  return (
    <div
      role="alert"
      style={{
        position: "fixed",
        bottom: "90px",
        left: "50%",
        transform: "translateX(-50%)",
        width: "calc(100% - 32px)",
        maxWidth: "460px",
        backgroundColor: bgColor,
        border: `2px solid ${borderColor}`,
        borderRadius: "var(--radius-control)",
        padding: "12px 14px",
        boxShadow: "0 8px 24px rgba(0, 0, 0, 0.15)",
        zIndex: 40,
        display: "flex",
        alignItems: "flex-start",
        gap: "10px",
        animation: "toast-in var(--dur-state) var(--ease-spring)",
      }}
    >
      <div style={{ flexShrink: 0, marginTop: "2px" }}>
        {isError && <AlertCircle size={20} color="var(--color-negative)" />}
        {isSuccess && <CheckCircle size={20} color="var(--color-positive)" />}
        {isWarning && <AlertTriangle size={20} color="#eab308" />}
        {!isError && !isSuccess && !isWarning && <Info size={20} color="var(--color-accent)" />}
      </div>

      <div style={{ flex: 1, minWidth: 0 }}>
        <div style={{ fontSize: "0.85rem", fontWeight: 800, color: "var(--color-ink)", marginBottom: "2px" }}>
          {toast.title}
        </div>
        <div style={{ fontSize: "0.8rem", color: "var(--color-ink)", lineHeight: 1.35 }}>
          {toast.message}
        </div>
      </div>

      <button
        type="button"
        onClick={onDismiss}
        style={{
          padding: "4px",
          color: "var(--color-ink-muted)",
          flexShrink: 0,
        }}
        aria-label="Dismiss"
      >
        <X size={16} />
      </button>

      <style>{`
        @keyframes toast-in {
          from {
            opacity: 0;
            transform: translate(-50%, 12px) scale(0.96);
          }
          to {
            opacity: 1;
            transform: translate(-50%, 0) scale(1);
          }
        }
      `}</style>
    </div>
  );
};
