import type { Move, Puzzle } from "../engine/types";

export type Status = "loading" | "playing" | "checking" | "won";

export type Feedback =
  | { kind: "accepted"; targetId: string }
  | { kind: "rejected"; targetId: string; reason: string };

export type GameState = {
  status: Status;
  puzzle: Puzzle | null;
  accepted: Move[];
  feedback: Feedback | null;
};

export type Action =
  | { type: "puzzle-loaded"; puzzle: Puzzle }
  | { type: "move-submitted" }
  | { type: "move-accepted"; move: Move; solved: boolean }
  | { type: "move-rejected"; move: Move; reason: string }
  | { type: "feedback-cleared" }
  | { type: "restart" };

export const initialState: GameState = {
  status: "loading",
  puzzle: null,
  accepted: [],
  feedback: null,
};

export function gameReducer(state: GameState, action: Action): GameState {
  switch (action.type) {
    case "puzzle-loaded":
      return { ...initialState, status: "playing", puzzle: action.puzzle };
    case "move-submitted":
      return state.status === "playing" ? { ...state, status: "checking", feedback: null } : state;
    case "move-accepted":
      return {
        ...state,
        status: action.solved ? "won" : "playing",
        accepted: [...state.accepted, action.move],
        feedback: { kind: "accepted", targetId: action.move.targetId },
      };
    case "move-rejected":
      return {
        ...state,
        status: "playing",
        feedback: { kind: "rejected", targetId: action.move.targetId, reason: action.reason },
      };
    case "feedback-cleared":
      return { ...state, feedback: null };
    case "restart":
      return state.puzzle ? { ...initialState, status: "playing", puzzle: state.puzzle } : initialState;
    default: {
      const unreachable: never = action;
      return unreachable;
    }
  }
}
