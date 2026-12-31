import direct as D
from direct import cv, sin,cos,pi,exp,np,c,W,H,subprocess,os,sys
from scipy.spatial.transform import Rotation
from functools import lru_cache
from time import time
metal=c.CDLL('src/iron.so').metal
metal.restype=None
metal.argtypes=[c.c_void_p]*4+[c.c_int]*2+[c.c_float]*2
def unit(a):return a/np.linalg.norm(a)
prng=np.random.default_rng(48)
@lru_cache(maxsize=1)
def smith():
 rng=np.random.default_rng(542)
 def fract(n):
  return cv.resize(rng.normal(0,1,(n,n)).astype(np.float32),(1024,1024),interpolation=cv.INTER_CUBIC)
 rough=fract(36)*.35+fract(85)*.23+fract(180)*.14+fract(512)*.053+fract(1024)*.041
 for _ in range(528):
  x,y=rng.integers(16,1009,size=2);r=int(rng.uniform(1,1+rng.random()**4*17))
  cv.ellipse(rough,(int(x),int(y)),(r,1+int(r*.66)),rng.uniform(-25,25),0,360,-rng.uniform(.33,.88),-1)
 rough=cv.GaussianBlur(rough,(7,7),1.15)
 tone=.89+.36*rough+.049*fract(1024)+.044*fract(404)+.067*fract(84)
 wet=np.zeros_like(rough)
 for _ in range(250):
  x,y=rng.integers(0,1023,size=2);r=int(rng.random()**5*26+3)
  cv.line(tone,(int(x),int(y)),(int(x+r*.63),int(y-r)),rng.uniform(.57,1.64),1)
 for _ in range(1800):
  x,y=rng.integers(0,1024,size=2);r=int(rng.random()**5*6)+1
  cv.circle(wet,(int(x),int(y)),r,-.64,-1)
  cv.circle(wet,(int(x-r*.36),int(y-r*.61)),max(1,int(r*.22)),1.35,-1)
  if r>2:cv.ellipse(wet,(int(x),int(y)),(r,r),0,30,119,.81,1)
 gx,gy=[cv.Sobel(rough,-1,i,1-i,ksize=3)*(-.25) for i in [1,0]]
 tone+=(-.4*gy-.23*gx)
 return np.ascontiguousarray(cv.merge((np.clip(tone,.16,2.4),gx,gy,wet)))
def trajectory(p):
 # circular swing about the grip, advancing camera tracks the front of the mallet
 a=.25+.56*p+.30*p*p
 X=np.array([-.998,0,.063]);X=unit(X)
 Y0=unit(np.array([-.045,.72,-.69]));Z=unit(np.cross(X,Y0));Y=np.cross(Z,X)
 B=np.column_stack([X,Y,Z])
 R=Rotation.from_euler('z',-.24+.30*p).as_matrix()@B@Rotation.from_euler('zx',[a,.43+.11*p]).as_matrix()
 rad=5.24
 pivot=np.array([rad-.10,-1.21,5.56])
 O=pivot+R[:,0]*rad
 O[0]=.17-1.24*p**2-.21*sin(pi*p);O[1]=-1.51+1.42*p+.77*p**3;O[2]=6.7-1.69*p-3.1*p**2
 return np.ascontiguousarray(np.r_[R.T.ravel(),O],dtype='f')
def flash(p):return .18+.94*D.bump(p,.16,.125)+.86*D.bump(p,.86,.115)
def sky(p):
 # camera on the storm sky west of the causeway
 s=D.plate(9)
 fw=.899+0.055*p
 M=np.array([[fw*263/W,.018*275/H,1+1*p],[-.12*467/W,fw*467/H,49-32*p]])
 dst=cv.warpAffine(s,M,(W,H),flags=cv.WARP_INVERSE_MAP|cv.INTER_CUBIC,borderMode=cv.BORDER_REFLECT_101)
 dst=cv.GaussianBlur(dst,(9,9),3)
 cv.convertScaleAbs(dst,dst,.94+.36*flash(p),flash(p)*18)
 return dst
def strike(p):
 dst=sky(p)
 z=np.full((H,W),99.,dtype='f')
 traj=trajectory(p)
 metal(dst.ctypes.data,z.ctypes.data,traj.ctypes.data,smith().ctypes.data,W,H,W*1.35,flash(p))
 return dst,z
def preview():
 out=[]
 for k in range(8):
  p=k/7
  a,_=strike(p)
  print(p,trajectory(p)[9:])
  out.append(cv.resize(a,(270,480),interpolation=cv.INTER_AREA))
 cv.imwrite('cache/met.jpg',np.vstack([np.hstack(out[i:i+4]) for i in [0,4]]))
beads=c.CDLL('src/iron.so').beads
beads.argtypes=[c.c_void_p]*3+[c.c_int]*3
beads.restype=None
def spray(dst,positions):
 if not positions:return
 arr=np.ascontiguousarray(positions,dtype='f')
 fog=dst.copy()
 beads(dst.ctypes.data,fog.ctypes.data,arr.ctypes.data,len(arr),W,H)
