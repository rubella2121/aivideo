from pathlib import Path
import subprocess,time,sys
from encode import valid
d=Path('v4')
r=Path('v3/reels')
output=Path('../output/episode-01')
def piece(j,takes):
 start=time.time()
 files=[]
 intervals=[]
 for name in takes:
  a,b=map(int,(d/(name+'.range')).read_text().split())
  if a//240!=j:continue
  assert valid(d/(name+'.mp4'),b-a) and (b-1)//240==j
  files.append(d/(name+'.mp4'))
  intervals.append((a-j*240,b-j*240,len(files)))
 if not files:return
 segments=[]
 at=0
 for a,b,n in sorted(intervals):
  assert a>=at
  if a>at:segments.append((0,at,a))
  segments.append((n,0,b-a));at=b
 if at<240:segments.append((0,at,240))
 cmd=['ffmpeg','-hide_banner','-nostdin','-loglevel','error','-y']
 for f in [r/('%02d.mp4'%j)]+files:
  cmd+=['-threads','1','-i',str(f)]
 n=sum(i==0 for i,a,b in segments)
 fc=f'[0:v]split={n}'+''.join(f'[copy{k}]' for k in range(n))+';'
 k=0
 for i,(v,a,b) in enumerate(segments):
  label=f'copy{k}' if v==0 else f'{v}:v'
  if v==0:k+=1
  fc+=f'[{label}]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS[seg{i}];'
 fc+=''.join(f'[seg{i}]' for i in range(len(segments)))+f'concat=n={len(segments)}:v=1:a=0,fps=24,settb=1/12288,setpts=(N+{j*240})*512,split=2[sub][clean];'
 fc+=';'.join(f'[{mode}]ass=v3/{mode}.ass,setpts=N*512[{mode}out]' for mode in ['sub','clean'])
 cmd+=['-filter_complex_threads','1','-filter_complex',fc]
 for mode in ['sub','clean']:
  cmd+=['-map',f'[{mode}out]','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:v','libx264','-threads','2','-preset','veryfast','-crf','16.6','-maxrate','20M','-bufsize','32M','-g','48','-pix_fmt','yuv420p','-an',str(d/('%s-%02d.mp4'%(mode,j)))]
 print('Encoding',j,segments,flush=True)
 subprocess.run(cmd,check=True)
 for mode in ['sub','clean']:assert valid(d/('%s-%02d.mp4'%(mode,j)))
 print('Ready',j,round(time.time()-start,2),flush=True)
def join():
 for mode,suffix in [('sub',''),('clean','-Clean')]:
  name='The-Last-Verdict-E01-V4'+suffix+'.mp4'
  title=output/name
  shots=[]
  for j in range(8):
   fname='%s-%02d.mp4'%(mode,j)
   f=d/fname if (d/fname).exists() else r/fname
   assert valid(f)
   shots.append("file '"+str(f.resolve())+"'\nduration 10.0\n")
  txt=d/(mode+'.txt')
  txt.write_text(''.join(shots))
  subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-nostdin','-y','-f','concat','-safe','0','-i',str(txt),'-i','v4/mix.wav','-map','0:v','-map','1:a','-c:v','copy','-bsf:v','setts=pts=PTS:dts=DTS:duration=512','-video_track_timescale','12288','-c:a','aac','-ar','48000','-b:a','256k','-movflags','+faststart','-metadata','title=The Last Verdict | 01 Let Me Stay Dead',str(d/name)],check=True)
  assert valid(d/name,1920)
  (d/name).replace(title)
  print(title,flush=True)
if __name__=='__main__':
 for j in sys.argv[1:]:
  if j=='join':join()
  else:piece(int(j),[p.stem for p in d.glob('*.range')])
