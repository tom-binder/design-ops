#!/usr/bin/env python3
"""design-ops: check prerequisites and set up missing skills/MCP servers (FB-012). Output in docs_language (FB-013).

Tool as in bin/dops-start: DOPS_AGENT, else ~/.config/design-ops/agent (dops-config.py), else „claude“ (claude · agy).
Checks: python3, PyYAML, git · dops skills in the tool's skill folder · Figma MCP server · Figma skills (Claude Code)
        · Figma token for figma-comments.py (hint only, never created automatically).

Usage:
  dops-doctor.py                       report for all prerequisites (exit 1 if a required one is missing)
  dops-doctor.py --skill dops-review   only what this skill needs
  dops-doctor.py --fix                 set up what is missing – asks per item (y/N); own skills without asking
  dops-doctor.py --fix --only figma-mcp --yes
                                       without asking (for agents, AFTER the user agreed in chat)
  dops-doctor.py --json                machine-readable result
  dops-doctor.py --start               for dops-start: at most once per 24 h, silent when everything is there
Consent rule: own skills (symlinks, reversible) without asking; MCP servers and plugins only after "y" or --yes;
tokens/secrets never – the command to run yourself is shown instead.
"""
import argparse, hashlib, importlib.util, json, os, pathlib, re, shutil, subprocess, sys, sysconfig, time
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from dops_i18n import t as _t

ROOT = pathlib.Path(__file__).resolve().parent.parent
HOME = pathlib.Path.home()
CFG = HOME / ".config" / "design-ops"
FIGMA_URL = "https://mcp.figma.com/mcp"
GLOBAL_SKILL_DIRS = {"claude": HOME / ".claude" / "skills", "agy": HOME / ".gemini" / "config" / "skills"}
VENDORED = (ROOT / "vendor.json").exists()   # project copy .design-ops (FB-017): skills are linked in the project, not globally
IN_SYSTEM = not VENDORED and pathlib.Path.cwd().resolve() == ROOT   # maintenance session: the repo links its own two skills
_base = ROOT.parent if VENDORED else ROOT
SKILL_DIRS = {"claude": _base / ".claude" / "skills", "agy": _base / ".agents" / "skills"} if VENDORED or IN_SYSTEM else GLOBAL_SKILL_DIRS

MAC = sys.platform == "darwin"
# Python managed by the system package manager (PEP 668): pip is refused there, the package comes from the distribution
MANAGED = (pathlib.Path(sysconfig.get_path("stdlib")) / "EXTERNALLY-MANAGED").exists()


def pkg(mac, **names):
    """Install command for this system; names per package manager, default = apt name."""
    if MAC:
        return mac
    for tool, cmd in (("apt", "sudo apt install"), ("dnf", "sudo dnf install"), ("pacman", "sudo pacman -S"), ("zypper", "sudo zypper install"), ("apk", "sudo apk add")):
        if shutil.which(tool):
            return f"{cmd} {names.get(tool, names['apt'])}"
    return _t(f"install with your package manager: {names['apt']}", f"mit dem Paketmanager installieren: {names['apt']}")


# Welche Skills was brauchen (Pflicht = ohne geht der Skill nicht)
NEEDS = {
    "dops-wireframe": ["figma-mcp", "figma-skills", "pinpoint"], "dops-critique": ["figma-mcp", "figma-token", "pinpoint"],
    "dops-review": ["figma-mcp", "figma-token", "figma-skills", "pinpoint"], "dops-moodboard": [], "dops-keyscreens": ["figma-mcp", "figma-token", "figma-skills", "pinpoint"], "dops-grill": ["github"],
    "dops-retro": ["figma-token"], "dops-research": [],
}
BASE = ["python3", "pyyaml", "git", "dops-skills"] + (["dops-global"] if (pathlib.Path(__file__).resolve().parent.parent / "vendor.json").exists() else [])


def agent():
    a = os.environ.get("DOPS_AGENT") or ((CFG / "agent").read_text().strip() if (CFG / "agent").exists() else "")
    a = a or "claude"
    return "agy" if a in ("agy", "app:Antigravity") else ("claude" if a == "claude" else a)


def run(cmd, timeout=60, env=None):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, env=env)
        return r.returncode, (r.stdout or "") + (r.stderr or "")
    except (OSError, subprocess.TimeoutExpired) as e:
        return 1, str(e)


def own_skills():
    if IN_SYSTEM:
        return ["dops-improve", "dops-retro"]
    return sorted(p.name for p in (ROOT / "skills").iterdir() if (p / "SKILL.md").exists())