def flying(p):
 dst,depth=strike(p)
 # Particles leave the turning head at its local velocity, then trail off.
 drops=[]
 for m in range(5):
  born=-.45+.26*m
  dt=p-born
  if dt<0:break
  tr=trajectory(born);ds=trajectory(born+.01)
  group=D.P[92*m:92*(m+1)]
  q=group[:,:3]*[1.97,2.381,1.88]-[.985,1.19,.94]
  q[:50,1]=-1.22
  q[50:,2]=.938
  initial=q@tr[:9].reshape(3,3)+tr[9:]
  velocity=(q@ds[:9].reshape(3,3)+ds[9:]-initial)*100
  v=velocity+(group[:,4:7]-.5)*[2.2,1.03,2.2]-[0,.78,0]
  xyz=initial+v*((1-exp(-2.75*dt))/2.75)+[0,.18*dt*dt,0]
  xy=xyz[:,:2]/xyz[:,2:]*W*1.35+[.5*W,.5*H]
  for (x,y),(a,b,z),r,s in zip(xy,xyz,group[:,3],group[:,7]):
   if 0<x<W and 0<y<H and z<=depth[int(y),int(x)]+.01:
    drops.append((x,y,max(.85,W*(.0032+.031*r**4)/z),1.08+s*1.44,.87,1.83-.22*p))
 spray(dst,drops)
 return dst
def storm(n):
 # Seven-frame insert. A short shutter keeps the strike readable through the motion blur.
 p=n/6.0
 acc=None
 samples=(6,7,8,9,10,12,10)[n] if W>=720 else 2
 for k in range(samples):
  f=p+((k+.5)/samples-.5)*.037
  a=flying(f)
  acc=a if k==0 else cv.addWeighted(acc,k/(k+1),a,1/(k+1),0)
 a=acc
 k=flash(p)
 D.fx(a,55.46+p*.277,21,p,k*.82)
 # cinematographic edge and reflected lightning
 mask=cv.resize(a,(W//3,H//3),interpolation=cv.INTER_AREA)
 bloom=cv.GaussianBlur(cv.subtract(mask,(126,109,110)),(29,29),6.5)
 cv.addWeighted(a,1,cv.resize(bloom,(W,H)),.53,0,a)
 if n==0:cv.convertScaleAbs(a,a,1.09,32)
 if n==6:cv.blur(a,(9,11),a)
 return a
def contact(dst,t):
 dt=t-56.026
 if dt<0:return dst
 # Backlit spray leaving the stopping edge of the iron, once only.
 drops=[]
 # A sheet of water brakes as the hammer stops, with a slower arc of large droplets.
 for k,(a,b,r,s,u,v,w,j) in enumerate(D.P[:254]):
  f=dt-(.09*b if k<205 else .17*b)
  if f<0:continue
  seconds=((1-exp(-6*f))*.038+f*.036)
  side=k%4
  x0,y0=(573+u*70,593-203*u) if side==0 else (571+182*u,596+271*u) if side==1 else (570+u*26,579+u*33)
  speed=.36+1.6*w
  vel=np.array([-(399+speed*1150), (a-.49)*2570*speed,1450*(v-.63)])
  origin=np.array([x0-470.,y0-836.,970.])
  xyz=origin+vel*seconds+[0,5000*seconds**2,0]
  x,y=D.project(470+970*xyz[0]/xyz[2],836+970*xyz[1]/xyz[2])
  rad=(1.8+(14 if k>205 else 6.2)*r**3)*D.z*(W/941)*970/xyz[2]
  if -rad<x<W+rad and -rad<y<H+rad:
   alpha=.95*D.smooth(f/.069)*min(1,(2.16-dt)*2.6)*(.54+.46*j)
   drops.append((x,y,rad,1+.52*exp(-dt*1.52)+.26*s,alpha,np.arctan2(vel[1],vel[0])))
 spray(dst,drops)
 return dst
D.stage=c.CDLL('src/stage-final.so').draw
D.stage.argtypes=[c.c_void_p]*2+[c.c_int]*5+[c.c_void_p]
D.stage.restype=None
# Reset the timing of the follow-through cut so the new shot falls on the rising rush.
D.shots[36]=(55.205,22,(516,699,1.115,.04),(433,963,1.38,-.091))
D.shots[37]=(55.705,23,(482,839,1.09,-.09),(627,1057,1.64,.119))
D.shots[38]=(55.993,10,(463,808,1.097,-.049),(437,738,1.29,0))
def render(n):
 if 1330<=n<=1336:return storm(n-1330)
 a=D.render(n)
 if 1344<=n<=1392:return contact(a,n/24)
 return a
def rush():
 out=[]
 for f in [1323,1326,1328,1329,*range(1330,1337),1337,1339,1342,1344,1346,1348,1352,1361,1370,1375,1376,1385,1390]:
  a=render(f)
  out.append(cv.resize(a,(225,400),interpolation=cv.INTER_AREA))
 for i in range(2):
  cv.imwrite('cache/reel%d.jpg'%i,np.vstack([np.hstack(out[k:k+4]) for k in range(12*i,12*i+12,4)]))
if __name__=='__main__':rush()
