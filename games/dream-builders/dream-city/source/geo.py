"""Shapes for the preview pictures: many parts of one kind become one mesh, with the texture laid on every face in studs, as Roblox does."""
import numpy as np, math, bpy
def _faces(F,ax,sm): 
    L=[];A=[];S=[];n=[]
    for f,a,q in zip(F,ax,sm): S.append(len(L)); n.append(q); L+=f; A+=[a]*len(f)
    return np.array(L),np.array(A),np.array(S),np.array(n,bool)
def block():
    v=np.array([[x,y,z] for x in(-.5,.5) for y in(-.5,.5) for z in(-.5,.5)]); return (v,*_faces([[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]],[(2,1),(2,1),(0,2),(0,2),(0,1),(0,1)],[0]*6))
def wedge():
    v=np.array([[-.5,-.5,-.5],[.5,-.5,-.5],[-.5,-.5,.5],[.5,-.5,.5],[-.5,.5,.5],[.5,.5,.5]]); return (v,*_faces([[0,1,3,2],[2,3,5,4],[0,4,5,1],[0,2,4],[1,5,3]],[(0,2),(0,1),(0,3),(2,1),(2,1)],[0]*5))
def cyl(n):
    v=[];F=[];A=[];S=[]
    for x in(-.5,.5):
        for i in range(n+1): a=2*math.pi*i/n; v.append((x,.5*math.cos(a),.5*math.sin(a)))
    for i in range(n): F.append([i,i+1,n+1+i+1,n+1+i]); A.append((0,4)); S.append(1)
    F.append(list(range(n-1,-1,-1))); A.append((2,1)); S.append(0); F.append([n+1+i for i in range(n)]); A.append((2,1)); S.append(0)
    return (np.array(v),*_faces(F,A,S))
def ball(n):
    m=max(4,n//2+1); v=[(0,.5,0)];F=[]
    for k in range(1,m):
        t=math.pi*k/m
        for i in range(n): a=2*math.pi*i/n; v.append((.5*math.sin(t)*math.cos(a),.5*math.cos(t),.5*math.sin(t)*math.sin(a)))
    v.append((0,-.5,0)); L=len(v)-1
    for i in range(n):
        j=(i+1)%n; F.append([0,1+j,1+i]); F.append([L,1+(m-2)*n+i,1+(m-2)*n+j])
        for k in range(m-2): a=1+k*n; F.append([a+i,a+j,a+n+j,a+n+i])
    return (np.array(v),*_faces(F,[(0,1)]*len(F),[1]*len(F)))
_C={}
def shape(kind,q):
    k=(kind,q)
    if k not in _C: _C[k]=block() if kind in('Block','Truss') else wedge() if kind=='Wedge' else cyl(q) if kind=='Cylinder' else ball(q)
    return _C[k]
def mesh(name,kind,q,C,S,R,col,rnd):
    """C centres (N,3), S sizes, R turning (N,3,3), col linear colours (N,3), rnd one random number for every part"""
    v0,L,A,FS,SM=shape(kind,q); N=len(C); m=len(v0); K=len(L); F=len(FS)
    W=np.einsum('nij,nmj->nmi',R,v0[None]*S[:,None,:])+C[:,None,:]                      # corner points in the world
    Q=np.einsum('nmi,nij->nmj',W,R)                                                 # the same points measured along the part's own sides
    hyp=np.sqrt(S[:,1]**2+S[:,2]**2)[:,None]; slope=(v0[None,:,1]+.5)*hyp; ang=np.arctan2(v0[:,2],v0[:,1]); 
    if kind=='Cylinder': h=m//2; ang=np.concatenate([np.arange(h)/(h-1)*2*math.pi]*2)
    arc=ang[None,:]*.5*S[:,1:2]; Q=np.concatenate([Q,slope[:,:,None],np.broadcast_to(arc,(N,m))[:,:,None]],2)
    U=Q[:,L,A[:,0]]; V=Q[:,L,A[:,1]]
    SZ=np.concatenate([S,hyp,math.pi*S[:,1:2]],1); sw=SZ[:,A[:,1]]>SZ[:,A[:,0]]; U2=np.where(sw,V,U); V2=np.where(sw,U,V)
    me=bpy.data.meshes.new(name); me.vertices.add(N*m); X=W.reshape(-1,3); me.vertices.foreach_set('co',np.column_stack([X[:,0],-X[:,2],X[:,1]]).astype('f4').ravel())
    me.loops.add(N*K); me.loops.foreach_set('vertex_index',(L[None,:]+np.arange(N)[:,None]*m).astype('i4').ravel()); me.polygons.add(N*F); me.polygons.foreach_set('loop_start',(FS[None,:]+np.arange(N)[:,None]*K).astype('i4').ravel())
    me.polygons.foreach_set('use_smooth',np.tile(SM,N))
    for n,a,b in(('uv',U,V),('long',U2,V2)): l=me.uv_layers.new(name=n); l.data.foreach_set('uv',np.stack([a,b],2).astype('f4').ravel())
    a=me.attributes.new('col','FLOAT_COLOR','FACE'); a.data.foreach_set('color',np.repeat(np.column_stack([col,np.ones(N)]),F,0).astype('f4').ravel()); a=me.attributes.new('rnd','FLOAT','FACE'); a.data.foreach_set('value',np.repeat(rnd,F).astype('f4'))
    me.update(calc_edges=True); return me
def tris(name,V,F,col,smooth=True):
    """free mesh: V points (n,3) in the world, F triangles or quads (k,3|4), col (n,3)"""
    me=bpy.data.meshes.new(name); me.vertices.add(len(V)); me.vertices.foreach_set('co',np.column_stack([V[:,0],-V[:,2],V[:,1]]).astype('f4').ravel()); k=F.shape[1]
    me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.astype('i4').ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',(np.arange(len(F))*k).astype('i4')); me.polygons.foreach_set('use_smooth',np.full(len(F),smooth))
    l=me.uv_layers.new(name='uv'); P=V[F.ravel()]; l.data.foreach_set('uv',P[:,[0,2]].astype('f4').ravel()); l=me.uv_layers.new(name='long'); l.data.foreach_set('uv',P[:,[0,2]].astype('f4').ravel())
    a=me.attributes.new('col','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.column_stack([col,np.ones(len(V))]).astype('f4').ravel()); me.update(calc_edges=True); return me
