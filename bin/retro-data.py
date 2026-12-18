#!/usr/bin/env python3
"""design-ops: repeatable numbers for the retro from comments, stories, DDRs and zeit.log (FB-021).

Usage:
  retro-data.py [PROJECT]                  print the report (default: current folder); writes nothing
  retro-data.py [PROJECT] --init           add designer threads without a row to reviews/retro-causes.tsv
  retro-data.py [PROJECT] --out FILE.md    also write the report (path relative to the project)
  retro-data.py [PROJECT] --compare FILE   add the values of an earlier report / RETRO file as a column
  retro-data.py [PROJECT] --json           metrics and threads as JSON

Reads:   reviews/pinpoint.json, reviews/*-comments*.json (German alias *-kommentare*.json), docs/stories/S*.md,
         docs/decisions/DDR-*.md, zeit.log (via dops-time.py), reviews/retro-notes.md (written by dops-handoff).
Causes:  reviews/retro-causes.tsv – thread id <TAB> code A–G <TAB> pattern <TAB> short text. The agent fills code and
         pattern once (same pattern slug = same error class); a later run reuses them, so the numbers stay stable.
Round:   one delivery by the AI; everything it writes between two designer replies counts once.
         pinpoint knows author and status: a stretch counts unless it only announces or asks; the last one always counts
         if the thread is implemented/resolved. Threads of type question need a marked delivery ("Umgesetzt", "✓" …).
         Figma replies all carry the designer's name, so there only marked replies count.
First pass: delivered threads that needed exactly one round.
"""
import argparse, collections, csv, datetime as dt, json, os, pathlib, re, statistics, subprocess, sys

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("project", nargs="?", default=".")
ap.add_argument("--init", action="store_true")
ap.add_argument("--out")
ap.add_argument("--compare")
ap.add_argument("--json", action="store_true")
args = ap.parse_args()

BIN = pathlib.Path(__file__).resolve().parent
compare = pathlib.Path(args.compare).expanduser().resolve() if args.compare else None
if not pathlib.Path(args.project).expanduser().is_dir():
    sys.exit(f"No such folder: {args.project}")
os.chdir(pathlib.Path(args.project).expanduser())   # before the import: the language comes from the project's STATUS.md
sys.path.insert(0, str(BIN))
from dops_i18n import t, DECIMAL

REVIEWS, CAUSES, NOTES = pathlib.Path("reviews"), pathlib.Path("reviews/retro-causes.tsv"), pathlib.Path("reviews/retro-notes.md")
CODES = {"A": t("execution error", "Ausführungsfehler"), "B": t("component API", "Komponenten-API"),
         "C": t("missing states / edge cases", "fehlende Zustände / Edge Cases"), "D": t("design judgement", "Designurteil"),
         "E": t("content, wording, data", "Content, Wording, Daten"), "F": t("presentation", "Präsentation"),
         "G": t("concept / logic", "Konzept / Logik")}
DONE = re.compile(r"(?im)(?:^\W*(?:umgesetzt|erledigt|implemented|done)\b|(?<!nicht )(?<!not )\b(?:umgesetzt|implemented)\s*(?:\([^)]*\)\s*)?[–—:-])")
ANNOUNCE = re.compile(r"(?i)^\W*(?:ich|verstanden|schaue|zuerst|gute idee|i|i'll|understood|let me|looking|first)\b")
AI_MARK = re.compile(r"^\s*(?:✓|↷|✗|🤖|\[(?:AI|KI)-)")
STORY_DONE = ("done", "accepted", "fertig", "erledigt", "umgesetzt", "abgenommen")
DATES = ("%d.%m.%Y %H:%M", "%Y-%m-%d %H:%M", "%d/%m/%Y %H:%M", "%d-%m-%Y %H:%M")


def when(s):
    s = (s or "").strip()
    if "T" in s:
        try:
            return dt.datetime.fromisoformat(s[:19])
        except ValueError:
            return None
    for f in DATES:
        try:
            return dt.datetime.strptime(s, f)
        except ValueError:
            pass
    return None