# ---- Prüfungen: liefern (ok, detail) -------------------------------------------------------------
def chk_cli(name):
    return lambda ag: (bool(shutil.which(name)), shutil.which(name) or _t("not in PATH", "nicht im PATH"))


def chk_pyyaml(ag):
    ok = importlib.util.find_spec("yaml") is not None
    return ok, sys.executable + ("" if ok else _t(" – module yaml missing (ddr-index.py, check-md.py)", " – Modul yaml fehlt (ddr-index.py, check-md.py)"))


def chk_skills(ag):
    d = SKILL_DIRS.get(ag)
    if not d:
        return False, _t(f"skill folder for “{ag}” unknown – pass DOPS_SKILL_DIRS to install.sh", f"Skill-Ordner für „{ag}“ unbekannt – DOPS_SKILL_DIRS an install.sh übergeben")
    missing = [s for s in own_skills() if not (d / s / "SKILL.md").exists()]
    return not missing, f"{d}" + ((_t(" – missing: ", " – fehlt: ") + ', '.join(missing)) if missing else "")


def chk_global_skills(ag):
    """Project copy only: global skills of the same name win over project skills (Claude Code) – versions would mix."""
    d = GLOBAL_SKILL_DIRS.get(ag)
    if not VENDORED or not d:
        return True, "–"
    both = [s for s in own_skills() if (d / s / "SKILL.md").exists()]
    return not both, f"{d}" + (_t(f" – {len(both)} global dops skills hide this project's version", f" – {len(both)} globale dops-Skills verdecken die Version dieses Projekts") if both else "")


def chk_figma_mcp(ag):
    if ag == "claude":
        if not shutil.which("claude"):
            return False, "claude " + _t("not in PATH", "nicht im PATH")
        code, out = run(["claude", "mcp", "list"], timeout=90)
        return "mcp.figma.com" in out, "claude mcp list" + ("" if "mcp.figma.com" in out else _t(" – no Figma server", " – kein Figma-Server"))
    if ag == "agy":
        f = HOME / ".gemini" / "config" / "mcp_config.json"
        txt = f.read_text(encoding="utf-8") if f.exists() else ""
        return "mcp.figma.com" in txt, str(f) + ("" if "mcp.figma.com" in txt else _t(" – no Figma server", " – kein Figma-Server"))
    return False, _t(f"not checkable for “{ag}” – add Figma MCP ({FIGMA_URL}) in the tool", f"für „{ag}“ nicht prüfbar – Figma-MCP ({FIGMA_URL}) im Werkzeug einrichten")


def chk_figma_skills(ag):
    if ag != "claude":
        return True, _t("via the Figma MCP server resources (skill://figma/…)", "über die Ressourcen des Figma-MCP-Servers (skill://figma/…)")
    d = HOME / ".claude"
    found = any(d.glob("skills/figma-use/SKILL.md")) or any(d.glob("plugins/**/skills/figma-use/SKILL.md"))
    return found, "figma-use " + (_t("found", "gefunden") if found else _t("missing (plugin figma)", "fehlt (Plugin figma)"))


def chk_token(ag):
    if os.environ.get("FIGMA_PAT"):
        return True, "FIGMA_PAT gesetzt"
    if not MAC:
        return False, "FIGMA_PAT " + _t("not set", "nicht gesetzt")
    code, _ = run(["security", "find-generic-password", "-s", "figma-pat"], timeout=10)
    return code == 0, _t("keychain “figma-pat” ", "Schlüsselbund „figma-pat“ ") + (_t("present", "vorhanden") if code == 0 else _t("missing", "fehlt"))


# ---- Einrichten: Liste von Befehlen oder None (= nur Hinweis) ------------------------------------
def fix_skills(ag):
    env = dict(os.environ)
    if ag not in SKILL_DIRS:
        return None
    if VENDORED:
        return [[sys.executable, str(ROOT / "bin" / "dops-vendor.py"), "--links"]], env
    if IN_SYSTEM:   # tracked links – restore them instead of creating global ones
        return [["git", "-C", str(ROOT), "checkout", "--", ".claude/skills", ".agents/skills"]], env
    if ag == "agy":
        env["DOPS_SKILL_DIRS"] = str(SKILL_DIRS["agy"])
    return [["bash", str(ROOT / "install.sh")]], env


