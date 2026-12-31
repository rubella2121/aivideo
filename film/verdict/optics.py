import cv2 as cv,numpy as np,math
from functools import lru_cache
sin,cos,exp=math.sin,math.cos,math.exp
def sat(t):return min(1.,max(0,t))
def interp(t):
 u=sat(t);return u*u*(3-2*u)
def hit(t,d):return exp(-((t/d)**2))
def grade(im,k,t):
    flash=sum(h*hit(t-a,b)for a,b,h in [
        (.072,.062,.21),(2.435,.047,.115),(5.055,.073,.278),(5.272,.081,.083),
        (12.212,.061,.398),(12.812,.14,.079),(15.42,.13,.055),(21.853,.08,.052),
        (29.442,.134,.549),(29.66,.071,.217),(32.25,.109,.107),(36.57,.09,.15),(38.79,.145,.115),(39.175,.072,.48)])
    x=np.arange(256,dtype='f')[:,None]/255
    strength=.067 if k in [2,9,11] else .032
    lut=(x+strength*np.sin((x-.44)*np.pi*2)*np.exp(-((x-.44)*3.5)**2))*.975+.007
    lut=lut*np.array([[1.011,1.,1.04]])+flash*np.array([[.893,.841,.717]])
    lut+=np.array([[.03,.009,-.007]])*np.exp(-x*5.43)
    if k in [6,7,8]:lut*=np.array([[1.081,1.02,1.015]])
    if k==13:lut*=.97+.032*sin(26*t)+.022*sin(33*t)
    if t>43.45:lut*=1-interp((t-43.45)/.64)
    return cv.LUT(im,np.uint8(np.clip(lut*255,0,255)).reshape(256,1,3))
@lru_cache(2)
def mesh(h,w):
 y,x=np.mgrid[0:h:3,0:w:3]
 return x.astype('f'),y.astype('f')
