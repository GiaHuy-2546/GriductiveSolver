import React, { useState, useMemo } from "react";
import {
  Play,
  Grid,
  Settings as SettingsIcon,
  HelpCircle,
  ArrowLeft,
  Shield,
  Sparkles,
  CheckCircle2,
  Clock,
  Flame,
  Award,
  Compass,
} from "lucide-react";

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
  playedLevels?: Set<string>;
  completedLevels?: Set<string>;
}

const DIFFICULTIES = ["Basic", "Easy", "Medium", "Hard", "Nightmare"] as const;
type DifficultyKey = typeof DIFFICULTIES[number];

const DIFFICULTY_CONFIG: Record<
  DifficultyKey,
  { vi: string; en: string; color: string; bg: string; border: string; rank: number }
> = {
  Basic: {
    vi: "Cơ bản",
    en: "Basic",
    color: "#16a34a",
    bg: "#f0fdf4",
    border: "#bbf7d0",
    rank: 1,
  },
  Easy: {
    vi: "Dễ",
    en: "Easy",
    color: "#0284c7",
    bg: "#f0f9ff",
    border: "#bae6fd",
    rank: 2,
  },
  Medium: {
    vi: "Trung bình",
    en: "Medium",
    color: "#d97706",
    bg: "#fffbeb",
    border: "#fde68a",
    rank: 3,
  },
  Hard: {
    vi: "Khó",
    en: "Hard",
    color: "#ea580c",
    bg: "#fff7ed",
    border: "#fed7aa",
    rank: 4,
  },
  Nightmare: {
    vi: "Cực khó",
    en: "Nightmare",
    color: "#9333ea",
    bg: "#faf5ff",
    border: "#e9d5ff",
    rank: 5,
  },
};

const SIZES = [3, 4, 5] as const;
type SizeKey = typeof SIZES[number];

const SIZE_CONFIG: Record<SizeKey, { vi: string; en: string; descVi: string; descEn: string }> = {
  3: {
    vi: "3x3",
    en: "3x3",
    descVi: "9 người",
    descEn: "9 suspects",
  },
  4: {
    vi: "4x4",
    en: "4x4",
    descVi: "16 người",
    descEn: "16 suspects",
  },
  5: {
    vi: "5x5",
    en: "5x5",
    descVi: "25 người",
    descEn: "25 suspects",
  },
};

function extractLevelNumber(id: string): number {
  const match = id.match(/level_(\d+)/);
  return match ? parseInt(match[1], 10) : 0;
}

