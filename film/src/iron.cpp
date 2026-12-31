#include <algorithm>
#include <cmath>
#include <vector>
using namespace std;
struct V3 {
 float x,y,z;
 V3 operator+(V3 a)const{return{x+a.x,y+a.y,z+a.z};}
 V3 operator-(V3 a)const{return{x-a.x,y-a.y,z-a.z};}
 V3 operator*(float a)const{return{x*a,y*a,z*a};}
 V3 operator*(V3 a)const{return{x*a.x,y*a.y,z*a.z};}
};
float dot(V3 a,V3 b){return a.x*b.x+a.y*b.y+a.z*b.z;}
V3 norm(V3 a){return a*(1/sqrtf(max(dot(a,a),1e-10f)));}
V3 abs3(V3 a){return {fabsf(a.x),fabsf(a.y),fabsf(a.z)};}
float sat(float x){return max(0.f,min(1.f,x));}
float sq(float x){return x*x;}
float pulse(float a,float b){return expf(-sq(a/b));}
V3 mix(V3 a,V3 b,float f){return a+(b-a)*f;}
using uchar=unsigned char;
struct Cam{
 V3 X,Y,Z,c,eye;
 V3 local(V3 p){return {dot(X,p),dot(Y,p),dot(Z,p)};}
 V3 world(V3 a){return X*a.x+Y*a.y+Z*a.z;}
};
struct Hit{
 float t=1e5;
 V3 n={0,0,0};
 int mat=-1;
};
struct Box{
 V3 normals[26];
 float support[26],ds[26];
 V3 half,center;
 int mat;
 Box(Cam A,V3 dims,V3 pos,int id,float r):half(dims),center(pos),mat(id){
  int k=0;
  for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++)for(int l=-1;l<=1;l++)if(i||j||l){
   V3 n=norm({float(i),float(j),float(l)});normals[k]=n;
   support[k]=dot(abs3(n),half)-r*(1.f/max({abs(n.x),abs(n.y),abs(n.z)})-1.f);
   ds[k]=support[k]-dot(n,A.eye-center);k++;
  }
 }
 void trace(V3 d,Hit &h){
  int face=-1;float a=0,b=h.t;
  for(int k=0;k<26;k++){
   float denom=dot(d,normals[k]),v=ds[k]/denom;
   if(denom<0){if(v>a){a=v;face=k;}}else b=min(v,b);
   if(a>=b)return;
  }
  if(face>=0&&a<h.t)h={a,normals[face],mat};
 }
};
void cyl(float x0,float x1,float radius,V3 o,V3 d,Hit& h,int id){
 float a=sq(d.y)+sq(d.z),b=d.y*o.y+d.z*o.z,c=sq(o.y)+sq(o.z)-radius*radius;
 float det=b*b-a*c;
 if(det<=0)return;
 float t=(-b-sqrtf(det))/a;
 if(t>0&&t<h.t){
  V3 p=o+d*t;
  if(p.x>=x0&&p.x<=x1)h={t,norm({0,p.y,p.z}),id};
 }
 for(float x:{x0,x1}){
  t=(x-o.x)/d.x;
  if(t<=0||t>=h.t)continue;
  V3 p=o+d*t;
  if(sq(p.y)+sq(p.z)<sq(radius))h={t,{x==x0?-1.f:1.f,0,0},id};
 }
}
float *at(float*tex,float u,float v){return tex+(((int(v*520+4096)&1023)*1024)+(int(u*520+4096)&1023))*4;}
extern "C" void metal(uchar*dst,float* depth, float* transform,float* tex,int w,int h,float focal,float flash){
 Cam a{*(V3*)transform,*(V3*)(transform+3),*(V3*)(transform+6),*(V3*)(transform+9)};
 a.eye=a.local(a.c)*-1;
 Box iron(a,{1,1.22f,.932f},{0,0,0},0,.094f),band(a,{.068f,1.246f,.958f},{.415f,0,0},1,.035f);
 for(int j=0;j<h;j++)for(int i=0;i<w;i++){
  V3 ray{(i+.5f-.5f*w)/focal,(j+.5f-.5f*h)/focal,1.f};
  V3 d=a.local(ray);
  Hit r;
  iron.trace(d,r);band.trace(d,r);
  cyl(-6,-.96,.228,a.eye,d,r,2);
  cyl(-1.48,-.92,.298,a.eye,d,r,3);
  cyl(-1.54,-1.426,.318,a.eye,d,r,0);
  cyl(-1.983,-1.5,.232,a.eye,d,r,0);
  cyl(-2.035,-1.955,.248,a.eye,d,r,0);
  if(r.mat<0)continue;
  depth[j*w+i]=r.t;
  V3 P=a.eye+d*r.t,N=r.n,absN=abs3(N);
  float u=P.x,v=P.y;V3 U{1,0,0},V{0,1,0};
  if(absN.y>absN.z&&absN.y>absN.x){v=P.z;V={0,0,1};}
  else if(absN.x>absN.z){u=P.z;U={0,0,1};}
  if(P.x<-1.002f){u=P.x;v=atan2f(P.z,P.y)*.19f;U={1,0,0};V={0,-N.z,N.y};}
  float *map=at(tex,u,v);
  float tone=map[0],gx=map[1],gy=map[2],wet=map[3];
  float copper=(r.mat==1),handle=(r.mat==2||r.mat==3);
  float f=(!copper&&!handle)?1:.49;
  float bevel=max({absN.x,absN.y,absN.z})<.90f;
  V3 local=norm(N+(U*gx+V*gy)*f);
  V3 n=a.world(local),view=norm(ray)*-1;
  V3 ref=n*(2*dot(n,view))-view;
  float light=sat(dot(n,{-.46f,-.84f,-.28f}));
  float fres=powf(1-sat(dot(n,view)),3);
  float gleam=powf(sat(dot(ref,{-.26f,-.90f,.348f})),8);
  float sky=sat(.23f-ref.y*.8f);
  float edge=pulse(ref.y-.44f*ref.x+.54f,.118f)+.46f*pulse(ref.x-.22f*ref.z-.43f,.042f);
  float env=sky*(.56f+1.8f*gleam)+edge*.8f;
  float sun=powf(sat(dot(ref,norm({.50f,-.70f,-.5f}))),44);
  float rim=powf(sat(dot(ref,norm({-.74f,-.40f,.52f}))),18);
  V3 base=copper?V3{158,85,53}:(handle?V3{40,34,34}:V3{37,41,46});
  float crack=0;
  if(!copper&&!handle){
   crack=pulse(fabsf(P.x-.415f)-.071f,.022f)*.78f;
  }
  if(handle)tone+=.07f*sin(v*320+5*sin(v*140+u*3))+.21f*cos(131*v);
  float metal=(!handle?.98f:.27f);
  V3 bounce={.63f,.91f,1.f};
  V3 refl=copper?V3{208,131,79}:V3{74,91,116};
  V3 val=base*((.74f+light*.41f+.08f*flash)*tone)+refl*(metal*env*(.16f+.72f*fres+.13f*flash)*tone);
  val=val+bounce*((sun*119+rim*176+fres*99+bevel*68)*metal*(.68f+flash*.75f)*tone);
  if(P.x<-1.02f){
   float seam=pulse(remainderf(u+.012f*sin(v*15),.13f),.008f); 
   val=val*(1-.86f*seam)+V3{49,41,38}*pulse(remainderf(u+.012f*sin(v*15)+.012f,.13f),.005f);
  }
  val=val*(1-crack);
  if(wet>0)val=mix(val,V3{190,222,244},wet*(.05f+.46f*env+.5f*light));
  if(wet<0)val=val*(1+.79f*wet);
  if(!copper&&P.x<-.96&&P.x> -1.02)val=val*(.64f+.36f*sat((hypotf(P.y,P.z)-.30f)*5));
  val=val+V3{7,16,19}*(flash*.69f+.18f);
  auto dstp=dst+3*(j*w+i);
  auto cvt=[](float a){return uchar(clamp(a,0.f,255.f));};
  dstp[0]=cvt(val.z);dstp[1]=cvt(val.y);dstp[2]=cvt(val.x);
 }
}
// Ray/sphere intersection for the small volumes of water. Fresnel rim, a sky reflection
// and two internal caustics. Coordinates in the focal plane, radius projected in pixels.
extern "C" void beads(uchar *dst, uchar *sample, float* arr, int count, int W,int H) {
 for(int i=0; i<count;i++,arr+=6){
  float cx=arr[0],cy=arr[1],rad=arr[2],stretch=arr[3],opacity=arr[4],angle=arr[5];
  float c=cosf(angle),s=sinf(angle);
  int range=ceilf(rad*stretch)+1;
  for(int j=max(0,(int)cy-range);j<min(H,(int)cy+range+1);j++)
   for(int k=max(0,(int)cx-range);k<min(W,(int)cx+range+1);k++){
    float u=(k-cx)/rad,v=(j-cy)/rad;
    float x=(c*u+s*v)/stretch,y=(-s*u+c*v);
    float q=sq(x)+sq(y); if(q>1)continue;
    float z=sqrtf(1-q);
    float a=sat(rad*(1.f-sqrtf(q)))*opacity;
    float U=x*c-y*s,V=x*s+y*c;
    float bright=powf(sat(U*.32f-V*.52f+z*.792f),63)*2.14f
       +.81f*pulse(sqrtf(q)-.882f,.104f)*sat(.43f+V-U*.67f)+.51f*pulse(z,.42f)
       +.48f*sq(sat(V-.44f*U));
    float reflection=.54f*sq(sat(U*.2f-V*.75f+z*.61f));
    int X=clamp(int(cx-u*rad*2.1f),0,W-1),Y=clamp(int(cy-v*rad*2.1f),0,H-1);
    auto A=sample+3*(Y*W+X),B=dst+3*(j*W+k);
    for(int t=0;t<3;t++){
      float L=A[t]*.64f+reflection*(74-t*21)+bright*(294-t*26);
      B[t]=uchar(min(255.f,L)*a+B[t]*(1-a));
    }
   }
 }
}
