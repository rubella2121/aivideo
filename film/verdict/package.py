"""Build a self-contained, offline edition of the prologue alongside the full render plan."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import re, shutil,os,sys
from blocking import keys
B=Path('build')
base=Path(os.environ.get('SCRATCH','/dev/shm/verdict'))
pack=base/'Production'
pro=pack/'prologue'
media=pro/'build'
shutil.copytree(B/'episode',pack,dirs_exist_ok=True)
media.mkdir(exist_ok=True,parents=True)
for f in ('optics.py','reel.py','blocking.py','release.py'):
 s=Path(f).read_text().replace("'/dev/shm/verdict'","'renders'")
 s=s.replace("str(B/'motion'/f'{i:02d}.mp4')","str(Path('../takes')/{2:'Bell.mp4',9:'Thor.mp4',11:'Swing.mp4'}[i])")
 s=s.replace("str(B/'episode/frames'/","str(Path('../frames')/").replace('build/episode/frames/','../frames/')
 s=s.replace("Path('../../output/verdict')","Path('exports')")
 s=s.replace("D/'Clean.mp4'","P/'Clean.mp4'").replace("D/'The-Last-Verdict-","P/'The-Last-Verdict-")
 (pro/f).write_text(s)
for k,poses in keys.items():
 for idx in range(len(poses)):
    p=B/f'k{k}-{idx:02d}.png'
    if p.exists():shutil.copy2(p,media/p.name)
    else:assert 'check' in sys.argv,p
for f in B.glob('z*.png'):shutil.copy2(f,media/f.name)
shutil.copy2(B/'short.wav',media/'short.wav')
shutil.copy2('../../output/verdict/Prologue.en.srt',pro/'Prologue.en.srt')
# Standalone caption writer, with no need to load the original sound stems.
d=Path('dialogue.py').read_text()
l=Path('lettering.py').read_text()
py=d[d.index('def stamp('):d.index('def captions(')]+l[l.index('style=r'):l.index('spot=[')]+l[l.index('def timecode'):l.index('def write(')]
(pro/'lettering.py').write_text(py)
if 'check' not in sys.argv:
 with ZipFile(base/'The-Last-Verdict-Production.zip','w',compression=ZIP_DEFLATED,compresslevel=4) as z:
    for p in sorted(pack.rglob('*')):
        fp=p.relative_to(pack)
        if p.is_file() and not p.name.startswith('test') and not any(v in fp.parts for v in ['__pycache__','renders','exports']):z.write(p,fp)
 print('Packed', (base/'The-Last-Verdict-Production.zip').stat().st_size,flush=True)
