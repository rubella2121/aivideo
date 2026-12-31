from direct import *
rows=[(11,300,300),(5,208,373),(3,262,87),(1,109,0),(2,298,168),(19,221,346),(4,179,554),(24,230,367)]
tiles=[]
for i,x,y in rows:
 img=cv.resize(plate(i),(941,1672))[y:y+455,x:x+600].copy()
 for u in range(0,1000,50):
  for v in range(0,1600,50):
   cv.circle(img,(u-x,v-y),1,(0,175,255),-1)
  cv.putText(img,str(u),(u-x-10,15),0,.4,(0,255,255))
  cv.putText(img,str(u),(5,u-y+4),0,.4,(0,255,255))
 tiles.append(img)
for k in [0,4]:cv.imwrite('v3/chart%d.jpg'%k,np.vstack([np.hstack(tiles[j:j+2]) for j in [k,k+2]]))
