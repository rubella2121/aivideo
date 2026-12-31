def matindex(m):
 w=m.name
 for k,v in [('Blued',4),('Steel',5),('Storm wool',6),('Umber',7),('Penannular',8),('Harness',9),('Cilia',10),('Tear',11),('Sclera',2),('Iris',2),('Pupil',2),('Ring',12),('Ring',12),('Rainwater',13),('Smoked',12),('Gauntlet',14),('Basalt',15),('Ivory',16),('Mouth',17),('Inset',18),('Greased',9),('Twisted',6),('01   /',1)]:
  if k in w:return v
 return 4
def attr(ar,name,n,t=np.float32):
 d=np.empty(len(ar)*n,t);ar.foreach_get(name,d);return d.reshape(-1,n)
def write():
 # Local geometry is exported independently of every keyframed parent.
 g=bpy.context.evaluated_depsgraph_get()
 file=open(tmp/'north.geom','wb')
 def header(*vals):file.write(struct.pack('<'+len(vals)*'i',*vals))
 seen={}
 for ob in s.objects:
  if ob==pond or ob.type not in ['MESH','CURVE','CURVES'] or ob.name not in groups or ob.hide_render:continue
  group=groups[ob.name]
  def wr(a):file.write(np.ascontiguousarray(a).tobytes())
  if ob.type=='CURVES':
   d=ob.data
   xyz=attr(d.attributes['position'].data,'vector',3)
   r=attr(d.attributes['radius'].data,'value',1)
   gale=d.attributes.get('Gale')
   off=attr(gale.data,'vector',3) if gale else np.zeros_like(xyz)
   hkind=int(ob.name[:2])
   lens=np.array([len(c.points) for c in d.curves],dtype=np.int32)
   header(2,group,hkind,len(lens),len(xyz));wr(lens);wr(np.hstack([xyz,off,r]))
   continue
  if ob==face:d=ob.data
  elif 'rain-grey eye' in ob.name:d=ob.data
  else:
   e=ob.evaluated_get(g)
   d=e.to_mesh()
  if d is None or not len(d.polygons):continue
  d.calc_loop_triangles()
  pts=raw_pos(d.vertices)
  nm=attr(d.vertices,'normal',3)
  index=attr(d.loop_triangles,'vertices',3,np.int32)
  mi=attr(d.loop_triangles,'material_index',1,np.int32).flatten()
  mats=np.array([matindex(ma) for ma in d.materials],np.int32)
  if not len(mats):mats=np.array([4],np.int32)
  mi=mats[np.minimum(mi,len(mats)-1)]
  offmat=np.array(ob.matrix_basis,dtype=np.float32)
  if 'rain-grey eye' in ob.name:
   group=3 if ob.location[0]>0 else 4
   offmat[:3,:3]=np.eye(3)
  pts=pts@offmat[:3,:3].T+offmat[:3,3]
  nm=nm@np.linalg.inv(offmat[:3,:3])
  nm/=np.maximum(.00001,np.linalg.norm(nm,axis=1))[:,None]
  fg=np.ones((len(pts),3),np.float32);uv=np.zeros((len(pts),2),np.float32)
  if ob==face or 'rain-grey eye' in ob.name:
   fg=attr(d.color_attributes['Circulation' if ob==face else 'Stroma'].data,'color',4)[:,:3].copy()
  if ob==face:
   idx=attr(d.loops,'vertex_index',1,np.int32).flatten()
   uv[idx]=attr(d.uv_layers.active.data,'uv',2)
   mi[:]=1
  if ob.name.startswith('Thunder cut'):mi[:]=19
  tag=1 if ob==face else 0
  if 'Brow •' in ob.name:tag=3
  if 'Lash' in ob.name:tag=4
  header(1,group,tag,len(pts),len(mi));wr(np.hstack([pts,nm,fg,uv]).astype(np.float32))
  wr(np.hstack([index,mi[:,None]]))
  if tag==1:
   for sh in (face.data.shape_keys.key_blocks[1],jaw,rounding,blink):
    wr((raw_pos(sh.data)-pts).astype(np.float32))
  if ob!=face and 'rain-grey eye' not in ob.name:e.to_mesh_clear()
  seen[group]=seen.get(group,0)+len(mi)
 header(0,0,0,0,0);file.close()
 print('GEOMETRY',seen,flush=True)
write()
# Add animated lights and rain to the native project. The compact release renderer has separate water and weather passes.
for o in list(s.objects):
 if o.type=='CAMERA' and o not in [m.camera for m in s.timeline_markers]:bpy.data.objects.remove(o,do_unlink=True)
for i,n in enumerate(['Sea lightning','Impact']):
 l=bpy.data.lights.new(n,'POINT');l.color=(.402,.756,1.);l.shadow_soft_size=1.14
 o=link(n,l,setg);o.parent=roots[10];o.location=(0,-1.1 if not i else .65,.88)
 for t in range(240):
  l.energy=16+flash(t)*422+sm(162,213,t)*119*(1-sm(216,221,t))
  l.keyframe_insert('energy',frame=t+1)
rain=setup_mat('Rain • soft streak',(.22,.33,.412),.31)
for j in range(5):
 d=bpy.data.curves.new('Rainfall','CURVE');d.dimensions='3D';d.bevel_depth=.0058
 o=link('Squall',d,setg);o.data.materials.append(rain)
 for i in range(710):
  x,y,z=rng.uniform(-13,13),rng.uniform(-8,13),rng.uniform(-22,12)
  q=d.splines.new('POLY');q.points.add(1)
  q.points[0].co=(x,y,z,1);q.points[1].co=(x+.118,y,z-.358,1)
 for t in range(241):
  u=((t+j*23)%26)/26
  o.location=(u*3.51,0,-10*u);o.keyframe_insert('location',frame=t+1)
if (base.parent/'work/fall/Soundtrack.wav').exists():
 seq=s.sequence_editor_create();strip=seq.sequences.new_sound('Final stereo',str(base.parent/'work/fall/Soundtrack.wav'),1,1);strip.sound.pack()
s.frame_set(130);bpy.context.view_layer.update()
for ob in s.objects:ob.select_set(False)
bpy.context.view_layer.objects.active=ctrl;ctrl.select_set(True)
for ar in bpy.context.screen.areas:
 if ar.type=='VIEW_3D':
  ar.spaces.active.region_3d.view_perspective='CAMERA';ar.spaces.active.overlay.show_overlays=False
txt=bpy.data.texts.new('Action • Read me')
txt.write("""I HEARD YOUR PRAYER   /   Ten seconds   /   24 fps
Start playback from frame 1. Cameras cut at frames 49, 112 and 175. The rig objects in collection 08 carry the animation. The line is driven by three facial shape keys and the previous studio controls.
The timeline is for editing. Use the MP4 for the finished grade, lightning, sea, reflection and particles. They use a separate renderer.
""")
bpy.ops.wm.save_as_mainfile(filepath=str(dst/'Prayer.blend'),compress=True)
