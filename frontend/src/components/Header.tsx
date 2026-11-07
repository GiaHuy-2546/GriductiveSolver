import React from "react";
import { formatClock } from "../hooks/useTimer";
import {
  Lightbulb,
  RotateCcw,
  Play,
  Settings as SettingsIcon,
  HelpCircle,
  Sun,
  Moon,
  Search,
  Highlighter,
} from "lucide-react";

interface HeaderProps {
  levelName?: string;
  gridSize?: number;
  timerMs: number;
  solvedCount: number;
  totalCount: number;
  theme: "light" | "dark";
  onToggleTheme: () => void;
  onHint: () => void;
  isHintActive?: boolean;
  onAutoSolve: () => void;
  onRestart: () => void;
  isMarkMode?: boolean;
  onToggleMarkMode?: () => void;
  onOpenSettings: () => void;
  onOpenMenu: () => void;
  onBackToMenu: () => void;
  lang: "vi" | "en";
  isBusy?: boolean;
}

export const Header: React.FC<HeaderProps> = ({
  levelName,
  gridSize = 3,
  timerMs,
  solvedCount,
  totalCount,
  theme,
  onToggleTheme,
  onHint,
  isHintActive = false,
  onAutoSolve,
  onRestart,
  isMarkMode = false,
  onToggleMarkMode,
  onOpenSettings,
  onOpenMenu,
  onBackToMenu,
  lang,
  isBusy = false,
}) => {
  return (
    <header
      style={{
        display: "flex",
        alignItems: "center",
        justifyContent: "space-between",
        padding: "12px 16px",
        background: "var(--color-surface)",
        borderBottom: "2px solid var(--color-line)",
        position: "sticky",
        top: 0,
        zIndex: 20,
      }}
    >
      {/* Left: Brand title, level badge & Menu button */}
      <div style={{ display: "flex", alignItems: "center", gap: "10px" }}>
        <button
          type="button"
          onClick={onBackToMenu}
          style={{
            display: "flex",
            alignItems: "center",
            gap: "6px",
            padding: "6px 10px",
            borderRadius: "var(--radius-control)",
            background: "var(--color-surface-raised)",
            border: "1px solid var(--color-line)",
            fontWeight: 800,
            fontSize: "0.82rem",
            color: "var(--color-ink)",
          }}
          title={lang === "vi" ? "Về màn hình chính" : "Return to Menu"}
        >
          <Search size={16} strokeWidth={2.5} color="var(--color-accent)" />
          <span>Menu</span>
        </button>

        <div>
          <div style={{ display: "flex", alignItems: "center", gap: "6px" }}>
            <span style={{ fontSize: "1rem", fontWeight: 800, color: "var(--color-ink)", letterSpacing: "-0.02em" }}>
              {levelName || "Griductive"}
            </span>
            <span
              style={{
                fontSize: "0.68rem",
                fontWeight: 800,
                background: "var(--color-surface-raised)",
                color: "var(--color-accent)",
                padding: "1px 6px",
                borderRadius: "var(--radius-chip)",
                border: "1px solid var(--color-line)",
              }}
            >
              {gridSize}x{gridSize}
            </span>
          </div>
          <div style={{ fontSize: "0.72rem", color: "var(--color-ink-muted)", fontWeight: 600 }}>
            {lang === "vi" ? `Tiến độ: ${solvedCount}/${totalCount}` : `Progress: ${solvedCount}/${totalCount}`}
          </div>
        </div>
      </div>

      {/* Middle: Timer pill */}
      <div
        className="tabular"
        style={{
          background: "var(--color-surface-raised)",
          border: "1px solid var(--color-line)",
          padding: "6px 12px",
          borderRadius: "var(--radius-chip)",
          fontSize: "0.95rem",
          fontWeight: 700,
          color: "var(--color-ink)",
          display: "flex",
          alignItems: "center",
          gap: "6px",
        }}
        title={lang === "vi" ? "Thời gian phá án" : "Elapsed time"}
      >
        <span style={{ display: "inline-block", width: "8px", height: "8px", borderRadius: "50%", background: "var(--color-accent)" }} />
        {formatClock(timerMs)}
      </div>

      {/* Right: Quick actions & Menu */}
      <div style={{ display: "flex", alignItems: "center", gap: "6px" }}>
        {/* Mark mode toggle button */}
        {onToggleMarkMode && (
          <button
            type="button"
            onClick={onToggleMarkMode}
            disabled={isBusy}
            style={{
              display: "flex",
              alignItems: "center",
              gap: "5px",
              background: isMarkMode ? "var(--color-accent)" : "var(--color-surface-raised)",
              border: `1.5px solid ${isMarkMode ? "var(--color-accent)" : "var(--color-line)"}`,
              padding: "6px 11px",
              borderRadius: "var(--radius-control)",
              fontSize: "0.8rem",
              fontWeight: 800,
              color: isMarkMode ? "#ffffff" : "var(--color-ink)",
              boxShadow: isMarkMode ? "0 0 10px rgba(59, 130, 246, 0.45)" : "none",
              transition: "all var(--dur-state) ease",
            }}
            title={
              lang === "vi"
                ? "Bật/Tắt chế độ đánh dấu màu (hoặc giữ Shift + Click vào thẻ nhân vật)"
                : "Toggle mark mode (or Shift + Click character card)"
            }
          >
            <Highlighter size={16} color={isMarkMode ? "#ffffff" : "var(--color-accent)"} />
            <span style={{ fontSize: "0.78rem" }}>
              {isMarkMode
                ? lang === "vi" ? "Đánh dấu: BẬT" : "Mark: ON"
                : lang === "vi" ? "Đánh dấu" : "Mark"}
            </span>
          </button>
        )}

        {/* Hint button */}
        <button
          type="button"
          onClick={onHint}
          disabled={isBusy}
          style={{
            display: "flex",
            alignItems: "center",
            gap: "5px",
            background: isHintActive ? "rgba(234, 179, 8, 0.18)" : "var(--color-surface-raised)",
            border: `1.5px solid ${isHintActive ? "#eab308" : "var(--color-line)"}`,
            padding: "6px 11px",
            borderRadius: "var(--radius-control)",
            fontSize: "0.8rem",
            fontWeight: 800,
            color: isHintActive ? "#ca8a04" : "var(--color-ink)",
            boxShadow: isHintActive ? "0 0 10px rgba(234, 179, 8, 0.45)" : "none",
            transition: "all var(--dur-state) ease",
          }}
          title={
            isHintActive
              ? lang === "vi" ? "Click để xem đáp án và giải thích" : "Click to reveal answer"
              : lang === "vi" ? "Gợi ý nước đi tiếp theo" : "Get a hint"
          }
        >
          <Lightbulb size={16} color="#eab308" />
          <span style={{ fontSize: "0.78rem" }}>
            {isHintActive
              ? lang === "vi" ? "Xem đáp án" : "Reveal"
              : lang === "vi" ? "Gợi ý" : "Hint"}
          </span>
        </button>

        {/* Auto solve button */}
        <button
          type="button"
          onClick={onAutoSolve}
          disabled={isBusy}
          style={{
            display: "flex",
            alignItems: "center",
            gap: "4px",
            background: "var(--color-surface-raised)",
            border: "1px solid var(--color-line)",
            padding: "6px 10px",
            borderRadius: "var(--radius-control)",
            fontSize: "0.8rem",
            fontWeight: 700,
            color: "var(--color-accent)",
          }}
          title={lang === "vi" ? "Tự động giải suy luận" : "Auto solve remaining"}
        >
          <Play size={16} />
        </button>

        {/* Restart button */}
        <button
          type="button"
          onClick={onRestart}
          disabled={isBusy}
          style={{
            padding: "8px",
            borderRadius: "var(--radius-control)",
            background: "var(--color-surface-raised)",
            border: "1px solid var(--color-line)",
            color: "var(--color-ink-muted)",
            display: "grid",
            placeItems: "center",
          }}
          title={lang === "vi" ? "Chơi lại từ đầu" : "Restart puzzle"}
        >
          <RotateCcw size={16} />
        </button>

        {/* Theme toggle */}
        <button
          type="button"
          onClick={onToggleTheme}
          style={{
            padding: "8px",
            borderRadius: "var(--radius-control)",
            background: "var(--color-surface-raised)",
            border: "1px solid var(--color-line)",
            color: "var(--color-ink)",
            display: "grid",
            placeItems: "center",
          }}
          title={theme === "dark" ? "Chế độ Sáng" : "Chế độ Tối"}
        >
          {theme === "dark" ? <Sun size={16} color="#f59e0b" /> : <Moon size={16} />}
        </button>

        {/* Settings button */}
        <button
          type="button"
          onClick={onOpenSettings}
          style={{
            padding: "8px",
            borderRadius: "var(--radius-control)",
            background: "var(--color-surface-raised)",
            border: "1px solid var(--color-line)",
            color: "var(--color-ink)",
            display: "grid",
            placeItems: "center",
          }}
          title={lang === "vi" ? "Cài đặt" : "Settings"}
        >
          <SettingsIcon size={16} />
        </button>

        {/* Menu / Help button */}
        <button
          type="button"
          onClick={onOpenMenu}
          style={{
            padding: "8px",
            borderRadius: "var(--radius-control)",
            background: "var(--color-surface-raised)",
            border: "1px solid var(--color-line)",
            color: "var(--color-ink)",
            display: "grid",
            placeItems: "center",
          }}
          title={lang === "vi" ? "Luật chơi & Hướng dẫn" : "How to play"}
        >
          <HelpCircle size={16} />
        </button>
      </div>
    </header>
  );
};
