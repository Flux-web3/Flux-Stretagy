# After the price test. One step at a time. Nothing is deleted before a snapshot exists.
cd /tmp/claude-0/s/455726357394/scratchpad/lab; set -e
[ $(ls ev2/*.json | wc -l) = 817 ] || { echo "not all parts"; exit 1; }
python3 manifest.py
[ -d snap/partial_before_final ] || python3 snap.py partial_before_final out/res_*.json out/spread_events.json out/ses_items.json out/trades_* out/funnel_* out/discrepancies*.csv out/recon2.json
if [ ! -f out/ck/cleared ]; then mkdir -p out/ck; rm -f out/res_main.json out/res_tf.json out/res_gold.json out/res_ses.json out/res_gap.json out/res_spread.json out/spread_events.json out/ses_items.json out/trades_* out/funnel_* out/recon2.json out/discrepancies.csv; touch out/ck/cleared; fi
S="bash step.sh"
$S main 1 python3 final.py main; $S gold 1 python3 final.py gold; $S tf 1 python3 final.py tf
$S export 1 python3 export.py; $S sessions 1 python3 ses.py run; $S gaps 1 python3 gapsp.py; $S spread 1 python3 spread.py
[ -d snap/final_results ] || python3 snap.py final_results out/res_*.json out/spread_events.json out/ses_items.json out/trades_* out/funnel_* out/manifest_817.csv
$S manifest_check 16 python3 reconcile.py full
$S trades_check 17 python3 recon2.py
for p in main exposed gold tf; do $S tables_$p 1 python3 recon3.py $p; done
$S faults 20 python3 faults.py
$S r10 1 python3 test_10r.py; $S sim 1 python3 test_sim.py; $S sess 1 python3 sess.py; $S rules 1 python3 tests.py check; $S older 1 python3 acheck.py check; $S parity 1 python3 tparity.py
sha256sum -c doc/frozen_v3.sha; echo "source $(sha256sum /home/user/Flux-Stretagy/pine/liquidity_structure_engine.pine | cut -c1-12)"; git -C /home/user/Flux-Stretagy status --short
touch out/finished; echo ALL STEPS RAN
