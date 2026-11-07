# React architecture for game UI

Contents: structure · state · engine · timers · daily puzzles · workers · persistence · testing · performance

## Structure

```
src/
  engine/       Pure TypeScript. types.ts, rules.ts, solver.ts, daily.ts, *.test.ts
  state/        gameReducer.ts, GameProvider.tsx, persistence.ts
  components/   Board/, Card/, ClueList/, Hud/, ResultDialog/, ThemeToggle/
  hooks/        useReducedMotion.ts, useTheme.ts, useTimer.ts
  workers/      protocol.ts, solver.worker.ts, solverClient.ts, useSolver.ts
  styles/       tokens.css, base.css
  App.tsx, main.tsx
docs/design-plan.md
```

`scripts/scaffold.sh` creates this layout and copies the templates from `assets/`.

## State

- Use `useReducer` with a discriminated union of actions. Add an exhaustive `never` check in the default branch so a new action cannot be forgotten.
- Model status as a small state machine (`loading`, `playing`, `checking`, `won`). Do not use several booleans that can contradict each other.
- Store the minimum. Derive everything else (remaining clues, whether the puzzle is complete) during render instead of syncing it in effects.
- Provide state through context only when more than two levels need it. Split state and dispatch into two contexts so components that only dispatch do not re-render on state change.
- Use stable ids as keys. Never use array index for items that can reorder or be removed.

## Engine

- No imports from `react`, `react-dom` or any DOM type. Inputs and outputs are plain data.
- The engine is the single authority on whether a move is valid. The UI never re-implements a rule.
- Return reasons, not just booleans, so the UI can explain a rejection (`{ ok: false, reason: "contradicts-clues" }`).
- If the answer is secret, remember that anything bundled into the client can be read. For a hobby game this is fine. For a competitive or daily game, serve each day's puzzle from a static JSON file or an endpoint instead of generating and solving in the bundle.

## Timers

- Compute elapsed time from `performance.now()` differences, not by counting ticks, so background tabs do not drift.
- Keep the ticking value inside its own small component. Putting it in global state re-renders the whole board four times a second.
- Clean up intervals in the effect cleanup. React StrictMode runs effects twice in development, which exposes missing cleanup.
- `assets/hooks/useTimer.ts` follows these rules.

## Daily puzzles

- Derive a date key (`YYYY-MM-DD`) in one fixed time zone so every player gets the same puzzle at the same moment. `assets/engine/daily.ts` does this with `Intl.DateTimeFormat`.
- Seed a small PRNG (mulberry32) from the game id plus date key. Same input always gives the same puzzle, and tests can pin a date.
- Do not use `Math.random()` for anything that must be reproducible.

## Workers

Use a Web Worker when checking a move, solving or generating can block the main thread for more than about 50 ms. Exhaustive search is the typical case.

- Message protocol: every request has a numeric `id`, every response echoes it. The client keeps a map of pending promises.
- Ignore responses whose id is no longer pending, which makes stale results harmless.
- Terminate the worker and reject pending promises on unmount.
- Vite bundles it from `new Worker(new URL("./solver.worker.ts", import.meta.url), { type: "module" })`.
- Show a visible "checking" state while waiting. The board must stay interactive.

## Persistence

- Wrap every `localStorage` call in try/catch and render correctly when it returns nothing.
- Namespace keys and include a schema version (`mygame:v1:progress`). On a version mismatch, discard instead of crashing.
- Save after each accepted move, not on every keystroke or tick.
- Do not store anything the player would be upset to lose without saying where it lives.

## Testing

- Vitest on the engine: rules, solver, and daily generation. Pin the date in tests.
- Assert invariants of generated puzzles (for example, exactly one solution) over many seeds, not only a few hand-picked ones.
- Component tests only for the high-value interactions: submit a move, rejection shows its reason, win state appears.

## Performance

- `React.memo` the card or tile component and pass stable props (`useCallback` for handlers that go into memoized children).
- Do not create objects or arrow functions inline in a list of hundreds of items without checking the profiler first.
- Self-host fonts and use `font-display: swap` (Fontsource does) to avoid invisible text.
