# Wizualizacje wnętrz z modelu spaceru. Użycie: wnetrza.py <nazwa> <szer> <wys> <próbki>
import os,sys,time; HERE=os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE+'/..'); exec(open('lib.py').read()); bpy.ops.wm.open_mainfile(filepath=HERE+'/dom_p.blend')
def V(x,y,z): return (x/100,-y/100,z/100)
K={'ai-pokoj-nad-wejsciem-1':((548,560,160),(470,860,80),13,0),'ai-pokoj-nad-wejsciem-2':((400,872,160),(560,640,60),13,0),'ai-hol-projekt-1':((360,430,155),(840,450,120),15,0),'ai-pokoj-lewy-projekt-1':((215,540,155),(120,60,85),14,0),'ai-strych-1':((1004,401,82),(300,401,72),14,318),'ai-strych-2':((640,440,85),(500,200,30),13,318)}
n=sys.argv[1]; a,b,mm,z=K[n]; W,H_=int(sys.argv[2]),int(sys.argv[3]); os.makedirs('wynik',exist_ok=True)
a,b=[V(q[0],q[1],q[2]+z) for q in(a,b)]; c=bpy.data.cameras.new('c'); c.lens=mm; c.clip_start=.02; o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); o.location=a; o.rotation_euler=(Vector(b)-Vector(a)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.camera=o
t=time.time(); render(HERE+f'/../wynik/{n}.png',W,H_,int(sys.argv[4]),.6); print('czas',n,round(time.time()-t),flush=True)
