# Bake only UV islands used on the final portrait into a packed model texture.
import bpy,sys,numpy as np
from pathlib import Path
d=Path(__file__).resolve().parent
sys.path.insert(0,str(d))
import shapes
a=shapes.polys
v=shapes.make(0)
p=a[np.all(v[a[:,:,0],2]>-3.1,axis=1)]
files=sys.argv[sys.argv.index('--')+1:]
for name in files:
 pic=bpy.data.images.load(str(d/'src'/(name+'.png')))
 pic.colorspace_settings.name='Non-Color'
 w,h=pic.size[:]
 mask=np.zeros((h,w),np.float32)
 for q in shapes.uv[p[:,:,1]]:
  x,y=np.floor(q.min(0)*[w,h]).astype(int)
  X,Y=np.ceil(q.max(0)*[w,h]).astype(int)
  mask[max(y-12,0):Y+12,max(x-12,0):X+12]=1.
 arr=np.empty(w*h*4,dtype=np.float32);pic.pixels.foreach_get(arr)
 arr=arr.reshape(h,w,4);arr[:,:,:3]*=mask[:,:,None];arr[:,:,3]=1
 pic.pixels.foreach_set(arr.flatten());pic.filepath_raw=str(d/'src'/(name+'Face.png'));pic.file_format='PNG';pic.save()
 print(name,w,h,mask.mean())
 bpy.data.images.remove(pic)
