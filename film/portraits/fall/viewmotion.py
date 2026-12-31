import numpy as np
a=np.fromfile('/dev/shm/prayer/transforms.bin','f').reshape(240,25,4,4)
cam=np.fromfile('/dev/shm/prayer/cameras.bin','f').reshape(240,17)
for t in [0,14,39,47,48,53,59,65,70,75,81,87,93,102,110,111,120,132,149,169,174,190,200,204,209,212,215,218,226,239]:
 r=cam[t,:16].reshape(4,4);p=np.linalg.inv(r)@a[t]
 def xy(j,x=0,y=0,z=0):
  u,v,w,_=p[j]@[x,y,z,1];k=-100*cam[t,-1]/w;return '%d/%d'%(50+u*k,50-v*k*9/16)
 print(t,xy(2),xy(10),xy(11),xy(6),xy(10,0,0,-3.24),'H',a[t,10,:3,3].round(1))
