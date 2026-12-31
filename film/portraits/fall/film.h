#include <bits/stdc++.h>
using namespace std;
using F=float;
constexpr F pi=3.14159265359f, floorz=-17.75f;
struct V {
 F x=0,y=0,z=0;
 V()=default; V(F a,F b,F c):x(a),y(b),z(c){} V(F a):x(a),y(a),z(a){}
 V operator+(V b)const{return {x+b.x,y+b.y,z+b.z};}
 V operator-(V b)const{return {x-b.x,y-b.y,z-b.z};}
 V operator-()const{return {-x,-y,-z};}
 V operator*(F a)const{return {x*a,y*a,z*a};}
 V operator*(V b)const{return {x*b.x,y*b.y,z*b.z};}
 V operator/(F a)const{return (*this)*(1.f/a);}
 V& operator+=(V b){*this=*this+b;return *this;}
};
F dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
V cross(V a,V b){return V(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
F len(V a){return sqrtf(dot(a,a));}
V unit(V a){return a*(1/sqrtf(max(dot(a,a),1e-17f)));}
F sat(F a){return min(1.f,max(0.f,a));}
F sq(F a){return a*a;}
F bell(F a){return expf(-a*a);}
template<class T>T mix(T a,T b,F f){return a+(b-a)*f;}
F smooth(F a){return a*a*(3-2*a);}
F sm(F a,F b,F t){return smooth(sat((t-a)/(b-a)));}
F frac(F a){return a-floorf(a);}
F pos(F a){return max(0.f,a);}
F power(F x,F n){return powf(max(0.f,x),n);}
uint32_t hash32(uint32_t x){x^=x>>16;x*=0x7feb352d;x^=x>>15;x*=0x846ca68b;x^=x>>16;return x;}
F rnd(int x){return (hash32(x)&0xffffff)*(1.f/16777216);}
F rand2(int a,int b){return rnd(a+316631*b);}
F noise(float x,float y){
 int ax=floorf(x),ay=floorf(y);x=smooth(x-ax);y=smooth(y-ay);
 return mix(mix(rand2(ax,ay),rand2(ax+1,ay),x),mix(rand2(ax,ay+1),rand2(ax+1,ay+1),x),y);
}
F fb(F x,F y){
 F h=.0f,amp=.52;
 for(int i=0;i<5;i++){
 h+=amp*noise(x,y);F u=x;x=1.61f*x-1.29f*y+13.2f;y=1.29f*u+1.61f*y-31.4f;amp*=.48f;
 }return h;
}
V sqr(V a){return a*a;}
struct M{
 F a[16];
 V rot(V p) const {return V(a[0]*p.x+a[1]*p.y+a[2]*p.z,a[4]*p.x+a[5]*p.y+a[6]*p.z,a[8]*p.x+a[9]*p.y+a[10]*p.z);}
 V off() const{return V(a[3],a[7],a[11]);}
 V operator*(V p)const{return rot(p)+off();}
 V col(int j)const{return V(a[j],a[j+4],a[j+8]);}
 V inv(V p)const{return V(dot(p,col(0)),dot(p,col(1)),dot(p,col(2)));}
 V normal(V p)const{return unit(rot({p.x/max(.000001f,dot(col(0),col(0))),p.y/max(.000001f,dot(col(1),col(1))),p.z/max(.000001f,dot(col(2),col(2)))}));}
};
struct Shot{M mat;F zoom;};
struct Act{F jaw,rounding,blink,h,v,tension,wind,light;};
using Byte=unsigned char;
struct Point{V p,n,c;F u,v;};
struct Tri{int a,b,c,m;};
struct Group{int id,tag,b,e,tr0,tr1;};
struct Fiber{V p,w;F r;};
struct Strand{int first,last,id,type;F tone;};
M moves[240][25];Shot shots[240];Act keys[240];
M *pose;Act act;Shot view;
vector<Group> groups;
vector<Tri> tri;
vector<Point> verts;
vector<V> world,normals,coords,n0,delta[4],strandP;
vector<Fiber> fibers;
vector<Strand> strands;
vector<unsigned char> tex,bump,scar;
int fr=0;
float tt=0,flash,hcharge;
V hammer,keydir,rimdir;
int W,H;
bool boots;
V eye,rightv,up,lookdir;
F focus,lens;
string dir="/dev/shm/prayer/";
void read(void* a,size_t size,FILE* fp){if(fread(a,1,size,fp)!=size)throw runtime_error("read");}
template<class T>void arr(FILE* fp,vector<T>& v,int count){int b=v.size();v.resize(b+count);read(v.data()+b,count*sizeof(T),fp);}
FILE* openfile(string n){auto fp=fopen((dir+n).c_str(),"rb");if(!fp)throw runtime_error(n);return fp;}
void init(){
 FILE*fp=openfile("north.geom");
 for(;;){
  int k[5];read(k,sizeof k,fp);if(!k[0])break;
  auto [type,id,tag,n,q]=k;
  if(type==2){
   vector<int> lens;arr(fp,lens,n);
   int first=fibers.size();arr(fp,fibers,q);
   for(int m:lens){
    strands.push_back({first,first+m,id,tag,rnd(first+1703)});
    first+=m;
   }
   continue;
  }
  int b=verts.size(),ix=tri.size();arr(fp,verts,n);arr(fp,tri,q);
  for(int i=ix;i<tri.size();i++){tri[i].a+=b;tri[i].b+=b;tri[i].c+=b;}
  if(tag==1)for(auto& d:delta)arr(fp,d,n);
  groups.push_back({id,tag,b,b+n,ix,ix+q});
 }
 fclose(fp);
 fp=openfile("transforms.bin");read(moves,sizeof moves,fp);fclose(fp);
 fp=openfile("cameras.bin");read(shots,sizeof shots,fp);fclose(fp);
 fp=openfile("channels.bin");read(keys,sizeof keys,fp);fclose(fp);
 for(int i=0;i<3;i++){
  fp=openfile(i==0?"base.bin":i==1?"norm.bin":"relief.bin");
  arr(fp,i==0?tex:i==1?bump:scar,2048*2048*(i==2?1:3));fclose(fp);
 }
 world.resize(verts.size());normals.resize(verts.size());coords.resize(verts.size());
 strandP.resize(fibers.size());
 cerr<<verts.size()<<" vertices, "<<tri.size()<<" triangles, "<<strands.size()<<" hairs\n";
}
bool active(int id){
 if(boots)return id==0||id==6||id==7||id==8||id==9||id==10||id==18||id==19;
 if(fr>=111&&fr<174)return id>0&&id<=5||id==16||id==10;
 return true;
}
void poseFrame(int n){
 fr=n;tt=n/24.f;act=keys[n];flash=act.light;pose=moves[n];view=shots[n];boots=n<48;
 rightv=view.mat.col(0);up=view.mat.col(1);lookdir=-view.mat.col(2);eye=view.mat.off();
 hammer=pose[10].off();lens=W*view.zoom;
 hcharge=.17*sm(21,44,n)+.51*bell((n-46)/6.f)+.48*bell((n-81)/4.f)+.81*sm(164,191,n)+flash*.21;
 keydir=unit(V(-.804,-.813,.766));rimdir=unit(V(.784,.622,.457));
 focus=dot((n<68?hammer:n<92?pose[11].off():n<176?pose[2]*V(0,-.22,0):n<208?pose[2].off():hammer)-eye,lookdir);
 for(auto q:groups){
  if(!active(q.id))continue;
  auto m=pose[q.id];
  for(int i=q.b;i<q.e;++i){
   V p=verts[i].p;
   if(q.tag==1){
    int j=i-q.b;
    p+=delta[0][j]*act.tension+delta[1][j]*act.jaw+delta[2][j]*act.rounding+delta[3][j]*act.blink;
    normals[i]=V(0);
   }else {
    if(q.tag==4)p.z-=act.blink*.045f;
    normals[i]=m.normal(verts[i].n);
   }
   world[i]=m*p;
  }
  if(q.tag==1){
   for(int i=q.tr0;i<q.tr1;i++){
    auto a=tri[i];V g=cross(world[a.b]-world[a.a],world[a.c]-world[a.a]);
    normals[a.a]+=g;normals[a.b]+=g;normals[a.c]+=g;
   }
   for(int i=q.b;i<q.e;i++)normals[i]=unit(normals[i]);
  }
 }
 if(boots)return;
 for(auto& s:strands){
  if(!active(s.id))continue;
  M& m=pose[s.id];float off=s.tone*6.283f;
  F sway=sin(tt*5+off)*.102f,blow=sin(4.8f*tt+off*.47f)*.055f;
  for(int i=s.first;i<s.last;i++){
   auto& f=fibers[i]; V p=f.p+f.w*act.wind;
   F h=F(i-s.first)/(s.last-s.first);
   if(s.id==2){
    if(s.type==1||s.type==2||s.type==17||s.type==19){p.x+=h*h*sway;p.z+=h*h*blow;}
    if(s.type==5||s.type==6||s.type==16){p.z-=act.jaw*.031f*(1-h);p.x+=sway*.16f*h;}
    if(s.type==8)p.y-=.021f*act.rounding*(1-h);
   }else if(s.id==1)p.x+=h*h*sway*.77;
   else if(s.type==11)p.x+=h*h*sway;
   strandP[i]=m*p;
  }
 }
}
V project(V p){V r=p-eye;F z=dot(r,lookdir);F k=lens/z;return V(W*.5f+k*dot(r,rightv),H*.5f-k*dot(r,up),z);}
V ray(int x,int y){return unit(lookdir+rightv*((x-W*.5f)/lens)-up*((y-H*.5f)/lens));}
struct Hit{float z=1e5;int id=-1;float b=0,c=0;};
struct Buffer{
 int w=0,h=0; vector<Hit> hits;
 void setup(int x,int y){w=x;h=y;hits.resize(x*y);fill(hits.begin(),hits.end(),Hit{});}
};
Buffer out,shade,mirror;
V shCenter,shX,shY;F shScale;
V sunProj(V p){p=p-shCenter;return {shade.w*.5f+dot(p,shX)*shScale,shade.h*.5f+dot(p,shY)*shScale,55.f-dot(p,keydir)};}
V reflectP(V p){p.z=2*floorz-p.z;V q=project(p);return V(.5f*q.x,.5f*q.y,q.z);}
template<int pass>V image(V p){if(pass==1)return sunProj(p);if(pass==2)return reflectP(p);return project(p);}
template<int pass>void mesh(Buffer &b){
 int w=b.w,h=b.h;
 for(auto g:groups){
  if(!active(g.id))continue;
  for(int i=g.b;i<g.e;i++)coords[i]=image<pass>(world[i]);
  for(int t=g.tr0;t<g.tr1;t++){
   auto a=tri[t];
   V p=coords[a.a],q=coords[a.b],r=coords[a.c];
   if(min({p.z,q.z,r.z})<.096f)continue;
   int xl=max(0,(int)ceilf(min({p.x,q.x,r.x}))),xr=min(w-1,(int)floorf(max({p.x,q.x,r.x})));
   int yl=max(0,(int)ceilf(min({p.y,q.y,r.y}))),yr=min(h-1,(int)floorf(max({p.y,q.y,r.y})));
   if(xl>xr||yl>yr)continue;
   F det=(q.x-p.x)*(r.y-p.y)-(q.y-p.y)*(r.x-p.x);
   if(abs(det)<1e-8f)continue;
   F dx=(r.y-p.y)/det,dy=(p.x-r.x)/det,ex=(p.y-q.y)/det,ey=(q.x-p.x)/det;
   F zp=1/p.z,zq=1/q.z,zr=1/r.z;
   for(int y=yl;y<=yr;y++){
    F u=(xl-p.x)*dx+(y-p.y)*dy,v=(xl-p.x)*ex+(y-p.y)*ey;
    auto hit=b.hits.data()+y*w;
    for(int x=xl;x<=xr;x++,u+=dx,v+=ex){
     F k=1-u-v;if(min({u,v,k})<-.000012f)continue;
     F depth=pass==1?k*p.z+u*q.z+v*r.z:1/(k*zp+u*zq+v*zr);
     if(depth<hit[x].z)hit[x]={depth,t,u*zq*depth,v*zr*depth};
    }
   }
  }
 }
}
// Project thick tapered strand segments with perspective depth.
template<int pass>void hair(Buffer& b){
 if(boots)return;
 int w=b.w,h=b.h;
 for(int j=0;j<strands.size();j++){
  auto s=strands[j];if(!active(s.id))continue;
  V p=image<pass>(strandP[s.first]);
  for(int i=s.first+1;i<s.last;++i){
   V a=p;p=image<pass>(strandP[i]);
   if(min(a.z,p.z)<.12f)continue;
   if(max(p.x,a.x)<-4||min(p.x,a.x)>=w+4||max(a.y,p.y)<-4||min(p.y,a.y)>=h+4)continue;
   F thick=fibers[i-1].r*(pass==1?shScale:lens/a.z);
   F ax=p.x-a.x,ay=p.y-a.y,L=max(abs(ax),abs(ay));
   int n=min(8192,max(1,int(L+1)));
   F ir=1.f/n;F t=max(.49f,thick*1.01f);
   F sx=ax*ir,sy=ay*ir,sz=(p.z-a.z)*ir;
   F x=a.x,y=a.y,z=a.z;
   bool horizontal=abs(ax)>abs(ay);
   if(pass==1||t<.68f){
    for(int k=0;k<n;k++,x+=sx,y+=sy,z+=sz){
     int xx=int(x+.5f),yy=int(y+.5f);if((unsigned)xx>=w||(unsigned)yy>=h)continue;
     auto& hit=b.hits[yy*w+xx];if(z<hit.z)hit={z,-2-i,F(j),0};
    }
   }else{
    t*=1+.38f*min(abs(ax),abs(ay))/(L+.0001f);
    for(int k=0;k<n;k++,x+=sx,y+=sy,z+=sz){
     int x1=int(x+.5f),y1=int(y+.5f);
     int l=ceilf((horizontal?y:x)-t),r=floorf((horizontal?y:x)+t);
     for(int u=l;u<=r;u++){
      int xx=horizontal?x1:u,yy=horizontal?u:y1;
      if((unsigned)xx>=w||(unsigned)yy>=h)continue;
      auto& hit=b.hits[yy*w+xx];if(z<hit.z)hit={z,-2-i,F(j),((horizontal?y:x)-u)/t};
     }
    }
   }
  }
 }
}
F visibility(V p,float bias){
 V a=sunProj(p);int x=int(a.x),y=int(a.y),s=shade.w;
 if(x<=2||x>=s-3||y<=2||y>=s-3)return 1;
 auto u=shade.hits.data()+x+y*s;
 F z=a.z-bias;
 auto f=[&](int k){return sat(.5f+(u[k].z-z)*54);};
 return mix(mix(f(0),f(1),a.x-x),mix(f(s),f(s+1),a.x-x),a.y-y)*.68f+(f(-s-1)+f(2-s)+f(s*2-1)+f(s*2+2))*.08f;
}
