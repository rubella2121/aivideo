// Follow through, anticipation and weight transfer. Each coordinate belongs to the corresponding camera-space surface.
{
 float A=actual;
 auto sweep=[&](float t0,float t1){return sm(t0,t1,A);};
 auto kick=[&](float t0,float dt){return pulse(A,t0,dt);};
 auto hinge=[&](float xx,float yy,float theta,float influence){
  float a=theta*influence;
  dx+=(x-xx)*(cos(a)-1)-(y-yy)*sin(a);dy+=(x-xx)*sin(a)+(y-yy)*(cos(a)-1);
 };
 switch(id){
 case 13:{
  float land=powf(p,2),torso=lobe(644,652,545,643),arm=lobe(326,1014,276,383);
  dy+=(-205+376*land)*torso;
  dx+=(-103+130*p)*torso;
  hinge(518,792,-.50f*(1-land),arm);dy+=79*p*lobe(373,1287,540,161);
  float kick=sin(p*6.5f);dy+=kick*104*lobe(148,652,175,233);
  cloth(36*lobe(486,348,257,142));break;}
 case 14:dy+=87*(sm(0,.22,p)-1)*lobe(463,702,806,363)+29*G((p-.44f)*5)*lobe(528,966,404,286);water(1238,1.23f);break;
 case 6:{
  float h=sm(32,106,abs(x-470))*sm(501,867,y);
  dy-=68*h*sm(.12,.85,p)*sm(1230,991,y);
  // Chambers open, receding into the hall.
  for(int j=0;j<5;j++){
   float q=sm(.008f+.14f*j,.35f+.14f*j,p),z=1.f/(j+1);
   for(int a:{-1,1}){
    float xx=470+a*389*z,yy=695-167*(1-z);
    dx+=(a*59*q-26*a)*z*lobe(xx,yy,120*z,201*z);
    dy-=53*q*z*lobe(xx,yy,120*z,201*z);
    r+=q*25*lobe(xx,yy,102*z,82*z);
   }
  }
  break;}
 case 5:{
  float arm=lobe(217,1197,343,332);
  float press=sm(24.11,25.36,A);
  hinge(0,955,.24f*(press-1),arm);dy-=139*(1-press)*arm;dx-=62*(1-press)*arm;
  r+=154*kick(25.38,.29)*lobe(454,1327,355,145);
  g+=91*kick(25.38,.29)*lobe(454,1327,355,145);break;}
 case 7:{
  float rise=sm(41.47,43.72,A);
  dy+=69*rise*sm(1140,857,y);float f=lobe(480,1280,146,193);
  dy+=f*(22*sin(4*A)+40*(.5f-p));dx+=f*21*sin(2.82f*A);
  float pivot=lobe(389,468,179,218);
  dy+=pivot*110*(.5f-p);dx+=pivot*64*sin(A*1.7);
  cloth(13*lobe(334,1214,111,130));break;}
 case 12:{
  float f=lobe(624,1270,113,276);
  dy+=f*138*(1-sm(35.74,36.72,A));dx+=f*(57-64*sm(35.87,36.69,A));
  float m=sm(333,689,y)*sm(1097,833,y);
  dx+=m*(-97+128*p);dy+=m*(112*p-64);
  liquid(632,1280,.54,36.58,1,24);
  break;}
 case 15:{
  float cut=sm(12.27,12.62,A);
  float f=sm(1050,681,y)*sm(794,529,x);
  dx-=f*117*(1-cut);dy-=f*131*(1-cut);
  hinge(415,812,.55f*(1-cut),f*sm(755,508,y));hinge(416,817,-.31*(1-cut),sm(1140,917,y)*sm(675,390,x)*sm(737,911,y));
  dy+=162*sm(12.62,13.07,A)*sm(662,820,x)*lobe(835,897,238,299);
  dx+=82*sm(12.62,12.9,A)*sm(638,812,x)*lobe(835,897,238,299);
  break;}
 case 17:{
  auto head=[&](float xx,float yy,float w,float h,float amt,float start){
   float k=sm(start,start+.394f,p);
   float u=x-xx,v=y-yy;float phi=-amt*k;
   float r=sqrt(sq(u/w)+sq(v/h));
   if(r>1.63f)return;
   float m=sm(1.56f,.65f,r);
   float a=phi*m;float dz=sin(k*.26f)*w*.36f*m;
   float b=v+.73f*h;
   dx+=u*(cos(a)-1)-b*sin(a)+dz*.23f;
   dy+=u*sin(a)+b*(cos(a)-1)-m*k*h*.13;
   d+=.12*m;
   r=m*float(sm(start,start+.13,p))*(.39+.61*k);
   heat+=.69*r;lum+=.063*r;
  };
  head(75,517,94,137,.15,0);
  head(297,563,92,129,.17,.035);
  head(634,641,86,103,.22,.10);
  head(519,724,98,95,.215,.12);
  head(671,862,97,110,.22,.17);
  head(864,793,99,115,.17,.17);
  head(121,808,203,226,.14,.22);
  head(832,1137,110,139,.245,.32);
  head(526,1094,176,197,.30,.406);
  break;}
 case 18:{
  float f=sm(1253,972,y);
  dy-=f*164*(1-sm(.06,.55,p));
  dx+=f*122*(sm(.03,.74,p)-.58f);
  hinge(524,661,.33*(p-.52f),f);
  break;}
 case 20:{
  float z=sm(.0,.58,p);
  hinge(445,805,.39f*(z-1),lobe(465,774,576,545));
  float grip=lobe(562,807,92,94);
  dx+=grip*57*(.5f-z);dy-=75*z*lobe(495,956,213,162);
  break;}
 case 21:{
  float arm=lobe(219,956,147,244);hinge(317,712,.46*sm(.0,.91,p),arm);dy-=57*sm(0,1,p)*lobe(242,1025,203,317);
  dy+=34*cos(p*4.2f)*lobe(485,701,265,237);
  dx+=45*sm(1145,1298,y)*lobe(539,1232,115,190)*sin(p*4.6f);
  break;}
 case 9:{
  float z=sm(.07f,1,p),f=lobe(490,405,370,486);
  dx+=f*(61-99*z);dy+=f*(-47+125*z);
  hinge(305,438,.39f*(z-.81f),sm(541,227,y)*lobe(421,216,458,541));
  float foot=lobe(553,1151,175,243);dy+=foot*(-62+88*sm(.06,.64,p));dx-=33*(1-z)*foot;
  hinge(618,563,-.45f*z,lobe(829,711,203,229));
  break;}
 case 22:{
  float shift=sm(.02,.64,p);
  dy+=(shift-.55)*344*lobe(370,1034,553,495);dx+=147*(.5f-shift)*lobe(400,948,523,522);
  break;}
 case 23:hinge(370,539,.20f*(sm(.01,.71,p)-1),sm(279,584,y)*sm(128,417,x)*sm(1530,1100,y));break;
 case 10:{
  float recoil=sm(70.49,70.85,A)*(1-sm(70.9,72.95,A));
  dx-=28*recoil*sm(583,381,x);
  dy+=20*recoil*sm(641,377,x);
  break;}
 }
}
