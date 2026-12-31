from pathlib import Path
import sys
sys.path.insert(0,'work/tools')
import numpy as np,OpenEXR
# Transport Blender's render guidance passes to the standalone CPU OIDN renderer.
p='work/'+sys.argv[1]
f=OpenEXR.File(p+'.exr').channels()
def write_pass(file,arr):
 h,w=arr.shape[:2]
 with open(file,'wb') as out:
  out.write(('PF\n%d %d\n-1.0\n'%(w,h)).encode())
  arr[::-1,:,:3].astype('<f4').tofile(out)
n=np.stack([f['ViewLayer.Denoising Normal.'+i].pixels for i in 'XYZ'],axis=2)
a=f['ViewLayer.Denoising Albedo'].pixels
write_pass(p+'-a.pfm',np.clip(a,0,1))
write_pass(p+'-n.pfm',np.clip(n,-1,1))
