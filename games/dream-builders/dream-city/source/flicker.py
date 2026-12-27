"""python3 flicker.py name : faces of different looks on the same plane (they would flicker in the game)"""
import json, sys, collections
from calm import faces
d=json.load(open(f'out/{sys.argv[1]}.json')); P=d['parts']; cnt=collections.Counter(); ex={}
for i,j,a,s,area,m in faces(P,d['styles']):
    p,q=P[i],P[j]; k=tuple(sorted((p['n']+':'+p['st'],q['n']+':'+q['st'])))+('xyz'[a]+'-+'[s>0],); cnt[k]+=1; ex.setdefault(k,(p['path'],[round(float(v),1) for v in m],round(area,2)))
print('flicker kinds',len(cnt),'total',sum(cnt.values()))
for k,v in cnt.most_common(60): print(v,k,ex[k])
