# Design plan: Griductive (Phá Án Lưới Logic)

## Brief
- **Game in one sentence:** A tactile detective grid-deduction mystery game where every correct verdict reveals a new clue with zero guesswork.
- **Player and context:** Casual logic puzzle enthusiasts, students and pair programmers; played on mobile web (one thumb) and desktop browsers in 3–8 minute sessions.
- **Core loop:** Inspect active clues, select an unsolved suspect card, call them CRIMINAL or INNOCENT to trigger a physical 3D card flip and unlock chained clues.
- **Tone:** Tactile, Inquisitive, Cheerful. (Detective caseboard meets crisp modern physical card game).
- **Constraints:** Responsive (360px to 1440px), bilingual (Vietnamese/English), high-contrast light and dark themes, keyboard navigable, reduced-motion compliant.

## Color (both themes)
Palette inspired by detective dossiers and forensic stationery: crisp evidence stock, deep fountain-pen ink, confident case-file royal blue, and authoritative stamps.

### Light Theme (Primary)
- `--bg`: `#f6f8fb` (Crisp case file paper background)
- `--surface`: `#ffffff` (Card front and panel face)
- `--surface-raised`: `#edf2f7` (Button base and tile border)
- `--border`: `#cbd5e1` (Definite crisp boundary lines)
- `--ink`: `#0f172a` (Deep navy fountain ink, 16.2:1 contrast against surface)
- `--ink-muted`: `#475569` (Subtle secondary labels, 5.8:1 contrast against surface)
- `--accent`: `#1d4ed8` (Detective royal blue, 5.2:1 against surface)
- `--accent-hover`: `#1e40af`
- `--positive`: `#15803d` (Verified innocent emerald stamp, 4.9:1 against surface)
- `--positive-bg`: `#f0fdf4`
- `--negative`: `#b91c1c` (Confirmed criminal crimson stamp, 5.1:1 against surface)
- `--negative-bg`: `#fef2f2`
- `--highlight`: `#fef08a` (Clue spotlight yellow tint)

### Dark Theme (Secondary)
- `--bg`: `#0b1120` (Midnight investigator desk)
- `--surface`: `#151e32` (Deep navy card surface)
- `--surface-raised`: `#1f2d4a` (Card base and control face)
- `--border`: `#2e4066`
- `--ink`: `#f8fafc` (Clear white text, 14.5:1 against surface)
- `--ink-muted`: `#94a3b8` (Slate secondary text, 5.4:1 against surface)
- `--accent`: `#3b82f6` (Electric detective blue, 4.8:1 against surface)
- `--positive`: `#22c55e` (Luminous green)
- `--positive-bg`: `#052e16`
- `--negative`: `#ef4444` (Vivid red)
- `--negative-bg`: `#450a0a`
- `--highlight`: `#713f12` (Subtle dark-amber spotlight)

## Type
- **Headline & Character Names:** `Plus Jakarta Sans`, 700 / 800 weight. Friendly geometric personality, clean detective feel.
- **Body & Clues:** `Plus Jakarta Sans`, 400 / 500 / 600 weight. Line length kept under 60 characters for effortless scanning.
- **Timer & Metrics:** `ui-monospace`, `SFMono-Regular`, monospace with `font-variant-numeric: tabular-nums` to eliminate jitter.

## Shape
- `--r-card: 16px`: For character cards and modal dialogs, paired with a solid 2px outline and a tactile 4px bottom shadow (`box-shadow: 0 4px 0 var(--border)`).
- `--r-control: 8px`: For action buttons and input controls, with a 2px bottom click-depth.
- `--r-chip: 999px`: For status pills and coordinate badges (e.g., `[A1]`, `CRIMINAL`).

## Layout

### Mobile Wireframe (360px - 480px, One-thumb play)
```text
+------------------------------------+
| [Logo: Griductive] [Timer] [⚙️][☀️] |
+------------------------------------+
|  [A1 Alice]   [B1 Bob]   [C1 Clara] |
|  [A2 David]   [B2 Emma]  [C2 Frank] | (Hero 3x3 Grid, 55% viewport)
|  [A3 Grace]   [B3 Henry] [C3 Iris]  |
+------------------------------------+
| Selected: [B1] Bob (Cook)          |
| [🚨 CRIMINAL]      [🛡️ INNOCENT]   | (Thumb zone actions)
+------------------------------------+
| Active Clues: [1/6 Solved] [Hint💡] | (Accordion / Clue drawer)
+------------------------------------+
```

### Desktop Wireframe (768px - 1280px+)
```text
+----------------------------------------------------------------+
|  GRIDUCTIVE   •   Timer: 01:42   •   [💡 Hint] [Auto] [⚙️ Settings] |
+-----------------------------------+----------------------------+
|             THE GRID              |       REVEALED DOSSIER     |
|   +---------+---------+---------+ | [Clue A1] Alice (Guard)    |
|   | A1 Alice| B1 Bob  | C1 Clara| | "Exactly 1 person in Row 1 |
|   +---------+---------+---------+ |  is a Criminal."           |
|   | A2 David| B2 Emma | C2 Frank| | [Highlight referenced cells|
|   +---------+---------+---------+ |                            |
|   | A3 Grace| B3 Henry| C3 Iris | | Current Call:              |
|   +---------+---------+---------+ | [B1] Bob (Cook)            |
|                                   | [🚨 CRIMINAL] [🛡️ INNOCENT]|
+-----------------------------------+----------------------------+
```

## Motion (The Five Budgeted Moments)
1. **Card Press (Tier 1):** `100ms`, dips by 2px, shadow shrinks from 4px to 1px.
2. **Dossier 3D Flip (Tier 2):** `240ms` `ease-out`, 3D rotateY from 0 to 180 degrees when a verdict is provably ACCEPTED.
3. **Rejection Shake (Tier 2):** `320ms`, 3-phase horizontal oscillation (`±4px`) with a red outline and an explicit reason banner explaining why guessing is rejected.
4. **Clue Highlight Pulse (Tier 2):** `200ms`, selected clue draws an animated amber highlight outline around counted cells.
5. **Solved Finale (Tier 3):** `650ms`, synchronized card settle wave, stamp imprint "CASE SOLVED", followed by result modal with shareable spoiler-free text.

## Memorable Element
**The Dossier Stamp & Flip:**
Suspect cards feel like physical tactile files. When a call is correct, the card flips smoothly in 3D, stamps an embossed ink seal (`CRIMINAL` in crimson or `INNOCENT` in emerald), and unfurls its handwritten confession clue beneath the character's portrait.

## Voice
- **Primary action:** `"Xác nhận phán đoán"` / `"Confirm verdict"`
- **Rejection notice:** `"Chưa đủ căn cứ chứng minh. Đừng đoán mò!"` / `"Not logically provable yet. Never guess!"`
- **Contradiction notice:** `"Mâu thuẫn logic! Bằng chứng buộc người này phải ngược lại."` / `"Contradiction! Current evidence proves the opposite."`
- **Victory moment:** `"Vụ án hoàn tất với 0 lần đoán mò!"` / `"Case solved with zero guesswork!"`
