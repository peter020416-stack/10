# 원본 카드에서 글자·로고를 지워 배경 사진만 남긴다: src/*.jpg -> build/c*.png
import cv2,numpy as np
# 글자 영역 (x0,y0,x1,y1)
R={1:[(55,30,545,75),(55,108,512,215),(55,205,752,308),(55,318,485,490),(55,505,392,596),(60,612,446,1042)],
   2:[(50,30,545,75),(50,112,645,425),(55,465,488,1018)],
   3:[(40,28,560,68),(45,85,728,285),(95,295,640,800),(35,820,700,860)],
   4:[(50,28,530,68),(55,90,580,292),(65,318,655,682),(95,695,505,890)],
   6:[(50,30,570,70),(50,118,665,322),(55,340,530,455),(55,495,608,682),(130,718,712,842)]}
LOGO=(970,22,1196,152)
def harmonic(im,m):
    # 거친 해상도에서 시작해 경계색을 안쪽으로 부드럽게 확산
    h,w=m.shape
    if min(h,w)>12:
        k=(~m).astype(np.float32)
        s=(max(w//2,2),max(h//2,2))
        ks=cv2.resize(k,s,interpolation=cv2.INTER_AREA)
        ims=cv2.resize(im*k[...,None],s,interpolation=cv2.INTER_AREA)/np.maximum(ks,1e-6)[...,None]
        ms=ks<1e-3
        if ms.any():ims=harmonic(ims,ms)
        up=cv2.resize(ims,(w,h),interpolation=cv2.INTER_LINEAR)
    else: up=np.broadcast_to(im[~m].mean(0),im.shape)
    o=np.where(m[...,None],up,im).astype(np.float32)
    ker=np.array([[0,1,0],[1,0,1],[0,1,0]],np.float32)/4
    for _ in range(60): o=np.where(m[...,None],cv2.filter2D(o,-1,ker,borderType=cv2.BORDER_REPLICATE),im)
    return o.astype(np.float32)
rng=np.random.default_rng(1)
for n,rs in R.items():
    im=cv2.imread(f'src/0{n}.jpg').astype(np.float32);h,w=im.shape[:2]
    im[:4]=im[4];im[:,:8]=im[:,8:9];im[-4:]=im[-5]
    m=np.zeros((h,w),np.uint8)
    for a,b,c,d in rs: m[b:d,a:c]=1
    a,b,c,d=LOGO;hsv=cv2.cvtColor(im.astype(np.uint8),cv2.COLOR_BGR2HSV)
    y=((hsv[...,1]>45)&(hsv[...,0]>14)&(hsv[...,0]<36)).astype(np.uint8)
    lm=np.zeros_like(m);lm[b:d,a:c]=y[b:d,a:c];lm=cv2.dilate(lm,np.ones((9,9),np.uint8))
    m=(m|lm).astype(bool)
    # 어두운 피사체 색이 배경으로 번지지 않게 제외하고 채운다
    dark=cv2.dilate((im.mean(2)<205).astype(np.uint8),np.ones((15,15),np.uint8)).astype(bool)
    o=np.where(m[...,None],harmonic(im,m|dark if n==1 else m),im);o+=m[...,None]*rng.normal(0,1.2,(h,w,1))
    if n==1: # 가려졌던 베드 왼쪽 끝을 이어 그리고 부드럽게 사라지게 함
        t=np.clip((np.arange(300,448)-300)/147,0,1);t=(t*t*(3-2*t))[None,:,None]
        v=np.clip((np.arange(925,1071)-925)/25,0,1)[:,None,None]
        e=cv2.GaussianBlur(im[925:1071,449:455].mean(1,keepdims=True),(1,5),0)
        o[925:,:300]=o[900:901,:300]
        g=np.linspace(0,1,76)[None,:,None]**1.5 # 지운 자리와 원본 사이 경계 완화
        c=cv2.GaussianBlur(np.maximum(im[640:925,449:455].mean(1,keepdims=True),175),(1,41),0)
        w=np.clip(np.arange(285)/60,0,1)[:,None,None]*g
        o[640:925,370:446]=o[640:925,370:446]*(1-w)+c*w
        base=np.repeat(o[900:901,300:448],146,0);tv=t*v
        o[925:1071,300:448]=base*(1-tv)+e*tv
    cv2.imwrite(f'build/c{n}.png',np.clip(o,0,255).astype(np.uint8))
f=cv2.imread('src/05.jpg')
for k,(a,b,c,d) in enumerate([(76,413,623,522),(647,413,1146,522),(76,601,623,770),(647,601,1146,770)]):
    cv2.imwrite(f'build/f{k+1}.png',cv2.resize(f[b:d,a:c],None,fx=3,fy=3,interpolation=cv2.INTER_LANCZOS4))
cv2.imwrite('build/c5.png',f[:400,700:])
