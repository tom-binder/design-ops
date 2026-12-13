#!/bin/zsh -l
# design-ops: double-click starts the AI agent in this folder (tool selectable; logic: {{DOPS_HOME}}/bin/dops-start).
exec "${0:A:h}/{{DOPS_HOME}}/bin/dops-start" "${0:A:h}"