# ---------- comments ----------
def name(x):   # Figma and pinpoint both count from #1, so the source is part of the name
    return f"{'P' if x['source'] == 'pinpoint' else 'F'}#{x['no']}" if x["no"] else f"`{x['id']}`"


def from_pinpoint(c):
    g = c.get("target") or {}
    where = g.get("section") or g.get("label") or (g.get("textSnippet") or "")[:40] or g.get("route") or "?"
    return {"id": c["id"], "no": c.get("number"), "source": "pinpoint", "status": c.get("status"), "ai": c.get("origin") == "ai", "type": c.get("type") or "none",
            "blocker": bool(c.get("blocker")), "text": c.get("text", ""), "where": where, "created": when(c.get("createdAt")),
            "replies": [{"ai": r.get("origin") == "ai", "text": r.get("text", ""), "at": when(r.get("createdAt"))} for r in c.get("replies") or []]}


OLD_TYPE = {"D": "design", "C": "content", "L": "logic", "E": "decision", "?": "question", "M": "manual", "B": "bug", "A": "a11y", "I": "idea"}


def from_figma(c):
    prefix = c.get("praefix") or ""
    code = re.sub(r"[\[\]:!]|(?:AI|KI)-", "", prefix).strip().upper()
    return {"id": str(c["id"]), "no": c.get("nr"), "source": "figma", "ai": bool(c.get("von_ki")),
            "type": c.get("type") or OLD_TYPE.get(code, "none"), "blocker": bool(c.get("blocker")), "text": c.get("text", ""),
            "where": c.get("node_name") or "?", "created": when(c.get("datum")),
            "replies": [{"ai": bool(AI_MARK.match(r.get("text", ""))), "text": r.get("text", ""), "at": when(r.get("datum"))}
                        for r in c.get("antworten") or []]}


threads, files = {}, []
for p in sorted({*REVIEWS.glob("pinpoint.json"), *REVIEWS.glob("*-comments*.json"), *REVIEWS.glob("*-kommentare*.json")}):
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except ValueError as e:
        print(t(f"Skipped {p}: not valid JSON ({e})", f"Übersprungen: {p} ist kein gültiges JSON ({e})"), file=sys.stderr)
        continue
    files.append(p.name)
    for c in data.get("comments", []) if isinstance(data, dict) else data:
        x = from_figma(c) if "antworten" in c else from_pinpoint(c)
        old = threads.get(x["id"])
        if not old or len(x["replies"]) >= len(old["replies"]):   # the same thread in several exports: the longest one wins
            threads[x["id"]] = x

