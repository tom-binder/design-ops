#!/usr/bin/env python3
"""design-ops: self-contained projects – put a versioned copy of the system into a project (FB-017).

Usage (in the design-ops repo):
  dops-vendor.py <project>             install or update <project>/.design-ops from this repo
Usage (in a project, script from .design-ops/bin/):
  dops-vendor.py --update [--from <path|git-url>]
                                       fetch the system (default: source recorded at install) and update this project
  dops-vendor.py --links               (re)create the skill links only
  dops-vendor.py --status              version, source, locally changed files (exit 1 if there are any)
Option --force: overwrite locally changed files in .design-ops (otherwise the update stops).

Layout: .design-ops/ (VERSION, README, skills, bin, knowledge, vendor.json) · .claude/skills/<skill> and
.agents/skills/<skill> → relative links into .design-ops/skills. Nothing is committed automatically.
Not copied: maintenance parts (dops-improve, release tools, feedback log, CHANGELOG).
"""
import argparse, datetime, hashlib, json, os, pathlib, re, shutil, subprocess, sys, tempfile
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from dops_i18n import t

ROOT = pathlib.Path(__file__).resolve().parent.parent
DIRNAME, MANIFEST = ".design-ops", "vendor.json"
PARTS = ("skills", "bin", "knowledge", "README.md", "README.de.md", "VERSION", "LICENSE")
EXCLUDE = ("skills/dops-improve/", "bin/dops-export-public.py", "bin/dops-new.py", "bin/readme-images.sh")
LINK_DIRS = (".claude/skills", ".agents/skills")   # Claude Code · Antigravity and other agents
VENDORED = (ROOT / MANIFEST).exists()


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def git(*a):
    r = subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else ""


def source_files():
    """Tracked files; new untracked files count too (not ignored ones)."""
    out = git("ls-files", "--cached", "--others", "--exclude-standard")
    rel = out.splitlines() if out else [str(p.relative_to(ROOT)) for p in ROOT.rglob("*") if "__pycache__" not in p.parts and p.name != ".DS_Store"]
    return sorted(f for f in rel if f.split("/")[0] in PARTS and not f.startswith(EXCLUDE) and (ROOT / f).is_file())


def source_url():
    """Remote without credentials; empty if there is none (a local path would not work for other people)."""
    return re.sub(r"^(https?://)[^/@]*@", r"\1", git("remote", "get-url", "origin"))


def read_manifest(home):
    f = home / MANIFEST
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}


def changed(home):
    """Files that differ from the installed state (edited, deleted or added by hand)."""
    files = read_manifest(home).get("files", {})
    out = [f for f, h in files.items() if not (home / f).is_file() or digest(home / f) != h]
    if files:
        out += [str(p.relative_to(home)) for p in home.rglob("*") if p.is_file() and "__pycache__" not in p.parts
                and p.name not in (MANIFEST, ".DS_Store") and str(p.relative_to(home)) not in files]
    return sorted(out)


def link(project):
    """Relative links per skill; real folders and foreign links stay untouched, dead own links are removed."""
    names = sorted(p.name for p in (project / DIRNAME / "skills").iterdir() if (p / "SKILL.md").exists())
    for d in LINK_DIRS:
        dest = project / d
        dest.mkdir(parents=True, exist_ok=True)
        prefix = os.path.relpath(project / DIRNAME / "skills", dest)
        for p in dest.iterdir():
            if p.is_symlink() and os.readlink(p).startswith(prefix + "/") and p.name not in names:
                p.unlink()
        for n in names:
            p, target = dest / n, f"{prefix}/{n}"
            if p.is_symlink() and os.readlink(p) == target:
                continue
            if p.is_symlink() or p.exists():
                print(t(f"  Skipped (already exists): {d}/{n}", f"  Übersprungen (existiert bereits): {d}/{n}")); continue
            p.symlink_to(target, target_is_directory=True)
    return names


def refresh_start(project):
    """Replace the generated start.command of 1.4.x (needed zsh); files changed by hand stay untouched."""
    f, tpl = project / "start.command", ROOT / "templates" / "project" / "start.command"
    if not f.is_file() or not tpl.is_file():
        return
    lines = f.read_text(encoding="utf-8").strip().splitlines()
    if len(lines) == 3 and lines[0] == "#!/bin/zsh -l" and lines[2] == 'exec "${0:A:h}/' + DIRNAME + '/bin/dops-start" "${0:A:h}"':
        f.write_text(tpl.read_text(encoding="utf-8").replace("{{DOPS_HOME}}", DIRNAME), encoding="utf-8")
        f.chmod(0o755)
        print(t("  start.command renewed (runs in any shell)", "  start.command erneuert (läuft in jeder Shell)"))


def stop_if_changed(home, force):
    diff = changed(home)
    if diff and not force:
        print(t(f"{len(diff)} file(s) in {DIRNAME} were changed locally – nothing updated:",
                f"{len(diff)} Datei(en) in {DIRNAME} wurden lokal geändert – nichts aktualisiert:"))
        print("\n".join("  " + f for f in diff[:20]))
        print(t("Keep them elsewhere or overwrite with --force.", "Anderswo sichern oder mit --force überschreiben."))
        sys.exit(1)


