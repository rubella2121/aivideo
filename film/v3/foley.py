import sys,concurrent.futures,json,subprocess,urllib.parse
def query(q):
 try:
  u='https://commons.wikimedia.org/w/api.php?action=query&format=json&list=search&srsearch=filetype:audio%20'+urllib.parse.quote(q)+'&srnamespace=6&srlimit=20'
  a=json.loads(subprocess.check_output(['curl','-sSL','--max-time','20',u]))['query']['search']
  print(q,[b['title'][5:] for b in a if not b['title'].lower().startswith(('file:en-','file:fr-','file:de-','file:es-'))][:12],flush=True)
 except Exception as e:print(q,e)
with concurrent.futures.ThreadPoolExecutor(3) as pool:list(pool.map(query,sys.argv[1:]))
