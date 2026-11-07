import { useCallback, useEffect, useState } from "react";

/*
  Add this inline script to index.html <head> so the saved theme applies
  before first paint (avoids a flash of the wrong theme):

  <script>try{var t=localStorage.getItem("theme");if(t)document.documentElement.dataset.theme=t}catch(e){}</script>
*/

export type ThemeChoice = "system" | "light" | "dark";

const STORAGE_KEY = "theme";

function readChoice(): ThemeChoice {
  try {
    const value = localStorage.getItem(STORAGE_KEY);
    if (value === "light" || value === "dark") return value;
  } catch {
    // Storage can be unavailable (private mode, sandboxed frame). Fall through.
  }
  return "system";
}

export function useTheme() {
  const [choice, setChoice] = useState<ThemeChoice>(readChoice);

  useEffect(() => {
    const root = document.documentElement;
    if (choice === "system") {
      root.removeAttribute("data-theme");
    } else {
      root.setAttribute("data-theme", choice);
    }
    try {
      if (choice === "system") localStorage.removeItem(STORAGE_KEY);
      else localStorage.setItem(STORAGE_KEY, choice);
    } catch {
      // Ignore: the theme still applies for this session.
    }
  }, [choice]);

  const cycle = useCallback(() => {
    setChoice((current) =>
      current === "system" ? "light" : current === "light" ? "dark" : "system",
    );
  }, []);

  return { choice, setChoice, cycle };
}
