# Wspólne narzędzia do renderów piętra. Wejście w cm w układzie rzutu (x w prawo, y w dół), wyjście w metrach: X=x, Y=-y.
import bpy, math, random
from mathutils import Vector
T=math.tan(math.radians(42))
def H(x,y):  # wysokość sufitu [cm], ten sam model co na stronie
    d=112+T*min(y,802-y)
    l=207+T*(191-abs(x-531)) if y<401 else 192+T*(156-abs(x-531))
    return min(282,max(d,l))
def V(x,y,z): return (x/100,-y/100,z/100)
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
M={}
def _mat(n):
    m=bpy.data.materials.new(n); m.use_nodes=True; t=m.node_tree; return m,t,t.nodes['Principled BSDF']
def _n(t,k,**kw):
    n=t.nodes.new(k)
    for a,v in kw.items():
        if a in n.inputs: n.inputs[a].default_value=v
        else: setattr(n,a,v)
    return n
def farba(n,c,r=.6,bump=0,skala=300,**kw):
    if n in M: return M[n]
    m,t,b=_mat(n); b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r
    for k,v in kw.items(): b.inputs[k.replace('_',' ')].default_value=v
    if bump:
        g=_n(t,'ShaderNodeNewGeometry'); z=_n(t,'ShaderNodeTexNoise',Scale=skala,Detail=3.); q=_n(t,'ShaderNodeBump',Strength=bump,Distance=.004)
        t.links.new(g.outputs['Position'],z.inputs['Vector']); t.links.new(z.outputs[0],q.inputs['Height']); t.links.new(q.outputs[0],b.inputs['Normal'])
    M[n]=m; return m
def swiatlo(n,c,s):
    if n in M: return M[n]
    m,t,b=_mat(n); b.inputs['Base Color'].default_value=(*c,1); b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=s; M[n]=m; return m
def drewno(n,c1,c2,os='z',deski=False,r=.4):
    """os: kierunek słojów x/y/z; deski=True rysuje podłogę z desek wzdłuż osi y"""
    if n in M: return M[n]
    m,t,b=_mat(n); L=t.links.new; g=_n(t,'ShaderNodeNewGeometry'); mp=_n(t,'ShaderNodeMapping'); s={'x':(1.2,16,16),'y':(16,1.2,16),'z':(16,16,1.2)}[os]
    mp.inputs['Scale'].default_value=s; L(g.outputs['Position'],mp.inputs['Vector'])
    z=_n(t,'ShaderNodeTexNoise',Scale=2.2,Detail=9.,Roughness=.62,Distortion=.7); L(mp.outputs[0],z.inputs['Vector'])
    cr=_n(t,'ShaderNodeValToRGB'); cr.color_ramp.elements[0].position=.32; cr.color_ramp.elements[1].position=.72
    cr.color_ramp.elements[0].color=(*c1,1); cr.color_ramp.elements[1].color=(*c2,1); L(z.outputs[0],cr.inputs[0]); kol=cr.outputs[0]
    bp=_n(t,'ShaderNodeBump',Strength=.12,Distance=.002); L(z.outputs[0],bp.inputs['Height'])
    if deski:
        m2=_n(t,'ShaderNodeMapping'); m2.inputs['Rotation'].default_value=(0,0,math.pi/2); L(g.outputs['Position'],m2.inputs['Vector'])
        br=_n(t,'ShaderNodeTexBrick'); br.offset=.37; br.inputs['Scale'].default_value=1; br.inputs['Brick Width'].default_value=1.9; br.inputs['Row Height'].default_value=.19; br.inputs['Mortar Size'].default_value=.0016
        br.inputs['Color1'].default_value=(.62,.62,.62,1); br.inputs['Color2'].default_value=(1.25,1.2,1.15,1); br.inputs['Mortar'].default_value=(.12,.1,.09,1); L(m2.outputs[0],br.inputs['Vector'])
        mx=_n(t,'ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY'); mx.inputs[0].default_value=1; L(kol,mx.inputs[6]); L(br.outputs[0],mx.inputs[7]); kol=mx.outputs[2]
    L(kol,b.inputs['Base Color']); L(bp.outputs[0],b.inputs['Normal']); b.inputs['Roughness'].default_value=r; M[n]=m; return m
