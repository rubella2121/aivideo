#include "head.h"
int main(int argc,char**argv){
 int w=360,h=480;init(w,h);vector<unsigned char>b(w*h*3);
 for(int i:{0,1,2,3,4}){
  for(float a:{0.f,.79f,1.58f}){
   t=4.7;rt=a>0&&a<1?10.3:1;setup(2);wet=false;cam.look({0,.018,.63},{0,0,0},43);fog=.0;
   lamp({.31,.11,.57},{1.03,.79,.71},.79);head(ry(a)*rx(.088),i,0,.18,-.39,true);
   draw(b.data());fwrite(b.data(),1,b.size(),stdout);
  }
 }
}
