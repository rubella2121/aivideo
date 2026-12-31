from zipfile import ZipFile,ZIP_DEFLATED
from pathlib import Path
out=Path('../../output/episode-01')
stem='The-Last-Verdict-E01-V5'
with ZipFile(out/(stem+'-Project.zip'),'w',compression=ZIP_DEFLATED,compresslevel=2) as z:
 for s in 'render-film.sh comp run main.cpp world.h render.h actor.h head.h play.h court.h duels.h choice.h storm.h face.obj cues Apache-2.0.txt sub.ass clean.ass mix.wav'.split():z.write(s)
 z.write('PROJECT.md','README.md')
 z.writestr('deliver.py',Path('deliver.py').read_text().replace('../../output/episode-01','export'))
 for q in ['.md','.en.srt']:z.write(out/(stem+q),stem+q)
with ZipFile(out/(stem+'-Project.zip')) as z:assert z.testzip() is None
