import cv2,numpy as np,subprocess,math
from PIL import Image,ImageDraw,ImageFont
D='font/package/dist/public/static/'
S=4;W,H=520,300   # overlay region in px
F=lambda n,s:ImageFont.truetype(D+f'Pretendard-{n}.otf',int(s*S))
Y=(255,211,0,255);K=(17,17,17,255);R=(226,24,38,255)
def art():
    im=Image.new('RGBA',(W*S,H*S),(17,17,17,0));d=ImageDraw.Draw(im)
    rr=lambda x0,y0,x1,y1,r,f:d.rounded_rectangle([v*S for v in(x0,y0,x1,y1)],r*S,fill=f)
    x0,y0,x1,y1=34,66,362,178
    rr(x0+10,y0+10,x1+10,y1+10,17,K)
    rr(x0,y0,x1,y1,17,K); rr(x0+4,y0+4,x1-4,y1-4,13,Y)
    # body text
    parts=[('딱',F('ExtraBold',50),K,0),('10',F('Black',94),R,12),('명만!',F('ExtraBold',50),K,5)]
    tw=sum(p[1].getlength(p[0])/S+p[3] for p in parts);x=(x0+x1)/2-tw/2;base=162
    for t,f,c,g in parts:
        x+=g;d.text((x*S,base*S),t,font=f,fill=c,anchor='ls');x+=f.getlength(t)/S
    # chip
    f=F('ExtraBold',25);t='선착순 마감';w=f.getlength(t)/S
    cx=x0+14;rr(cx,43,cx+w+32,83,11,Y);rr(cx+3,46,cx+w+29,80,9,K)
    d.text(((cx+16+w/2)*S,63*S),t,font=f,fill=Y,anchor='mm')
    return im
a=np.asarray(art().resize((W*2,H*2),Image.LANCZOS)).astype(np.float32)/255
a[...,:3]*=a[...,3:]
# yellow mask for the light sweep
CUTS=[float(v) for v in open('cuts.txt').read().split()]
C=(198,122);N=1240
yy,xx=np.mgrid[0:H*2,0:W*2]/2
ymask=((a[...,0]>.8)&(a[...,1]>.6))[...,None].astype(np.float32)
p=subprocess.Popen(['ffmpeg','-v','error','-y','-i','in.mp4','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r','30','-i','-','-filter_complex','[0:v][1:v]overlay=0:0:eof_action=pass:format=yuv420,format=yuv420p[v]','-map','[v]','-map','0:a?','-c:a','copy','-c:v','libx264','-preset','medium','-crf','15','-colorspace','smpte170m','-color_trc','bt709','-color_primaries','bt709','-color_range','tv','-movflags','+faststart','out.mp4'],stdin=subprocess.PIPE)
cache=None
for i in range(N+5):
    t=i/30;s=1;ang=-3;b=a
    k=[t-c for c in CUTS if t>=c-1e-3]
    if k:
        u=k[-1]
        if u<.7: s=1+.13*math.exp(-6*u)*abs(math.cos(u*13)); ang+=2.2*math.exp(-6*u)*math.sin(u*26)
        v=(u-.25)/.55
        if 0<v<1:
            q=(xx+yy*.5)-(40+v*440); g=np.exp(-(q/15)**2)[...,None]*.6*ymask
            b=a.copy();b[...,:3]=a[...,:3]*(1-g)+a[...,3:]*g
    if i>=N: s=1-((i-N+1)/5.6)**1.6
    static=(b is a and s==1 and ang==-3)
    if static and cache: p.stdin.write(cache);continue
    M=cv2.getRotationMatrix2D((C[0]*2,C[1]*2),-ang,s)
    M=np.array([[.5,0,0],[0,.5,0]])@np.vstack([M,[0,0,1]])
    o=cv2.warpAffine(b,M,(W,H),flags=cv2.INTER_LINEAR)
    al=o[...,3:];o=np.concatenate([np.where(al>0,o[...,:3]/np.maximum(al,1e-4),0),al],2)
    raw=(np.clip(o,0,1)*255+.5).astype(np.uint8).tobytes()
    if static: cache=raw
    p.stdin.write(raw)
p.stdin.close();print(p.wait())
