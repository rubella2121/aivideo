"""Recover render intermediates directly from this project's offline archive."""
from pathlib import Path
from zipfile import ZipFile
from blocking import keys
def restore():
 b=Path('build')
 zf=Path('../../output/verdict/The-Last-Verdict-Production.zip')
 if not zf.is_file():return
 with ZipFile(zf) as z:
    for k,l in keys.items():
        for j in range(len(l)):
            f=b/f'k{k}-{j:02d}.png'
            if not f.exists():f.write_bytes(z.read('prologue/build/'+f.name))
    f=b/'episode/Episode-01.wav'
    if not f.exists():f.write_bytes(z.read('Episode-01.wav'))
if __name__=='__main__':restore()
