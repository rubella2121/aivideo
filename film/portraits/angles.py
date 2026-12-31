import bpy
from pathlib import Path
base=Path(__file__).resolve().parent
s=bpy.context.scene
assert 'Thor' in s.name,s.name
s.render.resolution_x=320;s.render.resolution_y=400;s.render.resolution_percentage=100
s.cycles.max_bounces=2;s.cycles.samples=6;s.cycles.sample_clamp_direct=8
s.view_layers[0].cycles.denoising_store_passes=True
s.view_layers[0].use_pass_normal=True;s.view_layers[0].use_pass_diffuse_color=True
for frame in [25,49,73]:
 s.frame_set(frame);tag='turn'+str(frame)
 print('ANGLE',frame,s.camera.name,flush=True)
 s.render.image_settings.file_format='OPEN_EXR_MULTILAYER';s.render.image_settings.color_depth='16';s.render.image_settings.exr_codec='ZIP'
 s.render.filepath=str(base/'work'/(tag+'.exr'))
 bpy.ops.render.render(write_still=True)
 s.render.image_settings.file_format='PNG';s.render.image_settings.color_depth='8';s.render.image_settings.color_mode='RGB'
 bpy.data.images['Render Result'].save_render(str(base/'work'/(tag+'.png')),scene=s)
