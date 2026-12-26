#!/bin/bash
# ./rebuild.sh : every building again, then the whole city and the game file (about 2 minutes). Results in out/rebuild.log
cd /home/user/dream-city/source; S=/tmp/claude-0/s/049003155446/scratchpad
{ ./all.sh $(cat out/names.txt | tr ',' ' ' | sed 's/\bbay\b//;s/\bbayrides\b//;s/\bstreets\b//;s/\bvehicles\b//') > out/all_run.txt 2>&1
grep "problem rooms [1-9]\|out of reach [1-9]\|Error" out/all_run.txt; grep -c "problem rooms 0" out/all_run.txt
printf '%s\n' camp vehicles streets bay bayrides | xargs -P 4 -I{} sh -c 'python3 run.py {} > out/run_{}.log 2>&1 || echo "{} failed"'
for k in city land roads traffic places_lua mapfile; do echo "-- $k"; python3 $k.py 2>&1 | tail -3 | cut -c1-300; done
$S/lune run build 2>&1 | grep -i "not set\|error\|parts\|usable\|done"; } > out/rebuild.log 2>&1
echo finished >> out/rebuild.log
