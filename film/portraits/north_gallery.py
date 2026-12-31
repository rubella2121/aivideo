"""Add the rendered inspection work and the original direction to Blender's Rendering workspace."""
import sys,os,bpy
from pathlib import Path
sys.path.insert(0,os.getcwd())
from north_deliver import get,views,frame,reference,root,work,out
def pack(f,title):
 t=bpy.data.images.load(str(f));t.name=title;t.use_fake_user=True;t.pack()
 assert t.packed_file and t.packed_file.size
 t.filepath='//proofs/'+title+'.png'
 return t
hero=None
for i,(k,short,title,note) in enumerate(views):
 image=pack(get(k),f'{i+1:02d}   {title}   •   {frame(k)}')
 if not i:hero=image
pack(reference,'16   Concept illustration')
ready=False
for screen in bpy.data.workspaces['Rendering'].screens:
 for a in screen.areas:
  if a.type=='IMAGE_EDITOR':
   a.spaces.active.image=hero;ready=True
assert ready and hero
guide=next(t for t in bpy.data.texts if t.name.startswith('Start here'))
guide.write('''
The Rendering workspace contains the finished images. Press Home over the image to fit. Use the image selector to switch between the numbered proofs. Image 03 is the earlier model and 16 is the original illustration. The other images are Cycles views and inspection passes from this study.

Based on a MakeHuman CC0 mesh. Face textures use CC0 resources by jartur69 and Mindfront. See Thor.md for full credits.
''')
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(work/'full.blend'),compress=True)
print('Packed proofs and reference',flush=True)