def marmur():
    if 'marmur' in M: return M['marmur']
    m,t,b=_mat('marmur'); L=t.links.new; g=_n(t,'ShaderNodeNewGeometry'); z=_n(t,'ShaderNodeTexNoise',Scale=5.,Detail=6.); mx=_n(t,'ShaderNodeVectorMath',operation='MULTIPLY_ADD')
    mx.inputs[1].default_value=(.16,.16,.16); L(g.outputs['Position'],z.inputs['Vector']); L(z.outputs[1],mx.inputs[0]); L(g.outputs['Position'],mx.inputs[2])
    v=_n(t,'ShaderNodeTexVoronoi',Scale=9.); v.feature='DISTANCE_TO_EDGE'; L(mx.outputs[0],v.inputs['Vector'])
    cr=_n(t,'ShaderNodeValToRGB'); e=cr.color_ramp.elements; e[0].position=.0; e[0].color=(.05,.03,.03,1); e[1].position=.16; e[1].color=(.86,.82,.77,1); k=e.new(.05); k.color=(.33,.24,.21,1)
    L(v.outputs[0],cr.inputs[0]); L(cr.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.15; M['marmur']=m; return m
def styl():
    farba('sciana',(.80,.755,.70),.75,.03,120); farba('sufit',(.86,.83,.79),.85); farba('biel',(.84,.80,.75),.4)
    drewno('orzech',(.022,.012,.008),(.085,.046,.028),'z'); drewno('orzechx',(.022,.012,.008),(.085,.046,.028),'x'); drewno('orzechy',(.022,.012,.008),(.085,.046,.028),'y')
    drewno('podloga',(.055,.026,.014),(.17,.088,.048),'y',True,.36)
    farba('boucle',(.74,.67,.58),.95,.9,170); farba('len',(.50,.42,.34),.9,.5,420); farba('braz',(.075,.048,.036),.92,.6,240); farba('bordo',(.16,.018,.02),.9,.6,260)
    farba('dywan',(.52,.46,.39),1,1.,150); farba('mosiadz',(.62,.40,.18),.28,Metallic=1.); farba('czern',(.012,.011,.011),.45); farba('ceramika',(.78,.73,.66),.5); farba('szklo',(1,1,1),.12,Transmission_Weight=.9,IOR=1.3)
    swiatlo('led',(1,.62,.30),9); swiatlo('abazur',(1,.70,.42),2.2); marmur()
def mesh(n,v,f,mat,smooth=False):
    me=bpy.data.meshes.new(n); me.from_pydata(v,[],f); me.update(); o=bpy.data.objects.new(n,me); bpy.context.collection.objects.link(o)
    if mat: me.materials.append(M[mat] if isinstance(mat,str) else mat)
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    return o
def faza(o,w,seg=3,sub=0):
    b=o.modifiers.new('b','BEVEL'); b.width=w; b.segments=seg; b.limit_method='ANGLE'
    if sub: s=o.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=sub
    o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); 
    return o
def box(x0,y0,z0,x1,y1,z1,mat,f=.25,seg=2):
    v=[V(x,y,z) for z in(z0,z1) for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))]
    o=mesh('b',v,[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],mat)
    o.data.validate(); 
    import bmesh; bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free()
    return faza(o,f/100,seg) if f else o
def poduszka(x0,y0,z0,x1,y1,z1,mat,r=9): # miękka bryła
    o=box(x0,y0,z0,x1,y1,z1,mat,0); d=min(abs(x1-x0),abs(y1-y0),abs(z1-z0)); return faza(o,min(r,d*.48)/100,6)
