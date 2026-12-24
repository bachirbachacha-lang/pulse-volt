#!/bin/bash
# checks every script: types, properties, unused things
S=/tmp/claude-0/s/049003155446/scratchpad; cd /home/user/dream-city/source; python3 mapfile.py >/dev/null
$S/lsp/luau-lsp analyze --flag:LuauSolverV2=false --definitions=$S/lsp/g2.d.luau --sourcemap=sourcemap.json src > $S/lsp.txt 2>&1 & $S/dl/cargo/bin/selene src > $S/sel.txt 2>&1 & wait
grep -v "^\[" $S/lsp.txt | sed 's#/home/user/dream-city/source/src/##; s# \[game/[^]]*\]##' | cut -c1-230; grep -A2 "^error\|^warn" $S/sel.txt | cut -c1-170; tail -4 $S/sel.txt
