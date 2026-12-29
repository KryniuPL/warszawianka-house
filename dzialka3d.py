# Cała działka z domem (bryła z elewacji zamiennych A-9..A-12) i przyszłym garażem.
# python dzialka3d.py wjazd|zogrodu|zpoludnia|zpodjazdu|front|frontnoc|wiata plik.png W H próbki ekspozycja
src=open('./garaz_v1.py').read()
exec(src.split('# teren\n')[0].replace('inputs[1].default_value=.4','inputs[1].default_value=.03').replace('inputs[1].default_value=.6','inputs[1].default_value=.95'))
wyt=lambda a,b: src[src.index(a):src.index(b)]
BIAL='tynk'
# ---------- DOM: z=0 to podłoga parteru, na końcu całość podnoszona o 53 cm
przed=set(bpy.data.objects)
def pr(os,p,a,b,mat,fz=0): # wielokąt (s,z) wyciągnięty wzdłuż osi os
    n=len(p); P=(lambda t,s,z:V(t,s,z)) if os=='x' else (lambda t,s,z:V(s,t,z))
    return bryla([P(t,s,z) for t in(a,b) for s,z in p],[tuple(range(n)),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],mat,fz)
T42=math.tan(math.radians(42)); GR=30 # pionowa grubość dachu
YD,YW,YE=3481,1226,1226
zM=lambda x:823-abs(x-YD)*T42; zW=lambda y:729-abs(y-YW)*T42; zE=lambda y:682-abs(y-YE)*T42
luk=lambda s0,s1,zp,str_:(lambda s:zp+str_*math.sqrt(max(0,1-((s-(s0+s1)/2)/((s1-s0)/2))**2)))
fz=lambda g,s:g(s) if callable(g) else g
def sc(os,c0,c1,a,b,otw,z0,top,lam=(),mat=BIAL): # ściana: os = kierunek biegu ściany ('y' ściana x=const)
    cut={a,b,*lam}
    for o in otw:
        cut|={o[0],o[1]}
        if callable(o[3]): cut|={o[0]+(o[1]-o[0])*i/24 for i in range(25)}
    cut=sorted(c for c in cut if a<=c<=b)
    for s,e in zip(cut,cut[1:]):
        dol=[(z0,z0)]; 
        for o in sorted((o for o in otw if o[0]<=s+.01 and e<=o[1]+.01),key=lambda o:o[2]):
            q=dol.pop(); 
            if o[2]>q[0]+.1: pr('x' if os=='y' else 'y',[(s,q[0]),(e,q[1]),(e,o[2]),(s,o[2])],c0,c1,mat)
            dol.append((fz(o[3],s),fz(o[3],e)))
        q=dol[-1]; pr('x' if os=='y' else 'y',[(s,q[0]),(e,q[1]),(e,fz(top,e)),(s,fz(top,s))],c0,c1,mat)
