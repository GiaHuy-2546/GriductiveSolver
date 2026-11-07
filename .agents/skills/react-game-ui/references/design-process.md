# Design process for game UI

Contents: brief card · subject research · design plan template · generic-default review · game layout rules · using reference sites

## 1. Brief card

Fill this in before choosing any color or font.

- **Game in one sentence.**
- **Player and context.** Who, on what device, for how long per session.
- **Core loop.** The one action the player repeats (tap a card, place a tile, type a letter). This is the interaction the UI must make satisfying.
- **Tone.** Three adjectives taken from the subject matter, not from "modern, clean, sleek".
- **Constraints.** Brand colors, language, offline, ads, accessibility needs.

## 2. Mine the subject for a visual language

Distinctive looks come from the game's world, not from a style trend. Ask what physical objects, materials and vocabulary belong to it, pick one source and commit.

| Subject | Possible source | What it suggests |
|---|---|---|
| Detective deduction | Case files, evidence tags, interview transcripts | Paper stock, stamped labels, string and pins, typewriter or ledger type |
| Word game | Letterpress, type specimens, signage | Big expressive letterforms, ink and paper contrast |
| Number or math game | Ledgers, slide rules, graph paper | Grid lines as structure, tabular figures |
| Memory or match game | Board games, tile sets, playing cards | Thick tiles, physical shadows, tactile flips |
| Trivia | Quiz shows, scoreboards, flash cards | Big type, bold panels, pace |

These are examples of the method, not a menu. Find the source specific to this game.

## 3. Design plan template

Save as `docs/design-plan.md`. Keep it to one page.

```
# Design plan: <game name>

## Brief
<five lines from the brief card>

## Color (both themes)
Name each with a hex value. 4 to 6 base colors, plus positive and negative.
bg / surface / ink / ink-muted / accent / positive / negative
Check: ink on bg and ink on surface at 4.5:1 or better; accent text at 4.5:1.

## Type
Families and roles (one or two families; if two, clearly different).
Scale: base size, ratio, weights. Line length under 70 characters.
Source: self-host with Fontsource (npm: @fontsource/<family> or @fontsource-variable/<family>), with a real fallback stack.

## Shape
Radii (at least two, each with a meaning, e.g. tile vs control), border treatment, elevation approach.

## Layout
ASCII wireframe, mobile first, then desktop. State the alignment (left, centered).

## Motion
At most five moments, each with duration (see references/game-feel.md).

## Memorable element
The one thing a player will remember. Everything else supports it.

## Voice
Three sample strings: a primary button, an error, an empty or loading state.
```

## 4. Review the plan against generic defaults

Ask: "If another agent got this same brief, would it plausibly produce this?" Check the plan against the looks that appear regardless of subject:

- Warm cream background, high-contrast serif headline, terracotta or clay accent.
- Near-black background with one acid-green or vermilion accent.
- Purple-to-blue gradients, or gradient washes behind cards.
- Every element as an identical rounded card with the same soft grey shadow.
- A small all-caps, letter-spaced label above every heading.
- Arrows appended to button text, middle-dot meta strings, monospace for every small label.
- Inter, Roboto or system fonts used everywhere by default.
- Emoji used as icons.

Any of these is fine when the brief asks for it or the subject earns it. When one appears only because it was the easy choice, change it and note in the plan what changed and why. The user's own words always win over this list.

## 5. Game layout rules

- **The board is the hero.** On a phone it should take most of the screen. Keep chrome to title, timer, and a menu for help, settings and theme.
- **Primary controls sit in the thumb zone**, near the bottom on phones.
- **Keep instructions next to what they describe.** Clues beside the board, not on another screen.
- **Design the result screen.** It is what players screenshot and share. Include time or score, a streak if relevant, and one clear next action.
- **Teach with a tiny real board** instead of a wall of text.
- **Loading state matches the board's shape** (skeleton of the grid), so layout does not jump.
- **Empty, error and win states are designed**, not default browser alerts.

## 6. Using reference sites

When the user points at an existing game:

1. Fetch and read it. Note the mechanics, the pacing, what feedback each action gets, and how rules are taught.
2. Do not reuse its name, copy, artwork, palette, or layout. Do not mimic its brand voice.
3. Write down what to keep (mechanics a player expects) and what must differ (everything visual and verbal), then design from the brief card instead of from the reference's screenshot.
