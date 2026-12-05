#!/usr/bin/env bash
# skill/qc-workbench-new-tool/ から、claude.ai に登録する .skill（zip）を作る
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
out="${1:-$root/dist/qc-workbench-new-tool.skill}"
mkdir -p "$(dirname "$out")"
out="$(cd "$(dirname "$out")" && pwd)/$(basename "$out")"
rm -f "$out"
(cd "$root/skill" && python -c "import sys,zipfile,pathlib
z=zipfile.ZipFile(sys.argv[1],'w',zipfile.ZIP_DEFLATED)
for p in sorted(pathlib.Path('qc-workbench-new-tool').rglob('*')):
    if p.is_file(): z.write(p, p.as_posix())
z.close()" "$out")
echo "$out"
