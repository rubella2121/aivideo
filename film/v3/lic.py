import sys,json,subprocess,urllib.parse,re,concurrent.futures
def lic(name):
 try:
  u='https://commons.wikimedia.org/w/api.php?action=query&format=json&prop=imageinfo&iiprop=url%7Cextmetadata&titles=File:'+urllib.parse.quote(name.replace(' ','_'))
  a=next(iter(json.loads(subprocess.check_output(['curl','-sSL','--max-time','20',u]))['query']['pages'].values()))['imageinfo'][0]
  m=a['extmetadata']
  attr=[re.sub(r'<[^>]+>', '', m.get(k,{}).get('value',''))[:160] for k in ['LicenseShortName','Artist','ImageDescription']]
  print(name,attr,flush=True)
  if attr[0] in ['CC0','CC BY 4.0','CC BY 3.0','Public domain','CC BY 2.0','CC BY 2.5']:
   dest='v3/'+name.replace(' ','_')
   open(dest+'.json','w').write(json.dumps(a))
   subprocess.run(['curl','-sSL','--max-time','40','-o',dest,a['url']])
 except Exception as e:print(name,e)
with concurrent.futures.ThreadPoolExecutor(3) as pool:list(pool.map(lic,sys.argv[1:]))
