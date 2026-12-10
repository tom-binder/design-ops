#!/bin/zsh -l
# design-ops: double-click starts the AI agent in this folder (tool selectable; logic: bin/dops-start).
exec "${0:A:h}/bin/dops-start" "${0:A:h}"
