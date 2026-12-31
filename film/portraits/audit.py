import bpy,json,math,sys
from pathlib import Path
p=Path(__file__).resolve().parent
expect='Thor Soldier Mara Mechanic First-Judge'.split()
out=p.parent.parent/'output'/'models'
originals={}
def landmarks(s):
 # Compare world-space mesh and hair placement before and after bundling.
 import re
 bpy.context.view_layer.update()
 positions=[]
 for o in s.objects:
  if o.type=='EMPTY':continue
  name=re.sub(r'\.\d+$','',o.name)
  if o.type=='MESH':
   points=[o.matrix_world @ o.data.vertices[idx].co for idx in [0,len(o.data.vertices)//2,-1]]
   coords=tuple(round(v,4) for p in points for v in p)
  else:
   coords=tuple(round(v,4) for row in o.matrix_world for v in row)
  positions.append((name,coords))
 return sorted(positions)
if 'individuals' in sys.argv:
 for name in expect:
  bpy.ops.wm.open_mainfile(filepath=str(out/(name+'.blend')),load_ui=False,use_scripts=False)
  s=bpy.context.scene
  assert s.camera and len([o for o in s.objects if o.type=='CAMERA'])==4
  assert all(i.packed_file for i in bpy.data.images if i.source=='FILE')
  originals[name]=landmarks(s)
  print('INDIVIDUAL',name,len(s.objects),flush=True)
is_final='gallery' in sys.argv
project='studio.blend' if is_final else 'assembled.blend'
bpy.ops.wm.open_mainfile(filepath=str(p/'work'/project),load_ui=is_final,use_scripts=False)
if is_final:
 assert any(a.spaces.active.image is not None and a.spaces.active.image.name.startswith('00') for screen in bpy.data.workspaces['Rendering'].screens for a in screen.areas if a.type=='IMAGE_EDITOR')
 assert len([im for im in bpy.data.images if im.filepath.startswith('//references/')])==7
 assert 'Thor' in bpy.context.scene.name
 print('Offline gallery and start scene verified',flush=True)
assert len(bpy.data.scenes)==5
rows={}
for nm,s in zip(expect,sorted(bpy.data.scenes,key=lambda s:s.name)):
 bpy.context.window.scene=s
 assert nm.replace('-',' ') in s.name
 objs=list(s.objects)
 gid=next(o for o in objs if 'Bust and gaze' in o.name)
 eyes=[o for o in objs if 'limbal ring' in o.name]
 assert len(eyes)==2
 bpy.context.view_layer.update()
 for x,y in [(0,0),(7,4),(-3,-2),(0,0)]:
  gid['Look left or right']=float(x);gid['Look up or down']=float(y)
  gid.update_tag()
  bpy.context.view_layer.update()
  s.frame_set(1)
  for eye in eyes:
   assert abs(eye.rotation_euler.z-math.radians(x))<1e-4,(s.name,x,eye.rotation_euler[:])
   assert abs(eye.rotation_euler.x-math.radians(-y))<1e-4,(s.name,y,eye.rotation_euler[:])
 for slot,cam in enumerate(['Hero','Front','Reverse','Profile']):
  s.frame_set(1+slot*24)
  assert s.camera.name.startswith(cam),(s.name,s.frame_current,s.camera.name)
 s.frame_set(1)
 if nm in originals:
  current=landmarks(s)
  errors=[(a,b) for a,b in zip(current,originals[nm]) if a[0]!=b[0] or max(abs(u-v) for u,v in zip(a[1],b[1]))>.0002]
  assert len(current)==len(originals[nm]) and not errors,(nm,len(errors),errors[:2])
  print("PLACEMENT",nm,len(current),flush=True)
 rows[nm]=dict(objects=len(objs),faces=sum(len(o.data.polygons) for o in objs if o.type=='MESH'),strands=sum(len(o.data.curves) for o in objs if o.type=='CURVES'),cameras=sum(o.type=='CAMERA' for o in objs))
 print(nm,rows[nm],flush=True)
for im in bpy.data.images:
 if im.source=='FILE':
  assert im.packed_file and im.packed_file.size>5000
  print('PACKED',im.name,im.packed_file.size,flush=True)
(p/'work'/'validated.json').write_text(json.dumps(rows,indent=2))
print('All portraits and camera changes verified',flush=True)
