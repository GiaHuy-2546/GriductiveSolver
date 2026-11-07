import React, { useEffect, useState, useCallback } from "react";
import { api, getSessionId, resetSessionId } from "./api";
import { CellData, GameState, SettingsConfig, HintResponse } from "./types";
import { sound } from "./sound";
import { useTimer } from "./hooks/useTimer";
import { Header } from "./components/Header";
import { CharacterCard } from "./components/CharacterCard";
import { ClueList } from "./components/ClueList";
import { SettingsModal } from "./components/SettingsModal";
import { MenuModal } from "./components/MenuModal";
import { WinModal } from "./components/WinModal";
import { VerdictModal } from "./components/VerdictModal";
import { MainMenu, LevelInfo } from "./components/MainMenu";
import { FeedbackToast, ToastMessage } from "./components/FeedbackToast";
import { HintModal } from "./components/HintModal";
import { AlertCircle, RefreshCw, Trophy, ArrowRight, Eye } from "lucide-react";

export const DEFAULT_LEVELS: LevelInfo[] = [
  {
    id: "level_1_3x3",
    name: "Vụ án 1: Tân binh",
    name_en: "Case 1: Novice",
    size: 3,
    difficulty: "Easy",
    description: "Bắt đầu với vụ án nhỏ tại thị trấn 9 cư dân.",
    description_en: "Start with a small mystery in a town of 9 residents.",
    total_cells: 9,
  },
  {
    id: "level_2_4x4",
    name: "Vụ án 2: Thám tử tập sự",
    name_en: "Case 2: Detective",
    size: 4,
    difficulty: "Medium",
    description: "Vụ án mở rộng lên khu phố 16 người với mạng lưới manh mối phức tạp.",
    description_en: "The case expands to a district of 16 suspects with chained clues.",
    total_cells: 16,
  },
  {
    id: "level_3_5x5",
    name: "Vụ án 3: Bậc thầy phá án",
    name_en: "Case 3: Mastermind",
    size: 5,
    difficulty: "Hard",
    description: "Đại án mạng toàn thành phố 25 nghi phạm. Thách thức năng lực suy diễn đỉnh cao.",
    description_en: "A city-wide conspiracy of 25 suspects. The ultimate test of pure deductive logic.",
    total_cells: 25,
  },
];

export const DEFAULT_GAME_STATE: GameState = {
  level_id: "level_1_3x3",
  level_name: "Vụ án 1: Tân binh",
  level_name_en: "Case 1: Novice",
  difficulty: "Easy",
  size: 3,
  is_won: false,
  solved_count: 1,
  total_count: 9,
  revealed_clues: [
    {
      id: "C_A1",
      type: "EXACTLY",
      description: "Hàng 1 có đúng 1 Criminal.",
      referenced_cells: ["A1", "B1", "C1"],
      source_coord: "A1",
      source_name: "Alice",
    },
  ],
  cells: [
    { coord: "A1", name: "Alice", profession: "Guard", is_revealed: true, proved_status: "CRIMINAL", avatar: "/avatars/alice.png", clue: { id: "C_A1", type: "EXACTLY", description: "Hàng 1 có đúng 1 Criminal.", referenced_cells: ["A1", "B1", "C1"] } },
    { coord: "B1", name: "Bob", profession: "Cook", is_revealed: false, proved_status: null, avatar: "/avatars/bob.png", clue: null },
    { coord: "C1", name: "Clara", profession: "Detective", is_revealed: false, proved_status: null, avatar: "/avatars/clara.png", clue: null },
    { coord: "A2", name: "David", profession: "Clerk", is_revealed: false, proved_status: null, avatar: "/avatars/david.png", clue: null },
    { coord: "B2", name: "Emma", profession: "Doctor", is_revealed: false, proved_status: null, avatar: "/avatars/emma.png", clue: null },
    { coord: "C2", name: "Frank", profession: "Farmer", is_revealed: false, proved_status: null, avatar: "/avatars/frank.png", clue: null },
    { coord: "A3", name: "Grace", profession: "Lawyer", is_revealed: false, proved_status: null, avatar: "/avatars/grace.png", clue: null },
    { coord: "B3", name: "Henry", profession: "Astronaut", is_revealed: false, proved_status: null, avatar: "/avatars/henry.png", clue: null },
    { coord: "C3", name: "Iris", profession: "Guard", is_revealed: false, proved_status: null, avatar: "/avatars/iris.png", clue: null },
  ],
};

