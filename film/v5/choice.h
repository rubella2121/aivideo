#include "duels.h"
void restored(){
 // A sequence of bodies and faces coming back to life, left to right across the lake.
 for(int j=0;j<4;j++)for(int k=-3;k<=3;k++){
  float start=47.75+.34*j+.201*abs(k),q=ease(start,start+1.68);
  float h=rnd(j*97+k+150);
  V p={-3.2-j*1.25+(k%2)*.28,-.86+.87*q,.9+k*1.18+.28*h};
  if(p.y<-.85)continue;
  T u=at(p)*ry(1.39+.41*h)*sc(.87+.19*h);
  T body=u*at({0,.67+.28*q,0})*rx(1.08-1.13*q+.055*sin(4*t+k*4));
  T f=body*at({0,.71,0})*rx(.56-.62*q+.073*sin(t*1.85+3*j));
  V color=mix(V(29,37,49),V(70,52,72),h);
  profile(body,{{-.14,.18,.12},{.22,.169,.126},{.52,.241,.137},{.655,.103,.108}},color,CLOTH,10);
  profile(u,{{-.08,.22,.144},{.68,.17,.139},{.91,.16,.136}},color*.54,CLOTH,10);
  ball(f,{.116,.149,.122},dark,CLOTH,10);
  box(f*at({0,0,.11}),{.077,.008,.011},ice*q,GLOW);
  for(float x:{-1.f,1.f}){
   V a=body({.2*x,.48,0}),b=body({x*(.27+.06*q),-.09,.15+.1*sin(t*1.8+k)});
   rod(a,b,.1,.047,color,CLOTH,8);ball(at(b),{.057,.092,.057},leather,CLOTH,8);
   rod(a,body({0,.39,.14}),.018,.014,steel,GOLD);
  }
  if(q<1&&q>.19){
   ring(at({p.x,.008,p.z})*rx(PI*.5),.73*q,.011,ice,GLOW,22,4);
   if(j==0)pool({p.x,0,p.z},rt-start-.57,.8);
  }
 }
}
void choice(){
 city();float reach=ease(50.39,53.33),step=ease(53.83,55.81),agree=ease(57.84,58.74),touch=ease(59.31,60.87);
 float up=ease(47.53,50.64),spread=ease(47.51,49.67),lower=ease(49.6,51.14);
 Pose m;m.role=2;
 m.root=at({1.15,0,.68})*ry(-1.19-.40*reach+.16*sin(t*1.7))*sc(1.09);
 m.gaze={.49-.55*up+.13*reach+.07*sin(3.94*t)+.15*(1-step)*reach+.33*touch,.39*cos(1.92*t)*(1-step)+.063*sin(3*t),-.05-.11*ease(55.18,56.71)};
 m.turn={.26-.33*spread+.16*reach+.034*cos(t*2.8),.09*sin(2*t)+.14*step,.03*sin(t*2.1)};
 m.hip.y-=.11*(1-spread);
 for(int i=0;i<2;i++){
  float side=i?1:-1;
  m.hand[i]=mix({side*.26,.72,.34},{side*.67,1.65,.20},spread);
  m.hand[i]=mix(m.hand[i],{side*.35,.96,.19},lower);
  m.wrist[i].x=-.89-.6*spread+.81*lower;m.curl[i]=.08;
 }
 m.hand[1]=mix(m.hand[1],{.175,1.21,.465},reach);
 m.hand[1].y+=.044*sin(2*t)*(1-touch)+.067*agree-.037*touch;
 m.wrist[1]={-.6-.91*reach-.072*touch,.12,0};m.curl[1]=.15+.58*ease(60.78,61.18);
 m.speech=(rt>51&&rt<58.0);m.build();
 Pose h;h.boots=false;
 h.root=at({-1.98+1.90*step,0,.89-.21*step})*ry(1.68-.11*step+.075*cos(t*1.31));
 walk(h,3.1*step,.61,ease(53.65,54.23)-ease(55.29,55.83));
 h.turn+=V(.11-.16*agree+.06*touch,.19*sin(t*1.7)-.22*agree,.03*sin(t*1.5));
 h.gaze={.28-.48*ease(52.36,54.21)+.19*pulse(rt,58.4,.30)+.04*sin(t*3.9)+.37*touch-.44*ease(60.83,61.41),.12*sin(t*2.33)+.21*agree,.08*sin(3*t)};
 h.hand[0]=mix(h.hand[0],{-.196,1.09,.296},agree);
 h.hand[0]=mix(h.hand[0],{-.191,1.26,.518},touch);
 h.wrist[0]={-.14-1.49*touch,0,.06};h.curl[0]=.43-.31*agree+.76*ease(60.74,61.19);h.feel=-.32+.56*agree;h.speech=rt>=58;
 h.build();
 V a=headpos(m),b=headpos(h);
 if(rt<51.19||rt>53.02&&rt<55.27)restored();
 pool({-.44,0,.68},rt-55.24,.94);pool({-1.42,0,.86},rt-54.56,.98);
 float rev=pulse(rt,49.73,1.03);
 for(int j=0;j<4;j++){
  float age=rt-48.58-j*.24;
  if(age>0&&age<2.5){
   ring(at({1.14,.021,.71})*rx(PI*.5),age*4,.007,ice,GLOW,90,5);
   waves.push_back({{1.14,0,.71},age,2.68});
  }
 }
 for(int i=0;i<2;i++){
  V p=m.palm(i);
  lamp(p,{.15*rev,.86*rev,1.43*rev},1.26);
  if(rev>.08)sparks(p,fract(t*.87+.41*i),rev*.46,ice);
 }
 lamp({.33,2.24,1.19},{.55,.38,.23},1.21);specks({-.37,1,.47},256,6,false);
 float life=pulse(rt,60.96,.167)+.47*ease(60.78,61.42);
 V c=(m.palm(1)+h.palm(0))*.5;
 lamp(c,{life*2.12,life*.97,life*.38},1.02);
 if(life>.04){sparks(c,rt-60.81,1.03,fire);ball(at(c+Z*.052),{.039,.037,.038},fire*life,GLOW);}
 if(rt<49.44){
  float v=ease(47.57,49.44),o=.1+v*2.07;
  lens(a+V(cos(o)*2.8,-1.26+.38*v,sin(o)*2.8),a-Y*(.84-.37*v),58+v*14,.12-.21*v,1.29);
 }else if(rt<51.14){
  float v=ease(49.44,51.14);
  lens({-.62-v*.57,.35+2.36*v,4.88-v*3.18},{-4.37,1.11,-1.17+.72*v},65,.083-.125*v,1.04);
 }else if(rt<53.81){
  float v=ease(51.12,53.86);exposure=.84;
  lens(a+V(-1.36+.68*v,.16-.29*v,.85-.91*v),a-Y*(.26-.21*v),53-12*v,.05*sin(t*2),2.7);
 }else if(rt<55.32){
  float v=ease(53.8,55.32);
  lens(b+V(1.31-1.48*v,-1.65+.73*v,2.68-.83*v),b-Y*(.81-.44*v),59-7*v,.13-.17*v,1.46);
 }else if(rt<57.98){
  float v=ease(55.32,57.98);exposure=.77;
  lens(a+V(-.95+.36*v,-.17+.28*v,.44-.51*v),a-Y*(.10-.11*v),43-7*v,.04-.1*v,2.7);
 }else if(rt<60.41){
  float v=ease(57.96,60.41);exposure=.89;lamp(b+V(.64,.21,.31),{.64,.51,.37},.81);
  lens(b+V(.91-.38*v,.04+.12*v,.44-.46*v),b-Y*(.12-.107*v),45-6*v,-.070+.125*v,2.92);
 }else{
  float v=ease(60.41,61.4);
  lens(c+V(-.19+.32*v,.16-.22*v,.77-.10*v),c,49-6*v,.13-.26*v,2.5);exposure=.96+life*.37;
 }
}
