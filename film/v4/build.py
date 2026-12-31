from pathlib import Path
s=Path('v3/motion.h').read_text()
s=s[:s.index(' case 17:{')]+''' case 17:{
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
''' +s[s.index(' case 18:{'):]
Path('v4/motion.h').write_text(s)
Path('v4/stage.cpp').write_text(Path('v3/stage.cpp').read_text())
Path('v4/points.cpp').write_text(Path('v3/points.cpp').read_text())
