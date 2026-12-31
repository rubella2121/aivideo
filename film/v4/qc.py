import av,cv2,numpy as np,hashlib
from pathlib import Path
from fractions import Fraction
import json
times=(0.05,.46,.98,1.24,3.62,5.94,6.52,6.887,9.73,12.83,17.75,19.85,23.25,26.77,27.54,28.55,33.4,40.4,42.45,43.34,46.69,48.73,49.15,54.83,58.78,61.96,62.58,62.87,65.72,67.7,69.19,69.42,69.666,70.34,77.47,79.38)
key={round(t*24) for t in times}
def qc(file,mode):
 c=av.open(str(file))
 v=c.streams.video[0]
 a=c.streams.audio[0]
 v.thread_count=2
 print(file, v.width,v.height,v.average_rate,v.duration*v.time_base,a.sample_rate,a.duration*a.time_base,a.layout,flush=True)
 h=hashlib.sha256()
 images=[]
 audio=framecount=0
 last=None
 motion=[]
 for packet in c.demux(v,a):
  if packet.stream.index==a.index:
   h.update(bytes(packet))
   for f in packet.decode():
    assert abs(f.time-audio/a.sample_rate)<.0001
    audio+=f.samples
  else:
   for frame in packet.decode():
    assert frame.pts*frame.time_base==Fraction(framecount,24),(frame.pts,framecount)
    if framecount in key:
     images.append(cv2.resize(frame.to_ndarray(format='bgr24'),(198,352),interpolation=cv2.INTER_AREA))
    luma=np.ndarray((frame.height,frame.planes[0].line_size),np.uint8,buffer=frame.planes[0])[:,:frame.width][::8,::8].copy()
    if last is not None:motion.append(cv2.absdiff(luma,last).mean())
    last=luma
    framecount+=1
 assert framecount==1920 and abs(audio-80*48000)<1024
 sheet=np.vstack([np.hstack(images[i:i+6]) for i in range(0,len(images),6)])
 cv2.imwrite('v4/qc-'+mode+'.jpg',sheet,[1,95])
 print(mode,'frames',framecount,'decoded samples per channel',audio,'lowest mean frame differences, percentiles',np.percentile(motion,[0,1,5,25]),'identical frame pairs',np.sum(np.array(motion)==0),'quietest frames',np.argsort(motion)[:12],flush=True)
 c.close()
 return h.hexdigest()
if __name__=='__main__':
 f=Path('../output/episode-01/The-Last-Verdict-E01-V4.mp4')
 with av.open(str(f)) as check:
  stream=check.streams.video[0]
  remux=(stream.duration*stream.time_base!=80 or stream.average_rate!=24)
 if remux:
  print('Fixing missing duration of last packets before QC',flush=True)
  from export import join
  join()
 assert qc(f,'sub')==qc(f.with_stem(f.stem+'-Clean'),'clean')
 print('Both passed. Soundtracks match.',flush=True)
