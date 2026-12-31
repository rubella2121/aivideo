#include "render.h"
V base[468];vector<array<int,3>> fs;
float talk[1922][4];
void init(int w,int h){
 for(int i=0;i<1024*1024;i++)noiseTable[i]=rnd(i);
 film.size(w,h);mirror.size(w/2,h/2);shadow.size(808,808);
 ifstream in("face.obj");string l;int j=0;
 while(getline(in,l)){
  istringstream s(l);string k;s>>k;
  if(k=="v"){s>>base[j].x>>base[j].y>>base[j].z;j++;}
  if(k=="f"){array<int,3> f;for(int &i:f){string a;s>>a;i=stoi(a)-1;}fs.push_back(f);}
 }
 ifstream cues("cues",ios::binary);cues.read((char*)talk,sizeof(talk));
}
V skin(int role){return hex((int[]){0xce8968,0xf1b595,0xe6b4a1,0xd0854c,0xc47b58}[role]);}
V hair(int role){return hex((int[]){0x292331,0x281e27,0xd3d3e3,0x823915,0x8c3523}[role]);}
void head(T S,int role,float blink,float look,float emotion,bool speech){
 bool girl=role==1||role==2,thor=role==4,mask=role==3;
 T A=S*at({0,0,.036})*sc(.0122);
 V sk=skin(role),hc=hair(role);
 float *cue=talk[clamp(int(rt*24+.5),0,1919)];
 float open=speech?1.95*cue[0]:0,width=speech?cue[1]:1;
 V points[468];V normals[468];int start=verts.size();
 for(int i=0;i<468;i++){
  V p=base[i];float mouth=gs(p.x/3.56)*gs((p.y+4.31)/1.46);
  p.y-=.135f*sm(-4.30,-3.87,p.y)*mouth;
  float jaw=sm(-4.14,-4.55,p.y);
  p.y-=jaw*(open-.25)*(.50+.5*gs(p.x/2.14));
  p.z-=.3*jaw*open;
  p.x*=1+mouth*(width-1);
  p.x*=1+(girl?-.064:thor?.13:.045)*sm(1,-7,p.y);
  p.z-=.60*gs(p.x/1.16)*gs((p.y+.83)/1.76);
  p.y+=gs((abs(p.x)-3.2)/1.5)*gs((p.y-4.6)/1.3)*emotion*.51;
  p.y+=mouth*emotion*sq(p.x)*.19;
  if(mask)p.z+=.15*gs(p.x/1.6);
  if(girl)p.y-=.14*gs((p.y-2.1)/.43);
  points[i]=p;
 }
 for(auto f:fs){
  V a=points[f[0]],b=points[f[1]],c=points[f[2]];
  V m=cross(b-a,c-a);
  for(int i:f)normals[i]+=m;
 }
 for(int i=0;i<468;i++){
  V p=points[i],a=base[i];float lip=gs((a.y+4.25)/.935)*gs(a.x/2.31);
  float orbit=gs((abs(a.x)-3.24)/2.3)*gs((a.y-2.75)/1.18);
  float blush=gs((abs(a.x)-4.14)/1.91)*gs((a.y-.37)/1.45);
  V col=mix(sk,sk*V(.69,.29,.45),lip*.97);
  col=col*(1-.43*orbit-.17*sm(-5.75,-9,a.y))+V(16,-7,1)*blush;
  vertex(A(p),norm(A.d(normals[i])),col,a.x*.015,a.y*.015);
 }
 for(auto f:fs)tri(start+f[0],start+f[1],start+f[2],mask?GOLD:SKIN);
 ball(S*at({0,.028,-.032}),{.094,.119,.096},mask?sk:hc,mask?GOLD:HAIR,26);
 // Wrap the jaw into the temporal region and connect the chin to the neck.
 int edge[]={127,234,93,132,58,172,136,150,149,176,148,152,377,400,378,379,365,397,288,361,323,454,356};
 int startEdge=verts.size();
 for(int a:edge){
  V v=points[a];
  for(int j=0;j<7;j++){
   float u=j/6.f;V q=mix(v,V(v.x*.79,max(-6.f,v.y+1.55f),-5.85),u);
   V n=mix(norm(normals[a]),norm({q.x,-5,-5}),u);
   vertex(A(q),norm(A.d(n)),sk*(.83-.43*u),v.x*.09,u*.12);
  }
 }
 grid(startEdge,23,7,mask?GOLD:SKIN);
 if(mask)ball(S*at({0,.06,.012}),{.087,.083,.074},sk,GOLD,22);
 V ink=hex(0x231720);
 for(float side:{-1.f,1.f}){
  ball(S*at({side*.088,-.001,-.002})*rz(.25*side),{.017,.035,.016},sk);
  ball(S*at({side*.094,0,.007}),{.009,.022,.011},sk*.62);
  if(girl||thor)ring(S*at({side*.094,-.031,.008}),.011,.0028,hex(0xfac173),GOLD,14);
  // articulated eyelids and iris in a local orbital frame
  T o=A*at({side*3.18f,2.60,3.91})*ry(.216*side)*rz(side*(girl?.13:.064));
  float height=(1-blink)*(girl?.635:.50)*(.82+emotion*.26);
  auto eyePt=[&](float x,float y){return V(x,y,.42-.176*x*x-.21*y*y);};
  for(int j=0;j<=13;j++){
   float a=(j/14.f)*2-1,b=a+2/14.f;
   V a0=eyePt(a*1.55,-height*.7*(1-a*a)),b0=eyePt(b*1.55,-height*.7*(1-b*b));
   V a1=eyePt(a*1.55,height*(1-a*a)),b1=eyePt(b*1.55,height*(1-b*b));
   quad(o(a0),o(b0),o(b1),o(a1),mask?hex(0xbe712b):hex(0xe8dfda),mask?GLOW:SKIN);
   rod(o(a1+Z*.05),o(b1+Z*.05),.0014,.0014,ink,INK,6);
   rod(o(a0+Z*.035),o(b0+Z*.035),.00064,.00064,ink,INK,5);
  }
  if(height>.055){
   T pupil=o*at({look*.52f-side*.102f,.03,.395});
   V color=mask?V(340,240,100):thor?mix(V(160,242,290),V(520,228,37),sm(75.74,76.14,rt)):role==2?V(125,220,208):V(155,86,39);
   ball(pupil,{.52,min(height*.76f,.53f),.078},ink,INK,16);
   ball(pupil*at({0,0,.057}),{.40,min(height*.65f,.41f),.072},color,mask||thor?GLOW:GOLD,16);
   ball(pupil*at({0,.038,.128}),{.22,min(height*.47f,.30f),.035},ink,INK);
   ball(pupil*at({.141,.115,.17}),{.095,.092,.05},V(325,292,217),GLOW,7);
  }
  if(blink>.012){
   ball(o*at({0,.30f*(1-blink),.21}),{1.57,.22f+.33f*blink,.21},sk*.68,SKIN);
   if(blink>.65)lock(o,{-1.48,-.04,.09},{0,-.12,.8},{1.48,-.04,.09},.086,.057,ink,INK,12);
  }
  V brow=thor?hc*.70:mask?sk*.37:role==2?V(98,76,85):hex(0x241820);
  lock(A,{1.42f*side,3.79f+.53f*emotion,5.64},{3.56f*side,4.94f+.57f*emotion,5.48},{5.85f*side,4.19,2.84},girl?.185:.32,.052,brow,HAIR,12);
  ball(A*at({.68f*side,-1.79,5.92})*rz(.26*side),{.29,.113,.15},sk*.22,INK);
 }
 // Lips surround a recessed cavity. The teeth disappear as lips close.
 T mouth=A*at({0,-4.22f-open*.41f,4.94});
 ball(mouth,{2.17f*width,.124f+.49f*open,.405},hex(0x230e16),INK,22);
 if(open>.24&&speech){
  ball(mouth*at({0,.214f*open,.255}),{1.76f*width,min(.18f,open*.158f)*cue[2],.206},hex(0xd5b9a6),SKIN,16);
  ball(mouth*at({0,-.30f*open,.257}),{1.43f*width,.116f*open,.18},hex(0x863e42),SKIN,15);
 }
 lock(A,{-2.17f*width,-4.24f,4.14},{0,-4.16,6.59},{2.17f*width,-4.24f,4.14},.11,.068,ink,INK,15);
 if(mask||role==0){
  V line=mask?V(55,20,10):V(109,43,36);
  V a(-3.91,6.7,4.16);
  for(int i:{105,52,159,145,230,229,118,117,123}){
   V b=points[i]+V(0,0,.111);
   if(i!=145)rod(A(a),A(b),mask?.0015:.00085,.001,line,INK,5);
   a=b;
  }
 }
 if(mask){
  for(int i=0;i<11;i++){
   float phi=(i-5)*.18;
   T k=S*rz(phi);
   box(k*at({0,.152+.03*abs(phi),-.028}),{.006,.047+.028*(i%2),.014},hex(0xb46826),GOLD);
  }
  ring(S*at({0,.036,-.097}),.196,.005,hex(0xfaa754),GOLD,60);
  return;
 }
 ball(S*at({0,.085,-.009}),{.103,.082,.104},hc*.67,HAIR,22);
 float tt=t*(role==4?6.3:4.5);
 for(int j=0;j<107;j++){
  float r=rnd(j+31),a=(j+.41f)*Tau/107,s=sinf(a),c=cosf(a);
  V p(s*.032,.146+.012*r,c*.042-.006);
  float length=role==2?.78:thor?.369:.17;
  float h=length*(.70+.46*r),w=sin(tt+j*.49)*.024;
  V q(s*(.112f+.061*r),.082+.086*r,c*.124);
  V end(s*(.103+.015*r)+w*.41,-.01-h*(.31+.24*r),c*.119-w*.44);
  if(c>.57){
   end={.089f*(s*.94+(role==0?.33:.17)),.08+r*.049-.071*(1-abs(s))+(role==0?-.03:.024),.122f-.042f*abs(s)};
   if(role==0||role==1){
    float sign=s>-.14?1:-1;
    end={.098*sign-.021*(r-.5),.078+.083*r-.075*abs(s),.046+.038*r};
    q={.018f*(s+.09f),.143+.054*r,.181-.036*abs(s)};
    if(role==1){end.y-=.048;end.z+=.013;}
    if(j%6==1){end.x=.061*s-.019;end.y=.038+.051*r;end.z=.127-.019*abs(s);q.x+=.028;}
   }
   if(role==2){end={s*.146f+(s>0?.029:-.029),-.074+r*.151,.06};q.z=.155;q.x+=.024*(s>0?1:-1);
    if(abs(s)<.34){end={s>0?.113f:-.113f,.022+.053*r,.062};q.x=s>0?.044:-.044;}
   }
   if(thor){end={s*.192f+w-.052,.014+r*.069,-.26+.04*r};q.z=.153-.064*abs(s);q.y=.148+r*.046;p={s*.083f,.081+.024*r,.101-.05*abs(s)};}
  }else if(role==2||thor){
   end={s*(.17+.056*r)-h*(.41+.16*cosf(tt+j*.07)),.095-h*.87+w,c*.17-.32*h+.052*sinf(tt+j*.26)};
   q={s*.145f+.025*sin(tt*.74+j*.42),.093+h*.11+w,c*.138-.092};
  }else if(c<-.10){end.y=-.063+.052*r;}
  lock(S,p,q,end,.008+r*.016,.00038,hc*(.59+.74*r),HAIR,role==2?10:6,{s,0,c},.68);
 }
 if(thor){
  ball(S*at({0,-.099,.064}),{.074,.05,.052},hc*.64,HAIR,18);
  for(int j=0;j<44;j++){
   float a=(j-22)*.068;
   lock(S,{.074f*sinf(a),-.070f+.043f*abs(sinf(a)),.121f-.068f*(1-cosf(a))},{.091f*sinf(a),-.12,.148f-.034f*abs(sinf(a))},{.039f*sinf(a),-.173-.042*rnd(j),.119+.015*sin(tt+a)},.009,.0015,hc*(.62+.41*rnd(51+j)),HAIR,7);
  }
  for(float h:{-1.f,1.f})for(int j=0;j<18;j++){
   float r=(j+.3)/18,z=.07+.031*r;
   lock(S,{h*(.082f-.044f*r),-.012f-.049f*r,z-.033f},{.092f*h,-.116,.118},{h*.035f,-.173f-.061f*r,.117f+.012f*sinf(tt+j*.1)},.018,.002,hc*(.71+.53*rnd(j+77)),HAIR,8);
  }
  for(float h:{-1.f,1.f})lock(S,{0,-.032,.115},{h*.034f,-.026,.109},{h*.069f,-.084,.098},.011,.004,hc*.8,HAIR,9);
  for(int j=0;j<12;j++)lock(S,{(rnd(j)-.5f)*.065f,-.085,.10},{.004,-.117,.145},{(rnd(j*51)-.5f)*.072f,-.23,.105},.013,.003,hc*(.7+.45*rnd(j)),HAIR);
  for(int j=0;j<7;j++){
   T g=S*at({.013*sin(tt-.7*j),-.2-.028*j,.122+.011*cos(tt-j*.52)});
   ball(g,{.032-.002*j,.033,.028-.0017*j},hc*(.79+.049*j),HAIR);
   if(j%3==0)ring(g*rx(1.571),.032-.002*j,.005,hex(0xde963c),GOLD,17);
  }
 }
 if(role==1)for(int i:{-1,1}){
  T ear=S*at({i*.106,.012,-.012})*ry(i*1.571);
  ball(ear,{.048,.06,.024},hex(0x262735),METAL);
  ring(ear*at({0,0,.017}),.036,.008,hex(0xffb82e),GOLD);
 }
}
