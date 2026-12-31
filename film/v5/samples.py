import av,sys,os
from PIL import Image
from pathlib import Path
def sample(path,ts,cols=3,w=207):
 h=16*w//9;out=Image.new("RGB",(cols*w,h*((len(ts)+cols-1)//cols)))
 with av.open(str(path)) as c:
  s=c.streams.video[0];s.thread_count=1
  for j,t in enumerate(ts):
   i=round(t*24); c.seek(i*512,stream=s)
   for f in c.decode(s):
    if f.pts>=i*512:
     out.paste(f.reformat(w,h,format='rgb24').to_image(),(j%cols*w,j//cols*h))
     break
 return out
if __name__=="__main__":
 for q in sys.argv[1:]:
  i="abcde".index(q)
  l=[[.53,6.46,12.675],[20.30,23.71,33.27],[37.55,41.41,50.68],[59.15,63.15,66.48],[72.12,73.08,76.00,78.16,79.68,80.11,80.6,82.9,89.34]][i]
  sample("sub"+q+".mp4",[x-[0,406,863,1383,1714][i]/24 for x in l]).save("look"+q+".jpg",quality=91)
