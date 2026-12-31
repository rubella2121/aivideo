import av,os,sys
from pathlib import Path
import cv2 as cv
import numpy as np
for name,suf in [('captioned',''),('credits','-Clean')]:
 orig=Path('../output/episode-01/The-Last-Verdict-E01'+suf+'.mp4')
 shot='cache/shot-'+name+'.mp4'
 src=av.open(str(orig));rep=av.open(shot)
 v=src.streams.video[0];q=rep.streams.video[0]
 out_path='cache/final-'+name+'.mp4'
 print(name,v.time_base,q.time_base,v.frames,q.frames, v.codec_context.extradata==q.codec_context.extradata)
 assert q.frames==47 and v.time_base==q.time_base
 out=av.open(out_path,'w',options={'movflags':'+faststart'})
 streams=[out.add_stream_from_template(s) for s in src.streams]
 out.metadata.update(src.metadata)
 lo=734*512;hi=781*512
 patches=[p for p in rep.demux(q) if p.dts is not None]
 count=0
 for p in src.demux():
  if p.dts is None: continue
  dest=streams[p.stream.index]
  if p.stream.type=='video':
   if lo<=p.pts<hi:
    r=patches[count]; r.pts+=lo;r.dts+=lo
    assert p.dts==r.dts
    p=r;count+=1
   elif p.pts==hi:assert p.is_keyframe
  p.stream=dest
  out.mux(p)
 out.close()
 assert count==47
 check=av.open(out_path);s=check.streams.video[0]
 assert s.frames==1440
 check.seek(int(30.4/s.time_base),stream=s)
 samples=[]
 for frame in check.decode(s):
  if frame.time>32.65:break
  if frame.time<30.3:continue
  thumb=frame.reformat(width=270,height=480,format='bgr24').to_ndarray()
  assert thumb[:2].mean()>2
  if round(frame.time*24) in [735,772,776,779,781]:samples.append(thumb)
 cv.imwrite('cache/check-'+name+'.jpg',np.hstack(samples))
 print(name,count)
