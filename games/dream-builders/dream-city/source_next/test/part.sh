#!/bin/bash
# test/part.sh <piece> <story> ... : stories on a small piece of the game file (out/cut/<piece>.rbxl, made by test/cut.luau), all at the same time. Results in out/play
cd "$(dirname "$0")/.."; mkdir -p out/play out/test; export MALLOC_ARENA_MAX=1 PLACE=out/cut/$1.rbxl L=/tmp/claude-0/s/049003155446/scratchpad/lune; P=$1; shift
printf '%s\n' "$@" | xargs -P${JOBS:-4} -I{} bash -c 'q={}; case $q in *[A-Z]*:*) timeout ${LIMIT:-900} $L run test/things ${q/:/ } > out/test/${q//[:\/]/-}.txt 2>&1;; *) timeout ${LIMIT:-900} $L run test/play $q > out/play/$q.txt 2>&1;; esac'
for q in "$@"; do f=out/play/$q.txt; [ -f $f ] || f=out/test/${q//[:\/]/-}.txt; echo "== $q: $(grep -E '^(PASSED|ERRORS|WARNINGS|NOT REACHABLE|NO EFFECT|tried)' $f | tr '\n' ' ')"; grep -E "FAIL|^   x|stopped" $f | head -${SHOW:-14} | cut -c1-260; done
