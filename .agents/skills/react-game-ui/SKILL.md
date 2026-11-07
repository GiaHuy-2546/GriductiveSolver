---
name: react-game-ui
description: Designs and builds distinctive, polished React interfaces (Vite + TypeScript) for browser puzzle and casual games, including boards of cards, tiles or grids, clue lists, timers, result screens, light and dark themes, and game-feel animation. Use this skill whenever the user wants to make a web game, a game UI or frontend, a daily puzzle, a logic, word or quiz game, or a game site that looks good, even if they do not mention React or design. Also use it to restyle or polish an existing React game.
---

# React Game UI

Turns a game idea into a React interface that looks designed rather than generated, feels good to play on a phone, and keeps game logic separate from rendering so it can be tested and moved to a worker.

## Scope

- **Fits:** DOM-based games where the player taps, drags or types on cards, tiles, grids, boards or lists. Examples: logic and deduction puzzles, word games, match games, quizzes, daily puzzles.
- **Does not fit:** real-time canvas, WebGL or 3D games (platformers, shooters). Say so and suggest Phaser, PixiJS or three.js for the playfield. The design, accessibility and menu/HUD guidance here still applies to the surrounding UI.

## Workflow

Follow the steps in order. Most weak game UIs come from coding before deciding how the game should look, so do not skip steps 1 and 2.

1. **Pin down the brief.** Establish: what the game is and how one round is played, who plays and on what device, and whether there is a reference the user admires. Ask at most three short questions, and only for what is missing. Defaults if unanswered: mobile-first, single player, daily or endless puzzle, light and dark themes.
2. **Write the design plan.** Read `references/design-process.md` and save the plan to `docs/design-plan.md` in the project. Give the user a three-line summary and continue unless they object.
3. **Scaffold.** For a new project run `scripts/scaffold.sh --help` first, then use it. It treats the script as a black box, so do not read its source unless it fails. For an existing React project, skip scaffolding, read `package.json` and match its conventions.
4. **Build the engine first.** Read `references/react-architecture.md`. Rules, solver and puzzle generation live in plain TypeScript with tests, before any component is styled.
5. **Build the UI from tokens.** Copy `assets/styles/tokens.css` and replace every placeholder value with the design plan. Adapt the templates in `assets/` rather than pasting them unchanged.
6. **Add game feel.** Read `references/game-feel.md`. Decide which five or fewer moments get motion.
7. **Verify.** Work through `references/qa-checklist.md`. If a browser tool is available, take screenshots at phone and desktop widths in both themes and fix what you see before reporting.

## Decision tree

- New project or existing one? New: step 3. Existing: match its styling and state conventions and apply the design plan on top.
- Need several routed pages, SEO landing pages per game, or server rendering? Use Next.js. Otherwise use Vite.
- Does checking a move, generating a puzzle or solving take more than about 50 ms? Run it in a Web Worker using `assets/workers/`.
- Is the puzzle the same for everyone each day? Use the seeded daily pattern in `assets/engine/daily.ts`.
- Styling: plain CSS with the token file by default. Use Tailwind only if the project already does or the user asks, because tokens and keyframes stay easier to keep coherent.

## Rules and why they exist

- **The engine imports nothing from React or the DOM.** That keeps it testable in Node and movable into a worker.
- **Every color, space and duration comes from a token.** One place to retheme, and dark mode and reduced motion work by changing variables.
- **Animate `transform` and `opacity` only, and respect `prefers-reduced-motion`.** Other properties jank on low-end phones, and some players get sick from motion.
- **Never show state by color alone.** Pair color with an icon, shape or text, so colorblind players are not locked out.
- **Every action gets feedback within 100 ms, and a rejected move says why.** In puzzle games the feedback is the teaching.
- **Touch targets are at least 44 px and the whole game works from the keyboard.**
- **Do not clone a reference site's palette, layout, copy, name or assets.** Learn its mechanics and pacing, then design an original look. The user needs their own identity, and copying is a legal risk.
- **Wrap `localStorage` access in try/catch.** It throws in private modes and sandboxed frames.
- **Spend boldness in one place.** One memorable element, quiet everything else.
- **Write plain interface copy.** Sentence case, buttons name the action ("Check answer"), errors say what happened and what to do, with no apology.

## Reporting back

Finish with: what was built, how to run it (`npm run dev`), what you verified and what you did not, and two or three concrete next steps. Reply in the language the user writes in, but keep code, identifiers and code comments in English unless asked otherwise.

## Resources

| File | Read it when |
|---|---|
| `references/design-process.md` | Step 2, and whenever the look feels generic |
| `references/react-architecture.md` | Step 4, and when structuring state, timers, workers, persistence |
| `references/game-feel.md` | Step 6, and for any animation or feedback work |
| `references/accessibility-responsive.md` | Step 5 and 7, for layout, keyboard, contrast |
| `references/qa-checklist.md` | Step 7, before saying the work is done |
| `scripts/scaffold.sh` | Step 3, new project |
| `assets/styles/` | Step 5: `tokens.css`, `base.css` |
| `assets/hooks/` | Theme toggle, reduced motion, timer |
| `assets/components/FlipCard/` | Reveal, flip or reject-shake card pattern |
| `assets/state/gameReducer.ts` | Game state machine starting point |
| `assets/engine/` | Types placeholder and seeded daily puzzle helpers |
| `assets/workers/` | Solver in a Web Worker with request ids |
