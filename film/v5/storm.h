#include "choice.h"
V plasma(134,292,452);
void fork(V a,V b,int seed,float power,float width,int n=26,bool splitting=true){
 V p=a;
 for(int j=1;j<=n;j++){
  float u=float(j)/n;
  float len=(a-b).len(),q=len*(.015+.082*sin(PI*u))*(j==n?0:1);
  int k=j+seed*61;
  V r=mix(a,b,u)+V(sin(u*13+seed)*.56+rnd(k)-.5,(rnd(k*4+60)-.5)*.61,rnd(k*8)-.5)*q;
  line(p,r,plasma*(power*1.85),width);
  line(p,r,plasma*(power*.61),width*3.22);
  if(splitting&&j%6==4&&j<n*.86){
   V c=r+V(rnd(k)*.63-.314,.06-.26*rnd(k*5),rnd(k*7)*.293-.148)*len;
   fork(r,c,k,power*.68,width*.45,12,false);
  }
  p=r;
 }
}
void surge(V p,float age,float span,float high){
 if(age<0||age>2.8)return;
 pool(p,age,high*.416);
 for(int i=0;i<671;i++){
  float a=i*5.8332,r=.17+.34*rnd(i+54);
  float delay=.16*rnd(i*23),b=max(0.f,age-delay);
  V dir={cos(a),0,sin(a)};
  float sp=span*(.53+.70*rnd(i+518));
  float v=high*(.38+.82*rnd(i+671))*(.69+.28*cos(a*6));
  V m=p+dir*(r+sp*b)+Y*(b*v-4.9*b*b);
  if(m.y<=0)continue;
  V velocity=dir*sp+Y*(v-9.8*b);
  line(m,m+velocity*(.003+.016*rnd(i)),V(104,172,210)*(.65+rnd(i+4)),.003+.013*rnd(i+31));
 }
}
void fjord(float calm){
 setup(3);fog=.081;shadowWidth=9;shadecenter={0,1,-1.34};
 float l=pulse(rt,61.51,.101)+.61*pulse(rt,61.83,.103)+.58*pulse(rt,62.67,.12)+.48*pulse(rt,63.77,.17)+.34*pulse(rt,66.16,.13)+.41*pulse(rt,69.23,.144)+.86*pulse(rt,70.35,.13);
 lightning=l;
 sky2=mix(V(54,114,154),V(38,52,85),calm);
 sky1=mix(V(8,16,36),V(15,11,26),calm);
 key=V(.76,1.26,1.52)*(.91-.48*calm);amb=V(.37,.46,.62)*(.83+.16*calm);
 for(int k=0;k<88;k++){
  float a=k*2.4,l=8+10*rnd(k);
  V o=V(cos(a),0,sin(a))*l;
  float high=.93+5.61*rnd(k+1);
  T f=at(o)*rz(.19*cos(a*17))*ry(a);
  profile(f,{{-.6,1.51,1.2},{high*.42,1.04,.79},{high*.83,.51,.54},{high,.17,.34}},V(39,48,67),ROCK,6);
 }
 for(int i:{-1,1})for(int k=0;k<16;k++){
  float height=.16+.34*rnd(k+i*.3+7);
  T c=at({i*(1.9+.38*rnd(k)),0,5.46-k*.931})*ry(.12*sin(k*12));
  box(c*rz(.081*cos(3*k)),{.415,height*.54,.422},V(46,57,79),ROCK);
  box(c*at({-.421*i,height*.31,0}),{.012,.022,.18},V(64,181,232),GLOW);
  if(k%4==0&&(i==-1||k>=10))box(c*at({1.4*i,.43,0})*rz(.17*i),{.39,1.62*rnd(k+3)+.18,.45},V(48,53,61),ROCK);
 }
 for(int j=0;j<4;j++){
  float a=rt*1.02+j;
  waves.push_back({{.84*sin(a+j),0,-1.68+2.01*sin(a)},fract(a*.23)*4.2,1.14-.81*calm});
 }
 if(calm<.76){
  for(int k=0;k<2904;k++){
   float h=fract(rnd(k+734)-t*(.74+.51*rnd(k*7+14)));
   V p={rnd(k)*12-6+1.78*h,h*8,rnd(k+2323)*15-9};
   line(p,p+V(.026,.128,0),V(51,72,89)*(.21+.69*rnd(k+971))*(1-calm),.0013);
  }
 }
 for(int s:{-1,1}){
  float e=l+.056f*(1-calm)*(1+sin(t*22));
  if(e>.039){
   fork({s*(1.1+1.68*sin(.3*t+s)),15,-6.8},{s*1.84,0,-6.37},int(rt*6)+s*5,e*1.94,.039);
   fork({s*6.5,9,2},{s*3.9,0,-1.86},int(rt*6)+s*19,e*1.42,.027);
  }
 }
}
void battle(){
 float calm=ease(70.41,70.71);
 fjord(calm);
 if(rt>=78.6){
  lens({0,3.3,-2},{sin(t)*.4,7,-5},66,.08+.13*(rt-78.6));exposure=.31-.29*ease(79.52,80);
  specks({0,5,-4},136,5,true);return;
 }
 float fall=ease(61.52,62.65),crouch=pulse(rt,62.78,.37),stand=ease(62.79,64.37),grip=ease(64.32,66.93);
 float step=ease(68.78,69.34),leap=ease(69.29,70.452),high=sin(leap*PI),smash=ease(70.026,70.456);
 float blow=1-ease(70.39,70.64),echo=ease(75.68,76.68),gold=pulse(rt,75.91,.44)+echo*.51;
 float impact=pulse(rt,62.66,.16),halt=pulse(rt,70.48,.096),ringing=pulse(rt,70.44,.35);
 float shake=(impact*.071+.051*halt+.016*pulse(rt,69.29,.213))*sin(t*91);
 float xr=.34*smash,yr=6.37*(1-fall*fall)+high*.93;
 float zr=-4.6+1.36*step+2.36*leap;
 Pose g;g.role=4;g.item=2;g.wind=1.45+high-.98*calm;
 g.root=at({xr,yr,zr})*ry(.49*(1-fall)-.24*(1-stand)+.11*sin(t*1.65)*(1-leap)-.62*high)*sc(1.53);
 g.speech=rt<66.99;
 g.heat=(.60+.4*sq(sin(rt*4.35)))*blow+.33*echo;
 g.hip.y-=.257*crouch+.131*step+.081*smash+.034*high;
 g.walkfoot[0].z+=.24*(1-stand)+.28*step+.087*smash;
 g.walkfoot[1].z-=.30*crouch+.32*step+.11*smash;
 g.walkfoot[1].y+=.41*high;
 g.walkfoot[0].y+=.29*sin(PI*step);
 g.turn={.19*(1-stand)+.581*crouch-.085*grip-.14*high+.22*step+.449*smash,.13*sin(t*2.61)*(1-leap)+.29*grip-.36*step-.36*high,.09*crouch-.12*high+.063*smash};
 g.gaze={.22+.54*crouch-.16*stand+.12*grip+.061*sin(3.21*t)-.35*smash+.32*high-.29*echo,-g.turn.y+.14*sin(t*2.24)*(1-smash)-.13*smash+.14*echo,.103*cos(t*1.95)*blow+.093*echo};
 g.feel=-.48+.66*echo;g.look=-.17+.46*echo;g.lid=pulse(rt,62.7,.13)*.89+.74*halt;
 g.hand[0]=mix({-.36,1.63,-.18},{-.42,.48,.51},ease(61.87,62.76));
 g.hand[0]=mix(g.hand[0],{-.42,.97,.21},stand);
 g.hand[0]=mix(g.hand[0],{-.465,1.46,.45},grip);g.hand[0].y+=.036*sin(t*3.3);
 g.hand[0]=mix(g.hand[0],{-.346,1.95,-.148},ease(68.85,69.72));
 g.hand[0]=mix(g.hand[0],{-.221,1.106,.781},smash);
 g.wrist[0]={0,.14+1.43*ease(68.8,69.69),-1.48-.88*(1-fall)+1.81*crouch+.97*stand-1.09*grip-1.02*step+2.44*smash};
 g.curl[0]=1;
 g.hand[1]=mix({.45,.96,.23},{.46,.076,.61},crouch);
 g.hand[1]=mix(g.hand[1],{.36,1.29,.35},grip);
 g.hand[1]=mix(g.hand[1],{.44,.81,-.16},leap);g.curl[1]=.33+.59*step;
 T weapon=g.root*at(g.hand[0])*ry(g.wrist[0].y)*rz(g.wrist[0].z)*sc(1.23)*at({0,-.085,.032})*rz(1.57)*ry(.16);
 V steelhead=weapon({0,.527,0}),a=headpos(g);
 g.build();
 if(rt<70.54){
  float zap=(.15+.55*sq(cosf(t*8))+.41*high+.82*lightning)*blow;
  for(int i=0;i<3;i++){
   float q=i*2.09+t*7;
   fork(steelhead,steelhead+V(2.91*cos(q),5.18,2.81*sin(q)),int(t*8)+i*11,zap,.013,21);
  }
  fork(g.palm(0),steelhead,int(t*12),1.71*blow,.022,19,false);
  lamp(steelhead,{.31*zap,1.19*zap,2.35*zap},1.82);
 }
 surge({0,0,-4.28},rt-62.63,2.61,6.7);
 surge({-.17,0,-2.91},rt-69.18,2.35,4.7);
 surge({.13,0,-.5},rt-70.31,1.38,5.65);
 float present=ease(66.73,68.89),brace=ease(68.81,69.76),ring=ease(70.146,70.449);
 Pose h;h.item=1;h.speech=rt>67.18&&rt<69.03;h.wind=1.42+.65*high-.89*calm;
 h.root=at({.0,0,1.84+.045*brace})*ry(PI+.11*sin(t*2.42)*blow+.31*brace*(1-ring));
 h.walkfoot[1].z-=.26*brace;h.walkfoot[0].z+=.23*brace;
 h.hip.y-=.18*brace-.057*ring;
 h.turn={-.059-.19*brace+.25*ring-.071*halt,.23*cos(t*2.1)*(1-brace)+.37*brace-.38*ring,-.074*brace};
 h.gaze={-.15+.11*sin(t*2.3)-.26*high+.13*pulse(rt,68.33,.47)+.071*ring,-h.turn.y-.21*present+.23*ring,.11*cos(t*3.1)*blow};
 h.hand[1]=mix({.28,.91,.05},{.27,1.61,.32},present);
 h.hand[1]=mix(h.hand[1],{.43,1.33,.13},brace);
 h.hand[1]=mix(h.hand[1],{.44,1.59,.48},ring);
 h.hand[1].y+=.04*sin(t*2)+.156*ringing*sin((rt-70.26)*24);
 h.wrist[1].z=.081+.195*ringing*sin(t*28);h.curl[1]=.98;
 h.hand[0]=mix({-.29,.92,.11},{-.32,1.29,.25},brace);h.curl[0]=.64+.34*brace;h.lid=.85*halt;h.heat=.39*present+.54*ringing+.52*gold;
 h.build();
 V b=headpos(h),bellpos=h.palm(1)+V(0,-.234,-.039);
 lamp(bellpos,V(1.04,.59,.11)*(.29*present+.92*ringing+gold),.79);
 lamp(a+V(.42,.47,.68),V(1.02,.63,.42)*(.91+.14*echo),1.015);
 lamp(a+V(-.72,.13,-.23),{.16,.65,1.62},1.46);
 if(calm>.05){
  lamp(a+V(-.21,.08,.31),V(1.31,.67,.16)*gold,.37);
  sparks(steelhead,rt-70.452,.57,ice);
  specks({0,1.63,.74},248,4.25,false);
 }
 exposure=.93+.21*halt+.24*impact;
 if(rt<62.41){
  float q=ease(61.4,62.42);
  lens({-2.91+2*q,.18+.39*q,1.28-q},V(0,3.9,-4.6)+Y*(yr*.58),78-13*q,.23-.38*q,1.11);
 }else if(rt<63.42){
  float q=ease(62.4,63.42);
  lens({-2.61+2.89*q,.21+.06*q+shake,-2.73+1.5*q},{0,.9+.78*q,-4.6},67+q*6,-.13+.2*q+shake,1.31);
 }else if(rt<64.53){
  float q=ease(63.42,64.53);
  lens(a+V(1.92-2.41*q,-2.25+1.79*q,3.62-2.09*q),a-Y*(.88-.67*q),64-21*q,.08-.14*q,2.65);
 }else if(rt<66.98){
  float q=ease(64.52,66.98);
  lens(a+V(.602-.82*q,-.48+.43*q,1.403-.57*q),a-Y*(.186-.127*q),47-11*q,.087-.112*q,2.44);
 }else if(rt<69.01){
  float q=ease(66.98,69.01);
  lamp(b+V(.059,.24,-.61),{.31,.21,.18},1.02);
  lens(b+V(.5-.97*q,.169-.267*q,-.89-.39*q),b+V(-.139*q,-.083-.078*q,0),40+7*q,.031-.142*q,2.22);
 }else if(rt<69.58){
  float q=ease(69,69.58);
  lens({1.98+.48*q,.16+.82*q,-1.81+2*q},g.root({0,.78+.73*q,.19}),66+.82*q,.16-.28*q,1.31);
 }else if(rt<70.222){
  float q=ease(69.58,70.23);
  lens({6.67-.86*q,2.95-.32*q,-1.76+.63*q},{0,2.02+.31*q,-.65+1.03*q},79-4*q,-.071+.15*q,1.09);
 }else if(rt<70.481){
  lens(bellpos+V(-.16,.09,-.49),bellpos,43,-.11+.24*ring,1.56);
 }else if(rt<73.16){
  float q=ease(70.48,73.16);
  V center=mix(b,steelhead,.52);
  lens(center+V(2.45+.84*q,.032-.59*q+shake,.11-.51*q),center,62-17*q,.089-.165*q+shake,1.27);
 }else if(rt<75.67){
  float q=ease(73.16,75.67);
  lens(bellpos+V(-.43+.26*q,.07+.063*q,-.65+.29*q),bellpos+Y*.02,54-13*q,.11-.24*q,2.66);
 }else{
  float q=ease(75.67,78.68);
  T f=g.root*g.face();
  T pupil=f*at({-.039,.032,.095});
  V c=mix(a,pupil.p,q);
  lens(c+f.d({-.41+.39*q,.011+.018*q,.95-.742*q}),c,45-19*q,-.064+.136*q,2.53);
  exposure=.91-.28*echo;
 }
}
