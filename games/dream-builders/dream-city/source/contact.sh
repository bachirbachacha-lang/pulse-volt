#!/bin/bash
# small test pictures of every room, four at a time -> shots/<building>_r_*.png
cd /home/user/dream-city/source; export ONE=1
python3 - <<'P' | xargs -P4 -L1 python3 render.py > out/contact.log 2>&1
import shots
for n,q in shots.S.items():
    k=[k for k in q if k.startswith('r_')]
    for i in range(0,len(k),3): print(n,','.join(k[i:i+3]),480,270,10)
P
echo ready >> out/contact.log
