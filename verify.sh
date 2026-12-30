#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
log=$(mktemp)
trap 'rm -f "$log"' EXIT
lake build Lesson
lake env lean -DwarningAsError=true Lesson.lean | tee "$log"
diff -u axioms.txt "$log"
python3 - "$log" <<'PY'
import re, sys, pathlib
public=set(re.findall(r'^theorem (\w+)',pathlib.Path('Lesson.lean').read_text(),re.M))
checked=set()
for row in pathlib.Path(sys.argv[1]).read_text().splitlines():
    m=re.fullmatch(r"'ExampleLab\.(\w+)' depends on axioms: \[([^\]]*)\]",row)
    if not m or set(m[2].split(', '))-{'propext','Classical.choice','Quot.sound'}:raise ValueError(row)
    checked.add(m[1])
if checked!=public or len(checked)!=7:raise RuntimeError((public,checked))
print('All 7 theorem audits passed.')
PY
node test.cjs