def project(im,z,k,t,f,cam,truck):
 h,w=im.shape[:2];x0,y0,zoom,r=map(float,cam)
 dx,dy=truck;angel=r*(math.pi/180)
 x,y=mesh(768,432)
 # Frustum. Depth is inverse distance. Reproject once with a smoothed z buffer.
 a=(x-214.5)*h/768/zoom;b=(y-382.5)*h/768/zoom
 X=a*cos(angel)-b*sin(angel);Y=a*sin(angel)+b*cos(angel)
 shock=.005*hit(t-5.17,.27)+.01*hit(t-12.26,.158)+.013*hit(t-29.59,.25)+.012*hit(t,.19)
 sx=(.0028+shock)*w*sin(6*t+1.04)*cos(21*t)
 sy=(.0031+shock)*h*sin(7.3*t)*cos(23*t)
 mx=max(X.max(),-X.min())+2;my=max(Y.max(),-Y.min())+2
 X+=max(mx,min(x0*w+sx,w-mx));Y+=max(my,min(y0*h+sy,h-my))
 depth=cv.remap(z,X,Y,cv.INTER_LINEAR,borderMode=cv.BORDER_REPLICATE)
 dz=cv.GaussianBlur(depth,(11,11),3)
 shift=(dz-.42)*(f-.5)
 X+=shift*(dx+(.21 if k!=6 else .29)*a)
 Y+=shift*(dy+(.21 if k!=6 else .39)*b)
 if k in [1,10,7,3]:
    # Shoulders follow the breath. At the lunge the chest and the hand travel together.
    if k==1:breath=11*hit(t-5.98,.45)+3.1*sin(5*t)+4*hit(t-9.95,.29)
    elif k==10:breath=6.2*sin(5*t)-14*interp((t-31.4)/.6)
    elif k==7:breath=5*sin(4.1*t)+3
    else:breath=4*sin(4*t)
    Y+=breath*dz
    X-=dz*(breath*.46)
    if k==10:X+=dz*(16*sin(f*3)-52*interp((t-31.43)/.57))
    if k==7:
        # Wind climbs from her cuff to her hair.
        wind=np.clip(X*-.006+1.46,0,1)*np.clip(2-Y/237,0,1)
        X+=wind*(9*np.sin(.036*Y+t*6)+6*np.sin(.027*Y+t*4.4)+7*f)
        Y-=np.clip((dz-.49)*3,0,1)*(22*f)
        X-=np.clip((dz-.49)*3,0,1)*(12*f)
 if k==13:
    Y-=np.clip((dz-.14)*3,0,1)*(15*interp(t/.3)-6*hit(t-.33,.122))
    X+=1.2*np.sin(Y*.16+t*24)*np.clip((205-Y)/72,0,1)
 if k==5:
    # Clay face tilts down as the finger depresses the last coal.
    hand=np.clip((dz-.39)*8,0,1)*np.clip((Y-288)/120,0,1)
    if t<18:
        head=np.clip((365-Y)/153,0,1)*np.clip((dz-.074)*8,0,1)
        Y-=head*(9*f+(X-244)*.056*f)
        X+=head*(11*f+(Y-233)*.051*f)
    else:
        Y+=(1-interp((t-19.8)/1.58))*hand*21
        X+=5*(1-f)*hand
 if k==8:
    # Forearms extend from the elbows, fingers come together at the contact flash.
    reach=1-interp((t-27.23)/2.12)
    l=np.clip((245-X)/12,0,1)*np.clip((X-138)/65,0,1)
    r=np.clip((X-246)/21,0,1)*np.clip((339-X)/66,0,1)
    shoulder=np.clip((Y-245)/108,0,1)*np.clip((463-Y)/90,0,1)
    Y+=shoulder*reach*(l*13+r*24)
    X+=shoulder*(reach*25-2)*(l-r)
    X+=np.clip((122-X)/64,0,1)*(8*np.sin(t*4.6+Y*.05)+3*sin(6.1*t))
    X+=np.clip((X-424)/49,0,1)*8*np.sin(6*t+Y*.048)
 if k in [6,8,15,13]:
    xc,yc,limit={6:(245,734,525),8:(316,627,441),15:(254,388,0),13:(280,690,485)}[k]
    wet=np.clip((Y-limit)/50,0,1)
    if k in [6,8]:wet*=np.clip((.53-depth)*11,0,1) if k==6 else np.clip((.625-depth)*9,0,1)
    if k==15:wet*=np.clip((.695-dz)*12,0,1)
    if k==13:wet*=np.clip((.36-depth)*9,0,1)
    rr=np.sqrt((X-xc)**2+((Y-yc)*(1.78 if k==15 else 4.7))**2+1)
    if k==15:
        q=t-21.82
        wave=11.2*np.exp(-((rr-347*q)/109)**2)*np.sin(.108*rr-31*t)
    else:wave=2.05*np.sin(.176*rr-14*t)
    Y+=wet*(wave+1.047*np.sin(.276*Y+t*6.971+.036*X)+1.63*np.sin(.708*Y-t*5.19+.055*X))
    X+=wet*.77*np.cos(Y*.438+t*8+X*.065)
 # soften UVs at frame edges without mirroring the world
 uv=cv.resize(np.dstack([X,Y]),(432,768),interpolation=cv.INTER_CUBIC)
 return cv.remap(im,uv,None,cv.INTER_CUBIC,borderMode=cv.BORDER_REPLICATE)
def flare(im,x,y,rad,color):
 x0=max(0,int(x-rad));x1=min(im.shape[1],int(x+rad+1))
 y0=max(0,int(y-rad));y1=min(im.shape[0],int(y+rad+1))
 if x0>=x1 or y0>=y1:return
 xs=np.arange(x0,x1,dtype='f')[None,:];ys=np.arange(y0,y1,dtype='f')[:,None]
 rho=((xs-x)**2+(ys-y)**2)/rad**2
 lum=np.maximum(0,1-rho)**3/(1+rho*11)
 crop=im[y0:y1,x0:x1]
 cv.add(crop,np.uint8(np.clip(lum[:,:,None]*np.float32(color),0,255)),dst=crop)
