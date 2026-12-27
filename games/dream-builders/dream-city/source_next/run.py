"""python3 run.py name : build one building into out/name.json"""
import sys, importlib, inspect
from collections import Counter
import kit
def make(name):
    m,f=NAMES[name]; b=kit.Kit(); getattr(importlib.import_module(m),f)(b)
    if name not in('highway','horizon'): b.finish()
    if not name.startswith(('props','vehicles','bayrides','streets','bay','highway','horizon')) or name in('bayvilla','bayfamily','baycourt'): import dress; q=dress.dress(b,name); b.warn.append(', '.join(f'{k} {v}' for k,v in q.items()))
    if not name.startswith(('props','highway','horizon')): import rooftop; b.warn.append(f'on the roof {rooftop.fill(b,name)}')
    if name not in('props','props2','horizon'):
        import calm; n,left=calm.calm(b.parts,kit.STY); b.warn.append(f'flicker lifted {n}, left {left}')
    return b
NAMES={'school':('school','school'),'props':('demo','demo')}
import places; NAMES.update(places.P)
if __name__=='__main__':
    for n in sys.argv[1].split(','):
        b=make(n); b.dump(f'out/{n}.json'); c=Counter(p['path'].split('/')[1] if '/' in p['path'] else p['path'] for p in b.parts)
        print(n,'parts',len(b.parts),'rooms',len(b.rooms),'doors',b.ndoor,'lights',sum('light' in p for p in b.parts),'seats',sum('seat' in p for p in b.parts),'usable',sum('use' in p for p in b.parts),b.warn); print('  ',dict(c.most_common(14)))
