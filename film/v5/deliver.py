import sys, json, subprocess,time
from pathlib import Path
from fractions import Fraction
S=[0,406,863,1383,1714,2160]
D='abcde'
modes=['sub','clean']
out=Path('../../output/episode-01')
def check(name,n):
 s=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=duration_ts,time_base,avg_frame_rate,nb_frames','-of','json',str(name)]))['streams'][0]
 assert Fraction(s['avg_frame_rate'])==24 and int(s['nb_frames'])==n and int(s['duration_ts'])*Fraction(s['time_base'])==Fraction(n,24),(name,n,s)
def encode(k):
 i=D.index(k);start=S[i];n=S[i+1]-start
 a=k+'.mp4';check(a,n)
 cmd=['ffmpeg','-y','-v','error','-nostdin','-threads','1','-i',a]
 grade="eq=brightness=-0.041:gamma=0.94:contrast=0.993:enable='between(n,90,167)+between(n,335,381)'," if k=='c' else ""
 fc=f'[0:v]{grade}settb=1/12288,setpts=(N+{start})*512,scale=1080:1920:flags=lanczos,split=2[sub][clean];'
 fc+=';'.join(f'[{mode}]ass={mode}.ass,setpts=N*512[{mode}out]' for mode in modes)
 cmd+=['-filter_complex_threads','1','-filter_complex',fc]
 for mode in modes:
  cmd+=['-map',f'[{mode}out]','-r','24','-fps_mode','cfr','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:v','libx264','-threads','1','-preset',('veryfast' if k=='b' else 'superfast'),'-crf','17.3','-maxrate','18M','-bufsize','28M','-g','48','-pix_fmt','yuv420p','-an',mode+k+'.mp4']
 print(time.ctime(),'Encoding',k,flush=True)
 subprocess.run(cmd,check=True)
 for mode in modes:check(mode+k+'.mp4',n)
 print(time.ctime(),'Completed',k,flush=True)
def join():
 for mode,suffix in zip(modes,['','-Clean']):
  f='The-Last-Verdict-E01-V5'+suffix+'.mp4'
  order=mode+'.txt'
  with open(order,'w') as o:
   for j,k in enumerate(D):
    n=S[j+1]-S[j]
    check(mode+k+'.mp4',n)
    o.write(f"file '{mode}{k}.mp4'\nduration {n/24:.9f}\n")
  subprocess.run(['ffmpeg','-hide_banner','-nostdin','-loglevel','error','-y','-f','concat','-safe','0','-i',order,'-i','mix.wav','-map','0:v','-map','1:a','-c:v','copy','-bsf:v','setts=pts=PTS:dts=DTS:duration=512','-video_track_timescale','12288','-c:a','aac','-ar','48000','-b:a','256k','-movflags','+faststart','-metadata','title=The Last Verdict | 01 Let Me Stay Dead',f],check=True)
  check(f,2160)
  Path(f).replace(out/f)
  print(out/f,flush=True)
for k in sys.argv[1:]:
 if k=='join':join()
 else:encode(k)
