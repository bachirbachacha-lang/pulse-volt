#!/bin/bash
# ./look.sh out.png "name shot" "name shot" ... : small test pictures, four at a time, in one sheet (W H SAMPLES can be set)
export S=/tmp/claude-0/s/049003155446/scratchpad W=${W:-560} H=${H:-315} N=${N:-14}; O=$1; shift
one(){ ONE=1 timeout 500 python3 render.py $1 $2 $W $H $N 2>&1 | grep -i "error\|Traceback" ; }; export -f one
printf '%s\n' "$@" | xargs -P${JOBS:-4} -L1 bash -c 'one $0 $1'
python3 $S/grid.py $S/$O $(for a in "$@"; do echo $a | sed 's/ /_/'; done)
