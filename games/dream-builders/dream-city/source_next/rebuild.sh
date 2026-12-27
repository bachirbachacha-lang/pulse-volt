#!/bin/bash
# ./rebuild.sh : every building again, then the whole city and the game file (about 2 minutes). Results in out/rebuild.log
# ./rebuild.sh hotel streets : only these again, then the city and the file. ./rebuild.sh city : only the city and the file
cd /home/user/dream-city/source; T="skycity souk village farm port speedway peak peaktop star lake canyon grape park isles fuel1 fuel2 fuel3 boardwalk rides"; S=/tmp/claude-0/s/049003155446/scratchpad
{ if [ $# -eq 0 ]; then
  ./all.sh $(cat out/names.txt | tr ',' ' ' | sed 's/\bbay\b//;s/\bbayrides\b//;s/\bstreets\b//;s/\bvehicles\b//;s/\bhighway\b//;s/\bhorizon\b//') > out/all_run.txt 2>&1
  grep "problem rooms [1-9]\|out of reach [1-9]\|Error" out/all_run.txt; grep -c "problem rooms 0" out/all_run.txt; OPEN="camp vehicles streets bay bayrides highway horizon $T"
else
  A=""; OPEN=""; for n in "$@"; do case $n in city) ;; camp|vehicles|streets|bay|bayrides|highway|horizon|skycity|souk|village|farm|port|speedway|peak|peaktop|star|lake|canyon|grape|park|isles|fuel1|fuel2|fuel3|boardwalk|rides) OPEN="$OPEN $n";; *) A="$A $n";; esac; done
  [ -n "$A" ] && { ./all.sh $A > out/all_run.txt 2>&1; grep "problem rooms [1-9]\|out of reach [1-9]\|Error" out/all_run.txt; grep -c "problem rooms 0" out/all_run.txt; }
fi
[ -n "$OPEN" ] && printf '%s\n' $OPEN | xargs -P 4 -I{} sh -c 'python3 run.py {} > out/run_{}.log 2>&1 || echo "{} failed"'
for k in city land worldfile roads traffic wildthings places_lua mapfile; do echo "-- $k"; python3 $k.py 2>&1 | tail -3 | cut -c1-300; done
$S/lune run build 2>&1 | grep -i "not set\|error\|parts\|usable\|done"; } > out/rebuild.log 2>&1
echo finished >> out/rebuild.log
