# QA checklist

Run this before telling the user the work is done. Report what you ran and what you could not run.

## Automated

- [ ] `npm run typecheck` passes with no errors.
- [ ] `npm test` passes, including engine tests with pinned dates.
- [ ] `npm run build` succeeds, and the build output has no warnings about oversized chunks that you can explain away.
- [ ] The worker is bundled (the build output contains a separate worker chunk when one is used).

## Play-through

- [ ] A full round from start to finish works with the pointer.
- [ ] The same round works with the keyboard only. Focus is always visible and never trapped.
- [ ] A rejected move shows a reason in text, not only a color or shake.
- [ ] Reload mid-round: progress restores, or starts cleanly if storage is unavailable.
- [ ] Complete the game: the result screen shows, share or copy works, and "play again" or the next step is clear.

## Visual

Take screenshots and look at them (browser tool if available).

- [ ] 360 px, 768 px and 1280 px wide, in light and dark themes.
- [ ] No horizontal page scroll, no clipped board, no overlapping text at any width.
- [ ] Loading, empty, error, win and help states all look intentional.
- [ ] The design matches `docs/design-plan.md`. If you deviated, update the plan or the code.
- [ ] Compare against the generic-default list in `design-process.md` and remove anything that crept in.

## Motion and performance

- [ ] With reduced motion enabled, play still gives clear feedback.
- [ ] With 4x CPU throttling, flips and shakes stay smooth.
- [ ] The timer does not re-render the board (check with the React profiler or a quick log).

## Accessibility

- [ ] Run an automated check (axe in devtools, or Lighthouse accessibility) and fix what it finds.
- [ ] Zoom to 200 percent: layout holds.
- [ ] Contrast spot-check on text, borders and the accent color in both themes.

## Report

State clearly which items you verified, which you skipped and why, and any known issues.
