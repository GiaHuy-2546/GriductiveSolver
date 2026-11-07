// PLACEHOLDER types. Replace with the real game's model.
// Keep this folder free of React and DOM imports so it can run in Node tests and Web Workers.

export type Puzzle = {
  id: string;
  // clues, cells, and so on
};

export type Move = {
  targetId: string;
  value: string;
};

export type Analysis =
  | { ok: true }
  | { ok: false; reason: string };
