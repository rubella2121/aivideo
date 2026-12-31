#include "actor.h"
float fract(float t){return t-floorf(t);}
float ease(float a,float b){return sm(a,b,rt);}
V bez(V a,V b,V c,float p){return curve(a,b,c,sat(p));}
void lens(V p,V q,float f,float angle=0,float depth=1.6){
 cam.look(p,q,f,angle);focus=(q-p).len();dof=depth;
}
void walk(Pose& h,float cy,float step,float k=1){
 float z=sinf(cy*PI);
 h.hip.y-=k*(.023+.031*cos(cy*Tau));
 h.hip.x+=k*.026*z;
 h.turn.y+=k*.143*z;
 h.turn.z+=k*.033*cos(cy*PI);
 for(int i=0;i<2;i++){
  float g=fract(.5*(cy+i))*2;
  float dz=g<1?.5-g:sm(1,2,g)-.5;
  h.walkfoot[i].z=mix(h.walkfoot[i].z,dz*step,k);
  h.walkfoot[i].y+=max(0.f,-sinf(g*PI))*k*.157;
  h.hand[i].z-=k*.73*dz*step;
  h.hand[i].y+=k*(.088+.215*abs(dz));
 }
}
void specks(V o,int count,float size,bool gold=true){
 for(int i=1;i<=count;i++){
  float f=fract(rnd(i*15)+t*(.039+.04*rnd(i*7))),x=rnd(i*94)-.5;
  V a=o+V(x+.022*sin(i+t*2),f-.35,rnd(i*21)-.54)*size;
  V c=gold?V(230,105,33):V(89,178,242);
  line(a,a+V(.008*sinf(i),.003+.017*rnd(i),0),c*(.47+.44*sin(t*5+i)),.0018+.005*rnd(i+3));
 }
}
void ridge(){
 setup(0);fog=.127;
 float run=min(rt,1.32f),fall=ease(.40,1.41),bounce=pulse(rt,1.46,.057),pass=ease(1.4,2.68);
 float boom=pulse(rt,.32,.15)+.58*pulse(rt,.673,.12);
 float w=run*2.86;
 Pose h;h.item=1;h.wind=1.63;
 walk(h,run*3.34,.80,1-fall);
 h.hip.y-=.068*(1-fall);
 h.root=at({0,.55f*sin(fall*PI)-.839*fall+.045*bounce,w})*rz(-.18*sin(PI*fall))*at(h.hip)*rx(fall*1.516)*at(-h.hip);
 h.turn.x=.23*(1-fall);h.gaze={-.12-.41*sin(fall*PI)-.112*fall,-.27+1.5*fall,.1*sin(t*5)};h.lid=ease(1.22,1.44);
 h.hand[0]=mix({-.23,1.29+.14*sin(t*10),.43+.21*cos(t*10)},{-.39,1.83,.038},fall);
 h.wrist[0].x=-1.29f-.51f*fall;h.curl[0]=.68*(1-fall);h.hand[1]=mix(h.hand[1],{.414,1.31,.07},fall);
 h.build();V face=h.face().p;face=h.root(face);
 V core=face+V(0,.03,.052);
 lamp({-1.4,2.7,w-1},{2.13f,.94f,.34},4.3);lamp({.84,1.1,w+1.84},{1.02,.69,.54},2.6);
 for(int u=-19;u<19;u++)for(int v=-40;v<34;v++){
  V a(u*.32,0,v*.32);
  quad(a,a+X*.321,a+X*.321+Z*.321,a+Z*.321,V(68,37,27),EARTH);
 }
 for(int i=0;i<1720;i++){
  float x=(rnd(i+926)-.5)*10,z=rnd(i+61)*10-3,h=.09+.34*rnd(i*5);
  float ripple=.20*sin(3*x+6*t+2*z)+.36*fall;
  if(abs(x)<.47&&z>-.2)h*=.16;
  float a=sm(1.72,.26,abs(x))*sm(.9,0,abs(z-w));V foot(x,0,z);
  V d((ripple+.56*a)*h,h*(1-.81*a),-.11*h);
  V col=mix(V(42,47,27),V(167,144,62),rnd(i+8));V blade(.017,0,.016);
  quad(foot-blade,foot+blade,foot+d*.58+blade*.17,foot+d*.58-blade*.61,col,LEAF);
  quad(foot+d*.58-blade*.61,foot+d*.58+blade*.17,foot+d+d*.19+X*h*.23,foot+d+d*.19+X*h*.235,col,LEAF);
 }
 for(int j=0;j<44;j++){
  V pos((rnd(47*j)-.5)*25,0,-2.8-rnd(21*j)*10);
  T g=at(pos)*rz(rnd(7*j)*1.71-.93);
  box(g*at({0,1.2,0}),{.18,1.75+rnd(j),.17},V(40,27,25),WOOD);
  float l=.5+1.7*rnd(j+71)+.46*sin(t*11+j)+boom;
  lock(at(pos),{0,0,0},{.62*sin(t*8+j),l*.64,.11},{l*.32,l,0},.38,.002,V(225,72+20*rnd(j),10),FIRE,7);
 }
 for(int j=0;j<185;j++){
  float dt=rt-.24-rnd(j*7)*.55;
  if(dt<0)continue;
  V p={(rnd(j+412)-.5)*7,.26+dt*(4+rnd(21*j)*5)-4.9*dt*dt,-1+dt*9*rnd(j*26)};
  float r=.008+.039*rnd(j+243);box(at(p)*rx(11*t+j)*rz(j+6*t),{r,r*.43,r*.55},leather,ROCK);
 }
 specks({0,.57,1.55},415,7);
 if(rt<1.37){
  float q=ease(0,1.4);
  lens(core+V(-1.26+2.12*q,-.48+.49*q,1.72-.81*q),core+V(0,-.48+.29*q,0),58-9*q,.098-.29*q+.033*sin(t*12),2.1);
 }else{
  V c=core+V(.74-.26*pass,.098-.058*pass,.20-.086*pass);
  lens(c,core,49-12*pass,-.16+.14*pass,3);
 }
 exposure=.97+boom*.42+.55*bounce;
}
void tank(T f,float on,bool hero,int lod=10){
 V metal=hex(0x334054),ice=mix(hex(0x203243),V(99,224,265),on);
 for(float a:{.04f,2.29f}){
  profile(f*at({0,a,0}),{{-.043,.597,.597},{.06,.635,.635},{.084,.671,.671},{.16,.59,.59}},metal,METAL,lod);
  ring(f*at({0,a+.06,0})*rx(PI*.5),.638,.014,ice,GLOW,lod,4);
 }
 for(float k:{-1.f,1.f}){
  box(f*at({.56*k,1.19,-.06}),{.067,1.19,.104},metal,METAL);
  box(f*at({.58*k,1.19,.059}),{.026,1.04,.021},ice,GLOW);
 }
 box(f*at({0,1.18,-.518}),{.51,1.2,.06},ice*.75,GLOW);
 if(!hero){
  ball(f*at({0,1.69,0}),{.126,.154,.116},metal,CLOTH,8);
  profile(f,{{.1,.126,.09},{.9,.148,.122},{1.4,.26,.13},{1.58,.139,.11}},metal,CLOTH,8);
 }
}
void foundry(bool verdict){
 setup(1);fog=.091;wet=true;
 float u=verdict?ease(26.46,28.8):ease(2.76,6.4);
 float h=ease(5.37,5.81);
 float kick=pulse(rt,5.51,.14);
 V pivot={0,0,0};
 if(verdict){
  for(int i=-4;i<=11;i++)for(int j=-2;j<=2;j++){
   float a=sm(.34-.058*i+.04*j,.50-.058*i+.04*j,u);
   tank(at({j*2.19+(j>=0?1.1:-1.1),0,-i*2.8}),a,false,8);
  }
  lens({.57*sin(rt*4),1.06+3.25*u,1.52+16*u},{0,1.42+u,-7+6*u},67+.8*sin(rt),-.09+.14*u,.48);
 }else{
  tank(at({0,0,0}),.46+.5*h,true,22);
  for(int i=0;i<7;i++)for(int j:{-1,1})tank(at({j*2.75,0,2.65-i*2.52}),.54+.39*sin(i-t*2.4),false);
 }
 for(int i=-6;i<11;i++){
  float z=2.4*i;
  for(int j:{-1,1}){
   box(at({j*4.3,3,z}),{.21,3,.208},dark);
   box(at({j*4.3,5,z}),{.29,.28,.29},V(301,61,18),GLOW);
   box(at({j*4.6,2,z}),{.2,2.32,1.33},steel,ROCK);
   box(at({j*1.06,5.71,z}),{.13,.034,.85},V(149,261,342),GLOW);
  }
  box(at({0,5.95,z}),{5,.36,1.23},dark);
 }
 if(verdict){exposure=.82+.3*u;return;}
 float cut=12.62f,cr=pulse(rt,cut,.059);
 float down=ease(12.63,14.52);
 Pose s,m;
 m.role=1;m.item=3;m.heat=ease(12.22,cut);m.wind=.27;
 float stride=ease(4.79,7.62);
 m.root=at({-1.49+stride*1.05,0,3.46-2.46*stride})*ry(2.66);
 walk(m,3.7*stride,.76,1-ease(7.18,7.65));
 m.hip.y-=.065*ease(10.94,11.83);m.gaze={-.09+.69*ease(10.84,11.77)-.25*down,.20*sin(t*1.53),-.094};
 m.turn.x=.17*ease(10.6,11.89)+.11*down;m.turn.y=.12*sin(t*2);
 V hold={-.31,1.29,.47};float act=ease(10.78,12.19);
 m.hand[1]=mix(m.hand[1],{.298,1.24,.344},act);
 m.hand[1].x+=.158*ease(12.66,13.44);m.hand[1].y-=.335*down;
 m.wrist[1].x=-2.86*act+.78*down;
 m.hand[0]=mix(m.hand[0],{-.25,1.287,.431},ease(8.72,11.7));m.curl[0]=.74*act;
 s.speech=true;s.lid=max(1-ease(5.42,6.52),ease(12.63,13.84));s.feel=-.37+.39*down;
 s.hip.y-=.141*(1-h)+.652*down;
 s.gaze={.329-.51*h+.22*ease(8,9)+.61*down,-.041-.248*ease(6.6,8.4)+.12*sin(t*3),.132*sin(4*t)};
 s.turn.x=.108+.295*down+.23*(1-h);s.turn.y=-.22*ease(7,8.3)+.13*cos(2*t);
 s.hand[0]=mix({-.197,.812,.245},hold,ease(5.49,7.56));s.hand[0].y-=.62*down;s.hand[0].z-=.33*down;
 s.wrist[0].x=-2.42*ease(6.35,7.81)+1.92*down;s.curl[0]=.14+.56*down;
 s.hand[1]=mix({.24,.91,.12},{.236,1.6,.32},ease(7.4,9.33));s.hand[1].y-=.91*down;s.curl[1]=.24+.63*down;
 s.wrist[1].x=-2.68*ease(7.41,9.31)+1.28*down;
 s.walkfoot[0].z=.219+.17*down;s.walkfoot[1].z=-.089;
 s.build();m.build();
 V headS=s.root(s.face().p),headM=m.root(m.face().p);
 V cuff=s.hand[0],wrist=cuff+V(-.014,.011,.014);
 V tool=m.root(m.hand[1])+V(.094,.034,-.181);
 V socket={-.556,1.19,.055};
 V knot=mix({-.51,1.145,.44},tool,act);float recoil=ease(cut,cut+.39);
 for(int i=0;i<2;i++){
  V last=i?socket:wrist;
  V p=knot+V(i?-.176*recoil:.17*recoil,-.311*recoil,0);
  if(!i)p.y-=.37*down;
  V center=mix(last,p,.54)-Y*.062;
  for(int k=1;k<=13;k++){V b=curve(i?socket:wrist,center,p,k/13.f);
   rod(last,b,.015,.015,coal,GLASS,8);last=b;
  }
  ball(at(p),{.012,.012,.014},fire,GLOW);
 }
 if(rt>cut)for(int i=0;i<110;i++){
  float a=rt-cut-.074*rnd(i),b=i*4.114;
  if(a<0||a>.38)continue;
  V d(cos(b),rnd(i*12)*1.5-.25,sin(b));V p=knot+d*a*2-Y*sq(a)*7;
  line(p,p+d*.039,V(500,226,54)*(1-2.2*a),.0015);
 }
 lamp({.262,1.996,.622},{.81,1.04,1.39},1.11);
 lamp({-.9,2.09,.424},{1.42,.54,.28},1.38);
 lamp({-.29,1.21,.515},{5*cr,3*cr,.57*cr},.8);
 if(rt<5.58){
  float p=ease(2.75,5.58);
  T g=at({.095,1.87,1.53})*rz(.31*sin(rt*5.47)+.15);
  rod({.095,5,1.53},g({0,.23,0}),.008,.007,leather);bell(g*sc(6),kick);
  lens({.22+1.05*sin(PI*p),1.216+.62*p,2.36+1.58*p},g({0,-.31,0}),52-12*p,-.1+.19*p,3.7);
 }else if(rt<7.32){
  float p=ease(5.58,7.32);lens({.85+.61*p,1.08+.32*p,5.91-2.78*p},mix(m.root({0,1.12+.21*p,0}),V(0,1.38,0),.236-.046*p),52-6*p,.094-.12*p);
 }else if(rt<10.79){
  float p=ease(7.32,10.79);
  lens(headS+V(.13-.416*p,.038-.076*p,1.05-.45*p),headS+V(-.026,-.177+.162*p,0),50-6*p,.067*sin(t*1.7),2.7);
 }else if(rt<11.82||rt>14.21){
  float p=rt<11.82?ease(10.78,11.82):ease(14.23,16.92);
  lens(headM+V(-.42+.54*p,.148-.267*p,-.79+.25*p),headM+V(.016,-.092+.051*p,-.058),49-9*p,-.11+.19*p,2.9);
 }else if(rt<13.06){
  lens(knot+V(-.387-.09*cos(t*5),.213+.074*cos(t*7),.318),knot,51-6*act,.17,2.7);
 }else{
  lens({.721,1.48-.35*down,1.53},headS+V(0,-.222,0),53,.04+.117*down);
 }
 exposure=1+kick*.91+cr*.61;
 specks({0,1,0},168,4,false);
}
