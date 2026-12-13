#!/usr/bin/env python3
"""design-ops: Markdown-Dateien prüfen – Frontmatter ist valides YAML, Leerzeile vor jeder Tabelle.
Nutzung: check-md.py [--fix] [Ordner …]   (Standard: aktueller Ordner). Exit-Code 1 bei Fehlern.
--fix ergänzt fehlende Leerzeilen vor Tabellen automatisch (YAML-Fehler bleiben Handarbeit).
Template-Platzhalter {{…}} werden toleriert."""
import pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from dops_i18n import t as _t
try:
    import yaml
except ImportError:
    yaml = None
args = sys.argv[1:]
fix = "--fix" in args
roots = [pathlib.Path(a) for a in args if a != "--fix"] or [pathlib.Path(".")]
errors = 0
for root in roots:
    for f in sorted(root.rglob("*.md")):
        if any(p in {".git", "node_modules", ".obsidian", ".design-ops"} for p in f.relative_to(root).parts):
            continue
        text = f.read_text(encoding="utf-8")
        if text.startswith("---\n"):
            parts = text.split("\n---", 1)
            if len(parts) < 2:
                print(f"{f}: " + _t("frontmatter not closed", "Frontmatter nicht geschlossen")); errors += 1
            elif yaml:
                fm = re.sub(r"\{\{[A-Z_]+\}\}", "x", parts[0][4:])
                try:
                    yaml.safe_load(fm)
                except Exception as e:
                    print(f"{f}: " + _t("frontmatter YAML invalid", "Frontmatter-YAML ungültig") + f" – {str(e).splitlines()[0]}"); errors += 1
        in_code = False
        lines = text.split("\n"); out = [lines[0]]; changed = False
        for i in range(1, len(lines)):
            if lines[i].startswith("```"):
                in_code = not in_code
            if not in_code and lines[i].startswith("|") and lines[i-1].strip() and not lines[i-1].startswith("|") and not lines[i-1].startswith(">"):
                if fix:
                    out.append(""); changed = True; print(f"{f}:{i+1}: " + _t("blank line before table added", "Leerzeile vor Tabelle ergänzt"))
                else:
                    print(f"{f}:{i+1}: " + _t("table without blank line before it", "Tabelle ohne Leerzeile davor")); errors += 1
            out.append(lines[i])
        if changed:
            f.write_text("\n".join(out), encoding="utf-8")
if not yaml:
    print(_t("Note: PyYAML missing – YAML not checked (pip3 install --user pyyaml).", "Hinweis: PyYAML fehlt – YAML nicht geprüft (pip3 install --user pyyaml)."))
print("OK" if not errors else f"{errors} " + _t("problem(s)", "Problem(e)"))
sys.exit(1 if errors else 0)
