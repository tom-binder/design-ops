#!/bin/sh
# Create a new, self-contained project (logic: bin/dops-new.py).
# Usage: ./new-project.sh <project-slug> "<Project name>" [target folder]
exec python3 "$(dirname "$0")/bin/dops-new.py" "$@"
