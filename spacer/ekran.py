# Próbny render: ekran wysuwany z sufitu w sypialni, wieczorem. Użycie: ekran.py <wyjście.png> <szer> <wys> <próbki>
import os,sys,time; HERE=os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE+'/..'); exec(open('lib.py').read())
def V(x,y,z): return (x/100,-y/100,z/100)
bpy.ops.wm.open_mainfile(filepath=HERE+'/dom_ek.blend'); w=bpy.context.scene.world.node_tree
for n in w.nodes:
    if n.type=='BACKGROUND': n.inputs[1].default_value=.12
    if n.type=='VALTORGB':
        for e,c in zip(n.color_ramp.elements,((.05,.06,.07),(.05,.06,.06),(.45,.42,.55),(.22,.32,.65))): e.color=(*c,1)
A=[float(q) for q in os.environ.get('KAM','300,55,150,128,404,154,14.5').split(',')]
a,b=V(*A[:3]),V(*A[3:6]); c=bpy.data.cameras.new('c'); c.lens=A[6]; c.clip_start=.02; o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); o.location=a; o.rotation_euler=(Vector(b)-Vector(a)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.camera=o
t=time.time(); render(os.path.abspath(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),float(os.environ.get('EKSP','1.2'))); print('czas',round(time.time()-t),flush=True)
