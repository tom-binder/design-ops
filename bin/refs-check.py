#!/usr/bin/env python3
"""design-ops: check and fill thumbnails in reference tables (FB-009.1; column identifier „Image“, German alias „Bild“, FB-013).

Prüft jede Tabellenzeile mit einer ID wie M01, R03 (Moodboard `refs.md`, Recherche `screens.md`):
  - Spalte „Bild“ enthält mindestens ein Bild  ![ID|120](files/…)  oder  ![[files/…|120]]
  - jede eingebettete Datei existiert (relativ zur Markdown-Datei)
  - Dateien in files/, deren Name mit einer ID beginnt, aber nirgends eingebettet sind (Hinweis)
--fix: leere Bild-Zellen aus files/<ID>[a-z]-*.{png,jpg,jpeg,webp,gif} füllen (bis MAX_THUMBS je Zeile).

Aufruf: refs-check.py <datei.md> [weitere.md …] [--fix] [--width 120]
Exit-Code 1, wenn nach dem Lauf Zeilen ohne Bild oder fehlende Dateien bleiben.
"""
import argparse, os, re, sys
import pathlib as _pl, sys as _sys; _sys.path.insert(0, str(_pl.Path(__file__).resolve().parent))
from dops_i18n import t
IMAGE_COLS = ("Image", "Bild")

IMG_EXT = (".png", ".jpg", ".jpeg", ".webp", ".gif")
MAX_THUMBS = 4
ID = re.compile(r"^[A-Z]{1,3}\d{2,3}$")
EMBED = re.compile(r"!\[[^\]]*\]\(([^)\s]+)\)|!\[\[([^\]|\\]+)")

def cells(line):
    s = line.strip()
    if not (s.startswith("|") and s.endswith("|")):
        return None
    # an „|“ trennen, aber „\|“ (Breitenangabe im Bild) erhalten
    return [c.strip() for c in re.split(r"(?<!\\)\|", s[1:-1])]

def check(path, fix, width):
    base = os.path.dirname(os.path.abspath(path))
    files_dir = os.path.join(base, "files")
    on_disk = sorted(f for f in os.listdir(files_dir) if f.lower().endswith(IMG_EXT)) if os.path.isdir(files_dir) else []
    lines = open(path, encoding="utf-8").read().split("\n")
    col, problems, fixed, used = None, [], 0, set()
    for i, line in enumerate(lines):
        c = cells(line)
        if c is None:
            col = None if not line.strip().startswith("|") else col
            continue
        if "ID" in c and any(x in c for x in IMAGE_COLS):
            col = next(c.index(x) for x in IMAGE_COLS if x in c); idc = c.index("ID"); continue
        if col is None or set("".join(c)) <= set("-: "):
            continue
        rid = c[idc] if idc < len(c) else ""
        if not ID.match(rid):
            continue
        refs = [a or b for a, b in EMBED.findall(c[col])] if col < len(c) else []
        if not refs and fix:
            cand = [f for f in on_disk if re.match(rf"^{rid}[a-z]?[-_.]", f)][:MAX_THUMBS]
            if cand:
                c[col] = " ".join(f"![{rid}\\|{width}](files/{f})" for f in cand)
                lines[i] = "| " + " | ".join(c) + " |"
                refs = [f"files/{f}" for f in cand]; fixed += 1
        if not refs:
            problems.append(f"{rid}: " + t("no image", "kein Bild"))
        for r in refs:
            used.add(os.path.normpath(os.path.join(base, r)))
            if not os.path.exists(os.path.join(base, r)):
                problems.append(f"{rid}: " + t("file missing", "Datei fehlt") + f" – {r}")
    if fixed:
        open(path, "w", encoding="utf-8").write("\n".join(lines))
    unused = [f for f in on_disk if ID.match(re.split(r"[a-z]?[-_.]", f, 1)[0] or "") and os.path.normpath(os.path.join(files_dir, f)) not in used]
    return problems, fixed, unused

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+"); ap.add_argument("--fix", action="store_true"); ap.add_argument("--width", type=int, default=120)
    a = ap.parse_args()
    bad = 0
    for f in a.files:
        problems, fixed, unused = check(f, a.fix, a.width)
        print(f"{f}: {'OK' if not problems else str(len(problems)) + t(' problem(s)', ' Problem(e)')}" + (t(f", {fixed} row(s) filled", f", {fixed} Zeile(n) ergänzt") if fixed else ""))
        for p in problems: print("  ✗ " + p)
        for u in unused: print("  · " + t("not embedded", "nicht eingebettet") + ": files/" + u)
        bad += len(problems)
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
