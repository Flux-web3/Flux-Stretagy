cd /tmp/claude-0/s/455726357394/scratchpad/lab
while [ ! -f out/market_done ] && kill -0 $(cat batch.pid) 2>/dev/null; do sleep 15; done
[ -f out/market_done ] && [ $(ls ev2/*.json | wc -l) = 817 ] && bash finish.sh > out/finish.log 2>&1; ls ev2/*.json | wc -l; cat ev2/fail.txt 2>/dev/null; ls out/finished
