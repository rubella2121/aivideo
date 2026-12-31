"""Bundle self-contained portrait scenes into a single, offline Blender project."""
import bpy,sys,math,os,json
from mathutils import Vector,Matrix
from pathlib import Path
base=Path(__file__).resolve().parent
out=base.parent.parent/'output'/'models'
people=['Thor','Soldier','Mara','Mechanic','First-Judge']
bpy.ops.wm.read_factory_settings(use_empty=True)
default=bpy.context.scene
bpy.context.preferences.filepaths.save_version=0
palette=[]
def parent(root,obj):
 # Parent is at identity. Keep local transforms, even before dependency graph evaluation.
 obj.parent=root
def setprop(obj,key,desc,lo,hi):
 obj[key]=0.0
 obj.id_properties_ui(key).update(min=lo,max=hi,soft_min=lo,soft_max=hi,default=0.,description=desc)
def driver(obj,k,controller,key,sign):
 f=obj.driver_add('rotation_euler',k)
 d=f.driver;d.type='AVERAGE'
 var=d.variables.new();var.name='amount';var.type='SINGLE_PROP'
 var.targets[0].id=controller;var.targets[0].data_path='["'+key+'"]'
 mod=f.modifiers.new(type='GENERATOR');mod.poly_order=1;mod.coefficients=[0,sign*math.pi/180]
for j,person in enumerate(people):
 with bpy.data.libraries.load(str(out/(person+'.blend')),link=False) as (src,dst):
  dst.scenes=list(src.scenes)
 sc=dst.scenes[0]
 sc.name=f'0{j+1}    {person.replace("-"," ")}'
 sc.use_fake_user=True
 bpy.context.window.scene=sc
 bpy.context.view_layer.update()
 ctrl=bpy.data.objects.new('0'+str(j+1)+'   '+person+'   |   Bust and gaze',None)
 sc.collection.objects.link(ctrl)
 ctrl.empty_display_size=1.08;ctrl.empty_display_type='PLAIN_AXES';ctrl.show_in_front=True
 ctrl['Guide']='Select a camera with frames 1, 25, 49 or 73. Angles below are in degrees.'
 setprop(ctrl,'Look left or right','Eye rotation in degrees',-11.,11.)
 setprop(ctrl,'Look up or down','Eye rotation in degrees',-7.,7.)
 cc={}
 for ob in list(sc.objects):
  if ob.type=='CAMERA':
   cc[ob.name.split(' ')[0]]=ob
   continue
  if ob.type=='LIGHT' or ob.name.startswith('Cyclorama') or ob is ctrl:continue
  if 'limbal ring' in ob.name:
   mi=Vector([min(v.co[k] for v in ob.data.vertices) for k in range(3)])
   ma=Vector([max(v.co[k] for v in ob.data.vertices) for k in range(3)])
   pivot=(mi+ma)*.5;ob.data.transform(Matrix.Translation(-pivot));ob.location=pivot
   ob.parent=ctrl
   driver(ob,2,ctrl,'Look left or right',1)
   driver(ob,0,ctrl,'Look up or down',-1)
  else:
   if not ob.parent:parent(ctrl,ob)
 sc.frame_start=1;sc.frame_end=96;sc.render.fps=24
 for slot,k in enumerate(['Hero','Front','Reverse','Profile']):
  c=cc[k]
  marker=sc.timeline_markers.new(k,frame=slot*24+1)
  marker.camera=c
 sc.camera=cc['Hero']
 sc.frame_set(1)
 sc.render.filepath='//'+person+'-portrait.png'
 sc.render.image_settings.file_format='PNG'
 sc.render.resolution_percentage=100
 sc.render.resolution_x=1200;sc.render.resolution_y=1500
 sc.cycles.samples=96;sc.cycles.use_denoising=False
 sc.cycles.use_adaptive_sampling=True;sc.cycles.adaptive_threshold=.045
 for ob in sc.objects:ob.select_set(False)
 ctrl.select_set(True)
 bpy.context.view_layer.objects.active=ctrl
 palette.append(sc)
 print('CAST',person,len(list(sc.objects)),len(cc),flush=True)
bpy.context.window.scene=palette[0]
bpy.data.scenes.remove(default)
for im in bpy.data.images:
 if im.source=='FILE':
  if not im.packed_file:im.pack()
  assert im.packed_file and im.packed_file.size>5000,(im.name,im.filepath)
  im.filepath='//textures/'+Path(im.filepath).name
for screen in bpy.data.screens:
 for area in screen.areas:
  if area.type=='VIEW_3D':
   s=area.spaces.active;s.region_3d.view_perspective='CAMERA';s.region_3d.view_camera_zoom=1.0
   s.region_3d.view_location=Vector((0,.5,-.34));s.region_3d.view_distance=6
   s.overlay.show_overlays=False
   s.shading.type='SOLID';s.shading.color_type='MATERIAL';s.shading.light='STUDIO';s.shading.show_cavity=True
   s.shading.cavity_type='WORLD';s.shading.curvature_ridge_factor=1.03
   s.shading.show_shadows=True
  if area.type=='PROPERTIES':area.spaces.active.context='OBJECT'
txt=bpy.data.texts.new('Read me • portrait studio')
txt.write('''THE LAST VERDICT     /     CHARACTER STUDIES

Choose a Scene from the top bar to switch busts.
Frame 1   Hero lighting
Frame 25   Front
Frame 49   Reverse angle
Frame 73   Profile

F12 renders the current camera. For faster tests lower the resolution percentage and the Cycles sample count. The finished PNGs use additional denoising. The viewport opens in Solid mode.

The numbered Bust and gaze empty in each scene moves the entire sculpt. Use its two Object Properties > Custom Properties controls to shift the eyes in degrees. Restore both values to zero to match the portrait.
Each portrait is an independent three-dimensional bust with no full body or dialogue animation. The characters have no armatures or mouth controls. No extensions or external scripts are needed.
''')
path=base/'work'/'assembled.blend'
bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=True)
print('BUILT',path,path.stat().st_size,flush=True)
