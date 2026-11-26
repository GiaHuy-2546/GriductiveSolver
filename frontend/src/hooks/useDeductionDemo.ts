import { useCallback, useEffect, useRef, useState } from "react";
import { api } from "../api";
import { CharacterStatus, Classification, GameState, StopReason, VerdictResponse } from "../types";

/**
 * Step-by-step playback of the Logic Agent's deduction loop, driven by the real backend:
 *   1. analyse: GET /api/classify  -> entailment class of every face-down card
 *               GET /api/hint      -> (step mode) first forced card + minimal supporting clues
 *   2. reveal:  POST /api/verdict  -> the engine re-checks the verdict and flips the card
 * Each phase is one "tick", so the demo can be paused or stepped at any point and the board
 * always stays in sync with the server session (the player can continue by hand afterwards).
 */

export type DemoMode = "step" | "wave";
export type DemoPhase = "idle" | "analyzing" | "showing" | "revealing" | "done" | "error";

export interface DemoTarget {
  coord: string;
  status: CharacterStatus;
}

export interface DemoQuery {
  query: string;
  result: "SAT" | "UNSAT";
}

export interface DemoPending {
  step: number;
  wave: number;
  targets: DemoTarget[];
  /** Minimal set of revealed clues that entails the verdict (step mode only). */
  clueIds: string[];
  /** Cells referenced by those clues. */
  highlight: string[];
}

export interface DemoStepRecord {
  step: number;
  wave: number;
  coord: string;
  name: string;
  status: CharacterStatus;
  clueIds: string[];
  queries: DemoQuery[];
  newClue: { id: string; description: string } | null;
}

/** The two refutation queries the agent runs for one cell (same format as the backend trace). */
export function queriesFor(coord: string, status: CharacterStatus): DemoQuery[] {
  return [
    { query: `KB ∧ ¬C_${coord}`, result: status === "CRIMINAL" ? "UNSAT" : "SAT" },
    { query: `KB ∧ C_${coord}`, result: status === "INNOCENT" ? "UNSAT" : "SAT" },
  ];
}

export const DEMO_SPEEDS = [0.5, 1, 2, 4] as const;

interface DemoCallbacks {
  onState: (state: GameState) => void;
  onReveal: (coord: string, resp: VerdictResponse) => void;
  onFinish: (reason: StopReason) => void;
}

const sleep = (ms: number) => new Promise<void>((resolve) => window.setTimeout(resolve, ms));

