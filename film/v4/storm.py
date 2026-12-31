from body import *
from math import atan2
@lru_cache(maxsize=2)
def materials(attack):
 im=plate(21)
 r=im[:270].copy() if not attack else cv.resize(plate(9)[:106,0:295],(565,270))
 # cloud detail at three turbulent scales
 return r,im[198:789,415:565],im[812:1003]
def tempest(p,t,cam,attack=False):
 cloud,crest,rock=materials(attack)
 cx,cy,s,a=cam
 dX,dY=np.meshgrid(np.linspace(-282.5,282.5,W//3),np.linspace(-501.5,501.5,H//3))
 u=cx+(dX*cos(a)+dY*sin(a))/s;v=cy+(dY*cos(a)-dX*sin(a))/s
 f=.4 if attack else 1.
 def surf(src,x,y):
  return cv.remap(src,cv.resize(x.astype('f'),(W,H)),cv.resize(y.astype('f'),(W,H)),cv.INTER_LINEAR,borderMode=cv.BORDER_REFLECT_101)
 x=282+(u-282)*.70+31*p+17*np.sin(.007*v-t*1.8)
 y=15+v*.47+19*p+4*np.sin(.018*x+.9*t)
 sky=surf(cloud,x,y)
 # Breaking waves separate along the causeway. The trough is behind the actor.
 w=(u-300-11*np.sin(v*.016+t))
 dx=abs(w)+5*np.sin(v*.012+3*t)
 z=v-(645-(dx*.98)+58*sin(p*6)-199*S(p)) if not attack else v-(828-dx*.96+53*np.cos(t*5+u*.017))
 crestline=z-26*np.sin(w*.047+p*4)-13*np.cos(w*.088+p*3)+5*np.sin(w*.32+t*4)
 q=(dx+.23*z+53*np.sin(w*.009+t))
 if attack:q+=121
 ux=q*.51+7*np.sin(z*.038+t*5)+3*np.sin(z*.081+t*10)+13*np.sin(w*.022+t*2)
 uy=43*np.sin(u*.015+t)+v*.93+98*t*f+10*np.sin(w*.03+5*t)+2*np.sin(w*.19+8*t)+25*np.sin(w*.011+t)
 sea=surf(crest,ux,uy)
 edge=np.exp(-(crestline/32)**2)
 alpha=cv.resize(np.clip(crestline*.041+.6,0,1).astype('f'),(W,H))
 dst=cv.blendLinear(sky,sea,1-alpha,alpha)
 cv.add(dst,cv.resize(xyz(edge*164,edge*157,edge*132).astype('uint8'),(W,H)),dst)
 if not attack:
  floor=797+(.043-.06*p)*w
  dx=u+15*sin(p*2)+4*np.sin(.15*v+6*t)*np.clip((v-824)/138,0,1)
  dy=(v-789)*(1-.103*p)
  rocks=surf(rock,dx,dy)
  top=cv.resize((v>floor+3*np.sin(u*.12)).astype('uint8'),(W,H),interpolation=cv.INTER_NEAREST)
  cv.copyTo(rocks,top,dst)
 return dst
def spray(dst,stage,point,t,z,amp,n=194):
 if t<-.06 or t>1.21:return
 x,y=point
 for a,b,c,d,k,j,e,g in D.P[:n]:
  dt=t-.114*d
  if dt<0:continue
  fall=365*dt**2
  vel=amp*(.16+.84*b)
  Y=y+fall-315*vel*dt*(.67+.5*g)
  X=x+cos(2*pi*a)*vel*(1-exp(-3*dt))*182
  if Y>y+5:continue
  Z=z+sin(2*pi*a)*vel*(1-exp(-3*dt))*122
  pos=stage.project(np.array([[[X,Y,Z]]]))[0,0]
  size=round(1+c**4*.0034*W)
  x1,y1=pos[:2].astype(int)
  if x1<0 or x1>=W or y1<0 or y1>=H:continue
  L=1.5*k+.41;angle=atan2(Y-y,X-x)
  color=tuple(round((.52+.48*j)*val) for val in (247,245,222))
  cv.line(dst,(x1,y1),(int(x1+L*size*cos(angle)),int(y1+size*L*sin(angle))),color,size,cv.LINE_AA)
def entry(p):
 t=61.41667+2.125*p
 q=S((p-.016)/.56); settle=B(p,.616,.075)
 pan=S((p-.04)*1.14)
 # Close on the hammer as the leading boot passes, then crane up to his face.
 shake=13*B(t,62.704,.084)+18*B(t,61.458,.087)
 cam=(253+26*pan+shake*sin(148*t),606-143*pan+shake*cos(120*t),1.374-.431*pan+.42*S((p-.74)/.26),-.064+.109*pan)
 dst=tempest(p,t,cam)
 st=Stage(dst,21,cam,1290)
 L=B(t,61.455,.061)*1.75+B(t,61.71,.06)*.62+B(t,62.70,.08)*.33+B(t,63.215,.07)*1.17
 st.light=L
 st.atm=.84+.22*q
 limb=st.part
 lean=1-q
 root=M(26*lean,8*lean+14*settle,55*lean,c=-.059*lean+.024*settle,b=-.14*lean,pivot=(295,517,0))
 back=root@rot(300,518,.09*lean-.07*S(p),b=.11*sin(p*4.6))
 def kinematic(hip,knee,ankle,start,end):
  d=ankle-hip
  H=np.linalg.norm(d[:2])
  right=-1 if hip[0]<300 else 1
  K=(hip+ankle)/2+[right*np.sqrt(max(0,136**2-H**2/4))*.24,0,-96*lean-32*settle]
  def bone(a,b,x,y):
   phi=atan2((b-a)[1],(b-a)[0])-atan2(y[1]-x[1],y[0]-x[0])
   m=M(*(a-np.r_[x,0]),c=phi,pivot=(*x,0))
   def move(v):
    u=np.clip(((v[:,:,0]-x[0])*(y[0]-x[0])+(v[:,:,1]-x[1])*(y[1]-x[1]))/np.sum((y-x)**2),0,1)
    v[:]+=u[:,:,None]*((b-tr(m,np.r_[y,0]))@m[:3,:3])
   return m,move
  return bone(hip,K,start,knee),bone(K,ankle,knee,end)
 def leg(front):
  if front:
   start=np.array([255,534]);kn=np.array([231,661]);end=np.array([203,781])
   flight=sin(pi*q)
   ankle=np.array([203+48*lean-21*flight,780-82*flight-2*lean,75*lean-117*flight-12])
   thigh=[(498,235,269),(560,214,288),(614,200,281),(657,200,274),(683,216,252)]
   calf=[(645,210,249),(661,195,261),(686,189,255),(719,188,240),(749,185,232),(784,179,224)]
   boot=[(763,195,220),(779,179,230),(793,172,231),(805,171,230),(810,187,212)]
   order=3
  else:
   start=np.array([335,539]);kn=np.array([338,674]);end=np.array([351,778])
   ankle=np.array([352,779,5])
   thigh=[(517,325,347),(551,302,368),(605,288,376),(658,297,383),(685,313,365)]
   calf=[(666,316,362),(687,307,369),(709,309,368),(745,322,368),(789,329,375)]
   boot=[(761,334,360),(777,326,373),(794,324,409),(803,324,412),(808,359,396)]
   order=6
  hip=tr(root,np.r_[start,0])
  (u,v),(a,b)=kinematic(hip,kn,ankle,start,end)
  limb(thigh,u,order,0,.33,False,v);limb(calf,a,order-.2,0,.31,False,b)
  angle=.23*sin(2*pi*q)*front
  limb(boot,M(*(ankle-np.r_[end,0]),c=angle,pivot=(*end,0)),order-.4,0,.2)
 leg(False);leg(True)
 def leather(v):
  x,y,z=v.transpose(2,0,1);k=np.clip((y-494)/119,0,1);x+=k*(11*np.sin(.06*x+4*t)+8*sin(7*t));z+=k*12*np.cos(x*.05+4*t)
 limb([(416,239,339),(459,227,359),(501,218,366),(550,209,371),(575,203,376),(589,213,360)],root,1,0,.19,False,leather)
 limb([(337,258,307),(355,221,338),(383,205,363),(416,216,350),(459,227,359),(485,228,360)],back,0,2,.245)
 free=back@rot(349,386,-.153*lean-.12*sin(p*4),b=-.4*lean)
 limb([(354,333,345),(373,327,372),(412,345,393),(462,353,400),(488,368,401),(515,380,401),(546,388,409),(562,394,408),(575,391,398)],free,3,7,.23)
 # Shoulder and elbow lead. The heavy head of the hammer follows the wrist.
 a=back@rot(233,381,.16+.13*lean+.158*sin(p*7)-.077*settle,b=.27*lean)
 limb([(346,231,241),(360,201,255),(388,192,249),(421,190,231),(468,178,207),(484,181,198)],a,-1,-2,.28)
 e=a@rot(194,462,-.077*lean+.13*sin(7*p+.4)+.069*settle,b=.29*lean)
 limb([(425,197,213),(456,177,213),(478,174,205),(517,170,191),(531,173,189)],e,-1.5,-5,.28)
 w=e@rot(183,534,-.22*lean-.15*sin(7*p+.34)+.088*B(p,.69,.13))
 limb([(518,181,194),(541,176,190),(561,174,188),(604,154,175),(630,140,164)],w,-2,-4,.36)
 limb([(586,131,140),(601,115,166),(621,109,201),(653,96,194),(668,120,186),(686,151,167)],w,-2.5,-4,.20)
 limb([(516,173,187),(531,168,198),(542,165,199),(554,169,197),(561,171,180)],e,-3,-6,.25)
 neck=back@rot(288,349,-.09*lean+.022*sin(t*5),b=-.28+.28*p,c=.31*lean-.036*q)
 def wind(v):
  x,y,z=v.transpose(2,0,1)
  q=np.clip((x-306)/80,0,1); y+=q*(22*np.sin(x*.047+8*t)+4*np.sin(y*.22+8*t));x+=q*(6*sin(6*t)+7*np.sin(y*.2+t*6))
 limb([(294,306,326),(327,319,344),(354,336,353),(376,342,360),(391,359,367)],neck,2,6,.09,True,wind)
 limb([(281,282,297),(289,263,302),(309,246,315),(333,227,323),(343,258,321),(352,281,318),(372,299,316),(389,305,314)],neck,-4,-10,.21)
 for k in range(11):
  u=np.linspace(0,1,35)[:,None];v=np.linspace(-1,1,3)
  x=306+(63+34*D.P[k,0])*u
  y=304+2.6*k+u*(32+14*np.cos(u*7+5*t+k*.4)+9*np.sin(u*12+7*t))+v*(1.18-.85*u)
  pos=st.project(tr(neck,xyz(x,y,7)));pos[:,:,2]+=100
  st.r.draw(pos,xyz((283+12*u)*941/565,(323+k*.81+v)*1672/1003),xyz(1.+.35*v+0*y,9*v,5*v))
 spray(dst,st,(204,803),t-62.60,-20,1.23,191)
 return lightpost(dst,L,t,21,p,.83*B(p,0,.024)+.39*B(p,.606,.021)+.64*B(p,1,.035))
if __name__=='__main__':test(entry,'god',np.linspace(0,.99,10))