def walec(x,y,z0,z1,r,mat,r2=None,n=40):
    r2=r if r2 is None else r2; v=[]
    for z,q in((z0,r),(z1,r2)): v+=[V(x+q*math.cos(i*2*math.pi/n),y+q*math.sin(i*2*math.pi/n),z) for i in range(n)]
    o=mesh('w',v,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))],mat); m=o.modifiers.new('e','BEVEL'); m.width=.002; m.segments=2; m.limit_method='ANGLE'
    o.data.polygons.foreach_set('use_smooth',[len(p.vertices)==4 for p in o.data.polygons]); return o
def toczone(x,y,prof,mat,n=40): # prof: [(r,z)]
    v=[V(x+r*math.cos(i*2*math.pi/n),y+r*math.sin(i*2*math.pi/n),z) for r,z in prof for i in range(n)]
    f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(prof)-1) for i in range(n)]+[tuple(range(n))[::-1]]
    return mesh('t',v,f,mat,True)
def kula(x,y,z,r,mat):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r/100,location=V(x,y,z),segments=20,ring_count=12); o=bpy.context.object; o.data.materials.append(M[mat]); bpy.ops.object.shade_smooth(); return o
def rura(pts,r,mat,zam=False,res=3):
    c=bpy.data.curves.new('c','CURVE'); c.dimensions='3D'; c.bevel_depth=r/100; c.bevel_resolution=res; s=c.splines.new('POLY'); s.points.add(len(pts)-1); s.use_cyclic_u=zam
    for p,q in zip(s.points,pts): p.co=(*V(*q),1)
    o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); c.materials.append(M[mat]); c.use_fill_caps=True; return o
def tri(xs,ys,i,j,n): # przekątna dobrana do załamania sufitu, żeby krawędzie były gładkie
    a,b,c,d=j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i; m=H((xs[i]+xs[i+1])/2,(ys[j]+ys[j+1])/2)
    ac=(H(xs[i],ys[j])+H(xs[i+1],ys[j+1]))/2; bd=(H(xs[i+1],ys[j])+H(xs[i],ys[j+1]))/2
    return [(a,b,c),(a,c,d)] if abs(ac-m)<=abs(bd-m) else [(a,b,d),(b,c,d)]
def sufit(rects,krok=2):
    for a,b,c,d in rects:
        xs=[a+(c-a)*i/round((c-a)/krok) for i in range(round((c-a)/krok)+1)]; ys=[b+(d-b)*i/round((d-b)/krok) for i in range(round((d-b)/krok)+1)]; n=len(xs)
        mesh('sufit',[V(x,y,H(x,y)) for y in ys for x in xs],[f for j in range(len(ys)-1) for i in range(n-1) for f in tri(xs,ys,i,j,n)],'sufit')
def sciana(x0,y0,x1,y1,otw=(),mat='sciana',z0=0,gleb=None):
    """otw: (od,do,dol,gora) w cm wzdłuż ściany; gora może być funkcją odległości; gleb=(dx,dy) rysuje ościeża"""
    L=math.hypot(x1-x0,y1-y0); cut={0,L}|{i*2. for i in range(int(L/2)+1)}
    for o in otw: cut|={o[0],o[1]}
    s=sorted(c for c in cut if 0<=c<=L); P=lambda q:(x0+(x1-x0)*q/L,y0+(y1-y0)*q/L); v=[];f=[]
    def quad(a,b,za,zb,ta,tb):
        k=len(v); v.extend([V(*P(a),za),V(*P(b),zb),V(*P(b),tb),V(*P(a),ta)]); f.append((k,k+1,k+2,k+3))
    g=lambda o,q:o[3](q) if callable(o[3]) else o[3]
    for a,b in zip(s,s[1:]):
        if b-a<1e-6: continue
        ta,tb=H(*P(a)),H(*P(b)); o=next((o for o in otw if o[0]-1e-6<=a and b<=o[1]+1e-6),None)
        if o:
            if o[2]>z0: quad(a,b,z0,z0,o[2],o[2])
            quad(a,b,g(o,a),g(o,b),ta,tb)
            if gleb:
                dx,dy=gleb
                for za,zb in((o[2],o[2]),(g(o,a),g(o,b))):
                    k=len(v); pa,pb=P(a),P(b); v.extend([V(*pa,za),V(*pb,zb),V(pb[0]+dx,pb[1]+dy,zb),V(pa[0]+dx,pa[1]+dy,za)]); f.append((k,k+1,k+2,k+3))
        else: quad(a,b,z0,z0,ta,tb)
    if gleb:
        for o in otw:
            for q in(o[0],o[1]):
                k=len(v); p=P(q); dx,dy=gleb; v.extend([V(*p,o[2]),V(p[0]+dx,p[1]+dy,o[2]),V(p[0]+dx,p[1]+dy,g(o,q)),V(*p,g(o,q))]); f.append((k,k+1,k+2,k+3))
    return mesh('sciana',v,f,mat)
