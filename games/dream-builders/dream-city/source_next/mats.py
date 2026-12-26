"""Materials for the preview pictures. Each one imitates the Roblox material with the same name (texture, bumps, shine) with Blender's own noise. Colours come from the parts."""
import bpy
class T:
    """small helper to write node graphs"""
    def __init__(s,tree): s.t=tree; s.n=tree.nodes; s.l=tree.links
    def node(s,kind,**kw):
        x=s.n.new('ShaderNode'+kind)
        for k,v in kw.items(): setattr(x,k,v)
        return x
    def put(s,sock,v):
        if hasattr(v,'is_output') or isinstance(v,bpy.types.NodeSocket): s.l.new(v,sock)
        else: sock.default_value=v
    def math(s,op,a,b=0.,c=None,clamp=False):
        x=s.node('Math',operation=op,use_clamp=clamp); s.put(x.inputs[0],a); s.put(x.inputs[1],b)
        if c is not None: s.put(x.inputs[2],c)
        return x.outputs[0]
    def vmath(s,op,a,b=(0,0,0)):
        x=s.node('VectorMath',operation=op); s.put(x.inputs[0],a); s.put(x.inputs[1],b); return x.outputs[0]
    def noise(s,vec,scale,detail=3.,rough=.55,dist=0.):
        x=s.node('TexNoise'); s.put(x.inputs['Vector'],vec); x.inputs['Scale'].default_value=scale; x.inputs['Detail'].default_value=detail; x.inputs['Roughness'].default_value=rough; x.inputs['Distortion'].default_value=dist; return x.outputs[0]
    def voro(s,vec,scale,feature='F1',out='Distance',rand=1.):
        x=s.node('TexVoronoi',feature=feature); s.put(x.inputs['Vector'],vec); x.inputs['Scale'].default_value=scale; x.inputs['Randomness'].default_value=rand; return x.outputs[out]
    def ramp(s,f,a,b,lo=0.,hi=1.):
        x=s.node('MapRange',clamp=True); s.put(x.inputs[0],f); x.inputs[1].default_value=a; x.inputs[2].default_value=b; x.inputs[3].default_value=lo; x.inputs[4].default_value=hi; return x.outputs[0]
    def scale(s,vec,k): return s.vmath('MULTIPLY',vec,k)
    def mix(s,f,a,b,mode='MIX'):
        x=s.node('Mix',data_type='RGBA',blend_type=mode); s.put(x.inputs[0],f); s.put(x.inputs[6],a); s.put(x.inputs[7],b); return x.outputs[2]
    def shade(s,col,f):
        """colour times a grey value"""
        x=s.node('CombineColor'); [s.put(x.inputs[i],f) for i in range(3)]; return s.mix(1.,col,x.outputs[0],'MULTIPLY')
    def bump(s,h,strength=.3,dist=.05,normal=None):
        x=s.node('Bump'); s.put(x.inputs['Height'],h); x.inputs['Strength'].default_value=strength; x.inputs['Distance'].default_value=dist
        if normal is not None: s.l.new(normal,x.inputs['Normal'])
        return x.outputs[0]
    def brick(s,uv,w,h,mortar,off=.5,smooth=.1,rnd=0.):
        x=s.node('TexBrick',offset=off); s.put(x.inputs['Vector'],uv); x.inputs['Scale'].default_value=1; x.inputs['Brick Width'].default_value=w; x.inputs['Row Height'].default_value=h; x.inputs['Mortar Size'].default_value=mortar; x.inputs['Mortar Smooth'].default_value=smooth; x.inputs['Bias'].default_value=0
        x.inputs['Color1'].default_value=(0,0,0,1); x.inputs['Color2'].default_value=(1,1,1,1); x.inputs['Mortar'].default_value=(.5,.5,.5,1)
        g=s.node('SeparateColor'); s.l.new(x.outputs['Color'],g.inputs[0]); return g.outputs[0],x.outputs['Factor' if 'Factor' in x.outputs else 'Fac']   # (0..1 per brick, 1 in the gap)
