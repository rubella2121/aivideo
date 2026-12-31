from props import *
from functools import lru_cache
import time
S=D.smooth; B=D.bump
def M(x=0,y=0,z=0,a=0,b=0,c=0,pivot=(0,0,0),scale=1):
 A=np.eye(4)
 A[:3,:3]=turn(a,b,c).T*scale
 A[:3,3]=np.array([x,y,z])+pivot-A[:3,:3]@pivot
 return A
def rot(x,y,a,b=0,c=0,z=0):
 return M(c=a,b=b,a=c,pivot=(x,y,z))
def tr(m,v):
 return v@m[:3,:3].T+m[:3,3]
@lru_cache(maxsize=100)
def shell(pts,thick,flip):
 # Circular cross-sections, with a ridge along the long axis of the limb.
 h,a,b=np.array(pts).T
 q=np.unique(np.r_[np.linspace(h[0],h[-1],int((h[-1]-h[0])/2)+4),h])[:,None]
 l=PCH(h,a)(q);r=PCH(h,b)(q)
 ang=np.linspace(-1.505,1.505,26)
 u=l+(r-l)*(.5+.5*np.sin(ang))
 d=thick*(r-l)*np.cos(ang)
 v=xyz(q,u,-d) if flip else xyz(u,q,-d)
 return v,v[:,:,:2]*[941/565,1672/1003],ang
class Stage:
 def __init__(self,dst,i,camera=(282,502,1,0),lens=936):
  self.r=Raster(dst,i)
  self.lens=lens
  self.cx,self.cy,self.s,self.rot=camera
  self.s*=W/565
  self.light=0.
  self.atm=1.
 def project(self,v):
  x,y,z=v.transpose(2,0,1)
  x=x-self.cx;y=y-self.cy
  s=self.s*self.lens/np.maximum(50,self.lens+z)
  c=cos(self.rot);a=sin(self.rot)
  return xyz(W*.5+s*(x*c-y*a),H*.5+s*(y*c+x*a),z)
 def part(self,pts,m,order,depth=0,thick=.26,flip=False,flex=None,light=1.,edge=1):
  # A local reference camera supplies the UVs. Project each posed cross-section
  # from the moving shot camera after bending and rotating its parent joints.
  v,uv,ang=shell(tuple(pts),thick,flip)
  a=v.copy()
  a[:,:,2]+=depth
  if flex:flex(a)
  pose=tr(m,a)
  pos=self.project(pose)
  pos[:,:,2]=order*600+pose[:,:,2]
  side=np.sin(ang)
  l=self.light
  rim=(14+56*l)*edge*np.power(abs(side),12)
  diffuse=(1-.07*side+.13*l+.11*side*m[0,2])*light*self.atm
  normal=xyz(diffuse+pos[:,:,2]*0,rim+6*l,rim*(-.3))
  self.r.draw(pos,uv,normal)
 def ground(self,im):
  return self.r.depth<9900
def plate(i):
 return cv.resize(D.plate(i),(565,1003),interpolation=cv.INTER_AREA if D.plate(i).shape[1]>565 else cv.INTER_CUBIC)
def backdrop(tex,cx,cy,scale,rotation=0,shift=(0,0)):
 a=cos(rotation)*scale*W/565;b=sin(rotation)*scale*W/565
 h,w=tex.shape[:2]
 return cv.warpAffine(tex,np.array([[a,-b,W*.5-cx*a+cy*b+shift[0]],[b,a,H*.5-cx*b-cy*a+shift[1]]]),(W,H),flags=cv.INTER_LINEAR,borderMode=cv.BORDER_REFLECT_101)
def bloom(im,amount,cut=135):
 blur=cv.resize(im,(W//5,H//5),interpolation=cv.INTER_AREA)
 blur=cv.GaussianBlur(cv.subtract(blur,(cut,cut,cut)),(19,19),3.75)
 cv.addWeighted(im,1,cv.resize(blur,(W,H)),amount,0,im)
def lightpost(dst,light,t,i,p,shake=0):
 if light>.01:cv.convertScaleAbs(dst,dst,1+light*.35,74*light)
 D.cx,D.cy,D.rot,D.z=470,835,0,1
 D.fx(dst,t,i,p,light)
 bloom(dst,.44+.66*light)
 if shake>0.002:cv.blur(dst,(3,1+int(29*shake)*2),dst)
 return dst
def test(draw,filename,phases):
 a=time.time()
 r=[]
 for p in phases:
  im=draw(p)
  r.append(cv.resize(im,(270,480),interpolation=cv.INTER_AREA))
 n=min(5,len(r))
 cv.imwrite('v4/'+filename+'.jpg',np.vstack([np.hstack(r[j:j+n]) for j in range(0,len(r),n)]),[1,96]);print(time.time()-a)
