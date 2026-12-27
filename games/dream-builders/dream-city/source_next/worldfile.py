"""python3 worldfile.py : the huge world as text for the game. out/world.npz -> src/shared/Earth1.luau, Earth2, Earth3 (heights) and EarthKinds.luau (what the ground is made of and what grows there).
Two letters for every height (one every 16 studs), about 520 KB in all. World.luau reads them."""
import numpy as np, json, world as w
LET=[chr(c) for c in range(33,127) if chr(c) not in '"\\]`']; N=len(LET); assert N==90
LOW=-16.; FINE=.077                                                       # the lowest height and the size of one step
def two(v): v=int(v); return LET[v//N]+LET[v%N]
def runs(a):
    t=[]; i=0; a=list(map(int,a))
    while i<len(a):
        j=i
        while j<len(a) and a[j]==a[i] and j-i<N: j+=1
        t.append(LET[a[i]]+LET[j-i-1]); i=j
    return ''.join(t)
def main():
    q=np.load('out/world.npz'); H=q['H']; K=q['kind']; M=q['mix']; assert H.shape==(513,513)
    v=np.clip(np.round((H-LOW)/FINE),0,N*N-1).astype(int); print('heights',float(H.min()),float(H.max()),'biggest mistake',float(abs(v*FINE+LOW-H).max()))
    for part in range(3):
        rows=[''.join(two(x) for x in v[i]) for i in range(part*171,part*171+171)]; t='--!strict\n-- DREAM WORLD: heights, part %d of 3. Made by worldfile.py, not by hand.\nreturn "%s"\n'%(part+1,''.join(rows)); assert len(t)<199000,len(t); open('src/shared/Earth%d.luau'%(part+1),'w').write(t); print('part',part+1,len(t),'letters')
    t='--!strict\n-- DREAM WORLD: what the ground is made of, and what grows there. Letter and how often, row after row. Made by worldfile.py, not by hand.\nreturn {\n\tground = "%s",\n\tgrows = "%s",\n}\n'%(''.join(runs(r) for r in K),''.join(runs(r) for r in M)); assert len(t)<199000,len(t); open('src/shared/EarthKinds.luau','w').write(t); print('kinds',len(t),'letters')
if __name__=='__main__': main()