def rain(im,k,t):
    h,w=im.shape[:2]; rng=np.random.default_rng(619+k)
    strokes=np.zeros_like(im)
    n=835 if k in [13,10] else 175
    for j,(x,y,r,l) in enumerate(rng.random((n,4)).tolist()):
        if k in (13,10):
            d=.18+r*r
            v=840+1951*d
            y=(y*(h+121)+v*t)%(h+121)-103
            x=(x*w-t*(139*d+12*sin(7*t+r)))%(w+25)-12
            g=v*(.006+.019*l)
            f=(.136+r*.22)*(.34+.44*l)
            cv.line(strokes,(int(x),int(y)),(int(x-g*.104),int(y+g)),(234*f,221*f,199*f),1,cv.LINE_AA)
        else:
            # droplets bead and run down the wall of the tank
            speed=3+(.22+max(0,r-.38)*1.68)**5*155
            y=(y*(h+37)+t*speed)%(h+37)-35
            x=x*w+1.7*sin(y*.029+r)
            height=int(2+speed*.128)
            cv.line(strokes,(int(x),int(y-height)),(int(x+1),int(y)),(27,24,21),1,cv.LINE_AA)
            cv.circle(strokes,(int(x+1),int(y)),int(1.1*r),(95*l,89*l,79*l),-1,cv.LINE_AA)
    cv.add(im,strokes,im)
def sparks(im,x,y,t,n=80):
    if t<0 or t>.82:return
    fog=np.zeros_like(im)
    for i,(r,m,k,q) in enumerate(np.random.default_rng(101).random((n,4)).tolist()):
        a=6.283*r
        s=241+986*m
        t1=t-.105*k*k
        if 0<t1<.162+.49*q:
            def point(t):
                return (round(x+s*cos(a)*t),round(y+(s*sin(a)-171)*t+810*t*t))
            z=1-t1/(.18+.5*q)
            cv.line(fog,point(max(t1-.012,0)),point(t1),(143*z*z,253*z,255),1+int(m>.9),cv.LINE_AA)
    cv.add(im,fog,im)
    cv.addWeighted(im,1,cv.GaussianBlur(fog,(9,9),2),1.56,0,dst=im)
def embers(im,k,t):
    h,w=im.shape[:2]; l=np.zeros_like(im)
    hot=k==13
    for x,y,d,b in np.random.default_rng(510+k).random((99 if hot else 176,4)).tolist():
        r=d**3
        spd=33+189*r if hot else 15+60*r
        X=(x*w+(21+spd*.6)*t+12*sin(t*3+x*51))%w
        Y=(y*h-spd*t)%h
        v=(.17+.7*r)*(.65+.31*cos(b*43+t*4))
        col=(71*v,151*v,255*v) if hot else (165*v,201*v,251*v)
        if hot and Y>435:continue
        cv.line(l,(int(X),int(Y)),(int(X+spd*.008),int(Y-spd*.017)),col,1+int(r>.86),cv.LINE_AA)
    cv.add(im,l,im)
    cv.addWeighted(im,1,cv.GaussianBlur(l,(9,9),2),.93,0,dst=im)
def effects(im,k,t,u):
    if k==2:return im
    im=im.copy()
    if k in [1,3,10,13]:rain(im,k,t)
    if k in [6,5,7,8,13]:embers(im,k,t)
    if k==13:
        flare(im,321,163,164,(4,35+13*sin(27*t),65+21*sin(21*t)))
        flare(im,386,160,70,(8,34+16*cos(34*t),61+31*cos(31*t)))
        if t<.185:sparks(im,340,138,t+.06,32)
    if k==1:
        flare(im,449,148+157*u,144,(10,17+12*cos(4*t),28+18*cos(4*t)))
        if t<5.64:
            d=hit(t-5.1,.235)
            im=cv.addWeighted(im,1-d,cv.GaussianBlur(im,(19,19),5.5),d,0)
    if k==10:
        flare(im,80,98,213,(33*hit(t-30.2,.17),26*hit(t-30.2,.17),20*hit(t-30.2,.17)))
    return scene(im,k,t,u)
@lru_cache(2)
def plate(k):
 return cv.imread('build/episode/frames/%02d.jpg'%k)
