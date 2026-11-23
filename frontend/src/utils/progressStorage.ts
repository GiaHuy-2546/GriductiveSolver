/**
 * Persistence for played and completed levels across sessions using localStorage and Cookies.
 */

const PLAYED_KEY = "griductive_played_levels";
const COMPLETED_KEY = "griductive_completed_levels";

function getCookie(name: string): string | null {
  if (typeof document === "undefined") return null;
  const match = document.cookie.match(new RegExp("(?:^|;\\s*)" + name + "=([^;]*)"));
  return match ? decodeURIComponent(match[1]) : null;
}

function setCookie(name: string, value: string, days = 365) {
  if (typeof document === "undefined") return;
  const expires = new Date(Date.now() + days * 864e5).toUTCString();
  document.cookie = `${name}=${encodeURIComponent(value)}; expires=${expires}; path=/; SameSite=Lax`;
}

function parseSet(jsonStr: string | null): Set<string> {
  if (!jsonStr) return new Set();
  try {
    const arr = JSON.parse(jsonStr);
    return new Set(Array.isArray(arr) ? arr : []);
  } catch {
    return new Set();
  }
}

/**
 * Loads the set of played level IDs from localStorage and cookies.
 */
export function loadPlayedLevels(): Set<string> {
  try {
    const local = typeof localStorage !== "undefined" ? localStorage.getItem(PLAYED_KEY) : null;
    const cookie = getCookie(PLAYED_KEY);
    const fromLocal = parseSet(local);
    const fromCookie = parseSet(cookie);
    return new Set([...fromLocal, ...fromCookie]);
  } catch {
    return new Set();
  }
}

/**
 * Saves a level ID to the played list in both localStorage and cookies.
 */
export function savePlayedLevel(levelId: string): Set<string> {
  try {
    const current = loadPlayedLevels();
    current.add(levelId);
    const serialized = JSON.stringify([...current]);
    if (typeof localStorage !== "undefined") {
      localStorage.setItem(PLAYED_KEY, serialized);
    }
    setCookie(PLAYED_KEY, serialized);
    return current;
  } catch {
    return new Set([levelId]);
  }
}

/**
 * Loads the set of completed level IDs from localStorage and cookies.
 */
export function loadCompletedLevels(): Set<string> {
  try {
    const local = typeof localStorage !== "undefined" ? localStorage.getItem(COMPLETED_KEY) : null;
    const cookie = getCookie(COMPLETED_KEY);
    const fromLocal = parseSet(local);
    const fromCookie = parseSet(cookie);
    return new Set([...fromLocal, ...fromCookie]);
  } catch {
    return new Set();
  }
}

/**
 * Saves a level ID to the completed list in both localStorage and cookies.
 * Also automatically marks the level as played.
 */
export function saveCompletedLevel(levelId: string): Set<string> {
  try {
    const current = loadCompletedLevels();
    current.add(levelId);
    const serialized = JSON.stringify([...current]);
    if (typeof localStorage !== "undefined") {
      localStorage.setItem(COMPLETED_KEY, serialized);
    }
    setCookie(COMPLETED_KEY, serialized);

    // Also ensure marked as played
    savePlayedLevel(levelId);

    return current;
  } catch {
    return new Set([levelId]);
  }
}
