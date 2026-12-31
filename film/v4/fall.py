from body import *
@lru_cache(maxsize=1)
def battlefield():
 src=plate(13)
 # Reconstruct the distant burning ridge, slope and foreground from their own materials.
 a=src[:313,:198]
 b=np.hstack((a[:,::-1],a,a[:,::-1],a))
 b[287:313]=b[287:313].copy()
 d=cv.resize(src[388:497,:43],(157,354))
 dirt=np.hstack([d,d[:,::-1]]*3)[:,:b.shape[1]]
 grass=cv.resize(src[825:,:],(b.shape[1],402))
 g=np.vstack([b,dirt,grass])
 rng=np.random.default_rng(43)
 h,w=g.shape[:2]
 noise=sum(k*cv.resize(rng.normal(size=(i,i)).astype('f'),(w,h),interpolation=cv.INTER_CUBIC) for i,k in [(13,14),(39,11),(92,6),(240,4)])
 y,x=np.mgrid[:h,:w].astype('f')
 g=cv.remap(g,x+noise*1.15,y+noise*.46,cv.INTER_LINEAR,borderMode=cv.BORDER_REFLECT_101)
 g=cv.GaussianBlur(g,(15,15),4)
 d=np.exp(-np.square((y-470)/260))[:,:,None]
 return np.clip(g+noise[:,:,None]*d+np.array([-20,-15,12])*d,0,255).astype('uint8')
