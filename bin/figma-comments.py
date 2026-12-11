#!/usr/bin/env python3
"""design-ops: Figma-Kommentare lesen, beantworten, anlegen (Figma REST API).

Token: Umgebungsvariable FIGMA_PAT, sonst macOS-Schlüsselbund (Dienst "figma-pat").
File-Key: --file-key, sonst design/figma/state.json → fileKey im aktuellen Projektordner.

Befehle:
  list   [--out DATEI.md] [--json DATEI.json] [--all]   offene Kommentare als Markdown (Standard: nur offene)
  reply  --comment-id ID --message TEXT                 im Thread antworten
  post   --node-id 1:23 [--frame-id 1:2] --message TEXT neuen Kommentar an einem Element anlegen
         Mit --frame-id (Screen-Frame, der das Element enthält) wird der Pin am Screen verankert
         und per Offset auf das Element gesetzt – zuverlässig sichtbar direkt am Element.
Nummer: „# Figma“ ist die Kommentar-Nummer, die Figma selbst anzeigt (order_id) – in Chat, Triage und
Review-Log immer diese Nummer verwenden (FB-009.4).
Hinweis: Die REST API kann Kommentare nicht auflösen – das macht ein Mensch in Figma.
"""
import argparse, json, os, re, subprocess, sys, urllib.parse, urllib.request
import pathlib as _pl, sys as _sys; _sys.path.insert(0, str(_pl.Path(__file__).resolve().parent))
from dops_i18n import t, PY_DATE
_t = t
from collections import defaultdict
from datetime import datetime

API = "https://api.figma.com/v1"
# Prefixes follow the shared comment schema pinpoint/1 (pinpoint repo, schema/SCHEMA.md; FB-016):
# designer „D:“, „d!:“, „?:“, also word aliases „design:“, „ux!:“, „content:“, „frage:“ …; AI findings „[AI-D]“, „[AI-L!]“
# (German alias „[KI-D]“); older form „[D]“, „[D!]“. Only known aliases count („E-Mail: …“ stays plain text).
SCHEMA = "pinpoint/1"
TYPES = {  # canonical → aliases (first = short code); keep in sync with pinpoint src/schema.js
    "design": ["D", "ux", "gestaltung"], "content": ["C", "text", "copy", "inhalt"], "logic": ["L", "logik"],
    "decision": ["E", "dec", "entscheidung"], "question": ["?", "Q", "frage"], "bug": ["B", "fehler"],
    "a11y": ["A", "barrierefreiheit"], "idea": ["I", "idee"], "manual": ["M", "manuell"],
}
ALIAS = {a.lower(): k for k, al in TYPES.items() for a in [k] + al}
BRACKET = re.compile(r"^\s*\[(?P<ki>(?:AI|KI)-)?(?P<typ>[A-Za-z?]+)(?P<blocker>!)?\]\s*")
COLON = re.compile(r"^\s*(?P<typ>[A-Za-zÄÖÜäöü?][\wÄÖÜäöüß]*|\?)(?P<blocker>!)?\s?:\s*")
TYP = {"design": t("Design"), "content": t("Content", "Inhalt"), "logic": t("Logic", "Logik"), "decision": t("Decision", "Entscheidung"),
       "question": t("Question", "Frage"), "bug": t("Bug", "Fehler"), "a11y": t("Accessibility", "Barrierefreiheit"),
       "idea": t("Idea", "Idee"), "manual": t("Manually changed", "Manuell geändert")}

def token():
    t = os.environ.get("FIGMA_PAT")
    if t:
        return t.strip()
    try:
        return subprocess.run(["security", "find-generic-password", "-s", "figma-pat", "-w"],
                              check=True, capture_output=True, text=True).stdout.strip()
    except Exception:
        sys.exit("Kein Token: FIGMA_PAT setzen oder im Schlüsselbund (Dienst 'figma-pat') hinterlegen.")

def file_key(arg):
    if arg:
        return arg
    p = os.path.join("design", "figma", "state.json")
    if os.path.exists(p):
        k = json.load(open(p, encoding="utf-8")).get("fileKey")
        if k:
            return k
    sys.exit("Kein File-Key: --file-key angeben oder im Projektordner mit design/figma/state.json starten.")