def make(mat,tr,refl,mode,haze,st=''):
    m=bpy.data.materials.new(f'{mat}{tr}{refl}{st}'); m.use_nodes=True; s=T(m.node_tree); b=s.n['Principled BSDF']; out=s.n['Material Output']; day=mode not in('dusk','night')
    col=s.node('Attribute',attribute_name='col').outputs['Color']; uv=s.node('UVMap',uv_map='uv').outputs[0]; pos=s.node('NewGeometry').outputs['Position']; I=b.inputs
    ro=.5; me=0.; spec=.5; h=None; k=.3; dist=.05; c=col
    if mat=='SmoothPlastic': ro=.42; spec=.4
    elif mat=='Plaster':
        a=s.noise(pos,.35,4); f=s.noise(pos,5,5,.65); c=s.shade(col,s.math('ADD',s.ramp(a,.3,.7,.93,1.03),s.ramp(f,.3,.7,-.035,.035))); h=f; k=.25; dist=.04; ro=.9
    elif mat=='Concrete':
        a=s.noise(pos,.22,5,.6); f=s.noise(pos,3.2,6,.7); v=s.voro(pos,2.6); c=s.shade(col,s.math('MULTIPLY',s.math('ADD',s.ramp(a,.3,.72,.82,1.08),s.ramp(f,.3,.7,-.07,.07)),s.ramp(v,.0,.09,.72,1.))); h=s.math('ADD',f,s.ramp(v,0,.1,-.5,0)); k=.35; dist=.04; ro=.88
    elif mat=='Brick':
        r,g=s.brick(uv,1.15,.42,.028); f=s.noise(pos,5,5,.7); a=s.noise(pos,.16,3); face=s.shade(col,s.math('ADD',s.math('MULTIPLY',s.ramp(r,0,1,.74,1.18),s.ramp(a,.3,.7,.9,1.06)),s.ramp(f,.3,.7,-.09,.09))); c=s.mix(g,face,s.mix(.6,s.shade(col,.95),(.52,.49,.45,1))); h=s.math('ADD',s.math('MULTIPLY',g,-1.),s.math('MULTIPLY',f,.35)); k=.7; dist=.06; ro=.88
    elif mat in('Limestone','Sandstone'):
        a=s.noise(s.scale(pos,(1,1,3.2) if mat=='Sandstone' else (1,1,1)),.3,5,.6); f=s.noise(pos,4,6,.7); v=s.voro(pos,1.4); c=s.shade(col,s.math('ADD',s.ramp(a,.3,.7,.86,1.06),s.ramp(f,.3,.7,-.06,.06))); h=s.math('ADD',f,s.ramp(v,0,.12,-.3,0)); k=.3; ro=.85
    elif mat=='Marble':
        w=s.noise(pos,.5,6,.6,1.6); z=s.math('ABSOLUTE',s.math('SUBTRACT',w,.5)); w2=s.noise(pos,1.5,6,.65,1.2); z2=s.math('ABSOLUTE',s.math('SUBTRACT',w2,.5)); c=s.shade(col,s.math('MULTIPLY',s.ramp(z,0,.035,.72,1.),s.ramp(z2,0,.02,.9,1.))); ro=.16
    elif mat=='Granite':
        v=s.voro(pos,9,out='Color'); g=s.node('SeparateColor'); s.l.new(v,g.inputs[0]); c=s.shade(col,s.ramp(g.outputs[0],0,1,.78,1.12)); ro=.32
    elif mat in('Slate','Basalt'):
        f=s.noise(pos,1.6,7,.7); a=s.noise(pos,.3,3); c=s.shade(col,s.math('ADD',s.ramp(f,.3,.7,.8,1.1),s.ramp(a,.3,.7,-.06,.06))); h=f; k=.45; ro=.7
    elif mat=='Rock':
        f=s.noise(pos,.42,9,.68); v=s.voro(s.vmath('ADD',pos,s.scale(s.node('TexNoise').outputs[1],(1.5,1.5,1.5))),.33,'DISTANCE_TO_EDGE'); c=s.shade(col,s.math('MULTIPLY',s.ramp(f,.28,.72,.62,1.22),s.ramp(v,0,.05,.7,1.))); h=s.math('ADD',s.math('MULTIPLY',f,3.),s.ramp(v,0,.08,-.5,0)); k=.8; dist=.3; ro=.92
    elif mat=='Asphalt':
        a=s.noise(pos,.07,4,.6); f=s.voro(pos,7,out='Color'); g=s.node('SeparateColor'); s.l.new(f,g.inputs[0]); w=s.noise(pos,.33,3,.6,2.); cr=s.math('ABSOLUTE',s.math('SUBTRACT',w,.5)); c=s.shade(col,s.math('MULTIPLY',s.math('ADD',s.ramp(a,.3,.7,.8,1.1),s.ramp(g.outputs[0],0,1,-.13,.16)),s.ramp(cr,0,.0025,.75,1.))); h=g.outputs[0]; k=.45; dist=.03; ro=.92
    elif mat=='Pavement':
        r,g=s.brick(uv,2.,2.,.03,.0); f=s.noise(pos,2.6,6,.7); a=s.noise(pos,.12,4); c=s.shade(col,s.math('MULTIPLY',s.math('ADD',s.math('MULTIPLY',s.ramp(r,0,1,.9,1.05),s.ramp(a,.3,.7,.86,1.05)),s.ramp(f,.3,.7,-.06,.06)),s.ramp(g,0,1,1.,.6))); h=s.math('ADD',s.math('MULTIPLY',g,-1.),s.math('MULTIPLY',f,.3)); k=.45; ro=.9
    elif mat=='Cobblestone':
        x=s.node('TexVoronoi',feature='DISTANCE_TO_EDGE'); s.l.new(s.scale(uv,(1,1,0)),x.inputs['Vector']); x.inputs['Scale'].default_value=.95; x.inputs['Randomness'].default_value=.72; e=x.outputs[0]; q=s.voro(s.scale(uv,(1,1,0)),.95,out='Color',rand=.72); g=s.node('SeparateColor'); s.l.new(q,g.inputs[0]); f=s.noise(pos,3,5,.7)
        c=s.shade(col,s.math('MULTIPLY',s.math('ADD',s.ramp(g.outputs[0],0,1,.74,1.14),s.ramp(f,.3,.7,-.08,.08)),s.ramp(e,.015,.08,.45,1.))); h=s.math('ADD',s.ramp(e,0,.2,-1,.4),s.math('MULTIPLY',f,.2)); k=.7; dist=.09; ro=.82
    elif mat=='Pebble':
        e=s.voro(pos,1.6,'DISTANCE_TO_EDGE'); q=s.voro(pos,1.6,out='Color'); g=s.node('SeparateColor'); s.l.new(q,g.inputs[0]); c=s.shade(col,s.math('MULTIPLY',s.ramp(g.outputs[0],0,1,.7,1.2),s.ramp(e,.01,.08,.5,1.))); h=s.ramp(e,0,.2,-1,.4); k=.7; ro=.8
    elif mat in('Grass','LeafyGrass'):
        big=s.noise(pos,.05 if mat=='Grass' else .4,4); 
        if mat=='Grass':
            f=s.noise(pos,2.4,8,.78); q=s.voro(pos,5.5,out='Color'); g=s.node('SeparateColor'); s.l.new(q,g.inputs[0]); v=s.math('MULTIPLY',s.ramp(big,.3,.7,.78,1.16),s.math('ADD',s.ramp(f,.28,.72,.62,1.3),s.ramp(g.outputs[0],0,1,-.13,.13))); c=s.mix(s.ramp(big,.45,.75,0.,.3),s.shade(col,v),(.36,.36,.10,1)); h=f; k=.9; dist=.16
        else:
            q=s.voro(pos,2.9,out='Color'); d_=s.voro(pos,2.9); g=s.node('SeparateColor'); s.l.new(q,g.inputs[0]); q2=s.voro(pos,6.5,out='Color'); g2=s.node('SeparateColor'); s.l.new(q2,g2.inputs[0]); v=s.math('MULTIPLY',s.math('MULTIPLY',s.ramp(g.outputs[0],0,1,.72,1.4),s.ramp(g2.outputs[0],0,1,.8,1.22)),s.ramp(d_,.1,.38,1.12,.66)); c=s.mix(s.ramp(g.outputs[1],.72,1,0.,.35),s.shade(col,v),(.33,.42,.06,1)); h=s.math('ADD',s.math('MULTIPLY',d_,-2.4),s.math('MULTIPLY',g.outputs[2],.9)); k=1.; dist=.3
        ro=.82; spec=.25
    elif mat in('Ground','Mud'):
        f=s.noise(pos,1.6,8,.72); v=s.voro(pos,3); c=s.shade(col,s.math('MULTIPLY',s.ramp(f,.28,.72,.62,1.25),s.ramp(v,0,.12,.75,1.))); h=f; k=.8; dist=.12; ro=.95
    elif mat=='Sand':
        a=s.noise(pos,.045,5,.6); f=s.noise(pos,9,4,.8); w=s.node('TexWave',bands_direction='DIAGONAL'); s.l.new(s.scale(pos,(1,.45,1)),w.inputs['Vector']); w.inputs['Scale'].default_value=.42; w.inputs['Distortion'].default_value=7; w.inputs['Detail'].default_value=3; w.inputs['Detail Scale'].default_value=.6; c=s.shade(col,s.math('ADD',s.ramp(a,.3,.7,.86,1.06),s.math('ADD',s.ramp(f,.3,.7,-.05,.05),s.ramp(w.outputs[1],0,1,-.045,.03)))); h=s.math('ADD',w.outputs[1],s.math('MULTIPLY',f,.35)); k=.35; dist=.1; ro=.95; spec=.2
    elif mat=='Snow': f=s.noise(pos,.7,6,.6); c=s.shade(col,s.ramp(f,.3,.7,.93,1.02)); h=f; k=.4; dist=.15; ro=.7
    elif mat=='Ice': f=s.noise(pos,.5,6,.6,1.); c=s.shade(col,s.ramp(f,.3,.7,.88,1.05)); h=f; k=.08; ro=.1
    elif mat in('Wood','WoodPlanks'):
        # the grain runs along the longer side of the board (uv2 has the long side first)
        u2=s.node('UVMap',uv_map='long').outputs[0]; 
        if mat=='WoodPlanks': r,g=s.brick(u2,7.,.85,.02,.37)
        rnd=s.math('MULTIPLY',r,9.) if mat=='WoodPlanks' else s.node('Attribute',attribute_name='rnd').outputs['Fac']
        x=s.node('SeparateXYZ'); s.l.new(u2,x.inputs[0]); y=s.node('CombineXYZ'); s.l.new(s.math('MULTIPLY',x.outputs[0],.22),y.inputs[0]); s.l.new(s.math('MULTIPLY',x.outputs[1],2.6),y.inputs[1]); s.l.new(s.math('MULTIPLY',rnd,7.),y.inputs[2])
        f=s.noise(y.outputs[0],1.5,7,.62,.9); f2=s.noise(s.scale(y.outputs[0],(1,6,1)),2.4,3,.6); v=s.math('ADD',s.ramp(f,.28,.72,.74,1.16),s.ramp(f2,.3,.7,-.07,.07))
        if mat=='WoodPlanks': v=s.math('MULTIPLY',s.math('MULTIPLY',v,s.ramp(r,0,1,.83,1.12)),s.ramp(g,0,1,1.,.42)); h=s.math('ADD',s.math('MULTIPLY',g,-1.),s.math('MULTIPLY',f2,.2)); k=.4
        else: h=f2; k=.12
        c=s.shade(col,v); ro=.5; spec=.4
    elif mat=='Fabric':
        x=s.node('SeparateXYZ'); s.l.new(uv,x.inputs[0]); a=s.math('SINE',s.math('MULTIPLY',x.outputs[0],62.)); q=s.math('SINE',s.math('MULTIPLY',x.outputs[1],62.)); w=s.math('MULTIPLY',a,q); n=s.noise(pos,1.1,4); c=s.shade(col,s.math('ADD',s.ramp(n,.3,.7,.93,1.05),s.ramp(w,-1,1,-.06,.06))); h=w; k=.25; dist=.015; ro=.95; I['Sheen Weight'].default_value=.25; I['Sheen Roughness'].default_value=.5
    elif mat=='Carpet':
        f=s.noise(pos,14,3,.8); n=s.noise(pos,.8,4); c=s.shade(col,s.math('ADD',s.ramp(n,.3,.7,.92,1.05),s.ramp(f,.3,.7,-.12,.12))); h=f; k=.55; dist=.04; ro=1.; I['Sheen Weight'].default_value=.35
    elif mat=='Leather': v=s.voro(pos,11,'DISTANCE_TO_EDGE'); n=s.noise(pos,1.2,4); c=s.shade(col,s.ramp(n,.3,.7,.88,1.08)); h=s.ramp(v,0,.12,-1,0); k=.25; dist=.012; ro=.42
    elif mat=='Metal': n=s.noise(s.scale(pos,(1,1,1)),1.4,5,.6); c=s.shade(col,s.ramp(n,.3,.7,.92,1.05)); me=.9; ro=.34
    elif mat=='CorrodedMetal': n=s.noise(pos,1.2,8,.7); c=s.mix(s.ramp(n,.42,.6),col,(.28,.11,.04,1)); me=.4; ro=.75; h=n
    elif mat=='DiamondPlate': c=col; me=.9; ro=.35
    elif mat=='CeramicTiles':
        r,g=s.brick(uv,1.,1.,.022,.0); c=s.mix(g,s.shade(col,s.ramp(r,0,1,.93,1.04)),s.mix(.5,s.shade(col,.7),(.6,.6,.58,1))); h=s.math('MULTIPLY',g,-1.); k=.35; dist=.03; ro=.18
    elif mat=='RoofShingles':
        r,g=s.brick(uv,.95,.62,.022); x=s.node('SeparateXYZ'); s.l.new(uv,x.inputs[0]); w=s.math('FRACT',s.math('DIVIDE',x.outputs[1],.62)); f=s.noise(pos,5,4,.7); c=s.shade(col,s.math('MULTIPLY',s.math('ADD',s.ramp(r,0,1,.68,1.2),s.ramp(f,.3,.7,-.1,.1)),s.math('MULTIPLY',s.ramp(g,0,1,1.,.4),s.ramp(w,0,.22,.62,1.)))); h=s.math('SUBTRACT',s.math('MULTIPLY',w,-.8),g); k=.6; dist=.07; ro=.9
    elif mat=='ClayRoofTiles':
        x=s.node('SeparateXYZ'); s.l.new(uv,x.inputs[0]); w=s.math('FRACT',s.math('DIVIDE',x.outputs[1],1.05)); q=s.math('ABSOLUTE',s.math('SINE',s.math('MULTIPLY',x.outputs[0],3.4907))); r,g=s.brick(uv,.9,1.05,.01,.0); f=s.noise(pos,2.5,5,.7); c=s.shade(col,s.math('MULTIPLY',s.math('ADD',s.ramp(r,0,1,.72,1.15),s.ramp(f,.3,.7,-.1,.1)),s.math('MULTIPLY',s.ramp(q,0,.42,.38,1.),s.ramp(w,0,.12,.5,1.)))); h=s.math('ADD',q,s.math('MULTIPLY',w,-.45)); k=.9; dist=.22; ro=.82
    elif mat=='Rubber': f=s.voro(pos,9,out='Color'); g=s.node('SeparateColor'); s.l.new(f,g.inputs[0]); c=s.shade(col,s.ramp(g.outputs[0],0,1,.86,1.1)); h=g.outputs[0]; k=.25; dist=.02; ro=.88
    elif mat=='Cardboard': f=s.noise(s.scale(pos,(1,1,4)),3,5,.7); c=s.shade(col,s.ramp(f,.3,.7,.86,1.08)); ro=.95
    elif mat=='Glass': ro=.03
    elif mat=='Neon':                                                                        # white lamps are bright, coloured ones keep their colour
        s.l.new(col,I['Emission Color']); I['Emission Strength'].default_value=1.3
        if mode in('in','dusk','night'): g=s.node('SeparateColor'); s.l.new(col,g.inputs[0]); s.l.new(s.math('ADD',s.math('MULTIPLY',s.math('MINIMUM',s.math('MINIMUM',g.outputs[0],g.outputs[1]),g.outputs[2]),3.9),.6),I['Emission Strength'])
    s.put(I['Base Color'],c); I['Roughness'].default_value=ro; I['Metallic'].default_value=me; I['Specular IOR Level'].default_value=spec
    if refl>0 and mat!='Glass': I['Coat Weight'].default_value=min(1,refl*5); I['Coat Roughness'].default_value=.06; ro=min(ro,.35); I['Roughness'].default_value=ro
    if refl>=.4: I['Metallic'].default_value=1.; I['Roughness'].default_value=.02                       # a mirror
    if h is not None: s.l.new(s.bump(h,k,dist),I['Normal'])
    sh=b.outputs[0]
    if st in('sea','water_deep','water','water_clear'):
        w1=s.noise(s.scale(pos,(1,1.7,1)),.16 if st=='sea' else .5,5,.6,.6); w2=s.noise(pos,.9 if st=='sea' else 1.7,4,.6,.5); s.l.new(s.bump(s.math('ADD',w1,s.math('MULTIPLY',w2,.3)),.5 if st=='sea' else .22,.9 if st=='sea' else .12),I['Normal']); I['Roughness'].default_value=.05; I['Specular IOR Level'].default_value=.55
        if st!='sea':
            tn=s.node('BsdfTransparent'); s.put(tn.inputs[0],s.mix(.35,(1,1,1,1),col)); x=s.node('MixShader'); x.inputs[0].default_value=.36 if st=='water_deep' else .3; s.l.new(tn.outputs[0],x.inputs[1]); s.l.new(sh,x.inputs[2]); sh=x.outputs[0]
        else: s.put(I['Base Color'],s.mix(s.ramp(s.noise(pos,.012,4),.35,.65),(.012,.13,.19,1),(.02,.25,.31,1)))
    elif tr>0:
        # see-through: more mirror at a flat angle, as real glass
        fr=s.node('LayerWeight'); fr.inputs[0].default_value=.12; tn=s.node('BsdfTransparent'); s.put(tn.inputs[0],s.mix(.55,(1,1,1,1),col)); x=s.node('MixShader'); base=(1-tr)*(.5 if mat=='Glass' else 1)
        s.l.new(s.math('ADD',s.math('MULTIPLY',fr.outputs[0],.75),base,clamp=True),x.inputs[0]); s.l.new(tn.outputs[0],x.inputs[1]); s.l.new(sh,x.inputs[2]); sh=x.outputs[0]
    if haze:                                               # far things fade into the air, like Roblox's Atmosphere
        cam=s.node('CameraData').outputs['View Distance']; f=s.math('SUBTRACT',1.,s.math('EXPONENT',s.math('MULTIPLY',cam,-haze[0]))); lp=s.node('LightPath'); f=s.math('MULTIPLY',f,lp.outputs['Is Camera Ray']); em=s.node('Emission'); em.inputs[0].default_value=(*haze[1],1); em.inputs[1].default_value=haze[2]; x=s.node('MixShader'); s.l.new(f,x.inputs[0]); s.l.new(sh,x.inputs[1]); s.l.new(em.outputs[0],x.inputs[2]); sh=x.outputs[0]
    s.l.new(sh,out.inputs[0]); return m