@lru_cache(1)
def wire_setup():
 im=plate(3)
 # Segmented foreground surfaces of the hardened jaws, in blade coordinates.
 top=np.int32([(238,647),(252,610),(266,612),(279,618),(294,629),(308,647)])
 low=np.int32([(235,678),(302,678),(287,693),(268,703),(248,710),(230,711)])
 bed=im[505:735].copy()
 # Continue the grain of the work coat under the cable.
 yy,xx=np.mgrid[:230,:460].astype('f')
 q=cv.remap(im,xx,yy+378,cv.INTER_CUBIC)
 q=cv.GaussianBlur(q,(13,13),4)
 mat=(np.clip((xx-220)*.054,0,1)*np.minimum(np.clip((yy-76)*.025,0,1),np.clip((227-yy)*.029,0,1)))[:,:,None]
 mix=bed*(1-mat)+q*mat
 bed=np.uint8(np.clip(mix+np.random.default_rng(99).normal(0,2,mix.shape)*mat,0,255))
 return bed,top,low
def close_wire(im,t):
    press=interp((t-11.965)/.245)
    if press==0:return im
    im=im.copy()
    elapsed=max(0,t-12.183)
    bed,upper,lower=wire_setup()
    roi=im[505:735].copy()
    y,x=np.mgrid[:230,:460].astype('f')
    pivot=(211,143)
    # The rubber handles pivot on opposite sides of the pin.
    bend=np.tanh((140-y)*.12)*press*.122*np.clip((215-x)/62,0,1)*np.clip(1-((x-211)**2+(y-143)**2)/180**2,0,1)
    out=cv.remap(roi,x+(y-143)*bend,y-(x-211)*bend,cv.INTER_CUBIC,borderMode=cv.BORDER_REPLICATE)
    mask=np.clip((x-222-(y-187)*(-.276))/2.4,0,1)*np.clip((y-98)*.1,0,1)*np.clip((222-y)*.1,0,1)
    mask=np.maximum(mask,np.clip((x-226)*.5,0,1)*np.clip((y-137)*.333,0,1)*np.clip((180-y)*.333,0,1))
    def over(a,b,mat):return np.uint8(a+(b.astype('f')-a)*mat[:,:,None])
    out=over(out,bed,mask)
    if elapsed<.253:
        edge=235+1470*elapsed
        xx=x-edge+235
        yy=y+505-23*sin(elapsed*26)*np.exp(-(xx-237)/190)
        v=cv.remap(im,xx,yy,cv.INTER_CUBIC)
        m=np.clip(np.minimum(yy-647+(xx-237)*.021,679-yy),0,1)*np.clip((x-edge)*.5,0,1)
        out=over(out,v,m)
        if elapsed>0:cv.ellipse(out,(round(edge+2),157+round(23*sin(elapsed*26))),(5,14),5,0,360,(78,129,184),-1,cv.LINE_AA)
    for pts,angle in [(upper,-10.52),(lower,10.59)]:
        layer=np.zeros((230,460),'f')
        cv.fillPoly(layer,[pts-[0,505]],1)
        tr=cv.getRotationMatrix2D(pivot,angle*press,1)
        piece=cv.warpAffine(roi,tr,(460,230),flags=cv.INTER_CUBIC)
        m=cv.warpAffine(layer,tr,(460,230))
        out=over(out,piece,m)
    # Preserve the face plate above both moving parts.
    plate=np.zeros((230,460),'f')
    cv.fillPoly(plate,[np.int32([[210,117],[250,105],[224,199],[193,173],[187,127]])],1)
    im[505:735]=over(out,roi,plate)
    return im
@lru_cache(3)
def noise(n):
    rng=np.random.default_rng(n)
    layers=np.zeros((168,336),np.float32)
    for f in (3,6,12,24,48):
        layers+=cv.resize(rng.random((f,f*2),dtype='f')-.5,(336,168),interpolation=cv.INTER_CUBIC)/(f**.4)
    return np.clip(layers+.19,0,1)
