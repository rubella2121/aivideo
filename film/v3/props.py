from perform import *
from reel import smith
from scipy.spatial.transform import Rotation as Rot
from scipy.interpolate import PchipInterpolator as PCH
class Raster:
 lib=c.CDLL('v3/geo.so')
 G=lib.geom;G.argtypes=[c.c_void_p,c.c_int,c.c_int,c.c_void_p,c.c_void_p,c.c_int,c.c_int,c.c_void_p,c.c_void_p,c.c_int,c.c_int,c.c_int,c.c_float];G.restype=None
 L=lib.water;L.argtypes=[c.c_void_p,c.c_int,c.c_int,c.c_int,c.c_float,c.c_float,c.c_float];L.restype=None
 def __init__(self,dst,plate):
  self.dst=dst;self.tex=D.plate(plate);self.depth=np.full((H,W),9999.,dtype='f')
 def draw(self,X,UV,N,mode=0,l=1.0):
  a=np.ascontiguousarray(np.concatenate([X,UV,N],axis=-1),dtype='f')
  tex=self.tex
  self.G(self.dst.ctypes.data,W,H,self.depth.ctypes.data,tex.ctypes.data,tex.shape[1],tex.shape[0],smith().ctypes.data,a.ctypes.data,a.shape[0],a.shape[1],mode,l)
def xyz(*p):return np.stack(np.broadcast_arrays(*p),axis=-1)
def turn(x=0,y=0,z=0):return Rot.from_euler('xyz',[x,y,z]).as_matrix().T
def macro(t,p,late=False):
 # Bronze shell, turned lips, shank, eye, clapper rod and free swinging internal striker.
 T=70.43 if late else 5.40
 q=(t-T)
 blur=cv.resize(D.plate(10 if late else 11),(48,86),interpolation=cv.INTER_AREA)
 blur=cv.GaussianBlur(blur,(13,13),5)
 dst=cv.resize(blur,(W,H),interpolation=cv.INTER_CUBIC)
 cv.convertScaleAbs(dst,dst,.51,7)
 scene=Raster(dst,2)
 f=1.04*W
 angle=(.12+.016*cos(39*q)*exp(-.64*q) if late else .25*sin(q*4.82-.32)+.17*sin(2.3*q))
 clapper=(.05+.06*sin(13*q)*exp(-.41*q) if late else .51*cos(7.24*q)+.05*sin(4*q))
 # Camera looks up into the lip of the bell.
 R=turn(-.26-.49*p if not late else -.94+.63*p,.38*sin(2.78*p-.92),angle)
 focal=4.3-p*2.17 if not late else 2.28+p*1.48
 center=[.087*cos(t*2.86),-.68+.22*p if not late else -.36,focal]
 light=.88+.23*D.bump(t,T,.084)+.12*sin(2*t)
 def mesh(m,v,mode):
  # Position and normals in camera space.
  m=m@R+center
  s=f/(m[:,:,2]+1e-5)
  X=xyz(W*.5+s*m[:,:,0],H*.5+s*m[:,:,1],m[:,:,2])
  n=np.cross(np.gradient(m,axis=1),np.gradient(m,axis=0));n/=np.maximum(np.linalg.norm(n,axis=-1,keepdims=True),1e-6)
  scene.draw(X,v,n,mode,light)
 def lathe(profile,mode,Z=None):
  a=np.linspace(0,2*pi,171)[None,:];h,r=np.array(profile).T[:,:,None]
  m=xyz(r*np.cos(a),h,r*np.sin(a))
  if Z is not None:m=(m-[0,.12,0])@turn(z=Z)+[0,.12,0]
  mesh(m,xyz(a/(2*pi),h),mode)
 profile=[(0,.008),(.025,.202),(.056,.31),(.088,.37),(.144,.405),(.28,.437),(.53,.488),(.72,.54),(.793,.567),(.799,.587),(.83,.593),(.84,.583),(.94,.637),(1.04,.717),(1.105,.799),(1.112,.837),(1.14,.858),(1.175,.856),(1.181,.80)]
 lathe(profile,1);lathe([(1.181,.80),(1.136,.77),(1.01,.626),(.82,.532),(.31,.359),(.16,.284),(.1,.001)],2)
 a,b=np.meshgrid(np.linspace(0,2*pi,88),np.linspace(0,2*pi,20))
 r=.159+.039*np.cos(b);mesh(xyz(r*np.cos(a),r*np.sin(a)-.112,.039*np.sin(b)),xyz(a,b),3)
 lathe([(-16,.035),(-.25,.035)],4)
 lathe([(.1,.033),(1.058,.032)],4,clapper)
 lathe([(1.058+.137*sin(x),.004+.135*cos(x)) for x in np.linspace(-pi/2,pi/2,32)],3,clapper)
 D.fx(dst,t,23 if late else 11,p,0)
 bloom=cv.GaussianBlur(cv.subtract(cv.resize(dst,(W//5,H//5)),(136,144,154)),(17,17),3.4)
 cv.addWeighted(dst,1,cv.resize(bloom,(W,H)),.74,0,dst)
 return dst
if __name__=='__main__':
 cv.imwrite('v3/prop.jpg',np.hstack([macro(t,p,t>10) for t,p in [(2.9,.03),(4.2,.5),(5.44,.96),(73.42,.44)]]))
