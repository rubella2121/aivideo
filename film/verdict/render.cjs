// Adapter for the MIT Open Generative AI local engine, without the desktop UI.
const fs = require("node:fs");
const path = require("node:path");
const assert = require("node:assert/strict");
const {getModelById,buildWan2gpSettings} = require('./oga/wan2gpCatalog');
const {resolveInputPath} = require('./oga/wan2gpInputs');
const local = require('./oga/wan2gpLocal');
const here=__dirname;
const edit=require('./edit.json');
const model=getModelById('wan2gp:ltx-video');
const runs=path.join(here,'jobs');
const join=(a)=>path.resolve(here,a);
function settings(s){
 const line=s.words ? ' The only visible speaker says exactly, "'+s.words+'" with restrained expression, lip motion and pauses matching the input recording.' : ' The actors do not speak. All narration is off camera.';
 const params={aspect_ratio:'9:16',video_length:s.frames,steps:8,seed:38571+Number(s.id)*133,
  prompt:s.direction+line+' One continuous cinematic shot in a grounded live action dark fantasy film. Keep the actor, facial anatomy, hair, scars and clothing consistent with the starting image. Natural shutter blur and fine grain. Realistic physical contact, wind and weight. No text, music or titles.',
  negative_prompt:'floating props, frozen poses, picture pan, lip flutter, extra hands, missing fingers, duplicate bell, text, cartoon, plastic armor, sudden cuts, logos'};
 const src=resolveInputPath(join(s.art),join('frames'));
 const opts=buildWan2gpSettings(model,params,{imageStart:src});
 opts.image_prompt_type='S';
 if(s.words){
   opts.audio_prompt_type='AS';
   opts.audio_guide=resolveInputPath(join('guide/'+s.id+'.wav'),join('guide'));
 }
 return opts;
}
async function main(){
 const [cmd='check',index]=process.argv.slice(2);
 assert.ok(['check','dry','render'].includes(cmd));
 let last=0;
 for(const shot of edit){
  assert.equal(last,shot.first);
  assert(shot.stop>shot.first && shot.frames>shot.stop-shot.first && (shot.frames-1)%8===0);
  const cfg=settings(shot);
  assert(cfg.resolution==='720x1280' && cfg.model_type==='ltx2_22B_distilled');
  if(shot.words)assert.ok(fs.statSync(cfg.audio_guide).size>44);
  last=shot.stop;
  if(cmd==='check'){
   const portable={...cfg,image_start:shot.art};
   if(shot.words)portable.audio_guide='guide/'+shot.id+'.wav';
   fs.mkdirSync(join('settings'),{recursive:true});
   fs.writeFileSync(join('settings/'+shot.id+'.json'),JSON.stringify(portable,null,2));
  }
 }
 assert.equal(last,2262);
 console.log(edit.length+' Open Generative AI jobs validated locally. No inference was run by this check.');
 if(cmd==='check')return;
 const install=local.resolveInstall({dir:process.env.WAN2GP_DIR,python:process.env.WAN2GP_PYTHON});
 const check=local.checkInstall(install);
 if(!check.ok)throw Error(check.error);
 const selected=index?edit.filter(s=>+s.id===+index):edit;
 assert(selected.length,'Shot number out of range');
 for(const s of selected){
   const target=join('renders/'+s.id+'.mp4');
   if(cmd==='render'&&fs.existsSync(target)){console.log('Keeping',target);continue;}
   const opts={install,settings:settings(s),runDir:path.join(runs,s.id),onProgress:e=>{if(e.message)console.log(e.message)}};
   console.log(cmd,s.id,s.name);
   if(cmd==='dry'){
    const result=await local.dryRun(opts);if(!result.ok)throw Error(result.message);
    console.log(result.message);
   }else{
    const result=await local.runGeneration(opts).done;
    if(!result.endsWith('.mp4'))throw Error('Please review '+result+' and export an MP4.');
    fs.mkdirSync(join('renders'),{recursive:true});fs.copyFileSync(result,target);
   }
 }
}
main().catch(e=>{console.error(e.message);process.exitCode=1});
