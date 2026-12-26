"""python3 screens.py : saves what the TVs, computers, boards and cinemas really show (drawn by the game scripts, see test/draw.luau) as single pictures in out/screens, for the preview pictures"""
import json,os,sys,re
sys.path.insert(0,'test'); sys.argv=[sys.argv[0]]
from draw import draw
os.makedirs('out/screens',exist_ok=True)
def go(what,keep,name):
    for i,p in enumerate(json.load(open(f'out/test/draw_{what}.json'))):
        n=name(p['name'])
        if n: draw(p).save(f'out/screens/{n}.png')
if __name__=='__main__':
    go('tv',0,lambda n:(lambda m:f'tv_{m[1]}_{m[2]}' if m else None)(re.match(r'(\d+) .* (\d+)s$',n)))
    go('film',0,lambda n:(lambda m:f'film_{m[1]}_{m[2]}' if m and m[2] in('12','17','22','37','42') else None)(re.match(r'(\d+) .* (\d+)s$',n)))
    go('pc',0,lambda n:n.strip().replace(' ','_'))
    go('game',0,lambda n:(lambda m:f'game_{m[1]}' if m else None)(re.match(r'game (\d) 5$',n)))
    go('bay',0,lambda n:n.replace(' ','_') if n.split()[0] in('trips','flights','radar','bowl','match','laps') else None)
    print(len(os.listdir('out/screens')),sorted(os.listdir('out/screens')))
