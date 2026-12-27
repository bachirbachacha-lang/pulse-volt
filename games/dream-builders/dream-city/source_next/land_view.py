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
    if NAME not in('city',): return
    sand,rock=np.array(lin('#dec092')),np.array(lin('#ba8e6a'))
    x=np.concatenate([np.arange(land.EDGE[0],-324,8.),np.arange(-324,908.1,4.)]); z=np.arange(land.EDGE[2],land.EDGE[3]+.1,6.); X,Z=np.meshgrid(x,z,indexing='ij'); h,r=land.height(X,Z); V,F=grid(x,z,h+.06); mid=V[F].mean(1); out=land.desert(mid[:,0],mid[:,2]);
    for q in land.PONDS: out=out&~((abs(mid[:,0]-q[0])<39)&(abs(mid[:,2]-q[1])<39))
    ok=out&seen(mid,eye,fw,half,60)
    if clip: ok&=(mid[:,0]>clip[0]-900)&(mid[:,0]<clip[1]+900)
    F=F[ok]; q=r.ravel()[F]; way=(q==2).mean(1)>=.5; k=((q==1).mean(1)>.5)&~way; put(sc,geo,'dunes',V,F[~k&~way],sand,mat('Sand')); put(sc,geo,'rocks',V,F[k],rock,mat('Sandstone')); put(sc,geo,'track',V,F[way],np.array(lin('#b08c62')),mat('Sand'))
    for q in land.PONDS: x=np.arange(q[0]-40,q[0]+40.1,1.6); z=np.arange(q[1]-40,q[1]+40.1,1.6); X,Z=np.meshgrid(x,z,indexing='ij'); V,F=grid(x,z,land.height(X,Z)[0]+.07); put(sc,geo,'pond',V,F,sand,mat('Sand'))
    x=np.arange(904,1030.1,2.); z=np.arange(-1200,900.1,2. if eye[0]>600 else 6.); X,Z=np.meshgrid(x,z,indexing='ij'); V,F=grid(x,z,land.beach(X,Z)+.14); mid=V[F].mean(1); put(sc,geo,'beach',V,F[seen(mid,eye,fw,half,60)],sand,mat('Sand'))
    for q in land.ISLES:
        R=q[2]*1.3; x=np.arange(q[0]-R,q[0]+R,2.); z=np.arange(q[1]-R,q[1]+R,2.); X,Z=np.meshgrid(x,z,indexing='ij'); h=land.isle(q,X,Z); V,F=grid(x,z,h); st=np.maximum(abs(land.isle(q,X+3,Z)-h),abs(land.isle(q,X,Z+3)-h)).ravel(); green=((h.ravel()>4)&(st<2.6))[F].mean(1)>.5; low=(h.ravel()[F].mean(1)<-2)&~green
        put(sc,geo,'isle',V,F[green],np.array(lin('#5c803e')),mat('Grass')); put(sc,geo,'isle',V,F[low],sand,mat('Sand')); put(sc,geo,'isle',V,F[~green&~low],np.array(lin('#847a70')),mat('Rock'))
