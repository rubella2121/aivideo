#include "storm.h"
void shot(float x){
 t=x;rt=t<35.9583?t:t-10;
 if(t<2.75)ridge();
 else if(t<16.9166)foundry(false);else if(t<35.9583)trial();else if(t<45.9583)oath();else if(rt<47.625)decree();else if(rt<61.4166)choice();else battle();
}
int main(int argc,char**argv){
 int w=atoi(argv[1]),h=w*16/9;init(w,h);
 vector<unsigned char>b(w*h*3);
 int a=atoi(argv[2]),z=atoi(argv[3]);double start=clock();
 auto emit=[&](float x){
  shot(x);draw(b.data());fwrite(b.data(),1,b.size(),stdout);
 };
 if(a<0){for(int i=3;i<argc;i++)emit(atof(argv[i]));}
 else for(int j=a;j<z;j++){emit(j/24.f);if((j-a)%48==0)cerr<<j<<" "<<(clock()-start)*1./CLOCKS_PER_SEC<<endl;}
}
