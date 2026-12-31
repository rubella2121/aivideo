#include <bits/stdc++.h>
using namespace std;
constexpr float PI=3.1415926536f,Tau=2*PI;
float sat(float v){return max(0.f,min(1.f,v));}
float sq(float v){return v*v;}
float sm(float a,float b,float x){x=sat((x-a)/(b-a));return x*x*(3-2*x);}
float gs(float x){return expf(-x*x);}
float pulse(float x,float a,float b){return gs((x-a)/b);}
float rnd(unsigned j){j=(j^61)^(j>>16);j*=9;j^=j>>4;j*=0x27d4eb2d;j^=j>>15;return (j&0xFFFFFF)*5.96046448e-8f;}
struct V{
 float x,y,z;
 V(float x=0,float y=0,float z=0):x(x),y(y),z(z){}
 V operator+(V a)const{return {x+a.x,y+a.y,z+a.z};}
 V operator-(V a)const{return {x-a.x,y-a.y,z-a.z};}
 V operator-()const{return {-x,-y,-z};}
 V operator*(float a)const{return {x*a,y*a,z*a};}
 V operator*(V a)const{return {x*a.x,y*a.y,z*a.z};}
 V operator/(float a)const{return *this*(1/a);}
 V&operator+=(V a){return *this=*this+a;}
 float len()const{return sqrtf(x*x+y*y+z*z);}
};
V wt(1,1,1),X(1,0,0),Y(0,1,0),Z(0,0,1);
float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
V cross(V a,V b){return {a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
V norm(V v){return v/(v.len()+1e-11f);}
V mix(V a,V b,float t){return a+(b-a)*t;}
float mix(float a,float b,float t){return a+(b-a)*t;}
V hex(int k){return V(k>>16,(k>>8)&255,k&255);}
struct T{
 V p,i=X,j=Y,k=Z;
 V d(V v)const{return i*v.x+j*v.y+k*v.z;}
 V operator()(V v)const{return p+d(v);}
 T operator*(T m)const{return {(*this)(m.p),d(m.i),d(m.j),d(m.k)};}
};
T at(V p){return {p};}
T sc(float z){return {{},X*z,Y*z,Z*z};}
T rx(float a){float c=cosf(a),s=sinf(a);return {{},X,Y*c+Z*s,Z*c-Y*s};}
T ry(float a){float c=cosf(a),s=sinf(a);return {{},X*c-Z*s,Y,Z*c+X*s};}
T rz(float a){float c=cosf(a),s=sinf(a);return {{},X*c+Y*s,Y*c-X*s,Z};}
T seg(V a,V b,V towards=Z){
 V j=norm(b-a);if(abs(dot(j,towards))>.991) towards=Y;
 V i=norm(cross(j,towards));return {a,i,j,cross(i,j)};
}
V curve(V a,V b,V c,float t){return mix(mix(a,b,t),mix(b,c,t),t);}
V ik(V a,V b,V pole,float u,float v){
 V f=norm(b-a);float t=max(.001f,(a-b).len()),k=(sq(u)-sq(v)+sq(t))/(2*t);
 return a+f*k+norm(pole-f*dot(f,pole))*sqrtf(max(0.f,u*u-k*k));
}
float noiseTable[1024*1024];
inline float noise(float x,float y){
 x+=65536;y+=65536;int ix=int(x),iy=int(y);
 x-=ix;y-=iy;int i=(ix&1023),ii=(ix+1)&1023,j=(iy&1023)*1024,jj=((iy+1)&1023)*1024;
 return mix(mix(noiseTable[i+j],noiseTable[ii+j],x),mix(noiseTable[i+jj],noiseTable[ii+jj],x),y);
}
float fb(float x,float y){return noise(x,y)*.49+noise(x*2.07,y*2.07)*.26+noise(x*4.3,y*4.3)*.13+noise(x*8.9,y*8.9)*.08+noise(x*19.2,y*19.2)*.04;}
enum{CLOTH,SKIN,METAL,GOLD,HAIR,ROCK,GLASS,GLOW,FIRE,LEAF,WOOD,EARTH,INK};
struct Vert{V p,n,color;float u,v;};
struct Tri{int a,b,c,m;};
vector<Vert> verts;vector<Tri> tris;
int vertex(V p,V n,V col,float u=0,float v=0){verts.push_back({p,n,col,u,v});return verts.size()-1;}
void tri(int a,int b,int c,int m){tris.push_back({a,b,c,m});}
void grid(int s,int rows,int cols,int m){
 for(int j=1;j<rows;j++)for(int i=1;i<cols;i++){
  int k=s+j*cols+i;tri(k-1-cols,k-cols,k,m);tri(k-1-cols,k,k-1,m);
 }
}
void quad(V a,V b,V c,V d,V col,int m){
 V n=norm(cross(b-a,c-a));int u=vertex(a,n,col);vertex(b,n,col,(b-a).len(),0);
 vertex(c,n,col,(b-a).len(),(c-b).len());vertex(d,n,col,0,(d-a).len());
 tri(u,u+1,u+2,m);tri(u,u+2,u+3,m);
}
void box(T f,V e,V c,int m=METAL){
 V a=f.i*e.x,b=f.j*e.y,d=f.k*e.z,o=f.p;
 for(int k:{-1,1}){
  V v=o+d*k;quad(v-a-b,v+a-b,v+a+b,v-a+b,c,m);
  v=o+a*k;quad(v-b-d,v+b-d,v+b+d,v-b+d,c,m);
  v=o+b*k;quad(v-a-d,v+a-d,v+a+d,v-a+d,c,m);
 }
}
struct Row{float h,r,w,z=0;};
void profile(T f,initializer_list<Row> rows,V col,int m,int sides=16,float fold=0){
 int s=verts.size(),n=rows.size();auto r=rows.begin();
 for(int k=0;k<n;k++){
  auto [h,x,y,z]=r[k];int lo=max(0,k-1),hi=min(k+1,n-1);
  for(int i=0;i<=sides;i++){
   float a=Tau*i/sides,b=sinf(a),d=cosf(a),w=1+fold*sin(a*8+2*h);
   V N=norm(cross({b*(r[hi].r-r[lo].r),r[hi].h-r[lo].h,d*(r[hi].w-r[lo].w)+r[hi].z-r[lo].z},{-d*y,0,b*x}));
   vertex(f({b*x*w,h,z+d*y*w}),norm(f.d(N)),col*(1+.45*(w-1)),a*.115,h);
  }
 }
 grid(s,n,sides+1,m);
}
void ball(T f,V r,V col,int m=SKIN,int sides=12){
 int s=verts.size(),n=sides/2;
 for(int j=0;j<=n;j++){
  float b=PI*(j*1.f/n-.5),z=cosf(b),y=sinf(b);
  for(int i=0;i<=sides;i++){
   float a=Tau*i/sides;V u(sinf(a)*z,y,cosf(a)*z);
   vertex(f(u*r),norm(f.d({u.x/r.x,u.y/r.y,u.z/r.z})),col,a*.11,b*.12);
  }
 }
 grid(s,n+1,sides+1,m);
}
void rod(V a,V b,float r,float w,V col,int m=METAL,int sides=9){
 float l=(a-b).len();if(l<.00001)return;
 profile(seg(a,b),{{0,r,r},{l,w,w}},col,m,sides);
}
void ring(T f,float r,float w,V c,int m=GOLD,int n=40,int d=6){
 int s=verts.size();
 for(int j=0;j<=n;j++){
  T g=f*rz(j*Tau/n);for(int i=0;i<=d;i++){
   V u(cosf(i*Tau/d),0,sinf(i*Tau/d));vertex(g(X*r+u*w),norm(g.d(u)),c,j*.023,i*.003);
  }
 }
 grid(s,n+1,d+1,m);
}
void lock(T f,V p,V q,V r,float w,float e,V col,int mat=HAIR,int n=7,V face=Z,float thick=.63){
 int s=verts.size();
 for(int i=0;i<=n;i++){
  float t=float(i)/n;V pos=curve(p,q,r,t);V dir=norm(mix(q-p,r-q,t));
  V a=norm(cross(dir,face));if(a.len()<.2)a=X;
  V b=norm(cross(a,dir));float rad=mix(w,e,t)*(1+.31*sinf(t*PI));
  for(int k=0;k<=6;k++){
   float l=Tau*k/6;V v=a*sinf(l)+b*cosf(l);
   vertex(f(pos+(a*sinf(l)+b*(cosf(l)*thick))*rad),norm(f.d(v)),col*(.81+.21*t),.003*k,.26*t);
  }
 }
 grid(s,n+1,7,mat);
}
struct Camera{
 V eye,forward,right,up;float focal;
 void look(V pos,V aim,float field,float tilt=0){
  eye=pos;forward=norm(aim-pos);
  V r=norm(cross(forward,Y)),u=norm(cross(r,forward));right=r*cosf(tilt)+u*sinf(tilt);up=u*cosf(tilt)-r*sinf(tilt);focal=.5/tanf(field*.5*PI/180);
 }
 V proj(V p,int w,int h)const{
  V a=p-eye;float z=dot(a,forward),s=h*focal/max(.003f,z);
  return {w*.5f+dot(a,right)*s,h*.5f-dot(a,up)*s,z};
 }
 V ray(float x,float y,int w,int h)const{return norm(forward+(right*(x-w*.5f)-up*(y-h*.5f))/(h*focal));}
};
struct Lamp{V p,c;float r;};
struct Drop{V a,b,c;float w;};
struct Wave{V p;float t,power;};
Camera cam;
float t,rt,lightning,fog,focus,dof,exposure;
int env;bool wet;
V sky1,sky2,sun,key,amb,shadecenter;
float shadowWidth;
vector<Lamp> lamps;vector<Drop> drops;vector<Wave> waves;
void lamp(V p,V c,float r){lamps.push_back({p,c,r});}
void line(V a,V b,V c,float w=.003){drops.push_back({a,b,c,w});}
void setup(int e){
 env=e;verts.clear();tris.clear();lamps.clear();drops.clear();waves.clear();
 lightning=0;focus=4;dof=0;exposure=1;wet=e>=2;fog=.039;shadecenter={0,1,0};shadowWidth=6;
 sky1=hex(0x0d172f);sky2=hex(0xadbcd7);amb=V(.48,.55,.78);sun=norm({-4,7,3});key=V(.96,.83,.71);
 if(e==0){sky1=hex(0x531724);sky2=hex(0xff7641);fog=.079;sun=norm({-2,2,-3});amb={.59,.39,.38};key={1.42,.87,.41};}
 if(e==1){sky1=hex(0x071020);sky2=hex(0x5e8497);fog=.074;sun=norm({-2,5,-3});amb={.37,.46,.52};key={.92,1.23,1.52};}
 if(e==2){sky1=hex(0x04071d);sky2=hex(0x958cb6);fog=.025;amb={.42,.45,.62};sun=norm({-3,6,-3});key={1.46,1.13,.78};}
 if(e==3){sky1=hex(0x081328);sky2=hex(0x65bccc);fog=.045;sun=norm({2,5,-4});amb={.42,.56,.65};key={1.16,1.45,1.66};}
}
