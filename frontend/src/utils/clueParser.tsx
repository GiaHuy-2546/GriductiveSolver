import React from "react";

export interface MentionStyle {
  color: string;      // Main color for card border and glow
  textColor: string;  // Text color for the name
  bg: string;         // Light background tint for badge in text
  border: string;     // Border color for the text badge
  glow: string;       // Box shadow for card border glow
}

export const MENTION_PALETTE: MentionStyle[] = [
  {
    // Person 1: Vibrant Royal Blue
    color: "#2563eb",
    textColor: "#1d4ed8",
    bg: "rgba(37, 99, 235, 0.12)",
    border: "rgba(37, 99, 235, 0.35)",
    glow: "0 0 0 3.5px #2563eb, 0 0 14px rgba(37, 99, 235, 0.5)",
  },
  {
    // Person 2: Vibrant Purple
    color: "#9333ea",
    textColor: "#7e22ce",
    bg: "rgba(147, 51, 234, 0.12)",
    border: "rgba(147, 51, 234, 0.35)",
    glow: "0 0 0 3.5px #9333ea, 0 0 14px rgba(147, 51, 234, 0.5)",
  },
  {
    // Person 3 (if ever needed): Vibrant Cyan
    color: "#0891b2",
    textColor: "#0e7490",
    bg: "rgba(8, 145, 178, 0.12)",
    border: "rgba(8, 145, 178, 0.35)",
    glow: "0 0 0 3.5px #0891b2, 0 0 14px rgba(8, 145, 178, 0.5)",
  },
];

export interface MentionedCharacter {
  name: string;
  coord: string;
  index: number;
  style: MentionStyle;
}

/**
 * Detects character names present on the board that are mentioned in a clue description.
 * Returns array of MentionedCharacter in order of their first appearance in the text.
 */
export function getMentionedCharacters(
  description: string,
  allCells: { name: string; coord: string }[]
): MentionedCharacter[] {
  if (!description || !allCells || allCells.length === 0) return [];

  const found: { name: string; coord: string; firstIndex: number }[] = [];

  // Sort candidate names by length descending so longer names match first
  const sortedCells = [...allCells].sort((a, b) => b.name.length - a.name.length);

  for (const cell of sortedCells) {
    if (!cell.name) continue;
    const escaped = cell.name.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
    // Match as whole word with Unicode boundaries
    const regex = new RegExp(`(?<=^|[^\\p{L}\\p{N}])${escaped}(?=[^\\p{L}\\p{N}]|$)`, "gu");
    const match = regex.exec(description);
    if (match) {
      if (!found.some((f) => f.coord === cell.coord)) {
        found.push({
          name: cell.name,
          coord: cell.coord,
          firstIndex: match.index,
        });
      }
    }
  }

  // Sort by order of appearance in the text
  found.sort((a, b) => a.firstIndex - b.firstIndex);

  return found.map((f, idx) => ({
    name: f.name,
    coord: f.coord,
    index: idx,
    style: MENTION_PALETTE[idx % MENTION_PALETTE.length],
  }));
}

/**
 * Renders description text with character names highlighted in their corresponding colors.
 */
export function renderHighlightedText(
  description: string,
  mentionedList: MentionedCharacter[]
): React.ReactNode {
  if (!description) return null;
  if (!mentionedList || mentionedList.length === 0) {
    return description;
  }

  const nameToMention = new Map<string, MentionedCharacter>();
  mentionedList.forEach((m) => nameToMention.set(m.name, m));

  const namesPattern = mentionedList
    .map((m) => m.name.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"))
    .join("|");

  const regex = new RegExp(`(?<=^|[^\\p{L}\\p{N}])(${namesPattern})(?=[^\\p{L}\\p{N}]|$)`, "gu");

  const parts: React.ReactNode[] = [];
  let lastIndex = 0;
  let match: RegExpExecArray | null;

  while ((match = regex.exec(description)) !== null) {
    const matchedName = match[1];
    const matchStart = match.index;
    const matchEnd = matchStart + matchedName.length;

    // Plain text before matched name
    if (matchStart > lastIndex) {
      parts.push(description.slice(lastIndex, matchStart));
    }

    const mention = nameToMention.get(matchedName);
    if (mention) {
      parts.push(
        <span
          key={`mention-${mention.coord}-${matchStart}`}
          style={{
            color: mention.style.textColor,
            backgroundColor: mention.style.bg,
            border: `1px solid ${mention.style.border}`,
            padding: "0.5px 5px",
            borderRadius: "4px",
            fontWeight: 800,
            display: "inline-block",
            lineHeight: 1.25,
            transition: "all 0.15s ease",
          }}
          title={`${mention.name} (${mention.coord})`}
        >
          {matchedName}
        </span>
      );
    } else {
      parts.push(matchedName);
    }

    lastIndex = matchEnd;
  }

  if (lastIndex < description.length) {
    parts.push(description.slice(lastIndex));
  }

  return parts;
}
