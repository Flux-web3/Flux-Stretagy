# sym warmstart start end tf ltf tag inputs
cd /tmp/claude-0/s/455726357394/scratchpad/lab; o=ev2/$1.$5_$6.$7.$3.$4.json; [ -s $o ] && exit 0
case $1 in XAUUSD) T=0.001;TY=commodity;C=USD;; *JPY) T=0.001;TY=forex;C=JPY;; *) T=0.00001;TY=forex;C=${1#???};; esac
i={}; [ "$7" = pD ] && i='{"htfBiasTimeframe1":"D"}'
timeout 1500 node --max-old-space-size=2200 runs.mjs m1/$1.bin $2 $4 $5 $6 $T $TY $C pine/research_s.pine $o.t "$i" >/dev/null 2>$o.err && mv $o.t $o && rm -f $o.err || echo "FAIL $*" >> ev2/fail.txt
