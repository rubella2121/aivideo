import sys,av,numpy as np
for q in sys.argv[1:]:
 with av.open(q+'.mp4') as c:
  s=c.streams.video[0];s.thread_count=1
  u=np.array([x.reformat(90,160,format='gray').to_ndarray() for x in c.decode(s)],dtype=np.int16)
 d=np.abs(u[1:]-u[:-1])
 a=d.mean(axis=(1,2));z=np.flatnonzero(a<.001)
 rich=(d>8).mean(axis=(1,2))
 b=np.abs(u[12:]-u[:-12]).mean(axis=(1,2))
 print(q,len(u),'duplicate frame pairs',len(z),'mean frame differences, quantiles',np.round(np.quantile(a,[0,.1,.5,.85,1]),2),'half second differences',np.round(np.quantile(b,[0,.1,.5,.85,1]),2),flush=True)
 assert not len(z),z
