"""python3 tally.py [name,...] : which kinds of things use the most parts"""
import json,sys,re,places
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
def one(n):
    try: d=json.load(open(f'out/{n}.json'))
    except FileNotFoundError: return n,0,Counter(),Counter()
    P=d['parts'] if isinstance(d,dict) else d; a,g=Counter(),Counter()
    for p in P:
        k=re.sub(r'[#\d]+$','',p['n']); a[k]+=1; q=[re.sub(r'#\d+$','',x) for x in p['path'].split('/')]; q=[x for x in q if not re.match(r'^(Door\d+|Floor|Level|Storey)',x)] or ['?']; g[q[-1]]+=1
    return n,len(P),a,g
if __name__=='__main__':
    N=sys.argv[1].split(',') if len(sys.argv)>1 else [*[x for x in places.P if x not in('vehicles','props')],'school']; A,G=Counter(),Counter(); T=0
    with ProcessPoolExecutor(4) as ex:
        for n,k,a,g in ex.map(one,N): T+=k; A+=a; G+=g
    print('total',T); L=A.most_common(90); print('\nby name'); [print('   '.join(f'{k} {v}' for k,v in L[i:i+9])) for i in range(0,len(L),9)]; L=G.most_common(72); print('\nby group'); [print('   '.join(f'{k} {v}' for k,v in L[i:i+9])) for i in range(0,len(L),9)]
