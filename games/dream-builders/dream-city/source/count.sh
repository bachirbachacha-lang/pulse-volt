#!/bin/bash
# only build (no checks), four at a time, and count the parts:  ./count.sh name name ...
f(){ python3 run.py $1 2>&1 | grep -vE '^   \{' | tail -3 | cut -c1-300; }
export -f f
echo "$@" | tr ' ' '\n' | xargs -P4 -I{} bash -c 'f {}'
