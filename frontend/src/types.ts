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

export interface HintResponse {
  has_hint: boolean;
  coord?: string;
  name?: string;
  status?: CharacterStatus;
  reason?: string;
  message?: string;
}

export interface AutoSolveResponse {
  steps_count: number;
  steps: string[];
  is_won: boolean;
  state: GameState;
}

export type Language = "vi" | "en";

export interface SettingsConfig {
  theme: "system" | "light" | "dark";
  soundEnabled: boolean;
  reducedMotion: boolean;
  language: Language;
}
