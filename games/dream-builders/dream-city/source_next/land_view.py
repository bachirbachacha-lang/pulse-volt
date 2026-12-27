"""The ground in the pictures: grass blades, dunes, rocky hills, the beach. The shapes are the ones the game writes at its start (land.py). Called by render.py."""
import bpy, math, numpy as np, land
rng=np.random.default_rng(11)
def grid(x,z,h):
    """points and squares of a height map; x and z are 1-d"""
    X,Z=np.meshgrid(x,z,indexing='ij'); V=np.column_stack([X.ravel(),h.ravel(),Z.ravel()]); n,m=len(x),len(z); i=np.arange(n*m).reshape(n,m); F=np.column_stack([i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,1:].ravel(),i[1:,:-1].ravel()]); return V,F
def seen(P,eye,fw,half,near=30): v=P-eye; d=np.linalg.norm(v,axis=1); return (d<near)|((v@fw)/np.maximum(d,.01)>math.cos(min(half+.1,3)))
def put(sc,geo,name,V,F,col,mat,smooth=True):
    if not len(F): return
    use=np.unique(F); idx=np.full(len(V),-1); idx[use]=np.arange(len(use)); me=geo.tris(name,V[use],idx[F],np.broadcast_to(col,(len(V),3))[use],smooth); me.materials.append(mat); sc.collection.objects.link(bpy.data.objects.new(name,me))
def leaf():
    """a leaf is lit like the ground it stands on, with a little light shining through"""
    m=bpy.data.materials.new('blade'); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); N=t.nodes.new; a=N('ShaderNodeAttribute'); a.attribute_name='col'; g=N('ShaderNodeNewGeometry'); x=N('ShaderNodeVectorMath'); x.operation='ADD'; x.inputs[1].default_value=(0,0,2.2); t.links.new(g.outputs['Normal'],x.inputs[0]); y=N('ShaderNodeVectorMath'); y.operation='NORMALIZE'; t.links.new(x.outputs[0],y.inputs[0])
    d=N('ShaderNodeBsdfDiffuse'); s=N('ShaderNodeBsdfTranslucent'); w=N('ShaderNodeMixShader'); w.inputs[0].default_value=.22; o=N('ShaderNodeOutputMaterial'); [t.links.new(a.outputs['Color'],q.inputs['Color']) for q in(d,s)]; t.links.new(y.outputs[0],d.inputs['Normal']); t.links.new(d.outputs[0],w.inputs[1]); t.links.new(s.outputs[0],w.inputs[2]); t.links.new(w.outputs[0],o.inputs[0]); return m
def blades(sc,P,eye,fw,half,px,clip,mat,geo,lin):
    """one leaf = two triangles that bend; thick near the camera, thinner and wider further away"""
    R=150; x0=math.floor((eye[0]-R)/4)*4; z0=math.floor((eye[2]-R)/4)*4; n=2*R//4+1; near=[p for p in P if abs(p['c'][0]-eye[0])<R+p['s'][0]/2+p['s'][2]/2 and abs(p['c'][2]-eye[2])<R+p['s'][0]/2+p['s'][2]/2 and p['c'][1]<8]
    if not any(land.is_lawn(p) for p in near): return
    g,_=land.lawns(near,x0,z0,n,n); I,J=np.nonzero(g==2)
    if not len(I): return
    C=np.column_stack([x0+4*I+2.,np.full(len(I),0.),z0+4*J+2.]); ok=seen(C,eye,fw,half)
    if clip: ok&=(C[:,0]>clip[0])&(C[:,0]<clip[1])&(C[:,2]>clip[4])&(C[:,2]<clip[5])
    C=C[ok]; d=np.linalg.norm(C-eye,axis=1); dens=np.clip(34*(22/np.maximum(d,8))**1.1,1.2,40); cnt=rng.poisson(dens*16); cnt=(cnt*min(1,700000/max(cnt.sum(),1))).astype(int); B=np.repeat(C,cnt,0); D=np.repeat(d,cnt); N=len(B); B[:,0]+=rng.uniform(-2,2,N); B[:,2]+=rng.uniform(-2,2,N); B[:,1]=-.14
    clump=land.noise(B[:,0]/3.1,B[:,2]/3.1); L=rng.uniform(.34,.72,N)*(.7+.6*clump); w=rng.uniform(.022,.04,N)*np.clip(D/26,1,5); a=rng.uniform(0,2*math.pi,N); lean=rng.uniform(.05,.55,N)*L; q=rng.uniform(0,2*math.pi,N)*.35+.9
    sx,sz=np.cos(a)*w,np.sin(a)*w; lx,lz=np.cos(q)*lean,np.sin(q)*lean; O=np.zeros(N)
    p0=B+np.column_stack([-sx,O,-sz]); p1=B+np.column_stack([sx,O,sz]); m=B+np.column_stack([lx*.35,L*.6,lz*.35]); p2=m+np.column_stack([sx*.7,O,sz*.7]); p3=m-np.column_stack([sx*.7,O,sz*.7]); t=B+np.column_stack([lx,L,lz])
    V=np.concatenate([p0,p1,p2,p3,t]); k=np.arange(N); F=np.concatenate([np.column_stack([k,k+N,k+2*N]),np.column_stack([k,k+2*N,k+3*N]),np.column_stack([k+3*N,k+2*N,k+4*N])])
    base=np.array(lin('#6b9446'))*(.78+.42*rng.random((N,1)))*(.84+.32*land.noise(B[:,0]/21,B[:,2]/21))[:,None]; dry=rng.random(N)<.07; base[dry]=np.array(lin('#a59a58')); col=np.concatenate([base*.5,base*.5,base*.95,base*.95,base*1.3]); put(sc,geo,'blades',V,F,col,leaf(),False)
