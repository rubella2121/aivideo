from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit,unquote
import shutil,json,mimetypes,sys
root=Path(__file__).resolve().parent
out=root.parent.parent/'output'/'models'
names=['Thor','Soldier','Mara','Mechanic','First-Judge']
allowed=[k+ext for k in names for ext in ['.blend','.png']]+['The-Last-Verdict-Cast.blend','The-Last-Verdict-Models.zip','Cast.jpg']
class R(BaseHTTPRequestHandler):
 def do_HEAD(self):
  self.do_GET(True)
 def do_GET(self,head=False):
  n=unquote(urlsplit(self.path).path).strip('/')
  data=None
  if not n:f=root/'review.html'
  elif n=='progress':
   data={}
   for k in names:
    f=out/(k+'.png'); data[k]=str(f.stat().st_mtime_ns) if f.exists() else 'proof'
   data['studio']=(out/allowed[-3]).is_file()
   data['zip']=(out/allowed[-2]).is_file()
   data=json.dumps(data).encode()
  elif n in allowed:
   f=out/n
   if not f.exists() and n=='Thor.png':f=root/'work'/'s0-den.png'
   if not f.is_file():self.send_error(404);return
  else:self.send_error(404);return
  self.send_response(200)
  self.send_header('Content-Type','application/json' if data else mimetypes.guess_type(f.name)[0] or 'application/octet-stream')
  self.send_header('Content-Length',len(data) if data else f.stat().st_size)
  if n.endswith(('.blend','.zip')):self.send_header('Content-Disposition','attachment; filename="'+n+'"')
  self.send_header('Cache-Control','private, no-store')
  self.end_headers()
  if head:return
  if data:self.wfile.write(data)
  else:
   with open(f,'rb') as src:shutil.copyfileobj(src,self.wfile)
ThreadingHTTPServer(('0.0.0.0',3000),R).serve_forever()
