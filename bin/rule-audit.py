#!/usr/bin/env python3
"""design-ops: Regel-Audit der Wissensbasis (Regelbudget, FB-006.4).

Usage:  rule-audit.py [--project PATH …] [--json]   (alias --projekt)
  ohne Projekt : Bestand je Datei, doppelte IDs, Kandidaten-Anteil, Ladegewicht für dops-critique
  --projekt    : zusätzlich Zitierungen je ID in PFAD/reviews/*.md (mehrfach angeben = mehrere Projekte);
                 nie zitierte Regeln → Streichkandidaten (dops-retro), zitierte Kandidaten → Beförderung prüfen
Regel-Definition = Zeile, die mit „**<ID> –", „| <ID> |" oder „## <ID> –" beginnt (ID = Präfix + Nummer, z. B. P23, KA11, PR2).
Candidate = definition contains „[Candidate]" (German alias „[Kandidat]", FB-013). Warnung, wenn ein Ladeset WARN_WORDS überschreitet."""
import collections, json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from dops_i18n import t as _t

ROOT = pathlib.Path(__file__).resolve().parent.parent / "knowledge"
WARN_WORDS = 9000          # load set core + rubrics + one profile; English since 1.0.0 (same content as 8000 German words ≈ +13 %, FB-013)
DEF = re.compile(r"^(?:\*\*|\|\s*|##\s+)((?:P|X|KA|V|Z|PR|F|H|B|K)\d{1,2})\b(?:\s*[–|]|\s*\*\*)")
args = sys.argv[1:]
projects = [pathlib.Path(args[i + 1]).expanduser() for i, a in enumerate(args) if a in ("--project", "--projekt") and i + 1 < len(args)]

defs, files = collections.defaultdict(list), {}
for f in sorted(ROOT.rglob("*.md")):
    rel = str(f.relative_to(ROOT))
    text = f.read_text(encoding="utf-8")
    ids = []
    for line in text.splitlines():
        m = DEF.match(line.strip())
        if m:   # mehrfache Nennung in derselben Datei (Tabelle + Abschnitt) = eine Definition
            rid, kand = m.group(1), ("[Candidate]" in line or "[Kandidat]" in line)
            same = next((d for d in defs[rid] if d["datei"] == rel), None)
            if same:
                same["kandidat"] |= kand
            else:
                defs[rid].append({"datei": rel, "kandidat": kand})
                ids.append(rid)
    files[rel] = {"regeln": len(ids), "kandidaten": sum(1 for i in ids if any(d["kandidat"] for d in defs[i] if d["datei"] == rel)), "woerter": len(text.split())}

def words(paths):
    return sum(files[p]["woerter"] for p in files if any(p.startswith(x) for x in paths))

kern = ["rubrics/", "house/principles.md", "house/anti-patterns.md"]
profiles = sorted({p.split("/")[1].replace("-anti-patterns.md", "").replace(".md", "") for p in files if p.startswith("profiles/")})
load = {"Kern + Rubriken (ohne b2b)": words(kern) - files.get("rubrics/b2b-patterns.md", {}).get("woerter", 0)}
for pr in profiles:
    extra = ["profiles/" + pr] + (["rubrics/b2b-patterns.md"] if pr == "business-app" else [])
    load["+ " + pr] = load["Kern + Rubriken (ohne b2b)"] + words(extra)

dups = {k: [d["datei"] for d in v] for k, v in defs.items() if len(v) > 1}
total = len(defs)
cand = sorted((k for k, v in defs.items() if any(d["kandidat"] for d in v)), key=lambda x: (re.sub(r"\d", "", x), int(re.sub(r"\D", "", x))))
report = {
    "regeln": total, "kandidaten": len(cand), "kandidaten_anteil": f"{round(len(cand) / total * 100) if total else 0} %",
    "kandidaten_ids": cand, "doppelte_ids": dups,
    "ladegewicht_woerter": load, "warnung": [k for k, v in load.items() if v > WARN_WORDS],
    "dateien": {k: v for k, v in files.items() if v["regeln"]},
}

if projects:
    cite = collections.Counter()
    for p in projects:
        for f in (p / "reviews").glob("*.md"):
            for m in re.finditer(r"\b((?:P|X|KA|V|Z|PR|F|H|B|K)[1-9]\d?)\b", f.read_text(encoding="utf-8")):
                cite[m.group(1)] += 1
    used = {k: cite[k] for k in defs if cite[k]}
    report["projekte"] = [str(p) for p in projects]
    report["zitiert"] = dict(sorted(used.items(), key=lambda x: -x[1]))
    report["nie_zitiert"] = sorted((k for k in defs if not cite[k]), key=lambda x: (re.sub(r"\d", "", x), int(re.sub(r"\D", "", x))))
    report["kandidaten_zitiert"] = {k: cite[k] for k in cand if cite[k]}
    report["hinweis"] = "H1, F1 … können auch Handoff- oder Flow-Nummern sein – Treffer stichprobenartig prüfen."

if "--json" in args:
    print(json.dumps(report, ensure_ascii=False, indent=1))
    sys.exit(0)
print(_t(f"Rules: {total} · candidates: {len(cand)} ({report['kandidaten_anteil']}) · duplicate IDs: {len(dups) or 'none'}",
         f"Regeln: {total} · Kandidaten: {len(cand)} ({report['kandidaten_anteil']}) · doppelte IDs: {len(dups) or 'keine'}"))
for k, v in dups.items():
    print(f"  ✗ {k} in {', '.join(v)}")
print(_t("Load weight dops-critique (words):", "Ladegewicht dops-critique (Wörter):"))
for k, v in load.items():
    print(f"  {'⚠' if v > WARN_WORDS else '·'} {k}: {v}" + (f" > {WARN_WORDS}" if v > WARN_WORDS else ""))
print(_t("Per file (rules/candidates/words):", "Je Datei (Regeln/Kandidaten/Wörter):"))
for k, v in report["dateien"].items():
    print(f"  {k}: {v['regeln']}/{v['kandidaten']}/{v['woerter']}")
if projects:
    print(_t(f"Cited in {len(projects)} project(s): {len(report['zitiert'])} of {total} · never cited: {len(report['nie_zitiert'])}",
             f"Zitiert in {len(projects)} Projekt(en): {len(report['zitiert'])} von {total} · nie zitiert: {len(report['nie_zitiert'])}"))
    print(_t("  never cited: ", "  nie zitiert: ") + ", ".join(report["nie_zitiert"]))
    if report["kandidaten_zitiert"]:
        print(_t("  candidates with citation (check promotion): ", "  Kandidaten mit Zitat (Beförderung prüfen): ") + ", ".join(f"{k}×{v}" for k, v in report["kandidaten_zitiert"].items()))
    print("  " + report["hinweis"])
