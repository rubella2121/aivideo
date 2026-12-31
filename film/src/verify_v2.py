import av,hashlib,sys
from pathlib import Path
def content(p):
 f=av.open(str(p))
 video=f.streams.video[0]; audio=f.streams.audio[0]
 assert (video.width,video.height,video.average_rate,video.frames)==(1080,1920,24,1440)
 assert video.duration*video.time_base==audio.duration*audio.time_base==60
 print(p,video.frames,video.width,video.height,audio.sample_rate,audio.layout,flush=True)
 sound=hashlib.sha256()
 video_frames={}
 for packet in f.demux():
  if packet.pts is None: continue
  if packet.stream.type=='audio':
   sound.update(bytes(packet));sound.update(str(packet.pts).encode())
  else:
   i=packet.pts//512
   video_frames[i]=hashlib.sha256(bytes(packet)).digest()
 assert sorted(video_frames)==list(range(1440))
 return video_frames,sound.digest()
for mode in ['','-Clean']:
 p=Path('../output/episode-01/')
 a,s=content(p/('The-Last-Verdict-E01'+mode+'.mp4'))
 b,t=content(p/('The-Last-Verdict-E01-V2'+mode+'.mp4'))
 changed=[i for i in range(1440) if a[i]!=b[i]]
 assert s==t and changed==list(range(1310,1393))
 print('Audio packets and timestamps match. Replacement frames',min(changed),max(changed))
