import json, base64, subprocess as sp, pathlib as pl,sys,time
d=pl.Path('build')
def request(url, obj=None):
 return sp.check_output(['curl','-sS','-L','--max-time','280','-H','Content-Type: application/json']+(['--data-binary','@-'] if obj is not None else [])+[url],input=json.dumps(obj).encode() if obj else None)
host='https://prithivmlmods-wan2-2-fast.hf.space/gradio_api/call/generate_video'
def make(i):
 line=next(l for l in open("shots.tsv") if l.startswith(f'{i}\t'))
 _,base,sec,move=line.strip().split('\t')
 source=d/'episode/frames'/('%02d.jpg'%int(base))
 output=d/'motion'/('%02d.mp4'%i)
 if output.exists():return
 print(time.ctime(),i,flush=True)
 desc=move+' High-end historical fantasy movie, fluid live action, realistic motion and weight, worn physical detail and cinematic lighting. Single continuous take.'
 payload={'data':['data:image/jpeg;base64,'+base64.b64encode(source.read_bytes()).decode(),desc,4,'drawing, illustration, CGI, static, plastic, cartoon, morphing, duplicate prop, extra limbs, text, words, logo',float(sec),1,1,7743 if i==11 else 27892+71*i,False]}
 resp=request(host,payload)
 if not b'event_id' in resp:print(resp[:300]);return False
 code=json.loads(resp)['event_id'];(d/f'event-{i}').write_text(code)
 raw=request(host+'/'+code)
 if not b'data:video/mp4' in raw:print(raw[-480:]);return False
 b=raw.split(b'data:video/mp4;base64,')[-1].split(b'"')[0]
 output.write_bytes(base64.b64decode(b))
 print('saved',output,output.stat().st_size,flush=True)
 return True
if __name__=='__main__':
 for s in sys.argv[1:]:
  if make(int(s)) is False:break
