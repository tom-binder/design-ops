#!/bin/sh
# design-ops: start the AI agent in this folder – double-click (macOS) or ./start.command in any shell (macOS, Linux).
# Option: --tmux = own session per project. Logic: {{DOPS_HOME}}/bin/dops-start
dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd) || exit 1
command -v python3 >/dev/null 2>&1 || { echo "Python 3 is missing / Python 3 fehlt."; exit 1; }
exec python3 "$dir/{{DOPS_HOME}}/bin/dops-start" "$dir" "$@"