def add(sc,P,eye,fw,half,px,clip,mat,geo,lin,NAME):
    blades(sc,P,eye,fw,half,px,clip,mat,geo,lin)
    if NAME in('city','streets') and np.linalg.norm(eye-np.array([-224,0,194.]))<700:
        q=land.LAKE; x=np.arange(q[0]-1,q[1]+1.1,1.); z=np.arange(q[2]-1,q[3]+1.1,1.); X,Z=np.meshgrid(x,z,indexing='ij'); h,k=land.lake(X,Z); V,F=grid(x,z,h+.02); k=np.round(k.ravel()[F].mean(1))
        for v,c,m in((2,'#5e8040','Grass'),(0,'#d2b489','Sand'),(1,'#68624a','Ground')): put(sc,geo,'lake',V,F[k==v],np.array(lin(c)),mat(m))
# ---- the huge world: heights, kinds of ground and plants come out of the game's own modules (test/ground.luau)
KINDS={0:('Sand','#dec092'),1:('Limestone','#c49c74'),2:('Ground','#b08c62'),3:('Grass','#5c803e'),4:('LeafyGrass','#5e7c40'),5:('Rock','#807870'),6:('Snow','#ecf2fa'),7:('Sandstone','#c46c46'),8:('Ground','#b08c62'),9:('Mud','#68624a'),10:('Sand','#dec092'),11:('Sand','#dec092'),12:('Concrete','#96948e')}
def world(sc,eye,fw,half,mat,geo,lin,reach=(120,340,760)):
    """the land around the camera, fine in front and coarse far away. gives back the plants as parts"""
    import json,subprocess,os,tempfile
    lune='/tmp/claude-0/s/049003155446/scratchpad/lune'; d=tempfile.mkdtemp(dir='out'); L=[(4,240),(8,640),(16,1500),(32,3400),(64,9000)]; G=[]
    for st,R in L:
        x0=max(-4608+st/2,round((eye[0]-R)/64)*64+st/2); x1=min(3584-st/2,round((eye[0]+R)/64)*64+st/2); z0=max(-4096+st/2,round((eye[2]-R)/64)*64+st/2); z1=min(4096-st/2,round((eye[2]+R)/64)*64+st/2); G.append(dict(x0=x0,z0=z0,step=st,nx=int((x1-x0)/st)+1,nz=int((z1-z0)/st)+1))
    json.dump(dict(grids=G,eye=[float(eye[0]),float(eye[2])],reach=list(reach),out=d+'/'),open(d+'/job.json','w')); subprocess.run([lune,'run','test/ground',d+'/job.json'],check=True)
    inner=None
    for n,g in enumerate(G,1):
        q=np.fromfile(f'{d}/{n}.bin',dtype=np.dtype([('h','<f4'),('k','u1')])); h=q['h'].astype(float).reshape(g['nx'],g['nz']); k=q['k'].reshape(g['nx'],g['nz']); x=g['x0']+g['step']*np.arange(g['nx']); z=g['z0']+g['step']*np.arange(g['nz']); V,F=grid(x,z,h-(.0 if n==1 else .25*n)); kk=k.ravel()[F[:,0]]; m=V[F].mean(1)
        keep=~((m[:,0]>-304)&(m[:,0]<904)&(m[:,2]>-592)&(m[:,2]<304)|(m[:,0]>330)&(m[:,0]<904)&(m[:,2]>-600)&(m[:,2]<440))
        if inner: s=g['step']; keep&=~((m[:,0]>inner[0]+s)&(m[:,0]<inner[1]-s)&(m[:,2]>inner[2]+s)&(m[:,2]<inner[3]-s))
        keep&=seen(m,eye,fw,half,200); inner=(x[0],x[-1],z[0],z[-1])
        for i in np.unique(kk[keep]): mt,c=KINDS[int(i)]; put(sc,geo,'land',V,F[keep&(kk==i)],np.array(lin(c)),mat(mt))
    T={}
    for p in json.load(open('out/wild.json'))['parts']: T.setdefault(p['path'].split('/')[1],[]).append(p)
    P=[]; E={1:'',2:'_m',3:'_f'}
    for n,x,y,z,turn,lean,side,lv,far in json.load(open(d+'/things.json')):
        o=np.array([x,y,z]); dist=np.linalg.norm(o-eye)
        if not seen(o[None],eye,fw,half,60)[0]: continue
        S=T.get(n+E[lv]) or (T.get(n) if lv==2 and far else None)
        if not S or lv==3 and not far: continue
        c,s=math.cos(turn),math.sin(turn); Y=np.array([[c,0,s],[0,1,0],[-s,0,c]]); c,s=math.cos(lean),math.sin(lean); Z=np.array([[c,-s,0],[s,c,0],[0,0,1]]); c,s=math.cos(side),math.sin(side); X=np.array([[1,0,0],[0,c,-s],[0,s,c]]); R=X@Z@Y
        for p in S: r=dict(p); r['c']=(o+R@np.array(p['c'])).tolist(); r['R']=(R@np.array(p['R'])).tolist(); P.append(r)
    import shutil; shutil.rmtree(d); return P
