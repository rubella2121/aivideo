"""Lay the forward loops against the skull, keeping roots and shape attributes intact."""
from pathlib import Path
import bpy, numpy as np
p=Path(__file__).resolve().parent
bpy.context.preferences.filepaths.save_version=0
s=bpy.context.scene;s.frame_set(1)
for ob in s.objects:
 if ob.type!='CURVES' or not ob.name.startswith(('17   /','01   /','02   /')):continue
 d=ob.data
 ary=d.attributes['position'].data
 pts=np.empty(3*len(ary),np.float32);ary.foreach_get('vector',pts)
 pts=pts.reshape(-1,3)
 x,y,z=pts.T
 # Lay the thin overhanging crown locks down and back. Falloff to zero at the roots.
 if ob.name.startswith('17'):
  t=np.arange(len(x))%39
  assert len(x)%39==0
  weight=np.sin(np.minimum(1,t/11.0)*np.pi)**1.25
  hold=np.clip((z-.736)/.358,0.,1.)*weight
  z-=hold*(.248+.026*np.sin(x*16))
  y+=hold*(.299+.038*np.sin(x*18))
  x+=hold*(.121+.014*np.cos(x*23))
 else:
  # Round off the tips of the upper, parted mass.
  hold=np.exp(-((x-.391)/.341)**4)*np.exp(-((y-.029)/.467)**4)*np.clip((z-.818)/.291,0,1)
  z-=.087*hold;y+=.077*hold
 ary.foreach_set('vector',pts.ravel())
 d.update_tag()
 print('COMBED',ob.name,flush=True)
s.frame_set(1);bpy.context.view_layer.update()
bpy.ops.wm.save_as_mainfile(filepath=str(p/'work'/'combed.blend'),compress=True)
