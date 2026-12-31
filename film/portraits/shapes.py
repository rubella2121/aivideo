import numpy as np
from pathlib import Path
from functools import lru_cache
directory=Path(__file__).resolve().parent/'src'
mesh=[];uv=[];groups={}
for line in open(directory/'base.obj'):
 a=line.split()
 if not a:continue
 if a[0]=='v':mesh.append(list(map(float,a[1:4])))
 if a[0]=='vt':uv.append(list(map(float,a[1:3])))
 if a[0]=='g':g=groups.setdefault(a[1],[])
 if a[0]=='f':g.append([[int(j)-1 for j in i.split('/')[:2]] for i in a[1:]])
mesh=np.array(mesh);uv=np.array(uv);polys=np.array(groups['body'])
def indices(key):
 return np.unique(np.array(groups[key])[:,:,0].flatten())
def make(who):
 m=mesh.copy()
 def morph(k,v):
  if k[0]=='@':
   for side in ['l-','r-']:morph(side+k[1:],v)
   return
  if v==0:return
  d=np.loadtxt(directory/(k+'.target'),comments='#')
  m[d[:,0].astype(int)]+=v*d[:,1:4]
 sex,age,ancestry,strength=[
  ('male',.36,[.89,.04,.07],.97),('male',.13,[.51,.4,.09],.68),
  ('female',.18,[.36,.16,.48],.42),('female',.055,[.45,.51,.04],.32),('male',.46,[.41,.31,.28],.32)][who]
 for a,k in zip(['caucasian','asian','african'],ancestry):
  if age and ((sex=='male' and a=='caucasian') or (sex=='female' and a=='african')):
   morph(a+'-'+sex+'-old',min(k,age))
   k=max(0,k-age)
  morph(a+'-'+sex+'-young',k)
 for k,w in zip(['young','old'],[1-age,age]):morph('universal-'+sex+'-'+k+'-maxmuscle-averageweight',strength*w)
 mods={'head-square':[.65,.13,0,0,0],'head-rectangular':[.19,.27,0,0,.55],'head-diamond':[0,.22,.38,.25,.04],'head-fat-decr':[.19,.35,.34,.12,.5],'head-age-incr':[.51,.15,.13,.1,.42],'@cheek-bones-incr':[.36,.41,.45,.36,.53],'@cheek-volume-decr':[.31,.22,.21,0,.33],'chin-prominent-incr':[.49,.4,.13,.16,.13],'chin-height-incr':[.12,.23,.1,.18,.26],'chin-width-incr':[.57,.29,0,0,0],'chin-width-decr':[0,0,.23,.18,.3],'chin-cleft-incr':[.38,.34,0,0,0],'nose-curve-convex':[.43,.28,.05,0,.15],'nose-greek-incr':[.24,.12,.1,0,.87],'nose-scale-depth-incr':[.24,.2,.11,.07,.21],'nose-scale-horiz-decr':[.06,.18,.13,.13,.31],'nose-width1-incr':[.3,.09,0,0,0],'eyebrows-angle-up':[.51,.38,.21,.43,.1],'eyebrows-trans-down':[.64,.48,.31,.46,.42],'eyebrows-trans-forward':[.2,.15,.09,0,.32],'@eye-bag-incr':[.22,.06,.045,.11,.16],'@eye-corner2-up':[.1,.13,.26,.14,.19],'mouth-angles-down':[.22,.15,.09,.05,.09],'mouth-upperlip-volume-incr':[.19,.26,.28,.24,.04],'mouth-lowerlip-volume-incr':[.12,.23,.24,.16,.02],'mouth-scale-horiz-incr':[.26,.14,.08,.06,-.05]}
 for k,vals in mods.items():morph(k,vals[who])
 m=m[:,[0,2,1]]
 eyes=m[indices('helper-l-eye')]
 center=eyes.mean(0);center[0]=0
 m-=center
 m*=([.333,.323,.315,.312,.337][who]/abs(m[indices('helper-l-eye')].mean(0)[0]))
 return m
if __name__=='__main__':
 print(polys.shape,mesh.shape)
 for who in range(5):
  m=make(who)
  def stats(k):
   d=m[indices(k)]
   return np.round([d.min(0),d.mean(0),d.max(0)],3)
  print(who,'eye',stats('helper-l-eye'),'lid',stats('helper-l-eyelashes-1'))
  a=polys[m[polys[:,:,0],2].min(1)>-1.51]
  print('uv',uv[a[:,:,1]].reshape(-1,2).min(0),uv[a[:,:,1]].reshape(-1,2).max(0))
  print('nose',m[indices('body')][m[indices('body')][:,1].argmax()],'skull',m[indices('body')][:,2].max())
  if who in [0,2]:
   for z in np.arange(1.1,-2.26,-.1):
    d=m[indices('body')];d=d[(abs(d[:,2]-z)<.062)& (abs(d[:,0])<2.6)]
    if len(d):print('%.2f '%z,np.round([d[:,0].max(),d[:,1].max(),d[:,1].min()],2))