def listwa(x0,y0,x1,y1,nx,ny,h=12,g=1.6,mat='biel'): # listwa przypodłogowa, (nx,ny) = kierunek do pokoju
    box(min(x0,x1,x0+nx*g,x1+nx*g),min(y0,y1,y0+ny*g,y1+ny*g),0,max(x0,x1,x0+nx*g,x1+nx*g),max(y0,y1,y0+ny*g,y1+ny*g),h,mat,.4)
def rama(x0,y0,x1,y1,z0,z1,nx=0,ny=0,mat='biel',r=1.1): # sztukateria: ramka na ścianie
    q=.6; pts=[(x0+nx*q,y0+ny*q,z0),(x1+nx*q,y1+ny*q,z0),(x1+nx*q,y1+ny*q,z1 if not callable(z1) else z1(x1,y1)),(x0+nx*q,y0+ny*q,z1 if not callable(z1) else z1(x0,y0))]
    rura(pts,r,mat,True,2)
def drzwi(x0,y0,x1,y1,nx,ny,h=205,mat='biel'): # zamknięte białe drzwi z opaską
    g=2; o=box(min(x0,x1)-abs(nx)*0-(3 if nx else 0),min(y0,y1)-(3 if ny else 0),0,max(x0,x1)+(3 if nx else 0),max(y0,y1)+(3 if ny else 0),h,mat,.2)
    dx,dy=(x1-x0),(y1-y0); L=math.hypot(dx,dy); ux,uy=dx/L,dy/L; P=lambda a,z,e=3.2:(x0+ux*a+nx*e,y0+uy*a+ny*e,z)
    for a0,a1,za,zb in((12,L-12,18,85),(12,L-12,97,h-14)): rura([P(a0,za),P(a1,za),P(a1,zb),P(a0,zb)],.9,mat,True,2)
    rura([P(-4,0,1),P(-4,h+4,1),P(L+4,h+4,1),P(L+4,0,1)],4,mat,False,2)
    rura([P(L-7,100,4),P(L-7,100,8),P(L-19,100,8)],.9,'mosiadz')
def zaslona(x0,y0,x1,y1,z0,z1,mat='len',fal=9,amp=3.2):
    L=math.hypot(x1-x0,y1-y0); n=int(L*2); v=[]; ux,uy=(x1-x0)/L,(y1-y0)/L
    for z in(z0,z1):
        for i in range(n+1):
            a=i/2; q=amp*math.sin(a/fal*2*math.pi)+.8*math.sin(a/3.7); v.append(V(x0+ux*a-uy*q,y0+uy*a+ux*q,z))
    o=mesh('z',v,[(i,i+1,n+2+i,n+1+i) for i in range(n)],mat,True); s=o.modifiers.new('g','SOLIDIFY'); s.thickness=.004; return o
def ksiazki(x0,x1,y,z,h,wzdl='y',seed=0,cofn=0):
    """rząd książek; wzdl: oś, wzdłuż której stoją; y = druga współrzędna grzbietu"""
    rnd=random.Random(seed); kol=[(.62,.54,.44),(.36,.28,.21),(.12,.07,.05),(.70,.65,.58),(.20,.03,.03),(.09,.09,.085),(.47,.40,.32)]; a=x0
    while a<x1-2:
        w=rnd.uniform(1.8,4.4); q=rnd.uniform(.68,.95)*h; g=rnd.uniform(15,20); c=rnd.randrange(len(kol)); farba(f'ks{c}',kol[c],.75)
        if a+w>x1: break
        if wzdl=='y': box(y-g,a,z,y,a+w-.15,z+q,f'ks{c}',.15,1)
        else: box(a,y-g,z,a+w-.15,y,z+q,f'ks{c}',.15,1)
        a+=w
