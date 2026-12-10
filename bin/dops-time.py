#!/usr/bin/env python3
"""design-ops: Zeiterfassung je Phase (FB-006.5).

Datei: zeit.log im Projektordner (TSV, eine Zeile je Ereignis):
  JJJJ-MM-TT HH:MM <TAB> start <TAB> <Prompt-Titel>                     ← schreibt bin/dops-start
  JJJJ-MM-TT HH:MM <TAB> stop  <TAB> <Phase> <TAB> <aktiv min> <TAB> <Notiz>   ← schreiben die Skills am Ende

Nutzung:
  dops-time.py stop --phase 6 [--runde R3] [--aktiv 45] [--notiz "…"]   Ende der Session eintragen
  dops-time.py start "Titel"                                            Start von Hand (sonst dops-start)
  dops-time.py [bericht] [--apply]                                      Summe je Phase; --apply schreibt „Ist h"
                                                                        in die Phasentabelle von STATUS.md
Wanduhr = start → stop (fehlt stop: letzter Commit vor dem nächsten Start, sonst nicht gezählt).
Aktiv = Schätzung des Designers zur eigenen Zeit (Frage beim Handoff). Dezimaltrennzeichen nach docs_language, Stunden auf 0,25 gerundet."""
import collections, datetime as dt, pathlib, re, subprocess, sys
import pathlib as _pl, sys as _sys; _sys.path.insert(0, str(_pl.Path(__file__).resolve().parent))
from dops_i18n import t as _t, DECIMAL
ACTUAL = ("Actual h", "Ist h")   # column identifier, German alias (FB-013)

LOG, STATUS, FMT = pathlib.Path("zeit.log"), pathlib.Path("STATUS.md"), "%Y-%m-%d %H:%M"
args = sys.argv[1:]

def opt(name, default=""):
    return args[args.index(name) + 1] if name in args and args.index(name) + 1 < len(args) else default

def now():
    return dt.datetime.now().strftime(FMT)

def append(*cols):
    new = not LOG.exists()
    with LOG.open("a", encoding="utf-8") as f:
        if new:
            f.write("# zeit.log – design-ops time log (bin/dops-time.py). Columns: time · start|stop · title or phase · active min · note\n")
        f.write("\t".join(cols).rstrip("\t") + "\n")

def h(minutes):
    return f"{round(minutes / 15) / 4:.2f}".rstrip("0").rstrip(".").replace(".", DECIMAL) if minutes else "–"

if args and args[0] == "start":
    append(now(), "start", args[1] if len(args) > 1 else "")
    sys.exit(0)
if args and args[0] == "stop":
    phase = opt("--phase") or sys.exit(_t("--phase missing (e.g. 3b, 6, 7)", "--phase fehlt (z. B. 3b, 6, 7)"))
    runde = opt("--runde")
    append(now(), "stop", phase + (f" {runde}" if runde else ""), opt("--aktiv"), opt("--notiz"))
    print(_t("Time logged", "Zeit erfasst") + f": Phase {phase}{' ' + runde if runde else ''}")
    sys.exit(0)

if not LOG.exists():
    sys.exit(_t("No zeit.log in the current folder.", "Kein zeit.log im aktuellen Ordner."))
events = []
for line in LOG.read_text(encoding="utf-8").splitlines():
    if not line.strip() or line.startswith("#"):
        continue
    c = line.split("\t") + [""] * 5
    try:
        events.append((dt.datetime.strptime(c[0], FMT), c[1], c[2], c[3], c[4]))
    except ValueError:
        print(f"Zeile übersprungen: {line}", file=sys.stderr)

def commits():
    try:
        out = subprocess.run(["git", "log", "--format=%ad", "--date=format:" + FMT], capture_output=True, text=True).stdout
        return sorted(dt.datetime.strptime(x, FMT) for x in out.split())
    except Exception:
        return []

gits = None
sessions, open_start = [], None
for i, (t, kind, a, b, note) in enumerate(events):
    if kind == "start":
        if open_start:   # Session ohne stop: letzter Commit vor diesem Start
            gits = gits if gits is not None else commits()
            last = [g for g in gits if open_start[0] <= g <= t]
            if last:
                sessions.append({"phase": "?", "start": open_start[0], "min": int((last[-1] - open_start[0]).total_seconds() // 60), "aktiv": 0, "titel": open_start[1]})
        open_start = (t, a)
    elif kind == "stop":
        start = open_start[0] if open_start else None
        mins = int((t - start).total_seconds() // 60) if start else 0
        aktiv = int(b) if b.strip().isdigit() else 0
        sessions.append({"phase": a.split()[0] if a else "?", "runde": " ".join(a.split()[1:]), "start": start, "min": mins, "aktiv": aktiv, "titel": open_start[1] if open_start else note})
        open_start = None

per = collections.OrderedDict()
for s in sessions:
    p = per.setdefault(s["phase"], {"sessions": 0, "min": 0, "aktiv": 0})
    p["sessions"] += 1; p["min"] += s["min"]; p["aktiv"] += s["aktiv"]

print(_t("| Phase | Sessions | Clock h | Active h (designer) |", "| Phase | Sessions | Wanduhr h | aktiv h (Designer) |") + "\n|---|---|---|---|")
for k, v in per.items():
    print(f"| {k} | {v['sessions']} | {h(v['min'])} | {h(v['aktiv'])} |")
tot = sum(v["min"] for v in per.values()); act = sum(v["aktiv"] for v in per.values())
print(f"| **{_t('Total', 'Summe')}** | {len(sessions)} | {h(tot)} | {h(act)} |")
if open_start:
    print(_t(f"\nOpen session since {open_start[0].strftime(FMT)} ({open_start[1]}) – no stop yet.", f"\nOffene Session seit {open_start[0].strftime(FMT)} ({open_start[1]}) – noch kein stop."))

if "--apply" in args:
    if not STATUS.exists():
        sys.exit(_t("STATUS.md missing.", "STATUS.md fehlt."))
    text, done = STATUS.read_text(encoding="utf-8").splitlines(), []
    header = None
    for i, line in enumerate(text):
        cells = [c.strip() for c in line.strip().strip("|").split("|")] if line.strip().startswith("|") else None
        if cells and any(a in " ".join(cells) for a in ACTUAL):
            header = cells
            continue
        if header and cells and cells[0] in per:
            col = next(j for j, c in enumerate(header) if c.startswith(ACTUAL))
            v = per[cells[0]]
            cells[col] = f"{h(v['min'])} / {h(v['aktiv'])}"
            text[i] = "| " + " | ".join(cells) + " |"
            done.append(cells[0])
        elif header and not (cells):
            header = None
    STATUS.write_text("\n".join(text) + "\n", encoding="utf-8")
    print(_t(f"\nSTATUS.md → „Actual h“ updated for phase {', '.join(done) or '– (no matching row; column „Actual h“ missing?)'}",
            f"\nSTATUS.md → „Actual h“ aktualisiert für Phase {', '.join(done) or '– (keine passende Zeile; Spalte „Actual h“/„Ist h“ fehlt?)'}"))