for x in threads.values():
    stretches, rounds, last = [[]], 0, None   # AI replies between two designer replies
    for r in x["replies"]:
        if r["ai"]:
            stretches[-1].append(r)
        else:
            stretches.append([])
    stretches = [s for s in stretches if s]
    for s in stretches:
        hits = [r for r in s if DONE.search(r["text"]) or r["text"].lstrip().startswith("✓")]
        if not hits and x["source"] == "pinpoint" and x["type"] != "question":
            hits = [r for r in s if "?" not in r["text"] and not ANNOUNCE.match(r["text"])]
            if not hits and s is stretches[-1] and x["status"] in ("implemented", "resolved"):
                hits = s
        if hits:
            rounds, last = rounds + 1, hits[-1]["at"]
    x["rounds"] = rounds
    x["minutes"] = int((last - x["created"]).total_seconds() // 60) if last and x["created"] else None
    x["refs"] = sorted(set(re.findall(r"\b(?:US-\d+\.\d+|DDR-\d+|S\d\d|SC-\d+)\b", " ".join([x["where"], x["text"], *(r["text"] for r in x["replies"])]))))

designer = [x for x in threads.values() if not x["ai"]]
designer.sort(key=lambda x: (x["created"] or dt.datetime.min, x["id"]))

# ---------- causes (assigned once by the agent) ----------
causes = {}
if CAUSES.exists():
    with CAUSES.open(encoding="utf-8", newline="") as f:
        for row in csv.reader(f, delimiter="\t", quoting=csv.QUOTE_NONE):
            if row and row[0] and not row[0].startswith("#"):
                code = row[1].strip().upper() if len(row) > 1 else ""
                if code and code not in CODES:
                    sys.exit(t(f"{CAUSES}: unknown code „{code}“ for {row[0]} (allowed: A–G)", f"{CAUSES}: unbekannter Code „{code}“ bei {row[0]} (erlaubt: A–G)"))
                causes[row[0]] = (code, row[2].strip() if len(row) > 2 else "")
if args.init:
    new = [x for x in designer if x["id"] not in causes]
    if new:
        first = not CAUSES.exists()
        with CAUSES.open("a", encoding="utf-8") as f:
            if first:
                f.write("# retro causes (bin/retro-data.py). Columns: thread id · code A–G · pattern (same slug = same error class) · short text\n")
            for x in new:
                f.write(f"{x['id']}\t\t\t{(name(x) + ' ') if x['no'] else ''}{' '.join(x['text'].split())[:110]}\n")
    print(t(f"{CAUSES}: {len(new)} threads added", f"{CAUSES}: {len(new)} Threads ergänzt"))
for x in designer:
    x["cause"], x["pattern"] = causes.get(x["id"], ("", ""))
coded = [x for x in designer if x["cause"]]
patterns = {k: n for k, n in collections.Counter(x["pattern"] for x in designer if x["pattern"]).items() if n > 1}


# ---------- stories, DDRs, time ----------
def front(text):
    m = re.match(r"---\n(.*?)\n---", text, re.S)
    return dict(re.findall(r"(?m)^([\w-]+):[ \t]*(.*)$", m.group(1))) if m else {}


stories = []
for p in sorted(pathlib.Path("docs/stories").glob("S[0-9]*.md")):
    text = p.read_text(encoding="utf-8")
    sid, fm = p.name.split("-")[0], front(text)
    num = str(int(re.sub(r"\D", "", sid) or 0))
    hits = [x for x in designer if any(r == sid or re.match(rf"US-0*{num}\.", r) for r in x["refs"])]
    stories.append({"id": sid, "title": (fm.get("title") or fm.get("titel") or p.stem).strip("\"'"), "status": fm.get("status", "?"),
                    "done": len(re.findall(r"(?mi)^\s*- \[x\]", text)), "total": len(re.findall(r"(?mi)^\s*- \[[ x]\]", text)),
                    "threads": len(hits), "rounds": sum(x["rounds"] for x in hits)})
ddrs = [front(p.read_text(encoding="utf-8")) for p in pathlib.Path("docs/decisions").glob("DDR-*.md")]
replaced = {r for d in ddrs for r in re.findall(r"DDR-\d+", d.get("supersedes", "") + d.get("ersetzt", ""))}

clock = active = None
if pathlib.Path("zeit.log").exists():
    out = subprocess.run([sys.executable, str(BIN / "dops-time.py")], capture_output=True, text=True, encoding="utf-8").stdout
    m = re.search(r"\| \*\*\w+\*\* \| \d+ \| (\S+) \| (\S+) \|", out)
    if m:
        clock, active = (None if v == "–" else float(v.replace(",", ".")) for v in m.groups())

# ---------- metrics: keys are fixed, never rename (comparison across projects) ----------
def pct(a, b):
    return round(100 * a / b, 1) if b else None


done = [x for x in designer if x["rounds"]]
mins = [x["minutes"] for x in done if x["minutes"] is not None]
M = collections.OrderedDict()
M["threads_designer"] = len(designer)
M["threads_ai"] = len(threads) - len(designer)
M["blockers"] = sum(x["blocker"] for x in designer)
M["threads_delivered"] = len(done)
M["first_pass_pct"] = pct(sum(x["rounds"] == 1 for x in done), len(done))
M["rounds_avg"] = round(sum(x["rounds"] for x in done) / len(done), 2) if done else None
M["rounds_max"] = max((x["rounds"] for x in done), default=None)
M["minutes_to_done_median"] = round(statistics.median(mins)) if mins else None
M["classified_pct"] = pct(len(coded), len(designer))
for k in CODES:
    M[f"cause_{k}_pct"] = pct(sum(x["cause"] == k for x in coded), len(coded))
M["repeat_patterns"] = len(patterns) if coded else None
M["stories_done"], M["stories_total"] = sum(s["status"].strip("\"'").lower() in STORY_DONE for s in stories), len(stories)
M["criteria_done"], M["criteria_total"] = sum(s["done"] for s in stories), sum(s["total"] for s in stories)
M["ddrs"], M["ddrs_superseded"] = len(ddrs), len(replaced)
M["hours_clock"], M["hours_active"] = clock, active
M["threads_per_active_hour"] = round(len(designer) / active, 1) if active else None

if args.json:
    print(json.dumps({"schema": "retro-data/1", "metrics": M, "stories": stories,
                      "threads": [{k: v for k, v in x.items() if k not in ("replies", "created")} for x in designer]}, ensure_ascii=False, indent=2))
    sys.exit(0)

LABEL = {
    "threads_designer": t("Designer threads", "Threads des Designers"), "threads_ai": t("AI threads", "Threads der KI"),
    "blockers": t("Blockers", "Blocker"), "threads_delivered": t("Threads delivered", "Threads mit Umsetzung"),
    "first_pass_pct": t("Right first time, %", "Im ersten Anlauf passend, %"), "rounds_avg": t("Rounds per thread, mean", "Runden je Thread, Mittel"),
    "rounds_max": t("Rounds, maximum", "Runden, Maximum"), "minutes_to_done_median": t("Comment → last delivery, median min", "Kommentar → letzte Umsetzung, Median min"),
    "classified_pct": t("Cause assigned, %", "Ursache zugeordnet, %"), "repeat_patterns": t("Repeat offenders", "Wiederholer"),
    "stories_done": t("Stories done", "Stories fertig"), "stories_total": t("Stories", "Stories gesamt"),
    "criteria_done": t("Acceptance criteria met", "Akzeptanzkriterien erfüllt"), "criteria_total": t("Acceptance criteria", "Akzeptanzkriterien gesamt"),
    "ddrs": "DDRs", "ddrs_superseded": t("DDRs superseded", "DDRs ersetzt"), "hours_clock": t("Hours, wall clock", "Stunden Wanduhr"),
    "hours_active": t("Hours, designer active", "Stunden Designer aktiv"), "threads_per_active_hour": t("Threads per active hour", "Threads je aktiver Stunde")}
LABEL.update({f"cause_{k}_pct": f"{k} {v}, %" for k, v in CODES.items()})


def fmt(v):
    return "–" if v is None else str(v).replace(".", DECIMAL)


def cell(s, n=70):
    s = " ".join(str(s).split()).replace("|", "/")
    return s if len(s) <= n else s[:n - 1] + "…"


before = {}
if compare:
    text = compare.read_text(encoding="utf-8") if compare.is_file() else sys.exit(f"{compare}: " + t("file missing", "Datei fehlt"))
    block = re.search(r"<!-- retro-data:start.*?-->(.*?)<!-- retro-data:end -->", text, re.S)
    if not block:
        sys.exit(f"{compare}: " + t("no retro-data block", "kein retro-data-Block"))
    before = dict(re.findall(r"(?m)^\| `(\w+)` \| [^|]* \| ([^|]*?) \|", block.group(1)))

o = ["# " + t("Retro data", "Retro-Daten") + f" – {pathlib.Path.cwd().name}", "",
     t("Generated by", "Erzeugt von") + f" `retro-data.py` · P# = pinpoint, F# = Figma · {t('sources', 'Quellen')}: {', '.join(files) or '–'}", "",
     "<!-- retro-data:start v1 -->", "",
     "| Key | " + t("Metric | Value |", "Kennzahl | Wert |") + (t(" Before |", " Davor |") if compare else ""), "|---|---|---|" + ("---|" if compare else "")]
o += [f"| `{k}` | {LABEL[k]} | {fmt(v)} |" + (f" {before.get(k, '–')} |" if compare else "") for k, v in M.items()]
o += ["", "<!-- retro-data:end -->", ""]


def table(title, head, rows):
    if rows:
        o.extend(["## " + title, "", "| " + " | ".join(head) + " |", "|" + "---|" * len(head)])
        o.extend("| " + " | ".join(map(str, r)) + " |" for r in rows)
        o.append("")




N = t("Threads", "Threads")
table(t("Types", "Typen"), [t("Type", "Typ"), N], collections.Counter(x["type"] for x in designer).most_common())
table(t("Most rounds", "Meiste Runden"), ["Thread", t("Rounds", "Runden"), t("Place", "Ort"), t("Comment", "Kommentar"), t("References", "Verweise")],
      [(name(x), x["rounds"], cell(x["where"], 40), cell(x["text"]), ", ".join(x["refs"]) or "–")
       for x in sorted(done, key=lambda x: -x["rounds"])[:10] if x["rounds"] > 1])
places = collections.defaultdict(list)
for x in designer:
    places[x["where"]].append(x)
table(t("Hot spots (≥ 3 threads at one place)", "Brennpunkte (≥ 3 Threads an einer Stelle)"), [t("Place", "Ort"), N, t("Numbers", "Nummern")],
      [(cell(k, 50), len(v), ", ".join(name(x) for x in v[:12]) + (" …" if len(v) > 12 else ""))
       for k, v in sorted(places.items(), key=lambda kv: -len(kv[1])) if len(v) > 2 and k != "?"])
table(t("Repeat offenders", "Wiederholer"), [t("Pattern", "Muster"), N, t("Numbers", "Nummern")],
      [(cell(k), n, ", ".join(name(x) for x in designer if x["pattern"] == k)) for k, n in sorted(patterns.items(), key=lambda kv: -kv[1])])
table("Stories", ["Story", "Status", t("Criteria", "Kriterien"), t("Threads naming it", "Threads mit Verweis"), t("Rounds", "Runden")],
      [(f"{s['id']} {cell(s['title'], 50)}", s["status"], f"{s['done']}/{s['total']}", s["threads"], s["rounds"]) for s in stories])
if NOTES.exists():
    notes = [l for l in NOTES.read_text(encoding="utf-8").splitlines() if l.startswith("- ")]
    if notes:
        o += ["## " + t("Notes from the sessions", "Notizen aus den Sessions"), "", *notes, ""]
if designer and len(done) < 0.8 * len(designer):
    o += [t(f"> Rounds and first pass rest on {len(done)} of {len(designer)} threads; the others show no recognisable delivery (export made before the replies, or a question).",
            f"> Runden und erster Anlauf beruhen auf {len(done)} von {len(designer)} Threads; die übrigen zeigen keine erkennbare Umsetzung (Export vor den Antworten gezogen, oder eine Frage)."), ""]
missing = len(designer) - len(coded)
if missing:
    o += [t(f"> {missing} threads without a cause: `--init`, then fill in the code in `{CAUSES}`.",
            f"> {missing} Threads ohne Ursache: `--init`, dann den Code in `{CAUSES}` eintragen."), ""]
if not threads:
    print(t("No comment exports found in reviews/.", "Keine Kommentar-Exporte in reviews/ gefunden."), file=sys.stderr)

report = "\n".join(o)
print(report)
if args.out:
    pathlib.Path(args.out).write_text(report, encoding="utf-8")
    print(f"→ {args.out}", file=sys.stderr)