def okd(os,c,k,a,b,z0,z1,kol=2,rz=(),opaska=True,drz=False,pod=True):
    """okno domu: c = lico ściany, k = kierunek na zewnątrz"""
    B=lambda s0,s1,za,zb,d0,d1,m,f=.3: box(*((min(c+k*d0,c+k*d1),s0,za,max(c+k*d0,c+k*d1),s1,zb) if os=='y' else (s0,min(c+k*d0,c+k*d1),za,s1,max(c+k*d0,c+k*d1),zb)),m,f)
    P=(lambda s,z,d:(c+k*d,s,z)) if os=='y' else (lambda s,z,d:(s,c+k*d,z)); g=lambda s:fz(z1,s); zm=max(g(a+(b-a)*i/40) for i in range(41))
    B(a-2,b+2,z0-2,zm+2,-20,-16,'szyba',0)
    ks=[(a+(b-a)*i/40,g(a+(b-a)*i/40)) for i in range(41)] if callable(z1) else [(a,z1),(b,z1)]
    rura([P(a,z0,-12)]+[P(s,z,-12) for s,z in ks]+[P(b,z0,-12)],5,'dabz',True,2)
    for i in range(1,kol): s=a+(b-a)*i/kol; gl=(kol%2==0 and i==kol//2) or kol==3; w=4.5 if gl else 1.7; B(s-w,s+w,z0,g(s),-15,-9 if gl else -11,'dabz',.2)
    for z in rz: B(a,b,z-1.7,z+1.7,-15,-11,'dabx' if os=='x' else 'daby',.2)
    if opaska:
        o=[(a-7,z0)]+([(s+(-7 if i==0 else 7 if i==len(ks)-1 else 0),z+7) for i,(s,z) in enumerate(ks)])+[(b+7,z0)]; rura([P(s,z,0) for s,z in o],5.5,'kolumna',False,1)
    if pod: B(a-12,b+12,z0-7,z0,-10,6,'rynna',.4)
XW,XE,YS,YN=3035,3927,1802,650; pod=lambda f:(lambda s:f(s)-GR+3)
sz=[(3301,3451),(3514,3664)]
# ściany szczytowe
S_o=[(3221,3371,90,230),(3571,3721,90,230)]+[(a,b,313,533) for a,b in sz]; N_o=[(3306,3396,140,230),(3576,3666,140,230)]+[(a,b,378,518) for a,b in sz]
sc('x',YS-25,YS,XW,XE,S_o,0,pod(zM),(YD,)); sc('x',YN,YN+25,XW,XE,N_o,0,pod(zM),(YD,))
for a,b,z0,z1 in S_o[:2]: okd('x',YS,1,a,b,z0,z1,4,(160,))
for a,b,z0,z1 in S_o[2:]: okd('x',YS,1,a,b,z0,z1,4,(368,423,478))
for a,b,z0,z1 in N_o[:2]: okd('x',YN,-1,a,b,z0,z1,2,(185,))
for a,b,z0,z1 in N_o[2:]: okd('x',YN,-1,a,b,z0,z1,4,(448,))
# ściany od ogrodu i wejścia
W_o=[(1516,1696,0,230),(756,936,90,230)]; E_o=[(1567,1687,90,230),(745,885,90,230),(1146,1306,0,212)]
sc('y',XW,XW+25,YN+25,YS-25,W_o,0,zM(XW)-20); sc('y',XE-25,XE,YN+25,YS-25,E_o,0,zM(XE)-20)
okd('y',XW,-1,*W_o[0],4,(58,115,172),pod=False); okd('y',XW,-1,*W_o[1],4,(160,)); okd('y',XE,1,*E_o[0],2,(160,)); okd('y',XE,1,*E_o[1],2,(160,))
# wykusz z balkonem
BW=[(1091,1361,90,230)]; lb=luk(1126,1326,505,43); BB=[(1126,1326,288,lb)]
sc('y',2935,2960,990,1462,BW+BB,0,pod(zW),(YW,)); sc('x',990,1015,2960,3060,[],0,zW(990)-20); sc('x',1437,1462,2960,3060,[],0,zW(990)-20)
okd('y',2935,-1,*BW[0],6,(160,)); okd('y',2935,-1,1126,1326,288,lb,4,(345,400,455,505),pod=False)
box(2870,1055,268,2935,1397,285,'kolumna',1)
def bal_d(x0,y0,x1,y1,z):
    d=math.hypot(x1-x0,y1-y0); n=max(1,round(d/62)); U=lambda t:(x0+(x1-x0)*t,y0+(y1-y0)*t)
    for h in(z+6,z+95): rura([(*U(0),h),(*U(1),h)],3 if h>z+50 else 2,'daby',res=2)
    for i in range(n+1): rura([(*U(i/n),z),(*U(i/n),z+98)],2.6,'dabz',res=2)
    for i in range(n): 
        for p,q in((z+8,z+92),(z+92,z+8)): rura([(*U(i/n),p),(*U((i+1)/n),q)],1.5,'dabz',res=1)
bal_d(2876,1061,2876,1391,285); bal_d(2876,1061,2935,1061,285); bal_d(2876,1391,2935,1391,285)
# lukarna nad wejściem, belka i kolumny
le=luk(1136,1316,428,90); sc('y',4002,4027,1025,1427,[(1136,1316,328,le)],262,pod(zE),(YE,)); okd('y',4027,1,1136,1316,328,le,4,(380,428),pod=True)
for y in(1025,1402): sc('x',y,y+25,3920,4002,[],262,zE(1025)-20)
box(3920,1022,213,4031,1430,250,'kolumna',.8); box(3920,1016,250,4037,1436,264,'kolumna',1)
for y in(1062.5,1389.5):
    x=3996; box(x-28,y-28,-4,x+28,y+28,22,'kolumna',.8); walec(x,y,22,190,22.5,'kolumna',n=64); walec(x,y,190,197,23,'kolumna',27,n=64); box(x-30,y-30,197,x+30,y+30,213,'kolumna',.8)
for a,b in((1040,1140),(1312,1412)): box(XE,a,-4,XE+3,b,213,'cokol',0)
# drzwi wejściowe z doświetlem
box(XE-14,1146,0,XE-10,1306,212,'dabz',0); box(XE-10.5,1262,12,XE-8.5,1296,200,'szyba',0); box(XE-10.5,1186,100,XE-8.5,1222,190,'szyba',0); rura([(XE-9,1246,60),(XE-4,1246,60),(XE-4,1246,140),(XE-9,1246,140)],1.2,'czern'); rura([(XE,1140,0),(XE,1140,218),(XE,1312,218),(XE,1312,0)],5.5,'kolumna')
# cokół z cegły
for q in((XW-1.5,YN-1.5,XE+1.5,YN+1),(XW-1.5,YS-1,XE+1.5,YS+1.5),(XW-1.5,YN,XW+1,990),(XW-1.5,1462,XW+1,YS),(XE-1,YN,XE+1.5,YS),(2933.5,988.5,2937,1463.5),(2935,988.5,XW,991),(2935,1461,XW,1463.5)): box(q[0],q[1],-55,q[2],q[3],0,'cokol',0)
# dachy
def dach(os,c,f,pol,a,b,mat,wiatr):
    q=lambda s,o:(s,f(s)-o)
    for s in(-1,1):
        e=c+s*pol; pr(os,[q(c,0),q(e,0),q(e,7),q(c,7)],a,b,mat); pr(os,[q(c,7),q(e-s*2,7),q(e-s*2,GR-3),q(c,GR-3)],a+3,b-3,'daby' if os=='x' else 'dabx')
        for t0,t1 in wiatr: pr(os,[q(c,2),q(e,2),q(e,GR+4),q(c,GR+4)],t0,t1,'daby' if os=='x' else 'dabx',.4)
    g=(lambda t,s,z:(t,s,z)) if os=='x' else (lambda t,s,z:(s,t,z)); gasior(g(a,c,f(c)+1),g(b,c,f(c)+1),8.5)
Y0d,Y1d=563,1889
dach('y',YD,zM,530,Y0d,Y1d,'glazura',((Y0d-1,Y0d+4),(Y1d-4,Y1d+1)))
dach('x',YW,zW,281,2888,3400,'glazura',((2887,2892),)); dach('x',YE,zE,247,3600,4074,'glazura',((4070,4075),))
def wiaz(os,t,c,f,z,pol): # ozdobny wiązar w szczycie
    b=(f(c)-GR-z)/T42; m='daby' if os=='x' else 'dabx'; pr(os,[(c-b,z),(c+b,z),(c+b-22,z+20),(c-b+22,z+20)],t-7,t+7,m,.4); pr(os,[(c-7,z),(c+7,z),(c+7,f(c)-GR+4),(c-7,f(c)-GR+4)],t-7,t+7,'dabz',.4)
wiaz('y',YS+45,YD,zM,603,0); wiaz('y',YN-45,YD,zM,603,0); wiaz('x',2905,YW,zW,575,0)
def rynna(x0,y0,x1,y1,z): rura([(x0,y0,z),(x1,y1,z)],6.5,'rynna')
for s,X in((-1,XW),(1,XE)):
    e=YD+s*536; z=zM(YD+530)-3; g0,g1=(960,1492) if s<0 else (1000,1452); rynna(e,Y0d,e,g0,z); rynna(e,g1,e,Y1d,z)
    for y in(YN+14,YS-14): rura([(e,y,z-5),(e,y,z-14),(X+s*7,y,z-66),(X+s*7,y,-46)],4.5,'rynna')
for y0,y1 in((1370-50,1370+50),(675,735)): # kominy na kalenicy
    box(YD-22,y0,700,YD+22,y1,842,'cokol',0); box(YD-28,y0-6,842,YD+28,y1+6,850,'kolumna',.5); box(YD-24,y0-2,850,YD+24,y1+2,863,'cokol',0)
box(XW+25,YN+25,-40,XE-25,YS-25,250,'czern',0); box(2960,1015,-40,XW+30,1437,480,'czern',0)
dom=set(bpy.data.objects)-przed
for o in dom: o.location.z+=.53
# ---------- TEREN
exec(wyt('def wsr(','KAM='))
BASEN=bool(__import__('os').environ.get('BAS')); OGRODP=bool(__import__('os').environ.get('OGP')); PLYP=[]; exec(open('./ogrod3d.py').read())
ZAT=True # zatoczka do zawracania, wersja domyślna; False = sam dojazd
KAM={'basen':((930,2470,420),(2300,1720,0),24),'lot':((620,4050,1500),(2060,1420,-60),27),'krag':((1230,1560,190),(500,2170,20),25),'sciezka':((2050,1230,215),(640,2010,45),25),'ztarasu':((2690,1900,225),(1150,1850,-20),24),'wjazd':((6650,-1080,1620),(3000,1400,90),33.5),'zogrodu':((-1050,3250,1350),(2520,1010,190),29),'zpoludnia':((2750,3150,1450),(1830,810,60),29),'zpodjazdu':((3350,-420,760),(1650,860,60),28),'front':((6000,60,235),(4300,960,235),29),'wiata':((3985,660,185),(4480,250,125),26),'frontnoc':((5560,-120,170),(4420,865,170),25),'altpodworko':((3990,560,190),(4560,190,125),27),'frontalt':((5800,-360,215),(4350,585,215),33),'zrogu':((6350,3950,1050),(3750,1330,120),32)}[W]
cx,cy=KAM[0][:2]; exec(wyt('R=random.Random(4)','tr=[')); exec(wyt('def liscie(',"zywoplot(45,40,3600,40)"))
m=bpy.data.materials.new('laka'); m.use_nodes=True; t=m.node_tree; b=t.nodes['Principled BSDF']; g=t.nodes.new('ShaderNodeNewGeometry'); z=t.nodes.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value=.12; z.inputs['Detail'].default_value=8; r=t.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.35; r.color_ramp.elements[1].position=.68; r.color_ramp.elements[0].color=(.055,.095,.022,1); r.color_ramp.elements[1].color=(.16,.19,.06,1); t.links.new(g.outputs['Position'],z.inputs['Vector']); t.links.new(z.outputs[0],r.inputs[0]); t.links.new(r.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=1; M['laka']=m
farba('droga',(.23,.215,.195),.95,.8,25)
Q=60000; [plyta(p,-3,'laka') for p in([[(-Q,-Q),(Q,-Q),(Q,1750),(-Q,1750)],[(-Q,2150),(Q,2150),(Q,Q),(-Q,Q)],[(-Q,1750),(1500,1750),(1500,2150),(-Q,2150)],[(2300,1750),(Q,1750),(Q,2150),(2300,2150)]] if BASEN else [[(-Q,-Q),(Q,-Q),(Q,Q),(-Q,Q)]])]; plyta([(4727,-Q),(5627,-Q),(5627,Q),(4727,Q)],0,'droga',3)
pod2=[(3927,290),(4727,290),(4727,590),(4252,590),(4252,1125),(4727,1125),(4727,1325),(4252,1325),(4252,1495),(3927,1495)]; doj=[(1405,440),(1480,440),(1705,290),(3927,290),(3927,590),(1855,590),(1480,924),(1480,1040),(1405,1040)]
taras=[(2585,990),(2935,990),(2935,1462),(3035,1462),(3035,1802),(3221,1802),(3221,1992),(2585,1992)]
if ZAT:
    import json; doj=[tuple(p) for p in json.load(open('./zatoczka.json'))['pts']]
nawie=[pod2,doj,[(275,604),(425,604),(425,877),(275,877)],[(425,880),(745,880),(745,1062),(425,1062)],taras]
for p in nawie[:4]: plyta(p,2,'kostka',6)
ALTANA=True # altana śmietnikowa w stylu ogrodzenia; False = wcześniejsza drewniana wiata
FR=True # ogrodzenie od drogi i wiata śmietnikowa, wersja domyślna; False = bez nich
if FR: # posadzka wiaty śmietnikowej przy podjeździe
    al=[[(4520,12),(4727,12),(4727,225),(4520,225)],[(4420,70),(4520,70),(4520,167),(4420,167)],[(4420,167),(4515,167),(4515,290),(4420,290)]] if ALTANA else [[(4262,192),(4553,192),(4553,290),(4262,290)]]; nawie+=al
    for p in al: plyta(p,2,'kostka',6)
    if ALTANA: rura([(4420,290,1),(4420,70,1),(4520,70,1)],4,'kamien',False,2)
if ZAT:
    exec(wyt('def obwodka(','for k in range(6): box(300'))
    for a,b in((295,317),(563,585)): plyta([(3927,a),(4705,a),(4705,b),(3927,b)],2.3,'granit') # pasek ciemnej kostki aż do bramy
    rura([(3927,290,1),(4420,290,1)],5,'kamien',False,2); rura([(4252,590,1),(4682,590,1)],5,'kamien',False,2)
farba('deska',(.33,.30,.265),.8,.2,50)
for d,h in((0,15),(30,30),(60,45)): plyta([(2585+d,990+d*.0),(2935,990+d*.0),(2935,1462),(3035,1462),(3035,1802),(3221-d,1802),(3221-d,1992-d),(2585+d,1992-d)],h,'kamien' if h<45 else 'deska',15)
for d,h in((0,17),(30,33),(60,49)): r=251-d; plyta([(3927,1226-r),(4030,1226-r)]+[(4030+r*math.sin(a*math.pi/30),1226-r*math.cos(a*math.pi/30)) for a in range(1,30)]+[(4030,1226+r),(3927,1226+r)],h,'kamien',17)
# drobiazgi: pompa ciepła, śmietnik, zbiornik, meble tarasowe
box(3795,598,8,3895,634,95,'kolumna',2); walec(0,0,-1,1,36,'czern',n=40).matrix_world=Matrix.Translation(V(3838,597,52))@Matrix.Rotation(math.pi/2,4,'X')
S5=-60 if FR else 0 # krzewy stoją za ogrodzeniem
for i in range(0 if FR else 9): box(4627+S5,200,6+i*14,4727+S5,204,16+i*14,'dabx',.2); box(4627+S5,200,6+i*14,4631+S5,300,16+i*14,'daby',.2); box(4723+S5,200,6+i*14,4727+S5,300,16+i*14,'daby',.2)
walec(4274,2352,-2,4,38,'rynna',n=40)
def stol(x,y):
    box(x-50,y-95,117,x+50,y+95,121,'daby',1)
    for a in(-40,40):
        for c in(-85,85): box(x+a-3,y+c-3,45,x+a+3,y+c+3,117,'dabz',.2)
    for s in(-1,1):
        for c in(-55,0,55): xx=x+s*78; box(xx-22,y+c-21,86,xx+22,y+c+21,91,'kolumna',2); box(xx+s*18,y+c-21,91,xx+s*23,y+c+21,132,'kolumna',2); [box(xx+p-1.5,y+c+q-1.5,45,xx+p+1.5,y+c+q+1.5,86,'czern',0) for p in(-18,18) for q in(-17,17)]
stol(2790,1650)
NAW0=len(nawie); ogrod_a()
# trawa: tylko działka i pas dookoła
CX,CY=KAM[0][:2] if (BASEN or OGRODP) and KAM[0][2]<400 else (-9999,-9999); BL=620 # przy kamerze gęste, losowo obrócone kępki
trd=[kepka(1700,42,6,'trawa',1.2,.6) for _ in range(3)]; ile=0
for ix in range(0,59):
    for iy in range(0,33):
        x,y=ix*80+40,iy*80+40
        if x>4700 or (X0-35<x<X1+35 and Y0-35<y<Y1+35) or (XW-30<x<XE+30 and YN-30<y<YS+30) or math.hypot(x-4030,y-1226)<285 or any(wsr(p,x+q,y+w) for p in nawie for q in(-38,0,38) for w in(-38,0,38)): continue
        if math.hypot(x-CX,y-CY)<BL: continue
        klon(R.choice(trd),x,y,-2,1,R.choice((0,1,2,3))*math.pi/2); ile+=1
# drobna trawa przy krawędziach nawierzchni
trm=kepka(420,20,6,'trawa',1.2,.6)
for ix in range(0,118):
    for iy in range(0,67):
        x,y=ix*40+20,iy*40+20; bx,by=(ix//2)*80+40,(iy//2)*80+40
        zaj=lambda x,y,d:(X0-d<x<X1+d and Y0-d<y<Y1+d) or (XW-d<x<XE+d and YN-d<y<YS+d) or math.hypot(x-4030,y-1226)<251+d or any(wsr(p,x+q,y+w) for p in nawie for q in(-d,0,d) for w in(-d,0,d))
        if x<4710 and (bx>4700 or zaj(bx,by,38) or math.hypot(bx-4030,by-1226)<285) and not zaj(x,y,18): klon(trm,x,y,-2,1,R.uniform(0,6))
print('trawa',ile)
if BASEN or OGRODP: # drobna trawa przy basenie, kręgu, skrzyniach i rabatach
    dr2=kepka(260,11,6,'trawa',1.1,.6); nn=nawie[NAW0:]
    if CX>-9000:
        dr3=kepka(95,12,6,'trawa',1.15,.6)
        for ix in range(-52,53):
            for iy in range(-52,53):
                px,py=CX+ix*14+R.uniform(-3,3),CY+iy*14+R.uniform(-3,3)
                if math.hypot(px-CX,py-CY)<BL+30+R.uniform(0,110) and 60<px<4600 and 60<py<2590 and not zaj(px,py,10): klon(dr3,px,py,-2,1,R.uniform(0,6))
    for p in nn:
        n=len(p); zn=1 if sum(p[i][0]*p[(i+1)%n][1]-p[(i+1)%n][0]*p[i][1] for i in range(n))>0 else -1
        for i in range(n):
            (xa,ya),(xb,yb)=p[i],p[(i+1)%n]; d=math.hypot(xb-xa,yb-ya)
            if d<1: continue
            nx,ny=zn*(yb-ya)/d,-zn*(xb-xa)/d
            for j in range(-3,int(d/13)+4):
                for o in(12,24,37):
                    px,py=xa+(xb-xa)*j*13/d+nx*o,ya+(yb-ya)*j*13/d+ny*o
                    if 60<px<4600 and 60<py<2590 and not any(wsr(q,px+u*9,py+w*9) for q in nawie for u in(-1,1) for w in(-1,1)): klon(dr2,px,py,-2,1,R.uniform(0,6))
if ZAT: # obrzeże i trawa przy krawędzi zatoczki
    n=len(doj); drob=kepka(260,11,6,'trawa',1.1,.6); A2=sum(doj[i][0]*doj[(i+1)%n][1]-doj[(i+1)%n][0]*doj[i][1] for i in range(n)); zn=1 if A2>0 else -1
    k0=next(i for i in range(n) if doj[i][0]>3900 and doj[i][1]<300); rura([(x,y,1) for x,y in doj[k0:]+doj[:k0]],5,'kamien',False,2)
    for i in range(n):
        (xa,ya),(xb,yb)=doj[i],doj[(i+1)%n]; d=math.hypot(xb-xa,yb-ya)
        if d<1 or (xa>3900 and xb>3900) or (xa<1482 and xb<1482): continue
        nx,ny=zn*(yb-ya)/d,-zn*(xb-xa)/d
        for j in range(int(d/13)+1):
            for o in(17,33,48):
                px,py=xa+(xb-xa)*j*13/d+nx*o,ya+(yb-ya)*j*13/d+ny*o
                if not wsr(doj,px,py) and not wsr(taras,px,py) and not wsr(pod2,px,py) and py<2600: klon(drob,px,py,-2,1,R.uniform(0,6))

zywoplot(45,40,4470 if ALTANA else 4660 if FR else 4560,40); zywoplot(45,100,25,2630); zywoplot(40,2625,4690,2618)
if BASEN or OGRODP: # druga, ciaśniejsza warstwa liści od strony ogrodu
    for i in range(150): klon(R.choice(tuja),60+i*31,2612+R.uniform(-6,6),R.uniform(70,112),1,R.uniform(0,6),R.uniform(.8,1.02))
    for i in range(80): klon(R.choice(tuja),55+R.uniform(-6,6),110+i*31,R.uniform(70,112),1,R.uniform(0,6),R.uniform(.8,1.02))
nis=[liscie(2600,34,34,34,'lisc',3.6,.75) for _ in range(2)]
for a,b in((640,1080),(1375,2570)) if ALTANA else ((110,230),(640,1080),(1375,2570)) if FR else ((30,170),(640,1080),(1375,2570)):
    for i in range(int((b-a)/46)+1): klon(R.choice(nis),4695+S5+15*FR,a+i*46,34,1,R.uniform(0,6),1.2)
kr=liscie(1500,32,32,28,'lisc',3.6,.6)
for i in range(9): klon(kr,3085+i*95,1850 if 3085+i*95>3250 else 2040,24,R.uniform(.8,1.15),R.uniform(0,6))
for i in range(6): klon(kr,470+i*52,1112,22,.95,R.uniform(0,6))
if ZAT:
    for i in range(8): klon(kr,2545,985+i*50,19,.78,R.uniform(0,6))
sz=kepka(420,13,30,'szalwia',.7,.55); lw=kepka(170,15,17,'lawenda',1.9,.35)
def law(x,y): q=R.uniform(.9,1.25); klon(sz,x,y,-2,q,R.uniform(0,6)); klon(lw,x,y,24*q,q,R.uniform(0,6))
for i in range(19): law(795+i*31,1112)
for i in range(9): law(3962+R.uniform(-5,5),1530+i*30); 
for i in range(5): law(3962,620+i*30) if 0 else None
for x,y,h,k in((1750,2520,500,150),(560,1750,470,150),(2150,300-120,1,1),(3700,2300,480,150)): 
    if h>1 and not(W=='zpoludnia' and x==1750) and not((BASEN or OGRODP) and x in(1750,560)): drzewo(x,y,h,k,80)
# otoczenie: drzewa poza działką, z dala od osi kamery
kk=math.atan2(KAM[1][1]-cy,KAM[1][0]-cx); licz=0; R2=random.Random(11)
while licz<75:
    x,y=R2.uniform(-9000,15000),R2.uniform(-9000,12000)
    if -500<x<5900 and -500<y<3300: continue
    d=math.hypot(x-cx,y-cy); a=abs((math.atan2(y-cy,x-cx)-kk+math.pi)%(2*math.pi)-math.pi); g=math.hypot(KAM[1][0]-cx,KAM[1][1]-cy)
    if a>.8 or d<g*1.35 or 4500<x<5900: continue
    drzewo(x,y,R2.uniform(700,1250),R2.uniform(270,430),40); licz+=1
ogrod_b(); exec(open('./choinka.py').read())
if FR: exec(open('./ogrodzenie.py').read())
if W!='frontnoc':
    exec(wyt('# niebo z chmurami','slonce(*'))
    slonce(*((1,-.35,38) if W in('wjazd','zpodjazdu','front','frontalt') else (-.35,.95,45) if W in('wiata','altpodworko') else (.35,.9,38) if W in('zpoludnia','zrogu') else (-.25,.95,40) if W in('basen','lot','krag','sciezka','ztarasu') else (-.75,.75,36)),3.6,(1,.89,.74))
if W=='altpodworko': exec(open('./popr_altana.py').read())
kam=kamera(*KAM[0],*KAM[1],KAM[2])
kam.shift_y={'front':.09,'frontalt':.085,'frontnoc':.07,'wiata':.03,'altpodworko':.04}.get(W,0) # pionowe krawędzie zostają pionowe, mniej pustej drogi
s0=time.time(); render(sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),float(sys.argv[6])); print('czas',round(time.time()-s0))
