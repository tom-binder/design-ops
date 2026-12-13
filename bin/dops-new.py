#!/usr/bin/env python3
"""design-ops: create a new, self-contained project from templates/project (FB-017, FB-018).

Usage: dops-new.py <project-slug> "<Project name>" [target folder]     (./new-project.sh calls this)
The project gets its own versioned copy of the system in .design-ops (bin/dops-vendor.py) and runs without this repo.
Env DOPS_NO_GIT=1: no git repository.
"""
import datetime, os, pathlib, shutil, subprocess, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from dops_i18n import t

ROOT = pathlib.Path(__file__).resolve().parent.parent
args = sys.argv[1:]
if len(args) not in (2, 3) or args[0].startswith("-") or not all(args):
    print(__doc__); sys.exit(2)
slug, name = args[:2]
target = pathlib.Path(args[2]).expanduser() if len(args) == 3 else ROOT.parent / slug
if target.exists():
    sys.exit(t(f"Already exists: {target}", f"Existiert bereits: {target}"))
shutil.copytree(ROOT / "templates" / "project", target, ignore=shutil.ignore_patterns(".DS_Store"))
values = {"{{PROJECT_NAME}}": name, "{{PROJECT_SLUG}}": slug, "{{DATE}}": f"{datetime.date.today():%d.%m.%Y}", "{{DOPS_HOME}}": ".design-ops"}
for f in target.rglob("*"):
    if f.is_file() and f.suffix in (".md", ".command"):
        text = new = f.read_text(encoding="utf-8")
        for k, v in values.items():
            new = new.replace(k, v)
        if new != text:
            f.write_text(new, encoding="utf-8")
if subprocess.run([sys.executable, str(ROOT / "bin" / "dops-vendor.py"), str(target)]).returncode:
    sys.exit(1)
print(t(f"Project created: {target}", f"Projekt angelegt: {target}"))
if not os.environ.get("DOPS_NO_GIT") and shutil.which("git"):
    git = lambda *a: subprocess.run(["git", "-C", str(target), *a], capture_output=True, text=True)
    git("init", "-q"); git("add", "-A")
    r = git("commit", "-qm", f"Projekt aus design-ops {(ROOT / 'VERSION').read_text().strip()} erzeugt")
    if r.returncode == 0:
        print(t("Git initialised.", "Git initialisiert."))
    else:
        print(t("Git initialised, but the first commit failed – set your identity (git config --global user.name/user.email), then: git commit -m \"Project created\"",
                "Git initialisiert, aber der erste Commit ist fehlgeschlagen – Identität setzen (git config --global user.name/user.email), dann: git commit -m \"Projekt angelegt\""))
