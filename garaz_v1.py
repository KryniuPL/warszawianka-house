# Garaż G57c z dwiema kolumnami jak przy wejściu do domu. Współrzędne w cm jak na planie działki (x od zachodu, y w dół = południe).
# python garaz.py przod|ogrod plik.png W H próbki ekspozycja
import sys,math,time,random; sys.path.insert(0,'.'); from lib import *
import bmesh
from mathutils import Matrix
reset(); styl(); W=sys.argv[1]; L=bpy.context.collection.objects.link
farba('tynk',(.80,.785,.75),.92,.35,70); farba('dach',(.008,.008,.008),.16); farba('rynna',(.05,.053,.058),.4,Metallic=.5)
farba('kolumna',(.82,.80,.77),.7,.12,90); farba('szyba',(.012,.016,.02),.04); farba('kamien',(.36,.34,.31),.9,.4,60); farba('ziemia',(.05,.032,.02),1,.8,40)
D1,D2=(.36,.235,.135),(.62,.46,.30) # dąb sonoma
def czern_odb(m,b,nor=None,rg=.16,kol=(.80,.60,.42)): # połysk glazury jako osobna warstwa o ciepłym odcieniu
    t=m.node_tree; K=t.links.new; N=t.nodes.new; b.inputs['Specular IOR Level'].default_value=0; f=N('ShaderNodeFresnel'); f.inputs[0].default_value=1.5; g=N('ShaderNodeBsdfAnisotropic'); g.inputs['Color'].default_value=(*kol,1); x=N('ShaderNodeMixShader')
    if nor: K(nor,f.inputs['Normal']); K(nor,g.inputs['Normal'])
    if isinstance(rg,float): g.inputs['Roughness'].default_value=rg
    else: K(rg,g.inputs['Roughness'])
    K(f.outputs[0],x.inputs[0]); K(b.outputs[0],x.inputs[1]); K(g.outputs[0],x.inputs[2]); K(x.outputs[0],t.nodes['Material Output'].inputs[0])
