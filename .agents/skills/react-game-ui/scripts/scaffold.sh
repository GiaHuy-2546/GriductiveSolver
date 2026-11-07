#!/usr/bin/env bash
# scaffold.sh - create a Vite + React + TypeScript game project and copy in the skill templates.
set -euo pipefail

usage() {
  cat <<'EOF'
Usage: scaffold.sh <project-name> [options]

Creates <project-name>/ with Vite, React, TypeScript and Vitest, then copies the
skill templates (tokens, hooks, FlipCard, reducer, engine helpers, worker pattern).

Options:
  --dir <path>    Parent directory for the project (default: current directory)
  --no-install    Write files but do not run npm install
  --dry-run       Print what would happen and write nothing
  -h, --help      Show this help

Notes:
  - Requires node and npm on PATH. Vite needs a recent Node version; npm will warn if yours is too old.
  - Refuses to write into a directory that already exists.
  - After scaffolding: write docs/design-plan.md, replace the REPLACE values in
    src/styles/tokens.css, then build the engine in src/engine/.
EOF
}

NAME=""
PARENT="$PWD"
INSTALL=1
DRY=0

while [ $# -gt 0 ]; do
  case "$1" in
    -h|--help) usage; exit 0 ;;
    --dir) PARENT="${2:?--dir needs a path}"; shift 2 ;;
    --no-install) INSTALL=0; shift ;;
    --dry-run) DRY=1; shift ;;
    -*) echo "Unknown option: $1" >&2; usage >&2; exit 2 ;;
    *) if [ -z "$NAME" ]; then NAME="$1"; shift; else echo "Unexpected argument: $1" >&2; exit 2; fi ;;
  esac
done

if [ -z "$NAME" ]; then
  echo "Missing <project-name>." >&2
  usage >&2
  exit 2
fi

case "$NAME" in
  *[!a-zA-Z0-9._-]*) echo "Project name may only contain letters, digits, dot, dash and underscore." >&2; exit 2 ;;
esac

SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TARGET="$PARENT/$NAME"

if [ -e "$TARGET" ]; then
  echo "Refusing to continue: $TARGET already exists." >&2
  exit 1
fi

run() {
  if [ "$DRY" -eq 1 ]; then echo "[dry-run] $*"; else "$@"; fi
}

write_file() {
  # write_file <path>  (content on stdin)
  if [ "$DRY" -eq 1 ]; then
    echo "[dry-run] write $1"
    cat >/dev/null
  else
    mkdir -p "$(dirname "$1")"
    cat >"$1"
  fi
}

if [ "$DRY" -eq 0 ] && [ "$INSTALL" -eq 1 ]; then
  command -v node >/dev/null 2>&1 || { echo "node not found on PATH." >&2; exit 1; }
  command -v npm >/dev/null 2>&1 || { echo "npm not found on PATH." >&2; exit 1; }
fi

echo "Creating $TARGET"

# Folders
for d in docs src/engine src/state src/hooks src/workers src/styles src/components/FlipCard public; do
  run mkdir -p "$TARGET/$d"
done

# Config files
write_file "$TARGET/package.json" <<EOF
{
  "name": "$NAME",
  "private": true,
  "version": "0.0.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "tsc --noEmit && vite build",
    "preview": "vite preview",
    "typecheck": "tsc --noEmit",
    "test": "vitest run"
  }
}
EOF

write_file "$TARGET/tsconfig.json" <<'EOF'
{
  "compilerOptions": {
    "target": "ES2022",
    "lib": ["ES2022", "DOM", "DOM.Iterable"],
    "module": "ESNext",
    "moduleResolution": "bundler",
    "jsx": "react-jsx",
    "strict": true,
    "noUnusedLocals": true,
    "noUnusedParameters": true,
    "noFallthroughCasesInSwitch": true,
    "isolatedModules": true,
    "skipLibCheck": true,
    "noEmit": true,
    "types": ["vite/client"]
  },
  "include": ["src", "vite.config.ts"]
}
EOF

write_file "$TARGET/vite.config.ts" <<'EOF'
import { defineConfig } from "vitest/config";
import react from "@vitejs/plugin-react";

export default defineConfig({
  plugins: [react()],
  worker: { format: "es" },
  test: { environment: "node", include: ["src/**/*.test.ts"] },
});
EOF

write_file "$TARGET/.gitignore" <<'EOF'
node_modules
dist
*.local
.DS_Store
EOF

write_file "$TARGET/index.html" <<EOF
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
    <title>$NAME</title>
    <!-- Applies the saved theme before first paint. Matches src/hooks/useTheme.ts -->
    <script>try{var t=localStorage.getItem("theme");if(t)document.documentElement.dataset.theme=t}catch(e){}</script>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.tsx"></script>
  </body>
</html>
EOF

write_file "$TARGET/src/main.tsx" <<'EOF'
import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import "./styles/tokens.css";
import "./styles/base.css";
import { App } from "./App";

createRoot(document.getElementById("root")!).render(
  <StrictMode>
    <App />
  </StrictMode>,
);
EOF

write_file "$TARGET/src/App.tsx" <<EOF
export function App() {
  return (
    <main>
      <h1>$NAME</h1>
      <p>Replace this screen after writing docs/design-plan.md.</p>
    </main>
  );
}
EOF

write_file "$TARGET/docs/design-plan.md" <<'EOF'
# Design plan

Fill this in following references/design-process.md in the react-game-ui skill:
brief, color (both themes), type, shape, layout wireframes, motion (five moments or fewer),
the one memorable element, and three sample interface strings.
EOF

# Copy templates
copy_dir() {
  # copy_dir <from> <to>
  if [ "$DRY" -eq 1 ]; then
    echo "[dry-run] copy $1/* -> $2/"
  else
    mkdir -p "$2"
    cp -R "$1"/. "$2"/
  fi
}
copy_dir "$SKILL_DIR/assets/styles" "$TARGET/src/styles"
copy_dir "$SKILL_DIR/assets/hooks" "$TARGET/src/hooks"
copy_dir "$SKILL_DIR/assets/engine" "$TARGET/src/engine"
copy_dir "$SKILL_DIR/assets/workers" "$TARGET/src/workers"
copy_dir "$SKILL_DIR/assets/state" "$TARGET/src/state"
copy_dir "$SKILL_DIR/assets/components/FlipCard" "$TARGET/src/components/FlipCard"

DEPS="react react-dom"
DEV_DEPS="vite vitest typescript @vitejs/plugin-react @types/react @types/react-dom"

if [ "$INSTALL" -eq 1 ]; then
  echo "Installing dependencies"
  if [ "$DRY" -eq 1 ]; then
    echo "[dry-run] (cd $TARGET && npm install $DEPS && npm install -D $DEV_DEPS)"
  else
    (cd "$TARGET" && npm install $DEPS && npm install -D $DEV_DEPS)
  fi
else
  echo "Skipped install. Run inside $TARGET:"
  echo "  npm install $DEPS"
  echo "  npm install -D $DEV_DEPS"
fi

echo "Done. Next: write docs/design-plan.md, then edit src/styles/tokens.css."
