"""Join Cycles render regions before denoising. Keep original RGB and guide samples outside the region."""
from pathlib import Path
import sys
sys.path.insert(0,'work/tools')
import numpy as np,OpenEXR,subprocess
from shutil import copyfile
i=sys.argv[1]
d=Path('work')
name='v'+i;patch='tile'+i
full=OpenEXR.File(str(d/(name+'.exr'))).channels()
tile=OpenEXR.File(str(d/(patch+'.exr'))).channels()
def layers(ch):
 n=np.stack([ch['ViewLayer.Denoising Normal.'+c].pixels for c in 'XYZ'],axis=2)
 return ch['ViewLayer.Denoising Albedo'].pixels,n
old=layers(full);new=layers(tile)
r,c=new[0].shape[:2]
H,W=old[0].shape[:2]
assert c==W and 0<r<H
print('CYCLES BAND',name,r,c,flush=True)
for k,a,b in zip(['a','n'],old,new):
 arr=a.copy()
 arr[:r]=b
 with open(d/('joint-'+k+'.pfm'),'wb') as f:
  f.write(('PF\n%d %d\n-1.0\n'%(W,H)).encode())
  f.write(np.clip(arr[::-1,:,:3],-1 if k=='n' else 0,1).astype('<f4').tobytes())
subprocess.run(['magick',str(d/(name+'.png')),str(d/(patch+'.png')),'-gravity','NorthWest','-composite','work/joint.png'],check=True)
