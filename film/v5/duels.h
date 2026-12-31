#include "court.h"
V headpos(Pose&g){return g.root(g.face().p);}
V ice(97,224,326);
void scales(T u,float k){
 profile(u,{{-.99,.38,.38},{-.92,.38,.38},{-.83,.19,.19},{-.73,.066,.066},{.19,.054,.054},{.26,.11,.11},{.41,0,0}},bronze,GOLD,32);
 ring(u,.251,.016,fire,GLOW);
 ball(u,{.082,.082,.082},fire,GLOW,20);
 T beam=u*rz(k);
 for(int j:{-1,1}){
  V b=beam({j*.86f,0,0});
  rod(beam({}),b,.045,.019,bronze,GOLD);
  T pan=at(b)*ry(.52*t)*rz(k*.29)*at({0,-.623,0});
  ball(at(b),{.046,.046,.046},fire,GLOW);
  profile(pan,{{-.079,.028,.028},{-.049,.148,.148},{.018,.271,.271},{.03,.28,.28},{.048,.28,.28},{.036,.26,.26},{-.03,.16,.16},{-.067,0,0}},bronze,GOLD,28);
  for(int i=0;i<3;i++){
   T c=pan*ry(i*2.0944); rod(b,c({.265,.022,0}),.006,.006,bronze,GOLD);
  }
  ball(pan*at({0,.075,0}),{.082,.082,.082},j==1?fire:ice,GLOW);
 }
}
void swords(T u,float q){
 for(int j:{-1,1}){
  T f=u*at({j*(1.52-.99*q),-.51*q+.25,j*.071f})*rz(j*(.145+.60*q));
  rod(f({0,-.36,0}),f({}),.046,.044,leather);
  box(f,{.32,.04,.063},bronze,GOLD);
  ball(f*at({0,-.38,0}),{.074,.087,.07},fire,GLOW);
  profile(f,{{0,.115,.04},{.16,.086,.04},{1.31,.085,.034},{1.62,.001,.001}},steel,METAL,4);
  rod(f({0,.05,.04}),f({0,1.38,.03}),.015,.005,j==1?fire:ice,GLOW);
 }
}
void sparks(V c,float age,float w,V col){
 if(age<0||age>1.4)return;
 for(int i=0;i<136;i++){
  V v=V(rnd(i*4)-.5,rnd(i*4+1)-.4,rnd(i*4+2)-.5)*(w*rnd(i*4+3)*6);
  V p=c+v*age-Y*age*age*3;
  line(p,p+(v-Y*age*6)*.024f,col*(1-age*.67),.003*w);
 }
}
Pose keeper(){
 Pose m;m.role=2;
 float q=ease(38.51,41.45),s=ease(45.31,48.46);
 m.root=at({1.15+.28f*(1-q),0,3.35-2.8*q})*ry(3.34+.17*q+.99*s)*sc(1.09);
 walk(m,4*q,.69,1-ease(40.73,41.41));
 m.turn={-.015-.05*ease(39.75,40.8),.185*cos(2.4*t),.036*sin(4*t)};
 m.gaze={-.08-.17*ease(39.03,40.35)+s*.49+.06*sin(t*3.4),.18*sin(t*2.7),.055*cos(t*3)};
 float r=ease(39.86,41.09);
 m.hand[0]=mix(m.hand[0],{-.36,1.25,.46},r);m.wrist[0].x=-1.47*r;m.curl[0]=.04;
 m.speech=rt<41.83;
 return m;
}
void oath(){
 city();float r=sm(36.36,38.08,t),w=sm(39.12,41.87,t),q=sm(43.3,44.32,t);
 float a=sm(39.91,41.13,t);
 Pose h=mortal(0);h.root=at({-.35,0,.9})*ry(3.14-.27*a);
 h.hip.y=.523+.416*a;h.gaze={.28-.62*r,.34*sin(2*t),.06*sin(3*t)};
 h.turn={.44*(1-a)-.08,.22*cos(2*t),0};
 h.hand[1]=mix({.34,.038,.41},{.31,.94,.027},a);h.hand[0]={-.23,.81+.36*a,.31};
 h.walkfoot[1].z-=.19*a;h.build();
 Pose j=judge();j.speech=false;j.hand[0]={-.43,1.14+.17*sin(t*2),.32};j.gaze={.39,.09*sin(1.7*t),-.083};j.build();
 V p={.36,1.54*r-.32+.55*w,-.53};
 if(t<42.95){
  scales(at(p)*ry(-1.36+1.31*r+.87*w),.48*sin(t*3.4)*(1-.86*w));
  pool({p.x,0,p.z},t-36.66,1.41);
 }
 lamp(p,{1.11,.63,.23},1.95);
 specks(p,148,3.3);
 if(t<39.68){
  float f=sm(35.9,39.69,t);
  lens(p+V(-1.51+2.54*f,.66-1.07*f,3.93-.67*f),p-Y*.17,68-3*f,.107-.186*f,2.08);
 }else if(t<42.95){
  V b=headpos(h);
  lens(b+V(-1.16+.87*w,.42-.357*w,-1.59+.87*w),b-Y*(.28-.22*w),54-11*w,-.104+.19*w,2.97);
  lamp(b+V(-.5,.05,-.61),{.41,.23,.11},1.16);
 }else{
  V s={0,2.66+.48*q,-.21};
  T u=at(s)*ry(-.47+.55*q+.134*(t-44.3));
  swords(u,q);sparks(s+Y*.32,t-44.17,1.62,fire*2);
  float f=sm(42.94,45.96,t);
  lamp(s,{1.65,.99,.51},1.11);
  lens(s+V(-1.87+2.68*f,.48-.93*f,5.26-3.16*f),s+Y*.21,71-7*f,.081*sin(t*3),2.04);
  exposure=1+.63*pulse(t,44.23,.125);
 }
}
void decree(){
 city();
 Pose h;h.boots=false;h.root=at({-.35,0,.9})*ry(3.07-.76*ease(38.4,39.65));
 h.gaze={-.46+.43*ease(38.4,39.65),-.13+.21*sin(t*2),.067*cos(t*2.5)};
 h.turn.y=.17*sin(t*1.3);h.build();
 Pose j=judge();
 float e=ease(41.32,42.72),r=ease(43.68,46.16);
 j.speech=rt<39.36||rt>41.83;
 j.turn={.13-.154*e,.21*sin(t*1.58),.05*cos(t*3)};
 j.gaze={.48-.26*e+.07*sin(3.34*t),.23*sin(t*1.4)+.18,.082*sin(1.8*t)};
 j.hand[1]=mix({.42,1.12,.21},{.26,1.52,.52},e);j.hand[1].x+=.12*sin(t*2);j.hand[1].y-=.41*r;
 j.wrist[1]={-1.43-.19*e,0,.26};j.curl[1]=.09+.81*r;
 j.build();V a=headpos(j);
 Pose m=keeper();
 if(rt>38.52){
  m.build();
  for(int i=0;i<4;i++)pool({1.22,0,3.17-.72*i},rt-38.95-.57*i,.79);
  lamp(headpos(m)+V(.14,.14,-.58),{.13,.21,.34},1.12);
  specks(headpos(m),163,2.4,false);
 }
 V c=j.palm(1)+V(0,.76,.41);
 if(rt>=42.04){
  float g=ease(42,44);
  for(int i=-1;i<=1;i++){
   float spawn=42.02+.41*(i+1),p=ease(spawn,spawn+.35);
   if(p<.005)continue;
   V o=mix(c,c+V(i*.67,.15+.23*(i==0)+.071*sin(t*3+i),.023),p);
   T u=at(o)*ry(.17+PI*(1-p)+.41*sin(t*3.7+i))*rz(t*.68)*sc(.26*p);
   ring(u,1,.082,bronze,GOLD); ring(u,.83,.029,fire,GLOW);
   for(int k=0;k<8;k++)box(u*rz(k*.7854)*at({.92,0,0}),{.081,.051,.045},fire,GLOW);
   if(i==-1)hammer(at(o)*rz(-.52)*sc(.363)*at({0,-.14,0}),.86);
   else for(int k=0;k<3+i;k++)box(u*rz(k*PI/(3+i)),{.62,.055,.044},fire,GLOW);
   sparks(o,rt-spawn-.17,.48,fire);
  }
  lamp(c,{1.3,.76,.25},1.7);
 }
 if(rt<38.68){
  float q=ease(35.93,38.69);
  V eye=a+V(1.71-2.61*q,-2.61+1.99*q,3.49-1.97*q);
  lamp(eye,{.85,.52,.31},2.97);
  lens(eye,a-Y*(.66-.55*q),53-21*q,.08-.13*q,2.21);
 }else if(rt<39.89){
  float q=ease(38.65,39.89);V b=headpos(m);
  lens(b+V(1.16-.5*q,-1.74+.75*q,-2.33+.34*q),b-Y*(1.01-.54*q),66-11*q,.08-.16*q,2.2);
 }else if(rt<41.86){
  V b=headpos(m);float q=ease(39.85,41.86);
  exposure=.81; lens(b+V(-.86+.63*q,-.25+.41*q,-1.19+.38*q),b-Y*(.17-.10*q),49-9*q,-.04+.11*q,2.36);
 }else if(rt<43.94){
  float q=ease(41.84,43.94);
  lens(c+V(1.13-2.28*q,.86-.93*q,4.38-1.49*q),c,65+.8*q,-.11+.15*q,2.32);
 }else{
  float q=ease(43.94,47.67);V eye=a+V(-2.71+2.49*q,-1.5+.71*q,4.23-2.52*q);
  lens(eye,a-Y*(.69-.59*q),51-16*q,.09-.18*q,2.2);
  lamp(eye,{.61,.42,.26},3);
 }
}
