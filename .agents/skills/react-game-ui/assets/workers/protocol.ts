import type { Analysis, Move, Puzzle } from "../engine/types";

export type WorkerRequest = { id: number; puzzle: Puzzle; move: Move };

export type WorkerResponse =
  | { id: number; ok: true; result: Analysis }
  | { id: number; ok: false; message: string };
