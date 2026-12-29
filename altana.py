# Osobna altana śmietnikowa w stylu ogrodzenia, w linii ogrodzenia na północ od bramy: białe słupki na cokole z cegły, stalowe pręty, grafitowy dach.
# Drzwi od drogi (do środka) i od podwórka (na zewnątrz). Za prętami do wysokości 128 cm czarna blacha zasłania pojemniki.
BX0,BX1,BY0,BY1=4520,4727,12,225; SL=32; HB=208; G0,G1=78.5,158.5
def slupA(x0,y0):
    x1,y1=x0+SL,y0+SL
    box(x0-2.5,y0-2.5,-5,x1+2.5,y1+2.5,34,'cokol',.4); box(x0-4,y0-4,34,x1+4,y1+4,38,'kolumna',.8); box(x0,y0,38,x1,y1,HB,'kolumna',.6)
    box(x0-2.5,y0-2.5,HB-16,x1+2.5,y1+2.5,HB-12,'kolumna',.8)
for x in(BX0,BX1-SL):
    for y in(BY0,BY1-SL): slupA(x,y)
def krata(a,b,os,c,dol,gora=196,blacha=128): # kraty jak w ogrodzeniu; os 'y' = ściana wzdłuż y na x=c
    P=(lambda t,z,o=0:(c+o,t,z)) if os=='y' else (lambda t,z,o=0:(t,c+o,z))
    n=max(2,round((b-a)/11.5)); s=(b-a)/n
    for i in range(n+1): q=P(a+i*s,0); walec(q[0],q[1],dol,gora,.85,'stal',n=10)
    for z in(dol+5,blacha+2 or 90,gora-16,gora-1) if blacha else (dol+5,gora-16,gora-1): rura([P(a,z),P(b,z)],1.5,'stal',res=2)
    for i in range(n): rura([P(a+(i+.5)*s+4.6*math.cos(k*math.pi/10),gora-8.5+6*math.sin(k*math.pi/10)) for k in range(20)],.65,'stal',True,1)
    k=-1.6 if (c>4620 if os=='y' else c>118) else 1.6 # blacha po wewnętrznej stronie prętów
    if not blacha: return
    p,q=P(a,dol+4,k-.3),P(b,blacha,k+.3); box(min(p[0],q[0]),min(p[1],q[1]),dol+4,max(p[0],q[0]),max(p[1],q[1]),blacha,'stal',0)
def cokol(x0,y0,x1,y1): box(x0,y0,-5,x1,y1,36,'cokol',.3); d=(3,0) if x1-x0<y1-y0 else (0,3); box(x0-d[0],y0-d[1],36,x1+d[0],y1+d[1],42,'kolumna',1)
for c in(BY0+12,BY1-12): cokol(BX0+SL,c-10,BX1-SL,c+10); krata(BX0+SL+3,BX1-SL-3,'x',c,42)
for c in(BX0+14,BX1-14):
    for a,b in((BY0+SL,G0-4),(G1+4,BY1-SL)): cokol(c-10,a,c+10,b); krata(a+3,b-3,'y',c,42,blacha=128 if c<4620 else 0)
    for y in(G0-4,G1): box(c-3,y,0,c+3,y+4,HB,'stal',.3)
box(XF-10,BY1+2,-5,XF+10,242,36,'cokol',.3); box(XF-13,BY1+2,36,XF+13,242,42,'kolumna',.8); box(XF-8,BY1-1,42,XF+8,246,142,'kolumna',.3) # styk ze słupkiem bramy
def skrz(c,kat): # zawias przy G0
    przed_=set(bpy.data.objects)
    for y in(G0+3,G1-3): box(c-2,y-2,5,c+2,y+2,198,'stal',.3)
    krata(G0+6,G1-6,'y',c,8)
    box(c-3,G1-12,96,c+3,G1-6,118,'stal',.3)
    for s in(-1,1): rura([(c+s*3,G1-9,109),(c+s*7,G1-9,109),(c+s*7,G1-21,109)],.9,'mosiadz')
    P=Vector(V(c,G0+1,0)); m=Matrix.Translation(P)@Matrix.Rotation(math.radians(kat),4,'Z')@Matrix.Translation(-P); bpy.context.view_layer.update()
    for o in set(bpy.data.objects)-przed_: o.matrix_world=m@o.matrix_world