def fall(p):
 t=p*1.38
 arrival=S((p-.32)/.68)
 pulse=B(p,.05,.078)+.7*B(p,.47,.068)
 rot0=.14-.26*p
 dst=backdrop(battlefield(),400+92*p,464+88*p*p,1.064+.12*p,rot0)
 cv.convertScaleAbs(dst,dst,.95+.10*pulse,3)
 pos=.48*p+.52*p**2
 # The camera pitches as he falls past it. Torso and head rotate on different axes.
 stage=Stage(dst,13,(292+27*p,417+155*p*p,1.016+.25*p+.15*p**3,rot0),1120)
 stage.light=.34*pulse
 body=M(-83+94*p,-143+244*p*p,421-444*pos,a=.14*(1-p),b=.38*(1-p)-.1,c=-.51*(1-p)+.13*p,pivot=(270,432,0))
 torso=body@rot(224,463,-.16*(1-pos))
 def scarf(N):
  x,y,z=N.transpose(2,0,1)
  q=np.clip((385-x)/205,0,1)
  y+=q*(29*np.sin(x*.041+t*11)+21*np.sin(x*.069+t*16)+36*np.cos(t*8))
  z+=q*49*np.sin(t*8+.02*x);x+=q*19*np.cos(t*6)
 part=stage.part
 part([(176,256,271),(218,259,293),(292,254,323),(349,267,367),(424,333,396)],body,9,45,.05,True,scarf,.89)
 part([(226,159,163),(286,168,181),(346,238,266),(392,331,363)],body,9,50,.05,True,scarf)
 part([(17,366,391),(31,342,394),(62,333,389),(82,320,396),(125,362,469),(175,353,489),(230,341,483)],body@rot(183,419,.49*cos(t*3.9)-.12),7,44,.24,True)
 part([(63,519,556),(93,485,545),(148,465,504),(217,417,469)],body@rot(184,451,-.32*cos(t*3.9)),6,66,.23,True)
 part([(438,454,539),(484,445,532),(520,453,516),(573,491,520),(604,501,528),(625,493,545),(642,501,544),(658,526,534)],body@rot(481,468,-.98*(1-arrival)+.09),8,78,.18)
 part([(338,239,366),(364,177,440),(407,152,514),(485,175,538),(534,208,504),(578,259,440),(620,316,404),(657,298,337)],torso,4,13,.155)
 # Collar and jaw
 part([(365,354,408),(395,343,523),(422,388,538),(463,396,523),(500,405,514),(528,436,471)],torso,2,-10,.2)
 neck=body@rot(413,390,-.13+.23*pos,b=-.26+.35*p,c=.29*arrival)
 def hair(v):
  x,y,z=v.transpose(2,0,1);q=np.clip((305-y)/91,0,1);x+=q*16*np.cos(.062*y+14*t);y+=q*15*np.sin(x*.071+t*21)
 part([(214,396,442),(231,363,476),(255,348,499),(269,321,510),(301,320,521),(338,330,515),(358,346,504),(380,391,507),(397,411,484),(406,437,478)],neck,1,-26,.18,False,hair)
 # Shoulder, elbow, wrist and five separate fingers accelerate towards the lens.
 upper=body@rot(302,440,-.68*(1-arrival)+.082,b=.19*(1-arrival),c=-.21*(1-p))
 part([(369,270,335),(393,238,372),(424,213,382),(470,211,367),(505,168,353),(550,160,331),(577,202,299),(609,244,285)],upper,0,-24,.19)
 elbow=upper@rot(240,525,.78*(1-S(p*1.6))-.09,c=-.45*p,b=.13)
 part([(507,236,275),(522,207,302),(561,166,289),(605,139,261),(659,109,253),(686,120,249)],elbow,-1,-51,.205)
 palm=elbow@rot(194,631,.25-.38*p,c=-.44+.53*p,z=-51)
 part([(616,163,228),(643,132,237),(662,90,254),(679,69,267),(704,63,259),(721,74,251),(737,105,144)],palm,-2,-72,.147)
 for pts,u,v,amount in [
 ([(8,724,732),(17,716,743),(44,690,727),(76,670,712),(105,666,694)],86,693,-.43),
 ([(24,783,795),(39,765,795),(65,724,769),(90,704,742),(118,694,710)],97,716,-.26),
 ([(103,763,777),(117,735,782),(142,683,768),(162,670,719),(184,665,692)],152,689,-.14),
 ([(202,659,677),(226,666,726),(247,674,770),(274,699,762),(284,734,749)],233,687,.37),
 ([(235,704,721),(267,708,749),(303,732,763),(351,755,792),(382,782,791)],261,728,.61)]:
  bend=(1-S((p-.25)/.68))
  part(pts,palm@rot(u,v,amount*bend,b=.34*bend,c=.33*bend,z=-76),-3,-76,.29,True)
 # Foreground clods arc, then fall. Their angular velocity is independent of the camera.
 for u,v,d,ang,r,k,l,w in D.P[:170]:
  age=t*.76+k*.43
  X=W*(.45+(u-.5)*(.85+1.9*age));Y=H*(.51+(v-.54)*(.53+age)-age*(1.2*d)+.81*age**2)
  R=W*(.00095+.005*r**3)*(1+age)
  if not (0<X<W and 0<Y<H) or (.22*W<X<.84*W and .17*H<Y<.62*H and l<.86):continue
  cv.ellipse(dst,(int(X),int(Y)),(int(R),int(.52*R)),int(ang*360+t*(250+460*k)),0,360,(19+25*w,21+26*w,30+34*w),-1,cv.LINE_AA)
  cv.line(dst,(int(X),int(Y-.61*R)),(int(X+R*.44),int(Y-.54*R)),(69,121,215),1,cv.LINE_AA)
 D.fx(dst,t,15,p,0)
 # Each blade at a random distance reacts to the air pushed ahead of the body.
 for u,v,z,angle,q,d in D.P[271:575,:6]:
  x=-.17+u*1.51-.13*p*z
  y=1+v*.17
  h=(.09+.29*d)*(.71+z*.43)
  a=.32+.37*q+.22*sin(7*t+5*u)+.24*B(p,.94,.078)
  w=.002+.010*z*z
  def g(u,v):return (int(u*W),int(v*H))
  xy=np.array([g(x-w,y),g(x+.29*a*h-w*.75,y-.54*h),g(x+a*h,y-h),g(x+.29*a*h+w*.75,y-.54*h),g(x+w,y)],np.int32)
  cv.fillConvexPoly(dst,xy,(9+27*q,16+42*q,23+53*q),cv.LINE_AA)
  cv.line(dst,tuple(xy[1]),tuple(xy[2]),(22+q*77,44+q*91,72+q*127),1,cv.LINE_AA)
 bloom(dst,.49+.5*pulse,123)
 if p>.9:cv.blur(dst,(3,int(19*S((p-.9)/.1))*2+1),dst)
 return dst
if __name__=='__main__':test(fall,'fall',np.linspace(0,.986,10))
