import numpy as np,glob,sys,os
from PIL import Image
from skimage import color
def depink(a):
    L=color.rgb2lab(a); A,B=L[...,1],L[...,2]
    C=np.hypot(A,B)
    m=(L[...,0]>55)&(C<25)
    A-= A[m].mean()+0.8          # neutrals: slightly to the green side of zero
    h=np.degrees(np.arctan2(B,A))%360
    # weight for magenta/pink hues: 300..360..30 deg, fades out toward skin (40-70 deg)
    d=np.minimum(np.abs(((h-345)+180)%360-180),90)
    w=np.clip(1-(d-15)/30,0,1)
    w*=np.clip((C-3)/6,0,1)
    A[:]=A*(1-0.75*w)            # pull pink red-axis toward neutral
    B[:]=B+ w*np.clip(A,0,None)*0.2
    return np.clip(color.lab2rgb(L),0,1)
for f in sys.argv[1:]:
    a=np.asarray(Image.open(f).convert('RGB')).astype(float)/255
    Image.fromarray((depink(a)*255+0.5).astype(np.uint8)).save(f,quality=92)
    print('ok',f)
