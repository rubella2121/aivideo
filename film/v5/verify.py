import json,subprocess,hashlib,sys
from pathlib import Path
import av
from fractions import Fraction
def inspect(f):
 c=av.open(str(f))
 v,a=c.streams.video[0],c.streams.audio[0]
 print(f, v.frames,v.average_rate,v.duration*v.time_base,a.duration*a.time_base,flush=True)
 assert v.duration*v.time_base==a.duration*a.time_base==90
 assert v.average_rate==24 and v.frames==2160 and v.width==1080 and v.height==1920
 assert a.rate==48000 and a.channels==2
 poses=[];sound=hashlib.sha256();n=0
 for p in c.demux(v,a):
  if p.stream.index==v.index and p.pts!=None:poses.append(p.pts*p.time_base)
  if p.stream.index==a.index:
   sound.update(bytes(p))
   for frame in p.decode():
    assert frame.pts*frame.time_base==Fraction(n,48000)
    n+=frame.samples
 assert sorted(poses)==[Fraction(j,24) for j in range(2160)]
 assert 4320000<=n<4321024,n
 c.close()
 print(f, n, 'decoded samples, all timestamps pass',flush=True)
 return sound.digest()
base=Path('../../output/episode-01')
files=[base/('The-Last-Verdict-E01-V5'+q+'.mp4') for q in ['','-Clean']]
assert inspect(files[0])==inspect(files[1])
print('Audio streams identical',flush=True)