def install(project, force, source=None):
    if not project.is_dir():
        sys.exit(t(f"Project folder not found: {project}", f"Projektordner nicht gefunden: {project}"))
    if project == ROOT or ROOT in project.parents:
        sys.exit(t("The project must be outside the design-ops repo.", "Das Projekt muss außerhalb des design-ops-Repos liegen."))
    home = project / DIRNAME
    if home.exists() and not read_manifest(home):
        sys.exit(t(f"{home} exists but was not created by this script – please check.", f"{home} existiert, stammt aber nicht von diesem Skript – bitte prüfen."))
    stop_if_changed(home, force)
    old = read_manifest(home).get("version")
    # Build next to the target, then swap: an interrupted copy never leaves half a system behind.
    tmp = pathlib.Path(tempfile.mkdtemp(prefix=DIRNAME + "-new-", dir=str(project)))
    try:
        files = {}
        for f in source_files():
            dst = tmp / f
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / f, dst)
            dst.chmod(0o755 if os.access(ROOT / f, os.X_OK) else 0o644)
            files[f] = digest(dst)
        new = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
        meta = {"version": new, "source": source or source_url(), "commit": git("rev-parse", "--short", "HEAD"),
                "installed": datetime.date.today().isoformat(), "files": files}
        (tmp / MANIFEST).write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        tmp.chmod(0o755)
        if home.exists():
            shutil.rmtree(home)
        tmp.rename(home)
    finally:
        if tmp.exists():
            shutil.rmtree(tmp)
    names = link(project)
    refresh_start(project)
    print(t(f"design-ops {old + ' → ' if old else ''}{new} in {home} · {len(names)} skills linked",
            f"design-ops {old + ' → ' if old else ''}{new} in {home} · {len(names)} Skills verlinkt"))
    loader = project / "AGENTS.md"
    if not loader.exists() or DIRNAME not in loader.read_text(encoding="utf-8"):
        print(t(f"Note: AGENTS.md does not point to {DIRNAME} yet – set `$DOPS_HOME` = `{DIRNAME}` there and in start.command.",
                f"Hinweis: AGENTS.md verweist noch nicht auf {DIRNAME} – dort und in start.command `$DOPS_HOME` = `{DIRNAME}` setzen."))


def update(project, src, force):
    recorded = read_manifest(ROOT).get("source")
    src = src or recorded
    if not src:
        sys.exit(t("No source recorded – pass --from <path|git-url>.", "Keine Quelle vermerkt – --from <Pfad|Git-URL> angeben."))
    stop_if_changed(project / DIRNAME, force)
    local = pathlib.Path(src).expanduser()
    with tempfile.TemporaryDirectory() as tmp:
        if not local.is_dir():
            if src.startswith("-"):
                sys.exit(f"--from: {src}")
            print(t(f"Fetching {src} …", f"Hole {src} …"))
            local = pathlib.Path(tmp) / "design-ops"
            if subprocess.run(["git", "clone", "-q", "--depth", "1", "--", src, str(local)]).returncode:
                sys.exit(t("Fetch failed (access to the repo?).", "Abruf fehlgeschlagen (Zugriff auf das Repo?)."))
        script = local.resolve() / "bin" / "dops-vendor.py"
        if not script.exists():
            sys.exit(t(f"No design-ops ≥ 1.4.0 in {src}.", f"Kein design-ops ab 1.4.0 in {src}."))
        return subprocess.run([sys.executable, str(script), str(project)] + (["--force"] if force else []), cwd=str(project)).returncode


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("project", nargs="?")
    ap.add_argument("--update", action="store_true"); ap.add_argument("--from", dest="src")
    ap.add_argument("--links", action="store_true"); ap.add_argument("--status", action="store_true")
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args()
    if a.update or a.links or a.status:
        if not VENDORED:
            sys.exit(t(f"Only inside a project: python3 {DIRNAME}/bin/dops-vendor.py …", f"Nur im Projekt: python3 {DIRNAME}/bin/dops-vendor.py …"))
        project = ROOT.parent
        if a.update:
            return update(project, a.src, a.force)
        if a.links:
            print(t(f"{len(link(project))} skills linked", f"{len(link(project))} Skills verlinkt")); return 0
        m, diff = read_manifest(ROOT), changed(ROOT)
        print(f"design-ops {m.get('version')} ({m.get('commit') or '–'}) · {m.get('installed')} · {m.get('source') or '–'}")
        print(t(f"locally changed: {len(diff)}", f"lokal geändert: {len(diff)}") + "".join("\n  " + f for f in diff))
        return 1 if diff else 0
    if not a.project:
        ap.print_help(); return 2
    if VENDORED:
        sys.exit(t("Run this from the design-ops repo, not from a project copy.", "Bitte aus dem design-ops-Repo aufrufen, nicht aus einer Projektkopie."))
    install(pathlib.Path(a.project).expanduser().resolve(), a.force)
    return 0


if __name__ == "__main__":
    sys.exit(main())