def fix_figma_mcp(ag):
    if ag == "claude":
        return [["claude", "mcp", "add", "--transport", "http", "--scope", "user", "figma", FIGMA_URL]], None
    if ag == "agy" and shutil.which("agy"):
        return [["agy", "mcp", "add", "--type", "http", "figma", FIGMA_URL]], None
    if ag == "agy":   # ohne CLI (nur App/IDE): Eintrag direkt in mcp_config.json (Format laut Antigravity-Doku)
        return [[sys.executable, str(pathlib.Path(__file__).resolve()), "--add-agy-figma"]], None
    return None


def add_agy_figma():
    f = HOME / ".gemini" / "config" / "mcp_config.json"
    data = json.loads(f.read_text(encoding="utf-8") or "{}") if f.exists() else {}
    if f.exists():
        f.with_suffix(".json.bak").write_text(f.read_text(encoding="utf-8"), encoding="utf-8")
    data.setdefault("mcpServers", {}).setdefault("figma", {"serverUrl": FIGMA_URL})
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Figma-MCP in {f} eingetragen (Sicherung: {f.name}.bak) – Antigravity neu starten und bei Figma anmelden.")


def fix_figma_skills(ag):
    return ([["claude", "plugin", "install", "figma@claude-plugins-official"]], None) if ag == "claude" else None


PINPOINT_SRC = os.environ.get("DOPS_PINPOINT_SRC") or (str(HOME / "Projekte" / "pinpoint") if (HOME / "Projekte" / "pinpoint" / "package.json").exists()
                                                         else "github:tom-binder/pinpoint")


def chk_pinpoint(ag):
    if not shutil.which("pinpoint"):
        return False, _t("pinpoint not installed", "pinpoint nicht installiert")
    code, out = run(["npm", "ls", "-g", "pinpoint", "--depth=0"])
    ver = re.search(r"pinpoint@([\d.]+)", out or "")
    return True, "pinpoint " + (ver.group(1) if ver else "?")


def fix_pinpoint(ag):
    return ([["npm", "install", "-g", PINPOINT_SRC]], None) if shutil.which("npm") else None


def chk_github(ag):
    if not shutil.which("gh"):
        return False, _t("gh not installed", "gh nicht installiert")
    code = subprocess.run(["gh", "auth", "status"], capture_output=True).returncode
    return code == 0, _t("gh signed in", "gh angemeldet") if code == 0 else _t("gh not signed in", "gh nicht angemeldet")


ITEMS = {
    "python3": dict(titel="Python 3", pflicht=True, check=chk_cli("python3"), fix=None, frage=False,
                    hinweis=pkg("xcode-select --install", apt="python3", pacman="python")),
    "pyyaml": dict(titel="PyYAML", pflicht=False, check=chk_pyyaml, frage=True,
                   fix=None if MANAGED else (lambda ag: ([[sys.executable, "-m", "pip", "install", "--user", "pyyaml"]], None)),
                   hinweis=pkg("brew install pyyaml", apt="python3-yaml", dnf="python3-pyyaml", pacman="python-yaml", zypper="python3-PyYAML", apk="py3-yaml") if MANAGED
                           else "pip3 install --user pyyaml"),
    "git": dict(titel="Git", pflicht=True, check=chk_cli("git"), fix=None, frage=False, hinweis=pkg("xcode-select --install", apt="git")),
    "dops-skills": dict(titel=_t("design-ops skills", "design-ops-Skills"), pflicht=True, check=chk_skills, fix=fix_skills, frage=False,
                        hinweis=f"python3 {ROOT / 'bin' / 'dops-vendor.py'} --links" if VENDORED else str(ROOT / "install.sh")),
    "dops-global": dict(titel=_t("No conflicting global dops skills", "Keine globalen dops-Skills im Weg"), pflicht=False, check=chk_global_skills, fix=None, frage=False,
                        hinweis=_t("once no older project needs them: in the design-ops repo run ./install.sh --unlink",
                                   "sobald kein älteres Projekt sie braucht: im design-ops-Repo ./install.sh --unlink ausführen")),
    "figma-mcp": dict(titel=_t("Figma MCP server", "Figma-MCP-Server"), pflicht=True, check=chk_figma_mcp, fix=fix_figma_mcp, frage=True,
                      hinweis=_t(f"add Figma MCP ({FIGMA_URL}) in the tool; then sign in to Figma in the agent", f"Figma-MCP ({FIGMA_URL}) im Werkzeug hinzufügen; danach im Agenten bei Figma anmelden")),
    "figma-skills": dict(titel=_t("Figma skills (figma-use …)", "Figma-Skills (figma-use …)"), pflicht=False, check=chk_figma_skills, fix=fix_figma_skills,
                         frage=True, hinweis="claude plugin install figma@claude-plugins-official"),
    "figma-token": dict(titel=_t("Figma token (comments)", "Figma-Token (Kommentare)"), pflicht=False, check=chk_token, fix=None, frage=False,
                        hinweis=_t("run yourself: ", "selbst ausführen: ") + ("security add-generic-password -s figma-pat -a figma -w   " if MAC else _t("set the environment variable FIGMA_PAT   ", "Umgebungsvariable FIGMA_PAT setzen   ")) +
                                "(token: Figma → Settings → Security → Personal access tokens)"),
    "pinpoint": dict(titel=_t("pinpoint (comments on coded designs)", "pinpoint (Kommentare auf Code-Designs)"), pflicht=False, check=chk_pinpoint,
                     fix=fix_pinpoint, frage=True, hinweis="npm install -g " + PINPOINT_SRC + _t("   (source: DOPS_PINPOINT_SRC)", "   (Quelle: DOPS_PINPOINT_SRC)")),
    "github": dict(titel=_t("GitHub CLI (project remote)", "GitHub-CLI (Projekt-Remote)"), pflicht=False, check=chk_github,
                   fix=None, frage=False, hinweis=_t("run yourself: ", "selbst ausführen: ") + pkg("brew install gh", apt="gh", pacman="github-cli", apk="github-cli") + " && gh auth login"),
}


