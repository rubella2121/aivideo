"""Pack the approved reference renders for offline inspection of the studio file."""
import bpy
from pathlib import Path
base=Path(__file__).resolve().parent
out=base.parent.parent/'output'/'models'
bpy.context.preferences.filepaths.save_version=0
source=base/'work'/'assembled.blend'
bpy.ops.wm.open_mainfile(filepath=str(source),load_ui=True,use_scripts=False)
# Solid shading cannot show the procedural eye shader. Match its two rings
# with viewport swatches while preserving the same Cycles nodes on each face.
for j,scene in enumerate(sorted(bpy.data.scenes,key=lambda s:s.name)):
 for ob in scene.objects:
  if 'limbal ring' not in ob.name:continue
  mat=ob.data.materials[0]
  mat.diffuse_color=(.487,.385,.32,1)
  iris=mat.copy()
  iris.name=ob.name+' | iris'
  iris.diffuse_color=[(.074,.19,.21,1),(.081,.031,.018,1),(.033,.082,.072,1),(.068,.02,.012,1),(.91,.31,.046,1)][j]
  pupil=mat.copy()
  pupil.name=ob.name+' | pupil'
  pupil.diffuse_color=(.004,.003,.002,1)
  ob.data.materials.append(iris)
  ob.data.materials.append(pupil)
  for face in ob.data.polygons:
   ring=face.index//96
   face.material_index=2 if ring<9 else 1 if ring<24 else 0
 for ob in scene.objects:
  if 'portrait topology' in ob.name and j<4:
   ob.data.materials[0].diffuse_color=[(.463,.242,.156,1),(.394,.193,.115,1),(.246,.098,.058,1),(.587,.326,.219,1)][j]
def pack(filename,label):
 img=bpy.data.images.load(str(filename))
 img.name=label
 img.use_fake_user=True
 img.pack()
 assert img.packed_file and img.packed_file.size>5000
 img.filepath='//references/'+filename.name
 return img
sheet=pack(base/'work'/'board.jpg','00 • Cast overview')
for j,k in enumerate(['Thor','Soldier','Mara','Mechanic','First-Judge'],1):
 pack(out/(k+'.png'),f'0{j} • '+k.replace('-',' ')+' • Cycles portrait')
pack(out/'Thor-angles.jpg','06 • Thor • Camera angles')
ready=False
for screen in bpy.data.workspaces['Rendering'].screens:
 for area in screen.areas:
  if area.type=='IMAGE_EDITOR':
   space=area.spaces.active
   space.image=sheet
   ready=True
assert ready
txt=next(t for t in bpy.data.texts if t.name.startswith('Read me'))
txt.write('''
The Rendering workspace contains a packed contact sheet. Hover over it and use Home to fit. In the image selector, pick a numbered portrait or Thor's angle sheet. These are ready to view without rendering.
''')
assert 'Thor' in bpy.context.scene.name
bpy.ops.wm.save_as_mainfile(filepath=str(base/'work'/'studio.blend'),compress=True)
print('Studio gallery packed',flush=True)
