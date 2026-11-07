# Game feel

Contents: feedback ladder · timing tokens · patterns · performance · reduced motion · sound and haptics · what to avoid · sharing results

Game feel is the response of the interface to the player's action. In a puzzle game it also carries meaning: motion shows what changed and why.

## Feedback ladder

| Level | Trigger | Budget | Example |
|---|---|---|---|
| Press | Pointer down or key press | under 100 ms | Tile dips slightly, control shows pressed state |
| State change | A move is accepted or a panel opens | 150 to 250 ms | Card flips, clue slides open |
| Outcome | Success or rejection | 300 to 500 ms | Settle bounce, shake with reason text |
| Milestone | Puzzle solved, streak extended | once, up to about 1 s | One celebratory moment, then the result screen |

Pick at most five moments for the whole game and give them real attention. Scattered effects on every element read as noise.

## Timing tokens

Use the variables from `assets/styles/tokens.css`: `--dur-press`, `--dur-state`, `--dur-result`, `--ease-out`. Never write a raw duration in a component stylesheet.

## Patterns

- **Flip reveal.** A button containing an inner element with `transform-style: preserve-3d`; rotate the inner element 180 degrees on the Y axis and hide backfaces. See `assets/components/FlipCard/`.
- **Rejection.** A short horizontal shake (two or three swings) plus visible text that says why. The text and an outline color do the work for players who disable motion. Announce the reason in an `aria-live="polite"` region.
- **Acceptance.** A small scale settle (1, 1.04, 1) or a color change on the accepted element, with a visible non-color marker such as an icon.
- **Reveal new content.** Animate a grid row from `0fr` to `1fr` (`grid-template-rows`) so height can animate without measuring. Fade new clues in from their own spot, not from the page edge.
- **Score or timer changes.** Swap the value without animation unless the change is the point. Use tabular figures so digits do not jiggle.
- **Win moment.** One sequence. Skip confetti libraries; a quick coordinated settle of the board and a heading change is often stronger and lighter.

## Performance

- Animate `transform` and `opacity` only. Avoid animating `box-shadow`, `filter: blur`, `width`, `height` or `top` on lists of items.
- Add `will-change: transform` only to elements while they animate, then remove it.
- Test with 4x CPU throttling in browser devtools. A flip that stutters there will stutter on a budget phone.
- Never run an animation loop with `setInterval`. Use CSS transitions, the Web Animations API, or `requestAnimationFrame` with cleanup.

## Reduced motion

`prefers-reduced-motion: reduce` means less movement, not less feedback.

- Token approach: set the `--dur-*` tokens to `0ms` inside the media query (already in `base.css`). Flips become instant state changes.
- Keep non-motion feedback: outline colors, icons, text messages.
- Do not remove essential information that only existed as motion.
- In JavaScript, use `useReducedMotion()` from `assets/hooks/` before starting anything that CSS cannot disable.

## Sound and haptics

- Off by default, opt-in toggle in settings, never autoplay.
- Keep clips tiny and preloaded. Always provide a visual equivalent.
- `navigator.vibrate` is not available everywhere. Feature-detect, keep it opt-in, and never rely on it.

## Avoid

- Hover lift on every card and fade-up on every section. These read as template defaults.
- Idle animations that loop forever. They distract from thinking and drain battery.
- Blocking the player: animations that must finish before the next move is accepted, unless the board genuinely is not ready.
- Celebrating failure states or using humor on errors that cost the player progress.

## Sharing results

- Offer a copyable text summary (time, grid shape using plain characters, link). Use `navigator.share` when available and fall back to the clipboard.
- Do not include spoilers in the shared text.
- Confirm the copy action with a visible message that is also announced to screen readers.
