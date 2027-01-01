import React from 'react'
import {AbsoluteFill,Composition,registerRoot,useCurrentFrame,useVideoConfig,interpolate,Easing} from 'remotion'
const gold='#f2cc8b', ivory='#fff9e9'
function Medal({i,opening}:{i:number,opening:boolean}){
 const size=opening?21:23; const len=opening?220:165
 return <svg width="900" height="64" viewBox="-450 -32 900 64" style={{overflow:'visible',filter:'drop-shadow(0 1px 4px black)'}}>
 <defs><linearGradient id="metal"><stop offset="0%" stopColor="#B08245"/><stop offset="49%" stopColor="#fff1cb"/><stop offset="100%" stopColor="#b98245"/></linearGradient></defs>
 {[-1,1].map(s=><g key={s} transform={'scale('+s+' 1)'}><path d={'M 31 0 H '+(31+len*i)} stroke="url(#metal)" strokeWidth="1.7"/><path d="M28 0 L36 -3 L44 0 L36 3 Z" fill={gold}/></g>)}
 <g transform={'rotate('+(-18*(1-i))+')'}>{Array.from({length:8},(_,n)=><path key={n} transform={'rotate('+n*45+')'} d={'M0 0 L-4 -6 L0 -'+(n%2?size*.62:size)+' L4 -6Z'} fill="url(#metal)"/>)}<circle r="5" fill={ivory}/></g></svg>
}
function Art(){
 const frame=useCurrentFrame(),{fps}=useVideoConfig()
 const start=frame<60?0:frame<108?60:108,end=frame<60?60:frame<108?108:172
 const t=(frame-start)/fps,d=(end-start)/fps,top=start===0
 const fade=interpolate(t,[0,.16,d-.20,d-1/fps],[0,1,1,0],{extrapolateRight:'clamp',extrapolateLeft:'clamp'})
 const s=interpolate(t,[0,.48],[0,1],{easing:Easing.out(Easing.cubic),extrapolateRight:'clamp'})
 const line=top?'FIGHT 01   /   FIRST TO SIX':start===60?'GOD OF THUNDER':'HUMANITY’S CHAMPION'
 const name=top?'GODS   0 – 0   HUMANITY':start===60?'THOR':'NIKOLA TESLA'
 return <AbsoluteFill style={{opacity:fade,display:'flex',alignItems:'center',justifyContent:'center',color:ivory,background:'radial-gradient(ellipse at center, rgba(2,6,9,.72) 0%,rgba(2,6,9,.35) 36%, rgba(1,4,8,0) 71%)'}}>
  <div style={{display:'flex',flexDirection:'column',alignItems:'center',justifyContent:'center',transform:'translateY('+(9*(1-s))+'px)',textShadow:'0 2px 5px #080808,0 0 18px #020406'}}>
   {!top&&<Medal i={s} opening={false}/>}
   <div style={{fontFamily:'Noto Serif',whiteSpace:'pre',fontSize:top?43:start===60?104:78,letterSpacing:(top?3.5:start===60?16:7)+2.5*t/d,lineHeight:1.17}}>{name}</div>
   {top&&<Medal i={s} opening={true}/>}
   <div style={{fontFamily:'Open Sans',fontWeight:700,fontSize:top?28:31,letterSpacing:top?5:6,marginTop:top?-5:12,whiteSpace:'pre',color:gold}}>{line}</div>
  </div>
 </AbsoluteFill>
}
const App=()=> <Composition id="Seals" component={Art} width={1080} height={320} durationInFrames={172} fps={24}/>
registerRoot(App)