def call(method, path, body=None):
    req = urllib.request.Request(API + path, method=method,
                                 headers={"X-Figma-Token": token(), "Content-Type": "application/json"},
                                 data=json.dumps(body).encode() if body is not None else None)
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.loads(r.read() or b"{}")
    except urllib.error.HTTPError as e:
        sys.exit(f"Figma API {e.code}: {e.read().decode(errors='replace')[:400]}")

def node_names(key, ids):
    names = {}
    ids = sorted(i for i in ids if i)
    for i in range(0, len(ids), 50):
        chunk = ids[i:i + 50]
        q = urllib.parse.urlencode({"ids": ",".join(chunk), "depth": 1})
        data = call("GET", f"/files/{key}/nodes?{q}").get("nodes", {}) or {}
        for nid, n in data.items():
            if n and n.get("document"):
                names[nid] = n["document"].get("name", "")
    return names

def parse(msg):
    msg = msg or ""
    for rx in (BRACKET, COLON):
        m = rx.match(msg)
        canon = m and ALIAS.get(m.group("typ").lower())
        if canon:
            return {"praefix": m.group(0).strip(), "typ": TYP[canon], "type": canon, "von_ki": bool(m.groupdict().get("ki")),
                    "blocker": bool(m.group("blocker")), "text": msg[m.end():].strip()}
    return {"praefix": "", "typ": t("no prefix", "ohne Präfix"), "type": None, "von_ki": False, "blocker": False, "text": msg.strip()}

def fmt_date(s):
    try:
        return datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone().strftime(PY_DATE + " %H:%M")
    except Exception:
        return s or ""

def build(comments, names, include_resolved):
    roots = [c for c in comments if not c.get("parent_id")]
    replies = defaultdict(list)
    for c in comments:
        if c.get("parent_id"):
            replies[c["parent_id"]].append(c)
    threads = []
    for r in sorted(roots, key=lambda c: c.get("created_at", "")):
        if r.get("resolved_at") and not include_resolved:
            continue
        meta = r.get("client_meta") or {}
        nid = meta.get("node_id") if isinstance(meta, dict) else None
        p = parse(r.get("message"))
        threads.append({
            "nr": r.get("order_id"), "id": r["id"], "node_id": nid, "node_name": names.get(nid, ""),
            "autor": (r.get("user") or {}).get("handle", ""), "datum": fmt_date(r.get("created_at")),
            "aufgeloest": bool(r.get("resolved_at")), **p,
            "antworten": [{"id": a["id"], "autor": (a.get("user") or {}).get("handle", ""),
                           "datum": fmt_date(a.get("created_at")), "text": (a.get("message") or "").strip()}
                          for a in sorted(replies.get(r["id"], []), key=lambda c: c.get("created_at", ""))],
        })
    return threads

