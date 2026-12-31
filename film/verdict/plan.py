from dialogue import *
import shutil
out=Path('build/episode')
for d in ('guide','oga','takes'):(out/d).mkdir(exist_ok=True)
for src in ['wan2gpCatalog','wan2gpInputs','wan2gpLocal','wan2gpOutput']:
 shutil.copyfile('oga/electron/lib/'+src+'.js',out/'oga'/(src+'.js'))
shutil.copyfile('oga/LICENSE',out/'oga/LICENSE')
shutil.copyfile('build/episode.ass',out/'captions.ass')
shutil.copyfile('build/motion/02.mp4',out/'takes'/'Bell.mp4')
for n in (9,11):shutil.copyfile(f'build/motion/{n:02d}.mp4',out/'takes'/('Thor.mp4' if n==9 else 'Swing.mp4'))
d,r=sf.read('build/dialogue.wav',dtype='float32')
assert r==48000
rows=[line.strip().split('\t')for line in open('scenes.tsv')]
shots=[]
for i,(t,art,speaker,title,action) in enumerate(rows):
 a=round(float(t)*24);b=round(float(rows[i+1][0])*24) if i<len(rows)-1 else 2262
 n=f'{i+1:02d}'
 ref=f'frames/{int(art):02d}.jpg';frames=max(57,((b-a+7)//8)*8+1)
 role=speaker or 'off screen'
 line=' '.join(q for start,end,q in script if start*24>=a and start*24<b) if speaker else ''
 if speaker:
  samp=d[a*2000:b*2000].mean(1)
  if i==22:samp[:int(.39*R)]=0
  y=np.pad(samp,(0,frames*2000-len(samp)))
  sf.write(out/f'guide/{n}.wav',y,R)
  print(n,speaker,round(np.max(abs(samp)),3),line)
 shots.append(dict(id=n,name=title,first=a,stop=b,art=ref,speaker=role,words=line,frames=frames,direction=action))
(out/'edit.json').write_text(json.dumps(shots,indent=2,ensure_ascii=False))
for f in ('render.cjs','README.md','Episode-01.md','assemble.py'):shutil.copyfile(f,out/f)
