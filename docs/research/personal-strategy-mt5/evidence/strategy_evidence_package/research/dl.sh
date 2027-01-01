# sym year week
f=/tmp/claude-0/s/455726357394/scratchpad/lab/raw/$1_$2_$3.gz; [ -s $f ] && exit 0
for i in 1 2 3; do c=$(curl -s -L -m 40 -o $f.t -w '%{http_code}' https://candledata.fxcorporate.com/m1/$1/$2/$3.csv.gz); [ $c = 200 ] && mv $f.t $f && exit 0; [ $c = 404 ] && break; sleep 2; done; rm -f $f.t; echo "$1 $2 $3 $c" >> /tmp/claude-0/s/455726357394/scratchpad/lab/raw/missing.txt
