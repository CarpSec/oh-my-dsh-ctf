#!/usr/bin/env bash
# Fast offline checks for a release / after a DSH upgrade.
# For the live end-to-end Pi-mode check, see docs/PI_MODE_EVAL.md ("P0").
set -euo pipefail
cd "$(dirname "$0")/.."

node --check index.js
node --check client.js
node --check lib/controller.js

grep -q 'id: ctf-pi' cordis.patch.yml
grep -q "includeRuntimeContext: false" cordis.patch.yml
grep -q "id: tool-web" cordis.patch.yml
grep -q "id: persona" cordis.patch.yml

python3 - <<'PY'
import json
p = json.load(open('package.json'))
assert p['engines']['dsh'] == '^0.4.0-rc.1', p['engines']
assert p['version'] >= '1.2.0'
print('engines.dsh =', p['engines']['dsh'], '· version', p['version'])
PY

for f in docs/PI_MODE_EVAL.md docs/DETAIL.md CHANGELOG.md scripts/session-metrics.py; do
  test -s "$f" || { echo "missing $f"; exit 1; }
done

echo "static smoke checks OK"
echo "Live checks: enter CTF mode -> preset picker shows  Pi 模式 ; run a challenge; check session log for system=422 chars, agent-instructions, no skill-catalog/time-context."