export function App() {
  // Navigation View: "menu" | "playing"
  const [currentView, setCurrentView] = useState<"menu" | "playing">("menu");

  const [gameState, setGameState] = useState<GameState>(DEFAULT_GAME_STATE);
  const [levels, setLevels] = useState<LevelInfo[]>(DEFAULT_LEVELS);
  const [currentLevelId, setCurrentLevelId] = useState<string>("level_1_3x3");

  const [loading, setLoading] = useState<boolean>(false);
  const [apiError, setApiError] = useState<string | null>(null);
  const [isBusy, setIsBusy] = useState<boolean>(false);

  // Cell interaction states
  const [verdictModalCell, setVerdictModalCell] = useState<CellData | null>(null);
  const [highlightedCoords, setHighlightedCoords] = useState<string[]>([]);
  const [activeClueId, setActiveClueId] = useState<string | null>(null);
  const [rejectedCoord, setRejectedCoord] = useState<string | null>(null);
  const [pulsingCoord, setPulsingCoord] = useState<string | null>(null);
  const [flippingCoords, setFlippingCoords] = useState<string[]>([]);

  // Hint & Review states
  const [hintData, setHintData] = useState<HintResponse | null>(null);
  const [hintCell, setHintCell] = useState<CellData | null>(null);
  const [isHintModalOpen, setIsHintModalOpen] = useState(false);
  const [isReviewingBoard, setIsReviewingBoard] = useState(false);

  // Modals & Feedback
  const [isSettingsOpen, setIsSettingsOpen] = useState(false);
  const [isMenuOpen, setIsMenuOpen] = useState(false);
  const [toast, setToast] = useState<ToastMessage | null>(null);

  // Settings State
  const [settings, setSettings] = useState<SettingsConfig>(() => {
    try {
      const savedTheme = localStorage.getItem("griductive_theme") as "light" | "dark" | "system" | null;
      const savedLang = localStorage.getItem("griductive_lang") as "vi" | "en" | null;
      const savedSound = localStorage.getItem("griductive_sound");
      const savedMotion = localStorage.getItem("griductive_motion");

      return {
        theme: savedTheme || "light",
        soundEnabled: savedSound !== "false",
        reducedMotion: savedMotion === "true",
        language: savedLang || "vi",
      };
    } catch {
      return {
        theme: "light",
        soundEnabled: true,
        reducedMotion: false,
        language: "vi",
      };
    }
  });

  // Apply theme and settings to document root
  useEffect(() => {
    const root = document.documentElement;
    root.setAttribute("data-theme", settings.theme);
    root.setAttribute("data-reduced-motion", String(settings.reducedMotion));
    sound.setEnabled(settings.soundEnabled);

    try {
      localStorage.setItem("griductive_theme", settings.theme);
      localStorage.setItem("griductive_lang", settings.language);
      localStorage.setItem("griductive_sound", String(settings.soundEnabled));
      localStorage.setItem("griductive_motion", String(settings.reducedMotion));
    } catch {}
  }, [settings]);

  // Timer: runs only while in game and not won
  const isPlaying = Boolean(currentView === "playing" && gameState && !gameState.is_won && !loading);
  const timerMs = useTimer(isPlaying);

  // Show a toast message with auto-dismiss
  const showToast = useCallback((msg: ToastMessage, duration = 4000) => {
    setToast(msg);
    if (duration > 0) {
      setTimeout(() => {
        setToast((curr) => (curr === msg ? null : curr));
      }, duration);
    }
  }, []);

  // Fetch game state and levels from backend
  const loadInitialData = useCallback(async () => {
    try {
      setLoading(true);
      setApiError(null);

      // Fetch level list
      const levelsData = await api.getLevels().catch(() => null);
      if (levelsData && levelsData.levels) {
        setLevels(levelsData.levels);
        if (levelsData.current_level_id) {
          setCurrentLevelId(levelsData.current_level_id);
        }
      }

      // Fetch current game state
      const state = await api.getGameState();
      if (state && state.cells) {
        setGameState(state);
      }
    } catch (err: unknown) {
      const msg = err instanceof Error ? err.message : "Cannot connect to backend server";
      setApiError(msg);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    loadInitialData();
  }, [loadInitialData]);

  // Select level
  const handleSelectLevel = async (levelId: string) => {
    sound.playClick();
    try {
      setIsBusy(true);
      const resp = await api.selectLevel(levelId);
      setCurrentLevelId(levelId);
      if (resp && resp.state) {
        setGameState(resp.state);
      }
      setVerdictModalCell(null);
      setHighlightedCoords([]);
      setActiveClueId(null);
      setIsReviewingBoard(false);
      setIsHintModalOpen(false);
      setHintData(null);
      setIsReviewingBoard(false);
      setIsHintModalOpen(false);
      setHintData(null);
    } catch (err: unknown) {
      showToast({ type: "error", title: "Lỗi", message: "Không thể đổi màn chơi." });
    } finally {
      setIsBusy(false);
    }
  };

  // Cell click handler
  const handleCellClick = (cell: CellData) => {
    sound.playClick();

    if (cell.is_revealed) {
      // Requirement 5: Already revealed card - DO NOT rotate/flip!
      setPulsingCoord(cell.coord);
      setTimeout(() => setPulsingCoord(null), 300);

      if (cell.clue) {
        handleToggleHighlight(cell.clue.id, cell.clue.referenced_cells);
      }
      return;
    }

    // Requirement 4: Unrevealed card - open sleek verdict popup overlay!
    setVerdictModalCell(cell);
  };

  // Submit verdict from modal
  const handleCallVerdict = async (status: "CRIMINAL" | "INNOCENT") => {
    if (!verdictModalCell || isBusy) return;
    setIsBusy(true);

    try {
      const targetCoord = verdictModalCell.coord;
      const resp = await api.submitVerdict(targetCoord, status);
      setGameState(resp.state);

      if (resp.is_accepted) {
        sound.playSuccess();
        sound.playCardFlip();
        setVerdictModalCell(null); // Close popup on success

        // Trigger 3D flip animation ONLY for this newly proved card
        setFlippingCoords((prev) => [...prev, targetCoord]);
        setTimeout(() => {
          setFlippingCoords((prev) => prev.filter((c) => c !== targetCoord));
        }, 650);

        showToast({
          type: "success",
          title: settings.language === "vi" ? "Chính xác! (ACCEPTED)" : "Accepted!",
          message: resp.message,
        });

        if (resp.state.is_won) {
          sound.playWin();
        }
      } else {
        // Rejection: shake card, play reject sound
        sound.playReject();
        setRejectedCoord(targetCoord);
        setTimeout(() => setRejectedCoord(null), 400);

        showToast({
          type: resp.result === "CONTRADICTED" ? "error" : "warning",
          title: resp.result === "CONTRADICTED"
            ? (settings.language === "vi" ? "Mâu thuẫn logic! (CONTRADICTED)" : "Contradicted!")
            : (settings.language === "vi" ? "Chưa đủ chứng cứ! (NOT_PROVABLE)" : "Not Provable!"),
          message: resp.message,
        });
      }
    } catch (err: unknown) {
      sound.playReject();
      const msg = err instanceof Error ? err.message : "Error submitting verdict";
      showToast({ type: "error", title: "Lỗi kết nối", message: msg });
    } finally {
      setIsBusy(false);
    }
  };

  // Request a hint
  const handleHint = async () => {
    if (isBusy) return;
    setIsBusy(true);
    sound.playClick();

    try {
      const hint = await api.getHint();
      if (hint.has_hint && hint.coord && gameState) {
        const targetCell = gameState.cells.find((c) => c.coord === hint.coord) || null;
        setHintCell(targetCell);
        setHintData(hint);
        setIsHintModalOpen(true);

        // Gentle pulse on the hinted card to locate it
        setPulsingCoord(hint.coord);
        setTimeout(() => setPulsingCoord(null), 400);
      } else {
        showToast({
          type: "warning",
          title: settings.language === "vi" ? "Hết manh mối" : "No Hint Available",
          message: hint.message || "No forced moves currently available.",
        });
      }
    } catch (err: unknown) {
      showToast({ type: "error", title: "Lỗi", message: "Không thể lấy gợi ý." });
    } finally {
      setIsBusy(false);
    }
  };

  // Auto solve
  const handleAutoSolve = async () => {
    if (isBusy) return;
    setIsBusy(true);
    sound.playClick();

    try {
      const resp = await api.autoSolve();
      const prevRevealed = new Set(gameState.cells.filter((c) => c.is_revealed).map((c) => c.coord));
      const newlyRevealed = resp.state.cells.filter((c) => c.is_revealed && !prevRevealed.has(c.coord)).map((c) => c.coord);

      setGameState(resp.state);
      setVerdictModalCell(null);
      sound.playWin();

      if (newlyRevealed.length > 0) {
        setFlippingCoords(newlyRevealed);
        setTimeout(() => setFlippingCoords([]), 650);
      }
      showToast({
        type: "success",
        title: settings.language === "vi" ? "Tự động giải hoàn tất!" : "Auto Solve Complete!",
        message: settings.language === "vi" ? `Đã thực hiện ${resp.steps_count} bước suy diễn logic.` : `Executed ${resp.steps_count} forced deduction steps.`,
      });
    } catch (err: unknown) {
      showToast({ type: "error", title: "Lỗi", message: "Không thể tự động giải." });
    } finally {
      setIsBusy(false);
    }
  };

  // Restart puzzle
  const handleRestart = async () => {
    sound.playClick();
    try {
      const resp = await api.restartGame();
      setGameState(resp.state);
      setVerdictModalCell(null);
      setHighlightedCoords([]);
      setActiveClueId(null);
      setIsReviewingBoard(false);
      setIsHintModalOpen(false);
      setHintData(null);
      showToast({
        type: "info",
        title: settings.language === "vi" ? "Khởi động lại" : "Restarted",
        message: settings.language === "vi" ? "Vụ án đã được đặt lại từ đầu." : "Puzzle reset to initial state.",
      });
    } catch (err: unknown) {
      loadInitialData();
    }
  };

  // Reset/Provision a new independent session
  const handleResetSession = async () => {
    sound.playClick();
    try {
      resetSessionId();
      const resp = await api.createNewSession(currentLevelId);
      setGameState(resp.state);
      setVerdictModalCell(null);
      setHighlightedCoords([]);
      setActiveClueId(null);
      setIsReviewingBoard(false);
      showToast({
        type: "success",
        title: settings.language === "vi" ? "Không gian mới" : "New Session Created",
        message: settings.language === "vi" ? `Đã tạo phiên chơi riêng: ${resp.session_id}` : `Private room created: ${resp.session_id}`,
      });
    } catch {
      loadInitialData();
    }
  };

  // Toggle clue highlight
  const handleToggleHighlight = (clueId: string, cells: string[]) => {
    sound.playClick();
    if (activeClueId === clueId) {
      setActiveClueId(null);
      setHighlightedCoords([]);
    } else {
      setActiveClueId(clueId);
      setHighlightedCoords(cells);
    }
  };

  // Keyboard shortcut listener
  useEffect(() => {
    const handleKeyDown = (e: KeyboardEvent) => {
      if (isSettingsOpen || isMenuOpen) return;

      if (verdictModalCell) {
        if (e.key === "c" || e.key === "C") {
          handleCallVerdict("CRIMINAL");
        } else if (e.key === "i" || e.key === "I") {
          handleCallVerdict("INNOCENT");
        } else if (e.key === "Escape") {
          setVerdictModalCell(null);
        }
      } else {
        if (e.key === "h" || e.key === "H") {
          handleHint();
        } else if (e.key === "Escape") {
          setActiveClueId(null);
          setHighlightedCoords([]);
        }
      }
    };

    window.addEventListener("keydown", handleKeyDown);
    return () => window.removeEventListener("keydown", handleKeyDown);
  }, [verdictModalCell, isSettingsOpen, isMenuOpen, isHintModalOpen]);

  const currentLevelIndex = levels.findIndex((l) => l.id === currentLevelId);
  const hasNextLevel = currentLevelIndex >= 0 && currentLevelIndex < levels.length - 1;
  const nextLevel = hasNextLevel ? levels[currentLevelIndex + 1] : null;

  const handleNextLevel = () => {
    if (nextLevel) {
      setIsReviewingBoard(false);
      handleSelectLevel(nextLevel.id);
    }
  };

  const gridSize = gameState.size || 3;

  return (
    <div
      style={{
        display: "flex",
        flexDirection: "column",
        minHeight: "100vh",
        backgroundColor: "var(--color-bg)",
      }}
    >
      {/* View 1: Main Menu (Requirement 2) */}
      {currentView === "menu" ? (
        <MainMenu
          currentLevelId={currentLevelId}
          levels={levels}
          onSelectLevel={handleSelectLevel}
          onPlay={() => setCurrentView("playing")}
          onOpenSettings={() => setIsSettingsOpen(true)}
          onOpenHelp={() => setIsMenuOpen(true)}
          lang={settings.language}
        />
      ) : (
        /* View 2: Active Gameplay Screen */
        <>
          <Header
            levelName={settings.language === "vi" ? gameState.level_name : gameState.level_name_en}
            gridSize={gridSize}
            timerMs={timerMs}
            solvedCount={gameState.solved_count || 0}
            totalCount={gameState.total_count || 9}
            theme={settings.theme === "dark" ? "dark" : "light"}
            onToggleTheme={() =>
              setSettings((s) => ({ ...s, theme: s.theme === "dark" ? "light" : "dark" }))
            }
            onHint={handleHint}
            onAutoSolve={handleAutoSolve}
            onRestart={handleRestart}
            onOpenSettings={() => setIsSettingsOpen(true)}
            onOpenMenu={() => setIsMenuOpen(true)}
            onBackToMenu={() => setCurrentView("menu")}
            lang={settings.language}
            isBusy={isBusy}
          />

          <main
            style={{
              flex: 1,
              width: "100%",
              maxWidth: gridSize >= 5 ? "1240px" : "1080px",
              margin: "0 auto",
              padding: "16px",
              display: "flex",
              flexDirection: "column",
              gap: "16px",
            }}
          >
            {/* Backend connection banner if server is unreachable */}
            {apiError && (
              <div
                style={{
                  padding: "14px 18px",
                  borderRadius: "var(--radius-control)",
                  backgroundColor: "var(--color-negative-bg)",
                  border: "2px solid var(--color-negative)",
                  color: "var(--color-ink)",
                  display: "flex",
                  alignItems: "center",
                  justifyContent: "space-between",
                  gap: "12px",
                }}
              >
                <div style={{ display: "flex", alignItems: "center", gap: "10px" }}>
                  <AlertCircle size={22} color="var(--color-negative)" />
                  <div>
                    <strong style={{ display: "block" }}>
                      {settings.language === "vi" ? "Không thể kết nối Backend Server" : "Backend Connection Error"}
                    </strong>
                    <span style={{ fontSize: "0.85rem", color: "var(--color-ink-muted)" }}>
                      {settings.language === "vi"
                        ? "Vui lòng mở terminal và chạy: `python server.py` (cổng 8000)"
                        : "Please start the Python backend: `python server.py` (port 8000)"}
                    </span>
                  </div>
                </div>
                <button
                  type="button"
                  onClick={loadInitialData}
                  style={{
                    display: "flex",
                    alignItems: "center",
                    gap: "6px",
                    padding: "8px 14px",
                    background: "var(--color-negative)",
                    color: "#ffffff",
                    borderRadius: "var(--radius-control)",
                    fontWeight: 700,
                    fontSize: "0.85rem",
                  }}
                >
                  <RefreshCw size={16} />
                  {settings.language === "vi" ? "Thử lại" : "Retry"}
                </button>
              </div>
            )}

            {/* Board Review Banner when puzzle is won and reviewing */}
            {gameState.is_won && isReviewingBoard && (
              <div
                style={{
                  display: "flex",
                  alignItems: "center",
                  justifyContent: "space-between",
                  flexWrap: "wrap",
                  gap: "12px",
                  padding: "12px 18px",
                  borderRadius: "var(--radius-control)",
                  backgroundColor: "var(--color-positive-bg)",
                  border: "2px solid var(--color-positive)",
                  boxShadow: "var(--shadow-card)",
                }}
              >
                <div style={{ display: "flex", alignItems: "center", gap: "10px" }}>
                  <Trophy size={22} color="var(--color-positive)" />
                  <div>
                    <strong style={{ display: "block", color: "var(--color-ink)", fontSize: "0.95rem" }}>
                      {settings.language === "vi" ? "Chế độ xem lại đáp án" : "Reviewing Solved Board"}
                    </strong>
                    <span style={{ fontSize: "0.82rem", color: "var(--color-ink-muted)" }}>
                      {settings.language === "vi"
                        ? "Bấm vào bất kỳ thẻ nào để soi vùng tác động của manh mối."
                        : "Tap any character card to inspect referenced regions."}
                    </span>
                  </div>
                </div>

                <div style={{ display: "flex", alignItems: "center", gap: "8px" }}>
                  {hasNextLevel && (
                    <button
                      type="button"
                      onClick={handleNextLevel}
                      style={{
                        display: "flex",
                        alignItems: "center",
                        gap: "6px",
                        padding: "8px 14px",
                        background: "var(--color-positive)",
                        color: "#ffffff",
                        borderRadius: "var(--radius-control)",
                        fontWeight: 800,
                        fontSize: "0.88rem",
                        boxShadow: "0 2px 0 #15803d",
                      }}
                    >
                      <span>{settings.language === "vi" ? "Qua màn tiếp theo" : "Next Level"}</span>
                      <ArrowRight size={16} />
                    </button>
                  )}
                  <button
                    type="button"
                    onClick={() => setIsReviewingBoard(false)}
                    style={{
                      display: "flex",
                      alignItems: "center",
                      gap: "6px",
                      padding: "8px 14px",
                      background: "var(--color-surface)",
                      color: "var(--color-ink)",
                      border: "1.5px solid var(--color-line)",
                      borderRadius: "var(--radius-control)",
                      fontWeight: 700,
                      fontSize: "0.85rem",
                    }}
                  >
                    <Trophy size={15} color="var(--color-positive)" />
                    <span>{settings.language === "vi" ? "Xem thành tích" : "Victory Stats"}</span>
                  </button>
                </div>
              </div>
            )}

            {/* Responsive Board Layout */}
            <div className={`game-layout ${gridSize >= 5 ? "layout-5x5" : ""}`}>
              {/* Column 1: Grid */}
              <section className="grid-column">
                <div className="board-container">
                  <div
                    style={{
                      display: "grid",
                      gridTemplateColumns: `repeat(${gridSize}, 1fr)`,
                      gap: gridSize >= 5 ? "8px" : "12px",
                      width: "100%",
                      maxWidth: gridSize >= 5 ? "640px" : gridSize === 4 ? "560px" : "480px",
                      margin: "0 auto",
                    }}
                  >
                    {gameState.cells.map((cell) => (
                      <CharacterCard
                        key={cell.coord}
                        cell={cell}
                        isSelected={verdictModalCell?.coord === cell.coord}
                        isHighlighted={highlightedCoords.includes(cell.coord)}
                        isRejected={rejectedCoord === cell.coord}
                        isPulsing={pulsingCoord === cell.coord}
                        isFlipping={flippingCoords.includes(cell.coord)}
                        onClick={() => handleCellClick(cell)}
                        lang={settings.language}
                      />
                    ))}
                  </div>
                </div>
              </section>

              {/* Column 2: Clues Dossier */}
              <aside className="dossier-column">
                <div
                  style={{
                    backgroundColor: "var(--color-surface)",
                    border: "2px solid var(--color-line)",
                    borderRadius: "var(--radius-panel)",
                    boxShadow: "var(--shadow-card)",
                    height: "100%",
                    maxHeight: gridSize >= 5 ? "660px" : "560px",
                    overflowY: "auto",
                  }}
                >
                  <ClueList
                    clues={gameState.revealed_clues || []}
                    activeHighlightId={activeClueId}
                    onToggleHighlight={handleToggleHighlight}
                    lang={settings.language}
                  />
                </div>
              </aside>
            </div>
          </main>
        </>
      )}

      {/* Sleek Verdict Popup Modal */}
      <VerdictModal
        cell={verdictModalCell}
        isOpen={Boolean(verdictModalCell)}
        onClose={() => setVerdictModalCell(null)}
        onCall={handleCallVerdict}
        lang={settings.language}
        isBusy={isBusy}
      />

      {/* Deductive Hint Modal (displays only hint reasoning, does not open verdict choice) */}
      <HintModal
        hint={hintData}
        cell={hintCell}
        isOpen={isHintModalOpen}
        onClose={() => setIsHintModalOpen(false)}
        lang={settings.language}
      />

      {/* Floating Feedback Toast */}
      <FeedbackToast toast={toast} onDismiss={() => setToast(null)} />

      {/* Settings Modal */}
      <SettingsModal
        isOpen={isSettingsOpen}
        onClose={() => setIsSettingsOpen(false)}
        settings={settings}
        onUpdateSettings={(newVals) => setSettings((s) => ({ ...s, ...newVals }))}
        apiUrl={import.meta.env.VITE_API_URL || ""}
        sessionId={gameState.session_id || getSessionId()}
        onResetSession={handleResetSession}
      />

      {/* Menu / Help Modal */}
      <MenuModal
        isOpen={isMenuOpen}
        onClose={() => setIsMenuOpen(false)}
        lang={settings.language}
      />

      {/* Win Celebration Modal */}
      <WinModal
        isOpen={Boolean(gameState.is_won && currentView === "playing" && !isReviewingBoard)}
        onRestart={handleRestart}
        onReview={() => setIsReviewingBoard(true)}
        onNextLevel={handleNextLevel}
        hasNextLevel={hasNextLevel}
        timerMs={timerMs}
        totalCards={gameState.total_count || 9}
        lang={settings.language}
      />

      {/* Layout styles */}
      <style>{`
        .game-layout {
          display: grid;
          grid-template-columns: 1fr;
          gap: 16px;
        }

        @media (min-width: 860px) {
          .game-layout {
            grid-template-columns: 1.2fr 1fr;
            align-items: start;
          }
          .game-layout.layout-5x5 {
            grid-template-columns: 1.4fr 1fr;
          }
        }

        @keyframes spin {
          from { transform: rotate(0deg); }
          to { transform: rotate(360deg); }
        }
        .spinner {
          animation: spin 1s linear infinite;
        }
      `}</style>
    </div>
  );
}
