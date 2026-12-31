#include <cmath>
#include <algorithm>
#include <vector>
#include <cstdint>
using namespace std;
using byte_t=unsigned char;
const float PI=3.14159265359f;
inline float sat(float a){return max(0.f,min(a,1.f));}
inline float sm(float a,float b,float x){float v=sat((x-a)/(b-a));return v*v*(3-2*v);}
inline float sq(float x){return x*x;}
inline float G(float a){return expf(-a*a);}
inline float pulse(float x,float a,float b){return G((x-a)/b);}
inline float ga(float u,float v,float x,float y,float a,float b){float z=sq((u-x)/a)+sq((v-y)/b);return z>8?0:expf(-z);}
inline float rnd(int i,int j){uint32_t x=uint32_t(i)*388471+uint32_t(j)*32004537;x=(x^(x>>17))*0xed5ad4bb;x=(x^(x>>11))*0xac4c1b51;return float(x>>8)/16777216.f;}
float noise(float x,float y){int i=floorf(x),j=floorf(y);x-=i;y-=j;x=x*x*(3-2*x);y=y*y*(3-2*y);return (rnd(i,j)*(1-x)+rnd(i+1,j)*x)*(1-y)+(rnd(i,j+1)*(1-x)+rnd(i+1,j+1)*x)*y;}
struct V{
 float x,y,u,v,light,r,g,b,fog;
};
struct Stage{
 int W,H,N,M,id;
 float t,p,cx,cy,zoom,roll,tx,ty,talk,flash,exposure;
 byte_t *src,*frame;
 V vert(float x,float y){
  float u=x,v=y,dx=0,dy=0,d=.30f,glow=0,r=0,g=0,b=0,lum=1;
  float heat=0,ice=0,haze=0;
  float wind=sin(3.8f*t+x*.013f-y*.009f)+.41f*sin(6.7f*t+x*.029f+y*.02f);
  float breath=sinf(t*3.6f);
  auto lobe=[&](float a,float b,float w,float h){return ga(x,y,a,b,w,h);};
  auto cloth=[&](float amt){dx+=amt*(wind*.6f+breath*.6f);dy+=amt*(wind+sin(x*.02f+5*t));};
  auto lips=[&](float a,float b,float w,float slope,float h){
    float ex=(x-a)/w,ey=(y-b-(x-a)*slope);
    if(abs(ex)>2||abs(ey)>110)return;
    float f=G(ex*1.28f)*G(ey/60);
    float open=talk*1.35f-.28f;
    dy+=f*(sm(-9,11,ey)-.16f)*open*h;
    dx-=f*ex*max(0.f,open)*7;
    dy+=4*sm(0,20,ey)*G(ey/96)*open*G(ex*.65f);
    lum-=min(1.f,max(.0f,talk))*G(ex*1.75f)*G(ey/7)*.44f;
  };
  auto eye=[&](float a,float b0,float w,float h,float slope,float close,float glance){
   float ex=(x-a)/w, e=y-b0-slope*(x-a);
   if(abs(ex)>2||abs(e)>h*3.8)return;
   float f=sm(1.13f,.45f,abs(ex))*G(e/(h*2.2f));
   float k=sm(-h,h,e);
   dy+=f*close*h*(1.24f-2.2f*k);
   float iris=G(ex*1.85f)*G(e/h);
   dx+=iris*glance;
   lum-=.4f*close*iris;
   glow+=.18f*G((e+h*.4f)/4)*G((x-a+8+glance)/6)*(1-close);
  };
  auto liquid=[&](float a,float b0,float tilt,float onset,float value,float strength){
    float X=x-a,Y=(y-b0)/tilt,rad=hypotf(X,Y),dt=t-onset;
    float fall=sm(0,30,rad)*G(rad/880)*sm(1.8f,.7f,dt-rad/460.f);
    if(dt<0||rad<1)return;
    float ang=rad*.054f-dt*25;
    float wave=fall*sm(-.01f,.24f,dt-rad/460)*sinf(ang);
    dy+=value*strength*wave*tilt;
    dx+=value*strength*.3f*wave*X/rad;
    glow+=value*strength*.022f*sq(max(0.f,wave));
  };
  auto water=[&](float start,float strength){
   float w=sm(start,start+75,y)*strength;
   if(w<.001)return;
   float a=noise(x*.012f+t,y*.092f-t*2),b0=noise(x*.04f-t*.9f,y*.26f+3*t);
   dy+=w*((a-.5f)*12+(b0-.5f)*5);
   dx+=w*3*sinf(y*.18f+t*3);
   glow+=w*sq(sat((a*.55f+b0*.45f-.64f)*3))*.40f;
   lum+=w*(a-.5f)*.17f;
  };
  auto smoke=[&](float x0,float y0,float w,float h,float k,float sp){
    float m=lobe(x0,y0,w,h)*k;if(m<.002)return;
    float z=.54f*noise(x*.012f+t*sp,y*.009f+t*.74f)+.31f*noise(x*.031f+sp*t,y*.023f+t*1.5f)+.15f*noise(x*.076f,y*.061f+2*t);
    haze+=m*sm(.14f,.83f,z);
  };
  auto spark=[&](float a,float b0,float k){heat+=k*(lobe(a,b0,190,180)+.44f*lobe(a,b0,450,13)+2*lobe(a,b0,39,39));};
  auto blink=[&](float beat){return pulse(t,beat,.072f);};
  float s,fac;
  switch(id){
  case 11:
    d=.38+.36*lobe(495,457,410,470)+.37*lobe(570,1120,335,360);
    s=sm(1.98,1.2,t)+blink(3.27);
    eye(413,397,55,16,-.24,s,5*sin(5*t));eye(655,359,56,15,-.045,s,6*sin(5*t));
    lips(612,615,104,-.14,18);
    dy+=9*lobe(483,1070,400,470)*breath;
    dx+=7*lobe(582,1190,270,320)*sin(3.1*t);
    heat+=.72f*lobe(850+260*cos(t*3.3),470+270*sin(2*t),300,660)*(.55+.45*sin(t*7));
    ice+=.28*lobe(181,140,381,260)*(.8+.2*sin(9*t));
    smoke(630,727,211,163,pulse(t,2.55,.75)*.47+.25*pulse(t,4.15,.65),.21);
    break;
  case 6:{
    float py=(y-600)/1072;
    d=.10+.77*max(abs(x-470)/507,.72f*abs(py))+.20*lobe(562,1162,70,190);
    float k=sat((t-5.05)/1.36);
    dx+=18*k*lobe(566,1152,67,158);dy+=3*sin(t*13)*lobe(563,1109,56,81);
    for(int j=0;j<5;j++){float z=1.f/(j+1),q=sm(5.67-j*.16,6.34-j*.16,t);
      for(int a:{-1,1}){
        float xx=470+a*398*z,yy=765-234*(1-z);
        heat+=.76*lobe(xx,yy,68*z,63*z)*(.52+.46*sin(10*t+j));
        smoke(xx-a*(40+80*q)*z,yy-(49+89*q)*z,235*z,184*z,q*.57f,-a*1.5);
      }}
    smoke(360,1250,1250,300,.38,1.4);water(1450,.17);
    ice+=.18*lobe(467,468,350,530);
    break;}
  case 4: case 12:{
    bool ref=id==12;
    float f=ref?1:0;
    d=.16+.43*lobe(496,636-f*309,462,646)+.80*lobe(220,1371-f*581,438,231);
    s=blink(7.615)+.27*sm(7.6,8,t);
    if(!ref){
     eye(340,696,76,27,.22,s,4*cos(5*t));eye(586,659,75,24,-.22,s,4*cos(5*t));
     dy+=26*sm(7.21,8.12,t)*lobe(441,580,386,460);
     dx+=13*sin(4*t)*lobe(303,1298,450,320);dy-=25*p*lobe(223,1373,550,400);
     heat+=.29*lobe(175,101,273,360)*(.5+.5*sin(t*9));
     smoke(42,1380,331,540,.44,.62);
    }else{
     float wave=1-.91f*lobe(469,416,330,350);
     dx+=wave*10*sin(t*3+y*.032f)*sm(1130,730,y);
     dy+=wave*(noise(x*.015f+t*.3,y*.055f+t)-.5f)*18*sm(1110,710,y);
     liquid(643,1270, .59,21.1,1.f,11);liquid(670,1245,.55,24.03,1,18);
     water(883,.51*sm(1380,1135,y)); d+=.41*sm(1140,1600,y);
     heat+=.38*lobe(440,1299,325,257)*pulse(t,24.48,.53);
     spark(386,894,.41*pulse(t,21.87,.079));}
    break;}
  case 5:{
    float press=sm(10.64,11.52,t);
    d=.16+.49*lobe(499,519,399,598)+.7*lobe(229,1219,358,449);
    dy-=57*(1-press)*lobe(243,1164,286,327);
    eye(433,440,81,22,.21,sm(13.32,12.4,t),6*sin(t));eye(741,534,64,22,.31,sm(13.32,12.4,t),6*sin(t));
    float fire=.48+.25*noise(x*.015+t*3,y*.023f-t*2)+.23*sin(4*t+x*.01f);
    heat+=fire*(.35*lobe(438,943,520,810)+.54*sm(1210,1540,y));
    spark(326,1311,.84*fire*(1-press)+pulse(t,11.46,.20f)*1.22);
    glow+=.08*fire*lobe(474,455,132,61);
    smoke(551,1380,600,135,.15,.4);
    break;}
  case 7:{
    float front=sm(1015,1120,y);
    d=.04+.38*sm(30,1070,y)+.43*front;
    float rise=sm(28.05,29.23,t)+sm(30.2,30.95,t);
    dy+=rise*58*sm(1100,660,y);
    cloth(6*lobe(353,1226,103,111));
    smoke(470,1040,870,148,.57,.62);
    water(1340,.9);liquid(459,1346,.15,27.88,1,14);liquid(459,1346,.15,30,1,18);
    heat+=.28*(.75+.18*sin(t*4+y*.012))*lobe(460,910,95,385);
    break;}
  case 3:{
    d=.06+.6*lobe(568,371,426,656)+.82*lobe(416,1194,298,358);
    float h=sm(506,159,x)*sm(1040,618,y);
    cloth(14*h);dx+=h*19*sin(3.3*t+y*.017);
    float slide=sm(37.75,39.8,t);
    dy+=(1-slide)*83*lobe(418,1200,277,301);
    dx+=7*breath*lobe(460,1300,340,288);
    s=blink(39)+blink(42.45)+blink(30.04);
    eye(491,218,55,20,-.08,s,5*sin(2*t));eye(686,215,54,20,.02,s,5*sin(2*t));
    lips(584,328,69,.026,19);
    ice+=.18*lobe(96,244,415,688)*(.71+.25*sin(4*t));
    break;}
  case 8:{
    float fan=sm(46.1,47.62,t);
    d=.15+.43*(lobe(271,983,210,405)+lobe(689,944,212,395));
    float m=lobe(569,881,173,319);
    dx-=30*fan*m;dy+=7*breath*lobe(564,840,83,85);
    cloth(6*lobe(127,785,123,95)+5*lobe(781,889,77,77));
    liquid(690,1189,.18,41.13,1,12);liquid(270,1190,.18,42.03,1,10);
    water(1191,.87);
    smoke(430,719,820,73,.3,.56);
    spark(465,831,.12+.1*sin(t*7)+1.6*pulse(t,47.54,.16));break;}
  case 1:
    d=.13+.55*lobe(327,506,565,732)+.63*sm(1116,1500,y);
    cloth(13*lobe(730,273,237,219)+5*lobe(417,537,135,150));
    dy+=26*(1-p)*lobe(531,1389,664,384)+5*breath*lobe(354,722,450,419);
    lips(424,213,53,.28,13);
    ice+=.57*lobe(750,594,365,533)*(.75+.24*sin(11*t));
    break;
  case 2:
    d=.13+.57*lobe(377,297,493,422)+.64*lobe(569,1130,432,437);
    eye(442,235,63,18,-.09,blink(52.81),3*sin(t*3));eye(669,252,53,18,.30,blink(52.81),3*sin(t*3));
    lips(627,474,92,.08,20);
    cloth(6*lobe(148,463,115,153));
    dy+=lobe(591,1170,368,358)*42*sm(53.54,54.57,t);
    dx+=lobe(686,1180,230,197)*17*sin(4.8*t);
    spark(673,1231,.28*pulse(t,53.28,.37));break;
  case 9:{
    float f=lobe(552,658,331,688),g=lobe(191,1183,181,478);
    d=.1+.57*f+.84*g;
    float step=sm(0,.83,p);
    dy-=68*(1-step)*f;
    dx+=25*(1-step)*f;cloth(13*lobe(850,492,160,130)+7*lobe(71,961,82,125));
    smoke(578,1182,426,183,step*.64f,1);break;}
  case 10:{
    float gap=sm(55.87f,56.095f,t);
    float m=sm(528,587,x+y*.064f-32)*sm(1170,860,y);
    d=.34+.25*sm(750,319,x)+.28*m;
    dx+=m*(92*(1-gap)+1.67f*sin((t-56.12f)*67)*pulse(t,56.17f,.17f));dy-=41*m*(1-gap);
    ice+=lobe(571,649,81,319)*(.41+.2*sin(12*t));
    eye(204,572,128,42,-.06,.04,6*sin(3*t));break;}
  case 13: d=.10+.77*lobe(222,1054,424,485);dy+=(p-.5)*84*lobe(583,596,472,541);heat+=.35*lobe(159,145,409,462)*(.8+.2*sin(31*t));break;
  case 14: d=.44+.26*sm(1090,1600,y);dy-=38*(1-sm(0,.34,p));heat+=.24*lobe(652,1401,519,202);break;
  case 15: d=.22+.57*lobe(386,889,564,603);dx+=36*p*sm(680,792,x);spark(659,957,.32+1.63*pulse(t,8.81,.094));break;
  case 16: d=.12+.83*sm(0,1650,y);heat+=sm(1360,30,abs((t-14.65f)*1050-y))*.56*noise(x*.03+t*2,y*.041f);smoke(610,790,511,511,.22,1);break;
  case 17: d=.16+.62*sm(364,1060,y);smoke(509,1004,719,401,.33,1);dy+=12*sm(810,1120,y)*(1-p);break;
  case 18: d=.2+.52*lobe(517,783,420,653);
    dy-=64*(1-sm(0,.51,p))*sm(1320,1110,y);water(1206,.72);liquid(558,1210,.16,t-p*1.43,1,26);break;
  case 19: d=.14+.52*lobe(609,633,403,631);
    eye(562,444,58,19,-.28,blink(45.67),5*sin(t*3)); eye(371,521,29,16,-.4,blink(45.67),3*sin(3*t));
    lips(530,682,100,-.25,27);cloth(6*lobe(805,200,234,180));break;
  case 20: d=.09+.73*lobe(495,773,664,311);dy-=p*42*lobe(481,796,413,285);
    water(1128,.87);spark(328+481*p,814-147*p,1.43*pulse(p,.59,.34));break;
  case 21: d=.1+.54*lobe(464,996,221,520)+.51*sm(1290,1672,y);
    cloth(11*lobe(591,569,89,88));dy-=p*60*lobe(240,1060,183,140);ice+=lobe(490,296,421,469)*.44;
    smoke(280,1104,646,311,.55,1.6);break;
  case 22: d=.18+.76*lobe(238,1100,444,480);dx-=147*p*lobe(415,1000,451,552);dy+=138*p*lobe(452,995,414,564);break;
  case 23: d=.13+.62*lobe(469,977,522,657);spark(835,1119,1.3*pulse(t,55.89,.065)+.17);break;
  case 24: d=.4+.35*lobe(684,885,540,500);eye(496,639,163,83,.054,.04,22*(.5f-p));spark(501,653,.45f*G((p-.33f)*4));break;
  }
  if(id==3||id==7||id==8||id==17||id==18||id==19||id==20){
    ice+=.135*lobe(470,499,550,950)*(.62+.38*sin(t*2+x*.006));
  }
  if(id==1||id==2||id==9||id==10||id>=21){
    ice+=.37*flash+.12*lobe(230+430*sin(t*2),52,521,671);
    lum*=.84f+.14f*sin(6.5f*t)+flash*.57;
    if(id==21||id==9)lum+=.22f;
  }
  r=heat*151+ice*71+glow*221+haze*143;g=heat*72+ice*122+glow*234+haze*165;b=heat*21+ice*148+glow*255+haze*188;
  lum*=exposure*(1-.43f*haze);
  // Perspective projection of rigged surface; focal plane at d=.50
  float z=1740-1020*d;
  float xx=(x+dx-470.5f)*z/1490,yy=(y+dy-836)*z/1490;
  float angle=tx*.00047f;
  float xv=xx*cos(angle)+(z-1230)*sin(angle)-tx, zv=z*cos(angle)-xx*sin(angle);
  float px=xv*1490/zv+470.5f-cx+tx*1.21f,py=(yy-ty)*1490/zv+836-cy+ty*1.21f;
  float sc=zoom*W/941;
  return {W*.5f+sc*(px*cos(roll)-py*sin(roll)),H*.5f+sc*(py*cos(roll)+px*sin(roll)),u*N/941,v*M/1672,lum,r,g,b,0};
 }
 void tri(V a,V b,V c){
  float den=(b.x-a.x)*(c.y-a.y)-(b.y-a.y)*(c.x-a.x);
  if(fabs(den)<.0001f)return;
  int x0=max(0,int(ceil(min({a.x,b.x,c.x})))),x1=min(W-1,int(floor(max({a.x,b.x,c.x}))));
  int y0=max(0,int(ceil(min({a.y,b.y,c.y})))),y1=min(H-1,int(floor(max({a.y,b.y,c.y}))));
  if(x0>x1||y0>y1)return;
  float ix=(c.y-a.y)/den,iy=(a.x-c.x)/den,jx=(a.y-b.y)/den,jy=(b.x-a.x)/den;
  for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){
   float k=ix*(x-a.x)+iy*(y-a.y),l=jx*(x-a.x)+jy*(y-a.y),m=1-k-l;
   if(min(k,min(l,m))<-.0002)continue;
#define INTER(z) (a.z*m+b.z*k+c.z*l)
   float u=max(0.f,min(N-1.02f,INTER(u))),v=max(0.f,min(M-1.02f,INTER(v)));
   int i=int(u),j=int(v);u-=i;v-=j;
   auto A=src+3*(i+j*N),B=A+3*N,D=frame+3*(x+y*W);
   float light=INTER(light),col[3]={INTER(b),INTER(g),INTER(r)};
   for(int z=0;z<3;z++){
    float val=((A[z]+u*(A[z+3]-A[z]))*(1-v)+v*(B[z]+u*(B[z+3]-B[z])))*light;
    val+=col[z]*(1-.00265f*val);
    D[z]=min(255,max(0,int(val+.5f)));
   }
  }
 }
 void render(){
  const int ns=190,nt=302;
  V a[ns],b[ns];
  for(int j=0;j<nt;j++){
   for(int i=0;i<ns;i++) b[i]=vert((i-6)*941.f/(ns-13),(j-7)*1672.f/(nt-15));
   if(j>0)for(int i=1;i<ns;i++){tri(a[i-1],a[i],b[i]);tri(a[i-1],b[i],b[i-1]);}
   copy_n(b,ns,a);
  }
 }
};
extern "C" void draw(byte_t* img,byte_t*out,int N,int M,int W,int H,int id,float *v){
 Stage a{W,H,N,M,id,v[0],v[1],v[2],v[3],v[4],v[5],v[6],v[7],v[8],v[9],v[10],img,out};
 a.render();
}
