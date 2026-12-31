 Mouth Mth;
 float actual,ap,width,teeth,tongue;
 // The lip boundary follows the neutral arch, jaw angle, labial compression and roundness.
 // Project the outer lip onto the face mesh. The open space samples teeth, tongue and palate.
 inline bool oral(float &u,float &v,float &shade,float *col){
  float x=u*(941.f/N)-Mth.x, y=v*(1672.f/M)-Mth.y;
  float hw=Mth.w;
  if(fabsf(x)>1.86f*hw||fabsf(y)>1.85f*hw)return false;
  float broad=G((y-x*Mth.tilt)/(hw*.83f))*sm(1.84f,.76f,fabsf(x)/hw);
  float xx=x*(1+(1/width-1)*broad);
  float l=xx/hw;
  float line=Mth.tilt*xx+Mth.arch*sq(l);
  float d=y-line;
  float k=max(.0f,1-l*l),profile=k*(1.44f-.44f*k);
  float depth=ap*hw*.565f;
  float h=depth*profile;
  float t=-h*.19f,b=h*.81f;
  // Neutral closed lips meet exactly, including on the two exhaustion poses.
  float old=Mth.orig*profile,upper=-.39f*old,lower=.61f*old;
  if(d>=t-.8f*k&&d<=b+1.15f*k && k>0){
   float topDist=(d-t)/hw,lowDist=(b-d)/hw;
   float aa=max(.0f,topDist);
   float ao=sm(-.014f,.042f,min(aa,lowDist))*sm(1,.84f,abs(l));
   float light=ao*(.48f+.52f*k);
   float T=sm(.78f,.32f,abs(l));
   float molar=abs(remainderf(l+.023f,.238f));
   float bite=(.047f+.095f*teeth)*(.52f+.48f*T);
   float cut=bite-.018f*sm(.088f,.121f,molar);
   float tooth=sm(.73f,.52f,abs(l))*sm(cut+.01f,cut-.011f,aa)*sm(.0f,.065f,aa)*sm(-.005f,.05f,lowDist);
   tooth*=1-.18f*sm(.101f,.12f,molar);
   float lang=sm(.74f,.30f,abs(l))*sm(.19f+tongue*.097f,.02f,lowDist+.11f*l*l)*sm(.033f,.18f,aa);
   float heat=id==5?.60f:1.f;
   col[0]=6+light*(11+lang*27+tooth*134)*heat;
   col[1]=5+light*(10+lang*23+tooth*151)*heat;
   col[2]=10+light*(16+lang*61+tooth*162);
   if(id==5){col[0]*=.35;col[1]*=.59;col[2]*=.77;}
   return true;
  }
  float y2=d<0?(upper-t)*sm(hw*.57f,0,t-d):(lower-b)*sm(hw*1.19f,0,d-b);
  u+=(xx-x)*N/941.f;v+=y2*M/1672.f;
  shade*=1-.14f*sm(.042f,0.f,(d<0?t-d:d-b)/hw)*profile;
  return false;
 }
