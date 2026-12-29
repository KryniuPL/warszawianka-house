# Opcjonalny basen (env BAS=1) i projekt ogrodu (env OGP=1). Wymiary te same co w dzialka.py. Część A przed trawą, część B (rośliny) po niej.
import re as _re
KRAG=(560,2050,160); SKR=[(3300,2130),(3520,2130),(3740,2130)]
DRZ=[(380,1420,430,150),(880,1330,400,130),(330,2290,420,130),(960,2470,390,120),(1290,2500,340,100)]
PLY=[(2535,1420),(2455,1424),(2375,1424),(2295,1420),(2215,1415),(2135,1412),(2055,1412),(1975,1414),(1895,1418),(1815,1424),(1735,1431),(1655,1440),(1575,1451),(1496,1464),(1418,1481),(1342,1503),(1268,1532),(1197,1567),(1129,1608),(1064,1655),(1003,1707),(946,1763),(892,1822),(841,1884),(793,1948)]
def _bez(p):
    t=_re.findall(r'[MCLZ]|-?\d+',p); w=[]; i=0; c=None
    while i<len(t):
        if t[i] in 'MCLZ': c=t[i]; i+=1
        if c=='Z': break
        if c in 'ML': w.append((int(t[i]),int(t[i+1]))); i+=2
        else:
            a=w[-1]; q=[(int(t[i+2*k]),int(t[i+2*k+1])) for k in range(3)]; i+=6
            for n in range(1,13): u=n/12; w.append(tuple((1-u)**3*a[k]+3*u*(1-u)**2*q[0][k]+3*u*u*(1-u)*q[1][k]+u**3*q[2][k] for k in(0,1)))
    return w
