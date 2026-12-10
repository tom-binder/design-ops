#!/usr/bin/env python3
"""design-ops: target matrix screen × state from the story tables „Screens & States" (German alias „Screens & Zustände").

Usage:  state-matrix.py [docs/stories] [--detail]
  Output (JSON) for bin/figma-state-coverage.js → EXPECTED:
    {"SC-02": ["Start", "Kein Treffer", …], …}
  --detail : also name, stories and excluded states per screen.
Table format (template docs/stories/_template.md; columns are identifiers, see knowledge/identifiers.md):
  | Screen | States | Excluded |          (German alias: Zustände · Ausgeschlossen)
  | SC-02 Catalog | Start (Z1); No results (Z3); Filled | Z9 Loading: data local |
Separate states with „;". The short name before a bracket is the variant value in Figma (property „State“).
Z-IDs in brackets or at the start are removed. Occasion: FB-006.1; aliases FB-013."""
import json, pathlib, re, sys
import pathlib as _pl, sys as _sys; _sys.path.insert(0, str(_pl.Path(__file__).resolve().parent))
from dops_i18n import t

args = [a for a in sys.argv[1:] if not a.startswith("--")]
detail = "--detail" in sys.argv
d = pathlib.Path(args[0] if args else "docs/stories")
SC = re.compile(r"(SC-\d+[a-z]?)\s*(.*)")
ZID = re.compile(r"^\s*Z\d+\s*[:–-]?\s*|\s*\((?:Z\d+[^)]*)\)\s*")

def clean(s):
    s = ZID.sub(" ", s).strip(" .")
    return re.sub(r"\s+", " ", s)

out = {}
for f in sorted(d.glob("S*.md")):
    t = f.read_text(encoding="utf-8")
    m = re.search(r"^## Screens & (?:States|Zustände)\s*$(.*?)(?=^## |\Z)", t, re.M | re.S)
    if not m:
        continue
    for line in m.group(1).splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not line.strip().startswith("|") or len(cells) < 2:
            continue
        sm = SC.match(cells[0].replace("`", ""))
        if not sm:
            continue
        sid, name = sm.group(1), sm.group(2).strip()
        e = out.setdefault(sid, {"name": name, "stories": [], "zustaende": [], "ausgeschlossen": []})
        e["stories"].append(f.stem.split("-")[0])
        for z in cells[1].split(";"):
            z = clean(z)
            if z and z not in e["zustaende"]:
                e["zustaende"].append(z)
        if len(cells) > 2 and cells[2] and cells[2] not in ("–", "-"):
            e["ausgeschlossen"] += [x.strip() for x in cells[2].split(";") if x.strip()]

if not out:
    sys.exit(t(f"No table „Screens & States“ with SC IDs in {d}", f"Keine Tabelle „Screens & States“ (bzw. „Screens & Zustände“) mit SC-IDs in {d}"))
print(json.dumps(out if detail else {k: v["zustaende"] for k, v in sorted(out.items())}, ensure_ascii=False, indent=1))
