#!/bin/bash
# bash test/pieces.sh : every test on the small pieces of the game file (cuts.py and test/cut.luau make them), four at a time, about 1 to 1.5 GB each.
# Results: out/test (things), out/play (stories), log in out/pieces.log. RESUME=1: only what has no result yet. ONLY=word: only the lines with this word
cd "$(dirname "$0")/.."; mkdir -p out/test out/play; export MALLOC_ARENA_MAX=1 L=/tmp/claude-0/s/049003155446/scratchpad/lune
job(){
  export PLACE=out/cut/$1.rbxl; case $2 in use) R=out/test/${3//[:\/]/-}.txt;; play) R=out/play/$3${4:+_$4}.txt;; late) R=out/play/${3}_deferred.txt;; esac
  [ -n "$RESUME" ] && [ -f $R ] && grep -q "^WARNINGS" $R && return
  case $2 in
    use) timeout 1200 $L run test/things ${3/:/ } > $R 2>&1;;
    play) timeout 1200 $L run test/play $3 > $R 2>&1;;
    late) timeout 1200 $L run test/play deferred $3 > $R 2>&1;;
  esac
  echo "$(date +%H:%M:%S) $1 $2 $3 $(grep -E '^(PASSED|ERRORS|WARNINGS|NOT REACHABLE|NO EFFECT|tried)' $R | sort -u | tr '\n' ' ' | cut -c1-160)" >> out/pieces.log
}
export -f job
python3 test/pieces.py | sed 's/ *$//' > out/pieces.txt; [ -n "$ONLY" ] && { grep -E "$ONLY" out/pieces.txt > out/pieces2.txt; mv out/pieces2.txt out/pieces.txt; }
sha256sum ../DreamBuilders_TEST_City.rbxl >> out/pieces.log; echo "$(wc -l < out/pieces.txt) tests" >> out/pieces.log
python3 test/order.py; xargs -P${JOBS:-4} -L1 bash -c 'job $0 $1 $2 $3' < out/pieces.txt; echo "all done $(date +%H:%M:%S)" >> out/pieces.log
