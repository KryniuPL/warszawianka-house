# Liczy światło do spaceru 3D. Użycie: bake.py <p|b> <piętro> <LM|VC> <rozmiar> <próbki>
import os,sys; HERE=os.path.dirname(os.path.abspath(__file__)); UK=sys.argv.pop(1); OUT=HERE+'/../wynik/spacer/'; os.makedirs(OUT,exist_ok=True)
import bpy,sys,time,numpy as np
k,g,roz,sp=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); t0=time.time()
bpy.ops.wm.open_mainfile(filepath=f'{HERE}/lacz_{UK}.blend'); s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles; c.device='GPU' if os.environ.get('URZ')=='METAL' else 'CPU'; c.samples=sp; c.use_adaptive_sampling=False; c.max_bounces=7; c.diffuse_bounces=6; c.glossy_bounces=0; c.transmission_bounces=0; c.sample_clamp_indirect=4; c.caustics_reflective=c.caustics_refractive=False
if c.device=='GPU':
    q=bpy.context.preferences.addons['cycles'].preferences; q.compute_device_type='METAL'; q.get_devices()
    for d in q.devices: d.use=d.type=='METAL'
    print('karta',[d.name for d in q.devices if d.use],flush=True)
KOL={'orzech':(.045,.024,.015),'podloga':(.10,.052,.029),'dab':(.50,.36,.23),'marmur':(.62,.54,.48),'plytki':(.6,.53,.44),'jasna':(.44,.32,.21),'tynkb':(.62,.53,.43),'mosiadz':(.62,.40,.18),'lustro':(.7,.7,.7),'stal2':(.45,.44,.42)}
for m in bpy.data.materials:
    if not m.node_tree: continue
    b=m.node_tree.nodes.get('Principled BSDF')
    if b is None or m.name in('led','abazur','zarowka','ogien') or m.name[:3]=='ekr' and m.name[3:4].isdigit(): continue
    q=b.inputs['Base Color']; col=next((v for a,v in KOL.items() if m.name.startswith(a)),tuple(q.default_value)[:3])
    t=m.node_tree; t.nodes.clear(); o=t.nodes.new('ShaderNodeOutputMaterial'); d=t.nodes.new('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value=(*col,1); t.links.new(d.outputs[0],o.inputs[0])
for n in[q for q in('EX0','EX1') if q in bpy.data.objects]: bpy.data.objects[n].hide_render=True
# obraz z rzutnika jest w spacerze włączany osobno, więc nie może zostawić śladu w świetle ściany
import bmesh
for q in bpy.data.objects:
    if q.type!='MESH' or q.name[:2]!='EM': continue
    n_={i for i,m in enumerate(q.data.materials) if m.name[:3]=='ekr'}; B=bmesh.new(); B.from_mesh(q.data); F=[f for f in B.faces if f.material_index in n_]; bmesh.ops.delete(B,geom=F,context='FACES'); B.to_mesh(q.data); B.free(); print('usunięte z obrazu',q.name,len(F))
o=bpy.data.objects[g+k]; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; me=o.data
while me.uv_layers: me.uv_layers.remove(me.uv_layers[0])
b=s.render.bake; b.use_pass_direct=b.use_pass_indirect=True; b.use_pass_color=False
if g=='LM':
    me.uv_layers.new(name='lm'); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=1.1,island_margin=0,area_weight=0,correct_aspect=False,scale_to_bounds=False); bpy.ops.uv.average_islands_scale()
    bpy.ops.uv.pack_islands(rotate=True,margin_method='FRACTION',margin=2.2/roz,shape_method='AABB'); bpy.ops.object.mode_set(mode='OBJECT'); print('uv',round(time.time()-t0),flush=True)
    im=bpy.data.images.new('lm',roz,roz,alpha=True,float_buffer=True)
    for m in me.materials: n=m.node_tree.nodes.new('ShaderNodeTexImage'); n.image=im; m.node_tree.nodes.active=n
    uv=np.empty(len(me.loops)*2,np.float32); me.uv_layers['lm'].data.foreach_get('uv',uv); np.savez_compressed(f'{OUT}uv_{UK}_{g}{k}.npz',a=uv)
    A=uv.reshape(-1,2); pu=0
    for p in me.polygons: q=A[list(p.loop_indices)]; pu+=abs(np.dot(q[:,0],np.roll(q[:,1],1))-np.dot(q[:,1],np.roll(q[:,0],1)))/2
    print('zapełnienie',round(pu,3),flush=True)
    b.margin=0; b.use_clear=True; bpy.ops.object.bake(type='DIFFUSE'); a=np.empty(roz*roz*4,np.float32); im.pixels.foreach_get(a); a=np.nan_to_num(a.reshape(roz,roz,4)); al=a[...,3:]>.5; np.savez_compressed(f'{OUT}b_{UK}_{g}{k}.npz',a=np.concatenate([(np.sqrt(np.clip(a[...,:3],0,6)/6)*255+.5).astype(np.uint8),al.astype(np.uint8)],2)); print('średnie',a[...,:3][al[...,0]].mean())
else:
    ca=me.color_attributes.new('kol','FLOAT_COLOR','CORNER'); me.color_attributes.active_color=ca; b.target='VERTEX_COLORS'; bpy.ops.object.bake(type='DIFFUSE'); a=np.empty(len(me.loops)*4,np.float32); ca.data.foreach_get('color',a); np.savez_compressed(f'{OUT}b_{UK}_{g}{k}.npz',a=a.reshape(-1,4).astype(np.float16)); print('średnie',a.reshape(-1,4)[:,:3].mean())
print('gotowe',g,k,round(time.time()-t0),flush=True)