def to_md(threads, key):
    out = [_t("# Figma comments – export ", "# Figma-Kommentare – Export ") + datetime.now().strftime(PY_DATE + ' %H:%M'), "",
           _t("File", "Datei") + f": https://www.figma.com/design/{key} · Threads: {len(threads)} · "
           f"Blocker: {sum(t['blocker'] for t in threads)} · " + _t("from AI", "von KI") + f": {sum(t['von_ki'] for t in threads)}", "",
           _t("| # Figma | ID | Prefix | Type | Element | Author | Date | Replies | Excerpt |",
              "| # Figma | ID | Präfix | Typ | Element | Autor | Datum | Antworten | Kurztext |"), "|---|---|---|---|---|---|---|---|---|"]
    nr = lambda t: f"#{t['nr']}" if t.get("nr") not in (None, "") else "#–"
    for t in threads:
        el = f"{t['node_name']} (`{t['node_id']}`)" if t["node_id"] else _t("– unpinned –", "– frei –")
        kurz = t["text"].replace("\n", " ").replace("|", "/")[:80]
        out.append(f"| {nr(t)} | `{t['id']}` | `{t['praefix'] or '–'}` | {t['typ']}{' · **Blocker**' if t['blocker'] else ''} | {el} | {t['autor']} | {t['datum']} | {len(t['antworten'])} | {kurz} |")
    out.append("")
    for t in threads:
        out += [f"## {nr(t)} `{t['praefix'] or '–'}` {t['typ']} – " + _t("comment", "Kommentar") + f" `{t['id']}`", "",
                f"- **Element:** {t['node_name'] or '–'} (`{t['node_id'] or '–'}`)",
                _t("- **Author / date:** ", "- **Autor / Datum:** ") + f"{t['autor']} · {t['datum']}" + (_t(" · resolved", " · aufgelöst") if t['aufgeloest'] else ""), "", t["text"], ""]
        for a in t["antworten"]:
            out += [f"> **{a['autor']}** · {a['datum']} (`{a['id']}`)", ">", "> " + a["text"].replace("\n", "\n> "), ""]
    return "\n".join(out)

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--file-key")
    sub = ap.add_subparsers(dest="cmd", required=True)
    l = sub.add_parser("list"); l.add_argument("--out"); l.add_argument("--json"); l.add_argument("--all", action="store_true")
    l.add_argument("--from-json", help=argparse.SUPPRESS)
    r = sub.add_parser("reply"); r.add_argument("--comment-id", required=True); r.add_argument("--message", required=True)
    p = sub.add_parser("post"); p.add_argument("--node-id", required=True); p.add_argument("--message", required=True)
    p.add_argument("--frame-id", help="Screen-Frame als Anker; Offset wird aus den Bounding-Boxen berechnet")
    a = ap.parse_args()

    if a.cmd == "list":
        if a.from_json:  # Offline-Test
            raw = json.load(open(a.from_json, encoding="utf-8")); key = a.file_key or "TEST"; names = raw.get("_names", {})
        else:
            key = file_key(a.file_key)
            raw = call("GET", f"/files/{key}/comments?as_md=true")
            ids = {(c.get("client_meta") or {}).get("node_id") for c in raw.get("comments", []) if isinstance(c.get("client_meta"), dict)}
            names = node_names(key, ids) if ids else {}
        threads = build(raw.get("comments", []), names, a.all)
        md = to_md(threads, key)
        if a.out:
            os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True); open(a.out, "w", encoding="utf-8").write(md)
        if a.json:
            os.makedirs(os.path.dirname(a.json) or ".", exist_ok=True)
            json.dump(threads, open(a.json, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        if not a.out:
            print(md)
        else:
            print(f"{len(threads)} Threads → {a.out}" + (f", {a.json}" if a.json else ""))
    elif a.cmd == "reply":
        key = file_key(a.file_key)
        res = call("POST", f"/files/{key}/comments", {"message": a.message, "comment_id": a.comment_id})
        print(f"Antwort angelegt: {res.get('id')}")
    elif a.cmd == "post":
        key = file_key(a.file_key)
        anchor, off = a.node_id, {"x": 0, "y": 0}
        q = urllib.parse.urlencode({"ids": ",".join(filter(None, [a.node_id, a.frame_id])), "depth": 0})
        nodes = call("GET", f"/files/{key}/nodes?{q}").get("nodes", {}) or {}
        box = lambda i: ((nodes.get(i) or {}).get("document") or {}).get("absoluteBoundingBox")
        el = box(a.node_id)
        if el:  # Pin leicht ins Element, nicht auf die Ecke
            off = {"x": min(el["width"] / 2, 24), "y": min(el["height"] / 2, 12)}
        if a.frame_id and el and box(a.frame_id):
            fr = box(a.frame_id)
            anchor = a.frame_id
            off = {"x": round(el["x"] - fr["x"] + off["x"], 1), "y": round(el["y"] - fr["y"] + off["y"], 1)}
        res = call("POST", f"/files/{key}/comments",
                   {"message": a.message, "client_meta": {"node_id": anchor, "node_offset": off}})
        print(f"Kommentar angelegt: #{res.get('order_id', '–')} (ID {res.get('id')})")

if __name__ == "__main__":
    main()
