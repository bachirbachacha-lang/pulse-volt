#!/bin/bash
# ./snap.sh : copies the game file and the tests to a quiet place and runs every test there, so the work can go on meanwhile
S=/tmp/claude-0/s/049003155446/scratchpad; T=$S/snap; rm -rf $T; mkdir -p $T/source/out
cd /home/user/dream-city/source; cp -r src test $T/source/; cp out/spots.json $T/source/out/; cp ../DreamBuilders_TEST_City.rbxl $T/
cd $T/source; nohup nice -n 5 ./test/everything.sh > /dev/null 2>&1 &