export const MainMenu: React.FC<MainMenuProps> = ({
  currentLevelId,
  levels = [],
  onSelectLevel,
  onPlay,
  onOpenSettings,
  onOpenHelp,
  lang,
  playedLevels = new Set(),
  completedLevels = new Set(),
}) => {
  const [view, setView] = useState<"menu" | "levels">("menu");
  const [filterMode, setFilterMode] = useState<"difficulty" | "size">("difficulty");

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

  // Active tab selection
  const [selectedDifficulty, setSelectedDifficulty] = useState<DifficultyKey>(() => {
    const diff = (currentLevel.difficulty || "Basic") as DifficultyKey;
    return DIFFICULTIES.includes(diff) ? diff : "Basic";
  });
  const [selectedSize, setSelectedSize] = useState<SizeKey>(() => {
    const sz = currentLevel.size as SizeKey;
    return SIZES.includes(sz) ? sz : 3;
  });

  // Calculate overall stats
  const totalCompleted = useMemo(() => {
    return safeLevels.filter((lvl) => completedLevels.has(lvl.id)).length;
  }, [safeLevels, completedLevels]);

  const totalPlayed = useMemo(() => {
    return safeLevels.filter((lvl) => playedLevels.has(lvl.id)).length;
  }, [safeLevels, playedLevels]);

  // Tab stats for difficulty tabs
  const difficultyStats = useMemo(() => {
    const map: Record<DifficultyKey, { total: number; completed: number }> = {
      Basic: { total: 0, completed: 0 },
      Easy: { total: 0, completed: 0 },
      Medium: { total: 0, completed: 0 },
      Hard: { total: 0, completed: 0 },
      Nightmare: { total: 0, completed: 0 },
    };
    safeLevels.forEach((lvl) => {
      const d = (lvl.difficulty || "Basic") as DifficultyKey;
      if (map[d]) {
        map[d].total += 1;
        if (completedLevels.has(lvl.id)) {
          map[d].completed += 1;
        }
      }
    });
    return map;
  }, [safeLevels, completedLevels]);

  // Tab stats for size tabs
  const sizeStats = useMemo(() => {
    const map: Record<SizeKey, { total: number; completed: number }> = {
      3: { total: 0, completed: 0 },
      4: { total: 0, completed: 0 },
      5: { total: 0, completed: 0 },
    };
    safeLevels.forEach((lvl) => {
      const s = lvl.size as SizeKey;
      if (map[s]) {
        map[s].total += 1;
        if (completedLevels.has(lvl.id)) {
          map[s].completed += 1;
        }
      }
    });
    return map;
  }, [safeLevels, completedLevels]);

  // Filtered and sorted levels to display in current tab
  const displayedLevels = useMemo(() => {
    if (filterMode === "difficulty") {
      const filtered = safeLevels.filter(
        (lvl) => (lvl.difficulty || "").toLowerCase() === selectedDifficulty.toLowerCase()
      );
      // Sort: from smallest size to largest size (3x3 -> 4x4 -> 5x5)
      return [...filtered].sort((a, b) => {
        if (a.size !== b.size) return a.size - b.size;
        return extractLevelNumber(a.id) - extractLevelNumber(b.id);
      });
    } else {
      const filtered = safeLevels.filter((lvl) => lvl.size === selectedSize);
      // Sort: from easiest difficulty to hardest difficulty
      return [...filtered].sort((a, b) => {
        const rankA = DIFFICULTY_CONFIG[a.difficulty as DifficultyKey]?.rank ?? 99;
        const rankB = DIFFICULTY_CONFIG[b.difficulty as DifficultyKey]?.rank ?? 99;
        if (rankA !== rankB) return rankA - rankB;
        return extractLevelNumber(a.id) - extractLevelNumber(b.id);
      });
    }
  }, [safeLevels, filterMode, selectedDifficulty, selectedSize]);

  if (view === "levels") {
    return (
      <div
        style={{
          width: "100%",
          maxWidth: "600px",
          margin: "0 auto",
          padding: "clamp(14px, 3vh, 24px) 14px",
          display: "flex",
          flexDirection: "column",
          gap: "14px",
          boxSizing: "border-box",
        }}
      >
        {/* Top Header & Back Button */}
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <button
            type="button"
            onClick={() => setView("menu")}
            style={{
              display: "inline-flex",
              alignItems: "center",
              gap: "6px",
              fontSize: "0.88rem",
              fontWeight: 700,
              color: "var(--color-accent)",
              padding: "7px 14px",
              borderRadius: "var(--radius-control)",
              background: "var(--color-surface)",
              border: "1.5px solid var(--color-line)",
              cursor: "pointer",
            }}
          >
            <ArrowLeft size={16} />
            <span>{lang === "vi" ? "Quay lại Menu" : "Back to Menu"}</span>
          </button>

          {/* Overall Completion Chip */}
          <div
            style={{
              display: "flex",
              alignItems: "center",
              gap: "6px",
              fontSize: "0.8rem",
              fontWeight: 700,
              color: totalCompleted > 0 ? "var(--color-positive)" : "var(--color-ink-muted)",
              background: totalCompleted > 0 ? "var(--color-positive-bg)" : "var(--color-surface-raised)",
              padding: "5px 12px",
              borderRadius: "var(--radius-chip)",
              border: "1px solid var(--color-line)",
            }}
          >
            <Award size={15} />
            <span>
              {lang === "vi"
                ? `Đã phá án: ${totalCompleted}/${safeLevels.length}`
                : `Solved: ${totalCompleted}/${safeLevels.length}`}
            </span>
          </div>
        </div>

        {/* Title */}
        <div>
          <h2 style={{ fontSize: "1.4rem", fontWeight: 800, color: "var(--color-ink)", margin: "0 0 4px 0" }}>
            {lang === "vi" ? "Hồ sơ các vụ án" : "Case Level Files"}
          </h2>
          <p style={{ margin: 0, fontSize: "0.82rem", color: "var(--color-ink-muted)" }}>
            {lang === "vi"
              ? "Chọn theo độ khó hoặc kích thước bàn cờ. Mọi vụ án đều giải được bằng 100% logic thuần túy."
              : "Filter by difficulty or grid size. Every case is 100% logically deducible."}
          </p>
        </div>

        {/* 2-State Sliding Toggle (Nút trượt 2 trạng thái) */}
        <div
          style={{
            position: "relative",
            display: "flex",
            alignItems: "center",
            background: "var(--color-surface-raised)",
            padding: "4px",
            borderRadius: "999px",
            border: "1.5px solid var(--color-line)",
            width: "100%",
            boxSizing: "border-box",
          }}
        >
          <button
            type="button"
            onClick={() => setFilterMode("difficulty")}
            style={{
              flex: 1,
              padding: "8px 12px",
              borderRadius: "999px",
              border: "none",
              background: filterMode === "difficulty" ? "var(--color-accent)" : "transparent",
              color: filterMode === "difficulty" ? "#ffffff" : "var(--color-ink)",
              fontWeight: 800,
              fontSize: "0.84rem",
              display: "flex",
              alignItems: "center",
              justifyContent: "center",
              gap: "6px",
              cursor: "pointer",
              boxShadow: filterMode === "difficulty" ? "0 2px 6px rgba(37, 99, 235, 0.35)" : "none",
              transition: "all 0.2s cubic-bezier(0.4, 0, 0.2, 1)",
            }}
          >
            <Flame size={15} />
            <span>{lang === "vi" ? "Theo độ khó (5 cấp)" : "By Difficulty (5 Tiers)"}</span>
          </button>

          <button
            type="button"
            onClick={() => setFilterMode("size")}
            style={{
              flex: 1,
              padding: "8px 12px",
              borderRadius: "999px",
              border: "none",
              background: filterMode === "size" ? "var(--color-accent)" : "transparent",
              color: filterMode === "size" ? "#ffffff" : "var(--color-ink)",
              fontWeight: 800,
              fontSize: "0.84rem",
              display: "flex",
              alignItems: "center",
              justifyContent: "center",
              gap: "6px",
              cursor: "pointer",
              boxShadow: filterMode === "size" ? "0 2px 6px rgba(37, 99, 235, 0.35)" : "none",
              transition: "all 0.2s cubic-bezier(0.4, 0, 0.2, 1)",
            }}
          >
            <Grid size={15} />
            <span>{lang === "vi" ? "Theo kích thước (3x3 - 5x5)" : "By Grid Size (3x3 - 5x5)"}</span>
          </button>
        </div>

        {/* Tab Selection Bar */}
        {filterMode === "difficulty" ? (
          <div
            style={{
              display: "grid",
              gridTemplateColumns: "repeat(5, 1fr)",
              gap: "6px",
              width: "100%",
            }}
          >
            {DIFFICULTIES.map((diff) => {
              const cfg = DIFFICULTY_CONFIG[diff];
              const isTabActive = selectedDifficulty === diff;
              const stats = difficultyStats[diff];
              const isAllDone = stats.total > 0 && stats.completed === stats.total;

              return (
                <button
                  key={diff}
                  type="button"
                  onClick={() => setSelectedDifficulty(diff)}
                  style={{
                    display: "flex",
                    flexDirection: "column",
                    alignItems: "center",
                    justifyContent: "center",
                    padding: "8px 4px",
                    borderRadius: "var(--radius-control)",
                    border: `2px solid ${isTabActive ? cfg.color : "var(--color-line)"}`,
                    backgroundColor: isTabActive ? cfg.bg : "var(--color-surface)",
                    color: isTabActive ? cfg.color : "var(--color-ink)",
                    fontWeight: isTabActive ? 800 : 600,
                    fontSize: "0.8rem",
                    cursor: "pointer",
                    transition: "all 0.15s ease",
                    boxShadow: isTabActive ? `0 2px 8px ${cfg.color}30` : "none",
                  }}
                >
                  <span style={{ fontSize: "0.8rem", fontWeight: 800, whiteSpace: "nowrap" }}>
                    {lang === "vi" ? cfg.vi : cfg.en}
                  </span>
                  <span
                    style={{
                      fontSize: "0.68rem",
                      fontWeight: 700,
                      marginTop: "2px",
                      color: isAllDone ? "var(--color-positive)" : isTabActive ? cfg.color : "var(--color-ink-muted)",
                      display: "flex",
                      alignItems: "center",
                      gap: "2px",
                    }}
                  >
                    {isAllDone && <CheckCircle2 size={11} />}
                    <span>{stats.completed}/{stats.total}</span>
                  </span>
                </button>
              );
            })}
          </div>
        ) : (
          <div
            style={{
              display: "grid",
              gridTemplateColumns: "repeat(3, 1fr)",
              gap: "8px",
              width: "100%",
            }}
          >
            {SIZES.map((sz) => {
              const cfg = SIZE_CONFIG[sz];
              const isTabActive = selectedSize === sz;
              const stats = sizeStats[sz];
              const isAllDone = stats.total > 0 && stats.completed === stats.total;

              return (
                <button
                  key={sz}
                  type="button"
                  onClick={() => setSelectedSize(sz)}
                  style={{
                    display: "flex",
                    flexDirection: "column",
                    alignItems: "center",
                    justifyContent: "center",
                    padding: "9px 8px",
                    borderRadius: "var(--radius-control)",
                    border: `2px solid ${isTabActive ? "var(--color-accent)" : "var(--color-line)"}`,
                    backgroundColor: isTabActive ? "var(--color-accent-subtle, #eff6ff)" : "var(--color-surface)",
                    color: isTabActive ? "var(--color-accent)" : "var(--color-ink)",
                    fontWeight: isTabActive ? 800 : 600,
                    cursor: "pointer",
                    transition: "all 0.15s ease",
                    boxShadow: isTabActive ? "0 2px 8px rgba(37, 99, 235, 0.2)" : "none",
                  }}
                >
                  <span style={{ fontSize: "0.92rem", fontWeight: 800 }}>
                    {sz}x{sz}
                  </span>
                  <span
                    style={{
                      fontSize: "0.72rem",
                      fontWeight: 600,
                      marginTop: "1px",
                      color: isAllDone ? "var(--color-positive)" : isTabActive ? "var(--color-accent)" : "var(--color-ink-muted)",
                      display: "flex",
                      alignItems: "center",
                      gap: "3px",
                    }}
                  >
                    {isAllDone && <CheckCircle2 size={12} />}
                    <span>{lang === "vi" ? cfg.descVi : cfg.descEn} • {stats.completed}/{stats.total}</span>
                  </span>
                </button>
              );
            })}
          </div>
        )}

        {/* Level List for active page/tab */}
        <div style={{ display: "flex", flexDirection: "column", gap: "10px", marginTop: "2px" }}>
          {displayedLevels.length === 0 ? (
            <div
              style={{
                padding: "24px",
                textAlign: "center",
                color: "var(--color-ink-muted)",
                backgroundColor: "var(--color-surface)",
                borderRadius: "var(--radius-card)",
                border: "1.5px dashed var(--color-line)",
              }}
            >
              {lang === "vi" ? "Chưa có vụ án nào ở mục này." : "No cases in this section."}
            </div>
          ) : (
            displayedLevels.map((lvl) => {
              const isSelected = lvl.id === currentLevelId;
              const isCompleted = completedLevels.has(lvl.id);
              const isPlayed = playedLevels.has(lvl.id);
              const diffConfig = DIFFICULTY_CONFIG[lvl.difficulty as DifficultyKey] || DIFFICULTY_CONFIG.Basic;

              return (
                <div
                  key={lvl.id}
                  onClick={() => onSelectLevel(lvl.id)}
                  style={{
                    padding: "14px 16px",
                    borderRadius: "var(--radius-card)",
                    backgroundColor: "var(--color-surface)",
                    border: `2px solid ${
                      isSelected
                        ? "var(--color-accent)"
                        : isCompleted
                        ? "#86efac"
                        : "var(--color-line)"
                    }`,
                    boxShadow: isSelected
                      ? "0 0 0 3px rgba(37, 99, 235, 0.2), var(--shadow-card)"
                      : "var(--shadow-card)",
                    display: "flex",
                    flexDirection: "column",
                    gap: "8px",
                    cursor: "pointer",
                    transition: "transform 0.15s ease, border-color 0.15s ease, box-shadow 0.15s ease",
                  }}
                  onMouseEnter={(e) => {
                    if (!isSelected) {
                      e.currentTarget.style.borderColor = "var(--color-line-focus, #94a3b8)";
                    }
                  }}
                  onMouseLeave={(e) => {
                    if (!isSelected) {
                      e.currentTarget.style.borderColor = isCompleted ? "#86efac" : "var(--color-line)";
                    }
                  }}
                >
                  {/* Card Header Chips */}
                  <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", flexWrap: "wrap", gap: "6px" }}>
                    <div style={{ display: "flex", alignItems: "center", gap: "6px" }}>
                      {/* Size tag */}
                      <span
                        style={{
                          fontSize: "0.72rem",
                          fontWeight: 800,
                          backgroundColor:
                            lvl.size === 3
                              ? "var(--color-positive-bg)"
                              : lvl.size === 4
                              ? "#fef3c7"
                              : "#fee2e2",
                          color:
                            lvl.size === 3
                              ? "var(--color-positive)"
                              : lvl.size === 4
                              ? "#b45309"
                              : "var(--color-negative)",
                          border: "1px solid var(--color-line)",
                          padding: "2px 7px",
                          borderRadius: "var(--radius-chip)",
                        }}
                      >
                        {lvl.size}x{lvl.size} ({lvl.total_cells} {lang === "vi" ? "người" : "suspects"})
                      </span>

                      {/* Difficulty tag */}
                      <span
                        style={{
                          fontSize: "0.72rem",
                          fontWeight: 700,
                          backgroundColor: diffConfig.bg,
                          color: diffConfig.color,
                          border: `1px solid ${diffConfig.border}`,
                          padding: "2px 7px",
                          borderRadius: "var(--radius-chip)",
                        }}
                      >
                        {lang === "vi" ? diffConfig.vi : diffConfig.en}
                      </span>
                    </div>

                    {/* Completion / Played status badge */}
                    <div style={{ display: "flex", alignItems: "center", gap: "6px" }}>
                      {isCompleted ? (
                        <span
                          style={{
                            display: "inline-flex",
                            alignItems: "center",
                            gap: "4px",
                            fontSize: "0.72rem",
                            fontWeight: 800,
                            color: "var(--color-positive)",
                            backgroundColor: "var(--color-positive-bg)",
                            border: "1px solid #bbf7d0",
                            padding: "2px 8px",
                            borderRadius: "var(--radius-chip)",
                          }}
                        >
                          <CheckCircle2 size={13} />
                          {lang === "vi" ? "Đã hoàn thành" : "Completed"}
                        </span>
                      ) : isPlayed ? (
                        <span
                          style={{
                            display: "inline-flex",
                            alignItems: "center",
                            gap: "4px",
                            fontSize: "0.72rem",
                            fontWeight: 700,
                            color: "var(--color-ink)",
                            backgroundColor: "var(--color-surface-raised)",
                            border: "1px solid var(--color-line)",
                            padding: "2px 8px",
                            borderRadius: "var(--radius-chip)",
                          }}
                        >
                          <Clock size={13} />
                          {lang === "vi" ? "Đã chơi" : "Played"}
                        </span>
                      ) : (
                        <span
                          style={{
                            fontSize: "0.72rem",
                            fontWeight: 600,
                            color: "var(--color-ink-muted)",
                            padding: "2px 6px",
                          }}
                        >
                          {lang === "vi" ? "Chưa chơi" : "New"}
                        </span>
                      )}

                      {isSelected && (
                        <span
                          style={{
                            display: "inline-flex",
                            alignItems: "center",
                            gap: "3px",
                            fontSize: "0.72rem",
                            fontWeight: 800,
                            color: "var(--color-accent)",
                            backgroundColor: "#eff6ff",
                            border: "1px solid #bfdbfe",
                            padding: "2px 8px",
                            borderRadius: "var(--radius-chip)",
                          }}
                        >
                          <Compass size={13} />
                          {lang === "vi" ? "Đang chọn" : "Selected"}
                        </span>
                      )}
                    </div>
                  </div>

                  {/* Title & Description */}
                  <div>
                    <h3
                      style={{
                        fontSize: "1.02rem",
                        fontWeight: 800,
                        color: "var(--color-ink)",
                        margin: "0 0 3px 0",
                      }}
                    >
                      {lang === "vi" ? lvl.name : lvl.name_en}
                    </h3>
                    <p
                      style={{
                        margin: 0,
                        fontSize: "0.82rem",
                        color: "var(--color-ink-muted)",
                        lineHeight: 1.38,
                      }}
                    >
                      {lang === "vi" ? lvl.description : lvl.description_en}
                    </p>
                  </div>

                  {/* Play Action Button */}
                  <div
                    style={{
                      display: "flex",
                      justifyContent: "flex-end",
                      marginTop: "2px",
                    }}
                  >
                    <button
                      type="button"
                      onClick={(e) => {
                        e.stopPropagation();
                        onSelectLevel(lvl.id);
                        onPlay();
                      }}
                      style={{
                        display: "inline-flex",
                        alignItems: "center",
                        gap: "6px",
                        padding: "7px 16px",
                        borderRadius: "var(--radius-control)",
                        backgroundColor: isSelected ? "var(--color-accent)" : "var(--color-surface-raised)",
                        color: isSelected ? "#ffffff" : "var(--color-ink)",
                        fontWeight: 700,
                        fontSize: "0.84rem",
                        border: "1.5px solid var(--color-line)",
                        cursor: "pointer",
                        transition: "all 0.15s ease",
                      }}
                    >
                      <Play size={14} fill={isSelected ? "#ffffff" : "currentColor"} />
                      <span>{isSelected ? (lang === "vi" ? "Vào chơi ngay" : "Play Now") : (lang === "vi" ? "Chơi màn này" : "Play Case")}</span>
                    </button>
                  </div>
                </div>
              );
            })
          )}
        </div>
      </div>
    );
  }

  // Primary Landing Menu View
  const isCurrentCompleted = completedLevels.has(currentLevel?.id || "");
  const isCurrentPlayed = playedLevels.has(currentLevel?.id || "");
  const currentDiffConfig =
    DIFFICULTY_CONFIG[currentLevel?.difficulty as DifficultyKey] || DIFFICULTY_CONFIG.Basic;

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
        <h1
          style={{
            fontSize: "clamp(1.65rem, 5vw, 2rem)",
            fontWeight: 800,
            color: "var(--color-ink)",
            letterSpacing: "-0.03em",
          }}
        >
          GRIDUCTIVE
        </h1>
        <p
          style={{
            fontSize: "0.85rem",
            fontWeight: 600,
            color: "var(--color-ink-muted)",
            marginTop: "4px",
          }}
        >
          {lang === "vi"
            ? "Phá Án Bằng Suy Luận Lưới Logic • 0% Đoán Mò"
            : "Pure Logic Grid Deduction • Zero Guesswork"}
        </p>
      </div>

      {/* Current Level preview banner */}
      <div
        style={{
          width: "100%",
          padding: "14px 16px",
          borderRadius: "var(--radius-control)",
          backgroundColor: "var(--color-surface)",
          border: `2px solid ${isCurrentCompleted ? "#86efac" : "var(--color-line)"}`,
          boxShadow: "var(--shadow-card)",
          display: "flex",
          justifyContent: "space-between",
          alignItems: "center",
          boxSizing: "border-box",
        }}
      >
        <div style={{ textAlign: "left" }}>
          <div
            style={{
              fontSize: "0.72rem",
              fontWeight: 800,
              color: "var(--color-accent)",
              textTransform: "uppercase",
              display: "flex",
              alignItems: "center",
              gap: "6px",
            }}
          >
            <span>{lang === "vi" ? "Hồ sơ hiện tại:" : "Active Case:"}</span>
            {isCurrentCompleted && (
              <span
                style={{
                  color: "var(--color-positive)",
                  backgroundColor: "var(--color-positive-bg)",
                  padding: "1px 6px",
                  borderRadius: "999px",
                  fontSize: "0.68rem",
                  fontWeight: 800,
                  display: "inline-flex",
                  alignItems: "center",
                  gap: "2px",
                }}
              >
                <CheckCircle2 size={11} /> {lang === "vi" ? "Đã phá án" : "Solved"}
              </span>
            )}
          </div>
          <div style={{ fontSize: "0.96rem", fontWeight: 800, color: "var(--color-ink)", marginTop: "2px" }}>
            {lang === "vi" ? (currentLevel?.name || "Vụ án 1: Tân binh") : (currentLevel?.name_en || "Case 1: Novice")}
          </div>
        </div>

        <div style={{ display: "flex", flexDirection: "column", alignItems: "flex-end", gap: "3px" }}>
          <span
            style={{
              fontSize: "0.76rem",
              fontWeight: 800,
              backgroundColor: "var(--color-surface-raised)",
              color: "var(--color-ink)",
              border: "1px solid var(--color-line)",
              padding: "3px 8px",
              borderRadius: "var(--radius-chip)",
            }}
          >
            {currentLevel?.size || 3}x{currentLevel?.size || 3}
          </span>
          <span
            style={{
              fontSize: "0.7rem",
              fontWeight: 700,
              color: currentDiffConfig.color,
            }}
          >
            {lang === "vi" ? currentDiffConfig.vi : currentDiffConfig.en}
          </span>
        </div>
      </div>

      {/* Progress pill if any levels played/completed */}
      {(totalCompleted > 0 || totalPlayed > 0) && (
        <div
          style={{
            fontSize: "0.78rem",
            fontWeight: 700,
            color: "var(--color-ink-muted)",
            display: "flex",
            alignItems: "center",
            gap: "10px",
          }}
        >
          <span>
            {lang === "vi" ? `Tiến độ: ${totalCompleted}/${safeLevels.length} vụ án đã giải quyết` : `Progress: ${totalCompleted}/${safeLevels.length} cases solved`}
          </span>
        </div>
      )}

      {/* Primary Action Buttons */}
      <div style={{ width: "100%", display: "flex", flexDirection: "column", gap: "11px" }}>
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
            cursor: "pointer",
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
            cursor: "pointer",
          }}
        >
          <Grid size={18} color="var(--color-accent)" />
          <span>{lang === "vi" ? `Chọn vụ án (${safeLevels.length} màn • 5 cấp độ)` : `Select Case (${safeLevels.length} Levels)`}</span>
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
            cursor: "pointer",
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
            cursor: "pointer",
          }}
        >
          <HelpCircle size={18} />
          <span>{lang === "vi" ? "Luật chơi & Hướng dẫn" : "How to Play"}</span>
        </button>
      </div>
    </div>
  );
};
