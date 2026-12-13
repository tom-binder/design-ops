#!/usr/bin/env bash
# Create a new, self-contained project from design-ops/templates/project. The project gets its own versioned copy
# of the system in .design-ops (bin/dops-vendor.py, FB-017) and runs without this repo. {{DOPS_HOME}} = .design-ops
# Usage: ./new-project.sh <project-slug> "<Project name>" [target folder]
set -euo pipefail
SLUG="${1:?Projekt-Slug fehlt}"
NAME="${2:?Projektname fehlt}"
ROOT="$(cd "$(dirname "$0")" && pwd)"
TARGET="${3:-$(dirname "$ROOT")/$SLUG}"
DATE="$(date +%d.%m.%Y)"
[ -e "$TARGET" ] && { echo "Existiert bereits: $TARGET" >&2; exit 1; }
cp -R "$ROOT/templates/project" "$TARGET"
find "$TARGET" -type f \( -name '*.md' -o -name '*.command' \) -print0 | while IFS= read -r -d '' f; do
  DOPS_NAME="$NAME" DOPS_SLUG="$SLUG" DOPS_DATE="$DATE" DOPS_ROOT=".design-ops" perl -pi -e 's/\{\{PROJECT_NAME\}\}/$ENV{DOPS_NAME}/g; s/\{\{PROJECT_SLUG\}\}/$ENV{DOPS_SLUG}/g; s/\{\{DATE\}\}/$ENV{DOPS_DATE}/g; s/\{\{DOPS_HOME\}\}/$ENV{DOPS_ROOT}/g' "$f"
done
python3 "$ROOT/bin/dops-vendor.py" "$TARGET"
L="$(python3 "$ROOT/bin/dops-config.py" get docs_language 2>/dev/null || echo en)"
[[ "$L" == de* ]] && echo "Projekt angelegt: $TARGET" || echo "Project created: $TARGET"
if [ -z "${DOPS_NO_GIT:-}" ] && command -v git >/dev/null && [ ! -d "$TARGET/.git" ]; then
  (cd "$TARGET" && git init -q && git add -A && git commit -qm "Projekt aus design-ops $(cat "$ROOT/VERSION" 2>/dev/null || echo 0.1.0) erzeugt") && echo "Git initialised."
fi