def glazura(n,sz=.215,rz=.34): # czarna glazurowana dachówka ceramiczna: fala w poprzek połaci i zakłady co rząd, kierunek z normalnej powierzchni
    m=bpy.data.materials.new(n); m.use_nodes=True; t=m.node_tree; b=t.nodes['Principled BSDF']; K=t.links.new; N=t.nodes.new
    def F(op,*a):
        q=N('ShaderNodeMath'); q.operation=op
        for i,v in enumerate(a):
            if isinstance(v,(int,float)): q.inputs[i].default_value=v
            else: K(v,q.inputs[i])
        return q.outputs[0]
    g=N('ShaderNodeNewGeometry'); p=N('ShaderNodeSeparateXYZ'); K(g.outputs['Position'],p.inputs[0]); o=N('ShaderNodeSeparateXYZ'); K(g.outputs['True Normal'],o.inputs[0])
    osy=F('GREATER_THAN',F('ABSOLUTE',o.outputs[0]),F('ABSOLUTE',o.outputs[1])); s=F('ADD',F('MULTIPLY',p.outputs[1],osy),F('MULTIPLY',p.outputs[0],F('SUBTRACT',1.,osy)))
    u=F('DIVIDE',p.outputs[2],F('SQRT',F('MAXIMUM',.05,F('SUBTRACT',1.,F('MULTIPLY',o.outputs[2],o.outputs[2]))))); u=F('DIVIDE',u,rz); s=F('DIVIDE',s,sz)
    fala=F('POWER',F('ADD',F('MULTIPLY',F('SINE',F('MULTIPLY',s,2*math.pi)),.5),.5),.8); zak=F('SUBTRACT',1.,F('FRACT',u))
    h=F('ADD',F('MULTIPLY',fala,.036),F('MULTIPLY',zak,.024)); c=N('ShaderNodeCombineXYZ'); K(F('FLOOR',s),c.inputs[0]); K(F('FLOOR',u),c.inputs[1]); w=N('ShaderNodeTexWhiteNoise'); w.noise_dimensions='2D'; K(c.outputs[0],w.inputs['Vector'])
    r=N('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=(.007,.007,.008,1); r.color_ramp.elements[1].color=(.017,.017,.019,1); K(w.outputs['Value'],r.inputs[0])
    cien=F('MULTIPLY',F('LESS_THAN',zak,.07),.85); mx=N('ShaderNodeMix'); mx.data_type='RGBA'; K(cien,mx.inputs[0]); K(r.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(.002,.002,.002,1); K(mx.outputs[2],b.inputs['Base Color'])
    bp=N('ShaderNodeBump'); bp.inputs['Strength'].default_value=1; bp.inputs['Distance'].default_value=1; K(h,bp.inputs['Height']); K(bp.outputs[0],b.inputs['Normal']); K(F('ADD',F('MULTIPLY',cien,.5),F('ADD',.17,F('MULTIPLY',w.outputs['Value'],.07))),b.inputs['Roughness']); czern_odb(m,b,bp.outputs[0],b.inputs['Roughness'].links[0].from_socket); M[n]=m # odcień odbić gasi błękit nieba, żeby glazura była czarna
glazura('glazura'); czern_odb(M['dach'],M['dach'].node_tree.nodes['Principled BSDF'])
def gasior(p,q,r): # gąsiory na kalenicy i narożach
    d=math.dist(p,q); n=max(1,round(d/36)); P=lambda t:tuple(a+(b-a)*t for a,b in zip(p,q)); rura([p,q],r,'dach',res=3)
    for i in range(n+1): rura([P(max(0,i/n-3/d)),P(min(1,i/n+3/d))],r+1.1,'dach',res=3)
for a in 'xyz': drewno('dab'+a,D1,D2,a,r=.5)
def zielone(n,c1,c2,prz=.35):
    m=bpy.data.materials.new(n); m.use_nodes=True; t=m.node_tree; b=t.nodes['Principled BSDF']; i=t.nodes.new('ShaderNodeObjectInfo'); g=t.nodes.new('ShaderNodeNewGeometry'); r=t.nodes.new('ShaderNodeValToRGB'); a=t.nodes.new('ShaderNodeMath'); a.operation='MULTIPLY_ADD'; a.inputs[1].default_value=.6
    t.links.new(g.outputs['Random Per Island'],a.inputs[0]); q=t.nodes.new('ShaderNodeMath'); q.operation='MULTIPLY'; q.inputs[1].default_value=.4; t.links.new(i.outputs['Random'],q.inputs[0]); t.links.new(q.outputs[0],a.inputs[2]); t.links.new(a.outputs[0],r.inputs[0])
    r.color_ramp.elements[0].color=(*c1,1); r.color_ramp.elements[1].color=(*c2,1); t.links.new(r.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.6
    tr=t.nodes.new('ShaderNodeBsdfTranslucent'); t.links.new(r.outputs[0],tr.inputs[0]); mx=t.nodes.new('ShaderNodeMixShader'); mx.inputs[0].default_value=prz; t.links.new(b.outputs[0],mx.inputs[1]); t.links.new(tr.outputs[0],mx.inputs[2]); t.links.new(mx.outputs[0],t.nodes['Material Output'].inputs[0]); M[n]=m
zielone('trawa',(.075,.135,.028),(.20,.29,.075)); zielone('lisc',(.06,.115,.022),(.18,.27,.06)); zielone('tuja',(.03,.07,.022),(.085,.155,.045),.3); zielone('lawenda',(.10,.06,.20),(.26,.18,.42),.3); zielone('szalwia',(.08,.11,.06),(.17,.21,.12),.3)
def cegly(n,sz,wy,k1,k2,fu,obr=False,r=.85):
    m=bpy.data.materials.new(n); m.use_nodes=True; t=m.node_tree; b=t.nodes['Principled BSDF']; g=t.nodes.new('ShaderNodeNewGeometry'); br=t.nodes.new('ShaderNodeTexBrick'); br.inputs['Scale'].default_value=1; br.inputs['Brick Width'].default_value=sz; br.inputs['Row Height'].default_value=wy; br.inputs['Mortar Size'].default_value=.004
    for i,c in(('Color1',k1),('Color2',k2),('Mortar',fu)): br.inputs[i].default_value=(*c,1)
    if obr: # pionowa ściana: (x+y, z)
        s=t.nodes.new('ShaderNodeSeparateXYZ'); a=t.nodes.new('ShaderNodeMath'); c=t.nodes.new('ShaderNodeCombineXYZ'); t.links.new(g.outputs['Position'],s.inputs[0]); t.links.new(s.outputs[0],a.inputs[0]); t.links.new(s.outputs[1],a.inputs[1]); t.links.new(a.outputs[0],c.inputs[0]); t.links.new(s.outputs[2],c.inputs[1]); t.links.new(c.outputs[0],br.inputs['Vector'])
    else: t.links.new(g.outputs['Position'],br.inputs['Vector'])
    bp=t.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.5; bp.inputs['Distance'].default_value=.004; bp.invert=True; t.links.new(br.outputs['Fac'],bp.inputs['Height']); t.links.new(bp.outputs[0],b.inputs['Normal']); t.links.new(br.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=r; M[n]=m
cegly('kostka',.20,.10,(.25,.235,.215),(.36,.34,.31),(.10,.09,.08)); cegly('cegla',.25,.075,(.27,.10,.055),(.38,.16,.09),(.42,.39,.35),True); cegly('cokol',.30,.115,(.050,.052,.056),(.095,.098,.104),(.028,.029,.031),True) # ciemnoszary kamień cokołów
def bryla(v,f,mat,fz=0):
    o=mesh('b',v,f,mat); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); return faza(o,fz/100,2) if fz else o
def pryzma_x(p,x0,x1,mat,fz=0): # wielokąt (y,z) wzdłuż x
    n=len(p); return bryla([V(x,y,z) for x in(x0,x1) for y,z in p],[tuple(range(n)),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],mat,fz)
def plyta(p,z,mat,gr=0):
    if not gr: return mesh('pl',[V(x,y,z) for x,y in p],[tuple(range(len(p)))[::-1]],mat)
    n=len(p); return bryla([V(x,y,h) for h in(z-gr,z) for x,y in p],[tuple(range(n)),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],mat)
X0,X1,Y0,Y1,YK=425,1405,400,1080,740; TG=math.tan(math.radians(30)); zt=lambda y:504-abs(y-YK)*TG; zs=lambda y:zt(y)-21; HM=286
def mur(os,c0,c1,a,b,otw=(),z1=HM): # ściana z prostokątnymi otworami
    B=lambda s0,s1,za,zb:box(*((s0,c0,za,s1,c1,zb) if os=='x' else (c0,s0,za,c1,s1,zb)),'tynk',0)
    s=a
    for o0,o1,zd,zg in sorted(otw):
        B(s,o0,0,z1)
        if zd>0: B(o0,o1,0,zd)
        B(o0,o1,zg,z1); s=o1
    B(s,b,0,z1)
okna_n=[(X1-807-45,X1-807+45,130,220),(X1-493-45,X1-493+45,130,220),(X1-180-45,X1-180+45,130,220)]; okna_s=okna_n[1:]
mur('x',Y0,Y0+24,X0,X1,okna_n); mur('x',Y1-24,Y1,745,X1,okna_s)
mur('y',X1-24,X1,Y0+24,Y1-24,[(490,990,0,226)]); mur('y',X0,X0+24,Y0+24,880,[(690,788,0,208)])
mur('x',856,880,X0+24,745); mur('y',745,769,880,Y1-24)
pryzma_x([(Y0,HM),(Y1,HM),(YK,zs(YK))],X1-24,X1,'tynk'); pryzma_x([(Y0,HM),(880,HM),(880,zs(880)),(YK,zs(YK))],X0,X0+24,'tynk'); pryzma_x([(880,HM),(Y1,HM),(880,zs(880))],745,769,'tynk')
bryla([V(x,y,z) for x in(X0+24,745) for y,z in((856,HM),(880,HM),(880,zs(880)),(856,zs(856)))],[(0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],'tynk')
box(X0+30,Y0+30,-1,X1-30,850,0,'czern',0)
# cokół z cegły
for q in((X0-1.5,Y0-1.5,X1+1.5,Y0),(745-1.5,Y1,X1+1.5,Y1+1.5),(X0-1.5,Y0,X0,690),(X0-1.5,788,X0,881.5),(X0,880,745,881.5),(745-1.5,881.5,745,Y1+1.5),(X1,Y0,X1+1.5,490),(X1,990,X1+1.5,Y1)): box(q[0],q[1],0,q[2],q[3],20,'cokol',0)
def okno(x0,x1,y,k): # k: kierunek na zewnątrz
    f=y-k*9; box(x0,min(f,f-k*6),130,x1,max(f,f-k*6),220,'szyba',0)
    for a,b,c,d in((x0,x1,130,138),(x0,x1,212,220),(x0,x0+8,138,212),(x1-8,x1,138,212)): box(a,min(f+k*2,f-k*4),c,b,max(f+k*2,f-k*4),d,'dabx' if b-a>20 else 'dabz',.3)
    box(x0-4,min(y+k*4,f),127,x1+4,max(y+k*4,f),130,'rynna',.3)
for o in okna_n: okno(o[0],o[1],Y0,-1)
for o in okna_s: okno(o[0],o[1],Y1,1)
# brama segmentowa i drzwi
g=X1-14
for i in range(4): box(g-4,490,2+i*56,g,990,2+i*56+55.2,'daby',.5)
box(g-3,490,0,g-1,990,226,'czern',0); box(g,718,20,g+3,762,23,'rynna',.5)
d=X0+12; box(d,690,0,d+5,788,208,'dabz',.2); 
for a,b,z0,z1 in((690,697,0,208),(781,788,0,208),(690,788,201,208)): box(d-3,a,z0,d+2,b,z1,'dabz',.3)
for z in range(14): rura([(d-.2,698,8+z*14),(d-.2,780,8+z*14)],.35,'czern',res=1)
rura([(d,772,100),(d-5,772,100),(d-5,760,100)],.9,'mosiadz')
# dach: czarna glazurowana dachówka, pod nią drewno
rx0,rx1=X0-41,X1+41
for s in(-1,1):
    e=YK+s*(340+80); n=lambda y,o:(y,zt(y)-o)
    pryzma_x([n(YK,0),n(e,0),n(e,3.5),n(YK,3.5)],rx0-1,rx1+1,'glazura')
    pryzma_x([n(YK,3.6),n(e-s*2,3.6),n(e-s*2,19),n(YK,19)],rx0+4,rx1-4,'daby')
    for xa,xb in((rx0,rx0+4),(rx1-4,rx1)): pryzma_x([n(YK,3.6),n(e,3.6),n(e,24),n(YK,24)],xa,xb,'daby',.3) # wiatrownice
    # krokwie widoczne pod okapem
    for x in range(int(X0+30),int(X1),90): pryzma_x([(YK+s*340,zs(YK+s*340)+2),(e-s*4,zt(e)-19),(e-s*4,zt(e)-31),(YK+s*340,zs(YK+s*340)-12)],x-4,x+4,'daby',.2)
    # rynna i rury spustowe
    zr=zt(e)-3; v=[];N=12
    for x in(rx0,rx1):
        for i in range(N+1): a=math.pi*i/N; v.append(V(x,e+s*7-7*math.cos(a),zr-7*math.sin(a)))
    o=mesh('ry',v,[(i,i+1,N+2+i,N+1+i) for i in range(N)],'rynna',True); q=o.modifiers.new('g','SOLIDIFY'); q.thickness=.004
    yy=Y0-7 if s<0 else Y1+7
    for x in((X0+14 if s<0 else 757,X1-14)): rura([(x,e+s*7,zr-6),(x,e+s*7,zr-14),(x,yy,zr-50),(x,yy,14),(x,yy+s*10,6)],4,'rynna')
gasior((rx0-1,YK,501),(rx1+1,YK,501),8.5)
# fotowoltaika na całej południowej połaci: 4 rzędy po 5 modułów poziomo, wymiary modułu w PVD × PVW
farba('pv',(.006,.008,.014),.13,Coat_Weight=.6,Coat_Roughness=.04); farba('pvr',(.012,.012,.013),.35,Metallic=.6); farba('pvl',(.03,.034,.042),.3)
PVD,PVW,SZ=190.6,113.4,2; C30,S30=math.cos(math.radians(30)),.5
def pol(u0,u1,w0,w1,h0,h1,mat): # prostopadłościan na połaci: u wzdłuż kalenicy, w w dół po spadku od kalenicy, h nad blachą
    P=lambda u,w,h:V(u,YK+w*C30+h*S30,504-w*S30+h*C30)
    return bryla([P(u,w,h) for h in(h0,h1) for u,w in((u0,w0),(u1,w0),(u1,w1),(u0,w1))],[(0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],mat)
u00=(rx0+rx1)/2-(5*PVD+4*SZ)/2; w00=14
for r in range(4):
    w=w00+r*(PVW+SZ)
    for t in(.22,.78): pol(u00-3,u00+5*PVD+4*SZ+3,w+PVW*t-2,w+PVW*t+2,2.7,7,'rynna')
    for k in range(5):
        u=u00+k*(PVD+SZ); pol(u,u+PVD,w,w+PVW,7,10.4,'pvr'); pol(u+1.1,u+PVD-1.1,w+1.1,w+PVW-1.1,10.4,10.6,'pv')
        for i in range(1,6): pol(u+1.1,u+PVD-1.1,w+PVW*i/6-.2,w+PVW*i/6+.2,10.6,10.65,'pvl')
        for i in range(1,10): pol(u+PVD*i/10-.2,u+PVD*i/10+.2,w+1.1,w+PVW-1.1,10.6,10.65,'pvl')
# wiązar w szczytach
for x in(X1+22,X0-22):
    b=(zs(YK)-262)/TG; pryzma_x([(YK-b,262),(YK+b,262),(YK+b-40,284),(YK-b+40,284)],x-7,x+7,'daby',.6); box(x-7,YK-7,284,x+7,YK+7,zs(YK)+4,'dabz',.6)
    for s in(-1,1): pryzma_x([(YK,zs(YK)+2),(YK+s*415,zs(YK+s*415)+2),(YK+s*415,zs(YK+s*415)-14),(YK,zs(YK)-16)],x-7,x+7,'daby',.5)
# DWIE KOLUMNY: jak przy wejściu do domu, trzon 35 cm, kwadratowa baza i głowica
for y in(445,1035):
    x=X1+23.5; box(x-23,y-23,0,x+23,y+23,26,'kolumna',.8); walec(x,y,26,29,20,'kolumna',18.5,n=64); walec(x,y,29,236,17.5,'kolumna',n=64); walec(x,y,236,243,18.5,'kolumna',22,n=64); box(x-23,y-23,243,x+23,y+23,261.8,'kolumna',.8)
# wiata: ażurowa ścianka od południa i słupy
for x in(436,733): box(x-6,Y1-14,0,x+6,Y1-2,zs(Y1)+1,'dabz',.5)
box(X0,Y1-14,zs(Y1)-12,745,Y1-2,zs(Y1)+1,'dabx',.5)
z=12
while z<250: box(X0,Y1-2,z,743,Y1+1,z+9,'dabx',.3); z+=15
for i in range(5): # drewno opałowe pod wiatą
    rr=random.Random(i)
    for k in range(17): kx=460+k*14.5+(i%2)*7; o=walec(0,0,0,38,6.4+rr.uniform(-.8,.5),'dabz',n=12); o.data.materials[0]=M['daby']; o.matrix_world=Matrix.Translation(V(kx,902,9+i*12))@Matrix.Rotation(math.pi/2,4,'X')
# teren
plyta([(-3000,-3000),(9000,-3000),(9000,6000),(-3000,6000)],-2,'ziemia')
dojazd=[(1405,490),(1705,290),(5200,290),(5200,590),(1855,590),(1405,990)]
nawie=[[(5200 if p[0]>3900 else p[0],p[1]) for p in __import__('json').load(open('./zatoczka.json'))['pts']],[(275,604),(425,604),(425,877),(275,877)],[(425,880),(745,880),(745,1062),(425,1062)]]
for p in nawie: plyta(p,1.5,'kostka',5)
def obwodka(a,b,z=2.3): # pas ciemnej kostki wzdłuż brzegu dojazdu i zatoczki, od a do b cm od krawędzi
    zz=[tuple(p) for p in __import__('json').load(open('./zatoczka.json'))['pts']]; n=len(zz); k=zz.index((3927,290)); zz=zz[k:]+zz[:k]; m=zz.index((1405,440))
    zn=-1 if sum(zz[i][0]*zz[(i+1)%n][1]-zz[(i+1)%n][0]*zz[i][1] for i in range(n))>0 else 1
    for c in(zz[:m+1],zz[m+1:]):
        P=[]
        for i,(x,y) in enumerate(c):
            u,w=c[max(i-1,0)],c[min(i+1,len(c)-1)]; d=math.hypot(w[0]-u[0],w[1]-u[1]); P.append((x+zn*(w[1]-u[1])/d*a,y-zn*(w[0]-u[0])/d*a,x+zn*(w[1]-u[1])/d*b,y-zn*(w[0]-u[0])/d*b))
        q=len(P); mesh('ob',[V(p[0],p[1],z) for p in P]+[V(p[2],p[3],z) for p in P],[(i,i+1,q+i+1,q+i) for i in range(q-1)],'granit')
cegly('granit',.10,.10,(.085,.085,.088),(.13,.13,.132),(.04,.04,.04))
obwodka(5,27)
for k in range(6): box(300+k*2,905+k*62,-1,372+k*2,945+k*62+8,2.5,'kamien',1)
def wsr(p,x,y):
    c=False; j=len(p)-1
    for i in range(len(p)):
        if (p[i][1]>y)!=(p[j][1]>y) and x<(p[j][0]-p[i][0])*(y-p[i][1])/(p[j][1]-p[i][1])+p[i][0]: c=not c
        j=i
    return c
KAM={'przod':((2330,1330,165),(1200,775,232),27),'ogrod':((195,1790,165),(720,830,245),26)}[W]
cx,cy=KAM[0][:2]; kat=math.atan2(KAM[1][1]-cy,KAM[1][0]-cx)
R=random.Random(4)
def ukryj(o): o.hide_render=False; o.location=(0,0,-50); return o
def klon(o,x,y,z=0,s=1,obr=0,sz=None): q=bpy.data.objects.new('k',o.data); q.location=V(x,y,z); q.rotation_euler=(0,0,obr); q.scale=(s,s,sz or s); L(q); return q
def kepka(n,r,h,mat,sz=.5,zg=.35): # źdźbła
    v=[];f=[]
    for _ in range(n):
        x,y=R.uniform(-r,r),R.uniform(-r,r); a=R.uniform(0,6.28); hh=h*R.uniform(.55,1.1); b=R.uniform(0,zg)*hh; c=R.uniform(0,6.28); k=len(v); dx,dy=math.cos(a)*sz/2,math.sin(a)*sz/2; ex,ey=math.cos(c)*b,math.sin(c)*b
        v+=[V(x-dx,y-dy,0),V(x+dx,y+dy,0),V(x+dx*.7+ex*.4,y+dy*.7+ey*.4,hh*.6),V(x-dx*.7+ex*.4,y-dy*.7+ey*.4,hh*.6),V(x+ex,y+ey,hh)]; f+=[(k,k+1,k+2,k+3),(k+3,k+2,k+4)]
    return ukryj(mesh('kp',v,f,mat))
tr=[kepka(2600,21,5.5,'trawa',.42,.6) for _ in range(4)]; trd=kepka(1500,42,6,'trawa',1.1,.6)
def trawnik():
    m=0
    for ix in range(-10,130):
        for iy in range(-10,90):
            x,y=ix*40+20,iy*40+20
            dd=math.hypot(x-cx,y-cy); a=(math.atan2(y-cy,x-cx)-kat+math.pi)%(2*math.pi)-math.pi
            if dd>1500 or (abs(a)>.85 and dd>150): continue
            if X0-15<x<X1+12 and Y0-15<y<Y1+12: continue
            if any(wsr(p,x+q,y+w) for p in nawie for q in(-14,14) for w in(-14,14)): continue
            klon(R.choice(tr),x,y,-2,1,R.choice((0,1,2,3))*math.pi/2,R.uniform(.8,1.15)); m+=1
    for ix in range(-6,60):
        for iy in range(-6,45):
            x,y=ix*80+40,iy*80+40; dd=math.hypot(x-cx,y-cy)
            if dd<=1460 or dd>4200 or (X0-45<x<X1+40 and Y0-45<y<Y1+45) or any(wsr(p,x+q,y+w) for p in nawie for q in(-35,35) for w in(-35,35)): continue
            klon(trd,x,y,-2,1,R.uniform(0,6)); m+=1
    return m
print('trawa',trawnik())
if W=='przod': # obrzeże i trawa przy samej krawędzi zatoczki
    zz=nawie[0]; n=len(zz); k0=next(i for i in range(n) if zz[i][0]>3900 and zz[i][1]<300); rura([(x,y,1) for x,y in zz[k0:]+zz[:k0]],4,'kamien',False,2)
    drob=[kepka(420,9,5,'trawa',.42,.6) for _ in range(3)]; zn=1 if sum(zz[i][0]*zz[(i+1)%n][1]-zz[(i+1)%n][0]*zz[i][1] for i in range(n))>0 else -1
    for i in range(n):
        (xa,ya),(xb,yb)=zz[i],zz[(i+1)%n]; d=math.hypot(xb-xa,yb-ya)
        if d<1 or (xa>2700 and xb>2700) or (xa<1406 and xb<1406): continue
        nx,ny=zn*(yb-ya)/d,-zn*(xb-xa)/d
        for j in range(int(d/9)+1):
            for o in(14,24,34,44,54):
                px,py=xa+(xb-xa)*j*9/d+nx*o+R.uniform(-3,3),ya+(yb-ya)*j*9/d+ny*o+R.uniform(-3,3)
                if not wsr(zz,px,py) and math.hypot(px-cx,py-cy)<1500 and not(px<1455 and(py<475 or 1005<py<1062)) and px>1410: klon(R.choice(drob),px,py,-2,1,R.uniform(0,6),R.uniform(.8,1.15))
def liscie(n,rx,ry,rz,mat,s,skorupa=.55): # chmura liści w elipsoidzie
    v=[];f=[]
    for _ in range(n):
        u=Vector((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1))).normalized()*(R.uniform(skorupa,1)); c=Vector((u.x*rx,u.y*ry,u.z*rz))/100; a=Vector((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1))).normalized(); b=a.orthogonal().normalized(); q=s/100*R.uniform(.7,1.3); k=len(v)
        v+=[c-a*q,c+b*q*.5,c+a*q,c-b*q*.5]; f.append((k,k+1,k+2,k+3))
    return ukryj(mesh('li',[tuple(p) for p in v],f,mat))
gal=[liscie(900,62,62,46,'lisc',5.5) for _ in range(3)]
def drzewo(x,y,h,kor,ile=95):
    rura([(x,y,-5),(x+4,y+3,h*.35),(x-3,y+6,h*.62),(x,y,h*.85)],max(5,h*.018),'orzech')
    for i in range(7): a=i*.9; r=kor*.62; rura([(x,y,h*(.33+.05*i)),(x+math.cos(a)*r*.5,y+math.sin(a)*r*.5,h*(.45+.05*i)),(x+math.cos(a)*r,y+math.sin(a)*r,h*(.55+.05*i))],h*.006,'orzech')
    for i in range(ile):
        u=Vector((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1))).normalized()*R.uniform(.35,1)**.6; klon(R.choice(gal),x+u.x*kor,y+u.y*kor,h*.66+u.z*h*.31,R.uniform(.75,1.3)*kor/230,R.uniform(0,6))
tuja=[liscie(5200,46,46,115,'tuja',3.6,.82) for _ in range(3)]
def zywoplot(x0,y0,x1,y1):
    d=math.hypot(x1-x0,y1-y0); n=int(d/52); box(min(x0,x1)-16,min(y0,y1)-16,0,max(x0,x1)+16,max(y0,y1)+16,165,'tuja',3)
    for i in range(n+1): t=i/n; klon(R.choice(tuja),x0+(x1-x0)*t+R.uniform(-5,5),y0+(y1-y0)*t+R.uniform(-5,5),104,1,R.uniform(0,6),R.uniform(.94,1.06))
zywoplot(45,40,3600,40); 
if W=='przod': zywoplot(45,100,45,2600)
if W=='ogrod': zywoplot(3600,40,3600,500)
for x,y,h,k in([(150,-450,820,300),(-520,250,980,340),(-450,1150,760,300),(900,-650,900,330),(-700,1900,860,330),(-900,-500,1000,360)] if W=='przod' else [(700,-600,900,330),(1700,-500,760,290),(2500,-700,980,350),(3300,-300,820,300),(-100,-700,850,320),(1250,-1100,1000,340)]): drzewo(x,y,h,k)
if W=='przod': drzewo(260,1330,460,150,60)
else: drzewo(1950,1330,460,150,60)
# rabaty: lawenda i trawy ozdobne przy ścianach
def lawenda(x,y,s=1):
    klon(sz,x,y,-2,s,R.uniform(0,6)); klon(lw,x,y,24*s,s,R.uniform(0,6))
sz=kepka(420,13,30,'szalwia',.6,.55); lw=kepka(170,15,17,'lawenda',1.5,.35)
plyta([(775,1081.5),(1380,1081.5),(1380,1138),(775,1138)],1,'ziemia',4)
for i in range(19): lawenda(795+i*31+R.uniform(-4,4),1112+R.uniform(-7,7),R.uniform(.85,1.2))
plyta([(445,1081.5),(740,1081.5),(740,1130),(445,1130)],1,'ziemia',4)
kr=[liscie(1500,30,30,26,'lisc',3.4,.6)]
for i in range(5): klon(kr[0],470+i*58,1112,22,R.uniform(.85,1.1),R.uniform(0,6))
for y in(560,640): klon(kr[0],398,y-40,20,.9,R.uniform(0,6))
# niebo z chmurami
w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; t=w.node_tree; K=t.links.new; N=t.nodes.new
b=t.nodes.get('Background') or N('ShaderNodeBackground'); g=N('ShaderNodeTexCoord'); s=N('ShaderNodeSeparateXYZ'); K(g.outputs['Generated'],s.inputs[0]); r=N('ShaderNodeValToRGB'); K(s.outputs[2],r.inputs[0]); e=r.color_ramp.elements; e[0].position=0; e[0].color=(.62,.74,.88,1); e[1].position=.75; e[1].color=(.08,.22,.56,1); q=e.new(.22); q.color=(.26,.47,.80,1)
mx=N('ShaderNodeMath'); mx.operation='ADD'; mx.inputs[1].default_value=.16; K(s.outputs[2],mx.inputs[0]); dv=N('ShaderNodeVectorMath'); dv.operation='DIVIDE'; cb=N('ShaderNodeCombineXYZ'); [K(mx.outputs[0],cb.inputs[i]) for i in range(3)]; K(g.outputs['Generated'],dv.inputs[0]); K(cb.outputs[0],dv.inputs[1])
z=N('ShaderNodeTexNoise'); z.inputs['Scale'].default_value=1.5; z.inputs['Detail'].default_value=9; z.inputs['Roughness'].default_value=.56; K(dv.outputs[0],z.inputs['Vector']); c=N('ShaderNodeValToRGB'); e=c.color_ramp.elements; e[0].position=.50; e[0].color=(0,0,0,1); e[1].position=.70; e[1].color=(.92,.92,.92,1); K(z.outputs[0],c.inputs[0])
m=N('ShaderNodeMix'); m.data_type='RGBA'; K(c.outputs[0],m.inputs[0]); K(r.outputs[0],m.inputs[6]); m.inputs[7].default_value=(1,.98,.95,1); K(m.outputs[2],b.inputs[0]); b.inputs[1].default_value=.95
slonce(*((1,.75,33) if W=='przod' else (-.95,.62,30)),3.6,(1,.88,.72))
kamera(*KAM[0],*KAM[1],KAM[2])
s0=time.time(); render(sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),float(sys.argv[6])); print('czas',round(time.time()-s0))
