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
} from "lucide-react";

interface HeaderProps {
  timerMs: number;
  solvedCount: number;
  totalCount: number;
  theme: "light" | "dark";
  onToggleTheme: () => void;
  onHint: () => void;
  onAutoSolve: () => void;
  onRestart: () => void;
  onOpenSettings: () => void;
  onOpenMenu: () => void;
  lang: "vi" | "en";
  isBusy?: boolean;
}

export const Header: React.FC<HeaderProps> = ({
  timerMs,
  solvedCount,
  totalCount,
  theme,
  onToggleTheme,
  onHint,
  onAutoSolve,
  onRestart,
  onOpenSettings,
  onOpenMenu,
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
      {/* Left: Brand title & solved counter */}
      <div style={{ display: "flex", alignItems: "center", gap: "10px" }}>
        <div
          style={{
            width: "36px",
            height: "36px",
            borderRadius: "10px",
            background: "var(--color-accent)",
            color: "#ffffff",
            display: "grid",
            placeItems: "center",
            boxShadow: "0 2px 0 var(--color-accent-hover)",
          }}
        >
          <Search size={20} strokeWidth={2.5} />
        </div>
        <div>
          <h1 style={{ fontSize: "1.15rem", fontWeight: 800, color: "var(--color-ink)", letterSpacing: "-0.02em" }}>
            Griductive
          </h1>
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
        {/* Hint button */}
        <button
          type="button"
          onClick={onHint}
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
            color: "var(--color-ink)",
          }}
          title={lang === "vi" ? "Gợi ý nước đi tiếp theo" : "Get a hint"}
        >
          <Lightbulb size={16} color="#eab308" />
          <span style={{ display: "none" }} className="header-btn-text">
            {lang === "vi" ? "Gợi ý" : "Hint"}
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
