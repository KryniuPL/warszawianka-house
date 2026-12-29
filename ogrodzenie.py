# Klasyczne ogrodzenie od drogi (wschodnia granica, x=4727): słupki tynkowane z cokołem z cegły, stalowe przęsła, brama 3 m, furtka 1,2 m, latarnie.
# Wykonywane przez dzialka3d.py w trybach front (dzień) i frontnoc (zmierzch).
NOC=W=='frontnoc'
farba('stal',(.014,.014,.015),.38,Metallic=.7); XF=4704.5 # oś ogrodzenia
swiatlo('latarnia',(1,.58,.24),3.2 if NOC else .8)
def slup(y,h,lat):
    x=XF; a=22.5
    box(x-a-3,y-a-3,-5,x+a+3,y+a+3,34,'cokol',.4); box(x-a-4.5,y-a-4.5,34,x+a+4.5,y+a+4.5,38,'kolumna',.8)
    box(x-a,y-a,38,x+a,y+a,h-14,'kolumna',.6); box(x-a-2.5,y-a-2.5,h-22,x+a+2.5,y+a+2.5,h-18,'kolumna',.8)
    box(x-a-3,y-a-3,h-14,x+a+3,y+a+3,h-10,'kolumna',.8); box(x-a-6,y-a-6,h-10,x+a+6,y+a+6,h-4,'kolumna',1)
    q=a+6; bryla([V(x-q,y-q,h-4),V(x+q,y-q,h-4),V(x+q,y+q,h-4),V(x-q,y+q,h-4),V(x-8,y-8,h+3),V(x+8,y-8,h+3),V(x+8,y+8,h+3),V(x-8,y+8,h+3)],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],'kolumna')
    if lat:
        z=h+3; box(x-8,y-8,z,x+8,y+8,z+3,'stal',.3); walec(x,y,z+3,z+10,2.6,'stal',n=20); box(x-9,y-9,z+10,x+9,y+9,z+12.5,'stal',.3)
        d,g=8,12; z0,z1=z+12.5,z+41
        for sx in(-1,1):
            for sy in(-1,1): rura([(x+sx*d,y+sy*d,z0),(x+sx*g,y+sy*g,z1)],.75,'stal',res=1)
        d-=.6; g-=.6; o=bryla([V(x-d,y-d,z0),V(x+d,y-d,z0),V(x+d,y+d,z0),V(x-d,y+d,z0),V(x-g,y-g,z1),V(x+g,y-g,z1),V(x+g,y+g,z1),V(x-g,y+g,z1)],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],'latarnia'); o.visible_shadow=False
        box(x-15,y-15,z1,x+15,y+15,z1+1.8,'stal',.3); w=15; bryla([V(x-w,y-w,z1+1.8),V(x+w,y-w,z1+1.8),V(x+w,y+w,z1+1.8),V(x-w,y+w,z1+1.8),V(x-3,y-3,z1+13),V(x+3,y-3,z1+13),V(x+3,y+3,z1+13),V(x-3,y+3,z1+13)],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],'stal')
        kula(x,y,z1+16,3,'stal')
        if NOC: punkt(x,y,z0+15,75,9,(1,.66,.36))
    else: # kinkiet świecący w dół, od strony drogi
        f=x+a; zk=h-40; box(f,y-6,zk,f+9,y+6,zk+15,'stal',.4); box(f+1.5,y-4.5,zk-.6,f+7.5,y+4.5,zk,'latarnia',0)
        if NOC:
            l=bpy.data.lights.new('k','SPOT'); l.energy=30; l.spot_size=math.radians(95); l.spot_blend=.8; l.shadow_soft_size=.04; l.color=(1,.66,.36); o=bpy.data.objects.new('k',l); o.location=V(f+5,y,zk-2); bpy.context.collection.objects.link(o)