RAB=_bez('M45 1230C150 1240 225 1330 205 1480C185 1630 130 1700 160 1850C190 1990 215 2060 200 2200C190 2330 260 2420 420 2440C700 2470 860 2380 1080 2410C1330 2445 1500 2480 1800 2470C2060 2462 2280 2500 2420 2605L45 2612Z')
_kolo=lambda x,y,r,n=48:[(x+r*math.cos(i*2*math.pi/n),y+r*math.sin(i*2*math.pi/n)) for i in range(n)]
def ogrod_a():
    farba('plytyog',(.56,.53,.48),.75,.25,40); farba('bialyl',(.82,.80,.76),.6)
    if BASEN:
        for p in([(1460,1710),(1600,1710),(1600,1510),(2200,1510),(2200,1710),(2340,1710),(2340,2190),(1460,2190)],[(2340,1850),(2585,1850),(2585,1970),(2340,1970)]): nawie.append(p)
        # pierścień obrzeża z czterech pasów, taras z leżakami i dojście
        for q in((1460,1710,2340,1750),(1460,2150,2340,2190),(1460,1750,1500,2150),(2300,1750,2340,2150),(2341,1850,2586,1970)): box(q[0],q[1],-16,q[2],q[3],3,'plytyog',.8)
        for i in range(10):
            for j in range(3): box(1600+i*60+.3,1510+j*66.6+.3,-8,1660+i*60-.3,1510+(j+1)*66.6-.3,3,'plytyog',.4)
        m=bpy.data.materials.new('kafel'); m.use_nodes=True; t=m.node_tree; b=t.nodes['Principled BSDF']; L_=t.links.new; g=t.nodes.new('ShaderNodeNewGeometry'); k=t.nodes.new('ShaderNodeTexBrick'); k.inputs['Scale'].default_value=1.; k.offset=0; k.inputs['Color1'].default_value=(.30,.62,.68,1); k.inputs['Color2'].default_value=(.36,.68,.72,1); k.inputs['Mortar'].default_value=(.62,.78,.78,1); k.inputs['Brick Width'].default_value=.2; k.inputs['Row Height'].default_value=.2; k.inputs['Mortar Size'].default_value=.006; L_(g.outputs['Position'],k.inputs['Vector']); L_(k.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.3; M['kafel']=m
        x0,y0,x1,y1=1500,1750,2300,2150; D=-140
        mesh('niecka',[V(x,y,z) for z in(D,-15) for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))],[(0,1,2,3),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],'kafel')
        for i in range(4): box(x1-110+i*0,y0+.5,D,x1-.5,y0+30*(4-i),D+28*(i+1),'kafel',.5)
        w=bpy.data.materials.new('wodab'); w.use_nodes=True; t=w.node_tree; t.nodes.clear(); o=t.nodes.new('ShaderNodeOutputMaterial'); mx=t.nodes.new('ShaderNodeMixShader'); tr=t.nodes.new('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value=(.55,.88,.92,1); gl=t.nodes.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value=.02; fr=t.nodes.new('ShaderNodeFresnel'); fr.inputs[0].default_value=1.33; ge=t.nodes.new('ShaderNodeNewGeometry'); ml=t.nodes.new('ShaderNodeMath'); ml.operation='MULTIPLY'; ml.inputs[1].default_value=.6; nz=t.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=3.2; nz.inputs['Detail'].default_value=3; bu=t.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.12; bu.inputs['Distance'].default_value=.05
        for a,c in((ge.outputs['Position'],nz.inputs['Vector']),(nz.outputs[0],bu.inputs['Height']),(bu.outputs[0],gl.inputs['Normal']),(bu.outputs[0],fr.inputs['Normal']),(fr.outputs[0],ml.inputs[0]),(ml.outputs[0],mx.inputs[0]),(tr.outputs[0],mx.inputs[1]),(gl.outputs[0],mx.inputs[2]),(mx.outputs[0],o.inputs[0])): t.links.new(a,c)
        mesh('woda',[V(x0+.1,y0+.1,-7),V(x1-.1,y0+.1,-7),V(x1-.1,y1-.1,-7),V(x0+.1,y1-.1,-7)],[(0,1,2,3)],w)
        for y in(2168,2184): pass
        farba('stalb',(.6,.6,.6),.2,Metallic=1.); rura([(2255,1744,3),(2255,1744,80),(2255,1790,80),(2255,1800,-40)],2,'stalb')
        for x in(1680,1850,2020): # leżaki zwrócone do wody
            for a,b_ in((x+3,1560),(x+63,1560),(x+3,1680),(x+63,1680)): box(a-1.5,b_-1.5,3,a+4,b_+4,28,'daby',.3)
            box(x,1550,28,x+70,1695,33,'daby',.6); box(x+2,1585,33,x+68,1694,42,'bialyl',3,3); mesh('op',[V(*p) for p in((x+2,1587,34),(x+68,1587,34),(x+68,1532,74),(x+2,1532,74),(x+2,1590,43),(x+68,1590,43),(x+68,1535,83),(x+2,1535,83))],[(0,1,2,3),(4,5,6,7),(0,1,5,4),(2,3,7,6),(1,2,6,5),(0,3,7,4)],'bialyl')
        walec(1970,1560,3,250,2.2,'daby'); walec(1970,1560,3,9,28,'kamien'); mesh('par',[V(1970,1560,252)]+[V(1970+150*math.cos(i*math.pi/4+.39),1560+150*math.sin(i*math.pi/4+.39),212) for i in range(8)],[(0,i+1,(i+1)%8+1) for i in range(8)],'bialyl')
    if OGRODP:
        farba('kora',(.075,.045,.028),.95,1.,60); farba('zwir',(.50,.46,.39),.95,1.,45); plyta(RAB,0,'kora',4); nawie.append(RAB); nawie.append(_kolo(KRAG[0],KRAG[1],KRAG[2]+6)); plyta(_kolo(*KRAG),1.5,'zwir',4)
        n=48; rura([(x,y,1) for x,y in _kolo(KRAG[0],KRAG[1],KRAG[2]+3)],4,'kamien',True,1)
        walec(KRAG[0],KRAG[1],2,40,30,'czern',46); walec(KRAG[0],KRAG[1],40,42,42,'kora',40)
        for i in range(3): a=i*1.05; rura([(KRAG[0]+30*math.cos(a),KRAG[1]+30*math.sin(a),45),(KRAG[0]-30*math.cos(a),KRAG[1]-30*math.sin(a),50)],5,'orzech')
        for i,a in enumerate((2.3,3.2,4.1,.3)): # drewniane fotele dookoła paleniska
            c,s=math.cos(a),math.sin(a); X=KRAG[0]+112*c; Y=KRAG[1]+112*s; F=lambda u,v,z:V(X+c*u-s*v,Y+s*u+c*v,z)
            def deska(u0,v0,z0,u1,v1,z1,dz=0): mesh('f',[F(u,v,z+(dz if u==u1 else 0)) for z in(z0,z1) for u,v in((u0,v0),(u1,v0),(u1,v1),(u0,v1))],[(0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],'daby')
            for k in range(6): deska(-28,-28+k*9.6,34,26,-28+k*9.6+8,37,-6)
            for k in range(6): mesh('o',[F(u,v,z) for u,v,z in((24,-28+k*9.6,28),(24,-20+k*9.6,28),(48,-20+k*9.6,88),(48,-28+k*9.6,88),(27,-28+k*9.6,28),(27,-20+k*9.6,28),(51,-20+k*9.6,88),(51,-28+k*9.6,88))],[(0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],'daby')
            for v in(-34,31): deska(-26,v,52,34,v+9,55); deska(-24,v+2,0,-18,v+7,52); deska(28,v+2,0,34,v+7,52)
        for i,(x,y) in enumerate(PLY):
            a=PLY[max(i-1,0)]; b=PLY[min(i+1,len(PLY)-1)]; t=math.atan2(b[1]-a[1],b[0]-a[0]); c,s=math.cos(t),math.sin(t); p=[(x+c*u-s*v,y+s*u+c*v) for u,v in((-17.5,-25),(17.5,-25),(17.5,25),(-17.5,25))]; plyta(p,4.3,'plytyog',6); PLYP.append(p)
        for x,y in SKR:
            box(x,y,-2,x+180,y+80,48,'dabx',.5); box(x+5,y+5,30,x+175,y+75,49,'kora',0); nawie.append([(x,y),(x+180,y),(x+180,y+80),(x,y+80)])
def ogrod_b():
    if not OGRODP: return
    zielone('trawaoz',(.20,.19,.08),(.44,.38,.20),.35); zielone('bylsz',(.09,.13,.09),(.24,.29,.20),.3); zielone('kwb',(.62,.60,.52),(.88,.85,.78),.3); zielone('kwf',(.16,.07,.26),(.36,.20,.50),.3); zielone('kwr',(.42,.12,.16),(.72,.34,.38),.3)
    r=random.Random(8); traw=[kepka(520,20,95,'trawaoz',.8,.55) for _ in range(3)]; byl=[liscie(620,24,24,20,m,3.4,.5) for m in('lisc','bylsz','lisc')]; kw=[liscie(150,24,24,9,m,2.6,.7) for m in('kwb','kwf','kwr')]; krz=[liscie(1900,46,46,42,'lisc',4.2,.75) for _ in range(2)]; hort=liscie(260,44,44,34,'kwb',5.5,.92)
    pts=[]; k=0
    while len(pts)<330 and k<9000:
        k+=1; x,y=r.uniform(60,2400),r.uniform(1240,2600)
        if not wsr(RAB,x,y) or any((x-a)**2+(y-b)**2<34**2 for a,b in pts) or any(math.hypot(x-a,y-b)<30 for a,b,_h,_k in DRZ): continue
        pts.append((x,y))
    for x,y in pts:
        tyl=min(x-45 if y<2350 else 999,2610-y); o=r.uniform(0,6.28); s=r.uniform(.85,1.2); g=int((x+y*.7)//170)%4
        if tyl<55: klon(krz[r.randrange(2)],x,y,40,s,o); (g==1) and klon(hort,x,y,52,s*.95,o)
        elif tyl<105: klon(traw[r.randrange(3)],x,y,-2,s*(1 if g%2 else .8),o) if g!=2 else (klon(krz[0],x,y,30,s*.75,o),klon(hort,x,y,36,s*.75,o))
        else: j=g%3; klon(byl[j],x,y,16,s,o); klon(kw[j],x,y,36*s,s,o)
    for x,y,h,k in DRZ:
        drzewo(x,y,h,k,58)
        for j in range(7): klon(R.choice(gal),x+R.uniform(-.2,.2)*k,y+R.uniform(-.2,.2)*k,h*R.uniform(.8,.92),R.uniform(.8,1.1)*k/230,R.uniform(0,6)) # liście na czubku pnia
    sal=[kepka(130,11,20,m,3.2,.5) for m in('lisc','trawaoz','bylsz')]
    for a,(x,y) in enumerate(SKR):
        for i in range(8):
            for j in range(3): klon(sal[(i//3+a)%3],x+18+i*20.5,y+17+j*23,47,r.uniform(.8,1.25),r.uniform(0,6))
