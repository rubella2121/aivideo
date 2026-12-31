"""Package the actual Cycles stills for portable comparison without a local server."""
import base64,json,shutil,zipfile,subprocess
from pathlib import Path
root=Path(__file__).resolve().parent
out=root.parent.parent/'output'/'thor'
work=root/'work'
reference=next((root.parent.parent/'generated_images').glob('exec-585d4543-*.png'))
views=[
 ('v0','Storm','The storm coast','Rain, wind and a low camera show the silhouette of the braid and the edge of the mantle.'),
 ('v11','Studio','Studio portrait','The same face in dry studio light. The hair hangs under its own weight in this preset.'),
 ('old','Original','The earlier sculpt','The previous Blender portrait, kept for comparison. The original file is untouched.'),
 ('v1','Front','At rest','The expression control is at zero. Compare the inner brow and the eyelids with the close-up.'),
 ('v2','Quarter A','Left camera','The ears, cheekbones and sideburns are visible above the overlapping growth along the jaw.'),
 ('v3','Quarter B','Right camera','The opposite view shows the transition between the hair, the ear and the jaw.'),
 ('v4','Profile A','Left profile','The brow ridge, nasal bridge and projection of the beard are clearest in profile.'),
 ('v5','Profile B','Right profile','Inspect the temple, ear and neck from the opposite side.'),
 ('v6','Rear','Crown and nape','The center whorl connects the long locks at the back of the head.'),
 ('v7','Face','The gaze','The brows draw inward. The skin uses a separate relief map for the smaller creases.'),
 ('v8','Beard','Three woven sections','Loose growth at the chin gathers into three sections. An iron band holds the narrowing ends.'),
 ('v9','Hairline','The hairline','The receding line and the finer temple hairs are separate from the long locks.'),
 ('v10','Iron','Hammered plates','Rows of iron plates sit beneath a worn strap, an open bronze clasp and a dark fur mantle.'),
 ('clay','Clay','Facial planes','The sculpt with one plain material and the groom hidden. The head terminates inside the costume.'),
 ('wire','Topology','Facial edge flow','A wireframe over the editable facial quads, before the final subdivision modifier.')]
def get(k):
 if k=='old':return out.parent/'models'/'Thor.png'
 return work/(k+'-den.png')
def frame(k):
 return ('Frame '+str(1+24*int(k[1:])).zfill(3)) if k.startswith('v') else 'Original study' if k=='old' else 'Inspection pass'
def web():
 data=[]
 for k,name,title,description in views:
  d=get(k)
  image='data:image/png;base64,'+base64.b64encode(d.read_bytes()).decode()
  data.append(dict(src=image,name=name,title=title,frame=frame(k),note=description))
 html=(root/'north_review.html').read_text().replace('DATA_HERE',json.dumps(data,ensure_ascii=False))
 html=html.replace('ART_HERE',json.dumps('data:image/png;base64,'+base64.b64encode(reference.read_bytes()).decode()))
 (out/'Thor-Review.html').write_text(html)
 (work/'check.cjs').write_text(html.split('<script>')[1].split('</script>')[0])
 subprocess.run(['node','--check',str(work/'check.cjs')],check=True)
def archive():
 for k,dest in [('v0','Thor-Storm.png'),('v11','Thor-Studio.png'),('v7','Thor-Detail.png')]:
  shutil.copyfile(get(k),out/dest)
 shutil.copyfile(root/'Thor.md',out/'Thor.md')
 target=work/'Thor-Study-02.zip'
 with zipfile.ZipFile(target,'w',compression=zipfile.ZIP_STORED) as z:
  for name in ['Thor-Study-02.blend','Thor.md','Thor-Review.html','Thor-Views.jpg','Thor-Craft.jpg']:
   z.write(out/name,name)
  for k,name,title,desc in views:
   z.write(get(k),'Renders/'+frame(k)+' - '+name+'.png')
 with zipfile.ZipFile(target) as z:
  assert not z.testzip()
  assert len(z.namelist())==20
  print('Archive verified',target.stat().st_size,flush=True)
 target.replace(out/target.name)
if __name__=='__main__':
 web();archive()
