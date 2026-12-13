#!/bin/bash
# usage: check.sh file.html ...  -> self_check, verify_geometry, preview PNGs
SK=~/.claude/skills/diagram-design
PY="/Users/arif/Desktop/cloud computing/.venv-diagrams/bin/python"
PREV=/private/tmp/claude-501/s/419294874597/scratchpad/prev
mkdir -p "$PREV"
python3 $SK/scripts/self_check.py "$@" | grep -v '^OK'
python3 $SK/scripts/verify_geometry.py "$@"
for f in "$@"; do "$PY" $SK/scripts/export_png.py "$f" "$PREV/$(basename "$f" .html).png" 1 >/dev/null 2>&1 || echo "render fail $f"; done
