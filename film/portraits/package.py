from pathlib import Path
from zipfile import ZipFile, ZIP_STORED
root=Path(__file__).resolve().parent
out=root.parent.parent/'output'/'models'
bundle=root/'work'/'The-Last-Verdict-Models.zip'
files={'Model-guide.md':root/'Model-guide.md'}
for name in ('The-Last-Verdict-Cast.blend','Cast.jpg','Thor-angles.jpg'):
 files[name]=out/name
for person in ['Thor','Soldier','Mara','Mechanic','First-Judge']:
 for folder,extension in [('Individual','.blend'),('Portraits','.png')]:
  src=out/(person+extension)
  files[folder+'/'+src.name]=src
with ZipFile(bundle,'w',compression=ZIP_STORED) as archive:
 for name,source in files.items():archive.write(source,name)
with ZipFile(bundle) as archive:
 assert archive.testzip() is None
 assert set(archive.namelist())==set(files)
 assert all(archive.getinfo(k).file_size==f.stat().st_size for k,f in files.items())
print('Verified',len(files),'files',bundle.stat().st_size,'bytes')
bundle.replace(out/bundle.name)
