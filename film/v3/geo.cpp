#include <cmath>
#include <algorithm>
using namespace std;
using B=unsigned char;
float sat(float x){return max(.0f,min(1.f,x));}
float sq(float x){return x*x;}
float sharp(float x,float k){return expf(-x*x*k);}
struct V{float x,y,z,u,v,a,b,c;};
extern "C" void geom(B*out,int W,int H,float*depth,B*map,int N,int M,float*tex,V*A,int rows,int cols,int mode,float light){
 auto tri=[&](V a,V b,V c){
  float det=(b.x-a.x)*(c.y-a.y)-(b.y-a.y)*(c.x-a.x);
  if(abs(det)<1e-6f)return;
  int x0=max(0,int(ceil(min({a.x,b.x,c.x})))),x1=min(W-1,int(floor(max({a.x,b.x,c.x}))));
  int y0=max(0,int(ceil(min({a.y,b.y,c.y})))),y1=min(H-1,int(floor(max({a.y,b.y,c.y}))));
  if(x0>x1||y0>y1)return;
  float ix=(c.y-a.y)/det,iy=(a.x-c.x)/det,jx=(a.y-b.y)/det,jy=(b.x-a.x)/det;
  for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){
   float k=ix*(x-a.x)+iy*(y-a.y),l=jx*(x-a.x)+jy*(y-a.y),m=1-k-l;
   if(min(k,min(l,m))<-.00001f)continue;
#define mix(z) (a.z*m+b.z*k+c.z*l)
   int h=y*W+x;float z=mix(z);if(depth[h]<=z)continue;depth[h]=z;
   B *dst=out+h*3;
   float u=mix(u),v=mix(v),nx=mix(a),ny=mix(b),nz=mix(c);
   if(mode==0){
    u=max(0.f,min(N-1.01f,u*N/941));v=max(0.f,min(M-1.01f,v*M/1672));
    int i=u,j=v;u-=i;v-=j;
    auto src=map+(j*N+i)*3,bottom=src+3*N;
    for(int q=0;q<3;q++){
     float value=((src[q]*(1-u)+src[q+3]*u)*(1-v)+(bottom[q]*(1-u)+bottom[q+3]*u)*v);
     dst[q]=clamp(value*nx+ny*(q==0?1:.83)+nz*(q==2?1.:.58),0.,255.);
    }
   }else{
    float*r=tex+4*((int(4096+v*780)&1023)*1024+(int(4096+u*630)&1023));
    float ang=u*6.2831853f;
    float split=.758f+.019f*sinf(v*6)+.005*sinf(v*23)+.002*sin(86*v);
    float delta=abs(u-split);
    bool seam=mode==1&&delta<.0052&&v>.02f;
    nx+=r[1]*.31f;ny+=r[2]*.32f;
    if(seam)nx+=.42f*sinf((u-split)*777);
    float n=1/sqrtf(sq(nx)+sq(ny)+sq(nz));
    nx*=n;ny*=n;nz*=n;
    if(nz>0){nx=-nx;ny=-ny;nz=-nz;}
    float sky=sat(-.74f*nx-.59f*ny-.29f*nz);
    float spec=sharp(nx+.43,47)*sharp(ny+.37f,19);
    float glint=sharp(nx-.39,128)*sat(.52f-.6f*ny)+.56f*sharp(nx+.09,88);
    float rim=sq(sat(1+nz));
    float g=(.91f+.15f*sin(412*v)+.052f*sin(890*v))*(.39f+.65f*r[0]);
    float a1=(.24+.64*sky)*g,reflection=glint*.88f+spec*2.45f;
    if(mode==2){reflection*=.076;a1*=.34;rim*=.21;}
    if(mode==3){reflection*=.70;a1*=.82;}
    if(mode==4){reflection*=.49;a1*=.69;}
    float rr=188*a1+232*reflection+201*rim,gg=116*a1+168*reflection+228*rim,bb=43*a1+98*reflection+244*rim;
    if(seam){rr=158*a1+180*reflection+139*rim+62;gg=rr*1.04;bb=rr*1.14;}
    if(!seam&&mode==1&&delta<.0075&&v>.02f){rr*=.31;gg*=.31;bb*=.31;}
    if(mode==4){rr*=.61;gg*=.60;bb*=.71;}
    float V=light*(.77f+.23f*r[0]);float hilite=75*max(0.f,r[3])+105*rim+2;
    dst[2]=min(255.f,rr*V+hilite);dst[1]=min(255.f,gg*V+hilite);dst[0]=min(255.f,bb*V+hilite+6);
   }
  }
 };
 for(int j=1;j<rows;j++)for(int i=1;i<cols;i++){
  auto p=A+j*cols+i;
  tri(p[-cols-1],p[-cols],p[0]);tri(p[-cols-1],p[0],p[-1]);
 }
}
extern "C" void water(B*dst,int W,int H,int y0,float t,float phase,float power){
 float scale=W/941.f;
 for(int y=max(0,y0+1);y<H;y++){
  float d=(y-y0)/scale;
  float a=3.91f*sin(d*.121f-6*t)+3.39f*sin(d*.348f-8*t)+5.59f*sin(d*.243f-3.51f*t);
  for(int x=0;x<W;x++){
   float b=a+6.8f*sinf(10*t+d*.35f+x*.024f)+.9f*sinf(x*.073f-d*.36f+4*t);
   int X=clamp(int(x+.95f*b*scale),0,W-1),Y=clamp(int(2*y0-y+1.48f*b*scale),0,y0);
   B*q=dst+3*(Y*W+X);B*p=dst+3*(y*W+x);
   float glint=sq(sat(b*.095f-.56f))*.54f;
   float L=.67f+.13f*sin(t*2+d*.19f)+.12f*sin(b*.18f);
   for(int c=0;c<3;c++)p[c]=min(255.f,q[c]*L+glint*180+8+9*(2-c));
  }
 }
}
