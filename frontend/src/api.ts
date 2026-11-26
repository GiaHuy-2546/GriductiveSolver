import { AutoSolveResponse, ClassifyResponse, CompareResponse, GameState, HintResponse, VerdictResponse } from "./types";

export const API_BASE_URL = import.meta.env.VITE_API_URL || "";
const BASE_URL = API_BASE_URL;
const SESSION_KEY = "griductive_session_id";

/**
 * Returns the current player's private session ID.
 * Generates and stores a unique UUID if not already present in localStorage.
 */
export function getSessionId(): string {
  try {
    let sid = localStorage.getItem(SESSION_KEY);
    if (!sid) {
      sid = typeof crypto !== "undefined" && crypto.randomUUID
        ? `sess_${crypto.randomUUID().replace(/-/g, "").substring(0, 12)}`
        : `sess_${Date.now().toString(36)}_${Math.random().toString(36).substring(2, 8)}`;
      localStorage.setItem(SESSION_KEY, sid);
    }
    return sid;
  } catch {
    return "sess_default";
  }
}

/**
 * Resets the session ID to start a completely brand new private session.
 */
export function resetSessionId(): string {
  try {
    const newSid = typeof crypto !== "undefined" && crypto.randomUUID
      ? `sess_${crypto.randomUUID().replace(/-/g, "").substring(0, 12)}`
      : `sess_${Date.now().toString(36)}_${Math.random().toString(36).substring(2, 8)}`;
    localStorage.setItem(SESSION_KEY, newSid);
    return newSid;
  } catch {
    return "sess_default";
  }
}

function getHeaders(customHeaders: HeadersInit = {}): HeadersInit {
  return {
    "Content-Type": "application/json",
    "X-Session-ID": getSessionId(),
    ...customHeaders,
  };
}

async function handleResponse<T>(res: Response): Promise<T> {
  const sid = res.headers.get("X-Session-ID");
  if (sid) {
    try {
      localStorage.setItem(SESSION_KEY, sid);
    } catch {}
  }

  if (!res.ok) {
    const errorBody = await res.json().catch(() => ({}));
    throw new Error(errorBody.detail || `Server error: ${res.statusText}`);
  }
  return res.json();
}

export const api = {
  async checkHealth(): Promise<{ status: string; time?: number; message?: string }> {
    const controller = new AbortController();
    const timeoutId = setTimeout(() => controller.abort(), 8000);
    try {
      const res = await fetch(`${BASE_URL}/api/health`, {
        headers: getHeaders(),
        signal: controller.signal,
      });
      clearTimeout(timeoutId);
      return handleResponse(res);
    } catch (err) {
      clearTimeout(timeoutId);
      throw err;
    }
  },

  async getLevels(): Promise<{ current_level_id: string; levels: any[]; session_id?: string }> {
    const res = await fetch(`${BASE_URL}/api/levels`, {
      headers: getHeaders(),
    });
    return handleResponse(res);
  },

  async selectLevel(level_id: string): Promise<{ message: string; state: GameState; session_id?: string }> {
    const res = await fetch(`${BASE_URL}/api/levels/select`, {
      method: "POST",
      headers: getHeaders(),
      body: JSON.stringify({ level_id }),
    });
    return handleResponse(res);
  },

  async getGameState(): Promise<GameState> {
    const res = await fetch(`${BASE_URL}/api/state`, {
      headers: getHeaders(),
    });
    return handleResponse<GameState>(res);
  },

  async submitVerdict(target: string, status: "CRIMINAL" | "INNOCENT"): Promise<VerdictResponse> {
    const res = await fetch(`${BASE_URL}/api/verdict`, {
      method: "POST",
      headers: getHeaders(),
      body: JSON.stringify({ target, status }),
    });
    return handleResponse<VerdictResponse>(res);
  },

  async getHint(): Promise<HintResponse> {
    const res = await fetch(`${BASE_URL}/api/hint`, {
      headers: getHeaders(),
    });
    return handleResponse<HintResponse>(res);
  },

  async autoSolve(): Promise<AutoSolveResponse> {
    const res = await fetch(`${BASE_URL}/api/auto-solve`, {
      method: "POST",
      headers: getHeaders(),
    });
    return handleResponse<AutoSolveResponse>(res);
  },

  /** Read-only: classifies every face-down cell from public knowledge (CRIMINAL / INNOCENT / UNKNOWN). */
  async classify(): Promise<ClassifyResponse> {
    const res = await fetch(`${BASE_URL}/api/classify`, {
      headers: getHeaders(),
    });
    return handleResponse<ClassifyResponse>(res);
  },

  async compareAlgorithms(waveMode = false): Promise<CompareResponse> {
    const res = await fetch(`${BASE_URL}/api/compare?wave_mode=${waveMode}`, {
      headers: getHeaders(),
    });
    return handleResponse<CompareResponse>(res);
  },

  async restartGame(): Promise<{ message: string; state: GameState }> {
    const res = await fetch(`${BASE_URL}/api/restart`, {
      method: "POST",
      headers: getHeaders(),
    });
    return handleResponse<{ message: string; state: GameState }>(res);
  },

  async getHighlight(coord: string): Promise<{ coord: string; highlight_cells: string[] }> {
    const res = await fetch(`${BASE_URL}/api/highlight/${encodeURIComponent(coord)}`, {
      headers: getHeaders(),
    });
    return handleResponse<{ coord: string; highlight_cells: string[] }>(res);
  },

  async createNewSession(level_id = "level_1_3x3"): Promise<{ session_id: string; state: GameState }> {
    const res = await fetch(`${BASE_URL}/api/session/new?level_id=${encodeURIComponent(level_id)}`, {
      method: "POST",
      headers: getHeaders(),
    });
    return handleResponse(res);
  },
};
