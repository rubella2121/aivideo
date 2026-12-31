#include "world.h"
struct Pixel{float z;int id;float a,b;};
struct Buffer{
 int w,h;vector<Pixel> pix;vector<V> colors;
 void size(int W,int H){w=W;h=H;pix.resize(w*h);colors.resize(w*h);clear();}
 void clear(){fill_n(pix.begin(),w*h,Pixel{10000,-1,0,0});}
 V sample(int x,int y){return colors[clamp(y,0,h-1)*w+clamp(x,0,w-1)];}
};
Buffer film,mirror,shadow;
vector<V> projected;
V lightX,lightY;
V lproj(V a){
 a=a-shadecenter;float k=shadow.w/shadowWidth;
 return {shadow.w*.5f+dot(a,lightX)*k,shadow.h*.5f+dot(a,lightY)*k,120-dot(a,sun)};
}
template<bool ortho>
void raster(Buffer& b,Camera cam){
 int W=b.w,H=b.h;projected.resize(verts.size());
 for(int i=0;i<verts.size();i++)projected[i]=ortho?lproj(verts[i].p):cam.proj(verts[i].p,W,H);
 for(int id=0;id<tris.size();id++){
  auto [u,v,w,m]=tris[id];
  V a=projected[u],d=projected[v],c=projected[w];
  if(ortho&&(m==GLOW||m==FIRE))continue;
  if(min(a.z,min(d.z,c.z))<.012)continue;
  int x0=max(0,int(ceil(min({a.x,d.x,c.x})))),x1=min(W-1,int(floor(max({a.x,d.x,c.x}))));
  int y0=max(0,int(ceil(min({a.y,d.y,c.y})))),y1=min(H-1,int(floor(max({a.y,d.y,c.y}))));
  if(x1<x0||y1<y0)continue;
  float det=(d.x-a.x)*(c.y-a.y)-(c.x-a.x)*(d.y-a.y);
  if(fabsf(det)<1e-6)continue;
  float ix=(c.y-a.y)/det,iy=(a.x-c.x)/det,jx=(a.y-d.y)/det,jy=(d.x-a.x)/det;
  float du=1/a.z,dv=1/d.z,dw=1/c.z;
  for(int y=y0;y<=y1;y++){
   Pixel *out=b.pix.data()+y*W;
   float i=ix*(x0-a.x)+iy*(y-a.y),j=jx*(x0-a.x)+jy*(y-a.y);
   for(int x=x0;x<=x1;x++,i+=ix,j+=jx){
    float k=1-i-j;if(k<-.000013||min(i,j)<-.000013)continue;
    float z=ortho?a.z*k+d.z*i+c.z*j:1/(du*k+dv*i+dw*j);
    if(z>=out[x].z)continue;
    out[x]={z,id,i*dv*z,j*dw*z};
   }
  }
 }
}
float visibility(V p,float bias){
 V a=lproj(p);int x=int(a.x),y=int(a.y);
 if(x<1||x>=shadow.w-2||y<1||y>=shadow.h-2)return 1;
 Pixel* k=&shadow.pix[y*shadow.w+x];float z=a.z-bias;
 return mix(mix(float(k->z>z),float(k[1].z>z),a.x-x),mix(float(k[shadow.w].z>z),float(k[shadow.w+1].z>z),a.x-x),a.y-y);
}
V sky(V d){
 float e=d.y,high=powf(sat(1-abs(e)),4.f);
 float x=(d.x+.34*d.z)*4/(.20+abs(e)),z=(d.z-.1*d.x)*4/(.20+abs(e));
 float A=fb(x+.26*t,z+.102*t),b=fb(x*2.2+A*4,z*2.2-.21*t),c=.6*A+.4*b;
 V col=mix(sky1,sky2,.18+.76*high);
 if(env==2){
  float f=d.y+.34*d.x-.44-.14*d.z;
  float g=gs(f*7)*(.19+1.6*sm(.33,.72,c));
  col+=V(49,58,98)*(g+.27*c)+V(62,24,51)*(g*sm(.52,.68,b));
  float r=noise(floor(x*96),floor(z*96));
  if(r>.992)col+=V(172,200,255)*(1-.6*high)*(.69+.28*sinf(x*3+t*2.1));
 }else if(env!=1){
  col=col*(.40+.8*sm(.32,.59,c));
  if(env==0)col+=V(226,81,18)*(sm(.39,.76,c)*(.28+high));
  if(env==3)col+=V(52,99,117)*(sm(.48,.67,c)*.78+lightning*(.74+c));
 }
 float l=max(0.f,dot(d,sun));return col+key*(powf(l,34)*116+powf(l,354)*280);
}
V shade(Buffer &buf,Pixel q,int x,int y,Camera &cam){
 if(q.id<0)return sky(cam.ray(x,y,buf.w,buf.h));
 auto [a,b,c,m]=tris[q.id];auto &u=verts[a],&v=verts[b],&w=verts[c];float I=1-q.a-q.b;
 #define interp(n) (u.n*I+v.n*q.a+w.n*q.b)
 V p=interp(p),n=norm(interp(n)),base=interp(color);
 float d=(cam.eye-p).len();V view=(cam.eye-p)/d;
 if(dot(view,n)<0)n=-n;
 float f=1-expf(-fog*d);
 if(m==GLOW||m==FIRE)return mix(base*(m==FIRE?1.43:1.19),sky2,f*.73);
 if(m==INK)return mix(base,sky2,f*.72);
 float U=interp(u),V0=interp(v);
 #undef interp
 float u0=U*220,v0=V0*220;
 float broad=noise(u0*.051,v0*.051),fine=noise(u0,v0);
 float grain=.6*broad+.4*fine;
 float metal=m==METAL||m==GOLD,rough=m==ROCK||m==EARTH;
 float shine=metal?.63:m==SKIN?.081:m==HAIR?.18:m==GLASS?.59:rough?.19:.035;
 if(rough){
  float e=fb(u0*.10+1.5*broad,v0*.1);
  base=base*(.51+.96*grain);
  if(e<.397&&n.y>.24&&m==ROCK)base=mix(base,V(54,79,37)*(.68+fine),.72);
  if(abs(e-.49f)<.008f&&broad<.58)base=base*.36;
 }else if(metal){
  base=base*(.68+grain*.62);
  float rust=sm(.57,.83,grain);
  float scratch=noise(U*670+V0*980,V0*58);base=base*(.77+.36*fine);
  if(scratch<.12f)base=base*.5;
  if(scratch>.91f)base+=V(36,31,24);
  if(m==GOLD)base=base*(.94+.20*broad);
  if(m!=GOLD)base=mix(base,V(113,48,25),.61*rust);
 }else if(m==CLOTH||m==HAIR){
  base=base*(.66+grain*.55+.116*noise(U*670,V0*28));
 }
 float edge=1-sat(dot(n,view));
 float angle=dot(n,sun);
 float vis=visibility(p+n*.003,.003+shadowWidth*.0018*(1-abs(angle)));
 float diffuse=vis*(.86*sm(-.21,.49,angle)+.18*sat(angle));
 V lum=amb*(.77+.24*n.y)+key*diffuse;
 float horizon=sm(-.04,.17,p.y);
 if(env!=1)lum=lum*(.62+.38*horizon);
 V hv=norm(view+sun);
 float sp=powf(max(.0f,dot(hv,n)),metal?62.f:24.f)*vis;
 float rim=edge*edge*sat(.51+angle)*(.49+.51*vis);
 V gleam=key*((sp*260+edge*edge*edge*52)*shine+rim*(m==HAIR?125:82));
 if(metal){
  V ref=n*(dot(n,view)*2)-view;
  float band=gs((ref.y-.42f+.13f*broad)*11);
  gleam+=mix(sky1,sky2,sat(.47+ref.y))*(.19+.27*edge+.55*band);
 }
 for(auto &l:lamps){
  V dist=l.p-p;float r=dot(dist,dist)/(l.r*l.r);if(r>35)continue;
  V dir=norm(dist);float lam=dot(n,dir);
  V intensity=l.c*(1.f/(1+3*r));
  lum+=intensity*(.15+.92*sm(-.19,.72,lam));
  if(lam>0)gleam+=intensity*(shine*220*powf(max(0.f,dot(n,norm(view+dir))),24));
 }
 V out=base*lum+gleam;
 if(lightning>0)out+=V(.65,.88,1)*(lightning*(29+100*edge)+sat(n.y)*42*lightning);
 if(m==SKIN)out+=V(16,4,3)*(.7+edge);
 if(m==METAL||m==GOLD)out=out*(.82+.29*grain);
 if(m==SKIN)out=out*(.94+.097*fine);
 return mix(out,sky2+V(65,105,170)*lightning,f*.9);
}
void scene(Buffer& b,Camera camera,bool ref=false){
 b.clear();raster<false>(b,camera);
 for(int y=0;y<b.h;y++)for(int x=0;x<b.w;x++){
  int id=y*b.w+x;b.colors[id]=shade(b,b.pix[id],x,y,camera);
 }
}
void water(){
 int W=film.w,H=film.h;Camera refl=cam;
 refl.eye.y*=-1;refl.forward.y*=-1;refl.up.y*=-1;refl.right.y*=-1;
 scene(mirror,refl,true);
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){
  V r=cam.ray(x,y,W,H);if(r.y>=-.005)continue;
  float l=-cam.eye.y/r.y;int id=y*W+x;
  if(l*dot(cam.forward,r)>film.pix[id].z+.002)continue;
  V p=cam.eye+r*l;
  float v=noise(p.x*13+t,p.z*71+t*1.8f);
  float D=env==3?1.9:.29;
  float a=D*(sinf(p.x*8+p.z*17+t*4)+.51*sinf(p.z*26+t*7)+v-.63),b=D*(cosf(10*p.x-t*3+p.z*13)+.28*cosf(t*6-p.z*23));
  float glitter=0;
  for(auto &z:waves){
   V u=p-z.p;float R=u.len(),k=z.t-R*.60;if(k<0||k>1.7)continue;
   float c=sinf(k*24)*z.power*expf(-2.25*k)*sm(0,.08,R);
   a+=u.x/(R+.006)*c;b+=u.z/(R+.006)*c;glitter+=max(0.f,c)*16;
  }
  V C=mirror.sample(int((x+a*W*.006)*mirror.w/W),int((y+b*H*.011)*mirror.h/H));
  V n=norm(V(.023*a,1,.051*b));
  float vis=visibility(p,.02);
  V col=mix(sky1*.46,C,.39+.51*powf(1+min(0.f,r.y),2));
  col=col*(.52+.48*vis)+V(.96,1,1.2)*(glitter+v*5);
  for(auto& z:lamps){
   V d=z.p-p; float f=dot(d,d)/sq(z.r);if(f>50)continue;
   col+=z.c*((12+138*powf(sat(dot(n,norm(norm(d)-r))),48))/(1+f));
  }
  film.colors[id]=mix(col,sky2,sm(20,150,l)*.57);
  film.pix[id].z=l*dot(r,cam.forward);
 }
}
void particles(){
 int W=film.w,H=film.h;
 for(auto &q:drops){
  V a=cam.proj(q.a,W,H),b=cam.proj(q.b,W,H);
  if(min(a.z,b.z)<.09)continue;
  int n=clamp(int(max(abs(a.x-b.x),abs(a.y-b.y))),1,H);
  float width=clamp(q.w*H*cam.focal/a.z,.31f,9.f);int k=width+1;
  for(int l=0;l<=n;l++){
   V m=mix(a,b,l*1.f/n);int u=int(m.x),v=int(m.y);
   if(u<-k||v<-k||u>=W+k||v>=H+k)continue;
   for(int y=max(0,v-k);y<=min(H-1,v+k);y++)for(int x=max(0,u-k);x<=min(W-1,u+k);x++){
    int id=y*W+x;if(film.pix[id].z<m.z-.009)continue;
    float amt=sat(1-(sq(x-m.x)+sq(y-m.y))/sq(width+.55f));
    film.colors[id]+=q.c*(amt/(1+width*.48));
   }
  }
 }
}
void finish(unsigned char* output){
 int W=film.w,H=film.h;
 int w=W/6,h=H/6;vector<V> mild(w*h),copy(w*h);
 for(int y=0;y<h;y++)for(int x=0;x<w;x++){
  V c;
  for(int v=0;v<6;v++)for(int u=0;u<6;u++){
   V z=film.colors[(y*6+v)*W+x*6+u];float l=max({z.x,z.y,z.z});
   if(l>146)c+=z*(sat((l-146)/165)/36);
  }
  mild[y*w+x]=c;
 }
 for(int j=0;j<2;j++){
  for(int y=0;y<h;y++)for(int x=0;x<w;x++){
   V p;for(int i=-3;i<=3;i++)p+=mild[y*w+clamp(x+i,0,w-1)];copy[y*w+x]=p*(1.f/7);
  }
  for(int y=0;y<h;y++)for(int x=0;x<w;x++){
   V p;for(int i=-3;i<=3;i++)p+=copy[clamp(y+i,0,h-1)*w+x];mild[y*w+x]=p*(1.f/7);
  }
 }
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){
  int id=y*W+x;
  V c=film.colors[id];float z=film.pix[id].z;
  float k=min(7.f,dof*abs(focus/max(z,.01f)-1));
  if(k>.54&&x>8&&x<W-9&&y>8&&y<H-9){
   for(int a=0;a<12;a++){
    int i=id+int(sinf(2.39996f*a)*k*(.34f+.058*a))*W+int(cosf(2.39996f*a)*k*(.34f+.058*a));
    c+=film.colors[i];
   }
   c=c*(1.f/13);
  }
  float v=1-.25f*(sq((x-W*.5f)/W*1.7f)+sq((y-H*.5f)/H*1.78f));
  V glow=mild[min(h-1,y/6)*w+min(w-1,x/6)];
  c=(c+glow*.51)*v*exposure;
  float grain=(rnd(id+int(t*24)*43341)-.5f)*5;
  auto tone=[&](float p){p=max(0.f,p-6);if(p>203)p=203+52*(1-expf((203-p)*.01923f));return (unsigned char)clamp(p+grain,0.f,255.f);};
  output[id*3]=tone(c.x+2);output[id*3+1]=tone(c.y+3);output[id*3+2]=tone(c.z+8);
 }
}
void draw(unsigned char* output){
 lightX=norm(cross(sun,Y));lightY=cross(sun,lightX);
 shadow.clear();raster<true>(shadow,cam);
 scene(film,cam);
 if(wet)water();
 particles();finish(output);
}
