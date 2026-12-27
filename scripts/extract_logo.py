import cv2,numpy as np
e=cv2.imread('end.png').astype(np.float32)[232:522,228:506]
bg=e[2,2];a=1-(e.mean(2)/bg.mean());a=np.clip(a/.86,0,1)
def save(a,n):
    o=np.zeros(a.shape+(4,),np.uint8);o[...,:3]=(62,205,250);o[...,3]=(a*255).astype(np.uint8);cv2.imwrite(n,o)
save(a,'hhr.png')
