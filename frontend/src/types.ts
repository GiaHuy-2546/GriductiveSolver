export type CharacterStatus = "CRIMINAL" | "INNOCENT";

export type VerdictResultType = "ACCEPTED" | "NOT_PROVABLE" | "CONTRADICTED" | "ALREADY_SOLVED";

export interface ClueInfo {
  id: string;
  type: string;
  description: string;
  referenced_cells: string[];
}

export interface RevealedClueItem extends ClueInfo {
  source_coord: string;
  source_name: string;
}

export interface CellData {
  coord: string;
  name: string;
  profession: string;
  is_revealed: boolean;
  proved_status: CharacterStatus | null;
  avatar: string;
  clue: ClueInfo | null;
}

export interface GameState {
  session_id?: string;
  level_id?: string;
  level_name?: string;
  level_name_en?: string;
  difficulty?: string;
  size: number;
  is_won: boolean;
  cells: CellData[];
  revealed_clues: RevealedClueItem[];
  solved_count: number;
  total_count: number;
}

export interface VerdictResponse {
  result: VerdictResultType;
  message: string;
  is_accepted: boolean;
  state: GameState;
}

export type StopReason = "SOLVED" | "STUCK" | "CONTRADICTION";

export interface HintResponse {
  has_hint: boolean;
  coord?: string;
  name?: string;
  status?: CharacterStatus;
  reason?: string;
  message?: string;
  /** Minimal set of revealed clue ids that entails the hinted verdict (backend `explain`). */
  clue_ids?: string[];
  /** Cells referenced by those clues. */
  highlight_cells?: string[];
  /** Present when there is no hint: why the agent cannot continue. */
  stop_reason?: StopReason;
}

/** One entry of the Logic Agent deduction trace (backend `StepTrace.to_dict`). */
export interface TraceStep {
  step: number;
  wave: number;
  coord: string;
  conclusion: CharacterStatus;
  clues_used: { id: string; description: string }[];
  queries: { query: string; result: "SAT" | "UNSAT" }[];
  kb_clauses: number;
  new_clue: { id: string; description: string } | null;
}

export interface AutoSolveResponse {
  steps_count: number;
  steps: string[];
  is_won: boolean;
  state: GameState;
  trace?: TraceStep[];
  stop_reason?: StopReason;
}

export type Classification = "CRIMINAL" | "INNOCENT" | "UNKNOWN" | "INCONSISTENT";

export interface ClassifyResponse {
  classification: Record<string, Classification>;
  stop_reason: StopReason | null;
}

export interface AlgorithmMetrics {
  algorithm: string;
  algorithm_name: string;
  puzzle_id: string;
  puzzle_name: string;
  size: number;
  mode: "step" | "wave";
  solved: boolean;
  solved_count: number;
  total_cells: number;
  primary_vars: number;
  aux_vars: number;
  initial_clauses: number;
  final_clauses: number;
  avg_clauses: number;
  sat_calls: number;
  decisions: number;
  propagations: number;
  backtracks: number;
  total_operations: number;
  avg_ops_per_query: number;
  dpll_runtime: number;
  solver_runtime_ms: number;
  total_runtime: number;
  total_runtime_ms: number;
  peak_memory_kb: number;
  allocated_memory_kb: number;
  deduction_steps: number;
  reveal_waves: number;
  stop_reason: string;
}

export interface CompareResponse {
  session_id?: string;
  puzzle_id: string;
  puzzle_name: string;
  size: number;
  mode: "step" | "wave";
  consistent_verdicts: boolean;
  summary: {
    fastest_solver: string | null;
    lowest_memory: string | null;
    fewest_operations: string | null;
  };
  results: AlgorithmMetrics[];
}

export type Language = "vi" | "en";

export interface SettingsConfig {
  theme: "system" | "light" | "dark";
  soundEnabled: boolean;
  reducedMotion: boolean;
  language: Language;
}
