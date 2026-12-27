import numpy as np,subprocess
from PIL import Image,ImageDraw
from design import *
X1,T,B=348,56,177;N=1240
CUTS=[float(v) for v in '0 3.9333 7.9 13.8333 15.8 17.7667 19.7333 25.7 29.7 33.5667 37.4333'.split()]
def art(p):
    im=Image.new('RGBA',(W*S,H*S),(18,18,18,0));d=ImageDraw.Draw(im)
    d.rectangle([0,T*S,X1*S-1,B*S-1],fill=K)
    if p>.01:d.rectangle([0,(B-4)*S,X1*p*S-1,B*S-1],fill=Y)
    d.text((55*S,95*S),'선착순 마감',font=F('sans.ttf',24,700),fill=Y,anchor='ls')
    b=F('nsk.ttf',58,700);run(d,53,152,[('단 ',b,Wh,0),('10',b,Y,0),('명만',b,Wh,2)])
    return im.resize((W,H),Image.LANCZOS)
cache={}
def frame(i):
    u=(i/30-max(c for c in CUTS if i/30>=c-1e-3))/.7
    p=1 if i<20 else round(1-(1-min(max(u,0),1))**3,4)   # opening frame stays complete (cover)
    if p not in cache: cache[p]=art(p)
    if i<N: return cache[p].tobytes()
    o=Image.new('RGBA',(W,H),(18,18,18,0));o.paste(cache[1],(-int(X1*((i-N+1)/5.5)**1.7),0));return o.tobytes()
p=subprocess.Popen(['ffmpeg','-v','error','-y','-i','in.mp4','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r','30','-i','-','-filter_complex','[0:v][1:v]overlay=0:0:eof_action=pass:format=yuv420,format=yuv420p[v]','-map','[v]','-c:v','libx264','-preset','fast','-crf','15','-colorspace','smpte170m','-color_trc','bt709','-color_primaries','bt709','-color_range','tv','-movflags','+faststart','v27.mp4'],stdin=subprocess.PIPE)
for i in range(N+5): p.stdin.write(frame(i))
p.stdin.close();print(p.wait())
