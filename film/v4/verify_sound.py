from pathlib import Path
import av,hashlib,subprocess
from fractions import Fraction
def check(path):
 c=av.open(str(path))
 v,a=c.streams.video[0],c.streams.audio[0]
 assert v.duration*v.time_base==a.duration*a.time_base==80
 assert v.average_rate==24 and v.frames==1920
 pos=[];video=hashlib.sha256();audio=hashlib.sha256();samples=0
 for p in c.demux(v,a):
  if p.stream.index==v.index and p.pts!=None:
   pos.append(p.pts*p.time_base)
   video.update(bytes(p))
  if p.stream.index==a.index:
   audio.update(bytes(p))
   for frame in p.decode():
    assert frame.pts*frame.time_base==Fraction(samples,48000)
    samples+=frame.samples
 assert sorted(pos)==[Fraction(j,24) for j in range(1920)]
 assert samples==3840000
 c.close()
 return video.digest(),audio.digest()
tracks=[]
for q in ['','-Clean']:
 f=Path('../output/episode-01/The-Last-Verdict-E01-V4'+q+'.mp4')
 g=Path('v4')/('mix'+q+'.mp4')
 v,s=check(f)
 subprocess.run(['ffmpeg','-v','error','-y','-i',str(f),'-i','v4/mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-ar','48000','-b:a','256k','-movflags','+faststart',str(g)],check=True)
 new,track=check(g)
 assert v==new
 assert track!=s
 tracks.append(track)
 print('Full video and audio timestamp check passed',f,flush=True)
assert tracks[0]==tracks[1]
print('Same audio, unchanged video streams',flush=True)
for q in ['','-Clean']:
 (Path('v4')/('mix'+q+'.mp4')).replace(Path('../output/episode-01/The-Last-Verdict-E01-V4'+q+'.mp4'))