def prety(y0,y1,dol,gora,sr=None,ozd=True): # stalowe pręty z grotami; gora = funkcja wysokości
    n=max(2,round((y1-y0)/11.5)); s=(y1-y0)/n
    for i in range(n+1):
        y=y0+i*s; t=gora(y); walec(XF,y,dol,t,.85,'stal',n=10); walec(XF,y,t,t+1.6,1.7,'stal',n=10); walec(XF,y,t+1.6,t+11,1.5,'stal',.12,n=10)
    ys=[y0+(y1-y0)*i/24 for i in range(25)]
    for dz in(-8,-24): rura([(XF,y,gora(y)+dz) for y in ys],1.5,'stal',res=2)
    rura([(XF,y0,dol+6),(XF,y1,dol+6)],1.6,'stal',res=2)
    if ozd:
        for i in range(n): y=y0+(i+.5)*s; z=gora(y)-16; rura([(XF,y+4.6*math.cos(k*math.pi/10),z+4.6*math.sin(k*math.pi/10)*1.35) for k in range(20)],.65,'stal',True,1)
def przeslo(ya,yb):
    box(XF-12,ya,-5,XF+12,yb,36,'cokol',.3); box(XF-16,ya,36,XF+16,yb,42,'kolumna',1); prety(ya+5,yb-5,42,lambda y:142)
def skrzydlo(ya,yb,gora,klamka):
    for y in(ya,yb): box(XF-2,y-2,6,XF+2,y+2,gora(y)+3,'stal',.3)
    prety(ya+(yb-ya)*.07,yb-(yb-ya)*.07,8,gora); rura([(XF,ya,56),(XF,yb,56)],1.6,'stal',res=2)
    n=max(3,round((yb-ya)/11.5)); s=(yb-ya)/n
    for i in range(n): y=ya+(i+.5)*s; walec(XF,y,10,56,.6,'stal',n=8)
    if klamka: s=1 if klamka==yb else -1; box(XF-3,klamka-s*7-3,92,XF+3,klamka-s*7+3,114,'stal',.3); rura([(XF+3,klamka-s*7,106),(XF+7,klamka-s*7,106),(XF+7,klamka-s*19,106)],.9,'mosiadz')
SY=([] if ALTANA else [22])+[267.5,612.5,877.5,1143,1307]+[1307+264.6*i for i in range(1,6)]; LAT={267.5,612.5,1143,1307}
for y in SY: slup(y,205 if y in LAT else 172,y in LAT)
for a,b in zip(SY,SY[1:]):
    if (a,b) not in((267.5,612.5),(1143,1307)): przeslo(a+22.5,b-22.5)
exec(open('./altana.py' if ALTANA else './wiata.py').read())
luk_b=lambda y:150+34*math.sin(math.pi*(y-292)/(588-292)) # brama dwuskrzydłowa z łukiem
skrzydlo(292,438.5,luk_b,None); skrzydlo(441.5,588,luk_b,441.5)
luk_f=lambda y:150+18*math.sin(math.pi*(y-1168)/(1282-1168)); skrzydlo(1167,1283,luk_f,1167)
box(XF+22.5,1143-6,118,XF+24.5,1143+6,142,'mosiadz',.4) # domofon
if NOC:
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; t=w.node_tree; K=t.links.new; N=t.nodes.new
    b=t.nodes.get('Background') or N('ShaderNodeBackground'); g=N('ShaderNodeTexCoord'); s=N('ShaderNodeSeparateXYZ'); K(g.outputs['Generated'],s.inputs[0]); r=N('ShaderNodeValToRGB'); K(s.outputs[2],r.inputs[0]); e=r.color_ramp.elements
    e[0].position=0; e[0].color=(.62,.34,.22,1); e[1].position=1; e[1].color=(.03,.06,.17,1)
    for p,c in((.10,(.42,.30,.36,1)),(.28,(.15,.19,.38,1)),(.55,(.06,.10,.25,1))): q=e.new(p); q.color=c
    K(r.outputs[0],b.inputs[0]); b.inputs[1].default_value=.62
    # światło w oknach domu i przy wejściu
    m=M['szyba'].copy(); q=m.node_tree.nodes['Principled BSDF']; q.inputs['Emission Color'].default_value=(1,.55,.22,1); q.inputs['Emission Strength'].default_value=.85
    for o in dom:
        if o.type=='MESH' and o.data.materials and o.data.materials[0]==M['szyba']: o.data.materials[0]=m
    punkt(3985,1226,250,75,8,(1,.68,.4))