def galazki(x,y,z,h,n=9,seed=3,jag='bordo'):
    rnd=random.Random(seed)
    for i in range(n):
        a=rnd.uniform(0,6.28); s=rnd.uniform(.12,.42)*h; p=[(x+math.cos(a)*s*t**1.6+rnd.uniform(-1,1),y+math.sin(a)*s*t**1.6+rnd.uniform(-1,1),z+h*rnd.uniform(.9,1)*t) for t in[k/7 for k in range(8)]]; rura(p,.22,'orzech')
        for k in range(2,8):
            for _ in range(2):
                q=p[k]; kula(q[0]+rnd.uniform(-4,4),q[1]+rnd.uniform(-4,4),q[2]+rnd.uniform(-2,5),rnd.uniform(.6,1),jag)
def krzeslo(x,y,obr,mat='boucle',s=1.,fotel=False):
    """miękkie krzesło lub fotel; obr = kierunek patrzenia w stopniach (0 = +x rzutu, 90 = +y rzutu)"""
    R0,h0,h1,b=(27,44,74,5) if not fotel else (40,40,76,13); a0=math.radians(obr); n=36; v=[]; f=[]
    ob=[]
    ob.append(toczone(x,y,[(R0*.80,h0-(9 if not fotel else 26)),(R0*.97,h0-(7 if not fotel else 22)),(R0,h0-4),(R0*.97,h0),(R0*.86,h0+2.5),(R0*.4,h0+3.2),(.1,h0+3.2)],mat))
    roz=math.radians(112 if not fotel else 125)
    for i in range(n+1):
        t=-1+2*i/n; a=a0+math.pi+t*roz; top=h1-(h1-h0)*.42*abs(t)**2.4; w=b*(1-.25*abs(t)**4)
        ring=[(R0-1-w*.1,h0-6),(R0-1-w*.1,top-3),(R0+w*.4,top),(R0+w*.9,top-3),(R0+w*.9,h0-6)]
        v+=[V(x+r*math.cos(a),y+r*math.sin(a),z) for r,z in ring]
    k=5
    for i in range(n): f+=[(i*k+j,(i+1)*k+j,(i+1)*k+(j+1)%k,i*k+(j+1)%k) for j in range(k)]
    f+=[tuple(range(k)),tuple(n*k+j for j in range(k))[::-1]]
    o=mesh('op',v,f,mat,True); q=o.modifiers.new('s','SUBSURF'); q.levels=q.render_levels=2; 
    if not fotel:
        for d in(45,135,225,315):
            a=a0+math.radians(d); rura([(x+R0*.62*math.cos(a),y+R0*.62*math.sin(a),h0-6),(x+R0*.86*math.cos(a),y+R0*.86*math.sin(a),0)],1.5,'orzech')
    else: walec(x,y,0,14,R0*.72,'orzech')
def lampa_szklana(x,y,z,seed=1,r=26,h=34):
    rnd=random.Random(seed); walec(x,y,z-3,z,9,'mosiadz')
    for k,(q,n) in enumerate(((r,22),(r*.72,16),(r*.44,10),(r*.16,4))):
        for i in range(n):
            a=i*2*math.pi/n+k*.3; l=h*(.55+.15*k)+rnd.uniform(-2,2); walec(x+q*math.cos(a),y+q*math.sin(a),z-4-l,z-4-rnd.uniform(0,3),2.1,'szklo',n=14)
    for i in range(5): kula(x+r*.55*math.cos(i*1.257),y+r*.55*math.sin(i*1.257),z-15,2.6,'abazur')
