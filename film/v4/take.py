import sys
from body import *
from pathlib import Path
import subprocess
def render(name,fn,a,b,shutter=0):
 import time
 t=time.time()
 out='v4/'+name+'.mp4'
 proc=subprocess.Popen(['ffmpeg','-loglevel','error','-nostdin','-y','-f','rawvideo','-pixel_format','bgr24','-video_size',f'{W}x{H}','-framerate','24','-i','-','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-threads','2','-preset','ultrafast','-crf','11','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
 for n in range(a,b):
  f=n-a;dt=b-a
  if shutter>0:
   x=fn(max(0,(f-shutter*.5)/dt));y=fn((f+shutter*.5)/dt)
   im=cv.addWeighted(x,.5,y,.5,0)
  else:im=fn(f/dt)
  if f%(max(1,dt//5))==0:print(name,n,round(time.time()-t,2),flush=True)
  proc.stdin.write(im)
 proc.stdin.close();assert proc.wait()==0
 print('saved',name,round(time.time()-t,2),flush=True)
 Path('v4/'+name+'.range').write_text(f'{a} {b}')
if __name__=='__main__':
 for name in sys.argv[1:]:
  if name=='fall':
   from fall import fall
   render(name,fall,0,34,.24)
  elif name=='walk':
   from factory import walk
   render(name,walk,134,167)
  elif name=='hall':
   from factory import hall
   render(name,hall,636,692)
  elif name=='awaken':
   from souls import awaken
   render(name,awaken,1143,1186)
  elif name=='decree':
   from decree import decree
   render(name,decree,999,1046)
  elif name=='god':
   from storm import entry
   render(name,entry,1474,1525)
  elif name=='launch':
   from launch import charge
   render(name,charge,1657,1674,.26)
