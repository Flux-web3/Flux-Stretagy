# step.sh NAME LINES command... : skips a step whose code and inputs are unchanged since it last finished
cd /tmp/claude-0/s/455726357394/scratchpad/lab; mkdir -p out/ck; n=$1; k=$2; shift 2
key=$( (cat $(ls *.py | grep -v "^docs\|^rules.py\|^register.py\|^provenance.py") mjobs2 doc/frozen_v3.sha; cut -d, -f9,11 out/manifest_817.csv; echo "$*") | sha256sum | cut -c1-64)
if [ "$(cat out/ck/$n.done 2>/dev/null)" = "$key" ]; then echo "== $n: checkpoint valid, not repeated"; tail -$k out/ck/$n.log; exit 0; fi
echo "== $n: $*"; "$@" > out/ck/$n.log 2>&1; r=$?; tail -$k out/ck/$n.log; [ $r = 0 ] && echo $key > out/ck/$n.done || { echo "STEP FAILED $n code $r"; exit 1; }
