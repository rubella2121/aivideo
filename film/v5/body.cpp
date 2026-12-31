#include "actor.h"
int main(){
 init(324,576);vector<unsigned char>b(film.w*film.h*3);
 for(int j=0;j<5;j++){
  setup(2);t=15;rt=9.9;Pose p;p.role=j;p.speech=true;p.item=j==0?1:j==1?3:j==4?2:0;
  p.root=ry(.5);p.gaze={.078,-.29,0};p.turn={-.064,.11,.02};
  p.hand[1]={.256,1.314,.55};p.hand[0]={-.415,.997,.159};p.wrist[1].x=-1.21;
  p.walkfoot[0].z=.24;p.walkfoot[1].z=-.193;
  lamp({.46,2,1.33},{1.22,.89,.65},1.62);cam.look({.14,1.12,2.65},{0,1,0},49);p.build();
  draw(b.data());fwrite(b.data(),1,b.size(),stdout);
 }
}
