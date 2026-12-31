from reel import *
import av
from pathlib import Path
def build():
 name='cache/strike-finish.mp4'
 # Both masters have identical frames over this interval, beyond the end of the final caption.
 cmd=['ffmpeg','-nostdin','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-video_size',f'{W}x{H}','-framerate','24','-i','-',
  '-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-threads','3','-preset','veryfast','-crf','16.8','-maxrate','20M','-bufsize','32M','-g','48','-pix_fmt','yuv420p',name]
 proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 t=time()
 for f in range(1310,1393):
  frame=render(f)
  proc.stdin.write(frame)
  if f%10==0 or 1329<f<1338:print(f,round(time()-t,1),flush=True)
 proc.stdin.close()
 assert proc.wait()==0
def deliver():
 for mode,suf in [('captioned',''),('credits','-Clean')]:
  output=Path('../output/episode-01/The-Last-Verdict-E01-V2'+suf+'.mp4')
  file=av.open('cache/final-'+mode+'.mp4')
  rep=av.open('cache/strike-finish.mp4')
  v=file.streams.video[0];q=rep.streams.video[0]
  print(mode,v.time_base,q.time_base,v.frames,q.frames, v.codec_context.extradata.hex(),q.codec_context.extradata.hex())
  assert q.frames==83 and v.time_base==q.time_base
  out=av.open(str(output),'w',options={'movflags':'+faststart'})
  streams=[out.add_stream_from_template(s) for s in file.streams]
  out.metadata.update(file.metadata)
  lo=1310*512;hi=1393*512
  patches=[p for p in rep.demux(q) if p.dts is not None]
  count=0
  for p in file.demux():
   if p.dts is None:continue
   dest=streams[p.stream.index]
   if p.stream.type=='video':
    if lo<=p.pts<hi:
     r=patches[count];r.pts+=lo;r.dts+=lo
     assert p.dts==r.dts
     p=r;count+=1
    elif p.pts==hi:assert p.is_keyframe
   p.stream=dest
   out.mux(p)
  out.close()
  assert count==83
  verify=av.open(str(output))
  check=verify.streams.video[0]
  assert check.frames==1440
  verify.seek(int(54/check.time_base),stream=check)
  samples=[]
  for f in verify.decode(check):
   if f.time<54.0:continue
   n=round(f.time*24)
   img=f.reformat(width=216,height=384,format='bgr24').to_ndarray()
   if n<1412:assert img.mean()>6 and img[:2].mean()>3
   if n in [1308,1310,1321,1327,1329,1330,1332,1334,1335,1336,1337,1340,1343,1346,1354,1364,1376,1386,1392,1393,1400,1406,1413,1432]:samples.append(img)
  cv.imwrite('cache/end-'+mode+'.jpg',np.vstack([np.hstack(samples[i:i+6]) for i in range(0,24,6)]))
  print(str(output),output.stat().st_size)
if __name__=='__main__':
 assert W==1080
 if len(sys.argv)==1:build()
 deliver()