def mist(im,x,y,w,h,k,t,color,fast=0):
    # Advection of multiple scales of steam above the lake and the chambers
    X,Y=np.meshgrid(np.arange(w//2,dtype='f'),np.arange(h//2,dtype='f'))
    d=cv.remap(noise(k),X+14*np.sin(Y/17+t)-t*(14+fast),Y+t*(4+fast),cv.INTER_LINEAR,borderMode=cv.BORDER_REFLECT_101)
    d*=np.sin(Y*(2*np.pi/h))**1.5
    if w<im.shape[1]:d*=np.sin(X*(2*np.pi/w))**1.26
    cv.add(im[y:y+h,x:x+w],cv.resize(np.uint8(d[:,:,None]*np.float32(color)),(w,h)),dst=im[y:y+h,x:x+w])
def fade_to(im,scale):
 return cv.convertScaleAbs(im,alpha=max(.06,scale))
def scene(im,k,t,u):
    h,w=im.shape[:2]
    if k==3:
        if t>=11.91:
            bright=hit(t-12.208,.101)
            sparks(im,264,662,t-12.169,178)
            flare(im,268,660,210,(290*bright,335*bright,398*bright))
            flare(im,281,647,75,(361*bright,436*bright,490*bright))
            if t>=12.5:im=fade_to(im,1-.611*interp((t-12.43)/.49))
    if k==4:
        mist(im,0,199,w,256,k,t,(54,47,42),34)
        mist(im,0,286,185,438,k+1,t,(35,31,26),42)
        mist(im,w-149,249,149,476,k+2,t,(54,48,39),30)
        # Red relays switch on in pairs down the aisle.
        for i,(x0,x1,y) in enumerate([(199,293,328),(174,320,334),(153,344,341),(119,372,349),(90,397,359),(53,418,372),(11,447,397)]):
            amt=interp((t-17.26-.165*i)/.135)
            for x in [x0,x1]:
                flare(im,x,y,13+6*i,(9*amt,39*amt,166*amt))
                flare(im,x,y,4+.96*i,(106*amt,168*amt,219*amt))
        flare(im,233,117,168,(88*u,76*u,57*u))
    if k==6:
        mist(im,0,418,w,181,k,t,(47,41,35),8)
        mist(im,0,461,w,102,k+1,t,(28,27,25),13)
        if t<16:
            # The lake ripples outwards. The tip of every crest catches the reflected glow.
            a=interp(u*1.47)
            for i in range(3):
                r=int((t-12.71)*118-32*i)
                if 0<r<235:
                    water=np.zeros_like(im)
                    cv.ellipse(water,(243,729),(r,round(r*.129)),0,0,360,(29,53,92),1,cv.LINE_AA)
                    cv.addWeighted(im,1,water,(1-r/235),0,dst=im)
            flare(im,239,384,145,(7*a,28*a,59*a))
        else:
            for j in range(11):
                angle=.903*np.pi+j*.11905*np.pi
                x=238+int(182*cos(angle));y=196+int(177*sin(angle))
                amt=interp((u*1.41-j*.092)/.269)
                flare(im,x,y,35,np.float32([37,124,252])*amt)
                flare(im,x,y,6,np.float32([221,252,255])*amt)
            a=hit(t-23.82,.297)
            flare(im,238,242,121,np.float32([14,50,109])*a)
    if k==5:
        if t>18:
            s=interp((t-21.16)/.661)
            im=fade_to(im,1-.758*s)
            power=.37+hit(t-21.47,.242)*.69
            power*=1-s
            flare(im,224,611,142,(31*power,161*power,327*power))
            flare(im,222,612,31,(223*power,259*power,314*power))
            for j in range(2):sparks(im,225,610,t-20.61-j*.392,46)
        else:
            amt=hit(t-15.599,.548)
            for x,y in [(241,179),(350,227)]:
                flare(im,x,y,38,(2*amt,13*amt,41*amt))
            flare(im,153,93,210,(12*amt,26*amt,48*amt))
    if k==15:
        flare(im,259,381,125,np.float32([19,79,181])*(1-min(1,u*3)))
        im=fade_to(im,1-.61*interp((u-.51)*2.05))
    if k==7:
        flare(im,56+99*u,161-42*u,165,(22,27,34))
        flare(im,120,629,184,(23,34,50))
    if k==8:
        x,y=246,353
        power=.04+interp((t-28.458)/1.041)**3
        flare(im,x,y,316,(88*power,157*power,244*power))
        flare(im,x,y,147,(224*power,271*power,400*power))
        flare(im,x,y,39,(311*power,386*power,415*power))
        if t>=29.17:sparks(im,x,y,t-29.17,72)
    return im
