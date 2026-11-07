# UI design brief

Place this file at `docs/design-brief.md` in the project. Agent: read it before designing anything, together with the `react-game-ui` skill. Where this brief and the skill's defaults disagree, this brief wins.

## The game

- **What it is:** A tactile deductive logic grid puzzle where players reveal the secret roles (Criminal or Innocent) of 9 characters purely through propositional deduction without guessing.
- **Core action:** Tap an unsolved character card, inspect active clues, and call them CRIMINAL or INNOCENT to flip the card and reveal new chained clues.
- **Players and device:** Casual logic puzzle fans and AI students, desktop and mobile web browsers, 3 to 10 minute sessions.
- **Language of the interface:** Vietnamese & English (with instant bilingual toggle in Settings).
- **Name:** Griductive (Phá Án Lưới Logic).

## The feeling

The game should feel **bright, cheerful and tactile**, like something you want to pick up. A player should smile at the first screen and feel rewarded by every correct move.

Bright does not mean pastel mush or a rainbow. It means:

- A light theme as the primary design, with high luminance and clear contrast. Dark theme is secondary but still good looking.
- One dominant hue family and one contrasting accent, chosen from the game's subject matter, plus positive and negative colors for feedback. Saturated enough to feel alive, controlled enough to read.
- Joy carried by shape, color and the rhythm of motion, not by decoration piled on top.

## Effects: rich, not overboard

Players should feel plenty of polish, but each effect must answer an action or mark a moment. Use these three tiers and stay inside the budget.

**Tier 1, every interaction (small, fast)**
- Press: the element dips and its shadow collapses, like a physical button (90 to 180 ms).
- Hover lift only on devices that really hover (`@media (hover: hover)`), and only on controls and tiles, never on text blocks.
- Clear focus ring that matches the design.

**Tier 2, per game event (the main craft)**
- Accepted move: a quick scale settle plus a color flood that expands from the touched element (`clip-path` circle or a scaled pseudo-element), with a visible icon so it is not color alone.
- Rejected move: a short shake, an outline, and a text line explaining why.
- Reveal: flip or slide for new clues or cards, staggered by 30 to 50 ms, total under 600 ms.

**Tier 3, rare moments (once per session at most)**
- Puzzle solved: one designed sequence. Example: the board ripples outward in a wave, then a short burst of 15 to 25 particles shaped like the game's own motif (drawn as simple original SVG), animated with the Web Animations API and removed afterward. Then the result screen settles in.
- Streak or personal best: a single highlighted element, not a second celebration.

**Budget**
- At most five named moments in the whole game, written in `docs/design-plan.md`.
- At most one ambient animation on any screen, and none on the board while the player is thinking. It pauses when the tab is hidden and when reduced motion is on.
- Animate `transform` and `opacity` only. Everything runs smoothly at 4x CPU throttling.
- Reduced motion keeps the feedback (outline, icon, text) and removes the movement.

If an effect cannot be justified in one sentence ("this shows the move was accepted"), delete it.

## What counts as AI slop here (do not ship any of these)

**Look**
- Purple-to-blue or rainbow gradients, gradient text, gradient washes behind everything.
- Glassmorphism, glowing drop shadows, neon on black.
- Warm cream background with a serif headline and a terracotta accent, used by default.
- Every element as the same rounded card with the same soft grey shadow.
- One border radius for everything. Use at least two radii with different jobs.
- Small all-caps letter-spaced labels above every heading.
- Emoji used as icons or as decoration. Use drawn SVG icons or custom shapes.
- Default font stacks (Inter, Roboto, system-ui everywhere) and the usual "friendly" picks used without thought.
- Decorative blobs, floating orbs, noise overlays that carry no meaning.

**Motion**
- Fade-up entrance on every section, hover lift on every card, bouncing idle elements.
- Confetti on every correct answer.
- Animations that block the next move.
- Scroll effects on a game screen.

**Words**
- Hype and filler: "Unlock", "Elevate", "Seamless", "Level up your mind", "Welcome back, champion!".
- Fake stats, fake testimonials, lorem ipsum, placeholder names like "John Doe".
- Errors that apologize or are vague. Say what happened and what to do.

**Structure**
- A marketing landing page in front of a game. The game board is the first thing on screen.
- Numbered markers (01, 02, 03) on content that is not a sequence.

## What good looks like

- **Original identity.** The look comes from the game's own subject: its objects, materials and vocabulary. Draw three to five simple SVG motifs (shapes, patterns, a mark) specific to this game and reuse them in the board, buttons and result screen.
- **Typography with a point of view.** One or two families, clearly different if two. Choose faces that feel cheerful and have character at display sizes, evaluate at least three candidates on the real headline and board labels, and pick the one that fits the subject. Self-host with Fontsource. Tabular figures for timer and score.
- **Tactile board.** Tiles and cards have weight: a visible edge or base, a shadow that responds to press, enough size to tap comfortably.
- **One memorable element.** Name it in the plan. Everything else stays quieter so it can shine.
- **Copy in the player's voice.** Short, warm, specific, sentence case. Buttons name the action ("Check answer"). Success messages say what changed. Humor is allowed in small doses, never on errors that cost progress.
- **Designed result screen.** Time or score, a share action that gives a spoiler-free text, and one clear next step.

## Process the agent must follow

1. Read this brief and the skill. Write `docs/design-plan.md` using `references/design-process.md`: color for both themes (named hex values with contrast checked), type, shapes, wireframes for phone and desktop, the five motion moments, the memorable element, three sample strings.
2. Review the plan against the slop list above. If any part looks like what you would produce for any similar game, change it and note what you changed.
3. Build the engine, then the UI from `tokens.css`. No raw colors, spacing or durations in components.
4. Take screenshots at 360, 768 and 1280 px wide, light and dark. Look at them critically, then remove one decoration (the Chanel pass) and fix what looks off.
5. Run `references/qa-checklist.md`.
6. Report: what you built, a list of every animation with the one-line reason it exists, what you verified, what you did not, and next steps.

## Definition of done

- A stranger would not mistake it for a template or for any other game.
- The first screen is the game, and it looks cheerful in under two seconds.
- Every effect has a reason, and the five-moment budget is respected.
- Plays well with one thumb on a 360 px phone and with a keyboard.
- Reduced motion, dark theme, and contrast checks pass.
- No item on the slop list is present.