def ask(q):
    if not sys.stdin.isatty():
        return False
    return input(q + _t(" [y/N] ", " [j/N] ")).strip().lower() in ("j", "ja", "y", "yes")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--skill"); ap.add_argument("--only", action="append")
    ap.add_argument("--fix", action="store_true"); ap.add_argument("--yes", action="store_true")
    ap.add_argument("--json", action="store_true"); ap.add_argument("--start", action="store_true")
    ap.add_argument("--agent"); ap.add_argument("--add-agy-figma", action="store_true", help=argparse.SUPPRESS)
    a = ap.parse_args()
    if a.add_agy_figma:
        add_agy_figma(); return 0
    ag = a.agent or agent()

    # per project copy its own stamp, otherwise one project's OK would skip the check in the next one
    own = "-" + hashlib.sha256(str(ROOT).encode()).hexdigest()[:8] if VENDORED or IN_SYSTEM else ""
    stamp = CFG / f"doctor-ok-{ag.replace(':', '_')}{own}"
    if a.start and stamp.exists() and time.time() - stamp.stat().st_mtime < 86400:
        return 0
    ids = a.only or (BASE + NEEDS.get(a.skill, []) if a.skill else [i for i in ITEMS if VENDORED or i != "dops-global"])
    if a.start:
        ids = BASE + ["figma-mcp"]
        a.fix = True

    res = []
    for i in ids:
        it = ITEMS[i]
        ok, detail = it["check"](ag)
        if not ok and a.fix and it["fix"]:
            plan = it["fix"](ag)
            if plan and (not it["frage"] or a.yes or ask(_t(f"{it['titel']} missing ({ag}). Set up with “{' '.join(plan[0][0])}”?", f"{it['titel']} fehlt ({ag}). Einrichten mit „{' '.join(plan[0][0])}“?"))):
                for cmd in plan[0]:
                    code, out = run(cmd, timeout=180, env=plan[1])
                    print(("  ✓ " if code == 0 else "  ✗ ") + " ".join(cmd) + ("" if code == 0 else "\n    " + out.strip()[:300]))
                ok, detail = it["check"](ag)
        res.append(dict(id=i, titel=it["titel"], pflicht=it["pflicht"], ok=ok, detail=detail,
                        hinweis=None if ok else it["hinweis"]))

    bad = [r for r in res if not r["ok"] and r["pflicht"]]
    if a.json:
        print(json.dumps(dict(agent=ag, ok=not bad, items=res), ensure_ascii=False, indent=2))
    elif not (a.start and not [r for r in res if not r["ok"]]):
        print(_t(f"design-ops · prerequisites for “{ag}”", f"design-ops · Voraussetzungen für „{ag}“") + (f" · Skill {a.skill}" if a.skill else ""))
        for r in res:
            mark = "✓" if r["ok"] else ("✗" if r["pflicht"] else "·")
            print(f"  {mark} {r['titel']}: {r['detail']}" + (f"\n      → {r['hinweis']}" if r["hinweis"] else ""))
    if not bad and a.start:
        CFG.mkdir(parents=True, exist_ok=True); stamp.touch()
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
