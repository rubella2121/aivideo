#include "play.h"
void shot(float x){
 t=x;rt=t<35.9583?t:t-10;
 foundry(false);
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
