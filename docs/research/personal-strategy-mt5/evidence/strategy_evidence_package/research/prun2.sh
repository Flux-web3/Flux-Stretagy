cd /tmp/claude-0/s/455726357394/scratchpad/lab; read a b < sc/$1.15_1.rng
timeout 300 node runs.mjs sc/$1.15_1.bin $a $b 15 1 0.00001 forex USD pine/$2.pine out/prop2/$1.$2.json '{}' L 2>&1 | grep -i error | head -2
