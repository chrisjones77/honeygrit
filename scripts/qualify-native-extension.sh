#!/usr/bin/env bash
set -euo pipefail
candidate="$(realpath "$1")"
work="$(realpath "$2")"
envroot="$work/replay/a/env"
fixture="$work/replay/a/fixture"
ext="$candidate/extensions/honeygrit-governance"
uid="$(id -u)"
gid="$(id -g)"
test "$uid" != 0
export LD_LIBRARY_PATH="$work/python/extracted/lib"
export PATH="$work/python/extracted/bin:/usr/bin:/bin"
unset PYTHONHOME PYTHONPATH
parent="$(readlink /proc/self/ns/net)"
snapshot() { (cd "$candidate"; find extensions scripts -type f -print0 | sort -z | xargs -0 sha256sum); }
snapshot > "$work/hg-before"
sudo -n unshare --net -- setpriv --reuid "$uid" --regid "$gid" --clear-groups --no-new-privs --bounding-set=-all --inh-caps=-all --ambient-caps=-all env "LD_LIBRARY_PATH=$LD_LIBRARY_PATH" "PATH=$PATH" "$envroot/bin/python" -I -c '
import os,sys,socket,json,subprocess
status=dict(line.split(":",1) for line in open("/proc/self/status") if ":" in line)
obs=dict(uid=os.getuid(),gid=os.getgid(),namespace=os.readlink("/proc/self/ns/net"),interfaces=[n for _,n in socket.if_nameindex()],cap_eff=status["CapEff"].strip(),cap_bnd=status["CapBnd"].strip(),no_new_privs=status["NoNewPrivs"].strip())
assert obs["uid"]==int(sys.argv[1])!=0 and obs["gid"]==int(sys.argv[2])
assert obs["namespace"]!=sys.argv[3] and set(obs["interfaces"])=={"lo"}
assert int(obs["cap_eff"],16)==int(obs["cap_bnd"],16)==0 and obs["no_new_privs"]=="1"
for family in ("-4","-6"):
    assert not json.loads(subprocess.check_output(["/usr/sbin/ip","-j",family,"route","show","table","all"]))
print("HG_NATIVE_ISOLATION",json.dumps(obs),flush=True)
cli,fixture,ext,verifier=sys.argv[4:]
subprocess.run([cli,"extension","add","--dev",ext],cwd=fixture,check=True)
subprocess.run([sys.executable,"-I",verifier,fixture,ext+"/extension.yml"],check=True)
' "$uid" "$gid" "$parent" "$envroot/bin/specify" "$fixture" "$ext" "$candidate/scripts/check_native_registration.py"
snapshot > "$work/hg-after"
cmp "$work/hg-before" "$work/hg-after"
echo HG_NATIVE_INPUT_PRESERVATION_PASS
