import React, { useEffect, useState, useCallback } from "react";
import { api } from "./api";
import { CellData, GameState, SettingsConfig } from "./types";
import { sound } from "./sound";
import { useTimer } from "./hooks/useTimer";
import { Header } from "./components/Header";
import { CharacterCard } from "./components/CharacterCard";
import { ActionBar } from "./components/ActionBar";
import { ClueList } from "./components/ClueList";
import { SettingsModal } from "./components/SettingsModal";
import { MenuModal } from "./components/MenuModal";
import { WinModal } from "./components/WinModal";
import { FeedbackToast, ToastMessage } from "./components/FeedbackToast";
import { AlertCircle, RefreshCw } from "lucide-react";

export function App() {
  const [gameState, setGameState] = useState<GameState | null>(null);
  const [loading, setLoading] = useState<boolean>(true);
  const [apiError, setApiError] = useState<string | null>(null);
  const [isBusy, setIsBusy] = useState<boolean>(false);

  // Selection & Interactions
  const [selectedCoord, setSelectedCoord] = useState<string | null>(null);
  const [highlightedCoords, setHighlightedCoords] = useState<string[]>([]);
  const [activeClueId, setActiveClueId] = useState<string | null>(null);
  const [rejectedCoord, setRejectedCoord] = useState<string | null>(null);

  // Modals & Feedback
  const [isSettingsOpen, setIsSettingsOpen] = useState(false);
  const [isMenuOpen, setIsMenuOpen] = useState(false);
  const [toast, setToast] = useState<ToastMessage | null>(null);

  // Settings State
  const [settings, setSettings] = useState<SettingsConfig>(() => {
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

  // Timer: runs while puzzle is active and not won
  const isPlaying = Boolean(gameState && !gameState.is_won && !loading);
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

  // Fetch game state from backend
  const loadState = useCallback(async () => {
    try {
      setLoading(true);
      setApiError(null);
      const state = await api.getGameState();
      setGameState(state);
      setSelectedCoord(null);
      setHighlightedCoords([]);
      setActiveClueId(null);
    } catch (err: unknown) {
      const msg = err instanceof Error ? err.message : "Cannot connect to backend server";
      setApiError(msg);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    loadState();
  }, [loadState]);

  // Handle cell selection
  const handleSelectCell = (coord: string) => {
    sound.playClick();
    if (!gameState) return;
    const cell = gameState.cells.find((c) => c.coord === coord);
    if (!cell) return;

    if (cell.is_revealed) {
      // If already revealed, highlight its clue referenced cells
      if (cell.clue) {
        handleToggleHighlight(cell.clue.id, cell.clue.referenced_cells);
      }
      return;
    }

    // Toggle selection on unrevealed card
    setSelectedCoord((curr) => (curr === coord ? null : coord));
  };

  // Submit verdict for selected cell
  const handleCallVerdict = async (status: "CRIMINAL" | "INNOCENT") => {
    if (!selectedCoord || isBusy) return;
    setIsBusy(true);

    try {
      const resp = await api.submitVerdict(selectedCoord, status);
      setGameState(resp.state);

      if (resp.is_accepted) {
        sound.playSuccess();
        sound.playCardFlip();
        setSelectedCoord(null);
        showToast({
          type: "success",
          title: settings.language === "vi" ? "Chính xác! (ACCEPTED)" : "Accepted!",
          message: resp.message,
        });

        if (resp.state.is_won) {
          sound.playWin();
        }
      } else {
        // Rejection
        sound.playReject();
        setRejectedCoord(selectedCoord);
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
      if (hint.has_hint && hint.coord) {
        setSelectedCoord(hint.coord);
        showToast({
          type: "info",
          title: settings.language === "vi" ? `Gợi ý: ${hint.name} (${hint.coord})` : `Hint: ${hint.name} (${hint.coord})`,
          message: `${settings.language === "vi" ? "Bị ép buộc là:" : "Forced to be:"} ${hint.status}. ${hint.reason}`,
        }, 6000);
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

  // Run auto solve
  const handleAutoSolve = async () => {
    if (isBusy) return;
    setIsBusy(true);
    sound.playClick();

    try {
      const resp = await api.autoSolve();
      setGameState(resp.state);
      setSelectedCoord(null);
      sound.playWin();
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
      setSelectedCoord(null);
      setHighlightedCoords([]);
      setActiveClueId(null);
      showToast({
        type: "info",
        title: settings.language === "vi" ? "Khởi động lại" : "Restarted",
        message: settings.language === "vi" ? "Vụ án đã được đặt lại từ đầu." : "Puzzle reset to initial state.",
      });
    } catch (err: unknown) {
      loadState();
    }
  };

  // Highlight cells referenced by a clue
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
      if (isSettingsOpen || isMenuOpen || !selectedCoord) return;
      if (e.key === "c" || e.key === "C") {
        handleCallVerdict("CRIMINAL");
      } else if (e.key === "i" || e.key === "I") {
        handleCallVerdict("INNOCENT");
      } else if (e.key === "Escape") {
        setSelectedCoord(null);
        setActiveClueId(null);
        setHighlightedCoords([]);
      } else if (e.key === "h" || e.key === "H") {
        handleHint();
      }
    };

    window.addEventListener("keydown", handleKeyDown);
    return () => window.removeEventListener("keydown", handleKeyDown);
  }, [selectedCoord, isSettingsOpen, isMenuOpen]);

  const selectedCell = gameState?.cells.find((c) => c.coord === selectedCoord) || null;

  return (
    <div
      style={{
        display: "flex",
        flexDirection: "column",
        minHeight: "100vh",
        backgroundColor: "var(--color-bg)",
      }}
    >
      {/* Header bar */}
      <Header
        timerMs={timerMs}
        solvedCount={gameState?.solved_count || 0}
        totalCount={gameState?.total_count || 9}
        theme={settings.theme === "dark" ? "dark" : "light"}
        onToggleTheme={() =>
          setSettings((s) => ({ ...s, theme: s.theme === "dark" ? "light" : "dark" }))
        }
        onHint={handleHint}
        onAutoSolve={handleAutoSolve}
        onRestart={handleRestart}
        onOpenSettings={() => setIsSettingsOpen(true)}
        onOpenMenu={() => setIsMenuOpen(true)}
        lang={settings.language}
        isBusy={isBusy}
      />

      {/* Main Body */}
      <main
        style={{
          flex: 1,
          width: "100%",
          maxWidth: "1080px",
          margin: "0 auto",
          padding: "16px",
          display: "flex",
          flexDirection: "column",
          gap: "16px",
        }}
      >
        {/* API Error Banner if backend server is not running */}
        {apiError && (
          <div
            style={{
              padding: "16px",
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
                  {settings.language === "vi" ? "Không thể kết nối đến Backend Server" : "Backend Connection Error"}
                </strong>
                <span style={{ fontSize: "0.85rem", color: "var(--color-ink-muted)" }}>
                  {settings.language === "vi"
                    ? "Vui lòng mở terminal và khởi động server backend Python: `python server.py` (port 8000)"
                    : "Please start the Python backend server: `python server.py` (port 8000)"}
                </span>
              </div>
            </div>
            <button
              type="button"
              onClick={loadState}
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

        {/* Content Layout: Responsive 2-column or 1-column */}
        <div className="game-layout">
          {/* Column 1: Hero 3x3 Card Grid */}
          <section className="grid-column">
            <div className="board-container">
              {loading && !gameState ? (
                <div style={{ display: "grid", placeItems: "center", height: "360px", color: "var(--color-ink-muted)" }}>
                  <RefreshCw className="spinner" size={32} />
                </div>
              ) : (
                <div
                  style={{
                    display: "grid",
                    gridTemplateColumns: "repeat(3, 1fr)",
                    gap: "12px",
                    width: "100%",
                    maxWidth: "520px",
                    margin: "0 auto",
                  }}
                >
                  {gameState?.cells.map((cell) => (
                    <CharacterCard
                      key={cell.coord}
                      cell={cell}
                      isSelected={selectedCoord === cell.coord}
                      isHighlighted={highlightedCoords.includes(cell.coord)}
                      isRejected={rejectedCoord === cell.coord}
                      onClick={() => handleSelectCell(cell.coord)}
                      lang={settings.language}
                    />
                  ))}
                </div>
              )}
            </div>
          </section>

          {/* Column 2: Revealed Clues Dossier */}
          <aside className="dossier-column">
            <div
              style={{
                backgroundColor: "var(--color-surface)",
                border: "2px solid var(--color-line)",
                borderRadius: "var(--radius-panel)",
                boxShadow: "var(--shadow-card)",
                height: "100%",
                maxHeight: "560px",
                overflowY: "auto",
              }}
            >
              <ClueList
                clues={gameState?.revealed_clues || []}
                activeHighlightId={activeClueId}
                onToggleHighlight={handleToggleHighlight}
                lang={settings.language}
              />
            </div>
          </aside>
        </div>
      </main>

      {/* Persistent Bottom Action Bar (Thumb Zone) */}
      <footer style={{ position: "sticky", bottom: 0, zIndex: 30 }}>
        <ActionBar
          selectedCell={selectedCell}
          onCall={handleCallVerdict}
          onDeselect={() => setSelectedCoord(null)}
          lang={settings.language}
          isBusy={isBusy}
        />
      </footer>

      {/* Floating Feedback Toast */}
      <FeedbackToast toast={toast} onDismiss={() => setToast(null)} />

      {/* Settings Modal */}
      <SettingsModal
        isOpen={isSettingsOpen}
        onClose={() => setIsSettingsOpen(false)}
        settings={settings}
        onUpdateSettings={(newVals) => setSettings((s) => ({ ...s, ...newVals }))}
        apiUrl={import.meta.env.VITE_API_URL || ""}
      />

      {/* Menu / Rules Modal */}
      <MenuModal
        isOpen={isMenuOpen}
        onClose={() => setIsMenuOpen(false)}
        lang={settings.language}
      />

      {/* Win Modal */}
      <WinModal
        isOpen={Boolean(gameState?.is_won)}
        onRestart={handleRestart}
        timerMs={timerMs}
        totalCards={gameState?.total_count || 9}
        lang={settings.language}
      />

      {/* Responsive layout styles */}
      <style>{`
        .game-layout {
          display: grid;
          grid-template-columns: 1fr;
          gap: 16px;
        }

        @media (min-width: 840px) {
          .game-layout {
            grid-template-columns: 1.25fr 1fr;
            align-items: start;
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
