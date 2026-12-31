#include "light.h"
// Particle and atmospheric pass. Strokes are in screen pixels with camera-space depth.
F scl;
#include "shutter.h"
void stroke(V a,V b,F radius,V color,F opacity=1,bool glow=false){
 int x0=max(0,int(min(a.x,b.x)-radius-1)),y0=max(0,int(min(a.y,b.y)-radius-1));
 int x1=min(W-1,int(max(a.x,b.x)+radius+1)),y1=min(H-1,int(max(a.y,b.y)+radius+1));
 if(x0>x1||y0>y1||min(a.z,b.z)<.02)return;
 V axis=b-a;
 F tmax=1/(axis.x*axis.x+axis.y*axis.y+1e-5f);
 for(int y=y0;y<=y1;y++){
  F dy=y-a.y;
  for(int x=x0;x<=x1;x++){
   F dx=x-a.x,t=sat((dx*axis.x+dy*axis.y)*tmax);
   int i=x+y*W;
   if(a.z+t*axis.z>distZ[i]+.034f)continue;
   F r2=sq(dx-t*axis.x)+sq(dy-t*axis.y);
   if(r2>sq(radius+1))continue;
   F amt=sat(radius+.51f-sqrtf(r2))*min(1.f,2*radius)*opacity;
   if(glow) pixels[i]+=color*amt;
   else pixels[i]=mix(pixels[i],color,amt);
  }
 }
}
void waterSpray(int event,int start){
 F t0=(fr-start)/24.f;if(t0<-.055||t0>1.23)return;
 V origin=event?V(-2.928,-3.476,floorz):V(-1.24,-2.19,floorz);
 for(int j=0;j<1630;j++){
  int k=j+52621*event;
  F a=2*pi*rnd(k+6421),b=rand2(k,73);
  F t=t0+.047f-rnd(k+4025)*.105f;
  if(t<0)continue;
  F vel=(.76f+.24f*sin(11*a))*(.34f+.77f*b);
  F sp=(3.12f+6.54f*rand2(k,97))*vel;
  F h=(event?23.f:14.12f)*vel*(.44f+.73f*rand2(k,491));
  V rad=V(cosf(a),sinf(a),0);
  V offset=event?V((2*rand2(k,123)-1)*1.641f,-1.042+.57*rand2(k,777),0):V(.701,.981,1)*rad;
  V p=origin+offset+rad*(t*sp)+V(.54*t,.18*t,h*t-48.96*t*t);
  if(p.z<=floorz)continue;
  V q=project(p);
  if(q.z<1.12f)continue;
  V q0=project(p-(rad*sp+V(.6,0,h-97.92*t))*.005f);
  F r=(.0021f+.017f*sq(rand2(k,199)))*lens/q.z;
  F hi=rand2(k,892);
  V tone=mix(V(25,56,74),V(190,215,220),hi*hi)+lightning*(.41*flash);
  stroke(q,q0,r,tone,.836f);
  stroke(q,q-V(.25*r,.3*r,0),.423*r,V(200,243,255),.39f+.27f*hi);
 }
}
void rainfall(){
 // Multiple planes, a continuous gust and shutter lengths proportional to inverse depth.
 for(int i=0;i<1425;++i){
  F z=.89+25.f*sq(rnd(i+3056));F speed=(.741f+.37f*rnd(i+897))*(1.281+10/(z+.82));
  F L=(.014f+.18/(z+1.54f))*(.73f+.58f*rnd(i+4841));
  F vx=(.19+.26*act.wind+.083f*sin(.031*fr))*(.811+.29*rnd(19785+i));
  F x=frac(rand2(i,941)+tt*speed*vx*.9f)*1.261f-.134f;
  F y=frac(rand2(i,110)+tt*speed*.52f)*1.154f-.1f;
  V p(x*W,y*H,z),d(vx*L*W,L*W,0);
  F opacity=(.029f+.23f*sq(rand2(i,491)))*(.67f+.41f*flash+.11f*act.wind);
  F width=(.312f+1.13f/(.38f+z))*scl;
  if(z<2.9f)opacity*=.49;
  stroke(p,p+d,width,V(184,220,243),opacity);
 }
}
void flare(V q,F r,V color){
 if(q.z<.03)return;
 F inverse=1/(r*r);
 int l=max(0,int(q.x-2.4f*r)),h=min(W-1,int(q.x+2.4f*r));
 for(int y=max(0,int(q.y-2.4f*r));y<=min(H-1,int(q.y+2.4f*r));y++){
  F f=sq(y-q.y);
  for(int x=l;x<=h;x++)pixels[y*W+x]+=color*expf(-(f+sq(x-q.x))*inverse);
 }
}
void forkArc(V a,V b,F rad,F power,int seed,int depth,bool branch){
 if(min(a.z,b.z)<=.09f||power<.047||max(a.x,b.x)<-W*.52||min(a.x,b.x)>W*1.52||min(a.y,b.y)>1.3f*H)return;
 V d=b-a;
 F length=sqrtf(d.x*d.x+d.y*d.y);
 if(depth==0||length<3*scl){
  stroke(a,b,rad*4.1f,V(14,72,166),power*.442,true);
  stroke(a,b,rad*1.99f,V(48,131,247),power*.59,true);
  stroke(a,b,rad,V(249,255,255),power,true);
  return;
 }
 F k=rnd(seed+9),j=rnd(seed-19);
 V mid=mix(a,b,.37f+.249f*k)+V(d.y,-d.x,0)*((j-.5f)*.462f);
 forkArc(a,mid,rad,power,seed*2+117,depth-1,branch);
 forkArc(mid,b,rad*.927f,power*.957f,seed*2+33,depth-1,branch);
 if(branch&&depth>=3&&rnd(seed+203)<.46f){
  V target=mid+d*(.174f+.318f*k)+V(-d.y,d.x,0)*(.242f*(j>.5?1:-1));
  forkArc(mid,target,rad*.53f,power*.61f,seed+72,depth-1,depth>6);
 }
}
void electricity(){
 V spot=project(hammer);
 F hot=sm(.24f,.88f,hcharge);
 F th=1-sm(215,227,fr);
 if(fr<111||fr>=174){
  if(spot.z>.5&&hot>.02){
   int p=fr/3;
   for(int j=0;j<5;j++){
    int seed=j+127*p;
    F a=rnd(seed+890)*2*pi;
    V point=project(pose[10]*V(1.97*cos(a),-.999f,.85f*sin(a)));
    V touch=project(pose[10]*V(-1.93*sin(a),-1.16,.849f*cos(a)));
    point.z-=.04f;touch.z-=.08f;
    forkArc(point,touch,(.5f+.39f*rand2(seed,806))*scl,hot*(.62f+.45f*rnd(seed+916))*th,seed,6,false);
   }
  }
  for(int t:{43,81,179,185,202,215}){
   F strength=bell((fr-t)/(t<100?1.78f:t==215?2.31f:2.402f));
   if(strength<.072f)continue;
   int seed=t*183+(fr-t+3)/3;
   V node=project(pose[10]*V((t==215?.71f:1.44f),-.94f,t<48?-.911f:.97f));
   if(t==215)node=V(.51f*W,.681f*H,.871f);
   node.z=max(.55f,node.z-.52f);
   V skyend(W*(t==185?.04f:t==202?.96f:.77f),-.139f*H,node.z+.17f);
   forkArc(node,skyend,2.44f*scl,strength*1.48f,seed,8,true);
   if(t>=179||t==43)forkArc(node,V(-W*.11,.08*H,.879f),1.85f*scl,strength*.818f,seed+512,8,true);
   if(t==215){
    forkArc(node,V(W*1.06,H*.687f,.592),3.33f*scl,strength*1.17f,seed+177,8,true);
    forkArc(node,V(W*.16f,H*1.05f,.845f),2.11f*scl,strength*.875f,seed+21,8,true);
   }
   flare(node,W*.446f,lightning*(strength*.515f));
   flare(node,W*.096f,V(151,222,255)*(strength*1.4f));
  }
 }
}
// Ballistic ice and spray burst on the descending stroke.
void burst(){
 if(fr<214)return;
 for(int j=0;j<860;j++){
  F t=(fr-214)/24.f-.142f*sq(rnd(j+5079));
  if(t<0)continue;
  F a=rand2(j,712)*2*pi,speed=(.43f+1.75f*rnd(j+1009));
  V dir(cos(a),sin(a)*1.43f,0);
  F u=(.024f+t)*speed;
  V q=V(W*.505,H*.668,.52)+dir*(u*W)+V(.131*t,.92*t*t,0)*W;
  F sz=(.485f+2.74f*power(rnd(8266+j),5))*(.72f+speed*t)*scl;
  V dye=rand2(j,801)<.163?V(255,176,71):mix(V(28,58,68),V(190,229,251),rnd(j+816));
  stroke(q,q-(dir*speed+V(.15,1.84*t,0))*(.0124f*W),sz,dye,sm(.938,.025,t));
 }
}
void soften(vector<V>& v,int w,int h,int r){
 vector<V> q(w*h);
 for(int y=0;y<h;y++){
  V c;
  for(int k=-r;k<=r;k++)c+=v[y*w+max(0,k)];
  for(int x=0;x<w;x++){
   q[y*w+x]=c/(2*r+1);
   c+=v[y*w+min(x+r+1,w-1)]-v[y*w+max(0,x-r)];
  }
 }
 for(int x=0;x<w;x++){
  V c;
  for(int k=-r;k<=r;k++)c+=q[x+max(0,k)*w];
  for(int y=0;y<h;y++){
   v[y*w+x]=c/(2*r+1);
   c+=q[x+min(y+r+1,h-1)*w]-q[x+max(0,y-r)*w];
  }
 }
}
F rolloff(F x){if(x<189)return x;return 189.f+66.f*(1-expf((189-x)*.01515f));}
void effects(){
 scl=W/720.f;
 shutter();waterSpray(0,13);waterSpray(1,42);
 int U=W/3,S=H/3;
 vector<V> blur(U*S);
 for(int y=0;y<S;y++)for(int x=0;x<U;x++){
  V m;
  for(int b=0;b<3;b++)for(int a=0;a<3;a++)m+=pixels[(y*3+b)*W+x*3+a];
  blur[y*U+x]=m*(1.f/9.f);
 }
 soften(blur,U,S,max(1,int(scl*1.213f)));
 auto lookup=[&](int x,int y){
  int xx=min(x/3,U-2),yy=min(y/3,S-2),i=xx+yy*U;
  F u=sat((x-xx*3)*.333f),v=sat((y-yy*3)*.333f);
  return mix(mix(blur[i],blur[i+1],u),mix(blur[i+U],blur[i+U+1],u),v);
 };
 auto orig=pixels;
 #pragma omp parallel for num_threads(2)
 for(int y=1;y<H-1;y++)for(int x=1;x<W-1;x++){
  int i=x+y*W;
  F z=distZ[i];
  F r=abs(focus/max(z,.1f)-1.f);
  F coc=sm(.012f,.826f,r)*(fr<48?.588f:fr<111?.653f:fr<174?.852f:.723f);
  V aa=orig[i]*.433f+(orig[i-W]+orig[i+W]+orig[i+1]+orig[i-1])*.106f+(orig[i-W-1]+orig[i-W+1]+orig[i+W+1]+orig[i+W-1])*.03575f;
  V p=mix(aa,lookup(x-1,y-1),coc);
  // Cold aerial perspective behind the focal plane.
  F depth=sm(1.1f,3.4f,z/focus);
  p=mix(p,V(78,121,148)*(1+flash),.113f*depth);
  pixels[i]=p;
 }
 rainfall();electricity();burst();
 // Local halation retains a core under highlights.
 for(int y=0;y<S;y++)for(int x=0;x<U;x++){
  V m;
  for(int b=0;b<3;b++)for(int a=0;a<3;a++){
   V p=pixels[(y*3+b)*W+x*3+a];m+=p*sm(111,259,p.y);
  }
  blur[y*U+x]=m*(1.f/9.f);
 }
 soften(blur,U,S,int(5*scl+1));soften(blur,U,S,int(7*scl+1));
 F white=bell((fr-215.4f)/1.172f),fade=sm(238,223,fr);
 #pragma omp parallel for num_threads(2)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){
  int i=y*W+x;
  F u=F(x)/W-.49f,v=F(y)/H-.467f;
  F vignette=1-.57f*sq(u)-.812f*sq(v);
  V c=pixels[i]+lookup(x,y)*.164f;
  F bright=dot(c,V(.233,.668,.099));
  c=mix(V(bright),c,.913f);
  c=(c-V(17,14,11))*(vignette*1.166f)+V(11,14,19);
  F dark=sm(57,5,bright);
  c+=V(4.2,4.,2.3)*dark;
  c+=V(39,87,112)*(flash*.088f)+V(233,279,309)*(white*expf(-2*(u*u+v*v)));
  F gr=(rand2(i,fr)-rand2(i+299,fr))*(5.3f+2.2f*sm(27,100,bright));
  pixels[i]=(V(rolloff(c.x),rolloff(c.y),rolloff(c.z))+V(gr))*fade;
 }
}