OTW=W in('frontalt','altpodworko') # drzwi otwarte tylko na zbliżeniach
skrz(BX1-14,-86*OTW); skrz(BX0+14,-80*OTW)
# belka, gzyms i dach czterospadowy
for q in((BX0,BY0,BX1,BY0+18),(BX0,BY1-18,BX1,BY1),(BX0,BY0+18,BX0+18,BY1-18),(BX1-18,BY0+18,BX1,BY1-18)): box(*q[:2],HB,*q[2:],HB+10,'kolumna',.6)
box(BX0-3,BY0-3,HB+10,BX1+3,BY1+3,HB+13,'kolumna',.8); box(BX0-7,BY0-6,HB+13,BX1+7,BY1+6,HB+19,'kolumna',1)
z0,z1=HB+19,HB+72; e=(BX0-10,BX1+10,BY0-9,BY1+9); ym=(e[2]+e[3])/2; xm=(e[0]+e[1])/2
bryla([V(e[0],e[2],z0),V(e[1],e[2],z0),V(e[1],e[3],z0),V(e[0],e[3],z0),V(xm,ym,z1)],[(3,2,1,0),(0,1,4),(1,2,4),(2,3,4),(3,0,4)],'glazura')
for c in((e[0],e[2]),(e[1],e[2]),(e[1],e[3]),(e[0],e[3])): gasior((*c,z0+.5),(xm,ym,z1),4)
walec(xm,ym,z1-2,z1+6,2.2,'stal',n=16); kula(xm,ym,z1+9,4.2,'stal'); walec(xm,ym,z1+12,z1+24,1.4,'stal',.1,n=12)
for y in(BY0+SL/2,BY1-SL/2):
    f=BX1; box(f,y-6,150,f+9,y+6,165,'stal',.4); box(f+1.5,y-4.5,149.4,f+7.5,y+4.5,150,'latarnia',0) # kinkiety jak na ogrodzeniu
    if NOC:
        l=bpy.data.lights.new('k','SPOT'); l.energy=26; l.spot_size=math.radians(95); l.spot_blend=.8; l.shadow_soft_size=.04; l.color=(1,.66,.36); o=bpy.data.objects.new('k',l); o.location=V(f+5,y,147); bpy.context.collection.objects.link(o)
for n,c in(('pn',(.015,.10,.28)),('pz',(.02,.16,.05)),('py',(.62,.42,.02)),('pb',(.12,.055,.02)),('pc',(.03,.03,.032))): farba(n,c,.45)
def pojemnik(x,y,k,m):
    a,b=23,25; q=.82
    bryla([V(x-a*q,y-b*q,6),V(x+a*q,y-b*q,6),V(x+a*q,y+b*q,6),V(x-a*q,y+b*q,6),V(x-a,y-b,86),V(x+a,y-b,86),V(x+a,y+b,86),V(x-a,y+b,86)],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m,1.5)
    box(x-a-1,y-b-1,86,x+a+1,y+b+1,91,m,1.5)
    if k: rura([(x-15,y+k*(b+2),88),(x+15,y+k*(b+2),88)],1.2,m)
for i,(m1,m2) in enumerate((('py','pc'),('pn','pb'),('pz','pc'))): x=BX1-56-i*48; pojemnik(x,51.8,0,m1); pojemnik(x,186,-1,m2)
punkt(xm,ym,200,6 if NOC else 18,10,(1,.7,.42) if NOC else (1,.86,.7))
