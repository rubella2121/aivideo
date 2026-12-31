"""Render as many review cameras as requested, using only the packed file."""
import bpy,sys,os,math
from pathlib import Path
base=Path(__file__).resolve().parent
s=bpy.context.scene
control=next(ob for ob in s.objects if 'Portrait controls' in ob.name)
body=next(ob for ob in s.objects if 'Facial sculpt' in ob.name)
cr=next(ob for ob in s.objects if 'Copper • settled' in ob.name)
def check():
 assert len(bpy.data.scenes)==1
 assert len(s.timeline_markers)==12
 for im in bpy.data.images:
  if im.source=='FILE':
   print('PACKED',im.name,im.size[:],flush=True)
   assert im.packed_file and im.packed_file.size>500
 pts=[]
 for i in [1,25,49,169]:
  s.frame_set(i);bpy.context.view_layer.update()
  g=bpy.context.evaluated_depsgraph_get()
  windobj=cr.evaluated_get(g).data
  pts.append(windobj.curves[0].points[-1].position.copy())
  print('PRESET',i,s.camera.name,control['Wind'],control['Expression'],body.data.shape_keys.key_blocks[1].value,pts[-1][:],flush=True)
  assert bool(control['Wind'])==(i==1)
  assert bool(bpy.data.objects['Rain front   /   sky'].hide_render)==(i!=1)
  assert bool(body.data.shape_keys.key_blocks[1].value)==(i!=25)
 assert (pts[0]-pts[1]).length>.05
 print('VALIDATED',len(s.objects),len(body.data.vertices),sum(len(o.data.curves) for o in s.objects if o.type=='CURVES'),flush=True)
check()
s.render.use_persistent_data=True
s.cycles.max_bounces=3;s.cycles.adaptive_threshold=.064
s.view_layers[0].cycles.denoising_store_passes=True
s.view_layers[0].use_pass_normal=True;s.view_layers[0].use_pass_diffuse_color=True
s.render.resolution_percentage=100
def shoot(frame,width,samples,tag):
 s.frame_set(frame)
 print('CAMERA',frame,s.camera.name,tag,flush=True)
 if tag.startswith('tile'):
  # Only the crown moved. The overlap gives the denoiser extra neighbors.
  cut={1:.665,25:.567,49:.598,73:.598,97:.575,121:.575,145:.676,169:.687,217:.281}
  s.render.use_border=True
  s.render.use_crop_to_border=True
  s.render.border_min_x=0.;s.render.border_max_x=1.
  s.render.border_min_y=cut[frame];s.render.border_max_y=1.
 s.render.resolution_x=width;s.render.resolution_y=int(width*1.25);s.cycles.samples=samples
 s.render.image_settings.file_format='OPEN_EXR_MULTILAYER';s.render.image_settings.color_depth='16';s.render.image_settings.exr_codec='ZIP'
 s.render.filepath=str(base/'work'/(tag+'.exr'))
 bpy.ops.render.render(write_still=True)
 s.render.image_settings.file_format='PNG';s.render.image_settings.color_depth='8';s.render.image_settings.color_mode='RGB'
 bpy.data.images['Render Result'].save_render(str(base/'work'/(tag+'.png')),scene=s)
 print('DONE',tag,flush=True)
for task in sys.argv[sys.argv.index('--')+1:]:
 frame,W,samples,tag=task.split(',')
 shoot(int(frame),int(W),int(samples),tag)
