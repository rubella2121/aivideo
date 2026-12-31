import bpy,sys,os,math
from pathlib import Path
s=bpy.context.scene
assert len(bpy.data.scenes)==1
assert s.frame_current==1
ctrl=next(o for o in s.objects if 'Portrait controls' in o.name)
face=next(o for o in s.objects if 'Facial sculpt' in o.name)
eyes=[o for o in s.objects if 'rain-grey eye' in o.name]
assert len(eyes)==2
stages=sorted(s.timeline_markers,key=lambda m:m.frame)
assert len(stages)==12 and len({m.camera for m in stages})==12
for j,m in enumerate(stages):
 s.frame_set(1+j*24)
 assert s.camera==m.camera
 assert bool(ctrl['Wind'])==(j==0)
 assert bool(bpy.data.objects['Rain front   /   sky'].hide_render)==(j!=0)
 assert bool(face.data.shape_keys.key_blocks[1].value)==(j!=1)
 for eye in eyes:
  assert abs(eye.rotation_euler[2]-math.radians(ctrl['Gaze horizontal']))<.0001
  assert abs(eye.rotation_euler[0]+math.radians(ctrl['Gaze vertical']))<.0001
 print('CAM',s.frame_current,s.camera.name,flush=True)
imgs=[i for i in bpy.data.images if i.source=='FILE']
assert all(q.packed_file and min(q.size)>1 for q in imgs)
assert len([q for q in imgs if q.filepath.startswith('//proofs/')])==16
assert len([q for q in imgs if q.filepath.startswith('//textures/')])==3
assert any(a.spaces.active.image and a.spaces.active.image.name.startswith('01') for screen in bpy.data.workspaces['Rendering'].screens for a in screen.areas if a.type=='IMAGE_EDITOR')
assert not [o for o in s.objects if o.type=='MESH' and not o.data.polygons]
bad=[o.name for o in s.objects if o.animation_data and any(not fc.driver.is_valid for fc in o.animation_data.drivers)]
assert not bad,bad
print('CHECKED',len(s.objects),'objects',len(face.data.vertices),'facial vertices',len(imgs),'packed maps and references',flush=True)
