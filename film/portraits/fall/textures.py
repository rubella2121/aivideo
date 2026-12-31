import cv2,numpy as np
for nm,src in [('base','../src/thorFace.png'),('norm','../src/nrmFace.png'),('relief','../work/north-relief.png')]:
 a=cv2.imread(src,1 if nm!='relief' else 0)
 if a.ndim>2:a=a[:,:,::-1]
 if nm=='relief':a=cv2.resize(a,(2048,2048),interpolation=cv2.INTER_AREA)
 a[::-1].tofile('/dev/shm/prayer/'+nm+'.bin')
