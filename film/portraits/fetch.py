import subprocess,json,concurrent.futures as cf
from pathlib import Path
src=Path('src')
tree=json.load(open(src/'tree.json'))['tree']
p={Path(f['path']).stem:f for f in tree if f['path'].endswith('.target')}
names="""caucasian-male-young asian-male-young african-male-young caucasian-male-old asian-female-young caucasian-female-young african-female-young african-female-old head-age-incr head-rectangular head-square head-diamond head-fat-decr head-oval chin-bones-incr chin-height-incr chin-prominent-incr chin-width-incr chin-width-decr chin-cleft-incr nose-curve-convex nose-scale-horiz-decr nose-width1-incr nose-greek-incr nose-curve-concave nose-scale-depth-incr nose-point-down nose-bridge-incr mouth-scale-horiz-incr mouth-angles-down mouth-upperlip-volume-incr mouth-lowerlip-volume-incr eyebrows-angle-down eyebrows-angle-up eyebrows-trans-down eyebrows-trans-forward""".split()
for side in ['l','r']:
 names.extend([side+'-'+k for k in 'cheek-bones-incr cheek-volume-decr eye-scale-decr eye-bag-incr eye-corner2-up eye-eyefold-up'.split()])
for sex in ['male','female']:
 for age in ['young','old']:
  for muscle in ['maxmuscle','averagemuscle']:
   names.append('universal-'+sex+'-'+age+'-'+muscle+'-averageweight')
def get(k):
 if k not in p:print('missing',k);return
 f=p[k]
 path=src/(k+'.target')
 if path.exists() and path.stat().st_size==f['size']:return
 subprocess.run(['curl','--max-time','24','--retry','1','-fsSL','https://raw.githubusercontent.com/makehumancommunity/makehuman/master/'+f['path'],'-o',str(path)])
 if not path.exists() or path.stat().st_size!=f['size']:print('bad',k,flush=True)
with cf.ThreadPoolExecutor(6) as ex:list(ex.map(get,names))
