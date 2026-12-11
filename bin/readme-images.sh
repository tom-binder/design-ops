#!/usr/bin/env bash
# Regenerates the README images in docs/images/ (local Chrome, no other dependencies).
# review-code.png is copied from a pinpoint checkout if one is found (PINPOINT_SRC or ../pinpoint).
set -euo pipefail
cd "$(dirname "$0")/.."
ROOT="$PWD"
CHROME="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT

shot() { # name file width height
  "$CHROME" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=2 \
    --window-size="$3,$4" --virtual-time-budget=2000 --screenshot="$ROOT/docs/images/$1.png" "file://$2" >/dev/null 2>&1
  echo "docs/images/$1.png"
}

shot phases "$ROOT/docs/images/src/phases.html" 1660 520

# Terminal: real dops-doctor output, in English, with the home folder shortened.
printf -- '---\nlanguage: en\n---\n' > "$TMP/STATUS.md"
OUT="$(cd "$TMP" && python3 "$ROOT/bin/dops-doctor.py" --skill dops-review 2>&1 | sed "s#$HOME#~#g; s/&/\&amp;/g; s/</\&lt;/g")"
cat > "$TMP/doctor.html" <<HTML
<!doctype html><meta charset="utf-8"><style>
body{margin:0;background:#0f1412;font:15px/1.6 ui-monospace,SFMono-Regular,Menlo,monospace;color:#d7e0dc}
.win{margin:24px;border-radius:12px;background:#151c19;box-shadow:0 10px 40px rgba(0,0,0,.5);overflow:hidden}
.bar{height:34px;background:#1d2622;display:flex;align-items:center;gap:8px;padding:0 14px}
.bar i{width:12px;height:12px;border-radius:50%;background:#e5534b}.bar i:nth-child(2){background:#e0a33b}.bar i:nth-child(3){background:#57ab5a}
pre{margin:0;padding:18px 22px;white-space:pre-wrap}.p{color:#8cc084}
</style><div class="win"><div class="bar"><i></i><i></i><i></i></div><pre><span class="p">\$</span> python3 bin/dops-doctor.py --skill dops-review
$OUT</pre></div>
HTML
shot doctor "$TMP/doctor.html" 1000 350

PP="${PINPOINT_SRC:-$ROOT/../pinpoint}"
if [ -f "$PP/docs/images/overlay.png" ]; then cp "$PP/docs/images/overlay.png" docs/images/review-code.png; echo "docs/images/review-code.png (from pinpoint)"; fi
