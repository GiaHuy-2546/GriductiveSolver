import { AutoSolveResponse, GameState, HintResponse, VerdictResponse } from "./types";

const BASE_URL = import.meta.env.VITE_API_URL || "";

async function handleResponse<T>(res: Response): Promise<T> {
  if (!res.ok) {
    const errorBody = await res.json().catch(() => ({}));
    throw new Error(errorBody.detail || `Server error: ${res.statusText}`);
  }
  return res.json();
}

export const api = {
  async getLevels(): Promise<{ current_level_id: string; levels: any[] }> {
    const res = await fetch(`${BASE_URL}/api/levels`);
    return handleResponse(res);
  },

  async selectLevel(level_id: string): Promise<{ message: string; state: GameState }> {
    const res = await fetch(`${BASE_URL}/api/levels/select`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ level_id }),
    });
    return handleResponse(res);
  },

  async getGameState(): Promise<GameState> {
    const res = await fetch(`${BASE_URL}/api/state`);
    return handleResponse<GameState>(res);
  },

  async submitVerdict(target: string, status: "CRIMINAL" | "INNOCENT"): Promise<VerdictResponse> {
    const res = await fetch(`${BASE_URL}/api/verdict`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ target, status }),
    });
    return handleResponse<VerdictResponse>(res);
  },

  async getHint(): Promise<HintResponse> {
    const res = await fetch(`${BASE_URL}/api/hint`);
    return handleResponse<HintResponse>(res);
  },

  async autoSolve(): Promise<AutoSolveResponse> {
    const res = await fetch(`${BASE_URL}/api/auto-solve`, {
      method: "POST",
    });
    return handleResponse<AutoSolveResponse>(res);
  },

  async restartGame(): Promise<{ message: string; state: GameState }> {
    const res = await fetch(`${BASE_URL}/api/restart`, {
      method: "POST",
    });
    return handleResponse<{ message: string; state: GameState }>(res);
  },

  async getHighlight(coord: string): Promise<{ coord: string; highlight_cells: string[] }> {
    const res = await fetch(`${BASE_URL}/api/highlight/${encodeURIComponent(coord)}`);
    return handleResponse<{ coord: string; highlight_cells: string[] }>(res);
  },
};
