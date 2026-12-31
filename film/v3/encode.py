from pathlib import Path
import subprocess,time,sys
output=Path('../output/episode-01')
d=Path('v3/reels')
def valid(path,n=240):
 if not path.exists():return False
 r=subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',str(path)],capture_output=True)
 return r.stdout.strip()==str(n).encode()
def strings(mode,j):return ['-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:v','libx264','-threads','2','-preset','veryfast','-crf','16.6','-maxrate','20M','-bufsize','32M','-g','48','-pix_fmt','yuv420p','-an',str(d/('%s-%02d.mp4'%(mode,j)))]
def encode(j):
 t=time.time()
 filename=d/('%02d.mp4'%j)
 while not valid(filename):time.sleep(4)
 print('Encoding section',j,flush=True)
 src='[0:v]'
 cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-threads','1','-i',str(filename)]
 fc=''
 if j==6:
  while not valid(d/'fix1657.mp4',17):time.sleep(2)
  cmd+=['-threads','1','-i',str(d/'fix1657.mp4')]
  fc='[0:v]split=2[lo][hi];[lo]trim=end_frame=217,setpts=PTS-STARTPTS[a];[hi]trim=start_frame=234,setpts=PTS-STARTPTS[b];[a][1:v][b]concat=n=3:v=1:a=0,fps=24,'
  src=''
 fc+=src+f'setpts=PTS+{j*10}/TB,split=2[caption][title];[caption]ass=v3/sub.ass,setpts=PTS-STARTPTS[v1];[title]ass=v3/clean.ass,setpts=PTS-STARTPTS[v2]'
 cmd+=['-filter_complex_threads','1','-filter_complex',fc,'-map','[v1]']+strings('sub',j)+['-map','[v2]']+strings('clean',j)
 subprocess.run(cmd,check=True)
 for mode in ['sub','clean']:assert valid(d/('%s-%02d.mp4'%(mode,j)))
 print('Ready',j,round(time.time()-t,2),flush=True)
def join():
 for mode,suffix in [('sub',''),('clean','-Clean')]:
  title=output/('The-Last-Verdict-E01-V3'+suffix+'.mp4')
  txt=Path('v3/'+mode+'.txt')
  txt.write_text(''.join("file 'reels/%s-%02d.mp4'\nduration 10.0\n"%(mode,j) for j in range(8)))
  subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-nostdin','-y','-f','concat','-safe','0','-i',str(txt),'-i','v3/mix.wav','-map','0:v','-map','1:a','-c:v','copy','-bsf:v','setts=pts=PTS:dts=DTS:duration=512','-video_track_timescale','12288','-c:a','aac','-ar','48000','-b:a','256k','-movflags','+faststart','-metadata','title=The Last Verdict | 01 Let Me Stay Dead',str(title)],check=True)
  assert valid(title,1920)
  print(title,flush=True)
if __name__=='__main__':
 for j in (range(8) if len(sys.argv)<2 else map(int,sys.argv[1:])):encode(j)
 join()
