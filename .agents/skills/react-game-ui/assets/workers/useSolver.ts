import { useEffect, useState } from "react";
import { createSolverClient, type SolverClient } from "./solverClient";

/** Returns a solver client after mount, or null before. Safe under React StrictMode. */
export function useSolver(): SolverClient | null {
  const [client, setClient] = useState<SolverClient | null>(null);

  useEffect(() => {
    const created = createSolverClient();
    setClient(created);
    return () => {
      created.dispose();
      setClient(null);
    };
  }, []);

  return client;
}
