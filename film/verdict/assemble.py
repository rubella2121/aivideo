"""Conform the completed shots without synthesizing any missing footage."""
from pathlib import Path
import json,subprocess as p,tempfile,os
base=Path(__file__).resolve().parent
os.chdir(base)
rows=json.loads(Path('edit.json').read_text())
def clip(k):return f"renders/{k}.mp4"
missing=[r['id'] for r in rows if not Path(clip(r['id'])).is_file()]
if missing:raise SystemExit('Missing motion renders for shots '+', '.join(missing))
def ff(*args):
 p.run(['ffmpeg','-nostdin','-loglevel','error','-y',*map(str,args)],check=True)
with tempfile.TemporaryDirectory(dir=base) as t:
 paths=[]
 for row in rows:
  k=row['id']; path=Path(t)/(k+'.mp4')
  frames=row['stop']-row['first']
  vf='fps=24,scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,setsar=1'
  if row==rows[-1]:vf+=f',fade=out:s={frames-10}:n=10'
  ff('-i',clip(k),'-vf',vf,'-frames:v',frames,'-an','-pix_fmt','yuv420p','-c:v','libx264','-preset','veryfast','-crf',14,path)
  n=int(p.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=nb_frames','-of','csv=p=0',str(path)]))
  if n!=frames:raise ValueError(f'Clip {k} has {n} frames and needs {frames}.')
  paths.append("file '"+path.name+"'")
 ff('-f','lavfi','-i','color=c=black:s=720x1280:r=24','-frames:v',42,'-c:v','libx264','-pix_fmt','yuv420p',Path(t)/'end.mp4')
 paths.append("file 'end.mp4'")
 queue=Path(t)/'clips.txt';queue.write_text('\n'.join(paths)+'\n')
 ff('-f','concat','-safe',0,'-i',queue,'-i','Episode-01.wav','-map','0:v','-map','1:a','-vf','scale=1080:1920:flags=lanczos,ass=captions.ass,format=yuv420p','-r',24,'-c:v','libx264','-crf',16,'-c:a','aac','-b:a','256k','-movflags','+faststart','Episode-01.mp4')
