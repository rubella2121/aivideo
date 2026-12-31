from body import *
from cable import points
def decree(p):
 t=41.625+p*47/24
 z=1.54-.321*(.42*p+.58*S(p));cx=457+12*p;cy=1035-34*p;rot0=-.015+.016*p;b=30.59+1.87*p
 dst=frame(7,t,b,(cx,cy,z,rot0),p,0)
 param=np.array([b,p,cx,cy,z,rot0,36*(p-.5),11*sin(1.6*t),0,0,1.031,t,0,1,0,0],dtype='f')
 coords=np.array([[291,176],[294,180],[190,519],[279,494],[373,519],[284,287],[283,641]],dtype='f')*[941/565,1672/1003]
 coords=coords.astype('f');points(coords.ctypes.data,len(coords),W,H,7,param.ctypes.data)
 m=C[round(t*240)+3]
 if m[0]>.03:
  center=tuple(np.round(coords[0]).astype(int));w=max(2,int(W*z*m[1]*.019))
  cv.ellipse(dst,center,(w,max(1,int(w*m[0]*.45))),20,0,360,(10,8,19),-1,cv.LINE_AA)
 r=Raster(dst,7)
 haze=np.zeros((H//2,W//2,3),'uint8')
 for i in [0,1,2]:
  hit=[42.2,42.6,43.0][i]
  q=S((t-hit+.47)/.47)
  if q<.001:continue
  dt=t-hit
  reach=coords[2+i]
  u,v=coords[5]*(1-q)+reach*q
  u+=(i-1)*sin(q*pi)*W*.055
  v-=sin(q*pi)*H*.048+W*(.008*sin(8*dt)+.005)*q
  # Each seal is a suspended brass orrery. Three gimbals stop in sequence.
  R=(.014+.067*q)*W*z/1.33
  bright=B(dt,.066,.084)
  spin=3.6*q-.86+1.32*dt
  def mesh(a,b,mode):
   n=np.cross(np.gradient(a,axis=1),np.gradient(a,axis=0));n/=np.maximum(np.linalg.norm(n,axis=-1,keepdims=True),1e-8)
   s=R*4.1/(a[:,:,2]+4.1)
   pos=xyz(a[:,:,0]*s+u,a[:,:,1]*s+v,a[:,:,2])
   r.draw(pos,b,n,mode,.99+.59*bright)
  lon,lat=np.meshgrid(np.linspace(0,2*pi,78),np.linspace(-pi*.5,pi*.5,39))
  orb=xyz(.55*np.cos(lon)*np.cos(lat),.55*np.sin(lat),.55*np.sin(lon)*np.cos(lat))@turn(.2,spin,.48)
  mesh(orb,xyz(lon/6.28,lat*.19),3)
  L,T=np.meshgrid(np.linspace(0,2*pi,123),np.linspace(0,2*pi,14))
  for k in range(3):
   rad=.68+.137*k
   v1=rad+.029*np.cos(T)
   circ=xyz(v1*np.cos(L),v1*np.sin(L),.027*np.sin(T))
   A=turn((.48+.86*k)+spin*(.23+.21*k),spin*1.41+k,dt+k*.53+.18*i)
   mesh(circ@A,xyz(L/6.28,T*.16),3)
   v0=xyz(.078*np.cos(lon)*np.cos(lat)+rad,.078*np.sin(lat),.078*np.sin(lon)*np.cos(lat))
   mesh(v0@turn(0,0,spin*2.6+k)@A,xyz(lon/6.28,lat*.15),3)
  sx=round(u*.5);sy=round(v*.5)
  fall=(1+.47*bright)*q
  hue=tuple(int(c*fall) for c in (19,81,198))
  cv.circle(haze,(sx,sy),round(R*.21),hue,-1,cv.LINE_AA)
  if q>.72:
   cv.ellipse(haze,(sx,sy),(int(.72*R),max(1,int(R*.028))),0,0,360,hue,-1,cv.LINE_AA)
  if dt>-.03:
   y0=int(coords[6,1]*.5)
   cv.line(haze,(sx,sy),(sx,y0),hue,2,cv.LINE_AA)
   for j in range(71):
    a,g,l,depth,fx=D.P[500+j,:5]
    y=int(y0+H*.13*a)
    x=int(sx+sin(t*18+y*.33)*W*.006+fx*5)
    if i==1 and y<.4*H:continue
    cv.line(haze,(x-int(g*W*.01),y),(x+int(g*W*.01),y),tuple(h*l for h in hue),1,cv.LINE_AA)
   for k in range(27):
    a,rnd,d=D.P[k*2,:3];pulse=(dt+.7*d)%1
    x=round(u+np.cos(6.28*a)*R*(.71+.91*pulse))
    y=round(v+np.sin(6.28*a)*R*(.71+.91*pulse)-pulse*.51*R)
    cv.circle(dst,(x,y),max(1,int(W*.0028*(1-pulse)*rnd)),(115,202,255),-1,cv.LINE_AA)
 b1=cv.GaussianBlur(haze,(21,21),4.9)
 cv.add(dst,cv.resize(cv.addWeighted(b1,1.06,haze,.23,0),(W,H)),dst)
 D.fx(dst,b,7,p,0)
 bloom(dst,.31,164)
 if p<.05:cv.convertScaleAbs(dst,dst,1,95*B(p,.005,.043))
 return dst
if __name__=='__main__':test(decree,'decree',np.linspace(0,.98,5))
