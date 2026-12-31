from direct import *
pics=[]
for idx in range(len(shots)-2):
 for ts in [shots[idx][0]+.035,shots[idx+1][0]-.049]:
  f=int(round(ts*fps));a=render(f); black=(a.max(axis=2)==0)
  if black.mean()>.0002: print(idx,ts,round(black.mean(),5),flush=True)
  pics.append(cv.resize(a,(90,160)))
while len(pics)%12:pics.append(pics[-1]*0)
cv.imwrite('cache/ends.jpg',np.vstack([np.hstack(pics[i:i+12]) for i in range(0,len(pics),12)]))
