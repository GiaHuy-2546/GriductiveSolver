import React, { useState } from "react";
import { formatClock } from "../hooks/useTimer";
import { Trophy, Share2, RotateCcw, Check, Sparkles } from "lucide-react";

interface WinModalProps {
  isOpen: boolean;
  onRestart: () => void;
  timerMs: number;
  totalCards: number;
  lang: "vi" | "en";
}

export const WinModal: React.FC<WinModalProps> = ({
  isOpen,
  onRestart,
  timerMs,
  totalCards,
  lang,
}) => {
  const [copied, setCopied] = useState(false);

  if (!isOpen) return null;

  const handleShare = () => {
    const text = `🔍 Griductive Solver - Case Solved!\n⏱️ Time: ${formatClock(timerMs)}\n🧩 Solved: ${totalCards}/${totalCards} characters with ZERO guesswork!\nPlay at: ${window.location.href}`;
    navigator.clipboard.writeText(text).then(() => {
      setCopied(true);
      setTimeout(() => setCopied(false), 2500);
    });
  };

  return (
    <div
      style={{
        position: "fixed",
        inset: 0,
        backgroundColor: "rgba(15, 23, 42, 0.75)",
        backdropFilter: "blur(6px)",
        display: "grid",
        placeItems: "center",
        zIndex: 60,
        padding: "16px",
      }}
    >
      <div
        style={{
          width: "100%",
          maxWidth: "420px",
          backgroundColor: "var(--color-surface)",
          border: "3px solid var(--color-positive)",
          borderRadius: "var(--radius-panel)",
          boxShadow: "var(--shadow-modal)",
          padding: "28px 24px",
          textAlign: "center",
          color: "var(--color-ink)",
        }}
      >
        {/* Trophy icon with glowing circular ring */}
        <div
          style={{
            width: "68px",
            height: "68px",
            borderRadius: "50%",
            background: "var(--color-positive-bg)",
            color: "var(--color-positive)",
            display: "grid",
            placeItems: "center",
            margin: "0 auto 16px auto",
            border: "2px solid var(--color-positive)",
          }}
        >
          <Trophy size={36} />
        </div>

        <h2 style={{ fontSize: "1.45rem", fontWeight: 800, color: "var(--color-ink)", marginBottom: "6px" }}>
          {lang === "vi" ? "VỤ ÁN ĐÃ SÁNG TỎ!" : "CASE FULLY SOLVED!"}
        </h2>
        <p style={{ fontSize: "0.88rem", color: "var(--color-ink-muted)", margin: "0 0 20px 0" }}>
          {lang === "vi"
            ? "Tuyệt vời! Bạn đã vạch trần toàn bộ các nhân vật thuần túy bằng suy luận logic mà không cần đoán mò."
            : "Brilliant deduction! You uncovered all character roles strictly through logic with zero guessing."}
        </p>

        {/* Stats card */}
        <div
          style={{
            display: "grid",
            gridTemplateColumns: "1fr 1fr",
            gap: "10px",
            background: "var(--color-surface-raised)",
            padding: "14px",
            borderRadius: "var(--radius-control)",
            border: "1px solid var(--color-line)",
            marginBottom: "20px",
          }}
        >
          <div>
            <div style={{ fontSize: "0.75rem", color: "var(--color-ink-muted)", fontWeight: 700 }}>
              {lang === "vi" ? "THỜI GIAN" : "TIME"}
            </div>
            <div className="tabular" style={{ fontSize: "1.25rem", fontWeight: 800, color: "var(--color-accent)" }}>
              {formatClock(timerMs)}
            </div>
          </div>
          <div>
            <div style={{ fontSize: "0.75rem", color: "var(--color-ink-muted)", fontWeight: 700 }}>
              {lang === "vi" ? "ĐOÁN MÒ" : "GUESSES"}
            </div>
            <div style={{ fontSize: "1.25rem", fontWeight: 800, color: "var(--color-positive)" }}>
              0
            </div>
          </div>
        </div>

        {/* Action buttons */}
        <div style={{ display: "flex", flexDirection: "column", gap: "10px" }}>
          <button
            type="button"
            onClick={handleShare}
            style={{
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
            {copied ? <Check size={18} /> : <Share2 size={18} />}
            <span>
              {copied
                ? lang === "vi" ? "Đã sao chép kết quả!" : "Copied to clipboard!"
                : lang === "vi" ? "Chia sẻ chiến thắng" : "Share Results"}
            </span>
          </button>

          <button
            type="button"
            onClick={onRestart}
            style={{
              display: "flex",
              alignItems: "center",
              justifyContent: "center",
              gap: "8px",
              padding: "12px",
              borderRadius: "var(--radius-control)",
              background: "var(--color-surface-raised)",
              color: "var(--color-ink)",
              fontWeight: 700,
              fontSize: "0.9rem",
              border: "1.5px solid var(--color-line)",
            }}
          >
            <RotateCcw size={16} />
            <span>{lang === "vi" ? "Chơi lại màn này" : "Play Again"}</span>
          </button>
        </div>
      </div>
    </div>
  );
};
