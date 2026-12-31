from gradio_video import *
def gen(i,sec,steps,method):
 h='https://'+('linoyts-wan2-2-i2v-rcm' if method=='rcm' else 'zerogpu-aoti-wan2-2-fp8da-aoti-faster')+'.hf.space/gradio_api'
 base=next(l.strip().split('\t') for l in open('shots.tsv') if int(l.split('\t')[0])==i)
 f=d/'motion'/f'{i:02d}.mp4'
 if f.exists():return True
 data=upload(h,[inputs/'frames'/f'{int(base[1]):02d}.jpg'])
 return submit(h,'generate_video',data+[base[3]+' Cinematic handheld live action, physical realism.',steps,'still frame, drawing, cartoon, artificial motion, text, warped hands, glowing eyes',sec,1.,1.,4030+i,False],f)
if __name__=='__main__':
 for n in sys.argv[4:]:
  if not gen(int(n),float(sys.argv[1]),int(sys.argv[2]),sys.argv[3]):break
