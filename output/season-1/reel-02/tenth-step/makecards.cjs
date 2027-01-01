const path=require('path'),fs=require('fs')
const {bundle}=require('@remotion/bundler')
const {renderFrames,selectComposition}=require('@remotion/renderer')
;(async()=>{
 const url=await bundle({entryPoint:path.resolve('Cards.tsx'),rootDir:process.cwd(),enableCaching:false,publicDir:null,onProgress:()=>{}})
 const opts={serveUrl:url,browserExecutable:'/usr/bin/chromium',chromiumOptions:{gl:'swangle',disableWebSecurity:false},logLevel:'error'}
 const composition=await selectComposition({...opts,id:'Seals'})
 const names=await renderFrames({...opts,composition,outputDir:path.resolve('cards'),imageFormat:'png',concurrency:1,frameRange:[0,171],onFrameUpdate:()=>{},onStart:()=>{}})
 console.log('complete',fs.readdirSync('cards').length)
})().catch(e=>{console.error(e);process.exit(1)})
