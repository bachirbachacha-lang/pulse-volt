"""which boards, signs and pictures hang in front of a window or a door? python3 overwin.py names"""
import json, sys, numpy as np
for name in sys.argv[1:]:
    P=json.load(open(f'out/{name}.json'))['parts']; E=[np.abs(np.array(p['R']))@np.array(p['s'])/2 for p in P]; C=[np.array(p['c']) for p in P]
    W=[i for i,p in enumerate(P) if p['n'] in('Window','WindowGlass','Glass') and max(E[i][0],E[i][2])>.7 and E[i][1]>.8 and min(E[i][0],E[i][2])<.4]
    D=[i for i,p in enumerate(P) if p['n'].endswith('_Leaf')]
    BL=[C[i] for i,p in enumerate(P) if p['n']=='Blind']; W=[i for i in W if not any(np.abs(C[i]-q).max()<.6 for q in BL)]
    out={}
    for k,p in enumerate(P):
        if p['n'] in('Curtain','CurtainL','CurtainR','CurtainRail','FoldL','FoldR','Mullion','Frame','WindowTrim','WindowSill') or 'Curtain' in p['path'] or 'Window' in p['n'] or p.get('tr')==1 or 'door' in p or 'weld' in p: continue
        if not (p['n'] in('Board','Poster','Sign','Screen','Paper','TV','ToolPanel','LockerBody','MenuBoard','ClockRim','PosterFace','Mirror','ShelfBoard') or p['n'].endswith('Board')) : continue
        e,c=E[k],C[k]; a=0 if e[0]>e[2] else 2; nr=2-a
        for i in W+D:
            if abs(C[i][nr]-c[nr])<1.1+e[nr] and E[i][nr]<.4:
                u=min(c[a]+e[a],C[i][a]+E[i][a])-max(c[a]-e[a],C[i][a]-E[i][a]); v=min(c[1]+e[1],C[i][1]+E[i][1])-max(c[1]-e[1],C[i][1]-E[i][1])
                if u>.25 and v>.25 and u*v>.12*4*e[a]*e[1]: out[(p['path'].split('/')[-1],p['n'],tuple(round(float(t),1) for t in c))]=(P[i]['n'],round(float(u*v),1))
    if out: print(name); [print('   ',k,v) for k,v in list(out.items())[:12]]
