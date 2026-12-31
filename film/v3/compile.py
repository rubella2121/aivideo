import re
s=open('src/stage-final.cpp').read()
s=s.replace('struct Stage{','#include "face.h"\nstruct Stage{').replace(' V vert(float x', '#include "jaw.h"\n V vert(float x')
s=s.replace('float z=1740-1020*d;', '#include "acting.h"\n#include "motion.h"\n  float z=1740-1020*d;').replace('r=heat*151','r=heat*151')
s=s.replace('a.render();','a.Mth.setup(id);a.actual=v[11];a.ap=v[12];a.width=v[13];a.teeth=v[14];a.tongue=v[15];a.render();')
s=re.sub(r'(?<!auto )\b(?:eye|lips)\([^;]+;','',s)
s=s.replace('int i=int(u),j=int(v);','''float light=INTER(light),col[3]={INTER(b),INTER(g),INTER(r)};
   if(Mth.w>0&&oral(u,v,light,col)){
    auto dst=frame+3*(x+y*W);
    for(int k=0;k<3;k++)dst[k]=min(255,max(0,int(col[k]*light)));
    continue;
   }
   int i=int(u),j=int(v);''').replace('float light=INTER(light),col[3]={INTER(b),INTER(g),INTER(r)};\n   for(int z=0;','for(int z=0;')
s=s.replace('float k=sm(-h,h,e);','float k=sm(-h*1.55f,h*1.55f,e);').replace('close*h*(1.24f-2.2f*k)','min(close,1.f)*h*(1.13f-1.98f*k)')
s=s.replace('const int ns=190,nt=302;','const int ns=179,nt=306;')
open('v3/stage.cpp','w').write(s)
