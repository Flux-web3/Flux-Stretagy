cd /tmp/claude-0/s/455726357394/scratchpad/lab; s=$1; o=out/w/$s$3.json; [ -s $o ] && exit 0
python3 tobin.py ../work/sc/$s.csv scw/$s.bin > scw/$s.rng; read a b < scw/$s.rng; i="$2"; [ -z "$i" ] && i='{"researchEntryMode":"D Order block preferred"}'
node run.mjs scw/$s.bin $a $b 15 1 0.00001 forex USD pine/research.pine $o "$i" L 2>&1 | grep -i error | head -3
