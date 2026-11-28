import React, { useState, useRef, useEffect } from "react";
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
  MoreVertical,
  X,
  ChevronLeft,
  BarChart2,
  MonitorPlay,
  Trophy,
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
  onCompare?: () => void;
  onDemo?: () => void;
  isDemoActive?: boolean;
  onRestart: () => void;
  isMarkMode?: boolean;
  onToggleMarkMode?: () => void;
  onOpenSettings: () => void;
  onOpenMenu: () => void;
  onBackToMenu: () => void;
  isWon?: boolean;
  onShowVictory?: () => void;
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
  onCompare,
  onDemo,
  isDemoActive = false,
  onRestart,
  isMarkMode = false,
  onToggleMarkMode,
  onOpenSettings,
  onOpenMenu,
  onBackToMenu,
  isWon = false,
  onShowVictory,
  lang,
  isBusy = false,
}) => {
  const [isMobileMenuOpen, setIsMobileMenuOpen] = useState(false);
  const menuRef = useRef<HTMLDivElement>(null);

  // Close mobile dropdown menu when clicking outside
  useEffect(() => {
    const handleOutsideClick = (e: MouseEvent) => {
      if (menuRef.current && !menuRef.current.contains(e.target as Node)) {
        setIsMobileMenuOpen(false);
      }
    };
    if (isMobileMenuOpen) {
      document.addEventListener("mousedown", handleOutsideClick);
    }
    return () => document.removeEventListener("mousedown", handleOutsideClick);
  }, [isMobileMenuOpen]);

  return (
    <header
      style={{
        display: "flex",
        alignItems: "center",
        justifyContent: "space-between",
        padding: "8px 12px",
        background: "var(--color-surface)",
        borderBottom: "2px solid var(--color-line)",
        position: "sticky",
        top: 0,
        zIndex: 20,
        gap: "8px",
      }}
    >
      {/* Left: Brand title, level badge & Menu button */}
      <div style={{ display: "flex", alignItems: "center", gap: "8px", minWidth: 0 }}>
        <button
          type="button"
          onClick={onBackToMenu}
          style={{
            display: "flex",
            alignItems: "center",
            gap: "4px",
            padding: "var(--header-menu-btn-padding, 6px 8px)",
            borderRadius: "var(--radius-control)",
            background: "var(--color-surface-raised)",
            border: "1px solid var(--color-line)",
            fontWeight: 800,
            fontSize: "var(--header-menu-btn-font, 0.8rem)",
            color: "var(--color-ink)",
            flexShrink: 0,
          }}
          title={lang === "vi" ? "Về màn hình chính" : "Return to Menu"}
        >
          <ChevronLeft size={16} strokeWidth={2.5} color="var(--color-accent)" />
          <span>Menu</span>
        </button>

        <div style={{ minWidth: 0, overflow: "hidden" }}>
          <div style={{ display: "flex", alignItems: "center", gap: "5px" }}>
            <span
              style={{
                fontSize: "var(--header-title-font, 0.92rem)",
                fontWeight: 800,
                color: "var(--color-ink)",
                letterSpacing: "-0.02em",
                whiteSpace: "nowrap",
                overflow: "hidden",
                textOverflow: "ellipsis",
                maxWidth: "var(--header-title-max-width, 160px)",
              }}
              title={levelName || "Griductive"}
            >
              {levelName || "Griductive"}
            </span>
            <span
              style={{
                fontSize: "var(--header-badge-font, 0.68rem)",
                fontWeight: 800,
                background: "var(--color-surface-raised)",
                color: "var(--color-accent)",
                padding: "1px 5px",
                borderRadius: "var(--radius-chip)",
                border: "1px solid var(--color-line)",
                flexShrink: 0,
              }}
            >
              {gridSize}x{gridSize}
            </span>
          </div>
          <div
            style={{
              fontSize: "var(--header-sub-font, 0.7rem)",
              color: "var(--color-ink-muted)",
              fontWeight: 600,
              whiteSpace: "nowrap",
            }}
          >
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
          padding: "var(--header-timer-padding, 5px 10px)",
          borderRadius: "var(--radius-chip)",
          fontSize: "var(--header-timer-font, 0.88rem)",
          fontWeight: 700,
          color: "var(--color-ink)",
          display: "flex",
          alignItems: "center",
          gap: "5px",
          flexShrink: 0,
        }}
        title={lang === "vi" ? "Thời gian phá án" : "Elapsed time"}
      >
        <span
          style={{
            display: "inline-block",
            width: "7px",
            height: "7px",
            borderRadius: "50%",
            background: "var(--color-accent)",
          }}
        />
        {formatClock(timerMs)}
      </div>

      {/* Right Controls: Desktop Layout (Full buttons with text) */}
      <div className="header-desktop-actions">
        {/* Victory Stats button (shown when puzzle is won) */}
        {isWon && onShowVictory && (
          <button
            type="button"
            onClick={onShowVictory}
            style={{
              display: "flex",
              alignItems: "center",
              gap: "5px",
              background: "var(--color-positive-bg)",
              border: "1.5px solid var(--color-positive)",
              padding: "var(--header-btn-padding, 6px 10px)",
              borderRadius: "var(--radius-control)",
              fontSize: "var(--header-btn-font, 0.8rem)",
              fontWeight: 800,
              color: "var(--color-positive)",
            }}
            title={lang === "vi" ? "Xem thành tích" : "Victory Stats"}
          >
            <Trophy size={16} color="var(--color-positive)" />
            <span style={{ fontSize: "var(--header-btn-font, 0.78rem)" }}>
              {lang === "vi" ? "Thành tích" : "Stats"}
            </span>
          </button>
        )}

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
              padding: "var(--header-btn-padding, 6px 11px)",
              borderRadius: "var(--radius-control)",
              fontSize: "var(--header-btn-font, 0.8rem)",
              fontWeight: 800,
              color: isMarkMode ? "#ffffff" : "var(--color-ink)",
              boxShadow: isMarkMode ? "0 0 10px rgba(59, 130, 246, 0.45)" : "none",
              transition: "all var(--dur-state) ease",
            }}
            title={
              lang === "vi"
                ? "Bật/Tắt chế độ đánh dấu màu (hoặc giữ Shift + Click vào thẻ)"
                : "Toggle mark mode (or Shift + Click card)"
            }
          >
            <Highlighter size={16} color={isMarkMode ? "#ffffff" : "var(--color-accent)"} />
            <span style={{ fontSize: "var(--header-btn-font, 0.78rem)" }}>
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
          disabled={isBusy || isDemoActive}
          data-hint-keep="true"
          style={{
            display: "flex",
            alignItems: "center",
            gap: "5px",
            background: isHintActive ? "rgba(234, 179, 8, 0.18)" : "var(--color-surface-raised)",
            border: `1.5px solid ${isHintActive ? "#eab308" : "var(--color-line)"}`,
            padding: "var(--header-btn-padding, 6px 11px)",
            borderRadius: "var(--radius-control)",
            fontSize: "var(--header-btn-font, 0.8rem)",
            fontWeight: 800,
            color: isHintActive ? "#ca8a04" : "var(--color-ink)",
            boxShadow: isHintActive ? "0 0 10px rgba(234, 179, 8, 0.45)" : "none",
            transition: "all var(--dur-state) ease",
          }}
          title={lang === "vi" ? "Gợi ý nước đi tiếp theo" : "Get a hint"}
        >
          <Lightbulb size={16} color="#eab308" />
          <span style={{ fontSize: "var(--header-btn-font, 0.78rem)" }}>
            {lang === "vi" ? "Gợi ý" : "Hint"}
          </span>
        </button>

        {/* Auto solve button */}
        <button
          type="button"
          onClick={onAutoSolve}
          disabled={isBusy || isDemoActive}
          style={{
            display: "flex",
            alignItems: "center",
            gap: "4px",
            background: "var(--color-surface-raised)",
            border: "1px solid var(--color-line)",
            padding: "var(--header-btn-padding, 6px 10px)",
            borderRadius: "var(--radius-control)",
            fontSize: "var(--header-btn-font, 0.8rem)",
            fontWeight: 700,
            color: "var(--color-accent)",
          }}
          title={lang === "vi" ? "Tự động giải suy luận" : "Auto solve remaining"}
        >
          <Play size={16} />
        </button>

        {/* Step-by-step algorithm demo */}
        {onDemo && (
          <button
            type="button"
            onClick={onDemo}
            disabled={isBusy && !isDemoActive}
            aria-pressed={isDemoActive}
            style={{
              display: "flex",
              alignItems: "center",
              gap: "5px",
              background: isDemoActive ? "var(--color-accent)" : "var(--color-surface-raised)",
              border: `1.5px solid ${isDemoActive ? "var(--color-accent)" : "var(--color-line)"}`,
              padding: "var(--header-btn-padding, 6px 10px)",
              borderRadius: "var(--radius-control)",
              fontSize: "var(--header-btn-font, 0.8rem)",
              fontWeight: 700,
              color: isDemoActive ? "#ffffff" : "var(--color-ink)",
            }}
            title={lang === "vi" ? "Demo từng bước suy diễn của Logic Agent" : "Step-by-step Logic Agent demo"}
          >
            <MonitorPlay size={16} color={isDemoActive ? "#ffffff" : "var(--color-accent)"} />
            <span style={{ fontSize: "var(--header-btn-font, 0.78rem)" }}>Demo</span>
          </button>
        )}

        {/* Compare algorithms button */}
        {onCompare && (
          <button
            type="button"
            onClick={onCompare}
            disabled={isBusy}
            style={{
              display: "flex",
              alignItems: "center",
              gap: "5px",
              background: "var(--color-surface-raised)",
              border: "1px solid var(--color-line)",
              padding: "var(--header-btn-padding, 6px 10px)",
              borderRadius: "var(--radius-control)",
              fontSize: "var(--header-btn-font, 0.8rem)",
              fontWeight: 700,
              color: "var(--color-ink)",
            }}
            title={lang === "vi" ? "So sánh DPLL & Vương Hạo" : "Compare DPLL & Wang"}
          >
            <BarChart2 size={16} color="var(--color-accent)" />
            <span style={{ fontSize: "var(--header-btn-font, 0.78rem)" }}>
              {lang === "vi" ? "So sánh" : "Compare"}
            </span>
          </button>
        )}

        {/* Restart button */}
        <button
          type="button"
          onClick={onRestart}
          disabled={isBusy}
          style={{
            padding: "var(--header-icon-btn-padding, 8px)",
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
            padding: "var(--header-icon-btn-padding, 8px)",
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
            padding: "var(--header-icon-btn-padding, 8px)",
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
            padding: "var(--header-icon-btn-padding, 8px)",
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

      {/* Right Controls: Mobile Layout (Compact icon buttons + More dropdown) */}
      <div className="header-mobile-actions" ref={menuRef} style={{ position: "relative" }}>
        {/* Mobile Mark Button */}
        {onToggleMarkMode && (
          <button
            type="button"
            onClick={onToggleMarkMode}
            disabled={isBusy}
            style={{
              padding: "7px",
              borderRadius: "var(--radius-control)",
              background: isMarkMode ? "var(--color-accent)" : "var(--color-surface-raised)",
              border: `1.5px solid ${isMarkMode ? "var(--color-accent)" : "var(--color-line)"}`,
              color: isMarkMode ? "#ffffff" : "var(--color-accent)",
              display: "grid",
              placeItems: "center",
            }}
            title={lang === "vi" ? "Đánh dấu màu" : "Mark mode"}
          >
            <Highlighter size={17} />
          </button>
        )}

        {/* Mobile Hint Button */}
        <button
          type="button"
          onClick={onHint}
          disabled={isBusy || isDemoActive}
          data-hint-keep="true"
          style={{
            padding: "7px",
            borderRadius: "var(--radius-control)",
            background: isHintActive ? "rgba(234, 179, 8, 0.22)" : "var(--color-surface-raised)",
            border: `1.5px solid ${isHintActive ? "#eab308" : "var(--color-line)"}`,
            color: isHintActive ? "#ca8a04" : "var(--color-ink)",
            boxShadow: isHintActive ? "0 0 10px rgba(234, 179, 8, 0.55)" : "none",
            display: "grid",
            placeItems: "center",
          }}
          title={lang === "vi" ? "Gợi ý" : "Hint"}
        >
          <Lightbulb size={17} color="#eab308" />
        </button>

        {/* Mobile More Actions Trigger */}
        <button
          type="button"
          onClick={() => setIsMobileMenuOpen(!isMobileMenuOpen)}
          style={{
            padding: "7px",
            borderRadius: "var(--radius-control)",
            background: isMobileMenuOpen ? "var(--color-surface-raised)" : "var(--color-surface)",
            border: "1.5px solid var(--color-line)",
            color: "var(--color-ink)",
            display: "grid",
            placeItems: "center",
          }}
          title={lang === "vi" ? "Thao tác khác" : "More actions"}
        >
          {isMobileMenuOpen ? <X size={17} /> : <MoreVertical size={17} />}
        </button>

        {/* Mobile Dropdown Menu Popup */}
        {isMobileMenuOpen && (
          <div
            style={{
              position: "absolute",
              top: "calc(100% + 8px)",
              right: 0,
              width: "210px",
              backgroundColor: "var(--color-surface)",
              border: "2px solid var(--color-line)",
              borderRadius: "var(--radius-control)",
              boxShadow: "var(--shadow-modal)",
              padding: "6px",
              zIndex: 100,
              display: "flex",
              flexDirection: "column",
              gap: "4px",
              animation: "popup-spring 180ms ease-out",
            }}
          >
            {/* Auto Solve */}
            <button
              type="button"
              onClick={() => {
                setIsMobileMenuOpen(false);
                onAutoSolve();
              }}
              disabled={isBusy || isDemoActive}
              style={{
                display: "flex",
                alignItems: "center",
                gap: "10px",
                padding: "10px 12px",
                borderRadius: "var(--radius-control)",
                color: "var(--color-accent)",
                fontWeight: 700,
                fontSize: "0.85rem",
                textAlign: "left",
                width: "100%",
              }}
            >
              <Play size={16} />
              <span>{lang === "vi" ? "Tự động giải" : "Auto Solve"}</span>
            </button>

            {/* Algorithm demo */}
            {onDemo && (
              <button
                type="button"
                onClick={() => {
                  setIsMobileMenuOpen(false);
                  onDemo();
                }}
                disabled={isBusy && !isDemoActive}
                style={{
                  display: "flex",
                  alignItems: "center",
                  gap: "10px",
                  padding: "10px 12px",
                  borderRadius: "var(--radius-control)",
                  color: "var(--color-ink)",
                  fontWeight: 700,
                  fontSize: "0.85rem",
                  textAlign: "left",
                  width: "100%",
                }}
              >
                <MonitorPlay size={16} color="var(--color-accent)" />
                <span>
                  {isDemoActive
                    ? lang === "vi" ? "Thoát demo suy diễn" : "Exit deduction demo"
                    : lang === "vi" ? "Demo suy diễn" : "Deduction demo"}
                </span>
              </button>
            )}

            {/* Compare Algorithms */}
            {onCompare && (
              <button
                type="button"
                onClick={() => {
                  setIsMobileMenuOpen(false);
                  onCompare();
                }}
                disabled={isBusy}
                style={{
                  display: "flex",
                  alignItems: "center",
                  gap: "10px",
                  padding: "10px 12px",
                  borderRadius: "var(--radius-control)",
                  color: "var(--color-ink)",
                  fontWeight: 700,
                  fontSize: "0.85rem",
                  textAlign: "left",
                  width: "100%",
                }}
              >
                <BarChart2 size={16} color="var(--color-accent)" />
                <span>{lang === "vi" ? "So sánh thuật toán" : "Compare Algorithms"}</span>
              </button>
            )}

            {/* Restart Puzzle */}
            <button
              type="button"
              onClick={() => {
                setIsMobileMenuOpen(false);
                onRestart();
              }}
              disabled={isBusy}
              style={{
                display: "flex",
                alignItems: "center",
                gap: "10px",
                padding: "10px 12px",
                borderRadius: "var(--radius-control)",
                color: "var(--color-ink)",
                fontWeight: 700,
                fontSize: "0.85rem",
                textAlign: "left",
                width: "100%",
              }}
            >
              <RotateCcw size={16} color="var(--color-ink-muted)" />
              <span>{lang === "vi" ? "Chơi lại từ đầu" : "Restart Puzzle"}</span>
            </button>

            {/* Theme Toggle */}
            <button
              type="button"
              onClick={() => {
                setIsMobileMenuOpen(false);
                onToggleTheme();
              }}
              style={{
                display: "flex",
                alignItems: "center",
                gap: "10px",
                padding: "10px 12px",
                borderRadius: "var(--radius-control)",
                color: "var(--color-ink)",
                fontWeight: 700,
                fontSize: "0.85rem",
                textAlign: "left",
                width: "100%",
              }}
            >
              {theme === "dark" ? <Sun size={16} color="#f59e0b" /> : <Moon size={16} />}
              <span>{theme === "dark" ? (lang === "vi" ? "Giao diện Sáng" : "Light Mode") : (lang === "vi" ? "Giao diện Tối" : "Dark Mode")}</span>
            </button>

            <div style={{ height: "1px", background: "var(--color-line)", margin: "2px 0" }} />

            {/* Settings */}
            <button
              type="button"
              onClick={() => {
                setIsMobileMenuOpen(false);
                onOpenSettings();
              }}
              style={{
                display: "flex",
                alignItems: "center",
                gap: "10px",
                padding: "10px 12px",
                borderRadius: "var(--radius-control)",
                color: "var(--color-ink)",
                fontWeight: 700,
                fontSize: "0.85rem",
                textAlign: "left",
                width: "100%",
              }}
            >
              <SettingsIcon size={16} />
              <span>{lang === "vi" ? "Cài đặt" : "Settings"}</span>
            </button>

            {/* Help / Rules */}
            <button
              type="button"
              onClick={() => {
                setIsMobileMenuOpen(false);
                onOpenMenu();
              }}
              style={{
                display: "flex",
                alignItems: "center",
                gap: "10px",
                padding: "10px 12px",
                borderRadius: "var(--radius-control)",
                color: "var(--color-ink)",
                fontWeight: 700,
                fontSize: "0.85rem",
                textAlign: "left",
                width: "100%",
              }}
            >
              <HelpCircle size={16} />
              <span>{lang === "vi" ? "Luật chơi" : "How to Play"}</span>
            </button>
          </div>
        )}
      </div>
    </header>
  );
};
