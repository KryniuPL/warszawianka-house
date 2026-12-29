# Choinka (świerk) w południowo-wschodnim rogu działki, przy drodze, od strony sąsiada
zielone('swierk',(.018,.050,.026),(.050,.105,.048),.15)
def galaz(seed): # gałąź długości 100 cm wzdłuż +x: zwisa, a koniec lekko się podnosi
    r=random.Random(seed); v=[]; f=[]; os=lambda t:Vector((t,0,-.30*t+.16*t*t))
    def igly(p,d,n,dl):
        for i in range(n):
            q=p+d*(i/n); k=Vector((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1)+.25)).normalized(); u=(k*.75+d.normalized()*.65).normalized()*dl*r.uniform(.75,1.2); w=u.cross(Vector((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1)))).normalized()*.0045; j=len(v)
            v.extend(tuple(x) for x in(q-w,q+w,q+u+w*.4,q+u-w*.4)); f.append((j,j+1,j+2,j+3))
    igly(os(0.05),os(1)-os(.05),160,.055)
    for i in range(17):
        t=.12+.86*i/17; d=.46*(1-t)**.75+.07
        for s in(-1,1): igly(os(t),Vector((d*.72,s*d*.78,-d*.20+r.uniform(-.03,.03))),int(26+d*150),.055)
    return ukryj(mesh('gal',v,f,'swierk'))
def choinka(x,y,h,r0):
    gs=[galaz(i) for i in range(4)]; walec(x,y,-5,h-12,9,'orzech',1.2,n=16); rr=random.Random(5); n=int(h/15); kat=0
    for i in range(n):
        t=(i+.3)/n; z=38+(h-50)*t; r=r0*(1-t)**.92+9; m=max(6,int(15-8*t))
        for k in range(m):
            kat+=2.39996; o=klon(gs[rr.randrange(4)],x,y,z+rr.uniform(-7,7)); s=r/100*rr.uniform(.86,1.1); o.scale=(s,s*(1.0 if t<.8 else 1.2),s); o.rotation_euler=(rr.uniform(-.2,.2),-.42*t**2-.02,kat+rr.uniform(-.25,.25))
    for k in range(5): o=klon(gs[k%4],x,y,h-26); o.scale=(.26,.26,.26); o.rotation_euler=(0,-1.25,k*1.257)
choinka(4555,2478,620,150)
