import cv2,numpy as np,subprocess,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
S=2;W,H=720,1280;N=108
Y=(250,205,62,255);NV=(20,26,56);Wh=(255,255,255,255);G=(176,182,204,255)
F=lambda n,s:ImageFont.truetype(f'gm/{n}.ttf',int(s*S))
def layer(fn,shadow=0,size=(W,H)):
    im=Image.new('RGBA',(size[0]*S,size[1]*S),(0,0,0,0));fn(ImageDraw.Draw(im),im)
    if shadow:
        a=im.getchannel('A').filter(ImageFilter.GaussianBlur(5*S)).point(lambda v:int(v*shadow))
        s=Image.new('RGBA',im.size,(8,11,28,0));s.putalpha(a)
        b=Image.new('RGBA',im.size,(0,0,0,0));b.paste(s,(0,3*S));im=Image.alpha_composite(b,im)
    im=im.resize(size,Image.LANCZOS);return im
def prem(im):
    a=np.asarray(im).astype(np.float32)/255;a=a.copy();a[...,:3]*=a[...,3:];return a
def T(d,x,y,t,f,c,an='mm'): d.text((x*S,y*S),t,font=f,fill=c,anchor=an)
def logo(d,im):
    l=Image.open('hhr.png');l=Image.fromarray(np.asarray(l)[...,[2,1,0,3]]) if False else l
    w=216*S;l=l.resize((w,int(w*l.height/l.width)),Image.LANCZOS);im.alpha_composite(l,(W*S//2-w//2,276*S))
def pill(d,im):
    f=F('Bold',35);t='기초체력 회원 모집';w=f.getlength(t)/S/2+30
    d.rounded_rectangle([(360-w)*S,597*S,(360+w)*S,661*S],32*S,fill=Y);T(d,360,631,t,f,NV+(255,))
def card(d,im): d.rounded_rectangle([44*S,692*S,676*S,908*S],18*S,fill=NV+(205,),outline=(120,135,190,60),width=S)
def left(d,im): T(d,182,777,'선착순',F('Bold',68),G);T(d,182,856,'신청 순서대로',F('Medium',29),G)
def right(d,im): T(d,533,775,'10명',F('Bold',98),Y);T(d,533,856,'차면 바로 마감',F('Bold',29),Wh)
def foot(d,im):
    f=F('Medium',33);t='댓글에 HI 적어주세요';w=f.getlength(t)/S/2;T(d,360,966,t,f,Wh)
    for s in(-1,1): 
        a,b=sorted([360+s*(w+18),360+s*(w+50)]);d.rectangle([a*S,965*S,b*S,966*S],fill=(255,255,255,130))
Ls=[(layer(card),.98,'card'),(layer(logo,.5),0.03,'logo'),(layer(lambda d,i:T(d,360,550,'하이 리커버리',F('Medium',37),Wh),.8),.58,'up'),
    (layer(pill,.45),.76,'up'),(layer(left),1.25,'up'),(layer(right),1.85,'pop'),(layer(foot,.8),2.2,'up')]
Ls=[(prem(a),b,c) for a,b,c in Ls]
if __name__=='__main__':
    badge=lambda d,im:(d.rounded_rectangle([30*S,54*S,346*S,179*S],16*S,fill=NV+(255,)),
      d.rounded_rectangle([50*S,69*S,(50+130)*S,101*S],16*S,fill=Y),T(d,115,86,'선착순 마감',F('Bold',20),NV+(255,)),
      T(d,50,157,'단 ',F('Bold',42),Wh,'ls'),T(d,50+F('Bold',42).getlength('단 ')/S,157,'10명',F('Bold',56),Y,'ls'),
      T(d,52+(F('Bold',42).getlength('단 ')+F('Bold',56).getlength('10명'))/S,157,' 모집',F('Bold',42),Wh,'ls'))
    layer(badge,size=(380,200)).save('badge.png')
    ease=lambda u:1-(1-min(max(u,0),1))**3
    cap=cv2.VideoCapture('in.mp4');cap.set(cv2.CAP_PROP_POS_FRAMES,255)
    yy,xx=np.mgrid[0:H,0:W];vig=np.clip(1.08-.5*(((xx-360)/520)**2+((yy-620)/900)**2),.45,1)[...,None].astype(np.float32)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','ultrafast','-qp','4','-pix_fmt','yuv420p','intro.mp4'],stdin=subprocess.PIPE)
    for i in range(N):
        t=i/30;_,f=cap.read();z=1+.05*i/N;ch=int(606/z);cw=int(ch*W/H);cy=492;cx=285
        c=f[cy-ch//2:cy+ch//2,cx-cw//2:cx+cw//2]
        o=cv2.GaussianBlur(cv2.resize(c,(W,H),interpolation=cv2.INTER_CUBIC),(0,0),2.5)[...,::-1].astype(np.float32)/255
        o=(o*.5+np.array(NV,np.float32)/255*.42)*vig
        for a,s,k in Ls:
            if t<s: continue
            e=ease((t-s)/(.8 if k=='logo' else .32));al=e;dx=dy=ang=0;sc=1
            if k=='logo': dx=-430*(1-e);al=min(1,(t-s)/.12+.3)
            if k in('up','card'): dy=18*(1-e)
            if k=='card': ang=-2.5*(1-e)
            if k=='pop': sc=.86+.14*e+.05*math.sin(math.pi*min(1,(t-s)/.4))
            if e<1 or (k=='pop' and t-s<.4):
                M=cv2.getRotationMatrix2D((533,790) if k=='pop' else (360,800),ang,sc);M[0,2]+=dx;M[1,2]+=dy
                a=cv2.warpAffine(a,M,(W,H))
            o=o*(1-a[...,3:]*al)+a[...,:3]*al
        if t>1.55: # arrow draws on
            e=ease((t-1.55)/.3);ar=np.zeros((H*2,W*2),np.uint8);x0,x1=650,650+int(110*e)
            cv2.line(ar,(x0,1554),(x1,1554),255,7,cv2.LINE_AA)
            h=int(26*e);cv2.line(ar,(x1-h,1554-h),(x1,1554),255,7,cv2.LINE_AA);cv2.line(ar,(x1-h,1554+h),(x1,1554),255,7,cv2.LINE_AA)
            m=cv2.resize(ar,(W,H),interpolation=cv2.INTER_AREA)[...,None]/255.;o=o*(1-m)+np.array(Y[:3])/255*m
        p.stdin.write((np.clip(o,0,1)*255+.5).astype(np.uint8).tobytes())
    p.stdin.close();print(p.wait())
