#!/usr/bin/env python3
"""design-ops: build the public edition from this (private) repo (FB-010.3).

Usage:  dops-export-public.py <target-dir> [--owner <github-user>] [--commit] [--push]

Copies the tracked files minus private ones, applies publish/replace.tsv, writes a public CHANGELOG
(entries from 1.0.0, without "Affected projects" lines), LICENSE and an empty feedback inbox, then
checks every file against publish/denylist.txt. Any hit → exit 1, nothing is committed.
--commit requires a GitHub noreply user.email in <target> (commit metadata is public).
<target-dir> keeps its own .git (separate history); everything else in it is replaced.
"""
import os, pathlib, re, shutil, subprocess, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from dops_i18n import t

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / "publish"
EXCLUDE = [r"^publish/", r"__pycache__/", r"\.pyc$", r"^CHANGELOG\.md$", r"^feedback/FB-", r"^feedback/RETRO-", r"^feedback/inbox\.md$",
           r"^prompts/done/.+\.md$", r"^\.obsidian/", r"^docs/internal/"]
FIRST_PUBLIC = "1.0.0"

args = sys.argv[1:]
if not args or args[0].startswith("-"):
    print(__doc__); sys.exit(2)
target = pathlib.Path(args[0]).expanduser().resolve()
owner = args[args.index("--owner") + 1] if "--owner" in args else None
if target == ROOT or ROOT in target.parents:
    sys.exit(t("Target must be outside the design-ops repo.", "Ziel muss außerhalb des design-ops-Repos liegen."))

def rules(name):
    out = []
    for line in (PUB / name).read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"): continue
        pat, _, rep = line.partition("\t")
        out.append((pat, rep))
    return out

replace, deny = rules("replace.tsv"), [p for p, _ in rules("denylist.txt")]
if owner:
    replace = [(p, r.replace("{{" + "GITHUB_OWNER" + "}}", owner)) for p, r in replace]

def py_re(p):   # Perl-style inline flag at the start only
    return re.compile(p)

files = subprocess.run(["git", "-C", str(ROOT), "ls-files"], capture_output=True, text=True, check=True).stdout.splitlines()
files = [f for f in files if not any(re.search(x, f) for x in EXCLUDE) and ((ROOT / f).is_file() or (ROOT / f).is_symlink())]

target.mkdir(parents=True, exist_ok=True)
for p in target.iterdir():
    if p.name == ".git": continue
    shutil.rmtree(p) if p.is_dir() and not p.is_symlink() else p.unlink()

def clean(text):
    for pat, rep in replace:
        text = py_re(pat).sub(rep, text)
    return text

for f in files:
    src, dst = ROOT / f, target / f
    dst.parent.mkdir(parents=True, exist_ok=True)
    if src.is_symlink():   # skill links of the repo itself (.claude/skills, .agents/skills)
        dst.symlink_to(src.readlink() if hasattr(src, "readlink") else os.readlink(src)); continue
    try:
        dst.write_text(clean(src.read_text(encoding="utf-8")), encoding="utf-8")
    except UnicodeDecodeError:
        shutil.copy2(src, dst)
    shutil.copymode(src, dst)

log = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
head, _, rest = log.partition("\n## ")
entries = ("## " + rest).split("\n## ")
keep = []
for e in entries:
    e = e if e.startswith("## ") else "## " + e
    keep.append(e)
    if e.startswith(f"## {FIRST_PUBLIC}"): break
body = "\n".join(l for l in "\n".join(keep).splitlines() if "Affected projects" not in l and "Betroffene Projekte" not in l)
(target / "CHANGELOG.md").write_text(clean("# Changelog – design-ops\n\nPublic edition; FB-IDs refer to the maintainer's feedback log.\n\n" + body.rstrip() + "\n"), encoding="utf-8")
(target / "LICENSE").write_text((PUB / "LICENSE").read_text(encoding="utf-8"), encoding="utf-8")
(target / "feedback" / "inbox.md").write_text("# Feedback inbox\n\n> Running notes. Format: `- YYYY-MM-DD HH:MM · <project> · <note>` (written by `bin/dops-feedback`). Taken over and emptied in the retro.\n", encoding="utf-8")

hits = []
for p in sorted(target.rglob("*")):
    if ".git" in p.relative_to(target).parts or not p.is_file(): continue
    rel = str(p.relative_to(target))
    try: text = p.read_text(encoding="utf-8")
    except UnicodeDecodeError: text = p.read_bytes().decode("latin-1")   # binaries are checked too
    for pat in deny:
        for i, line in enumerate((rel + "\n" + text).splitlines()):
            if py_re(pat).search(line): hits.append(f"{rel}:{i} [{pat}] {line.strip()[:100]}")
n = sum(1 for p in target.rglob("*") if p.is_file() and ".git" not in p.relative_to(target).parts)
if hits:
    print(t(f"Denylist hits ({len(hits)}) – not committed:", f"Treffer der Sperrliste ({len(hits)}) – nicht committet:"))
    print("\n".join("  " + h for h in hits)); sys.exit(1)
print(t(f"Public edition: {n} files in {target} · denylist clean", f"Öffentliche Fassung: {n} Dateien in {target} · Sperrliste sauber"))

version = (ROOT / "VERSION").read_text().strip()
if "--commit" in args:
    g = lambda *a: subprocess.run(["git", "-C", str(target), *a], check=True)
    if not (target / ".git").exists(): g("init", "-q", "-b", "main")
    mail = subprocess.run(["git", "-C", str(target), "config", "user.email"], capture_output=True, text=True).stdout.strip()
    if not mail.endswith("@users.noreply.github.com"):   # commit metadata is public too
        sys.exit(t("Public repo needs a GitHub noreply address: git -C <target> config user.email <id>+<user>@users.noreply.github.com",
                   "Öffentliches Repo braucht eine GitHub-noreply-Adresse: git -C <Ziel> config user.email <id>+<user>@users.noreply.github.com"))
    g("add", "-A")
    if subprocess.run(["git", "-C", str(target), "diff", "--cached", "--quiet"]).returncode:
        g("commit", "-qm", f"design-ops {version}")
        print(t(f"Committed: design-ops {version}", f"Committet: design-ops {version}"))
    else:
        print(t("No changes.", "Keine Änderungen."))
    if "--push" in args: g("push", "-u", "origin", "main")
