import type { Analysis, Move, Puzzle } from "../engine/types";
import type { WorkerRequest, WorkerResponse } from "./protocol";

type Pending = {
  resolve: (analysis: Analysis) => void;
  reject: (error: Error) => void;
};

/** Promise-based wrapper. Each request carries an id; responses without a pending id are ignored. */
export function createSolverClient() {
  const worker = new Worker(new URL("./solver.worker.ts", import.meta.url), { type: "module" });
  const pending = new Map<number, Pending>();
  let nextId = 1;

  worker.addEventListener("message", (event: MessageEvent<WorkerResponse>) => {
    const response = event.data;
    const entry = pending.get(response.id);
    if (!entry) return; // stale or disposed
    pending.delete(response.id);
    if (response.ok) entry.resolve(response.result);
    else entry.reject(new Error(response.message));
  });

  return {
    analyze(puzzle: Puzzle, move: Move): Promise<Analysis> {
      const id = nextId++;
      return new Promise<Analysis>((resolve, reject) => {
        pending.set(id, { resolve, reject });
        const request: WorkerRequest = { id, puzzle, move };
        worker.postMessage(request);
      });
    },
    dispose() {
      worker.terminate();
      for (const entry of pending.values()) entry.reject(new Error("Solver disposed"));
      pending.clear();
    },
  };
}

export type SolverClient = ReturnType<typeof createSolverClient>;
