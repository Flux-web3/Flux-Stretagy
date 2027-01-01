# scenario [inputs] [variant] -> out/<sc>.<variant>.json
cd /tmp/claude-0/s/455726357394/scratchpad/lab; s=$1; i=${2:-{\}}; v=${3:-research}; [ -s sc/$s.rng ] || python3 tobin.py ${4:-../work/sc}/$s.csv sc/$s.bin > sc/$s.rng; read a b < sc/$s.rng
node run.mjs sc/$s.bin $a $b 15 1 0.00001 forex USD pine/$v.pine out/$s.$v${5}.json "$i" L 2>&1 | grep -v "^file\|^; return" | tail -c 700
