 // Project a textured skull and neck, with separate jaw hinge, orbital motion and shoulder lift.
 if(Mth.w>0||id==4||id==24){
  float u0=actual;
  auto move=[&](float at,float duration){return sm(at,at+duration,u0);};
  auto nod=[&](float at,float duration){return pulse(u0,at,duration);};
  float X,Y,R,H0,ax=0,ay=0,roll0=0,bob=0;
  float faceTime=u0,br=0;
  if(id==11){
   X=534;Y=430;R=281;H0=368;
   ax=-.174+.27*move(7.32,.94)-.15*move(9.65,.8)+.079*move(10.4,.7);
   ay=.179-.292*move(7.26,.52)+.149*move(8.36,.53)-.102*move(9.17,.63)+.27*move(12.89,1.72);
   roll0=-.09+.12*move(7.22,.92)-.086*move(9.24,1.09);
   bob=-42*nod(7.73,.50)+65*move(13,1.22);
   br=sm(7.71,7.42,u0)+nod(8.77,.068)+move(13.3,.46);
   eye(406,403,62,16,-.31,br,10*sin(3*u0));eye(638,359,57,15,-.079,br,10*sin(3*u0));
   dy-=37*nod(7.79,.37)*lobe(587,1013,368,293);
  }else if(id==4){
   X=480;Y=703;R=277;H0=376;
   ax=.226-.293*move(10.67,.62)+.12*move(15.12,1.28);ay=-.088+.36*move(11.24,.62)-.23*move(14.4,.61)+.12*move(15.35,.76);
   roll0=-.081+.124*move(10.76,.89);bob=45*move(11.11,.77)-34*move(14.09,.76);
   br=nod(11.43,.067)+nod(14.93,.064);
   eye(363,675,57,26,.13,br,-12+17*move(10.9,.46));eye(572,639,56,24,-.265,br,-12+17*move(10.9,.46));
   float handmove=sm(1032,1397,y);
   dx+=handmove*(103-131*move(10.43,1.24)+89*move(13.92,1.57));dy+=handmove*(-93+148*move(10.42,1.25)+126*move(14.02,1.86));
  }else if(id==5){
   X=546;Y=527;R=320;H0=369;
   ax=.142*sin(.98f*u0)-.10*nod(34.75,.53);
   ay=.235-.34*move(20.53,1.15)+.094*cos(2.35*u0)+.204*nod(34.92,.53)-.15*nod(36.72,.66);
   roll0=.073*sin(.93*u0)+.047*nod(30.87,.74);
   br=.83*nod(21,.46)+nod(23.68,.12)+nod(35.86,.13)+nod(45.79,.096);
   eye(444,446,78,21,.28,br,-10+19*sin(u0*1.54));eye(707,518,65,20,.297,br,-10+19*sin(u0*1.54));
   heat+=.76f*(.34f+ap)*lobe(476,769,195,171);
   heat+=.46*move(21.24,.55)*(lobe(444,446,53,7)+lobe(707,518,49,8));
  }else if(id==3){
   X=580;Y=257;R=175;H0=201;
   ax=-.24+.37*move(39.42,1.14)+.16*move(51.04,2.6)-.46*move(55.1,.84);
   ay=.11*sin(2.5*u0)-.15*nod(40.92,.51)+.22*move(55.2,.81);
   roll0=.073*sin(1.91*u0)-.093*move(55.29,1.4);
   br=nod(39.83,.077)+nod(52.35,.08)+nod(56.56,.082);
   eye(497,216,45,15,-.099,br,8*sin(u0*1.54));eye(649,216,43,13,.058,br,8*sin(u0*1.54));
   float reach=sm(608,1111,y)*sm(1590,1360,y)*sm(782,576,x);
   dy+=reach*(133-186*move(50.56,2.49)+19*sin(u0*3.15));
   dx+=reach*(66*cos(u0*1.62f)+45*move(51,1.72));
  }else if(id==19){
   X=555;Y=508;R=273;H0=361;ax=.08-.264*move(58.01,1.16)+.057*move(59.66,.62);
   ay=.26-.396*move(58.05,.85)+.16*nod(60.4,.36);roll0=.08-.153*move(58.12,1.32);
   br=nod(58.46,.073)+nod(60.93,.10);
   eye(566,441,67,21,-.31,br,-12+10*move(59,.36)); eye(378,523,34,16,-.52,br,-12+10*move(59,.36));
  }else if(id==1){
   X=407;Y=170;R=157;H0=199;ax=.25-.394*move(63.41,1.81)+.12*move(65.73,.87);ay=-.161+.298*move(63.99,1.63)+.06*cos(3*u0);
   roll0=.133-.19*move(63.41,1.79)+.071*move(65.26,.94);
   eye(376,128,29,10,.21,.73*nod(64.86,.09),4*sin(3*u0));eye(477,167,26,10,.63,.73*nod(64.86,.09),4*sin(3*u0));
   dy-=114*sm(983,1360,y)*move(62.95,1.88);
  }else if(id==2){
   X=529;Y=322;R=253;H0=329;ax=-.127+.289*move(66.96,1.17);
   ay=.16-.33*move(66.95,1.19)+.084*nod(68.44,.34);roll0=-.02+.078*move(67.08,1.14);
   br=nod(67.28,.06);eye(462,235,59,19,-.11,br,6*sin(3*u0));eye(672,251,46,20,.21,br,6*sin(3*u0));
   float lift=sm(673,982,y)*sm(1530,1311,y);dy-=141*move(67.59,1.36)*lift;dx+=65*lift*sin(u0*3);
  }else{
   X=511;Y=665;R=549;H0=749;ax=-.20*move(76.27,1.89);ay=-.18+.45*move(76.21,1.56);roll0=.06*move(76,2);
   eye(511,621,202,79,.068,0,-69*move(76.42,.52));
   dy-=31*move(76.29,.37)*lobe(505,483,264,139);
  }
  float ax0=(x-X)/R,ay0=(y-Y)/H0;
  float radius=sqrt(sq(ax0)+sq(ay0)),weight=sm(1.72f,.66f,radius);
  // rounded forehead, nose, cheekbones and chin on the animated cranium
  float dep=R*(sqrtf(max(0.f,1-.74f*radius*radius))*.68f+.195f+.143f*lobe(X,Y+H0*.22f,R*.18f,H0*.23f));
  float A=(x-X),B=(y-Y);
  float x1=A*cos(ax)+dep*sin(ax),z1=dep*cos(ax)-A*sin(ax);
  float y1=B*cos(ay)+z1*sin(ay),z2=z1*cos(ay)-B*sin(ay);
  float proj=1390.f/(1390.f+dep-z2);
  dx+=weight*(proj*(x1*cos(roll0)-y1*sin(roll0))-A);
  dy+=weight*(proj*(x1*sin(roll0)+y1*cos(roll0))-B+bob+4*sin(u0*2.7));
  if(Mth.w>0){
   float jaw=sm(Mth.y+Mth.w*.25f,Mth.y+Mth.w*1.01f,y)*sm(Mth.y+Mth.w*3.1f,Mth.y+Mth.w*1.76f,y)*sm(Mth.w*2.64f,Mth.w*.8f,abs(x-Mth.x));
   dy+=jaw*ap*Mth.w*.23f;
  }
  lum*=1+.33f*weight*(ax0*ax-ay0*ay);
  d+=weight*(z2-dep)*.00065f;
  dy+=12*cos(actual*3.05f)*lobe(X,Y+H0*1.72f,R*2,H0*.79f);
 }
