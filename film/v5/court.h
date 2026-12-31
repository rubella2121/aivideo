#include "play.h"
void pool(V p,float age,float power=1){
 if(age<0||age>3.5)return;
 waves.push_back({{p.x,0,p.z},age,2.11f*power});
 if(age<.9){
  for(int i=0;i<54;i++){
   float a=i*4.82,k=age-.063*rnd(i),v=power*(.7+1.6*rnd(i*31)),r=.05+k*v*.6;
   V at=p+V(r*cosf(a),k*v-4.9*k*k,r*sinf(a));if(at.y<=0||k<0)continue;
   line(at,at+V(.005*cosf(a),.01-.052*k,.006*sinf(a)),V(120,169,224)*(.57+.51*rnd(i+13)),.0036*power);
  }
 }
}
void tower(float x,float z,float y,float w,int i){
 V mat=V(43,39,65)*(.71+.51*rnd(i));
 T o=at({x,0,z})*ry(.15+float(i%4)*.075);
 box(o*at({0,y*.45-.2,0}),{w,y*.5+.2,w},mat,ROCK);
 box(o*at({0,y*.934,0}),{w*.721,y*.124,w*.741},mat,ROCK);
 for(int k:{-1,1}){
  box(o*at({k*w,y*.43,w}),{w*.045,y*.47,w*.047},bronze,GOLD);
  box(o*at({k*w*.51,y*.61,w*1.008}),{w*.026,y*.26,w*.021},fire,GLOW);
 }
 box(o*at({0,y*.862,0}),{w*1.09,w*.11,w*1.09},bronze,GOLD);
 if(i%3==0)box(o*at({0,1.05*y,0}),{w*.086,w*.73,w*.09},V(409,164,48),GLOW);
}
void city(){
 setup(2);fog=.023;shadowWidth=13;shadecenter={0,1,0};
 for(int i=-20;i<=20;i++){
  float a=i*.15;
  float r=14+3*rnd(i+79);
  tower(sinf(a)*r,-cosf(a)*r,1.32+7.8*rnd(i+50),.35+.57*rnd(i+17),i+55);
 }
 for(int k:{-1,1}){
  for(int j=0;j<5;j++){
   float x=k*(3.76f+.82f*j);
   tower(x,-7.f+.19*j,5.2+4.2*rnd(j+122),.52,j+19);
   tower(x,-9.f-.38*j,10.2+3.2*rnd(j+203),.65,j+17);
  }
  for(int j=0;j<7;j++)tower(k*(5.77+.16*sin(j)),j*2.8f-6,.725+.6*rnd(j*61),.34,j);
 }
 for(int j=0;j<7;j++){
  T g=at({0,j*.19-.32,-9.12-j*.54});
  box(g,{4.1-j*.12,.179,3.7},dark,ROCK);
  box(g*at({0,.168,3.713}),{4.1-j*.12,.009,.012},fire,GLOW);
 }
 T k=at({0,3.08,-9.23})*ry(.14*sin(t*.3));
 for(int i=0;i<4;i++){
  T a=k*rz(.22+.68*i+.09*t)*ry(.26f*(i-1)+.51f*cos(t*.27+i));
  float R=4.46+i*.492;
  ring(a,R,.046+(.024*(i%2)),bronze,GOLD,78,6);
  for(int j=0;j<8;j++){
   T b=a*rz(.20*t*(1+i*.1)+j*PI*.25)*at({R,0,0});
   ball(b,{.115,.115,.115},i==0?fire:bronze,i==0?GLOW:GOLD,9);
  }
 }
 lamp({-2,3,1},{1.06,.69,.37},3.01);lamp({2.86,2.4,2.33},{.32,.67,1},2.61);
 specks({0,1,-.8},360,8,false);
}
void earth(V center,float radius,float spin,float break0){
 T o=at(center)*ry(spin)*rz(-.29);int n=64;
 for(int j=0;j<n/2;j++)for(int i=0;i<n;i++){
  float a=Tau*i/n,b=Tau*(j-n/4)/n;
  auto pt=[](float a,float b){return V(sinf(a)*cosf(b),sinf(b),cosf(a)*cosf(b));};
  V p=pt(a,b);
  float v=fb(p.x*3.1+p.z*2.27+34,p.y*4.1+9+p.z*.93);
  int seed=j*64+i;
  V color=v>.49?mix(V(158,77,29),V(214,174,63),rnd(i*j+24)):V(28,58,90);
  bool mark=abs(v-.49)<.018||rnd(i+j*64)<break0*.28;
  float r=radius*(1+break0*(.44+rnd(seed)*2.6));
  V shift=p*(r-radius)-Y*(break0*break0);
  float da=Tau/n*(1.01-.52*break0);
  quad(o(p*radius+shift),o(pt(a+da,b)*radius+shift),o(pt(a+da,b+da)*radius+shift),o(pt(a,b+da)*radius+shift),mark?V(322,132,34):color,mark?GLOW:METAL);
 }
 if(break0<.6)ring(o*rx(1.572),radius*1.3,.009,fire,GLOW,51);
 lamp(center,{2.55,.98,.33},1.44);
}
Pose mortal(float arrival){
 Pose g;g.boots=false;
 float q=sm(16.9,19.86,rt);
 g.root=at({-.35,0,4.3-3.4*q})*ry(2.99+.22*sin(t*1.7));
 walk(g,4.42*q,.77,1-ease(19.34,19.85));
 g.gaze={.24-.66*ease(17.83,20.42),.47*sin(3.71*t)*(.91-.76*q),.1*cosf(t*4)};
 g.turn={-.08+.13*sin(3*t),.24*cos(1.36*t),.04*sin(2*t)};
 float k=ease(31.71,33.28);
 g.gaze.x+=.97*k-.89*ease(34.03,34.84);
 g.turn.x+=.45*k;
 g.hip.y-=.416*k;
 g.hand[1]=mix(g.hand[1],{.34,.03,.41},k);
 g.hand[0]=mix(g.hand[0],{-.23,.82,.33},k);
 g.walkfoot[1].z+=.27*k;
 return g;
}
Pose judge(){
 float Y=ease(19.84,23.78),k=ease(21.22,24.67),r=ease(24.8,26.39),fade=ease(30.15,32.55);
 Pose j;j.role=3;j.speech=true;
 j.root=at({.37-.38*Y,0,-5.43+2.43*Y})*ry(-.55+.48*Y+.082*sin(t*1.9))*sc(2.81);
 j.hip.y-=.038*sin(Y*3*PI);
 j.turn={.05+.059*sin(t*1.73),.185*sin(t*1.28),.06*cos(2.3*t)};
 j.gaze={.15+.22*Y+.237*k-.31*r+.26*fade,.34*sin(1.4*t)-.39*k+.29*r,-.06+.1*sin(1.32*t)};
 j.hand[0]=mix({-.39,.956,.173},{-.309,1.32,.476},k);
 j.hand[0].y+=.044*sin(t*3.9)-.34*r;
 j.wrist[0].x=-1.94*k; j.curl[0]=.55-.44*k+.85*r;
 j.hand[1]=mix({.331,1.02,.26},{.142,1.475,.543},ease(28.5,30.83));
 j.hand[1].x+=.214*sin(t*2);j.hand[1].y-=.54*fade;
 j.curl[1]=.19+.71*ease(30.98,32);j.wrist[1].x=-1.87*ease(27.77,30.51);
 return j;
}
void trial(){
 if(rt>=26.46&&rt<28.80){foundry(true);return;}
 city();
 Pose s=mortal(0),j=judge();V a=s.root(s.face().p),b=j.root(j.face().p);
 s.build();j.build();
 for(int i=0;i<5;i++){float k=t-17.17-i*.52;pool({-.35f+(i%2?-.126f:.126f),0,4.14f-.72f*i},k);}
 pool({-.35,0,.92},rt-20.18,.42);
 V globe=j.palm(0)+V(0,.68,.13);
 float rise=ease(22.48,23.83),burst=ease(25.35,26.74);
 if(rise>.004&&rt<26.46)earth(globe,.498*rise,t*1.75,burst);
 float q=ease(16.9,19.52);
 if(rt<19.54){
  float o=2.942f*q-.82;
  lens(a+V(cos(o)*2.44,-1.38+.64*q,sin(o)*2.44),a-Y*(.84-.35*q),59-4*q,.076*sin(t*2),1);
 }else if(rt<21.28){
  float p=ease(19.54,21.28);lens({-1.3+2.68*p,.23+1.1*p,3.41-.89*p},{0,2.67+p*.65,-3},66-13*p,-.087+.13*p,.73);
 }else if(rt<23.98){
  float p=ease(21.28,23.98);V eye=b+V(1.54-.94*p,-1.15+.70*p,2.72-1.07*p);
  lamp(eye,{1.11,.69,.41},3.6);
  lens(eye,b+V(0,-.38+.26*p,0),49-6*p,.09-.16*p,2.6);
 }else if(rt<26.46){
  float p=ease(23.98,26.37);lens(globe+V(-1.56+2.18*p,.83-.45*p,1.85-.74*p),globe,54+3*p,-.078+.16*p,2.1);
  exposure=1+.68*pulse(t,25.52,.214);
 }else if(rt<32.23){
  float p=ease(28.80,32.23);
  V eye=b+V(-1.98+2.71*p,-2.09+.99*p,3.72-1.53*p);
  lamp(eye,{1.34,.47,.25},3.1);
  lens(eye,mix(j.palm(1),b,.46+.54*ease(28.76,31.8))-Y*.137,58-21*p,.079-.164*p,1.85);
 }else if(rt<34.29){
  float p=ease(32.23,34.29);
  V c=s.palm(1);pool({c.x,0,c.z},t-32.84);
  lamp(c,{1.81,.97,.31},1.64);
  if(rt<33.58)lens(a+V(.74-.52*p,-.13,-1.12+.48*p),a-Y*.21,46,.051,2.2);
  else{
   Pose m;m.role=1;m.root=at({.33,.02,-.39})*ry(2.61)*sc(.42);
   m.hand[0]={-.22,1.53,.33};m.gaze.x=.31;m.turn.y=.19*sin(t*6);m.build();
   lens({.26,.21,-1.11},{.30,.49,-.4},63,-.11,3);exposure=.83+.24*sin(t*18);
  }
 }else{
  float p=ease(34.28,35.96);V eye=b+V(1.02-1.4*p,-1.11+.76*p,2.13-.47*p);
  lamp(eye,{1.3,.66,.34},2.6);lens(eye,b,39-7*p,.06,2.45);
 }
}
