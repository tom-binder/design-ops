#!/usr/bin/env bash
# design-ops einrichten: Skills für die KI-Werkzeuge verlinken, Git initialisieren.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
L="$(python3 "$ROOT/bin/dops-config.py" get docs_language 2>/dev/null)"
msg() { case "$L" in de*) echo "$2";; *) echo "$1";; esac; }
# Skill-Ordner der KI-Werkzeuge (FB-011). Zusätzliche Ziele: DOPS_SKILL_DIRS="pfad1:pfad2".
#   Claude Code: ~/.claude/skills · Antigravity (App/IDE): ~/.gemini/config/skills
TARGETS=("$HOME/.claude/skills")
[ -d "$HOME/.gemini" ] && TARGETS+=("$HOME/.gemini/config/skills")
if [ -n "${DOPS_SKILL_DIRS:-}" ]; then IFS=: read -ra EXTRA <<< "$DOPS_SKILL_DIRS"; TARGETS+=("${EXTRA[@]}"); fi
# --unlink: remove the global links again (only links into this repo). Projects with their own copy
# (.design-ops, FB-017) do not need them; in Claude Code, global skills would even hide the project's version.
if [ "${1:-}" = "--unlink" ]; then
  for DEST in "${TARGETS[@]}"; do
    for l in "$DEST"/*; do
      if [ -L "$l" ]; then
        case "$(readlink "$l")" in "$ROOT/skills/"*) rm "$l"; msg "Link removed: $l" "Link entfernt: $l";; esac
      fi
    done
  done
  exit 0
fi
for DEST in "${TARGETS[@]}"; do
  mkdir -p "$DEST"
  for d in "$ROOT"/skills/*/; do
    n="$(basename "$d")"
    if [ -L "$DEST/$n" ] || [ ! -e "$DEST/$n" ]; then
      ln -sfn "$ROOT/skills/$n" "$DEST/$n"; msg "Skill linked: $n → $DEST" "Skill verlinkt: $n → $DEST"
    else
      msg "Skipped (exists as a real folder): $DEST/$n" "Übersprungen (existiert als echter Ordner): $DEST/$n"
    fi
  done
done
init_repo() {
  local dir="$1" msg="$2"
  [ -d "$dir" ] || return 0
  find "$dir" -name '.fuse_hidden*' -delete 2>/dev/null || true
  if [ ! -d "$dir/.git" ]; then
    (cd "$dir" && git init -q && git add -A && git commit -qm "$msg") && msg "Git initialised: $dir" "Git initialisiert: $dir"
  else
    msg "Git already exists: $dir" "Git existiert bereits: $dir"
  fi
}
init_repo "$ROOT" "design-ops $(cat "$ROOT/VERSION") – initial"
# bereits erzeugte Projekte ohne Git nachziehen
for p in "$@"; do init_repo "$p" "Projekt aus design-ops $(cat "$ROOT/VERSION") erzeugt"; done
msg "Done. Start a new agent session so the skills are loaded." "Fertig. Neue Agenten-Session starten, damit die Skills geladen werden."
