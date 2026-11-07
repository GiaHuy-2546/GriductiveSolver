import React from "react";
import { SettingsConfig } from "../types";
import { X, Sun, Moon, Volume2, VolumeX, Eye, Globe, Server, UserCheck } from "lucide-react";
import { getSessionId } from "../api";

interface SettingsModalProps {
  isOpen: boolean;
  onClose: () => void;
  settings: SettingsConfig;
  onUpdateSettings: (newSettings: Partial<SettingsConfig>) => void;
  apiUrl: string;
  sessionId?: string;
  onResetSession?: () => void;
}

export const SettingsModal: React.FC<SettingsModalProps> = ({
  isOpen,
  onClose,
  settings,
  onUpdateSettings,
  apiUrl,
  sessionId,
  onResetSession,
}) => {
  if (!isOpen) return null;

  return (
    <div
      style={{
        position: "fixed",
        inset: 0,
        backgroundColor: "rgba(15, 23, 42, 0.6)",
        backdropFilter: "blur(4px)",
        display: "grid",
        placeItems: "center",
        zIndex: 50,
        padding: "16px",
      }}
      onClick={onClose}
    >
      <div
        style={{
          width: "100%",
          maxWidth: "440px",
          maxHeight: "90dvh",
          overflowY: "auto",
          backgroundColor: "var(--color-surface)",
          border: "2px solid var(--color-line)",
          borderRadius: "var(--radius-panel)",
          boxShadow: "var(--shadow-modal)",
          padding: "20px",
          color: "var(--color-ink)",
        }}
        onClick={(e) => e.stopPropagation()}
      >
        {/* Modal Header */}
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: "16px" }}>
          <h2 style={{ fontSize: "1.2rem", fontWeight: 800 }}>
            {settings.language === "vi" ? "Cài đặt trò chơi" : "Game Settings"}
          </h2>
          <button
            type="button"
            onClick={onClose}
            style={{
              padding: "6px",
              borderRadius: "50%",
              color: "var(--color-ink-muted)",
              display: "grid",
              placeItems: "center",
            }}
          >
            <X size={20} />
          </button>
        </div>

        {/* Setting 1: Theme */}
        <div style={{ marginBottom: "16px" }}>
          <label style={{ fontSize: "0.85rem", fontWeight: 700, marginBottom: "8px", display: "block" }}>
            {settings.language === "vi" ? "Giao diện (Theme)" : "Appearance"}
          </label>
          <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: "8px" }}>
            <button
              type="button"
              onClick={() => onUpdateSettings({ theme: "light" })}
              style={{
                display: "flex",
                alignItems: "center",
                justifyContent: "center",
                gap: "8px",
                padding: "10px",
                borderRadius: "var(--radius-control)",
                border: `2px solid ${settings.theme === "light" ? "var(--color-accent)" : "var(--color-line)"}`,
                background: settings.theme === "light" ? "var(--color-surface-raised)" : "transparent",
                fontWeight: 700,
                fontSize: "0.85rem",
              }}
            >
              <Sun size={16} color="#f59e0b" />
              <span>{settings.language === "vi" ? "Sáng (Light)" : "Light"}</span>
            </button>
            <button
              type="button"
              onClick={() => onUpdateSettings({ theme: "dark" })}
              style={{
                display: "flex",
                alignItems: "center",
                justifyContent: "center",
                gap: "8px",
                padding: "10px",
                borderRadius: "var(--radius-control)",
                border: `2px solid ${settings.theme === "dark" ? "var(--color-accent)" : "var(--color-line)"}`,
                background: settings.theme === "dark" ? "var(--color-surface-raised)" : "transparent",
                fontWeight: 700,
                fontSize: "0.85rem",
              }}
            >
              <Moon size={16} />
              <span>{settings.language === "vi" ? "Tối (Dark)" : "Dark"}</span>
            </button>
          </div>
        </div>

        {/* Setting 2: Language */}
        <div style={{ marginBottom: "16px" }}>
          <label style={{ fontSize: "0.85rem", fontWeight: 700, marginBottom: "8px", display: "block" }}>
            {settings.language === "vi" ? "Ngôn ngữ (Language)" : "Language"}
          </label>
          <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: "8px" }}>
            <button
              type="button"
              onClick={() => onUpdateSettings({ language: "vi" })}
              style={{
                display: "flex",
                alignItems: "center",
                justifyContent: "center",
                gap: "6px",
                padding: "10px",
                borderRadius: "var(--radius-control)",
                border: `2px solid ${settings.language === "vi" ? "var(--color-accent)" : "var(--color-line)"}`,
                background: settings.language === "vi" ? "var(--color-surface-raised)" : "transparent",
                fontWeight: 700,
                fontSize: "0.85rem",
              }}
            >
              <Globe size={16} />
              <span>Tiếng Việt</span>
            </button>
            <button
              type="button"
              onClick={() => onUpdateSettings({ language: "en" })}
              style={{
                display: "flex",
                alignItems: "center",
                justifyContent: "center",
                gap: "6px",
                padding: "10px",
                borderRadius: "var(--radius-control)",
                border: `2px solid ${settings.language === "en" ? "var(--color-accent)" : "var(--color-line)"}`,
                background: settings.language === "en" ? "var(--color-surface-raised)" : "transparent",
                fontWeight: 700,
                fontSize: "0.85rem",
              }}
            >
              <Globe size={16} />
              <span>English</span>
            </button>
          </div>
        </div>

        {/* Setting 3: Sound */}
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", padding: "10px 0", borderTop: "1px solid var(--color-line)" }}>
          <div style={{ display: "flex", alignItems: "center", gap: "8px" }}>
            {settings.soundEnabled ? <Volume2 size={18} color="var(--color-accent)" /> : <VolumeX size={18} color="var(--color-ink-muted)" />}
            <div>
              <div style={{ fontWeight: 700, fontSize: "0.9rem" }}>
                {settings.language === "vi" ? "Hiệu ứng âm thanh" : "Sound Effects"}
              </div>
              <div style={{ fontSize: "0.75rem", color: "var(--color-ink-muted)" }}>
                {settings.language === "vi" ? "Tiếng click, lật thẻ và chuông thắng" : "Synthesized tactile clicks and chimes"}
              </div>
            </div>
          </div>
          <button
            type="button"
            onClick={() => onUpdateSettings({ soundEnabled: !settings.soundEnabled })}
            style={{
              padding: "6px 14px",
              borderRadius: "var(--radius-chip)",
              fontWeight: 800,
              fontSize: "0.8rem",
              background: settings.soundEnabled ? "var(--color-positive-bg)" : "var(--color-surface-raised)",
              color: settings.soundEnabled ? "var(--color-positive)" : "var(--color-ink-muted)",
              border: "1px solid var(--color-line)",
            }}
          >
            {settings.soundEnabled ? (settings.language === "vi" ? "BẬT" : "ON") : (settings.language === "vi" ? "TẮT" : "OFF")}
          </button>
        </div>

        {/* Setting 4: Reduced Motion */}
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", padding: "10px 0", borderTop: "1px solid var(--color-line)" }}>
          <div style={{ display: "flex", alignItems: "center", gap: "8px" }}>
            <Eye size={18} color="var(--color-accent)" />
            <div>
              <div style={{ fontWeight: 700, fontSize: "0.9rem" }}>
                {settings.language === "vi" ? "Giảm chuyển động (Reduced Motion)" : "Reduced Motion"}
              </div>
              <div style={{ fontSize: "0.75rem", color: "var(--color-ink-muted)" }}>
                {settings.language === "vi" ? "Tắt hiệu ứng lật thẻ và rung lắc" : "Disables 3D flip and shake animations"}
              </div>
            </div>
          </div>
          <button
            type="button"
            onClick={() => onUpdateSettings({ reducedMotion: !settings.reducedMotion })}
            style={{
              padding: "6px 14px",
              borderRadius: "var(--radius-chip)",
              fontWeight: 800,
              fontSize: "0.8rem",
              background: settings.reducedMotion ? "var(--color-positive-bg)" : "var(--color-surface-raised)",
              color: settings.reducedMotion ? "var(--color-positive)" : "var(--color-ink-muted)",
              border: "1px solid var(--color-line)",
            }}
          >
            {settings.reducedMotion ? (settings.language === "vi" ? "BẬT" : "ON") : (settings.language === "vi" ? "TẮT" : "OFF")}
          </button>
        </div>

        {/* Private Session Info */}
        <div style={{ marginTop: "12px", paddingTop: "10px", borderTop: "1px solid var(--color-line)", fontSize: "0.75rem", color: "var(--color-ink-muted)" }}>
          <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: "4px" }}>
            <div style={{ display: "flex", alignItems: "center", gap: "6px" }}>
              <UserCheck size={14} color="var(--color-positive)" />
              <span style={{ fontWeight: 700 }}>
                {settings.language === "vi" ? "Không gian chơi riêng (Session ID):" : "Private Session ID:"}
              </span>
            </div>
            {onResetSession && (
              <button
                type="button"
                onClick={onResetSession}
                style={{
                  padding: "2px 8px",
                  borderRadius: "var(--radius-chip)",
                  fontSize: "0.7rem",
                  fontWeight: 700,
                  background: "var(--color-surface-raised)",
                  color: "var(--color-ink)",
                  border: "1px solid var(--color-line)",
                }}
              >
                {settings.language === "vi" ? "Tạo phòng mới" : "New Room"}
              </button>
            )}
          </div>
          <code style={{ background: "var(--color-surface-raised)", padding: "4px 8px", borderRadius: "4px", display: "block", overflowX: "auto", fontFamily: "var(--font-mono)" }}>
            {sessionId || getSessionId()}
          </code>
          <div style={{ fontSize: "0.7rem", color: "var(--color-ink-muted)", marginTop: "4px" }}>
            {settings.language === "vi"
              ? "Mỗi người có một không gian độc lập, không bị xung đột tiến trình khi chơi cùng lúc."
              : "Each player plays in an isolated session without interference."}
          </div>
        </div>

        {/* Backend API Info */}
        <div style={{ marginTop: "12px", paddingTop: "10px", borderTop: "1px solid var(--color-line)", fontSize: "0.75rem", color: "var(--color-ink-muted)" }}>
          <div style={{ display: "flex", alignItems: "center", gap: "6px", marginBottom: "4px" }}>
            <Server size={14} />
            <span style={{ fontWeight: 700 }}>Backend API URL:</span>
          </div>
          <code style={{ background: "var(--color-surface-raised)", padding: "4px 8px", borderRadius: "4px", display: "block", overflowX: "auto" }}>
            {apiUrl || "(Local proxy: /api -> http://localhost:8000)"}
          </code>
        </div>
      </div>
    </div>
  );
};
