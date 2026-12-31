import av,numpy as np,sys
from PIL import Image
def extract(file,start,times,cols,n,prefix,width=162):
 c=av.open(file+'.mp4'); v=c.streams.video[0];v.thread_count=1;v.thread_type='SLICE'
 h=width*16//9;frames=set(round(t*24)-start for t in times)
 contact=Image.new('RGB',(width*cols,h*((len(times)+cols-1)//cols)))
 k=0
 for i,f in enumerate(c.decode(v)):
  if i in frames:
   contact.paste(f.reformat(width,h,format='rgb24').to_image(),(k%cols*width,k//cols*h));k+=1
  if i>=max(frames):break
 assert k==len(times),(k,len(times))
 contact.save(prefix+'.jpg',quality=92)
 c.close()
if __name__=='__main__':
 for k in sys.argv[1:]:
  i='abcde'.index(k[-1]);offset=[0,406,863,1383,1714][i]
  ts=[[.4,1.88,3.89,6.11,7.15,8.76,10.35,12.67,13.83,15.4],[17.31,19.88,21.9,23.78,25.86,27.38,29.8,31.67,33.83,35.49],[36.6,38.86,40.87,42.61,44.66,46.8,48.92,49.93,51.36,52.76,53.19,54.37,55.9,56.88,57.56],[58.91,59.92,61.8,63.36,64.82,65.4,67.6,68.88,69.91,70.93],[71.65,72.69,73.23,74.21,76.28,78.42,79.24,79.75,80.06,80.37,80.73,82.96,84.56,88.4,89.3]][i]
  extract(k,offset,ts,5,24,'check'+k)
