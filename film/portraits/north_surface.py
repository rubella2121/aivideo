"""Inspection renders from the actual facial mesh. Preserve quad edges on the wire pass."""
import bpy,sys,os
from pathlib import Path
base=Path(__file__).resolve().parent
s=bpy.context.scene
body=next(ob for ob in s.objects if 'Facial sculpt' in ob.name)
s.frame_set(49)
for o in s.objects:
 if o.type not in ('LIGHT','CAMERA','EMPTY') and o is not body and 'rain-grey eye' not in o.name:
  o.hide_render=True
def clay(name,color,rough):
 m=bpy.data.materials.new(name);m.use_nodes=True
 b=m.node_tree.nodes.get('Principled BSDF');b.inputs['Base Color'].default_value=(*color,1.);b.inputs['Roughness'].default_value=rough
 return m
baseClay=clay('Neutral cast',(.302,.288,.268),.695)
for o in [body]+[o for o in s.objects if 'rain-grey eye' in o.name]:
 o.data.materials.clear();o.data.materials.append(baseClay)
def display(frame,tag,width=472):
 s.frame_set(frame);s.render.resolution_percentage=100;s.render.resolution_x=width;s.render.resolution_y=int(width*1.25)
 s.cycles.samples=6;s.cycles.max_bounces=2;s.cycles.adaptive_threshold=.071
 s.view_layers[0].cycles.denoising_store_passes=True
 s.view_layers[0].use_pass_normal=True;s.view_layers[0].use_pass_diffuse_color=True
 s.render.image_settings.file_format='OPEN_EXR_MULTILAYER';s.render.image_settings.color_depth='16';s.render.image_settings.exr_codec='ZIP'
 s.render.filepath=str(base/'work'/(tag+'.exr'))
 bpy.ops.render.render(write_still=True)
 s.render.image_settings.file_format='PNG';s.render.image_settings.color_depth='8';s.render.image_settings.color_mode='RGB'
 bpy.data.images['Render Result'].save_render(str(base/'work'/(tag+'.png')),scene=s)
s.camera.data.lens=95
s.camera.location.z+=.22
display(49,'clay')
# Show original pre-finishing quads in wire without a triangulation shader.
wire=clay('Exposed edge',(.011,.019,.023),.74)
body.data.materials.append(wire)
body.modifiers.clear()
lines=body.modifiers.new('Quad edges','WIREFRAME');lines.use_replace=False;lines.thickness=.000925;lines.offset=1;lines.material_offset=1;lines.use_even_offset=False
display(169,'wire',560)
