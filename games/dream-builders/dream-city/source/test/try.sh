#!/bin/bash
# ./test/try.sh story story ... : runs stories next to each other (4 at a time), results in out/try/<story>.txt
cd "$(dirname "$0")/.."; mkdir -p out/try; export MALLOC_ARENA_MAX=1 # one memory pool: 2 GB for a story and not 3
printf '%s\n' "$@" | xargs -P 4 -I{} sh -c 'timeout ${LIMIT:-900} ${LUNE:-lune} run test/play {} > out/try/{}.txt 2>&1'
for k in "$@"; do echo "#### $k"; cut -c1-300 out/try/$k.txt | tail -${LINES_:-25}; done
