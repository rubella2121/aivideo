import numpy as np
from pathlib import Path
from math import sin,cos,pi,sqrt,exp
from mathutils import Matrix as M,Vector as V, Euler
base=Path(__file__).resolve().parent
tmp=Path('/dev/shm/prayer')
roots=range(25)
floor=-17.75
a=(base/'action.py').read_text()
exec(a[a.index('def lerp('):a.index('def setup_mat(')])
exec((base/'motion.py').read_text().split('def key(')[0])
moveset=[];shots=[];attributes=[]
for t in range(240):
 ca,zoom,k=camera(t)
 moveset.append(np.array(moves(t),np.float32))
 shots.append([*np.array(ca).flatten(),zoom]);attributes.append(angles(t))
for label,ar in [('transforms',moveset),('cameras',shots),('channels',attributes)]:
 np.asarray(ar,np.float32).tofile(tmp/(label+'.bin'))
