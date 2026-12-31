import numpy as np,cv2 as cv,sys,os
cv.setNumThreads(1)
name=sys.argv[1]; key=sys.argv[2];v=cv.VideoCapture(name,cv.CAP_FFMPEG,[cv.CAP_PROP_N_THREADS,1])
assert v.isOpened()
intervals=[.35,.90,1.95,3.02,4.14,5.56,7.36,8.83,9.41,11.3,13.3,15.3,17.9,20.22,21.55,23.52,24.7,26.3,27.8,29.5,31.2,33.37,35.45,36.9,39.26,40.85,42,43.18,45.4,47.27,47.75,48.62,49.7,51,52.85,53.72,54.79,55.45,55.79,56.34,57.72,58.54,59.26]
targets=[round(i*24) for i in intervals]
tiles=[]
idx=0;dark=[];edges=[];diff=[];last=None
while True:
 ok,frm=v.read()
 if not ok:break
 if idx in targets:tiles.append(cv.resize(frm,(180,320),interpolation=cv.INTER_AREA))
 thumb=cv.resize(frm,(108,192))
 if last is not None:diff.append(cv.absdiff(thumb,last).mean())
 last=thumb
 if idx<1411:
  if thumb.mean()<5:dark.append(idx)
  if max(np.mean(thumb[0]<4),np.mean(thumb[-1]<4))>.93:edges.append(idx)
 idx+=1
v.release()
print(key,idx,'edge',edges[:32],'dark',dark[:32],'near-static',[a for a,b in enumerate(diff[:1411]) if b<.08][:12],flush=True)
assert idx==1440
for start in range(0,len(tiles),24):
 group=tiles[start:start+24]
 while len(group)%6:group.append(tiles[0]*0)
 cv.imwrite('cache/%s%d.jpg'%(key,start//24),np.vstack([np.hstack(group[i:i+6]) for i in range(0,len(group),6)]))