def punkt(x,y,z,moc,r=5,c=(1,.74,.5)):
    l=bpy.data.lights.new('p','POINT'); l.energy=moc; l.shadow_soft_size=r/100; l.color=c; o=bpy.data.objects.new('p',l); o.location=V(x,y,z); bpy.context.collection.objects.link(o)
def panel(x,y,z,cx,cy,cz,w,h,moc,c=(1,.95,.9)):
    l=bpy.data.lights.new('a','AREA'); l.shape='RECTANGLE'; l.size=w/100; l.size_y=h/100; l.energy=moc; l.color=c; o=bpy.data.objects.new('a',l); o.location=V(x,y,z); o.rotation_euler=(Vector(V(cx,cy,cz))-o.location).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False; bpy.context.collection.objects.link(o)
def slonce(dx,dy,elew,moc,c=(1,.80,.58)):
    """dx,dy: skąd świeci (rzut), elew: wysokość w stopniach"""
    l=bpy.data.lights.new('s','SUN'); l.energy=moc; l.angle=.012; l.color=c; o=bpy.data.objects.new('s',l); d=Vector((dx,-dy,0)).normalized()*math.cos(math.radians(elew))+Vector((0,0,math.sin(math.radians(elew)))); o.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler(); bpy.context.collection.objects.link(o)
def niebo(sila=1.6):
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; t=w.node_tree; L=t.links.new
    b=t.nodes.get('Background') or _n(t,'ShaderNodeBackground'); g=_n(t,'ShaderNodeTexCoord'); s=_n(t,'ShaderNodeSeparateXYZ'); c=_n(t,'ShaderNodeValToRGB'); z=_n(t,'ShaderNodeTexNoise',Scale=14.,Detail=8.); a=_n(t,'ShaderNodeMath',operation='MULTIPLY_ADD'); a.inputs[1].default_value=.24
    L(g.outputs['Generated'],s.inputs[0]); L(g.outputs['Generated'],z.inputs['Vector']); L(z.outputs[0],a.inputs[0]); L(s.outputs[2],a.inputs[2]); L(a.outputs[0],c.inputs[0]); L(c.outputs[0],b.inputs[0]); b.inputs[1].default_value=sila
    e=c.color_ramp.elements; e[0].position=.0; e[0].color=(.34,.36,.24,1); e[1].position=.6; e[1].color=(.55,.70,.95,1); k=e.new(.09); k.color=(.26,.31,.20,1); k=e.new(.17); k.color=(.95,.90,.82,1)
def kamera(x,y,z,cx,cy,cz,mm=20):
    c=bpy.data.cameras.new('k'); c.lens=mm; c.sensor_width=36; c.clip_start=.02; o=bpy.data.objects.new('k',c); o.location=V(x,y,z); o.rotation_euler=(Vector(V(cx,cy,cz))-o.location).to_track_quat('-Z','Y').to_euler(); bpy.context.collection.objects.link(o); bpy.context.scene.camera=o; return c
def render(plik,w,h,probki,eksp=0.):
    s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles; c.device='CPU'; c.samples=probki; c.use_adaptive_sampling=True; c.adaptive_threshold=.02; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=8; c.diffuse_bounces=5; c.glossy_bounces=4; c.transmission_bounces=6; c.caustics_reflective=c.caustics_refractive=False; c.sample_clamp_indirect=6
    s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.view_settings.exposure=eksp
    s.render.resolution_x=w; s.render.resolution_y=h; s.render.image_settings.file_format='PNG'; s.render.filepath=plik; s.render.threads_mode='AUTO';
    import os
    if os.environ.get('KADR'): s.render.use_border=True; s.render.use_crop_to_border=False; s.render.border_min_x,s.render.border_min_y,s.render.border_max_x,s.render.border_max_y=map(float,os.environ['KADR'].split(','))
    if os.environ.get('URZ'): # karta graficzna, np. URZ=METAL
        pr=bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type=os.environ['URZ']; pr.refresh_devices()
        for d in pr.devices: d.use=d.type==os.environ['URZ']
        c.device='GPU'
    bpy.ops.render.render(write_still=True)
