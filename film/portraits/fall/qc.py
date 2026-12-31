import bpy
import numpy as np
from pathlib import Path
s=bpy.context.scene
assert s.frame_start==1 and s.frame_end==240 and s.render.fps==24
assert len(s.timeline_markers)==4
assert s.render.resolution_x==1080 and s.render.resolution_y==1920
seq=s.sequence_editor.sequences[0]
assert seq.sound.packed_file and seq.sound.packed_file.size>1900000
assert seq.frame_final_duration==240
for i in bpy.data.images:
 if i.source=='FILE' and i.users>0:assert i.packed_file
tmp=Path('/dev/shm/prayer')
m=np.fromfile(tmp/'transforms.bin','f').reshape(240,25,4,4)
v=np.fromfile(tmp/'channels.bin','f').reshape(240,-1)
c=np.fromfile(tmp/'cameras.bin','f').reshape(240,-1)
geo=next(o for o in s.objects if 'Facial sculpt' in o.name)
jaw=geo.data.shape_keys.key_blocks['Speech  /  jaw opening']
for t in (0,14,47,48,81,110,111,124,135,155,159,173,174,200,215,239):
 s.frame_set(1+t);bpy.context.view_layer.update()
 print(t,s.camera.name,round(jaw.value,4),flush=True)
 assert np.allclose(np.array(s.camera.matrix_world),c[t,:16].reshape(4,4),atol=.0002)
 assert abs(jaw.value-v[t,0])<.0001
 for i,n in [(10,'Hammer'),(11,'Hand'),(2,'Head'),(6,'Foot R'),(20,'Index')]:
  a=next(o for o in s.objects if o.name.startswith(n+'  |  Action'))
  assert np.allclose(np.array(a.matrix_world),m[t,i],atol=.0002)
print('OK',len(s.objects),seq.sound.packed_file.size)
