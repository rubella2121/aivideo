from props import *
from functools import lru_cache
@lru_cache(maxsize=48)
def limb(profile,thick):
 y,a,b=np.array(profile).T
 order=np.linspace(y.min(),y.max(),1+int((y.max()-y.min())/3))
 x0=PCH(y,a)(order)[:,None];x1=PCH(y,b)(order)[:,None]
 ang=np.linspace(-1.51,1.51,27)
 u=(x0+x1)*.5+np.sin(ang)*(x1-x0)*.5
 d=(x1-x0)*np.cos(ang)*thick
 return xyz(u,order[:,None]),d
def rigged(t,p,scene):
 sky=D.plate(8)
 # Geometry is projected from floor level. Camera orbits the space between the two principals.
 focus,zoom,cy,theta=[(727-39*p,1.28+.64*p,908-101*p,.11-.21*p),(318-16*p,1.51+.37*p,852,.14-.29*p),(556-55*p,1.05+.33*p,868,-.21+.44*p),(452+29*p,1.38+1.16*p,858,.125-.20*p)][scene]
 scl=zoom*W/941
 floor=round(H*.5+(1190-cy)*scl)
 h0=max(0,min(floor,round(floor-451*scl)))
 dst=np.zeros((H,W,3),np.uint8)
 M=np.array([[933/W,0,round(theta*208)],[0,640/max(h0,1),-5]])
 dst[:h0]=cv.warpAffine(sky[:730],M,(W,h0),flags=cv.INTER_LINEAR|cv.WARP_INVERSE_MAP,borderMode=cv.BORDER_REFLECT)
 # horizon and the distant ranks
 xx=np.linspace(0,1,W)
 if h0<min(floor,H):
  section=sky[737:1178,830:940]; q=np.linspace(0,1,min(floor,H)-h0)[:,None]
  a=(1.2*np.cos(71*q+.5*t)+.83*np.cos(231*q-2*t))
  U=np.broadcast_to((1099*xx+theta*262)[None,:],(len(q),W))
  V=442*q+(9*a+6*np.sin(171*q+17*xx-2.1*t))*q**2
  dst[h0:h0+len(q)]=cv.remap(section,U.astype('f'),V.astype('f'),cv.INTER_LINEAR,borderMode=cv.BORDER_REFLECT_101)
  if h0>8:
   strip=dst[h0-6:min(floor,H,h0+8)];cv.GaussianBlur(strip,(9,9),3,strip)
 r=Raster(dst,8)
 def proj(a):
  x,y,z=a.transpose(2,0,1)
  z2=(-np.sin(theta)*(x-focus)+np.cos(theta)*z)
  x2=np.cos(theta)*(x-focus)+np.sin(theta)*z
  sc=scl*1460/(1460+z2)
  return xyz(W*.5+x2*sc,floor+(y-1190)*sc+z2*.054*scl,z2)
 def part(pts,bias,thick=.34,rot=None,offset=(0,0,0),motion=None,faint=1.0):
  uv,d=limb(tuple(pts),thick)
  pose=xyz(uv[:,:,0],uv[:,:,1],bias-d)
  if motion:motion(pose)
  if rot:
   for x,y,angle in rot:
    anchor=[x,y,bias];pose=(pose-anchor)@turn(z=angle)+anchor
  pos=proj(pose+offset)
  side=np.linspace(-1,1,d.shape[1])
  highlights=27*np.abs(side)**9
  lit=xyz(1-.13*np.sin(side*2+theta)+.07*np.sin(.08*d+t),highlights+0*d,8*np.sin(4*t)+4*np.cos(7*side))
  r.draw(pos,uv,lit*faint)
 # Keeper's independent forearm, robe, wind-blown hair and profile.
 if scene!=0:
  dx=-37+43*p if scene==1 else -6+10*p
  dy=6*sin(3*t)
  def robe(a):
   x,y,z=a.transpose(2,0,1)
   x+=dx+(4+11*np.cos(y*.027+5*t))*np.clip((y-868)/300,0,1)
   z+=np.sin(y*.010+x*.032+t*3)*8
  def hair(a):
   x,y,z=a.transpose(2,0,1)
   y+=dy+(np.sin(t*4+x*.025)+.54*np.sin(t*7+x*.085))*(265-x)*.08
   x+=dx+9*np.cos(y*.041+t*5)
  part([(760,274,282),(803,257,312),(912,235,374),(1010,132,351),(1124,61,329),(1178,85,325),(1189,172,304)],33,.24,motion=robe)
  part([(684,258,282),(690,240,296),(712,162,285),(726,88,278),(746,156,275),(778,109,270),(802,125,262),(824,78,258),(849,125,247),(872,150,224),(893,134,165)],23,.11,motion=hair)
  for k in range(21):
   u=np.linspace(0,1,38)[:,None];v=np.linspace(-1,1,4)
   X=266-u*(111+124*D.P[k,1])+dx
   Y=715+k*3+dy+u*((k-9)*8.1+19*np.sin(6*u+3.7*t+k*.74)+11*np.sin(11*u+t*5))+v*(1.4-u)
   geo=proj(xyz(X,Y,-6+7*np.sin(5*u+k)))
   shade=xyz(1+.23*v+u*0,.16*v+12,0*u)
   r.draw(geo,xyz(266-40*u+v*.51,694+34*u+k%14),shade)
  part([(684,262,288),(691,248,295),(708,252,302),(714,252,304),(720,250,311),(723,244,307),(725,243,309),(730,239,309),(739,238,308),(743,254,292),(761,254,294),(786,264,302)],-6,.36,[(271,743,-.14+.18*p+.044*sin(t*3))],(dx,dy,0))
  a=.63*(1-D.smooth(p)) if scene==1 else .12*(1-p)
  part([(783,280,292),(811,268,322),(828,274,368),(864,285,383),(947,276,366),(1010,204,341),(1130,81,280),(1178,97,190)],-5,.24,[(291,804,a*.32)],(dx,dy,0))
  part([(823,410,424),(826,404,435),(830,358,412),(833,345,436),(835,345,456),(838,345,449),(840,345,438),(843,354,420),(847,368,377)],-28,.41,[(292,806,a)],(dx,dy,0))
  part([(1160,303,318),(1177,296,333),(1187,295,350),(1190,306,345)],5,offset=(dx,0,0))
 if scene!=1:
  # One weight-bearing leg, one recovery step. Solve the knee from two fixed length links.
  if scene==0:
   s=D.smooth(p);dx=94-122*s;dy=7*sin(2*pi*p)+13*(1-p)
  elif scene==2:
   s=D.smooth(p);dx=127-116*s;dy=8*sin(2*pi*p)
  else:
   s=1;dx=11-36*D.smooth(p);dy=4*sin(t*4)
  def cape(a):
   X,Y,Z=a.transpose(2,0,1)
   q=np.clip((Y-775)/130,0,1);Y+=q*26*np.sin(.043*X+t*6);X+=q*23*np.sin(Y*.033+t*4);Z+=q*38*cos(t*4)
  part([(744,666,690),(770,646,717),(817,681,742),(846,710,764),(876,706,789),(901,716,774),(932,742,754)],43,.23,offset=(dx,dy,0),motion=cape)
  # rear leg pushes off at the end of the step
  def rear(a):
   X,Y,Z=a.transpose(2,0,1)
   X+=np.interp(Y,[950,1057,1147,1183],[dx,dx*.52-31*(1-s),11*s-12,0])
   Y+=np.interp(Y,[950,1057,1147,1183],[dy,9-8*s,18-9*s,8])
  part([(941,674,700),(991,667,707),(1043,672,730),(1082,710,752),(1100,729,754),(1133,755,787),(1148,764,786),(1175,759,772),(1183,750,761)],17,.38,motion=rear)
  hip=np.array([660+dx,958+dy])
  ankle=np.array([641+min(0,dx)+91*(1-s),1171-58*sin(pi*s)])
  vec=ankle-hip
  knee=(ankle+hip)*.5+np.array([-vec[1],vec[0]])/np.linalg.norm(vec)*np.sqrt(max(0,115**2-np.linalg.norm(vec)**2/4))
  def legg(a):
   X,Y,Z=a.transpose(2,0,1)
   dY=np.interp(Y,[958,1060,1171],[hip[1]-958,knee[1]-1060,ankle[1]-1171])
   X+=np.interp(Y,[958,1060,1171],[hip[0]-660,knee[0]-644,ankle[0]-641]);Y+=dY
  part([(926,644,676),(971,627,679),(1047,620,673),(1094,622,666),(1109,625,659),(1113,629,650),(1142,627,645),(1168,619,641),(1180,598,642),(1187,581,644),(1191,578,641)],-10,.4,motion=legg)
  arm=-.93*(1-s) if scene!=0 else -1.13+.077*sin(t*3)
  part([(799,625,633),(816,608,631),(829,581,629),(840,555,627),(851,571,618),(867,588,600)],9,.34,[(633,811,arm)],(dx,dy,0))
  part([(812,484,496),(818,481,511),(822,498,522),(827,489,577),(835,505,589),(841,536,590),(853,564,589)],7,.22,[(633,811,arm)],(dx,dy,0))
  part([(741,659,692),(762,641,714),(793,630,682),(843,626,692),(884,635,689),(934,624,685),(955,619,680),(974,653,675)],-8,.30,offset=(dx,dy,0))
  part([(672,648,670),(681,632,689),(693,626,696),(706,629,695),(713,626,702),(717,623,698),(720,628,698),(734,630,692),(738,638,678),(755,654,671)],-14,.39,[(662,743,.18-.27*s-.08*sin(t*3))],(dx,dy,0))
  part([(773,681,692),(804,668,711),(859,685,717),(873,683,722),(886,690,712),(933,684,699),(958,676,698),(980,680,699),(986,686,694)],-59,.46,[(690,795,.055*sin(5*t)+.021)],(dx,dy,0))
 if floor<H:r.L(dst.ctypes.data,W,H,floor,t,p,1)
 # Project several pressure fronts on the water around feet.
 for j,x in enumerate(([649+dx,756+dx] if scene!=1 else [])+([312] if scene!=0 else [])):
  px,py,_=proj(np.array([[[x,1190,0]]]))[0,0]
  for k in range(5):
   a=(t*.76+k/5+j*.31)%1
   cv.ellipse(dst,(int(px),int(py)),(int((6+a*181)*scl),int((1+13*a)*scl)),0,7+k*9,320,(110,91,85),1,cv.LINE_AA)
 flare=np.zeros((H//4,W//4,3),np.uint8)
 for L in [56,23,9,3]:
  x0=round(W*(.5+.28*sin(t*.67))/4);y0=h0//4
  cv.ellipse(flare,(x0,y0),(L*4,L//2),0,0,360,(260//L*3,240//L*3,210//L*3),-1,cv.LINE_AA)
 cv.add(dst,cv.resize(cv.GaussianBlur(flare,(17,17),3.5),(W,H)),dst)
 D.fx(dst,t,8,p,0)
 return dst
if __name__=='__main__':
 for s in [0,1]:
  cv.imwrite('v3/lake%d.jpg'%s,np.vstack([np.hstack([rigged(54+p,p,k) for p in [0,.33,.77,1.]]) for k in [s*2,s*2+1]]))
