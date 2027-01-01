cd /tmp/claude-0/s/455726357394/scratchpad/lab
xargs -a tjobs6 -d '\n' -P4 -I{} timeout 150 python3 tone.py {} > out/t10.log 2>&1
python3 acheck.py jobs | xargs -P4 -I{} python3 acheck.py run {} > out/a10.log 2>&1
touch out/tests_done
xargs -a mjobs2 -d '\n' -P4 -I{} sh -c 'bash mone2.sh {}' > out/m2.log 2>&1
touch out/market_done
