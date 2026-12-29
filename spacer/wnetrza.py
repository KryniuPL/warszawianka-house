# Wizualizacje wnętrz z modelu spaceru. Użycie: wnetrza.py <nazwa> <szer> <wys> <próbki>
import os,sys,time; HERE=os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE+'/..'); exec(open('lib.py').read()); 
def V(x,y,z): return (x/100,-y/100,z/100)
K={'ai-sypialnia-projekt-1':('p',(226,460,150),(142,30,86),14),'ai-sypialnia-projekt-2':('p',(190,120,132),(104,592,140),16),
 'ai-pokoj-z-balkonem-1':('p',(390,345,155),(640,-10,70),14),'ai-pokoj-nad-wejsciem-1':('p',(418,655,160),(580,880,72),13),'ai-pokoj-nad-wejsciem-2':('p',(400,872,160),(560,640,60),13),
 'ai-pokoj-prawy-1':('p',(800,358,155),(985,50,65),14),'ai-sypialnia-projekt-3':('p0',(190,120,132),(104,592,140),16),'ai-garderoba-pokoju-lewego-2':('p',(256,742,150),(135,600,105),14),'ai-sypialnia-projekt-4':('p',(172,372,146),(92,592,112),18),'ai-pokoj-lewy-1':('b',(40,582,155),(260,240,70),14)} # układ, kamera, cel, ogniskowa
n=sys.argv[1]; uk,a,b,mm=K[n]; z=0; bpy.ops.wm.open_mainfile(filepath=HERE+f'/dom_{uk}.blend'); W,H_=int(sys.argv[2]),int(sys.argv[3]); os.makedirs('wynik',exist_ok=True)
a,b=[V(q[0],q[1],q[2]+z) for q in(a,b)]; c=bpy.data.cameras.new('c'); c.lens=mm; c.clip_start=.02; o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); o.location=a; o.rotation_euler=(Vector(b)-Vector(a)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.camera=o
t=time.time(); render(HERE+f'/../wynik/{n}.png',W,H_,int(sys.argv[4]),.6); print('czas',n,round(time.time()-t),flush=True)
