# Accessibility and responsive layout

Contents: input · semantics · color and contrast · motion · layout and devices · text

## Input

- Every interaction works with the keyboard alone. Cards and tiles are real `<button>` elements (or `role="gridcell"` inside a proper grid with arrow-key movement), not clickable `<div>`s.
- For grids with many cells, use a roving tabindex: one tab stop for the grid, arrow keys move inside it, Enter or Space acts.
- Touch targets are at least 44 by 44 CSS pixels with spacing between them. Use `--tap` from the tokens.
- Do not rely on hover for anything essential. Hover is an enhancement.
- Prevent accidental double-tap zoom on the board with `touch-action: manipulation`, not by disabling pinch zoom for the whole page.

## Semantics

- Give each interactive element an accessible name that includes its state, for example `aria-label="Mia, marked innocent"`.
- Use `aria-pressed` for toggles, `aria-expanded` for disclosures, `aria-busy` while the solver is checking.
- One `aria-live="polite"` status region for move results and rejection reasons. Update its text; do not recreate the element.
- Dialogs (help, results) trap focus, close on Escape, and return focus to the control that opened them. The native `<dialog>` element handles most of this.
- Headings reflect structure: one `h1` for the game name, `h2` for panels such as clues and results.

## Color and contrast

- Body text and essential UI text: at least 4.5:1 against its background. Large text and UI component borders: at least 3:1.
- Check both themes. Dark mode is a separate palette, not an inversion.
- State is never color alone: add an icon, label, pattern or position change.
- Visible focus ring on every interactive element via `:focus-visible`, at least 3:1 against neighbors. Do not remove outlines without replacement.

## Motion

- Respect `prefers-reduced-motion` (see `game-feel.md`).
- No flashing content more than three times per second.

## Layout and devices

- Design at 360 px wide first, then scale up. Test at 360, 768 and 1280.
- Use `100dvh` rather than `100vh` for full-height layouts so mobile browser bars do not clip content.
- Add `viewport-fit=cover` to the viewport meta tag and pad with `env(safe-area-inset-*)` for notched devices (done in `base.css`).
- Size boards with `min()` and `clamp()` against the viewport, and keep cells square with `aspect-ratio`.
- Wide content (tables, long clue lists) scrolls inside its own container. The page itself never scrolls sideways.
- Support both orientations on phones, and degrade gracefully on very short viewports.

## Text

- Line length under 70 characters for body text, shorter for clues.
- Use `rem` for type so browser font-size settings are respected. The layout must survive 200 percent zoom.
- Set `lang` on the `html` element, and on any element whose language differs.
- Use tabular figures (`font-variant-numeric: tabular-nums`) for timers and scores.
