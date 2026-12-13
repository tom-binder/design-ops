#!/usr/bin/env python3
"""design-ops: language and location settings (FB-013).

Resolution order for each language key:
  1. project STATUS.md frontmatter (`language`, `chat_language`) in the current folder
  2. ~/.config/design-ops/config (key=value lines)
  3. operating-system language (macOS AppleLanguages, else $LANG), fallback en
`chat_language` defaults to `language`. `docs_language` = `language`.
`dops_home`: inside a project copy (.design-ops) always that copy, else config > $DOPS_HOME > this repo.

Usage:
  dops-config.py show [--json]        resolved values incl. date/number format and DOPS_HOME
  dops-config.py get <key>            one value (language, chat_language, docs_language, dops_home, agent, date_format …)
  dops-config.py set <key> <value>    write to ~/.config/design-ops/config  (keys: language, chat_language, dops_home, agent)
  dops-config.py unset <key>
Examples:  dops-config.py set language de-AT   ·   dops-config.py set chat_language en
"""
import json, os, pathlib, re, subprocess, sys

CFG_DIR = pathlib.Path.home() / ".config" / "design-ops"
CFG = CFG_DIR / "config"
ROOT = pathlib.Path(__file__).resolve().parent.parent
KEYS = ("language", "chat_language", "dops_home", "agent")

# date format, decimal separator, thousands separator, quotes – by language prefix (region first)
FORMATS = {
    "de": ("DD.MM.YYYY", ",", ".", "„…“"), "de-CH": ("DD.MM.YYYY", ".", "’", "«…»"),
    "en": ("YYYY-MM-DD", ".", ",", "“…”"), "en-US": ("MM/DD/YYYY", ".", ",", "“…”"), "en-GB": ("DD/MM/YYYY", ".", ",", "‘…’"),
    "fr": ("DD/MM/YYYY", ",", " ", "« … »"), "es": ("DD/MM/YYYY", ",", ".", "«…»"), "it": ("DD/MM/YYYY", ",", ".", "«…»"),
    "nl": ("DD-MM-YYYY", ",", ".", "“…”"), "pt": ("DD/MM/YYYY", ",", ".", "“…”"),
}


def read_cfg():
    d = {}
    if CFG.exists():
        for line in CFG.read_text(encoding="utf-8").splitlines():
            if "=" in line and not line.lstrip().startswith("#"):
                k, v = line.split("=", 1); d[k.strip()] = v.strip()
    agent_file = CFG_DIR / "agent"   # written by older instructions (FB-011)
    if "agent" not in d and agent_file.exists():
        d["agent"] = agent_file.read_text().strip()
    return d


def write_cfg(d):
    CFG_DIR.mkdir(parents=True, exist_ok=True)
    CFG.write_text("".join(f"{k}={v}\n" for k, v in d.items() if k != "agent") , encoding="utf-8")
    if "agent" in d:
        (CFG_DIR / "agent").write_text(d["agent"] + "\n")
    elif (CFG_DIR / "agent").exists():
        (CFG_DIR / "agent").unlink()


def project():
    p = pathlib.Path("STATUS.md")
    if not p.exists():
        return {}
    m = re.match(r"^---\n(.*?)\n---", p.read_text(encoding="utf-8"), re.S)
    out = {}
    for k in ("language", "chat_language"):
        mm = re.search(rf"^{k}:\s*\"?([A-Za-z-]*)\"?", m.group(1) if m else "", re.M)
        if mm and mm.group(1):
            out[k] = mm.group(1)
    return out


def system_lang():
    try:
        out = subprocess.run(["defaults", "read", "-g", "AppleLanguages"], capture_output=True, text=True, timeout=5).stdout
        m = re.search(r'"?([a-z]{2}(?:-[A-Za-z]{2,4})?(?:-[A-Z]{2})?)"?', out)
        if m:
            return m.group(1)
    except (OSError, subprocess.TimeoutExpired):
        pass
    lang = os.environ.get("LC_ALL") or os.environ.get("LANG") or ""
    m = re.match(r"([a-z]{2})(?:_([A-Z]{2}))?", lang)
    return (m.group(1) + ("-" + m.group(2) if m.group(2) else "")) if m else "en"


def resolve():
    cfg, prj = read_cfg(), project()
    lang = prj.get("language") or cfg.get("language") or system_lang()
    src = "project" if prj.get("language") else ("config" if cfg.get("language") else "system")
    chat = prj.get("chat_language") or cfg.get("chat_language") or lang
    base = lang.split("-")[0]
    region = "-".join(lang.split("-")[i] for i in (0, -1)) if "-" in lang else lang
    fmt = FORMATS.get(region) or FORMATS.get(base) or FORMATS["en"]
    # A project copy (.design-ops, FB-017) always uses itself – never the version a global setting points to.
    home = str(ROOT) if (ROOT / "vendor.json").exists() else (cfg.get("dops_home") or os.environ.get("DOPS_HOME") or str(ROOT))
    return {"language": lang, "language_source": src, "docs_language": lang, "chat_language": chat,
            "date_format": fmt[0], "decimal_separator": fmt[1], "thousands_separator": fmt[2], "quotes": fmt[3],
            "dops_home": home, "agent": os.environ.get("DOPS_AGENT") or cfg.get("agent") or "claude",
            "ai_language": "en"}


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__); return 0
    cmd = argv[0]
    if cmd == "show":
        r = resolve()
        if "--json" in argv:
            print(json.dumps(r, ensure_ascii=False, indent=2))
        else:
            for k, v in r.items():
                print(f"{k}: {v}")
        return 0
    if cmd == "get" and len(argv) == 2:
        r = resolve()
        if argv[1] not in r:
            sys.exit(f"unknown key: {argv[1]}")
        print(r[argv[1]]); return 0
    if cmd in ("set", "unset"):
        d = read_cfg()
        key = argv[1] if len(argv) > 1 else ""
        if key not in KEYS:
            sys.exit(f"key must be one of: {', '.join(KEYS)}")
        if cmd == "set":
            if len(argv) != 3:
                sys.exit("usage: set <key> <value>")
            if key.endswith("language") and not re.fullmatch(r"[a-z]{2}(-[A-Za-z]{2,4})?(-[A-Z]{2})?", argv[2]):
                sys.exit("language must be a BCP-47 tag like de, de-AT, en-US")
            d[key] = argv[2]
        else:
            d.pop(key, None)
        write_cfg(d)
        print(f"{key} = {d.get(key, '(unset)')}  → {CFG}"); return 0
    print(__doc__); return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
