import React, { useState } from "react";
import { Play, Grid, Settings as SettingsIcon, HelpCircle, ArrowLeft, Shield, Sparkles, CheckCircle2 } from "lucide-react";

export interface LevelInfo {
  id: string;
  name: string;
  name_en: string;
  size: number;
  difficulty: string;
  description: string;
  description_en: string;
  total_cells: number;
}

interface MainMenuProps {
  currentLevelId: string;
  levels: LevelInfo[];
  onSelectLevel: (levelId: string) => void;
  onPlay: () => void;
  onOpenSettings: () => void;
  onOpenHelp: () => void;
  lang: "vi" | "en";
}

export const MainMenu: React.FC<MainMenuProps> = ({
  currentLevelId,
  levels = [],
  onSelectLevel,
  onPlay,
  onOpenSettings,
  onOpenHelp,
  lang,
}) => {
  const [view, setView] = useState<"menu" | "levels">("menu");

  const fallbackLevel: LevelInfo = {
    id: "level_1_3x3",
    name: "Vụ án 1: Tân binh",
    name_en: "Case 1: Novice",
    size: 3,
    difficulty: "Basic",
    description: "Bắt đầu với vụ án nhỏ tại thị trấn 9 cư dân.",
    description_en: "Start with a small mystery in a town of 9 residents.",
    total_cells: 9,
  };

  const safeLevels = levels && levels.length > 0 ? levels : [fallbackLevel];
  const currentLevel = safeLevels.find((l) => l.id === currentLevelId) || safeLevels[0] || fallbackLevel;

  if (view === "levels") {
    return (
      <div
        style={{
          width: "100%",
          maxWidth: "540px",
          margin: "0 auto",
          padding: "24px 16px",
          display: "flex",
          flexDirection: "column",
          gap: "16px",
        }}
      >
        <button
          type="button"
          onClick={() => setView("menu")}
          style={{
            display: "inline-flex",
            alignItems: "center",
            gap: "6px",
            fontSize: "0.9rem",
            fontWeight: 700,
            color: "var(--color-accent)",
            alignSelf: "flex-start",
            padding: "6px 12px",
            borderRadius: "var(--radius-control)",
            background: "var(--color-surface)",
            border: "1.5px solid var(--color-line)",
          }}
        >
          <ArrowLeft size={16} />
          <span>{lang === "vi" ? "Quay lại Menu" : "Back to Menu"}</span>
        </button>

        <h2 style={{ fontSize: "1.45rem", fontWeight: 800, color: "var(--color-ink)", margin: 0 }}>
          {lang === "vi" ? "Chọn hồ sơ vụ án" : "Select Case Level"}
        </h2>

        <div style={{ display: "flex", flexDirection: "column", gap: "12px" }}>
          {levels.map((lvl) => {
            const isSelected = lvl.id === currentLevelId;
            return (
              <div
                key={lvl.id}
                style={{
                  padding: "18px 20px",
                  borderRadius: "var(--radius-card)",
                  backgroundColor: "var(--color-surface)",
                  border: `2px solid ${isSelected ? "var(--color-accent)" : "var(--color-line)"}`,
                  boxShadow: isSelected ? "0 0 0 3px rgba(37, 99, 235, 0.2), var(--shadow-card)" : "var(--shadow-card)",
                  display: "flex",
                  flexDirection: "column",
                  gap: "10px",
                }}
              >
                <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
                  <div style={{ display: "flex", alignItems: "center", gap: "8px" }}>
                    <span
                      style={{
                        fontSize: "0.75rem",
                        fontWeight: 800,
                        backgroundColor: lvl.size === 3 ? "var(--color-positive-bg)" : lvl.size === 4 ? "#fef3c7" : "#fee2e2",
                        color: lvl.size === 3 ? "var(--color-positive)" : lvl.size === 4 ? "#b45309" : "var(--color-negative)",
                        border: "1px solid var(--color-line)",
                        padding: "2px 8px",
                        borderRadius: "var(--radius-chip)",
                      }}
                    >
                      {lvl.size}x{lvl.size} ({lvl.total_cells} {lang === "vi" ? "người" : "suspects"})
                    </span>
                    <span style={{ fontSize: "0.75rem", fontWeight: 700, color: lvl.difficulty === "Nightmare" ? "var(--color-negative)" : "var(--color-ink-muted)" }}>
                      {lvl.difficulty}
                    </span>
                  </div>

                  {isSelected && (
                    <span style={{ display: "flex", alignItems: "center", gap: "4px", fontSize: "0.75rem", fontWeight: 700, color: "var(--color-accent)" }}>
                      <CheckCircle2 size={16} />
                      {lang === "vi" ? "Đang chọn" : "Selected"}
                    </span>
                  )}
                </div>

                <div>
                  <h3 style={{ fontSize: "1.1rem", fontWeight: 800, color: "var(--color-ink)", marginBottom: "4px" }}>
                    {lang === "vi" ? lvl.name : lvl.name_en}
                  </h3>
                  <p style={{ margin: 0, fontSize: "0.85rem", color: "var(--color-ink-muted)", lineHeight: 1.4 }}>
                    {lang === "vi" ? lvl.description : lvl.description_en}
                  </p>
                </div>

                <button
                  type="button"
                  onClick={() => {
                    onSelectLevel(lvl.id);
                    onPlay();
                  }}
                  style={{
                    display: "flex",
                    alignItems: "center",
                    justifyContent: "center",
                    gap: "6px",
                    padding: "10px 16px",
                    borderRadius: "var(--radius-control)",
                    backgroundColor: isSelected ? "var(--color-accent)" : "var(--color-surface-raised)",
                    color: isSelected ? "#ffffff" : "var(--color-ink)",
                    fontWeight: 700,
                    fontSize: "0.9rem",
                    border: "1.5px solid var(--color-line)",
                    alignSelf: "flex-end",
                  }}
                >
                  <Play size={16} />
                  <span>{lang === "vi" ? "Chơi màn này" : "Play Case"}</span>
                </button>
              </div>
            );
          })}
        </div>
      </div>
    );
  }

  return (
    <div
      style={{
        width: "100%",
        maxWidth: "460px",
        margin: "0 auto",
        padding: "clamp(16px, 4vh, 32px) 16px",
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        textAlign: "center",
        gap: "clamp(12px, 2.5vh, 20px)",
      }}
    >
      {/* Brand Emblem */}
      <div>
        <div
          style={{
            width: "clamp(56px, 14vw, 72px)",
            height: "clamp(56px, 14vw, 72px)",
            borderRadius: "20px",
            backgroundColor: "var(--color-accent)",
            color: "#ffffff",
            display: "grid",
            placeItems: "center",
            margin: "0 auto 12px auto",
            boxShadow: "0 5px 0 var(--color-accent-hover)",
          }}
        >
          <Shield size={34} strokeWidth={2.2} />
        </div>
        <h1 style={{ fontSize: "clamp(1.65rem, 5vw, 2rem)", fontWeight: 800, color: "var(--color-ink)", letterSpacing: "-0.03em" }}>
          GRIDUCTIVE
        </h1>
        <p style={{ fontSize: "0.85rem", fontWeight: 600, color: "var(--color-ink-muted)", marginTop: "4px" }}>
          {lang === "vi" ? "Phá Án Bằng Suy Luận Lưới Logic • 0% Đoán Mò" : "Pure Logic Grid Deduction • Zero Guesswork"}
        </p>
      </div>

      {/* Current Level preview banner */}
      <div
        style={{
          width: "100%",
          padding: "14px 16px",
          borderRadius: "var(--radius-control)",
          backgroundColor: "var(--color-surface)",
          border: "2px solid var(--color-line)",
          boxShadow: "var(--shadow-card)",
          display: "flex",
          justifyContent: "space-between",
          alignItems: "center",
        }}
      >
        <div style={{ textAlign: "left" }}>
          <div style={{ fontSize: "0.72rem", fontWeight: 800, color: "var(--color-accent)", textTransform: "uppercase" }}>
            {lang === "vi" ? "Hồ sơ hiện tại:" : "Active Case:"}
          </div>
          <div style={{ fontSize: "0.95rem", fontWeight: 800, color: "var(--color-ink)" }}>
            {lang === "vi" ? (currentLevel?.name || "Vụ án 1: Tân binh") : (currentLevel?.name_en || "Case 1: Novice")}
          </div>
        </div>
        <span
          style={{
            fontSize: "0.8rem",
            fontWeight: 800,
            backgroundColor: "var(--color-surface-raised)",
            color: "var(--color-ink)",
            border: "1px solid var(--color-line)",
            padding: "4px 10px",
            borderRadius: "var(--radius-chip)",
          }}
        >
          {currentLevel?.size || 3}x{currentLevel?.size || 3}
        </span>
      </div>

      {/* Primary Action Buttons */}
      <div style={{ width: "100%", display: "flex", flexDirection: "column", gap: "12px" }}>
        {/* Play Button */}
        <button
          type="button"
          onClick={onPlay}
          style={{
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            gap: "10px",
            padding: "16px 24px",
            borderRadius: "var(--radius-control)",
            backgroundColor: "var(--color-accent)",
            color: "#ffffff",
            fontWeight: 800,
            fontSize: "1.05rem",
            boxShadow: "0 4px 0 var(--color-accent-hover)",
            transition: "transform var(--dur-press) ease, box-shadow var(--dur-press) ease",
          }}
          onMouseDown={(e) => {
            e.currentTarget.style.transform = "translateY(2px)";
            e.currentTarget.style.boxShadow = "0 2px 0 var(--color-accent-hover)";
          }}
          onMouseUp={(e) => {
            e.currentTarget.style.transform = "none";
            e.currentTarget.style.boxShadow = "0 4px 0 var(--color-accent-hover)";
          }}
        >
          <Play size={22} fill="#ffffff" />
          <span>{lang === "vi" ? "BẮT ĐẦU PHÁ ÁN" : "START DEDUCTION"}</span>
        </button>

        {/* Level Select Button */}
        <button
          type="button"
          onClick={() => setView("levels")}
          style={{
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            gap: "8px",
            padding: "13px 20px",
            borderRadius: "var(--radius-control)",
            backgroundColor: "var(--color-surface)",
            color: "var(--color-ink)",
            fontWeight: 700,
            fontSize: "0.92rem",
            border: "2px solid var(--color-line)",
            boxShadow: "var(--shadow-card)",
          }}
        >
          <Grid size={18} color="var(--color-accent)" />
          <span>{lang === "vi" ? "Chọn màn (3x3, 4x4, 5x5)" : "Select Level (3x3, 4x4, 5x5)"}</span>
        </button>

        {/* Settings Button */}
        <button
          type="button"
          onClick={onOpenSettings}
          style={{
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            gap: "8px",
            padding: "12px 20px",
            borderRadius: "var(--radius-control)",
            backgroundColor: "var(--color-surface)",
            color: "var(--color-ink)",
            fontWeight: 700,
            fontSize: "0.92rem",
            border: "2px solid var(--color-line)",
            boxShadow: "var(--shadow-card)",
          }}
        >
          <SettingsIcon size={18} />
          <span>{lang === "vi" ? "Cài đặt" : "Settings"}</span>
        </button>

        {/* How to play Button */}
        <button
          type="button"
          onClick={onOpenHelp}
          style={{
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            gap: "8px",
            padding: "12px 20px",
            borderRadius: "var(--radius-control)",
            backgroundColor: "var(--color-surface)",
            color: "var(--color-ink)",
            fontWeight: 700,
            fontSize: "0.92rem",
            border: "2px solid var(--color-line)",
            boxShadow: "var(--shadow-card)",
          }}
        >
          <HelpCircle size={18} />
          <span>{lang === "vi" ? "Luật chơi & Hướng dẫn" : "How to Play"}</span>
        </button>
      </div>
    </div>
  );
};
