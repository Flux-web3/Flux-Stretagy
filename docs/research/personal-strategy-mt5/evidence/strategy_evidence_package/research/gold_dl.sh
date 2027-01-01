f=/tmp/claude-0/s/455726357394/scratchpad/lab/gold/$1_$2.zip; [ -s $f ] && exit 0
curl -s -m 280 -o $f.t https://ticks.ex2archive.com/ticks/XAUUSD/$1/$2/Exness_XAUUSD_$1_$2.zip && mv $f.t $f
