#!/bin/bash
# build and check the named buildings, four at a time
f(){ (python3 run.py $1 2>&1 | grep -vE '^   \{' | tail -4 | cut -c1-200; python3 check.py $1 f 2>&1 | sed 's/np.float64(\([-0-9.]*\))/\1/g' | head -${H:-14}) > out/$1.log 2>&1; }
export -f f; export H
echo "$@" | tr ' ' '\n' | xargs -P4 -I{} bash -c 'f {}'
for n in "$@"; do cat out/$n.log; done
