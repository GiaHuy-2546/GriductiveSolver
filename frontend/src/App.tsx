import React, { useEffect, useState, useCallback, useMemo, useRef } from "react";
import { api, getSessionId, resetSessionId, API_BASE_URL } from "./api";
import { CellData, CharacterStatus, CompareResponse, GameState, SettingsConfig, HintResponse, StopReason } from "./types";
import { sound } from "./sound";
import { useTimer } from "./hooks/useTimer";
import { Header } from "./components/Header";
import { CharacterCard, MarkColor } from "./components/CharacterCard";
import { ClueList } from "./components/ClueList";
import { SettingsModal } from "./components/SettingsModal";
import { MenuModal } from "./components/MenuModal";
import { WinModal } from "./components/WinModal";
import { VerdictModal } from "./components/VerdictModal";
import { MainMenu, LevelInfo } from "./components/MainMenu";
import { FeedbackToast, ToastMessage } from "./components/FeedbackToast";
import { HintModal } from "./components/HintModal";
import { CompareModal } from "./components/CompareModal";
import { ServerLoadingScreen } from "./components/ServerLoadingScreen";
import { EV_LIFT, EV_SCALE, EvidenceOverlay } from "./components/EvidenceOverlay";
import { HintFocusBar, HintSideCard } from "./components/HintFocus";
import { DemoControls, DemoPanel } from "./components/DemoPanel";
import { FocusRole } from "./components/FlipCard/FlipCard";
import { useDeductionDemo } from "./hooks/useDeductionDemo";
import { loadPlayedLevels, loadCompletedLevels, savePlayedLevel, saveCompletedLevel } from "./utils/progressStorage";
import { getMentionedCharacters, renderHighlightedText } from "./utils/clueParser";
import { AlertCircle, RefreshCw, Trophy, ArrowRight, Eye, Grid, FileText, Check, X as XIcon } from "lucide-react";

export const DEFAULT_LEVELS: LevelInfo[] = [
  {
    id: "level_1_3x3",
    name: "Vụ án 1: Tân binh",
    name_en: "Case 1: Novice",
    size: 3,
    difficulty: "Basic",
    description: "Bắt đầu với vụ án nhỏ tại thị trấn 9 cư dân.",
    description_en: "Start with a small mystery in a town of 9 residents.",
    total_cells: 9,
  },
  {
    id: "level_2_4x4",
    name: "Vụ án 2: Thám tử tập sự",
    name_en: "Case 2: Detective",
    size: 4,
    difficulty: "Basic",
    description: "Vụ án mở rộng lên khu phố 16 người với mạng lưới manh mối phức tạp.",
    description_en: "The case expands to a district of 16 suspects with chained clues.",
    total_cells: 16,
  },
  {
    id: "level_3_5x5",
    name: "Vụ án 3: Đại án thành phố",
    name_en: "Case 3: City-wide Case",
    size: 5,
    difficulty: "Basic",
    description: "Đại án toàn thành phố với 25 nghi phạm. Manh mối còn trực tiếp, hợp để khởi động.",
    description_en: "A city-wide case with 25 suspects. Clues are still direct, a good warm-up.",
    total_cells: 25,
  },
];

export const DEFAULT_GAME_STATE: GameState = {
  level_id: "level_1_3x3",
  level_name: "Vụ án 1: Tân binh",
  level_name_en: "Case 1: Novice",
  difficulty: "Basic",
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
      source_name: "An",
    },
  ],
  cells: [
    { coord: "A1", name: "An", profession: "Guard", is_revealed: true, proved_status: "CRIMINAL", avatar: "/avatars/an.png", clue: { id: "C_A1", type: "EXACTLY", description: "Hàng 1 có đúng 1 Criminal.", referenced_cells: ["A1", "B1", "C1"] } },
    { coord: "B1", name: "Bình", profession: "Cook", is_revealed: false, proved_status: null, avatar: "/avatars/binh.png", clue: null },
    { coord: "C1", name: "Chi", profession: "Detective", is_revealed: false, proved_status: null, avatar: "/avatars/chi.png", clue: null },
    { coord: "A2", name: "Dũng", profession: "Clerk", is_revealed: false, proved_status: null, avatar: "/avatars/dung.png", clue: null },
    { coord: "B2", name: "Én", profession: "Doctor", is_revealed: false, proved_status: null, avatar: "/avatars/en.png", clue: null },
    { coord: "C2", name: "Phi", profession: "Farmer", is_revealed: false, proved_status: null, avatar: "/avatars/phi.png", clue: null },
    { coord: "A3", name: "Giang", profession: "Lawyer", is_revealed: false, proved_status: null, avatar: "/avatars/giang.png", clue: null },
    { coord: "B3", name: "Huy", profession: "Astronaut", is_revealed: false, proved_status: null, avatar: "/avatars/huy.png", clue: null },
    { coord: "C3", name: "Im", profession: "Guard", is_revealed: false, proved_status: null, avatar: "/avatars/im.png", clue: null },
  ],
};

