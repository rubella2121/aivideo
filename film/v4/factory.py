from body import *
from math import atan2
def character(st,p):
 # Hip path in the plane of the aisle. The feet plant alternately on the wet floor.
 u=p*3.08
 hips=270+93*p-5*S((p-.86)/.14)
 y=690-3*sin(pi*u)**2+1.6*S((p-.89)/.11)
 root=M(hips-343,y-692,0)
 body=root@rot(343,690,.038*cos(pi*u)+.112*S((p-.63)/.35),b=.19*cos(pi*u))
 pose=st.part
 def leg(phase,x0,z,idx):
  k=int(phase//2)
  a=phase-2*k
  h=np.array([hips+(idx-1)*.8,y])
  boot=np.array([x0+62*k+62*S(a),754-7.5*max(0,sin(pi*a))])
  v=boot-h
  L=np.linalg.norm(v)
  knee=.5*(h+boot)+np.array([v[1],-v[0]])/L*np.sqrt(max(0,33.3**2-L*L*.25))
  def segment(q1,q2,base):
   a=q2-q1
   return M(q1[0]-348,q1[1]-base,z,c=-atan2(a[0],a[1]),pivot=(348,base,0),scale=np.linalg.norm(a)/(33 if base==692 else 29))
  pose([(685,344,350),(692,339,352),(704,341,352),(714,343,354),(720,343.3,354),(726,343.5,354),(730,345,352)],segment(h,knee,692),idx,0,.4,light=1.0 if idx<0 else .69)
  pose([(719,346,352),(724,343.6,354),(733,343,352),(743,343,351),(752,345,351),(757,345,349)],segment(knee,boot,725),idx-.1,0,.33,light=1.0 if idx<0 else .71)
  m=M(boot[0]-347,boot[1]-754,z,c=.56*B(a,.17,.2)-.23*B(a,.76,.18),pivot=(347,754,0))
  pose([(740,346,350),(748,344,350),(756,344,351),(762,342,360),(765,342,359),(766,351,356)],m,idx-.2,0,.15)
 leg(u,254,-1,-1);leg(u+1,223,3,4)
 swing=cos(pi*u)
 arm=body@rot(348,659,-.1-.37*swing-1.17*S((p-.67)/.29))
 pose([(654,335,342),(663,333,342),(675,329,336),(680,332,338),(688,333,337)],body@rot(337,660,-.52*swing-.14),3)
 pose([(650,344,352),(654,339,354),(664,335,355),(675,334,354),(686,335,354),(693,332,353),(697,333,349)],body,-2)
 head=body@rot(347,652,-.09-.24*S((p-.49)/.5)+.05*sin(pi*u),b=.15*sin(pi*u))
 pose([(632,345,351),(634,342,355),(638,339,357),(644,338,358),(649,341,355),(652,344,353),(656,346,350)],head,-3,.0,.28)
 pose([(656,348,353),(661,347,357),(674,348,357),(681,349,357),(685,350,356)],arm,-4)
 wrist=arm@rot(354,679,-.07+.13*sin(pi*u)-.46*S((p-.71)/.29))
 pose([(674,353,355),(678,350,357),(688,351,358),(697,353,359),(703,354,361),(710,356,359)],wrist,-5)
 pose([(703,356,359),(714,359,363),(721,361,366),(729,366,368)],wrist@rot(357,704,.25*sin(pi*(u-.3))),-4.8)
@lru_cache(maxsize=1)
def tiles():
 a=D.plate(6)
 floor=a[785:1156,398:502].copy()
 ceiling=a[:558,:].copy()
 return floor,ceiling
def factory(p,iswalk):
 # The camera tracks the mechanic, then pulls backwards past rows of chambers during the trial.
 if iswalk:
  t=5.58+1.36*p
  cx,cy,scale,roll=282+84*p,604+75*p,1.55+1.2*S(p),.021-.043*p
  travel=0.
 else:
  t=26.46+2.34*p
  cx,cy,scale,roll=288+11*sin(p*3),493-101*p,1.72-.80*p,.045-.058*p
  travel=5.55*S(p*.86+.11)
 dst=np.zeros((H,W,3),np.uint8)
 st=Stage(dst,6,(cx,cy,scale,roll),850)
 # Use an optical axis through the vanishing point.
 vp=330
 def project(v):
  x,y,z=v.transpose(2,0,1)
  q=850/(850+z)
  U=282+(x-282)*q-cx;V=vp+(y-vp)*q-cy
  a=scale*W/565
  return xyz(W*.5+a*(U*cos(roll)-V*sin(roll)),H*.5+a*(U*sin(roll)+V*cos(roll)),z)
 st.project=project
 floor,ceiling=tiles()
 # Project the far gantry and animate the specular streaks on the wet floor.
 u,v=np.meshgrid(np.linspace(-.1,1.1,W//4),np.linspace(-.06,1.06,H//4))
 dx=(u-.5)/1.2*565/scale;dy=(v-.5)/1.12*1003/scale
 x=cx+cos(roll)*dx+sin(roll)*dy;y=cy+cos(roll)*dy-sin(roll)*dx
 top=y<vp
 ax=(x-282)/(1.15+(abs(y-vp)/530)**1.4)*1.7+470
 ay=(y+12+4*sin(t*.7))*1.64 if iswalk else (y+259-52*p+3*sin(t*.7))*(532/(589-52*p))
 bx=66+(x-282)*.65+1.65*np.sin(y*.34+3*t)
 by=(y-546)*1.07+travel*126+1.27*np.cos(y*.84+t*4)
 def draw(src,m,n):
  return cv.remap(src,cv.resize(m.astype('f'),(W,H)),cv.resize(n.astype('f'),(W,H)),cv.INTER_LINEAR,borderMode=cv.BORDER_REFLECT_101)
 dst[:]=draw(floor,bx,by)
 ch=draw(ceiling,ax,ay)
 cv.copyTo(ch,cv.resize(top.astype('uint8'),(W,H),interpolation=cv.INTER_NEAREST),dst)
 # A bank of mist breaks the far edge of the floor and diffuses the skylight.
 mist=np.exp(-((y-vp)/41)**2) * (1.0-.32*np.clip(abs(x-282)/340,0,1))
 fog=cv.resize(mist.astype('f'),(W,H))
 dst[:]=cv.blendLinear(dst,np.full_like(dst,(211,187,154)),1-fog,fog)
 for side in (-1,1):
  for r in [112,117]:
   z=project(np.array([[[282+side*r,789,-500],[282+side*r,789,12900]]]))[0,:,:2]
   cv.line(dst,tuple(z[0].astype(int)),tuple(z[1].astype(int)),(38,86,112),max(1,int(W*.0018)),cv.LINE_AA)
 haze=np.zeros((H//4,W//4,3),'uint8')
 def glow(X,Y,Z,rx,ry,col):
  xx,yy,_=st.project(np.array([[[X,Y,Z]]]))[0,0]
  f=W*scale/565/4*850/(Z+850)
  if xx<-W*.6 or xx>1.6*W or yy<-.4*H or yy>1.4*H:return
  cv.ellipse(haze,(int(xx/4),int(yy/4)),(max(1,int(rx*f)),max(1,int(ry*f))),0,0,360,col,-1,cv.LINE_AA)
 # Parallel outer galleries, seen beyond the moving row in the foreground.
 for j in reversed(range(-4,23)):
  Z=355*(j+.685*travel)
  if Z<-450:continue
  for sign in [-1,1]:
   for aisle in (461,761,1030):
    y=np.linspace(449,781,27)[:,None]
    a=np.linspace(-1.46,1.46,15)
    x=282+sign*(aisle+53*np.sin(a))
    z=Z-52*np.cos(a)
    pos=project(xyz(x,y,z))
    if np.min(pos[:,:,0])>W or np.max(pos[:,:,0])<0:continue
    uv=xyz((463+46*np.sin(a))*941/565,y*1672/1003)
    fog=.76*(1-1/(1+.0008*max(0,Z)))
    lit=S((p-.44+.055*j-.045*sign)/.08) if not iswalk else 1
    tone=xyz((.52+.38*lit)*(1-fog)+0*x,215*fog+0*y,(-58*fog)+0*y)
    st.r.draw(pos,uv,tone)
    if j<6:
     glow(282+sign*(aisle-14),474,Z-51,6,8,(32,71,217))
 # A row is one spacing of cylinders. Lights fire from the back towards the camera.
 for j in reversed(range(-7,45)):
  Z=242*(j+travel)
  if Z<-366:continue
  y=np.linspace(444,789,61)[:,None]
  a=np.linspace(-1.54,1.54,26)
  r=np.interp(y,[442,454,477,505,535,682,713,753,789],[21,34,51,53,45,48,53,55,52])
  for sign in [-1,1]:
   z=Z-51*np.cos(a)
   x=282+sign*(179+r*np.sin(a))
   uv=xyz((463+r*.925*np.sin(a))*941/565,y*1672/1003)
   pos=project(xyz(x,y,z))
   if np.min(pos[:,:,0])>W or np.max(pos[:,:,0])<0:continue
   phase=1. if iswalk else S((p-.42+.053*j-.037*sign)/.085)
   tube=np.clip((y-520)/19,0,1)*np.clip((710-y)/30,0,1)
   brightness=.69+.28*phase-(1-phase)*tube*.37+.14*np.cos(a)
   mist=.64*(1-1/(1+.0004*max(0,Z)))
   light=xyz(brightness*(1-mist),mist*229+tube*phase*5+0*a,-mist*65+y*0)
   st.r.draw(pos,uv,light)
   if j>14:continue
   # Inverted column, attenuated by the wet floor
   if iswalk or j<5-travel:
    reflect=project(xyz(x+3*np.sin(y*.72+4*t),1578-y,z))
    st.r.draw(reflect,uv,light*[.41,.52,.32])
   glow(282+sign*166,484,Z-51,6,7,(27,55,245) if phase<.5 else (108,135,189))
   glow(282+sign*178,592,Z-49,27,81,tuple(int(i*phase) for i in (31,22,14)))
   if j<=5:
    glow(282+sign*153,876,Z-54,14,95,(10,17,35))
    for l in range(10):
     q=(l*.1+t*.61+j*.3)%1
     glow(282+sign*(186+10*sin(6*q+j*4)+54*q),446-q*62,Z,3+23*q,4+25*q,tuple(c*(1-q) for c in (92,86,74)))
 glow(281,330,0,240,13,(63,54,39))
 dst[:]=cv.convertScaleAbs(dst,alpha=.90,beta=1)
 if iswalk:
  # Render the actor in a separate depth buffer, then reflect that same pose.
  layer=np.zeros_like(dst)
  st.r=Raster(layer,6)
  character(st,p)
  mask=(st.r.depth<9900).astype(np.uint8)*255
  s=scale*W/565
  pivot=project(np.array([[[330,765,0]]]))[0,0,:2]
  A=np.array([[cos(2*roll),sin(2*roll)],[sin(2*roll),-cos(2*roll)]])
  block=np.column_stack((A,pivot-A@pivot))
  refl=cv.warpAffine(layer,block,(W,H))
  alpha=cv.GaussianBlur(cv.warpAffine(mask,block,(W,H)),(7,7),1.35)
  refl=cv.GaussianBlur(refl,(9,5),1.8)
  cv.copyTo(cv.addWeighted(dst,.31,refl,.53,0),alpha,dst)
  foot=project(np.array([[[269+90*p,765,0]]]))[0,0]
  dim=dst.copy()
  cv.ellipse(dim,(round(foot[0]-61*s),round(foot[1]+16*s)),(round(96*s),round(8*s)),-16,0,360,(14,14,16),-1)
  cv.addWeighted(dim,.44,dst,.56,0,dst)
  cv.copyTo(layer,mask,dst)
 cv.add(dst,cv.resize(cv.GaussianBlur(haze,(17,17),3.3),(W,H)),dst)
 D.fx(dst,t,6,p,0)
 bloom(dst,.53)
 if iswalk and p<.075:cv.convertScaleAbs(dst,dst,1,184*B(p,0,.046))
 return dst
def walk(p):return factory(p,True)
def hall(p):return factory(p,False)
if __name__=='__main__':
 test(walk,'walk',np.linspace(0,.99,10));test(hall,'hall',np.linspace(0,.99,5))
