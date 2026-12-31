import bpy,os,sys,numpy as np
s=bpy.context.scene;s.frame_set(1)
for o in s.objects:
 if o.type in ('CAMERA','LIGHT','EMPTY'):continue
 if '.0' not in o.name:print(o.name,o.users_collection[0].name,o.type, [x.name for x in o.data.materials],len(o.data.vertices) if o.type=='MESH' else len(o.data.curves) if o.type=='CURVES' else len(o.data.splines))
f=next(o for o in s.objects if 'Facial sculpt' in o.name)
p=np.array([v.co[:] for v in f.data.vertices]);np.save('/dev/shm/prayer/face.npy',p);np.save('/dev/shm/prayer/facequads.npy',np.array([v.vertices[:] for v in f.data.polygons]))
