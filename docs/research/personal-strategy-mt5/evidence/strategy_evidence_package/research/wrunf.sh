cd /tmp/claude-0/s/455726357394/scratchpad/lab; s=$1; o=out/wf/$s$3.json; [ -s $o ] && exit 0; f=../work/sc/$s.csv; [ -s ../work2/sc/$s.csv ] && f=../work2/sc/$s.csv
python3 tobin.py $f scw/$s.bin > scw/$s.rng2; read a b < scw/$s.rng2; i="$2"; [ -z "$i" ] && i='{"researchEntryMode":"D Order block preferred"}'
node runs.mjs scw/$s.bin $a $b 15 1 0.00001 forex USD pine/${4:-research_s}.pine $o "$i" L 2>&1 | grep -i error | head -3
