#!/usr/bin/env python3
"""design-ops: generate the DDR overview and render DDR headers from frontmatter.

Usage:  ddr-index.py [docs/decisions] [--apply]
  without --apply : writes docs/decisions/README.md (overview) only
  with    --apply : also renders each DDR header between <!-- ddr-header:start --> and
                    <!-- ddr-header:end --> (inserted after the H1 if missing; old <!-- ddr-kopf:… --> markers are reused)
Source is the frontmatter only (id, title, date, status, area, affects, summary, supplements, supersedes;
German aliases bereich, betrifft, kurz, ergaenzt, ersetzt – FB-013). Reverse relations are computed.
Output text follows docs_language (dops-config.py). Never edit the overview by hand."""
import pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from dops_i18n import t as _t
try:
    import yaml
except ImportError:
    sys.exit(_t("PyYAML missing: pip3 install --user pyyaml", "PyYAML fehlt: pip3 install --user pyyaml"))

args = [a for a in sys.argv[1:] if not a.startswith("--")]
apply = "--apply" in sys.argv
d = pathlib.Path(args[0] if args else "docs/decisions")
START, END = "<!-- ddr-header:start -->", "<!-- ddr-header:end -->"
OLD_START, OLD_END = "<!-- ddr-kopf:start -->", "<!-- ddr-kopf:end -->"
ALIAS = {"bereich": "area", "betrifft": "affects", "kurz": "summary", "ergaenzt": "supplements", "ersetzt": "supersedes", "quelle": "source"}
ORDER = []   # optional fixed order of areas; otherwise alphabetical
IDRE = re.compile(r"DDR-\d{3}")

def aslist(v):
    if v is None: return []
    return v if isinstance(v, list) else [v]

ddrs = []
for f in sorted(d.glob("DDR-*.md")):
    t = f.read_text(encoding="utf-8")
    if not t.startswith("---"): continue
    fm = yaml.safe_load(t.split("---", 2)[1]) or {}
    for de, en in ALIAS.items():
        if de in fm and en not in fm: fm[en] = fm[de]
    fm["_file"], fm["_text"] = f, t
    fm["supplements"], fm["supersedes"], fm["affects"] = aslist(fm.get("supplements")), aslist(fm.get("supersedes")), aslist(fm.get("affects"))
    ddrs.append(fm)
byid = {x["id"]: x for x in ddrs}
for x in ddrs:
    x["supplemented_by"], x["superseded_by"] = [], []
PARTIAL = ("teil", "nur", "partial", "only")
for x in ddrs:
    for ref in x["supplements"]:
        for i in IDRE.findall(str(ref)):
            if i in byid: byid[i]["supplemented_by"].append(x["id"])
    for ref in x["supersedes"]:
        for i in IDRE.findall(str(ref)):
            if i in byid: byid[i]["superseded_by"].append(x["id"] + (_t(" (partly)", " (teilweise)") if any(p in str(ref).lower() for p in PARTIAL) else ""))

def link(i):
    x = byid.get(i)
    return f"[{i}]({x['_file'].name})" if x else i

def rel(x):
    parts = []
    for lab, key in ((_t("supplements", "ergänzt"), "supplements"), (_t("supersedes", "ersetzt"), "supersedes"),
                     (_t("supplemented by", "ergänzt durch"), "supplemented_by"), (_t("superseded by", "ersetzt durch"), "superseded_by")):
        vals = x[key]
        if vals:
            parts.append(lab + " " + ", ".join(IDRE.sub(lambda m: link(m.group(0)), str(v)) for v in vals))
    return " · ".join(parts) or "–"

def header(x, start=START, end=END):
    bet = ", ".join(f"`{b}`" for b in x["affects"]) or "–"
    return "\n".join([start, "", _t("| Status | Date | Area | Affects | Relation |", "| Status | Datum | Bereich | Betrifft | Beziehung |"), "|---|---|---|---|---|",
        f"| **{x.get('status','')}** | {x.get('date','')} | {x.get('area','–')} | {bet} | {rel(x)} |", "",
        _t("> **Summary:** ", "> **Kurz:** ") + str(x.get('summary','[TBD]')), "", end])

if apply:
    for x in ddrs:
        t = x["_text"]
        if START in t and END in t:
            block = header(x)
            t = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda m: block, t, flags=re.S)
        elif OLD_START in t and OLD_END in t:
            block = header(x, OLD_START, OLD_END)
            t = re.sub(re.escape(OLD_START) + r".*?" + re.escape(OLD_END), lambda m: block, t, flags=re.S)
        else:
            block = header(x)
            t = re.sub(r"(?m)^(# .+)$", lambda m: m.group(1) + "\n\n" + block, t, count=1)
        x["_file"].write_text(t, encoding="utf-8")

groups = {}
for x in ddrs: groups.setdefault(x.get("area") or _t("No area", "Ohne Bereich"), []).append(x)
keys = [k for k in ORDER if k in groups] + sorted(k for k in groups if k not in ORDER)
stat = {}
for x in ddrs: stat[x.get("status", "?")] = stat.get(x.get("status", "?"), 0) + 1
out = [_t("# Decisions (DDR) – overview", "# Entscheidungen (DDR) – Übersicht"), "",
       _t("> **Generated** by `$DOPS_HOME/bin/ddr-index.py` from the DDR frontmatter – do not edit by hand.",
          "> **Generiert** von `$DOPS_HOME/bin/ddr-index.py` aus dem Frontmatter der DDRs – nicht von Hand bearbeiten."), "",
       f"**{len(ddrs)} " + _t("decisions", "Entscheidungen") + "** · " + " · ".join(f"{k}: {v}" for k, v in sorted(stat.items())), "",
       _t("## By area", "## Nach Bereich"), ""]
for k in keys:
    out += [f"### {k}", "", _t("| DDR | Decision | Status | Date | Relation |", "| DDR | Entscheidung | Status | Datum | Beziehung |"), "|---|---|---|---|---|"]
    for x in sorted(groups[k], key=lambda y: y["id"]):
        out.append(f"| {link(x['id'])} | **{x.get('title','')}**<br>{x.get('summary','')} | {x.get('status','')} | {x.get('date','')} | {rel(x)} |")
    out.append("")
out += [_t("## Chronological", "## Chronologisch"), "", _t("| DDR | Title | Area | Status |", "| DDR | Titel | Bereich | Status |"), "|---|---|---|---|"]
for x in sorted(ddrs, key=lambda y: y["id"]):
    out.append(f"| {link(x['id'])} | {x.get('title','')} | {x.get('area','–')} | {x.get('status','')} |")
missing = [x["id"] for x in ddrs if not x.get("summary") or not x.get("area")]
if missing: out += ["", _t("> Incomplete (summary/area missing): ", "> Unvollständig (summary/area fehlt): ") + ", ".join(missing)]
(d / "README.md").write_text("\n".join(out) + "\n", encoding="utf-8")
print(f"{len(ddrs)} DDRs · " + _t("overview", "Übersicht") + f" → {d/'README.md'}" + (_t(" · headers updated", " · Köpfe aktualisiert") if apply else "") + (f" · " + _t("incomplete", "unvollständig") + f": {missing}" if missing else ""))
