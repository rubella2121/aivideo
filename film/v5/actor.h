#include "head.h"
V bronze=hex(0xd4954a),dark=hex(0x22283a),steel=hex(0x657187),leather=hex(0x53312b),fire=hex(0xffad58),coal=hex(0x131220);
void bell(T f,float l=0){
 profile(f,{{.01,.001,.001},{0,.029,.029},{-.009,.039,.039},{-.060,.046,.046},{-.089,.059,.059},{-.095,.067,.067},{-.102,.067,.067},{-.106,.061,.061},{-.076,.046,.046}},bronze,GOLD,36);
 ring(f*rx(1.571)*at({0,.0,.086}),.057,.0026,fire,GOLD,35);
 ring(f*at({0,.018,0}),.017,.0044,bronze,GOLD,18);
 for(int i=0;i<12;i++){
  float y=-i*.0087f;auto seam=[](float y){return V(.005*sin(84*y)+.002*cos(212*y),y,.039+max(0.f,-y-.038f)*.27+max(0.f,-y-.065f)*.31);};
  rod(f(seam(y)),f(seam(y-.0087)),.0016,.0016,mix(steel,V(420,303,102),l),l>.28?GLOW:METAL,6);
 }
 T p=f*rz(.51*sin(15*t));rod(p({}),p({0,-.105,0}),.004,.004,dark);
 ball(p*at({0,-.107,0}),{.013,.013,.013},bronze,GOLD);
}
void hammer(T h,float charge){
 rod(h({0,-.23,0}),h({0,.57,0}),.037,.049,leather);
 for(int j=0;j<15;j++)ring(h*at({0,-.208+.047*j,0})*rx(PI*.5+.09),.04,.004,j%4?dark:bronze,METAL,14);
 T f=h*at({0,.527,0});
 box(f,{.262,.142,.154},hex(0x475464));box(f,{.040,.147,.159},hex(0xa36141),GOLD);
 for(int k:{-1,1}){
  T p=f*at({k*.254,0,0});box(p,{.019,.148,.16},steel);
  box(p*at({k*.022,0,0}),{.006,.126,.142},dark);
  for(int j:{-1,1})for(int L=0;L<4;L++){
   T q=f*at({k*(.073+.042*L),0,j*.155});
   box(q*rz(k*.38),{.005,.061,.002},charge>.01?V(65,198,251)*charge:bronze,charge>.01?GLOW:GOLD);
   for(int v:{-1,1})box(q*at({0,.032*v,0})*rz(-k*.91),{.003,.022,.002},bronze,GOLD);
  }
 }
}
struct Pose{
 int role=0;T root; // origin at ground, forward local Z
 V hip={0,.939,0},turn={},gaze={},walkfoot[2]={{-.118,.10,.064},{.118,.10,-.061}},hand[2]={{-.272,.881,.075},{.28,.89,.031}};
 V wrist[2]={{},{}};float curl[2]={.51,.61},look=0,feel=-.25,lid=0,wind=1,heat=0;
 int item=0;bool speech=false,poor=false,boots=true;
 T torso(){return at(hip)*ry(turn.y)*rz(turn.z)*rx(turn.x);}
 T face(){return torso()*at({0,.679,.031})*ry(gaze.y)*rx(gaze.x)*rz(gaze.z)*at({0,.078,.006});}
 V palm(int i){return root(hand[i]);}
 void build(){
  bool thor=role==4,sage=role==3,maiden=role==2,tech=role==1,soldier=role==0;
  float muscle=thor?1.23:sage?1.12:maiden||tech?.87:1;
  T B=root*torso(),F=root*face();
  V sk=skin(role),base=tech?hex(0xe6a02a):maiden?V(37,38,69):sage?V(65,36,52):thor?V(43,51,72):V(49,54,67);
  V trim=maiden?hex(0xc6c4d8):bronze;
  T U=B;U.i=U.i*muscle;
  profile(U,{{-.136,.138,.103},{-.053,.189,.131},{.061,.172,.137},{.148,.154,.112},{.262,.171,.122},{.433,.222,.157},{.55,.22,.115},{.599,.115,.10},{.608,.071,.073}},base,CLOTH,22,.031);
  profile(B,{{.53,.085,.080},{.68,.064,.063,.036},{.731,.073,.084,.036}},sk,SKIN,15);
  if(!poor)head(F,role,max(lid,pulse(fmod(t+.552*role,3.62),.795,.061)),look,feel,speech);
  else ball(F,{.104,.13,.116},coal,CLOTH,8);
  if(thor||soldier){
   for(int i=0;i<5;i++){
    float r=.179+.013*i;
    T v=U*at({0,.147+i*.074,0});
    profile(v,{{0,r+.005,.144+.006*i},{.022,r+.011,.15+.006*i},{.09,r+.002,.123+.009*i}},steel*(.75-i*.035),METAL,20);
    for(int k:{-1,1}){
     if(!poor)ball(v*at({k*r*.64,.018,.115+.003*i}),{.009,.009,.008},trim,GOLD,7);
     if(thor)box(v*at({k*.074,.036,.162+i*.002})*rz(k*.22),{.068,.011,.006},dark);
    }
   }
   box(U*at({.004,.34,.164})*rz(-.42),{.026,.24,.011},leather,CLOTH);
   box(U*at({.014,.361,.178})*rz(-.42),{.038,.032,.007},bronze,GOLD);
   box(U*at({.014,.361,.186})*rz(-.42),{.025,.022,.006},leather);
  }
  if(tech){
   for(int j:{-1,1}){
    box(U*at({.102*j,.32,.131})*rz(-j*.12),{.016,.238,.012},dark,CLOTH);
    box(U*at({.105*j,.332,.15}),{.036,.043,.012},leather);
    box(U*at({.105*j,.322,.165}),{.026,.024,.006},dark);
   }
   for(int i=0;i<5;i++)box(U*at({0,.202+.052*i,.149}),{.006,.019,.005},leather);
  }
  if(!poor){
    for(int i:{-1,1}){
     T ep=U*at({i*.174,.535,.087})*rz(i*.38);
     ball(ep,{.041,.041,.021},trim,GOLD);
     ball(ep*at({0,0,.018}),{.026,.026,.011},thor?V(52,186,254):leather,thor?GLOW:METAL);
     if(soldier||thor)for(int k=0;k<7;k++){
      T q=U*at({i*.122,.15+.052*k,.118+.005*k});
      ball(q,{.006,.006,.005},bronze,GOLD,6);
     }
    }
   }
   profile(U,{{.057,.19,.147},{.062,.194,.154},{.119,.176,.143},{.124,.173,.135}},leather,CLOTH);
  box(U*at({0,.091,.154}),{.052,.037,.011},trim,GOLD);
  box(U*at({0,.091,.165}),{.038,.024,.006},dark);
  if(maiden||sage){
   // segmented, weighted folds, trailing hem
   int s=verts.size(),n=64;
   for(int j=0;j<=14;j++)for(int i=0;i<=n;i++){
    float a=i*Tau/n,h=j/14.f,r=.157+.257*powf(h,1.58f)+(.009+.013*h)*sin(12*a+h*3+.6*sin(t*3));
    V v=B({r*sinf(a),.09-h*(hip.y+.066),r*.74f*cosf(a)-h*h*.13});
    v.x-=sq(h)*.144f*wind*sin(3*t+a+.6*j);v.z-=h*h*.145*wind;
    v.y=mix(v.y,root({0,.02+.019*sin(a*6+3*t),0}).y,h*h*h);
    vertex(v,norm(B.d({sinf(a)+.32*cosf(a*12),.16,cosf(a)})),i<2||i>62||j==14?trim:base*(.78+.23*cosf(a*12+h*2.5)),i*.065,h);
   }
   grid(s,15,n+1,CLOTH);
   profile(U,{{.42,.228,.168},{.458,.262,.163},{.531,.268,.167},{.599,.136,.124},{.652,.099,.103}},base,CLOTH,25,.10);
   for(int q=0;q<3;q++){
    for(float side:{-1.f,1.f})lock(U,{side*.18f,.565f,.092f},{side*.19f,.462f,.18f},{0,.28f+q*.065f,.166f},.008,.004,trim,GOLD,10);
   }
   ring(U*at({0,.409,.19}),.045,.005,trim,GOLD,23);
   ball(U*at({0,.41,.188}),{.024,.051,.019},sage?fire:V(90,191,216),GLOW);
  }
  if(soldier||thor){
   V red=soldier?V(152,28,36):V(44,34,42);
   for(int j=0;j<4;j++){
    T q=B*at({0,.515+j*.023,.003})*rz(.17f*cos(j*2.f))*rx(1.38);
    int k=verts.size();ring(q,(.166f-j*.015f)*muscle,thor?.044:.039,red*(1-.094*j),CLOTH,26,8);
   }
   for(int j=0;j<(thor?1:2);j++){
    int a=verts.size();
    for(int i=0;i<=22;i++)for(int k=0;k<=6;k++){
     float u=i/22.f,r=k/6.f-.5f,phase=u*11-t*(thor?6:9)+j;
     float w=(thor?.44+.54*u:.125-.044*u)*(r+.04*sin(phase+r*17));
     V v={w-u*wind*(.41+.11*j)+u*.108f*sin(phase),.56f-u*(thor?1.08:.24+j*.16)+u*wind*.105f*cos(phase+2*r),-.13f-u*(.19+.64*wind)+u*.074f*sin(phase+.71)};
     vertex(B(v),norm(B.d({.22f*sin(phase),.74f*sin(phase+r),1})),k==0&&thor?bronze:red*(.86+.22*sin(r*14+phase)),u,r);
    }
    grid(a,23,7,CLOTH);
   }
  }
  for(int j:{0,1}){
   float side=j?1:-1;
   V top=hip+V(.102f*side,0,0),end=walkfoot[j];
   V knee=ik(top,end,{side*.154f,0,1},.447,.43);
   T a=root*seg(top,knee),b=root*seg(knee,end);
   float l=(top-knee).len(),v=(end-knee).len();
   V pants=tech?base*.92:base*.68;
   if(!(maiden||sage)){
    profile(a,{{-.038,.088,.105},{.04,.106,.109},{.11,.108,.114},{.23,.091,.102},{l-.052,.086,.087},{l+.025,.071,.066}},pants,CLOTH,15,.04);
    ball(root*at(knee),{.084,.085,.085},pants,CLOTH);
    profile(b,{{0,.079,.083},{v*.21,.085,.086},{v*.52,.072,.073},{v*.82,.053,.057},{v,.051,.054}},boots?leather:sk,boots?CLOTH:SKIN,14);
    if(boots){
     for(int q=0;q<4;q++){
      float h=.039+q*.071,r=.095-q*.009;
      profile(b*at({0,h,0}),{{0,r,r},{.041,r-.005,r}},q==0||thor?steel:dark,METAL,13);
     }
    }
   }
   if(sage||maiden)end={side*.068f,.093,0};T foot=root*at(end)*ry(side*.075);
   ball(foot*at({0,-.038,.054}),{.069,.055,.143},boots?dark:sk,boots?CLOTH:SKIN);
   if(boots)box(foot*at({0,-.078,.062}),{.066,.02,.129},coal,CLOTH);
   if(!boots)for(int i=0;i<5;i++)ball(foot*at({side*(-.043+.023*i),-.07,.177-.008*i}),{.018,.023,.038},sk);
   // Shoulder, elbow and independent wrist, solved from the target grip.
   V shoulder=torso()({side*.212f*muscle,.5,0}),target=hand[j];
   V elbow=ik(shoulder,target,{side*.45f,-.63,-.92},.30,.315);
   T upper=root*seg(shoulder,elbow),lower=root*seg(elbow,target);
   float m=(elbow-shoulder).len(),n=(target-elbow).len();
   V sleeve=thor?sk:base;
   float R=.072*muscle;
   ball(upper,{R*1.45,R*1.46,R*1.28},base,CLOTH);
   profile(upper,{{0,R,R},{m*.29,R*1.26,R*1.28},{m*.53,R*1.14,R*1.29},{m*.80,R*1.06,R*1.12},{m,R*.86,R*.91}},sleeve,thor?SKIN:CLOTH,14,.025);
   if(soldier||thor||maiden){
    for(int k=0;k<3;k++){
     float r=R*(1.55-.05*k);
     profile(upper*at({0,.05*k-.041,0}),{{-.033,r*.86,r*.9},{0,r,r},{.054,r,r}},k==1?leather:steel,METAL,14);
    }
   }
   V fore=tech||maiden||sage?base:sk;
   ball(lower,{R,R,R},fore,CLOTH);
   profile(lower,{{0,R*.89,R*.86},{n*.22,R*1.02,R*1.08},{n*.58,R*.78,R*.83},{n,R*.54,R*.57}},fore,tech||maiden||sage?CLOTH:SKIN,14);
   profile(lower*at({0,n-.095,0}),{{-.013,R*.74,R*.81},{0,R*.83,R*.84},{.084,R*.68,R*.73}},tech?coal:maiden?trim:steel,METAL,14);
   T H=root*at(target)*ry(wrist[j].y)*rx(wrist[j].x)*rz(wrist[j].z)*sc(muscle);
   V glove=tech?dark:sk;
   float d=curl[j];ball(H*at({0,-.052,0}),{.049,.067,.038},glove);
   for(int k=0;k<4;k++){
    T v=H*at({(k-1.5f)*.023f,-.088,.006})*rz((k-1.5f)*.083*(1-d))*rx(-d*.96);
    for(int l=0;l<3;l++){
     float len=(.031f-l*.004)*(k==3?.81:1);
     rod(v({}),v({0,-len,0}),.013*muscle,.011*muscle,glove,SKIN,7);
     v=v*at({0,-len,0})*rx(-d*1.31);ball(v,{.011,.013,.012},glove,SKIN,7);
    }
   }
   lock(H,{-.036f*side,-.035,0},{-.061f*side,-.067,.056},{-.022f*side,-.098,.048},.021,.013,glove,SKIN,6);
   if(item==1&&j==1){
    V u=H({0,-.089,.043});V top=u-root.d(Y*.052);
    rod(u,top,.005,.004,leather);
    bell(at(top)*ry(.37)*rz(.136*sin(t*7)+heat*.7)*at({0,-.026,0}),heat);
   }
   if(item==2&&j==0)hammer(H*at({0,-.085,.032})*rz(1.57)*ry(.16),heat);
   if(item==3&&j==1)for(int u:{-1,1}){
    T tool=H*at({0,-.066,.036})*rx(1.48)*rz((.058+.32*(1-heat))*u);
    box(tool*at({0,-.067,0}),{.011,.09,.013},V(177,43,34));
    box(tool*at({0,-.21,0}),{.008,.057,.014},steel);
   }
  }
 }
};