export function useDeductionDemo(callbacks: DemoCallbacks) {
  const [active, setActive] = useState(false);
  const [playing, setPlaying] = useState(false);
  const [busy, setBusy] = useState(false);
  const [mode, setModeState] = useState<DemoMode>("step");
  const [speed, setSpeed] = useState<number>(1);
  const [phase, setPhase] = useState<DemoPhase>("idle");
  const [classification, setClassification] = useState<Record<string, Classification> | null>(null);
  const [pending, setPendingState] = useState<DemoPending | null>(null);
  const [trace, setTrace] = useState<DemoStepRecord[]>([]);
  const [wave, setWave] = useState(0);
  const [stopReason, setStopReason] = useState<StopReason | null>(null);
  const [error, setError] = useState<string | null>(null);

  // Refs mirror the state read inside async ticks (avoids stale closures).
  const callbacksRef = useRef(callbacks);
  callbacksRef.current = callbacks;
  const tokenRef = useRef(0);
  const busyRef = useRef(false);
  const modeRef = useRef<DemoMode>("step");
  const pendingRef = useRef<DemoPending | null>(null);
  const waveRef = useRef(0);
  const stepRef = useRef(0);

  const setPending = (p: DemoPending | null) => {
    pendingRef.current = p;
    setPendingState(p);
  };

  const resetProgress = () => {
    setPending(null);
    setClassification(null);
    setTrace([]);
    setWave(0);
    waveRef.current = 0;
    stepRef.current = 0;
    setStopReason(null);
    setError(null);
    setPhase("idle");
  };

  const finish = (reason: StopReason) => {
    setPending(null);
    setStopReason(reason);
    setPhase("done");
    setPlaying(false);
    callbacksRef.current.onFinish(reason);
  };

  const analyze = async (token: number) => {
    setPhase("analyzing");
    const cls = await api.classify();
    if (token !== tokenRef.current) return;
    setClassification(cls.classification);

    const entries = Object.entries(cls.classification);
    if (entries.length === 0) return finish("SOLVED");
    if (entries.some(([, v]) => v === "INCONSISTENT")) return finish("CONTRADICTION");
    const forced: DemoTarget[] = entries
      .filter(([, v]) => v === "CRIMINAL" || v === "INNOCENT")
      .map(([coord, v]) => ({ coord, status: v as CharacterStatus }));
    if (forced.length === 0) return finish("STUCK");

    const nextWave = waveRef.current + 1;
    if (modeRef.current === "step") {
      // The backend hint picks the first forced card in row-major order (same as the agent)
      // and explains it with a minimal set of revealed clues.
      const hint = await api.getHint();
      if (token !== tokenRef.current) return;
      if (!hint.has_hint || !hint.coord || !hint.status) return finish(hint.stop_reason ?? "STUCK");
      setPending({
        step: stepRef.current + 1,
        wave: nextWave,
        targets: [{ coord: hint.coord, status: hint.status }],
        clueIds: hint.clue_ids ?? [],
        highlight: hint.highlight_cells ?? [],
      });
    } else {
      setPending({ step: stepRef.current + 1, wave: nextWave, targets: forced, clueIds: [], highlight: [] });
    }
    setPhase("showing");
  };

  const reveal = async (token: number) => {
    const p = pendingRef.current;
    if (!p) return;
    setPhase("revealing");
    for (let i = 0; i < p.targets.length; i++) {
      const t = p.targets[i];
      const resp = await api.submitVerdict(t.coord, t.status);
      // Always apply the server state so the board never drifts from the session.
      callbacksRef.current.onState(resp.state);
      if (token !== tokenRef.current) return;
      if (!resp.is_accepted) return finish("CONTRADICTION");
      callbacksRef.current.onReveal(t.coord, resp);

      const cell = resp.state.cells.find((c) => c.coord === t.coord);
      stepRef.current += 1;
      const record: DemoStepRecord = {
        step: stepRef.current,
        wave: p.wave,
        coord: t.coord,
        name: cell?.name ?? t.coord,
        status: t.status,
        clueIds: p.clueIds,
        queries: queriesFor(t.coord, t.status),
        newClue: cell?.clue ? { id: cell.clue.id, description: cell.clue.description } : null,
      };
      setTrace((prev) => [...prev, record]);
      setClassification((prev) => {
        if (!prev) return prev;
        const next = { ...prev };
        delete next[t.coord];
        return next;
      });
      if (resp.state.is_won) {
        waveRef.current = p.wave;
        setWave(p.wave);
        return finish("SOLVED");
      }
      if (i < p.targets.length - 1) await sleep(260);
    }
    waveRef.current = p.wave;
    setWave(p.wave);
    setPending(null);
    // Old badges are stale once a new clue is public; the next analysis recomputes them.
    setClassification(null);
    setPhase("idle");
  };

  /** Runs the next phase: analyse when nothing is pending, otherwise reveal the pending verdicts. */
  const tick = useCallback(async () => {
    if (busyRef.current) return;
    busyRef.current = true;
    setBusy(true);
    const token = tokenRef.current;
    try {
      if (pendingRef.current) await reveal(token);
      else await analyze(token);
    } catch (err: unknown) {
      if (token === tokenRef.current) {
        setError(err instanceof Error ? err.message : String(err));
        setPhase("error");
        setPlaying(false);
      }
    } finally {
      busyRef.current = false;
      setBusy(false);
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  const start = useCallback(() => {
    tokenRef.current += 1;
    resetProgress();
    setPlaying(false);
    setActive(true);
    // Show the first analysis immediately; the user then plays or steps.
    window.setTimeout(() => void tick(), 0);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [tick]);

  const stop = useCallback(() => {
    tokenRef.current += 1;
    setActive(false);
    setPlaying(false);
    resetProgress();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  /** Forget progress (e.g. after the puzzle was restarted) and analyse again. */
  const rewind = useCallback(() => {
    tokenRef.current += 1;
    resetProgress();
    setPlaying(false);
    window.setTimeout(() => void tick(), 0);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [tick]);

  const setMode = useCallback(
    (m: DemoMode) => {
      if (busyRef.current || m === modeRef.current) return;
      modeRef.current = m;
      setModeState(m);
      // A pending step-mode target is not a wave (or vice versa): analyse again in the new mode.
      if (pendingRef.current) {
        setPending(null);
        void tick();
      }
    },
    // eslint-disable-next-line react-hooks/exhaustive-deps
    [tick]
  );

  // Auto-play: wait so the viewer can read the evidence, then run the next phase.
  useEffect(() => {
    if (!active || !playing || busy || phase === "done" || phase === "error") return;
    const base = pending ? 1600 : 650;
    const id = window.setTimeout(() => void tick(), base / speed);
    return () => window.clearTimeout(id);
  }, [active, playing, busy, phase, pending, speed, tick]);

  return {
    active,
    playing,
    busy,
    mode,
    speed,
    phase,
    classification,
    pending,
    trace,
    wave,
    stopReason,
    error,
    start,
    stop,
    rewind,
    tick,
    setMode,
    setSpeed,
    play: () => {
      if (phase === "done") return;
      setError(null);
      if (phase === "error") setPhase("idle");
      setPlaying(true);
    },
    pause: () => setPlaying(false),
  };
}

export type DeductionDemo = ReturnType<typeof useDeductionDemo>;
