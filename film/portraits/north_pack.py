# Native scene presets and review views. F12 still works without any scripts.
sc.name='THOR   /   Storm coast'
sc.render.fps=24
sc.frame_start=1;sc.frame_end=288
frontCam.data.lens=82.
checks=[
 ('Storm',heroCam),('Front',frontCam),
 ('Near quarter',cam('05  •  Near quarter',-39,-.046,(0,-.371,-.644),3.62)),
 ('Far quarter',cam('06  •  Far quarter',39,-.046,(0,-.371,-.644),3.62)),
 ('Profile A',cam('07  •  West profile',-90,-.019,(0,-.507,-.673),4.063)),
 ('Profile B',cam('08  •  East profile',90,-.019,(0,-.507,-.673),4.063)),
 ('Rear',cam('09  •  Rear',180,.078,(0,-.824,-1.175),4.827)),
 ('Expression',closeCam),
 ('Braid',cam('10  •  Interlace',-16,-.089,(.109,.757,-2.446),3.138)),
 ('Hairline',cam('11  •  Hairline',-30,.205,(-.09,-.02,.392),2.066)),
 ('Iron',cam('12  •  Lamellar',21,.083,(.995,.622,-3.083),2.906)),
 ('Studio',test)]
for j,(label,cc) in enumerate(checks):
 frame=1+24*j;mark=sc.timeline_markers.new(label,frame=frame);mark.camera=cc
 tight=j==7
 for name,value in [('Storm',j==0),('Wind',j==0),('Rain',.77 if j==0 else 0),('Gaze horizontal',-9.5 if j==0 else 6.8 if j in (1,6) else 0),('Gaze vertical',-2.4 if j==0 else -.74),('Expression',0 if j==1 else 1)]:
  if j in (0,1,2,6,7):
   ctl[name]=float(value);ctl.keyframe_insert(data_path='["'+name+'"]',frame=frame,group='Cast presets')
for fc in ctl.animation_data.action.fcurves:
 for key in fc.keyframe_points:key.interpolation='CONSTANT'
sc.frame_set(1);bpy.context.view_layer.update()
sc.camera=heroCam;sc.render.filepath='//Thor.png';sc.render.resolution_x=1200;sc.render.resolution_y=1500;sc.render.resolution_percentage=100;sc.cycles.samples=96;sc.cycles.adaptive_threshold=.045
sc.render.image_settings.file_format='PNG'
bpy.context.preferences.filepaths.save_version=0
for ob in sc.objects:ob.select_set(False)
ctl.select_set(True);bpy.context.view_layer.objects.active=ctl
for scr in bpy.data.screens:
 for a in scr.areas:
  if a.type=='PROPERTIES':a.spaces.active.context='OBJECT'
  if a.type=='VIEW_3D':
   view=a.spaces.active;view.region_3d.view_perspective='CAMERA';view.overlay.show_overlays=False
   view.region_3d.view_distance=8;view.region_3d.view_location=V((0,-.2,-1.07));view.region_3d.view_camera_zoom=1.8
   view.shading.type='SOLID';view.shading.color_type='MATERIAL';view.shading.light='STUDIO'
   view.shading.show_shadows=True;view.shading.show_cavity=True;view.shading.cavity_type='WORLD'
for im in bpy.data.images:
 if im.source=='FILE' and im.users>0:
  if not im.packed_file:im.pack()
  assert im.packed_file and im.packed_file.size
  im.filepath='//textures/'+Path(im.filepath).name
  print('MAP',im.name,im.size[:],flush=True)
guide=bpy.data.texts.new('Start here • storm study')
guide.write('THE LAST VERDICT    /    THOR\n\nChoose a still setup by typing its frame number.\n\n')
for j,(label,cc) in enumerate(checks):guide.write(f'{1+j*24:3}    {label}\n')
guide.write('''
Select 00 THOR in the Outliner and open Object Properties > Custom Properties. The gaze dials use degrees. The expression dial blends from rest to the lowered brow. Wind deforms actual strand positions. Rain alters skin and material roughness. Storm switches on the weather set. Frame presets reset the dials. To keep a variation, key the controls or clear the controller's action in a copy.

The hair, mantle, costume and detail collections can be hidden independently. F12 renders the active camera in Cycles. Lower the resolution percentage and sample count for tests.

This is an upper torso sculpt. The camera markers are for inspection. It has no armature, speech rig or physical hair simulation.
''')
print('SAVE',len(sc.objects),sum(len(o.data.curves) for o in sc.objects if o.type=='CURVES'),flush=True)
bpy.ops.wm.save_as_mainfile(filepath=str(base/'work'/'north.blend'),compress=True)
