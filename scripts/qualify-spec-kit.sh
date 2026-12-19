#!/usr/bin/env bash
# Project-specific invocation of accepted upstream installer; disposable CI only.
set -euo pipefail
work="$1"
mkdir "$work"
rev=b55af441c54b484b26813c8b49341dd373e1d16f
digest=f1642bffd8e3a67adf1a1b75dfbc38392a06618d7da330f9e3afea2c69911c70
git init --object-format=sha1 "$work/skills"
git -C "$work/skills" fetch --depth=1 https://github.com/chrisjones77/skills.git "$rev"
git -C "$work/skills" checkout --detach FETCH_HEAD
test "$(git -C "$work/skills" rev-parse HEAD)" = "$rev"
src="$work/skills/speckit-installer"
# Trust verifier via exact owner-accepted Git revision, not a candidate-derived digest.
 /usr/bin/python3 "$src/package.py" --root "$src" --expected "$digest" --materialize "$work/package"
 /usr/bin/python3 "$work/package/acquire-python.py" "$work/python"
root="$work/python/extracted"
export LD_LIBRARY_PATH="$root/lib"
export PATH="$root/bin:/usr/bin:/bin"
unset PYTHONHOME PYTHONPATH
"$root/bin/python3.12" -I "$work/package/installer.py" retrieve "$work/input"
bash "$work/package/network-replay.sh" "$root" "$work/input" "$work/replay"
echo HG_PINNED_INSTALLER_PASS
