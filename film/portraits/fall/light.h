#include "film.h"
F hashP(V p,F zoom){
 return noise((p.x+.36f*p.y)*zoom,(p.z+.502f*p.y)*zoom);
}
V basecol(V p,int m,F g){
 F n=hashP(p,7.8),u=hashP(p,62),v=hashP(p,199),h=hashP(p,2);
 F gain=.62f+.33f*h+.26f*n+.18f*u+.093f*v;
 switch(m){
 case 4:case 5:case 8:case 12:case 18:case 19:{
  F a=noise(p.x*5+p.y*2,p.z*144+u*2.24),b=noise(p.y*118+p.x*34,p.z*17);
  F patina=sm(.56,.79,.48f*h+.31f*n+.21f*u);
  V c=m==5?V(125,126,124):m==4?V(79,84,89):m==12?V(47,56,62):V(165,108,61);
  V col=mix(c,V(103,64,41),patina*.81f);
  return col*(gain*(.68f+.18f*a+.29f*b+.108f*v))+(V(63,62,60)*sm(.78,.95,a));
 }
 case 6:return V(36.f,37.f,42.f)*(gain*(.77+.24*v+.141*sin(186*p.x+13*p.z)*cos(173*p.z)));
 case 7:return V(48,25,18)*gain;
 case 9:return V(77,44,30)*gain*(.8+.39*u);
 case 10:return V(29,14,13);
 case 11:return V(177,93,73);
 case 13:return V(76,78,83);
 case 14:return V(57,38,33)*gain*(.75+.45*u);
 case 15:return V(46,51,54)*gain*(.64+.59*v);
 case 16:return V(185,159,146);
 case 17:return V(32,7,4);
 }
 return V(63,42,33);
}
V sample(const vector<Byte>&tex,F ux,F vy){
 F x=clamp(ux*2048-.5f,0.f,2046.999f),y=clamp(vy*2048-.5f,0.f,2046.999f);
 int i=int(x)+2048*int(y);
 auto at=[&](int j){const Byte*p=tex.data()+3*(i+j);return V(p[0],p[1],p[2]);};
 return mix(mix(at(0),at(1),frac(x)),mix(at(2048),at(2049),frac(x)),frac(y));
}
V lightning=V(116,194,254);
V sky(V d){
 F x=d.x*3.416/(.29+abs(d.z+.17)),y=(d.y-.31)*3.25/(.29+abs(d.z+.17));
 F n=fb(x+.111f*tt,y+tt*.094f);
 F l=fb(x*1.349f-.216*tt+n*3.41f,y*1.46f+tt*.062+n*1.87f);
 F q=(.62*n+.55*l);
 V col=mix(V(8,18,29),V(112,163,170),sm(.325,.834,q));
 F rim=power(dot(d,unit(V(.352,1,.312))),8.f);
 col=col*(.57f+.58f*rim+.891f*flash)+V(47,91,104)*(bell((d.z-.022f)*7.24)*.8f+flash*.211f);
 if(d.z<.23f){
  F theta=atan2f(d.x,d.y);
  for(int j=0;j<3;j++){
   F a=theta*11+j*17.535;
   F p=.17f*noise(a*.54,5)*noise(a*1.42,8)+.032f*noise(a*3,1)+.014f*noise(a*15,8)-j*.044f;
   F fog=sm(.083f,-.051f,d.z);
   col=mix(col,V(13,26,36)*(1.f+.51f*(2-j)+flash*.861f)+V(18,39,52)*fog,sm(p+.003,p-.006,d.z));
  }
 }
 return col;
}
F aoTerm(Buffer &buf,int x,int y,F z){
 if(z>100||x<18||x>buf.w-20||y<18||y>=buf.h-20)return 1;
 F sum=0;
 int w=buf.w;
 const Hit* v=buf.hits.data()+y*w+x;
 for(int k:{3,8,17}){
  for(int off:{k,-k,k*w,-k*w,k*w-k,-k*w+k,k*w+k,-k*w-k}){
   F d=(z-v[off].z)*lens/(k*z);
   sum+=sm(.41f,2.51f,d)*sm(11,3,d);
  }
 }
 return max(.42f,1-sum*.049f);
}
V hairLight(Hit q,V p,V v,F occ){
 int i=-2-q.id,j=q.b;
 auto &s=strands[j];
 V tangent=unit(strandP[i]-strandP[i-1]);
 F strand=s.tone,edge=sqrtf(max(.01f,1-q.c*q.c));
 F l=visibility(p,.035f);
 F tip=F(i-s.first)/(s.last-s.first);
 F r=max(.025f,1-.53f*bell(tip*8));
 V col=mix(V(48,21,14),V(127,65,34),strand*strand);
 bool fur=s.type==13||s.type==14||s.type==20;
 if(fur)col=mix(V(18,19,22),V(70,59,54),strand*strand);
 else if(s.type==2||s.type==17||s.type==6)col=col*1.195;
 F k=sqrtf(pos(1-sq(dot(keydir,tangent)))),facing=pos(-dot(tangent,v)*.5f+.5f);
 V soft=V(.303,.302,.356)+V(.875,.813,.725)*(l*r*(.367+.65*k));
 F shine=bell((dot(tangent,unit(v+keydir))+.056f)*7.f)*l;
 F lightRim=bell((dot(tangent,unit(v+rimdir))-.096f)*8.f);
 F back=sm(-.18f,.96f,p.y*.574f+abs(p.x)*.345f);
 F sparks=pos(.38f+strand*.84f);
 V result=col*soft*(.613+.383*edge)*r+V(35,31,26)*(shine*sparks);
 result+=V(65,104,130)*((.09f+back*.99f)*(lightRim+.38f+flash)*sparks*(fur?.67f:.82f));
 return result*(occ*(.86+.14*facing));
}
V shadeHit(Buffer &b,int x,int y,V viewpos,V d){
 auto q=b.hits[y*b.w+x];
 if(q.id==-1)return sky(d);
 F ao=aoTerm(b,x,y,q.z);
 if(q.id<-1){
  V p=strandP[-2-q.id];
  return hairLight(q,p,-d,ao);
 }
 auto [ia,ib,ic,m]=tri[q.id];auto& a=verts[ia];auto& u=verts[ib];auto& c=verts[ic];
 F j=q.b,k=q.c,f=1-j-k;
 V p=world[ia]*f+world[ib]*j+world[ic]*k;
 V n=unit(normals[ia]*f+normals[ib]*j+normals[ic]*k);
 V v=unit(viewpos-p);
 if(dot(n,v)<0)n=-n;
 V rest=a.p*f+u.p*j+c.p*k;
 F shadow=visibility(p,.016f);
 F rough=.459f,metal=.01f;
 F nd=hashP(rest,71.417),grain=hashP(rest,317.8);
 V al;
 if(m==1){
  F tx=a.u*f+u.u*j+c.u*k,ty=a.v*f+u.v*j+c.v*k;
  V pigment=a.c*f+u.c*j+c.c*k;
  V base=sample(tex,tx,ty);
  al=base*V(sqrtf(pigment.x),sqrtf(pigment.y),sqrtf(pigment.z))*V(1.05f,1.0f,1.027f);
  F freckle=hashP(rest,33.67);
  al=al*(.835f+.058f*nd+.137f*hashP(rest,19.7)+.081*grain);
  al=al*(1-.172*sm(.744,.96,freckle));
  V nt=sample(bump,tx,ty)/127.5f-V(1);
  F du=u.u-a.u,dv=u.v-a.v,eu=c.u-a.u,ev=c.v-a.v;
  F hand=du*ev-eu*dv>0?1.f:-1.f;
  V tu=unit((world[ib]-world[ia])*ev-(world[ic]-world[ia])*dv)*hand;
  V tv=unit(cross(n,tu))*hand;
  n=unit(n+(tu*nt.x+tv*nt.y)*.52f);
  int gx=clamp(int(1024+rest.x*1024),1,2046),gy=clamp(int(1024+(rest.z+.16)*1024),1,2046);
  int l=gx+2048*gy;
  if(rest.y<.23)n=unit(n-pose[2].rot(V(scar[l+1]-scar[l-1],0,scar[l+2048]-scar[l-2048]))*.0068f);
  rough=.349f+.096f*nd-.078*bell((rest.x*.93)*6);
  F lips=bell((rest.z+.81)*16)*bell(rest.x*5);
  al=mix(al,V(141,71,58),.378*lips);
 }else if(m==2){
  V c0=a.c*f+u.c*j+c.c*k;
  al=V(sqrtf(c0.x),sqrtf(c0.y),sqrtf(c0.z))*276;
  rough=.115;
 }else{
  al=basecol(rest,m,nd);
  if(m==4||m==5||m==8||m==12||m==18||m==19){
   metal=.78f;rough=m==5?.245f:.314f+.11*nd;
  }else if(m==6||m==7||m==9||m==10||m==17)rough=.638f;
  else if(m==13){rough=.168;al=V(192,147,119);}
  else if(m==11)rough=.208;
 }
 if(m!=2&&m!=7&&m!=10){
  F amt=m==1?.056f:m==15?.344f:m==6?.18f:.118f;
  n=unit(n+V(nd-.52,grain-.5f,hashP(rest+V(.079f),112)-.5)*amt);
 }
 F ndv=pos(dot(n,v)),ndl=dot(keydir,n),ndb=dot(n,rimdir);
 V ref=n*(2*ndv)-v;
 F spec=power(dot(n,unit(keydir+v)),2/(rough*rough*rough+.00008f));
 F edge=power(1-ndv,3.1f),band=power(dot(n,unit(rimdir+v)),13/(rough+.021f));
 V skycol=mix(V(31,45,55),V(143,196,217),sm(-.02,.475,ref.z));
 F lamp=power(dot(n,unit(unit(V(-.29f,-1,.22f))+v)),1800);
 F fill=.24f+.092*pos(n.z)+.083f*pos(dot(n,unit(V(.61,-.45,.1))));
 if(m==1||m==2)fill+=.133;
 F key=sm(-.362f,1.18f,ndl)*(m==1?.437f+.563f*shadow:.225f+.775f*shadow);
 V rgb=al*(V(.742,.932,1.084)*fill+V(1.081,.897,.739)*key*(1-.56f*metal)+V(.163,.262,.327)*(pos(ndb)*(.56f+flash*.88f)));
 rgb+=V(1,.925,.812)*(spec*(shadow*.83f+.17f)*(.28f/(rough+.16f))*(m==1?71:metal>.3?287:117));
 rgb+=V(69,125,163)*(band*(.45f+flash)+edge*.19f)*(.41f+.691*metal);
 rgb+=skycol*(edge*(m==1?.23f:.44f)+metal*.418f)*(ao);
 rgb+=V(75,128,173)*((.06f+.996*pos(ndb)+.21f*pos(n.z))*flash*(.52f+.48*ao));
 if(m==2){rgb+=V(285,307,312)*(lamp+.47*power(dot(n,unit(unit(V(.347,-1,.313))+v)),2048));rgb+=al*.122f;}
 if(m==1)rgb+=V(13,14,16)*sm(-.02,.86,ndl)*(1-shadow);if(m==1)rgb+=V(26,14,10)*(.5f*pos(-ndl)+.67f*edge);
 if(m==13){rgb=rgb*.65f+V(41,31,27)+V(149,173,175)*(power(dot(n,unit(v+keydir)),28)+.26f*edge);ao=1;}
 if(m==19)rgb+=V(104,187,217)*(hcharge*hcharge*1.2f);
 if(m==17)rgb=rgb*.23;if(m==16)rgb=rgb*.65;
 V dv=hammer-p;F dist=dot(dv,dv);
 if(hcharge>.08&&dist<49)rgb+=V(50,144,202)*(hcharge*(.29f+.71f*pos(dot(n,unit(dv))))/(1+.24f*dist));
 return rgb*ao;
}
F waveheight(F x,F y){
 F z=.029f*noise(x*2.13f+tt,y*2.715f)+.014*noise(7.439*x,6.24*y+tt*2.12f)+.006f*noise(16*x+tt*3,18*y);
 for(int j=0;j<2;j++){
  F delay=tt-(j==0?.57f:1.734f);
  if(delay<0)continue;
  F r=hypotf(x+(j?2.913f:1.239f),y+(j?3.482f:1.832f));
  F h=r-delay*(j?7.2f:5.41f);
  z+=.086f*bell(h*.649)*sin(h*12.2f)/(1+r*.39f);
 }
 return z;
}
V floorCol(V dir,int x,int y){
 F t=(floorz-eye.z)/dir.z;V p=eye+dir*t;
 F h=waveheight(p.x,p.y);
 F dx=waveheight(p.x+.027,p.y)-h,dy=waveheight(p.x,p.y+.027)-h;
 V n=unit(V(-dx,-dy,.052)),r=dir-n*(2*dot(n,dir));
 V ambient=sky(r);
 int X=x/2+int(dx*W*1.37f),Y=y/2+int(dy*H*1.07f);
 if(fr<65&&X>=0&&Y>=0&&X<mirror.w&&Y<mirror.h&&mirror.hits[Y*mirror.w+X].id!=-1){
  ambient=shadeHit(mirror,X,Y,V(eye.x,eye.y,2*floorz-eye.z),r);
 }
 V c=mix(V(13,31,37),ambient,sat(.455f+power(1-abs(dot(dir,n)),2.36f)*.518f));
 c+=V(128,193,214)*power(dot(r,keydir),33.f);
 F hdist=hypotf(p.x-hammer.x,p.y-hammer.y);
 c+=lightning*(hcharge*expf(-hdist*.56f)*.726f);
 c=c*(.568f+.432f*visibility(p,.05f));
 if(fr<56)return mix(c,ambient,sm(26,116,t));
 return mix(c,sky(dir),sm(17,54,t));
}
vector<V> pixels;
vector<float> distZ;
void raster(){
 out.setup(W,H);
 shade.setup(W<430?768:1312,W<430?768:1312);
 shCenter=boots?V(-1,-2,-16):fr>=111&&fr<174?pose[2].off():V(-1,-.8,-2.7);
 shScale=shade.w/(boots?10.f:fr>=111&&fr<174?4.25f:12.75f);
 shX=unit(cross(keydir,V(0,0,1)));shY=cross(shX,keydir);
 mesh<1>(shade);hair<1>(shade);mesh<0>(out);hair<0>(out);
 if(fr<65){mirror.setup(W/2,H/2);mesh<2>(mirror);}
 pixels.resize(W*H);distZ.resize(W*H);
 #pragma omp parallel for num_threads(2) schedule(dynamic,32)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){
  int i=y*W+x;
  V d=ray(x,y);
  auto q=out.hits[i];F t=(floorz-eye.z)/d.z;
  if(t>0&&t<54&&t*dot(d,lookdir)<q.z&&fr<65){pixels[i]=floorCol(d,x,y);distZ[i]=t*dot(d,lookdir);}
  else {pixels[i]=shadeHit(out,x,y,eye,d);distZ[i]=q.z;}
 }
}