export function App() {
  // Navigation View: "menu" | "playing"
  const [currentView, setCurrentView] = useState<"menu" | "playing">("menu");

  const [gameState, setGameState] = useState<GameState>(DEFAULT_GAME_STATE);
  const [levels, setLevels] = useState<LevelInfo[]>(DEFAULT_LEVELS);
  const [currentLevelId, setCurrentLevelId] = useState<string>("level_1_3x3");

  // Persistent progress tracking across sessions (localStorage + Cookies)
  const [playedLevels, setPlayedLevels] = useState<Set<string>>(() => loadPlayedLevels());
  const [completedLevels, setCompletedLevels] = useState<Set<string>>(() => loadCompletedLevels());

  const [loading, setLoading] = useState<boolean>(false);
  const [serverReady, setServerReady] = useState<boolean>(false);
  const [serverStatus, setServerStatus] = useState<"checking" | "connected" | "error">("checking");
  const [apiError, setApiError] = useState<string | null>(null);
  const [isBusy, setIsBusy] = useState<boolean>(false);

  // Cell interaction states
  const [verdictModalCell, setVerdictModalCell] = useState<CellData | null>(null);
  const [highlightedCoords, setHighlightedCoords] = useState<string[]>([]);
  const [activeClueId, setActiveClueId] = useState<string | null>(null);
  const [rejectedCoord, setRejectedCoord] = useState<string | null>(null);
  const [pulsingCoord, setPulsingCoord] = useState<string | null>(null);
  const [flippingCoords, setFlippingCoords] = useState<string[]>([]);

  // User Mark & Clue Strikethrough states
  const [isMarkMode, setIsMarkMode] = useState<boolean>(false);
  const [cellMarks, setCellMarks] = useState<Record<string, MarkColor | undefined>>({});
  const [dimmedClueCoords, setDimmedClueCoords] = useState<Set<string>>(new Set());

  // Hint & Review states
  const [hintData, setHintData] = useState<HintResponse | null>(null);
  const [hintCell, setHintCell] = useState<CellData | null>(null);
  const [activeHintTarget, setActiveHintTarget] = useState<HintResponse | null>(null);
  const [isHintModalOpen, setIsHintModalOpen] = useState(false);
  const [isReviewingBoard, setIsReviewingBoard] = useState(false);
  const [isReviewBannerDismissed, setIsReviewBannerDismissed] = useState(false);

  // Modals & Feedback
  const [isSettingsOpen, setIsSettingsOpen] = useState(false);
  const [isMenuOpen, setIsMenuOpen] = useState(false);
  const [isCompareOpen, setIsCompareOpen] = useState(false);
  const [compareLoading, setCompareLoading] = useState(false);
  const [compareRuns, setCompareRuns] = useState<CompareResponse[]>([]);
  const [compareError, setCompareError] = useState<string | null>(null);
  const [compareWaveMode, setCompareWaveMode] = useState(false);
  const [compareRepeat, setCompareRepeat] = useState(3);
  const [compareProgress, setCompareProgress] = useState<{ done: number; total: number } | null>(null);
  const compareTokenRef = useRef(0);

  // Board grid element: cards inside carry data-coord, used to anchor pins and strings
  const gridRef = useRef<HTMLDivElement>(null);
  const [toast, setToast] = useState<ToastMessage | null>(null);
  const [mobileTab, setMobileTab] = useState<"board" | "clues">("board");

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

  // Timer: runs only while in game and not won; resets when switching to a different level or restarting
  const [timerResetKey, setTimerResetKey] = useState(0);
  const isPlaying = Boolean(currentView === "playing" && gameState && !gameState.is_won && !loading);
  const timerMs = useTimer(isPlaying, timerResetKey);

  // Show a toast message with auto-dismiss
  const showToast = useCallback((msg: ToastMessage, duration = 4000) => {
    setToast(msg);
    if (duration > 0) {
      setTimeout(() => {
        setToast((curr) => (curr === msg ? null : curr));
      }, duration);
    }
  }, []);

  // Step-by-step Logic Agent demo (drives the real backend: classify -> hint -> verdict)
  const demo = useDeductionDemo({
    onState: (state) => setGameState(state),
    onReveal: (coord) => {
      sound.playCardFlip();
      setFlippingCoords((prev) => [...prev, coord]);
      setTimeout(() => setFlippingCoords((prev) => prev.filter((c) => c !== coord)), 650);
    },
    onFinish: (reason: StopReason) => {
      if (reason === "SOLVED") sound.playWin();
      else sound.playReject();
    },
  });

  // Fetch game state and levels from backend, verifying connection before opening menu
  const loadInitialData = useCallback(async () => {
    try {
      setLoading(true);
      setServerStatus("checking");
      setApiError(null);

      // Verify connection to backend server healthcheck
      await api.checkHealth().catch(() => null);

      // Fetch level list from backend
      const levelsData = await api.getLevels();
      if (levelsData && levelsData.levels) {
        setLevels(levelsData.levels);
        if (levelsData.current_level_id) {
          setCurrentLevelId(levelsData.current_level_id);
        }
      }

      // Fetch current game state from backend
      const state = await api.getGameState();
      if (state && state.cells) {
        setGameState(state);
        if (state.level_id) {
          setCurrentLevelId(state.level_id);
        }
      }

      // Server successfully responded! Reveal game menu
      setServerStatus("connected");
      setServerReady(true);
      setApiError(null);
    } catch (err: unknown) {
      const msg = err instanceof Error ? err.message : "Cannot connect to backend server";
      setApiError(msg);
      setServerStatus("error");
      setServerReady(false);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    loadInitialData();
  }, [loadInitialData]);

  // Track level completion into persistent storage & state (localStorage + Cookies)
  useEffect(() => {
    if (gameState.is_won && gameState.level_id) {
      const updatedComp = saveCompletedLevel(gameState.level_id);
      setCompletedLevels(new Set(updatedComp));
      const updatedPlayed = savePlayedLevel(gameState.level_id);
      setPlayedLevels(new Set(updatedPlayed));
    }
  }, [gameState.is_won, gameState.level_id]);

  // Select level (keeps active progress & timer if clicking the level already being played)
  const handleSelectLevel = async (levelId: string) => {
    sound.playClick();
    if (levelId === gameState.level_id) {
      setCurrentLevelId(levelId);
      return;
    }
    if (demo.active) demo.stop();
    const updated = savePlayedLevel(levelId);
    setPlayedLevels(new Set(updated));
    try {
      setIsBusy(true);
      const resp = await api.selectLevel(levelId);
      setCurrentLevelId(levelId);
      if (resp && resp.state) {
        setGameState(resp.state);
      }
      setTimerResetKey((k) => k + 1);
      setVerdictModalCell(null);
      setHighlightedCoords([]);
      setActiveClueId(null);
      setIsReviewingBoard(false);
      setIsReviewBannerDismissed(false);
      setIsHintModalOpen(false);
      setHintData(null);
      setActiveHintTarget(null);
      setCellMarks({});
      setDimmedClueCoords(new Set());
    } catch (err: unknown) {
      showToast({ type: "error", title: "Lỗi", message: "Không thể đổi màn chơi." });
    } finally {
      setIsBusy(false);
    }
  };

  // Safe Start Game from Menu (ensures server session level perfectly matches chosen level)
  const handleStartGame = async (targetLevelId?: string) => {
    sound.playClick();
    const targetId = targetLevelId || currentLevelId;
    const updated = savePlayedLevel(targetId);
    setPlayedLevels(new Set(updated));
    if (gameState.level_id !== targetId) {
      await handleSelectLevel(targetId);
    }
    setCurrentView("playing");
  };

  const COLOR_ORDER: (MarkColor | undefined)[] = [undefined, "red", "green", "yellow", "blue", "purple"];

  // Cycle mark color on character card (Requirement: Đỏ -> Xanh lá -> Vàng -> Xanh dương -> Tím -> Unmark)
  const handleCycleMark = (coord: string) => {
    sound.playClick();
    setCellMarks((prev) => {
      const current = prev[coord];
      const currentIndex = COLOR_ORDER.indexOf(current);
      const nextColor = COLOR_ORDER[(currentIndex + 1) % COLOR_ORDER.length];
      const next = { ...prev };
      if (!nextColor) {
        delete next[coord];
      } else {
        next[coord] = nextColor;
      }
      return next;
    });
  };

  // Toggle hiding / strikethrough clue on character & right clue list (Requirement: nhấn giữ ô nhân vật)
  const handleToggleDimClue = (coord: string) => {
    sound.playClick();
    setDimmedClueCoords((prev) => {
      const next = new Set(prev);
      if (next.has(coord)) {
        next.delete(coord);
        showToast({
          type: "info",
          title: settings.language === "vi" ? "Đã hiện lại manh mối" : "Clue Restored",
          message: settings.language === "vi" ? `Đã bỏ gạch manh mối của ${coord}` : `Restored clue of ${coord}`,
        });
      } else {
        next.add(coord);
        showToast({
          type: "info",
          title: settings.language === "vi" ? "Đã gạch manh mối" : "Clue Crossed Out",
          message: settings.language === "vi" ? `Đã làm mờ manh mối của ${coord}` : `Dimmed and crossed out clue of ${coord}`,
        });
      }
      return next;
    });
  };

  // Cell click handler
  const handleCellClick = (cell: CellData, e?: React.MouseEvent) => {
    // The demo drives the board; cards are read-only while it runs
    if (demo.active) return;

    // Evidence focus: the glowing target concludes the hint, any other card just dismisses it
    if (activeHintTarget) {
      if (cell.coord === activeHintTarget.coord) {
        handleSolveHint();
      } else {
        setActiveHintTarget(null);
      }
      return;
    }

    // If Mark mode is active OR user holds Shift key -> cycle mark color
    if (isMarkMode || e?.shiftKey) {
      handleCycleMark(cell.coord);
      return;
    }

    sound.playClick();

    if (cell.is_revealed) {
      // Already revealed card - gentle pulse & toggle region highlight
      setPulsingCoord(cell.coord);
      setTimeout(() => setPulsingCoord(null), 300);

      if (cell.clue) {
        handleToggleHighlight(cell.clue.id, cell.clue.referenced_cells);
      }
      return;
    }

    // Unrevealed card - open sleek verdict popup overlay!
    setVerdictModalCell(cell);
  };

  // Submit verdict from modal
  const handleCallVerdict = async (status: "CRIMINAL" | "INNOCENT") => {
    if (!verdictModalCell) return;
    await submitVerdictFor(verdictModalCell.coord, status);
  };

  // Shared verdict submission (verdict modal and hint "conclude" action)
  const submitVerdictFor = async (targetCoord: string, status: CharacterStatus) => {
    if (isBusy) return;
    setIsBusy(true);

    try {
      const resp = await api.submitVerdict(targetCoord, status);
      setGameState(resp.state);

      if (resp.is_accepted) {
        sound.playSuccess();
        sound.playCardFlip();
        setVerdictModalCell(null); // Close popup on success
        setActiveHintTarget(null); // Clear hint target if proved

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
        // Rejection: close popup immediately so user sees the board shake & clear error toast
        sound.playReject();
        setVerdictModalCell(null);
        setRejectedCoord(targetCoord);
        setTimeout(() => setRejectedCoord(null), 400);

        showToast({
          type: resp.result === "CONTRADICTED" ? "error" : "warning",
          title: resp.result === "CONTRADICTED"
            ? (settings.language === "vi" ? "Mâu thuẫn logic! (CONTRADICTED)" : "Contradicted!")
            : (settings.language === "vi" ? "Chưa đủ chứng cứ! (NOT_PROVABLE)" : "Not Provable!"),
          message: resp.message,
        }, 4000);
      }
    } catch (err: unknown) {
      sound.playReject();
      setVerdictModalCell(null);
      const msg = err instanceof Error ? err.message : "Error submitting verdict";
      showToast({ type: "error", title: "Lỗi kết nối", message: msg });
    } finally {
      setIsBusy(false);
    }
  };

  // Hint as an evidence board:
  //   click 1 -> dim unrelated cards, pin the proving clues and the provable character with red string
  //   click on the pin / glowing card -> conclude it (normal verdict, re-checked by the engine)
  //   Hint again -> open the explanation; click elsewhere or Esc -> dismiss
  const handleHint = async () => {
    if (isBusy || demo.active) return;

    if (activeHintTarget) {
      sound.playClick();
      setIsHintModalOpen(true);
      return;
    }

    setIsBusy(true);
    sound.playClick();

    try {
      const hint = await api.getHint();
      if (hint.has_hint && hint.coord && gameState) {
        const hintCoord = hint.coord;
        const targetCell = gameState.cells.find((c) => c.coord === hintCoord) || null;
        setHintCell(targetCell);
        setHintData(hint);
        setActiveHintTarget(hint);
        setActiveClueId(null);
        setHighlightedCoords([]);
        setVerdictModalCell(null);
        setMobileTab("board");
      } else {
        showToast({
          type: "warning",
          title: settings.language === "vi" ? "Hết nước đi chứng minh được" : "No Provable Move",
          message:
            hint.stop_reason === "STUCK"
              ? settings.language === "vi"
                ? "Tri thức công khai hiện không ép buộc ô úp nào (STUCK)."
                : "Public knowledge forces no face-down card right now (STUCK)."
              : hint.message || "No forced moves currently available.",
        });
      }
    } catch (err: unknown) {
      showToast({ type: "error", title: "Lỗi", message: "Không thể lấy gợi ý." });
    } finally {
      setIsBusy(false);
    }
  };

  const handleSolveHint = () => {
    if (!activeHintTarget?.coord || !activeHintTarget.status) return;
    void submitVerdictFor(activeHintTarget.coord, activeHintTarget.status);
  };

  const dismissHint = () => setActiveHintTarget(null);

  // Click anywhere outside the evidence (and outside the hint controls) dismisses the hint
  useEffect(() => {
    if (!activeHintTarget || demo.active) return;
    const onDocClick = (e: MouseEvent) => {
      const el = e.target as Element | null;
      if (el && typeof el.closest === "function" && el.closest('[data-hint-keep="true"]')) return;
      setActiveHintTarget(null);
    };
    document.addEventListener("click", onDocClick);
    return () => document.removeEventListener("click", onDocClick);
  }, [activeHintTarget, demo.active]);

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
      setActiveHintTarget(null);
      if (resp.state.is_won) sound.playWin();
      else sound.playReject();

      if (newlyRevealed.length > 0) {
        setFlippingCoords(newlyRevealed);
        setTimeout(() => setFlippingCoords([]), 650);
      }
      const vi = settings.language === "vi";
      if (resp.state.is_won) {
        showToast({
          type: "success",
          title: vi ? "Tự động giải hoàn tất!" : "Auto Solve Complete!",
          message: vi ? `Đã thực hiện ${resp.steps_count} bước suy diễn logic.` : `Executed ${resp.steps_count} forced deduction steps.`,
        });
      } else {
        const reason = resp.stop_reason || "STUCK";
        showToast({
          type: "warning",
          title: vi ? `Agent dừng lại (${reason})` : `Agent stopped (${reason})`,
          message: vi
            ? `Đã lật ${resp.steps_count} ô; không còn ô nào bị ép buộc nên agent không đoán tiếp.`
            : `Flipped ${resp.steps_count} cards; nothing else is forced, so the agent does not guess.`,
        }, 6000);
      }
    } catch (err: unknown) {
      showToast({ type: "error", title: "Lỗi", message: "Không thể tự động giải." });
    } finally {
      setIsBusy(false);
    }
  };

  // Compare DPLL and Vuong Hao on the current level; timings are repeated and reported as medians
  const runCompare = async (wave = compareWaveMode, repeat = compareRepeat) => {
    const token = ++compareTokenRef.current;
    setIsCompareOpen(true);
    setCompareLoading(true);
    setCompareError(null);
    setCompareRuns([]);
    setCompareProgress({ done: 0, total: repeat });
    const collected: CompareResponse[] = [];
    try {
      for (let i = 0; i < repeat; i++) {
        const resp = await api.compareAlgorithms(wave);
        if (token !== compareTokenRef.current) return;
        collected.push(resp);
        setCompareProgress({ done: i + 1, total: repeat });
      }
      setCompareRuns(collected);
    } catch (err: unknown) {
      if (token !== compareTokenRef.current) return;
      setCompareError(err instanceof Error ? err.message : "Không thể chạy so sánh thuật toán.");
    } finally {
      if (token === compareTokenRef.current) {
        setCompareLoading(false);
        setCompareProgress(null);
      }
    }
  };

  // Restart puzzle
  const handleRestart = async () => {
    sound.playClick();
    try {
      const resp = await api.restartGame();
      setGameState(resp.state);
      setTimerResetKey((k) => k + 1);
      setVerdictModalCell(null);
      setHighlightedCoords([]);
      setActiveClueId(null);
      setIsReviewingBoard(false);
      setIsReviewBannerDismissed(false);
      setIsHintModalOpen(false);
      setHintData(null);
      setActiveHintTarget(null);
      setCellMarks({});
      setDimmedClueCoords(new Set());
      if (demo.active) demo.rewind();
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
      if (demo.active) demo.stop();
      const resp = await api.createNewSession(currentLevelId);
      setGameState(resp.state);
      setTimerResetKey((k) => k + 1);
      setVerdictModalCell(null);
      setActiveHintTarget(null);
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

  // Active clue currently highlighted / inspected
  const activeClue = useMemo(() => {
    if (!activeClueId) return null;
    return (
      gameState.revealed_clues.find((c) => c.id === activeClueId) ||
      gameState.cells.find((c) => c.clue?.id === activeClueId)?.clue ||
      null
    );
  }, [activeClueId, gameState.revealed_clues, gameState.cells]);

  // Mentioned characters in the currently highlighted clue and their matching colors
  const activeMentionMap = useMemo(() => {
    if (!activeClue?.description) return {};
    const mentions = getMentionedCharacters(activeClue.description, gameState.cells);
    const map: Record<string, { color: string; glow: string }> = {};
    mentions.forEach((m) => {
      map[m.coord] = { color: m.style.color, glow: m.style.glow };
    });
    return map;
  }, [activeClue, gameState.cells]);

  // Toggle clue highlight
  const handleToggleHighlight = (clueId: string, cells: string[]) => {
    sound.playClick();
    if (activeClueId === clueId) {
      setActiveClueId(null);
      setHighlightedCoords([]);
    } else {
      setActiveClueId(clueId);
      const foundClue =
        gameState.revealed_clues.find((c) => c.id === clueId) ||
        gameState.cells.find((c) => c.clue?.id === clueId)?.clue;
      const desc = foundClue?.description || "";
      const mentions = getMentionedCharacters(desc, gameState.cells);
      const mentionedCoords = mentions.map((m) => m.coord);
      const combined = Array.from(new Set([...cells, ...mentionedCoords]));
      setHighlightedCoords(combined);
    }
  };

  // Demo toggle: entering clears hint / inspect state, exiting keeps the board as it is
  const toggleDemo = () => {
    sound.playClick();
    if (demo.active) {
      demo.stop();
      return;
    }
    setActiveHintTarget(null);
    setIsHintModalOpen(false);
    setVerdictModalCell(null);
    setActiveClueId(null);
    setHighlightedCoords([]);
    setIsMarkMode(false);
    setIsReviewingBoard(false);
    setMobileTab("board");
    demo.start();
  };

  // Keyboard shortcut listener (reads the latest state through a ref, so it never goes stale)
  const keyHandlerRef = useRef<(e: KeyboardEvent) => void>(() => {});
  keyHandlerRef.current = (e: KeyboardEvent) => {
    const tag = (e.target as HTMLElement | null)?.tagName;
    if (tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT") return;
    if (isSettingsOpen || isMenuOpen || isCompareOpen || currentView !== "playing") return;

    if (verdictModalCell) {
      if (e.key === "e" || e.key === "E" || e.key === "c" || e.key === "C") {
        handleCallVerdict("CRIMINAL");
      } else if (e.key === "q" || e.key === "Q" || e.key === "i" || e.key === "I") {
        handleCallVerdict("INNOCENT");
      } else if (e.key === "Escape") {
        setVerdictModalCell(null);
      }
      return;
    }

    if (demo.active) {
      if (e.key === "ArrowRight" || e.key === "n" || e.key === "N") {
        if (!demo.playing && !demo.busy) void demo.tick();
      } else if (e.key === "p" || e.key === "P") {
        if (demo.playing) demo.pause();
        else demo.play();
      } else if (e.key === "Escape") {
        demo.pause();
      }
      return;
    }

    if (isHintModalOpen) {
      if (e.key === "Escape") setIsHintModalOpen(false);
      return;
    }

    if (e.key === "h" || e.key === "H") {
      handleHint();
    } else if (e.key === "Escape") {
      setActiveHintTarget(null);
      setActiveClueId(null);
      setHighlightedCoords([]);
    }
  };

  useEffect(() => {
    const onKey = (e: KeyboardEvent) => keyHandlerRef.current(e);
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, []);

  // Evidence focus: which cards are proved, which clues prove them, which cells those clues count
  const sourceCoordsOf = (clueIds: string[] | undefined) =>
    (clueIds || [])
      .map((id) => gameState.revealed_clues.find((c) => c.id === id)?.source_coord)
      .filter((c): c is string => Boolean(c));

  const focus = useMemo(() => {
    if (demo.active) {
      if (!demo.pending) return null;
      return {
        targets: demo.pending.targets.map((t) => t.coord),
        sources: sourceCoordsOf(demo.pending.clueIds),
        region: demo.pending.highlight,
      };
    }
    if (activeHintTarget?.coord) {
      return {
        targets: [activeHintTarget.coord],
        sources: sourceCoordsOf(activeHintTarget.clue_ids),
        region: activeHintTarget.highlight_cells || [],
      };
    }
    return null;
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [demo.active, demo.pending, activeHintTarget, gameState.revealed_clues]);

  const focusRoleOf = (coord: string): FocusRole | undefined => {
    if (!focus) return undefined;
    if (focus.targets.includes(coord)) return "target";
    if (focus.sources.includes(coord)) return "evidence";
    if (focus.region.includes(coord)) return "region";
    return "dim";
  };

  const hintEvidence = (activeHintTarget?.clue_ids || [])
    .map((id) => gameState.revealed_clues.find((c) => c.id === id))
    .filter((c): c is NonNullable<typeof c> => Boolean(c));

  // Floating bars sit on the half of the board away from the highlighted cards
  const focusBarAtTop = Boolean(
    focus && focus.targets.some((c) => parseInt(c.slice(1), 10) > Math.ceil((gameState.size || 3) / 2))
  );

  const handleDemoRestartPuzzle = async () => {
    if (demo.busy) return;
    sound.playClick();
    try {
      const resp = await api.restartGame();
      setGameState(resp.state);
      setTimerResetKey((k) => k + 1);
      setCellMarks({});
      setDimmedClueCoords(new Set());
      demo.rewind();
    } catch {
      showToast({ type: "error", title: "Lỗi", message: "Không thể đặt lại màn chơi." });
    }
  };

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

  // Gatekeeper: only reveal game menu after backend server responds and verifies ready
  if (!serverReady) {
    return (
      <div
        style={{
          display: "flex",
          flexDirection: "column",
          minHeight: "100vh",
          backgroundColor: "var(--color-bg)",
        }}
      >
        <ServerLoadingScreen
          status={serverStatus}
          errorMessage={apiError}
          onRetry={loadInitialData}
          onOpenSettings={() => setIsSettingsOpen(true)}
          lang={settings.language}
        />

        {/* Settings Modal (accessible from loading screen so player can adjust Server URL) */}
        <SettingsModal
          isOpen={isSettingsOpen}
          onClose={() => setIsSettingsOpen(false)}
          settings={settings}
          onUpdateSettings={(newVals) => setSettings((s) => ({ ...s, ...newVals }))}
          apiUrl={API_BASE_URL}
          sessionId={getSessionId()}
          onResetSession={handleResetSession}
        />

        <FeedbackToast toast={toast} onDismiss={() => setToast(null)} />
      </div>
    );
  }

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
          onPlay={handleStartGame}
          onOpenSettings={() => setIsSettingsOpen(true)}
          onOpenHelp={() => setIsMenuOpen(true)}
          lang={settings.language}
          playedLevels={playedLevels}
          completedLevels={completedLevels}
        />
      ) : (
        /* View 2: Active Gameplay Screen */
        <div
          className="play-view-wrapper"
          style={{
            height: "100dvh",
            maxHeight: "100dvh",
            display: "flex",
            flexDirection: "column",
            overflow: "hidden",
            backgroundColor: "var(--color-bg)",
          }}
        >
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
            isHintActive={Boolean(activeHintTarget)}
            onAutoSolve={handleAutoSolve}
            onDemo={toggleDemo}
            isDemoActive={demo.active}
            onCompare={() => {
              sound.playClick();
              runCompare(compareWaveMode);
            }}
            onRestart={handleRestart}
            isMarkMode={isMarkMode}
            onToggleMarkMode={() => setIsMarkMode(!isMarkMode)}
            onOpenSettings={() => setIsSettingsOpen(true)}
            onOpenMenu={() => setIsMenuOpen(true)}
            onBackToMenu={() => {
              if (demo.active) demo.stop();
              setActiveHintTarget(null);
              setCurrentView("menu");
            }}
            isWon={Boolean(gameState.is_won)}
            onShowVictory={() => setIsReviewingBoard(false)}
            lang={settings.language}
            isBusy={isBusy || demo.busy}
          />

          <main
            className="play-main-container"
            style={{
              flex: 1,
              minHeight: 0,
              width: "100%",
              maxWidth: "1400px",
              margin: "0 auto",
              padding: "8px 16px 12px",
              boxSizing: "border-box",
              display: "flex",
              gap: "14px",
              overflow: "hidden",
            }}
          >
            {/* Column 1: Grid Area */}
            <section
              className={`grid-column ${mobileTab === "clues" ? "mobile-hidden" : ""}`}
              style={{
                flex: 1,
                minWidth: 0,
                minHeight: 0,
                height: "100%",
                display: "flex",
                flexDirection: "column",
                alignItems: "center",
                justifyContent: "center",
                gap: "8px",
                position: "relative",
              }}
            >
              {/* Backend connection banner if server is unreachable */}
              {apiError && (
                <div
                  style={{
                    width: "100%",
                    padding: "10px 14px",
                    borderRadius: "var(--radius-control)",
                    backgroundColor: "var(--color-negative-bg)",
                    border: "2px solid var(--color-negative)",
                    color: "var(--color-ink)",
                    display: "flex",
                    alignItems: "center",
                    justifyContent: "space-between",
                    gap: "12px",
                    flexShrink: 0,
                  }}
                >
                  <div style={{ display: "flex", alignItems: "center", gap: "10px" }}>
                    <AlertCircle size={20} color="var(--color-negative)" />
                    <div>
                      <strong style={{ display: "block", fontSize: "0.88rem" }}>
                        {settings.language === "vi" ? "Không thể kết nối Backend Server" : "Backend Connection Error"}
                      </strong>
                      <span style={{ fontSize: "0.78rem", color: "var(--color-ink-muted)" }}>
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
                      gap: "4px",
                      padding: "6px 10px",
                      background: "var(--color-negative)",
                      color: "#ffffff",
                      borderRadius: "var(--radius-control)",
                      fontWeight: 700,
                      fontSize: "0.8rem",
                    }}
                  >
                    <RefreshCw size={14} />
                    {settings.language === "vi" ? "Thử lại" : "Retry"}
                  </button>
                </div>
              )}

              {/* Board Review Banner when puzzle is won and reviewing */}
              {gameState.is_won && isReviewingBoard && !isReviewBannerDismissed && (
                <div
                  style={{
                    width: "100%",
                    display: "flex",
                    alignItems: "center",
                    justifyContent: "space-between",
                    flexWrap: "wrap",
                    gap: "8px",
                    padding: "8px 14px",
                    borderRadius: "var(--radius-control)",
                    backgroundColor: "var(--color-positive-bg)",
                    border: "2px solid var(--color-positive)",
                    boxShadow: "var(--shadow-card)",
                    flexShrink: 0,
                  }}
                >
                  <div style={{ display: "flex", alignItems: "center", gap: "8px" }}>
                    <Trophy size={18} color="var(--color-positive)" />
                    <div>
                      <strong style={{ display: "block", color: "var(--color-ink)", fontSize: "0.88rem" }}>
                        {settings.language === "vi" ? "Chế độ xem lại đáp án" : "Reviewing Solved Board"}
                      </strong>
                      <span style={{ fontSize: "0.78rem", color: "var(--color-ink-muted)" }}>
                        {settings.language === "vi"
                          ? "Bấm vào bất kỳ thẻ nào để soi vùng tác động của manh mối."
                          : "Tap any character card to inspect referenced regions."}
                      </span>
                    </div>
                  </div>

                  <div style={{ display: "flex", alignItems: "center", gap: "6px" }}>
                    {hasNextLevel && (
                      <button
                        type="button"
                        onClick={handleNextLevel}
                        style={{
                          display: "flex",
                          alignItems: "center",
                          gap: "4px",
                          padding: "6px 10px",
                          background: "var(--color-positive)",
                          color: "#ffffff",
                          borderRadius: "var(--radius-control)",
                          fontWeight: 800,
                          fontSize: "0.82rem",
                          boxShadow: "0 2px 0 #15803d",
                        }}
                      >
                        <span>{settings.language === "vi" ? "Qua màn tiếp" : "Next Level"}</span>
                        <ArrowRight size={14} />
                      </button>
                    )}
                    <button
                      type="button"
                      onClick={() => setIsReviewBannerDismissed(true)}
                      aria-label={settings.language === "vi" ? "Đóng thông báo" : "Dismiss"}
                      title={settings.language === "vi" ? "Đóng thông báo" : "Dismiss"}
                      style={{
                        padding: "6px",
                        borderRadius: "50%",
                        color: "var(--color-ink-muted)",
                        display: "grid",
                        placeItems: "center",
                      }}
                    >
                      <XIcon size={16} />
                    </button>
                  </div>
                </div>
              )}

              {/* Perfectly Sized Responsive Board Grid */}
              <div
                className="board-container has-axes"
                style={{
                  width: "100%",
                  height: "100%",
                  minHeight: 0,
                  display: "flex",
                  alignItems: "center",
                  justifyContent: "center",
                }}
              >
                <div
                  ref={gridRef}
                  className="board-grid"
                  data-size={gridSize}
                  style={{
                    position: "relative",
                    ["--ev-lift" as string]: `${EV_LIFT}px`,
                    ["--ev-scale" as string]: String(EV_SCALE),
                    display: "grid",
                    gridTemplateColumns: `repeat(${gridSize}, 1fr)`,
                    gridTemplateRows: `repeat(${gridSize}, 1fr)`,
                    gap: "var(--board-gap, " + (gridSize >= 5 ? "6px" : gridSize === 4 ? "8px" : "12px") + ")",
                    width: "100%",
                    margin: "auto",
                  }}
                >
                  {gameState.cells.map((cell) => (
                    <CharacterCard
                      key={cell.coord}
                      cell={cell}
                      allCells={gameState.cells}
                      isSelected={verdictModalCell?.coord === cell.coord}
                      isHighlighted={highlightedCoords.includes(cell.coord)}
                      highlightColor={activeMentionMap[cell.coord]?.color}
                      highlightGlow={activeMentionMap[cell.coord]?.glow}
                      isRejected={rejectedCoord === cell.coord}
                      isPulsing={pulsingCoord === cell.coord}
                      isFlipping={flippingCoords.includes(cell.coord)}
                      focusRole={focusRoleOf(cell.coord)}
                      classification={demo.active ? demo.classification?.[cell.coord] : undefined}
                      markColor={cellMarks[cell.coord]}
                      isDimmedClue={dimmedClueCoords.has(cell.coord)}
                      gridSize={gridSize}
                      onClick={(e) => handleCellClick(cell, e)}
                      onLongPress={() => handleToggleDimClue(cell.coord)}
                      lang={settings.language}
                    />
                  ))}

                  {/* Row / column coordinates (A, B, C... across; 1, 2, 3... down).
                      Both grid lines are explicit: on an absolutely positioned grid child an omitted
                      end line means "the grid's padding edge", not "span 1", which shifted the labels. */}
                  {Array.from({ length: gridSize }, (_, i) => (
                    <div
                      key={`col-${i}`}
                      className="board-axis-label board-axis-label--col"
                      style={{ gridColumn: `${i + 1} / ${i + 2}`, gridRow: "1 / 2" }}
                      aria-hidden="true"
                    >
                      {String.fromCharCode(65 + i)}
                    </div>
                  ))}
                  {Array.from({ length: gridSize }, (_, i) => (
                    <div
                      key={`row-${i}`}
                      className="board-axis-label board-axis-label--row"
                      style={{ gridColumn: "1 / 2", gridRow: `${i + 1} / ${i + 2}` }}
                      aria-hidden="true"
                    >
                      {i + 1}
                    </div>
                  ))}

                  {/* Frosted layer: blurs everything except the cards of the proof */}
                  {focus && <div className="focus-scrim" aria-hidden="true" />}

                  {/* Pins and string from the proving clues (source) to the provable character (target) */}
                  {focus && (
                    <EvidenceOverlay
                      gridRef={gridRef}
                      sources={focus.sources}
                      targets={focus.targets}
                      regions={focus.region}
                      gridSize={gridSize}
                      sourceLabel={settings.language === "vi" ? "Manh mối" : "Clue"}
                      targetLabel={(coord) => {
                        const st = demo.active ? demo.pending?.targets.find((t) => t.coord === coord)?.status : undefined;
                        if (st) return `⊨ ${st === "CRIMINAL" ? "Criminal" : "Innocent"}`;
                        return settings.language === "vi" ? "Kết luận" : "Conclusion";
                      }}
                      layoutKey={`${gridSize}-${gameState.solved_count}`}
                      onTargetPinClick={
                        demo.active
                          ? () => {
                              if (!demo.playing && !demo.busy) void demo.tick();
                            }
                          : () => handleSolveHint()
                      }
                      targetPinLabel={
                        demo.active
                          ? settings.language === "vi" ? "Gửi verdict bị ép buộc" : "Submit the forced verdict"
                          : settings.language === "vi" ? "Bấm để kết luận ô này" : "Click to conclude this card"
                      }
                    />
                  )}
                </div>
              </div>

              {/* Phones: hint actions floating on the board */}
              {activeHintTarget && !demo.active && (
                <HintFocusBar
                  hint={activeHintTarget}
                  evidence={hintEvidence}
                  lang={settings.language}
                  busy={isBusy}
                  atTop={focusBarAtTop}
                  onSolve={handleSolveHint}
                  onExplain={() => setIsHintModalOpen(true)}
                  onDismiss={dismissHint}
                />
              )}

              {/* Phones: demo controls floating on the board */}
              {demo.active && (
                <div
                  className={`focus-bar only-mobile ${focusBarAtTop ? "focus-bar--top" : "focus-bar--bottom"}`}
                  data-hint-keep="true"
                >
                  <DemoControls demo={demo} lang={settings.language} onRestartPuzzle={handleDemoRestartPuzzle} compact />
                  <span className="focus-bar__text tabular">
                    {demo.stopReason
                      ? demo.stopReason
                      : demo.pending
                      ? demo.pending.targets.map((t) => `${t.coord}→${t.status === "CRIMINAL" ? "C" : "I"}`).join(" ")
                      : `#${demo.trace.length}`}
                  </span>
                  <button
                    type="button"
                    className="focus-btn focus-btn--icon"
                    onClick={toggleDemo}
                    aria-label={settings.language === "vi" ? "Thoát demo" : "Exit demo"}
                  >
                    <XIcon size={14} />
                  </button>
                </div>
              )}

              {/* Floating Clue Inspect Pill on Mobile Board */}
              {highlightedCoords.length > 0 && (
                <div
                  style={{
                    position: "absolute",
                    bottom: "10px",
                    left: "50%",
                    transform: "translateX(-50%)",
                    display: "inline-flex",
                    alignItems: "center",
                    gap: "6px",
                    padding: "6px 14px",
                    borderRadius: "var(--radius-chip)",
                    backgroundColor: "var(--color-highlight)",
                    border: "1.5px solid var(--color-highlight-border)",
                    fontSize: "0.78rem",
                    fontWeight: 800,
                    color: "var(--color-ink)",
                    boxShadow: "0 4px 14px rgba(0,0,0,0.22)",
                    cursor: "pointer",
                    zIndex: 20,
                    maxWidth: "90%",
                    overflow: "hidden",
                    textOverflow: "ellipsis",
                    whiteSpace: "nowrap",
                    animation: "fade-in 180ms ease-out",
                  }}
                  onClick={() => {
                    sound.playClick();
                    setActiveClueId(null);
                    setHighlightedCoords([]);
                    setActiveHintTarget(null);
                  }}
                  title={settings.language === "vi" ? "Chạm để tắt soi ô" : "Tap to clear inspect"}
                >
                  <Eye size={14} color="var(--color-highlight-border)" style={{ flexShrink: 0 }} />
                  <span style={{ overflow: "hidden", textOverflow: "ellipsis", whiteSpace: "nowrap" }}>
                    {activeClue?.description
                      ? renderHighlightedText(activeClue.description, getMentionedCharacters(activeClue.description, gameState.cells))
                      : settings.language === "vi"
                      ? "Đang soi manh mối (Chạm để tắt)"
                      : "Inspecting Clue (Tap to clear)"}
                  </span>
                </div>
              )}
            </section>

            {/* Column 2: Clues Dossier */}
            <aside
              className={`dossier-column ${mobileTab === "board" ? "mobile-hidden" : ""}`}
              style={{
                width: "320px",
                maxWidth: "340px",
                flexShrink: 0,
                height: "100%",
                minHeight: 0,
                display: "flex",
                flexDirection: "column",
                backgroundColor: "var(--color-surface)",
                border: "2px solid var(--color-line)",
                borderRadius: "var(--radius-panel)",
                boxShadow: "var(--shadow-card)",
                overflow: "hidden",
              }}
            >
              {demo.active ? (
                <DemoPanel
                  demo={demo}
                  gameState={gameState}
                  lang={settings.language}
                  onExit={toggleDemo}
                  onRestartPuzzle={handleDemoRestartPuzzle}
                />
              ) : (
              <>
              {activeHintTarget && (
                <HintSideCard
                  hint={activeHintTarget}
                  evidence={hintEvidence}
                  lang={settings.language}
                  busy={isBusy}
                  onSolve={handleSolveHint}
                  onExplain={() => setIsHintModalOpen(true)}
                  onDismiss={dismissHint}
                />
              )}
              <div style={{ flex: 1, minHeight: 0, overflowY: "auto" }}>
                <ClueList
                  clues={gameState.revealed_clues || []}
                  allCells={gameState.cells}
                  evidenceIds={activeHintTarget?.clue_ids}
                  activeHighlightId={activeClueId}
                  onToggleHighlight={handleToggleHighlight}
                  onSelectInspect={(id, cells) => {
                    handleToggleHighlight(id, cells);
                    setMobileTab("board");
                  }}
                  dimmedCoords={dimmedClueCoords}
                  onToggleDimCoord={handleToggleDimClue}
                  lang={settings.language}
                />
              </div>
              </>
              )}
            </aside>
          </main>

          {/* Mobile Bottom Navigation Bar */}
          <nav className="mobile-bottom-tabs" aria-label="Mobile Navigation">
            <button
              type="button"
              className={`mobile-tab-btn ${mobileTab === "board" ? "active" : ""}`}
              onClick={() => {
                sound.playClick();
                setMobileTab("board");
              }}
            >
              <Grid size={18} />
              <span>{settings.language === "vi" ? "Bàn cờ" : "Board"}</span>
              <span className="mobile-tab-badge">
                {gameState.solved_count || 0}/{gameState.total_count || 9}
              </span>
            </button>

            <button
              type="button"
              className={`mobile-tab-btn ${mobileTab === "clues" ? "active" : ""}`}
              onClick={() => {
                sound.playClick();
                setMobileTab("clues");
              }}
            >
              <FileText size={18} />
              <span>{settings.language === "vi" ? "Manh mối" : "Clues"}</span>
              {gameState.revealed_clues && gameState.revealed_clues.length > 0 && (
                <span className="mobile-tab-badge clue-badge">
                  {gameState.revealed_clues.length}
                </span>
              )}
            </button>
          </nav>
        </div>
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
        allCells={gameState.cells}
        isOpen={isHintModalOpen}
        onClose={() => setIsHintModalOpen(false)}
        lang={settings.language}
      />

      {/* Algorithm Comparison Modal */}
      <CompareModal
        isOpen={isCompareOpen}
        isLoading={compareLoading}
        runs={compareRuns}
        repeat={compareRepeat}
        onChangeRepeat={(n) => {
          setCompareRepeat(n);
          runCompare(compareWaveMode, n);
        }}
        progress={compareProgress}
        error={compareError}
        waveMode={compareWaveMode}
        onToggleWaveMode={(wave) => {
          setCompareWaveMode(wave);
          runCompare(wave);
        }}
        onRerun={() => runCompare(compareWaveMode)}
        onClose={() => {
          compareTokenRef.current += 1;
          setCompareLoading(false);
          setCompareProgress(null);
          setIsCompareOpen(false);
        }}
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
        isOpen={Boolean(gameState.is_won && currentView === "playing" && !isReviewingBoard && !demo.active)}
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
        @media (max-width: 860px) {
          .play-view-wrapper {
            height: auto !important;
            max-height: none !important;
            min-height: 100dvh !important;
            overflow-y: auto !important;
          }
          .play-main-container {
            flex-direction: column !important;
            overflow: visible !important;
            height: auto !important;
          }
          .board-grid {
            aspect-ratio: 1 / 1.15 !important; /* Thẻ dạng chữ nhật đứng trên điện thoại */
            max-height: none !important;
            max-width: 100% !important;
          }
          .dossier-column {
            width: 100% !important;
            max-width: 100% !important;
            height: 380px !important;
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
